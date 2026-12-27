# -*- coding: utf-8 -*-
"""Integrated Math 3 · Polynomial functions.

Skill: read a polynomial through its leading term, its zeros and their
multiplicities, and move between the standard and the factored form by
division, the remainder theorem and identities, also inside a solid, a graph
or a model.
What goes wrong: the ends are read from the constant or a middle term, a zero
is read with the wrong sign, every zero is taken for a crossing, a remainder is
taken for a quotient or left negative, the middle term of the cube formulas
gets the wrong sign, and an answer outside the real situation is kept.
Can do it: choose the form that shows what is asked, find one zero, divide, use
the structure of the expression instead of long expansion, and reject what the
situation does not allow.
"""
from itertools import permutations
from math import sqrt

import sympy as sp

from bank_kit import (WHY, F, P, Part, Q, R, W, ang, box_fig, circle, cone_fig, curve, dec, geo_fig, note, plane, poly3_fig, polygon, prism_fig, pyramid3,
                      rat, seg, table)

UNIT, PREFIX = "polynomial-functions", "im3-po"
TITLE = ("Олон гишүүнт функц", "Polynomial Functions")
BLURB = ("Үзүүрийн төлөв, давхрын тоотой язгуурууд, хуваалт, Безугийн теорем ба түүний мөрдлөгөө, адилтгалууд, олон гишүүнт загвар.",
         "End behaviour, zeros with multiplicity, division, the remainder and factor theorems, identities and polynomial models.")
MASTERY = {
    "skill": ("Олон гишүүнтийг тэргүүлэх гишүүн, язгуур, үлдэгдлээр нь уншиж, стандарт ба үржигдэхүүнд задалсан хэлбэрийн хооронд шилжинэ.",
              "Read a polynomial through its leading term, zeros and remainders, and move between standard and factored form."),
    "mistakes": [
        ("Үзүүрийн төлөвийг сул гишүүн эсвэл дунд гишүүнээс унших.", "Reading the end behaviour from the constant or a middle term."),
        ("$(x + 4)$ үржигдэхүүний язгуурыг $4$ гэж авах.", "Taking $4$ as the zero of the factor $(x + 4)$."),
        ("Язгуур бүр дээр график тэнхлэгийг огтолно гэж үзэх.", "Taking every zero for a crossing of the axis."),
        ("Үлдэгдлийн зэрэг хуваагчийнхаас бага байх ёстойг мартах.", "Forgetting that the remainder has a lower degree than the divisor."),
        ("Кубын томьёоны дунд гишүүний тэмдгийг андуурах.", "Getting the sign of the middle term wrong in the cube formulas."),
        ("Бодит нөхцөлд тохирохгүй шийдийг хариунд үлдээх.", "Keeping a solution that the situation does not allow."),
    ],
    "canDo": ("Асуултад тохирох хэлбэрийг олж, нэг язгуураар зэргийг бууруулж, бүтцийг нь ашиглан бодоод, хариугаа график, дүрс, бодит нөхцөлтэй тулгана.",
              "Find the form that answers the question, lower the degree with one zero, use the structure, and check the answer against the graph, the solid or the situation."),
}
WHY.update({"x": ("Дахин шалгаарай.", "Check again.")})

x, y, n_, h_, p_, t_ = sp.symbols("x y n h p t")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${v if isinstance(v, str) else rat(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, tuple) or (isinstance(v, str) and ("$" in v or v.isalpha())) else n(v), tag, (mn, en))


def pl(e, v=x):
    """A polynomial in standard form, highest power first."""
    e = sp.Poly(sp.expand(e), v)
    out = ""
    for (k,), c in e.terms():
        c = Q(c)
        if c == 0:
            continue
        a = abs(c)
        body = ("" if a == 1 and k else rat(a)) + ("" if k == 0 else str(v) if k == 1 else f"{v}^{k}" if k < 10 else f"{v}^{{{k}}}")
        out += (("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")) + body
    return out or "0"


def fc(a, zs, v="x"):
    """a(x - r)^k ... from [(r, k), ...]."""
    a = Q(a)
    s = "" if a == 1 else "-" if a == -1 else rat(a)
    for r, k in zs:
        s += (v if r == 0 else f"({v} {'-' if r > 0 else '+'} {rat(abs(Q(r)))})") + (f"^{k}" if k > 1 else "")
    return s


def fx(a, zs):
    e = sp.Integer(1) * Q(a)
    for r, k in zs:
        e *= (x - r) ** k
    return e


def fn(e, v=x):
    return sp.lambdify(v, e)


def same(a, b):
    assert sp.expand(a - b) == 0, (a, b)


def turns(e, lo, hi, v=x, m=4000):
    """How often the values turn between lo and hi, by sampling."""
    f = fn(e, v)
    s = [f(lo + (hi - lo) * i / m) for i in range(m + 1)]
    d = [b > a for a, b in zip(s, s[1:])]
    return sum(1 for a, b in zip(d, d[1:]) if a != b)


SAN = ("Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр бичээрэй.", "Answer with one of the three: “always”, “sometimes”, “never”.")
AL, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Зэрэг ба үзүүрийн төлөв", "Degree and end behaviour"),
         ("Координатын эхээс хол зөвхөн тэргүүлэх гишүүн шийднэ.", "Far from the origin only the leading term decides."),
         ("Олон гишүүнтийн үзүүрийн төлөвийг зэрэг ба тэргүүлэх коэффициентээс уншина.", "Read the end behaviour of a polynomial from its degree and leading coefficient."),
         ("Тэргүүлэх гишүүнийг олоод зэрэг нь тэгш үү, сондгой юу, коэффициент нь эерэг үү, сөрөг үү гэдгийг харна.", "Find the leading term. See whether its power is even or odd and whether its coefficient is positive or negative."))


@A.kind("figure", 1, [("x**4/4 - 2*x**2 + 1", 4, 2), ("-x**3/3 + 3*x", 3, 1), ("-x**4/4 + 2*x**2 - 1", 4, 0)])
def _(e, d, c):
    e = sp.sympify(e)
    assert sum(1 for r in sp.Poly(e - 10**6, x).nroots(n=20) if abs(sp.im(r)) < 1e-9) == c
    vis = sum(1 for r in sp.Poly(e, x).nroots(n=20) if abs(sp.im(r)) < 1e-9)
    ends = {2: ("Хоёр үзүүр хоёулаа дээшилнэ. Тиймээс маш өндөр хэвтээ шулууныг график зүүн, баруун талдаа нэг нэг удаа огтолно", "Both ends go up, so the graph meets a very high horizontal line once on the left and once on the right"),
            1: ("Зүүн үзүүр дээшилж, баруун үзүүр доошилно. Тиймээс маш өндөр хэвтээ шулууныг график зөвхөн зүүн талдаа нэг удаа огтолно", "The left end goes up and the right end goes down, so the graph meets a very high horizontal line only once, on the left"),
            0: ("Хоёр үзүүр хоёулаа доошилно. Тиймээс график маш өндөр хэвтээ шулуунд хүрэхгүй", "Both ends go down, so the graph never reaches a very high horizontal line")}[c]
    return P(f"Зурагт ${d}$ зэргийн $y = f(x)$ олон гишүүнтийн график өгчээ. Бүх эргэлтийн цэг нь зурагт харагдаж байна. $f(x) = 1\\,000\\,000$ тэгшитгэл хэдэн бодит шийдтэй вэ?",
             f"The figure shows the graph of a polynomial $y = f(x)$ of degree ${d}$. All its turning points can be seen. How many real solutions does the equation $f(x) = 1\\,000\\,000$ have?",
             n(c), [w(vis, "zeros-for-solutions", "Энэ бол $f(x) = 0$ тэгшитгэлийн шийдийн тоо.", "That is the number of solutions of $f(x) = 0$."),
                    w(d + 1, "degree-for-count", f"Зэрэг нь ${d}$ тул шийд {W(d, 'abl')} олон байж болохгүй. Үзүүрүүдийг хараарай.", f"The degree is ${d}$, so there cannot be more than ${d}$ solutions. Look at the ends."),
                    w(2 if c != 2 else 1, "one-end", "Хоёр үзүүр тус бүр аль зүгт явахыг шалгаарай.", "Check where each of the two ends goes."), w(1 if c == 0 else 0, "one-end", "График зургийн хүрээнээс гадна үргэлжилнэ. Үзүүр бүр аль зүгт явахыг хараарай.", "The graph goes on beyond the picture. See where each end goes.")],
             (f"Зурагт байгаа эргэлтийн цэгүүд $1\\,000\\,000$-аас хамаагүй доор. {ends[0]}. Шийдийн тоо ${c}$.", f"The turning points in the picture are far below $1\\,000\\,000$. {ends[1]}. The number of solutions is ${c}$."),
             ("$y = 1\\,000\\,000$ хэвтээ шулууныг төсөөлөөрэй. Түүнд зөвхөн графикийн үзүүр хүрч чадна.", "Imagine the horizontal line $y = 1\\,000\\,000$. Only the ends of the graph can reach it."),
             [f"Eq(len(real_roots(Poly({e} - 10**6, x))), {c})"], fig=plane(x=(-4, 4), y=(-6, 6), paths=curve(fn(e), (-4, 4), (-6, 6))))


@A.kind("figure", 2, [([(2, 1), (-1, 3), (Q(1, 2), -1)],), ([(2, -2), (-1, -2), (Q(-1, 2), 2)],), ([(-3, 1), (Q(1, 2), 2), (2, -4)],)])
def _(L):
    a = sp.prod([Q(m) for m, b in L])
    e = sp.expand(sp.prod([Q(m) * x + b for m, b in L]))
    assert sp.LC(e, x) == a
    s = [rat(m) if m > 0 else f"({rat(m)})" for m, b in L]
    return P("Зурагт $a$, $b$, $c$ гурван шулууныг өгчээ. Тэдгээрийн тэгшитгэлийн баруун талууд болох гурван илэрхийллийг хооронд нь үржүүлж $f(x)$ олон гишүүнтийг гаргав. $f(x)$-ийн тэргүүлэх коэффициентийг олоорой.",
             "The figure shows three lines $a$, $b$ and $c$. The three expressions on the right sides of their equations are multiplied to give the polynomial $f(x)$. Find the leading coefficient of $f(x)$.",
             n(a), [w(sum(Q(m) for m, b in L), "added", "Налалтуудыг нэмжээ. $x^3$ нь гурван шугаман гишүүний үржвэрээс гарна.", "The slopes have been added. $x^3$ comes from the product of the three linear terms."),
                    w(sp.prod([b for m, b in L]), "constant-for-leading", "Энэ бол сул гишүүн: шулуунууд $y$ тэнхлэгийг огтлох утгуудын үржвэр.", "That is the constant term, the product of the $y$-intercepts."),
                    w(-a, "sign", "Доошилж буй шулуун бүрийн налалт сөрөг. Сөрөг үржигдэхүүний тоог тоолоорой.", "Every falling line has a negative slope. Count the negative factors.")],
             (f"Шулуунуудын налалт ${rat(L[0][0])}$, ${rat(L[1][0])}$, ${rat(L[2][0])}$. $x^3$-ийн коэффициент зөвхөн $x$-тэй гишүүдийн үржвэрээс гарах тул ${' \\cdot '.join(s)} = {rat(a)}$.",
              f"The slopes of the lines are ${rat(L[0][0])}$, ${rat(L[1][0])}$ and ${rat(L[2][0])}$. The coefficient of $x^3$ comes only from the product of the terms with $x$: ${' \\cdot '.join(s)} = {rat(a)}$."),
             ("Гурван хаалтыг үржүүлэхэд $x^3$ ямар гишүүдээс гарах вэ?", "When three brackets are multiplied, from which terms does $x^3$ come?"),
             [f"Eq(Poly({e}, x).LC(), {sp.sstr(a)})"], fig=plane(lines=[(m, b, l) for (m, b), l in zip(L, "abc")]))


@A.kind("stripped-drill", 2, [(3, 10), (4, 10), (5, 12)])
def _(q, N):
    def opp(m):
        e = sp.Poly(4 * x**m - x**q, x)
        return e.degree() % 2 == 1
    c = [m for m in range(1, N + 1) if opp(m)]
    f = lambda v: 4 * v**m - v**q
    for m in range(1, N + 1):
        assert (f(-10**6) * f(10**6) < 0) == (m in c)
    small = [m for m in c if m <= q]
    sm = f"$1 \\le n \\le {q}$"
    first = (f"{sm} бол тэргүүлэх гишүүний зэрэг ${q}$", f"If {sm}, the leading term has degree ${q}$")
    first = (first[0] + (", сондгой тоо тул бүгд тохирно" if small else ", тэгш тоо тул нэг ч тохирохгүй"), first[1] + (", an odd number, so all of these fit" if small else ", an even number, so none of these fits"))
    big = ",\\ ".join(str(m) for m in c if m > q)
    return P(f"$n$ нь $1$-ээс ${N}$ хүртэлх натурал тоо. $y = 4x^n - x^{q}$ функцийн графикийн хоёр үзүүр эсрэг зүг рүү (нэг нь дээш, нөгөө нь доош) явах хэдэн $n$ байх вэ?",
             f"$n$ is a natural number from $1$ to ${N}$. For how many $n$ do the two ends of the graph of $y = 4x^n - x^{q}$ go in opposite directions, one up and the other down?",
             n(len(c)), [w(N - len(c), "opposite-count", "Энэ бол хоёр үзүүр нэг зүг рүү явах $n$-ийн тоо.", "That is the number of $n$ for which both ends go the same way."),
                         w(sum(1 for m in range(1, N + 1) if m % 2), "odd-n-only", f"Энэ бол сондгой $n$-ийн тоо. $n$ нь ${q}$-аас бага үед $4x^n$ тэргүүлэх гишүүн биш.", f"That is the number of odd $n$. When $n$ is less than ${q}$, $4x^n$ is not the leading term."),
                         w(N, "all", "Зэрэг нь тэгш гарах тохиолдлыг хасаагүй байна.", "The cases with an even degree have not been taken out.")],
             (f"{first[0]}. $n > {q}$ бол тэргүүлэх гишүүн $4x^n$. Түүний зэрэг сондгой байх ёстой: $n = {big}$. Нийт ${len(c)}$.", f"{first[1]}. If $n > {q}$, the leading term is $4x^n$ and its degree must be odd: $n = {big}$. That makes ${len(c)}$ in all."),
             (f"$n < {q}$, $n = {q}$, $n > {q}$ гурван тохиолдолд тэргүүлэх гишүүнийг олоорой.", f"Find the leading term in the three cases $n < {q}$, $n = {q}$ and $n > {q}$."),
             [f"Eq({len(small)} + {len(c) - len(small)}, {len(c)})", *[f"Eq(Mod(degree(4*x**{m} - x**{q}, x), 2), {int(m in c)})" for m in range(1, N + 1)]])


@A.kind("figure", 2, [("-(x**2-4)*(x**2-64)/150", 4, -1, 2), ("(x+7)*(x+2)*(x-3)*(x**2+4)/900", 5, 1, 1), ("(x**2-64)*x*(x**2-9)/600", 5, 1, 2)])
def _(e, d, s, c):
    e = sp.sympify(e)
    po = sp.Poly(sp.expand(e), x)
    assert po.degree() == d and po.LC() * s > 0
    f = fn(e)
    zs = [r for r in sp.real_roots(po)]
    assert sum(1 for r in zs if abs(r) > 5) == c and max(abs(f(-5)), abs(f(5))) <= 6
    vis = len(zs) - c
    L, Rr = f(-5) > 0, f(5) > 0
    wantL = (s > 0) == (d % 2 == 0)
    assert int(L != wantL) + int(Rr != (s > 0)) == c
    up = lambda b: ("дээшилнэ", "goes up") if b else ("доошилно", "goes down")
    ab = lambda b: ("дээд талд", "above") if b else ("доод талд", "below")
    return P(f"$f(x)$ олон гишүүнтийн зэрэг ${d}$, тэргүүлэх коэффициент нь {'эерэг' if s > 0 else 'сөрөг'}. Зурагт графикийн зөвхөн $-5 \\le x \\le 5$ хэсгийг харуулав. Зурагт харагдахгүй хэсэгт график $x$ тэнхлэгийг хамгийн багадаа хэдэн удаа огтлох вэ?",
             f"The polynomial $f(x)$ has degree ${d}$ and a {'positive' if s > 0 else 'negative'} leading coefficient. The figure shows only the part of its graph with $-5 \\le x \\le 5$. At least how many times does the graph cross the $x$-axis outside this part?",
             n(c), [w(0, "window-is-all", "Зурагт харагдах хэсгийг бүтэн график гэж үзжээ. Захын хэсэг үзүүрийн төлөвтэй таарах эсэхийг шалгаарай.", "This takes the part in the figure for the whole graph. Check whether its edges fit the end behaviour."),
                    w(vis, "visible-count", "Энэ бол зурагт харагдаж байгаа огтлолцлын тоо.", "That is the number of crossings that can be seen."),
                    w(d, "degree-for-count", "Зэрэг нь дээд хязгаар. Энд хамгийн бага тоог асуусан.", "The degree is an upper limit. The question asks for the least number."), w(3 - c, "one-end", "Зүүн, баруун захыг тус тусад нь шалгаарай.", "Check the left and the right edge separately.")],
             (f"Зэрэг ба тэмдгээс харвал зүүн үзүүр {up(wantL)[0]}, баруун үзүүр {up(s > 0)[0]}. Гэтэл график $x = -5$ үед тэнхлэгийн {ab(L)[0]}, $x = 5$ үед {ab(Rr)[0]} байна. Үзүүртэйгээ таарахгүй зах бүрийн цаана дор хаяж нэг огтлолцол байх ёстой. Ийм зах ${c}$ байна.",
              f"By the degree and the sign the left end {up(wantL)[1]} and the right end {up(s > 0)[1]}. But at $x = -5$ the graph is {ab(L)[1]} the axis and at $x = 5$ it is {ab(Rr)[1]}. Beyond every edge that does not fit its end there must be at least one crossing. {'There is $1$ such edge' if c == 1 else f'There are ${c}$ such edges'}."),
             ("Хоёр үзүүр эцэстээ аль зүгт явах ёстойг эхэлж бичээрэй.", "First write down where the two ends must finally go."),
             [f"Eq(count_roots(Poly({e}, x)) - count_roots(Poly({e}, x), -5, 5), {c})"], fig=plane(x=(-6, 6), y=(-6, 6), paths=curve(f, (-5, 5), (-6, 6)), verticals=[dict(x=-5, dashed=True), dict(x=5, dashed=True)]))


@A.kind("compare", 2, [("x**5+9*x**4", "5*x**4-100*x**3", "-2*x**3+7"), ("3*x**2-50", "-x**4+8*x", "x**3+10*x**2"), ("100*x**4+x", "-x**5+3", "7*x**3+2*x")])
def _(*E_):
    E_ = [sp.sympify(e) for e in E_]
    nm = "PQR"
    order = lambda v: "$" + " < ".join(c for _, c in sorted((e.subs(x, v), c) for e, c in zip(E_, nm))) + "$"
    a = order(-10**6)
    assert a == order(-10**9)
    ld = [pl(sp.LT(sp.expand(e), x)) for e in E_]
    sgn = [e.subs(x, -10**6) > 0 for e in E_]
    srt = [c for _, c in sorted((e.subs(x, -10**6), c) for e, c in zip(E_, nm))]
    lead = {c: l for c, l in zip(nm, ld)}
    pos = [c for c, s in zip(nm, sgn) if s]
    neg = [c for c, s in zip(nm, sgn) if not s]
    mn = f"{', '.join('$'+c+'$' for c in pos)} эерэг, {', '.join('$'+c+'$' for c in neg)} сөрөг"
    en = f"{' and '.join('$'+c+'$' for c in pos)} {'are' if len(pos) > 1 else 'is'} positive, {' and '.join('$'+c+'$' for c in neg)} {'are' if len(neg) > 1 else 'is'} negative"
    byc = "$" + " < ".join(c for _, c in sorted((sp.LC(sp.expand(e), x), c) for e, c in zip(E_, nm))) + "$"
    return P(f"$P = {pl(E_[0])}$, $Q = {pl(E_[1])}$, $R = {pl(E_[2])}$ гэе. $x$ нь сөрөг, абсолют утга нь маш их тоо бол $P$, $Q$, $R$-ийг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй.",
             f"Let $P = {pl(E_[0])}$, $Q = {pl(E_[1])}$ and $R = {pl(E_[2])}$. $x$ is a negative number with a very large absolute value. Write $P$, $Q$ and $R$ from the least to the greatest, with $<$ between them.",
             a, [w(order(10**6), "positive-x", "Энэ дараалал $x$ маш их эерэг тоо үед гарна. Сөрөг тооны сондгой зэрэг сөрөг.", "This is the order for very large positive $x$. An odd power of a negative number is negative."),
                 w("$" + " < ".join(reversed(srt)) + "$", "reversed", "Дарааллыг ихээс нь бага руу бичжээ.", "This goes from the greatest to the least."),
                 w(byc, "by-coefficient", "Тэргүүлэх коэффициентүүдийг л жиших нь хангалтгүй. Зэрэг, тэмдэг хоёуланг харна.", "Comparing the leading coefficients is not enough. Look at the degree and the sign."),
                 w("$" + " < ".join([srt[1], srt[0], srt[2]]) + "$", "sign", *(("Сөрөг хоёр тооноос абсолют утга нь их нь бага байна.", "Of two negative numbers the one with the greater absolute value is the smaller.") if len(neg) > 1 else ("Гишүүн бүрийн тэмдгийг сөрөг $x$ үед шалгаарай.", "Check the sign of each leading term for negative $x$."))), w("$" + " < ".join([srt[0], srt[2], srt[1]]) + "$", "degree", "Хамгийн их зэрэгтэй гишүүний абсолют утга хамгийн их болно.", "The term with the highest power has the greatest absolute value.")],
             (f"Тэргүүлэх гишүүд нь ${ld[0]}$, ${ld[1]}$, ${ld[2]}$. Сөрөг $x$ үед {mn}. Зэрэг их байх тусам абсолют утга их. Иймд {a}.", f"The leading terms are ${ld[0]}$, ${ld[1]}$ and ${ld[2]}$. For negative $x$, {en}. The higher the degree, the greater the absolute value. So {a}."),
             ("Гурвуулангийнх нь тэргүүлэх гишүүн сөрөг $x$ үед ямар тэмдэгтэй вэ?", "What sign does each leading term have when $x$ is negative?"),
             [f"({E_['PQR'.index(srt[i])]}).subs(x, -10**6) < ({E_['PQR'.index(srt[i + 1])]}).subs(x, -10**6)" for i in (0, 1)])


@A.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    mn, en, a, wm, we = [
        ("Хэрэв $f(x)$ сондгой зэргийн олон гишүүнт бол $y = f(x) \\cdot f(-x)$ функцийн графикийн хоёр үзүүр доошилно.", "If $f(x)$ is a polynomial of odd degree, then both ends of the graph of $y = f(x) \\cdot f(-x)$ go down.", AL,
         "$f(x)$-ийн тэргүүлэх гишүүн $ax^n$, $n$ сондгой бол $f(-x)$-ийнх $-ax^n$. Үржвэрийн тэргүүлэх гишүүн $-a^2x^{2n}$: зэрэг тэгш, коэффициент сөрөг. Тиймээс хоёр үзүүр ямагт доошилно.",
         "If the leading term of $f(x)$ is $ax^n$ with $n$ odd, that of $f(-x)$ is $-ax^n$. The product has the leading term $-a^2x^{2n}$: an even degree and a negative coefficient. So both ends always go down."),
        ("Хэрэв $f(x)$ нь $4$ зэргийн олон гишүүнт бол $y = f(x) + f(-x)$ функцийн графикийн хоёр үзүүр доошилно.", "If $f(x)$ is a polynomial of degree $4$, then both ends of the graph of $y = f(x) + f(-x)$ go down.", SO,
         "$f(x)$-ийн тэргүүлэх гишүүн $ax^4$ бол $f(-x)$-ийнх мөн $ax^4$, нийлбэрийнх $2ax^4$. $a < 0$ үед хоёр үзүүр доошилж, $a > 0$ үед дээшилнэ.",
         "If the leading term of $f(x)$ is $ax^4$, that of $f(-x)$ is $ax^4$ too, and the sum has $2ax^4$. Both ends go down when $a < 0$ and up when $a > 0$."),
        ("Хэрэв $f(x)$ нь тэгш зэргийн олон гишүүнт бөгөөд зэрэг нь $0$ биш бол $y = f(x) \\cdot f(-x)$ функцийн графикийн хоёр үзүүр доошилно.", "If $f(x)$ is a polynomial of even degree, and the degree is not $0$, then both ends of the graph of $y = f(x) \\cdot f(-x)$ go down.", NE,
         "$f(x)$-ийн тэргүүлэх гишүүн $ax^n$, $n$ тэгш бол $f(-x)$-ийнх мөн $ax^n$. Үржвэрийн тэргүүлэх гишүүн $a^2x^{2n}$, коэффициент нь эерэг. Хоёр үзүүр ямагт дээшилнэ.",
         "If the leading term of $f(x)$ is $ax^n$ with $n$ even, that of $f(-x)$ is $ax^n$ too. The product has the leading term $a^2x^{2n}$ with a positive coefficient. Both ends always go up.")][i]
    fb = {AL: ("Үүнийг няцаах нэг жишээ олж болох эсэхийг шалгаарай.", "Check whether one example against it can be found."), SO: ("$a$ эерэг, сөрөг хоёр тохиолдлыг хоёуланг нь шалгаарай.", "Check both cases, $a$ positive and $a$ negative."), NE: ("Энэ өгүүлбэр үнэн байх нэг жишээ хайгаарай.", "Look for one example for which the sentence is true.")}
    fb[SO] = ("Тэргүүлэх гишүүнийг $ax^n$ гэж аваад тэмдэг нь $a$-аас хамаарах эсэхийг хараарай.", "Take the leading term $ax^n$ and see whether the sign depends on $a$.")
    # by trial
    tr = []
    for a_ in (2, -3):
        g = {0: a_ * x**3 + x - 1, 1: a_ * x**4 + x**3, 2: a_ * x**2 + 5 * x}[i]
        z = g * g.subs(x, -x) if i != 1 else g + g.subs(x, -x)
        tr.append(z.subs(x, 10**5) < 0 and z.subs(x, -10**5) < 0)
    assert a == (AL if all(tr) else SO if any(tr) else NE)
    opts = [v for v in (AL, SO, NE) if v != a]
    return P(f"Дараах өгүүлбэр хэр олонтаа үнэн бэ? «{mn}» {SAN[0]}", f"How often is this sentence true? “{en}” {SAN[1]}", a,
             [*[(v, "a-s-n", fb[v]) for v in opts], (("зөвхөн $a = 1$ үед", "only when $a = 1$"), "one-case", ("Тэргүүлэх коэффициентийн тэмдэг л чухал, хэмжээ нь биш.", "Only the sign of the leading coefficient matters, not its size.") if i == 1 else ("Үржвэрийн тэргүүлэх коэффициентэд $a^2$ орно. Тиймээс тэмдэг нь $a$-аас хамаарахгүй.", "The leading coefficient of the product contains $a^2$, so its sign does not depend on $a$."))],
             (wm, we), ("$f(-x)$-ийн тэргүүлэх гишүүнийг $f(x)$-ийнхтэй жишээрэй.", "Compare the leading term of $f(-x)$ with that of $f(x)$."), None)


@A.kind("reverse", 3, [(5,), (9,), (7,)])
def _(d):
    m = (d + 1) // 2
    g = 2 * x**m - x + 3
    assert sp.degree(sp.expand(g * g.subs(x, x + 1) - g**2), x) == d
    return P(f"$P(x) \\cdot P(x + 1) - (P(x))^2$ илэрхийллийг стандарт хэлбэрт оруулахад ${d}$ зэргийн олон гишүүнт гарав. $P(x)$ олон гишүүнтийн зэргийг олоорой.",
             f"When $P(x) \\cdot P(x + 1) - (P(x))^2$ is written in standard form, it is a polynomial of degree ${d}$. Find the degree of the polynomial $P(x)$.",
             n(m), [w(d, "same-degree", f"Энэ бол бүх илэрхийллийн зэрэг. $P(x)$-ийг өөрөөр нь үржүүлэхэд зэрэг нэмэгдэнэ.", "That is the degree of the whole expression. Multiplying two polynomials adds their degrees."),
                    w(m - 1, "difference-degree", "Энэ бол $P(x + 1) - P(x)$ ялгаврын зэрэг.", "That is the degree of the difference $P(x + 1) - P(x)$."),
                    w(Q(d, 2), "no-cancelling", "Тэргүүлэх гишүүд хоорондоо хасагдана. Зэргийг шууд хагаслахад бүхэл тоо гарахгүй нь үүнийг илтгэнэ.", "The leading terms cancel. That half of the degree is not a whole number shows it."), w(d + 1, "doubled", f"Энэ бол $(P(x))^2$-ийн зэрэг.", "That is the degree of $(P(x))^2$.")],
             (f"$P(x)$-ийг хаалтын өмнө гаргавал $P(x) \\cdot (P(x + 1) - P(x))$. $P(x)$-ийн зэрэг $n$ бол ялгаварт $x^n$ хасагдаж, зэрэг нь $n - 1$ болно. $n + (n - 1) = {d}$ тул $n = {m}$.",
              f"Take out $P(x)$: $P(x) \\cdot (P(x + 1) - P(x))$. If $P(x)$ has degree $n$, the terms with $x^n$ cancel in the difference and its degree is $n - 1$. From $n + (n - 1) = {d}$ we get $n = {m}$."),
             ("$P(x)$-ийг хаалтын өмнө гаргаарай. Хаалтан доторх ялгаврын зэрэг хэд вэ?", "Take out the factor $P(x)$. What is the degree of the difference in the bracket?"), [f"Eq({m} + {m} - 1, {d})", f"Eq(degree(expand((2*x**{m} - x + 3)*((2*(x+1)**{m} - x + 2) - (2*x**{m} - x + 3))), x), {d})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Язгуур, давхрын тоо, график", "Zeros, multiplicity and the graph"),
         ("Сондгой давхрын тоотой язгуур дээр график тэнхлэгийг огтолно, тэгш бол шүргэнэ.", "At a zero of odd multiplicity the graph crosses the axis, at one of even multiplicity it touches it."),
         ("Үржигдэхүүнээс язгуур, давхрын тоог уншиж графиктай холбоно.", "Read zeros and multiplicities from the factors and match them with the graph."),
         ("Язгуур бүрийн бүх үржигдэхүүнийг нэг дор цуглуулж, илтгэгчийг нь олно.", "Collect all the factors that belong to one zero and find the exponent."))


@B.kind("direct", 1, [("(x^2 - 4)^2(x + 2)(x^2 - 9)x^2", "(x**2-4)**2*(x+2)*(x**2-9)*x**2", (2, 3)), ("(x^2 - 1)(x - 1)(x^2 + 4)(x - 5)^3", "(x**2-1)*(x-1)*(x**2+4)*(x-5)**3", (3, 0)), ("x^3(x^2 - 16)(x + 4)^2(x^2 - 4x + 4)", "x**3*(x**2-16)*(x+4)**2*(x**2-4*x+4)", (2, 2))])
def _(tex, e, naive):
    rs = {r: k for r, k in sp.roots(sp.sympify(e), x).items() if r.is_real}
    c, t = sum(k % 2 for k in rs.values()), sum(1 - k % 2 for k in rs.values())
    lst = ",\\ ".join(f"{r}" for r in sorted(rs))
    ms = ",\\ ".join(str(rs[r]) for r in sorted(rs))
    pr = lambda a, b: f"$({a},\\ {b})$"
    return P(f"$f(x) = {tex}$ функцийн график $x$ тэнхлэгийг $a$ цэгт огтолж, $b$ цэгт зөвхөн шүргэдэг. $(a,\\ b)$ хосыг олоорой.",
             f"The graph of $f(x) = {tex}$ crosses the $x$-axis at $a$ points and only touches it at $b$ points. Find the pair $(a,\\ b)$.",
             pr(c, t), [w(pr(*naive), "factor-by-factor", "Нэг язгуур хэд хэдэн үржигдэхүүнээс гарч болно. Бүгдийг нь нийлүүлж давхрын тоог олоорой.", "One zero can come from several factors. Put them together before you find the multiplicity."),
                         w(pr(c + t, 0), "all-cross", "Язгуур бүр дээр огтолно гэж үзжээ. Тэгш давхрын тоотой язгуур дээр график шүргэнэ.", "This takes every zero for a crossing. At a zero of even multiplicity the graph touches."),
                         w(pr(c + 1, t), "extra-zero", "Нэг илүү язгуур тоолжээ. Ялгаатай язгууруудыг жагсаагаарай.", "One zero too many has been counted. List the different zeros."), w(pr(c, t + 1), "extra-zero", "Нэг илүү язгуур тоолжээ. Ялгаатай язгууруудыг жагсаагаарай.", "One zero too many has been counted. List the different zeros.")],
             (f"Бүрэн задалж, ижил үржигдэхүүнүүдийг нийлүүлнэ. Бодит язгуурууд ${lst}$, давхрын тоо нь харгалзан ${ms}$. Сондгой нь ${c}$, тэгш нь ${t}$. Хариу ${pr(c, t)[1:-1]}$.",
              f"Factor completely and put equal factors together. The real zeros are ${lst}$ with multiplicities ${ms}$ in the same order. ${c}$ of them are odd and ${t}$ even. The pair is ${pr(c, t)[1:-1]}$."),
             ("Квадратын ялгавар бүрийг цааш задлаарай.", "Factor every difference of squares further."),
             [f"Eq({' + '.join(str(rs[r]) for r in rs)} , {sum(rs.values())})", *[f"Eq(({e}).subs(x, {r}), 0)" for r in rs]])


@B.kind("figure", 2, [((-5, 0, 2), Q(1, 6)), ((-2, 3, 5), Q(1, 6)), ((-6, -2, -1), Q(1, 6))])
def _(z, a):
    s = sum(z)
    m = Q(-s, 3)
    e = sp.expand(sp.prod([x - m - r for r in z]))
    assert sp.Poly(e, x).coeff_monomial(x**2) == 0
    right = m > 0
    m = abs(m)
    new = [r + (m if right else -m) for r in z]
    f = fn(a * sp.prod([x - r for r in z]))
    d = ("баруун", "right") if right else ("зүүн", "left")
    sm = " + ".join(str(r) if r >= 0 else f"({r})" for r in z)
    return P(f"Зурагт куб олон гишүүнтийн график өгчээ. График $x$ тэнхлэгийг бүхэл тоон цэгүүдэд огтолно. Графикийг {d[0]} тийш зөөхөд тэгшитгэлийн стандарт хэлбэрт $x^2$-тай гишүүн үлдсэнгүй. Хэдэн нэгж зөөсөн бэ?",
             f"The figure shows the graph of a cubic polynomial. It crosses the $x$-axis at whole numbers. The graph was moved to the {d[1]}, and then the standard form of its equation had no term with $x^2$. By how many units was it moved?",
             n(m), [w(abs(s), "sum-not-shared", "Зөөхөд гурван язгуур бүгд өөрчлөгдөнө. Нийлбэр нь зөөлтөөс гурав дахин их өөрчлөгдөнө.", "The move changes all three zeros, so their sum changes by three times the move."),
                    w(abs(Q(z[0] + z[2], 2)), "outer-zeros", "Зөвхөн захын хоёр язгуурыг тэгш хэмтэй болгожээ. Дунд язгуур мөн нөлөөлнө.", "This makes only the two outer zeros symmetric. The middle zero counts too."),
                    w(abs(z[1]) if z[1] else abs(z[0]), "one-zero", "Нэг язгуурыг координатын эхэд авчрах нь хангалтгүй. Гурван язгуурын нийлбэрийг хараарай.", "Moving one zero to the origin is not enough. Look at the sum of the three zeros.")],
             (f"$(x - r)(x - s)(x - t)$ үржвэрт $x^2$-ын коэффициент $-(r + s + t)$ байна. Одоо язгуурын нийлбэр ${sm} = {s}$. $u$ нэгж зөөвөл нийлбэр $3u$-аар өөрчлөгдөх тул $3u = {abs(s)}$, $u = {m}$. Шинэ язгуурууд ${new[0]},\\ {new[1]},\\ {new[2]}$, нийлбэр нь $0$.",
              f"In the product $(x - r)(x - s)(x - t)$ the coefficient of $x^2$ is $-(r + s + t)$. Now the zeros add to ${sm} = {s}$. A move of $u$ units changes the sum by $3u$, so $3u = {abs(s)}$ and $u = {m}$. The new zeros are ${new[0]},\\ {new[1]},\\ {new[2]}$, with sum $0$."),
             ("Гурван хаалтыг үржүүлэхэд $x^2$ хэрхэн гарах вэ?", "How does $x^2$ arise when the three brackets are multiplied?"),
             [f"Eq({'+'.join(f'({v})' for v in new)}, 0)", f"Eq(Poly((x-({new[0]}))*(x-({new[1]}))*(x-({new[2]})), x).coeff_monomial(x**2), 0)"], fig=plane(x=(-8, 8), y=(-6, 6), paths=curve(f, (-8, 8), (-6, 6))))


@B.kind("open", 2, [(7, 2, 1), (6, 1, 2), (10, 1, 2)])
def _(N, ev, od):
    rng = range(1, N + 1)
    T = [t for t in ((a, b, c) for a in rng for b in rng for c in rng) if sum(t) == N and [v % 2 for v in t] == [0] * ev + [1] * od]
    c = len(T)
    lst = ",\\ $ $".join(f"({a},\\ {b},\\ {d})" for a, b, d in T)
    al = sum(1 for a in rng for b in rng for d in rng if a + b + d == N)
    un = len({(tuple(sorted(t[:ev])), tuple(sorted(t[ev:]))) for t in T})
    mn = "$-3$ ба $1$ дээр $x$ тэнхлэгийг шүргэж, $4$ дээр огтолно" if ev == 2 else "$-3$ дээр $x$ тэнхлэгийг шүргэж, $1$ ба $4$ дээр огтолно"
    en = "touches the $x$-axis at $-3$ and at $1$ and crosses it at $4$" if ev == 2 else "touches the $x$-axis at $-3$ and crosses it at $1$ and at $4$"
    assert al != c
    return P(f"$f(x) = (x + 3)^p(x - 1)^q(x - 4)^r$ олон гишүүнтийн зэрэг ${N}$. Энд $p$, $q$, $r$ нь натурал тоо. График {mn}. Ийм $(p,\\ q,\\ r)$ гурвал хэд байх вэ?",
             f"The polynomial $f(x) = (x + 3)^p(x - 1)^q(x - 4)^r$ has degree ${N}$, where $p$, $q$ and $r$ are natural numbers. Its graph {en}. How many such triples $(p,\\ q,\\ r)$ are there?",
             n(c), [w(al, "ignores-parity", f"Нийлбэр нь ${N}$ байх бүх гурвалыг тоолжээ. Шүргэх язгуурын илтгэгч тэгш, огтлохынх сондгой байх ёстой.", f"This counts all the triples with sum ${N}$. The exponent must be even where the graph touches and odd where it crosses."),
                    w(un, "order-ignored", "Ижил тоонуудыг өөр язгуурт оноовол өөр олон гишүүнт гарна.", "The same numbers given to other zeros make another polynomial."),
                    w(c + 1, "miscount", "Жагсаалтыг дахин шалгаарай: нэг илүү байна.", "Check the list again: there is one too many."), w(c - 1, "miscount", "Нэг гурвал орхигджээ.", "One triple is missing."), w(1, "one-example", "Нэг жишээ олоод зогсчээ.", "This stops at one example.")],
             (f"Шүргэх язгуурын илтгэгч тэгш, огтлохынх сондгой. Нийлбэр нь ${N}$ байх гурвалууд: ${lst}$. Нийт ${c}$.", f"The exponent is even where the graph touches and odd where it crosses. The triples with sum ${N}$ are ${lst}$, ${c}$ in all."),
             ("Илтгэгч бүр тэгш үү, сондгой юу? Хамгийн бага боломжит утгуудаас эхлээрэй.", "Is each exponent even or odd? Start from the least possible values."),
             [f"Eq({'+'.join('1' for _ in T)}, {c})", *[f"Eq({a}+{b}+{d}, {N})" for a, b, d in T]])


def axis_fig(f, let, dx, cross):
    """A graph over a bare x-axis whose points are lettered above it."""
    pts, objs = {}, []
    for j, path in enumerate(curve(f, (0, 10), (-3, 3))):
        ids = [f"p{j}_{i}" for i in range(len(path))]
        pts |= dict(zip(ids, [tuple(q) for q in path]))
        objs.append(polygon(*ids, *ids[-2:0:-1], color="accent"))
    pts |= {"l": (0, 0), "r": (10, 0)}
    objs.append(seg("l", "r"))
    for i, c in enumerate(let):
        pts |= {f"T{c}": (i + 1, .13), f"U{c}": (i + 1, -.13), f"N{c}": (i + 1 + (dx if i + 1 == cross else 0), .55)}
        objs += [seg(f"T{c}", f"U{c}"), note(f"N{c}", c)]
    return geo_fig(pts, objs, height=190)


@B.kind("figure", 2, [(1, -1, 3, 1, 3, Q(1, 4)), (1, -2, 6, 2, 3, Q(1, 12)), (-1, 5, 2, 1, 7, Q(1, 1))])
def _(sg_, tz, cz, u, at_, sc):
    """touch at tz, cross at cz; one square = u units; the touch point sits at square at_."""
    X = lambda v: at_ + Q(v - tz, u)
    o = X(0)
    f = lambda s: float(sg_ * sc) * ((s - at_) * u) ** 2 * ((s - at_) * u + tz - cz)
    assert abs(f(float(X(cz)))) < 1e-9
    let = "ABCDEFGHI"
    a = let[int(o) - 1]
    wr = [let[int(X(tz)) - 1], let[int(X(cz)) - 1], let[int(X(2 * tz)) - 1] if 0 < X(2 * tz) < 10 else let[int(o)], let[int(o) - 2], let[int(o)]]
    g = Q(cz - tz)
    assert X(cz).q == 1 and o.q == 1
    dist = abs(int(X(cz) - X(tz)))
    tq = abs(int(o - X(tz)))
    tex = fc(sg_, [(tz, 2), (cz, 1)])
    side = ("баруун", "right") if o > X(tz) else ("зүүн", "left")
    return P(f"Зурагт $y = a{tex.lstrip('-')}$ функцийн график ба $x$ тэнхлэгийг өгчээ. Энд $a \\ne 0$. $y$ тэнхлэг, тоонууд арилсан. Үсэгтэй цэгүүд хоорондоо ижил зайтай боловч тэр зай хэдэн нэгж болох нь мэдэгдэхгүй. Координатын эх ямар үсэгтэй цэг дээр байсан бэ?",
             f"The figure shows the graph of $y = a{tex.lstrip('-')}$, where $a \\ne 0$, and the $x$-axis. The $y$-axis and the numbers were rubbed out. The lettered points are equally spaced, but it is not known how many units apart they are. At what lettered point was the origin?",
             n(a), [w(n(wr[0]), "touch-point", f"Энэ цэгт график тэнхлэгийг шүргэж байна. Энд $x = {tz}$.", f"Here the graph touches the axis, so $x = {tz}$."), w(n(wr[1]), "cross-point", f"Энэ цэгт график тэнхлэгийг огтолж байна. Энд $x = {cz}$.", f"Here the graph crosses the axis, so $x = {cz}$."),
                    *[w(n(v), "scale", "Шүргэх ба огтлох цэгийн хоорондох зайг тэдгээрийн координатын ялгавартай жишээд дахин тоолоорой.", "Compare the distance between the touching and the crossing point with the difference of their coordinates, and count again.") for v in wr[2:]]],
             (f"График $x = {tz}$ дээр шүргэж, $x = {cz}$ дээр огтолно. Энэ хоёрын хооронд ${abs(g)}$ нэгж, зурагт ${dist}$ алхам байгаа тул нэг алхам ${u}$ нэгж. $x = 0$ нь шүргэх цэгээс {side[0]} тийш ${tq}$ алхмын зайд, ${a}$ цэгт байна.",
              f"The graph touches at $x = {tz}$ and crosses at $x = {cz}$. Between them there are ${abs(g)}$ units, and ${dist}$ steps in the figure, so one step is ${u}$ unit{'s' if u > 1 else ''}. $x = 0$ is ${tq}$ step{'s' if tq > 1 else ''} to the {side[1]} of the touching point, at ${a}$."),
             ("Шүргэх цэг, огтлох цэг тус бүрийн $x$ координат хэд вэ?", "What are the $x$-coordinates of the touching point and of the crossing point?"),
             [f"Eq({at_} + Rational({-tz},{u}), {o})", f"Eq({dist}*{u}, {abs(g)})"],
             fig=axis_fig(f, let, .28 if X(cz) < X(tz) else -.28, int(X(cz))))


@B.kind("reverse", 3, [(-2, 3, 5, -144), (-3, 2, 5, 96), (3, -2, 5, 108)])
def _(cr, to, N, v):
    sol = []
    for m in range(1, N, 2):
        k = N - m
        if k % 2 == 0 and k > 0:
            a = Q(v, (-cr) ** m * (-to) ** k)
            sol.append((m, k, a))
    good = [s for s in sol if s[2].q == 1]
    assert len(good) == 1 and len(sol) == 2
    m, k, a = good[0]
    bm, bk, ba = [s for s in sol if s[2].q != 1][0]
    zs = lambda i, j: [(cr, i), (to, j)]
    A_ = lambda c, i, j: f"$f(x) = {fc(c, zs(i, j))}$"
    val = lambda i, j: (-cr) ** i * (-to) ** j
    return P(f"${N}$ зэргийн $f(x)$ олон гишүүнтийн бүх коэффициент бүхэл тоо. График нь $x$ тэнхлэгийг $x = {cr}$ дээр огтолж, $x = {to}$ дээр шүргэнэ. Өөр язгуур байхгүй, бодит язгуургүй үржигдэхүүн ч байхгүй. $f(0) = {v}$. $f(x)$-ийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.",
             f"All the coefficients of the polynomial $f(x)$ of degree ${N}$ are integers. Its graph crosses the $x$-axis at $x = {cr}$ and touches it at $x = {to}$. There are no other zeros and no factors without real zeros, and $f(0) = {v}$. Write $f(x)$ in factored form.",
             A_(a, m, k), [w(A_(ba, bm, bk), "fraction-leading", "Энд тэргүүлэх коэффициент бутархай гарч байна.", "Here the leading coefficient is a fraction."),
                            w(A_(1, m, k), "leading-forgotten", f"$x = 0$-ийг орлуулж шалгаарай: ${v}$ гарахгүй.", f"Put in $x = 0$: the result is not ${v}$."),
                            w(A_(-a, m, k), "sign", "$x = 0$ үед тэмдэг нь эсрэг гарна.", "At $x = 0$ this has the opposite sign."), w(f"$f(x) = {fc(a, [(-cr, m), (-to, k)])}$", "zero-sign", "Язгуурын тэмдэг буруу: $x - r$ үржигдэхүүн $r$ язгуур өгнө.", "The signs of the zeros are wrong: the factor $x - r$ gives the zero $r$.")],
             (f"Огтлох язгуурын давхрын тоо сондгой, шүргэхийнх тэгш, нийлбэр нь ${N}$. Хоёр боломж бий: ${m} + {k}$ ба ${bm} + {bk}$. Эхнийд $f(0) = {val(m, k)}a = {v}$, $a = {rat(a)}$. Хоёр дахьд ${val(bm, bk)}a = {v}$, $a$ бүхэл биш. Иймд ${A_(a, m, k)[1:-1]}$.",
              f"The multiplicity is odd at the crossing, even at the touching, and they add to ${N}$. There are two cases: ${m} + {k}$ and ${bm} + {bk}$. In the first $f(0) = {val(m, k)}a = {v}$ and $a = {rat(a)}$. In the second ${val(bm, bk)}a = {v}$ and $a$ is not an integer. So ${A_(a, m, k)[1:-1]}$."),
             ("Давхрын тоонуудын боломжит хосыг бичээд $f(0)$-г тус бүрд нь бодоорой.", "Write the possible pairs of multiplicities and work out $f(0)$ for each."),
             [f"Eq(({fx(a, zs(m, k))}).subs(x, 0), {v})", f"Eq({m} + {k}, {N})", f"Ne(Mod({v}, {val(bm, bk)}), 0)"])


@B.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    cm, ce, a, wm, we = [
        ("$y = f(x) \\cdot g(x)$ график $x = 2$ дээр $x$ тэнхлэгийг огтолно.", "the graph of $y = f(x) \\cdot g(x)$ crosses the $x$-axis at $x = 2$.", AL,
         "$f$-д $x = 2$ язгуурын давхрын тоо тэгш, $g$-д сондгой. Үржвэрт тэдгээр нэмэгдэнэ. Тэгш ба сондгой тооны нийлбэр сондгой тул график ямагт огтолно.",
         "The multiplicity of the zero $x = 2$ is even for $f$ and odd for $g$. In the product they are added. Even plus odd is odd, so the graph always crosses."),
        ("$y = f(x) + g(x)$ график $x = 2$ дээр $x$ тэнхлэгийг огтолно.", "the graph of $y = f(x) + g(x)$ crosses the $x$-axis at $x = 2$.", SO,
         "$f = (x - 2)^2$, $g = x - 2$ бол нийлбэр нь $(x - 2)(x - 1)$, график $x = 2$ дээр огтолно. $f = (x - 2)^2$, $g = (x - 2)^3$ бол нийлбэр нь $(x - 2)^2(x - 1)$, график $x = 2$ дээр шүргэнэ.",
         "For $f = (x - 2)^2$ and $g = x - 2$ the sum is $(x - 2)(x - 1)$ and its graph crosses at $x = 2$. For $f = (x - 2)^2$ and $g = (x - 2)^3$ the sum is $(x - 2)^2(x - 1)$ and its graph touches at $x = 2$."),
        ("$y = f(x) \\cdot (g(x))^2$ график $x = 2$ дээр $x$ тэнхлэгийг огтолно.", "the graph of $y = f(x) \\cdot (g(x))^2$ crosses the $x$-axis at $x = 2$.", NE,
         "$(g(x))^2$-д $x = 2$ язгуурын давхрын тоо хоёр дахин нэмэгдэж тэгш болно. $f$-ийнх мөн тэгш. Нийлбэр нь тэгш тул график зөвхөн шүргэнэ.",
         "In $(g(x))^2$ the multiplicity of the zero $x = 2$ is doubled, so it is even. For $f$ it is even too. The sum is even, so the graph only touches.")][i]
    T = []
    for p in (2, 4):
        for q in (1, 3, 5):
            f, g = (x - 2) ** p, (x - 2) ** q
            z = [f * g, f + g, f * g**2][i]
            T.append(z.subs(x, Q(199, 100)) * z.subs(x, Q(201, 100)) < 0)
    assert a == (AL if all(T) else SO if any(T) else NE)
    ex = ("Жишээ нь $f = (x - 2)^2$ аваад $g$-г $x - 2$ ба $(x - 2)^3$ гэж туршаарай.", "Take $f = (x - 2)^2$ and try $x - 2$ and $(x - 2)^3$ for $g$.")
    return P(f"$x = 2$ нь $f(x)$, $g(x)$ олон гишүүнтийн аль алиных нь язгуур. $x = 2$ дээр $f$-ийн график $x$ тэнхлэгийг зөвхөн шүргэж, $g$-ийн график огтолно. Дараах өгүүлбэр хэр олонтаа үнэн бэ? «{cm}» {SAN[0]}",
             f"$x = 2$ is a zero of both polynomials $f(x)$ and $g(x)$. At $x = 2$ the graph of $f$ only touches the $x$-axis and the graph of $g$ crosses it. How often is this sentence true? “{ce[0].upper() + ce[1:]}” {SAN[1]}",
             a, [*[(v, "a-s-n", ex) for v in (AL, SO, NE) if v != a], (("зөвхөн нэг удаа", "only once"), "one-case", ("Гурван үгийн нэгээр хариулна.", "Answer with one of the three."))],
             (wm, we), ("$x = 2$ язгуурын давхрын тоо $f$-д тэгш, $g$-д сондгой.", "The multiplicity of the zero $x = 2$ is even for $f$ and odd for $g$."), None)


@B.kind("figure", 3, [(((-2, 1), (1, 2), (3, 1)), Q(1, 3)), (((-3, 1), (1, 1), (4, 1)), Q(1, 4)), (((-3, 1), (1, 2)), Q(1, 2))])
def _(zs, a):
    """f(x) g(x) >= 0 everywhere, g monic of least degree: one factor for every crossing."""
    e = fx(a, zs)
    odd = [r for r, k in zs if k % 2]
    ev = [r for r, k in zs if k % 2 == 0]
    N = sum(k for _, k in zs)
    g = lambda rs, k=1: f"$g(x) = {pl(x - rs[0]) if len(rs) == k == 1 else fc(1, [(r, k) for r in rs])}$"
    G = lambda rs: fx(1, [(r, 1) for r in rs])
    ok = lambda h: all((e * h).subs(x, Q(i, 10)) >= 0 for i in range(-80, 81))
    allz = [r for r, _ in zs]
    # every zero that is left out, or put in without need, breaks the condition
    assert ok(G(odd)) and all(not ok(G([r for r in odd if r != o])) for o in odd) and not ok(G([-r for r in odd])) and not ok(G(odd + ev) if ev else sp.Integer(1))
    f = fn(e)
    assert max(abs(f(i / 50)) for i in range(int(50 * min(allz)), int(50 * max(allz)) + 1)) < 6
    d = lambda rs, mn: ", ".join(f"$x = {r}$" for r in rs) if mn or len(rs) == 1 else ", ".join(f"$x = {r}$" for r in rs[:-1]) + f" and $x = {rs[-1]}$"
    touch = (f" {d(ev, 1)} дээр зөвхөн шүргэж, тэмдэг хэвээр үлдэнэ. Энд үржигдэхүүн хэрэггүй.", f" At {d(ev, 0)} it only touches, and the sign stays the same. No factor is needed there.") if ev else ("", "")
    al = [w(g([-r for r in odd][::-1]), "zero-sign", "Язгуурын тэмдэг буруу: $x - r$ үржигдэхүүн $x = r$ дээр тэг болно.", "The signs of the zeros are wrong: the factor $x - r$ is zero at $x = r$."),
          w(g(odd, 2), "even-power", "Квадрат үржигдэхүүн тэмдгээ хэзээ ч өөрчлөхгүй. Тиймээс $f(x)$-ийн сөрөг хэсэг сөрөг хэвээр үлдэнэ.", "A squared factor never changes its sign, so the negative parts of $f(x)$ stay negative.")]
    if ev:
        al += [w(g(sorted(odd + ev)), "all-zeros", f"График {d(ev, 1)} дээр тэнхлэгийг огтлохгүй. Тэнд нэмэлт үржигдэхүүн үржвэрийн тэмдгийг эвдэнэ.", f"The graph does not cross the axis at {d(ev, 0)}. An extra factor there spoils the sign of the product."),
               w(f"$g(x) = {fc(1, zs)}$", "not-least", "Үржвэр сөрөг болохгүй ч зэрэг нь хамгийн бага биш.", "The product is never negative, but the degree is not the least possible.")]
    else:
        al += [w(g([odd[0], odd[-1]]), "zero-left-out", f"$x = {odd[1]}$ дээр ч график тэнхлэгийг огтолно.", f"The graph crosses the axis at $x = {odd[1]}$ too."), w(g([odd[1]]), "one-crossing", "Огтлолцол бүр дээр $f(x)$-ийн тэмдэг солигдоно. Бүгдийг нь тооцоорой.", "The sign of $f(x)$ changes at every crossing. Take all of them into account.")]
    one = len(odd) == 1
    return P(f"Зурагт ${N}$ зэргийн $y = f(x)$ олон гишүүнтийн график өгчээ. Бүх бодит язгуур нь зурагт харагдаж, бүхэл тоо байна. $g(x)$ олон гишүүнтийн тэргүүлэх коэффициент $1$. $y = f(x) \\cdot g(x)$ функцийн график $x$ тэнхлэгээс доош хэзээ ч орохгүй. Ийм $g(x)$-ээс хамгийн бага зэрэгтэйг нь үржигдэхүүнд задалсан хэлбэрээр бичээрэй.",
             f"The figure shows the graph of a polynomial $y = f(x)$ of degree ${N}$. All its real zeros can be seen, and they are integers. $g(x)$ is the polynomial of least degree with leading coefficient $1$ for which the graph of $y = f(x) \\cdot g(x)$ never goes below the $x$-axis. Write $g(x)$ in factored form.",
             g(odd), al,
             (f"График {d(odd, 1)} дээр тэнхлэгийг огтолж, $f(x)$-ийн тэмдэг солигдоно.{touch[0]} Үржвэр сөрөг болохгүйн тулд $g(x)$-ийн тэмдэг яг эдгээр {'цэг' if one else 'цэгүүд'} дээр солигдох ёстой. Хамгийн бага зэрэгтэй нь {g(odd)}. Баруун захад $f(x)$, $g(x)$ хоёулаа эерэг тул үржвэр сөрөг болохгүй.".replace("эдгээр цэг дээр", "энэ цэг дээр"),
              f"The graph crosses the axis at {d(odd, 0)}, and there the sign of $f(x)$ changes.{touch[1]} For the product never to be negative, the sign of $g(x)$ must change at exactly {'this point' if one else 'these points'}. The least degree gives {g(odd)}. At the far right both $f(x)$ and $g(x)$ are positive, so the product is never negative."),
             ("$f(x)$-ийн тэмдэг ямар цэгүүд дээр солигдож байна вэ? $g(x)$ тэнд юу хийх ёстой вэ?", "At what points does the sign of $f(x)$ change? What must $g(x)$ do there?"),
             [f"Eq(expand(({e})*({G(odd)}) - Rational({Q(a).p},{Q(a).q})*({sp.prod([(x - r) ** (k + k % 2) for r, k in zs])})), 0)"], fig=plane(x=(-5, 5), y=(-6, 6), paths=curve(f, (-5, 5), (-6, 6))))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Олон гишүүнтийн хуваалт", "Polynomial division"),
         ("Хуваагдагч нь хуваагч ба ногдворын үржвэр дээр үлдэгдлийг нэмсэнтэй тэнцүү.", "The dividend equals the divisor times the quotient, plus the remainder."),
         ("Хуваалтын адилтгалыг ашиглаж ногдвор, үлдэгдэл, утга олох.", "Use the division identity to find quotients, remainders and values."),
         ("$p(x) = d(x) \\cdot q(x) + r(x)$ гэж бичнэ. Энд $d(x)$ хуваагч, $q(x)$ ногдвор, $r(x)$ үлдэгдэл. $r$-ийн зэрэг $d$-ийнхээс бага.", "Write $p(x) = d(x) \\cdot q(x) + r(x)$ with the divisor $d(x)$, the quotient $q(x)$ and the remainder $r(x)$. The degree of $r$ is less than that of $d$."))


@C.kind("figure", 1, [(1, 2, 3, 4), (2, 5, 1, 7), (3, 3, 2, 6)])
def _(a, b, c, r):
    v = sp.expand((x + a) * (x + b) * (x + c) + r)
    assert v.subs(x, -a) == r
    l = [f"x + {k}" for k in (a, b, c)]
    con = a * b * c + r
    return P(f"${pl(v)}$ см³ шавраар зурагт үзүүлсэн тэгш өнцөгт параллелепипед хийжээ. Ирмэгүүдийн уртыг сантиметрээр өгсөн, $x > 0$. Хэдэн см³ шавар үлдсэн бэ?",
             f"Out of ${pl(v)}$ cm³ of clay the rectangular box in the figure was made. The lengths of its edges are given in centimetres, and $x > 0$. How many cm³ of clay are left?",
             n(r), [w(con, "constant-for-remainder", "Энэ бол нийт шаврын эзэлхүүний сул гишүүн. Хайрцгийн эзэлхүүнд ч сул гишүүн бий.", "That is the constant term of the whole volume. The volume of the box has a constant term too."),
                    w(a * b * c, "box-constant", "Энэ бол хайрцгийн эзэлхүүний сул гишүүн.", "That is the constant term of the volume of the box."), w(con - a - b - c, "added-for-multiplied", "Сул гишүүнүүдийг үржүүлэхийн оронд нэмжээ.", "The constants were added instead of multiplied."), w(r + 1, "arithmetic", "Хасалтаа шалгаарай.", "Check the subtraction.")],
             (f"Хайрцгийн эзэлхүүн $({l[0]})({l[1]})({l[2]}) = {pl(v - r)}$. Ялгавар $({pl(v)}) - ({pl(v - r)}) = {r}$. Энэ нь $({l[0]})$-д хуваахад гарах үлдэгдэл мөн.",
              f"The volume of the box is $({l[0]})({l[1]})({l[2]}) = {pl(v - r)}$. The difference is $({pl(v)}) - ({pl(v - r)}) = {r}$. It is also the remainder on division by $({l[0]})$."),
             ("$x$-тэй бүх гишүүн хасагдах ёстой. Зөвхөн сул гишүүнүүдийг жишихэд хангалттай.", "All the terms with $x$ must cancel. It is enough to compare the constant terms."), [f"Eq(expand({v} - (x+{a})*(x+{b})*(x+{c})), {r})", f"Eq(({v}).subs(x, -{a}), {r})"],
             fig=box_fig(5, 3.4, 3.2, labels=(l[1], l[2], l[0]), height=170))


@C.kind("stripped-drill", 1, [(3, 4), (2, 3), (5, 1)])
def _(q, r):
    d = r + 1
    a = q + d
    return P(f"$p(x)$ олон гишүүнтийг $d(x)$ олон гишүүнтэд хуваахад ногдворын зэрэг ${q}$, үлдэгдлийн зэрэг ${r}$ гарчээ. $p(x)$-ийн зэрэг хамгийн багадаа хэд вэ?",
             f"Dividing a polynomial $p(x)$ by a polynomial $d(x)$ gave a quotient of degree ${q}$ and a remainder of degree ${r}$. What is the least possible degree of $p(x)$?",
             n(a), [w(q + r, "remainder-degree", "Үлдэгдлийн зэрэг хуваагчийнхаас заавал бага. Хуваагчийн зэрэг үлдэгдлийнхтэй тэнцүү байж болохгүй.", "The remainder must have a lower degree than the divisor. The two degrees cannot be equal."),
                    w(max(q, r), "larger-only", "Хуваагч ба ногдворыг үржүүлэхэд зэргүүд нь нэмэгдэнэ.", "The degrees of the divisor and the quotient are added when they are multiplied."), w(d, "divisor-only", "Энэ бол хуваагчийн хамгийн бага зэрэг.", "That is the least degree of the divisor."), w(q * d, "multiplied", "Зэргүүдийг үржүүлэхгүй, нэмнэ.", "The degrees are added, not multiplied.")],
             (f"Үлдэгдлийн зэрэг хуваагчийнхаас бага тул $d(x)$-ийн зэрэг хамгийн багадаа ${r} + 1 = {d}$. $p(x)$-ийн зэрэг хуваагч ба ногдворын зэргийн нийлбэр: ${d} + {q} = {a}$.",
              f"The remainder has a lower degree than the divisor, so the degree of $d(x)$ is at least ${r} + 1 = {d}$. The degree of $p(x)$ is the sum of the degrees of the divisor and the quotient: ${d} + {q} = {a}$."),
             ("Хуваагчийн зэрэг хамгийн багадаа хэд байх ёстой вэ?", "What is the least possible degree of the divisor?"), [f"Eq(degree(expand((x**{d}+1)*(x**{q}+2) + x**{r}), x), {a})", f"{r} < {d}"])


@C.kind("reverse", 2, [("x**2+1", "x-3", "2*x+5"), ("x**2-2*x", "x+2", "1-3*x"), ("x**2+x+4", "x-1", "5*x-2")])
def _(d, q, r):
    d, q, r = map(sp.sympify, (d, q, r))
    p = sp.expand(d * q + r)
    Q2, R2 = sp.div(p, q, x)
    c = sp.div(r, q, x)[0]
    form = lambda a, b: f"$q(x) = {pl(a)},\\ r = {pl(b)}$"
    return P(f"$f(x)$ олон гишүүнтийг ${pl(d)}$ олон гишүүнтэд хуваахад ногдвор ${pl(q)}$, үлдэгдэл ${pl(r)}$ гарчээ. $f(x)$-ийг ${pl(q)}$ олон гишүүнтэд хуваахад гарах $q(x)$ ногдвор ба $r$ үлдэгдлийг олоорой.",
             f"Dividing the polynomial $f(x)$ by ${pl(d)}$ gives the quotient ${pl(q)}$ and the remainder ${pl(r)}$. Find the quotient $q(x)$ and the remainder $r$ when $f(x)$ is divided by ${pl(q)}$.",
             form(Q2, R2), [w(form(d, r), "swap-only", f"Хуваагч нь нэгдүгээр зэргийн олон гишүүнт тул үлдэгдэл тоо байх ёстой. ${pl(r)}$-ийг цааш хуваана.", f"The divisor has degree one, so the remainder must be a number. ${pl(r)}$ can be divided further."),
                             w(form(d, R2), "quotient-not-adjusted", f"${pl(r)}$-ийг хуваахад гарсан ${rat(c)}$ ногдворт нэмэгдээгүй байна.", f"The ${rat(c)}$ from dividing ${pl(r)}$ has not been added to the quotient."),
                             w(form(d - c, R2), "sign", f"Ногдворт ${rat(c)}$ нэмэгдэнэ, хасагдахгүй.", f"${rat(c)}$ is added to the quotient, not subtracted."), w(form(Q2, -R2), "sign", "Үлдэгдлийн тэмдгийг шалгаарай.", "Check the sign of the remainder.")],
             (f"$f(x) = ({pl(d)})({pl(q)}) + {'(' + pl(r) + ')'}$. Үлдэгдлийг ${pl(q)}$-ээр илэрхийлбэл ${pl(r)} = {rat(c)}({pl(q)}) + {rat(R2)}$. Иймд $f(x) = ({pl(q)})({pl(Q2)}) + {rat(R2)}$.",
              f"$f(x) = ({pl(d)})({pl(q)}) + {'(' + pl(r) + ')'}$. Write the remainder with ${pl(q)}$: ${pl(r)} = {rat(c)}({pl(q)}) + {rat(R2)}$. So $f(x) = ({pl(q)})({pl(Q2)}) + {rat(R2)}$."),
             (f"$f(x)$-ийг адилтгалаар бичээд, ${pl(r)}$ дотроос ${pl(q)}$-ийг ялгаарай.", f"Write $f(x)$ with the division identity and take ${pl(q)}$ out of ${pl(r)}$."), [f"Eq(expand(({q})*({Q2}) + ({R2}) - ({d})*({q}) - ({r})), 0)", f"Eq(({p}).subs(x, {sp.solve(q, x)[0]}), {R2})"])


@C.kind("figure", 3, [("x**3-3*x+1", -2, 2), ("(x-1)*(x-2)*(x+2)/2", -1, 1), ("(3*x**2-x**3)/2", 4, 1)])
def _(e, a, b):
    e = sp.expand(sp.sympify(e))
    f = fn(e)
    fa, fb = e.subs(x, a), e.subs(x, b)
    q, r = sp.div(e, x - a, x)
    v = q.subs(x, b)
    assert r == fa and v == Q(fb - fa, b - a) and fa.is_integer and fb.is_integer
    X, Y = (-5, 5), (-8, 8) if min(fa, fb) < -5 else (-6, 6)
    dv = pl(x - a)
    ps = lambda s: f"({rat(s)})" if s < 0 else rat(s)
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн график өгчээ. График дээр $x = {a}$ ба $x = {b}$ үеийн цэгүүд тор дээр оршино. $f(x)$-ийг $({dv})$-д хуваахад гарах ногдворыг $q(x)$ гэвэл $q({b})$-ийг олоорой.",
             f"The figure shows the graph of a cubic polynomial $y = f(x)$. Its points at $x = {a}$ and $x = {b}$ are grid points. Let $q(x)$ be the quotient when $f(x)$ is divided by $({dv})$. Find $q({b})$.",
             n(v), [w(fb, "dividend-value", f"Энэ бол $f({b})$, ногдворын утга биш.", f"That is $f({b})$, not the value of the quotient."), w(fb - fa, "not-divided", f"$f({b}) - f({a})$-г хуваагчийн утгад хуваагаагүй байна.", f"$f({b}) - f({a})$ still has to be divided by the value of the divisor."),
                    w(Q(fb, b - a), "remainder-forgotten", f"$f({a}) = {fa}$ үлдэгдлийг хасаагүй байна.", f"The remainder $f({a}) = {fa}$ has not been subtracted."), w(-v if v else 1, "sign", "Хасах дарааллыг дээр, доор ижил авна.", "Subtract in the same order above and below."), w(fa, "remainder", "Энэ бол үлдэгдэл.", "That is the remainder.")],
             (f"$f(x) = ({dv})q(x) + f({a})$. Зургаас $f({a}) = {fa}$, $f({b}) = {fb}$. $x = {b}$-ийг орлуулбал ${fb} = {ps(b-a)} \\cdot q({b}) {'-' if fa < 0 else '+'} {abs(fa)}$, $q({b}) = {rat(v)}$. Энэ нь график дээрх хоёр цэгийг дайрсан шулууны налалт юм.",
              f"$f(x) = ({dv})q(x) + f({a})$. The figure gives $f({a}) = {fa}$ and $f({b}) = {fb}$. Put in $x = {b}$: ${fb} = {ps(b-a)} \\cdot q({b}) {'-' if fa < 0 else '+'} {abs(fa)}$, so $q({b}) = {rat(v)}$. This is the slope of the line through the two points of the graph."),
             ("Хуваалтын адилтгалыг бичээд үлдэгдлийг зургаас олоорой.", "Write the division identity and find the remainder from the figure."), [f"Eq(quo({e}, x - ({a}), x).subs(x, {b}), {sp.sstr(v)})"], fig=plane(x=X, y=Y, **({"yStep": 2} if Y[1] == 8 else {}), paths=curve(f, X, Y)))


@C.kind("modelling", 3, [(2, "n**2-1", -5), (3, "n**2+2", -4), (1, "n**2+n", -8)])
def _(d, q, r):
    q = sp.sympify(q)
    T = sp.expand((n_ + d) * q + r)
    a = n_ + d + r
    for k in range(11, 60):
        assert T.subs(n_, k) % (k + d) == a.subs(n_, k)
    t = lambda e: f"${pl(e, n_)}$"
    return P(f"${pl(T, n_)}$ ширхэг жүржийг хайрцаг бүрд ${pl(n_ + d, n_)}$ ширхгээр хийжээ. Энд $n$ нь $10$-аас их натурал тоо. Дүүргэж болох бүх хайрцгийг дүүргэсний дараа хэдэн жүрж үлдэх вэ? Хариуг $n$-ээр илэрхийлээрэй.",
             f"${pl(T, n_)}$ oranges are put in boxes, ${pl(n_ + d, n_)}$ in each box, where $n$ is a natural number greater than $10$. As many boxes as possible are filled. How many oranges are left over? Answer in terms of $n$.",
             t(a), [w(r, "negative-leftover", "Олон гишүүнтийн үлдэгдэл зөв. Гэвч үлдсэн жүржийн тоо сөрөг байж болохгүй.", "This is the remainder of the polynomials, but the number of oranges left over cannot be negative."), w(-r, "sign-dropped", "Сөрөг үлдэгдлийн тэмдгийг хаяж болохгүй. Энэ бол сүүлийн хайрцагт дутсан тоо.", "The minus sign cannot simply be dropped. This is how many are missing from the last box."),
                    w(t(n_ + d), "full-box", "Энэ нь бүтэн нэг хайрцаг.", "That is a whole box."), w(t(n_ + d - r), "added", "Дутууг нэмэх биш, хасна.", "What is missing is subtracted, not added.")],
             (f"$n = {-d}$ үед олон гишүүнтийн утга ${r}$ тул ${pl(T, n_)} = ({pl(n_ + d, n_)})({pl(q, n_)}) - {-r}$. Өөрөөр хэлбэл ${pl(q, n_)}$ хайрцаг дүүргэхэд ${-r}$ жүрж дутна. Сүүлийн хайрцагт ${pl(n_ + d, n_)} - {-r} = {pl(a, n_)}$ жүрж орно, энэ нь үлдсэн тоо.",
              f"At $n = {-d}$ the polynomial has the value ${r}$, so ${pl(T, n_)} = ({pl(n_ + d, n_)})({pl(q, n_)}) - {-r}$. To fill ${pl(q, n_)}$ boxes, ${-r}$ oranges are missing. The last box would hold ${pl(n_ + d, n_)} - {-r} = {pl(a, n_)}$ oranges, and these are left over."),
             (f"Безугийн теоремоор ${pl(n_ + d, n_)}$-д хуваасан үлдэгдлийг олоод, сөрөг үлдэгдэл юуг илтгэхийг бодоорой.", f"Find the remainder on division by ${pl(n_ + d, n_)}$ with the remainder theorem. What does a negative remainder mean here?"),
             [f"Eq(expand((n+{d})*({q}-1) + ({a}) - ({T})), 0)", f"Eq(Mod({T.subs(n_, 20)}, {20 + d}), {a.subs(n_, 20)})"])


@C.kind("multi-step", 3, [("1+sqrt(2)", "x**2-2*x-1", "x+2", "2*x-1"), ("2+sqrt(3)", "x**2-4*x+1", "x+1", "4-x"), ("sqrt(5)-1", "x**2+2*x-4", "x-3", "3*x+1")])
def _(v, d, q, r):
    v, d, q, r = map(sp.sympify, (v, d, q, r))
    assert sp.expand(d.subs(x, v)) == 0
    p = sp.expand(d * q + r)
    a = sp.expand(p.subs(x, v))
    s = [k for k in (2, 3, 5) if v.has(sp.sqrt(k))][0]

    def tx(e):
        e = sp.expand(e)
        c = e.coeff(sp.sqrt(s))
        z = e - c * sp.sqrt(s)
        rt = ("" if abs(c) == 1 else str(abs(c))) + R(s)
        if z == 0:
            return ("-" if c < 0 else "") + rt
        return f"{z} {'-' if c < 0 else '+'} {rt}" if z > 0 or c < 0 else f"{rt} - {abs(z)}"
    return P(f"$x = {tx(v)}$ тоо ${pl(d)} = 0$ тэгшитгэлийн шийд. Энэ $x$-ийн хувьд ${pl(p)}$ илэрхийллийн яг утгыг олоорой. Хариунд язгуур тэмдгийг үлдээнэ.",
             f"The number $x = {tx(v)}$ is a solution of ${pl(d)} = 0$. Find the exact value of ${pl(p)}$ for this $x$. Leave the square root in the answer.",
             f"${tx(a)}$", [w(f"${tx(r.subs(x, sp.sqrt(s)))}$", "root-only", f"$x$-ийн оронд зөвхөн {'$' + R(s) + '$'} орлуулжээ.", f"Only {'$' + R(s) + '$'} was put in for $x$."), w(f"${tx(-a)}$", "sign", "Тэмдгүүдээ шалгаарай.", "Check the signs."),
                             w(f"${pl(r)}$", "stopped-early", "Энэ бол үлдэгдэл. Одоо $x$-ийн утгыг орлуулна.", "That is the remainder. Now put in the value of $x$."), w(0, "divisor-zero", "Хуваагч $0$ болно, харин үлдэгдэл үлдэнэ.", "The divisor becomes $0$, but the remainder stays.")],
             (f"Хуваавал ${pl(p)} = ({pl(d)})({pl(q)}) {'+ ' + pl(r) if sp.LC(r, x) > 0 else '+ (' + pl(r) + ')'}$. Өгсөн $x$-ийн хувьд эхний үржвэр $0$. Иймд утга нь ${pl(r)}$-ийн утгатай тэнцүү: ${tx(a)}$.",
              f"Division gives ${pl(p)} = ({pl(d)})({pl(q)}) {'+ ' + pl(r) if sp.LC(r, x) > 0 else '+ (' + pl(r) + ')'}$. For the given $x$ the product is $0$. So the value is that of ${pl(r)}$, which is ${tx(a)}$."),
             (f"Олон гишүүнтийг ${pl(d)}$-д хуваагаарай.", f"Divide the polynomial by ${pl(d)}$."), [f"Eq(expand(({p}).subs(x, {v})), {a})"])


@C.kind("multi-step", 3, [((20,), 0), ((31,), 2), ((50, 4), 0)])
def _(ks, c):
    p = sum(x**k for k in ks) + c
    a = sp.rem(p, x**2 + x + 1, x)
    red = [x ** (k % 3) for k in ks]
    s = sum(red) + c
    ex = "; ".join(f"$x^{{{k}}} = " + ("x^3" if k // 3 == 1 else f"(x^3)^{{{k // 3}}}") + ("" if k % 3 == 0 else " \\cdot x" if k % 3 == 1 else " \\cdot x^2") + "$" for k in ks)
    A_ = lambda e: f"${pl(e)}$"
    last = f" $x^2 + x + 1 = 0$ үед $x^2 = -x - 1$ тул үлдэгдэл ${pl(a)}$." if sp.degree(s, x) == 2 else f" Энэ нь хоёроос бага зэрэгтэй тул үлдэгдэл ${pl(a)}$."
    laste = f" Subtracting $x^2 + x + 1$ once more leaves ${pl(a)}$." if sp.degree(s, x) == 2 else f" Its degree is less than two, so the remainder is ${pl(a)}$."
    last = f" $x^2 + x + 1$-ийг дахин нэг хасвал ${pl(a)}$ үлдэнэ." if sp.degree(s, x) == 2 else last
    return P(f"${pl(p)}$ олон гишүүнтийг $x^2 + x + 1$ олон гишүүнтэд хуваахад гарах үлдэгдлийг олоорой.",
             f"Find the remainder when ${pl(p)}$ is divided by $x^2 + x + 1$.",
             A_(a), [w(A_(s), "degree-too-high" if sp.degree(s, x) == 2 else "x", "Үлдэгдлийн зэрэг $2$-оос бага байх ёстой.", "The remainder must have a degree less than $2$."), w(A_(sum(1 for _ in ks) + c), "one-put-in", "$x^3$-ийн оронд $1$ бичиж болно, харин $x$-ийн оронд болохгүй.", "$x^3$ may be replaced by $1$, but $x$ may not."),
                     w(A_(-a), "sign", "Тэмдгээ шалгаарай.", "Check the signs."), w(A_(a + 1), "arithmetic", "Сул гишүүнээ шалгаарай.", "Check the constant term."), w(A_(x), "cycle", "Илтгэгчийг $3$-т хуваахад гарах үлдэгдлийг шалгаарай.", "Check the remainder of the exponent on division by $3$.")],
             (f"$x^3 - 1 = (x - 1)(x^2 + x + 1)$ тул $x^3$-ийг $1$-ээр солиход үлдэгдэл өөрчлөгдөхгүй. {ex}. Ингэхэд ${pl(s)}$ болно.{last}",
              f"$x^3 - 1 = (x - 1)(x^2 + x + 1)$, so replacing $x^3$ by $1$ does not change the remainder. {ex}. This gives ${pl(s)}$.{laste}"),
             ("$x^3 - 1$ нь $x^2 + x + 1$-д хуваагдана. $x^3$-ийг юугаар сольж болох вэ?", "$x^3 - 1$ is divisible by $x^2 + x + 1$. By what may $x^3$ be replaced?"), [f"Eq(rem({p}, x**2 + x + 1, x), {a})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Безугийн теорем ба түүний мөрдлөгөө", "The remainder and factor theorems"),
         ("$f(x)$-ийг $x - c$-д хуваахад $f(c)$ үлдэнэ. $f(c) = 0$ бол $x - c$ нь үржигдэхүүн.", "Dividing $f(x)$ by $x - c$ leaves $f(c)$. If $f(c) = 0$, then $x - c$ is a factor."),
         ("Үлдэгдлийг функцийн утга гэж уншиж, үржигдэхүүн ба параметр олох.", "Read a remainder as a value of the function and find factors and parameters."),
         ("Хуваалт хийхээс өмнө хуваагчийг тэг болгох тоог орлуулж үзнэ.", "Before dividing, put in the number that makes the divisor zero."))


@D.kind("direct", 1, [(1, 7, 2, 1, -5), (-3, 5, 4, 1, -10), (-6, 2, 1, -1, 13)])
def _(p, q, s, a, k):
    """f = a(x - m)^2 + k leaves equal remainders for x - p and x - q; the partner of x - s is x - r."""
    m = Q(p + q, 2)
    e = sp.expand(a * (x - m) ** 2 + k)
    r = p + q - s
    v, u = e.subs(x, p), e.subs(x, s)
    assert e.subs(x, q) == v != u and e.subs(x, r) == u and r != s and m.q == 1
    far = q + (s - p) if s - p < q - s else p - (q - s)
    assert e.subs(x, far) != u
    dv = lambda c: f"${pl(x - c)}$"
    T = lambda h: table([h[0], h[1]], [[dv(p), n(v)], [dv(q), n(v)], [dv(s), n(u)]])
    gap = abs(s - m)
    return P(f"$f(x)$ квадрат олон гишүүнтийг гурван хуваагчид хуваахад гарсан үлдэгдлийг хүснэгтэд өгчээ.{T(('Хуваагч', 'Үлдэгдэл'))}$x + b$ хэлбэрийн өөр нэг хуваагчид хуваахад мөн ${u}$ үлдэнэ. Тэр хуваагчийг олоорой.",
             f"The table gives the remainders when a quadratic polynomial $f(x)$ is divided by three divisors.{T(('Divisor', 'Remainder'))}Another divisor of the form $x + b$ also leaves the remainder ${u}$. Find this divisor.",
             dv(r), [w(dv(-r), "zero-sign", "$x - c$ хуваагчид $f(c)$ үлдэнэ. Тэмдгээ шалгаарай.", "The divisor $x - c$ leaves $f(c)$. Check the sign."),
                     w(dv(m), "axis", "Энэ нь параболын тэгш хэмийн тэнхлэгт харгалзах хуваагч.", "This divisor belongs to the axis of symmetry of the parabola."),
                     w(dv(far), "wrong-side", "Тэгш хэмийн тэнхлэгээс хоёр тийш ижил зайд байх ёстой.", "The two numbers must be at the same distance from the axis of symmetry.")],
             (f"Үлдэгдлүүд нь функцийн утгууд: $f({p}) = f({q}) = {v}$. Тиймээс параболын тэгш хэмийн тэнхлэг $x = {m}$. $x = {s}$ тоо тэнхлэгээс ${gap}$ нэгж зайтай. Нөгөө талд нь ижил зайд $x = {r}$ байна, $f({r}) = f({s}) = {u}$. Хуваагч нь {dv(r)}.",
              f"The remainders are values of the function: $f({p}) = f({q}) = {v}$. So the axis of symmetry of the parabola is $x = {m}$. The number $x = {s}$ is at distance ${gap}$ from the axis. At the same distance on the other side is $x = {r}$, and $f({r}) = f({s}) = {u}$. The divisor is {dv(r)}."),
             ("Үлдэгдэл бүр функцийн нэг утга. Квадрат функцийн график тэгш хэмтэй.", "Every remainder is a value of the function. The graph of a quadratic function is symmetric."), [f"Eq(rem({e}, x - ({r}), x), {u})", f"Eq(rem({e}, x - ({s}), x), {u})", f"Eq(rem({e}, x - ({p}), x), rem({e}, x - ({q}), x))"])


@D.kind("figure", 2, [(-1, -2, 1, 1, 1), (-2, -2, 1, 3, Q(1, 2)), (2, -1, 3, 1, Q(-1, 2))])
def _(v, p, q, r, c):
    e = sp.expand(v + c * (x - p) * (x - q) * (x - r))
    a = -v
    f = fn(e)
    y0 = e.subs(x, 0)
    d1, d2 = pl(x - p), pl(x - q)
    return P(f"Зурагт $y = f(x)$ олон гишүүнтийн график өгчээ. $f(x)$ дээр ямар тоо нэмбэл гарсан олон гишүүнт $({d1})$ ба $({d2})$-д хоёуланд нь үлдэгдэлгүй хуваагдах вэ?",
             f"The figure shows the graph of a polynomial $y = f(x)$. What number must be added to $f(x)$ so that the result is divisible by both $({d1})$ and $({d2})$?",
             n(a), [w(v, "sign", f"Энэ бол $f({p})$ ба $f({q})$-ийн утга. Нийлбэр $0$ болохын тулд эсрэг тоог нэмнэ.", f"That is the value of $f({p})$ and $f({q})$. The opposite number must be added to make $0$."), w(-y0, "constant", "$y$ тэнхлэг дээрх утгыг ашиглажээ. Энд хуваагчид $x$ биш.", "This uses the value on the $y$-axis, but the divisors are not $x$."),
                    w(-2 * v, "added-twice", "Хоёр хуваагчид ижил нэг тоо тохирно, хоёр удаа нэмэхгүй.", "One number works for both divisors. It is not added twice."), w(-e.subs(x, -p), "zero-sign", f"$({d1})$ хуваагчийг тэг болгох тоо ${p}$.", f"The divisor $({d1})$ is zero at ${p}$."), w(p + q, "zeros-added", "Язгуурууд биш, функцийн утга хэрэгтэй.", "The values of the function are needed, not the zeros.")],
             (f"Нэмэх тоог $t$ гэе. $f({p}) + t = 0$, $f({q}) + t = 0$ байх ёстой. Зургаас $f({p}) = f({q}) = {v}$ тул $t = {a}$.", f"Call the number $t$. We need $f({p}) + t = 0$ and $f({q}) + t = 0$. The figure gives $f({p}) = f({q}) = {v}$, so $t = {a}$."),
             (f"Хуваагчдыг тэг болгох хоёр $x$ дээр графикийн өндрийг уншаарай.", "Read the height of the graph at the two values of $x$ that make the divisors zero."), [f"Eq(rem({e} + ({a}), expand((x - ({p}))*(x - ({q}))), x), 0)"], fig=plane(x=(-5, 5), y=(-6, 6), paths=curve(f, (-5, 5), (-6, 6))))


@D.kind("open", 2, [(5,), (6,), (7,)])
def _(N):
    T = [t for t in permutations(range(1, N + 1), 3) if t[0] - t[1] + t[2] == 0]
    c = len(T)
    mids = [sum(1 for t in T if t[1] == b) for b in range(1, N + 1)]
    ps = ",\\ $ $".join(f"{a} + {b} = {a+b}" for a in range(1, N) for b in range(a + 1, N) if a + b <= N)
    one = len([t for t in permutations(range(1, N + 1), 3) if sum(t) % 2 == 0])
    return P(f"$1$-ээс ${N}$ хүртэлх цифрүүдээс гурван өөр цифрийг $\\square x^2 + \\square x + \\square$ бичлэгийн нүднүүдэд бичнэ. Гарсан олон гишүүнт $(x + 1)$-д үлдэгдэлгүй хуваагддаг байхаар хэдэн янзаар бичиж болох вэ?",
             f"Three different digits from $1$ to ${N}$ are written in the boxes of $\\square x^2 + \\square x + \\square$. In how many ways can this be done so that the polynomial is divisible by $(x + 1)$?",
             n(c), [w(c // 2, "order-ignored", "Захын хоёр цифрийн байрыг сольход өөр олон гишүүнт гарна.", "Exchanging the first and the last digit gives another polynomial."), w(3 * c, "wrong-place", "Нийлбэр нь зөвхөн дунд нүдэнд байж болно.", "The sum can stand only in the middle box."),
                    w(0, "sum-of-coefficients", "Энэ бол $(x - 1)$-ийн тухай хариу: эерэг коэффициентүүдийн нийлбэр $0$ болохгүй. Энд $x = -1$-ийг орлуулна.", "That is the answer for $(x - 1)$: positive coefficients never add to $0$. Here $x = -1$ is put in."), w(c + 2, "equal-digits", "Цифрүүд өөр хоорондоо ялгаатай байх ёстой.", "The digits must be different.")],
             (f"$ax^2 + bx + c$ олон гишүүнтэд $x = -1$-ийг орлуулбал $a - b + c = 0$, өөрөөр хэлбэл $b = a + c$. Өөр хоёр цифрийн нийлбэр нь ${N}$-аас ихгүй хосууд: ${ps}$. Ийм ${c // 2}$ хос бий. Хос бүрд $a$, $c$-г $2$ янзаар байрлуулах тул ${c // 2} \\cdot 2 = {c}$.",
              f"Put $x = -1$ in $ax^2 + bx + c$: $a - b + c = 0$, so $b = a + c$. The pairs of different digits with a sum of at most ${N}$ are ${ps}$. There are ${c // 2}$ of them. In each pair $a$ and $c$ can be placed in $2$ ways, so ${c // 2} \\cdot 2 = {c}$."),
             ("$(x + 1)$-д хуваагдах нөхцөлийг гурван цифрээр бичээрэй.", "Write the condition for divisibility by $(x + 1)$ with the three digits."), [f"Eq({'+'.join(map(str, mids))}, {c})"])


@D.kind("figure", 3, [((2, -3), (1, 0, 1), Q(1, 2)), ((3, 4), (1, -1, 1), Q(1, 2)), ((2, -5), (1, 1, 1), Q(1, 5))])
def _(l, q, sc):
    e = sp.expand((l[0] * x + l[1]) * (q[0] * x**2 + q[1] * x + q[2]))
    z = Q(-l[1], l[0])
    assert len(sp.real_roots(sp.Poly(e, x))) == 1
    lo = sp.floor(z)
    c0, cn = abs(e.subs(x, 0)), sp.LC(e, x)
    cand = sorted({Q(s * a, b) for a in sp.divisors(c0) for b in sp.divisors(cn) for s in (1, -1)})
    ins = [c for c in cand if lo < c < lo + 1]
    assert z in ins
    test = [c for c in ins if c != z]
    f = fn(e)
    Y = (-10, 6) if min(f(i / 10) for i in range(0, 20)) < -8 else (-8, 8)
    insx = ",\\ ".join(rat(c) for c in ins)
    more = (f" Эдгээрийг орлуулж шалгахад $f\\left({rat(z)}\\right) = 0$.", f" Putting them in shows $f\\left({rat(z)}\\right) = 0$.") if test else (f" Орлуулж шалгахад $f\\left({rat(z)}\\right) = 0$.", f" Putting it in confirms $f\\left({rat(z)}\\right) = 0$.")
    return P(f"$f(x) = {pl(e)}$ функцийн график зурагт өгөгдсөн. Функц ганц бодит язгууртай бөгөөд тэр нь рационал тоо. Язгуурыг олоорой.",
             f"The figure shows the graph of $f(x) = {pl(e)}$. The function has only one real zero, and it is a rational number. Find this zero.",
             n(z), [w(1 / z, "inverted", "Хуваарь, хүртвэрийг сольжээ: хүртвэр нь сул гишүүний, хуваарь нь тэргүүлэх коэффициентийн хуваагч.", "The fraction is upside down: the numerator divides the constant term and the denominator divides the leading coefficient."), w(-z, "sign", "График $x$ тэнхлэгийг аль талд нь огтолж байгааг хараарай.", "See on which side of the origin the graph crosses the $x$-axis."),
                    w(Q(2 * lo + 1, 2) if Q(2 * lo + 1, 2) != z else z + Q(1, 2), "guess", "Энэ тоог орлуулж шалгаарай: $0$ гарахгүй.", "Put this number in: the result is not $0$."), w(lo if z > 0 else lo + 1, "nearest-integer", "График бүхэл тоон цэг дээр огтлохгүй байна.", "The graph does not cross at an integer.")],
             (f"Рационал язгуурын хүртвэр ${c0}$-ийн, хуваарь ${cn}$-ийн хуваагч байна. Графикаас язгуур ${lo}$ ба ${lo+1}$-ийн хооронд байна. {'Энэ завсарт орох боломжит тоонууд:' if test else 'Энэ завсарт орох боломжит тоо нь зөвхөн'} ${insx}$.{more[0]}",
              f"The numerator of a rational zero divides ${c0}$ and the denominator divides ${cn}$. The graph shows that the zero lies between ${lo}$ and ${lo+1}$. {'The possible numbers in this interval are' if test else 'The only possible number in this interval is'} ${insx}$.{more[1]}"),
             ("Рационал язгуурын теоремоор боломжит тоонуудыг бичээд, графикаар шүүгээрэй.", "List the possible numbers with the rational root theorem and use the graph to narrow them down."), [f"Eq(({e}).subs(x, Rational({z.p},{z.q})), 0)"], fig=plane(x=(-6, 6), y=Y, yStep=2, paths=curve(f, (-6, 6), Y)))


@D.kind("multi-step", 3, [(2, 3), (3, -4), (-1, -5)])
def _(r, t):
    d = -(r**2 + t * r)
    c = -(r**3 + t * r)
    k = r**3 - r**2
    assert [v for v in sp.real_roots(sp.Poly(x**3 - x**2 - k, x))] == [r]
    T = sp.symbols("T")
    con = lambda c: ("+ " if c > 0 else "- ") + str(abs(c))
    q = sp.quo(x**3 - x**2 - k, x - r, x)
    return P(f"$f(x) = x^3 + tx {con(c)}$ ба $g(x) = x^2 + tx {con(d)}$ олон гишүүнтүүд нийтлэг бодит язгууртай. $t$-г олоорой.",
             f"The polynomials $f(x) = x^3 + tx {con(c)}$ and $g(x) = x^2 + tx {con(d)}$ have a real zero in common. Find $t$.",
             n(t), [w(r, "zero-for-parameter", "Энэ бол нийтлэг язгуур. Түүнийг $g(x) = 0$-д орлуулж $t$-г олно.", "That is the common zero. Put it in $g(x) = 0$ to find $t$."), w(-t, "sign", "Орлуулгын дараах тэмдгүүдээ шалгаарай.", "Check the signs after substituting."),
                    w(Q(-(r**2 - d), r) if Q(-(r**2 - d), r) != t else t + 1, "constant-sign", "Сул гишүүний тэмдгийг буруу авчээ.", "The sign of the constant term was taken wrongly."), w(t + r, "added", "Язгуурыг орлуулаад тэгшитгэлийг дахин бодоорой.", "Put in the zero and solve the equation again.")],
             (f"Нийтлэг язгуур дээр $f(x) - g(x) = 0$. $t$-тэй гишүүд хасагдаж, ${pl(x**3 - x**2 - k)} = 0$, $({pl(x - r)})({pl(q)}) = 0$ болно. Хоёр дахь үржигдэхүүн бодит язгуургүй тул $x = {r}$. $g({r}) = 0$-ээс ${r*r} {'-' if r < 0 else '+'} {'' if abs(r) == 1 else abs(r)}t {con(d)} = 0$, $t = {t}$.",
              f"At the common zero $f(x) - g(x) = 0$. The terms with $t$ cancel: ${pl(x**3 - x**2 - k)} = 0$, $({pl(x - r)})({pl(q)}) = 0$. The second factor has no real zeros, so $x = {r}$. From $g({r}) = 0$: ${r*r} {'-' if r < 0 else '+'} {'' if abs(r) == 1 else abs(r)}t {con(d)} = 0$ and $t = {t}$."),
             ("Нийтлэг язгуур дээр хоёр функцийн ялгавар ч $0$ байна.", "At the common zero the difference of the two functions is $0$ too."), [f"Eq({r}**3 + ({t})*({r}) + ({c}), 0)", f"Eq(({r})**2 + ({t})*({r}) + ({d}), 0)", f"Eq(resultant(x**3 + ({t})*x + ({c}), x**2 + ({t})*x + ({d}), x), 0)"])


@D.kind("multi-step", 3, [(1, 8, 20), (1, 10, 30), (2, 12, 25)])
def _(a, b, c):
    e = a * x**4 - b * x**2 + c
    u = Q(b, 2 * a)
    m = c - a * u**2
    f = fn(e)
    assert min(f(i / 1000) for i in range(-4000, 4001)) >= float(m) - 1e-9 and e.subs(x, sp.sqrt(u)) == m
    sq = f"{'' if a == 1 else a}(c^2 - {rat(u)})^2 + {rat(m)}"
    ec = pl(e).replace("x", "c")
    lead = "" if a == 1 else str(a)
    return P(f"$f(x) = {pl(e)}$ олон гишүүнтийг $x - c$-д хуваана. Энд $c$ нь дурын бодит тоо. Гарч болох хамгийн бага үлдэгдлийг олоорой.",
             f"The polynomial $f(x) = {pl(e)}$ is divided by $x - c$, where $c$ can be any real number. Find the least possible remainder.",
             n(m), [w(0, "zero-assumed", "Энэ олон гишүүнт тэг болдоггүй, тиймээс $0$ үлдэхгүй.", "This polynomial is never zero, so the remainder is never $0$."), w(c, "at-zero", "Энэ бол $c = 0$ үеийн үлдэгдэл. Үүнээс бага утга бий.", "That is the remainder for $c = 0$. There are smaller values."),
                    w(u, "place-for-value", "Энэ бол хамгийн бага утга гарах $c^2$, үлдэгдэл биш.", "That is the $c^2$ that gives the least value, not the remainder."), w(e.subs(x, 1), "one-trial", "Энэ бол $c = 1$ үеийн үлдэгдэл. Илүү бага утга бий.", "That is the remainder for $c = 1$. There is a smaller one."), w(m - c, "constant-dropped", "Сул гишүүнийг нэмэхээ мартжээ.", "The constant term has been left out.")],
             (f"Үлдэгдэл $f(c) = {ec}$. $c^2$-ийг нэг хувьсагч гэж үзэж бүтэн квадрат ялгавал ${sq}$. Квадрат сөрөг биш тул хамгийн бага утга ${rat(m)}$ бөгөөд $c^2 = {rat(u)}$ үед гарна.",
              f"The remainder is $f(c) = {ec}$. Treat $c^2$ as one variable and complete the square: ${sq}$. A square is never negative, so the least value is ${rat(m)}$, reached when $c^2 = {rat(u)}$."),
             ("Безугийн теоремоор үлдэгдлийг $c$-ээр бичээд, бүтэн квадрат ялгаарай.", "Write the remainder in terms of $c$ with the remainder theorem and complete the square."), [f"Eq(expand({a}*(x**2 - Rational({u.p},{u.q}))**2 + {m}), {e})"])


@D.kind("multi-step", 3, [((1, 2, -3),), ((1, -2, 3),), ((-1, -2, 3),)])
def _(z):
    e = sp.expand(sp.prod([x - r * y for r in z]))

    def two(e):
        p = sp.Poly(e, x, y)
        out = ""
        for (i, j), c in sorted(p.terms(), key=lambda t: -t[0][0]):
            a = abs(c)
            b = ("" if a == 1 else str(a)) + ("" if i == 0 else "x" if i == 1 else f"x^{i}") + ("" if j == 0 else "y" if j == 1 else f"y^{j}")
            out += (("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")) + b
        return out
    br_ = lambda r: f"(x {'-' if r > 0 else '+'} {'' if abs(r) == 1 else abs(r)}y)"
    g = lambda zz: "$" + "".join(br_(r) for r in zz) + "$"
    r0 = z[0]
    q = sp.cancel(e / (x - r0 * y))
    s = "y" if r0 == 1 else "-y"
    al = [w(g([-r for r in z]), "signs", "$x = ry$ үед тэг болдог бол үржигдэхүүн нь $x - ry$.", "If the expression is zero at $x = ry$, the factor is $x - ry$."), w(f"${br_(r0)}({two(q)})$", "stopped-early", "Гурван гишүүнт үржигдэхүүн цааш задарна.", "The trinomial factor can be factored further."),
          w(g([z[0], -z[1], -z[2]]), "signs", "Гурван гишүүнтийн задаргааны тэмдгийг шалгаарай.", "Check the signs in the factoring of the trinomial."), w("$" + "".join(br_(r).replace("y", "") if abs(r) != 1 else br_(r).replace("y", "1") for r in z) + "$", "y-lost", "$y$ алга болжээ.", "The $y$ has been lost.")]
    return P(f"${two(e)}$ олон гишүүнт $x = {s}$ үед $0$ болно. Олон гишүүнтийг гурван шугаман үржигдэхүүнд задлаарай.",
             f"The polynomial ${two(e)}$ is $0$ when $x = {s}$. Factor it into three linear factors.",
             g(z), al, (f"$y$-ийг тоо гэж үзвэл $x = {s}$ нь язгуур, иймд ${br_(r0)}$ нь үржигдэхүүн. Хуваавал ногдвор ${two(q)}$ гарна. Энэ нь ${br_(z[1])}{br_(z[2])}$ гэж задарна.",
                        f"Treat $y$ as a number: $x = {s}$ is a zero, so ${br_(r0)}$ is a factor. Division gives the quotient ${two(q)}$, which factors as ${br_(z[1])}{br_(z[2])}$."),
             ("$y$-ийг тогтмол тоо гэж бодоод Безугийн теоремын мөрдлөгөөг ашиглаарай.", "Treat $y$ as a constant and use the factor theorem."), [f"Eq(expand({'*'.join(f'(x - ({r})*y)' for r in z)}), {e})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Адилтгал ба бүтэц", "Identities and structure"),
         ("Кубын томьёо, квадратын ялгавар, бүтэн кубыг харж таниарай.", "Look for the cube formulas, the difference of squares and a complete cube."),
         ("Урт тооцооны оронд олон гишүүнтийн бүтцийг ашиглах.", "Use the structure of a polynomial instead of long working."),
         ("$a^3 + b^3 = (a + b)(a^2 - ab + b^2)$, $a^3 - b^3 = (a - b)(a^2 + ab + b^2)$.", "$a^3 + b^3 = (a + b)(a^2 - ab + b^2)$, $a^3 - b^3 = (a - b)(a^2 + ab + b^2)$."))


@E.kind("stripped-drill", 1, [(1, -5, 25, 5), (1, 4, 16, -4), (2, -6, 9, 3)])
def _(a, b, c, t):
    q = a * a * x**2 + b * x + c
    e = sp.Poly(sp.expand((a * x + t) * q), x)
    assert len(e.terms()) == 2
    lead = "" if a == 1 else str(a)
    return P(f"$({lead}x + t)({pl(q)})$ үржвэрийн хаалтыг нээж, төсөөтэй гишүүдийг нэгтгэхэд ердөө хоёр гишүүн үлджээ. $t$ тоо тэг биш бол $t$-г олоорой.",
             f"When $({lead}x + t)({pl(q)})$ is expanded and like terms are combined, only two terms are left. $t$ is a number other than zero. Find $t$.",
             n(t), [w(-t, "sign", "Ийм $t$ үед дунд гишүүд хоорондоо хасагдахгүй, нэмэгдэнэ.", "With this $t$ the middle terms add up instead of cancelling."), w(b, "middle-coefficient", "Энэ бол гурван гишүүнтийн дунд коэффициент.", "That is the middle coefficient of the trinomial."),
                    w(c, "constant", "Энэ бол гурван гишүүнтийн сул гишүүн, $t$-ийн квадрат.", "That is the constant term of the trinomial, the square of $t$."), w(t**3, "cube", "Энэ бол үржвэрийн сул гишүүн, $t$-ийн куб.", "That is the constant term of the product, the cube of $t$.")],
             (f"$x^2$-ын коэффициент ${a*a}t {'-' if b*a < 0 else '+'} {abs(a*b)}$, $x$-ийнх ${'-' if b < 0 else ''}{abs(b)}t + {a*c}$. Хоёулаа $0$ байх нь $t = {t}$ үед л биелнэ. Үржвэр нь ${pl(e.as_expr())}$.".replace("$1t", "$t"),
              f"The coefficient of $x^2$ is ${a*a}t {'-' if b*a < 0 else '+'} {abs(a*b)}$ and that of $x$ is ${'-' if b < 0 else ''}{abs(b)}t + {a*c}$. Both are $0$ only when $t = {t}$. The product is ${pl(e.as_expr())}$.".replace("$1t", "$t")),
             ("Кубын нийлбэр эсвэл ялгаврын томьёотой жишээрэй.", "Compare with the formula for the sum or the difference of cubes."), [f"Eq(expand(({a}*x + ({t}))*({q})), {e.as_expr()})", f"Eq({a*a}*({t}) + ({a*b}), 0)", f"Eq({b}*({t}) + {a*c}, 0)"])


def cut_cube(X, a, lx, la):
    s = X + a
    from bank_kit import _DEPTH as D_
    f = lambda u, v, z: (u + v * D_[0], v * D_[1] + z)
    more = {"f1": f(X, 0, 0), "f2": f(X, 0, s), "g1": f(0, 0, X), "g2": f(s, 0, X), "t2": f(X, s, s), "s1": f(s, X, 0), "s2": f(s, X, s), "t1": f(0, X, s), "r2": f(s, s, X),
            "n1": (X / 2, -.35), "n2": (X + a / 2, -.35), "n3": (-.4 - .09 * len(la), X + a / 2), "n4": (-.35, X / 2)}
    ex = [seg("f1", "f2"), seg("f2", "t2"), seg("g1", "g2"), seg("g2", "r2"), seg("s1", "s2"), seg("s2", "t1"), note("n1", lx), note("n2", la), note("n3", la), note("n4", lx)]
    return box_fig(s, s, s, extra=ex, more=more, height=200)


@E.kind("figure", 2, [(2,), (1,), (3,)])
def _(a):
    v = sp.expand((x + a) ** 3 - x**3 - a**3)
    A_ = lambda e: f"${pl(e)}$"
    k = "" if a == 1 else str(a)
    return P(f"Ирмэг нь $x + {a}$ см, $x > {a}$ байх кубыг зурагт үзүүлснээр гурван тийш нь нэг нэг зүсэж, $8$ хэсэгт хуваажээ. Хэсгүүдийн дотор хоёр куб бий. Куб биш хэсгүүдийн нийт эзэлхүүнийг (см³) $x$-ээр илэрхийлж, стандарт хэлбэрт бичээрэй.",
             f"A cube of edge $x + {a}$ cm, where $x > {a}$, is cut once in each of the three directions, as in the figure, into $8$ blocks. Two of the blocks are cubes. Write the total volume (cm³) of the blocks that are not cubes in terms of $x$, in standard form.",
             A_(v), [w(A_(a * x**2 + a * a * x), "one-of-each", "Хоёр төрлийн хэсгээс нэг нэгийг л нэмжээ. Төрөл бүрээс $3$ байгаа.", "Only one block of each kind has been added. There are $3$ of each."), w(A_(v + a**3), "small-cube-left", "Жижиг кубыг хасаагүй байна.", "The small cube has not been taken away."),
                      w(A_(3 * a * x**2), "one-kind", "Нэг төрлийн хэсгийг л тооцжээ.", "Only one kind of block has been counted."), w(A_(x**3 + v), "big-cube-left", "Том кубыг хасаагүй байна.", "The larger cube has not been taken away.")],
             (f"$3$ хэсэг нь $x$, $x$, ${a}$ см ирмэгтэй, эзэлхүүн нь ${k}x^2$. $3$ хэсэг нь $x$, ${a}$, ${a}$ см ирмэгтэй, эзэлхүүн нь ${'' if a == 1 else a*a}x$. Нийлбэр ${pl(v)}$. Энэ нь $(x + {a})^3 - x^3 - {a**3}$-тай тэнцүү.",
              f"$3$ blocks have edges $x$, $x$ and ${a}$ cm and volume ${k}x^2$. $3$ blocks have edges $x$, ${a}$ and ${a}$ cm and volume ${'' if a == 1 else a*a}x$. The sum is ${pl(v)}$. It is equal to $(x + {a})^3 - x^3 - {a**3}$."),
             ("Куб биш $6$ хэсэг хоёр төрөл. Төрөл бүрийн ирмэгүүдийг бичээрэй.", "The $6$ blocks that are not cubes are of two kinds. Write the edges of each kind."), [f"Eq(expand((x+{a})**3 - x**3 - {a}**3), {v})", f"Eq(3*x*x*{a} + 3*x*{a}*{a}, {v})"], fig=cut_cube(3.0, 1.5 if a < 3 else 2, "x", str(a)))


@E.kind("multi-step", 2, [(10, 3, 1), (20, 1, -1), (20, 3, 1)])
def _(a, b, s):
    N = a**3 + s * b**3
    p, q = a + s * b, a * a - s * a * b + b * b
    assert p * q == N and sp.isprime(p) and sp.isprime(q)
    op, ip = ("+", "-") if s > 0 else ("-", "+")
    pr = lambda *v: "$" + ",\\ ".join(big_(k) for k in v) + "$"
    return P(f"${big_(N)}$ нь хоёр анхны тооны үржвэр. Кубын томьёо ашиглан тэр хоёр тоог олоорой.", f"${big_(N)}$ is the product of two prime numbers. Use a formula for cubes to find these two numbers.",
             pr(p, q), [w(pr(p, a * a + s * a * b + b * b), "middle-sign", "Дунд гишүүний тэмдэг буруу: шугаман үржигдэхүүнийхтэй эсрэг байх ёстой.", "The sign of the middle term is wrong: it is opposite to the sign in the linear factor."), w(pr(a - s * b, a * a + s * a * b + b * b), "wrong-formula", f"Энэ нь ${a}^3 {ip} {b}^3$-ийн задаргаа.", f"That is the factoring of ${a}^3 {ip} {b}^3$."),
                         w(pr(p, a * a + b * b), "middle-missing", "Дунд гишүүн орхигджээ.", "The middle term is missing.")],
             (f"${big_(N)} = {a}^3 {op} {b}^3 = ({a} {op} {b})({a}^2 {ip} {a} \\cdot {b} + {b}^2)$. Эндээс ${p}$ ба ${a*a} {ip} {a*b} + {b*b} = {q}$.", f"${big_(N)} = {a}^3 {op} {b}^3 = ({a} {op} {b})({a}^2 {ip} {a} \\cdot {b} + {b}^2)$. This gives ${p}$ and ${a*a} {ip} {a*b} + {b*b} = {q}$."),
             (f"${big_(N)}$-д ойрхон бүтэн куб хэд вэ?", f"What perfect cube is close to ${big_(N)}$?"), [f"Eq({p}*{q}, {N})", f"isprime({p})", f"isprime({q})"])


def big_(v):
    return f"{v:,}".replace(",", "\\,") if v >= 10000 else str(v)


@E.kind("multi-step", 3, [("+", 2, 4), ("-", 3, 9), ("+", 1, 1)])
def _(op, r, _c):
    if _c == 1:  # leading 2x
        S_, D_ = 4 * x**2 + 2 * x + 1, 2 * x - 1
    elif op == "+":
        S_, D_ = x**2 + r * x + r * r, x - r
    else:
        S_, D_ = x**2 - r * x + r * r, x + r
    a = sp.expand(S_ * D_)
    Pp, Qq = sp.expand((S_ + D_) / 2), sp.expand((S_ - D_) / 2)
    same(Pp**2 - Qq**2, a)
    m = sp.Poly(a, x)
    A_ = lambda e: f"${pl(e)}$"
    c = a.subs(x, 0)
    ld = a - c
    return P(f"$P(x) + Q(x) = {pl(S_)}$, $P(x) - Q(x) = {pl(D_)}$. $(P(x))^2 - (Q(x))^2$ олон гишүүнтийг стандарт хэлбэрт бичээрэй.",
             f"$P(x) + Q(x) = {pl(S_)}$ and $P(x) - Q(x) = {pl(D_)}$. Write the polynomial $(P(x))^2 - (Q(x))^2$ in standard form.",
             A_(a), [w(A_(ld - c), "sign", "Сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant term."), w(A_(S_ + D_), "added", "Энэ бол $2P(x)$. Квадратын ялгаварт хоёр илэрхийллийг үржүүлнэ.", "That is $2P(x)$. For the difference of squares the two expressions are multiplied."),
                      w(A_(S_ - D_), "subtracted", "Энэ бол $2Q(x)$.", "That is $2Q(x)$."), w(A_(ld + D_.coeff(x, 1) * x + c), "middle-left", "Дунд гишүүд бүгд хасагдах ёстой.", "All the middle terms must cancel.")],
             (f"Квадратын ялгаврын адилтгалаар $(P(x))^2 - (Q(x))^2 = (P(x) - Q(x))(P(x) + Q(x)) = ({pl(D_)})({pl(S_)})$. Энэ нь кубын томьёо тул ${pl(a)}$.",
              f"By the difference of squares $(P(x))^2 - (Q(x))^2 = (P(x) - Q(x))(P(x) + Q(x)) = ({pl(D_)})({pl(S_)})$. This is a cube formula, so the result is ${pl(a)}$."),
             ("$P(x)$, $Q(x)$-ийг тус тусад нь олох шаардлагагүй.", "There is no need to find $P(x)$ and $Q(x)$."), [f"Eq(expand(({S_})*({D_})), {a})", f"Eq(expand(({Pp})**2 - ({Qq})**2), {a})"])


@E.kind("multi-step", 3, [(20,), (12,), (30,)])
def _(N):
    s = sum(3 * k * k - 3 * k + 1 for k in range(1, N + 1))
    assert s == N**3
    last = 3 * N * N - 3 * N + 1
    return P(f"$1,\\ 7,\\ 19,\\ 37,\\ \\ldots$ дарааллын $n$ дэх гишүүн $3n^2 - 3n + 1$. $n^3 - (n - 1)^3$ илэрхийллийн хаалтыг нээж, дарааллын эхний ${N}$ гишүүний нийлбэрийг олоорой.",
             f"In the sequence $1,\\ 7,\\ 19,\\ 37,\\ \\ldots$ the term with number $n$ is $3n^2 - 3n + 1$. Expand $n^3 - (n - 1)^3$ and use it to find the sum of the first ${N}$ terms of the sequence.",
             f"${big_(s)}$", [w(f"${big_(last)}$", "last-term", f"Энэ бол ${N}$ дахь гишүүн, нийлбэр биш.", f"That is term number ${N}$, not the sum."), w(f"${big_((N-1)**3)}$", "one-less", "Нэг гишүүн дутуу нэмжээ.", "One term too few has been added."),
                               w(f"${big_(N * (1 + last) // 2)}$", "arithmetic-formula", "Энэ дараалал арифметик прогресс биш: ялгаврууд нь $6$, $12$, $18$.", "This is not an arithmetic sequence: the differences are $6$, $12$, $18$."), w(f"${big_((N+1)**3)}$", "one-more", "Нэг гишүүн илүү нэмжээ.", "One term too many has been added.")],
             (f"$n^3 - (n - 1)^3 = 3n^2 - 3n + 1$ тул гишүүн бүр хоёр дараалсан кубын ялгавар: $(1^3 - 0^3) + (2^3 - 1^3) + \\ldots + ({N}^3 - {N-1}^3)$. Дундах кубууд бүгд хасагдаж, ${N}^3 = {big_(s)}$ үлдэнэ.",
              f"$n^3 - (n - 1)^3 = 3n^2 - 3n + 1$, so every term is the difference of two consecutive cubes: $(1^3 - 0^3) + (2^3 - 1^3) + \\ldots + ({N}^3 - {N-1}^3)$. All the cubes in between cancel and ${N}^3 = {big_(s)}$ is left."),
             ("Эхний гурван гишүүнийг кубуудын ялгавар болгож бичээд нэмээрэй.", "Write the first three terms as differences of cubes and add them."), [f"Eq(summation(3*n**2 - 3*n + 1, (n, 1, {N})), {s})", "Eq(expand(n**3 - (n-1)**3), 3*n**2 - 3*n + 1)"])


@E.kind("multi-step", 3, [(11, 2), (5, -1), (20, 3)])
def _(c, b):
    """x = cbrt(c) - b; (x+b)^3 - b^3."""
    e = sp.expand((x + b) ** 3 - b**3)
    v = c - b**3
    assert abs(float(e.subs(x, sp.cbrt(c) - b)) - v) < 1e-9
    rt = R(c, 3)
    xs = f"{rt} {'-' if b > 0 else '+'} {abs(b)}"
    br_ = f"(x {'+' if b > 0 else '-'} {abs(b)})^3"
    return P(f"$x = {xs}$ бол ${pl(e)}$ илэрхийллийн утгыг олоорой.", f"$x = {xs}$. Find the value of ${pl(e)}$.",
             n(v), [w(c, "constant-forgotten", f"Энэ бол ${br_}$-ийн утга. Илэрхийлэлд нэг тогтмол тоо дутуу байгаа.", f"That is the value of ${br_}$. The expression lacks a constant term."), w(c + b**3, "sign", "Тогтмол тоог буруу тэмдэгтэй авчээ.", "The constant was taken with the wrong sign."),
                    w(c - abs(b), "not-cubed", f"${abs(b)}$-ийн кубыг биш, өөрийг нь хасчээ." if b != -1 else "Тогтмол тоог буруу тэмдэгтэй авчээ.", f"${abs(b)}$ was subtracted instead of its cube." if b != -1 else "The constant was taken with the wrong sign."), w(c - b**2 - 1, "square", "Бүтэн кубын сул гишүүнийг шалгаарай.", "Check the constant term of the complete cube."), w(c + 3, "arithmetic", "Бүтэн кубын сул гишүүнийг шалгаарай.", "Check the constant term of the complete cube.")],
             (f"${br_} = {pl(sp.expand((x+b)**3))}$ тул ${pl(e)} = {br_} {'-' if b > 0 else '+'} {abs(b)**3}$. $x {'+' if b > 0 else '-'} {abs(b)} = {rt}$, куб нь ${c}$. Утга ${c} {'-' if b > 0 else '+'} {abs(b)**3} = {v}$.",
              f"${br_} = {pl(sp.expand((x+b)**3))}$, so ${pl(e)} = {br_} {'-' if b > 0 else '+'} {abs(b)**3}$. Here $x {'+' if b > 0 else '-'} {abs(b)} = {rt}$ and its cube is ${c}$. The value is ${c} {'-' if b > 0 else '+'} {abs(b)**3} = {v}$."),
             (f"Илэрхийллийг ${br_}$-ийн хаалтыг нээсэн хэлбэртэй жишээрэй.", f"Compare the expression with the expansion of ${br_}$."), [f"Eq(expand((x + ({b}))**3 - ({b})**3), {e})", f"Eq({c} - ({b})**3, {v})"])


@E.kind("find-the-mistake", 3, [(3, -1), (2, 1), (5, -1)])
def _(a, s):
    e = x**3 + s * a**3
    lin_ = x + s * a
    tri = x**2 - s * a * x + a * a
    wrong = lin_ * (x - s * a) ** 2
    d = sp.expand(wrong - e)
    same(d, -s * a * x * lin_)
    op, ip = ("+", "-") if s > 0 else ("-", "+")
    T = lambda h: table([h[0], h[1]], [["$1$", f"$({pl(lin_)})({pl(tri)})$"], ["$2$", f"$({pl(lin_)})(x {ip} {a})^2$"]])
    f = lambda c, z: f"${fc(c, z)}$"
    r = -s * a
    c = -s * a
    return P(f"Сараа ${pl(e)}$ олон гишүүнтийг хоёр алхмаар задалжээ.{T(('Алхам', 'Үр дүн'))}Хоёр дахь алхам буруу. Түүний эцсийн үржвэрээс ${pl(e)}$-ийг хасахад гарах олон гишүүнтийг олж, үржигдэхүүнд бүрэн задлаарай.",
             f"Saraa factored ${pl(e)}$ in two steps.{T(('Step', 'Result'))}The second step is wrong. Subtract ${pl(e)}$ from her final product and write the result completely factored.",
             f(c, [(0, 1), (r, 1)]), [w(f(-c, [(0, 1), (r, 1)]), "order", "Хасах дарааллыг сольжээ: түүний үржвэрээс хасна.", "The order was reversed: subtract from her product."), w(f(2 * c, [(0, 1), (r, 1)]), "doubled", f"Гурван гишүүнтэд дунд гишүүн нь аль хэдийн байгаа. Ялгавар нь дутуу хэсэг л байна.", "The trinomial already has one middle term. Only the missing part counts."),
                                       w(f(c, [(0, 1)]), "factor-forgotten", f"$({pl(lin_)})$ үржигдэхүүнийг орхижээ.", f"The factor $({pl(lin_)})$ has been left out."), w(f(c, [(0, 1), (-r, 1)]), "sign", "Шугаман үржигдэхүүний тэмдгийг шалгаарай.", "Check the sign in the linear factor.")],
             (f"$(x {ip} {a})^2 = x^2 {ip} {2*a}x + {a*a}$ нь ${pl(tri)}$-өөс ${pl(c*x)}$-ээр ялгаатай. Хоёулаа $({pl(lin_)})$-аар үржигдсэн тул ялгавар нь ${fc(c, [(0, 1), (r, 1)])}$.",
              f"$(x {ip} {a})^2 = x^2 {ip} {2*a}x + {a*a}$ differs from ${pl(tri)}$ by ${pl(c*x)}$. Both are multiplied by $({pl(lin_)})$, so the difference is ${fc(c, [(0, 1), (r, 1)])}$."),
             (f"$({pl(lin_)})$-ийг хаалтын өмнө гаргаад үлдсэн хоёр квадрат олон гишүүнтийг хасаарай.", f"Take out $({pl(lin_)})$ and subtract the two quadratic polynomials."), [f"Eq(expand(({wrong}) - ({e})), expand({c}*x*(x - ({r}))))"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Биет, дүрс дэх олон гишүүнт", "Polynomials in solids and figures"),
          ("Хэмжээг үсгээр бичиж, эзэлхүүн эсвэл уртыг олон гишүүнтээр илэрхийлнэ.", "Write the sizes with a letter and express the volume or the length as a polynomial."),
          ("Геометрийн хэмжээг олон гишүүнтээр илэрхийлж, задлах, хуваах аргаар бодох.", "Express a geometric quantity as a polynomial and solve by factoring or division."),
          ("Эзэлхүүний илэрхийллийг бичээд, нийтлэг үржигдэхүүн, адилтгал, мэдэгдэж буй язгуурыг хайна.", "Write the volume, then look for a common factor, an identity or a zero that is already known."))


@F_.kind("figure", 1, [(3, "x+2"), (4, "x+3"), (2, "2*x+1")])
def _(s, wd):
    wd = sp.sympify(wd)
    k = s * (s + 1) // 2
    v = sp.expand(k * x**2 * wd)
    face = [(0, 0), (s, 0)]
    for i in range(s):
        face += [(s - i, i + 1), (s - i - 1, i + 1)]
    lab = [None, None, "x"] + [None] * (2 * s)
    A_ = lambda e: f"${pl(e)}$"
    return P(f"Зурагт бетон шатыг харуулжээ. Шатны ${s}$ гишгүүр тус бүр $x$ дм өндөр, $x$ дм гүн, шатны өргөн ${pl(wd)}$ дм. Шатны эзэлхүүнийг (дм³) стандарт хэлбэрийн олон гишүүнтээр бичээрэй.",
             f"The figure shows concrete stairs. Each of the ${s}$ steps is $x$ dm high and $x$ dm deep, and the stairs are ${pl(wd)}$ dm wide. Write the volume (dm³) of the stairs as a polynomial in standard form.",
             A_(v), [w(A_(s * x**2 * wd), "one-layer", "Дээд гишгүүрүүдийн доорх хэсгийг тооцоогүй байна. Урд талыг $x$ талтай квадратуудад хуваагаарай.", "The part under the higher steps has not been counted. Cut the front into squares of side $x$."), w(A_(s * s * x**2 * wd), "full-block", "Энэ бол шат биш, бүтэн параллелепипедийн эзэлхүүн.", "That is the volume of the full block, not of the stairs."),
                      w(A_(Q(s * s, 2) * x**2 * wd), "triangle", "Урд талыг гурвалжин гэж үзжээ. Шатны ирмэг шулуун биш.", "This takes the front to be a triangle, but its edge has steps."), w(A_(k * x**2 + wd), "added", "Суурийн талбайг өргөнөөр үржүүлнэ, нэмэхгүй.", "The area is multiplied by the width, not added.")],
             (f"Урд тал нь $x$ дм талтай ${' + '.join(str(i) for i in range(1, s+1))} = {k}$ квадратаас бүрдэх тул талбай нь ${k}x^2$ дм². Эзэлхүүн ${k}x^2({pl(wd)}) = {pl(v)}$ дм³.", f"The front consists of ${' + '.join(str(i) for i in range(1, s+1))} = {k}$ squares of side $x$ dm, so its area is ${k}x^2$ dm². The volume is ${k}x^2({pl(wd)}) = {pl(v)}$ dm³."),
             ("Урд талд $x$ талтай хэдэн квадрат багтах вэ?", "How many squares of side $x$ make up the front?"), [f"Eq(expand({k}*x**2*({wd})), {v})", f"Eq({k}, {s}*({s}+1)/2)"], fig=prism_fig(face, 4, labels=lab, depth_label=pl(wd), height=190))


@F_.kind("figure", 2, [("x+2",), ("x+4",), ("2*x+1",)])
def _(e):
    e = sp.sympify(e)
    v = sp.expand(e * (e**2 - x**2))
    c, fs = sp.factor_list(v)
    fs = sorted([f for f, k in fs for _ in range(k)], key=lambda f: (sp.LC(f, x), f.subs(x, 0)))
    tx = lambda c, fs: "$" + ("" if c == 1 else str(c)) + "".join(f"({pl(f)})" for f in fs) + "$"
    nxt = sp.expand(e**2 - x**2)
    E0, h0 = 4.0, 1.9 if sp.LC(e, x) == 1 else 1.7
    lo, hi = (E0 - h0) / 2, (E0 + h0) / 2
    more = {"a1": (lo, lo), "a2": (hi, lo), "a3": (hi, hi), "a4": (lo, hi), "a5": (E0 / 2, lo - .38)}
    ex = [polygon("a1", "a2", "a3", "a4", fill=True), seg("a1", "a2"), seg("a2", "a3"), seg("a3", "a4"), seg("a4", "a1"), note("a5", "x")]
    E3 = sp.expand(e**3)
    return P(f"Ирмэг нь ${pl(e)}$ см кубыг $x$ см талтай квадрат нүхээр урд талаас нь ар тал хүртэл нэвт өрөмджээ. Үлдсэн биеийн эзэлхүүнийг (см³) үржигдэхүүнд бүрэн задалж бичээрэй. Зураг масштабгүй.",
             f"A square hole with side $x$ cm is cut straight through a cube with edge ${pl(e)}$ cm, from the front face to the back face. Write the volume (cm³) of what is left, completely factored. Not to scale.",
             tx(c, fs), [w(f"${pl(E3 - x**3)}$", "cube-hole", f"Нүхний урт $x$ биш, ${pl(e)}$ см.", f"The hole is ${pl(e)}$ cm long, not $x$ cm."), w(f"${pl(e**2 - x**2)}$", "area-only", "Энэ бол урд талын үлдсэн талбай. Уртаар нь үржүүлээгүй.", "That is the area left on the front face. It still has to be multiplied by the length."),
                          w(f"$({pl(e)})^2 \\cdot x$", "wrong-size", "Энэ бол өөр биеийн эзэлхүүн. Кубаас нүхний эзэлхүүнийг хасна.", "That is the volume of another solid. Subtract the volume of the hole from the cube."), w(f"$({pl(e)})({pl(e - x)})^2$", "difference-squared", "Квадратуудын ялгаврыг ялгаврын квадраттай андуурчээ.", "The difference of squares has been taken for the square of the difference.")],
             (f"Кубын эзэлхүүнээс нүхнийхийг хасна: $({pl(e)})^3 - x^2({pl(e)}) = ({pl(e)})(({pl(e)})^2 - x^2)$. Хаалтан дотор квадратын ялгавар ${pl(nxt)}$ байна. Бүрэн задалбал {tx(c, fs)}.",
              f"Subtract the volume of the hole from the volume of the cube: $({pl(e)})^3 - x^2({pl(e)}) = ({pl(e)})(({pl(e)})^2 - x^2)$. The bracket holds a difference of squares, ${pl(nxt)}$. Completely factored: {tx(c, fs)}."),
             (f"Хоёр эзэлхүүнд ${pl(e)}$ нийтлэг байна.", f"Both volumes contain the factor ${pl(e)}$."), [f"Eq(expand(({e})**3 - x**2*({e})), expand({c}*{'*'.join(f'({f})' for f in fs)}))"], fig=box_fig(E0, E0, E0, labels=(pl(e), None, None), extra=ex, more=more, height=190))


@F_.kind("figure", 2, [(3, 6), (2, 5), (1, 4)])
def _(b, a):
    V = Q(a**3 - b**3, 3)
    assert V.q == 1 and Q(a - b, 3) * (a * a + a * b + b * b) == V
    pts, faces = pyramid3(4, a, a - b, top=b)
    return P(f"Зурагт квадрат суурьтай огтлогдсон пирамидыг харуулав. Доод суурийн тал $x$ см, дээд суурийн тал ${b}$ см, өндөр $x - {b}$ см, эзэлхүүн ${V}$ см³. $x$-ийг олоорой. Суурийн талууд $a$, $b$, өндөр $h$ бол огтлогдсон пирамидын эзэлхүүн $V = \\frac{{h}}{{3}}(a^2 + ab + b^2)$.",
             f"The figure shows a frustum of a pyramid with square bases. The side of the lower base is $x$ cm, the side of the upper base ${b}$ cm, the height $x - {b}$ cm and the volume ${V}$ cm³. Find $x$. A frustum with base sides $a$ and $b$ and height $h$ has the volume $V = \\frac{{h}}{{3}}(a^2 + ab + b^2)$.",
             n(a), [w(a - b, "height-for-side", "Энэ бол өндөр $h$.", "That is the height."), w(a**3, "root-forgotten", "Энэ бол $x^3$. Куб язгуурыг олоорой.", "That is $x^3$. Take the cube root."),
                    w(3 * V, "stopped-early", f"Энэ бол $x^3 - {b**3}$-ийн утга.", f"That is the value of $x^3 - {b**3}$."), w(a + 1, "arithmetic", "Хариуг томьёонд орлуулж шалгаарай.", "Put the answer into the formula.")],
             (f"$V = \\frac{{x - {b}}}{{3}}({pl(x**2 + b*x + b*b)}) = \\frac{{x^3 - {b**3}}}{{3}}$ (кубын ялгаврын томьёо). $x^3 - {b**3} = {3*V}$, $x^3 = {a**3}$, $x = {a}$.",
              f"$V = \\frac{{x - {b}}}{{3}}({pl(x**2 + b*x + b*b)}) = \\frac{{x^3 - {b**3}}}{{3}}$ by the formula for a difference of cubes. $x^3 - {b**3} = {3*V}$, $x^3 = {a**3}$, $x = {a}$."),
             (f"$(x - {b})({pl(x**2 + b*x + b*b)})$ үржвэр ямар томьёог санагдуулж байна вэ?", f"What formula does the product $(x - {b})({pl(x**2 + b*x + b*b)})$ remind you of?"), [f"Eq(Rational({a}-{b},3)*({a}**2 + {a}*{b} + {b}**2), {V})", f"Eq(expand((x-{b})*(x**2+{b}*x+{b*b})), x**3 - {b**3})"],
             fig=poly3_fig(pts, faces, labels={("A", "B"): "x", ("d", "c"): str(b)}, extra=[seg("o", "O", dashed=True)], height=180))


@F_.kind("figure", 3, [(5, 3, 7), (15, 9, 21), (16, 5, 19)])
def _(a, b, L):
    assert a * a + a * b + b * b == L * L and L * L * a - a**3 == L * L * b - b**3 and max(a, b) < L
    r = sqrt(L * L - a * a)
    c = lambda v: (f"${v}$ см", f"${v}$ cm")
    rt = lambda v: c(sp.latex(sp.sqrt(v)))
    big, sm = max(a, b), min(a, b)
    return P(f"Хоёр конусын байгуулагч ижил урттай, эзэлхүүн нь мөн тэнцүү. Нэгнийх нь өндөр ${a}$ см, нөгөөгийнх нь ${b}$ см. Зурагт эхний конусыг харуулав. Байгуулагчийн урт $l$-ийг олоорой.",
             f"Two cones have slant heights of the same length, and their volumes are equal too. The height of one is ${a}$ cm and the height of the other is ${b}$ cm. The figure shows the first cone. Find the slant height $l$.",
             c(L), [w(c(L * L), "root-forgotten", "Энэ бол $l^2$-ын утга.", "That is the value of $l^2$."), w(c(a + b), "wrong-square", "Кубын ялгаврын томьёонд дунд гишүүн нь $ab$, $2ab$ биш. Тиймээс бүтэн квадрат гарахгүй.", "In the formula for a difference of cubes the middle term is $ab$, not $2ab$. So it is not a complete square."),
                    w(rt(a * a + b * b), "middle-lost", "Кубын ялгаврын томьёоны дунд гишүүнийг орхижээ.", "The middle term of the formula for a difference of cubes has been left out."), w(rt(a * a - a * b + b * b), "middle-sign", "Кубын ялгаврын томьёоны дунд гишүүний тэмдгийг шалгаарай.", "Check the sign of the middle term in the formula for a difference of cubes.")],
             (f"Өндөр $h$ бол радиусын квадрат $l^2 - h^2$, эзэлхүүн $\\frac{{\\pi}}{{3}}(l^2h - h^3)$. Эзэлхүүн тэнцүү тул ${big}l^2 - {big}^3 = {sm}l^2 - {sm}^3$, $({big} - {sm})l^2 = {big}^3 - {sm}^3$. Кубын ялгаврын томьёогоор $l^2 = {big}^2 + {big} \\cdot {sm} + {sm}^2 = {L*L}$, $l = {L}$ см.",
              f"With height $h$ the square of the radius is $l^2 - h^2$ and the volume is $\\frac{{\\pi}}{{3}}(l^2h - h^3)$. The volumes are equal, so ${big}l^2 - {big}^3 = {sm}l^2 - {sm}^3$ and $({big} - {sm})l^2 = {big}^3 - {sm}^3$. By the formula for a difference of cubes $l^2 = {big}^2 + {big} \\cdot {sm} + {sm}^2 = {L*L}$, so $l = {L}$ cm."),
             ("Эзэлхүүнийг $l$ ба өндрөөр бичээд хоёр конусынхыг тэнцүүлээрэй. Кубын ялгавар гарна.", "Write the volume in terms of $l$ and the height, and set the two volumes equal. A difference of cubes appears."), [f"Eq(({L}**2 - {a}**2)*{a}, ({L}**2 - {b}**2)*{b})", f"Eq({L}**2, {a}**2 + {a}*{b} + {b}**2)"], fig=cone_fig(r, a, labels=(None, f"{a}", "l"), height=170))


@F_.kind("figure", 3, [("n", "n+1"), ("n-1", "n"), ("2*n", "2*n+1")])
def _(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    c = sp.expand(a * b)
    d = sp.expand(c + 1)
    same(a**2 + b**2 + c**2, d**2)
    A_ = lambda e: f"${pl(e, n_)}$"
    s2 = sp.expand(d**2)
    return P(f"Зурагт тэгш өнцөгт параллелепипедийн ирмэгүүдийг сантиметрээр өгчээ. $n$ нь $1$-ээс их натурал тоо. Параллелепипедийн диагоналийн урт (см) $n$-ийн ямар олон гишүүнт вэ? Язгуургүй, стандарт хэлбэрээр бичээрэй. Зураг масштабгүй.",
             f"The figure gives the edges of a rectangular box in centimetres, where $n$ is a natural number greater than $1$. What polynomial in $n$ is the length (cm) of the diagonal of the box? Write it in standard form, without a root. Not to scale.",
             A_(d), [w(A_(sp.expand(a + b + c)), "edges-added", "Ирмэгүүдийг нэмжээ. Диагоналийн квадрат нь ирмэгүүдийн квадратын нийлбэр.", "The edges were added. The square of the diagonal is the sum of the squares of the edges."), w(A_(s2), "square", "Энэ бол диагоналийн квадрат.", "That is the square of the diagonal."),
                      w(A_(c), "longest-edge", "Энэ бол хамгийн урт ирмэг.", "That is the longest edge."), w(A_(d - 2), "sign", "Сул гишүүнээ $n = 2$ үед шалгаарай.", "Check the constant term with $n = 2$.")],
             (f"Диагоналийн квадрат $d^2 = ({pl(a, n_)})^2 + ({pl(b, n_)})^2 + ({pl(c, n_)})^2 = {pl(s2, n_)}$. Энэ нь $({pl(d, n_)})^2$-тай тэнцүү: хаалтыг нээж шалгаж болно. Иймд $d = {pl(d, n_)}$.".replace("(n)^2", "n^2"),
              f"The square of the diagonal is $d^2 = ({pl(a, n_)})^2 + ({pl(b, n_)})^2 + ({pl(c, n_)})^2 = {pl(s2, n_)}$. Expanding shows that this is $({pl(d, n_)})^2$. So $d = {pl(d, n_)}$.".replace("(n)^2", "n^2")),
             ("$d^2$-ийг олоод гурван гишүүнтийн квадрат болгож бичихийг оролдоорой. $n = 2, 3$ үед туршиж болно.", "Find $d^2$ and try to write it as the square of a trinomial. You can test with $n = 2, 3$."), [f"Eq(expand(({a})**2 + ({b})**2 + ({c})**2), expand(({d})**2))"],
             fig=box_fig(4, 5.4, 2.6, labels=(pl(b, n_), pl(c, n_).replace("^2", "²").replace("-", "−"), pl(a, n_).replace("-", "−")), extra=[seg("P0", "Q2", color="accent", dashed=True)], height=170))


@F_.kind("figure", 3, [("(x**3-9*x)/3", -3, 3, 6, 6), ("(16*x-x**3)/8", -4, 4, 16, 2), ("(x+2)*(x-1)**2", -2, 1, 6, 3)])
def _(e, a, b, S_, c):
    e = sp.sympify(e)
    H = Q(2 * S_, b - a)
    up = len(set(sp.real_roots(sp.Poly(sp.expand(e - H), x))))
    dn = len(set(sp.real_roots(sp.Poly(sp.expand(e + H), x))))
    assert up + dn == c and H.q == 1
    bt = sum(1 for h in (H, -H) for r in set(sp.real_roots(sp.Poly(sp.expand(e - h), x))) if a < r < b)
    f = fn(e)
    Y = (-6, 6)
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн график өгчээ. $A$, $B$ нь $x$ тэнхлэг дээрх цэгүүд, $P$ цэг график дээр хөдөлнө. $ABP$ гурвалжны талбай ${S_}$ байх хэдэн $P$ цэг байх вэ? Бүх эргэлтийн цэг зурагт харагдаж байна.",
             f"The figure shows the graph of a cubic polynomial $y = f(x)$. $A$ and $B$ are points of the $x$-axis, and the point $P$ moves along the graph. For how many positions of $P$ is the area of triangle $ABP$ equal to ${S_}$? All the turning points can be seen.",
             n(c), [w(up, "above-only", "Зөвхөн тэнхлэгийн дээд талын цэгүүдийг тоолжээ. $P$ доор ч байж болно.", "Only the points above the axis have been counted. $P$ can also be below."), w(bt, "between-only", "Зөвхөн $A$ ба $B$-ийн хоорондох цэгүүдийг тоолжээ. $P$ нь $AB$ хэрчмийн гадна талд ч байж болно.", "Only the points between $A$ and $B$ have been counted. $P$ can also lie outside the segment $AB$."),
                    w(2 * up if 2 * up != c else 2 if c != 2 else 6, "symmetry-assumed" if 2 * up != c else "one-per-line", *(("Дээд, доод талд тоо нь ижил эсэхийг графикаас шалгаарай.", "Check on the graph whether there are as many points below as above.") if 2 * up != c else ("Хэвтээ шулуун графиктай хэдэн удаа огтлолцохыг зургаас шалгаарай.", "Check in the figure how many times each horizontal line meets the graph."))), w(c + 2, "too-many", f"$y = {H}$, $y = -{H}$ шулуунуудын графиктай огтлолцох цэгийг дахин тоолоорой.", f"Count again where the lines $y = {H}$ and $y = -{H}$ meet the graph."), w(3 if c != 3 else 2, "degree", "Хоёр хэвтээ шулууныг хоёуланг нь тооцоорой.", "Take both horizontal lines into account.")],
             (f"$AB = {b-a}$ тул талбай ${S_}$ байхад $P$-ээс $x$ тэнхлэг хүртэлх зай ${rat(H)}$ байна. $y = {rat(H)}$ шулуун графиктай ${up}$, $y = -{rat(H)}$ шулуун ${dn}$ ерөнхий цэгтэй. Нийт ${c}$.", f"$AB = {b-a}$, so for the area ${S_}$ the distance of $P$ from the $x$-axis is ${rat(H)}$. The line $y = {rat(H)}$ has ${up}$ point{'s' if up != 1 else ''} in common with the graph and the line $y = -{rat(H)}$ has ${dn}$. Together ${c}$."),
             ("Талбайгаас $P$-ийн $x$ тэнхлэг хүртэлх зайг олоорой.", "Use the area to find how far $P$ is from the $x$-axis."), [f"Eq(count_roots(Poly({e} - {H}, x)) + count_roots(Poly({e} + {H}, x)), {c})", f"Eq(Rational({b-a}*{H}, 2), {S_})"], fig=plane(x=(-6, 6), y=Y, paths=curve(f, (-6, 6), Y), points=[(a, 0, "A"), (b, 0, "B")]))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Олон гишүүнт загвар", "Polynomial models"),
         ("Загварын хариуг бодит утга, нэгж, боломжит завсартай нь тулгана.", "Check the answer of a model against its meaning, its units and the interval in which it makes sense."),
         ("Бодит нөхцөлийг олон гишүүнтээр дүрсэлж, хариуг тайлбарлах.", "Describe a real situation with a polynomial and interpret the answer."),
         ("Нөхцөлийг илэрхийлж, стандарт хэлбэр эсвэл үржигдэхүүний аль нь асуултад хариулахыг бодно.", "Set up the expression and decide whether the standard or the factored form answers the question."))


@G.kind("recall", 1, [(15, "x^2", 1), (36, "x", 2), (20, "", 3)])
def _(c, mono, d):
    u = {1: ("см", "cm"), 2: ("см²", "cm²"), 3: ("см³", "cm³")}
    wh = (f"${c}$ коэффициент ямар нэгжтэй вэ?", f"In what unit is the coefficient ${c}$ measured?") if mono else (f"${c}$ гэсэн сул гишүүн ямар нэгжтэй вэ?", f"In what unit is the constant term ${c}$ measured?")
    m = {"x^2": ("$x^2$ нь см² нэгжтэй тул", "$x^2$ is in cm², so"), "x": ("$x$ нь см нэгжтэй тул", "$x$ is in cm, so"), "": ("Сул гишүүн үржигдэхүүнгүй тул", "The constant term stands alone, so")}[mono]
    non = ("нэгжгүй", "no unit")
    return P(f"Савны эзэлхүүнийг $V(x) = 2x^3 + 15x^2 + 36x + 20$ томьёогоор олно. $x$-ийг см, $V$-г см³ нэгжээр хэмжинэ, $2$ нь нэгжгүй тоо. {wh[0]}",
             f"The volume of a container is $V(x) = 2x^3 + 15x^2 + 36x + 20$, where $x$ is measured in cm and $V$ in cm³, and $2$ is a number without a unit. {wh[1]}",
             u[d], [*[(u[k], "wrong-dimension", ("Энэ нэгжтэй бол тухайн гишүүн бүхэлдээ см³ болохгүй.", "With this unit the whole term would not be in cm³.")) for k in (1, 2, 3) if k != d], (non, "no-unit", ("Гишүүн бүр см³ байж л нэмэгдэнэ. Тиймээс тоо ч нэгжтэй байх ёстой.", "Terms can be added only if each is in cm³. So this number must carry a unit."))],
             (f"Нэмэгдэхүүн бүр эзэлхүүн, өөрөөр хэлбэл см³ байх ёстой. {m[0]} ${c}$ нь {u[d][0]} нэгжтэй.", f"Every term of the sum must be a volume, in cm³. {m[1]} ${c}$ is in {u[d][1]}."),
             ("Нэмэгдэж буй гишүүн бүрийн нэгж ижил байх ёстой.", "All the terms of a sum must have the same unit."), None)


@G.kind("modelling", 2, [(2,), (1,), (3,)])
def _(d):
    v = sp.symbols("v")
    c = Q(18, 10) * d * d
    diff = sp.expand(Q(6, 10) * (((v - d) ** 3 + (v + d) ** 3) / 2 - v**3))
    assert diff == c * v
    T = lambda h: table([h[0], h[1]], [[h[2], "$v$"], [h[3], f"$v - {d}$, $v + {d}$"]])
    D_ = lambda q: f"${dec(q)}v$"
    return P(f"Салхины $1$ м² талбайд ногдох чадал ойролцоогоор $0.6v^3$ ватт. Энд $v$ нь салхины хурд, м/с. Хоёр газрын салхины хурдыг хүснэгтэд өгчээ.{T(('Газар', 'Хурд, м/с', 'I', 'II'))}$\\text{{I}}$ газарт хурд тогтмол. $\\text{{II}}$ газарт хугацааны хагаст нь эхний, хагаст нь хоёр дахь хурдтай салхилна, $v > {d}$. $\\text{{II}}$ газрын дундаж чадал $\\text{{I}}$ газрынхаас хэдэн ваттаар их вэ? $v$-ээр илэрхийлж, хялбарчлаарай.",
             f"The power of the wind on $1$ m² is about $0.6v^3$ watts, where $v$ is the speed of the wind in m/s. The table gives the wind at two places.{T(('Place', 'Speed, m/s', 'I', 'II'))}At place $\\text{{I}}$ the speed is steady. At place $\\text{{II}}$ the wind has the first speed for half of the time and the second speed for the other half, and $v > {d}$. By how many watts is the mean power at $\\text{{II}}$ greater than at $\\text{{I}}$? Answer in terms of $v$, simplified.",
             D_(c), [w(0, "same-mean", "Дундаж хурд ижил ч чадал хурдны кубаас хамаарна.", "The mean speeds are equal, but the power depends on the cube of the speed."), w(D_(2 * c), "not-halved", "Хоёр чадлын нийлбэрийг $2$-т хуваагаагүй байна.", "The sum of the two powers has not been divided by $2$."),
                      w(D_(3 * d * d), "factor-forgotten", "$0.6$ коэффициентоор үржүүлээгүй байна.", "The factor $0.6$ has been left out."), w(D_(c / 3), "expansion", "$(v + d)^3$-ийн дунд гишүүдийн коэффициент $3$-ыг орхижээ.", "The coefficient $3$ of the middle terms of $(v + d)^3$ is missing."), w(D_(c + 1), "arithmetic", "Үржүүлгээ шалгаарай.", "Check the multiplication.")],
             (f"$(v - {d})^3 + (v + {d})^3 = 2v^3 + {6*d*d}v$, хагас нь $v^3 + {3*d*d}v$. $\\text{{I}}$ газрын $v^3$-ийг хасвал ${3*d*d}v$ илүү гарна. $0.6 \\cdot {3*d*d}v = {dec(c)}v$ ватт.",
              f"$(v - {d})^3 + (v + {d})^3 = 2v^3 + {6*d*d}v$, and half of it is $v^3 + {3*d*d}v$. Taking away $v^3$ for place $\\text{{I}}$ leaves ${3*d*d}v$. $0.6 \\cdot {3*d*d}v = {dec(c)}v$ watts."),
             ("Хоёр кубын хаалтыг нээж нэмэхэд ямар гишүүд хасагдах вэ?", "Expand the two cubes and add them. What terms cancel?"), [f"Eq(expand(Rational(3,5)*(((v-{d})**3 + (v+{d})**3)/2 - v**3)), Rational({c.p},{c.q})*v)"])


@G.kind("compare", 2, [(10, Q(1, 10)), (20, Q(1, 10)), (5, Q(1, 5))])
def _(a, d):
    v = (a + d) ** 3 - a**3 - 3 * a * a * d
    u = ("см³", "cm³")
    A_ = lambda q: (f"${dec(q)}$ {u[0]}", f"${dec(q)}$ {u[1]}")
    full = (a + d) ** 3 - a**3
    return P(f"Модон кубын ирмэг ${a}$ см гэж хэмжигдсэн боловч жинхэнэ урт нь ${dec(a + d)}$ см байв. Жинхэнэ эзэлхүүн хэдээр их болохыг Энхээ $3 \\cdot {a}^2 \\cdot d$ гэж ойролцоолов. Энд $d = {dec(d)}$. Энэ ойролцоо тоо яг утгаас хэдэн см³-ээр бага вэ?",
             f"The edge of a wooden cube was measured as ${a}$ cm, but its true length is ${dec(a + d)}$ cm. To find by how much the true volume is greater, Enkhee used the approximation $3 \\cdot {a}^2 \\cdot d$ with $d = {dec(d)}$. By how many cm³ is this approximate value less than the exact one?",
             A_(v), [w(A_(full), "whole-difference", "Энэ бол эзэлхүүний яг ялгавар. Энхээгийн тооноос хэдээр ялгаатайг асуусан.", "That is the exact difference of the volumes. The question is how far Enkhee's number is from it."), w(A_(3 * a * d * d), "one-term", "$d^3$ гишүүнийг орхижээ.", "The term $d^3$ has been left out."),
                      w(A_(d**3), "one-term", f"$3 \\cdot {a} \\cdot d^2$ гишүүнийг орхижээ.", f"The term $3 \\cdot {a} \\cdot d^2$ has been left out."), w(A_(3 * a * a * d), "estimate", "Энэ бол Энхээгийн ойролцоо тоо өөрөө.", "That is Enkhee's approximate value itself.")],
             (f"$({a} + d)^3 - {a}^3 = {3*a*a}d + {3*a}d^2 + d^3$. Энхээ зөвхөн эхний гишүүнийг авчээ. Орхисон хэсэг ${3*a} \\cdot {dec(d*d)} + {dec(d**3)} = {dec(v)}$ см³.", f"$({a} + d)^3 - {a}^3 = {3*a*a}d + {3*a}d^2 + d^3$. Enkhee took only the first term. What was left out is ${3*a} \\cdot {dec(d*d)} + {dec(d**3)} = {dec(v)}$ cm³."),
             (f"$({a} + d)^3$-ийн хаалтыг нээгээд, ямар гишүүд орхигдсоныг хараарай.", f"Expand $({a} + d)^3$ and see what terms were left out."), [f"Eq((Rational({(a+d).p},{(a+d).q}))**3 - {a}**3 - 3*{a}**2*Rational({d.p},{d.q}), Rational({v.p},{v.q}))"])


@G.kind("modelling", 3, [(Q(1), Q(1, 2)), (Q(9, 8), Q(3, 4)), (Q(5, 8), Q(1, 4))])
def _(k, a):
    P3 = 3 * p_**2 - 2 * p_**3
    sol = [s for s in sp.solve(sp.Eq(P3, k * p_), p_) if 0 < s < 1]
    assert sol == [a] and P3.subs(p_, a) <= 1
    oth = [s for s in sp.solve(2 * p_**2 - 3 * p_ + k, p_) if s != a]
    q = sp.Poly(sp.expand((2 * p_**2 - 3 * p_ + k) * k.q), p_).as_expr()
    cond = ("нэг хэсэг ажиллах магадлалтай тэнцүү", "equal to the probability that one part works") if k == 1 else (f"нэг хэсэг ажиллах магадлалын ${rat(k)}$-тай тэнцүү", f"${rat(k)}$ times the probability that one part works") if k > 1 else (f"нэг хэсэг ажиллах магадлалын ${rat(k)}$-тай тэнцүү", f"${rat(k)}$ of the probability that one part works")
    rej = (f" $p = {rat(oth[0])}$ нь $0 < p < 1$ нөхцөлд тохирохгүй.", f" $p = {rat(oth[0])}$ does not satisfy $0 < p < 1$.") if oth else (" Өөр шийд байхгүй.", " There is no other solution.")
    kp = "p" if k == 1 else f"{rat(k)}p"
    ks = "1" if k == 1 else rat(k)
    return P(f"Төхөөрөмж гурван ижил хэсэгтэй. Хэсгүүд бие биеэсээ хамааралгүй ажиллаж, тус бүрийн ажиллах магадлал $p$, $0 < p < 1$. Дор хаяж хоёр хэсэг нь ажиллавал төхөөрөмж ажиллана. Төхөөрөмж ажиллах магадлал {cond[0]}. $p$-г олоорой.",
             f"A device has three equal parts. They work independently, each with probability $p$, where $0 < p < 1$. The device works if at least two of the parts work. The probability that the device works is {cond[1]}. Find $p$.",
             n(a), [w(0, "excluded", "$p = 0$ нь $0 < p < 1$ нөхцөлд тохирохгүй.", "$p = 0$ does not satisfy $0 < p < 1$."),
                    w(k, "one-pair", "Энэ нь $0 < p < 1$ нөхцөлд тохирохгүй." if k >= 1 else "Ямар хоёр хэсэг ажиллах бүх боломжийг тооцоогүй байна.", "This does not satisfy $0 < p < 1$." if k >= 1 else "Not all the ways to have two working parts have been counted."),
                    w(k / 3, "exactly-two", "Яг хоёр хэсэг ажиллах үед гурав дахь нь ажиллахгүй. $1 - p$ үржигдэхүүн, мөн гурвуулаа ажиллах тохиолдлыг орхижээ.", "When exactly two parts work, the third one fails. The factor $1 - p$ and the case of all three working have been left out.")],
             (f"Яг хоёр хэсэг ажиллах магадлал $3p^2(1 - p)$, гурвуулаа ажиллах нь $p^3$. Нийлбэр $3p^2 - 2p^3 = {kp}$. $p \\ne 0$ тул $p$-д хуваавал $2p^2 - 3p + {ks} = 0$, эндээс $p = {rat(a)}$.{rej[0]}", f"Exactly two parts work with probability $3p^2(1 - p)$ and all three with probability $p^3$. Together $3p^2 - 2p^3 = {kp}$. Since $p \\ne 0$, we can divide by $p$: $2p^2 - 3p + {ks} = 0$, so $p = {rat(a)}$.{rej[1]}"),
             ("Яг хоёр, яг гурван хэсэг ажиллах магадлалыг тус тусад нь бичээд нэмээрэй.", "Write the probabilities that exactly two and exactly three parts work, and add them."), [f"Eq(3*Rational({a.p},{a.q})**2*(1 - Rational({a.p},{a.q})) + Rational({a.p},{a.q})**3, Rational({k.p},{k.q})*Rational({a.p},{a.q}))"])


@G.kind("figure", 3, [(2, 16, 1), (1, Q(171, 10), 2), (2, 40, 3)])
def _(g, v, asked):
    e = x**4 - 8 * x**3 + 64 * x
    yg, ya = e.subs(x, g), e.subs(x, asked)
    assert e.subs(x, 0) == e.subs(x, 4) == 0
    a = Q(v) * ya / yg
    u = lambda q: (f"${dec(q)}$ мм", f"${dec(q)}$ mm")
    pts = {"A": (0, 0), "B": (10, 0), **{f"c{i}": (i / 4, -float(e.subs(x, Q(i, 10))) / 80 * 1.3) for i in range(41)},
           "a1": (-.45, -.8), "a2": (.45, -.8), "b1": (9.55, -.8), "b2": (10.45, -.8), "l": (5, .55), "d1": (0, .25), "d2": (10, .25)}
    ids = [f"c{i}" for i in range(41)]
    objs = [polygon(*ids, *ids[-2:0:-1], color="accent"), seg("A", "B", dashed=True), polygon("A", "a1", "a2"), polygon("B", "b1", "b2")]
    figs = tuple(geo_fig({**pts}, [*objs, note("l", t)], height=120) for t in ("4 м", "4 m"))
    lin_ = Q(v) * asked / g if asked <= 2 else Q(v) * Q(4 - asked, 2)
    return P(f"$4$ м урт банзны хоёр үзүүрийг тулж тавихад жигд ачааллаас болж нумарна. Зүүн үзүүрээс $x$ м зайд банз $y = c(x^4 - 8x^3 + 64x)$ мм доош сууна, $c$ нь тогтмол тоо. Зүүн үзүүрээс ${g}$ м зайд ${dec(v)}$ мм суусан бол ${asked}$ м зайд хэдэн мм суусан бэ? Зурагт нумралтыг томруулж үзүүлэв.",
             f"A plank $4$ m long is supported at both ends and bends under an even load. At $x$ m from its left end it goes down by $y = c(x^4 - 8x^3 + 64x)$ mm, where $c$ is a constant. At ${g}$ m from the left end it goes down by ${dec(v)}$ mm. By how many mm does it go down at ${asked}$ m? The bend is drawn larger than it is.",
             u(a), [w(u(lin_), "proportional", "Суултыг үзүүрээс хэмжсэн зайтай шууд пропорциональ гэж үзжээ. Энд дөрөвдүгээр зэргийн олон гишүүнт байна.", "This takes the bend to be proportional to the distance from the end. It is a polynomial of degree four."), w(u(v), "same", "Хоёр цэг банзны голоос ижил зайд биш.", "The two points are not at the same distance from the middle of the plank."),
                    w(u(ya), "constant-forgotten", "$c = 1$ гэж үзжээ. $c$-г өгсөн суултаас олно.", "This takes $c = 1$. Find $c$ from the given value."), w(u(Q(v) / 2 if Q(v) / 2 != lin_ else Q(v) * Q(3, 4)), "guess", "Томьёонд $x$-ийг орлуулж хоёр утгыг жишээрэй.", "Put the two values of $x$ into the formula and compare."), w(u(Q(v) * Q(3, 4)), "guess", "Томьёонд $x$-ийг орлуулж хоёр утгыг жишээрэй.", "Put the two values of $x$ into the formula and compare.")],
             (f"$x = {g}$ үед хаалтны утга ${yg}$ тул ${yg}c = {dec(v)}$. $x = {asked}$ үед хаалтны утга ${ya}$. Суулт ${dec(v)} \\cdot {F(ya, yg)} = {dec(a)}$ мм.", f"At $x = {g}$ the bracket is ${yg}$, so ${yg}c = {dec(v)}$. At $x = {asked}$ the bracket is ${ya}$. The plank goes down by ${dec(v)} \\cdot {F(ya, yg)} = {dec(a)}$ mm."),
             ("$c$-г тусад нь олох шаардлагагүй: хоёр утгын харьцаа хангалттай.", "You need not find $c$ itself: the ratio of the two values is enough."), [f"Eq(Rational({Q(v).p},{Q(v).q})*Rational({ya},{yg}), Rational({a.p},{a.q}))", f"Eq(({e}).subs(x, {asked}), {ya})", f"Eq(({e}).subs(x, {g}), {yg})"], fig=figs)


@G.kind("figure", 3, [("(x-1)**2*(4-x)", 4, True, False, 2), ("(x-1)*(x-4)**2/2", 5, False, True, 1), ("(5-x)*(x-2)**2/2", 5, True, False, 3)])
def _(e, T, above, rising, a):
    e = sp.sympify(e)
    f = fn(e)
    N = 1000 * T
    s = [f(i / 1000) for i in range(N + 1)]
    m = sum(1 for i in range(N) if (((s[i] + s[i + 1]) / 2 > 0) == above) and ((s[i + 1] > s[i]) == rising)) / 1000
    assert abs(m - a) < .01
    allm = sum(1 for i in range(N) if (s[i + 1] > s[i]) == rising) / 1000
    side = sum(1 for i in range(N) if ((s[i] + s[i + 1]) / 2 > 0) == above) / 1000
    lo, hi = min(s), max(s)
    Y = (-8, 4) if lo < -5 else (0, 10) if hi > 8 else (-2, 6)
    # the parts
    iv, on = [], None
    for i in range(N):
        ok = (((s[i] + s[i + 1]) / 2 > 0) == above) and ((s[i + 1] > s[i]) == rising)
        if ok and on is None:
            on = i
        if not ok and on is not None:
            iv.append((round(on / 1000), round(i / 1000)))
            on = None
    if on is not None:
        iv.append((round(on / 1000), T))
    assert sum(b - c for c, b in iv) == a
    lst = ",\\ $ $".join(f"{c} < t < {b}" for c, b in iv)
    w1, w2 = (("дээгүүр", "above") if above else ("доогуур", "below")), (("өгсөж", "going up") if rising else ("доошилж", "going down"))
    lab = [dict(xLabel="t", yLabel="h")] * 2
    return P(f"Дрон цамхгийн ойролцоо ${T}$ минут нисэв. Зурагт $t$ минутын үеийн $h$ харьцангуй өндрийн график өгчээ. $h$-ийг цамхгийн оройгоос аравтын метрээр хэмжсэн бөгөөд $h < 0$ бол дрон оройгоос доогуур байна. График куб олон гишүүнтийнх. Дрон цамхгийн оройгоос {w1[0]} байх хугацаандаа нийт хэдэн минут {w2[0]} байсан бэ?".replace("аравтын метрээр", "арван метрийн нэгжээр"),
             f"A drone flew near a tower for ${T}$ minutes. The figure shows its height $h$ at time $t$ minutes. $h$ is measured from the top of the tower in units of ten metres, and $h < 0$ means that the drone is below the top. The graph is that of a cubic polynomial. For how many minutes in all was the drone {w1[1]} the top of the tower and {w2[1]}?",
             n(a), [w(Q(round(allm)), "one-condition", f"Зөвхөн {w2[0]} байсан хугацааг тооцжээ." if round(allm) != a else "Хоёр нөхцөлийг нэгэн зэрэг шалгаарай.", f"This counts all the time when it was {w2[1]}." if round(allm) != a else "Check both conditions at the same time."), w(Q(round(side)), "one-condition", f"Энэ бол цамхгийн оройгоос {w1[0]} байсан нийт хугацаа.", f"That is all the time when the drone was {w1[1]} the top of the tower."),
                    *([w(iv[0][1] - iv[0][0], "one-interval", "Ийм завсар нэгээс олон. Графикийг төгсгөл хүртэл нь үзээрэй.", "There is more than one such interval. Follow the graph to its end.")] if len(iv) > 1 else []), w(T - a, "opposite", "Энэ бол нөхцөлд тохирохгүй хугацаа.", "That is the time when the conditions are not met."), w(T, "all", "Энэ бол нислэгийн нийт хугацаа.", "That is the whole flight."), w(a + 1, "interval", "Завсрын төгсгөлүүдийг графикаас дахин уншаарай.", "Read the ends of the intervals from the graph again."), w(Q(1, 2), "interval", "Завсрын төгсгөлүүдийг графикаас дахин уншаарай.", "Read the ends of the intervals from the graph again.")],
             (f"График $t$ тэнхлэгээс {'дээш' if above else 'доош'} байрлаж, мөн {w2[0]} байх завсар: ${lst}$. Нийт ${a}$ минут.", f"The graph lies {w1[1]} the $t$-axis and is {w2[1]} for ${lst}$. That is ${a}$ minute{'s' if a > 1 else ''} in all."),
             ("Эхлээд тэнхлэгийн аль талд байхыг, дараа нь тэр хэсэг дотор өсөх, буурахыг хараарай.", "First see on which side of the axis the graph lies, then where it rises or falls inside that part."), [f"Eq({'+'.join(f'({b}-{c})' for c, b in iv)}, {a})", *[f"Eq(({e}).subs(x, {z}), 0)" for z in sp.roots(e, x)]],
             fig=plane(x=(0, 6), y=Y, **({"yStep": 2}), paths=curve(f, (0, T), Y), xLabel="t", yLabel="h"))


def two_boxes(A_, B_, names=("A", "B")):
    """Two box drawings side by side: each is (w, d, h, labels)."""
    pts, objs = [], []
    off = 0.0
    for k, (w_, d_, h_2, lab) in enumerate((A_, B_)):
        f = box_fig(w_, d_, h_2, labels=lab)["geo"]
        xs = [p["x"] for p in f["points"]]
        for p in f["points"]:
            pts.append({"id": f"{'uv'[k]}{p['id']}", "x": round(p["x"] + off - min(xs), 4), "y": p["y"]})
        for o in f["objects"]:
            objs.append({**o, **{q: f"{'uv'[k]}{o[q]}" for q in ("from", "to", "at") if q in o}})
        pts.append({"id": f"nm{k}", "x": round(off - min(xs) + w_ / 2, 4), "y": -1.45})
        objs.append(note(f"nm{k}", names[k]))
        off += max(xs) - min(xs) + 2.6
    return {"mode": "geo", "geo": {"points": pts, "objects": objs, "hidePoints": [p["id"] for p in pts], "height": 170}}


@G.kind("figure", 3, [(6, 2), (9, 3), (5, 2)])
def _(p, q):
    lim = Q(q * q, p - 2 * q)
    VA, VB = x**2 * (x + p), x * (x + q) ** 2
    d = sp.expand(VA - VB)
    same(d, x * ((p - 2 * q) * x - q * q))
    assert (VA - VB).subs(x, lim) == 0 and (VA - VB).subs(x, lim + 1) > 0 and (VA - VB).subs(x, lim / 2) < 0
    fd = f"{'' if p-2*q == 1 else p-2*q}x"
    k = sp.gcd(p - 2 * q, q * q)
    fig = two_boxes((2.2, 2.2, 5.0, ("x", None, f"x + {p}")), (3.4, 3.4, 2.2, (f"x + {q}", None, "x")))
    return P(f"Зурагт $A$, $B$ хоёр усны савыг үзүүлэв. Хоёулаа квадрат суурьтай тэгш өнцөгт параллелепипед хэлбэртэй, хэмжээг дециметрээр өгсөн. $x$-ийн ямар утгуудад $A$ савны багтаамж $B$ савныхаас их байх вэ? Тэнцэтгэл бишээр бичээрэй. Зураг масштабгүй.",
             f"The figure shows two water tanks $A$ and $B$. Both are rectangular boxes with square bases, and the sizes are given in decimetres. For what $x$ does tank $A$ hold more than tank $B$? Write an inequality. Not to scale.",
             f"$x > {rat(lim)}$", [w(f"$0 < x < {rat(lim)}$", "reversed", "Энд $B$ савны багтаамж их. Нэг утга орлуулж шалгаарай.", "Here tank $B$ holds more. Test one value."), w("$x > 0$", "only-domain", "Бага $x$ үед, жишээ нь $x = 1$ үед шалгаарай.", "Test a small value such as $x = 1$."),
                                    w(f"$x > {rat(Q(q*q, p))}$", "middle-forgotten", f"$(x + {q})^2$-ийн дунд гишүүнийг орхижээ.", f"The middle term of $(x + {q})^2$ has been left out."), w(f"$x > {rat(lim + q)}$", "arithmetic", "Тэнцэтгэл бишийг дахин бодоорой.", "Solve the inequality again.")],
             (f"$V_A = x^2(x + {p})$, $V_B = x(x + {q})^2$. Ялгавар $V_A - V_B = {pl(d)} = x({pl((p-2*q)*x - q*q)})$, кубууд хасагдана. $x > 0$ тул ${pl((p-2*q)*x - q*q)} > 0$, $x > {rat(lim)}$.", f"$V_A = x^2(x + {p})$ and $V_B = x(x + {q})^2$. The cubes cancel in the difference $V_A - V_B = {pl(d)} = x({pl((p-2*q)*x - q*q)})$. Since $x > 0$, we need ${pl((p-2*q)*x - q*q)} > 0$, so $x > {rat(lim)}$."),
             ("Хоёр эзэлхүүний ялгаврыг үржигдэхүүнд задлаад тэмдгийг нь шалгаарай.", "Factor the difference of the two volumes and check its sign."), [f"Eq(expand(x**2*(x+{p}) - x*(x+{q})**2), {d})", f"Eq(({d}).subs(x, Rational({lim.p},{lim.q})), 0)", f"({d}).subs(x, {lim} + 1) > 0"], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэг бодлогод график, бүтэц, тоо хоёр гурваараа нийлнэ.", "Graph, structure and number meet in one problem."),
         ("Язгуур, коэффициент, графикийн чанарыг нэгтгэж ашиглах.", "Combine zeros, coefficients and properties of the graph."),
         ("Урт тооцоо хийхээс өмнө илэрхийллийг өөр хэлбэрт оруулах боломжийг хайна.", "Before long working, look for another form of the expression."))


@H.kind("figure", 1, [((1, 2, 4), Q(1, 2), 2), ((-4, 1, 2), Q(1, 6), 1), ((-2, -1, 5), Q(1, 6), 3)])
def _(z, a, c):
    e = sp.expand(sp.prod([x - r for r in z]))
    b_, c_, d_ = [sp.Poly(e, x).coeff_monomial(m) for m in (x**2, x, 1)]
    assert sum(1 for v in (b_, c_, d_) if v < 0) == c and 0 not in (b_, c_, d_)
    f = fn(a * e)
    Y = (-6, 6)
    tm = lambda v, s: f"{'-' if v < 0 else '+'} {abs(v)}a{s}".replace(" 1a", " a")
    return P("Зурагт $f(x) = ax^3 + bx^2 + cx + d$ функцийн график өгчээ, $a > 0$. График $x$ тэнхлэгийг бүхэл тоон цэгүүдэд огтолно. $b$, $c$, $d$ гурван тооны хэд нь сөрөг вэ?",
             "The figure shows the graph of $f(x) = ax^3 + bx^2 + cx + d$ with $a > 0$. It crosses the $x$-axis at whole numbers. How many of the three numbers $b$, $c$ and $d$ are negative?",
             n(c), [w(v, "count", "Гурван үржигдэхүүнийг үржүүлж, коэффициент бүрийн тэмдгийг шалгаарай.", "Multiply the three factors and check the sign of each coefficient.") for v in (0, 1, 2, 3) if v != c],
             (f"Язгуурууд ${z[0]},\\ {z[1]},\\ {z[2]}$ тул $f(x) = a{fc(1, [(r, 1) for r in z])}$. Хаалтыг нээвэл $ax^3 {tm(b_, 'x^2')} {tm(c_, 'x')} {tm(d_, '')}$. $a > 0$ тул сөрөг нь ${c}$.", f"The zeros are ${z[0]},\\ {z[1]},\\ {z[2]}$, so $f(x) = a{fc(1, [(r, 1) for r in z])}$. Expanded: $ax^3 {tm(b_, 'x^2')} {tm(c_, 'x')} {tm(d_, '')}$. Since $a > 0$, ${c}$ of them {'is' if c == 1 else 'are'} negative."),
             ("Язгууруудыг уншаад үржигдэхүүнд задалсан хэлбэрийг бичээрэй.", "Read the zeros and write the factored form."), [f"Eq(expand((x-({z[0]}))*(x-({z[1]}))*(x-({z[2]}))), {e})", f"Eq({'+'.join('1' if v < 0 else '0' for v in (b_, c_, d_))}, {c})"], fig=plane(x=(-6, 6), y=Y, paths=curve(f, (-6, 6), Y)))


@H.kind("multi-step", 2, [(5, 2520), (10, 95040), (6, 6720)])
def _(m, N):
    e = n_**5 - 5 * n_**3 + 4 * n_
    assert e.subs(n_, m) == N and [k for k in range(1, 60) if e.subs(n_, k) == N] == [m]
    f = [m + i for i in (-2, -1, 0, 1, 2)]
    return P(f"$n^5 - 5n^3 + 4n = {big_(N)}$ байх натурал $n$ тоог олоорой.", f"Find the natural number $n$ for which $n^5 - 5n^3 + 4n = {big_(N)}$.",
             n(m), [w(m - 2, "first-factor", "Энэ бол дараалсан таван тооны хамгийн бага нь, $n - 2$.", "That is the least of the five consecutive numbers, $n - 2$."), w(m + 2, "last-factor", "Энэ бол дараалсан таван тооны хамгийн их нь, $n + 2$.", "That is the greatest of the five consecutive numbers, $n + 2$."),
                    w(m + 1, "neighbour", "$n$ нь таван тооны яг дунд нь байна.", "$n$ is the middle one of the five numbers."), w(m - 1, "neighbour", "$n$ нь таван тооны яг дунд нь байна.", "$n$ is the middle one of the five numbers.")],
             (f"$n(n^4 - 5n^2 + 4) = n(n^2 - 1)(n^2 - 4)$ буюу $(n - 2)(n - 1)n(n + 1)(n + 2)$. Энэ нь дараалсан таван тооны үржвэр. ${big_(N)} = {' \\cdot '.join(map(str, f))}$ тул дунд тоо $n = {m}$. $n > 2$ үед үржвэр өсөх тул өөр шийд байхгүй.",
              f"$n(n^4 - 5n^2 + 4) = n(n^2 - 1)(n^2 - 4)$, which is $(n - 2)(n - 1)n(n + 1)(n + 2)$, the product of five consecutive numbers. ${big_(N)} = {' \\cdot '.join(map(str, f))}$, so the middle number is $n = {m}$. For $n > 2$ the product grows, so there is no other solution."),
             ("Зүүн талыг бүрэн задлаарай. Үржигдэхүүнүүд нь хоорондоо ямар холбоотой вэ?", "Factor the left side completely. How are the factors related?"), [f"Eq({'*'.join(map(str, f))}, {N})", f"Eq({m}**5 - 5*{m}**3 + 4*{m}, {N})"])


@H.kind("multi-step", 3, [(-2, 4, 8), (-1, 3, 9), (-3, 6, 12)])
def _(a, m, b):
    c = sp.sqrt(-a * b)
    assert c.is_integer
    k = Q(c, a * m * b * -1)
    e = k * (x - a) * (x - m) * (x - b)
    assert e.subs(x, 0) == c and (c / -a) * (c / b) == 1 and k > 0
    con = -a * m * b
    return P(f"$f(x) = t{fc(1, [(a, 1), (m, 1), (b, 1)])}$ функцийн график $y$ тэнхлэгийг $C$ цэгт огтолно, $t > 0$. $A({a},\\ 0)$, $B({b},\\ 0)$ бөгөөд $\\angle ACB = 90^\\circ$. $t$-г олоорой.",
             f"The graph of $f(x) = t{fc(1, [(a, 1), (m, 1), (b, 1)])}$, where $t > 0$, meets the $y$-axis at $C$. $A$ is $A({a},\\ 0)$ and $B$ is $B({b},\\ 0)$, and $\\angle ACB = 90^\\circ$. Find $t$.".replace("$A$ is $A(", "The points are $A(").replace(" and $B$ is $B(", " and $B("),
             n(k), [w(c, "height-for-t", "Энэ бол $C$ цэгийн ординат, $f(0)$.", "That is the $y$-coordinate of $C$, $f(0)$."), w(1 / k, "inverted", "$t$-г олохдоо хуваагдагч, хуваагчийн байрыг сольжээ.", "The division was done the wrong way round."),
                    w(Q(-a * b, con), "not-rooted", "$OC^2$-ийг $OC$ гэж авчээ.", "$OC^2$ was taken for $OC$."), w(Q(b - a, 2 * con), "half-hypotenuse", "Өндрийг гипотенузын хагас гэж үзжээ. Энэ нь зөвхөн адил хажуут гурвалжинд үнэн.", "This takes the height to be half of the hypotenuse, which is true only for an isosceles triangle.")],
             (f"$CO$ нь тэгш өнцөгт $ACB$ гурвалжны гипотенузад буулгасан өндөр. Төстэй гурвалжнаас $OC^2 = OA \\cdot OB = {-a} \\cdot {b} = {-a*b}$, $OC = {c}$. $f(0) = {con}t$ бөгөөд $t > 0$ тул $C$ нь тэнхлэгээс дээш. ${con}t = {c}$, $t = {rat(k)}$.",
              f"$CO$ is the height on the hypotenuse of the right triangle $ACB$. By similar triangles $OC^2 = OA \\cdot OB = {-a} \\cdot {b} = {-a*b}$, so $OC = {c}$. Since $f(0) = {con}t$ and $t > 0$, $C$ is above the axis. ${con}t = {c}$ gives $t = {rat(k)}$."),
             ("$O$ нь координатын эх. $AOC$, $COB$ гурвалжнууд төстэй.", "Let $O$ be the origin. The triangles $AOC$ and $COB$ are similar."), [f"Eq(({-a})*{b}, {c}**2)", f"Eq(Rational({k.p},{k.q})*({con}), {c})", f"Eq(({a})**2 + {c}**2 + {b}**2 + {c}**2, ({b} - ({a}))**2)"])


@H.kind("multi-step", 3, [(0,), (2,), (-1,)])
def _(b):
    f = x**3 + b * x**2 - 3 * x - b
    s = sp.expand(f.subs(x, x - 1) + f.subs(x, x + 1))
    same(s, 2 * x**3 + 2 * b * x**2)
    A_ = lambda e: f"$f(x) = {pl(e)}$"
    mid = f" $x^2$-ын коэффициентийг жишвэл $b = {b}$."
    mide = f" Comparing the coefficients of $x^2$ gives $b = {b}$."
    return P(f"$f(x)$ бол тэргүүлэх коэффициент нь $1$ байх куб олон гишүүнт. $f(x - 1) + f(x + 1) = {pl(s)}$ тэнцэтгэл $x$-ийн бүх утгад биелнэ. $f(x)$-ийг стандарт хэлбэрээр олоорой.",
             f"$f(x)$ is a cubic polynomial with leading coefficient $1$. The equality $f(x - 1) + f(x + 1) = {pl(s)}$ is true for every $x$. Find $f(x)$ in standard form.",
             A_(f), [w(A_(s / 2), "halved-only", "Баруун талыг $2$-т хуваах нь хангалтгүй: $(x - 1)^3 + (x + 1)^3$-д $6x$ нэмж гарна.", "Halving the right side is not enough: $(x - 1)^3 + (x + 1)^3$ also gives $6x$."), w(A_(x**3 + b * x**2 + 3 * x + b), "sign", "$6x$-ийг арилгах гишүүн сөрөг байх ёстой.", "The term that removes $6x$ must be negative."),
                      w(A_(x**3 + b * x**2 - 6 * x - 2 * b), "not-halved", "Нэмэгдэх гишүүн хоёр удаа орох тул хагаслана.", "The extra term appears twice, so it must be halved."), w(A_(x**3 + b * x**2 - 3 * x + (1 if b == 0 else b)), "constant", "Сул гишүүнийг $x = 0$ үед шалгаарай.", "Check the constant term with $x = 0$.")],
             (f"$f(x) = x^3 + bx^2 + cx + d$ гэе. $(x - 1)^3 + (x + 1)^3 = 2x^3 + 6x$, $(x - 1)^2 + (x + 1)^2 = 2x^2 + 2$. Нийлбэр $2x^3 + 2bx^2 + (6 + 2c)x + 2b + 2d$.{mid} $6 + 2c = 0$, $2b + 2d = 0$ тул $b = {b}$, $c = -3$, $d = {-b}$. {A_(f)}.",
              f"Let $f(x) = x^3 + bx^2 + cx + d$. $(x - 1)^3 + (x + 1)^3 = 2x^3 + 6x$ and $(x - 1)^2 + (x + 1)^2 = 2x^2 + 2$. The sum is $2x^3 + 2bx^2 + (6 + 2c)x + 2b + 2d$.{mide} From $6 + 2c = 0$ and $2b + 2d = 0$ we have $b = {b}$, $c = -3$, $d = {-b}$. {A_(f)}."),
             ("$f(x) = x^3 + bx^2 + cx + d$ гэж бичээд хоёр талын коэффициентүүдийг жишээрэй.", "Write $f(x) = x^3 + bx^2 + cx + d$ and compare the coefficients on the two sides."), [f"Eq(expand(({f}).subs(x, x - 1) + ({f}).subs(x, x + 1)), {s})"])


@H.kind("multi-step", 3, [((2, -1), (1, 3), 1), ((3, 1), (1, -5), 2), ((-1, 5), (1, 1), 1)])
def _(u, v, k):
    U, V = u[0] * x + u[1], v[0] * x + v[1]
    s = Q(v[1] - u[1], u[0] - v[0])
    e = sp.expand(U**3 + k * U - V**3 - k * V)
    assert sp.real_roots(sp.Poly(e, x)) == [s]
    t = lambda E_: ("5 - x" if E_ == 5 - x else pl(E_))
    side = lambda E_: f"({t(E_)})^3 + {'' if k == 1 else k}{'(' + t(E_) + ')' if k > 1 or E_ == 5 - x else t(E_)}"
    if k == 1 and U == 5 - x:
        side = lambda E_: f"({t(E_)})^3 + {t(E_)}"
    kk = "" if k == 1 else str(k)
    return P(f"${side(U)} = {side(V)}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all the real solutions of ${side(U)} = {side(V)}$.",
             f"$x = {rat(s)}$", [w(f"$x = {rat(-s)}$", "sign", "Шугаман тэгшитгэлийн тэмдгүүдээ шалгаарай.", "Check the signs in the linear equation."), w(f"$x = {rat(Q(-u[1], u[0]))}$", "one-side-zero", "Энэ утгад зүүн тал $0$ болно, харин баруун тал $0$ биш.", "This makes the left side $0$, but not the right side."),
                                  w(f"$x = {rat(Q(-v[1], v[0]))}$", "one-side-zero", "Энэ утгад баруун тал $0$ болно, харин зүүн тал $0$ биш.", "This makes the right side $0$, but not the left side."), w(f"$x = {rat(s + 1)}$", "arithmetic", "Хариуг тэгшитгэлд орлуулж шалгаарай.", "Put the answer back into the equation.")],
             (f"$u = {t(U)}$, $v = {t(V)}$ гэвэл $u^3 + {kk}u = v^3 + {kk}v$, $(u - v)(u^2 + uv + v^2 + {k}) = 0$. $u^2 + uv + v^2$ хэзээ ч сөрөг биш тул хоёр дахь үржигдэхүүн эерэг. Иймд $u = v$, ${t(U)} = {t(V)}$, $x = {rat(s)}$.",
              f"With $u = {t(U)}$ and $v = {t(V)}$ we have $u^3 + {kk}u = v^3 + {kk}v$, so $(u - v)(u^2 + uv + v^2 + {k}) = 0$. $u^2 + uv + v^2$ is never negative, so the second factor is positive. Therefore $u = v$, ${t(U)} = {t(V)}$ and $x = {rat(s)}$."),
             ("Хоёр тал ижил бүтэцтэй. Хоёр хаалтыг $u$, $v$ гэж тэмдэглээд кубын ялгаврыг ашиглаарай.", "The two sides have the same structure. Call the brackets $u$ and $v$ and use the difference of cubes."), [f"Eq(len(real_roots(Poly({e}, x))), 1)", f"Eq(({e}).subs(x, {s}), 0)"])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Нэг оновчтой ажиглалт урт тооцоог орлоно.", "One good observation replaces long working."),
          ("Олон гишүүнтийн бүтцийг шинэ нөхцөлд хэрэглэх.", "Use the structure of polynomials in a new situation."),
          ("Мэдэгдэж байгаа язгуур, тэгш хэм, хасагдах гишүүдийг эхлээд хайна.", "First look for a known zero, a symmetry or terms that cancel."))


@X_.kind("multi-step", 4, [((-1, 3), 5), ((2, 6), -4), ((-3, 7), 1)])
def _(z, c):
    a, b = z
    t = Q(a + b, 2)
    m = (t - a) * (t - b)
    e = sp.expand((x - a) * (x - b) * (x - c))
    same(e - m * (x - c), (x - c) * (x - t) ** 2)
    al = sorted([(a, 1), (b, 1), (c, 1)])
    co = "(" + pl((x - a) * (x - b)) + (" + " if -m > 0 else " - ") + str(abs(m)) + ")" if m else ""
    return P(f"Шулуун $({c},\\ 0)$ цэгийг дайрч, $y = {fc(1, al)}$ функцийн графикийг өөр нэг цэгт шүргэнэ. Энэ шулуун $x$ тэнхлэг биш. Шүргэх цэгийн $x$ координатыг олоорой.",
             f"A straight line passes through the point $({c},\\ 0)$ and touches the graph of $y = {fc(1, al)}$ at another point. The line is not the $x$-axis. Find the $x$-coordinate of the point where it touches.",
             n(t), [w(Q(a + b + c, 3), "all-three", "Гурван язгуурын дундаж биш. Шулуун дайрсан язгуур ялгаатай үүрэгтэй.", "It is not the mean of the three zeros. The zero on the line plays a different part."), w(Q(a + c, 2), "wrong-pair", "Шулуун дээр байгаа язгуур биш, үлдсэн хоёр язгуурыг авна.", "Use the two zeros that are not on the line."),
                    w(Q(b + c, 2), "wrong-pair", "Шулуун дээр байгаа язгуур биш, үлдсэн хоёр язгуурыг авна.", "Use the two zeros that are not on the line."), w(0 if t != 0 else 1, "intercept", "Энэ цэгт шүргэх эсэхийг давхар язгуураар шалгаарай.", "Check with a double zero whether the line touches here.")],
             (f"Шулууныг $y = m({pl(x - c)})$ гэе. Ерөнхий цэгүүдэд $({pl(x - c)})\\left({fc(1, sorted([(a, 1), (b, 1)]))} - m\\right) = 0$. Шүргэх үед ${fc(1, sorted([(a, 1), (b, 1)]))} = m$ квадрат тэгшитгэл давхар шийдтэй. $y = {fc(1, sorted([(a, 1), (b, 1)]))}$ параболын тэгш хэмийн тэнхлэг дээр $x = \\frac{{{a} + {b}}}{{2}} = {rat(t)}$.",
              f"Write the line as $y = m({pl(x - c)})$. At the common points $({pl(x - c)})\\left({fc(1, sorted([(a, 1), (b, 1)]))} - m\\right) = 0$. When the line touches, the quadratic equation ${fc(1, sorted([(a, 1), (b, 1)]))} = m$ has a double solution. It lies on the axis of symmetry of the parabola $y = {fc(1, sorted([(a, 1), (b, 1)]))}$: $x = \\frac{{{a} + {b}}}{{2}} = {rat(t)}$."),
             ("Шулуун ба муруйн тэгшитгэлийг тэнцүүлэхэд нийтлэг үржигдэхүүн гарна.", "Set the line equal to the curve: a common factor appears."), [f"Eq(expand((x-({a}))*(x-({b}))*(x-({c})) - ({m})*(x-({c}))), expand((x-({c}))*(x-({t}))**2))"])


@X_.kind("figure", 4, [(1,), (2,), (3,)])
def _(a):
    # count small cubes for a real case
    N = a + 4
    c = (N - a) // 2
    inside = lambda i: c <= i < c + a
    left = sum(1 for i in range(N) for j in range(N) for k in range(N) if not ((inside(i) and inside(j)) or (inside(j) and inside(k)) or (inside(i) and inside(k))))
    e = n_**3 - 3 * a * a * n_ + 2 * a**3
    assert e.subs(n_, N) == left
    same(e, (n_ - a) ** 2 * (n_ + 2 * a))
    ans = f"$(n - {a})^2(n + {2*a})$"
    s, q = 5.0, 1.5
    from bank_kit import _DEPTH as D_
    f = lambda u, v, z: (u + v * D_[0], v * D_[1] + z)
    lo, hi = (s - q) / 2, (s + q) / 2
    sq = {"a": [f(lo, 0, lo), f(hi, 0, lo), f(hi, 0, hi), f(lo, 0, hi)], "b": [f(lo, lo, s), f(hi, lo, s), f(hi, hi, s), f(lo, hi, s)], "c": [f(s, lo, lo), f(s, hi, lo), f(s, hi, hi), f(s, lo, hi)]}
    more = {f"{k}{i}": p for k, v in sq.items() for i, p in enumerate(v)}
    ex = [o for k in sq for o in (polygon(*(f"{k}{i}" for i in range(4)), fill=True), *(seg(f"{k}{i}", f"{k}{(i+1) % 4}") for i in range(4)))]
    more["z"] = (s / 2, lo - .45)
    ex.append(note("z", str(a)))
    one = 3 * a * a
    return P(f"Ирмэг нь $n$ см кубын эсрэг талсуудын гурван хос бүрийн голоор ${a}$ см талтай квадрат нүх нэвт гаргажээ. Нүхнүүдийн ирмэг кубын ирмэгтэй параллель, $n > {a}$. Үлдсэн биеийн эзэлхүүнийг (см³) $n$-ээр илэрхийлж, үржигдэхүүнд бүрэн задлаарай. Зураг масштабгүй.",
             f"Square holes with side ${a}$ cm are cut straight through a cube with edge $n$ cm, through the middles of all three pairs of opposite faces. The edges of the holes are parallel to those of the cube, and $n > {a}$. Write the volume (cm³) that is left in terms of $n$, completely factored. Not to scale.",
             ans, [w(f"$n^3 - {3*a*a}n$".replace("- 3n", "- 3n"), "overlap", "Гурван нүхний нийтлэг хэсгийг гурван удаа хасчээ. Нэг л удаа хасах ёстой.", "The common part of the three holes has been subtracted three times. It should be subtracted once."), w(f"$(n - {a})^3$", "cube-cut", "Нүхнүүдийг хасахад жижиг куб үлдэхгүй.", "What is left is not a smaller cube."),
                   w(f"$(n - {a})(n + {2*a})$", "square-lost", f"$(n - {a})$ хоёр удаа орно.", f"The factor $(n - {a})$ appears twice."), w(f"$(n + {a})^2(n - {2*a})$", "signs", f"$n = {a}$ үед биеэс юу ч үлдэхгүй. Үүнийг шалгаарай.", f"At $n = {a}$ nothing is left of the solid. Check this.")],
             (f"Нэг нүхний эзэлхүүн ${'' if a == 1 else a*a}n$. Гурван нүх голд нь ${a}$ см ирмэгтэй кубаар огтлолцоно. Энэ куб гурван нүхний нийлбэрт $3$ удаа орох тул $2$ удаагийнхыг буцааж нэмнэ: $n^3 - {one}n + {2*a**3}$. $n = {a}$ нь язгуур. Хуваавал $(n - {a})(n^2 + {'' if a == 1 else a}n - {2*a*a})$, цааш $(n - {a})^2(n + {2*a})$.",
              f"One hole has volume ${'' if a == 1 else a*a}n$. The three holes meet in a cube of edge ${a}$ cm at the centre. It is counted $3$ times in the sum of the three holes, so $2$ of these are added back: $n^3 - {one}n + {2*a**3}$. $n = {a}$ is a zero. Division gives $(n - {a})(n^2 + {'' if a == 1 else a}n - {2*a*a})$ and then $(n - {a})^2(n + {2*a})$."),
             (f"Гурван нүхний нийтлэг хэсэг ямар биет вэ? Мөн $n = {a}$ үед эзэлхүүн хэд болохыг бодоорой.", f"What solid do the three holes have in common? Also think what the volume becomes at $n = {a}$."), [f"Eq(expand((n-{a})**2*(n+{2*a})), n**3 - {one}*n + {2*a**3})", f"Eq({N}**3 - {one}*{N} + {2*a**3}, {left})"], fig=box_fig(s, s, s, labels=(None, None, "n"), extra=ex, more=more, height=200))


@X_.kind("multi-step", 4, [(3, 1), (4, 1), (4, 2)])
def _(b, c):
    e = x**3 - b * x + c
    r = sp.Poly(e, x).nroots(n=30)
    assert all(abs(sp.im(v)) < 1e-20 for v in r)
    g = sp.expand(x * (x - b) ** 2 - c * c)
    assert all(abs(g.subs(x, v**2)) < 1e-15 for v in r) and len({round(float(v) ** 2, 8) for v in r}) == 3
    A_ = lambda z: f"$g(x) = {pl(z)}$"
    return P(f"$f(x) = {pl(e)}$ гурван өөр бодит язгууртай. Тэргүүлэх коэффициент нь $1$, язгуурууд нь $f(x)$-ийн язгууруудын квадратууд байх $g(x)$ куб олон гишүүнтийг стандарт хэлбэрээр бичээрэй.",
             f"$f(x) = {pl(e)}$ has three different real zeros. Write in standard form the cubic polynomial $g(x)$ with leading coefficient $1$ whose zeros are the squares of the zeros of $f(x)$.",
             A_(g), [w(A_(x**3 - b * b * x + c * c), "coefficients-squared", "Коэффициентүүдийг квадрат зэрэгт дэвшүүлсэн нь язгууруудыг дэвшүүлсэнтэй адил биш.", "Squaring the coefficients is not the same as squaring the zeros."), w(A_(g + 2 * c * c), "constant-sign", "Сул гишүүний тэмдгийг шалгаарай: язгуурууд нь эерэг тул $g(0) < 0$.", "Check the sign of the constant term: the zeros are positive, so $g(0) < 0$."),
                      w(A_(x**3 + 2 * b * x**2 + b * b * x - c * c), "middle-sign", f"$(x - {b})^2$-ийн дунд гишүүний тэмдгийг шалгаарай.", f"Check the sign of the middle term of $(x - {b})^2$."), w(A_(x**3 + b * b * x - c * c), "middle-missing", f"$(x - {b})^2$-ийн дунд гишүүнийг орхижээ.", f"The middle term of $(x - {b})^2$ is missing.")],
             (f"$f(x) = 0$ бол $x(x^2 - {b}) = -{c}$. Хоёр талыг квадрат зэрэгт дэвшүүлбэл $x^2(x^2 - {b})^2 = {c*c}$. $u = x^2$ гэвэл $u(u - {b})^2 - {c*c} = 0$. $f$-ийн язгуур бүрийн квадрат энэ куб тэгшитгэлийг хангана. Иймд {A_(g)}.",
              f"If $f(x) = 0$, then $x(x^2 - {b}) = -{c}$. Squaring gives $x^2(x^2 - {b})^2 = {c*c}$. With $u = x^2$ this is $u(u - {b})^2 - {c*c} = 0$. The square of every zero of $f$ satisfies this cubic equation. So {A_(g)}."),
             ("Сондгой зэрэгтэй гишүүдийг нэг талд үлдээгээд хоёр талыг квадрат зэрэгт дэвшүүлээрэй.", "Keep the terms with odd powers on one side and square both sides."), [f"Eq(expand(({g}).subs(x, x**2) + ({e})*({e}).subs(x, -x)), 0)"])


@X_.kind("figure", 4, [(2, 1, 1), (3, 2, 1), (3, 1, 2)])
def _(p, q, s):
    """zeros of x^4 - Bx^2 - t at ±ps, ±qs."""
    B_ = (p * p + q * q) * s * s
    t = -(p * q * s * s) ** 2
    same(x**4 - B_ * x**2 - t, (x**2 - (p * s) ** 2) * (x**2 - (q * s) ** 2))
    AB, BC = (p - q), 2 * q
    r = Q(BC, AB)
    rel = ("$BC = AB$", "$BC = AB$") if r == 1 else (f"$BC = {rat(r)}AB$", f"$BC = {rat(r)}AB$")
    k, m = Q(q, 1), Q(p, 1)
    f = lambda v: v**4 - B_ * v * v
    sx, sy = 1.25 / s, 4.0 / (B_ * B_ / 4)
    M = sqrt(B_) * 1.06
    pts = {f"c{i}": (sx * (-M + 2 * M * i / 100), sy * f(-M + 2 * M * i / 100)) for i in range(101)}
    ids = [f"c{i}" for i in range(101)]
    pts |= {"l": (-sx * M - .8, sy * t), "r": (sx * M + .8, sy * t), "A": (-sx * p * s, sy * t), "B": (-sx * q * s, sy * t), "C": (sx * q * s, sy * t), "D": (sx * p * s, sy * t), "nm": (sx * M + 1.7, sy * t), "u": (0, .9), "v": (0, -4.6), "e": (-sx * M - .8, 0), "g": (sx * M + .8, 0)}
    objs = [polygon(*ids, *ids[-2:0:-1], color="accent"), seg("l", "r", color="blue"), note("nm", "y = t"), seg("v", "u"), seg("e", "g")]
    return P(f"$y = t$ хэвтээ шулуун $y = x^4 - {B_}x^2$ функцийн графикийг зүүнээс баруун тийш $A$, $B$, $C$, $D$ цэгүүдэд огтолно (зураг). {rel[0]} бол $t$-г олоорой. Зураг масштабгүй.",
             f"The horizontal line $y = t$ meets the graph of $y = x^4 - {B_}x^2$ at $A$, $B$, $C$ and $D$ from left to right, as in the figure. {rel[1]}. Find $t$. Not to scale.",
             n(t), [w(-t, "sign", "Шулуун $x$ тэнхлэгээс доогуур оршино.", "The line lies below the $x$-axis."), w(-Q(B_ * B_, 4), "lowest", "Энэ бол функцийн хамгийн бага утга. Тэнд $A$ ба $B$ давхцана.", "That is the least value of the function. There $A$ and $B$ would coincide."),
                    w(-p * q * s * s, "not-squared", "Тэгшитгэлийн сул гишүүн нь $x^2$-ын хоёр утгын үржвэр.", "The constant term of the equation is the product of the two values of $x^2$."), w(-B_, "coefficient", "Энэ бол $x^2$-ын коэффициент.", "That is the coefficient of $x^2$.")],
             (f"График $y$ тэнхлэгийн хувьд тэгш хэмтэй. $C$-ийн $x$ координатыг $c$ гэвэл $BC = 2c$, $CD = AB = {rat(Q(2) / r)}c$, иймд $D$-ийнх ${rat(1 + Q(2) / r)}c$. $x^4 - {B_}x^2 - t = 0$-д $x^2$-ын хоёр утгын нийлбэр ${B_}$: $c^2 + {rat((1 + Q(2) / r) ** 2)}c^2 = {B_}$, $c^2 = {(q*s)**2}$. Нөгөө утга ${(p*s)**2}$. Үржвэр нь $-t = {(q*s)**2} \\cdot {(p*s)**2}$, $t = {t}$.".replace("$1c", "$c").replace("= 1c$", "= c$"),
              f"The graph is symmetric about the $y$-axis. If $C$ has the $x$-coordinate $c$, then $BC = 2c$ and $CD = AB = {rat(Q(2) / r)}c$, so $D$ has ${rat(1 + Q(2) / r)}c$. In $x^4 - {B_}x^2 - t = 0$ the two values of $x^2$ add to ${B_}$: $c^2 + {rat((1 + Q(2) / r) ** 2)}c^2 = {B_}$, $c^2 = {(q*s)**2}$. The other value is ${(p*s)**2}$. Their product is $-t = {(q*s)**2} \\cdot {(p*s)**2}$, so $t = {t}$.".replace("$1c", "$c").replace("= 1c$", "= c$")),
             ("Тэгш хэмийг ашиглан $C$, $D$ цэгийн $x$ координатуудын харьцааг олоорой.", "Use the symmetry to find the ratio of the $x$-coordinates of $C$ and $D$."), [f"Eq(expand((x**2 - {(p*s)**2})*(x**2 - {(q*s)**2})), x**4 - {B_}*x**2 - ({t}))", f"Eq(Rational({2*q*s}, {(p-q)*s}), Rational({r.p},{r.q}))"], fig=geo_fig(pts, objs, show="ABCD", height=190))


PARTS = [A, B, C, D, E, F_, G, H, X_]
