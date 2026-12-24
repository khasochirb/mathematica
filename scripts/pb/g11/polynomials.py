# -*- coding: utf-8 -*-
"""Grade 11 · Polynomial functions.

Skill: read the ends of a graph from the leading term, pass between zeros,
factors and the graph, use multiplicity to say touch or cross, and use the
remainder and factor theorems to factor and to solve.
What goes wrong: the sign of a zero, a leading coefficient left out, a
multiplicity not counted in the degree, f(a) for the divisor x + a, stopping
after the first factor.
Can do it: from a graph, a table or a story write the polynomial, and from the
polynomial say where it is above the axis, what remainder it leaves and why.
"""
import math

from bank_kit import WHY, F, P, Part, Q, S, W, curve, geo_fig, lin, par, plane, pt, rat, seg, sg, table
from mn_numerals import suffix  # bank_kit puts scripts/i18n on the path

UNIT, PREFIX = "polynomial-functions", "g11-po"
TITLE = ("Олон гишүүнт функц", "Polynomial Functions")
BLURB = ("Үзүүрийн төлөв, язгуур ба үржигдэхүүн, давхрын тоо, Безугийн теорем ба түүний мөрдлөгөө.",
         "End behaviour, zeros and factors, multiplicity, and the remainder and factor theorems.")
MASTERY = {
    "skill": ("Олон гишүүнтийн үзүүрийн төлөв, язгуур, давхрын тоог тодорхойлж, Безугийн теорем ашиглан үлдэгдлийг олж, үржигдэхүүн болгон задална.",
              "Find the end behaviour, zeros and multiplicities of a polynomial, and use the remainder and factor theorems to find remainders and factor."),
    "mistakes": [
        ("$x + 2$ үржигдэхүүнээс $2$ язгуур гэж унших.", "Reading the zero $2$ from the factor $x + 2$."),
        ("Язгуураар нь тэгшитгэл бичихдээ тэргүүлэх коэффициентийг орхих.", "Leaving out the leading coefficient when building from zeros."),
        ("Тэгш давхрын тоотой язгуур дээр графикийг огтлуулах.", "Letting the graph cross at a zero of even multiplicity."),
        ("$x + a$-д хуваахад гарах үлдэгдлийг $f(a)$ гэж бодох.", "Taking $f(a)$ for the remainder on division by $x + a$."),
        ("Нэг үржигдэхүүн олоод зогсох.", "Stopping after finding one factor."),
    ],
    "canDo": ("График, хүснэгт, өгүүлбэрээс олон гишүүнтийг бичиж, график тэнхлэгийн аль талд байгааг, хуваахад ямар үлдэгдэл гарахыг тайлбарлана.",
              "Write a polynomial from a graph, a table or a story, and explain where its graph lies and what remainder it leaves."),
}
WHY.update({
    "zero-sign": ("Язгуурын тэмдгийг сольжээ. Үржигдэхүүнийг тэг болгодог $x$-ийг олоорой.", "The signs of the zeros are changed. Find the $x$ that makes each factor zero."),
    "lead": ("Тэргүүлэх коэффициентийг олоогүй байна. Язгуураас өөр цэгийг орлуулж шалгаарай.", "The leading coefficient was not found. Check with a point that is not a zero."),
    "lead-sign": ("Тэргүүлэх коэффициентийн тэмдэг буруу байна.", "The sign of the leading coefficient is wrong."),
    "missed": ("Зарим хариуг орхижээ.", "Part of the answer is missing."),
    "power": ("Хаалтын зэрэг $x$-ийн коэффициентод ч хамаарна.", "The power of the bracket applies to the coefficient of $x$ as well."),
    "exp": ("Зэргийн илтгэгчийг буруу нэгтгэжээ.", "The exponents were combined in the wrong way."),
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Нэг тоо авч шалгаарай.", "The inequality points the wrong way. Test one number."),
    "strict": ("Хязгаарын цэг дээрх утгыг шалгаарай.", "Check the value at the end point itself."),
    "swap": ("Хоёр язгуурын үүргийг сольжээ. Тэгш давхрын тоотой бол шүргэж, сондгой бол огтолно.", "The two zeros are swapped. Even multiplicity touches, odd multiplicity crosses."),
    "mult": ("Давхрын тоог бүрэн тоолоогүй байна.", "The multiplicity was not fully counted."),
    "complement": ("Энэ нь функц эсрэг тэмдэгтэй байх хэсэг. Завсар бүрээс нэг тоо шалгаарай.", "That is where the sign is the opposite one. Test one number in every gap."),
    "wrong-input": ("$x - a$-д хуваахад $f(a)$ үлдэнэ. Орлуулсан тооныхоо тэмдгийг шалгаарай.", "Division by $x - a$ leaves $f(a)$. Check the sign of the number you put in."),
    "stopped": ("Энэ нь дуусаагүй. Квадрат гурван гишүүнт цааш задарна.", "This is not finished. The quadratic factors further."),
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "no-rem": ("Үлдэгдлийг тооцоогүй байна.", "The remainder was left out."),
    "example": ("Тохирох жишээ, тохирохгүй жишээ хоёул олдох уу? Хоёуланг нь хайгаад үзээрэй.", "Is there both an example that fits and one that does not? Look for both."),
    "shift-way": ("Хэвтээ шилжилтийн чиглэлийг эсрэгээр авчээ.", "The sideways shift went the wrong way."),
    "parity": ("Тэгш, сондгойг шалгаарай.", "Check even against odd."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def end(v, case):
    """The ending alone, for a number read last inside a formula: $f(5)$-ыг, $(x - 2)$-т."""
    return suffix(int(v), case)


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def pol(cs, x="x"):
    """Coefficients from the highest power down, as printed."""
    d, out = len(cs) - 1, ""
    for i, c in enumerate(cs):
        c, e = Q(c), d - i
        if c == 0:
            continue
        v = "" if e == 0 else x if e == 1 else f"{x}^{{{e}}}" if e > 9 else f"{x}^{e}"
        body = rat(abs(c)) if not v else co(abs(c), v)
        out += (("-" if c < 0 else "") + body) if not out else f" {'-' if c < 0 else '+'} {body}"
    return out or "0"


def mul(*ps):
    r = [Q(1)]
    for p in ps:
        s = [Q(0)] * (len(r) + len(p) - 1)
        for i, a in enumerate(r):
            for j, b in enumerate(p):
                s[i + j] += a * b
        r = s
    return r


def rts(*rs, a=1):
    return mul([a], *[[1, -Q(r)] for r in rs])


def ev(cs, x):
    v = Q(0)
    for c in cs:
        v = v * Q(x) + Q(c)
    return v


def fs(*rm, a=1):
    """a(x - r)^m... as printed; a zero at 0 goes first."""
    rm = [r if isinstance(r, tuple) else (r, 1) for r in rm]
    rm = [r for r in rm if r[0] == 0] + [r for r in rm if r[0] != 0]
    e = lambda m: f"^{m}" if m > 1 else ""
    return co(a, "".join(("x" if r == 0 else f"({lin(1, -Q(r))})") + e(m) for r, m in rm))


def xs(*v):
    return "$" + ",\\ ".join(f"x = {rat(t)}" for t in sorted(map(Q, v))) + "$"


def vals(**kw):
    return "$" + ",\\ ".join(f"{k} = {rat(v)}" for k, v in kw.items()) + "$"


def X(cs):
    """The same polynomial for sympy."""
    d = len(cs) - 1
    return "(" + " + ".join(f"({S(c)})*x**{d-i}" for i, c in enumerate(cs)) + ")"


def XF(*rm, a=1):
    rm = [r if isinstance(r, tuple) else (r, 1) for r in rm]
    return f"(({S(a)})" + "".join(f"*(x-({S(r)}))**{m}" for r, m in rm) + ")"


def same(p, q):
    return f"Eq(expand({p} - {q}), 0)"


def at(p, x, v):
    return f"Eq({p}.subs(x, {S(x)}), {S(v)})"


def ors(*parts):
    return " эсвэл ".join(f"${p}$" for p in parts), " or ".join(f"${p}$" for p in parts)


def solves(p, rel, *tests):
    """tests: (x, True/False) points that must or must not satisfy p rel 0."""
    neg = {"<": ">=", ">": "<=", "<=": ">", ">=": "<"}
    return [f"{p}.subs(x, {S(v)}) {rel if ok else neg[rel]} 0" for v, ok in tests]


def graph(*cs, x=(-5, 5), y=(-5, 5), **kw):
    if "points" in kw:
        kw["points"] = [(float(p[0]), float(p[1]), *p[2:]) for p in kw["points"]]
    paths = []
    for c in cs:
        paths += curve(lambda t, c=c: float(sum(float(k) * t ** (len(c) - 1 - i) for i, k in enumerate(c))), x, y, 160)
    return plane(x=x, y=y, paths=paths, **kw)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тэргүүлэх гишүүн ба үзүүрийн төлөв", "Leading term and end behaviour"),
         ("Графикийн хоёр үзүүрийг зөвхөн тэргүүлэх гишүүн шийднэ.", "The leading term alone decides both ends of the graph."),
         ("Тэргүүлэх гишүүнийг олж, үзүүрийн төлөв ба эргэлтийн цэгийн тоотой холбох.", "Find the leading term and connect it with the ends and the turning points."),
         ("Тэгш зэрэг: үзүүрүүд нэг зүг рүү. Сондгой зэрэг: эсрэг зүг рүү. $n$ зэрэгт хамгийн ихдээ $n - 1$ эргэлтийн цэг бий.", "Even degree: the ends agree. Odd degree: they are opposite. Degree $n$ has at most $n - 1$ turning points."))


def br(a, b):
    return f"({lin(a, b)})" if a > 0 else f"({rat(b)} - {co(-a, 'x')})"


@A.kind("direct", 2, [((-2, 3, 3), (1, 1, 2)), ((-3, 1, 2), (2, -5, 3)), ((-1, 2, 5), (3, 1, 2))])
def _(p, q):
    (a, b, m), (c, d, k) = p, q
    L = a ** m * c ** k
    e = f"{br(a, b)}^{m}{br(c, d)}^{k}"
    T = lambda v, w=m + k: f"${co(v, f'x^{{{w}}}' if w > 9 else f'x^{w}')}$"
    t = lambda a, m: f"({co(a, 'x')})^{m} = {co(a**m, f'x^{m}')}" if a != 1 else f"x^{m}"
    return P(f"$f(x) = {e}$ олон гишүүнтийн тэргүүлэх гишүүнийг хаалтыг бүрэн задлахгүйгээр олоорой.", f"Find the leading term of $f(x) = {e}$ without expanding it fully.",
             T(L), [(T(a * c), "power"), (T(-L), "sign", ("Сөрөг коэффициентийн зэргийн тэмдгийг шалгаарай.", "Check the sign of the power of the negative coefficient.")), (T(L, m * k), "exp", ("Үржүүлэхэд илтгэгчүүд нэмэгдэнэ.", "In a product the exponents are added.")), (T(L, m + k - 1), "exp")],
             (f"Хаалт бүрийн тэргүүлэх гишүүн: ${t(a, m)}$ ба ${t(c, k)}$. Үржвэр нь {T(L)}.", f"The leading term of each bracket: ${t(a, m)}$ and ${t(c, k)}$. Their product is {T(L)}."),
             ("Хаалт бүрээс $x$-тэй гишүүнийг нь л аваарай.", "Take only the term with $x$ from each bracket."), [f"Eq(LC(expand(({a}*x+{b})**{m}*({c}*x+({d}))**{k}), x), {L})", f"Eq(degree(expand(({a}*x+{b})**{m}*({c}*x+({d}))**{k}), x), {m+k})"])


@A.kind("figure", 1, [([-2, 0, 6, 0, -2],), ([-2, 0, 6, 1],), ([2, 0, -8, 0, 3],)])
def _(cs):
    a, d = cs[0], len(cs) - 1
    T = lambda a, d: f"${a}x^{d}$"
    e = ("Хоёр үзүүр нэг зүг рүү заасан тул зэрэг тэгш", "Both ends point the same way, so the degree is even") if d == 4 else ("Хоёр үзүүр эсрэг зүг рүү заасан тул зэрэг сондгой", "The ends point opposite ways, so the degree is odd")
    s = ("баруун үзүүр дээш тул коэффициент эерэг", "the right end goes up, so the coefficient is positive") if a > 0 else ("баруун үзүүр доош тул коэффициент сөрөг", "the right end goes down, so the coefficient is negative")
    return P("Графикт дүрсэлсэн олон гишүүнтийн тэргүүлэх гишүүн $ax^n$ хэлбэртэй. Энд $a$ нь $2$ эсвэл $-2$, $n$ нь $3$ эсвэл $4$. Тэргүүлэх гишүүнийг бичээрэй.", "The polynomial in the graph has a leading term $ax^n$, where $a$ is $2$ or $-2$ and $n$ is $3$ or $4$. Write the leading term.",
             T(a, d), [(T(-a, d), "lead-sign", ("Баруун үзүүр аль зүг рүү заасныг хараарай.", "Look at where the right end points.")), (T(a, 7 - d), "parity", ("Хоёр үзүүр нэг зүг рүү, эсвэл эсрэг зүг рүү заасныг хараарай.", "See whether the two ends point the same way or opposite ways.")), (T(-a, 7 - d), "parity", ("Зэргийн тэгш, сондгой ба коэффициентийн тэмдгийн аль аль нь буруу байна.", "Both the parity of the degree and the sign of the coefficient are wrong."))],
             (f"{e[0]}: $n = {d}$. Мөн {s[0]}: $a = {a}$.", f"{e[1]}: $n = {d}$. Also {s[1]}: $a = {a}$."), ("Эхлээд хоёр үзүүрийг жишиж, дараа нь баруун үзүүрийг хараарай.", "Compare the two ends first, then look at the right end."),
             [f"Eq({X(cs)}.subs(x, 100) > 0, {a > 0})", f"Eq({X(cs)}.subs(x, -100) > 0, {a * (-1) ** d > 0})"], fig=graph(cs, y=(-6, 6)))


@A.kind("compare", 2, [(1, 3, 50), (2, 3, 60), (1, 4, 20)])
def _(a, d, b):
    c = b // a
    f = pol([a, -b] + [0] * (d - 1))
    k = lambda v, s=">": f"$x {s} {v}$"
    return P(f"$x > 0$ үед $f(x) = {f}$ функцийн утга эерэг байх бүх $x$-ийг олоорой. Тэнцэтгэл бишээр бичээрэй.", f"For $x > 0$, find every $x$ at which $f(x) = {f}$ is positive. Write it as an inequality.",
             k(c), [(f"$0 < x < {c}$", "flip"), (k(c, "\\ge"), "strict", (f"$x = {c}$ үед $f(x) = 0$, эерэг биш.", f"At $x = {c}$ the value is $0$, which is not positive.")), (k(0), "arith", ("Тэргүүлэх гишүүн зөвхөн $x$ хангалттай их үед давамгайлна. Жишээ нь $x = 1$ гэж шалгаарай.", "The leading term wins only when $x$ is large enough. Test $x = 1$.")), (k(b), "arith", ("$x$-ийн өмнөх коэффициентэд хуваахаа мартжээ.", "The division by the coefficient of $x$ was forgotten."))],
             (f"$f(x) = x^{d-1}({lin(a, -b)})$. $x > 0$ үед $x^{d-1} > 0$ тул ${lin(a, -b)} > 0$, $x > {c}$.", f"$f(x) = x^{d-1}({lin(a, -b)})$. For $x > 0$ we have $x^{d-1} > 0$, so ${lin(a, -b)} > 0$ and $x > {c}$."),
             (f"$x^{d-1}$-ийг хаалтаас гаргаарай.", f"Take out the factor $x^{d-1}$."), [at(X([a, -b] + [0] * (d - 1)), c, 0), *solves(X([a, -b] + [0] * (d - 1)), ">", (1, False), (c - 1, False), (c + 1, True))])


@A.kind("reverse", 2, [(1, -3, 4, -1), (-1, 4, 5, -1), (2, 6, 4, 1)])
def _(m, b, d, s):
    r = Q(-b, m)
    L = f"({b} - k)" if m < 0 else f"({lin(m, b, 'k')})"
    up = (s > 0) == (m > 0)
    rel, op = (">", "<") if up else ("<", ">")
    ends = {(4, -1): ("хоёр үзүүр хоёулаа доош заадаг", "both ends of the graph point down"), (5, -1): ("зүүн үзүүр дээш, баруун үзүүр доош заадаг", "the left end of the graph points up and the right end down"), (4, 1): ("хоёр үзүүр хоёулаа дээш заадаг", "both ends of the graph point up")}[(d, s)]
    k = lambda r, v=r: f"$k {r} {rat(v)}$"
    z = "<" if s < 0 else ">"
    return P(f"$y = {L}x^{d} + 2x^{d-1} - 5$ функцийн графикийн {ends[0]}. $k$-гийн бүх боломжит утгыг тэнцэтгэл бишээр бичээрэй.", f"For $y = {L}x^{d} + 2x^{d-1} - 5$, {ends[1]}. Write all possible values of $k$ as an inequality.",
             k(rel), [(k(op), "flip"), (k("\\ge" if up else "\\le"), "strict", (f"$k = {rat(r)}$ үед $x^{d}$ гишүүн алга болж, зэрэг буурна.", f"At $k = {rat(r)}$ the term with $x^{d}$ disappears and the degree drops.")), (k(z, 0), "arith", (f"$k$ биш, $x^{d}$-ийн коэффициент бүхэлдээ {'сөрөг' if s < 0 else 'эерэг'} байна.", f"Not $k$ but the whole coefficient of $x^{d}$ must be {'negative' if s < 0 else 'positive'}.")), (k(rel, -r), "sign")],
             (f"Ийм үзүүртэй байхын тулд тэргүүлэх коэффициент {'сөрөг' if s < 0 else 'эерэг'} байна: ${L[1:-1]} {z} 0$. Эндээс ${k(rel)[1:-1]}$.", f"For such ends the leading coefficient must be {'negative' if s < 0 else 'positive'}: ${L[1:-1]} {z} 0$. So ${k(rel)[1:-1]}$."),
             ("Энэ үзүүрийн төлөвт тэргүүлэх коэффициент ямар тэмдэгтэй байх вэ?", "What sign does the leading coefficient have for these ends?"), [f"Eq(({m}*k+{b}).subs(k, {S(r)}), 0)", f"({m}*k+{b}).subs(k, {S(r + (1 if up else -1))}) {z} 0"])


TURN = [([Q(1, 5), 0, -2, 0, Q(9, 5) - Q(5, 2)], 2), ([Q(1, 10), 0, Q(-13, 10), 0, Q(36, 10), 3], 1), ([Q(1, 10), 0, Q(-14, 10), 0, Q(49, 10), 0, Q(-36, 10) - 2], 2)]


@A.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    cs, z = TURN[i]
    d = len(cs) - 1
    e = ("Хоёр үзүүр нэг зүг рүү заасан тул зэрэг тэгш", "Both ends point the same way, so the degree is even") if d % 2 == 0 else ("Хоёр үзүүр эсрэг зүг рүү заасан тул зэрэг сондгой", "The ends point opposite ways, so the degree is odd")
    return P("Олон гишүүнтийн бүх эргэлтийн цэг зурагт харагдаж байна. Энэ олон гишүүнтийн зэрэг хамгийн багадаа хэд вэ?", "All the turning points of a polynomial can be seen in the graph. What is the smallest degree it can have?",
             n(d), [(n(d - 1), "arith", ("Энэ нь эргэлтийн цэгийн тоо. Зэрэг түүнээс дор хаяж нэгээр их.", "That is the number of turning points. The degree is at least one more.")), (n(z), "arith", ("Энэ нь $x$ тэнхлэгтэй огтлолцох цэгийн тоо. Эргэлтийн цэгийг тоолоорой.", "That is the number of points on the $x$-axis. Count the turning points.")), (n(d + 1), "arith", ("Үүнээс бага зэрэг хангалттай. $n$ зэрэгт $n - 1$ хүртэл эргэлтийн цэг бий.", "A smaller degree is enough. Degree $n$ allows up to $n - 1$ turning points."))],
             (f"Эргэлтийн цэг ${d-1}$ байна. $n - 1 \\ge {d-1}$ тул $n \\ge {d}$. {e[0]}, энэ нь $n = {d}$ байхтай таарна.", f"There are ${d-1}$ turning points. $n - 1 \\ge {d-1}$ gives $n \\ge {d}$. {e[1]}, which agrees with $n = {d}$."),
             ("Толгод ба хотгорыг тоолоорой.", "Count the hills and the valleys."), [f"Eq(len(real_roots(diff({X(cs)}, x))), {d-1})", f"Eq(len(real_roots({X(cs)})), {z})"], fig=graph(cs, y=(-6, 6), x=(-5, 5)))


@A.kind("reverse", 3, [(2, 1, 3, 6), (3, -2, 5, -12), (4, 3, -1, 2)])
def _(m, p, q, c):
    k = Q(c, m)
    e = f"(kx^2 {sg(p)})({lin(m, q)}) {sg(-c)}x^3"
    K = lambda v: f"$k = {rat(v)}$"
    return P(f"$f(x) = {e}$ олон гишүүнтийн зэрэг $2$. $k$-г олоорой.", f"The polynomial $f(x) = {e}$ has degree $2$. Find $k$.",
             K(k), [(K(-k), "sign"), (K(c), "arith", (f"$kx^2$-ийг ${m}x$-ээр үржүүлэхэд ${m}kx^3$ гарна, $kx^3$ биш.", f"$kx^2$ times ${m}x$ is ${m}kx^3$, not $kx^3$.")), (K(c - m), "arith", (f"{W(m, 'acc')} хасах биш, {W(m, 'dat')} хуваах хэрэгтэй.", f"Divide by ${m}$, do not subtract it.")), (K(0), "arith", ("$k = 0$ үед $x^3$ гишүүн үлдэнэ.", "At $k = 0$ a term with $x^3$ is left."))],
             (f"$x^3$-ийн коэффициент ${m}k {sg(-c)}$. Зэрэг $2$ байхын тулд энэ нь $0$: $k = {rat(k)}$. Тэгэхэд $x^2$-ийн коэффициент ${co(q, 'k')} = {rat(q*k)}$ нь $0$ биш.", f"The coefficient of $x^3$ is ${m}k {sg(-c)}$. For degree $2$ it must be $0$, so $k = {rat(k)}$. Then the coefficient of $x^2$ is ${co(q, 'k')} = {rat(q*k)}$, which is not $0$."),
             ("$x^3$-тэй гишүүнүүдийг цуглуулаарай.", "Collect the terms with $x^3$."), [f"Eq(degree(expand(({S(k)}*x**2+({p}))*({m}*x+({q})) - ({c})*x**3), x), 2)"])


@A.kind("multi-step", 3, [([2, 0, -1, 0], [-3, 0, 1]), ([3, 1, 0], [-2, 0, 0, -5]), ([-1, 0, 2, 0], [2, 0, 0, -1, 0])])
def _(f, g):
    a, m, b, k = f[0], len(f) - 1, g[0], len(g) - 1
    T = lambda v, e: f"${co(v, f'x^{{{e}}}' if e > 9 else f'x^{e}')}$"
    L = a * b ** m
    return P(f"$f(x) = {pol(f)}$, $g(x) = {pol(g)}$ бол $f(g(x))$ олон гишүүнтийн тэргүүлэх гишүүнийг олоорой.", f"$f(x) = {pol(f)}$ and $g(x) = {pol(g)}$. Find the leading term of the polynomial $f(g(x))$.",
             T(L, m * k), [(T(a * b, m * k), "power", (f"${b}$ коэффициент ч ${m}$ зэрэгт дэвшинэ.", f"The coefficient ${b}$ is raised to the power ${m}$ as well.")), (T(L, m + k), "exp", ("Энд үржүүлэлт биш, орлуулга хийж байна. Зэргүүд үржигдэнэ.", "This is a substitution, not a product. The degrees multiply.")), (T(b * a ** k, m * k), "swap", ("Энэ нь $g(f(x))$-ийн тэргүүлэх гишүүн.", "That is the leading term of $g(f(x))$.")), (T(-L, m * k), "sign")],
             (f"$g(x)$-ийн тэргүүлэх гишүүнийг $f(x)$-ийн тэргүүлэх гишүүнд орлуулна: ${co(a, f'({co(b, f'x^{k}')})^{m}')} = {T(L, m*k)[1:-1]}$.", f"Put the leading term of $g(x)$ into the leading term of $f(x)$: ${co(a, f'({co(b, f'x^{k}')})^{m}')} = {T(L, m*k)[1:-1]}$."),
             ("Бусад гишүүнийг орхиж, зөвхөн хоёр тэргүүлэх гишүүнийг авч үзээрэй.", "Forget the other terms and use only the two leading terms."), [f"Eq(LC(expand({X(f)}.subs(x, {X(g)})), x), {L})", f"Eq(degree(expand({X(f)}.subs(x, {X(g)})), x), {m*k})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Язгуур ба үржигдэхүүн", "Zeros and factors"),
         ("$r$ язгуур бүрт $x - r$ үржигдэхүүн харгалзана. Тэргүүлэх коэффициентийг өөр нэг цэгээс олно.", "Every zero $r$ gives a factor $x - r$. The leading coefficient comes from one more point."),
         ("Үржигдэхүүн, график, хүснэгтээс язгуурыг уншиж, олон гишүүнтийг сэргээх.", "Read zeros from factors, a graph or a table, and rebuild the polynomial."),
         ("$y = a(x - p)(x - q)(x - r)$: эхлээд язгуурууд, дараа нь $a$.", "$y = a(x - p)(x - q)(x - r)$: first the zeros, then $a$."))


@B.kind("direct", 1, [(2, -3, 4), (3, 5, -2), (4, -1, 6)])
def _(m, b, c):
    r, s = Q(-b, m), -c
    e = f"x({lin(m, b)})({lin(1, c)})"
    return P(f"$y = {e}$ функцийн бүх язгуурыг өсөх дарааллаар бичээрэй.", f"Write all the zeros of $y = {e}$ in increasing order.",
             xs(0, r, s), [(xs(0, -r, -s), "zero-sign"), (xs(r, s), "missed", ("$x$ өөрөө бас үржигдэхүүн. Тиймээс $0$ нь язгуур.", "The $x$ in front is a factor too, so $0$ is a zero.")), (xs(0, -b, s), "arith", (f"${lin(m, b)} = 0$-ийг бодохдоо {W(m, 'dat')} хуваахаа мартжээ.", f"In ${lin(m, b)} = 0$ the division by ${m}$ was forgotten."))],
             (f"$x = 0$; ${lin(m, b)} = 0$, $x = {rat(r)}$; ${lin(1, c)} = 0$, $x = {s}$.",) * 2,
             ("Гурван үржигдэхүүн тус бүрийг тэгтэй тэнцүүлээрэй.", "Set each of the three factors equal to zero."), [at(f"(x*({m}*x+({b}))*(x+({c})))", v, 0) for v in (0, r, s)])


@B.kind("multi-step", 2, [(1, 2), (1, 3), (2, 3)])
def _(p, q):
    cs = [1, 0, -(p * p + q * q), 0, p * p * q * q]
    return P(f"$y = {pol(cs)}$ функцийн бүх язгуурыг олоорой. ($x^2 = t$ гэж орлуулж болно.)", f"Find all the zeros of $y = {pol(cs)}$. (You may write $x^2 = t$.)",
             xs(-q, -p, p, q), [(xs(p * p, q * q), "arith", ("Эдгээр нь $t$-гийн утга. $x^2 = t$-ээс $x$-ийг олно.", "Those are the values of $t$. Now find $x$ from $x^2 = t$.")), (xs(p, q), "missed", ("$x^2 = t$ нь эерэг, сөрөг хоёр шийдтэй.", "$x^2 = t$ has a positive and a negative solution.")), (xs(-q * q, -p * p), "arith", (f"$x^2 = {q*q}$ нь $x = {q*q}$ ч, $x = {-q*q}$ ч гэсэн үг биш. Квадрат язгуур гаргаарай.", f"$x^2 = {q*q}$ does not mean $x = {q*q}$ or $x = {-q*q}$. Take the square root."))],
             (f"$t^2 - {p*p+q*q}t + {p*p*q*q} = (t - {p*p})(t - {q*q}) = 0$. $x^2 = {p*p}$ ба $x^2 = {q*q}$. Язгуурууд нь ${-q},\\ {-p},\\ {p},\\ {q}$.", f"$t^2 - {p*p+q*q}t + {p*p*q*q} = (t - {p*p})(t - {q*q}) = 0$. So $x^2 = {p*p}$ and $x^2 = {q*q}$, and the zeros are ${-q},\\ {-p},\\ {p},\\ {q}$."),
             ("$t$-гийн хувьд энэ бол энгийн квадрат тэгшитгэл.", "In $t$ this is an ordinary quadratic equation."), [same(X(cs), XF(-q, -p, p, q))])


@B.kind("figure", 2, [(-2, 1, 3, Q(1, 2)), (-3, -1, 2, Q(-1, 2)), (-1, 2, 4, Q(-1, 4))])
def _(p, q, r, a):
    cs = rts(p, q, r, a=a)
    y0 = cs[-1]
    Y = lambda *z, a=a: f"$y = {fs(*z, a=a)}$"
    u = y0 / a
    return P("Зурагт куб олон гишүүнтийн график өгчээ. Түүний тэгшитгэлийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", "The graph of a cubic polynomial is shown. Write its equation in factored form.",
             Y(p, q, r), [(Y(p, q, r, a=1), "lead", ("$y$ тэнхлэгтэй огтлолцох цэг таарахгүй байна. $a$-г олоорой.", "The crossing with the $y$-axis does not fit. Find $a$.")), (Y(-r, -q, -p), "zero-sign"), (Y(p, q, r, a=-a), "lead-sign")],
             (f"Язгуурууд ${p},\\ {q},\\ {r}$ тул $y = {fs(p, q, r, a=1).join(['a', ''])}$. $x = 0$ үед ${co(u, 'a')} = {rat(y0)}$, $a = {rat(a)}$.", f"The zeros are ${p},\\ {q},\\ {r}$, so $y = {fs(p, q, r, a=1).join(['a', ''])}$. At $x = 0$: ${co(u, 'a')} = {rat(y0)}$, so $a = {rat(a)}$."),
             ("Гурван язгуурыг уншаад, $y$ тэнхлэгтэй огтлолцох цэгээс $a$-г олоорой.", "Read the three zeros, then find $a$ from the crossing with the $y$-axis."), [at(XF(p, q, r, a=a), 0, y0)],
             fig=graph(cs, points=[(p, 0), (q, 0), (r, 0), (0, y0)]))


@B.kind("multi-step", 3, [((-2, 1, 3), 0, 12, 4), ((-1, 2, 5), 0, -10, 3), ((-3, -1, 2), 1, 24, 0)])
def _(z, x0, v, x1):
    u = ev(rts(*z), x0)
    a = Q(v) / u
    r, w = a * ev(rts(*z), x1), ev(rts(*z), x1)
    d = {**{t: "$0$" for t in z}, x0: n(v), x1: "?"}
    T = table(["$x$", *(n(t) for t in sorted(d))], [["$f(x)$", *(d[t] for t in sorted(d))]])
    return P(f"$f$ нь куб олон гишүүнт. Хүснэгтийн дутуу утгыг олоорой.{T}", f"$f$ is a cubic polynomial. Find the missing value in the table.{T}",
             n(r), [(n(w), "lead"), (n(-r), "sign"), (n(v * w), "lead", (f"$f({x0}) = {v}$ нь тэргүүлэх коэффициент биш. Түүгээр $a$-г олно.", f"$f({x0}) = {v}$ is not the leading coefficient. Use it to find $a$.")), (n(r + a), "arith")],
             (f"$f(x) = {'a' + fs(*z)}$. $f({x0}) = {co(u, 'a')} = {v}$ тул $a = {rat(a)}$. $f({x1}) = {rat(a)} \\cdot {par(w)} = {rat(r)}$.", f"$f(x) = {'a' + fs(*z)}$. From $f({x0}) = {co(u, 'a')} = {v}$ we get $a = {rat(a)}$. Then $f({x1}) = {rat(a)} \\cdot {par(w)} = {rat(r)}$."),
             ("Хүснэгтээс гурван язгуурыг олж, $f(x)$-ийг $a$-тай бичээрэй.", "Find the three zeros in the table and write $f(x)$ with an unknown $a$."), [at(XF(*z, a=a), x0, v), at(XF(*z, a=a), x1, r)])


@B.kind("reverse", 2, [(-1, 2, 4), (1, 3, -2), (-3, -1, 2)])
def _(p, q, r):
    _1, b, c, d = rts(p, q, r)
    V = lambda b, c, d: vals(b=b, c=c, d=d)
    return P(f"$y = x^3 + bx^2 + cx + d$ функцийн язгуурууд ${p},\\ {q},\\ {r}$. $b$, $c$, $d$-г олоорой.", f"The zeros of $y = x^3 + bx^2 + cx + d$ are ${p},\\ {q},\\ {r}$. Find $b$, $c$ and $d$.",
             V(b, c, d), [(V(-b, c, -d), "zero-sign"), (V(b, c, -d), "sign", ("Сул гишүүний тэмдгийг шалгаарай: гурван сөрөг тэмдэг үржигдэнэ.", "Check the sign of the constant term: three minus signs are multiplied.")), (V(-b, c, d), "sign")],
             (f"$y = {fs(p, q, r)} = ({pol(rts(p, q))})({lin(1, -r)}) = {pol([1, b, c, d])}$.",) * 2,
             ("Язгуураас үржигдэхүүнүүдийг бичээд хаалтыг задлаарай.", "Write the factors from the zeros and expand."), [same(XF(p, q, r), X([1, b, c, d]))])


@B.kind("multi-step", 2, [((-2, 1, 5), -3, 3), ((-4, 0, 2), 2, -5), ((-1, 3, 6), -2, 1)])
def _(z, a, s):
    new = [t - s for t in z]
    return P(f"$f(x)$ олон гишүүнтийн язгуурууд ${',\\ '.join(map(str, z))}$. $g(x) = {a}f({lin(1, s)})$ функцийн язгууруудыг олоорой.", f"The zeros of the polynomial $f(x)$ are ${',\\ '.join(map(str, z))}$. Find the zeros of $g(x) = {a}f({lin(1, s)})$.",
             xs(*new), [(xs(*[t + s for t in z]), "shift-way"), (xs(*z), "arith", ("Хэвтээ шилжилт язгуурыг өөрчилнө.", "The sideways shift does move the zeros.")), (xs(*[a * (t - s) for t in z]), "lead", (f"{W(a, 'ins')} үржүүлэхэд $y$ л өөрчлөгдөнө. $0$ нь $0$ хэвээр үлдэнэ.", f"Multiplying by ${a}$ changes only $y$, and $0$ stays $0$."))],
             (f"$g(x) = 0$ байхын тулд $f({lin(1, s)}) = 0$, өөрөөр хэлбэл ${lin(1, s)}$ нь ${',\\ '.join(map(str, z))}$ тоонуудын нэг. Эндээс $x$ нь ${',\\ '.join(map(str, new))}$.", f"$g(x) = 0$ means $f({lin(1, s)}) = 0$, so ${lin(1, s)}$ is one of ${',\\ '.join(map(str, z))}$. Then $x$ is ${',\\ '.join(map(str, new))}$."),
             (f"${lin(1, s)}$ нь $f$-ийн язгууртай тэнцүү байх ёстой.", f"${lin(1, s)}$ must equal a zero of $f$."), [at(f"({a}*{XF(*z)}.subs(x, x+({s})))", t, 0) for t in new])


@B.kind("compare", 3, [(6, -18, 5, 10), (-4, 10, 2, 8), (12, 3, -1, 20)])
def _(f0, g0, t, ft):
    c = Q(g0, f0)
    r = c * ft
    return P(f"$f$ ба $g$ куб олон гишүүнтүүд ижил гурван язгууртай. $f(0) = {f0}$, $g(0) = {g0}$, $f({t}) = {ft}$ бол $g({t})$-{end(t, 'acc')} олоорой.", f"The cubic polynomials $f$ and $g$ have the same three zeros. $f(0) = {f0}$, $g(0) = {g0}$ and $f({t}) = {ft}$. Find $g({t})$.",
             n(r), [(n(ft + g0 - f0), "arith", ("Утгууд нэмэгдэж биш, ижил тоогоор үржигдэж өөрчлөгдөнө.", "The values are not shifted but multiplied by the same number.")), (n(ft / c), "arith", ("Харьцааг урвуугаар нь авчээ.", "The ratio was used upside down.")), (n(-r), "sign")],
             (f"Язгуур нь ижил тул зөвхөн тэргүүлэх коэффициентээр ялгаатай: $g(x) = c \\cdot f(x)$. $c = {rat(c)}$, $g({t}) = {par(c)} \\cdot {ft} = {rat(r)}$.", f"With the same zeros they differ only in the leading coefficient: $g(x) = c \\cdot f(x)$. $c = {rat(c)}$ and $g({t}) = {par(c)} \\cdot {ft} = {rat(r)}$."),
             ("Хоёр функцийг үржигдэхүүнд задалсан хэлбэрээр бичвэл юугаараа ялгаатай вэ?", "Write both in factored form. In what do they differ?"), [f"Eq({S(c)}*{f0}, {g0})", f"Eq({S(c)}*{ft}, {S(r)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Язгуурын давхрын тоо", "Multiplicity"),
         ("Сондгой давхрын тоотой язгуур дээр график тэнхлэгийг огтолно, тэгш бол шүргэнэ.", "At a zero of odd multiplicity the graph crosses the axis, at an even one it touches."),
         ("Давхрын тоог томьёо, график, хүснэгтээс тодорхойлж, зэрэгтэй холбох.", "Find multiplicities from a formula, a graph or a table, and connect them with the degree."),
         ("Давхрын тоонуудын нийлбэр зэргээс хэтрэхгүй. Бүх үржигдэхүүн шугаман бол зэрэгтэй тэнцэнэ.", "The multiplicities add up to at most the degree, and exactly to it when every factor is linear."))


@C.kind("figure", 2, [(1, -2, 1), (-1, 2, -1), (1, 0, 3)])
def _(a, r, s):
    cs = rts(r, s, s, a=a)
    Y = lambda *z, a=a: f"$y = {fs(*z, a=a)}$"
    return P("Зурагт гуравдугаар зэргийн олон гишүүнтийн график өгчээ. Тэргүүлэх коэффициент нь $1$ эсвэл $-1$. Тэгшитгэлийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", "The graph of a polynomial of degree three is shown. Its leading coefficient is $1$ or $-1$. Write its equation in factored form.",
             Y(r, (s, 2)), [(Y((r, 2), s), "swap"), (Y(r, (s, 2), a=-a), "lead-sign"), (Y(r, s), "mult", ("Энэ нь квадрат функц. Шүргэсэн язгуурыг хоёр удаа тоолно.", "That is only a quadratic. The zero where it touches counts twice.")), (Y(-r, (-s, 2)), "zero-sign")],
             (f"$x = {r}$ дээр огтолж, $x = {s}$ дээр шүргэнэ. Баруун үзүүр {'дээш' if a > 0 else 'доош'} тул тэргүүлэх коэффициент ${a}$: ${Y(r, (s, 2))[1:-1]}$.", f"It crosses at $x = {r}$ and touches at $x = {s}$. The right end goes {'up' if a > 0 else 'down'}, so the leading coefficient is ${a}$: ${Y(r, (s, 2))[1:-1]}$."),
             ("Ямар язгуур дээр график тэнхлэгийг огтлохгүй буцаж байна вэ?", "At which zero does the graph turn back without crossing?"), [at(XF(r, (s, 2), a=a), (r + s), cs and ev(cs, r + s)), same(X(cs), XF(r, (s, 2), a=a))], fig=graph(cs))


@C.kind("reverse", 3, [(-1, 2, 3, 2, None), (3, -4, 3, 4, ("$m < n$", "$m < n$")), (-2, 1, 5, 2, ("$m > n$", "$m > n$"))])
def _(p, q, m, k, ex):
    D = m + k
    V = lambda a, b: vals(m=a, n=b)
    e = ("", "") if not ex else (f" Мөн {ex[0]}.", f" Also {ex[1]}.")
    s = f"({lin(1, -p)})^m({lin(1, -q)})^n"
    why = {None: ("өөр боломж байхгүй", "there is no other way"), "$m < n$": (f"${3},\\ {4}$ ба ${5},\\ {2}$ хосоос $m < n$ нөхцөл эхнийхийг үлдээнэ", f"of the pairs ${3},\\ {4}$ and ${5},\\ {2}$ the condition $m < n$ leaves the first"), "$m > n$": (f"${3},\\ {4}$ ба ${5},\\ {2}$ хосоос $m > n$ нөхцөл сүүлийнхийг үлдээнэ", f"of the pairs ${3},\\ {4}$ and ${5},\\ {2}$ the condition $m > n$ leaves the last")}[ex and ex[0]]
    return P(f"$y = {s}$ функцийн зэрэг ${D}$. График $x = {p}$ дээр хавтгайрч байгаад тэнхлэгийг огтолж, $x = {q}$ дээр тэнхлэгийг шүргэнэ.{e[0]} $m$ ба $n$-ийг олоорой.", f"The function $y = {s}$ has degree ${D}$. Its graph flattens and crosses the axis at $x = {p}$, and touches the axis at $x = {q}$.{e[1]} Find $m$ and $n$.",
             V(m, k), [(V(k, m), "swap"), (V(1, D - 1), "mult", ("$m = 1$ бол график хавтгайрахгүй, шууд огтолно.", "With $m = 1$ the graph crosses straight through, without flattening.")), (V(D - 1, 1), "swap"), (V(2, D - 2), "parity")],
             (f"$m$ нь $3$-аас багагүй сондгой, $n$ нь тэгш, $m + n = {D}$. Энд {why[0]}: $m = {m}$, $n = {k}$.", f"$m$ is odd and at least $3$, $n$ is even and $m + n = {D}$. Here {why[1]}: $m = {m}$, $n = {k}$."),
             ("Хавтгайрч огтлох язгуурын давхрын тоо ямар байх вэ?", "What multiplicity gives a flattened crossing?"), [f"Eq({m}+{k}, {D})", f"Eq(Mod({m}, 2), 1)", f"Eq(Mod({k}, 2), 0)", f"{m} {'>' if m > k else '<'} {k}"])


@C.kind("explain", 2, [(1, (-2, 1, 4), 1, (-3, 0, 2, 5)), (-1, (-3, 0, 2), -3, (-4, -1, 1, 3)), (1, (-1, 2, 5), 5, (-2, 0, 3, 6))])
def _(a, z, t, tx):
    rm = [(r, 2 if r == t else 1) for r in z]
    f = lambda x: a * (x - z[0]) * (x - z[1]) * (x - z[2]) * (x - t)
    T = table(["$x$", *(n(x) for x in tx)], [["$f(x)$", *(n(f(x)) for x in tx)]])
    o = [r for r in z if r != t]
    i = z.index(t)
    return P(f"$f$ олон гишүүнтийн бүх язгуур нь ${',\\ '.join(map(str, z))}$. Хүснэгт язгууруудын хооронд ба гадна талд авсан утгуудыг харуулна. График $x$ тэнхлэгийг ямар $x$ дээр шүргэх вэ?{T}", f"All the zeros of a polynomial $f$ are ${',\\ '.join(map(str, z))}$. The table gives values between and outside the zeros. At what $x$ does the graph touch the $x$-axis?{T}",
             xs(t), [(xs(o[0]), "swap", (f"$x = {o[0]}$-{end(o[0], 'gen')} хоёр талд тэмдэг эсрэг тул график огтолно.", f"The signs on the two sides of $x = {o[0]}$ are opposite, so the graph crosses there.")), (xs(o[1]), "swap", (f"$x = {o[1]}$-{end(o[1], 'gen')} хоёр талд тэмдэг эсрэг тул график огтолно.", f"The signs on the two sides of $x = {o[1]}$ are opposite, so the graph crosses there.")), (xs(*z), "parity", ("Язгуур бүр шүргэлт биш. Хоёр талын тэмдгийг жишээрэй.", "Not every zero is a touch. Compare the signs on both sides."))],
             (f"$f({tx[i]}) = {f(tx[i])}$ ба $f({tx[i+1]}) = {f(tx[i+1])}$ ижил тэмдэгтэй тул $x = {t}$ дээр тэмдэг солигдохгүй. Бусад хоёр язгуур дээр солигдоно.", f"$f({tx[i]}) = {f(tx[i])}$ and $f({tx[i+1]}) = {f(tx[i+1])}$ have the same sign, so the sign does not change at $x = {t}$. At the other two zeros it does."),
             ("Язгуур бүрийн хоёр талын утгын тэмдгийг жишээрэй.", "Compare the signs of the values on the two sides of each zero."), [f"{f(tx[j])*f(tx[j+1])} {'>' if j == i else '<'} 0" for j in range(3)])


@C.kind("direct", 2, [("(x^2 - 4)(x - 2)^2(x + 1)", "(x**2-4)*(x-2)**2*(x+1)", 2, 3, 2, 4, 5, "x^2 - 4 = (x - 2)(x + 2)"), ("(x^2 - 9)(x + 3)(x^2 + 3x)", "(x**2-9)*(x+3)*(x**2+3*x)", -3, 3, 1, 2, 5, "x^2 - 9 = (x - 3)(x + 3),\\ x^2 + 3x = x(x + 3)"), ("(x^2 - 5x)(x - 5)^3(x^2 - 25)", "(x**2-5*x)*(x-5)**3*(x**2-25)", 5, 5, 3, 4, 7, "x^2 - 5x = x(x - 5),\\ x^2 - 25 = (x - 5)(x + 5)")])
def _(e, py, r, m, v, w, D, how):
    return P(f"$y = {e}$ функцийн $x = {r}$ язгуурын давхрын тоог олоорой.", f"Find the multiplicity of the zero $x = {r}$ of $y = {e}$.",
             n(m), [(n(v), "mult", ("Квадрат үржигдэхүүн дотор ч энэ язгуур нуугдаж байна.", "This zero is hidden in the quadratic factors as well.")), (n(w), "mult", *([("$x^2 - 4$ дотор $(x - 2)$ нэг л удаа орно. $(x + 2)$ нь өөр язгуурынх.", "$x^2 - 4$ contains $(x - 2)$ only once. $(x + 2)$ belongs to another zero.")] if w > m else [])), (n(D), "arith", ("Энэ нь олон гишүүнтийн зэрэг.", "That is the degree of the polynomial."))],
             (f"${how}$. Үржигдэхүүн $({lin(1, -r)})$ нийт ${m}$ удаа орно.", f"${how}$. The factor $({lin(1, -r)})$ appears ${m}$ times in all."),
             ("Эхлээд бүх үржигдэхүүнийг шугаман болтол задлаарай.", "First factor everything into linear factors."), [f"Eq(rem({py}, (x-({r}))**{m}, x), 0)", f"Ne(cancel(({py})/(x-({r}))**{m}).subs(x, {r}), 0)"])


@C.kind("reverse", 3, [(-6,), (8,), (-10,)])
def _(b):
    k, h = Q(b * b, 4), Q(-b, 2)
    K = lambda v: f"$k = {rat(v)}$"
    return P(f"$y = x^3 {sg(b)}x^2 + kx$ функцийн график $x$ тэнхлэгийг координатын эхээс өөр цэгт шүргэнэ. $k$-г олоорой.", f"The graph of $y = x^3 {sg(b)}x^2 + kx$ touches the $x$-axis at a point other than the origin. Find $k$.",
             K(k), [(K(-k), "sign"), (K(b * b), "arith", ("Дискриминант $b^2 - 4k$. $4$-ийг мартжээ.", "The discriminant is $b^2 - 4k$. The $4$ was forgotten.")), (K(h), "arith", ("Энэ нь шүргэх цэгийн $x$. $k$-г асуусан.", "That is the $x$ where it touches. The question asks for $k$.")), (K(0), "swap", ("$k = 0$ үед график координатын эх дээр шүргэнэ.", "With $k = 0$ the graph touches at the origin."))],
             (f"$y = x(x^2 {sg(b)}x + k)$. Хаалт доторх нь бүтэн квадрат байна: ${b*b} - 4k = 0$, $k = {rat(k)}$. Тэгвэл $y = {fs(0, (h, 2))}$.", f"$y = x(x^2 {sg(b)}x + k)$. The bracket must be a perfect square: ${b*b} - 4k = 0$, $k = {rat(k)}$. Then $y = {fs(0, (h, 2))}$."),
             ("$x$-ийг хаалтаас гаргаарай. Квадрат гурван гишүүнт нэг л язгууртай байх ёстой.", "Take out $x$. The quadratic must have just one zero."), [same(X([1, b, k, 0]), XF(0, (h, 2)))])


@C.kind("figure", 3, [([1, 0, -3, 0], (-1, 2), (1, -2)), ([1, -6, 9, 0], (1, 4), (3, 0)), ([-1, 0, 3, 1], (1, 3), (-1, -1))])
def _(cs, M, m):
    a, b = -M[1], -m[1]
    I = lambda a, b, s="<": f"${a} {s} k {s} {b}$"
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн графикийг эргэлтийн цэгүүдтэй нь өгчээ. $y = f(x) + k$ функц яг гурван өөр язгууртай байх бүх $k$-г давхар тэнцэтгэл бишээр бичээрэй.", f"The graph of a cubic polynomial $y = f(x)$ is shown with its turning points. For what $k$ does $y = f(x) + k$ have exactly three different zeros? Write it as a double inequality.",
             I(a, b), [(I(-b, -a), "sign", ("Эдгээр нь эргэлтийн цэгийн өндөр. График дээш $k$ нэгж шилжихэд эдгээр $k$-гаар нэмэгдэнэ.", "Those are the heights of the turning points. The shift adds $k$ to them.")), (I(a, b, "\\le"), "strict", ("Захын утга дээр график тэнхлэгийг шүргэх тул хоёр л язгуур гарна.", "At an end value the graph touches the axis and there are only two zeros.")), (I(0, b - a), "arith", (f"Энэ мужийн урт зөв, байрлал буруу. $k = {b-a-1}$ гэж шалгаарай.", f"The length is right but the position is not. Try $k = {b-a-1}$.")), (I(a - 1, b + 1), "arith", ("Захын утгад ойр тоо авч графикийг шилжүүлж үзээрэй.", "Take a number near an end value and shift the graph."))],
             (f"Шилжүүлсний дараа толгод тэнхлэгээс дээш, хотгор доош байх ёстой: ${M[1]} + k > 0$, ${m[1]} + k < 0$. Иймд ${I(a, b)[1:-1]}$.", f"After the shift the hill must be above the axis and the valley below it: ${M[1]} + k > 0$ and ${m[1]} + k < 0$. So ${I(a, b)[1:-1]}$."),
             ("Толгод ба хотгор тэнхлэгийн хоёр талд байх хэрэгтэй.", "The hill and the valley must lie on opposite sides of the axis."), [at(X(cs), *M), at(X(cs), *m), *[f"Eq(diff({X(cs)}, x).subs(x, {v[0]}), 0)" for v in (M, m)]], fig=graph(cs, points=[M, m]))


@C.kind("modelling", 2, [(2, 1, 1), (1, 2, 1), (3, 1, 0)])
def _(t, c, s):
    D = 2 * t + c + 3 * s
    mn = [f"${t}$ цэгт шүргэж", f"${c}$ цэгт хавтгайрахгүйгээр огтолж"] + ([f"${s}$ цэгт хавтгайрч байгаад огтолно"] if s else [])
    pl = lambda k: "point" if k == 1 else "points"
    en = [f"touches the $x$-axis at ${t}$ {pl(t)}", f"crosses it without flattening at ${c}$ {pl(c)}"] + ([f"flattens and crosses at ${s}$ {pl(s)}"] if s else [])
    ms = ", ".join(mn) if s else f"${t}$ цэгт шүргэж, ${c}$ цэгт хавтгайрахгүйгээр огтолно"
    es = f"{en[0]}, {en[1]} and {en[2]}" if s else f"{en[0]} and {en[1]}"
    sm = f"{t} \\cdot 2 + {c} \\cdot 1" + (f" + {s} \\cdot 3" if s else "")
    return P(f"Олон гишүүнтийн график $x$ тэнхлэгийг {ms}. Зэрэг нь хамгийн багадаа хэд вэ?", f"The graph of a polynomial {es}. What is the smallest degree it can have?",
             n(D), [(n(t + c + s), "mult", ("Энэ нь язгуурын тоо. Шүргэх язгуурын давхрын тоо дор хаяж $2$.", "That is the number of zeros. A touching zero has multiplicity at least $2$.")), (n(2 * (t + c + s) if 2 * (t + c + s) != D else D + 2), "arith"), (n(D - 1), "arith"), (n(D + 1), "arith")],
             (f"Хамгийн бага давхрын тоо: шүргэхэд $2$, огтлоход $1$, хавтгайрч огтлоход $3$. Нийлбэр ${sm} = {D}$.", f"The smallest multiplicities: $2$ for a touch, $1$ for a crossing, $3$ for a flattened crossing. The sum is ${sm} = {D}$."),
             ("Цэг бүрт хамгийн бага давхрын тоог бичээд нэмээрэй.", "Write the smallest multiplicity for each point and add."), [f"Eq({t}*2+{c}+{s}*3, {D})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("График тэнхлэгийн аль талд байх вэ", "Above or below the axis"),
         ("Дараалсан хоёр язгуурын хооронд тэмдэг тогтмол. Завсар бүрээс нэг тоо шалгаарай.", "Between two neighbouring zeros the sign is constant. Test one number in each gap."),
         ("Олон гишүүнтийн тэмдгийг язгуур, давхрын тоо, графикаар тодорхойлох.", "Find the sign of a polynomial from its zeros, multiplicities or graph."),
         ("Баруун захаас эхэл: сондгой давхрын тоотой язгуур дээр тэмдэг солигдоно, тэгш дээр солигдохгүй.", "Start at the right end: the sign changes at a zero of odd multiplicity and stays at an even one."))
GAP = ("Тоон шулуун дээр язгууруудыг тэмдэглээд завсар бүрийн тэмдгийг олоорой.", "Mark the zeros on a number line and find the sign in each gap.")


@D.kind("stripped-drill", 2, [(1, (-3, 0, 2), "<"), (-1, (-1, 0, 4), ">"), (1, (-2, 1, 5), ">")])
def _(a, z, rel):
    p, q, r = z
    e = fs(*z, a=a)
    low = (a > 0) == (rel == "<")  # the left end belongs to the solution
    L, R_ = (f"x < {p}", f"{q} < x < {r}"), (f"{p} < x < {q}", f"x > {r}")
    A_, B_ = (L, R_) if low else (R_, L)
    pos = [(p - 1, low), (Q(p + q, 2), not low), (Q(q + r, 2), low), (r + 1, not low)]
    sgn = ["+" if (ok == (rel == ">")) else "-" for _v, ok in pos]
    return P(f"${e} {rel} 0$ тэнцэтгэл бишийг бодоорой. Хариуг тэнцэтгэл бишээр бичээрэй.", f"Solve ${e} {rel} 0$. Write the answer as inequalities.",
             ors(*A_), [(ors(*B_), "complement"), (f"${A_[0]}$", "missed"), (f"${A_[1]}$", "missed")],
             (f"Язгуурууд ${p},\\ {q},\\ {r}$. Зүүнээс баруун тийш тэмдэг: ${',\\ '.join(sgn)}$. Шийд: ${A_[0]}$ эсвэл ${A_[1]}$.", f"The zeros are ${p},\\ {q},\\ {r}$. The signs from left to right are ${',\\ '.join(sgn)}$. The solution is ${A_[0]}$ or ${A_[1]}$."),
             GAP, solves(XF(*z, a=a), rel, *pos))


@D.kind("multi-step", 2, [(1, ((-3, 1), (1, 2), (4, 1)), 5), (1, ((-4, 1), (0, 1), (2, 2)), 6), (-1, ((-2, 2), (3, 1)), 4)])
def _(a, rm, N):
    f = lambda x: a * math.prod((x - r) ** m for r, m in rm)
    R_ = range(-N, N + 1)
    g = [x for x in R_ if f(x) > 0]
    z, neg = sum(f(x) == 0 for x in R_), sum(f(x) < 0 for x in R_)
    t = next(r for r, m in rm if m == 2)
    e = fs(*rm, a=a)
    return P(f"$[{-N},\\ {N}]$ завсрын бүхэл тоонуудаас хэд нь ${e} > 0$ тэнцэтгэл бишийг хангах вэ?", f"How many integers in the interval $[{-N},\\ {N}]$ satisfy ${e} > 0$?",
             n(len(g)), [(n(len(g) + z), "strict", ("Язгуурууд дээр утга $0$ тул эерэг биш.", "At the zeros the value is $0$, which is not positive.")), (n(neg), "complement"), (n(len(g) + 1), "strict", (f"$x = {t}$ үед утга $0$ байна. Үүнийг тоолохгүй.", f"At $x = {t}$ the value is $0$, so it does not count.") if N != 5 else ("Захын тоонуудыг нэг бүрчлэн шалгаарай.", "Check the numbers near the ends one by one.")), (n(len(g) - 1), "arith")],
             (f"$x = {t}$ язгуурын давхрын тоо $2$ тул тэнд тэмдэг солигдохгүй. Тохирох тоонууд: ${',\\ '.join(map(str, g))}$. Нийт ${len(g)}$.", f"The zero $x = {t}$ has multiplicity $2$, so the sign does not change there. The numbers that fit are ${',\\ '.join(map(str, g))}$, ${len(g)}$ in all."),
             ("Эхлээд тэнцэтгэл бишийг бодоод, дараа нь бүхэл тоонуудыг тоолоорой.", "Solve the inequality first, then count the integers."), solves(XF(*rm, a=a), ">", *[(x, f(x) > 0) for x in R_]))


@D.kind("direct", 3, [(1, 4, "\\ge"), (-2, 3, "\\ge"), (2, -1, "\\le")])
def _(t, c, rel):
    ge = rel == "\\ge"
    e = f"({lin(1, -t)})^2({lin(1, -c)})"
    st = ">" if ge else "<"
    return P(f"${e} {rel} 0$ тэнцэтгэл бишийн бүх шийдийг олоорой. Хариуг тэнцэтгэл ба тэнцэтгэл бишээр бичээрэй.", f"Find all the solutions of ${e} {rel} 0$. Write the answer using an equation and an inequality.",
             ors(f"x = {t}", f"x {rel} {c}") if ge else ors(f"x {rel} {c}", f"x = {t}"), [(f"$x {rel} {c}$", "missed", (f"$x = {t}$ үед зүүн тал $0$ болно. Энэ нь бас шийд.", f"At $x = {t}$ the left side is $0$. That is a solution too.")), (f"$x {rel} {t}$", "arith", (f"${t}$ ба ${c}$ хоёрын хооронд нэг тоо авч шалгаарай.", f"Test a number between ${t}$ and ${c}$.")), (f"$x {st} {c}$", "strict", ("Тэнцүү байх тохиолдол бас орно. Тиймээс язгуурууд өөрсдөө шийд болно.", "Equality is allowed, so the zeros themselves are solutions."))],
             (f"$({lin(1, -t)})^2$ хэзээ ч сөрөг биш. $x = {t}$ үед үржвэр $0$. Бусад үед ${lin(1, -c)} {rel} 0$ байх ёстой, $x {rel} {c}$.", f"$({lin(1, -t)})^2$ is never negative. At $x = {t}$ the product is $0$. Otherwise we need ${lin(1, -c)} {rel} 0$, that is $x {rel} {c}$."),
             ("Квадрат үржигдэхүүн тэг болох тохиолдлыг тусад нь авч үзээрэй.", "Look separately at the case when the squared factor is zero."), [*solves(XF((t, 2), c), ">=" if ge else "<=", (t, True), (c, True), (c + (1 if ge else -1), True), (Q(t + c, 2), False))])


@D.kind("figure", 4, [(Q(1, 2), (-2, 1, 3), "<", ("-2 < x < 0", "1 < x < 3"), ("x < -2", "1 < x < 3")), (Q(-1, 2), (-3, -1, 2), ">", ("-3 < x < -1", "0 < x < 2"), ("x < -3", "-1 < x < 2")), (Q(1, 4), (-1, 2, 4), "<", ("-1 < x < 0", "2 < x < 4"), ("x < -1", "2 < x < 4"))])
def _(a, z, rel, sol, bad):
    cs = rts(*z, a=a)
    p = XF(0, *z, a=a)
    ends = sorted([0, *z])
    ts = [ends[0] - 1, *[Q(u + v, 2) for u, v in zip(ends, ends[1:])], ends[-1] + 1]
    inside = lambda t: (Q(z[0]) < t < 0 or z[1] < t < z[2]) if a > 0 else (z[0] < t < z[1] or 0 < t < z[2])
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн график өгчээ. $x \\cdot f(x) {rel} 0$ тэнцэтгэл бишийг бодоорой. Хариуг тэнцэтгэл бишээр бичээрэй.", f"The graph of a cubic polynomial $y = f(x)$ is shown. Solve $x \\cdot f(x) {rel} 0$. Write the answer as inequalities.",
             ors(*sol), [(ors(*bad), "arith", (f"Энэ нь $f(x) {rel} 0$ тэнцэтгэл бишийн шийд. $x$ сөрөг үед үржвэрийн тэмдэг солигдоно.", f"That solves $f(x) {rel} 0$. For negative $x$ the sign of the product changes.")), (f"${sol[0]}$", "missed"), (f"${sol[1]}$", "missed")],
             (f"$x$ ба $f(x)$ {'эсрэг' if rel == '<' else 'ижил'} тэмдэгтэй байна. $x < 0$ үед $f(x) > 0$ хэсэг: ${sol[0]}$. $x > 0$ үед $f(x) < 0$ хэсэг: ${sol[1]}$." if rel == "<" else f"$x$ ба $f(x)$ ижил тэмдэгтэй байна. $x < 0$ үед $f(x) < 0$ хэсэг: ${sol[0]}$. $x > 0$ үед $f(x) > 0$ хэсэг: ${sol[1]}$.",
              f"$x$ and $f(x)$ must have opposite signs. For $x < 0$ we need $f(x) > 0$: ${sol[0]}$. For $x > 0$ we need $f(x) < 0$: ${sol[1]}$." if rel == "<" else f"$x$ and $f(x)$ must have the same sign. For $x < 0$ we need $f(x) < 0$: ${sol[0]}$. For $x > 0$ we need $f(x) > 0$: ${sol[1]}$."),
             ("$x < 0$ ба $x > 0$ тохиолдлыг тус тусад нь хараарай.", "Look at $x < 0$ and $x > 0$ separately."), solves(p, rel, *[(t, bool(inside(t))) for t in ts]), fig=graph(cs))


@D.kind("reverse", 3, [(1, (-1, 2, 5), None), (-1, (-3, 0, 4), None), (1, (-2, 3, 3), 3)])
def _(a, z, t):
    p, q, r = z
    Y = lambda *z, a=a: f"$f(x) = {fs(*z, a=a)}$"
    if t:
        c = (f"$f(x) < 0$ зөвхөн $x < {p}$ үед биелнэ. Мөн $f({t}) = 0$.", f"$f(x) < 0$ holds only for $x < {p}$, and $f({t}) = 0$.")
        an, wr = Y(p, (t, 2)), [(Y((p, 2), t), "swap"), (Y(p, t), "mult", ("Зэрэг $3$ байх ёстой. Тэмдэг солигдоогүй язгуурыг хоёр удаа тоолно.", "The degree must be $3$. The zero without a sign change counts twice.")), (Y(-p, (-t, 2)), "zero-sign")]
        w = (f"$x = {p}$ дээр тэмдэг солигдоно, $x = {t}$ дээр солигдохгүй. Зэрэг $3$ тул давхрын тоо нь $1$ ба $2$.", f"The sign changes at $x = {p}$ but not at $x = {t}$. The degree is $3$, so the multiplicities are $1$ and $2$.")
    else:
        so = ors(f"{p} < x < {q}", f"x > {r}") if a > 0 else ors(f"x < {p}", f"{q} < x < {r}")
        c = (f"$f(x) > 0$ тэнцэтгэл бишийн шийд нь {so[0]}.", f"The solution of $f(x) > 0$ is {so[1]}.")
        an, wr = Y(*z), [(Y(-r, -q, -p), "zero-sign"), (Y(*z, a=-a), "lead-sign"), (Y(p, r), "missed", ("Тэмдэг гурван цэгт солигдож байна.", "The sign changes at three points."))]
        w = (f"Тэмдэг ${p},\\ {q},\\ {r}$ дээр солигдоно, эдгээр нь язгуурууд. $x > {r}$ үед $f(x) {'>' if a > 0 else '<'} 0$ нь тэргүүлэх коэффициент ${a}$ байхтай таарна.", f"The sign changes at ${p},\\ {q},\\ {r}$, so these are the zeros. For $x > {r}$ we have $f(x) {'>' if a > 0 else '<'} 0$, which agrees with the leading coefficient ${a}$.")
    return P(f"$f(x)$ нь $3$-р зэргийн олон гишүүнт, тэргүүлэх коэффициент нь ${a}$. {c[0]} $f(x)$-ийг үржигдэхүүнд задалсан хэлбэрээр бичээрэй.", f"$f(x)$ is a polynomial of degree $3$ with leading coefficient ${a}$. {c[1]} Write $f(x)$ in factored form.",
             an, wr, w, ("Тэмдэг солигдох цэг бүр язгуур болно.", "Every point where the sign changes is a zero."), solves(XF(*z, a=a), ">", (p - 1, a < 0), (Q(p + q, 2), a > 0), (r + 1, a > 0)))


@D.kind("figure", 3, [((1, 0), 1, (-2, 0, 2)), ((-1, 1), Q(-1, 2), (-2, 1, 3)), ((Q(1, 2), 1), Q(1, 4), (-4, 0, 2))])
def _(g, a, z):
    p, q, r = z
    cs = rts(*z, a=a)
    cs = [cs[0], cs[1], cs[2] + Q(g[0]), cs[3] + g[1]]
    U, V = (f"{p} < x < {q}", f"x > {r}"), (f"x < {p}", f"{q} < x < {r}")
    A_, B_ = (U, V) if a > 0 else (V, U)
    yy = lambda x: Q(g[0]) * x + g[1]
    return P("Зурагт муруй нь $y = f(x)$, шулуун нь $y = g(x)$ функцийн график. $f(x) > g(x)$ тэнцэтгэл бишийг бодоорой. Хариуг тэнцэтгэл бишээр бичээрэй.", "In the picture the curve is $y = f(x)$ and the straight line is $y = g(x)$. Solve $f(x) > g(x)$. Write the answer as inequalities.",
             ors(*A_), [(ors(*B_), "complement", ("Энэ хэсэгт муруй шулуунаас доогуур байна.", "There the curve is below the line.")), (f"${A_[0]}$", "missed"), (f"${A_[1]}$", "missed")],
             (f"Графикууд $x = {p},\\ x = {q},\\ x = {r}$ дээр огтлолцоно. Муруй шулуунаас дээгүүр байх хэсэг: ${A_[0]}$ ба ${A_[1]}$.", f"The graphs meet at $x = {p},\\ x = {q},\\ x = {r}$. The curve is above the line for ${A_[0]}$ and for ${A_[1]}$."),
             ("Муруй шулуунаас дээгүүр байх $x$-үүдийг олоорой.", "Find the $x$ where the curve is above the line."), solves(XF(*z, a=a), ">", (p - 1, a < 0), (Q(p + q, 2), a > 0), (Q(q + r, 2), a < 0), (r + 1, a > 0)) + [same(f"({X(cs)} - ({S(g[0])})*x - ({S(g[1])}))", XF(*z, a=a))],
             fig=graph(cs, lines=[g], points=[(x, yy(x)) for x in z]))


@D.kind("multi-step", 3, [(1, (-2, 0, 2)), (-1, (-3, 0, 3)), (1, (0, 2, 4))])
def _(a, z):
    p, q, r = z
    cs = rts(*z, a=a)
    e = pol(cs) if a > 0 else f"{-p*r}x - x^3"
    lo = lambda s: (f"{p} {s} x {s} {q}", f"x \\ge {r}" if s == "\\le" else f"x > {r}")
    hi = lambda s: (f"x {s} {p}", f"{q} {s} x {s} {r}")
    A_, B_, st = (lo("\\le"), hi("\\le"), lo("<")) if a > 0 else (hi("\\le"), lo("\\le"), hi("<"))
    return P(f"$y = \\sqrt{{{e}}}$ функцийн тодорхойлогдох мужийг тэнцэтгэл бишээр бичээрэй.", f"Write the domain of $y = \\sqrt{{{e}}}$ as inequalities.",
             ors(*A_), [(ors(*B_), "complement", ("Энэ хэсэгт язгуур доорх илэрхийлэл сөрөг байна.", "There the expression under the root is negative.")), (ors(*st), "strict", ("$0$-ээс квадрат язгуур гарна, тиймээс язгуурууд өөрсдөө бас орно.", "The square root of $0$ exists, so the zeros themselves belong to the domain.")), (f"${A_[1]}$", "missed")],
             (f"${e} = {fs(*z, a=a)} \\ge 0$. Язгуурууд ${p},\\ {q},\\ {r}$. Тэмдгийг шалгахад ${A_[0]}$ эсвэл ${A_[1]}$.", f"${e} = {fs(*z, a=a)} \\ge 0$. The zeros are ${p},\\ {q},\\ {r}$. Testing the signs gives ${A_[0]}$ or ${A_[1]}$."),
             ("Язгуур доорх олон гишүүнтийг задлаад тэмдгийг нь судлаарай.", "Factor the polynomial under the root and study its sign."), [same(X(cs), XF(*z, a=a)), *solves(XF(*z, a=a), ">=", (p - 1, a < 0), (Q(p + q, 2), a > 0), (Q(q + r, 2), a < 0), (r + 1, a > 0), (p, True))])


@D.kind("reverse", 3, [(2, 12, 3), (3, -18, -2), (-1, 4, 4)])
def _(s, y0, a):
    c = lambda v, r="<": f"$x {r} {v}$"
    e = f"(x + a)({lin(1, -s)})^2"
    return P(f"$y = {e}$ функцийн график $y$ тэнхлэгийг ${pt(0, y0)}$ цэгт огтолно. График $x$ тэнхлэгээс доор байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", f"The graph of $y = {e}$ meets the $y$-axis at ${pt(0, y0)}$. Write as an inequality all $x$ for which the graph is below the $x$-axis.",
             c(-a), [(c(-a, ">"), "flip"), (c(a), "zero-sign", (f"$a = {a}$ зөв. Харин $x + a = 0$ тэгшитгэлийн шийд эсрэг тэмдэгтэй.", f"$a = {a}$ is right, but the solution of $x + a = 0$ has the opposite sign.")), (c(s), "swap", (f"$x = {s}$ дээр график зөвхөн шүргэнэ, тэмдэг солигдохгүй.", f"At $x = {s}$ the graph only touches the axis and the sign does not change."))],
             (f"{"" if s*s == 1 else f"$x = 0$: ${co(s*s, chr(97))} = {y0}$, "}{"$x = 0$ үед " if s*s == 1 else ""}$a = {a}$. Квадрат үржигдэхүүн сөрөг биш тул ${lin(1, a)} < 0$, $x < {-a}$.", f"At $x = 0$: {"" if s*s == 1 else f"${co(s*s, chr(97))} = {y0}$, so "}$a = {a}$. The squared factor is never negative, so ${lin(1, a)} < 0$ and $x < {-a}$."),
             ("Эхлээд $x = 0$-ийг орлуулж $a$-г олоорой.", "First put in $x = 0$ and find $a$."), [at(XF(-a, (s, 2)), 0, y0), *solves(XF(-a, (s, 2)), "<", (-a - 1, True), (max(-a, s) + 1, False), (Q(s - a, 2), False if -a < s else True))])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Хуваалт ба Безугийн теорем", "Division and the remainder theorem"),
         ("$f(x)$-ийг $x - a$-д хуваахад $f(a)$ үлдэнэ.", "Dividing $f(x)$ by $x - a$ leaves $f(a)$."),
         ("Ногдвор ба үлдэгдлийг олох, үлдэгдлээс параметр олох.", "Find quotients and remainders, and find a parameter from a remainder."),
         ("$f(x) = (x - a) \\cdot q(x) + r$, энд $r = f(a)$.", "$f(x) = (x - a) \\cdot q(x) + r$, where $r = f(a)$."))


@E.kind("stripped-drill", 1, [([2, -1, 0, 4], -2), ([1, 0, -3, 5, -1], -3), ([-1, 4, 0, -7], 5)])
def _(cs, a):
    r = ev(cs, a)
    d = len(cs) - 1
    sub = " ".join((("" if i == 0 else ("- " if c < 0 else "+ ")) + ("-" if i == 0 and c < 0 else "") + ("" if abs(c) == 1 and d - i else rat(abs(c)) + (" \\cdot " if d - i else "")) + ("" if d == i else par(a) + (f"^{d-i}" if d - i > 1 else ""))) for i, c in enumerate(cs) if c)
    return P(f"$f(x) = {pol(cs)}$ олон гишүүнтийг $({lin(1, -a)})$-{end(a, 'dat')} хуваахад гарах үлдэгдлийг олоорой.", f"Find the remainder when $f(x) = {pol(cs)}$ is divided by $({lin(1, -a)})$.",
             n(r), [(n(ev(cs, -a)), "wrong-input"), (n(-r), "sign"), (n(r - cs[-1]), "arith", ("Сул гишүүнийг нэмээгүй байна.", "The constant term was not added.")), (n(cs[-1]), "arith", ("Энэ нь $f(0)$.", "That is $f(0)$."))],
             (f"$f({a}) = {sub} = {rat(r)}$.",) * 2, (f"${lin(1, -a)}$ нь ямар $x$-д тэг болох вэ?", f"What $x$ makes ${lin(1, -a)}$ zero?"), [f"Eq(rem({X(cs)}, x-({a}), x), {S(r)})"])


@E.kind("reverse", 2, [(2, [1, 3, -1], 5), (-3, [2, -1, 4], -7), (1, [1, 0, -5], 2)])
def _(a, q, r):
    m = mul([1, -a], q)
    G = lambda m, r: "$" + pol([*m[:-1], m[-1] + r]) + "$"
    return P(f"Олон гишүүнтийг $({lin(1, -a)})$-{end(a, 'dat')} хуваахад ногдвор нь ${pol(q)}$, үлдэгдэл нь ${r}$ гарчээ. Энэ олон гишүүнтийг стандарт хэлбэрээр бичээрэй.", f"When a polynomial is divided by $({lin(1, -a)})$ the quotient is ${pol(q)}$ and the remainder is ${r}$. Write the polynomial in standard form.",
             G(m, r), [(G(m, 0), "no-rem"), (G(m, -r), "sign", ("Үлдэгдлийг нэмнэ, хасахгүй.", "The remainder is added, not subtracted.")), (G(mul([1, a], q), r), "sign", ("Хуваагчийн тэмдгийг сольжээ.", "The sign in the divisor was changed."))],
             (f"$({lin(1, -a)})({pol(q)}) {sg(r)} = {pol(m)} {sg(r)} = {G(m, r)[1:-1]}$.",) * 2,
             ("Хуваагдагч нь хуваагч ба ногдворын үржвэр дээр үлдэгдлийг нэмсэнтэй тэнцүү.", "The dividend is the divisor times the quotient, plus the remainder."), [f"Eq(rem({X([*m[:-1], m[-1] + r])}, x-({a}), x), {r})", same(f"quo({X([*m[:-1], m[-1] + r])}, x-({a}), x)", X(q))])


@E.kind("figure", 3, [(1, -1, -6, 3), (-2, 3, -1, 4), (3, -4, 2, -5)])
def _(a, p, q, r):
    m = mul([1, -a], [1, p, q])
    f = [*m[:-1], m[-1] + r]
    V = lambda p, q, r: f"$q(x) = {pol([1, p, q])},\\ r = {rat(r)}$"
    c = -a
    T = table(["$\\cdot$", "$x^2$", "?", "?"], [["$x$", "$x^3$", "?", "?"], [n(c), f"${co(c, 'x^2')}$", "?", "?"]])
    return P(f"$f(x) = {pol(f)}$ олон гишүүнтийг $({lin(1, c)})$-{end(c, 'dat')} хуваахын тулд үржвэрийн хүснэгтийг бөглөж эхэлжээ. $q(x)$ ногдвор ба $r$ үлдэгдлийг олоорой.{T}", f"To divide $f(x) = {pol(f)}$ by $({lin(1, c)})$, this multiplication table was started. Find the quotient $q(x)$ and the remainder $r$.{T}",
             V(p, q, r), [(V(p, q, -r), "sign", ("Үлдэгдэл нь $f(x)$-ийн сул гишүүнээс хүснэгтийн сүүлийн нүдийг хассантай тэнцүү.", "The remainder is the constant term of $f(x)$ minus the last cell of the table.")), (V(p, q, f[-1]), "no-rem", ("Энэ $r$ нь $f(x)$-ийн сул гишүүн. Хүснэгтийн сүүлийн нүдийг хасаагүй байна.", "This $r$ is the constant term of $f(x)$. The last cell of the table was not subtracted.")), (V(-p, q, r), "sign"), (V(f[1], f[2], f[3]), "arith")],
             (f"$x^2$-ийн коэффициент ${rat(f[1])}$ гарахын тулд дараагийн багана ${co(p, 'x')}$, $x$-ийн коэффициент ${rat(f[2])}$ гарахын тулд сүүлийн багана ${q}$. Сүүлийн нүд ${c} \\cdot {par(q)} = {c*q}$, $r = {rat(f[3])} {sg(-c*q)} = {r}$.", f"To get the coefficient ${rat(f[1])}$ of $x^2$ the next column is ${co(p, 'x')}$. To get the coefficient ${rat(f[2])}$ of $x$ the last column is ${q}$. The last cell is ${c} \\cdot {par(q)} = {c*q}$, so $r = {rat(f[3])} {sg(-c*q)} = {r}$."),
             ("Ижил зэрэгтэй хоёр нүдний нийлбэр $f(x)$-ийн гишүүнтэй тэнцэнэ.", "Two cells with the same power add up to the term of $f(x)$."), [same(X(f), f"((x-({a}))*{X([1, p, q])} + ({r}))")])


@E.kind("reverse", 2, [(-1, 1, 2, 2), (2, -3, -1, 4), (-5, 2, 3, -2)])
def _(c, d, a, k):
    r = ev([1, k, c, d], a)
    K = lambda v: f"$k = {rat(v)}$"
    con = a ** 3 + c * a + d
    neg = -(a ** 3) - c * a + d
    return P(f"$f(x) = x^3 + kx^2 {sg(c)[0]} {co(abs(c), 'x')} {sg(d)}$ олон гишүүнтийг $({lin(1, -a)})$-{end(a, 'dat')} хуваахад ${rat(r)}$ үлдэнэ. $k$-г олоорой.", f"When $f(x) = x^3 + kx^2 {sg(c)[0]} {co(abs(c), 'x')} {sg(d)}$ is divided by $({lin(1, -a)})$ the remainder is ${rat(r)}$. Find $k$.",
             K(k), [(K(Q(r - neg, a * a)), "wrong-input"), (K(-k), "sign"), (K(Q(-con, a * a)), "no-rem", (f"Үлдэгдлийг $0$ гэж авчээ. $f({a})$ нь ${rat(r)}$ байх ёстой.", f"The remainder was taken as $0$. $f({a})$ must equal ${rat(r)}$."))],
             (f"$f({a}) = {co(a*a, 'k')} {sg(con)} = {rat(r)}$. Эндээс $k = {k}$.", f"$f({a}) = {co(a*a, 'k')} {sg(con)} = {rat(r)}$. So $k = {k}$."),
             (f"$f({a})$-{end(a, 'acc')} $k$-гаар илэрхийлээд үлдэгдэлтэй тэнцүүлээрэй.", f"Write $f({a})$ in terms of $k$ and set it equal to the remainder."), [f"Eq(rem({X([1, k, c, d])}, x-({a}), x), {S(r)})"])


@E.kind("figure", 2, [([1, 0, -3, 0], -1), ([1, 0, -3, 2], -1), ([-1, 0, 3, 1], 2)])
def _(cs, a):
    r = ev(cs, a)
    return P(f"Зурагт $y = f(x)$ олон гишүүнтийн график өгчээ. $f(x)$-ийг $({lin(1, -a)})$-{end(a, 'dat')} хуваахад ямар үлдэгдэл гарах вэ?", f"The graph of a polynomial $y = f(x)$ is shown. What is the remainder when $f(x)$ is divided by $({lin(1, -a)})$?",
             n(r), [(n(ev(cs, -a)), "wrong-input"), (n(a), "arith", ("Энэ нь $x$-ийн утга. Графикаас $y$-ийг уншина.", "That is a value of $x$. Read $y$ from the graph.")), (n(0), "arith", ("Үлдэгдэл $0$ байвал график энд $x$ тэнхлэг дээр байх ёстой.", "With remainder $0$ the graph would be on the $x$-axis there.")), (n(-r), "sign"), (n(r + 1), "arith")],
             (f"Безугийн теоремоор үлдэгдэл нь $f({a})$. Графикаас $f({a}) = {rat(r)}$.", f"By the remainder theorem the remainder is $f({a})$. From the graph $f({a}) = {rat(r)}$."),
             ("Олон гишүүнтийн томьёо хэрэггүй. Аль нэг цэгийг уншихад хангалттай.", "You do not need the formula. Reading one point is enough."), [f"Eq(rem({X(cs)}, x-({a}), x), {S(r)})"], fig=graph(cs))


@E.kind("compare", 3, [(2, 1, 5), (3, -4, 4), (-2, 5, 2)])
def _(a, p, q):
    k = Q(a * a + q * a - a ** 3 - p, a - 1)
    assert k.q == 1
    K = lambda v: f"$k = {rat(v)}$"
    f, g = f"x^3 + kx {sg(p)}", f"x^2 + {q}x + k"
    u = Q(a * a - q * a + a ** 3 - p, -a - 1)
    w = Q(a * a + q * a - a ** 3 - p, a)
    r = a * a + q * a + k
    return P(f"$f(x) = {f}$ ба $g(x) = {g}$ олон гишүүнтийг $({lin(1, -a)})$-{end(a, 'dat')} хуваахад ижил үлдэгдэл гарна. $k$-г олоорой.", f"$f(x) = {f}$ and $g(x) = {g}$ leave the same remainder when divided by $({lin(1, -a)})$. Find $k$.",
             K(k), [(K(u), "wrong-input"), (K(w), "arith", ("$g$-гийн $k$ гишүүнийг орхижээ.", "The term $k$ in $g$ was left out.")), (K(-k), "sign")],
             (f"$f({a}) = {co(a, 'k')} {sg(a**3+p)}$, $g({a}) = k{" " + sg(a*a+q*a) if a*a+q*a else ""}$. Тэнцүүлбэл $k = {rat(k)}$. Хоёр үлдэгдэл ${rat(r)}$ болно.", f"$f({a}) = {co(a, 'k')} {sg(a**3+p)}$ and $g({a}) = k{" " + sg(a*a+q*a) if a*a+q*a else ""}$. Setting them equal gives $k = {rat(k)}$. Both remainders are ${rat(r)}$."),
             (f"$f({a}) = g({a})$ тэгшитгэлийг бичээрэй.", f"Write the equation $f({a}) = g({a})$."), [f"Eq(rem(x**3+({k})*x+({p}), x-({a}), x), {r})", f"Eq(rem(x**2+{q}*x+({k}), x-({a}), x), {r})"])


@E.kind("direct", 3, [((1, 100), (-3, 51), 2), ((1, 60), (4, 25), -1), ((2, 99), (-1, 40), 7)])
def _(p, q, d):
    v = lambda c, e, x: c * x ** e
    r, w = v(*p, -1) + v(*q, -1) + d, v(*p, 1) + v(*q, 1) + d
    s = f"{co(p[0], f'x^{{{p[1]}}}')} {'-' if q[0] < 0 else '+'} {co(abs(q[0]), f'x^{{{q[1]}}}')} {sg(d)}"
    ev_, od = (p[1], q[1]) if p[1] % 2 == 0 else (q[1], p[1])
    return P(f"${s}$ олон гишүүнтийг $(x + 1)$-д хуваахад гарах үлдэгдлийг олоорой.", f"Find the remainder when ${s}$ is divided by $(x + 1)$.",
             n(r), [(n(w), "wrong-input", ("$x + 1$ нь $x = -1$ үед тэг болно, $x = 1$ үед биш.", "$x + 1$ is zero at $x = -1$, not at $x = 1$.")), (n(-r), "sign"), (n(d), "arith", ("Энэ нь сул гишүүн. Бусад гишүүний утгыг бас нэмнэ.", "That is the constant term. The other terms count as well.")), (n(r + 2), "arith")],
             (f"$x = -1$-ийг орлуулна. $(-1)^{{{ev_}}} = 1$, $(-1)^{{{od}}} = -1$ тул үлдэгдэл ${v(*p, -1)} {sg(v(*q, -1))} {sg(d)} = {r}$.", f"Put in $x = -1$. $(-1)^{{{ev_}}} = 1$ and $(-1)^{{{od}}} = -1$, so the remainder is ${v(*p, -1)} {sg(v(*q, -1))} {sg(d)} = {r}$."),
             ("$-1$-ийн тэгш ба сондгой зэрэг юутай тэнцүү вэ?", "What are the even and the odd powers of $-1$?"), [f"Eq(({p[0]})*(-1)**{p[1]}+({q[0]})*(-1)**{q[1]}+({d}), {r})"])


@E.kind("explain", 3, [([3, 1, 0, 2], 9), ([1, 5, 0, 4], 11), ([2, 1, 4, 0], 9)])
def _(cs, m):
    N = int(ev(cs, 10))
    a = 10 - m
    r = int(ev(cs, a))
    assert N % m == r
    o = int(ev(cs, -a))
    return P(f"${N} = f(10)$, энд $f(x) = {pol(cs)}$. $x = 10$ үед ${lin(1, -a)} = {m}$ гэдгийг ашиглан {W(N, 'acc')} {W(m, 'dat')} хуваахад гарах үлдэгдлийг Безугийн теоремоор олоорой.", f"${N} = f(10)$, where $f(x) = {pol(cs)}$. Since ${lin(1, -a)} = {m}$ at $x = 10$, use the remainder theorem to find the remainder when ${N}$ is divided by ${m}$.",
             n(r), [(n(o), "wrong-input", (f"$f({-a})$-{end(a, 'acc')} бодсон байна. ${lin(1, -a)}$ нь $x = {a}$ үед тэг болно.", f"That is $f({-a})$. But ${lin(1, -a)}$ is zero at $x = {a}$.")), (n(m - r), "arith", (f"Энэ тоог ${N}$ дээр нэмбэл {W(m, 'dat')} хуваагдана. Үлдэгдэл нь биш.", f"Adding this number to ${N}$ makes it divisible by ${m}$. It is not the remainder.")), (n(r + 1), "arith"), (n(cs[0]), "arith")],
             (f"$f(x) = ({lin(1, -a)}) \\cdot q(x) + f({a})$. $x = 10$ үед ${N} = {m} \\cdot q(10) + f({a})$. $f({a}) = {r}$.", f"$f(x) = ({lin(1, -a)}) \\cdot q(x) + f({a})$. At $x = 10$ this is ${N} = {m} \\cdot q(10) + f({a})$, and $f({a}) = {r}$."),
             (f"$f(x)$-ийг $({lin(1, -a)})$-{end(a, 'dat')} хуваасан үлдэгдлийг олоорой.", f"Find the remainder of $f(x)$ on division by $({lin(1, -a)})$."), [f"Eq(Mod({N}, {m}), {r})", at(X(cs), a, r), at(X(cs), 10, N)])


@E.kind("multi-step", 4, [([1, 0, 0, -5], 2), ([1, 1, 0, 3], 1), ([1, 0, 0, 8], -1)])
def _(cs, a):
    r = int(ev(cs, a))
    c, out = 0, []
    for k in cs[:-1]:
        c = c * a + k
        out.append(c)
    dv = [-r, -1, 1, r]
    so = [a + d for d in dv]
    e = F(pol(cs), lin(1, -a))
    return P(f"${e}$ бутархайн утга бүхэл тоо байх бүх бүхэл $x$-ийг олоорой.", f"Find all integers $x$ for which ${e}$ is an integer.",
             xs(*so), [(xs(a + 1, a + r), "missed", ("Хуваагч сөрөг бас байж болно.", "The divisor can be negative too.")), (xs(*dv), "arith", (f"Эдгээр нь ${lin(1, -a)}$-{end(a, 'gen')} утга. $x$-ийг олоорой.", f"Those are the values of ${lin(1, -a)}$. Find $x$.")), (xs(a - 1, a + 1), "missed", (f"${r}$ нь $1$-ээс өөр хуваагчтай.", f"${r}$ has divisors other than $1$."))],
             (f"Үлдэгдэл $f({a}) = {r}$ тул ${e} = {pol(out)} + {F(r, lin(1, -a))}$. ${lin(1, -a)}$ нь {W(r, 'gen')} хуваагч байна: ${',\\ '.join(map(str, dv))}$. Эндээс $x$ нь ${',\\ '.join(map(str, so))}$.", f"The remainder is $f({a}) = {r}$, so ${e} = {pol(out)} + {F(r, lin(1, -a))}$. Then ${lin(1, -a)}$ divides ${r}$: it is ${',\\ '.join(map(str, dv))}$. So $x$ is ${',\\ '.join(map(str, so))}$."),
             ("Ногдвор ба үлдэгдлийг нь ялгаж бичээрэй.", "Write it as the quotient plus the remainder over the divisor."), [f"Eq({len([x for x in range(-60, 61) if x != a and ev(cs, x) % (x - a) == 0])}, 4)", *[f"Eq(Mod({ev(cs, x)}, {abs(x-a)}), 0)" for x in so], same(X(cs), f"((x-({a}))*{X(out)}+{r})")])


# ---------------------------------------------------------------- F
G_ = ("Сул гишүүний хуваагчдыг нэг нэгээр нь орлуулж шалгаарай.", "Test the divisors of the constant term one by one.")
Fp = Part("F", 2, ("Безугийн теоремын мөрдлөгөө", "The factor theorem"),
          ("$f(a) = 0$ бол $x - a$ үржигдэхүүн. Нэгийг олоод ногдворыг цааш задлаарай.", "If $f(a) = 0$ then $x - a$ is a factor. Find one, then factor the quotient."),
          ("Куб олон гишүүнтийг бүрэн задалж, тэгшитгэл бодож, үл мэдэгдэх коэффициентийг олох.", "Factor a cubic fully, solve equations, and find unknown coefficients."),
          ("Сул гишүүний хуваагчаас язгуур хайж, $x - a$-д хувааж, квадратыг задална.", "Look for a zero among the divisors of the constant term, divide by $x - a$, then factor the quadratic."))


@Fp.kind("stripped-drill", 2, [(3, 2, -1, -2), (-1, 3, -2, 4), (2, 2, 3, -1)])
def _(r, m, b, s):
    q = mul([m, b], [1, -s])
    cs = mul([1, -r], q)
    A_ = lambda r, m, b, s: f"$({lin(1, -r)})({lin(m, b)})({lin(1, -s)})$"
    return P(f"$x = {r}$ нь $f(x) = {pol(cs)}$ олон гишүүнтийн язгуур. $f(x)$-ийг шугаман үржигдэхүүнүүд болгон гүйцэд задлаарай.", f"$x = {r}$ is a zero of $f(x) = {pol(cs)}$. Factor $f(x)$ fully into linear factors.",
             A_(r, m, b, s), [(f"$({lin(1, -r)})({pol(q)})$", "stopped"), (A_(-r, m, -b, -s), "zero-sign"), (f"$({lin(1, -r)})(x {sg(Q(b, m))})({lin(1, -s)})$", "lead", (f"Тэргүүлэх коэффициент ${m}$ алга болжээ.", f"The leading coefficient ${m}$ is lost."))],
             (f"$f(x) = ({lin(1, -r)})({pol(q)}) = {A_(r, m, b, s)[1:-1]}$.",) * 2,
             (f"$f(x)$-ийг $({lin(1, -r)})$-{end(r, 'dat')} хуваагаад, гарсан квадрат гурван гишүүнтийг задлаарай.", f"Divide $f(x)$ by $({lin(1, -r)})$ and factor the quadratic you get."), [same(X(cs), f"((x-({r}))*({m}*x+({b}))*(x-({s})))")])


@Fp.kind("multi-step", 3, [(-1, 3, -4), (2, 3, -4), (1, 3, -5)])
def _(r, p, q):
    cs = rts(r, p, q)
    return P(f"${pol(cs)} = 0$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${pol(cs)} = 0$.",
             xs(r, p, q), [(xs(-r, -p, -q), "zero-sign"), (xs(r), "stopped", ("Энэ нь шийдүүдийн нэг. Ногдвор квадрат тэгшитгэлийг ч бодоорой.", "That is one of the solutions. Solve the quadratic for the quotient as well.")), (xs(p, q), "missed", ("Хуваасан үржигдэхүүний язгуурыг мартжээ.", "The zero of the factor you divided by was left out."))],
             (f"$x = {r}$ үед утга $0$. Иймд $({lin(1, -r)})({pol(rts(p, q))}) = 0$, ${fs(r, p, q)} = 0$. Шийдүүд ${',\\ '.join(map(str, sorted((r, p, q))))}$.", f"At $x = {r}$ the value is $0$. So $({lin(1, -r)})({pol(rts(p, q))}) = 0$ and ${fs(r, p, q)} = 0$. The solutions are ${',\\ '.join(map(str, sorted((r, p, q))))}$."),
             G_, [same(X(cs), XF(r, p, q))])


@Fp.kind("reverse", 3, [(-1, 2, 5), (3, -2, -4), (2, -1, 6)])
def _(r, p, q):
    _1, b, c, d = rts(r, p, q)
    con = r ** 3 + b * r * r + d
    return P(f"$({lin(1, -r)})$ нь $f(x) = x^3 {sg(b)}x^2 + kx {sg(d)}$ олон гишүүнтийн үржигдэхүүн. $f(x)$-ийн бусад хоёр язгуурыг олоорой.", f"$({lin(1, -r)})$ is a factor of $f(x) = x^3 {sg(b)}x^2 + kx {sg(d)}$. Find the other two zeros of $f(x)$.",
             xs(p, q), [(xs(-p, -q), "zero-sign"), (xs(c), "stopped", ("Энэ нь $k$-гийн утга. Одоо $f(x)$-ийг задлаарай.", "That is the value of $k$. Now factor $f(x)$.")), (xs(p), "missed", ("Хоёр язгуур асуусан. Нэг нь дутуу байна.", "The question asks for two zeros. One is missing.")), (xs(r, p), "missed")],
             (f"$f({r}) = {co(r, 'k')} {sg(con)} = 0$, $k = {rat(c)}$. $f(x) = ({lin(1, -r)})({pol(rts(p, q))}) = {fs(r, p, q)}$.",) * 2,
             (f"$f({r}) = 0$-ээс $k$-г олоорой.", f"Find $k$ from $f({r}) = 0$."), [same(X([1, b, c, d]), XF(r, p, q))])


@Fp.kind("reverse", 3, [(1, -2, -6), (2, -1, 8), (3, -2, 12)])
def _(r, s, d):
    t = Q(-d, r * s)
    _1, a, b, _d = rts(r, s, t)
    assert _d == d
    V = lambda a, b: vals(a=a, b=b)
    eq = lambda v: f"{co(v*v, 'a')} {'-' if v < 0 else '+'} {co(abs(v), 'b')} = {rat(-(v**3) - d)}"
    return P(f"$f(x) = x^3 + ax^2 + bx {sg(d)}$ олон гишүүнт $({lin(1, -r)})$ ба $({lin(1, -s)})$ хоёрт үлдэгдэлгүй хуваагдана. $a$ ба $b$-г олоорой.", f"$f(x) = x^3 + ax^2 + bx {sg(d)}$ is divisible by both $({lin(1, -r)})$ and $({lin(1, -s)})$. Find $a$ and $b$.",
             V(a, b), [(V(b, a), "swap", ("$a$ ба $b$-гийн утгыг сольж бичжээ.", "The values of $a$ and $b$ are swapped.")), (V(-a, b), "sign"), (V(a, -b), "sign")],
             (f"$f({r}) = 0$: ${eq(r)}$. $f({s}) = 0$: ${eq(s)}$. Системийг бодоход $a = {rat(a)}$, $b = {rat(b)}$.", f"$f({r}) = 0$: ${eq(r)}$. $f({s}) = 0$: ${eq(s)}$. The system gives $a = {rat(a)}$, $b = {rat(b)}$."),
             ("Хуваагч бүрээс $a$ ба $b$-тэй нэг тэгшитгэл гарна.", "Each divisor gives one equation in $a$ and $b$."), [at(X([1, a, b, d]), r, 0), at(X([1, a, b, d]), s, 0)])


@Fp.kind("figure", 4, [(1, 1, 2), (-1, 2, 3), (2, 1, 3)])
def _(r, h, d):
    q = [1, -2 * h, h * h - d]
    cs = mul([1, -r], q)
    T = lambda h, t: f"$x = {rat(h)} - {t},\\ x = {rat(h)} + {t}$"
    s = f"\\sqrt{{{d}}}"
    return P(f"Зурагт $y = {pol(cs)}$ функцийн график өгчээ. Нэг язгуур нь бүхэл тоо, нөгөө хоёр нь иррационал. Иррационал хоёр язгуурыг язгуур тэмдэгтэй яг утгаар нь бичээрэй.", f"The graph of $y = {pol(cs)}$ is shown. One zero is an integer and the other two are irrational. Give the exact values of the two irrational zeros, using a square root.",
             T(h, s), [(T(-h, s), "sign"), (T(h, f"2{s}"), "arith", ("$2$-т хуваахдаа язгууртай гишүүнийг хуваагаагүй байна.", "The term with the root was not divided by $2$.")), (xs(h - d, h + d), "arith", ("Квадрат язгуур аваагүй байна.", "The square root was not taken."))],
             (f"Графикаас $x = {r}$. $({lin(1, -r)})$-{end(r, 'dat')} хуваахад ногдвор ${pol(q)}$. ${pol(q)} = 0$ тэгшитгэлээс $x = {h} \\pm {s}$.", f"The graph gives $x = {r}$. Dividing by $({lin(1, -r)})$ leaves the quotient ${pol(q)}$. From ${pol(q)} = 0$ we get $x = {h} \\pm {s}$."),
             ("Бүхэл язгуурыг графикаас уншаад, түүний үржигдэхүүнд хуваагаарай.", "Read the integer zero from the graph and divide by its factor."), [same(X(cs), f"((x-({r}))*(x-({h})-sqrt({d}))*(x-({h})+sqrt({d})))")], fig=graph(cs, y=(-7, 5)))


@Fp.kind("explain", 3, [(2, 1, 3, 3), (-1, -2, 5, 5), (3, 2, 4, 4)])
def _(r, b, c, o):
    cs = mul([1, -r], [1, b, c])
    D_ = b * b - 4 * c
    assert ev(cs, o) != 0
    return P(f"$f(x) = {pol(cs)}$ олон гишүүнтийн бүх бодит язгуурыг олоорой.", f"Find all the real zeros of $f(x) = {pol(cs)}$.",
             xs(r), [(xs(-r), "zero-sign"), (xs(r, o), "arith", (f"${o}$ нь сул гишүүний хуваагч боловч $f({o}) = {rat(ev(cs, o))}$.", f"${o}$ divides the constant term, but $f({o}) = {rat(ev(cs, o))}$.")), (("бодит язгуургүй", "no real zeros"), "arith", ("Сондгой зэргийн олон гишүүнт заавал бодит язгууртай.", "A polynomial of odd degree always has a real zero."))],
             (f"$f({r}) = 0$, $f(x) = ({lin(1, -r)})({pol([1, b, c])})$. Квадратын дискриминант ${par(b)}^2 - 4 \\cdot {c} = {D_} < 0$ тул өөр бодит язгуургүй.", f"$f({r}) = 0$ and $f(x) = ({lin(1, -r)})({pol([1, b, c])})$. The discriminant of the quadratic is ${par(b)}^2 - 4 \\cdot {c} = {D_} < 0$, so there is no other real zero."),
             ("Нэг язгуурыг олоод, ногдворын дискриминантыг шалгаарай.", "Find one zero, then check the discriminant of the quotient."), [at(X(cs), r, 0), f"Eq(len(real_roots({X(cs)})), 1)"])


@Fp.kind("explain", 3, [("x^n + 1", 1, 1, 20), ("x^n - 1", -1, 1, 25), ("x^n - 2^n", -1, 2, 31)])
def _(e, sgn, a, N):
    odd = sgn > 0
    r = sum((n_ % 2 == 1) == odd for n_ in range(1, N + 1))
    sub = f"(-{a})^n {'+ 1' if odd else '- 1' if a == 1 else '- 2^n'}"
    return P(f"$n$ нь натурал тоо, $1 \\le n \\le {N}$. $n$-ийн хэдэн утгад ${e}$ олон гишүүнт $(x + {a})$-{end(a, 'dat')} үлдэгдэлгүй хуваагдах вэ?", f"$n$ is a whole number with $1 \\le n \\le {N}$. For how many values of $n$ is ${e}$ divisible by $(x + {a})$?",
             n(r), [(n(N), "wrong-input", (f"Энэ нь бүх $n$. Үлдэгдлийг $x = -{a}$ дээр шалгаарай.", f"That is every $n$. Check the remainder at $x = -{a}$.")), (n(r + 1), "arith", ("Захын утгуудыг шалгаарай.", "Check the first and last values.")), (n(1), "missed", ("Нэг утга биш. $n$ тэгш үед, дараа нь сондгой үед үлдэгдлийг шалгаж, тохирохыг нь бүгдийг тоолоорой.", "Not just one value. Test the remainder for even $n$ and then for odd $n$, and count all that fit.")), (n(0), "arith")],
             (f"Үлдэгдэл ${sub}$. Энэ нь $n$ {'сондгой' if odd else 'тэгш'} үед л $0$. Ийм $n$ ${r}$ ширхэг.", f"The remainder is ${sub}$. It is $0$ only when $n$ is {'odd' if odd else 'even'}. There are ${r}$ such $n$."),
             (f"$x = -{a}$-{end(a, 'acc')} орлуулаад тэгш, сондгой $n$-ийг тусад нь үзээрэй.", f"Put in $x = -{a}$ and look at even and odd $n$ separately."), [f"Eq({[k for k in range(1, N+1) if (-a)**k + (1 if odd else -(a**k)) == 0].__len__()}, {r})", f"Eq((-{a})**{3 if odd else 4} {'+1' if odd else f'-{a}**4'}, 0)"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Учирлах ба алдааг олох", "Reasoning and finding mistakes"),
         ("Нэг эсрэг жишээ дүгнэлтийг үгүйсгэнэ. Нэг тохирох жишээ түүнийг батлахгүй.", "One counterexample breaks a claim. One example that fits does not prove it."),
         ("Дүгнэлт үнэн эсэхийг шийдэх, алдааг засах, тэгш ба сондгой зэргийн санааг хэрэглэх.", "Decide whether a claim holds, correct a mistake, and use even and odd degree."),
         ("Үзүүрүүд, давхрын тоо, зэрэг гурав хоорондоо таарч байгаа эсэхийг шалга.", "Check that the ends, the multiplicities and the degree agree."))

AST = [("үргэлж үнэн", "always true"), ("заримдаа үнэн", "sometimes true"), ("хэзээ ч үнэн биш", "never true")]
CLAIMS = [
    ("Сондгой зэргийн олон гишүүнт дор хаяж нэг бодит язгууртай", "A polynomial of odd degree has at least one real zero", 0,
     "Хоёр үзүүр эсрэг зүг рүү заах тул тасралтгүй муруй $x$ тэнхлэгийг заавал огтолно.", "The ends point opposite ways, so the unbroken curve must cross the $x$-axis.", ["Eq(len(real_roots(x**3+x+7)), 1)", "Eq(len(real_roots(x**5-x**4+9)), 1)"]),
    ("Дөрөвдүгээр зэргийн олон гишүүнт дөрвөн өөр бодит язгууртай", "A polynomial of degree four has four different real zeros", 1,
     "$x^4 - 5x^2 + 4$ дөрвөн язгууртай, харин $x^4 + 1$ нэг ч бодит язгуургүй.", "$x^4 - 5x^2 + 4$ has four zeros, but $x^4 + 1$ has no real zero at all.", ["Eq(len(real_roots(x**4-5*x**2+4)), 4)", "Eq(len(real_roots(x**4+1)), 0)"]),
    ("Тавдугаар зэргийн олон гишүүнт таван эргэлтийн цэгтэй", "A polynomial of degree five has five turning points", 2,
     "$5$-р зэргийн олон гишүүнт хамгийн ихдээ $4$ эргэлтийн цэгтэй.", "Degree $5$ allows at most $4$ turning points.", ["Eq(5-1, 4)"]),
]


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    m, e, r, wm, we, ch = CLAIMS[i]
    return P(f"«{m}» гэсэн өгүүлбэр үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү?", f"Is this always, sometimes or never true? “{e}.”",
             AST[r], [*((AST[j], "example") for j in range(3) if j != r), (("тэргүүлэх коэффициент эерэг үед л үнэн", "true only for a positive leading coefficient"), "example", ("Тэргүүлэх коэффициентийн тэмдгийг солиход график $x$ тэнхлэгийн хувьд тэгш хэмээр хувирна. Язгуур ба эргэлтийн цэгийн тоо өөрчлөгдөхгүй.", "Changing the sign reflects the graph in the $x$-axis. The number of zeros and of turning points stays the same."))],
             (wm, we), ("Үзүүрийн төлөв ба зэргийн хязгаарыг бодоорой.", "Think of the ends of the graph and of the limits set by the degree."), ch)


@G.kind("explain", 3, [(5,), (6,), (4,)])
def _(d):
    L = lambda v: "$" + ",\\ ".join(map(str, v)) + "$"
    good = [k for k in range(d + 1) if k % 2 == d % 2]
    bad = [k for k in range(d + 1) if k % 2 != d % 2]
    o = d % 2
    return P(f"${d}$-р зэргийн олон гишүүнтийн график $x$ тэнхлэгийг (шүргэхийг тооцохгүй) хэдэн цэгт огтолж болох вэ? Бүх боломжит тоог бичээрэй.", f"At how many points can the graph of a polynomial of degree ${d}$ cross the $x$-axis, not counting points where it only touches? Write all the possible numbers.",
             L(good), [(L(range(d + 1)), "parity", ("Огтлох бүрт тэмдэг солигдоно. Хоёр үзүүрийн тэмдэгтэй таарч байгаа эсэхийг шалгаарай.", "Each crossing changes the sign. Check that this agrees with the two ends.")), (L(bad), "parity"), (L([d]), "missed", ("Энэ нь зөвхөн хамгийн их тоо.", "That is only the largest number.")), (L(good[1:]), "missed", ("Хамгийн бага боломжийг орхижээ.", "The smallest possibility was left out."))],
             (f"Хоёр үзүүр тэнхлэгийн {'эсрэг' if o else 'нэг'} талд байна. Огтлох бүрт график нөгөө талд гардаг тул огтлолтын тоо {'сондгой' if o else 'тэгш'} бөгөөд {W(d, 'abl')} ихгүй.", f"The two ends lie on {'opposite sides' if o else 'the same side'} of the axis. Each crossing takes the graph to the other side, so the number of crossings is {'odd' if o else 'even'} and at most ${d}$."),
             ("Графикийг зүүн үзүүрээс баруун үзүүр хүртэл мөрдөөрэй.", "Follow the graph from its left end to its right end."), [*[f"Eq(Mod({d}-{k}, 2), 0)" for k in good], *[f"Eq(Mod({d}-{k}, 2), 1)" for k in bad]])


@G.kind("find-the-mistake", 3, [((-1, 3, 3), (1, 2, 1), ("Тэмүүлэн", "Temuulen")), ((-2, 1, 1), (1, 4, 2), ("Номин", "Nomin")), ((-1, 6, 5), (1, -2, 3), ("Ананд", "Anand"))])
def _(p, q, nm):
    (a, b, m), (c, d, k) = p, q
    pw = lambda v: f"^{v}" if v > 1 else ""
    e = f"{br(a, b)}{pw(m)}{br(c, d)}{pw(k)}"
    L, D_ = a ** m * c ** k, m + k
    s = lambda x: "<" if x < 0 else ">"
    lft, rgt = L * (-1) ** D_, L
    C_ = lambda u, v: f"$f(-100) {s(u)} 0,\\ f(100) {s(v)} 0$"
    f = lambda x: (a * x + b) ** m * (c * x + d) ** k
    return P(f"$f(x) = {e}$ функцийн талаар {nm[0]} «тэргүүлэх коэффициент эерэг, иймд ${C_(-lft, -rgt)[1:-1]}$» гэжээ. Алдааг засаж, $f(-100)$ ба $f(100)$-г $0$-тэй зөв жишээрэй.", f"About $f(x) = {e}$ {nm[1]} said “the leading coefficient is positive, so ${C_(-lft, -rgt)[1:-1]}$.” Correct the mistake and compare $f(-100)$ and $f(100)$ with $0$.",
             C_(lft, rgt), [(C_(-lft, -rgt), "lead-sign", (f"Энэ нь бодлогод өгсөн буруу хариу. ${br(a, b)[1:-1]}$ дотор $x$-ийн коэффициент сөрөг байна.", f"That is what {nm[1]} said. The coefficient of $x$ in ${br(a, b)[1:-1]}$ is negative.")), (C_(-lft, rgt), "parity"), (C_(lft, -rgt), "parity")],
             (f"$({co(a, 'x')}){pw(m)}$ нь $x{pw(m)}$-ийн эсрэг тэмдэгтэй тул тэргүүлэх гишүүн ${co(L, f'x^{D_}')}$. Коэффициент сөрөг, зэрэг {'тэгш' if D_ % 2 == 0 else 'сондгой'}: ${C_(lft, rgt)[1:-1]}$.", f"$({co(a, 'x')}){pw(m)}$ has the opposite sign to $x{pw(m)}$, so the leading term is ${co(L, f'x^{D_}')}$. The coefficient is negative and the degree is {'even' if D_ % 2 == 0 else 'odd'}: ${C_(lft, rgt)[1:-1]}$."),
             ("Хаалт бүрийн $x$-ийн коэффициентийн тэмдгийг хараарай.", "Look at the sign of the coefficient of $x$ in each bracket."), [f"{f(-100)} {s(lft)} 0", f"{f(100)} {s(rgt)} 0"])


SHAPES = [
    ([[(-5, 4), (-2, -2), (1, 3), (4, -4)]], [], ("өнцөгтэй", "it has corners"), "Олон гишүүнтийн график гөлгөр. Энэ график эргэх цэг бүртээ хурц өнцөгтэй байна.", "The graph of a polynomial is smooth. This one has a sharp corner wherever it turns."),
    ([[(-5, -3), (-1, 1)], [(-1, 3), (4, -2)]], None, ("тасралттай", "there is a break in it"), "Олон гишүүнтийн график тасралтгүй. Энэ график $x = -1$ дээр тасарч, өөр өндрөөс үргэлжилж байна.", "The graph of a polynomial is unbroken. This one stops at $x = -1$ and goes on from another height."),
]


@G.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    opts = [("өнцөгтэй", "it has corners"), ("тасралттай", "there is a break in it"), ("үзүүрүүд нь нэг хэвтээ шулуун руу дөхдөг", "its ends level off towards a horizontal line")]
    if i == 2:
        fig = plane(x=(-5, 5), y=(-5, 5), paths=curve(lambda t: 4 / (1 + t * t) + 1, (-5, 5), (-5, 5), 120))
        w = ("Олон гишүүнтийн үзүүрүүд дээш эсвэл доош хязгааргүй явна. Энэ графикийн хоёр үзүүр $y = 1$ шулуун руу дөхөж байна.", "The ends of a polynomial go up or down without limit. Both ends of this graph come closer and closer to the line $y = 1$.")
    else:
        pa, _o, _a, m, e = SHAPES[i]
        w = (m, e)
        kw = {"open": [(-1, 1)], "points": [(-1.0, 3.0)]} if i == 1 else {}
        fig = plane(x=(-5, 5), y=(-5, 5), paths=pa, **kw)
    fb = {0: ("График дээр хурц өнцөг алга.", "There is no sharp corner on this graph."), 1: ("Энэ графикийг харандаагаа өргөлгүй зурж болно.", "This graph can be drawn without lifting the pencil."), 2: ("Энэ графикийн үзүүрүүд хэвтээ болж тогтворжихгүй.", "The ends of this graph do not level off.")}
    return P("Зурагт өгсөн график тогтмол биш олон гишүүнтийн график байж чадахгүй. Графикийн ямар шинж үүнд саад болж байна вэ?", "This cannot be the graph of a polynomial that is not constant. What feature of the graph rules it out?",
             opts[i], [*((opts[j], "example", fb[j]) for j in range(3) if j != i), (("$x$ тэнхлэгтэй огтлолцох цэг нь хэтэрхий олон", "too many points on the $x$-axis"), "example", ("Энэ нь саад биш. Зэрэг нь хангалттай их олон гишүүнт хэдэн ч язгууртай байж чадна.", "That is no obstacle. With a large enough degree a polynomial can have any number of zeros."))],
             w, ("Олон гишүүнтийн график гөлгөр, тасралтгүй, үзүүрүүд нь хязгааргүй явдаг. Аль нь зөрчигдсөн бэ?", "The graph of a polynomial is smooth and unbroken, and its ends go on without limit. Which of these fails here?"), None, fig=fig)


@G.kind("explain", 3, [((-1, 2, 3), 2), ((-2, 1, 4), -2), ((-3, -1, 2), -1)])
def _(z, t):
    f0 = ev(rts(*z, t), 0)
    pr = -z[0] * z[1] * z[2]
    o = [r for r in z if r != t]
    return P(f"$4$-р зэргийн олон гишүүнтийн тэргүүлэх коэффициент $1$, бүх үржигдэхүүн нь шугаман. Язгуурууд нь зөвхөн ${',\\ '.join(map(str, z))}$ гурван тоо, мөн график $y$ тэнхлэгийг ${pt(0, f0)}$ цэгт огтолно. График $x$ тэнхлэгийг ямар $x$ дээр шүргэх вэ?", f"A polynomial of degree $4$ has leading coefficient $1$, and all its factors are linear. Its zeros are the three numbers ${',\\ '.join(map(str, z))}$, and its graph meets the $y$-axis at ${pt(0, f0)}$. At what $x$ does the graph touch the $x$-axis?",
             xs(t), [(xs(o[0]), "swap", (f"$x = {o[0]}$ давхар язгуур бол $f(0) = {rat(ev(rts(*z, o[0]), 0))}$ болно.", f"If $x = {o[0]}$ were the double zero, $f(0)$ would be ${rat(ev(rts(*z, o[0]), 0))}$.")), (xs(o[1]), "swap", (f"$x = {o[1]}$ давхар язгуур бол $f(0) = {rat(ev(rts(*z, o[1]), 0))}$ болно.", f"If $x = {o[1]}$ were the double zero, $f(0)$ would be ${rat(ev(rts(*z, o[1]), 0))}$.")), (xs(-t), "zero-sign")],
             (f"Дөрөв дэх үржигдэхүүн нь $x - r$, $r$ нь язгууруудын нэг. $f(0) = {pr} \\cdot (-r) = {rat(f0)}$, $r = {t}$. Энэ язгуурын давхрын тоо $2$ тул график шүргэнэ.", f"The fourth factor is $x - r$, where $r$ is one of the zeros. $f(0) = {pr} \\cdot (-r) = {rat(f0)}$, so $r = {t}$. This zero has multiplicity $2$, so the graph touches there."),
             ("Гурван язгуур $4$ зэргийг бүрдүүлэхийн тулд нэг нь хоёр удаа тоологдоно. Аль нь болохыг $f(0)$ хэлнэ.", "To make degree $4$ from three zeros one of them counts twice. $f(0)$ tells you which."), [at(XF(*z, t), 0, f0), *[f"Ne({S(ev(rts(*z, r), 0))}, {S(f0)})" for r in o]])


@G.kind("multi-step", 4, [(5, 3, 1, 4, 2, 10), (7, 5, 3, -3, 1, 6), (5, 3, 1, 6, 3, -20)])
def _(p, q, s, c, t, v):
    r = 2 * c - v
    t_ = lambda k, e: k + ("x" if e == 1 else f"x^{e}")
    e = f"{t_('a', p)} + {t_('b', q)} + {t_('c', s)} {sg(c)}"
    return P(f"$f(x) = {e}$ ба $f({t}) = {v}$. $f(-{t})$-{end(t, 'acc')} олоорой.", f"$f(x) = {e}$ and $f({t}) = {v}$. Find $f(-{t})$.",
             n(r), [(n(-v), "arith", ("$f$ сондгой функц биш. Сул гишүүн тэмдгээ солихгүй.", "$f$ is not an odd function. The constant term keeps its sign.")), (n(v), "parity", ("Сондгой зэрэгтэй гишүүнүүд тэмдгээ солино.", "The terms with odd powers change sign.")), (n(c - v), "arith", ("Сул гишүүнийг хоёр удаа тооцох ёстой: нэг удаа хасаж, нэг удаа нэмнэ.", "The constant is used twice: once subtracted and once added."))],
             (f"$x = {t}$ үед $x$-тэй гишүүнүүдийн нийлбэр ${v} {sg(-c)} = {v-c}$. $x = -{t}$ үед энэ нийлбэр ${c-v}$ болно. $f(-{t}) = {c-v} {sg(c)} = {r}$.", f"At $x = {t}$ the terms with $x$ add up to ${v} {sg(-c)} = {v-c}$. At $x = -{t}$ this sum becomes ${c-v}$. So $f(-{t}) = {c-v} {sg(c)} = {r}$."),
             ("$a$, $b$, $c$-г тусад нь олох шаардлагагүй. $x$-ийн тэмдэг солигдоход юу өөрчлөгдөх вэ?", "You do not need $a$, $b$ and $c$ separately. What changes when $x$ changes sign?"), [f"Eq((a*x**{p}+b*x**{q}+c*x**{s}+({c})).subs(x, -{t}) + (a*x**{p}+b*x**{q}+c*x**{s}+({c})).subs(x, {t}), {2*c})", f"Eq({2*c}-({v}), {r})"])


@G.kind("find-the-mistake", 3, [(2, 1, 10, 3, ("Болд", "Bold")), (5, -3, 1, 2, ("Оюу", "Oyu")), (-1, 2, 18, 4, ("Ганаа", "Ganaa"))])
def _(r, c, k, s, nm):
    e = f"({lin(1, -r)})(x^2 {sg(c)}) = {f'{k}({lin(1, -r)})' if k > 1 else lin(1, -r)}"
    return P(f"{nm[0]} ${e}$ тэгшитгэлийн хоёр талыг $({lin(1, -r)})$-{end(r, 'dat')} хувааж, $x = {-s},\\ x = {s}$ гэсэн хариу гаргажээ. Алдааг засаж, бүх шийдийг бичээрэй.", f"{nm[1]} divided both sides of ${e}$ by $({lin(1, -r)})$ and got $x = {-s},\\ x = {s}$. Correct the mistake and write all the solutions.",
             xs(r, -s, s), [(xs(r), "missed", ("Хуваахад гарсан хоёр шийд ч зөв. Алдагдсаныг нь нэмээрэй.", "The two solutions from the division are right as well. Add the lost one.")), (xs(-r, -s, s), "zero-sign", (f"Алдагдсан шийд ${lin(1, -r)} = 0$ тэгшитгэлээс гарна. Тэмдгийг нь шалгаарай.", f"The lost solution comes from ${lin(1, -r)} = 0$. Check its sign.")), (xs(r, s), "missed", (f"$x^2 = {s*s}$ нь хоёр шийдтэй.", f"$x^2 = {s*s}$ has two solutions."))],
             (f"${lin(1, -r)} = 0$ байж болох тул хувааж болохгүй. $({lin(1, -r)})(x^2 {sg(c-k)}) = 0$. Эндээс $x = {r}$ эсвэл $x = \\pm {s}$.", f"We may not divide, because ${lin(1, -r)} = 0$ is possible. $({lin(1, -r)})(x^2 {sg(c-k)}) = 0$, so $x = {r}$ or $x = \\pm {s}$."),
             ("Бүгдийг нэг талд шилжүүлээд нийтлэг үржигдэхүүнийг гаргаарай.", "Move everything to one side and take out the common factor."), [f"Eq(({v}-({r}))*(({v})**2+({c})), {k}*({v}-({r})))" for v in (r, s, -s)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загварчлал ба олон алхамт бодлого", "Models and multi-step problems"),
         ("Олон гишүүнтийг зохиож, нэг язгуурыг олоод, хариуг нөхцөлтэй тулгана.", "Build the polynomial, find one zero, and check the answer against the situation."),
         ("Бодит нөхцөлийг олон гишүүнтийн тэгшитгэлээр бичиж, утга учиртай шийдийг ялгах.", "Write a situation as a polynomial equation and keep the solutions that make sense."),
         ("Бүгдийг нэг талд шилжүүл, задал, утгагүй шийдийг хас.", "Move everything to one side, factor, and drop solutions that make no sense."))


def sheet(w, h):
    s, c = 6 / h, 0.75
    H_, L = w * s, 6.0
    P_ = {"A": (0, 0), "B": (L, 0), "C": (L, H_), "D": (0, H_)}
    o = []
    for i, (cx, cy, sx, sy) in enumerate([(0, 0, 1, 1), (L, 0, -1, 1), (L, H_, -1, -1), (0, H_, 1, -1)]):
        P_.update({f"p{i}": (cx, cy), f"q{i}": (cx + sx * c, cy), f"r{i}": (cx + sx * c, cy + sy * c), f"s{i}": (cx, cy + sy * c)})
        o += [{"kind": "polygon", "points": [f"p{i}", f"q{i}", f"r{i}", f"s{i}"]}]
    P_.update(u=(0, -0.55), v=(L, -0.55), g=(-0.55, 0), t=(-0.55, H_))
    return geo_fig(P_, [*o, seg("A", "B", str(h)), seg("B", "C", str(w)), seg("C", "D"), seg("D", "A"), seg("s0", "r0"), seg("q0", "r0"), seg("s3", "r3"), seg("q3", "r3", "x"), seg("q1", "r1"), seg("s1", "r1"), seg("q2", "r2"), seg("s2", "r2")])


@H.kind("modelling", 4, [(10, 14, 1, 3), (16, 20, 2, 4), (14, 16, 2, 3)])
def _(w, h, a, b):
    V = a * (w - 2 * a) * (h - 2 * a)
    c = (w + h) // 2 - a - b
    cs = [1, -(w + h) // 2, w * h // 4, -V // 4]
    U = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    return P(f"${w}$ см ба ${h}$ см талтай тэгш өнцөгт цаасны дөрвөн булангаас $x$ см талтай квадрат хайчилж аваад, цаасыг нугалж задгай хайрцаг хийжээ. $x = {a}$ үед эзэлхүүн ${V}$ см³. Өөр ямар $x$ үед эзэлхүүн мөн ${V}$ см³ байх вэ?", f"Squares with side $x$ cm are cut from the four corners of a ${w}$ cm by ${h}$ cm sheet of paper, and the sheet is folded into an open box. At $x = {a}$ the volume is ${V}$ cm³. For what other $x$ is the volume also ${V}$ cm³?",
             U(b), [(U(c), "arith", (f"Тэгшитгэлийг хангах боловч $2x$ нь {W(w, 'abl')} их болно.", f"It satisfies the equation, but $2x$ is more than ${w}$.")), (U(Q(w, 2) - a), "arith", ("Эзэлхүүний график парабол биш тул тэгш хэмээр олж болохгүй. Тэгшитгэлийг бодоорой.", "The graph of the volume is not a parabola, so symmetry does not help. Solve the equation.")), (U(b + 1 if b + 1 not in (c, Q(w, 2) - a) else b + 2), "arith"), (U(Q(w, 2)), "arith", ("Энэ үед хайрцагны ёроолгүй болно.", "Then the box has no base."))],
             (f"$x({w} - 2x)({h} - 2x) = {V}$ тэгшитгэлийг $4$-т хуваавал ${pol(cs)} = 0$, ${fs(a, b, c)} = 0$. $2x < {w}$ тул $x = {c}$ тохирохгүй, $x = {b}$.", f"Dividing $x({w} - 2x)({h} - 2x) = {V}$ by $4$ gives ${pol(cs)} = 0$, ${fs(a, b, c)} = 0$. Since $2x < {w}$, $x = {c}$ does not fit, so $x = {b}$."),
             (f"$x = {a}$ нь язгуур болохыг мэдэж байгаа тул $({lin(1, -a)})$-{end(a, 'dat')} хуваагаарай.", f"You already know that $x = {a}$ is a zero, so divide by $({lin(1, -a)})$."), [f"Eq({b}*({w}-2*{b})*({h}-2*{b}), {V})", same(X(cs), XF(a, b, c)), f"2*{c} >= {w}"], fig=sheet(w, h))


@H.kind("modelling", 3, [(1, 2, 3), (0, 3, 4), (2, -1, 5)])
def _(p, q, w):
    V = w * (w + p) * (w + q)
    cs = [1, p + q, p * q, -V]
    qd = [1, p + q + w, p * q + w * (p + q + w)]
    L = ("урт нь өргөнтэйгөө тэнцүү", "its length is equal to its width") if p == 0 else (f"урт нь өргөнөөсөө ${p}$ см их", f"its length is ${p}$ cm more than its width")
    M = (f"өндөр нь өргөнөөсөө ${abs(q)}$ см {'их' if q > 0 else 'бага'}", f"its height is ${abs(q)}$ cm {'more' if q > 0 else 'less'} than its width")
    U = lambda v: (f"${v}$ см", f"${v}$ cm")
    D_ = qd[1] ** 2 - 4 * qd[2]
    return P(f"Тэгш өнцөгт параллелепипед хайрцагны {L[0]}, {M[0]}. Эзэлхүүн ${V}$ см³ бол өргөнийг олоорой.", f"A box is a rectangular block: {L[1]} and {M[1]}. Its volume is ${V}$ cm³. Find its width.",
             U(w), [(U(w + max(p, q)), "arith", ("Энэ нь хамгийн урт ирмэг. Өргөнийг асуусан.", "That is the longest edge. The question asks for the width.")), (U(w + 1 if w + 1 != w + max(p, q) else w - 1), "arith", ("Орлуулж эзэлхүүнийг шалгаарай.", "Put it in and check the volume.")), (U(w - 1 if w + 1 != w + max(p, q) else w - 2), "arith", ("Орлуулж эзэлхүүнийг шалгаарай.", "Put it in and check the volume."))],
             (f"Өргөн $x$ бол ${'x^2' if p == 0 else f'x({lin(1, p)})'}({lin(1, q)}) = {V}$, ${pol(cs)} = 0$. $({lin(1, -w)})({pol(qd)}) = 0$. Квадратын дискриминант ${D_}$ сөрөг тул $x = {w}$ цорын ганц шийд.", f"With width $x$: ${'x^2' if p == 0 else f'x({lin(1, p)})'}({lin(1, q)}) = {V}$, ${pol(cs)} = 0$. $({lin(1, -w)})({pol(qd)}) = 0$. The discriminant of the quadratic is ${D_}$, which is negative, so $x = {w}$ is the only solution."),
             (f"Гурван ирмэгийг $x$-ээр бичээд, {W(V, 'gen')} хуваагчдаас язгуур хайгаарай.", f"Write the three edges in terms of $x$ and look for a zero among the divisors of ${V}$."), [f"Eq({w}*({w}+{p})*({w}+({q})), {V})", f"Eq(len(real_roots({X(cs)})), 1)"])


@H.kind("multi-step", 3, [((1, 2, -3), 2), ((-1, -2, 3), 4), ((1, 3, -4), 3)])
def _(z, m):
    _1, _0, c, d = rts(*z)
    cu, ln = pol([1, 0, c + m, 0]), lin(m, -d)
    return P(f"$y = {cu}$ муруй ба $y = {ln}$ шулууны бүх огтлолцлын цэгийн $x$ координатыг олоорой.", f"Find the $x$-coordinates of all the points where the curve $y = {cu}$ meets the straight line $y = {ln}$.",
             xs(*z), [(xs(*[-t for t in z]), "zero-sign"), (xs(z[0]), "stopped", ("Энэ нь нэг огтлолцол. Ногдвор квадратыг ч бодоорой.", "That is one of the points. Solve the quadratic for the quotient as well.")), (xs(z[1], z[2]), "missed")],
             (f"${cu} = {ln}$, ${pol([1, 0, c, d])} = 0$. $x = {z[0]}$ язгуур тул $({lin(1, -z[0])})({pol(rts(z[1], z[2]))}) = 0$. Иймд $x$ нь ${',\\ '.join(map(str, sorted(z)))}$.", f"${cu} = {ln}$, ${pol([1, 0, c, d])} = 0$. $x = {z[0]}$ is a zero, so $({lin(1, -z[0])})({pol(rts(z[1], z[2]))}) = 0$. So $x$ is ${',\\ '.join(map(str, sorted(z)))}$."),
             ("Хоёр $y$-ийг тэнцүүлж, бүгдийг нэг талд шилжүүлээрэй.", "Set the two $y$ equal and move everything to one side."), [same(f"({X([1, 0, c + m, 0])} - {X([m, -d])})", XF(*z))])


@H.kind("modelling", 3, [(6, 2, 8, 4), (5, 1, 2, 4), (9, 3, 18, 6)])
def _(b, x0, h0, x1):
    a = Q(h0, x0 * x0 * (b - x0))
    h1 = a * x1 * x1 * (b - x1)
    U = lambda v: (f"${rat(v)}$ м", f"${rat(v)}$ m")
    return P(f"Толгодын өндрийг $h(x)$ метр гэж тэмдэглэв. Энд $x$ нь зүүн захаас хэвтээ чиглэлд хэмжсэн зай, нэгж нь арван метр. $h$ нь куб олон гишүүнт, график нь $x$ тэнхлэгийг $x = 0$ дээр шүргэж, $x = {b}$ дээр огтолно. $h({x0}) = {h0}$ бол $h({x1})$ өндрийг олоорой.", f"The height of a hill is $h(x)$ metres. Here $x$ is the horizontal distance from its left edge, in units of ten metres. $h$ is a cubic polynomial whose graph touches the $x$-axis at $x = 0$ and crosses it at $x = {b}$. $h({x0}) = {h0}$. Find the height $h({x1})$.",
             U(h1), [(U(Q(h0 * x1, x0)), "arith", ("Өндөр зайтай шууд пропорционал биш.", "The height is not proportional to the distance.")), (U(h1 / a), "lead"), (U(Q(h0, x0 * (b - x0)) * x1 * (b - x1)), "mult", ("Шүргэх язгуур $x = 0$-ийн давхрын тоо $2$ байх ёстой.", "The touching zero $x = 0$ must have multiplicity $2$.")), (U(h1 + h0), "arith")],
             (f"$h(x) = ax^2({b} - x)$. $h({x0}) = {x0*x0*(b-x0)}a = {h0}$, $a = {rat(a)}$. $h({x1}) = {rat(a)} \\cdot {x1*x1} \\cdot {b-x1} = {rat(h1)}$ м.", f"$h(x) = ax^2({b} - x)$. $h({x0}) = {x0*x0*(b-x0)}a = {h0}$, so $a = {rat(a)}$. $h({x1}) = {rat(a)} \\cdot {x1*x1} \\cdot {b-x1} = {rat(h1)}$ m."),
             ("Шүргэх язгуур хоёр удаа тоологдоно. Дараа нь $a$-г олоорой.", "The touching zero counts twice. Then find $a$."), [f"Eq({S(a)}*{x0}**2*({b}-{x0}), {h0})", f"Eq({S(a)}*{x1}**2*({b}-{x1}), {S(h1)})"])


@H.kind("modelling", 3, [(8,), (5,), (16,)])
def _(k):
    s = int(Q(3 * k + 1) ** Q(1, 2))
    L = lambda m: f"${m-1},\\ {m},\\ {m+1}$"
    return P(f"Дараалсан гурван натурал тооны үржвэр нийлбэрээсээ ${k}$ дахин их. Эдгээр тоог олоорой.", f"The product of three consecutive positive whole numbers is ${k}$ times their sum. Find the numbers.",
             L(s), [(L(s + 1), "arith", ("Олсон $n$ нь дундах тоо, эхний тоо биш.", "The $n$ you found is the middle number, not the first.")), (L(s - 1), "arith", ("Олсон $n$ нь дундах тоо, сүүлийн тоо биш.", "The $n$ you found is the middle number, not the last.")), (L(s + 2), "arith", ("Үржвэр ба нийлбэрийг бодож шалгаарай.", "Work out the product and the sum to check."))],
             (f"Дундах тоо $n$: $(n - 1)n(n + 1) = {k} \\cdot 3n$, $n(n^2 - {3*k+1}) = 0$. $n > 0$ тул $n = {s}$. Шалгалт: ${s-1} \\cdot {s} \\cdot {s+1} = {(s-1)*s*(s+1)}$, ${k} \\cdot {3*s} = {3*k*s}$.", f"With middle number $n$: $(n - 1)n(n + 1) = {k} \\cdot 3n$, $n(n^2 - {3*k+1}) = 0$. As $n > 0$, $n = {s}$. Check: ${s-1} \\cdot {s} \\cdot {s+1} = {(s-1)*s*(s+1)}$ and ${k} \\cdot {3*s} = {3*k*s}$."),
             ("Дундах тоог $n$ гэвэл нийлбэр нь $3n$ болно.", "If the middle number is $n$, the sum is $3n$."), [f"Eq({s-1}*{s}*{s+1}, {k}*3*{s})"])


@H.kind("compare", 3, [(2, 3), (-1, -4), (3, 5)])
def _(a, b):
    c = rts(a, a, a)
    cs = [*c[:-1], c[-1] + b]
    Y = lambda a, b: f"$y = ({lin(1, -a)})^3 {sg(b)}$"
    sd = (f"${abs(a)}$ нэгж {'баруун' if a > 0 else 'зүүн'} тийш", f"${abs(a)}$ {'unit' if abs(a) == 1 else 'units'} {'right' if a > 0 else 'left'}")
    ud = (f"${abs(b)}$ нэгж {'дээш' if b > 0 else 'доош'}", f"${abs(b)}$ units {'up' if b > 0 else 'down'}")
    return P(f"$y = {pol(cs)}$ функцийн график нь $y = x^3$ графикийг шилжүүлснээр гарна. Тэгшитгэлийг $y = (x - h)^3 + k$ хэлбэрт бичээрэй.", f"The graph of $y = {pol(cs)}$ is a shifted copy of the graph of $y = x^3$. Write the equation in the form $y = (x - h)^3 + k$.",
             Y(a, b), [(Y(-a, b), "sign"), (Y(a, cs[-1]), "arith", ("Кубыг задлахад өөрийн сул гишүүн гарна. Түүнийг тооцоогүй байна.", "Expanding the cube gives a constant of its own, which was not counted.")), (Y(a, -b), "sign"), (Y(3 * a, b), "arith", ("$x^2$-ийн коэффициент $-3h$ байна.", "The coefficient of $x^2$ is $-3h$."))],
             (f"$x^2$-ийн коэффициент $-3h = {rat(cs[1])}$, $h = {a}$. $({lin(1, -a)})^3 = {pol(c)}$ тул $k = {rat(cs[-1])} {sg(-c[-1])} = {b}$. Графикийг {sd[0]}, {ud[0]} шилжүүлсэн.", f"The coefficient of $x^2$ is $-3h = {rat(cs[1])}$, so $h = {a}$. $({lin(1, -a)})^3 = {pol(c)}$, so $k = {rat(cs[-1])} {sg(-c[-1])} = {b}$. The graph was moved {sd[1]} and {ud[1]}."),
             ("$(x - h)^3 = x^3 - 3hx^2 + 3h^2x - h^3$. $x^2$-ийн коэффициентийг жишээрэй.", "$(x - h)^3 = x^3 - 3hx^2 + 3h^2x - h^3$. Compare the coefficients of $x^2$."), [same(X(cs), f"((x-({a}))**3+({b}))")])


@H.kind("reverse", 3, [(2, -4), (-1, 3), (3, 18)])
def _(s, y0):
    r = Q(-y0, s * s)
    _1, a, b, c = rts(s, s, r)
    V = lambda a, b, c: vals(a=a, b=b, c=c)
    return P(f"$y = x^3 + ax^2 + bx + c$ функцийн график $x$ тэнхлэгийг ${pt(s, 0)}$ цэгт шүргэж, $y$ тэнхлэгийг ${pt(0, y0)}$ цэгт огтолно. $a$, $b$, $c$-г олоорой.", f"The graph of $y = x^3 + ax^2 + bx + c$ touches the $x$-axis at ${pt(s, 0)}$ and meets the $y$-axis at ${pt(0, y0)}$. Find $a$, $b$ and $c$.",
             V(a, b, c), [(V(-a, b, c), "sign"), (V(a, -b, c), "sign"), (V(a, b, -c), "sign", (f"$x = 0$ үед $y = c$. Энэ нь ${y0}$ байх ёстой.", f"At $x = 0$ we have $y = c$, which must be ${y0}$."))],
             (f"$y = ({lin(1, -s)})^2(x - r)$. $x = 0$: ${co(-s*s, 'r')} = {y0}$, $r = {rat(r)}$. $({lin(1, -s)})^2({lin(1, -r)}) = {pol([1, a, b, c])}$.",) * 2,
             ("Шүргэх цэг давхар язгуур өгнө. Гурав дахь язгуурыг $y$ тэнхлэгтэй огтлолцох цэгээс олоорой.", "The touching point gives a double zero. Find the third zero from the $y$-axis."), [same(X([1, a, b, c]), XF((s, 2), r)), f"Eq({c}, {y0})"])


@H.kind("multi-step", 3, [(-2, 1, 3), (-1, 2, 4), (-4, -1, 2)])
def _(p, q, r):
    y0 = -p * q * r
    A_ = Q((r - p) * abs(y0), 2)
    return P(f"$y = {fs(p, q, r)}$ функцийн графикийн $x$ тэнхлэгтэй огтлолцох хамгийн зүүн ба хамгийн баруун цэг, мөн $y$ тэнхлэгтэй огтлолцох цэгээр гурвалжин байгуулав. Гурвалжны талбайг олоорой.", f"A triangle has its vertices at the leftmost and the rightmost points where the graph of $y = {fs(p, q, r)}$ meets the $x$-axis and at the point where it meets the $y$-axis. Find the area of the triangle.",
             n(A_), [(n(2 * A_), "arith", ("Гурвалжны талбайд $2$-т хуваана.", "The area of a triangle is half the product.")), (n(Q((q - p) * abs(y0), 2)), "missed", ("Хамгийн баруун цэгийн оронд дундах язгуурыг авчээ.", "The middle zero was taken instead of the rightmost one.")), (n(Q((r - q) * abs(y0), 2)), "missed", ("Хамгийн зүүн цэгийн оронд дундах язгуурыг авчээ.", "The middle zero was taken instead of the leftmost one.")), (n(Q(abs(r + p) * abs(y0), 2)), "sign")],
             (f"Суурийн урт ${r} {sg(-p)} = {r-p}$. $f(0) = {y0}$ тул өндөр ${abs(y0)}$. Талбай $\\frac{{{r-p} \\cdot {abs(y0)}}}{{2}} = {rat(A_)}$.", f"The base has length ${r} {sg(-p)} = {r-p}$. $f(0) = {y0}$, so the height is ${abs(y0)}$. The area is $\\frac{{{r-p} \\cdot {abs(y0)}}}{{2}} = {rat(A_)}$."),
             ("Суурь нь $x$ тэнхлэг дээр, өндөр нь $f(0)$-ийн модуль.", "The base lies on the $x$-axis and the height is the absolute value of $f(0)$."), [at(XF(p, q, r), 0, y0), f"Eq(Rational({(r-p)*abs(y0)}, 2), {S(A_)})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Олон гишүүнтийг шууд олохоос өмнө тохиромжтой туслах олон гишүүнт хайгаарай.", "Before finding the polynomial itself, look for a helpful polynomial next to it."),
         ("Язгуур, үлдэгдэл, коэффициентийн санааг нэгтгэх.", "Combine ideas about zeros, remainders and coefficients."),
         ("Ялгавар олон гишүүнтийн язгуурыг ажиглаарай.", "Look at the zeros of a difference of polynomials."))


@Z.kind("multi-step", 5, [((1, 0), 4), ((0, 5), 5), ((2, 0), 6)])
def _(g, t):
    m, b = g
    v = [m * i + b for i in (1, 2, 3)]
    pr = (t - 1) * (t - 2) * (t - 3)
    gt = m * t + b
    r = pr + gt
    gs = lin(m, b)
    return P(f"$P(x)$ нь тэргүүлэх коэффициент нь $1$ байх куб олон гишүүнт. $P(1) = {v[0]}$, $P(2) = {v[1]}$, $P(3) = {v[2]}$ бол $P({t})$-{end(t, 'acc')} олоорой.", f"$P(x)$ is a cubic polynomial with leading coefficient $1$. $P(1) = {v[0]}$, $P(2) = {v[1]}$ and $P(3) = {v[2]}$. Find $P({t})$.",
             n(r), [(n(gt), "arith", ("Зүй тогтлыг үргэлжлүүлсэн байна. Гэвч $P$ нь куб олон гишүүнт.", "That just continues the pattern, but $P$ is a cubic.")), (n(pr), "missed", (f"$(x - 1)(x - 2)(x - 3)$ дээр ${gs}$ нэмэхээ мартжээ.", f"The part ${gs}$ was not added to $(x - 1)(x - 2)(x - 3)$.")), (n(pr - gt), "sign")],
             (f"$P(x) - {par(b) if m == 0 else gs}$ нь $1,\\ 2,\\ 3$ язгууртай. Иймд $P(x) = (x - 1)(x - 2)(x - 3) + {gs}$, $P({t}) = {pr} + {gt} = {r}$.", f"$P(x) - {par(b) if m == 0 else gs}$ has the zeros $1,\\ 2,\\ 3$. So $P(x) = (x - 1)(x - 2)(x - 3) + {gs}$ and $P({t}) = {pr} + {gt} = {r}$."),
             ("$P(x)$-ээс ямар энгийн илэрхийллийг хасвал $1$, $2$, $3$ дээр тэг болох вэ?", "What simple expression can you subtract from $P(x)$ to get zero at $1$, $2$ and $3$?"), [f"Eq(((x-1)*(x-2)*(x-3)+{m}*x+{b}).subs(x, {t}), {r})", *[f"Eq(((x-1)*(x-2)*(x-3)+{m}*x+{b}).subs(x, {i+1}), {v[i]})" for i in range(3)]])


@Z.kind("multi-step", 5, [(1, 5, 3, 11), (-1, 4, 2, -2), (-2, 1, 3, 11)])
def _(p, u, q, v):
    a = Q(v - u, q - p)
    b = u - a * p
    L = lambda a, b: f"${lin(a, b)}$"
    return P(f"$f(x)$ олон гишүүнтийг $({lin(1, -p)})$-{end(p, 'dat')} хуваахад ${u}$, $({lin(1, -q)})$-{end(q, 'dat')} хуваахад ${v}$ үлдэнэ. $f(x)$-ийг ${fs(p, q)}$ үржвэрт хуваахад гарах үлдэгдлийг олоорой. Үлдэгдэл $ax + b$ хэлбэртэй.", f"The polynomial $f(x)$ leaves ${u}$ on division by $({lin(1, -p)})$ and ${v}$ on division by $({lin(1, -q)})$. Find the remainder when $f(x)$ is divided by the product ${fs(p, q)}$. It has the form $ax + b$.",
             L(a, b), [(L(a, -b), "sign"), (n(u * v), "arith", ("Үлдэгдлүүдийг үржүүлж болохгүй. $f(x) = \\ldots + ax + b$-д хоёр утгыг орлуулаарай.", "The remainders do not multiply. Put both values into $f(x) = \\ldots + ax + b$.")), (n(u + v), "arith", ("Үлдэгдлүүд нэмэгдэхгүй. $f(x) = \\ldots + ax + b$-д хоёр утгыг орлуулаарай.", "The remainders do not add. Put both values into $f(x) = \\ldots + ax + b$.")), (L(-a, b), "sign")],
             (f"$f(x) = {fs(p, q)} \\cdot q(x) + ax + b$. $f({p}) = {co(p, 'a')} + b = {u}$, $f({q}) = {co(q, 'a')} + b = {v}$. Эндээс $a = {rat(a)}$, $b = {rat(b)}$.", f"$f(x) = {fs(p, q)} \\cdot q(x) + ax + b$. $f({p}) = {co(p, 'a')} + b = {u}$ and $f({q}) = {co(q, 'a')} + b = {v}$. So $a = {rat(a)}$, $b = {rat(b)}$."),
             (f"$x = {p}$ ба $x = {q}$ үед үржвэр тэг болно.", f"At $x = {p}$ and $x = {q}$ the product is zero."), [f"Eq({S(a)}*({p})+({S(b)}), {u})", f"Eq({S(a)}*({q})+({S(b)}), {v})"])


@Z.kind("reverse", 4, [([2, 0, 5, 1], -2), ([1, 4, 0, 3], -3), ([3, 2, 7, 0], -1)])
def _(cs, t):
    N = int(ev(cs, 10))
    r = ev(cs, t)
    Y = lambda c: f"$f(x) = {pol(c)}$"
    return P(f"$f(x)$ олон гишүүнтийн бүх коэффициент сөрөг биш, $10$-аас бага бүхэл тоо, $f(10) = {N}$. $f({t})$-{end(t, 'acc')} олоорой.", f"All the coefficients of the polynomial $f(x)$ are whole numbers less than $10$, none of them negative, and $f(10) = {N}$. Find $f({t})$.",
             n(r), [(n(ev(cs, -t)), "sign", (f"$f({-t})$-{end(t, 'acc')} бодсон байна.", f"That is $f({-t})$.")), (n(-r), "sign"), (n(Q(N * t, 10)), "arith", ("$f$ шууд пропорционал биш. Эхлээд коэффициентүүдийг олоорой.", "$f$ is not proportional. Find the coefficients first."))],
             (f"${N}$ тооны цифрүүд нь коэффициентүүд: ${Y(cs)[1:-1]}$. $f({t}) = {rat(r)}$.", f"The digits of ${N}$ are the coefficients: ${Y(cs)[1:-1]}$. So $f({t}) = {rat(r)}$."),
             (f"${N}$ тоог $10$-ын зэргүүдээр задалж бичээрэй.", f"Write ${N}$ using powers of $10$."), [at(X(cs), 10, N), at(X(cs), t, r)])


@Z.kind("reverse", 5, [(4, 3), (2, 5), (-1, 4)])
def _(m, d):
    z = (m - d, m, m + d)
    _1, b, c, e = rts(*z)
    return P(f"$y = x^3 {sg(b)}x^2 + kx {sg(e)}$ функцийн гурван язгуур тоон шулуун дээр ижил зайтай байрлана. Язгууруудыг олоорой.", f"The three zeros of $y = x^3 {sg(b)}x^2 + kx {sg(e)}$ are equally spaced on the number line. Find the zeros.",
             xs(*z), [(xs(*[-t for t in z]), "zero-sign"), (xs(m - 1, m, m + 1), "arith", ("Дундах язгуур зөв, зай буруу. Сул гишүүнийг ашиглаарай.", "The middle zero is right but the spacing is not. Use the constant term.")), (xs(m - d * d, m, m + d * d), "arith", ("Зайн квадратаас язгуур аваагүй байна.", "The square root of the squared spacing was not taken."))],
             (f"Язгуурууд $m - d,\\ m,\\ m + d$. Нийлбэр $3m = {rat(-b)}$ тул $m = {m}$. Үржвэр $m(m^2 - d^2) = {rat(-e)}$ тул $d^2 = {d*d}$, $d = {d}$. Язгуурууд ${',\\ '.join(map(str, z))}$.", f"Call the zeros $m - d,\\ m,\\ m + d$. Their sum is $3m = {rat(-b)}$, so $m = {m}$. Their product is $m(m^2 - d^2) = {rat(-e)}$, so $d^2 = {d*d}$ and $d = {d}$. The zeros are ${',\\ '.join(map(str, z))}$."),
             ("$(x - p)(x - q)(x - r)$-ийг задлавал $x^2$-ийн коэффициент $-(p + q + r)$, сул гишүүн $-pqr$ болно.", "Expanding $(x - p)(x - q)(x - r)$ gives $-(p + q + r)$ as the coefficient of $x^2$ and $-pqr$ as the constant."), [same(X([1, b, c, e]), XF(*z)), f"Eq({z[1]-z[0]}, {z[2]-z[1]})"])


PARTS = [A, B, C, D, E, Fp, G, H, Z]
