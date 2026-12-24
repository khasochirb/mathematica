# -*- coding: utf-8 -*-
"""Algebra 1 · Polynomials and factoring.

Skill: add, subtract and multiply polynomials, use the two squares and the
conjugate pair as patterns, and run multiplication backwards: common factor,
product and sum, splitting the middle term, difference of squares.
What goes wrong: the minus reaches only the first term, two of the four
products are skipped, the middle term of a square is dropped, the 1 left by a
common factor is lost, the signs of the two numbers are swapped, factoring
stops too early.
Can do it: see the pattern in an unfamiliar figure, number puzzle or story and
use a product or a factored form to answer it.
Equations of the second degree belong to the next unit: every equation here
loses its square term or is settled by a pattern.
"""
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, W, big, geo_fig, lin, plane, polygon, circle, rat, seg, table

UNIT, PREFIX = "polynomials-and-factoring", "alg1-pf"
TITLE = ("Олон гишүүнт ба үржигдэхүүнд задлах", "Polynomials & Factoring")
BLURB = ("Олон гишүүнтийг нэмэх, хасах, үржүүлэх, хураангуй үржүүлэхийн адилтгалууд, ерөнхий үржигдэхүүн, бүлэглэх арга, гурван гишүүнт ба квадратын ялгаврыг задлах.",
         "Adding, subtracting and multiplying polynomials, the special products, common factors, grouping, trinomials and the difference of squares.")
MASTERY = {
    "skill": ("Олон гишүүнтийг нэмж, хасаж, үржүүлэх, мөн үржигдэхүүн болгон бүрэн задлах.",
              "Add, subtract and multiply polynomials, and factor them completely."),
    "mistakes": [
        ("Хасахдаа зөвхөн эхний гишүүний тэмдгийг өөрчлөх.", "Changing the sign of the first term only when subtracting."),
        ("$(a + b)^2 = a^2 + b^2$ гэж бичиж, дунд гишүүнийг орхих.", "Writing $(a + b)^2 = a^2 + b^2$ and losing the middle term."),
        ("Ерөнхий үржигдэхүүнийг гаргасны дараа үлдэх $1$-ийг орхих.", "Losing the $1$ that is left after a common factor is taken out."),
        ("Үржвэр ба нийлбэрт таарах хоёр тооны тэмдгийг солих.", "Swapping the signs of the two numbers that fit the product and the sum."),
        ("Цааш задрах үржигдэхүүн байхад зогсох.", "Stopping while a factor can still be factored."),
    ],
    "canDo": ("Танил бус зураг, тооны оньсого, өгүүлбэртэй бодлогоос хураангуй үржүүлэхийн адилтгал эсвэл ерөнхий үржигдэхүүнийг олж харан, түүгээрээ бодно.",
              "Spot a special product or a common factor in an unfamiliar figure, number puzzle or story and solve the problem with it."),
}
WHY.update({
    "sign-lost": ("Тэмдгийг алдсан байна. Хаалтыг дахин нээж шалгаарай.", "A sign is wrong. Expand again and check it."),
    "arith": ("Тооцоогоо дахин шалгаарай.", "Check the arithmetic again."),
    "middle-missing": ("Дунд гишүүнийг орхижээ: $(a + b)^2 = a^2 + 2ab + b^2$.", "The middle term is missing: $(a + b)^2 = a^2 + 2ab + b^2$."),
    "middle-not-doubled": ("Дунд гишүүн $ab$ биш, $2ab$ байна.", "The middle term is $2ab$, not $ab$."),
    "signs-swapped": ("Хоёр хаалтын тэмдэг хоёулаа эсрэг байна. Хаалтыг нээвэл дунд гишүүний тэмдэг эсрэг гарна.", "The signs in both brackets are the opposite ones. Expanding gives the middle term with the opposite sign."),
})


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


def grid_rect(cols, rows, cells, tops=(), lefts=(), height=170, shade=(), weight=0):
    """A rectangle cut into cols x rows; cells[r][c] is a label, top row first.
    weight: hidden copies of the top left corner, so that a label in the very middle has a side to be pushed to."""
    X, Y = [0], [0]
    for w in cols:
        X.append(X[-1] + w)
    for h in rows:
        Y.append(Y[-1] - h)
    pts = {f"p{r}{c}": (X[c], Y[r]) for r in range(len(Y)) for c in range(len(X))}
    pts.update({f"w{i}": (X[0], Y[0]) for i in range(weight)})
    n, k = len(rows), len(cols)
    O = [polygon(f"p{r}{c}", f"p{r}{c+1}", f"p{r+1}{c+1}", f"p{r+1}{c}", fill=True) for r, c in shade]
    O += [seg(f"p{r}0", f"p{r}{k}") for r in range(1, n + 1)] + [seg(f"p0{c}", f"p{n}{c}") for c in range(1, k + 1)]
    O += [seg(f"p0{c}", f"p0{c+1}", tops[c] if c < len(tops) else None) for c in range(k)]
    O += [seg(f"p{r}0", f"p{r+1}0", lefts[r] if r < len(lefts) else None) for r in range(n)]
    T = [((X[c] + X[c + 1]) / 2, (Y[r] + Y[r + 1]) / 2, cells[r][c]) for r in range(n) for c in range(k) if cells[r][c]]
    return drawing(pts, O, T, height)


def br(p, q, x="x"):
    """(px + q), the brackets included."""
    return f"({lin(p, q, x)})"


def sbr(p, q, x="x"):
    return f"(({p})*{x} + ({q}))"


def num(v):
    """A pupil's decimal: 8.5, 2.7, 46."""
    return f"{float(v):g}"


ASN = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}
ASK = ("Хариуг «үргэлж», «заримдаа» эсвэл «хэзээ ч үгүй» гэж бичээрэй.", "Write always, sometimes or never.")


def claim(mn, en, right, no, why, hint, check):
    """A claim that is always, sometimes or never true; no = feedback for each other word, then for 'only for x = 0'."""
    rest = [k for k in "ASN" if k != right]
    return P(f"Дараах батламж хэр олон тохиолдолд үнэн бэ? «{mn}» {ASK[0]}", f"How often is this claim true? “{en}” {ASK[1]}", ASN[right],
             [(ASN[k], "wrong-idea", no[i]) for i, k in enumerate(rest)] + [(("зөвхөн нэг тохиолдолд", "in exactly one case"), "wrong-idea", no[2])], why, hint, check)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Нэмэх, хасах", "Adding and subtracting"),
         ("Төсөөтэй гишүүдийг нэгтгэж, хариуг стандарт хэлбэрт бичнэ.", "Combine like terms and write the answer in standard form."),
         ("Олон гишүүнтийг стандарт хэлбэрт бичих, нэмэх, хасах.", "Write a polynomial in standard form, add and subtract."),
         ("Хасахдаа хаалтан доторх гишүүн бүрийн тэмдгийг өөрчилнө.", "When you subtract, change the sign of every term in the bracket."))


@A.kind("direct", 1, [("5x - 2x^3 + 4 + 2x^3 - x^2", 2, 3, (-1, 5, 4)), ("7 + 3x^4 - 6x - 3x^4 + 2x^2", 3, 4, (2, -6, 7)), ("x^2 - 4x^5 - 9 + 8x + 4x^5", 4, 5, (1, 8, -9))])
def _(t, c, n, cs):
    s = t.replace("^", "**").replace("x", "*x").replace("- *", "- ").replace("+ *", "+ ")
    s = s[1:] if s[0] == "*" else s
    return P(f"${t}$ илэрхийллийг хялбарчилж, стандарт хэлбэрт бичээрэй.", f"Simplify ${t}$ and write it in standard form.",
             pm(cs), [(f"${2*c}x^{n} {'+' if cs[0] > 0 else '-'} {pol([abs(cs[0]), *cs[1:]])}$", "opposite-terms", (f"$x^{n}$ агуулсан хоёр гишүүн эсрэг тэмдэгтэй. Нийлбэр нь $0$.", f"The two terms with $x^{n}$ are opposite. Their sum is $0$.")),
                      (pm([-cs[0], *cs[1:]]), "sign-lost", ("$x^2$-ын өмнөх тэмдгийг алджээ.", "The sign in front of $x^2$ is wrong.")),
                      (pm([cs[0] + cs[1], 0, cs[2]]), "unlike-combined", ("$x^2$ ба $x$ нь төсөөтэй гишүүд биш тул нэгтгэж болохгүй.", "$x^2$ and $x$ are not like terms, so they do not combine."))],
             (f"$-{c}x^{n}$ ба ${c}x^{n}$ гишүүдийн нийлбэр $0$. Үлдсэн гишүүдийг илтгэгч нь буурах дарааллаар бичвэл ${pol(cs)}$.", f"$-{c}x^{n}$ and ${c}x^{n}$ add up to $0$. The other terms by falling power are ${pol(cs)}$."),
             ("Хамгийн том илтгэгчтэй хоёр гишүүнийг эхлээд харьцуулаарай.", "First compare the two terms with the highest power."), [same(s, sy(cs))])


@A.kind("reverse", 2, [(5, 0, 8, 2), (7, 3, 0, 6), (4, 0, 0, 9)])
def _(a, b, c, d):
    v = 1000 * a + 100 * b + 10 * c + d
    cs = [a, b, c, d]
    squeezed = [t for t in cs if t]
    return P(f"$P(x)$ олон гишүүнтийн коэффициентүүд ба сул гишүүн нь $0$-ээс $9$ хүртэлх бүхэл тоонууд. $P(10) = {v}$ бол $P(x)$-ийг олоорой.", f"The coefficients and the constant term of a polynomial $P(x)$ are whole numbers from $0$ to $9$. If $P(10) = {v}$, find $P(x)$.",
             pm(cs), [(pm(squeezed), "zero-digit-skipped", (f"Тооны $0$ цифрийг алгасжээ. Энд $P(10) = {sum(t*10**(len(squeezed)-1-i) for i, t in enumerate(squeezed))}$ болно.", f"A digit $0$ was skipped. Here $P(10) = {sum(t*10**(len(squeezed)-1-i) for i, t in enumerate(squeezed))}$.")),
                      (m(pol([*cs, 0])), "power-off-by-one", ("Илтгэгч бүр нэгээр их байна. Нэгжийн цифр нь $x$-гүй гишүүн.", "Every power is one too high. The ones digit is the term without $x$.")),
                      (pm(cs[::-1]), "reversed", ("Цифрүүдийг урвуу дарааллаар авчээ. Мянгатын цифр $x^3$-ийн коэффициент болно.", "The digits were read backwards. The thousands digit belongs to $x^3$."))],
             (f"${v} = " + " + ".join(f"{t} \\cdot {10**(3-i)}" for i, t in enumerate(cs) if t) + f"$ бөгөөд $x = 10$ үед $x^3 = 1000$, $x^2 = 100$. Иймд $P(x) = {pol(cs)}$.", f"${v} = " + " + ".join(f"{t} \\cdot {10**(3-i)}" for i, t in enumerate(cs) if t) + f"$, and at $x = 10$ we have $x^3 = 1000$ and $x^2 = 100$. So $P(x) = {pol(cs)}$."),
             ("Тоог мянгат, зуут, аравт, нэгжээр нь задлаарай.", "Split the number into thousands, hundreds, tens and ones."), [f"Eq(({sy(cs)}).subs(x, 10), {v})"])


@A.kind("figure", 1, [((3, 1), (2, 5), (4, -2), 3), ((1, 0, 2), (3, 0), (1, 3, -1), 2), ((5, -3), (1, 8), (2, -1, 1), 2)])
def _(p, q, r, at):
    total = add(add(p, q), r)
    a, b, c = (float(sp.sympify(sy(t)).subs("x", at)) for t in (p, q, r))
    assert a + b > c and a + c > b and b + c > a and min(a, b, c) > 0
    half = add(total, p, -1)
    wrong = add(half, [q[0], *[-t for t in q[1:]]], -1)
    # base 6, left side p, right side q
    fig = geo_fig({"A": (0, 0), "B": (6, 0), "C": (2.4, 3.4)}, [seg("A", "C", uni(pol(p))), seg("C", "B", uni(pol(q))), seg("A", "B", "?")], height=160)
    return P(f"Гурвалжны периметр ${pol(total)}$. Зурагт «?» тэмдэглэсэн талын уртыг олоорой.", f"The perimeter of the triangle is ${pol(total)}$. Find the side marked “?”.",
             pm(r), [(pm(half), "stopped-early", ("Зөвхөн нэг талыг хасжээ. Нөгөө мэдэгдэж байгаа талыг бас хасна.", "Only one side was subtracted. Subtract the other known side as well.")),
                     (pm(add(p, q)), "stopped-early", ("Энэ нь мэдэгдэж байгаа хоёр талын нийлбэр. Үүнийг периметрээс хасна.", "That is the sum of the two known sides. Subtract it from the perimeter.")),
                     (pm(add(total, add(p, q))), "sign-lost", ("Хоёр талыг периметрээс хасахын оронд нэмжээ.", "The two sides were added to the perimeter instead of subtracted."))],
             (f"Мэдэгдэж байгаа хоёр талын нийлбэр ${pol(add(p, q))}$. ${pol(total)} - ({pol(add(p, q))}) = {pol(r)}$.", f"The two known sides add up to ${pol(add(p, q))}$. ${pol(total)} - ({pol(add(p, q))}) = {pol(r)}$."),
             ("Эхлээд мэдэгдэж байгаа хоёр талыг нэмээрэй.", "Add the two known sides first."), [same(f"({sy(p)}) + ({sy(q)}) + ({sy(r)})", sy(total))], fig=fig)


@A.kind("find-the-mistake", 2, [((3, -2, 5), (1, 4, -1), ("Сараа", "Saraa")), ((2, 5, -3), (4, -1, 2), ("Тэмүүлэн", "Temuulen")), ((-1, 6, 4), (2, 3, -5), ("Номин", "Nomin"))])
def _(p, q, nm):
    s, d = add(p, q), add(p, q, -1)
    return P(f"{nm[0]} нэг олон гишүүнтээс ${pol(q)}$ олон гишүүнтийг хасах ёстой байтал андуурч нэмээд ${pol(s)}$ гэж гаргажээ. Зөв хасахад ямар хариу гарах вэ?", f"{nm[1]} had to subtract ${pol(q)}$ from a polynomial. She or he added it by mistake and got ${pol(s)}$. What is the right answer?".replace("She or he", "He" if nm[1] == "Temuulen" else "She"),
             pm(d), [(pm(p), "stopped-early", ("Энэ нь анхны олон гишүүнт. Үүнээс нэг удаа хасах үлджээ.", "That is the first polynomial. The subtraction still has to be done.")),
                     (pm(add(p, [q[0], -q[1], -q[2]], -1)), "first-sign-only", ("Сүүлийн хасалтад зөвхөн эхний гишүүний тэмдгийг өөрчилжээ.", "In the last subtraction only the first term changed its sign.")),
                     (pm(add(s, q)), "sign-lost", ("Хасахын оронд дахин нэг удаа нэмжээ.", "The polynomial was added once more instead of subtracted."))],
             (f"Анхны олон гишүүнт: ${pol(s)} - ({pol(q)}) = {pol(p)}$. Зөв хариу: ${pol(p)} - ({pol(q)}) = {pol(d)}$.", f"The first polynomial: ${pol(s)} - ({pol(q)}) = {pol(p)}$. The right answer: ${pol(p)} - ({pol(q)}) = {pol(d)}$."),
             ("Эхлээд анхны олон гишүүнтийг сэргээгээрэй.", "Recover the first polynomial before anything else."), [same(f"({sy(s)}) - 2*({sy(q)})", sy(d))])


@A.kind("figure", 3, [((2, 1), (1, 3), (1, -2)), ((3, -1), (1, 2), (2, 4)), ((1, 4), (2, -1), (-1, 3))])
def _(e, a, b):
    # e in the middle; every row, column and diagonal adds up to 3e
    c00, c01, c02 = add(e, b, -1), add(e, add(a, b)), add(e, a, -1)
    c10, c20 = add(e, add(a, b, -1), -1), add(e, a)
    S3 = add(add(c00, c01), c02)
    assert S3 == [3 * t for t in e] and add(add(c00, c10), c20) == S3 and add(add(c20, e), c02) == S3
    u = lambda t: uni(pol(t))
    fig = grid_rect((3.6, 3.6, 3.6), (1.5, 1.5, 1.5), [[u(c00), u(c01), u(c02)], [u(c10), "?", ""], ["", "", ""]], height=190, weight=8)
    return P("Мөр, багана, диагональ бүрийн гурван илэрхийллийн нийлбэр ижил. «?» нүдэнд байх илэрхийллийг олоорой.", "The three expressions in each row, column and diagonal have the same sum. Find the expression in the cell marked “?”.",
             pm(e), [(pm(c20), "other-cell", ("Энэ нь зүүн доод нүд. Одоо диагоналийг ашиглана.", "That is the bottom left cell. Now use the diagonal.")), (pm(S3), "stopped-early", ("Энэ нь мөрийн нийлбэр.", "That is the sum of a row.")),
                     (pm(add(S3, c10, -1)), "stopped-early", ("Энэ нь дунд мөрийн үлдсэн хоёр нүдний нийлбэр.", "That is the sum of the two other cells of the middle row."))],
             (f"Дээд мөрийн нийлбэр ${pol(S3)}$. Зүүн доод нүд: ${pol(S3)} - ({pol(add(c00, c10))}) = {pol(c20)}$. Диагоналиас: ${pol(S3)} - ({pol(add(c20, c02))}) = {pol(e)}$.", f"The top row adds up to ${pol(S3)}$. The bottom left cell is ${pol(S3)} - ({pol(add(c00, c10))}) = {pol(c20)}$. The diagonal gives ${pol(S3)} - ({pol(add(c20, c02))}) = {pol(e)}$."),
             ("Дээд мөрийн нийлбэрээс эхэлж, дараа нь зүүн доод нүдийг олоорой.", "Start with the sum of the top row, then find the bottom left cell."), [same(f"({sy(c00)}) + ({sy(c01)}) + ({sy(c02)})", f"({sy(c02)}) + ({sy(e)}) + ({sy(c20)})"), same(f"({sy(c00)}) + ({sy(c10)}) + ({sy(c20)})", sy(S3))], fig=fig)


@A.kind("reverse", 3, [((3, 1, -2), (1, -4, 5)), ((2, -3, 4), (-1, 2, 6)), ((1, 5, -1), (4, -2, -3))])
def _(p, q):
    s, d = add(p, q), add(p, q, -1)
    return P(f"$P(x) + Q(x) = {pol(s)}$, $P(x) - Q(x) = {pol(d)}$ бол $Q(x)$-ийг олоорой.", f"$P(x) + Q(x) = {pol(s)}$ and $P(x) - Q(x) = {pol(d)}$. Find $Q(x)$.",
             pm(q), [(pm(p), "other-one", ("Энэ нь $P(x)$. Тэнцэтгэлүүдийг нэмэхийн оронд хасна.", "That is $P(x)$. Subtract the equations instead of adding them.")), (pm([2 * t for t in q]), "stopped-early", ("Энэ нь $2Q(x)$. Хоёрт хуваах үлджээ.", "That is $2Q(x)$. It still has to be divided by two.")),
                     (pm([-t for t in q]), "sign-lost", ("Хасах дарааллыг сольжээ. Энэ нь $-Q(x)$.", "The order of the subtraction was swapped. That is $-Q(x)$."))],
             (f"Эхний тэнцэтгэлээс хоёр дахийг хасвал $2Q(x) = {pol([2*t for t in q])}$, эндээс $Q(x) = {pol(q)}$.", f"Subtracting the second equation from the first gives $2Q(x) = {pol([2*t for t in q])}$, so $Q(x) = {pol(q)}$."),
             ("Тэгшитгэлийн системийг хасаж боддогтой адил.", "It works like a system of equations solved by subtraction."), [same(f"(({sy(s)}) - ({sy(d)}))/2", sy(q))])


@A.kind("explain", 3, [0, 1, 2])
def _(i):
    one = ("Зэрэг нь хэд болохыг нэг жишээгээр биш, тэргүүлэх гишүүдээр нь шийднэ.", "Look at the leading terms, not at a single example.")
    return [
        lambda: claim("Зэрэг нь $2$ байх хоёр олон гишүүнтийн нийлбэрийн зэрэг $2$ байна.", "The sum of two polynomials of degree $2$ has degree $2$.", "S",
                      [("$x^2 + 3x$ ба $-x^2 + 1$-ийн нийлбэр $3x + 1$. Зэрэг нь $1$ болжээ.", "The sum of $x^2 + 3x$ and $-x^2 + 1$ is $3x + 1$. Its degree is $1$."), ("$x^2$ ба $3x^2$-ын нийлбэр $4x^2$. Зэрэг нь $2$ хэвээр байна.", "The sum of $x^2$ and $3x^2$ is $4x^2$. The degree is still $2$."), ("Үнэн болох жишээ олон бий: $x^2 + 3x^2$, $2x^2 + 5x^2$.", "There are many examples where it is true: $x^2 + 3x^2$, $2x^2 + 5x^2$.")],
                      ("$x^2 + 3x^2 = 4x^2$ үед үнэн. $(x^2 + 3x) + (-x^2 + 1) = 3x + 1$ үед худал. Иймд заримдаа үнэн.", "It is true for $x^2 + 3x^2 = 4x^2$ and false for $(x^2 + 3x) + (-x^2 + 1) = 3x + 1$. So it is sometimes true."), ("$x^2$-ын коэффициентүүд эсрэг тоо байвал юу болох вэ?", "What happens if the coefficients of $x^2$ are opposite numbers?"), ["Eq(degree(4*x**2), 2)", "Eq(degree(expand((x**2 + 3*x) + (-x**2 + 1))), 1)"]),
        lambda: claim("Зэрэг нь $3$ ба $2$ байх хоёр олон гишүүнтийн нийлбэрийн зэрэг $3$ байна.", "The sum of a polynomial of degree $3$ and one of degree $2$ has degree $3$.", "A",
                      [("$x^3$ агуулсан гишүүн ганц тул хэзээ ч хорогдохгүй. Худал болох жишээ байхгүй.", "There is only one term with $x^3$, so nothing can cancel it. No example makes the claim false."), ("$x^3 + x^2$-ын зэрэг $3$ тул үнэн болох жишээ бий.", "The degree of $x^3 + x^2$ is $3$, so there are examples where it is true."), one],
                      ("Нийлбэрт $x^3$ агуулсан гишүүн ганц байна. Түүнтэй төсөөтэй гишүүн байхгүй тул хорогдохгүй. Батламж үргэлж үнэн.", "The sum has just one term with $x^3$. It has no like term, so it cannot cancel. The claim is always true."), ("$x^3$ агуулсан гишүүнийг хорогдуулах гишүүн байна уу?", "Is there a term that could cancel the one with $x^3$?"), ["Eq(degree(expand(x**3 + (5*x**2 - 4*x))), 3)", "Eq(degree(expand(-2*x**3 + x - x**2)), 3)"]),
        lambda: claim("Зэрэг нь $4$ ба $1$ байх хоёр олон гишүүнтийн ялгаврын зэрэг $3$ байна.", "The difference of a polynomial of degree $4$ and one of degree $1$ has degree $3$.", "N",
                      [("Зэргүүдийг хасдаггүй. $x^4 - x$-ийн зэрэг $4$.", "Degrees are not subtracted. The degree of $x^4 - x$ is $4$."), ("$x^4$ агуулсан гишүүн хорогдох боломжгүй тул үнэн болох жишээ олдохгүй.", "The term with $x^4$ cannot cancel, so there is no example where the claim is true."), ("Тийм ганц тохиолдол ч байхгүй: $x^4$ агуулсан гишүүн үргэлж үлдэнэ.", "There is not even one such case: the term with $x^4$ always stays.")],
                      ("Ялгаварт $x^4$ агуулсан гишүүн ганц бөгөөд хорогдохгүй. Зэрэг нь үргэлж $4$ тул батламж хэзээ ч үнэн биш.", "The difference has just one term with $x^4$ and it does not cancel. The degree is always $4$, so the claim is never true."), ("$x^4$ агуулсан гишүүн юу болох вэ?", "What happens to the term with $x^4$?"), ["Eq(degree(expand(x**4 - x)), 4)", "Eq(degree(expand((2*x**4 + x**3) - (5*x + 1))), 4)"]),
    ][i]()


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Үржүүлэх", "Multiplying"),
         ("Гишүүн бүрийг гишүүн бүрээр үржүүлж, төсөөтэй гишүүдийг нэгтгэнэ.", "Multiply every term by every term and combine like terms."),
         ("Олон гишүүнтүүдийн үржвэрийг стандарт хэлбэрт бичих, үржвэрийг ашиглан бодлого бодох.", "Write a product of polynomials in standard form and use products to solve problems."),
         ("Нэгтгэхийн өмнө хэдэн үржвэр гарах ёстойг тоолно. Хариуг $x = 1$ үед шалгана.", "Count the products before you combine. Check the answer at $x = 1$."))


@B.kind("reverse", 1, [(-3, (4, -2, 1)), (5, (3, 1, -2)), (-2, (6, -5, -1))])
def _(k, q):
    r = mul([k, 0], q)
    return P(f"${lin(k, 0)} \\cdot M = {pol(r)}$ тэнцэтгэл $x$-ийн бүх утгад үнэн. $M$ олон гишүүнтийг олоорой.", f"${lin(k, 0)} \\cdot M = {pol(r)}$ is true for every $x$. Find the polynomial $M$.",
             pm(q), [(pm([q[0], q[1], 0]), "one-forgotten", (f"Сүүлийн гишүүнийг орхижээ: ${pol(r[2:])}$ гишүүн ${lin(k, 0)}$-ийг ямар тоогоор үржүүлэхэд гарах вэ?", f"The last term is missing: by what is ${lin(k, 0)}$ multiplied to give ${pol(r[2:])}$?")),
                     (pm([q[0], -q[1], -q[2]]), "sign-lost", ("Сүүлийн хоёр гишүүний тэмдэг буруу. Үржүүлж шалгаарай.", "The last two signs are wrong. Multiply back and check.")),
                     (pm([q[0], q[1], q[2], 0]), "power-lost", (f"Зөвхөн ${k}$ тоонд хуваажээ. $x$-д бас хуваана.", f"This divides by ${k}$ only. Divide by $x$ too."))],
             (f"Гишүүн бүрийг ${lin(k, 0)}$-д хуваавал $M = {pol(q)}$ гарна. Шалгавал ${lin(k, 0)}({pol(q)}) = {pol(r)}$.", f"Dividing every term by ${lin(k, 0)}$ gives $M = {pol(q)}$. Check: ${lin(k, 0)}({pol(q)}) = {pol(r)}$."),
             ("Баруун талын гишүүн бүр ямар үржвэрээс гарсныг олоорой.", "For each term on the right, find the product it came from."), [same(f"({k})*x*({sy(q)})", sy(r))])


@B.kind("figure", 2, [((1, 2), (3, 4), (2, 0)), ((1, 1), (2, 5), (4, 0)), ((1, 0), (3, 2), (1, 3))])
def _(p, q, h):
    s = add(p, q)
    full = mul(s, h)
    r = [Q(t, 2) for t in full]
    assert all(t.q == 1 for t in r)
    fig = drawing({"A": (0, 0), "B": (6.4, 0), "C": (4.6, 3), "D": (1.4, 3), "H": (1.4, 0)}, [seg("A", "B", uni(pol(q))), seg("B", "C"), seg("C", "D", uni(pol(p))), seg("D", "A"), seg("D", "H", dashed=True), {"kind": "angle", "at": "H", "from": "D", "to": "B", "right": True}], [(2.1, 2.0, uni(pol(h)))], height=170)
    return P("Трапецын талбайг олж, хаалтгүйгээр стандарт хэлбэрт бичээрэй.", "Find the area of the trapezoid. Write it without brackets, in standard form.",
             pm(r), [(pm(full), "half-forgotten", ("$2$-т хуваахаа мартжээ.", "The division by $2$ is missing.")), (pm(mul(q, h)), "one-base", ("Зөвхөн урт суурийг өндрөөр үржүүлжээ. Энэ нь тэгш өнцөгтийн талбай.", "Only the longer base was multiplied by the height. That is the area of a rectangle.")),
                     (pm(mul(p, h)), "one-base", ("Зөвхөн богино суурийг өндрөөр үржүүлжээ.", "Only the shorter base was multiplied by the height."))],
             (f"Хоёр суурийн нийлбэр ${pol(s)}$. Талбай $\\frac{{1}}{{2}}({pol(s)})" + (f"({pol(h)})" if h[1] else f" \\cdot {pol(h)}") + f" = {pol(r)}$.", f"The bases add up to ${pol(s)}$. The area is $\\frac{{1}}{{2}}({pol(s)})" + (f"({pol(h)})" if h[1] else f" \\cdot {pol(h)}") + f" = {pol(r)}$."),
             ("Трапецын талбай нь хоёр суурийн нийлбэрийг өндрөөр үржүүлсний хагас.", "The area of a trapezoid is half of the sum of the bases times the height."), [same(f"(({sy(p)}) + ({sy(q)}))*({sy(h)})/2", sy(r))], fig=fig)


@B.kind("figure", 2, [((1, 2), (-1, 1)), ((2, -1), (1, 3)), ((-2, 3), (1, -2))])
def _(f, g):
    r = mul(f, g)
    return P("Зурагт $f$ ба $g$ функцийн графикийг өгчээ. $f(x) \\cdot g(x)$ үржвэрийг стандарт хэлбэрт бичээрэй.", "The picture shows the graphs of $f$ and $g$. Write the product $f(x) \\cdot g(x)$ in standard form.",
             pm(r), [(pm([r[0], 0, r[2]]), "cross-terms-missing", ("Зөвхөн эхний ба сүүлийн гишүүдийг үржүүлжээ. Дундах хоёр үржвэр дутуу.", "Only the first and the last terms were multiplied. Two products in the middle are missing.")), (pm(add(f, g)), "wrong-operation", ("Энэ нь нийлбэр. Функцүүдийг үржүүлнэ.", "That is the sum. The functions have to be multiplied.")),
                     (pm([r[0], -r[1], r[2]]), "sign-lost", ("Дунд гишүүний тэмдэг буруу.", "The sign of the middle term is wrong."))],
             (f"$f(x) = {lin(*f)}$, $g(x) = {lin(*g)}$. ${br(*f)}{br(*g)} = {pol(r)}$.", f"$f(x) = {lin(*f)}$ and $g(x) = {lin(*g)}$. ${br(*f)}{br(*g)} = {pol(r)}$."),
             ("Шулуун бүрийн налалт ба $y$ тэнхлэгийг огтлох цэгийг уншаарай.", "Read the slope of each line and the point where it crosses the $y$-axis."), [same(sbr(*f) + "*" + sbr(*g), sy(r))], fig=plane(lines=[(*f, "f"), (*g, "g")]))


@B.kind("find-the-mistake", 2, [((3, -2), (2, -5), 3, ("Ану", "Anu")), ((4, 1), (3, 2), 0, ("Билгүүн", "Bilguun")), ((5, 3), (1, -4), 1, ("Энхжин", "Enkhjin"))])
def _(p, q, bad, nm):
    pr = [(p[0], q[0], 2), (p[0], q[1], 1), (p[1], q[0], 1), (p[1], q[1], 0)]
    val = [pol([a * b] + [0] * e) for a, b, e in pr]
    shown = list(val)
    shown[bad] = pol([p[0] * q[0], 0]) if bad == 0 else pol([-pr[bad][0] * pr[bad][1]] + [0] * pr[bad][2])
    r = mul(p, q)
    w = [0, r[1] + r[0], r[2]] if bad == 0 else [r[0], r[1] - 2 * p[0] * q[1], r[2]] if bad == 1 else [r[0], r[1], -r[2]]
    t1, t2, u1, u2 = lin(p[0], 0), rat(p[1]), lin(q[0], 0), rat(q[1])
    pa = lambda t: f"({t})" if t[0] == "-" else t
    left = [f"${a} \\cdot {pa(b)}$" for a, b in ((t1, u1), (t1, u2), (t2, u1), (t2, u2))]
    tb = lambda k: table([("Үржвэр", "Product")[k], *left], [[("Хариу", "Result")[k], *[m(s) for s in shown]]])
    miss = {0: (f"${t1} \\cdot {u1} = {val[0]}$", "$x$-ийн илтгэгчүүдийг нэмээгүй", "the powers of $x$ were not added"), 1: (f"${t1} \\cdot ({u2}) = {val[1]}$", "тэмдгийг алдсан", "the sign was lost"), 3: (f"${t2} \\cdot ({u2}) = {val[3]}$", "тэмдгийг алдсан", "the sign was lost")}[bad]
    return P(f"{nm[0]} ${br(*p)}{br(*q)}$ үржвэрийг дөрвөн үржвэрт задалжээ. Нэгийг нь буруу бодсон байна.{tb(0)}${br(*p)}{br(*q)}$ үржвэрийн зөв хариуг стандарт хэлбэрт бичээрэй.", f"{nm[1]} split ${br(*p)}{br(*q)}$ into four products. One of them is wrong.{tb(1)}Write the right answer for ${br(*p)}{br(*q)}$ in standard form.",
             pm(r), [(pm(w), "mistake-kept", ("Хүснэгтийн алдааг засаагүй байна.", "The mistake in the table was not corrected.")), (pm([r[0], 0, r[2]]), "cross-terms-missing", ("Дундах хоёр үржвэрийг орхижээ.", "The two products in the middle were left out.")), (pm([r[0], -r[1], r[2]]), "sign-lost", ("Дунд гишүүний тэмдэг буруу.", "The sign of the middle term is wrong."))],
             (f"{miss[0]} байх ёстой: {miss[1]} байна. Дөрвөн үржвэрийн нийлбэр ${pol(r)}$.", f"It should be {miss[0]}: {miss[2]}. The four products add up to ${pol(r)}$."),
             ("Үржвэр бүрийн тэмдэг ба илтгэгчийг тусад нь шалгаарай.", "Check the sign and the power of each product."), [same(sbr(*p) + "*" + sbr(*q), sy(r))])


@B.kind("figure", 3, [(6, 1, 3), (-2, 8, 2), (-1, 9, 3)])
def _(p, q, s):
    x = Q(s * s - p * q, p + q - 2 * s)
    assert x.q == 1 and x + min(p, q) > 0
    w, h, a = x + max(p, q), x + min(p, q), x + s
    k = Q(6, w)
    w, h, a = (float(t * k) for t in (w, h, a))
    fig = geo_fig({"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "E": (w + 2.2, 0), "F": (w + 2.2 + a, 0), "G": (w + 2.2 + a, a), "H": (w + 2.2, a)},
                  [seg("A", "B", uni(lin(1, max(p, q)))), seg("B", "C"), seg("C", "D"), seg("D", "A", uni(lin(1, min(p, q)))), seg("E", "F", uni(lin(1, s))), seg("F", "G"), seg("G", "H"), seg("H", "E")], height=170)
    return P("Зурагт тэгш өнцөгт ба квадрат байна. Тэдний талбай тэнцүү бол $x$-ийг олоорой.", "The picture shows a rectangle and a square. Their areas are equal. Find $x$.",
             m(x), [(m(x + s), "wrong-quantity", ("Энэ нь квадратын тал.", "That is the side of the square.")), (m(Q(s * s + p * q, p + q - 2 * s)), "sign-lost", ("Тоонуудыг нэг тал руу шилжүүлэхэд тэмдгийг алджээ.", "A sign was lost when the numbers were moved to one side.")),
                    (m(rat(Q(s * s - p * q, p + q))), "middle-missing", (f"${br(1, s)}^2$ илэрхийллийн хаалтыг нээхэд дунд гишүүн ${2*s}x$-ийг орхижээ.", f"The middle term ${2*s}x$ is missing in the expansion of ${br(1, s)}^2$."))],
             (f"${br(1, max(p, q))}{br(1, min(p, q))} = {br(1, s)}^2$, ${pol([1, p+q, p*q])} = {pol([1, 2*s, s*s])}$. $x^2$ хорогдоод {"" if p+q-2*s == 1 else f"${lin(p+q-2*s, 0)} = {s*s-p*q}$, "}$x = {x}$.", f"${br(1, max(p, q))}{br(1, min(p, q))} = {br(1, s)}^2$, ${pol([1, p+q, p*q])} = {pol([1, 2*s, s*s])}$. The $x^2$ terms cancel, {"so " if p+q-2*s == 1 else f"${lin(p+q-2*s, 0)} = {s*s-p*q}$ and "}$x = {x}$."),
             ("Хоёр талбайг хаалтгүй бичээд тэнцүүлээрэй. $x^2$ юу болох вэ?", "Write both areas without brackets and set them equal. What happens to $x^2$?"), [f"Eq(({x}+({p}))*({x}+({q})), ({x}+{s})**2)"], fig=fig)


@B.kind("compare", 3, [0, 1, 2])
def _(i):
    alt = lambda n: " ".join((("+ " if k % 2 == 0 else "- ") if k < n else "") + (f"x^{k}" if k > 1 else "x" if k else "1") for k in range(n, -1, -1))
    plus = lambda n: " + ".join(f"x^{k}" if k > 1 else "x" if k else "1" for k in range(n, -1, -1))
    hint = ("Хаалтыг нээхэд аль гишүүд хоорондоо хорогдохыг ажиглаарай.", "Watch which terms cancel when the brackets are expanded.")
    if i == 0:
        return P(f"$(x - 1)(x + 1) = x^2 - 1$, $(x - 1)(x^2 + x + 1) = x^3 - 1$. Энэ зүй тогтлоор $(x - 1)({plus(5)})$ үржвэр юутай тэнцүүг бичээрэй.", f"$(x - 1)(x + 1) = x^2 - 1$ and $(x - 1)(x^2 + x + 1) = x^3 - 1$. Continue the pattern and write what the product $(x - 1)({plus(5)})$ is equal to.",
                 "$x^6 - 1$", [("$x^5 - 1$", "power-off-by-one", ("$x \\cdot x^5 = x^6$ тул илтгэгч нэгээр өснө.", "$x \\cdot x^5 = x^6$, so the power goes up by one.")), ("$x^6 + 1$", "sign-lost", ("Сүүлийн үржвэр $-1 \\cdot 1 = -1$.", "The last product is $-1 \\cdot 1 = -1$.")), ("$x^6 - x^5 - 1$", "arith", ("$-x^5$ нь $x \\cdot x^4 = x^5$-тай хорогдоно.", "$-x^5$ cancels with $x \\cdot x^4 = x^5$."))],
                 ("$x$-ээр үржүүлэхэд $x^6 + x^5 + x^4 + x^3 + x^2 + x$, $-1$-ээр үржүүлэхэд $-x^5 - x^4 - x^3 - x^2 - x - 1$ гарна. Нийлбэр нь $x^6 - 1$.", "Multiplying by $x$ gives $x^6 + x^5 + x^4 + x^3 + x^2 + x$, and by $-1$ gives $-x^5 - x^4 - x^3 - x^2 - x - 1$. The sum is $x^6 - 1$."), hint, [same("(x-1)*(x**5+x**4+x**3+x**2+x+1)", "x**6-1")])
    if i == 1:
        return P(f"$(x + 1)(x^2 - x + 1) = x^3 + 1$, $(x + 1)({alt(4)}) = x^5 + 1$. Энэ зүй тогтлоор $(x + 1)({alt(6)})$ үржвэр юутай тэнцүүг бичээрэй.", f"$(x + 1)(x^2 - x + 1) = x^3 + 1$ and $(x + 1)({alt(4)}) = x^5 + 1$. Continue the pattern and write what the product $(x + 1)({alt(6)})$ is equal to.",
                 "$x^7 + 1$", [("$x^6 + 1$", "power-off-by-one", ("$x \\cdot x^6 = x^7$ тул илтгэгч нэгээр өснө.", "$x \\cdot x^6 = x^7$, so the power goes up by one.")), ("$x^7 - 1$", "sign-lost", ("Сүүлийн үржвэр $1 \\cdot 1 = 1$.", "The last product is $1 \\cdot 1 = 1$.")), ("$x^7 + x^6 + 1$", "arith", ("$x^6$ нь $x \\cdot (-x^5) = -x^6$-тай хорогдоно.", "$x^6$ cancels with $x \\cdot (-x^5) = -x^6$."))],
                 ("$x$-ээр ба $1$-ээр үржүүлсэн үржвэрүүдийн дундах гишүүд эсрэг тэмдэгтэй тул хорогдоно. $x^7$ ба $1$ үлдэнэ.", "The middle terms of the products by $x$ and by $1$ are opposite and cancel. Only $x^7$ and $1$ are left."), hint, [same("(x+1)*(x**6-x**5+x**4-x**3+x**2-x+1)", "x**7+1")])
    return P("$(x - 1)(x^2 + x + 1) = x^3 - 1$, $(x - 1)(x^3 + x^2 + x + 1) = x^4 - 1$. Энэ зүй тогтлыг $x = 3$ үед ашиглан $1 + 3 + 3^2 + 3^3 + 3^4 + 3^5$ нийлбэрийг олоорой.", "$(x - 1)(x^2 + x + 1) = x^3 - 1$ and $(x - 1)(x^3 + x^2 + x + 1) = x^4 - 1$. Use the pattern at $x = 3$ to find the sum $1 + 3 + 3^2 + 3^3 + 3^4 + 3^5$.",
             "$364$", [("$728$", "stopped-early", ("Энэ нь $3^6 - 1$. $x - 1 = 2$ тоонд хуваах үлджээ.", "That is $3^6 - 1$. It still has to be divided by $x - 1 = 2$.")), ("$121$", "power-off-by-one", ("$3^5 - 1$ тоог $2$-т хуваажээ. Илтгэгч $6$ байна.", "This is $3^5 - 1$ divided by $2$. The power has to be $6$.")), ("$365$", "sign-lost", ("$3^6$ дээр $1$-ийг нэмжээ. Зүй тогтолд $1$-ийг хасна.", "The $1$ was added to $3^6$. The pattern subtracts it."))],
             ("$(3 - 1) \\cdot S = 3^6 - 1 = 728$, эндээс $S = 364$.", "$(3 - 1) \\cdot S = 3^6 - 1 = 728$, so the sum is $S = 364$."), ("Нийлбэрийг $3 - 1$ тоогоор үржүүлбэл юу гарах вэ?", "What do you get when the sum is multiplied by $3 - 1$?"), ["Eq(1 + 3 + 9 + 27 + 81 + 243, 364)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Хураангуй үржүүлэхийн адилтгал", "Special products"),
         ("Нийлбэрийн квадрат, ялгаврын квадрат, хосмог хосын үржвэрийг ашиглана.", "Use the square of a sum, the square of a difference and the product of conjugates."),
         ("Хураангуй үржүүлэхийн адилтгалыг хоёр тийш нь, тоо ба зурагт ашиглах.", "Use the special products both ways, with numbers and with figures."),
         ("$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$, $(a + b)(a - b) = a^2 - b^2$.", "$(a \\pm b)^2 = a^2 \\pm 2ab + b^2$ and $(a + b)(a - b) = a^2 - b^2$."))


@C.kind("direct", 1, [(-1, -4), (-3, 2), (-2, -5)])
def _(a, b):
    r = [a * a, 2 * a * b, b * b]
    return P(f"${br(a, b)}^2$ илэрхийллийн хаалтыг нээгээрэй.", f"Expand ${br(a, b)}^2$.",
             pm(r), [(pm([r[0], -r[1], r[2]]), "sign-lost", ("Дунд гишүүн $2ab$-д хоёр гишүүнийг тэмдэгтэй нь хамт орлуулна.", "Both terms go into the middle term $2ab$ together with their signs.")), (pm([-r[0], r[1], r[2]]), "square-sign", (f"$({lin(a, 0)})^2 = {pol([r[0], 0, 0])}$. Сөрөг гишүүний квадрат эерэг.", f"$({lin(a, 0)})^2 = {pol([r[0], 0, 0])}$. The square of a negative term is positive.")), (pm([r[0], 0, r[2]]), "middle-missing")],
             (f"$({lin(a, 0)})^2 + 2 \\cdot ({lin(a, 0)}) \\cdot {f'({b})' if b < 0 else b} + {f'({b})' if b < 0 else b}^2 = {pol(r)}$.",) * 2,
             (f"${br(a, b)}^2 = {br(-a, -b)}^2$ гэдгийг ашиглаж болно.", f"You may use ${br(a, b)}^2 = {br(-a, -b)}^2$."), [same(sbr(a, b) + "**2", sy(r))])


@C.kind("reverse", 2, [(3, -7, 0), (4, 5, 1), (2, -9, 2)])
def _(p, q, i):
    s, aq, mid = "+" if q > 0 else "-", abs(q), 2 * p * abs(q)
    left, right, a, b, names = [
        (f"({p}x {s} a)^2", f"{p*p}x^2 {s} bx + {q*q}", aq, mid, "a"),
        (f"(ax {s} {aq})^2", f"{p*p}x^2 {s} bx + {q*q}", p, mid, "a"),
        (f"({p}x {s} a)^2", f"{p*p}x^2 {s} {mid}x + b", aq, q * q, "a")][i]
    ans = lambda u, v: f"$a = {u},\\ b = {v}$"
    if i == 2:
        w = [(ans(2 * aq, 4 * q * q), "middle-not-doubled", (f"Дунд гишүүн $2 \\cdot {p}x \\cdot a$. $2$-ыг орхижээ.", f"The middle term is $2 \\cdot {p}x \\cdot a$. The $2$ is missing.")), (ans(aq, 2 * aq), "square-forgotten", ("$b$ нь $2a$ биш, $a^2$.", "$b$ is $a^2$, not $2a$.")), (ans(b, a), "swapped", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped."))]
    else:
        w = [(ans(a, mid // 2), "middle-not-doubled"), (ans((q * q if i == 0 else p * p), 2 * (p * q * q if i == 0 else p * p * aq)), "root-forgotten", (f"$a$-гийн оронд $a^2$-ыг авчээ. {q*q if i == 0 else p*p} тооны квадрат язгуурыг олно.".replace(f" {q*q if i == 0 else p*p} ", f" ${q*q if i == 0 else p*p}$ "), f"That takes $a^2$ for $a$. Find the square root of ${q*q if i == 0 else p*p}$.")), (ans(b, a), "swapped", ("$a$ ба $b$-г сольжээ.", "$a$ and $b$ are swapped."))]
    full = pol([p * p, 2 * p * q, q * q])
    return P(f"$a$, $b$ эерэг тоо бөгөөд ${left} = {right}$ тэнцэтгэл $x$-ийн бүх утгад үнэн. $a$ ба $b$-г олоорой.", f"$a$ and $b$ are positive and ${left} = {right}$ is true for every $x$. Find $a$ and $b$.",
             ans(a, b), w, (f"${br(p, q)}^2 = {full}$ тул $a = {a}$, $b = {b}$.", f"${br(p, q)}^2 = {full}$, so $a = {a}$ and $b = {b}$."),
             ("Эхлээд $a$-г, дараа нь $b$-г олоорой. Дунд гишүүн нь хоёр гишүүний үржвэрийг хоёр дахин авсантай тэнцүү.", "Find $a$ first, then $b$. The middle term is twice the product of the two terms."), [same(sbr(p, q) + "**2", sy([p * p, 2 * p * q, q * q]))] + ([f"Eq(2*{p}*{aq}, {mid})"]))


@C.kind("find-the-mistake", 2, [(1, -5, -1, ("Бат", "Bat")), (2, -3, -1, ("Ананд", "Anand")), (3, 4, 1, ("Саруул", "Saruul"))])
def _(p, q, s, nm):
    c = s * q * q
    x = Q(c - q * q, 2 * p * q)
    L, R_ = f"{br(p, q)}^2", pol([p * p, 0, c])
    sq = pol([p * p, 2 * p * q, q * q])
    w = {0: [("$-5$", "sign-lost", ("$x = -5$ үед зүүн тал $100$, баруун тал $0$.", "At $x = -5$ the left side is $100$ and the right side is $0$.")), ("$0$", "sign-lost", ("$x = 0$ үед зүүн тал $25$, баруун тал $-25$.", "At $x = 0$ the left side is $25$ and the right side is $-25$.")), ("$10$", "arith", ("$x = 10$ үед зүүн тал $25$, баруун тал $75$.", "At $x = 10$ the left side is $25$ and the right side is $75$."))],
         1: [("$3$", "arith", ("$x = 3$ үед зүүн тал $9$, баруун тал $27$.", "At $x = 3$ the left side is $9$ and the right side is $27$.")), ("$0$", "sign-lost", ("$x = 0$ үед зүүн тал $9$, баруун тал $-9$.", "At $x = 0$ the left side is $9$ and the right side is $-9$.")), ("$\\frac{2}{3}$", "inverted", ("Хуваалтыг урвуу хийжээ: $-12x = -18$.", "The division is upside down: $-12x = -18$."))],
         2: [("$1$", "arith", ("$x = 1$ үед зүүн тал $49$, баруун тал $25$.", "At $x = 1$ the left side is $49$ and the right side is $25$.")), ("$-1$", "arith", ("$x = -1$ үед зүүн тал $1$, баруун тал $25$.", "At $x = -1$ the left side is $1$ and the right side is $25$.")), ("$-\\frac{4}{3}$", "wrong-idea", ("Энэ утгад зүүн тал $0$, баруун тал $32$.", "Here the left side is $0$ and the right side is $32$."))]}[p - 1]
    return P(f"{nm[0]} ${L} = {R_}$ гэж бичжээ. Энэ тэнцэтгэл $x$-ийн ганц утгад л үнэн. Тэр утгыг олоорой.", f"{nm[1]} wrote ${L} = {R_}$. This is true for only one value of $x$. Find that value.",
             m(rat(x)), w, (f"Зүүн тал ${sq}$. ${sq} = {R_}$ тэгшитгэлд $x^2$ агуулсан гишүүд хорогдоод ${lin(2*p*q, 0)} = {c-q*q}$, $x = {rat(x)}$.", f"The left side is ${sq}$. In ${sq} = {R_}$ the terms with $x^2$ cancel, so ${lin(2*p*q, 0)} = {c-q*q}$ and $x = {rat(x)}$."),
             ("Зүүн талын хаалтыг зөв нээгээд, хоёр талыг тэнцүүлээрэй.", "Expand the left side correctly, then set the sides equal."), [f"Eq(({p}*Rational({x.p},{x.q})+({q}))**2, {p*p}*Rational({x.p},{x.q})**2+({c}))", f"Eq(expand({sbr(p, q)}**2 - ({p*p}*x**2+({c}))), expand({2*p*q}*x + {q*q-c}))"])


@C.kind("figure", 2, [(8, 3), (7, 2), (10, 3)])
def _(a, b):
    s, d = a + b, a - b
    k = 6 / s
    pt_ = lambda x, y: (x * k, y * k)
    V = {"A": pt_(0, 0), "B": pt_(s, 0), "C": pt_(s, s), "D": pt_(0, s), "E": pt_(a, 0), "F": pt_(a, b), "G": pt_(s, a), "H": pt_(a, a), "I": pt_(b, s), "J": pt_(b, a), "K": pt_(0, b), "L": pt_(b, b)}
    O = [polygon("E", "B", "G", "H", fill=True), polygon("A", "B", "C", "D"), seg("E", "H"), seg("G", "J"), seg("I", "L"), seg("K", "F")]
    r = a * b
    return P(f"Дөрвөн тэнцүү тэгш өнцөгтийг эвлүүлж ${s*s}$ см² талбайтай том квадрат хийв. Голд нь ${d*d}$ см² талбайтай квадрат нүх үлджээ. Нэг тэгш өнцөгтийн талбай хэдэн квадрат сантиметр вэ?", f"Four equal rectangles are put together to make a large square of area ${s*s}$ cm². A square hole of area ${d*d}$ cm² is left in the middle. What is the area of one rectangle, in square centimetres?",
             m(r), [(m(4 * r), "stopped-early", ("Энэ нь дөрвөн тэгш өнцөгтийн нийт талбай.", "That is the area of all four rectangles.")), (m(rat(Q(s * s, 4))), "hole-forgotten", ("Нүхний талбайг хасаагүй байна.", "The hole was not subtracted.")), (m(2 * r), "arith", ("Дөрөвт хуваахын оронд хоёрт хуваажээ.", "The area was divided by two instead of four."))],
             (f"${s*s} - {d*d} = {4*r}$ нь дөрвөн тэгш өнцөгтийн талбай. ${4*r} \\div 4 = {r}$. Энэ бол $(a + b)^2 - (a - b)^2 = 4ab$ адилтгал.", f"${s*s} - {d*d} = {4*r}$ is the area of the four rectangles. ${4*r} \\div 4 = {r}$. This is the identity $(a + b)^2 - (a - b)^2 = 4ab$."),
             ("Том квадратаас нүхийг хасахад юу үлдэх вэ?", "What is left when the hole is taken from the large square?"), [f"Eq(({s*s} - {d*d})/4, {a}*{b})", f"Eq({a}+{b}, sqrt({s*s}))", f"Eq({a}-{b}, sqrt({d*d}))"], fig=geo_fig(V, O, height=180))


@C.kind("direct", 2, [(2026, 0, 2), (1000, 2, 3), (875, 1, 5)])
def _(n, p, q):
    f = lambda d: f"{n}^2" if d == 0 else f"{n-d} \\cdot {n+d}"
    g = lambda d: f"{n}^2" if d == 0 else f"({n}^2 - {d*d})"
    r = q * q - p * p
    return P(f"${f(p)} - {f(q)}$ утгыг тооны машингүйгээр олоорой.", f"Find the value of ${f(p)} - {f(q)}$ without a calculator.",
             m(r), [(m(-r), "sign-lost", ("Хаалтыг нээхэд хоёр дахь квадратын тэмдэг нэмэх болно.", "When the bracket is opened, the second square gets a plus sign.")), (m(q - p) if q - p != r else m(0), "square-forgotten", (f"$(a - b)(a + b)$ үржвэрээс $b$ биш, $b^2$ хасагдана.", "In $(a - b)(a + b)$ it is $b^2$ that is subtracted, not $b$.")), (m(q * q + p * p) if p else m(2 * q * q), "sign-lost", (("Хоёр квадратыг нэмжээ. Тэдний нэг нь хасах тэмдэгтэй үлдэнэ." if p else "Энэ утгыг хоёр дахин авчээ."), ("The two squares were added. One of them keeps its minus sign." if p else "This is twice the right value."))), (m(0), "wrong-idea", ("Хоёр үржвэр ойролцоо ч тэнцүү биш.", "The two products are close but not equal."))],
             (f"${f(q)} = {n}^2 - {q*q}$" + (f", ${f(p)} = {n}^2 - {p*p}$" if p else "") + f". Ялгавар: ${g(p)} - {g(q)} = {r}$.", f"${f(q)} = {n}^2 - {q*q}$" + (f" and ${f(p)} = {n}^2 - {p*p}$" if p else "") + f". The difference is ${g(p)} - {g(q)} = {r}$."),
             (f"Үржвэрийг ${n}$ тооны тусламжтай хосмог хос болгоорой.", f"Write each product as a conjugate pair around ${n}$."), [f"Eq({n-p}*{n+p} - {n-q}*{n+q}, {r})"])


@C.kind("figure", 3, [("y", 3), ("a", 5), ("b", 4)])
def _(v, c):
    e = lambda t: f"${t}$"
    ok = f"x^2 + {v}^2 + {c*c} + 2x{v} + {2*c}x + {2*c}{v}".replace(f"2x{v}", f"2{''.join(sorted('x'+v))}")
    xv = "".join(sorted("x" + v))
    return P("Квадратын талбайг хаалтгүйгээр, хялбарчилсан олон гишүүнт болгон бичээрэй.", "Write the area of the square as a simplified polynomial without brackets.",
             e(ok), [(e(f"x^2 + {v}^2 + {c*c}"), "middle-missing", ("Зөвхөн диагональ дээрх гурван квадратыг тоолжээ. Тэгш өнцөгтүүд үлджээ.", "Only the three squares on the diagonal were counted. The rectangles are missing.")), (e(f"x^2 + {v}^2 + {c*c} + {xv} + {c}x + {c}{v}"), "middle-not-doubled", ("Тэгш өнцөгт бүр хоёр удаа байна. Нэг удаа тоолжээ.", "Each rectangle appears twice. It was counted once.")), (e(f"x^2 + {v}^2 + {2*c} + 2{xv} + {2*c}x + {2*c}{v}"), "square-forgotten", (f"${c}$ талтай квадратын талбай ${2*c}$ биш, ${c*c}$.", f"The area of the square with side ${c}$ is ${c*c}$, not ${2*c}$."))],
             (f"Гурван квадрат: $x^2$, ${v}^2$, ${c*c}$. Тэгш өнцөгтүүд хос хосоороо: $2{xv}$, ${2*c}x$, ${2*c}{v}$. Энэ бол $(x + {v} + {c})^2$.", f"Three squares: $x^2$, ${v}^2$, ${c*c}$. The rectangles come in pairs: $2{xv}$, ${2*c}x$, ${2*c}{v}$. This is $(x + {v} + {c})^2$."),
             ("Есөн хэсгийн талбайг тус бүр олоод, ижлийг нь нэгтгээрэй.", "Find the area of each of the nine parts and combine equal ones."), [same(f"(x + {v} + {c})**2", f"x**2 + {v}**2 + {c*c} + 2*x*{v} + {2*c}*x + {2*c}*{v}")],
             fig=grid_rect((3, 2.1, 1.3), (3, 2.1, 1.3), [["", "", ""]] * 3, tops=("x", v, str(c)), lefts=("x", v, str(c)), height=180))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Ерөнхий үржигдэхүүн ба бүлэглэх арга", "Common factors and grouping"),
         ("Ерөнхий үржигдэхүүнийг хаалтын өмнө гаргана. ХИЕХ гэдэг нь хамгийн их ерөнхий хуваагч.", "Take the common factor out in front of the bracket. GCF is the greatest common factor."),
         ("ХИЕХ-ийг хаалтын өмнө гаргах, дөрвөн гишүүнтийг бүлэглэж задлах.", "Take out the greatest common factor and factor four terms by grouping."),
         ("Ерөнхий үржигдэхүүн нь тоо, хувьсагч эсвэл бүтэн хаалт байж болно.", "The common factor can be a number, a variable or a whole bracket."))


@D.kind("direct", 1, [("12a^2b - 18ab^2 + 6ab", "6ab", "2a - 3b + 1", "2ab(6a - 9b + 3)", "2a - 3b", "12*a**2*b - 18*a*b**2 + 6*a*b", "6*a*b*(2*a - 3*b + 1)"),
                      ("10x^3y - 15x^2y^2 + 5x^2y", "5x^2y", "2x - 3y + 1", "5xy(2x^2 - 3xy + x)", "2x - 3y", "10*x**3*y - 15*x**2*y**2 + 5*x**2*y", "5*x**2*y*(2*x - 3*y + 1)"),
                      ("8m^2n + 20mn^2 - 4mn", "4mn", "2m + 5n - 1", "2mn(4m + 10n - 2)", "2m + 5n", "8*m**2*n + 20*m*n**2 - 4*m*n", "4*m*n*(2*m + 5*n - 1)")])
def _(e, g, q, low, short, s, t):
    last = e.split()[-1]
    return P(f"${e}$ илэрхийллийн ХИЕХ-ийг хаалтын өмнө гаргаж задлаарай.", f"Factor ${e}$ by taking out the greatest common factor.",
             m(f"{g}({q})"), [(m(f"{g}({short})"), "one-forgotten", (f"${last} \\div {g} = 1$. Хаалтан дотор энэ $1$ үлдэх ёстой.", f"${last} \\div {g} = 1$. This $1$ has to stay in the bracket.")), (m(low), "not-greatest", ("Хаалтан дотор ерөнхий үржигдэхүүн үлджээ.", "The bracket still has a common factor.")), (m(f"{g}({short} {'-' if q[-3] == '-' else '+'} {last})"), "last-not-divided", (f"Сүүлийн гишүүнийг ${g}$-д хуваагаагүй байна.", f"The last term was not divided by ${g}$."))],
             (f"Гишүүдийн ХИЕХ нь ${g}$. Гишүүн бүрийг ${g}$-д хуваахад ${q}$ гарна.", f"The greatest common factor is ${g}$. Dividing every term by ${g}$ gives ${q}$."),
             ("Гурван гишүүн тул хаалтан дотор мөн гурван гишүүн үлдэнэ.", "There are three terms, so three terms stay in the bracket."), [same(s, t)])


@D.kind("figure", 2, [(4, 1, (2, 3, 1)), (5, 2, (1, 4, 3)), (6, 1, (3, 1, 2))])
def _(g, k, q):
    assert math.gcd(math.gcd(q[0], q[1]), q[2]) == 1
    ar = [pol([g * q[i]] + [0] * (2 - i + k)) for i in range(3)]
    G = pol([g] + [0] * k)
    return P(f"Тэгш өнцөгтийг гурван хэсэгт хувааж, талбайг нь бичжээ. Зүүн талын өндөр нь гурван талбайн ХИЕХ бол том тэгш өнцөгтийн өргөнийг олоорой.", "A rectangle is cut into three parts and their areas are written inside. The height at the left is the greatest common factor of the three areas. Find the full width of the large rectangle.",
             pm(q), [(m(G), "wrong-quantity", ("Энэ нь өндөр. Нийт талбайг үүнд хуваана.", "That is the height. Divide the whole area by it.")), (pm([g * t for t in q]), "not-greatest", (f"Зөвхөн ${'x' if k == 1 else f'x^{k}'}$-{'ийг' if k == 1 else 'ыг'} гаргажээ. Тоонуудад ${g}$ гэсэн ерөнхий хуваагч бий.", f"Only ${'x' if k == 1 else f'x^{k}'}$ was taken out. The numbers have the common factor ${g}$.")), (pm([q[0], q[1], 0]), "stopped-early", ("Гурав дахь хэсгийн өргөнийг орхижээ.", "The width of the third part is missing."))],
             (f"ХИЕХ нь ${G}$. Хэсгүүдийн өргөн ${', '.join(pol([q[i]] + [0]*(2-i)) for i in range(3))}$. Нийт өргөн ${pol(q)}$.", f"The greatest common factor is ${G}$. The widths of the parts are ${', '.join(pol([q[i]] + [0]*(2-i)) for i in range(3))}$. The full width is ${pol(q)}$."),
             ("Эхлээд өндрийг олоод, хэсэг бүрийн өргөнийг бодоорой.", "Find the height first, then the width of each part."), [same(f"{g}*x**{k}*({sy(q)})", " + ".join(f"{g*q[i]}*x**{2-i+k}" for i in range(3)))],
             fig=grid_rect((3.4, 2.6, 1.8), (2.2,), [[uni(a).replace("^4", "⁴") for a in ar]], lefts=("?",), height=140, weight=8))


@D.kind("direct", 2, [("x(y - 3) + 5(3 - y)", "y - 3", "x - 5", "x + 5", "3 - y", "x*(y-3) + 5*(3-y)", "(y-3)*(x-5)"), ("2a(b - 7) + 3(7 - b)", "b - 7", "2a - 3", "2a + 3", "7 - b", "2*a*(b-7) + 3*(7-b)", "(b-7)*(2*a-3)"), ("4m(n - 2) - (2 - n)", "n - 2", "4m + 1", "4m - 1", "2 - n", "4*m*(n-2) - (2-n)", "(n-2)*(4*m+1)")])
def _(e, b, r, w, o, s, t):
    third = {"y - 3": "5x(y - 3)", "b - 7": "6a(b - 7)", "n - 2": "4m(n - 2)"}[b]
    return P(f"${e}$ илэрхийллийг үржигдэхүүн болгон задлаарай.", f"Factor ${e}$.",
             m(f"({b})({r})"), [(m(f"({b})({w})"), "opposite-bracket", (f"${o} = -({b})$ тул тэмдэг өөрчлөгдөнө.", f"${o} = -({b})$, so a sign changes.")), (m(f"({b})({o})({w})"), "bracket-kept", ("Хоёр хаалтыг хоёуланг нь үржигдэхүүн болгожээ. Ерөнхий хаалт нэг удаа гарна.", "Both brackets became factors. The common bracket comes out once.")), (m(third), "wrong-idea", ("Хаалтын өмнөх үржигдэхүүнүүдийг буруу нэгтгэжээ. Тэднээс хоёр дахь хаалт гарна.", "The factors in front of the brackets were not combined correctly. They form a second bracket."))],
             (f"${o} = -({b})$ гэж бичвэл ерөнхий хаалт гарна: ${b_line(e, b, r)}$.", f"Writing ${o} = -({b})$ gives a common bracket: ${b_line(e, b, r)}$."),
             (f"${o}$ ба ${b}$ нь эсрэг илэрхийллүүд.", f"${o}$ and ${b}$ are opposite expressions."), [same(s, t)])


def b_line(e, b, r):
    first = e.split("(")[0]
    k = {"y - 3": "- 5", "b - 7": "- 3", "n - 2": "+ "}[b]
    return f"{first}({b}) {k}({b}) = ({b})({r})"


@D.kind("reverse", 3, [(12, 6, 18), (30, 5, 25), (18, 9, 27)])
def _(a, g, k):
    assert k == min(t for t in range(10, 100) if math.gcd(a, t) == g)
    big_g = next(t for t in range(10, 100) if t % g == 0)
    alt = {12: 24, 30: 15, 18: 36}[a]
    gg = lambda t: math.gcd(a, t)
    return P(f"${a}x^5 - kx^3$ илэрхийллийн хоёр гишүүний ХИЕХ нь ${g}x^3$. $k$ нь хоёр оронтой натурал тоо бол $k$-гийн хамгийн бага утгыг олоорой.", f"The greatest common factor of the terms of ${a}x^5 - kx^3$ is ${g}x^3$, and $k$ is a two-digit positive integer. Find the least possible $k$.",
             m(k), [(m(big_g), "not-greatest", (f"$k = {big_g}$ үед ХИЕХ нь ${gg(big_g)}x^3$ болно.", f"With $k = {big_g}$ the greatest common factor is ${gg(big_g)}x^3$.")), (m(g), "condition-missed", ("$k$ хоёр оронтой байх ёстой.", "$k$ has to have two digits.")), (m(alt), "not-greatest", (f"$k = {alt}$ үед ХИЕХ нь ${gg(alt)}x^3$ болно.", f"With $k = {alt}$ the greatest common factor is ${gg(alt)}x^3$."))],
             (f"$k$ нь ${g}$-д хуваагдана. Хоёр оронтой тоонуудыг эхнээс нь шалгавал " + ", ".join(f"$k = {t}$ үед ХИЕХ ${gg(t)}x^3$" for t in range(10, k + 1) if t % g == 0) + f". Иймд $k = {k}$.", f"$k$ is a multiple of ${g}$. Checking the two-digit ones in order: " + ", ".join(f"$k = {t}$ gives ${gg(t)}x^3$" for t in range(10, k + 1) if t % g == 0) + f". So $k = {k}$."),
             (f"${g}$-д хуваагддаг хоёр оронтой тоонуудыг бага талаас нь шалгаарай.", f"Test the two-digit multiples of ${g}$, starting with the smallest."), [f"Eq(gcd({a}, {k}), {g})", f"Ne(gcd({a}, {big_g}), {g})"])


@D.kind("direct", 2, [("x", "y", 3, -4), ("a", "b", -2, 5), ("m", "n", -6, -1)])
def _(u, v, p, q):
    # (u + q)(v + p) = uv + pu + qv + pq
    pq = p * q
    t = lambda c, w="": f"{'+' if c > 0 else '-'} {'' if abs(c) == 1 and w else abs(c)}{w}"
    e = f"{u}{v} {t(p, u)} {t(q, v)} {t(pq)}"
    f = lambda a, b: m(f"({lin(1, a, u)})({lin(1, b, v)})")
    return P(f"${e}$ илэрхийллийг бүлэглэх аргаар үржигдэхүүн болгон задлаарай.", f"Factor ${e}$ by grouping.",
             f(q, p), [(f(p, q), "swapped", (f"Хоёр тооны байрыг сольжээ. Хаалтыг нээвэл ${u}$-{'гийн' if u == 'a' else 'ийн'} өмнө ${q}$ гарна.", f"The two numbers changed places. Expanding gives ${q}$ in front of ${u}$.")), (f(-q, -p), "sign-lost", ("Хоёр хаалтын тэмдэг хоёулаа эсрэг байна. Хаалтыг нээж шалгаарай.", "The signs in both brackets are the opposite ones. Expand to check.")), (f(q, -p), "sign-lost", (f"${v}$-тэй хаалтын тэмдэг буруу.", f"The sign in the bracket with ${v}$ is wrong."))],
             (f"${u}({lin(1, p, v)}) {t(q)}({lin(1, p, v)}) = ({lin(1, q, u)})({lin(1, p, v)})$.".replace(" 1(", " ("),) * 2,
             (f"Эхний хоёр гишүүнээс ${u}$-{'г' if u == 'a' else 'ийг'} хаалтын өмнө гаргаарай.", f"Take ${u}$ out of the first two terms."), [f"Eq(expand(({u} + ({q}))*({v} + ({p})) - ({u}*{v} + ({p})*{u} + ({q})*{v} + ({pq}))), 0)"])


@D.kind("multi-step", 2, [(13, 27, 23, 3), (17, 64, 36, 9), (31, 58, 22, 6)])
def _(a, b, c, d):
    s = b + c
    r = (a - d) * s
    return P(f"${a} \\cdot {b} + {a} \\cdot {c} - {d} \\cdot {s}$ утгыг үржигдэхүүн болгон задлах аргаар хялбар бодоорой. Хариуг тоогоор бичээрэй.", f"Factor to find the value of ${a} \\cdot {b} + {a} \\cdot {c} - {d} \\cdot {s}$ the short way. Write the answer as a number.",
             m(r), [(m(a * s), "stopped-early", (f"Энэ нь зөвхөн эхний хоёр үржвэрийн нийлбэр. ${d} \\cdot {s}$ үржвэрийг хасаагүй байна.", f"That is only the sum of the first two products. ${d} \\cdot {s}$ was not subtracted.")), (m((a + d) * s), "sign-lost", (f"${a} - {d}$ байхад ${a} + {d}$ гэж бодсон байна.", f"This uses ${a} + {d}$ in place of ${a} - {d}$.")), (m((2 * a - d) * s), "bracket-doubled", (f"${a}$ хоёр удаа орсон байна. Хаалтын өмнө нэг удаа гарна.", f"The ${a}$ was used twice. It comes out of the bracket once."))],
             (f"${a}({b} + {c}) - {d} \\cdot {s} = {a} \\cdot {s} - {d} \\cdot {s} = ({a} - {d}) \\cdot {s} = {r}$.",) * 2,
             (f"Эхний хоёр үржвэрээс ${a}$ тоог гаргаад, дараа нь дахин ерөнхий үржигдэхүүн хайгаарай.", f"Take ${a}$ out of the first two products, then look for a common factor again."), [f"Eq({a}*{b} + {a}*{c} - {d}*{s}, {r})"])


@D.kind("reverse", 3, [(2, 3, -5), (3, -2, 4), (4, 5, -3)])
def _(a, h, c):
    k = c * h
    e = f"{pol([a, a*h, c, 0])} + k"
    return P(f"${e}$ олон гишүүнт ${br(1, h)}$ үржигдэхүүнтэй. $k$-г олоорой.".replace(f"${br(1, h)}$", f"${lin(1, h)}$ гэсэн"), f"${lin(1, h)}$ is a factor of ${e}$. Find $k$.",
             m(k), [(m(-k), "sign-lost", ("Хоёр дахь бүлгийн тэмдгийг алджээ.", "The sign of the second group is wrong.")), (m(a * h), "wrong-group", ("Энэ нь $x^2$-ын коэффициент. Хоёр дахь бүлгийг харна.", "That is the coefficient of $x^2$. Look at the second group.")), (m(c), "stopped-early", (f"Хоёр дахь бүлгээс ${c}$ тоог гаргана. $k$ нь ${c}$ ба ${h}$-ийн үржвэр.".replace(f"${h}$-ийн", f"${h}$ тооны"), f"The number ${c}$ comes out of the second group. $k$ is the product of ${c}$ and ${h}$."))],
             (f"Эхний бүлэг ${pol([a, 0, 0])}{br(1, h)}$. Хоёр дахь бүлэг ${lin(c, 0)} + k$ нь ${c}{br(1, h)} = {lin(c, k)}$ байх ёстой. Иймд $k = {k}$.", f"The first group is ${pol([a, 0, 0])}{br(1, h)}$. The second group, ${lin(c, 0)} + k$, has to be ${c}{br(1, h)} = {lin(c, k)}$. So $k = {k}$."),
             ("Эхний хоёр, сүүлийн хоёр гишүүнийг тус тусад нь бүлэглээрэй.", "Group the first two and the last two terms."), [same(f"(x + ({h}))*({a}*x**2 + ({c}))", f"{sy([a, a*h, c, 0])} + ({k})")])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Гурван гишүүнтийг задлах", "Factoring trinomials"),
          ("Үржвэр нь сул гишүүн, нийлбэр нь дунд коэффициент байх хоёр тоог хайна.", "Look for two numbers whose product is the constant and whose sum is the middle coefficient."),
          ("$x^2 + bx + c$ хэлбэрийн гурван гишүүнтийг задалж, задаргааг нь ашиглах.", "Factor trinomials of the form $x^2 + bx + c$ and use the factors."),
          ("$x^2 + bx + c = (x + p)(x + q)$, энд $pq = c$, $p + q = b$.", "$x^2 + bx + c = (x + p)(x + q)$ with $pq = c$ and $p + q = b$."))


@E_.kind("figure", 1, [(2, 3), (2, 5), (2, 6)])
def _(p, q):
    b, c = p + q, p * q
    V, O, x, n = {}, [], 0.0, 0

    def box(x0, y0, w, h, left=None, low=None):
        nonlocal n
        k = [f"{s}{n}" for s in "abcd"]
        V.update({k[0]: (x0, y0), k[1]: (x0 + w, y0), k[2]: (x0 + w, y0 + h), k[3]: (x0, y0 + h)})
        O.extend([seg(k[3], k[0], left), seg(k[0], k[1], low), seg(k[1], k[2]), seg(k[2], k[3])])
        n += 1
    box(0, 0, 3, 3, "x", "x")
    for i in range(b):
        box(3.5 + i * 0.95, 0, 0.65, 3, None, "1")
    x = 3.5 + b * 0.95 + 0.2
    for i in range(c):
        box(x + (i // 3) * 0.95, (i % 3) * 0.95, 0.65, 0.65)
    return P(f"Зурагт $x$ талтай нэг квадрат, $x$ ба $1$ талтай ${b}$ тэгш өнцөгт, $1$ талтай ${c}$ квадрат байна. Бүгдийг нь зайгүй, давхцуулахгүй эвлүүлж нэг тэгш өнцөгт хийв. Түүний урт талыг $x$-ээр илэрхийлээрэй.", f"The picture shows one square of side $x$, ${b}$ rectangles with sides $x$ and $1$, and ${c}$ squares of side $1$. All of them are fitted together, without gaps or overlaps, into one rectangle. Write its longer side in terms of $x$.",
             m(lin(1, q)), [(m(lin(1, p)), "other-side", ("Энэ нь богино тал.", "That is the shorter side.")), (m(lin(1, b)), "sum-for-side", (f"${b}$ нь хоёр талын тоонуудын нийлбэр. Үржвэр нь ${c}$ болох хос хэрэгтэй.", f"${b}$ is the sum of the two numbers. You need the pair with product ${c}$.")), (m(lin(1, c)), "product-for-side", (f"Нөгөө тал нь $x + 1$ болбол нарийн тэгш өнцөгт ${c+1}$ ширхэг хэрэгтэй.", f"The other side would be $x + 1$, and that needs ${c+1}$ thin rectangles."))],
             (f"Нийт талбай $x^2 + {b}x + {c} = {fac(p, q)}$. Урт тал нь $x + {q}$.", f"The whole area is $x^2 + {b}x + {c} = {fac(p, q)}$. The longer side is $x + {q}$."),
             ("Нийт талбайг бичээд үржигдэхүүн болгон задлаарай.", "Write the whole area and factor it."), [same(f"(x+{p})*(x+{q})", f"x**2+{b}*x+{c}")], fig=geo_fig(V, O, height=120))


@E_.kind("direct", 2, [("y", -5, 3), ("b", -4, -7), ("y", 9, -2)])
def _(v, p, q):
    u = "a" if v == "b" else "x"
    t = lambda c, w: f"{'+' if c > 0 else '-'} {'' if abs(c) == 1 else abs(c)}{w}"
    f = lambda a, b: m(f"({u} {t(a, v)})({u} {t(b, v)})")
    e = f"{u}^2 {t(p+q, u+v)} {t(p*q, v+'^2')}"
    return P(f"${e}$ илэрхийллийг үржигдэхүүн болгон задлаарай.", f"Factor ${e}$.",
             f(p, q), [(f(-p, -q), "signs-swapped", ("Хоёр тэмдэг хоёулаа эсрэг байна. Дунд гишүүний тэмдэг буруу гарна.", "Both signs are the opposite ones. The middle term gets the wrong sign.")), (m(f"({lin(1, p, u)})({lin(1, q, u)})"), "variable-lost", (f"${v}$ хувьсагчийг орхижээ.", f"The variable ${v}$ is missing.")), (f(p, -q), "sign-lost", (f"Энд сүүлийн гишүүн ${rat(-p*q)}{v}^2$ болно.", f"Here the last term becomes ${rat(-p*q)}{v}^2$."))],
             (f"Үржвэр нь ${p*q}$, нийлбэр нь ${p+q}$ байх тоонууд: ${p}$ ба ${q}$. Тус бүрийг ${v}$-ээр үржүүлж бичнэ.".replace(f"${v}$-ээр", f"${v}$ хувьсагчаар"), f"The numbers with product ${p*q}$ and sum ${p+q}$ are ${p}$ and ${q}$. Each one goes with ${v}$."),
             (f"${v} = 1$ гэж үзээд задлаад, дараа нь ${v}$-{'г' if v == 'b' else 'ийг'} буцааж бичээрэй.", f"Factor as if ${v} = 1$, then put ${v}$ back."), [f"Eq(expand(({u} + ({p})*{v})*({u} + ({q})*{v}) - ({u}**2 + ({p+q})*{u}*{v} + ({p*q})*{v}**2)), 0)"])


@E_.kind("direct", 2, [(-3, 2, 103), (3, 5, 97), (-4, 6, 54)])
def _(p, q, x):
    e = pol([1, p + q, p * q])
    r = (x + p) * (x + q)
    return P(f"$x = {x}$ үед ${e}$ илэрхийллийн утгыг олоорой. Эхлээд задалбал тооцоо хялбар болно.", f"Find the value of ${e}$ when $x = {x}$. It is easy once you factor.",
             m(big(r)), [(m(big((x - p) * (x - q))), "signs-swapped", (f"Хаалт доторх тэмдгүүдийг эсрэгээр авчээ: ${fac(-p, -q)}$.", f"The signs in the brackets are the opposite ones: ${fac(-p, -q)}$.")), (m(big((x + p) ** 2)), "one-factor-twice", (f"${x+p} \\cdot {x+p}$ гэж бодсон байна. Хоёр хаалт өөр.", f"This is ${x+p} \\cdot {x+p}$. The two brackets are different.")), (m(big(r - p * q)), "constant-forgotten", ("Сул гишүүнийг тооцоогүй байна.", "The constant term was left out."))],
             (f"${e} = {fac(p, q)}$. $x = {x}$ үед ${x+p} \\cdot {x+q} = {big(r)}$.", f"${e} = {fac(p, q)}$. At $x = {x}$ this is ${x+p} \\cdot {x+q} = {big(r)}$."),
             ("Нэг хаалтын утга дугуй тоо болно.", "One of the brackets becomes a round number."), [f"Eq({x}**2 + ({p+q})*{x} + ({p*q}), {r})"])


@E_.kind("figure", 3, [(3, 2, 5), (4, 1, -2), (-1, 6, 3)])
def _(h, p, q):
    A1, A2 = [1, h + p, h * p], [1, h + q, h * q]
    r = [2, p + q]
    return P("Ижил өндөртэй хоёр тэгш өнцөгтийг залгаж нэг тэгш өнцөгт болгов. Хэсгүүдийн талбайг дотор нь бичжээ. Бүх тал бүхэл коэффициенттэй хоёр гишүүнт бол том тэгш өнцөгтийн өргөнийг олоорой.", "Two rectangles of the same height are joined into one. The areas of the parts are written inside, and every side is a binomial with integer coefficients. Find the full width of the large rectangle.",
             pm(r), [(m(lin(1, h)), "wrong-quantity", ("Энэ нь хоёр хэсгийн ерөнхий өндөр.", "That is the common height of the two parts.")), (pm([1, p]), "stopped-early", ("Энэ нь зөвхөн зүүн хэсгийн өргөн.", "That is only the width of the left part.")), (pm([1, q]), "stopped-early", ("Энэ нь зөвхөн баруун хэсгийн өргөн.", "That is only the width of the right part."))],
             (f"${pol(A1)} = {fac(h, p)}$, ${pol(A2)} = {fac(h, q)}$. Ерөнхий өндөр ${lin(1, h)}$. Өргөн $({lin(1, p)}) + ({lin(1, q)}) = {pol(r)}$.", f"${pol(A1)} = {fac(h, p)}$ and ${pol(A2)} = {fac(h, q)}$. The common height is ${lin(1, h)}$. The width is $({lin(1, p)}) + ({lin(1, q)}) = {pol(r)}$."),
             ("Хоёр талбайг задлаад ерөнхий үржигдэхүүнийг олоорой.", "Factor both areas and find the factor they share."), [same(f"(x+({h}))*(x+({p}))", sy(A1)), same(f"(x+({h}))*(x+({q}))", sy(A2)), same(f"({sy(A1)}) + ({sy(A2)})", f"(x+({h}))*({sy(r)})")],
             fig=grid_rect((3.8, 4.4), (2.4,), [[uni(pol(A1)), uni(pol(A2))]], tops=(), lefts=("?",), height=140))


@E_.kind("find-the-mistake", 3, [((-2, -6), (3, 4), (-1, -7)), ((3, -8), (6, -4), (-9, 4)), ((5, -2), (1, -10), (7, -4))])
def _(t, u, v):
    assert t[0] * t[1] == u[0] * u[1] and sum(t) == sum(v)
    c, b = t[0] * t[1], sum(t)
    return P(f"Хоёр сурагч ижил $x^2 + bx + c$ олон гишүүнтийг задалжээ. Нэг нь зөвхөн $b$-г буруу хуулж ${fac(*u)}$ гэж, нөгөө нь зөвхөн $c$-г буруу хуулж ${fac(*v)}$ гэж гаргав. Анхны олон гишүүнтийн задаргааг бичээрэй.", f"Two students factored the same polynomial $x^2 + bx + c$. One copied only $b$ wrongly and got ${fac(*u)}$. The other copied only $c$ wrongly and got ${fac(*v)}$. Write the factored form of the original polynomial.",
             m(fac(*t)), [(m(fac(*u)), "first-copied", ("Энэ нь эхний сурагчийн хариу. Түүний $b$ буруу.", "That is the first student's result. The $b$ in it is wrong.")), (m(fac(*v)), "second-copied", ("Энэ нь хоёр дахь сурагчийн хариу. Түүний $c$ буруу.", "That is the second student's result. The $c$ in it is wrong.")), (m(fac(-t[0], -t[1])), "signs-swapped", (f"Энд $b = {-b}$ болно. Зөв нь $b = {b}$.", f"Here $b = {-b}$. The right one is $b = {b}$."))],
             (f"Эхний хариунаас $c = {c}$, хоёр дахиас $b = {b}$. ${pol([1, b, c])} = {fac(*t)}$.", f"The first result gives $c = {c}$, the second gives $b = {b}$. ${pol([1, b, c])} = {fac(*t)}$."),
             ("Эхний сурагчийн хариунд $b$, $c$ хоёрын аль нь зөв байх вэ?", "What did the first student copy correctly, $b$ or $c$?"), [f"Eq(({u[0]})*({u[1]}), ({t[0]})*({t[1]}))", f"Eq(({v[0]})+({v[1]}), ({t[0]})+({t[1]}))", same(f"(x+({t[0]}))*(x+({t[1]}))", sy([1, b, c]))])


@E_.kind("reverse", 3, [("k", "x^2 + (k - 2)x - 2k", "(x + k)(x - 2)", "(x - k)(x + 2)", "(x + 2k)(x - 1)", "(x + k)(x + 2)", "x**2+(k-2)*x-2*k", "(x+k)*(x-2)", ("k", "-2")), ("a", "x^2 + (a + 3)x + 3a", "(x + a)(x + 3)", "(x - a)(x - 3)", "(x + 3a)(x + 1)", "(x + a)(x - 3)", "x**2+(a+3)*x+3*a", "(x+a)*(x+3)", ("a", "3")),
                        ("m", "x^2 - (m + 5)x + 5m", "(x - m)(x - 5)", "(x + m)(x + 5)", "(x - 5m)(x - 1)", "(x - m)(x + 5)", "x**2-(m+5)*x+5*m", "(x-m)*(x-5)", ("-m", "-5"))])
def _(k, e, r, w1, w2, w3, s, t, pr):
    return P(f"${e}$ илэрхийллийг үржигдэхүүн болгон задлаарай. Энд ${k}$ нь тоо, хариунд бас орно.", f"Factor ${e}$. Here ${k}$ is a number, and it appears in the answer too.",
             m(r), [(m(w1), "signs-swapped"), (m(w2), "sum-not-checked", ("Үржвэр нь таарч байгаа ч нийлбэр нь таарахгүй.", "The product fits but the sum does not.")), (m(w3), "sign-lost", ("Хаалтыг нээхэд сул гишүүний тэмдэг эсрэг гарна.", "Expanding gives the constant term with the opposite sign."))],
             (f"${pr[0]}$ ба ${pr[1]}$: үржвэр, нийлбэр нь хоёулаа таарна. Иймд ${r}$.", f"${pr[0]}$ and ${pr[1]}$ fit both the product and the sum. So the answer is ${r}$."),
             ("Сул гишүүнийг хоёр үржигдэхүүнд задлахад нийлбэр нь $x$-ийн коэффициент болох ёстой.", "Split the constant term into two factors whose sum is the coefficient of $x$."), [same(s, t)])


@E_.kind("reverse", 3, [(5, 6, 4, 14, 3), (10, 24, 21, 11, 16), (13, 30, 42, 14, 22)])
def _(b, c, only_plus, only_minus, z):
    ok = lambda b_, c_: any(p * (b_ - p) == c_ for p in range(-200, 201))
    assert [t for t in range(1, 400) if ok(b, t) and ok(b, -t)] == [c]
    assert ok(b, only_plus) and not ok(b, -only_plus) and ok(b, -only_minus) and not ok(b, only_minus)
    pr = lambda s, t: next((p, s - p) for p in range(-200, 201) if p * (s - p) == t and p >= s - p)
    u, v = pr(b, c), pr(b, -c)
    both = ok(b, z)
    fb = (f"$x^2 + {b}x + {z}$ задрах ч $x^2 + {b}x - {z}$ задрахгүй.", f"$x^2 + {b}x + {z}$ factors, but $x^2 + {b}x - {z}$ does not.") if both else (f"$x^2 + {b}x + {z}$ ч, $x^2 + {b}x - {z}$ ч задрахгүй.", f"Neither $x^2 + {b}x + {z}$ nor $x^2 + {b}x - {z}$ factors.")
    return P(f"$c$ натурал тоо. $x^2 + {b}x + c$ ба $x^2 + {b}x - c$ хоёулаа бүхэл тоотой хоёр хаалтын үржвэр болж задардаг. $c$-г олоорой.", f"$c$ is a positive integer. Both $x^2 + {b}x + c$ and $x^2 + {b}x - c$ factor into two brackets with integers. Find $c$.",
             m(c), [(m(only_plus), "one-condition", (f"$x^2 + {b}x - {only_plus}$ задрахгүй.", f"$x^2 + {b}x - {only_plus}$ does not factor.")), (m(only_minus), "one-condition", (f"$x^2 + {b}x + {only_minus}$ задрахгүй.", f"$x^2 + {b}x + {only_minus}$ does not factor.")), (m(z), "one-condition", fb)],
             (f"Нийлбэр нь ${b}$ байх эерэг хосуудын үржвэрийг шалгана. $c = {c}$ үед ${fac(*u)}$ ба ${fac(*v)}$ гарна. Бусад үржвэрийн хувьд $x^2 + {b}x - c$ задрахгүй.", f"Test the products of positive pairs with sum ${b}$. For $c = {c}$ we get ${fac(*u)}$ and ${fac(*v)}$. For the other products $x^2 + {b}x - c$ does not factor."),
             (f"Нийлбэр нь ${b}$ байх эерэг хоёр тооны үржвэрүүдийг жагсаагаарай.", f"List the products of two positive integers with sum ${b}$."), [same(f"(x+({u[0]}))*(x+({u[1]}))", f"x**2+{b}*x+{c}"), same(f"(x+({v[0]}))*(x+({v[1]}))", f"x**2+{b}*x-{c}")])


# ---------------------------------------------------------------- F
F_ = Part("F", 3, ("Бүрэн задлах", "Factoring completely"),
          ("Үржигдэхүүн бүрийг цааш задрахгүй болтол нь задална.", "Go on until no factor can be factored any further."),
          ("$ax^2 + bx + c$ гурван гишүүнт, бүтэн квадрат, квадратын ялгаврыг бүрэн задлах.", "Factor $ax^2 + bx + c$, perfect squares and differences of squares completely."),
          ("Дараалал: ерөнхий үржигдэхүүн, хэлбэрийг таних, $ac$-арга, дахин шалгах.", "In order: common factor, pattern, the $ac$-method, then check again."))


def two(p, q):
    """(ax + b)(cx + d) for option text."""
    return m(br(*p) + br(*q))


@F_.kind("stripped-drill", 1, [(6, -11, -10), (4, 16, 15), (3, -14, 8)])
def _(a, b, c):
    p, q = next((p, b - p) for p in range(-80, 81) if p * (b - p) == a * c and p <= b - p)
    L = lambda u, v: f"${u},\\ {v}$"
    g, h = next(((u, b - u) for u in range(min(0, b), max(0, b) + 1) if u and u not in (p, q) and u != b), None)
    i, j = min(((u, a * c // u) for u in range(-60, 61) if u and a * c % u == 0 and u <= a * c // u and {u, a * c // u} not in ({p, q}, {-p, -q})), key=lambda t: abs(t[0] + t[1] - b))
    return P(f"${pol([a, b, c])}$ гурван гишүүнтийг $ac$-аргаар задлахын тулд ${lin(b, 0)}$-ийг хоёр гишүүнд хуваана. Тэр хоёр гишүүний коэффициентийг бичээрэй. Задлах шаардлагагүй.", f"To factor ${pol([a, b, c])}$ by the $ac$-method, ${lin(b, 0)}$ is split into two terms. Write the coefficients of these two terms. Do not factor.",
             L(p, q), [(L(-p, -q), "sign-lost", (f"Үржвэр нь таарч байгаа ч нийлбэр нь ${-b}$ болно.", f"The product fits, but the sum is ${-b}$.")), (L(g, h), "product-not-checked", (f"Нийлбэр нь ${b}$ ч үржвэр нь ${a*c}$ биш, ${g*h}$.", f"The sum is ${b}$, but the product is ${g*h}$, not ${a*c}$.")), (L(i, j), "sum-not-checked", (f"Үржвэр нь ${a*c}$ ч нийлбэр нь ${b}$ биш, ${i+j}$.", f"The product is ${a*c}$, but the sum is ${i+j}$, not ${b}$."))],
             (f"$ac = {a} \\cdot {f'({c})' if c < 0 else c} = {a*c}$. Үржвэр нь ${a*c}$, нийлбэр нь ${b}$ байх тоонууд ${p}$ ба ${q}$.", f"$ac = {a} \\cdot {f'({c})' if c < 0 else c} = {a*c}$. The numbers with product ${a*c}$ and sum ${b}$ are ${p}$ and ${q}$."),
             ("Эхлээд $a \\cdot c$ үржвэрийг бодоорой.", "Work out $a \\cdot c$ first."), [f"Eq(({p})*({q}), {a*c})", f"Eq(({p})+({q}), {b})"])


@F_.kind("direct", 2, [((2, 3), (3, -1)), ((4, -1), (1, -5)), ((5, 2), (1, -3))])
def _(p, q):
    r = mul(p, q)
    s, t = p[0] * q[1], p[1] * q[0]
    return P(f"${pol(r)}$ олон гишүүнтийг үржигдэхүүн болгон задлаарай.", f"Factor ${pol(r)}$.",
             two(p, q), [(two((p[0], -p[1]), (q[0], -q[1])), "signs-swapped", ("Хоёр хаалтын тэмдэг хоёулаа эсрэг байна. Дунд гишүүний тэмдэг буруу гарна.", "The signs in both brackets are the opposite ones, so the middle term gets the wrong sign.")), (two((p[0], q[1]), (q[0], p[1])), "numbers-swapped", (f"Хоёр тооны байрыг сольжээ. Дунд гишүүн ${lin(p[0]*p[1]+q[0]*q[1], 0)}$ болно.", f"The two numbers changed places. The middle term becomes ${lin(p[0]*p[1]+q[0]*q[1], 0)}$.")), (two((1, s), (1, t)), "leading-ignored", (f"Энэ үржвэр $x^2$-аас эхэлнэ. Тэргүүлэх коэффициент ${r[0]}$ байх ёстой.", f"This product begins with $x^2$. The leading coefficient has to be ${r[0]}$."))],
             (f"$ac = {r[0]*r[2]}$, ${r[1]} = {s} {'+' if t > 0 else '-'} {abs(t)}$. ${pol([r[0], s, 0])} {'+' if t > 0 else '-'} {lin(abs(t), 0)} {'+' if r[2] > 0 else '-'} {abs(r[2])} = {lin(p[0], 0)}{br(*q)} {'+' if p[1] > 0 else '-'} {'' if abs(p[1]) == 1 else abs(p[1])}{br(*q)} = {br(*p)}{br(*q)}$.",) * 2,
             (f"Үржвэр нь ${r[0]*r[2]}$, нийлбэр нь ${r[1]}$ байх хоёр тоог олоорой.", f"Find two numbers with product ${r[0]*r[2]}$ and sum ${r[1]}$."), [same(sbr(*p) + "*" + sbr(*q), sy(r))])


@F_.kind("figure", 2, [(Q(25, 2), Q(15, 2)), (Q(13, 2), Q(7, 2)), (Q(31, 5), Q(19, 5))])
def _(R_, r):
    v = R_ ** 2 - r ** 2
    s, d = R_ + r, R_ - r
    pi_ = lambda t: f"${num(t)}\\pi$"
    k = 3 / float(R_)
    q = float(r) * k
    V = {"O": (0, 0), "A": (3, 0), "B": (0, q), "N": (0, 3), "S": (0, -3), "W": (-3, 0)}
    fig = drawing(V, [circle("O", 3, fill=True), circle("O", q, fill="paper"), seg("O", "A"), seg("O", "B")], [((q + 3) / 2, -0.45, num(R_)), (-0.6, q * 0.55, num(r))], height=230)
    fig["geo"]["hidePoints"].remove("O")
    return P(f"Зурагт нэг төвтэй хоёр дугуй байна. Том дугуйн радиус ${num(R_)}$ см, жижгийнх ${num(r)}$ см. Будсан цагирагийн талбайг квадратын ялгаврыг ашиглан тооны машингүйгээр бодож, $\\pi$-ээр илэрхийлээрэй.", f"The picture shows two circles with the same centre. The large one has radius ${num(R_)}$ cm and the small one ${num(r)}$ cm. Use a difference of squares to find the area of the shaded ring without a calculator. Leave $\\pi$ in the answer.",
             pi_(v), [(pi_(d * d), "square-of-difference", ("$R^2 - r^2$ ба $(R - r)^2$ хоёр тэнцүү биш.", "$R^2 - r^2$ is not equal to $(R - r)^2$.")), (pi_(s), "stopped-early", ("Энэ нь зөвхөн $R + r$. Үүнийг $R - r$-ээр үржүүлнэ.", "That is only $R + r$. Multiply it by $R - r$.")), (pi_(R_ ** 2 + r ** 2), "sign-lost", ("Хоёр дугуйн талбайг нэмжээ. Жижгийг нь томоос хасна.", "The two areas were added. Subtract the small one from the large one."))],
             (f"$\\pi({num(R_)}^2 - {num(r)}^2) = \\pi({num(R_)} - {num(r)})({num(R_)} + {num(r)}) = \\pi \\cdot {num(d)} \\cdot {num(s)} = {num(v)}\\pi$ см².", f"$\\pi({num(R_)}^2 - {num(r)}^2) = \\pi({num(R_)} - {num(r)})({num(R_)} + {num(r)}) = \\pi \\cdot {num(d)} \\cdot {num(s)} = {num(v)}\\pi$ cm²."),
             ("Том дугуйн талбайгаас жижгийнхийг хасаад $\\pi$-г хаалтын өмнө гаргаарай.", "Subtract the small circle from the large one and take out $\\pi$."), [f"Eq(Rational({R_.p},{R_.q})**2 - Rational({r.p},{r.q})**2, {v})"],
             fig=fig)


@F_.kind("multi-step", 2, [((2, 0), (3, 4), (2, -1)), ((3, 0), (2, -1), (1, -3)), ((1, 1), (3, 1), (1, -2))])
def _(g, p, q):
    k, e = g
    inner = mul(p, q)
    r = [k * t for t in inner] + [0] * e
    G = "x" if e else str(k)
    f = lambda a, b: m(f"{G}{br(*a)}{br(*b)}")
    n = lambda t: (t[0], -t[1])
    un = m(f"{G}({pol(inner)})")
    return P(f"${pol(r)}$ олон гишүүнтийг бүрэн задлаарай.", f"Factor ${pol(r)}$ completely.",
             f(p, q), [(un, "stopped-early", ("Хаалтан доторх гурван гишүүнт цааш задарна.", "The trinomial in the bracket can still be factored.")), (f(n(p), n(q)), "signs-swapped", ("Хоёр хаалтын тэмдэг хоёулаа эсрэг байна. Дунд гишүүний тэмдэг буруу гарна.", "The signs in both brackets are the opposite ones, so the middle term gets the wrong sign.")), (two(p, q), "common-factor-lost", (f"Хаалтын өмнө гаргасан ${G}$ алга болжээ.", f"The factor ${G}$ taken out at the start is missing."))],
             (f"Эхлээд ${G}$-ийг гаргана: ${G}({pol(inner)})$. $ac$-аргаар ${G}{br(*p)}{br(*q)}$.".replace(f"${G}$-ийг", f"ерөнхий үржигдэхүүн ${G}$-ийг" if e else f"${G}$ тоог"), f"First take out ${G}$: ${G}({pol(inner)})$. The $ac$-method gives ${G}{br(*p)}{br(*q)}$."),
             ("Эхлээд ерөнхий үржигдэхүүн бий эсэхийг шалгаарай.", "Look for a common factor first."), [same(f"{G}*{sbr(*p)}*{sbr(*q)}", sy(r))])


@F_.kind("reverse", 3, [((2, 3), (3, -4)), ((3, -2), (2, 5)), ((4, 3), (2, -3))])
def _(p, q):
    r = mul(p, q)
    c = r[2]
    e = f"{pol([r[0], r[1], 0])} + c"
    return P(f"${lin(*p)}$ нь ${e}$ олон гишүүнтийн үржигдэхүүн. $c$-г олоорой.", f"${lin(*p)}$ is a factor of ${e}$. Find $c$.",
             m(c), [(m(-c), "sign-lost", ("Тэмдгийг алджээ. Хоёр сул гишүүнийг тэмдэгтэй нь үржүүлнэ.", "The sign is wrong. Multiply the two constant terms with their signs.")), (m(q[1]), "stopped-early", (f"Энэ нь нөгөө хаалтын сул гишүүн. ${p[1]}$ тоогоор үржүүлэх үлджээ.", f"That is the constant in the other bracket. It still has to be multiplied by ${p[1]}$.")), (m(p[1] * r[1]), "wrong-idea", ("$x$-ийн коэффициентийг шууд үржүүлжээ. Эхлээд нөгөө хаалтыг олно.", "The coefficient of $x$ was multiplied directly. Find the other bracket first."))],
             (f"Нөгөө үржигдэхүүн ${lin(q[0], 0)} + n$ хэлбэртэй. $x$-ийн коэффициент: ${p[0]}n {'+' if p[1]*q[0] > 0 else '-'} {abs(p[1]*q[0])} = {r[1]}$, $n = {q[1]}$. $c = {p[1]} \\cdot {f'({q[1]})' if q[1] < 0 else q[1]} = {c}$.", f"The other factor has the form ${lin(q[0], 0)} + n$. The coefficient of $x$: ${p[0]}n {'+' if p[1]*q[0] > 0 else '-'} {abs(p[1]*q[0])} = {r[1]}$, so $n = {q[1]}$. $c = {p[1]} \\cdot {f'({q[1]})' if q[1] < 0 else q[1]} = {c}$."),
             ("Нөгөө үржигдэхүүн дэх $x$-ийн коэффициент хэд байх вэ?", "What is the coefficient of $x$ in the other factor?"), [same(sbr(*p) + "*" + sbr(*q), sy(r))])


@F_.kind("direct", 3, [((2, 1), (1, -3)), ((3, 2), (2, -5)), ((5, -1), (3, 4))])
def _(p, q):
    d, s = add(p, q, -1), add(p, q)
    bad_d = [p[0] - q[0], p[1] + q[1]]
    bad_s = [p[0] + q[0], p[1] - q[1]]
    return P(f"${br(*p)}^2 - {br(*q)}^2$ илэрхийллийг хоёр хаалтын үржвэр болгон задалж, хаалт бүрийг хялбарчлаарай.", f"Factor ${br(*p)}^2 - {br(*q)}^2$ into two brackets and simplify each bracket.",
             two(d, s), [(two(bad_d, s), "first-sign-only", ("Хасахад хоёр дахь хаалтын сүүлийн гишүүний тэмдэг өөрчлөгдөөгүй байна.", "In the difference the last term of the second bracket did not change its sign.")), (m(br(*d) + "^2"), "square-of-difference", ("$a^2 - b^2$ ба $(a - b)^2$ хоёр тэнцүү биш.", "$a^2 - b^2$ is not equal to $(a - b)^2$.")), (two(d, bad_s), "sign-lost", ("$a + b$ хаалтын нэг тэмдэг буруу байна.", "A sign in the bracket with the sum is wrong."))],
             (f"$a = {lin(*p)}$, $b = {lin(*q)}$ гэвэл $a - b = {pol(d)}$, $a + b = {pol(s)}$. Иймд ${br(*d)}{br(*s)}$.", f"With $a = {lin(*p)}$ and $b = {lin(*q)}$, $a - b = {pol(d)}$ and $a + b = {pol(s)}$. So the answer is ${br(*d)}{br(*s)}$."),
             ("Хаалт бүрийг нэг үсэг гэж үзээд $a^2 - b^2$ хэлбэрийг хараарай.", "Treat each bracket as one letter and look for $a^2 - b^2$."), [same(f"{sbr(*p)}**2 - {sbr(*q)}**2", f"({sy(d)})*({sy(s)})")])


@F_.kind("find-the-mistake", 2, [(1, 3, ("Тэмүүлэн", "Temuulen")), (2, 1, ("Ану", "Anu")), (1, 5, ("Бат", "Bat"))])
def _(a, b, nm):
    A4, A2 = pol([a ** 4, 0, 0, 0, 0]), a * a
    B4, B2 = b ** 4, b * b
    e = f"{A4} - {B4}"
    sm, df = f"({pol([A2, 0, B2])})", f"({pol([A2, 0, -B2])})"
    r = f"{sm}{br(a, b)}{br(a, -b)}"
    return P(f"{nm[0]} ${e} = {sm}{df}$ гэж бичээд бүрэн задалсан гэжээ. Энэ нь дутуу. Бүрэн задаргааг бичээрэй.", f"{nm[1]} wrote ${e} = {sm}{df}$ and called it complete. It is not finished. Write the complete factoring.",
             m(r), [(m(f"{br(a, b)}^2{br(a, -b)}^2"), "sum-of-squares", (f"${pol([A2, 0, B2])}$ цааш задрахгүй. ${br(a, b)}{br(a, -b)}$ үржвэр ${pol([A2, 0, -B2])}$ болно.", f"${pol([A2, 0, B2])}$ does not factor. The product ${br(a, b)}{br(a, -b)}$ is ${pol([A2, 0, -B2])}$.")), (m(f"{sm}{br(a, -b)}^2"), "square-of-difference", (f"${pol([A2, 0, -B2])}$ нь ялгаврын квадрат биш, квадратын ялгавар.", f"${pol([A2, 0, -B2])}$ is a difference of squares, not the square of a difference.")), (m(f"{br(a, b)}{br(a, -b)}"), "factor-lost", (f"${sm}$ үржигдэхүүнийг орхижээ.", f"The factor ${sm}$ is missing."))],
             (f"${pol([A2, 0, -B2])} = {br(a, b)}{br(a, -b)}$ гэж цааш задарна. ${pol([A2, 0, B2])}$ задрахгүй. Хариу ${r}$.", f"${pol([A2, 0, -B2])} = {br(a, b)}{br(a, -b)}$ still factors, but ${pol([A2, 0, B2])}$ does not. The answer is ${r}$."),
             ("Хоёр хаалтын аль нь квадратын ялгавар вэ?", "Is one of the two brackets a difference of squares?"), [same(f"{a**4}*x**4 - {B4}", f"({A2}*x**2+{B2})*{sbr(a, b)}*{sbr(a, -b)}")])


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Тоо, хэмжээ, мөнгө", "Numbers, measures and money"),
          ("Хувьсагчаар илэрхийлээд, хаалтыг нээх эсвэл задлах аргаар бодно.", "Write it with a variable, then expand or factor."),
          ("Нөхцөлийг олон гишүүнтээр бичиж, үржвэр эсвэл задаргааг нь ашиглан хариулах.", "Write a situation as a polynomial and use a product or a factored form to answer."),
          ("Эхлээд хувьсагч нь юуг илэрхийлэхийг тогтоогоорой.", "First decide what the variable stands for."))


@G_.kind("modelling", 2, [(5000, 60, 500, 4), (8000, 40, 1000, 2), (3000, 100, 200, 5)])
def _(p, n, up, down):
    r = [-up * down, up * n - p * down, p * n]
    f = lambda cs: "$" + " ".join((("-" if c < 0 else "") if not any(cs[:i]) else ("- " if c < 0 else "+ ")) + big(abs(c)) + ("x^2", "x", "")[i] for i, c in enumerate(cs) if c) + "$"
    return P(f"Кафе нэг аяга кофег ${p}$ төгрөгөөр зарахад өдөрт ${n}$ аяга зарагддаг. Үнийг ${up}$ төгрөгөөр нэмэх бүрд өдөрт ${down}$ аягаар цөөн зарагдана. Үнийг $x$ удаа ингэж нэмсэн бол өдрийн орлогыг (төгрөг) стандарт хэлбэртэй олон гишүүнтээр бичээрэй.", f"A cafe sells ${n}$ cups of coffee a day at ${p}$ tugriks each. Every time the price goes up by ${up}$ tugriks, it sells ${down}$ fewer cups a day. The price has gone up $x$ times. Write the income of a day, in tugriks, as a polynomial in standard form.",
             f(r), [(f([r[0], 0, r[2]]), "cross-terms-missing", ("Дундах хоёр үржвэрийг орхижээ.", "The two products in the middle are missing.")), (f([-r[0], up * n + p * down, r[2]]), "sign-lost", ("Зарагдах аяга олширсон мэт бодсон байна. Тоо нь цөөрнө.", "This has the number of cups going up. It goes down.")), (f([0, up * n, r[2]]), "one-change", ("Зөвхөн үнэ өөрчлөгдсөн гэж тооцжээ. Зарагдах тоо бас өөрчлөгдөнө.", "Only the price was changed. The number of cups changes too."))],
             (f"Үнэ ${p} + {up}x$, зарагдах тоо ${n} - {down}x$. $({p} + {up}x)({n} - {down}x) = {f(r)[1:-1]}$.", f"The price is ${p} + {up}x$ and the number of cups is ${n} - {down}x$. $({p} + {up}x)({n} - {down}x) = {f(r)[1:-1]}$."),
             ("Шинэ үнэ ба шинэ тоог $x$-ээр тус тусад нь бичээрэй.", "Write the new price and the new number of cups in terms of $x$."), [same(f"({p} + {up}*x)*({n} - {down}*x)", sy(r))])


@G_.kind("reverse", 2, [20, 50, 60])
def _(n):
    v = n * n - 1
    return P(f"Дараалсан хоёр сондгой натурал тооны үржвэр ${v}$. Бага тоог нь олоорой.", f"The product of two consecutive positive odd numbers is ${v}$. Find the smaller one.",
             m(n - 1), [(m(n + 1), "other-one", ("Энэ нь их тоо.", "That is the larger number.")), (m(n), "stopped-early", ("Энэ нь хоёр сондгой тооны дундах тэгш тоо.", "That is the even number between them.")), (m(n - 2), "arith", ("Энэ тоо тэгш байна. Тоонууд дундах тооноос $1$-ээр зөрнө.", "This number is even. The numbers differ from the middle one by $1$."))],
             (f"Дундах тэгш тоог $n$ гэвэл $(n - 1)(n + 1) = n^2 - 1 = {v}$. $n^2 = {v+1}$, $n = {n}$. Бага тоо нь ${n-1}$.", f"Let $n$ be the even number between them. $(n - 1)(n + 1) = n^2 - 1 = {v}$, so $n^2 = {v+1}$ and $n = {n}$. The smaller number is ${n-1}$."),
             ("Хоёр тооны дундах тоог $n$ гэж тэмдэглээрэй.", "Let $n$ be the number halfway between them."), [f"Eq({n-1}*{n+1}, {v})"])


@G_.kind("figure", 2, [(1, 1), (2, 2), (1, 3)])
def _(r, c):
    d = 7 * r * c
    cells = [["" for _ in range(c + 1)] for _ in range(r + 1)]
    cells[0][0] = "n"
    return P("Хуанлийн мөр бүрд долоо хоногийн $7$ өдөр байна. Зурагт хуанлийн нэг хэсгийг үзүүлэв. Эхний нүдэнд $n$ тоо байна. Баруун дээд, зүүн доод булангийн тоонуудын үржвэр нь зүүн дээд, баруун доод булангийн тоонуудын үржвэрээс хэдээр их вэ?", "Each row of a calendar has the $7$ days of a week. The picture shows a part of a calendar, with the number $n$ in its first cell. By how much is the product of the numbers in the top right and bottom left corners larger than the product of the numbers in the top left and bottom right corners?",
             m(d), [(m(7 * r + c), "sum-for-product", ("Хоёр шилжилтийг үржүүлэхийн оронд нэмжээ.", "The two shifts were added instead of multiplied.")), (m(r * c), "row-length", ("Нэг мөр доошлоход тоо $7$-гоор өснө.", "One row down the number grows by $7$.")), (m(0), "wrong-idea", ("Үржвэрүүд тэнцүү биш. Булангуудыг $n$-ээр бичээрэй.", "The products are not equal. Write the corners in terms of $n$.")), (m(7 * (r + 1) * (c + 1)), "cells-counted", ("Нүднүүдийг тоолжээ. Хоёр захын нүдний хоорондох алхмыг тоолно.", "The cells were counted. Count the steps between the end cells."))],
             (f"Булангууд: $n$, $n + {c}$, $n + {7*r}$, $n + {7*r+c}$. $(n + {c})(n + {7*r}) - n(n + {7*r+c}) = {d}$. $n$ хорогдоно.", f"The corners are $n$, $n + {c}$, $n + {7*r}$ and $n + {7*r+c}$. $(n + {c})(n + {7*r}) - n(n + {7*r+c}) = {d}$. The $n$ cancels."),
             ("Дөрвөн булангийн тоог $n$-ээр илэрхийлээрэй.", "Write the numbers in the four corners in terms of $n$."), [f"Eq(expand((n+{c})*(n+{7*r}) - n*(n+{7*r+c})), {d})"],
             fig=grid_rect((1.5,) * (c + 1), (1.2,) * (r + 1), cells, height=70 + 45 * r, shade=[(0, 0), (0, c), (r, 0), (r, c)]))


@G_.kind("figure", 3, [(36, 5, 3), (50, 6, 3), (28, 4, 3)])
def _(p, w, h):
    assert p % 2 == 0
    t = 0.9
    V = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "E": (-t, -t), "F": (w + t, -t), "G": (w + t, h + t), "H": (-t, h + t), "I": (w, h * 0.5), "J": (w + t, h * 0.5)}
    O = [polygon("E", "F", "G", "H", fill=True), polygon("A", "B", "C", "D", fill="paper"), seg("I", "J", "x")]
    return P(f"Тэгш өнцөгт цэцэрлэгийн периметр ${p}$ м. Зурагт үзүүлснээр түүнийг тойруулан бүх талаар нь $x$ м өргөн зам тавьжээ. Замын талбайг (м²) $x$-ээр илэрхийлж, хаалтгүй бичээрэй.", f"A rectangular garden has a perimeter of ${p}$ m. A path $x$ m wide goes all the way around it, as in the picture. Write the area of the path, in m², in terms of $x$ and without brackets.",
             pm([4, p, 0]), [(pm([p, 0]), "corners-missed", ("Дөрвөн булангийн квадратыг орхижээ.", "The four corner squares are missing.")), (pm([1, p, 0]), "corners-missed", ("Нэг л булан тоолжээ. Дөрвөн булан бий.", "Only one corner was counted. There are four.")), (pm([4, 2 * p, 0]), "perimeter-doubled", ("Периметрийг хоёр дахин авчээ.", "The perimeter was taken twice.")) ],
             (f"Цэцэрлэгийн талууд $a$, $b$ бол замын талбай $(a + 2x)(b + 2x) - ab = 2x(a + b) + 4x^2$. $2(a + b) = {p}$ тул $4x^2 + {p}x$.", f"If the sides of the garden are $a$ and $b$, the area of the path is $(a + 2x)(b + 2x) - ab = 2x(a + b) + 4x^2$. Since $2(a + b) = {p}$, it is $4x^2 + {p}x$."),
             ("Замыг талуудын дагуух тэгш өнцөгт ба булангийн квадратуудад хуваагаарай.", "Cut the path into rectangles along the sides and squares at the corners."), [f"Eq(expand((a + 2*x)*({p//2} - a + 2*x) - a*({p//2} - a) - (4*x**2 + {p}*x)), 0)"], fig=geo_fig(V, O, height=170))


@G_.kind("modelling", 3, [(2000000, 10), (5000000, 12), (1000000, 8)])
def _(s, r):
    v = s * r * r // 10000
    f = lambda t: f"${big(t)}$"
    return P(f"Хоёр хүн тус бүр ${big(s)}$ төгрөгийг жилийн ${r}\\%$ хүүтэй хадгалуулжээ. Эхнийх нь жил бүрийн хүүгээ хадгаламж дээрээ нэмдэг тул $2$ жилийн дараа ${big(s)}(1 + r)^2$ төгрөгтэй болно. Хоёр дахь нь зөвхөн анхны мөнгөнөөс хүү авдаг тул ${big(s)}(1 + 2r)$ төгрөгтэй болно. $r = {num(Q(r, 100))}$ бол $2$ жилийн дараа эхнийх нь хэдэн төгрөгөөр илүү мөнгөтэй болох вэ?", f"Two people each save ${big(s)}$ tugriks at ${r}\\%$ a year. The first adds the interest to the savings every year and has ${big(s)}(1 + r)^2$ tugriks after $2$ years. The second gets interest only on the starting amount and has ${big(s)}(1 + 2r)$ tugriks. With $r = {num(Q(r, 100))}$, how many tugriks more does the first person have after $2$ years?",
             f(v), [(f(s * r // 100), "square-forgotten", ("Энэ нь нэг жилийн хүү. Ялгаварт $r$ биш, $r^2$ үлдэнэ.", "That is the interest of one year. The difference contains $r^2$, not $r$.")), (f(2 * s * r // 100), "square-forgotten", ("Энэ нь хоёр дахь хүний нийт хүү.", "That is all the interest of the second person.")), (f(2 * v), "arith", ("$r^2$-ыг хоёр дахин авчээ.", "The term with $r^2$ was taken twice."))],
             (f"$(1 + r)^2 - (1 + 2r) = 1 + 2r + r^2 - 1 - 2r = r^2$. Ялгавар ${big(s)} \\cdot {num(Q(r, 100))}^2 = {big(v)}$ төгрөг.", f"$(1 + r)^2 - (1 + 2r) = 1 + 2r + r^2 - 1 - 2r = r^2$. The difference is ${big(s)} \\cdot {num(Q(r, 100))}^2 = {big(v)}$ tugriks."),
             ("Тоо орлуулахаас өмнө хоёр илэрхийллийн ялгаврыг хялбарчлаарай.", "Simplify the difference of the two expressions before you put in the numbers."), [f"Eq({s}*(1 + Rational({r},100))**2 - {s}*(1 + 2*Rational({r},100)), {v})"])


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Батламж, алдаа, холимог бодлого", "Claims, mistakes and mixed problems"),
          ("Аль аргыг хэрэглэхээ өөрөө олж, асуусан хэлбэрээр хариулна.", "Decide which method to use and answer in the form asked."),
          ("Хэд хэдэн аргыг хослуулан батламж шалгах, танил бус бодлогыг бодох.", "Combine methods to test claims and solve unfamiliar problems."),
          ("Квадрат, квадратын ялгавар, ерөнхий үржигдэхүүний аль нь харагдаж байгааг эхлээд хайгаарай.", "First look for a square, a difference of squares or a common factor."))


@H_.kind("find-the-mistake", 2, [(2, 3, ("Номин", "Nomin")), (3, 2, ("Билгүүн", "Bilguun")), (5, 2, ("Саруул", "Saruul"))])
def _(k, b, nm):
    e = pol([k * k, 0, -k * k * b * b])
    s1 = f"{br(k, k*b)}{br(k, -k*b)}"
    f = lambda c: m(f"{c}{br(1, b)}{br(1, -b)}")
    tb = lambda i: table([("Алхам", "Step")[i], ("Үр дүн", "Result")[i]], [["$1$", m(s1)], ["$2$", f(k)]])
    return P(f"{nm[0]} ${e}$ илэрхийллийг хоёр алхмаар задалжээ.{tb(0)}Хоёр дахь алхам буруу. Зөв бүрэн задаргааг бичээрэй.", f"{nm[1]} factored ${e}$ in two steps.{tb(1)}The second step is wrong. Write the correct complete factoring.",
             f(k * k), [(f(k), "factor-once", (f"Хаалт бүрээс ${k}$ гарна. Нийт ${k} \\cdot {k} = {k*k}$.", f"Each bracket gives a ${k}$. Together that is ${k} \\cdot {k} = {k*k}$.")), (m(s1), "stopped-early", (f"Хаалт бүрд ${k}$ гэсэн ерөнхий үржигдэхүүн үлджээ.", f"Each bracket still has the common factor ${k}$.")), (f(2 * k), "factor-added", (f"Хоёр ${k}$-ыг нэмсэн байна. Үржигдэхүүнүүдийг үржүүлнэ.".replace(f"${k}$-ыг", f"${k}$ тоог"), f"The two factors ${k}$ were added. Factors are multiplied.")) if 2 * k != k * k else (f(8), "arith", ("Тэргүүлэх коэффициент $8$ болно. $4$ байх ёстой.", "The leading coefficient becomes $8$. It has to be $4$."))],
             (f"${lin(k, k*b)} = {k}{br(1, b)}$, ${lin(k, -k*b)} = {k}{br(1, -b)}$. Үржвэр нь ${f(k*k)[1:-1]}$.", f"${lin(k, k*b)} = {k}{br(1, b)}$ and ${lin(k, -k*b)} = {k}{br(1, -b)}$. The product is ${f(k*k)[1:-1]}$."),
             ("Хаалт бүрээс тусад нь ерөнхий үржигдэхүүн гаргаарай.", "Take the common factor out of each bracket separately."), [same(f"{k*k}*(x+{b})*(x-{b})", f"{k*k}*x**2 - {k*k*b*b}")])


@H_.kind("explain", 3, [0, 1, 2])
def _(i):
    return [
        lambda: claim("$x^2 + bx + c$ бүхэл тоотой хоёр хаалтын үржвэр болж задардаг бол $x^2 - bx + c$ бас тэгж задарна.", "If $x^2 + bx + c$ factors into two brackets with integers, then so does $x^2 - bx + c$.", "A",
                      [("Худал болох жишээ байхгүй. Хоёр тооны тэмдгийг хоёуланг нь солиход л хангалттай.", "There is no example where it fails. Just change both signs in the brackets."), ("$x^2 + 5x + 6$ ба $x^2 - 5x + 6$ хоёулаа задардаг тул үнэн болох жишээ бий.", "$x^2 + 5x + 6$ and $x^2 - 5x + 6$ both factor, so there are examples where it is true."), ("Ганц тохиолдол биш. Ямар ч $p$, $q$ байсан тэмдгийг нь сольж болно.", "It is not a single case. The signs can be changed for any $p$ and $q$.")],
                      ("$(x + p)(x + q) = x^2 + bx + c$ бол $(x - p)(x - q) = x^2 - bx + c$. Иймд үргэлж үнэн.", "If $(x + p)(x + q) = x^2 + bx + c$, then $(x - p)(x - q) = x^2 - bx + c$. So it is always true."), ("Хоёр хаалтын тэмдгийг хоёуланг нь солиод нээж үзээрэй.", "Change the signs in both brackets and expand."), ["Eq(expand((x-p)*(x-q)), expand(x**2 - (p+q)*x + p*q))"]),
        lambda: claim("$n$ натурал тоо бол $x^2 + n$ илэрхийлэл бүхэл тоотой хоёр хаалтын үржвэр болж задарна.", "For a positive integer $n$, $x^2 + n$ factors into two brackets with integers.", "N",
                      [("$x^2 + 4$ задрахгүй: $(x + 2)^2$-д дунд гишүүн гарна.", "$x^2 + 4$ does not factor: $(x + 2)^2$ has a middle term."), ("Ийм $n$ олдохгүй. Нийлбэр нь $0$ бол хоёр тоо эсрэг тэмдэгтэй, үржвэр нь эерэг байж чадахгүй.", "There is no such $n$. If the sum is $0$, the two numbers have opposite signs and their product cannot be positive."), ("Тийм ганц $n$ ч байхгүй. $p + q = 0$ үед $pq = -p^2$.", "There is not even one such $n$. When $p + q = 0$, $pq = -p^2$.")],
                      ("$x$ агуулсан гишүүн байхгүй тул $p + q = 0$, $q = -p$. Тэгвэл $pq = -p^2$ нь эерэг $n$-тэй тэнцэж чадахгүй. Иймд хэзээ ч үнэн биш.", "There is no term with $x$, so $p + q = 0$ and $q = -p$. Then $pq = -p^2$, which cannot be a positive $n$. So it is never true."), ("$p + q$ хэдтэй тэнцүү байх ёстой вэ?", "What does $p + q$ have to be?"), ["Eq(expand((x+p)*(x-p)), x**2 - p**2)"]),
        lambda: claim("$k$ бүхэл тоо бол $x^2 + kx + 4$ илэрхийлэл бүхэл тоотой хоёр хаалтын үржвэр болж задарна.", "For an integer $k$, $x^2 + kx + 4$ factors into two brackets with integers.", "S",
                      [("$x^2 + x + 4$ задрахгүй. Үржвэр нь $4$, нийлбэр нь $1$ байх бүхэл тоонууд байхгүй.", "$x^2 + x + 4$ does not factor. No integers have product $4$ and sum $1$."), ("$k = 5$ үед $(x + 1)(x + 4)$ болж задарна.", "For $k = 5$ it factors as $(x + 1)(x + 4)$."), ("Нэгээс олон $k$ бий: $4$, $5$, $-4$, $-5$.", "There is more than one such $k$: $4$, $5$, $-4$ and $-5$.")],
                      ("$k = 5$ үед $(x + 1)(x + 4)$ болно. $k = 1$ үед үржвэр нь $4$, нийлбэр нь $1$ байх бүхэл тоонууд олдохгүй. Иймд заримдаа үнэн.", "For $k = 5$ we get $(x + 1)(x + 4)$. For $k = 1$ no integers have product $4$ and sum $1$. So it is sometimes true."), ("$4$ тоог хоёр бүхэл тооны үржвэр болгон бичээд нийлбэрүүдийг нь хараарай.", "Write $4$ as a product of two integers in every way and look at the sums."), ["Eq(expand((x+1)*(x+4)), x**2+5*x+4)", "Eq(len(factor_list(x**2+x+4)[1]), 1)"]),
    ][i]()


@H_.kind("multi-step", 3, [(-2, 2), (-4, 8), (-6, 4)])
def _(p, q):
    n = 1 - p
    e = pol([1, p + q, p * q], "n")
    v = n + q
    assert sp.isprime(v) and [t for t in range(1, 200) if sp.isprime((t + p) * (t + q))] == [n]
    f = lambda t: (t + p) * (t + q)
    say = lambda t: (f"$n = {t}$ үед утга ${f(t)}$, анхны тоо биш.", f"At $n = {t}$ the value is ${f(t)}$, which is not prime.")
    return P(f"$n$ натурал тоо ба ${e}$ илэрхийллийн утга анхны тоо бол $n$-ийг олоорой.", f"$n$ is a positive integer and the value of ${e}$ is a prime number. Find $n$.",
             m(n), [(m(v), "wrong-quantity", (f"${v}$ бол илэрхийллийн утга.", f"${v}$ is the value of the expression.")), (m(n + 1), "arith", say(n + 1)), (m(n - 1), "arith", say(n - 1))],
             (f"${e} = {fac(p, q, 'n')}$. Анхны тоо бол бага үржигдэхүүн нь $1$ байна: ${lin(1, p, 'n')} = 1$, $n = {n}$. Утга нь ${v}$, анхны тоо мөн.", f"${e} = {fac(p, q, 'n')}$. For a prime the smaller factor has to be $1$: ${lin(1, p, 'n')} = 1$, so $n = {n}$. The value is ${v}$, which is prime."),
             ("Илэрхийллийг задлаарай. Анхны тоо ямар хоёр үржигдэхүүнтэй вэ?", "Factor the expression. What two factors does a prime number have?"), [f"Eq({n}**2 + ({p+q})*{n} + ({p*q}), {v})", f"isprime({v})"])


@H_.kind("figure", 3, [(7, 3), (9, 4), (8, 3)])
def _(a, b):
    s, t, r = a + b, a * a + b * b, a * b
    k = 6 / s
    V = {"A": (0, 0), "C": (a * k, 0), "B": (s * k, 0), "D": (0, a * k), "E": (a * k, a * k), "F": (a * k, b * k), "G": (s * k, b * k)}
    O = [polygon("A", "C", "E", "D", fill=True), polygon("C", "B", "G", "F", fill=True)]
    return P(f"$AB = {s}$ см хэрчим дээр $C$ цэг авч, $AC$ ба $CB$ хэрчмүүд дээр квадрат байгуулав. Хоёр квадратын талбайн нийлбэр ${t}$ см². $AC$ ба $CB$ талтай тэгш өнцөгтийн талбай хэдэн квадрат сантиметр вэ?", f"$C$ is a point on the segment $AB = {s}$ cm. Squares are built on $AC$ and on $CB$, and their areas add up to ${t}$ cm². What is the area, in square centimetres, of the rectangle with sides $AC$ and $CB$?",
             m(r), [(m(2 * r), "stopped-early", ("Энэ нь $2ab$. Хоёрт хуваах үлджээ.", "That is $2ab$. It still has to be halved.")), (m(rat(Q(s * s, 2))), "square-sum-ignored", ("Квадратуудын талбайг хасаагүй байна.", "The areas of the squares were not subtracted.")), (m(abs(t - s)), "square-forgotten", (f"${s}$ биш, ${s}^2 = {s*s}$ тоог ашиглана.", f"Use ${s}^2 = {s*s}$, not ${s}$."))],
             (f"$AC = a$, $CB = b$ гэвэл $a + b = {s}$, $a^2 + b^2 = {t}$. $2ab = {s}^2 - {t} = {2*r}$, $ab = {r}$.", f"Let $AC = a$ and $CB = b$. Then $a + b = {s}$ and $a^2 + b^2 = {t}$. $2ab = {s}^2 - {t} = {2*r}$, so $ab = {r}$."),
             ("$(a + b)^2$ адилтгалыг бичээрэй.", "Write out the identity for $(a + b)^2$."), [f"Eq(({s}**2 - {t})/2, {a}*{b})", f"Eq({a}+{b}, {s})", f"Eq({a}**2+{b}**2, {t})"], fig=geo_fig(V, O, show=("A", "B", "C"), height=170))


@H_.kind("figure", 3, [1, 2, 3])
def _(k):
    hyp, leg, r = [1, 0, k * k], [2 * k, 0], [1, 0, -k * k]
    fig = geo_fig({"A": (0, 0), "B": (5, 0), "C": (0, 3.2)}, [seg("C", "B", uni(pol(hyp))), seg("A", "C", uni(pol(leg))), seg("A", "B", "?"), {"kind": "angle", "at": "A", "from": "B", "to": "C", "right": True}], height=160)
    return P(f"Зурагт тэгш өнцөгт гурвалжин байна, $x > {k}$. Пифагорын теоремыг ашиглан «?» тэмдэглэсэн катетыг $x$-ээр илэрхийлж, язгуургүй бичээрэй.", f"The picture shows a right triangle, and $x > {k}$. Use the Pythagorean theorem to write the leg marked “?” in terms of $x$, without a root.",
             pm(r), [(pm(mul([1, -k], [1, -k])), "subtracted-not-squared", ("Гипотенузаас катетыг шууд хасжээ. Квадратуудыг нь хасна.", "The leg was taken from the hypotenuse directly. Subtract the squares.")), (m(pol(mul(r, r))), "stopped-early", ("Энэ нь катетын квадрат. Үүнийг нэг илэрхийллийн квадрат болгоно.", "That is the square of the leg. Write it as the square of one expression.")), (pm(hyp), "sign-lost", ("Энэ нь гипотенуз. Хасалтын дараа дунд гишүүн хасах тэмдэгтэй болно.", "That is the hypotenuse. After the subtraction the middle term has a minus sign."))],
             (f"$({pol(hyp)})^2 - ({pol(leg)})^2 = {pol(mul(hyp, hyp))} - {pol([4*k*k, 0, 0])} = {pol(mul(r, r))} = ({pol(r)})^2$. $x > {k}$ тул ${pol(r)} > 0$.", f"$({pol(hyp)})^2 - ({pol(leg)})^2 = {pol(mul(hyp, hyp))} - {pol([4*k*k, 0, 0])} = {pol(mul(r, r))} = ({pol(r)})^2$. Since $x > {k}$, ${pol(r)} > 0$."),
             ("Хоёр квадратын ялгаврыг хялбарчлаад бүтэн квадрат эсэхийг хараарай.", "Simplify the difference of the two squares and look for a perfect square."), [same(f"({sy(hyp)})**2 - ({sy(leg)})**2", f"({sy(r)})**2")], fig=fig)


@H_.kind("multi-step", 4, [(3, -2), (-1, 5), (4, -6)])
def _(a, b):
    t = lambda c, w="": f"{'+' if c > 0 else '-'} {abs(c)}{w}"
    e = f"x^2 + y^2 {t(-2*a, 'x')} {t(-2*b, 'y')} {t(a*a+b*b)}"
    o = lambda p, q: f"$({p},\\ {q})$"
    return P(f"${e} = 0$ бол $(x,\\ y)$ хосыг олоорой.", f"${e} = 0$. Find the ordered pair $(x,\\ y)$.",
             o(a, b), [(o(-a, -b), "sign-lost", (f"${br(1, -a)}^2 = 0$ үед $x = {a}$. Тэмдгүүд эсрэг байна.", f"${br(1, -a)}^2 = 0$ means $x = {a}$. The signs are the opposite ones.")), (o(b, a), "swapped", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ changed places.")), (o(2 * a, 2 * b), "middle-not-halved", ("Дунд гишүүн $2ab$ тул коэффициентийг хоёрт хуваана.", "The middle term is $2ab$, so the coefficient has to be halved."))],
             (f"${a*a+b*b} = {a*a} + {b*b}$ гэж хуваавал ${br(1, -a)}^2 + {br(1, -b, 'y')}^2 = 0$. Квадратууд сөрөг биш тул хоёулаа $0$: $x = {a}$, $y = {b}$.", f"Splitting ${a*a+b*b} = {a*a} + {b*b}$ gives ${br(1, -a)}^2 + {br(1, -b, 'y')}^2 = 0$. Squares are never negative, so both are $0$: $x = {a}$ and $y = {b}$."),
             ("Сул гишүүнийг хоёр хэсэгт хувааж, хоёр бүтэн квадрат гаргаарай.", "Split the constant so that two perfect squares appear."), [f"Eq(expand((x-({a}))**2 + (y-({b}))**2 - (x**2 + y**2 + ({-2*a})*x + ({-2*b})*y + {a*a+b*b})), 0)"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодохын өмнө товч зам хайгаарай.", "Look for a short way before you start."),
         ("Задлах аргыг танил бус бодлогод ашиглах.", "Use factoring in problems of an unfamiliar kind."),
         ("Нэг тоог нэмээд буцааж хасах, эсвэл үржигдэхүүн бүрийг тусад нь задлах нь тусална.", "It helps to add and subtract the same thing, or to factor each piece on its own."))


@X.kind("multi-step", 5, [0, 1, 2])
def _(i):
    e, sq, q, r, w, lost = [
        ("x^4 + 4", "(x^2 + 2)^2", "4x^2", "(x^2 + 2x + 2)(x^2 - 2x + 2)", "(x^2 + 2)(x^2 - 2)", "(x^2 + 2)^2"),
        ("x^4 + 64", "(x^2 + 8)^2", "16x^2", "(x^2 + 4x + 8)(x^2 - 4x + 8)", "(x^2 + 8)(x^2 - 8)", "(x^2 + 8)^2"),
        ("x^4 + x^2 + 1", "(x^2 + 1)^2", "x^2", "(x^2 + x + 1)(x^2 - x + 1)", "(x^2 + 1)(x^2 - 1)", "(x^2 + 1)^2")][i]
    third = r.split(")(")[0] + ")^2"
    s = lambda t: sp.sstr(sp.sympify(t.replace("^", "**").replace("16x", "16*x").replace("2x", "2*x").replace("4x", "4*x").replace(")(", ")*(")))
    return P(f"${e}$ илэрхийллийг бүхэл коэффициенттэй хоёр олон гишүүнтийн үржвэр болгон задлаарай. Тус бүр нь гурван гишүүнтэй байна.", f"Factor ${e}$ into a product of two trinomials with integer coefficients.",
             m(r), [(m(w), "sum-of-squares", ("Хаалтыг нээвэл сул гишүүн сөрөг гарна.", "Expanding gives a negative constant term.")), (m(lost), "extra-term", (f"Энэ квадратад ${q}$ гишүүн илүү гарна. Түүнийг хасна.", f"This square contains an extra ${q}$. It has to be subtracted.")), (m(third), "sign-lost", ("Хоёр хаалтын дунд гишүүн эсрэг тэмдэгтэй байж л $x^3$ хорогдоно.", "The middle terms of the two brackets need opposite signs so that $x^3$ cancels."))],
             (f"${e} = {sq} - {q}$. Квадратын ялгаврыг задалбал ${r}$.", f"${e} = {sq} - {q}$. As a difference of squares this is ${r}$."),
             (f"${sq}$ квадратыг нээгээд, анхны илэрхийллээс юугаар илүү болохыг хараарай.", f"Expand ${sq}$ and see by how much it is larger than the given expression."), [f"Eq(expand(({s(r)}) - ({s(e)})), 0)", f"Eq(expand(({s(sq)}) - ({s(q)}) - ({s(e)})), 0)"])


@X.kind("reverse", 5, [(3, 2, 29), (2, 5, 30), (4, 1, 31)])
def _(a, b, n):
    # xy + ax + by = n  ->  (x + b)(y + a) = n + ab
    N = n + a * b
    sol = [(d - b, N // d - a) for d in range(1, N + 1) if N % d == 0 and d - b > 0 and N // d - a > 0]
    assert len(sol) == 2, (a, b, n, sol)
    e = f"xy + {lin(a, 0)} + {lin(b, 0, 'y')}"
    j = lambda xs: "$" + ",\\ ".join(f"({p},\\ {q})" for p, q in xs) + "$"
    return P(f"$x$, $y$ натурал тоонууд бөгөөд ${e} = {n}$. $(x,\\ y)$ хосыг бүгдийг нь олоорой.", f"$x$ and $y$ are positive integers with ${e} = {n}$. Find all the ordered pairs $(x,\\ y)$.",
             j(sol), [(j(sol[:1]), "stopped-early", ("Өөр нэг хос бас бий.", "There is one more pair.")), (j([(p + b, q + a) for p, q in sol]), "stopped-early", (f"Эдгээр нь $x + {b}$ ба $y + {a}$-ийн утгууд.".replace(f"$y + {a}$-ийн", f"$y + {a}$ хаалтын"), f"These are the values of $x + {b}$ and $y + {a}$.")), (j([(q, p) for p, q in sol]) if {(q, p) for p, q in sol} != set(sol) else j([(p + 1, q) for p, q in sol]), "swapped", ("Хосуудыг тэгшитгэлд орлуулж шалгаарай. Дараалал нь $(x,\\ y)$.", "Substitute the pairs to check them. The order is $(x,\\ y)$."))],
             (f"Хоёр талд ${a*b}$-г нэмбэл $(x + {b})(y + {a}) = {N}$. ".replace(f"${a*b}$-г", f"${a*b}$ тоог") + f"$x + {b} > {b}$, $y + {a} > {a}$ тул " + " эсвэл ".join(f"${p+b} \\cdot {q+a}$" for p, q in sol) + f". Эндээс " + " ба ".join(f"$({p},\\ {q})$" for p, q in sol) + ".", f"Adding ${a*b}$ to both sides gives $(x + {b})(y + {a}) = {N}$. Since $x + {b} > {b}$ and $y + {a} > {a}$, it is " + " or ".join(f"${p+b} \\cdot {q+a}$" for p, q in sol) + ". This gives " + " and ".join(f"$({p},\\ {q})$" for p, q in sol) + "."),
             ("Хоёр талд нэг тоо нэмбэл зүүн тал бүлэглэх аргаар задарна.", "Add one number to both sides so that the left side factors by grouping."), [f"Eq({p}*{q} + {a}*{p} + {b}*{q}, {n})" for p, q in sol] + [f"Eq(expand((x+{b})*(y+{a})), x*y + {a}*x + {b}*y + {a*b})"])


@X.kind("multi-step", 5, [10, 20, 50])
def _(n):
    r = Q(n + 1, 2 * n)
    f = lambda t: f"$\\frac{{{Q(t).p}}}{{{Q(t).q}}}$"
    k = lambda t: f"\\left(1 - \\frac{{1}}{{{t}^2}}\\right)"
    prod = sp.prod([1 - Q(1, i * i) for i in range(2, n + 1)])
    assert prod == r
    return P(f"$${k(2)}{k(3)}{k(4)} \\cdots {k(n)}$$ үржвэрийг олж, үл хураагдах бутархайгаар бичээрэй.", f"Find the product $${k(2)}{k(3)}{k(4)} \\cdots {k(n)}$$ as a fraction in lowest terms.",
             f(r), [(f(Q(n - 1, 2 * n)), "sign-lost", (f"Сүүлийн үржигдэхүүнээс $\\frac{{{n+1}}}{{{n}}}$ үлдэнэ, $\\frac{{{n-1}}}{{{n}}}$ биш.", f"The last factor leaves $\\frac{{{n+1}}}{{{n}}}$, not $\\frac{{{n-1}}}{{{n}}}$.")), (f(Q(1, n)), "half-product", ("Зөвхөн $1 - \\frac{1}{k}$ хэлбэрийн үржигдэхүүнүүдийг авчээ. $1 + \\frac{1}{k}$ үлджээ.", "Only the factors of the form $1 - \\frac{1}{k}$ were used. The factors $1 + \\frac{1}{k}$ are left.")), (f(Q(n + 1, n)), "half-forgotten", ("Эхний үржигдэхүүнээс үлдэх $\\frac{1}{2}$-ийг орхижээ.", "The $\\frac{1}{2}$ left by the first factor is missing."))],
             (f"$1 - \\frac{{1}}{{k^2}} = \\frac{{k-1}}{{k}} \\cdot \\frac{{k+1}}{{k}}$. $\\frac{{k-1}}{{k}}$ үржигдэхүүнүүдийн үржвэр $\\frac{{1}}{{{n}}}$, $\\frac{{k+1}}{{k}}$ үржигдэхүүнүүдийнх $\\frac{{{n+1}}}{{2}}$. Хариу {f(r)}.", f"$1 - \\frac{{1}}{{k^2}} = \\frac{{k-1}}{{k}} \\cdot \\frac{{k+1}}{{k}}$. The factors $\\frac{{k-1}}{{k}}$ multiply to $\\frac{{1}}{{{n}}}$ and the factors $\\frac{{k+1}}{{k}}$ to $\\frac{{{n+1}}}{{2}}$. The answer is {f(r)}."),
             ("Хаалт бүр квадратын ялгавар. Задлаад дараалсан үржигдэхүүнүүдийг хураагаарай.", "Each bracket is a difference of squares. Factor it and cancel neighbouring factors."), [f"Eq(Product(1 - 1/k**2, (k, 2, {n})).doit(), Rational({r.p},{r.q}))"])


@X.kind("figure", 5, [(2, 3, 5), (1, 4, 6), (3, 4, 7)])
def _(a, b, c):
    e, s = 4 * (a + b + c), a * a + b * b + c * c
    r = 2 * (a * b + b * c + c * a)
    V = {"a": (0, 0), "b": (4.4, 0), "c": (4.4, 2.4), "d": (0, 2.4), "e": (5.8, 1), "f": (5.8, 3.4), "g": (1.4, 3.4)}
    O = [seg("a", "b", "a"), seg("b", "c"), seg("c", "d"), seg("d", "a", "c"), seg("b", "e", "b"), seg("e", "f"), seg("f", "c"), seg("f", "g"), seg("g", "d")]
    return P(f"Тэгш өнцөгт параллелепипедийн ирмэгүүд $a$, $b$, $c$ сантиметр. $12$ ирмэгийн уртын нийлбэр ${e}$ см, $a^2 + b^2 + c^2 = {s}$. Гадаргуугийн талбай хэдэн квадрат сантиметр вэ?", f"A rectangular box has edges of $a$, $b$ and $c$ centimetres. The total length of its $12$ edges is ${e}$ cm, and $a^2 + b^2 + c^2 = {s}$. What is its surface area, in square centimetres?",
             m(r), [(m(r // 2), "half-surface", ("Энэ нь $ab + bc + ca$. Талс бүр хоёр удаа байна.", "That is $ab + bc + ca$. Every face appears twice.")), (m((e // 4) ** 2), "squares-not-subtracted", (f"Энэ нь $(a + b + c)^2$. $a^2 + b^2 + c^2$-ыг хасна.", "That is $(a + b + c)^2$. Subtract $a^2 + b^2 + c^2$.")), (m(e * e - s), "edges-not-divided", ("Ирмэг бүр дөрвөн удаа байгааг тооцоогүй байна.", "Each edge length appears four times. The sum was not divided by four."))],
             (f"$a + b + c = {e} \\div 4 = {e//4}$. $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$ тул гадаргуугийн талбай $2(ab + bc + ca) = {(e//4)**2} - {s} = {r}$.", f"$a + b + c = {e} \\div 4 = {e//4}$. Since $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$, the surface area is $2(ab + bc + ca) = {(e//4)**2} - {s} = {r}$."),
             ("Гурван тооны нийлбэрийн квадратыг нээгээрэй. Гадаргуугийн томьёо түүн дотор харагдана.", "Expand the square of a sum of three numbers. The formula for the surface area appears in it."), [f"Eq(({e}/4)**2 - {s}, 2*({a}*{b}+{b}*{c}+{c}*{a}))", f"Eq({a}**2+{b}**2+{c}**2, {s})"], fig=geo_fig(V, O, height=160))


PARTS = [A, B, C, D, E_, F_, G_, H_, X]
