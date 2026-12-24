# -*- coding: utf-8 -*-
"""IB AA SL · Topic 1, Number and Algebra (English only).

Skill: standard form, arithmetic and geometric sequences and series, interest
and depreciation, exponents and logarithms, simple deductive proof, infinite
geometric series and the binomial theorem.
What goes wrong: n steps instead of n - 1, the number of terms in a sigma sum,
an annual rate used for every period, a log law used on a sum, one letter for
two unknown integers, a sum to infinity without |r| < 1, a coefficient left
outside its power, a lost sign.
Can do it: find unknown constants from conditions, choose the structure that
saves work, and join two of these ideas in one argument.
"""
import math

import sympy as sp

from bank_kit import F, Q, R, S, WHY, E, Part, big, curve, dec, geo_fig, par, plane, pt, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "number-and-algebra", "ibsl-na"
TITLE = "Number & Algebra"
BLURB = "Standard form, arithmetic and geometric sequences and series, compound interest and depreciation, exponents and logarithms, proof, infinite series and the binomial theorem, with unknown constants, models, graphs and problems that join two ideas."
MASTERY = {
    "skill": "Work with sequences, series, powers, logarithms, simple proofs and binomial expansions, forwards from a formula and backwards from a condition.",
    "mistakes": [
        "Using $n$ steps instead of $n - 1$ to reach the $n$th term.",
        "Counting the terms of $\\sum_{r=4}^{15}$ as $11$ or $15$.",
        "Multiplying by the annual rate in every month.",
        "Writing $\\log(x + y)$ as $\\log x + \\log y$.",
        "Using one letter for two different integers in a proof.",
        "Finding a sum to infinity without checking $|r| < 1$.",
        "Leaving the coefficient or the minus sign outside the power in a binomial term.",
    ],
    "canDo": "Turn a condition, a graph or a story into an equation for the unknown constants, solve it exactly or to 3 significant figures, and explain why the result must be true.",
}
WHY.update({
    "power-way": "The exponent was changed the wrong way. Check the size of the number.",
    "power-ignored": "The powers of $10$ also belong to the numbers.",
    "steps": "Term number $n$ is $n - 1$ steps after the first term, not $n$ steps.",
    "count": "Count the terms again. From $a$ to $b$ there are $b - a + 1$ whole numbers.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "arith": "There is a slip in the calculation. Check it again.",
    "sign": "A sign was lost in the working.",
    "swap": "The two numbers are in the wrong order.",
    "root": "The root was not taken.",
    "linear": "The change is by a factor each time, not by the same amount.",
    "ratio-as-term": "That is the common ratio, not the value asked for.",
    "sum-as-term": "That is a sum of terms, not a single term.",
    "term-as-sum": "That is one term. The question asks for a sum.",
    "rate-split": "The nominal annual rate must be divided by the number of periods in a year.",
    "one-off": "Test this whole number in the condition. It does not work yet.",
    "simple": "That adds the same interest each year. Here the interest also earns interest.",
    "law": "This is not one of the laws of exponents or logarithms.",
    "product-sum": "The logarithm of a product is a sum of logarithms, and an exponent comes out as a factor.",
    "no-log": "The unknown is an exponent, so a logarithm is needed.",
    "domain": "A logarithm needs a positive number inside.",
    "ends": "Test the end values. At them the condition is not true.",
    "one-of-two": "There are two answers. One is missing.",
    "r-sign": "The common ratio is negative here. Look at $1 - r$ again.",
    "binomial": "The binomial coefficient is missing.",
    "inside": "The whole term in the bracket is raised to the power, its coefficient too.",
    "example": "Test the statement with small numbers.",
})


# --- helpers ---------------------------------------------------------------
def n(v):
    """A number: whole, decimal when it terminates soon, otherwise a fraction."""
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else dec(v) if q == 1 and v.q <= 1000 else rat(v)


def m(v):
    return f"${n(v)}$"


def fr(v):
    return f"${rat(v)}$"


def tx(e):
    return f"${sp.latex(sp.nsimplify(e))}$"


def st(v):
    """Standard form a x 10^k."""
    v, k = Q(v), 0
    while abs(v) >= 10:
        v, k = v / 10, k + 1
    while abs(v) < 1:
        v, k = v * 10, k - 1
    return f"{dec(v)} \\times 10^{{{k}}}"


def s3(v, d=3):
    """Rounded to 3 significant figures, with a check that the rounding is safe."""
    v = float(v)
    e = d - 1 - math.floor(math.log10(abs(v)))
    t = abs(v) * 10 ** e
    assert abs(t - math.floor(t) - 0.5) > 0.012, ("unsafe rounding", v)
    r = Q(round(t)) / Q(10) ** e * (1 if v > 0 else -1)
    return big(r) if e <= 0 else f"{float(r):.{e}f}"


def near(expr, txt, half=None):
    """txt is expr rounded as printed."""
    txt = txt.replace("\\,", "")
    h = half or Q(1, 2 * 10 ** (len(txt.split(".")[1]) if "." in txt else 0))
    return f"Abs(N({expr}, 30) - {S(Q(txt))}) <= {S(h)}"


def N(stm, key, wrong, why, hint, check, fig=None, f=m):
    """E for a numerical answer: wrong values equal to the key or to each other are dropped."""
    seen, out = [Q(key)], []
    for w in wrong:
        if w is None or Q(w[0]) in seen:
            continue
        seen.append(Q(w[0]))
        out.append((f(w[0]), *w[1:]))
    return E(stm, f(key), out, why, hint, check, fig)


def T(stm, key, wrong, why, hint, check, fig=None):
    """E for ready texts without dollar signs."""
    return E(stm, f"${key}$", [(f"${w[0]}$", *w[1:]) for w in wrong], why, hint, check, fig)


def least(ok):
    k = 1
    while not ok(k):
        k += 1
    return k


def lb(v):
    """A fraction or a negative number in brackets of the right height."""
    v = Q(v)
    return f"\\left({rat(v)}\\right)" if v.q > 1 and v < 0 else par(v)


def seq(*t):
    return "$" + ",\\ ".join(n(v) if Q(v).q == 1 or Q(v).q in (2, 5, 10) else rat(v) for v in t) + ",\\ \\ldots$"


FORM = "in the form $a \\times 10^k$, where $1 \\le a < 10$ and $k$ is an integer"

# ---------------------------------------------------------------- A
A = Part("A", 1, "Numbers in the form a × 10^k", "Work with the front numbers and the powers of ten separately.",
         "Write, compare and calculate with numbers in the form $a \\times 10^k$.",
         "Multiply the front numbers and add the exponents. To add two numbers, first give them the same power of ten.")


@A.kind("direct", 1, [("0.0507", -3, -2), ("384", 6, 2), ("6150", -9, 3)])
def _(c, k, s):
    a = Q(c) / Q(10) ** s
    t = lambda a, k: f"{dec(a)} \\times 10^{{{k}}}"
    return T(f"Write ${c} \\times 10^{{{k}}}$ {FORM}.", t(a, k + s),
             [(t(a, k - s), "power-way"), (t(a, k), "power-ignored", "The front number was changed, so the exponent has to change too."), (t(a, s), "power-ignored", "The power of $10$ that was already there is missing.")],
             f"${c} = {t(a, s)}$, so the number is ${t(a, f'{s} + ({k})')} = {t(a, k + s)}$.",
             f"First write ${c}$ alone in this form. Then join the two powers of $10$.", [f"Eq({S(Q(c))}*Rational(10)**({k}), {S(a)}*Rational(10)**({k + s}))"])


@A.kind("compare", 1, [("the lengths of four cells, in metres", ["3.2e-6", "8e-7", "5e-5", "1.2e-6"], "The length of the longest cell is $k$ times the length of the shortest"),
                       ("the masses of four grains of dust, in kilograms", ["4.5e-9", "9e-8", "2.7e-8", "1.5e-9"], "The mass of the heaviest grain is $k$ times the mass of the lightest"),
                       ("the numbers of bacteria in four dishes", ["6e4", "3.3e5", "1.2e6", "7.5e3"], "The largest number of bacteria is $k$ times the smallest")])
def _(what, v, ask):
    q = [Q(x) for x in v]
    hi, lo = max(q), min(q)
    a = lambda x: st(x).split(" ")[0]
    k = lambda x: int(st(x).split("{")[1][:-1])
    f = Q(a(hi)) / Q(a(lo))
    g = k(hi) - k(lo)
    return N(f"The table shows {what}. {ask}. Find $k$.{table(['$A$', '$B$', '$C$', '$D$'], [[f'${st(x)}$' for x in q]])}", hi / lo,
             [(f, "power-ignored"), (f / Q(10) ** g, "power-way", "The exponents were subtracted in the wrong order."), (hi / lo * 10, "arith", "The power of $10$ is wrong by one."), (lo / hi, "swap", "The smaller number was divided by the larger one.")],
             f"Compare the exponents first. The largest number is ${st(hi)}$ and the smallest is ${st(lo)}$. $\\frac{{{st(hi)}}}{{{st(lo)}}} = {n(f)} \\times 10^{{{g}}} = {n(hi / lo)}$.",
             "The exponent decides the size first. A negative exponent closer to $0$ means a larger number." if k(hi) < 0 else "The exponent decides the size first. Then divide.",
             [f"Eq(Max({','.join(map(S, q))})/Min({','.join(map(S, q))}), {S(hi / lo)})"])


@A.kind("find-the-mistake", 2, [("Nina", 6, 5, 1, 7, 4), ("Oscar", 8, 6, -1, 5, 4), ("Li", Q(19, 2), 7, 1, 8, 6)])
def _(who, a, p, s, b, q):
    v = Q(a) * 10 ** p + s * Q(b) * 10 ** q
    c = Q(a) + s * b
    o, w = ("+", "added") if s > 0 else ("-", "subtracted")
    return T(f"{who} calculates ${n(a)} \\times 10^{p} {o} {b} \\times 10^{q}$ and writes ${n(c)} \\times 10^{{{p + s * q}}}$. This is wrong. Find the correct answer {FORM}.", st(v),
             [(st(c * 10 ** p), "arith", f"The powers of $10$ are different, so the front numbers cannot be {w} yet."), (st(c * 10 ** q), "arith", "Give both numbers the same power of $10$ first."), (st(c * Q(10) ** (p + s * q)), "arith", "Exponents are added or subtracted when powers are multiplied or divided. Here the numbers themselves are added or subtracted.")],
             f"${n(a)} \\times 10^{p} = {n(Q(a) * 10)} \\times 10^{p - 1}$" + (f" and ${b} \\times 10^{q} = {n(Q(b) * Q(10) ** (q - p + 1))} \\times 10^{p - 1}$" if q != p - 1 else "") + f". So the answer is $({n(Q(a) * 10)} {o} {n(Q(b) * Q(10) ** (q - p + 1))}) \\times 10^{p - 1} = {st(v)}$.",
             "Write both numbers with the same power of $10$.", [f"Eq({S(a)}*10**{p} + ({s})*{b}*10**{q}, {S(v)})"])


@A.kind("modelling", 2, [("time", "4.5e15", "2.5e9", 6, "3e5"), ("total", "6e13", "3e8", 5, "4e4"), ("rate", "3.6e14", "3e8", 8, "1.5e5")])
def _(ask, B, r, k, t):
    B, r, t = Q(B), Q(r), Q(t)
    assert B == r * k * t
    each = f"Each of ${k}$ identical machines copies"
    if ask == "time":
        s, v = f"A data centre holds ${st(B)}$ bytes. {each} ${st(r)}$ bytes per second, and the machines share the work. How many seconds does it take to copy everything? Give your answer {FORM}.", t
        w = [(B / r, "stops-early", "That is the time for one machine alone."), (B * k / r, "arith", f"With ${k}$ machines the time is shorter, not longer."), (t * 10, "arith", "The power of $10$ is wrong by one.")]
        y = f"Together the machines copy ${k} \\cdot {st(r)} = {st(k * r)}$ bytes per second. The time is $\\frac{{{st(B)}}}{{{st(k * r)}}} = {st(t)}$ seconds."
    elif ask == "total":
        s, v = f"{each} ${st(r)}$ bytes per second. Working together, they copy a whole data centre in ${st(t)}$ seconds. How many bytes does the data centre hold? Give your answer {FORM}.", B
        w = [(r * t, "stops-early", "That is what one machine copies."), (r * t / k, "arith", f"${k}$ machines copy more than one machine, not less."), (B / 10, "arith", "The power of $10$ is wrong by one.")]
        y = f"One machine copies ${st(r)} \\cdot {st(t)} = {st(r * t)}$ bytes. All ${k}$ machines copy ${k} \\cdot {st(r * t)} = {st(B)}$ bytes."
    else:
        s, v = f"A data centre holds ${st(B)}$ bytes. Working together, ${k}$ identical machines copy everything in ${st(t)}$ seconds. How many bytes does one machine copy per second? Give your answer {FORM}.", r
        w = [(B / t, "stops-early", "That is the speed of all the machines together."), (B * k / t, "arith", "One machine is slower than all of them together."), (r / 10, "arith", "The power of $10$ is wrong by one.")]
        y = f"Together they copy $\\frac{{{st(B)}}}{{{st(t)}}} = {st(B / t)}$ bytes per second. One machine copies $\\frac{{{st(B / t)}}}{{{k}}} = {st(r)}$ bytes per second."
    return T(s, st(v), [(st(x[0]), *x[1:]) for x in w], y, "Total number of bytes = number of machines times speed of one machine times time.", [f"Eq({k}*{S(r)}*{S(t)}, {S(B)})"])


@A.kind("explain", 3, [(2, 1), (3, 1), (3, 2)])
def _(p, e):
    k = lambda e: f"{p}k + {e}"
    v = R(10 ** e, p)
    return T(f"A number is $x = a \\times 10^k$, where $1 \\le a < 10$ and $k$ is an integer. When $x^{p}$ is written in the same form, its exponent is ${k(e)}$. Find the smallest possible value of $a$. Give the exact value.", v,
             [(rat(Q(10 ** e, p)), "root", f"The number $a$ is raised to the power ${p}$, not multiplied by ${p}$."), (str(10 ** e), "root", f"That is the smallest value of $a^{p}$, not of $a$."), ("1", "example", f"With $a = 1$ the exponent of $x^{p}$ is ${p}k$.")],
             f"$x^{p} = a^{p} \\times 10^{{{p}k}}$. The exponent becomes ${k(e)}$ when ${10 ** e} \\le a^{p} < {10 ** (e + 1)}$. The smallest value is $a = {v}$.",
             f"Write $x^{p}$ with $a^{p}$ in front. How large must $a^{p}$ be?", [f"Eq(simplify(({10 ** e})**Rational(1,{p}))**{p}, {10 ** e})", f"({10 ** e})**Rational(1,{p}) < 10"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Arithmetic sequences", "Find the common difference first. Then count the steps.",
         "Find terms, the first term and the common difference of an arithmetic sequence from numbers, graphs and conditions.",
         "$u_n = u_1 + (n - 1)d$: the $n$th term is $n - 1$ steps after the first.")


@B.kind("direct", 1, [(Q(1, 2), Q(3, 4), 41), (17, Q(-12, 5), 26), (Q(-5, 3), Q(2, 3), 31)])
def _(a, d, k):
    v = a + (k - 1) * d
    fm = m if d == Q(-12, 5) else fr
    t = fm(v).strip("$")
    return N(f"An arithmetic sequence begins {seq(a, a + d, a + 2 * d) if fm is m else '$' + ', '.join(rat(a + i * d) for i in range(3)) + ', ' + chr(92) + 'ldots$'} Find $u_{{{k}}}$.", v,
             [(a + k * d, "steps"), (a - (k - 1) * d, "sign", "The common difference has the opposite sign."), ((k - 1) * d, "arith", "The first term was left out."), (a + (k - 2) * d, "arith", "One step is missing.")],
             f"$d = {fm(d)[1:-1]}$ and $u_{{{k}}} = u_1 + {k - 1}d = {fm(a)[1:-1]} + {k - 1} \\cdot {'(' + fm(d)[1:-1] + ')' if d < 0 else fm(d)[1:-1]} = {t}$.",
             f"How many steps are there from the first term to term ${k}$?", [f"Eq({S(a)} + ({k}-1)*({S(a + d)} - ({S(a)})), {S(v)})"], f=fm)


@B.kind("modelling", 2, [(2400, 5, 4, 9), (1500, 6, 3, 8), (5000, Q(16, 5), 5, 11)])
def _(P, r, t1, t2):
    i = P * Q(r) / 100
    v1, v2 = P + t1 * i, P + t2 * i
    p = lambda v: f"${n(v)}\\%$"
    ap = lambda v: f"${s3(v)}\\%$"
    return E(f"Money is invested at simple interest, so the same amount of interest is added every year. The investment is worth ${n(v1)}$ dollars after ${t1}$ years and ${n(v2)}$ dollars after ${t2}$ years. Find the annual interest rate as a percentage of the money first invested.", p(r),
             [(ap(100 * i / v1), "arith", f"Simple interest is a percentage of the money first invested, not of the value after ${t1}$ years."), (p(r * (t2 - t1)), "stops-early", f"That is the interest for ${t2 - t1}$ years, not for one year."), (ap(100 * (v2 - v1) / v1), "arith", "Find the interest for one year and the amount at the start first.")],
             f"The yearly interest is $\\frac{{{n(v2)} - {n(v1)}}}{{{t2 - t1}}} = {n(i)}$ dollars. The amount at the start was ${n(v1)} - {t1} \\cdot {n(i)} = {n(P)}$ dollars. The rate is $\\frac{{{n(i)}}}{{{n(P)}}} = {n(r)}\\%$.",
             "The yearly values form an arithmetic sequence. Find its common difference and go back to the start.", [f"Eq(100*(({v2}-{v1})/Rational({t2 - t1}))/({v1} - {t1}*({v2}-{v1})/Rational({t2 - t1})), {S(r)})"])


@B.kind("reverse", 2, [(5, 3, 10, 2, 5), (7, 4, 13, 2, 4), (2, 5, 9, 2, 7)])
def _(a, d, p, q, k):
    u = lambda i: a + (i - 1) * d
    c = Q(u(p), u(q))
    assert c.q == 1
    x, y = sp.symbols("x y")
    bad = sp.solve([x + p * y - c * (x + q * y), x + k * y - u(k)], [x, y])
    return E(f"In an arithmetic sequence, $u_{{{p}}} = {c}u_{q}$ and $u_{k} = {u(k)}$. Find the first term and the common difference. Give your answer as a pair $(u_1,\\ d)$.", f"${pt(a, d)}$",
             [(f"${pt(d, a)}$", "swap"), (f"${pt(bad[x], bad[y])}$", "steps"), (f"${pt(u(k), d)}$", "stops-early", f"The first number is $u_{k}$, not $u_1$."), (f"${pt(a, -d)}$", "sign")],
             f"$u_1 + {p - 1}d = {c}(u_1 + d)$ gives ${p - 1 - c}d = {c - 1}u_1$. Also $u_1 + {k - 1}d = {u(k)}$. Solving the two equations gives $u_1 = {a}$ and $d = {d}$.",
             "Write both conditions with $u_1$ and $d$.", [f"Eq({a}+{p - 1}*{d}, {c}*({a}+{q - 1}*{d}))", f"Eq({a}+{k - 1}*{d}, {u(k)})"])


@B.kind("recall", 2, [("pentagon", 5, 3), ("quadrilateral", 4, 2), ("hexagon", 6, 2)])
def _(name, k, c):
    tot = 180 * (k - 2)
    s = Q(2 * tot, k * (1 + c))
    d = (c - 1) * s / (k - 1)
    g = lambda v: f"${n(v)}^\\circ$"
    return N(f"The angles of a {name}, from smallest to largest, form an arithmetic sequence. The largest angle is ${c}$ times the smallest. Find the smallest angle.", s,
             [(c * s, "stops-early", "That is the largest angle."), (d, "stops-early", "That is the common difference."), (Q(tot, k), "stops-early", "That is the mean of the angles.")],
             f"The angles add up to ${k - 2} \\cdot 180^\\circ = {tot}^\\circ$. With smallest angle $a$ the sum is $\\frac{{{k}}}{{2}}(a + {c}a) = {n(Q(k * (1 + c), 2))}a$. So $a = {n(s)}^\\circ$.",
             f"What is the sum of the angles of a {name}? Use the first and the last term.", [f"Eq(Rational({k},2)*({S(s)} + {c}*{S(s)}), 180*({k}-2))"], f=g)


@B.kind("figure", 2, [(1, 3, 12, 2), (20, -2, 13, -1), (2, 4, 14, 2)])
def _(a, d, b, e):
    k = 1 + Q(b - a, d - e)
    v = a + (k - 1) * d
    return N("The graph shows the first five terms of two arithmetic sequences $u_n$ and $v_n$, plotted against $n$. For one value of $n$ the two sequences have equal terms. Find this value of $n$.", k,
             [(k - 1, "steps", "That is the number of steps after the first term."), (v, "stops-early", "That is the value of the equal terms, not their position."), (k + 1, "arith", "One step too many was counted."), (abs(b - a), "stops-early", "That is the distance between the first terms.")],
             f"From the graph, $u_n = {a} {'+' if d > 0 else '-'} {abs(d)}(n - 1)$ and $v_n = {b} {'+' if e > 0 else '-'} {abs(e) if abs(e) > 1 else ''}(n - 1)$. They are equal when ${f'{abs(d - e)}(n - 1)' if abs(d - e) > 1 else 'n - 1'} = {abs(b - a)}$, so $n = {k}$.",
             "How far apart are the first terms, and how much closer do the sequences come at each step?", [f"Eq({a}+({k}-1)*({d}), {b}+({k}-1)*({e}))"],
             fig=plane(x=(0, 6), y=(0, 22), yStep=1, points=[(i, a + (i - 1) * d, *(("u",) if i == 1 else ())) for i in range(1, 6)] + [(i, b + (i - 1) * e, *(("v",) if i == 1 else ())) for i in range(1, 6)], data=True, xStep=1, xLabel="n", yLabel="term"))


# ---------------------------------------------------------------- C
C = Part("C", 2, "Arithmetic series and sigma notation", "Write the first term, the last term and the number of terms before you add.",
         "Find sums of arithmetic series, read sigma notation, and work back from a sum to a term.",
         "$S_n = \\frac{n}{2}(u_1 + u_n)$: the number of terms times the mean of the first and the last.")


@C.kind("direct", 1, [(4, 15, 5, -2), (3, 20, -2, 7), (0, 24, Q(1, 2), 3)])
def _(lo, hi, p, q):
    f = lambda r: p * r + q
    c = hi - lo + 1
    v = Q(c) * (f(lo) + f(hi)) / 2
    ex = "(5r - 2)" if p == 5 else "(7 - 2r)" if p == -2 else "\\left(\\frac{r}{2} + 3\\right)"
    return N(f"Find the value of $\\sum_{{r={lo}}}^{{{hi}}} {ex}$.", v,
             [(Q(c - 1) * (f(lo) + f(hi)) / 2, "count"), (Q(hi) * (f(lo) + f(hi)) / 2, "count"), (Q(hi) * (f(1) + f(hi)) / 2, "count", f"The sum starts at $r = {lo}$, not at $r = 1$."), (v * 2, "arith", "The formula $S_n = \\frac{n}{2}(u_1 + u_n)$ begins with a factor $\\frac{1}{2}$. It was left out.")],
             f"The first term is ${n(f(lo))}$ and the last is ${n(f(hi))}$. There are ${hi} - {lo} + 1 = {c}$ terms. The sum is $\\frac{{{c}}}{{2}}({n(f(lo))} + {par(f(hi))}) = {n(v)}$.",
             "Find the first term, the last term and the number of terms.", [f"Eq(Sum({S(p)}*r+({q}), (r, {lo}, {hi})).doit(), {S(v)})"])


@C.kind("find-the-mistake", 2, [("Priya", 16, 4, 3), ("Jonas", 25, 2, -5), ("Amina", 12, -3, 10)])
def _(who, k, p, q):
    t = k * (k + 1) // 2
    said, v = p * t + q, p * t + q * k
    ex = f"{p}r {sg(q)}" if p > 0 else f"{q} - {-p}r"
    return N(f"{who} knows that $\\sum_{{r=1}}^{{{k}}} r = {t}$ and writes $\\sum_{{r=1}}^{{{k}}} ({ex}) = {p} \\cdot {t} {sg(q)} = {said}$. This is wrong. Find the correct value of the sum.", v,
             [(said, "arith", f"The number ${q}$ is in every one of the ${k}$ terms, not only once."), (t + q * k, "arith", f"The factor ${p}$ is missing."), (p * k + q, "term-as-sum"), (p * t, "arith", f"The number ${q}$ was left out.")],
             f"The number ${q}$ appears in each of the ${k}$ terms. So the sum is ${p} \\cdot {t} {'+' if q > 0 else '-'} {k} \\cdot {abs(q)} = {v}$.",
             f"Write out the first few terms. How many times is ${q}$ added?", [f"Eq(Sum({p}*r+({q}), (r, 1, {k})).doit(), {v})"])


def sticks(kind):
    """Patterns 1, 2 and 3: rows of squares, triangles or hexagons that share sides."""
    P, O, x0 = {}, [], 0.0
    ids = {}

    def pnt(x, y):
        key = (round(x, 3), round(y, 3))
        if key not in ids:
            ids[key] = f"p{len(ids)}"
            P[ids[key]] = key
        return ids[key]

    def stick(a, b):
        i, j = pnt(*a), pnt(*b)
        if not any({o["from"], o["to"]} == {i, j} for o in O):
            O.append(seg(i, j))
    cnt = []
    for k in (1, 2, 3):
        before = len(O)
        for c in range(k):
            if kind == "squares":
                q = [(x0 + c, 0), (x0 + c + 1, 0), (x0 + c + 1, 1), (x0 + c, 1)]
            elif kind == "triangles":
                b = x0 + c / 2
                q = [(b, 0), (b + 1, 0), (b + .5, .866)] if c % 2 == 0 else [(b, .866), (b + 1, .866), (b + .5, 0)]
            else:
                w = .866
                b = x0 + c * w
                q = [(b, .25), (b + w / 2, 0), (b + w, .25), (b + w, .75), (b + w / 2, 1), (b, .75)]
            for i in range(len(q)):
                stick(q[i], q[(i + 1) % len(q)])
        cnt.append(len(O) - before)
        x0 = max(p[0] for p in P.values()) + .7
    return geo_fig(P, O, height=120), cnt


@C.kind("figure", 2, [("squares", 4, 20), ("triangles", 3, 15), ("hexagons", 6, 12)])
def _(kind, s, k):
    fig, cnt = sticks(kind)
    assert cnt == [(s - 1) * i + 1 for i in (1, 2, 3)]
    t = k * (k + 1) // 2
    v = (s - 1) * t + k
    return N(f"The figure shows patterns $1$, $2$ and $3$, made of equal sticks. The patterns continue in the same way. Find the total number of sticks needed to make all the patterns from pattern $1$ to pattern ${k}$.", v,
             [((s - 1) * k + 1, "term-as-sum", f"That is the number of sticks in pattern ${k}$ alone."), (s * t, "arith", f"Two neighbouring {kind} share a stick. It was counted twice."), ((s - 1) * t + 1, "arith", "The one extra stick is needed in every pattern, not only once."), ((s - 1) * t, "arith", "One stick is missing in every pattern.")],
             f"The patterns use ${cnt[0]}$, ${cnt[1]}$, ${cnt[2]}$, … sticks, an arithmetic sequence with $d = {s - 1}$. Pattern ${k}$ uses ${(s - 1) * k + 1}$ sticks. The total is $\\frac{{{k}}}{{2}}({s} + {(s - 1) * k + 1}) = {v}$.",
             "Count the sticks in the three patterns. By how much does the number grow?", [f"Eq(Sum({s} + (r-1)*{s - 1}, (r, 1, {k})).doit(), {v})"], fig=fig)


@C.kind("reverse", 2, [(15, 240), (21, -63), (9, 66)])
def _(k, s):
    c = (k + 1) // 2
    v = Q(s, k)
    return N(f"The sum of the first ${k}$ terms of an arithmetic sequence is ${s}$. Find $u_{{{c}}}$.", v,
             [(Q(s, c), "arith", f"The sum has ${k}$ terms, not ${c}$."), (2 * v, "arith", "That is the sum of the first and the last term."), (Q(s, 2), "arith", f"$u_{{{c}}}$ is in the middle of the terms, but it is not half of their sum."), (Q(s, k + 1), "count")],
             f"$S_{{{k}}} = \\frac{{{k}}}{{2}}(u_1 + u_{{{k}}})$, and $u_{{{c}}}$ is exactly in the middle, so $u_1 + u_{{{k}}} = 2u_{{{c}}}$. Then ${k}u_{{{c}}} = {s}$ and $u_{{{c}}} = {n(v)}$.",
             f"Where is $u_{{{c}}}$ among the first ${k}$ terms?", [f"Eq(Sum({S(v)} + (r-{c})*5, (r, 1, {k})).doit(), {s})", f"Eq(Sum({S(v)} - (r-{c})*2, (r, 1, {k})).doit(), {s})"])


@C.kind("figure", 2, [((5, 8, 9, 8), 6, (0, 10), 1), ((2, 6, 12, 20), 9, (0, 20), 2), ((-3, -4, -3, 0), 10, (-5, 3), 1)])
def _(s, k, yr, ys):
    a, d = s[0], (s[1] - s[0]) - s[0]
    u = lambda i: a + (i - 1) * d
    Sn = lambda i: Q(i) * (a + u(i)) / 2
    assert all(Sn(i) == s[i - 1] for i in (1, 2, 3, 4))
    return N(f"The points show $S_1$, $S_2$, $S_3$ and $S_4$, where $S_n$ is the sum of the first $n$ terms of an arithmetic sequence. Find the term $u_{{{k}}}$.", u(k),
             [(a + (k - 1) * (s[1] - s[0]), "arith", "The graph shows sums. $S_2 - S_1$ is the second term, not the common difference."), (Sn(k), "sum-as-term"), (u(k - 1), "arith", "One step is missing."), (u(k + 1), "steps")],
             f"$u_1 = S_1 = {a}$ and $u_2 = S_2 - S_1 = {s[1] - s[0]}$, so $d = {d}$. Then $u_{{{k}}} = {a} + {k - 1} \\cdot {par(d)} = {u(k)}$.",
             "How do you get the second term from $S_1$ and $S_2$?", [f"Eq({s[0]} + ({k}-1)*(({s[1]})-2*({s[0]})), {u(k)})", f"Eq(({s[3]})-({s[2]}), {u(4)})"],
             fig=plane(x=(0, 5), y=yr, yStep=ys, xStep=1, points=[(i + 1, v) for i, v in enumerate(s)], xLabel="n", yLabel="Sₙ", **({"data": True} if yr[0] == 0 else {})))


@C.kind("explain", 3, [(50, -4), (43, -6), (36, -3)])
def _(a, d):
    k = least(lambda i: a + i * d <= 0)
    Sn = lambda i: i * (2 * a + (i - 1) * d) // 2
    u = a + (k - 1) * d
    v = max(Sn(i) for i in range(1, 60))
    assert v == Sn(k)
    nx = u + d
    return N(f"An arithmetic sequence begins {seq(a, a + d, a + 2 * d)} The sum of its first $n$ terms is $S_n$. Find the greatest value of $S_n$.", v,
             [(k, "stops-early", "That is the number of terms, not their sum."), (Sn(k - 1), "arith", "The next term is still positive, so the sum can grow more."), (a, "arith", "The next terms are positive too, so the sum grows for a while."), (Sn(k + 2), "sign", "Negative terms were added. They make the sum smaller.")],
             f"The sum grows while the terms are positive. The last positive term is $u_{{{k}}} = {u}$, and the next one is ${nx}$. The greatest sum is $\\frac{{{k}}}{{2}}({a} + {u}) = {v}$.",
             "When does adding the next term stop making the sum larger?", [f"Eq(Sum({a}+(r-1)*({d}), (r, 1, {k})).doit(), {v})", f"{a}+({k}-1)*({d}) > 0", f"{a}+{k}*({d}) <= 0"])


# ---------------------------------------------------------------- D
D = Part("D", 1, "Geometric sequences", "Divide a term by the one before it to find the common ratio.",
         "Find terms and ratios of geometric sequences and use them in figures, models and conditions.",
         "$u_n = u_1 r^{n-1}$. Two terms that are $k$ steps apart have the quotient $r^k$.")


@D.kind("direct", 1, [(48, Q(-1, 2), 8), (81, Q(2, 3), 7), (Q(3, 4), -2, 9)])
def _(a, r, k):
    r = Q(r)
    v = a * r ** (k - 1)
    return N(f"A geometric sequence begins ${', '.join(rat(a * r ** i) for i in range(3))}, \\ldots$ Find $u_{k}$. Give the exact value.", v,
             [(a * r ** k, "steps", f"Term ${k}$ comes after ${k - 1}$ multiplications by $r$, not ${k}$."), (-v, "sign") if r < 0 else None, (a * r ** (k - 2), "arith", "One multiplication by $r$ is missing."), (a + (k - 1) * (a * r - a), "linear")],
             f"$r = {rat(a * r)} \\div {rat(a)} = {rat(r)}$. So $u_{k} = {rat(a)} \\cdot \\left({rat(r)}\\right)^{k - 1} = {rat(v)}$.",
             "Find the common ratio, with its sign. How many times is the first term multiplied by it?", [f"Eq({S(a)}*({S(a * r)}/{S(a)})**({k}-1), {S(v)})"], f=fr)


@D.kind("multi-step", 2, [(8, Q(3, 2)), (27, Q(2, 3)), (4, Q(5, 2))])
def _(a, r):
    s, q, v = a + a * r, r * r, a * r * r
    b = s / (1 + q)
    return N(f"All terms of a geometric sequence are positive. The fourth term is ${rat(q)}$ of the second term, and the sum of the first two terms is ${n(s)}$. Find the third term." if q < 1 else f"All terms of a geometric sequence are positive. The fourth term is ${rat(q)}$ times the second term, and the sum of the first two terms is ${n(s)}$. Find the third term.", v,
             [(a, "stops-early", "That is the first term."), (a * r, "stops-early", "That is the second term."), (b * q * q, "root", "From the second term to the fourth there are two multiplications, so the given factor is $r^2$, not $r$."), (a * r ** 3, "arith", "That is the fourth term.")],
             f"$\\frac{{u_4}}{{u_2}} = r^2 = {rat(q)}$ and $r > 0$, so $r = {rat(r)}$. Then $u_1\\left(1 + {rat(r)}\\right) = {n(s)}$ gives $u_1 = {a}$, and $u_3 = {a} \\cdot {rat(q)} = {n(v)}$.",
             "How many multiplications by $r$ are there from the second term to the fourth?", [f"Eq({a}*{S(r)}**3, {S(q)}*{a}*{S(r)})", f"Eq({a}+{a}*{S(r)}, {S(s)})", f"Eq({a}*{S(r)}**2, {S(v)})"], f=m)


@D.kind("reverse", 2, [(1, 4, 10, 2), (3, 11, 35, 1), (11, 15, 21, -3)])
def _(a, b, c, x):
    r = Q(b + x, a + x)
    return N(f"When the same number $x$ is added to each of ${a}$, ${b}$ and ${c}$, the results are three consecutive terms of a geometric sequence. Find $x$.", x,
             [(r, "ratio-as-term"), (a + x, "stops-early", "That is the first term of the geometric sequence."), (-x, "sign"), (b + x, "stops-early", "That is the middle term of the geometric sequence.")],
             f"$({b} + x)^2 = ({a} + x)({c} + x)$, so ${b * b} + {2 * b}x = {a * c} + {a + c}x$ and $x = {x}$. The terms are ${a + x}$, ${b + x}$, ${c + x}$.",
             "The quotient of the second and the first term equals the quotient of the third and the second.", [f"Eq(({b}+({x}))**2, ({a}+({x}))*({c}+({x})))"])


def spiral(deg, k):
    P, O, L = {"O": (0.0, 0.0), "A": (1.0, 0.0)}, [seg("O", "A")], 1.0
    prev = "A"
    for i in range(1, k + 1):
        L /= math.cos(math.radians(deg))
        t = math.radians(deg * i)
        P[f"q{i}"] = (L * math.cos(t), L * math.sin(t))
        O += [seg(prev, f"q{i}"), seg("O", f"q{i}"), {"kind": "angle", "at": prev, "from": "O", "to": f"q{i}", "right": True}]
        prev = f"q{i}"
    z = 6 / max(max(abs(c) for c in p) for p in P.values())
    return geo_fig({i: (x * z, y * z) for i, (x, y) in P.items()}, O, show=("O", "A"), height=190)


@D.kind("figure", 3, [(45, 3, 7, 4), (45, 5, 6, 4), (30, 9, 4, 3)])
def _(deg, a, k, sh):
    r = sp.sqrt(2) if deg == 45 else 2 / sp.sqrt(3)
    v = sp.radsimp(a * r ** k)
    w = lambda e, *t: (tx(sp.radsimp(e)), *t)
    return E(f"Right-angled triangles with an angle of ${deg}^\\circ$ at $O$ are drawn one after another. The hypotenuse of each triangle is a side of the next one. The first ${sh}$ triangles are shown, and $OA = {a}$ cm. Find the exact length, in cm, of the hypotenuse of triangle ${k}$.", tx(v),
             [w(a * r ** (k - 1), "steps", f"The first hypotenuse is already $r \\cdot OA$. Triangle ${k}$ needs ${k}$ multiplications."), w(a * r ** (k + 1), "arith", "One multiplication too many."), w(a * (1 + k * (r - 1)), "linear") if deg == 45 else w(a / r ** k, "arith", "The hypotenuse is longer than the other sides, so the lengths must grow.")],
             f"In each triangle the hypotenuse is the longer side at $O$, so it is $\\frac{{1}}{{\\cos {deg}^\\circ}} = {sp.latex(sp.radsimp(r))}$ times the side next to the angle. The hypotenuse of triangle ${k}$ is ${a}\\left({sp.latex(sp.radsimp(r))}\\right)^{k} = {sp.latex(v)}$ cm.",
             f"What is the ratio of the hypotenuse to the side next to the angle of ${deg}^\\circ$?", [f"Eq(simplify({a}/cos({deg}*pi/180)**{k} - ({v})), 0)"], fig=spiral(deg, sh))


@D.kind("modelling", 2, [("A filter removes $35\\%$ of the dirt in the water that passes through it. The water goes through several of these filters, one after another. Find the least number of filters needed so that less than $1\\%$ of the dirt remains.", 35, 1),
                         ("Each sheet of dark glass stops $20\\%$ of the light that reaches it. Several sheets are placed one behind another. Find the least number of sheets needed so that less than $5\\%$ of the light passes through all of them.", 20, 5),
                         ("Every hour a patient's body removes $45\\%$ of the medicine that is still in the blood. Find the least number of complete hours after which less than $2\\%$ of the medicine is left.", 45, 2)])
def _(s, p, q):
    k = least(lambda i: Q(100 - p, 100) ** i < Q(q, 100))
    b = least(lambda i: Q(p, 100) ** i < Q(q, 100))
    li = least(lambda i: 100 - p * i < q)
    z = dec(Q(100 - p, 100))
    return N(s, k,
             [(k - 1, "one-off"), (b, "arith", f"${p}\\%$ is the part that is lost. Multiply by the part that stays."), (li, "linear", f"Each time ${p}\\%$ of what is left is lost, not ${p}\\%$ of the amount at the start.")],
             f"Each time ${100 - p}\\%$ stays, so we need ${z}^n < {dec(Q(q, 100))}$. ${z}^{{{k - 1}}} \\approx {float(Q(100 - p, 100) ** (k - 1)):.4f}$ and ${z}^{{{k}}} \\approx {float(Q(100 - p, 100) ** k):.4f}$, so $n = {k}$. A table of values on a calculator shows this quickly.",
             "What fraction stays each time?", [f"Rational({100 - p},100)**{k} < Rational({q},100)", f"Rational({100 - p},100)**{k - 1} >= Rational({q},100)"])


@D.kind("explain", 3, [("u_n \\cdot u_{n+1}", "r^2", [("r", "arith", "Both factors change from one term to the next."), ("2r", "arith", "The two factors $r$ are multiplied, not added."), ("r^3", "arith", "Write out $v_1$ and $v_2$ and divide.")], "\\frac{v_{n+1}}{v_n} = \\frac{u_{n+1} \\cdot u_{n+2}}{u_n \\cdot u_{n+1}} = \\frac{u_{n+2}}{u_n} = r^2", "((3*x**1)*(3*x**2))/((3*x**0)*(3*x**1)), x**2"),
                         ("u_{3n}", "r^3", [("3r", "arith", "Three steps multiply by $r$ three times. They do not add."), ("r", "arith", "The next term of $v_n$ is three places further in $u_n$."), ("\\frac{r}{3}", "arith", "Write out $v_1 = u_3$ and $v_2 = u_6$ and divide.")], "\\frac{v_{n+1}}{v_n} = \\frac{u_{3n+3}}{u_{3n}} = r^3", "(3*x**5)/(3*x**2), x**3"),
                         ("\\frac{4}{(u_n)^2}", "\\frac{1}{r^2}", [("r^2", "arith", "$u_n$ is in the denominator."), ("\\frac{4}{r^2}", "arith", "The factor $4$ is in every term, so it cancels."), ("\\frac{1}{r}", "arith", "$u_n$ is squared, so the ratio is squared too.")], "\\frac{v_{n+1}}{v_n} = \\frac{(u_n)^2}{(u_{n+1})^2} = \\frac{1}{r^2}", "(4/(3*x)**2)/(4/3**2), 1/x**2")])
def _(f, v, w, y, ch):
    return T(f"The geometric sequence $u_n$ has common ratio $r$, and none of its terms is $0$. The sequence $v_n = {f}$ is also geometric. Find its common ratio in terms of $r$.", v, w,
             f"${y}$.", "Divide $v_{n+1}$ by $v_n$.", [f"Eq(simplify({ch.split(', ')[0]} - ({ch.split(', ')[1]})), 0)"])


# ---------------------------------------------------------------- E
G_ = Part("E", 2, "Geometric series", "Write down the first term, the ratio and the number of terms.",
          "Find sums of geometric series and work back from sums to terms.",
          "$S_n = \\frac{u_1(r^n - 1)}{r - 1}$. Every term is also a difference of two sums: $u_n = S_n - S_{n-1}$.")


@G_.kind("direct", 1, [(0, 6, 5, 2), (1, 5, 2, 3), (2, 6, 64, Q(1, 2))])
def _(lo, hi, c, r):
    r = Q(r)
    k = hi - lo + 1
    g = lambda a, i: a * (r ** i - 1) / (r - 1)
    a = c * r ** lo
    v = g(a, k)
    ex = f"{c} \\cdot {rat(r)}^k" if r.q == 1 else f"{c}\\left({rat(r)}\\right)^k"
    return N(f"Find the value of $\\sum_{{k={lo}}}^{{{hi}}} {ex}$.", v,
             [(g(a, k - 1), "count"), (g(c, k), "arith", f"Put $k = {lo}$ into the formula to find the first term.") if lo else (g(c * r, hi), "count", "The term with $k = 0$ is missing."), (c * r ** hi, "term-as-sum"), (g(a, k + 1), "count")],
             f"The first term is ${n(a)}$, the ratio is ${rat(r)}$ and there are ${k}$ terms. The sum is " + (f"$\\frac{{{n(a)}({rat(r)}^{k} - 1)}}{{{rat(r)} - 1}} = {n(v)}$." if r > 1 else f"$\\frac{{{n(a)}\\left(1 - \\left({rat(r)}\\right)^{k}\\right)}}{{1 - {rat(r)}}} = {n(v)}$."),
             "Write out the first term and count the terms.", [f"Eq(Sum({c}*{S(r)}**k, (k, {lo}, {hi})).doit(), {S(v)})"])


@G_.kind("figure", 2, [(5, 3), (8, Q(1, 2)), (3, -2)])
def _(a, r):
    r = Q(r)
    g = lambda i: a * (r ** i - 1) / (r - 1)
    s = [g(i) for i in (1, 2, 3)]
    return N(f"The table shows sums of the first $n$ terms of a geometric sequence. Find $S_5$.{table(['$n$', '$1$', '$2$', '$3$'], [['$S_n$', *map(m, s)]])}", g(5),
             [(a * r ** 4, "term-as-sum", "That is the fifth term. The question asks for the sum of five terms."), (g(4), "stops-early", "That is $S_4$."), (s[1] * (Q(s[1], s[0])) ** 3, "arith", "The terms form a geometric sequence. Their sums do not.")],
             f"The terms are $u_1 = {n(s[0])}$, $u_2 = {n(s[1])} - {n(s[0])} = {n(a * r)}$ and $u_3 = {n(s[2])} - {par(s[1])} = {n(a * r * r)}$, so $r = {rat(r)}$. Then $u_4 = {n(a * r ** 3)}$, $u_5 = {n(a * r ** 4)}$ and $S_5 = {n(g(5))}$.",
             "Subtract neighbouring sums to find the terms.", [f"Eq(Sum({a}*({S(r)})**(k-1), (k, 1, 5)).doit(), {S(g(5))})", f"Eq(Sum({a}*({S(r)})**(k-1), (k, 1, 3)).doit(), {S(s[2])})"])


@G_.kind("reverse", 3, [(4, 2), (5, 3), (24, Q(1, 2))])
def _(a, r):
    r = Q(r)
    s2, s4 = a * (1 + r), a * (1 + r) * (1 + r * r)
    return N(f"All terms of a geometric sequence are positive, $S_2 = {n(s2)}$ and $S_4 = {n(s4)}$. Find $u_1$.", a,
             [(r, "ratio-as-term"), (a * r, "stops-early", "That is $u_2$."), (s2 / (1 + r * r), "root", "The number found is $r^2$, not $r$."), (s2 / 2, "arith", "The first two terms are not equal.")],
             f"$u_3 + u_4 = r^2(u_1 + u_2)$, so ${n(s4)} - {n(s2)} = {n(s2)}r^2$ and $r^2 = {rat(r * r)}$. As the terms are positive, $r = {rat(r)}$. Then $u_1\\left(1 + {rat(r)}\\right) = {n(s2)}$ gives $u_1 = {a}$.",
             "Compare $u_3 + u_4$ with $u_1 + u_2$.", [f"Eq({a}+{a}*{S(r)}, {S(s2)})", f"Eq({a}*({S(r)}**4-1)/({S(r)}-1), {S(s4)})"])


@G_.kind("modelling", 3, [(50, 40, 4), (80, 25, 3), (20, 70, 8)])
def _(d, p, k):
    r = Q(p, 100)
    g = lambda i: d * (1 - r ** i) / (1 - r)
    v = g(k)
    t = s3(v)
    return T(f"A patient takes ${d}$ mg of a medicine every morning. By the next morning ${p}\\%$ of the medicine in the body is still there. Find the amount in the body just after dose number ${k}$, in mg, correct to 3 significant figures.", t,
             [(s3(v - d), "arith", f"That is the amount just before dose number ${k}$."), (s3(d / (1 - r)), "arith", f"That is the amount after very many doses, not after ${k}$."), (s3(g(k + 1)), "arith", "One dose too many was counted."), (n(d * k), "arith", "This ignores that part of the medicine leaves the body every day.")],
             f"The amount is ${d} + {d}({dec(r)}) + {f'{chr(92)}cdots + ' if k > 3 else ''}{d}({dec(r)})^{k - 1}$, a geometric series with ${k}$ terms. $S_{k} = \\frac{{{d}(1 - {dec(r)}^{k})}}{{1 - {dec(r)}}} {'=' if Q(t) == v else f'{chr(92)}approx'} {t}$.",
             "How much of each earlier dose is still there? Write the amounts as a series.", [near(f"Sum({d}*{S(r)}**k, (k, 0, {k - 1})).doit()", t)])


# ---------------------------------------------------------------- F
M_ = Part("F", 2, "Compound interest and depreciation", "Find the factor for one period and the number of periods.",
          "Use geometric sequences for investments and for things that lose value.",
          "$FV = PV\\left(1 + \\frac{r}{100k}\\right)^{kn}$, where $k$ is the number of periods in a year. For a loss of $r\\%$ the factor is $1 - \\frac{r}{100}$.")
PER = {12: ("monthly", "month"), 4: ("quarterly", "quarter of a year"), 2: ("half-yearly", "half-year")}


@M_.kind("stripped-drill", 1, [("7.2", 12), ("5", 4), ("3.8", 2)])
def _(r, k):
    i = Q(r) / k / 100
    return N(f"An account pays a nominal annual interest rate of ${r}\\%$, compounded {PER[k][0]}. Write down the exact number by which the balance is multiplied every {PER[k][1]}.", 1 + i,
             [(1 + Q(r) / 100, "rate-split"), (i, "arith", "That is only the interest. The money itself stays in the account too."), (1 + 10 * i, "arith", f"${n(100 * i)}\\%$ as a decimal is ${n(i) if i.q <= 1000 else dec(i)}$.")],
             f"The rate for one period is $\\frac{{{r}}}{{{k}}} = {n(100 * i)}\\%$, so the factor is $1 + {dec(i)} = {dec(1 + i)}$.",
             "How many periods are there in a year?", [f"Eq(1 + {S(Q(r))}/(100*{k}), {S(1 + i)})"], f=lambda v: f"${dec(v)}$")


@M_.kind("direct", 2, [("value", 8000, "4.5", 4, 6), ("interest", 12500, "3.6", 12, 4), ("start", 20000, "5.2", 2, 5)])
def _(ask, P, r, k, y):
    q = Q(r)
    M = (1 + q / (100 * k)) ** (k * y)
    f = {"value": lambda M: P * M, "interest": lambda M: P * M - P, "start": lambda M: P / M}[ask]
    t = lambda M: big(round(float(f(M))))
    s = {"value": f"${n(P)}$ euros are invested at a nominal annual interest rate of ${r}\\%$, compounded {PER[k][0]}. Find the value of the investment after ${y}$ years, correct to the nearest euro.",
         "interest": f"${n(P)}$ euros are invested at a nominal annual interest rate of ${r}\\%$, compounded {PER[k][0]}. Find the total interest earned in ${y}$ years, correct to the nearest euro.",
         "start": f"An account pays a nominal annual interest rate of ${r}\\%$, compounded {PER[k][0]}. Find the amount that must be invested now to have ${n(P)}$ euros after ${y}$ years, correct to the nearest euro."}[ask]
    base = f"1 + \\frac{{{r}}}{{100 \\cdot {k}}}"
    y_ = {"value": f"{n(P)}\\left({base}\\right)^{{{k * y}}}", "interest": f"{n(P)}\\left({base}\\right)^{{{k * y}}} - {n(P)}", "start": f"{n(P)} \\div \\left({base}\\right)^{{{k * y}}}"}[ask]
    e = {"value": "{P}*{M}", "interest": "{P}*{M} - {P}", "start": "{P}/{M}"}[ask].format(P=P, M=f"(1 + {S(q)}/(100*{k}))**{k * y}")
    return T(s, t(M), [(t((1 + q / 100) ** y), "arith", f"This compounds once a year. Here interest is added ${k}$ times a year."), (t((1 + q / (100 * k)) ** y), "arith", f"There are ${k} \\cdot {y}$ periods, not ${y}$."), (t(1 + q * y / 100), "simple")],
             f"There are ${k} \\cdot {y} = {k * y}$ periods, so the {'interest' if ask == 'interest' else 'amount'} is ${y_} \\approx {t(M)}$ euros. The finance solver of a calculator gives the same.",
             "Find the factor for one period and count the periods.", [near(e, t(M))])


@M_.kind("figure", 2, [(32, 18), (25, 16), (25, 9)])
def _(a, b):
    r = sp.sqrt(Q(b, a))
    assert r.is_Rational
    p = lambda v: n(100 * Q(v)) + "\\%"
    tot = 1 - Q(b, a)
    return T("The graph shows the value of a machine, in thousands of dollars, $t$ years after it was bought. The machine loses the same percentage of its value every year. The marked points have whole-number coordinates. Find this yearly percentage.", p(1 - r),
             [(p(r), "arith", "That is the part of the value that is kept each year."), (p(tot), "stops-early", "That is the loss over the whole two years."), (p(tot / 2), "linear", "The loss over two years cannot be halved, because the second loss is taken from a smaller value.")],
             f"In two years the value goes from ${a}$ to ${b}$, so the yearly factor $q$ satisfies ${a}q^2 = {b}$. $q = \\sqrt{{{F(b, a)}}} = {n(r)}$, a loss of ${p(1 - r)}$ each year.",
             "By what factor does the value change in two years? What is the factor for one year?", [f"Eq({a}*(1-{S(1 - r)})**2, {b})"],
             fig=plane(x=(0, 5), y=(0, a + (2 if a == 32 else 1)), data=True, xStep=1, yStep=2 if a == 32 else 1, xLabel="t (years)", yLabel="value (thousands)", paths=curve(lambda t: a * float(r) ** t, (0, 5), (0, a + 2)), points=[(0, a), (2, b)]))


@M_.kind("compare", 2, [("8", 0), ("12", 0), ("21", 1)])
def _(r, back):
    r = Q(r)
    p = lambda v: n(v) + "\\%"
    if back:
        v = 200 * (sp.sqrt(1 + r / 100) - 1)
        return T(f"Bank $A$ pays ${n(r)}\\%$ interest per year, compounded yearly. Bank $B$ compounds half-yearly. After one year both banks give exactly the same amount. Find the nominal annual interest rate of bank $B$.", p(v),
                 [(p(r), "arith", "With this rate bank $B$ would give more, because it adds interest twice."), (p(v / 2), "rate-split", "That is the rate for half a year. The nominal annual rate is twice as large."), (p(r / 2), "simple", "Halving the rate does not work, because the first interest also earns interest.")],
                 f"In a year bank $A$ multiplies by ${dec(1 + r / 100)}$. Bank $B$ multiplies twice by $q$, so $q^2 = {dec(1 + r / 100)}$ and $q = {dec(1 + v / 200)}$. That is ${p(v / 2)}$ for each half-year and ${p(v)}$ as a nominal annual rate.",
                 "Compare what each bank multiplies the money by in one whole year.", [f"Eq((1+{S(v)}/200)**2, 1+{S(r)}/100)"])
    v = 100 * ((1 + r / 200) ** 2 - 1)
    return T(f"Bank $A$ pays a nominal annual interest rate of ${n(r)}\\%$, compounded half-yearly. Bank $B$ compounds only once a year. After one year both banks give exactly the same amount. Find the annual interest rate of bank $B$.", p(v),
             [(p(r), "simple", "In bank $A$ the interest of the first half-year also earns interest."), (p(2 * r), "rate-split"), (p(100 * ((1 + r / 100) ** 2 - 1)), "rate-split"), (p(r / 2), "rate-split", "That is the rate for half a year.")],
             f"In a year bank $A$ multiplies by $\\left(1 + \\frac{{{n(r)}}}{{200}}\\right)^2 = {dec(1 + r / 200)}^2 = {dec(1 + v / 100)}$. So bank $B$ needs ${p(v)}$.",
             "Compare what each bank multiplies the money by in one whole year.", [f"Eq((1+{S(r)}/200)**2, 1+{S(v)}/100)"])


@M_.kind("multi-step", 3, [("car", 30000, 14, 12000, "3.5"), ("machine", 50000, 18, 20000, "5"), ("boat", 24000, 10, 15000, "4")])
def _(what, V, p, P, r):
    q = Q(r)
    a, b = 1 - Q(p, 100), 1 + q / 100
    k = least(lambda i: P * b ** i > V * a ** i)
    return N(f"A {what} is worth ${n(V)}$ dollars and loses ${p}\\%$ of its value every year. At the same time ${n(P)}$ dollars are invested at ${r}\\%$ per year, compounded yearly. Find the least number of complete years after which the investment is worth more than the {what}.", k,
             [(k - 1, "one-off"), (least(lambda i: V * a ** i < P), "arith", "The investment does not stay the same. It grows too."), (least(lambda i: P * b ** i > V), "arith", f"The {what} does not keep its value. It becomes cheaper every year."), (k + 1, "one-off", "This works, but a smaller number of years already works.")],
             f"We need ${n(P)}({dec(b)})^n > {n(V)}({dec(a)})^n$. For $n = {k - 1}$ the values are about ${big(math.floor(P * b ** (k - 1) + Q(1, 2)))}$ and ${big(math.floor(V * a ** (k - 1) + Q(1, 2)))}$. For $n = {k}$ they are about ${big(math.floor(P * b ** k + Q(1, 2)))}$ and ${big(math.floor(V * a ** k + Q(1, 2)))}$. So $n = {k}$.",
             "Write both values after $n$ years and compare them in a table.", [f"{P}*{S(b)}**{k} > {V}*{S(a)}**{k}", f"{P}*{S(b)}**{k - 1} <= {V}*{S(a)}**{k - 1}"])


# ---------------------------------------------------------------- G
X_ = Part("G", 1, "Powers and the meaning of a logarithm", "A logarithm is an exponent. Say it as a sentence about powers.",
          "Use the laws of exponents and move between $a^x = b$ and $x = \\log_a b$.",
          "$\\log_a b$ is the exponent that turns $a$ into $b$. The number $b$ must be positive.")


@X_.kind("direct", 1, [("\\log_2(\\log_3 81)", 2, "\\log_3 81 = 4", "\\log_2 4 = 2", [("4", "stops-early", "That is the inner logarithm. One more logarithm is left."), ("8", "law", "The two logarithms were multiplied. The second one is inside the first."), ("16", "swap", "That is $2^4$. You need the exponent that turns $2$ into $4$.")], ["Eq(3**4, 81)", "Eq(2**2, 4)"]),
                       ("\\log_4(\\ln e^{64})", 3, "\\ln e^{64} = 64", "\\log_4 64 = 3", [("64", "stops-early", "That is the inner logarithm. One more logarithm is left."), ("16", "law", "$64$ was divided by $4$. You need an exponent."), ("4", "arith", "Check the power: $4^4 = 256$.")], ["Eq(log(exp(64)), 64)", "Eq(4**3, 64)"]),
                       ("\\log_5(\\log_7 7)", 0, "\\log_7 7 = 1", "\\log_5 1 = 0", [("1", "stops-early", "That is the inner logarithm. One more logarithm is left."), ("\\frac{1}{5}", "law", "$1$ was divided by $5$. You need an exponent."), ("5", "swap", "$5$ is the base. You need the exponent that turns $5$ into $1$.")], ["Eq(7**1, 7)", "Eq(5**0, 1)"])])
def _(e, v, i, o, w, ch):
    return T(f"Find the value of ${e}$.", str(v), w, f"First the inner logarithm: ${i}$. Then ${o}$.", "Start with the logarithm inside the brackets.", ch)


def mono(c, a, b, x, y):
    """c x^a y^b as one fraction with positive exponents."""
    c = Q(c)
    p = lambda v, e: "" if e == 0 else v if e == 1 else f"{v}^{{{e}}}" if e > 9 else f"{v}^{e}"
    up = p(x, a) * (a > 0) + p(y, b) * (b > 0)
    dn = p(x, -a) * (a < 0) + p(y, -b) * (b < 0)
    top = (str(c.p) if c.p != 1 or not up else "") + up
    bot = (str(c.q) if c.q != 1 else "") + dn
    return F(top, bot) if bot else top


@X_.kind("direct", 1, [("x", "y", 2, 3, -1, 3, 4, 2, 2), ("a", "b", 3, -2, 1, 2, 6, -5, 4), ("p", "q", 5, 2, -3, 2, 10, -1, -4)])
def _(x, y, c, e, f, k, d, g, h):
    p = lambda v, e: v if e == 1 else f"{v}^{{{e}}}"
    v = (Q(c ** k, d), e * k - g, f * k - h)
    return T(f"Simplify $\\frac{{({c}{p(x, e)}{p(y, f)})^{k}}}{{{d}{p(x, g)}{p(y, h)}}}$. Give your answer with positive exponents only.", mono(*v, x, y),
             [(mono(Q(c, d), v[1], v[2], x, y), "inside", f"The number ${c}$ in the bracket is raised to the power ${k}$ too."), (mono(v[0], e + k - g, f + k - h, x, y), "law", "For a power of a power the exponents are multiplied, not added."), (mono(v[0], e * k + g, f * k + h, x, y), "law", "When you divide, the exponents are subtracted."), (mono(v[0], -v[1], -v[2], x, y), "sign", "The fraction is upside down.")],
             f"The numerator is ${c ** k}{p(x, e * k)}{p(y, f * k)}$. Dividing gives ${rat(v[0])}{p(x, f'{e * k} - ({g})' if g < 0 else f'{e * k} - {g}')}{p(y, f'{f * k} - ({h})' if h < 0 else f'{f * k} - {h}')} = {mono(*v, x, y)}$.",
             "Raise every factor in the bracket to the power first.", [f"Eq(simplify(({c}*x**({e})*y**({f}))**{k}/({d}*x**({g})*y**({h})) - {S(v[0])}*x**({v[1]})*y**({v[2]})), 0)"])


@X_.kind("figure", 1, [(3, 2, 5), (4, 2, 3), (5, 3, 2)])
def _(b, j, p):
    return N(f"The table shows values of $f(x) = \\log_a x$. Find the value of $p$.{table(['$x$', f'${F(1, b ** j)}$', f'${b ** p}$'], [['$f(x)$', f'${-j}$', '$p$']])}", p,
             [(-p, "sign", f"${b ** p}$ is greater than $1$, so its logarithm is positive."), (b, "stops-early", "That is the base $a$."), (Q(b ** p, b), "law", "The number was divided by the base. You need an exponent."), (p + 1, "arith", "Count the factors again.")],
             f"$a^{{{-j}}} = {F(1, b ** j)}$, so $a^{j} = {b ** j}$ and $a = {b}$. Then ${b}^p = {b ** p}$ gives $p = {p}$.",
             "Use the first column to find the base $a$.", [f"Eq(Rational({b})**(-{j}), Rational(1,{b ** j}))", f"Eq({b}**{p}, {b ** p})"])


@X_.kind("reverse", 2, [("8^a \\cdot 4^b = 2^n", "3a + 2b", "8^a = 2^{3a}$ and $4^b = 2^{2b}", [("6ab", "law", "When powers with the same base are multiplied, the exponents are added."), ("2a + 3b", "swap", "$8 = 2^3$ and $4 = 2^2$."), ("a + b", "law", "The bases are different, so the exponents cannot be added yet.")], "Eq(8**5*4**7, 2**(3*5+2*7))"),
                         ("\\frac{9^a}{27^b} = 3^n", "2a - 3b", "9^a = 3^{2a}$ and $27^b = 3^{3b}", [("\\frac{2a}{3b}", "law", "When powers are divided, the exponents are subtracted."), ("2a + 3b", "sign", "Here the powers are divided."), ("3a - 2b", "swap", "$9 = 3^2$ and $27 = 3^3$.")], "Eq(Rational(9**5, 27**4), 3**(2*5-3*4)*1)"),
                         ("125 \\cdot 25^a \\cdot \\left(\\frac{1}{5}\\right)^b = 5^n", "2a - b + 3", "125 = 5^3$, $25^a = 5^{2a}$ and $\\left(\\frac{1}{5}\\right)^b = 5^{-b}", [("2a + b + 3", "sign", "$\\frac{1}{5} = 5^{-1}$, so the exponent of this factor is negative."), ("-6ab", "law", "When powers with the same base are multiplied, the exponents are added."), ("2a - b", "arith", "The factor $125$ is missing.")], "Eq(125*25**3*Rational(1,5)**4, 5**(2*3-4+3))")])
def _(e, v, y, w, ch):
    b = e.split("= ")[1][0]
    return T(f"Given that ${e}$, express $n$ in terms of $a$ and $b$.", v, w, f"${y}$. The exponents give $n = {v}$.", f"Write every factor as a power of ${b}$.", [ch])


@X_.kind("explain", 2, [("\\ln(6 - 2x)", "x < 3", [("x \\le 3", "ends", "At $x = 3$ the number inside is $0$, and $\\ln 0$ is not defined."), ("x > 3", "sign", "Dividing by a negative number reverses the inequality sign."), ("x > 0", "domain", "The number inside the logarithm must be positive, not $x$ itself.")], "$6 - 2x > 0$ gives $x < 3$.", ["Eq(solveset(6-2*x>0, x, S.Reals), Interval.open(-oo, 3))"]),
                         ("\\log(x - 1) + \\ln(7 - 2x)", "1 < x < \\frac{7}{2}", [("x > 1", "domain", "The second logarithm gives a condition too."), ("1 \\le x \\le \\frac{7}{2}", "ends", "At the end values one of the numbers inside is $0$."), ("x < \\frac{7}{2}", "domain", "The first logarithm gives a condition too.")], "$x - 1 > 0$ gives $x > 1$, and $7 - 2x > 0$ gives $x < \\frac{7}{2}$. Both must be true.", ["Eq(solveset(7-2*x>0, x, S.Reals).intersect(solveset(x-1>0, x, S.Reals)), Interval.open(1, Rational(7,2)))"]),
                         ("\\log_2(x + 4) - \\log(5 - x)", "-4 < x < 5", [("x > -4", "domain", "The second logarithm gives a condition too."), ("-4 \\le x \\le 5", "ends", "At the end values one of the numbers inside is $0$."), ("0 < x < 5", "domain", "$x$ may be negative. Only the numbers inside the logarithms must be positive.")], "$x + 4 > 0$ gives $x > -4$, and $5 - x > 0$ gives $x < 5$. Both must be true.", ["Eq(solveset(5-x>0, x, S.Reals).intersect(solveset(x+4>0, x, S.Reals)), Interval.open(-4, 5))"])])
def _(e, v, w, y, ch):
    return T(f"Find all real values of $x$ for which ${e}$ is defined. Write your answer as an inequality.", v, w, y, "What must be true for the number inside a logarithm?", ch)


@X_.kind("modelling", 3, [("The pH of a liquid is $-\\log h$, where $h$ is the concentration of hydrogen ions. Liquid $A$ has pH $6.1$ and liquid $B$ has pH $3.1$. How many times as large is $h$ in liquid $B$ as in liquid $A$?", 1000, [("3", "stops-early", "That is the difference of the pH values. It is an exponent of $10$."), ("30", "law", "A difference of $3$ in a logarithm means the factor $10^3$, not $10 \\cdot 3$."), ("\\frac{1}{1000}", "swap", "A lower pH means a larger concentration, because of the minus sign.")], "$h = 10^{-\\text{pH}}$, so the quotient is $\\frac{10^{-3.1}}{10^{-6.1}} = 10^3 = 1000$.", ["Eq(simplify(Rational(10)**Rational(-31,10)/Rational(10)**Rational(-61,10)), 1000)"]),
                           ("The loudness of a sound in decibels is $L = 10\\log\\frac{I}{I_0}$, where $I$ is the intensity and $I_0$ is a constant. A quiet office has $L = 45$ and a busy road has $L = 85$. How many times as large is $I$ on the road as in the office?", 10000, [("40", "stops-early", "That is the difference of the loudness values."), ("4", "stops-early", "That is the difference of the logarithms. It is an exponent of $10$."), ("400", "law", "A difference of $4$ in a logarithm means the factor $10^4$.")], "The difference is $40 = 10\\log\\frac{I_2}{I_1}$, so $\\log\\frac{I_2}{I_1} = 4$ and $\\frac{I_2}{I_1} = 10^4 = 10\\,000$.", ["Eq(simplify(Rational(10)**Rational(85,10)/Rational(10)**Rational(45,10)), 10000)"]),
                           ("The magnitude of an earthquake is $M = \\log\\frac{A}{A_0}$, where $A$ is the size of the waves and $A_0$ is a constant. One earthquake has $M = 3.2$ and another has $M = 5.2$. How many times as large is $A$ for the second earthquake as for the first?", 100, [("2", "stops-early", "That is the difference of the magnitudes. It is an exponent of $10$."), ("20", "law", "A difference of $2$ in a logarithm means the factor $10^2$, not $10 \\cdot 2$."), ("1.625", "law", "The magnitudes were divided. Go back to the values of $A$ first.")], "$A = A_0 \\cdot 10^M$, so the quotient is $\\frac{10^{5.2}}{10^{3.2}} = 10^2 = 100$.", ["Eq(simplify(Rational(10)**Rational(52,10)/Rational(10)**Rational(32,10)), 100)"])])
def _(s, v, w, y, ch):
    return T(s, big(v), w, y, "Write each value as a power of $10$ and divide.", ch)


# ---------------------------------------------------------------- H
H = Part("H", 2, "Simple deductive proof", "Use letters for any integer, and different letters for different integers.",
         "Write integers with letters, find what a proof shows, and find where a proof breaks.",
         "Even: $2n$. Odd: $2n + 1$. Consecutive: $n$, $n + 1$. Each line of a proof must follow from the line before it.")


@H.kind("stripped-drill", 1, [("The even number $2m$ and the odd number $2n + 1$ are given, where $m$ and $n$ are integers. The sum of their squares can be written as $4K + 1$, where $K$ is an integer.", "m^2 + n^2 + n", "4m^2 + 4n^2 + 4n + 1 = 4(m^2 + n^2 + n) + 1", [("m^2 + n^2", "arith", "The square of $2n + 1$ also has the term $4n$."), ("4m^2 + 4n^2 + 4n", "stops-early", "The factor $4$ has to be taken out."), ("(m + n)^2 + n", "arith", "The square of each number is taken before adding.")], "(2*x)**2+(2*y+1)**2 - 4*(x**2+y**2+y) - 1"),
                               ("The odd numbers $2m + 1$ and $2n + 1$ are given, where $m$ and $n$ are integers. Their product can be written as $2K + 1$, where $K$ is an integer.", "2mn + m + n", "4mn + 2m + 2n + 1 = 2(2mn + m + n) + 1", [("2mn", "arith", "The middle terms $2m$ and $2n$ are missing."), ("4mn + 2m + 2n", "stops-early", "The factor $2$ has to be taken out."), ("mn + m + n", "arith", "$2m \\cdot 2n = 4mn$, and half of it is $2mn$.")], "(2*x+1)*(2*y+1) - 2*(2*x*y+x+y) - 1"),
                               ("The odd number $2m + 1$ and the even number $2n$ are given, where $m$ and $n$ are integers. The square of the odd number minus the square of the even number can be written as $4K + 1$, where $K$ is an integer.", "m^2 + m - n^2", "4m^2 + 4m + 1 - 4n^2 = 4(m^2 + m - n^2) + 1", [("m^2 - n^2", "arith", "The square of $2m + 1$ also has the term $4m$."), ("m^2 + m + n^2", "sign"), ("4m^2 + 4m - 4n^2", "stops-early", "The factor $4$ has to be taken out.")], "(2*x+1)**2-(2*y)**2 - 4*(x**2+x-y**2) - 1")])
def _(s, v, y, w, ch):
    return T(f"{s} Find $K$ in terms of $m$ and $n$.", v, w, f"Expanding gives ${y}$, so $K = {v}$.", "Expand, keep the $1$ apart and take out the common factor.", [f"Eq(expand({ch}), 0)"])


@H.kind("figure", 2, [(6, 1, 1, "2 by 2 block of numbers"), (5, 2, 2, "3 by 3 block of numbers"), (6, 1, 2, "block with 2 rows and 3 columns")])
def _(w, dr, dc, name):
    v = dr * w * dc
    name = name.replace("2 by 2", "$2$ by $2$").replace("3 by 3", "$3$ by $3$").replace("with 2 rows and 3", "with $2$ rows and $3$")
    rows = [[f"${r * w + c + 1}$" for c in range(w)] for r in range(4)]
    A_, B_, C_ = dc, dr * w, dr * w + dc
    return N(f"The positive integers are written in rows of ${w}$. The table shows the first rows. Take any {name} and let $n$ be the number in its top left corner. The product of the top right and bottom left corners minus the product of the top left and bottom right corners is always the same number. Find this number.{table(rows[0], rows[1:])}", v,
             [(-v, "sign", "The products were subtracted in the wrong order."), (C_, "arith", "That is the difference of the two numbers on one diagonal."), (A_ + B_, "arith", "The numbers were added, not multiplied."), (w, "arith", "That is the answer for a block of $2$ by $2$ numbers."), (2 * w, "arith", "That is the answer for a block with $2$ rows and $3$ columns.")],
             f"The corners are $n$, $n + {A_}$, $n + {B_}$ and $n + {C_}$. $(n + {A_})(n + {B_}) - n(n + {C_}) = n^2 + {A_ + B_}n + {v} - n^2 - {C_}n = {v}$ for every $n$.",
             "Write the other three corners in terms of $n$.", [f"Eq(expand((x+{A_})*(x+{B_})-x*(x+{C_})), {v})"])


@H.kind("explain", 2, [("five consecutive integers", 5, "n + (n + 1) + (n + 2) + (n + 3) + (n + 4) = 5n + 10 = 5(n + 2)", [("10", "example", "$1 + 2 + 3 + 4 + 5 = 15$ is not a multiple of $10$."), ("15", "example", "$2 + 3 + 4 + 5 + 6 = 20$ is not a multiple of $15$."), ("1", "example", "Take out a common factor from the sum.")], (15, 20)),
                         ("four consecutive odd integers", 8, "(2n + 1) + (2n + 3) + (2n + 5) + (2n + 7) = 8n + 16 = 8(n + 2)", [("4", "example", "This always divides the sum, but a larger number does too."), ("2", "example", "This always divides the sum, but a larger number does too."), ("16", "example", "$3 + 5 + 7 + 9 = 24$ is not a multiple of $16$.")], (16, 24)),
                         ("three consecutive even integers", 6, "2n + (2n + 2) + (2n + 4) = 6n + 6 = 6(n + 1)", [("3", "example", "This always divides the sum, but a larger number does too."), ("2", "example", "This always divides the sum, but a larger number does too."), ("12", "example", "$4 + 6 + 8 = 18$ is not a multiple of $12$.")], (12, 18))])
def _(s, v, y, w, g):
    return T(f"Find the largest integer that divides the sum of any {s}.", str(v), w, f"${y}$. The integer in the bracket can be odd or even, so only ${v}$ divides every such sum. For example, ${g[0]}$ and ${g[1]}$ have no larger common divisor.", "Write the numbers with one letter $n$ and add them.", [f"Eq(gcd({g[0]}, {g[1]}), {v})"])


@H.kind("explain", 2, [("n^2 + n + 11", lambda k: k * k + k + 11), ("2n^2 + 11", lambda k: 2 * k * k + 11), ("n^2 - n + 17", lambda k: k * k - k + 17)])
def _(e, f):
    k = least(lambda i: not sp.isprime(f(i)))
    a, b = list(sp.factorint(f(k)))[0], f(k) // list(sp.factorint(f(k)))[0]
    return N(f"The value of ${e}$ is a prime number for many positive integers $n$, but not for all of them. Find the smallest positive integer $n$ for which the value is not a prime number.", k,
             [(k - 1, "example", f"For this $n$ the value is ${f(k - 1)}$, which is prime."), (f(k), "stops-early", "That is the value of the expression, not $n$."), (1, "example", f"For $n = 1$ the value is ${f(1)}$, which is prime."), (k + 1, "example", "A smaller $n$ already gives a number that is not prime.")],
             f"For $n = 1$ to $n = {k - 1}$ the values are all prime. For $n = {k}$ the value is ${f(k)} = {a} \\cdot {b}$, which is not prime.",
             "Make a table of values. Try to divide each value by small prime numbers.", [f"Eq({e.replace('^', '**').replace('2n', '2*n').replace('n', str(k)) if '2n' not in e else f'2*{k}**2+11'}, {a}*{b})", *[f"Eq(isprime({f(i)}), True)" for i in range(1, k)]])


@H.kind("find-the-mistake", 3, [
    ("if $n$ is odd, then $n^2 - 1$ is never divisible by $8$", ["Let $n = 2k + 1$, where $k$ is an integer.", "$n^2 - 1 = 4k^2 + 4k$", "$n^2 - 1 = 4k(k + 1)$", "$k(k + 1)$ is odd.", "So $n^2 - 1$ is not divisible by $8$."], 4,
     [("1", "example", "Every odd number can be written in this way."), ("3", "example", "This is a correct factorisation."), ("5", "example", "This line follows from the line before it. The mistake comes earlier.")], "One of $k$ and $k + 1$ is even, so $k(k + 1)$ is always even. Line $4$ is false. In fact $n^2 - 1$ is always divisible by $8$: for $n = 3$ it is $8$.", ["Eq(Mod(3**2-1, 8), 0)", "Eq(Mod(5**2-1, 8), 0)"]),
    ("the only solution of $x^2 - 16 = 3(x - 4)$ is $x = -1$", ["$x^2 - 16 = 3(x - 4)$", "$(x - 4)(x + 4) = 3(x - 4)$", "$x + 4 = 3$", "$x = -1$"], 3,
     [("1", "example", "This line is only the given equation."), ("2", "example", "This is a correct factorisation."), ("4", "example", "This line follows from the line before it. The mistake comes earlier.")], "Line $3$ divides by $x - 4$, which can be $0$. The solution $x = 4$ is lost there.", ["Eq(4**2-16, 3*(4-4))", "Eq((-1)**2-16, 3*(-1-4))"]),
    ("the sum of any odd number and any even number is $1$ more than a multiple of $4$", ["Let the odd number be $2k + 1$ and the even number be $2k$, where $k$ is an integer.", "Their sum is $2k + 1 + 2k$.", "The sum equals $4k + 1$.", "So it is $1$ more than a multiple of $4$."], 1,
     [("2", "example", "The addition is correct for the numbers chosen in the line before."), ("3", "example", "This simplification is correct."), ("4", "example", "This line follows from the line before it. The mistake comes earlier.")], "With the same letter $k$ the two numbers are always neighbours. Line $1$ needs two letters, for example $2k + 1$ and $2m$. The numbers $1$ and $2$ have the sum $3$, so the claim is false.", ["Eq(Mod(1+2, 4), 3)"])])
def _(cl, ls, v, w, y, ch):
    return T(f"A student writes this proof that {cl}. Write down the number of the first line that contains a mistake.{table(['Line', 'Step'], [[f'${i + 1}$', t] for i, t in enumerate(ls)])}", str(v), w, y, "Test each line with a small example, and ask what is allowed in each step.", ch)


# ---------------------------------------------------------------- I
L_ = Part("I", 2, "Laws of logarithms and rational exponents", "The laws are for products, quotients and powers, never for sums.",
          "Use rational exponents, the laws of logarithms and the change of base.",
          "$\\log_a xy = \\log_a x + \\log_a y$, $\\log_a x^m = m\\log_a x$, $\\log_b a = \\frac{\\log_c a}{\\log_c b}$.")


@L_.kind("direct", 1, [(16, 81, -3, 4), (125, 8, -2, 3), (4, 9, 5, 2)])
def _(a, b, p, q):
    r = Q(sp.integer_nthroot(a, q)[0], sp.integer_nthroot(b, q)[0])
    v = r ** p
    return N(f"Find the exact value of $\\left(\\frac{{{a}}}{{{b}}}\\right)^{{{'-' if p < 0 else ''}{F(abs(p), q)}}}$.", v,
             [(1 / v, "sign", "A negative exponent means the reciprocal." if p < 0 else "The exponent is positive, so the fraction is not turned over."), (Q(a, b) * Q(p, q), "law", "The number is raised to the power, not multiplied by the exponent."), (r, "stops-early", f"That is only the root of the fraction. The power ${abs(p)}$ is still missing."), (r ** (abs(p) - 1), "arith", "Check the power.")],
             (f"$\\left(\\frac{{{b}}}{{{a}}}\\right)^{{{F(-p, q)}}} = \\left({R(F(b, a), q)}\\right)^{-p} = \\left({rat(1 / r)}\\right)^{-p} = {rat(v)}$." if p < 0 else f"$\\left({R(F(a, b), q)}\\right)^{p} = \\left({rat(r)}\\right)^{p} = {rat(v)}$."),
             "Take the root first, then the power." + (" What does the minus sign mean?" if p < 0 else ""), [f"Eq(Rational({a},{b})**Rational({p},{q}), {S(v)})"], f=fr)


@L_.kind("direct", 2, [("\\frac{e^2x^3}{\\sqrt{y}}", "2 + 3a - \\frac{b}{2}", "\\ln e^2 + 3\\ln x - \\frac{1}{2}\\ln y", [("6a - \\frac{b}{2}", "product-sum", "$\\ln e^2 = 2$ is added. It does not multiply."), ("2 + 3a - 2b", "law", "A square root is the power $\\frac{1}{2}$."), ("2 + a^3 - \\frac{b}{2}", "product-sum", "The exponent comes out as a factor: $\\ln x^3 = 3\\ln x$.")], (2, 3, Q(-1, 2))),
                         ("\\frac{\\sqrt{xy}}{e^3}", "\\frac{a + b}{2} - 3", "\\frac{1}{2}(\\ln x + \\ln y) - \\ln e^3", [("\\frac{ab}{2} - 3", "product-sum"), ("\\frac{a + b}{6}", "product-sum", "Dividing by $e^3$ subtracts $\\ln e^3 = 3$."), ("\\frac{a}{2} + b - 3", "law", "The square root belongs to $y$ too.")], (-3, Q(1, 2), Q(1, 2))),
                         ("\\frac{x^2}{ey^4}", "2a - 1 - 4b", "2\\ln x - \\ln e - 4\\ln y", [("2a - 1 + 4b", "sign", "$y^4$ is in the denominator, so its logarithm is subtracted."), ("2a - 4b", "arith", "$\\ln e = 1$ must be subtracted too."), ("a^2 - 1 - b^4", "product-sum", "The exponents come out as factors.")], (-1, 2, -4))])
def _(e, v, y, w, k):
    return T(f"Let $\\ln x = a$ and $\\ln y = b$, where $x, y > 0$. Express $\\ln\\left({e}\\right)$ in terms of $a$ and $b$.", v, w, f"$\\ln\\left({e}\\right) = {y} = {v}$.", "Split the logarithm into a sum and a difference. What is $\\ln e$?",
             [f"Abs(N(log({ {2: 'exp(2)*2**3/sqrt(5)', -3: 'sqrt(2*5)/exp(3)', -1: '2**2/(E*5**4)'}[k[0]]}) - ({k[0]} + {S(k[1])}*log(2) + ({S(k[2])})*log(5)))) < Rational(1,10**9)"])


@L_.kind("multi-step", 2, [(3, 8, 4, 9, [("72", "stops-early", "The numbers inside were multiplied. There is no law for a product of two logarithms."), ("\\frac{1}{3}", "swap", "Both fractions in the change of base are upside down."), ("6", "arith", "$\\ln 4 = 2\\ln 2$ is in the denominator.")], "\\frac{3\\ln 2}{\\ln 3} \\cdot \\frac{2\\ln 3}{2\\ln 2}"),
                              (5, 8, 2, 25, [("5", "law", "The factors $3$ and $2$ are multiplied, not added."), ("200", "law", "The numbers inside were multiplied. There is no law for a product of two logarithms."), ("\\frac{1}{6}", "swap", "Both fractions in the change of base are upside down.")], "\\frac{3\\ln 2}{\\ln 5} \\cdot \\frac{2\\ln 5}{\\ln 2}"),
                              (8, 9, 3, 4, [("\\frac{3}{4}", "swap", "Both fractions in the change of base are upside down."), ("4", "arith", "$\\ln 8 = 3\\ln 2$ is in the denominator."), ("36", "law", "The numbers inside were multiplied. There is no law for a product of two logarithms.")], "\\frac{2\\ln 3}{3\\ln 2} \\cdot \\frac{2\\ln 2}{\\ln 3}")])
def _(a, x, b, y, w, t):
    v = sp.nsimplify(sp.simplify(sp.log(x) * sp.log(y) / sp.log(a) / sp.log(b)), rational=True)
    v = Q(round(float(v) * 3), 3)
    return T(f"Find the exact value of $\\log_{a} {x} \\cdot \\log_{b} {y}$.", rat(v), w,
             f"Change both logarithms to base $e$: ${t} = {rat(v)}$.", "Use the change of base formula with the same new base for both.", [f"Abs(N(log({x},{a})*log({y},{b}) - {S(v)})) < Rational(1,10**9)"])


@L_.kind("explain", 2, [("+", 6), ("-", 3), ("-", 5)])
def _(o, y):
    v = Q(y, y - 1) if o == "+" else Q(y * y, y - 1)
    w = [(y, "arith", "Test this number on both sides."), (Q(1, y - 1), "arith", f"After you collect the terms with $x$, the other side is ${y}$, not $1$."), (Q(y, y + 1), "sign", "Move $x$ to the other side with a minus sign.")] if o == "+" else \
        [(y * y, "stops-early", f"The factor ${y - 1}$ on the other side is still there."), (Q(y, y - 1), "arith", f"Multiply both terms on the left by ${y}$."), (Q(y * y, y + 1), "sign", "Move $x$ to the other side with a minus sign.")]
    mid = f"x + {y} = {y}x" if o == "+" else f"x - {y} = \\frac{{x}}{{{y}}}"
    fin = f"{y - 1}x = {y}" if o == "+" else f"{y - 1}x = {y * y}"
    return N(f"$\\ln(x {o} {y}) = \\ln x {o} \\ln {y}$ is not a law of logarithms, but it is true for one value of $x$. Find this value.", v, w,
             f"The right side is $\\ln {f'{y}x' if o == '+' else f'(x / {y})'}$, so ${mid}$. Then ${fin}$ and $x = {rat(v)}$.",
             "Write the right side as one logarithm. Then compare the numbers inside.", [f"Eq({S(v)} {o} {y}, {S(v)}{'*' if o == '+' else '/'}{y})", f"{S(v)} {o} {y} > 0"], f=fr)


@L_.kind("multi-step", 3, [("\\log_6 x + \\log_6(x + 5) = 2", "4", "x(x + 5) = 6^2 = 36$, so $x^2 + 5x - 36 = 0$ and $x = 4$ or $x = -9$. The number $-9$ makes the logarithms undefined, so $x = 4", [("x = -9", "domain"), ("x = 4,\\ x = -9", "domain", "One of these numbers makes the numbers inside the logarithms negative."), ("x = \\frac{31}{2}", "product-sum", "A sum of logarithms is the logarithm of a product, not of a sum.")], ["Eq(4*(4+5), 6**2)"]),
                             ("\\log_2(x + 2) + \\log_2(x - 4) = 4", "6", "(x + 2)(x - 4) = 2^4 = 16$, so $x^2 - 2x - 24 = 0$ and $x = 6$ or $x = -4$. The number $-4$ makes the logarithms undefined, so $x = 6", [("x = -4", "domain"), ("x = 6,\\ x = -4", "domain", "One of these numbers makes the numbers inside the logarithms negative."), ("x = 9", "product-sum", "A sum of logarithms is the logarithm of a product, not of a sum.")], ["Eq((6+2)*(6-4), 2**4)"]),
                             ("\\log_3(x + 7) - \\log_3(x - 1) = 1", "5", "\\frac{x + 7}{x - 1} = 3^1 = 3$, so $x + 7 = 3x - 3$ and $x = 5$. Both numbers inside the logarithms are then positive, so $x = 5", [("x = 4", "arith", "Multiply both terms of $x - 1$ by $3$."), ("x = -5", "sign"), ("x = 2", "sign", "The bracket is $x - 1$, not $x + 1$.")], ["Eq(Rational(5+7, 5-1), 3)"])])
def _(e, v, y, w, ch):
    return T(f"Solve ${e}$.", f"x = {v}", w, f"${y}$.", "Write the left side as one logarithm and change to the exponential form. Then check the numbers inside.", ch)


@L_.kind("figure", 3, [(2, 1, 2, ((0, 1), (2, 5)), "₂"), (3, 3, -1, ((0, 3), (3, 0)), "₃"), (2, 5, -2, ((0, 5), (2, 1)), "₂")])
def _(b, c, g, ps, sub):
    a, q = Q(b) ** c, Q(b) ** g
    gl = {1: "x", -1: "-x"}.get(g, f"{g}x")
    return E(f"The graph shows $\\log_{b} y$ plotted against $x$. It is a straight line, so $y = a \\cdot b^x$ for two constants $a$ and $b$. Find $a$ and $b$. Give your answer as a pair $(a,\\ b)$.", f"${pt(a, q)}$",
             [(f"${pt(c, g)}$", "stops-early", f"These are the intercept and the gradient. They are the logarithms $\\log_{b} a$ and $\\log_{b} b$."), (f"${pt(q, a)}$", "swap"), (f"${pt(a, g)}$", "stops-early", f"The gradient is $\\log_{b} b$, not $b$ itself.")],
             f"The line is $\\log_{b} y = {gl} + {c}$. So $y = {b}^{{{gl} + {c}}} = {b}^{c} \\cdot \\left({b}^{{{g}}}\\right)^x$, which gives $a = {rat(a)}$ and $b = {rat(q)}$.",
             f"Take $\\log_{b}$ of $a \\cdot b^x$. What do the intercept and the gradient mean?", [f"Eq({b}**({ps[0][1]}), {S(a)})", f"Eq({S(a)}*{S(q)}**{ps[1][0]}, Rational({b})**({ps[1][1]}))"],
             fig=plane(x=(0, 5), y=(0, 6), data=True, xStep=1, yStep=1, xLabel="x", yLabel=f"log{sub} y", lines=[(g, c)], points=list(ps)))


# ---------------------------------------------------------------- J
J = Part("J", 2, "Exponential equations", "Get one power alone, then compare exponents or take logarithms.",
         "Solve equations with the unknown in the exponent, exactly and with a calculator, also in models.",
         "Same base: compare the exponents. Different bases: take $\\ln$ of both sides, and the exponent becomes a factor.")


@J.kind("multi-step", 1, [("3^{x^2} = 27 \\cdot 9^x", 3, 2, 3, -1, 3), ("2^{x^2} = 16 \\cdot 8^x", 2, 3, 4, -1, 4), ("5^{x^2} = 5^8 \\cdot 25^x", 5, 2, 8, -2, 4)])
def _(e, b, p, q, r1, r2):
    t = lambda *v: ",\\ ".join(f"x = {x}" for x in v)
    return T(f"Solve ${e}$. Find both values of $x$.", t(r1, r2),
             [(t(-r2, -r1), "sign", "The signs of the solutions were changed when factorising."), (t(r2), "one-of-two"), (t(0, p * q), "law", "When powers with the same base are multiplied, the exponents are added, not multiplied.")],
             f"With base ${b}$ the right side is ${b}^{{{p}x + {q}}}$. So $x^2 = {p}x + {q}$, $x^2 - {p}x - {q} = 0$ and $(x - {r2})(x + {-r1}) = 0$. The solutions are $x = {r1}$ and $x = {r2}$.",
             f"Write the right side as one power of ${b}$.", [f"Eq({v}**2, {p}*({v})+{q})" for v in (f"({r1})", r2)])


@J.kind("direct", 2, [(5, 2, -3, 17, 2), (3, 3, 1, 82, 3), (2, 2, -1, 49, 5)])
def _(c, p, d, s, k):
    K = Q(s - d, c)
    assert K == k ** p
    return T(f"Solve ${c}e^{{{p}x}} {sg(d)} = {s}$. Give your answer in the form $x = \\ln k$, where $k$ is an integer.", f"x = \\ln {k}",
             [(f"x = \\ln {K}", "stops-early", f"That is ${p}x$. Divide by ${p}$, and put the factor inside as a power."), (f"x = {k}", "no-log"), (f"x = \\ln \\frac{{{K}}}{{{p}}}" if K % p else f"x = \\ln {K / p}", "law", f"The logarithm is divided by ${p}$, not the number inside it."), (f"x = \\ln {K ** p}", "law", f"Here ${p}x$ equals the logarithm, so it is divided by ${p}$, not multiplied.")],
             f"$e^{{{p}x}} = {K}$, so ${p}x = \\ln {K}$ and $x = \\frac{{1}}{{{p}}}\\ln {K} = \\ln {K}^{{{F(1, p)}}} = \\ln {k}$.",
             f"Get $e^{{{p}x}}$ alone first.", [f"Eq(simplify({c}*exp({p}*log({k})) + ({d})), {s})"])


@J.kind("direct", 3, [("3^{x + 1} = 5^{x - 1}", 15, (5, 3), "(x + 1)\\ln 3 = (x - 1)\\ln 5", "x(\\ln 5 - \\ln 3) = \\ln 3 + \\ln 5", "3**(X+1)-5**(X-1)"),
                       ("2^{x + 3} = 7^x", 8, (7, 2), "(x + 3)\\ln 2 = x\\ln 7", "x(\\ln 7 - \\ln 2) = 3\\ln 2", "2**(X+3)-7**X"),
                       ("4^x = 6^{x - 2}", 36, (3, 2), "x\\ln 4 = (x - 2)\\ln 6", "x(\\ln 6 - \\ln 4) = 2\\ln 6", "4**X-6**(X-2)")])
def _(e, a, b, y1, y2, ch):
    B_ = F(*b)
    d = {15: 2, 8: 5, 36: 2}[a]
    g = lambda u, v: f"x = \\frac{{\\ln {u}}}{{\\ln {v}}}"
    return T(f"Solve ${e}$. Give your answer in the form $x = \\frac{{\\ln a}}{{\\ln b}}$, where $a$ and $b$ are rational numbers.", g(a, B_),
             [(g(B_, a), "swap", "The fraction is upside down."), (g(a, d), "law", "A difference of logarithms is the logarithm of a quotient, not of a difference."), (f"x = -\\frac{{\\ln {a}}}{{\\ln {B_}}}", "sign")],
             f"Take $\\ln$ of both sides: ${y1}$. Collect the terms with $x$: ${y2}$. So ${g(a, B_)}$.",
             "Take $\\ln$ of both sides and collect all terms with $x$ on one side.", [f"Abs(N(({ch.replace('X', f'(log({a})/log(Rational({b[0]},{b[1]})))')}))) < Rational(1,10**6)"])


@J.kind("figure", 2, [(80, 3, 40, 12, (0, 8), (0, 90), "decreases"), (10, 4, 20, 70, (0, 8), (0, 50), "grows"), (60, 2, 20, 5, (0, 6), (0, 70), "decreases")])
def _(a, h, b, c, xr, yr, w):
    q = Q(b, a)
    v = h * math.log(c / a) / math.log(b / a)
    t = s3(v)
    lin_ = Q((c - a) * h, b - a)
    bq = rat(q) if q.q == 1 else f"\\left({rat(q)}\\right)"
    return T(f"The graph shows the mass $m$ grams of a substance after $t$ hours. The mass {w} exponentially, and two points of the graph are marked. Find the time at which the mass is ${c}$ grams, in hours, correct to 3 significant figures.", t,
             [(s3(lin_), "linear", "The graph is not a straight line."), (s3(v / h), "arith", f"The factor ${rat(q)}$ belongs to ${h}$ hours, not to one hour."), (s3(h * h / v), "swap", "The fraction with the logarithms is upside down.")],
             f"The mass is multiplied by ${rat(q)}$ every ${h}$ hours, so $m = {a} \\cdot {bq}^{{t/{h}}}$. From ${bq}^{{t/{h}}} = {rat(Q(c, a))}$ we get $t = {h} \\cdot \\frac{{\\ln {par(Q(c, a)) if Q(c, a).q == 1 else '(' + f'{c}/{a}' + ')'}}}{{\\ln {par(q) if q.q == 1 else '(' + f'{q.p}/{q.q}' + ')'}}} \\approx {t}$.",
             f"By what factor does the mass change in the first ${h}$ hours?", [near(f"{h}*log(Rational({c},{a}))/log(Rational({b},{a}))", t)],
             fig=plane(x=xr, y=yr, data=True, xStep=1, yStep=10, xLabel="t (hours)", yLabel="m (grams)", paths=curve(lambda x: a * (b / a) ** (x / h), xr, yr), points=[(0, a), (h, b)]))


@J.kind("modelling", 3, [(20, 64, 10, Q(1, 2), 3, "A cup of tea cools"), (18, 81, 6, Q(1, 3), 3, "A hot metal bar cools"), (24, -16, 5, Q(1, 4), 2, "A cold drink becomes warmer")])
def _(r, a, h, q, k, s):
    f = lambda i: r + a * q ** i
    o = "+" if a > 0 else "-"
    v = f(k)
    return N(f"{s}. Its temperature after $t$ minutes is $T = {r} {o} {abs(a)}e^{{-kt}}$ degrees Celsius, where $k$ is a constant. When $t = {h}$, $T = {n(f(1))}$. Without finding $k$, find the temperature when $t = {k * h}$.", v,
             [(r + a + k * (f(1) - r - a), "linear", "The temperature does not change by the same amount in equal times."), (v - r, "stops-early", f"The number ${r}$ still belongs to the formula.") if a > 0 else (abs(a) * q ** k, "stops-early", f"The number ${r}$ still belongs to the formula."), (r + a * q / k, "law", f"$e^{{-{k * h}k}}$ is the power ${k}$ of $e^{{-{h}k}}$. The exponent does not divide it."), (f(k + 1), "arith", "One factor too many.")],
             f"${r} {o} {abs(a)}e^{{-{h}k}} = {n(f(1))}$ gives $e^{{-{h}k}} = {rat(q)}$. Then $e^{{-{k * h}k}} = \\left({rat(q)}\\right)^{k} = {rat(q ** k)}$, so $T = {r} {o} {abs(a)} \\cdot {rat(q ** k)} = {n(v)}$.",
             f"Find $e^{{-{h}k}}$. How is $e^{{-{k * h}k}}$ related to it?", [f"Eq({r} + ({a})*({S(f(1))}-{r})**{k}/Rational({a})**{k}, {S(v)})"])


@J.kind("multi-step", 3, [(10, 3, 5, 2), (12, 4, 6, 2), (21, 4, 7, 3)])
def _(c, b, r, s):
    return T(f"Solve $e^x - {c}e^{{-x}} = {b}$. Give the exact value of $x$.", f"x = \\ln {r}",
             [(f"x = {r}", "no-log", f"That is $e^x$, not $x$."), (f"x = \\ln {s}", "sign", f"The other factor gives $e^x = -{s}$, and a power of $e$ is never negative."), (f"x = \\ln {r},\\ x = \\ln {s}", "sign", f"The second value comes from $e^x = -{s}$, which is not possible.")],
             f"Multiply by $e^x$: $(e^x)^2 - {b}e^x - {c} = 0$, so $(e^x - {r})(e^x + {s}) = 0$. As $e^x > 0$, $e^x = {r}$ and $x = \\ln {r}$.",
             "Multiply both sides by $e^x$. What kind of equation is it for $e^x$?", [f"Eq(simplify(exp(log({r})) - {c}*exp(-log({r}))), {b})"])


# ---------------------------------------------------------------- K
K = Part("K", 2, "Infinite geometric series", "Check that the ratio is between $-1$ and $1$ before you use the formula.",
         "Decide when an infinite geometric series converges, find its sum and work back from it.",
         "$S_\\infty = \\frac{u_1}{1 - r}$ for $|r| < 1$.")


@K.kind("direct", 1, [(18, Q(-2, 3)), (25, Q(2, 5)), (-16, Q(-3, 4))])
def _(a, r):
    v = a / (1 - r)
    t = f"{a}" + "".join(f" {'-' if a * r ** i < 0 else '+'} {n(abs(a * r ** i))}" for i in (1, 2)) + (" - " if a * r ** 3 < 0 else " + ") + "\\cdots"
    return N(f"Find the exact sum of the infinite geometric series ${t}$", v,
             [(a / (1 + r), "r-sign" if r < 0 else "sign", *(() if r < 0 else ("The denominator is $1 - r$, not $1 + r$.",))), (a * (1 - r), "arith", "Divide by $1 - r$. Do not multiply."), (a + a * r + a * r * r, "stops-early", "That is the sum of the first three terms only."), (a / r, "arith", "The first term was divided by $r$, not by $1 - r$.")],
             f"$r = {rat(r)}$ and $|r| < 1$, so the series converges. $S_\\infty = \\frac{{{a}}}{{1 - {lb(r)}}} = {rat(v)}$.",
             "Find the common ratio, with its sign.", [f"Eq(Sum({a}*({S(r)})**k, (k, 0, oo)).doit(), {S(v)})"], f=fr)


@K.kind("multi-step", 2, [("0", "2", "36"), ("0", "58", "3"), ("1", "3", "18")])
def _(w, a, b):
    i, j = len(a), len(b)
    v = Q(int(w + a), 10 ** i) + Q(int(b), 10 ** i * (10 ** j - 1))
    txt = f"{w}.{a}{b * 3}"
    first = Q(int(b), 10 ** (i + j))
    return N(f"In the decimal ${txt}\\ldots$ the {'digits' if j > 1 else 'digit'} ${b}$ {'are' if j > 1 else 'is'} repeated for ever. Write the number as a fraction in its simplest form.", v,
             [(Q(int(w + a + b), 10 ** (i + j)), "stops-early", "The digits do not end here. They go on for ever."), (Q(int(w), 1) + Q(int(a + b), 10 ** (i + j) - 1), "arith", "This repeats all the digits after the point. Only a part of them is repeated."), (Q(int(w + a), 10 ** i) + Q(int(b), 10 ** j - 1), "arith", "The repeated part starts one or more places later, so it is smaller.")],
             f"${txt}\\ldots = {w}.{a} + {dec(first)} + \\cdots$. The second part is a geometric series with $u_1 = {dec(first)}$ and $r = {dec(Q(1, 10 ** j))}$, so its sum is $\\frac{{{dec(first)}}}{{{dec(1 - Q(1, 10 ** j))}}} = {rat(first / (1 - Q(1, 10 ** j)))}$. The number is ${rat(Q(int(w + a), 10 ** i))} + {rat(first / (1 - Q(1, 10 ** j)))} = {rat(v)}$.",
             "Separate the part that is not repeated. The rest is a geometric series.", [f"Eq({S(Q(int(w + a), 10 ** i))} + Sum({S(first)}*Rational(1,{10 ** j})**k, (k, 0, oo)).doit(), {S(v)})"], f=fr)


@K.kind("explain", 3, [("1 + \\ln x + (\\ln x)^2 + (\\ln x)^3 + \\cdots", "\\frac{1}{e} < x < e", "-1 < \\ln x < 1", [("-1 < x < 1", "stops-early", "This is the condition for the ratio $\\ln x$, not for $x$."), ("0 < x < e", "arith", "The ratio must also be greater than $-1$."), ("\\frac{1}{e} \\le x \\le e", "ends", "At the end values the ratio is $-1$ or $1$, and the series does not converge.")], ["Eq(log(E), 1)", "Eq(log(1/E), -1)"]),
                        ("1 + \\log_2 x + (\\log_2 x)^2 + (\\log_2 x)^3 + \\cdots", "\\frac{1}{2} < x < 2", "-1 < \\log_2 x < 1", [("-1 < x < 1", "stops-early", "This is the condition for the ratio $\\log_2 x$, not for $x$."), ("0 < x < 2", "arith", "The ratio must also be greater than $-1$."), ("\\frac{1}{2} \\le x \\le 2", "ends", "At the end values the ratio is $-1$ or $1$, and the series does not converge.")], ["Eq(2**1, 2)", "Eq(Rational(2)**(-1), Rational(1,2))"]),
                        ("2^x + 4^x + 8^x + 16^x + \\cdots", "x < 0", "0 < 2^x < 1", [("x < 1", "stops-early", "The condition is $2^x < 1$, not $x < 1$."), ("-1 < x < 1", "stops-early", "This is the condition for the ratio $2^x$, not for $x$."), ("x \\le 0", "ends", "At $x = 0$ every term is $1$, and the series does not converge.")], ["Eq(solveset(2**x < 1, x, S.Reals), Interval.open(-oo, 0))"])])
def _(e, v, y, w, ch):
    r = "2^x" if e.startswith("2") else "\\log_2 x" if "log" in e else "\\ln x"
    return T(f"Find all values of $x$ for which the series ${e}$ converges.", v, w, f"The common ratio is ${r}$. The series converges when ${y}$, which means ${v}$.", "Find the common ratio. Between which numbers must it be?", ch)


@K.kind("reverse", 2, [(27, 6), (25, 4), (16, 3)])
def _(s, u):
    d = sp.sqrt(1 - Q(4 * u, s))
    a, b = (1 - d) / 2, (1 + d) / 2
    t = lambda *v: ",\\ ".join(f"r = {rat(x)}" for x in v)
    return T(f"An infinite geometric series has the sum ${s}$, and its second term is ${u}$. Find both possible values of the common ratio $r$.", t(a, b),
             [(t(a), "one-of-two"), (t(Q(u, s), 1 - Q(u, s)), "arith", "The second term is $u_1r$. The first term is not known, so it must be eliminated."), (t(-b, -a), "sign")],
             f"$u_1r = {u}$ and $u_1 = {s}(1 - r)$, so ${s}r(1 - r) = {u}$, or ${s}r^2 - {s}r + {u} = 0$. The solutions are $r = {rat(a)}$ and $r = {rat(b)}$. Both are between $-1$ and $1$.",
             "Write $u_1$ in terms of $r$ from the sum, and put it into the condition for the second term.", [f"Eq({s}*(1-{S(x)})*{S(x)}, {u})" for x in (a, b)])


@K.kind("figure", 3, [(8, Q(1, 2), "half", 1), (9, Q(1, 3), "one third", 1), (16, Q(3, 4), "three quarters", 2)])
def _(a, r, w, step):
    x, y = Q(a) / (1 + r * r), a * r / (1 + r * r)
    P, p, dirs, L = [(0.0, 0.0)], [0.0, 0.0], [(1, 0), (0, 1), (-1, 0), (0, -1)], float(a)
    for i in range(14):
        p = [p[0] + dirs[i % 4][0] * L, p[1] + dirs[i % 4][1] * L]
        L *= float(r)
        P.append((round(p[0], 4), round(p[1], 4)))
    q = lambda u, v: f"({n(u)},\\ {n(v)})"
    top = int(a * r) + 1 if step == 1 else 14
    mv = [a * r ** i for i in range(4)]
    return T(f"A point starts at $(0,\\ 0)$ and moves ${a}$ units to the right, then ${n(a * r)}$ up, then ${n(mv[2])}$ to the left, then down, and so on. Each move is {w} as long as the move before. The path is shown. The point comes closer and closer to one point. Find the coordinates of this point.", q(x, y),
             [(q(a / (1 - r * r), a * r / (1 - r * r)), "sign", "Moves to the left and down must be subtracted, so the ratio is negative."), (q(y, x), "swap"), (q(a - mv[2], mv[1] - mv[3]), "stops-early", "That is the position after four moves only.")],
             f"The horizontal moves are ${a} - {n(mv[2])} + \\cdots$, a geometric series with ratio ${rat(-r * r)}$. Their sum is $\\frac{{{a}}}{{1 + {rat(r * r)}}} = {n(x)}$. The vertical moves have the same ratio and the first move ${n(mv[1])}$, so their sum is $\\frac{{{n(mv[1])}}}{{1 + {rat(r * r)}}} = {n(y)}$.",
             "Look at the horizontal moves alone. They form a geometric series.", [f"Eq(Sum({a}*({S(-r * r)})**k, (k, 0, oo)).doit(), {S(x)})", f"Eq(Sum({S(mv[1])}*({S(-r * r)})**k, (k, 0, oo)).doit(), {S(y)})"],
             fig=plane(x=(0, a), y=(0, top), xStep=step, yStep=step, paths=[P], data=True))


@K.kind("compare", 3, [(8, "0.6", "0.01"), (30, "0.8", "0.1"), (5, "0.9", "0.05")])
def _(a, r, e):
    r_, e_ = Q(r), Q(e)
    s = a / (1 - r_)
    k = least(lambda i: s * r_ ** i < e_)
    return N(f"A geometric series has first term ${a}$ and common ratio ${r}$. Find the least value of $n$ for which $S_\\infty - S_n < {e}$.", k,
             [(k - 1, "one-off"), (least(lambda i: r_ ** i < e_), "arith", f"The difference is not $r^n$ alone. It is $S_\\infty \\cdot r^n$."), (least(lambda i: a * r_ ** (i - 1) < e_), "arith", "This makes one term small. All the terms after $u_n$ together must be small."), (k + 1, "one-off", "This works, but a smaller $n$ already works.")],
             f"$S_\\infty = \\frac{{{a}}}{{1 - {r}}} = {n(s)}$ and $S_n = {n(s)}(1 - {r}^n)$, so the difference is ${n(s)} \\cdot {r}^n$. ${n(s)} \\cdot {r}^n < {e}$ gives $n > \\frac{{\\ln {dec(e_ / s) if (e_ / s).q in (2000, 1000) else '(' + rat(e_ / s) + ')'}}}{{\\ln {r}}} \\approx {math.log(float(e_ / s)) / math.log(float(r_)):.2f}$, so $n = {k}$.",
             "Subtract the formula for $S_n$ from $S_\\infty$. What is left?", [f"{S(s)}*{S(r_)}**{k} < {S(e_)}", f"{S(s)}*{S(r_)}**{k - 1} >= {S(e_)}"])


# ---------------------------------------------------------------- L
P_ = Part("L", 2, "Pascal's triangle and binomial expansions", "Write the coefficients first, then the powers of both terms.",
          "Expand powers of a sum, use the structure of Pascal's triangle and of the binomial coefficients.",
          "$(a + b)^n = a^n + \\binom{n}{1}a^{n-1}b + \\cdots + b^n$, and each number in Pascal's triangle is the sum of the two above it.")


@P_.kind("figure", 1, [("28", "p", "70", "84", "q", 56, 126), ("45", "p", "210", "165", "q", 120, 330), ("35", "p", "21", "q", "56", 35, 70)])
def _(a, b, c, d, e, p, q):
    x = lambda s: f"${s}$"
    o = [int(v) for v in (a, c)]
    known = int(d if d != "q" else e)
    side, other = (o[0], o[1]) if e == "q" else (o[1], o[0])
    return N(f"The table shows parts of two neighbouring rows of Pascal's triangle. Find the value of $q$.{table([x(a), '', x(b), '', x(c)], [['', x(d), '', x(e), '']])}", q,
             [(p, "stops-early", "That is $p$."), (known + other, "arith", "Add the two numbers above $q$, not a number of the same row."), (sum(o), "arith", "The number $p$ is directly above $q$ too."), (p + side if p + side != q else p * 3, "arith", "Check which two numbers are above $q$.")],
             f"Each number is the sum of the two above it. ${side} + p = {known}$ gives $p = {p}$. Then $q = {p} + {other} = {q}$.",
             "Find $p$ first. Each number is the sum of the two numbers above it.", [f"Eq({known}-{side}+{other}, {q})"])


@P_.kind("direct", 1, [("(2x - 1)^4", "16x^4 - 32x^3 + 24x^2 - 8x + 1", "(2x)^4 - 4(2x)^3 + 6(2x)^2 - 4(2x) + 1", [("16x^4 + 32x^3 + 24x^2 + 8x + 1", "sign", "The odd powers of $-1$ are negative."), ("2x^4 - 8x^3 + 12x^2 - 8x + 1", "inside"), ("16x^4 + 1", "binomial", "The middle terms are missing.")], "(2*x-1)**4 - (16*x**4-32*x**3+24*x**2-8*x+1)"),
                        ("(x^2 + 2)^3", "x^6 + 6x^4 + 12x^2 + 8", "(x^2)^3 + 3(x^2)^2 \\cdot 2 + 3x^2 \\cdot 2^2 + 2^3", [("x^5 + 6x^4 + 12x^2 + 8", "law", "$(x^2)^3 = x^6$, because the exponents are multiplied."), ("x^6 + 2x^4 + 4x^2 + 8", "binomial", "The binomial coefficients $1, 3, 3, 1$ are missing."), ("x^6 + 8", "binomial", "The middle terms are missing.")], "(x**2+2)**3 - (x**6+6*x**4+12*x**2+8)"),
                        ("\\left(x - \\frac{1}{x}\\right)^4", "x^4 - 4x^2 + 6 - \\frac{4}{x^2} + \\frac{1}{x^4}", "x^4 - 4x^3 \\cdot \\frac{1}{x} + 6x^2 \\cdot \\frac{1}{x^2} - 4x \\cdot \\frac{1}{x^3} + \\frac{1}{x^4}", [("x^4 + 4x^2 + 6 + \\frac{4}{x^2} + \\frac{1}{x^4}", "sign", "The odd powers of $-\\frac{1}{x}$ are negative."), ("x^4 - 4x^3 + 6x^2 - 4x + 1", "arith", "The second term is $\\frac{1}{x}$, not $1$."), ("x^4 - \\frac{1}{x^4}", "binomial", "The middle terms are missing.")], "(x-1/x)**4 - (x**4-4*x**2+6-4/x**2+1/x**4)")])
def _(e, v, y, w, ch):
    return T(f"Expand ${e}$ and simplify each term.", v, w, f"${y} = {v}$.", "Write the row of Pascal's triangle and the powers of both terms.", [f"Eq(expand({ch}), 0)"])


@P_.kind("explain", 2, [(4, 9), (3, 8), (5, 7)])
def _(a, b):
    k = a + b
    bi = lambda x, y: f"\\binom{{{x}}}{{{y}}}"
    v = k * (k - 1) // 2
    return N(f"It is given that ${bi('n', a)} = {bi('n', b)}$. Find the value of ${bi('n', 2)}$.", v,
             [(k, "stops-early", "That is $n$."), (k * (k - 1), "arith", "The product must be divided by $2! = 2$."), ((k - 1) * (k - 2) // 2, "arith", f"Check $n$: the two lower numbers add up to $n$."), (k * k // 2, "arith", "The second factor is $n - 1$, not $n$.")],
             f"${bi('n', 'r')} = {bi('n', 'n - r')}$, so ${a} + {b} = n$ and $n = {k}$. Then ${bi(k, 2)} = \\frac{{{k} \\cdot {k - 1}}}{{2}} = {v}$.",
             "A row of Pascal's triangle is symmetric. What does this say about the two lower numbers?", [f"Eq(binomial({k},{a}), binomial({k},{b}))", f"Eq(binomial({k},2), {v})"])


@P_.kind("explain", 3, [("(3x - 1)^7", 3, -1, 7), ("(2x - 5)^4", 2, -5, 4), ("(1 - 4x)^5", -4, 1, 5)])
def _(e, p, q, k):
    v = (p + q) ** k
    return N(f"The expression ${e}$ is expanded and simplified. Find the sum of all the coefficients, including the constant term.", v,
             [((abs(p) + abs(q)) ** k, "sign", "Some of the coefficients are negative."), (2 ** k, "arith", "That is the sum of the binomial coefficients only."), (q ** k, "stops-early", "That is the constant term only."), (p ** k + q ** k, "binomial", "These are only the first and the last coefficient."), (-v, "sign")],
             f"For $x = 1$ every power of $x$ is $1$, so the value of the expansion is the sum of its coefficients. $({p} {sg(q)})^{k} = {par(p + q)}^{k} = {v}$." if p > 0 else f"For $x = 1$ every power of $x$ is $1$, so the value of the expansion is the sum of its coefficients. $(1 - 4)^{k} = (-3)^{k} = {v}$.",
             "What happens to the expansion when $x = 1$?", [f"Eq(expand(({p}*x+({q}))**{k}).subs(x, 1), {v})"])


@P_.kind("multi-step", 3, [("(2 + \\sqrt{3})^4", "2", 1, 3, 4), ("(1 + \\sqrt{2})^5", "1", 1, 2, 5), ("(\\sqrt{5} - 1)^4", "-1", 1, 5, 4)])
def _(e, a, s, d, k):
    a = int(a)
    z = sp.expand((a + sp.sqrt(d)) ** k)
    B_ = z.coeff(sp.sqrt(d))
    A_ = z - B_ * sp.sqrt(d)
    g = lambda u, v: f"{u} {'+' if v > 0 else '-'} {abs(v)}\\sqrt{{{d}}}"
    terms = [sp.binomial(k, i) * sp.Integer(a) ** (k - i) * sp.sqrt(d) ** i for i in range(k + 1)]
    ts = "".join((" + " if i and t > 0 else " - " if t < 0 else "") + sp.latex(abs(t)).replace(" \\sqrt", "\\sqrt") for i, t in enumerate(terms))
    r0 = sum(sp.Integer(a) ** (k - i) * sp.sqrt(d) ** i for i in range(k + 1))
    b0 = sp.expand(r0).coeff(sp.sqrt(d))
    return T(f"Write ${e}$ in the form $a + b\\sqrt{{{d}}}$, where $a$ and $b$ are integers.", g(A_, B_),
             [(g(A_, -B_), "sign"), (g(sp.expand(r0) - b0 * sp.sqrt(d), b0), "binomial", "The binomial coefficients are missing."), (g(A_ - terms[2] if terms[2].is_rational else A_ + 1, B_), "arith", "One of the terms without a root is missing.")],
             f"The binomial theorem gives ${ts} = {g(A_, B_)}$. The even powers of $\\sqrt{{{d}}}$ are integers.",
             f"Expand with the row of Pascal's triangle and use $(\\sqrt{{{d}}})^2 = {d}$.", [f"Eq(expand(({a}+sqrt({d}))**{k} - ({A_}) - ({B_})*sqrt({d})), 0)"])


# ---------------------------------------------------------------- M
B2 = Part("M", 2, "Finding one term of an expansion", "Write the general term and find which $r$ gives the power you need.",
          "Find one coefficient or the constant term without the whole expansion, and work back to an unknown constant.",
          "General term of $(a + b)^n$: $\\binom{n}{r}a^{n-r}b^r$. Keep the coefficient and the sign inside the power.")
BI = lambda x, y: f"\\binom{{{x}}}{{{y}}}"


@B2.kind("find-the-mistake", 1, [("Rafael", "(2x - 5)^4", 2, -5, 4, 3), ("Sofia", "(3x + 2)^5", 3, 2, 5, 2), ("Emre", "(4 - 3x)^4", -3, 4, 4, 3)])
def _(who, e, p, q, k, i):
    c = math.comb(k, i)
    v = c * p ** i * q ** (k - i)
    said = c * p * q ** (k - i)
    pw = lambda b, e_: f"{par(b)}^{e_}" if e_ > 1 else par(b)
    return N(f"{who} says that the coefficient of $x^{i}$ in ${e}$ is ${BI(k, i)} \\cdot {par(p)} \\cdot {pw(q, k - i)} = {said}$. This is wrong. Find the correct coefficient.", v,
             [(said, "inside"), (-v, "sign") if v < 0 else None, (p ** i * q ** (k - i), "binomial"), (c * p ** i, "arith", f"The factor ${pw(q, k - i)}$ is missing.")],
             f"The term is ${BI(k, i)}({p}x)^{i} \\cdot {pw(q, k - i)}$, so the coefficient is ${c} \\cdot {par(p ** i)} \\cdot {par(q ** (k - i))} = {v}$.",
             f"The whole term with $x$ is raised to the power ${i}$.", [f"Eq(expand(({p}*x+({q}))**{k}).coeff(x, {i}), {v})"])


@B2.kind("reverse", 2, [("(1 + ax)^6", 2, 60, 2, "15a^2 = 60$, so $a^2 = 4", [("4", "root", "That is $a^2$."), ("\\sqrt{60}", "binomial"), ("30", "root", "The coefficient of $x^2$ is $15a^2$, not $2a$.")], "expand((1+2*x)**6).coeff(x,2)"),
                         ("(a + x)^5", 3, 250, 5, "10a^2 = 250$, so $a^2 = 25", [("25", "root", "That is $a^2$."), ("\\sqrt{250}", "binomial"), ("\\sqrt[3]{25}", "arith", "$x$ has the exponent $3$, so $a$ has the exponent $2$.")], "expand((5+x)**5).coeff(x,3)"),
                         ("(2 - ax)^4", 3, -216, 3, "4 \\cdot 2 \\cdot (-a)^3 = -216$, so $a^3 = 27", [("27", "root", "That is $a^3$."), ("-3", "sign", "The minus sign is already in the bracket."), ("9", "root", "$a$ has the exponent $3$, so take the cube root.")], "expand((2-3*x)**4).coeff(x,3)")])
def _(e, i, c, a, y, w, ch):
    return T(f"In the expansion of ${e}$, where $a > 0$, the coefficient of $x^{i}$ is ${c}$. Find the value of $a$.", str(a), w, f"The coefficient of $x^{i}$ is ${y}$ and $a = {a}$.", f"Write the term with $x^{i}$ and keep $a$ inside its power.", [f"Eq({ch}, {c})"])


@B2.kind("reverse", 2, [("(1 + 3x)^n", 3, 7), ("(1 - 2x)^n", -2, 9), ("\\left(1 + \\frac{x}{2}\\right)^n", Q(1, 2), 8)])
def _(e, p, k):
    p = Q(p)
    t = k * (k - 1) // 2
    c = t * p * p
    return N(f"In the expansion of ${e}$, where $n$ is a positive integer, the coefficient of $x^2$ is ${n(c)}$. Find the value of $n$.", k,
             [(t, "stops-early", f"That is the value of ${BI('n', 2)}$."), (2 * t, "stops-early", "That is the value of $n(n - 1)$."), (k - 1, "sign", "This is the other factor, or the negative solution without its sign."), (k + 1, "arith", "Test this number: $n(n - 1)$ is too large.")],
             f"${BI('n', 2)} \\cdot {f'{chr(92)}left({rat(p)}{chr(92)}right)' if p.q > 1 else par(p)}^2 = {n(c)}$, so $\\frac{{n(n - 1)}}{{2}} = {t}$ and $n^2 - n - {2 * t} = 0$. The positive solution is $n = {k}$.",
             f"Use ${BI('n', 2)} = \\frac{{n(n - 1)}}{{2}}$.", [f"Eq(binomial({k},2)*({S(p)})**2, {S(c)})"])


@B2.kind("multi-step", 2, [("\\left(x^2 - \\frac{2}{x}\\right)^6", 1, 2, -2, 1, 6), ("\\left(3x + \\frac{1}{x^2}\\right)^6", 3, 1, 1, 2, 6), ("\\left(2x^3 - \\frac{1}{x}\\right)^8", 2, 3, -1, 1, 8)])
def _(e, c, a, d, b, k):
    r = Q(a * k, a + b)
    assert r.q == 1
    bi = math.comb(k, r)
    v = bi * c ** (k - r) * d ** r
    return N(f"Find the constant term in the expansion of ${e}$.", v,
             [(bi, "inside", "That is only the binomial coefficient."), (c ** (k - r) * d ** r if c ** (k - r) * d ** r != v else 0, "binomial"), (-v, "sign", f"${par(d)}^{r}$ is positive.") if d < 0 else None, (math.comb(k, r - 1) * c ** (k - r + 1) * d ** (r - 1), "arith", "In this term $x$ does not cancel."), (r, "stops-early", "That is the value of $r$.")],
             f"The general term contains $x^{{{f'{a}({k} - r)' if a > 1 else f'{k} - r'}}} \\cdot x^{{-{b if b > 1 else ''}r}} = x^{{{a * k} - {a + b}r}}$. The exponent is $0$ when $r = {r}$. The term is ${BI(k, r)} \\cdot {c}^{k - r} \\cdot {par(d)}^{r} = {v}$.",
             "For which $r$ do the powers of $x$ cancel?", [f"Eq(expand(({c}*x**{a}+({d})/x**{b})**{k}).coeff(x, 0), {v})"])


@B2.kind("multi-step", 3, [("(1 + 3x)(2 - x)^5", "1+3*x", "(2-x)**5", 2, "(1 + 3x)", 1, 3, 1, "(2 - x)^5"), ("(2 - x)(1 + 2x)^6", "2-x", "(1+2*x)**6", 3, "(2 - x)", 2, -1, 1, "(1 + 2x)^6"), ("(x^2 + 4)(1 - x)^8", "x**2+4", "(1-x)**8", 4, "(x^2 + 4)", 4, 1, 2, "(1 - x)^8")])
def _(e, f, g, i, ft, c0, c1, j, gt):
    x = sp.Symbol("x")
    G = sp.expand(sp.sympify(g))
    a, b = int(G.coeff(x, i)), int(G.coeff(x, i - j))
    v = c0 * a + c1 * b
    pw = lambda k: "x" if k == 1 else f"x^{k}"
    return N(f"Find the coefficient of $x^{i}$ in the expansion of ${e}$.", v,
             [(c0 * a, "arith", f"The term with ${pw(i - j)}$ also gives $x^{i}$ when it is multiplied by the term with ${pw(j)}$ in the first bracket."), (c1 * b, "arith", f"The constant in the first bracket also gives a term with $x^{i}$."), (c0 * a - c1 * b, "sign"), (a, "stops-early", f"That is the coefficient of $x^{i}$ in ${gt}$ alone.")],
             f"In ${gt}$ the coefficient of $x^{i}$ is ${a}$ and the coefficient of ${pw(i - j)}$ is ${b}$. Together ${c0} \\cdot {par(a)} + {par(c1)} \\cdot {par(b)} = {v}$.",
             f"Which two products give $x^{i}$?", [f"Eq(expand(({f})*({g})).coeff(x, {i}), {v})"])


# ---------------------------------------------------------------- N
EX = Part("N", 3, "Exam-style problems", "Two ideas meet in each problem. Decide which one opens it.",
          "Join sequences, logarithms, interest, infinite series and the binomial theorem in one problem.",
          "Turn each sentence into an equation. An exact form is kept until the last line.")


@EX.kind("multi-step", 2, [(2, 3, 1, 8), (5, 2, 1, 10), (3, 2, -1, 6)])
def _(a, d, s, k):
    c = k * (k - 1) // 2
    g = lambda u, v: f"{u}\\ln {a} {'+' if s > 0 else '-'} {v}\\ln {d}"
    dt = ("" if s > 0 else "-") + f"\\ln {d}"
    return T(f"An arithmetic sequence has first term $\\ln {a}$ and common difference ${dt}$. Find the sum of its first ${k}$ terms. Give your answer in the form $p\\ln {a} + q\\ln {d}$, where $p$ and $q$ are integers.", g(k, c),
             [(g(k, k * (k + 1) // 2), "steps", "The first term contains no common difference, and the last contains $n - 1$ of them."), (g(k, k - 1), "sum-as-term", "The common difference was counted only in the last term."), (g(k, 2 * c), "arith", "The factor $\\frac{1}{2}$ was left out."), (g(1, k - 1), "term-as-sum")],
             f"$S_{{{k}}} = \\frac{{{k}}}{{2}}\\left(2\\ln {a} + {k - 1} \\cdot ({dt})\\right) = {g(k, c)}$.".replace("(\\ln " + str(d) + ")", "\\ln " + str(d)),
             "Treat $\\ln$ of each number as an ordinary number in the formula for $S_n$.", [f"Abs(N(Sum(log({a}) + (r-1)*({s})*log({d}), (r, 1, {k})).doit() - {k}*log({a}) - ({s * c})*log({d}))) < Rational(1,10**9)"])


@EX.kind("reverse", 3, [(6, 2), (5, 3), (8, Q(-1, 2))])
def _(k, a):
    a = Q(a)
    c1, c2 = k * a, math.comb(k, 2) * a * a
    return E(f"The expansion of $(1 + ax)^n$, where $n$ is a positive integer, begins $1 {sg(c1)}x + {n(c2)}x^2$. Find $n$ and $a$. Give your answer as a pair $(n,\\ a)$.", f"${pt(k, a)}$",
             [(f"${pt(a, k)}$", "swap"), (f"${pt(k, -a)}$", "sign"), (f"${pt(k, a * a)}$", "root", "The second number is $a^2$, not $a$."), (f"${pt(k - 1, c1 / (k - 1))}$", "arith", "Test this pair in the coefficient of $x^2$.")],
             f"$na = {n(c1)}$ and $\\frac{{n(n - 1)}}{{2}}a^2 = {n(c2)}$. As $n^2a^2 = {n(c1 * c1)}$, dividing gives $\\frac{{n - 1}}{{2n}} = {rat(c2 / c1 ** 2)}$, so $n = {k}$ and $a = {rat(a)}$.",
             "Write the coefficients of $x$ and $x^2$ with $n$ and $a$. Square the first equation and compare.", [f"Eq({k}*{S(a)}, {S(c1)})", f"Eq(binomial({k},2)*{S(a)}**2, {S(c2)})"])


@EX.kind("modelling", 3, [("Hana", 1200, "4", 10), ("Marco", 2500, "3", 8), ("Yusuf", 600, "5.5", 15)])
def _(who, P, r, k):
    q = 1 + Q(r) / 100
    g = P * q * (q ** k - 1) / (q - 1)
    t = lambda v: big(round(float(v)))
    return T(f"{who} puts ${n(P)}$ dollars into an account at the start of every year. The account pays ${r}\\%$ interest per year, compounded yearly. Find the amount in the account at the end of year ${k}$, correct to the nearest dollar.", t(g),
             [(t(g / q), "arith", f"The last deposit also earns interest for one year."), (t(P * k * q ** k), "arith", "Only the first deposit earns interest for all the years."), (t(P * k), "arith", "That is the total of the deposits without interest."), (t(P * q ** k), "arith", "That is the value of the first deposit only.")],
             f"The deposit of year ${k}$ grows for one year, the one before it for two years, and so on. The amount is ${n(P)}({dec(q)}) + {n(P)}({dec(q)})^2 + \\cdots + {n(P)}({dec(q)})^{{{k}}} = \\frac{{{n(P)} \\cdot {dec(q)}({dec(q)}^{{{k}}} - 1)}}{{{dec(q - 1)}}} \\approx {t(g)}$ dollars.",
             "How many years does each deposit earn interest? The amounts form a geometric series.", [near(f"Sum({P}*{S(q)}**k, (k, 1, {k})).doit()", t(g))])


@EX.kind("multi-step", 3, [(9, 3, 27, Q(3, 2)), (7, 2, 49, Q(2)), (8, 4, 16, Q(4, 3))])
def _(a, q, v, s):
    ex = lambda i: f"a^{{{F(1, q ** i)}}}"
    return N(f"The product of infinitely many factors $a \\cdot {ex(1)} \\cdot {ex(2)} \\cdot {ex(3)} \\cdots$ comes closer and closer to ${v}$. Here $a > 0$, and each exponent is ${F(1, q)}$ of the exponent before. Find the value of $a$.", a,
             [(Q(v) / s, "law", "The sum of the exponents is a power of $a$, not a factor."), (v, "arith", "The factors after the first one are not $1$."), (Q(v, q), "arith", "Add all the exponents first."), (v ** 2, "arith", "Take the root, not the power.")],
             f"The exponents are added: $1 + {F(1, q)} + {F(1, q * q)} + \\cdots = \\frac{{1}}{{1 - {F(1, q)}}} = {rat(s)}$. So $a^{{{rat(s)}}} = {v}$ and $a = {v}^{{{rat(1 / s)}}} = {a}$.",
             "What happens to the exponents when the powers are multiplied?", [f"Eq({a}**(Sum(Rational(1,{q})**k, (k, 0, oo)).doit()), {v})"])


@EX.kind("figure", 3, [("positive integers", 1, 1, 20), ("positive even numbers", 2, 2, 15), ("positive odd numbers", 1, 2, 12)])
def _(name, a, d, k):
    it = lambda i: a + (i - 1) * d
    b = k * (k - 1) // 2
    first, last = it(b + 1), it(b + k)
    v = k * (first + last) // 2
    rows, i = [], 1
    for r in range(1, 5):
        rows.append([f"${r}$"] + [f"${it(i + j)}$" if j < r else "" for j in range(4)])
        i += r
    return N(f"The {name} are written in rows, with one number in row $1$, two numbers in row $2$, three in row $3$, and so on. The table shows the first four rows. Find the sum of the numbers in row ${k}$.{table(['Row', 'Numbers', '', '', ''], rows)}", v,
             [(first, "stops-early", "That is the first number in the row."), (last, "stops-early", "That is the last number in the row."), (k * (it(b) + it(b + k - 1)) // 2, "arith", "The row starts one number later."), (k * (first + last), "arith", "The factor $\\frac{1}{2}$ was left out.")],
             f"The rows before row ${k}$ hold $1 + 2 + \\cdots + {k - 1} = {b}$ numbers. So row ${k}$ starts with ${first}$. It has ${k}$ numbers with common difference ${d}$ and ends with ${last}$. The sum is $\\frac{{{k}}}{{2}}({first} + {last}) = {v}$.",
             f"How many numbers are written before row ${k}$?", [f"Eq(Sum({a}+(r-1)*{d}, (r, {k}*({k}-1)/2+1, {k}*({k}+1)/2)).doit(), {v})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Look for the structure before you calculate.",
         "Solve problems where a good idea from this topic replaces a long calculation.",
         "Try small cases, name the unknown ratio or exponent, and look for what cancels.")


@Z.kind("reverse", 4, [(12, 48), (15, 45), (4, 32)])
def _(s, t):
    c = Q(t, s * s)
    r = (1 - c) / (1 + c)
    u = s * (1 - r)
    assert u * u / (1 - r * r) == t
    return N(f"An infinite geometric series has the sum ${s}$. The squares of its terms form another infinite geometric series, with the sum ${t}$. Find the common ratio of the first series.", r,
             [(-r, "sign"), (r * r, "stops-early", "That is the common ratio of the series of squares."), (c, "stops-early", "That is the value of $\\frac{1 - r}{1 + r}$."), (u, "stops-early", "That is the first term.")],
             f"$u_1 = {s}(1 - r)$ and $\\frac{{u_1^2}}{{1 - r^2}} = {t}$. So $\\frac{{{s * s}(1 - r)^2}}{{(1 - r)(1 + r)}} = {t}$, which gives $\\frac{{1 - r}}{{1 + r}} = {rat(c)}$ and $r = {rat(r)}$.",
             "What are the first term and the ratio of the series of squares? Factorise $1 - r^2$.", [f"Eq(Sum(({S(u)}*({S(r)})**k)**2, (k, 0, oo)).doit(), {t})", f"Eq({S(u)}/(1-({S(r)})), {s})"], f=fr)


@Z.kind("multi-step", 4, [(3, 2, 16), (2, 5, 125), (4, 2, 32)])
def _(e, b, p):
    a = b ** e
    assert a * b == p
    s = e + Q(1, e)
    return N(f"The numbers $a$ and $b$ satisfy $a > b > 1$, $\\log_a b + \\log_b a = {rat(s)}$ and $ab = {p}$. Find the value of $a$.", a,
             [(b, "stops-early", "That is $b$."), (e, "stops-early", "That is $\\log_b a$, not $a$."), (Q(p, a) * a, "arith", "That is the product $ab$."), (Q(p, e), "law", f"$\\log_b a = {e}$ means $a = b^{e}$, not $a = {e}b$.")],
             f"With $t = \\log_b a$ we have $\\log_a b = \\frac{{1}}{{t}}$ and $t + \\frac{{1}}{{t}} = {rat(s)}$, so $t = {e}$ or $t = \\frac{{1}}{{{e}}}$. As $a > b$, $t = {e}$ and $a = b^{e}$. Then $b^{e + 1} = {p}$, $b = {b}$ and $a = {a}$.",
             "How are $\\log_a b$ and $\\log_b a$ related? Use one letter for $\\log_b a$.", [f"Eq({a}*{b}, {p})", f"Abs(N(log({b},{a}) + log({a},{b}) - {S(s)})) < Rational(1,10**9)", f"{a} > {b}"])


@Z.kind("multi-step", 4, [(2, 6), (3, 4), (5, 3)])
def _(b, k):
    v = b ** k - 1
    return N(f"Find the integer $n$ for which $\\sum_{{k=1}}^{{n}} \\log_{b}\\left(1 + \\frac{{1}}{{k}}\\right) = {k}$.", v,
             [(v + 1, "arith", "The product of the fractions is $n + 1$, not $n$."), (v - 1, "arith", "The product of the fractions is $n + 1$, not $n + 2$."), (b * k, "law", f"$\\log_{b}(n + 1) = {k}$ means $n + 1 = {b}^{k}$, not ${b} \\cdot {k}$."), (b * k - 1, "law", f"$\\log_{b}(n + 1) = {k}$ means $n + 1 = {b}^{k}$, not ${b} \\cdot {k}$.")],
             f"$1 + \\frac{{1}}{{k}} = \\frac{{k + 1}}{{k}}$, and a sum of logarithms is the logarithm of the product $\\frac{{2}}{{1}} \\cdot \\frac{{3}}{{2}} \\cdot \\frac{{4}}{{3}} \\cdots \\frac{{n + 1}}{{n}} = n + 1$. So $n + 1 = {b}^{k}$ and $n = {v}$.",
             "Write $1 + \\frac{1}{k}$ as one fraction and join the logarithms. What cancels?", [f"Eq(Product(1+1/k, (k, 1, {v})).doit(), {b}**{k})"])


@Z.kind("compare", 5, [(3, 2, 11), (2, 5, 9), (4, 3, 12)])
def _(p, q, k):
    c = [math.comb(k, i) * p ** (k - i) * q ** i for i in range(k + 1)]
    v = c.index(max(c))
    assert c.count(max(c)) == 1
    lim = Q(q * (k + 1), p + q)
    assert math.floor(lim) == v and lim.q > 1
    return N(f"The expansion of $({p} + {q}x)^{{{k}}}$ has ${k + 1}$ terms. The coefficient of $x^m$ is greater than every other coefficient. Find $m$.", v,
             [(v + 1, "arith", "Compare this coefficient with the one before it."), (v - 1, "arith", "The next coefficient is still larger."), (k - v, "swap", f"This is the exponent of ${p}$ in that term, not the exponent of $x$."), (k // 2, "binomial", "The largest binomial coefficient does not decide alone. The powers of the two numbers count too."), (k, "arith", "This is the last term. Its binomial coefficient is only $1$.")],
             f"The coefficient of $x^r$ divided by the one before it is $\\frac{{{k + 1} - r}}{{r}} \\cdot {F(q, p)}$. This is greater than $1$ when ${q}({k + 1} - r) > {p}r$, so $r < {rat(lim)}$. The coefficients grow up to $r = {v}$ and then become smaller, so $m = {v}$.",
             "Divide the coefficient of $x^r$ by the coefficient of $x^{r-1}$. When is the quotient greater than $1$?", [f"binomial({k},{v})*{p}**{k - v}*{q}**{v} > binomial({k},{v - 1})*{p}**{k - v + 1}*{q}**{v - 1}", f"binomial({k},{v})*{p}**{k - v}*{q}**{v} > binomial({k},{v + 1})*{p}**{k - v - 1}*{q}**{v + 1}"])


@Z.kind("explain", 5, [("n^3 - n", "odd integer $n$", 24, "$n^3 - n = (n - 1)n(n + 1)$. One of three consecutive integers is a multiple of $3$. As $n$ is odd, $n - 1$ and $n + 1$ are consecutive even numbers, so one of them is a multiple of $4$ and their product is a multiple of $8$. So $24$ always divides it. For $n = 3$ the value is exactly $24$.", [("6", "example", "This always divides the value, but use that $n$ is odd."), ("12", "example", "This always divides the value, but of two consecutive even numbers one is a multiple of $4$."), ("48", "example", "For $n = 3$ the value is $24$, which is not a multiple of $48$.")], ["Eq(gcd(3**3-3, 5**3-5), 24)", "Eq(Mod(7**3-7, 24), 0)", "Eq(Mod(9**3-9, 24), 0)"]),
                        ("n^2(n^2 - 1)", "integer $n$", 12, "$n^2(n^2 - 1) = n \\cdot (n - 1)n(n + 1)$. One of $n - 1$, $n$, $n + 1$ is a multiple of $3$. If $n$ is even, $n^2$ is a multiple of $4$. If $n$ is odd, $n - 1$ and $n + 1$ are both even. So $12$ always divides it. For $n = 2$ the value is exactly $12$.", [("6", "example", "This always divides the value, but there is always a second factor $2$."), ("4", "example", "This always divides the value, but there is always a factor $3$ too."), ("24", "example", "For $n = 2$ the value is $12$, which is not a multiple of $24$.")], ["Eq(gcd(2**2*3, 3**2*8), 12)", "Eq(Mod(4**2*15, 12), 0)", "Eq(Mod(5**2*24, 12), 0)", "Eq(Mod(6**2*35, 12), 0)"]),
                        ("n^5 - n", "integer $n$", 30, "$n^5 - n = (n - 1)n(n + 1)(n^2 + 1)$. Three consecutive integers contain a multiple of $2$ and a multiple of $3$. If none of them is a multiple of $5$, $n$ ends in $2$, $3$, $7$ or $8$, and then $n^2 + 1$ is a multiple of $5$. So $30$ always divides it. For $n = 2$ the value is exactly $30$.", [("6", "example", "This always divides the value, but look at the last digit of the value too."), ("10", "example", "This always divides the value, but there is always a factor $3$ too."), ("60", "example", "For $n = 2$ the value is $30$, which is not a multiple of $60$.")], ["Eq(gcd(2**5-2, 3**5-3), 30)", "Eq(Mod(4**5-4, 30), 0)", "Eq(Mod(7**5-7, 30), 0)", "Eq(Mod(8**5-8, 30), 0)"])])
def _(e, s, v, y, w, ch):
    return T(f"Find the largest integer that divides ${e}$ for every {s}.", str(v), w, y, "Factorise the expression. Test two or three values, then say why the result is always true.", ch)


PARTS = [A, B, C, D, G_, M_, X_, H, L_, J, K, P_, B2, EX, Z]
