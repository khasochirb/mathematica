# -*- coding: utf-8 -*-
"""Trigonometry · Graphs of trig functions.

Skill: see y = sin x and y = cos x as the coordinates of a point going round
the unit circle, read and set the amplitude, period, phase shift and midline of
y = a sin(b(x - c)) + d, know the tangent graph, and use a graph to count
solutions and to describe things that repeat.
What goes wrong: b read as the period, a half wave taken for a whole one, the
shift read before b is taken out of the bracket, the whole swing used as the
amplitude, the tangent given the period of sine.
Can do it: write the one equation that fits a graph, a table or a story, and
use the symmetry of a wave to answer without solving. No identities and no
algebraic equations: those come in the next unit.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, F, Part, Q, W, circle, curve, geo_fig, note, polygon, rat, seg, sg, table
from bank_kit import P as _P

UNIT, PREFIX = "graphs-of-trig-functions", "tri-gr"
TITLE = ("Тригонометр функцийн график", "Graphs of Trig Functions")
BLURB = ("Синус ба косинусын долгион, амплитуд, үе, дундаж шугам, фазын шилжилт, графикаас тэгшитгэл бичих, тангенсын график, шийдийн тоог графикаар олох, бодит долгион.",
         "Sine and cosine waves, amplitude, period, midline and phase shift, equations from graphs, the tangent graph, counting solutions from graphs, and real waves.")
MASTERY = {
    "skill": ("$y = a\\sin(b(x - c)) + d$ долгионы дөрвөн тоог графикаас уншиж, графикаас, хүснэгтээс, өгүүлбэрээс тэгшитгэлийг нь бичнэ.",
              "Read the four numbers of the wave $y = a\\sin(b(x - c)) + d$, and write its equation from a graph, a table or a story."),
    "mistakes": [
        ("$b$-г үе гэж унших. Үе нь $\\frac{2\\pi}{b}$.", "Reading $b$ as the period. The period is $\\frac{2\\pi}{b}$."),
        ("Оргилоос хотгор хүртэлх зайг бүтэн үе гэж авах.", "Taking the distance from a peak to a trough as a whole period."),
        ("$b$-г хаалтнаас гаргахгүйгээр фазын шилжилтийг унших.", "Reading the phase shift before taking $b$ out of the bracket."),
        ("Хамгийн их ба хамгийн бага утгын ялгаврыг амплитуд гэж авах.", "Taking the difference of the highest and lowest values as the amplitude."),
        ("Тангенсыг синустай ижил $2\\pi$ үетэй гэж үзэх.", "Giving the tangent the period $2\\pi$ of the sine."),
    ],
    "canDo": ("График, хүснэгт, өгүүлбэрт таарах долгионы тэгшитгэлийг бичиж, долгионы тэгш хэмийг ашиглан шийдийн тоо, зай, талбайг тэгшитгэл бодохгүйгээр олно.",
              "Write the equation of the wave that fits a graph, a table or a story, and use its symmetry to find numbers of solutions, distances and areas without solving."),
}
WHY.update({
    "b-as-period": ("$b$ өөрөө үе биш. Үе нь $\\frac{2\\pi}{b}$.", "$b$ is not the period. The period is $\\frac{2\\pi}{b}$."),
    "half-period": ("Үеийн хагасыг бүтэн үе гэж авчээ. Оргилоос дараагийн хотгор хүртэл хагас үе байна.", "Half of the period was taken for the whole. From a peak to the next trough is only half a period."),
    "whole-swing": ("Амплитудын оронд хамгийн их ба хамгийн бага утгын ялгаврыг авчээ. Амплитуд нь түүний хагас.", "The difference of the highest and the lowest value was used. The amplitude is half of it."),
    "midline": ("Дундаж шугам буруу байна. Энэ нь хамгийн их ба хамгийн бага утгын яг дунд байрлана.", "The midline is wrong. It lies exactly halfway between the highest and the lowest value."),
    "a-sign": ("$a$-ийн тэмдэг буруу байна. Долгион дундаж шугамаас аль зүг рүү эхэлж байгааг хараарай.", "The sign of $a$ is wrong. See which way the wave leaves the midline."),
    "inside-sign": ("Хэвтээ шилжилтийн чиглэл эсрэг байна.", "The sideways shift goes the wrong way."),
    "not-factored": ("$b$-г хаалтнаас гаргаагүй байна.", "$b$ was not taken out of the bracket."),
    "order": ("Дараалал буруу байна. Утга бүрийг тооцоод жишээрэй.", "The order is wrong. Work out each value and compare."),
    "count": ("Нэг үед хэдэн удаа тохиохыг, завсарт хэдэн үе багтахыг дахин тоолоорой.", "Count again how often it happens in one period and how many periods fit."),
    "word": ("Хэд хэдэн утга авч шалгаарай.", "Test it with several values."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
})
PI = sp.pi


# --- helpers ----------------------------------------------------------------
def tg(x, k):
    """~ stands for the tangent: tg in Mongolian, tan in English (the lessons do the same)."""
    if isinstance(x, tuple):
        return tg(x[k], k)
    return re.sub(r"([\da-z}])~", r"\1\\,~", x).replace("~", "\\text{%s}\\," % ("tg", "tan")[k])


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    """The kit's P with ~ for the tangent in every text."""
    both = lambda t: (tg(t, 0), tg(t, 1))
    return _P(tg(mn, 0), tg(en, 1), both(ans), [(both(w[0]), w[1], *map(both, w[2:])) for w in wrong], both(why), both(hint), check, fig)


def L(v):
    """A sympy value in LaTeX, a single fraction, plus terms first."""
    v = sp.nsimplify(sp.sympify(v))
    n, dn = sp.fraction(sp.together(v))
    if v.is_Add and dn != 1 and dn.is_Rational:
        return "\\frac{%s}{%s}" % (L(sp.expand(n)), dn)
    if v.is_Add:
        out = ""
        for t in sorted(v.args, key=lambda t: (t.could_extract_minus_sign(), not t.is_Rational)):
            s = L(t)
            out += s if not out else f" - {s[1:]}" if s.startswith("-") else f" + {s}"
        return out
    t = sp.latex(v).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def ss(v):
    return f"({sp.sstr(sp.sympify(v))})"


def arg(b, x="x"):
    """b x as printed after sin: 2x, \\frac{x}{3}, \\frac{\\pi x}{6}, \\pi x."""
    b = sp.sympify(b)
    p = "\\pi " if b.has(PI) else ""
    q = Q(sp.simplify(b / PI if p else b))
    top = ("" if q.p == 1 else str(q.p)) + p + x
    return F(top, q.q) if q.q > 1 else top


def af(f, t):
    """\\sin before an argument, with a space only when it is needed."""
    return f"\\{f}{'' if t.startswith(chr(92)) else ' '}{t}"


def fn(f, b, x="x"):
    return af(f, arg(b, x))


def lead(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def tail(d):
    return f" {sg(d)}" if d else ""


def wv(a, f, b, d=0, x="x"):
    """a f(bx) + d."""
    return lead(a, fn(f, b, x)) + tail(d)


def mi(c, x="x"):
    """x - c as printed."""
    c = sp.sympify(c)
    if c == 0:
        return x
    return f"{x} + {L(-c)}" if c.could_extract_minus_sign() else f"{x} - {L(c)}"


def brk(t):
    return f"\\left({t}\\right)" if "frac" in t else f"({t})"


def neg(t):
    """A value after an operation sign: brackets when negative."""
    return brk(t) if t.startswith("-") else t


def sh(a, f, b, c, d=0):
    """a f(b(x - c)) + d."""
    b = sp.sympify(b)
    t = brk(mi(c))
    return lead(a, f"\\{f}{t if b == 1 else brk(L(b) + t)}") + tail(d)


def y_(t):
    return f"$y = {t}$"


def pr(x, y):
    return brk(f"{L(x)},\\ {L(y)}")


def pf(q):
    """q times pi as plain text for a figure."""
    q = Q(q)
    if q == 0:
        return "0"
    return ("−" if q < 0 else "") + ("" if abs(q.p) == 1 else str(abs(q.p))) + "π" + (f"/{q.q}" if q.q > 1 else "")


def dec_(v):
    return f"{float(v):g}"


GREY = "#c5cad3"
MF = {"sin": math.sin, "cos": math.cos, "tan": math.tan}


def wf(a, f, b, d=0, c=0):
    """The wave as a function of a float."""
    a, b, c, d = (float(sp.sympify(v)) for v in (a, b, c, d))
    return lambda x: a * MF[f](b * (x - c)) + d


def gf(fs, lo, hi, step, y, pi=True, ys=1, pts=None, hl=(), vd=(), nox=False, noy=False, every=1, shade=None, more=(), h=5.2, height=200, blue=(), names=("x", "y")):
    """Graphs on a grid. x runs from lo to hi, in multiples of pi when pi=True. fs take the real x.
    pts: {letter: (x in axis units, y)}, hl: horizontal lines, vd: dashed verticals, more: [(x1, y1, x2, y2, options)]."""
    lo, hi, step = Q(lo), Q(hi), Q(step)
    u, wide = (math.pi if pi else 1), 10.0
    X = lambda t: (float(t) - float(lo)) / float(hi - lo) * wide
    Y = lambda v: (float(v) - y[0]) / (y[1] - y[0]) * h
    p, o = {}, []

    def line(i, a, b, **kw):
        p[i + "s"], p[i + "e"] = a, b
        o.append(seg(i + "s", i + "e", **kw))
    if shade:
        f, a, b = shade
        ids = []
        for i in range(61):
            t = a + (b - a) * i / 60
            p[f"sh{i}"] = (X(t), Y(f(t * u)))
            ids.append(f"sh{i}")
        p["sha"], p["shb"] = (X(a), Y(0)), (X(b), Y(0))
        o.append(polygon("sha", *ids, "shb", fill=True))
    for i in range(int((hi - lo) / step) + 1):
        t = lo + i * step
        line(f"v{i}", (X(t), 0), (X(t), h), color=GREY)
        if not nox and i % every == 0:
            p[f"xl{i}"] = (X(t), -0.52)
            o.append(note(f"xl{i}", pf(t) if pi else dec_(t).replace("-", "−")))
    v = y[0]
    while v <= y[1]:
        line(f"h{v}", (0, Y(v)), (wide, Y(v)), color=GREY)
        if not noy:
            p[f"yl{v}"] = (-0.5, Y(v))
            o.append(note(f"yl{v}", str(v).replace("-", "−")))
        v += ys
    base = Y(0) if y[0] <= 0 <= y[1] else 0
    left = X(0) if lo <= 0 else 0
    line("ax", (0, base), (wide + .35, base))
    line("ay", (left, 0), (left, h + .3))
    p["nx"], p["ny"] = (wide + .45 + .16 * len(names[0]), base), (left, h + .72)
    o += [note("nx", names[0]), note("ny", names[1])]
    for j, k in enumerate(hl):
        line(f"k{j}", (0, Y(k)), (wide, Y(k)), color="blue")
    for j, k in enumerate(vd):
        line(f"d{j}", (X(k), 0), (X(k), h), dashed=True)
    for j, (a, b, c, d, kw) in enumerate(more):
        line(f"m{j}", (X(a), Y(b)), (X(c), Y(d)), **kw)
    for j, f in enumerate(fs):
        for r, run in enumerate(curve(f, (float(lo) * u, float(hi) * u), y, 160)):
            ids = []
            for i, (a, b) in enumerate(run):
                p[f"c{j}_{r}_{i}"] = (X(a / u), Y(b))
                ids.append(f"c{j}_{r}_{i}")
            o.append(polygon(*ids, *ids[-2:0:-1], color="blue" if j in blue else "accent"))
    for k, (a, b) in (pts or {}).items():
        p[k] = (X(a), Y(b))
    return geo_fig(p, o, show=tuple(pts or ()), height=height)


def eqs(f, b, c, d, a, pts):
    """sympy checks: the wave a f(b(x - c)) + d goes through every point."""
    return [f"Eq({ss(a)}*{f}({ss(b)}*({ss(x)}-{ss(c)}))+{ss(d)}, {ss(y)})" for x, y in pts]


AL, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")
NO = (("мэдэх боломжгүй", "it cannot be known"), "word", ("Мэдэж болно. Графикийг зураад шалгаарай.", "It can be decided. Draw the graph and test it."))


def claim(mn, en, right, fb, why, hint, check):
    """An always / sometimes / never problem. fb: (mn, en) for each other word, keyed by its English word."""
    return P(f"Дүгнэлт: {mn} Энэ дүгнэлт хэзээ үнэн бэ? Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр бичээрэй.",
             f"Claim: {en} When is this claim true? Answer with one of the words “always”, “sometimes”, “never”.", right,
             [(w, "word", fb[w[1]]) for w in (AL, SO, NE) if w != right] + [NO], why, hint, check)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Синус ба косинусын долгион", "The sine and cosine waves"),
         ("Нэгж тойргоор эргэх цэгийн $y$ координат синусын, $x$ координат косинусын долгион зурна.", "The $y$-coordinate of a point going round the unit circle draws the sine wave, the $x$-coordinate the cosine wave."),
         ("$y = \\sin x$ ба $y = \\cos x$ графикийн оргил, хотгор, тэгүүд, өсөх ба буурах завсрыг ашиглах.", "Use the peaks, troughs, zeros and rising and falling parts of $y = \\sin x$ and $y = \\cos x$."),
         ("Үе нь $2\\pi$, гол цэгүүд $\\frac{\\pi}{2}$ алхмаар давтагдана: синус $0, 1, 0, -1, 0$, косинус $1, 0, -1, 0, 1$. Оргил нь хамгийн өндөр, хотгор нь хамгийн нам цэг.", "The period is $2\\pi$ and the key points come in steps of $\\frac{\\pi}{2}$: sine $0, 1, 0, -1, 0$, cosine $1, 0, -1, 0, 1$. A peak is a highest point and a trough a lowest one."))


@A.kind("figure", 1, [("sin", Q(1, 2), Q(7, 2)), ("cos", Q(1), Q(7, 2)), ("sin", Q(1), Q(5, 2))])
def _(f, p, q):
    k = int((q - p) * 2)
    v = lambda t: int(sp.sin(t * PI) if f == "sin" else sp.cos(t * PI))
    return P(f"Зурагт $y = \\{f} x$ функцийн график ба түүн дээрх $A$, $B$ цэгийг өгчээ. $x$ тэнхлэг дээр тоо бичээгүй. $B$ цэгийн $x$ координат $A$ цэгийнхээс хэдээр их вэ? Хариуг $\\pi$-тэй бичээрэй.",
             f"The figure shows the graph of $y = \\{f} x$ and the points $A$ and $B$ on it. There are no numbers on the $x$-axis. By how much is the $x$-coordinate of $B$ greater than that of $A$? Leave $\\pi$ in the answer.",
             m((q - p) * PI), [(m(k * PI / 4), "half-period", ("Бүтэн долгионыг $\\pi$ гэж тооцжээ. Үе нь $2\\pi$.", "A whole wave was counted as $\\pi$. The period is $2\\pi$.")),
                               (m(k * PI), "arith", ("Дөрөвний нэг долгионыг $\\pi$ гэж тооцжээ. Энэ нь $\\frac{\\pi}{2}$.", "A quarter of a wave was counted as $\\pi$. It is $\\frac{\\pi}{2}$.")),
                               (m((k + 1) * PI / 2), "arith", ("Алхмын оронд гол цэгүүдийг тоолжээ. Дараалсан хоёр цэгийн хооронд нэг алхам байна.", "The key points were counted instead of the steps. Between two neighbouring points there is one step."))],
             (f"Дараалсан гол цэгүүдийн хоорондох зай $\\frac{{\\pi}}{{2}}$. $A$-аас $B$ хүртэл ийм ${k}$ алхам байна: ${k} \\cdot \\frac{{\\pi}}{{2}} = {L((q-p)*PI)}$.", f"Neighbouring key points are $\\frac{{\\pi}}{{2}}$ apart. From $A$ to $B$ there are ${k}$ such steps: ${k} \\cdot \\frac{{\\pi}}{{2}} = {L((q-p)*PI)}$."),
             ("Оргилоос дараагийн тэг хүртэл хэдэн радиан байна вэ?", "How many radians is it from a peak to the next zero?"),
             [f"Eq({f}({ss(p*PI)}), {v(p)})", f"Eq({f}({ss(q*PI)}), {v(q)})", f"Eq({ss(q*PI)}-{ss(p*PI)}, {k}*pi/2)"],
             fig=gf([wf(1, f, 1)], 0, 4, Q(1, 2), (-1, 1), nox=True, pts={"A": (p, v(p)), "B": (q, v(q))}, h=3))


INC = [("sin", ("$\\sin x$ буурч байх", "for which $\\sin x$ is decreasing"), (Q(1, 2), Q(3, 2)),
        [((0, 1), ("Энд $\\sin x$ эерэг, гэхдээ эхний хагаст нь өсөж байна.", "Here $\\sin x$ is positive, but in the first half of it the graph goes up.")), ((1, 2), ("Энд $\\sin x$ сөрөг, гэхдээ сүүлийн хагаст нь өсөж байна.", "Here $\\sin x$ is negative, but in the second half of it the graph goes up.")), ((0, Q(1, 2)), ("Энд $\\sin x$ өсөж байна.", "Here $\\sin x$ goes up."))],
        ("Синус $\\frac{\\pi}{2}$ дээрх оргилоос $\\frac{3\\pi}{2}$ дээрх хотгор хүртэл буурна.", "The sine falls from its peak at $\\frac{\\pi}{2}$ to its trough at $\\frac{3\\pi}{2}$."), ["sin(pi/2) > sin(pi)", "sin(pi) > sin(3*pi/2)"]),
       ("cos", ("$\\cos x$ өсөж байх", "for which $\\cos x$ is increasing"), (Q(1), Q(2)),
        [((0, 1), ("Энд $\\cos x$ буурч байна.", "Here $\\cos x$ goes down.")), ((Q(1, 2), Q(3, 2)), ("Энд $\\cos x$ сөрөг, гэхдээ эхний хагаст нь буурч байна.", "Here $\\cos x$ is negative, but in the first half of it the graph goes down.")), ((Q(3, 2), 2), ("Энэ нь зөвхөн нэг хэсэг. $\\cos x$ үүнээс өмнө ч өсөж байсан.", "That is only a part. $\\cos x$ was going up before that as well."))],
        ("Косинус $\\pi$ дээрх хотгороос $2\\pi$ дээрх оргил хүртэл өснө.", "The cosine rises from its trough at $\\pi$ to its peak at $2\\pi$."), ["cos(pi) < cos(3*pi/2)", "cos(3*pi/2) < cos(2*pi)"]),
       ("cos", ("$\\cos x$ сөрөг бөгөөд буурч байх", "for which $\\cos x$ is negative and decreasing"), (Q(1, 2), Q(1)),
        [((0, 1), ("Энд $\\cos x$ буурч байгаа ч эхний хагаст нь эерэг байна.", "Here $\\cos x$ goes down, but in the first half of it the values are positive.")), ((Q(1, 2), Q(3, 2)), ("Энд $\\cos x$ сөрөг ч сүүлийн хагаст нь өсөж байна.", "Here $\\cos x$ is negative, but in the second half of it the graph goes up.")), ((1, Q(3, 2)), ("Энд $\\cos x$ сөрөг боловч өсөж байна.", "Here $\\cos x$ is negative but it goes up."))],
        ("Косинус $\\frac{\\pi}{2}$ дээр тэнхлэгийг доош огтолж, $\\pi$ дээрх хотгор хүртэл буурна.", "The cosine crosses the axis downwards at $\\frac{\\pi}{2}$ and falls to its trough at $\\pi$."), ["cos(2*pi/3) < 0", "cos(2*pi/3) > cos(pi)", "Eq(cos(pi/2), 0)"])]


@A.kind("figure", 1, [0, 1, 2])
def _(i):
    f, s, v, w, why, chk = INC[i]
    iq = lambda t: f"${L(t[0]*PI)} < x < {L(t[1]*PI)}$"
    return P(f"Зурагт $y = \\{f} x$ функцийн графикийг $0 \\le x \\le 2\\pi$ завсарт өгчээ. Энэ завсарт {s[0]} $x$-ийн бүх утгыг $p < x < q$ хэлбэрээр бичээрэй.", f"The figure shows the graph of $y = \\{f} x$ for $0 \\le x \\le 2\\pi$. Write all values of $x$ in this interval {s[1]}, in the form $p < x < q$.",
             iq(v), [(iq(t), "word", fb) for t, fb in w], why, ("Графикийг зүүнээс баруун тийш дагаарай.", "Follow the graph from left to right."), chk,
             fig=gf([wf(1, f, 1)], 0, 2, Q(1, 4), (-1, 1), h=3.4, every=2))


@A.kind("figure", 2, [(Q(5, 6), Q(1, 6)), (Q(3, 4), Q(1, 4)), (Q(1, 3), Q(1, 6))])
def _(q, st):
    s, c = sp.sin(q * PI), sp.cos(q * PI)
    x = L(q * PI)
    r = sp.simplify(s - c)
    fb = lambda mn, en: (f"Энэ нь $x$ тэнхлэгээс зөвхөн {mn} график хүртэлх зай.", f"That is only the distance from the $x$-axis to the graph of the {en}.")
    vals = f"$\\{'sin'}{x} = {L(s)}$, $\\cos{x} = {L(c)}$."
    how = f"$AB = {L(s)} - {neg(L(c))} = {L(r)}$."
    return P(f"$y = \\sin x$ ба $y = \\cos x$ функцийн графикийг $x = {x}$ босоо шулуун $A$ ба $B$ цэгт огтолжээ. $AB$ хэрчмийн уртыг яг утгаар нь олоорой.", f"The vertical line $x = {x}$ meets the graphs of $y = \\sin x$ and $y = \\cos x$ at $A$ and $B$. Find the exact length of the segment $AB$.",
             m(r), [(m(sp.simplify(s + c)), "arith", ("Хоёр $y$ координатыг нэмжээ. Дээд цэгийн $y$-ээс доод цэгийн $y$-ийг хасна.", "The two $y$-coordinates were added. Take the lower $y$ from the upper one.")), (m(s), "arith", fb("синусын", "sine")), (m(abs(c)), "arith", fb("косинусын", "cosine")), (m(sp.expand(r ** 2)), "arith", ("Энэ нь уртын квадрат.", "That is the square of the length."))],
             (f"{vals} Синус нь дээр байна: {how}", f"{vals} The sine is on top: {how}"),
             ("Хоёр цэгийн $y$ координатыг тэмдэгтэй нь олоорой.", "Find both $y$-coordinates with their signs."), [f"Eq(sin({ss(q*PI)})-cos({ss(q*PI)}), {ss(r)})", f"{ss(r)} > 0"],
             fig=gf([wf(1, "sin", 1), wf(1, "cos", 1)], 0, 1, st, (-1, 1), pts={"A": (q, float(s)), "B": (q, float(c))}, blue=(1,), more=[(q, float(s), q, float(c), {})], h=4))


CLA = [("$\\sin a = \\sin b$ бол $a = b$ байна.", "If $\\sin a = \\sin b$, then $a = b$.", SO,
        {"always": ("$a = 0$, $b = \\pi$ гэж аваад үзээрэй.", "Try $a = 0$ and $b = \\pi$."), "never": ("$a$ ба $b$ ижил тоо бол дүгнэлт биелнэ.", "If $a$ and $b$ are the same number, the claim holds.")},
        ("$a = b$ бол биелнэ. Харин $\\sin\\frac{\\pi}{6} = \\sin\\frac{5\\pi}{6}$ боловч $\\frac{\\pi}{6} \\ne \\frac{5\\pi}{6}$. Хэвтээ шулуун долгионыг олон цэгт огтолдог.", "It holds when $a = b$. But $\\sin\\frac{\\pi}{6} = \\sin\\frac{5\\pi}{6}$ although $\\frac{\\pi}{6} \\ne \\frac{5\\pi}{6}$. A horizontal line cuts the wave at many points."),
        ("Синусын график дээр нэг өндөртэй цэг хэд байх вэ?", "How many points of the sine graph have the same height?"), ["Eq(sin(pi/6), sin(5*pi/6))"]),
       ("$\\cos a = 1$ бол $\\sin a = 0$ байна.", "If $\\cos a = 1$, then $\\sin a = 0$.", AL,
        {"sometimes": ("Косинусын оргил бүр дээр синусын график хаана байгааг хараарай.", "See where the sine graph is at every peak of the cosine."), "never": ("$a = 0$ гэж шалгаарай.", "Test $a = 0$.")},
        ("$\\cos a = 1$ байх цэгүүд нь косинусын оргилууд: $a = 0$, $\\pm 2\\pi$, $\\pm 4\\pi$ гэх мэт. Эдгээр цэг бүрд синусын график $x$ тэнхлэгийг огтолдог тул $\\sin a = 0$.", "$\\cos a = 1$ at the peaks of the cosine: $a = 0$, $\\pm 2\\pi$, $\\pm 4\\pi$ and so on. At each of these the sine graph crosses the $x$-axis, so $\\sin a = 0$."),
        ("Косинусын оргил дээр синус ямар утгатай вэ?", "What is the value of the sine at a peak of the cosine?"), ["Eq(cos(2*pi), 1)", "Eq(sin(2*pi), 0)", "Eq(sin(-4*pi), 0)"]),
       ("$x$ бодит тоо бол $\\sin(x + 2\\pi) - \\sin x = 1$ байна.", "If $x$ is a real number, then $\\sin(x + 2\\pi) - \\sin x = 1$.", NE,
        {"always": ("$x = 0$ гэж шалгаарай.", "Test $x = 0$."), "sometimes": ("Синусын үе $2\\pi$. $x$ ба $x + 2\\pi$ дээрх өндрийг жишээрэй.", "The period of the sine is $2\\pi$. Compare the heights at $x$ and at $x + 2\\pi$.")},
        ("Синусын график $2\\pi$ тутам давтагддаг тул $x$ ба $x + 2\\pi$ дээрх өндөр үргэлж тэнцүү. Ялгавар нь үргэлж $0$, хэзээ ч $1$ болохгүй.", "The sine graph repeats every $2\\pi$, so the heights at $x$ and at $x + 2\\pi$ are always equal. The difference is always $0$ and never $1$."),
        ("Синусын график ямар зайд давтагддаг вэ?", "Over what distance does the sine graph repeat?"), ["Eq(sin(pi/6+2*pi)-sin(pi/6), 0)", "Eq(sin(3*pi/2+2*pi)-sin(3*pi/2), 0)"])]


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    return claim(*CLA[i])


@A.kind("figure", 3, [(Q(1, 6),), (Q(1, 4),), (Q(1, 3),)])
def _(p):
    h, w = sp.sin(p * PI), (1 - 2 * p) * PI
    q, hh = float(p), float(h)
    return P(f"Тэгш өнцөгтийн суурь $x$ тэнхлэг дээр, дээд хоёр орой нь $y = \\sin x$ графикийн $0 \\le x \\le \\pi$ завсар дахь хэсэг дээр оршино. $D$ оройн $x$ координат ${L(p*PI)}$. Тэгш өнцөгтийн талбайг олоорой. Хариуг $\\pi$-тэй бичээрэй.", f"A rectangle has its base on the $x$-axis and its two upper vertices on the graph of $y = \\sin x$ in the interval $0 \\le x \\le \\pi$. The $x$-coordinate of the vertex $D$ is ${L(p*PI)}$. Find the area of the rectangle. Leave $\\pi$ in the answer.",
             m(w * h), [(m((1 - p) * PI * h), "arith", ("Зүүн талаас хассан зайг баруун талаас бас хасна. График тэгш хэмтэй.", "The piece left out on the left is also left out on the right. The arch is symmetric.")), (m(w), "arith", ("Энэ нь зөвхөн суурийн урт. Өндрөөр үржүүлэх үлджээ.", "That is only the length of the base. It still has to be multiplied by the height.")), (m(PI * h), "arith", ("Суурь нь бүтэн $\\pi$ биш.", "The base is not the whole of $\\pi$."))],
             (f"Өндөр $\\sin{L(p*PI)} = {L(h)}$. График $x = \\frac{{\\pi}}{{2}}$ шулууны хувьд тэгш хэмтэй тул суурь $\\pi - 2 \\cdot {L(p*PI)} = {L(w)}$. Талбай ${L(w)} \\cdot {L(h)} = {L(w*h)}$.", f"The height is $\\sin{L(p*PI)} = {L(h)}$. The arch is symmetric about $x = \\frac{{\\pi}}{{2}}$, so the base is $\\pi - 2 \\cdot {L(p*PI)} = {L(w)}$. The area is ${L(w)} \\cdot {L(h)} = {L(w*h)}$."),
             ("$C$ оройн $x$ координатыг тэгш хэмээр олоорой.", "Use symmetry to find the $x$-coordinate of $C$."), [f"Eq(sin({ss(p*PI)}), sin(pi-{ss(p*PI)}))", f"Eq({ss(w)}*sin({ss(p*PI)}), {ss(w*h)})"],
             fig=gf([wf(1, "sin", 1)], 0, 1, Q(1, 2), (0, 1), pts={"D": (q, hh), "C": (1 - q, hh)}, more=[(q, 0, q, hh, {}), (q, hh, 1 - q, hh, {}), (1 - q, hh, 1 - q, 0, {})], h=4))


@A.kind("find-the-mistake", 3, [(Q(1, 6), ("Ананд", "Anand")), (Q(1, 4), ("Сарнай", "Sarnai")), (Q(1, 3), ("Билгүүн", "Bilguun"))])
def _(p, nm):
    s, c = sp.sin(p * PI), 2 * p
    x, r = L(p * PI), s - c
    return P(f"{nm[0]} $y = \\sin x$ графикийн $(0,\\ 0)$ ба $\\left(\\frac{{\\pi}}{{2}},\\ 1\\right)$ цэгийг шулуунаар холбож, $\\sin{x}$-ийн утгыг энэ шулуунаас уншжээ. Жинхэнэ утга нь уншсан утгаас хэдээр их вэ? Яг утгыг бичээрэй.", f"{nm[1]} joined the points $(0,\\ 0)$ and $\\left(\\frac{{\\pi}}{{2}},\\ 1\\right)$ of the graph of $y = \\sin x$ by a straight line and read the value of $\\sin{x}$ from that line. By how much is the true value greater than the value that was read? Give the exact value.",
             m(r), [(m(c), "arith", ("Энэ нь шулуунаас уншсан утга.", "That is the value read from the line.")), (m(s), "arith", ("Энэ нь синусын жинхэнэ утга. Ялгаврыг олох үлджээ.", "That is the true value of the sine. The difference is still to be found.")), (m(1 - s), "arith", ("Энэ нь жинхэнэ утга ба оргилын утгын ялгавар.", "That is the difference between the true value and the peak.")), (m(s + c), "arith", ("Хоёр утгыг нэмжээ. Ялгаврыг нь олно.", "The two values were added. Find their difference."))],
             (f"${x}$ нь $\\frac{{\\pi}}{{2}}$-ийн ${L(c)}$ хэсэг тул шулуунаас ${L(c)}$ гэж уншина. Жинхэнэ утга ${L(s)}$. Ялгавар ${L(s)} - {L(c)} = {L(r)}$. График энд шулуун биш, дээшээ гүдгэр муруй.", f"${x}$ is ${L(c)}$ of $\\frac{{\\pi}}{{2}}$, so the line gives ${L(c)}$. The true value is ${L(s)}$. The difference is ${L(s)} - {L(c)} = {L(r)}$. The graph is not straight here, it bulges upwards."),
             (f"${x}$ нь $\\frac{{\\pi}}{{2}}$-ийн хэдэн хэсэг вэ?", f"What part of $\\frac{{\\pi}}{{2}}$ is ${x}$?"), [f"Eq(sin({ss(p*PI)})-{ss(p*PI)}/(pi/2), {ss(r)})", f"{ss(r)} > 0"],
             fig=gf([wf(1, "sin", 1)], 0, Q(1, 2), Q(1, 4) if p == Q(1, 4) else Q(1, 6), (0, 1), more=[(0, 0, .5, 1, {"color": "blue"}), (p, 0, p, float(s), {"dashed": True})], h=5))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Амплитуд ба дундаж шугам", "Amplitude and midline"),
         ("Долгион $d - |a|$ ба $d + |a|$ хоёрын хооронд хэлбэлзэнэ.", "The wave swings between $d - |a|$ and $d + |a|$."),
         ("$y = a\\sin x + d$ функцийн амплитуд, дундаж шугам, хамгийн их ба хамгийн бага утгыг ашиглах.", "Use the amplitude, midline, highest and lowest values of $y = a\\sin x + d$."),
         ("Амплитуд $= \\frac{M - m}{2}$, дундаж шугам $y = \\frac{M + m}{2}$. $M$ нь хамгийн их, $m$ нь хамгийн бага утга.", "Amplitude $= \\frac{M - m}{2}$, midline $y = \\frac{M + m}{2}$, where $M$ is the highest value and $m$ the lowest."))


@B.kind("figure", 1, [("sin", 3, PI / 3, -1, 6, (-5, 3)), ("cos", 2, PI / 2, 3, 8, (0, 6)), ("sin", Q(5, 2), PI / 4, Q(3, 2), 8, (-2, 5))])
def _(f, a, b, d, hi, y):
    a, d = Q(a), Q(d)
    M, mm = rat(d + a), rat(d - a)
    p = lambda u, v: f"${pr(u, v)}$"
    how = f"$d = \\frac{{{M} + ({mm})}}{{2}} = {rat(d)}$, $A = {M} - {neg(rat(d))} = {rat(a)}$." if d - a < 0 else f"$d = \\frac{{{M} + {mm}}}{{2}} = {rat(d)}$, $A = {M} - {neg(rat(d))} = {rat(a)}$."
    return P("Зурагт амплитуд нь $A$, дундаж шугам нь $y = d$ байх долгионыг өгчээ. $(A,\\ d)$ хосыг бичээрэй.", "The figure shows a wave with amplitude $A$ and midline $y = d$. Write the pair $(A,\\ d)$.",
             p(a, d), [(p(2 * a, d), "whole-swing"), (p(a, 0), "midline", ("Дундаж шугам $x$ тэнхлэгтэй давхцахгүй байна.", "The midline is not the $x$-axis here.")), (p(d + a, d), "arith", ("Эхний тоо нь хамгийн их утга. Амплитудыг дундаж шугамаас хэмжинэ.", "The first number is the highest value. The amplitude is measured from the midline."))],
             (f"Хамгийн их утга ${M}$, хамгийн бага утга ${mm}$. {how}", f"The highest value is ${M}$ and the lowest is ${mm}$. {how}"),
             ("Хамгийн их ба хамгийн бага утгыг графикаас уншаарай.", "Read the highest and the lowest value from the graph."), [f"Eq(({ss(d+a)}-{ss(d-a)})/2, {ss(a)})", f"Eq(({ss(d+a)}+{ss(d-a)})/2, {ss(d)})"],
             fig=gf([wf(a, f, b, d)], 0, hi, 1, y, pi=False))


B2 = [("5 - 2\\sin x", "0 \\le x \\le \\pi", 1, 5, [(7, ("Ингэхийн тулд $\\sin x = -1$ байх хэрэгтэй. Өгсөн завсарт синус сөрөг болохгүй.", "That needs $\\sin x = -1$, but the sine is never negative in this interval.")), (3, ("Энэ нь хамгийн бага утга.", "That is the least value.")), (2, ("Энэ нь амплитуд.", "That is the amplitude."))],
       ("Энэ завсарт $0 \\le \\sin x \\le 1$. $5$-аас хасах тоо $\\sin x = 0$ үед хамгийн бага: $5 - 2 \\cdot 0 = 5$.", "Here $0 \\le \\sin x \\le 1$. The least is taken away from $5$ when $\\sin x = 0$: $5 - 2 \\cdot 0 = 5$."), ["Eq(5-2*sin(0), 5)", "sin(pi/2) > 0"]),
      ("4\\cos x - 1", "0 \\le x \\le \\frac{\\pi}{2}", 0, -1, [(-5, ("Ингэхийн тулд $\\cos x = -1$ байх хэрэгтэй. Өгсөн завсарт косинус сөрөг болохгүй.", "That needs $\\cos x = -1$, but the cosine is never negative in this interval.")), (3, ("Энэ нь хамгийн их утга.", "That is the greatest value.")), (4, ("Энэ нь амплитуд.", "That is the amplitude."))],
       ("Энэ завсарт $\\cos x$ нь $1$-ээс $0$ хүртэл буурна. Хамгийн бага утга $4 \\cdot 0 - 1 = -1$.", "In this interval $\\cos x$ falls from $1$ to $0$. The least value is $4 \\cdot 0 - 1 = -1$."), ["Eq(4*cos(pi/2)-1, -1)", "cos(pi/4) > 0"]),
      ("3 + 2\\sin x", "\\pi \\le x \\le 2\\pi", 1, 3, [(5, ("Ингэхийн тулд $\\sin x = 1$ байх хэрэгтэй. Өгсөн завсарт синус эерэг болохгүй.", "That needs $\\sin x = 1$, but the sine is never positive in this interval.")), (1, ("Энэ нь хамгийн бага утга.", "That is the least value.")), (2, ("Энэ нь амплитуд.", "That is the amplitude."))],
       ("Энэ завсарт $-1 \\le \\sin x \\le 0$. Хамгийн их утга $3 + 2 \\cdot 0 = 3$.", "Here $-1 \\le \\sin x \\le 0$. The greatest value is $3 + 2 \\cdot 0 = 3$."), ["Eq(3+2*sin(pi), 3)", "sin(3*pi/2) < 0"])]


@B.kind("recall", 2, [0, 1, 2])
def _(i):
    e, iv, big_, v, w, why, chk = B2[i]
    return P(f"${iv}$ завсарт $y = {e}$ функцийн {'хамгийн их' if big_ else 'хамгийн бага'} утгыг олоорой.", f"Find the {'greatest' if big_ else 'least'} value of $y = {e}$ for ${iv}$.",
             f"${v}$", [(f"${t}$", "arith", fb) for t, fb in w], why, ("Долгионы зөвхөн энэ завсарт байгаа хэсгийг зураарай.", "Sketch only the part of the wave that lies in this interval."), chk)


@B.kind("reverse", 2, [("sin", 3, 0), ("cos", 2, -1), ("sin", 4, 5)])
def _(f, a, t):
    k2 = lambda p, q: f"$k = {p},\\ k = {q}$"
    ln = ("$x$ тэнхлэгт", "the $x$-axis") if t == 0 else (f"$y = {t}$ шулуунд", f"the line $y = {t}$")
    return P(f"$y = {a}\\{f} x + k$ функцийн график {ln[0]} хүрэх боловч түүнийг огтлохгүй. $k$-гийн бүх утгыг олоорой.", f"The graph of $y = {a}\\{f} x + k$ touches {ln[1]} but does not cross it. Find all values of $k$.",
             k2(t - a, t + a), [(f"$k = {t+a}$", "arith", ("Долгион шулуунд доороос нь ч хүрч болно. Өөр нэг утга бий.", "The wave can also touch the line from below. There is one more value.")), (f"$k = {t-a}$", "arith", ("Долгион шулуунд дээрээс нь ч хүрч болно. Өөр нэг утга бий.", "The wave can also touch the line from above. There is one more value.")), (f"$k = {t}$", "midline", ("Ингэвэл энэ шулуун дундаж шугам болж, долгион түүнийг огтолно.", "Then the line is the midline and the wave crosses it.")), (k2(t - 2 * a, t + 2 * a), "whole-swing")],
             (f"Хамгийн их утга $k + {a}$, хамгийн бага утга $k - {a}$. Хотгороороо хүрвэл $k - {a} = {t}$, $k = {t+a}$. Оргилоороо хүрвэл $k + {a} = {t}$, $k = {t-a}$.", f"The highest value is $k + {a}$ and the lowest is $k - {a}$. If a trough touches, $k - {a} = {t}$ and $k = {t+a}$. If a peak touches, $k + {a} = {t}$ and $k = {t-a}$."),
             ("Долгион шулуунд ямар цэгээрээ хүрэх вэ?", "What points of the wave can touch the line?"), [f"Eq({t+a}-{a}, {t})", f"Eq({t-a}+{a}, {t})"])


@B.kind("find-the-mistake", 2, [(2, 3, ("Номин", "Nomin")), (3, -1, ("Тэмүүлэн", "Temuulen")), (4, 1, ("Хулан", "Khulan"))])
def _(a, d, nm):
    iq = lambda p, q: f"${p} \\le y \\le {q}$"
    e = wv(a, "sin", 1, d)
    return P(f"$y = {e}$ функцийн утгын мужийг {nm[0]} {iq(a*(d-1), a*(d+1))} гэж олжээ. Тэр $y = {a}(\\sin x {sg(d)})$ гэж бодсон байна. Зөв утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.",
             f"{nm[1]} found the range of $y = {e}$ as {iq(a*(d-1), a*(d+1))}, working as if it were $y = {a}(\\sin x {sg(d)})$. Write the correct range as a double inequality.",
             iq(d - a, d + a), [(iq(a * (d - 1), a * (d + 1)), "order", ("Энэ нь бодлогод өгсөн буруу хариу. Эхлээд үржүүлж, дараа нь нэмнэ эсвэл хасна.", "That is the wrong answer given in the problem. Multiply first, then add or subtract.")), (iq(-a, a), "midline", ("Дундаж шугамын шилжилтийг тооцоогүй байна.", "The shift of the midline is missing.")), (iq(d - 1, d + 1), "arith", ("Амплитудыг тооцоогүй байна.", "The amplitude is missing."))],
             (f"$-1 \\le \\sin x \\le 1$-ийг эхлээд ${a}$ дахин авна: $-{a} \\le {a}\\sin x \\le {a}$. Дараа нь ${abs(d)}$-{W(abs(d), 'acc').rsplit('-', 1)[1]} {'нэмнэ' if d > 0 else 'хасна'}: ${d-a} \\le y \\le {d+a}$.", f"Start from $-1 \\le \\sin x \\le 1$ and multiply by ${a}$ first: $-{a} \\le {a}\\sin x \\le {a}$. Then {'add' if d > 0 else 'subtract'} ${abs(d)}$: ${d-a} \\le y \\le {d+a}$."),
             ("$\\sin x = 1$ үед $y$ хэд болох вэ?", "What is $y$ when $\\sin x = 1$?"), [f"Eq({a}*sin(-pi/2)+({d}), {d-a})", f"Eq({a}*sin(pi/2)+({d}), {d+a})"])


B5 = [("3\\sin x - 1", (0, 4), [((2, 4), ("Зөвхөн захын хоёр утгын модулийг авчээ. Модулийн доторх илэрхийлэл $0$ болж чадна.", "Only the two end values were used. The expression inside can also be $0$.")), ((-4, 2), ("Модулийг тооцоогүй байна. Модуль сөрөг байдаггүй.", "The absolute value is missing. It is never negative.")), ((0, 2), ("$\\sin x = -1$ үеийг шалгаарай.", "Check $\\sin x = -1$."))],
       ("$3\\sin x - 1$ нь $-4$ ба $2$-ын хоорондох бүх утгыг авна. Дунд нь $0$ байгаа тул модулийн хамгийн бага утга $0$, хамгийн их утга $|-4| = 4$.", "$3\\sin x - 1$ takes every value from $-4$ to $2$. This includes $0$, so the least absolute value is $0$ and the greatest is $|-4| = 4$."), ["Eq(Abs(3*sin(-pi/2)-1), 4)", "Abs(3*sin(pi/2)-1) < 4", "3*sin(pi/2)-1 > 0"]),
      ("2\\cos x + 5", (3, 7), [((0, 7), ("$2\\cos x + 5$ хэзээ ч $0$ болохгүй.", "$2\\cos x + 5$ is never $0$.")), ((5, 7), ("$\\cos x$ сөрөг байж болно.", "$\\cos x$ can be negative.")), ((0, 2), ("Нэмсэн $5$-ыг тооцоогүй байна.", "The added $5$ is missing."))],
       ("$2\\cos x + 5$ нь $3$ ба $7$-гийн хооронд, өөрөөр хэлбэл үргэлж эерэг. Иймд модуль юуг ч өөрчлөхгүй.", "$2\\cos x + 5$ runs from $3$ to $7$, so it is always positive and the absolute value changes nothing."), ["Eq(2*cos(pi)+5, 3)", "Eq(2*cos(0)+5, 7)"]),
      ("4\\sin x + 3", (0, 7), [((1, 7), ("Зөвхөн захын хоёр утгын модулийг авчээ. Модулийн доторх илэрхийлэл $0$ болж чадна.", "Only the two end values were used. The expression inside can also be $0$.")), ((-1, 7), ("Модулийг тооцоогүй байна. Модуль сөрөг байдаггүй.", "The absolute value is missing. It is never negative.")), ((3, 7), ("$\\sin x$ сөрөг байж болно.", "$\\sin x$ can be negative."))],
       ("$4\\sin x + 3$ нь $-1$ ба $7$-гийн хоорондох бүх утгыг авна. Дунд нь $0$ байгаа тул модулийн хамгийн бага утга $0$, хамгийн их утга $7$.", "$4\\sin x + 3$ takes every value from $-1$ to $7$. This includes $0$, so the least absolute value is $0$ and the greatest is $7$."), ["Eq(Abs(4*sin(pi/2)+3), 7)", "4*sin(-pi/2)+3 < 0"])]


@B.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, v, w, why, chk = B5[i]
    iq = lambda t: f"${t[0]} \\le y \\le {t[1]}$"
    return P(f"$y = |{e}|$ функцийн утгын мужийг давхар тэнцэтгэл бишээр бичээрэй.", f"Write the range of $y = |{e}|$ as a double inequality.",
             iq(v), [(iq(t), "arith", fb) for t, fb in w], why, ("Эхлээд модулийн доторх илэрхийллийн утгын мужийг олоорой.", "First find the range of the expression inside the absolute value."), chk)


# a weight that stretches its spring by x hangs with period 2 pi sqrt(x/g): 2 s means 1 m, so longer periods are not real
@B.kind("figure", 3, [(35, 45, Q(1), 3, 2), (20, 40, Q(2), 7, 4), (10, 30, Q(8, 5), 4, Q(16, 5))])
def _(lo, hi, T, t, xm):
    s, n = hi - lo, 2 * t / T
    assert n.q == 1
    n, half = int(n), dec_(T / 2)
    v = s * n
    cm = lambda q: (f"${rat(q)}$ см", f"${rat(q)}$ cm")
    f = wf(Q(s, 2), "cos", 2 * PI / T, Q(hi + lo, 2))
    fg = tuple(gf([f], 0, xm, T / 2, (lo - 5, hi + 5), pi=False, ys=5, h=4.6, names=(("t, с", "t, s")[k], ("h, см", "h, cm")[k])) for k in (0, 1))
    return P(f"Пүрш дээр өлгөсөн ачаа дээш доош хэлбэлзэнэ. Зурагт ачааны шалнаас дээших өндөр $h$ хугацаа $t$-ээс хэрхэн хамаарахыг харуулжээ. Ачаа эхний ${t}$ секундэд нийт хэдэн сантиметр зам туулах вэ?", f"A weight on a spring moves up and down. The graph shows its height $h$ above the floor at time $t$. How many centimetres does the weight travel in total in the first ${t}$ seconds?",
             cm(v), [(cm(Q(v, 2)), "half-period", ("Нэг бүтэн хэлбэлзэлд ачаа бүтэн зайг доошоо нэг, дээшээ нэг удаа туулна.", "In one full swing the weight covers the whole distance once down and once up.")), (cm(2 * v), "arith", ("Зам хоёр дахин их гарчээ. Оргилоос хотгор хүртэлх зайг дахин уншаарай.", "This is twice the real path. Read the distance from a peak to a trough again.")), (cm(hi * n), "arith", ("Туулсан зам нь өндрөөс биш, өндрүүдийн ялгавраас бүрдэнэ.", "The path is made of differences of height, not of heights.")), (cm(v + s), "count", ("Нэг хагас үеийг илүү тоолжээ.", "One half period too many was counted."))],
             (f"Ачаа ${hi}$ ба ${lo}$ см өндрийн хооронд хөдөлж, хагас үе болох ${half}$ секундэд ${s}$ см туулна. ${t} \\div {half} = {n}$ тул нийт ${n} \\cdot {s} = {v}$ см.", f"The weight moves between ${hi}$ and ${lo}$ cm, and covers ${s}$ cm in half a period, ${half}$ s. Since ${t} \\div {half} = {n}$, the total is ${n} \\cdot {s} = {v}$ cm."),
             ("Ачаа оргилоос хотгор хүртэл хэдэн сантиметр, хэдэн секунд явах вэ?", "How many centimetres and how many seconds is it from a peak to a trough?"), [f"Eq(({hi}-{lo})*{t}/({ss(T)}/2), {v})"], fig=fg)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Үе", "The period"),
         ("$b$ нь $2\\pi$ урттай завсарт хэдэн долгион багтахыг хэлнэ.", "$b$ tells how many waves fit into a length of $2\\pi$."),
         ("$y = \\sin bx$ ба $y = \\cos bx$ функцийн үеийг тэгшитгэлээс, графикаас олж, $b$-г сэргээх.", "Find the period of $y = \\sin bx$ and $y = \\cos bx$ from the equation or the graph, and work back to $b$."),
         ("$T = \\frac{2\\pi}{b}$, $b > 0$. $T$ нь үе буюу нэг бүтэн долгионы урт. Оргилоос дараагийн хотгор хүртэл $\\frac{T}{2}$.", "$T = \\frac{2\\pi}{b}$, $b > 0$, where $T$ is the period, the length of one whole wave. From a peak to the next trough it is $\\frac{T}{2}$."))


@C.kind("stripped-drill", 1, [("sin", Q(5), 4), ("cos", Q(1, 3), 12), ("sin", Q(3, 2), 8)])
def _(f, b, n):
    v = b * n / 2
    return P(f"$0 \\le x \\le {n}\\pi$ завсарт $y = {fn(f, b)}$ функцийн хэдэн бүтэн долгион багтах вэ?", f"How many whole waves of $y = {fn(f, b)}$ fit into $0 \\le x \\le {n}\\pi$?",
             m(v), [(m(Q(n, 2)), "arith", (f"Энэ нь $y = \\{f} x$ функцийн долгионы тоо. Энд $x$-ийн коэффициент өөр.", f"That is the number of waves of $y = \\{f} x$. Here $x$ has another coefficient.")), (m(b), "b-as-period", ("Энэ нь зөвхөн $2\\pi$ урттай завсарт багтах тоо.", "That is only the number in a length of $2\\pi$.")), (m(b * n), "half-period", ("$x$-ийн коэффициент нь $\\pi$ биш, $2\\pi$ урттай завсарт багтах долгионы тоо.", "The coefficient of $x$ is the number of waves in a length of $2\\pi$, not of $\\pi$."))],
             (f"Үе $2\\pi \\div {L(b)} = {L(2*PI/b)}$. ${n}\\pi \\div {L(2*PI/b)} = {L(v)}$.", f"The period is $2\\pi \\div {L(b)} = {L(2*PI/b)}$, and ${n}\\pi \\div {L(2*PI/b)} = {L(v)}$."),
             ("Нэг долгионы уртыг эхэлж олоорой.", "First find the length of one wave."), [f"Eq({n}*pi/(2*pi/{ss(b)}), {ss(v)})"])


@C.kind("figure", 2, [("sin", Q(1, 8), Q(1, 8), Q(1, 4), Q(1, 4), 1), ("cos", Q(1, 3), Q(1, 6), Q(1, 3), Q(1, 2), -1), ("sin", Q(3, 4), Q(1, 4), Q(3, 4), Q(3, 4), -1)])
def _(f, xa, st, hi, g, ya):
    b = 2 * g / xa
    fb = lambda t: (("$A$ цэг хүртэлх зайг бүтэн үе гэж авчээ.", "The distance to $A$ was taken as the whole period.") if t == 1 else
                    (f"$A$ цэг хүртэлх зайг үеийн ${rat(t)}$ хэсэг гэж авчээ. Долгионы хэлбэрийг дахин хараарай.", f"The distance to $A$ was taken as ${rat(t)}$ of the period. Look at the shape of the wave again."))
    return P(f"Зурагт $y = \\{f} bx$ функцийн графикийн эхний хэсгийг өгчээ. $b > 0$ ба $A$ нь {'оргил' if ya > 0 else 'хотгор'}. $b$-г олоорой.", f"The figure shows the first part of the graph of $y = \\{f} bx$, where $b > 0$. The point $A$ is a {'peak' if ya > 0 else 'trough'}. Find $b$.",
             m(b), [(m(2 * t / xa), "half-period", fb(t)) for t in (Q(1), Q(1, 2), Q(1, 4), Q(3, 4)) if t != g],
             (f"$x = 0$-ээс $A$ цэг хүртэл үеийн ${rat(g)}$ хэсэг байна. Үе ${L(xa*PI)} \\div {rat(g)} = {L(xa*PI/g)}$, $b = 2\\pi \\div {L(xa*PI/g)} = {L(b)}$.", f"From $x = 0$ to $A$ is ${rat(g)}$ of the period. The period is ${L(xa*PI)} \\div {rat(g)} = {L(xa*PI/g)}$, so $b = 2\\pi \\div {L(xa*PI/g)} = {L(b)}$."),
             ("$x = 0$-ээс $A$ цэг хүртэл бүтэн долгионы хэдэн хэсэг зурагдсан бэ?", "What part of a whole wave has been drawn from $x = 0$ to $A$?"), [f"Eq({f}({ss(b)}*{ss(xa*PI)}), {ya})", f"Eq({ss(b)}*{ss(xa*PI)}, 2*pi*{ss(g)})"],
             fig=gf([wf(1, f, b)], 0, hi, st, (-2, 2), pts={"A": (xa, ya)}, h=4.4))


@C.kind("compare", 2, [(("sin", 1, Q(3)), ("sin", 5, Q(1)), ("cos", 1, PI)), (("sin", 1, PI / 8), ("sin", 7, Q(2)), ("cos", 1, Q(1, 2))), (("cos", 3, PI / 10), ("sin", 1, Q(1, 3)), ("sin", 9, 2 * PI))])
def _(*w):
    T = dict(zip("pqr", (2 * PI / sp.sympify(z[2]) for z in w)))
    a, b, c = sorted("pqr", key=lambda k: float(T[k]))
    ch = lambda *q: "$" + " < ".join(q) + "$"
    e = [f"$y = {wv(k, f, z)}$" for f, k, z in w]
    how = ", ".join(f"${k} = {L(t)}" + (f" \\approx {float(t):.1f}$" if t.has(PI) else "$") for k, t in T.items()) + "."
    return P(f"$p$, $q$, $r$ нь харгалзан {e[0]}, {e[1]}, {e[2]} функцийн үе. $p$, $q$, $r$-ийг $<$ тэмдгээр өсөх дарааллаар бичээрэй. $\\pi \\approx 3.14$.", f"Let $p$, $q$, $r$ be the periods of {e[0]}, {e[1]} and {e[2]}, in that order. Write $p$, $q$, $r$ in increasing order with $<$ signs. $\\pi \\approx 3.14$.",
             ch(a, b, c), [(ch(*z), "order") for z in ((c, b, a), (a, c, b), (b, a, c))], (how,) * 2, ("Үе амплитудаас хамаарахгүй. Гурван үеийг тооцоолоорой.", "The period does not depend on the amplitude. Work out the three periods."),
             [f"{ss(T[a])} < {ss(T[b])}", f"{ss(T[b])} < {ss(T[c])}"])


@C.kind("figure", 2, [(3, 9 * PI), (4, 2 * PI), (2, sp.Integer(16))])
def _(n, D):
    T = D / n
    b = 2 * PI / T
    return P(f"Зурагт $y = \\sin bx$ функцийн графикийг өгчээ. $b > 0$. $A$, $B$ оргилын хоорондох зай ${L(D)}$. $b$-г олоорой.", f"The figure shows the graph of $y = \\sin bx$ with $b > 0$. The distance between the peaks $A$ and $B$ is ${L(D)}$. Find $b$.",
             m(b), [(m(2 * PI * (n + 1) / D), "arith", (f"Оргилын тоогоор хуваажээ. ${n+1}$ оргилын хооронд ${n}$ үе байна.", f"The distance was divided by the number of peaks. Between ${n+1}$ peaks there are ${n}$ periods.")), (m(2 * PI / D), "half-period", ("$A$, $B$-ийн хооронд нэг биш, хэд хэдэн үе байна.", "There is more than one period between $A$ and $B$.")), (m(T), "b-as-period", ("Энэ нь үе. $b$-г олох үлджээ.", "That is the period. It is still left to find $b$."))],
             (f"$A$-аас $B$ хүртэл ${n}$ үе байна. Үе ${L(D)} \\div {n} = {L(T)}$, $b = 2\\pi \\div {L(T)} = {L(b)}$.", f"From $A$ to $B$ there are ${n}$ periods. The period is ${L(D)} \\div {n} = {L(T)}$, so $b = 2\\pi \\div {L(T)} = {L(b)}$."),
             ("Дараалсан хоёр оргилын хооронд яг нэг үе байна.", "Between two neighbouring peaks there is exactly one period."), [f"Eq({n}*2*pi/{ss(b)}, {ss(D)})"],
             fig=gf([wf(1, "sin", 2 * PI)], 0, n + 1, 1, (-1, 1), pi=False, nox=True, noy=True, pts={"A": (Q(1, 4), 1), "B": (n + Q(1, 4), 1)}, h=2.6, ys=2))


@C.kind("multi-step", 3, [(Q(4), Q(6)), (Q(1, 2), Q(1, 3)), (Q(3, 2), Q(5, 2))])
def _(b, c):
    T, U = 2 / b, 2 / c
    V = Q(int(sp.ilcm(T.p * U.q, U.p * T.q)), T.q * U.q)
    how = f"${V/T} \\cdot {L(T*PI)} = {V/U} \\cdot {L(U*PI)} = {L(V*PI)}$."
    return P(f"$y = {fn('sin', b)}$ ба $y = {fn('sin', c)}$ функцийн графикууд $x = 0$ дээр $x$ тэнхлэгийг хоёулаа өсөж огтолно. Хоёр график тэнхлэгийг нэг цэгт ингэж хоёулаа өсөж дахин огтлох хамгийн бага $x > 0$ утгыг олоорой.", f"At $x = 0$ the graphs of $y = {fn('sin', b)}$ and $y = {fn('sin', c)}$ both cross the $x$-axis going up. Find the smallest $x > 0$ at which both graphs again cross the axis at the same point going up.",
             m(V * PI), [(m(V * PI / 2), "half-period", ("Энд хоёр график тэнхлэг дээр давхцах ч дор хаяж нэг нь буурч байна.", "Both graphs are on the axis there, but at least one of them is going down.")), (m((T + U) * PI), "arith", ("Үеүүдийг нэмэхгүй. Хоёр үе хоёулаа бүхэл тоо удаа багтах зайг олно.", "Do not add the periods. Look for a length that holds a whole number of both periods.")), (m(max(T, U) * PI), "arith", ("Энд зөвхөн нэг график шинэ долгион эхэлнэ.", "Only one of the graphs starts a new wave there.")), (m(min(T, U) * PI), "arith", ("Энд зөвхөн нэг график шинэ долгион эхэлнэ.", "Only one of the graphs starts a new wave there."))],
             (f"Үе нь ${L(T*PI)}$ ба ${L(U*PI)}$. Хоёр үе хоёулаа бүхэл тоо удаа багтах хамгийн бага зайг олно: {how}", f"The periods are ${L(T*PI)}$ and ${L(U*PI)}$. Find the smallest length that holds a whole number of both: {how}"),
             ("График тэнхлэгийг өсөж огтлох цэгүүд хоорондоо яг нэг үеийн зайтай.", "The points where a graph crosses the axis going up are exactly one period apart."), [f"Eq(Mod({ss(b)}*{ss(V)}, 2), 0)", f"Eq(Mod({ss(c)}*{ss(V)}, 2), 0)", f"Eq(gcd({V/T}, {V/U}), 1)"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Фазын шилжилт", "Phase shift"),
         ("Шилжилтийг уншихын өмнө $b$-г хаалтнаас гаргана.", "Take $b$ out of the bracket before you read the shift."),
         ("$y = a\\sin(b(x - c)) + d$ графикийг $y = \\sin x$ графикаас гаргаж авах, шилжилтийг тэгшитгэл ба графикаас унших.", "Get the graph of $y = a\\sin(b(x - c)) + d$ from $y = \\sin x$ and read the shift from an equation or a graph."),
         ("$c > 0$ бол баруун тийш, $c < 0$ бол зүүн тийш шилжинэ. $\\sin(bx - k) = \\sin\\left(b\\left(x - \\frac{k}{b}\\right)\\right)$.", "The shift is to the right for $c > 0$ and to the left for $c < 0$. $\\sin(bx - k) = \\sin\\left(b\\left(x - \\frac{k}{b}\\right)\\right)$."))


@D.kind("stripped-drill", 1, [("sin", Q(3), Q(-1, 2)), ("cos", Q(2), Q(1, 3)), ("sin", Q(1, 2), Q(-1, 4))])
def _(f, b, k):
    c = -k / b
    ins = f"{arg(b)} {'-' if k < 0 else '+'} {L(abs(k)*PI)}"
    return P(f"$y = \\{f}{brk(ins)}$ функцийн хаалт доторх илэрхийллийг $b(x - c)$ хэлбэрээр бичнэ. $c$-г олоорой.", f"The expression inside the bracket of $y = \\{f}{brk(ins)}$ is written in the form $b(x - c)$. Find $c$.",
             m(c * PI), [(m(-k * PI), "not-factored", ("Тогтмол тоог $b$-д хуваагаагүй байна.", "The constant was not divided by $b$.")), (m(-k * b * PI), "not-factored", ("Тогтмол тоог $b$-ээр үржүүлжээ. Хуваах ёстой.", "The constant was multiplied by $b$. It must be divided.")), (m(-c * PI), "inside-sign", ("Тэмдэг эсрэг байна. Хаалт $x = c$ үед тэг болох ёстой.", "The sign is wrong. The bracket must be zero at $x = c$."))],
             (f"${ins} = {L(b)}{brk(mi(c*PI))}$, $c = {L(c*PI)}$.",) * 2,
             ("Хаалт доторх илэрхийлэл ямар $x$-д тэг болох вэ?", "For what $x$ is the inside of the bracket zero?"), [f"Eq({ss(b)}*{ss(c*PI)} + {ss(k*PI)}, 0)"])


@D.kind("figure", 2, [(Q(1, 3), Q(1, 6)), (Q(3, 4), Q(1, 4)), (Q(-1, 4), Q(1, 4))])
def _(s, st):
    c = s + Q(1, 2)
    t = f"\\sin{brk(mi(s*PI))}"
    pk = ("Косинус оргилоосоо эхэлдэг.", "A cosine starts at a peak.")
    return P(f"Зурагт $y = {t}$ функцийн графикийг өгчээ. Яг энэ графикийг $y = \\cos(x - c)$ гэж бичиж болно. $0 < c < 2\\pi$ бол $c$-г олоорой.", f"The figure shows the graph of $y = {t}$. The same graph can be written as $y = \\cos(x - c)$. Find $c$ if $0 < c < 2\\pi$.",
             m(c * PI), [(m((s % 2) * PI), "arith", ("Энд график тэнхлэгийг өсөж огтолно. " + pk[0], "There the graph crosses the axis going up. " + pk[1])), (m((s + 1) * PI), "arith", ("Энд график тэнхлэгийг буурч огтолно. " + pk[0], "There the graph crosses the axis going down. " + pk[1])), (m((s + Q(3, 2)) % 2 * PI), "arith", ("Энд график хотгортой. " + pk[0], "There the graph has a trough. " + pk[1]))],
             (f"Графикийн оргил $x = {L(c*PI)}$ дээр байна. $y = \\cos x$ функцийн оргил $x = 0$ дээр байдаг. Тиймээс график нь баруун тийш шилжсэн косинус бөгөөд $c = {L(c*PI)}$.", f"The graph has a peak at $x = {L(c*PI)}$. The graph of $y = \\cos x$ has a peak at $x = 0$. So this is a cosine moved to the right, with $c = {L(c*PI)}$."),
             ("Косинус оргилоосоо эхэлдэг. Зураг дээр оргил хаана байна вэ?", "The cosine starts at a peak. Where is a peak in the figure?"), [f"Eq(sin({ss(c*PI)}-{ss(s*PI)}), 1)", f"Eq(simplify(sin(pi/7-{ss(s*PI)})-cos(pi/7-{ss(c*PI)})), 0)"],
             fig=gf([wf(1, "sin", 1, 0, s * PI)], 0, 2, st, (-1, 1), h=4, every=2 if st == Q(1, 6) else 1))


@D.kind("figure", 3, [(Q(1, 2), 1, 3, Q(2), Q(1, 6), 1), (Q(3, 2), -1, 2, Q(3), Q(-1, 4), 5), (Q(1), 0, 4, Q(1, 2), Q(1, 2), -2)])
def _(x, y, a, b, c, d):
    X_, Y_ = x / b + c, a * y + d
    p = lambda u, v: f"${pr(u * PI, v)}$"
    how = f"${L(b)}{brk(mi(c*PI))} = {L(x*PI)}$, $x = {L(X_*PI)}$"
    ho2 = f"${a} \\cdot {neg(str(y))} {sg(d)} = {Y_}$"
    return P(f"Зурагт $y = \\sin x$ график дээрх $A$ цэгийг өгчээ. Энэ графикийг хувиргаж $y = {sh(a, 'sin', b, c*PI, d)}$ график гаргав. $A$ цэг ямар цэгт очсон бэ?", f"The figure shows the point $A$ on the graph of $y = \\sin x$. This graph was transformed into the graph of $y = {sh(a, 'sin', b, c*PI, d)}$. To what point did $A$ go?",
             p(X_, Y_), [(p(x * b + c, Y_), "b-as-period", ("$x$-ийг $b$-ээр үржүүлжээ. $x$ координат $b$-д хуваагдана.", "$x$ was multiplied by $b$. The $x$-coordinate is divided by $b$.")), (p(x / b - c, Y_), "inside-sign"), (p((x + c) / b, Y_), "not-factored", ("Шилжилтийг бас $b$-д хуваажээ. Эхлээд хувааж, дараа нь шилжүүлнэ.", "The shift was divided by $b$ as well. Divide first, then shift."))],
             (f"$A{pr(x*PI, y)}$. Шинэ $x$: {how}. Шинэ $y$: {ho2}.", f"$A{pr(x*PI, y)}$. New $x$: {how}. New $y$: {ho2}."),
             ("Хаалт доторх илэрхийлэл $A$ цэгийн $x$ координаттай тэнцэх ёстой.", "The inside of the bracket must equal the $x$-coordinate of $A$."), [f"Eq({ss(b)}*({ss(X_*PI)}-{ss(c*PI)}), {ss(x*PI)})", f"Eq({a}*sin({ss(b)}*({ss(X_*PI)}-{ss(c*PI)}))+({d}), {Y_})"],
             fig=gf([wf(1, "sin", 1)], 0, 2, Q(1, 2), (-2, 2), pts={"A": (x, y)}, h=4.4))


@D.kind("find-the-mistake", 2, [("sin", Q(2), Q(1, 3), ("Батбаяр", "Batbayar")), ("cos", Q(3), Q(-1, 6), ("Ундрах", "Undrakh")), ("sin", Q(1, 2), Q(1), ("Тэлмэн", "Telmen"))])
def _(f, b, c, nm):
    ins = lambda k: f"\\{f}{brk(arg(b) + (' - ' if k > 0 else ' + ') + L(abs(k)*PI))}"
    w = ("баруун", "right") if c > 0 else ("зүүн", "left")
    return P(f"{nm[0]} $y = {fn(f, b)}$ графикийг {w[0]} тийш ${L(abs(c)*PI)}$ нэгж шилжүүлээд $y = {ins(c)}$ гэж бичжээ. Зөв тэгшитгэлийг бичээрэй.", f"{nm[1]} moved the graph of $y = {fn(f, b)}$ to the {w[1]} by ${L(abs(c)*PI)}$ and wrote $y = {ins(c)}$. Write the correct equation.",
             y_(ins(b * c)), [(y_(ins(c)), "not-factored", (f"Энэ нь бодлогод өгсөн буруу тэгшитгэл. Ингэвэл график ${L(abs(c/b)*PI)}$ нэгж шилжинэ.", f"That is the wrong equation from the problem. It moves the graph by ${L(abs(c/b)*PI)}$.")), (y_(ins(-b * c)), "inside-sign"), (y_(ins(c / b)), "not-factored", ("Шилжилтийг $x$-ийн коэффициентэд хуваажээ. Хаалтыг нээхэд харин үржигдэнэ.", "The shift was divided by the coefficient of $x$. Opening the bracket multiplies it."))],
             (f"$x$-ийн оронд ${mi(c*PI)}$ бичнэ: $y = {sh(1, f, b, c*PI)} = {ins(b*c)}$.", f"Replace $x$ by ${mi(c*PI)}$: $y = {sh(1, f, b, c*PI)} = {ins(b*c)}$."),
             (f"$x$-ийн оронд бүтэн ${mi(c*PI)}$ илэрхийллийг орлуулаад хаалтыг нээгээрэй.", f"Put the whole expression ${mi(c*PI)}$ in place of $x$ and open the bracket."), [f"Eq(simplify({f}({ss(b)}*(pi/7-{ss(c*PI)}))-{f}({ss(b)}*pi/7-{ss(b*c*PI)})), 0)"])


D5 = [("\\cos 3x", "\\sin 3x", Q(1, 6), [(Q(1, 2), ("Энэ нь $\\cos x$-ийг $\\sin x$ болгох шилжилт. Энд үе гурав дахин богино.", "That is the shift that turns $\\cos x$ into $\\sin x$. Here the period is a third as long.")), (Q(1, 3), ("Хагас үеэр шилжихэд оргил нь хотгорын байранд очно. Гарах график нь $y = -\\cos 3x$.", "A shift by half a period takes a peak to the place of a trough. It gives $y = -\\cos 3x$.")), (Q(2, 3), ("Бүтэн үеэр шилжихэд график өөрчлөгдөхгүй.", "A shift by a whole period does not change the graph."))], "cos(3*(X))", "sin(3*(X))",
       ("$y = \\cos 3x$ графикийн оргил $x = 0$ дээр, $y = \\sin 3x$ графикийн анхны оргил $x = \\frac{\\pi}{6}$ дээр байна. Шилжилт $\\frac{\\pi}{6}$.", "$y = \\cos 3x$ has a peak at $x = 0$ and $y = \\sin 3x$ has its first peak at $x = \\frac{\\pi}{6}$. The shift is $\\frac{\\pi}{6}$.")),
      ("\\cos 2x", "\\sin 2x", Q(1, 4), [(Q(1, 2), ("Энэ нь $\\cos x$-ийг $\\sin x$ болгох шилжилт. Энд үе хоёр дахин богино.", "That is the shift that turns $\\cos x$ into $\\sin x$. Here the period is half as long.")), (Q(3, 4), ("Ингэвэл оргил нь синусын хотгорын байранд очно.", "This takes a peak to the place of a trough of the sine.")), (Q(1), ("Бүтэн үеэр шилжихэд график өөрчлөгдөхгүй.", "A shift by a whole period does not change the graph."))], "cos(2*(X))", "sin(2*(X))",
       ("$y = \\cos 2x$ графикийн оргил $x = 0$ дээр, $y = \\sin 2x$ графикийн анхны оргил $x = \\frac{\\pi}{4}$ дээр байна. Шилжилт $\\frac{\\pi}{4}$.", "$y = \\cos 2x$ has a peak at $x = 0$ and $y = \\sin 2x$ has its first peak at $x = \\frac{\\pi}{4}$. The shift is $\\frac{\\pi}{4}$.")),
      ("\\sin\\frac{x}{2}", "\\cos\\frac{x}{2}", Q(3), [(Q(1), ("Энэ хэмжээгээр зүүн тийш шилжүүлэхэд таарна. Баруун тийш шилжүүлэхэд өөр зай хэрэгтэй.", "This works for a shift to the left. To the right the distance is different.")), (Q(3, 2), ("Энэ нь $\\sin x$-ийг $\\cos x$ болгох шилжилт. Энд үе хоёр дахин урт.", "That is the shift that turns $\\sin x$ into $\\cos x$. Here the period is twice as long.")), (Q(4), ("Бүтэн үеэр шилжихэд график өөрчлөгдөхгүй.", "A shift by a whole period does not change the graph."))], "sin((X)/2)", "cos((X)/2)",
       ("Үе $4\\pi$. $y = \\sin\\frac{x}{2}$ графикийн анхны оргил $x = \\pi$ дээр байна. Үүнээс баруун тийш $y = \\cos\\frac{x}{2}$ графикийн хамгийн ойрын оргил $x = 4\\pi$ дээр байна. Шилжилт $4\\pi - \\pi = 3\\pi$.", "The period is $4\\pi$. $y = \\sin\\frac{x}{2}$ has its first peak at $x = \\pi$. The nearest peak of $y = \\cos\\frac{x}{2}$ to the right of it is at $x = 4\\pi$. The shift is $4\\pi - \\pi = 3\\pi$."))]


@D.kind("reverse", 3, [0, 1, 2])
def _(i):
    f, g, v, w, sf, sg_, why = D5[i]
    return P(f"$y = {f}$ графикийг баруун тийш хамгийн багадаа хэдэн нэгж шилжүүлэхэд $y = {g}$ график гарах вэ? Шилжилт тэгээс их.", f"What is the smallest shift to the right, greater than zero, that turns the graph of $y = {f}$ into the graph of $y = {g}$?",
             m(v * PI), [(m(t * PI), "arith", fb) for t, fb in w], why, ("Нэг графикийн оргил нөгөөгийн оргил дээр очих ёстой.", "A peak of one graph must land on a peak of the other."),
             [f"Eq(simplify({sf.replace('X', f'pi/7-{ss(v*PI)}')}-({sg_.replace('X', 'pi/7')})), 0)"])


@D.kind("compare", 3, [(Q(2), Q(1, 3), True), (Q(3), Q(1, 6), False), (Q(1, 2), Q(-1, 4), True)])
def _(b, p, first):
    k, other = (p, p * b) if first else (p * b, p)
    e = lambda q, b_=b: y_(f"\\sin{brk(arg(b_) + (' - ' if q > 0 else ' + ') + L(abs(q)*PI))}")
    n = b if b > 1 else 1 / b
    mv = (f"{'баруун' if p > 0 else 'зүүн'} тийш ${L(abs(p)*PI)}$ нэгж шилжүүлэв", f"the graph was moved to the {'right' if p > 0 else 'left'} by ${L(abs(p)*PI)}$")
    st = (f"цэг бүрийн $x$ координатыг ${n}$ дахин {'багасгав' if b > 1 else 'ихэсгэв'}", f"the $x$-coordinate of every point was {'divided' if b > 1 else 'multiplied'} by ${n}$")
    s1, s2 = (mv, st) if first else (st, mv)
    one = f"$y = \\sin{brk(mi(p*PI))}$" if first else f"$y = {fn('sin', b)}$"
    put = f"${arg(b)}$" if first else f"${mi(p*PI)}$"
    zero = (Q(1, 2) + p) / b if first else Q(1, 2) / b + p
    return P(f"$y = \\sin x$ графикийг хоёр алхмаар хувиргав. Эхлээд {s1[0]}. Дараа нь {s2[0]}. Гарсан графикийн тэгшитгэлийг хаалт доторх илэрхийллийг нь хялбарчилж $y = \\sin(bx + k)$ хэлбэрээр бичээрэй.", f"The graph of $y = \\sin x$ was changed in two steps. First, {s1[1]}. Then {s2[1]}. Write the equation of the new graph in the form $y = \\sin(bx + k)$.",
             e(k), [(e(other), "order", ("Хоёр алхмын дарааллыг сольжээ.", "The two steps were taken in the wrong order.")), (e(-k), "inside-sign"), (e(k, 1 / b), "b-as-period", ("$x$ координат багасахад $x$-ийн коэффициент ихэснэ, координат ихсэхэд коэффициент багасна.", "When the $x$-coordinates get smaller the coefficient of $x$ gets larger, and the other way round."))],
             (f"Эхний алхмын дараа {one}. Хоёр дахь алхамд $x$-ийн оронд {put} бичнэ: {e(k)}.", f"After the first step {one}. In the second step $x$ is replaced by {put}: {e(k)}."),
             ("Алхам бүрийн дараа тэгшитгэлийг бичээрэй. Алхам бүр зөвхөн $x$-ийг солино.", "Write the equation after each step. Each step replaces only the $x$."),
             [f"Eq({ss(b)}*{ss(zero*PI)}-{ss(k*PI)}, pi/2)"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Графикаас тэгшитгэл бичих", "From the graph to the equation"),
         ("Эхлээд дундаж шугам, дараа нь амплитуд, үе, эцэст нь шилжилтийг олно.", "Find the midline first, then the amplitude, the period and last the shift."),
         ("График, хүснэгтээс долгионы тэгшитгэлийг өгсөн хэлбэрээр бичих.", "Write the equation of a wave in the given form from a graph or a table."),
         ("$d = \\frac{M + m}{2}$, $|a| = \\frac{M - m}{2}$, $b = \\frac{2\\pi}{T}$. $M$ нь хамгийн их, $m$ нь хамгийн бага утга, $T$ нь үе.", "$d = \\frac{M + m}{2}$, $|a| = \\frac{M - m}{2}$, $b = \\frac{2\\pi}{T}$, where $M$ is the highest value, $m$ the lowest and $T$ the period."))


@E.kind("figure", 2, [((2, 5), (5, -1), (-2, 6), 7), ((1, 4), (5, 0), (-1, 5), 6), ((1, -3), (3, 1), (-4, 2), 4)])
def _(A_, B_, y, hi):
    up, dn = (A_, B_) if A_[1] > B_[1] else (B_, A_)
    T = 2 * (B_[0] - A_[0])
    a, d = Q(up[1] - dn[1], 2), Q(up[1] + dn[1], 2)
    b, c = 2 * PI / T, up[0]
    assert 0 < c < T
    e = lambda a_, b_, c_, d_: y_(sh(a_, "cos", b_, c_, d_))
    f = wf(a, "cos", b, d, c)
    g = lambda x: f(x) if A_[0] - .001 <= x <= B_[0] + .001 else None
    how = f"$d = \\frac{{{up[1]} + {neg(str(dn[1]))}}}{{2}} = {rat(d)}$, $a = {up[1]} - {neg(rat(d))} = {rat(a)}$."
    return P("Зурагт долгионы дараалсан оргил ба хотгорын хоорондох хэсгийг өгчээ. Тэгшитгэлийг $y = a\\cos(b(x - c)) + d$ хэлбэрээр бичээрэй. $a > 0$, $b > 0$ ба $c$ нь хамгийн бага эерэг тоо.", "The figure shows the part of a wave between a peak and a neighbouring trough. Write its equation in the form $y = a\\cos(b(x - c)) + d$ with $a > 0$, $b > 0$ and the smallest positive $c$.",
             e(a, b, c, d), [(e(a, 2 * b, c, d), "half-period"), (e(2 * a, b, c, d), "whole-swing"), (e(a, b, dn[0], d), "a-sign", ("$a > 0$ үед косинус оргилоосоо эхэлнэ. $c$ нь хотгорын $x$ биш.", "With $a > 0$ the cosine starts at a peak. $c$ is not the $x$ of the trough."))],
             (f"{how} Хагас үе ${B_[0]} - {A_[0]} = {T//2}$ тул үе ${T}$, $b = {L(b)}$. Оргил $x = {c}$ дээр байгаа тул $c = {c}$.", f"{how} Half the period is ${B_[0]} - {A_[0]} = {T//2}$, so the period is ${T}$ and $b = {L(b)}$. The peak is at $x = {c}$, so $c = {c}$."),
             ("Оргилоос хотгор хүртэл хагас үе байна.", "From a peak to a trough is half a period."), eqs("cos", b, c, d, a, [A_, B_]),
             fig=gf([g], 0, hi, 1, y, pi=False, pts={"A": A_, "B": B_}))


@E.kind("figure", 2, [(-2, 4, 1, 8, 1, (-2, 4)), (-3, 8, -1, 16, 2, (-5, 3)), (-1, 12, 2, 12, 1, (0, 4))])
def _(a, T, d, hi, st, y):
    b = 2 * PI / T
    return P("Графикийн тэгшитгэлийг $y = a\\sin bx + d$ хэлбэрээр бичээрэй. $b > 0$, харин $a$ сөрөг байж болно.", "Write the equation of the graph in the form $y = a\\sin bx + d$ with $b > 0$. The number $a$ may be negative.",
             y_(wv(a, "sin", b, d)), [(y_(wv(-a, "sin", b, d)), "a-sign"), (y_(wv(a, "sin", 2 * b, d)), "half-period", ("Үеийн хагасыг бүтэн үе гэж авчээ. График дундаж шугам дээр анх буцаж ирэхэд долгион дуусаагүй байна.", "Half of the period was taken for the whole. When the graph first comes back to the midline, the wave is not finished yet.")), (y_(wv(2 * a, "sin", b, d)), "whole-swing"), (y_(wv(a, "sin", b, d + abs(a))), "midline")],
             (f"График $y = {d-abs(a)}$ ба $y = {d+abs(a)}$ хоёрын хооронд хэлбэлзэнэ: $d = {d}$, $|a| = {abs(a)}$. $x = 0$-ээс доош эхэлсэн тул $a = {a}$. Үе ${T}$, $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$.", f"The graph swings between $y = {d-abs(a)}$ and $y = {d+abs(a)}$: $d = {d}$, $|a| = {abs(a)}$. From $x = 0$ it goes down, so $a = {a}$. The period is ${T}$, so $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$."),
             ("$x = 0$-ээс баруун тийш график дээш явж байна уу, доош явж байна уу?", "To the right of $x = 0$, does the graph go up or down?"), eqs("sin", b, 0, d, a, [(0, d), (Q(T, 4), d + a), (Q(3 * T, 4), d - a)]),
             fig=gf([wf(a, "sin", b, d)], 0, hi, st, y, pi=False))


@E.kind("multi-step", 3, [("cos", 4, 8, 3, 1), ("cos", 4, 12, 1, 1), ("sin", 6, 12, 2, 2)])
def _(f, a, T, d, x):
    g, g2 = (sp.cos, sp.sin) if f == "cos" else (sp.sin, sp.cos)
    b = 2 * PI / T
    xs = [Q(T * k, 4) for k in range(5)]
    ys = [int(a * g(b * t) + d) for t in xs]
    v, o = sp.simplify(a * g(b * x) + d), sp.simplify(a * g2(b * x) + d)
    wh = [(m(ys[0] + Q(ys[1] - ys[0]) * x / xs[1]), "arith", ("Хүснэгтийн хоёр утгын хооронд графикийг шулуун гэж үзжээ. Долгион муруй шугам.", "The graph was taken as straight between two values of the table. A wave is curved.")), (m(v - d), "midline", ("Дундаж шугамын утгыг нэмээгүй байна.", "The value of the midline was not added."))]
    if o != v:
        wh.append((m(o), "a-sign", ("Синус ба косинусыг сольжээ. $x = 0$ үеийн утгыг хараарай.", "Sine and cosine are swapped. Look at the value at $x = 0$.")))
    wh.append((m(sp.expand(2 * (v - d) + d)), "whole-swing"))
    t = table(["$x$", *[f"${rat(z)}$" for z in xs]], [["$f(x)$", *[f"${z}$" for z in ys]]])
    how = f"$d = {d}$, $a = {a}$, $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$. $f({x}) = {a}\\{f}{L(b*x)} {sg(d)} = {a} \\cdot {L((v-d)/a)} {sg(d)} = {L(v)}$."
    return P(f"$f(x) = a\\{f} bx + d$ функцийн нэг үеийн утгуудыг хүснэгтэд өгчээ. $b > 0$. $f({x})$-ийн яг утгыг олоорой.{t}", f"The table gives values of $f(x) = a\\{f} bx + d$ over one period, with $b > 0$. Find the exact value of $f({x})$.{t}",
             m(v), wh, (how, how), ("Эхлээд $a$, $b$, $d$-г олоорой.", "First find $a$, $b$ and $d$."), eqs(f, b, 0, d, a, [*zip(xs, ys), (x, v)]))


E4 = [("-2\\sin x + 1", "2\\sin(x - c) + 1", 1, "sin"), ("-3\\cos 2x", "3\\cos(2(x - c))", 2, "cos"), ("-\\sin\\frac{x}{2} + 4", "\\sin\\left(\\frac{1}{2}(x - c)\\right) + 4", Q(1, 2), "sin")]


@E.kind("reverse", 3, [0, 1, 2])
def _(i):
    e, g, b, f = E4[i]
    b = Q(b)
    T = 2 / b
    quarter = ("Ингэвэл оргил нь хотгор дээр биш, дундаж шугам дээр очно.", "This takes a peak to the midline, not to a trough.")
    return P(f"$y = {e}$ функцийг өмнөх хасах тэмдэггүйгээр, $y = {g}$ хэлбэрээр бичиж болно. Ингэж болох хамгийн бага эерэг $c$-г олоорой.", f"The function $y = {e}$ can also be written without the minus sign in front, as $y = {g}$. Find the smallest positive $c$ for which this works.",
             m(T * PI / 2), [(m(T * PI), "arith", ("Бүтэн үеэр шилжихэд график өөрчлөгдөхгүй.", "A shift by a whole period does not change the graph.")), (m(T * PI / 4), "arith", quarter), (m(3 * T * PI / 4), "arith", quarter)],
             (f"Хасах тэмдэг оргил ба хотгорын байрыг солино. Хагас үеийн шилжилт яг ингэж үйлчилнэ. Үе ${L(T*PI)}$, $c = {L(T*PI/2)}$.", f"The minus sign swaps peaks and troughs. A shift by half a period does the same. The period is ${L(T*PI)}$, so $c = {L(T*PI/2)}$."),
             ("Хасах тэмдэг оргилыг юу болгох вэ? Ямар шилжилт ийм үр дүн өгөх вэ?", "What does the minus sign turn a peak into? What shift has the same effect?"), [f"Eq(simplify({f}({ss(b)}*(pi/7-{ss(T*PI/2)}))+{f}({ss(b)}*pi/7)), 0)"])


@E.kind("figure", 3, [(2, 8, 1, 2, 5, 8, (-3, 8)), (1, 4, 2, Q(1, 2), -4, 8, (-7, 2)), (3, 12, Q(1, 3), 3, 5, 12, (-4, 7))])
def _(A_, T, a, b, d, hi, y):
    a, b = Q(a), Q(b)
    Tg, Ag = T / b, A_ * a
    f, g = wf(A_, "sin", 2 * PI / T), wf(Ag, "sin", 2 * PI / Tg, d)
    ins = lambda q: "x" if q == 1 else F("x", q.q) if q.q > 1 else f"{q}x"
    e = lambda a_, b_, d_: "$g(x) = " + lead(a_, f"f{brk(ins(Q(b_)))}") + tail(d_) + "$"
    how = f"$a = {rat(Ag)} \\div {A_} = {rat(a)}$, $b = {T} \\div {rat(Tg)} = {rat(b)}$, $d = {d}$."
    return P("Зурагт $f$ ба $g$ гэсэн хоёр долгионыг өгчээ. $f$-ийн график координатын эхийг дайрна. $g(x)$-ийг $f$-ээр илэрхийлж, $g(x) = a \\cdot f(bx) + d$ хэлбэрээр бичээрэй. $a > 0$, $b > 0$.", "The figure shows two waves $f$ and $g$. The graph of $f$ passes through the origin. Write $g(x)$ in terms of $f$ in the form $g(x) = a \\cdot f(bx) + d$ with $a > 0$ and $b > 0$.",
             e(a, b, d), [(e(a, 1 / b, d), "b-as-period", ("$x$-ийн коэффициент урвуу байна. Коэффициент том байх тусам үе богино.", "The coefficient of $x$ is upside down. A larger coefficient gives a shorter period.")), (e(a, b, 0), "midline", ("Босоо шилжилтийг мартжээ.", "The vertical shift is missing.")), (e(1 / a if a != 1 else 2, b, d), "whole-swing", ("$a$ буруу байна. Хоёр графикийн амплитудыг харьцуулаарай.", "The number $a$ is wrong. Compare the amplitudes of the two graphs."))],
             (f"$f$: амплитуд ${A_}$, үе ${T}$. $g$: амплитуд ${rat(Ag)}$, үе ${rat(Tg)}$, дундаж шугам $y = {d}$. {how}", f"$f$: amplitude ${A_}$, period ${T}$. $g$: amplitude ${rat(Ag)}$, period ${rat(Tg)}$, midline $y = {d}$. {how}"),
             ("Хоёр графикийн амплитуд, үе, дундаж шугамыг тус тусад нь олоорой.", "Find the amplitude, period and midline of each graph."), [f"Eq({A_}*{ss(a)}, {ss(Ag)})", f"Eq({T}/{ss(b)}, {ss(Tg)})", f"Eq({ss(a)}*{A_}*sin(2*pi/{T}*{ss(b)}*{ss(Tg/4)})+({d}), {ss(Ag+d)})"],
             fig=gf([f, g], 0, hi, 1, y, pi=False, blue=(1,), pts={"f": (Q(T, 4), A_), "g": (Tg / 4, Ag + d)}, h=6, height=220))


@E.kind("find-the-mistake", 3, [(2, 6, 1, 12, 1, (-2, 4), ("Энхжин", "Enkhjin")), (3, 8, -1, 16, 2, (-5, 3), ("Дөлгөөн", "Dulguun")), (1, 10, 2, 10, 1, (0, 4), ("Марал", "Maral"))])
def _(a, T, d, hi, st, y, nm):
    b = 2 * PI / T
    e = lambda b_: y_(wv(a, "cos", b_, d))
    return P(f"{nm[0]} зурагт өгсөн графикийн тэгшитгэлийг {e(2*b)} гэж бичжээ. Амплитуд, дундаж шугам нь зөв боловч нэг алдаа бий. Зөв тэгшитгэлийг $y = a\\cos bx + d$ хэлбэрээр бичээрэй. $b > 0$.", f"{nm[1]} wrote {e(2*b)} for the graph in the figure. The amplitude and the midline are right, but there is one mistake. Write the correct equation in the form $y = a\\cos bx + d$ with $b > 0$.",
             e(b), [(e(2 * b), "half-period", ("Энэ нь бодлогод өгсөн буруу тэгшитгэл. Үеийг графикаас дахин уншаарай.", "That is the wrong equation from the problem. Read the period from the graph again.")), (e(sp.Integer(T)), "b-as-period"), (e(b / 2), "half-period", (f"Ингэвэл үе ${2*T}$ болно. Графикаас үеийг дахин уншаарай.", f"Then the period would be ${2*T}$. Read the period from the graph again."))],
             (f"{nm[0]} оргилоос хотгор хүртэлх ${T//2}$ гэсэн зайг үе гэж авчээ. Оргилоос дараагийн оргил хүртэл ${T}$ тул $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$.", f"{nm[1]} took the distance ${T//2}$ from a peak to a trough as the period. From one peak to the next it is ${T}$, so $b = \\frac{{2\\pi}}{{{T}}} = {L(b)}$."),
             ("Бичсэн тэгшитгэлийн үе хэд вэ? График энэ зайд давтагдаж байна уу?", "What is the period of the equation as written? Does the graph repeat over that distance?"), eqs("cos", b, 0, d, a, [(0, d + a), (Q(T, 2), d - a), (T, d + a)]),
             fig=gf([wf(a, "cos", b, d)], 0, hi, st, y, pi=False))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Тангенсын график", "The tangent graph"),
          ("Тангенс $\\pi$ тутам давтагдана, амплитудгүй.", "The tangent repeats every $\\pi$ and has no amplitude."),
          ("$y = a\\,\\text{tg}\\,bx$ функцийн үе, асимптот, салааг графикаас унших, хэрэглэх.", "Read and use the period, the asymptotes and the branches of $y = a\\,\\text{tan}\\,bx$."),
          ("$\\text{tg}\\,bx$-ийн үе $\\frac{\\pi}{b}$, $b > 0$. Дараалсан хоёр асимптотын хооронд нэг салаа байх ба $\\text{tg}\\,bx$ тэнд бүх бодит утгыг нэг удаа авна.", "The period of $\\text{tan}\\,bx$ is $\\frac{\\pi}{b}$, $b > 0$. Between two neighbouring asymptotes there is one branch, where $\\text{tan}\\,bx$ takes every real value once."))


def tn(b, x="x"):
    return "~" + arg(b, x)


@FF.kind("figure", 2, [(2, (1, 2)), (4, (2, -1)), (6, (3, 3))])
def _(l, p):
    a, b = p[1], PI / (2 * l)
    e = lambda a_, b_: "$y = " + lead(a_, tn(b_)) + "$"
    f = wf(a, "tan", b)
    return P("Зурагт $y = a~bx$ функцийн графикийн нэг салаа ба хоёр асимптотыг өгчээ. $b > 0$. $a$ ба $b$-г олж, тэгшитгэлийг бичээрэй.", "The figure shows one branch of the graph of $y = a~bx$ and two asymptotes, with $b > 0$. Find $a$ and $b$ and write the equation.",
             e(a, b), [(e(a, 2 * b), "b-as-period", ("$2\\pi$-г үед хуваажээ. Тангенсын хувьд $\\pi$-г үед хуваана.", "$2\\pi$ was divided by the period. For the tangent it is $\\pi$ that is divided.")), (e(-a, b), "a-sign", ("$a$-ийн тэмдэг буруу байна. График өсөж байна уу, буурч байна уу?", "The sign of $a$ is wrong. Does the graph go up or down?")), (e(a, b / 2), "half-period", (f"Асимптотуудын хоорондох зай ${2*l}$, ${4*l}$ биш.", f"The asymptotes are ${2*l}$ apart, not ${4*l}$."))],
             (f"Асимптотуудын хоорондох зай ${2*l}$ нь үе: $b = \\frac{{\\pi}}{{{2*l}}}$. $x = {p[0]}$ үед $bx = \\frac{{\\pi}}{{4}}$, $~\\frac{{\\pi}}{{4}} = 1$ тул $y = a$. $A$ цэгийн $y$ координат ${p[1]}$, иймд $a = {a}$.", f"The distance ${2*l}$ between the asymptotes is the period: $b = \\frac{{\\pi}}{{{2*l}}}$. At $x = {p[0]}$, $bx = \\frac{{\\pi}}{{4}}$ and $~\\frac{{\\pi}}{{4}} = 1$, so $y = a$. The $y$-coordinate of $A$ is ${p[1]}$, so $a = {a}$."),
             ("Асимптотуудын хоорондох зай үетэй тэнцүү. Дараа нь $A$ цэгийг ашиглаарай.", "The distance between the asymptotes is the period. Then use the point $A$."), [f"Eq(cos({ss(b)}*{l}), 0)", f"Eq({a}*tan({ss(b)}*{p[0]}), {p[1]})"],
             fig=gf([lambda x: f(x) if abs(x) < l - .01 else None], -9 if l == 6 else -l - 1, 9 if l == 6 else l + 1, 3 if l == 6 else 1, (-5, 5), pi=False, vd=(-l, l), pts={"A": p}, h=6.4, height=230))


@FF.kind("compare", 2, [("sin", Q(6)), ("cos", Q(1, 2)), ("sin", PI)])
def _(f, c):
    c = sp.sympify(c)
    b, T = c / 2, 2 * PI / c
    return P(f"$y = ~bx$ ба $y = {fn(f, c)}$ функц ижил үетэй. $b > 0$ бол $b$-г олоорой.", f"The functions $y = ~bx$ and $y = {fn(f, c)}$ have the same period. Find $b$ if $b > 0$.",
             m(b), [(m(c), "b-as-period", ("Коэффициент ижил бол тангенсын үе хоёр дахин богино байна.", "With the same coefficient the tangent has a period half as long.")), (m(2 * c), "arith", ("Хоёроор үржүүлжээ. Ингэвэл тангенсын үе бүр ч богино болно.", "It was multiplied by two. That makes the period of the tangent even shorter.")), (m(T), "b-as-period", ("Энэ нь ижил үеийн урт. $b$-г олох үлджээ.", "That is the common period. It is still left to find $b$."))],
             (f"$y = {fn(f, c)}$ функцийн үе $2\\pi \\div {L(c)} = {L(T)}$. Тангенсын үе $\\frac{{\\pi}}{{b}} = {L(T)}$, эндээс $b = {L(b)}$.", f"The period of $y = {fn(f, c)}$ is $2\\pi \\div {L(c)} = {L(T)}$. For the tangent $\\frac{{\\pi}}{{b}} = {L(T)}$, so $b = {L(b)}$."),
             ("Тангенсын үе $\\frac{\\pi}{b}$, синус ба косинусынх $\\frac{2\\pi}{b}$.", "The period of the tangent is $\\frac{\\pi}{b}$, that of sine and cosine is $\\frac{2\\pi}{b}$."), [f"Eq(pi/{ss(b)}, 2*pi/{ss(c)})"])


CLF = [("$k$ бодит тоо бол $-\\frac{\\pi}{2} < x < \\frac{\\pi}{2}$ завсарт $~x = k$ тэгшитгэл яг нэг шийдтэй.", "If $k$ is a real number, the equation $~x = k$ has exactly one solution in $-\\frac{\\pi}{2} < x < \\frac{\\pi}{2}$.", AL,
        {"sometimes": ("Нэг салаа бүх бодит утгыг авдаг. Маш том $k$ ч мөн адил.", "One branch takes every real value, however large $k$ is."), "never": ("$k = 0$ гэж шалгаарай.", "Test $k = 0$.")},
        ("Энэ завсарт график нэг салаатай бөгөөд $-\\infty$-ээс $+\\infty$ хүртэл тасралтгүй өснө. Хэвтээ шулуун бүр түүнийг яг нэг удаа огтолно.", "In this interval the graph has one branch, which rises from $-\\infty$ to $+\\infty$ without a break. Every horizontal line cuts it exactly once."),
        ("Нэг салааг зураад хэвтээ шулуунаар огтлоорой.", "Draw one branch and cut it with a horizontal line."), ["Eq(tan(0), 0)", "tan(-pi/3) < tan(pi/6)", "tan(pi/6) < tan(pi/3)"]),
       ("$~a$ ба $~b$ тодорхойлогдсон, $a < b$ бол $~a < ~b$ байна.", "If $~a$ and $~b$ are defined and $a < b$, then $~a < ~b$.", SO,
        {"always": ("$a = 0$, $b = \\frac{3\\pi}{4}$ гэж шалгаарай. Энэ хоёрын хооронд асимптот бий.", "Test $a = 0$ and $b = \\frac{3\\pi}{4}$. There is an asymptote between them."), "never": ("$a = 0$, $b = \\frac{\\pi}{4}$ гэж шалгаарай.", "Test $a = 0$ and $b = \\frac{\\pi}{4}$.")},
        ("$0 < \\frac{\\pi}{4}$ ба $~0 < ~\\frac{\\pi}{4}$. Харин $0 < \\frac{3\\pi}{4}$ боловч $~\\frac{3\\pi}{4} = -1 < ~0$. Тангенс салаа бүр дээрээ өсөх ч асимптотын цаана доороос дахин эхэлнэ.", "$0 < \\frac{\\pi}{4}$ and $~0 < ~\\frac{\\pi}{4}$. But $0 < \\frac{3\\pi}{4}$, while $~\\frac{3\\pi}{4} = -1 < ~0$. The tangent rises on each branch but starts from below again after an asymptote."),
        ("Асимптотын хоёр талаас нэг нэг тоо аваад үзээрэй.", "Take one number on each side of an asymptote."), ["tan(0) < tan(pi/4)", "tan(3*pi/4) < tan(0)"]),
       ("$a \\ne 0$ бол $y = a~x$ функц хамгийн их утгатай.", "If $a \\ne 0$, the function $y = a~x$ has a greatest value.", NE,
        {"always": ("Асимптотын ойролцоо график яаж явахыг хараарай.", "Look at what the graph does near an asymptote."), "sometimes": ("$a$ сөрөг байсан ч график асимптотын нэг талд дээш хязгааргүй өгсөнө.", "Even for a negative $a$ the graph climbs without bound on one side of each asymptote.")},
        ("$a$ эерэг ч, сөрөг ч байсан график асимптотын ойролцоо дээш хязгааргүй өгсөх тул хамгийн их утга байхгүй.", "Whether $a$ is positive or negative, the graph climbs without bound near an asymptote, so there is no greatest value."),
        ("Тангенс амплитудтай юу?", "Does the tangent have an amplitude?"), ["Eq(limit(tan(x), x, pi/2, '-'), oo)", "Eq(limit(-tan(x), x, pi/2, '+'), oo)"])]


@FF.kind("explain", 2, [0, 1, 2])
def _(i):
    return claim(*CLF[i])


@FF.kind("multi-step", 2, [("5", Q(1), 3), ("-3", Q(2), 2), ("1", Q(1, 2), 6)])
def _(k, b, n):
    v = int(b * n)
    w = [(2 * v, ("Синус шиг үе бүрд хоёр шийд тоолжээ. Тангенс үе бүрд энэ утгыг ганц удаа авна.", "Two solutions were counted in each period, as for a sine. The tangent takes the value only once.")), (v + 1, ("Нэгээр илүү байна. Завсрын захын цэг шийд биш.", "That is one too many. The ends of the interval are not solutions.")), (1, ("Энэ нь зөвхөн нэг үед байх шийдийн тоо.", "That is only the number in one period."))]
    return P(f"$0 \\le x \\le {n}\\pi$ завсарт ${tn(b)} = {k}$ тэгшитгэл хэдэн шийдтэй вэ? Тэгшитгэлийг бодох шаардлагагүй.", f"How many solutions does ${tn(b)} = {k}$ have for $0 \\le x \\le {n}\\pi$? You do not have to solve it.",
             f"${v}$", [(f"${t}$", "count", fb) for t, fb in w],
             (f"$y = {tn(b)}$ функцийн үе ${L(PI/b)}$ тул завсарт ${v}$ үе багтана. Үе бүрд график $y = {k}$ шулууныг яг нэг удаа огтолно: ${v}$ шийд.", f"The period of $y = {tn(b)}$ is ${L(PI/b)}$, so ${v}$ periods fit. In each period the graph cuts the line $y = {k}$ exactly once: ${v}$ solutions."),
             ("Нэг үед хэдэн шийд байх вэ? Завсарт хэдэн үе багтах вэ?", "How many solutions are there in one period? How many periods fit?"), [f"Eq({n}*pi/(pi/{ss(b)}), {v})", f"Ne({k}, 0)"])


@FF.kind("find-the-mistake", 2, [(Q(1, 4), ("Болд", "Bold")), (Q(1, 3), ("Анужин", "Anujin")), (Q(1, 6), ("Мөнхөө", "Munkhuu"))])
def _(p, nm):
    q = 1 - p
    s, t = sp.tan(p * PI), sp.tan(q * PI)
    r = sp.simplify(s - t)
    X_, Y_ = L(q * PI), L(p * PI)
    return P(f"{nm[0]} «${X_} > {Y_}$ бөгөөд тангенс өсдөг тул $~{X_} > ~{Y_}$» гэж буруу дүгнэжээ. Зургийг ашиглаад $~{Y_} - ~{X_}$ ялгаврын яг утгыг олоорой.",
             f"{nm[1]} says, “${X_} > {Y_}$ and the tangent is increasing, so $~{X_} > ~{Y_}$.” This is wrong. Use the figure to find the exact value of the difference $~{Y_} - ~{X_}$.",
             m(r), [("$0$", "a-sign", ("Хоёр утга модулиараа тэнцүү ч тэмдэг нь өөр.", "The two values have the same size but different signs.")), (m(-r), "a-sign", ("Ялгаврыг эсрэг дарааллаар хасжээ.", "The difference was taken in the wrong order.")), (m(s), "arith", ("Энэ нь зөвхөн эхний утга. Хоёр дахийг нь хасах үлджээ.", "That is only the first value. The second still has to be subtracted."))],
             (f"$\\frac{{\\pi}}{{2}}$ дээр асимптот байгаа тул хоёр цэг өөр салаан дээр оршино. $~{Y_} = {L(s)}$, $~{X_} = {L(t)}$. Ялгавар ${L(s)} - {brk(L(t))} = {L(r)}$.", f"There is an asymptote at $\\frac{{\\pi}}{{2}}$, so the two points lie on different branches. $~{Y_} = {L(s)}$ and $~{X_} = {L(t)}$. The difference is ${L(s)} - {brk(L(t))} = {L(r)}$."),
             ("$A$, $B$ цэг нэг салаан дээр байна уу?", "Are $A$ and $B$ on the same branch?"), [f"Eq(simplify(tan({ss(p*PI)})-tan({ss(q*PI)})-{ss(r)}), 0)"],
             fig=gf([lambda x: math.tan(x) if abs(x - math.pi / 2) > .01 else None], 0, 1, Q(1, 4) if p == Q(1, 4) else Q(1, 6), (-3, 3), vd=(Q(1, 2),), pts={"A": (p, float(s)), "B": (q, float(t))}, h=6, height=220))


@FF.kind("modelling", 3, [(60, 24, 2, 4), (90, 12, 1, 2), (50, 24, 3, 4)])
def _(d, T, t1, t2):
    b = 2 * PI / T
    f = lambda t: d * sp.tan(b * t)
    v = sp.simplify(f(t2) - f(t1))
    assert b * t2 < PI / 2
    lf = lambda q: f"{d}({L(sp.expand(q / d))})" if sp.expand(q).is_Add else L(q)
    u = lambda q: f"${lf(q)}$"
    fg = geo_fig({"L": (0, 0), "H": (0, 4), "P": (4, 4), "p": (-2.5, 4), "q": (6.5, 4)}, [seg("p", "q"), seg("L", "H", str(d), dashed=True), seg("L", "P", color="accent"), {"kind": "angle", "at": "H", "from": "L", "to": "P", "right": True}], show=("L", "H", "P"), height=170)
    at = lambda t: f"${d}~{L(b*t)} = {L(f(t))}$"
    return P(f"$L$ гэрэлт цамхаг шулуун эргээс ${d}$ м зайтай. $H$ нь эргийн түүнд хамгийн ойр цэг. Туяа ${T}$ секундэд бүтэн нэг удаа жигд эргэнэ. $t = 0$ секундэд туяа $H$ цэгт, дараа нь $P$ цэгт тусна. $t = {t1}$ ба $t = {t2}$ мөчийн хооронд $P$ гэрлийн толбо эрэг дагуу хэдэн метр шилжих вэ? Яг утгыг бичээрэй.",
             f"A lighthouse $L$ is ${d}$ m from a straight shore, and $H$ is the point of the shore nearest to it. The beam turns steadily, one full turn in ${T}$ seconds. At $t = 0$ seconds it hits $H$, and later the point $P$. How many metres does the spot of light $P$ move along the shore between $t = {t1}$ and $t = {t2}$? Give the exact value.",
             u(v), [(u(f(t2)), "arith", (f"Энэ нь $t = {t2}$ үеийн $HP$ зай. $t = {t1}$ үеийн зайг хасаагүй байна.", f"That is $HP$ at $t = {t2}$. The distance at $t = {t1}$ was not subtracted.")), (u(f(t1)), "arith", (f"Энэ нь $t = {t1}$ үеийн $HP$ зай. Толбо жигд хурдаар явахгүй, $H$-ээс холдох тусам хурдална.", f"That is $HP$ at $t = {t1}$. The spot does not move steadily, it gets faster as it moves away from $H$.")), (u(f(t2) + f(t1)), "arith", ("Хоёр зайг нэмжээ. Толбо $H$-ийн нэг талд байгаа тул хасна.", "The two distances were added. The spot is on one side of $H$, so subtract."))],
             (f"Туяа секундэд $\\frac{{2\\pi}}{{{T}}} = {L(b)}$ радиан эргэх тул $HP = {d}{tn(b, 't')}$. $t = {t2}$ үед {at(t2)}, $t = {t1}$ үед {at(t1)}. Ялгавар ${lf(v)}$ м.", f"The beam turns $\\frac{{2\\pi}}{{{T}}} = {L(b)}$ radians a second, so $HP = {d}{tn(b, 't')}$. At $t = {t2}$ it is {at(t2)}, at $t = {t1}$ it is {at(t1)}. The difference is ${lf(v)}$ m."),
             ("$LHP$ тэгш өнцөгт гурвалжнаас $HP$ зайг $t$-ээр илэрхийлээрэй.", "Use the right triangle $LHP$ to write $HP$ in terms of $t$."), [f"Eq(simplify({d}*tan({ss(b)}*{t2})-{d}*tan({ss(b)}*{t1})-{ss(v)}), 0)"], fig=fg)


@FF.kind("figure", 3, [(Q(2),), (Q(1, 3),), (PI / 5,)])
def _(b):
    b = sp.sympify(b)
    T, k = PI / b, 1.5
    x1 = math.atan(k) / math.pi
    return P(f"$y = {tn(b)}$ функцийн графикийг $y = k$ шулуун дараалсан $A$, $B$ цэгт огтолжээ. $k$-гийн утга ба тэнхлэг дээрх тоонууд өгөгдөөгүй. $AB$ хэрчмийн уртыг олоорой.", f"The line $y = k$ cuts the graph of $y = {tn(b)}$ at the neighbouring points $A$ and $B$. Neither the value of $k$ nor any number on the axes is given. Find the length of $AB$.",
             m(T), [(m(2 * T), "b-as-period", ("Синусын үеийн томьёог хэрэглэжээ. $~bx$-ийн үе $\\frac{\\pi}{b}$.", "That uses the period of a sine. The period of $~bx$ is $\\frac{\\pi}{b}$.")), (m(PI * b), "b-as-period", ("$\\pi$-г $x$-ийн коэффициентээр үржүүлжээ. Хуваах ёстой.", "$\\pi$ was multiplied by the coefficient of $x$. It must be divided.")), (m(PI), "arith", ("Энэ нь $~x$-ийн үе. Энд $x$-ийн коэффициент өөр.", "That is the period of $~x$. Here $x$ has another coefficient.")), (m(T / 2), "half-period", ("Энэ нь үеийн хагас. Дараалсан салаанууд бүтэн үеийн зайтай.", "That is half of the period. Neighbouring branches are a whole period apart."))],
             (f"Салаа бүр өмнөх салаагаа нэг үеэр шилжүүлсэнтэй ижил. Тиймээс $k$ ямар ч байсан $AB$ нь үетэй тэнцүү: $\\pi \\div {L(b)} = {L(T)}$.", f"Each branch is the one before it, moved by one period. So for any $k$ the length $AB$ is the period: $\\pi \\div {L(b)} = {L(T)}$."),
             ("Хоёр дахь салаа эхнийхээс ямар шилжилтээр гарсан бэ?", "By what shift does the second branch come from the first?"), [f"Eq(pi/{ss(b)}, {ss(T)})", f"Eq(simplify(tan({ss(b)}*(pi/7+{ss(T)}))-tan({ss(b)}*pi/7)), 0)"],
             fig=gf([lambda x: math.tan(x) if abs(math.cos(x)) > .05 else None], Q(-1, 2), Q(3, 2), Q(1, 2), (-4, 4), nox=True, noy=True, ys=8, vd=(Q(-1, 2), Q(1, 2), Q(3, 2)), hl=(k,), pts={"A": (x1, k), "B": (x1 + 1, k)}, h=5))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Графикаар тоолох ба тэгш хэм", "Counting and symmetry"),
         ("Шийдийн тоо нь графикууд хэдэн цэгт огтлолцож байгааг хэлнэ. Тэгшитгэлийг бодохгүй.", "The number of solutions is the number of points where graphs meet. Do not solve the equations."),
         ("Долгионы график, үе, тэгш хэмийг ашиглан шийдийг тоолох, нийлбэр, талбай, параметрийн утгыг олох.", "Use the graph, the period and the symmetry of a wave to count solutions and to find sums, areas and parameters."),
         ("Нэг үед хэдэн шийд байгааг тоолоод үеийн тоогоор үржүүлнэ. Завсрын захын цэгүүдийг тусад нь шалгана.", "Count the solutions in one period and multiply by the number of periods. Check the ends of the interval separately."))

G1 = [("2\\sin x", wf(2, "sin", 1), 2, 3, 0, [(2, ("$k = 2$ үед шулуун зөвхөн оргилд хүрнэ. Нэг шийдтэй.", "At $k = 2$ the line only touches the peak. There is one solution.")), (1, ("$k = 1$ үед хоёр шийдтэй.", "For $k = 1$ there are two solutions.")), (-2, ("$k = -2$ үед шулуун зөвхөн хотгорт хүрнэ. Нэг шийдтэй.", "At $k = -2$ the line only touches the trough. There is one solution."))], (-3, 3),
       ("$y = 0$ шулуун графикийг $x = 0$, $\\pi$, $2\\pi$ дээр огтолно. Бусад $k$-д огтлолцлын цэг хамгийн ихдээ хоёр.", "The line $y = 0$ meets the graph at $x = 0$, $\\pi$ and $2\\pi$. For any other $k$ there are at most two common points."), ["Eq(2*sin(0), 0)", "Eq(2*sin(pi), 0)", "Eq(2*sin(2*pi), 0)"]),
      ("3\\cos x + 1", wf(3, "cos", 1, 1), 2, 1, -2, [(4, ("$k = 4$ үед $x = 0$ ба $x = 2\\pi$ гэсэн хоёр шийдтэй.", "For $k = 4$ there are two solutions, $x = 0$ and $x = 2\\pi$.")), (1, ("$k = 1$ үед хоёр шийдтэй.", "For $k = 1$ there are two solutions.")), (-3, ("Хамгийн бага утга $-2$ тул $k = -3$ үед шийдгүй.", "The least value is $-2$, so for $k = -3$ there is no solution."))], (-3, 5),
       ("$y = -2$ шулуун графикт зөвхөн $x = \\pi$ дээрх хотгороор хүрнэ. Харин оргил хоёр байна: $x = 0$ ба $x = 2\\pi$.", "The line $y = -2$ touches the graph only at the trough, $x = \\pi$. There are two peaks, at $x = 0$ and $x = 2\\pi$."), ["Eq(3*cos(pi)+1, -2)", "Eq(3*cos(0)+1, 3*cos(2*pi)+1)"]),
      ("2\\sin x - 1", wf(2, "sin", 1, -1), 3, 1, -3, [(1, ("$k = 1$ үед шулуун хоёр оргилд хүрнэ. Хоёр шийдтэй.", "At $k = 1$ the line touches two peaks. There are two solutions.")), (-1, ("$k = -1$ үед дөрвөн шийдтэй.", "For $k = -1$ there are four solutions.")), (0, ("$k = 0$ үед дөрвөн шийдтэй.", "For $k = 0$ there are four solutions."))], (-4, 2),
       ("Энэ завсарт график хоёр оргилтой, харин ганц хотгортой. $y = -3$ шулуун графикт зөвхөн $x = \\frac{3\\pi}{2}$ дээрх хотгороор хүрнэ.", "In this interval the graph has two peaks but only one trough. The line $y = -3$ touches it only at the trough, $x = \\frac{3\\pi}{2}$."), ["Eq(2*sin(3*pi/2)-1, -3)", "Eq(2*sin(pi/2)-1, 2*sin(5*pi/2)-1)"])]


@G.kind("figure", 2, [0, 1, 2])
def _(i):
    e, f, hi, n, k, w, y, why, chk = G1[i]
    return P(f"Зурагт $y = {e}$ функцийн графикийг $0 \\le x \\le {hi}\\pi$ завсарт өгчээ. Энэ завсарт ${e} = k$ тэгшитгэл яг ${n}$ шийдтэй байх $k$-г олоорой.", f"The figure shows the graph of $y = {e}$ for $0 \\le x \\le {hi}\\pi$. Find the value of $k$ for which ${e} = k$ has exactly ${n}$ {'solution' if n == 1 else 'solutions'} in this interval.",
             f"${k}$", [(f"${t}$", "count", fb) for t, fb in w], why, ("Хэвтээ шулууныг дээрээс доош хөдөлгөж, огтлолцлын цэгийг тоолоорой.", "Move a horizontal line down over the graph and count the common points."), chk,
             fig=gf([f], 0, hi, Q(1, 2), y, h=4.4))


NOVAL = ("Эхлээд $\\sin 2x$ ямар утгатай байх ёстойг олоорой. Энэ утга боломжтой юу?", "First find what value $\\sin 2x$ must have. Is that value possible?")
G2 = [("2\\sin 3x + 1 = 2", 2, 6, [(2, ("Энэ нь зөвхөн нэг үед байх шийдийн тоо. Завсарт гурван үе багтана.", "That is only the number in one period. Three periods fit.")), (3, ("Энэ нь үеийн тоо. Үе бүрд долгион энэ өндрийг өсөхдөө нэг, буурахдаа нэг удаа дайрна.", "That is the number of periods. In each one the wave passes this height once going up and once going down.")), (12, ("Үеийг $\\frac{\\pi}{3}$ гэж авчээ. $\\sin 3x$-ийн үе $\\frac{2\\pi}{3}$.", "The period was taken as $\\frac{\\pi}{3}$. The period of $\\sin 3x$ is $\\frac{2\\pi}{3}$."))],
       ("$\\sin 3x = \\frac{1}{2}$. Үе $\\frac{2\\pi}{3}$ тул завсарт $3$ үе багтана. Үе бүрд $2$ шийд: $3 \\cdot 2 = 6$.", "$\\sin 3x = \\frac{1}{2}$. The period is $\\frac{2\\pi}{3}$, so $3$ periods fit, with $2$ solutions in each: $3 \\cdot 2 = 6$."), ["Eq(2*sin(3*pi/18)+1, 2)", "Eq(2*sin(3*5*pi/18)+1, 2)", "Eq(2*pi/(2*pi/3)*2, 6)"]),
      ("3\\cos 2x - 1 = 2", 3, 4, [(3, ("Захын цэгийг алдсан байна. $x = 0$ ба $x = 3\\pi$ хоёул шийд.", "An end point was missed. Both $x = 0$ and $x = 3\\pi$ are solutions.")), (6, ("Энэ өндөр нь оргил тул үе бүрд долгион түүнд ганц удаа хүрнэ.", "This height is the peak, so the wave reaches it only once in each period.")), (2, ("$\\cos 2x$-ийн үе $2\\pi$ биш, $\\pi$.", "The period of $\\cos 2x$ is $\\pi$, not $2\\pi$."))],
       ("$\\cos 2x = 1$, өөрөөр хэлбэл графикийн оргилууд. Үе $\\pi$ тул тэдгээр нь $x = 0$, $\\pi$, $2\\pi$, $3\\pi$ дээр байна: $4$ шийд.", "$\\cos 2x = 1$, which happens at the peaks. The period is $\\pi$, so they are at $x = 0$, $\\pi$, $2\\pi$ and $3\\pi$: $4$ solutions."), [f"Eq(3*cos(2*{k}*pi)-1, 2)" for k in range(4)]),
      ("5 - 4\\sin 2x = 0", 2, 0, [(4, NOVAL), (2, NOVAL), (1, ("$1$ нь $5 - 4\\sin 2x$-ийн хамгийн бага утга, шийдийн тоо биш.", "$1$ is the least value of $5 - 4\\sin 2x$, not the number of solutions."))],
       ("$\\sin 2x = \\frac{5}{4} > 1$ байх ёстой. Синус $1$-ээс их утга авдаггүй тул шийдгүй.", "This needs $\\sin 2x = \\frac{5}{4} > 1$. A sine is never greater than $1$, so there are no solutions."), ["Rational(5,4) > 1", "Eq(5-4*sin(pi/2), 1)"])]


@G.kind("multi-step", 2, [0, 1, 2])
def _(i):
    e, n, v, w, why, chk = G2[i]
    return P(f"$0 \\le x \\le {n}\\pi$ завсарт ${e}$ тэгшитгэл хэдэн шийдтэй вэ? Шийдгүй бол $0$ гэж бичээрэй.", f"How many solutions does ${e}$ have for $0 \\le x \\le {n}\\pi$? Write $0$ if there are none.",
             f"${v}$", [(f"${t}$", "count", fb) for t, fb in w], why, ("Синус эсвэл косинусын авах ёстой утгыг олоод долгионыг тоймлон зураарай.", "Find the value that the sine or cosine must take and sketch the wave."), chk)


G3 = [("\\sin 2x", "\\cos x", "$0 \\le x \\le 2\\pi$ завсарт ", " for $0 \\le x \\le 2\\pi$", 4, [(2, ("Бүх цэгийг тоолоогүй байна. Графикууд $x$ тэнхлэг дээр ч, тэнхлэгээс дээш ч уулзана.", "Not all points were counted. The graphs meet on the $x$-axis and also above it.")), (3, ("Нэг цэг дутуу. $x = \\frac{3\\pi}{2}$ дээрхийг шалгаарай.", "One point is missing. Check $x = \\frac{3\\pi}{2}$.")), (6, ("Хэт олон байна. $\\frac{3\\pi}{2}$ ба $2\\pi$-ийн хооронд $\\sin 2x$ сөрөг, $\\cos x$ эерэг.", "That is too many. Between $\\frac{3\\pi}{2}$ and $2\\pi$, $\\sin 2x$ is negative and $\\cos x$ is positive."))],
       ("Хоёр график тэнхлэг дээр $x = \\frac{\\pi}{2}$ ба $x = \\frac{3\\pi}{2}$ цэгт уулзана. Мөн $x = \\frac{\\pi}{6}$ ба $x = \\frac{5\\pi}{6}$ дээр огтлолцоно. Нийт $4$.", "The graphs meet on the axis at $x = \\frac{\\pi}{2}$ and $x = \\frac{3\\pi}{2}$, and they also cross at $x = \\frac{\\pi}{6}$ and $x = \\frac{5\\pi}{6}$. That makes $4$."), [f"Eq(sin(2*{t}*pi), cos({t}*pi))" for t in ("Rational(1,2)", "Rational(3,2)", "Rational(1,6)", "Rational(5,6)")], lambda x: math.sin(2 * x) - math.cos(x), (0, 2 * math.pi)),
      ("\\cos x", "x^2", "", "", 2, [(1, ("Хоёр график $y$ тэнхлэгийн хувьд тэгш хэмтэй. Нэг талд огтлолцвол нөгөө талд ч огтлолцоно.", "Both graphs are symmetric about the $y$-axis. If they meet on one side, they also meet on the other.")), (0, ("$x = 0$ дээр косинус параболоос дээгүүр байна. Цааш юу болох вэ?", "At $x = 0$ the cosine is above the parabola. What happens further out?")), (4, ("$|x| > 1$ үед $x^2 > 1$ тул график дахин уулзахгүй.", "For $|x| > 1$ we have $x^2 > 1$, so the graphs do not meet again."))],
       ("$x = 0$ дээр $\\cos 0 = 1 > 0$. $x = 1$ дээр $\\cos 1 < 1$. Тиймээс $0$ ба $1$-ийн хооронд нэг огтлолцол байна, тэгш хэмээр зүүн талд бас нэг. $|x| > 1$ үед $x^2 > 1$ тул өөр цэг байхгүй.", "At $x = 0$, $\\cos 0 = 1 > 0$. At $x = 1$, $\\cos 1 < 1$. So they cross once between $0$ and $1$ and, by symmetry, once on the left. For $|x| > 1$ we have $x^2 > 1$, so there are no more."), ["cos(0) > 0", "cos(1) < 1"], lambda x: math.cos(x) - x * x, (-10, 10)),
      ("\\sin x", "\\cos\\frac{x}{2}", "$0 \\le x \\le 2\\pi$ завсарт ", " for $0 \\le x \\le 2\\pi$", 3, [(2, ("$x = \\pi$ дээр хоёр график тэнхлэг дээр уулздаг. Энэ цэгийг орхижээ.", "At $x = \\pi$ the graphs meet on the axis. That point was missed.")), (1, ("$x = \\pi$-ээс гадна түүний хоёр талд нэг нэг цэг бий.", "Besides $x = \\pi$ there is one more point on each side of it.")), (4, ("$\\cos\\frac{x}{2}$-ийн үе $4\\pi$. Энэ завсарт түүний зөвхөн хагас долгион байна.", "The period of $\\cos\\frac{x}{2}$ is $4\\pi$. Only half of its wave is in this interval."))],
       ("$x = \\pi$ дээр хоёул тэг. Үүний хоёр талд $x = \\frac{\\pi}{3}$ ба $x = \\frac{5\\pi}{3}$ дээр бас огтлолцоно. Нийт $3$.", "At $x = \\pi$ both are zero. On either side they also cross at $x = \\frac{\\pi}{3}$ and $x = \\frac{5\\pi}{3}$. That makes $3$."), ["Eq(sin(pi), cos(pi/2))", "Eq(sin(pi/3), cos(pi/6))", "Eq(sin(5*pi/3), cos(5*pi/6))"], lambda x: math.sin(x) - math.cos(x / 2), (0, 2 * math.pi))]


@G.kind("compare", 3, [0, 1, 2])
def _(i):
    f, g, sm, se, v, w, why, chk, h, iv = G3[i]
    vals = [h(iv[0] + (iv[1] - iv[0]) * (k + .37) / 4001) for k in range(4001)]
    assert sum(a * b < 0 for a, b in zip(vals, vals[1:])) == v, (f, g)
    return P(f"{sm}$y = {f}$ ба $y = {g}$ функцийн графикууд хэдэн ерөнхий цэгтэй вэ? Хоёр графикийг тоймлон зураарай.", f"How many common points do the graphs of $y = {f}$ and $y = {g}$ have{se}? Sketch both graphs.",
             f"${v}$", [(f"${t}$", "count", fb) for t, fb in w], why, ("Хоёр функцийн тэгүүд ба оргилуудыг нэг зурагт тэмдэглээрэй.", "Mark the zeros and the peaks of both functions in one sketch.") if i != 1 else ("Парабол ямар $x$-д $1$-ээс дээш гарах вэ?", "For what $x$ does the parabola rise above $1$?"), chk)


@G.kind("figure", 3, [(3, PI / 4, 0), (5, PI / 2, 0), (4, PI / 5, 1)])
def _(a, b, d):
    T = Q(2 * PI / b)
    v = a * T
    P1, Q1, R1 = (T / 4, a + d), (3 * T / 4, d - a), (5 * T / 4, a + d)
    return P(f"$y = {wv(a, 'sin', b, d)}$ графикийн дараалсан хоёр оргил $P$, $R$ ба тэдгээрийн хоорондох $Q$ хотгороор гурвалжин байгуулав. $PQR$ гурвалжны талбайг олоорой.", f"Two neighbouring peaks $P$ and $R$ of the graph of $y = {wv(a, 'sin', b, d)}$ and the trough $Q$ between them are the vertices of a triangle. Find the area of triangle $PQR$.",
             m(v), [(m(v / 2), "whole-swing", ("Гурвалжны өндөр нь оргилоос хотгор хүртэлх бүтэн зай, амплитуд биш.", "The height of the triangle is the whole distance from peak to trough, not the amplitude.")), (m(2 * v), "arith", ("Гурвалжны талбайд $\\frac{1}{2}$-ээр үржүүлэхээ мартжээ.", "The factor $\\frac{1}{2}$ of the area of a triangle was forgotten.")), (m(T), "arith", ("Энэ нь зөвхөн $PR$ суурийн урт.", "That is only the length of the base $PR$."))],
             (f"$PR$ нь үетэй тэнцүү: $2\\pi \\div {L(b)} = {L(T)}$. Өндөр $2 \\cdot {a} = {2*a}$. Талбай $\\frac{{1}}{{2}} \\cdot {L(T)} \\cdot {2*a} = {L(v)}$.", f"$PR$ is the period: $2\\pi \\div {L(b)} = {L(T)}$. The height is $2 \\cdot {a} = {2*a}$. The area is $\\frac{{1}}{{2}} \\cdot {L(T)} \\cdot {2*a} = {L(v)}$."),
             ("$PR$ суурь долгионы ямар хэмжээтэй тэнцүү вэ?", "What measure of the wave is the base $PR$ equal to?"), [f"Eq(Rational(1,2)*(2*pi/{ss(b)})*2*{a}, {ss(v)})"],
             fig=gf([wf(a, "sin", b, d)], 0, Q(3, 2) * T, T / 4, (-a + d - 1, a + d + 1), pi=False, nox=True, noy=True, ys=2 * a + 2, pts={"P": P1, "Q": Q1, "R": R1}, more=[(*P1, *Q1, {}), (*Q1, *R1, {}), (*P1, *R1, {})], h=4))


@G.kind("multi-step", 3, [("sin", 10, 40), ("cos", 8, 32), ("sin", 6, 50)])
def _(f, T, n):
    g = sp.sin if f == "sin" else sp.cos
    b = 2 * PI / T
    pos = [x for x in range(1, n + 1) if g(b * x) > 0]
    non = [x for x in range(1, n + 1) if g(b * x) >= 0]
    per = [x for x in pos if x <= T]
    v, q, r, c = len(pos), n // T, n % T, len(per)
    xs = ", ".join(map(str, per))
    ex = (f"Нийт ${q}$ үед ${q} \\cdot {c} = {q*c}$.", f"In ${q}$ periods there are ${q} \\cdot {c} = {q*c}$.")
    if r:
        assert pos[-2:] == [n - 1, n] and r == 2
        ex = (ex[0] + f" Үлдсэн $x = {n-1}$ ба $x = {n}$ хоёул тохирно: ${q*c} + 2 = {v}$.", ex[1] + f" The remaining $x = {n-1}$ and $x = {n}$ both work: ${q*c} + 2 = {v}$.")
    return P(f"$x$ нь $1$-ээс ${n}$ хүртэлх натурал тоо. Хэдэн $x$-ийн хувьд ${fn(f, b)} > 0$ байх вэ?", f"$x$ is a whole number from $1$ to ${n}$. For how many of these $x$ is ${fn(f, b)} > 0$?",
             f"${v}$", [(f"${n//2}$", "count", ("Тоонуудын яг хагас нь гэж үзжээ. Утга нь $0$ байх $x$ ч бий.", "Exactly half of the numbers were taken. But for some $x$ the value is $0$.")), (f"${len(non)}$", "count", ("Утга нь $0$ байх $x$-ийг бас тоолжээ. $0 > 0$ үнэн биш.", "The $x$ with value $0$ were counted too, but $0 > 0$ is not true.")), (f"${c}$", "count", ("Энэ нь зөвхөн нэг үед байх тоо.", "That is only the number in one period."))],
             (f"Үе $2\\pi \\div {L(b)} = {T}$. Эхний ${T}$ тооноос $x = {xs}$ тохирно. {ex[0]}", f"The period is $2\\pi \\div {L(b)} = {T}$. Of the first ${T}$ numbers, $x = {xs}$ work. {ex[1]}"),
             ("Нэг үед орох бүхэл тоонуудаас эерэг утга өгөхийг нь жагсаагаарай.", "List the whole numbers in one period that give a positive value."), [f"Eq({ss(b)}*{T}, 2*pi)", *[f"{f}({ss(b)}*{x}) > 0" for x in per], f"Eq({q}*{c}+{sum(1 for x in per if x <= r)}, {v})"])


@G.kind("multi-step", 3, [(3, 2, "sin", 6, 60), (5, 4, "cos", 8, 80), (2, 6, "sin", 4, 41)])
def _(d, a, f, T, n):
    g = sp.sin if f == "sin" else sp.cos
    b = 2 * PI / T
    ff = lambda x: d + a * g(b * x)
    v = sp.simplify(sum(ff(x) for x in range(1, n + 1)))
    q, r = divmod(n, T)
    w = [(n * (d + a), ("Утга бүрийг хамгийн их утга гэж авчээ.", "Every value was taken as the greatest value.")), (d * T, ("Энэ нь зөвхөн нэг үеийн нийлбэр.", "That is the sum over one period only."))]
    if r:
        w.append((n * d, ("Сүүлийн үлдсэн гишүүнд долгионы хэсэг хасагдахгүй.", "In the last term, which is left over, the wave part does not cancel.")))
        ends = (f"Үлдсэн гишүүн $f({n}) = f(1) = {L(ff(1))}$. Нийт ${q*T*d} + {L(ff(1))} = {L(v)}$.", f"The term left over is $f({n}) = f(1) = {L(ff(1))}$. In total ${q*T*d} + {L(ff(1))} = {L(v)}$.")
    else:
        w.append((0, (f"Зөвхөн долгионы хэсэг хасагдана. Нэмсэн ${d}$ нь гишүүн бүрд үлдэнэ.", f"Only the wave part cancels. The added ${d}$ stays in every term.")))
        ends = ("Үлдэх гишүүн байхгүй.", "Nothing is left over.")
    return P(f"$f(x) = {d} + {wv(a, f, b)}$ бол $f(1) + f(2) + f(3) + \\ldots + f({n})$ нийлбэрийг олоорой.", f"$f(x) = {d} + {wv(a, f, b)}$. Find the sum $f(1) + f(2) + f(3) + \\ldots + f({n})$.",
             m(v), [(m(t), "arith", fb) for t, fb in w],
             (f"Үе ${T}$. Нэг үед дундаж шугамаас дээш ба доош хазайлтууд хасагдах тул ${T}$ гишүүний нийлбэр ${T} \\cdot {d} = {T*d}$. Нийт ${q}$ үеийн нийлбэр ${q} \\cdot {T*d} = {q*T*d}$. {ends[0]}", f"The period is ${T}$. Over one period the parts above and below the midline cancel, so ${T}$ terms add up to ${T} \\cdot {d} = {T*d}$. For ${q}$ periods that is ${q} \\cdot {T*d} = {q*T*d}$. {ends[1]}"),
             ("Нэг үеийн утгуудыг нэмээд үзээрэй.", "Add up the values over one period."), [f"Eq(simplify({'+'.join(f'{f}({ss(b)}*{x})' for x in range(1, T+1))}), 0)", f"Eq({n}*{d}+{a}*({'+'.join(f'{f}({ss(b)}*{x})' for x in range(1, r+1)) or '0'}), {ss(v)})"])


G7 = [("$k > 0$. $k\\sin x + 2 = 6$ тэгшитгэл шийдтэй байх $k$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", "$k > 0$. Write all values of $k$ for which the equation $k\\sin x + 2 = 6$ has a solution, as an inequality.", "$k \\ge 4$",
       [("$k > 4$", ("$k = 4$ үед $\\sin x = 1$ болж шийд бий.", "For $k = 4$ we get $\\sin x = 1$, which has a solution.")), ("$0 < k \\le 4$", ("Тэнцэтгэл биш эсрэг байна. $k = 1$ гэж шалгаарай.", "The inequality is the wrong way round. Test $k = 1$.")), ("$k \\ge 6$", ("Дундаж шугам $y = 0$ биш, $y = 2$.", "The midline is $y = 2$, not $y = 0$."))],
       ("Долгионы хамгийн их утга $2 + k$. $6$-д хүрэхийн тулд $2 + k \\ge 6$, $k \\ge 4$.", "The highest value of the wave is $2 + k$. To reach $6$ we need $2 + k \\ge 6$, so $k \\ge 4$."), ["Eq(4*sin(pi/2)+2, 6)", "3+2 < 6"]),
      ("$k > 0$. $5\\cos x = k$ тэгшитгэл шийдгүй байх $k$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", "$k > 0$. Write all values of $k$ for which the equation $5\\cos x = k$ has no solution, as an inequality.", "$k > 5$",
       [("$k \\ge 5$", ("$k = 5$ үед $\\cos x = 1$ болж шийд бий.", "For $k = 5$ we get $\\cos x = 1$, which has a solution.")), ("$0 < k < 5$", ("Эдгээр $k$-д тэгшитгэл шийдтэй.", "For these $k$ the equation does have solutions.")), ("$k > 1$", ("$k$-г биш, $\\frac{k}{5}$-ийг $1$-тэй жишнэ.", "It is $\\frac{k}{5}$, not $k$, that must be compared with $1$."))],
       ("$5\\cos x$-ийн хамгийн их утга $5$. $y = k$ шулуун долгионоос дээгүүр байхын тулд $k > 5$.", "The greatest value of $5\\cos x$ is $5$. The line $y = k$ is above the wave when $k > 5$."), ["Eq(5*cos(0), 5)", "6 > 5"]),
      ("$3\\sin x + k = 10$ тэгшитгэл шийдтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", "Write all values of $k$ for which the equation $3\\sin x + k = 10$ has a solution, as a double inequality.", "$7 \\le k \\le 13$",
       [("$-3 \\le k \\le 3$", ("Энэ нь $3\\sin x$-ийн утгын муж. $k$ нь $10 - 3\\sin x$-тэй тэнцүү.", "That is the range of $3\\sin x$. Here $k$ equals $10 - 3\\sin x$.")), ("$7 < k < 13$", ("Захын утгууд бас тохирно: $\\sin x = \\pm 1$.", "The end values work as well: $\\sin x = \\pm 1$.")), ("$9 \\le k \\le 11$", ("Амплитуд $3$-ыг тооцоогүй байна.", "The amplitude $3$ was not used."))],
       ("$k = 10 - 3\\sin x$. Энэ долгион $10 - 3 = 7$ ба $10 + 3 = 13$ хоёрын хооронд хэлбэлзэнэ.", "$k = 10 - 3\\sin x$. This wave swings between $10 - 3 = 7$ and $10 + 3 = 13$."), ["Eq(3*sin(pi/2)+7, 10)", "Eq(3*sin(-pi/2)+13, 10)"])]


@G.kind("reverse", 3, [0, 1, 2])
def _(i):
    mn, en, v, w, why, chk = G7[i]
    return P(mn, en, v, [(t, "arith", fb) for t, fb in w], why, ("Долгион ямар өндрөөс ямар өндөр хүртэл хүрч чадахыг олоорой.", "Find from what height to what height the wave can reach."), chk)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Бодит долгион", "Real waves"),
         ("Өгүүлбэрээс хамгийн их, хамгийн бага утга ба нэг давталтын хугацааг олно.", "Find the highest and lowest values and the time of one repeat in the story."),
         ("Дугуй, түрлэг, дуу, цахилгаан, дүүжингийн хөдөлгөөнийг долгионоор загварчлах, загварыг тайлбарлах.", "Model wheels, tides, sound, electric current and pendulums by waves, and explain what a model says."),
         ("$b = \\frac{2\\pi}{T}$. $T$ нь нэг давталтын хугацаа эсвэл урт. Өнцгийг радианаар авна.", "$b = \\frac{2\\pi}{T}$, where $T$ is the time or the length of one repeat. Angles are in radians."))


@H.kind("modelling", 2, [(311, 100), (170, 120), (163, 800)])
def _(U, w):
    return P(f"Хувьсах гүйдлийн хүчдэл $u = {U}\\sin {w}\\pi t$ вольт, $t$ нь секундээр. Хүчдэл ${U}$ эсвэл $-{U}$ вольт болох бүрд улайсдаг утастай чийдэнгийн хүч хамгийн их болно. Ийм мөч $1$ секундэд хэдэн удаа тохиох вэ?", f"The voltage of an alternating current is $u = {U}\\sin {w}\\pi t$ volts, with $t$ in seconds. The power of a filament bulb is greatest whenever the voltage is ${U}$ or $-{U}$ volts. How many such moments are there in $1$ second?",
             f"${w}$", [(f"${w//2}$", "half-period", ("Энэ нь нэг секунд дахь үеийн тоо. Үе бүрд нэг оргил ба нэг хотгор бий.", "That is the number of periods in a second. Each period has one peak and one trough.")), (f"${2*w}$", "arith", ("Үеийг хоёр дахин богино авчээ. $2\\pi$-г $t$-ийн коэффициентэд хуваана.", "Only half of the period was used. Divide $2\\pi$ by the coefficient of $t$.")), (f"${w}\\pi$", "b-as-period", ("Энэ нь $t$-ийн коэффициент. Нэг секундэд хэдэн үе багтахыг тоолох хэрэгтэй.", "That is the coefficient of $t$. What has to be counted is how many periods fit into a second."))],
             (f"Үе $\\frac{{2\\pi}}{{{w}\\pi}} = \\frac{{1}}{{{w//2}}}$ с тул $1$ секундэд ${w//2}$ үе багтана. Үе бүрд нэг оргил, нэг хотгор: $2 \\cdot {w//2} = {w}$.", f"The period is $\\frac{{2\\pi}}{{{w}\\pi}} = \\frac{{1}}{{{w//2}}}$ s, so ${w//2}$ periods fit into $1$ second. Each has one peak and one trough: $2 \\cdot {w//2} = {w}$."),
             ("Нэг үед ийм мөч хэдэн удаа тохиох вэ?", "How many such moments are there in one period?"), [f"Eq(2*(1/(2*pi/({w}*pi))), {w})"])


@H.kind("modelling", 2, [(880, Q(2), ("нэг октав өндөр", "one octave higher"), ("$2$ дахин их", "$2$ times as large")), (440, Q(1, 2), ("нэг октав нам", "one octave lower"), ("$2$ дахин бага", "$2$ times smaller")), (600, Q(4), ("хоёр октав өндөр", "two octaves higher"), ("$4$ дахин их", "$4$ times as large"))])
def _(w, k, a, h):
    n = lambda v: f"${rat(v)}\\pi$"
    v, s = w * k, rat(Q(w, 2) * k)
    return P(f"Хөгжмийн нэг эгшгийг $y = \\sin {w}\\pi t$ долгионоор загварчилжээ, $t$ нь секундээр. Нэг октав өндөр эгшиг нэг секундэд $2$ дахин олон хэлбэлзэл хийдэг. Эхнийхээс {a[0]} эгшгийг $y = \\sin bt$ гэж загварчилна. $b > 0$ бол $b$-г $\\pi$-тэй бичээрэй.", f"A musical note is modelled by the wave $y = \\sin {w}\\pi t$, with $t$ in seconds. A note one octave higher makes $2$ times as many vibrations in a second. Another note is {a[1]} than the first and is modelled by $y = \\sin bt$ with $b > 0$. Find $b$, leaving $\\pi$ in it.",
             n(v), [(n(w / k), "b-as-period", ("Чиглэл эсрэг байна. Хэлбэлзлийн тоо ихсэхэд $b$ бас ихэснэ, багасахад багасна.", "The wrong way round. When there are more vibrations $b$ grows, and when there are fewer it gets smaller.")), (f"${s}$", "arith", ("Энэ нь нэг секундэд хийх хэлбэлзлийн тоо. $b$-г олохын тулд $2\\pi$-ээр үржүүлнэ.", "That is the number of vibrations in a second. Multiply it by $2\\pi$ to get $b$.")), (n(w), "arith", ("Энэ нь эхний эгшгийнх.", "That belongs to the first note."))],
             (f"Эхний эгшиг секундэд ${w} \\div 2 = {w//2}$ удаа хэлбэлзэнэ. Шинэ эгшгийнх {h[0]}: ${s}$. Иймд $b = 2\\pi \\cdot {s} = {rat(v)}\\pi$.", f"The first note vibrates ${w} \\div 2 = {w//2}$ times a second. For the new note the number is {h[1]}: ${s}$. So $b = 2\\pi \\cdot {s} = {rat(v)}\\pi$."),
             ("Нэг секунд дахь хэлбэлзлийн тоо $\\frac{b}{2\\pi}$.", "The number of vibrations in a second is $\\frac{b}{2\\pi}$."), [f"Eq({ss(v)}*pi/(2*pi), {ss(k)}*{w}*pi/(2*pi))"])


@H.kind("figure", 3, [(2, 18, 40, 5), (4, 24, 60, 12), (2, 14, 24, 10)])
def _(lo, hi, T, t):
    r = Q(hi - lo, 2)
    v = 2 * PI * r * t / T
    u = m
    how = f"${L(2*PI*r)} \\cdot {F(t, T)} = {L(v)}$"
    fg = tuple(gf([wf(-r, "cos", 2 * PI / T, lo + r)], 0, 2 * T, Q(T, 4), (0, hi + (4 if hi == 24 else 2)), pi=False, ys=4 if hi == 24 else 2, h=5.4, names=(("t, с", "t, s")[k], ("h, м", "h, m")[k]), height=220) for k in (0, 1))
    return P(f"Аварга эргэх дугуй жигд хурдаар эргэнэ. Зурагт нэг суудлын газраас дээших өндөр $h$ хугацаа $t$-ээс хэрхэн хамаарахыг харуулжээ. Суудал тойргийн дагуу ${t}$ секундэд хэдэн метр явах вэ? Хариуг $\\pi$-тэй бичээрэй.", f"A Ferris wheel turns at a steady speed. The graph shows the height $h$ of one seat above the ground at time $t$. How many metres does the seat travel along its circle in ${t}$ seconds? Leave $\\pi$ in the answer.",
             u(v), [(u(2 * v), "whole-swing", ("Диаметрийг радиусын оронд авчээ. Радиус нь амплитудтай тэнцүү.", "The diameter was used as the radius. The radius is the amplitude.")), (u(2 * PI * hi * t / T), "midline", ("Хамгийн их өндөр нь радиус биш. Радиус нь амплитудтай тэнцүү.", "The greatest height is not the radius. The radius is the amplitude.")), (u(v / 2), "half-period", ("Нэг үед тойргийн хагасыг туулна гэж үзжээ. Нэг үед суудал бүтэн тойрог явна.", "This takes half of the circle for one period. In one period the seat goes all the way round."))],
             (f"Радиус $\\frac{{{hi} - {lo}}}{{2}} = {rat(r)}$ м, үе ${T}$ с. Нэг үед суудал $2\\pi \\cdot {rat(r)} = {L(2*PI*r)}$ м явна. ${t}$ секундэд {how} м.", f"The radius is $\\frac{{{hi} - {lo}}}{{2}} = {rat(r)}$ m and the period is ${T}$ s. In one period the seat covers $2\\pi \\cdot {rat(r)} = {L(2*PI*r)}$ m. In ${t}$ seconds it covers {how} m."),
             ("Амплитуд нь дугуйн ямар хэмжээ вэ? Нэг үед суудал ямар зам туулах вэ?", "What length of the wheel is the amplitude? How far does the seat go in one period?"), [f"Eq(2*pi*Rational({hi-lo},2)*{t}/{T}, {ss(v)})"], fig=fg)


@H.kind("modelling", 3, [(5, 2, 4, 4), (6, 3, 6, 3), (4, 2, 5, 2)])
def _(d, a, n, t):
    u = lambda v: (f"${v}$ цаг", f"${v}$ {'hour' if v == 1 else 'hours'}")
    c, e = Q(n - d, a), f"{d} + {wv(a, 'cos', PI / 6, 0, 't')}"
    return P(f"Боомтын усны гүнийг $h = {e}$ метр гэж загварчилжээ. $t$ нь шөнө дундаас хойших хугацаа, цагаар. Хөлөг онгоцонд дор хаяж ${n}$ м гүн хэрэгтэй. Шөнө дунд боомтод байсан хөлөг усны гүн анх хүрэлцэхгүй болохоос өмнө гарах ёстой. Хамгийн оройдоо шөнө дундаас хэдэн цагийн дараа гарах вэ?", f"The depth of water in a harbour is modelled by $h = {e}$ metres, where $t$ is the time in hours after midnight. A ship needs a depth of at least ${n}$ m. It is in the harbour at midnight and must leave before the water first becomes too shallow. How many hours after midnight must it leave at the latest?",
             u(t), [(u(6), "half-period", ("Энэ үед усны түвшин хамгийн нам. Ус үүнээс өмнө хэт гүехэн болсон.", "That is low tide. The water became too shallow before that.")), (u(12 - t), "arith", ("Энэ нь ус буцаж нэмэгдээд гүн дахин хүрэлцэх мөч.", "That is when the water has risen again and is deep enough once more.")), (u(1), "arith", ("Энэ үед ус хангалттай гүн хэвээр. Үүнээс хожуу гарч болно.", "The water is still deep enough then. The ship can leave later."))],
             (f"${e} = {n}$ бол ${fn('cos', PI/6, 't')} = {rat(c)}$. $t = 0$-ээс хойш косинус буурч, энэ утгад анх $\\frac{{\\pi t}}{{6}} = {L(PI*t/6)}$ үед хүрнэ: $t = {t}$.", f"${e} = {n}$ means ${fn('cos', PI/6, 't')} = {rat(c)}$. After $t = 0$ the cosine falls and first reaches this value when $\\frac{{\\pi t}}{{6}} = {L(PI*t/6)}$: $t = {t}$."),
             ("Косинусын график $t = 0$-ээс доошоо явна. Хэрэгтэй гүнд анх хэзээ хүрэх вэ?", "The cosine graph goes down from $t = 0$. When does it first reach the depth needed?"), [f"Eq({d}+{a}*cos(pi*{t}/6), {n})", f"{d}+{a}*cos(pi*{t-1}/6) > {n}", f"{t} < 6"])


@H.kind("figure", 3, [(Q(1, 4), "bottom"), (Q(1, 2), "top"), (Q(1, 5), "left")])
def _(r, pos):
    a, f, x0, y0 = {"bottom": (-1, "cos", 4, 0), "top": (1, "cos", 4, 8), "left": (1, "sin", 0, 4)}[pos]
    rd, b = dec_(r), 1 / r
    e = lambda s_, t: f"$h = {rd} {'-' if s_ < 0 else '+'} {rd}{af(f, t)}$"
    fg = geo_fig({"O": (4, 4), "V": (x0, y0), "g1": (-2, 0), "g2": (12, 0), "a1": (9, 4), "a2": (11.5, 4)}, [circle("O", 4), seg("g1", "g2"), seg("O", "V", rd), {"kind": "ray", "from": "a1", "to": "a2", "color": "accent"}], show=("O", "V"), height=180)
    w = {"bottom": ("хамгийн доор, газарт", "at the bottom, touching the ground"), "top": ("хамгийн дээр", "at the top"), "left": ("төвтэй нэг өндөрт, зүүн талд", "level with the centre, on the left")}[pos]
    st = {"bottom": ("$V$ хамгийн доороос эхлэх тул косинусын өмнө хасах тэмдэг байна.", "$V$ starts at the lowest point, so there is a minus sign before the cosine."), "top": ("$V$ хамгийн дээрээс эхлэх тул косинусын өмнө нэмэх тэмдэг байна.", "$V$ starts at the highest point, so there is a plus sign before the cosine."), "left": ("Дугуй баруун тийш өнхрөхөд зүүн талын цэг дээшээ хөдөлнө. Тиймээс синусын өмнө нэмэх тэмдэг байна.", "When the wheel rolls to the right, a point on its left side goes up. So there is a plus sign before the sine.")}[pos]
    ends = {"bottom": (0, r), "top": (2 * r, r), "left": (r, 2 * r)}[pos]
    turn = f"2\\pi \\cdot {rd}"
    return P(f"Радиус нь ${rd}$ м дугуй баруун тийш гулсалтгүй өнхөрнө. $V$ цэг дугуйн ирмэг дээр байх ба эхэндээ {w[0]} байв. Дугуй $x$ м зам өнхөрсний дараах $V$ цэгийн газраас дээших өндрийг $h = d + a\\{f} bx$ хэлбэрээр бичээрэй. Өндөр метрээр, $b > 0$, $a$ сөрөг байж болно.", f"A wheel of radius ${rd}$ m rolls to the right without slipping. The point $V$ is on its rim. At the start it is {w[1]}. Write the height of $V$ above the ground, in metres, after the wheel has rolled $x$ m, in the form $h = d + a\\{f} bx$ with $b > 0$. The number $a$ may be negative.",
             e(a, arg(b)), [(e(a, arg(2 * PI * b)), "b-as-period", (f"${rd}$ м замд бүтэн эргэнэ гэж үзжээ. Нэг бүтэн эргэлтэд дугуй ${turn}$ м явна.", f"That takes ${rd}$ m for one full turn. In one full turn the wheel rolls ${turn}$ m.")), (e(-a, arg(b)), "a-sign", ("$V$ цэг эхэндээ хаана байсан, аль зүг рүү хөдлөхийг шалгаарай.", "Check where $V$ is at the start and which way it moves.")), (e(a, f"{rd}x"), "b-as-period", ("$b$ нь радиус биш. Нэг эргэлтийн уртаас олно.", "$b$ is not the radius. Find it from the length of one turn."))],
             (f"Нэг бүтэн эргэлтэд дугуй ${turn}$ м явна. Энэ нь үе тул $b = 2\\pi \\div ({turn}) = {b}$. Төвийн өндөр ${rd}$ м, амплитуд ${rd}$ м. {st[0]}", f"In one full turn the wheel rolls ${turn}$ m. That is the period, so $b = 2\\pi \\div ({turn}) = {b}$. The centre is at height ${rd}$ m and the amplitude is ${rd}$ m. {st[1]}"),
             ("Дугуй нэг бүтэн эргэхэд хэдэн метр явах вэ?", "How many metres does the wheel roll in one full turn?"), [f"Eq(2*pi/{b}, 2*pi*{ss(r)})", f"Eq({ss(r)}+({a})*{ss(r)}*{f}(0), {ss(ends[0])})", f"Eq({ss(r)}+({a})*{ss(r)}*{f}({b}*(pi*{ss(r)}/2)), {ss(ends[1])})"], fig=fg)


SEAT = {180: ("-", "sin"), 90: ("+", "cos"), 270: ("-", "cos"), 0: ("+", "sin")}
SEATFB = {180: ("Энэ нь $A$-ийн яг эсрэг талын суудлын өндөр.", "That is the height of the seat directly opposite $A$."), 90: ("Энэ суудал $t = 0$ үед хамгийн дээр байна.", "That seat is at the top at $t = 0$."), 270: ("Энэ суудал $t = 0$ үед хамгийн доор байна.", "That seat is at the bottom at $t = 0$."), 0: ("Энэ нь $A$ суудлын өндөр.", "That is the height of the seat $A$.")}
SEATWHY = {180: ("$B$ нь $t = 0$ үед төвтэй нэг өндөрт байгаа ч доошоо хөдөлж эхэлнэ. $A$ хэдээр өгсөнө, $B$ төдийгөөр уруудна.", "At $t = 0$, $B$ is level with the centre but starts to go down. As much as $A$ rises, $B$ falls."), 90: ("$B$ нь $t = 0$ үед хамгийн дээр байна. Хамгийн их утгаасаа эхэлдэг долгион бол косинус.", "At $t = 0$, $B$ is at the top. The wave that starts at its highest value is a cosine."), 270: ("$B$ нь $t = 0$ үед хамгийн доор байна. Хамгийн бага утгаасаа эхэлдэг долгион бол хасах тэмдэгтэй косинус.", "At $t = 0$, $B$ is at the bottom. The wave that starts at its lowest value is a cosine with a minus sign.")}


@H.kind("figure", 3, [(12, 10, 30, 180), (15, 12, 20, 90), (9, 7, 40, 270)])
def _(d, r, T2, s):
    ar = f"\\frac{{\\pi t}}{{{T2}}}"
    e = lambda k: f"$h = {d} {SEAT[k][0]} {r}\\{SEAT[k][1]}{ar}$"
    on = lambda R, k: (R * math.cos(math.radians(k)), R * math.sin(math.radians(k)))
    gy = -4 * d / r
    fg = geo_fig({"O": (0, 0), "A": on(4, 0), "B": on(4, s), "u1": on(5.2, 25), "u2": on(5.2, 55), "g1": (-6, gy), "g2": (6, gy)}, [circle("O", 4), seg("O", "A"), seg("O", "B"), seg("g1", "g2"), {"kind": "ray", "from": "u1", "to": "u2", "color": "accent"}], show=("O", "A", "B"), height=190)
    v0, v1 = {180: (d, d - r), 90: (d + r, d), 270: (d - r, d)}[s]
    sf = f"{d} {SEAT[s][0]} {r}*{SEAT[s][1]}"
    return P(f"Зурагт аварга эргэх дугуйн $A$, $B$ суудлын $t = 0$ үеийн байрлалыг өгчээ. Дугуй сумны дагуу жигд эргэнэ. $A$ суудлын өндөр $h = {d} + {r}\\sin{ar}$ метр, $t$ секундээр. $B$ суудлын өндрийг ижил үетэй нэг синус эсвэл косинус ашиглаж, фазын шилжилтгүйгээр $h = \\ldots$ хэлбэрээр бичээрэй.", f"The figure shows the seats $A$ and $B$ of a Ferris wheel at $t = 0$. The wheel turns steadily in the direction of the arrow. The height of $A$ is $h = {d} + {r}\\sin{ar}$ metres, with $t$ in seconds. Write the height of $B$ in the form $h = \\ldots$ with a single sine or cosine of the same period and no phase shift.",
             e(s), [(e(k), "a-sign", SEATFB[k]) for k in (180, 90, 270, 0) if k != s], (f"{SEATWHY[s][0]} {e(s)}.", f"{SEATWHY[s][1]} {e(s)}."),
             ("$t = 0$ үед $B$ ямар өндөрт байна вэ, дараа нь аль зүг рүү хөдлөх вэ?", "How high is $B$ at $t = 0$, and which way does it move next?"), [f"Eq({sf}(0), {v0})", f"Eq({sf}(pi/2), {v1})"], fig=fg)


@H.kind("find-the-mistake", 2, [(5, Q(1), ("Сувд", "Suvd")), (10, Q(3, 2), ("Ганзориг", "Ganzorig")), (15, Q(2), ("Мишээл", "Misheel"))])
def _(a, s, nm):
    b, tm = PI / s, dec_(s)
    e = lambda b_, a_=-a: f"$x = {wv(a_, 'cos', b_, 0, 't')}$"
    how = f"$T = 2 \\cdot {tm} = {dec_(2*s)}$"
    return P(f"Дүүжин зүүн захаас баруун зах хүртэл ${tm}$ секундэд очно. Захын хоёр байрлал дундаас ${a}$ см зайтай. $t = 0$ үед дүүжин зүүн захад байна. {nm[0]} дундаас баруун тийш хэмжсэн $x$ зайг {e(2*b)} гэж бичжээ. Үеийн алдааг засаж, зөв загварыг бичээрэй.", f"A pendulum takes ${tm}$ {'second' if s == 1 else 'seconds'} to go from its far left to its far right position. Both of these are ${a}$ cm from the middle. At $t = 0$ it is on the far left. For the distance $x$ to the right of the middle, {nm[1]} wrote {e(2*b)}. Correct the mistake in the period and write the right model.",
             e(b), [(e(2 * b), "half-period", ("Энэ нь бодлогод өгсөн буруу загвар. Зүүн захаас баруун зах хүртэл хагас үе байна.", "That is the wrong model from the problem. From the far left to the far right is half a period.")), (e(b, a), "a-sign", ("Ингэвэл $t = 0$ үед дүүжин баруун захад байна.", "Then the pendulum would be on the far right at $t = 0$.")), (e(b / 2), "half-period", (f"Ингэвэл үе ${dec_(4*s)}$ с болно. Нэг үе нь баруун зах хүрээд буцаж ирэх хугацаа.", f"Then the period would be ${dec_(4*s)}$ s. One period is the time to the far right and back."))],
             (f"Нэг үе нь баруун зах хүрээд буцаж ирэх хугацаа: {how} с. $b = \\frac{{2\\pi}}{{{dec_(2*s)}}} = {L(b)}$. Зөв загвар {e(b)}.", f"One period is the time there and back: {how} s. $b = \\frac{{2\\pi}}{{{dec_(2*s)}}} = {L(b)}$. The right model is {e(b)}."),
             ("Дүүжин анхны байрлалдаа хэдэн секундийн дараа эргэж ирэх вэ?", "After how many seconds is the pendulum back where it started?"), [f"Eq(-{a}*cos(0), -{a})", f"Eq(-{a}*cos({ss(b)}*{ss(s)}), {a})", f"Eq(2*pi/{ss(b)}, {ss(2*s)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("График зураад тэгш хэм, хамгийн их утга, үеийг хамтад нь ашиглаарай.", "Draw a graph and use symmetry, greatest values and periods together."),
         ("Долгионы бүх шинжийг нэг бодлогод хослуулах.", "Combine all the properties of waves in one problem."),
         ("Томьёо хэрэглэхээс өмнө хэлбэрийг нь зураарай.", "Sketch the shape before using a formula."))

X1 = [("\\sin(2\\pi\\sin x) = 0", 8, [(5, ("Энэ нь $\\sin x$-ийн боломжит утгын тоо. Утга бүрд хэдэн $x$ харгалзахыг тоолох үлджээ.", "That is the number of possible values of $\\sin x$. Count how many $x$ belong to each value.")), (10, ("$\\sin x = 1$ ба $\\sin x = -1$ тус бүр ганц шийдтэй.", "$\\sin x = 1$ and $\\sin x = -1$ have only one solution each.")), (4, ("$\\sin x = \\pm\\frac{1}{2}$ байх тохиолдлыг орхижээ.", "The cases $\\sin x = \\pm\\frac{1}{2}$ were missed."))],
       ("Гадна талын синус тэг байхын тулд $2\\pi\\sin x$ нь $\\pi$-ийн бүхэл үржвэр, өөрөөр хэлбэл $\\sin x = 0$, $\\pm\\frac{1}{2}$, $\\pm 1$. $\\sin x = 0$ нь $2$ шийдтэй. $\\sin x = \\pm\\frac{1}{2}$ нийт $4$, $\\sin x = \\pm 1$ нийт $2$ шийдтэй: $2 + 4 + 2 = 8$.", "For the outer sine to be zero, $2\\pi\\sin x$ must be a whole multiple of $\\pi$, so $\\sin x = 0$, $\\pm\\frac{1}{2}$, $\\pm 1$. $\\sin x = 0$ has $2$ solutions, $\\sin x = \\pm\\frac{1}{2}$ has $4$ in all and $\\sin x = \\pm 1$ has $2$ in all: $2 + 4 + 2 = 8$."), [f"Eq(sin(2*pi*sin({t}*pi)), 0)" for t in ("0", "Rational(1,6)", "Rational(1,2)", "Rational(5,6)", "1", "Rational(7,6)", "Rational(3,2)", "Rational(11,6)")]),
      ("\\sin(\\pi\\cos x) = 1", 2, [(1, ("$\\cos x = \\frac{1}{2}$ утгыг долгион нэг үед хоёр удаа авна.", "The wave takes the value $\\cos x = \\frac{1}{2}$ twice in one period.")), (4, ("$\\cos x = -\\frac{1}{2}$ үед дотор тал $-\\frac{\\pi}{2}$ болж, гадна талын синус $-1$ байна.", "For $\\cos x = -\\frac{1}{2}$ the inside is $-\\frac{\\pi}{2}$ and the outer sine is $-1$.")), (0, ("$\\pi\\cos x$ нь $-\\pi$ ба $\\pi$-ийн хоорондох бүх утгыг авах тул $\\frac{\\pi}{2}$ болж чадна.", "$\\pi\\cos x$ takes every value from $-\\pi$ to $\\pi$, so it can be $\\frac{\\pi}{2}$."))],
       ("$-\\pi \\le \\pi\\cos x \\le \\pi$ тул гадна талын синус зөвхөн дотор тал нь $\\frac{\\pi}{2}$ үед $1$ болно. Иймд $\\cos x = \\frac{1}{2}$. Косинус нэг үед энэ утгыг $2$ удаа авна.", "Since $-\\pi \\le \\pi\\cos x \\le \\pi$, the outer sine is $1$ only when the inside is $\\frac{\\pi}{2}$. So $\\cos x = \\frac{1}{2}$, and the cosine takes this value $2$ times in one period."), ["Eq(sin(pi*cos(pi/3)), 1)", "Eq(sin(pi*cos(5*pi/3)), 1)", "Eq(sin(pi*cos(2*pi/3)), -1)"]),
      ("\\cos(2\\pi\\sin x) = 1", 4, [(3, ("Энэ нь $\\sin x$-ийн боломжит утгын тоо. $\\sin x = 0$ нь хоёр шийдтэй.", "That is the number of possible values of $\\sin x$. But $\\sin x = 0$ has two solutions.")), (2, ("$\\sin x = \\pm 1$ байх тохиолдлыг бас тооцоорой.", "Count the cases $\\sin x = \\pm 1$ as well.")), (8, ("$\\sin x = \\pm\\frac{1}{2}$ үед дотор тал $\\pm\\pi$ болж, гадна талын косинус $-1$ байна.", "For $\\sin x = \\pm\\frac{1}{2}$ the inside is $\\pm\\pi$ and the outer cosine is $-1$."))],
       ("$-2\\pi \\le 2\\pi\\sin x \\le 2\\pi$ тул гадна талын косинус зөвхөн дотор тал нь $-2\\pi$, $0$, $2\\pi$ үед $1$ болно. $\\sin x = 0$ нь $2$, $\\sin x = 1$ ба $\\sin x = -1$ тус бүр $1$ шийдтэй: $2 + 1 + 1 = 4$.", "Since $-2\\pi \\le 2\\pi\\sin x \\le 2\\pi$, the outer cosine is $1$ only when the inside is $-2\\pi$, $0$ or $2\\pi$. $\\sin x = 0$ has $2$ solutions, $\\sin x = 1$ and $\\sin x = -1$ have $1$ each: $2 + 1 + 1 = 4$."), ["Eq(cos(2*pi*sin(0)), 1)", "Eq(cos(2*pi*sin(pi)), 1)", "Eq(cos(2*pi*sin(pi/2)), 1)", "Eq(cos(2*pi*sin(3*pi/2)), 1)", "Eq(cos(2*pi*sin(pi/6)), -1)"])]


@X.kind("multi-step", 5, [0, 1, 2])
def _(i):
    e, v, w, why, chk = X1[i]
    return P(f"$0 \\le x < 2\\pi$ завсарт ${e}$ тэгшитгэл хэдэн шийдтэй вэ?", f"How many solutions does ${e}$ have for $0 \\le x < 2\\pi$?",
             f"${v}$", [(f"${t}$", "count", fb) for t, fb in w], why, ("Дотор талын илэрхийлэл ямар утгуудыг авч чадахыг эхэлж олоорой.", "First find what values the inside can take."), chk)


BOTH1 = ("Аль ч нэмэгдэхүүн $1$-ээс хэтрэхгүй тул хоёулаа $1$ байх ёстой.", "Neither term is above $1$, so both must be $1$.")
X2 = [("\\sin x + \\sin 5x", 1, [(5, ("$\\sin 5x = 1$ байх $x$ тав бий, гэхдээ $\\sin x$ ч зэрэг $1$ байх ёстой.", "There are five $x$ with $\\sin 5x = 1$, but $\\sin x$ must be $1$ at the same time.")), (0, ("$x = \\frac{\\pi}{2}$ гэж шалгаарай.", "Test $x = \\frac{\\pi}{2}$.")), (2, ("$\\sin x = 1$ нь энэ завсарт ганц шийдтэй.", "$\\sin x = 1$ has only one solution in this interval."))],
       (BOTH1[0] + " $\\sin x = 1$ нь зөвхөн $x = \\frac{\\pi}{2}$ дээр биелнэ. Тэнд $\\sin\\frac{5\\pi}{2} = 1$ тул тохирно.", BOTH1[1] + " $\\sin x = 1$ only at $x = \\frac{\\pi}{2}$, and there $\\sin\\frac{5\\pi}{2} = 1$, so it works."), ["Eq(sin(pi/2)+sin(5*pi/2), 2)"]),
      ("\\cos 2x + \\cos 4x", 2, [(1, ("$x = 0$-ээс гадна $x = \\pi$ бас тохирно.", "Besides $x = 0$, $x = \\pi$ works too.")), (4, ("$\\cos 4x = 1$ байх дөрвөн $x$-ийн хоёрт нь $\\cos 2x = -1$ байна.", "At two of the four $x$ with $\\cos 4x = 1$ we have $\\cos 2x = -1$.")), (3, ("$x = 2\\pi$ завсарт орохгүй.", "$x = 2\\pi$ is not in the interval."))],
       (BOTH1[0] + " $\\cos 2x = 1$ нь $x = 0$ ба $x = \\pi$ дээр биелнэ. Энэ хоёрт $\\cos 4x$ ч $1$ байна.", BOTH1[1] + " $\\cos 2x = 1$ at $x = 0$ and $x = \\pi$, and there $\\cos 4x$ is $1$ too."), ["Eq(cos(0)+cos(0), 2)", "Eq(cos(2*pi)+cos(4*pi), 2)", "Eq(cos(pi), -1)"]),
      ("\\sin x + \\sin 3x", 0, [(1, ("$x = \\frac{\\pi}{2}$ дээр $\\sin 3x = -1$ байна.", "At $x = \\frac{\\pi}{2}$ we have $\\sin 3x = -1$.")), (3, ("$\\sin 3x = 1$ байх гурван $x$ бий, гэхдээ тэнд $\\sin x$ нь $1$ биш.", "There are three $x$ with $\\sin 3x = 1$, but $\\sin x$ is not $1$ there.")), (2, ("Хоёр нэмэгдэхүүн зэрэг $1$ байх $x$ хэрэгтэй. Тийм $x$ бий эсэхийг шалгаарай.", "Both terms must be $1$ at the same $x$. Check whether there is such an $x$."))],
       (BOTH1[0] + " $\\sin x = 1$ нь зөвхөн $x = \\frac{\\pi}{2}$ дээр биелэх ч тэнд $\\sin\\frac{3\\pi}{2} = -1$. Шийдгүй.", BOTH1[1] + " $\\sin x = 1$ only at $x = \\frac{\\pi}{2}$, but there $\\sin\\frac{3\\pi}{2} = -1$. There are no solutions."), ["Eq(sin(pi/2)+sin(3*pi/2), 0)"])]


@X.kind("multi-step", 4, [0, 1, 2])
def _(i):
    e, v, w, why, chk = X2[i]
    return P(f"$0 \\le x < 2\\pi$ завсарт ${e} = 2$ тэгшитгэл хэдэн шийдтэй вэ? Шийдгүй бол $0$ гэж бичээрэй.", f"How many solutions does ${e} = 2$ have for $0 \\le x < 2\\pi$? Write $0$ if there are none.",
             f"${v}$", [(f"${t}$", "count", fb) for t, fb in w], why, ("Нэмэгдэхүүн бүр хамгийн ихдээ хэд байх вэ?", "How large can each term be at most?"), chk)


@X.kind("figure", 4, [(3, 2, "sin", 8, 8), (5, 3, "cos", 12, 6), (3, 1, "cos", 4, 6)])
def _(d, a, f, T, n):
    b = 2 * PI / T
    v = d * n
    f_ = wf(a, f, b, d)
    return P(f"Зурагт $y = {d} + {wv(a, f, b)}$ график, $x$ тэнхлэг, $x = 0$ ба $x = {n}$ шулуунаар хүрээлэгдсэн дүрсийг будаж үзүүлжээ. Тэгш хэмийг ашиглаж дүрсийн талбайг олоорой.", f"The shaded region in the figure is bounded by the graph of $y = {d} + {wv(a, f, b)}$, the $x$-axis and the lines $x = 0$ and $x = {n}$. Use symmetry to find its area.",
             f"${v}$", [(f"${(d+a)*n}$", "midline", ("Хамгийн их өндрөөр тэгш өнцөгт авчээ. Дүрсийн талбай үүнээс бага.", "That is a rectangle with the greatest height. The region is smaller.")), (f"${(d-a)*n}$", "midline", ("Хамгийн бага өндрөөр тэгш өнцөгт авчээ. Дүрсийн талбай үүнээс их.", "That is a rectangle with the least height. The region is larger.")), (f"${a*n}$", "whole-swing", ("Амплитудыг өндөр гэж авчээ. Дундаж шугамын өндрийг авна.", "The amplitude was taken as the height. Use the height of the midline."))],
             (f"Дундаж шугам $y = {d}$. Түүнээс дээш гарсан хэсэг доод талын хонхорыг яг дүүргэнэ. Иймд талбай нь суурь ${n}$, өндөр ${d}$ тэгш өнцөгтийнхтэй тэнцүү: ${n} \\cdot {d} = {v}$.", f"The midline is $y = {d}$. The part above it exactly fills the hollow below it. So the area is that of a rectangle with base ${n}$ and height ${d}$: ${n} \\cdot {d} = {v}$."),
             ("Дундаж шугамаас дээш гарсан хэсгийг таслаад доорх хонхорт тавиад үзээрэй.", "Cut off the part above the midline and try to put it into the hollow below."), [f"Eq(integrate({d}+{a}*{f}({ss(b)}*x), (x, 0, {n})), {v})"],
             fig=gf([f_], 0, n, 1, (0, d + a + 1), pi=False, hl=(d,), shade=(f_, 0, n), h=5))


X4 = [(("синус", "\\sin", "хамгийн их", 3), ("greatest",), Q(9, 4),
       [(Q(3), ("$b = 3$ тохирох ч үүнээс бага утга бий. Гурав дахь оргилын дараа долгионыг дуусгах шаардлагагүй.", "$b = 3$ works, but there is a smaller value. The wave need not be finished after the third peak.")), (Q(5, 4), ("Ингэвэл завсарт хоёр л оргил орно.", "Then only two peaks lie in the interval.")), (Q(2), ("Гурав дахь оргил хүртэл хоёр бүтэн үе, дээр нь дөрөвний нэг үе хэрэгтэй.", "Up to the third peak we need two whole periods and another quarter."))],
       ("Синусын гурав дахь оргил $bx = \\frac{\\pi}{2} + 4\\pi = \\frac{9\\pi}{2}$ үед гарна. Энэ нь $x = 2\\pi$-ээс хойш байж болохгүй: $2\\pi b \\ge \\frac{9\\pi}{2}$, $b \\ge \\frac{9}{4}$.", "The third peak of the sine comes at $bx = \\frac{\\pi}{2} + 4\\pi = \\frac{9\\pi}{2}$. It must not come after $x = 2\\pi$: $2\\pi b \\ge \\frac{9\\pi}{2}$, so $b \\ge \\frac{9}{4}$."), ["Eq(sin(Rational(9,4)*2*pi), 1)", "Eq(Rational(9,4)*2*pi, pi/2+4*pi)"]),
      (("косинус", "\\cos", "хамгийн их", 4), ("greatest",), Q(3),
       [(Q(4), ("Энэ үед $x = 0$ дээрх оргилтой нийлээд таван оргил болно.", "Together with the peak at $x = 0$ that makes five peaks.")), (Q(13, 4), ("Энэ нь синусын дөрөв дэх оргилоор бодсон утга. Косинус $x = 0$ дээр оргилтой.", "That is worked out from the fourth peak of a sine. The cosine already has a peak at $x = 0$.")), (Q(2), ("Ингэвэл гурван л оргил орно.", "Then there are only three peaks."))],
       ("Косинусын эхний оргил $x = 0$ дээр байна. Дөрөв дэх нь $bx = 6\\pi$ үед гарна. $2\\pi b \\ge 6\\pi$, $b \\ge 3$.", "The first peak of the cosine is at $x = 0$. The fourth comes at $bx = 6\\pi$. So $2\\pi b \\ge 6\\pi$ and $b \\ge 3$."), ["Eq(cos(3*2*pi), 1)", "Eq(3*2*pi, 6*pi)"]),
      (("синус", "\\sin", "хамгийн бага", 2), ("least",), Q(7, 4),
       [(Q(2), ("$b = 2$ тохирох ч үүнээс бага утга бий. Хоёр дахь хотгорын дараа долгионыг дуусгах шаардлагагүй.", "$b = 2$ works, but there is a smaller value. The wave need not be finished after the second trough.")), (Q(5, 4), ("Энэ нь хоёр дахь оргилоор бодсон утга. Асуусан нь хотгор.", "That is worked out from the second peak. The question is about troughs.")), (Q(3, 4), ("Ингэвэл завсарт нэг л хотгор орно.", "Then only one trough lies in the interval."))],
       ("Синусын хоёр дахь хотгор $bx = \\frac{3\\pi}{2} + 2\\pi = \\frac{7\\pi}{2}$ үед гарна. $2\\pi b \\ge \\frac{7\\pi}{2}$, $b \\ge \\frac{7}{4}$.", "The second trough of the sine comes at $bx = \\frac{3\\pi}{2} + 2\\pi = \\frac{7\\pi}{2}$. So $2\\pi b \\ge \\frac{7\\pi}{2}$ and $b \\ge \\frac{7}{4}$."), ["Eq(sin(Rational(7,4)*2*pi), -1)", "Eq(Rational(7,4)*2*pi, 3*pi/2+2*pi)"])]


@X.kind("reverse", 5, [0, 1, 2])
def _(i):
    (_n, f, wh, n), (en,), v, w, why, chk = X4[i]
    return P(f"$b > 0$. $0 \\le x \\le 2\\pi$ завсарт $y = {f} bx$ функц {wh} утгаа яг ${n}$ удаа авна. $b$-гийн хамгийн бага боломжит утгыг олоорой.", f"$b > 0$. For $0 \\le x \\le 2\\pi$ the function $y = {f} bx$ takes its {en} value exactly ${n}$ times. Find the least possible value of $b$.",
             m(v), [(m(t), "count", fb) for t, fb in w], why, ("Хэрэгтэй хамгийн сүүлчийн цэг $x = 2\\pi$-ээс хойш гарч болохгүй.", "The last point needed must not come after $x = 2\\pi$."), chk)


@X.kind("figure", 5, [(6, 2, 4), (4, 1, 3), (10, 2, 10)])
def _(a, p, q):
    T = p + q
    th, b = PI * p / T, 2 * PI / T
    k = a * sp.cos(th)
    x1, half = Q(T, 4) - Q(p, 2), rat(Q(p, 2))
    kk = float(k)
    how = f"$k = {a}\\cos\\left({L(b)} \\cdot {half}\\right) = {a}\\cos{L(th)} = {L(k)}$."
    fsin = ("Оргилоос хэмжихэд долгион синус биш, косинус болно.", "Measured from the peak the wave is a cosine, not a sine.")
    ww = [(m(sp.simplify(a * sp.cos(2 * th))), "arith", ("$AB$-г бүхэлд нь авчээ. Оргил нь $AB$-ийн голд байгаа тул хагасыг нь авна.", "The whole of $AB$ was used. The peak is above the middle of $AB$, so take half of it.")),
          (m(a * sp.sin(th)), "a-sign", fsin), (m(a * (1 - Q(p, 2) / Q(T, 4))), "arith", ("Оргил ба дундаж шугамын хооронд графикийг шулуун гэж үзжээ. Долгион муруй шугам.", "The graph was taken as straight between the peak and the midline. A wave is curved.")), (m(a), "arith", ("Энэ нь оргилын өндөр.", "That is the height of the peak."))]
    return P(f"$y = {a}\\sin bx$ графикийг $y = k$ шулуун дараалсан $A$, $B$, $C$ цэгүүдэд огтолжээ. $b > 0$, $k > 0$, $AB = {p}$, $BC = {q}$. $k$-гийн яг утгыг олоорой.", f"The line $y = k$ cuts the graph of $y = {a}\\sin bx$ at the neighbouring points $A$, $B$ and $C$. Here $b > 0$, $k > 0$, $AB = {p}$ and $BC = {q}$. Find the exact value of $k$.",
             m(k), [z for z in ww if z[0] != m(k)],
             (f"$AC = {p} + {q} = {T}$ нь үе, $b = {L(b)}$. Оргил нь $AB$-ийн голд тул $A$-аас ${half}$ зайд байна. Оргилоос тоолбол долгион косинус болно: {how}", f"$AC = {p} + {q} = {T}$ is the period, so $b = {L(b)}$. The peak is above the middle of $AB$, ${half}$ from $A$. Counted from the peak the wave is a cosine: {how}"),
             ("$AC$ нь юутай тэнцүү вэ? Оргил нь $AB$-ийн аль хэсэгт байх вэ?", "What is $AC$ equal to? Where is the peak above $AB$?"), [f"Eq(simplify({a}*sin({ss(b)}*{ss(x1 + z)})-{ss(k)}), 0)" for z in (0, p, T)],
             fig=gf([wf(a, "sin", b)], 0, Q(3, 2) * T, Q(T, 4), (-a, a), pi=False, nox=True, noy=True, ys=a, hl=(kk,), pts={"A": (x1, kk), "B": (x1 + p, kk), "C": (x1 + T, kk)}, h=4.4))


PARTS = [A, B, C, D, E, FF, G, H, X]
