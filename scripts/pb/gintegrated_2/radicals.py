# -*- coding: utf-8 -*-
"""Integrated Math 2 · Rational exponents and radicals.

Skill: read a fractional exponent as a root, simplify, add, multiply and
rationalise radicals, and say which numbers are rational, wherever a length, a
graph, a table or a growth problem calls for it.
What goes wrong: an exponent 1/2 is taken for a half, a root is split over a
sum, a factor leaves the root without its pair, 2 root 3 is squared to 6, only
the denominator is multiplied, two irrationals are thought always to give an
irrational.
Mastered: an exact answer is found in a problem that never mentions roots, an
approximate value is used only when it cannot change the decision, and a
rational or irrational result is explained.
"""
import itertools
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, ang, arc, circle, curve, dec, geo_fig, note, plane, polygon, rat, seg, table

UNIT, PREFIX = "rational-exponents-and-radicals", "im2-rr"
TITLE = ("Рационал илтгэгч ба язгуур", "Rational Exponents & Radicals")
BLURB = ("Бутархай илтгэгч яагаад язгуур болох, язгуурыг хялбарчлах, нэмэх, үржүүлэх, хуваарийг иррационалаас чөлөөлөх, рационал ба иррационал тоо.",
         "Why a fractional exponent is a root, simplifying, adding, multiplying and rationalising, rational and irrational numbers.")
MASTERY = {
    "skill": ("Рационал илтгэгчийг язгуур болгож уншиж, язгууртай илэрхийллийг хялбарчлан урт, талбай, график, өсөлтийн бодлогод яг утгыг олно.",
              "Read a rational exponent as a root and simplify radicals to find exact values in problems on lengths, areas, graphs and growth."),
    "mistakes": [
        ("$x^{1/2}$ зэргийг $x$ тооны хагас гэж унших.", "Reading $x^{1/2}$ as half of $x$."),
        ("Нийлбэрийн язгуурыг язгууруудын нийлбэр болгож салгах.", "Splitting the root of a sum into a sum of roots."),
        ("Язгуураас хос биш ганц үржигдэхүүн гаргах.", "Taking a single factor out of a root instead of a pair."),
        ("$(2\\sqrt{3})^2$ зэргийг $6$ гэж бодох.", "Working out $(2\\sqrt{3})^2$ as $6$."),
        ("Хосмогийн тэмдгийг өөрчлөхгүй үлдээх.", "Keeping the same sign in the conjugate."),
        ("Хоёр иррационал тооны нийлбэр, үржвэр үргэлж иррационал гэж бодох.", "Thinking that two irrational numbers always have an irrational sum and product."),
    ],
    "canDo": ("Язгуур гэдэг үг ороогүй бодлогод язгуур хэрэгтэйг таньж, яг хариуг олж, ойролцоо утга шийдвэрийг өөрчлөх эсэхийг шалгана.",
              "See that a root is needed in a problem that never says so, find the exact answer and check whether an approximate value would change the decision."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "not-real": ("Сөрөг тооны тэгш зэргийн язгуур бодит тоо биш.", "An even root of a negative number is not a real number."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Try several examples."),
    "other-row": ("Энэ мөр нөхцөлийг хангахгүй. Хялбарчилж шалгаарай.", "This row does not fit the condition. Simplify and check."),
    "off-by-one": ("Зэргэлдээ тоо гарчээ. Хязгаар дээрх хоёр тохиолдлыг шалгаарай.", "This is one step off. Test the two cases at the limit."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def t_(s):
    return f"${s}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def split(N, k=2):
    """N = a^k * b with a as large as possible."""
    a, b = 1, int(N)
    for i in range(2, int(b ** (1 / k)) + 2):
        while b % i ** k == 0:
            a, b = a * i, b // i ** k
    return a, b


def cr(c, N):
    """c times the root of N in simplest form: cr(1, 45) -> 3\\sqrt{5}; c may be a fraction."""
    a, b = split(N)
    c = Q(c) * a
    if b == 1:
        return rat(c)
    top = ("" if abs(c.p) == 1 else str(abs(c.p))) + f"\\sqrt{{{b}}}"
    return ("-" if c < 0 else "") + (top if c.q == 1 else F(top, c.q))


def rt(N):
    return cr(1, N)


def q(N):
    """An unsimplified root."""
    return f"\\sqrt{{{N}}}"


def two(c, d, N):
    """c + d root N (either order fixed: the number first)."""
    r = cr(abs(Q(d)), N)
    return f"{rat(c)} {'-' if d < 0 else '+'} {r}" if c else cr(d, N)


def pw(b, p):
    p = Q(p)
    return f"{b}" if p == 1 else f"{b}^{{{p.p}/{p.q}}}" if p.q != 1 else f"{b}^{{{p.p}}}"


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def pr(a, b):
    return f"$({a},\\ {b})$"


def eq(a, b):
    """A sympy check that two exact expressions are equal."""
    return f"Eq(simplify(({a})-({b})), 0)"


def rows_(head, items):
    return table(head, [[f"${i + 1}$", *([x] if isinstance(x, str) else x)] for i, x in enumerate(items)])


def T2(mnh, enh, items):
    return rows_(mnh, items), rows_(enh, items)


def others(k, total=4, fb=None):
    return [(n(j), "other-row", *([fb[j]] if fb and j in fb else [])) for j in range(1, total + 1) if j != k]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Бутархай илтгэгч яагаад язгуур вэ", "Why a fractional exponent is a root"),
         ("Бутархай илтгэгч нь зэргийн хуулийг хадгалдаг тул язгуур болдог.", "A fractional exponent keeps the exponent laws, and that makes it a root."),
         ("Рационал илтгэгчийг язгуураар, язгуурыг рационал илтгэгчээр илэрхийлэх.", "Turn a rational exponent into a root and a root into a rational exponent."),
         ("$x > 0$ үед $x^{m/n} = \\left(\\sqrt[n]{x}\\right)^m$. Сөрөг илтгэгч урвуу тоог өгнө.", "For $x > 0$, $x^{m/n} = \\left(\\sqrt[n]{x}\\right)^m$. A negative exponent gives a reciprocal."))


@A.kind("figure", 1, [(40, 3, 2, 1), (20, 5, 2, 3), (50, 2, 3, 1)])
def _(y0, f, T, t):
    k = t // T  # whole steps before t
    base = y0 * f ** k
    r = t - k * T
    assert r == 1
    root = f"\\sqrt[{T}]{{{f}}}" if T > 2 else q(f)
    ans = f"{base}{root}"
    tb = lambda a, b: table([a, *[f"${T * i}$" for i in range(3)]], [[b, *[f"${y0 * f ** i}$" for i in range(3)]]])
    lin_, div = base + Q(base * (f - 1), T), Q(base * f, T)
    return P(f"Мөөгөнцрийн массыг хэмжжээ.{tb('Хугацаа (цаг)', 'Масс (мг)')}Масс цаг бүр ижил тооны дахин ихэсдэг. ${t}$ цагийн дараах массыг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.",
             f"The mass of a mould was measured.{tb('Time (hours)', 'Mass (mg)')}The mass is multiplied by the same number every hour. Write the mass after ${t}$ hour{'s' if t > 1 else ''} in simplest radical form.",
             u(ans, "мг", "mg"),
             [(u(lin_, "мг", "mg"), "straight-line", ("Массыг цаг бүр ижил хэмжээгээр нэмэгддэг гэж бодсон байна. Энд нэмэгдэхгүй, үржигдэнэ.", "This takes the mass to grow by the same amount every hour. Here it is multiplied, not added to.")),
              (u(div, "мг", "mg"), "exponent-as-division", (f"${f}$ дахин өсөлтийг ${T}$ гэсэн тоонд хуваажээ. $\\frac{{1}}{{{T}}}$ илтгэгч бол хуваах үйлдэл биш, язгуур.", f"The factor ${f}$ was divided by ${T}$. The exponent $\\frac{{1}}{{{T}}}$ is a root, not a division.")),
              (u(base * f * f if t == 1 else base * f, "мг", "mg"), "whole-step", (f"Энэ нь хүснэгтийн ${T * (k + (2 if t == 1 else 1))}$ цагийн утга.", f"That is the value in the table at ${T * (k + (2 if t == 1 else 1))}$ hours."))],
             (f"Масс ${T}$ цагт ${f}$ дахин ихэсдэг. Нэг цагт $b$ дахин ихэсдэг бол $b^{T} = {f}$, $b = {f}^{{1/{T}}} = {root}$. Иймд ${base} \\cdot {root} = {ans}$ мг.",
              f"In ${T}$ hours the mass is multiplied by ${f}$. If one hour multiplies it by $b$, then $b^{T} = {f}$, so $b = {f}^{{1/{T}}} = {root}$. This gives ${base} \\cdot {root} = {ans}$ mg."),
             (f"Нэг цагийн үржигчийг $b$ гэвэл ${T}$ цагийн үржигч $b^{T}$ болно.", f"If the factor for one hour is $b$, the factor for ${T}$ hours is $b^{T}$."),
             [eq(f"({base}*{f}**Rational(1,{T}))**{T}", f"({base}**{T})*{f}"), f"Eq({y0}*{f}**{k}, {base})"])


@A.kind("figure", 2, [(2, 3, 5, 30), (3, 3, 4, 20), (2, 4, 6, 24)])
def _(b, p, qq, L):
    N, v = b ** qq, b ** p
    pos = Q(L * p, qq)
    r = Q(p, qq)
    w = 10.0
    pts = {"l": (0, 0), "r": (w, 0), "l1": (0, 0.55), "r1": (w, 0.55), "a": (0, 1.25), "b": (w, 1.25), "mm": (w / 2, 0), "m1": (w / 2, 0.55), "c": (w / 2, 1.25), "d0": (0, -0.5), "d1": (w, -0.5), "d": (w / 2, -1.05), "e0": (0, -0.72), "e1": (0, -0.28), "f0": (w, -0.72), "f1": (w, -0.28)}
    fig = tuple(geo_fig(pts, [seg("l", "r"), seg("l", "l1"), seg("r", "r1"), seg("mm", "m1"), note("a", "1"), note("b", str(N)), note("c", f"√{N}"), seg("d0", "d1"), seg("e0", "e1"), seg("f0", "f1"), note("d", f"{L} {k}")], height=130) for k in ("см", "cm"))
    cm = lambda z: u(z, "см", "cm")
    return P(f"Зурагт тусгай хуваарьтай шугамыг үзүүлэв. Түүний зүүн үзүүрт $1$, баруун үзүүрт ${N}$ гэсэн тоо байна. $0 < p < 1$ үед ${N}^p$ тоог зүүн үзүүрээс бүх уртын $p$ хэсэгтэй тэнцэх зайд тэмдэглэдэг. Жишээлбэл, ${N}^{{1/2}}$ яг голд нь байна. Шугамын урт ${L}$ см. ${v}$ гэсэн тоо зүүн үзүүрээс хэдэн см зайд байх вэ?",
             f"The figure shows a ruler with a special scale. The number at its left end is $1$ and at its right end ${N}$. For $0 < p < 1$ the number ${N}^p$ is marked at a distance of $p$ of the whole length from the left end. For example, ${N}^{{1/2}}$ is exactly in the middle. The ruler is ${L}$ cm long. How many centimetres from the left end is the number ${v}$?",
             cm(pos), [(cm(Q(L * v, N)), "exponent-as-division", (f"${v}$ тоог ${N}$ тоонд хуваажээ. Байрлалыг харьцаа биш, илтгэгч заана.", f"The number ${v}$ was divided by ${N}$. The place is given by the exponent, not by the ratio.")),
                       (cm(L - pos), "wrong-end", ("Энэ нь баруун үзүүрээс хэмжсэн зай.", "That distance is measured from the right end.")),
                       (cm(Q(L, 2)), "halfway-point", (f"Голд ${N}^{{1/2}}$ тоо байна. ${v}$ бол өөр тоо.", f"The number in the middle is ${N}^{{1/2}}$. The number ${v}$ is a different one.")),
                       (cm(Q(L, p)), "exponent-flipped", (f"${v} = {b}^{p}$ боловч шугамын баруун үзүүрт ${b}$ биш, ${N}$ байна.", f"It is true that ${v} = {b}^{p}$, but the right end of the ruler is ${N}$, not ${b}$."))],
             (f"${N} = {b}^{qq}$ тул ${b} = {N}^{{1/{qq}}}$. Иймд ${v} = {b}^{p} = {N}^{{{p}/{qq}}}$. " + (f"${pw(N, Q(p, qq))}$ гэж хураагдана. " if math.gcd(p, qq) > 1 else "") + f"Зай нь ${L} \\cdot {rat(r)} = {rat(pos)}$ см.",
              f"Since ${N} = {b}^{qq}$, we have ${b} = {N}^{{1/{qq}}}$. So ${v} = {b}^{p} = {N}^{{{p}/{qq}}}$. " + (f"This reduces to ${pw(N, Q(p, qq))}$. " if math.gcd(p, qq) > 1 else "") + f"The distance is ${L} \\cdot {rat(r)} = {rat(pos)}$ cm."),
             (f"${v}$ ба ${N}$ хоёрыг нэг суурьтай зэргээр бичээрэй.", f"Write ${v}$ and ${N}$ as powers of the same base."),
             [f"Eq({N}**{S(r)}, {v})", f"Eq({L}*{S(r)}, {S(pos)})"], fig=fig)


ODD = [
    ([("\\sqrt[6]{x^4}", Q(2, 3)), ("\\left(\\sqrt[3]{x}\\right)^2", Q(2, 3)), ("\\sqrt{x^3}", Q(3, 2)), ("\\sqrt{x} \\cdot \\sqrt[6]{x}", Q(2, 3))], 3, "x^{2/3}"),
    ([("\\sqrt[8]{x^6}", Q(3, 4)), ("\\frac{x}{\\sqrt[4]{x}}", Q(3, 4)), ("\\sqrt{x} \\cdot \\sqrt[4]{x}", Q(3, 4)), ("\\sqrt[3]{x^4}", Q(4, 3))], 4, "x^{3/4}"),
    ([("\\frac{1}{\\sqrt{x}}", Q(-1, 2)), ("\\frac{x}{\\sqrt{x}}", Q(1, 2)), ("\\frac{\\sqrt{x}}{x}", Q(-1, 2)), ("\\sqrt{\\frac{1}{x}}", Q(-1, 2))], 2, "x^{-1/2}"),
]


@A.kind("compare", 1, [0, 1, 2])
def _(i):
    ex, k, p = ODD[i]
    main = [e for j, (_, e) in enumerate(ex) if j != k - 1]
    assert len(set(main)) == 1 and ex[k - 1][1] != main[0]
    x = sp.Symbol("x", positive=True)
    a, b = T2(("Дугаар", "Илэрхийлэл"), ("No.", "Expression"), [t_(e) for e, _ in ex])
    lst = ", ".join(f"${j + 1}$: ${pw('x', e)}$" for j, (_, e) in enumerate(ex))
    return P(f"$x > 0$. Хүснэгтийн гурван илэрхийлэл $x$-ийн ижил зэрэгтэй тэнцүү, нэг нь өөр.{a}Өөр илэрхийллийн дугаарыг бичээрэй.",
             f"Let $x > 0$. Three expressions in the table equal the same power of $x$ and one is different.{b}Write the number of the different one.",
             n(k), others(k, fb={j: (f"Энэ нь ${p}$ зэрэгтэй тэнцүү. Өөр хоёр мөр ч мөн адил.", f"This equals ${p}$, and so do two other rows.") for j in range(1, 5)}),
             (f"Бүгдийг $x$-ийн зэргээр бичнэ. {lst}. ${k}$ дугаартай нь өөр.", f"Write each one as a power of $x$. {lst}. Number ${k}$ is different."),
             ("Язгуурын индекс илтгэгчийн хуваарь болно. Үржихэд илтгэгчийг нэмж, хуваахад хасна.", "The index of the root is the denominator of the exponent. Add exponents to multiply and subtract them to divide."),
             [f"Ne({S(ex[k - 1][1])}, {S(main[0])})", *[f"Eq({S(e)}, {S(main[0])})" for e in main]])


def solid(label=None, shade=None):
    d = (0.42, 0.34)
    s = 3.0
    pts = {"a": (0, 0), "b": (s, 0), "c": (s, s), "d": (0, s), "e": (s + s * d[0], s * d[1]), "f": (s + s * d[0], s + s * d[1]), "g": (s * d[0], s + s * d[1]), "h": (s * d[0], s * d[1]), "m": (0.74 * s, 0.66 * s)}
    ob = [polygon("a", "b", "c", "d", fill=True)] if shade else []
    ob += [seg(x, y) for x, y in ("ab", "bc", "cd", "da", "be", "ef", "fc", "fg", "gd")] + [seg(x, y, dashed=True) for x, y in ("ah", "he", "hg")]
    return geo_fig(pts, ob + ([note("m", label)] if label else []), height=150)


@A.kind("reverse", 2, ["VS", "SV", "VL"])
def _(k):
    d = {
        "VS": (("Кубын эзэлхүүн $V$. Нэг талсынх нь талбайг $V$-ийн нэг зэрэг болгож бичээрэй.", "A cube has volume $V$. Write the area of one of its faces as a single power of $V$."), "V^{2/3}",
               [("V^{3/2}", "exponent-flipped", ("Хүртвэр, хуваарь байраа сольсон байна. Язгуурын индекс нь хуваарь.", "The numerator and denominator have changed places. The index of the root goes below.")), ("V^{1/3}", "halfway", ("Энэ нь ирмэгийн урт.", "That is the length of an edge.")), ("\\frac{2V}{3}", "exponent-as-division", ("Илтгэгчийг үржүүлэгч болгожээ.", "The exponent was used as a multiplier."))],
               ("Ирмэг $a$ бол $a^3 = V$, $a = V^{1/3}$. Талсын талбай $a^2 = \\left(V^{1/3}\\right)^2 = V^{2/3}$.", "If the edge is $a$, then $a^3 = V$ and $a = V^{1/3}$. The area of a face is $a^2 = \\left(V^{1/3}\\right)^2 = V^{2/3}$."), "Eq((a**3)**Rational(2,3), a**2)", solid("V")),
        "SV": (("Зурагт үзүүлсэн кубын будсан талсын талбай $S$. Кубын эзэлхүүнийг $S$-ийн нэг зэрэг болгож бичээрэй.", "The shaded face of the cube in the figure has area $S$. Write the volume of the cube as a single power of $S$."), "S^{3/2}",
               [("S^{2/3}", "exponent-flipped", ("Хүртвэр, хуваарь байраа сольсон байна. Язгуурын индекс нь хуваарь.", "The numerator and denominator have changed places. The index of the root goes below.")), ("S^{1/2}", "halfway", ("Энэ нь ирмэгийн урт.", "That is the length of an edge.")), ("S^3", "power-of-area", ("Талсын талбайг куб зэрэгт дэвшүүлжээ. Ирмэгийг л куб зэрэгт дэвшүүлнэ.", "The area was cubed. It is the edge that must be cubed."))],
               ("Ирмэг $a$ бол $a^2 = S$, $a = S^{1/2}$. Эзэлхүүн $a^3 = \\left(S^{1/2}\\right)^3 = S^{3/2}$.", "If the edge is $a$, then $a^2 = S$ and $a = S^{1/2}$. The volume is $a^3 = \\left(S^{1/2}\\right)^3 = S^{3/2}$."), "Eq((a**2)**Rational(3,2), a**3)", solid("S", True)),
        "VL": (("Кубын эзэлхүүн $V$. Бүх ирмэгийнх нь уртын нийлбэрийг $V$-ийн зэрэг ашиглан бичээрэй.", "A cube has volume $V$. Write the total length of all its edges, using a power of $V$."), "12V^{1/3}",
               [("12V^3", "exponent-flipped", ("Куб язгуур авахын оронд куб зэрэгт дэвшүүлжээ.", "The volume was cubed instead of taking the cube root.")), ("V^{1/3}", "halfway", ("Энэ нь нэг ирмэгийн урт.", "That is the length of one edge.")), ("4V", "exponent-as-division", ("$\\frac{1}{3}$ илтгэгчийг үржүүлэгч болгожээ.", "The exponent $\\frac{1}{3}$ was used as a multiplier."))],
               ("Ирмэг $a$ бол $a^3 = V$, $a = V^{1/3}$. Куб $12$ ирмэгтэй тул нийлбэр нь $12V^{1/3}$.", "If the edge is $a$, then $a^3 = V$ and $a = V^{1/3}$. A cube has $12$ edges, so the total is $12V^{1/3}$."), "Eq(12*(a**3)**Rational(1,3), 12*a)", solid("V")),
    }[k]
    st, ans, wr, why, chk, fig = d
    exps = {"VS": ("8**Rational(2,3)", "4"), "SV": ("9**Rational(3,2)", "27"), "VL": ("12*8**Rational(1,3)", "24")}[k]
    x = sp.Symbol("a", positive=True)
    assert sp.sympify(chk, locals={"a": x}) == sp.true
    return P(*st, t_(ans), [(t_(a), b, c) for a, b, c in wr], why,
             ("Ирмэгийг $a$ гэж тэмдэглээд өгсөн хэмжээгээр илэрхийлээрэй.", "Call the edge $a$ and express it by the given measure."), [f"Eq({exps[0]}, {exps[1]})"], fig=fig)


@A.kind("reverse", 2, [("2^{24}", 2, 24, 3), ("81", 3, 4, Q(1, 8)), ("5^{12}", 5, 12, Q(3, 4))])
def _(sh, b, e, r):
    k = 0
    v = Q(e)
    while v > r:
        v, k = v / 2, k + 1
    assert v == r
    ratio = Q(e) / Q(r)
    first = f"${sh} = {b}^{e}$. " if sh == "81" else ""
    return P(f"Тооны машин дээр ${sh}$ тоо байна. $\\sqrt{{\\ }}$ товч дарах бүрд дэлгэц дээрх тоо квадрат язгуураараа солигдоно. Хэдэн удаа дарахад дэлгэц дээр ${pw(b, r)}$ гэсэн тоо гарах вэ?",
             f"A calculator shows the number ${sh}$. Each press of the $\\sqrt{{\\ }}$ key replaces the number on the screen by its square root. After how many presses does the screen show the number ${pw(b, r)}$?",
             n(k), [(n(ratio), "exponent-as-division", (f"Илтгэгч ${rat(ratio)}$ дахин багассан нь зөв. Гэхдээ нэг дарахад илтгэгч $2$ дахин л багасна.", f"The exponent does become ${rat(ratio)}$ times smaller, but one press only halves it.")),
                    (n(k + 1), "off-by-one", (f"${k + 1}$ удаа дарвал илтгэгч ${rat(Q(r) / 2)}$ болно.", f"After ${k + 1}$ presses the exponent is ${rat(Q(r) / 2)}$.")), (n(k - 1), "off-by-one", (f"${k - 1}$ удаа дарахад илтгэгч ${rat(Q(r) * 2)}$ болно.", f"After ${k - 1}$ presses the exponent is ${rat(Q(r) * 2)}$."))],
             (first + f"Нэг дарахад илтгэгч $2$ дахин багасна. ${k}$ удаа дарсны дараа илтгэгч $\\frac{{{e}}}{{2^{{{k}}}}} = {rat(r)}$ болно.", first + f"Each press halves the exponent. After ${k}$ presses the exponent is $\\frac{{{e}}}{{2^{{{k}}}}} = {rat(r)}$."),
             (f"Дэлгэц дээрх тоог ${b}$ суурьтай зэргээр бичээд илтгэгчийг нь дагаарай.", f"Write the number on the screen as a power of ${b}$ and follow the exponent."),
             [f"Eq(Rational({e},2**{k}), {S(r)})"])


SGN = [([("(-16)^{1/4}", None), ("-16^{1/4}", -2), ("16^{-1/4}", Q(1, 2)), ("(-8)^{1/3}", -2)]),
       ([("(-27)^{1/3}", -3), ("9^{-1/2}", Q(1, 3)), ("(-9)^{1/2}", None), ("-27^{-1/3}", -Q(1, 3))]),
       ([("-4^{-1/2}", -Q(1, 2)), ("(-32)^{1/5}", -2), ("(-4)^{1/2}", None), ("4^{-1/2}", Q(1, 2))])]


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    ex = SGN[i]
    a, b = T2(("Дугаар", "Илэрхийлэл"), ("No.", "Expression"), [t_(e) for e, _ in ex])
    neg = [j + 1 for j, (_, v) in enumerate(ex) if v is not None and v < 0]
    non = [j + 1 for j, (_, v) in enumerate(ex) if v is None][0]
    pos = [j + 1 for j, (_, v) in enumerate(ex) if v is not None and v > 0][0]
    m = {j + 1: v for j, (_, v) in enumerate(ex)}
    vals = lambda w: ", ".join(f"${ex[j - 1][0]} = {rat(m[j])}$" for j in (*neg, pos))
    assert len(neg) == 2
    return P(f"Хүснэгтэд дөрвөн илэрхийлэл байна.{a}Утга нь сөрөг бодит тоо байх бүх илэрхийллийн дугаарыг бичээрэй.",
             f"The table has four expressions.{b}Write the numbers of all the expressions whose value is a negative real number.",
             ls(neg), [(ls(sorted(neg + [non])), "not-real", (f"${non}$ дугаартай илэрхийлэл бодит тоо биш. Ямар ч бодит тооны тэгш зэрэг сөрөг биш.", f"Expression ${non}$ is not a real number. No even power of a real number is negative.")),
                       (ls(sorted(neg + [pos])), "negative-exponent-negative", (f"${pos}$ дугаартай илэрхийллийн утга ${rat(m[pos])}$. Сөрөг илтгэгч урвуу тоог өгнө.", f"Expression ${pos}$ has the value ${rat(m[pos])}$. A negative exponent gives a reciprocal.")),
                       (ls([neg[0]]), "one-missed", (f"${neg[1]}$ дугаартай илэрхийллийн утга ${rat(m[neg[1]])}$, энэ нь бас сөрөг.", f"Expression ${neg[1]}$ has the value ${rat(m[neg[1]])}$, which is negative too."))],
             (f"{vals(0)}. ${non}$ дугаартай нь бодит тоо биш. Сөрөг нь {ls(neg)}.", f"{vals(0)}. Number ${non}$ is not a real number. The negative ones are {ls(neg)}."),
             ("Хасах тэмдэг хаана байгааг хараарай: хаалтан дотор, язгуурын өмнө эсвэл илтгэгчид.", "See where the minus sign stands: inside the brackets, in front of the root or in the exponent."),
             {0: ["Eq(-16**Rational(1,4), -2)", "Eq((-2)**3, -8)", "Eq(16**Rational(-1,4), Rational(1,2))"], 1: ["Eq((-3)**3, -27)", "Eq(-27**Rational(-1,3), -Rational(1,3))", "Eq(9**Rational(-1,2), Rational(1,3))"],
              2: ["Eq(-4**Rational(-1,2), -Rational(1,2))", "Eq((-2)**5, -32)", "Eq(4**Rational(-1,2), Rational(1,2))"]}[i])


@A.kind("modelling", 2, [((2, 8),), ((4, 9),), ((2, 4, 27),)])
def _(fs):
    k, pdt = len(fs), math.prod(fs)
    r = round(pdt ** (1 / k))
    assert r ** k == pdt
    c = lambda v: (f"${rat(v)}$ дахин", f"${rat(v)}$ times")
    seqm = ", ".join([f"эхний өдөр ${fs[0]}$ дахин", f"дараагийн өдөр ${fs[1]}$ дахин", *([f"гурав дахь өдөр ${fs[2]}$ дахин"] if k > 2 else [])])
    seqe = [f"on the first day it became ${fs[0]}$ times as large", f"on the second day ${fs[1]}$ times", *([f"on the third day ${fs[2]}$ times"] if k > 2 else [])]
    seqe = ", ".join(seqe[:-1]) + " and " + seqe[-1]
    root = q(pdt) if k == 2 else f"\\sqrt[{k}]{{{pdt}}}"
    return P(f"Нэг бичлэгийг үзсэн нийт хүний тоо {seqm} ихэсчээ. Хэрэв өдөр бүр ижил тооны дахин ихсээд ${k}$ өдрийн эцэст мөн энэ тоонд хүрсэн бол өдөрт хэд дахин ихсэх байсан бэ?",
             f"The total number of people who watched a clip grew: {seqe}. Suppose it had become the same number of times as large every day and had reached the same total after ${k}$ days. How many times as large would it have become each day?",
             c(r), [(c(Q(sum(fs), k)), "mean-of-factors", (f"Үржигчдийг нэмээд ${k}$ гэсэн тоонд хуваажээ. Өсөлтүүд үржигддэг тул дундаж нь язгуураар гарна.", f"The factors were added and divided by ${k}$. The growths multiply, so the equal factor comes from a root.")),
                    (c(Q(pdt, k)), "exponent-as-division", (f"${pdt}$ тоог ${k}$ гэсэн тоонд хуваажээ. $\\frac{{1}}{{{k}}}$ илтгэгч бол язгуур.", f"The number ${pdt}$ was divided by ${k}$. The exponent $\\frac{{1}}{{{k}}}$ is a root.")),
                    (c(pdt), "halfway", (f"Энэ нь ${k}$ өдрийн нийт өсөлт.", f"That is the growth over all ${k}$ days."))],
             (f"Нийт өсөлт ${' \\cdot '.join(map(str, fs))} = {pdt}$ дахин. Өдөрт $b$ дахин бол $b^{k} = {pdt}$, $b = {pdt}^{{1/{k}}} = {root} = {r}$.", f"The total growth is ${' \\cdot '.join(map(str, fs))} = {pdt}$ times. If the daily factor is $b$, then $b^{k} = {pdt}$ and $b = {pdt}^{{1/{k}}} = {root} = {r}$."),
             (f"${k}$ өдрийн нийт өсөлтийг эхлээд олоорой.", f"First find the growth over all ${k}$ days."), [f"Eq({r}**{k}, {'*'.join(map(str, fs))})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Язгуурыг хялбарчлах", "Simplifying radicals"),
         ("Квадрат язгуураас ижил үржигдэхүүний хос бүр, куб язгуураас гурвал бүр нэг хувиар гарна.", "Each pair of equal factors leaves a square root as one factor, and each triple leaves a cube root."),
         ("Язгуурыг хамгийн энгийн хэлбэрт оруулж, тэр хэлбэрээс тооны чанарыг унших.", "Write a radical in simplest form and read facts about the number from it."),
         ("$a \\ge 0,\\ b \\ge 0$ үед $\\sqrt{a^2b} = a\\sqrt{b}$. Хамгийн энгийн хэлбэрт язгуурын доор гүйцэд квадрат үржигдэхүүн үлдэхгүй.", "For $a \\ge 0,\\ b \\ge 0$ we have $\\sqrt{a^2b} = a\\sqrt{b}$. In simplest form no perfect square factor is left under the root."))


@B.kind("figure", 1, [({2: 5, 3: 4, 7: 1},), ({2: 7, 3: 3, 5: 1},), ({2: 3, 5: 4, 3: 1},)])
def _(ex):
    ex = dict(sorted(ex.items()))
    N = math.prod(p ** e for p, e in ex.items())
    a, c = split(N)[0], split(N, 3)[0]
    pa, pc = math.prod(p ** (e // 2) for p, e in ex.items()), math.prod(p ** (e // 3) for p, e in ex.items())
    assert (a, c) == (pa, pc)
    rad = math.prod(ex)
    tb = lambda x, y: table([x, *[f"${p}$" for p in ex]], [[y, *[f"${e}$" for e in ex.values()]]])
    pr1 = " \\cdot ".join(f"{p}^{e // 2}" if e // 2 > 1 else str(p) for p, e in ex.items() if e // 2)
    pr2 = " \\cdot ".join(f"{p}^{e // 3}" if e // 3 > 1 else str(p) for p, e in ex.items() if e // 3)
    return P(f"$N$ тоог анхны үржигдэхүүнд задалжээ. Хүснэгтэд үржигдэхүүн бүр хэдэн удаа орсныг бичсэн.{tb('Анхны тоо', 'Хэдэн удаа')}$\\sqrt{{N}} = a\\sqrt{{b}}$, $\\sqrt[3]{{N}} = c\\sqrt[3]{{d}}$ нь хамгийн энгийн язгуурт хэлбэр. $(a,\\ c)$ хосыг олоорой.",
             f"The number $N$ is written as a product of primes. The table says how many times each prime occurs.{tb('Prime', 'How many times')}In simplest radical form $\\sqrt{{N}} = a\\sqrt{{b}}$ and $\\sqrt[3]{{N}} = c\\sqrt[3]{{d}}$. Find the pair $(a,\\ c)$.",
             pr(a, c), [(pr(a, a), "pairs-for-cube", ("Куб язгуурт бас хос тоолжээ. Куб язгуураас гурвал бүр нэг хувиар гарна.", "Pairs were counted for the cube root too. A cube root releases one factor for each triple.")),
                        (pr(c, c), "triples-for-square", ("Квадрат язгуурт гурвал тоолжээ. Тэнд хос хэрэгтэй.", "Triples were counted for the square root. There it takes pairs.")),
                        (pr(rad, rad), "single-factor", ("Анхны тоо бүрээс нэг хувь гаргажээ. Хэдэн хос, хэдэн гурвал байгааг тоолно.", "One copy of each prime was taken out. Count how many pairs and how many triples there are."))],
             (f"Хос бүрээс нэг хувь: $a = {pr1} = {a}$. Гурвал бүрээс нэг хувь: $c = {pr2} = {c}$.".replace(f" = {a} = {a}", f" = {a}"), f"One copy from each pair: $a = {pr1} = {a}$. One copy from each triple: $c = {pr2} = {c}$."),
             ("Нэг анхны тооноос хэдэн хос, хэдэн гурвал гарахыг тоолоорой.", "Count how many pairs and how many triples each prime gives."),
             [f"Eq({N}, {a}**2*{split(N)[1]})", f"Eq({N}, {c}**3*{split(N, 3)[1]})"])


TILE = [(75, 5, [(1, 0), (1, 1), (0, 1), (2, 1), (1, 2), (1, 3), (2, 3)]), (32, 4, [(0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (2, 1)]), (80, 4, [(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (1, 3)])]


@B.kind("multi-step", 2, [0, 1, 2])
def _(i):
    A_, k, cells = TILE[i]
    c = Q(A_, k * k)
    assert c.q == 1 and split(c)[0] == 1
    st = set(cells)
    per = sum((x + dx, y + dy) not in st for x, y in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    pts = {f"p{x}{y}": (x, y) for x in range(k + 1) for y in range(k + 1)}
    ob = [polygon(f"p{x}{y}", f"p{x + 1}{y}", f"p{x + 1}{y + 1}", f"p{x}{y + 1}", fill=True) for x, y in cells]
    ob += [seg(f"p{j}0", f"p{j}{k}") for j in range(k + 1)] + [seg(f"p0{j}", f"p{k}{j}") for j in range(k + 1)]
    ans = cr(per, c)
    return P(f"Талбай нь ${A_}$ байх квадратыг зурагт үзүүлснээр ижил жижиг квадратуудад хуваажээ. Будсан дүрсийн периметрийг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.",
             f"A square of area ${A_}$ is divided into equal small squares as in the figure. Write the perimeter of the shaded shape in simplest radical form.",
             t_(ans), [(n(per * c), "area-for-side", (f"${c}$ бол жижиг квадратын талбай. Тал нь ${q(c)}$.", f"The number ${c}$ is the area of a small square. Its side is ${q(c)}$.")),
                       (t_(cr(len(cells), c)), "cells-counted", (f"Талуудыг биш, будсан ${len(cells)}$ квадратыг тоолжээ.", f"The ${len(cells)}$ shaded squares were counted, not the sides on the boundary.")),
                       (t_(cr(4 * len(cells), c)), "inner-sides", ("Дүрсийн дотор талын хэрчмүүдийг бас тоолжээ. Периметрт зөвхөн захын талууд орно.", "Segments inside the shape were counted too. Only the sides on the boundary belong to the perimeter.")),
                       (t_(cr(per, A_)), "area-for-side", ("Том квадратын талыг авчээ.", "The side of the large square was used."))],
             (f"Том квадратын тал $\\sqrt{{{A_}}} = {rt(A_)}$. Жижиг квадратын тал үүнээс ${k}$ дахин бага, ${q(c)}$. Дүрсийн захад ийм ${per}$ тал бий: ${per} \\cdot {q(c)} = {ans}$.",
              f"The side of the large square is $\\sqrt{{{A_}}} = {rt(A_)}$. The side of a small one is ${k}$ times shorter, ${q(c)}$. The boundary of the shape has ${per}$ such sides: ${per} \\cdot {q(c)} = {ans}$."),
             ("Нэг жижиг квадратын талыг эхлээд олоорой.", "First find the side of one small square."),
             [f"Eq({k}*{k}*{c}, {A_})", eq(f"{per}*sqrt({A_})/{k}", f"{per}*sqrt({c})")], fig=geo_fig(pts, ob, height=170))


@B.kind("reverse", 2, [(2, 50), (3, 100), (5, 200)])
def _(s, M):
    good = [s * k * k for k in range(1, M) if s * k * k <= M]
    assert good == [x for x in range(1, M + 1) if split(x)[1] == s]
    r = len(good)
    return P(f"$1$-ээс ${M}$ хүртэлх натурал $x$ тоонуудын хэдэд нь $\\sqrt{{x}} = k\\sqrt{{{s}}}$ байх вэ? Энд $k$ нь натурал тоо.",
             f"For how many natural numbers $x$ from $1$ to ${M}$ is $\\sqrt{{x}} = k\\sqrt{{{s}}}$, where $k$ is a natural number?",
             n(r), [(n(M // s), "multiples-counted", (f"${s}$ тооны бүх үржвэрийг тоолжээ. Жишээ нь ${2 * s if s != 2 else 6}$ тооны язгуур энэ хэлбэрт орохгүй.", f"All multiples of ${s}$ were counted. The root of ${2 * s if s != 2 else 6}$, for example, does not have this form.")),
                    (n(r - 1), "k-one-missed", (f"$k = 1$ бас болно: $x = {s}$.", f"The value $k = 1$ is allowed too: $x = {s}$.")),
                    (n(math.isqrt(M)), "squares-counted", ("Гүйцэд квадратуудыг тоолжээ. Тэдний язгуур бүхэл тоо.", "The perfect squares were counted. Their roots are whole numbers."))],
             (f"$x = {s}k^2$ байна. ${M}$-аас ихгүй нь: {ls(good)}.".replace(f"${M}$-аас", W(M, "abl")) + f" Нийт ${r}$.", f"We need $x = {s}k^2$. Those not greater than ${M}$: {ls(good)}. There are ${r}$."),
             ("Тэнцэтгэлийн хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Square both sides of the equality."), [f"Eq({s}*{r}**2, {good[-1]})", f"{good[-1]} <= {M}", f"{s}*{r + 1}**2 > {M}"])


@B.kind("reverse", 3, [(6, 300), (5, 250), (4, 200)])
def _(a, M):
    ok = [N for N in range(1, M) if split(N)[0] == a and split(N)[1] > 1]
    N = ok[-1]
    top = (M - 1) // (a * a)
    b = N // (a * a)
    skip = [x for x in range(b + 1, top + 1)]
    sk = lambda j: ", ".join(f"$b = {x}$ үед ${rt(x * a * a)}$" if j == 0 else f"for $b = {x}$ it becomes ${rt(x * a * a)}$" for x in reversed(skip))
    return P(f"$\\sqrt{{N}}$ язгуурын хамгийн энгийн хэлбэр нь ${a}\\sqrt{{b}}$, $b > 1$. $N$ натурал бөгөөд $N < {M}$ бол $N$-ийн хамгийн их утгыг олоорой.",
             f"The simplest form of $\\sqrt{{N}}$ is ${a}\\sqrt{{b}}$ with $b > 1$. $N$ is a natural number and $N < {M}$. Find the greatest possible value of $N$.",
             n(N), [(n(top * a * a), "not-fully-simplified", (f"$b = {top}$ үед язгуурын доор гүйцэд квадрат үржигдэхүүн үлдэнэ: $\\sqrt{{{top * a * a}}} = {rt(top * a * a)}$.", f"With $b = {top}$ a perfect square factor is still under the root: $\\sqrt{{{top * a * a}}} = {rt(top * a * a)}$.")),
                    (n(b * a), "coefficient-not-squared", (f"${a}$ тоо язгуур дотор ${a}^2$ болж орно.", f"The number ${a}$ goes back under the root as ${a}^2$.")),
                    (n(ok[-2]), "not-greatest", ("Нөхцөл биелнэ, гэхдээ үүнээс их утга бий.", "The condition holds, but there is a greater value."))],
             (f"$N = {a * a}b < {M}$ тул $b \\le {top}$. Хамгийн энгийн хэлбэрт $b$ гүйцэд квадрат үржигдэхүүнгүй. Гэвч {sk(0)} болно. Иймд $b = {b}$, $N = {a * a} \\cdot {b} = {N}$.", f"Since $N = {a * a}b < {M}$, we have $b \\le {top}$. In simplest form $b$ has no perfect square factor. But {sk(1)}. So $b = {b}$ and $N = {a * a} \\cdot {b} = {N}$."),
             (f"$N$-ийг $b$-ээр илэрхийлээд, $b$ ямар байж болохгүйг бодоорой.", f"Express $N$ by $b$ and think about what $b$ may not be."), [f"Eq({a}**2*{b}, {N})", f"{N} < {M}", *[f"Eq({x}, {split(x)[0]}**2*{split(x)[1]})" for x in skip]])


BAD = [
    ([("\\sqrt{9x^2}", "3x"), ("\\sqrt{x^{16}}", "x^4"), ("\\sqrt{x^9}", "x^4\\sqrt{x}"), ("\\sqrt[3]{x^6}", "x^2")], 1, "x^8", ["x^{14}", "x^{32}"],
     (("Илтгэгчээс $2$-ыг хасжээ.", "The number $2$ was subtracted from the exponent."), ("Илтгэгчийг $2$ дахин ихэсгэжээ. Язгуур авахад $2$ дахин багасна.", "The exponent was doubled. A root halves it.")), "x^{16} = \\left(x^8\\right)^2", "Eq(sqrt(2**16), 2**8)"),
    ([("\\sqrt{x^6}", "x^3"), ("\\sqrt[3]{8x^3}", "2x"), ("\\sqrt{x^{25}}", "x^5"), ("\\sqrt{16x}", "4\\sqrt{x}")], 2, "x^{12}\\sqrt{x}", ["x^{12}", "x^{23}"],
     (("Ганц үлдсэн $x$ алга болжээ.", "The single $x$ that is left over has been lost."), ("Илтгэгчээс $2$-ыг хасжээ.", "The number $2$ was subtracted from the exponent.")), "x^{25} = \\left(x^{12}\\right)^2 \\cdot x", "Eq(sqrt(2**25), 2**12*sqrt(2))"),
    ([("\\sqrt[3]{x^{27}}", "x^3"), ("\\sqrt{25x^4}", "5x^2"), ("\\sqrt[3]{x^4}", "x\\sqrt[3]{x}"), ("\\sqrt{x^{10}}", "x^5")], 0, "x^9", ["x^{24}", "x^{81}"],
     (("Илтгэгчээс $3$-ыг хасжээ.", "The number $3$ was subtracted from the exponent."), ("Илтгэгчийг $3$ дахин ихэсгэжээ. Куб язгуур авахад $3$ дахин багасна.", "The exponent was multiplied by $3$. A cube root divides it by $3$.")), "x^{27} = \\left(x^9\\right)^3", "Eq((2**27)**Rational(1,3), 2**9)"),
]


@B.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    ex, k, ans, wr, fb, wh, chk = BAD[i]
    a, b = T2(("Дугаар", "Тэнцэтгэл"), ("No.", "Equality"), [f"${l} = {r}$" for l, r in ex])
    return P(f"$x > 0$. Хүснэгтийн нэг тэнцэтгэлийн баруун тал буруу.{a}Тэр баруун талд юу бичих ёстойг хамгийн энгийн хэлбэрээр бичээрэй.",
             f"Let $x > 0$. The right side of one equality in the table is wrong.{b}Write what that right side should be, in simplest form.",
             t_(ans), [(t_(ex[k][1]), "root-of-exponent", ("Илтгэгчээс язгуур авчээ. Зэргийн илтгэгчийг язгуурын индексэд хуваана.", "A root of the exponent was taken. The exponent is divided by the index of the root.")), *[(t_(w), "arith", f) for w, f in zip(wr, fb)]],
             (f"${k + 1}$ дугаартай тэнцэтгэл буруу. ${wh}$ тул ${ex[k][0]} = {ans}$. Бусад гурав нь зөв.", f"Equality ${k + 1}$ is wrong. Since ${wh}$, we have ${ex[k][0]} = {ans}$. The other three are right."),
             ("Баруун талыг зохих зэрэгт дэвшүүлээд язгуурын доорхтой жишээрэй.", "Raise each right side to the matching power and compare it with what is under the root."), [chk])


@B.kind("figure", 2, [(5, 3), (2, 4), (7, 2)])
def _(x, k):
    v = x * k * k
    fig = plane(x=(0, 9), y=(0, 4), paths=curve(lambda t: math.sqrt(t), (0, 9), (0, 4), 160), points=[(x, math.sqrt(x), "A")], xStep=1, yStep=1)
    assert v > 9
    nm = {2: ("хоёр", "twice"), 3: ("гурав", "three times"), 4: ("дөрөв", "four times")}[k]
    return P(f"Зурагт $y = \\sqrt{{x}}$ функцийн график ба түүн дээрх $A$ цэгийг үзүүлэв. $A$-гийн $x$ координат бүхэл тоо. $B$ цэг мөн энэ график дээр, гэхдээ зургийн гадна байна. $B$-ийн $y$ координат $A$-гийн $y$ координатаас ${k}$ дахин их. $B$-ийн $x$ координатыг олоорой.",
             f"The figure shows the graph of $y = \\sqrt{{x}}$ and a point $A$ on it. The $x$-coordinate of $A$ is a whole number. The point $B$ is on the same graph but outside the figure. The $y$-coordinate of $B$ is ${k}$ times the $y$-coordinate of $A$. Find the $x$-coordinate of $B$.",
             n(v), [(n(x * k), "factor-not-squared", (f"${k}$ язгуур дотор ${k}^2$ болж орно: ${k}\\sqrt{{{x}}} = \\sqrt{{{k}^2 \\cdot {x}}}$.", f"The factor ${k}$ goes under the root as ${k}^2$: ${k}\\sqrt{{{x}}} = \\sqrt{{{k}^2 \\cdot {x}}}$.")),
                    (n(x + k * k), "added-not-multiplied", (f"${k * k}$-г нэмжээ. Язгуур дотор үржүүлнэ.".replace(f"${k * k}$-г", W(k * k, "acc")), f"The number ${k * k}$ was added. Under the root it multiplies.")),
                    (n(k * k), "point-forgotten", ("$A$ цэгийн $x$ координатыг ашиглаагүй байна.", "The $x$-coordinate of $A$ was not used."))],
             (f"Зургаас $A$-гийн $x$ координат ${x}$, $y$ координат нь $\\sqrt{{{x}}}$. $B$-ийн $y$ координат ${k}\\sqrt{{{x}}} = \\sqrt{{{k * k} \\cdot {x}}} = \\sqrt{{{v}}}$. Иймд $x = {v}$.", f"In the figure $A$ has $x$-coordinate ${x}$, so its $y$-coordinate is $\\sqrt{{{x}}}$. The $y$-coordinate of $B$ is ${k}\\sqrt{{{x}}} = \\sqrt{{{k * k} \\cdot {x}}} = \\sqrt{{{v}}}$. So $x = {v}$."),
             ("$A$-гийн $x$ координатыг зургаас уншаад, $B$-ийн $y$ координатыг нэг язгуураар бичээрэй.", "Read the $x$-coordinate of $A$ from the figure and write the $y$-coordinate of $B$ as a single root."),
             [eq(f"{k}*sqrt({x})", f"sqrt({v})")], fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Ижил язгуурт гишүүдийг нэмэх", "Adding like radicals"),
         ("Гишүүн бүрийг эхлээд хялбарчилна. Язгуурын доорх тоо ижил болбол коэффициентүүдийг нэмнэ.", "Simplify every term first. When the numbers under the roots are the same, add the coefficients."),
         ("Урт, дараалал, тэгшитгэлд орсон язгууруудыг ижил язгуурт болгож нэгтгэх.", "Turn the roots in lengths, sequences and equations into like radicals and combine them."),
         ("$a\\sqrt{c} + b\\sqrt{c} = (a + b)\\sqrt{c}$. $\\sqrt{a} + \\sqrt{b}$ ерөнхийдөө $\\sqrt{a + b}$-тэй тэнцэхгүй.", "$a\\sqrt{c} + b\\sqrt{c} = (a + b)\\sqrt{c}$. In general $\\sqrt{a} + \\sqrt{b}$ is not $\\sqrt{a + b}$."))


@C.kind("compare", 2, [([(7, 8, 15), (8, 18, 32), (20, 45, 125), (12, 27, 48)],), ([(3, 12, 27), (2, 18, 20), (20, 45, 80), (8, 8, 16)],), ([(6, 10, 16), (12, 48, 75), (5, 45, 50), (18, 50, 128)],)])
def _(R_):
    on = [i + 1 for i, (a, b, c) in enumerate(R_) if sp.simplify(sp.sqrt(a) + sp.sqrt(b) - sp.sqrt(c)) == 0]
    assert len(on) == 1 and all(math.sqrt(a) + math.sqrt(b) >= math.sqrt(c) - 1e-9 and math.sqrt(c) + min(math.sqrt(a), math.sqrt(b)) > max(math.sqrt(a), math.sqrt(b)) for a, b, c in R_)
    k = on[0]
    a, b, c = R_[k - 1]
    trap = [i + 1 for i, (x, y, z) in enumerate(R_) if x + y == z]
    fb = {j: (("$\\sqrt{a} + \\sqrt{b} = \\sqrt{a + b}$ гэж бодсон байна. Нийлбэрийн язгуур ингэж салдаггүй.", "This uses $\\sqrt{a} + \\sqrt{b} = \\sqrt{a + b}$. The root of a sum does not split like that.") if j in trap else ("Хялбарчилж нэмбэл $AB + BC$ нь $AC$-ээс их гарна.", "After simplifying, $AB + BC$ comes out greater than $AC$.")) for j in range(1, 5)}
    T = lambda h: rows_((h, "$AB$", "$BC$", "$AC$"), [[t_(q(x)) for x in r] for r in R_])
    return P(f"Хүснэгтийн мөр бүр $A$, $B$, $C$ гурван цэгийн хоорондох зайг заана.{T('Мөр')}Нэг мөрөнд л $B$ цэг $AC$ хэрчим дээр оршино. Тэр мөрийн дугаарыг бичээрэй.",
             f"Each row of the table gives the distances between three points $A$, $B$, $C$.{T('Row')}In just one row the point $B$ lies on the segment $AC$. Write the number of that row.",
             n(k), others(k, fb=fb),
             (f"$B$ цэг $AC$ хэрчим дээр байвал $AB + BC = AC$. ${k}$ дугаартай мөрөнд ${rt(a)} + {rt(b)} = {rt(c)}$ биелнэ. Бусад мөрөнд нийлбэр нь $AC$-ээс их.", f"If $B$ is on the segment $AC$, then $AB + BC = AC$. In row ${k}$ we have ${rt(a)} + {rt(b)} = {rt(c)}$. In the other rows the sum is greater than $AC$."),
             ("$B$ цэг $AC$ хэрчим дээр байвал гурван зай хоорондоо ямар холбоотой вэ?", "How are the three distances linked when $B$ is on the segment $AC$?"),
             [eq(f"sqrt({a})+sqrt({b})", f"sqrt({c})"), *[f"sqrt({x})+sqrt({y}) > sqrt({z})" for j, (x, y, z) in enumerate(R_) if j != k - 1]])


def tri(a, b, c):
    """Points of the triangle with AB = c, BC = a, CA = b."""
    x = (b * b + c * c - a * a) / (2 * c)
    return (0, 0), (c, 0), (x, math.sqrt(b * b - x * x))


@C.kind("multi-step", 2, [(2, (3, 4, 5), 2), (3, (2, 3, 3), 1), (5, (3, 4, 5), 1)])
def _(s, tr, w):
    per = sum(tr)
    x = Q(per, 2) - w
    N = [c * c * s for c in tr]
    assert x.q == 1 and x != w
    f = math.sqrt(s)
    Ap, Bp, Cp = tri(tr[0] * f, tr[1] * f, tr[2] * f)
    X, W_ = float(x) * f, w * f
    g = Bp[0] + 0.32 * (Bp[0] + X)
    pts = {"A": Ap, "B": Bp, "C": Cp, "D": (g, 0), "E": (g + X, 0), "F": (g + X, W_), "G": (g, W_)}
    fig = geo_fig(pts, [seg("A", "B", f"√{N[2]}"), seg("B", "C", f"√{N[0]}"), seg("C", "A", f"√{N[1]}"), seg("D", "E", "x"), seg("E", "F", f"√{w * w * s}"), seg("F", "G"), seg("G", "D")], height=170)
    bad = Q(per) - w
    return P("Зурагт үзүүлсэн гурвалжин ба тэгш өнцөгтийн периметр тэнцүү. $x$-ийг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.", "The triangle and the rectangle in the figure have equal perimeters. Write $x$ in simplest radical form.",
             t_(cr(x, s)), [(t_(cr(Q(per) - 2 * w, s)), "halfway", ("Энэ нь $2x$. Хоёр талыг $2$-т хуваана.", "That is $2x$. Divide both sides by $2$.")),
                            (t_(cr(bad, s)), "one-side-each", ("Тэгш өнцөгтийн периметрт тал бүр хоёр удаа орно.", "Each side of the rectangle counts twice in its perimeter.")),
                            (t_(cr(Q(per, 2), s)), "side-forgotten", ("Тэгш өнцөгтийн нөгөө талыг хасаагүй байна.", "The other side of the rectangle was not subtracted."))],
             (f"Гурвалжны периметр ${cr(tr[0], s)} + {cr(tr[1], s)} + {cr(tr[2], s)} = {cr(per, s)}$. $2x + 2 \\cdot {q(w * w * s) if w > 1 else q(s)} = {cr(per, s)}$ тул $2x = {cr(per - 2 * w, s)}$, $x = {cr(x, s)}$.",
              f"The perimeter of the triangle is ${cr(tr[0], s)} + {cr(tr[1], s)} + {cr(tr[2], s)} = {cr(per, s)}$. From $2x + 2 \\cdot {q(w * w * s) if w > 1 else q(s)} = {cr(per, s)}$ we get $2x = {cr(per - 2 * w, s)}$ and $x = {cr(x, s)}$."),
             (f"Бүх язгуурыг $\\sqrt{{{s}}}$-ээр илэрхийлээрэй.", f"Write every root in terms of $\\sqrt{{{s}}}$."),
             [eq(f"2*{x}*sqrt({s})+2*sqrt({w * w * s})", "+".join(f"sqrt({y})" for y in N))], fig=fig)


@C.kind("reverse", 2, [(75, 12), (98, 32), (125, 20)])
def _(A_, a_):
    R1, s = split(A_)
    r1, s2 = split(a_)
    assert s == s2
    R_, r_ = math.sqrt(A_), math.sqrt(a_)
    k = 5 / R_
    pts = {"O": (0, 0), "p": (5, 0)}
    fig = geo_fig(pts, [circle("O", 5, fill=True), circle("O", r_ * k, fill="paper"), circle("O", r_ * k)], show="O", height=170)
    return P(f"Зурагт нэг $O$ төвтэй хоёр тойргоор хүрээлэгдсэн цагирагийг будсан. Том дугуйн талбай ${A_}\\pi$ см², жижиг дугуйнх ${a_}\\pi$ см². Цагирагийн өргөнийг, өөрөөр хэлбэл хоёр радиусын ялгаврыг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.",
             f"In the figure the ring between two circles with the same centre $O$ is shaded. The large disc has area ${A_}\\pi$ cm² and the small disc ${a_}\\pi$ cm². Write the width of the ring, that is the difference of the two radii, in simplest radical form.",
             u(cr(R1 - r1, s), "см", "cm"),
             [(u(rt(A_ - a_), "см", "cm"), "root-of-difference", (f"$\\sqrt{{{A_}}} - \\sqrt{{{a_}}}$ ялгаврыг $\\sqrt{{{A_} - {a_}}}$ гэж бичжээ. Ялгаврын язгуур ингэж салдаггүй.", f"The difference $\\sqrt{{{A_}}} - \\sqrt{{{a_}}}$ was written as $\\sqrt{{{A_} - {a_}}}$. The root of a difference does not split.")),
              (u(cr(R1 + r1, s), "см", "cm"), "sum-of-radii", ("Радиусуудыг нэмжээ. Өргөн нь ялгавар.", "The radii were added. The width is their difference.")), (u(A_ - a_, "см", "cm"), "root-forgotten", ("Радиусын квадратуудыг хасаад язгуур аваагүй байна.", "The squares of the radii were subtracted and no root was taken."))],
             (f"Радиусууд нь $\\sqrt{{{A_}}} = {rt(A_)}$ ба $\\sqrt{{{a_}}} = {rt(a_)}$. Өргөн нь ${rt(A_)} - {rt(a_)} = {cr(R1 - r1, s)}$ см.", f"The radii are $\\sqrt{{{A_}}} = {rt(A_)}$ and $\\sqrt{{{a_}}} = {rt(a_)}$. The width is ${rt(A_)} - {rt(a_)} = {cr(R1 - r1, s)}$ cm."),
             ("Дугуй бүрийн радиусыг талбайгаас нь олоорой.", "Find each radius from the area of its disc."), [eq(f"sqrt({A_})-sqrt({a_})", f"{R1 - r1}*sqrt({s})")], fig=fig)


@C.kind("multi-step", 2, [(3, 2, 1, 10), (2, 2, 2, 8), (5, 5, -1, 9)])
def _(s, a, d, k):
    t = [a + d * i for i in range(3)]
    N = [x * x * s for x in t]
    ans = a + d * (k - 1)
    v2 = N[0] + (N[1] - N[0]) * (k - 1)
    wr = [(t_(cr(ans + d, s)), "off-by-one", (f"Ялгаврыг ${k}$ удаа нэмжээ. Эхний гишүүнээс ${k}$ дугаар гишүүн хүртэл ${k - 1}$ алхам бий.", f"The common difference was added ${k}$ times. There are ${k - 1}$ steps from the first term to term ${k}$."))]
    if v2 > 0:
        wr.append((t_(rt(v2)), "radicand-sequence", (f"Язгуурын доорх тоонуудыг арифметик прогресс гэж үзжээ. ${N[0]}$, ${N[1]}$, ${N[2]}$ тоонуудын ялгавар тогтмол биш.", f"The numbers under the roots were taken for an arithmetic sequence. But ${N[0]}$, ${N[1]}$, ${N[2]}$ have no common difference.")))
    wr += [(t_(cr(a * k, s)), "first-times-n", (f"Эхний гишүүнийг ${k}$ удаа авчээ. Ялгавар нь ${cr(d, s)}$.", f"The first term was multiplied by ${k}$. The common difference is ${cr(d, s)}$.")),
           (t_(cr(ans - d, s)), "off-by-one", (f"Энэ нь ${k - 1}$ дугаар гишүүн.", f"That is term number ${k - 1}$."))]
    return P(f"Арифметик прогрессийн эхний гурван гишүүн нь ${q(N[0])}$, ${q(N[1])}$, ${q(N[2])}$. ${k}$ дугаар гишүүнийг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.", f"The first three terms of an arithmetic sequence are ${q(N[0])}$, ${q(N[1])}$, ${q(N[2])}$. Write term number ${k}$ in simplest radical form.",
             t_(cr(ans, s)), wr,
             (f"Хялбарчилбал ${cr(t[0], s)}$, ${cr(t[1], s)}$, ${cr(t[2], s)}$, ялгавар нь ${cr(d, s)}$. ${k}$ дугаар гишүүн ${cr(a, s)} + {k - 1} \\cdot {('(' + cr(d, s) + ')') if d < 0 else cr(d, s)} = {cr(ans, s)}$.", f"Simplified, the terms are ${cr(t[0], s)}$, ${cr(t[1], s)}$, ${cr(t[2], s)}$, and the common difference is ${cr(d, s)}$. Term ${k}$ is ${cr(a, s)} + {k - 1} \\cdot {('(' + cr(d, s) + ')') if d < 0 else cr(d, s)} = {cr(ans, s)}$."),
             ("Гурван гишүүнийг хялбарчилбал прогрессийн ялгавар харагдана.", "Simplify the three terms and the common difference appears."),
             [eq(f"sqrt({N[1]})-sqrt({N[0]})", f"sqrt({N[2]})-sqrt({N[1]})"), eq(f"sqrt({N[0]})+{k - 1}*(sqrt({N[1]})-sqrt({N[0]}))", f"{ans}*sqrt({s})")])


@C.kind("reverse", 3, [(2, 2, 3, 30), (3, 2, 5, 30), (5, 2, 3, 21)])
def _(s, a, b, tot):
    sol = [(x, y) for x in range(1, tot) for y in range(1, tot) if a * x + b * y == tot]
    zero = [(x, y) for x in range(tot + 1) for y in range(tot + 1) if a * x + b * y == tot]
    r = len(sol)
    A_, B_, T_ = a * a * s, b * b * s, tot * tot * s
    show = ", ".join(pr(*p) for p in sol)
    assert len(zero) > r >= 2
    return P(f"Урт нь ${q(T_)}$ м зурвасыг ${q(A_)}$ м ба ${q(B_)}$ м урттай хавтангуудаар зайгүй, давхардуулахгүйгээр уртаар нь дараалуулан хучна. Хавтанг таслахгүй, хоёр төрлийг хоёуланг нь хэрэглэнэ. Төрөл бүрээс хэдийг авахыг хэдэн янзаар тогтоож болох вэ?",
             f"A strip ${q(T_)}$ m long is covered end to end, without gaps or overlaps, by boards ${q(A_)}$ m and ${q(B_)}$ m long. No board is cut and both kinds are used. In how many ways can the numbers of boards of the two kinds be chosen?",
             n(r), [(n(len(zero)), "zero-allowed", ("Зөвхөн нэг төрлийн хавтантай тохиолдлыг бас тоолжээ. Хоёр төрөл хоёулаа хэрэгтэй.", "Cases with only one kind of board were counted too. Both kinds must be used.")),
                    (n(r - 1), "one-missed", ("Нэг боломж дутуу байна. Хавтангийн тоог дараалуулан шалгаарай.", "One possibility is missing. Try the numbers of boards in order.")),
                    (n(r + len(zero)), "arith", ("Хэт олон. Хялбарчилсны дараах тэгшитгэлийн натурал шийдүүдийг жагсаагаарай.", "That is too many. List the solutions in natural numbers of the equation you get after simplifying."))],
             (f"Хялбарчилбал ${cr(a, s)}$ ба ${cr(b, s)}$ урттай хавтангаар ${cr(tot, s)}$ м дүүргэнэ. Тоонууд нь $x$, $y$ бол ${a}x + {b}y = {tot}$. Натурал шийдүүд: {show}. Нийт ${r}$ янз.", f"Simplified, boards of ${cr(a, s)}$ and ${cr(b, s)}$ must fill ${cr(tot, s)}$ m. If their numbers are $x$ and $y$, then ${a}x + {b}y = {tot}$. The solutions in natural numbers: {show}. There are ${r}$ ways."),
             ("Гурван уртыг ижил язгуурт болговол бүхэл тоон тэгшитгэл гарна.", "Write the three lengths with the same root, and an equation in whole numbers appears."),
             [f"Eq({a}*{x}+{b}*{y}, {tot})" for x, y in sol] + [eq(f"sqrt({T_})", f"{tot}*sqrt({s})")])


@C.kind("multi-step", 3, [(2, 4, 1, (1, 1), (1, -1)), (3, 3, 1, (2, 1), (1, 1)), (5, 4, 1, (1, 3), (1, -1))])
def _(s, x, y, e, f):
    ev = lambda c: c[0] * x + c[1] * y
    R1, R2 = ev(e), ev(f)
    N1, N2 = R1 * R1 * s, R2 * R2 * s
    lhs = lambda c: ("" if c[0] == 1 else str(c[0])) + "x " + ("+ " if c[1] > 0 else "- ") + ("" if abs(c[1]) == 1 else str(abs(c[1]))) + "y"
    ans = x * y * s
    return P(f"$x$, $y$ тоонууд ${lhs(e)} = {q(N1)}$ ба ${lhs(f)} = {q(N2)}$ тэгшитгэлийг хоёуланг нь хангана. $xy$ үржвэрийг олоорой.", f"The numbers $x$ and $y$ satisfy both ${lhs(e)} = {q(N1)}$ and ${lhs(f)} = {q(N2)}$. Find the product $xy$.",
             n(ans), [(n(x * y), "roots-not-multiplied", (f"Зөвхөн коэффициентүүдийг үржүүлжээ. $\\sqrt{{{s}}} \\cdot \\sqrt{{{s}}} = {s}$ бас орно.", f"Only the coefficients were multiplied. There is also $\\sqrt{{{s}}} \\cdot \\sqrt{{{s}}} = {s}$.")),
                      (t_(cr(x * y, s)), "one-root-lost", (f"$\\sqrt{{{s}}}$ хоёр удаа үржигдэнэ, нэг удаа биш.", f"The root $\\sqrt{{{s}}}$ is a factor twice, not once.")),
                      (t_(cr(x + y, s)), "sum-for-product", ("Энэ нь $x + y$. Бодлогод үржвэрийг асуусан.", "That is $x + y$. The question asks for the product."))],
             (f"Баруун талууд нь ${cr(R1, s)}$ ба ${cr(R2, s)}$. Системийг бодвол $x = {cr(x, s)}$, $y = {cr(y, s)}$. $xy = {x * y if x * y > 1 else ''} \\cdot {s} = {ans}$.", f"The right sides are ${cr(R1, s)}$ and ${cr(R2, s)}$. Solving the system gives $x = {cr(x, s)}$ and $y = {cr(y, s)}$. So $xy = {x * y if x * y > 1 else ''} \\cdot {s} = {ans}$."),
             ("Баруун талуудыг хялбарчлаад, нэг хувьсагчийг арилгаарай.", "Simplify the right sides, then eliminate one of the unknowns."),
             [eq(f"{e[0]}*{x}*sqrt({s})+({e[1]})*{y}*sqrt({s})", f"sqrt({N1})"), eq(f"{f[0]}*{x}*sqrt({s})+({f[1]})*{y}*sqrt({s})", f"sqrt({N2})"), f"Eq({x}*{y}*{s}, {ans})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Язгуурыг үржүүлэх", "Multiplying radicals"),
         ("Коэффициентүүдийг тусад нь, язгуурын доорх тоонуудыг тусад нь үржүүлнэ.", "Multiply the coefficients together and the numbers under the roots together."),
         ("Талбай, Пифагорын теорем, график, перпендикуляр шулуунд язгууртай илэрхийллийг үржүүлэх.", "Multiply expressions with roots in areas, the Pythagorean theorem, graphs and perpendicular lines."),
         ("$\\left(a\\sqrt{b}\\right)^2 = a^2b$, $\\left(\\sqrt{a} + b\\right)\\left(\\sqrt{a} - b\\right) = a - b^2$.", "$\\left(a\\sqrt{b}\\right)^2 = a^2b$, $\\left(\\sqrt{a} + b\\right)\\left(\\sqrt{a} - b\\right) = a - b^2$."))


@D.kind("figure", 1, [(2, 2, 5, 3), (3, 2, 4, 3), (5, 1, 3, 2)])
def _(s, a, b, h):
    N = [x * x * s for x in (a, b, h)]
    v = Q((a + b) * h * s, 2)
    f = math.sqrt(s)
    off = 0.35 * (b - a) * f
    pts = {"A": (0, 0), "B": (b * f, 0), "C": (off + a * f, h * f), "D": (off, h * f), "H": (off, 0), "hl": (off + 0.13 * b * f, h * f / 2)}
    fig = geo_fig(pts, [seg("A", "B", f"√{N[1]}"), seg("B", "C"), seg("C", "D", f"√{N[0]}" if a > 1 else f"√{s}"), seg("D", "A"), seg("D", "H", dashed=True), note("hl", f"√{N[2]}"), ang("H", "D", "B", right=True)], height=170)
    qa = q(N[0])
    return P("Зурагт трапецын хоёр суурь ба өндрийн уртыг өгчээ. Талбайг олоорой.", "The figure gives the two bases and the height of a trapezoid. Find its area.", n(v),
             [(n(2 * v), "half-forgotten", ("Суурийн нийлбэрийг өндрөөр үржүүлээд $2$-т хуваагаагүй байна.", "The sum of the bases was multiplied by the height and not divided by $2$.")),
              (n(Q((a + b) * h, 2)), "roots-not-multiplied", (f"Зөвхөн коэффициентүүдийг үржүүлжээ. $\\sqrt{{{s}}} \\cdot \\sqrt{{{s}}} = {s}$ бас орно.", f"Only the coefficients were multiplied. There is also $\\sqrt{{{s}}} \\cdot \\sqrt{{{s}}} = {s}$.")),
              (t_(cr(Q((a + b) * h, 2), s)), "one-root-lost", (f"$\\sqrt{{{s}}}$ хоёр удаа үржигдэх ёстой.", f"The root $\\sqrt{{{s}}}$ must be a factor twice."))],
             (f"${q(N[1])} + {qa} = {cr(b, s)} + {cr(a, s)} = {cr(a + b, s)}$, өндөр нь ${cr(h, s)}$. Талбай $\\frac{{1}}{{2}} \\cdot {cr(a + b, s)} \\cdot {cr(h, s)} = {rat(v)}$.", f"${q(N[1])} + {qa} = {cr(b, s)} + {cr(a, s)} = {cr(a + b, s)}$ and the height is ${cr(h, s)}$. The area is $\\frac{{1}}{{2}} \\cdot {cr(a + b, s)} \\cdot {cr(h, s)} = {rat(v)}$."),
             ("Гурван уртыг хялбарчлаад трапецын талбайн томьёонд орлуулаарай.", "Simplify the three lengths and put them into the formula for the area of a trapezoid."),
             [eq(f"(sqrt({N[0]})+sqrt({N[1]}))*sqrt({N[2]})/2", S(v))], fig=fig)


@D.kind("multi-step", 2, [(27, 12), (50, 18), (45, 5)])
def _(A_, a_):
    R1, s = split(A_)
    r1, s2 = split(a_)
    assert s == s2
    v = r1 * (R1 - r1) * s
    x, y = math.sqrt(A_), math.sqrt(a_)
    pts = {"a": (0, 0), "b": (x, 0), "c": (x, x), "d": (0, x), "e": (x + y, 0), "f": (x + y, y), "g": (x, y), "h": (x + y, x), "m": (x / 2, x / 2), "k": (x + y / 2, y / 2)}
    fig = geo_fig(pts, [polygon("g", "f", "h", "c", fill=True), polygon("a", "b", "c", "d"), polygon("b", "e", "f", "g"), polygon("a", "e", "h", "d"), note("m", A_), note("k", a_)], height=170)
    return P(f"Тэгш өнцөгт дотор талбай нь ${A_}$ ба ${a_}$ байх хоёр квадратыг зурагт үзүүлснээр байрлуулжээ. Будсан хэсгийн талбайг олоорой.", f"Two squares of areas ${A_}$ and ${a_}$ stand in a rectangle as in the figure. Find the area of the shaded part.",
             n(v), [(n(A_ - a_), "area-difference", ("Квадратуудын талбайг хасжээ. Будсан хэсгийн өргөн нь жижиг квадратын талтай, өндөр нь хоёр талын ялгавартай тэнцүү.", "The areas of the squares were subtracted. The shaded part is as wide as the small square, and its height is the difference of the sides.")),
                    (n(R1 * r1 * s), "small-square-included", ("Будсан хэсгийн доорх жижиг квадратыг бас оруулжээ.", "The small square under the shaded part was included.")),
                    (n(r1 * (R1 - r1)), "roots-not-multiplied", (f"Зөвхөн коэффициентүүдийг үржүүлжээ. $\\sqrt{{{s}}} \\cdot \\sqrt{{{s}}} = {s}$ бас орно.", f"Only the coefficients were multiplied. There is also $\\sqrt{{{s}}} \\cdot \\sqrt{{{s}}} = {s}$."))],
             (f"Талууд нь ${rt(A_)}$ ба ${rt(a_)}$. Будсан хэсгийн өргөн ${rt(a_)}$, өндөр ${rt(A_)} - {rt(a_)} = {cr(R1 - r1, s)}$. Талбай ${rt(a_)} \\cdot {cr(R1 - r1, s)} = {v}$.", f"The sides are ${rt(A_)}$ and ${rt(a_)}$. The shaded part is ${rt(a_)}$ wide and ${rt(A_)} - {rt(a_)} = {cr(R1 - r1, s)}$ high. Its area is ${rt(a_)} \\cdot {cr(R1 - r1, s)} = {v}$."),
             ("Квадратуудын талаас будсан тэгш өнцөгтийн хоёр талыг олоорой.", "Use the sides of the squares to find the two sides of the shaded rectangle."),
             [eq(f"sqrt({a_})*(sqrt({A_})-sqrt({a_}))", v), eq(f"(sqrt({A_})+sqrt({a_}))*sqrt({A_})-{A_}-{a_}", v)], fig=fig)


@D.kind("figure", 2, [(7, 3), (5, 1), (11, 5)])
def _(p, r):
    a, b = math.sqrt(p) + math.sqrt(r), math.sqrt(p) - math.sqrt(r)
    rr = "1" if r == 1 else q(r)
    pl = "1" if r == 1 else f"√{r}"
    C2 = 2 * (p + r)
    fig = geo_fig({"C": (0, 0), "A": (a, 0), "B": (0, b)}, [seg("C", "A", f"√{p} + {pl}"), seg("A", "B"), seg("B", "C", f"√{p} − {pl}"), ang("C", "A", "B", right=True)], show="ABC", height=150)
    return P(f"Зурагт $ABC$ тэгш өнцөгт гурвалжны катетууд нь ${q(p)} + {rr}$ ба ${q(p)} - {rr}$. $AB$ гипотенузын уртыг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.", f"In the figure the legs of the right triangle $ABC$ are ${q(p)} + {rr}$ and ${q(p)} - {rr}$. Write the length of the hypotenuse $AB$ in simplest radical form.",
             t_(rt(C2)), [(t_(cr(2, p)), "legs-added", ("Катетуудыг нэмжээ. Гипотенуз нь квадратуудын нийлбэрийн язгуур.", "The legs were added. The hypotenuse is the root of the sum of the squares.")),
                          (t_(rt(p + r)), "middle-term-or-half", (f"Хоёр катетын квадрат бүрд ${p} + {r}$ бий, тэгэхээр энэ нийлбэр хоёр удаа орно.", f"The square of each leg contains ${p} + {r}$, so this sum counts twice.")),
                          (n(C2), "root-forgotten", ("Энэ нь гипотенузын квадрат.", "That is the square of the hypotenuse."))],
             (f"$\\left({q(p)} + {rr}\\right)^2 = {p + r} + {cr(2, p * r)}$, $\\left({q(p)} - {rr}\\right)^2 = {p + r} - {cr(2, p * r)}$. Нийлбэр нь ${C2}$, $AB = \\sqrt{{{C2}}}" + (f" = {rt(C2)}" if rt(C2) != q(C2) else "") + "$.",
              f"$\\left({q(p)} + {rr}\\right)^2 = {p + r} + {cr(2, p * r)}$ and $\\left({q(p)} - {rr}\\right)^2 = {p + r} - {cr(2, p * r)}$. The sum is ${C2}$, so $AB = \\sqrt{{{C2}}}" + (f" = {rt(C2)}" if rt(C2) != q(C2) else "") + "$."),
             ("Хоёр квадратыг нэмэхэд аль гишүүд устах вэ?", "Which terms cancel when the two squares are added?"),
             [eq(f"(sqrt({p})+sqrt({r}))**2+(sqrt({p})-sqrt({r}))**2", C2)], fig=fig)


@D.kind("compare", 2, [([((1, 5), (1, 7), (1, 11)), ((1, 6), (1, 10), (4, 1)), ((2, 2), (1, 5), (3, 1)), ((1, 3), (1, 8), (1, 10))],),
                       ([((3, 2), (1, 7), (4, 1)), ((1, 2), (1, 6), (1, 7)), ((2, 3), (1, 13), (5, 1)), ((1, 10), (1, 5), (1, 14))],),
                       ([((2, 5), (4, 1), (6, 1)), ((1, 11), (1, 5), (1, 15)), ((3, 3), (4, 1), (5, 1)), ((1, 7), (1, 2), (1, 8))],)])
def _(R_):
    sq = lambda t: t[0] ** 2 * t[1]
    sh = lambda t: str(t[0]) if t[1] == 1 else ("" if t[0] == 1 else str(t[0])) + q(t[1])
    ok = []
    for i, r in enumerate(R_):
        a, b, c = sorted(map(sq, r))
        assert math.sqrt(a) + math.sqrt(b) > math.sqrt(c) + 1e-9
        if a + b == c:
            ok.append(i + 1)
    assert len(ok) == 1
    k = ok[0]
    g = sorted(R_[k - 1], key=sq)
    T = lambda h: rows_((h, "$a$", "$b$", "$c$"), [[t_(sh(x)) for x in r] for r in R_])

    def fb(j):
        a, b, c = sorted(R_[j - 1], key=sq)
        rest = f"${sq(a)} + {sq(b)} \\ne {sq(c)}$"
        return (f"Талуудын квадратыг шалгавал {rest}.", f"Check the squares of the sides: {rest}.")
    return P(f"Хүснэгтийн мөр бүр нэг гурвалжны гурван талыг заана.{T('Мөр')}Нэг гурвалжин нь тэгш өнцөгт. Тэр мөрийн дугаарыг бичээрэй.", f"Each row of the table gives the three sides of a triangle.{T('Row')}One of the triangles is right-angled. Write the number of its row.",
             n(k), others(k, fb={j: fb(j) for j in range(1, 5) if j != k}),
             (f"${k}$ дугаартай мөрөнд талуудын квадрат ${sq(g[0])}$, ${sq(g[1])}$, ${sq(g[2])}$ бөгөөд ${sq(g[0])} + {sq(g[1])} = {sq(g[2])}$. Бусад мөрөнд ийм тэнцэтгэл биелэхгүй.", f"In row ${k}$ the squares of the sides are ${sq(g[0])}$, ${sq(g[1])}$, ${sq(g[2])}$, and ${sq(g[0])} + {sq(g[1])} = {sq(g[2])}$. No such equality holds in the other rows."),
             ("Тал бүрийг квадрат зэрэгт дэвшүүлээрэй. Язгуурын өмнөх коэффициент ч квадрат зэрэгт дэвшинэ.", "Square every side. The coefficient in front of a root is squared too."),
             [f"Eq({sq(g[0])}+{sq(g[1])}, {sq(g[2])})", *[f"Ne({'+'.join(str(x) for x in sorted(map(sq, r))[:2])}, {max(map(sq, r))})" for j, r in enumerate(R_) if j != k - 1]])


@D.kind("reverse", 3, [(1, 5, 1, 7), (3, 2, -1, 1), (-2, 3, 1, -5)])
def _(p, m, sgn, y):
    """The point (p + sgn root m, y) lies on y = x^2 - 2px + c."""
    c = y - (m - p * p)
    x = f"{q(m)} {'-' if p < 0 else '+'} {abs(p)}" if sgn > 0 else f"{p} - {q(m)}"
    lin_ = f"x^2 {'-' if p > 0 else '+'} {abs(2 * p)}x + c"
    x2 = two(m + p * p, 2 * p * sgn, m)
    bx = two(-2 * p * p, -2 * p * sgn, m)
    slip = y - (m + p * p)
    # squaring term by term: the middle term is lost
    lost = two(slip + 2 * p * p, 2 * p * sgn, m)
    return P(f"$f(x) = {lin_}$ функцийн график $A({x},\\ {y})$ цэгийг дайрна. $c$ тоог олоорой.", f"The graph of $f(x) = {lin_}$ passes through the point $A({x},\\ {y})$. Find the number $c$.",
             n(c), [(t_(lost), "middle-term-lost", ("Хоёр гишүүнтийн квадратад дунд гишүүн орхигджээ.", "The middle term is missing from the square of the sum or difference.")),
                    (n(y + m - p * p), "sign", ("Тоог нөгөө талд гаргахдаа тэмдгийг нь өөрчлөөгүй байна.", "A number was moved to the other side without changing its sign.")),
                    (n(m - p * p), "halfway", ("Энэ нь $c$-ээс бусад гишүүдийн нийлбэр.", "That is the sum of the terms without $c$.")), (n(slip), "linear-term-forgotten", ("$x$-ийн нэгдүгээр зэргийн гишүүнийг орхижээ.", "The term with $x$ to the first power was left out."))],
             (f"$x^2 = {x2}$, ${rat(-2 * p)}x = {bx}$. Язгуурууд устаж, нийлбэр нь ${m - p * p}$. ${m - p * p} + c = {y}$ тул $c = {c}$.", f"$x^2 = {x2}$ and ${rat(-2 * p)}x = {bx}$. The roots cancel and the sum is ${m - p * p}$. From ${m - p * p} + c = {y}$ we get $c = {c}$."),
             ("$x$ координатыг орлуулаад хаалт нээгээрэй. Язгууртай гишүүд хаачих вэ?", "Substitute the $x$-coordinate and expand. What happens to the terms with a root?"),
             [eq(f"({p}+({sgn})*sqrt({m}))**2-2*({p})*({p}+({sgn})*sqrt({m}))+({c})", y)])


@D.kind("multi-step", 3, [0, 1, 2])
def _(i):
    sl, ans, w1, w2, w3, work, se, ae = [
        ("\\left(\\sqrt{5} - 2\\right)", "-\\sqrt{5} - 2", "\\sqrt{5} + 2", "2 - \\sqrt{5}", "\\sqrt{5} - 2", "-\\frac{1}{\\sqrt{5} - 2} = -\\frac{\\sqrt{5} + 2}{5 - 4} = -\\sqrt{5} - 2", "sqrt(5)-2", "-sqrt(5)-2"),
        ("\\left(\\sqrt{3} + \\sqrt{2}\\right)", "\\sqrt{2} - \\sqrt{3}", "\\sqrt{3} - \\sqrt{2}", "-\\sqrt{3} - \\sqrt{2}", "\\sqrt{3} + \\sqrt{2}", "-\\frac{1}{\\sqrt{3} + \\sqrt{2}} = -\\frac{\\sqrt{3} - \\sqrt{2}}{3 - 2} = \\sqrt{2} - \\sqrt{3}", "sqrt(3)+sqrt(2)", "sqrt(2)-sqrt(3)"),
        ("\\left(3 - 2\\sqrt{2}\\right)", "-3 - 2\\sqrt{2}", "3 + 2\\sqrt{2}", "2\\sqrt{2} - 3", "3 - 2\\sqrt{2}", "-\\frac{1}{3 - 2\\sqrt{2}} = -\\frac{3 + 2\\sqrt{2}}{9 - 8} = -3 - 2\\sqrt{2}", "3-2*sqrt(2)", "-3-2*sqrt(2)"),
    ][i]
    b = [1, -4, 5][i]
    return P(f"$y = {sl}x {'+' if b > 0 else '-'} {abs(b)}$ шулуунд перпендикуляр шулууны налалтыг хуваарьт язгуургүйгээр бичээрэй.", f"Write the slope of a line perpendicular to $y = {sl}x {'+' if b > 0 else '-'} {abs(b)}$ with no root in a denominator.",
             t_(ans), [(t_(w1), "sign-of-perpendicular", ("Урвуу тоо зөв, гэхдээ налалтуудын үржвэр $-1$ байх ёстой.", "The reciprocal is right, but the product of the slopes must be $-1$.")),
                       (t_(w2), "reciprocal-forgotten", ("Зөвхөн тэмдгийг өөрчилжээ. Урвуу тоог бас авна.", "Only the sign was changed. Take the reciprocal too.")),
                       (t_(w3), "parallel-taken", ("Энэ налалттай шулуун параллель болно.", "A line with this slope is parallel."))],
             (f"Налалтуудын үржвэр $-1$. Хосмогоор үржүүлбэл ${work}$.", f"The product of the slopes is $-1$. Multiplying by the conjugate gives ${work}$."),
             ("Өгсөн налалтын урвуу тоог хосмог ашиглан язгуургүй хуваарьтай болгоорой.", "Use the conjugate to write the reciprocal of the given slope with no root below."),
             [eq(f"({se})*({ae})", -1)])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Хуваарийг чөлөөлөх ба хосмог", "Rationalising and conjugates"),
          ("Нэг гишүүнтэй хуваарийг язгуураар нь, хоёр гишүүнтэйг хосмогоор нь үржүүлж чөлөөлнө.", "A denominator with one term is multiplied by its root, one with two terms by its conjugate."),
          ("Хуваарийг иррационалаас чөлөөлж, жиших, тоймлох, тэгшитгэх бодлогод ашиглах.", "Rationalise a denominator and use the result to compare, to approximate and to solve."),
          ("$\\frac{1}{\\sqrt{a} - b} = \\frac{\\sqrt{a} + b}{a - b^2}$. Хосмог нь $\\sqrt{a} - b$ ба $\\sqrt{a} + b$ гэсэн хос.", "$\\frac{1}{\\sqrt{a} - b} = \\frac{\\sqrt{a} + b}{a - b^2}$. The conjugates are the pair $\\sqrt{a} - b$ and $\\sqrt{a} + b$."))


@E_.kind("figure", 2, [(2, 8), (3, 12), (5, 20)])
def _(a, b):
    ra, s = split(a)
    rb, s2 = split(b)
    assert s == s2
    v = Q(rb - ra, b - a)
    hi = {8: 9, 12: 14, 20: 21}[b]
    top = {8: 4, 12: 4, 20: 5}[b]
    fig = plane(x=(0, hi), y=(0, top), paths=curve(lambda t: math.sqrt(t), (0, hi), (0, top), 200), points=[(a, math.sqrt(a), "A"), (b, math.sqrt(b), "B")], xStep=1, yStep=1)
    fig["plane"]["paths"].append([[a, math.sqrt(a)], [b, math.sqrt(b)]])
    fig["plane"]["blue"] = [len(fig["plane"]["paths"]) - 1]
    return P("Зурагт $y = \\sqrt{x}$ функцийн график ба түүн дээрх $A$, $B$ цэгийг үзүүлэв. Хоёр цэгийн $x$ координат бүхэл тоо. $AB$ шулууны налалтыг хуваарьт язгуургүй, хураасан бутархайгаар бичээрэй.",
             "The figure shows the graph of $y = \\sqrt{x}$ and the points $A$ and $B$ on it. The $x$-coordinates of both points are whole numbers. Write the slope of the line $AB$ as a reduced fraction with no root in the denominator.",
             t_(cr(v, s)), [(t_(cr(Q(rb + ra, b - a), s)), "sum-for-difference", ("$y$ координатуудыг хасахын оронд нэмжээ.", "The $y$-coordinates were added instead of subtracted.")),
                            (t_(cr(Q(b - a, (rb - ra) * s), s)), "slope-upside-down", ("Хэвтээ өөрчлөлтийг босоо өөрчлөлтөд хуваажээ.", "The horizontal change was divided by the vertical change.")),
                            (t_(cr(Q(1, b - a), b - a)), "root-of-difference", (f"$\\sqrt{{{b}}} - \\sqrt{{{a}}}$ ялгаврыг $\\sqrt{{{b - a}}}$ гэж бичжээ.", f"The difference $\\sqrt{{{b}}} - \\sqrt{{{a}}}$ was written as $\\sqrt{{{b - a}}}$."))],
             (f"Зургаас $A({a},\\ \\sqrt{{{a}}})$, $B({b},\\ \\sqrt{{{b}}})$. Налалт $\\frac{{\\sqrt{{{b}}} - \\sqrt{{{a}}}}}{{{b} - {a}}} = \\frac{{{cr(rb - ra, s)}}}{{{b - a}}}" + (f" = {cr(v, s)}" if cr(v, s) != F(cr(rb - ra, s), b - a) else "") + "$.", f"From the figure $A({a},\\ \\sqrt{{{a}}})$ and $B({b},\\ \\sqrt{{{b}}})$. The slope is $\\frac{{\\sqrt{{{b}}} - \\sqrt{{{a}}}}}{{{b} - {a}}} = \\frac{{{cr(rb - ra, s)}}}{{{b - a}}}" + (f" = {cr(v, s)}" if cr(v, s) != F(cr(rb - ra, s), b - a) else "") + "$."),
             ("Зургаас $x$ координатуудыг уншиж, $y$ координатуудыг яг утгаар нь бичээрэй.", "Read the $x$-coordinates from the figure and write the $y$-coordinates exactly."),
             [eq(f"(sqrt({b})-sqrt({a}))/({b}-{a})", f"{S(v)}*sqrt({s})")], fig=fig)


@E_.kind("compare", 2, [(10, 3, "3.16", "6.25"), (17, 4, "4.12", "8.33"), (26, 5, "5.1", "10")])
def _(N, k, ap, direct):
    a = Q(ap)
    v = a + k
    ex = math.sqrt(N) + k
    assert N - k * k == 1 and abs(float(1 / (a - k)) - float(Q(direct))) < 0.004 and abs(float(v) - ex) < abs(float(Q(direct)) - ex) / 5
    d = dec(a - k)
    return P(f"Бат $\\frac{{1}}{{{q(N)} - {k}}}$ бутархайд $\\sqrt{{{N}}} \\approx {ap}$ гэж шууд орлуулаад ойролцоогоор ${direct}$ гэж гаргав. Сараа эхлээд хуваарийг иррационалаас чөлөөлөөд, дараа нь мөн ${ap}$ гэж орлуулав. Сараа ямар тоо гаргасан бэ?",
             f"In the fraction $\\frac{{1}}{{{q(N)} - {k}}}$ Bat put $\\sqrt{{{N}}} \\approx {ap}$ straight away and got about ${direct}$. Saraa first rationalised the denominator and then used the same value ${ap}$. What number did Saraa get?",
             t_(dec(v)), [(t_(direct), "same-as-direct", ("Орлуулах дараалал үр дүнг өөрчилнө. Бага тоонд хуваахад тоймлолтын алдаа томордог.", "The order does change the result. Dividing by a small number enlarges the rounding error.")),
                          (t_(d), "conjugate-sign", (f"Хуваарийг чөлөөлөхөд ${q(N)} + {k}$ үлдэнэ, ${q(N)} - {k}$ биш.", f"Rationalising leaves ${q(N)} + {k}$, not ${q(N)} - {k}$.")),
                          (t_(ap), "term-forgotten", (f"Хосмогт язгуураас гадна ${k}$ гэсэн тоо бий.", f"The conjugate has the number ${k}$ as well as the root."))],
             (f"$\\frac{{1}}{{{q(N)} - {k}}} = \\frac{{{q(N)} + {k}}}{{{N} - {k * k}}} = {q(N)} + {k} \\approx {ap} + {k} = {dec(v)}$. Энэ нь Батын хариунаас хавьгүй нарийвчлалтай.", f"$\\frac{{1}}{{{q(N)} - {k}}} = \\frac{{{q(N)} + {k}}}{{{N} - {k * k}}} = {q(N)} + {k} \\approx {ap} + {k} = {dec(v)}$. This is much more accurate than Bat's result."),
             ("Хуваарийг хосмогоор нь үржүүлэхэд юу болох вэ?", "What does the denominator become when it is multiplied by its conjugate?"), [f"Eq({N}-{k}**2, 1)", f"Eq({S(a)}+{k}, {S(v)})", eq(f"1/(sqrt({N})-{k})", f"sqrt({N})+{k}")])


@E_.kind("figure", 2, [(2, 1), (3, 1), (5, 2)])
def _(N, k):
    L = math.sqrt(N)
    pts = {"a": (0, 0), "b": (L, 0), "c": (L, 1), "d": (0, 1)}
    ob = [polygon("b", "c", *([f"u{k}", f"v{k}"]), fill=True), polygon("a", "b", "c", "d")]
    for j in range(1, k + 1):
        pts |= {f"u{j}": (j, 1), f"v{j}": (j, 0)}
        ob.append(seg(f"u{j}", f"v{j}"))
    pts |= {"p": (L / 2, 1.24), "l": (-0.09 * L, 0.5)}
    ob += [note("p", f"√{N}"), note("l", "1")]
    d = N - k * k
    ans = t_(f"{q(N)} + {k}") if d == 1 else t_(F(f"{q(N)} + {k}", d))
    return P(f"Зурагт талууд нь $1$ ба ${q(N)}$ байх тэгш өнцөгтийг үзүүлэв. Түүнээс $1$ талтай {'нэг квадратыг' if k == 1 else 'хоёр квадратыг'} таслав. Үлдсэн будсан тэгш өнцөгтийн урт тал богино талаасаа хэд дахин их вэ? Хариуг хуваарьт язгуургүйгээр бичээрэй.",
             f"The figure shows a rectangle with sides $1$ and ${q(N)}$. {'One square' if k == 1 else 'Two squares'} of side $1$ {'is' if k == 1 else 'are'} cut off. How many times as long as the short side is the long side of the shaded rectangle that is left? Write the answer with no root in a denominator.",
             ans, [(t_(f"{q(N)} - {k}"), "ratio-upside-down", ("Богино талыг урт талд хуваажээ.", "The short side was divided by the long one.")),
                   (t_(q(N)), "original-ratio", ("Энэ нь анхны тэгш өнцөгтийн харьцаа.", "That is the ratio for the first rectangle.")),
                   (t_(F(f"{q(N)} + {k}", N + k * k)), "conjugate-sum", (f"Хуваарьт квадратуудын ялгавар ${N} - {k * k}$ гарна, нийлбэр нь биш.", f"The denominator becomes the difference ${N} - {k * k}$, not the sum."))],
             (f"Үлдсэн хэсгийн талууд $1$ ба ${q(N)} - {k}$, ${q(N)} - {k} < 1$. Харьцаа $\\frac{{1}}{{{q(N)} - {k}}} = \\frac{{{q(N)} + {k}}}{{{N} - {k * k}}} = {ans.strip('$')}$.", f"The sides of the part that is left are $1$ and ${q(N)} - {k}$, where ${q(N)} - {k} < 1$. The ratio is $\\frac{{1}}{{{q(N)} - {k}}} = \\frac{{{q(N)} + {k}}}{{{N} - {k * k}}} = {ans.strip('$')}$."),
             ("Үлдсэн тэгш өнцөгтийн хоёр талыг бичээд, аль нь урт болохыг шийдээрэй.", "Write the two sides of the rectangle that is left and decide which is longer."),
             [eq(f"1/(sqrt({N})-{k})", f"(sqrt({N})+{k})/{d}"), f"sqrt({N})-{k} < 1"], fig=geo_fig(pts, ob, height=150))


@E_.kind("reverse", 3, [(3, 1), (5, 1), (4, -1)])
def _(k, sg_):
    N = k * k + 1
    e = f"\\sqrt{{n}} {'+' if sg_ > 0 else '-'} {k}"
    st = (f"${e}$ тоо урвуу тооноосоо яг ${2 * k}$-аар их. $n$ натурал тоог олоорой.".replace(f"${2 * k}$-аар", W(2 * k, "ins")), f"The number ${e}$ is exactly ${2 * k}$ greater than its reciprocal. Find the natural number $n$.") if sg_ > 0 else \
         (f"${e}$ эерэг тоо урвуу тооноосоо яг ${2 * k}$-аар бага. $n$ натурал тоог олоорой.".replace(f"${2 * k}$-аар", W(2 * k, "ins")), f"The positive number ${e}$ is exactly ${2 * k}$ less than its reciprocal. Find the natural number $n$.")
    conj = f"\\sqrt{{n}} {'-' if sg_ > 0 else '+'} {k}"
    return P(*st, n(N), [(n(k * k - 1), "sign", (f"$n - {k * k} = 1$ байх ёстой, $-1$ биш.", f"It must be $n - {k * k} = 1$, not $-1$.")),
                         (n(4 * k * k), "root-equals-difference", (f"$\\sqrt{{n}}$ тоог ${2 * k}$ гэж авчээ.", f"The root $\\sqrt{{n}}$ was taken to be ${2 * k}$.")),
                         (n(k * k), "product-zero", (f"$n = {k * k}$ бол $n - {k * k} = 0$. Урвуу тоотой нь үржүүлэхэд $1$ гарах ёстой.", f"With $n = {k * k}$ we get $n - {k * k} = 0$. A number times its reciprocal must be $1$."))],
             (f"Урвуу тоо нь $\\left({e}\\right) {'-' if sg_ > 0 else '+'} {2 * k} = {conj}$. Тоо урвуутайгаа үржихэд $1$ гарна: $\\left({e}\\right)\\left({conj}\\right) = n - {k * k} = 1$. Иймд $n = {N}$.", f"The reciprocal is $\\left({e}\\right) {'-' if sg_ > 0 else '+'} {2 * k} = {conj}$. A number times its reciprocal is $1$: $\\left({e}\\right)\\left({conj}\\right) = n - {k * k} = 1$. So $n = {N}$."),
             ("Нөхцөлөөс урвуу тоог нь язгууртай бичээрэй. Танил хос гарна.", "Use the condition to write the reciprocal with a root. A familiar pair appears."),
             [eq(f"(sqrt({N})+({sg_ * k}))-1/(sqrt({N})+({sg_ * k}))", sg_ * 2 * k)])


@E_.kind("reverse", 3, [20, 10, 30])
def _(d):
    v = (d // 2) ** 2
    f = lambda x: math.sqrt(x + 1) - math.sqrt(x)
    assert f(v) < 1 / d < f(v - 1) and v == next(x for x in range(1, 2000) if f(x) < 1 / d)
    h = d // 2
    return P(f"$\\sqrt{{n + 1}} - \\sqrt{{n}} < \\frac{{1}}{{{d}}}$ байх хамгийн бага натурал тоо $n$-ийг олоорой.", f"Find the least natural number $n$ for which $\\sqrt{{n + 1}} - \\sqrt{{n}} < \\frac{{1}}{{{d}}}$.",
             n(v), [(n(v - 1), "off-by-one", (f"$n = {v - 1}$ үед $\\sqrt{{{v}}} + \\sqrt{{{v - 1}}} < {d}$ тул ялгавар $\\frac{{1}}{{{d}}}$-ээс их.".replace("$-ээс их", "$ тооноос их"), f"For $n = {v - 1}$ we have $\\sqrt{{{v}}} + \\sqrt{{{v - 1}}} < {d}$, so the difference is greater than $\\frac{{1}}{{{d}}}$.")),
                    (n(d * d), "one-root-only", (f"$\\sqrt{{n}} \\ge {d}$ гэж шаардсан нь илүү. Хосмогт хоёр язгуурын нийлбэр орно.", f"This asks for $\\sqrt{{n}} \\ge {d}$, which is too much. The conjugate is a sum of two roots.")),
                    (n(h), "square-forgotten", (f"Энэ нь $\\sqrt{{n}}$-ийн утга.", f"That is the value of $\\sqrt{{n}}$."))],
             (f"$\\sqrt{{n + 1}} - \\sqrt{{n}} = \\frac{{1}}{{\\sqrt{{n + 1}} + \\sqrt{{n}}}}$ тул $\\sqrt{{n + 1}} + \\sqrt{{n}} > {d}$ байх ёстой. $n = {v}$ үед $\\sqrt{{{v + 1}}} + {h} > {d}$. $n = {v - 1}$ үед ${h} + \\sqrt{{{v - 1}}} < {d}$. Хариу ${v}$.", f"Since $\\sqrt{{n + 1}} - \\sqrt{{n}} = \\frac{{1}}{{\\sqrt{{n + 1}} + \\sqrt{{n}}}}$, we need $\\sqrt{{n + 1}} + \\sqrt{{n}} > {d}$. For $n = {v}$ we have $\\sqrt{{{v + 1}}} + {h} > {d}$. For $n = {v - 1}$ we have ${h} + \\sqrt{{{v - 1}}} < {d}$. The answer is ${v}$."),
             ("Ялгаврыг хүртвэр нь $1$ байх бутархай болгож бичээрэй.", "Write the difference as a fraction with numerator $1$."),
             [f"sqrt({v + 1})-sqrt({v}) < Rational(1,{d})", f"sqrt({v})-sqrt({v - 1}) > Rational(1,{d})"])


@E_.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, ans, cj, big_, red, chk, d = [
        ("\\left(\\sqrt{5} + 2\\right)^7\\left(\\sqrt{5} - 2\\right)^6", "\\sqrt{5} + 2", "\\sqrt{5} - 2", "\\left(\\sqrt{5} + 2\\right)^{13}", "\\left(5 - 4\\right)^6\\left(\\sqrt{5} + 2\\right)", ("(sqrt(5)+2)**7*(sqrt(5)-2)**6", "sqrt(5)+2"), 6),
        ("\\left(\\sqrt{10} - 3\\right)^9\\left(\\sqrt{10} + 3\\right)^8", "\\sqrt{10} - 3", "\\sqrt{10} + 3", "\\left(\\sqrt{10} - 3\\right)^{17}", "\\left(10 - 9\\right)^8\\left(\\sqrt{10} - 3\\right)", ("(sqrt(10)-3)**9*(sqrt(10)+3)**8", "sqrt(10)-3"), 8),
        ("\\left(3 - 2\\sqrt{2}\\right)^5\\left(3 + 2\\sqrt{2}\\right)^7", "17 + 12\\sqrt{2}", "17 - 12\\sqrt{2}", "3 + 2\\sqrt{2}", "\\left(9 - 8\\right)^5\\left(3 + 2\\sqrt{2}\\right)^2", ("(3-2*sqrt(2))**5*(3+2*sqrt(2))**7", "17+12*sqrt(2)"), 5),
    ][i]
    third = (("Суурь нь өөр өөр тул илтгэгчийг нэмж болохгүй.", "The bases are different, so the exponents cannot be added.") if i < 2 else ("Хосолсны дараа хоёр үржигдэхүүн үлдэнэ, нэг биш.", "After pairing, two factors are left, not one."))
    return P(f"Хялбарчлаарай: ${e}$ Хариунд зэрэг, хаалт үлдээхгүй.".replace("$ Хариунд", "$. Хариунд"), f"Simplify ${e}$. Leave no powers and no brackets in the answer.",
             t_(ans), [(n(1), "all-paired", (f"Хосмогийн ${d}$ хос тус бүр $1$ болно, гэхдээ хосгүй үржигдэхүүн үлдэнэ.", f"Each of the ${d}$ conjugate pairs gives $1$, but something is left without a partner.")),
                       (t_(cj), "wrong-one-left", ("Аль хаалтын илтгэгч их байгааг хараарай. Тэр нь илүү үлдэнэ.", "See which bracket has the larger exponent. That is the one left over.")), (t_(big_), "exponents-added", third)],
             (f"Хосмогуудыг хослуулна: ${red} = {ans}$.", f"Pair the conjugates: ${red} = {ans}$."),
             ("Хосмог хоёр хаалтыг үржүүлэхэд хэд гарах вэ?", "What is the product of the two conjugate brackets?"), [eq(*chk)])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Рационал ба иррационал тоо", "Rational and irrational numbers"),
          ("Эхлээд хялбарчилна. Язгууртай харагдах тоо рационал байж болно.", "Simplify first. A number that looks like a root may be rational."),
          ("Нийлбэр, үржвэр рационал эсэхийг тогтоож, түүнийг тэгшитгэл, графикт ашиглах.", "Decide whether sums and products are rational and use it in equations and graphs."),
          ("Рационал тоонууд нэмэх, хасах, үржүүлэх, тэг биш тоонд хуваах үйлдлийн хувьд битүү. Иррационал тоонууд битүү биш.", "The rational numbers are closed under addition, subtraction, multiplication and division by a number that is not zero. The irrational numbers are not."))

TAB = [("+", [("\\sqrt{2}", "sqrt(2)"), ("3", "3"), ("-\\sqrt{8}", "-sqrt(8)")], [("-\\sqrt{2}", "-sqrt(2)"), ("\\sqrt{8}", "sqrt(8)"), ("1", "1")]),
       ("\\cdot", [("\\sqrt{3}", "sqrt(3)"), ("2", "2"), ("\\sqrt{12}", "sqrt(12)")], [("\\sqrt{3}", "sqrt(3)"), ("0", "0"), ("\\sqrt{6}", "sqrt(6)")]),
       ("+", [("2 - \\sqrt{5}", "2-sqrt(5)"), ("\\sqrt{5}", "sqrt(5)"), ("-\\sqrt{5}", "-sqrt(5)")], [("\\sqrt{5}", "sqrt(5)"), ("\\sqrt{5} - 1", "sqrt(5)-1"), ("\\sqrt{20}", "sqrt(20)")])]


@F_.kind("figure", 2, [0, 1, 2])
def _(i):
    op, R_, C_ = TAB[i]
    f = (lambda a, b: a + b) if op == "+" else (lambda a, b: a * b)
    v = [[sp.nsimplify(sp.simplify(f(sp.sympify(a[1]), sp.sympify(b[1])))) for b in C_] for a in R_]
    good = [(a, b, v[x][y]) for x, a in enumerate(R_) for y, b in enumerate(C_) if v[x][y].is_rational]
    assert all(z.is_rational is not None for r in v for z in r)
    k = len(good)
    tb = table([t_(op), *[t_(c[0]) for c in C_]], [[t_(r[0]), "", "", ""] for r in R_])
    br = lambda s, first: f"\\left({s}\\right)" if (" " in s and op != "+") or (s.startswith("-") and not first) or (" " in s and not first) else s
    lst = ", ".join(f"${br(a[0], True)} {op} {br(b[0], False)} = {rat(z)}$" for a, b, z in good)
    bad = next(f"{br(a[0], True)} {'+' if op == '+' else chr(92) + 'cdot'} {br(b[0], False)}" for x, a in enumerate(R_) for y, b in enumerate(C_) if not v[x][y].is_rational)
    w = ("нийлбэр", "sum") if op == "+" else ("үржвэр", "product")
    vis = sum("sqrt" not in a[1] and "sqrt" not in b[1] for a in R_ for b in C_)
    anyr = sum("sqrt" not in a[1] or "sqrt" not in b[1] for a in R_ for b in C_)
    wr = [(n(9 - k), "counted-irrational", (f"Энэ нь иррационал {w[0]}ийн тоо.", f"That is how many {w[1]}s are irrational."))]
    if vis and vis != k:
        wr.append((n(vis), "roots-always-irrational", (f"Зөвхөн хоёр рационал тооны {w[0]}ийг тоолжээ. Язгуурууд устаж эсвэл үржиж рационал болж чадна.", f"Only the {w[1]} of two rational numbers was counted. Roots can cancel or multiply to a rational number.")))
    wr += [(n(k - 1), "one-missed", (f"Нэг рационал {w[0]} дутуу байна. Есөн нүдийг бүгдийг шалгаарай.", f"One rational {w[1]} is missing. Check all nine cells.")), (n(k + 1), "one-extra", (f"Нэг иррационал {w[0]}ийг рационал гэж тоолжээ.", f"One irrational {w[1]} was counted as rational.")),
           (n(9), "roots-always-cancel", (f"Бүх {w[0]} рационал биш. Жишээ нь ${bad}$ иррационал.", f"Not all the {w[1]}s are rational. For example, ${bad}$ is irrational."))]
    return P(f"Хүснэгтийн нүд бүрд мөр, баганын толгой дахь хоёр тооны {w[0]}ийг бичнэ.{tb}Есөн {w[0]}ийн хэд нь рационал тоо байх вэ?", f"Each cell of the table is filled with the {w[1]} of the numbers at the head of its row and of its column.{tb}How many of the nine {w[1]}s are rational numbers?",
             n(k), wr, (f"Рационал нь: {lst}. Нийт ${k}$. Бусад нь иррационал.", f"The rational ones: {lst}. There are ${k}$. The others are irrational."),
             (f"Нүд бүрийг хялбарчлаарай. Язгуур хаана алга болох вэ?", "Simplify each cell. Where does the root disappear?"),
             [f"Eq(simplify(({a[1]}){'+' if op == '+' else '*'}({b[1]})), {S(z)})" for a, b, z in good])


CL = [("Ялгаатай хоёр иррационал тооны үржвэр иррационал тоо байна.", "The product of two different irrational numbers is an irrational number.", 1,
       ("$\\sqrt{2} \\cdot \\sqrt{3} = \\sqrt{6}$ иррационал, харин $\\sqrt{2} \\cdot \\sqrt{8} = 4$ рационал.", "$\\sqrt{2} \\cdot \\sqrt{3} = \\sqrt{6}$ is irrational, but $\\sqrt{2} \\cdot \\sqrt{8} = 4$ is rational."),
       ("Хэд хэдэн хос язгуурыг үржүүлж үзээрэй.", "Multiply a few pairs of roots."),
       [("$\\sqrt{2}$ ба $\\sqrt{8}$ хоёрыг үржүүлээд үзээрэй.", "Try multiplying $\\sqrt{2}$ and $\\sqrt{8}$."), ("$\\sqrt{2}$ ба $\\sqrt{3}$ хоёрыг үржүүлээд үзээрэй.", "Try multiplying $\\sqrt{2}$ and $\\sqrt{3}$.")]),
      ("Рационал тооноос иррационал тоог хасахад рационал тоо гарна.", "Subtracting an irrational number from a rational number gives a rational number.", 2,
       ("$r - x = s$ гээд $r$, $s$ рационал гэвэл $x = r - s$ бас рационал болно. Гэтэл $x$ иррационал тул ийм байж чадахгүй.", "Let $r - x = s$ with $r$ and $s$ rational. Then $x = r - s$ would be rational too. But $x$ is irrational, so this cannot happen."),
       ("Ялгавар рационал байсан гэж үзээд, иррационал тоог бусдаар нь илэрхийлээрэй.", "Suppose the difference is rational and express the irrational number by the other two."),
       [("$1 - \\sqrt{2}$ рационал уу?", "Is $1 - \\sqrt{2}$ rational?"), ("Ийм жишээ олох гээд үзээрэй. Иррационал тоо хоёр рационал тооны ялгавар болж таарна.", "Try to find such a case. The irrational number would have to be a difference of two rational ones.")]),
      ("$x$ нь эерэг иррационал тоо бол $\\sqrt{x}$ бас иррационал тоо байна.", "If $x$ is a positive irrational number, then $\\sqrt{x}$ is irrational too.", 0,
       ("$\\sqrt{x}$ рационал байсан бол түүний квадрат $x$ бас рационал болох байсан, учир нь рационал тоонууд үржүүлэх үйлдлийн хувьд битүү.", "If $\\sqrt{x}$ were rational, its square $x$ would be rational too, because the rational numbers are closed under multiplication."),
       ("$\\sqrt{x}$ рационал байсан гэж үзээд, түүнийг квадрат зэрэгт дэвшүүлээрэй.", "Suppose $\\sqrt{x}$ is rational and square it."),
       [("Язгуур нь рационал байх иррационал тоо олох гээд үзээрэй. Рационал тооны квадрат рационал.", "Try to find an irrational number with a rational root. The square of a rational number is rational."), ("$x = \\sqrt{2}$ үед $\\sqrt{x} = 2^{1/4}$ иррационал.", "For $x = \\sqrt{2}$ the root $\\sqrt{x} = 2^{1/4}$ is irrational.")])]
ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


@F_.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, hint, fb = CL[i]
    rest = [w for j, w in enumerate(ASN) if j != k]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.",
             ASN[k], [*[(w, "example", t) for w, t in zip(rest, fb)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, None)


@F_.kind("reverse", 2, [(3, 1, 2, -2), (2, 1, 7, -5), (4, -1, 5, 3)])
def _(p, e, m, c):
    """(p + e root m)(a + c root m) rational: a e + p c = 0."""
    a = -Q(p * c, e)
    assert a.q == 1
    v = p * a + e * c * m
    l = f"\\left({two(p, e, m)}\\right)"
    r = f"\\left(a {'+' if c > 0 else '-'} {cr(abs(c), m)}\\right)"
    return P(f"$a$ рационал тоо бөгөөд ${l}{r}$ үржвэр бас рационал тоо. $a$-г олоорой.", f"The number $a$ is rational, and the product ${l}{r}$ is rational too. Find $a$.",
             n(a), [(n(-a), "sign", ("Язгууртай хоёр гишүүн бие биенээ устгах ёстой. Тэмдгийг шалгаарай.", "The two terms with a root must cancel. Check the sign.")),
                    (n(abs(c)), "coefficient-only", (f"${p}$ гэсэн тоог анзаараагүй байна. ${p} \\cdot {abs(c)}$ бас язгуурын коэффициентэд орно.", f"The number ${p}$ was overlooked. The product ${p} \\cdot {abs(c)}$ is part of the coefficient of the root.")),
                    (n(v), "halfway", ("Энэ нь үржвэрийн утга.", "That is the value of the product."))],
             (f"Хаалт нээхэд $\\sqrt{{{m}}}$-ийн коэффициент ${'a' if e > 0 else '-a'} {'+' if c > 0 else '-'} {p * abs(c)}$ болно. Үржвэр рационал байхын тулд энэ нь $0$ байх ёстой: $a = {a}$. Тэгэхэд үржвэр ${v}$.", f"After expanding, the coefficient of $\\sqrt{{{m}}}$ is ${'a' if e > 0 else '-a'} {'+' if c > 0 else '-'} {p * abs(c)}$. For the product to be rational this must be $0$: $a = {a}$. The product is then ${v}$."),
             ("Хаалт нээгээд, язгууртай гишүүдийг нэгтгээрэй.", "Expand and collect the terms with the root."), [eq(f"({p}+({e})*sqrt({m}))*({a}+({c})*sqrt({m}))", v)])


RECT = [
    ("P", [("\\sqrt{8}", "\\sqrt{2}", "sqrt(8)", "sqrt(2)"), ("3 + \\sqrt{5}", "3 - \\sqrt{5}", "3+sqrt(5)", "3-sqrt(5)"), ("\\sqrt{3}", "2", "sqrt(3)", "2"), ("2 + \\sqrt{2}", "5 - \\sqrt{2}", "2+sqrt(2)", "5-sqrt(2)")]),
    ("S", [("\\sqrt{20}", "\\sqrt{5}", "sqrt(20)", "sqrt(5)"), ("1 + \\sqrt{3}", "4 - \\sqrt{3}", "1+sqrt(3)", "4-sqrt(3)"), ("4 + \\sqrt{3}", "4 - \\sqrt{3}", "4+sqrt(3)", "4-sqrt(3)"), ("\\sqrt{7}", "1", "sqrt(7)", "1")]),
    ("N", [("\\sqrt{6}", "\\sqrt{2}", "sqrt(6)", "sqrt(2)"), ("\\sqrt{12}", "\\sqrt{3}", "sqrt(12)", "sqrt(3)"), ("5 + \\sqrt{7}", "5 - \\sqrt{7}", "5+sqrt(7)", "5-sqrt(7)"), ("1 + \\sqrt{2}", "3 - \\sqrt{2}", "1+sqrt(2)", "3-sqrt(2)")]),
]


@F_.kind("compare", 2, [0, 1, 2])
def _(i):
    want, R_ = RECT[i]
    target = {"P": (False, True), "S": (True, False), "N": (True, True)}[want]
    pv = [sp.expand(2 * (sp.sympify(r[2]) + sp.sympify(r[3]))) for r in R_]
    sv = [sp.expand(sp.sympify(r[2]) * sp.sympify(r[3])) for r in R_]
    st = [(bool(p.is_rational), bool(s.is_rational)) for p, s in zip(pv, sv)]
    hit = [j + 1 for j, x in enumerate(st) if x == target]
    assert len(hit) == 1
    k = hit[0]
    ask = {"P": ("периметр нь иррационал, талбай нь рационал", "its perimeter is irrational and its area is rational"), "S": ("периметр нь рационал, талбай нь иррационал", "its perimeter is rational and its area is irrational"),
           "N": ("периметр ба талбай нь хоёулаа рационал", "its perimeter and its area are both rational")}[want]
    w = lambda x: ("рационал", "rational") if x else ("иррационал", "irrational")
    tex = lambda e: sp.latex(e).replace(" \\sqrt", "\\sqrt") if e.is_Mul else sp.latex(e).replace("2 \\sqrt", "2\\sqrt").replace("3 \\sqrt", "3\\sqrt")
    T = lambda a, b, c: rows_((a, b, c), [[t_(r[0]), t_(r[1])] for r in R_])
    fb = {j + 1: (f"Энд периметр нь {w(x[0])[0]}, талбай нь {w(x[1])[0]}.", f"Here the perimeter is {w(x[0])[1]} and the area is {w(x[1])[1]}.") for j, x in enumerate(st)}
    fb |= {j + 1: (f"Энд периметр, талбай хоёулаа {w(x[0])[0]}.", f"Here the perimeter and the area are both {w(x[0])[1]}.") for j, x in enumerate(st) if x[0] == x[1]}
    return P(f"Хүснэгтэд дөрвөн тэгш өнцөгтийн талуудыг өгчээ.{T('Мөр', 'Урт', 'Өргөн')}Нэг тэгш өнцөгтийн {ask[0]} тоо. Тэр мөрийн дугаарыг бичээрэй.", f"The table gives the sides of four rectangles.{T('Row', 'Length', 'Width')}For just one of them {ask[1]}. Write the number of its row.",
             n(k), others(k, fb=fb),
             (f"${k}$ дугаартай мөрөнд периметр ${tex(pv[k - 1])}$, талбай ${tex(sv[k - 1])}$. Бусад мөр нөхцөлийн аль нэгийг зөрчинө.", f"In row ${k}$ the perimeter is ${tex(pv[k - 1])}$ and the area is ${tex(sv[k - 1])}$. Every other row breaks one of the conditions."),
             ("Мөр бүрд талуудыг нэмж, бас үржүүлээрэй. Язгуур хэзээ арилах вэ?", "In every row add the sides and multiply them. When does the root vanish?"),
             [eq(f"2*({R_[k - 1][2]}+{R_[k - 1][3]})", str(pv[k - 1])), eq(f"({R_[k - 1][2]})*({R_[k - 1][3]})", str(sv[k - 1]))])


@F_.kind("reverse", 3, [(2, 4, 1), (3, -2, -5), (5, 3, 2)])
def _(m, x, y):
    c = -x
    e = f"y = \\sqrt{{{m}}}x {'+' if c > 0 else '-'} {cr(abs(c), m)} {'+' if y > 0 else '-'} {abs(y)}"
    return P(f"${e}$ шулуун дээр хоёр координат нь бүхэл тоо байх ганц цэг бий. Тэр цэгийн координатыг олоорой.", f"The line ${e}$ passes through just one point whose coordinates are both integers. Find the coordinates of that point.",
             pr(x, y), [(pr(0, y), "root-term-ignored", (f"$x = 0$ үед ${'+' if c > 0 else '-'} {cr(abs(c), m)}$ гишүүн үлдэх тул $y$ иррационал.".replace("$+ ", "$").replace("$- ", "$-"), f"At $x = 0$ the term ${'' if c > 0 else '-'}{cr(abs(c), m)}$ is left, so $y$ is irrational.")),
                        (pr(-x, y), "sign", (f"$x = {-x}$ үед язгууртай гишүүд устахын оронд нэмэгдэнэ.", f"At $x = {-x}$ the terms with a root add up instead of cancelling.")),
                        (pr(x, 0), "constant-forgotten", ("Язгуургүй гишүүнийг мартжээ.", "The term without a root was forgotten."))],
             (f"$y = \\sqrt{{{m}}}\\left(x {'+' if c > 0 else '-'} {abs(c)}\\right) {'+' if y > 0 else '-'} {abs(y)}$. $x$ бүхэл, $x \\ne {x}$ бол $y$ иррационал. $x = {x}$ үед $y = {y}$. Цэг нь {pr(x, y)}.", f"$y = \\sqrt{{{m}}}\\left(x {'+' if c > 0 else '-'} {abs(c)}\\right) {'+' if y > 0 else '-'} {abs(y)}$. If $x$ is an integer and $x \\ne {x}$, then $y$ is irrational. At $x = {x}$ we get $y = {y}$. The point is {pr(x, y)}."),
             ("Язгууртай хоёр гишүүнийг нэгтгээд, $y$ хэзээ рационал болохыг бодоорой.", "Combine the two terms with a root and think when $y$ can be rational."), [eq(f"sqrt({m})*({x})+({c})*sqrt({m})+({y})", y)])


PRF = [("2 + \\sqrt{7}", "\\sqrt{7}", "r - 2", 1, ("$2$-ыг нөгөө талд гаргахад хасах үйлдэл гарна", "moving $2$ to the other side is a subtraction")),
       ("3\\sqrt{5}", "\\sqrt{5}", "\\frac{r}{3}", 3, ("хоёр талыг $3$-т хуваана", "both sides are divided by $3$")),
       ("\\frac{\\sqrt{2}}{7}", "\\sqrt{2}", "7r", 2, ("хоёр талыг $7$ дахин авна", "both sides are multiplied by $7$"))]
OPS = (("нэмэх", "addition"), ("хасах", "subtraction"), ("үржүүлэх", "multiplication"), ("хуваах", "division"))


@F_.kind("explain", 2, [0, 1, 2])
def _(i):
    a, b, c, k, w = PRF[i]
    tm = rows_(("Алхам", "Баталгаа"), [f"$r = {a}$ рационал тоо гэж үзье.", f"Эндээс ${b} = \\square$.", "$\\square$ нь рационал, учир нь ийм хоёр рационал тоонд энэ үйлдлийг хийхэд рационал тоо гарна.", f"Гэвч ${b}$ иррационал. Зөрчил гарлаа."])
    te = rows_(("Step", "Proof"), [f"Suppose $r = {a}$ is a rational number.", f"Then ${b} = \\square$.", "$\\square$ is rational, because this operation on two such rational numbers gives a rational number.", f"But ${b}$ is irrational, a contradiction."])
    fb = lambda j: (f"$r = {a}$ тэнцэтгэлээс ${b}$ тоог ганцааранг нь үлдээхэд өөр үйлдэл хэрэглэнэ.", f"A different operation is used to get ${b}$ alone from $r = {a}$.")
    return P(f"${a}$ тоо иррационал болохыг баталжээ. $\\square$ бүрийн оронд $r$ ба нэг натурал тоогоор бичсэн нэг ижил илэрхийлэл байна.{tm}$\\square$ илэрхийлэлд аль үйлдлийг ашигласан бэ? «нэмэх», «хасах», «үржүүлэх», «хуваах» гэсэн үгсийн нэгийг бичээрэй.",
             f"This is a proof that ${a}$ is irrational. Each sign $\\square$ stands for the same expression, written with $r$ and one natural number.{te}What operation is used in $\\square$? Write one of the words “addition”, “subtraction”, “multiplication”, “division”.",
             OPS[k], [(OPS[j], "wrong-operation", fb(j)) for j in (0, 1, 2, 3) if j != k],
             (f"$r = {a}$ тэнцэтгэлээс ${b} = {c}$: {w[0]}. Тиймээс «{OPS[k][0]}».", f"From $r = {a}$ we get ${b} = {c}$: {w[1]}. So the word is “{OPS[k][1]}”."),
             (f"$r = {a}$ тэнцэтгэлээс ${b}$ тоог ганцааранг нь үлдээгээрэй.", f"Get ${b}$ alone from the equality $r = {a}$."),
             [["Eq(solve(Symbol('r')-2-Symbol('x'), Symbol('x'))[0], Symbol('r')-2)"], ["Eq(solve(Symbol('r')-3*Symbol('x'), Symbol('x'))[0], Symbol('r')/3)"], ["Eq(solve(Symbol('r')-Symbol('x')/7, Symbol('x'))[0], 7*Symbol('r'))"]][i])


@F_.kind("multi-step", 3, [(3, (1, 1), (1, -2), 5, 2), (5, (1, 2), (-1, 1), 3, 2), (2, (1, 3), (2, -1), -1, 3)])
def _(m, u1, u2, a, b):
    """a(u1[0] root m + u1[1]) + b(u2[0] root m + u2[1])."""
    A1, B1 = a * u1[0] + b * u2[0], a * u1[1] + b * u2[1]
    w = lambda c, d: f"{cr(c, m)} {'+' if d > 0 else '-'} {abs(d)}" if c > 0 else f"{d} - {cr(-c, m)}"
    ln = lambda p, r: ("" if p == 1 else "-" if p == -1 else str(p)) + "a " + ("+ " if r > 0 else "- ") + ("" if abs(r) == 1 else str(abs(r))) + "b"
    e = f"a\\left({w(*u1)}\\right) + b\\left({w(*u2)}\\right)"
    r = w(A1, B1)
    alt = [(pr(a, -b), "sign", ("$b$-ийн тэмдгийг шалгаарай. Орлуулж үзвэл тэнцэхгүй.", "Check the sign of $b$. The equality fails when you substitute.")), (pr(-a, b), "sign", ("$a$-гийн тэмдгийг шалгаарай. Орлуулж үзвэл тэнцэхгүй.", "Check the sign of $a$. The equality fails when you substitute.")),
           (pr(A1, B1), "right-side-copied", ("Баруун талын хоёр коэффициентийг шууд бичжээ.", "The two coefficients of the right side were copied."))]
    det = u1[0] * u2[1] - u2[0] * u1[1]
    assert det != 0
    return P(f"$a$, $b$ рационал тоонууд ба ${e}$ $=$ ${r}$. $(a,\\ b)$ хосыг олоорой.", f"The numbers $a$ and $b$ are rational and ${e}$ $=$ ${r}$. Find the pair $(a,\\ b)$.",
             pr(a, b), alt,
             (f"$\\sqrt{{{m}}}$ иррационал тул хоёр талын $\\sqrt{{{m}}}$-ийн коэффициент тэнцүү, язгуургүй хэсэг ч тэнцүү байна: ${ln(u1[0], u2[0])} = {A1}$, ${ln(u1[1], u2[1])} = {B1}$. Системийг бодвол $a = {a}$, $b = {b}$.", f"Since $\\sqrt{{{m}}}$ is irrational, the coefficients of $\\sqrt{{{m}}}$ on both sides are equal, and so are the parts without a root: ${ln(u1[0], u2[0])} = {A1}$ and ${ln(u1[1], u2[1])} = {B1}$. Solving the system gives $a = {a}$, $b = {b}$."),
             ("Зүүн талд хаалт нээж, язгууртай ба язгуургүй гишүүдийг тус тусад нь жишээрэй.", "Expand the left side and compare the terms with a root and those without one separately."),
             [f"Eq({u1[0]}*({a})+({u2[0]})*({b}), {A1})", f"Eq({u1[1]}*({a})+({u2[1]})*({b}), {B1})", f"Ne({det}, 0)"])


@F_.kind("multi-step", 3, [1000, 100, 500])
def _(M):
    sq = math.isqrt(M)
    cb = max(k for k in range(1, 20) if k ** 3 <= M)
    six = max(k for k in range(1, 10) if k ** 6 <= M)
    v = M - sq - cb + six
    assert v == sum(math.isqrt(x) ** 2 != x and round(x ** (1 / 3)) ** 3 != x for x in range(1, M + 1))
    lst = ", ".join(f"${k ** 6}$" for k in range(1, six + 1))
    return P(f"$1$-ээс ${M}$ хүртэлх натурал $x$ тоонуудын хэдэд нь $x^{{1/2}}$ ба $x^{{1/3}}$ хоёулаа иррационал байх вэ?", f"For how many natural numbers $x$ from $1$ to ${M}$ are $x^{{1/2}}$ and $x^{{1/3}}$ both irrational?",
             n(v), [(n(M - sq - cb), "overlap-forgotten", (f"Гүйцэд квадрат бөгөөд гүйцэд куб тоонуудыг хоёр удаа хасжээ: {lst}.", f"The numbers that are both squares and cubes were taken away twice: {lst}.")),
                    (n(M - sq), "only-squares", ("Зөвхөн гүйцэд квадратуудыг хасжээ.", "Only the perfect squares were taken away.")), (n(sq + cb - six), "opposite", ("Энэ нь ядаж нэг язгуур нь рационал байх тооны тоо.", "That counts the numbers with at least one rational root."))],
             (f"$x^{{1/2}}$ рационал: ${sq}$ гүйцэд квадрат. $x^{{1/3}}$ рационал: ${cb}$ гүйцэд куб. Хоёуланд нь орох нь ${six}$: {lst}. Иймд ${M} - ({sq} + {cb} - {six}) = {v}$.", f"$x^{{1/2}}$ is rational for ${sq}$ perfect squares. $x^{{1/3}}$ is rational for ${cb}$ perfect cubes. Both hold for ${six}$: {lst}. So the count is ${M} - ({sq} + {cb} - {six}) = {v}$."),
             ("Эсрэгээр нь тоолоорой: ядаж нэг язгуур нь рационал байх тоо хэд вэ?", "Count the opposite: how many numbers have at least one rational root?"),
             [f"{sq}**2 <= {M}", f"{sq + 1}**2 > {M}", f"{cb}**3 <= {M}", f"{cb + 1}**3 > {M}", f"{six}**6 <= {M}", f"{six + 1}**6 > {M}", f"Eq({M}-({sq}+{cb}-{six}), {v})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Дүрс дэх язгуур", "Radicals in figures"),
         ("Урт нь язгуураар илэрхийлэгдэх хэрчмийг олоод, яг утгаар нь тооцно.", "Find the segment whose length is a root and keep its value exact."),
         ("Дүрс, биет, бодит хэмжээний бодлогод гарсан язгуурыг хялбарчлах, чөлөөлөх, хаана тоймлохыг шийдэх.", "Simplify and rationalise the roots that come from figures, solids and real sizes, and decide where to round."),
         ("Катетууд нь $a$, $b$ бол гипотенуз $\\sqrt{a^2 + b^2}$. Тоймлохоосоо өмнө хуваарийг иррационалаас чөлөөлнө.", "If the legs are $a$ and $b$, the hypotenuse is $\\sqrt{a^2 + b^2}$. Rationalise the denominator before you round."))


@G.kind("figure", 2, [((-3, -2), (1, 0), (-2, 1)), ((-2, -3), (1, 0), (-3, 1)), ((-4, -3), (2, -1), (-3, 4))])
def _(a, b, c):
    ux, uy, vx, vy = b[0] - a[0], b[1] - a[1], c[0] - a[0], c[1] - a[1]
    dbl = abs(ux * vy - uy * vx)
    L2 = ux * ux + uy * uy
    k, s = split(L2)
    h = Q(dbl, k * s)
    dot = ux * vx + uy * vy
    assert 0 < dot < L2
    ar = Q(dbl, 2)
    fig = plane(x=(-6, 6), y=(-5, 5), paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")])
    return P("Зурагт $ABC$ гурвалжныг үзүүлэв. $C$ оройгоос $AB$ талд буулгасан өндрийн уртыг хуваарьт язгуургүйгээр, хамгийн энгийн хэлбэрээр бичээрэй.", "The figure shows triangle $ABC$. Write the length of the height from $C$ to the side $AB$ in simplest form with no root in a denominator.",
             t_(cr(h, s)), [(t_(cr(h / 2, s)), "half-forgotten", ("Талбайг $AB$-д хуваахдаа $2$-оор үржүүлэхээ мартжээ.", "The area was divided by $AB$ without doubling it.")),
                            (t_(rt(vx * vx + vy * vy)), "side-for-height", ("Энэ нь $AC$ талын урт. Өндөр нь $AB$-д перпендикуляр.", "That is the length of the side $AC$. The height is perpendicular to $AB$.")),
                            (n(Q(dbl, L2)), "root-forgotten", ("$AB$-гийн оронд $AB^2$-д хуваажээ.", "This divides by $AB^2$ instead of $AB$."))],
             (f"$AB = \\sqrt{{{abs(ux)}^2 + {abs(uy)}^2}} = {rt(L2)}$. Торыг ашиглан олсон талбай нь ${rat(ar)}$. $\\frac{{1}}{{2}} \\cdot {rt(L2)} \\cdot h = {rat(ar)}$ тул $h = \\frac{{{dbl}}}{{{rt(L2)}}} = {cr(h, s)}$.", f"$AB = \\sqrt{{{abs(ux)}^2 + {abs(uy)}^2}} = {rt(L2)}$. The area found on the grid is ${rat(ar)}$. From $\\frac{{1}}{{2}} \\cdot {rt(L2)} \\cdot h = {rat(ar)}$ we get $h = \\frac{{{dbl}}}{{{rt(L2)}}} = {cr(h, s)}$."),
             ("Талбайг тороор тоолж олоод, суурь ба өндрөөр илэрхийлээрэй.", "Find the area on the grid, then write it with the base and the height."),
             [f"Eq(Abs(({ux})*({vy})-({uy})*({vx})), {dbl})", eq(f"{S(h)}*sqrt({s})*sqrt({L2})/2", S(ar))], fig=fig)


@G.kind("figure", 2, [(4, 4), (5, 5), (5, 3)])
def _(w, h):
    P_ = [(x, y) for x in range(w) for y in range(h) if (x, y) != (0, 0)]
    sq = [x * x + y * y for x, y in P_]
    irr = sorted({z for z in sq if math.isqrt(z) ** 2 != z})
    allv = sorted(set(sq))
    cnt = sum(math.isqrt(z) ** 2 != z for z in sq)
    r = len(irr)
    fig = plane(x=(0, w - 1), y=(0, h - 1), bare=True, points=[(0, 0, "A"), *P_])
    return P(f"Зурагт ${w * h}$ цэгийг $1$ см алхамтай торон дээр тэмдэглэжээ. $A$ цэгийг бусад цэг бүртэй хэрчмээр холбоно. Уртыг нь см-ээр хэмжихэд хэдэн ялгаатай иррационал тоо гарах вэ?", f"The figure shows ${w * h}$ points on a grid with a step of $1$ cm. The point $A$ is joined by a segment to each of the other points. How many different irrational numbers do we get for the lengths in centimetres?",
             n(r), [(n(cnt), "repeats-counted", ("Ижил урттай хэрчмүүдийг давхар тоолжээ. Жишээ нь тэгш хэмтэй хоёр хэрчим ижил урттай.", "Equal lengths were counted more than once. Two symmetric segments, for example, have the same length.")),
                    (n(len(allv)), "rational-included", ("Бүхэл урттай хэрчмүүдийг бас тоолжээ.", "Whole-number lengths were counted too.")), (n(len(P_)), "all-segments", ("Энэ нь бүх хэрчмийн тоо.", "That is the number of all the segments.")), (n(r - 1), "one-missed", ("Нэг урт дутуу байна. Квадратуудын жагсаалтаа шалгаарай.", "One length is missing. Check your list of squares."))],
             (f"Уртын квадрат $a^2 + b^2$ байна. Гүйцэд квадрат биш ялгаатай утгууд: {', '.join(t_(z) for z in irr)}. Нийт ${r}$.", f"The square of a length is $a^2 + b^2$. The different values that are not perfect squares: {', '.join(t_(z) for z in irr)}. There are ${r}$."),
             ("Уртын квадратуудыг жагсаагаад, давхардсан ба гүйцэд квадратуудыг хасаарай.", "List the squares of the lengths, then remove repeats and perfect squares."),
             [f"Eq({len(irr)}, {r})", *[f"Ne(sqrt({z}), {math.isqrt(z)})" for z in irr]], fig=fig)


@G.kind("reverse", 2, [4, 6, 5])
def _(f):
    N = f ** 3
    return P(f"Ижил хэмжээтэй $n$ лаан кубыг хайлуулж, хаягдалгүйгээр нэг том куб цутгажээ. Том кубын гадаргуугийн талбай анхны бүх жижиг кубын гадаргуугийн нийлбэрээс ${f}$ дахин бага гарчээ. $n$ хэд вэ?",
             f"A number $n$ of equal wax cubes are melted and cast, with nothing lost, into one large cube. The surface area of the large cube is ${f}$ times smaller than the total surface area of all the small cubes. Find $n$.",
             n(N), [(n(f), "ratio-is-count", ("Кубын тоо нь гадаргуугийн харьцаатай тэнцэхгүй. Том кубын ирмэг ч ихэснэ.", "The number of cubes is not the ratio of the surfaces. The edge of the large cube grows too.")),
                    (n(f * f), "exponent-half", (f"${f * f}$ куб бол харьцаа ${f * f}^{{1/3}}$ гарна. Эзэлхүүний илтгэгчид $3$ хуваарь орно.", f"With ${f * f}$ cubes the ratio is ${f * f}^{{1/3}}$. Volume brings the denominator $3$ into the exponent.")),
                    (n(3 * f), "exponent-as-division", (f"$n^{{1/3}} = {f}$ тэгшитгэлээс $n$-ийг олохдоо куб зэрэгт дэвшүүлэхийн оронд $3$-аар үржүүлжээ.", f"To get $n$ from $n^{{1/3}} = {f}$, the number was multiplied by $3$ instead of cubed."))],
             (f"Жижиг кубын ирмэг $a$ бол том кубынх $n^{{1/3}}a$. Гадаргуунууд нь $6na^2$ ба $6n^{{2/3}}a^2$. Харьцаа $n^{{1 - 2/3}} = n^{{1/3}} = {f}$ тул $n = {f}^3 = {N}$.", f"If a small cube has edge $a$, the large one has edge $n^{{1/3}}a$. The surfaces are $6na^2$ and $6n^{{2/3}}a^2$. Their ratio is $n^{{1 - 2/3}} = n^{{1/3}} = {f}$, so $n = {f}^3 = {N}$."),
             ("Том кубын ирмэг жижиг кубынхээс хэд дахин урт вэ? Үүнийг $n$-ээр бичээрэй.", "How many times as long as a small edge is the large one? Write it with $n$."), [f"Eq(6*{N}/(6*{N}**Rational(2,3)), {f})"])


@G.kind("modelling", 3, [24, 19, 30])
def _(d):
    ex = 2 * d / math.sqrt(3)
    ap = Q(2 * d, 3) * Q(173, 100)
    v = math.ceil(ex)
    assert math.ceil(float(ap)) == v and min(ex - math.floor(ex), v - ex) > 0.02
    r = d / math.sqrt(3)
    k = 4 / r
    pts = {f"h{i}": (4 * math.cos(math.radians(60 * i)), 4 * math.sin(math.radians(60 * i))) for i in range(6)}
    yy = d / 2 * k
    pts |= {"O": (0, 0), "t": (0, yy), "b": (0, -yy), "l": (1.15, 0)}
    fig = tuple(geo_fig(pts, [circle("O", 4, dashed=True), polygon(*[f"h{i}" for i in range(6)], fill=True), seg("b", "t"), ang("t", "h1", "O", right=True), ang("b", "O", "h5", right=True), note("l", f"{d} {m}")], height=190) for m in ("мм", "mm"))
    c = lambda z: u(z, "мм", "mm")
    sh = dec(Q(math.floor(ap * 100 + Q(1, 2)), 100))
    return P(f"Боолтын зөв зургаан өнцөгт толгойг дугуй төмөр савхнаас зорж хийнэ. Зурагт огтлолыг үзүүлэв, эсрэг талуудын хоорондох зай ${d}$ мм. Зөв зургаан өнцөгтийн эсрэг талуудын зай $d$, эсрэг оройнуудын зай $D$ бол $d = \\frac{{\\sqrt{{3}}}}{{2}}D$. Савхны диаметр миллиметрээр бүхэл тоо бол хамгийн багадаа хэдэн мм байх вэ? $\\sqrt{{3}} \\approx 1.73$.",
             f"The regular hexagonal head of a bolt is cut from a round rod. The figure shows the cross-section, and opposite sides are ${d}$ mm apart. In a regular hexagon with distance $d$ between opposite sides and $D$ between opposite corners, $d = \\frac{{\\sqrt{{3}}}}{{2}}D$. The diameter of the rod is a whole number of millimetres. What is the least it can be? $\\sqrt{{3}} \\approx 1.73$.",
             c(v), [(c(v - 1), "rounded-down", (f"$D \\approx {sh}$ мм. Савх үүнээс нарийн бол оройнууд нь бүтэн гарахгүй.", f"Here $D \\approx {sh}$ mm. A thinner rod leaves no metal for the corners.")),
                    (c(math.ceil(d * math.sqrt(3) / 2)), "formula-reversed", ("$d$-г $\\frac{\\sqrt{3}}{2}$-оор үржүүлжээ. Энд $d$ мэдэгдэж байгаа, $D$-г олно.".replace("$\\frac{\\sqrt{3}}{2}$-оор", "$\\frac{\\sqrt{3}}{2}$ тоогоор"), "The distance $d$ was multiplied by $\\frac{\\sqrt{3}}{2}$. Here $d$ is known and $D$ is wanted.")),
                    (c(d), "corners-ignored", ("Энэ нь эсрэг талуудын зай. Оройнууд үүнээс хол байна.", "That is the distance between opposite sides. The corners are farther apart."))],
             (f"$D = \\frac{{2 \\cdot {d}}}{{\\sqrt{{3}}}} = {cr(Q(2 * d, 3), 3)} \\approx {sh}$ мм. Савх үүнээс нарийн байж болохгүй тул дээш нь бүхэлчилнэ: ${v}$ мм.", f"$D = \\frac{{2 \\cdot {d}}}{{\\sqrt{{3}}}} = {cr(Q(2 * d, 3), 3)} \\approx {sh}$ mm. The rod may not be thinner than this, so round up: ${v}$ mm."),
             ("$D$-г олоод хуваарийг иррационалаас чөлөөлөөрэй. Дараа нь аль тийш бүхэлчлэхийг бодоорой.", "Find $D$ and rationalise. Then think which way to round."),
             [f"2*{d}/sqrt(3) <= {v}", f"2*{d}/sqrt(3) > {v - 1}"], fig=fig)


@G.kind("figure", 3, [30, 100, 50])
def _(M):
    k = next(i for i in range(1, 60) if 2 ** i > M * M)
    sm = next(i for i in range(1, 60) if 2 ** i > M)
    pts, ob = {"O": (0, 0), "q0": (1, 0)}, []
    for i in range(1, 6):
        r = 2 ** (i / 2)
        pts[f"q{i}"] = (r * math.cos(math.radians(45 * i)), r * math.sin(math.radians(45 * i)))
        ob += [seg("O", f"q{i - 1}"), seg(f"q{i - 1}", f"q{i}"), *([ang(f"q{i - 1}", "O", f"q{i}", right=True)] if i > 3 else [])]
        gx, gy = [(0 + pts[f"q{i - 1}"][j] + pts[f"q{i}"][j]) / 3 for j in (0, 1)]
        if i > 1:
            pts[f"n{i}"] = (gx, gy)
            ob.append(note(f"n{i}", str(i)))
    ob.append(seg("O", "q5"))
    pts["n1"] = (0.62, -0.42)
    ob.append(note("n1", "1"))
    fig = geo_fig(pts, ob, height=200)
    ex = f"2^{{{k}}} > {M * M}"
    return P(f"Зурагт адил хажуут тэгш өнцөгт гурвалжнуудыг дугаарлан залгаж зуржээ. Нэгдүгээр гурвалжны катет $1$ см. Дараагийн гурвалжин бүрийн катет нь өмнөх гурвалжныхаа гипотенуз. Гипотенуз нь ${M}$ см-ээс урт байх анхны гурвалжны дугаарыг олоорой.",
             f"The figure shows a chain of numbered isosceles right triangles. The legs of the first triangle are $1$ cm. The legs of each next triangle are equal to the hypotenuse of the one before. Find the number of the first triangle whose hypotenuse is longer than ${M}$ cm.",
             n(k), [(n(sm), "root-as-two", ("Гипотенузыг алхам бүрд $2$ дахин ихэсдэг гэж бодсон байна. $\\sqrt{2}$ дахин ихэснэ.", "This doubles the hypotenuse at every step. It grows $\\sqrt{2}$ times.")),
                    (n(k - 1), "off-by-one", (f"${k - 1}$ дугаар гурвалжны гипотенуз $2^{{{k - 1}/2}}$ см, энэ нь ${M}$ см-ээс богино.", f"Triangle ${k - 1}$ has hypotenuse $2^{{{k - 1}/2}}$ cm, which is shorter than ${M}$ cm.")),
                    (n(k + 1), "leg-for-hypotenuse", ("Катетыг гипотенуз гэж авсан байна.", "A leg was taken for the hypotenuse."))],
             (f"Гипотенуз алхам бүрд $\\sqrt{{2}}$ дахин ихэсдэг тул $n$ дугаар гурвалжных $2^{{n/2}}$ см. $2^{{n/2}} > {M}$ буюу $2^n > {M * M}$. $2^{{{k - 1}}} = {2 ** (k - 1)}$, $2^{{{k}}} = {2 ** k}$ тул $n = {k}$.", f"Each step makes the hypotenuse $\\sqrt{{2}}$ times as long, so triangle $n$ has hypotenuse $2^{{n/2}}$ cm. We need $2^{{n/2}} > {M}$, that is $2^n > {M * M}$. Since $2^{{{k - 1}}} = {2 ** (k - 1)}$ and $2^{{{k}}} = {2 ** k}$, we get $n = {k}$."),
             ("Гипотенузуудыг $2$-ын зэргээр бичээрэй.", "Write the hypotenuses as powers of $2$."), [f"2**{k} > {M}**2", f"2**{k - 1} <= {M}**2"], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загвар ба шийдвэр", "Models and decisions"),
         ("Томьёонд яг утгыг хэрэглэнэ. Ойролцоо утга шийдвэрийг өөрчилж болзошгүй.", "Keep exact values in a formula. An approximate value may change the decision."),
         ("Рационал илтгэгч, язгуур орсон загвараас асуусан хэмжигдэхүүнийг олж, хариуг нөхцөлтэй тулгах.", "Find the quantity asked for from a model with a rational exponent or a root and check it against the situation."),
         ("Нэгж ч зэргийн хуулиар хувирна: $\\sqrt{\\text{м}^2} = \\text{м}$. Эерэг тоонуудыг жишихдээ квадратуудыг нь жишиж болно.", "Units follow the exponent laws too: $\\sqrt{\\text{m}^2} = \\text{m}$. Positive numbers may be compared by their squares."))


@H.kind("modelling", 2, [(2, 16), (3, 81), (10, 10000)])
def _(r, m):
    c = lambda v: (f"${rat(v) if isinstance(v, Q) else v}$ дахин", f"${rat(v) if isinstance(v, Q) else v}$ times")
    M = f"{m:,}".replace(",", "\\,") if m >= 10000 else str(m)
    return P(f"Хөхтөн амьтны хоногт зарцуулах энерги ойролцоогоор биеийн массын $\\frac{{3}}{{4}}$ зэрэгт пропорционал байдаг. Нэг амьтан нөгөөгөөсөө ${M}$ дахин хүнд. $1$ кг масс тутамд том амьтан жижгээсээ хэд дахин бага энерги зарцуулах вэ?",
             f"The energy a mammal uses in a day is roughly proportional to the power $\\frac{{3}}{{4}}$ of its body mass. One animal is ${M}$ times as heavy as another. For each $1$ kg of mass, how many times less energy does the large animal use than the small one?",
             c(r), [(c(r ** 3), "total-not-per-kg", (f"Энэ нь нийт энергийн харьцаа: том амьтан нийтдээ ${r ** 3}$ дахин их зарцуулна.", f"That is the ratio of the total energies: the large animal uses ${r ** 3}$ times as much in all.")),
                    (c(Q(m, 4)), "exponent-as-division", (f"${M}$ тоог $4$ гэсэн тоонд хуваажээ. $\\frac{{1}}{{4}}$ илтгэгч бол дөрөв дэх зэргийн язгуур.", f"The number ${M}$ was divided by $4$. The exponent $\\frac{{1}}{{4}}$ is a fourth root.")),
                    (c(M), "mass-ratio", ("Энэ нь массын харьцаа.", "That is the ratio of the masses."))],
             (f"Нийт энерги ${M}^{{3/4}} = {r}^3 = {r ** 3}$ дахин их, масс ${M}$ дахин их. $1$ кг тутамд ${M}^{{3/4 - 1}} = {M}^{{-1/4}} = \\frac{{1}}{{{r}}}$ болно. Иймд ${r}$ дахин бага.", f"The total energy is ${M}^{{3/4}} = {r}^3 = {r ** 3}$ times as large and the mass ${M}$ times. For each $1$ kg this gives ${M}^{{3/4 - 1}} = {M}^{{-1/4}} = \\frac{{1}}{{{r}}}$. So it is ${r}$ times less."),
             ("Нийт энергийн харьцааг массын харьцаанд хуваагаарай.", "Divide the ratio of the energies by the ratio of the masses."), [f"Eq({m}**Rational(3,4)/{m}, Rational(1,{r}))"])


UN = [
    (("Савлуурын нэг савлах хугацаа $T$ (с) нь савлуурын урт $L$ (м) ба чөлөөт уналтын хурдатгал $g$ (м/с²) хоёроос хамаарна. Томьёонд орох $2\\pi$ нь нэгжгүй тоо.", "The time $T$ (s) of one swing of a pendulum depends on its length $L$ (m) and on the acceleration of free fall $g$ (m/s²). The factor $2\\pi$ in the formulas is a number without a unit."),
     ["2\\pi \\cdot \\frac{L}{g}", "2\\pi\\sqrt{\\frac{L}{g}}", "2\\pi\\sqrt{\\frac{g}{L}}", "2\\pi\\sqrt{Lg}"], 2, ("секунд", "seconds"), "T",
     [("с²", "s²"), ("с", "s"), ("$\\frac{1}{\\text{с}}$", "$\\frac{1}{\\text{s}}$"), ("м/с", "m/s")], ["Eq(sqrt(L/(L/s**2)), s)"]),
    (("Тайван байдлаас $a$ (м/с²) тогтмол хурдатгалтай хөдөлсөн машин $s$ (м) зам туулаад $v$ (м/с) хурдтай болжээ.", "A car starts from rest with constant acceleration $a$ (m/s²), covers a distance $s$ (m) and reaches the speed $v$ (m/s)."),
     ["as", "\\sqrt{\\frac{a}{s}}", "\\sqrt{2as}", "\\sqrt{\\frac{2s}{a}}"], 3, ("метр секунд", "metres per second"), "v",
     [("м²/с²", "m²/s²"), ("$\\frac{1}{\\text{с}}$", "$\\frac{1}{\\text{s}}$"), ("м/с", "m/s"), ("с", "s")], ["Eq(sqrt(L/s**2*L), L/s)"]),
    (("Цутгамал кубын масс $m$ (кг), материалын нягт $\\rho$ (кг/м³), ирмэгийн урт $a$ (м).", "A cast cube has mass $m$ (kg), the density of its material is $\\rho$ (kg/m³) and its edge is $a$ (m)."),
     ["\\frac{m}{\\rho}", "\\left(\\frac{m}{\\rho}\\right)^{1/2}", "\\left(\\frac{\\rho}{m}\\right)^{1/3}", "\\left(\\frac{m}{\\rho}\\right)^{1/3}"], 4, ("метр", "metres"), "a",
     [("м³", "m³"), ("$\\text{м}^{3/2}$", "$\\text{m}^{3/2}$"), ("$\\frac{1}{\\text{м}}$", "$\\frac{1}{\\text{m}}$"), ("м", "m")], ["Eq((k/(k/L**3))**Rational(1,3), L)"]),
]
_sy = {x: sp.Symbol(x, positive=True) for x in "Lsk"}


@H.kind("compare", 2, [0, 1, 2])
def _(i):
    st, fs, k, unit, let, us, chk = UN[i]
    for c in chk:
        assert sp.sympify(c, locals=_sy) == sp.true, c
    a, b = T2(("Дугаар", "Томьёо"), ("No.", "Formula"), [f"${let} = {f}$" for f in fs])
    un = [u_ for u_ in us]
    lst = lambda j: ", ".join(f"${x + 1}$: {un[x][j]}" for x in range(4))
    j = {0: ["Eq(sqrt(4/Rational(4,9)), 3)"], 1: ["Eq(sqrt(2*2*9), 6)"], 2: ["Eq((8*5/5)**Rational(1,3), 2)"]}[i]
    return P(f"{st[0]} Нэгж нь зөвхөн нэг томьёонд таарна.{a}Хэмжих нэгжийг нь шалгаад, боломжтой ганц томьёоны дугаарыг бичээрэй.", f"{st[1]} The units fit in only one of these formulas.{b}Check the units and write the number of the only possible formula.",
             n(k), others(k, fb={x + 1: (f"Баруун талын нэгж нь {un[x][0]} болно.", f"The unit of the right side is {un[x][1]}.") for x in range(4)}),
             (f"Баруун талын нэгжүүд: {lst(0)}. Зүүн талын нэгж {us[k - 1][0]} тул ${k}$ дугаартай томьёо таарна.", f"The units of the right sides: {lst(1)}. The unit on the left is {us[k - 1][1]}, so formula ${k}$ fits."),
             ("Үсгүүдийн оронд нэгжийг нь тавиад, зэргийн хуулиар хялбарчлаарай.", "Put the units in place of the letters and simplify with the exponent laws."), j)


@H.kind("reverse", 3, [(4, 25), (9, 49), (1, 36)])
def _(h1, h2):
    a, b = math.isqrt(h1), math.isqrt(h2)
    d = Q(36, 10) * (a + b)
    D = dec(d)
    R_ = 10.0
    th1, th2 = math.radians(17), math.radians(33)
    on = lambda t: (R_ * math.sin(t), R_ * math.cos(t) - R_)
    top = lambda t: (R_ * math.tan(t), 0.0)
    assert abs(math.hypot(top(th2)[0], R_) * math.cos(th2) - R_) < 1e-9
    pts = {"O": (0, -R_), "E0": on(-th1), "E": top(-th1), "T0": on(th2), "T": top(th2)}
    fig = geo_fig(pts, [arc("O", R_, 90 - 40, 90 + 26), seg("E0", "E"), seg("T0", "T"), seg("E", "T", dashed=True)], show=("E", "T"), height=130)
    m = lambda v: u(v, "м", "m")
    s = a + b
    return P(f"Далайн түвшнээс $h$ м өндөрт байгаа нүднээс тэнгэрийн хаяа хүртэлх зай ойролцоогоор $3.6\\sqrt{{h}}$ км. Завин дээрх хүний нүд $E$ далайн түвшнээс ${h1}$ м өндөрт. Гэрэлт цамхгийн орой $T$ анх ${D}$ км зайнаас харагджээ. $T$ далайн түвшнээс хэдэн метр өндөрт вэ? Зураг масштабгүй.",
             f"For an eye $h$ m above the sea the horizon is about $3.6\\sqrt{{h}}$ km away. The eye $E$ of a person in a boat is ${h1}$ m above the sea. The top $T$ of a lighthouse first comes into view at a distance of ${D}$ km. How many metres above the sea is $T$? The figure is not to scale.",
             m(h2), [(m(s * s), "eye-forgotten", ("Завин дээрх хүний нүдний өндрийг тооцоогүй байна.", "The height of the eye in the boat was left out.")),
                     (m(s * s - h1), "root-of-sum", ("$\\sqrt{a} + \\sqrt{b}$ нийлбэрийг $\\sqrt{a + b}$ гэж үзжээ.", "The sum $\\sqrt{a} + \\sqrt{b}$ was taken for $\\sqrt{a + b}$.")), (m(b), "square-forgotten", ("Энэ нь өндрийн квадрат язгуур.", "That is the square root of the height."))],
             (f"Харааны шулуун далайд хүрэх цэгээр хоёр хуваагдана: $3.6\\sqrt{{{h1}}} + 3.6\\sqrt{{h}} = {D}$. Эндээс ${a} + \\sqrt{{h}} = {s}$, $\\sqrt{{h}} = {b}$, $h = {h2}$ м.", f"The point where the line of sight touches the sea splits the distance in two: $3.6\\sqrt{{{h1}}} + 3.6\\sqrt{{h}} = {D}$. So ${a} + \\sqrt{{h}} = {s}$, $\\sqrt{{h}} = {b}$ and $h = {h2}$ m."),
             ("Харааны шулуун далайн гадаргуутай шүргэх цэгээс хоёр тийш хэмжээрэй.", "Measure in both directions from the point where the line of sight touches the sea."),
             [f"Eq(Rational(36,10)*(sqrt({h1})+sqrt({h2})), {S(d)})"], fig=fig)


@H.kind("multi-step", 3, [(2, Q(3, 2)), (3, Q(2)), (7, Q(3))])
def _(N, x):
    y = Q(N) / x
    a = (x + y) / 2
    e = a * a - N
    pl = lambda v: str(v.p) if v.q == 1 else f"{v.p}/{v.q}"
    k = 4 / float(x)
    pts = {"a": (0, 0), "b": (float(x) * k, 0), "c": (float(x) * k, float(y) * k), "d": (0, float(y) * k)}
    fig = geo_fig(pts, [seg("a", "b", pl(x)), seg("b", "c", pl(y)), seg("c", "d"), seg("d", "a")], height=150)
    return P(f"Зурагт талбай нь ${N}$ байх тэгш өнцөгтийг үзүүлэв. $\\sqrt{{{N}}}$ нь ийм талбайтай квадратын тал тул тэгш өнцөгтийн хоёр талын дундаж нь $\\sqrt{{{N}}}$-тэй ойролцоо тоо болно. Энэ дунджийн квадрат ${N}$-оос хэдээр их вэ? Бутархайгаар бичээрэй.".replace(f"$\\sqrt{{{N}}}$-тэй ойролцоо", f"$\\sqrt{{{N}}}$ язгууртай ойролцоо").replace(f"${N}$-оос", W(N, "abl")),
             f"The figure shows a rectangle of area ${N}$. Since $\\sqrt{{{N}}}$ is the side of a square of this area, the mean of the two sides of the rectangle is a number close to $\\sqrt{{{N}}}$. By how much is the square of this mean greater than ${N}$? Write a fraction.",
             n(e), [(n(a), "halfway", ("Энэ нь хоёр талын дундаж.", "That is the mean of the two sides.")), (n(x * x - N), "side-not-mean", ("Дунджийн оронд урт талын квадратыг авчээ.", "The square of the longer side was used instead of the mean.")),
                    (n(a * a), "halfway", (f"Энэ нь дунджийн квадрат. Одоо ${N}$-ыг хасна.".replace(f"${N}$-ыг", W(N, "acc")), f"That is the square of the mean. Now subtract ${N}$.")), (n(x - y), "sides-subtracted", ("Энэ нь хоёр талын ялгавар.", "That is the difference of the two sides."))],
             (f"Дундаж нь $\\frac{{1}}{{2}}\\left({rat(x)} + {rat(y)}\\right) = {rat(a)}$. Квадрат нь ${rat(a * a)}$, ялгавар ${rat(a * a)} - {N} = {rat(e)}$. Тэгэхээр $\\sqrt{{{N}}} \\approx {rat(a)}$ сайн ойролцоолол.", f"The mean is $\\frac{{1}}{{2}}\\left({rat(x)} + {rat(y)}\\right) = {rat(a)}$. Its square is ${rat(a * a)}$ and the difference is ${rat(a * a)} - {N} = {rat(e)}$. So $\\sqrt{{{N}}} \\approx {rat(a)}$ is a good approximation."),
             ("Талуудыг зургаас уншаад дунджийг нь бутархайгаар олоорой.", "Read the sides from the figure and find their mean as a fraction."), [f"Eq({S(x)}*{S(y)}, {N})", f"Eq((({S(x)}+{S(y)})/2)**2-{N}, {S(e)})"], fig=fig)


@H.kind("find-the-mistake", 3, [(8, 14, "2.8"), (12, 45, "3.46"), (18, 72, "4.2")])
def _(A_, L, ap):
    k = math.isqrt(L * L // A_)
    bad = int(Q(L) / Q(ap))
    assert k * k * A_ <= L * L < (k + 1) ** 2 * A_ and bad == k + 1 and Q(ap) ** 2 < A_
    r, s = split(A_)
    return P(f"Талбай нь ${A_}$ дм² байх квадрат хавтангуудыг ${L}$ дм урт ханын дагуу нэг эгнээнд, таслахгүй, завсаргүй тавина. Дорж $\\sqrt{{{A_}}} \\approx {ap}$ гэж аваад ${bad}$ хавтан багтана гэжээ. Энэ буруу. Хамгийн олондоо хэдэн хавтан багтах вэ?",
             f"Square tiles of area ${A_}$ dm² are laid in one row along a wall ${L}$ dm long, uncut and without gaps. Dorj took $\\sqrt{{{A_}}} \\approx {ap}$ and said that ${bad}$ tiles fit. This is wrong. What is the greatest number of tiles that fit?",
             n(k), [(n(bad), "rounded-too-early", (f"${ap} < \\sqrt{{{A_}}}$ тул хавтангийн талыг багасгаж авчээ. ${bad}^2 \\cdot {A_} = {bad * bad * A_}$ нь ${L}^2 = {L * L}$-ээс их.".replace(f"= {L * L}$-ээс их", f"= {L * L}$ тооноос их"), f"Since ${ap} < \\sqrt{{{A_}}}$, the side of a tile was made too short. The number ${bad}^2 \\cdot {A_} = {bad * bad * A_}$ is greater than ${L}^2 = {L * L}$.")),
                    (n(k - 1), "off-by-one", (f"Дахиад нэг хавтан багтана: ${k}^2 \\cdot {A_} = {k * k * A_} < {L * L}$.", f"One more tile fits: ${k}^2 \\cdot {A_} = {k * k * A_} < {L * L}$.")),
                    (n(L // A_), "area-for-side", ("Ханын уртыг хавтангийн талбайд хуваажээ. Талын уртад нь хуваана.", "The length of the wall was divided by the area of a tile. Divide by its side."))],
             (f"$n$ хавтан багтах нөхцөл $n\\sqrt{{{A_}}} \\le {L}$, өөрөөр хэлбэл ${A_}n^2 \\le {L * L}$. ${A_} \\cdot {k}^2 = {A_ * k * k}$, ${A_} \\cdot {bad}^2 = {A_ * bad * bad}$. Иймд ${k}$ хавтан.", f"The tiles fit if $n\\sqrt{{{A_}}} \\le {L}$, that is ${A_}n^2 \\le {L * L}$. We have ${A_} \\cdot {k}^2 = {A_ * k * k}$ and ${A_} \\cdot {bad}^2 = {A_ * bad * bad}$. So ${k}$ tiles fit."),
             ("Язгуурыг тоймлохгүйгээр, хоёр талыг квадрат зэрэгт дэвшүүлж жишээрэй.", "Do not round the root. Compare the squares of both sides."), [f"{k}*sqrt({A_}) <= {L}", f"{k + 1}*sqrt({A_}) > {L}"])


@H.kind("reverse", 3, [(512, 2, 9, Q(2, 3)), (256, 2, 8, Q(1, 2)), (16, 2, 4, Q(3, 2))])
def _(N, b, e, p):
    mid, end = Q(b) ** (e * p), Q(b) ** (e * p * p)
    assert mid.q == 1 and end.q == 1
    pts = {"a": (0, 0), "b": (4, 0), "c": (8, 0), "a1": (0.95, 0), "b0": (3.05, 0), "b1": (4.95, 0), "c0": (7.05, 0), "u": (2, 0.5), "w": (6, 0.5)}
    tip = {}
    for i, k in enumerate(("b0", "c0")):
        x = pts[k][0]
        tip |= {f"t{i}": (x - 0.28, 0.17), f"s{i}": (x - 0.28, -0.17)}
    pts |= tip
    fig = tuple(geo_fig(pts, [circle("a", 0.9), circle("b", 0.9), circle("c", 0.9), note("a", N), note("b", "?"), note("c", end), seg("a1", "b0"), seg("b1", "c0"), seg("t0", "b0"), seg("s0", "b0"), seg("t1", "c0"), seg("s1", "c0"), note("u", l), note("w", l)], height=110) for l in ("p зэрэг", "power p"))
    ex1, ex2 = e * p, e * p * p
    return P(f"Программ өгсөн эерэг тоог $p$ зэрэгт дэвшүүлдэг, $p > 0$. Зурагт ${N}$ тоонд уг үйлдлийг дараалан хоёр удаа хийхэд ${end}$ гарчээ. Асуултын тэмдгийн оронд ямар тоо байх вэ?", f"A program raises any positive number to the power $p$, where $p > 0$. In the figure this is done twice in a row, starting with ${N}$, and the result is ${end}$. What number stands in place of the question mark?",
             n(mid), [(n(Q(N + end, 2)), "mean-of-numbers", ("Хоёр тооны дунджийг авчээ. Алхам бүрд тоо биш, илтгэгч ижил тоогоор үржигдэнэ.", "The mean of the two numbers was taken. It is the exponent that is multiplied by the same number at each step.")),
                      (n(p), "halfway", ("Энэ нь $p$-ийн утга.", "That is the value of $p$.")),
                      (n(min(Q(N), end) * b), "one-more-factor", (f"Бага тоог {W(b, 'ins')} нэг л удаа үржүүлжээ. Алхам бүрд илтгэгч $p$ тоогоор үржигдэнэ.", f"The smaller number was just multiplied by ${b}$ once. Each step multiplies the exponent by $p$."))],
             (f"${N} = {b}^{e}$, ${end} = {b}^{{{ex2}}}$. Хоёр удаа дэвшүүлэхэд илтгэгч $p^2$ тоогоор үржигдэнэ: ${e}p^2 = {ex2}$, $p = {rat(p)}$. Дундах тоо ${N}^{{{p.p}/{p.q}}} = {b}^{{{ex1}}} = {mid}$.", f"${N} = {b}^{e}$ and ${end} = {b}^{{{ex2}}}$. Two steps multiply the exponent by $p^2$: ${e}p^2 = {ex2}$, so $p = {rat(p)}$. The number in the middle is ${N}^{{{p.p}/{p.q}}} = {b}^{{{ex1}}} = {mid}$."),
             (f"Хоёр тоог ${b}$ суурьтай зэргээр бичээд, илтгэгч яаж өөрчлөгдсөнийг хараарай.", f"Write both numbers as powers of ${b}$ and see how the exponent changes."), [f"Eq({N}**{S(p)}, {mid})", f"Eq({mid}**{S(p)}, {end})"], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тооны машин хэрэглэхгүй. Эхлээд язгуурыг энгийн болгох өнцгийг хайгаарай.", "Work without a calculator. First look for the view that makes the root simple."),
         ("Язгуур, рационал илтгэгчийн хэд хэдэн санааг нэг бодлогод хослуулах.", "Bring several ideas about roots and rational exponents together in one problem."),
         ("Ойролцоо хоёр утгыг жишихдээ ялгаврыг нь хосмогоор үржүүлж, хуваана.", "To compare two close values, multiply and divide their difference by the conjugate."))


@X.kind("figure", 4, [6, 10, 4])
def _(s):
    h = s / 2
    r = h * math.sqrt(2)
    t = r - h
    pts = {"O": (0, 0), "a": (-h, -h), "b": (h, -h), "c": (h, h), "d": (-h, h), "e": (r, 0), "f": (0, r), "g": (-r, 0), "i": (0, -r)}
    oc = {"p1": (h, -t), "p2": (h, t), "p3": (t, h), "p4": (-t, h), "p5": (-h, t), "p6": (-h, -t), "p7": (-t, -h), "p8": (t, -h)}
    assert all(abs(abs(x) + abs(y) - r) < 1e-9 for x, y in oc.values()) and abs(2 * t - math.hypot(h - t, h - t)) < 1e-9
    pts |= oc
    fig = geo_fig(pts, [polygon(*oc, fill=True), polygon("a", "b", "c", "d"), polygon("e", "f", "g", "i")], show="O", height=190)
    ans = f"{8 * s}\\sqrt{{2}} - {8 * s}"
    return P(f"${s}$ см талтай квадратыг төв $O$ цэгийг нь тойруулан $45^\\circ$ эргүүлжээ. Зурагт анхны ба эргүүлсэн квадратын ерөнхий хэсэг болох найман өнцөгтийг будсан. Түүний периметрийг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.",
             f"A square with side ${s}$ cm is turned by $45^\\circ$ about its centre $O$. In the figure the common part of the two squares, an octagon, is shaded. Write its perimeter in simplest radical form.",
             u(ans, "см", "cm"), [(u(f"{4 * s}\\sqrt{{2}} - {4 * s}", "см", "cm"), "half-side", ("Найман өнцөгтийн талын хагасыг авчээ. Квадратаас гарсан гурвалжны өндөр нь талын хагастай тэнцүү.", "Half of a side of the octagon was used. The height of a triangle that sticks out is only half of that side.")),
                                  (u(Q(8 * s, 3), "см", "cm"), "sides-in-thirds", ("Квадратын талыг гурван тэнцүү хэсэгт хуваагдсан гэж бодсон байна. Захын хэсэг дундаасаа богино.", "This assumes that the side of the square is cut into three equal parts. The end parts are shorter than the middle one.")),
                                  (u(cr(4 * s, 2), "см", "cm"), "diagonals-added", ("Квадратын диагоналийн уртыг $4$ удаа авчээ.", "The diagonal of the square was taken $4$ times."))],
             (f"Эргүүлсэн квадратын диагоналийн хагас ${cr(Q(s, 2), 2)}$ см, анхны квадратын талын хагас ${s // 2}$ см. Анхны квадратаас гарсан гурвалжны өндөр ${cr(Q(s, 2), 2)} - {s // 2}$. Гурвалжин адил хажуут, тэгш өнцөгт тул суурь нь өндрөөс $2$ дахин урт: ${cr(s, 2)} - {s}$. Периметр $8\\left({cr(s, 2)} - {s}\\right) = {ans}$ см.",
              f"Half of the diagonal of the turned square is ${cr(Q(s, 2), 2)}$ cm, and half of the side of the first square is ${s // 2}$ cm. A triangle sticking out of the first square has height ${cr(Q(s, 2), 2)} - {s // 2}$. It is an isosceles right triangle, so its base is $2$ times its height: ${cr(s, 2)} - {s}$. The perimeter is $8\\left({cr(s, 2)} - {s}\\right) = {ans}$ cm."),
             ("Эргүүлсэн квадратын орой анхны квадратын талаас хэдэн см гарч байна вэ?", "How far does a corner of the turned square stick out of the first square?"),
             [eq(f"8*2*({s}*sqrt(2)/2-Rational({s},2))", f"{8 * s}*sqrt(2)-{8 * s}"), eq(f"({s}-({s}*sqrt(2)-{s}))**2/2", f"({s}*sqrt(2)-{s})**2")], fig=fig)


def halves():
    pts = {"a": (0, 0), "b": (4, 0), "c": (4, 4), "d": (0, 4), "e": (2, 0), "f": (2, 4), "g": (2, 2), "h": (4, 2), "i": (3, 2), "j": (3, 4), "n1": (1, 2), "n2": (3, 1), "n3": (2.5, 3)}
    return geo_fig(pts, [polygon("a", "b", "c", "d"), seg("e", "f"), seg("g", "h"), seg("i", "j"), note("n1", "1/2"), note("n2", "1/4"), note("n3", "1/8")], height=150)


@X.kind("figure", 4, [(2, "0.99", 100), (5, "0.9", 10), (3, "0.999", 1000)])
def _(b, sh, d):
    k = next(i for i in range(1, 30) if 2 ** i > d)
    e = lambda j: f"{b}^{{1/{2 ** j}}}"
    return P(f"Талбай нь $1$ байх квадратыг зурагт үзүүлснээр дараалан хагаслахад хэсгүүдийн талбай $\\frac{{1}}{{2}}$, $\\frac{{1}}{{4}}$, $\\frac{{1}}{{8}}$, $\\ldots$ гарна. ${e(1)}$ $\\cdot$ ${e(2)}$ $\\cdot$ ${e(3)}$ $\\cdot \\ldots$ үржвэрийн эхний $n$ үржигдэхүүнийг авахад ${b}^{{{sh}}}$ тооноос их гарах хамгийн бага $n$-ийг олоорой.",
             f"A square of area $1$ is halved again and again as in the figure, and the areas of the parts are $\\frac{{1}}{{2}}$, $\\frac{{1}}{{4}}$, $\\frac{{1}}{{8}}$, $\\ldots$. Take the first $n$ factors of the product ${e(1)}$ $\\cdot$ ${e(2)}$ $\\cdot$ ${e(3)}$ $\\cdot \\ldots$. Find the least $n$ for which their product is greater than ${b}^{{{sh}}}$.".replace("$\\ldots$. Take", "$\\ldots$ Take").replace("$\\cdot \\ldots$. Find", "$\\cdot \\ldots$ Find"),
             n(k), [(n(k - 1), "off-by-one", (f"$n = {k - 1}$ үед дутуу хэсэг $\\frac{{1}}{{{2 ** (k - 1)}}}$, энэ нь $\\frac{{1}}{{{d}}}$ тооноос их.", f"For $n = {k - 1}$ the missing part is $\\frac{{1}}{{{2 ** (k - 1)}}}$, which is greater than $\\frac{{1}}{{{d}}}$.")),
                    (n(k + 1), "off-by-one", (f"$n = {k}$ үед аль хэдийн хүрэлцэнэ: дутуу хэсэг $\\frac{{1}}{{{2 ** k}}}$.".replace("аль хэдийн хүрэлцэнэ", "хангалттай"), f"Already $n = {k}$ is enough: the missing part is $\\frac{{1}}{{{2 ** k}}}$.")),
                    (n(d // 2 + 1), "linear-thinking", (f"Дутуу хэсгийг $\\frac{{1}}{{2n}}$ гэж бодсон байна. Алхам бүрд хагасална.", f"This takes the missing part to be $\\frac{{1}}{{2n}}$. It is halved at every step.")),
                    (n(d + 1), "linear-thinking", ("Дутуу хэсгийг $\\frac{1}{n}$ гэж бодсон байна. Алхам бүрд хагасална.", "This takes the missing part to be $\\frac{1}{n}$. It is halved at every step."))],
             (f"Илтгэгчүүдийн нийлбэр нь эхний $n$ хэсгийн талбай. Үлдсэн хэсэг $\\frac{{1}}{{2^n}}$ тул үржвэр нь $b^{{1 - 1/2^n}}$, энд $b = {b}$. $1 - \\frac{{1}}{{2^n}} > {sh}$ буюу $2^n > {d}$ байх хамгийн бага $n = {k}$.", f"The sum of the exponents is the area of the first $n$ parts. The part left over is $\\frac{{1}}{{2^n}}$, so the product is $b^{{1 - 1/2^n}}$ with $b = {b}$. The least $n$ with $1 - \\frac{{1}}{{2^n}} > {sh}$, that is $2^n > {d}$, is $n = {k}$."),
             ("Илтгэгчүүдийг нэмэхэд квадратын хэдий хэсэг нь дутуу үлдэхийг зургаас хараарай.", "Add the exponents and see in the figure what part of the square is still missing."),
             [f"1-Rational(1,2**{k}) > {S(Q(sh))}", f"1-Rational(1,2**{k - 1}) <= {S(Q(sh))}", eq("+".join(f"Rational(1,2**{j})" for j in range(1, k + 1)), f"1-Rational(1,2**{k})")], fig=halves())


@X.kind("figure", 4, [(8, 7), (30, 26), (22, 19)])
def _(w, h):
    c = Q(w, 2)
    L2 = c * c + h * h
    dif = abs(L2 - w * w)
    longer = L2 > w * w
    ex = abs(math.sqrt(L2) - w)
    k = int(1 / ex)
    assert Q(1, k + 1) < Q(str(ex)[:18]) < Q(1, k) and abs(1 / ex - round(1 / ex)) > 0.01
    e = f"\\sqrt{{{L2}}} - {w}" if longer else f"{w} - \\sqrt{{{L2}}}"
    who = ("$AC$ нь $AB$-гээс", "$AC$ is longer than $AB$") if longer else ("$AC$ нь $AB$-гээс", "$AC$ is shorter than $AB$")
    sgn = "urt" if longer else "bogino"
    st = {8: 1, 30: 5, 22: 2}[w]
    hi = {8: 9, 30: 35, 22: 24}[w]
    top = {8: 8, 30: 30, 22: 20}[w]
    fig = plane(x=(0, hi), y=(0, top), paths=[[(0, 0), (w, 0), (float(c), h), (0, 0)]], points=[(0, 0, "A"), (w, 0, "B"), (float(c), h, "C")], xStep=st, yStep=st if w != 22 else 4)
    return P(f"Зурагт оройнууд нь $A(0,\\ 0)$, $B({w},\\ 0)$, $C({c},\\ {h})$ байх гурвалжныг үзүүлэв. Энэ нь адил талт мэт харагдах боловч {who[0]} арай {'урт' if longer else 'богино'}. Ялгаврыг нь $d$ гэе. $\\frac{{1}}{{n + 1}} < d < \\frac{{1}}{{n}}$ байх натурал тоо $n$-ийг олоорой.",
             f"The figure shows the triangle with vertices $A(0,\\ 0)$, $B({w},\\ 0)$, $C({c},\\ {h})$. It looks equilateral, but {who[1]} by a small amount $d$. Find the natural number $n$ for which $\\frac{{1}}{{n + 1}} < d < \\frac{{1}}{{n}}$.",
             n(k), [(n(k + 1), "wrong-side", (f"$\\frac{{1}}{{{k + 1}}} < d$ тул ${k + 1}$ нь $n$ биш, $n + 1$ болно.", f"Since $\\frac{{1}}{{{k + 1}}} < d$, the number ${k + 1}$ is $n + 1$, not $n$.")),
                    (n(w), "one-term-of-conjugate", (f"Хосмогт $\\sqrt{{{L2}}}$ ба ${w}$ хоёулаа орно.", f"The conjugate has both $\\sqrt{{{L2}}}$ and ${w}$.")) if w != k else (n(k - 1), "off-by-one"),
                    (n(k - 1), "off-by-one"), (n(int(L2)), "squares-compared", ("Энэ нь $AC^2$.", "That is $AC^2$."))],
             (f"$AB = {w}$, $AC = \\sqrt{{{L2}}}$. Хосмогоор үржүүлбэл $d = {e} = \\frac{{{dif}}}{{\\sqrt{{{L2}}} + {w}}}$. " + (f"${w} < \\sqrt{{{L2}}} < {w + 1}$ тул хуваарь ${2 * w}$ ба ${2 * w + 1}$ хоёрын хооронд. " if longer else f"$21.9^2 = 479.61 < 482 < 484$ тул хуваарь $43.9$ ба $44$ хоёрын хооронд, $d$ нь $\\frac{{1}}{{22}}$ ба $\\frac{{1}}{{21.95}}$ хоёрын хооронд. ") + f"$n = {k}$.",
              f"$AB = {w}$ and $AC = \\sqrt{{{L2}}}$. Multiplying by the conjugate gives $d = {e} = \\frac{{{dif}}}{{\\sqrt{{{L2}}} + {w}}}$. " + (f"Since ${w} < \\sqrt{{{L2}}} < {w + 1}$, the denominator lies between ${2 * w}$ and ${2 * w + 1}$. " if longer else f"Since $21.9^2 = 479.61 < 482 < 484$, the denominator lies between $43.9$ and $44$, and $d$ between $\\frac{{1}}{{22}}$ and $\\frac{{1}}{{21.95}}$. ") + f"So $n = {k}$."),
             ("Ялгаврыг хосмогоор нь үржүүлж, хуваагаад хуваарийг бүхэл тоонуудтай жишээрэй.", "Multiply and divide the difference by its conjugate, then compare the denominator with whole numbers."),
             [f"Abs(sqrt({L2})-{w}) > Rational(1,{k + 1})", f"Abs(sqrt({L2})-{w}) < Rational(1,{k})"], fig=fig)


@X.kind("reverse", 4, [30, 20, 50])
def _(M):
    grp = {}
    for x in range(1, M + 1):
        grp.setdefault(split(x)[1], []).append(x)
    g = {s: v for s, v in grp.items() if len(v) > 1}
    r = sum(len(v) * (len(v) - 1) // 2 for v in g.values())
    brute = sum(math.isqrt(a * b) ** 2 == a * b for a, b in itertools.combinations(range(1, M + 1), 2))
    assert r == brute
    small = sum(math.isqrt(a * b) ** 2 == a * b and a + b + 2 * math.isqrt(a * b) <= M for a, b in itertools.combinations(range(1, M + 1), 2))
    ones = len(grp[1]) * (len(grp[1]) - 1) // 2
    lst = "; ".join(f"$\\sqrt{{{s}}}$: {', '.join(t_(z) for z in v)}" for s, v in g.items() if s > 1)
    sq_ = ", ".join(t_(z) for z in g[1])
    cnts = " + ".join(str(len(v) * (len(v) - 1) // 2) for v in g.values())
    return P(f"$1 \\le a < b \\le {M}$ байх натурал тоо $a$, $b$-ээс $(a,\\ b)$ хос зохионо. $\\sqrt{{a}} + \\sqrt{{b}} = \\sqrt{{c}}$ байх натурал тоо $c$ олддог хос хэд байх вэ?", f"Pairs $(a,\\ b)$ are made of natural numbers $a$, $b$ with $1 \\le a < b \\le {M}$. For how many of these pairs is there a natural number $c$ with $\\sqrt{{a}} + \\sqrt{{b}} = \\sqrt{{c}}$?",
             n(r), [(n(r - ones), "squares-forgotten", ("Гүйцэд квадратуудаас бүрдсэн хосуудыг мартжээ. Тэдний язгуурууд бүхэл тул нийлбэр нь ч болно.", "The pairs of perfect squares were forgotten. Their roots are whole numbers, so they work too.")),
                    (n(ones), "only-squares", ("Зөвхөн гүйцэд квадратуудыг авчээ. $\\sqrt{2} + \\sqrt{8} = \\sqrt{18}$ бас болно.", "Only perfect squares were used. But $\\sqrt{2} + \\sqrt{8} = \\sqrt{18}$ works too.")),
                    (n(sum(len(v) for v in g.values())), "numbers-not-pairs", ("Хосуудыг биш, хосолж чадах тоонуудыг тоолжээ.", "The numbers that can be paired were counted, not the pairs.")),
                    (n(small), "extra-condition", (f"$c$ тоог ч ${M}$-аас хэтрэхгүй гэж үзжээ. Ийм нөхцөл өгөөгүй.".replace(f"${M}$-аас", W(M, "abl")), f"This also asks $c$ not to be greater than ${M}$. No such condition is given."))],
             (f"Квадрат зэрэгт дэвшүүлбэл $a + b + 2\\sqrt{{ab}} = c$ тул $\\sqrt{{ab}}$ рационал, өөрөөр хэлбэл $\\sqrt{{a}}$, $\\sqrt{{b}}$ ижил язгуурт байна. Гүйцэд квадратууд: {sq_}. Бусад бүлэг: {lst}. Бүлэг бүрийн хосуудыг нэмбэл ${cnts} = {r}$.", f"Squaring gives $a + b + 2\\sqrt{{ab}} = c$, so $\\sqrt{{ab}}$ is rational, which means that $\\sqrt{{a}}$ and $\\sqrt{{b}}$ are like radicals. The perfect squares: {sq_}. The other groups: {lst}. Adding the pairs in each group gives ${cnts} = {r}$."),
             ("Тоонуудыг хялбарчилсан язгуураар нь бүлэглээрэй.", "Group the numbers by the root that is left after simplifying."), [f"Eq({cnts.replace(' ', '')}, {r})", eq("sqrt(2)+sqrt(8)", "sqrt(18)")])


@X.kind("figure", 4, [(2, 6), (3, 6), (2, 5)])
def _(r, R_):
    g2 = 4 * r * R_
    gap = math.sqrt(g2)
    W_ = r + R_ + gap
    assert abs(math.hypot(gap, R_ - r) - (r + R_)) < 1e-9
    H_ = 2 * R_ + 0.6
    pts = {"a": (0, 0), "b": (W_, 0), "c": (W_, H_), "d": (0, H_), "P": (r, r), "Q": (W_ - R_, R_)}
    fig = geo_fig(pts, [seg("a", "b"), seg("b", "c"), seg("a", "d"), circle("P", r), circle("Q", R_)], show="PQ", height=180)
    ans = f"{r + R_} + {rt(g2)}"
    c = lambda v: u(v, "дм", "dm")
    return P(f"Зурагт радиус нь ${r}$ дм ба ${R_}$ дм хоёр хоолойг хайрцагт хийснийг урдаас нь үзүүлэв. $P$, $Q$ нь төвүүд. Хоёр хоолой хайрцгийн ёроолд хэвтэж, бие биедээ болон ойрх хананд шүргэнэ. Хайрцгийн дотоод өргөнийг хамгийн энгийн язгуурт хэлбэрээр бичээрэй.",
             f"The figure shows from the front two pipes of radii ${r}$ dm and ${R_}$ dm in a box. $P$ and $Q$ are their centres. Both pipes lie on the bottom of the box, and each touches the other pipe and the wall next to it. Write the inside width of the box in simplest radical form.",
             c(ans), [(c(2 * (r + R_)), "diameters-added", ("Диаметруудыг нэмжээ. Төвүүд өөр өндөрт байгаа тул хоолойнууд хэвтээ чиглэлд давхцана.", "The diameters were added. The centres are at different heights, so the pipes overlap when seen from above.")),
                      (c(rt(g2)), "halfway", ("Энэ нь төвүүдийн хэвтээ зай. Хоёр радиусыг бас нэмнэ.", "That is the horizontal distance between the centres. Add the two radii as well.")),
                      (c(f"{r + R_} + {rt((r + R_) ** 2 + (R_ - r) ** 2)}"), "hypotenuse-as-leg", ("$PQ$ хэрчмийг катет гэж үзжээ. Энэ нь гипотенуз.", "The segment $PQ$ was taken for a leg. It is the hypotenuse."))],
             (f"$PQ = {r} + {R_} = {r + R_}$ дм, төвүүдийн өндрийн ялгавар ${R_} - {r} = {R_ - r}$ дм. Хэвтээ зай $\\sqrt{{{r + R_}^2 - {R_ - r}^2}} = \\sqrt{{{g2}}} = {rt(g2)}$ дм. Өргөн нь ${r} + {rt(g2)} + {R_} = {ans}$ дм.".replace(f"{r + R_}^2", f"{r + R_}^2"), f"$PQ = {r} + {R_} = {r + R_}$ dm, and the centres differ in height by ${R_} - {r} = {R_ - r}$ dm. The horizontal distance is $\\sqrt{{{r + R_}^2 - {R_ - r}^2}} = \\sqrt{{{g2}}} = {rt(g2)}$ dm. The width is ${r} + {rt(g2)} + {R_} = {ans}$ dm."),
             ("$PQ$ нь гипотенуз болох тэгш өнцөгт гурвалжин зураарай.", "Draw the right triangle that has $PQ$ as its hypotenuse."),
             [eq(f"({r}+{R_})**2-({R_}-{r})**2", g2)], fig=fig)


PARTS = [A, B, C, D, E_, F_, G, H, X]
