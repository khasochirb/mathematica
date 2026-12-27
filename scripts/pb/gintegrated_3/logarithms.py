# -*- coding: utf-8 -*-
"""Integrated Math 3 · Exponential and logarithmic functions.

Skill: read a logarithm as the exponent that is asked for, move between the two
forms, use the laws and the change of base, solve equations with the unknown in
an exponent or inside a logarithm, and use all this for growth and decay.
What goes wrong: a logarithm taken for a division, a sum split inside a
logarithm, a difference on a log scale read as a difference of the numbers, a
quotient of logarithms taken for the logarithm of a quotient, a root kept that
makes the inside negative, equal steps of growth added instead of multiplied.
Can do it: find the exponent in a count, a figure, a probability or a story,
write the equation, solve it exactly, reject what does not fit and say how the
answer behaves when a given number changes. No calculator: approximate
logarithms are given.
"""
import math
from fractions import Fraction

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, W, big, curve, geo_fig, lin, note, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "exponential-and-logarithmic-functions", "im3-lo"
TITLE = ("Илтгэгч ба логарифм функц", "Exponential & Logarithmic Functions")
BLURB = ("Илтгэгчийг асуух логарифм, түүний график ба хэмжүүр, логарифмын чанар, суурь солих, илтгэгч ба логарифм тэгшитгэл, өсөлт ба бууралт.",
         "The logarithm as the exponent asked for, its graph and scale, the log laws, change of base, exponential and logarithmic equations, growth and decay.")
MASTERY = {
    "skill": ("Логарифмыг илтгэгч гэж ойлгож, чанар, суурь солих томьёо, тэгшитгэл, өсөлт ба бууралтын загварт хэрэглэнэ.",
              "Understand a logarithm as an exponent and use it in the laws, in change of base, in equations and in models of growth and decay."),
    "mistakes": [
        ("$\\log_2 32$-ыг $32 : 2$ гэж бодох.", "Reading $\\log_2 32$ as $32 : 2$."),
        ("$\\log_b (x + y)$-ийг $\\log_b x + \\log_b y$ гэж задлах.", "Splitting $\\log_b (x + y)$ into $\\log_b x + \\log_b y$."),
        ("Логарифм хэмжүүр дээрх зайг тоонуудын ялгавар гэж унших.", "Reading a distance on a log scale as a difference of the numbers."),
        ("Логарифмуудын ногдворыг ногдворын логарифмтай андуурах.", "Confusing a quotient of logarithms with the logarithm of a quotient."),
        ("Логарифмын доторх илэрхийллийг сөрөг болгодог шийдийг үлдээх.", "Keeping a root that makes the inside of a logarithm negative."),
        ("Илтгэгч өсөлтийн үржүүлэгчүүдийг үржүүлэхийн оронд нэмэх.", "Adding growth factors instead of multiplying them."),
    ],
    "canDo": ("Тоолол, зураг, магадлал, өгүүлбэрт нуугдсан илтгэгчийг олж, тэгшитгэл зохиож, яг хариуг логарифмаар бичээд, тохирохгүй шийдийг хасна.",
              "Find the exponent hidden in a count, a figure, a probability or a story, write an equation, give the exact answer as a logarithm and reject a root that does not fit."),
}
WHY.update({
    "off-one": ("Нэгээр зөрсөн байна. Зэргийг бодож шалгаарай.", "It is out by one. Work out the power to check."),
    "example": ("Гурван үгийн нэгээр хариулна. Хэд хэдэн тоо орлуулж шалгаарай.", "Answer with one of the three words. Try it with a few numbers."),
    "line-ok": ("Энэ мөр өмнөх мөрөөсөө зөв гарсан. Алдаа дараа нь гарсан.", "This line follows correctly from the one before. The mistake comes later."),
    "line-after": ("Энэ мөр буруу хариунд хүргэсэн ч алдаа үүнээс өмнө гарсан.", "The answer is already wrong here, but the mistake was made in an earlier line."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${v if isinstance(v, str) else rat(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def L(b, x):
    """log_b x as printed; base 10 has no base written."""
    return f"\\log {x}" if b == 10 else f"\\log_{{{b}}} {x}"


SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def lt(b, x):
    """log_b x as plain text inside a figure."""
    return f"log{'' if b == 10 else str(b).translate(SUB)} {x}"


def lg(b, k=1.0, s=0.0, c=0.0):
    """x -> log_b(kx + s) + c, None where it is undefined."""
    return lambda x: math.log(k * x + s) / math.log(b) + c if k * x + s > 1e-9 else None


def close(a, b, e=1e-9):
    assert abs(float(a) - float(b)) < e, (float(a), float(b))


def sketch(x, y, curves=(), pts=None, segs=(), shade=None, texts=(), wide=10.0, high=6.0, height=190, names=("x", "y"), blue=()):
    """Axes without numbers and graphs drawn to their equations. pts: {letter: (x, y)}; segs: [(x1, y1, x2, y2, options)];
    texts: [(x, y, text)]; shade: corners of a filled region."""
    X = lambda t: (t - x[0]) / (x[1] - x[0]) * wide
    Y = lambda t: (t - y[0]) / (y[1] - y[0]) * high
    p, o = {}, []

    def line(i, a, b, **kw):
        p[i + "s"], p[i + "e"] = a, b
        o.append(seg(i + "s", i + "e", **kw))
    if shade:
        for i, (a, b) in enumerate(shade):
            p[f"sh{i}"] = (X(a), Y(b))
        o.append(polygon(*[f"sh{i}" for i in range(len(shade))], fill=True))
    line("ax", (0, Y(0)), (wide + .3, Y(0)))
    line("ay", (X(0), 0), (X(0), high + .3))
    p["nx"], p["ny"] = (wide + .75, Y(0)), (X(0), high + .75)
    o += [note("nx", names[0]), note("ny", names[1])]
    for j, (a, b, c, d, kw) in enumerate(segs):
        line(f"m{j}", (X(a), Y(b)), (X(c), Y(d)), **kw)
    for j, f in enumerate(curves):
        for r, run in enumerate(curve(f, x, y, 160)):
            ids = []
            for i, (a, b) in enumerate(run):
                p[f"c{j}_{r}_{i}"] = (X(a), Y(b))
                ids.append(f"c{j}_{r}_{i}")
            o.append(polygon(*ids, *ids[-2:0:-1], color="blue" if j in blue else "accent"))
    for j, (a, b, t) in enumerate(texts):
        p[f"t{j}"] = (X(a), Y(b))
        o.append(note(f"t{j}", t))
    for k, (a, b) in (pts or {}).items():
        p[k] = (X(a), Y(b))
    return geo_fig(p, o, show=tuple(pts or ()), height=height)


def scale_line(ticks, dots=(), height=95):
    """A straight scale from 0 to 10: ticks [(place, text)], dots [(place, letter)]."""
    p, o = {"l": (0, 0), "r": (10, 0), "up": (5, .9)}, [seg("l", "r")]
    for i, (t, s) in enumerate(ticks):
        p[f"a{i}"], p[f"b{i}"], p[f"n{i}"] = (t, -.2), (t, .2), (t, -.75)
        o.append(seg(f"a{i}", f"b{i}"))
        if s:
            o.append(note(f"n{i}", s))
    for t, s in dots:
        p[s] = (t, 0)
    return geo_fig(p, o, show=[s for _, s in dots], height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Логарифм юуг тоолох вэ", "What a logarithm counts"),
         ("$\\log_b x$ бол $1$-ээс $x$ хүртэл $b$-гээр хэдэн удаа үржүүлэхийг заана. $b^y = x$ ба $y = \\log_b x$ нэг утгатай.", "$\\log_b x$ tells how many times to multiply by $b$ to get from $1$ to $x$. $b^y = x$ and $y = \\log_b x$ say the same."),
         ("Логарифмыг алхмын тоо, илтгэгч гэж уншиж, зураг ба тоололд хэрэглэх.", "Read a logarithm as a number of steps, an exponent, in figures and counts."),
         ("Логарифм бүрийг «суурийг ямар зэрэгт дэвшүүлэх вэ» гэсэн асуулт болгож уншаарай.", "Read every logarithm as the question “to what power is the base raised?”"))


def cut_fig(parts, steps):
    """A rectangle cut again and again; the last piece is shaded. parts 4 = both ways at once."""
    W_, H_ = 9.0, 6.0
    x0, y0, x1, y1 = 0.0, 0.0, W_, H_
    p, o, j = {}, [], 0

    def rect(t, a, b, c, d, **kw):
        p.update({t + "1": (a, b), t + "2": (c, b), t + "3": (c, d), t + "4": (a, d)})
        o.append(polygon(t + "1", t + "2", t + "3", t + "4", **kw))

    def line(a, b, c, d):
        nonlocal j
        p[f"u{j}"], p[f"v{j}"] = (a, b), (c, d)
        o.append(seg(f"u{j}", f"v{j}"))
        j += 1
    lines, area = [], Fraction(1)
    for i in range(steps):
        dx, dy = x1 - x0, y1 - y0
        if parts == 4:
            lines += [(x0 + dx / 2, y0, x0 + dx / 2, y1), (x0, y0 + dy / 2, x1, y0 + dy / 2)]
            x0, y0 = x0 + dx / 2, y0 + dy / 2
        elif i % 2 == 0:
            lines += [(x0 + dx * k / parts, y0, x0 + dx * k / parts, y1) for k in range(1, parts)]
            x0 = x1 - dx / parts
        else:
            lines += [(x0, y0 + dy * k / parts, x1, y0 + dy * k / parts) for k in range(1, parts)]
            y0 = y1 - dy / parts
        area /= parts
    close((x1 - x0) * (y1 - y0) / (W_ * H_), area)
    rect("s", x0, y0, x1, y1, fill=True)
    rect("w", 0, 0, W_, H_)
    for q in lines:
        line(*q)
    return geo_fig(p, o, height=190)


@A.kind("figure", 1, [(2, 5, 2), (3, 3, 3), (4, 3, 2)])
def _(c, k, b):
    r = c ** k
    e = round(math.log(r, b))
    assert b ** e == r
    return P(f"Зурагт тэгш өнцөгтийг ${c}$ тэнцүү хэсэгт хуваагаад, гарсан нэг хэсгийг дахин ${c}$ тэнцүү хэсэгт хуваах үйлдлийг давтжээ. Бүтэн тэгш өнцөгтийн талбай $S$, будсан хэсгийн талбай $T$ бол ${L(b, F('S', 'T'))}$ хэдтэй тэнцүү вэ?",
             f"In the figure a rectangle is cut into ${c}$ equal parts, one of the parts is again cut into ${c}$ equal parts, and so on. The area of the whole rectangle is $S$ and the area of the shaded part is $T$. What is ${L(b, F('S', 'T'))}$ equal to?",
             n(e), [w(r, "power-not-exponent", f"Энэ бол ${F('S', 'T')}$ харьцаа өөрөө. Логарифм нь ${b}$ суурийн илтгэгчийг асууна.", f"That is the ratio ${F('S', 'T')}$ itself. The logarithm asks for the exponent of the base ${b}$."),
                    w(k - 1, "wrong-count", "Хэдэн алхам хийснийг дахин тоолоорой.", "Count the steps again.") if c == b else w(k, "wrong-count", f"Энэ бол алхмын тоо. Алхам бүрд талбай ${b}$ биш, ${c}$ дахин багасна.", f"That is the number of steps. Each step makes the area ${c}$ times smaller, not ${b}$ times."),
                    w(c * k, "multiply", f"Алхмын тоог {W(c, 'ins')} үржүүлжээ. Талбай алхам бүрд ${c}$ дахин багасдаг.", f"This multiplies the number of steps by ${c}$. The area becomes ${c}$ times smaller in each step."),
                    w(e + 1, "off-one", *WHY["off-one"]), w(r // b, "divide", "Логарифм бол хуваах үйлдэл биш.", "A logarithm is not a division.")],
             (f"Зурагт ${k}$ удаа хуваасан, удаа бүрд талбай ${c}$ дахин багасна. Иймд ${F('S', 'T')} = {c}^{{{k}}} = {r}$. ${b}^{{{e}}} = {r}$ тул логарифм нь ${e}$.",
              f"There are ${k}$ steps, and each makes the area ${c}$ times smaller. So ${F('S', 'T')} = {c}^{{{k}}} = {r}$. Since ${b}^{{{e}}} = {r}$, the logarithm is ${e}$."),
             ("Нэг удаа хуваахад талбай хэд дахин багасах вэ? Хэдэн удаа хуваасан бэ?", "By what factor does one step shrink the area? How many steps are there?"),
             [f"Eq({b}**{e}, {c}**{k})"], fig=cut_fig(c, k))


@A.kind("modelling", 2, [(100,), (500,), (3000,)])
def _(N):
    q = math.ceil(math.log2(N))
    assert 2 ** (q - 1) < N <= 2 ** q
    return P(f"Анар $1$-ээс ${big(N)}$ хүртэлх нэг натурал тоо бодов. Асуулт бүрд тэр зөвхөн «тийм» эсвэл «үгүй» гэж үнэн хариулна. Ямар ч тоо бодсон байлаа гэсэн түүнийг заавал олохын тулд хамгийн цөөндөө хэдэн асуулт хэрэгтэй вэ?",
             f"Anar thinks of a whole number from $1$ to ${big(N)}$. To every question the only answers are “yes” or “no”, and they are true. What is the least number of questions that is always enough to find the number, whatever it is?",
             n(q), [w(q - 1, "off-one", f"${q-1}$ асуултын хариулт ${2**(q-1)}$ янз байна. Энэ нь ${big(N)}$ тоог ялгахад хүрэлцэхгүй.", f"${q-1}$ answers can come in ${2**(q-1)}$ ways. That is not enough to tell ${big(N)}$ numbers apart."),
                    w(N // 2, "divide", "Асуулт бүр хоёр тоо биш, үлдсэн тоонуудын хагасыг хасаж чадна.", "A question can rule out half of the numbers that are left, not just two of them."),
                    w(N - 1, "one-by-one", "Тоонуудыг нэг нэгээр нь асуух нь хамгийн муу арга. Хагасаар нь хасаж болно.", "Asking about one number at a time is the slowest way. Half of them can be ruled out at once.")],
             (f"$q$ асуултын хариулт $2^q$ янз байж болно. Иймд $2^q \\ge {big(N)}$ байх ёстой. $2^{{{q-1}}} = {2**(q-1)}$ хүрэлцэхгүй, $2^{{{q}}} = {2**q}$ хүрэлцэнэ. Асуулт бүрээр үлдсэн тоонуудыг аль болох тэнцүү хуваавал ${q}$ асуулт хангалттай.",
              f"The answers to $q$ questions can come in $2^q$ ways, so we need $2^q \\ge {big(N)}$. $2^{{{q-1}}} = {2**(q-1)}$ is not enough and $2^{{{q}}} = {2**q}$ is. If every question splits the remaining numbers as evenly as possible, ${q}$ questions are enough."),
             ("Нэг асуулт үлдсэн тоонуудыг хоёр хэсэгт хуваана. Их хэсэг нь хамгийн багадаа хэд байх вэ?", "One question splits the remaining numbers into two groups. How small can the larger group be?"),
             [f"2**{q-1} < {N}", f"2**{q} >= {N}"])


@A.kind("figure", 1, [(4, 2, Q(1, 2)), (2, Q(1, 3), Q(1, 2)), (Q(1, 2), 4, 3)])
def _(a, b, c):
    val = {"a": a, "b": b, "c": c}
    B_ = {k: float(v) for k, v in val.items()}
    assert len(set(B_.values())) == 3
    o = sorted(B_, key=B_.get)
    X, Y = (-1, 9), (-4, 4)
    at = {k: next(x for x in (8, 4, 9, 2, 3) if abs(math.log(x) / math.log(B_[k])) <= 3.2 and x not in (v, 1 / v)) for k, v in B_.items()}
    pts = [(at[k], round(math.log(at[k]) / math.log(B_[k]), 4), k.upper()) for k in "abc"]
    ch = lambda s: "$" + " < ".join(s) + "$"
    end = sorted(B_, key=lambda k: math.log(8) / math.log(B_[k]))
    s = ", ".join(f"${k} = {rat(val[k])}$" for k in "abc")
    wrong = [w(ch(o[::-1]), "reversed", "Эрэмбэ эсрэгээр байна. $y = 1$ байх цэгийн $x$ координатыг уншаарай.", "The order is reversed. Read the $x$-coordinate of the point with $y = 1$."),
             w(ch(end), "height-for-base", "Баруун захын өндрөөр эрэмбэлжээ. Суурь нь $y = 1$ байх цэгийн $x$ координат.", "This orders them by their height on the right. The base is the $x$-coordinate of the point with $y = 1$."),
             w(ch(end[::-1]), "height-for-base", "Баруун захын өндрөөр эрэмбэлжээ. Суурь нь $y = 1$ байх цэгийн $x$ координат.", "This orders them by their height on the right. The base is the $x$-coordinate of the point with $y = 1$."),
             w(ch([o[1], o[0], o[2]]), "two-swapped", f"${o[1]}$ ба ${o[0]}$-г дахин жишээрэй.", f"Compare ${o[1]}$ and ${o[0]}$ again."),
             w(ch([o[0], o[2], o[1]]), "two-swapped", f"${o[2]}$ ба ${o[1]}$-г дахин жишээрэй.", f"Compare ${o[2]}$ and ${o[1]}$ again.")]
    return P("Зурагт $A$ цэг $y = \\log_a x$, $B$ цэг $y = \\log_b x$, $C$ цэг $y = \\log_c x$ функцийн график дээр оршино. $a$, $b$, $c$ сууриудыг өсөх дарааллаар $<$ тэмдгээр бичээрэй.",
             "In the figure the point $A$ is on the graph of $y = \\log_a x$, $B$ is on the graph of $y = \\log_b x$ and $C$ is on the graph of $y = \\log_c x$. Write the bases $a$, $b$, $c$ in increasing order with $<$ signs.",
             ch(o), wrong,
             (f"$\\log_a a = 1$ тул график бүрийн суурь нь $y = 1$ өндөр дэх цэгийн $x$ координат. Зургаас уншвал {s}. Иймд {ch(o)}.",
              f"Since $\\log_a a = 1$, the base of each graph is the $x$-coordinate of its point at the height $y = 1$. From the figure {s}. So {ch(o)}."),
             ("График бүр $y = 1$ шулууныг хаана огтлох вэ?", "Where does each graph cross the line $y = 1$?"),
             [f"Rational('{val[o[0]]}') < Rational('{val[o[1]]}')", f"Rational('{val[o[1]]}') < Rational('{val[o[2]]}')"],
             fig=plane(x=X, y=Y, paths=[p for k in "abc" for p in curve(lg(B_[k]), X, Y, 400)], points=pts))


@A.kind("reverse", 2, [(100, 2), (500, 3), (1000, 2)])
def _(N, k):
    ok = [b for b in range(2, N + 1) if b ** k < N < b ** (k + 1)]
    lo, hi = ok[0], ok[-1]
    assert ok == list(range(lo, hi + 1))
    return P(f"${k} < \\log_b {N} < {k+1}$ байх хэдэн натурал $b$ тоо байх вэ?", f"For how many whole numbers $b$ is ${k} < \\log_b {N} < {k+1}$?",
             n(len(ok)), [w(hi - 1, "one-condition", f"Зөвхөн $b^{{{k}}} < {N}$ нөхцөлийг тооцжээ. $b^{{{k+1}}} > {N}$ байх ёстой.", f"This uses only the condition $b^{{{k}}} < {N}$. We also need $b^{{{k+1}}} > {N}$."),
                          w(hi - lo, "count-ends", "Эхний ба сүүлийн тоог хоёуланг нь тоолно.", "Count both the first number and the last one."),
                          w(hi, "one-condition", "Энэ бол хамгийн их $b$. Ийм хэдэн тоо байгааг асуусан.", "That is the largest $b$, not how many there are."),
                          w(len(ok) + 1, "count-ends", f"Хязгаарын тоог шалгаарай. ${lo-1}^{{{k+1}}}$ нь ${N}$-аас их биш.", f"Check the number at the end. ${lo-1}^{{{k+1}}}$ is not greater than ${N}$.")],
             (f"$b > 1$ үед нөхцөл нь $b^{{{k}}} < {N} < b^{{{k+1}}}$ гэсэн үг. ${hi}^{{{k}}} = {hi**k}$, ${hi+1}^{{{k}}} = {(hi+1)**k}$ тул $b \\le {hi}$. ${lo-1}^{{{k+1}}} = {(lo-1)**(k+1)}$, ${lo}^{{{k+1}}} = {lo**(k+1)}$ тул $b \\ge {lo}$. Нийт ${hi} - {lo} + 1 = {len(ok)}$.",
              f"For $b > 1$ the condition says $b^{{{k}}} < {N} < b^{{{k+1}}}$. ${hi}^{{{k}}} = {hi**k}$ and ${hi+1}^{{{k}}} = {(hi+1)**k}$, so $b \\le {hi}$. ${lo-1}^{{{k+1}}} = {(lo-1)**(k+1)}$ and ${lo}^{{{k+1}}} = {lo**(k+1)}$, so $b \\ge {lo}$. In all ${hi} - {lo} + 1 = {len(ok)}$."),
             (f"Нөхцөлийг $b$-ийн хоёр зэрэг ба ${N}$ тооны тэнцэтгэл биш болгож бичээрэй.", f"Write the condition as inequalities between two powers of $b$ and ${N}$."),
             [f"{hi}**{k} < {N}", f"{hi+1}**{k} >= {N}", f"{lo}**{k+1} > {N}", f"{lo-1}**{k+1} <= {N}", f"Eq({hi}-{lo}+1, {len(ok)})"])


@A.kind("multi-step", 3, [(4, 8, 2, 2, 3, 6), (9, 27, 3, 2, 3, 6), (8, 32, 2, 3, 5, 5)])
def _(a, b, p, i, j, z):
    N = 10 ** z
    com = p ** (i * j)
    ok = [v for v in (p ** t for t in range(60)) if v <= N and round(math.log(v, p)) % i == 0 and round(math.log(v, p)) % j == 0]
    c = len(ok)
    cb = len([1 for t in range(40) if b ** t <= N])
    cp = len([1 for t in range(60) if p ** t <= N])
    assert ok == [com ** t for t in range(c)]
    return P(f"$\\log_{{{a}}} x$ ба $\\log_{{{b}}} x$ хоёулаа бүхэл тоо байх, ${big(N)}$-аас хэтрэхгүй хэдэн натурал $x$ тоо байх вэ?",
             f"How many whole numbers $x$ not greater than ${big(N)}$ make both $\\log_{{{a}}} x$ and $\\log_{{{b}}} x$ integers?",
             n(c), [w(c - 1, "forgot-one", "$x = 1$ үед хоёр логарифм хоёулаа $0$, энэ нь бүхэл тоо.", "For $x = 1$ both logarithms are $0$, and that is an integer."),
                    w(cb, "one-condition", f"Зөвхөн ${b}$ суурьтай логарифмыг шалгажээ.", f"This checks only the logarithm with base ${b}$."),
                    w(cp, "one-condition", f"Энэ бол ${p}$-ын бүх зэргийн тоо. Илтгэгч нь ${i}$ ба ${j}$ хоёуланд хуваагдах ёстой.", f"That counts all the powers of ${p}$. The exponent must be divisible by both ${i}$ and ${j}$."),
                    w(c + 1, "off-one", *WHY["off-one"])],
             (f"$x = {a}^r$ ба $x = {b}^s$ байхын тулд $x$ нь ${p}$-ын зэрэг, илтгэгч нь ${i}$ ба ${j}$ хоёуланд хуваагдах ёстой. Иймд $x = {p}^{{{i*j}t}}$. ${big(N)}$-аас хэтрэхгүй нь {', '.join(f'${big(v)}$' for v in ok)}. Нийт ${c}$.",
              f"For $x = {a}^r$ and $x = {b}^s$ the number $x$ must be a power of ${p}$ with an exponent divisible by both ${i}$ and ${j}$. So $x = {p}^{{{i*j}t}}$. Those not greater than ${big(N)}$ are {', '.join(f'${big(v)}$' for v in ok)}, ${c}$ in all."),
             (f"$x$-ийг ${p}$-ын зэрэг хэлбэрээр бичээрэй. Илтгэгч нь ямар байх вэ?", f"Write $x$ as a power of ${p}$. What must its exponent be like?"),
             [f"Eq(({p}**{i*j})**{c-1} <= {N}, True)", f"({p}**{i*j})**{c} > {N}", f"Eq(ilcm({i},{j}), {i*j})"])


@A.kind("modelling", 2, [(2, 20, 10), (3, 12, 6), (5, 8, 4)])
def _(b, h, half):
    v = b ** h
    km = round(v / 1e5)
    assert v == (b ** half) ** 2 and abs(v / 1e5 - km) < .49
    return P(f"$y = \\log_{{{b}}} x$ функцийн графикийг $1$ нэгж нь $1$ см байхаар зурна гэж төсөөлье. График дээрх ${h}$ см өндөрт байгаа цэг $y$ тэнхлэгээс ойролцоогоор хэдэн километр зайд байх вэ? ${b}^{{{half}}} = {b**half}$. Бүхэл километр хүртэл тоймлоорой.",
             f"Imagine the graph of $y = \\log_{{{b}}} x$ drawn with $1$ cm for $1$ unit. About how many kilometres from the $y$-axis is the point of the graph that is ${h}$ cm high? ${b}^{{{half}}} = {b**half}$. Round to a whole number of kilometres.",
             (f"${km}$ км", f"${km}$ km"),
             [w((f"${round(v/1e4)}$ км", f"${round(v/1e4)}$ km"), "unit", f"$1$ км $= {big(100000)}$ см. Хөрвүүлэлтээ шалгаарай.", f"$1$ km $= {big(100000)}$ cm. Check the conversion."),
              w((f"${round(v/1e3)}$ км", f"${round(v/1e3)}$ km"), "unit", "Энэ нь метр ба километрийг андуурсантай холбоотой. Сантиметрээ эхлээд метр, дараа нь километр болгоорой.", "Metres and kilometres are mixed up here. Turn centimetres into metres first, then into kilometres."),
              w((f"${b*h}$ км", f"${b*h}$ km"), "multiply", f"$\\log_{{{b}}} x = {h}$ гэдэг нь $x = {b} \\cdot {h}$ гэсэн үг биш.", f"$\\log_{{{b}}} x = {h}$ does not mean $x = {b} \\cdot {h}$."),
              w((f"${km+3}$ км", f"${km+3}$ km"), "arith", "Квадрат зэрэгт дэвшүүлэх тооцоогоо шалгаарай.", "Check the squaring.")],
             (f"${h} = \\log_{{{b}}} x$ тул $x = {b}^{{{h}}} = ({b}^{{{half}}})^2 = {b**half}^2 = {big(v)}$ см. $1$ км $= {big(100000)}$ см тул энэ нь ойролцоогоор ${km}$ км.",
              f"${h} = \\log_{{{b}}} x$ gives $x = {b}^{{{h}}} = ({b}^{{{half}}})^2 = {b**half}^2 = {big(v)}$ cm. $1$ km $= {big(100000)}$ cm, so this is about ${km}$ km."),
             (f"${h}$ өндөртэй цэгийн $x$ координатыг зэрэг хэлбэрээр бичээрэй.", f"Write the $x$-coordinate of the point at height ${h}$ as a power."),
             [f"Eq({b}**{h}, {b**half}**2)", f"Abs({b}**{h} - {km}*100000) < 50000"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Логарифм хэмжүүр", "Logarithmic scales"),
         ("Логарифм хэмжүүр дээр тэнцүү зай нь тоонуудын тэнцүү харьцааг заана. Суурьгүй бичсэн $\\log$ нь $10$ суурьтай.", "On a logarithmic scale equal distances mean equal ratios of the numbers. $\\log$ without a base has base $10$."),
         ("Логарифм хэмжүүр дээрх зай, өндөр, заалтаас бодит харьцааг олох.", "Turn distances, heights and readings on a logarithmic scale into real ratios."),
         ("Заалтуудыг шууд нэмж, дундажлахаас өмнө бодит хэмжигдэхүүнд нь буцаагаарай.", "Go back to the real quantities before you add or average readings."))


@B.kind("figure", 1, [(2, 6, "in", 2, 4), (10, 4, "up", 3, 4), (3, 5, "down", 0, 2)])
def _(b, k, how, u, v):
    p, q = b ** u, b ** v
    N = b ** k
    a = Q(v - u, k)
    if how == "in":
        mn, en = f"{W(p, 'abl')} их, {W(q, 'abl')} бага", f"between ${p}$ and ${q}$"
        linear = Q(q - p, N - 1)
    elif how == "up":
        mn, en = f"{W(p, 'abl')} их", f"greater than ${big(p)}$"
        linear = Q(N - p, N - 1)
    else:
        mn, en = f"{W(q, 'abl')} бага", f"less than ${q}$"
        linear = Q(q - 1, N - 1)
    s = {"in": f"\\log_{{{b}}} {q} - \\log_{{{b}}} {p}", "up": f"\\log {big(N)} - \\log {big(p)}", "down": f"\\log_{{{b}}} {q} - \\log_{{{b}}} 1"}[how]
    lon = L(b, big(N))
    return P(f"Зурагт логарифм хэмжүүртэй $AB$ хэрчмийг өгчээ. $A$ нь $1$, $B$ нь ${big(N)}$ тоог, хэрчим дээрх $x$ тоог заах цэгийн $A$ хүртэлх зай нь ${L(b, 'x')}$ нэгж. Хэрчим дээр санамсаргүйгээр нэг цэг авав. Тэр цэгийн заах тоо {mn} байх магадлалыг бутархайгаар бичээрэй.",
             f"The figure shows a segment $AB$ with a logarithmic scale. $A$ stands for $1$ and $B$ for ${big(N)}$, and the point for the number $x$ is ${L(b, 'x')}$ units from $A$. A point of the segment is picked at random. Write as a fraction the probability that its number is {en}.",
             n(a), [w(linear, "linear-scale", "Тоонуудын ялгаврыг харьцуулжээ. Энэ хэмжүүр дээр зай нь логарифмын ялгавар.", "This compares differences of the numbers. On this scale a distance is a difference of logarithms."),
                    w(1 - a, "opposite", "Энэ бол эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event."),
                    w(Q(v - u, k + 1), "count-marks", f"$AB$ хэрчмийн урт ${lon} = {k}$ нэгж.", f"The segment $AB$ is ${lon} = {k}$ units long."),
                    w(Q(1, k), "one-unit", "Энэ нь зөвхөн нэг нэгж урттай хэсэгт тохирно.", "That fits a piece only one unit long."), w(Q(v + 1, k + 1), "count-marks", "Зэргүүдийг биш, уртыг тооцно.", "Use lengths, do not count the powers.")],
             (f"$AB = {lon} = {k}$ нэгж. Тохирох хэсгийн урт ${s} = {v-u}$ нэгж. Магадлал нь уртуудын харьцаа: ${rat(a)}$.",
              f"$AB = {lon} = {k}$ units. The part that fits is ${s} = {v-u}$ {'unit' if v-u == 1 else 'units'} long. The probability is the ratio of the lengths, ${rat(a)}$."),
             ("Магадлал нь тоонуудын биш, хэрчмүүдийн уртын харьцаа.", "The probability is a ratio of lengths of segments, not of the numbers."),
             [f"Eq({b}**{k}, {N})", f"Eq(Rational({v-u},{k}), {a})", f"Eq({b}**{u}, {p})"],
             fig=scale_line([(0, "1"), (10, f"{N:,}".replace(",", " "))], [(0, "A"), (10, "B")]))


@B.kind("figure", 2, [(6, 3, 50), (6, 4, 100), (6, 2, 20)])
def _(ha, hb, N):
    r = Q(ha, hb)
    a = round(N ** float(r))
    assert Fraction(a) ** hb == Fraction(N) ** ha
    X, Y = (0, 7), (0, 7)
    bar = lambda x, h: [(x, 0), (x + 1, 0), (x + 1, h), (x, h)]
    regs = [bar(1, ha), bar(4, hb)]
    f = plane(x=X, y=Y, bare=True, regions=regs, paths=[r_ + [r_[0]] for r_ in regs])
    return P(f"Зургийн босоо тэнхлэг логарифм хэмжүүртэй: баганын өндөр нь тухайн тооны логарифмтай пропорциональ, баганын суурь $1$ тоонд харгалзана. Баруун багана ${N}$ гэсэн тоог үзүүлнэ. Зүүн багана ямар тоог үзүүлэх вэ?",
             f"The vertical axis of the figure is logarithmic: the height of a bar is proportional to the logarithm of its number, and the bottom of the bars stands for $1$. The right bar shows the number ${N}$. What number does the left bar show?",
             n(big(a)), [w(n(N * r), "linear-scale", f"Өндрийн харьцаагаар тоог үржүүлжээ. Өндөр ${rat(r)}$ дахин их бол логарифм нь ${rat(r)}$ дахин их.", f"This multiplies the number by the ratio of the heights. A bar ${rat(r)}$ times as high has a logarithm ${rat(r)}$ times as large."),
                         w(n(big(N * 10 ** (ha - hb))), "power-of-ten", "Нэг нүд $10$ дахин өсөлтийг заана гэж үзжээ. Нүдний утгыг баруун баганаас олно.", "This takes one square to mean ten times more. What a square means follows from the right bar."),
                         w(N + ha - hb, "linear-scale", "Нүднүүдийг тоонд нэмжээ.", "This adds the squares to the number."),
                         w(n(big(N ** ha)), "wrong-power", "Илтгэгч нь өндрүүдийн харьцаа байна.", "The exponent is the ratio of the heights.")],
             (f"Өндрүүд нь ${ha}$ ба ${hb}$ нүд. Зүүн баганын тоо $x$ бол $\\log x = {rat(r)} \\log {N}$. Зэргийн чанараар $x = {N}^{{{rat(r)}}} = {big(a)}$.",
              f"The heights are ${ha}$ and ${hb}$ squares. If the left bar shows $x$, then $\\log x = {rat(r)} \\log {N}$. By the power law $x = {N}^{{{rat(r)}}} = {big(a)}$."),
             ("Хоёр баганын өндрийн харьцааг зургаас олж, логарифмуудын харьцаа гэж уншаарай.", "Find the ratio of the two heights and read it as a ratio of logarithms."),
             [f"Eq({a}**{hb}, {N}**{ha})"], fig=f)


@B.kind("reverse", 1, [(2, 6, 1), (3, 6, 1), (2, 20, 2)])
def _(b, N, d):
    lo, hi = Q(N, b ** d), N * b ** d
    u = ("нэгж", "unit" if d == 1 else "units")
    return P(f"Логарифм хэмжүүртэй шулуун дээр $x$ тоог $1$-ээс баруун тийш ${L(b, 'x')}$ нэгж зайд тэмдэглэнэ. Зурагт зарим тоог үзүүлэв. ${N}$ тооноос яг ${d}$ {u[0]} зайд байгаа хоёр тоог өсөх дарааллаар бичээрэй.",
             f"On a line with a logarithmic scale the number $x$ is marked ${L(b, 'x')}$ units to the right of $1$. The figure shows some of the numbers. Write, in increasing order, the two numbers that are exactly ${d}$ {u[1]} away from ${N}$.",
             f"${rat(lo)},\\ {hi}$", [w(f"${N-d},\\ {N+d}$", "linear-scale", "Нэгжийг тоонд нэмж, хасжээ. Энэ шулуун дээр нэгж бүр үржүүлэлт юм.", "This adds and subtracts the units. On this line every unit is a multiplication."),
                                      w(f"${N-b**d},\\ {N+b**d}$", "linear-scale", f"{W(b**d, 'acc')} нэмж, хасжээ. Үржүүлж, хуваах ёстой.", f"This adds and subtracts ${b**d}$. It should multiply and divide."),
                                      w(f"${rat(Q(N, b**(d+1)))},\\ {N*b**(d+1)}$", "one-too-many", "Нэг нэгж илүү зайд байна.", "These are one unit too far away."),
                                      w(f"${rat(Q(N, 10))},\\ {N*10}$", "power-of-ten", f"Энэ хэмжүүрийн суурь ${b}$.", f"The base of this scale is ${b}$.")],
             (f"$|{L(b, 'x')} - {L(b, N)}| = {d}$ гэдэг нь ${L(b, F('x', N))}$ нь ${d}$ эсвэл $-{d}$ гэсэн үг. Иймд $x = {N} \\cdot {b}^{{{d}}} = {hi}$ эсвэл $x = {N} : {b}^{{{d}}} = {rat(lo)}$.".replace("^{1}", ""),
              f"$|{L(b, 'x')} - {L(b, N)}| = {d}$ means that ${L(b, F('x', N))}$ is ${d}$ or $-{d}$. So $x = {N} \\cdot {b}^{{{d}}} = {hi}$ or $x = {N} : {b}^{{{d}}} = {rat(lo)}$.".replace("^{1}", "")),
             ("Баруун тийш нэг нэгж явахад тоо хэд дахин өсөх вэ?", "By what factor does the number grow one unit to the right?"),
             [f"Eq(Rational({hi},{N}), {b}**{d})", f"Eq(Rational({N},1)/Rational({lo.p},{lo.q}), {b}**{d})"],
             fig=scale_line([(i * 2.5, str(b ** i)) for i in range(5)]))


@B.kind("modelling", 2, [(3, 2, 7), (4, 3, 5), (5, 4, 4)])
def _(p, q, k):
    exact = 12 * math.log2(p / q)
    assert round(exact) == k and abs(exact - k) < .2
    v = {3: ("\\log_2 3", 1.585), 4: ("\\log_2 3", 1.585), 5: ("\\log_2 5", 2.322)}[p]
    lv = {3: v[1] - 1, 4: 2 - v[1], 5: v[1] - 2}[p]
    ex = {3: "\\log_2 3 - 1", 4: "2 - \\log_2 3", 5: "\\log_2 5 - 2"}[p]
    close(lv, math.log2(p / q), .001)
    lvs, t = f"{lv:.3f}", f"{12*lv:.1f}"
    return P(f"Төгөлдөр хуурын хар, цагаан бүх товчийг дарааллаар нь дарахад дууны давтамж товч бүрд ижил тоо дахин өсөж, $12$ товчны дараа яг $2$ дахин их болно. Давтамж ойролцоогоор ${F(p, q)}$ дахин их болохын тулд хэдэн товч дээшлэх вэ? ${v[0]} \\approx {v[1]}$ гэж авч, бүхэл тоо хүртэл тоймлоорой.",
             f"When all the keys of a piano, black and white, are played in order, the frequency is multiplied by the same number at every key, and after $12$ keys it is exactly $2$ times as high. How many keys up make the frequency about ${F(p, q)}$ times as high? Take ${v[0]} \\approx {v[1]}$ and round to a whole number.",
             n(k), [w(round(12 * (p / q - 1)) if round(12 * (p / q - 1)) != k else k + 3, "linear", "Давтамж товч бүрд ижил хэмжээгээр нэмэгдэнэ гэж үзжээ. Гэтэл ижил тоо дахин өсдөг.", "This lets the frequency grow by equal amounts. It is multiplied by equal factors."),
                    w(Q(12 * p, q), "multiply", f"$12$-ыг ${F(p, q)}$ харьцаагаар үржүүлжээ. Асуулт нь илтгэгчийн тухай.", f"This multiplies $12$ by ${F(p, q)}$. The question is about an exponent."),
                    w(12 - k, "complement", "Эндээс дээш $2$ дахин болох хүртэл ийм тооны товч үлдэнэ.", "That many keys are left from there up to twice the frequency."),
                    w(k + 1, "off-one", "Тоймлохоо шалгаарай.", "Check the rounding.")],
             (f"$t$ товчны дараа давтамж $2^{{\\frac{{t}}{{12}}}}$ дахин их болно. $2^{{\\frac{{t}}{{12}}}} = {F(p, q)}$ тул $t = 12 \\log_2 {F(p, q)} = 12({ex}) \\approx 12 \\cdot {lvs} \\approx {t}$. Тоймловол ${k}$ товч.",
              f"After $t$ keys the frequency is $2^{{\\frac{{t}}{{12}}}}$ times as high. $2^{{\\frac{{t}}{{12}}}} = {F(p, q)}$ gives $t = 12 \\log_2 {F(p, q)} = 12({ex}) \\approx 12 \\cdot {lvs} \\approx {t}$. Rounded, this is ${k}$ keys."),
             ("$t$ товчны дараах үржүүлэгчийг $2$-ын зэрэг хэлбэрээр бичээрэй.", "Write the factor after $t$ keys as a power of $2$."),
             [f"2**(2*{k}-1) < Rational({p},{q})**24", f"2**(2*{k}+1) > Rational({p},{q})**24"])


@B.kind("multi-step", 3, [(10, 90, 50), (5, 80, 60), (2, 100, 60)])
def _(r, L1, L2):
    d = L1 - L2
    k = 10 ** (d // 20)
    assert d % 20 == 0
    return P(f"Задгай газар дууны хүч эх үүсвэрээс холдоход зайн квадраттай урвуу пропорциональ буурна. Хүч нь $k$ дахин буурахад дууны түвшин $10 \\log k$ дБ-ээр буурна. Машинаас ${r}$ м зайд түвшин ${L1}$ дБ бол хэдэн метр зайд ${L2}$ дБ байх вэ?",
             f"In the open the intensity of a sound is inversely proportional to the square of the distance from its source. When the intensity becomes $k$ times smaller, the level falls by $10 \\log k$ dB. At ${r}$ m from a machine the level is ${L1}$ dB. At how many metres is it ${L2}$ dB?",
             (f"${big(r*k)}$ м", f"${big(r*k)}$ m"),
             [w((f"${big(r*k*k)}$ м", f"${big(r*k*k)}$ m"), "no-square", f"Хүч ${big(k*k)}$ дахин буурна. Зай нь үүний квадрат язгуураар өснө.", f"The intensity becomes ${big(k*k)}$ times smaller. The distance grows by the square root of that."),
              w((f"${r+d}$ м", f"${r+d}$ m"), "linear-scale", "Децибелийн зөрүүг зайд нэмжээ.", "This adds the difference in decibels to the distance."),
              w((f"${rat(Q(r*L1, L2))}$ м", f"${rat(Q(r*L1, L2))}$ m"), "linear-scale", "Түвшнүүдийн харьцаа зайн харьцааг заахгүй.", "The ratio of the levels does not give the ratio of the distances."),
              w((f"${big(r*k*10)}$ м", f"${big(r*k*10)}$ m"), "wrong-power", "Арвын зэргийн илтгэгчийг шалгаарай.", "Check the exponent of ten.")],
             (f"Түвшин ${L1} - {L2} = {d}$ дБ-ээр буурсан. $10 \\log k = {d}$ тул $\\log k = {d//10}$, $k = 10^{{{d//10}}}$. Зай $\\sqrt{{10^{{{d//10}}}}} = {big(k)}$ дахин өснө: ${r} \\cdot {big(k)} = {big(r*k)}$ м.",
              f"The level falls by ${L1} - {L2} = {d}$ dB. $10 \\log k = {d}$ gives $\\log k = {d//10}$ and $k = 10^{{{d//10}}}$. The distance becomes $\\sqrt{{10^{{{d//10}}}}} = {big(k)}$ times as large: ${r} \\cdot {big(k)} = {big(r*k)}$ m."),
             ("Эхлээд хүч хэд дахин буурсныг олоорой. Зай хэд дахин өсөхөд хүч ийм болох вэ?", "First find how many times smaller the intensity is. By what factor must the distance grow for that?"),
             [f"Eq(({r*k}/{r})**2, 10**Rational({d},10))"])


@B.kind("modelling", 3, [(2, 4, 1, 1, "5.05", "0.70"), (1, 2, 1, 1, "5.5", "0.74"), (2, 3, 1, 3, "3.25", "0.51")])
def _(p, q, V, U, a, la):
    h = (Q(V, 10 ** p) + Q(U, 10 ** q)) / (V + U)
    e = p + 1
    assert h == Q(a) / 10 ** e
    close(math.log10(float(a)), float(la), .006)
    x = Q(e) - Q(la)
    ans = f"{float(x):.1f}"
    assert abs(-math.log10(float(h)) - float(ans)) < .05
    s1 = f"{float(Q(V, 10**p)):g}"
    s2 = f"{float(Q(U, 10**q)):g}"
    avg = Q(p * V + q * U, V + U)
    big_ = -math.log10(float(h * (V + U)))
    return P(f"Уусмалын pH нь $-\\log h$, энд $h$ нь $1$ литр дэх устөрөгчийн ионы хэмжээ (моль). pH нь ${p}$ байх хүчлийн ${V}$ литр уусмалыг pH нь ${q}$ байх ${U}$ литр уусмалтай холив. Ионы хэмжээнүүд нэмэгдэнэ. $\\log {a} \\approx {la}$ гэж аваад шинэ уусмалын pH-ийг аравны орон хүртэл тоймлон олоорой.",
             f"The pH of a solution is $-\\log h$, where $h$ is the amount of hydrogen ions in $1$ litre (in moles). ${V}$ litre of an acid with pH ${p}$ is mixed with ${U}$ {'litre' if U == 1 else 'litres'} of an acid with pH ${q}$. The amounts of ions add up. Take $\\log {a} \\approx {la}$ and find the pH of the mixture to one decimal place.",
             n(ans), [w(n(f"{float(avg):g}") if abs(float(avg) - float(ans)) > .01 else n(p + 1), "average-of-logs", "pH-ийн дунджийг авчээ. Дундажлах ёстой зүйл нь ионы хэмжээ.", "This averages the pH values. It is the amounts of ions that must be averaged."),
                      w(n(f"{big_:.1f}"), "not-divided", "Ионы нийт хэмжээг нийт эзлэхүүнд хуваагаагүй байна.", "The total amount of ions has not been divided by the total volume."),
                      w(n(f"{float(e + Q(la)):.1f}"), "sign", f"$\\log (a \\cdot b) = \\log a + \\log b$. $10$-ын сөрөг зэргийн тэмдгийг шалгаарай.", "$\\log (a \\cdot b) = \\log a + \\log b$. Check the sign of the negative power of ten."),
                      w(n(p + q), "added", "pH-ийг нэмж болохгүй.", "The pH values cannot be added.")],
             (f"Нийт ион ${s1} + {s2} = {float(h*(V+U)):g}$ моль, эзлэхүүн ${V} + {U} = {V+U}$ литр. $h = {float(h):g} = {a} \\cdot 10^{{-{e}}}$. $-\\log h = {e} - \\log {a} \\approx {e} - {la} \\approx {ans}$.",
              f"The ions add to ${s1} + {s2} = {float(h*(V+U)):g}$ moles in ${V} + {U} = {V+U}$ litres. $h = {float(h):g} = {a} \\cdot 10^{{-{e}}}$. $-\\log h = {e} - \\log {a} \\approx {e} - {la} \\approx {ans}$."),
             ("Хоёр уусмал тус бүрийн ионы хэмжээг олж нэмээд, нийт эзлэхүүнд хуваагаарай.", "Find the ions in each solution, add them and divide by the total volume."),
             [f"Eq((Rational({V},{10**p}) + Rational({U},{10**q}))/{V+U}, Rational('{a}')/10**{e})", f"Abs({e} - Rational('{la}') - Rational('{ans}')) <= Rational(1,20)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Логарифм ба илтгэгчийн график", "Graphs of logarithms and exponentials"),
         ("$y = \\log_b x$ ба $y = b^x$ графикууд $y = x$ шулууны хувьд тэгш хэмтэй. Логарифмын доторх илэрхийлэл тэг болох газар босоо асимптот гарна.", "The graphs of $y = \\log_b x$ and $y = b^x$ are mirror images in the line $y = x$. A vertical asymptote stands where the inside of the logarithm becomes zero."),
         ("Графикийг координатын геометртэй холбож талбай, урт, тэгшитгэл олох.", "Join the graphs to coordinate geometry to find areas, lengths and equations."),
         ("Цэг бүрийн координатыг $(x,\\ \\log_b x)$ эсвэл $(x,\\ b^x)$ гэж бичээд геометрийн томьёогоо хэрэглээрэй.", "Write each point as $(x,\\ \\log_b x)$ or $(x,\\ b^x)$, then use your geometry formulas."))


@C.kind("figure", 2, [(2, 4, 2), (3, 3, 1), (2, 8, 3)])
def _(b, x0, h):
    assert b ** h == x0
    x1 = x0 + h
    Xm, Ym = {8: (12, 5), 4: (8, 4), 3: (5, 2)}[x0]
    yE = math.log(x1) / math.log(b)
    a = f"${L(b, rat(Q(x1, x0)))}$"
    red = "" if math.gcd(x1, x0) == 1 else f" = {L(b, rat(Q(x1, x0)))}"
    f = plane(x=(-1, Xm), y=(-1, Ym), paths=curve(lg(b), (-1, Xm), (-1, Ym), 300) + [[(x0, 0), (x1, 0), (x1, h), (x0, h), (x0, 0)], [(x1, h), (x1, round(yE, 4))]],
              points=[(x0, 0, "A"), (x1, 0, "B"), (x1, h, "C"), (x0, h, "D"), (x1, round(yE, 4), "E")], **({"xStep": 2} if Xm > 8 else {}))
    return P(f"Зурагт $ABCD$ нь квадрат, $D$ орой $y = {L(b, 'x')}$ график дээр оршино. $BC$ талыг үргэлжлүүлэхэд график $E$ цэгт огтлолцоно. $CE$ хэрчмийн уртыг ${b}$ суурьтай нэг логарифм болгож бичээрэй.",
             f"In the figure $ABCD$ is a square, and its vertex $D$ is on the graph of $y = {L(b, 'x')}$. The side $BC$ is extended to meet the graph at $E$. Write the length of $CE$ as a single logarithm with base ${b}$.",
             a, [w(f"${L(b, x1)}$", "whole-height", "Энэ бол $BE$. Үүнээс квадратын талыг хасна.", "That is $BE$. Take away the side of the square."),
                 w(f"${L(b, h)}$", "log-of-difference", "Логарифмуудын ялгавар нь доторх тоонуудын ялгаврын логарифм биш.", "A difference of logarithms is not the logarithm of the difference."),
                 w(f"${L(b, rat(Q(x0, x1)))}$", "upside-down", "Энэ тоо сөрөг. Урт сөрөг байж болохгүй.", "This number is negative. A length cannot be."),
                 w(f"${L(b, x1*x0)}$", "product-law", "Ялгавар нь үржвэрт биш, ногдворт харгалзана.", "A difference goes with a quotient, not with a product.")],
             (f"$A$-ийн $x$ координат ${x0}$ тул $AD = {L(b, x0)} = {h}$. Иймд $B$-ийн $x$ координат ${x0} + {h} = {x1}$, $BE = {L(b, x1)}$. $CE = {L(b, x1)} - {L(b, x0)} = {L(b, F(x1, x0))}{red}$.",
              f"The $x$-coordinate of $A$ is ${x0}$, so $AD = {L(b, x0)} = {h}$. The $x$-coordinate of $B$ is ${x0} + {h} = {x1}$ and $BE = {L(b, x1)}$. $CE = {L(b, x1)} - {L(b, x0)} = {L(b, F(x1, x0))}{red}$."),
             ("$E$ цэгийн $x$ координатыг олж, өндрийг нь логарифмаар бичээрэй.", "Find the $x$-coordinate of $E$ and write its height as a logarithm."),
             [f"Eq({b}**{h}, {x0})", f"{x1} > {x0}", f"Eq(Rational({x1},{x0})*{b}**{h}, {x1})"], fig=f)


@C.kind("figure", 3, [(2, 3, "10.1"), (2, 2, "4.3"), (3, 2, "7.3")])
def _(b, k, S_):
    N = b ** k
    s = (N - 1) / math.log(b)
    t = Q(k * N) - Q(S_)
    close(s, float(S_), .051)
    ts = f"{float(t):.1f}"
    close(N * k - s, float(ts), .051)
    m = 2000  # the area under the logarithm, measured on its own
    area = sum(math.log(1 + (N - 1) * (i + .5) / m) / math.log(b) for i in range(m)) * (N - 1) / m
    close(area, float(ts), .051)
    hi = N + 1
    f = sketch((-1.2, hi), (-1.2, hi), [lambda x: b ** x, lg(b)], blue=(1,), wide=8, high=8, height=230,
               shade=[(1, 0)] + [(1 + (N - 1) * i / 60, math.log(1 + (N - 1) * i / 60) / math.log(b)) for i in range(61)] + [(N, 0)],
               segs=[(-1, -1, hi, hi, {"dashed": True})], texts=[(N, -.05 * hi, str(N)), (1, -.05 * hi, "1")])
    return P(f"$y = {b}^x$ график, координатын хоёр тэнхлэг, $x = {k}$ шулуунаар хүрээлэгдсэн дүрсийн талбай ойролцоогоор ${S_}$. Зурагт $y = {b}^x$ (улбар шар), $y = {L(b, 'x')}$ (цэнхэр) графикийг үзүүлэв. $y = {L(b, 'x')}$ график, $x$ тэнхлэг, $x = {N}$ шулуунаар хүрээлэгдсэн будсан дүрсийн талбайг олоорой.",
             f"The region bounded by the graph of $y = {b}^x$, the two axes and the line $x = {k}$ has an area of about ${S_}$. The figure shows the graphs of $y = {b}^x$ (orange) and $y = {L(b, 'x')}$ (blue). Find the area of the shaded region bounded by the graph of $y = {L(b, 'x')}$, the $x$-axis and the line $x = {N}$.",
             n(ts), [w(n(S_), "same-area", f"Тэгш хэмээр хувиргахад нөгөө дүрс $y$ тэнхлэгийн талд, графикийн дээр гарна. Энэ нь будсан дүрс биш.", "The mirror image of the first region lies on the side of the $y$-axis, above the graph. It is not the shaded region."),
                     w(k * N, "whole-rectangle", "Энэ бол бүтэн тэгш өнцөгтийн талбай.", "That is the area of the whole rectangle."),
                     w(n(f"{float(Q(N*N) - Q(S_)):.1f}"), "wrong-rectangle", f"Тэгш өнцөгтийн өндөр ${L(b, N)} = {k}$.", f"The height of the rectangle is ${L(b, N)} = {k}$."),
                     w(n(f"{float(Q(k*N, 2)):g}"), "half", "Талбайг хоёр тэнцүү хуваахгүй.", "The curve does not cut the rectangle into equal halves.")],
             (f"$y = x$ шулууны хувьд тэгш хэмээр хувиргахад эхний дүрс $y$ тэнхлэг ба $y = {L(b, 'x')}$ графикийн хооронд, $y = {k}$ шулууны доор байрлана. Энэ дүрс будсан дүрстэй нийлээд ${N}$ ба ${k}$ талтай тэгш өнцөгт болно. Талбай нь ${N} \\cdot {k} - {S_} = {ts}$.",
              f"Reflected in the line $y = x$, the first region lies between the $y$-axis and the graph of $y = {L(b, 'x')}$, below the line $y = {k}$. Together with the shaded region it makes a rectangle with sides ${N}$ and ${k}$. The area is ${N} \\cdot {k} - {S_} = {ts}$."),
             ("Эхний дүрсийг $y = x$ шулууны хувьд тэгш хэмээр хувиргавал хаана байрлах вэ?", "Where does the first region go when it is reflected in the line $y = x$?"),
             [f"Eq({N}*{k} - Rational('{S_}'), Rational('{ts}'))", f"Eq({b}**{k}, {N})"], fig=f)


@C.kind("reverse", 2, [(2, True), (3, False), (Q(1, 4), True)])
def _(b, ccw):
    bs = rat(b) if Q(b).q == 1 else "\\left(\\frac{1}{4}\\right)"
    base = L(rat(b), "x")
    inv = f"\\left(\\frac{{1}}{{{b}}}\\right)^x" if Q(b).q == 1 else "4^x"
    ans = inv if ccw else f"-{bs}^x"
    other = f"-{bs}^x" if ccw else inv
    f = (lambda X: float(b) ** (-X)) if ccw else (lambda X: -float(b) ** X)
    for x in (.3, 1, 2.5, 7):
        y = math.log(x) / math.log(float(b))
        X, Y = (-y, x) if ccw else (y, -x)
        close(f(X), Y)
    bb = f"Rational({Q(b).p},{Q(b).q})"
    dmn, den = ("цагийн зүүний эсрэг", "anticlockwise") if ccw else ("цагийн зүүний дагуу", "clockwise")
    to = "(-y,\\ x)" if ccw else "(y,\\ -x)"
    st = f"$X = -y$, $Y = x = {bs}^y = {bs}^{{-X}}$" if ccw else f"$X = y$, $Y = -x = -{bs}^y = -{bs}^X$"
    fig = sketch((-3, 3), (-3, 3), [lg(float(b)), f], blue=(1,), wide=7, high=7, height=210)
    return P(f"$y = {base}$ функцийн графикийг координатын эхийг тойруулан {dmn} $90^\\circ$ эргүүлэв. Зурагт анхны график улбар шар, гарсан график цэнхэр. Гарсан графикийн тэгшитгэлийг $y$-ийг $x$-ээр илэрхийлж, логарифмгүй бичээрэй.",
             f"The graph of $y = {base}$ is turned $90^\\circ$ {den} about the origin. In the figure the first graph is orange and the new one is blue. Write the equation of the new graph, with $y$ in terms of $x$ and without logarithms.",
             f"$y = {ans}$", [w(f"$y = {bs}^x$", "reflection", "Энэ нь $y = x$ шулууны хувьд тэгш хэмээр хувиргасан график.", "That is the graph after a reflection in the line $y = x$."),
                              w(f"$y = {other}$", "other-direction", "Энэ нь эсрэг чиглэлд эргүүлсэн график.", "That is the graph turned the other way."),
                              w(f"$y = -{inv}$", "sign", "Нэг цэг эргүүлж шалгаарай. Тэмдэг буруу байна.", "Turn one point and check. A sign is wrong.")],
             (f"Энэ эргүүлэлтээр $(x,\\ y)$ цэг ${to}$ цэгт очно. Шинэ цэгийн координат {st}. Тэгшитгэл нь $y = {ans}$.",
              f"This turn takes the point $(x,\\ y)$ to ${to}$. For the new point {st}. The equation is $y = {ans}$."),
             ("$(1,\\ 0)$ цэг ба график дээрх өөр нэг цэгийг эргүүлж, шинэ координатыг нь олоорой.", "Turn the point $(1,\\ 0)$ and one more point of the graph and find their new coordinates."),
             [f"Eq({bb}**2, {'(1/' + bb + ')**(-2)' if ccw else str(int(b) ** 2)})", f"Ne({bb}, 1)"], fig=fig)


@C.kind("multi-step", 2, [(2, 0, 8), (2, 3, 4), (3, 0, 9)])
def _(b, s, r):
    k = round(math.log(r, b))
    assert b ** k == r
    ins = "x" if s == 0 else f"(x - {s})"
    h = s + r
    bis = lambda a, c, R_: f"$(x - {a})^2 + (y - {c})^2 = {R_}$"
    return P(f"Тойргийн төв $y = {L(b, ins)}$ график дээр оршино. Тойрог графикийн босоо асимптотыг шүргэх бөгөөд радиус нь ${r}$. Тойргийн тэгшитгэлийг $(x - h)^2 + (y - k)^2 = r^2$ хэлбэрээр бичээрэй.",
             f"The centre of a circle is on the graph of $y = {L(b, ins)}$. The circle touches the vertical asymptote of the graph and has radius ${r}$. Write the equation of the circle in the form $(x - h)^2 + (y - k)^2 = r^2$.",
             bis(h, k, r * r), [w(bis(h, k, r), "radius-not-squared", "Баруун талд радиусын квадрат байх ёстой.", "The right side must be the square of the radius."),
                                w(bis(k, h, r * r), "swapped", "Төвийн координатуудыг сольжээ.", "The coordinates of the centre are swapped."),
                                w(bis(r, k, r * r) if s else bis(r, r, r * r), "asymptote", f"Асимптот нь $x = {s}$. Төв түүнээс ${r}$ нэгж зайд, график дээр байна.", f"The asymptote is $x = {s}$. The centre is ${r}$ units from it and on the graph."),
                                w(bis(h, k + 1, r * r), "log-value", "Төвийн $y$ координатыг логарифмаас дахин олоорой.", "Work out the $y$-coordinate of the centre from the logarithm again.")],
             (f"Босоо асимптот нь $x = {s}$. Төв түүнээс ${r}$ нэгж баруун тийш байх тул $x$ координат нь ${s} + {r} = {h}$. $y$ координат нь ${L(b, r)} = {k}$. Тэгшитгэл: {bis(h, k, r*r)}.",
              f"The vertical asymptote is $x = {s}$. The centre is ${r}$ units to the right of it, so its $x$-coordinate is ${s} + {r} = {h}$. Its $y$-coordinate is ${L(b, r)} = {k}$. The equation is {bis(h, k, r*r)}."),
             ("Асимптот хаана байна вэ? Тойргийн төв түүнээс ямар зайд байх вэ?", "Where is the asymptote? How far from it is the centre?"),
             [f"Eq({b}**{k}, {h} - {s})", f"Eq({h} - {s}, {r})"])


@C.kind("figure", 2, [(2, -3, (5, 4)), (3, 2, (5, 2)), (2, 4, (0, 3))])
def _(b, a, P0):
    x0, y0 = P0
    v = b ** y0
    p = Q(v, x0 - a)
    q = -p * a
    assert p.q == 1 and p * x0 + q == v
    X, Y = (-6, 6), (-4, 6)
    f = plane(x=X, y=Y, paths=curve(lg(b, float(p), float(q)), X, Y, 400), verticals=[dict(x=a, dashed=True)], points=[(x0, y0, "A")])
    si = 1 if x0 > a else -1
    return P(f"Зурагт $y = \\log_{{{b}}} (px + q)$ функцийн график, түүний босоо асимптотыг (тасархай шулуун) өгчээ. График $A$ цэгийг дайрна. $(p,\\ q)$ хосыг олоорой.",
             f"The figure shows the graph of $y = \\log_{{{b}}} (px + q)$ and its vertical asymptote (the dashed line). The graph passes through $A$. Find the pair $(p,\\ q)$.",
             f"${pt(p, q)}$", [w(f"${pt(si, -si * a)}$", "coefficient-one", f"Асимптот таарах ч $A$ цэг дээр логарифмын доторх илэрхийлэл ${b}^{{{y0}}}$ болох ёстой.", f"The asymptote fits, but at $A$ the inside of the logarithm must be ${b}^{{{y0}}}$."),
                                w(f"${pt(p, -q)}$", "sign", f"$px + q$ нь $x = {a}$ үед $0$ болох ёстой.", f"$px + q$ must be $0$ at $x = {a}$."),
                                w(f"${pt(Q(b*y0, x0-a), -Q(b*y0, x0-a)*a)}$" if b * y0 != v else f"${pt(p + 1, q)}$", "multiply", f"${b}^{{{y0}}}$ бол ${b} \\cdot {y0}$ биш.", f"${b}^{{{y0}}}$ is not ${b} \\cdot {y0}$."),
                                w(f"${pt(q, p)}$", "swapped", "Хосын дарааллыг шалгаарай.", "Check the order of the pair."), w(f"${pt(-p, q)}$", "sign", "$p$-ийн тэмдгийг шалгаарай.", "Check the sign of $p$.")],
             (f"Асимптот $x = {a}$ дээр $px + q = 0$, өөрөөр хэлбэл ${lin(a, 0, 'p')} + q = 0$. $A{pt(x0, y0)}$ цэг дээр ${(lin(x0, 0, 'p') + ' + ') if x0 else ''}q = {b}^{{{y0}}} = {v}$. Эндээс $p = {rat(p)}$, $q = {rat(q)}$.",
              f"On the asymptote $x = {a}$ we have $px + q = 0$, that is ${lin(a, 0, 'p')} + q = 0$. At $A{pt(x0, y0)}$ we have ${(lin(x0, 0, 'p') + ' + ') if x0 else ''}q = {b}^{{{y0}}} = {v}$. So $p = {rat(p)}$ and $q = {rat(q)}$."),
             ("$px + q$ илэрхийлэл асимптот дээр хэд, $A$ цэг дээр хэд болох вэ?", "What is the value of $px + q$ on the asymptote, and what is it at $A$?"),
             [f"Eq({p}*({a}) + ({q}), 0)", f"Eq({p}*{x0} + ({q}), {b}**{y0})"], fig=f)


@C.kind("figure", 3, [(2, 3), (2, 2), (3, 2)])
def _(b, k):
    N = b ** k
    A_, B_, C_, D_ = (0, 1), (k, N), (N, k), (1, 0)
    sh = lambda ps: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(ps, ps[1:] + ps[:1]))) / Q(2)
    S_ = sh([A_, B_, C_, D_])
    s1, s2, d = 1, N - k, k + N - 1
    assert S_ == Q((s1 + s2) * d, 2)
    ro = lambda c: "\\sqrt{2}" if c == 1 else f"{c}\\sqrt{{2}}"
    X = (-1, N + 1)
    f = plane(x=X, y=X, paths=curve(lambda x: b ** x, X, X, 200) + curve(lg(b), X, X, 300) + [[A_, B_, C_, D_, A_]], blue=[1], points=[(*A_, "A"), (*B_, "B"), (*C_, "C"), (*D_, "D")])
    return P(f"Зурагт $A$ ба $B$ цэг $y = {b}^x$ график (улбар шар) дээр, $C$ ба $D$ цэг $y = {L(b, 'x')}$ график (цэнхэр) дээр оршино. $ABCD$ трапецын талбайг олоорой.",
             f"In the figure $A$ and $B$ are on the graph of $y = {b}^x$ (orange), and $C$ and $D$ are on the graph of $y = {L(b, 'x')}$ (blue). Find the area of the trapezoid $ABCD$.",
             n(S_), [w(2 * S_, "no-half", "Трапецын талбайн томьёонд хоёрт хуваана.", "The formula for the area of a trapezoid has a division by two."),
                     w(Q((s1 + s2) * k, 2) * (1 if (s1 + s2) * k != 2 * S_ else 2), "wrong-height", "Өндөр нь параллель $AD$, $BC$ талуудын хоорондох перпендикуляр зай.", "The height is the perpendicular distance between the parallel sides $AD$ and $BC$."),
                     w(N * N - S_ if N * N != 2 * S_ else N, "outside", f"Энэ бол ${N}$ талтай квадратаас трапецыг хасахад үлдэх талбай. Трапецын өөрийнх нь талбайг асуусан.", f"That is what is left of a square with side ${N}$ when the trapezoid is taken away. The question asks for the trapezoid."),
                     w(S_ + Q(1, 2), "corner-kept", "$O$ оройтой, $1$ катеттай жижиг гурвалжинг хасах ёстой.", "The small triangle with legs $1$ at the origin must be taken away.")],
             (f"$A(0,\\ 1)$, $B{pt(k, N)}$, $C{pt(N, k)}$, $D(1,\\ 0)$. $AD = {ro(1)}$, $BC = {ro(s2)}$ бөгөөд хоёулаа $y = x$ шулуунд перпендикуляр. Дунджууд нь $(\\frac{{1}}{{2}},\\ \\frac{{1}}{{2}})$ ба $({rat(Q(N+k, 2))},\\ {rat(Q(N+k, 2))})$ тул өндөр нь ${rat(Q(d, 2))}\\sqrt{{2}}$. Талбай ${F(f'{ro(1)} + {ro(s2)}', 2)} \\cdot {rat(Q(d, 2))}\\sqrt{{2}} = {rat(S_)}$.",
              f"$A(0,\\ 1)$, $B{pt(k, N)}$, $C{pt(N, k)}$, $D(1,\\ 0)$. $AD = {ro(1)}$ and $BC = {ro(s2)}$, both perpendicular to the line $y = x$. Their midpoints are $(\\frac{{1}}{{2}},\\ \\frac{{1}}{{2}})$ and $({rat(Q(N+k, 2))},\\ {rat(Q(N+k, 2))})$, so the height is ${rat(Q(d, 2))}\\sqrt{{2}}$. The area is ${F(f'{ro(1)} + {ro(s2)}', 2)} \\cdot {rat(Q(d, 2))}\\sqrt{{2}} = {rat(S_)}$."),
             ("Параллель талууд нь $y = x$ шулуунд перпендикуляр. Өндрийг тэр шулууны дагуу хэмжээрэй.", "The parallel sides are perpendicular to the line $y = x$. Measure the height along that line."),
             [f"Eq(Rational({s1+s2}*{d}, 2), Rational({S_.p},{S_.q}))", f"Eq({b}**{k}, {N})"], fig=f)


@C.kind("figure", 3, [(2, 0, 4), (3, 0, 2), (2, 1, 3)])
def _(b, u, v):
    a, c = b ** u, b ** v
    g = b ** Q(u + v, 2)
    M = Q(a + c, 2)
    d = M - g
    y = Q(u + v, 2)
    hi = c * 1.08
    top = v * 1.15
    f = sketch((-.05 * c, hi), (-.12 * v, top), [lg(b)], pts={"A": (a, u), "B": (c, v), "M": (float(M), float(y)), "C": (float(g), float(y))},
               segs=[(a, u, c, v, {}), (float(g), float(y), float(M), float(y), {"dashed": True})], height=200)
    return P(f"$A$ ба $B$ цэг $y = {L(b, 'x')}$ график дээр оршино. $x$ координатууд нь ${a}$ ба ${c}$. $M$ нь $AB$ хэрчмийн дундаж цэг, $M$-ийг дайрсан хэвтээ шулуун графикийг $C$ цэгт огтолно. $CM$ хэрчмийн уртыг олоорой. Зураг масштабгүй.",
             f"$A$ and $B$ are on the graph of $y = {L(b, 'x')}$. Their $x$-coordinates are ${a}$ and ${c}$. $M$ is the midpoint of $AB$, and the horizontal line through $M$ meets the graph at $C$. Find the length of $CM$. Not to scale.",
             n(d), [w(M, "stopped-early", "Энэ бол $M$-ийн $x$ координат. $C$-гийн $x$ координатыг хасна.", "That is the $x$-coordinate of $M$. Take away the $x$-coordinate of $C$."),
                    w(g, "stopped-early", "Энэ бол $C$-гийн $x$ координат.", "That is the $x$-coordinate of $C$."),
                    w(0, "same-midpoint", "$C$-гийн $x$ координат нь $A$, $B$ цэгийн $x$ координатуудын арифметик дундаж биш.", "The $x$-coordinate of $C$ is not the mean of the $x$-coordinates of $A$ and $B$."),
                    w(d + g / 2 if d + g / 2 not in (M, g) else M + 1, "arith", "$C$-гийн өндрийг илтгэгч болгож, зэргийг нь дахин бодоорой.", "Use the height of $C$ as an exponent and work out the power again.")],
             (f"$A{pt(a, u)}$, $B{pt(c, v)}$ тул $M{pt(M, y)}$. $C$-гийн өндөр мөн ${rat(y)}$: ${L(b, 'x')} = {rat(y)}$, $x = {b}^{{{rat(y)}}} = {g}$. $CM = {rat(M)} - {g} = {rat(d)}$.".replace("^{1}", ""),
              f"$A{pt(a, u)}$ and $B{pt(c, v)}$ give $M{pt(M, y)}$. $C$ has the same height ${rat(y)}$: ${L(b, 'x')} = {rat(y)}$, $x = {b}^{{{rat(y)}}} = {g}$. $CM = {rat(M)} - {g} = {rat(d)}$.".replace("^{1}", "")),
             ("$M$-ийн $y$ координатыг олоод, тэр өндөрт график ямар $x$-тэй байхыг олоорой.", "Find the $y$-coordinate of $M$, then the $x$ at which the graph has that height."),
             [f"Eq({a}*{c}, {g}**2)", f"Eq(Rational({a}+{c},2) - {g}, Rational({d.p},{d.q}))"], fig=f)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Логарифмын чанар", "The laws of logarithms"),
         ("Үржвэрийн логарифм нь логарифмуудын нийлбэр, ногдворынх нь ялгавар, зэргийн илтгэгч нь урд гарна. Нийлбэрийн логарифмд чанар байхгүй.", "The logarithm of a product is a sum, that of a quotient is a difference, and the exponent of a power comes out in front. There is no law for the logarithm of a sum."),
         ("Логарифмын чанарыг тооны задаргаа, геометр, хүснэгттэй хамт хэрэглэх.", "Use the laws together with factorising numbers, geometry and tables."),
         ("Нэмэхийг үржих, хасахыг хуваах болгож, логарифмгүй бодлого руу шилжүүлээрэй.", "Turn adding into multiplying and subtracting into dividing, and work with the numbers inside."))


@D.kind("figure", 2, [(2, 3, 6, 3), (2, 5, 10, 3), (3, 2, 6, 3)])
def _(p, q, b, s):
    E_ = [[(1, 0), (0, 2), (2, 1)], [(2, 2), (1, 1), (0, 0)], [(0, 1), (2, 0), (1, 2)]]
    M = [[p ** i * q ** j for i, j in r] for r in E_]
    T = b ** s
    for t in ([(i, 0), (i, 1), (i, 2)] for i in range(3)):
        assert math.prod(M[i][j] for i, j in t) == T and math.prod(M[j][i] for i, j in t) == T
    assert M[0][0] * M[1][1] * M[2][2] == T == M[0][2] * M[1][1] * M[2][0]
    if (p, q) == (2, 3):
        shown, mid, x, l1, l2 = [(0, 0), (1, 1), (2, 2), (0, 1)], (0, 2), (2, 0), [(0, 0), (0, 1)], [(0, 2), (1, 1)]
    elif (p, q) == (2, 5):
        shown, mid, x, l1, l2 = [(0, 0), (1, 1), (2, 2), (2, 1)], (2, 0), (1, 0), [(2, 1), (2, 2)], [(0, 0), (2, 0)]
    else:
        shown, mid, x, l1, l2 = [(0, 0), (1, 1), (2, 2), (1, 0)], (2, 0), (2, 1), [(0, 0), (1, 0)], [(2, 0), (2, 2)]
    v = lambda c: M[c[0]][c[1]]
    y, X = v(mid), v(x)
    pts, o = {}, []
    for i in range(4):
        pts |= {f"h{i}": (0, i * 1.6), f"H{i}": (9, i * 1.6), f"v{i}": (i * 3, 0), f"V{i}": (i * 3, 4.8)}
        o += [seg(f"h{i}", f"H{i}"), seg(f"v{i}", f"V{i}")]
    for i in range(3):
        for j in range(3):
            if (i, j) in shown or (i, j) == x:
                pts[f"c{i}{j}"] = (j * 3 + 1.5, 4.8 - i * 1.6 - .8)
                o.append(note(f"c{i}{j}", lt(b, "x" if (i, j) == x else v((i, j)))))
    tot = v((0, 0)) + v((1, 1)) + v((2, 2))
    y2 = tot - sum(v(c) for c in l1)
    x2 = tot - y2 - sum(v(c) for c in l2 if c != mid)
    return P("Зурагт мөр, багана, диагональ бүрийн гурван логарифмын нийлбэр тэнцүү байдаг квадратын зарим нүдийг өгчээ. $x$-ийг олоорой.",
             "In the figure some cells of a square are filled in. The three logarithms in every row, column and diagonal have the same sum. Find $x$.",
             n(X), [w(n(x2), "adds-insides", "Логарифмын доторх тоонуудыг нэмжээ. Логарифмууд нэмэгдэхэд доторх тоонууд үржигдэнэ.", "This adds the numbers inside the logarithms. When logarithms are added, the numbers inside are multiplied."),
                    w(y, "stopped-early", "Энэ тоо нь өөр хоосон нүдэнд орно.", "This number belongs in another empty cell."),
                    w(Q(T, next(v(c) for c in l2 if c != mid)), "product-left", f"Нэг шугамын гурван тооны үржвэр ${big(T)}$. Үүнийг бусад хоёр тооны зөвхөн нэгд нь биш, аль алинд нь хуваана.", f"The three numbers on a line have the product ${big(T)}$. Divide it by both of the other numbers, not by just one."),
                    w(X + 1, "arith", "Нэг шугамын гурван тоог үржүүлж шалгаарай.", "Multiply the three numbers on a line to check."), w(b, "centre", "Энэ бол голын тоо.", "That is the number in the middle.")],
             (f"Диагоналийн нийлбэр ${L(b, f'({v((0,0))} \\cdot {b} \\cdot {v((2,2))})')} = {L(b, big(T))} = {s}$. Иймд шугам бүрийн гурван тооны үржвэр ${big(T)}$. Өөр нэг хоосон нүдэнд ${big(T)} : ({v(l1[0])} \\cdot {v(l1[1])}) = {y}$, харин $x = {big(T)} : ({v(l2[0])} \\cdot {v(l2[1])}) = {X}$.",
              f"The diagonal adds to ${L(b, f'({v((0,0))} \\cdot {b} \\cdot {v((2,2))})')} = {L(b, big(T))} = {s}$. So the three numbers on every line have the product ${big(T)}$. Another empty cell holds ${big(T)} : ({v(l1[0])} \\cdot {v(l1[1])}) = {y}$, and then $x = {big(T)} : ({v(l2[0])} \\cdot {v(l2[1])}) = {X}$."),
             ("Бүтэн бөглөсөн диагоналаас эхлээрэй. Гурван логарифмын нийлбэрийг нэг логарифм болгоорой.", "Start with the diagonal that is full. Write the sum of its three logarithms as one logarithm."),
             [f"Eq({v(l2[0])}*{v(l2[1])}*{X}, {b}**{s})", f"Eq({v(l1[0])}*{v(l1[1])}*{y}, {b}**{s})"], fig=geo_fig(pts, o, height=170))


@D.kind("multi-step", 2, [(2, 5, 3, 7, "\\frac{1}{10}", -1, -1, Q(1, 10)), (2, 3, 3, 5, "\\frac{9}{2}", -1, 2, Q(9, 2)), (2, 10, 4, 9, "25", -2, 2, 25)])
def _(a, b, fa, fb, t, i, j, val):
    assert Q(a) ** i * Q(b) ** j == val
    v = i * fa + j * fb
    ft = f"f({t})" if val == 25 else f"f\\left({t}\\right)"
    how = {Q(1, 10): "\\frac{1}{10} = 1 : (2 \\cdot 5)", Q(9, 2): "\\frac{9}{2} = 3^2 : 2", 25: "25 = (10 : 2)^2"}[val]
    calc = {Q(1, 10): f"0 - ({fa} + {fb})", Q(9, 2): f"2 \\cdot {fb} - {fa}", 25: f"2({fb} - {fa})"}[val]
    o = {Q(1, 10): [w(Q(1, 10) * (fa + fb), "linear", "Функц пропорциональ биш. $f(1)$-ийг олоорой.", "The function is not proportional. Find $f(1)$."), w(10, "sign", "$f(1) = 0$ тул урвуу тооны утга эсрэг тэмдэгтэй.", "$f(1) = 0$, so the value at a reciprocal has the opposite sign."), w(Q(1, 10), "reciprocal", "Утгыг биш, хувьсагчийг урвуулсан байна.", "It is the input that is a reciprocal, not the value.")],
         Q(9, 2): [w(22, "square-value", "$f(3^2) = f(3) + f(3)$, квадрат биш.", "$f(3^2) = f(3) + f(3)$, not a square."), w(13, "sign", "Хуваахад утга хасагдана.", "Dividing subtracts the value."), w(Q(10, 3), "divide-values", "Утгуудыг хуваажээ. Хуваахад утгууд хасагдана.", "This divides the values. Dividing the inputs subtracts the values.")],
         25: [w(5, "stopped-early", "Энэ бол $f(5)$.", "That is $f(5)$."), w(25, "square-value", "$f(5^2) = f(5) + f(5)$, квадрат биш.", "$f(5^2) = f(5) + f(5)$, not a square."), w(26, "sign", "$5 = 10 : 2$ тул утгуудыг хасна.", "$5 = 10 : 2$, so the values are subtracted.")]}[val]
    return P(f"$f$ функц бүх эерэг тоон дээр тодорхойлогдсон бөгөөд дурын эерэг $x$, $y$-д $f(xy) = f(x) + f(y)$. $f({a}) = {fa}$, $f({b}) = {fb}$ бол ${ft}$-ийн утгыг олоорой.",
             f"The function $f$ is defined for all positive numbers, and $f(xy) = f(x) + f(y)$ for all positive $x$ and $y$. $f({a}) = {fa}$ and $f({b}) = {fb}$. Find the value of ${ft}$.",
             n(v), o,
             (f"$x = y = 1$ гэвэл $f(1) = 0$. Энэ чанараас логарифм шиг ногдворын утга ялгавар, зэргийн утга үржвэр болно. ${how}$ тул ${ft} = {calc} = {v}$.",
              f"With $x = y = 1$ we get $f(1) = 0$. As for logarithms, a quotient then gives a difference and a power gives a multiple. ${how}$, so ${ft} = {calc} = {v}$."),
             (f"${t}$ тоог ${a}$ ба ${b}$-аар үржих, хуваах үйлдлээр гаргаарай.", f"Build ${t}$ from ${a}$ and ${b}$ by multiplying and dividing."),
             [f"Eq(Rational({a})**({i})*Rational({b})**({j}), {val if val == 25 else f'Rational({val.p},{val.q})'})", f"Eq({i}*{fa} + {j}*{fb}, {v})"])


@D.kind("compare", 2, [(1, 20, (2, 3, 5), "3"), (11, 30, (2, 3, 5), "3"), (1, 30, (2, 5, 7), "7")])
def _(lo, hi, ps, second):
    def smooth(v):
        for p in ps:
            while v % p == 0:
                v //= p
        return v == 1
    ok = [v for v in range(lo, hi + 1) if smooth(v)]
    c = len(ok)
    no5 = len([v for v in ok if v % 5])
    missing = [v for v in range(lo, hi + 1) if v not in ok]
    return P(f"Зөвхөн $\\log 2$ ба $\\log {second}$ хоёрын утга мэдэгдэж байна. Логарифмын чанар ба $\\log 10 = 1$-ийг ашиглан ${lo}$-ээс ${hi}$ хүртэлх хэдэн натурал тооны $10$ суурьтай логарифмыг олж болох вэ?",
             f"Only the values of $\\log 2$ and $\\log {second}$ are known. Using the laws of logarithms and $\\log 10 = 1$, for how many of the whole numbers from ${lo}$ to ${hi}$ can the logarithm with base $10$ be found?",
             n(c), [w(no5, "missed-five", "$\\log 5 = 1 - \\log 2$ тул $5$-д хуваагддаг тоонууд ч орно.", "$\\log 5 = 1 - \\log 2$, so numbers divisible by $5$ also count."),
                    w(c - 1, "missed-one", "Нэг тоо орхигдсон байна. Анхны тооны үржигдэхүүнээр дахин шалгаарай.", "One number is missing. Check the prime factors again."),
                    w(len(missing), "opposite", "Энэ бол логарифм нь олдохгүй тоонуудын тоо.", "That counts the numbers whose logarithm cannot be found."),
                    w(c + 1, "one-too-many", f"Анхны тооны үржигдэхүүн нь зөвхөн $2$, ${second}$, $5$ байж болно." if second == "3" else "Анхны тооны үржигдэхүүн нь зөвхөн $2$, $5$, $7$ байж болно.", f"The only prime factors allowed are {'$2$, $3$ and $5$' if second == '3' else '$2$, $5$ and $7$'}.")],
             (f"$\\log 5 = \\log 10 - \\log 2 = 1 - \\log 2$. Иймд анхны тооны үржигдэхүүн нь зөвхөн {', '.join(f'${p}$' for p in ps)} байх тоо бүр тохирно: {', '.join(f'${v}$' for v in ok)}. Нийт ${c}$.",
              f"$\\log 5 = \\log 10 - \\log 2 = 1 - \\log 2$. So every number whose only prime factors are {', '.join(f'${p}$' for p in ps)} works: {', '.join(f'${v}$' for v in ok)}. That is ${c}$ numbers."),
             ("$\\log 5$-ыг олж болох уу? Дараа нь тоо бүрийг анхны тоонуудын үржвэр болгоорой.", "Can $\\log 5$ be found? Then write each number as a product of primes."),
             [f"Eq({c}, {hi-lo+1} - {len(missing)})", f"Eq(Rational(10,2), 5)"])


LOGS = {2: ".301", 3: ".477", 4: ".602", 5: ".699", 6: ".778", 8: ".903", 9: ".954"}


@D.kind("find-the-mistake", 2, [(6, "0.788"), (8, "0.913"), (5, "0.689")])
def _(bad, val):
    good = {k: Q("0" + v) for k, v in LOGS.items()}
    for k, v in good.items():
        close(v, math.log10(k), .0006)
    g = "0" + LOGS[bad]
    tb = lambda h: table((h[0], h[1]), [(f"${k}$", f"${val if k == bad else '0' + v}$") for k, v in LOGS.items()])
    why = {6: ("\\log 6 = \\log 2 + \\log 3", "0.301 + 0.477 = 0.778"), 8: ("\\log 8 = 3 \\log 2", "3 \\cdot 0.301 = 0.903"), 5: ("\\log 5 = 1 - \\log 2", "1 - 0.301 = 0.699")}[bad]
    return P(f"Хүснэгтэд $10$ суурьтай логарифмын утгуудыг мянганы орон хүртэл тоймлож бичжээ. Нэг тооны логарифм буруу хуулагдсан. Тэр логарифмын зөв утгыг бичээрэй.{tb(('$x$', '$\\log x$'))}",
             f"The table gives logarithms with base $10$ rounded to three decimal places. One logarithm was copied wrongly. Write the right value of that logarithm.{tb(('$x$', '$\\log x$'))}",
             n(g), [w(n(val), "copied", "Энэ бол хүснэгт дэх буруу утга өөрөө.", "That is the wrong value from the table itself."),
                    w(n({6: "0.954", 8: "0.602", 5: "0.778"}[bad]), "other-row", "Энэ утга өөр мөрд зөв бичигдсэн байна.", "This value stands correctly in another row."),
                    w(n({6: "0.768", 8: "0.893", 5: "0.679"}[bad]), "arith", "Логарифмын чанараар дахин бодож шалгаарай.", "Work it out again with the laws."),
                    w(n({6: "1.143", 8: "1.204", 5: "0.398"}[bad]), "wrong-law", {6: "$6$-г $2$ ба $3$-ын үржвэр болгоорой.", 8: "$8 = 2^3$ гэдгийг ашиглаарай.", 5: "$5 = 10 : 2$ гэдгийг ашиглаарай."}[bad], {6: "Write $6$ as the product of $2$ and $3$.", 8: "Use $8 = 2^3$.", 5: "Use $5 = 10 : 2$."}[bad])],
             (f"$\\log 4 = 2\\log 2$, $\\log 9 = 2\\log 3$ зэрэг холбоо бусад мөрд биелнэ. Харин ${why[0]}$ байх ёстой: ${why[1]}$. Хүснэгтэд ${val}$ гэж бичжээ.",
              f"Relations such as $\\log 4 = 2\\log 2$ and $\\log 9 = 2\\log 3$ hold in the other rows. But ${why[0]}$ must hold: ${why[1]}$. The table has ${val}$."),
             ("Тоо бүрийг $2$, $3$, $10$-аар дамжуулан бичиж, мөрүүдийг хооронд нь шалгаарай.", "Write each number with $2$, $3$ and $10$ and check the rows against each other."),
             [f"Eq({ {6: 'Rational(301,1000)+Rational(477,1000)', 8: '3*Rational(301,1000)', 5: '1-Rational(301,1000)'}[bad] }, Rational('{g}'))"])


SHAPES = [("Кубийн ирмэг өсөхөд түүний $V$ эзлэхүүний", "When the edge of a cube grows, its volume $V$ changes so that", 3, "V", 2, 6, ("ирмэг", "edge")),
          ("Адил талт гурвалжны тал өсөхөд түүний $S$ талбайн", "When the side of an equilateral triangle grows, its area $S$ changes so that", 2, "S", 3, 4, ("тал", "side")),
          ("Бөмбөрцгийн радиус өсөхөд түүний $V$ эзлэхүүний", "When the radius of a ball grows, its volume $V$ changes so that", 3, "V", 10, 6, ("радиус", "radius"))]


@D.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    mn, en, dim, s, b, rise, (sm, se) = SHAPES[i]
    k = b ** (rise // dim)
    lo = L(b, s)
    return P(f"{mn} логарифм ${lo}$ яг {W(rise, 'ins')} нэмэгдэв. {sm.capitalize()} хэд дахин өссөн бэ?",
             f"{en} ${lo}$ goes up by exactly ${rise}$. How many times as long does the {se} become?",
             n(k), [w(n(big(b ** rise)), "volume-not-length", f"Энэ бол ${s}$ хэд дахин өссөн нь.", f"That is the factor for ${s}$."),
                    w(rise // dim, "log-not-factor", "Энэ бол уртын логарифмын өсөлт. Түүнийг илтгэгч болгоно.", "That is how much the logarithm of the length grows. Use it as an exponent."),
                    w(rise, "linear", "Логарифмын өсөлт нь харьцаа биш.", "The rise of a logarithm is not a ratio."),
                    w(n(big(b ** rise // dim)), "divide", f"{W(b**rise, 'acc')} {W(dim, 'dat')} хуваах биш, язгуур гаргана.", f"Do not divide ${big(b**rise)}$ by ${dim}$, take a root.")],
             (f"Логарифм {W(rise, 'ins')} өсөхөд ${s}$ нь ${b}^{{{rise}}}$ дахин өснө. Төстэй дүрст урт ${'t'}$ дахин өсвөл ${s}$ нь $t^{{{dim}}}$ дахин өснө. $t^{{{dim}}} = {b}^{{{rise}}}$ тул $t = {b}^{{{rise//dim}}} = {k}$.",
              f"When the logarithm goes up by ${rise}$, ${s}$ becomes ${b}^{{{rise}}}$ times as large. For similar figures a length $t$ times as long makes ${s}$ $t^{{{dim}}}$ times as large. $t^{{{dim}}} = {b}^{{{rise}}}$ gives $t = {b}^{{{rise//dim}}} = {k}$."),
             (f"Логарифм {W(rise, 'ins')} нэмэгдэхэд ${s}$ өөрөө хэд дахин өсөх вэ?", f"By what factor does ${s}$ itself grow when its logarithm goes up by ${rise}$?"),
             [f"Eq({k}**{dim}, {b}**{rise})"])


@D.kind("recall", 2, [(2, 8, 2, 20), (6, 4, 9, 35), (10, 50, 20, 10)])
def _(b, p, q, a):
    v = round(math.log(p * q, b))
    assert b ** v == p * q
    c = 90 - a
    close(math.log(p * math.tan(math.radians(a)), b) + math.log(q * math.tan(math.radians(c)), b), v)
    # \\text, so that the kit can compare the two languages
    f = lambda t: f"${L(b, f'({p}\\,\\text{{{t}}}\\,{a}^\\circ)')} + {L(b, f'({q}\\,\\text{{{t}}}\\,{c}^\\circ)')}$"
    return P(f"Тооны машингүйгээр утгыг олоорой: {f('tg')}.", f"Find the value without a calculator: {f('tan')}.",
           n(v), [w(p * q, "inside", "Энэ бол хураасны дараах логарифмын доторх тоо.", "That is the number inside after the logarithms are collected."),
                  w(p + q, "adds-insides", "Доторх тоонуудыг нэмэхгүй, үржүүлнэ.", "The numbers inside are multiplied, not added."),
                  w(v + 1, "off-one", *WHY["off-one"]), w(v - 1, "off-one", *WHY["off-one"]), w(0, "only-tangents", f"Зөвхөн тангенсуудын үржвэр $1$. ${p}$ ба ${q}$ үлдэнэ.", f"Only the product of the tangents is $1$. The factors ${p}$ and ${q}$ remain.")],
           (f"${a}^\\circ + {c}^\\circ = 90^\\circ$. Тэгш өнцөгт гурвалжинд нэг хурц өнцгийн тангенс нь нөгөөгийнхөө урвуу тоо тул тангенсуудын үржвэр $1$. Нийлбэр нь ${L(b, f'({p} \\cdot {q})')} = {L(b, big(p*q))} = {v}$.",
            f"${a}^\\circ + {c}^\\circ = 90^\\circ$. In a right triangle the tangents of the two acute angles are reciprocals, so their product is $1$. The sum is ${L(b, f'({p} \\cdot {q})')} = {L(b, big(p*q))} = {v}$."),
           ("Хоёр өнцгийн нийлбэрийг анзаараарай. Тэгш өнцөгт гурвалжинд тэдгээрийн тангенс ямар холбоотой вэ?", "Look at the sum of the two angles. How are their tangents related in a right triangle?"),
           [f"Eq({b}**{v}, {p}*{q})", f"Eq({a} + {c}, 90)"])


ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
CLAIM = [
    (0, "$a > 1$ бөгөөд $x$ натурал тоо бол $\\log_a (x + 1) - \\log_a x$ нь $\\log_a (x + 2) - \\log_a (x + 1)$-ээс их.", "If $a > 1$ and $x$ is a natural number, then $\\log_a (x + 1) - \\log_a x$ is greater than $\\log_a (x + 2) - \\log_a (x + 1)$.",
     "Ялгаврууд нь $\\log_a (1 + \\frac{1}{x})$ ба $\\log_a (1 + \\frac{1}{x + 1})$. Эхнийх нь доторх тоо их бөгөөд $a > 1$ үед логарифм өсдөг. Иймд үргэлж үнэн.", "The differences are $\\log_a (1 + \\frac{1}{x})$ and $\\log_a (1 + \\frac{1}{x + 1})$. The first has the larger number inside, and for $a > 1$ the logarithm increases. So it is always true.",
     {1: ("Логарифм улам удаан өсдөг. Ялгавар бүрийг нэг логарифм болгоорой.", "The logarithm grows more and more slowly. Write each difference as one logarithm."), 2: ("$a = 2$, $x = 1$ гэж шалгаарай: $1$ ба $\\log_2 \\frac{3}{2}$.", "Try $a = 2$, $x = 1$: $1$ and $\\log_2 \\frac{3}{2}$.")}),
    (1, "$x > 0$ бол $\\log_2 (x^2) = (\\log_2 x)^2$.", "If $x > 0$, then $\\log_2 (x^2) = (\\log_2 x)^2$.",
     "$2\\log_2 x = (\\log_2 x)^2$ нь зөвхөн $\\log_2 x = 0$ эсвэл $\\log_2 x = 2$ үед, өөрөөр хэлбэл $x = 1$, $x = 4$ үед биелнэ.", "$2\\log_2 x = (\\log_2 x)^2$ holds only when $\\log_2 x = 0$ or $\\log_2 x = 2$, that is for $x = 1$ and $x = 4$.",
     {0: ("$x = 2$ гэж шалгаарай: $2$ ба $1$.", "Try $x = 2$: $2$ and $1$."), 2: ("$x = 1$ гэж шалгаарай: хоёр тал $0$.", "Try $x = 1$: both sides are $0$.")}),
    (2, "$0 < a < 1$ ба $x > 1$ бол $\\log_a x$ эерэг.", "If $0 < a < 1$ and $x > 1$, then $\\log_a x$ is positive.",
     "$0 < a < 1$ үед эерэг илтгэгчтэй зэрэг $1$-ээс бага байдаг. $x > 1$ болгохын тулд илтгэгч сөрөг байх ёстой.", "For $0 < a < 1$ a positive exponent gives a number less than $1$. To reach $x > 1$ the exponent must be negative.",
     {0: ("$\\log_{\\frac{1}{2}} 4 = -2$ гэж шалгаарай.", "Check $\\log_{\\frac{1}{2}} 4 = -2$."), 1: ("Ийм $a$-гийн аль ч эерэг зэрэг $1$-ээс бага.", "Every positive power of such an $a$ is less than $1$.")}),
]


@D.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    r, mn, en, wm, we, bad = CLAIM[i]
    wrong = [(ASN[k], "example", bad[k]) for k in bad]
    wrong.append((("мэдэх боломжгүй", "cannot be known"), "example", ("Тодорхойлолтоор шалгаж болно.", "It can be decided from the definition.")))
    return P(f"Энэ өгүүлбэр хэр олонтаа үнэн бэ? «{mn}» Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурван хариултын нэгийг бичээрэй.",
             f"How often is this sentence true? “{en}” Write one of the three answers always, sometimes, never.",
             ASN[r], wrong, (wm, we), ("Хэд хэдэн тоо орлуулж үзээд, дараа нь чанараар тайлбарлаарай.", "Try a few numbers, then explain it with the laws or the definition."), None)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Суурь солих", "Change of base"),
         ("Дурын суурьт $\\log_b x = \\frac{\\log x}{\\log b}$. Иймд логарифмуудын харьцаа сууриас хамаарахгүй.", "In any base $\\log_b x = \\frac{\\log x}{\\log b}$. So the ratio of two logarithms does not depend on the base."),
         ("Нэг суурьтай логарифмуудын харьцаагаар өөр суурьтай логарифм олох.", "Find a logarithm in another base from the ratio of two logarithms in one base."),
         ("Тоонуудыг нэг тооны зэрэг болгож бичих, эсвэл хоёр логарифмыг нэг суурьт авч хуваах боломжийг хайгаарай.", "Look for a way to write the numbers as powers of one number, or divide two logarithms in the same base."))


@E.kind("reverse", 2, [(8, "1.2", 32, 2, 3, 5), (9, "1.4", 27, 3, 2, 3), (4, "0.5", 128, 2, 2, 7)])
def _(a, va, c, p, i, j):
    v = Q(va) * j / i
    d = lambda q: f"{float(q):g}"
    one = Q(va) / i
    return P(f"Хуучин тооны машины $\\log$ товчны суурь нь мэдэгдэхгүй. {W(a, "gen")} логарифмыг бодоход ${va}$ гарчээ. Энэ товч {W(c, "gen")} логарифмыг хэд гэж гаргах вэ?",
             f"Nobody knows the base of the $\\log$ key on an old calculator. For the logarithm of ${a}$ it shows ${va}$. What does this key show for the logarithm of ${c}$?",
             n(d(v)), [w(n(d(round(float(Q(va) * c / a), 3))), "proportional", "Логарифм тоондоо пропорциональ биш, илтгэгчид пропорциональ.", "The logarithm is not proportional to the number but to the exponent."),
                       w(n(d(Q(va) + j - i)), "added", "Илтгэгчийн ялгаврыг нэмжээ. Нэг алхмын утга $1$ биш.", "This adds the difference of the exponents. One step is not worth $1$."),
                       w(n(d(one)), "stopped-early", f"Энэ бол {W(p, 'gen')} логарифм.", f"That is the logarithm of ${p}$."),
                       w(j, "base-assumed", f"Суурь нь ${p}$ гэж үзжээ. Тэгвэл {W(a, 'dat')} ${i}$ гарах байсан.", f"This takes the base to be ${p}$. Then ${a}$ would give ${i}$.")],
             (f"${a} = {p}^{{{i}}}$ тул $\\log {a} = {i}\\log {p} = {va}$, $\\log {p} = {d(one)}$. ${c} = {p}^{{{j}}}$ тул $\\log {c} = {j} \\cdot {d(one)} = {d(v)}$. Суурийг олох шаардлагагүй.",
              f"${a} = {p}^{{{i}}}$, so $\\log {a} = {i}\\log {p} = {va}$ and $\\log {p} = {d(one)}$. ${c} = {p}^{{{j}}}$, so $\\log {c} = {j} \\cdot {d(one)} = {d(v)}$. The base is not needed."),
             (f"${a}$ ба ${c}$ хоёул ямар нэг тооны зэрэг мөн үү?", f"Are ${a}$ and ${c}$ both powers of one number?"),
             [f"Eq({p}**{i}, {a})", f"Eq({p}**{j}, {c})", f"Eq(Rational('{va}')*{j}/{i}, Rational('{d(v)}'))"])


@E.kind("figure", 2, [(2, 5, 8, 125), (9, 4, 3, 2), (4, 3, 64, 27)])
def _(a, b, c, x):
    r = math.log(x) / math.log(b)
    close(math.log(c) / math.log(a), r)
    x0, y0, x1, y1 = math.log10(a), math.log10(b), math.log10(c), math.log10(x)
    M = max(x0, x1, y0, y1)
    k = 6 / M
    p = {"O": (0, 0), "A": (x0 * k, y0 * k), "B": (x1 * k, y1 * k), "e": (max(x0, x1) * k * 1.12, max(y0, y1) * k * 1.12),
         "ax": (max(x0, x1) * k + 1.4, 0), "ay": (0, max(y0, y1) * k + 1.4), "nx": (max(x0, x1) * k + 1.8, 0), "ny": (0, max(y0, y1) * k + 1.8)}
    f = geo_fig(p, [seg("O", "ax"), seg("O", "ay"), note("nx", "x"), note("ny", "y"), seg("O", "e", color="accent")], show="OAB", height=190)
    R = Q(round(r * 4), 4)
    close(R, r)
    return P(f"Зурагт $A(\\log {a},\\ \\log {b})$, $B(\\log {c},\\ \\log t)$ цэгүүд ба координатын эх $O$ нэг шулуун дээр оршино. $t$-г олоорой.",
             f"In the figure the points $A(\\log {a},\\ \\log {b})$ and $B(\\log {c},\\ \\log t)$ and the origin $O$ lie on one line. Find $t$.",
             n(x), [w(Q(b * c, a), "proportional", f"Пропорцыг логарифмуудад биш, ${a}$, ${b}$, ${c}$ тоонуудад бичжээ.", f"This writes the proportion for ${a}$, ${b}$ and ${c}$ and not for their logarithms."),
                    w(b * c // a + b if b * c % a else b + c, "arith", "$t$-ийн логарифмыг $A$ цэгийн логарифмтай харьцуулж шалгаарай.", "Compare the logarithm of $t$ with the logarithm at $A$ to check."),
                    w(R * b, "multiply", "Логарифмын өмнөх тоо доторх тооны илтгэгч болно, үржигдэхгүй.", "A number in front of a logarithm becomes an exponent inside, it does not multiply."),
                    w(c, "same-point", "Энэ нь $B$ цэгийн нөгөө координатад байгаа тоо.", "That number belongs to the other coordinate of $B$.")],
             (f"$O$, $A$, $B$ нэг шулуун дээр тул ${F('\\log t', f'\\log {c}')} = {F(f'\\log {b}', f'\\log {a}')}$, өөрөөр хэлбэл ${F('\\log t', f'\\log {b}')} = {F(f'\\log {c}', f'\\log {a}')} = \\log_{{{a}}} {c} = {rat(R)}$. $\\log t = {rat(R)}\\log {b}$, $t = {b}^{{{rat(R)}}} = {x}$.",
              f"$O$, $A$ and $B$ are on one line, so ${F('\\log t', f'\\log {c}')} = {F(f'\\log {b}', f'\\log {a}')}$, that is ${F('\\log t', f'\\log {b}')} = {F(f'\\log {c}', f'\\log {a}')} = \\log_{{{a}}} {c} = {rat(R)}$. $\\log t = {rat(R)}\\log {b}$ and $t = {b}^{{{rat(R)}}} = {x}$."),
             ("Хоёр цэгийн $y$ ба $x$ координатын харьцаа тэнцүү байна.", "The ratio of the $y$-coordinate to the $x$-coordinate is the same for both points."),
             [f"Eq({a}**Rational({R.p},{R.q}), {c})", f"Eq({b}**Rational({R.p},{R.q}), {x})"], fig=f)


@E.kind("compare", 3, [([(4, 8), (2, 6), (9, 27), (5, 10)],), ([(3, 12), (8, 4), (10, 5), (25, 125)],), ([(16, 8), (27, 9), (4, 12), (5, 15)],)])
def _(ps):
    def ratio(a, x):
        fa, fx = sp.factorint(a), sp.factorint(x)
        if set(fa) != set(fx):
            return None
        rs = {Q(fx[p], fa[p]) for p in fa}
        return rs.pop() if len(rs) == 1 else None
    rs = [ratio(*p) for p in ps]
    good = [i + 1 for i, r in enumerate(rs) if r is not None]
    bad = [i + 1 for i, r in enumerate(rs) if r is None]
    ls = lambda v: "$" + ",\\ ".join(map(str, v)) + "$"
    tb = lambda h: table(h, [(f"${i+1}$", f"${L(a, x) if a != 10 else '\\log_{10} ' + str(x)}$") for i, (a, x) in enumerate(ps)])
    gs = ", ".join(f"$\\log_{{{ps[i-1][0]}}} {ps[i-1][1]} = {rat(rs[i-1])}$" for i in good)
    pr = {i: min(set(sp.factorint(ps[i-1][0])) ^ set(sp.factorint(ps[i-1][1]))) for i in bad}
    bm = ", ".join(f"${i}$-р мөрд зөвхөн нэг нь {W(int(pr[i]), 'dat')}" for i in bad)
    be = " and ".join(f"in row ${i}$ only one of them is divisible by ${pr[i]}$" for i in bad)
    return P(f"Утга нь рационал тоо (хоёр бүхэл тооны харьцаа) байх логарифмтай бүх мөрийн дугаарыг өсөх дарааллаар бичээрэй.{tb(('Дугаар', 'Логарифм'))}",
             f"Write, in increasing order, the numbers of all rows whose logarithm is a rational number (a quotient of two integers).{tb(('Number', 'Logarithm'))}",
             ls(good), [w(ls(bad), "opposite", "Эдгээр мөрийн логарифмыг хоёр бүхэл тооны харьцаа болгож бичиж болохгүй.", "The logarithms in these rows cannot be written as a quotient of two integers."),
                        w(ls(sorted(good + bad[:1])), "one-too-many", f"${bad[0]}$-р мөрийн суурь ба тооны анхны үржигдэхүүнүүдийг жишээрэй.", f"Compare the prime factors of the base and the number in row ${bad[0]}$."),
                        w(ls(good[:1]), "one-missing", f"${good[1]}$-р мөрийн хоёр тоо нэг тооны зэрэг юм.", f"The two numbers in row ${good[1]}$ are powers of one number."),
                        w(ls([1, 2, 3, 4]), "all-rows", "Зарим логарифм иррационал тоо.", "Some of the logarithms are irrational.")],
             (f"$x \\ne 1$ ба $\\log_a x = {F('p', 'q')}$ бол $a^p = x^q$. Энэ нь $a$ ба $x$ ижил анхны үржигдэхүүнтэй байхыг шаардана. {gs}. Харин $a$, $x$ хоёроос {bm} хуваагдах тул ийм $p$, $q$ байхгүй.",
              f"If $\\log_a x = {F('p', 'q')}$ and $x \\ne 1$, then $a^p = x^q$. This needs $a$ and $x$ to have the same prime factors. {gs}. But compare $a$ and $x$: {be}. So these rows have no such $p$ and $q$."),
             ("Суурь ба доторх тоог анхны тоонуудын үржвэр болгож жишээрэй.", "Write the base and the number inside as products of primes and compare."),
             [f"Eq({ps[i-1][0]}**Rational({rs[i-1].p},{rs[i-1].q}), {ps[i-1][1]})" for i in good])


@E.kind("modelling", 2, [(6,), (9,), (4,)])
def _(z):
    v = Q(z) / Q("0.301")
    k = math.floor(v) + 1
    assert len(bin(10 ** z)) - 2 == k
    return P(f"Компьютер тоог зөвхөн $0$ ба $1$ цифрээр бичдэг. $k$ цифртэй тоонууд нь $2^{{k - 1}}$-ээс $2^k - 1$ хүртэл байна. Жишээ нь $4$-ээс $7$ хүртэлх тоо $3$ цифртэй. ${big(10**z)}$ тоо хэдэн ийм цифртэй вэ? $\\log 2 \\approx 0.301$ гэж аваарай.",
             f"A computer writes numbers with the digits $0$ and $1$ only. The numbers with $k$ digits run from $2^{{k - 1}}$ to $2^k - 1$. For example, the numbers from $4$ to $7$ have $3$ digits. How many such digits does ${big(10**z)}$ have? Take $\\log 2 \\approx 0.301$.",
             n(k), [w(k - 1, "off-one", f"$2^{{{k-1}}}$ нь ${big(10**z)}$-аас хэтрэхгүй. Энэ зэргээс эхлэн цифрийн тоо нэгээр илүү болно.", f"$2^{{{k-1}}}$ is not greater than ${big(10**z)}$. From that power on there is one digit more."),
                    w(z + 1, "decimal-digits", "Энэ бол аравтын бичлэг дэх цифрийн тоо.", "That is the number of digits in the usual decimal form."),
                    w(k + 1, "off-one", f"$2^{{{k}}}$ нь ${big(10**z)}$-аас аль хэдийн их.", f"$2^{{{k}}}$ is already greater than ${big(10**z)}$."),
                    w(math.floor(z * .301) + 1, "upside-down", "Харьцаа урвуу байна. $\\log 2$-т хуваах ёстой.", "The ratio is upside down. Divide by $\\log 2$.")],
             (f"$\\log_2 10^{{{z}}} = {F(z, '\\log 2')} \\approx {F(z, '0.301')} \\approx {float(v):.1f}$. Иймд $2^{{{k-1}}} < 10^{{{z}}} < 2^{{{k}}}$ бөгөөд цифрийн тоо ${k}$.",
              f"$\\log_2 10^{{{z}}} = {F(z, '\\log 2')} \\approx {F(z, '0.301')} \\approx {float(v):.1f}$. So $2^{{{k-1}}} < 10^{{{z}}} < 2^{{{k}}}$, and there are ${k}$ digits."),
             ("Тоо $2$-ын ямар хоёр зэргийн хооронд байна вэ?", "Between which two powers of $2$ does the number lie?"),
             [f"2**{k-1} <= 10**{z}", f"2**{k} > 10**{z}"])


@E.kind("modelling", 3, [(26, "1.415", 12), (62, "1.792", 12), (26, "1.415", 8)])
def _(s, ls, d):
    v = Q(d) / Q(ls)
    k = math.ceil(v)
    assert s ** (k - 1) < 10 ** d <= s ** k
    close(math.log10(s), float(ls), .0006)
    mn = "$26$ жижиг латин үсгээс" if s == 26 else "$26$ том, $26$ жижиг латин үсэг, $10$ цифрээс"
    en = "the $26$ small Latin letters" if s == 26 else "the $26$ capital and $26$ small Latin letters and the $10$ digits"
    return P(f"Нэг нууц үг зөвхөн цифрээс бүтэх бөгөөд ${d}$ тэмдэгттэй. Нөгөө нь {mn} бүтнэ. Аль алинд нь тэмдэгт давтагдаж болно. Хоёр дахь төрлийн боломжит нууц үг эхнийхээс цөөнгүй байхын тулд хамгийн цөөндөө хэдэн тэмдэгттэй байх вэ? $\\log {s} \\approx {ls}$.",
             f"One kind of password is made of digits only and has ${d}$ characters. The other kind is made of {en}. In both, characters may repeat. What is the least number of characters for which the second kind has at least as many possible passwords as the first? $\\log {s} \\approx {ls}$.",
             n(k), [w(k - 1, "off-one", f"${s}^{{{k-1}}}$ нь $10^{{{d}}}$-аас бага. Дээш тоймлоно.", f"${s}^{{{k-1}}}$ is less than $10^{{{d}}}$. Round up."),
                    w(math.ceil(d * 10 / s), "proportional", "Тэмдэгтийн тоо сонголтын тоонд урвуу пропорциональ биш. Логарифмуудыг харьцуулна.", "The length is not inversely proportional to the number of characters to choose from. Compare logarithms.") if math.ceil(d * 10 / s) not in (k, k - 1) else w(k + 2, "arith", "Хуваалтаа шалгаарай.", "Check the division."),
                    w(d, "same-length", "Сонголт олон байхад богино нууц үг хүрэлцэнэ.", "With more characters to choose from a shorter password is enough."),
                    w(math.ceil(d * float(ls)), "upside-down", "Логарифмаар үржүүлэх биш, хуваана.", f"Divide by $\\log {s}$, do not multiply.")],
             (f"Үржүүлэх дүрмээр тоонууд нь $10^{{{d}}}$ ба ${s}^k$. ${s}^k \\ge 10^{{{d}}}$ тул $k\\log {s} \\ge {d}$, $k \\ge {F(d, ls)} \\approx {float(v):.2f}$. Хамгийн бага бүхэл тоо нь ${k}$.",
              f"By the multiplication rule the numbers are $10^{{{d}}}$ and ${s}^k$. ${s}^k \\ge 10^{{{d}}}$ gives $k\\log {s} \\ge {d}$, so $k \\ge {F(d, ls)} \\approx {float(v):.2f}$. The least whole number is ${k}$."),
             ("$k$ тэмдэгттэй нууц үг хэд байхыг зэрэг хэлбэрээр бичээрэй.", "Write the number of passwords with $k$ characters as a power."),
             [f"{s}**{k-1} < 10**{d}", f"{s}**{k} >= 10**{d}"])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Илтгэгч тэгшитгэл", "Exponential equations"),
          ("Ижил суурьтай болгож чадвал илтгэгчүүдийг тэнцүүлнэ. Чадахгүй бол логарифм авна. Зэрэг үргэлж эерэг.", "If both sides can have the same base, make the exponents equal. If not, take logarithms. A power of a positive base is always positive."),
          ("Үл мэдэгдэгч нь илтгэгчид байгаа тэгшитгэл, нөхцөлийг зохиож бодох.", "Set up and solve equations and conditions with the unknown in an exponent."),
          ("Эхлээд нэг зэргийг тусгаарлаарай. Олон зэрэг байвал нэгийг нь үсгээр тэмдэглэж үзээрэй.", "First get one power alone. If there are several, try writing one of them as a letter."))


@Fp.kind("direct", 1, [(4, 4, 2, 2, 1, 10), (3, 9, 3, 2, 1, 6), (2, 8, 2, 3, 2, 8)])
def _(c, B_, p, i, j, s):
    # c equal terms B^x = p^(jx + s); c = p^e
    e = round(math.log(c, p))
    x = Q(s - e, i - j)
    assert x.q == 1 and c * B_ ** int(x) == p ** int(j * x + s)
    left = " + ".join([f"{B_}^x"] * c)
    ex = lin(j, s)
    pe = f"{p}^{{{e}}}" if e > 1 else str(p)
    return P(f"Тэгшитгэлийг бодоорой: ${left} = {p}^{{{ex}}}$.", f"Solve ${left} = {p}^{{{ex}}}$.",
             n(x), [w(Q(s, c * i - j), "add-exponents", "Нэмэгдэхүүнүүдийн илтгэгчийг нэмжээ. Тэнцүү нэмэгдэхүүнүүдийн нийлбэр бол үржвэр.", "This adds the exponents of the terms. A sum of equal terms is a product."),
                    w(Q(s, i - j), "lost-factor", f"${c}$ ширхэг нэмэгдэхүүн байгааг орхижээ.", f"This forgets that there are ${c}$ terms."),
                    w(Q(s + e, i - j), "sign", f"${f'{c} = {pe}' if e > 1 else c}$ үржүүлэгч зүүн талын илтгэгчийг ихэсгэнэ.", f"The factor ${f'{c} = {pe}' if e > 1 else c}$ makes the exponent on the left larger."),
                    w(Q(s - c, i - j), "factor-as-exponent", f"{W(c, 'acc')} илтгэгчид шууд нэмжээ. ${c} = {p}^{{{e}}}$.", f"This adds ${c}$ to the exponent. But ${c} = {p}^{{{e}}}$.")],
             (f"Зүүн тал ${c} \\cdot {B_}^x = {pe} \\cdot {p}^{{{i}x}} = {p}^{{{lin(i, e)}}}$. Иймд ${lin(i, e)} = {ex}$, $x = {x}$.",
              f"The left side is ${c} \\cdot {B_}^x = {pe} \\cdot {p}^{{{i}x}} = {p}^{{{lin(i, e)}}}$. So ${lin(i, e)} = {ex}$ and $x = {x}$."),
             (f"Зүүн талыг нэг үржвэр болгоод, ${p}$ суурьтай бичээрэй.", f"Write the left side as one product, then with base ${p}$."),
             [f"Eq({c}*{B_}**{x}, {p}**({j}*{x}+{s}))"])


@Fp.kind("figure", 3, [(2, 6, 1, 55), (3, 4, 1, 77), (2, 2, -1, 99)])
def _(b, k, sign, S_):
    y = next(v for v in range(1, 60) if v * v + sign * k * v == S_)
    neg = -S_ // y
    assert neg * neg + sign * k * neg == S_
    t = f"{b}ˣ"
    u = 4.0
    d = u * k / y
    p = {"A": (0, 0), "B": (u, 0), "C": (u, u), "D": (0, u)}
    if sign > 0:
        p |= {"E": (u + d, 0), "G": (u + d, u), "l1": (-.45, u / 2), "l2": (u / 2, -.4), "l3": (u + d / 2, -.4)}
        o = [polygon("A", "E", "G", "D", fill=True), polygon("A", "E", "G", "D"), seg("B", "C"), note("l1", t), note("l2", t), note("l3", str(k))]
        mn = f"Зурагт ${b}^x$ талтай квадратад ${k}$ ба ${b}^x$ талтай тэгш өнцөгтийг залгажээ. Нийт талбай ${S_}$."
        en = f"In the figure a rectangle with sides ${k}$ and ${b}^x$ is joined to a square with side ${b}^x$. The total area is ${S_}$."
    else:
        p |= {"E": (u - d, 0), "G": (u - d, u), "l1": (-.45, u / 2), "l2": (u / 2, u + .4), "l3": (u - d / 2, -.4)}
        o = [polygon("A", "E", "G", "D", fill=True), polygon("A", "B", "C", "D"), seg("E", "G"), note("l1", t), note("l2", t), note("l3", str(k))]
        mn = f"Зурагт ${b}^x$ талтай квадратаас ${k}$ ба ${b}^x$ талтай тэгш өнцөгтийг таслан авахад үлдсэн будсан хэсгийн талбай ${S_}$."
        en = f"In the figure a rectangle with sides ${k}$ and ${b}^x$ is cut off a square with side ${b}^x$. The shaded part that is left has area ${S_}$."
    sg_ = "+" if sign > 0 else "-"
    half = Q(k, 2)
    return P(mn + f" $x$-ийн яг утгыг ${b}$ суурьтай нэг логарифм болгож бичээрэй.", en + f" Write the exact value of $x$ as a single logarithm with base ${b}$.",
             f"${L(b, y)}$", [w(n(y), "stopped-early", f"Энэ бол ${b}^x$-ийн утга, $x$ биш.", f"That is the value of ${b}^x$, not of $x$."),
                              w(f"${L(b, abs(neg))}$", "negative-root", f"Квадрат тэгшитгэлийн ${neg}$ язгуурын тэмдгийг хаяжээ. ${b}^x$ сөрөг байж болохгүй.", f"This drops the sign of the root ${neg}$. ${b}^x$ cannot be negative."),
                              w(f"${L(y, b)}$", "swapped", "Суурь ба тоог сольжээ.", "The base and the number are swapped."),
                              w(f"${L(b, S_)}$", "wrong-area", "Бүтэн талбайг ганц зэрэгтэй тэнцүүлжээ.", "This sets the whole area equal to a single power.")],
             (f"$u = {b}^x$ гэвэл $u^2 {sg_} {k}u = {S_}$, $(u - {y})(u + {abs(neg)}) = 0$. $u > 0$ тул $u = {y}$. ${b}^x = {y}$, $x = {L(b, y)}$.",
              f"Let $u = {b}^x$. Then $u^2 {sg_} {k}u = {S_}$, so $(u - {y})(u + {abs(neg)}) = 0$. Since $u > 0$, $u = {y}$. ${b}^x = {y}$ gives $x = {L(b, y)}$."),
             (f"${b}^x$-ийг нэг үсгээр тэмдэглээд талбайн тэгшитгэл бичээрэй.", f"Use one letter for ${b}^x$ and write an equation for the area."),
             [f"Eq({y}**2 + ({sign*k})*{y}, {S_})", f"Eq(expand((x-{y})*(x+{abs(neg)})), x**2 + ({sign*k})*x - {S_})"], fig=geo_fig(p, o, height=180))


@Fp.kind("find-the-mistake", 2, [(2, 3, 5), (3, 2, 4), (5, 1, 3)])
def _(b, i, k):
    v = b ** k - b ** i
    bi = f"{b}^{{{i}}}" if i > 1 else str(b)
    return P(f"Номин ${b}^x + {bi} = {b}^{{{k}}}$ тэгшитгэлээс $x + {i} = {k}$, $x = {k-i}$ гэж олжээ. Энэ буруу. Анхны тэгшитгэлийн шийдийг ${b}$ суурьтай нэг логарифмаар бичээрэй.",
             f"From ${b}^x + {bi} = {b}^{{{k}}}$ Nomin got $x + {i} = {k}$ and $x = {k-i}$. This is wrong. Write the solution of the original equation as a single logarithm with base ${b}$.",
             f"${L(b, v)}$", [w(n(v), "stopped-early", f"Энэ бол ${b}^x$-ийн утга.", f"That is the value of ${b}^x$."),
                              w(f"${L(b, b**k + b**i)}$", "sign", "Нэмэгдэхүүнийг нөгөө талд шилжүүлэхэд хасна.", "A term moved to the other side is subtracted."),
                              w(f"${L(b, k - i)}$", "exponents-subtracted", "Илтгэгчүүдийг биш, зэргүүдийн утгыг хасна.", "Subtract the values of the powers, not the exponents."),
                              w(f"${L(b, b ** (k - i))}$", "same-mistake", "Энэ нь Номины хариутай тэнцүү. Зэргийн нийлбэрт илтгэгчүүд нэмэгдэхгүй.", "This equals Nomin's answer. Exponents are not added in a sum of powers.")],
             (f"Илтгэгчүүд үржвэрт нэмэгддэг болохоос нийлбэрт биш. ${b}^x = {b**k} - {b**i} = {v}$, $x = {L(b, v)}$.",
              f"Exponents are added in a product, not in a sum. ${b}^x = {b**k} - {b**i} = {v}$, so $x = {L(b, v)}$."),
             ("Номины шийдийг анхны тэгшитгэлд орлуулж, ямар дүрэм буруу хэрэглэснийг хараарай.", "Put Nomin's solution into the original equation and see what rule was misused."),
             [f"Eq({v} + {b}**{i}, {b}**{k})", f"Ne({b}**{k-i} + {b}**{i}, {b}**{k})"])


@Fp.kind("multi-step", 3, [(2, 3, 8, 9), (2, 3, 16, 3), (2, 5, 2, 25)])
def _(a, b, u, v):
    # (a^x - u)(b^x - v) = 0
    x1, x2 = round(math.log(u, a)), round(math.log(v, b))
    for x in (x1, x2):
        assert (a * b) ** x - v * a ** x - u * b ** x + u * v == 0
    lo, hi = sorted((x1, x2))
    ls = lambda p, q: f"${p},\\ {q}$"
    return P(f"$${a*b}^x - {v} \\cdot {a}^x$ $- {u} \\cdot {b}^x + {u*v} = 0$ тэгшитгэлийн бүх шийдийг өсөх дарааллаар бичээрэй.".replace("$$", "$"),
             f"Write all the solutions of ${a*b}^x - {v} \\cdot {a}^x$ $- {u} \\cdot {b}^x + {u*v} = 0$ in increasing order.",
             ls(lo, hi), [w(n(x1), "one-lost", f"${b}^x = {v}$ тэгшитгэл бас нэг шийд өгнө.", f"${b}^x = {v}$ gives one more solution."),
                          w(n(x2), "one-lost", f"${a}^x = {u}$ тэгшитгэл бас нэг шийд өгнө.", f"${a}^x = {u}$ gives one more solution."),
                          w(ls(*sorted((u, v))), "powers-not-exponents", "Эдгээр нь зэргүүдийн утга. $x$ нь илтгэгч.", "These are values of the powers. $x$ is the exponent."),
                          w(ls(lo, hi + 1), "off-one", *WHY["off-one"])],
             (f"${a*b}^x = {a}^x \\cdot {b}^x$ тул бүлэглэвэл ${a}^x({b}^x - {v}) - {u}({b}^x - {v}) = 0$, $({a}^x - {u})({b}^x - {v}) = 0$. ${a}^x = {u}$ үед $x = {x1}$, ${b}^x = {v}$ үед $x = {x2}$.",
              f"${a*b}^x = {a}^x \\cdot {b}^x$, so grouping gives ${a}^x({b}^x - {v}) - {u}({b}^x - {v}) = 0$, that is $({a}^x - {u})({b}^x - {v}) = 0$. ${a}^x = {u}$ gives $x = {x1}$ and ${b}^x = {v}$ gives $x = {x2}$."),
             (f"${a*b}^x$-ийг хоёр зэргийн үржвэр болгоод, бүлэглэн үржигдэхүүнд задлаарай.", f"Write ${a*b}^x$ as a product of two powers and factor by grouping."),
             [f"Eq({a*b}**{x} - {v}*{a}**{x} - {u}*{b}**{x} + {u*v}, 0)" for x in (x1, x2)])


@Fp.kind("reverse", 2, [(-2, 10, 3), (3, 6, 2), (-1, 12, 5)])
def _(p, q, b):
    # (a + p) b^x = q - a
    ok = [a for a in range(-60, 61) if (a + p) and Fraction(q - a, a + p) > 0]
    lo, hi = ok[0], ok[-1]
    assert ok == list(range(-p + 1, q))
    l = lin(1, p, "a")
    return P(f"$({l}) \\cdot {b}^x = {q} - a$ тэгшитгэл шийдтэй байх хэдэн бүхэл $a$ тоо байх вэ?", f"For how many integers $a$ does the equation $({l}) \\cdot {b}^x = {q} - a$ have a solution?",
             n(len(ok)), [w(len(ok) + 1, "end-included", f"$a = {q}$ үед ${b}^x = 0$ болно. Ийм шийд байхгүй." , f"For $a = {q}$ we would need ${b}^x = 0$. There is no such $x$."),
                          w(len(ok) + 2, "end-included", "Захын хоёр утга тохирохгүй. Зэрэг тэг болохгүй, тэгд хувааж болохгүй.", "The two end values do not work. A power is never zero, and we cannot divide by zero."),
                          w(q - 1, "one-condition", "Зөвхөн баруун талыг, эерэг $a$-д тооцжээ. Хоёр тал ижил тэмдэгтэй байх ёстой.", "This uses only the right side, for positive $a$. Both sides must have the same sign.") if q - 1 != len(ok) else w(len(ok) - 1, "off-one", "Хамгийн бага, хамгийн их утгыг хоёуланг нь тоолно.", "Count both the smallest and the largest value."),
                          w(len(ok) - 1, "off-one", "Хамгийн бага, хамгийн их утгыг хоёуланг нь тоолно.", "Count both the smallest and the largest value.")],
             (f"${b}^x = {F(f'{q} - a', l)}$. Зэрэг зөвхөн эерэг утга, гэхдээ бүх эерэг утгыг авна. Бутархай эерэг байх нөхцөл: ${-p} < a < {q}$. Хамгийн бага бүхэл тоо нь ${lo}$, хамгийн их нь ${hi}$, нийт ${len(ok)}$.",
              f"${b}^x = {F(f'{q} - a', l)}$. A power takes only positive values, and it takes all of them. The fraction is positive for ${-p} < a < {q}$. The integers run from ${lo}$ to ${hi}$, ${len(ok)}$ in all."),
             (f"${b}^x$-ийг $a$-аар илэрхийлээрэй. Тэр илэрхийлэл ямар тэмдэгтэй байх ёстой вэ?", f"Write ${b}^x$ in terms of $a$. What sign must that expression have?"),
             [f"Eq({hi} - ({lo}) + 1, {len(ok)})", f"({q}-({lo}))/(Integer({lo})+({p})) > 0", f"({q}-{hi})/(Integer({hi})+({p})) > 0"])


@Fp.kind("figure", 3, [(2, 12, 2), (3, 18, 1), (2, 28, 3)])
def _(b, c, d):
    h = Q(c * b ** d, b ** d - 1)
    assert h.q == 1
    h = int(h)
    x2 = math.log(h) / math.log(b)
    x1 = math.log(h - c) / math.log(b)
    close(x2 - x1, d)
    top = h * 1.18
    f = sketch((-2.2, x2 + .5), (-.06 * h, top), [lambda x: b ** x, lambda x: b ** x + c], blue=(1,), pts={"A": (x1, h), "B": (x2, h)}, segs=[(-2.2, h, x2 + .5, h, {})], height=190)
    return P(f"Зурагт $y = {b}^x$ (улбар шар) ба $y = {b}^x + {c}$ (цэнхэр) графикийг $y = h$ хэвтээ шулуун харгалзан $B$ ба $A$ цэгт огтолно. $AB = {d}$ бол $h$-ийг олоорой. Зураг масштабгүй.",
             f"In the figure the horizontal line $y = h$ meets the graphs of $y = {b}^x$ (orange) and $y = {b}^x + {c}$ (blue) at $B$ and $A$ respectively. $AB = {d}$. Find $h$. Not to scale.",
             n(h), [w(h - c, "stopped-early", f"Энэ бол $h - {c}$.", f"That is $h - {c}$."),
                    w(c + b ** d, "added", f"$h$ нь ${c}$ ба ${b}^{{{d}}}$-ийн нийлбэр биш. $A$ ба $B$-ийн өндөр тэнцүү гэдгээс эхлээрэй.".replace("^{1}", ""), f"$h$ is not the sum of ${c}$ and ${b}^{{{d}}}$. Start from the equal heights of $A$ and $B$.".replace("^{1}", "")),
                    w(c * b ** d, "not-divided", f"$h = {b**d}(h - {c})$ тэгшитгэлийг бодоход $h$ хоёр талд байгааг анзаараарай.", f"In $h = {b**d}(h - {c})$ the unknown $h$ is on both sides."),
                    w(h + c, "wrong-graph", "Цэнхэр график улбар шарын дээгүүр, доогуур нь биш.", "The blue graph lies above the orange one, not below it.")],
             (f"$A$-ийн $x$ координат $a$ бол ${b}^a = h - {c}$, $B$-д ${b}^{{a + {d}}} = h$. Иймд $h = {b}^{{{d}}} \\cdot (h - {c})$, ${lin(b**d - 1, 0, 'h')} = {c*b**d}$, $h = {h}$.".replace("^{1}", ""),
              f"If $a$ is the $x$-coordinate of $A$, then ${b}^a = h - {c}$, and at $B$ ${b}^{{a + {d}}} = h$. So $h = {b}^{{{d}}} \\cdot (h - {c})$, ${lin(b**d - 1, 0, 'h')} = {c*b**d}$ and $h = {h}$.".replace("^{1}", "")),
             ("$A$ ба $B$-ийн $x$ координат тус бүрд илтгэгч тэгшитгэл бичээрэй.", "Write an exponential equation for the $x$-coordinate of $A$ and one for that of $B$."),
             [f"Eq({h}, {b}**{d}*({h}-{c}))"], fig=f)


@Fp.kind("modelling", 3, [(2, 3, 2, "4.25"), (2, 5, 1, "2.5"), (5, 4, 1, "5.2")])
def _(b, d, e, top):
    u = b ** e
    x = d * e
    assert Q(top) == u + Q(1, u)
    g = lambda t: b ** (t / d) + b ** (-t / d)
    close(g(x), float(top))
    h = float(top)
    f = sketch((-1.25 * x, 1.25 * x), (-.08 * h, 1.2 * h), [lambda t: g(t) if abs(t) <= x + 1e-6 else None], segs=[(-x, 0, -x, h, {}), (x, 0, x, h, {})], height=180)
    m = lambda v: (f"${v}$ м", f"${v}$ m")
    e1, e2 = f"{b}^{{\\frac{{x}}{{{d}}}}}", f"{b}^{{-\\frac{{x}}{{{d}}}}}"
    return P(f"Ижил өндөртэй хоёр шонгийн оройд гинж өлгөжээ. Гинжний хэлбэрийг $y = {e1} + {e2}$ функцийн графикаар загварчлав. $x$ тэнхлэг газрын дагуу, $1$ нэгж нь $1$ м. Шон бүрийн өндөр ${top}$ м. Хоёр шонгийн хоорондох зайг олоорой. Зураг масштабгүй.",
             f"A chain hangs from the tops of two posts of equal height. Its shape is modelled by the graph of $y = {e1} + {e2}$. The $x$-axis runs along the ground, and $1$ unit is $1$ m. Each post is ${top}$ m high. Find the distance between the two posts. Not to scale.",
             m(2 * x), [w(m(x), "one-side", "Энэ бол $y$ тэнхлэгээс нэг шон хүртэлх зай. Нөгөө шон тэнхлэгийн нөгөө талд бий.", "That is the distance from the $y$-axis to one post. The other post is on the other side of the axis."),
                        w(m(2 * e), "divisor-forgotten", f"$\\frac{{x}}{{{d}}} = {e}$ гэдгээс $x = {e}$ гэж авчээ. {W(d, 'ins')} үржүүлэх ёстой.", f"This takes $x = {e}$ from $\\frac{{x}}{{{d}}} = {e}$. Multiply by ${d}$."),
                        w(m(2 * d * u), "power-not-exponent", f"${u}$ бол ${e1}$ зэргийн утга. Түүнийг $\\frac{{x}}{{{d}}}$ илтгэгчийн оронд авчээ.", f"${u}$ is the value of the power ${e1}$. Here it was used as the exponent $\\frac{{x}}{{{d}}}$.")],
             (f"$u = {e1}$ гэвэл ${e2} = \\frac{{1}}{{u}}$. $u + \\frac{{1}}{{u}} = {top}$ тул $u^2 - {top}u + 1 = 0$, $(u - {u})(u - {rat(Q(1, u))}) = 0$. $u = {u}$ үед $x = {x}$, $u = {rat(Q(1, u))}$ үед $x = -{x}$. Шонгуудын хоорондох зай ${x} - (-{x}) = {2*x}$ м.",
              f"Let $u = {e1}$. Then ${e2} = \\frac{{1}}{{u}}$. $u + \\frac{{1}}{{u}} = {top}$ gives $u^2 - {top}u + 1 = 0$, so $(u - {u})(u - {rat(Q(1, u))}) = 0$. $u = {u}$ gives $x = {x}$ and $u = {rat(Q(1, u))}$ gives $x = -{x}$. The posts are ${x} - (-{x}) = {2*x}$ m apart."),
             (f"Шонгийн орой дээр $y = {top}$. ${e1}$-ийг нэг үсгээр тэмдэглээрэй. Хоёр дахь зэрэг нь түүнтэй ямар холбоотой вэ?", f"At the top of a post $y = {top}$. Use one letter for ${e1}$. How is the second power related to it?"),
             [f"Eq({u} + Rational(1,{u}), Rational('{top}'))", f"Eq({b}**Rational({x},{d}), {u})"], fig=f)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Логарифм тэгшитгэл", "Logarithmic equations"),
         ("Нэг логарифм болгон хурааж, илтгэгч хэлбэрт хөрвүүлнэ. Логарифм бүрийн доторх илэрхийлэл эерэг байх ёстой.", "Condense to a single logarithm and convert to exponential form. The inside of every logarithm must be positive."),
         ("Логарифм тэгшитгэлийг бодож, шийдийг тодорхойлогдох мужаар шалгах.", "Solve logarithmic equations and check the solutions against the domain."),
         ("Олсон утга бүрийг анхны тэгшитгэлд орлуулж шалгаарай.", "Put every value you find back into the original equation."))


@G.kind("reverse", 2, [("a", 2, "x - a", "8 - x", "a < 8"), ("b", 3, "2x - a", "x + 3", "a > -6"), ("c", 5, "a - x", "x - 4", "a > 4")])
def _(i, b, l, r, ans):
    x = sp.Symbol("x")
    a = sp.Symbol("a")
    pl = lambda s: sp.sympify(s.replace("2x", "2*x"))
    sol = sp.solve(sp.Eq(pl(l), pl(r)), x)[0]
    ins = sp.expand(pl(r).subs(x, sol))
    for v in range(-20, 21):
        assert bool(ins.subs(a, v) > 0) == bool(eval(ans, {"a": v}))
    solt = {"a": "\\frac{a + 8}{2}", "b": "a + 3", "c": "\\frac{a + 4}{2}"}[i]
    inst = {"a": "\\frac{8 - a}{2}", "b": "a + 6", "c": "\\frac{a - 4}{2}"}[i]
    assert sp.simplify(sp.sympify({"a": "(a+8)/2", "b": "a+3", "c": "(a+4)/2"}[i]) - sol) == 0
    assert sp.simplify(sp.sympify({"a": "(8-a)/2", "b": "a+6", "c": "(a-4)/2"}[i]) - ins) == 0
    ws = {"a": ["a > 8", "a \\le 8", "a > -8"], "b": ["a < -6", "a \\ge -6", "a > -3"], "c": ["a < 4", "a \\ge 4", "a > -4"]}[i]
    return P(f"${L(b, f'({l})')} = {L(b, f'({r})')}$ тэгшитгэл шийдтэй байх $a$-гийн бүх утгыг тэнцэтгэл бишээр бичээрэй.",
             f"The equation ${L(b, f'({l})')} = {L(b, f'({r})')}$ has a solution. Write all possible values of $a$ as an inequality.",
             f"${ans}$", [w(f"${ws[0]}$", "sign", "Тэмдэг эсрэг байна. Нэг $a$ орлуулж шалгаарай.", "The sign is the wrong way round. Try one value of $a$."),
                          w(f"${ws[1]}$", "end-included", "Захын утгад логарифмын доторх илэрхийлэл $0$ болно.", "At the end value the inside of the logarithms is $0$."),
                          w(f"${ws[2]}$", "wrong-condition", "Нөхцөл нь $x > 0$ биш. Логарифмын доторх илэрхийлэл эерэг байх ёстой.", "The condition is not $x > 0$. The inside of the logarithm must be positive.")],
             (f"Доторх илэрхийллүүд тэнцүү: ${l} = {r}$, $x = {solt}$. Энэ үед хоёр логарифмын дотор ${inst}$ байна. ${inst} > 0$ тул ${ans}$.",
              f"The insides are equal: ${l} = {r}$, so $x = {solt}$. Then the inside of both logarithms is ${inst}$. ${inst} > 0$ gives ${ans}$."),
             ("$x$-ийг $a$-аар илэрхийлээд, логарифмын доторх илэрхийлэлд орлуулаарай.", "Write $x$ in terms of $a$ and put it into the inside of a logarithm."),
             [f"Eq(simplify(({l.replace('2x', '2*x')}) - ({r})).subs(x, {sol}), 0)"])


@G.kind("find-the-mistake", 2, [(3, 2, 40), (2, 3, 21), (5, 1, 8)])
def _(b, k, c):
    x = Q(c, b ** k - 1)
    assert x.q == 1
    return P(f"Сувд ${L(b, 'x')} + {k} = {L(b, f'(x + {c})')}$ тэгшитгэлийн зүүн талыг ${L(b, f'(x + {k})')}$ гэж хувиргаад шийдгүй гэж дүгнэжээ. Энэ буруу. Анхны тэгшитгэлийн шийдийг олоорой.",
             f"In the equation ${L(b, 'x')} + {k} = {L(b, f'(x + {c})')}$ Suvd rewrote the left side as ${L(b, f'(x + {k})')}$ and concluded that there is no solution. This is wrong. Find the solution of the original equation.",
             n(x), [w(Q(c, b * k - 1), "multiply", f"${k} = {L(b, b**k)}$, учир нь ${b}^{{{k}}} = {b**k}$. Суурийг илтгэгчээр үржүүлэхгүй.", f"${k} = {L(b, b**k)}$, because ${b}^{{{k}}} = {b**k}$. Do not multiply the base by the exponent.") if b * k != b ** k else w(Q(c, b ** k + 1), "sign", f"${b**k}x = x + {c}$ тэгшитгэлд $x$-ийг нөгөө талд шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", f"In ${b**k}x = x + {c}$ the sign of $x$ changes when it is moved to the other side."),
                    w(c - b ** k if c != b ** k else c + b ** k, "adds-insides", f"$x$-д {W(b**k, 'acc')} нэмэх биш, $x$-ийг ${b**k}$ дахин авна.", f"$x$ is multiplied by ${b**k}$, not increased by it."),
                    w(Q(c, k - 1), "factor-k", f"Зүүн талд ${k}$ бус ${b}^{{{k}}}$ үржүүлэгч гарна.", f"The factor on the left is ${b}^{{{k}}}$, not ${k}$.") if k > 1 else w(c, "stopped-early", f"${c}$ бол баруун талын логарифмын дотор $x$ дээр нэмэгдсэн тоо, шийд биш.", f"${c}$ is only the number added to $x$ inside the logarithm on the right, not the solution."),
                    w(b ** k, "stopped-early", f"Энэ бол {W(k, 'acc')} логарифм болгоход гарах доторх тоо.", f"That is the number inside when ${k}$ is written as a logarithm."), w(x + 1, "off-one", *WHY["off-one"])],
             (f"${k} = {L(b, b**k)}$ тул зүүн тал ${L(b, 'x')} + {L(b, b**k)} = {L(b, f'({b**k}x)')}$. ${b**k}x = x + {c}$, ${lin(b**k-1, 0)} = {c}$, $x = {x}$. $x > 0$ тул тохирно.",
              f"${k} = {L(b, b**k)}$, so the left side is ${L(b, 'x')} + {L(b, b**k)} = {L(b, f'({b**k}x)')}$. ${b**k}x = x + {c}$, ${lin(b**k-1, 0)} = {c}$ and $x = {x}$. It fits, because $x > 0$."),
             (f"${k}$ тоог ${b}$ суурьтай логарифм болгож бичээд, үржвэрийн чанарыг хэрэглээрэй.", f"Write the number ${k}$ as a logarithm with base ${b}$ and use the product law."),
             [f"Eq({b}**{k}*{x}, {x} + {c})", f"{x} > 0"])


@G.kind("figure", 2, [(2, 6, 1), (3, 10, 1), (2, 9, 2)])
def _(b, s, k):
    x = Q(s, b ** k - 1)
    assert x.q == 1
    x = int(x)
    close(lg(b)(x), lg(b, 1, s, -k)(x))
    f = sketch((-1.2, x * 1.9), (-1.6, lg(b)(x) * 1.45), [lg(b), lg(b, 1, s, -k)], blue=(1,), pts={"P": (x, lg(b)(x))}, height=180)
    return P(f"Зурагт $y = {L(b, 'x')}$ (улбар шар) ба $y = {L(b, f'(x + {s})')} - {k}$ (цэнхэр) функцийн графикууд $P$ цэгт огтлолцоно. $P$ цэгийн яг координатыг $(x,\\ y)$ хосоор бичээрэй. Зураг масштабгүй.",
             f"In the figure the graphs of $y = {L(b, 'x')}$ (orange) and $y = {L(b, f'(x + {s})')} - {k}$ (blue) meet at $P$. Write the exact coordinates of $P$ as a pair $(x,\\ y)$. Not to scale.",
             f"$({x},\\ {L(b, x)})$", [w(f"$({b**k},\\ {k})$", "guess", "Энэ цэг эхний график дээр байгаа ч хоёр дахь дээр байхгүй.", "This point is on the first graph but not on the second."),
                                       w(f"$({x},\\ {L(b, x+s)})$", "shift-forgotten", f"$y$ координатаас {W(k, 'acc')} хасахаа мартжээ.", f"The ${k}$ has not been taken away from the $y$-coordinate."),
                                       w(f"$({L(b, x)},\\ {x})$", "swapped", "Координатуудыг сольжээ.", "The coordinates are swapped."),
                                       w(f"$({s-k},\\ {L(b, s-k)})$", "log-of-difference", f"{W(k, 'acc')} логарифмын дотор шууд хасжээ.", f"This subtracts ${k}$ inside the logarithm.")],
             (f"${L(b, 'x')} + {k} = {L(b, f'(x + {s})')}$ гэдэг нь ${L(b, f'({b**k}x)')} = {L(b, f'(x + {s})')}$. ${b**k}x = x + {s}$, $x = {x}$, $y = {L(b, x)}$.",
              f"${L(b, 'x')} + {k} = {L(b, f'(x + {s})')}$ means ${L(b, f'({b**k}x)')} = {L(b, f'(x + {s})')}$. ${b**k}x = x + {s}$ gives $x = {x}$ and $y = {L(b, x)}$."),
             ("Хоёр томьёог тэнцүүлээд бүх логарифмыг нэг талд хураагаарай.", "Set the two formulas equal and condense the logarithms."),
             [f"Eq(Rational({x}+{s}, {b}**{k}), {x})"], fig=f)


@G.kind("multi-step", 2, [(2, 3, 3), (2, 5, 3), (3, 4, 2)])
def _(a, b, k):
    N = (a * b) ** k
    x, y = a ** k, b ** k
    root = math.isqrt(N)
    fac = [(d, N // d) for d in range(2, root + 1) if N % d == 0]
    alt = next((p for p in fac if p != (x, y) and p[::-1] != (x, y)))
    return P(f"$\\log_{{{a}}} x = \\log_{{{b}}} y$ ба $xy = {big(N)}$ бол $(x,\\ y)$ хосыг олоорой.", f"$\\log_{{{a}}} x = \\log_{{{b}}} y$ and $xy = {big(N)}$. Find the pair $(x,\\ y)$.",
             f"$({x},\\ {y})$", [w(f"$({y},\\ {x})$", "swapped", f"$x$ нь {W(a, 'gen')} зэрэг, $y$ нь {W(b, 'gen')} зэрэг байх ёстой.", f"$x$ must be a power of ${a}$ and $y$ a power of ${b}$."),
                                 w(f"$({a*k},\\ {b*k})$", "multiply", "Суурийг илтгэгчээр үржүүлжээ. Зэрэгт дэвшүүлнэ.", "This multiplies the base by the exponent. Raise it to the power."),
                                 w(f"$({alt[0]},\\ {alt[1]})$", "one-condition", "Үржвэр нь таарах ч логарифмууд тэнцүү биш.", "The product fits, but the logarithms are not equal."),
                                 w(f"$({a},\\ {b})$", "exponent-one", "Илтгэгчийг олоогүй байна.", "The exponent has not been found.")],
             (f"Тэнцүү логарифмыг $t$ гэвэл $x = {a}^t$, $y = {b}^t$. $xy = {a*b}^t = {big(N)} = {a*b}^{{{k}}}$ тул $t = {k}$, $x = {x}$, $y = {y}$.",
              f"Call the equal logarithms $t$. Then $x = {a}^t$ and $y = {b}^t$. $xy = {a*b}^t = {big(N)} = {a*b}^{{{k}}}$ gives $t = {k}$, $x = {x}$ and $y = {y}$."),
             ("Хоёр логарифмын ижил утгыг нэг үсгээр тэмдэглэж, $x$, $y$-ийг зэрэг болгоорой.", "Use one letter for the common value of the logarithms and write $x$ and $y$ as powers."),
             [f"Eq({a}**{k}*{b}**{k}, {N})", f"Eq({x}*{y}, {N})"])


@G.kind("figure", 3, [(2, 3, 4), (3, 1, 2), (2, 1, 5)])
def _(b, u, v):
    Pm, S_ = 2 * (u + v), u * v
    x, y = b ** u, b ** v
    s = 6 / v
    hh = max(u * s, 1.5)
    p = {"A": (0, 0), "B": (6, 0), "C": (6, hh), "D": (0, hh), "l1": (3, -.45), "l2": (-.95, hh / 2)}
    f = geo_fig(p, [polygon("A", "B", "C", "D", fill=True), polygon("A", "B", "C", "D"), note("l1", lt(b, "q")), note("l2", lt(b, "p"))], height=140)
    return P(f"Зурагт талууд нь ${L(b, 'p')}$ ба ${L(b, 'q')}$ урттай тэгш өнцөгтийг өгчээ. Периметр нь ${Pm}$, талбай нь ${S_}$ бол $p + q$ нийлбэрийг олоорой. Зураг масштабгүй.",
             f"The figure shows a rectangle with sides ${L(b, 'p')}$ and ${L(b, 'q')}$. Its perimeter is ${Pm}$ and its area is ${S_}$. Find $p + q$. Not to scale.",
             n(x + y), [w(u + v, "logs-not-numbers", "Энэ бол талуудын нийлбэр. $p$, $q$ нь логарифмын доторх тоонууд.", "That is the sum of the sides. $p$ and $q$ are the numbers inside the logarithms."),
                        w(b ** (u + v), "product", "Энэ бол $pq$. Талуудын нийлбэр нь үржвэрийн логарифм.", "That is $pq$. The sum of the sides is the logarithm of the product."),
                        w(b * (u + v), "multiply", "Суурийг талын уртаар үржүүлэх биш, зэрэгт дэвшүүлнэ.", "Raise the base to the length of the side, do not multiply.") if b * (u + v) != x + y else w(x + y + b, "arith", "Зэргүүдийг дахин бодоорой.", "Work out the powers again."),
                        w(b ** (2 * (u + v)) if b ** (2 * (u + v)) < 10000 else y - x, "whole-perimeter", "Периметр нь хоёр талын нийлбэрээс хоёр дахин их.", "The perimeter is twice the sum of two sides."), w(y - x, "difference", "Энэ бол ялгавар.", "That is the difference.")],
             (f"Талуудын нийлбэр ${Pm} : 2 = {u+v}$, үржвэр ${S_}$. Иймд талууд нь $t^2 - {u+v}t + {S_} = 0$ тэгшитгэлийн язгуур: ${u}$ ба ${v}$. $p$, $q$ нь ${b}^{{{u}}} = {x}$ ба ${b}^{{{v}}} = {y}$ (аль нэг дарааллаар). Нийлбэр нь ${x+y}$.",
              f"The sides add to ${Pm} : 2 = {u+v}$ and have product ${S_}$. So they are the roots of $t^2 - {u+v}t + {S_} = 0$: ${u}$ and ${v}$. $p$ and $q$ are ${b}^{{{u}}} = {x}$ and ${b}^{{{v}}} = {y}$ in some order. Their sum is ${x+y}$."),
             ("Эхлээд талуудын уртыг олоорой. Дараа нь логарифмаас тоо руу шилжээрэй.", "Find the lengths of the sides first. Then go from the logarithms to the numbers."),
             [f"Eq(2*({u}+{v}), {Pm})", f"Eq({u}*{v}, {S_})", f"Eq({b}**{u} + {b}**{v}, {x+y})"], fig=f)


WORK = [
    (("$\\log_3 x + \\log_3 (x - 6) = 3$", ["$\\log_3 (x(x - 6)) = 3$", "$x^2 - 6x = 27$", "$(x - 9)(x + 3) = 0$", "$x = 9$, $x = -3$"], 4),
     "$x = -3$ үед $\\log_3 (-3)$ гарах тул энэ язгуурыг хасах ёстой. Тэгшитгэлийн шийд нь $x = 9$.", "$x = -3$ would need $\\log_3 (-3)$, so this root must be rejected. The solution is $x = 9$."),
    (("$\\log_2 (x + 6) - \\log_2 x = 2$", ["$\\log_2 \\frac{x + 6}{x} = 2$", "$\\frac{x + 6}{x} = 2^2$", "$x + 6 = 4$", "$x = -2$, шийдгүй|$x = -2$, no solution"], 3),
     "Хоёр талыг $x$-ээр үржүүлэхэд баруун талд $4x$ гарна. $x + 6 = 4x$, $x = 2$.", "Multiplying both sides by $x$ gives $4x$ on the right. $x + 6 = 4x$ and $x = 2$."),
    (("$2\\log_5 x = \\log_5 (3x + 10)$", ["$\\log_5 (2x) = \\log_5 (3x + 10)$", "$2x = 3x + 10$", "$x = -10$", "$x < 0$, шийдгүй|$x < 0$, no solution"], 1),
     "$2\\log_5 x = \\log_5 x^2$. $x^2 = 3x + 10$, $(x - 5)(x + 2) = 0$, шийд нь $x = 5$.", "$2\\log_5 x = \\log_5 x^2$. $x^2 = 3x + 10$, $(x - 5)(x + 2) = 0$, and the solution is $x = 5$."),
]


@G.kind("find-the-mistake", 3, [(0,), (1,), (2,)])
def _(i):
    (eq, lines, bad), wm, we = WORK[i]
    side = lambda s, k: s.split("|")[k] if "|" in s else s
    tb = lambda h, k: table(h, [(f"${j+1}$", side(s, k)) for j, s in enumerate(lines)])
    ck = [["Eq(9*(9-6), 3**3)", "Eq((-3)*(-3-6), 27)", "-3 < 0"], ["Eq(Rational(2+6, 2), 2**2)", "Ne(Rational(-2+6, -2), 4)"], ["Eq(5**2, 3*5+10)", "Eq((-2)**2, 3*(-2)+10)"]][i]
    return P(f"Хүснэгтэд {eq} тэгшитгэлийн бодолтыг мөр мөрөөр бичжээ. Анхны алдаа гарсан мөрийн дугаарыг бичээрэй.{tb(('Мөр', 'Бодолт'), 0)}",
             f"The table shows a solution of {eq}, line by line. Write the number of the line with the first mistake.{tb(('Line', 'Working'), 1)}",
             f"${bad}$", [(f"${j}$", "line-ok" if j < bad else "line-after") for j in range(1, 5) if j != bad],
             (f"Алдаа ${bad}$-р мөрд гарсан. {wm}", f"The mistake is in line ${bad}$. {we}"),
             ("Мөр бүр өмнөхөөсөө гарч байгаа эсэхийг, эцэст нь тодорхойлогдох мужийг шалгаарай.", "Check that every line follows from the one before, and check the domain at the end."), ck)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Өсөлт, бууралт ба их тоо", "Growth, decay and large numbers"),
         ("Илтгэгч өсөлтөд хэмжээ үржигдэхэд хугацаа нэмэгдэнэ. Үүнийг логарифм илэрхийлдэг.", "In exponential growth the times add when the amounts multiply. That is what a logarithm says."),
         ("Өсөлт, бууралтын хугацаа ба маш их тооны хэмжээг логарифмаар тооцоолох.", "Work out times of growth and decay, and the size of very large numbers, with logarithms."),
         ("Хугацаа эсвэл илтгэгчийг тусгаарлаж, үржүүлэгч бүрийг тусад нь тооцоорой.", "Get the time or the exponent alone and deal with each factor separately."))


@H.kind("multi-step", 2, [(5, 8, 12, 2, 1), (10, 16, Q(3, 2), -1, 1), (12, 19, 18, 1, 2)])
def _(t2, t3, f, i, j):
    close(t3 / t2, math.log2(3), .02)
    assert Q(2) ** i * Q(3) ** j == f
    T = i * t2 + j * t3
    dec = {12: "12 = 2 \\cdot 2 \\cdot 3", Q(3, 2): "\\frac{3}{2} = 3 : 2", 18: "18 = 2 \\cdot 3 \\cdot 3"}[f]
    calc = {12: f"{t2} + {t2} + {t3}", Q(3, 2): f"{t3} - {t2}", 18: f"{t2} + {t3} + {t3}"}[f]
    h = lambda v: (f"${rat(v)}$ цаг", f"${rat(v)}$ hours")
    lin_ = {12: Q(12, 2) * t2, Q(3, 2): Q(3, 4) * t2, 18: 9 * t2}[f]
    mul_ = {12: t2 * t2 * t3, Q(3, 2): Q(t3, t2), 18: t2 * t3 * t3}[f]
    oth = {12: t2 + t3, Q(3, 2): t2 + t3, 18: t2 + t3}[f]
    return P(f"Нянгийн тоо илтгэгч хуулиар өснө. Тоо нь ${t2}$ цагийн дотор $2$ дахин, ${t3}$ цагийн дотор $3$ дахин өсдөг. Тоо нь ${rat(f)}$ дахин өсөхөд хэдэн цаг хэрэгтэй вэ?",
             f"The number of bacteria grows exponentially. It becomes $2$ times as large in ${t2}$ hours and $3$ times as large in ${t3}$ hours. How many hours does it take to become ${rat(f)}$ times as large?",
             h(T), [w(h(lin_), "proportional", "Хугацаа үржүүлэгчид пропорциональ гэж үзжээ. Үржүүлэгчүүд үржигдэхэд хугацаанууд нэмэгдэнэ.", "This takes the time to be proportional to the factor. When factors multiply, the times add."),
                    w(h(mul_), "multiplied-times", "Хугацаануудыг үржүүлж, хувааж болохгүй. Тэдгээрийг нэмж, хасна.", "Times are not multiplied or divided here. They are added and subtracted."),
                    w(h(oth), "wrong-factor", "Энэ хугацаанд тоо $6$ дахин өснө.", "In this time the number becomes $6$ times as large."),
                    w(h(T + t2), "one-too-many", f"Нэг удаа илүү хоёр дахин өсгөжээ. ${dec}$ гэж задлаарай.", f"This doubles once too often. Use ${dec}$.")],
             (f"${dec}$. Үржүүлэгч бүрд өөрийн хугацаа хэрэгтэй: ${calc} = {T}$ цаг. Энэ нь логарифмын чанартай адил.",
              f"${dec}$. Every factor takes its own time: ${calc} = {T}$ hours. This is the law of logarithms at work."),
             (f"${rat(f)}$ тоог $2$ ба $3$-аар үржих, хуваах үйлдлээр гаргаарай.", f"Build ${rat(f)}$ from $2$ and $3$ by multiplying and dividing."),
             [f"Eq(Rational(2)**({i})*Rational(3)**({j}), Rational({Q(f).p},{Q(f).q}))", f"Eq(({i})*{t2} + ({j})*{t3}, {T})"])


@H.kind("figure", 3, [(100, 8, 11, 800), (100, 13, 18, 25), (50, 6, 10, 400)])
def _(D_, t1, t2, X):
    hl = t2 - t1
    k = round(math.log2(X / D_))
    assert D_ * 2 ** k == X or Q(D_) * Q(2) ** k == X
    T = t1 + k * hl
    assert T > 0, "the dose never reaches the level"
    mlevel = D_ * .5 ** (t1 / hl)
    f = sketch((-.6, t2 * 1.25), (-.12 * D_, 2.15 * D_), [lambda t: D_ * .5 ** (t / hl) if t >= 0 else None, lambda t: 2 * D_ * .5 ** (t / hl) if t >= 0 else None], blue=(1,),
               segs=[(0, mlevel, t2 * 1.2, mlevel, {"dashed": True})], texts=[(-.07 * t2, D_, str(D_)), (-.07 * t2, 2 * D_, str(2 * D_)), (t1, -.17 * D_, str(t1)), (t2, -.17 * D_, str(t2))],
               names=("t", "y"), height=200)
    h = lambda v: (f"${rat(v)}$ цаг", f"${rat(v)}$ hours")
    big_ = X > D_
    return P(f"Бие дэх эм илтгэгч хуулиар багасна. Эмийн хэмжээ зургийн тасархай шулуунаас дээгүүр байх хугацаанд эм үйлчилнэ. ${D_}$ мг тун (улбар шар) ${t1}$ цаг, ${2*D_}$ мг тун (цэнхэр) ${t2}$ цаг үйлчилдэг. ${X}$ мг тун хэдэн цаг үйлчлэх вэ?",
             f"The amount of a medicine in the body falls exponentially. The medicine works as long as the amount is above the dashed line in the figure. A dose of ${D_}$ mg (orange) works for ${t1}$ hours and a dose of ${2*D_}$ mg (blue) for ${t2}$ hours. For how many hours does a dose of ${X}$ mg work?",
             h(T), [w(h(Q(t1 * X, D_)), "proportional", "Үйлчлэх хугацаа тунд пропорциональ биш. Тунг хоёр дахин ихэсгэхэд хугацаа ердөө нэг хагас задралын хугацаагаар уртасна.", "The time is not proportional to the dose. Doubling the dose adds just one half-life."),
                    w(h(T + hl), "one-step", "Хоёр дахин өөрчлөх алхмын тоог шалгаарай.", "Check the number of doublings or halvings."),
                    w(h(T + (-hl if big_ else 2 * hl)), "one-step", "Хоёр дахин өөрчлөх алхмын тоог шалгаарай.", "Check the number of doublings or halvings."),
                    w(h(hl), "stopped-early", "Энэ бол хагас задралын хугацаа.", "That is the half-life.")],
             (f"Тунг $2$ дахин ихэсгэхэд хугацаа ${t2} - {t1} = {hl}$ цагаар уртасжээ. Энэ бол хагас задралын хугацаа. ${X} = {D_} \\cdot 2^{{{k}}}$ тул хугацаа ${t1} {'+' if k > 0 else '-'} {abs(k)} \\cdot {hl} = {T}$ цаг.",
              f"Doubling the dose makes the time ${t2} - {t1} = {hl}$ hours longer. That is the half-life. ${X} = {D_} \\cdot 2^{{{k}}}$, so the time is ${t1} {'+' if k > 0 else '-'} {abs(k)} \\cdot {hl} = {T}$ hours."),
             (f"${2*D_}$ мг тун ${D_}$ мг болтол хэдэн цаг өнгөрөх вэ?", f"How many hours does it take a dose of ${2*D_}$ mg to fall to ${D_}$ mg?"),
             [f"Eq({D_}*Rational(2)**({k}), {X})", f"Eq({t1} + ({k})*({t2}-{t1}), {T})"], fig=f)


@H.kind("modelling", 3, [(6, 12, "цаг", "hours"), (8, 56, "хоног", "days"), (7, 42, "хоног", "days")])
def _(a, b, um, ue):
    T = Q(a * b, a + b)
    assert T.q == 1
    N = a * b // math.gcd(a, b)
    h = lambda v: (f"${rat(v)}$ {um}", f"${rat(v)}$ {ue}")
    na, nb = N // a, N // b
    return P(f"Эмнэлэгт хэрэглэдэг цацраг идэвхт бодисын хагас задралын хугацаа ${a}$ {um}. Үүнээс гадна бие уг бодисыг гадагшлуулдаг. Задрал байгаагүй бол бие дэх хэмжээ нь ${b}$ {um} тутамд $2$ дахин багасах байсан. Хоёр үйл явц зэрэг явагдахад бие дэх идэвхт бодис хэдэн {um} тутамд $2$ дахин багасах вэ?",
             f"A radioactive substance used in hospitals has a half-life of ${a}$ {ue}. The body also gets rid of the substance: without any decay the amount in the body would become $2$ times smaller every ${b}$ {ue}. When both happen at once, how many {ue} does it take the active substance in the body to become $2$ times smaller?",
             h(T), [w(h(Q(a + b, 2)), "average", "Хоёр хугацааны дундаж биш. Хоёр үйл явц хамт явбал бодис илүү хурдан багасна.", "It is not the mean of the two times. With both at work the substance falls faster than with either alone."),
                    w(h(a + b), "added-times", "Хугацаануудыг нэмжээ. Хамт явахад хугацаа богиносно.", "This adds the times. Together they make the time shorter."),
                    w(h(b - a), "subtracted", "Хугацаануудыг хасах биш, илтгэгчүүдийг нэмнэ.", "Do not subtract the times. Add the exponents.") if b - a != T else w(h(T + 1), "arith", "Бутархайнуудыг нэмсэн тооцоогоо шалгаарай.", "Check how you added the fractions."),
                    w(h(Q(a, 2)), "halved-once", "Хоёр дахь хугацааг ашиглаагүй байна.", "The second time has not been used.")],
             (f"$t$ {um}ийн дараа үлдэх хэсэг $\\left(\\frac{{1}}{{2}}\\right)^{{\\frac{{t}}{{{a}}}}} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{{\\frac{{t}}{{{b}}}}}$. Энэ нь $\\frac{{1}}{{2}}$ байхад $\\frac{{t}}{{{a}}} + \\frac{{t}}{{{b}}} = 1$. ${lin(na + nb, 0, 't')} = {N}$, $t = {T}$ {um}.",
              f"After $t$ {ue} the part left is $\\left(\\frac{{1}}{{2}}\\right)^{{\\frac{{t}}{{{a}}}}} \\cdot \\left(\\frac{{1}}{{2}}\\right)^{{\\frac{{t}}{{{b}}}}}$. This is $\\frac{{1}}{{2}}$ when $\\frac{{t}}{{{a}}} + \\frac{{t}}{{{b}}} = 1$. ${lin(na + nb, 0, 't')} = {N}$ and $t = {T}$ {ue}."),
             (f"$t$ {um}ийн дараа хоёр үйл явц тус бүрээс үлдэх хэсгийг бичиж үржүүлээрэй.", f"Write the part left after $t$ {ue} by each process and multiply them."),
             [f"Eq(Rational({T},{a}) + Rational({T},{b}), 1)"])


@H.kind("figure", 2, [(2, 5, "2.32"), (3, 3, "1.585"), (4, 6, "2.58")])
def _(T, r, lr):
    close(math.log2(r), float(lr), .006)
    v = Q(lr) * T
    a = f"{float(v):.1f}"
    close(T * math.log2(r), float(a), .06)
    u = lambda s: (f"${s}$ цаг", f"${s}$ hours")
    f = sketch((-.5, 9), (-.5, 9), [lambda t: 2.4 * 2 ** (t / 4) if t >= 0 else None, lambda t: .8 * 2 ** (t / 4) if t >= 0 else None], blue=(1,), names=("t", "N"), height=180,
               texts=[(6.6, 8.7, "A"), (9.3, 3.9, "B")])
    return P(f"$A$ ба $B$ өсгөвөр дэх эсийн тоо хоёулаа ${T}$ цаг тутамд хоёр дахин өснө. Дурын агшинд $A$ дахь эсийн тоо $B$ дахиас ${r}$ дахин их. $B$ өсгөвөр $A$-ийн одоо байгаа тоонд хэдэн цагийн дараа хүрэх вэ? $\\log_2 {r} \\approx {lr}$ гэж аваад аравны орон хүртэл тоймлоорой. Зураг масштабгүй.",
             f"The numbers of cells in the cultures $A$ and $B$ both double every ${T}$ hours. At every moment there are ${r}$ times as many cells in $A$ as in $B$. After how many hours does $B$ reach the number that $A$ has now? Take $\\log_2 {r} \\approx {lr}$ and give one decimal place. The figure is not to scale.",
             u(a), [w(u(f"{float(lr):.1f}"), "doublings-not-hours", f"Энэ бол хоёр дахин өсөх алхмын тоо. Алхам бүр ${T}$ цаг.", f"That is the number of doublings. Each takes ${T}$ hours."),
                    w(u(f"{float(Q(r * T, 2)):g}"), "linear", f"Хугацаа харьцаанд пропорциональ биш. $2$-ын ямар зэрэг ${r}$ болох вэ?", f"The time is not proportional to the ratio. Which power of $2$ is ${r}$?"),
                    w(u(f"{r*T}"), "multiply", f"{W(r, 'acc')} хугацаагаар үржүүлжээ. ${r}$ дахин өсөхөд $\\log_2 {r}$ алхам хэрэгтэй.", f"This multiplies ${r}$ by the time. Growing ${r}$ times takes $\\log_2 {r}$ doublings."),
                    w(u(f"{float(Q(lr)/T):.1f}"), "divide", "Алхмын тоог нэг алхмын хугацаагаар үржүүлнэ.", "Multiply the number of doublings by the time of one doubling.")],
             (f"$B$ нь ${r}$ дахин өсөх ёстой: $2^{{\\frac{{t}}{{{T}}}}} = {r}$. $\\frac{{t}}{{{T}}} = \\log_2 {r}$, $t = {T}\\log_2 {r} \\approx {T} \\cdot {lr} = {float(v):g} \\approx {a}$ цаг. Хоцрох хугацаа эхний тооноос хамаарахгүй.",
              f"$B$ must become ${r}$ times as large: $2^{{\\frac{{t}}{{{T}}}}} = {r}$. $\\frac{{t}}{{{T}}} = \\log_2 {r}$, so $t = {T}\\log_2 {r} \\approx {T} \\cdot {lr} = {float(v):g} \\approx {a}$ hours. The delay does not depend on the starting numbers."),
             ("$B$ одоогийнхоосоо хэд дахин өсөх ёстой вэ?", "How many times as large as now must $B$ become?"),
             [f"Abs({T}*Rational('{lr}') - Rational('{a}')) <= Rational(1,20)", f"Abs(2**Rational('{lr}') - {r}) < Rational(1,20)"], fig=f)


@H.kind("compare", 3, [(2, 5000, "0.30", "0.30103"), (3, 2000, "0.48", "0.47712"), (2, 3000, "0.30", "0.30103")])
def _(b, e, r1, r2):
    d1, d2 = math.floor(Q(r1) * e) + 1, math.floor(Q(r2) * e) + 1
    assert len(str(b ** e)) == d2
    v1, v2 = Q(r1) * e, Q(r2) * e
    diff = abs(d2 - d1)
    dd = lambda q: f"{float(q):g}"
    raw = round(abs(float(Q(r1) - Q(r2))) * 1e5)
    return P(f"Бат ${b}^{{{e}}}$ хэдэн цифртэйг $\\log {b} \\approx {r1}$ гэж аваад, Дулмаа $\\log {b} \\approx {r2}$ гэж аваад олжээ. Хоёр хариу хэдээр зөрөх вэ?",
             f"Bat finds the number of digits of ${b}^{{{e}}}$ with $\\log {b} \\approx {r1}$, and Dulmaa with $\\log {b} \\approx {r2}$. By how much do their two answers differ?",
             n(diff), [w(0, "rounding-harmless", "Жижиг зөрүү илтгэгчээр үржигдэж томорно.", "The small error is multiplied by the exponent."),
                       w(diff + 1, "off-one", "Цифрийн тоо нь логарифмын бүхэл хэсгээс нэгээр их. Хоёр тоог тус тусад нь олоорой.", "The number of digits is one more than the whole part of the logarithm. Find the two numbers separately."),
                       w(diff - 1 if diff > 1 else diff + 2, "off-one", "Цифрийн тоо нь логарифмын бүхэл хэсгээс нэгээр их. Хоёр тоог тус тусад нь олоорой.", "The number of digits is one more than the whole part of the logarithm. Find the two numbers separately."),
                       w(raw, "exponent-ignored", f"Энэ нь зөвхөн $\\log {b}$-ийн хоёр утгын сүүлийн орны зөрүү. {W(e, 'ins')} үржүүлээгүй байна.", f"That is only the difference in the last places of the two values of $\\log {b}$. It has not been multiplied by ${e}$.")],
             (f"Бат: ${e} \\cdot {r1} = {dd(v1)}$ тул ${d1}$ цифр. Дулмаа: ${e} \\cdot {r2} = {dd(v2)}$ тул ${d2}$ цифр. Зөрүү нь ${diff}$.",
              f"Bat: ${e} \\cdot {r1} = {dd(v1)}$, so ${d1}$ digits. Dulmaa: ${e} \\cdot {r2} = {dd(v2)}$, so ${d2}$ digits. The difference is ${diff}$."),
             ("Натурал тооны цифрийн тоо түүний аравтын логарифмтай ямар холбоотой вэ?", "How is the number of digits of a whole number tied to its logarithm with base ten?"),
             [f"Eq(Abs(floor({e}*Rational('{r1}')) - floor({e}*Rational('{r2}'))), {diff})", f"10**{d2-1} <= {b}**{e}", f"10**{d2} > {b}**{e}"])


L4 = {2: "0.3010", 3: "0.4771", 4: "0.6021", 5: "0.6990", 6: "0.7782", 7: "0.8451", 8: "0.9031", 9: "0.9542"}


@H.kind("figure", 3, [(3, 25), (2, 35), (7, 15)])
def _(b, e):
    v = Q(L4[b]) * e
    fr = v - math.floor(v)
    d = max([1] + [k for k in L4 if Q(L4[k]) <= fr])
    assert str(b ** e)[0] == str(d)
    for k, s in L4.items():
        close(math.log10(k), float(s), .0001)
        assert abs(fr - Q(s)) > Q(e, 20000)
    tb = lambda: table(("$x$", "$\\log x$"), [(f"${k}$", f"${s}$") for k, s in L4.items()])
    fs, vs = f"{float(fr):.4f}", f"{float(v):.4f}"
    return P(f"${b}^{{{e}}}$ тооны хамгийн эхний (зүүн захын) цифрийг хүснэгт ашиглан олоорой.{tb()}", f"Use the table to find the first digit, on the far left, of ${b}^{{{e}}}$.{tb()}",
             n(d), [w(int(str(float(fr))[2]) if int(str(float(fr))[2]) != d else d + 1, "decimal-digit", "Логарифмын таслалын дараах цифр биш. Бутархай хэсгийг хүснэгтийн логарифмуудтай жишнэ.", "It is not the digit after the decimal point of the logarithm. Compare the fractional part with the logarithms in the table."),
                    w((b ** e) % 10, "last-digit", "Энэ бол сүүлийн цифр.", "That is the last digit."),
                    w(d + 1 if d < 9 else 1, "rounded-up", "Бутархай хэсэг дараагийн цифрийн логарифмд хүрэхгүй байна.", "The fractional part does not reach the logarithm of the next digit."),
                    w(int(str(math.floor(v))[0]), "whole-part", "Энэ нь логарифмын бүхэл хэсгээс авсан цифр. Бүхэл хэсэг зөвхөн цифрийн тоог заана.", "This digit comes from the whole part of the logarithm, which only tells how many digits there are."), w(d - 1 if d > 1 else 9, "off-one", "Хүснэгтийн зэргэлдээ хоёр мөрийг дахин жишээрэй.", "Compare the two neighbouring rows of the table again.")],
             (f"$\\log {b}^{{{e}}} = {e} \\cdot {L4[b]} = {vs}$. Иймд ${b}^{{{e}}} \\approx 10^{{{fs}}} \\cdot 10^{{{math.floor(v)}}}$. Хүснэгтээс $\\log {d} < {fs} < {'\\log ' + str(d+1) if d < 9 else '1'}$ тул $10^{{{fs}}}$ нь ${d}$ ба {W(d+1, 'gen')} хооронд. Эхний цифр ${d}$.",
              f"$\\log {b}^{{{e}}} = {e} \\cdot {L4[b]} = {vs}$. So ${b}^{{{e}}} \\approx 10^{{{fs}}} \\cdot 10^{{{math.floor(v)}}}$. From the table $\\log {d} < {fs} < {'\\log ' + str(d+1) if d < 9 else '1'}$, so $10^{{{fs}}}$ is between ${d}$ and ${d+1}$. The first digit is ${d}$."),
             ("Логарифмыг бүхэл ба бутархай хэсэгт хуваагаарай. $10$-ын бүхэл зэрэг эхний цифрт нөлөөлөхгүй.", "Split the logarithm into its whole and fractional parts. A whole power of $10$ does not change the first digit."),
             [f"Eq(floor(Rational({b}**{e}, 10**{math.floor(v)})), {d})"])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Санаагаа өөрөө олох бодлогууд. Эхлээд логарифмыг шинэ хувьсагч гэж хараад үзээрэй.", "Problems where you find the idea yourself. Try to see the logarithms as new variables."),
          ("Логарифмыг геометр, тоон чанар, тооллоготой хослуулж шинэ нөхцөлд хэрэглэх.", "Combine logarithms with geometry, whole numbers and counting in new situations."),
          ("Бага тоон дээр туршиж, дараа нь ерөнхий шалтгааныг олоорой.", "Try small numbers first, then look for the general reason."))


@X_.kind("multi-step", 4, [(2, 8), (2, 18), (3, 8)])
def _(b, r):
    s = math.isqrt(2 * r)
    assert s * s == 2 * r
    close(max(math.sqrt(r) * (math.cos(t / 500) + math.sin(t / 500)) for t in range(3142)), s, 1e-4)
    M, m0 = b ** s, b ** (s // 2)
    return P(f"$x$, $y$ эерэг тоонууд $({L(b, 'x')})^2 + ({L(b, 'y')})^2 = {r}$ нөхцөлийг хангана. $xy$ үржвэрийн хамгийн их утгыг олоорой.",
             f"The positive numbers $x$ and $y$ satisfy $({L(b, 'x')})^2 + ({L(b, 'y')})^2 = {r}$. Find the greatest value of the product $xy$.",
             n(M), [w(s, "log-not-number", f"Энэ бол ${L(b, 'x')} + {L(b, 'y')}$ нийлбэрийн хамгийн их утга.", f"That is the greatest value of the sum ${L(b, 'x')} + {L(b, 'y')}$."),
                    w(n(big(b ** r)), "sum-of-squares", "Квадратуудын нийлбэрийг нийлбэрийн оронд авчээ.", "This uses the sum of the squares in place of the sum."),
                    w(m0, "one-factor", "Энэ бол $x$ ба $y$ тус бүрийн утга.", "That is the value of $x$ and of $y$."),
                    w(b ** (s + 1), "off-one", *WHY["off-one"])],
             (f"$u = {L(b, 'x')}$, $v = {L(b, 'y')}$ гэвэл $u^2 + v^2 = {r}$, ${L(b, '(xy)')} = u + v$. $(u + v)^2 = 2(u^2 + v^2) - (u - v)^2 \\le {2*r}$ тул $u + v \\le {s}$. $u = v = {s//2}$ үед тэнцэнэ. Хамгийн их утга ${b}^{{{s}}} = {M}$.",
              f"Let $u = {L(b, 'x')}$ and $v = {L(b, 'y')}$. Then $u^2 + v^2 = {r}$ and ${L(b, '(xy)')} = u + v$. $(u + v)^2 = 2(u^2 + v^2) - (u - v)^2 \\le {2*r}$, so $u + v \\le {s}$, with equality for $u = v = {s//2}$. The greatest value is ${b}^{{{s}}} = {M}$."),
             ("Логарифмуудыг $u$, $v$ гэж тэмдэглээрэй. $xy$-ийн логарифм юутай тэнцүү вэ?", "Call the logarithms $u$ and $v$. What is the logarithm of $xy$?"),
             [f"Eq({s//2}**2 + {s//2}**2, {r})", f"Eq({b}**({s//2}+{s//2}), {M})"])


@X_.kind("figure", 4, [(2, 1, 2, 24), (3, 1, 2, 10), (2, 1, 3, 14)])
def _(b, i, j, S_):
    # points t, b^i t, b^j t: area = |(b^i - 1) j - (b^j - 1) i| t / 2
    k = Q(abs((b ** i - 1) * j - (b ** j - 1) * i), 2)
    t = Q(S_) / k
    assert t.q == 1
    t = int(t)
    xs = [t, b ** i * t, b ** j * t]
    ys = [math.log(x) / math.log(b) for x in xs]
    close(abs((xs[1] - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (ys[1] - ys[0])) / 2, S_)
    B1, B2 = lin(b ** i, 0, "t"), lin(b ** j, 0, "t")
    # drawn from its shape: the height of the triangle above the axis does not matter
    X1 = [1, b ** i, b ** j]
    f = sketch((-.3, b ** j * 1.1), (-.5, j * 1.45), [lg(b, 1, 0, .25 * j)], pts=dict(zip("ABC", [(x, math.log(x) / math.log(b) + .25 * j) for x in X1])),
               segs=[(X1[p], math.log(X1[p]) / math.log(b) + .25 * j, X1[q], math.log(X1[q]) / math.log(b) + .25 * j, {}) for p, q in ((0, 1), (1, 2), (0, 2))], height=200)
    a1, a2, a3 = Q((b ** i - 1) * i, 2), Q((b ** j - b ** i) * (i + j), 2), Q((b ** j - 1) * j, 2)
    assert a1 + a2 - a3 == k
    c = lambda q: lin(q, 0, "t")
    return P(f"$A$, $B$, $C$ цэг $y = {L(b, 'x')}$ график дээр оршино. $x$ координатууд нь харгалзан $t$, ${B1}$, ${B2}$ бөгөөд $t > 1$. $ABC$ гурвалжны талбай ${S_}$ бол $t$-г олоорой. Зураг масштабгүй.",
             f"$A$, $B$ and $C$ are on the graph of $y = {L(b, 'x')}$. Their $x$-coordinates are $t$, ${B1}$ and ${B2}$, in this order, with $t > 1$. The area of triangle $ABC$ is ${S_}$. Find $t$. Not to scale.",
             n(t), [w(Q(t, 2), "no-half", "Гурвалжны талбайн $\\frac{1}{2}$ үржүүлэгчийг орхижээ.", "The factor $\\frac{1}{2}$ of a triangle's area is missing."),
                    w(2 * t, "half-twice", "Талбайг хоёр удаа хагасалжээ.", "The area has been halved twice."),
                    w(b ** 5, "power-expected", f"$t$ заавал ${b}$-ын зэрэг байх албагүй.", f"$t$ does not have to be a power of ${b}$."),
                    w(S_, "area", "Энэ бол талбай.", "That is the area."), w(t + 1, "arith", "Талбайн тэгшитгэлээ дахин бодоорой.", "Solve the equation for the area again.")],
             (f"$A$-ийн өндрөөс дээш $B$ нь ${i}$, $C$ нь ${j}$ нэгж байна, $t$-ээс хамаарахгүй. $A$-г дайрсан хэвтээ шулуунаас дээших талбайнууд: $AB$-ийн доор ${c(a1)}$, $BC$-ийн доор ${c(a2)}$, $AC$-ийн доор ${c(a3)}$. Гурвалжны талбай ${c(a1)} + {c(a2)} - {c(a3)} = {c(k)}$. ${c(k)} = {S_}$ тул $t = {t}$.",
              f"$B$ is ${i}$ and $C$ is ${j}$ units higher than $A$, whatever $t$ is. The areas above the horizontal line through $A$ are ${c(a1)}$ below $AB$, ${c(a2)}$ below $BC$ and ${c(a3)}$ below $AC$. The triangle has area ${c(a1)} + {c(a2)} - {c(a3)} = {c(k)}$. ${c(k)} = {S_}$ gives $t = {t}$."),
             ("$A$, $B$, $C$ цэгийн өндрийн ялгаврыг олоорой. $t$-ээс хамаарах уу?", "Find the differences of the heights of $A$, $B$ and $C$. Do they depend on $t$?"),
             [f"Eq(Rational({k.p},{k.q})*{t}, {S_})", f"Eq(Rational(Abs(({b}**{i}-1)*{j} - ({b}**{j}-1)*{i}), 2), Rational({k.p},{k.q}))"], fig=f)


@X_.kind("figure", 4, [(2, 8, 1, 5), (3, 9, 1, 8), (2, 4, 2, 7)])
def _(b, m, lo, hi):
    c = round(math.log(m, b))
    A_ = c * (hi - lo)
    lb = lambda y: math.log(y) / math.log(b)
    n_ = 400
    close(sum(lb((lo + (hi - lo) * (i + .5) / n_)) - lb((lo + (hi - lo) * (i + .5) / n_) / m) for i in range(n_)) * (hi - lo) / n_, A_)
    ys = [lo + (hi - lo) * i / 40 for i in range(41)]
    sh = [(lb(y / m), y) for y in ys] + [(lb(y), y) for y in reversed(ys)]
    xr = (lb(lo / m) - .6, lb(hi) + .9)
    f = sketch(xr, (-.08 * hi, hi * 1.25), [lambda x: b ** x, lambda x: m * b ** x], blue=(1,), shade=sh, segs=[(xr[0], lo, xr[1], lo, {}), (xr[0], hi, xr[1], hi, {})],
               height=200)
    return P(f"Зурагт $y = {b}^x$ (улбар шар) ба $y = {m} \\cdot {b}^x$ (цэнхэр) графикийн хооронд, $y = {lo}$ ба $y = {hi}$ шулууны хооронд байрлах дүрсийг будсан. Будсан дүрсийн талбайг олоорой. Зураг масштабгүй.",
             f"In the figure the region between the graphs of $y = {b}^x$ (orange) and $y = {m} \\cdot {b}^x$ (blue) and between the lines $y = {lo}$ and $y = {hi}$ is shaded. Find the area of the shaded region. Not to scale.",
             n(A_), [w((m) * (hi - lo), "factor-not-shift", f"Хэвтээ зай ${m}$ биш. ${m} = {b}^{{{c}}}$.", f"The horizontal distance is not ${m}$. ${m} = {b}^{{{c}}}$."),
                     w(c * hi, "wrong-height", f"Дүрс $y = {lo}$-{'ээс' if lo == 1 else 'оос'} эхэлнэ.", f"The region starts at $y = {lo}$."),
                     w((m - 1) * (hi - lo), "vertical-gap", "Босоо зай тогтмол биш. Хэвтээ зайг хараарай.", "The vertical distance is not constant. Look at the horizontal one."),
                     w(hi - lo, "shift-forgotten", "Энэ бол зөвхөн дүрсийн өндөр.", "That is only the height of the region.")],
             (f"${m} \\cdot {b}^x = {b}^{{x + {c}}}$ тул цэнхэр график нь улбар шарыг зүүн тийш ${c}$ нэгж шилжүүлсэн график. Өндөр бүрд дүрсийн хэвтээ өргөн ${c}$. Нэг захаас таслаад нөгөө талд нь залгавал өргөн нь ${c}$, өндөр нь ${hi} - {lo} = {hi-lo}$ тэгш өнцөгт гарна. Талбай ${c} \\cdot {hi-lo} = {A_}$.",
              f"${m} \\cdot {b}^x = {b}^{{x + {c}}}$, so the blue graph is the orange one moved ${c}$ units to the left. At every height the region is ${c}$ wide. Cutting a piece off one side and joining it to the other gives a rectangle ${c}$ wide and ${hi} - {lo} = {hi-lo}$ high. The area is ${c} \\cdot {hi-lo} = {A_}$."),
             ("Хоёр графикийн хэвтээ зай өндрөөс хамаарах уу?", "Does the horizontal distance between the two graphs depend on the height?"),
             [f"Eq({b}**{c}, {m})", f"Eq({c}*({hi}-{lo}), {A_})"], fig=f)


@X_.kind("reverse", 4, [(1, 2, 10), (2, 3, 3), (1, 4, 7)])
def _(p, q, b):
    # log x + log y = log(px + qy): (x - q)(y - p) = pq
    sol = [(x, y) for x in range(1, 200) for y in range(1, 200) if x * y == p * x + q * y]
    c = len(sol)
    N = p * q
    assert all(x > q and y > p for x, y in sol) and c == len(sp.divisors(N))
    ins = f"({lin(p, 0)} + {lin(q, 0, 'y')})"
    ss = ",$ $".join(f"({x},\\ {y})" for x, y in sol)
    d = ", ".join(f"${v}$" for v in sp.divisors(N))
    return P(f"${L(b, 'x')} + {L(b, 'y')} = {L(b, ins)}$ тэнцэтгэл үнэн байх хэдэн $(x,\\ y)$ натурал тоон хос байх вэ?",
             f"How many pairs $(x,\\ y)$ of natural numbers make ${L(b, 'x')} + {L(b, 'y')} = {L(b, ins)}$ true?",
             n(c), [w(1, "one-found", "Нэг хосоор зогссон байна. Үржигдэхүүний бүх боломжийг шалгаарай.", "This stops at one pair. Check every way to split the product."),
                    w(0, "law-only", "Чанар биш ч зарим тоонд энэ тэнцэтгэл биелнэ.", "It is not a law, but it is true for some numbers."),
                    w(2 * c, "negative-factors", "Сөрөг үржигдэхүүнээс натурал хос гарахгүй.", "Negative factors do not give natural numbers."),
                    w(c + 1, "one-too-many", "Хос бүрийг тэгшитгэлд орлуулж шалгаарай.", "Put every pair into the equation to check."), w(c - 1, "one-missing", f"{W(N, 'gen')} хуваагч бүрийг авч үзээрэй.", f"Use every divisor of ${N}$.")],
             (f"$xy = {lin(p, 0)} + {lin(q, 0, 'y')}$. Үүнийг $(x - {q})(y - {p}) = {N}$ гэж бичиж болно. Натурал шийдэд хоёр үржигдэхүүн эерэг байх тул $x - {q}$ нь {W(N, 'gen')} хуваагч: {d}. Хосууд нь ${ss}$. Нийт ${c}$.",
              f"$xy = {lin(p, 0)} + {lin(q, 0, 'y')}$ can be written as $(x - {q})(y - {p}) = {N}$. For natural numbers both factors are positive, so $x - {q}$ is a divisor of ${N}$: {d}. The pairs are ${ss}$. There are ${c}$."),
             ("Логарифмгүй тэгшитгэл болгоод, хоёр хаалтын үржвэр гарахаар хоёр талд ижил тоо нэмээрэй.", "Remove the logarithms, then add the same number to both sides so that one side becomes a product of two brackets."),
             [f"Eq(expand((x-{q})*(y-{p}) - {N}), expand(x*y - {p}*x - {q}*y))", f"Eq(divisor_count({N}), {c})"])


@X_.kind("compare", 4, [(5,), (6,), (7,)])
def _(k):
    N = 2 ** k - 1
    per = [math.isqrt(2 ** (2 * j + 1)) - 2 ** j + 1 for j in range(k)]
    c = sum(per)
    assert c == sum(1 for v in range(1, N + 1) if abs(round(math.log2(v)) - math.log2(v)) < 1e-12 or round(math.log2(v)) < math.log2(v))
    rng = lambda j: f"{2**j}" if per[j] == 1 else f"{2**j}, \\ldots, {2**j + per[j] - 1}" if per[j] > 2 else f"{2**j}, {2**j+1}"
    ss = "; ".join(f"${rng(j)}$" for j in range(k))
    tot = " + ".join(map(str, per))
    return P(f"$1$-ээс ${N}$ хүртэлх натурал $x$ тоо бүрд $\\log_2 x$-ийг хамгийн ойрын бүхэл тоо хүртэл тоймлов. Хэдэн $x$-д тоймлосон утга нь $\\log_2 x$-ээс их биш байх вэ?",
             f"For every natural number $x$ from $1$ to ${N}$, $\\log_2 x$ is rounded to the nearest integer. For how many $x$ is the rounded value not greater than $\\log_2 x$?",
             n(c), [w((N + 1) // 2, "half", "Хагас нь биш. $\\log_2 x$ нь $2^j$ ба $2^{j + 1}$-ийн голд бус, өмнө нь $j + \\frac{1}{2}$ болно.", "It is not half of them. $\\log_2 x$ reaches $j + \\frac{1}{2}$ before the middle between $2^j$ and $2^{j + 1}$."),
                    w(N - c, "opposite", "Энэ бол дээш тоймлогдох тоонуудын тоо.", "That counts the numbers that are rounded up."),
                    w(c - k, "powers-forgotten", "$2$-ын зэргүүдэд тоймлосон утга яг тэнцүү. Тэдгээрийг ч тоолно.", "For the powers of $2$ the rounded value is exact. They count too."),
                    w(k, "only-powers", "Зөвхөн $2$-ын зэргүүдийг тоолжээ.", "This counts only the powers of $2$.")],
             (f"$j \\le \\log_2 x < j + \\frac{{1}}{{2}}$ байх ёстой, өөрөөр хэлбэл $2^{{2j}} \\le x^2 < 2^{{2j + 1}}$. $j = 0, 1, \\ldots, {k-1}$ үед $x$ нь {ss}. Нийт ${tot} = {c}$.",
              f"We need $j \\le \\log_2 x < j + \\frac{{1}}{{2}}$, that is $2^{{2j}} \\le x^2 < 2^{{2j + 1}}$. For $j = 0, 1, \\ldots, {k-1}$ the numbers $x$ are {ss}. In all ${tot} = {c}$."),
             ("Доош тоймлогдох нөхцөлийг бичээд, язгуургүй болгохын тулд квадрат зэрэгт дэвшүүлээрэй.", "Write the condition for rounding down and square it to get rid of the root."),
             [f"Eq({'+'.join(f'(floor(sqrt(2**{2*j+1})) - 2**{j} + 1)' for j in range(k))}, {c})"])


PARTS = [A, B, C, D, E, Fp, G, H, X_]
