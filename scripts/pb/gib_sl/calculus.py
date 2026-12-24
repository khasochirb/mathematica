# -*- coding: utf-8 -*-
"""IB Mathematics AA SL · Calculus (English only).

Skill: differentiate and integrate the functions of the course, and say what
f, f' and f'' tell about each other in a graph, a motion or a model.
What goes wrong: a limit confused with a value, the graph of f' read as the
graph of f, a power rewritten wrongly, the inner derivative forgotten, a
normal with the wrong gradient, the constant of integration dropped,
displacement given for distance, a signed integral given for an area.
Can do it: join two or three of these ideas in one problem, with exact values
or with a graphic display calculator, and work back to an unknown constant.
"""
import math

import sympy as sp

from bank_kit import WHY, E, F, Part, Q, S, curve, dec, lin, plane, pt, rat, sg, table

ENGLISH = True
UNIT, PREFIX = "calculus", "ibsl-ca"
TITLE = "Calculus"
BLURB = "Limits and the meaning of the derivative, all the rules of differentiation, tangents and normals, concavity, optimisation, motion, integration techniques, and areas, up to problems that join several of these ideas."
MASTERY = {
    "skill": "Differentiate and integrate polynomial, exponential, logarithmic and trigonometric functions, and use $f'$, $f''$ and the integral to describe graphs, motion and areas.",
    "mistakes": [
        "Reading the graph of $f'$ as if it were the graph of $f$.",
        "Leaving out the derivative of the inside function in the chain rule.",
        "Changing only the sign of the tangent's gradient to get the gradient of the normal.",
        "Leaving out the constant $C$, or not using the given point to find it.",
        "Calling every solution of $f''(x) = 0$ a point of inflexion.",
        "Giving the displacement when the total distance is wanted.",
        "Giving a signed integral as an area when part of the region is below the $x$-axis.",
    ],
    "canDo": "Work back from a tangent, an area, a graph of $f'$ or a condition on a motion to unknown constants, and give exact answers.",
}
WHY.update({
    "sign": "A sign was lost in the working.",
    "halfway": "That is a number from the middle of the working, not the answer to the question.",
    "wrong-graph": "The graph shown is the graph of the derivative. Look at where it is above or below the $x$-axis, not at whether it rises or falls.",
    "reversed": "The inequality points the wrong way. Test one value of $x$.",
    "double-root": "A squared factor does not change sign, so the function does not change direction there.",
    "swapped": "The two numbers are in the wrong order.",
    "constant-kept": "The derivative of a constant is $0$, so the constant must disappear.",
    "power-up": "The power must go down by $1$ when you differentiate, also when it is negative.",
    "not-divided": "After raising the power by $1$ you must also divide by the new power.",
    "differentiated": "That is the derivative. Here you must integrate.",
    "no-constant": "The constant of integration was left out. Use the given value to find it.",
    "inner": "The derivative of the inside function is missing.",
    "inner-divide": "When the inside is $ax + b$, the integral must be divided by $a$.",
    "derivative-product": "The derivative of a product is not the product of the derivatives. Use $u'v + uv'$.",
    "one-term": "Only one of the two terms of the rule was written.",
    "quotient-order": "The numerator of the quotient rule is $u'v - uv'$, in this order.",
    "quotient-parts": "The derivative of a quotient is not the quotient of the derivatives.",
    "not-squared": "The denominator of the quotient rule is $v^2$, not $v$.",
    "tangent-for-normal": "That belongs to the tangent. The normal is perpendicular to it.",
    "negate-only": "For the normal you must take the reciprocal and change the sign.",
    "x-for-value": "That is where it happens, not the value that is wanted.",
    "value-for-x": "That is the value of the function, not the number asked for.",
    "displacement": "That is the displacement. When the particle turns, the parts of the distance must be added as positive numbers.",
    "signed-area": "That is the value of the integral. The part below the $x$-axis counts as negative there, but an area is positive.",
    "one-part": "That is only one part of the answer.",
    "end-forgotten": "Compare the values at the end points of the interval with the value at the stationary point.",
    "root-lost": "The equation has another solution as well.",
    "straight-line": "That treats the graph as a straight line.",
    "arith": "There is a slip in the arithmetic. Check it again.",
})


# --- helpers ---------------------------------------------------------------
def M(v):
    return f"${rat(v)}$"


def D(v):
    return f"${dec(v)}$"


def pl(c, x="x"):
    """A polynomial from its coefficients, highest power first."""
    out, d = "", len(c) - 1
    for i, a in enumerate(c):
        a, p = Q(a), d - i
        if a == 0:
            continue
        v = "" if p == 0 else x if p == 1 else f"{x}^{p}"
        b = abs(a)
        t = rat(b) if not v else v if b == 1 else rat(b) + v
        out += ("-" if a < 0 else "") + t if not out else f" {'-' if a < 0 else '+'} {t}"
    return out or "0"


def ps(c, x="x"):
    d = len(c) - 1
    return "(" + "+".join(f"({S(a)})*{x}**{d - i}" for i, a in enumerate(c)) + ")"


def ev(c, v):
    r = Q(0)
    for a in c:
        r = r * Q(v) + Q(a)
    return r


def pr(a, b):
    return f"${pt(a, b)}$"


def xy(a, b):
    return f"$({a},\\ {b})$"


def two(a, b, x="x"):
    a, b = sorted((a, b))
    return f"${x} = {rat(a)},\\ {x} = {rat(b)}$"


def fx(h):
    """x - h"""
    return f"x {sg(-Q(h))}" if h else "x"


def same(a, b):
    """A check that two exact expressions agree."""
    return f"Eq(simplify({a} - ({b})), 0)"


def near(a, v, tol):
    return f"Abs(N({a}) - Rational('{v}')) < Rational('{tol}')"


def sf(v):
    """Three significant figures; the rounding must be safe."""
    v = float(v)
    k = 2 - math.floor(math.log10(abs(v)))
    w = v * 10 ** k
    assert abs(w - math.floor(w) - 0.5) > 0.03, ("rounding too close", v)
    return f"{round(v, k):.{max(k, 0)}f}"


def gr(paths, x=(-6, 6), y=(-6, 6), **kw):
    return plane(x=x, y=y, paths=[q for p in paths for q in p], **kw)


def between(f, g, a, b, n=60):
    """The region between two graphs over a <= x <= b, as one polygon."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    return [(round(t, 4), round(f(t), 4)) for t in xs] + [(round(t, 4), round(g(t), 4)) for t in reversed(xs)]


zero = lambda t: 0.0


# ---------------------------------------------------------------- A
A = Part("A", 1, "Limits and the meaning of the derivative", "Look at what the values approach, and read the derivative as a gradient or as a rate.",
         "Find simple limits and explain the derivative as the gradient of a tangent and as a rate of change.",
         "A limit is the number that $f(x)$ approaches. The gradient of a chord approaches the gradient of the tangent, which is $f'(a)$.")


@A.kind("figure", 1, [(4, "\\frac{\\sqrt{x} - 2}{x - 4}", "(sqrt(x)-2)/(x-4)", "0.25"), (0, "\\frac{\\sqrt{x + 1} - 1}{x}", "(sqrt(x+1)-1)/x", "0.5"), (1, "\\frac{x - 1}{x^5 - 1}", "(x-1)/(x**5-1)", "0.2")])
def _(a, f, s, L):
    xs = [Q(a) + d for d in (Q(-1, 10), Q(-1, 100), Q(1, 100), Q(1, 10))]
    e = sp.sympify(s)
    ys = [f"{float(e.subs('x', t)):.4f}" for t in xs]
    return E(f"Let $f(x) = {f}$ for $x \\ne {a}$. The table gives values of $f(x)$, correct to $4$ decimal places. Write down the limit of $f(x)$ as $x \\to {a}$, as a decimal." + table(["$x$", *map(D, xs)], [["$f(x)$", *(f"${y}$" for y in ys)]]),
             f"${L}$", [(f"${ys[1]}$", "halfway", "That is one value from the table. The values still change as $x$ comes nearer."), ("$0$", "arith", "The numerator approaches $0$, but so does the denominator. Read the table."), (f"${ys[3]}$", "halfway", "That is the last value in the table, not the number that the values approach."), (M(a), "x-for-value", "That is the number that $x$ approaches.")],
             f"Near $x = {a}$ the values from the left end with ${ys[1]}$ and the values from the right begin with ${ys[2]}$. From both sides they approach ${L}$.",
             "Compare the two middle columns.", [f"Eq(limit({s}, x, {a}), Rational('{L}'))"])


@A.kind("reverse", 1, [(3, 2, 1), (-2, 3, -4), (5, -1, 2)])
def _(p, m, c):
    num = [m, c - m * p, -c * p]
    v = m * p + c
    return E(f"The graph of $f(x) = {F(pl(num), fx(p))}$, $x \\ne {p}$, is a straight line with one point missing. Find the coordinates of the missing point.", pr(p, v),
             [(pr(p, 0), "arith", "At this $x$ the numerator is $0$, but the denominator is $0$ too. Simplify the fraction first."), (pr(-p, -m * p + c), "sign", f"The denominator is $0$ at $x = {p}$, not at $x = {-p}$."), (pr(v, p), "swapped", "The two coordinates are in the wrong order."), (pr(0, c), "halfway", "That is the $y$-intercept of the line.")],
             f"${pl(num)} = ({fx(p)})({lin(m, c)})$, so $f(x) = {lin(m, c)}$ for $x \\ne {p}$. As $x \\to {p}$ the values approach ${v}$. The missing point is ${pt(p, v)}$.",
             "Factorise the numerator and cancel.", [f"Eq(limit({ps(num)}/(x-({p})), x, {p}), {v})"])


@A.kind("modelling", 1, [("V", "The volume of water in a tank after $t$ minutes is $V(t)$ litres. Ten minutes after the start the tank is losing $3$ litres of water per minute", 10, -3), ("P", "A town has $P(t)$ people $t$ years after the year 2020. In the year 2026 the population is growing by $140$ people per year", 6, 140), ("T", "The temperature of an oven is $T(t)$ degrees Celsius $t$ minutes after it is switched off. After $5$ minutes it is falling by $8$ degrees per minute", 5, -8)])
def _(L, story, t, r):
    return E(f"{story}. Write down the value of ${L}'({t})$.", M(r),
             [(M(-r), "sign", "Is the quantity increasing or decreasing? This decides the sign of the rate."), (M(r * t), "arith", "The rate is already given for one unit of time. Do not multiply it by the time."), (M(t), "halfway", "That is the time. The value of the derivative is the rate of change at this time.")],
             f"${L}'({t})$ is the rate of change at $t = {t}$. It is ${r}$, " + ("negative because the quantity is decreasing." if r < 0 else "positive because the quantity is increasing."),
             "What does the derivative measure, and is it positive or negative here?", [f"Eq(({r}*(x-{t})+100).diff(x), {r})", f"{abs(r)} > 0"])


@A.kind("multi-step", 2, [(3, 4, 6, 2, 5), (1, 7, -2, 3, 3), (-2, 10, -5, 1, 2)])
def _(a, v, m, k, b):
    h = b - a
    r = v + h * (m + k * h)
    g = f"{m} {'+' if k > 0 else '-'} {'' if abs(k) == 1 else abs(k)}h"
    return E(f"The points $P$ and $Q$ lie on the curve $y = f(x)$. Their $x$-coordinates are ${a}$ and ${f'{a} + h'}$. For every $h \\ne 0$ the gradient of the line $PQ$ is ${g}$. Given that $f({a}) = {v}$, find $f({b})$.", M(r),
             [(M(v + h * m), "halfway", f"That uses the gradient of the tangent at $P$, ${m}$. For this $Q$ the line $PQ$ has another gradient."), (M(m + k * h), "halfway", "That is the gradient of $PQ$. Multiply it by the change in $x$ and add it to $f$ at $P$."), (M(v + m + k * h), "arith", f"The change in $x$ is ${h}$, not $1$."), (M(h * (m + k * h)), "one-part", f"That is the change in $y$. Add it to $f({a})$.")],
             f"At $x = {b}$, $h = {h}$, so the gradient of $PQ$ is ${m + k * h}$. The change in $y$ is ${h} \\cdot {'(' + str(m + k * h) + ')' if m + k * h < 0 else m + k * h} = {h * (m + k * h)}$, and $f({b}) = {v} {sg(h * (m + k * h))} = {r}$.",
             f"What is $h$ when $Q$ has $x$-coordinate ${b}$?", [f"Eq(({v}+({m})*(x-({a}))+({k})*(x-({a}))**2).subs(x, {b}), {r})"])


@A.kind("figure", 2, [("The height, in cm, of a plant after $t$ weeks", "cm", Q(-1, 2), 20), ("The height, in metres, of the water in a harbour $t$ hours after low tide", "metres", Q(-1, 4), 10), ("The depth, in cm, of the snow on a roof after $t$ days", "cm", Q(1, 2), 2)])
def _(what, u, k, c):
    f = lambda t: float(k) * (t - 6) ** 2 + c
    m = 2 * k * (2 - 6)
    av = (c - (36 * k + c)) / 6
    top = 20 if abs(k) == Q(1, 2) else 10
    st = top // 10
    y2 = 16 * k + c
    unit = {"cm": "cm", "metres": "metres"}[u]
    per = "week" if "week" in what else "hour" if "hour" in what else "day"
    return E(f"{what} is $f(t)$. The graph of $f$ and its tangent at $t = 2$ are shown. Find the rate of change at $t = 2$ minus the average rate of change from $t = 0$ to $t = 6$, in {unit} per {per}.", M(m - av),
             [(M(m), "one-part", "That is the rate at $t = 2$. The average rate must still be subtracted."), (M(av), "one-part", "That is the average rate from $t = 0$ to $t = 6$."), (M(m + av), "arith", "The two rates were added."), (M(av - m), "swapped", "The subtraction is in the wrong order.")],
             f"The tangent passes through $(2,\\ {rat(y2)})$ with gradient ${rat(m)}$. The average rate is $\\frac{{{rat(c)} - {rat(36 * k + c)}}}{{6}} = {rat(av)}$. The difference is ${rat(m)} - {'(' + rat(av) + ')' if av < 0 else rat(av)} = {rat(m - av)}$.",
             "One rate is the gradient of the tangent. The other is the gradient of a chord.", [f"Eq((({S(k)})*(x-6)**2).diff(x).subs(x, 2) - (0-36*({S(k)}))/6, {S(m - av)})"],
             fig=plane(x=(0, 6), y=(0, top), data=True, xStep=1, yStep=st, xLabel="t", yLabel=u, paths=curve(f, (0, 6), (0, top)), points=[(0, f(0)), (2, float(y2)), (6, float(c))], lines=[(m, y2 - 2 * m, None, True)]))


@A.kind("reverse", 3, [(3, -4), (-2, 5), (4, 1)])
def _(p, q):
    k, c = -(p + q), p * q
    v = p - q
    return E(f"Let $f(x) = \\frac{{x^2 + kx {sg(c)}}}{{{fx(p)}}}$ for $x \\ne {p}$, where $k$ is a constant. The limit of $f(x)$ as $x \\to {p}$ exists. Find this limit.", M(v),
             [(M(k), "halfway", "That is the value of $k$. Now simplify the fraction and find the limit."), (M(q), "halfway", "That is the other zero of the numerator."), (M(p + q), "sign", f"When the numerator is ${fx(p)}$ times $({fx(q)})$, put $x = {p}$ in the second factor."), (M(0), "arith", "The numerator approaches $0$, but so does the denominator.")],
             f"The numerator must be $0$ at $x = {p}$: ${p * p} {'+' if p > 0 else '-'} {abs(p)}k {sg(c)} = 0$, so $k = {k}$. Then $f(x) = \\frac{{({fx(p)})({fx(q)})}}{{{fx(p)}}} = {fx(q)}$, and the limit is ${v}$.",
             f"The denominator approaches $0$. What must the numerator be at $x = {p}$?", [f"Eq(limit((x**2+({k})*x+({c}))/(x-({p})), x, {p}), {v})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "The sign of the derivative", "First decide whether you are looking at $f$ or at $f'$.",
         "Use the sign of $f'$ to say where $f$ is increasing or decreasing, from a formula or from a graph.",
         "Where $f'(x) > 0$ the function increases, where $f'(x) < 0$ it decreases. It turns only where $f'$ changes sign.")


@B.kind("figure", 1, [(-2, 4, Q(1, 2)), (-3, 1, Q(-1)), (1, 5, Q(1))])
def _(p, q, a):
    f = lambda x: float(a) * (x - p) * (x - q)
    h = Q(p + q, 2)
    w = "decreasing" if a > 0 else "increasing"
    side = "below" if a > 0 else "above"
    return E(f"The diagram shows the graph of $y = f'(x)$, the derivative of $f$. Write down the interval on which $f$ is {w}. Give your answer in the form $p < x < q$.", f"${p} < x < {q}$",
             [(f"$x < {rat(h)}$", "wrong-graph"), (f"$x < {p}$ or $x > {q}$", "reversed", f"There $f'(x)$ has the other sign, so $f$ is not {w}."), (f"$x > {rat(h)}$", "wrong-graph"), (f"${p} < x < {rat(h)}$", "one-part", "That is only half of the interval. The sign of $f'$ does not change at the vertex.")],
             f"The function $f$ is {w} where the graph of $f'$ is {side} the $x$-axis. This is between the two zeros, so ${p} < x < {q}$.",
             f"Is $f'(x)$ positive or negative when $f$ is {w}?", [f"Eq(Tuple(*solve(({S(a)})*(x-({p}))*(x-({q})), x)), Tuple({p}, {q}))", f"({S(a)})*({S(h)}-({p}))*({S(h)}-({q})) {'<' if a > 0 else '>'} 0"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 160)]))


@B.kind("figure", 2, [(0, 1), (1, 1), (-1, -1)])
def _(c, s):
    f = lambda x: s * ((x - c) ** 3 / 4 - 3 * (x - c))
    cond = "f(x) > 0$ and $f'(x) < 0" if s > 0 else "f(x) < 0$ and $f'(x) > 0"
    iv = lambda a, b: f"${a} < x < {b}$"
    return E(f"The diagram shows the graph of $y = f(x)$ for a cubic function $f$. Write down the interval on which both ${cond}$. Give your answer in the form $p < x < q$.", iv(c - 2, c),
             [(iv(c - 2, c + 2), "one-part", "There the condition on $f'$ holds, but the condition on $f$ holds only in one half."), (iv(c, c + 2), "sign", "There $f(x)$ has the wrong sign."), (f"$x < {c - 2}$", "reversed", "There $f'(x)$ has the wrong sign."), (f"$x < {c}$", "one-part", "Check the condition on $f'$ again: the graph turns inside this interval.")],
             f"The graph {'goes down' if s > 0 else 'goes up'} between its turning points, for ${c - 2} < x < {c + 2}$. In this part it is {'above' if s > 0 else 'below'} the $x$-axis only until $x = {c}$. So ${c - 2} < x < {c}$.",
             "The sign of $f$ is about the height of the graph. The sign of $f'$ is about its direction.", [f"Eq(Tuple(*solve(diff(((x-({c}))**3/4-3*(x-({c}))), x), x)), Tuple({c - 2}, {c + 2}))", f"Eq(((x-({c}))**3/4-3*(x-({c}))).subs(x, {c}), 0)"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 160)], points=[(c - 2, 4 * s), (c + 2, -4 * s), (c, 0)]))


@B.kind("conceptual", 2, [("(x + 1)^2(x - 4)", "(x+1)**2*(x-4)", -1, 4, "increasing", ">", 1), ("(x - 2)^2(x + 3)", "(x-2)**2*(x+3)", 2, -3, "decreasing", "<", -1), ("(x - 5)^2(1 - x)", "(x-5)**2*(1-x)", 5, 1, "increasing", "<", 1)])
def _(t, s, r, z, w, op, sgn):
    other = "<" if op == ">" else ">"
    lo, hi = sorted((r, z))
    u = z + (1 if op == ">" else -1)
    return E(f"A function $f$ has derivative $f'(x) = {t}$. Find all values of $x$ for which $f'(x) {'>' if sgn > 0 else '<'} 0$, so that $f$ is {w}.",
             f"$x {op} {z}$", [(f"$x {other} {z}$", "reversed"), (f"${lo} < x < {hi}$", "double-root"), (f"$x < {lo}$ or $x > {hi}$", "double-root"), (f"$x {op} {r}$", "double-root")],
             f"The squared factor is never negative, so the sign of $f'(x)$ is the sign of the other factor. It is {'positive' if sgn > 0 else 'negative'} for $x {op} {z}$. At $x = {r}$ the derivative is $0$ but does not change sign.",
             "Which of the two factors can change sign?", [f"({s}).subs(x, {u})*({sgn}) > 0", f"Eq(({s}).subs(x, {z}), 0)", f"({s}).subs(x, {r}-Rational(1,10))*({s}).subs(x, {r}+Rational(1,10)) > 0"])


@B.kind("compare", 2, [(1, 6, 2, 5, 4, 3, 8), (0, 8, 1, 6, 3, 9, 2), (-3, 5, -2, 4, 1, 4, -2)])
def _(lo, hi, p, q, r, u, v):
    s = "> 0" if v > u else "< 0"
    k = abs(v - u) - 1
    a, b = sorted((u, v))
    return E(f"A function $f$ has $f'(x) {s}$ for ${lo} < x < {hi}$. It is given that $f({p}) = {u}$, $f({q}) = {v}$, and that $f({r})$ is an integer. Find the number of possible values of $f({r})$.", M(k),
             [(M(k + 2), "end-forgotten", f"The values ${u}$ and ${v}$ cannot be used again, because $f$ never stays level."), (M(k + 1), "end-forgotten", f"One of the numbers ${u}$ and ${v}$ was counted. Both are impossible."), (M(1), "straight-line", "The graph of $f$ need not be a straight line.")],
             f"On this interval $f$ is {'increasing' if v > u else 'decreasing'}, so $f({r})$ lies strictly between ${a}$ and ${b}$. The possible integers are ${a + 1}$ to ${b - 1}$, which is ${k}$ values.",
             f"Can $f({r})$ be equal to $f({p})$?", [f"Eq(Max({u}, {v}) - Min({u}, {v}) - 1, {k})"])


@B.kind("figure", 2, [(-1, 3, Q(3, 8), 3), (-5, -1, Q(-3, 8), -2), (-3, -1, Q(3), 3)])
def _(p, q, k, y0):
    d = lambda x: x ** 3 / 3 - (p + q) * x * x / 2 + p * q * x
    f = lambda x: float(k) * (d(x) - d(p)) + y0
    b, c = -(p + q), p * q
    y1 = round(f(q))
    assert abs(f(q) - y1) < 1e-9
    ks = "" if k == 1 else rat(k)
    return E(f"The diagram shows the graph of a cubic function $f$ with its two turning points marked. Its derivative is $f'(x) = {ks}(x^2 + bx + c)$. Find $b$ and $c$, and write them as the pair $(b,\\ c)$.", pr(b, c),
             [(pr(-b, c), "sign", f"The factors of $f'(x)$ are $({fx(p)})({fx(q)})$. Expand them again."), (pr(c, b), "swapped"), (pr(p, q), "halfway", "Those are the $x$-coordinates of the turning points."), (pr(b, -c if c else 1), "sign")],
             f"At the turning points $f'(x) = 0$, so $x = {p}$ and $x = {q}$ are the zeros of $x^2 + bx + c$. Then $x^2 + bx + c = {'x' if p == 0 else f'({fx(p)})'}{'x' if q == 0 else f'({fx(q)})'} = {pl([1, b, c])}$, so $(b,\\ c) = {pt(b, c)}$.",
             "What is $f'(x)$ at a turning point?", [f"Eq(expand((x-({p}))*(x-({q}))), x**2+({b})*x+({c}))"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 200)], points=[(p, y0), (q, y1)]))


# ---------------------------------------------------------------- C
C = Part("C", 1, "The power rule", "Write every term as $ax^n$ first, then differentiate.",
         "Differentiate powers, roots and reciprocals of $x$ and work back from a given gradient.",
         "$\\frac{d}{dx}(ax^n) = nax^{n-1}$. Write $\\sqrt{x} = x^{1/2}$ and $\\frac{1}{x^m} = x^{-m}$ first.")


@C.kind("direct", 1, [
    ("2x^4 - \\frac{3}{x^2} + 5", "2*x**4-3/x**2+5", "8x^3 + \\frac{6}{x^3}", "8*x**3+6/x**3", [("8x^3 + \\frac{6}{x}", "power-up"), ("8x^3 + \\frac{6}{x^3} + 5", "constant-kept"), ("8x^3 - \\frac{6}{x^3}", "sign", "The power is $-2$, and $-3 \\cdot (-2) = 6$.")], "$y = 2x^4 - 3x^{-2} + 5$"),
    ("6\\sqrt{x} - \\frac{4}{x}", "6*sqrt(x)-4/x", "\\frac{3}{\\sqrt{x}} + \\frac{4}{x^2}", "3/sqrt(x)+4/x**2", [("\\frac{3}{\\sqrt{x}} - \\frac{4}{x^2}", "sign", "The power is $-1$, and $-4 \\cdot (-1) = 4$."), ("3\\sqrt{x} + \\frac{4}{x^2}", "power-up", "The power $\\frac{1}{2}$ must go down to $-\\frac{1}{2}$."), ("\\frac{6}{\\sqrt{x}} + \\frac{4}{x^2}", "arith", "The factor $\\frac{1}{2}$ from the power of $\\sqrt{x}$ is missing.")], "$y = 6x^{1/2} - 4x^{-1}$"),
    ("\\frac{x^3}{6} + \\frac{5}{x^4} - 2x", "x**3/6+5/x**4-2*x", "\\frac{x^2}{2} - \\frac{20}{x^5} - 2", "x**2/2-20/x**5-2", [("\\frac{x^2}{2} - \\frac{20}{x^3} - 2", "power-up"), ("\\frac{x^2}{2} + \\frac{20}{x^5} - 2", "sign", "The power is $-4$, so this term is negative."), ("\\frac{x^2}{18} - \\frac{20}{x^5} - 2", "arith", "The factor $3$ goes on top: $\\frac{3}{6} = \\frac{1}{2}$.")], "$y = \\frac{1}{6}x^3 + 5x^{-4} - 2x$")])
def _(y, s, d, ds, bad, rw):
    return E(f"Let $y = {y}$ for $x > 0$. Find $\\frac{{dy}}{{dx}}$.", f"${d}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"Write {rw}. Differentiate term by term: $\\frac{{dy}}{{dx}} = {d}$.", "Write each fraction or root as a power of $x$.", [same(f"diff({s}, x)", ds)])


@C.kind("find-the-mistake", 1, [("Daniel", 3, 2, 2), ("Mira", 5, 4, 1), ("Oscar", 2, 3, 3)])
def _(who, p, q, n):
    fr = F(p, f"{q}x" + (f"^{n}" if n > 1 else ""))
    v = -Q(n * p, q)
    return E(f"To differentiate $f(x) = {fr}$, {who} first writes $f(x) = {p * q}x^{{-{n}}}$. This first step is wrong. Find the correct value of $f'(1)$.", M(v),
             [(M(-n * p * q), "arith", f"That follows from the wrong first step. The number ${q}$ belongs in the denominator."), (M(-v), "sign", "The power is negative, so the factor from the power is negative."), (M(Q(p, q)), "halfway", "That is $f(1)$, not $f'(1)$."), (M(-Q(p, q) * (n + 1)), "arith", "Multiply by the old power, not by the new one.")],
             f"The correct form is $f(x) = \\frac{{{p}}}{{{q}}}x^{{-{n}}}$, so $f'(x) = {rat(v)}x^{{-{n + 1}}}$ and $f'(1) = {rat(v)}$.",
             f"Is the ${q}$ in the numerator or in the denominator?", [f"Eq(diff(Rational({p},{q})*x**(-{n}), x).subs(x, 1), {S(v)})"])


@C.kind("reverse", 2, [(4, 12), (6, -12), (8, 4)])
def _(a, m):
    n = Q(m, a)
    return E(f"The curve $y = ax^n$ passes through the point $(1,\\ {a})$, and its gradient at this point is ${m}$. Find the pair $(a,\\ n)$.", pr(a, n),
             [(pr(a, m), "halfway", "The gradient at $x = 1$ is $an$, not $n$."), (pr(a, n - 1), "power-up", "The factor in front of the derivative is the old power $n$, not $n - 1$."), (pr(n, a), "swapped"), (pr(m, n), "arith", "The point gives $a$, the gradient gives $an$.")],
             f"The point gives $a \\cdot 1^n = {a}$, so $a = {a}$. The derivative is $anx^{{n-1}}$, and at $x = 1$ it equals $an = {m}$. So $n = \\frac{{{m}}}{{{a}}} = {rat(n)}$.",
             "Every power of $1$ is $1$. Use this in $y$ and in the derivative.", [f"Eq(diff({a}*x**({S(n)}), x).subs(x, 1), {m})"])


@C.kind("figure", 1, [(2, -3), (-1, 4), (4, 2)])
def _(m, b):
    a = Q(m, 2)
    return E("Let $f(x) = ax^2 + bx + c$. The diagram shows the graph of $y = f'(x)$. Find $a$ and $b$, and write them as the pair $(a,\\ b)$.", pr(a, b),
             [(pr(m, b), "arith", "The gradient of the line is $2a$, not $a$."), (pr(b, a), "swapped"), (pr(2 * m, b), "arith", "The gradient of the line is $2a$, so it must be divided by $2$."), (pr(a, -b), "sign", "The number $b$ is the $y$-intercept of the line. Read its sign in the diagram again.")],
             f"$f'(x) = 2ax + b$. The line has gradient ${m}$ and $y$-intercept ${b}$, so $2a = {m}$ and $b = {b}$. The pair is ${pt(a, b)}$.",
             "Write $f'(x)$ in terms of $a$ and $b$ and compare it with the line.", [f"Eq(diff({S(a)}*x**2+({b})*x, x), {m}*x+({b}))"],
             fig=plane(lines=[(m, b)], points=[(0, b), (1, m + b)]))


@C.kind("modelling", 2, [
    ("A balloon is a sphere of radius $r$ cm. Find the rate of change of its volume with respect to $r$ when $r = 5$, in $\\text{cm}^3$ per cm. Give the answer in terms of $\\pi$.", "4*pi*x**3/3", 5, "V = \\frac{4}{3}\\pi r^3", "\\frac{dV}{dr} = 4\\pi r^2", "$100\\pi$", "100*pi", [("$\\frac{500\\pi}{3}$", "halfway", "That is the volume itself."), ("$\\frac{100\\pi}{3}$", "arith", "$3 \\cdot \\frac{4}{3} = 4$. The factor $3$ was forgotten."), ("$40\\pi$", "arith", "That is the derivative of $4\\pi r^2$. Differentiate the volume only once.")]),
    ("A cube has edges of length $x$ cm. Find the rate of change of its total surface area with respect to $x$ when $x = 5$, in $\\text{cm}^2$ per cm.", "6*x**2", 5, "S = 6x^2", "\\frac{dS}{dx} = 12x", "$60$", "60", [("$150$", "halfway", "That is the surface area itself."), ("$75$", "arith", "That is the rate of change of the volume."), ("$30$", "arith", "The derivative of $x^2$ is $2x$. The factor $2$ was forgotten.")]),
    ("The height of a cylinder is always twice its radius $r$ cm. Find the rate of change of its volume with respect to $r$ when $r = 4$, in $\\text{cm}^3$ per cm. Give the answer in terms of $\\pi$.", "2*pi*x**3", 4, "V = \\pi r^2 \\cdot 2r = 2\\pi r^3", "\\frac{dV}{dr} = 6\\pi r^2", "$96\\pi$", "96*pi", [("$128\\pi$", "halfway", "That is the volume itself."), ("$64\\pi$", "arith", "The height also changes with $r$. Put $h = 2r$ into the volume before you differentiate."), ("$48\\pi$", "arith", "The height is $2r$, not $r$.")])])
def _(st, s, a, v, d, ans, sa, bad):
    return E(st, ans, bad, f"${v}$, so ${d}$. At this length the rate is {ans}.", "Write the quantity in terms of one length and differentiate.", [same(f"diff({s}, x).subs(x, {a})", sa)])


@C.kind("multi-step", 3, [(1, 2), (-3, 2), (2, 3)])
def _(k, a):
    v = 1 - Q(k * k, a * a)
    fr = F(abs(k), "\\sqrt{x}")
    s = "+" if k > 0 else "-"
    return E(f"Let $f(x) = \\left(\\sqrt{{x}} {s} {fr}\\right)^2$ for $x > 0$. By expanding first, find the exact value of $f'({a})$.", M(v),
             [(M(1 + Q(k * k, a * a)), "sign", "The derivative of $\\frac{1}{x}$ is $-\\frac{1}{x^2}$."), (M(v + 2 * k), "constant-kept"), (M(1 - Q(k * k, a)), "power-up", "The derivative of $x^{-1}$ has the power $-2$."), (M(-v), "sign")],
             f"$f(x) = x {sg(2 * k)} + \\frac{{{k * k}}}{{x}}$, so $f'(x) = 1 - \\frac{{{k * k}}}{{x^2}}$ and $f'({a}) = {rat(v)}$.",
             "The middle term of the square is a constant.", [f"Eq(simplify(diff((sqrt(x)+({k})/sqrt(x))**2, x)).subs(x, {a}), {S(v)})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, "Tangents and normals", "You need a point and a gradient. The normal is perpendicular to the tangent.",
          "Find equations of tangents and normals and use a given tangent to find unknown constants.",
          "Tangent at $x = a$: $y - f(a) = f'(a)(x - a)$. The normal has gradient $-\\frac{1}{f'(a)}$.")


@D_.kind("conceptual", 1, [(3, 2, -1), (-2, -4, 3), (4, Q(1, 2), 5)])
def _(a, m, c):
    v = m * a + c
    return E(f"The tangent to the graph of $f$ at $x = {a}$ has equation $y = {lin(m, c)}$. Write down $f({a})$ and $f'({a})$ as the pair $(f({a}),\\ f'({a}))$.", pr(v, m),
             [(pr(m, v), "swapped"), (pr(c, m), "arith", f"The number ${rat(c)}$ is the height of the line at $x = 0$. The curve and the line meet at $x = {a}$."), (pr(v, c), "arith", "The gradient of the line is the coefficient of $x$."), (pr(a, m), "x-for-value")],
             f"The curve and the tangent meet at $x = {a}$, so $f({a}) = {rat(m)} \\cdot {'(' + str(a) + ')' if a < 0 else a} {sg(c)} = {rat(v)}$. The gradient of the tangent is $f'({a}) = {rat(m)}$.",
             f"The tangent and the curve share the point where $x = {a}$.", [f"Eq(({S(m)}*x+({c})).subs(x, {a}), {S(v)})", f"Eq(diff({S(m)}*x+({c}), x), {S(m)})"])


@D_.kind("direct", 1, [([1, 0, -4, 5],), ([2, 1, 3, -7],), ([1, 0, -5, -2, 6],)])
def _(c):
    m, d = c[-2], c[-1]
    y = lambda a, b: f"$y = {lin(a, b)}$"
    return E(f"Find the equation of the tangent to the curve $y = {pl(c)}$ at the point where the curve crosses the $y$-axis. Give the answer in the form $y = mx + c$.", y(m, d),
             [(y(-Q(1, m), d), "tangent-for-normal", "That is the normal at this point."), (y(m, 0), "arith", f"The tangent passes through $(0,\\ {d})$, not through the origin."), (y(-m, d), "sign", f"The gradient at $x = 0$ is ${m}$, not ${-m}$."), (y(d, m), "swapped", "The gradient and the $y$-intercept are swapped.")],
             f"At $x = 0$ we have $y = {d}$. In $\\frac{{dy}}{{dx}} = {pl([a * (len(c) - 1 - i) for i, a in enumerate(c[:-1])])}$ put $x = 0$: the gradient is ${m}$. The tangent is $y = {lin(m, d)}$.",
             "What is $x$ on the $y$-axis?", [f"Eq(diff({ps(c)}, x).subs(x, 0), {m})", f"Eq({ps(c)}.subs(x, 0), {d})"])


@D_.kind("direct", 2, [("2\\sqrt{x}", "2*sqrt(x)", 4, 4, Q(1, 2)), ("\\frac{8}{x}", "8/x", 2, 4, -2), ("x^2 - x", "x**2-x", -1, 2, -3)])
def _(f, s, a, b, m):
    k = -Q(1, m)
    y = lambda q: f"$y = {lin(q, b - q * a)}$"
    bad = [(y(Q(m)), "tangent-for-normal", "That is the tangent. The normal is perpendicular to it."), (y(-Q(m)), "negate-only"), (y(Q(1, m)), "sign", "The reciprocal was taken, but the sign was not changed.")]
    return E(f"Find the equation of the normal to the curve $y = {f}$ at the point $({a},\\ {b})$. Give the answer in the form $y = mx + c$.", y(k), bad,
             f"At $x = {a}$ the derivative is ${rat(m)}$, so the gradient of the normal is ${rat(k)}$. Then $y - {b} = {'' if k == 1 else '-' if k == -1 else rat(k)}({fx(a)})$, which gives {y(k)}.",
             f"Find $\\frac{{dy}}{{dx}}$ at $x = {a}$ first. The normal has gradient $-1$ divided by this number.", [f"Eq(diff({s}, x).subs(x, {a}), {S(m)})", f"Eq(({s}).subs(x, {a}), {b})", f"Eq({S(k)}*({S(m)}), -1)"])


@D_.kind("figure", 2, [(1, 2, Q(2), Q(-1, 2)), (4, 2, Q(-2), Q(1)), (-3, 4, Q(1, 2), Q(-1, 4))])
def _(a, b, m, k):
    f = lambda x: b + float(m) * (x - a) + float(k) * (x - a) ** 2
    v = a + b * m
    c = b - m * a
    return E("The diagram shows the curve $y = f(x)$ and, dashed, its tangent at the point $P$. The normal to the curve at $P$ meets the $x$-axis at the point $N$. Find the $x$-coordinate of $N$.", M(v),
             [(M(a - b / m), "tangent-for-normal", "That is where the tangent meets the $x$-axis."), (M(a - b * m), "sign", f"The gradient of the normal is ${rat(-1 / m)}$, not ${rat(1 / m)}$."), (M(b + a / m), "halfway", "That is where the normal meets the $y$-axis."), (M(-1 / m), "halfway", "That is the gradient of the normal.")],
             f"From the grid, $P$ is ${pt(a, b)}$ and the tangent has gradient ${rat(m)}$. The normal has gradient ${rat(-1 / m)}$: $y - {b} = {rat(-1 / m) if abs(m) != 1 else ('-' if m > 0 else '')}({fx(a)})$. With $y = 0$ this gives $x = {rat(v)}$.",
             "Read the gradient of the dashed line from two grid points.", [f"Eq(solve({b}+({S(-1 / m)})*(x-({a})), x)[0], {S(v)})"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 200)], points=[(a, b, "P")], lines=[(m, c, None, True)]))


@D_.kind("reverse", 2, [(2, 1, 1), (-1, 3, 2), (3, -2, 5)])
def _(p, a, b):
    m, c = 2 * a * p + b, -a * p * p
    return E(f"The line $y = {lin(m, c)}$ is the tangent to the curve $y = ax^2 + bx$ at $x = {p}$. Find the pair $(a,\\ b)$.", pr(a, b),
             [(pr(b, a), "swapped") if a != b else (pr(a, m), "halfway", f"The gradient of the line is ${2 * p}a + b$, not $b$ alone."), (pr(-a, m + 2 * a * p), "sign", f"The constant in the equation of the line is ${c}$, not ${-c}$. Find the point on the line again."), (pr(m, c), "halfway", "Those are the numbers in the equation of the tangent."), (pr(2 * a, m - 2 * a * p), "arith", "The derivative of $ax^2$ is $2ax$.")],
             f"The point on the line is $({p},\\ {m * p + c})$, so ${p * p if p * p != 1 else ''}a {'+' if p > 0 else '-'} {abs(p) if abs(p) != 1 else ''}b = {m * p + c}$. The gradient gives ${2 * p}a + b = {m}$. Solving, $a = {a}$ and $b = {b}$.",
             f"At $x = {p}$ the curve and the line have the same height and the same gradient.", [f"Eq(({a})*({p})**2+({b})*({p}), {m * p + c})", f"Eq(diff(({a})*x**2+({b})*x, x).subs(x, {p}), {m})"])


@D_.kind("reverse", 3, [(-11, 16), (-8, 4), (-23, 25)])
def _(c, m):
    r = sp.sqrt(Q(m - c, 3))
    assert r.is_Integer
    n = 2 * m
    return E(f"At two points of the curve $y = {pl([1, 0, c, 0])}$ the normal is parallel to the line $x + {m}y = {n}$. Find the $x$-coordinates of both points.", two(-r, r),
             [(f"$x = {r}$", "root-lost"), (two(-r * r, r * r), "arith", "The square root was not taken."), (f"$x = \\pm\\sqrt{{\\frac{{{m}}}{{3}}}}$", "arith", f"The term ${c}x$ also has a derivative."), (two(-r - 1, r + 1), "arith")],
             f"The line has gradient $-\\frac{{1}}{{{m}}}$, so the tangent has gradient ${m}$. Then $3x^2 {sg(c)} = {m}$, $x^2 = {r * r}$ and $x = \\pm {r}$.",
             "Find the gradient of the line, then the gradient of the tangent that is perpendicular to it.", [f"Eq(Tuple(*solve(diff(x**3+({c})*x, x)-{m}, x)), Tuple(-{r}, {r}))"])


@D_.kind("multi-step", 3, [(0, 1), (-4, 1), (2, 1)])
def _(b, p):
    s = 2 * p + b
    v = -Q(1, s) - b - p
    y0 = p * p + b * p
    return E(f"The normal to the curve $y = {pl([1, b, 0])}$ at the point where $x = {p}$ meets the curve again at the point $Q$. Find the $x$-coordinate of $Q$.", M(v),
             [(M(Q(1, s) - b - p), "sign", "The gradient of the normal is negative one divided by the gradient of the tangent."), (M(-b - p), "arith", "That is where a horizontal line through the point meets the curve again."), (M(v * v + b * v), "value-for-x", "That is the $y$-coordinate of $Q$."), (M(-Q(1, s)), "halfway", "That is the gradient of the normal.")],
             f"At $x = {p}$, $y = {y0}$ and $\\frac{{dy}}{{dx}} = {s}$, so the normal is $y {sg(-y0)} = {rat(-Q(1, s))}(x - {p})$. Put this equal to the curve: $(x - {p})(x {sg(b + p)}) = {rat(-Q(1, s))}(x - {p})$. For $x \\ne {p}$ divide by $x - {p}$: $x {sg(b + p)} = {rat(-Q(1, s))}$, so $x = {rat(v)}$.",
             f"The equation for the common points has the known solution $x = {p}$. Use it to factorise.", [f"Eq(expand((x-{p})*(x-({S(v)}))), expand(x**2+({b})*x-({y0})+Rational(1,{s})*(x-{p})))"])


# ---------------------------------------------------------------- E
E_ = Part("E", 1, "Integration as the reverse of differentiation", "Raise the power by $1$, divide by the new power, and add $C$.",
          "Integrate powers of $x$, use a known point to find the constant, and read an area as an integral.",
          "$\\int x^n\\,dx = \\frac{x^{n+1}}{n+1} + C$ for $n \\ne -1$. A known point gives the value of $C$.")


@E_.kind("direct", 1, [
    ("\\left(6x^2 - \\frac{4}{x^3}\\right)", "6*x**2-4/x**3", "2x^3 + \\frac{2}{x^2} + C", "2*x**3+2/x**2", [("12x + \\frac{12}{x^4} + C", "differentiated"), ("2x^3 - \\frac{2}{x^2} + C", "sign", "The new power is $-2$, so $-4$ is divided by $-2$."), ("6x^3 - \\frac{4}{x^2} + C", "not-divided")]),
    ("\\left(3\\sqrt{x} + 2x\\right)", "3*sqrt(x)+2*x", "2x^{3/2} + x^2 + C", "2*x**Rational(3,2)+x**2", [("\\frac{3}{2\\sqrt{x}} + 2 + C", "differentiated"), ("3x^{3/2} + 2x^2 + C", "not-divided"), ("\\frac{9}{2}x^{3/2} + x^2 + C", "arith", "Divide by $\\frac{3}{2}$. Do not multiply.")]),
    ("\\left(10x^4 + \\frac{6}{x^2} - 5\\right)", "10*x**4+6/x**2-5", "2x^5 - \\frac{6}{x} - 5x + C", "2*x**5-6/x-5*x", [("40x^3 - \\frac{12}{x^3} + C", "differentiated"), ("2x^5 + \\frac{6}{x} - 5x + C", "sign", "The new power is $-1$, so $6$ is divided by $-1$."), ("2x^5 - \\frac{6}{x} + C", "one-part", "The constant $-5$ also has an integral.")])])
def _(f, s, a, sa, bad):
    return E(f"Find $\\int {f}\\,dx$ for $x > 0$.", f"${a}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"Write each term as a power of $x$, raise the power by $1$ and divide by the new power: ${a}$. Differentiate it to check.",
             "Write the fraction or the root as a power first.", [same(f"diff({sa}, x)", s)])


@E_.kind("multi-step", 2, [([3, -4, 0], 1, 2, 3), ([6, 0, -5], 1, 4, 2), ([-3, 8, 0], 2, 10, 4)])
def _(d, a, u, b):
    I = [Q(d[0], 3), Q(d[1], 2), Q(d[2]), 0]
    v = ev(I, b) - ev(I, a) + u
    return E(f"A curve has gradient $\\frac{{dy}}{{dx}} = {pl(d)}$. It passes through the points $({a},\\ {u})$ and $({b},\\ p)$. Find the value of $p$.", M(v),
             [(M(ev(I, b)), "no-constant"), (M(ev(I, b) + u), "arith", f"The value ${u}$ belongs to $x = {a}$, so it is not the constant $C$ itself."), (M(ev(d, b)), "halfway", f"That is the gradient at $x = {b}$, not the height."), (M(ev(I, a) - ev(I, b) + u), "sign")],
             f"$y = {pl(I)} + C$. At $x = {a}$: ${rat(ev(I, a))} + C = {u}$, so $C = {rat(u - ev(I, a))}$. At $x = {b}$: $p = {rat(ev(I, b))} {sg(u - ev(I, a))} = {rat(v)}$.",
             "Integrate, and use the first point to find $C$.", [f"Eq(integrate({ps(d)}, (x, {a}, {b})) + {u}, {S(v)})"])


@E_.kind("reverse", 2, [(3, 1, 4), (-1, 2, 5), (2, -1, 3)])
def _(a, p, q):
    k = -2 * a * p
    c = a * p * p + q
    f = lambda *t: f"$f(x) = {pl(t)}$"
    return E(f"A function $f$ has $f'(x) = {2 * a}x + k$, where $k$ is a constant. The graph of $f$ has a stationary point at $({p},\\ {q})$. Find $f(x)$.", f(a, k, c),
             [(f(a, k, q), "arith", f"The value ${q}$ belongs to $x = {p}$, so it is not the constant of integration."), (f(a, -k, q - a * p * p + k * p), "sign", f"Check that $f'({p}) = 0$."), (f(a, 0, q - a * p * p), "one-part", "The constant $k$ was left out."), (f(a, k, 0), "no-constant")],
             f"$f'({p}) = 0$ gives $k = {k}$. Then $f(x) = {pl([a, k, 0])} + C$, and $f({p}) = {q}$ gives $C = {c}$. So {f(a, k, c)}.",
             f"What does a stationary point say about $f'({p})$?", [f"Eq(diff({ps([a, k, c])}, x).subs(x, {p}), 0)", f"Eq({ps([a, k, c])}.subs(x, {p}), {q})"])


@E_.kind("figure", 1, [("\\sqrt{x^3 + 1}", "sqrt(x**3+1)", lambda x: (x ** 3 + 1) ** .5, 2, 3, 4), ("\\frac{6}{x^2 + 1}", "6/(x**2+1)", lambda x: 6 / (x * x + 1), 3, 4, 7), ("4x \\cdot 2^{-x}", "4*x*2**(-x)", lambda x: 4 * x * 2 ** -x, 4, 5, 3)])
def _(f, s, g, b, xm, ym):
    v = sp.N(sp.Integral(sp.sympify(s), (sp.Symbol("x"), 0, b)))
    k = sf(v)
    tr = sf((g(0) + g(b)) / 2 * b)
    return E(f"The shaded region is bounded by the curve $y = {f}$, the $x$-axis, the $y$-axis and the line $x = {b}$. Use your calculator to find its area, correct to $3$ significant figures.", f"${k}$",
             [(f"${tr}$", "straight-line", "That is the area under the straight line that joins the two ends of the curve."), (f"${sf(b * g(b))}$", "arith", f"That is a rectangle with the height of the curve at $x = {b}$."), (f"${sf(g(b) - g(0))}$", "arith", "That is the difference of the two heights. An area needs an integral."), (f"${sf(2 * float(v))}$", "arith")],
             f"The curve is above the $x$-axis, so the area is $\\int_0^{b} {f}\\,dx \\approx {k}$. Enter the integral with these limits on the calculator.",
             "Write the area as a definite integral first.", [near(f"Integral({s}, (x, 0, {b}))", k, "0.005")],
             fig=gr([curve(g, (0, xm), (0, ym))], x=(0, xm), y=(0, ym), regions=[between(g, zero, 0, b)], verticals=[dict(x=b, dashed=True)]))


@E_.kind("modelling", 2, [("Water flows into a tank", "litres", "The tank contains $20$ litres at the start. Find the amount of water in the tank", 6, 20, 9), ("Sand falls onto a pile", "kg", "The pile has a mass of $50$ kg at the start. Find its mass", 3, 50, 4), ("Grain is loaded into a truck", "kg", "The truck already holds $100$ kg of grain. Find the mass of the grain", 9, 100, 16)])
def _(what, u, ask, a, v0, t):
    r = math.isqrt(t)
    I = Q(2 * a, 3) * r ** 3
    v = I + v0
    return E(f"{what} at a rate of ${a}\\sqrt{{t}}$ {u} per minute, where $t$ is the time in minutes. {ask} after ${t}$ minutes, in {u}.", M(v),
             [(M(I), "no-constant", "That is only the amount that was added. Include the amount at the start."), (M(a * r * t + v0), "arith", f"That uses the rate at $t = {t}$ for the whole time. The rate changes, so integrate it."), (M(a * r), "halfway", f"That is the rate at $t = {t}$."), (M(Q(3 * a, 2) * r ** 3 + v0), "arith", "Divide by $\\frac{3}{2}$. Do not multiply.")],
             f"The amount is $\\int {a}t^{{1/2}}\\,dt = {rat(Q(2 * a, 3))}t^{{3/2}} + C$, and $C = {v0}$ from $t = 0$. At $t = {t}$: ${rat(Q(2 * a, 3))} \\cdot {r ** 3} + {v0} = {rat(v)}$.",
             "The amount is the integral of the rate, plus what was there at the start.", [f"Eq(integrate({a}*sqrt(x), (x, 0, {t})) + {v0}, {v})"])


@E_.kind("reverse", 2, [(3, 2, 14), (1, 3, 21), (6, 1, 7)])
def _(a, b, A_):
    I = Q(a * b ** 3, 3)
    k = (A_ - I) / b
    ax = "" if a == 1 else a
    return E(f"The region under the curve $y = {ax}x^2 + k$ between $x = 0$ and $x = {b}$ has area ${A_}$, where $k > 0$. Find the value of $k$.", M(k),
             [(M(A_ - I), "arith", f"The integral of $k$ from $0$ to ${b}$ is ${b}k$, not $k$.") if b != 1 else (M(A_ - 2 * a), "differentiated", "The first term was differentiated, not integrated."), (M(Q(A_ - a * b ** 3, b)), "not-divided"), (M(A_ - a * b * b), "halfway", f"That uses the height at $x = {b}$, not the area."), (M((A_ + I) / b), "sign", f"The area ${rat(I)}$ of the first part must be subtracted from ${A_}$, not added to it."), (M(Q(A_, b)), "one-part", "The area under the first term was left out.")],
             f"$\\int_0^{b} ({ax}x^2 + k)\\,dx = {rat(I)} + {'' if b == 1 else b}k = {A_}$, so $k = {rat(k)}$.",
             "Write the area as an integral. It contains $k$.", [f"Eq(integrate({a}*x**2+{k}, (x, 0, {b})), {A_})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "Chain, product and quotient rules", "Decide first: is it a function inside another, a product or a quotient?",
          "Differentiate exponential, logarithmic and trigonometric functions and their combinations.",
          "$(e^{u})' = u'e^{u}$, $(\\ln u)' = \\frac{u'}{u}$, $(uv)' = u'v + uv'$, $\\left(\\frac{u}{v}\\right)' = \\frac{u'v - uv'}{v^2}$.")


@F_.kind("direct", 1, [
    ("e^{x^2 - 3x}", "exp(x**2-3*x)", "(2x - 3)e^{x^2 - 3x}", "(2*x-3)*exp(x**2-3*x)", [("e^{x^2 - 3x}", "inner"), ("e^{2x - 3}", "arith", "The inside stays the same. Its derivative is a factor in front."), ("(x^2 - 3x)e^{x^2 - 3x - 1}", "arith", "That is the power rule. It is not for an exponent that contains $x$.")], "x^2 - 3x"),
    ("\\ln(x^2 + 5)", "log(x**2+5)", "\\frac{2x}{x^2 + 5}", "2*x/(x**2+5)", [("\\frac{1}{x^2 + 5}", "inner"), ("\\frac{1}{2x}", "arith", "The inside $x^2 + 5$ stays in the denominator. Its derivative goes on top."), ("2x\\ln(x^2 + 5)", "arith", "The derivative of $\\ln u$ is $\\frac{u'}{u}$.")], "x^2 + 5"),
    ("\\cos(4x^3)", "cos(4*x**3)", "-12x^2\\sin(4x^3)", "-12*x**2*sin(4*x**3)", [("-\\sin(4x^3)", "inner"), ("12x^2\\sin(4x^3)", "sign", "The derivative of cosine is minus sine."), ("-\\sin(12x^2)", "arith", "The inside stays the same. Its derivative is a factor in front.")], "4x^3")])
def _(f, s, d, ds, bad, u):
    return E(f"Differentiate $y = {f}$ with respect to $x$.", f"${d}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"The inside function is $u = {u}$. Differentiate the outside function and multiply by $\\frac{{du}}{{dx}}$: $\\frac{{dy}}{{dx}} = {d}$.",
             "What is the inside function, and what is its derivative?", [same(f"diff({s}, x)", ds)])


@F_.kind("direct", 2, [(2, 3), (3, -2), (4, 5)])
def _(n, k):
    g = f"x^{{{n - 1}}}" if n > 2 else "x"
    return E(f"Let $f(x) = x^{n}e^{{{k}x}}$. The derivative can be written as $f'(x) = {g}e^{{{k}x}}(ax + b)$. Find the pair $(a,\\ b)$.", pr(k, n),
             [(pr(n, k), "swapped"), (pr(1, n), "inner", f"The derivative of $e^{{{k}x}}$ has the factor ${k}$."), (pr(0, n * k), "derivative-product"), (pr(-k, n), "sign")],
             f"$f'(x) = {n}{g}e^{{{k}x}} {sg(k)}x^{n}e^{{{k}x}} = {g}e^{{{k}x}}({k}x + {n})$. So $(a,\\ b) = {pt(k, n)}$.",
             "Use the product rule, then take out the common factor.", [same(f"diff(x**{n}*exp({k}*x), x)", f"x**{n - 1}*exp({k}*x)*({k}*x+{n})")])


@F_.kind("direct", 2, [
    ("\\frac{\\ln x}{x^2}", "log(x)/x**2", "e", "E", "-\\frac{1}{e^3}", "-exp(-3)", [("\\frac{1}{e^3}", "quotient-order"), ("\\frac{1}{2e^2}", "quotient-parts"), ("-\\frac{1}{e}", "not-squared")], "\\frac{1 - 2\\ln x}{x^3}"),
    ("\\frac{e^x}{x^2}", "exp(x)/x**2", "4", "4", "\\frac{e^4}{32}", "exp(4)/32", [("-\\frac{e^4}{32}", "quotient-order"), ("\\frac{e^4}{8}", "quotient-parts"), ("\\frac{e^4}{2}", "not-squared")], "\\frac{e^x(x - 2)}{x^3}"),
    ("\\frac{\\cos x}{x}", "cos(x)/x", "\\pi", "pi", "\\frac{1}{\\pi^2}", "1/pi**2", [("-\\frac{1}{\\pi^2}", "quotient-order"), ("0", "quotient-parts"), ("\\frac{1}{\\pi}", "not-squared")], "\\frac{-x\\sin x - \\cos x}{x^2}")])
def _(f, s, a, sa, v, sv, bad, d):
    return E(f"Let $f(x) = {f}$ for $x > 0$. Find the exact value of $f'({a})$.", f"${v}$", [(f"${b}$", t) for b, t in bad],
             f"By the quotient rule $f'(x) = {d}$. At $x = {a}$ this is ${v}$.", "Name $u$ and $v$, and write $u'$ and $v'$ before you use the rule.", [same(f"diff({s}, x).subs(x, {sa})", sv)])


@F_.kind("figure", 2, [("\\ln(f(x))", "ln", 2, 3, 2, Q(-1, 2)), ("(f(x))^2", "sq", 1, 3, -1, Q(-1, 4)), ("\\frac{1}{f(x)}", "inv", -1, 2, 3, Q(-1, 2))])
def _(h, o, a, b, m, k):
    f = lambda x: b + m * (x - a) + float(k) * (x - a) ** 2
    v = {"ln": Q(m, b), "sq": Q(2 * b * m), "inv": -Q(m, b * b)}[o]
    d = {"ln": "\\frac{f'(x)}{f(x)}", "sq": "2f(x)f'(x)", "inv": "-\\frac{f'(x)}{(f(x))^2}"}[o]
    bad = {"ln": [(M(Q(1, b)), "inner"), (M(Q(1, m)), "arith", "The denominator is $f(x)$, not $f'(x)$."), (M(m), "halfway", "That is $f'(2)$.")],
           "sq": [(M(2 * b), "inner"), (M(m * m), "arith", "The derivative of a square is not the square of the derivative."), (M(2 * m), "arith", "The factor $f(1)$ is missing.")],
           "inv": [(M(-Q(1, b * b)), "inner"), (M(Q(1, m)), "arith", "The derivative of $\\frac{1}{f(x)}$ is not $\\frac{1}{f'(x)}$."), (M(Q(m, b * b)), "sign", "The derivative of $\\frac{1}{u}$ is $-\\frac{u'}{u^2}$.")]}[o]
    s = {"ln": "log(U)", "sq": "(U)**2", "inv": "1/(U)"}[o].replace("U", f"{b}+({m})*(x-({a}))+({S(k)})*(x-({a}))**2")
    return E(f"The diagram shows the graph of $y = f(x)$ and, dashed, its tangent at the point $P$. Let $h(x) = {h}$. Find $h'({a})$.", M(v), bad,
             f"From the grid $f({a}) = {b}$ and $f'({a}) = {m}$. By the chain rule $h'(x) = {d}$, so $h'({a}) = {rat(v)}$.",
             f"Read $f({a})$ and $f'({a})$ from the diagram. Then use the chain rule.", [f"Eq(diff({s}, x).subs(x, {a}), {S(v)})"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 200)], points=[(a, b, "P")], lines=[(m, b - m * a, None, True)]))


@F_.kind("find-the-mistake", 2, [
    ("Sofia", "x^2\\sin x", "x**2*sin(x)", "2x\\cos x", "\\pi", "pi", "-\\pi^2", "-pi**2", "2x\\sin x + x^2\\cos x", [("-2\\pi", "derivative-product", "That is the value of the incorrect derivative."), ("\\pi^2", "sign", "$\\cos\\pi = -1$."), ("0", "one-term")]),
    ("Liam", "x\\cos x", "x*cos(x)", "-\\sin x", "\\frac{\\pi}{2}", "pi/2", "-\\frac{\\pi}{2}", "-pi/2", "\\cos x - x\\sin x", [("-1", "derivative-product", "That is the value of the incorrect derivative."), ("\\frac{\\pi}{2}", "sign", "The derivative of $\\cos x$ is $-\\sin x$."), ("0", "one-term")]),
    ("Amina", "x^2\\ln x", "x**2*log(x)", "2x \\cdot \\frac{1}{x}", "e", "E", "3e", "3*E", "2x\\ln x + x", [("2", "derivative-product", "That is the value of the incorrect derivative."), ("2e", "one-term"), ("e", "one-term")])])
def _(who, f, s, w, a, sa, v, sv, d, bad):
    return E(f"{who} differentiates $f(x) = {f}$ and writes $f'(x) = {w}$. This is not correct. Find the correct exact value of $f'\\left({a}\\right)$.".replace("\\left(e\\right)", "(e)").replace("\\left(\\pi\\right)", "(\\pi)"), f"${v}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"{who} multiplied the two derivatives. The product rule gives $f'(x) = {d}$, and at $x = {a}$ this is ${v}$.", "A product needs two terms: $u'v + uv'$.", [same(f"diff({s}, x).subs(x, {sa})", sv)])


@F_.kind("multi-step", 3, [
    ("\\ln\\left(x^2(3x + 1)\\right)", "log(x**2*(3*x+1))", 1, Q(11, 4), "2\\ln x + \\ln(3x + 1)", "\\frac{2}{x} + \\frac{3}{3x + 1}", [(Q(1, 4), "inner", "That is $1$ divided by the inside. Its derivative must be on top."), (Q(9, 4), "inner", "The derivative of $\\ln(3x + 1)$ has $3$ on top."), (Q(7, 4), "arith", "The power $2$ goes in front as a factor.")]),
    ("\\ln\\left(\\frac{(2x - 1)^4}{x^3}\\right)", "log((2*x-1)**4/x**3)", 1, Q(5), "4\\ln(2x - 1) - 3\\ln x", "\\frac{8}{2x - 1} - \\frac{3}{x}", [(Q(1), "inner", "The derivative of $\\ln(2x - 1)$ has $2$ on top."), (Q(11), "sign", "The logarithm of a quotient is a difference."), (Q(8), "one-part", "The denominator $x^3$ also gives a term.")]),
    ("\\ln\\left(x^3\\sqrt{2x + 3}\\right)", "log(x**3*sqrt(2*x+3))", 3, Q(10, 9), "3\\ln x + \\frac{1}{2}\\ln(2x + 3)", "\\frac{3}{x} + \\frac{1}{2x + 3}", [(Q(11, 9), "arith", "The square root gives the factor $\\frac{1}{2}$."), (Q(19, 18), "inner", "The derivative of $\\ln(2x + 3)$ has $2$ on top."), (Q(1), "one-part", "The square root also gives a term.")])])
def _(f, s, a, v, e, d, bad):
    return E(f"Let $f(x) = {f}$ for $x \\ge 1$. By using the laws of logarithms first, find $f'({a})$.", M(v), [(M(b[0]), *b[1:]) for b in bad],
             f"$f(x) = {e}$, so $f'(x) = {d}$. Then $f'({a}) = {rat(v)}$.", "Write $f(x)$ as a sum or a difference of simple logarithms.", [f"Eq(simplify(diff({s}, x)).subs(x, {a}), {S(v)})"])


@F_.kind("reverse", 3, [("xe^{kx}", "x*exp(k*x)", 4, Q(-1, 4), "1 + kx", [Q(1, 4), -4, -1], "1 + 4k = 0", "At $x = 4$ the second term in the bracket is $4k$, not $k$."), ("x^2e^{kx}", "x**2*exp(k*x)", 6, Q(-1, 3), "2x + kx^2", [Q(1, 3), -3, Q(-1, 6)], "12 + 36k = 0", "The derivative of $x^2$ is $2x$. The factor $2$ was left out."), ("(x + 1)e^{kx}", "(x+1)*exp(k*x)", 4, Q(-1, 5), "1 + k(x + 1)", [Q(1, 5), -5, Q(-1, 4)], "1 + 5k = 0", "At $x = 4$ the number $k$ is multiplied by $x + 1 = 5$, not by $4$.")])
def _(f, s, a, k, d, bad, eq, last):
    return E(f"The graph of $f(x) = {f}$, where $k$ is a constant, has a stationary point at $x = {a}$. Find the value of $k$.", M(k),
             [(M(bad[0]), "sign", f"At $x = {a}$ the condition is ${eq}$, so $k$ is negative."), (M(bad[1]), "arith", "That is the reciprocal of $k$."), (M(bad[2]), "arith", last)],
             f"$f'(x) = e^{{kx}}({d})$. The exponential is never $0$, so ${d} = 0$ at $x = {a}$. This gives $k = {rat(k)}$.",
             "Differentiate with the product rule and take out $e^{kx}$.", [f"Eq(simplify(diff(({s}).subs(k, {S(k)}), x).subs(x, {a})), 0)"])


# ---------------------------------------------------------------- G
G = Part("G", 2, "The second derivative and concavity", "$f''$ tells how the gradient changes and how the graph bends.",
         "Use $f''$ to find where a graph is concave up or down and to find points of inflexion.",
         "Concave up means $f''(x) > 0$. A point of inflexion needs $f''(x) = 0$ and a change of sign.")


@G.kind("figure", 1, [(1, 1, "down", "<"), (-1, -1, "up", "<"), (2, 1, "up", ">")])
def _(h, a, w, op):
    f = lambda x: a * ((x - h) ** 2 - 4)
    other = "<" if op == ">" else ">"
    return E(f"The diagram shows the graph of $y = f'(x)$. Write down the values of $x$ for which the graph of $f$ is concave {w}.", f"$x {op} {h}$",
             [(f"$x {other} {h}$", "reversed"), (f"${h - 2} < x < {h + 2}$", "wrong-graph", f"That is where $f'(x)$ is {'negative' if a > 0 else 'positive'}. Concavity depends on whether $f'$ increases or decreases."), (f"$x {op} {-4 * a}$", "x-for-value", "That uses the $y$-coordinate of the vertex."), (f"$x < {h - 2}$ or $x > {h + 2}$", "wrong-graph", f"That is where $f'(x)$ is {'positive' if a > 0 else 'negative'}. Concavity depends on whether $f'$ increases or decreases.")],
             f"The graph of $f$ is concave {w} where $f''(x) {'<' if w == 'down' else '>'} 0$, that is, where $f'$ is {'decreasing' if w == 'down' else 'increasing'}. The graph shows this for $x {op} {h}$.",
             "$f''$ is the derivative of $f'$. Where does the graph shown go up, and where does it go down?", [f"diff({a}*((x-({h}))**2-4), x).subs(x, {h + (1 if op == '>' else -1)}) {'<' if w == 'down' else '>'} 0", f"Eq(Tuple(*solve(diff({a}*((x-({h}))**2-4), x), x)), Tuple({h}))"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 160)]))


ORD = [("max", 2, lambda x: 4 - (x - 2) ** 2 / 2, ["f''", "f'", "f"], "The graph is above the $x$-axis, so $f(2) > 0$. It has a maximum, so $f'(2) = 0$ and $f''(2) < 0$.", 4),
       ("min", -1, lambda x: -3 + (x + 1) ** 2 / 2, ["f", "f'", "f''"], "The graph is below the $x$-axis, so $f(-1) < 0$. It has a minimum, so $f'(-1) = 0$ and $f''(-1) > 0$.", -3),
       ("cross", 1, lambda x: (x - 1) ** 2 / 4 - 2 * (x - 1), ["f'", "f", "f''"], "The graph crosses the $x$-axis, so $f(1) = 0$. It goes down, so $f'(1) < 0$. It is concave up, so $f''(1) > 0$.", 0)]


@G.kind("figure", 2, [0, 1, 2])
def _(i):
    _k, a, f, o, why, y = ORD[i]
    nm = {"f": "a", "f'": "b", "f''": "c"}
    w = lambda q: "$" + " < ".join(nm[t] for t in q) + "$"
    s = ["4-(x-2)**2/2", "-3+(x+1)**2/2", "(x-1)**2/4-2*(x-1)"][i]
    val = {"f": s, "f'": f"diff({s}, x)", "f''": f"diff({s}, x, 2)"}
    return E(f"The diagram shows the graph of $y = f(x)$ and the point $P$ on it with $x = {a}$. Let $a = f({a})$, $b = f'({a})$ and $c = f''({a})$. Write $a$, $b$ and $c$ in increasing order. Give your answer in the form $p < q < r$, where $p$, $q$ and $r$ stand for these three letters.", w(o),
             [(w(o[::-1]), "reversed", "The order is reversed. Start with the smallest number."), (w([o[1], o[0], o[2]]), "arith", "Decide for each of the three numbers whether it is negative, zero or positive."), (w([o[0], o[2], o[1]]), "arith", "Decide for each of the three numbers whether it is negative, zero or positive.")],
             why + f" So {w(o)}.", "One of the numbers is negative, one is $0$ and one is positive.", [f"(({val[o[0]]}).subs(x, {a})) < (({val[o[1]]}).subs(x, {a}))", f"(({val[o[1]]}).subs(x, {a})) < (({val[o[2]]}).subs(x, {a}))"],
             fig=gr([curve(f, (-6, 6), (-6, 6), 160)], points=[(a, y, "P")]))


@G.kind("figure", 2, [(3, -2, 1, 5, "maximum", 5), (1, 1, -2, 4, "maximum", -2), (-1, -2, -4, 2, "minimum", -4)])
def _(z, m, p, q, w, ans):
    o = p + q - ans
    b = -m * z
    return E(f"The graph of $y = f''(x)$ is shown. It is given that $f'({p}) = 0$ and $f'({q}) = 0$. Write down the $x$-coordinate of the local {w} of $f$.", M(ans),
             [(M(o), "reversed", f"At $x = {o}$ the second derivative has the other sign, so it is a local {'minimum' if w == 'maximum' else 'maximum'}."), (M(z), "halfway", "That is where $f''(x) = 0$, a point of inflexion of $f$."), (M(b), "halfway", "That is where the line meets the $y$-axis.")],
             f"At $x = {ans}$ the graph gives $f''(x) {'<' if w == 'maximum' else '>'} 0$, and $f'({ans}) = 0$. So $f$ has a local {w} there. At $x = {o}$ the sign of $f''$ is the opposite.",
             f"What is the sign of $f''$ at a local {w}?", [f"({m}*x+({b})).subs(x, {ans}) {'<' if w == 'maximum' else '>'} 0", f"Eq(integrate({m}*x+({b}), (x, {p}, {q})), 0)"],
             fig=plane(lines=[(m, b)], points=[(z, 0)]))


@G.kind("direct", 2, [
    ("xe^{-x}", "x*exp(-x)", "2", "2", "\\frac{2}{e^2}", "2*exp(-2)", "(x - 2)e^{-x}", [("1", "\\frac{1}{e}", "halfway", "That is the maximum, where $f'(x) = 0$."), ("-2", "-2e^2", "sign", "Check the sign in $f''(x)$."), ("2", "0", "arith", "That uses the value of $f''$. The point lies on the graph of $f$.")]),
    ("xe^{x/2}", "x*exp(x/2)", "-4", "-4", "-\\frac{4}{e^2}", "-4*exp(-2)", "\\left(1 + \\frac{x}{4}\\right)e^{x/2}", [("-2", "-\\frac{2}{e}", "halfway", "That is the minimum, where $f'(x) = 0$."), ("4", "4e^2", "sign", "Check the sign in $f''(x)$."), ("-4", "0", "arith", "That uses the value of $f''$. The point lies on the graph of $f$.")]),
    ("(x - 1)e^{2x}", "(x-1)*exp(2*x)", "0", "0", "-1", "-1", "4xe^{2x}", [("\\frac{1}{2}", "-\\frac{e}{2}", "halfway", "That is the minimum, where $f'(x) = 0$."), ("1", "0", "arith", "That is where the graph meets the $x$-axis."), ("0", "0", "arith", "That uses the value of $f''$. The point lies on the graph of $f$.")])])
def _(f, s, a, sa, b, sb, d2, bad):
    return E(f"The graph of $f(x) = {f}$ has one point of inflexion. Find its exact coordinates.", xy(a, b), [(xy(p, q), t, w) for p, q, t, w in bad],
             f"Differentiate twice: $f''(x) = {d2}$. This is $0$ and changes sign at $x = {a}$, and $f({a}) = {b}$. The point is $({a},\\ {b})$.",
             "Use the product rule twice, and take out the exponential each time.", [same(f"diff({s}, x, 2).subs(x, {sa})", "0"), same(f"({s}).subs(x, {sa})", sb), f"diff({s}, x, 2).subs(x, {sa}-1)*diff({s}, x, 2).subs(x, {sa}+1) < 0"])


@G.kind("reverse", 3, [(1, 4), (2, 16), (-1, 6)])
def _(p, q):
    a, b = -Q(q, 2 * p ** 3), Q(3 * q, 2 * p * p)
    c = lambda n: "" if n == 1 else "-" if n == -1 else str(n)
    return E(f"The graph of $f(x) = ax^3 + bx^2$ has a point of inflexion at $({p},\\ {q})$. Find the pair $(a,\\ b)$.", pr(a, b),
             [(pr(-Q(2 * q, p ** 3), Q(3 * q, p * p)), "arith", "That makes the first derivative $0$ at this point. An inflexion needs the second derivative."), (pr(b, a), "swapped"), (pr(-a, b), "sign", f"The condition $f''({p}) = 0$ gives $b = {-3 * p}a$. These two numbers do not satisfy it."), (pr(a, -b), "sign")],
             f"$f''(x) = 6ax + 2b$, so ${6 * p}a + 2b = 0$ and $b = {-3 * p}a$. The point gives ${c(p ** 3)}a + {c(p * p)}b = {q}$. Together, $a = {rat(a)}$ and $b = {rat(b)}$.",
             "Write one equation from $f''$ and one from the point.", [f"Eq(diff(({S(a)})*x**3+({S(b)})*x**2, x, 2).subs(x, {p}), 0)", f"Eq((({S(a)})*x**3+({S(b)})*x**2).subs(x, {p}), {q})"])


@G.kind("reverse", 2, [(3, -2), (5, -3), (-1, -4)])
def _(p, q):
    s, c = p + q, p * q
    co = lambda n: "" if abs(n) == 1 else str(abs(n))
    eq = f"y'' {'-' if s > 0 else '+'} {co(s)}y' {'-' if c < 0 else '+'} {co(c)}y = 0"
    return E(f"The function $y = e^{{kx}}$ satisfies the equation ${eq}$ for every $x$, where $y'' = \\frac{{d^2y}}{{dx^2}}$. Find both possible values of $k$.", two(p, q, "k"),
             [(two(-p, -q, "k"), "sign", "Check the signs when you factorise the quadratic in $k$."), (f"$k = {max(p, q)}$", "root-lost"), (two(s, c, "k"), "halfway", "Those are the sum and the product of the two values.")],
             f"$y' = ke^{{kx}}$ and $y'' = k^2e^{{kx}}$. Divide by $e^{{kx}}$: ${pl([1, -s, c], 'k')} = 0$, so $({fx(p).replace('x', 'k')})({fx(q).replace('x', 'k')}) = 0$ and {two(p, q, 'k')}.",
             "Write $y'$ and $y''$ in terms of $k$ and $e^{kx}$.", [same(f"diff(exp({r}*x), x, 2)-({s})*diff(exp({r}*x), x)+({c})*exp({r}*x)", "0") for r in (p, q)])


# ---------------------------------------------------------------- H
H = Part("H", 2, "Maxima, minima and optimisation", "Write one function of one variable, differentiate it, and answer the question that was asked.",
         "Find and classify stationary points, and find the best value in a real or geometric situation.",
         "Solve $f'(x) = 0$. If $f''(x) < 0$ there, it is a maximum. On a closed interval compare the end points too.")


@H.kind("direct", 1, [
    ("x - 2\\ln x", "x-2*log(x)", 2, "2 - 2\\ln 2", "2-2*log(2)", "1 - \\frac{2}{x}", [("2", "-2\\ln 2", "arith", "The term $x$ was left out of the $y$-coordinate."), ("2", "0", "arith", "The value of $f'$ there is $0$. The $y$-coordinate is the value of $f$."), ("\\frac{1}{2}", "\\frac{1}{2} + 2\\ln 2", "arith", "From $1 = \\frac{2}{x}$ we get $x = 2$.")]),
    ("x^2 - 8\\ln x", "x**2-8*log(x)", 2, "4 - 8\\ln 2", "4-8*log(2)", "2x - \\frac{8}{x}", [("4", "16 - 8\\ln 4", "arith", "From $2x = \\frac{8}{x}$ we get $x^2 = 4$, not $x = 4$."), ("2", "0", "arith", "The value of $f'$ there is $0$. The $y$-coordinate is the value of $f$."), ("2", "2 - 8\\ln 2", "arith", "The first term is $2^2$.")]),
    ("\\ln x - \\frac{x}{3}", "log(x)-x/3", 3, "\\ln 3 - 1", "log(3)-1", "\\frac{1}{x} - \\frac{1}{3}", [("\\frac{1}{3}", "-\\ln 3 - \\frac{1}{9}", "arith", "From $\\frac{1}{x} = \\frac{1}{3}$ we get $x = 3$."), ("3", "0", "arith", "The value of $f'$ there is $0$. The $y$-coordinate is the value of $f$."), ("3", "\\ln 3", "one-part", "The second term was left out of the $y$-coordinate.")])])
def _(f, s, a, b, sb, d, bad):
    return E(f"Let $f(x) = {f}$ for $x > 0$. Find the exact coordinates of the stationary point of the graph of $f$.", xy(a, b), [(xy(p, q), t, w) for p, q, t, w in bad],
             f"$f'(x) = {d} = 0$ gives $x = {a}$. Then $f({a}) = {b}$.", "Solve $f'(x) = 0$, then put the solution into $f$.", [f"Eq(diff({s}, x).subs(x, {a}), 0)", same(f"({s}).subs(x, {a})", sb)])


@H.kind("conceptual", 2, [([1, 0, -12, 0], -3, 5, "greatest", 65, -2, 16), ([1, -3, 0, 0], -2, 3, "least", -20, 2, -4), ([-1, 0, 27, 0], -7, 4, "greatest", 154, 3, 54)])
def _(c, lo, hi, w, v, s, t):
    e = lo if ev(c, lo) == v else hi
    o = lo + hi - e
    vals = [ev(c, lo), ev(c, hi), *[ev(c, r) for r in ([-2, 2] if s in (-2,) else [0, 2] if c[1] else [-3, 3])]]
    assert v == (max(vals) if w == "greatest" else min(vals))
    d = [3 * c[0], 2 * c[1], c[2]]
    return E(f"Find the {w} value of $f(x) = {pl(c)}$ for ${lo} \\le x \\le {hi}$.", M(v),
             [(M(t), "end-forgotten", "That is the value at a stationary point. The value at one end of the interval must be compared with it."), (M(e), "x-for-value", f"That is the value of $x$. The question asks for the {w} value of $f(x)$."), (M(ev(c, o)), "end-forgotten", f"That is the value at $x = {o}$. Check the other end of the interval too.")],
             f"$f'(x) = {pl(d)}$. At the stationary points and at the ends the values are ${', '.join(rat(q) for q in sorted(set(vals)))}$. The {w} of them is ${v}$, at the end point $x = {e}$.",
             "Compare the values at the stationary points with the values at both ends.", [f"Eq({ps(c)}.subs(x, {e}), {v})", f"Eq({'Max' if w == 'greatest' else 'Min'}({', '.join(str(q) for q in vals)}), {v})", f"Eq(diff({ps(c)}, x).subs(x, {s}), 0)"])


@H.kind("modelling", 2, [("A baker", "cakes", 40, 2, 50), ("A studio", "candles", 48, 2, 60), ("A carpenter", "stools", 30, 3, 20)])
def _(who, what, a, b, c):
    x = Q(a, 2 * b) ** 2
    pf = a * Q(a, 2 * b) - b * x - c
    assert pf > 0 and x.q == 1
    return E(f"{who} who makes $x$ {what} in a week has a profit of $P(x) = {a}\\sqrt{{x}} - {b}x - {c}$ dollars. Find the number of {what} that gives the greatest profit.".replace("A studio who", "A studio that"), M(x),
             [(M(pf), "value-for-x", "That is the greatest profit in dollars."), (M(Q(a, 2 * b)), "halfway", "That is $\\sqrt{x}$. It must be squared."), (M(Q(a, b) ** 2), "arith", "The derivative of $\\sqrt{x}$ is $\\frac{1}{2\\sqrt{x}}$. The $2$ was forgotten.")],
             f"$P'(x) = \\frac{{{a // 2}}}{{\\sqrt{{x}}}} - {b} = 0$ gives $\\sqrt{{x}} = {rat(Q(a, 2 * b))}$, so $x = {x}$. Here $P''(x) < 0$, so this is a maximum.",
             "Differentiate $P$. Remember that $\\sqrt{x} = x^{1/2}$.", [f"Eq(Tuple(*solve(diff({a}*sqrt(x)-{b}*x-{c}, x), x)), Tuple({x}))", f"diff({a}*sqrt(x)-{b}*x-{c}, x, 2).subs(x, {x}) < 0"])


@H.kind("figure", 3, [(6, 2, 4, 6), (5, 3, 2, 8), (8, 1, 2, 4)])
def _(A_, c, u, xm):
    f = lambda x: A_ * math.exp(-x / c)
    e = "-x" if c == 1 else f"-x/{c}"
    v = A_ * c
    y = round(f(u), 4)
    return E(f"A rectangle has one corner at the origin, two sides along the axes, and the opposite corner on the curve $y = {A_}e^{{{e}}}$, where $x > 0$. The diagram shows one such rectangle. Find the greatest possible area of the rectangle. Give the exact value.", f"$\\frac{{{v}}}{{e}}$",
             [(M(c), "x-for-value", "That is the width of the best rectangle."), (f"$\\frac{{{A_}}}{{e}}$" if c != 1 else "$8e$", "halfway" if c != 1 else "arith", "That is the height of the best rectangle." if c != 1 else "The exponent is negative, so $e$ belongs in the denominator."), (M(v), "arith", "The factor $e^{-1}$ was forgotten."), (f"$\\frac{{{2 * v}}}{{e}}$", "arith")],
             f"The area is $A(x) = {A_}xe^{{{e}}}$. $A'(x) = {A_}e^{{{e}}}\\left(1 - {'x' if c == 1 else F('x', c)}\\right) = 0$ gives $x = {c}$, and $A'$ changes from positive to negative there. The greatest area is $A({c}) = \\frac{{{v}}}{{e}}$.",
             "Write the area as a function of $x$ and use the product rule.", [f"Eq(Tuple(*solve(diff({A_}*x*exp(-x/{c}), x), x)), Tuple({c}))", same(f"({A_}*x*exp(-x/{c})).subs(x, {c})", f"{v}*exp(-1)")],
             fig=gr([curve(f, (0, xm), (0, A_))], x=(0, xm), y=(0, A_), regions=[[(0, 0), (u, 0), (u, y), (0, y)]]))


@H.kind("figure", 2, [("x^2", "x + 6", lambda x: x * x, 1, 6, -2, 3, Q(25, 4), "x**2", (-2, 10)), ("x^2 - 4", "2x - 1", lambda x: x * x - 4, 2, -1, -1, 3, Q(4), "x**2-4", (-6, 6)), ("8 - x^2", "2x", lambda x: 8 - x * x, 2, 0, -4, 2, Q(9), "8-x**2", (-8, 8))])
def _(c, l, f, m, b, p, q, v, s, yr):
    h = Q(p + q, 2)
    diff_ = f"({m}*x+({b})-({s}))"
    x1 = {-2: 2, -1: 2, -4: -2}[p]
    d0 = abs(f(0) - b)
    e = "8 - 2x - x^2" if p == -4 else "6 + x - x^2" if p == -2 else "3 + 2x - x^2"
    return E(f"The diagram shows the curve $y = {c}$ and the line $y = {l}$. A vertical segment joins a point of the line to a point of the curve, between the two points where they meet. Find the greatest possible length of the segment.", M(v),
             [(M(h), "x-for-value", "That is the $x$-coordinate of the longest segment, not its length."), (M(d0), "arith", "That is the length at $x = 0$. Another position gives a longer segment."), (M(q - p), "arith", "That is the horizontal distance between the two common points."), (M(m * h + b + sp.sympify(s).subs("x", h)), "arith", "The two $y$-values were added. Subtract the lower one from the upper one.")],
             f"The length is $L(x) = {e}$ for ${p} \\le x \\le {q}$. $L'(x) = 0$ gives $x = {rat(h)}$, and $L''(x) < 0$, so this is a maximum. The length is ${rat(v)}$.",
             "Subtract the lower $y$-value from the upper one to get the length as a function of $x$.", [f"Eq({diff_}.subs(x, {p}), 0)", f"Eq({diff_}.subs(x, {q}), 0)", f"Eq(Abs({diff_}.subs(x, solve(diff({diff_}, x), x)[0])), {S(v)})"],
             fig=gr([curve(f, (-6, 6), yr, 160), [[(x1, f(x1)), (x1, m * x1 + b)]]], y=yr, yStep=1 if yr[1] - yr[0] <= 12 else 2, lines=[(m, b)]))


@H.kind("modelling", 3, [(8, 60, "The wire forms all $12$ edges."), (12, 72, "The wire forms all $12$ edges and also goes once more around the four side faces, parallel to the base."), (4, 36, "The wire forms the four edges of the base and the four vertical edges, but the top is left open.")])
def _(n, L, extra):
    x = Q(L, 6 * n // 4)
    h = Q(L - n * x, 4)
    v = x * x * h
    assert x.q == h.q == 1
    H_ = Q(L, 4)
    k = Q(n, 4)
    kx = "x" if k == 1 else f"{rat(k)}x"
    return E(f"A wire of length ${L}$ cm is cut into pieces to make the frame of a box with a square base. {extra} Find the greatest possible volume of the box, in $\\text{{cm}}^3$.", M(v),
             [(M(x), "x-for-value", "That is the side of the base. The question asks for the volume."), (M(h if h != x else x * x), "halfway", "That is the height, not the volume." if h != x else "That is the area of the base."), (M(Q(L, n + 4) ** 3), "arith", "The best box need not be a cube.") if n != 8 else (M(Q(L, 6) ** 2 * Q(L, 12)), "arith", "The top has four edges too, so the horizontal wire is $8x$, not $4x$.")],
             f"With base side $x$ and height $h$, ${n}x + 4h = {L}$, so $h = {rat(H_)} - {kx}$ and $V = x^2({rat(H_)} - {kx})$. $V'(x) = {rat(2 * H_)}x - {rat(3 * k)}x^2 = 0$ gives $x = {x}$. Then $h = {h}$ and $V = {v}$.",
             "Use the length of the wire to write the height in terms of the side of the base.", [f"Eq(Tuple(*solve(diff(x**2*({S(H_)}-{S(k)}*x), x), x)), Tuple(0, {x}))", f"Eq((x**2*({S(H_)}-{S(k)}*x)).subs(x, {x}), {v})"])


# ---------------------------------------------------------------- I
I_ = Part("I", 2, "Motion along a line", "Differentiate to go from $s$ to $v$ to $a$, and integrate to go back.",
          "Use derivatives and integrals to describe the position, velocity, acceleration and distance of a moving particle.",
          "$v = \\frac{ds}{dt}$ and $a = \\frac{dv}{dt}$. The total distance is $\\int |v|\\,dt$, so split it where $v = 0$.")


@I_.kind("multi-step", 1, [([1, -6, 8], 2, 4), ([2, -12, 10], 1, 5), ([-1, 9, -18], 3, 6)])
def _(c, p, q):
    a = 2 * c[0] * p + c[1]
    b = 2 * c[0] * q + c[1]
    return E(f"A particle moves in a straight line. Its velocity after $t$ seconds is $v(t) = {pl(c, 't')}$ $\\text{{m s}}^{{-1}}$, for $t \\ge 0$. Find its acceleration, in $\\text{{m s}}^{{-2}}$, at the moment when it is first at rest.", M(a),
             [(M(p), "halfway", "That is the time when the particle is first at rest."), (M(b), "arith", "That is the acceleration at the second moment of rest."), (M(c[1]), "arith", "That is the acceleration at $t = 0$."), (M(c[2]), "value-for-x", "That is the velocity at $t = 0$.")],
             f"$v(t) = 0$ gives $t = {p}$ and $t = {q}$. The first time is $t = {p}$. Since $a(t) = v'(t) = {pl([2 * c[0], c[1]], 't')}$, $a({p}) = {a}$.",
             "At rest means $v = 0$. Then differentiate $v$.", [f"Eq(Tuple(*solve({ps(c)}, x)), Tuple({p}, {q}))", f"Eq(diff({ps(c)}, x).subs(x, {p}), {a})"])


@I_.kind("multi-step", 2, [((6, -4), 3, 1, 2), ((2, 5), -4, 6, 3), ((-6, 8), 1, 2, 2)])
def _(a, v0, s0, T):
    v = [Q(a[0], 2), Q(a[1]), Q(v0)]
    s = [Q(a[0], 6), Q(a[1], 2), Q(v0), Q(s0)]
    r = ev(s, T)
    return E(f"A particle moves in a straight line with acceleration $a(t) = {lin(*a, 't')}$ $\\text{{m s}}^{{-2}}$ after $t$ seconds. At $t = 0$ its velocity is ${v0}$ $\\text{{m s}}^{{-1}}$ and its displacement from the origin is ${s0}$ m. Find its displacement from the origin, in metres, at $t = {T}$.", M(r),
             [(M(r - s0), "no-constant", "The displacement at the start was left out."), (M(r - v0 * T), "no-constant", "The velocity at the start was left out."), (M(ev(v, T)), "halfway", f"That is the velocity at $t = {T}$."), (M(r - s0 - v0 * T), "no-constant", "Both starting values were left out.")],
             f"$v(t) = {pl(v, 't')}$, using the velocity at the start. Then $s(t) = {pl(s, 't')}$, using the displacement at the start. So $s({T}) = {rat(r)}$.",
             "Integrate twice. Each time use the value at $t = 0$ to find the constant.", [same(f"diff({ps(s)}, x, 2)", f"{a[0]}*x+({a[1]})"), f"Eq({ps(s)}.subs(x, {T}), {S(r)})", f"Eq(diff({ps(s)}, x).subs(x, 0), {v0})"])


@I_.kind("direct", 2, [([3, -12, 9], 4, [1, 3]), ([2, -6], 5, [3]), ([3, -6, 0], 3, [2])])
def _(c, T, z):
    d = len(c)
    F0 = [Q(a, d - i) for i, a in enumerate(c)] + [0]
    pts = [0, *z, T]
    legs = [ev(F0, b) - ev(F0, a) for a, b in zip(pts, pts[1:])]
    tot, net = sum(abs(q) for q in legs), sum(legs)
    return E(f"A particle moves in a straight line with velocity $v(t) = {pl(c, 't')}$ $\\text{{m s}}^{{-1}}$, where $t$ is in seconds. Find the total distance it travels from $t = 0$ to $t = {T}$, in metres.", M(tot),
             [(M(net), "displacement"), (M(abs(legs[0])), "one-part", "That is only the distance before the particle first turns."), (M(abs(ev(c, T)) * T), "arith", f"That uses the velocity at $t = {T}$ for the whole time."), (M(tot - abs(legs[-1])), "one-part", "The last part of the movement was left out.")],
             f"$v(t) = 0$ at " + " and ".join(f"$t = {q}$" for q in z) + f", so the particle turns there. The displacements in the separate parts are ${',\\ '.join(rat(q) for q in legs)}$. The distance is ${' + '.join(rat(abs(q)) for q in legs)} = {rat(tot)}$.",
             "Find when the particle turns, and integrate each part separately.", [f"Eq({' + '.join(f'Abs(integrate({ps(c)}, (x, {a}, {b})))' for a, b in zip(pts, pts[1:]))}, {S(tot)})", f"Eq({ps(c)}.subs(x, {z[0]}), 0)"])


@I_.kind("figure", 2, [([(0, 3), (4, 3), (6, -3), (12, -3)], 5, 10, 12), ([(0, 0), (2, 4), (6, -4), (12, -4)], 4, 7, 8), ([(0, -2), (3, -2), (5, 2), (12, 2)], 4, 8, 7)])
def _(p, turn, T, A_):
    def area(b):
        s = Q(0)
        for (x0, y0), (x1, y1) in zip(p, p[1:]):
            e = min(b, x1)
            if e > x0:
                ye = y0 + Q(y1 - y0, x1 - x0) * (e - x0)
                s += Q(y0 + ye) / 2 * (e - x0)
        return s
    assert area(T) == 0
    last = p[2][0]
    A1 = abs(area(turn))
    sp_ = abs(p[3][1])
    lost = abs(area(last) - area(turn))
    return E("A particle moves in a straight line and starts at the point $O$ at $t = 0$. The diagram shows its velocity $v$, in $\\text{m s}^{-1}$, after $t$ seconds. Find the time, in seconds, when the particle is at $O$ again.", M(T),
             [(M(turn), "halfway", "Then the velocity is $0$ and the particle turns. It is as far from $O$ as it gets before coming back."), (M(last), "halfway", f"Then the particle is still ${rat(A1 - lost)}$ m from $O$."), (M(2 * turn), "arith", "The way back does not take the same time, because the speeds are different."), (M(A1), "halfway", "That is the greatest distance from $O$ in metres, before the particle comes back."), (M(last), "halfway", f"Then the particle is still ${rat(A1 - lost)}$ m from $O$.")],
             f"Until $t = {turn}$ the area between the graph and the $t$-axis is ${rat(A1)}$, the distance from $O$ in metres. From $t = {turn}$ to $t = {last}$ the particle comes back ${rat(lost)}$ m. The other ${rat(A1 - lost)}$ m at ${sp_}$ $\\text{{m s}}^{{-1}}$ take ${rat((A1 - lost) / sp_)}$ s. So $t = {T}$.",
             "The areas above and below the $t$-axis must be equal.", [f"Eq({S(A1)} - {S(lost)} - {sp_}*({T}-{last}), 0)"],
             fig=plane(x=(0, 12), y=(-5, 5), paths=[p], xStep=1, yStep=1, xLabel="t", yLabel="v"))


@I_.kind("conceptual", 2, [(1, 3), (2, 8), (3, 5)])
def _(p, q):
    h = Q(p + q, 2)
    iv = lambda a, b: f"${rat(a)} < t < {rat(b)}$"
    return E(f"A particle moves in a straight line with velocity $v(t) = {pl([1, -p - q, p * q], 't')}$ $\\text{{m s}}^{{-1}}$, for $t \\ge 0$. Find the interval of time during which the velocity is negative and the speed of the particle is increasing. Give your answer in the form $p < t < q$.", iv(p, h),
             [(iv(p, q), "one-part", "There the velocity is negative, but the speed is increasing only in one half."), (iv(h, q), "reversed", "There $v$ and $a$ have opposite signs, so the particle slows down."), (f"$t > {q}$", "sign", "There the speed is increasing, but the velocity is positive."), (f"$t > {rat(h)}$", "sign", "There the acceleration is positive.")],
             f"$v(t) = (t - {p})(t - {q}) < 0$ for ${p} < t < {q}$. The speed increases when $a$ has the same sign as $v$: $a(t) = 2t - {p + q} < 0$ for $t < {rat(h)}$. Both hold for {iv(p, h)}.",
             "The speed increases when $v$ and $a$ have the same sign.", [f"Eq(Tuple(*solve(x**2-{p + q}*x+{p * q}, x)), Tuple({p}, {q}))", f"Eq(Tuple(*solve(diff(x**2-{p + q}*x+{p * q}, x), x)), Tuple({S(h)}))"])


@I_.kind("modelling", 2, [("Two robots", "2t + 1", "2*x+1", 7, 6, 3), ("Two toy cars", "4t + 3", "4*x+3", 13, 5, Q(5, 2)), ("Two model boats", "\\frac{3}{4}t^2", "3*x**2/4", 9, 6, None)])
def _(who, v, s, w, T, eq):
    sT = w * T
    e2 = f"{sf(math.sqrt(12))}" if eq is None else rat(eq)
    I = {"2t + 1": "t^2 + t", "4t + 3": "2t^2 + 3t"}.get(v, "\\frac{1}{4}t^3")
    return E(f"{who} start from the same point at the same time and move in the same direction along a straight line. After $t$ seconds the first has velocity ${v}$ $\\text{{cm s}}^{{-1}}$ and the second has constant velocity ${w}$ $\\text{{cm s}}^{{-1}}$. After how many seconds are they side by side again?", M(T),
             [(f"${e2}$", "halfway", "That is when they have equal velocities. They are side by side when their displacements are equal."), (M(sT), "value-for-x", "That is how far each has moved in centimetres."), (M({"2t + 1": 13, "4t + 3": 23}.get(v, 27)), "value-for-x", "That is the velocity of the first one at this moment."), ("$0$", "arith", "That is the start. The question asks for the next time.")],
             f"The displacements are ${I}$ and ${w}t$. They are equal when ${I} = {w}t$. For $t > 0$ this gives $t = {T}$.",
             "Compare displacements, not velocities. Integrate first.", [f"Eq(integrate({s}, (x, 0, {T})), {sT})"])


@I_.kind("multi-step", 3, [("6\\cos t - 2", "6*cos(x)-2", lambda t: 6 * math.cos(t) - 2, 4), ("t^2 - 5\\ln(t + 1)", "x**2-5*log(x+1)", lambda t: t * t - 5 * math.log(t + 1), 4), ("4 - e^{0.5t}", "4-exp(x/2)", lambda t: 4 - math.exp(t / 2), 4)])
def _(v, s, f, T):
    N = 20000
    I = lambda g: sum(g((i + .5) * T / N) for i in range(N)) * T / N
    d, n = I(lambda t: abs(f(t))), I(f)
    k = sf(d)
    rad = " Use radians." if "cos" in v else ""
    return E(f"A particle moves in a straight line with velocity $v(t) = {v}$ $\\text{{m s}}^{{-1}}$, for $0 \\le t \\le {T}$, where $t$ is in seconds.{rad} Use your calculator to find the total distance it travels, in metres, correct to $3$ significant figures.", f"${k}$",
             [(f"${sf(n)}$", "displacement"), (f"${sf(abs(f(T)) * T)}$", "arith", f"That uses the speed at $t = {T}$ for the whole time."), (f"${sf(abs(f(T) - f(0)))}$", "arith", "That is the size of the change in velocity."), (f"${sf(2 * d)}$", "arith")],
             f"The velocity changes sign during this time, so integrate $|v(t)|$: $\\int_0^{T} |{v}|\\,dt \\approx {k}$. On the calculator use the absolute value function, or split the integral at the zero of $v$.",
             "Does the velocity change sign? Distance needs $|v(t)|$.", [f"Abs({d:.6f} - {k}) < 5*10**({-3 + math.ceil(math.log10(d))})/10", f"({s}).subs(x, {T})*({s}).subs(x, {'0' if 'log' not in s else '1'}) < 0", near(f"Integral({s}, (x, 0, {T}))", f"{n:.4f}", "0.001")])


# ---------------------------------------------------------------- J
J = Part("J", 2, "Integration techniques", "Look for a linear inside, or for a function with its derivative beside it.",
         "Integrate exponential, trigonometric and logarithmic forms, and reverse the chain rule.",
         "$\\int f(ax + b)\\,dx = \\frac{1}{a}F(ax + b) + C$. For $\\int g'(x)f(g(x))\\,dx$ let $u = g(x)$.")


@J.kind("direct", 1, [
    ("\\left(e^{4x} + \\sin 2x\\right)", "exp(4*x)+sin(2*x)", "\\frac{1}{4}e^{4x} - \\frac{1}{2}\\cos 2x + C", "exp(4*x)/4-cos(2*x)/2", [("e^{4x} - \\cos 2x + C", "inner-divide"), ("4e^{4x} + 2\\cos 2x + C", "differentiated"), ("\\frac{1}{4}e^{4x} + \\frac{1}{2}\\cos 2x + C", "sign", "The integral of sine is minus cosine.")]),
    ("(3x - 2)^5", "(3*x-2)**5", "\\frac{(3x - 2)^6}{18} + C", "(3*x-2)**6/18", [("\\frac{(3x - 2)^6}{6} + C", "inner-divide"), ("15(3x - 2)^4 + C", "differentiated"), ("\\frac{(3x - 2)^6}{2} + C", "arith", "Divide by the inside coefficient $3$. Do not multiply by it.")]),
    ("\\left(\\cos 5x - e^{-2x}\\right)", "cos(5*x)-exp(-2*x)", "\\frac{1}{5}\\sin 5x + \\frac{1}{2}e^{-2x} + C", "sin(5*x)/5+exp(-2*x)/2", [("\\sin 5x - e^{-2x} + C", "inner-divide"), ("-5\\sin 5x + 2e^{-2x} + C", "differentiated"), ("\\frac{1}{5}\\sin 5x - \\frac{1}{2}e^{-2x} + C", "sign", "Here the inside coefficient is $-2$, so the sign changes.")])])
def _(f, s, a, sa, bad):
    return E(f"Find $\\int {f}\\,dx$.", f"${a}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"The inside functions are linear, so integrate the outside and divide by the coefficient of $x$: ${a}$. Differentiate it to check.", "What must you divide by because of the number in front of $x$?", [same(f"diff({sa}, x)", s)])


@J.kind("reverse", 1, [(3, 2, 5), (2, -7, 6), (4, 1, 3)])
def _(m, c, n):
    k = m * n
    g = "x" if m == 2 else f"x^{m - 1}"
    return E(f"It is given that $\\int k{g}(x^{m} {sg(c)})^{n - 1}\\,dx = (x^{m} {sg(c)})^{n} + C$. Find the value of the constant $k$.", M(k),
             [(M(n), "inner"), (M(m), "arith", f"The power ${n}$ also comes in front."), (M(Q(1, k)), "arith", "Differentiate the right side. Its factor is $k$, not $\\frac{1}{k}$."), (M(m + n), "arith", "The two factors are multiplied, not added.")],
             f"Differentiate the right side: ${n}(x^{m} {sg(c)})^{n - 1} \\cdot {m}{g} = {k}{g}(x^{m} {sg(c)})^{n - 1}$. So $k = {k}$.",
             "Integration is the reverse of differentiation. Differentiate the right side.", [same(f"diff((x**{m}+({c}))**{n}, x)", f"{k}*x**{m - 1}*(x**{m}+({c}))**{n - 1}")])


@J.kind("direct", 2, [
    ("\\frac{6x}{x^2 + 4}", "6*x/(x**2+4)", "3\\ln(x^2 + 4) + C", "3*log(x**2+4)", [("6\\ln(x^2 + 4) + C", "arith", "The derivative of $x^2 + 4$ is $2x$, so $6x$ is $3$ times it."), ("\\ln(x^2 + 4) + C", "arith", "The factor $3$ is missing."), ("3x^2\\ln(x^2 + 4) + C", "arith", "The factor $6x$ is used by $du$. It is not integrated separately.")], "x^2 + 4", "Then $\\frac{du}{dx} = 2x$, so $6x\\,dx = 3\\,du$ and the integral is $\\int \\frac{3}{u}\\,du$."),
    ("\\cos x\\,e^{\\sin x}", "cos(x)*exp(sin(x))", "e^{\\sin x} + C", "exp(sin(x))", [("\\sin x\\,e^{\\sin x} + C", "arith", "The factor $\\cos x$ is used by $du$. It is not integrated separately."), ("e^{\\cos x} + C", "arith", "The exponent stays the same."), ("-e^{\\sin x} + C", "sign", "The derivative of $\\sin x$ is $+\\cos x$.")], "\\sin x", "Then $\\frac{du}{dx} = \\cos x$, so $\\cos x\\,dx = du$ and the integral is $\\int e^u\\,du$."),
    ("x^2\\sqrt{x^3 + 1}", "x**2*sqrt(x**3+1)", "\\frac{2}{9}(x^3 + 1)^{3/2} + C", "2*(x**3+1)**Rational(3,2)/9", [("\\frac{2}{3}(x^3 + 1)^{3/2} + C", "inner", "The derivative of $x^3 + 1$ is $3x^2$, so you must also divide by $3$."), ("\\frac{1}{3}(x^3 + 1)^{3/2} + C", "not-divided"), ("\\frac{1}{2}(x^3 + 1)^{3/2} + C", "arith", "Dividing by $\\frac{3}{2}$ gives the factor $\\frac{2}{3}$.")], "x^3 + 1", "Then $\\frac{du}{dx} = 3x^2$, so $x^2\\,dx = \\frac{1}{3}\\,du$ and the integral is $\\int \\frac{1}{3}u^{1/2}\\,du$.")])
def _(f, s, a, sa, bad, u, st):
    return E(f"Find $\\int {f}\\,dx$" + (" for $x > 0$." if "sqrt" in f else "."), f"${a}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"Let $u = {u}$. {st} The result is ${a}$.", "Which part of the expression is, up to a number, the derivative of another part?", [same(f"diff({sa}, x)", s)])


@J.kind("multi-step", 2, [
    ("4\\sin 2x", "4*sin(2*x)", "f\\left(\\frac{\\pi}{2}\\right) = 5", "pi/2", 5, "-2\\cos 2x", "-2*cos(2*x)", 3, [("-2\\cos 2x + 5", "arith", "The value $5$ is not the constant itself. Put $x = \\frac{\\pi}{2}$ into the integral."), ("2\\cos 2x + 7", "sign", "The integral of sine is minus cosine."), ("-4\\cos 2x + 1", "inner-divide")]),
    ("6\\cos 3x", "6*cos(3*x)", "f\\left(\\frac{\\pi}{6}\\right) = 1", "pi/6", 1, "2\\sin 3x", "2*sin(3*x)", -1, [("2\\sin 3x + 1", "arith", "The value $1$ is not the constant itself. Put $x = \\frac{\\pi}{6}$ into the integral."), ("6\\sin 3x - 5", "inner-divide"), ("-2\\sin 3x + 3", "sign", "The integral of cosine is plus sine.")]),
    ("6e^{2x}", "6*exp(2*x)", "f(0) = 1", "0", 1, "3e^{2x}", "3*exp(2*x)", -2, [("3e^{2x} + 1", "arith", "At $x = 0$ the exponential is $1$, not $0$."), ("6e^{2x} - 5", "inner-divide"), ("12e^{2x} - 11", "differentiated")])])
def _(d, sd, cond, a, v, f, s, c, bad):
    return E(f"A function $f$ has $f'(x) = {d}$ and ${cond}$. Find $f(x)$.", f"$f(x) = {f} {sg(c)}$", [(f"$f(x) = {b[0]}$", *b[1:]) for b in bad],
             f"$f(x) = {f} + C$. The condition ${cond}$ gives $C = {c}$. So $f(x) = {f} {sg(c)}$.", "Integrate, then use the condition to find $C$.", [same(f"diff({s}, x)", sd), same(f"({s}+({c})).subs(x, {a})", str(v))])


@J.kind("find-the-mistake", 2, [("Ola", 2, 1, 4, 3), ("Ben", 3, 2, 21, 4), ("Chloe", 4, 5, 20, 3)])
def _(who, a, v, x1, r):
    g = lambda q: f"${v} + {q}$"
    full = a * x1 + 1
    assert r ** a == full
    return E(f"A function $f$ has $f'(x) = \\frac{{1}}{{{a}x + 1}}$ for $x \\ge 0$, and $f(0) = {v}$. {who} writes $f(x) = \\ln({a}x + 1) + {v}$, but this is not correct. Find the correct exact value of $f({x1})$ in the form $p + \\ln q$, where $p$ and $q$ are integers.", g(f"\\ln {r}"),
             [(g(f"\\ln {full}"), "inner-divide", f"That is {who}'s formula. The integral must be divided by ${a}$."), (f"$\\ln {r}$", "no-constant"), (g(f"\\ln {full * a}"), "arith", "The factor from the inside must divide the logarithm.")],
             f"$f(x) = \\frac{{1}}{{{a}}}\\ln({a}x + 1) + {v}$. So $f({x1}) = {v} + \\frac{{1}}{{{a}}}\\ln {full} = {v} + \\ln {full}^{{1/{a}}} = {v} + \\ln {r}$.",
             f"Differentiate $\\ln({a}x + 1)$ and compare it with $f'(x)$.", [same(f"integrate(1/({a}*x+1), (x, 0, {x1}))", f"log({r})")])


@J.kind("multi-step", 3, [
    ("\\frac{d}{dx}(x\\ln x) = \\ln x + 1", "x*log(x)", "log(x)+1", "\\int \\ln x\\,dx$ for $x > 0", "x\\ln x - x + C", "x*log(x)-x", "log(x)", [("x\\ln x + C", "one-part", "Its derivative is $\\ln x + 1$, which is $1$ too much."), ("\\frac{1}{x} + C", "differentiated"), ("x\\ln x + x + C", "sign", "The extra $1$ must be taken away, not added.")], "$\\ln x = \\frac{d}{dx}(x\\ln x) - 1$"),
    ("\\frac{d}{dx}(xe^x) = xe^x + e^x", "x*exp(x)", "x*exp(x)+exp(x)", "\\int xe^x\\,dx", "xe^x - e^x + C", "x*exp(x)-exp(x)", "x*exp(x)", [("xe^x + C", "one-part", "Its derivative has the extra term $e^x$."), ("\\frac{x^2}{2}e^x + C", "arith", "The integral of a product is not the product of the integrals."), ("xe^x + e^x + C", "sign", "The extra term must be taken away, not added.")], "$xe^x = \\frac{d}{dx}(xe^x) - e^x$"),
    ("\\frac{d}{dx}(x\\sin x) = x\\cos x + \\sin x", "x*sin(x)", "x*cos(x)+sin(x)", "\\int x\\cos x\\,dx", "x\\sin x + \\cos x + C", "x*sin(x)+cos(x)", "x*cos(x)", [("x\\sin x + C", "one-part", "Its derivative has the extra term $\\sin x$."), ("x\\sin x - \\cos x + C", "sign", "The integral of $-\\sin x$ is $+\\cos x$."), ("\\frac{x^2}{2}\\sin x + C", "arith", "The integral of a product is not the product of the integrals.")], "$x\\cos x = \\frac{d}{dx}(x\\sin x) - \\sin x$")])
def _(giv, s0, s1, ask, a, sa, s, bad, rw):
    return E(f"It is given that ${giv}$. Hence find ${ask}$.", f"${a}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"The given result can be written as {rw}. Integrate both sides: ${a}$.", "Rearrange the given result so that the function you must integrate stands alone.", [same(f"diff({s0}, x)", s1), same(f"diff({sa}, x)", s)])


# ---------------------------------------------------------------- K
K = Part("K", 3, "Definite integrals and areas", "Find where graphs cross first. Then decide what is above.",
         "Evaluate definite integrals exactly and find areas below the axis and between two graphs.",
         "$\\int_a^b f(x)\\,dx = F(b) - F(a)$. Split an area where the graph crosses the $x$-axis. Between graphs integrate upper minus lower.")


@K.kind("direct", 1, [
    ("\\int_0^{\\ln 3} e^{2x}\\,dx", "exp(2*x)", "0", "log(3)", "4", "4", "\\frac{1}{2}e^{2x}", "\\frac{1}{2}(9 - 1)", [("8", "inner-divide"), ("\\frac{9}{2}", "arith", "At the lower limit $e^0 = 1$, not $0$."), ("1", "arith", "$e^{2\\ln 3} = 3^2 = 9$, not $3$.")]),
    ("\\int_0^{\\pi/6} \\cos 3x\\,dx", "cos(3*x)", "0", "pi/6", "\\frac{1}{3}", "Rational(1,3)", "\\frac{1}{3}\\sin 3x", "\\frac{1}{3}(1 - 0)", [("1", "inner-divide"), ("-\\frac{1}{3}", "sign", "The integral of cosine is plus sine."), ("3", "arith", "Divide by the inside coefficient. Do not multiply.")]),
    ("\\int_1^{4} \\frac{3}{\\sqrt{x}}\\,dx", "3/sqrt(x)", "1", "4", "6", "6", "6\\sqrt{x}", "12 - 6", [("3", "not-divided", "Dividing by the new power $\\frac{1}{2}$ gives the factor $2$."), ("18", "sign", "Subtract the value at the lower limit."), ("12", "one-part", "The value at the lower limit is not $0$. Subtract it.")])])
def _(i, s, a, b, v, sv, F0, w, bad):
    return E(f"Find the exact value of ${i}$.", f"${v}$", [(f"${q[0]}$", *q[1:]) for q in bad],
             f"An antiderivative is ${F0}$. Upper limit minus lower limit: ${w} = {v}$.", "Find an antiderivative, then subtract its value at the lower limit.", [same(f"integrate({s}, (x, {a}, {b}))", sv)])


@K.kind("figure", 2, [([1, 0, -4, 0], -2, 0, 2, (-6, 6), 1), ([1, -1, -2, 0], -1, 0, 2, (-6, 6), 1), ([1, 0, -4], 0, 2, 3, (-5, 6), 1)])
def _(c, a, z, b, yr, ys):
    d = len(c)
    f = lambda x: float(ev(c, Q(x).limit_denominator(10 ** 6)))
    G_ = [Q(q, d - i) for i, q in enumerate(c)] + [0]
    p, q = ev(G_, z) - ev(G_, a), ev(G_, b) - ev(G_, z)
    v = abs(p) + abs(q)
    lim = f" from $x = {a}$ to $x = {b}$"
    return E(f"The diagram shows the curve $y = {pl(c)}$. Find the exact total area of the two shaded regions between the curve and the $x$-axis,{lim}.", M(v),
             [(M(p + q), "signed-area"), (M(max(abs(p), abs(q))), "one-part", "That is the area of one region only."), (M(min(p, q)), "one-part", "That is the integral over the region below the axis only.")],
             f"Between these limits the curve crosses the $x$-axis at $x = {z}$. The integrals over the two parts are ${rat(p)}$ and ${rat(q)}$. The total area is ${rat(abs(p))} + {rat(abs(q))} = {rat(v)}$.",
             "Integrate over each region separately and use positive areas.", [f"Eq(Abs(integrate({ps(c)}, (x, {a}, {z}))) + Abs(integrate({ps(c)}, (x, {z}, {b}))), {S(v)})", f"Eq({ps(c)}.subs(x, {z}), 0)"],
             fig=gr([curve(f, (-4, 4), yr, 160)], x=(-4, 4), y=yr, yStep=ys, regions=[between(f, zero, a, z), between(f, zero, z, b)]))


@K.kind("figure", 2, [
    ("6x - x^2", "2x", "6*x-x**2", "2*x", lambda x: 6 * x - x * x, lambda x: 2 * x, 0, 4, (0, 7), (0, 10), Q(32, 3)),
    ("\\sqrt{x}", "\\frac{1}{2}x", "sqrt(x)", "x/2", lambda x: math.sqrt(max(x, 0)), lambda x: x / 2, 0, 4, (0, 6), (0, 4), Q(4, 3)),
    ("2 - x", "x^2 - 4", "2-x", "x**2-4", lambda x: 2 - x, lambda x: x * x - 4, -3, 2, (-6, 6), (-6, 6), Q(125, 6))])
def _(t, u, s, w, f, g, a, b, xr, yr, v):
    x = sp.Symbol("x")
    up = sp.integrate(sp.sympify(s), (x, a, b))
    lo = sp.integrate(sp.sympify(w), (x, a, b))
    return E(f"The shaded region is enclosed by the graphs of $y = {t}$ and $y = {u}$. Find its exact area.", M(v),
             [(M(up), "one-part", f"That is the integral of the upper graph only. Subtract the integral of $y = {u}$."), (M(abs(lo)), "one-part", "That comes from the lower graph only."), (M(up + lo), "sign", "Subtract the lower graph. Do not add it.")],
             f"The graphs meet at $x = {a}$ and $x = {b}$, and $y = {t}$ is above between them. The area is $\\int_{{{a}}}^{{{b}}} \\left({t} - {'(' + u + ')' if ' ' in u else u}\\right)dx = {rat(v)}$.",
             "Find where the graphs meet. Then integrate upper minus lower.", [f"Eq(integrate({s}-({w}), (x, {a}, {b})), {S(v)})", f"Eq(({s}-({w})).subs(x, {a}), 0)", f"Eq(({s}-({w})).subs(x, {b}), 0)"],
             fig=gr([curve(f, xr, yr, 200), curve(g, xr, yr, 200)], x=xr, y=yr, regions=[between(f, g, a, b)]))


@K.kind("reverse", 2, [(2, 3, 27, 3), (3, 2, 16, 4), (5, 4, 16, 2)])
def _(a, n, L, r):
    return E(f"It is given that $\\int_{a}^k \\frac{{{n}}}{{x}}\\,dx = \\ln {L}$, where $k > {a}$. Find the value of $k$.", M(a * r),
             [(M(r), "halfway", f"That is $\\frac{{k}}{{{a}}}$, not $k$."), (M(a * L), "arith", f"The factor ${n}$ becomes a power inside the logarithm."), (M(a + r), "arith", f"$\\ln k - \\ln {a}$ is $\\ln\\frac{{k}}{{{a}}}$, so multiply by ${a}$ at the end."), (M(Q(L, n) + a), "arith")],
             f"${n}(\\ln k - \\ln {a}) = \\ln {L}$, so $\\left(\\frac{{k}}{{{a}}}\\right)^{n} = {L}$. Then $\\frac{{k}}{{{a}}} = {r}$ and $k = {a * r}$.",
             "Write the left side as one logarithm.", [near(f"{n}*log({a * r})-{n}*log({a})-log({L})", "0", "0.000000001"), f"Eq(Rational({a * r},{a})**{n}, {L})"])


@K.kind("conceptual", 2, [(2, 6, 10, 2, 1, 1), (1, 4, 7, 3, 2, 1), (0, 5, 12, -4, -1, 2)])
def _(p, q, A_, h, c, m):
    v = m * A_ + c * (q - p)
    e = f"{'' if m == 1 else m}f({fx(h)}) {sg(c)}"
    return E(f"It is given that $\\int_{{{p}}}^{{{q}}} f(x)\\,dx = {A_}$. Find $\\int_{{{p + h}}}^{{{q + h}}} \\left({e}\\right)dx$.", M(v),
             [(M(m * A_ + c), "arith", f"The integral of the constant ${c}$ over an interval of length ${q - p}$ is ${c * (q - p)}$."), (M(m * A_), "one-part", "The constant also has an integral."), (M(m * (A_ + h) + c * (q - p)), "arith", f"The graph and the interval both move by ${abs(h)}$, so this part of the area does not change."), (M(A_ + 2 * c * (q - p)), "arith")],
             f"The graph of $y = f({fx(h)})$ is the graph of $f$ moved ${abs(h)}$ to the {'right' if h > 0 else 'left'}, and the interval moves with it, so its integral is still ${A_}$. " + (f"The factor ${m}$ makes it ${m * A_}$. " if m > 1 else "") + f"The constant adds ${c} \\cdot {q - p} = {c * (q - p)}$. The result is ${v}$.",
             f"How does the graph of $y = f({fx(h)})$ come from the graph of $y = f(x)$?", [f"Eq(integrate({m}*(Rational({A_},{q - p})+(x-({h}))-Rational({p + q},2))+({c}), (x, {p + h}, {q + h})), {v})"])


@K.kind("figure", 3, [(1, 9, 6, 10, 6, 1), (2, 18, 24, 20, 12, 2), (4, 16, 16, 20, 4, 2)])
def _(a, b, n, xm, ym, st):
    k = math.isqrt(a * b)
    f = lambda x: n / x if x > 0 else None
    ka = "k" if a == 1 else f"\\frac{{k}}{{{a}}}"
    la = "\\ln k" if a == 1 else f"\\ln\\frac{{k}}{{{a}}}"
    return E(f"The shaded region lies under the curve $y = \\frac{{{n}}}{{x}}$ between $x = {a}$ and $x = {b}$. The vertical line $x = k$ divides it into two parts of equal area. Find the value of $k$.", M(k),
             [(M(Q(a + b, 2)), "straight-line", "That halves the width. The curve is higher on the left, so the line must be nearer to the left end."), (M(Q(b - a, 2)), "arith", "That is half of the width of the region."), (M(k * k), "halfway", "That is $k^2$."), (M(k + a), "arith")],
             f"${n}{la} = {n}\\ln\\frac{{{b}}}{{k}}$, so ${ka} = \\frac{{{b}}}{{k}}$. Then $k^2 = {a * b}$ and $k = {k}$.",
             "Write both areas with logarithms and make them equal.", [f"Eq(Rational({k},{a}), Rational({b},{k}))"],
             fig=gr([curve(f, (0.2, xm), (0, ym), 300)], x=(0, xm), y=(0, ym), xStep=st, yStep=st if ym > 6 else 1, regions=[between(f, zero, a, b)]))


@K.kind("figure", 3, [("4 - x^2", "e^x", "4-x**2", "exp(x)", lambda x: 4 - x * x, math.exp, (-2, -1), (1, 2), (-4, 4), (-2, 6)), ("3\\ln x", "x - 1", "3*log(x)", "x-1", lambda x: 3 * math.log(x) if x > 0 else None, lambda x: x - 1, (0.9, 1.2), (5, 7), (0, 8), (-1, 7)), ("2\\cos x", "x^2", "2*cos(x)", "x**2", lambda x: 2 * math.cos(x), lambda x: x * x, (-2, 0), (0, 2), (-4, 4), (-3, 5))])
def _(t, u, s, w, f, g, l, r, xr, yr):
    def root(a, b):
        fa = f(a) - g(a)
        for _ in range(80):
            m = (a + b) / 2
            if (f(m) - g(m)) * fa > 0:
                a = m
            else:
                b = m
        return a
    a, b = root(*l), root(*r)
    if abs(a - 1) < 1e-6:
        a = 1.0
    N = 20000
    I = lambda h: sum(h(a + (i + .5) * (b - a) / N) for i in range(N)) * (b - a) / N
    v = I(lambda x: f(x) - g(x))
    k = sf(v)
    rad = " Use radians." if "cos" in t else ""
    return E(f"The shaded region is enclosed by the graphs of $y = {t}$ and $y = {u}$.{rad} Use your calculator to find its area, correct to $3$ significant figures.", f"${k}$",
             [(f"${sf(I(f))}$", "one-part", "That is the integral of the upper graph only."), (f"${sf(I(g))}$", "one-part", "That is the integral of the lower graph only."), (f"${sf(I(f) + I(g))}$", "sign", "Subtract the lower graph. Do not add it."), (f"${sf(b - a)}$", "halfway", "That is the width of the region.")],
             f"The calculator gives the common points at $x {"= 1" if abs(a - 1) < 1e-6 else "\\approx " + sf(a)}$ and $x \\approx {sf(b)}$. Store these values. The area is the integral of ${t} - {'(' + u + ')' if ' ' in u else u}$ between them, which is about ${k}$.",
             "Find the two common points first, and use the unrounded values as limits.", [f"Abs(N(Integral({s}-({w}), (x, {a:.9f}, {b:.9f}))) - {v:.6f}) < Rational(1,1000)", f"Abs({v:.6f} - {k}) < 5*10**({-3 + math.ceil(math.log10(v))})/10"],
             fig=gr([curve(f, (.05 if "ln" in t else xr[0], xr[1]), yr, 200), curve(g, xr, yr, 200)], x=xr, y=yr, regions=[between(f, g, a, b)]))


# ---------------------------------------------------------------- L
L_ = Part("L", 3, "Exam-style problems", "Each problem joins two or three ideas. Plan the steps before you calculate.",
          "Combine derivatives, integrals, graphs and motion in one longer problem.",
          "Write down what each condition says about $f$, $f'$, $f''$ or an integral. Then solve the equations.")


@L_.kind("figure", 2, [(Q(1), 3, (-1, 5), (-1, 10)), (Q(3, 4), 2, (-1, 4), (-1, 6)), (Q(1, 2), 4, (-1, 6), (-1, 10))])
def _(c, a, xr, yr):
    f = lambda x: float(c) * x * x
    v = c * a ** 3 / 12
    m = 2 * c * a
    y0 = c * a * a
    cx = "" if c == 1 else rat(c)
    reg = [(round(a * i / 40, 4), round(f(a * i / 40), 4)) for i in range(41)] + [(a / 2, 0)]
    return E(f"The line $L$ is the tangent to the curve $y = {cx}x^2$ at the point $P({a},\\ {rat(y0)})$. The shaded region is enclosed by the curve, the line $L$ and the $x$-axis. Find its exact area.", M(v),
             [(M(c * a ** 3 / 3), "halfway", "That is the whole area under the curve. Take away the triangle under the tangent."), (M(c * a ** 3 / 4), "one-part", "That is the area of the triangle under the tangent."), (M(c * a ** 3 * Q(7, 12)), "sign", "The triangle must be subtracted, not added."), (M(c * a ** 3 / 6), "arith")],
             f"At $P$ the gradient is ${rat(m)}$, so $L$ is $y = {lin(m, y0 - m * a)}$ and meets the $x$-axis at $x = {rat(Q(a, 2))}$. Area under the curve: $\\int_0^{a} {cx}x^2\\,dx = {rat(c * a ** 3 / 3)}$. Area of the triangle under $L$: ${rat(c * a ** 3 / 4)}$. The difference is ${rat(v)}$.",
             "Find where the tangent meets the $x$-axis. Then compare two areas.", [f"Eq(integrate({S(c)}*x**2, (x, 0, {a})) - integrate({S(m)}*x-({S(m * a - y0)}), (x, Rational({a},2), {a})), {S(v)})"],
             fig=gr([curve(f, xr, yr, 200)], x=xr, y=yr, yStep=1 if yr[1] < 12 else 2, lines=[(m, y0 - m * a)], points=[(a, float(y0), "P")], regions=[reg]))


@L_.kind("figure", 2, [(4, 2, 3, 1), (2, 4, -3, 5), (4, 4, Q(9, 4), -1)])
def _(p, w, s, c):
    s = Q(s)
    f = lambda x: float(s) / p * x * (p - x) if x <= p else -float(s) / w * (x - p) * (p + w - x)
    A1, A2 = abs(s) * p * p / 6, abs(s) * w * w / 6
    end = c + (A1 - A2 if s > 0 else A2 - A1)
    v = c + A1 if s > 0 else end
    assert v == max(c, end, c + (A1 if s > 0 else -A1))
    q = p + w
    first, second = ("above", "below") if s > 0 else ("below", "above")
    bad = [(M(A1 if s > 0 else A2), "one-part", "That is only one of the areas."), (M(c + A1 + A2), "signed-area", f"Where $f'(x) < 0$ the function decreases, so that area is subtracted."), (M(end) if s > 0 else M(c + A2), "arith", f"That is $f({q})$. The function is greater earlier." if s > 0 else f"The function first decreases, from $x = 0$ to $x = {p}$."), (M(A1 + A2), "arith")]
    return E(f"The diagram shows the graph of $y = f'(x)$ for $0 \\le x \\le {q}$. The region {first} the $x$-axis from $x = 0$ to $x = {p}$ has area ${rat(A1)}$. The region {second} the $x$-axis from $x = {p}$ to $x = {q}$ has area ${rat(A2)}$. Given that $f(0) = {c}$, find the greatest value of $f(x)$ on this interval.", M(v), bad,
             (f"$f$ increases until $x = {p}$ and then decreases, so the greatest value is $f({p}) = {c} + {rat(A1)} = {rat(v)}$." if s > 0 else f"$f$ decreases until $x = {p}$ and then increases. $f({p}) = {c} - {rat(A1)} = {rat(c - A1)}$ and $f({q}) = {rat(c - A1)} + {rat(A2)} = {rat(end)}$. This is greater than $f(0) = {c}$."),
             "An area between the graph of $f'$ and the $x$-axis is a change in $f$.", [f"Eq(Max({c}, {c}+({S(A1 if s > 0 else -A1)}), {S(end)}), {S(v)})", f"Eq(integrate(({S(s)})/{p}*x*({p}-x), (x, 0, {p})), {S(A1 if s > 0 else -A1)})"],
             fig=gr([curve(f, (0, q), (-4, 4), 240)], x=(0, max(q, 6)), y=(-4, 4)))


@L_.kind("multi-step", 2, [("e^x\\sin x", "exp(x)*sin(x)", "maximum", "\\frac{3\\pi}{4}", "3*pi/4", "e^x(\\sin x + \\cos x)", "\\tan x = -1", ["\\frac{7\\pi}{4}", "\\frac{\\pi}{4}", "\\frac{\\pi}{2}"]), ("e^{-x}\\sin x", "exp(-x)*sin(x)", "maximum", "\\frac{\\pi}{4}", "pi/4", "e^{-x}(\\cos x - \\sin x)", "\\tan x = 1", ["\\frac{5\\pi}{4}", "\\frac{3\\pi}{4}", "\\frac{\\pi}{2}"]), ("e^x\\cos x", "exp(x)*cos(x)", "minimum", "\\frac{5\\pi}{4}", "5*pi/4", "e^x(\\cos x - \\sin x)", "\\tan x = 1", ["\\frac{\\pi}{4}", "\\frac{3\\pi}{4}", "\\pi"])])
def _(f, s, w, a, sa, d, eq, bad):
    return E(f"Let $f(x) = {f}$ for $0 < x < 2\\pi$. Find the exact $x$-coordinate of the local {w} of $f$.", f"${a}$",
             [(f"${bad[0]}$", "reversed", f"There $f'(x) = 0$ too, but it is a local {'minimum' if w == 'maximum' else 'maximum'}. Check the sign of $f'$ or $f''$."), (f"${bad[1]}$", "sign", f"Check the sign in the equation ${eq}$."), (f"${bad[2]}$", "arith", "That is where the trigonometric factor alone has its turning point. The exponential factor changes it.")],
             f"$f'(x) = {d}$, and the exponential is never $0$, so ${eq}$. This has two solutions in the interval. $f'$ changes from {'positive to negative' if w == 'maximum' else 'negative to positive'} at $x = {a}$.",
             "Use the product rule and divide by the exponential.", [same(f"diff({s}, x).subs(x, {sa})", "0"), f"N(diff({s}, x, 2).subs(x, {sa})) {'<' if w == 'maximum' else '>'} 0"])


@L_.kind("multi-step", 3, [
    ("\\ln x", "log(x)", "E", "\\frac{1}{e}x", "exp(-1)", "\\frac{\\ln a}{a} = \\frac{1}{a}", "a = e", [("y = x - 1", "arith", "That is the tangent at $x = 1$. It does not pass through the origin."), ("y = ex", "arith", "The gradient of the tangent is $\\frac{1}{a}$ with $a = e$."), ("y = x", "arith", "This line does not meet the curve.")]),
    ("e^{2x}", "exp(2*x)", "Rational(1,2)", "2ex", "2*E", "\\frac{e^{2a}}{a} = 2e^{2a}", "a = \\frac{1}{2}", [("y = 2x", "arith", "The gradient $2$ belongs to $x = 0$, where the tangent does not pass through the origin."), ("y = ex", "inner"), ("y = 2x + 1", "arith", "That is the tangent at $x = 0$. It does not pass through the origin.")]),
    ("\\sqrt{x - 4}", "sqrt(x-4)", "8", "\\frac{1}{4}x", "Rational(1,4)", "\\frac{\\sqrt{a - 4}}{a} = \\frac{1}{2\\sqrt{a - 4}}", "a = 8", [("y = \\frac{1}{2}x", "arith", "Solve $2(a - 4) = a$ again and put the result into the derivative."), ("y = 4x", "arith", "The reciprocal of the gradient was taken."), ("y = \\frac{1}{8}x", "arith", "The gradient is not $\\frac{1}{a}$ here.")])])
def _(f, s, a, g, sg_, e, sol, bad):
    return E(f"A line through the origin is a tangent to the curve $y = {f}$. Find the equation of this line. Give the answer in the form $y = mx$, where $m$ is exact.", f"$y = {g}$", [(f"${b[0]}$", *b[1:]) for b in bad],
             f"Let the tangent touch the curve at $x = a$. The line joins the origin to this point, so its gradient is also $\\frac{{y}}{{x}}$: ${e}$. This gives ${sol}$, and the line is $y = {g}$.",
             "Call the point of contact $x = a$. Write the gradient in two ways.", [same(f"diff({s}, x).subs(x, {a})", sg_), same(f"({s}).subs(x, {a})", f"({sg_})*({a})")])


@L_.kind("reverse", 3, [("e^x - kx", "exp(x)-k*x", "e", "E", "1", "\\ln k", "k - k\\ln k", ["1", "\\frac{1}{e}", "e^2"]), ("e^{3x} - kx", "exp(3*x)-k*x", "3e", "3*E", "Rational(1,3)", "\\frac{1}{3}\\ln\\frac{k}{3}", "\\frac{k}{3} - \\frac{k}{3}\\ln\\frac{k}{3}", ["3", "e", "\\frac{e}{3}"]), ("x^2 - k\\ln x", "x**2-k*log(x)", "2e", "2*E", "sqrt(E)", "\\sqrt{\\frac{k}{2}}", "\\frac{k}{2} - \\frac{k}{2}\\ln\\frac{k}{2}", ["2", "e", "\\frac{e}{2}"])])
def _(f, s, v, sv, x0, xm, mn, bad):
    dom = " for $x > 0$," if "ln x" in f else ","
    return E(f"The curve $y = {f}${dom} where $k$ is a positive constant, has its minimum point on the $x$-axis. Find the exact value of $k$.", f"${v}$",
             [(f"${bad[0]}$", "arith", "With this value the logarithm in the minimum value is $0$, but the minimum value is not."), (f"${bad[1]}$", "arith", "Solve the equation for the minimum value again. The logarithm must equal $1$."), (f"${bad[2]}$", "arith", "Put this value into the equation of the curve and check the minimum.")],
             f"$\\frac{{dy}}{{dx}} = 0$ at $x = {xm}$. The minimum value is ${mn}$. It is $0$ when the logarithm equals $1$, so $k = {v}$.",
             "Write the minimum value in terms of $k$ and make it equal to $0$.", [same(f"({s}).subs(k, {sv}).subs(x, {x0})", "0"), same(f"diff(({s}).subs(k, {sv}), x).subs(x, {x0})", "0")])


@L_.kind("conceptual", 3, [1, 2, 3])
def _(n):
    xn = "x" if n == 1 else f"x^{n}"
    nn = "" if n == 1 else n
    top = "e" if n == 1 else f"e^{{1/{n}}}"
    bad = [(f"${top}$", "x-for-value", "That is the $x$-coordinate of the maximum, not the greatest value."), (f"${nn}e$", "arith", "That is the reciprocal of the greatest value."), ("$0$", "arith", "For large $x$ the quotient approaches $0$, but it is greater before that.")]
    bad += [("$\\frac{1}{e}$", "arith", f"The logarithm at the maximum is $\\frac{{1}}{{{n}}}$, not $1$.")] if n > 1 else [("$1$", "halfway", "That is $\\ln e$. It must still be divided by $x = e$.")]
    return E(f"By considering the greatest value of $\\frac{{\\ln x}}{{{xn}}}$, find the least value of $k$ for which $\\ln x \\le k{xn}$ for all $x > 0$. Give the exact value.", f"$\\frac{{1}}{{{nn}e}}$", bad,
             f"The condition is $k \\ge \\frac{{\\ln x}}{{{xn}}}$ for all $x > 0$. The derivative of this quotient is $\\frac{{1 - {nn}\\ln x}}{{x^{n + 1}}}$, which is $0$ at $x = {top}$ and changes from positive to negative. The greatest value is $\\frac{{1}}{{{nn}e}}$, so this is the least $k$.",
             "The number $k$ must be at least as big as the greatest value of the quotient.", [same(f"diff(log(x)/x**{n}, x).subs(x, exp(Rational(1,{n})))", "0"), same(f"(log(x)/x**{n}).subs(x, exp(Rational(1,{n})))", f"exp(-1)/{n}")])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Take your time. A clear picture or one good idea saves a page of algebra.",
         "Solve unfamiliar problems with derivatives, integrals and graphs.",
         "Look for symmetry, name an unknown number with a letter, or read an integral as an area.")


@X.kind("multi-step", 4, [(1, 2), (3, 1), (Q(1, 4), 4)])
def _(a, p):
    a = Q(a)
    y = -1 / (4 * a)
    q = -1 / (4 * a * a * p)
    ax = "" if a == 1 else rat(a)
    return E(f"The tangents to the curve $y = {ax}x^2$ at the points $A$ and $B$ are perpendicular. The $x$-coordinate of $A$ is ${p}$. Find the $y$-coordinate of the point where the two tangents meet.", M(y),
             [(M((p + q) / 2), "x-for-value", "That is the $x$-coordinate of the common point."), (M(q), "halfway", "That is the $x$-coordinate of $B$."), (M(-y), "sign", f"The tangents meet below the $x$-axis. Put $x = {rat((p + q) / 2)}$ into one of their equations again."), (M(a * q * q), "halfway", "That is the $y$-coordinate of $B$.")],
             f"The gradient at $A$ is ${rat(2 * a * p)}$, so at $B$ it is ${rat(2 * a * q)}$ and $B$ has $x = {rat(q)}$. The tangents are $y = {lin(2 * a * p, -a * p * p)}$ and $y = {lin(2 * a * q, -a * q * q)}$. They meet where $y = {rat(y)}$.",
             "Find the $x$-coordinate of $B$ from the two gradients. Then write both tangents.", [f"Eq(4*({S(a)})**2*{p}*({S(q)}), -1)", f"Eq(({S(2 * a * p)}*x-({S(a * p * p)})).subs(x, solve({S(2 * a * p)}*x-({S(a * p * p)})-({S(2 * a * q)}*x-({S(a * q * q)})), x)[0]), {S(y)})"])


@X.kind("conceptual", 4, [("3x^2 + ", "3*x**2", 2, 1), ("2x + ", "2*x", 3, 1), ("6x^2 - ", "6*x**2", 1, -1)])
def _(t, s, b, sgn):
    x = sp.Symbol("x")
    I = sp.integrate(sp.sympify(s), (x, 0, b))
    A_ = Q(I) / (1 - sgn * b)
    return E(f"A function $f$ satisfies $f(x) = {t}\\int_0^{b} f(t)\\,dt$ for every $x$. Find the value of $\\int_0^{b} f(t)\\,dt$.", M(A_),
             [(M(I), "one-part", "That is the integral of the first term only. The number you are looking for also appears on the right side."), (M(-A_), "sign", f"Solve $A = {rat(I)} {'+' if sgn > 0 else '-'} {'' if b == 1 else b}A$ again and check the sign of $A$."), (M(sp.sympify(s).subs(x, b) + sgn * A_), "halfway", f"That is $f({b})$.")] + ([(M(I / (1 + b)), "arith", "When the integral moves to the left side, its sign changes.")] if sgn > 0 else []),
             f"The integral is a number, say $A$. Then $f(x) = {t}A$. Integrate from $0$ to ${b}$: $A = {rat(I)} {'+' if sgn > 0 else '-'} {'' if b == 1 else b}A$. So $A = {rat(A_)}$.",
             "A definite integral is a number. Call it $A$ and integrate both sides.", [f"Eq(integrate({s}+({sgn})*({S(A_)}), (x, 0, {b})), {S(A_)})"])


@X.kind("figure", 4, [(1, 2, 4, 7, 12), (0, 1, 3, 7, 10), (2, 1, 6, 5, 13)])
def _(a, c, b, d, I):
    m = Q(d - c, b - a)
    k = (Q((c + d) * (b - a), 2) - I) * 6 / Q(b - a) ** 3
    assert m > abs(k) * (b - a)
    f = lambda x: c + float(m) * (x - a) - float(k) * (x - a) * (b - x)
    v = b * d - a * c - I
    return E(f"The diagram shows the graph of an increasing function $f$ with $f({a}) = {c}$ and $f({b}) = {d}$. It is given that $\\int_{{{a}}}^{{{b}}} f(x)\\,dx = {I}$. Find $\\int_{{{c}}}^{{{d}}} f^{{-1}}(x)\\,dx$.", M(v),
             [(M(I), "arith", "The graphs of $f$ and $f^{-1}$ are reflections of each other, but these two areas are measured to different axes."), (f"$\\frac{{1}}{{{I}}}$", "arith", "The inverse function is not the reciprocal."), (M(b * d - I) if a * c else M(b * d + I), "one-part" if a * c else "sign", f"The small rectangle with sides ${a}$ and ${c}$ must be taken away too." if a * c else "The area under $f$ is taken away from the rectangle, not added."), (M((b - a) * (d - c) - I), "arith", "The large rectangle reaches from the origin, not from the first marked point.")],
             f"The second integral is the area between the graph of $f$ and the $y$-axis from $y = {c}$ to $y = {d}$. The two areas fill the rectangle ${b} \\cdot {d}$" + (f" without the rectangle ${a} \\cdot {c}$" if a * c else "") + f". So the integral is ${b * d}" + (f" - {a * c}" if a * c else "") + f" - {I} = {v}$.",
             "Where can you see the integral of $f^{-1}$ in the diagram of $f$? Look towards the $y$-axis.", [f"Eq({b}*{d} - {a}*{c} - integrate({c}+({S(m)})*(x-{a})-({S(k)})*(x-{a})*({b}-x), (x, {a}, {b})), {v})"],
             fig=gr([curve(f, (a, b), (0, 8), 100)], x=(0, 7), y=(0, 8), points=[(a, c), (b, d)]))


@X.kind("multi-step", 5, [(1, 5, 12), (-2, 4, 7), (-6, -2, 1)])
def _(p, q, r):
    h = Q(p + q, 2)
    g = lambda z: "x" if z == 0 else f"({fx(z)})"
    fh = (h - p) * (h - q) * (h - r)
    d = (h - q) * (h - r) + (h - p) * (h - r) + (h - p) * (h - q)
    return E(f"Let $f(x) = {g(p)}{g(q)}{g(r)}$. The tangent to the graph of $f$ at $x = {h}$ crosses the $x$-axis at the point $T$. Find the $x$-coordinate of $T$.", M(r),
             [(M(h), "halfway", "That is the $x$-coordinate of the point of contact."), (M(2 * h - r), "sign", "Check the sign when you solve for $x$."), (M(q), "arith", "The tangent does pass through a zero of $f$, but not through this one."), (M(fh), "value-for-x", "That is the height of the point of contact.")],
             f"$f({h}) = {fh}$. With the first two factors expanded, $f(x) = ({pl([1, -p - q, p * q])}){g(r)}$. The derivative of the first bracket is $0$ at $x = {h}$, so $f'({h}) = {d}$. The tangent is $y {sg(-fh)} = {d}({fx(h)})$, and $y = 0$ gives $x = {r}$.",
             "Expand only the first two factors. What is the derivative of their product at this $x$?", [f"Eq({h} - ((x-({p}))*(x-({q}))*(x-({r}))).subs(x, {h})/diff((x-({p}))*(x-({q}))*(x-({r})), x).subs(x, {h}), {r})"])


@X.kind("figure", 5, [(4, (-1, 5), (-1, 5)), (2, (-1, 3), (-1, 3)), (6, (-1, 7), (-1, 10))])
def _(n, xr, yr):
    f = lambda x: x * (n - x)
    m = n - n / 2 ** (1 / 3)
    c = n // 2
    r3 = "\\sqrt[3]{4}"
    co = lambda k: "" if k == 1 else str(k)
    return E(f"The curve $y = {n}x - x^2$ and the $x$-axis enclose a region. The line $y = mx$ in the diagram divides this region into two parts of equal area. The exact value of $m$ is $a - b\\sqrt[3]{{4}}$, where $a$ and $b$ are positive integers. Find the pair $(a,\\ b)$.", pr(n, c),
             [(pr(n, n), "arith", f"The cube root of $\\frac{{{n ** 3}}}{{2}}$ is ${co(c)}{r3}$, not ${n}{r3}$."), (pr(c, n), "swapped"), *([(pr(n, Q(c, 2)), "arith", f"The cube root of $\\frac{{{n ** 3}}}{{2}}$ is ${co(c)}{r3}$.")] if c % 2 == 0 else []), (pr(n, n ** 3 // 2), "root-lost", f"The cube root of ${n ** 3 // 2}$ was not taken.")],
             f"The whole region has area $\\int_0^{n} ({n}x - x^2)\\,dx = \\frac{{{n ** 3}}}{{6}}$. The line meets the curve at $x = {n} - m$, and the part above the line has area $\\frac{{({n} - m)^3}}{{6}}$. So $({n} - m)^3 = \\frac{{{n ** 3}}}{{2}} = {n ** 3 // 2}$, ${n} - m = {co(c)}{r3}$ and $m = {n} - {co(c)}{r3}$. The pair is ${pt(n, c)}$.",
             f"The line meets the curve again at $x = {n} - m$. Write the area above the line in terms of $m$.", [f"Eq(simplify(({n}-({n}-{c}*4**Rational(1,3)))**3/6 - Rational({n ** 3},12)), 0)", f"Eq(integrate({n}*x-x**2, (x, 0, {n})), Rational({n ** 3},6))"],
             fig=gr([curve(f, xr, yr, 200)], x=xr, y=yr, lines=[(round(m, 5), 0)]))


PARTS = [A, B, C, D_, E_, F_, G, H, I_, J, K, L_, X]
