# -*- coding: utf-8 -*-
"""Algebra 2 · Polynomial functions.

Skill: read the ends of a graph from the leading term, divide by long division
and by Horner's scheme, use the remainder and factor theorems, factor by integer
roots, grouping, substitution and cubes, read multiplicity from a graph, and
solve an equation completely, complex solutions included.
What goes wrong: a missing power skipped in Horner's scheme, the sign of c in
x + c, a^3 + b^3 taken for (a + b)^3, only the real solution given, a model's
answer not tested against the story.
Can do it: move between remainder, value, factor, zero and graph, take a
polynomial apart by its structure, and say how many zeros of each kind it has.
"""
from bank_kit import WHY, P, Part, Q, S, W, arc, big, curve, geo_fig, lin, par, plane, rat, seg, sg, table
from mn_numerals import suffix  # bank_kit puts scripts/i18n on the path

UNIT, PREFIX = "polynomial-functions", "alg2-pl"
TITLE = ("Олон гишүүнт функц", "Polynomial Functions")
BLURB = ("Үзүүрийн төлөв, хуваалт ба Безугийн теорем, их зэргийн олон гишүүнтийг задлах, давхрын тоо, их зэргийн тэгшитгэлийн бодит ба комплекс шийд.",
         "End behavior, division and the remainder theorem, factoring higher degrees, multiplicity, and the real and complex solutions of polynomial equations.")
MASTERY = {
    "skill": ("Олон гишүүнтийг хувааж, үржигдэхүүн болгон задалж, язгуур, давхрын тоо, графикийг холбож, тэгшитгэлийг комплекс шийдтэй нь бүрэн бодно.",
              "Divide and factor polynomials, connect zeros, multiplicity and graph, and solve equations completely, complex solutions included."),
    "mistakes": [
        ("Горнерийн схемд орхигдсон зэргийн $0$ коэффициентийг бичихгүй байх.", "Leaving out the $0$ of a missing power in Horner's scheme."),
        ("$x + 2$-т хуваахдаа $c = 2$ гэж авах.", "Taking $c = 2$ when dividing by $x + 2$."),
        ("$a^3 + b^3$-ийг $(a + b)^3$-тэй адилтгах.", "Taking $a^3 + b^3$ for $(a + b)^3$."),
        ("Нэг бодит шийд олоод зогсох.", "Stopping at one real solution."),
        ("Загварын шийдийг бодлогын нөхцөлтэй тулгахгүй байх.", "Not testing the solutions of a model against the story."),
    ],
    "canDo": ("Үлдэгдэл, утга, үржигдэхүүн, язгуур, графикийн аль нэгээс нөгөөд шилжиж, илэрхийллийн бүтцийг ашиглан их зэргийн тэгшитгэлийг бүрэн бодно.",
              "Move freely between remainder, value, factor, zero and graph, and use structure to solve equations of higher degree completely."),
}
WHY.update({
    "sign": ("Тооцоонд нэг тэмдгийг алджээ.", "A sign was lost in the working."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "missed": ("Хариуны нэг хэсгийг орхижээ.", "Part of the answer is missing."),
    "real-only": ("Зөвхөн бодит шийдийг бичжээ. Комплекс шийдүүд нь бас хариунд орно.", "Only the real solution is given. The complex solutions belong to the answer too."),
    "root-sign": ("Язгуурын тэмдгийг сольжээ. $x - c$ үржигдэхүүн $x = c$ үед тэг болно.", "The sign of a zero is changed. The factor $x - c$ is zero at $x = c$."),
    "i-lost": ("$x^2$ сөрөг тоотой тэнцэж байгаа тул шийдэд $i$ гарна.", "$x^2$ equals a negative number here, so the solutions contain $i$."),
    "cube-middle": ("Кубийн томьёоны хоёр дахь хаалтын дунд гишүүн $ab$, харин $2ab$ биш.", "The middle term of the second bracket in the formula for cubes is $ab$, not $2ab$."),
    "cube-of-binomial": ("Кубуудын нийлбэр, ялгавар нь хоёр гишүүнтийн кубтэй тэнцүү биш. Хаалтыг нээж шалгаарай.", "A sum or difference of cubes is not the cube of a binomial. Expand to check."),
    "u-not-x": ("Энэ нь орлуулсан хувьсагчийн утгууд. Буцааж $x$-ийг олно.", "Those are the values of the new variable. Go back to $x$."),
    "lead": ("Тэргүүлэх коэффициентийг тооцоогүй байна.", "The leading coefficient was not taken into account."),
    "mult": ("График $x$ тэнхлэгийг шүргэж байгаа язгуур бүр хоёр удаа тоологдоно.", "Every zero where the graph touches the axis counts twice."),
})


# --- helpers ----------------------------------------------------------------
def pol(cs, x="x"):
    """[2, 0, -5, 1] -> 2x^3 - 5x + 1"""
    out, d = "", len(cs) - 1
    for i, c in enumerate(cs):
        c, k = Q(c), d - i
        if c == 0:
            continue
        v = "" if k == 0 else x if k == 1 else f"{x}^{k}" if k < 10 else f"{x}^{{{k}}}"
        a = rat(abs(c)) if (abs(c) != 1 or k == 0) else ""
        out += (f" {'-' if c < 0 else '+'} " if out else "-" if c < 0 else "") + a + v
    return out or "0"


def m(t):
    return f"${t}$"


def pm(cs, x="x"):
    return m(pol(cs, x))


def n(v):
    return f"${rat(v)}$"


def sy(cs, x="x"):
    d = len(cs) - 1
    return "(" + " + ".join(f"({S(c)})*{x}**{d-i}" for i, c in enumerate(cs)) + ")"


def mul(*ps):
    r = [Q(1)]
    for p in ps:
        t = [Q(0)] * (len(r) + len(p) - 1)
        for i, a in enumerate(r):
            for j, b in enumerate(p):
                t[i + j] += Q(a) * Q(b)
        r = t
    return r


def add(p, q, k=1):
    w = max(len(p), len(q))
    p, q = [0] * (w - len(p)) + list(p), [0] * (w - len(q)) + list(q)
    return [Q(a) + k * Q(b) for a, b in zip(p, q)]


def trim(p):
    p = list(p)
    while len(p) > 1 and p[0] == 0:
        p = p[1:]
    return p


def ev(cs, x):
    r = Q(0)
    for c in cs:
        r = r * Q(x) + Q(c)
    return r


def fv(cs):
    """The polynomial as a float function, for drawing."""
    return lambda x: sum(float(c) * x ** (len(cs) - 1 - i) for i, c in enumerate(cs))


def horner(cs, c):
    """The lower line of the scheme: the quotient, then the remainder."""
    out, r = [], Q(0)
    for a in cs:
        r = r * Q(c) + Q(a)
        out.append(r)
    return out


def same(a, b):
    return f"Eq(expand(({a}) - ({b})), 0)"


def br(c, x="x"):
    """The factor with the zero c."""
    return x if c == 0 else f"({lin(1, -Q(c), x)})"


def by(c):
    """'$(x - 2)$-т': the divisor with its Mongolian ending."""
    return f"${br(c)}$-{suffix(abs(int(c)), 'dat')}"


def xs(vs):
    return m(",\\ ".join(f"x = {v if isinstance(v, str) else rat(v)}" for v in vs))


def lst(vs):
    return ",\\ ".join(rat(v) for v in vs)


def ci(p, q, s):
    """p + s q i as printed, q > 0."""
    im = ("" if q == 1 else str(q)) + "i"
    return ("-" if s < 0 else "") + im if p == 0 else f"{p} {'-' if s < 0 else '+'} {im}"


def uni(t):
    return t.replace("^2", "²").replace("^3", "³").replace("-", "−")


def drawing(pts, objects, texts=(), height=170):
    """geo_fig with words written at chosen spots: texts = [(x, y, "x²"), …].
    A label is drawn a little way from its segment, away from the middle of all the points;
    each spot is corrected for that so the word lands where it was asked for."""
    pts = {k: (float(a), float(b)) for k, (a, b) in pts.items()}
    place = {i: (x, y, 0, -1) for i, (x, y, _) in enumerate(texts)}
    X, Y = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = min(320 / (max(X) - min(X) + 2.4), height / (max(Y) - min(Y) + 2.4))
    e = 0.06
    for _ in range(60):
        allp = list(pts.values()) + [q for a, b, h, _ in place.values() for q in ((a - e * (1 - h), b - e * h), (a + e * (1 - h), b + e * h))]
        cx, cy = sum(p[0] for p in allp) / len(allp), sum(p[1] for p in allp) / len(allp)
        new = {}
        for i, (x, y, t) in enumerate(texts):
            dy, dx = 13 / k, (7 + 3.2 * len(t)) / k
            for a, b, h, ok in ((x, y - dy, 0, y - dy > cy), (x, y + dy, 0, y + dy < cy), (x - dx, y, 1, x - dx > cx), (x + dx, y, 1, x + dx < cx)):
                if ok:
                    new[i] = (a, b, h, 0)
                    break
            else:
                raise AssertionError(("no room for", t, x, y, "middle", cx, cy))
        if new == place:
            break
        place = new
    P2, O = dict(pts), list(objects)
    for i, (a, b, h, _) in place.items():
        P2[f"t{i}"], P2[f"u{i}"] = (a - e * (1 - h), b - e * h), (a + e * (1 - h), b + e * h)
        O.append(seg(f"t{i}", f"u{i}", texts[i][2], bare=True))
    return geo_fig(P2, O, height=height)


def gr(cs, x=(-6, 6), y=(-6, 6), **kw):
    if "points" in kw:
        kw["points"] = [(float(a[0]), float(a[1]), *a[2:]) for a in kw["points"]]
    return plane(x=x, y=y, paths=curve(fv(cs), x, y, 160), **kw)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Зэрэг ба үзүүрийн төлөв", "Degree and end behavior"),
         ("Графикийн хоёр үзүүрийг тэргүүлэх гишүүн удирдана.", "The leading term controls both ends of the graph."),
         ("Олон гишүүнтийн зэрэг, тэргүүлэх гишүүн, үзүүрийн төлөв, эргэлтийн цэгийн тоог холбох.", "Connect the degree, the leading term, the ends and the turning points of a polynomial."),
         ("Үржихэд зэргүүд нэмэгдэнэ. Тэгш зэрэгт хоёр үзүүр нэг зүг, сондгой зэрэгт эсрэг зүг заана.", "Degrees add when you multiply. An even degree gives two ends the same way, an odd degree gives opposite ends."))


@A.kind("reverse", 1, [(3, 7, 1, 2), (4, 6, 2, 3), (2, 9, 3, 1)])
def _(d, s, i, j):
    g = s - d
    r = i * d + j * g
    pw = lambda f, k: f"{f}(x)" if k == 1 else f"({f}(x))^{k}"
    t = f"{pw('f', i)} \\cdot {pw('g', j)}"
    return P(f"$f(x)$ олон гишүүнтийн зэрэг ${d}$, $f(x) \\cdot g(x)$ үржвэрийн зэрэг ${s}$. ${t}$ олон гишүүнтийн зэргийг олоорой.", f"The polynomial $f(x)$ has degree ${d}$ and the product $f(x) \\cdot g(x)$ has degree ${s}$. Find the degree of ${t}$.",
             n(r), [(n(s), "power-ignored", ("Энэ нь $f(x) \\cdot g(x)$ үржвэрийн зэрэг. Хаалтны гадна байгаа зэргийг тооцоогүй байна.", "That is the degree of $f(x) \\cdot g(x)$. The power outside the bracket was not counted.")),
                    (n(g), "halfway", ("Энэ нь зөвхөн $g(x)$-ийн зэрэг.", "That is only the degree of $g(x)$.")),
                    (n(i * d * j * g), "exp-times", ("Үржихэд зэргүүд хоорондоо үржигддэггүй, нэмэгдэнэ.", "In a product degrees add. They are not multiplied.")), (n(r + 1), "arith")],
             (f"$g(x)$-ийн зэрэг ${s} - {d} = {g}$. Иймд зэрэг нь ${i} \\cdot {d} + {j} \\cdot {g} = {r}$.", f"The degree of $g(x)$ is ${s} - {d} = {g}$, so the degree is ${i} \\cdot {d} + {j} \\cdot {g} = {r}$."),
             ("Эхлээд $g(x)$-ийн зэргийг олоорой.", "First find the degree of $g(x)$."), [f"Eq(degree(x**{i*d}*x**{j*g}, x), {r})", f"Eq({d}+{g}, {s})"])


@A.kind("figure", 2, [(2, 3, -5), (4, 2, -15), (-3, 3, 8)])
def _(a, k, b):
    f = lambda t: a * t ** k + b * t ** (k - 1)
    v = [f(10), f(100), f(1000)]
    fits = []
    for q in range(1, 10):  # only one pair a, n fits the whole table
        b1, b2 = Q(v[0], 10 ** (q - 1)), Q(v[1], 100 ** (q - 1))
        aa = (b2 - b1) / 90
        if aa * 1000 ** q + (b1 - 10 * aa) * 1000 ** (q - 1) == v[2]:
            fits.append((q, aa))
    assert fits == [(k, a)], fits
    T = table(["$x$", "$10$", "$100$", "$1000$"], [["$f(x)$", *[m(big(t)) for t in v]]])
    lt = lambda c, e: pm([c] + [0] * e)
    z = f"{float(Q(v[2], 1000**k)):g}"
    return P(f"$f(x) = ax^n + bx^{{n-1}}$ олон гишүүнтийн утгуудыг хүснэгтэд өгчээ. Тэргүүлэх гишүүн $ax^n$-ийг олоорой.{T}", f"The table gives values of the polynomial $f(x) = ax^n + bx^{{n-1}}$. Find the leading term $ax^n$.{T}",
             lt(a, k), [(lt(a, k + 1), "power-off", (f"$x = 1000$ үед $x^{k+1}$ нь ${big(1000**(k+1))}$. Утгыг үүнтэй харьцуулаарай.", f"At $x = 1000$, $x^{k+1}$ is ${big(1000**(k+1))}$. Compare the value with it.")),
                        (lt(-a, k), "sign", ("Том $x$ дээрх утгуудын тэмдгийг хараарай.", "Look at the sign of the values at large $x$.")),
                        (lt(b, k - 1), "second-term", ("Энэ бол удаах гишүүн. Том $x$ дээр түүний нөлөө бага.", "That is the second term. At large $x$ it matters little."))],
             (f"$x$ нь $100$-аас $1000$ болоход утгын модуль ойролцоогоор ${10**k}$ дахин өссөн тул $n = {k}$. $\\frac{{f(1000)}}{{1000^{k}}} = {z}$ нь ${a}$ гэсэн бүхэл тоонд ойр. $f(x) = {pol([a, b] + [0]*(k-1))}$ бүх утгыг өгнө.",
              f"As $x$ goes from $100$ to $1000$ the absolute value grows about ${10**k}$ times, so $n = {k}$. $\\frac{{f(1000)}}{{1000^{k}}} = {z}$ is close to the integer ${a}$. $f(x) = {pol([a, b] + [0]*(k-1))}$ gives every value."),
             ("$x = 100$ ба $x = 1000$ үеийн утгыг харьцуулаарай. Утга ойролцоогоор хэд дахин өөрчлөгдөж байна вэ?", "Compare the values at $x = 100$ and $x = 1000$. About how many times larger is the second in size?"),
             [f"Eq({a}*{t}**{k} + ({b})*{t}**{k-1}, {f(t)})" for t in (10, 100, 1000)])


@A.kind("figure", 2, [([Q(1, 2), 0, Q(-7, 2), 1], 3, "+", ["x \\cdot f(x)", "-f(x)", "(f(x))^2", "f(x) + x^4"], [1, 0, 1, 1]),
                      ([Q(-1, 4), 0, 2, 0, 0], 4, "-", ["-f(x)", "x \\cdot f(x)", "f(-x)", "(f(x))^2"], [1, 0, 0, 1]),
                      ([Q(-1, 3), 0, 3, -1], 3, "-", ["x \\cdot f(x)", "f(-x)", "f(x) + x^2", "-x \\cdot f(x)"], [0, 0, 0, 1])])
def _(cs, d, s, L, up):
    r = sum(up)
    f = sy(cs)
    at = lambda e, t: "(" + e.replace("f(-x)", f.replace("x", "(-x)")).replace("f(x)", f).replace("\\cdot", "*").replace("^", "**").replace("x", f"({t})") + ")"
    chk = [f"{at(e, t)} > 0" for e, u in zip(L, up) if u for t in (1000, -1000)] + [f"Or({at(e, 1000)} < 0, {at(e, -1000)} < 0)" for e, u in zip(L, up) if not u]
    good = ",\\ ".join(e for e, u in zip(L, up) if u)
    no = ("Функц бүрийн зэрэг тэгш эсэхийг, тэргүүлэх коэффициент нь эерэг эсэхийг тус тусад нь шалгаарай.", "For each function check two things: is the degree even, and is the leading coefficient positive?")
    return P(f"Зурагт ${d}$-р зэргийн $y = f(x)$ олон гишүүнтийн график өгчээ. ${',\\ '.join(L)}$ гэсэн дөрвөн функцээс хэдийнх нь графикийн хоёр үзүүр хоёулаа дээш заах вэ?", f"The figure shows the graph of a polynomial $y = f(x)$ of degree ${d}$. Take the four functions ${',\\ '.join(L)}$. For how many of them do both ends of the graph point up?",
             n(r), [(n(v), "ends-miscounted", no) for v in range(5) if v != r],
             (f"Графикаас $f(x)$-ийн тэргүүлэх коэффициент {'эерэг' if s == '+' else 'сөрөг'}, зэрэг нь ${d}$. Хоёр үзүүр дээш заахын тулд зэрэг тэгш, тэргүүлэх коэффициент эерэг байна. Энэ нөхцөлийг хангах нь: ${good}$.",
              f"From the graph the leading coefficient of $f(x)$ is {'positive' if s == '+' else 'negative'}, and the degree is ${d}$. Both ends point up when the degree is even and the leading coefficient is positive. That holds for ${good}$."),
             ("Графикаас $f(x)$-ийн тэргүүлэх коэффициентийн тэмдгийг эхлээд тогтоогоорой.", "First read the sign of the leading coefficient of $f(x)$ from the graph."), chk, fig=gr(cs, (-4, 4), (-6, 6)))


@A.kind("reverse", 2, [("a^2 - 4", "a - 2", -2, 2), ("a^2 - 9", "a + 3", 3, -3), ("a^2 - 5a + 6", "a - 2", 3, 2)])
def _(p, q, r, bad):
    e = lambda t: t.replace("5a", "5*a").replace("^", "**")
    A_ = lambda v: f"$a = {v}$"
    prod = int(p.split()[-1])
    return P(f"$f(x) = ({p})x^4 + ({q})x^3 + 5x - 1$ олон гишүүнтийн зэрэг яг $3$. $a$-г олоорой.", f"The polynomial $f(x) = ({p})x^4 + ({q})x^3 + 5x - 1$ has degree exactly $3$. Find $a$.",
             A_(r), [(A_(bad), "both-vanish", (f"$a = {bad}$ үед $x^3$-ийн коэффициент бас $0$ болж, зэрэг $1$ болно.", f"At $a = {bad}$ the coefficient of $x^3$ is $0$ as well, and the degree is $1$.")),
                     (m(f"a = {min(r, bad)},\\ a = {max(r, bad)}"), "both-kept", ("Хоёр утгын нэгэнд нь $x^3$-ийн коэффициент бас тэг болно.", "For one of the two values the coefficient of $x^3$ is zero as well.")),
                     (A_(prod), "arith", (f"$a = {prod}$ үед $x^4$-ийн коэффициент тэг болохгүй.", f"At $a = {prod}$ the coefficient of $x^4$ is not zero."))],
             (f"${p} = 0$ үед $a = {r}$ эсвэл $a = {bad}$. $a = {bad}$ бол ${q} = 0$ болж $x^3$ гишүүн алга болно. Иймд $a = {r}$.", f"${p} = 0$ gives $a = {r}$ or $a = {bad}$. For $a = {bad}$ also ${q} = 0$ and the $x^3$ term disappears. So $a = {r}$."),
             ("$x^4$-ийн коэффициент тэг, $x^3$-ийн коэффициент тэг биш байх ёстой.", "The coefficient of $x^4$ must be zero and that of $x^3$ must not."), [f"Eq(({e(p)}).subs(a, {r}), 0)", f"Eq(({e(p)}).subs(a, {bad}), 0)", f"Ne(({e(q)}).subs(a, {r}), 0)", f"Eq(({e(q)}).subs(a, {bad}), 0)"])


@A.kind("explain", 3, [4, 5, 6])
def _(d):
    ok = list(range(d - 1, -1, -2))[::-1]
    even = d % 2 == 0
    row = lambda vs: m(lst(vs))
    return P(f"График өсөхөөс буурахад эсвэл буурахаас өсөхөд шилжих цэгийг эргэлтийн цэг гэнэ. ${d}$-р зэргийн олон гишүүнтийн график хэдэн эргэлтийн цэгтэй байж болох вэ? Бүх боломжит тоог өсөх дарааллаар бичээрэй.", f"A turning point is where a graph changes from rising to falling or from falling to rising. How many turning points can the graph of a polynomial of degree ${d}$ have? Write all the possible numbers in increasing order.",
             row(ok), [(n(d - 1), "max-only", (f"${d - 1}$ бол дээд хязгаар. Түүнээс цөөн ч байж болно.", f"${d - 1}$ is only the upper limit. There can be fewer.")),
                       (row(range(d)), "parity", ("Хоёр үзүүрийн чиглэлтэй тулгаарай. Эргэлт бүр чиглэлийг өөрчилдөг тул эдгээрийн зарим нь боломжгүй.", "Compare with the direction of the two ends. Each turn changes the direction, so some of these numbers cannot happen.")),
                       (row([v for v in range(d) if v not in ok]), "parity", ("Эргэлтийн цэгийн тоо ийм бол хоёр үзүүрийн чиглэл зэрэгтэй нь таарахгүй.", "With that many turns the two ends would not match the degree."))],
             ((f"Зэрэг тэгш тул хоёр үзүүр нэг зүг заана. Иймд эргэлтийн цэгийн тоо сондгой байна. Дээд хязгаар нь ${d - 1}$." if even else f"Зэрэг сондгой тул хоёр үзүүр эсрэг зүг заана. Иймд эргэлтийн цэгийн тоо тэгш байна. Дээд хязгаар нь ${d - 1}$."),
              (f"The degree is even, so both ends point the same way and the number of turns is odd. The upper limit is ${d - 1}$." if even else f"The degree is odd, so the ends point opposite ways and the number of turns is even. The upper limit is ${d - 1}$.")),
             ("Эргэлтийн цэг бүр дээр графикийн чиглэл өөрчлөгдөнө. Хоёр үзүүр нэг зүг заах уу, эсрэг үү?", "One turn changes the direction of the graph. Do the two ends point the same way or opposite ways?"), [f"Eq(Mod({v} - {d-1}, 2), 0)" for v in ok] + [f"Eq({len(ok)}, {(d + 1) // 2})"])


@A.kind("multi-step", 3, [(2, 3, 1), (-3, 4, 1), (5, 3, 2)])
def _(a, k, h):
    lt = lambda c, e: pm([c] + [0] * e)
    r = a * k * h
    top = pol([a] + [0] * k)
    return P(f"$f(x)$ олон гишүүнтийн тэргүүлэх гишүүн ${top}$. $f(x + {h}) - f(x)$ олон гишүүнтийн тэргүүлэх гишүүнийг олоорой.", f"The leading term of a polynomial $f(x)$ is ${top}$. Find the leading term of the polynomial $f(x + {h}) - f(x)$.",
             lt(r, k - 1), [(lt(a, k), "not-cancelled", (f"$x^{k}$ агуулсан гишүүд хасагдаж алга болно.", f"The terms with $x^{k}$ cancel in the subtraction.")),
                            (lt(a, k - 1), "binomial", (f"$(x + {h})^{k}$ хаалтыг нээхэд гарах $x^{k-1}$-тэй гишүүний коэффициент $1$ биш.", f"In $(x + {h})^{k}$ the coefficient of $x^{k-1}$ is not $1$.")),
                            (n(0), "all-cancelled", ("Зөвхөн хамгийн их зэрэгтэй гишүүд хасагдана. Дараагийн гишүүн үлдэнэ.", "Only the terms of the highest degree cancel. The next one stays."))],
             (f"${a}(x + {h})^{k} = {top} {'-' if r < 0 else '+'} {abs(r)}x^{k-1} + \\ldots$. ${top}$ хасагдана. $f$-ийн бусад гишүүний ялгаварт $x^{k-1}$ гарахгүй.", f"${a}(x + {h})^{k} = {top} {'-' if r < 0 else '+'} {abs(r)}x^{k-1} + \\ldots$. The term ${top}$ cancels, and the other terms of $f$ give no $x^{k-1}$ in the difference."),
             (f"$(x + {h})^{k}$ хаалтыг нээхэд гарах эхний хоёр гишүүнийг олоорой.", f"Find the first two terms of $(x + {h})^{k}$ after expanding."), [f"Eq(LT(expand(({a})*((x+{h})**{k} - x**{k}) + 7*((x+{h})**{k-1} - x**{k-1})), x), ({r})*x**{k-1})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Урт хуваалт ба Горнерийн схем", "Long division and Horner's scheme"),
         ("Хуваагдагч нь хуваагч ба ногдворын үржвэр дээр үлдэгдлийг нэмсэнтэй тэнцүү. Байхгүй зэрэгт $0$ бичнэ.", "The dividend equals the divisor times the quotient, plus the remainder. A missing power gets a $0$."),
         ("Олон гишүүнтийг хоёр гишүүнт ба квадрат олон гишүүнтэд хуваах, хуваалтын тэнцэтгэлээс дутуу хэсгийг олох.", "Divide polynomials by a binomial or a quadratic, and find the missing part of a division."),
         ("Горнерийн схем: эхний коэффициентийг буулгаад, $c$-ээр үржүүлж, дараагийн коэффициент дээр нэмнэ.", "Horner's scheme (synthetic division): bring down the first coefficient, multiply by $c$, add to the next coefficient."))


@B.kind("stripped-drill", 1, [("x^4 - 3x^2 + 5", [1, 0, -3, 0, 5], -2), ("2x^3 - x^2 + 7", [2, -1, 0, 7], 3), ("6x - x^4 - 4", [-1, 0, 0, 6, -4], 1)])
def _(t, cs, c):
    d = len(cs) - 1
    order = t.startswith("6x")
    row = lambda vs: m(lst(vs))
    return P(f"${t}$ олон гишүүнтийг {by(c)} Горнерийн схемээр хуваана. Схемийн дээд мөрөнд бичих коэффициентүүдийг дарааллаар нь бичээрэй. Хуваалтыг хийх шаардлагагүй.", f"The polynomial ${t}$ is to be divided by ${br(c)}$ with Horner's scheme (synthetic division). Write the coefficients of the top line in order. Do not divide.",
             row(cs), [(row([v for v in cs if v]), "zero-skipped", ("Байхгүй зэргийн оронд $0$ бичих ёстой.", "A missing power needs a $0$ in its place.")),
                       (row([abs(v) for v in cs]), "sign", ("Коэффициентийг тэмдэгтэй нь хамт бичнэ.", "A coefficient is written together with its sign.")),
                       (row([d - i for i, v in enumerate(cs) if v]), "exponents", ("Энэ нь илтгэгчүүд. Схемд коэффициентүүдийг бичнэ.", "Those are the exponents. The scheme uses the coefficients."))],
             (("Гишүүдийг илтгэгч нь буурах дарааллаар бичнэ. " if order else "") + f"Илтгэгч {W(d, 'abl')} $0$ хүртэл бүгд ээлжээрээ орно: ${lst(cs)}$.",
              ("Put the terms in order of falling powers. " if order else "") + f"Every power from ${d}$ down to $0$ has its place: ${lst(cs)}$."),
             ("Байхгүй зэрэг бий юу? Илтгэгчийг нэг нэгээр нь бууруулж тоолоорой.", "Is any power missing? Count the exponents down one by one."), [same(sy(cs), t.replace("^", "**").replace("3x", "3*x").replace("2x", "2*x").replace("6x", "6*x"))])


@B.kind("reverse", 2, [([2, -3, -1, 5], 2), ([1, 4, -2, 3], -3), ([3, -10, -5, -6], 4)])
def _(cs, c):
    h = horner(cs, c)
    T = lambda a, b: table([a, n(cs[0]), n(cs[1]), "?", n(cs[3])], [[b, *map(n, h)]])
    r = cs[2]
    c1 = f"{'' if cs[0] == 1 else cs[0]}c {sg(cs[1])} = {rat(h[1])}"
    return P(f"Гуравдугаар зэргийн олон гишүүнтийг $x - c$-д Горнерийн схемээр хуваажээ. Дээд мөрөнд хуваагдагчийн коэффициентүүд, доод мөрөнд ногдворын коэффициентүүд ба үлдэгдэл бий.{T('Дээд', 'Доод')}«?» тэмдгийн оронд байх тоог олоорой.", f"A polynomial of degree three was divided by $x - c$ with Horner's scheme. The top line holds its coefficients, the bottom line the coefficients of the quotient and then the remainder.{T('Top', 'Bottom')}Find the number in place of “?”.",
             n(r), [(n(h[2]), "bottom-copied", ("Энэ нь доод мөрний тоо. Дээд тоо дээр үржвэр нэмэгдэж доод тоо гардаг.", "That is the number in the bottom line. It is the top number plus a product.")),
                    (n(h[2] + c * h[1]), "added-back", ("Дээд тоог буцааж олохдоо үржвэрийг хасна.", "To go back to the top number, subtract the product.")),
                    (n(h[2] - h[1]), "c-forgotten", ("Доод мөрний өмнөх тоог $c$-ээр үржүүлэхээ мартжээ.", "The number before it in the bottom line was not multiplied by $c$.")),
                    (n(c), "c-given", ("Энэ нь $c$. Одоо түүгээр дутуу коэффициентийг олоорой.", "That is $c$. Now use it to find the missing coefficient."))],
             (f"${c1}$ тул $c = {c}$. Дутуу тоо дээр ${par(c)} \\cdot {par(h[1])} = {rat(c*h[1])}$-ийг нэмэхэд ${rat(h[2])}$ гарах ёстой. Иймд дутуу тоо ${rat(h[2])} {sg(-c*h[1])} = {rat(r)}$.".replace(f"= {rat(c*h[1])}$-ийг", f"= {rat(c*h[1])}$ үржвэрийг"), f"${c1}$, so $c = {c}$. The missing number plus ${par(c)} \\cdot {par(h[1])} = {rat(c*h[1])}$ must give ${rat(h[2])}$. So the missing number is ${rat(h[2])} {sg(-c*h[1])} = {rat(r)}$."),
             ("Эхлээд хоёр дахь коэффициентийн баганаас $c$-г олоорой.", "First find $c$ from the column of the second coefficient."), [f"Eq({cs[0]}*({c}) + ({cs[1]}), {h[1]})", f"Eq({r} + ({c})*({h[1]}), {h[2]})", f"Eq({cs[3]} + ({c})*({h[2]}), {h[3]})"])


@B.kind("direct", 2, [([1, 0, 1], [2, -3], [1, 4]), ([1, -2, 3], [1, 4], [5, -2]), ([1, 1, -1], [3, -2], [-4, 5])])
def _(d, q, r):
    p = add(mul(d, q), r)
    Z = lambda a, b: m(f"q(x) = {pol(a)},\\ r(x) = {pol(b)}")
    s1 = trim(add(p, mul([q[0], 0], d), -1))
    k = "" if q[0] == 1 else q[0]
    w = f"{pol(p)} - {k}x({pol(d)}) = {pol(s1)}", f"{pol(s1)} {'-' if q[1] > 0 else '+'} {abs(q[1])}({pol(d)}) = {pol(r)}"
    return P(f"${pol(p)}$ олон гишүүнтийг ${pol(d)}$ олон гишүүнтэд урт хуваалтаар хуваагаарай. $q(x)$ ногдвор ба $r(x)$ үлдэгдлийг бичээрэй.", f"Use long division to divide ${pol(p)}$ by ${pol(d)}$. Write the quotient $q(x)$ and the remainder $r(x)$.",
             Z(q, r), [(Z(q, [-t for t in r]), "sign", ("Үлдэгдлийн тэмдэг эсрэг байна. Хуваагч ба ногдворын үржвэр дээр үлдэгдлийг нэмж шалгаарай.", "The remainder has the wrong sign. Multiply back and add the remainder to check.")),
                       (Z([q[0], -q[1]], r), "sign", ("Ногдворын хоёр дахь гишүүний тэмдгийг шалгаарай.", "Check the sign of the second term of the quotient.")),
                       (Z([q[0], 0], s1), "stopped", ("Хуваалт дуусаагүй. Үлдэгдлийн зэрэг хуваагчийнхаас бага болтол үргэлжлүүлнэ.", "The division is not finished. Go on until the degree of the remainder is below that of the divisor."))],
             (f"${w[0]}$. Дараа нь ${w[1]}$. Иймд $q(x) = {pol(q)}$, $r(x) = {pol(r)}$.", f"${w[0]}$. Then ${w[1]}$. So $q(x) = {pol(q)}$ and $r(x) = {pol(r)}$."),
             ("Тэргүүлэх гишүүдийг хуваагаад, гарсан гишүүнээр хуваагчийг үржүүлж хасаарай.", "Divide the leading terms, multiply the divisor by the result and subtract."), [same(sy(p), f"{sy(d)}*{sy(q)} + {sy(r)}")])


@B.kind("find-the-mistake", 2, [([1, 2, -5, 1], 3, ("Бат", "Bat")), ([2, 1, -4, 3], 1, ("Сувд", "Suvd")), ([1, -1, -6, 5], 2, ("Тэмүүлэн", "Temuulen"))])
def _(cs, c, nm):
    h = horner(cs, c)
    q = h[:3]
    two = lambda u, v: pol([u, v, 0, 0])
    w = cs[1] - cs[0] * c
    bad = [cs[0], w, cs[2] + c * w]
    a, b = two(cs[0], cs[1]), two(cs[0], -cs[0] * c)
    wrong = f"({a}) - ({b}) = {pol([w, 0, 0])}"
    return P(f"{nm[0]} ${pol(cs)}$ олон гишүүнтийг {by(c)} урт хуваалтаар хуваахдаа эхний хасалтыг ${wrong}$ гэж хийжээ. Алдааг засаж, зөв ногдворыг олоорой.", f"{nm[1]} used long division to divide ${pol(cs)}$ by ${br(c)}$ and wrote the first subtraction as ${wrong}$. Correct the mistake and find the right quotient.",
             pm(q), [(pm(bad), "mistake-kept", ("Энэ нь алдаатай алхмаас цааш үргэлжлүүлсэн хариу. Хаалтын өмнө хасах тэмдэг байгаа тул доторх хоёр дахь гишүүний тэмдэг өөрчлөгдөнө.", "That goes on from the wrong step. There is a minus in front of the bracket, so its second term changes sign.")),
                     (pm(horner(cs, -c)[:3]), "root-sign", (f"Горнерийн схемд $c = {-c}$ авчээ. {by(c)} хуваахад $c = {c}$ байна.", f"This uses $c = {-c}$ in Horner's scheme. For the divisor ${br(c)}$ it is $c = {c}$.")),
                     (pm([q[0], q[1], -q[2]]), "sign", ("Ногдворын сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant term of the quotient."))],
             (f"$({a}) - ({b}) = {pol([h[1], 0, 0])}$. Цааш хуваахад ногдвор ${pol(q)}$, үлдэгдэл ${rat(h[3])}$.", f"$({a}) - ({b}) = {pol([h[1], 0, 0])}$. Going on, the quotient is ${pol(q)}$ and the remainder is ${rat(h[3])}$."),
             ("Хоёр дахь хаалтыг нээхэд гишүүдийн тэмдэг хэрхэн өөрчлөгдөх вэ?", "How do the signs change when the second bracket is opened?"), [same(sy(cs), f"(x-({c}))*{sy(q)} + ({h[3]})"), f"Ne({w}, {h[1]})"])


@B.kind("figure", 2, [(2, [1, 3, 1]), (1, [2, 1, 3]), (3, [1, -1, 4])])
def _(k, q):
    p = mul([1, k], q)
    per = [2 * q[0], 2 * q[1] + 2, 2 * q[2] + 2 * k]
    pts = {"a": (0, 0), "b": (7, 0), "c": (7, 3), "d": (0, 3), **{f"w{i}": (7 * (i % 2), 3) for i in range(4)}}  # w: hidden, they give the label a side
    fig = drawing(pts, [seg("a", "b"), seg("b", "c"), seg("c", "d"), seg("d", "a", uni(lin(1, k)))], [(3.5, 1.5, uni(pol(p)))], 150)
    w = f"({pol(p)}) : ({lin(1, k)}) = {pol(q)}", f"2({lin(1, k)} + {pol(q)}) = {pol(per)}"
    return P("Зурагт тэгш өнцөгтийн талбай ба нэг талыг өгчээ. Энд $x > 0$. Тэгш өнцөгтийн периметрийг $x$-ээр илэрхийлж, стандарт хэлбэрээр бичээрэй.", "The figure gives the area of a rectangle and one of its sides. Here $x > 0$. Write the perimeter in terms of $x$, in standard form.",
             pm(per), [(pm(q), "halfway", ("Энэ нь нөгөө тал. Бодлого периметрийг асуусан.", "That is the other side. The question asks for the perimeter.")),
                       (pm([Q(t, 2) for t in per]), "half-perimeter", ("Хоёр талын нийлбэрийг $2$-оор үржүүлэхээ мартжээ.", "The sum of the two sides was not doubled.")),
                       (pm([2 * q[0], 2 * q[1] + 1, 2 * q[2] + k]), "one-side", ("Өгсөн талыг зөвхөн нэг удаа тоолжээ.", "The given side was counted only once."))],
             (f"Нөгөө тал: ${w[0]}$. Периметр ${w[1]}$.", f"The other side is ${w[0]}$. The perimeter is ${w[1]}$."),
             ("Нөгөө талыг олохын тулд талбайг өгсөн талд хуваагаарай.", "Divide the area by the given side to get the other one."), [same(sy(p), f"(x+{k})*{sy(q)}"), same(sy(per), f"2*((x+{k})+{sy(q)})")], fig=fig)


@B.kind("reverse", 3, [([1, -2, 3], [1, 4], [2, -1]), ([1, 0, 3], [2, -1], [1, 5]), ([1, 1, -4], [1, -3], [-3, 2])])
def _(d, q, r):
    p = add(mul(d, q), r)
    Z = lambda a: m(f"D(x) = {pol(a)}")
    k = Q(r[0], q[0])
    w = f"P(x) - ({pol(r)}) = {pol(mul(d, q))}"
    return P(f"$P(x) = {pol(p)}$ олон гишүүнтийг $D(x)$ олон гишүүнтэд хуваахад ногдвор ${pol(q)}$, үлдэгдэл ${pol(r)}$ гарчээ. $D(x)$-ийг олоорой.", f"Dividing $P(x) = {pol(p)}$ by a polynomial $D(x)$ gave the quotient ${pol(q)}$ and the remainder ${pol(r)}$. Find $D(x)$.",
             Z(d), [(Z(add(d, [k])), "remainder-kept", ("$P(x)$-ээс үлдэгдлийг хасалгүй ногдворт хуваажээ.", "$P(x)$ was divided by the quotient before the remainder was taken away.")),
                    (Z(add(d, [2 * k])), "remainder-added", ("Үлдэгдлийг $P(x)$-ээс хасах ёстой. Энд нэмжээ.", "The remainder must be subtracted from $P(x)$. Here it was added.")),
                    (Z([d[0], d[1], -d[2]]), "sign", ("$D(x)$-ийн сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant term of $D(x)$."))],
             (f"${w}$. Үүнийг ${pol(q)}$ олон гишүүнтэд хуваахад $D(x) = {pol(d)}$.", f"${w}$. Dividing this by ${pol(q)}$ gives $D(x) = {pol(d)}$."),
             ("Хуваагдагч нь хуваагч ба ногдворын үржвэр дээр үлдэгдлийг нэмсэнтэй тэнцүү. Эндээс хуваагчийг илэрхийлээрэй.", "The dividend equals the divisor times the quotient plus the remainder. Solve this for the divisor."), [same(sy(p), f"{sy(d)}*{sy(q)} + {sy(r)}")])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Безугийн теорем ба түүний мөрдлөгөө", "The remainder and factor theorems"),
         ("$f(x)$-ийг $x - c$-д хуваахад гарах үлдэгдэл $f(c)$. Үлдэгдэл $0$ бол $x - c$ нь үржигдэхүүн.", "The remainder of $f(x)$ divided by $x - c$ is $f(c)$. If it is $0$, then $x - c$ is a factor."),
         ("Хуваалт хийлгүйгээр үлдэгдлийг олох, үлдэгдлээс олон гишүүнтийн тухай мэдээлэл гаргах.", "Find a remainder without dividing, and use a remainder to learn about the polynomial."),
         ("Үлдэгдлийн тухай асуултыг $f(c)$ утгын тухай асуулт болгож бичнэ.", "Turn a question about a remainder into one about the value $f(c)$."))


@C.kind("figure", 1, [([-3, -1, 0, 2, 4], [0, 5, -3, 0, 7]), ([-4, -2, 1, 3, 5], [6, 0, -2, 4, 0]), ([-5, -1, 0, 1, 6], [0, 4, 6, 0, 3])])
def _(X, V):
    z = [a for a, v in zip(X, V) if v == 0]
    fa = lambda L: m(",\\ ".join(lin(1, -t) for t in L))
    T = table(["$x$", *map(n, X)], [["$f(x)$", *map(n, V)]])
    miss = ("Утга нь $0$ байх өөр нэг $x$ хүснэгтэд бий.", "There is one more $x$ in the table where the value is $0$.")
    return P(f"$f(x)$ олон гишүүнтийн зарим утгыг хүснэгтэд өгчээ.{T}Хүснэгтээс $x - c$ хэлбэртэй хоёр үржигдэхүүнийг нь олж болно. Хоёуланг нь бичээрэй.", f"The table gives some values of a polynomial $f(x)$.{T}It shows two factors of the form $x - c$. Write them both.",
             fa(z), [(fa([-t for t in z]), "root-sign", ("Тэмдгийг сольжээ. $x - c$ үржигдэхүүн $x = c$ үед тэг болно.", "The signs are changed. The factor $x - c$ is zero at $x = c$.")), (fa(z[:1]), "missed", miss), (fa(z[1:]), "missed", miss)],
             (f"$f({z[0]}) = 0$ ба $f({z[1]}) = 0$ тул ${lin(1, -z[0])}$ ба ${lin(1, -z[1])}$ нь үржигдэхүүн.", f"$f({z[0]}) = 0$ and $f({z[1]}) = 0$, so ${lin(1, -z[0])}$ and ${lin(1, -z[1])}$ are factors."),
             ("$x - c$ нь үржигдэхүүн байхын тулд $f(c)$ хэд байх ёстой вэ?", "What must $f(c)$ be for $x - c$ to be a factor?"), [f"Eq((x - ({t})).subs(x, {t}), 0)" for t in z] + [f"Eq({V.count(0)}, 2)"])


@C.kind("reverse", 2, [([1, -2, 4, -1], -1), ([2, 0, -5, 4], 2), ([1, 0, -3, 1, 0], -2)])
def _(cs, c):
    v, o = ev(cs, c), ev(cs, -c)
    return P(f"$f(x) = {pol(cs)}$ олон гишүүнт дээр ямар тоо нэмбэл {by(c)} үлдэгдэлгүй хуваагдах вэ?", f"What number must be added to $f(x) = {pol(cs)}$ so that the result is divisible by ${br(c)}$ with no remainder?",
             n(-v), [(n(v), "sign", ("Энэ нь үлдэгдэл өөрөө. Түүнийг арилгах тоог нэмнэ.", "That is the remainder itself. Add the number that cancels it.")),
                     (n(-o), "wrong-c", (f"$x = {-c}$ орлуулжээ. ${br(c)}$ нь $x = {c}$ үед тэг болно.", f"This comes from $x = {-c}$. The divisor ${br(c)}$ is zero at $x = {c}$.")),
                     (n(-cs[-1]), "constant-only", ("Энэ тоог нэмбэл сул гишүүн тэг болно. Энэ нь $x$-д хуваагдах нөхцөл.", "Adding this makes the constant term zero. That is the condition for divisibility by $x$.")), (n(o), "wrong-c", (f"Хуваагч ${br(c)}$ ямар $x$-д тэг болохыг шалгаарай.", f"Check which $x$ makes the divisor ${br(c)}$ zero."))],
             (f"Үлдэгдэл $f({c}) = {rat(v)}$. Нийлбэрийн үлдэгдэл $0$ байхын тулд ${rat(-v)}$ нэмнэ.", f"The remainder is $f({c}) = {rat(v)}$. To make it $0$, add ${rat(-v)}$."),
             ("Эхлээд үлдэгдлийг Безугийн теоремоор олоорой.", "First find the remainder with the remainder theorem."), [f"Eq({sy(cs)}.subs(x, {c}) + ({-v}), 0)"])


@C.kind("multi-step", 2, [(4, 3, -2, 5), (-1, 5, 4, -3), (2, -3, -6, 1)])
def _(c, p, q, k):
    r = p * q + k * c
    kx = lin(k, 0)
    t = f"f(x) \\cdot g(x) {'-' if k < 0 else '+'} {lin(abs(k), 0)}"
    w = f"{par(p)} \\cdot {par(q)} {'-' if k < 0 else '+'} {abs(k)} \\cdot {par(c)} = {r}" if abs(k) != 1 else f"{par(p)} \\cdot {par(q)} {sg(k*c)} = {r}"
    return P(f"$f(x)$ ба $g(x)$ олон гишүүнтийг {by(c)} хуваахад харгалзан ${p}$ ба ${q}$ үлдэгдэл гарна. ${t}$ олон гишүүнтийг {by(c)} хуваахад гарах үлдэгдлийг олоорой.", f"On division by ${br(c)}$ the polynomial $f(x)$ leaves the remainder ${p}$ and the polynomial $g(x)$ leaves ${q}$. Find the remainder when ${t}$ is divided by ${br(c)}$.",
             n(r), [(n(p * q), "term-forgotten", (f"${kx}$ гишүүн бас үлдэгдэлд нөлөөлнө.", f"The term ${kx}$ also adds to the remainder.")),
                    (n(p + q + k * c), "added", ("$f$ ба $g$-ийн үлдэгдлийг нэмжээ. Олон гишүүнтүүд үржигдэж байгаа тул утгууд нь ч үржигдэнэ.", "The remainders of $f$ and $g$ were added. The polynomials are multiplied, so their values are multiplied too.")),
                    (n(p * q - k * c), "sign", (f"${kx}$ гишүүнд $x = {c}$ орлуулахдаа тэмдгээ шалгаарай.", f"Check the sign when you put $x = {c}$ into ${kx}$."))],
             (f"$f({c}) = {p}$, $g({c}) = {q}$. Үлдэгдэл ${w}$.", f"$f({c}) = {p}$ and $g({c}) = {q}$. The remainder is ${w}$."),
             (f"Бүх илэрхийлэлд $x = {c}$ гэж орлуулаарай.", f"Put $x = {c}$ into the whole expression."), [f"Eq((f*g + ({k})*x).subs([(f, {p}), (g, {q}), (x, {c})]), {r})"])


@C.kind("multi-step", 2, [(3, 7, 1), (2, -5, 4), (4, 6, -10)])
def _(c, r, k):
    a = -c * r + k
    return P(f"$f(x)$ олон гишүүнт $x$-ийн зөвхөн тэгш зэрэг ба сул гишүүн агуулна. $f(x)$-ийг {by(c)} хуваахад ${r}$ үлдэнэ. $x \\cdot f(x) {sg(k)}$ олон гишүүнтийг {by(-c)} хуваахад гарах үлдэгдлийг олоорой.", f"The polynomial $f(x)$ contains only even powers of $x$ and a constant term. When $f(x)$ is divided by ${br(c)}$ the remainder is ${r}$. Find the remainder when $x \\cdot f(x) {sg(k)}$ is divided by ${br(-c)}$.",
             n(a), [(n(c * r + k), "sign", (f"$x = {-c}$ үед $x$ үржигдэхүүн нь сөрөг.", f"At $x = {-c}$ the factor $x$ is negative.")),
                    (n(-c * r), "constant-forgotten", ("Сүүлийн тогтмол гишүүнийг мартжээ.", "The constant at the end was forgotten.")),
                    (n(r + k), "factor-forgotten", ("$f(x)$-ийн өмнөх $x$ үржигдэхүүний утгыг тооцоогүй байна.", "The value of the factor $x$ in front of $f(x)$ was not used."))],
             (f"Тэгш зэргүүд $x$-ийн тэмдгээс хамаарахгүй тул $f({-c}) = f({c}) = {r}$. Үлдэгдэл ${-c} \\cdot {par(r)} {sg(k)} = {a}$.", f"Even powers do not depend on the sign of $x$, so $f({-c}) = f({c}) = {r}$. The remainder is ${-c} \\cdot {par(r)} {sg(k)} = {a}$."),
             (f"$f({-c})$ ба $f({c})$ хоёрыг харьцуулаарай.", f"Compare $f({-c})$ and $f({c})$."), [f"Eq((x*f + ({k})).subs([(x, {-c}), (f, {r})]), {a})", f"Eq(({-c})**2, {c}**2)"])


@C.kind("reverse", 3, [(-4, 12), (5, 10), (-2, -8)])
def _(p, q):
    a = Q(q, p)
    f = f"x^3 + ax^2 {sg(p)}x {sg(q)}"
    w = f"f(-a) = -a^3 + a^3 {sg(-p)}a {sg(q)} = {rat(-p)}a {sg(q)}"
    A_ = lambda v: f"$a = {rat(v)}$"
    return P(f"$f(x) = {f}$ олон гишүүнт $(x + a)$-д үлдэгдэлгүй хуваагдана. $a$-г олоорой.", f"The polynomial $f(x) = {f}$ is divisible by $(x + a)$. Find $a$.",
             A_(a), [(A_(-a), "sign", (f"$x + a$ нь $x = -a$ үед тэг болно. Тэгэхэд ${p}x$ гишүүн ${-p}a$ болно.", f"$x + a$ is zero at $x = -a$. There the term ${p}x$ becomes ${-p}a$.")),
                     (A_(q), "constant-taken", ("Сул гишүүнийг авчээ. Орлуулсны дараа гарсан тэгшитгэлийг $a$-гийн хувьд бодоорой.", "That is the constant term. Solve the equation you get after substituting for $a$.")),
                     (A_(q + p), "arith", ("Сүүлийн алхамд коэффициентэд хуваана, нэмэхгүй.", "The last step is a division by the coefficient, not an addition."))],
             (f"${w}$. Үүнийг $0$-тэй тэнцүүлбэл $a = {rat(a)}$.", f"${w}$. Setting this equal to $0$ gives $a = {rat(a)}$."),
             ("$f(-a)$-г бичээд, эхний хоёр гишүүн юу болохыг хараарай.", "Write $f(-a)$ and look at what happens to the first two terms."), [f"Eq((x**3 + a*x**2 + ({p})*x + ({q})).subs(x, -a).subs(a, {S(a)}), 0)", f"Eq({p}*({S(a)}), {q})"])


@C.kind("figure", 3, [([-1, 1, 3], 1, 2, 5), ([-2, 0, 2], -1, -1, 4), ([-3, 0, 2], Q(1, 2), 1, 4)])
def _(z, k, h, t):
    cs = add(mul([k], *[[1, -r] for r in z]), [h])
    v = ev(cs, t)
    g, neg = Q(1), Q(1)
    for r in z:
        g *= t - r
        neg *= t + r
    ks = "" if k == 1 else "-" if k == -1 else rat(k)
    fc = "".join(br(r) for r in sorted(z, key=lambda r: r != 0))
    w = f"f(x) = {ks}{fc} {sg(h)}", f"f({t}) = {rat(k * g)} {sg(h)} = {rat(v)}"
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн график ба $y = {h}$ шулууны гурван огтлолцлын цэгийг тэмдэглэжээ. $f(x)$-ийн тэргүүлэх коэффициент ${rat(k)}$. $f({t})$ утгыг олоорой.", f"The figure shows the graph of a cubic polynomial $y = f(x)$ and the line $y = {h}$, with their three common points marked. The leading coefficient of $f(x)$ is ${rat(k)}$. Find $f({t})$.",
             n(v), [(n(v - h), "line-forgotten", (f"Олон гишүүнтийн зөвхөн үржигдэхүүнүүдийн үржвэрийг олжээ. Шулууны ${h}$ утгыг нэмэх үлдсэн.", f"That is only the product of the factors. The value ${h}$ of the line still has to be added.")),
                    (n(g + h), "lead") if k != 1 else (n(neg + h), "root-sign"),
                    (n(v - 2 * h), "sign", ("Шулууны утгыг эсрэг тэмдэгтэй нэмжээ.", "The value of the line was added with the wrong sign."))],
             (f"$f(x) {sg(-h)}$ олон гишүүнт огтлолцлын цэгүүдийн $x$ координат дээр тэг болно. Иймд ${w[0]}$ ба ${w[1]}$.", f"The polynomial $f(x) {sg(-h)}$ is zero at the $x$ of each common point. So ${w[0]}$ and ${w[1]}$."),
             (f"$f(x) {sg(-h)}$ олон гишүүнтийн язгуурууд ямар тоонууд вэ?", f"What are the zeros of the polynomial $f(x) {sg(-h)}$?"), [f"Eq({S(k)}*({t}-({z[0]}))*({t}-({z[1]}))*({t}-({z[2]})) + ({h}), {S(v)})", *[f"Eq({sy(cs)}.subs(x, {r}), {h})" for r in z]],
             fig=gr(cs, lines=[(0, h)], points=[(r, h) for r in z]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Их зэргийн олон гишүүнтийг задлах", "Factoring higher degrees"),
         ("Үржигдэхүүн бүрийг цааш задрахгүй болтол нь задална. Коэффициентүүд бүхэл тоо байна.", "Factor until no factor can be split further. The coefficients stay integers."),
         ("Бүхэл язгуур хайх, бүлэглэх, $u = x^2$ орлуулга, кубийн томьёогоор задлах.", "Factor with integer roots, grouping, the substitution $u = x^2$ and the formulas for cubes."),
         ("$a^3 - b^3 = (a - b)(a^2 + ab + b^2)$, $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$.",) * 2)


@D.kind("stripped-drill", 1, [("x^3 - 5x^2 + 2x + 12", 12), ("x^4 + x^2 - 3x - 16", 16), ("x^3 + 7x - 15", 15)])
def _(t, c):
    dv = [d for d in range(1, c + 1) if c % d == 0]
    r = 2 * len(dv)
    L = ",\\ ".join(f"\\pm {d}" for d in dv)
    return P(f"$f(x) = {t}$ олон гишүүнтийн бүхэл язгуурыг хайж байна. Язгуур байж болох хэдэн бүхэл тоог шалгах хэрэгтэй вэ? Язгуурыг олох шаардлагагүй.", f"You are looking for integer zeros of $f(x) = {t}$. How many integers are possible zeros and have to be tested? Do not find the zeros.",
             n(r), [(n(len(dv)), "positive-only", ("Зөвхөн эерэг хуваагчдыг тоолжээ. Сөрөг тоо ч язгуур байж болно.", "Only the positive divisors were counted. A negative number can be a zero too.")),
                    (n(r - 2), "one-forgotten", ("Нэг хуваагчийг хоёр тэмдэгтэй нь орхижээ. $1$ ба сул гишүүний тоо өөрөө бас хуваагч.", "One divisor is missing with both of its signs. $1$ and the number itself are divisors too.")), (n(r - 4), "one-forgotten", ("$1$ ба сул гишүүний тоо өөрөө бас хуваагч. Тэдгээрийг хоёр тэмдэгтэй нь шалгана.", "$1$ and the number itself are divisors as well. They are tested with both signs.")), (n(r + 2), "arith", (f"Тоолсон тоонуудын зарим нь {W(c, 'gen')} хуваагч биш.", f"Some of the numbers you counted do not divide ${c}$."))],
             (f"Бүхэл язгуур нь сул гишүүний хуваагч байна: ${L}$. Нийт ${r}$ тоо.", f"An integer zero divides the constant term: ${L}$. That is ${r}$ numbers."),
             (f"{W(c, 'gen')} бүх хуваагчийг жагсаагаарай.", f"List all the divisors of ${c}$."), [f"Eq(2*divisor_count({c}), {r})"])


@D.kind("direct", 2, [(1, 3, 2), (1, -5, 3), (2, 1, 4)])
def _(a, r, s):
    p = mul([a, -r], [1, 0, -s * s])
    f1 = f"({lin(a, -r)})"
    return P(f"${pol(p)}$ олон гишүүнтийг бүлэглэх аргаар шугаман үржигдэхүүнүүд болгон бүрэн задлаарай.", f"Factor ${pol(p)}$ completely into linear factors by grouping.",
             m(f"{f1}(x - {s})(x + {s})"), [(m(f"{f1}(x - {s})^2"), "square-difference", (f"$x^2 - {s*s}$ нь $(x - {s})^2$ биш. Энэ бол квадратуудын ялгавар.", f"$x^2 - {s*s}$ is not $(x - {s})^2$. It is a difference of squares.")),
                                            (m(f"({lin(a, r)})(x - {s})(x + {s})"), "sign", ("Бүлэг бүрээс гарах ижил хаалтан доторх тэмдгийг шалгаарай.", "Check the sign inside the bracket that both groups share.")),
                                            (m(f"{f1}(x^2 + {s*s})"), "sign", ("Хоёр дахь бүлгээс хасах тэмдгийг хаалтын өмнө гаргахаа мартжээ.", "The minus sign was not taken out of the second group."))],
             (f"${pol(p)} = x^2{f1} - {s*s}{f1} = {f1}(x^2 - {s*s}) = {f1}(x - {s})(x + {s})$.",) * 2,
             ("Эхний хоёр, сүүлийн хоёр гишүүнийг бүлэглээд ижил хаалт гаргаарай.", "Group the first two and the last two terms and look for a common bracket."), [same(sy(p), f"({a}*x-({r}))*(x-{s})*(x+{s})")])


@D.kind("direct", 2, [(2, 3, -1, ""), (1, 4, 1, ""), (3, 2, 1, "y")])
def _(a, b, s, v):
    X, Y = lin(a, 0), f"{b}{v}"
    A2, AB, B2, AB2 = pol([a * a, 0, 0]), f"{a*b}x{v}", f"{b*b}" + (f"{v}^2" if v else ""), f"{2*a*b}x{v}"
    A3, B3 = pol([a ** 3, 0, 0, 0]), f"{b**3}" + (f"{v}^3" if v else "")
    o, u = ("+", "-") if s > 0 else ("-", "+")
    t, first, V = f"{A3} {o} {B3}", f"({X} {o} {Y})", v or "1"
    c1 = f"{A3} = ({X})^3" if a > 1 else None
    c2 = f"{B3} = ({Y})^3" if v else f"{B3} = {b}^3"
    return P(f"${t}$ илэрхийллийг кубийн томьёогоор үржигдэхүүн болгон задлаарай.", f"Factor ${t}$ with the formula for a sum or difference of cubes.",
             m(f"{first}({A2} {u} {AB} + {B2})"), [(m(f"{first}({A2} {u} {AB2} + {B2})"), "cube-middle"), (m(f"{first}({A2} {o} {AB} + {B2})"), "sign", ("Хоёр дахь хаалтын дунд гишүүний тэмдэг эхний хаалтын тэмдгийн эсрэг байна.", "The middle term of the second bracket has the opposite sign to the first bracket.")), (m(f"{first}^3"), "cube-of-binomial")],
             ((f"${c1}$, " if c1 else "") + f"${c2}$. Томьёонд $a = {X}$, $b = {Y}$ гэж авна.", (f"${c1}$ and " if c1 else "") + f"${c2}$. Use the formula with $a = {X}$ and $b = {Y}$."),
             ("Хоёр гишүүн тус бүр юуны куб вэ?", "What is each of the two terms the cube of?"), [f"Eq(expand(({a}*x + ({s*b})*{V})*(({a*a})*x**2 - ({s*a*b})*x*{V} + ({b*b})*{V}**2)), {a**3}*x**3 + ({s*b**3})*{V}**3)"])


@D.kind("figure", 2, [2, 3, 5])
def _(b):
    r = [1, b, b * b]
    L, c, k = 4.0, 1.7, 0.38  # drawn edge, notch, depth
    dx, dy, ex, ey = L * k, L * k * 0.8, c * k, c * k * 0.8
    pts = {"a": (0, 0), "b": (L, 0), "c": (L, L - c), "d": (L - c, L - c), "e": (L - c, L), "f": (0, L), "g": (dx, L + dy), "h": (L + dx, L + dy), "i": (L + dx, dy),
           "e2": (L - c + ex, L + ey), "d2": (L - c + ex, L - c + ey), "c2": (L + ex, L - c + ey), "h2": (L + ex, L + ey)}
    O = [seg("a", "b", "x"), *[seg(*e) for e in (("b", "c"), ("c", "d"), ("d", "e"), ("e", "f"), ("f", "a"), ("f", "g"), ("g", "h"), ("h", "i"), ("i", "b"), ("e", "e2"), ("d", "d2"), ("c", "c2"), ("e2", "d2"), ("d2", "c2"), ("c2", "h2"), ("h2", "e2"))]]
    fig = drawing(pts, O, [(L - c - 0.4, L - c / 2, str(b)), (L - c / 2, L - c - 0.45, str(b))], 180)
    return P(f"$x$ см ирмэгтэй кубийн нэг булангаас ${b}$ см ирмэгтэй куб таслан авчээ. Үлдсэн биеийг ижил зузаантай гурван тэгш өнцөгт параллелепипед болгон хувааж болно. Зузаан нь $x - {b}$ см. Үлдсэн биеийн эзэлхүүнийг $(x - {b}) \\cdot S$ гэж бичвэл $S$ нь ямар олон гишүүнт вэ?", f"A cube of edge ${b}$ cm is cut from one corner of a cube of edge $x$ cm. What is left can be cut into three rectangular blocks, all of thickness $x - {b}$ cm. If the volume that is left is written as $(x - {b}) \\cdot S$, what polynomial is $S$?",
             pm(r), [(pm([1, 0, b * b]), "block-forgotten", ("Гурван биеийн нэг нь дутуу. Дундах гишүүн алга.", "One of the three blocks is missing, and with it the middle term.")),
                     (pm([1, 2 * b, b * b]), "cube-middle"), (pm([1, -b, b * b]), "sign", ("Гурван талбайг бүгдийг нэмнэ. Сөрөг гишүүн гарахгүй.", "Three areas are added, so no term is negative."))],
             (f"Үлдсэн эзэлхүүн $x^3 - {b**3} = (x - {b})({pol(r)})$. Гурван биеийн суурийн талбай нь $x^2$, ${b}x$, ${b*b}$.", f"The volume left is $x^3 - {b**3} = (x - {b})({pol(r)})$. The three blocks have base areas $x^2$, ${b}x$ and ${b*b}$."),
             ("Үлдсэн эзэлхүүнийг хоёр кубийн ялгавраар бичээрэй.", "Write the volume that is left as a difference of two cubes."), [f"Eq(expand((x-{b})*{sy(r)}), x**3-{b**3})"], fig=fig)


@D.kind("compare", 2, [(17, 3, 1), (23, 13, -1), (98, 2, 1)])
def _(a, b, s):
    o, u = ("+", "-") if s > 0 else ("-", "+")
    r = a + s * b
    den = f"{a}^2 {u} {a} \\cdot {b} + {b}^2"
    w = f"{a}^3 {o} {b}^3 = ({a} {o} {b})({den})"
    return P(f"$\\frac{{{a}^3 {o} {b}^3}}{{{den}}}$ илэрхийллийн утгыг кубуудыг бодолгүйгээр олоорой.", f"Find the value of $\\frac{{{a}^3 {o} {b}^3}}{{{den}}}$ without working out the cubes.",
             n(r), [(n(a - s * b), "sign", ("Кубийн томьёоны эхний хаалтын тэмдэг хүртвэрийн тэмдэгтэй ижил.", "The first bracket of the formula has the same sign as the numerator.")),
                    (n(a * b), "product", ("Энэ нь хоёр тооны үржвэр. Хуваарь хураагдсаны дараа шугаман үржигдэхүүн үлдэнэ.", "That is the product of the two numbers. After the denominator cancels, the linear factor is left.")),
                    (n(r * r), "squared", ("Хуваарь бүтнээрээ хураагдаж, шугаман үржигдэхүүн нэгдүгээр зэрэгтэй үлдэнэ.", "The whole denominator cancels and the linear factor stays to the first power."))],
             (f"${w}$. Хуваарь хураагдаж ${a} {o} {b} = {r}$ үлдэнэ.", f"${w}$. The denominator cancels and ${a} {o} {b} = {r}$ is left."),
             ("Хүртвэрийг кубийн томьёогоор задлаарай.", "Factor the numerator with the formula for cubes."), [f"Eq(Rational({a**3 + s*b**3}, {a*a - s*a*b + b*b}), {r})"])


@D.kind("recall", 2, [(3, 2), (2, 3), (4, 1)])
def _(a, b):
    p = [1, 0, b * b - a * a, 0, -a * a * b * b]
    G = lambda u, v: m(f"(x - {u})(x + {u})(x^2 + {v*v})")
    w = f"{pol([1, b*b - a*a, -a*a*b*b], 'u')} = (u - {a*a})(u + {b*b})", f"(x^2 - {a*a})(x^2 + {b*b}) = (x - {a})(x + {a})(x^2 + {b*b})"
    return P(f"${pol(p)}$ олон гишүүнтийг бүхэл коэффициенттэй үржигдэхүүнүүд болгон бүрэн задлаарай.", f"Factor ${pol(p)}$ completely into factors with integer coefficients.",
             G(a, b), [(G(b, a), "sign", ("$u = x^2$ орлуулсны дараа хоёр хаалтын тэмдэг солигджээ.", "After $u = x^2$ the signs of the two brackets were swapped.")),
                       (m(f"(x - {a})(x + {a})(x - {b})(x + {b})"), "sum-of-squares", (f"$x^2 + {b*b}$ нь бодит коэффициенттэй шугаман үржигдэхүүнд задрахгүй.", f"$x^2 + {b*b}$ does not split into linear factors with real coefficients.")),
                       (m(f"(x - {a})^2(x^2 + {b*b})"), "square-difference", (f"$x^2 - {a*a}$ нь квадратуудын ялгавар: $(x - {a})(x + {a})$.", f"$x^2 - {a*a}$ is a difference of squares: $(x - {a})(x + {a})$."))],
             (f"$u = x^2$ гэвэл ${w[0]}$. Иймд ${w[1]}$.", f"With $u = x^2$: ${w[0]}$. So ${w[1]}$."),
             ("$u = x^2$ гэж орлуулбал квадрат гурван гишүүнт гарна.", "The substitution $u = x^2$ gives a quadratic."), [same(sy(p), f"(x-{a})*(x+{a})*(x**2+{b*b})")])


@D.kind("compare", 3, [(2, ("Бат", "Bat"), ("Номин", "Nomin")), (1, ("Ану", "Anu"), ("Болд", "Bold")), (3, ("Саруул", "Saruul"), ("Тэмүүлэн", "Temuulen"))])
def _(a, p, q):
    a2, a3, a4 = a * a, a ** 3, a ** 4
    T = pol([1, 0, a2, 0, a4])
    G = lambda u, v: m(f"({pol([1, u, a2])})({pol([1, v, a2])})")
    mid = lambda k: pol([k, 0, 0])
    w = f"x^3 - {a3} = (x - {a})({pol([1, a, a2])})", f"x^3 + {a3} = (x + {a})({pol([1, -a, a2])})", f"(x - {a})(x + {a}) = x^2 - {a2}"
    return P(f"$x^6 - {a**6}$ илэрхийллийг {p[0]} $(x^2 - {a2})({T})$, {q[0]} $(x^3 - {a3})(x^3 + {a3})$ гэж задалжээ. Хоёулаа зөв. Энэ хоёр задаргааг ашиглан ${T}$ олон гишүүнтийг хоёр үржигдэхүүнд задлаарай. Үржигдэхүүн бүр бүхэл коэффициенттэй гурван гишүүнт байна.", f"{p[1]} factored $x^6 - {a**6}$ as $(x^2 - {a2})({T})$ and {q[1]} as $(x^3 - {a3})(x^3 + {a3})$. Both are right. Use the two results to factor ${T}$ into a product of two trinomials with integer coefficients.",
             G(a, -a), [(m(f"({pol([1, 0, a2])})^2"), "middle-term", (f"Энэ квадратын дунд гишүүн ${mid(2*a2)}$, харин энд ${mid(a2)}$ хэрэгтэй.", f"The middle term of this square is ${mid(2*a2)}$, but ${mid(a2)}$ is needed.")),
                        (m(f"({pol([1, a, a2])})^2"), "sign", ("Энэ үржвэрт $x^3$ гишүүн гарна. Хоёр хаалтын дунд гишүүн эсрэг тэмдэгтэй байх ёстой.", "This product has a term in $x^3$. The middle terms of the two brackets must have opposite signs.")),
                        (G(2 * a, -2 * a), "cube-middle")],
             (f"${w[0]}$, ${w[1]}$. ${w[2]}$ тул үлдсэн хоёр хаалтын үржвэр нь ${T}$.", f"${w[0]}$ and ${w[1]}$. Since ${w[2]}$, the other two brackets multiply to ${T}$."),
             (f"$x^3 - {a3}$ ба $x^3 + {a3}$ хоёрыг кубийн томьёогоор цааш задлаарай.", f"Factor $x^3 - {a3}$ and $x^3 + {a3}$ further with the formulas for cubes."), [same(f"x**4+{a2}*x**2+{a4}", f"(x**2+{a}*x+{a2})*(x**2-{a}*x+{a2})"), same(f"x**6-{a**6}", f"(x**2-{a2})*(x**4+{a2}*x**2+{a4})")])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Давхрын тоо ба график", "Multiplicity and the graph"),
          ("Сондгой давхрын тоотой язгуур дээр график $x$ тэнхлэгийг огтолно, тэгш бол шүргээд буцна.", "At a zero of odd multiplicity the graph crosses the $x$-axis, at one of even multiplicity it touches and turns back."),
          ("Язгуурын давхрын тоог графикаас унших, хуваалтаар тогтоох, шүргэлцэлд хэрэглэх.", "Read multiplicity from a graph, find it by dividing, and use it for curves that touch."),
          ("Үржигдэхүүний илтгэгч нь язгуурын давхрын тоо.", "The exponent of the factor is the multiplicity of the zero."))


@E_.kind("figure", 1, [([-1, -1, 2], 1, "(x - 2) \\cdot f(x)", 2, 2), ([1, 1, -2], -1, "(x - 1) \\cdot f(x)", 1, 3), ([-3, 1, 3], Q(1, 3), "(x + 3)^2 \\cdot f(x)", -3, 3)])
def _(z, k, t, at, mu):
    cs = mul([k], *[[1, -r] for r in z])
    even = mu % 2 == 0
    ANS = [("шүргэнэ", "touches"), ("огтолно", "crosses")]
    a, b = ANS if even else ANS[::-1]
    ex = "(" + t.replace("f(x)", sy(cs)).replace("\\cdot", "*").replace("^", "**") + ")"
    lo, hi = f"{ex}.subs(x, {S(at - Q(1, 10))})", f"{ex}.subs(x, {S(at + Q(1, 10))})"
    end = ("тэгш тул график шүргэнэ", "even, so the graph touches the axis") if even else ("сондгой тул график огтолно", "odd, so the graph crosses the axis")
    return P(f"Зурагт $y = f(x)$ куб олон гишүүнтийн график өгчээ. $x = {at}$ дээр $y = {t}$ функцийн график $x$ тэнхлэгийг шүргэх үү, огтлох уу? «Шүргэнэ» эсвэл «огтолно» гэж бичээрэй.", f"The figure shows the graph of a cubic polynomial $y = f(x)$. At $x = {at}$, does the graph of $y = {t}$ touch the $x$-axis or cross it? Write touches or crosses.",
             a, [(b, "parity", (f"$x = {at}$ нь $f(x)$-ийн ямар давхрын тоотой язгуур вэ? Үржүүлэхэд нэмэгдэх үржигдэхүүнийг бас тоолоорой.", f"What multiplicity does $x = {at}$ have for $f(x)$? Count the factor added by the multiplication as well.")),
                 (("тэнхлэгт хүрэхгүй", "does not reach it"), "not-a-zero", (f"$f({at}) = 0$ тул үржвэр нь ч тэг.", f"$f({at}) = 0$, so the product is zero there too.")),
                 (("тодорхойлох боломжгүй", "cannot be known"), "no-info", ("Язгуурын давхрын тоог графикаас уншиж болно.", "The multiplicity can be read from the graph."))],
             (f"Графикаас $x = {at}$ нь $f(x)$-ийн язгуур бөгөөд давхрын тоо нь ${z.count(at)}$. Үржүүлсний дараа давхрын тоо ${mu}$ болно. Энэ нь {end[0]}.", f"From the graph $x = {at}$ is a zero of $f(x)$ of multiplicity ${z.count(at)}$. After multiplying, the multiplicity is ${mu}$. That is {end[1]}."),
             ("$f(x)$-ийг үржигдэхүүнд задалсан хэлбэрээр төсөөлөөрэй.", "Think of $f(x)$ in factored form."), [f"{lo}*{hi} {'>' if even else '<'} 0"], fig=gr(cs, (-5, 5), (-6, 6)))


@E_.kind("figure", 2, [(-2, 2, Q(1, 4), (0, 4), (-2, 8)), (-1, 3, Q(-1, 2), (1, -8), (-10, 2)), (0, 3, 1, (1, 4), (-2, 8))])
def _(p, q, a, mk, yy):
    cs = mul([a], [1, -p], [1, -p], [1, -q], [1, -q])
    assert ev(cs, mk[0]) == mk[1]
    A_ = lambda k: "" if k == 1 else "-" if k == -1 else rat(k)
    sq = lambda r: "x^2" if r == 0 else br(r) + "^2"
    G = lambda k, u, v: m(f"y = {A_(k)}{sq(u)}{sq(v)}")
    pr = (mk[0] - p) ** 2 * (mk[0] - q) ** 2
    return P("Зурагт дөрөвдүгээр зэргийн олон гишүүнтийн график өгчээ. График тэмдэглэсэн цэгийг дайрна. Функцийн тэгшитгэлийг үржигдэхүүнд задалсан хэлбэрээр $y = \\ldots$ гэж бичээрэй.", "The figure shows the graph of a polynomial of degree four. It passes through the marked point. Write the equation of the function in factored form, as $y = \\ldots$.",
             G(a, p, q), [(G(1, p, q), "lead"), (G(a, -p, -q), "root-sign") if p != -q else (G(-a, p, q), "lead-sign", ("График $x$ тэнхлэгээс дээш байгаа тул коэффициент эерэг.", "The graph lies above the $x$-axis, so the coefficient is positive.")),
                          (m(f"y = {A_(a)}{br(p)}{br(q)}"), "touch-as-cross", ("График хоёр язгуур дээрээ тэнхлэгийг шүргэж байгаа тул хаалт бүр квадрат зэрэгтэй.", "The graph touches the axis at both zeros, so each factor is squared.")),
                          (G(2 * a, p, q), "arith", ("Тэмдэглэсэн цэгийн координатыг орлуулж коэффициентийг шалгаарай.", "Put in the coordinates of the marked point to check the coefficient."))],
             (f"$x = {p}$ ба $x = {q}$ дээр график тэнхлэгийг шүргэнэ: $y = a{sq(p)}{sq(q)}$. Тэмдэглэсэн цэгээс ${mk[1]} = a \\cdot {pr}$, $a = {rat(a)}$.", f"The graph touches the axis at $x = {p}$ and $x = {q}$: $y = a{sq(p)}{sq(q)}$. The marked point gives ${mk[1]} = a \\cdot {pr}$, so $a = {rat(a)}$."),
             ("График тэнхлэгийг хаана шүргэж байна вэ? Дараа нь тэмдэглэсэн цэгийг ашиглаарай.", "Where does the graph touch the axis? Then use the marked point."), [f"Eq({S(a)}*({mk[0]}-({p}))**2*({mk[0]}-({q}))**2, {mk[1]})"], fig=gr(cs, (-5, 5), yy, points=[mk]))


@E_.kind("multi-step", 2, [([2, 2, 3], 2, 2), ([-1, -1, -1, 2], -1, 3), ([-2, -2, 1, 3], -2, 2)])
def _(z, c, mu):
    cs = mul(*[[1, -r] for r in z])
    lines, cur = [], cs
    for _i in range(mu):
        cur = horner(cur, c)
        assert cur[-1] == 0
        cur = cur[:-1]
        lines.append(cur)
    last = rat(ev(cur, c))
    assert last != "0"

    def fb(k):
        if k < mu:
            return (f"Ийм тооны удаа хуваасны дараах ногдвор $x = {c}$ үед дахин тэг болно. Цааш хуваагдана.", f"After dividing that many times the quotient is again zero at $x = {c}$, so it divides once more.")
        return ("Ийм олон удаа үлдэгдэлгүй хуваагдахгүй. Дараалсан ногдвор бүрийг шалгаарай.", "It does not divide that many times without a remainder. Check each quotient in turn.")
    qs = "$, $".join(pol(q) for q in lines)
    return P(f"$x = {c}$ нь $f(x) = {pol(cs)}$ олон гишүүнтийн язгуур. Энэ язгуурын давхрын тоог олоорой.", f"$x = {c}$ is a zero of $f(x) = {pol(cs)}$. Find the multiplicity of this zero.",
             n(mu), [(n(k), "multiplicity", fb(k)) for k in (1, 2, 3, 4) if k != mu],
             (f"{by(c)} дараалан хуваахад гарах ногдворууд: ${qs}$. Сүүлийнх нь $x = {c}$ үед ${last}$, тэг биш. Иймд яг ${mu}$ удаа хуваагдана.", f"Dividing by ${br(c)}$ again and again gives the quotients ${qs}$. The last one is ${last}$ at $x = {c}$, not zero. So it divides exactly ${mu}$ times."),
             ("Горнерийн схемийг ногдвор дээр нь дахин хэрэглээрэй.", "Use Horner's scheme again on the quotient."), [same(sy(cs), f"(x-({c}))**{mu}*{sy(cur)}"), f"Ne({sy(cur)}.subs(x, {c}), 0)"])


@E_.kind("figure", 3, [([-3, 1, 4], Q(1, 4), (-6, 6)), ([-1, 4, 4], Q(1, 3), (-4, 8)), ([-4, 0, 1], Q(1, 3), (-6, 6))])
def _(z, k, yy):
    cs = mul([k], *[[1, -r] for r in z])
    zz = sorted(set(z))
    sol = sorted({s * int(Q(r) ** Q(1, 2)) for r in zz if r >= 0 for s in (1, -1)})
    ok = ", ".join(f"$x^2 = {r}$" for r in zz if r >= 0)
    ng = zz[0]
    return P("Зурагт $y = f(x)$ куб олон гишүүнтийн график өгчээ. $y = f(x^2)$ функцийн бүх бодит язгуурыг өсөх дарааллаар бичээрэй.", "The figure shows the graph of a cubic polynomial $y = f(x)$. Write all the real zeros of the function $y = f(x^2)$ in increasing order.",
             xs(sol), [(xs([v for v in sol if v >= 0]), "missed", ("$x^2$ эерэг тоотой тэнцэх үед хоёр шийд гарна.", "When $x^2$ equals a positive number there are two solutions.")),
                       (xs(zz), "outer-zeros", ("Эдгээр нь $f(x)$-ийн язгуур. $x^2$ эдгээр тоотой тэнцэх $x$-ийг олно.", "Those are the zeros of $f(x)$. Find the $x$ for which $x^2$ equals one of them.")),
                       (xs([r * r for r in zz if r >= 0]), "squared", ("Язгуурыг квадрат зэрэгт дэвшүүлжээ. $x^2$ нь $f$-ийн язгууртай тэнцүү.", "The zeros were squared. It is $x^2$ that equals a zero of $f$.")),
                       (xs(sorted({*sol, *(s * int(abs(ng) ** 0.5) for s in (1, -1))})), "negative-square", (f"$x^2 = {ng}$ тэгшитгэл бодит шийдгүй.", f"The equation $x^2 = {ng}$ has no real solution."))],
             (f"$f$-ийн язгуурууд ${lst(zz)}$. $x^2 = {ng}$ бодит шийдгүй. {ok} тэгшитгэлээс {xs(sol)}.", f"The zeros of $f$ are ${lst(zz)}$. $x^2 = {ng}$ has no real solution. {ok}: this gives {xs(sol)}."),
             ("$f(x^2) = 0$ байхын тулд $x^2$ нь $f$-ийн ямар нэг язгууртай тэнцүү байна.", "For $f(x^2) = 0$ the number $x^2$ must be a zero of $f$."), [f"Eq({sy(cs)}.subs(x, y**2).subs(y, {v}), 0)" for v in sol] + [f"Eq(len(real_roots(expand({sy(cs)}.subs(x, y**2)), multiple=False)), {len(sol)})"], fig=gr(cs, (-6, 6), yy))


@E_.kind("multi-step", 3, [(1, -2, 1, 1), (2, -1, 1, 2), (-1, 3, 3, 4)])
def _(p, q, a, b):
    d = mul([1, -p], [1, -p], [1, -q])
    cs = add(d, [a, b])
    X = lambda v: f"$x = {rat(v)}$"
    off = ("Энэ $x$ дээр муруй ба шулууны $y$ тэнцүү биш.", "At this $x$ the curve and the line do not have the same $y$.")
    return P(f"$y = {pol(cs)}$ муруй ба $y = {lin(a, b)}$ шулуун хоёр ерөнхий цэгтэй. Тэдгээрийн нэг дээр нь огтлолцож, нөгөө дээр нь огтлолцолгүй зөвхөн шүргэлцэнэ. Шүргэлцэх цэгийн $x$ координатыг олоорой.", f"The curve $y = {pol(cs)}$ and the straight line $y = {lin(a, b)}$ have two common points. At one of them they cross, at the other they only touch. Find the $x$-coordinate of the point where they touch.",
             X(p), [(X(q), "swap", (f"$x = {q}$ нь ялгаврын язгуур бөгөөд давхрын тоо нь $1$. Энд муруй шулууныг огтолно.", f"$x = {q}$ is a zero of the difference of multiplicity $1$. There the curve crosses the line."))] + [(X(v), "root-sign", off) for v in (-p, -q, 0, 4) if v not in (p, q)],
             (f"Ялгавар нь ${pol(d)} = {br(p)}^2{br(q)}$. $x = {p}$ язгуурын давхрын тоо $2$ тул тэнд шүргэлцэнэ.", f"The difference is ${pol(d)} = {br(p)}^2{br(q)}$. The zero $x = {p}$ has multiplicity $2$, so they touch there."),
             ("Муруйн тэгшитгэлээс шулууныхыг хасаад үржигдэхүүн болгон задлаарай.", "Subtract the line from the curve and factor the result."), [same(f"{sy(cs)} - (({a})*x+({b}))", f"(x-({p}))**2*(x-({q}))")])


# ---------------------------------------------------------------- F
G_ = Part("F", 3, ("Тэгшитгэлийг бүрэн бодох", "Solving equations completely"),
          ("Комплекс тоог оролцуулбал $n$ зэргийн тэгшитгэл давхрын тоогоор тоолоход $n$ шийдтэй.", "With complex numbers, an equation of degree $n$ has $n$ solutions, counted with multiplicity."),
          ("Их зэргийн тэгшитгэлийг задлах, орлуулах аргаар бодит ба комплекс шийдтэй нь бүрэн бодох.", "Solve equations of higher degree by factoring and substitution, with real and complex solutions."),
          ("Бодит коэффициенттэй бол $p + qi$ шийд хосмог $p - qi$-тэйгээ хамт гарна.", "With real coefficients a solution $p + qi$ comes together with its conjugate $p - qi$."))


@G_.kind("direct", 1, [(1, -5, 2), (1, 3, 4), (2, 1, 3)])
def _(a, r, s):
    p = mul([a, -r], [1, 0, s * s])
    r_ = Q(r, a)
    L = lambda v, t: xs([v, f"-{t}", t])
    return P(f"${pol(p)} = 0$ тэгшитгэлийн бүх шийдийг, комплекс шийдийг оролцуулан олоорой.", f"Find all the solutions of ${pol(p)} = 0$, complex ones included.",
             L(r_, f"{s}i"), [(xs([r_]), "real-only"), (L(r_, str(s)), "i-lost"), (L(-r_, f"{s}i"), "root-sign"), (L(r_, f"{s*s}i"), "square-root", ("Квадрат язгуур аваагүй байна.", "The square root was not taken."))],
             (f"$({lin(a, -r)})(x^2 + {s*s}) = 0$. $x = {rat(r_)}$ эсвэл $x^2 = -{s*s}$, эндээс $x = \\pm {s}i$.", f"$({lin(a, -r)})(x^2 + {s*s}) = 0$. So $x = {rat(r_)}$ or $x^2 = -{s*s}$, which gives $x = \\pm {s}i$."),
             ("Бүлэглэх аргаар задлаарай.", "Factor by grouping."), [f"Eq(expand({sy(p)}.subs(x, {v})), 0)" for v in (S(r_), f"{s}*I", f"-{s}*I")])


@G_.kind("multi-step", 2, [([1, -5, 4, 77], [0, 1, 4]), ([1, 2, -15, -38], [-5, 0, 3]), ([-1, 7, -10, 53], [0, 2, 5])])
def _(cs, sol):
    k = cs[-1]
    nz = [v for v in sol if v]
    w = f"{pol(cs[:3] + [0])} = 0", f"{'-' if cs[0] < 0 else ''}x{br(nz[0])}{br(nz[1])} = 0"
    return P(f"$f(x) = {pol(cs)}$ бол $f(x) = f(0)$ байх бүх $x$-ийг олоорой.", f"$f(x) = {pol(cs)}$. Find every $x$ for which $f(x) = f(0)$.",
             xs(sol), [(xs(nz), "zero-lost", ("Тэгшитгэлийн хоёр талыг $x$-д хуваавал $x = 0$ шийд алдагдана.", "Dividing both sides by $x$ loses the solution $x = 0$.")),
                       (xs([0]), "only-obvious", ("$x = 0$ мэдээж тохирно. Өөр $x$ дээр ч ижил утга гарч болно.", "$x = 0$ fits, of course. The same value can come up at another $x$ too.")),
                       (xs(sorted(-v for v in sol)), "root-sign")],
             (f"$f(0) = {k}$ тул ${w[0]}$. Задалбал ${w[1]}$.", f"$f(0) = {k}$, so ${w[0]}$. Factored, ${w[1]}$."),
             ("Хоёр талаас ижил сул гишүүнийг хасаарай.", "The same constant is on both sides. Take it away."), [f"Eq({sy(cs)}.subs(x, {v}), {k})" for v in sol])


@G_.kind("direct", 2, [2, -2, 4])
def _(a):
    c = a ** 3
    p, b = Q(-a, 2), abs(a) // 2
    im = ("" if b == 1 else str(b)) + "i\\sqrt{3}"
    L = lambda u, t=im: [f"{u} - {t}", f"{u} + {t}"]
    q = pol([1, a, a * a])
    w = f"x^3 {sg(-c)} = {br(a)}({q}) = 0", f"x = \\frac{{{-a} \\pm \\sqrt{{{a*a - 4*a*a}}}}}{{2}} = {rat(p)} \\pm {im}"
    return P(f"$x^3 = {c}$ тэгшитгэлийн бүх шийдийг, комплекс шийдийг оролцуулан олоорой. Яг утгыг нь язгуур тэмдэгтэй бичээрэй.", f"Find all the solutions of $x^3 = {c}$, complex ones included. Give exact values, with a square root.",
             xs([a, *L(p)]), [(xs([a]), "real-only"), (xs([a, *L(-p)]), "sign", (f"Квадрат үржигдэхүүн нь ${q}$. Язгуурын томьёоны $-b$-г шалгаарай.", f"The quadratic factor is ${q}$. Check the $-b$ in the quadratic formula.")),
                              (xs([a, *L(p, im.replace("i", ""))]), "i-lost", ("Дискриминант сөрөг тул шийдэд $i$ гарна.", "The discriminant is negative, so the solutions contain $i$."))],
             (f"${w[0]}$. Хоёр дахь хаалтаас ${w[1]}$.", f"${w[0]}$. The second bracket gives ${w[1]}$."),
             ("Бүгдийг нэг талд гаргаад кубийн томьёогоор задлаарай.", "Bring everything to one side and use the formula for cubes."), [f"Eq(expand(({S(p)} + {s}*{b}*I*sqrt(3))**3), {c})" for s in (1, -1)] + [f"Eq(({a})**3, {c})"])


@G_.kind("reverse", 2, [(2, 3), (1, 4), (5, 2)])
def _(r, s):
    u, v = r * r, -s * s
    b, c = -(u + v), u * v
    Z = lambda x_, y_: m(f"b = {x_},\\ c = {y_}")
    return P(f"$x^4 + bx^2 + c = 0$ тэгшитгэлийн $b$, $c$ нь бодит тоо. ${r}$ ба ${s}i$ нь түүний шийд. $b$ ба $c$-г олоорой.", f"In the equation $x^4 + bx^2 + c = 0$ the numbers $b$ and $c$ are real. Both ${r}$ and ${s}i$ are solutions. Find $b$ and $c$.",
             Z(b, c), [(Z(-b, c), "sign", ("$b$ нь $x^2$-ийн хоёр утгын нийлбэрийг эсрэг тэмдгээр авсан тоо.", "$b$ is the sum of the two values of $x^2$ with the opposite sign.")),
                       (Z(-(u - v), -c), "i-squared", (f"$({s}i)^2 = {v}$, харин ${-v}$ биш.", f"$({s}i)^2 = {v}$, not ${-v}$.")),
                       (Z(b, -c), "sign", ("$c$ нь $x^2$-ийн хоёр утгын үржвэр. Тэмдгийг нь шалгаарай.", "$c$ is the product of the two values of $x^2$. Check its sign."))],
             (f"$x^2$ нь ${r}^2 = {u}$ ба $({s}i)^2 = {v}$ утгатай. $(x^2 - {u})(x^2 + {-v}) = {pol([1, 0, b, 0, c])}$.", f"The values of $x^2$ are ${r}^2 = {u}$ and $({s}i)^2 = {v}$. $(x^2 - {u})(x^2 + {-v}) = {pol([1, 0, b, 0, c])}$."),
             ("$x^2 = u$ гэвэл квадрат тэгшитгэл гарна. Түүний хоёр шийд хэд вэ?", "With $x^2 = u$ the equation is quadratic. What are its two solutions?"), [f"Eq({r}**4 + ({b})*{r}**2 + ({c}), 0)", f"Eq(({s}*I)**4 + ({b})*({s}*I)**2 + ({c}), 0)"])


@G_.kind("recall", 3, [(-3, 4, -2), (2, 3, 8), (-1, 2, 12)])
def _(p, u, v):
    roots = lambda w: sorted(r for r in range(-12, 13) if r * r + p * r == w)
    sol = sorted(roots(u) + roots(v))
    assert len(sol) == 4
    t = f"x^2 {'-' if p < 0 else '+'} {lin(abs(p), 0)}"
    q = f"({t})^2 {sg(-(u+v))}({t}) {sg(u*v)}"
    w = f"{pol([1, -(u+v), u*v], 'u')} = 0"
    half = ("Орлуулсан хувьсагч хоёр утгатай. Нэгээс нь гарах шийдийг орхижээ.", "The new variable has two values. The solutions from one of them are missing.")
    return P(f"${q} = 0$ тэгшитгэлийн бүх шийдийг өсөх дарааллаар бичээрэй.", f"Write all the solutions of ${q} = 0$ in increasing order.",
             xs(sol), [(xs(sorted([u, v])), "u-not-x"), (xs(roots(u)), "missed", half), (xs(sorted(-r for r in sol)), "root-sign"), (xs(roots(v)), "missed", half)],
             (f"$u = {t}$ гэвэл ${w}$, $u = {u}$ эсвэл $u = {v}$. ${t} = {u}$ үед {xs(roots(u))}. ${t} = {v}$ үед {xs(roots(v))}.", f"With $u = {t}$ we get ${w}$, so $u = {u}$ or $u = {v}$. ${t} = {u}$ gives {xs(roots(u))}. ${t} = {v}$ gives {xs(roots(v))}."),
             ("Хоёр удаа давтагдаж байгаа илэрхийллийг $u$ гэж тэмдэглээрэй.", "Call the expression that appears twice $u$."), [f"Eq((x**2+({p})*x)**2 + ({-(u+v)})*(x**2+({p})*x) + ({u*v}), 0).subs(x, {r})" for r in sol])


@G_.kind("figure", 2, [(-1, 2, 1, (-4, 8)), (2, -1, 1, (-8, 4)), (1, 1, 2, (-8, 6))])
def _(r, p, q, yy):
    quad = [1, -2 * p, p * p + q * q]
    cs = mul([1, -r], quad)
    L = lambda a, b: xs([ci(a, b, -1), ci(a, b, 1)])
    w = f"{pol(cs)} = {br(r)}({pol(quad)})", f"x = {p} \\pm {'' if q == 1 else q}i"
    return P(f"Зурагт $y = {pol(cs)}$ функцийн график өгчээ. График $x$ тэнхлэгтэй ганц цэгт огтлолцоно. ${pol(cs)} = 0$ тэгшитгэлийн бодит биш хоёр шийдийг олоорой.", f"The figure shows the graph of $y = {pol(cs)}$. It meets the $x$-axis at one point only. Find the two solutions of ${pol(cs)} = 0$ that are not real.",
             L(p, q), [(L(-p, q), "sign", ("Квадрат тэгшитгэлийн томьёоны $-b$-г шалгаарай.", "Check the $-b$ in the quadratic formula.")), (L(2 * p, 2 * q), "half", ("Квадрат тэгшитгэлийн томьёонд $2$-т хуваахаа мартжээ.", "The division by $2$ in the quadratic formula was forgotten.")),
                       (xs([p - q, p + q]), "i-lost", ("Дискриминант сөрөг тул шийдэд $i$ гарна.", "The discriminant is negative, so the solutions contain $i$."))],
             (f"Графикаас $x = {r}$. {by(r)} хуваахад ${w[0]}$. ${pol(quad)} = 0$ тэгшитгэлийн дискриминант ${-4*q*q}$, иймд ${w[1]}$.", f"The graph gives $x = {r}$. Dividing by ${br(r)}$ gives ${w[0]}$. The discriminant of ${pol(quad)} = 0$ is ${-4*q*q}$, so ${w[1]}$."),
             ("Бодит язгуурыг графикаас уншаад, түүнд харгалзах үржигдэхүүнд хуваагаарай.", "Read the real zero from the graph and divide by its factor."), [f"Eq(expand({sy(cs)}.subs(x, {p} + {s}*{q}*I)), 0)" for s in (1, -1)] + [f"Eq({sy(cs)}.subs(x, {r}), 0)"], fig=gr(cs, (-5, 5), yy))


@G_.kind("reverse", 3, [(2, 1, 3), (-3, 2, -1), (5, -1, 2)])
def _(r, p, q):
    N = p * p + q * q
    quad = [1, -2 * p, N]
    cs = mul([1, -r], quad)
    s = 1 if q > 0 else -1
    z, zc = ci(p, abs(q), s), ci(p, abs(q), -s)
    w = f"{br(r)}({pol(quad)}) = {pol(cs)}"
    return P(f"$f(x)$ нь бодит коэффициенттэй куб олон гишүүнт, тэргүүлэх коэффициент нь $1$. ${r}$ ба ${z}$ нь түүний язгуур. $f(x)$-ийг стандарт хэлбэрээр бичээрэй.", f"$f(x)$ is a cubic polynomial with real coefficients and leading coefficient $1$. Two of its zeros are ${r}$ and ${z}$. Write $f(x)$ in standard form.",
             pm(cs), [(pm(mul([1, r], quad)), "root-sign"), (pm(mul([1, -r], [1, -2 * p, p * p - q * q])), "i-squared", ("$i^2 = -1$ тул хосмог хосын үржвэрт квадратууд нэмэгдэнэ.", "Since $i^2 = -1$, the squares are added in the product of a conjugate pair.")),
                      (pm(mul([1, -r], [1, 2 * p, N])), "sign", ("Квадрат үржигдэхүүний $x$-ийн коэффициент нь хосмог хоёр язгуурын нийлбэрийг эсрэг тэмдгээр авсан тоо.", "In the quadratic factor the coefficient of $x$ is minus the sum of the conjugate pair."))],
             (f"Гурав дахь язгуур нь хосмог ${zc}$. Энэ хосоос ${pol(quad)}$ үржигдэхүүн гарна. ${w}$.", f"The third zero is the conjugate ${zc}$. The pair gives the factor ${pol(quad)}$. ${w}$."),
             ("Гурав дахь язгуур нь ямар тоо вэ? Комплекс хосын үржигдэхүүнүүдийг эхэлж үржүүлээрэй.", "What is the third zero? Multiply the factors of the complex pair first."), [f"Eq(expand({sy(cs)}.subs(x, {p} + ({t*q})*I)), 0)" for t in (1, -1)] + [f"Eq({sy(cs)}.subs(x, {r}), 0)"])


@G_.kind("explain", 3, [(7, ["2i", "1 + i"]), (6, ["3 - i", "i"]), (6, ["2 + 5i"])])
def _(d, L):
    left = d - 2 * len(L)
    ok = list(range(left % 2, left + 1, 2))
    nr = d - len(L)
    row = lambda vs: m(lst(vs))
    one = len(L) == 1
    zm = ("нэг язгуур" if one else "хоёр язгуур") + " нь $" + "$ ба $".join(L) + "$"
    ze = ("One of its zeros is" if one else "Two of its zeros are") + " $" + "$ and $".join(L) + "$"
    return P(f"Бодит коэффициенттэй, ${d}$-р зэргийн олон гишүүнтийн {zm}. Давхрын тоогоор нь тоолоход энэ олон гишүүнт хэдэн бодит язгууртай байж болох вэ? Бүх боломжит тоог өсөх дарааллаар бичээрэй.", f"A polynomial of degree ${d}$ has real coefficients. {ze}. Counted with multiplicity, how many real zeros can it have? Write all the possible numbers in increasing order.",
             row(ok), [(row(range(nr + 1)), "conjugate-forgotten", ("Комплекс язгуур бүр хосмогтойгоо хамт ирнэ. Хосмогуудыг тоолоогүй байна.", "Each complex zero comes with its conjugate. The conjugates were not counted.")),
                       (n(left), "max-only", ("Үлдсэн язгуурууд дотор дахин хосмог хос байж болно.", "There may be another conjugate pair among the remaining zeros.")),
                       (row(range(left + 1)), "parity", ("Бодит биш язгуурууд хосоороо ирэх тул эдгээрийн зарим нь боломжгүй.", "Zeros that are not real come in pairs, so some of these numbers cannot happen."))],
             (f"Хосмогуудыг оролцуулбал ${2*len(L)}$ язгуур нь бодит биш. Үлдсэн ${left}$ язгуур дотор бодит биш нь байвал мөн хосоороо байна. Иймд бодит язгуурын тоо: ${lst(ok)}$.", f"With the conjugates, ${2*len(L)}$ zeros are not real. Among the other ${left}$, any that are not real also come in pairs. So the number of real zeros can be ${lst(ok)}$."),
             ("Нийт хэдэн язгуур бий вэ? Тэдгээрээс хэд нь лавтай бодит биш вэ?", "How many zeros are there in all? How many are certainly not real?"), [f"Eq({d} - 2*{len(L)}, {ok[-1]})", *[f"Eq(Mod({left} - {v}, 2), 0)" for v in ok]])


# ---------------------------------------------------------------- G
M_ = Part("G", 3, ("Их зэргийн олон гишүүнтээр загварчлах", "Models with polynomials"),
          ("Тэгшитгэл зохиож, бүрэн бодоод, хариуг бодлогын нөхцөлтэй тулгана.", "Set up the equation, solve it completely and test the answers against the story."),
          ("Эзэлхүүн, хуримтлал, ашгийн бодлогыг олон гишүүнтээр загварчилж бодох.", "Model volumes, savings and profit with polynomials and solve."),
          ("Урт, хэмжээ эерэг байна. Бүхэл язгуурыг туршиж олоод, бусад шийдийг шалгана.", "Lengths are positive. Find an integer root by trying, then check the other solutions."))


@M_.kind("modelling", 2, [([2, 3, 1], ("Болд", "Bold")), ([1, 4, 2], ("Сараа", "Saraa")), ([5, 0, 2], ("Ганаа", "Ganaa"))])
def _(d, nm):
    cs = d + [0]
    a, b, c = d
    mn = f"{nm[0]} эхний жилийн эхэнд ${a}$ сая төгрөг хадгалуулжээ. " + (f"Хоёр дахь жилийн эхэнд ${b}$ сая, гурав дахь жилийн эхэнд ${c}$ сая төгрөг нэмж хийсэн." if b else f"Хоёр дахь жилд мөнгө нэмээгүй, гурав дахь жилийн эхэнд ${c}$ сая төгрөг нэмж хийсэн.")
    en = f"{nm[1]} put ${a}$ million tugriks in a bank at the start of the first year. " + (f"Then ${b}$ million were added at the start of the second year and ${c}$ million at the start of the third." if b else f"Nothing was added in the second year, and ${c}$ million were added at the start of the third.")
    y2 = f"({pol(d[:2])})x" if b else pol([a, 0, 0])
    w = pol([a, 0]), y2, f"({pol(d)})x = {pol(cs)}"
    return P(f"{mn} Жил бүрийн эцэст данс дахь мөнгө $x$ дахин өсдөг. Гурав дахь жилийн эцэст данс дахь мөнгийг сая төгрөгөөр, $x$-ийн олон гишүүнтээр стандарт хэлбэрт бичээрэй.", f"{en} At the end of each year the money in the account is multiplied by $x$. Write the amount at the end of the third year, in million tugriks, as a polynomial in $x$ in standard form.",
             pm(cs), [(pm(d[::-1] + [0]), "reversed", ("Хамгийн эхэнд хийсэн мөнгө хамгийн олон удаа өснө.", "The money put in first grows the most times.")),
                      (pm(d), "one-year-short", ("Гурав дахь жилийн эцэст бүх мөнгө дахин нэг удаа $x$-ээр үржинэ.", "At the end of the third year everything is multiplied by $x$ once more.")),
                      (pm([sum(d), 0, 0, 0]), "same-power", ("Бүх мөнгө ижил хугацаанд хадгалагдаагүй.", "The deposits were not all in the bank for the same time."))],
             (f"Нэгдүгээр жилийн эцэст ${w[0]}$, хоёр дахь жилийн эцэст ${w[1]}$, гурав дахь жилийн эцэст ${w[2]}$.", f"At the end of the first year ${w[0]}$, of the second ${w[1]}$, of the third ${w[2]}$."),
             ("Дансыг жил жилээр нь бичээрэй: эхлээд нэмнэ, дараа нь $x$-ээр үржүүлнэ.", "Write the account year by year: first add, then multiply by $x$."), [same(sy(cs), f"(({a}*x + {b})*x + {c})*x")])


@M_.kind("figure", 1, [6, 7, 8])
def _(k):
    N = lambda t: t * (t + 1) * (2 * t + 1) // 6
    T = lambda a, b: table([a, "$1$", "$2$", "$3$", "$4$"], [[b, "$1$", "$5$", "$14$", "$30$"]])
    fb = lambda t: (f"${t}$ давхаргад ${N(t)}$ бөмбөг орно.", f"${t}$ layers take ${N(t)}$ balls.")
    w = f"n(n + 1)(2n + 1) = {6*N(k)}", f"{k} \\cdot {k+1} \\cdot {2*k+1} = {6*N(k)}"
    return P(f"Бөмбөгийг квадрат суурьтай пирамид болгон өрөв. Хамгийн дээр $1$ бөмбөг, дараагийн давхаргуудад $4$, $9$, $16$ гэх мэтээр бөмбөг бий.{T('Давхаргын тоо', 'Нийт бөмбөг')}$n$ давхаргад нийт $\\frac{{n(n + 1)(2n + 1)}}{{6}}$ бөмбөг орно. ${N(k)}$ бөмбөгөөр хэдэн давхарга өрж болох вэ?", f"Balls are stacked in a pyramid with a square base. There is $1$ ball on top, and the next layers have $4$, $9$, $16$ balls and so on.{T('Layers', 'Balls in all')}$n$ layers take $\\frac{{n(n + 1)(2n + 1)}}{{6}}$ balls in all. How many layers can be built with ${N(k)}$ balls?",
             n(k), [(n(t), "arith", fb(t)) for t in (k - 1, k + 1, k + 2)],
             (f"${w[0]}$. $n = {k}$ үед ${w[1]}$. $n$ өсөхөд үржвэр өсөх тул өөр натурал шийдгүй.", f"${w[0]}$. At $n = {k}$ we get ${w[1]}$. The product grows with $n$, so there is no other natural solution."),
             (f"$n(n + 1)(2n + 1)$ үржвэр хэдтэй тэнцүү байх ёстой вэ? $n$-ийг туршиж олоорой.", "What must the product $n(n + 1)(2n + 1)$ equal? Find $n$ by trying."), [f"Eq(Sum(j**2, (j, 1, {k})).doit(), {N(k)})", f"Eq({k}*{k+1}*{2*k+1}, {6*N(k)})"])


@M_.kind("figure", 2, [(3, 2, 1), (2, 3, 1), (4, 1, 2)])
def _(x, d, h):
    f = lambda t: t ** 3 + h * (t + d) ** 2
    V = f(x)
    k = 1.0 if x > 2 else 1.4
    b, a, o = (x + d) * k, x * k, d * k / 2
    pts = {"a": (0, 0), "b": (b, 0), "c": (b, h * k), "d": (0, h * k), "e": (o, h * k), "f": (o + a, h * k), "g": (o + a, h * k + a), "h": (o, h * k + a)}
    fig = geo_fig(pts, [seg("a", "b", f"x + {d}"), seg("b", "c", str(h)), seg("c", "d"), seg("d", "a"), seg("f", "g", "x"), seg("g", "h"), seg("h", "e")], height=180)
    M = lambda v: (f"${v}$ м", f"${v}$ m")
    fb = lambda t: (f"$x = {t}$ үед нийт эзэлхүүн ${f(t)}$ м³ болно.", f"At $x = {t}$ the total volume is ${f(t)}$ m³.")
    p = [1, h, 2 * h * d, h * d * d - V]
    q = horner(p, x)[:3]
    w = f"x^3 + {'' if h == 1 else h}(x + {d})^2 = {V}", f"{pol(p)} = 0", f"(x - {x})({pol(q)}) = 0"
    return P(f"Зурагт хөшөөний бетон суурийг урдаас нь харуулжээ. Доод хэсэг нь $x + {d}$ м талтай квадрат суурьтай, ${h}$ м өндөр тэгш өнцөгт параллелепипед, дээд хэсэг нь $x$ м ирмэгтэй куб. Нийт ${V}$ м³ бетон орсон бол $x$-ийг олоорой.", f"The figure shows the concrete base of a monument from the front. The lower part is a block ${h}$ m high on a square with side $x + {d}$ m. The upper part is a cube of edge $x$ m. It took ${V}$ m³ of concrete in all. Find $x$.",
             M(x), [(M(x + d), "wrong-length", ("Энэ нь доод квадратын тал. Кубийн ирмэг $x$-ийг асуусан.", "That is the side of the lower square. The question asks for the edge $x$ of the cube.")), *[(M(t), "arith", fb(t)) for t in (x - 1, x + 1, x + 2) if t != x + d]],
             (f"${w[0]}$, эндээс ${w[1]}$, ${w[2]}$. Хоёр дахь хаалт бодит язгуургүй тул $x = {x}$.", f"${w[0]}$, so ${w[1]}$ and ${w[2]}$. The second bracket has no real zeros, so $x = {x}$."),
             ("Хоёр хэсгийн эзэлхүүнийг $x$-ээр бичиж нэмээрэй.", "Write the volumes of the two parts in terms of $x$ and add them."), [f"Eq({x}**3 + {h}*({x}+{d})**2, {V})", f"{q[1]}**2 - 4*{q[2]} < 0"], fig=fig)


@M_.kind("modelling", 3, [(10, 8, 6, 1), (16, 12, 10, 2), (12, 10, 7, 1)])
def _(L, B_, H, x):
    f = lambda t: (L - 2 * t) * (B_ - 2 * t) * (H - t)
    V = f(x)
    M = lambda v: (f"${rat(v)}$ дм", f"${rat(v)}$ dm")
    fb = lambda t: (f"$x = {rat(t)}$ үед багтаамж ${float(f(Q(t))):g}$ дм³ болно.", f"At $x = {rat(t)}$ the capacity is ${float(f(Q(t))):g}$ dm³.")
    a, b = L // 2, B_ // 2
    o = sorted([a - x, b - x, H - x])
    q = horner(add(mul([-1, a], [-1, b], [-1, H]), [-V // 4]), x)
    assert q[3] == 0 and q[1] ** 2 - 4 * q[0] * q[2] < 0
    w = f"({L} - 2x)({B_} - 2x)({H} - x) = {V}", f"({a} - x)({b} - x)({H} - x) = {V//4}", f"{V//4} = {o[0]} \\cdot {o[1]} \\cdot {o[2]}"
    return P(f"Таглаагүй бетон цэцгийн сав гаднаасаа ${L}$ дм урт, ${B_}$ дм өргөн, ${H}$ дм өндөр. Дөрвөн хана ба ёроол нь бүгд $x$ дм зузаан. Савны багтаамж ${V}$ дм³ бол $x$-ийг олоорой.", f"An open concrete flower box is ${L}$ dm long, ${B_}$ dm wide and ${H}$ dm high on the outside. The four walls and the bottom are all $x$ dm thick. The box holds ${V}$ dm³. Find $x$.",
             M(x), [(M(t), "arith", fb(t)) for t in ((2, 3, Q(1, 2)) if x == 1 else (1, 3, 4))],
             (f"${w[0]}$, хоёр талыг $4$-т хуваавал ${w[1]}$. ${w[2]}$ тул $x = {x}$. $x$ өсөхөд гурван хаалт бүгд багасах тул өөр тохирох утга байхгүй.", f"${w[0]}$. Dividing both sides by $4$ gives ${w[1]}$. Since ${w[2]}$, $x = {x}$. All three brackets shrink as $x$ grows, so no other value fits."),
             ("Урт, өргөнөөс хоёр ханын зузааныг, өндрөөс зөвхөн ёроолын зузааныг хасаарай.", "Take two wall thicknesses from the length and the width, but only the bottom from the height."), [f"Eq(({L}-2*{x})*({B_}-2*{x})*({H}-{x}), {V})"])


@M_.kind("modelling", 3, [(-2, 4, 5), (-2, 3, 8), (-1, 2, 7)])
def _(a, b, c):
    cs = mul([-1], [1, -a], [1, -b], [1, -c])
    I = lambda u, v, s="\\le": m(f"{u} {s} x {s} {v}")
    loss = rat(cs[-1])
    p1 = lin(1, -a)
    return P(f"Цех сард $x$ мянган ширхэг бараа үйлдвэрлэхэд ашиг нь $P(x) = {pol(cs)}$ сая төгрөг байдаг. $P({b}) = 0$ болох нь мэдэгдэж байна. Цех алдагдалгүй ажиллах бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй. Энд $x \\ge 0$.", f"When a workshop makes $x$ thousand items a month, its profit is $P(x) = {pol(cs)}$ million tugriks. It is known that $P({b}) = 0$. Write all $x$ for which the workshop makes no loss as a double inequality. Here $x \\ge 0$.",
             I(b, c), [(I(0, b), "wrong-interval", (f"$x = 0$ үед $P(0) = {loss}$. Энэ нь алдагдал.", f"At $x = 0$ we get $P(0) = {loss}$. That is a loss.")),
                       (m(f"x \\ge {b}"), "one-end", (f"$x$ хэт их болоход ашиг дахин сөрөг болно. $x = {c + 1}$ үед шалгаарай.", f"When $x$ is too large the profit is negative again. Test $x = {c + 1}$.")),
                       (I(b, c, "<"), "strict", ("Ашиг яг $0$ байхад ч алдагдалгүй.", "A profit of exactly $0$ is not a loss either."))],
             (f"{by(b)} хуваагаад задалбал $P(x) = -{br(a)}{br(b)}{br(c)}$. $x \\ge 0$ үед ${p1} > 0$ тул $P(x) \\ge 0$ нь ${b} \\le x \\le {c}$ үед биелнэ.", f"Dividing by ${br(b)}$ and factoring gives $P(x) = -{br(a)}{br(b)}{br(c)}$. For $x \\ge 0$ we have ${p1} > 0$, so $P(x) \\ge 0$ when ${b} \\le x \\le {c}$."),
             (f"$P({b}) = 0$ тул нэг үржигдэхүүн нь мэдэгдэж байна.", f"$P({b}) = 0$ gives you one factor."), [same(sy(cs), f"-(x-({a}))*(x-{b})*(x-{c})"), f"{sy(cs)}.subs(x, {S(Q(b + c, 2))}) > 0", f"{sy(cs)}.subs(x, 0) < 0", f"{sy(cs)}.subs(x, {c + 1}) < 0"])


@M_.kind("figure", 3, [(3, 4), (6, 8), (3, 12)])
def _(r, h):
    k = lambda t: Q(4, 3) * t ** 3 + h * t * t
    V = k(r)
    M = lambda v: (f"${v}$ м", f"${v}$ m")
    fb = lambda t: (f"$r = {t}$ үед эзэлхүүн ${rat(k(t))}\\pi$ м³ болно.", f"At $r = {t}$ the volume is ${rat(k(t))}\\pi$ m³.")
    R_, w = 1.3, {4: 1.7, 8: 1.7, 12: 5.2}[h]  # drawn to scale
    pts = {"a": (0, -R_), "b": (w, -R_), "c": (w, R_), "d": (0, R_), "o": (0, 0), "p": (w, 0)}
    fig = geo_fig(pts, [seg("a", "b", str(h)), seg("c", "d"), seg("a", "d", dashed=True), seg("b", "p", dashed=True), arc("o", R_, 90, 270), arc("p", R_, -90, 90), seg("p", "c", "r")], height=150)
    p = [1, Q(3 * h, 4), 0, -Q(3, 4) * V]
    e = f"\\frac{{4}}{{3}}\\pi r^3 + {h}\\pi r^2 = {rat(V)}\\pi", f"{pol(p, 'r')} = 0", f"(r - {r})({pol(horner(p, r)[:3], 'r')}) = 0"
    return P(f"Зурагт хийн савны огтлолыг харуулжээ. Сав нь ${h}$ м урт цилиндр ба хоёр үзүүрт нь залгасан хагас бөмбөрцгөөс тогтоно. Цилиндр ба хагас бөмбөрцгийн радиус адилхан $r$ м. Савны эзэлхүүн ${rat(V)}\\pi$ м³ бол $r$-ийг олоорой. Бөмбөрцгийн эзэлхүүн $\\frac{{4}}{{3}}\\pi r^3$.", f"The figure shows a section of a gas tank. It is a cylinder ${h}$ m long with a half-ball at each end. The cylinder and the half-balls have the same radius $r$ m. The volume of the tank is ${rat(V)}\\pi$ m³. Find $r$. The volume of a ball is $\\frac{{4}}{{3}}\\pi r^3$.",
             M(r), [(M(2 * r), "diameter", ("Энэ нь диаметр. Бодлого радиусыг асуусан.", "That is the diameter. The question asks for the radius.")), (M(r - 1), "arith", fb(r - 1)), (M(r + 1), "arith", fb(r + 1))],
             (f"${e[0]}$. $\\pi$-д хувааж, $\\frac{{3}}{{4}}$-өөр үржүүлбэл ${e[1]}$. Задалбал ${e[2]}$. Эерэг шийд нь зөвхөн $r = {r}$.".replace("$-өөр", "$ бутархайгаар"), f"${e[0]}$. Dividing by $\\pi$ and multiplying by $\\frac{{3}}{{4}}$ gives ${e[1]}$. Factored, ${e[2]}$. The only positive solution is $r = {r}$."),
             ("Хоёр хагас бөмбөрцөг нийлээд нэг бөмбөрцөг болно.", "The two half-balls make one ball."), [f"Eq(Rational(4,3)*{r}**3 + {h}*{r}**2, {S(V)})"], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа, батламж, холимог бодлого", "Mistakes, claims and mixed problems"),
         ("Аль санааг хэрэглэхээ өөрөө олоорой.", "Decide for yourself which idea to use."),
         ("Их зэргийн олон гишүүнтийн тухай алдаа, батламжийг шалгах, хэд хэдэн санааг холбож бодох.", "Test mistakes and claims about polynomials, and join several ideas in one problem."),
         ("Хаалтыг нээх, утга орлуулах, задлах аргын аль нь товч болохыг бодоорой.", "Think which is shorter: expanding, substituting or factoring."))


@H.kind("find-the-mistake", 1, [(3, ("Бат", "Bat")), (-2, ("Ану", "Anu")), (5, ("Номин", "Nomin"))])
def _(a, nm):
    c, o = a ** 3, "-" if a < 0 else "+"
    e = f"(x {o} {abs(a)})^3 = x^3 {o} {abs(c)}"
    sol = sorted([0, -a])
    w = pol([1, 3 * a, 3 * a * a, c]), f"{pol([3*a, 3*a*a, 0])} = 0", f"{3*a}x{br(-a)} = 0"
    return P(f"{nm[0]} ${e}$ тэнцэтгэл $x$-ийн бүх утгад үнэн гэж бодсон нь буруу. Гэхдээ энэ тэнцэтгэл $x$-ийн хоёр утгад биелнэ. Тэр хоёр утгыг олоорой.", f"{nm[1]} thinks that ${e}$ is true for every $x$. That is wrong, but the equality does hold for two values of $x$. Find these two values.",
             xs(sol), [(xs([0]), "missed", ("Хоёр утга бий. $x$-д хуваахын оронд ерөнхий үржигдэхүүнийг хаалтын өмнө гаргаарай.", "There are two values. Take out the common factor and do not divide by $x$.")),
                       (xs(sorted([0, a])), "root-sign"), (xs(sorted([a, -a])), "arith", (f"$x = {a}$ үед зүүн тал ${(2*a)**3}$, баруун тал ${2*c}$.", f"At $x = {a}$ the left side is ${(2*a)**3}$ and the right side is ${2*c}$."))],
             (f"Зүүн талын хаалтыг нээвэл ${w[0]}$. Баруун талыг хасахад ${w[1]}$, өөрөөр хэлбэл ${w[2]}$.", f"The left side expands to ${w[0]}$. Subtracting the right side leaves ${w[1]}$, that is ${w[2]}$."),
             ("Зүүн талын хаалтыг нээгээд баруун талыг хасаарай.", "Expand the left side and subtract the right side."), [f"Eq((x+({a}))**3 - x**3 - ({c}), 0).subs(x, {v})" for v in sol] + [f"Eq(degree(expand((x+({a}))**3 - x**3 - ({c})), x), 2)"])


ASN = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}
CL = [("$f(x)$ ба $g(x)$ хоёул $(x - 2)$-т үлдэгдэлгүй хуваагддаг бол $f(x) + g(x)$ бас хуваагдана.", "If $f(x)$ and $g(x)$ are both divisible by $(x - 2)$, then so is $f(x) + g(x)$.", "A",
       ("$f(2) + g(2) = 0 + 0 = 0$ тул нийлбэр үргэлж хуваагдана.", "$f(2) + g(2) = 0 + 0 = 0$, so the sum is always divisible."), ("Нийлбэрийн $x = 2$ үеийн утгыг олоорой.", "Find the value of the sum at $x = 2$."),
       ("Безугийн теоремыг хэрэглээд нийлбэрийн үлдэгдлийг олоорой.", "Use the remainder theorem to find the remainder of the sum.")),
      ("$f(x) + g(x)$ нь $(x - 2)$-т үлдэгдэлгүй хуваагддаг бол $f(x)$ ба $g(x)$ хоёул хуваагдана.", "If $f(x) + g(x)$ is divisible by $(x - 2)$, then so are both $f(x)$ and $g(x)$.", "S",
       ("$f(2) + g(2) = 0$ байхад $f(2) = 0$, $g(2) = 0$ байж болно. Мөн жишээ нь $f(2) = 3$, $g(2) = -3$ байж болно.", "When $f(2) + g(2) = 0$, it may be that $f(2) = 0$ and $g(2) = 0$. It may also be, for example, that $f(2) = 3$ and $g(2) = -3$."), ("Нийлбэр нь $0$ байх хоёр тоо заавал $0$ байх уу?", "Must two numbers with sum $0$ both be $0$?"),
       ("Биелэх жишээ, биелэхгүй жишээ хоёуланг нь хайгаарай.", "Look for an example where it holds and one where it fails.")),
      ("Бодит коэффициенттэй $3$-р зэргийн олон гишүүнт давхрын тоогоор тоолоход яг $2$ бодит язгууртай.", "A polynomial of degree $3$ with real coefficients has exactly $2$ real zeros, counted with multiplicity.", "N",
       ("Бодит биш язгуурууд хосмог хосоороо ирнэ. Иймд бодит язгуурын тоо давхрын тоогоор тоолоход $3$ эсвэл $1$ байна.", "Zeros that are not real come in conjugate pairs. So the number of real zeros, with multiplicity, is $3$ or $1$."), ("Гурав дахь язгуур нь бодит биш байж чадах уу?", "Could the third zero be non-real?"),
       ("Гурван язгуураас хоёр нь бодит бол гурав дахь нь ямар байхыг бодоорой.", "If two of the three zeros are real, think what the third one must be."))]


@H.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, hint, no = CL[i]
    return P(f"Дараах батламж хэр олон тохиолдолд үнэн бэ? «{mn}» Хариуг «үргэлж», «заримдаа» эсвэл «хэзээ ч үгүй» гэж бичээрэй.", f"How often is this claim true? “{en}” Write always, sometimes or never.",
             ASN[k], [(ASN[j], "wrong-idea", no) for j in "ASN" if j != k] + [(("тодорхойлох боломжгүй", "it cannot be known"), "wrong-idea", no)], why, hint, None)


@H.kind("find-the-mistake", 2, [(3, 2), (4, 5), (1, 3)])
def _(a, b):
    p = [1, 0, b - a * a, 0, -a * a * b]
    T = lambda s, t: table([s, t], [["$1$", f"$u = x^2$, ${pol([1, b - a*a, -a*a*b], 'u')} = 0$"], ["$2$", f"$u = {a*a}$, $u = -{b}$"], ["$3$", f"$x = {a}$"]])
    I = f"i\\sqrt{{{b}}}"
    return P(f"Анужин ${pol(p)} = 0$ тэгшитгэлийг комплекс тооны олонлогт бодож, ганц шийд гаргажээ.{T('Алхам', 'Үр дүн')}Түүний орхисон бүх шийдийг бичээрэй.", f"Anujin solved ${pol(p)} = 0$ over the complex numbers and gave only one solution.{T('Step', 'Result')}Write all the solutions she left out.",
             xs([-a, f"-{I}", I]), [(xs([-a]), "real-only", (f"$u = -{b}$ утгаас бас хоёр комплекс шийд гарна.", f"The value $u = -{b}$ gives two complex solutions as well.")), (xs([f"-{I}", I]), "missed", (f"$x^2 = {a*a}$ тэгшитгэл хоёр шийдтэй.", f"The equation $x^2 = {a*a}$ has two solutions.")),
                                    (xs([-a, f"-\\sqrt{{{b}}}", f"\\sqrt{{{b}}}"]), "i-lost")],
             (f"$x^2 = {a*a}$ үед $x = \\pm {a}$. $x^2 = -{b}$ үед $x = \\pm {I}$. Дөрөвдүгээр зэргийн тэгшитгэл дөрвөн шийдтэй.", f"$x^2 = {a*a}$ gives $x = \\pm {a}$ and $x^2 = -{b}$ gives $x = \\pm {I}$. An equation of degree four has four solutions."),
             ("Дөрөвдүгээр зэргийн тэгшитгэл хэдэн шийдтэй байх ёстой вэ?", "How many solutions should an equation of degree four have?"), [f"Eq(expand({sy(p)}.subs(x, {v})), 0)" for v in (str(-a), f"I*sqrt({b})", f"-I*sqrt({b})")])


@H.kind("figure", 2, [([1, 1, -2], [[1, 0, 1]], 5, Q(1, 3)), ([-2, 2], [[1, 0, 1], [1, 0, 4]], 6, Q(1, 8)), ([0, 0, -2, 2], [[1, 0, 1], [1, 0, 2], [1, 0, 4]], 10, Q(1, 80))])
def _(z, quads, d, k):
    cs = mul([k], *[[1, -r] for r in z], *quads)
    assert len(cs) == d + 1
    r, u = d - len(z), len(set(z))
    return P(f"Зурагт ${d}$-р зэргийн, бодит коэффициенттэй олон гишүүнтийн график өгчээ. Бүх бодит язгуур нь зурагт харагдаж байгаа бөгөөд аль нь ч $2$-оос их давхрын тоотой биш. Энэ олон гишүүнт бодит биш хэдэн язгууртай вэ? Давхрын тоогоор нь тоолоорой.", f"The figure shows the graph of a polynomial of degree ${d}$ with real coefficients. All its real zeros can be seen, and none has a multiplicity above $2$. How many zeros does it have that are not real, counted with multiplicity?",
             n(r), ([(n(d - u), "mult")] if u != len(z) else []) + [(n(r // 2), "pairs", ("Энэ нь хосмог хосын тоо. Хос бүрт хоёр язгуур бий.", "That is the number of conjugate pairs. Each pair is two zeros.")), (n(d), "all", ("Бодит язгууруудыг хасаагүй байна.", "The real zeros were not subtracted.")), (n(len(z)), "real-given", ("Энэ нь бодит язгуурын тоо.", "That is the number of real zeros.")),
                    (n(d - 1), "arith", ("График $x$ тэнхлэгтэй нэгээс олон цэгт огтлолцоно. Бүгдийг нь тоолоорой.", "The graph meets the $x$-axis at more than one point. Count them all."))],
             (f"Графикаас үзвэл бодит язгуур давхрын тоогоор тоолоход ${len(z)}$ байна. Нийт ${d}$ язгуураас ${d} - {len(z)} = {r}$ нь бодит биш.", f"The graph shows ${len(z)}$ real zeros, counted with multiplicity. Of the ${d}$ zeros, ${d} - {len(z)} = {r}$ are not real."),
             ("График тэнхлэгийг хаана огтолж, хаана шүргэж байгааг ялгаарай.", "Tell apart where the graph crosses the axis and where it touches it."), [f"Eq({d} - {len(z)}, {r})", f"Eq(degree({sy(cs)}, x), {d})"], fig=gr(cs, (-4, 4), (-6, 6)))


@H.kind("recall", 2, [(5, 3), (4, -2), (-3, 1)])
def _(s, p):
    r = s ** 3 - 3 * p * s
    w = f"a^2 + b^2 = {par(s)}^2 - 2 \\cdot {par(p)} = {s*s - 2*p}", f"a^3 + b^3 = (a + b)(a^2 - ab + b^2) = {s} \\cdot ({s*s - 2*p} {sg(-p)}) = {r}"
    return P(f"$a + b = {s}$, $ab = {p}$ бол $a^3 + b^3$ илэрхийллийн утгыг олоорой.", f"$a + b = {s}$ and $ab = {p}$. Find the value of $a^3 + b^3$.",
             n(r), [(n(s ** 3), "cube-of-binomial"), (n(s * (s * s - p)), "square-sum", ("$a^2 + b^2$ нь $(a + b)^2$ биш. Түүнээс $2ab$-г хасна.", "$a^2 + b^2$ is not $(a + b)^2$. Subtract $2ab$ from it.")),
                    (n(s ** 3 - 3 * p), "factor-lost", ("Нийлбэрийн кубийн дундах хоёр гишүүний нийлбэр $3ab(a + b)$, харин $3ab$ биш.", "The two middle terms of $(a + b)^3$ add up to $3ab(a + b)$, not $3ab$."))],
             (f"${w[0]}$. ${w[1]}$.",) * 2,
             ("$a^3 + b^3$ илэрхийллийг задлаад, $a^2 + b^2$-ыг нийлбэр ба үржвэрээр илэрхийлээрэй.", "Factor $a^3 + b^3$ and write $a^2 + b^2$ with the sum and the product."), [f"Eq(simplify(expand((({s}+sqrt({s*s-4*p}))/2)**3 + (({s}-sqrt({s*s-4*p}))/2)**3)), {r})"])


@H.kind("reverse", 3, [2, -3, 5])
def _(p):
    c = -2 * p
    a, b = p * p + 2 * p * c, -p * p * c
    Z = lambda u, v: m(f"a = {u},\\ b = {v}")
    w = f"{br(p)}^2{br(c)} = {pol([1, 0, a, b])}"
    return P(f"$x = {p}$ нь $f(x) = x^3 + ax + b$ олон гишүүнтийн язгуур бөгөөд давхрын тоо нь $2$. $a$ ба $b$-г олоорой.", f"The polynomial $f(x) = x^3 + ax + b$ has the zero $x = {p}$ with multiplicity $2$. Find $a$ and $b$.",
             Z(a, b), [(Z(a, -b), "sign", ("$b$-гийн тэмдгийг $x = 0$ орлуулж шалгаарай.", "Check the sign of $b$ by putting in $x = 0$.")), (Z(p * p, 0), "third-zero", ("Энэ нь гурав дахь язгуурыг $0$ гэж авсан хариу. Тэгвэл $x^2$ гишүүн гарна.", "This takes the third zero to be $0$. Then a term in $x^2$ would appear.")),
                       (Z(-a, b), "sign", (f"Энэ $a$, $b$ үед $f({p})$ тэг биш.", f"With these $a$ and $b$, $f({p})$ is not zero."))],
             (f"Гурав дахь язгуурыг $c$ гэвэл $f(x) = {br(p)}^2(x - c)$. $x^2$-ийн коэффициент ${rat(-2*p)} - c = 0$ тул $c = {c}$. ${w}$.", f"Let the third zero be $c$. Then $f(x) = {br(p)}^2(x - c)$. The coefficient of $x^2$ is ${rat(-2*p)} - c = 0$, so $c = {c}$. ${w}$."),
             ("$f(x)$-д $x^2$ гишүүн байхгүй. Эндээс гурав дахь язгуурыг олоорой.", "$f(x)$ has no term in $x^2$. Use this to find the third zero."), [same(f"x**3+({a})*x+({b})", f"(x-({p}))**2*(x-({c}))")])


# ---------------------------------------------------------------- Challenge
Z_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Тооцоо эхлэхээс өмнө бүтцийг нь ажиглаарай.", "Look at the structure before you start to calculate."),
          ("Олон гишүүнтийн бүтцийг ашиглан стандарт бус бодлого бодох.", "Solve unusual problems by using the structure of a polynomial."),
          ("Тохиромжтой орлуулга, тохиромжтой $x$-ийн утга хайна.", "Look for a good substitution or a good value of $x$."))


@Z_.kind("reverse", 4, [([1, 0, -2, 5], 1), ([1, -4, 7, -9], 2), ([1, 4, -1, 2], -1)])
def _(cs, c):
    rs, cur = [], cs
    for _i in range(3):
        h = horner(cur, c)
        rs.append(h[-1])
        cur = h[:-1]
    d, e, b = rs
    Y = br(c)
    Z = lambda *t: m(",\\ ".join(f"{k} = {rat(v)}" for k, v in zip("bcd", t)))
    w = f"{pol(cs)} = {Y}^3 + b{Y}^2 + c{Y} + d"
    return P(f"${w}$ тэнцэтгэл $x$-ийн бүх утгад биелнэ. $b$, $c$, $d$-г олоорой.", f"The equality ${w}$ holds for every $x$. Find $b$, $c$ and $d$.",
             Z(b, e, d), [(Z(*cs[1:]), "copied", ("Эдгээр нь $x$-ийн зэргүүдийн коэффициент. Баруун талд хаалтын зэргүүд байна.", "Those are the coefficients of the powers of $x$. The right side uses powers of a bracket.")),
                          (Z(b, e, -d), "sign", (f"$x = {c}$ орлуулж $d$-г шалгаарай.", f"Put in $x = {c}$ to check $d$.")), (Z(-b, e, d), "sign", ("$b$-гийн тэмдгийг $x^2$-ийн коэффициентээр шалгаарай.", "Check the sign of $b$ with the coefficient of $x^2$."))],
             (f"{by(c)} дараалан хуваахад үлдэгдлүүд нь ээлжээр $d = {rat(d)}$, $c = {rat(e)}$, $b = {rat(b)}$ гарна.", f"Dividing by ${Y}$ again and again gives the remainders $d = {rat(d)}$, $c = {rat(e)}$, $b = {rat(b)}$ in turn."),
             (f"Баруун талыг {by(c)} хуваахад ямар үлдэгдэл гарах вэ? Ногдворыг дахин хуваагаарай.", f"What remainder does the right side leave on division by ${Y}$? Then divide the quotient again."), [same(sy(cs), f"(x-({c}))**3 + ({b})*(x-({c}))**2 + ({e})*(x-({c})) + ({d})")])


@Z_.kind("multi-step", 4, [(1, 4, 8), (3, 10, 14), (-2, 7, 7)])
def _(a, v, b):
    g = b - a
    r = max(t for t in range(10, 100) if (t - v) % g == 0)
    mult = max(t for t in range(10, 100) if t % g == 0)
    k = (r - v) // g
    dif = f"P({b}) - P({a})"
    return P(f"$P(x)$ олон гишүүнтийн бүх коэффициент бүхэл тоо, $P({a}) = {v}$. $P({b})$ нь хоёр оронтой натурал тоо бол түүний хамгийн их боломжит утгыг олоорой.", f"All the coefficients of the polynomial $P(x)$ are integers and $P({a}) = {v}$. $P({b})$ is a two-digit natural number. Find its largest possible value.",
             n(r), [(n(99), "any-value", (f"${dif}$ ялгавар {W(g, 'dat')} хуваагдах ёстой.", f"The difference ${dif}$ must be divisible by ${g}$.")), (n(mult), "remainder-forgotten", (f"{W(g, 'dat')} хуваагдах нь $P({b})$ өөрөө биш, ${dif}$ ялгавар.", f"It is not $P({b})$ itself but the difference ${dif}$ that is divisible by ${g}$.")), *[(n(r - j * g), "not-largest", ("Энэ утга боломжтой, гэхдээ хамгийн их нь биш.", "This value is possible, but it is not the largest.")) for j in (1, 2)]],
             (f"$P(x) = {br(a)}q(x) + {v}$, энд $q(x)$-ийн коэффициентүүд бүхэл тоо. Иймд $P({b}) = {g}q({b}) + {v}$. $q({b}) = {k}$ үед ${g} \\cdot {k} + {v} = {r}$, дараагийн утга нь ${r + g}$. $P(x) = {k}{br(a)} + {v}$ олон гишүүнт тохирно.", f"$P(x) = {br(a)}q(x) + {v}$, where the coefficients of $q(x)$ are integers. So $P({b}) = {g}q({b}) + {v}$. With $q({b}) = {k}$ this is ${g} \\cdot {k} + {v} = {r}$, and the next value is ${r + g}$. The polynomial $P(x) = {k}{br(a)} + {v}$ fits."),
             (f"$P(x) = {br(a)}q(x) + {v}$ тэнцэтгэлд $x = {b}$ орлуулаарай. $q(x)$-ийн коэффициентүүд ямар тоо вэ?", f"Put $x = {b}$ into $P(x) = {br(a)}q(x) + {v}$. What kind of numbers are the coefficients of $q(x)$?"), [f"Eq(Mod({r} - ({v}), {g}), 0)", f"{r} + {g} > 99", f"{r} <= 99"])


SQ = {2: ["1"], -2: ["-1"], 3: ["\\frac{3 - \\sqrt{5}}{2}", "\\frac{3 + \\sqrt{5}}{2}"], 4: ["2 - \\sqrt{3}", "2 + \\sqrt{3}"]}
SX = {2: ["1"], -2: ["-1"], 3: ["(3-sqrt(5))/2", "(3+sqrt(5))/2"], 4: ["2-sqrt(3)", "2+sqrt(3)"]}


@Z_.kind("multi-step", 4, [(2, 3), (-2, 4), (2, 4)])
def _(u, v):
    s, q = u + v, u * v + 2
    cs = [1, -s, q, -s, 1]
    neg = str(-u // 2)
    U = "x + \\frac{1}{x}"
    w = f"{pol([1, -s, q - 2], 'u')} = 0", f"x^2 {sg(-u)}x + 1 = 0", f"x^2 - {v}x + 1 = 0"
    return P(f"${pol(cs)} = 0$ тэгшитгэлийн бүх шийдийг яг утгаар нь олоорой.", f"Find the exact values of all the solutions of ${pol(cs)} = 0$.",
             xs(SQ[u] + SQ[v]), [(xs(SQ[u]), "missed", (f"${U}$ нийлбэрийн нөгөө утгаас бас шийд гарна.", f"The other value of ${U}$ gives solutions too.")), (xs([u, v]), "u-not-x", (f"Энэ нь ${U}$ нийлбэрийн утгууд. Одоо $x$-ийг олно.", f"Those are the values of ${U}$. Now find $x$.")),
                                 (xs([neg] + SQ[v]), "root-sign", (f"$x = {neg}$ үед зүүн талын утга тэг биш.", f"At $x = {neg}$ the left side is not zero."))],
             (f"$x \\ne 0$ тул $x^2$-д хуваана. $u = {U}$ гэвэл $x^2 + \\frac{{1}}{{x^2}} = u^2 - 2$. Тэгвэл ${w[0]}$, $u = {u}$ эсвэл $u = {v}$. Эндээс ${w[1]}$ ба ${w[2]}$ тэгшитгэлийг бодно.", f"Since $x \\ne 0$, divide by $x^2$. With $u = {U}$ we have $x^2 + \\frac{{1}}{{x^2}} = u^2 - 2$. Then ${w[0]}$, so $u = {u}$ or $u = {v}$. Now solve ${w[1]}$ and ${w[2]}$."),
             ("Коэффициентүүд хоёр талаасаа адилхан уншигдана. Тэгшитгэлийг $x^2$-д хуваагаад $u = x + \\frac{1}{x}$ гэж тэмдэглээрэй.", "The coefficients read the same from both ends. Divide by $x^2$ and put $u = x + \\frac{1}{x}$."), [f"Eq(expand({sy(cs)}.subs(x, {e})), 0)" for e in SX[u] + SX[v]])


@Z_.kind("multi-step", 4, [(1, 24), (-1, 24), (2, 360)])
def _(k, V):
    p = [k, k + 1, k + 2, k + 3]
    s = 2 * k + 3
    a, b = k * (k + 3), (k + 1) * (k + 2)  # outer and inner pair: x^2 + sx + a, x^2 + sx + b
    sol = [x for x in range(-20, 20) if (x + p[0]) * (x + p[1]) * (x + p[2]) * (x + p[3]) == V]
    us = [u for u in range(-60, 60) if (u + a) * (u + b) == V]
    good, bad = [u for u in us if s * s + 4 * u > 0], [u for u in us if s * s + 4 * u < 0]
    assert len(sol) == 2 and len(good) == len(bad) == 1
    mk = lambda ts: "".join(sorted((br(-t) for t in ts), key=lambda t: t != "x"))
    lhs = mk(p)
    pq = lambda c: pol([1, s, c])
    U = lambda c: f"(u {sg(c)})" if c else "u"
    w = f"{mk([p[0], p[3]])} = {pq(a)}", f"{mk([p[1], p[2]])} = {pq(b)}", f"{U(b) + U(a) if not b else U(a) + U(b)} = {V}"
    g, c = good[0], bad[0]
    return P(f"${lhs} = {V}$ тэгшитгэлийн бүх бодит шийдийг олоорой.", f"Find all the real solutions of ${lhs} = {V}$.",
             xs(sol), [(xs([max(sol)]), "missed", ("Бүх үржигдэхүүн сөрөг байхад ч үржвэр эерэг гарна.", "The product is positive also when all four factors are negative.")), (xs(sorted(-v for v in sol)), "root-sign", ("Олсон тоогоо тэгшитгэлд орлуулж шалгаарай. Тэмдэг нь солигдсон байна.", "Put your numbers into the equation. Their signs are changed.")), (xs(sorted(-t for t in p)), "zero-product", (f"Эдгээр $x$-д үржвэр $0$ болно, ${V}$ биш.", f"For these $x$ the product is $0$, not ${V}$."))],
             (f"${w[0]}$, ${w[1]}$. $u = {pol([1, s, 0])}$ гэвэл ${w[2]}$, эндээс $u = {g}$ эсвэл $u = {c}$. $u = {g}$ үед {xs(sol)}. $u = {c}$ үед бодит шийдгүй.",
              f"${w[0]}$ and ${w[1]}$. With $u = {pol([1, s, 0])}$ we get ${w[2]}$, so $u = {g}$ or $u = {c}$. $u = {g}$ gives {xs(sol)}, and $u = {c}$ gives no real solution."),
             ("Дөрвөн үржигдэхүүнийг хоёр хоёроор нь үржүүлээрэй. Хамгийн бага, хамгийн их хоёрыг хамтад нь авбал ямар ижил хэсэг гарах вэ?", "Multiply the four factors in pairs. Take the smallest with the largest. What part do the two results share?"), [f"Eq(({v}+({p[0]}))*({v}+({p[1]}))*({v}+({p[2]}))*({v}+({p[3]})), {V})" for v in sol] + [f"{s}**2 + 4*({c}) < 0"])


@Z_.kind("multi-step", 5, [([1, 1, 1], 4), ([1, -3, 1], 3), ([1, -2, 2], 3)])
def _(q, k):
    a, b = int(ev(q, 1)) ** k, int(ev(q, -1)) ** k
    r = (a + b) // 2
    w = f"f(1) = {par(ev(q, 1))}^{k} = {a}", f"f(-1) = {rat(ev(q, -1))}^{k} = {b}", f"\\frac{{{a} + {b}}}{{2}} = {r}"
    return P(f"$f(x) = ({pol(q)})^{k}$ олон гишүүнтийн хаалтыг нээж, стандарт хэлбэрт бичжээ. $x$-ийн тэгш зэргүүдийн коэффициент ба сул гишүүний нийлбэрийг олоорой.", f"The polynomial $f(x) = ({pol(q)})^{k}$ is expanded and written in standard form. Find the sum of the coefficients of the even powers of $x$ together with the constant term.",
             n(r), [(n(a), "all-coefficients", ("Энэ нь бүх коэффициентийн нийлбэр. Сондгой зэргийнх нь бас орсон байна.", "That is the sum of all the coefficients, the odd powers included.")), (n(a + b), "half-forgotten", ("$f(1) + f(-1)$ нийлбэрт хэрэгтэй коэффициент бүр хоёр удаа орно.", "In $f(1) + f(-1)$ every coefficient you want is counted twice.")),
                    (n(Q(a - b, 2)), "odd-powers", ("Энэ нь сондгой зэргүүдийн коэффициентийн нийлбэр.", "That is the sum of the coefficients of the odd powers."))],
             (f"${w[0]}$, ${w[1]}$. Нэмэхэд сондгой зэргүүдийн коэффициент хасагдаж, бусад нь хоёр удаа орно. Иймд ${w[2]}$.".replace(f"{a} + {b}", f"{a} + {b}"), f"${w[0]}$ and ${w[1]}$. In their sum the coefficients of the odd powers cancel and the others are counted twice. So ${w[2]}$."),
             ("$x = 1$ ба $x = -1$ гэж орлуулбал ямар нийлбэрүүд гарах вэ?", "What sums do you get for $x = 1$ and for $x = -1$?"), [f"Eq((expand({sy(q)}**{k}).subs(x, 1) + expand({sy(q)}**{k}).subs(x, -1))/2, {r})"])


PARTS = [A, B, C, D, E_, G_, M_, H, Z_]
