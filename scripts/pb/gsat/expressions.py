# -*- coding: utf-8 -*-
"""SAT Math · Equivalent expressions.

Skill: rewrite powers, roots, polynomials and fractions with letters in the
form that answers the question, and find constants that make two forms equal.
What goes wrong: the outer power misses the coefficient, exponents added when
they should be multiplied, a minus that reaches only one term, terms cancelled
instead of factors, denominators added.
Can do it: see a structure (a square, a difference of squares, a repeated
block) and use it before any long calculation.
"""
from bank_kit import WHY, E, F, Part, Q, R, dec, geo_fig, lin, par, plane, polygon, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "equivalent-expressions", "sat-ee"
TITLE = "Equivalent Expressions"
BLURB = "Powers and roots, expanding and factoring, fractions with letters, and the constants that make two expressions equal."
MASTERY = {
    "skill": "Rewrite an expression in the form that answers the question.",
    "mistakes": [
        "Leaving the coefficient out of an outer power, as in $(2x^3)^4 = 2x^{12}$.",
        "Mixing up when exponents are added and when they are multiplied.",
        "Letting a minus sign reach only the first term in brackets.",
        "Cancelling terms instead of common factors in a fraction.",
        "Adding or subtracting denominators.",
    ],
    "canDo": "Find unknown constants in an identity, use a repeated block or a difference of squares to save work, and repair a wrong simplification.",
}
WHY.update({
    "outer-power": "The outer power also applies to the number in front of the letter.",
    "exponent-rule": "Multiplying powers adds exponents. A power of a power multiplies them.",
    "negative-exponent": "A negative exponent means a reciprocal, so the factor moves across the fraction bar.",
    "sign": "One sign was lost in the working.",
    "minus-one-term": "The minus sign must change every term inside the brackets.",
    "middle-term": "A product of two brackets also has middle terms. They are missing here.",
    "cancel-terms": "Only common factors cancel. Terms that are added or subtracted do not.",
    "add-denominators": "Fractions need a common denominator. Denominators are never added or subtracted.",
    "halfway": "This is a step on the way, not the quantity asked for.",
    "root-power": "In $x^{m/n}$ the denominator $n$ is the root and the numerator $m$ is the power.",
    "not-smallest": "This value works, but a smaller one works too.",
    "partial": "Part of the expression was left out.",
    "scale": "The factor in front was not taken into account.",
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def po(cs, x="x"):
    """A polynomial from its coefficients, highest power first."""
    out, d = "", len(cs) - 1
    for i, c in enumerate(cs):
        c, e = Q(c), d - i
        if c == 0:
            continue
        v = "" if e == 0 else x if e == 1 else f"{x}^{e}"
        t = (rat(abs(c)) if abs(c) != 1 or e == 0 else "") + v
        out += (("-" if c < 0 else "") + t) if not out else f" {'-' if c < 0 else '+'} {t}"
    return out or "0"


def ps(cs, x="x"):
    """The same polynomial for sympy."""
    d = len(cs) - 1
    return "(" + " + ".join(f"({Q(c)})*{x}**{d - i}" for i, c in enumerate(cs)) + ")"


def mul(*fs):
    out = [Q(1)]
    for f in fs:
        r = [Q(0)] * (len(out) + len(f) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(f):
                r[i + j] += a * b
        out = r
    return out


def add(p, q, k=1):
    m = max(len(p), len(q))
    p, q = [0] * (m - len(p)) + list(p), [0] * (m - len(q)) + list(q)
    return [Q(a) + k * Q(b) for a, b in zip(p, q)]


def xm(r):
    """x - r as printed."""
    return lin(1, -Q(r))


def br(r):
    return "x" if r == 0 else f"({xm(r)})"


def eq(l, r):
    return f"Eq(simplify(({l}) - ({r})), 0)"


def pw(b, e):
    e = Q(e)
    return "" if e == 0 else b if e == 1 else f"{b}^{{{e}}}"


def mono(c, **es):
    """c x^a y^b as one fraction with positive exponents."""
    c = Q(c)
    top = "".join(pw(k, e) for k, e in es.items() if e > 0)
    bot = "".join(pw(k, -e) for k, e in es.items() if e < 0)
    t = (str(abs(c.p)) if abs(c.p) != 1 or not top else "") + top
    b = (str(c.q) if c.q != 1 else "") + bot
    return ("-" if c < 0 else "") + (F(t, b) if b else t)


def rect(w, h, bottom=None, left=None, mid=None, right=None, height=150):
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "u": (w * .3, h * .42), "v": (w * .7, h * .42)}
    O = [seg("a", "b", bottom), seg("b", "c", right), seg("c", "d"), seg("d", "a", left)]
    if mid:
        O.append(seg("u", "v", mid, bare=True))
    return geo_fig(pts, O, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, "Powers with whole and negative exponents",
         "Simplify each power and write answers with positive exponents.",
         "Use the exponent rules forwards and backwards.",
         "Multiply powers: add exponents. Divide: subtract. Power of a power: multiply.")


@A.kind("direct", 1, [(3, 4, 2, 3, 5, 6), (2, 2, 4, 8, 3, 9), (-2, 2, 3, 4, 1, 5)])
def _(c, p, k, d, q, r):
    den = mono(d, x=q, y=r)
    a = mono(Q(c**k, d), x=p * k - q, y=k - r)
    return E(f"Simplify $\\frac{{({c}x^{p}y)^{k}}}{{{den}}}$, where $x$ and $y$ are not zero. Use positive exponents only.",
             f"${a}$", [(f"${mono(Q(c, d), x=p*k-q, y=k-r)}$", "outer-power"),
                        (f"${mono(Q(c**k, d), x=p+k-q, y=k-r)}$", "exponent-rule", f"In $(x^{p})^{k}$ the exponents are multiplied, not added."),
                        (f"${mono(Q(c**k, d), x=p*k-q, y=r-k)}$", "negative-exponent", f"There are more factors $y$ below than above, so $y$ stays in the denominator.")],
             f"The top is ${par(c)}^{k} \\cdot x^{{{p*k}}}y^{k} = {c**k}x^{{{p*k}}}y^{k}$. Divide the numbers and subtract the exponents: ${c**k} \\div {d} = {rat(Q(c**k, d))}$, $x^{{{p*k}-{q}}} = {pw('x', p*k-q)}$ and $y^{{{k}-{r}}} = y^{{{k-r}}}$. The result is ${a}$.",
             f"First raise every factor in the brackets to the power ${k}$, the number too.",
             [eq(f"(({c})*x**{p}*y)**{k}/({d}*x**{q}*y**{r})", f"Rational({c**k},{d})*x**{p*k-q}*y**({k-r})")])


@A.kind("reverse", 2, [(8, 2, 3), (9, 1, 3), (13, 3, 6)])
def _(a, b, k):
    v = Q(a - b, k - 1)
    xb = pw("x", b)
    return E(f"The equation $\\frac{{x^n \\cdot x^{{{a}}}}}{{{xb}}} = (x^n)^{k}$ is true for every $x > 0$. What is the value of $n$?",
             n(v), [(n(Q(a + b, k - 1)), "exponent-rule", "Dividing powers subtracts the exponent below. It was added here."),
                    (n(a - b), "partial", f"The equation $n + {a-b} = {k}n$ still has to be solved for $n$."),
                    (n(Q(b, a - k)), "exponent-rule", f"In $x^n \\cdot x^{{{a}}}$ the exponents are added, not multiplied.")],
             f"The left side is $x^{{n + {a} - {b}}} = x^{{n + {a-b}}}$ and the right side is $x^{{{k}n}}$. So $n + {a-b} = {k}n$, ${k-1}n = {a-b}$ and $n = {rat(v)}$.",
             "Write each side as one power of $x$. Then the exponents must be equal.",
             [f"Eq({v} + {a} - {b}, {k}*{v})", f"Eq(2**{v}*2**{a}/2**{b}, (2**{v})**{k})"])


@A.kind("multi-step", 2, [(2, 3, -1), (3, 2, 1), (5, 2, -1)])
def _(b, j, s):
    k = b**j + s
    op = "+" if s > 0 else "-"
    return E(f"For every number $n$, ${b}^{{n+{j}}} {op} {b}^n = k \\cdot {b}^n$. What is the value of the constant $k$?",
             n(k), [(n(b**j), "partial", f"The second term ${b}^n$ is $1 \\cdot {b}^n$. It changes the count by $1$."),
                    (n(b * j + s), "exponent-rule", f"${b}^{j}$ is ${b**j}$, not ${b} \\cdot {j}$."),
                    (n(b * j), "exponent-rule", f"${b}^{{n+{j}}}$ is ${b}^{j} \\cdot {b}^n$, and ${b}^{j}$ is not ${b} \\cdot {j}$.")],
             f"${b}^{{n+{j}}} = {b}^{j} \\cdot {b}^n = {b**j} \\cdot {b}^n$. Taking out ${b}^n$ gives $({b**j} {op} 1) \\cdot {b}^n$, so $k = {k}$.",
             f"Write ${b}^{{n+{j}}}$ as a number times ${b}^n$.",
             [eq(f"{b}**(n+{j}) + ({s})*{b}**n", f"{k}*{b}**n")])


@A.kind("modelling", 2, [(38, 3, "photos", 21), (37, 4, "songs", 22), (39, 2, "videos", 30)])
def _(d, m, what, f):
    v = d + m - f
    t = table(["File", "Size (bytes)"], [["photo", "$2^{21}$"], ["song", "$2^{22}$"], ["video", "$2^{30}$"]])
    return E(f"One drive holds $2^{{{d}}}$ bytes.{t}How many {what} fit on ${2**m}$ such drives in total? Write the answer as a power of $2$.",
             f"$2^{{{v}}}$", [(f"$2^{{{d-f}}}$", "partial", f"That is the number for one drive. There are ${2**m}$ drives."),
                              (f"$2^{{{d-f+2**m}}}$", "exponent-rule", f"Multiplying by ${2**m} = 2^{m}$ adds ${m}$ to the exponent, not ${2**m}$."),
                              (f"$2^{{{d+m+f}}}$", "exponent-rule", "Dividing by the file size subtracts its exponent.")],
             f"The drives hold ${2**m} \\cdot 2^{{{d}}} = 2^{m} \\cdot 2^{{{d}}} = 2^{{{d+m}}}$ bytes. Divide by the size of one file: $2^{{{d+m}}} \\div 2^{{{f}}} = 2^{{{v}}}$.",
             f"Write ${2**m}$ as a power of $2$ first.", [f"Eq({2**m}*2**{d}/2**{f}, 2**{v})"])


@A.kind("find-the-mistake", 2, [(5, 2, 2), (2, 3, 3), (3, 2, 4)])
def _(c, p, k):
    e = p * k
    return E(f"Lina wrote $({c}x^{{-{p}}})^{k} = {c}x^{{-{e}}} = \\frac{{1}}{{{c}x^{{{e}}}}}$. She made two mistakes. Write the correct result with a positive exponent.",
             f"${mono(c**k, x=-e)}$", [(f"${mono(c, x=-e)}$", "outer-power"),
                                      (f"${mono(Q(1, c**k), x=-e)}$", "negative-exponent", f"The exponent $-{e}$ belongs only to $x$. The number ${c**k}$ stays on top."),
                                      (f"$-{c**k}x^{{{e}}}$", "negative-exponent", "A negative exponent gives a reciprocal, not a negative number.")],
             f"The power ${k}$ also applies to ${c}$: $({c}x^{{-{p}}})^{k} = {c**k}x^{{-{e}}}$. Only $x$ has the negative exponent, so only $x$ moves down: ${mono(c**k, x=-e)}$.",
             f"Look at what happens to the number ${c}$ in each step.", [eq(f"({c}*x**(-{p}))**{k}", f"{c**k}/x**{e}")])


@A.kind("reverse", 3, [(2, 2, 3, 3), (3, 5, 4, 2), (4, 1, 3, 3)])
def _(k, a, b, m):
    x = Q(a, b)
    return E(f"If $x > 0$ and $x^{{-{k}}} = {rat(x**-k)}$, what is the value of $x^{m}$? Give a fraction.",
             n(x**m), [(n(x**-m), "negative-exponent", f"The exponent $-{k}$ means a reciprocal, so $x = {rat(x)}$ and not ${rat(1/x)}$."),
                       (n(x), "halfway", "That is $x$. The question asks for a power of $x$."),
                       (n(-x**m), "negative-exponent", "A negative exponent does not make the value negative.")],
             f"Take reciprocals: $x^{k} = {rat(x**k)}$. Since $x > 0$, $x = {rat(x)}$. Then $x^{m} = {rat(x**m)}$.",
             f"Turn $x^{{-{k}}}$ into $\\frac{{1}}{{x^{k}}}$ and find $x$.", [f"Eq(Rational({a},{b})**(-{k}), {x**-k})", f"Eq(Rational({a},{b})**{m}, {x**m})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Roots and fractional exponents",
         "Change between roots and fractional exponents, and simplify roots.",
         "Move between root form and power form and simplify exact roots.",
         "The denominator of the exponent is the root, the numerator is the power.")


def root(r, m):
    return R(pw("x", m), r)


@B.kind("direct", 1, [((3, 2), (4, 1)), ((2, 3), (5, 1)), ((4, 3), (6, 1))])
def _(u, v):
    (r, m), (s, k) = u, v
    p, q = Q(m, r), Q(k, s)
    X = lambda e: f"$x^{{{('-' if e < 0 else '') + str(abs(e.p)) + ('/' + str(e.q) if e.q != 1 else '')}}}$"
    return E(f"Write $\\frac{{{root(r, m)}}}{{{root(s, k)}}}$ as a single power of $x$, where $x > 0$.",
             X(p - q), [(X(p + q), "exponent-rule", "Dividing powers subtracts the exponents. They were added here."),
                        (X(1 / p - 1 / q), "root-power"),
                        (X(p / q), "exponent-rule", "Dividing powers subtracts the exponents. They were divided here.")],
             f"${root(r, m)} = x^{{{p}}}$ and ${root(s, k)} = x^{{{q}}}$. Subtract: ${rat(p)} - {rat(q)} = {rat(p-q)}$, so the result is {X(p-q)}.",
             "Write both roots as fractional exponents.", [f"Eq({p} - {q}, {p-q})", f"Eq(root(2**{r*s*m}, {r})/root(2**{r*s*k}, {s}), 2**({r*s}*({p-q})))"])


@B.kind("direct", 2, [(2, 6, 2, -3), (3, 5, -3, 4), (5, 5, 2, -3)])
def _(b, i, j, k):
    c = i + j + k
    t = lambda a: ("-" if a < 0 else "+") + f" \\sqrt{{{a*a*b}x}}"
    sgn = lambda a: "-" if a < 0 else "+"
    rs = i * i * b + (1 if j > 0 else -1) * j * j * b + (1 if k > 0 else -1) * k * k * b
    return E(f"Write $\\sqrt{{{i*i*b}x}} {t(j)} {t(k)}$ with a single root, where $x > 0$. Simplify fully.",
             f"${c}\\sqrt{{{b}x}}$", [(f"$\\sqrt{{{rs}x}}$", "add-roots", "Roots are not added by adding the numbers under them. Simplify each root first."),
                                      (f"${abs(i)+abs(j)+abs(k)}\\sqrt{{{b}x}}$", "sign", "One of the roots is subtracted."),
                                      (f"${c}x\\sqrt{{{b}}}$", "partial", "$x$ is not a perfect square, so it stays under the root.")],
             f"$\\sqrt{{{i*i*b}x}} = {i}\\sqrt{{{b}x}}$, $\\sqrt{{{j*j*b}x}} = {abs(j)}\\sqrt{{{b}x}}$ and $\\sqrt{{{k*k*b}x}} = {abs(k)}\\sqrt{{{b}x}}$. Now count them: ${i} {sgn(j)} {abs(j)} {sgn(k)} {abs(k)} = {c}$.",
             f"Every number here is a perfect square times ${b}$.",
             [f"Eq(simplify(sqrt({i*i*b}) {sgn(j)} sqrt({j*j*b}) {sgn(k)} sqrt({k*k*b}) - {c}*sqrt({b})), 0)"])


@B.kind("reverse", 2, [(12, 3, 2), (40, 10, 2), (126, 14, 3)])
def _(p, v, o):
    return E(f"$n$ is a positive whole number, and $\\sqrt{{{p}}} \\cdot \\sqrt{{n}}$ is also a whole number. What is the smallest possible value of $n$?",
             n(v), [(n(p), "not-smallest", f"$n = {p}$ works, but a smaller number works too."),
                    (n(o * o), "partial", f"${o*o}$ is the square part of ${p}$. Its root is already a whole number. Look at the other factor."),
                    (n(o), "halfway", f"${o}$ comes out of $\\sqrt{{{p}}}$. Look at the number that stays under the root.")],
             f"${p} = {o*o} \\cdot {v}$, so $\\sqrt{{{p}}} = {o}\\sqrt{{{v}}}$. The number ${v}$ has no square factor, so $n$ must contain ${v}$. With $n = {v}$: ${o}\\sqrt{{{v}}} \\cdot \\sqrt{{{v}}} = {o*v}$.",
             f"Simplify $\\sqrt{{{p}}}$ and look at what stays under the root.",
             [f"Eq(sqrt({p})*sqrt({v}), {o*v})"] + [f"Ne(floor(sqrt({p*k}))**2, {p*k})" for k in range(1, v)])


@B.kind("figure", 3, [(8, 11, 3), (8, 7, 3), (9, 5, 2)])
def _(a, p, q):
    k = a // (p - q)
    assert k * (p - q) == a
    r = lambda c, s: f"{'' if c == 1 else c}\\sqrt{{{p}}} {s} {'' if c == 1 else c}\\sqrt{{{q}}}"
    return E(f"The rectangle has an area of ${a}$ square meters. Find its length in meters, without a root in a denominator. (The picture is not to scale.)",
             f"${r(k, '+')}$", [(f"${r(k, '-')}$", "sign", "Multiply by the sum of the roots, not by the difference, to clear the denominator."),
                                (f"${r(a, '+')}$", "partial", f"The denominator becomes ${p} - {q} = {p-q}$. It still has to be divided out."),
                                (n(k), "partial", f"The width is $\\sqrt{{{p}}} - \\sqrt{{{q}}}$. It is not ${p} - {q} = {p-q}$, because the roots cannot be left out.")],
             f"The length is $\\frac{{{a}}}{{\\sqrt{{{p}}} - \\sqrt{{{q}}}}}$. Multiply top and bottom by $\\sqrt{{{p}}} + \\sqrt{{{q}}}$. The bottom becomes ${p} - {q} = {p-q}$, and ${a} \\div {p-q} = {k}$. So the length is ${r(k, '+')}$.",
             "Divide the area by the width, then use $(a - b)(a + b) = a^2 - b^2$.",
             [f"Eq(expand((sqrt({p}) - sqrt({q}))*({k}*sqrt({p}) + {k}*sqrt({q}))), {a})"],
             fig=rect(8, 2.6, bottom="length = ?", left=f"√{p} − √{q}"))


@B.kind("multi-step", 3, [(2, 3, 4), (3, 2, 5), (2, 5, 3)])
def _(a, m, r):
    p = Q(a * m, r)
    return E(f"For positive $x$, $y$ and $z$, ${R('x', a)} = y^{m}$ and $y = {R('z', r)}$. If $x = z^p$, what is the value of $p$? Give a fraction.",
             n(p), [(n(Q(m, a * r)), "exponent-rule", f"To undo the root of $x$, raise both sides to the power ${a}$. The exponent gets larger, not smaller."),
                    (n(Q(m, r)), "halfway", f"That is the exponent for ${R('x', a)}$, not for $x$."),
                    (n(a * m * r), "root-power", f"$y = {R('z', r)}$ means $y = z^{{1/{r}}}$, so ${r}$ goes in the denominator.")],
             f"Raise the first equation to the power ${a}$: $x = y^{{{a*m}}}$. Since $y = z^{{1/{r}}}$, $x = z^{{{a*m}/{r}}}$. So $p = {rat(p)}$.",
             "Write $x$ as a power of $y$ first. Then replace $y$.", [f"Eq({a}*{m}*Rational(1,{r}), {p})", f"Eq(root(2**{p*r}, {a}), 2**{m})"])


@B.kind("modelling", 3, [("The skin area of a kind of animal is modeled by $S = km^{2/3}$, where $m$ is its mass and $k$ is a constant.", "One of these animals has $8$ times the mass of another. How many times as large is its skin area?", 8, 2, 3),
                         ("The energy an animal uses in a day is modeled by $E = cm^{3/4}$, where $m$ is its mass and $c$ is a constant.", "One animal has $16$ times the mass of another. How many times as much energy does it use?", 16, 3, 4),
                         ("The time a planet needs to go round its star is modeled by $T = kd^{3/2}$, where $d$ is its distance from the star and $k$ is a constant.", "One planet is $4$ times as far from the star as another. How many times as long does it need?", 4, 3, 2)])
def _(s, q, r, a, b):
    o = round(r ** (1 / b))
    return E(f"{s} {q}", n(o**a), [(n(Q(r * a, b)), "exponent-rule", f"An exponent of $\\frac{{{a}}}{{{b}}}$ is a power, not a multiplication by $\\frac{{{a}}}{{{b}}}$."),
                                  (n(r), "partial", f"The factor ${r}$ is also raised to the power $\\frac{{{a}}}{{{b}}}$."),
                                  (n(o), "partial", f"That is only the root. The power ${a}$ is still to do.")],
             f"The new value has the extra factor ${r}^{{{a}/{b}}}$. This is $({R(r, b)})^{a} = {o}^{a} = {o**a}$. The constant does not matter, because it cancels.",
             f"The number ${r}$ is inside the power. What is ${r}^{{{a}/{b}}}$?", [f"Eq({r}**Rational({a},{b}), {o**a})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, "Expanding and matching coefficients",
         "Expand, collect like terms, and compare coefficients.",
         "Multiply polynomials and use the coefficients of the product.",
         "Every term meets every term. Two equal polynomials have equal coefficients.")


@C.kind("direct", 1, [(2, 3, -4, -1), (3, -2, 5, 3), (4, 1, -2, -5)])
def _(a, b, c, d):
    P1, P2 = mul([a, b], [1, c]), mul([1, d], [1, d])
    r = add(P1, P2, -1)
    return E(f"Expand and simplify $({lin(a, b)})({lin(1, c)}) - ({lin(1, d)})^2$.",
             f"${po(r)}$", [(f"${po([a-1, P1[1]+P2[1], P1[2]+P2[2]])}$", "minus-one-term"),
                            (f"${po([a-1, P1[1], P1[2]-P2[2]])}$", "middle-term", f"$({lin(1, d)})^2$ also has a middle term, ${po([2*d, 0])}$."),
                            (f"${po(add(P1, P2))}$", "sign", "The square was added instead of subtracted.")],
             f"The product is ${po(P1)}$ and the square is ${po(P2)}$. Subtract every term: ${po(P1)} - ({po(P2)}) = {po(r)}$.",
             "Expand both parts, and keep the square in brackets when you subtract it.",
             [eq(f"{ps([a, b])}*{ps([1, c])} - {ps([1, d])}**2", ps(r))])


@C.kind("figure", 2, [(8, 5, (1, 0), (1, 0)), (9, 4, (1, 0), (0, 3)), (10, 6, (1, 2), (0, 4))])
def _(p, q, u, v):
    big_, small = mul([1, p], [1, q]), mul(u, v)
    r = add(big_, small, -1)
    x = 3
    W_, H_ = x + p, x + q
    w, h = u[0] * x + u[1], v[0] * x + v[1]
    x0, y0 = (W_ - w) / 2, (H_ - h) / 2
    pts = {"a": (0, 0), "b": (W_, 0), "c": (W_, H_), "d": (0, H_), "e": (x0, y0), "f": (x0 + w, y0), "g": (x0 + w, y0 + h), "h": (x0, y0 + h)}
    nm = lambda t: po(list(t))
    t = lambda s: s.replace("-", "−")
    fig = geo_fig(pts, [polygon("a", "b", "c", "d", fill=True), polygon("e", "f", "g", "h", fill="paper"), seg("a", "b", t(nm((1, p)))), seg("d", "a", t(nm((1, q)))), seg("e", "f", nm(u)), seg("h", "e", nm(v))], height=190)
    return E("The picture shows a rectangular garden with a rectangular pond inside it. All lengths are in meters. Write the area of the garden without the pond as a simplified expression in $x$.",
             f"${po(r)}$", [(f"${po(big_)}$", "partial", "That is the whole rectangle. The pond must be taken away."),
                            (f"${po(add(big_, small))}$", "sign", "The area of the pond was added instead of subtracted."),
                            (f"${po(add([1, 0, p*q], small, -1))}$", "middle-term")],
             f"The whole rectangle is $({nm((1, p))})({nm((1, q))}) = {po(big_)}$. The pond is ${po(small)}$. The difference is ${po(r)}$.",
             "Subtract the area of the inner rectangle from the area of the outer one.",
             [eq(f"{ps([1, p])}*{ps([1, q])} - {ps(u)}*{ps(v)}", ps(r))], fig=fig)


@C.kind("reverse", 2, [(4, 3, 2, -5), (3, -4, 5, 6), (-2, 5, 3, 4)])
def _(a, p, m, b):
    c = a * b + p * m
    rhs = f"{a*m}x^2 + cx {sg(p*b)}"
    return E(f"For all values of $x$, $(ax {sg(p)})({m}x + b) = {rhs}$, where $a$, $b$ and $c$ are constants. What is the value of $c$?",
             n(c), [(n(a + b), "middle-term", "That is $a + b$. The coefficient of $x$ comes from the two middle products."),
                    (n(a * b), "partial", f"That is only one of the two middle products. The other is ${par(p)} \\cdot {m}$."),
                    (n(a * b - p * m), "sign", f"The product ${par(p)} \\cdot {m}$ was counted with the wrong sign.")],
             f"Compare $x^2$: ${m}a = {a*m}$, so $a = {a}$. Compare the constants: ${par(p)} \\cdot b = {p*b}$, so $b = {b}$. The coefficient of $x$ is $c = ab + {par(p)} \\cdot {m} = {a*b} {sg(p*m)} = {c}$.",
             "Match the $x^2$ terms and the constant terms first.",
             [eq(f"({a}*x + ({p}))*({m}*x + ({b}))", f"{a*m}*x**2 + ({c})*x + ({p*b})")])


@C.kind("figure", 2, [(2, 3, -4, 5), (3, -2, 1, -4), (4, -1, -2, 3)])
def _(a, b, c, d):
    T = lambda k, e: f"${po([k] + [0]*e)}$"
    r = mul([a, b], [1, c, d])
    t = table(["$\\cdot$", "$x^2$", "?", "?"], [["?", T(a, 3), T(a * c, 2), T(a * d, 1)], ["?", T(b, 2), "?", "?"]])
    seen = [a, a * c + b, a * d, 0]
    return E(f"The table was used to multiply two polynomials. Each ? is a missing entry.{t}Write the product of the two polynomials in standard form.",
             f"${po(r)}$", [(f"${po(seen)}$", "partial", "That adds only the entries that are shown. The two missing products in the last row count too."),
                            (f"${po([a, a*c+b, a*d, b*d])}$", "partial", "One of the missing products is an $x$ term. It was left out."),
                            (f"${po([a, a*c+b, a*d-b*c, b*d])}$", "sign", f"The missing $x$ entry is ${po([b*c, 0])}$. It was added with the wrong sign.")],
             f"The first column gives the row headings ${po([a, 0])}$ and ${b}$. The first row then gives the column headings ${po([c, 0])}$ and ${d}$. The missing products are ${po([b*c, 0])}$ and ${b*d}$. Adding all six products gives ${po(r)}$.",
             "Use the column under $x^2$ to find what stands at the start of each row.",
             [eq(f"({a}*x + ({b}))*(x**2 + ({c})*x + ({d}))", ps(r))])


@C.kind("reverse", 3, [(4, 8), (-3, 12), (2, -10)])
def _(p, q):
    k = -q // p
    return E(f"When $({lin(1, p)})(x^2 + kx {sg(q)})$ is expanded and simplified, there is no $x$ term. What is the value of the constant $k$?",
             n(k), [(n(-k), "sign"), (n(-p), "wrong-term", "This value removes the $x^2$ term. The question is about the $x$ term."),
                    (n(-q), "partial", f"The $x$ term is ${q}x$ and also ${par(p)} \\cdot kx$. The factor ${p}$ was left out.")],
             f"The $x$ terms are $x \\cdot ({q}) = {q}x$ and ${par(p)} \\cdot kx$. Their sum must be zero: ${q} {'+' if p > 0 else '-'} {abs(p)}k = 0$, so $k = {k}$.",
             "Find only the two products that give an $x$ term.",
             [f"Eq(expand((x + ({p}))*(x**2 + ({k})*x + ({q}))).coeff(x, 1), 0)"])


@C.kind("figure", 3, [(20, 14), (30, 16), (24, 18)])
def _(L, W_):
    r = [4, -2 * (L + W_), L * W_, 0]
    c = 3
    pts = {"a": (0, 0), "b": (L, 0), "c": (L, W_), "d": (0, W_)}
    O = [polygon("a", "b", "c", "d"), seg("a", "b", f"{L} cm"), seg("b", "c", f"{W_} cm")]
    for i, (x, y, dx, dy) in enumerate([(0, 0, 1, 1), (L, 0, -1, 1), (L, W_, -1, -1), (0, W_, 1, -1)]):
        pts |= {f"p{i}": (x + dx * c, y), f"q{i}": (x + dx * c, y + dy * c), f"r{i}": (x, y + dy * c), f"s{i}": (x, y)}
        O += [polygon(f"s{i}", f"p{i}", f"q{i}", f"r{i}", fill=True)]
    O.append(seg("r3", "s3", "x"))
    return E("Squares with side $x$ cm are cut from the corners of the metal sheet in the picture. The sides are then folded up to make an open box. Write the volume of the box, in cubic centimeters, as a polynomial in standard form.",
             f"${po(r)}$", [(f"${po([1, -(L+W_), L*W_, 0])}$", "partial", "A square is cut from both ends of each side, so each side loses $2x$."),
                            (f"${po(r[:3])}$", "partial", "That is the area of the base. Multiply it by the height $x$."),
                            (f"${po([4, 0, L*W_, 0])}$", "middle-term")],
             f"The base is ${L} - 2x$ by ${W_} - 2x$ and the height is $x$. The base has area $({L} - 2x)({W_} - 2x) = {po(r[:3])}$. Multiply by $x$: ${po(r)}$.",
             "How long is each side of the base after two squares are cut from it?",
             [eq(f"x*({L} - 2*x)*({W_} - 2*x)", ps(r))], fig=geo_fig(pts, O, height=190))


# ---------------------------------------------------------------- D
D = Part("D", 2, "Factoring and using structure",
         "Look for a common factor, a pattern or a repeated block before you calculate.",
         "Factor and use the sum, difference and square patterns.",
         "$a^2 - b^2 = (a - b)(a + b)$ and $a^2 + 2ab + b^2 = (a + b)^2$.")


@D.kind("direct", 1, [([2, 0, -50, 0], "2x(x - 5)(x + 5)", [("2x(x - 5)^2", "$(x - 5)^2$ has a middle term. $x^2 - 25$ is a difference of squares."), ("2(x - 5)(x + 5)", "The common factor $x$ was lost."), ("2x(x - 25)(x + 25)", "The square root of $25$ belongs in the brackets, not $25$.")], "2x", "x^2 - 25"),
                      ([3, 12, 12, 0], "3x(x + 2)^2", [("3x(x - 2)^2", "The middle term is positive, so the sign in the brackets is plus."), ("3x(x + 2)(x - 2)", "That product has no middle term."), ("3(x + 2)^2", "The common factor $x$ was lost.")], "3x", "x^2 + 4x + 4"),
                      ([5, -15, -50, 0], "5x(x - 5)(x + 2)", [("5x(x + 5)(x - 2)", "The two numbers must add up to $-3$, not to $3$."), ("5(x - 5)(x + 2)", "The common factor $x$ was lost."), ("5x(x - 10)(x + 1)", "The numbers $-10$ and $1$ add up to $-9$, not to $-3$.")], "5x", "x^2 - 3x - 10")])
def _(cs, a, w, g, q):
    s = lambda t: t.replace("^", "**").replace("x(", "x*(").replace(")(", ")*(").replace("2x", "2*x").replace("3x", "3*x").replace("5x", "5*x").replace("2(", "2*(").replace("3(", "3*(").replace("5(", "5*(")
    return E(f"Factor ${po(cs)}$ completely.", f"${a}$", [(f"${t}$", "factor-pattern", y) for t, y in w],
             f"First take out ${g}$: ${po(cs)} = {g}({q})$. Then factor the part in brackets: ${a}$.",
             "Take out the largest common factor first.", [eq(s(a), ps(cs))])


@D.kind("reverse", 2, [(2, 5, 3, -4), (3, -2, 2, 7), (5, 3, 2, -3)])
def _(m, p, u, v):
    k = m * v + p * u
    return E(f"One factor of ${m*u}x^2 + kx {sg(p*v)}$ is ${lin(m, p)}$, where $k$ is a constant. What is the value of $k$?",
             n(k), [(n(-k), "sign"), (n(p * u - m * v), "sign", "One of the two middle products has the wrong sign."),
                    (n(p + v), "scale", "The coefficients of $x$ in the factors also count in the middle products.")],
             f"The other factor starts with ${m*u}x^2 \\div {m}x = {u}x$ and ends with ${p*v} \\div {par(p)} = {v}$. So it is ${lin(u, v)}$. The middle products are ${m*v}x$ and ${p*u}x$, so $k = {k}$.",
             "Find the other factor from the first term and the last term.",
             [eq(f"({m}*x + ({p}))*({u}*x + ({v}))", f"{m*u}*x**2 + ({k})*x + ({p*v})")])


@D.kind("multi-step", 3, [(2, 3, 7), (-4, -2, 5), (3, 4, -6)])
def _(h, r, s):
    b, c = -(r + s), r * s
    X = lin(1, h)
    z = sorted([r - h, s - h])
    f = lambda p, q: f"$({xm(p)})({xm(q)})$"
    return E(f"Write $({X})^2 {'-' if b < 0 else '+'} {abs(b)}({X}) {sg(c)}$ as a product of two factors. Simplify each factor.",
             f(*z), [(f(r, s), "partial", f"Those are the factors for $u = {X}$. Put ${X}$ back in place of $u$."),
                     (f(r + h, s + h), "sign", f"When ${X}$ goes back in, the number ${h}$ keeps its sign."),
                     (f(-r - h, -s - h), "sign", "Both signs in the factors of the quadratic were changed.")],
             f"Let $u = {X}$. Then $u^2 {sg(b)}u {sg(c)} = (u {sg(-r)})(u {sg(-s)})$. Put ${X}$ back: $({X} {sg(-r)})({X} {sg(-s)}) = ({xm(r-h)})({xm(s-h)})$.",
             f"Treat ${X}$ as one letter.",
             [eq(f"(x+({h}))**2 + ({b})*(x+({h})) + ({c})", f"(x-({z[0]}))*(x-({z[1]}))")])


@D.kind("multi-step", 2, [(-1, 5, 6), (-1, 4, -3), (1, 9, 14)])
def _(s, d, p):
    v = d * d - 2 * s * p
    op = "+" if s > 0 else "-"
    return E(f"If $x {op} y = {d}$ and $xy = {p}$, what is the value of $x^2 + y^2$?",
             n(v), [(n(d * d), "middle-term", f"$(x {op} y)^2$ also contains the term ${'' if s > 0 else '-'}2xy$."),
                    (n(d * d + 2 * s * p), "sign", "The term $2xy$ was moved with the wrong sign."),
                    (n(d * d - s * p), "partial", "The middle term of the square is $2xy$, not $xy$.")],
             f"Square the first equation: $x^2 {op} 2xy + y^2 = {d*d}$. So $x^2 + y^2 = {d*d} {'-' if s > 0 else '+'} 2 \\cdot {par(p)} = {v}$.",
             f"Square $x {op} y$ and look for $x^2 + y^2$ in the result.",
             [f"Eq({d}**2 - 2*({s})*({p}), {v})", f"Eq(simplify((({d} + sqrt({d*d - 4*s*p}))/2)**2 + (2*({p})/({d} + sqrt({d*d - 4*s*p})))**2 - {v}), 0)"])


@D.kind("open", 3, [24, 36, -20])
def _(c):
    prs = [(i, abs(c) // i) for i in range(1, abs(c) + 1) if c % i == 0 and i * i <= abs(c)]
    k, dv = len(prs), sum(1 for i in range(1, abs(c) + 1) if c % i == 0)
    bs = [q + p if c > 0 else q - p for p, q in prs]
    assert all(b > 0 for b in bs) and len(set(bs)) == k
    ls = ", ".join(f"${b}$" for b in bs)
    return E(f"The expression $x^2 + bx {sg(c)}$ can be factored as $(x + m)(x + n)$ with integers $m$ and $n$. How many positive values of $b$ are possible?",
             n(k), [(n(dv), "counted-twice", "Changing the order of $m$ and $n$ does not give a new value of $b$."),
                    (n(k - 1), "partial", "One pair of numbers was missed. Start the list of pairs with $1$."),
                    (n(2 * dv), "counted-twice", "Negative values of $b$ do not count, and the order of $m$ and $n$ does not matter.")],
             f"We need $mn = {c}$ and $b = m + n > 0$. " + ("Both numbers are positive. The" if c > 0 else "The larger number is positive and the other is negative. The") + f" pairs give $b$ = {ls}. That is ${k}$ values.",
             f"List the pairs of numbers whose product is ${c}$.", [f"Eq(sqrt({b}**2 - 4*({c})), {abs(q-p) if c > 0 else q+p})" for b, (p, q) in zip(bs, prs)] + ([f"Eq((divisor_count({c}) + {1 if round(c**.5)**2 == c else 0})/2, {k})"] if c > 0 else [f"Eq(divisor_count({-c})/2, {k})"]))


@D.kind("figure", 3, [(10, 3), (8, 3), (13, 7)])
def _(a, b):
    ar, d = a * a - b * b, a - b
    pts = {"a": (0, 0), "b": (a, 0), "c": (a, a - b), "d": (a - b, a - b), "e": (a - b, a), "f": (0, a), "g": (a, a)}
    O = [polygon("a", "b", "c", "d", "e", "f", fill=True), seg("a", "b", "a"), seg("f", "a", "a"), seg("e", "g", "b", dashed=True), seg("g", "c", "b", dashed=True)]
    return E(f"A square with side $b$ is cut from a corner of a square with side $a$. The shaded shape has an area of ${ar}$ square centimeters, and $a - b = {d}$. What is the perimeter of the shaded shape, in centimeters?",
             n(4 * a), [(n(a + b), "halfway", "That is $a + b$. Use it to find $a$."),
                        (n(4 * a - 2 * b), "partial", "The two new sides of length $b$ replace the two pieces that were cut away. Nothing is lost."),
                        (n(4 * d), "partial", "That is the perimeter of a square with side $a - b$.")],
             f"The area is $a^2 - b^2 = (a - b)(a + b)$, so $a + b = {ar} \\div {d} = {a+b}$. With $a - b = {d}$ this gives $a = {a}$. The cut does not change the perimeter, so it is $4a = {4*a}$.",
             "Write the shaded area as a difference of two squares and factor it.",
             [f"Eq({ar}/{d}, {a+b})", f"Eq(4*(Rational({ar},{d}) + {d})/2, {4*a})"], fig=geo_fig(pts, O, height=180))


# ---------------------------------------------------------------- E
Ep = Part("E", 2, "Simplifying fractions with letters",
          "Factor the top and the bottom first. Then cancel common factors.",
          "Simplify rational expressions and say where they are undefined.",
          "Only a common factor of the whole top and the whole bottom cancels.")


@Ep.kind("direct", 2, [(2, 3, 5, -5), (3, -2, -4, 2), (5, 1, 2, -3)])
def _(m, p, r, s):
    top, bot = mul([m, p], [1, -r]), mul([1, -r], [1, -s])
    return E(f"Simplify ${F(po(top), po(bot))}$, where the denominator is not zero.",
             f"${F(lin(m, p), xm(s))}$", [(f"${F(lin(m, -p), xm(-s))}$", "sign", "The signs in the remaining factors are the wrong way round."),
                                          (n(Q(m + p, -s)), "cancel-terms", f"The $x$ in ${F(lin(m, p), xm(s))}$ is part of a sum, so it does not cancel."),
                                          (f"${F(lin(m, p), xm(r))}$", "cancel-factor", "The wrong factor was cancelled in the denominator.")],
             f"Factor both parts: ${F(f'({lin(m, p)})({xm(r)})', f'({xm(r)})({xm(s)})')}$. The common factor ${xm(r)}$ cancels.",
             "Factor the denominator first. One of its factors is also a factor of the top.",
             [eq(f"{ps(top)}/{ps(bot)}", f"({m}*x+({p}))/(x-({s}))")])


@Ep.kind("recall", 2, [(3, -2, -5), (-4, 1, 2), (2, -6, 7)])
def _(a, b, c):
    top, bot = mul([1, -a], [1, -b]), mul([1, -a], [1, -c])
    return E(f"The fraction ${F(po(top), po(bot))}$ is simplified. At one value of $x$ the original fraction is undefined, but the simplified fraction has a value. What is this value of $x$?",
             n(a), [(n(c), "still-undefined", f"At $x = {c}$ the simplified fraction is undefined too."),
                    (n(b), "zero-top", f"At $x = {b}$ only the top is zero. The original fraction equals $0$ there."),
                    (n(-a), "sign", f"The factor ${xm(a)}$ is zero at $x = {a}$.")],
             f"The fraction is ${F(f'{br(a)}{br(b)}', f'{br(a)}{br(c)}')}$, which simplifies to ${F(xm(b), xm(c))}$. The cancelled factor ${xm(a)}$ is zero at $x = {a}$. There the original has zero in the denominator, but the simplified fraction does not.",
             "Which factor disappears when you simplify? Where is it zero?",
             [f"Eq({ps(bot)}.subs(x, {a}), 0)", f"Ne(({a}) - ({c}), 0)", f"Eq({ps(top)}.subs(x, {a}), 0)"])


@Ep.kind("figure", 3, [(2, 1), (-3, 4), (1, -4)])
def _(h, m):
    a, b = m - h, -m * h
    ab = lambda p, q: f"$a = {p}$ and $b = {q}$"
    lo, hi = max(-6, -6 - m), min(6, 6 - m)
    return E(f"The graph of $y = \\frac{{x^2 + ax + b}}{{{xm(h)}}}$ is the line in the picture with one point missing. Find the constants $a$ and $b$.",
             ab(a, b), [(ab(m + h, m * h), "sign", f"The denominator ${xm(h)}$ is one of the factors, so its sign must be kept."),
                        (ab(a, -b), "sign", f"The constant $b$ is the product of ${m}$ and ${-h}$."),
                        (ab(m, h), "halfway", "These are numbers read from the graph. The top is the product of two factors.")],
             f"The line is $y = {lin(1, m)}$ and the missing point is at $x = {h}$. So the top is $({lin(1, m)})({xm(h)}) = {po([1, a, b])}$. This gives $a = {a}$ and $b = {b}$.",
             "Find the equation of the line. The top is that expression times the denominator.",
             [eq(f"(x + ({m}))*(x - ({h}))", ps([1, a, b]))], fig=plane(paths=[[(lo, lo + m), (hi, hi + m)]], open=[(h, h + m)]))


@Ep.kind("multi-step", 3, [(2, 3, 4, -7), (-3, 2, 1, 5), (-1, 4, -3, 6)])
def _(p, u, v, r):
    top = add(mul([1, p], [u, v]), [r])
    d = lin(1, p)
    f = lambda v_, r_: f"${lin(u, v_)} {'-' if r_ < 0 else '+'} {F(abs(r_), d)}$"
    return E(f"Write ${F(po(top), d)}$ in the form $Ax + B + \\frac{{C}}{{{d}}}$, where $A$, $B$ and $C$ are numbers.",
             f(v, r), [(f(v, -r), "sign", "The remainder has the wrong sign. Multiply back to check."),
                       (f(top[1], top[2]), "partial", f"Only the first term was divided. Every step has to subtract a multiple of ${d}$."),
                       (f(top[1] + u * p, r), "sign", f"${u}x \\cdot {par(p)}$ has to be subtracted from the $x$ term, not added.")],
             f"Take out ${u}x$: ${po(top)} - {u}x({d}) = {po([top[1]-u*p, top[2]])}$. Take out ${v}$: ${po([v, top[2]])} - ({v})({d}) = {r}$. So the result is {f(v, r)}.",
             f"Divide ${po(top)}$ by ${d}$ and keep the remainder over ${d}$.",
             [eq(f"{ps(top)}/(x+({p}))", f"{u}*x + ({v}) + ({r})/(x+({p}))")])


@Ep.kind("find-the-mistake", 2, [([1, -4, 0], [1, 0, -16], F("-4x", "-16"), F("x", "4"), "x(x - 4)", "(x - 4)(x + 4)", 4, "x - 4"),
                                 ([1, 5, 0], [1, 0, -25], F("5x", "-25"), "-" + F("x", "5"), "x(x + 5)", "(x - 5)(x + 5)", -5, "x + 5"),
                                 ([1, 3, 0], [1, 5, 6], F("3x", "5x + 6"), F("3", "11"), "x(x + 3)", "(x + 2)(x + 3)", 2, "x + 3")])
def _(t, b, l1, l2, ft, fb, s, com):
    a = F("x", lin(1, s))
    tb = table(["Step", "Omar's work"], [["1", f"$\\frac{{{po(t)}}}{{{po(b)}}}$"], ["2", f"${l1}$"], ["3", f"${l2}$"]])
    return E(f"Omar tries to simplify a fraction.{tb}His result is wrong. What is the correct simplified fraction?",
             f"${a}$", [(f"${l2}$", "cancel-terms", "That is Omar's result. He crossed out terms that are not factors."),
                        (f"${F('x', com)}$", "sign", "The wrong factor stayed in the denominator."),
                        (f"${F('1', lin(1, s))}$", "partial", "The factor $x$ on top does not cancel. It must stay.")],
             f"Omar crossed out $x^2$, but $x^2$ is a term, not a factor. Factor first: ${F(ft, fb)}$. The common factor ${com}$ cancels, which leaves ${a}$.",
             "What are the factors of the top and of the bottom?", [eq(f"{ps(t)}/{ps(b)}", f"x/(x+({s}))")])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, "Adding and splitting fractions",
          "Use a common denominator. Only the tops are added.",
          "Combine fractions with letters into one, and take one fraction apart.",
          "$\\frac{a}{p} + \\frac{b}{q} = \\frac{aq + bp}{pq}$")


@Fp.kind("direct", 2, [(4, 1, 2, -3), (5, -2, 3, 1), (6, 2, 5, 4)])
def _(a, p, b, q):
    den = f"({xm(p)})({xm(q)})"
    c = -a * q + b * p
    return E(f"Write ${F(a, xm(p))} - {F(b, xm(q))}$ as a single fraction in simplest form. Leave the denominator in factored form.",
             f"${F(lin(a-b, c), den)}$", [(f"${F(lin(a-b, -a*q - b*p), den)}$", "minus-one-term", f"In $-{b}({xm(p)})$ the minus sign changes both terms."),
                                          (n(Q(a - b, q - p)), "add-denominators"),
                                          (f"${F(a-b, den)}$", "partial", "Each top must be multiplied by the factor that its denominator was missing.")],
             f"The common denominator is ${den}$. The top is ${a}({xm(q)}) - {b}({xm(p)}) = {lin(a, -a*q)} {sg(-b)}x {sg(b*p)} = {lin(a-b, c)}$.",
             "Multiply each top by the denominator of the other fraction.",
             [eq(f"{a}/(x-({p})) - {b}/(x-({q}))", f"({a-b}*x+({c}))/((x-({p}))*(x-({q})))")])


@Fp.kind("multi-step", 3, [(1, 3), (1, -4), (3, 5)])
def _(c, a):
    k = 2 * a * c
    q = f"x^2 - {a*a}"
    return E(f"Simplify ${F(c, xm(a))} {'-' if k > 0 else '+'} {F(abs(k), q)}$ to a single fraction in lowest terms.",
             f"${F(c, xm(-a))}$", [(f"${F(c, xm(a))}$", "sign", "The factor that cancels is the other one."),
                                   (f"${F(c - k, q)}$", "partial", f"The first top must be multiplied by ${xm(-a)}$ before the tops are combined."),
                                   (f"${F(lin(c, c*a + k), q)}$", "sign", "The second top was combined with the wrong sign.")],
             f"${q} = ({xm(a)})({xm(-a)})$, so multiply the first fraction by ${xm(-a)}$. The top is ${'' if c == 1 else c}({xm(-a)}) {sg(-k)} = {lin(c, c*a-k)}{f' = {c}({xm(a)})' if c != 1 else ''}$. The factor ${xm(a)}$ cancels.",
             f"One denominator is a factor of the other. Factor ${q}$.",
             [eq(f"{c}/(x-({a})) - ({k})/(x**2-{a*a})", f"{c}/(x+({a}))")])


@Fp.kind("reverse", 3, [(2, -3, 3, 4), (1, -4, 2, 5), (-1, 3, 6, -2)])
def _(p, q, A_, B_):
    top = lin(A_ + B_, -A_ * q - B_ * p)
    f = lambda a, b: f"$A = {a}$ and $B = {b}$"
    return E(f"For all $x$ where the fractions are defined, ${F(top, f'({xm(p)})({xm(q)})')} = {F('A', xm(p))} + {F('B', xm(q))}$. Find the constants $A$ and $B$.",
             f(A_, B_), [(f(A_, -B_), "sign", "Check the sum $A + B$ against the coefficient of $x$ on top."),
                         (f(A_ + B_, -A_ * q - B_ * p), "partial", "These are the numbers in the top. The sum of the two fractions must give that top."),
                         (f(-A_, B_), "sign", "Check the sum $A + B$ against the coefficient of $x$ on top.")],
             f"Multiply by the denominator: ${top} = A({xm(q)}) + B({xm(p)})$. At $x = {p}$: ${(A_+B_)*p - A_*q - B_*p} = {p-q}A$, so $A = {A_}$. At $x = {q}$: ${(A_+B_)*q - A_*q - B_*p} = {q-p}B$, so $B = {B_}$.",
             f"Clear the fractions. Then put in $x = {p}$, which removes $B$.",
             [eq(f"({A_})/(x-({p})) + ({B_})/(x-({q}))", f"({A_+B_}*x + ({-A_*q-B_*p}))/((x-({p}))*(x-({q})))")])


@Fp.kind("modelling", 3, [("One pump fills a pool in $x$ hours. A second pump needs $3$ hours more.", "How many hours do they need together?", 3, "pool"),
                          ("A new printer finishes a print job in $x$ hours. An old printer needs $5$ hours more for the same job.", "How many hours do they need for the job together?", 5, "job"),
                          ("Tara paints a fence in $x$ hours. Ben needs $1$ hour more for the same fence.", "How many hours do they need together?", 1, "fence")])
def _(s, q, d, w):
    a = F(f"x(x + {d})", f"2x + {d}")
    return E(f"{s} {q} Write the answer as a single fraction in terms of $x$.",
             f"${a}$", [(f"${F(f'2x + {d}', f'x(x + {d})')}$", "halfway", f"That is the part of the {w} done in one hour. The time is the reciprocal."),
                        (f"$2x + {d}$", "added-times", "Adding the times makes the job slower. Together they must be faster than either one alone."),
                        (f"${F(f'2x + {d}', 2)}$", "added-times", "The average of the two times is longer than the time of the faster one alone.")],
             f"In one hour they do $\\frac{{1}}{{x}} + \\frac{{1}}{{x + {d}}} = \\frac{{2x + {d}}}{{x(x + {d})}}$ of the {w}. The time for the whole {w} is the reciprocal: ${a}$ hours.",
             "First find what part of the work is done in one hour.", [eq(f"1/(1/x + 1/(x+{d}))", f"x*(x+{d})/(2*x+{d})")])


@Fp.kind("multi-step", 3, [(2, 5, 1), (3, 4, -1), (6, Q(1, 4), 1)])
def _(m, k, s):
    v = m * k
    kab = "\\frac{ab}{4}" if k == Q(1, 4) else f"{k}ab"
    l = f"a + b = {kab}" if s > 0 else f"b - a = {kab}"
    op = "+" if s > 0 else "-"
    return E(f"Nonzero numbers $a$ and $b$ satisfy ${l}$. What is the value of $\\frac{{{m}}}{{a}} {op} \\frac{{{m}}}{{b}}$?",
             n(v), [(n(Q(m) / k), "reciprocal", f"The combined fraction has $ab$ in the denominator, so ${rat(k)}$ multiplies. It does not divide."),
                    (n(k), "scale", f"That is $\\frac{{1}}{{a}} {op} \\frac{{1}}{{b}}$. The tops are ${m}$."),
                    (n(m + k), "scale", f"The factor ${m}$ multiplies the result. It is not added.")],
             f"$\\frac{{{m}}}{{a}} {op} \\frac{{{m}}}{{b}} = \\frac{{{m}({'a + b' if s > 0 else 'b - a'})}}{{ab}}$. Replace ${'a + b' if s > 0 else 'b - a'}$ by ${kab}$. Then $ab$ cancels and ${m} \\cdot {rat(k)} = {rat(v)}$ remains.",
             "Combine the two fractions first. You do not need $a$ and $b$ themselves.",
             [eq(f"({m}*(({k})*a*b))/(a*b)", v), eq(f"({m}/a + ({s})*{m}/b)*a*b", f"{m}*(b + ({s})*a)")])


# ---------------------------------------------------------------- G
G = Part("G", 3, "A form for a purpose",
         "Rewrite the expression so that it answers the question.",
         "Choose the form that shows a value, a rate, a factor or a condition.",
         "Ask what the question needs: a square, a factor, a power or a sum.")


@G.kind("direct", 2, [(2, 3, 5), (3, -2, -7), (-1, 4, 9)])
def _(a, h, k):
    cs = [a, -2 * a * h, a * h * h + k]
    f = lambda h_, k_: f"${'' if a == 1 else '-' if a == -1 else a}({xm(h_)})^2 {sg(k_)}$"
    return E(f"Write ${po(cs)}$ in the form $a(x - h)^2 + k$.",
             f(h, k), [(f(h, cs[2] - h * h), "scale", f"The number added inside the brackets is multiplied by ${a}$ as well."),
                       (f(-h, k), "sign", f"After ${a}$ is taken out, the sign inside the brackets follows the sign of the $x$ term."),
                       (f(2 * h, k), "middle-term", f"Half of the $x$ coefficient goes into the brackets, after ${a}$ is taken out.")],
             f"Take ${a}$ out of the first two terms: ${'-' if a == -1 else a}({po([1, -2*h, 0])}) {sg(cs[2])}$. Since ${po([1, -2*h, 0])} = ({xm(h)})^2 - {h*h}$, the constant is ${cs[2]} - ({a})({h*h}) = {k}$.",
             f"Take ${a}$ out of the $x$ terms first.", [eq(f"({a})*(x-({h}))**2 + ({k})", ps(cs))])


@G.kind("explain", 3, [("x^2 - 6x + 9", "3 - x", "x - 3", 3, "\\le", "(x-3)**2", "3-x"), ("x^2 + 10x + 25", "x + 5", "x + 5", -5, "\\ge", "(x+5)**2", "x+5"), ("4x^2 - 4x + 1", "1 - 2x", "2x - 1", Q(1, 2), "\\le", "(2*x-1)**2", "1-2*x")])
def _(q, r, base, v, s, sq, sr):
    op = {"\\le": "\\ge", "\\ge": "\\le"}
    I = lambda s_, v_: f"$x {s_} {rat(v_)}$"
    lo, hi = Q(v) - 2, Q(v) + 2
    good, bad = (lo, hi) if s == "\\le" else (hi, lo)
    return E(f"For what values of $x$ is $\\sqrt{{{q}}} = {r}$? Write an inequality.",
             I(s, v), [(I(op[s], v), "sign", f"Test a number: a root is never negative, so ${r}$ cannot be negative."),
                       (I({"\\le": "<", "\\ge": ">"}[s], v), "partial", f"At $x = {rat(v)}$ both sides are $0$, so this value belongs to the answer."),
                       (I(s, -Q(v)), "sign", f"The expression ${r}$ is zero at $x = {rat(v)}$.")],
             f"${q} = ({base})^2$, and the root of a square is never negative: $\\sqrt{{({base})^2}} = |{base}|$. This equals ${r}$ exactly when ${r} \\ge 0$, so ${I(s, v)[1:-1]}$.",
             "Write the part under the root as a square. What sign can a root have?",
             [f"Eq(sqrt(({sq}).subs(x, {good})), ({sr}).subs(x, {good}))", f"Ne(sqrt(({sq}).subs(x, {bad})), ({sr}).subs(x, {bad}))", f"Eq(({sr}).subs(x, {v}), 0)"])


@G.kind("modelling", 3, [("even numbers", 2, 12), ("odd numbers", 2, 15), ("multiples of $3$", 3, 9)])
def _(w, d, m):
    D_ = (m + d)**2 - m * m
    return E(f"Two consecutive positive {w} have squares that differ by ${D_}$. What is the smaller number?",
             n(m), [(n(m + d), "halfway", "That is the larger number."),
                    (n(Q(D_, 2 * d)), "partial", f"The difference is ${2*d}n + {d*d}$. The ${d*d}$ was left out."),
                    (n(Q(D_, d)), "halfway", f"That is the sum of the two numbers. The difference of the squares is the sum times ${d}$.")],
             f"Let the numbers be $n$ and $n + {d}$. Then $(n + {d})^2 - n^2 = {2*d}n + {d*d}$. From ${2*d}n + {d*d} = {D_}$ we get $n = {m}$.",
             f"Call the numbers $n$ and $n + {d}$ and expand the difference of the squares.", [f"Eq(({m}+{d})**2 - {m}**2, {D_})", eq(f"(n+{d})**2 - n**2", f"{2*d}*n + {d*d}")])


@G.kind("modelling", 3, [("An investment is worth $500(1.44)^t$ dollars after $t$ years.", "every half year", 2, Q(144, 100), Q(12, 10)),
                         ("A lake has $800(1.331)^t$ fish of one kind after $t$ years.", "every four months", 3, Q(1331, 1000), Q(11, 10)),
                         ("A machine is worth $9000(0.64)^t$ dollars after $t$ years.", "every half year", 2, Q(64, 100), Q(8, 10))])
def _(s, per, k, yr, b):
    up = b > 1
    pc = lambda v: f"${dec(v)}\\%$"
    p, py = abs(b - 1) * 100, abs(yr - 1) * 100
    return E(f"{s} By what percent does this amount {'increase' if up else 'decrease'} {per}?",
             pc(p), [(pc(py), "period", "That is the change in a full year."),
                     (pc(Q(round(py / k * 10), 10)), "period", "Repeated percent changes multiply. The yearly percent cannot simply be divided."),
                     (pc(b * 100), "factor-percent", f"The factor is ${dec(b)}$. The change is the distance of this factor from $1$.")],
             f"There are ${k}$ such periods in a year. ${dec(yr)} = {dec(b)}^{k}$, so $({dec(yr)})^t = ({dec(b)})^{{{k}t}}$. In each period the amount is multiplied by ${dec(b)}$, which is {'an increase' if up else 'a decrease'} of {pc(p)}.",
             f"Find the number $b$ for which $b^{k} = {dec(yr)}$.", [f"Eq(Rational({b.p},{b.q})**{k}, Rational({yr.p},{yr.q}))", f"Eq(Abs(root(Rational({yr.p},{yr.q}), {k}) - 1)*100, {p})"])


@G.kind("explain", 3, [(5, 1, 24, "n + 1", 4), (7, 3, 40, "n + 1", 4), (3, 1, 8, "2n + 1", 2)])
def _(a, b, v, rest, c):
    s = a + b
    first = (2 + a)**2 - (2 - b)**2
    return E(f"What is the largest whole number that divides $(2n + {a})^2 - (2n - {b})^2$ for every positive whole number $n$?",
             n(v), [(n(s), "partial", f"${s}$ is one factor, but the other factor $4n + {a-b}$ also has a common factor."),
                    (n(first), "one-example", "That is the value for $n = 1$. It does not divide the values for all other $n$."),
                    (n(2), "partial", "The value is always even, but a larger number also divides it every time.")],
             f"Use the difference of squares. The factors are $(2n + {a}) - (2n - {b}) = {s}$ and $(2n + {a}) + (2n - {b}) = 4n + {a-b}$. The product is ${s}(4n + {a-b}) = {v}({rest})$. The numbers ${rest}$ have no common factor greater than $1$ for all $n$, so the answer is ${v}$.",
             "Factor the expression as a difference of two squares.",
             [eq(f"(2*n+{a})**2 - (2*n-{b})**2", f"{v}*({rest.replace('2n', '2*n')})"), f"Eq(gcd({first}, {(4+a)**2 - (4-b)**2}), {v})"])


@G.kind("figure", 2, [(2, 5, 3, -4), (3, 1, 2, 5), (5, -2, 2, 7)])
def _(m, p, u, v):
    ar = mul([m, p], [u, v])
    per = [2 * (m + u), 2 * (p + v)]
    tx = lambda t: t.replace("-", "−")
    return E(f"The rectangle in the picture has an area of ${po(ar)}$. Write its perimeter as a simplified expression in $x$.",
             f"${po(per)}$", [(f"${lin(u, v)}$", "halfway", "That is the other side of the rectangle."),
                              (f"${lin(m+u, p+v)}$", "halfway", "That is the sum of two sides. A rectangle has four."),
                              (f"${po([2*(m+u), 2*(p-v)])}$", "sign", "The constant in the other side has the wrong sign.")],
             f"Factor the area: ${po(ar)} = ({lin(m, p)})({lin(u, v)})$. So the other side is ${lin(u, v)}$. The perimeter is $2({lin(m, p)} {'+' if u > 0 else '-'} {lin(u, v)}) = {po(per)}$.",
             "Divide the area by the side that is given.", [eq(f"2*({m}*x+({p}) + {ps(ar)}/({m}*x+({p})))", ps(per))],
             fig=rect(7, 3.4, left=tx(lin(m, p)), bottom="?"))


# ---------------------------------------------------------------- Challenge
H = Part("Challenge", 3, "Challenge",
         "Look for structure first. Every problem here has a short way.",
         "Use several ideas of this unit in one problem.",
         "Give a repeated part its own letter.")


@H.kind("multi-step", 5, [(1, 3), (-1, 2), (1, 4)])
def _(s, d):
    sq = d * d - 2 * s
    v = sq * sq - 2
    op = "+" if s > 0 else "-"
    return E(f"If $x {op} \\frac{{1}}{{x}} = {d}$, what is the value of $x^4 + \\frac{{1}}{{x^4}}$?",
             n(v), [(n(d**4), "middle-term", f"$(x {op} \\frac{{1}}{{x}})^4$ has other terms too."),
                    (n(sq), "halfway", "That is $x^2 + \\frac{1}{x^2}$. Square once more."),
                    (n(sq * sq), "middle-term", "The second square also has a middle term, $2$.")],
             f"Square: $x^2 {op} 2 + \\frac{{1}}{{x^2}} = {d*d}$, so $x^2 + \\frac{{1}}{{x^2}} = {sq}$. Square again: $x^4 + 2 + \\frac{{1}}{{x^4}} = {sq*sq}$, so the value is ${v}$.",
             "What is the middle term when you square the left side?",
             [f"Eq(simplify((({d} + sqrt({d*d - 4*s}))/2)**4 + (2/({d} + sqrt({d*d - 4*s})))**4 - {v}), 0)"])


@H.kind("multi-step", 5, [(3, 5, 1), (5, -3, 2), (6, 3, 2)])
def _(s, m, p):
    q = p * (s - p)
    v = m * (m + q)
    return E(f"If ${po([1, -s, 0])} = {m}$, what is the value of $x(x - {p})(x - {s-p})(x - {s})$?",
             n(v), [(n(m * m), "partial", f"The two middle factors give ${po([1, -s, q])}$, not ${po([1, -s, 0])}$."),
                    (n(m + q), "halfway", "That is the product of the two middle factors only."),
                    (n(m * q), "partial", f"The product of the middle factors is ${m} + {q}$, not ${q}$.")],
             f"Pair the factors: $x(x - {s}) = {po([1, -s, 0])} = {m}$ and $(x - {p})(x - {s-p}) = {po([1, -s, q])} = {m} + {q} = {m+q}$. The product is ${par(m)} \\cdot {m+q} = {v}$.",
             f"Multiply the first factor by the last one.",
             [eq(f"x*(x-{p})*(x-{s-p})*(x-{s})", f"(x**2-{s}*x)*(x**2-{s}*x+{q})"), f"Eq(({m})*({m}+{q}), {v})"])


@H.kind("multi-step", 5, [(2, 3), (3, 4), (1, 5)])
def _(d, t):
    L = d * t
    fac = lambda i: "x" if i == 0 else f"(x + {i*d})"
    terms = " + ".join(F(1, fac(i) + fac(i + 1)) for i in range(t))
    a = lambda c: f"${F(c, f'x(x + {L})')}$"
    return E(f"Write the sum as a single fraction in lowest terms.\n\n$${terms}$$\n\n",
             a(t), [(a(1), "scale", "The number on top is too small. Check with $x = 1$."),
                    (a(L) if d > 1 else a(t - 1), "scale", f"The number on top is too {'large' if d > 1 else 'small'}. Check with $x = 1$."),
                    (f"${F(t, ''.join(fac(i) for i in range(t + 1)))}$", "partial", "Each top must be multiplied by the factors that its denominator is missing.")],
             f"Each term splits: $\\frac{{1}}{{x(x + {d})}} = " + (f"\\frac{{1}}{{{d}}}\\left(\\frac{{1}}{{x}} - \\frac{{1}}{{x + {d}}}\\right)" if d > 1 else "\\frac{1}{x} - \\frac{1}{x + 1}") + f"$, and so on. In the sum the middle parts cancel. This leaves $" + (f"\\frac{{1}}{{{d}}}\\left(\\frac{{1}}{{x}} - \\frac{{1}}{{x + {L}}}\\right)" if d > 1 else f"\\frac{{1}}{{x}} - \\frac{{1}}{{x + {L}}}") + f" = {F(t, f'x(x + {L})')}$.",
             "Combine the first two fractions and simplify. Then add the next one.",
             [eq(" + ".join(f"1/((x+{i*d})*(x+{(i+1)*d}))" for i in range(t)), f"{t}/(x*(x+{L}))")])


@H.kind("reverse", 4, [(2, -3, -2), (1, -4, 5), (-2, 3, 5)])
def _(p, q, r):
    cs = mul([1, -p], [1, -q], [1, -r])
    a, b, c = cs[1:]
    two = mul([1, -p], [1, -q])
    f = lambda u, v: f"$a = {u}$ and $b = {v}$"
    return E(f"Both ${xm(p)}$ and ${xm(q)}$ are factors of $x^3 + ax^2 + bx {sg(c)}$. Find the constants $a$ and $b$.",
             f(a, b), [(f(-a, b), "sign", "The sum of the numbers in the three factors gives $a$ with its own sign."),
                       (f(two[1], two[2]), "halfway", "These come from the product of only two factors. The third factor is missing."),
                       (f(a, -b), "sign", "Check the $x$ term by expanding.")],
             f"The two factors multiply to ${po(two)}$. The constant is ${c}$, so the third factor is ${xm(r)}$, because ${par(two[2])} \\cdot {par(-r)} = {c}$. Expand $({po(two)})({xm(r)}) = {po(cs)}$.",
             f"The constant ${c}$ tells you the third factor.",
             [eq(f"(x-({p}))*(x-({q}))*(x-({r}))", ps(cs)), f"Eq(({p})**3 + ({a})*({p})**2 + ({b})*({p}) + ({c}), 0)", f"Eq(({q})**3 + ({a})*({q})**2 + ({b})*({q}) + ({c}), 0)"])


@H.kind("reverse", 5, [(3, 5), (2, 7), (4, 3)])
def _(a, b):
    s = a * a + b
    return E(f"$\\sqrt{{{s} + {2*a}\\sqrt{{{b}}}}} = a + \\sqrt{{b}}$, where $a$ and $b$ are positive whole numbers. What is the value of $a + b$?",
             n(a + b), [(n(s), "halfway", "That is $a^2 + b$. Compare the parts with a root as well."),
                        (n(a * b), "halfway", "That is the product $ab$, not the sum."),
                        (n(2 * a + b), "scale", f"The number ${2*a}$ is $2a$, not $a$."), (n(b), "partial", "That is $b$ alone.")],
             f"Square both sides: ${s} + {2*a}\\sqrt{{{b}}} = a^2 + b + 2a\\sqrt{{b}}$. So $a^2 + b = {s}$ and $2a\\sqrt{{b}} = {2*a}\\sqrt{{{b}}}$. The whole numbers $a = {a}$ and $b = {b}$ fit both, so $a + b = {a+b}$.",
             "Square both sides and compare the parts with and without a root.",
             [f"Eq(expand(({a} + sqrt({b}))**2), {s} + {2*a}*sqrt({b}))"])


PARTS = [A, B, C, D, Ep, Fp, G, H]
