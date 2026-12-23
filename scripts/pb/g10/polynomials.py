# -*- coding: utf-8 -*-
"""Grade 10 · Polynomials and factoring.

Skill: read a polynomial (terms, degree, coefficients), add, subtract and
multiply polynomials, use the three short products, undo a product by factoring
completely, and use "a product is zero only when a factor is" to find zeros.
What goes wrong: the minus reaches only the first term of a bracket, the middle
term of a square is dropped, the sum and the product of the two numbers are
mixed up, the signs in the brackets are reversed, the common factor is
forgotten, one of the zeros is lost, the zero-product rule is used when the
right side is not zero.
Can do it: moves freely between a picture, an expanded and a factored form, and
picks the form that answers the question.
"""
from bank_kit import WHY, P, Part, big, curve, geo_fig, lin, par, plane, polygon, rat, seg, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "polynomials-and-factoring", "g10-po"
TITLE = ("Олон гишүүнт ба үржигдэхүүнд задлах", "Polynomials & Factoring")
BLURB = ("Олон гишүүнтийн зэрэг, коэффициентийг унших, нэмэх, хасах, үржүүлэх, хураангуй үржүүлэхийн адилтгал, үржигдэхүүн болгон задлах, үржвэр тэг байх чанараар тэгшитгэл бодох.",
         "Reading degree and coefficients, adding, subtracting and multiplying polynomials, special products, factoring completely, and solving with the zero-product property.")
MASTERY = {
    "skill": ("Олон гишүүнтийг нэмж, хасаж, үржүүлж, буцаагаад үржигдэхүүн болгон бүрэн задалж, задалсан хэлбэрээс нь тэг болгох утгуудыг олно.",
              "Add, subtract and multiply polynomials, factor them completely, and read from the factored form where they are zero."),
    "mistakes": [
        ("Хасах тэмдгийг хаалтны зөвхөн эхний гишүүнд хүргэх.", "Taking a minus only to the first term of a bracket."),
        ("$(a+b)^2$-ийн дунд гишүүнийг орхих.", "Dropping the middle term of $(a+b)^2$."),
        ("Задлахдаа нийлбэр ба үржвэрийг андуурах, хаалтан доторх тэмдгийг эсрэгээр бичих.", "Mixing up the sum and the product, or reversing the signs in the brackets."),
        ("Ерөнхий үржигдэхүүнийг хаалтны өмнө гаргахаа мартах.", "Forgetting to take out the common factor."),
        ("Үржвэр тэгтэй тэнцүү биш үед тэг үржвэрийн чанарыг хэрэглэх.", "Using the zero-product property when the product is not zero."),
    ],
    "canDo": ("Зураг, задалсан хэлбэр, үржигдэхүүн хэлбэрийн хооронд чөлөөтэй шилжиж, асуултад хариулахад тохирох хэлбэрийг өөрөө олно.",
              "Move freely between a picture, the expanded form and the factored form, and use the form that answers the question."),
}
WHY.update({
    "arith": ("Арга зөв байж болох ч тооцоонд алдаа гарчээ.", "The method may be right, but there is a slip in the arithmetic."),
    "first-term": ("Энэ нь хамгийн түрүүнд бичигдсэн гишүүнээс авсан тоо. Хамгийн их зэрэгтэй гишүүнийг олоорой.", "That number comes from the term written first. Find the term with the highest power."),
    "degree-not-coefficient": ("Энэ нь зэрэг. Зэрэгтэй гишүүний өмнөх тоог асууж байна.", "That is the degree. The number in front of that term is wanted."),
    "sign-lost": ("Нэг гишүүний тэмдгийг алдсан байна.", "The sign of one term was lost."),
    "square-sign": ("Сөрөг тооны квадрат эерэг байдгийг анхаараарай.", "The square of a negative number is positive."),
    "minus-first-only": ("Хасах тэмдэг хаалтан доторх гишүүн бүрд хүрэх ёстой.", "The minus must reach every term in the bracket."),
    "added-instead": ("Хасахын оронд нэмжээ.", "Added instead of subtracting."),
    "reversed-order": ("Хасах дарааллыг сольжээ.", "Subtracted in the wrong order."),
    "stopped-early": ("Энэ бол завсрын үр дүн. Асуусан зүйл хүртэл үргэлжлүүлээрэй.", "That is a result on the way. Go on to what was asked."),
    "no-middle": ("Дунд гишүүнийг орхижээ. Гишүүн бүрийг гишүүн бүрээр үржүүлнэ.", "The middle term is missing. Every term multiplies every term."),
    "half-middle": ("Дунд гишүүн $2ab$ байх ёстой, энд $ab$ гарчээ.", "The middle term should be $2ab$. Here it is $ab$."),
    "coefficient-not-squared": ("$x$-ийн өмнөх тоог мөн квадрат зэрэгт дэвшүүлнэ.", "The number in front of $x$ is squared too."),
    "one-term-only": ("Хаалтан доторх зөвхөн нэг гишүүнийг үржүүлжээ.", "Only one term of the bracket was multiplied."),
    "sum-not-product": ("Үржвэрийн оронд нийлбэрийг бодсон байна.", "The sum was used where the product is needed."),
    "right-product-wrong-sum": ("Үржвэр нь таарч байгаа ч нийлбэр нь таарахгүй байна.", "The product fits, but the sum does not."),
    "right-sum-wrong-product": ("Нийлбэр нь таарч байгаа ч үржвэр нь таарахгүй байна.", "The sum fits, but the product does not."),
    "signs-reversed": ("Тоонууд нь зөв, тэмдэг нь эсрэг байна.", "The numbers are right but the signs are reversed."),
    "common-factor-dropped": ("Хаалтны өмнө гаргасан тоог хариундаа бичихээ мартжээ.", "The number taken out in front was left out of the answer."),
    "one-root-lost": ("Шийдийн нэгийг орхижээ. Үржигдэхүүн бүрийг тэгтэй тэнцүүлнэ.", "One solution is missing. Set every factor equal to zero."),
    "zero-lost": ("$x = 0$ шийдийг орхижээ.", "The solution $x = 0$ was lost."),
    "swapped": ("Хоёр утгын байрыг сольжээ.", "The two values are swapped."),
    "wrong-idea": ("Энэ тайлбар энд тохирохгүй.", "That explanation does not fit here."),
})
# for an answer that is a number, not a row of terms
SIGN = ("Тэмдгийг алдсан байна. Дахин шалгаарай.", "The sign is wrong. Check it again.")


# ------------------------------------------------------------- helpers
def pol(cs, x="x"):
    """Coefficients, highest power first -> 3x^2 - 5x + 7."""
    out, n = "", len(cs) - 1
    for i, c in enumerate(map(Q, cs)):
        e = n - i
        if c == 0:
            continue
        v = "" if e == 0 else x if e == 1 else f"{x}^{e}"
        t = ("" if abs(c) == 1 and e else rat(abs(c))) + v
        out = f"{out} {'-' if c < 0 else '+'} {t}" if out else ("-" if c < 0 else "") + t
    return out or "0"


def sy(cs, x="x"):
    """The same polynomial for sympy."""
    n = len(cs) - 1
    return " + ".join(f"({c})*{x}**{n-i}" for i, c in enumerate(cs))


def mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def add(p, q, k=1):
    n = max(len(p), len(q))
    p, q = [0] * (n - len(p)) + list(p), [0] * (n - len(q)) + list(q)
    return [a + k * b for a, b in zip(p, q)]


def same(a, b):
    """a and b are one polynomial (or number) written two ways."""
    return f"Eq(expand(({a}) - ({b})), 0)"


def m(t):
    return f"${t}$"


def pm(cs, x="x"):
    return m(pol(cs, x))


def fac(p, q, x="x"):
    """(x + p)(x + q)"""
    if p == q:
        return f"({lin(1, p, x)})^2"
    if p == 0 or q == 0:
        return f"{x}({lin(1, p + q, x)})"
    return f"({lin(1, p, x)})({lin(1, q, x)})"


def roots(*rs, x="x"):
    rs = [rat(r) if not isinstance(r, str) else r for r in rs]
    return tuple(w.join(f"${x} = {r}$" for r in rs) for w in (" эсвэл ", " or "))


def uni(t):
    """Maths as plain text for a label in a drawing."""
    return t.replace("^2", "²").replace("^3", "³").replace("-", "−")


def drawing(pts, objects, texts=(), height=170):
    """geo_fig with words written at chosen spots: texts = [(x, y, "x²"), …].
    A label is drawn a little way from its segment, away from the middle of all the points;
    each spot is corrected for that so the word lands where it was asked for."""
    pts = {k: (float(a), float(b)) for k, (a, b) in pts.items()}
    place = {i: (x, y, 0, -1) for i, (x, y, _) in enumerate(texts)}
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = min(320 / (max(xs) - min(xs) + 2.4), height / (max(ys) - min(ys) + 2.4))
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


def grid_rect(cols, rows, cells, tops=(), lefts=(), height=170, shade=()):
    """A rectangle cut into cols x rows; cells[r][c] is a label, top row first."""
    X, Y = [0], [0]
    for w in cols:
        X.append(X[-1] + w)
    for h in rows:
        Y.append(Y[-1] - h)
    pts = {f"p{r}{c}": (X[c], Y[r]) for r in range(len(Y)) for c in range(len(X))}
    n, k = len(rows), len(cols)
    O = [polygon(f"p{r}{c}", f"p{r}{c+1}", f"p{r+1}{c+1}", f"p{r+1}{c}", fill=True) for r, c in shade]
    O += [seg(f"p{r}0", f"p{r}{k}") for r in range(1, n + 1)] + [seg(f"p0{c}", f"p{n}{c}") for c in range(1, k + 1)]
    O += [seg(f"p0{c}", f"p0{c+1}", tops[c] if c < len(tops) else None) for c in range(k)]
    O += [seg(f"p{r}0", f"p{r+1}0", lefts[r] if r < len(lefts) else None) for r in range(n)]
    T = [((X[c] + X[c + 1]) / 2, (Y[r] + Y[r + 1]) / 2, cells[r][c]) for r in range(n) for c in range(k) if cells[r][c]]
    return drawing(pts, O, T, height)


def parabola(f, x, y, points=(), **kw):
    return plane(x=x, y=y, paths=curve(f, x, y), points=list(points), **kw)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Олон гишүүнтийг унших", "Reading a polynomial"),
         ("Зэрэг, коэффициент, утгыг асуусан ёсоор бичнэ.", "Give the degree, a coefficient or a value, as asked."),
         ("Олон гишүүнтийн зэрэг, коэффициентийг нэрлэж, утгыг бодох.", "Name the degree and coefficients of a polynomial and find its values."),
         ("Гишүүдийг зэрэг нь буурах дарааллаар бичээд уншина.", "Write the terms by falling power, then read."))


@A.kind("direct", 1, [("5x - 2x^4 + 1", "5*x - 2*x**4 + 1", -2, 5, 4), ("7 - x^3 + 6x^2", "7 - x**3 + 6*x**2", -1, 7, 3), ("8x^2 + 3x^5 - 9", "8*x**2 + 3*x**5 - 9", 3, 8, 5)])
def _(t, s, a, first, n):
    return P(f"${t}$ олон гишүүнтийн тэргүүлэх коэффициентийг бичээрэй.", f"Write the leading coefficient of ${t}$.",
             m(a), [(m(first), "first-term"), (m(n), "degree-not-coefficient"), (m(-a), "sign-lost", SIGN)],
             (f"Хамгийн их илтгэгч нь ${n}$. $x^{n}$ агуулсан гишүүний өмнөх тоо ${a}$.", f"The highest power is ${n}$. The number in front of $x^{n}$ is ${a}$."),
             ("Хамгийн их илтгэгчтэй гишүүнийг тэмдэгтэй нь хамт олоорой.", "Find the term with the highest power, together with its sign."), [f"Eq(LC({s}), {a})", f"Eq(degree({s}), {n})"])


@A.kind("figure", 1, [(2, 3, 4), (1, 5, 2), (3, 2, 6)])
def _(a, b, c):
    pts, O, x, n = {}, [], 0.0, 0

    def box(w, h, l=None, u=None):
        nonlocal x, n
        q = [f"{s}{n}" for s in "abcd"]
        pts.update({q[0]: (x, 0), q[1]: (x + w, 0), q[2]: (x + w, h), q[3]: (x, h)})
        O.extend([seg(q[3], q[0], l), seg(q[0], q[1], u), seg(q[1], q[2]), seg(q[2], q[3])])
        n += 1
        x += w + 0.45
    for i in range(a):
        box(3, 3, None, "x")
    pts_left = ("d0", "a0")
    O[0] = seg(*pts_left, "x")
    for i in range(b):
        box(0.8, 3, None, "1")
    for i in range(c):
        box(0.8, 0.8, None, "1")
    return P("Зурагт $x$ талтай квадрат, $x$ ба $1$ талтай тэгш өнцөгт, $1$ талтай квадратууд байна. Бүх дүрсийн нийт талбайг олон гишүүнтээр бичээрэй.",
             "The picture shows squares of side $x$, rectangles with sides $x$ and $1$, and squares of side $1$. Write the total area of all the shapes as a polynomial.",
             pm([a, b, c]), [(pm([b, a, c]), "swapped", ("Том квадратын талбай $x^2$, тэгш өнцөгтийнх $x$.", "The area of a large square is $x^2$ and of a rectangle $x$.")),
                             (m(f"{a+b+c}x^2"), "wrong-idea", ("Өөр зэрэгтэй гишүүдийг нэгтгэж болохгүй.", "Terms with different powers do not combine.")),
                             (pm([a + b, c]), "wrong-idea", ("Том квадратын талбай $x$ биш, $x^2$.", "The area of a large square is $x^2$, not $x$."))],
             (f"$x^2$ талбайтай дүрс ${a}$, $x$ талбайтай нь ${b}$, $1$ талбайтай нь ${c}$ ширхэг: ${pol([a, b, c])}$.", (f"There is $1$ shape of area $x^2$, and there are" if a == 1 else f"There are ${a}$ shapes of area $x^2$,") + f" ${b}$ of area $x$ and ${c}$ of area $1$: ${pol([a, b, c])}$."),
             ("Дүрс бүрийн талбайг олоод, ижил дүрсүүдийг тоолоорой.", "Find the area of each shape, then count equal shapes."), [same(f"{a}*x*x + {b}*x*1 + {c}*1*1", sy([a, b, c]))],
             fig=geo_fig(pts, O, height=130))


@A.kind("direct", 2, [([2, -3, 1], -2), ([3, 4, -5], -1), ([-1, 5, 2], -3)])
def _(p, x):
    a, b, c = p
    v = a * x * x + b * x + c
    lead = ((f"$-x^2$ илэрхийлэлд зөвхөн $x$-ийг квадрат зэрэгт дэвшүүлнэ: $-({x})^2 = {-x*x}$.", f"In $-x^2$ only $x$ is squared: $-({x})^2 = {-x*x}$."),) if a == -1 else ()
    return P(f"$x = {x}$ үед ${pol(p)}$ олон гишүүнтийн утгыг олоорой.", f"Find the value of ${pol(p)}$ when $x = {x}$.",
             m(v), [(m(-a * x * x + b * x + c), "square-sign", *lead), (m(a * x * x - b * x + c), "sign-lost", SIGN), (m(v - c), "stopped-early", ("Сул гишүүнийг нэмээгүй байна.", "The constant term was not added.")), (m(v + 2 * a), "arith")],
             (f"${rat(a)} \\cdot ({x})^2 {'+' if b > 0 else '-'} {abs(b)} \\cdot ({x}) {sg(c)} = {a*x*x} {sg(b*x)} {sg(c)} = {v}$.",) * 2,
             ("$x$-ийн оронд сөрөг тоог хаалттай нь тавиарай.", "Put the negative number in brackets."), [f"Eq(({sy(p)}).subs(x, {x}), {v})"])


@A.kind("open", 2, [(4, -2, 5, 2, 7), (3, 1, -6, 1, 4), (5, 3, -1, 3, -8)])
def _(n, a, b, k, c):
    cs = [0] * (n + 1)
    cs[0], cs[n - k], cs[n] = a, b, c
    w1, w2, w3 = list(cs), list(cs), list(cs)
    w1[0], w1[n] = c, a
    w2[0] = -a
    w3[n - k] = 0
    term = pol([b] + [0] * k)
    return P(f"Олон гишүүнтийн зэрэг нь ${n}$, тэргүүлэх коэффициент нь ${a}$, сул гишүүн нь ${c}$, үлдсэн ганц гишүүн нь ${term}$. Олон гишүүнтийг бичээрэй.",
             f"A polynomial has degree ${n}$, leading coefficient ${a}$ and constant term ${c}$. Its only other term is ${term}$. Write the polynomial.",
             pm(cs), [(pm(w1), "swapped", ("Тэргүүлэх коэффициент ба сул гишүүнийг сольжээ.", "The leading coefficient and the constant term are swapped.")), (pm(w2), "sign-lost"), (pm(w3), "stopped-early", (f"${term}$ гишүүнийг орхижээ.", f"The term ${term}$ was left out."))],
             (f"Тэргүүлэх гишүүн нь ${pol([a] + [0]*n)}$. Дараа нь ${term}$, эцэст нь ${c}$ гэж бичнэ.", f"The leading term is ${pol([a] + [0]*n)}$. Then come ${term}$ and the constant ${c}$."),
             ("Тэргүүлэх гишүүнээс эхэлж бичээрэй.", "Begin with the leading term."), [f"Eq(degree({sy(cs)}), {n})", f"Eq(LC({sy(cs)}), {a})", f"Eq(({sy(cs)}).subs(x, 0), {c})", f"Eq(({sy(cs)}).coeff(x, {k}), {b})"])


@A.kind("reverse", 2, [(3, 2, -4, 14), (2, -1, 5, 11), (1, -3, 2, 20)])
def _(a, x, c, v):
    k = Q(v - a * x * x - c, x)
    e = f"{pol([a, 0, 0])} + kx {sg(c)}"
    return P(f"$x = {x}$ үед ${e}$ олон гишүүнтийн утга ${v}$ байна. $k$-г олоорой.", f"When $x = {x}$, the value of ${e}$ is ${v}$. Find $k$.",
             m(k), [(m(-k), "sign-lost", SIGN), (m(k * x), "stopped-early", (f"Энэ нь $kx$-ийн утга. $x = {x}$ тоонд хуваах үлджээ.", f"That is the value of $kx$. It still has to be divided by $x = {x}$.")), (m(v - a - c), "wrong-idea", ("$x$-ийн утгыг орлуулаагүй байна.", "The value of $x$ was not substituted.")), (m(k + 1), "arith"), (m(k - 1), "arith")],
             (f"${a*x*x} + k \\cdot ({x}) {sg(c)} = {v}$, эндээс $k \\cdot ({x}) = {k*x}$, $k = {k}$.".replace(f"({x})", par(x)), f"${a*x*x} + k \\cdot ({x}) {sg(c)} = {v}$, so $k \\cdot ({x}) = {k*x}$ and $k = {k}$.".replace(f"({x})", par(x))),
             ("$x$-ийн утгыг орлуулбал $k$-тай шугаман тэгшитгэл гарна.", "Substituting $x$ leaves a linear equation in $k$."), [f"Eq({a}*({x})**2 + ({k})*({x}) + ({c}), {v})"])


@A.kind("explain", 2, [("\\frac{5}{x} + 2x", ("$x$ хуваарьт байна", "$x$ is in the denominator"), ("$x$-д хуваах үйлдэл", "dividing by $x$")), ("3\\sqrt{x} - 4", ("$x$ язгуур дор байна", "$x$ is under a root"), ("$x$-ээс язгуур гаргах үйлдэл", "taking a root of $x$")),
                       ("x^{-2} + 7", ("$x$-ийн илтгэгч сөрөг байна", "the power of $x$ is negative"), ("$x$-ийн сөрөг зэрэг", "a negative power of $x$"))])
def _(e, why, op):
    return P(f"${e}$ илэрхийлэл олон гишүүнт мөн үү? Шалтгааныг бичээрэй.", f"Is ${e}$ a polynomial? Give the reason.",
             (f"Үгүй, {why[0]}", f"No, {why[1]}"),
             [(("Тийм, хоёр гишүүнтэй", "Yes, it has two terms"), "wrong-idea", ("Гишүүний тоо хангалтгүй. $x$-ийн илтгэгч бүрийг шалгаарай.", "The number of terms is not enough. Check every power of $x$.")),
              (("Тийм, $x$ ба тоо хоёулаа байна", "Yes, it has both $x$ and numbers"), "wrong-idea", ("$x$ ба тоо байх нь хангалтгүй. $x$-тэй ямар үйлдэл хийснийг хараарай.", "Having $x$ and numbers is not enough. Look at what is done to $x$.")), (("Тийм, нэг л хувьсагчтай", "Yes, it has just one variable"), "wrong-idea", ("Хувьсагчийн тоо үүнийг шийдэхгүй. $x$-ийн илтгэгчийг хараарай.", "The number of variables does not settle this. Look at the power of $x$."))],
             (f"Олон гишүүнтэд $x$-ийн илтгэгч $0, 1, 2, 3$ гэх мэт сөрөг биш бүхэл тоо байна. {op[0]} олон гишүүнтэд байдаггүй.".replace(f". {op[0]}", ". " + op[0][0].upper() + op[0][1:]), f"In a polynomial the powers of $x$ are $0, 1, 2, 3$ and so on, whole and not negative. It never contains {op[1]}."),
             ("$x$-ийн илтгэгч бүр сөрөг биш бүхэл тоо мөн үү?", "Is every power of $x$ a whole number that is not negative?"), None)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нэмэх ба хасах", "Adding and subtracting"),
         ("Төсөөтэй гишүүдийг нэгтгэж, хариуг хамгийн хураангуй хэлбэрээр бичнэ.", "Combine like terms and write the shortest form."),
         ("Олон гишүүнтийг нэмэх, хасах, дутуу олон гишүүнтийг олох.", "Add and subtract polynomials and find a missing one."),
         ("Хасахдаа хаалтан доторх гишүүн бүрийн тэмдгийг өөрчилнө.", "When subtracting, change the sign of every term in the bracket."))


@B.kind("direct", 1, [([3, -2, 5], [1, 4, -1]), ([5, 2, -3], [3, -4, 1]), ([1, 0, -7], [4, -3, -2])])
def _(p, q):
    r = add(p, q, -1)
    return P(f"$({pol(p)}) - ({pol(q)})$ илэрхийллийг хялбарчлаарай.", f"Simplify $({pol(p)}) - ({pol(q)})$.",
             pm(r), [(pm([r[0], p[1] + q[1], p[2] + q[2]]), "minus-first-only"), (pm(add(p, q)), "added-instead"), (pm([r[0], r[1], p[2] + q[2]]), "sign-lost")],
             (f"Хаалтыг нээвэл ${pol(p)} {pol([-c for c in q]) if q[0] < 0 else '- ' + pol([-c for c in q])[1:]}$. Төсөөтэй гишүүдийг нэгтгэвэл ${pol(r)}$.", f"Open the brackets: ${pol(p)} {pol([-c for c in q]) if q[0] < 0 else '- ' + pol([-c for c in q])[1:]}$. Combine like terms: ${pol(r)}$."),
             ("Хоёр дахь хаалтны гишүүн бүрийн тэмдэг солигдоно.", "Every sign in the second bracket changes."), [same(f"({sy(p)}) - ({sy(q)})", sy(r))])


@B.kind("reverse", 2, [([1, -4, 3], [3, 1, -2]), ([2, 5, -1], [1, 5, 6]), ([4, 0, -3], [4, -2, 5])])
def _(p, q):
    r = add(q, p, -1)
    return P(f"${pol(p)}$ дээр ямар олон гишүүнт нэмбэл ${pol(q)}$ гарах вэ?", f"What polynomial must be added to ${pol(p)}$ to get ${pol(q)}$?",
             pm(r), [(pm([-c for c in r]), "reversed-order"), (pm(add(p, q)), "added-instead"), (pm([r[0], r[1], q[2] + p[2]]), "sign-lost")],
             (f"Нийлбэрээс мэдэгдэж байгаа нэмэгдэхүүнийг хасна: $({pol(q)}) - ({pol(p)}) = {pol(r)}$.", f"Take the known part from the total: $({pol(q)}) - ({pol(p)}) = {pol(r)}$."),
             ("Тоон дээр адил: $5$ дээр хэдийг нэмбэл $12$ гарах вэ?", "Think of numbers: what is added to $5$ to get $12$?"), [same(f"({sy(p)}) + ({sy(r)})", sy(q))])


@B.kind("figure", 2, [((3, 2), (2, 5)), ((4, 1), (2, 3)), ((5, -2), (3, 4))])
def _(w, h):
    r = [2 * (w[0] + h[0]), 2 * (w[1] + h[1])]
    f = lambda a, b: pm([a * w[0] + b * h[0], a * w[1] + b * h[1]])
    fig = geo_fig({"a": (0, 0), "b": (8, 0), "c": (8, 2.4), "d": (4.6, 2.4), "e": (4.6, 5), "f": (0, 5)},
                  [seg("a", "b", uni(pol(w))), seg("b", "c"), seg("c", "d"), seg("d", "e"), seg("e", "f"), seg("f", "a", uni(pol(h)))], height=160)
    return P("Дүрсийн бүх өнцөг тэгш. Зурагт хамгийн урт хоёр талыг нь өгчээ. Периметрийг олоод хялбарчлаарай.", "All the corners of the shape are right angles. Only its two longest sides are given. Find the perimeter and simplify.",
             pm(r), [(f(1, 1), "stopped-early", ("Энэ нь хоёр талын нийлбэр. Периметр үүнээс хоёр дахин их.", "That is the sum of two sides. The perimeter is twice as long.")), (f(2, 1), "one-term-only", ("Босоо талуудыг ганц удаа тоолжээ.", "The vertical sides were counted only once.")), (f(1, 2), "one-term-only", ("Хэвтээ талуудыг ганц удаа тоолжээ.", "The horizontal sides were counted only once."))],
             (f"Дээд талын хэвтээ хоёр хэрчим нийлээд ${pol(w)}$, баруун талын босоо хоёр хэрчим нийлээд ${pol(h)}$ болно. $2({pol(w)}) + 2({pol(h)}) = {pol(r)}$.", f"The two upper horizontal pieces add to ${pol(w)}$ and the two vertical pieces on the right add to ${pol(h)}$. $2({pol(w)}) + 2({pol(h)}) = {pol(r)}$."),
             ("Дээд талын хоёр хэвтээ хэрчмийн нийлбэр юутай тэнцүү вэ?", "What do the two upper horizontal pieces add up to?"), [same(f"2*({sy(w)}) + 2*({sy(h)})", sy(r))], fig=fig)


@B.kind("modelling", 2, [(40, 1, 12, 30), (50, 2, 18, 40), (60, 1, 25, 90)])
def _(a, b, c, d):
    I, C = f"{a}x - {pol([b, 0, 0])}", lin(c, d)
    return P(f"Гутал засварын газар өдөрт $x$ гутал засвал ${I}$ мянган төгрөгийн орлоготой, ${C}$ мянган төгрөгийн зардалтай. Ашгийг олон гишүүнтээр бичээрэй.",
             f"A shoe repair shop that mends $x$ shoes a day earns ${I}$ thousand tugriks and spends ${C}$ thousand tugriks. Write the profit as a polynomial.",
             pm([-b, a - c, -d]), [(pm([-b, a - c, d]), "minus-first-only"), (pm([-b, a + c, d]), "added-instead"), (pm([b, c - a, d]), "reversed-order")],
             (f"Ашиг бол орлогоос зардлыг хассан ялгавар: ${I} - ({C}) = {pol([-b, a-c, -d])}$.", f"Profit is income minus cost: ${I} - ({C}) = {pol([-b, a-c, -d])}$."),
             ("Зардлыг хаалттай нь хасаарай.", "Subtract the cost in brackets."), [same(f"({a}*x - {b}*x**2) - ({c}*x + {d})", sy([-b, a - c, -d]))])


@B.kind("compare", 2, [("4x^3 + 2x^2 - 1", "-4x^3 + x + 6", [4, 2, 0, -1], [-4, 0, 1, 6], 2, 1), ("x^5 - 3x + 2", "5x^4 - x^5", [1, 0, 0, 0, -3, 2], [-1, 5, 0, 0, 0, 0], 4, 1), ("2x^4 + x^3", "3x - x^3 - 2x^4", [2, 1, 0, 0, 0], [-2, -1, 0, 3, 0], 1, 3)])
def _(s, t, p, q, d, w):
    r, n = add(p, q), len(p) - 1
    gone = [f"$x^{n - i}$" for i, (u, v) in enumerate(zip(p, q)) if u and u == -v]  # every power that cancels
    return P(f"$P(x) = {s}$, $Q(x) = {t}$. $P(x) + Q(x)$ нийлбэрийн зэрэг хэд вэ?", f"$P(x) = {s}$ and $Q(x) = {t}$. What is the degree of the sum $P(x) + Q(x)$?",
             m(d), [(m(n), "wrong-idea", (f"$x^{n}$ агуулсан гишүүд нийлээд тэг болно.", f"The $x^{n}$ terms add up to zero.")), (m(2 * n), "wrong-idea", ("Зэргүүдийг нэмэх нь үржвэрт хамаатай. Энд нийлбэр байна.", "Degrees add for a product. This is a sum.")), (m(w), "arith", ("Нийлбэрийг хялбарчлаад хамгийн их илтгэгчийг нь дахин хараарай.", "Simplify the sum and look again for its highest power."))],
             (f"$P(x) + Q(x) = {pol(r)}$. {' ба '.join(gone)} агуулсан гишүүд хорогдсон тул зэрэг нь ${d}$.", f"$P(x) + Q(x) = {pol(r)}$. The {' and '.join(gone)} terms cancel, so the degree is ${d}$."),
             ("Эхлээд нийлбэрийг хялбарчлаарай.", "Simplify the sum first."), [f"Eq(degree(expand(({sy(p)}) + ({sy(q)}))), {d})"])


@B.kind("reverse", 3, [(2, 3, 3, -4, -1, 4), (4, -1, -2, 6, 5, 2), (1, 6, 5, 2, 3, -7)])
def _(p, q, r, s, c, d):
    a, b = r + p, q - s
    L = f"(ax^2 {'+' if q > 0 else '-'} {'' if abs(q) == 1 else abs(q)}x {sg(c)}) - ({pol([p, 0, 0])} + bx {sg(d)})"
    v = lambda x, y: m(f"a = {x},\\ b = {y}")
    return P(f"${L} = {pol([r, s, c-d])}$ тэнцэтгэл $x$-ийн бүх утгад үнэн. $a$ ба $b$-г олоорой.", f"${L} = {pol([r, s, c-d])}$ is true for every $x$. Find $a$ and $b$.",
             v(a, b), [(v(a, -b), "sign-lost", SIGN), (v(r - p, b), "reversed-order", (f"$x^2$-ын коэффициентүүд: $a - {p} = {r}$.", f"Coefficients of $x^2$: $a - {p} = {r}$.")), (v(b, a), "swapped"), (v(a, q + s), "minus-first-only")],
             (f"$x^2$-ын коэффициентүүд: $a - {p} = {r}$, $a = {a}$. $x$-ийн коэффициентүүд: ${q} - b = {s}$, $b = {b}$.", f"Coefficients of $x^2$: $a - {p} = {r}$, so $a = {a}$. Coefficients of $x$: ${q} - b = {s}$, so $b = {b}$."),
             ("Хоёр талын ижил зэргийн коэффициентүүдийг тэнцүүлээрэй.", "Match the coefficients of the same power on both sides."), [same(f"({a}*x**2 + ({q})*x + ({c})) - ({p}*x**2 + ({b})*x + ({d}))", sy([r, s, c - d]))])


@B.kind("figure", 3, [([0, 1, 2], [0, 2, -1], [1, 0, 3]), ([0, 2, 1], [0, 1, 3], [1, -1, 0]), ([1, 0, 1], [0, 3, 0], [0, 1, -4])])
def _(a, b, c):
    M, N = add(a, b), add(b, c)
    T = add(M, N)
    w, h = 4.4, 1.7
    pts, O, X = {}, [], []
    for r, n in enumerate((3, 2, 1)):
        for i in range(n):
            x, y, k = (r / 2 + i) * w, r * h, f"{r}{i}"
            pts.update({f"a{k}": (x, y), f"b{k}": (x + w, y), f"c{k}": (x + w, y + h), f"d{k}": (x, y + h)})
            O.append(polygon(f"a{k}", f"b{k}", f"c{k}", f"d{k}"))
            t = {"00": pol(a), "02": "?", "10": pol(M), "20": pol(T)}.get(k)
            if t:
                X.append((x + w / 2, y + h / 2, uni(t)))
    return P("Хоёр зэргэлдээ нүдний нийлбэрийг тэдний дээрх нүдэнд бичдэг. «?» тэмдэгтэй нүдний олон гишүүнтийг олоорой.", "Each block is the sum of the two blocks it stands on. Find the polynomial in the block marked “?”.",
             pm(c), [(pm(N), "stopped-early", ("Энэ нь дунд эгнээний баруун нүд. Дахиад нэг алхам үлджээ.", "That is the right block of the middle row. One more step is left.")), (pm(b), "stopped-early", ("Энэ нь доод эгнээний дунд нүд.", "That is the middle block of the bottom row.")), (pm(add(T, a, -1)), "wrong-idea", ("Орой дахь нүд дунд эгнээний хоёр нүдний нийлбэр.", "The top block is the sum of the two blocks in the middle row."))],
             (f"Доод эгнээний дунд нүд: $({pol(M)}) - ({pol(a)}) = {pol(b)}$. Дунд эгнээний баруун нүд: $({pol(T)}) - ({pol(M)}) = {pol(N)}$. Эндээс $({pol(N)}) - ({pol(b)}) = {pol(c)}$.", f"Middle block of the bottom row: $({pol(M)}) - ({pol(a)}) = {pol(b)}$. Right block of the middle row: $({pol(T)}) - ({pol(M)}) = {pol(N)}$. So $({pol(N)}) - ({pol(b)}) = {pol(c)}$."),
             ("Хоосон нүднүүдийг эхлээд нөхөөрэй. Доод эгнээний дунд нүднээс эхлээрэй.", "Fill the empty blocks first, starting with the middle of the bottom row."), [same(f"({sy(M)}) - ({sy(a)})", sy(b)), same(f"({sy(T)}) - ({sy(M)}) - ({sy(b)})", sy(c))], fig=drawing(pts, O, X, 170))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Үржүүлэх", "Multiplying"),
         ("Гишүүн бүрийг гишүүн бүрээр үржүүлээд, төсөөтэй гишүүдийг нэгтгэнэ.", "Multiply every term by every term, then combine like terms."),
         ("Олон гишүүнтийг үржүүлэх, талбайн зургаар шалгах.", "Multiply polynomials and check with an area picture."),
         ("Тэгш өнцөгтийг хэсэг болгон хувааж, хэсэг бүрийн талбайг нэмнэ.", "Cut a rectangle into parts and add the areas of the parts."))


@C.kind("direct", 1, [(-2, 3, -5), (-3, 2, 4), (5, -1, 6)])
def _(k, a, b):
    return P(f"${k}x({lin(a, b)})$ илэрхийллийн хаалтыг нээгээрэй.", f"Expand ${k}x({lin(a, b)})$.",
             pm([k * a, k * b, 0]), [(pm([k * a, 0, b]), "one-term-only"), (pm([k * a, -k * b, 0]), "sign-lost"), (pm([k * a, k * b]), "wrong-idea", ("$x$-ийг $x$-ээр үржүүлбэл $x^2$ гарна.", "$x$ times $x$ is $x^2$."))],
             (f"${k}x \\cdot {par(a)}x = {k*a}x^2$, ${k}x \\cdot {par(b)} = {k*b}x$.".replace("\\cdot 1x", "\\cdot x").replace("(-1)x", "(-x)"),) * 2,
             ("Хаалтан доторх хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "Multiply both terms in the bracket."), [same(f"{k}*x*({sy([a, b])})", sy([k * a, k * b, 0]))])


@C.kind("direct", 1, [(4, -6), (-3, -7), (-2, 9)])
def _(a, b):
    s, p = a + b, a * b
    return P(f"${fac(a, b)}$ илэрхийллийн хаалтыг нээж хялбарчлаарай.", f"Expand and simplify ${fac(a, b)}$.",
             pm([1, s, p]), [(pm([1, 0, p]), "no-middle"), (pm([1, -s, p]), "sign-lost"), (pm([1, p, s]), "swapped", ("Дунд гишүүнд нийлбэр, төгсгөлд үржвэр байна.", "The sum goes in the middle and the product at the end."))],
             (f"$x^2 {sg(b)}x {sg(a)}x {sg(p)} = {pol([1, s, p])}$.",) * 2,
             ("Дөрвөн үржвэр гарна. Дундах хоёрыг нь нэгтгээрэй.", "There are four products. Combine the two middle ones."), [same(f"(x + ({a}))*(x + ({b}))", sy([1, s, p]))])


@C.kind("figure", 2, [(("2x^2", "6x", "5x", "?"), "15", [("11x", "sum-not-product"), ("30", "arith", ("Энэ нь зөвхөн $6 \\cdot 5$. Зүүн дээд хэсгийн $2$-ыг тооцоогүй байна.", "That is only $6 \\cdot 5$. The $2$ in the top left part was ignored.")), ("15x", "wrong-idea", ("Үлдсэн хэсгийн хоёр тал хоёулаа тоо.", "Both sides of the last part are numbers."))], (["x", "3"], ["2x", "5"])),
                         (("x^2", "7x", "?", "28"), "4x", [("4", "stopped-early", ("Энэ нь хэсгийн нэг тал. Талбайг асууж байна.", "That is one side of the part. The area is wanted.")), ("21", "wrong-idea", ("Талбайг хасаж олохгүй. Талуудыг нь олоорой.", "Subtracting areas does not help. Find the sides.")), ("28x", "arith")], (["x", "7"], ["x", "4"])),
                         (("3x^2", "6x", "4x", "?"), "8", [("10x", "sum-not-product"), ("24", "arith", ("Энэ нь зөвхөн $6 \\cdot 4$. Зүүн дээд хэсгийн $3$-ыг тооцоогүй байна.", "That is only $6 \\cdot 4$. The $3$ in the top left part was ignored.")), ("8x", "wrong-idea", ("Үлдсэн хэсгийн хоёр тал хоёулаа тоо.", "Both sides of the last part are numbers."))], (["x", "2"], ["3x", "4"]))])
def _(cells, ans, wrong, sides):
    (t1, t2), (l1, l2) = sides
    ex = lambda t: t.replace("x", "*x").lstrip("*").replace("^", "**")
    full = [ans if c == "?" else c for c in cells]
    return P("Тэгш өнцөгтийг дөрвөн тэгш өнцөгт хэсэгт хуваажээ. Гурвынх нь талбайг бичсэн. «?» хэсгийн талбайг олоорой.", "A rectangle is cut into four smaller rectangles. The areas of three are written. Find the area of the part marked “?”.",
             m(ans), [(m(w[0]), *w[1:]) for w in wrong],
             (f"Дээд талын хоёр хэсэг ${t1}$, ${t2}$ өргөнтэй, зүүн талын хоёр хэсэг ${l1}$, ${l2}$ өндөртэй байж болно. Үлдсэн хэсэг: ${ans}$.", f"The columns can be ${t1}$ and ${t2}$ wide and the rows ${l1}$ and ${l2}$ high. The missing part is ${ans}$."),
             ("Зэргэлдээ хоёр хэсэг нэг ижил талтай. Тэр талыг нь олоорой.", "Two neighbouring parts share a side. Find that side."), [same(f"({ex(full[0])})*({ex(full[3])})", f"({ex(full[1])})*({ex(full[2])})"), same(f"({ex(t1)})*({ex(l1)})", ex(full[0])), same(f"({ex(t2)})*({ex(l2)})", ex(full[3]))],
             fig=grid_rect((3.4, 2.4), (2.4, 1.7), [[uni(cells[0]), uni(cells[1])], [uni(cells[2]), uni(cells[3])]], height=170))


@C.kind("figure", 2, [(6, 4), (8, 2), (5, 3)])
def _(a, b):
    r = [a + b, a * b]
    fig = geo_fig({"a": (0, 0), "b": (8, 0), "c": (8, 5.6), "d": (0, 5.6), "e": (2.4, 1.4), "f": (5.4, 1.4), "g": (5.4, 4.4), "h": (2.4, 4.4)},
                  [polygon("a", "b", "c", "d", fill=True), polygon("e", "f", "g", "h", fill="paper"), seg("a", "b", f"x + {a}"), seg("d", "a", f"x + {b}"), seg("e", "f", "x"), seg("h", "e", "x")], height=170)
    return P("Тэгш өнцөгт цэцэрлэгийн дундах квадрат нь усан сан. Будсан хэсэг зүлэгтэй. Зүлэгний талбайг олоод хялбарчлаарай.", "A rectangular garden has a square pool in it. The shaded part is grass. Find the area of the grass and simplify.",
             pm(r), [(pm([1, a + b, a * b]), "stopped-early", ("Усан сангийн талбайг хасаагүй байна.", "The area of the pool was not subtracted.")), (m(a * b), "no-middle"), (pm([a + b, 0]), "sign-lost", ("Сул гишүүнийг орхижээ.", "The constant term was left out."))],
             (f"$(x + {a})(x + {b}) - x^2 = {pol([1, a+b, a*b])} - x^2 = {pol(r)}$.",) * 2,
             ("Том тэгш өнцөгтийн талбайгаас усан сангийн талбайг хасна.", "Take the area of the pool from the area of the whole garden."), [same(f"(x + {a})*(x + {b}) - x**2", sy(r))], fig=fig)


@C.kind("reverse", 2, [(3, -2), (-4, 3), (-2, -8)])
def _(a, s):
    k = s - a
    return P(f"$({lin(1, a)})(x + k)$ үржвэрийг стандарт хэлбэрт бичихэд $x$-ийн коэффициент ${s}$ болно. Сул гишүүнийг олоорой.", f"When $({lin(1, a)})(x + k)$ is written in standard form, the coefficient of $x$ is ${s}$. Find the constant term.",
             m(a * k), [(m(k), "stopped-early", ("Энэ нь $k$. Сул гишүүн нь хоёр тооны үржвэр.", "That is $k$. The constant term is the product of the two numbers.")), (m(-a * k), "sign-lost", SIGN), (m(a * s), "wrong-idea", ("$x$-ийн коэффициент бол $k$ биш, хоёр тооны нийлбэр.", "The coefficient of $x$ is the sum of the two numbers, not $k$."))],
             (f"$k {sg(a)} = {s}$ тул $k = {k}$. Сул гишүүн: ${a} \\cdot {par(k)} = {a*k}$.", f"$k {sg(a)} = {s}$, so $k = {k}$. The constant term is ${a} \\cdot {par(k)} = {a*k}$."),
             ("$x$-ийн коэффициент хаалтан доторх хоёр тооны нийлбэр байна.", "The coefficient of $x$ is the sum of the two numbers in the brackets."), [same(f"(x + ({a}))*(x + ({k}))", sy([1, s, a * k]))])


@C.kind("direct", 3, [((2, -1), (1, 3, -2)), ((3, 2), (1, -4, 5)), ((1, -5), (2, 3, 1))])
def _(p, q):
    u, v = p[0] * q[1], p[1] * q[0]
    return P(f"$({pol(p)})({pol(q)})$ үржвэр дэх $x^2$-ын коэффициентийг олоорой.", f"Find the coefficient of $x^2$ in the product $({pol(p)})({pol(q)})$.",
             m(u + v), [(m(u), "one-term-only", ("$x^2$ өөр нэг үржвэрээс бас гарна.", "Another product gives $x^2$ too.")), (m(v), "one-term-only", ("$x^2$ өөр нэг үржвэрээс бас гарна.", "Another product gives $x^2$ too.")), (m(u - v), "sign-lost", SIGN)],
             (f"$x^2$ хоёр үржвэрээс гарна: ${pol([p[0], 0])} \\cdot {'(' + pol([q[1], 0]) + ')' if q[1] < 0 else pol([q[1], 0])} = {u}x^2$ ба ${p[1]} \\cdot {pol([q[0], 0, 0])} = {pol([v, 0, 0])}$. Нийлбэр нь ${u} {sg(v)} = {u+v}$.", f"$x^2$ comes from two products: ${pol([p[0], 0])} \\cdot {'(' + pol([q[1], 0]) + ')' if q[1] < 0 else pol([q[1], 0])} = {u}x^2$ and ${p[1]} \\cdot {pol([q[0], 0, 0])} = {pol([v, 0, 0])}$. The total is ${u} {sg(v)} = {u+v}$."),
             ("Бүгдийг нээх шаардлагагүй. Ямар хоёр үржвэр $x^2$ өгөх вэ?", "There is no need to expand everything. What two products give $x^2$?"), [f"Eq(expand(({sy(p)})*({sy(q)})).coeff(x, 2), {u+v})"])


@C.kind("compare", 3, [(3, 5, 1, 7), (4, 6, 1, 9), (5, 6, 3, 8)])
def _(a, b, c, d):
    z = a * b - c * d
    return P(f"Хоёр хашааны хэмжээ $(x + {a})$ м, $(x + {b})$ м ба $(x + {c})$ м, $(x + {d})$ м. Эхний хашааны талбай хоёр дахиас хэдэн квадрат метрээр их вэ?", f"Two yards measure $(x + {a})$ m by $(x + {b})$ m and $(x + {c})$ m by $(x + {d})$ m. By how many square metres is the first yard larger?",
             m(z), [(("Тэнцүү, учир нь периметр нь ижил", "They are equal, since the perimeters are equal"), "wrong-idea", ("Периметр нь тэнцүү байсан ч талбай нь өөр байж болно.", "Equal perimeters do not make the areas equal.")), (("$x$-ээс хамаарна", "It depends on $x$"), "wrong-idea", ("Хоёр талбайг хасаад үзвэл $x$-тэй гишүүд хорогдоно.", "Subtract the two areas and the terms with $x$ cancel.")), (m(a * b), "stopped-early", ("Хоёр дахь үржвэрийн сул гишүүнийг хасаагүй байна.", "The constant of the second product was not subtracted.")), (m(z + 2), "arith")],
             (f"$({pol([1, a+b, a*b])}) - ({pol([1, c+d, c*d])}) = {z}$. $x$ ямар ч байсан ялгавар нь ижил.", f"$({pol([1, a+b, a*b])}) - ({pol([1, c+d, c*d])}) = {z}$. The difference is the same for every $x$."),
             ("Хоёр талбайг нээгээд хасаарай.", "Expand both areas and subtract."), [same(f"(x + {a})*(x + {b}) - (x + {c})*(x + {d})", z)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хураангуй үржүүлэхийн адилтгал", "Special products"),
         ("Нийлбэрийн квадрат, ялгаврын квадрат, квадратын ялгаврыг ашиглана.", "Use the square of a sum, the square of a difference and the difference of squares."),
         ("Хураангуй үржүүлэхийн адилтгалыг хоёр чиглэлд нь хэрэглэх.", "Use the special products in both directions."),
         ("Квадратад дунд гишүүн үлддэг, хосмог хосод дунд гишүүн хорогддог.", "A square keeps its middle term. Conjugates lose theirs."))


@D.kind("direct", 1, [(2, -3), (3, 1), (5, -2)])
def _(a, b):
    r = [a * a, 2 * a * b, b * b]
    return P(f"$({lin(a, b)})^2$ илэрхийллийн хаалтыг нээгээрэй.", f"Expand $({lin(a, b)})^2$.",
             pm(r), [(pm([r[0], 0, r[2]]), "no-middle"), (pm([r[0], a * b, r[2]]), "half-middle"), (pm([a, 2 * a * b, r[2]]), "coefficient-not-squared"), (pm([r[0], r[1], -r[2]]), "square-sign")],
             (f"$({a}x)^2 {'+' if b > 0 else '-'} 2 \\cdot {a}x \\cdot {abs(b)} + {abs(b)}^2 = {pol(r)}$.",) * 2,
             ("$a^2 \\pm 2ab + b^2$ хэлбэрийг хэрэглээрэй.", "Use the pattern $a^2 \\pm 2ab + b^2$."), [same(f"({sy([a, b])})**2", sy(r))])


@D.kind("figure", 1, [(3,), (5,), (4,)])
def _(a):
    return P(f"$x + {a}$ талтай квадратыг дөрвөн хэсэгт хуваажээ. Будсан хоёр хэсгийн нийт талбайг олоорой.", f"A square of side $x + {a}$ is cut into four parts. Find the total area of the two shaded parts.",
             m(f"{2*a}x"), [(m(f"{a}x"), "half-middle", ("Энэ нь зөвхөн нэг будсан хэсгийн талбай.", "That is the area of only one shaded part.")), (pm([1, 0, a * a]), "wrong-idea", ("Энэ нь будаагүй хоёр хэсгийн талбай.", "That is the area of the two unshaded parts.")), (m(2 * a), "wrong-idea", ("Будсан хэсгийн нэг тал $x$.", "One side of each shaded part is $x$."))],
             (f"Будсан хэсэг бүр $x$ ба ${a}$ талтай: $2 \\cdot {a}x = {2*a}x$. $(x + {a})^2$ илэрхийллийн дунд гишүүн энэ юм.", f"Each shaded part has sides $x$ and ${a}$: $2 \\cdot {a}x = {2*a}x$. This is the middle term of $(x + {a})^2$."),
             ("Нэг будсан хэсгийн хоёр талыг нэрлээрэй.", "Name the two sides of one shaded part."), [same(f"(x + {a})**2 - x**2 - {a}**2", f"{2*a}*x")],
             fig=grid_rect((3.4, 1.8), (3.4, 1.8), [["", ""], ["", ""]], tops=("x", str(a)), lefts=("x", str(a)), shade=[(0, 1), (1, 0)], height=170))


@D.kind("direct", 2, [(50, 2), (40, 3), (100, 6)])
def _(a, b):
    v = a * a - b * b
    return P(f"${a+b} \\cdot {a-b}$ үржвэрийг квадратын ялгавар ашиглан цээжээр бодоорой. Хариуг тоогоор бичээрэй.", f"Work out ${a+b} \\cdot {a-b}$ in your head with a difference of squares. Write the answer as a number.",
             m(big(v)), [(m(big(a * a)), "stopped-early", (f"${b}^2$-ийг хасаагүй байна.".replace("$-ийг", "$ тоог"), f"${b}^2$ was not subtracted.")), (m(big(a * a + b * b)), "sign-lost", SIGN), (m(big(a * a - b)), "wrong-idea", (f"${b}$ биш, ${b}^2$ тоог хасна.", f"Subtract ${b}^2$, not ${b}$."))],
             (f"$({a} + {b})({a} - {b}) = {a}^2 - {b}^2 = {big(a*a)} - {b*b} = {big(v)}$.",) * 2,
             (f"Хоёр тоо ${a}$-аас ижил зайд байна.".replace(f"${a}$-аас", f"${a}$ тооноос"), f"Both numbers are the same distance from ${a}$."), [f"Eq({a+b}*{a-b}, {v})", f"Eq({a}**2 - {b}**2, {v})"])


@D.kind("reverse", 2, [(1, 7), (2, 5), (3, 4)])
def _(a, b):
    e = f"{pol([a*a, 0, 0])} + kx + {b*b}"
    return P(f"$k > 0$ бөгөөд ${e}$ нь нэг хоёр гишүүнтийн квадрат бол $k$-г олоорой.", f"${e}$ is the square of a binomial and $k > 0$. Find $k$.",
             m(2 * a * b), [(m(a * b), "half-middle"), (m(b * b), "wrong-idea", ("Энэ нь сул гишүүн. Дунд гишүүн $2ab$ байна.", "That is the constant term. The middle term is $2ab$.")), (m(a * a + b * b), "sum-not-product", ("Хоёр квадратыг нэмжээ. Дунд гишүүн $2ab$ байна.", "The two squares were added. The middle term is $2ab$."))],
             (f"${pol([a*a, 0, 0])} = ({pol([a, 0])})^2$, ${b*b} = {b}^2$. Дунд гишүүн $2 \\cdot {pol([a, 0])} \\cdot {b} = {2*a*b}x$.", f"${pol([a*a, 0, 0])} = ({pol([a, 0])})^2$ and ${b*b} = {b}^2$. The middle term is $2 \\cdot {pol([a, 0])} \\cdot {b} = {2*a*b}x$."),
             ("Эхний ба сүүлийн гишүүн юуны квадрат вэ?", "What are the first and the last terms the squares of?"), [same(f"({a}*x + {b})**2", f"{a*a}*x**2 + {2*a*b}*x + {b*b}")])


@D.kind("figure", 3, [(3,), (2,), (4,)])
def _(a):
    fig = geo_fig({"a": (0, 0), "b": (6, 0), "c": (6, 4), "d": (4, 4), "e": (4, 6), "f": (0, 6), "g": (0, 4), "h": (6, 6)},
                  [polygon("a", "b", "c", "d", "e", "f", fill=True), seg("a", "b", "x"), seg("f", "a", "x"), seg("d", "g", dashed=True), seg("e", "h", str(a), dashed=True), seg("h", "c", str(a), dashed=True)], height=180)
    return P(f"$x$ талтай квадратын булангаас ${a}$ талтай квадрат хайчилж авчээ. Үлдсэн хэсгийг дотор нь татсан тасархай шугамаар хайчлаад нэг тэгш өнцөгт болгон эвлүүлэв. Түүний нэг тал $x - {a}$ бол нөгөө талыг олоорой.",
             f"A square of side ${a}$ is cut from the corner of a square of side $x$. The rest is cut along the dashed line inside it and put together again as one rectangle. One side of it is $x - {a}$. Find the other side.",
             m(f"x + {a}"), [(m("x"), "wrong-idea", ("Жижиг хэсгийг залгаснаар тал нь уртсана.", "Joining the small piece makes this side longer.")), (m(f"x - {a}"), "wrong-idea", ("Ингэвэл талбай нь $(x - {})^2$ болж, багасна.".format(a), f"Then the area would be $(x - {a})^2$, which is too small.")), (m(f"2x - {a}"), "arith", (f"Энэ нь урт талуудын нийлбэр. Хэсгүүдийг $x - {a}$ урттай талаар нь залгана.", f"That adds the long sides. The pieces are joined along the sides of length $x - {a}$."))],
             (f"Үлдсэн талбай $x^2 - {a}^2 = (x - {a})(x + {a})$. Нэг тал $x - {a}$ тул нөгөө нь $x + {a}$.", f"The area left is $x^2 - {a}^2 = (x - {a})(x + {a})$. One side is $x - {a}$, so the other is $x + {a}$."),
             ("Үлдсэн талбайг бичээд үржигдэхүүн болгон задлаарай.", "Write the area that is left and factor it."), [same(f"(x - {a})*(x + {a})", f"x**2 - {a}**2")], fig=fig)


@D.kind("multi-step", 2, [(5,), (3,), (6,)])
def _(a):
    return P(f"$(x + {a})^2 - (x - {a})^2$ илэрхийллийг хялбарчлаарай.", f"Simplify $(x + {a})^2 - (x - {a})^2$.",
             m(f"{4*a}x"), [(m(0), "no-middle"), (m(2 * a * a), "sign-lost", (f"${a}^2$ хорогдож, дунд гишүүд үлдэх ёстой.", f"${a}^2$ should cancel and the middle terms should stay.")), (m(f"{2*a}x"), "half-middle", ("Хасахад дунд гишүүд нэмэгдэж хоёр дахин болно.", "Subtracting makes the middle terms add up to twice as much.")), (pm([2, 0, 2 * a * a]), "added-instead")],
             (f"$({pol([1, 2*a, a*a])}) - ({pol([1, -2*a, a*a])}) = {4*a}x$.",) * 2,
             ("Квадрат бүрийг тусад нь нээгээд, хоёр дахийг нь хаалттай хасаарай.", "Expand each square, then subtract the second in brackets."), [same(f"(x + {a})**2 - (x - {a})**2", f"{4*a}*x")])


@D.kind("multi-step", 3, [(33, 3), (56, 4), (60, 6)])
def _(d, k):
    s = d // k
    a, b = (s + k) // 2, (s - k) // 2
    return P(f"$m^2 - n^2 = {d}$, $m - n = {k}$ бол $m$-ийг олоорой.", f"$m^2 - n^2 = {d}$ and $m - n = {k}$. Find $m$.",
             m(a), [(m(s), "stopped-early", ("Энэ нь $m + n$.", "That is $m + n$.")), (m(b), "swapped", ("Энэ нь $n$.", "That is $n$.")), (m(d - k), "wrong-idea", ("$m^2 - n^2$ нь $m - n$ ба $m + n$ хоёрын үржвэр.", "$m^2 - n^2$ is the product of $m - n$ and $m + n$."))],
             (f"$(m - n)(m + n) = {d}$ тул $m + n = {d} \\div {k} = {s}$. Хоёр тэнцэтгэлийг нэмбэл $2m = {s+k}$, $m = {a}$.", f"$(m - n)(m + n) = {d}$, so $m + n = {d} \\div {k} = {s}$. Adding the two equations gives $2m = {s+k}$ and $m = {a}$."),
             ("$m^2 - n^2$ илэрхийллийг үржигдэхүүн болгон задлаарай.", "Factor $m^2 - n^2$."), [f"Eq({a}**2 - {b}**2, {d})", f"Eq({a} - {b}, {k})"])


@D.kind("multi-step", 3, [(7, 10), (9, 14), (5, -6)])
def _(s, p):
    v = s * s - 2 * p
    return P(f"$a + b = {s}$, $ab = {p}$ бол $a^2 + b^2$ хэдтэй тэнцүү вэ?", f"$a + b = {s}$ and $ab = {p}$. What is $a^2 + b^2$?",
             m(v), [(m(s * s), "no-middle", ("$(a + b)^2$ нь $a^2 + b^2$-тай тэнцүү биш. $2ab$-г тооцоорой.".replace("$a^2 + b^2$-тай", "$a^2 + b^2$ илэрхийлэлтэй").replace("$2ab$-г тооцоорой", "$2ab$ дутуу байна"), "$(a + b)^2$ is not $a^2 + b^2$. The $2ab$ is missing.")), (m(s * s - p), "half-middle"), (m(s * s + 2 * p), "sign-lost", SIGN)],
             (f"$(a + b)^2 = a^2 + 2ab + b^2$ тул $a^2 + b^2 = {s}^2 - 2 \\cdot {par(p)} = {v}$.", f"$(a + b)^2 = a^2 + 2ab + b^2$, so $a^2 + b^2 = {s}^2 - 2 \\cdot {par(p)} = {v}$."),
             ("$(a + b)^2$ илэрхийллийн хаалтыг нээгээрэй.", "Expand $(a + b)^2$."), [f"Eq({s}**2 - 2*({p}), {v})", f"Eq(simplify(((({s}) + sqrt({s*s-4*p}))/2)**2 + ((({s}) - sqrt({s*s-4*p}))/2)**2), {v})"])


# ---------------------------------------------------------------- E
E = Part("E", 1, ("Дасгал: задлалтын өмнөх алхам", "Drill: the step before factoring"),
         ("Зөвхөн асуусан тоо эсвэл гишүүнийг бичнэ. Задлах шаардлагагүй.", "Write only the number or term asked for. There is no need to factor."),
         ("Нийлбэр ба үржвэрээр нь хоёр тоо, мөн ерөнхий үржигдэхүүнийг олох.", "Find two numbers from their sum and product, and find a common factor."),
         ("Үржвэрт таарах хосуудыг бичээд, нийлбэрийг нь шалгана.", "List the pairs with the right product, then check their sums."))


@E.kind("stripped-drill", 1, [(4, 5), (3, 8), (4, 9)])
def _(a, b):
    v = lambda x, y: m(f"{x},\\ {y}")
    return P(f"Нийлбэр нь ${a+b}$, үржвэр нь ${a*b}$ байх хоёр тоог олоорой.", f"Find two numbers with sum ${a+b}$ and product ${a*b}$.",
             v(a, b), [(v(1, a * b), "right-product-wrong-sum"), (v(a - 1, b + 1), "right-sum-wrong-product"), (v(-b, -a), "signs-reversed", ("Нийлбэр нь сөрөг гарна.", "Their sum is negative."))],
             (f"${a} \\cdot {b} = {a*b}$, ${a} + {b} = {a+b}$.",) * 2, (f"${a*b}$ тоог хоёр тооны үржвэр болгон хэд хэдэн янзаар бичээд үзээрэй.", f"Write ${a*b}$ as a product of two numbers in several ways."), [f"Eq({a}*{b}, {a*b})", f"Eq({a}+{b}, {a+b})"])


@E.kind("stripped-drill", 1, [(6, 9, 3, 2, 3, "-"), (8, 20, 4, 1, 2, "+"), (10, 25, 5, 3, 4, "+")])
def _(a, b, g, k, n, s):
    A_, B_ = pol([a] + [0] * n), pol([b] + [0] * k)
    G = pol([g] + [0] * k)
    return P(f"${A_} {s} {B_}$ олон гишүүнтийн гишүүдийн хамгийн их ерөнхий үржигдэхүүнийг бичээрэй.", f"Write the greatest common factor of the terms of ${A_} {s} {B_}$.",
             m(G), [(m(g), "one-term-only", ("$x$-ийн зэрэг мөн ерөнхий байна.", "There is a common power of $x$ too.")), (m(pol([1] + [0] * k)), "one-term-only", ("Коэффициентүүдийн ерөнхий хуваагчийг орхижээ.", "The common factor of the coefficients was left out.")), (m(pol([g] + [0] * n)), "wrong-idea", (f"Энэ нь ${B_}$ гишүүнийг хуваахгүй. $x$-ийн бага зэргийг авна.", f"It does not divide ${B_}$. Take the lower power of $x$."))],
             (f"${a}$ ба ${b}$ тооны хамгийн их ерөнхий хуваагч ${g}$. $x$-ийн бага зэргийг авна. Хариу ${G}$.", f"The greatest common factor of ${a}$ and ${b}$ is ${g}$. Take the lower power of $x$. The answer is ${G}$."),
             ("Тоог ба $x$-ийн зэргийг тус тусад нь хараарай.", "Look at the numbers and at the powers of $x$ separately."), [f"Eq(gcd({a}*x**{n}, {b}*x**{k}), {g}*x**{k})"])


@E.kind("stripped-drill", 2, [(-9, 14, 2), (3, -28, 1), (11, 24, 0)])
def _(b, c, n):
    w = [(m(i), "signs-reversed", ("Үржвэр ба нийлбэрийн тэмдгийг хоёуланг нь шалгаарай.", "Check the sign of the product and the sign of the sum.")) for i in range(3) if i != n]
    ex = {2: (f"Үржвэр ${c}$ эерэг тул тэмдгүүд нь ижил. Нийлбэр ${b}$ сөрөг тул хоёулаа сөрөг.", f"The product ${c}$ is positive, so the signs are the same. The sum ${b}$ is negative, so both are negative."),
          1: (f"Үржвэр ${c}$ сөрөг тул тэмдгүүд нь эсрэг. Сөрөг тоо нэг байна.", f"The product ${c}$ is negative, so the signs are opposite. One number is negative."),
          0: (f"Үржвэр ${c}$ эерэг тул тэмдгүүд нь ижил. Нийлбэр ${b}$ эерэг тул сөрөг тоо алга.", f"The product ${c}$ is positive, so the signs are the same. The sum ${b}$ is positive, so neither is negative.")}[n]
    r = (-b + (1 if n != 2 else 1) * int((b * b - 4 * c) ** 0.5)) // 2
    p, q = -r, b + r
    return P(f"${pol([1, b, c])} = (x + p)(x + q)$. $p$ ба $q$ хоёрын хэд нь сөрөг вэ?", f"${pol([1, b, c])} = (x + p)(x + q)$. How many of $p$ and $q$ are negative?",
             m(n), w + [(("Тодорхойлох боломжгүй", "It cannot be told"), "wrong-idea", ("$p$ ба $q$ тооны үржвэр, нийлбэрийн тэмдэг үүнийг хэлж өгнө.", "The signs of the product and the sum of $p$ and $q$ tell you."))],
             ex, ("Эхлээд сул гишүүний тэмдгийг хараарай.", "Look at the sign of the constant term first."), [same(f"(x + ({p}))*(x + ({q}))", sy([1, b, c])), f"Eq(Piecewise((1, {p} < 0), (0, True)) + Piecewise((1, {q} < 0), (0, True)), {n})"])


@E.kind("figure", 2, [(-24, 6), (18, -3), (-35, -7)])
def _(p, a):
    b = p // a
    mi = lambda n: str(n).replace("-", "−")
    fig = drawing({"n": (0, 3), "e": (3, 0), "s": (0, -3), "w": (-3, 0), "A": (-1.5, 1.5), "B": (1.5, 1.5), "C": (1.5, -1.5), "D": (-1.5, -1.5)},
                  [polygon("n", "e", "s", "w"), seg("A", "C"), seg("B", "D")], [(0, 1.7, mi(p)), (-1.7, 0, mi(a)), (0, -1.7, "?")], 170)
    return P("Дээд нүдэнд зүүн, баруун нүдний тооны үржвэрийг, доод нүдэнд нийлбэрийг нь бичдэг. «?» тоог олоорой.", "The top holds the product of the left and right numbers. The bottom holds their sum. Find the number marked “?”.",
             m(a + b), [(m(b), "stopped-early", ("Энэ нь баруун нүдний тоо.", "That is the number on the right.")), (m(p - a), "wrong-idea", ("Дээд тоо бол нийлбэр биш, үржвэр.", "The top number is a product, not a sum.")), (m(-(a + b)), "sign-lost", SIGN), (m(p + a), "wrong-idea")],
             (f"Баруун нүд: ${p} \\div {par(a)} = {b}$. Нийлбэр: ${a} {sg(b)} = {a+b}$.", f"On the right: ${p} \\div {par(a)} = {b}$. The sum is ${a} {sg(b)} = {a+b}$."),
             ("Эхлээд баруун нүдний тоог олоорой.", "Find the number on the right first."), [f"Eq({a}*({b}), {p})", f"Eq({a} + ({b}), {a+b})"], fig=fig)


@E.kind("figure", 3, [(-12, [(-1, 12), (-2, 6), (-3, 4)], 1), (-18, [(-1, 18), (-2, 9), (-3, 6)], 1), (-20, [(-1, 20), (-2, 10), (-4, 5)], 2)])
def _(c, prs, i):
    a, b = prs[i]
    v = lambda x, y: m(f"{x},\\ {y}")
    T = lambda h1, h2: table([h1, *[m(f"{x},\\ {y}") for x, y in prs]], [[h2, *[m(x + y) for x, y in prs]]])
    o = prs[0]
    return P(f"Хүснэгтэд үржвэр нь ${c}$ байх хосуудыг бичжээ.{T('Хос', 'Нийлбэр')}${pol([1, -(a+b), c])}$ олон гишүүнтийг задлахад хэрэгтэй хоёр тоог бичээрэй.",
             f"The table lists pairs with product ${c}$.{T('Pair', 'Sum')}Write the two numbers needed to factor ${pol([1, -(a+b), c])}$.",
             v(-b, -a), [(v(a, b), "signs-reversed", (f"Энэ хосын нийлбэр ${a+b}$. Тэмдгийг нь эсрэгээр авах хэрэгтэй.", f"This pair has sum ${a+b}$. Its signs must be reversed.")), (v(*o) if i else v(*prs[2]), "right-product-wrong-sum"), (v(-o[1], -o[0]), "right-product-wrong-sum"), (v(-b, a), "wrong-idea", ("Хоёр сөрөг тооны үржвэр эерэг байна.", "Two negative numbers have a positive product."))],
             (f"Нийлбэр нь ${-(a+b)}$ байх ёстой. ${a},\\ {b}$ хосын тэмдгийг эсрэгээр авбал ${-b} {sg(-a)} = {-(a+b)}$.", f"The sum must be ${-(a+b)}$. Reverse the signs of ${a},\\ {b}$: ${-b} {sg(-a)} = {-(a+b)}$."),
             ("Хоёр тооны тэмдгийг зэрэг эсрэг болговол үржвэр, нийлбэр нь яах вэ?", "What happens to the product and the sum when both signs are reversed?"), [f"Eq(({-b})*({-a}), {c})", f"Eq(({-b}) + ({-a}), {-(a+b)})"])


@E.kind("open", 3, [(12, [7, 8, 13]), (18, [9, 11, 19]), (20, [9, 12, 21])])
def _(c, ks):
    ds = [d for d in range(1, c + 1) if c % d == 0]
    ps = [(d, c // d) for d in ds if d * d <= c]
    j = lambda xs: m(",\\ ".join(map(str, xs)))
    return P(f"$x^2 + kx + {c}$ олон гишүүнт бүхэл тоотой хоёр хаалтны үржвэр болж задардаг. $k$ эерэг бүхэл тоо бол түүний боломжит бүх утгыг бичээрэй.", f"$x^2 + kx + {c}$ factors into two brackets with integers. Here $k$ is a positive integer. Write all its possible values.",
             j(ks), [(j(ks[:-1]), "stopped-early", (f"$1$ ба ${c}$ гэсэн хосыг мартжээ.", f"The pair $1$ and ${c}$ was forgotten.")), (j(ds), "wrong-idea", (f"Эдгээр нь ${c}$ тооны хуваагчид. $k$ нь хосын нийлбэр.", f"These are the factors of ${c}$. $k$ is the sum of a pair.")), (j([ks[0], ks[1], ks[2] - 1]), "arith")],
             (f"${c}$ тоог эерэг хоёр тооны үржвэр болгон бичвэл " + ", ".join(f"${a} \\cdot {b}$" for a, b in reversed(ps)) + ". Хосын нийлбэрүүд: " + ", ".join(m(a + b) for a, b in reversed(ps)) + ".", f"As a product of two positive numbers ${c}$ is " + ", ".join(f"${a} \\cdot {b}$" for a, b in reversed(ps)) + ". The sums of the pairs are " + ", ".join(m(a + b) for a, b in reversed(ps)) + "."),
             (f"${c}$ тоог хоёр эерэг тооны үржвэр болгон бүх янзаар бичээрэй.", f"Write ${c}$ as a product of two positive integers in every way."), [f"Eq({a}*{b}, {c})" for a, b in ps] + [f"Eq(FiniteSet({', '.join(str(a+b) for a, b in ps)}), FiniteSet({', '.join(map(str, ks))}))", f"Eq(divisor_count({c}), {2*len(ps)})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Үржигдэхүүн болгон задлах", "Factoring"),
          ("Үржигдэхүүн болгон бүрэн задална. Хаалт бүрийг цааш задрах эсэхийг шалгаарай.", "Factor completely. Check whether any bracket can be factored further."),
          ("Ерөнхий үржигдэхүүн, нийлбэр ба үржвэр, квадратын ялгавраар задлах.", "Factor with a common factor, with sum and product, and with a difference of squares."),
          ("Эхлээд ерөнхий үржигдэхүүн, дараа нь нийлбэр ба үржвэр. Хаалтыг нээж шалгана.", "Common factor first, then sum and product. Check by expanding."))


@G_.kind("direct", 1, [(-2, -5, -1, -10), (6, -3, 9, -2), (-8, 2, -4, 4)])
def _(p, q, u, v):
    return P(f"${pol([1, p+q, p*q])}$ олон гишүүнтийг үржигдэхүүн болгон задлаарай.", f"Factor ${pol([1, p+q, p*q])}$.",
             m(fac(p, q)), [(m(fac(-p, -q)), "signs-reversed"), (m(fac(u, v)), "right-product-wrong-sum"), (m(fac(p, -q)), "sign-lost")],
             (f"Нийлбэр нь ${p+q}$, үржвэр нь ${p*q}$ байх хоёр тоо бол ${p}$ ба ${q}$: ${fac(p, q)}$.", f"The two numbers with sum ${p+q}$ and product ${p*q}$ are ${p}$ and ${q}$: ${fac(p, q)}$."),
             (f"Үржвэр нь ${p*q}$ байх хосуудыг бичээд үзээрэй.", f"List the pairs with product ${p*q}$."), [same(f"(x + ({p}))*(x + ({q}))", sy([1, p + q, p * q]))])


@G_.kind("direct", 2, [(2, 5), (3, 4), (5, 1)])
def _(a, b):
    e = f"{a*a}x^2 - {b*b}"
    return P(f"${e}$ илэрхийллийг үржигдэхүүн болгон задлаарай.", f"Factor ${e}$.",
             m(f"({a}x + {b})({a}x - {b})"), [(m(f"({a}x - {b})^2"), "wrong-idea", ("Квадратыг нээвэл дунд гишүүн гарч ирнэ.", "A square would give a middle term.")), (m(f"({a*a}x + {b})({a*a}x - {b})"), "coefficient-not-squared", (f"${a*a}$ тооноос язгуур гаргах хэрэгтэй.", f"The square root of ${a*a}$ is needed.")), (m(f"({a}x + {b})^2"), "wrong-idea", ("Квадратыг нээвэл дунд гишүүн гарч ирнэ.", "A square would give a middle term."))],
             (f"${e} = ({a}x)^2 - {b}^2 = ({a}x + {b})({a}x - {b})$.",) * 2,
             ("Хоёр гишүүн юуны квадрат вэ?", "What are the two terms the squares of?"), [same(f"({a}*x + {b})*({a}*x - {b})", f"{a*a}*x**2 - {b*b}")])


@G_.kind("figure", 2, [(2, 5), (3, 6), (4, -1)])
def _(a, b):
    r = [1, a + b, a * b]
    fig = drawing({"a": (0, 0), "b": (7, 0), "c": (7, 3.4), "d": (0, 3.4)}, [seg("a", "b", "?"), seg("b", "c"), seg("c", "d"), seg("d", "a", f"x + {a}")], [(3.5, 2.5, uni(pol(r)))], 150)
    return P("Тэгш өнцөгтийн талбайг дотор нь, нэг талыг нь хажууд нь бичжээ. Нөгөө талыг олоорой.", "The area of the rectangle is written inside it and one side is marked. Find the other side.",
             m(lin(1, b)), [(m(lin(1, -b)), "sign-lost"), (m(lin(1, a * b - a)), "wrong-idea", ("Сул гишүүнийг хасах биш, хуваана.", "Divide the constant terms. Do not subtract them.")), (m(lin(1, a + b)), "stopped-early", ("Энэ нь хоёр тооны нийлбэр.", "That is the sum of the two numbers.")), (pm(add(r, [1, a], -1)), "wrong-idea", ("Талбайгаас талыг хасаж болохгүй.", "A side cannot be subtracted from an area."))],
             (f"${pol(r)} = (x + {a})({lin(1, b)})$. Нөгөө тал нь ${lin(1, b)}$.", f"${pol(r)} = (x + {a})({lin(1, b)})$. The other side is ${lin(1, b)}$."),
             (f"Нэг хаалт нь $x + {a}$ болохоор талбайг задлаарай.", f"Factor the area so that one bracket is $x + {a}$."), [same(f"(x + {a})*(x + ({b}))", sy(r))], fig=fig)


@G_.kind("multi-step", 2, [(3, -2, -3, [(-1, -6)]), (2, 5, -3, [(-5, 3)]), (5, 3, -3, [(-1, 9)])])
def _(g, p, q, w):
    r = [g, g * (p + q), g * p * q]
    ans = f"{g}{fac(p, q)}"
    u, v = w[0]
    tag = ("signs-reversed", None) if (u, v) == (-p, -q) or (u, v) == (-5, 3) else ("right-product-wrong-sum", None)
    s = f"{g}({pol([1, p+q, p*q])})"
    return P(f"${pol(r)}$ олон гишүүнтийг бүрэн задлаарай.", f"Factor ${pol(r)}$ completely.",
             m(ans), [(m(fac(p, q)), "common-factor-dropped"), (m(f"{g}{fac(u, v)}"), tag[0]), (m(f"{g}{fac(-abs(q), -abs(q))}"), "wrong-idea", ("Хаалтыг нээж шалгаарай. Дунд гишүүн нь таарахгүй байна.", "Check by expanding. The middle term does not fit.")), (m(f"{g*g}{fac(p, q)}"), "arith", ("Ерөнхий үржигдэхүүнийг хоёр удаа гаргажээ.", "The common factor was taken out twice."))],
             (f"Эхлээд ${g}$ тоог хаалтны өмнө гаргана: ${s}$. Дараа нь ${ans}$.", f"Take out ${g}$ first: ${s}$. Then ${ans}$."),
             ("Бүх гишүүн ямар тоонд хуваагдаж байна вэ?", "What number divides every term?"), [same(f"{g}*(x + ({p}))*(x + ({q}))", sy(r))])


@G_.kind("modelling", 2, [(7,), (5,), (9,)])
def _(a):
    r = [1, 2 * a, a * a]
    return P(f"Квадрат хэлбэртэй газрын талбай ${pol(r)}$ м². $x > 0$ бол түүнийг тойруулан хашихад хэдэн метр хашаа хэрэгтэй вэ? Хариуг $x$-ээр илэрхийлээрэй.", f"A square field has area ${pol(r)}$ m², where $x > 0$. How many metres of fence go around it? Answer in terms of $x$.",
             m(f"4x + {4*a}"), [(m(f"x + {a}"), "stopped-early", ("Энэ нь квадратын нэг тал.", "That is one side of the square.")), (m(f"4x + {a}"), "one-term-only"), (m(f"2x + {2*a}"), "half-middle", ("Энэ нь хоёр талын урт. Квадрат дөрвөн талтай.", "That is two sides. A square has four."))],
             (f"${pol(r)} = (x + {a})^2$ тул тал нь $x + {a}$ м. Периметр $4(x + {a}) = 4x + {4*a}$ м.", f"${pol(r)} = (x + {a})^2$, so a side is $x + {a}$ m. The perimeter is $4(x + {a}) = 4x + {4*a}$ m."),
             ("Талбайг квадрат хэлбэрт бичвэл тал нь харагдана.", "Write the area as a square and the side appears."), [same(f"(x + {a})**2", sy(r)), same(f"4*(x + {a})", f"4*x + {4*a}")])


@G_.kind("reverse", 2, [(-18, -2), (24, -3), (-20, 4)])
def _(c, a):
    b = c // a
    k = a + b
    return P(f"$x^2 + kx {sg(c)}$ олон гишүүнтийн нэг үржигдэхүүн нь ${lin(1, a)}$. $k$-г олоорой.", f"One factor of $x^2 + kx {sg(c)}$ is ${lin(1, a)}$. Find $k$.",
             m(k), [(m(b), "stopped-early", ("Энэ нь нөгөө хаалтан доторх тоо. $k$ нь хоёр тооны нийлбэр.", "That is the number in the other bracket. $k$ is the sum of the two.")), (m(-k), "sign-lost", SIGN), (m(a - b), "sign-lost", SIGN), (m(c + a), "wrong-idea", ("Сул гишүүн бол хоёр тооны үржвэр.", "The constant term is the product of the two numbers."))],
             (f"Нөгөө тоо ${c} \\div {par(a)} = {b}$. $k = {a} {sg(b)} = {k}$.", f"The other number is ${c} \\div {par(a)} = {b}$. So $k = {a} {sg(b)} = {k}$."),
             ("Нөгөө хаалтан доторх тоог сул гишүүнээс олоорой.", "Find the number in the other bracket from the constant term."), [same(f"(x + ({a}))*(x + ({b}))", f"x**2 + ({k})*x + ({c})")])


@G_.kind("direct", 3, [(97, 3), (88, 12), (104, -4)])
def _(n, k):
    s = "+" if k > 0 else "-"
    v = n * (n + k)
    j = big(v)
    return P(f"${n}^2 {s} {abs(k)} \\cdot {n}$ утгыг үржигдэхүүн болгон задлах аргаар цээжээр бодоорой. Хариуг тоогоор бичээрэй.", f"Find ${n}^2 {s} {abs(k)} \\cdot {n}$ in your head by factoring. Write the answer as a number.",
             m(j), [(m(big(n * n)), "stopped-early", ("Хоёр дахь гишүүнийг тооцоогүй байна.", "The second term was ignored.")), (m(big(n * n + k)), "one-term-only", (f"${abs(k)}$ тоог ${n}$ тоогоор үржүүлэх ёстой.", f"${abs(k)}$ must be multiplied by ${n}$.")), (m(n * 10), "arith", ("Тэгийн тоог шалгаарай.", "Check the number of zeros."))],
             (f"${n}({n} {s} {abs(k)}) = {n} \\cdot {n+k} = {j}$.",) * 2, (f"Хоёр гишүүн хоёулаа ${n}$ гэсэн үржигдэхүүнтэй.", f"Both terms have the factor ${n}$."), [f"Eq({n}**2 + ({k})*{n}, {v})"])


@G_.kind("figure", 3, [(2, 3), (1, 6), (4, 5)])
def _(a, b):
    r = [1, a + b, a * b, 0]
    pts = {"a": (0, 0), "b": (5, 0), "c": (5, 2.6), "d": (0, 2.6), "e": (6.8, 1.2), "f": (6.8, 3.8), "g": (1.8, 3.8)}
    fig = geo_fig(pts, [seg("a", "b", "?"), seg("b", "c"), seg("c", "d"), seg("d", "a", "x"), seg("b", "e", "?"), seg("e", "f"), seg("f", "c"), seg("f", "g"), seg("g", "d")], height=170)
    v = lambda p, q: m(f"x + {p},\\ x + {q}")
    return P(f"Хайрцгийн эзэлхүүн ${pol(r)}$, өндөр нь $x$. Суурийн хоёр талыг бүхэл коэффициенттэй хоёр гишүүнтээр илэрхийлээрэй.", f"A box has volume ${pol(r)}$ and height $x$. Write the two sides of its base as binomials with integer coefficients.",
             v(a, b), [(v(1, a * b) if a != 1 else v(2, 3), "right-product-wrong-sum"), (v(a + b, 0 + a * b), "wrong-idea", ("Олон гишүүнтийн коэффициентүүдийг шууд бичжээ.", "The coefficients of the polynomial were copied.")), (m(f"x - {a},\\ x - {b}"), "signs-reversed")],
             (f"$x$-ийг хаалтны өмнө гаргана: $x({pol(r[:3])}) = x(x + {a})(x + {b})$. Суурийн талууд $x + {a}$ ба $x + {b}$.", f"Take out $x$: $x({pol(r[:3])}) = x(x + {a})(x + {b})$. The sides of the base are $x + {a}$ and $x + {b}$."),
             ("Эзэлхүүнийг өндөрт нь хуваавал суурийн талбай гарна.", "Volume divided by height is the area of the base."), [same(f"x*(x + {a})*(x + {b})", sy(r))], fig=fig)


# ---------------------------------------------------------------- G
H_ = Part("G", 2, ("Үржвэр тэг байх чанар", "The zero-product property"),
          ("Үржвэр тэг бол үржигдэхүүний аль нэг нь тэг. Бүх шийдийг бичнэ.", "If a product is zero, one of its factors is zero. Write every solution."),
          ("Задалсан хэлбэрээс олон гишүүнтийг тэг болгох утгуудыг олох, буцааж олон гишүүнтийг сэргээх.", "Find where a polynomial is zero from its factors, and rebuild a polynomial from its zeros."),
          ("Нэг талд тэг үлдээгээд задалж, үржигдэхүүн бүрийг тэгтэй тэнцүүлнэ.", "Get zero on one side, factor, and set every factor equal to zero."))


@H_.kind("direct", 1, [("(x - 4)(x + 7)", "(x-4)*(x+7)", -7, 4), ("(x + 2)(x - 9)", "(x+2)*(x-9)", -2, 9), ("3x(x - 8)", "3*x*(x-8)", 0, 8)])
def _(t, s, r, q):
    w = [(roots(-q, -r) if r else roots(-8, 0), "signs-reversed", ("Хаалтыг тэгтэй тэнцүүлээд бодоорой. Тэмдэг солигдоно.", "Set the bracket equal to zero and solve. The sign changes.")), (m(f"x = {q}"), "one-root-lost")]
    w.append((m(f"x = {r}"), "one-root-lost") if r else (roots(3, 8), "wrong-idea", ("$3$ тоо тэг болохгүй. $x = 0$ үед үржвэр тэг болно.", "The number $3$ is never zero. The product is zero when $x = 0$.")))
    return P(f"${t} = 0$ тэгшитгэлийг бодоорой.", f"Solve ${t} = 0$.", roots(r, q), w,
             (f"Үржигдэхүүн бүрийг тэгтэй тэнцүүлбэл $x = {r}$ эсвэл $x = {q}$.", f"Setting each factor equal to zero gives $x = {r}$ or $x = {q}$."),
             ("$x$-ийн ямар утганд үржигдэхүүн тус бүр тэг болох вэ?", "For what $x$ is each factor zero?"), [f"Eq(({s}).subs(x, {r}), 0)", f"Eq(({s}).subs(x, {q}), 0)"])


@H_.kind("direct", 2, [(-2, 8), (-5, 3), (2, 5)])
def _(r, q):
    b, c = r + q, -r * q
    rhs = f"{pol([b, c])}" if b > 0 else f"{c} - {-b}x"
    return P(f"$x^2 = {rhs}$ тэгшитгэлийг үржигдэхүүн болгон задалж бодоорой.", f"Solve $x^2 = {rhs}$ by factoring.",
             roots(r, q), [(roots(-q, -r), "signs-reversed"), (m(f"x = {q}"), "one-root-lost"), (m(f"x = {r}"), "one-root-lost")],
             (f"${pol([1, -b, -c])} = 0$, ${fac(-r, -q)} = 0$. Эндээс $x = {r}$ эсвэл $x = {q}$.", f"${pol([1, -b, -c])} = 0$, ${fac(-r, -q)} = 0$. So $x = {r}$ or $x = {q}$."),
             ("Эхлээд бүх гишүүнийг нэг талд шилжүүлээрэй.", "Move every term to one side first."), [f"Eq(({z})**2, {b}*({z}) + ({c}))" for z in (r, q)])


@H_.kind("figure", 2, [(-1, 3), (1, 5), (-4, 0)])
def _(r, q):
    f = lambda x: (x - r) * (x - q)
    lo, hi = r - 2, q + 2
    E0 = () if r and q else (("Энэ олон гишүүнт $x = 0$ үед тэг болохгүй.", "This polynomial is not zero at $x = 0$."),)
    X = (min(lo, -1), max(hi, 2))
    return P("Тэргүүлэх коэффициент нь $1$ байх квадрат олон гишүүнтийн график өгөгдсөн. $y$-ийг үржигдэхүүн хэлбэрээр бичээрэй.", "The graph shows a quadratic polynomial with leading coefficient $1$. Write $y$ in factored form.",
             m(f"y = {fac(-r, -q) if r and q else fac(0, -r - q)}"), [(m(f"y = {fac(r, q)}"), "signs-reversed", ("Энэ олон гишүүнт графикт байгаагаас өөр цэгүүдэд тэг болно.", "This polynomial is zero at different points from the graph.")), (m(f"y = {fac(-r, q)}") if r and q else m("y = (x + 4)^2"), "sign-lost", *E0), (m(f"y = {fac(r, -q)}") if r and q else m("y = x^2 - 4"), "sign-lost", *E0), (m(f"y = {fac(-r - 1, -q)}"), "arith")],
             (f"График $x$ тэнхлэгийг $x = {r}$ ба $x = {q}$ цэгт огтолно. Иймд $y = {fac(-r, -q) if r and q else fac(0, -r - q)}$.", f"The graph meets the $x$-axis at $x = {r}$ and $x = {q}$. So $y = {fac(-r, -q) if r and q else fac(0, -r - q)}$."),
             ("$x$-ийн ямар утганд $y = 0$ байна вэ?", "For what $x$ is $y = 0$?"), [f"Eq(((x - ({r}))*(x - ({q}))).subs(x, {z}), 0)" for z in (r, q)] + [f"Eq(LC(expand((x - ({r}))*(x - ({q})))), 1)"], fig=parabola(f, X, (-5, 6)))


@H_.kind("reverse", 2, [(3, -5), (-2, -6), (4, 7)])
def _(r, q):
    b, c = -(r + q), r * q
    v = lambda x, y: m(f"b = {x},\\ c = {y}")
    return P(f"$x^2 + bx + c = 0$ тэгшитгэлийн шийдүүд ${r}$ ба ${q}$. $b$ ба $c$-г олоорой.", f"The solutions of $x^2 + bx + c = 0$ are ${r}$ and ${q}$. Find $b$ and $c$.",
             v(b, c), [(v(-b, c), "signs-reversed", ("Шийд нь $r$ бол хаалт нь $x - r$ байна.", "If $r$ is a solution, the bracket is $x - r$.")), (v(b, -c), "sign-lost", SIGN), (v(c, b), "swapped")],
             (f"${fac(-r, -q)} = {pol([1, b, c])}$. Эндээс $b = {b}$, $c = {c}$.", f"${fac(-r, -q)} = {pol([1, b, c])}$. So $b = {b}$ and $c = {c}$."),
             ("Шийд бүрээр нэг хаалт зохиогоод хаалтуудаа үржүүлээрэй.", "Make a bracket from each solution, then multiply them."), [f"Eq(({z})**2 + ({b})*({z}) + ({c}), 0)" for z in (r, q)])


@H_.kind("modelling", 2, [(20,), (30,), (25,)])
def _(v):
    t = v // 5
    return P(f"Газраас дээш шидсэн бөмбөгийн өндөр $t$ секундын дараа ${v}t - 5t^2$ метр байна. Бөмбөг хэдэн секундын дараа газарт буух вэ?", f"A ball is thrown up from the ground. After $t$ seconds its height is ${v}t - 5t^2$ metres. After how many seconds does it land?",
             m(t), [(m(0), "wrong-idea", ("$t = 0$ бол шидсэн агшин.", "$t = 0$ is the moment of the throw.")), (m(rat(Q(t, 2))), "stopped-early", ("Энэ нь хамгийн өндөрт хүрэх агшин.", "That is when the ball is highest.")), (m(v), "arith", ("$5$ тоонд хуваах үлджээ.", "It still has to be divided by $5$.")), (m(v - 5), "wrong-idea", ("Хасах биш, задлаад тэгтэй тэнцүүлнэ.", "Do not subtract. Factor and set equal to zero."))],
             (f"Газарт өндөр нь $0$: $5t({t} - t) = 0$. $t = 0$ нь шидсэн агшин тул $t = {t}$ секунд.", f"On the ground the height is $0$: $5t({t} - t) = 0$. $t = 0$ is the throw, so $t = {t}$ seconds."),
             ("Газарт байхад өндөр нь хэд вэ?", "What is the height on the ground?"), [f"Eq({v}*{t} - 5*{t}**2, 0)", f"{t} > 0"])


@H_.kind("multi-step", 3, [([1, 0, -9, 0], (-3, 0, 3), "3"), ([1, 0, -25, 0], (-5, 0, 5), "5"), ([1, 2, -15, 0], (-5, 0, 3), None)])
def _(p, rs, z):
    a, _, b = rs
    f = f"x{fac(-a, -b)}"
    return P(f"${pol(p)} = 0$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all the solutions of ${pol(p)} = 0$.",
             roots(*rs), [(roots(a, b), "zero-lost"), (roots(0, b), "one-root-lost"), (roots(-b, 0, -a) if a != -b else m(f"x = {b}"), "signs-reversed" if a != -b else "one-root-lost")],
             (f"$x$-ийг хаалтны өмнө гаргаад задална: ${f} = 0$. Гурван үржигдэхүүн гурван шийд өгнө.", f"Take out $x$ and factor: ${f} = 0$. Three factors give three solutions."),
             ("$x$-д хувааж болохгүй. Түүнийг хаалтны өмнө гаргаарай.", "Do not divide by $x$. Take it out in front."), [f"Eq(({sy(p)}).subs(x, {r}), 0)" for r in rs])


@H_.kind("figure", 3, [((-2, 3), (-3, -2, 0, 3, 4)), ((1, 5), (0, 1, 2, 5, 6)), ((-4, -1), (-5, -4, -2, -1, 1))])
def _(rs, xs):
    r, q = rs
    f = lambda x: (x - r) * (x - q)
    T = table(["$x$", *[m(x) for x in xs]], [["$P(x)$", *[m(f(x)) for x in xs]]])
    return P(f"$P(x)$ нь тэргүүлэх коэффициент нь $1$ байх квадрат олон гишүүнт.{T}$P(10)$ утгыг олоорой.", f"$P(x)$ is a quadratic polynomial with leading coefficient $1$.{T}Find $P(10)$.",
             m(f(10)), [(m((10 + r) * (10 + q)), "signs-reversed"), (m(10 - r + 10 - q), "sum-not-product"), (m(100 + r * q), "no-middle")],
             (f"$P({r}) = 0$, $P({q}) = 0$ тул $P(x) = {fac(-r, -q)}$. $P(10) = {10-r} \\cdot {10-q} = {f(10)}$.", f"$P({r}) = 0$ and $P({q}) = 0$, so $P(x) = {fac(-r, -q)}$. $P(10) = {10-r} \\cdot {10-q} = {f(10)}$."),
             ("Хүснэгтээс $P(x) = 0$ байх утгуудыг олоорой.", "Find where $P(x) = 0$ in the table."), [f"Eq(((x - ({r}))*(x - ({q}))).subs(x, {x}), {f(x)})" for x in (*xs, 10)])


# ---------------------------------------------------------------- H
I_ = Part("H", 3, ("Алдаа, батламж, холимог бодлого", "Mistakes, claims and mixed problems"),
          ("Бодолт эсвэл батламжийг шалгаад, асуусан зүйлд хариулна.", "Check the work or the claim and answer what is asked."),
          ("Алдааг олж засах, батламжийг шалгах, хэд хэдэн алхамтай бодлого бодох.", "Find and correct a mistake, test a claim, and solve problems with several steps."),
          ("Тоо орлуулж шалгах нь алдааг хурдан илрүүлдэг.", "Substituting a number quickly shows a mistake."))


@I_.kind("find-the-mistake", 1, [(3, 2), (5, 1), (4, 3)])
def _(a, x):
    L, R_ = (x + a) ** 2, x * x + a * a
    return P(f"Бат $(x + {a})^2 = x^2 + {a*a}$ гэж бичжээ. $x = {x}$ үед зүүн тал баруун талаас хэдээр их вэ?", f"Bat wrote $(x + {a})^2 = x^2 + {a*a}$. When $x = {x}$, by how much is the left side larger than the right side?",
             m(L - R_), [(m(0), "no-middle", ("Хоёр талын утгыг тус тусад нь бодоорой. Тэнцүү биш.", "Work out both sides. They are not equal.")), (m(a * x), "half-middle"), (m(L), "stopped-early", ("Энэ нь зөвхөн зүүн талын утга.", "That is only the value of the left side.")), (m(2 * a), "wrong-idea", (f"$2 \\cdot {a}$ тоог $x$-ийн утгаар үржүүлнэ.", f"$2 \\cdot {a}$ is multiplied by the value of $x$."))],
             (f"${x+a}^2 = {L}$, ${x}^2 + {a*a} = {R_}$. Ялгавар нь ${L-R_}$. Энэ бол Батын орхисон дунд гишүүн $2 \\cdot {a} \\cdot x$.", f"${x+a}^2 = {L}$ and ${x}^2 + {a*a} = {R_}$. The difference is ${L-R_}$. This is the middle term $2 \\cdot {a} \\cdot x$ that Bat left out."),
             ("Хоёр талд $x$-ийн утгыг орлуулаарай.", "Substitute the value of $x$ in both sides."), [f"Eq(({x} + {a})**2 - ({x}**2 + {a*a}), {L-R_})", f"Eq(2*{a}*{x}, {L-R_})"])


STEPS = [
    ("(x + 4)(x - 4) - (x - 2)^2", "(x+4)*(x-4) - (x-2)**2", [("x^2 - 16 - (x^2 - 4x + 4)", "x**2-16-(x**2-4*x+4)"), ("x^2 - 16 - x^2 - 4x + 4", "x**2-16-x**2-4*x+4"), ("-4x - 12", "-4*x-12")], 2,
     ("Хаалтыг нээхэд $- 4x$ биш $+ 4x$, $+ 4$ биш $- 4$ гарах ёстой. Зөв хариу $4x - 20$.", "Opening the bracket should give $+ 4x$, not $- 4x$, and $- 4$, not $+ 4$. The right answer is $4x - 20$."), "4*x - 20"),
    ("(x + 3)^2 - (x + 1)(x + 5)", "(x+3)**2 - (x+1)*(x+5)", [("x^2 + 9 - (x^2 + 6x + 5)", "x**2+9-(x**2+6*x+5)"), ("x^2 + 9 - x^2 - 6x - 5", "x**2+9-x**2-6*x-5"), ("-6x + 4", "-6*x+4")], 1,
     ("$(x + 3)^2$ нээхэд дунд гишүүн $6x$ орхигджээ. Зөв хариу $4$.", "The middle term $6x$ of $(x + 3)^2$ is missing. The right answer is $4$."), "4"),
    ("2x(x - 3) + (x + 1)^2", "2*x*(x-3) + (x+1)**2", [("2x^2 - 6x + x^2 + 2x + 1", "2*x**2-6*x+x**2+2*x+1"), ("3x^2 - 4x + 1", "3*x**2-4*x+1"), ("(3x + 1)(x - 1)", "(3*x+1)*(x-1)")], 3,
     ("$(3x + 1)(x - 1) = 3x^2 - 2x - 1$ тул задаргаа буруу. Зөв хариу $(3x - 1)(x - 1)$.", "$(3x + 1)(x - 1) = 3x^2 - 2x - 1$, so the factoring is wrong. The right answer is $(3x - 1)(x - 1)$."), "(3*x-1)*(x-1)")]


@I_.kind("find-the-mistake", 2, STEPS)
def _(e, s, st, n, why, right):
    T = lambda a, b: table([a, b], [[m(i + 1), m(t)] for i, (t, _) in enumerate(st)])
    chain = [s] + [q for _, q in st]
    ck = [same(chain[i], chain[i + 1]) if i + 1 != n else f"Ne(expand(({chain[i]}) - ({chain[i+1]})).subs(x, 2), 0)" for i in range(3)]
    return P(f"Сараа ${e}$ илэрхийллийг гурван алхмаар хувиргажээ.{T('Алхам', 'Үр дүн')}Алдаа хэддүгээр алхамд гарсан бэ?", f"Saraa rewrote ${e}$ in three steps.{T('Step', 'Result')}At what step was the mistake made?",
             m(n), [(m(i), "wrong-idea", ("Энэ алхам өмнөх мөрөөс зөв гарсан байна.", "This step follows correctly from the one before it.")) for i in (1, 2, 3) if i != n] + [(("Алдаагүй", "There is no mistake"), "wrong-idea", ("$x = 2$ утгыг эхний илэрхийлэл ба мөр бүрд орлуулж шалгаарай.", "Substitute $x = 2$ in the first expression and in every result."))],
             why, ("Мөр бүрийг өмнөх мөртэй нь харьцуулаарай.", "Compare every result with the one before it."), ck + [same(s, right)])


@I_.kind("find-the-mistake", 2, [(-2, 5, 8), (1, -5, 7), (-2, -3, 12)])
def _(p, q, k):
    s, c = p + q, p * q - k
    d = int((s * s - 4 * c) ** 0.5)
    r1, r2 = (-s - d) // 2, (-s + d) // 2
    return P(f"Тэмүүлэн ${fac(p, q)} = {k}$ тэгшитгэлээс шууд ${lin(1, p)} = {k}$ эсвэл ${lin(1, q)} = {k}$ гэж бичжээ. Энэ буруу. Зөв шийдүүдийг олоорой.", f"From ${fac(p, q)} = {k}$ Temuulen wrote ${lin(1, p)} = {k}$ or ${lin(1, q)} = {k}$. This is wrong. Find the right solutions.",
             roots(r1, r2), [(roots(*sorted((k - p, k - q))), "wrong-idea", (f"Үржвэр ${k}$ байхад үржигдэхүүн нь ${k}$ байх албагүй.", f"When the product is ${k}$, a factor need not be ${k}$.")), (roots(*sorted((-p, -q))), "wrong-idea", ("Эдгээр утганд үржвэр тэг болно.", "At these values the product is zero.")), (roots(-r2, -r1), "signs-reversed")],
             (f"Хаалтыг нээж нэг талд шилжүүлбэл ${pol([1, s, c])} = 0$, ${fac(-r1, -r2)} = 0$. Эндээс $x = {r1}$ эсвэл $x = {r2}$.", f"Expand and move everything to one side: ${pol([1, s, c])} = 0$, ${fac(-r1, -r2)} = 0$. So $x = {r1}$ or $x = {r2}$."),
             ("Чанарыг хэрэглэхийн өмнө баруун талд тэг үлдээх хэрэгтэй.", "The right side must be zero before the property is used."), [f"Eq(({r} + ({p}))*({r} + ({q})), {k})" for r in (r1, r2)])


@I_.kind("find-the-mistake", 2, [(2, 2, 3, (1, 6)), (3, 1, 4, (2, 2)), (5, -1, 2, (1, -2))])
def _(g, p, q, w):
    r = [g, g * (p + q), g * p * q]
    f1, f2 = f"({lin(g, g*p)})({lin(1, q)})", f"({lin(1, p)})({lin(g, g*q)})"
    return P(f"Ану ${pol(r)} = {f1}$, Билгүүн ${pol(r)} = {f2}$ гэж задалжээ. Хоёулангийнх нь тэнцэтгэл үнэн боловч задаргаа нь дуусаагүй. Бүрэн задаргааг бичээрэй.", f"Anu wrote ${pol(r)} = {f1}$ and Bilguun wrote ${pol(r)} = {f2}$. Both are true, but neither is finished. Write the complete factoring.",
             m(f"{g}{fac(p, q)}"), [(m(f"{g*g}{fac(p, q)}"), "wrong-idea", (f"${g}$ хоёр хаалтнаас зэрэг гарахгүй. Зөвхөн нэг хаалт ${g}$ тоонд хуваагдана.", f"${g}$ does not come out of both brackets. Only one of them is divisible by ${g}$.")), (m(fac(p, q)), "common-factor-dropped"), (m(f"{g}{fac(*w)}"), "wrong-idea", ("Хаалтыг нээж шалгаарай. Анхны олон гишүүнт гарахгүй байна.", "Check by expanding. It does not give the polynomial back."))],
             (f"${lin(g, g*p)} = {g}({lin(1, p)})$ гэж цааш задарна. Бүрэн задаргаа: ${g}{fac(p, q)}$.", f"${lin(g, g*p)} = {g}({lin(1, p)})$ can be factored further. Completely factored: ${g}{fac(p, q)}$."),
             ("Аль хаалтны хоёр гишүүн ерөнхий хуваагчтай байна вэ?", "In what bracket do the two terms have a common factor?"), [same(f"{g}*(x + ({p}))*(x + ({q}))", sy(r)), same(f"({g}*x + ({g*p}))*(x + ({q}))", sy(r))])


@I_.kind("explain", 3, [
    ("x^2 + 25 > (x + 5)^2", ("Заримдаа, $x < 0$ үед үнэн", "Sometimes, when $x < 0$"), [(("Үргэлж үнэн", "Always"), "wrong-idea", ("$x = 1$ үед шалгаарай: $26$ ба $36$.", "Test $x = 1$: $26$ and $36$.")), (("Хэзээ ч үнэн биш", "Never"), "wrong-idea", ("$x = -1$ үед шалгаарай: $26$ ба $16$.", "Test $x = -1$: $26$ and $16$.")), (("Зөвхөн $x = 0$ үед үнэн", "Only when $x = 0$"), "wrong-idea", ("$x = 0$ үед хоёр тал тэнцүү.", "At $x = 0$ the two sides are equal."))],
     ("$(x + 5)^2 = x^2 + 10x + 25$. Тэнцэтгэл биш $0 > 10x$ болж, зөвхөн сөрөг $x$-д биелнэ.", "$(x + 5)^2 = x^2 + 10x + 25$. The inequality becomes $0 > 10x$, which is true only for negative $x$."), ["(-1)**2 + 25 > (-1+5)**2", "1**2 + 25 < (1+5)**2", same("(x+5)**2 - x**2 - 25", "10*x")]),
    ("(x - 3)^2 = (3 - x)^2", ("Үргэлж үнэн", "Always"), [(("Заримдаа, $x = 3$ үед үнэн", "Sometimes, when $x = 3$"), "wrong-idea", ("$x = 1$ үед ч хоёр тал $4$ байна.", "At $x = 1$ both sides are $4$ as well.")), (("Хэзээ ч үнэн биш", "Never"), "wrong-idea", ("$x = 3$ үед хоёр тал тэг байна.", "At $x = 3$ both sides are zero.")), (("Зөвхөн $x > 3$ үед үнэн", "Only when $x > 3$"), "wrong-idea", ("$x = 1$ үед ч хоёр тал $4$ байна.", "At $x = 1$ both sides are $4$ as well."))],
     ("$x - 3$ ба $3 - x$ эсрэг тоонууд. Эсрэг тоонуудын квадрат тэнцүү: хоёулаа $x^2 - 6x + 9$.", "$x - 3$ and $3 - x$ are opposite numbers. Opposite numbers have equal squares: both are $x^2 - 6x + 9$."), [same("(x-3)**2", "(3-x)**2")]),
    ("x^2 + 9 = (x + 3)(x - 3)", ("Хэзээ ч үнэн биш", "Never"), [(("Үргэлж үнэн", "Always"), "wrong-idea", ("$x = 0$ үед шалгаарай: $9$ ба $-9$.", "Test $x = 0$: $9$ and $-9$.")), (("Заримдаа, $x = 3$ үед үнэн", "Sometimes, when $x = 3$"), "wrong-idea", ("$x = 3$ үед зүүн тал $18$, баруун тал $0$.", "At $x = 3$ the left side is $18$ and the right side $0$.")), (("Зөвхөн $x = 0$ үед үнэн", "Only when $x = 0$"), "wrong-idea", ("$x = 0$ үед шалгаарай: $9$ ба $-9$.", "Test $x = 0$: $9$ and $-9$."))],
     ("Баруун тал $x^2 - 9$. $x^2 + 9 = x^2 - 9$ байхын тулд $9 = -9$ болох ёстой, энэ боломжгүй.", "The right side is $x^2 - 9$. For $x^2 + 9 = x^2 - 9$ we would need $9 = -9$, which is impossible."), [same("(x+3)*(x-3)", "x**2 - 9"), "Ne(9, -9)"])])
def _(c, ans, wrong, why, ck):
    return P(f"${c}$ гэсэн батламж үргэлж үнэн үү, заримдаа үнэн үү, хэзээ ч үнэн биш үү? Заримдаа үнэн бол хэзээ болохыг бичээрэй.", f"Is the claim ${c}$ always, sometimes or never true? If sometimes, say when.",
             ans, wrong, why, ("Хаалтыг нээгээд хоёр талыг харьцуулаарай. Хэд хэдэн тоо орлуулж үзээрэй.", "Expand and compare the two sides. Try a few numbers."), ck)


@I_.kind("explain", 3, [("n^2 + n", "n(n + 1)", 1), ("n^2 - n", "n(n - 1)", -1), ("n^2 + 3n", "n(n + 3)", 3)])
def _(e, f, k):
    o = f"n {sg(k)}"
    return P(f"$n$ дурын бүхэл тоо байхад ${e}$ тэгш тоо байдаг. Яагаад? Үржигдэхүүн болгон задалж тайлбарлаарай.", f"${e}$ is even for every integer $n$. Why? Explain by factoring.",
             (f"${f}$, хоёр үржигдэхүүний нэг нь тэгш", f"${f}$, one of the two factors is even"),
             [((f"$n^2$ үргэлж тэгш", f"$n^2$ is always even"), "wrong-idea", ("$n = 3$ үед $n^2 = 9$ сондгой.", "For $n = 3$, $n^2 = 9$ is odd.")), (("Хоёр гишүүн хоёулаа тэгш", "Both terms are even"), "wrong-idea", ("$n = 1$ үед хоёр гишүүн хоёулаа сондгой.", "For $n = 1$ both terms are odd.")), (("$n$ заавал тэгш тоо байна", "$n$ must be even"), "wrong-idea", ("$n$ дурын бүхэл тоо, сондгой ч байж болно.", "$n$ is any integer and may be odd."))],
             (f"${e} = {f}$. $n$ ба ${o}$ хоёрын ялгавар сондгой тул нэг нь тэгш, нөгөө нь сондгой. Тэгш үржигдэхүүнтэй үржвэр тэгш байна.", f"${e} = {f}$. The numbers $n$ and ${o}$ differ by an odd number, so one is even and the other odd. A product with an even factor is even."),
             (f"$n$ тэгш, сондгой байх хоёр тохиолдолд ${o}$ ямар тоо байх вэ?", f"What kind of number is ${o}$ when $n$ is even, and when it is odd?"), [same(f"n**2 + ({k})*n", f"n*(n + ({k}))"), f"Eq(Mod(7*(7 + ({k})), 2), 0)", f"Eq(Mod(8*(8 + ({k})), 2), 0)"])


@I_.kind("multi-step", 3, [(3, -1, 2, 11), (5, -2, 1, 14), (4, 2, 3, 23)])
def _(a, b, c, v):
    p, q = a + b + 2 * c, a * b - c * c
    x = Q(v - q, p)
    e = f"{fac(a, b)} - (x - {c})^2"
    bad = Q(v - (a * b + c * c), a + b - 2 * c) if a + b != 2 * c else Q(v - a * b - c * c, p)  # there the minus misses only the constant
    return P(f"${e} = {v}$ тэгшитгэлийг бодоорой.", f"Solve ${e} = {v}$.",
             m(f"x = {x}"), [(m(f"x = {rat(Q(v - a*b - c*c, a + b))}"), "no-middle"), (m(f"x = {-x}"), "sign-lost", SIGN), (m(f"x = {rat(bad)}"), "minus-first-only"), (m(f"x = {p}"), "stopped-early", ("Энэ нь $x$-ийн коэффициент.", "That is the coefficient of $x$."))],
             (f"$({pol([1, a+b, a*b])}) - ({pol([1, -2*c, c*c])}) = {pol([p, q])}$. ${pol([p, q])} = {v}$ тул $x = {x}$.", f"$({pol([1, a+b, a*b])}) - ({pol([1, -2*c, c*c])}) = {pol([p, q])}$. Then ${pol([p, q])} = {v}$ gives $x = {x}$."),
             ("Хаалтуудыг нээхэд $x^2$ хорогдоно.", "When the brackets are expanded, $x^2$ cancels."), [f"Eq(({x} + ({a}))*({x} + ({b})) - ({x} - {c})**2, {v})"])


@I_.kind("figure", 3, [(4, 56), (3, 51), (5, 85)])
def _(a, T):
    x = Q(T - a * a, 2 * a)
    fig = geo_fig({"a": (0, 0), "b": (6, 0), "c": (6, 6), "d": (0, 6), "e": (0, 3.8), "f": (3.8, 3.8), "g": (3.8, 0)},
                  [polygon("a", "b", "c", "d", fill=True), polygon("a", "g", "f", "e", fill="paper"), seg("a", "g", "x"), seg("g", "b", str(a)), seg("e", "a", "x"), seg("d", "e", str(a)), seg("b", "c"), seg("c", "d")], height=180)
    return P(f"Том квадратаас жижиг квадратыг хасахад үлдсэн будсан хэсгийн талбай ${T}$. $x$-ийг олоорой.", f"A small square is taken from a large one. The shaded part that is left has area ${T}$. Find $x$.",
             m(x), [(m(x + a), "stopped-early", ("Энэ нь том квадратын тал.", "That is the side of the large square.")), (m(rat(Q(T, 2 * a))), "one-term-only", (f"Булангийн ${a}^2$ талбайг тооцоогүй байна.", f"The corner of area ${a}^2$ was ignored.")), (m(rat(Q(T - a * a, a))), "half-middle", ("Булангийн хажууд хоёр тэгш өнцөгт байна.", "There are two rectangles next to the corner."))],
             (f"$(x + {a})^2 - x^2 = {2*a}x + {a*a}$. ${2*a}x + {a*a} = {T}$ тул $x = {x}$.", f"$(x + {a})^2 - x^2 = {2*a}x + {a*a}$. Then ${2*a}x + {a*a} = {T}$ gives $x = {x}$."),
             ("Будсан хэсгийн талбайг $x$-ээр бичээд хялбарчлаарай.", "Write the shaded area with $x$ and simplify."), [f"Eq(({x} + {a})**2 - ({x})**2, {T})"], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодохын өмнө товч зам хайгаарай.", "Look for a short way before you calculate."),
         ("Олон гишүүнтийн адилтгал, задаргааг шинэ нөхцөлд хэрэглэх.", "Use identities and factoring in unfamiliar situations."),
         ("Том үржвэрийг нээхийн оронд бүтцийг нь ажиглана.", "Study the structure before expanding anything large."))


@X.kind("multi-step", 4, [(3, -2, 5, 1), (2, 1, 4, 81), (4, -1, 3, 27)])
def _(a, b, n, v):
    return P(f"$({lin(a, b)})^{n}$ илэрхийллийн хаалтыг нээж стандарт хэлбэрт бичвэл бүх коэффициент, сул гишүүний нийлбэр хэд болох вэ?", f"$({lin(a, b)})^{n}$ is expanded and written in standard form. What is the sum of all its coefficients, the constant term included?",
             m(v), [(m(a ** n + b ** n), "no-middle", ("Энэ нь зөвхөн эхний ба сүүлийн коэффициентийн нийлбэр.", "That adds only the first and the last coefficient.")), (m(a ** n), "one-term-only", ("Энэ нь зөвхөн тэргүүлэх коэффициент.", "That is only the leading coefficient.")), (m((a - b) ** n), "sign-lost", SIGN), (m((a + b) * n), "sum-not-product")],
             (f"$x = 1$ үед гишүүн бүр коэффициенттэйгээ тэнцүү болно. Нийлбэр нь $({a} {sg(b)})^{n} = {v}$.", f"At $x = 1$ every term equals its coefficient. The sum is $({a} {sg(b)})^{n} = {v}$."),
             ("$x$-ийн ямар утганд гишүүн бүр коэффициенттэйгээ тэнцэх вэ?", "For what $x$ does every term equal its coefficient?"), [f"Eq(expand(({a}*x + ({b}))**{n}).subs(x, 1), {v})"])


@X.kind("multi-step", 5, [(10,), (20,), (30,)])
def _(n):
    v = n * n + 3 * n + 1
    p = n * (n + 3)
    prod = f"{n} \\cdot {n+1} \\cdot {n+2} \\cdot {n+3}"
    return P(f"$\\sqrt{{{prod} + 1}}$ утгыг тооны машингүйгээр олоорой.", f"Find $\\sqrt{{{prod} + 1}}$ without a calculator.",
             m(v), [(m(p), "stopped-early", (f"Энэ нь ${n} \\cdot {n+3}$. Нэгээр зөрж байна.", f"That is ${n} \\cdot {n+3}$. It is one off.")), (m(p + 2), "arith", (f"Энэ нь ${n+1} \\cdot {n+2}$. Нэгээр зөрж байна.", f"That is ${n+1} \\cdot {n+2}$. It is one off.")), (m(n * n + 1), "no-middle")],
             (f"${n} \\cdot {n+3} = {p}$, ${n+1} \\cdot {n+2} = {p+2}$. ${p} \\cdot {p+2} + 1 = ({v} - 1)({v} + 1) + 1 = {v}^2$. Хариу ${v}$.", f"${n} \\cdot {n+3} = {p}$ and ${n+1} \\cdot {n+2} = {p+2}$. ${p} \\cdot {p+2} + 1 = ({v} - 1)({v} + 1) + 1 = {v}^2$. The answer is ${v}$."),
             ("Захын хоёр тоог хооронд нь, дундах хоёрыг хооронд нь үржүүлээрэй.", "Multiply the two outer numbers, then the two inner ones."), [f"Eq(sqrt({n}*{n+1}*{n+2}*{n+3} + 1), {v})"])


@X.kind("open", 5, [(15, [(4, 1), (8, 7)]), (21, [(5, 2), (11, 10)]), (35, [(6, 1), (18, 17)])])
def _(n, sol):
    j = lambda xs: m(",\\ ".join(f"({a},\\ {b})" for a, b in xs))
    ps = [(a - b, a + b) for a, b in sol]
    return P(f"$x$, $y$ эерэг бүхэл тоо бөгөөд $x^2 - y^2 = {n}$. $(x,\\ y)$ хосыг бүгдийг нь олоорой.", f"$x$ and $y$ are positive integers with $x^2 - y^2 = {n}$. Find all the pairs $(x,\\ y)$.",
             j(sol), [(j(sol[:1]), "stopped-early", (f"${n} = 1 \\cdot {n}$ тохиолдлыг мартжээ.", f"The case ${n} = 1 \\cdot {n}$ was forgotten.")), (j([(b, a) for a, b in sol]), "swapped", ("$x$ нь $y$-ээс их байх ёстой.", "$x$ has to be larger than $y$.")), (j([(b, a) for a, b in ps]), "stopped-early", ("Эдгээр нь $x + y$ ба $x - y$ утгууд.", "These are the values of $x + y$ and $x - y$."))],
             (f"$(x - y)(x + y) = {n}$. $x - y < x + y$ тул " + ", ".join(f"${a} \\cdot {b}$" for a, b in ps) + " гэсэн хоёр тохиолдол бий. Эндээс " + " ба ".join(m(f"({a},\\ {b})") for a, b in sol) + ".", f"$(x - y)(x + y) = {n}$. Since $x - y < x + y$, there are two cases, " + ", ".join(f"${a} \\cdot {b}$" for a, b in ps) + ". They give " + " and ".join(m(f"({a},\\ {b})") for a, b in sol) + "."),
             ("Зүүн талыг үржигдэхүүн болгон задлаад, баруун талын тоог хоёр тооны үржвэр болгоорой.", "Factor the left side and write the number on the right as a product of two numbers."), [f"Eq({a}**2 - {b}**2, {n})" for a, b in sol] + [f"Eq(divisor_count({n}), 4)"])


PARTS = [A, B, C, D, E, G_, H_, I_, X]
