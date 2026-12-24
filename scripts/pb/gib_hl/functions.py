# -*- coding: utf-8 -*-
"""IB Mathematics AA HL · Functions, additional higher level content (English only).

Skill: use factors, remainders and the coefficients of a polynomial, analyse
rational functions with two vertical asymptotes or an oblique one, use
symmetry and restricted domains to invert functions, and solve inequalities
and modulus problems with algebra and with graphs.
What goes wrong: the wrong number put into the remainder theorem, the sign of
the product of roots, an oblique asymptote read term by term, the wrong branch
of an inverse, an inequality multiplied by an expression of unknown sign, a
pole included in a solution, an extra root of a modulus equation kept.
Can do it: work back from asymptotes, roots, a solution set or a graph of
|f| or 1/f to unknown constants, and find the values of a parameter for which
a condition holds.
"""
import sympy as sp

from bank_kit import WHY, E, Part, Q, S, curve, dec, plane, pt, rat, sg, table

ENGLISH = True
UNIT, PREFIX = "functions", "ibhl-fn"
TITLE = "Functions (AHL)"
BLURB = "Factors, remainders and the sums and products of roots, rational functions with oblique asymptotes, odd, even and self-inverse functions, restricted inverses, polynomial and rational inequalities, modulus equations, and the graphs of |f(x)|, f(|x|), 1/f(x) and [f(x)]²."
MASTERY = {
    "skill": "Analyse polynomial, rational, inverse and modulus functions with algebra and with graphs, and find the constants or parameters that make a condition true.",
    "mistakes": [
        "Using $P(-a)$ for the remainder on division by $(x - a)$.",
        "Losing the factor $(-1)^n$ in the product of the roots.",
        "Reading an oblique asymptote from the coefficients without dividing.",
        "Keeping the wrong branch of the square root in an inverse function.",
        "Multiplying an inequality by an expression that may be negative.",
        "Including a value of $x$ for which the denominator is zero.",
        "Keeping a root of a modulus equation that makes the other side negative.",
    ],
    "canDo": "Go from asymptotes, roots, a solution set or a graph of $|f|$ or $\\frac{1}{f}$ back to the function, and find every value of a parameter that satisfies a given condition.",
}
WHY.update({
    "sign": "A sign was lost in the working.",
    "opposite-value": "The number to substitute is the one that makes the divisor zero. Here its sign is wrong.",
    "forgot-a": "The leading coefficient was left out.",
    "one-lost": "There are more solutions than this. Some were lost.",
    "outside": "This is the opposite part of the number line. Test one value of $x$ from it.",
    "ends": "Check each end value: does it satisfy the condition itself?",
    "pole-in": "The denominator is zero at one of these end values, so that value cannot be a solution.",
    "multiplied": "Both sides were multiplied by an expression that is negative for some $x$. The inequality sign must turn round there.",
    "extra-root": "One of these values makes the side without the modulus negative, so it does not satisfy the equation.",
    "one-case": "Only one of the two cases of the modulus was used.",
    "wrong-branch": "This is the other branch of the square root. Its values lie outside the domain of $f$.",
    "arith": "There is a slip in the working. Check each step again.",
    "swapped": "The two values are in the wrong places.",
    "halfway": "This number comes from the middle of the working. It does not answer the question.",
    "example": "Test the statement with a few different functions.",
})
x = sp.Symbol("x")


# --- helpers ---------------------------------------------------------------
def poly(cs, v="x"):
    """Highest power first: [2, 0, -1] -> 2x^2 - 1."""
    out, d = "", len(cs) - 1
    for i, c in enumerate(cs):
        c, p = Q(c), d - i
        if c == 0:
            continue
        t = "" if p == 0 else v if p == 1 else f"{v}^{p}"
        a = abs(c)
        body = rat(a) if not t else t if a == 1 else rat(a) + t
        out += ("-" if c < 0 else "") + body if not out else f" {'-' if c < 0 else '+'} {body}"
    return out or "0"


def pv(cs, u):
    r = Q(0)
    for c in cs:
        r = r * Q(u) + Q(c)
    return r


def ps(cs, v="x"):
    """The same polynomial as a sympy string."""
    d = len(cs) - 1
    return "(" + "+".join(f"({S(c)})*{v}**{d - i}" for i, c in enumerate(cs)) + ")"


def mul(a, b):
    r = [Q(0)] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, w in enumerate(b):
            r[i + j] += Q(u) * Q(w)
    return r


def roots_poly(a, rs):
    p = [Q(a)]
    for r in rs:
        p = mul(p, [1, -Q(r)])
    return p


def m(v):
    return f"${rat(v)}$"


def fac(r, v="x"):
    return f"({v} {sg(-Q(r))})" if r else v


def tx(e):
    return f"${e}$"


INF = "oo"


def iv(*ps_, v="x"):
    """Pieces ('[', a, b, ')') or a single number, with None for infinity, as inequalities joined by 'or'."""
    out = []
    for p in ps_:
        if not isinstance(p, tuple):
            out.append(f"${v} = {rat(p)}$")
            continue
        l, a, b, r = p
        L_, R_ = "\\le" if l == "[" else "<", "\\le" if r == "]" else "<"
        if a is None:
            out.append(f"${v} {R_} {rat(b)}$")
        elif b is None:
            out.append(f"${v} {'\\ge' if l == '[' else '>'} {rat(a)}$")
        else:
            out.append(f"${rat(a)} {L_} {v} {R_} {rat(b)}$")
    return " or ".join(out)


def ivs(*ps_):
    """The same set for sympy."""
    out = []
    for p in ps_:
        if not isinstance(p, tuple):
            out.append(f"FiniteSet({S(p)})")
            continue
        l, a, b, r = p
        out.append(f"Interval({'-oo' if a is None else S(a)},{'oo' if b is None else S(b)},{l == '('},{r == ')'})")
    return out[0] if len(out) == 1 else f"Union({','.join(out)})"


def solves(cond, *ps_):
    """cond (in x) holds exactly on these pieces."""
    return f"Eq(solveset({cond}, x, S.Reals), {ivs(*ps_)})"


def eqs(*vs, v="x"):
    return " or ".join(f"${v} = {t if isinstance(t, str) else rat(t)}$" for t in vs)


def gr(f=None, X=(-6, 6), Y=(-6, 6), n=400, **kw):
    fs = f if isinstance(f, (list, tuple)) else [f] if f else []
    num = lambda v: v if isinstance(v, str) else int(v) if Q(v).q == 1 else float(v)
    if "points" in kw:
        kw["points"] = [tuple(num(v) for v in p) for p in kw["points"]]
    paths = [p for g in fs for p in curve(g, X, Y, n)] + list(kw.pop("paths", []))
    return plane(x=X, y=Y, paths=paths, **kw)


def dash(*xs):
    return [dict(x=float(a), dashed=True) for a in xs]


def rf(num, den):
    """num/den as a function that has no value at a pole."""
    def f(t):
        d = float(pv(den, 0)) if len(den) == 1 else sum(float(c) * t ** (len(den) - 1 - i) for i, c in enumerate(den))
        if abs(d) < 1e-9:
            return None
        return sum(float(c) * t ** (len(num) - 1 - i) for i, c in enumerate(num)) / d
    return f


def pf(cs):
    return rf(cs, [1])


def fr(a, b):
    return f"\\frac{{{a}}}{{{b}}}"


# ---------------------------------------------------------------- A
A = Part("A", 1, "Remainders and factors", "Put into the polynomial the value that makes the divisor zero.",
         "Use the remainder and factor theorems to find remainders, factors and unknown coefficients.",
         "The remainder on division by $(x - a)$ is $P(a)$. On division by $(px - q)$ it is $P\\left(\\frac{q}{p}\\right)$. A remainder of zero means a factor.")


@A.kind("direct", 1, [([4, 0, -3, 5], 2, -1), ([9, 3, -2, 1], 3, 1), ([2, 1, -4, 3], 2, 3)])
def _(P, p, q):
    r = Q(-q, p)
    v = pv(P, r)
    return E(f"Find the remainder when $P(x) = {poly(P)}$ is divided by $({poly([p, q])})$.", m(v),
             [(m(pv(P, -r)), "opposite-value"), (m(pv(P, -q)), "arith", f"The divisor is zero when ${poly([p, q])} = 0$. Do not forget to divide by ${p}$."), (m(P[-1]), "halfway", "That is $P(0)$, the constant term."), (m(p * v), "arith", "The remainder is the value of $P$ itself. It is not multiplied by the coefficient in the divisor.")],
             f"${poly([p, q])} = 0$ when $x = {rat(r)}$. By the remainder theorem the remainder is $P\\left({rat(r)}\\right) = {rat(v)}$.",
             "For which $x$ is the divisor equal to zero?", [f"Eq(rem({ps(P)}, {p}*x+({q}), x), {S(v)})"])


@A.kind("figure", 1, [(Q(1, 2), (-2, 1, 4), 5), (-1, (-1, 1, 2), -3), (Q(1, 3), (-3, -1, 3), -6)])
def _(a, rs, h):
    P = roots_poly(a, rs)
    v, c = pv(P, h), P[-1]
    un = pv(P, h) / a
    return E(f"The graph of the cubic polynomial $y = P(x)$ is shown. It meets both axes only at points with integer coordinates. Find the remainder when $P(x)$ is divided by ${fac(h)}$.", m(v),
             [(m(un) if a != -1 else m(-v), "forgot-a", "Use the point on the $y$-axis to find the leading coefficient, with its sign."), (m(pv(P, -h)), "opposite-value"), (m(c), "halfway", "That is $P(0)$, the remainder on division by $x$."), (m(a * (h + rs[0]) * (h + rs[1]) * (h + rs[2])), "sign", "A zero $r$ gives the factor $(x - r)$, not $(x + r)$.")],
             f"The zeros give $P(x) = a{fac(rs[0])}{fac(rs[1])}{fac(rs[2])}$. From $P(0) = {rat(c)}$ we get $a = {rat(a)}$. The remainder is $P({h}) = {rat(v)}$.",
             "Write $P(x)$ in factorised form first. The point on the $y$-axis gives the leading coefficient.",
             [f"Eq(({S(c)})/(({-rs[0]})*({-rs[1]})*({-rs[2]}))*({h}-({rs[0]}))*({h}-({rs[1]}))*({h}-({rs[2]})), {S(v)})"],
             fig=gr(pf(P), points=[*[(r, 0) for r in rs], (0, float(c))]))


@A.kind("conceptual", 2, [((1, 2), (4, -1), 1, 2), ((-3, 1), (-2, 5), 1, -3), ((Q(-1, 2), 1), (6, 5), 2, Q(-1, 2))])
def _(rs, R_, p, h):
    D_ = [c * p for c in roots_poly(1, rs)]
    v = pv(R_, h)
    div = [p, -p * h]
    return E(f"When a polynomial $P(x)$ is divided by ${poly(D_)}$, the remainder is ${poly(R_)}$. Find the remainder when $P(x)$ is divided by $({poly(div)})$.", m(v),
             [(tx(poly(R_)), "halfway", "Division by a linear expression leaves a number, not an expression in $x$."), (m(pv(R_, -h)), "opposite-value"), (m(0), "arith", f"$({poly(div)})$ is a factor of ${poly(D_)}$, but it is not a factor of $P(x)$."), (m(R_[1]), "halfway", "That is the remainder expression at $x = 0$.")],
             f"$P(x) = ({poly(D_)})Q(x) + {poly(R_)}$, and ${poly(D_)}$ is zero at $x = {rat(h)}$. So $P\\left({rat(h)}\\right) = {rat(v)}$, and this is the remainder.",
             f"Write $P(x)$ as divisor times quotient plus remainder. Then substitute the $x$ that makes ${poly(div)}$ zero.",
             [f"Eq({ps(D_)}.subs(x, {S(h)}), 0)", f"Eq({ps(R_)}.subs(x, {S(h)}), {S(v)})"])


@A.kind("figure", 2, [((2, 1), 1, 4, {-1: 2, 1: -3, 3: 5}), ((3, -2), -1, 1, {-5: 6, -1: 4, 1: -2}), ((-2, 5), -2, 10, {1: -4, -2: 3, 9: 6})])
def _(inner, h, c, T):
    u = inner[0] * h + inner[1]
    v = h * T[u] + c
    xs = sorted(T)
    inn = poly(inner) if inner[0] > 0 else f"{inner[1]} - {-inner[0]}x"
    others = [k for k in T if k not in (u, h)]
    return E(f"The table gives some values of a polynomial $P(x)$. The polynomial $Q$ is defined by $Q(x) = xP({inn}) + {c}$. Find the remainder when $Q(x)$ is divided by ${fac(h)}$.{table(['$x$', *[m(k) for k in xs]], [['$P(x)$', *[m(T[k]) for k in xs]]])}", m(v),
             [(m(h * T[h] + c), "arith", f"$P$ must be taken at ${inn}$ with $x = {h}$, not at ${h}$."), (m(T[u]), "halfway", f"That is $P({u})$. The rest of the rule for $Q$ is still needed."), (m(h * T[others[0]] + c), "arith", f"The wrong column of the table was used. Work out ${inn}$ for $x = {h}$."), (m(c), "halfway", "That is only the number added at the end.")],
             f"The remainder is $Q({h}) = {h} \\cdot P({u}) + {c} = {h} \\cdot ({T[u]}) + {c} = {rat(v)}$.",
             f"The remainder is $Q({h})$. Which value of $P$ does it need?", [f"Eq(({inner[0]}*x+({inner[1]})).subs(x, {h}), {u})", f"Eq({h}*({T[u]})+{c}, {v})"])


@A.kind("reverse", 2, [((-1, 2, 3), 3), ((-2, 1, 4), 5), ((-3, 1, 2), -4)])
def _(ks, r):
    P = roots_poly(1, ks)
    P[-1] += r
    return E(f"When $P(x) = {poly(P)}$ is divided by $(x - k)$, the remainder is ${r}$. Find all possible values of $k$.", eqs(*ks, v="k"),
             [(eqs(*sorted(-k for k in ks), v="k"), "opposite-value", "The divisor $(x - k)$ is zero at $x = k$, not at $x = -k$."), (eqs(*[k for k in ks if k > 0], v="k"), "one-lost", "A negative value of $k$ is possible too."), (eqs([k for k in ks if k > 0][0], v="k"), "one-lost", "This value works, but the equation for $k$ is a cubic with three real roots.")],
             f"$P(k) = {r}$ gives ${poly(roots_poly(1, ks), 'k')} = 0$. This is ${''.join(fac(k, 'k') for k in ks)} = 0$, so $k = {ks[0]}$, $k = {ks[1]}$ or $k = {ks[2]}$.",
             "Write an equation for $k$ with the remainder theorem, and look for an integer root.", [f"Eq(solveset({ps(P)}-({r}), x), FiniteSet({','.join(map(str, ks))}))"])


@A.kind("multi-step", 2, [(4, 2, -3), (9, 1, 5), (-2, 3, -4)])
def _(k, p, q):
    P = mul([1, 0, -k], [p, q])
    a, b = P[1], P[2]
    ab = lambda u, w: f"$a = {rat(u)},\\ b = {rat(w)}$"
    return E(f"$(x^2 {sg(-k)})$ is a factor of $P(x) = {poly([p, 0, 0, 0]).strip()} + ax^2 + bx {sg(P[3])}$. Find the values of $a$ and $b$.", ab(a, b),
             [(ab(a, -b), "sign"), (ab(-a, b), "sign"), (ab(b, a), "swapped"), (ab(a, -k), "forgot-a")],
             f"The other factor is linear. To give ${poly([p, 0, 0, 0])}$ and ${rat(P[3])}$ it must be $({poly([p, q])})$. Then $(x^2 {sg(-k)})({poly([p, q])}) = {poly(P)}$, so $a = {rat(a)}$ and $b = {rat(b)}$.",
             "The other factor is linear. Find it from the first and the last terms.", [f"Eq(rem({p}*x**3+({a})*x**2+({b})*x+({P[3]}), x**2-({k}), x), 0)"])


@A.kind("find-the-mistake", 2, [("Omar", 2, -1, [3, 2, -3]), ("Ines", 3, 2, [2, -1, 4]), ("Petra", 4, -3, [1, -2, 5])])
def _(who, p, q, K):
    P = mul([p, q], K)
    big_ = [p * c for c in K]
    k = lambda c: f"$Q(x) = {poly(c)}$"
    r = Q(-q, p)
    return E(f"{who} divides $P(x) = {poly(P)}$ by ${fac(r)[1:-1].join(['\\left(', '\\right)'])}$ and correctly gets the quotient ${poly(big_)}$ and remainder $0$. {who} then writes $P(x) = ({poly([p, q])})({poly(big_)})$, which is wrong. Find the quadratic polynomial $Q(x)$ for which $P(x) = ({poly([p, q])})Q(x)$.", k(K),
             [(k(big_), "unchanged", f"With this quotient the leading term would be ${p * p * K[0]}x^3$. Compare it with $P(x)$."), (k([p * c for c in big_]), "arith", f"The quotient must be divided by ${p}$, not multiplied by it."), (k([K[0], big_[1], big_[2]]), "arith", f"Every term of the quotient must be divided by ${p}$."), (k([-c for c in K]), "sign")],
             f"${poly([p, q])} = {p}\\left(x {sg(-r)}\\right)$. The factor ${p}$ has to be taken out of the quotient, so $Q(x) = \\frac{{1}}{{{p}}}({poly(big_)}) = {poly(K)}$.",
             "Compare the leading term of the product with the leading term of $P(x)$.", [f"Eq(expand(({p}*x+({q}))*{ps(K)}-{ps(P)}), 0)", f"Eq(expand((x-({S(r)}))*{ps(big_)}-{ps(P)}), 0)"])


# ---------------------------------------------------------------- B
B = Part("B", 2, "Sums and products of roots", "Read the sum and the product of the roots from the coefficients.",
         "Use the sum and the product of the roots without solving the equation.",
         "For $a_nx^n + a_{n-1}x^{n-1} + \\ldots + a_0 = 0$ the sum of the roots is $-\\frac{a_{n-1}}{a_n}$ and the product is $(-1)^n\\frac{a_0}{a_n}$.")


@B.kind("direct", 1, [[2, -5, 7, 8], [3, 6, 0, -1, 12], [4, 0, -1, 0, 2, -20]])
def _(*P):
    P = list(P[0]) if len(P) == 1 else list(P)
    n_, a = len(P) - 1, P[0]
    s, p = Q(-P[1], a), Q((-1) ** n_ * P[-1], a)
    third = [(tx(pt(Q(1, 4), p)), "arith", "The term in $x^4$ is missing, so its coefficient is $0$.")] if s == 0 else []
    return E(f"Write down the sum and the product of all the roots, real or complex, of ${poly(P)} = 0$. Give your answer as (sum, product).", tx(pt(s, p)),
             [(tx(pt(s, -p)), "sign", f"The degree is ${n_}$. Check the factor $(-1)^{n_}$ in the product."), *third, (tx(pt(-s, p)), "sign", "The sum of the roots is $-\\frac{a_{n-1}}{a_n}$. The minus sign was lost."), (tx(pt(s * a, p * a)), "forgot-a", "Both coefficients must be divided by the leading coefficient."), (tx(pt(p, s)), "swapped")],
             f"The sum is $-\\frac{{{P[1]}}}{{{a}}} = {rat(s)}$. The degree is ${n_}$, so the product is $(-1)^{n_} \\cdot \\frac{{{P[-1]}}}{{{a}}} = {rat(p)}$.",
             "The sum uses the first two coefficients. The product uses the first and the last, and the degree.", [f"Eq(-Poly({ps(P)}, x).nth({n_ - 1})/Rational({a}), {S(s)})", f"Eq((-1)**{n_}*{ps(P)}.subs(x, 0)/{a}, {S(p)})"])


@B.kind("reverse", 2, [(1, -5, -9), (1, 4, -25), (2, -6, -32)])
def _(a, b, c):
    k, t = Q(b * c, a), Q(-b, a)
    w = -(a * (-t) ** 3 + b * t * t - c * t)
    return E(f"Two of the roots of the equation ${poly([a, b, c, 0])} + k = 0$ have a sum of zero. Find the value of the constant $k$.", m(k),
             [(m(w), "sign", f"The sum of all three roots is ${rat(t)}$, not ${rat(-t)}$."), (m(-k), "sign"), (m(t), "halfway", "That is the third root. Substitute it into the equation.")],
             f"The sum of the three roots is ${rat(t)}$, and two of them add up to $0$. So the third root is ${rat(t)}$. Substituting it: ${rat(a * t ** 3)} {sg(b * t * t)} {sg(c * t)} + k = 0$, which gives $k = {rat(k)}$.",
             "What does the sum of all three roots say about the third root?", [f"Eq({a}*({S(t)})**3+({b})*({S(t)})**2+({c})*({S(t)})+({S(k)}), 0)", f"Eq(rem({ps([a, b, c, k])}, x**2+({S(Q(c, a))}), x), 0)"])


@B.kind("multi-step", 2, [(1, -4, 2, 5), (2, 6, -5, 8), (1, 0, -8, 3)])
def _(a, b, c, d):
    s, p2 = Q(-b, a), Q(c, a)
    v = s * s - 2 * p2
    return E(f"The equation ${poly([a, b, c, d])} = 0$ has roots $\\alpha$, $\\beta$ and $\\gamma$. It is given that $(\\alpha + \\beta + \\gamma)^2 = \\alpha^2 + \\beta^2 + \\gamma^2 + 2(\\alpha\\beta + \\beta\\gamma + \\gamma\\alpha)$. Hence find the value of $\\alpha^2 + \\beta^2 + \\gamma^2$.", m(v),
             [(m(s * s), "halfway", "The square of a sum is not the sum of the squares."), (m(s * s - p2), "arith", "The products in pairs must be subtracted twice."), (m(s * s + 2 * p2), "sign", "The products in pairs must be subtracted, not added.")],
             f"Expanding $a(x - \\alpha)(x - \\beta)(x - \\gamma)$ shows that $\\alpha + \\beta + \\gamma = {rat(s)}$ and $\\alpha\\beta + \\beta\\gamma + \\gamma\\alpha = {rat(p2)}$. So the value is ${f'({s})' if s < 0 else s}^2 - 2 \\cdot ({rat(p2)}) = {rat(v)}$.",
             "Expand $(x - \\alpha)(x - \\beta)(x - \\gamma)$. Its coefficient of $x$ is the sum of the products in pairs.",
             [f"Eq(({S(s)})**2-2*({S(p2)}), {S(v)})", f"Eq(expand((x-y)*(x-z)*(x-t)).coeff(x, 1), y*z+z*t+t*y)", f"Eq(Poly({ps([a, b, c, d])}, x).nth(1)/{a}, {S(p2)})"])


@B.kind("reverse", 2, [(1, 3, 10), (1, 5, -4), (2, Q(5, 2), 7)])
def _(a, d, c):
    k2 = a * a * Q(d) ** 2 + 4 * a * c
    k = sp.sqrt(k2)
    assert k.is_Integer
    return E(f"The two roots of ${poly([a, 0, 0])} + kx {sg(c)} = 0$ differ by ${rat(d)}$. Find both possible values of the constant $k$.", eqs(-k, k, v="k"),
             [(eqs(k, v="k"), "one-lost", "The equation gives $k^2$, so $k$ can be negative too."), (eqs(-d, d, v="k"), "arith", "The coefficient $k$ is linked to the sum of the roots, not to their difference."), (eqs(-k2, k2, v="k"), "halfway", "That is the value of $k^2$. Take the square root.")],
             f"$\\alpha + \\beta = {'-k' if a == 1 else f'-{fr(chr(107), a)}'}$ and $\\alpha\\beta = {rat(Q(c, a))}$. Then $(\\alpha - \\beta)^2 = (\\alpha + \\beta)^2 - 4\\alpha\\beta$ gives ${rat(Q(d) ** 2)} = {'k^2' if a == 1 else fr('k^2', a * a)} {sg(-Q(4 * c, a))}$. So $k^2 = {k2}$ and $k = \\pm {k}$.",
             "Write $(\\alpha - \\beta)^2$ with the sum and the product of the roots.", [f"Eq((({k})**2-4*{a}*({c}))/{a}**2, ({S(d)})**2)"])


@B.kind("figure", 2, [(Q(1, 2), (-2, 2, 3), 1), (Q(-1, 2), (-3, 0, 2), -1), (Q(1, 2), (-4, -1, 2), -2)])
def _(a, rs, u):
    P = roots_poly(a, rs)
    y, s = pv(P, u), sum(rs)
    return E(f"The graph of the cubic polynomial $y = P(x)$ is shown. It crosses the $x$-axis at three points with integer coordinates. The line $y = {rat(y)}$ meets the graph at $({u},\\ {rat(y)})$ and at two other points. Find the sum of the $x$-coordinates of these two other points.", m(s - u),
             [(m(s), "halfway", f"That is the sum of all three $x$-coordinates. The point with $x = {u}$ must be taken away."), (m(s + u), "sign", f"The $x$-coordinate ${u}$ must be subtracted, not added."), (m(-s - u), "sign", "The sum of the zeros has the wrong sign."), (m(y), "halfway", "That is the $y$-coordinate of the three points.")],
             f"$P(x) = 0$ and $P(x) = {rat(y)}$ differ only in the constant term, so the sum of the roots is the same: ${' + '.join(f'({r})' if r < 0 else str(r) for r in rs)} = {s}$. The other two $x$-coordinates add up to ${s} - ({u}) = {s - u}$.",
             f"Compare the equations $P(x) = 0$ and $P(x) = {rat(y)}$. Which coefficients are different?",
             [f"Eq({ps(P)}.subs(x, {u}), {S(y)})", f"Eq(-Poly(quo({ps(P)}-({S(y)}), x-({u}), x), x).nth(1)/({S(a)}), {s - u})", f"discriminant({ps(P)}-({S(y)}), x) > 0"],
             fig=gr(pf(P), Y=(-7, 7), lines=[(0, y)], points=[(r, 0) for r in rs] + [(u, float(y))]))


@B.kind("multi-step", 3, [(5, 2), (4, -2), (-6, 3)])
def _(s, p):
    S2, P2 = s + Q(s, p), p + 2 + Q(1, p)
    lc = sp.ilcm(S2.q, P2.q)
    e = lambda u, w: f"${poly([lc, -lc * Q(u), lc * Q(w)])} = 0$"
    return E(f"The equation ${poly([1, -s, p])} = 0$ has roots $\\alpha$ and $\\beta$. Find the quadratic equation $ax^2 + bx + c = 0$ whose roots are $\\alpha + \\frac{{1}}{{\\beta}}$ and $\\beta + \\frac{{1}}{{\\alpha}}$, where $a$, $b$ and $c$ are integers with no common factor and $a > 0$.", e(S2, P2),
             [(e(-S2, P2), "sign", "The coefficient of $x$ is the sum of the new roots with the opposite sign."), (e(S2, P2 - 2), "arith", "In the product of the new roots the two middle terms add up to $2$."), (e(S2, -P2), "sign", "The constant term is the product of the new roots, with its own sign.")],
             f"$\\alpha + \\beta = {s}$ and $\\alpha\\beta = {p}$. The new sum is $\\alpha + \\beta + \\frac{{\\alpha + \\beta}}{{\\alpha\\beta}} = {rat(S2)}$. The new product is $\\alpha\\beta + 2 + \\frac{{1}}{{\\alpha\\beta}} = {rat(P2)}$. So $x^2 {sg(-S2)}x {sg(P2)} = 0$, and multiplying by ${lc}$ gives ${poly([lc, -lc * S2, lc * P2])} = 0$.",
             "Find the sum and the product of the two new roots, using only $\\alpha + \\beta$ and $\\alpha\\beta$.",
             [f"Eq(simplify(sum(solve({ps([1, -s, p])}, x)) + sum([1/solve({ps([1, -s, p])}, x)[0], 1/solve({ps([1, -s, p])}, x)[1]])), {S(S2)})", f"Eq(({p})+2+1/Rational({p}), {S(P2)})"])


@B.kind("multi-step", 2, [((2, 4, 8),), ((1, -3, 9),), ((4, 6, 9),)])
def _(rs):
    P = roots_poly(1, rs)
    g, s, k = rs[1], sum(rs), P[2]
    bad = Q(-2 * g ** 3 - s * g * g, g)
    return E(f"The three roots of $x^3 {sg(-s)}x^2 + kx {sg(P[3])} = 0$ are consecutive terms of a geometric sequence. Find the value of $k$.", m(k),
             [(m(bad), "sign", "The product of the roots of a cubic has the opposite sign to the constant term, so the middle root has a different sign."), (m(-k), "sign"), (m(g), "halfway", "That is the middle root. Substitute it into the equation."), (m(s), "halfway", "That is the sum of the roots.")],
             f"Let the roots be $\\frac{{b}}{{r}}$, $b$ and $br$. Their product is $b^3 = {rat(-P[3])}$, so $b = {g}$ is a root. Substituting: ${g ** 3} {sg(-s * g * g)} {sg(g)}k {sg(P[3])} = 0$, so $k = {rat(k)}$.",
             "What is the product of three consecutive terms of a geometric sequence, in terms of the middle one?",
             [f"Eq(({g})**3, {-P[3]})", f"Eq(solve(({ps([1, -s, 0, P[3]])}+z*x).subs(x, {g}), z)[0], {k})", f"Eq({rs[0]}*({rs[2]}), ({g})**2)"])


@B.kind("multi-step", 3, [(1, 3, (1, 2), 9), (1, -2, (3, -1), 1), (2, Q(1, 2), (2, 3), 5)])
def _(a, r, z, b):
    s = Q(b, a)
    v = s - r - 2 * z[0]
    im = lambda t: "i" if abs(t) == 1 else f"{abs(t)}i"
    zt = f"{z[0]} {'-' if z[1] < 0 else '+'} {im(z[1])}"
    zc = f"{z[0]} {'+' if z[1] < 0 else '-'} {im(z[1])}"
    P = roots_poly(a, (r, v))
    P = mul(P, [1, -2 * z[0], z[0] ** 2 + z[1] ** 2])
    assert P[1] == -b
    lead = "" if a == 1 else a
    return E(f"The equation ${lead}x^4 {sg(-b)[0]} {'' if b == 1 else abs(b)}x^3 + px^2 + qx + r = 0$, where $p$, $q$ and $r$ are real, has roots ${rat(r)}$ and ${zt}$. Find the other real root.", m(v),
             [(m(s - r - z[0]), "one-lost", f"${zc}$ is also a root, because the coefficients are real. Its real part must be subtracted too."), (m(-s - r - 2 * z[0]), "sign", "The sum of the roots has the wrong sign."), (m(v + r), "arith", f"The known real root ${rat(r)}$ was not subtracted."), (m(s), "halfway", "That is the sum of all four roots.")],
             f"The coefficients are real, so ${zc}$ is a root too. The sum of the four roots is ${rat(s)}$. The two complex roots add up to ${2 * z[0]}$, so the last root is ${rat(s)} {sg(-Q(r))} {sg(-2 * z[0])} = {rat(v)}$.",
             "The coefficients are real. What does this say about the complex roots? Then use the sum of the roots.",
             [f"Eq({ps(P)}.subs(x, {S(v)}), 0)", f"Eq(expand({ps(P)}.subs(x, {z[0]}+({z[1]})*I)), 0)", f"Eq({ps(P)}.subs(x, {S(r)}), 0)", f"Eq(Poly({ps(P)}, x).nth(3), {-b})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Rational functions and oblique asymptotes", "Factorise the denominator, and divide when the numerator has the higher degree.",
         "Find the asymptotes, the range and the unknown constants of a rational function.",
         "Zeros of the denominator that do not cancel give vertical asymptotes. A linear expression over a quadratic has the asymptote $y = 0$. For a quadratic over a linear expression, divide: the quotient is the oblique asymptote.")


@C.kind("direct", 1, [([2, 3, -4], [1, 2]), ([-3, 5, 1], [1, -1]), ([4, 4, 5], [2, -1])])
def _(N, D_):
    p = Q(N[0], D_[0])
    q = (N[1] - p * D_[1]) / D_[0]
    r = N[2] - q * D_[1]
    y = lambda *c: f"$y = {poly(c)}$"
    return E(f"Find the equation of the oblique asymptote of the graph of $y = \\frac{{{poly(N)}}}{{{poly(D_)}}}$.", y(p, q),
             [(y(p, Q(N[1], D_[0])), "arith", "This divides only the first two coefficients. The constant in the denominator also changes the quotient."), (y(p), "halfway", "Dividing only the leading terms gives the gradient. The asymptote also has a constant term."), (tx(f"x = {rat(Q(-D_[1], D_[0]))}"), "halfway", "That is the vertical asymptote."), (y(p, -q), "sign")],
             f"Dividing gives $y = {poly([p, q])} {sg(r)[0]} \\frac{{{rat(abs(r))}}}{{{poly(D_)}}}$. The fraction tends to $0$ as $x \\to \\pm\\infty$, so the asymptote is $y = {poly([p, q])}$.",
             "Divide the numerator by the denominator. The quotient is the asymptote.", [f"Eq(expand({ps([p, q])}*{ps(D_)}+({S(r)})-{ps(N)}), 0)", f"Eq(quo({ps(N)}, {ps(D_)}, x), {ps([p, q])})"])


@C.kind("figure", 1, [(4, 2, (-3, 1)), (-6, 1, (-1, 4)), (2, 2, (-4, -1))])
def _(a, z, vs):
    b, c, d = -a * z, -sum(vs), vs[0] * vs[1]
    f = lambda *t: "$b = %s,\\ c = %s,\\ d = %s$" % tuple(map(rat, t))
    return E(f"The graph of $y = \\frac{{{poly([a, 0])} + b}}{{x^2 + cx + d}}$ is shown with its two vertical asymptotes. The marked point on the $x$-axis has integer coordinates. Find the values of $b$, $c$ and $d$.", f(b, c, d),
             [(f(b, -c, d), "sign", "A vertical asymptote $x = p$ gives the factor $(x - p)$, so $c$ is minus the sum of the two values."), (f(-z, c, d), "forgot-a", f"The numerator is ${poly([a, 0])} + b$. It must be zero at $x = {z}$."), (f(-b, c, d), "sign", f"Check the numerator at $x = {z}$. It must be zero there.")],
             f"The numerator is zero at $x = {z}$, so $b = {b}$. The denominator is ${fac(vs[0])}{fac(vs[1])} = {poly([1, c, d])}$, so $c = {c}$ and $d = {d}$.",
             "The $x$-intercept comes from the numerator. The asymptotes come from the denominator.", [f"Eq({a}*({z})+({b}), 0)", f"Eq(solveset(x**2+({c})*x+({d}), x), FiniteSet({vs[0]},{vs[1]}))"],
             fig=gr(rf([a, b], [1, c, d]), verticals=dash(*vs), points=[(z, 0)]))


@C.kind("find-the-mistake", 2, [("Lena", [1, 2], 3), ("Marco", [2, -1], -2), ("Sana", [3, 1], 5)])
def _(who, L_, h):
    N = mul(L_, [1, -h])
    v = pv(L_, h)
    oz = Q(-L_[1], L_[0])
    return E(f"The function $f$ is defined by $f(x) = \\frac{{{poly(N)}}}{{{poly([1, -h])}}}$ for $x \\neq {h}$. {who} says that the graph has the vertical asymptote $x = {h}$. In fact the graph is a straight line with one point missing. Find the coordinates of the missing point.", tx(pt(h, v)),
             [(tx(pt(h, 0)), "halfway", "The numerator is zero there, but the denominator is zero too. Simplify the fraction first."), (tx(pt(oz, 0)), "halfway", "That is where the line crosses the $x$-axis. This point is on the graph."), (tx(pt(0, L_[1])), "halfway", "That is where the line crosses the $y$-axis. This point is on the graph."), (tx(pt(-h, pv(L_, -h))), "opposite-value", "Which value of $x$ makes the denominator zero?")],
             f"${poly(N)} = {fac(h)}({poly(L_)})$, so $f(x) = {poly(L_)}$ for $x \\neq {h}$. The missing point is on this line at $x = {h}$, where $y = {rat(v)}$.",
             "Factorise the numerator and simplify the fraction.", [f"Eq(simplify({ps(N)}/{ps([1, -h])}-{ps(L_)}), 0)", f"Eq({ps(L_)}.subs(x, {h}), {S(v)})"])


@C.kind("reverse", 2, [(2, 5, 3, 11), (-1, -4, 1, -6), (4, -1, 2, 6)])
def _(h, q, u, v):
    r = (v - (u + q)) * (u - h)
    a, b = q - h, -h * q + r
    f = lambda s, t: f"$a = {rat(s)},\\ b = {rat(t)}$"
    b2 = v * (u - h) - u * u - q * u
    return E(f"The graph of $y = \\frac{{x^2 + ax + b}}{{{poly([1, -h])}}}$ has the oblique asymptote $y = {poly([1, q])}$ and passes through the point $({u},\\ {v})$. Find the values of $a$ and $b$.", f(a, b),
             [(f(a, -h * q), "halfway", "This uses only the asymptote. The remainder of the division must be found from the given point."), (f(q, b2), "arith", f"The number ${q}$ in the asymptote is not the coefficient $a$. Multiply out $({poly([1, q])}){fac(h)}$."), (f(-a, b), "sign"), (f(b, a), "swapped")],
             f"$y = {poly([1, q])} + \\frac{{r}}{{{poly([1, -h])}}}$. At $x = {u}$ this is ${u + q} {'+' if u > h else '-'} {fr('r', abs(u - h)) if abs(u - h) > 1 else 'r'} = {v}$, so $r = {r}$. The numerator is $({poly([1, q])}){fac(h)} {sg(r)} = {poly([1, a, b])}$, so $a = {a}$ and $b = {b}$.",
             f"Write the function as ${poly([1, q])} + \\frac{{r}}{{{poly([1, -h])}}}$ and find $r$ first.", [f"Eq(quo({ps([1, a, b])}, {ps([1, -h])}, x), {ps([1, q])})", f"Eq({ps([1, a, b])}.subs(x, {u})/({u}-({h})), {v})"])


@C.kind("modelling", 2, [("A workshop makes $n$ lamps in a week", "lamp", "50", 5, 800, 200), ("A bakery makes $n$ cakes in a week", "cake", "50", 3, 450, 150), ("A printer makes $n$ copies of a book", "copy", "10", 12, 1000, 100)])
def _(story, one, kd, b, F_, n0):
    k = Q(1, int(kd))
    v = 2 * k * n0 + b
    assert k * n0 * n0 == F_
    kk = dec(k)
    return E(f"{story}. The total cost in dollars is $C(n) = {kk}n^2 + {b}n + {F_}$, where $n > 0$. Find the lowest possible average cost of one {one}, in dollars.", m(v),
             [(m(n0), "halfway", "That is the number made when the average cost is lowest."), (m(b), "arith", "The average cost is always greater than this number. It is only the middle coefficient."), (m(b + k * n0), "arith", f"At the lowest point there are two equal parts, ${kk}n$ and $\\frac{{{F_}}}{{n}}$. Only one of them was added."), (m(k * n0 * n0 + b * n0 + F_), "halfway", "That is the total cost, not the average cost of one.")],
             f"The average cost is $A(n) = {kk}n + {b} + \\frac{{{F_}}}{{n}}$. $A'(n) = {kk} - \\frac{{{F_}}}{{n^2}} = 0$ gives $n = {n0}$, and $A({n0}) = {rat(k * n0)} + {b} + {rat(Q(F_, n0))} = {rat(v)}$. A graphic display calculator shows the same minimum.",
             "Divide the total cost by $n$, and find the minimum of the new function.", [f"Eq(solveset(diff({S(k)}*x+{b}+{F_}/x, x), x, Interval.open(0, oo)), FiniteSet({n0}))", f"Eq(({S(k)}*x+{b}+{F_}/x).subs(x, {n0}), {v})"])


@C.kind("figure", 3, [(1, 1, 2, 1, (-4, 7), (-1, 10)), (-2, 1, 1, -1, (-8, 3), (-10, 0)), (2, -3, 2, 1, (-3, 8), (-4, 9))])
def _(h, p, q, s, X, Y):
    """y = x + p + q^2/(x - h); s = 1: the local minimum is given."""
    r = q * q
    cy = h + p
    A_, B_ = (h + s * q, cy + s * 2 * q), (h - s * q, cy - s * 2 * q)
    f = lambda t: None if abs(t - h) < 1e-9 else t + p + r / (t - h)
    assert not Y[0] <= B_[1] <= Y[1]
    k1, k2 = ("minimum", "maximum") if s == 1 else ("maximum", "minimum")
    return E(f"Part of the graph of $y = \\frac{{x^2 + ax + b}}{{x + c}}$ is shown with its two asymptotes. The point $A$ is a local {k1}. The whole graph has rotational symmetry about the point where the asymptotes meet. Find the coordinates of the local {k2}, which is outside the part shown.", tx(pt(*B_)),
             [(tx(pt(-A_[0], -A_[1])), "arith", "This rotates $A$ about the origin. The centre of symmetry is where the two asymptotes meet."), (tx(pt(h, cy)), "halfway", "That is the centre of symmetry."), (tx(pt(B_[0], A_[1])), "arith", "This reflects $A$ in the vertical asymptote. A half turn also changes the $y$-coordinate."), (tx(pt(A_[0], B_[1])), "arith", "A half turn also changes the $x$-coordinate.")],
             f"The asymptotes meet at ${pt(h, cy)}$, and $A$ is ${pt(*A_)}$. The centre is the midpoint of $A$ and the other point, so the other point is $(2 \\cdot ({h}) - ({A_[0]}),\\ 2 \\cdot ({cy}) - ({A_[1]})) = {pt(*B_)}$.",
             "The centre of symmetry is the midpoint of the two turning points.", [f"Eq(solveset(diff(x+({p})+{r}/(x-({h})), x), x), FiniteSet({A_[0]},{B_[0]}))", f"Eq((x+({p})+{r}/(x-({h}))).subs(x, {B_[0]}), {B_[1]})"],
             fig=gr(f, X, Y, verticals=dash(h), lines=[(1, p, None, True)], points=[(*A_, "A")]))


@C.kind("multi-step", 3, [(2, 3, 4), (6, 8, 1), (4, -3, 1)])
def _(p, q, s):
    lo, hi = sorted(sp.solve(p * p - 4 * x * (s * x - q), x))
    pc = ("[", lo, hi, "]")
    return E(f"Find the range of the function $f(x) = \\frac{{{poly([p, q])}}}{{x^2 + {s}}}$, $x \\in \\mathbb{{R}}$. Give your answer as an inequality in $y$.", iv(pc, v="y"),
             [(iv((None, None, lo, "]"), ("[", hi, None, None), v="y"), "outside", "These are the values that $f$ cannot take, together with the end values. The discriminant must not be negative."), (iv(("(", lo, hi, ")"), v="y"), "ends", "When the discriminant is zero there is one value of $x$, so the end values are reached."), (iv((None, None, hi, "]"), v="y"), "one-lost", "The function also has a least value.")],
             f"$y(x^2 + {s}) = {poly([p, q])}$ gives $yx^2 - {p}x + ({s if s > 1 else ''}y {sg(-q)}) = 0$. For $y \\neq 0$ there is a real $x$ when ${p}^2 - 4y({s if s > 1 else ''}y {sg(-q)}) \\ge 0$, so ${rat(lo)} \\le y \\le {rat(hi)}$. The value $y = 0$ is taken at $x = {rat(Q(-q, p))}$. A graphic display calculator shows the same least and greatest values.",
             "Write $y = f(x)$ as a quadratic equation in $x$. When does it have real solutions?", [f"Eq(solveset({p}**2-4*x*({s}*x-({q})) >= 0, x, S.Reals), {ivs(pc)})"])


@C.kind("multi-step", 3, [(-3, 4), (1, 9), (2, 1)])
def _(z, c):
    q = int(sp.sqrt(c))
    k3 = Q(-(z * z + c), z)
    ks = sorted([Q(-2 * q), Q(2 * q), k3])
    return E(f"The graph of $y = \\frac{{{poly([1, -z])}}}{{x^2 + kx + {c}}}$ has exactly one vertical asymptote. Find all three possible values of $k$.", eqs(*ks, v="k"),
             [(eqs(-2 * q, 2 * q, v="k"), "one-lost", "A factor of the denominator can also cancel with the numerator."), (eqs(k3, v="k"), "one-lost", "The denominator can also have a repeated root."), (eqs(*sorted(-k for k in ks), v="k"), "sign", "At least one of the signs is wrong. Test each value in the denominator."), (eqs(2 * q, v="k"), "one-lost")],
             f"Either the denominator has a repeated root: $k^2 - {4 * c} = 0$, so $k = \\pm {2 * q}$. Or it has two roots and one of them, $x = {z}$, cancels: ${z * z} {sg(z)[0]} {abs(z) if abs(z) > 1 else ''}k + {c} = 0$, so $k = {rat(k3)}$.",
             "There are two different ways to be left with one asymptote. One of them uses the numerator.",
             [f"Eq(solveset(x**2-4*{c}, x), FiniteSet({-2 * q},{2 * q}))", f"Eq(({z})**2+({S(k3)})*({z})+{c}, 0)", f"Ne(({S(k3)})**2, {4 * c})", f"Ne(({z})**2, {c})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Symmetry, inverses and self-inverse functions", "Test the symmetry with $-x$, and keep the branch that fits the domain.",
         "Use odd, even and self-inverse functions, and restrict a domain so that an inverse exists.",
         "Even means $f(-x) = f(x)$ and odd means $f(-x) = -f(x)$. The domain of $f^{-1}$ is the range of $f$. Self-inverse means $f(f(x)) = x$.")


@D.kind("conceptual", 1, [("x\\sin x", "", "Even", "$(-x)\\sin(-x) = (-x)(-\\sin x) = x\\sin x$, which is $f(x)$. The product of two odd functions is even.", ["Eq((-x)*sin(-x), x*sin(x))"]),
                          ("\\ln\\left(\\frac{2 + x}{2 - x}\\right)", ", $-2 < x < 2$", "Odd", "$f(-x) = \\ln\\left(\\frac{2 - x}{2 + x}\\right)$. This is the logarithm of the reciprocal, so it is $-f(x)$.", ["Eq(simplify((2-x)/(2+x)*(2+x)/(2-x)), 1)", "Eq(log((2+x)/(2-x)).subs(x, 0), 0)"]),
                          ("x^2\\cos x + x", "", "Neither", "$f(-x) = x^2\\cos x - x$. This is not equal to $f(x)$ or to $-f(x)$ for every $x$.", ["Ne((x**2*cos(x)+x).subs(x, -1), cos(1)+1)", "Ne((x**2*cos(x)+x).subs(x, -1), -cos(1)-1)"])])
def _(f, dom, a, why, ck):
    fb = {"Even": "Even needs $f(-x) = f(x)$ for every $x$ in the domain.", "Odd": "Odd needs $f(-x) = -f(x)$ for every $x$ in the domain.", "Neither": "Simplify $f(-x)$ completely. It does match $f(x)$ or $-f(x)$."}
    return E(f"The function $f$ is defined by $f(x) = {f}${dom}. State whether $f$ is odd, even or neither.", a,
             [*[(k, "parity", fb[k]) for k in ("Even", "Odd", "Neither") if k != a], ("Both odd and even", "parity", "Only the zero function is both odd and even.")],
             why, "Replace $x$ by $-x$ and simplify. Compare the result with $f(x)$ and with $-f(x)$.", ck)


@D.kind("reverse", 2, [("3 \\cdot 2^x + k \\cdot 2^{-x}", 3, 1, "2"), ("5e^x - ke^{-x}", 5, -1, "E"), ("4 \\cdot 3^x + 2k \\cdot 3^{-x}", 4, 2, "3")])
def _(f, a, c, base):
    e = Q(a, c)
    ex = [(tx(pt(a, -a)), "arith", "The coefficient of the second power is $2k$, not $k$.")] if c == 2 else []
    return E(f"The function $f(x) = {f}$ is even for one value of $k$ and odd for another. Find both values. Give your answer as ($k$ for even, $k$ for odd).", tx(pt(e, -e)),
             [*ex, (tx(pt(-e, e)), "swapped"), (tx(pt(1, -1)), "forgot-a", "The two coefficients must be compared, not only the signs."), (tx(pt(e, 0)), "arith", "With $k = 0$ only one power is left, and it is neither odd nor even.")],
             f"$f(-x)$ has the two coefficients the other way round. For an even function they are equal, which gives $k = {rat(e)}$. For an odd function they are opposite, which gives $k = {rat(-e)}$.",
             "Write $f(-x)$ and compare the coefficients with those of $f(x)$.", [f"Eq({a}*{base}**x+({c})*({S(e)})*{base}**(-x), {a}*{base}**(-x)+({c})*({S(e)})*{base}**x)", f"Eq({a}*{base}**x+({c})*({S(-e)})*{base}**(-x), -({a}*{base}**(-x)+({c})*({S(-e)})*{base}**x))"])


@D.kind("figure", 2, [(3, {-3: 5, -1: 2, 1: 4, 3: 11}), (2, {-2: 7, -1: 0, 1: 6, 2: -3}), (4, {-4: -9, -2: 1, 2: 8, 4: 3})])
def _(u, T):
    g, h = Q(T[u] + T[-u], 2), Q(T[u] - T[-u], 2)
    xs = sorted(T)
    return E(f"The table gives some values of a function $f$. It is given that $f(x) = g(x) + h(x)$ for all $x$, where $g$ is an even function and $h$ is an odd function. Find $g({u})$ and $h({u})$. Give your answer as $(g({u}),\\ h({u}))$.{table(['$x$', *[m(k) for k in xs]], [['$f(x)$', *[m(T[k]) for k in xs]]])}", tx(pt(g, h)),
             [(tx(pt(h, g)), "swapped", "The two values are in the wrong places. The even part comes from adding the two equations."), (tx(pt(2 * g, 2 * h)), "halfway", "Adding and subtracting the two equations gives twice each value."), (tx(pt(g, -h)), "sign", f"The two values must add up to $f({u})$.")],
             f"$g({u}) + h({u}) = {T[u]}$. At $-{u}$ the even part is the same and the odd part changes sign, so $g({u}) - h({u}) = {T[-u]}$. Adding and halving gives $g({u}) = {rat(g)}$, and then $h({u}) = {rat(h)}$.",
             f"Write $f(-{u})$ in terms of $g({u})$ and $h({u})$.", [f"Eq({S(g)}+({S(h)}), {T[u]})", f"Eq({S(g)}-({S(h)}), {T[-u]})"])


@D.kind("figure", 2, [([1, 0, -3, 1], -1, 1, 0), ([-1, 3, 0, -2], 0, 2, 3), ([1, -3, 0, 1], 0, 2, -1)])
def _(P, a, b, u):
    ya, yb = pv(P, a), pv(P, b)
    if a < u < b:
        dom, rng = ("[", a, b, "]"), ("[", min(ya, yb), max(ya, yb), "]")
    elif u > b:
        dom, rng = ("[", b, None, None), ((None, None, yb, "]") if P[0] < 0 else ("[", yb, None, None))
    else:
        dom, rng = ((None, None, a, "]")), ((None, None, ya, "]") if P[0] > 0 else ("[", ya, None, None))
    flip = {True: ("[", rng[2], None, None), False: (None, None, rng[1], "]")}[rng[1] is None] if None in rng[1:3] else (None, None, rng[1], "]")
    return E(f"The graph of the cubic function $y = f(x)$ is shown with its two turning points. The domain of $f$ is now restricted to the longest interval that contains $x = {u}$ and on which $f$ has an inverse function. Write down the domain of $f^{{-1}}$ as an inequality.", iv(rng),
             [(iv(dom), "halfway", "That is the restricted domain of $f$. It becomes the range of $f^{-1}$."), (iv(flip), "outside", "Follow the graph over the restricted domain. Which $y$-values does it take there?"), ("$x \\in \\mathbb{R}$", "arith", "That is the range of the whole cubic. After the restriction, $f$ takes only some of these values."), (iv(tuple(c if not isinstance(c, str) else {"[": "(", "]": ")"}[c] for c in rng)), "ends", "The turning point itself can belong to the restricted graph.")],
             f"On the interval {iv(dom)} the graph only {'falls' if (a < u < b) == (P[0] > 0) else 'rises'}, and this interval cannot be made longer. The values of $f$ there are {iv(rng, v='y')}, and they form the domain of $f^{{-1}}$.",
             "Between which turning points, or beyond which one, does $x$ lie? The domain of $f^{-1}$ is the range of $f$.",
             [f"Eq(solveset(diff({ps(P)}, x), x), FiniteSet({a},{b}))", f"Eq({ps(P)}.subs(x, {a}), {ya})", f"Eq({ps(P)}.subs(x, {b}), {yb})"],
             fig=gr(pf(P), points=[(a, float(ya)), (b, float(yb))]))


@D.kind("direct", 2, [(2, -2, -5, -1), (1, 5, -4, 1), (-1, 3, 5, -1)])
def _(a, h, k, s):
    cs = [a, -2 * a * h, a * h * h + k]
    inside = f"x {sg(-k)}" if a > 0 else f"{k} - x"
    rt = lambda t, d=abs(a): "\\sqrt{" + (fr(t, d) if d > 1 else t) + "}"
    f = lambda hh, ss, r: f"$f^{{-1}}(x) = {rat(hh)} {'+' if ss > 0 else '-'} {r}$"
    dom = f"x {'\\ge' if s > 0 else '\\le'} {h}"
    ins2 = f"x {sg(k)}" if a > 0 else f"x {sg(-k)}"
    y0 = "y" if a == 1 else "-y" if a == -1 else f"{a}y"
    return E(f"The function $f$ is defined by $f(x) = {poly(cs)}$ for ${dom}$. Find $f^{{-1}}(x)$.", f(h, s, rt(inside)),
             [(f(h, -s, rt(inside)), "wrong-branch"), (f(h, s, rt(ins2)), "sign", "A sign under the square root is wrong. Test the formula with one value of $f$."), (f(-h, s, rt(inside)), "sign", "The number outside the square root is the $x$-coordinate of the vertex."), (f(h, s, rt(inside, 1)), "forgot-a")],
             f"$f(x) = {'' if a == 1 else '-' if a == -1 else a}{fac(h)}^2 {sg(k)}$. Writing $y = f(x)$ gives ${fac(h)}^2 = {(fr(f'y {sg(-k)}', a) if a > 1 else f'y {sg(-k)}') if a > 0 else f'{k} - y'}$. The domain ${dom}$ keeps the {'positive' if s > 0 else 'negative'} square root, so $f^{{-1}}(x) = {h} {'+' if s > 0 else '-'} {rt(inside)}$.",
             "Complete the square. The domain of $f$ tells you which square root to keep.", [f"Eq(expand({ps(cs)}.subs(x, {h}+({s})*sqrt((y-({k}))/({a})))), y)"])


@D.kind("reverse", 2, [(2, 7, (3, -1)), (-4, 1, (2, 5)), (5, -3, (-4, 1))])
def _(u, v, L_):
    ans = Q(v - L_[1], L_[0])
    inn = poly(L_) if L_[0] > 0 else f"{L_[1]} - {-L_[0]}x"
    X = lambda t: f"$x = {rat(t)}$"
    return E(f"The function $f$ is self-inverse and $f({u}) = {v}$. Solve the equation $f({inn}) = {u}$.", X(ans),
             [(X(v), "halfway", f"That is the value of ${inn}$, not the value of $x$."), (X(Q(u - L_[1], L_[0])), "arith", f"With this $x$ the function gives $f({u}) = {v}$, not ${u}$."), (X(pv(L_, v)), "arith", f"This works out ${inn}$ at $x = {v}$. An equation must be solved here."), (X(-ans), "sign")],
             f"$f$ is self-inverse, so $f({v}) = f(f({u})) = {u}$. An invertible function takes each value once, so ${inn} = {v}$ and $x = {rat(ans)}$.",
             f"For a self-inverse function $f({u}) = {v}$ also tells you $f({v})$.", [f"Eq(({ps(L_)}).subs(x, {S(ans)}), {v})"])


@D.kind("figure", 2, [(2, (0, -3)), (-1, (1, 2)), (1, (3, -1))])
def _(a, P0):
    u, w = P0
    b = w * (u - a) - a * u
    f = lambda *t: "$a = %s,\\ b = %s,\\ c = %s$" % tuple(map(rat, t))
    return E("The function $f(x) = \\frac{ax + b}{x + c}$ is self-inverse. Its graph is shown with the vertical asymptote only. The point $A$ is on the graph and has integer coordinates. Find the values of $a$, $b$ and $c$.", f(a, b, -a),
             [(f(-a, w * (u - a) + a * u, -a), "sign", "For a self-inverse function the asymptotes are $x = p$ and $y = p$ with the same number $p$. Here the horizontal asymptote would be different."), (f(a, w * (u + a) - a * u, a), "sign", "The denominator must be zero at the vertical asymptote."), (f(a, -b, -a), "sign", "Check the coordinates of $A$ in the formula.")],
             f"The vertical asymptote $x = {a}$ gives $c = {-a}$. The graph is symmetric about $y = x$, so the horizontal asymptote is $y = {a}$ and $a = {a}$. At $A{pt(u, w)}$: ${w} = \\frac{{{f'{a * u} + b' if u else 'b'}}}{{{u - a}}}$, so $b = {b}$.",
             "A self-inverse graph is symmetric about the line $y = x$. Where is the horizontal asymptote?",
             [f"Eq(simplify((({a})*((({a})*x+({b}))/(x-({a})))+({b}))/((({a})*x+({b}))/(x-({a}))-({a}))), x)", f"Eq((({a})*({u})+({b}))/Rational({u}-({a})), {w})"],
             fig=gr(rf([a, b], [1, -a]), (-8, 8), (-8, 8), verticals=dash(a), points=[(u, w, "A")]))


@D.kind("multi-step", 3, [([1, -4, 6], 2, (2, 3), ()), ([1, -2, -4], 1, (4,), (-1,)), ([1, 5, 3], Q(-5, 2), (-1,), (-3,))])
def _(P, h, good, bad):
    c = lambda ts: " and ".join(tx(pt(t, t)) for t in ts)
    k = pv(P, h)
    wr = [(c(sorted(good + bad)), "extra-root", f"One of these values of $x$ is not in the domain $x \\ge {rat(h)}$.")] if bad else [(c(good[1:]), "one-lost"), (c(good[:1]), "one-lost")]
    return E(f"The function $f$ is defined by $f(x) = {poly(P)}$ for $x \\ge {rat(h)}$. Find the coordinates of every point where the graphs of $y = f(x)$ and $y = f^{{-1}}(x)$ meet.", c(good),
             [*wr, *([(c(bad), "extra-root", f"This value of $x$ is not in the domain $x \\ge {rat(h)}$.")] if bad else []), (tx(pt(h, k)), "halfway", "That is the vertex of the graph of $f$."), (tx(pt(0, P[-1])), "halfway", "The graph of $f$ does not reach this point, because of its domain.")],
             f"$f$ is increasing, so the graphs meet on the line $y = x$. $f(x) = x$ gives ${poly([P[0], P[1] - 1, P[2]])} = 0$, so $x = {rat(sorted(good + bad)[0])}$ or $x = {rat(sorted(good + bad)[1])}$. " + ("Both values satisfy" if not bad else f"Only $x = {rat(good[0])}$ satisfies") + f" $x \\ge {rat(h)}$.",
             "The two graphs are reflections of each other in the line $y = x$, and $f$ is increasing.", [f"Eq(solveset({ps(P)}-x, x, Interval({S(h)}, oo)), FiniteSet({','.join(map(str, good))}))"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "Polynomial and rational inequalities", "Bring everything to one side, then test the sign between zeros and poles.",
          "Solve inequalities without multiplying by an expression whose sign is not known.",
          "The sign of an expression can change only at its zeros and at the zeros of its denominator. Zeros count when the sign is $\\ge$ or $\\le$. Zeros of the denominator never count.")


@E_.kind("figure", 1, [((6, 1), (1, 0), ">="), ((4, -1), (1, -2), "<"), ((-8, 2), (-1, 0), ">=")])
def _(f, g, op):
    r, h = f
    P = [g[0], g[1] - g[0] * h, -g[1] * h - r]  # (g)(x-h) - r
    a, b = sorted(sp.solve(sum(Q(c) * x ** (2 - i) for i, c in enumerate(P)), x))
    if op == ">=" and g[0] > 0:
        right, wr = [(None, None, a, "]"), ("(", h, b, "]")], [("[", a, h, ")"), ("[", b, None, None)]
        cl = [(None, None, a, "]"), ("[", h, b, "]")]
        one = [("(", h, b, "]")]
    elif op == ">=":
        right, wr = [("[", a, h, ")"), ("[", b, None, None)], [(None, None, a, "]"), ("(", h, b, "]")]
        cl = [("[", a, h, "]"), ("[", b, None, None)]
        one = [("[", b, None, None)]
    else:
        right, wr = [("(", a, h, ")"), ("(", b, None, None)], [(None, None, a, ")"), ("(", h, b, ")")]
        cl = [("[", a, h, ")"), ("[", b, None, None)]
        one = [("(", b, None, None)]
    sm = {">=": "\\ge", "<": "<"}[op]
    ya, yb = pv(g, a), pv(g, b)
    return E(f"The curve $y = f(x)$ and the straight line $y = g(x)$ are shown. The curve has the vertical asymptote $x = {h}$, and the two graphs meet only at the two marked points. Solve $f(x) {sm} g(x)$.", iv(*right),
             [(iv(*wr), "outside"), (iv(*cl), "pole-in" if op == ">=" else "ends", *(() if op == ">=" else ("At the marked points the two functions are equal, and the inequality is strict.",))), (iv(*one), "one-lost", "Look at the other side of the asymptote too.")],
             f"The graphs meet at $x = {a}$ and $x = {b}$. {'The curve is on or above the line' if op == '>=' else 'The curve is below the line'} for {iv(*right)}. The value $x = {h}$ is never included, because $f$ is not defined there.",
             f"The curve can change from above to below the line at a meeting point or at the asymptote.", [solves(f"({r})/(x-({h})) {op} ({g[0]})*x+({g[1]})", *right)],
             fig=gr(rf([r], [1, -h]), lines=[(g[0], g[1])], verticals=dash(h), points=[(a, float(ya)), (b, float(yb))]))


@E_.kind("direct", 2, [((3, -2), (1, 4), 2, ">="), ((1, 7), (1, -2), 4, ">="), ((2, 1), (-1, 3), 1, "<=")])
def _(N, D_, c, op):
    M = [N[0] - c * D_[0], N[1] - c * D_[1]]
    z, h = Q(-M[1], M[0]), Q(-D_[1], D_[0])
    dt = poly(D_) if D_[0] > 0 else f"{D_[1]} - x"
    mt = poly(M) if M[0] > 0 or M[1] <= 0 else f"{M[1]} - {-M[0]}x"
    if c == 2:
        right, naive, cl, wr = [(None, None, h, ")"), ("[", z, None, None)], [("[", z, None, None)], [(None, None, h, "]"), ("[", z, None, None)], [("(", h, z, "]")]
    elif c == 4:
        right, naive, cl, wr = [("(", h, z, "]")], [(None, None, z, "]")], [("[", h, z, "]")], [(None, None, h, ")"), ("[", z, None, None)]
    else:
        right, naive, cl, wr = [(None, None, z, "]"), ("(", h, None, None)], [(None, None, z, "]")], [(None, None, z, "]"), ("[", h, None, None)], [("[", z, h, ")")]
    sm = {">=": "\\ge", "<=": "\\le"}[op]
    return E(f"Solve $\\frac{{{poly(N)}}}{{{dt}}} {sm} {c}$.", iv(*right),
             [(iv(*naive), "multiplied"), (iv(*cl), "pole-in"), (iv(*wr), "outside")],
             f"$\\frac{{{poly(N)}}}{{{dt}}} - {c} = \\frac{{{mt}}}{{{dt}}} {sm} 0$. The numerator is zero at $x = {rat(z)}$ and the denominator at $x = {rat(h)}$. Testing one value in each interval gives {iv(*right)}.",
             f"Subtract ${c}$ from both sides and write one fraction.", [solves(f"{ps(N)}/{ps(D_)} {op} {c}", *right)])


@E_.kind("find-the-mistake", 2, [("Rui", 10, 3, "<", 2), ("Amara", 15, -2, "<", 3), ("Jonas", 8, 1, "\\le", 4)])
def _(who, r, h, op, c):
    z = h + Q(r, c)
    e = ")" if op == "<" else ")"
    b = ">" if op == "<" else "\\ge"
    right = (None, None, h, ")")
    al = [right, ("(" if op == "<" else "[", z, None, None)]
    return E(f"{who} solves $\\frac{{{r}}}{{{poly([1, -h])}}} {op} {c}$ by multiplying both sides by $({poly([1, -h])})$. The answer that {who} writes is $x {b} {rat(z)}$, but some solutions are missing. Write down all the missing solutions as an inequality.", iv(right),
             [(iv((None, None, h, "]")), "pole-in", f"At $x = {h}$ the denominator is zero, so this value is not a solution."), (iv((None, None, z, ")")), "outside", f"Test a number between ${h}$ and ${rat(z)}$. It is not a solution."), (iv(("(", h, z, ")")), "outside", f"In this interval the fraction is greater than ${c}$.")],
             f"For $x > {h}$ the number ${poly([1, -h])}$ is positive and the answer $x {b} {rat(z)}$ is correct. For $x < {h}$ the fraction is negative, so it is less than ${c}$. All values $x < {h}$ are solutions too.",
             f"What is the sign of the fraction when $x < {h}$?", [solves(f"{r}/(x-({h})) {'<' if op == '<' else '<='} {c}", *al)])


@E_.kind("direct", 2, [("(x+4)**2*(x-1)/(x-3)", "\\frac{(x + 4)^2(x - 1)}{x - 3} \\le 0", "<=", [Q(-4), ("[", 1, 3, ")")], [([("[", 1, 3, ")")], "one-lost", "The expression is also zero when the squared factor is zero."), ([Q(-4), ("[", 1, 3, "]")], "pole-in"), ([("[", -4, 1, "]"), ("(", 3, None, None)], "arith", "The squared factor is never negative, so the sign does not change at its zero.")]),
                          ("(x-2)**2*(x+3)/(x-5)", "\\frac{(x - 2)^2(x + 3)}{x - 5} < 0", "<", [("(", -3, 2, ")"), ("(", 2, 5, ")")], [([("(", -3, 5, ")")], "ends", "At $x = 2$ the expression is zero, and the inequality is strict."), ([("(", -3, 2, ")")], "arith", "The squared factor is never negative, so the sign does not change at its zero."), ([(None, None, -3, ")"), ("(", 5, None, None)], "outside")]),
                          ("(x-6)*(x+1)/(x-3)**2", "\\frac{(x - 6)(x + 1)}{(x - 3)^2} \\ge 0", ">=", [(None, None, -1, "]"), ("[", 6, None, None)], [([("[", -1, 3, ")"), ("[", 6, None, None)], "arith", "The squared factor is positive on both sides of its zero, so the sign does not change there."), ([("[", -1, 6, "]")], "outside"), ([(None, None, -1, ")"), ("(", 6, None, None)], "ends", "The expression is zero at the end values, and the inequality allows zero.")])])
def _(e, t, op, right, wrong):
    return E(f"Solve ${t}$.", iv(*right), [(iv(*w[0]), *w[1:]) for w in wrong],
             f"The squared factor is never negative, so the other two factors decide the sign. Test one value in each interval, then check separately the $x$ that makes the squared factor zero. This gives {iv(*right)}.",
             "What does a squared factor do to the sign?", [solves(f"{e} {op} 0", *right)])


@E_.kind("reverse", 2, [(3, "\\le", 2, 16, [(None, None, -2, ")"), ("[", 5, None, None)], 5), (2, "\\ge", -1, 5, [("(", 1, 7, "]")], 7), (-1, "\\le", -4, 10, [("[", -3, 4, ")")], -3)])
def _(c, op, b, a, sol, z):
    f = lambda s, t: f"$a = {rat(s)},\\ b = {rat(t)}$"
    a2 = Q(c) * (z - b) - z
    assert Q(c) * (z + b) - z == a
    return E(f"The solution of the inequality $\\frac{{x + a}}{{x + b}} {op} {c}$ is {iv(*sol)}. Find the values of the constants $a$ and $b$.", f(a, b),
             [(f(-z, b), "arith", f"The numerator $x + a$ is not zero at $x = {z}$. The fraction is equal to ${c}$ there."), (f(a2, -b), "sign", "The denominator must be zero at the end value that is not included."), (f(b, a), "swapped")],
             f"The end value that is not included makes the denominator zero, so $b = {b}$. At $x = {z}$ the two sides are equal: $\\frac{{{z} + a}}{{{z + b}}} = {c}$, so $a = {a}$.",
             "Why is one end value included and the other not?", [solves(f"(x+{a})/(x+({b})) {'<=' if op == '\\le' else '>='} {c}", *sol)])


@E_.kind("figure", 2, [((-2, 1, 4), "$-2$ and $x = 4$", "$1$", "+--+", "--++", [("[", -2, 1, ")"), ("[", 4, None, None)]),
                       ((-1, 3, 6), "$3$", "$-1$ and $x = 6$", "--++", "+--+", [("(", -1, 3, "]"), ("(", 6, None, None)]),
                       ((0, 2, 5), "$0$ and $x = 5$", "$2$", "-++-", "++++", [("[", 0, 2, ")"), ("(", 2, 5, "]")])])
def _(ps_, fz, gz, fs, gs, right):
    a, b, c = ps_
    fz, gz = (z.replace("$", "$x = ", 1) for z in (fz, gz))
    fz, gz = (z.replace(" and $x = ", " and $x = ") for z in (fz, gz))
    head = ["", f"$x < {a}$", f"${a} < x < {b}$", f"${b} < x < {c}$", f"$x > {c}$"]
    row = lambda n, s: [f"sign of ${n}(x)$", *[f"${t}$" for t in s]]
    sw = {"[": "(", "(": "[", "]": ")", ")": "]", None: None}
    flip = [(sw[p[0]], p[1], p[2], sw[p[3]]) for p in right]
    cl = [("[", p[1], p[2], None if p[3] is None else "]") for p in right]
    if cl[0][2] == cl[-1][1]:
        cl = [("[", cl[0][1], cl[-1][2], "]")]
    if fs == "-++-":
        out = [(None, None, 0, "]"), ("[", 5, None, None)]
    else:
        out = [(None, None, a, "]" if right[0][0] == "[" else ")"), ("(" if right[0][3] == ")" else "[", b, c, "]" if right[1][0] == "[" else ")")]
    sF = {"+--+": f"(x-({a}))*(x-({c}))", "--++": f"(x-({b}))", "-++-": f"-(x-({a}))*(x-({c}))", "++++": f"(x-({b}))**2"}
    return E(f"The functions $f$ and $g$ are polynomials. $f(x) = 0$ only for {fz}, and $g(x) = 0$ only for {gz}. The table shows their signs. Find the largest possible domain of the function $h(x) = \\sqrt{{\\frac{{f(x)}}{{g(x)}}}}$.{table(head, [row('f', fs), row('g', gs)])}", iv(*right),
             [(iv(*cl), "pole-in", f"$g(x) = 0$ at one of these values, so the fraction is not defined there."), (iv(*out), "outside", "In these intervals $f(x)$ and $g(x)$ have opposite signs, so the fraction is negative."), (iv(*flip), "ends", "The zeros of $f$ are allowed and the zeros of $g$ are not. Here it is the other way round.")],
             f"The fraction must be positive or zero. It is positive where the two signs are the same, zero where $f(x) = 0$, and not defined where $g(x) = 0$. So the domain is {iv(*right)}.",
             "The square root needs a fraction that is not negative. Compare the two signs in each column.", [solves(f"{sF[fs]}/({sF[gs]}) >= 0", *right)])


@E_.kind("modelling", 2, [(20, 4, 4, 1, 4), (30, 9, 3, 1, 9), (24, 12, 3, 2, 6)])
def _(k, s, c, a, b):
    return E(f"The concentration of a medicine in the blood $t$ hours after it is taken is $C(t) = \\frac{{{k}t}}{{t^2 + {s}}}$ milligrams per litre, $t \\ge 0$. The medicine works only while the concentration is at least ${c}$ milligrams per litre. For how many hours does it work?", m(b - a),
             [(m(b), "halfway", f"The medicine stops working at that time, but it does not start working at $t = 0$."), (m(a), "halfway", "That is the time at which the medicine starts to work."), (m(a + b), "arith", "The length of the time interval is the difference of its ends, not their sum.")],
             f"$t^2 + {s}$ is always positive, so we may multiply: ${k}t \\ge {c}(t^2 + {s})$. This gives $t^2 - {k // c}t + {s} \\le 0$, so ${a} \\le t \\le {b}$. The medicine works for ${b} - {a} = {b - a}$ hours.",
             "The denominator is always positive here, so you may multiply by it.", [f"Eq(solveset({k}*x/(x**2+{s}) >= {c}, x, S.Reals), Interval({a},{b}))", f"Eq({b}-{a}, {b - a})"])


@E_.kind("multi-step", 3, [(4, -3, ">", 4, -1), (6, 8, ">", 1, -9), (4, -3, "<", -1, 4)])
def _(b, q, op, good, bad):
    lo, hi = sorted((good, bad))
    right = ("(", good, None, None) if op == ">" else (None, None, good, ")")
    other = (None, None, bad, ")") if op == ">" else ("(", bad, None, None)
    both = [(None, None, lo, ")"), ("(", hi, None, None)]
    w = "positive" if op == ">" else "negative"
    return E(f"Find the values of the constant $k$, $k \\neq 0$, for which $kx^2 + {b}x + (k {sg(q)}) {op} 0$ for all real $x$.", iv(right, v="k"),
             [(iv(*both, v="k"), "arith", f"The discriminant condition is not enough. The coefficient of $x^2$ must also be {w}."), (iv(other, v="k"), "arith", f"For these values the parabola opens the wrong way."), (iv(("(", lo, hi, ")"), v="k"), "outside", "For these values the discriminant is positive, so the graph crosses the $x$-axis.")],
             f"The parabola must not meet the $x$-axis: ${b * b} - 4k(k {sg(q)}) < 0$, so $k^2 {sg(q)}k {sg(-Q(b * b, 4))} > 0$ and $k < {lo}$ or $k > {hi}$. It must also open {'upwards' if op == '>' else 'downwards'}, so $k {op} 0$. Together this gives {iv(right, v='k')}.",
             "Think of the graph: which way does the parabola open, and how often does it meet the $x$-axis?", [solves(f"{b}**2-4*x*(x+({q})) < 0", *both), f"{good} {op} 0"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "Modulus equations and inequalities", "Split into cases, or square when both sides cannot be negative.",
          "Solve equations and inequalities with a modulus and reject the values that do not fit.",
          "$|A| = |B|$ means $A = B$ or $A = -B$. For $|A| = B$ check that $B \\ge 0$ for every solution. $|A| < k$ means $-k < A < k$.")


@F_.kind("figure", 1, [((1, -1), (Q(1, 2), 1), ">", 0, 4), ((1, 2), (Q(-1, 3), 2), "<=", -6, 0), ((2, -2), (Q(2, 3), 2), "<", 0, 3)])
def _(f, g, op, a, b):
    if op == ">":
        right, wr, en = [(None, None, a, ")"), ("(", b, None, None)], [("(", a, b, ")")], [(None, None, a, "]"), ("[", b, None, None)]
        one = [("(", b, None, None)]
    else:
        l, r = ("[", "]") if op == "<=" else ("(", ")")
        right, en = [(l, a, b, r)], [("(", a, b, ")") if op == "<=" else ("[", a, b, "]")]
        wr = [(None, None, a, r), (l, b, None, None)]
        one = [(None, None, b, r)]
    sm = {">": ">", "<=": "\\le", "<": "<"}[op]
    return E(f"The functions $f$ and $g$ are linear. The graphs of $y = |f(x)|$ and $y = g(x)$ are shown, and they meet only at the two marked points. Solve $|f(x)| {sm} g(x)$.", iv(*right),
             [(iv(*wr), "outside"), (iv(*en), "ends"), (iv(*one), "one-lost" if op == ">" else "arith", *(("The graph of $y = |f(x)|$ is above the line on the left side too.",) if op == ">" else ("Far to the left the graph of $y = |f(x)|$ is above the line.",)))],
             f"The graphs meet at $x = {a}$ and $x = {b}$. The graph of $y = |f(x)|$ is {'above' if op == '>' else 'below'} the line for {iv(*[(('(' if p[0] else None), p[1], p[2], (')' if p[3] else None)) for p in right])}. The end values are {'included' if op == '<=' else 'not included'}.",
             "Read the $x$-coordinates of the two marked points, then see which graph is higher in each part.", [solves(f"Abs({ps(f)}) {op} {ps(g)}", *right)],
             fig=gr(X=(-8, 6), Y=(-2, 8), n=280, f=lambda t: abs(f[0] * t + f[1]), lines=[g], points=[(a, float(pv(g, a))), (b, float(pv(g, b)))]))


@F_.kind("reverse", 1, [(2, -5, 11, "\\le", -3, 8), (1, 4, 5, "<", -9, 1), (3, -6, 9, "\\ge", -1, 5)])
def _(p, q, d, op, l, r):
    a = abs(q)
    sg_ = "-" if q < 0 else "+"
    pc = {"\\le": [("[", l, r, "]")], "<": [("(", l, r, ")")], "\\ge": [(None, None, l, "]"), ("[", r, None, None)]}[op]
    f = lambda s, t: f"$a = {rat(s)},\\ b = {rat(t)}$"
    wr = [(f(Q(a, p), Q(d, p)), "forgot-a", f"This is right for $|x {sg_} a|$. Here $x$ is multiplied by ${p}$.")] if p > 1 else [(f(a, 2 * d), "arith", "The number $b$ is the distance from the middle to an end, not the whole length.")]
    return E(f"The solution of $|{'' if p == 1 else p}x {sg_} a| {op} b$ is {iv(*pc)}. Find the values of the constants $a$ and $b$.", f(a, d),
             [*wr, (f(-a, d), "sign", f"The expression inside the modulus must be zero in the middle of ${l}$ and ${r}$. Check its sign."), (f(abs(l), abs(r)), "arith", "The end values themselves are not $a$ and $b$. Use the middle of the interval."), (f(d, a), "swapped")],
             f"The middle of ${l}$ and ${r}$ is ${rat(Q(l + r, 2))}$, and there the expression inside the modulus is $0$. So $a = {a}$. At $x = {r}$ the modulus is equal to $b$: $|{p * r} {sg_} {a}| = {d}$, so $b = {d}$.",
             "At the middle of the two end values the modulus is zero. At an end value it is equal to $b$.", [solves(f"Abs({p}*x+({q})) {op.replace(chr(92) + 'le', '<=').replace(chr(92) + 'ge', '>=')} {d}", *pc)])


@F_.kind("direct", 1, [((3, 1), (1, -5)), ((2, -5), (2, 3)), ((4, -3), (1, 6))])
def _(A_, B_):
    sols = sorted(sp.solve((A_[0] * x + A_[1]) ** 2 - (B_[0] * x + B_[1]) ** 2, x))
    n2 = len(sols) == 2
    s2 = Q(-(A_[1] + B_[1]), A_[0] + B_[0])
    wr = [(eqs(s2), "one-case"), (eqs([s for s in sols if s != s2][0]), "one-case"), (eqs(*sorted(-s for s in sols)), "sign")] if n2 else \
        [("There are no solutions", "one-case", "In the first case $x$ disappears. The case with the opposite signs still gives a solution."), (eqs(-s2), "sign"), (eqs(1 / s2), "arith", "The last division was done the wrong way round.")]
    c1 = f"has no solution" if not n2 else f"gives $x = {rat([s for s in sols if s != s2][0])}$"
    return E(f"Solve $|{poly(A_)}| = |{poly(B_)}|$.", eqs(*sols), wr,
             f"${poly(A_)} = {poly(B_)}$ {c1}. ${poly(A_)} = {'-2x' if poly(B_) == '2x' else f'-({poly(B_)})'}$ gives $x = {rat(s2)}$. Squaring both sides gives the same result.",
             "Either the two expressions are equal, or one is the opposite of the other.", [f"Eq(solveset(Abs({ps(A_)})-Abs({ps(B_)}), x, S.Reals), FiniteSet({','.join(S(s) for s in sols)}))"])


@F_.kind("direct", 2, [((1, -6), (2, 0)), ((1, 4), (3, -2)), ((2, -3), (4, 9))])
def _(A_, B_):
    s1 = Q(B_[1] - A_[1], A_[0] - B_[0])
    s2 = Q(-B_[1] - A_[1], A_[0] + B_[0])
    ok = [s for s in (s1, s2) if pv(B_, s) >= 0]
    no = [s for s in (s1, s2) if pv(B_, s) < 0]
    assert len(ok) == len(no) == 1
    ok, no = ok[0], no[0]
    return E(f"Solve $|{poly(A_)}| = {poly(B_)}$.", eqs(ok),
             [(eqs(*sorted((ok, no))), "extra-root"), (eqs(no), "extra-root", "This value makes the right side negative, and a modulus is never negative."), ("There are no solutions", "arith", "One of the two cases gives a value that satisfies the equation.")],
             f"The two cases ${poly(A_)} = {poly(B_)}$ and ${poly(A_)} = {'-2x' if poly(B_) == '2x' else f'-({poly(B_)})'}$ give $x = {rat(s1)}$ and $x = {rat(s2)}$. At $x = {rat(no)}$ the right side is ${rat(pv(B_, no))}$, which is negative, so only $x = {rat(ok)}$ is a solution.",
             "Solve both cases, then put each value into the original equation.", [f"Eq(solveset(Abs({ps(A_)})-{ps(B_)}, x, S.Reals), FiniteSet({S(ok)}))"])


@F_.kind("multi-step", 2, [(-1, 4, 9), (2, 5, 11), (-3, 1, 10)])
def _(p, q, s):
    e = Q(s - (q - p), 2)
    l, r = p - e, q + e
    ab = lambda t: f"|x {sg(-t)}|"
    return E(f"Solve ${ab(p)} + {ab(q)} = {s}$.", eqs(l, r),
             [(eqs(r), "one-lost", "There is also a solution to the left of both points."), (eqs(p - 2 * e, q + 2 * e), "arith", "Outside the interval both distances grow, so the extra length must be halved."), ("There are no solutions", "one-case", f"There is no solution between ${p}$ and ${q}$, but there are solutions outside.")],
             f"For $x > {q}$ the equation is $2x {sg(-(p + q))} = {s}$, so $x = {rat(r)}$. For $x < {p}$ it is $-2x {sg(p + q)} = {s}$, so $x = {rat(l)}$. Between ${p}$ and ${q}$ the left side is always ${q - p}$, so there is no solution there.",
             f"Think of the left side as the sum of two distances on the number line, from ${p}$ and from ${q}$.", [f"Eq(solveset(Abs(x-({p}))+Abs(x-({q}))-{s}, x, S.Reals), FiniteSet({S(l)},{S(r)}))"])


@F_.kind("multi-step", 3, [([1, -5, 0], 6, "<", (-1, 2, 3, 6)), ([1, 2, -4], 4, "\\le", (-4, -2, 0, 2)), ([1, -6, -1], 6, ">", (-1, 1, 5, 7))])
def _(P, d, op, r):
    a, b, c, e = r
    if op == ">":
        right = [(None, None, a, ")"), ("(", b, c, ")"), ("(", e, None, None)]
        wr = [([(None, None, a, ")"), ("(", e, None, None)], "one-case", f"The expression can also be less than ${-d}$."), ([("(", b, c, ")")], "one-case", f"The expression can also be greater than ${d}$."), ([("(", a, b, ")"), ("(", c, e, ")")], "outside")]
    else:
        l, h = ("(", ")") if op == "<" else ("[", "]")
        L2, H2 = ("[", "]") if op == "<" else ("(", ")")
        right = [(l, a, b, h), (l, c, e, h)]
        wr = [([(l, a, e, h)], "one-case", f"The expression must also not be less than ${-d}$." if op != "<" else f"The expression must also be greater than ${-d}$."), ([(l, b, c, h)], "outside", f"Between these values the expression is less than ${-d}$."), ([(L2, a, b, H2), (L2, c, e, H2)], "ends")]
    lo = {"<": ">", "\\le": "\\ge", ">": "<"}[op]
    jn = "or" if op == ">" else "and"
    return E(f"Solve $|{poly(P)}| {op} {d}$.", iv(*right), [(iv(*w[0]), *w[1:]) for w in wr],
             f"This means ${poly(P)} {op} {d}$ {jn} ${poly(P)} {lo} {-d}$. The first is ${fac(a)}{fac(e)} {op} 0$. The second is {f'${fac(c) if c == 0 else fac(b)}{fac(b) if c == 0 else fac(c)} {lo} 0$'}. Together they give {iv(*right)}.",
             f"Replace the modulus by two quadratic inequalities, one with ${d}$ and one with ${-d}$.", [solves(f"Abs({ps(P)}) {'<=' if op == '\\le' else op} {d}", *right)])


# ---------------------------------------------------------------- G
G = Part("G", 2, "The graphs of |f(x)|, f(|x|), 1/f(x) and [f(x)]²", "Decide whether the change is made to the input or to the output of $f$.",
         "Use the graph of $f$ to answer questions about the graphs made from it.",
         "$|f(x)|$ reflects the part below the $x$-axis upwards. $f(|x|)$ copies the right half to the left. In $\\frac{1}{f(x)}$ zeros become vertical asymptotes and the sign stays the same.")


@G.kind("figure", 1, [((2, -1), 2, {2: 4, 3: -5, 5: 2}), ((-1, 3), 5, {-2: 8, 2: -3, 5: 6}), ((Q(1, 2), 4), -6, {-6: 2, 1: Q(-3, 4), 7: 5})])
def _(L_, u, T):
    w = pv(L_, u)
    v = 1 / Q(T[int(w)])
    xs = sorted(T)
    inn = poly(L_) if L_[0] > 0 else "3 - x"
    oth = [k for k in xs if k not in (w, u)]
    return E(f"The table gives some values of a function $f$. The function $g$ is defined by $g(x) = \\frac{{1}}{{f\\left({inn}\\right)}}$. Find $g({u})$.{table(['$x$', *[m(k) for k in xs]], [['$f(x)$', *[m(T[k]) for k in xs]]])}", m(v),
             [(m(1 / Q(T[u])) if u in T else m(-v), "arith", f"First work out ${inn}$ at $x = {u}$. That is the input of $f$."), (m(1 / v), "halfway", f"That is $f({rat(w)})$. Its reciprocal is still needed."), (m(-v), "sign", "A number and its reciprocal have the same sign."), (m(1 / Q(T[oth[0]])), "arith", "The wrong column of the table was used.")],
             f"At $x = {u}$ the input of $f$ is ${rat(w)}$. From the table $f({rat(w)}) = {rat(T[int(w)])}$, so $g({u}) = {rat(v)}$.",
             f"Work out ${inn}$ at $x = {u}$ first.", [f"Eq({ps(L_)}.subs(x, {u}), {S(w)})", f"Eq(1/({S(T[int(w)])}), {S(v)})"])


@G.kind("figure", 2, [("a", 0), ("b", 0), ("c", 2)])
def _(k, lev):
    P, zs, ans = {"a": (roots_poly(Q(1, 4), (-1, 2, 4)), (-1, 2, 4), (-4, -2, 2, 4)), "b": (roots_poly(Q(-1, 4), (-4, 0, 3)), (-4, 0, 3), (-3, 0, 3)), "c": ([1, -2, -1], (-1, 3), (-3, 3))}[k]
    pos = [z for z in zs if z >= 0]
    allm = sorted({s * z for z in zs for s in (1, -1)})
    return E(f"The graph of $y = f(x)$ is shown. The marked points are all the points of the graph where $y = {lev}$. Solve the equation $f(|x|) = {lev}$.", eqs(*ans),
             [(eqs(*zs), "unchanged", f"These are the solutions of $f(x) = {lev}$. Here the input $|x|$ cannot be negative."), (eqs(*pos), "one-lost", "If $x$ is a solution, then $-x$ is a solution too."), (eqs(*allm), "arith", f"$|x|$ is never negative, so the marked points on the left of the $y$-axis give nothing.")],
             f"$f(t) = {lev}$ for $t = {'$, $t = '.join(map(str, zs))}$. With $t = |x|$ only $t \\ge 0$ is possible, so {' or '.join(f'$|x| = {z}$' for z in pos)}. This gives {eqs(*ans)}.",
             "Put $t = |x|$. Which of the marked points have a possible value of $t$?", [f"Eq(solveset({ps(P, 'Abs(x)')}-({lev}), x, S.Reals), FiniteSet({','.join(map(str, ans))}))"],
             fig=gr(pf(P), points=[(z, lev) for z in zs]))


@G.kind("figure", 1, [(1, 2, -5), (Q(1, 2), -2, 3), (-1, 3, -2)])
def _(a, h, k):
    P = [a, -2 * a * h, a * h * h + k]
    return E("The graph of the quadratic function $y = f(x)$ is shown with its vertex. Write down the coordinates of the stationary point of the graph of $y = \\frac{1}{f(x)}$.", tx(pt(h, Q(1, k))),
             [(tx(pt(h, k)), "unchanged", "That is the vertex of the graph of $f$. The $y$-coordinate changes."), (tx(pt(Q(1, h), k)), "swapped", "The reciprocal is taken of the output $y$, not of $x$."), (tx(pt(h, Q(-1, k))), "sign", "A number and its reciprocal have the same sign."), (tx(pt(Q(1, h), Q(1, k))), "arith", "Only the $y$-coordinate is replaced by its reciprocal.")],
             f"The $x$-coordinate does not change, and the $y$-coordinate ${k}$ becomes ${rat(Q(1, k))}$. The point is ${pt(h, Q(1, k))}$. A minimum of $f$ gives a maximum of $\\frac{{1}}{{f}}$, and a maximum of $f$ gives a minimum.",
             "The input stays the same. What happens to the output?", [f"Eq(solveset(diff(1/{ps(P)}, x), x), FiniteSet({h}))", f"Eq((1/{ps(P)}).subs(x, {h}), {S(Q(1, k))})"],
             fig=gr(pf(P), points=[(h, k)]))


@G.kind("figure", 2, [(4, [(-5, -4), (-1, 4), (5, -2)], (-4, 5), (-2, 1), (-3, 3)), (9, [(-6, 6), (0, 0), (6, 3)], (), (-3, 6), (0,)), (1, [(-4, 3), (0, -5), (4, 3)], (-2, 2), (-3, 3), (Q(-5, 2), Q(5, 2)))])
def _(k, pts, neg, posi, zero):
    r = int(sp.sqrt(k))
    ans = sorted(neg + posi)
    wr = [(eqs(*posi), "one-lost", f"$f(x) = -{r}$ gives solutions too."), (eqs(*neg), "one-lost", f"$f(x) = {r}$ gives solutions too.")] if neg else [(eqs(posi[1]), "one-lost"), (eqs(posi[0]), "one-lost")]
    return E(f"The graph of $y = f(x)$ for ${pts[0][0]} \\le x \\le {pts[-1][0]}$ consists of two line segments. Solve $[f(x)]^2 = {k}$.", eqs(*ans),
             [*wr, (eqs(*zero), "halfway", "That is where $f(x) = 0$.")],
             f"$[f(x)]^2 = {k}$ means $f(x) = {r}$ or $f(x) = -{r}$. The graph gives $x = {posi[0]}$ and $x = {posi[1]}$ for $f(x) = {r}$, and " + (f"$x = {neg[0]}$ and $x = {neg[1]}$ for $f(x) = -{r}$." if neg else f"no solutions for $f(x) = -{r}$, because the graph is never below the $x$-axis."),
             f"Which two values can $f(x)$ have if its square is ${k}$?",
             [f"Eq(({S(pts[j][1])}+({S(Q(pts[j + 1][1] - pts[j][1], pts[j + 1][0] - pts[j][0]))})*({v}-({pts[j][0]})))**2, {k})" for v in ans for j in (0, 1) if pts[j][0] <= v <= pts[j + 1][0]],
             fig=gr(paths=[pts], points=[pts[0], pts[-1]]))


@G.kind("figure", 2, [((2, -3), (-4, 6), [(-4, 2), (0, -2), (2, 3), (6, 1)]), ((-2, 3), (-5, 3), [(-5, -1), (-2, 4), (3, -3)]), ((Q(1, 2), 1), (-2, 5), [(-2, 3), (1, -2), (5, 2)])])
def _(L_, dom, pts):
    k, c = L_
    e = sorted(((Q(dom[0]) - c) / k, (Q(dom[1]) - c) / k))
    inn = poly(L_) if k > 0 else f"{c} - {-k}x"
    p = lambda a, b: iv(("[", *sorted((Q(a), Q(b))), "]"))
    alt = p(Q(dom[0]) / k - c, Q(dom[1]) / k - c)
    return E(f"The graph shows the whole of $y = f(x)$, from its left end to its right end. Write down the domain of the function $g(x) = f\\left({inn}\\right)$ as an inequality.", p(*e),
             [(p(pv(L_, dom[0]), pv(L_, dom[1])), "arith", f"This applies ${inn}$ to the ends of the domain. Instead, ${inn}$ itself must lie in the domain of $f$."), (p(*dom), "unchanged", "That is the domain of $f$. The input of $f$ has changed."), (alt, "arith", "The steps were undone in the wrong order. Deal with the constant first."), (p(-e[0], -e[1]), "sign")],
             f"The graph shows that the domain of $f$ is ${dom[0]} \\le x \\le {dom[1]}$. So ${dom[0]} \\le {inn} \\le {dom[1]}$, which gives {p(*e)}.",
             f"The expression ${inn}$ is the input of $f$. Between which values must it lie?", [f"Eq(solveset({ps(L_)} >= {dom[0]}, x, S.Reals).intersect(solveset({ps(L_)} <= {dom[1]}, x, S.Reals)), {ivs(('[', *e, ']'))})"],
             fig=gr(paths=[pts], points=[pts[0], pts[-1]]))


@G.kind("figure", 2, [("a", 0, 4), ("b", 0, 2), ("c", 1, 3)])
def _(k, lo, hi):
    P, n_, nm, wd = {"a": ([1, -2, -3], 4, "parabola", "four"), "b": ([1, 0, -3, 0], 6, "cubic", "six"), "c": ([1, 0, -3, 1], 4, "cubic", "four")}[k]
    tp = {"a": [(1, -4)], "b": [(-1, 2), (1, -2)], "c": [(-1, 3), (1, -1)]}[k]
    K = lambda *p: iv(*p, v="k")
    right = ("(", lo, hi, ")")
    third = (K(("(", 0, 3, ")")), "arith", "For values of $k$ between $0$ and $1$ there are six solutions.") if k == "c" else (K(("(", -hi, 0, ")")), "sign", "The modulus is never negative, so $k$ cannot be negative here.")
    mid = Q(lo + hi, 2)
    why = {"a": "The part below the $x$-axis is reflected upwards, so its vertex moves to $(1,\\ 4)$. A horizontal line meets the new graph four times when it lies above the $x$-axis and below this point.",
           "b": "The part below the $x$-axis is reflected upwards, so both turning points of $y = |f(x)|$ are at height $2$. A horizontal line between the $x$-axis and this height meets the new graph six times.",
           "c": "The part below the $x$-axis is reflected upwards, so the turning points of $y = |f(x)|$ are at heights $3$ and $1$. Above height $1$ and below height $3$ a horizontal line meets the new graph four times. Below height $1$ it meets it six times."}[k]
    return E(f"The graph of $y = f(x)$, a {nm}, is shown with {'its vertex' if k == 'a' else 'its two turning points'}. Find the values of $k$ for which the equation $|f(x)| = k$ has exactly {wd} solutions. Give your answer as an inequality.", K(right),
             [third, (K(("[", lo, hi, "]")), "ends", "Draw the horizontal line at each end value. The number of solutions is different there."), (K(("(", hi, None, None)), "outside", "For these values of $k$ the horizontal line meets the graph of $y = |f(x)|$ only twice.")],
             why, "Imagine the graph of $y = |f(x)|$ and move a horizontal line up and down.", [f"Eq(Poly({ps(P)}-({S(mid)}), x).count_roots()+Poly({ps(P)}+({S(mid)}), x).count_roots(), {n_})", f"Ne(Poly({ps(P)}-{hi}, x).count_roots()+Poly({ps(P)}+{hi}, x).count_roots(), {n_})", f"Ne(Poly({ps(P)}-({S(Q(2 * hi + 1, 2))}), x).count_roots()+Poly({ps(P)}+({S(Q(2 * hi + 1, 2))}), x).count_roots(), {n_})"],
             fig=gr(pf(P), points=tp))


@G.kind("conceptual", 2, [("If $f$ is an odd function, then the graph of $y = |f(x)|$ is symmetric about the $y$-axis.", "Always", "$|f(-x)| = |-f(x)| = |f(x)|$, so $|f|$ is an even function. This works for every odd function."),
                          ("$f(|x|) = |f(x)|$ for all real $x$.", "Sometimes", "It is true for $f(x) = x^2$. It is not true for $f(x) = x - 1$: at $x = 0$ the left side is $-1$ and the right side is $1$."),
                          ("If $f$ is a polynomial, then the graph of $y = \\frac{1}{f(x)}$ crosses the $x$-axis.", "Never", "A fraction with numerator $1$ is never zero. The graph can come close to the $x$-axis, but it cannot meet it.")])
def _(s, a, why):
    fb = {"Always": "There is a function for which the statement is false.", "Sometimes": "Every function that fits the conditions gives the same result here.", "Never": "There is a function for which the statement is true."}
    return E(f"State whether the following is always, sometimes or never true. “{s}”", a,
             [*[(k, "example", fb[k]) for k in ("Always", "Sometimes", "Never") if k != a], ("Only for linear functions", "example")],
             why, "Try a few simple functions, for example $x$, $x^2$ and $x - 1$.", None)


@G.kind("figure", 3, [(-1, 3, -1), (-3, 1, -2), (-1, 5, 1)])
def _(p, q, Y0):
    mid = Q(p + q, 2)
    a = Q(1, Y0) / ((mid - p) * (mid - q))
    fx = lambda a_, s=1: f"$f(x) = {'' if a_ == 1 else '-' if a_ == -1 else rat(a_)}{fac(s * p)}{fac(s * q)}$"
    f = lambda t: None if abs((t - p) * (t - q)) < 1e-9 else 1 / float(a) / float((t - p) * (t - q))
    return E(f"The graph of $y = \\frac{{1}}{{f(x)}}$ is shown, where $f$ is a quadratic function. The dashed lines are its vertical asymptotes, and the marked point is a stationary point. Find $f(x)$ in the form $a(x - p)(x - q)$.", fx(a),
             [(fx(1), "forgot-a", "The marked point gives the value of $a$."), (fx(-a), "sign", "$f(x)$ and $\\frac{1}{f(x)}$ have the same sign. Check it at the marked point."), (fx(a, -1), "sign", "An asymptote $x = p$ gives the factor $(x - p)$, not $(x + p)$."), (fx(1 / a), "arith", "The reciprocal was taken at the wrong moment.")],
             f"The asymptotes show that $f(x) = a{fac(p)}{fac(q)}$. At the marked point $\\frac{{1}}{{f({rat(mid)})}} = {Y0}$, so $f({rat(mid)}) = {rat(Q(1, Y0))}$. This gives ${rat((mid - p) * (mid - q))}a = {rat(Q(1, Y0))}$ and $a = {rat(a)}$.",
             "Vertical asymptotes of $\\frac{1}{f}$ are zeros of $f$.", [f"Eq(1/(({S(a)})*({mid}-({p}))*({mid}-({q}))), {Y0})", f"Eq(solveset(diff(1/(({S(a)})*(x-({p}))*(x-({q}))), x), x), FiniteSet({mid}))"],
             fig=gr(f, (-6, 8) if q == 5 else (-6, 6), verticals=dash(p, q), points=[(mid, Y0)]))


# ---------------------------------------------------------------- H
H = Part("H", 3, "Exam-style problems", "Each problem joins two or more ideas of this unit. Decide what to find first.",
         "Combine roots, asymptotes, inverses, inequalities and moduli in one problem.",
         "Look for a result that turns the new problem into a known one: a factor, a substitution, a discriminant or a symmetry.")


@H.kind("multi-step", 2, [(3, 1, Q(-1, 2), "e"), (4, 2, -1, "2"), (Q(1, 2), -1, 2, "cos")])
def _(r1, r2, r3, w):
    a = 2 if Q(-1, 2) in (r1, r2, r3) or Q(1, 2) in (r1, r2, r3) else 1
    P = roots_poly(a, (r1, r2, r3))
    known = {"e": 3, "2": 4, "cos": 2}[w]
    if w == "e":
        eq, tail = f"2e^{{3x}} {sg(P[1])}e^{{2x}} {sg(P[2])}e^x {sg(P[3])} = 0", ""
        ans, wr = eqs(0, "\\ln 3"), [(eqs(1, 3), "halfway", "These are the values of $e^x$, not of $x$."), (eqs("\\ln 3"), "one-lost", "$e^x = 1$ gives a solution too."), (eqs(1, "\\ln 3"), "arith", "Solve $e^x = 1$ again.")]
        sub, last, ck = "e^x", "$e^x = 1$ gives $x = 0$, and $e^x = 3$ gives $x = \\ln 3$. A power of $e$ is never negative, so the third root gives nothing.", ["exp(0)", "3"]
    elif w == "2":
        eq, tail = f"2^{{3x}} {sg(P[1])} \\cdot 2^{{2x}} {sg(P[2])} \\cdot 2^x {sg(P[3])} = 0", ""
        ans, wr = eqs(1, 2), [(eqs(2, 4), "halfway", "These are the values of $2^x$, not of $x$."), (eqs(2), "one-lost", "$2^x = 2$ gives a solution too."), (eqs(0, 1, 2), "arith", "A power of $2$ cannot be equal to the negative root, so there are only two solutions.")]
        sub, last, ck = "2^x", "$2^x = 2$ gives $x = 1$, and $2^x = 4$ gives $x = 2$. A power of $2$ is never negative, so the third root gives nothing.", ["2**1", "2**2"]
    else:
        eq, tail = f"2\\cos^3\\theta {sg(P[1])}\\cos^2\\theta {sg(P[2])}\\cos\\theta {sg(P[3])} = 0", " for $0 \\le \\theta \\le \\pi$"
        ans = eqs("\\frac{\\pi}{3}", "\\pi", v="\\theta")
        wr = [(eqs("\\frac{\\pi}{3}", v="\\theta"), "one-lost", "$\\cos\\theta = -1$ gives a solution too."), (eqs("\\frac{\\pi}{6}", "\\pi", v="\\theta"), "arith", "Check the angle whose cosine is $\\frac{1}{2}$."), (eqs("\\frac{\\pi}{3}", "0", v="\\theta"), "arith", "At $\\theta = 0$ the cosine is $1$, not $-1$.")]
        sub, last, ck = "\\cos\\theta", "$\\cos\\theta = \\frac{1}{2}$ gives $\\theta = \\frac{\\pi}{3}$, and $\\cos\\theta = -1$ gives $\\theta = \\pi$. The cosine is never equal to $2$.", ["cos(pi/3)", "cos(pi)"]
    fz = "".join(fac(r) if Q(r).q == 1 else f"({poly([2, -2 * r])})" for r in sorted((r1, r2, r3), key=lambda t: (t != known, t)))
    return E(f"It is given that $({poly([1, -known])})$ is a factor of $P(x) = {poly(P)}$. Hence solve ${eq}${tail}. Give exact values.", ans, wr,
             f"$P(x) = {fz}$, and the equation is $P({sub}) = 0$. {last}",
             f"Factorise $P(x)$ completely. What has taken the place of $x$ in the equation?", [*[f"Eq({ps(P)}.subs(x, {c}), 0)" for c in ck], f"Eq({ps(P)}.subs(x, {known}), 0)", f"Eq(solveset({ps(P)}, x), FiniteSet({','.join(S(r) for r in (r1, r2, r3))}))"])


@H.kind("multi-step", 2, [(2, 2, 3), (1, 3, 2), (-2, -5, 1)])
def _(h, p, q):
    N = [1, p - 2 * h, h * h - p * h + q * q]
    lo, hi = p - 2 * q, p + 2 * q
    K = lambda *c: iv(*c, v="k")
    return E(f"The function $f$ is defined by $f(x) = \\frac{{{poly(N)}}}{{{poly([1, -h])}}}$, $x \\neq {h}$. Find the values of $k$ for which the equation $f(x) = k$ has no real solutions. Give your answer as an inequality.", K(("(", lo, hi, ")")),
             [(K((None, None, lo, ")"), ("(", hi, None, None)), "outside", "For these values the discriminant is positive, so there are two real solutions."), (K(("[", lo, hi, "]")), "ends", "At the end values the discriminant is zero, so there is one real solution."), (K((None, None, hi, ")")), "one-lost", "For very negative values of $k$ the equation has two real solutions.")],
             f"${poly(N)} = k({poly([1, -h])})$ gives $x^2 - (k {sg(2 * h - p)})x + ({h}k {sg(N[2])}) = 0$. The discriminant is $k^2 {sg(-2 * p)}k {sg(p * p - 4 * q * q)} = (k {sg(-lo)})(k {sg(-hi)})$. It is negative for ${lo} < k < {hi}$. The graph shows the same gap between its local maximum and its local minimum.".replace("(1k", "(k").replace("+ 0)", ")").replace("(k + 0)", "k"),
             "Multiply by the denominator and look at the discriminant of the quadratic equation in $x$.", [f"Eq(solveset(discriminant({ps(N)}-y*(x-({h})), x).subs(y, x) < 0, x, S.Reals), Interval.open({lo},{hi}))", f"Ne({ps(N)}.subs(x, {h}), 0)"])


@H.kind("multi-step", 3, [("x^2 - 2kx + (k + 6) = 0$ has two distinct positive real roots", "x**2-2*z*x+z+6", ["x**2-x-6 > 0", "2*x > 0", "x+6 > 0"], [("(", 3, None, None)], [([(None, None, -2, ")"), ("(", 3, None, None)], "one-lost", "The discriminant gives real roots, but they must also be positive. Use their sum and product."), ([("(", 0, None, None)], "one-lost", "This makes the sum positive, but the roots must also be real."), ([("(", -2, 3, ")")], "outside", "For these values the discriminant is negative.")], "The discriminant gives $k^2 - k - 6 > 0$, so $k < -2$ or $k > 3$. The sum $2k$ must be positive, so $k > 0$. The product $k + 6$ is then positive too. Together: $k > 3$."),
                           ("x^2 + 2kx + (5k - 4) = 0$ has two distinct negative real roots", "x**2+2*z*x+5*z-4", ["x**2-5*x+4 > 0", "-2*x < 0", "5*x-4 > 0"], [("(", Q(4, 5), 1, ")"), ("(", 4, None, None)], [([(None, None, 1, ")"), ("(", 4, None, None)], "one-lost", "The discriminant gives real roots, but their product must also be positive."), ([("(", 4, None, None)], "one-lost", "There are also suitable values of $k$ less than $1$."), ([("(", Q(4, 5), None, None)], "one-lost", "The discriminant must also be positive.")], "The discriminant gives $k^2 - 5k + 4 > 0$, so $k < 1$ or $k > 4$. The sum $-2k$ must be negative, so $k > 0$. The product $5k - 4$ must be positive, so $k > \\frac{4}{5}$. Together: $\\frac{4}{5} < k < 1$ or $k > 4$."),
                           ("x^2 + (k - 2)x + (k^2 - k - 6) = 0$ has two real roots of opposite signs", "x**2+(z-2)*x+z**2-z-6", ["x**2-x-6 < 0"], [("(", -2, 3, ")")], [([(None, None, -2, ")"), ("(", 3, None, None)], "outside", "For these values the product of the roots is positive."), ([("[", -2, 3, "]")], "ends", "At the end values one root is zero."), ([("(", -3, 2, ")")], "sign", "Factorise $k^2 - k - 6$ again.")], "Roots of opposite signs have a negative product: $k^2 - k - 6 < 0$, so $(k + 2)(k - 3) < 0$ and $-2 < k < 3$. The discriminant is then positive automatically, because the constant term is negative.")])
def _(s, f, conds, right, wrong, why):
    c = ", ".join(f"solveset({t}, x, S.Reals)" for t in conds)
    return E(f"The equation ${s}. Find the possible values of $k$. Give your answer as an inequality.", iv(*right, v="k"),
             [(iv(*w[0], v="k"), *w[1:]) for w in wrong], why, "The signs of the roots can be seen from their product and their sum. Check also that the roots are real.",
             [f"Eq(Intersection({c}), {ivs(*right)})" if len(conds) > 1 else f"Eq({c}, {ivs(*right)})",
              f"Eq(expand(discriminant({f}, x)-({ {'x**2-2*z*x+z+6': '4*(z**2-z-6)', 'x**2+2*z*x+5*z-4': '4*(z**2-5*z+4)', 'x**2+(z-2)*x+z**2-z-6': '(z-2)**2-4*(z**2-z-6)'}[f]})), 0)"])


@H.kind("multi-step", 3, [((2, -1), (1, 1), 1, "\\le", [("[", 0, 2, "]")], [([("(", -1, 2, "]")], "one-case", "The fraction must also not be less than $-1$."), ([(None, None, 0, "]"), ("[", 2, None, None)], "outside"), ([("(", 0, 2, ")")], "ends")]),
                          ((1, 4), (1, -2), 2, ">", [("(", 0, 2, ")"), ("(", 2, 8, ")")], [([("(", 0, 8, ")")], "pole-in", "The denominator is zero at $x = 2$, so this value must be left out."), ([("(", 2, 8, ")")], "one-case", "The fraction can also be less than $-2$."), ([(None, None, 0, ")"), ("(", 8, None, None)], "outside")]),
                          ((3, 1), (1, -3), 1, "\\ge", [(None, None, -2, "]"), ("[", Q(1, 2), 3, ")"), ("(", 3, None, None)], [([(None, None, -2, "]"), ("[", Q(1, 2), None, None)], "pole-in", "The denominator is zero at $x = 3$, so this value must be left out."), ([(None, None, -2, "]"), ("(", 3, None, None)], "one-case", "The fraction can also be less than or equal to $-1$."), ([("[", -2, Q(1, 2), "]")], "outside")])])
def _(N, D_, c, op, right, wrong):
    cs = "" if c == 1 else c
    o = {"\\le": "<=", "\\ge": ">=", ">": ">"}[op]
    q = [a - c * c * b for a, b in zip(mul(N, N), mul(D_, D_))]
    h = Q(-D_[1], D_[0])
    return E(f"Solve $\\left|\\frac{{{poly(N)}}}{{{poly(D_)}}}\\right| {op} {c}$.", iv(*right), [(iv(*w[0]), *w[1:]) for w in wrong],
             f"For $x \\neq {rat(h)}$ this is $|{poly(N)}| {op} {cs}|{poly(D_)}|$. Both sides are not negative, so we may square: $({poly(N)})^2 {op} {'' if c == 1 else c * c}({poly(D_)})^2$, which gives ${poly(q)} {op} 0$. Its solution, without $x = {rat(h)}$, is {iv(*right)}.",
             f"Multiply by $|{poly(D_)}|$, which is positive for every $x$ except one. Which $x$ must be left out?", [solves(f"Abs({ps(N)}/{ps(D_)}) {o} {c}", *right)])


@H.kind("figure", 3, [(-1, 3, 1), (-2, 0, 2), (-3, 1, -1)])
def _(p, q, a):
    mid = (p + q) // 2
    k = Q(a * (mid - p) * (mid - q))
    y = lambda *c: iv(*c, v="y")
    r = 1 / k
    f = lambda t: abs(a * (t - p) * (t - q))
    if a > 0:
        right, wr = [(None, None, r, "]"), ("(", 0, None, None)], [([("[", r, None, None)], "arith", f"$f(x)$ is at least ${rat(k)}$, but the reciprocal turns the order round for negative numbers."), ([(None, None, r, "]")], "one-lost", "$f(x)$ also takes positive values."), ([("[", k, None, None)], "halfway", "That is the range of $f$ itself.")]
        sgn = "positive"
        why = f"$f(x) = {'' if a == 1 else a}{fac(q) if q == 0 else fac(p)}{fac(p) if q == 0 else fac(q)}$ has the vertex ${pt(mid, k)}$, so $f(x) \\ge {rat(k)}$. For ${rat(k)} \\le f(x) < 0$ the reciprocal is at most ${rat(r)}$. For $f(x) > 0$ it takes every positive value."
    else:
        right, wr = [(None, None, 0, ")"), ("[", r, None, None)], [([(None, None, r, "]")], "arith", f"$f(x)$ is at most ${rat(k)}$, but the reciprocal turns the order round for positive numbers."), ([("[", r, None, None)], "one-lost", "$f(x)$ also takes negative values."), ([(None, None, k, "]")], "halfway", "That is the range of $f$ itself.")]
        sgn = "negative"
        why = f"$f(x) = -{fac(p)}{fac(q)}$ has the vertex ${pt(mid, k)}$, so $f(x) \\le {rat(k)}$. For $0 < f(x) \\le {rat(k)}$ the reciprocal is at least ${rat(r)}$. For $f(x) < 0$ it takes every negative value."
    disc = f"Eq(solveset(({S(Q(p + q) * -a)})**2-4*({a})*({a * p * q}-1/x) >= 0, x, S.Reals), {ivs(*right)})"
    return E(f"The graph of $y = |f(x)|$ is shown, where $f$ is a quadratic function and the coefficient of $x^2$ in $f(x)$ is {sgn}. Find the range of the function $\\frac{{1}}{{f(x)}}$. Give your answer as inequalities in $y$.", y(*right),
             [(y(*w[0]), *w[1:]) for w in wr], why, "First find the least or greatest value of $f$ itself. Which part of the graph was reflected?", [disc],
             fig=gr(f, Y=(-2, 6), points=[(p, 0), (q, 0), (mid, float(abs(k)))]))


@H.kind("multi-step", 3, [(1, -1, ""), (2, -3, ""), (1, 9, " for $x \\ge \\ln 3$")])
def _(a, b, dom):
    c = -4 * a * b
    co = "" if a == 1 else a
    f = lambda s, d=2 * a, k=c, ln=True: f"$f^{{-1}}(x) = {'\\ln\\left(' if ln else ''}\\frac{{x {s} \\sqrt{{x^2 {sg(k)}}}}}{{{d}}}{'\\right)' if ln else ''}$"
    bt = f"{'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}e^{{-x}}"
    why2 = "The minus sign gives a negative number, and $e^x$ is positive." if b < 0 else "For $y > 6$ the minus sign gives a value less than $3$, but $x \\ge \\ln 3$ means $e^x \\ge 3$."
    return E(f"The function $f$ is defined by $f(x) = {co}e^x {bt}${dom}. By writing $y = f(x)$ as a quadratic equation in $e^x$, find $f^{{-1}}(x)$.", f("+"),
             [(f("-"), "wrong-branch", why2), (f("+", ln=False), "halfway", "That is the value of $e^x$. The logarithm is still needed."), (f("+", k=-c), "sign", "Check the sign of the constant under the square root.")],
             f"Multiplying $y = {co}e^x {bt}$ by $e^x$ gives ${co}(e^x)^2 - ye^x {sg(b)} = 0$, so $e^x = \\frac{{y \\pm \\sqrt{{y^2 {sg(c)}}}}}{{{2 * a}}}$. {why2} So $f^{{-1}}(x) = \\ln\\left(\\frac{{x + \\sqrt{{x^2 {sg(c)}}}}}{{{2 * a}}}\\right)$.",
             "Multiply both sides by $e^x$. Then use the quadratic formula for $e^x$.", [f"Eq(simplify({a}*((x+sqrt(x**2+({c})))/{2 * a})**2-x*(x+sqrt(x**2+({c})))/{2 * a}+({b})), 0)"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Longer problems. Start with a small case, a symmetry or a sketch.",
         "Solve unfamiliar problems about functions with the ideas of this unit.",
         "Write down what the condition says, use the structure of the problem, and check the end values separately.")


@Z.kind("multi-step", 2, [(3, 1, 5), (2, -1, 6), (1, 3, 5)])
def _(s, p, n_):
    seq = [Q(2), Q(s)]
    bad = [Q(2), Q(s)]
    while len(seq) <= n_:
        seq.append(s * seq[-1] - p * seq[-2])
        bad.append(s * bad[-1] + p * bad[-2])
    cp = lambda c, t: ("-" if c < 0 else "") + ("" if abs(c) == 1 else str(abs(c))) + t
    rec = f"{cp(s, 'S_{n+1}')} {'-' if p > 0 else '+'} {cp(abs(p), 'S_n')}"
    return E(f"The equation ${poly([1, -s, p])} = 0$ has roots $\\alpha$ and $\\beta$. Let $S_n = \\alpha^n + \\beta^n$. Each root satisfies the equation, so $S_{{n+2}} = {rec}$. Hence find the value of $\\alpha^{n_} + \\beta^{n_}$.", m(seq[n_]),
             [(m(seq[n_ - 1]), "halfway", f"That is $S_{n_ - 1}$. One more step is needed."), (m(Q(s) ** n_), "arith", "A power of a sum is not the sum of the powers."), (m(bad[n_]), "sign", "The sign of the second term in the rule was changed."), (m(seq[n_] + p), "arith")],
             f"$S_0 = 2$ and $S_1 = {s}$. The rule gives " + ", ".join(f"$S_{i} = {rat(seq[i])}$" for i in range(2, n_ + 1)) + ".",
             "What are $S_0$ and $S_1$? Then use the rule step by step.", [f"Eq(expand((({s}+sqrt({s * s - 4 * p}))/2)**{n_}+(({s}-sqrt({s * s - 4 * p}))/2)**{n_}), {seq[n_]})"])


@Z.kind("multi-step", 3, [((1, 3, 1, -1), 1, 2, ([3, 0], "3x"), 2), ((2, 1, 1, -2), 1, 3, ([4, 0], "4x"), 3), ((0, 6, 1, 0), 2, 1, ([1, 0, 0], "x^2"), 2)])
def _(g, a, b, R_, u):
    gu = Q(g[0] * u + g[1], g[2] * u + g[3])
    assert Q(g[0] * gu + g[1], g[2] * gu + g[3]) == u
    Ru, Rv = pv(R_[0], u), pv(R_[0], gu)
    ans = (a * Ru - b * Rv) / (a * a - b * b)
    gt = f"\\frac{{{poly(g[:2])}}}{{{poly(g[2:])}}}"
    h = Q(-g[3], g[2])
    ca, cb = ("" if a == 1 else a), ("" if b == 1 else b)
    other = (a * Rv - b * Ru) / (a * a - b * b)
    return E(f"The function $f$ satisfies ${ca}f(x) + {cb}f\\left({gt}\\right) = {R_[1]}$ for all real $x \\neq {rat(h)}$. Find $f({u})$.", m(ans),
             [(m(other), "swapped", f"That is $f({rat(gu)})$."), (m(Ru / (a + b)), "arith", f"This treats $f({u})$ and $f({rat(gu)})$ as equal. They are two different unknowns."), (m(Ru), "halfway", f"That is the right side at $x = {u}$."), (m(-ans), "sign")],
             f"At $x = {u}$ the fraction is ${rat(gu)}$, and at $x = {rat(gu)}$ it is ${u}$ again. So ${ca}f({u}) + {cb}f({rat(gu)}) = {rat(Ru)}$ and ${ca}f({rat(gu)}) + {cb}f({u}) = {rat(Rv)}$. Solving these two equations gives $f({u}) = {rat(ans)}$.",
             f"Substitute $x = {u}$. Then substitute the value that the fraction has there.", [f"Eq(solve([{a}*x+{b}*y-({S(Ru)}), {a}*y+{b}*x-({S(Rv)})], [x, y])[x], {S(ans)})", f"Eq({ps(g[:2])}.subs(x, {u})/{ps(g[2:])}.subs(x, {u}), {S(gu)})", f"Eq({ps(g[:2])}.subs(x, {S(gu)})/{ps(g[2:])}.subs(x, {S(gu)}), {u})"])


@Z.kind("figure", 3, [(4, 2), (6, 2), (-4, 3)])
def _(h, c):
    mm = Q(-c, h)
    right = ("[", -1, mm, ")") if h > 0 else ("(", mm, 1, "]")
    fl = {"[": "(", "(": "[", "]": ")", ")": "]"}
    M_ = lambda *p: iv(*p, v="m")
    e = 1 if h < 0 else -1
    wide = ("(", -1, 1, ")")
    big_ = (None, None, mm, ")") if h > 0 else ("(", mm, None, None)
    return E(f"The graph of $y = |x {sg(-h)}|$ is shown, together with the point $P(0,\\ {c})$. A line through $P$ has gradient $m$. Find the values of $m$ for which the equation $|x {sg(-h)}| = mx + {c}$ has no solutions. Give your answer as an inequality.", M_(right),
             [(M_(("(", right[1], right[2], ")")), "ends", f"When $m = {e}$ the line is parallel to one arm of the graph. Does it meet the graph?"), (M_(big_), "one-lost", f"When the line is steeper than an arm of the graph, it meets that arm on the other side of $P$."), (M_(("[", right[1], right[2], "]")), "ends", "One of the end values gives the line through the vertex, which meets the graph."), (M_(wide), "arith", "The line must also pass below the vertex.")],
             f"The line must pass below the vertex ${pt(h, 0)}$: ${h}m + {c} < 0$, so $m {'<' if h > 0 else '>'} {rat(mm)}$. If the line is steeper than the arm with gradient ${e}$, it meets that arm on the other side of $P$, so $m {'\\ge' if h > 0 else '\\le'} {e}$. For $m = {e}$ the line is parallel to this arm and below it.",
             "Turn the line about $P$. When does it pass through the vertex, and when is it parallel to an arm?",
             [f"Eq({h}*({S(mm)})+{c}, 0)", f"Eq(solveset(Abs(x-({h}))-(({S((mm + e) / 2)})*x+{c}), x, S.Reals), EmptySet)", f"Eq(solveset(Abs(x-({h}))-(({e})*x+{c}), x, S.Reals), EmptySet)", f"Ne(solveset(Abs(x-({h}))-(({S(Q(5 * e, 4))})*x+{c}), x, S.Reals), EmptySet)"],
             fig=gr(lambda t: abs(t - h), (-8, 8), (-2, 8), n=320, points=[(0, c, "P")]))


@Z.kind("reverse", 3, [(12, 1, 1, "(x - 1)^2"), (9, 1, -1, "(x + 1)^2"), (10, 2, 1, "(x - 1)^2")])
def _(n_, d, u, sq):
    c = Q(-n_ * u ** (n_ - 1), d * u ** (d - 1))
    b = -(u ** n_) - c * u ** d
    f = lambda s, t: f"$a = {rat(s)},\\ b = {rat(t)}$"
    ax = "ax" if d == 1 else "ax^2"
    dx = "a" if d == 1 else "2ax"
    return E(f"The polynomial $P(x) = x^{{{n_}}} + {ax} + b$ is divisible by ${sq}$. Find the values of $a$ and $b$.", f(c, b),
             [(f(-1 if u ** (n_ - d) == 1 else 1, 0), "one-lost", f"This makes $P({u}) = 0$ only. A squared factor needs a second condition."), (f(-c, -(u ** n_) + c * u ** d), "sign"), (f(c, -b), "sign"), (f(b, c), "swapped")],
             f"If $P(x) = {sq}Q(x)$, then $P({u}) = 0$ and also $P'({u}) = 0$. $P'(x) = {n_}x^{{{n_ - 1}}} + {dx}$, so $a = {rat(c)}$. Then $P({u}) = 0$ gives $b = {rat(b)}$.",
             "Differentiate $P(x) = " + sq + "Q(x)$. What is the derivative at the repeated root?", [f"Eq(rem(x**{n_}+({c})*x**{d}+({b}), (x-({u}))**2, x), 0)"])


@Z.kind("conceptual", 3, [("x^2 - 5x + k", 2, "x**2-5*x+z", 6, "<", ("$k < \\frac{25}{4}$", "arith", "This condition makes $f(x) = 0$ possible. The function must take every other value too.")),
                          ("x^2 + 3x + k", -1, "x**2+3*x+z", 2, "<", ("$k < \\frac{9}{4}$", "arith", "This condition makes $f(x) = 0$ possible. The function must take every other value too.")),
                          ("2x^2 + kx - 9", 3, "2*x**2+z*x-9", -3, "<", ("$k < 3$", "sign", "Solve the inequality for $k$ again."))])
def _(N, h, ns, k, op, third):
    lhs = {"6": "k - 6", "2": "k - 2", "-3": "3k + 9"}[str(k)]
    return E(f"The function $f$ is defined by $f(x) = \\frac{{{N}}}{{{poly([1, -h])}}}$, $x \\neq {h}$, where $k$ is a constant. Find the values of $k$ for which the range of $f$ is the set of all real numbers. Give your answer as an inequality.", f"$k < {k}$",
             [(f"$k \\le {k}$", "ends", f"When $k = {k}$ the fraction simplifies to a line with one point missing, so one value is missing."), (f"$k > {k}$", "outside", "For these values the graph has a local maximum and a local minimum with a gap between them."), third],
             f"Dividing gives $f(x)$ as a linear expression plus $\\frac{{r}}{{{poly([1, -h])}}}$, where $r = {lhs}$. If $r > 0$ there is a gap between the two branches. If $r = 0$ the graph is a line with one point missing. If $r < 0$ both branches rise from $-\\infty$ to $\\infty$, so every value is taken. So ${lhs} < 0$ and $k < {k}$.",
             "Divide first. How does the sign of the remainder change the shape of the graph?", [f"Eq(solve(({ns}).subs(x, {h}), z)[0], {k})", f"({ns}).subs(x, {h}).subs(z, {k - 1}) < 0", f"Eq(solveset(discriminant(({ns}).subs(z, {k - 1})-y*(x-({h})), x).subs(y, x) >= 0, x, S.Reals), S.Reals)"])


PARTS = [A, B, C, D, E_, F_, G, H, Z]
