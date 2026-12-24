# -*- coding: utf-8 -*-
"""IB AA HL · Number & Algebra, the additional higher level content (English only).

Skill: count with conditions, expand with rational powers, split fractions,
work with complex numbers in all three forms, use De Moivre's theorem and
conjugate roots, reason by induction and contradiction, and decide how many
solutions a linear system has.
What goes wrong: order counted when it does not matter, the inner coefficient
not raised to the power, an argument in the wrong quadrant or out of range,
one root found instead of n, a conjugate root forgotten, 0 = 0 read as "no
solutions".
Can do it: move between forms to pick the one that saves work, and work back
from a condition to the unknown constant.
"""
import math
from itertools import permutations
from math import comb, factorial, perm

import sympy as sp

from bank_kit import WHY, E, Part, Q, ang, big, br, circle, curve, geo_fig, lin, plane, polygon, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "number-and-algebra", "ibhl-na"
TITLE = "Number & Algebra (AHL)"
BLURB = "Counting with conditions, the binomial theorem for rational powers, partial fractions, complex numbers in Cartesian, modulus-argument and Euler form, De Moivre's theorem, conjugate roots, proof, and systems of three equations."
MASTERY = {
    "skill": "Count, expand, split fractions, use complex numbers in every form, follow a proof and solve systems of three linear equations.",
    "mistakes": [
        "Counting the order of a selection when the order does not matter.",
        "Expanding $(1+3x)^{-2}$ without raising the $3$ to the same power as $x$.",
        "Finding an argument with $\\arctan$ and not checking the quadrant.",
        "Giving one root of $z^n = w$ instead of all $n$ roots.",
        "Forgetting that a polynomial with real coefficients has the conjugate root too.",
        "Reading $0 = 0$ at the end of an elimination as “no solutions”.",
    ],
    "canDo": "Find an unknown constant from a condition, move between the forms of a complex number to save work, and join two of these topics in one solution.",
}
WHY.update({
    "conjugate": "The sign of the imaginary part is wrong.",
    "sign": "A sign was lost in the working.",
    "opposite": "This number lies on the opposite side of the origin.",
    "swapped": "The two values are in the wrong order.",
    "modulus-only": "This is only the modulus. The argument matters too.",
})
r2, r3 = sp.sqrt(2), sp.sqrt(3)
I = sp.I


# --- helpers ---------------------------------------------------------------
def mono(v):
    """A rational number or one surd term, in LaTeX."""
    v = sp.nsimplify(v)
    if v.is_Rational:
        return big(v) if v.q == 1 else rat(v)
    return sp.latex(v).replace(" \\sqrt", "\\sqrt").replace("- ", "-")


def L(v):
    """A real number a + b sqrt(n), rational part first."""
    v = sp.expand(sp.radsimp(sp.sympify(v)))
    if not v.is_Add:
        return mono(v)
    a, b = v.as_coeff_Add()
    s = mono(b)
    return f"{mono(a)} - {s[1:]}" if s.startswith("-") else f"{mono(a)} + {s}"


def C(z):
    """a + bi in LaTeX."""
    a, b = (sp.expand(t) for t in sp.expand(sp.sympify(z), complex=True).as_real_imag())
    if b == 0:
        return L(a)
    if b.is_Add:
        t, neg = f"({L(b)})i", False
    else:
        s = mono(b)
        neg = s.startswith("-")
        s = s.lstrip("-")
        t = ("" if s == "1" else s) + "i"
    if a == 0:
        return ("-" if neg else "") + t
    return f"{f'({L(a)})' if a.is_Add else L(a)} {'-' if neg else '+'} {t}"


def cb(z):
    """C(z) in brackets when it has two terms or a minus."""
    s = C(z)
    return f"({s})" if " " in s or s.startswith("-") else s


def pa(q):
    """q times pi."""
    q = Q(q)
    if q == 0:
        return "0"
    s = "\\pi" if abs(q.p) == 1 else f"{abs(q.p)}\\pi"
    return ("-" if q < 0 else "") + (s if q.q == 1 else f"\\frac{{{s}}}{{{q.q}}}")


def eu(r, q):
    """r e^{q pi i}."""
    q = Q(q)
    s = ("-" if q < 0 else "") + ("" if abs(q.p) == 1 else str(abs(q.p))) + "\\pi i" + ("" if q.q == 1 else f"/{q.q}")
    return ("" if r == 1 else L(r)) + f"e^{{{s}}}"


def wr(q):
    """The principal argument, as a multiple of pi, in (-1, 1]."""
    q = Q(q)
    while q > 1:
        q -= 2
    while q <= -1:
        q += 2
    return q


def cis(q):
    q = Q(q)
    return sp.cos(q * sp.pi) + I * sp.sin(q * sp.pi)


def tup(*v):
    return "(" + ",\\ ".join(v) + ")"


def T(*v):
    """An ordered pair or triple of rationals, with its dollars."""
    return "$" + tup(*map(rat, v)) + "$"


def N(st, key, wrong, why, hint, check, fig=None, f=L):
    """E for one value: key and wrong are numbers, or ready strings."""
    g = lambda v: v if isinstance(v, str) else f"${f(v)}$"
    return E(st, g(key), [(g(w[0]), *w[1:]) for w in wrong], why, hint, check, fig)


def near(a, b):
    """A sympy check for two exact expressions, numerically."""
    return f"Abs(N(({a})-({b}), 30)) < Rational(1, 10**15)"


def poly(cs, x="x"):
    """A polynomial from its coefficients, highest power first; a string is an unknown coefficient."""
    out, n = "", len(cs) - 1
    for j, c in enumerate(cs):
        p = n - j
        v = "" if p == 0 else x if p == 1 else f"{x}^{p}"
        if isinstance(c, str):
            s, neg = c + v, False
        else:
            c = Q(c)
            if c == 0:
                continue
            neg, c = c < 0, abs(c)
            s = v if c == 1 and v else rat(c) + v
        out = (("-" if neg else "") + s) if not out else out + (" - " if neg else " + ") + s
    return out


def bi(n, r):
    return f"\\binom{{{n}}}{{{r}}}"


def root(p, x="x"):
    """The factor with root p."""
    return x if p == 0 else f"{x} {sg(-Q(p))}"


def circ(cx, cy, r, k=72):
    return [(round(cx + r * math.cos(2 * math.pi * j / k), 4), round(cy + r * math.sin(2 * math.pi * j / k), 4)) for j in range(k + 1)]


# ---------------------------------------------------------------- A
A = Part("A", 1, "Arrangements and selections", "Decide first whether the order matters. Then count.",
         "Count arrangements and selections and work back from a count to the number of objects.",
         "$^nP_r = \\frac{n!}{(n-r)!}$ counts ordered arrangements and $\\binom{n}{r}$ counts selections without order.")


@A.kind("direct", 1, [("A club has $9$ members. It elects a president, a secretary and a treasurer. Nobody can hold two posts. Find the number of possible results.", 9, 3),
                      ("In a race with $12$ runners, the first three receive a gold, a silver and a bronze medal. There are no ties. Find the number of ways in which the medals can be given.", 12, 3),
                      ("A band knows $8$ songs. For a short concert it plays $4$ different songs, one after another. Find the number of possible programmes, if the order of the songs matters.", 8, 4)])
def _(st, n, r):
    v = perm(n, r)
    return N(st, v, [(comb(n, r), "order-ignored", "This counts selections. Here a different order gives a different result."),
                     (n**r, "repetition", "This allows the same one to be taken more than once."),
                     (factorial(r), "order-only", f"This only arranges ${r}$ objects that are already chosen."), (n * r, "added-not-multiplied", "The numbers of possibilities at each step have to be multiplied.")],
             f"The order matters, so the number is $^{{{n}}}P_{{{r}}} = {' \\cdot '.join(str(n - j) for j in range(r))} = {big(v)}$.",
             "Does the result change if the same ones are taken in a different order?", [f"Eq(factorial({n})/factorial({n}-{r}), {v})"])


@A.kind("reverse", 2, [("In a chess club, every player plays every other player exactly once. There are $66$ games. Find the number of players.", 66, 12, 2, "game"),
                       ("At a meeting, every person shakes hands exactly once with every other person. There are $105$ handshakes. Find the number of people.", 105, 15, 2, "handshake"),
                       ("On the last day of a course, every student gives one card to every other student. Altogether $182$ cards are given. Find the number of students.", 182, 14, 1, "card")])
def _(st, m, n, d, w):
    ex = f"\\frac{{n(n-1)}}{{2}} = {m}" if d == 2 else f"n(n-1) = {m}"
    q = f"n^2 - n - {m * d} = 0"
    return N(st, n, [(n - 1, "off-by-one", "This is the number of other people for each person."), (1 - n, "negative-root", "This is the other root of the quadratic equation. A number of people cannot be negative."),
                     (2 * m, "double-count", f"Each {w} involves two people, but the same person is counted many times here.")],
             (f"Each {w} is a pair of people without order" if d == 2 else "Each card is an ordered pair, a giver and a receiver") + f", so ${ex}$. Then ${q}$, which gives $(n - {n})(n + {n - 1}) = 0$ and $n = {n}$.",
             f"Write the number of {w}s in terms of $n$. Does the order of the two people matter?", [f"Eq(ff({n}, 2)/{d}, {m})"])


@A.kind("conceptual", 2, [(10, 4), (8, 5), (9, 3)])
def _(n, r):
    p, c = perm(n, r), comb(n, r)
    return N(f"It is given that $^nP_r = {p}$ and $\\binom{{n}}{{r}} = {c}$. Find the value of $r$.", r,
             [(p // c, "stops-early", "This is the quotient of the two numbers, which is $r!$ and not $r$."), (r - 1, "off-by-one", f"${r - 1}! = {factorial(r - 1)}$, which is not the quotient of the two numbers."),
              (n, "wrong-letter", "This is the value of $n$."), (r + 1, "off-by-one", f"${r + 1}! = {factorial(r + 1)}$, which is not the quotient of the two numbers.")],
             f"Every selection of $r$ objects can be arranged in $r!$ ways, so $^nP_r = r! \\cdot \\binom{{n}}{{r}}$. Then $r! = \\frac{{{p}}}{{{c}}} = {p // c}$ and $r = {r}$.",
             "Divide the first number by the second. What does the quotient count?", [f"Eq(factorial({r}), Rational({p}, {c}))", f"Eq(binomial({n}, {r}), {c})"])


@A.kind("reverse", 2, [8, 10, 12])
def _(n):
    m = n * (n + 1)
    return N(f"Find the positive integer $n$ for which $\\frac{{(n+1)!}}{{(n-1)!}} = {m}$.", n,
             [(n + 1, "other-factor", "This is the larger factor $n + 1$, not $n$."), (-n - 1, "negative-root", "This solves the quadratic equation, but $n$ must be positive."),
              (m // 2, "wrong-cancel", "The quotient is $n(n+1)$, not $2n$.")],
             f"$(n+1)! = (n+1) \\cdot n \\cdot (n-1)!$, so the quotient is $n(n+1) = {m}$. Then $(n - {n})(n + {n + 1}) = 0$ and $n = {n}$.",
             "Write $(n+1)!$ as a product that contains $(n-1)!$.", [f"Eq(factorial({n}+1)/factorial({n}-1), {m})"])


@A.kind("reverse", 2, [(14, 2, 5), (20, 3, 4), (17, 2, 2)])
def _(n, a, b):
    k1, k2 = Q(b, a - 1), Q(n - b, a + 1)
    assert k1.q == k2.q == 1 and k1 != k2
    lo, hi = sorted((k1, k2))
    f = lambda *v: "$" + "$ or $".join(f"k = {t}" for t in v) + "$"
    return E(f"Find both values of $k$ for which ${bi(n, f'{a}k')} = {bi(n, f'k + {b}')}$.", f(lo, hi),
             [(f(k1), "one-solution", "The two lower numbers can be equal, but they can also add up to the upper number."), (f(k2), "one-solution", "The two lower numbers can also be equal."),
              (f(a * lo, a * hi), "stops-early", f"These are the values of ${a}k$, not of $k$.")],
             f"Either ${a}k = k + {b}$, so $k = {k1}$, or, because $\\binom{{n}}{{r}} = \\binom{{n}}{{n-r}}$, ${a}k + k + {b} = {n}$, so $k = {k2}$.",
             "When are two numbers in the same row of Pascal's triangle equal?", [f"Eq(binomial({n}, {a}*{k1}), binomial({n}, {k1}+{b}))", f"Eq(binomial({n}, {a}*{k2}), binomial({n}, {k2}+{b}))"])


# ---------------------------------------------------------------- B
B = Part("B", 2, "Counting with conditions", "Split into separate cases, or count everything and take away what is not allowed.",
         "Count arrangements and selections that must satisfy a condition.",
         "Separate cases are added. For “at least one”, it is often quicker to subtract the cases that are not allowed.")


@B.kind("direct", 1, [(5, 8, 4, "teachers", "students"), (4, 7, 4, "doctors", "nurses"), (6, 6, 5, "designers", "engineers")])
def _(a, b, r, x, y):
    t = comb(a + b, r)
    v = t - comb(a, r) - comb(b, r)
    return N(f"A committee of ${r}$ people is formed from ${a}$ {x} and ${b}$ {y}. Both groups must be represented. Find the number of possible committees.", v,
             [(t, "no-condition", "This counts every committee, also those with people from only one group."), (t - comb(b, r), "one-case", f"Committees with only {x} are still counted."),
              (a * b * comb(a + b - 2, r - 2), "overcount", f"Taking one of the {x} and one of the {y} first counts the same committee several times."), (comb(a, r) + comb(b, r), "complement", "These are the committees that are not allowed.")],
             f"There are ${bi(a + b, r)} = {t}$ committees. ${bi(a, r)} = {comb(a, r)}$ of them have only {x} and ${bi(b, r)} = {comb(b, r)}$ have only {y}. The answer is ${t} - {comb(a, r)} - {comb(b, r)} = {v}$.",
             "Which committees are not allowed? Count those.", [f"Eq(binomial({a}+{b}, {r}) - binomial({a}, {r}) - binomial({b}, {r}), {v})", "Eq(" + "+".join(f"binomial({a},{j})*binomial({b},{r - j})" for j in range(1, r)) + f", {v})"])


@B.kind("multi-step", 2, [(5, 3, "novels", "poetry books"), (4, 3, "maths books", "dictionaries"), (6, 2, "comics", "atlases")])
def _(m, p, x, y):
    v = factorial(m) * perm(m + 1, p)
    al = factorial(m + 1) * factorial(p)
    return N(f"${m}$ different {x} and ${p}$ different {y} are placed in a row on a shelf. No two {y} stand next to each other. Find the number of possible arrangements.", v,
             [(factorial(m + p) - al, "one-case", f"This only removes the arrangements in which all ${p}$ {y} are together. Two of them can still be next to each other."),
              (al, "complement", f"This counts the arrangements with all the {y} together."), (factorial(m) * comb(m + 1, p), "order-ignored", f"The {y} are different, so their order in the gaps matters."),
              (factorial(m) * factorial(p), "gaps-not-chosen", f"The places for the {y} have to be counted too."), (factorial(m + p), "no-condition", "This counts all arrangements, without the condition.")],
             f"Arrange the {x}: ${m}! = {factorial(m)}$ ways. They make ${m + 1}$ gaps, counting both ends. Put the {y} into different gaps, in order: $^{{{m + 1}}}P_{{{p}}} = {perm(m + 1, p)}$ ways. The product is ${big(v)}$.",
             f"Place the {x} first. Where can the {y} go?", [f"Eq(factorial({m})*factorial({m}+1)/factorial({m}+1-{p}), {v})"])


@B.kind("figure", 2, [(5, 3, 2, 1, "Nurlan"), (4, 4, 2, 2, "Amina"), (6, 3, 4, 1, "Lucas")])
def _(w, h, c, d, who):
    t, p = comb(w + h, w), comb(c + d, c)
    q = comb(w - c + h - d, w - c)
    v = t - p * q
    return N(f"The lines of the grid are streets. {who} walks from $A$ to $B$ along the streets, going only to the right or up. The junction $C$ is closed. Find the number of possible routes.", v,
             [(t, "no-condition", "This counts all routes, also those that pass through $C$."), (p * q, "complement", "These are the routes that pass through $C$."),
              (t - p, "one-case", "Each way to reach $C$ can be continued to $B$ in several ways."), (t - p - q, "added-not-multiplied", "The ways to reach $C$ and the ways to continue from $C$ must be multiplied.")],
             f"All routes: ${bi(w + h, h)} = {t}$. Through $C$: ${bi(c + d, d)} \\cdot {bi(w - c + h - d, h - d)} = {p} \\cdot {q} = {p * q}$. The answer is ${t} - {p * q} = {v}$.",
             "Count all routes first. Then count the routes that pass through $C$.", [f"Eq(binomial({w + h}, {h}) - binomial({c + d}, {d})*binomial({w + h - c - d}, {h - d}), {v})"],
             plane(x=(0, w), y=(0, h), bare=True, points=[(0, 0, "A"), (w, h, "B"), (c, d, "C")]))


@B.kind("multi-step", 2, [(5, 4, 5, "divisible by $5$", "four"), (6, 3, 2, "even", "three"), (5, 4, 2, "even", "four")])
def _(mx, ln, dv, prop, word):
    n = mx + 1
    v = sum(1 for p in permutations(range(n), ln) if p[0] and p[-1] % dv == 0)
    ends = [e for e in range(1, n) if e % dv == 0]
    z = perm(n - 1, ln - 1)
    one = (n - 2) * perm(n - 2, ln - 2)
    assert v == z + len(ends) * one
    return N(f"The digits ${',\\ '.join(map(str, range(n)))}$ are used to make {word}-digit numbers. No digit is used twice, and a number cannot begin with $0$. How many of these numbers are {prop}?", v,
             [((len(ends) + 1) * z, "leading-zero", "This also counts numbers that begin with $0$."), (z, "one-case", "This counts only the numbers that end in $0$."), (len(ends) * one, "one-case", "The numbers that end in $0$ are missing."),
              ((n - 1) * z, "no-condition", "This does not use the condition on the last digit.")],
             f"Last digit $0$: ${' \\cdot '.join(str(n - 1 - j) for j in range(ln - 1))} = {z}$ numbers. Last digit {' or '.join(['$' + ', '.join(map(str, ends[:-1])) + '$', f'${ends[-1]}$']) if len(ends) > 1 else f'${ends[0]}$'}: the first digit cannot be $0$, so there are ${len(ends)} \\cdot {' \\cdot '.join(map(str, [n - 2] + [n - 2 - j for j in range(ln - 2)]))} = {len(ends) * one}$. Together ${v}$.",
             "Treat a last digit of $0$ as a separate case.", [f"Eq(ff({n - 1}, {ln - 1}) + {len(ends)}*{n - 2}*ff({n - 2}, {ln - 2}), {v})"])


@B.kind("conceptual", 2, [(8, 4, 2, "Eight students are divided into two groups of four", "for a discussion"), (9, 3, 3, "Nine tourists are divided into three groups of three", "for a walk"), (10, 5, 2, "Ten players are divided into two teams of five", "for a practice game")])
def _(n, g, k, st, why_):
    m = factorial(n) // factorial(g)**k
    v = m // factorial(k)
    s = " \\cdot ".join(bi(n - g * j, g) for j in range(k))
    grp = "teams" if n == 10 else "groups"
    return N(f"{st} {why_}. The {grp} have no names or numbers. Find the number of ways to do this.", v,
             [(m, "overcount", f"This treats the {grp} as if they were numbered. Exchanging whole {grp} gives nothing new."), (comb(n, g), "one-case", f"This only selects one of the {grp}."),
              (m * factorial(k), "wrong-direction", f"The order of the {grp} does not matter, so divide by ${k}!$ and do not multiply."), (perm(n, g), "order-ignored", f"The order inside a {grp[:-1]} does not matter.")],
             f"With numbered {grp} there are ${s} = {big(m)}$ ways. The ${k}$ {grp} can be exchanged in ${k}! = {factorial(k)}$ ways, so the number is $\\frac{{{big(m)}}}{{{factorial(k)}}} = {v}$.",
             f"First imagine that the {grp} are numbered. How often is the same division counted?", [f"Eq(factorial({n})/(factorial({g})**{k}*factorial({k})), {v})"])


@B.kind("figure", 2, [(4, 5), (3, 6), (5, 5)])
def _(a, b):
    v = comb(a, 2) * b + comb(b, 2) * a
    P_ = lambda k, y: [(3 - (k - 1) / 2 + j, y) for j in range(k)]
    return N(f"${a}$ points lie on one line and ${b}$ points lie on a parallel line, as shown. Find the number of triangles whose vertices are three of these points.", v,
             [(comb(a + b, 3), "no-condition", "Three points on the same line do not make a triangle."), (comb(a, 2) * b, "one-case", "The triangles with two vertices on the other line are missing."),
              (comb(a, 2) * comb(b, 2), *(("one-case", f"The triangles with two vertices on the line with ${a}$ points are missing.") if comb(a, 2) == a else ("wrong-model", "This takes two points from each line, which is four points."))), (a * b, "wrong-model", "This takes one point from each line, which is only two points.")],
             f"Two points on the first line and one on the second: ${bi(a, 2)} \\cdot {b} = {comb(a, 2) * b}$. One on the first and two on the second: ${a} \\cdot {bi(b, 2)} = {comb(b, 2) * a}$. Together ${v}$.",
             "How many of the three vertices can lie on the same line?", [f"Eq(binomial({a + b}, 3) - binomial({a}, 3) - binomial({b}, 3), {v})"],
             plane(x=(0, 6), y=(0, 3), bare=True, points=P_(a, 2.5) + P_(b, 0.5), paths=[[(0, 2.5), (6, 2.5)], [(0, 0.5), (6, 0.5)]]))


# ---------------------------------------------------------------- C
Cc = Part("C", 2, "The binomial theorem for rational powers", "Write the expression as a power of one plus something small, and keep that something in brackets.",
          "Expand powers with a negative or fractional exponent and say where the expansion is valid.",
          "$(1+u)^n = 1 + nu + \\frac{n(n-1)}{2!}u^2 + \\cdots$ for $|u| < 1$.")


def pw(n):
    n = Q(n)
    return str(n.p) if n.q == 1 else ("-" if n < 0 else "") + f"{abs(n.p)}/{n.q}"


def bx(c, d):
    """(c + dx) in brackets."""
    s = "x" if abs(d) == 1 else f"{abs(d)}x"
    return f"({c} {'-' if d < 0 else '+'} {s})"


def b2(n):
    return Q(n) * (Q(n) - 1) / 2


@Cc.kind("direct", 1, [(3, -2, Q(-1, 2)), (5, 4, Q(1, 3)), (2, -7, -3)])
def _(c, d, n):
    k = Q(c, abs(d))
    return N(f"The expansion of ${bx(c, d)}^{{{pw(n)}}}$ in ascending powers of $x$ is valid for $|x| < k$. Write down the greatest possible value of $k$.", k,
             [(1, "validity-habit", f"The condition is on the whole term after the $1$, here ${rat(Q(d, c))}x$, not on $x$ alone."), (1 / k, "flipped", "The fraction is upside down. Solve the inequality for $|x|$."),
              (c, "inner-coefficient", f"The coefficient ${d}$ of $x$ has not been used."), (Q(1, abs(d)), "factor-not-taken-out", f"The ${c}$ has to be taken out of the bracket first.")],
             f"${bx(c, d).removeprefix('(').removesuffix(')')} = {c}\\left(1 {sg(Q(d, c))}x\\right)$, so we need $\\left|{rat(Q(d, c))}x\\right| < 1$. This gives $|x| < {rat(k)}$.",
             f"Take ${c}$ out of the bracket so that the bracket begins with $1$.", [f"Eq(solve({abs(d)}*x/{c} - 1, x)[0], {k})"])


@Cc.kind("reverse", 2, [(-2, 4), (-3, 3), (Q(1, 2), 4)])
def _(n, a):
    c = b2(n) * a * a
    return N(f"In the expansion of $(1 + ax)^{{{pw(n)}}}$ in ascending powers of $x$, the coefficient of $x^2$ is ${rat(c)}$. Given that $a > 0$, find the value of $a$.", a,
             [(a * a, "stops-early", "This is $a^2$. Take the square root."), (Q(c) / Q(n), "wrong-term", "This uses the coefficient of $x$, which is $na$."), (a / r2, "factorial-lost", "The coefficient of $x^2$ has $2!$ in the denominator."),
              (-a, "sign", "The question says that $a$ is positive.")],
             f"The coefficient is $\\frac{{n(n-1)}}{{2!}}a^2$ with $n = {rat(n)}$, which is ${rat(b2(n))}a^2$. From ${rat(b2(n))}a^2 = {rat(c)}$ we get $a^2 = {a * a}$ and $a = {a}$.",
             "Write the third term of the expansion with $ax$ in brackets.", [f"Eq(series((1+{a}*x)**({n}), x, 0, 3).removeO().coeff(x, 2), {c})"])


@Cc.kind("multi-step", 2, [(9, -4, Q(1, 2), 3), (8, 3, Q(1, 3), 2), (4, 1, Q(-1, 2), Q(1, 2))])
def _(c, d, n, o):
    u = Q(d, c)
    v = o * b2(n) * u * u
    return N(f"Find the coefficient of $x^2$ in the expansion of ${bx(c, d)}^{{{pw(n)}}}$ in ascending powers of $x$.", v,
             [(b2(n) * u * u, "factor-lost", f"Taking ${c}$ out of the bracket leaves the factor ${c}^{{{pw(n)}}} = {rat(o)}$ in front."), (o * b2(n) * d * d, "inner-not-divided", f"When ${c}$ is taken out, the coefficient of $x$ in the bracket is divided by ${c}$."),
              (o * b2(n) * u, "inner-not-squared", f"The whole term ${rat(u)}x$ has to be squared, not only $x$."), (-v, "sign")],
             f"${bx(c, d)}^{{{pw(n)}}} = {rat(o)}\\left(1 {sg(u)}x\\right)^{{{pw(n)}}}$. The term in $x^2$ is ${rat(o)} \\cdot {br(b2(n))} \\cdot \\left({rat(u)}x\\right)^2$, so the coefficient is ${rat(v)}$.",
             f"First write the bracket as ${c}$ times a bracket that begins with $1$.", [f"Eq(diff(({c}+({d})*x)**({n}), x, 2).subs(x, 0)/2, {v})"])


@Cc.kind("modelling", 2, [(2, "-0.01", "0.98", "0.7"), (5, "-0.016", "0.968", "0.44"), (6, "-0.02", "0.96", "0.4")])
def _(m, x, s, k):
    X_, K = Q(x), Q(k)
    assert 1 + 2 * X_ == Q(s) == m * K * K
    v = (1 + X_ - X_**2 / 2) / K
    f = lambda t: f"${sp.N(t, 5)}$"
    mid = str(sp.N(v * K, 8)).rstrip("0")
    assert abs(float(v) - math.sqrt(m)) < 5e-5
    return N(f"It is given that $\\sqrt{{{s}}} = {k}\\sqrt{{{m}}}$. Use the first three terms of the expansion of $(1 + 2x)^{{1/2}}$ with $x = {x}$ to find an approximation for $\\sqrt{{{m}}}$. Give your answer correct to 5 significant figures.", f(v),
             [(f((1 + X_) / K), "too-few-terms", "This uses only the first two terms."), (f((1 - X_ - X_**2 / 2) / K), "sign", f"The value of $x$ is negative, so the second term must make the sum smaller than $1$."),
              (f(v * K), "stops-early", f"This is close to $\\sqrt{{{s}}}$. Divide by ${k}$."), (f((1 + X_ + X_**2 / 2) / K), "sign", "The third term of the expansion is negative.")],
             f"$(1 + 2x)^{{1/2}} = 1 + x - \\frac{{x^2}}{{2}} + \\cdots$. With $x = {x}$ this is about ${mid}$. So $\\sqrt{{{m}}} \\approx \\frac{{{mid}}}{{{k}}} \\approx {sp.N(v, 5)}$.",
             f"With this value of $x$, what is $1 + 2x$?", [f"Abs((1 + Rational('{x}') - Rational('{x}')**2/2)/Rational('{k}') - Rational('{sp.N(v, 5)}')) < Rational(5, 10**5)", f"Eq(1+2*Rational('{x}'), {m}*Rational('{k}')**2)"])


@Cc.kind("reverse", 2, [(-3, -2), (-2, 3), (Q(1, 2), 4)])
def _(n, b):
    c1, c2 = Q(n) * b, b2(n) * b * b
    k = -c2 / c1
    return N(f"The expansion of $(1 + kx){bx(1, b)}^{{{pw(n)}}}$ in ascending powers of $x$ has no term in $x^2$. Find the value of $k$.", k,
             [(-k, "sign"), (-c1, "wrong-term", "With this value the term in $x$ is zero, not the term in $x^2$."), (k / b, "inner-not-squared", f"In the term in $x^2$ the coefficient ${b}$ has to be squared."), (-c2, "one-product", "The term in $x^2$ comes from two products. One of them contains $k$ and the term in $x$.")],
             f"${bx(1, b)}^{{{pw(n)}}} = 1 {sg(c1)}x {sg(c2)}x^2 + \\cdots$. In the product, the coefficient of $x^2$ is ${rat(c2)} {'+' if c1 > 0 else '-'} {'' if abs(c1) == 1 else rat(abs(c1))}k$. It is zero for $k = {rat(k)}$.",
             "Expand the power up to $x^2$ first. Which two products give $x^2$?", [f"Eq(diff((1+({k})*x)*(1+({b})*x)**({n}), x, 2).subs(x, 0), 0)"])


@Cc.kind("reverse", 3, [(3, -2), (6, Q(1, 2)), (9, Q(-1, 3))])
def _(a, n):
    p, q = n * a, b2(n) * a * a
    return E(f"The expansion of $(1 + ax)^n$ in ascending powers of $x$ begins $1 {sg(p)}x {sg(q)}x^2$. The numbers $a$ and $n$ are rational constants. Find the pair $(a,\\ n)$.", T(a, n),
             [(T(n, a), "swapped"), (T(-a, -n), "one-condition", "This gives the correct term in $x$, but not the correct term in $x^2$."), (T(p, 1), "one-condition", "This gives the correct term in $x$, but then there is no term in $x^2$.")],
             f"$na = {rat(p)}$ and $\\frac{{n(n-1)}}{{2}}a^2 = {rat(q)}$. Dividing the second equation by the square of the first gives $\\frac{{n-1}}{{2n}} = {rat(q / p**2)}$, so $n = {rat(n)}$ and $a = {a}$.",
             "Write two equations, one for each coefficient. Then divide to remove $a$.", [f"Eq(({n})*{a}, {p})", f"Eq(diff((1+{a}*x)**({n}), x, 2).subs(x, 0)/2, {q})"])


@Cc.kind("conceptual", 3, [(Q(1, 3), "1 + \\frac{2}{3} + \\frac{3}{3^2} + \\frac{4}{3^3} + \\cdots"), (Q(2, 5), "1 + 2\\left(\\frac{2}{5}\\right) + 3\\left(\\frac{2}{5}\\right)^2 + 4\\left(\\frac{2}{5}\\right)^3 + \\cdots"), (Q(-1, 2), "1 - \\frac{2}{2} + \\frac{3}{2^2} - \\frac{4}{2^3} + \\cdots")])
def _(r, s):
    v = (1 - r)**-2
    return N(f"It is given that $(1 - x)^{{-2}} = 1 + 2x + 3x^2 + 4x^3 + \\cdots$ for $|x| < 1$. Hence find the exact value of the infinite sum ${s}$.", v,
             [(1 / (1 - r), "geometric-series", "This is the sum of the geometric series $1 + x + x^2 + \\cdots$. Here the terms also have the factors $2$, $3$, $4$ and so on."), ((1 - r)**2, "flipped", "The power is $-2$, not $2$."),
              ((1 + r)**-2, "sign", "Check the sign of $x$. Compare the second terms of the two series.")],
             f"The sum is the given series with $x = {rat(r)}$. Its value is $\\left(1 {sg(-r)}\\right)^{{-2}} = \\left({rat(1 - r)}\\right)^{{-2}} = {rat(v)}$.",
             "Compare the sum with the given expansion. What is $x$?", [near(f"Sum((k+1)*({r})**k, (k, 0, 200)).doit()", v)])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Partial fractions", "Write the form first, with letters above. Then put in the values that make one factor zero.",
         "Split a fraction with two different linear factors and use the parts.",
         "Multiply out to $px + q \\equiv A(cx + d) + B(ax + b)$, which is true for every $x$.")


@D.kind("direct", 1, [(3, -1, 1, 2, 2, -1), (2, 1, 1, -3, -4, 3), (4, -3, 1, 1, 5, -2)])
def _(a, b, c, d, A_, B_):
    p, q = A_ * c + B_ * a, A_ * d + B_ * b
    f1, f2 = lin(a, b), lin(c, d)
    x1, x2 = Q(-b, a), Q(-d, c)
    nu = lin(p, q) if p > 0 else f"{q} - {'' if p == -1 else -p}x"
    assert p > 0 or q > 0
    return E(f"It is given that $\\frac{{{nu}}}{{({f1})({f2})}} \\equiv \\frac{{A}}{{{f1}}} + \\frac{{B}}{{{f2}}}$. Find the pair $(A,\\ B)$.", T(A_, B_),
             [(T(B_, A_), "swapped"), (T(A_, -B_), "sign", "The sign of $B$ is wrong. Put the root of the second factor into the identity again."), (T(-A_, B_), "sign", "The sign of $A$ is wrong. Put the root of the first factor into the identity again.")],
             f"${nu} \\equiv A({f2}) + B({f1})$. With $x = {rat(x2)}$: ${rat(p * x2 + q)} = {rat(a * x2 + b)}B$, so $B = {B_}$. With $x = {rat(x1)}$: ${rat(p * x1 + q)} = {rat(c * x1 + d)}A$, so $A = {A_}$.",
             "Multiply by both factors. Which value of $x$ removes $A$?", [f"Eq(expand(({A_})*({c}*x+({d})) + ({B_})*({a}*x+({b}))), ({p})*x+({q}))"])


@D.kind("multi-step", 2, [(2, 1, -2, 5, -3), (3, -1, 4, 2, 6), (-2, 3, -1, 4, 7)])
def _(c, p, q, A_, B_):
    nu = sp.Poly(sp.expand(c * (sp.Symbol("x") - p) * (sp.Symbol("x") - q) + A_ * (sp.Symbol("x") - q) + B_ * (sp.Symbol("x") - p)), sp.Symbol("x")).all_coeffs()
    f1, f2 = root(p), root(q)
    val = lambda x: nu[0] * x * x + nu[1] * x + nu[2]
    return E(f"It is given that $\\frac{{{poly(nu)}}}{{({f1})({f2})}} \\equiv \\frac{{A}}{{{f1}}} + \\frac{{B}}{{{f2}}} + C$. Find $(A,\\ B,\\ C)$.", T(A_, B_, c),
             [(T(A_, B_, 1), "leading-coefficient", f"For large $x$ the fraction is close to ${c}$, not to $1$. Divide the coefficients of $x^2$."), (T(A_, B_, 0), "improper-fraction", "The numerator has the same degree as the denominator, so a constant remains."), (T(B_, A_, c), "swapped", "The values of $A$ and $B$ are in the wrong order.")],
             f"The coefficients of $x^2$ give $C = {c}$. With $x = {p}$: ${val(p)} = {p - q}A$, so $A = {A_}$. With $x = {q}$: ${val(q)} = {q - p}B$, so $B = {B_}$.",
             "Both degrees are $2$. What number does the fraction approach for large $x$?", [f"Eq(expand(({c})*(x-({p}))*(x-({q})) + ({A_})*(x-({q})) + ({B_})*(x-({p}))), {nu[0]}*x**2+({nu[1]})*x+({nu[2]}))", f"Eq(limit(({nu[0]}*x**2+({nu[1]})*x+({nu[2]}))/((x-({p}))*(x-({q}))), x, oo), {c})"])


@D.kind("figure", 2, [(-2, 1, 4, 2, 0, 2), (-1, 2, -4, 2, 0, 3), (-3, 1, 6, -2, 0, 3)])
def _(p, q, A_, B_, u, w):
    f = lambda x: None if abs(x - p) < 1e-9 or abs(x - q) < 1e-9 else A_ / (x - p) + B_ / (x - q)
    y = lambda x: Q(A_, x - p) + Q(B_, x - q)
    assert y(u).q == y(w).q == 1
    over = lambda t, d: ("-" if d < 0 else "") + (t if abs(d) == 1 else f"\\frac{{{t}}}{{{abs(d)}}}")
    side = lambda x: over("A", x - p) + (" - " if x < q else " + ") + over("B", abs(x - q))
    f1, f2 = root(p), root(q)
    return E(f"The graph of $f(x) = \\frac{{A}}{{{f1}}} + \\frac{{B}}{{{f2}}}$ is shown with its vertical asymptotes. It passes through the two marked points. Find the pair $(A,\\ B)$.", T(A_, B_),
             [(T(B_, A_), "swapped"), (T(-A_, -B_), "sign", "With these signs every point of the graph would be on the other side of the $x$-axis."), (T(y(u), y(w)), "read-as-constants", "These are the $y$-coordinates of the two points. Put the points into the formula.")],
             f"The point ${tup(rat(u), rat(y(u)))}$ gives ${rat(y(u))} = {side(u)}$. The point ${tup(rat(w), rat(y(w)))}$ gives ${rat(y(w))} = {side(w)}$. Solving the two equations, $A = {A_}$ and $B = {B_}$.",
             "Each marked point gives one equation in $A$ and $B$.", [f"Eq(Rational({A_},{u - p}) + Rational({B_},{u - q}), {y(u)})", f"Eq(Rational({A_},{w - p}) + Rational({B_},{w - q}), {y(w)})"],
             plane(x=(-6, 6), y=(-6, 6), paths=curve(f, (-6, 6), (-6, 6), 480), verticals=[dict(x=p, dashed=True), dict(x=q, dashed=True)], points=[(u, int(y(u))), (w, int(y(w)))]))


@D.kind("multi-step", 3, [(1, 2, 20), (2, 3, 10), (1, 4, 5)])
def _(a, d, n):
    z = a + n * d
    v = (Q(1, a) - Q(1, z)) / d
    ge = f"\\frac{{1}}{{r(r + {d})}} \\equiv \\frac{{1}}{{{d}}}\\left(\\frac{{1}}{{r}} - \\frac{{1}}{{r + {d}}}\\right)"
    s = f"\\frac{{1}}{{{a} \\cdot {a + d}}} + \\frac{{1}}{{{a + d} \\cdot {a + 2 * d}}} + \\cdots + \\frac{{1}}{{{z - d} \\cdot {z}}}"
    return N(f"Write $\\frac{{1}}{{r(r + {d})}}$ in partial fractions. Hence find the exact value of ${s}$ as a fraction in its lowest terms.", v,
             [(v * d, "factor-lost", f"The factor $\\frac{{1}}{{{d}}}$ from the partial fractions is missing."), (Q(1, a * d), "last-term-lost", "The last fraction does not cancel."), ((Q(1, a) + Q(1, z)) / d, "sign", "The last fraction is subtracted."), (Q(n, a * z), "arith", "There is a slip when the first and the last fraction are combined.")] if d * v != Q(n, a * z) else
             [(v * d, "factor-lost", f"The factor $\\frac{{1}}{{{d}}}$ from the partial fractions is missing."), (Q(1, a * d), "last-term-lost", "The last fraction does not cancel."), ((Q(1, a) + Q(1, z)) / d, "sign", "The last fraction is subtracted.")],
             f"${ge}$. In the sum, all fractions except the first and the last cancel. The sum is $\\frac{{1}}{{{d}}}\\left({rat(Q(1, a))} - \\frac{{1}}{{{z}}}\\right) = {rat(v)}$.",
             "Write out the first few terms with the partial fractions. What cancels?", [f"Eq(Sum(1/(({a}+{d}*k)*({a + d}+{d}*k)), (k, 0, {n - 1})).doit(), {v})"])


@D.kind("multi-step", 3, [(1, 3, 5), (1, 2, 7), (2, 3, 4)])
def _(a, b, n):
    v = Q(b**(n + 1) - a**(n + 1), b - a)
    f = lambda k: "(1 - x)" if k == 1 else f"(1 - {k}x)"
    A_, B_ = Q(-a, b - a), Q(b, b - a)
    fr = lambda k, c: f"\\frac{{{rat(abs(c))}}}{{{f(k)[1:-1]}}}" if Q(c).q == 1 else f"{rat(abs(c))} \\cdot \\frac{{1}}{{{f(k)[1:-1]}}}"
    return N(f"Use partial fractions to find the coefficient of $x^{n}$ in the expansion of $\\frac{{1}}{{{f(a)}{f(b)}}}$ in ascending powers of $x$.", v,
             [(b**n, "one-factor", f"This uses only the factor ${f(b)}$, without the number above it."), (Q(b**n - a**n, b - a), "off-by-one", f"The numbers in the partial fractions give one more factor. This is the coefficient of $x^{n - 1}$."),
              (b**n + a**n, "numerators-one", "This takes both numerators of the partial fractions as $1$."), ((a * b)**n, "terms-multiplied", "The coefficients of two series are not multiplied term by term.")],
             f"$\\frac{{1}}{{{f(a)}{f(b)}}} = {fr(b, B_)} - {fr(a, A_)}$. The coefficient of $x^{n}$ is ${rat(B_)} \\cdot {b}^{n} - {rat(-A_)} \\cdot {a}^{n} = {rat(v)}$.",
             "Each partial fraction expands as a geometric series.", [f"Eq(series(1/((1-{a}*x)*(1-{b}*x)), x, 0, {n + 1}).removeO().coeff(x, {n}), {v})"])


# ---------------------------------------------------------------- E
Ee = Part("E", 1, "Complex numbers in Cartesian form", "One complex equation is two real equations. Compare the real parts and the imaginary parts.",
          "Solve equations with complex numbers and use the modulus and the conjugate to save work.",
          "Write $z = a + bi$ and $z^* = a - bi$, and compare real and imaginary parts.")


@Ee.kind("direct", 1, [(3 + I, 1 - 2 * I), (-2 + 3 * I, 4 + I), (1 - 4 * I, 2 + 5 * I)])
def _(z, w):
    p, q = sp.expand(z + w), sp.expand(I * z + w)
    return N(f"The complex numbers $z$ and $w$ satisfy $z + w = {C(p)}$ and $iz + w = {C(q)}$. Find $z$ in the form $a + bi$.", z,
             [(w, "wrong-letter", "This is $w$."), (sp.conjugate(z), "conjugate"), (sp.expand(p - q), "stops-early", "This is $(1 - i)z$. Divide by $1 - i$.")],
             f"Subtract the equations: $(1 - i)z = {C(p - q)}$. Then $z = \\frac{{{cb(p - q)}(1 + i)}}{{(1 - i)(1 + i)}} = \\frac{{{C(sp.expand((p - q) * (1 + I)))}}}{{2}} = {C(z)}$.",
             "Subtract one equation from the other to remove $w$.", [f"Eq(expand(({z})+({w})), {p})", f"Eq(expand(I*({z})+({w})), {q})"], f=C)


@Ee.kind("reverse", 2, [(1, 2, 2 + 3 * I), (3, 1, 1 - 2 * I), (2, -1, -1 + 4 * I)])
def _(a, b, z):
    x, y = z.as_real_imag()
    c = sp.expand(a * z + b * I * sp.conjugate(z))
    cx, cy = c.as_real_imag()
    co = lambda k, t: ("-" if k < 0 else "") + ("" if abs(k) == 1 else str(abs(k))) + t
    lhs = f"{co(a, 'z')} {'-' if b < 0 else '+'} {co(abs(b), 'iz^*')}"
    tw = lambda k, t: f"{'-' if k < 0 else '+'} {co(abs(k), t)}"
    return N(f"Solve ${lhs} = {C(c)}$. Give $z$ in the form $a + bi$.", z,
             [(sp.conjugate(z), "conjugate", "This is $z^*$, not $z$."), (y + x * I, "swapped", "The real and the imaginary part are exchanged."), (sp.simplify(c / (a + b * I)), "conjugate-ignored", "This treats $z^*$ as if it were $z$.")],
             f"Let $z = x + yi$. Since $iz^* = y + xi$, the real parts give ${co(a, 'x')} {tw(b, 'y')} = {cx}$ and the imaginary parts give ${co(a, 'y')} {tw(b, 'x')} = {cy}$. So $x = {x}$ and $y = {y}$.",
             "Put $z = x + yi$ and $z^* = x - yi$ into the equation.", [f"Eq(expand({a}*({z}) + ({b})*I*({sp.conjugate(z)})), {c})", f"Ne({a}**2 - ({b})**2, 0)"], f=C)


@Ee.kind("reverse", 2, [(3, 2, "twice"), (4, 3, "three times"), (10, 4, "four times")])
def _(c, m, w):
    k = Q(c * (m - 1), m + 1)
    return N(f"Let $z = \\frac{{{c} + ki}}{{1 - i}}$, where $k$ is a real number. The imaginary part of $z$ is {w} its real part. Find the value of $k$.", k,
             [(-k, "flipped", f"With this value the real part is {w} the imaginary part."), (m * c, "denominator-ignored", "This compares the parts of the numerator only. Carry out the division first."),
              (-Q(c * (m + 1), m - 1), "conjugate", "This multiplies by $1 - i$. Multiply by the conjugate $1 + i$.")],
             f"$z = \\frac{{({c} + ki)(1 + i)}}{{2}} = \\frac{{{c} - k}}{{2}} + \\frac{{{c} + k}}{{2}}i$. Then ${c} + k = {m}({c} - k)$, so ${m + 1}k = {c * (m - 1)}$ and $k = {k}$.",
             "Write $z$ in the form $a + bi$ first, with $k$ in both parts.", [f"Eq(im(expand(({c}+{k}*I)*(1+I)/2)), {m}*re(expand(({c}+{k}*I)*(1+I)/2)))"])


@Ee.kind("multi-step", 2, [(1, 2 + I), (2, 3 - I), (-1, 1 + 4 * I)])
def _(h, u):
    s = sp.expand(u * u)
    k = sp.expand(h * h - s)
    kr, ki = k.as_real_imag()
    f = lambda *v: "$" + "$ or $".join(f"z = {C(t)}" for t in v) + "$"
    eq = poly([1, -2 * h, 0], "z") + f" {sg(kr)} {'-' if ki < 0 else '+'} {abs(ki)}i"
    return E(f"It is given that $({C(u)})^2 = {C(s)}$. Hence find both solutions of ${eq} = 0$.", f(h + u, h - u),
             [(f(u, -u), "stops-early", f"These are the values of ${root(h, 'z')}$. Solve for $z$."), (f(-h + u, -h - u), "sign", f"The sign of ${h}$ is wrong. Check it when you solve for $z$."), (f(h + u), "one-solution", "A square root has two values. The second solution is missing.")],
             f"Complete the square: $({root(h, 'z')})^2 = {C(s)}$. So ${root(h, 'z')} = \\pm({C(u)})$, and $z = {C(h + u)}$ or $z = {C(h - u)}$.",
             "Complete the square on the left side.", [f"Eq(expand(({h + u})**2 - 2*({h})*({h + u}) + ({k})), 0)", f"Eq(expand(({h - u})**2 - 2*({h})*({h - u}) + ({k})), 0)"])


@Ee.kind("compare", 2, [(1 + 2 * I, 4, 3 - 4 * I), (1 + I, 8, 3 + 4 * I), (2 + 3 * I, 4, 5 - 12 * I)])
def _(z, n, w):
    a, b = sp.Abs(z), sp.Abs(w)
    v = sp.simplify(a**n / b)
    return N(f"Find the modulus of $\\frac{{({C(z)})^{n}}}{{{C(w)}}}$.", v,
             [(v**2, "root-forgot", "The modulus is a square root. The root was not taken."), (a / b, "power-lost", f"The modulus of the numerator also has to be raised to the power ${n}$."), (n * a / b, "power-as-factor", f"The modulus is raised to the power ${n}$, not multiplied by ${n}$."), (v * b, "stops-early", "This is only the modulus of the numerator.")],
             f"$|{C(z)}| = {L(a)}$ and $|{C(w)}| = {b}$. The modulus of a power or a quotient is the power or the quotient of the moduli: $\\frac{{({L(a)})^{n}}}{{{b}}} = \\frac{{{a**n}}}{{{b}}}" + (f" = {L(v)}$." if v.q == 1 else "$."),
             "You do not have to expand the power. What is the modulus of each number?", [f"Eq(Abs(expand(({z})**{n})), {a**n})", f"Eq(Abs({w})*({v}), {a**n})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "The Argand diagram", "Read the real part along the horizontal axis and the imaginary part along the vertical axis.",
          "See addition, conjugates and multiplication by i as movements in the plane.",
          "$|z - w|$ is the distance between two points. Multiplying by $i$ turns a point through $90^\\circ$ anticlockwise about the origin.")
ARGAND = dict(xLabel="Real axis", yLabel="Imaginary axis")
xy = lambda z: tuple(int(t) for t in sp.sympify(z).as_real_imag())


@F_.kind("figure", 1, [(-2 + 3 * I, 4 - 5 * I), (5 + 4 * I, -1 + I), (-5 + 2 * I, -1 - I)])
def _(z, w):
    d = sp.expand(z - w)
    a, b = d.as_real_imag()
    v = sp.Abs(d)
    return N("The points $P$ and $Q$ in the Argand diagram represent the complex numbers $z$ and $w$. Find the exact value of $|z - w|$.", v,
             [(sp.Abs(sp.expand(z + w)), "sum-not-difference", "This is $|z + w|$."), (abs(a) + abs(b), "add-lengths", "The horizontal and the vertical distance cannot simply be added. Use Pythagoras."), (sp.Abs(sp.Abs(z) - sp.Abs(w)), "difference-of-moduli", "The modulus of a difference is not the difference of the moduli.")] if (sp.Abs(z) - sp.Abs(w)) == 0 or not (sp.Abs(z) - sp.Abs(w)).is_Add else
             [(sp.Abs(sp.expand(z + w)), "sum-not-difference", "This is $|z + w|$."), (abs(a) + abs(b), "add-lengths", "The horizontal and the vertical distance cannot simply be added. Use Pythagoras."), (v**2, "root-forgot", "The square root was not taken.")],
             f"$z = {C(z)}$ and $w = {C(w)}$, so $z - w = {C(d)}$. Then $|z - w| = \\sqrt{{{a * a} + {b * b}}} = {L(v)}$. This is the distance $PQ$.",
             "What does $|z - w|$ mean in the diagram?", [f"Eq(({a})**2+({b})**2, ({v})**2)", f"Eq(expand(({z})-({w})), {d})"],
             plane(x=(-6, 6), y=(-6, 6), points=[(*xy(z), "P"), (*xy(w), "Q")], **ARGAND))


@F_.kind("figure", 2, [("iz^*", I, 5 + 2 * I), ("-iz^*", -I, -1 + 4 * I), ("2iz^*", 2 * I, -4 + 6 * I)])
def _(t, k, w):
    z = sp.expand(sp.conjugate(sp.expand(w / k)))
    c = sp.expand(sp.conjugate(z))
    return N(f"The point $W$ in the Argand diagram represents the number $w = {t}$. Find $z$ in the form $a + bi$.", z,
             [(c, "conjugate", "This is $z^*$. Take the conjugate once more."), (-z, "opposite"), (sp.conjugate(w), "stops-early", "This is only the conjugate of $w$."), (-c, "sign")],
             f"$w = {C(w)}$. So $z^* = \\frac{{{C(w)}}}{{{C(k)}}} = {C(c)}$, and $z = {C(z)}$.",
             "Find $z^*$ first.", [f"Eq(expand(({k})*({c})), {w})", f"Eq(conjugate({z}), {c})"],
             plane(x=(-6, 6), y=(-6, 6), points=[(*xy(w), "W")], **ARGAND), f=C)


@F_.kind("conceptual", 2, [(2, 25, 5), (3, 54, 6), (Q(1, 2), 16, 8)])
def _(k, s, m):
    t = f"{rat(k)}iz"
    return N(f"In the Argand diagram, the points $0$, $z$ and ${t}$ are the vertices of a triangle with area ${s}$. Find $|z|$. The figure is not drawn to scale.", m,
             [(m * m, "stops-early", "This is $|z|^2$."), (sp.sqrt(s / Q(k)), "half-lost", "The area of a triangle has the factor $\\frac{1}{2}$."), (k * m, "wrong-side", f"This is the modulus of ${t}$."), (sp.sqrt(s), "factor-lost", f"The second side is ${rat(k)}$ times as long as the first.")],
             f"Multiplying by $i$ turns through a right angle, so the sides from $0$ are perpendicular. Their lengths are $|z|$ and ${rat(k)}|z|$. The area is $\\frac{{1}}{{2}} \\cdot {rat(k)}|z|^2 = {s}$, so $|z|^2 = {m * m}$ and $|z| = {m}$.",
             f"What is the angle between the directions of $z$ and ${t}$?", [f"Eq({m}*({k})*{m}/2, {s})"],
             geo_fig({"0": (0, 0), "z": (4, 1.2), "w": (-0.9, 3)}, [seg("0", "z"), seg("0", "w"), seg("z", "w")], show=("0", "z"), height=150))


@F_.kind("figure", 2, [(2 - I, 4 + 0 * I), (-4 + 2 * I, -1 - I), (-1 - 3 * I, 3 - I)])
def _(a, b):
    a, b = map(sp.sympify, (a, b))
    u = sp.expand(b - a)
    d = sp.expand(a + I * u)
    return N("The points $A$ and $B$ in the Argand diagram are two vertices of a square $ABCD$. The vertices are named anticlockwise. Find the complex number represented by $D$, in the form $a + bi$.", d,
             [(sp.expand(a - I * u), "wrong-direction", "This square is on the other side of $AB$, so its vertices are named clockwise."), (sp.expand(b + I * u), "wrong-vertex", "This is the vertex $C$."), (sp.expand(I * u), "stops-early", "This is the movement from $A$ to $D$. Add it to $A$."), (sp.expand(I * b), "wrong-centre", "This turns $B$ about the origin, not about $A$.")],
             f"From $A$ to $B$ the change is ${cb(b)} - {cb(a)} = {C(u)}$. Turn it through $90^\\circ$ anticlockwise: $i({C(u)}) = {C(I * u)}$. So $D$ is ${C(a)} + {cb(I * u)} = {C(d)}$.",
             "Find the change from $A$ to $B$. How do you turn it through $90^\\circ$?", [f"Eq(expand(({a}) + I*(({b})-({a}))), {d})", f"Eq(Abs(expand(({d})-({a}))), Abs(expand(({b})-({a}))))"],
             plane(x=(-6, 6), y=(-6, 6), points=[(*xy(a), "A"), (*xy(b), "B")], paths=[[xy(a), xy(b)]], **ARGAND), f=C)


@F_.kind("figure", 3, [(3, 4, 2, "greatest", 1), (-6, 8, 4, "least", 2), (8, -6, 4, "greatest", 2)])
def _(a, b, r, w, st):
    d = int(math.hypot(a, b))
    v = d + r if w == "greatest" else d - r
    m = 6 * st if d == 5 else 14
    return N(f"The complex number $z$ is represented by a point on the circle shown. The point $C$ is the centre of the circle. Find the {w} possible value of $|z|$.", v,
             [(2 * d - v, "other-end", f"This is the {'least' if w == 'greatest' else 'greatest'} value."), (d, "stops-early", "This is the distance from the origin to the centre."), (r, "radius-only", "This is the radius. The distance is measured from the origin."), (abs(b) + r, "vertical-only", "The point must lie on the line through the origin and the centre, not above or below the centre.")],
             f"The centre is ${C(a + b * I)}$ with modulus $\\sqrt{{{a * a} + {b * b}}} = {d}$, and the radius is ${r}$. The {w} distance from the origin is on the line through the origin and $C$: ${d} {'+' if w == 'greatest' else '-'} {r} = {v}$.",
             "$|z|$ is the distance from the origin. Draw the line through the origin and $C$.", [f"Eq(sqrt(({a})**2+({b})**2) {'+' if w == 'greatest' else '-'} {r}, {v})"],
             plane(x=(-m, m), y=(-m, m), xStep=st, yStep=st, paths=[circ(a, b, r)], points=[(a, b, "C")], **ARGAND))


# ---------------------------------------------------------------- G
G = Part("G", 1, "Modulus-argument form and Euler form", "Make a quick sketch before you write the argument.",
         "Change between Cartesian form and Euler form and find arguments in the right quadrant.",
         "$z = r(\\cos\\theta + i\\sin\\theta) = re^{i\\theta}$ with $r = |z|$ and $-\\pi < \\theta \\le \\pi$.")


@G.kind("direct", 1, [(-r3 - I, 2, Q(-5, 6)), (-3 + 3 * r3 * I, 6, Q(2, 3)), (2 * r3 - 2 * I, 4, Q(-1, 6))])
def _(z, r, q):
    e = lambda a, b: f"${eu(a, b)}$"
    a, b = z.as_real_imag()
    ref = min(abs(q), 1 - abs(q))
    qd = "third" if q < Q(-1, 2) else "fourth" if q < 0 else "second"
    return E(f"Write $z = {C(z)}$ in the form $re^{{i\\theta}}$, where $r > 0$ and $-\\pi < \\theta \\le \\pi$.", e(r, q),
             [(e(r, wr(q + 1)), "wrong-quadrant", "The tangent is the same in opposite quadrants. Check where the point lies."), (e(r, -q), "conjugate", "This is the conjugate of $z$."), (e(r * r, q), "root-forgot", "The modulus is a square root. The root was not taken.")],
             f"$r = \\sqrt{{{sp.expand(a * a)} + {sp.expand(b * b)}}} = {r}$. The point is in the {qd} quadrant and makes the angle ${pa(ref)}$ with the real axis, so $\\theta = {pa(q)}$ and $z = {eu(r, q)}$.",
             "In which quadrant is the point?", [near(f"{r}*exp(I*pi*({q}))", z)])


@G.kind("figure", 1, [("neg", Q(1, 6), Q(5, 6), [(Q(-5, 6), "sign", "The point is above the real axis, so the argument is positive."), (Q(1, 3), "wrong-axis", "This is the angle from the positive imaginary axis.")]),
                      ("down", Q(1, 3), Q(-5, 6), [(Q(5, 6), "sign", "The point is below the real axis, so the principal argument is negative."), (Q(-1, 6), "wrong-side", "The point is to the left of the imaginary axis, not to the right.")]),
                      ("up", Q(1, 5), Q(7, 10), [(Q(3, 10), "wrong-side", "The point is to the left of the imaginary axis, not to the right."), (Q(-7, 10), "sign", "The point is above the real axis, so the argument is positive.")])])
def _(ax, m, q, wrong):
    t = float(q) * math.pi
    P_ = {"O": (0, 0), "Z": (3 * math.cos(t), 3 * math.sin(t)), "e": (3.4, 0), "w": (-3.4, 0), "n": (0, 3), "s": (0, -3)}
    ref, nm, base = {"neg": ("w", "negative real axis", 1), "down": ("s", "negative imaginary axis", Q(-1, 2)), "up": ("n", "positive imaginary axis", Q(1, 2))}[ax]
    ex = {"neg": f"\\pi - {pa(m)}", "down": f"-\\frac{{\\pi}}{{2}} - {pa(m)}", "up": f"\\frac{{\\pi}}{{2}} + {pa(m)}"}[ax]
    lab = f"π/{m.q}"
    return N(f"In the Argand diagram, the point $Z$ represents $z$. The marked angle between $OZ$ and the {nm} is ${pa(m)}$. Find $\\arg z$, where $-\\pi < \\arg z \\le \\pi$. The horizontal line is the real axis.", q,
             [(m, "wrong-start", "This is the marked angle. The argument is measured from the positive real axis."), *wrong],
             f"The argument starts at the positive real axis. The {nm} has the argument ${pa(base)}$, so $\\arg z = {ex} = {pa(q)}$.",
             f"What is the argument of a number on the {nm}?", [f"Eq({base} {'-' if ax != 'up' else '+'} {S_(m)}, {S_(q)})"],
             geo_fig(P_, [{"kind": "ray", "from": "O", "to": "e"}, {"kind": "ray", "from": "O", "to": "w"}, seg("O", "n"), seg("O", "s"), seg("O", "Z", color="accent"), ang("O", ref, "Z", lab)], show=("O", "Z"), height=190), f=pa)


def S_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


@G.kind("reverse", 2, [(6, Q(2, 3)), (-3, Q(-5, 6)), (9, Q(1, 3))])
def _(b, q):
    t = sp.tan(q * sp.pi)
    a = sp.simplify(b / t)
    return N(f"Let $z = a {sg(b)}i$, where $a$ is a real number. It is given that $\\arg z = {pa(q)}$. Find the exact value of $a$.", a,
             [(-a, "wrong-quadrant", "With this value the point is on the other side of the imaginary axis."), (sp.simplify(b * t), "flipped", "The tangent is the imaginary part divided by the real part, so the real part is the imaginary part divided by the tangent."), (sp.simplify(b / sp.sin(q * sp.pi)), "modulus-for-part", "This is $|z|$, not the real part.")],
             f"$\\tan {br_(q)} = \\frac{{{b}}}{{a}}$ and $\\tan {br_(q)} = {L(t)}$. So $a = {b} \\div {L(t) if t > 0 else f'({L(t)})'} = {L(a)}$. " + ("The real part is negative, as it must be in this quadrant." if a < 0 else "The real part is positive, as it must be in the first quadrant."),
             "Which quotient gives the tangent of the argument?", [near(f"atan2({b}, {a})", f"{q}*pi")])


def br_(q):
    return f"\\left({pa(q)}\\right)" if q < 0 else pa(q)


TH = "\\theta"


@G.kind("conceptual", 2, [
    ("-z^*", "\\pi - \\theta", [("\\theta - \\pi", "wrong-point", "This is the argument of $-z$. The conjugate was not taken."), ("-\\theta", "stops-early", "This is the argument of $z^*$. The minus sign turns the point through $\\pi$."), ("\\pi + \\theta", "out-of-range", "This belongs to $-z$, and it is outside the given interval.")],
     "$z^*$ has the argument $-\\theta$. Multiplying by $-1$ adds $\\pi$, so $\\arg w = \\pi - \\theta$. The point $w$ is the reflection of $z$ in the imaginary axis.", "-conjugate(exp(I*pi/7))", "pi-pi/7"),
    ("-z", "\\theta - \\pi", [("\\pi + \\theta", "out-of-range", "This gives the right direction, but it is larger than $\\pi$. Subtract $2\\pi$."), ("-\\theta", "wrong-point", "This is the argument of $z^*$."), ("\\pi - \\theta", "wrong-point", "This is the argument of $-z^*$.")],
     "Multiplying by $-1$ turns the point through $\\pi$. The value $\\theta + \\pi$ is greater than $\\pi$, so subtract $2\\pi$: $\\arg w = \\theta - \\pi$.", "-exp(I*pi/7)", "pi/7-pi"),
    ("iz^*", "\\frac{\\pi}{2} - \\theta", [("\\frac{\\pi}{2} + \\theta", "conjugate", "This is the argument of $iz$. The conjugate was not taken."), ("-\\theta", "stops-early", "This is the argument of $z^*$. Multiplying by $i$ turns the point further."), ("\\theta - \\frac{\\pi}{2}", "sign", "This is the argument of $-iz$.")],
     "$z^*$ has the argument $-\\theta$. Multiplying by $i$ adds $\\frac{\\pi}{2}$, so $\\arg w = \\frac{\\pi}{2} - \\theta$. The point $w$ is the reflection of $z$ in the line at $45^\\circ$ through the origin.", "I*conjugate(exp(I*pi/7))", "pi/2-pi/7")])
def _(t, key, wrong, why, z, a):
    return E(f"The complex number $z$ has argument $\\theta$, where $0 < \\theta < \\frac{{\\pi}}{{2}}$. Let $w = {t}$. Find $\\arg w$ in terms of $\\theta$, where $-\\pi < \\arg w \\le \\pi$.", f"${key}$",
             [(f"${s}$", g, x) for s, g, x in wrong], why, ("Sketch $z$ and $z^*$ for a small angle $\\theta$. Then move to $w$." if "*" in t else "Sketch $z$ for a small angle $\\theta$. How does the minus sign move the point?"), [near(f"arg({z})", a)])


@G.kind("find-the-mistake", 2, [
    ("\\sin\\frac{\\pi}{5} + i\\cos\\frac{\\pi}{5}", Q(3, 10), "sin(pi/5)+I*cos(pi/5)", [(Q(1, 5), "form-not-checked", "In modulus-argument form the cosine is the real part. Here the sine is the real part."), (Q(-1, 5), "sign", "Both parts are positive, so the argument is between $0$ and $\\frac{\\pi}{2}$."), (Q(4, 5), "wrong-identity", "$\\pi - \\frac{\\pi}{5}$ keeps the sine but does not change it into a cosine.")],
     "$\\sin\\frac{\\pi}{5} = \\cos\\left(\\frac{\\pi}{2} - \\frac{\\pi}{5}\\right)$ and $\\cos\\frac{\\pi}{5} = \\sin\\left(\\frac{\\pi}{2} - \\frac{\\pi}{5}\\right)$. So $\\arg z = \\frac{\\pi}{2} - \\frac{\\pi}{5} = \\frac{3\\pi}{10}$."),
    ("-2\\left(\\cos\\frac{\\pi}{7} + i\\sin\\frac{\\pi}{7}\\right)", Q(-6, 7), "-2*(cos(pi/7)+I*sin(pi/7))", [(Q(1, 7), "form-not-checked", "The factor in front is negative, so it is not the modulus."), (Q(6, 7), "wrong-quadrant", "Both parts of $z$ are negative, so the point is in the third quadrant."), (Q(-1, 7), "wrong-quadrant", "The minus sign turns the point through $\\pi$. It does not reflect it in the real axis.")],
     "$-1$ has the argument $\\pi$, so an argument of $z$ is $\\frac{\\pi}{7} + \\pi$. Subtract $2\\pi$ to get the principal argument: $-\\frac{6\\pi}{7}$."),
    ("3\\left(\\cos\\frac{\\pi}{8} - i\\sin\\frac{\\pi}{8}\\right)", Q(-1, 8), "3*(cos(pi/8)-I*sin(pi/8))", [(Q(1, 8), "form-not-checked", "In modulus-argument form there is a plus sign before $i$."), (Q(7, 8), "wrong-quadrant", "The real part is positive, so the point is not in the second quadrant."), (Q(-7, 8), "wrong-quadrant", "The real part is positive, so the point is not in the third quadrant.")],
     "$\\cos\\frac{\\pi}{8} = \\cos\\left(-\\frac{\\pi}{8}\\right)$ and $-\\sin\\frac{\\pi}{8} = \\sin\\left(-\\frac{\\pi}{8}\\right)$. So $\\arg z = -\\frac{\\pi}{8}$.")])
def _(t, q, z, wrong, why):
    return N(f"Find the principal argument of $z = {t}$, where $-\\pi < \\arg z \\le \\pi$.", q, wrong, why,
             "This is not yet the form $r(\\cos\\theta + i\\sin\\theta)$ with $r > 0$. Compare each part.", [near(f"arg({z})", f"{q}*pi")], f=pa)


# ---------------------------------------------------------------- H
H = Part("H", 2, "Multiplying and turning", "Moduli are multiplied and arguments are added. Bring the final argument back into range.",
         "Use products, quotients and rotations in modulus-argument form.",
         "$r_1e^{i\\alpha} \\cdot r_2e^{i\\beta} = r_1r_2e^{i(\\alpha + \\beta)}$. Multiplying by $e^{i\\alpha}$ turns a point through $\\alpha$ about the origin.")


@H.kind("direct", 1, [(Q(3, 4), Q(-1, 3)), (Q(5, 6), Q(1, 4)), (Q(-2, 3), Q(1, 6))])
def _(a, b):
    raw = 2 * a - b
    v = wr(raw)
    assert raw != v
    return N(f"It is given that $\\arg z = {pa(a)}$ and $\\arg w = {pa(b)}$. Find the principal argument of $\\frac{{z^2}}{{w}}$, in the interval $-\\pi < \\theta \\le \\pi$.", v,
             [(raw, "out-of-range", "This is outside the interval. Add or subtract $2\\pi$."), (wr(a - b), "power-lost", "The argument of $z^2$ is twice the argument of $z$."), (wr(2 * a + b), "quotient-as-product", "In a quotient the argument of the denominator is subtracted.")],
             f"$2 \\cdot {br_(a)} - {br_(b)} = {pa(raw)}$. This is outside the interval, so {'subtract' if raw > 0 else 'add'} $2\\pi$: the principal argument is ${pa(v)}$.",
             "What happens to the argument when a number is squared, and when it is divided?", [near(f"arg(exp(2*I*pi*({a}))/exp(I*pi*({b})))", f"{v}*pi")], f=pa)


@H.kind("multi-step", 2, [("(1 + i)(\\sqrt{3} + i)", (1 + I) * (r3 + I), Q(5, 12), Q(1, 4), Q(1, 6)), ("(1 + i\\sqrt{3})(1 - i)", (1 + r3 * I) * (1 - I), Q(1, 12), Q(1, 3), Q(-1, 4)), ("(1 + i)(1 + i\\sqrt{3})", (1 + I) * (1 + r3 * I), Q(7, 12), Q(1, 4), Q(1, 3))])
def _(t, z, q, q1, q2):
    z = sp.expand(z)
    a, b = z.as_real_imag()
    v = sp.expand(sp.radsimp(b / a))
    n, m = v.as_coeff_Add()
    return N(f"It is given that ${t} = {C(z)}$. Hence find the exact value of $\\tan{pa(q)}$ in the form $a + b\\sqrt{{3}}$, where $a$ and $b$ are integers.", v,
             [(n - m, "surd-sign", "The sign of the term with $\\sqrt{3}$ is wrong. Rationalise the denominator again."), (-v, "sign", "This has the opposite sign. Check the quadrant."), (b, "stops-early", "This is the imaginary part. Divide it by the real part."), (-n + m, "sign", "The sign of the first term is wrong.")],
             f"The arguments of the two factors are ${pa(q1)}$ and ${pa(q2)}$. Their sum is ${pa(q)}$, so $\\tan{pa(q)} = \\frac{{{L(b)}}}{{{L(a)}}} = {L(v)}$.",
             "Find the argument of the product in two ways.", [near(f"tan({q}*pi)", v), near(f"({b})/({a})", v)])


@H.kind("figure", 3, [(4, 2), (2, -4), (-2, 6)])
def _(p, q):
    a = p + q * I
    w = lambda t: sp.expand(a * cis(t))
    b = w(Q(1, 3))
    bxy = [float(sp.N(t)) for t in b.as_real_imag()]
    m = 7
    return N(f"In the Argand diagram, triangle $OAB$ is equilateral, $O$ is the origin and $A$ represents ${C(a)}$. The vertices $O$, $A$, $B$ are in anticlockwise order. Find the exact complex number represented by $B$.", b,
             [(w(Q(-1, 3)), "wrong-direction", "This turns $A$ clockwise."), (w(Q(1, 6)), "wrong-angle", "This turns $A$ through $\\frac{\\pi}{6}$. The angles of an equilateral triangle are $\\frac{\\pi}{3}$."), (w(Q(1, 2)), "wrong-angle", "This turns $A$ through a right angle.")],
             f"$OB = OA$ and the angle at $O$ is $\\frac{{\\pi}}{{3}}$. So $B$ represents ${cb(a)}e^{{\\pi i/3}} = {cb(a)}\\left(\\frac{{1}}{{2}} + \\frac{{\\sqrt{{3}}}}{{2}}i\\right) = {C(b)}$.",
             "Which multiplication turns $A$ into $B$?", [near(f"({a})*exp(I*pi/3)", b), near(f"Abs(({b})-({a}))", f"Abs({a})")],
             plane(x=(-m, m), y=(-m, m), paths=[[(0, 0), (p, q), tuple(round(t, 4) for t in bxy), (0, 0)]], points=[(0, 0, "O"), (p, q, "A"), (*[round(t, 4) for t in bxy], "B")], **ARGAND), f=C)


@H.kind("reverse", 2, [(Q(1, 3), Q(1, 2), "anticlockwise about the origin through $\\frac{\\pi}{3}$ and halves its distance from the origin"),
                       (Q(2, 3), 4, "anticlockwise about the origin through $\\frac{2\\pi}{3}$ and multiplies its distance from the origin by $4$"),
                       (Q(-1, 4), r2, "clockwise about the origin through $\\frac{\\pi}{4}$ and multiplies its distance from the origin by $\\sqrt{2}$")])
def _(q, k, t):
    w = sp.expand(k * cis(q))
    a, b = w.as_real_imag()
    return N(f"Multiplying a complex number by $w$ turns its point {t}. Find $w$ in the form $a + bi$.", w,
             [(sp.conjugate(w), "wrong-direction", "This number turns the point in the other direction."), (cis(q), "factor-lost", "This number turns the point but does not change its distance from the origin."), (sp.expand(b + a * I), "swapped", "The cosine belongs to the real part and the sine to the imaginary part.")],
             f"The modulus of $w$ is ${L(k)}$ and its argument is ${pa(q)}$. So $w = {L(k)}\\left(\\cos{br_(q)} + i\\sin{br_(q)}\\right) = {C(w)}$.",
             "What do the modulus and the argument of $w$ do to a point?", [near(f"Abs({w})", k), near(f"arg({w})", f"{q}*pi")], f=C)


@H.kind("figure", 3, [(Q(1, 9), Q(4, 9)), (Q(1, 12), Q(7, 12)), (Q(1, 18), Q(13, 18))])
def _(a, b):
    d = b - a
    v = 2 * sp.cos(d * sp.pi / 2)
    P_ = lambda q: (3 * math.cos(float(q) * math.pi), 3 * math.sin(float(q) * math.pi))
    pa_, pb = P_(a), P_(b)
    return N(f"The points $A$ and $B$ represent ${eu(1, a)}$ and ${eu(1, b)}$. $OACB$ is a parallelogram. Find the exact value of $|{eu(1, a)} + {eu(1, b)}|$.", v,
             [(2, "add-moduli", "The moduli can only be added when both numbers have the same argument."), (2 * sp.sin(d * sp.pi / 2), "difference", "This is the length $AB$, which is the modulus of the difference."),
              (2 * sp.cos(d * sp.pi), "angle-not-halved", "The diagonal of the rhombus halves the angle at $O$. Use half of the angle."), (1, "one-side", "This is the modulus of each number alone."), (v**2, "root-forgot", "This is the square of the modulus.")],
             f"$OA = OB = 1$ and angle $AOB = {pa(b)} - {pa(a)} = {pa(d)}$. The parallelogram is a rhombus, so its diagonal $OC$ halves this angle, and $OC = 2\\cos{pa(d / 2)} = {L(v)}$.",
             "The sum is represented by $C$. What kind of parallelogram has $OA = OB$?", [near(f"Abs(exp(I*pi*({a})) + exp(I*pi*({b})))", v)],
             geo_fig({"O": (0, 0), "A": pa_, "B": pb, "C": (pa_[0] + pb[0], pa_[1] + pb[1])}, [seg("O", "A"), seg("O", "B"), seg("A", "C"), seg("B", "C"), seg("O", "C", dashed=True)], show="OABC", height=180))


# ---------------------------------------------------------------- I
Ii = Part("I", 2, "De Moivre's theorem", "For a power, use Euler form. For an identity, expand and compare the parts.",
          "Find powers of complex numbers and use them to build trigonometric identities.",
          "$(\\cos\\theta + i\\sin\\theta)^n = \\cos n\\theta + i\\sin n\\theta$, and for $z = e^{i\\theta}$, $z^n + z^{-n} = 2\\cos n\\theta$.")


@Ii.kind("direct", 1, [(1 - I, r2, Q(-1, 4), 10), (r3 - I, 2, Q(-1, 6), 7), (-1 + r3 * I, 2, Q(2, 3), 8)])
def _(z, r, q, n):
    v = sp.expand(r**n * cis(q * n))
    raw = q * n
    return N(f"Use De Moivre's theorem to find $({C(z)})^{{{n}}}$ in the form $a + bi$.", v,
             [(-v, "opposite", "The argument is out by $\\pi$. Bring it into range again."), (r**n, "modulus-only"), (sp.expand(r * cis(q * n)), "power-lost", f"The modulus also has to be raised to the power ${n}$."), (sp.conjugate(v), "conjugate")],
             f"${C(z)} = {eu(r, q)}$. The power is ${L(r**n)}e^{{{eu(1, raw)[3:-1]}}} = {eu(r**n, wr(raw))} = {C(v)}$.",
             "Write the number in Euler form first.", [f"Eq(expand(({z})**{n}), {v})"], f=C)


@Ii.kind("reverse", 2, [(r3 + I, Q(1, 6), "a negative real number", lambda q: wr(q) == 1, (12, 3, 4)), (1 - I, Q(-1, 4), "a positive real number", lambda q: wr(q) == 0, (4, 2, 16)), (-r3 + I, Q(5, 6), "purely imaginary", lambda q: abs(wr(q)) == Q(1, 2), (6, 9, 2))])
def _(z, q, t, ok, wrong):
    n = next(k for k in range(1, 60) if ok(q * k))

    def fb(k):
        if ok(q * k):
            return f"$z^{{{k}}}$ has this property, but a smaller power has it too."
        w = wr(q * k)
        return f"$z^{{{k}}}$ has the argument ${pa(w)}$, so it is " + ("a positive real number." if w == 0 else "a negative real number." if w == 1 else "purely imaginary." if abs(w) == Q(1, 2) else "neither real nor purely imaginary.")
    first = next(k for k in range(1, 60) if ok(q * k))
    return N(f"Let $z = {C(z)}$. Find the smallest positive integer $n$ for which $z^n$ is {t}.", n, [(k, "wrong-argument" if not ok(q * k) else "not-smallest", fb(k)) for k in wrong],
             f"$\\arg z = {pa(q)}$, so $z^n$ has the argument $n \\cdot {br_(q)}$. The number $z^n$ is {t} when this argument is {'an odd multiple of $\\pi$' if 'neg' in t else 'a multiple of $2\\pi$' if 'pos' in t else 'an odd multiple of $\\frac{\\pi}{2}$'}. The first time is $n = {first}$, with the argument ${pa(q * first)}$.",
             "Find $\\arg z$. What must the argument of $z^n$ be?", [near(f"arg(expand(({z})**{n}))", f"{wr(q * n)}*pi"), *[near(f"arg({z})", f"{q}*pi")]])


@Ii.kind("multi-step", 3, [
    ("\\cos 4\\theta = a\\cos^4\\theta + b\\cos^2\\theta + c", (8, -8, 1), "real", 4, "cos(4*x)", "8*cos(x)**4-8*cos(x)**2+1", [(8, 8, 1), (8, -8, -1), (1, -6, 1)], "$\\theta = 0$", "\\cos^4\\theta - 6\\cos^2\\theta\\sin^2\\theta + \\sin^4\\theta", "\\sin^2\\theta = 1 - \\cos^2\\theta", 0),
    ("\\sin 5\\theta = a\\sin^5\\theta + b\\sin^3\\theta + c\\sin\\theta", (16, -20, 5), "imaginary", 5, "sin(5*x)", "16*sin(x)**5-20*sin(x)**3+5*sin(x)", [(16, 20, 5), (1, -10, 5), (-16, 20, -5)], "$\\theta = \\frac{\\pi}{2}$", "5\\cos^4\\theta\\sin\\theta - 10\\cos^2\\theta\\sin^3\\theta + \\sin^5\\theta", "\\cos^2\\theta = 1 - \\sin^2\\theta", 0),
    ("\\cos 6\\theta = a\\cos^6\\theta + b\\cos^4\\theta + c\\cos^2\\theta - 1", (32, -48, 18), "real", 6, "cos(6*x)", "32*cos(x)**6-48*cos(x)**4+18*cos(x)**2-1", [(32, 48, 18), (1, -15, 15), (32, -48, -18)], "$\\theta = 0$", "\\cos^6\\theta - 15\\cos^4\\theta\\sin^2\\theta + 15\\cos^2\\theta\\sin^4\\theta - \\sin^6\\theta", "\\sin^2\\theta = 1 - \\cos^2\\theta", -1)])
def _(form, key, part, n, lhs, rhs, wrong, at, ex, idn, c0):
    left = form.split(" = ")[0]
    return E(f"By expanding $(\\cos\\theta + i\\sin\\theta)^{n}$, the identity ${form}$ can be found. Find $(a,\\ b,\\ c)$.", T(*key),
             [(T(*w), "identity-test", ("These are numbers from the binomial expansion, before the squares are replaced. " if abs(w[0]) == 1 else "") + f"Test it with {at}. The right side is then ${sum(w) + c0}$, but ${left}$ is $1$.") for w in wrong],
             f"By De Moivre's theorem, ${left}$ is the {part} part of the expansion: ${ex}$. Replace ${idn}$ and collect terms. This gives $a = {key[0]}$, $b = {key[1]}$, $c = {key[2]}$.",
             f"Compare the {part} parts. Then use $\\sin^2\\theta + \\cos^2\\theta = 1$.", [f"Eq(simplify(expand_trig({lhs}) - ({rhs})), 0)"])


@Ii.kind("multi-step", 3, [
    ("8\\cos^4\\theta = \\cos 4\\theta + p\\cos 2\\theta + q", (4, 3), "\\left(z + \\frac{1}{z}\\right)^4 = \\left(z^4 + z^{-4}\\right) + 4\\left(z^2 + z^{-2}\\right) + 6", "16\\cos^4\\theta = 2\\cos 4\\theta + 8\\cos 2\\theta + 6", "8*cos(x)**4 - cos(4*x)-4*cos(2*x)-3", [((3, 4), "swapped", "The two numbers are in the wrong order."), ((8, 6), "not-halved", "These belong to $16\\cos^4\\theta$. Divide the whole equation by $2$."), ((4, 6), "not-halved", "The constant term has to be divided by $2$ as well.")], "z + \\frac{1}{z}"),
    ("8\\sin^4\\theta = \\cos 4\\theta + p\\cos 2\\theta + q", (-4, 3), "\\left(z - \\frac{1}{z}\\right)^4 = \\left(z^4 + z^{-4}\\right) - 4\\left(z^2 + z^{-2}\\right) + 6", "16\\sin^4\\theta = 2\\cos 4\\theta - 8\\cos 2\\theta + 6", "8*sin(x)**4 - cos(4*x)+4*cos(2*x)-3", [((4, 3), "sign", "For the sine use $z - \\frac{1}{z}$. The signs in the expansion alternate."), ((-8, 6), "not-halved", "These belong to $16\\sin^4\\theta$. Divide the whole equation by $2$."), ((-4, 6), "not-halved", "The constant term has to be divided by $2$ as well.")], "z - \\frac{1}{z}"),
    ("16\\cos^5\\theta = \\cos 5\\theta + p\\cos 3\\theta + q\\cos\\theta", (5, 10), "\\left(z + \\frac{1}{z}\\right)^5 = \\left(z^5 + z^{-5}\\right) + 5\\left(z^3 + z^{-3}\\right) + 10\\left(z + z^{-1}\\right)", "32\\cos^5\\theta = 2\\cos 5\\theta + 10\\cos 3\\theta + 20\\cos\\theta", "16*cos(x)**5 - cos(5*x)-5*cos(3*x)-10*cos(x)", [((10, 5), "swapped", "The two numbers are in the wrong order."), ((10, 20), "not-halved", "These belong to $32\\cos^5\\theta$. Divide the whole equation by $2$."), ((-5, 10), "sign", "All the terms in the expansion of $z + \\frac{1}{z}$ are added.")], "z + \\frac{1}{z}")])
def _(form, key, ex, mid, chk, wrong, base):
    return E(f"Let $z = e^{{i\\theta}}$. By expanding a power of ${base}$, the identity ${form}$ can be found. Find the pair $(p,\\ q)$.", T(*key), [(T(*w[0]), *w[1:]) for w in wrong],
             f"${ex}$. Since $z^n + z^{{-n}} = 2\\cos n\\theta$, this gives ${mid}$. Divide by $2$: $(p,\\ q) = {T(*key)[1:-1]}$.",
             "Pair the terms with opposite powers of $z$. What is $z^n + z^{-n}$?", [f"Eq(simplify(expand(expand_trig({chk})).subs(sin(x)**2, 1-cos(x)**2)), 0)" if "sin" not in chk else f"Eq(simplify({chk}), 0)"])


@Ii.kind("conceptual", 3, [(r3, Q(1, 6), 10), (sp.Integer(1), Q(1, 3), 20), (r2, Q(1, 4), 12)])
def _(c, q, n):
    v = 2 * sp.cos(q * n * sp.pi)
    return N(f"The complex number $z$ satisfies $z + \\frac{{1}}{{z}} = {L(c)}$. Find the value of $z^{{{n}}} + \\frac{{1}}{{z^{{{n}}}}}$.", v,
             [(v / 2, "factor-lost", "This is only the cosine. The sum is twice the cosine."), (-v, "sign", "Check the sign of the cosine again."), (c**n, "power-of-sum", "The power of a sum is not the sum of the powers."), (2, "no-reduction", "The sum is $2$ only when $z^n = 1$.")] if c**n != -v else
             [(v / 2, "factor-lost", "This is only the cosine. The sum is twice the cosine."), (-v, "sign", "Check the sign of the cosine again."), (2, "no-reduction", "The sum is $2$ only when $z^n = 1$.")],
             f"The equation $z^2 - {'' if c == 1 else L(c)}z + 1 = 0$ has the solutions $z = e^{{\\pm {eu(1, q)[3:-1]}}}$, since $2\\cos{pa(q)} = {L(c)}$. Then $z^{{{n}}} + z^{{-{n}}} = 2\\cos{pa(q * n)} = {L(v)}$.",
             "Write $z = e^{i\\theta}$. Then $z + \\frac{1}{z} = 2\\cos\\theta$.", [near(f"exp(I*pi*({q}))+exp(-I*pi*({q}))", c), near(f"exp({n}*I*pi*({q}))+exp(-{n}*I*pi*({q}))", v)])


@Ii.kind("find-the-mistake", 3, [(Q(1, 12), 6, "Oyuna"), (Q(1, 16), 4, "Mateo"), (Q(1, 9), 3, "Hana")])
def _(q, n, who):
    v = sp.expand(cis((Q(1, 2) - q) * n))
    s = sp.expand(sp.sin(q * n * sp.pi) + I * sp.cos(q * n * sp.pi))
    a, b = v.as_real_imag()
    t = f"\\left(\\sin{pa(q)} + i\\cos{pa(q)}\\right)^{n}"
    return N(f"{who} writes ${t} = \\sin{pa(q * n)} + i\\cos{pa(q * n)} = {C(s)}$. This is not correct. Find the correct exact value of the power.", v,
             [(s, "form-not-checked", "This repeats the mistake. In De Moivre's theorem the cosine must be the real part."), (sp.conjugate(v), "conjugate"), (-v, "opposite"), (-s, "wrong-argument", f"The argument of this number is ${pa(wr(Q(3, 2) - q * n))}$. The argument of the power is ${pa(wr((Q(1, 2) - q) * n))}$."), (b + a * I, "swapped", "The real and the imaginary part are exchanged.")],
             f"The theorem needs the cosine first. $\\sin{pa(q)} + i\\cos{pa(q)} = {eu(1, Q(1, 2) - q)}$, because $\\frac{{\\pi}}{{2}} - {pa(q)} = {pa(Q(1, 2) - q)}$. The power is ${eu(1, (Q(1, 2) - q) * n)} = {C(v)}$.",
             "Use $\\sin\\alpha = \\cos\\left(\\frac{\\pi}{2} - \\alpha\\right)$ to write the bracket in the correct form.", [near(f"(sin({q}*pi)+I*cos({q}*pi))**{n}", v)], f=C)


# ---------------------------------------------------------------- J
J = Part("J", 3, "Roots of complex numbers", "The equation has as many roots as its power. They are equally spaced on a circle.",
         "Find all the roots of a complex number and use their symmetry.",
         "If $z^n = Re^{i\\varphi}$, then $z = \\sqrt[n]{R}\\,e^{i(\\varphi + 2\\pi k)/n}$ for $k = 0,\\ 1,\\ \\ldots,\\ n - 1$.")


@J.kind("direct", 2, [
    ("z^3 = -8i", 3, -8 * I, "in the fourth quadrant", r3 - I, [(2 * I, "wrong-root", "This is a root, but it lies on the imaginary axis."), (-r3 - I, "wrong-root", "This is a root, but it lies in the third quadrant."), (r3 + I, "wrong-argument", "The cube of this number is $8i$, not $-8i$.")], "-\\frac{\\pi}{6}", "$-\\frac{\\pi}{2}$"),
    ("z^3 = -27", 3, sp.Integer(-27), "with a positive imaginary part", Q(3, 2) + 3 * r3 / 2 * I, [(sp.Integer(-3), "wrong-root", "This is the real root. Its imaginary part is $0$."), (Q(3, 2) - 3 * r3 / 2 * I, "wrong-root", "This is a root, but its imaginary part is negative."), (-Q(3, 2) + 3 * r3 / 2 * I, "wrong-argument", "The cube of this number is $27$, not $-27$.")], "\\frac{\\pi}{3}", "$\\pi$"),
    ("z^4 = -64", 4, sp.Integer(-64), "in the third quadrant", -2 - 2 * I, [(2 + 2 * I, "wrong-root", "This is a root, but it lies in the first quadrant."), (-2 + 2 * I, "wrong-root", "This is a root, but it lies in the second quadrant."), (-2 * r2, "wrong-argument", "The fourth power of this number is $64$, not $-64$.")], "-\\frac{3\\pi}{4}", "$\\pi$")])
def _(eq, n, w, t, v, wrong, a, ph):
    md = sp.Abs(v)
    return N(f"Find the root of the equation ${eq}$ that {'has' + t[4:] if t.startswith('with') else 'is represented by a point ' + t}. Give it in the form $a + bi$.", v, wrong,
             f"The right side has modulus ${sp.Abs(w)}$ and argument {ph}. So every root has modulus ${L(md)}$, and the arguments of the roots are ${pa(Q(2, n))}$ apart. The root {t} has the argument ${a}$, so it is ${C(v)}$.",
             "Find the modulus and one argument. The other arguments follow in equal steps.", [f"Eq(expand(({v})**{n}), {w})"], f=C)


@J.kind("figure", 2, [(3, 1 + 2 * I), (4, 2 + I), (3, -1 - 3 * I)])
def _(n, a):
    w = sp.expand(a**n)
    pts = [sp.N(a * sp.exp(2 * sp.pi * I * k / n)) for k in range(n)]
    P_ = [(round(float(sp.re(z)), 4), round(float(sp.im(z)), 4)) for z in pts]
    s = "triangle" if n == 3 else "square"
    sq = sp.expand(a * a)
    return N(f"The roots of the equation $z^{n} = w$ are the vertices of the {'equilateral triangle' if n == 3 else 'square'} shown in the Argand diagram. One root is the point $A$. Find $w$ in the form $a + bi$.", w,
             [(sp.conjugate(w), "conjugate"), (-w, "opposite"), (sq, "stops-early", "This is only the square of the root."), (sp.expand(sp.Integer(xy(a)[0])**n + sp.Integer(xy(a)[1])**n * I), "power-of-sum", "The real and the imaginary part cannot be raised to the power separately.")],
             f"$A$ represents ${C(a)}$. Every root satisfies $z^{n} = w$, so $w = ({C(a)})^{n}$. Here $({C(a)})^2 = {C(sq)}$ and " + (f"$({C(sq)})({C(a)}) = {C(w)}$." if n == 3 else f"$({C(sq)})^2 = {C(w)}$."),
             f"You need only one vertex of the {s}.", [f"Eq(expand(({a})**{n}), {w})"],
             plane(x=(-4, 4), y=(-4, 4), paths=[P_ + [P_[0]]], points=[(*xy(a), "A")], **ARGAND), f=C)


@J.kind("conceptual", 2, [(3, 1), (4, -1), (2, 5)])
def _(p, q):
    v = p * p - p * q + q * q
    g = lambda e: f"({p} {'-' if q < 0 else '+'} {'' if abs(q) == 1 else abs(q)}\\omega{e})"
    return N(f"Let $\\omega$ be a cube root of $1$ with $\\omega \\ne 1$. Find the value of ${g('')}{g('^2')}$.", v,
             [(p * p + q * q, "middle-lost", "The middle terms do not cancel. They contain $\\omega + \\omega^2$."), (p * p + p * q + q * q, "sign", "$\\omega + \\omega^2$ is $-1$, not $1$."), ((p + q)**2, "wrong-root", "This is the value for $\\omega = 1$.")],
             f"The product is ${p * p} {'-' if p * q < 0 else '+'} {abs(p * q)}(\\omega + \\omega^2) + {'' if q * q == 1 else q * q}\\omega^3$. Since $\\omega^3 = 1$ and $1 + \\omega + \\omega^2 = 0$, it equals ${p * p} {'-' if p * q > 0 else '+'} {abs(p * q)} + {q * q} = {v}$.",
             "What are $\\omega^3$ and $1 + \\omega + \\omega^2$?", [near(f"({p}+({q})*exp(2*pi*I/3))*({p}+({q})*exp(4*pi*I/3))", v)])


@J.kind("reverse", 3, [(Q(1, 10), Q(1, 2)), (Q(1, 12), Q(7, 12)), (Q(-5, 18), Q(7, 18))])
def _(a, b):
    n = Q(2) / (b - a)
    assert n.q == 1
    v = wr(n * a)
    f = lambda k, t: f"${tup(rat(k), pa(t))}$"
    return E(f"Two neighbouring roots of $z^n = w$ on the circle of roots have the arguments ${pa(a)}$ and ${pa(b)}$. Find the pair $(n,\\ \\arg w)$, where $-\\pi < \\arg w \\le \\pi$.", f(n, v),
             [(f(n, a), "stops-early", "This is the argument of a root. The argument of $w$ is $n$ times as large."), (f(2 * n, wr(2 * n * a)), "wrong-step", "The roots are $\\frac{2\\pi}{n}$ apart, not $\\frac{\\pi}{n}$."), (f(n, -v), "sign", "The argument of $w$ has the wrong sign.")],
             f"The step is ${pa(b)} - {br_(a)} = {pa(b - a)} = \\frac{{2\\pi}}{{n}}$, so $n = {n}$. Then $\\arg w = {n} \\cdot {br_(b)}" + (f" = {pa(n * b)}$. In the given interval this is ${pa(v)}$." if n * b != v else f" = {pa(v)}$.") if wr(n * b) == v else "",
             "How far apart are neighbouring roots?", [f"Eq(2*pi/{n}, ({b}-({a}))*pi)", near(f"arg(exp(I*pi*({a})*{n}))", f"{v}*pi")])


@J.kind("multi-step", 3, [
    ("\\cos\\frac{2\\pi}{5} + \\cos\\frac{4\\pi}{5}", Q(-1, 2), "z^5 = 1", "cos(2*pi/5)+cos(4*pi/5)", [(-1, "double-count", "This is the sum of all four real parts. Each cosine appears twice there."), (Q(1, 2), "sign", "The root $z = 1$ goes to the other side with a minus sign."), (0, "real-root-lost", "The sum of all roots is $0$, but the root $z = 1$ also has a real part.")],
     "Let $S$ be the sum of the cosines in the question. The roots of $z^5 = 1$ add up to $0$. Their real parts are $1$, and $\\cos\\frac{2\\pi}{5}$ and $\\cos\\frac{4\\pi}{5}$ twice each. So $1 + 2S = 0$ and $S = -\\frac{1}{2}$."),
    ("\\cos\\frac{\\pi}{7} + \\cos\\frac{3\\pi}{7} + \\cos\\frac{5\\pi}{7}", Q(1, 2), "z^7 = -1", "cos(pi/7)+cos(3*pi/7)+cos(5*pi/7)", [(1, "double-count", "This is the sum of six real parts. Each cosine appears twice there."), (Q(-1, 2), "sign", "The real root of $z^7 = -1$ is $-1$, not $1$."), (0, "real-root-lost", "The sum of all roots is $0$, but the root $z = -1$ also has a real part.")],
     "Let $S$ be the sum of the cosines in the question. The roots of $z^7 = -1$ add up to $0$. Their real parts are $-1$, and each of the three cosines twice. So $-1 + 2S = 0$ and $S = \\frac{1}{2}$."),
    ("\\cos\\frac{2\\pi}{9} + \\cos\\frac{4\\pi}{9} + \\cos\\frac{8\\pi}{9}", sp.Integer(0), "z^9 = 1", "cos(2*pi/9)+cos(4*pi/9)+cos(8*pi/9)", [(Q(-1, 2), "extra-term", "This sum also contains $\\cos\\frac{6\\pi}{9}$."), (-1, "double-count", "This is the sum of the real parts of all roots except $1$."), (Q(1, 2), "sign", "Here $\\cos\\frac{6\\pi}{9} = -\\frac{1}{2}$ has to be subtracted from $-\\frac{1}{2}$.")],
     "Let $S$ be the sum of the cosines in the question. The roots of $z^9 = 1$ add up to $0$, so $1 + 2\\left(S + \\cos\\frac{6\\pi}{9}\\right) = 0$. Since $\\cos\\frac{6\\pi}{9} = -\\frac{1}{2}$, we get $S = 0$.")])
def _(s, v, eq, chk, wrong, why):
    return N(f"By considering the sum of the roots of ${eq}$, find the exact value of ${s}$.", v, wrong, why, "The sum of the roots is $0$, so the sum of their real parts is $0$. Which roots have the same real part?", [near(chk, v)])


# ---------------------------------------------------------------- K
K = Part("K", 2, "Polynomials with real coefficients", "Complex roots come in conjugate pairs. Multiply a pair of factors first.",
         "Use conjugate roots to find the other roots and the coefficients of a polynomial.",
         "If the coefficients are real and $a + bi$ is a root, then $a - bi$ is a root, and $(z - a)^2 + b^2$ is a factor.")


@K.kind("reverse", 2, [(3 + I, 2), (1 + 2 * I, -3), (-2 + 3 * I, 1)])
def _(u, r):
    a, b = xy(u)
    m = a * a + b * b
    p = -(2 * a + r)
    return N(f"One root of ${poly([1, 'p', 'q', -m * r], 'z')} = 0$ is ${C(u)}$. The numbers $p$ and $q$ are real. Find the value of $p$.", p,
             [(-p, "sign", "This is the sum of the roots. The coefficient $p$ has the opposite sign."), (-(a + r), "conjugate-lost", "The sum has to include all three roots. The conjugate root counts too."), (r, "stops-early", "This is the real root."), (-(2 * a - r), "sign", "The sign of the real root is wrong.")],
             f"${C(sp.conjugate(u))}$ is also a root, and $({C(u)})({C(sp.conjugate(u))}) = {m}$. The product of the three roots is ${m * r}$, so the third root is ${r}$. The sum of the roots is ${2 * a} {sg(r)} = {2 * a + r}$, so $p = {p}$.",
             "Which other number must be a root? Then use the product of the roots.", [f"Eq(expand((z-({u}))*(z-({sp.conjugate(u)}))*(z-({r}))).coeff(z, 2), {p})", f"Eq(expand((z-({u}))*(z-({sp.conjugate(u)}))*(z-({r}))).subs(z, 0), {-m * r})"])


@K.kind("multi-step", 2, [(2, 1 + 3 * I), (1, 3 + 2 * I), (3, -1 + 2 * I)])
def _(c, u):
    a, b = xy(u)
    A_, B_ = 1 + c * c, (1 - a)**2 + b * b
    v = A_ * B_
    ci = C(c * I)
    return N(f"The polynomial $P(z) = z^4 + az^3 + bz^2 + cz + d$ has real coefficients. Two of its roots are ${ci}$ and ${C(u)}$. Find the value of $P(1)$.", v,
             [(c * c * (a * a + b * b), "wrong-value", "This is $P(0)$, the product of the roots."), ((1 - c * c) * B_, "i-squared", f"The factor for the roots $\\pm {ci}$ is $z^2 + {c * c}$, not $z^2 - {c * c}$."), (A_ * ((1 + a)**2 + b * b), "sign", f"The factor for the other pair is $({root(a, 'z')})^2 + {b * b}$. Check the sign in the bracket.")],
             f"The other two roots are ${C(-c * I)}$ and ${C(sp.conjugate(u))}$. So $P(z) = (z^2 + {c * c})\\left(({root(a, 'z')})^2 + {b * b}\\right)$ and $P(1) = {A_} \\cdot {B_} = {v}$.",
             "Write $P(z)$ as a product of two quadratic factors. You do not need the coefficients.", [f"Eq(expand((1-{c}*I)*(1+{c}*I)*(1-({u}))*(1-({sp.conjugate(u)}))), {v})"])


@K.kind("conceptual", 2, [([3, 2 - I, 5 * I],), ([1 + I, 1 - I, -2, 4 * I, 3],), ([I, 2 * I, 1 + I, 5],)])
def _(rs):
    rs = [sp.sympify(t) for t in rs]
    allr = set(rs) | {sp.conjugate(t) for t in rs}
    v, g = len(allr), len(rs)
    add = [t for t in allr if t not in rs]
    add.sort(key=lambda t: rs.index(sp.conjugate(t)))
    dbl = sum(1 if sp.im(t) == 0 else 2 for t in rs)
    nr = sum(1 for t in rs if sp.im(t) == 0)
    return N(f"A polynomial has real coefficients. The numbers ${',\\ '.join(C(t) for t in rs)}$ are some of its roots. Find the least possible degree of the polynomial.", v,
             [(g, "conjugate-lost", "The coefficients are real, so the conjugates of the complex roots are roots too."), (2 * g, "reals-doubled", "A real number is its own conjugate, so it does not bring a second root."), (dbl, "double-count", "Two of the given numbers are already a conjugate pair."), (v - nr, "reals-lost", "The real roots count too.")],
             f"The {'conjugates' if len(add) > 1 else 'conjugate'} ${',\\ '.join(C(t) for t in add)}$ must also be {'roots' if len(add) > 1 else 'a root'}. This makes ${g} + {len(add)} = {v}$ different roots, and a polynomial of degree ${v}$ is enough.",
             "Which other numbers must be roots? Is a conjugate already in the list?", [f"Eq({g} + {len(add)}, {v})", f"Eq(degree({'*'.join(f'(z-({t}))' for t in allr)}, z), {v})"])


@K.kind("figure", 2, [(-1, 2 + I, 2, (-4, 12)), (2, -1 + I, -3, (-4, 16)), (1, 1 + 2 * I, -2, (-4, 12))])
def _(r, u, a, yr):
    p, q = xy(u)
    m = p * p + q * q
    y0 = -a * r * m
    f = lambda x: a * (x - r) * ((x - p)**2 + q * q)
    return N(f"The graph of $y = f(x)$ is shown, where $f$ is a cubic polynomial with real coefficients. One root of $f(x) = 0$ is ${C(u)}$. The graph meets the axes at the two marked points. Find the coefficient of $x^3$ in $f(x)$.", a,
             [(-a, "sign", "Check the sign with the end behaviour of the graph."), (1, "leading-one", f"With this coefficient the graph would meet the $y$-axis at ${-r * m}$."), (Q(y0, -r * p * p), "imaginary-part-lost", f"The constant term of the quadratic factor is ${m}$, not ${p * p}$."), (y0, "read-off", "This is the $y$-intercept. The other factors also have values at $x = 0$.")],
             f"The roots are ${r}$ and ${C(u)}$ with its conjugate, so $f(x) = a({root(r)})\\left(({root(p)})^2 + {q * q}\\right)$. The $y$-intercept gives $f(0) = {-r * m}a = {y0}$, so $a = {a}$.".replace(" = -1a", " = -a").replace(" = 1a", " = a"),
             "Write $f(x)$ as $a$ times three factors. Then use the point on the $y$-axis.", [f"Eq(expand(({a})*(x-({r}))*(x-({u}))*(x-({sp.conjugate(u)}))).subs(x, 0), {y0})"],
             plane(x=(-6, 6), y=yr, paths=curve(f, (-6, 6), yr, 480), points=[(r, 0), (0, y0)]))


@K.kind("multi-step", 3, [(2, 2, 13), (-3, 1, 10), (4, -1, 5)])
def _(r, a, m):
    k = m + 2 * a * r
    s = 2 * a + r
    assert a * a < m
    return N(f"The equation ${poly([1, -s, 'k', -m * r], 'z')} = 0$ has a real coefficient $k$. It has one real root and two complex roots with modulus $\\sqrt{{{m}}}$. Find the value of $k$.", k,
             [(2 * a * r, "one-product", "The product of the two complex roots is missing."), (m, "one-product", "This is only the product of the two complex roots. The products with the real root are missing."), (m - 2 * a * r, "sign", "Check the sign of the products with the real root.")],
             f"The complex roots are conjugates, so their product is ${m}$. The product of all roots is ${m * r}$, so the real root is ${r}$. The sum of the roots is ${s}$, so the complex roots add up to ${2 * a}$. Then $k = {m} + {br(r)} \\cdot {br(2 * a)} = {k}$.",
             "What is the product of a complex number and its conjugate?", [f"Eq(expand((z-({r}))*(z**2-({2 * a})*z+{m})).coeff(z, 1), {k})", f"Eq(expand((z-({r}))*(z**2-({2 * a})*z+{m})).coeff(z, 2), {-s})"])


# ---------------------------------------------------------------- L
Ll = Part("L", 2, "Proof", "Say exactly what is assumed and what follows from it.",
          "Follow and complete proofs by induction and find counterexamples.",
          "In an induction, the case $n = k$ is assumed and must be used to prove the case $n = k + 1$. One counterexample is enough to disprove a claim.")


@Ll.kind("direct", 1, [("n^2 + n + 11", "n**2+n+11"), ("n^2 - n + 17", "n**2-n+17"), ("2n^2 + 5", "2*n**2+5")])
def _(t, e):
    f = lambda k: int(sp.sympify(e).subs("n", k))
    v = next(k for k in range(1, 99) if not sp.isprime(f(k)))
    nx = next(k for k in range(v + 1, 99) if not sp.isprime(f(k)))
    d = min(sp.factorint(f(v)))
    fb = lambda k: f"For $n = {k}$ the value is ${f(k)}$, which is prime."
    return N(f"Consider the claim “${t}$ is a prime number for every positive integer $n$.” Find the smallest value of $n$ that is a counterexample.", v,
             [(v - 1, "still-prime", fb(v - 1)), (nx, "not-smallest", "This is a counterexample, but there is a smaller one."), (v - 2, "still-prime", fb(v - 2)), (v - 3, "still-prime", fb(v - 3))] if v > 3 else [(v - 1, "still-prime", fb(v - 1)), (nx, "not-smallest", "This is a counterexample, but there is a smaller one."), (f(v), "value-for-n", "This is the value of the expression, not the value of $n$.")],
             f"For $n = {v}$ the value is ${f(v)} = {d} \\cdot {f(v) // d}$, which is not prime. For every smaller positive integer the value is prime.",
             "Calculate the values in order and test each one for a factor. A table on a calculator helps.", [f"Eq(isprime(({e}).subs(n, {v})), False)", *[f"Eq(isprime(({e}).subs(n, {j})), True)" for j in range(1, v)]])


@Ll.kind("recall", 2, [
    ("1 \\cdot 2 + 2 \\cdot 3 + \\cdots + n(n+1) = \\frac{n(n+1)(n+2)}{3}", "(k+1)(k+2)", [("k(k+1)", "last-term", "This is the last term of the assumed sum. It is already there."), ("(k+1)^2", "partial-substitution", "Replace every $n$ in $n(n+1)$ by $k + 1$, also the one in the bracket."), ("(k+2)(k+3)", "one-too-far", "This is the term for $n = k + 2$.")], ("n*(n+1)", "n*(n+1)*(n+2)/3")),
    ("1 + 4 + 7 + \\cdots + (3n - 2) = \\frac{n(3n-1)}{2}", "3k + 1", [("3k - 2", "last-term", "This is the last term of the assumed sum. It is already there."), ("3k - 1", "partial-substitution", "Replace $n$ by the whole of $k + 1$, so $3(k + 1) - 2$."), ("3k + 4", "one-too-far", "This is the term for $n = k + 2$.")], ("3*n-2", "n*(3*n-1)/2")),
    ("1 \\cdot 2 + 2 \\cdot 2^2 + 3 \\cdot 2^3 + \\cdots + n \\cdot 2^n = (n-1)2^{n+1} + 2", "(k+1)2^{k+1}", [("k \\cdot 2^k", "last-term", "This is the last term of the assumed sum. It is already there."), ("(k+1)2^k", "partial-substitution", "The exponent changes too. Replace every $n$ by $k + 1$."), ("(k+2)2^{k+2}", "one-too-far", "This is the term for $n = k + 2$.")], ("n*2**n", "(n-1)*2**(n+1)+2"))])
def _(claim, key, wrong, chk):
    return E(f"A proof by induction shows that ${claim}$ for every positive integer $n$. The case $n = k$ is assumed. Write down the term, in terms of $k$, that must be added to both sides to reach the case $n = k + 1$.", f"${key}$",
             [(f"${w}$", g, x) for w, g, x in wrong], f"The sum for $n = k + 1$ has one more term than the sum for $n = k$. It is the general term with $n$ replaced by $k + 1$, which is ${key}$.",
             "What is the next term of the sum on the left?", [f"Eq(simplify(expand(({chk[1]}).subs(n, k+1) - ({chk[1]}).subs(n, k) - ({chk[0]}).subs(n, k+1))), 0)", near(f"(({chk[0]}).subs(n, k+1)).subs(k, 5)", {"(k+1)(k+2)": "6*7", "3k + 1": "16", "(k+1)2^{k+1}": "6*64"}[key])])


@Ll.kind("multi-step", 2, [(5, 3, 4), (7, 5, 6), (4, 2, 6)])
def _(b, c, d):
    e = Q(-c * (b - 1), d)
    return E(f"Let $f(n) = {b}^n + {c}$. In a proof by induction that $f(n)$ is divisible by ${d}$ for every positive integer $n$, it is assumed that $f(k) = {d}m$, where $m$ is an integer. Then $f(k+1) = {d}(pm + q)$. Find the pair of integers $(p,\\ q)$.", T(b, e),
             [(T(b, -e), "sign", f"From ${b}^k + {c} = {d}m$ we get ${b}^k = {d}m - {c}$, with a minus sign."), (T(b, 0), "constant-lost", f"$f(k+1)$ is not ${b}f(k)$. The number ${c}$ is not multiplied by ${b}$ in $f(k+1)$."), (T(b * d, e * d), "factor-not-taken", f"The factor ${d}$ is already in front of the bracket.")],
             f"${b}^k = {d}m - {c}$. So $f(k+1) = {b} \\cdot {b}^k + {c} = {b}({d}m - {c}) + {c} = {b * d}m - {c * (b - 1)} = {d}({b}m - {-e})$.",
             f"Write ${b}^k$ in terms of $m$. Then use ${b}^{{k+1}} = {b} \\cdot {b}^k$.", [f"Eq(expand({b}*({d}*m-{c})+{c}), expand({d}*({b}*m+({e}))))"])


@Ll.kind("compare", 2, [("2^n > n^2", "2**n", "n**2", (1, 4, 6)), ("n! > 3^n", "factorial(n)", "3**n", (6, 5, 8)), ("3^n > n^4", "3**n", "n**4", (1, 7, 9))])
def _(t, l, r, wrong):
    f = lambda e, k: int(sp.sympify(e).subs("n", k))
    ok = lambda k: f(l, k) > f(r, k)
    v = max(k for k in range(1, 40) if not ok(k)) + 1

    def fb(k):
        if k > v:
            return "The inequality is true from here on, but a smaller first value is possible."
        if ok(k):
            j = next(j for j in range(k, 40) if not ok(j))
            return f"The inequality is true for $n = {k}$, but not for $n = {j}$."
        return f"For $n = {k}$ the left side is ${f(l, k)}$ and the right side is ${f(r, k)}$, so the inequality is not true."
    return N(f"The inequality ${t}$ is true for every integer $n \\ge N$. An induction proof should begin at the smallest possible value of $N$. Find this value.", v,
             [(k, "base-case", fb(k)) for k in wrong],
             f"For $n = {v - 1}$: ${f(l, v - 1)}$ and ${f(r, v - 1)}$, so the inequality is not true. For $n = {v}$: ${f(l, v)} > {f(r, v)}$. From here on the left side grows faster, so $N = {v}$.",
             "Make a table of both sides for small values of $n$.", [f"({l}).subs(n, {v}) > ({r}).subs(n, {v})", f"({l}).subs(n, {v - 1}) <= ({r}).subs(n, {v - 1})", f"({l}).subs(n, {v + 1}) > ({r}).subs(n, {v + 1})"])


@Ll.kind("explain", 2, [
    ("The sum of two irrational numbers is irrational.", "Sometimes", "Only for positive numbers", "$\\sqrt{2} + \\sqrt{3}$ is irrational, but $\\sqrt{2} + (3 - \\sqrt{2}) = 3$ is rational.", "Try $\\sqrt{2}$ with different partners."),
    ("The sum of a rational number and an irrational number is irrational.", "Always", "Only for positive numbers", "Suppose $a$ is rational, $b$ is irrational and $a + b = c$ is rational. Then $b = c - a$ is a difference of rational numbers, so it is rational. This is a contradiction.", "Suppose the sum is rational. What follows for the irrational number?"),
    ("The product of a non-zero rational number and an irrational number is rational.", "Never", "Only for integers", "Suppose $a \\ne 0$ is rational, $b$ is irrational and $ab = c$ is rational. Then $b = \\frac{c}{a}$ is rational. This is a contradiction.", "Suppose the product is rational and solve for the irrational number.")])
def _(s, a, extra, why, hint):
    fb = {"Always": "Look for one example in which the statement is false.", "Never": "Look for one example in which the statement is true.",
          "Sometimes": "There is a proof that covers every case. Suppose the opposite and look for a contradiction."}
    if a == "Sometimes":
        fb["Always"], fb["Never"] = "There is a pair of irrational numbers with a rational sum.", "There are many pairs of irrational numbers with an irrational sum."
    return E(f"Is this statement true always, sometimes or never? “{s}” Answer with one word.", a, [(o, "quantifier", fb[o]) for o in ("Always", "Sometimes", "Never") if o != a] + [(extra, "extra-condition", "The sign or the kind of number does not decide this.")],
             why, hint, None)


# ---------------------------------------------------------------- M
M = Part("M", 2, "Systems of linear equations", "Remove one unknown at a time. The last row tells you how many solutions there are.",
         "Solve systems of three equations and decide between one solution, no solutions and infinitely many.",
         "A last row $0 = 0$ means infinitely many solutions. A last row $0 = d$ with $d \\ne 0$ means no solutions.")


def eq3(a, b, c, d):
    out = ""
    for k, v in ((a, "x"), (b, "y"), (c, "z")):
        if k == 0:
            continue
        s = k + v if isinstance(k, str) else ("" if abs(k) == 1 else str(abs(k))) + v
        neg = not isinstance(k, str) and k < 0
        out = ("-" if neg else "") + s if not out else out + (" - " if neg else " + ") + s
    return f"{out} = {d}"


@M.kind("modelling", 1, [((2, 5, 1), (("Anu", 1, 2, 1), ("Bilal", 2, 1, 3), ("Chen", 1, 1, 2)), ("tea", "soup", "bread"), "t,\\ s,\\ b"),
                         ((3, 4, 7), (("Dana", 2, 1, 1), ("Erdene", 1, 3, 1), ("Farah", 1, 1, 2)), ("juice", "cake", "salad"), "j,\\ c,\\ s"),
                         ((6, 2, 3), (("Goran", 1, 1, 2), ("Hulan", 2, 1, 1), ("Iris", 1, 3, 1)), ("pizza", "water", "fruit"), "p,\\ w,\\ f")])
def _(pr, rows, nm, tp):
    tot = [sum(a * b for a, b in zip(pr, r[1:])) for r in rows]
    assert sp.Matrix([r[1:] for r in rows]).det() != 0

    def fb(w):
        j = next(j for j, r in enumerate(rows) if sum(a * b for a, b in zip(w, r[1:])) != tot[j])
        return f"With these prices {rows[j][0]} would pay ${sum(a * b for a, b in zip(w, rows[j][1:]))}$ dollars, not ${tot[j]}$ dollars."
    a, b, c = pr
    ls = tp.split(",\\ ")
    es = [" + ".join(("" if k == 1 else str(k)) + l for k, l in zip(r[1:], ls)) + f" = {t}" for r, t in zip(rows, tot)]
    return E(f"The table shows how many portions three people order in a café and how much each person pays. Find the prices of one {nm[0]}, one {nm[1]} and one {nm[2]} in dollars, as $({tp})$.{table(['', *nm, 'total'], [[r[0], *[f'${k}$' for k in r[1:]], f'${t}$'] for r, t in zip(rows, tot)])}", T(*pr),
             [(T(*w), g, fb(w)) for w, g in (((b, a, c), "swapped"), ((a, c, b), "swapped"), ((a + 1, b - 1, c), "one-condition"), ((a, b + 1, c - 1), "one-condition"))],
             f"The equations are ${es[0]}$, ${es[1]}$ and ${es[2]}$. Removing one letter at a time gives $({tp}) = {T(*pr)[1:-1]}$. A calculator can solve the system directly.",
             "Write one equation for each person.", [f"Eq({'+'.join(f'{k}*{p}' for k, p in zip(r[1:], pr))}, {t})" for r, t in zip(rows, tot)] + [f"Ne(Matrix({[list(r[1:]) for r in rows]}).det(), 0)"])


@M.kind("figure", 2, [((1, 0, -4), (1, -2), 2, -2, (1, 2, -1, 3), (3, 1, 5)), ((1, -1, -6), (1, -3), 3, -2, (1, 1, 2, 4), (2, -1, 1)), ((1, 0, -25), (1, 5), -5, 5, (1, -3, 1, 2), (4, 1, 7))])
def _(q, l, inf, v, R1, R2):
    qe = f"k^2 - {'k - ' if q[1] else ''}{-q[2]}"
    le = f"k {sg(l[1])}"
    return N(f"Elimination changes a system of equations in $x$, $y$ and $z$ into the rows shown. The number $k$ is a real constant. Find the value of $k$ for which the system has no solutions.{table(['$x$', '$y$', '$z$', 'right side'], [[f'${t}$' for t in R1], [f'${t}$' for t in (0, *R2)], ['$0$', '$0$', f'${qe}$', f'${le}$']])}", v,
             [(inf, "zero-row", "With this value the last row is $0 = 0$. The system then has infinitely many solutions."), (-l[1] + 1 if -l[1] + 1 not in (v, inf) else -l[1] + 2, "unique-case", "With this value the coefficient of $z$ is not zero, so there is exactly one solution."), (0, "unique-case", "With this value the coefficient of $z$ is not zero, so there is exactly one solution.")],
             f"The last row is $({qe})z = {le}$. The left side is zero for $k = {inf}$ and $k = {v}$. For $k = {inf}$ the row is $0 = 0$. For $k = {v}$ it is $0 = {v + l[1]}$, which is impossible. So $k = {v}$.",
             "What must the last row look like when there are no solutions?", [f"Eq((x**2+({q[1]})*x+({q[2]})).subs(x, {v}), 0)", f"Ne({v}+({l[1]}), 0)", f"Eq({inf}+({l[1]}), 0)"])


@M.kind("multi-step", 2, [(3, 3, 2, -3), (4, -1, -3, 1), (1, 5, -2, 4)])
def _(x0, y0, dx, dy):
    e1, e2 = (1, 1, -(dx + dy), x0 + y0), (1, 2, -(dx + 2 * dy), x0 + 2 * y0)
    f = lambda c, m: f"$x = {c} {'-' if m < 0 else '+'} {'' if abs(m) == 1 else abs(m)}t$"
    return E(f"The equations ${eq3(*e1)}$ and ${eq3(*e2)}$ have infinitely many common solutions. Let $z = t$. Find $x$ in terms of $t$.", f(x0, dx),
             [(f(y0, dy), "wrong-letter", "This is the expression for $y$."), (f(x0, -dx), "sign", "The sign of the term with $t$ is wrong."), (f(x0 + y0, dx + dy), "y-left-out", "This leaves out $y$. Find $y$ in terms of $t$ and substitute it.")],
             f"Subtract the first equation from the second: ${eq3(0, 1, e2[2] - e1[2], e2[3] - e1[3])}$, so $y = {y0} {'-' if dy < 0 else '+'} {'' if abs(dy) == 1 else abs(dy)}t$. Then $x = {x0 + y0} - y {'-' if e1[2] > 0 else '+'} {'' if abs(e1[2]) == 1 else abs(e1[2])}t = {f(x0, dx)[5:-1]}$.",
             "Subtract the equations to remove $x$ and find $y$ first.", [f"Eq(expand(({x0}+({dx})*t)+({y0}+({dy})*t)+({e1[2]})*t), {e1[3]})", f"Eq(expand(({x0}+({dx})*t)+2*({y0}+({dy})*t)+({e2[2]})*t), {e2[3]})"])


@M.kind("reverse", 3, [((1, 3, 0), (2, -1, 1), (2, 1)), ((4, -2, 0), (-1, 3, 1), (3, 2)), ((0, 5, 0), (3, 2, 1), (1, -4))])
def _(p, d, ab):
    a, b = ab
    c = -(a * d[0] + b * d[1])
    e = a * p[0] + b * p[1]
    t = lambda u, v: (rat(u) + (f" {'-' if v < 0 else '+'} {'' if abs(v) == 1 else abs(v)}t")) if u else ("-" if v < 0 else "") + ("" if abs(v) == 1 else str(abs(v))) + "t"
    line = tup(t(p[0], d[0]), t(p[1], d[1]), "t")
    return E(f"Two equations in $x$, $y$ and $z$ have the common solutions $(x,\\ y,\\ z) = {line}$ for every real number $t$. When the equation ${eq3(a, b, 'c', 'd')}$ is added, all these solutions remain. Find the pair of constants $(c,\\ d)$.", T(c, e),
             [(T(-c, e), "sign", "The terms with $t$ must add up to zero. Check the sign of $c$."), (T(e, c), "swapped"), (T(0, e), "parameter-lost", "The terms with $t$ do not cancel for this value of $c$."), (T(c, -e), "sign", "Put $t = 0$ into the equation to check $d$.")],
             f"Substitute the solution: the terms without $t$ give $d = {a} \\cdot {br(p[0])} {'-' if b < 0 else '+'} {abs(b)} \\cdot {br(p[1])} = {e}$. The terms with $t$ must cancel: ${a * d[0]} {sg(b * d[1])} + c = 0$, so $c = {c}$.",
             "Substitute the solution. The equation must be true for every value of $t$.", [f"Eq(expand({a}*({p[0]}+({d[0]})*t)+({b})*({p[1]}+({d[1]})*t)+({c})*t), {e})"])


@M.kind("figure", 2, [((1, -2, -3), (-1, 1, 4)), ((-1, 2, 3), (-2, 1, 2)), ((2, 1, -4), (-2, -1, 1))])
def _(co, xs):
    a, b, c = co
    f = lambda x, k=co: k[0] * x * x + k[1] * x + k[2]
    pts = [(x, f(x)) for x in xs]

    def fb(w):
        x = next(x for x in xs if f(x, w) != f(x))
        return f"For $x = {x}$ this gives $y = {f(x, w)}$, not ${f(x)}$."
    ex = [f"{rat(x * x) if x * x > 1 else ''}a {'-' if x < 0 else '+'} {'' if abs(x) == 1 else abs(x)}b + c = {y}" for x, y in pts]
    return E("The graph of $y = ax^2 + bx + c$ passes through the three marked points. Find $(a,\\ b,\\ c)$.", T(*co),
             [(T(*w), g, fb(w)) for w, g in (((a, -b, c), "sign"), ((-a, b, c), "sign"), ((a, b, -c), "sign"), ((c, b, a), "swapped"))],
             f"The points give ${ex[0]}$, ${ex[1]}$ and ${ex[2]}$. Subtract the equations in pairs to remove $c$, then solve for $a$ and $b$: $(a,\\ b,\\ c) = {T(*co)[1:-1]}$.",
             "Each point gives one linear equation in $a$, $b$ and $c$.", [f"Eq(({a})*({x})**2+({b})*({x})+({c}), {y})" for x, y in pts],
             plane(x=(-6, 6), y=(-6, 6), points=pts))


@M.kind("reverse", 3, [((1, 2, 1, 4), (2, 1, -1, 1), -1, 1, 3), ((1, -1, 2, 3), (2, 1, 1, 5), 1, 2, 10), ((1, 1, -2, 2), (3, -2, 1, 7), -1, 1, 1)])
def _(R1, R2, al, be, rhs):
    R3 = [al * p + be * q for p, q in zip(R1, R2)]
    k = R3[2]
    assert R3[3] != rhs
    det = lambda t: sp.Matrix([R1[:3], R2[:3], [R3[0], R3[1], t]]).det()
    wrong = [w for w in (-k, R1[2] + R2[2], R3[3], k + 1, 0) if det(w) != 0]
    com = {(-1, 1): "the second equation minus the first", (1, 2): "the first equation plus twice the second"}[(al, be)]
    return N(f"Three planes have the equations ${eq3(*R1)}$, ${eq3(*R2)}$ and ${eq3(R3[0], R3[1], 'k', rhs)}$. Find the value of $k$ for which the planes have no common point.", k,
             [(w, "unique-case", "With this value the system has exactly one solution, so the planes meet in one point.") for w in wrong],
             f"The coefficients of $x$ and $y$ in the third equation are those of {com}. The same combination has ${R3[2]}z$ on the left and ${R3[3]}$ on the right. For $k = {k}$ the left sides agree, but ${R3[3]} \\ne {rhs}$, so there are no solutions. For every other $k$ there is exactly one.".replace("$1z$", "$z$"),
             "Use elimination. When does the last row have only zeros on the left?", [f"Eq(solve(Matrix([{list(R1[:3])}, {list(R2[:3])}, [{R3[0]}, {R3[1]}, k]]).det(), k)[0], {k})", f"Ne({al}*({R1[3]})+{be}*({R2[3]}), {rhs})"])


# ---------------------------------------------------------------- N
Nn = Part("N", 3, "Exam-style problems", "Two or more topics meet here. Decide which result the next step needs.",
          "Join partial fractions, expansions, complex roots, De Moivre's theorem and counting in one solution.",
          "Write down what is given in the form that the next step needs, then use it.")


@Nn.kind("multi-step", 3, [(2, 3, 2), (-3, 2, -1), (4, 5, 1)])
def _(c, A_, B_):
    p, q, v = A_ + B_, A_ - c * B_, A_ + c * c * B_
    f2 = f"1 {'-' if c < 0 else '+'} {abs(c)}x"
    s = lambda t: f"{'-' if t < 0 else '+'} {'' if abs(t) == 1 else abs(t)}"
    return N(f"Let $f(x) = \\frac{{ax + b}}{{(1 - x)({f2})}}$, where $a$ and $b$ are constants. The expansion of $f(x)$ in ascending powers of $x$ begins ${p} {s(q)}x + mx^2$. Find the value of $m$.", v,
             [(A_ + c * B_, "power-lost", "The coefficient in the second factor has to be squared for the term in $x^2$."), (A_ - c * c * B_, "sign", "The square of the coefficient in the second factor is positive."), (p, "wrong-term", "This is the constant term.")],
             f"Write $f(x) = \\frac{{A}}{{1 - x}} + \\frac{{B}}{{{f2}}}$. The expansions give $A + B = {p}$ and $A {'-' if c > 0 else '+'} {abs(c)}B = {q}$, so $A = {A_}$ and $B = {B_}$. Then $m = A + {c * c}B = {v}$.",
             "Write $f(x)$ with partial fractions $\\frac{A}{1-x}$ and a second one with $B$. Expand both.", [f"Eq(series(({A_})/(1-x)+({B_})/(1+({c})*x), x, 0, 3).removeO().coeff(x, 2), {v})", f"Eq(series(({A_})/(1-x)+({B_})/(1+({c})*x), x, 0, 3).removeO().coeff(x, 1), {q})"])


@Nn.kind("multi-step", 3, [(-2, 1 + 3 * I), (3, -1 + 2 * I), (1, 4 + I)])
def _(r, u):
    a, b = xy(u)
    m = a * a + b * b
    cs = [1, -(2 * a + r), m + 2 * a * r, -m * r]
    v = b * abs(a - r)
    return N(f"One root of ${poly(cs, 'z')} = 0$ is ${C(u)}$. The three roots are the vertices of a triangle in the Argand diagram. Find the area of the triangle.", v,
             [(2 * v, "half-lost", "The area of a triangle has the factor $\\frac{1}{2}$."), (Q(v, 2), "half-base", f"The side between the two complex roots has length ${2 * b}$, not ${b}$."), (b * abs(a), "wrong-vertex", "This takes the origin as the third vertex. Find the real root."), (b * abs(a + r), "sign", "Check the sign of the real root.")],
             f"${C(sp.conjugate(u))}$ is also a root. The product of the roots is ${m * r}$ and ${m}$ comes from the complex pair, so the real root is ${r}$. The base between the complex roots is ${2 * b}$ and the height is $|{a} {sg(-r)}| = {abs(a - r)}$. The area is $\\frac{{1}}{{2}} \\cdot {2 * b} \\cdot {abs(a - r)} = {v}$.",
             "Find the other two roots and make a sketch.", [f"Eq(expand((z-({r}))*(z-({u}))*(z-({sp.conjugate(u)}))), z**3+({cs[1]})*z**2+({cs[2]})*z+({cs[3]}))", f"Eq(Rational(1,2)*{2 * b}*Abs({a}-({r})), {v})"])


@Nn.kind("multi-step", 3, [(Q(1, 3), sp.Integer(1)), (Q(2, 3), sp.Integer(-1)), (Q(1, 4), r2)])
def _(q, k):
    f = lambda t: f"${pa(t)}$"
    a = q / 3
    ks = L(abs(k))
    return E(f"De Moivre's theorem gives $\\cos 3\\theta = 4\\cos^3\\theta - 3\\cos\\theta$. The greatest root of $8x^3 - 6x {'-' if k > 0 else '+'} {ks} = 0$ is $\\cos\\alpha$, where $0 < \\alpha < \\pi$. Find $\\alpha$ in terms of $\\pi$.", f(a),
             [(f(q), "stops-early", "This is the angle $3\\theta$. Divide it by $3$."), (f((2 - q) / 3), "not-greatest", "The cosine of this angle is a root, but the cosine of a smaller angle is greater."), (f((2 + q) / 3), "not-greatest", "The cosine of this angle is a root, but it is the least one.")],
             f"With $x = \\cos\\theta$ the equation becomes $2\\cos 3\\theta = {L(k)}$, so $\\cos 3\\theta = {L(k / 2)}$ and $3\\theta = {pa(q)},\\ {pa(2 - q)},\\ {pa(2 + q)}$. The smallest angle has the greatest cosine: $\\alpha = {pa(a)}$.",
             "Put $x = \\cos\\theta$. What does the equation say about $\\cos 3\\theta$?", [near(f"8*cos({a}*pi)**3-6*cos({a}*pi)-({k})", 0), f"N(cos({a}*pi)) > N(cos(({2 - q})*pi/3))", f"N(cos({a}*pi)) > N(cos(({2 + q})*pi/3))"])


@Nn.kind("multi-step", 3, [(Q(1, 2), Q(2, 3)), (Q(1, 3), Q(1, 3)), (Q(3, 4), Q(1, 2))])
def _(r, q):
    c, s = sp.cos(q * sp.pi), sp.sin(q * sp.pi)
    den = 1 - 2 * r * c + r * r
    v = (1 - r * c) / den
    fr = lambda n: rat(r**n) if n == 1 else (rat(r**n))
    return N(f"The series $1 + {fr(1)}\\cos\\theta + {fr(2)}\\cos 2\\theta + {fr(3)}\\cos 3\\theta + \\cdots$ is the real part of $1 + z + z^2 + z^3 + \\cdots$ with $z = {fr(1)}e^{{i\\theta}}$. Find the exact sum of the series with cosines for $\\theta = {pa(q)}$.", v,
             [(1 / (1 - r), "angle-lost", "This is the sum for $\\theta = 0$, where every cosine is $1$."), (1 / (1 - r * c), "real-part-early", "The real part of $\\frac{1}{1 - z}$ is not $1$ divided by the real part of $1 - z$."), ((1 + r * c) / (1 + 2 * r * c + r * r), "sign", "The denominator is $1 - z$, not $1 + z$."), (r * s / den, "imaginary-part", "This is the imaginary part of the sum.")],
             f"The geometric series has the sum $\\frac{{1}}{{1 - z}}$. Here $z = {C(sp.expand(r * cis(q)))}$, so $1 - z = {C(sp.expand(1 - r * cis(q)))}$. Multiply by the conjugate: the real part of $\\frac{{1}}{{1 - z}}$ is $\\frac{{\\mathrm{{Re}}(1 - z)}}{{|1 - z|^2}} = {rat(1 - r * c)} \\div {rat(den)} = {rat(v)}$.",
             "Find the sum of the geometric series first. Then take the real part.", [near(f"re(1/(1-({r})*exp(I*pi*({q}))))", v)])


@Nn.kind("figure", 3, [8, 10, 12])
def _(n):
    v = n // 2 * (n - 2)
    return N(f"The ${n}$ roots of $z^{{{n}}} = 1$ are marked on the circle. Three of them are joined to form a triangle. How many of these triangles are right-angled?", v,
             [(comb(n, 3), "no-condition", "This counts all triangles."), (n // 2, "one-case", "This counts only the diameters. The third vertex can still be placed."), (n * (n - 2), "double-count", "Each diameter was counted from both ends."), (n // 2 * (n - 1), "vertex-used", "The third vertex must be different from both ends of the diameter.")],
             f"By Thales' theorem, a triangle on the circle is right-angled exactly when one side is a diameter. There are ${n // 2}$ diameters, because $-z$ is a root whenever $z$ is. For each one the third vertex can be any of the other ${n - 2}$ roots: ${n // 2} \\cdot {n - 2} = {v}$.",
             "When does a triangle with its vertices on a circle have a right angle?", [f"Eq({n}/2*({n}-2), {v})", f"Eq(binomial({n},1)*binomial({n}-2,1)/2, {v})"],
             plane(x=(-2, 2), y=(-2, 2), xStep=1, yStep=1, paths=[circ(0, 0, 1)], points=[(round(math.cos(2 * math.pi * k / n), 4), round(math.sin(2 * math.pi * k / n), 4)) for k in range(n)], **ARGAND))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Look for the structure before you calculate.",
         "Use symmetry and structure to solve longer problems with complex numbers and counting.",
         "A geometric meaning or a second way to write the same quantity often replaces a long calculation.")


@X.kind("conceptual", 4, [(1, 7, 6, "(z - 1)^6 = (z - 7)^6", 0), (-3, 1, 7, "(z + 3)^7 = (z - 1)^7", 0), (2, -6, 8, "(z - 2i)^8 = (z + 6i)^8", 1)])
def _(a, b, n, eq, im):
    v = Q(a + b, 2)
    part = "imaginary" if im else "real"
    sh = lambda t: C(t * I) if im else rat(t)
    e = lambda t: f"z - {sh(t)}" if t > 0 else "z" if t == 0 else f"z + {sh(-t)}"
    u = "I" if im else "1"
    return N(f"All the solutions of ${eq}$ have the same {part} part. Find this {part} part.", v,
             [(-v, "sign", f"Check the sign. The two points are ${sh(a)}$ and ${sh(b)}$."), (abs(b - a), "difference", "This is the distance between the two points, not the middle."), (a + b, "not-halved", "Divide the sum by $2$ to get the middle.")],
             f"Take the modulus of both sides: $|{e(a)}|^{n} = |{e(b)}|^{n}$, so $|{e(a)}| = |{e(b)}|$. The point that represents $z$ is equally far from ${sh(a)}$ and ${sh(b)}$, so it lies on the perpendicular bisector. The {part} part is $\\frac{{{a} {sg(b)}}}{{2}} = {rat(v)}$.",
             "What does the equation say about the moduli of the two brackets?", [near(f"Abs(({v})*{u}+{'1' if im else 'I'}*Rational(7,3)-({a})*{u})", f"Abs(({v})*{u}+{'1' if im else 'I'}*Rational(7,3)-({b})*{u})"), f"Eq(({a})+({b}), 2*({v}))"])


@X.kind("multi-step", 5, [
    (f"{bi(12, 0)} - {bi(12, 2)} + {bi(12, 4)} - \\cdots + {bi(12, 12)}", sp.Integer(-64), "+".join(f"({(-1)**j})*binomial(12,{2 * j})" for j in range(7)), [(64, "sign", "The argument of the power is $3\\pi$, so the real part is negative."), (2048, "signs-ignored", "This is the sum with only plus signs."), (0, "imaginary-part", "This is the imaginary part of the power.")],
     "Expand $(1 + i)^{12}$. Which terms are real?", "The real part of $(1 + i)^{12}$ is the given sum, because $i^2 = -1$, $i^4 = 1$ and so on. $(1 + i)^{12} = \\left(\\sqrt{2}\\right)^{12}e^{3\\pi i} = -64$."),
    (f"{bi(15, 1)} - {bi(15, 3)} + {bi(15, 5)} - \\cdots - {bi(15, 15)}", sp.Integer(-128), "+".join(f"({(-1)**j})*binomial(15,{2 * j + 1})" for j in range(8)), [(128, "real-part", "This is the real part of the power. The given terms are in the imaginary part."), (16384, "signs-ignored", "This is the sum with only plus signs."), (128 * r2, "modulus-only", "This is the modulus of the power. The given terms are only the imaginary part.")],
     "Expand $(1 + i)^{15}$. Which terms contain $i$?", "The imaginary part of $(1 + i)^{15}$ is the given sum. $(1 + i)^{15} = \\left(\\sqrt{2}\\right)^{15}e^{15\\pi i/4} = 128\\sqrt{2}\\,e^{-\\pi i/4} = 128 - 128i$."),
    (f"{bi(12, 0)} + {bi(12, 3)} + {bi(12, 6)} + {bi(12, 9)} + {bi(12, 12)}", sp.Integer(1366), "+".join(f"binomial(12,{3 * j})" for j in range(5)), [(4096, "not-divided", "This is the sum of the whole row of Pascal's triangle."), (Q(4096, 3), "powers-lost", "The powers $(1 + \\omega)^{12}$ and $(1 + \\omega^2)^{12}$ are missing. Each of them is $1$."), (4098, "not-divided", "This is three times the sum.")],
     "Let $\\omega$ be a cube root of $1$ that is not $1$. Add the expansions of $(1 + 1)^{12}$, $(1 + \\omega)^{12}$ and $(1 + \\omega^2)^{12}$.", "In $2^{12} + (1 + \\omega)^{12} + (1 + \\omega^2)^{12}$ every term whose lower number is not a multiple of $3$ cancels, and the others appear three times. Since $1 + \\omega = -\\omega^2$ and $1 + \\omega^2 = -\\omega$, both powers are $1$. The sum is $\\frac{4096 + 1 + 1}{3} = 1366$.")])
def _(s, v, chk, wrong, hint, why):
    return N(f"Use powers of complex numbers to find the value of ${s}$.", v, wrong, why, hint, [f"Eq({chk}, {v})"], f=lambda t: L(t) if not sp.sympify(t).is_Integer else str(t))


@X.kind("figure", 5, [(8, 1), (5, 2), (6, 3)])
def _(n, R):
    v = n * R**(n - 1)
    nm = {8: "octagon", 5: "pentagon", 6: "hexagon"}[n]
    P_ = {chr(65 + k): (3 * math.cos(2 * math.pi * k / n), 3 * math.sin(2 * math.pi * k / n)) for k in range(n)}
    names = list(P_)
    num = {7: "seven", 4: "four", 5: "five"}[n - 1]
    rr = "" if R == 1 else f"{R}^{{{n - 1}}} \\cdot "
    return N(f"The vertices of a regular {nm} lie on a circle with radius ${R}$. The vertex $A$ is joined to each of the other {num} vertices. Find the product of the lengths of these {num} segments.", v,
             [(R**(n - 1), "sum-lost", f"The factor $1 + 1 + \\cdots + 1$ with ${n}$ terms is missing."), ((n - 1) * R**(n - 1), "off-by-one", f"The sum $1 + z + \\cdots + z^{{{n - 1}}}$ has ${n}$ terms, not ${n - 1}$."), ((2 * R)**(n - 1), "all-diameters", "Only a segment through the centre is as long as the diameter."), (n * R**n, "power-too-high", f"There are only ${n - 1}$ segments, so the radius appears ${n - 1}$ times.")],
             f"On a circle with radius $1$ the vertices are the roots of $z^{n} = 1$, with $A$ at $1$. The other roots satisfy $1 + z + \\cdots + z^{{{n - 1}}} = 0$, so $(z - z_1)(z - z_2)\\cdots = 1 + z + \\cdots + z^{{{n - 1}}}$. Put $z = 1$ and take the modulus: the product of the lengths is ${n}$." + ("" if R == 1 else f" With radius ${R}$ it is ${rr}{n} = {v}$."),
             ("" if R == 1 else "Start with radius $1$. ") + f"Use the roots of $z^{n} = 1$. Factorise $z^{n} - 1$.", [near("*".join(f"{R}*Abs(1-exp(2*pi*I*{k}/{n}))" for k in range(1, n)), v)],
             geo_fig({"o": (0, 0), **P_}, [circle("o", 3, dashed=True), polygon(*names), *[seg("A", t) for t in names[2:-1]]], show=("A",), height=190))


@X.kind("reverse", 4, [(8, 70), (9, 126), (10, 210)])
def _(n, m):
    P_ = {f"p{k}": (3 * math.cos(math.radians(t)), 3 * math.sin(math.radians(t))) for k, t in enumerate((10, 80, 160, 215, 300))}
    ks = list(P_)
    assert comb(n, 4) == m
    return N(f"Points are marked on a circle, and every two of them are joined by a chord. No three chords meet at one point inside the circle. With five points, as shown, there are $5$ crossing points inside the circle. How many points on the circle give ${m}$ crossing points?", n,
             [(m, "one-to-one", "The number of crossing points is equal to the number of points only for five points."), (n - 1, "off-by-one", f"${n - 1}$ points give ${bi(n - 1, 4)} = {comb(n - 1, 4)}$ crossing points."), (n + 1, "off-by-one", f"${n + 1}$ points give ${bi(n + 1, 4)} = {comb(n + 1, 4)}$ crossing points."), (4, "stops-early", "This is the number of points that produce one crossing.")],
             f"Every four points on the circle give exactly one crossing, the point where the diagonals of their quadrilateral meet. So ${bi('n', 4)} = {m}$. Since ${bi(n, 4)} = {m}$, there are ${n}$ points.",
             "How many points on the circle belong to one crossing point?", [f"Eq(binomial({n}, 4), {m})", "Eq(binomial(5, 4), 5)"],
             geo_fig({"o": (0, 0), **P_}, [circle("o", 3), *[seg(a, b) for j, a in enumerate(ks) for b in ks[j + 1:]]], show=(), height=190))


@X.kind("multi-step", 5, [
    ("z^4 - z^3 + z^2 - z + 1", Q(1, 5), "z + 1", "z^5 + 1", "z^5 = -1", "\\pi", 5, "z**4-z**3+z**2-z+1", Q(2, 5)),
    ("z^6 - z^3 + 1", Q(1, 9), "z^3 + 1", "z^9 + 1", "z^9 = -1", "\\pi", 9, "z**6-z**3+1", Q(2, 9)),
    ("z^6 + z^5 + z^4 + z^3 + z^2 + z + 1", Q(2, 7), "z - 1", "z^7 - 1", "z^7 = 1", "2\\pi", 7, "z**6+z**5+z**4+z**3+z**2+z+1", Q(1, 7))])
def _(p, v, fac, res, eq, ph, n, e, w):
    return N(f"All the roots of ${p} = 0$ have modulus $1$. Find the smallest positive argument of a root.", v,
             [(w, "wrong-equation", f"For this argument $z^{n}$ is ${1 if n < 7 or n == 9 else -1}$, but the roots satisfy ${eq}$."), (v * n, "not-divided", f"This is the argument of $z^{n}$. Divide it by ${n}$."), (v + Q(2, n), "not-smallest", "This is an argument of a root of $z^3 + 1 = 0$, not of the given equation." if n == 9 else "The next root in the clockwise direction has a smaller positive argument.")],
             f"Multiply by ${fac}$: $({fac})({p}) = {res}$. So the roots satisfy ${eq}$, and their arguments are {'even' if n == 7 else 'odd'} multiples of $\\frac{{\\pi}}{{{n}}}$. The smallest positive one is ${pa(v)}$, and it does not belong to a root of ${fac} = 0$.",
             f"Multiply the left side by ${fac}$.", [near(f"({e}).subs(z, exp(I*pi*({v})))", 0), f"Eq(expand(({e})*({fac.replace('^', '**')})), {res.replace('^', '**')})"], f=pa)


PARTS = [A, B, Cc, D, Ee, F_, G, H, Ii, J, K, Ll, M, Nn, X]
