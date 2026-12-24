# -*- coding: utf-8 -*-
"""SAT Math · Nonlinear equations in one variable.

Skill: solve quadratic, radical, rational, exponential and absolute-value
equations, and say how many solutions an equation has before solving it.
What goes wrong: one of two solutions lost, the zero-product rule used against
a number that is not zero, a false solution kept after squaring or clearing a
denominator, a sign slip in the discriminant.
Can do it: choose the short route (sum, product, symmetry, substitution) and
find the values of a constant that give none, one or two solutions.
"""
from bank_kit import WHY, E, F, Part, Q, curve, geo_fig, lin, nline, par, plane, polygon, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "nonlinear-equations-one-variable", "sat-ne"
TITLE = "Nonlinear Equations in One Variable"
BLURB = "Quadratic, radical, rational, exponential and absolute-value equations, false solutions, and constants that decide how many solutions there are."
MASTERY = {
    "skill": "Solve a nonlinear equation by a short route and count its real solutions.",
    "mistakes": [
        "Losing a solution by taking only the positive root or by dividing by an expression with $x$.",
        "Using the zero-product rule when the other side is not zero.",
        "Keeping a false solution after squaring or clearing a denominator.",
        "A sign slip in $b^2 - 4ac$ when $c$ is negative.",
        "Solving only one branch of an absolute-value equation.",
    ],
    "canDo": "Find the values of a constant for which an equation has no, one or two real solutions, and use the sum, the product or symmetry to avoid long work.",
}
WHY.update({
    "one-of-two": "There is one more solution. Check both roots or both cases.",
    "extraneous": "Put this number into the original equation. It does not fit.",
    "keeps-false": "One of these numbers does not satisfy the original equation.",
    "zero-product": "The zero-product rule works only when the other side is $0$.",
    "sign": "One sign was lost in the working.",
    "flip": "The inequality points the wrong way. Test one number.",
    "strict": "Check what happens at the boundary value itself.",
    "halfway": "This is a step on the way, not the quantity asked for.",
    "discriminant": "Check the discriminant $b^2 - 4ac$ again.",
    "sum-product": "For $ax^2 + bx + c = 0$ the sum of the solutions is $-\\frac{b}{a}$ and the product is $\\frac{c}{a}$.",
    "setup": "The equation does not match the situation.",
    "undistributed": "The outer exponent multiplies the whole exponent in the brackets.",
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
    d = len(cs) - 1
    return "(" + " + ".join(f"({Q(c)})*{x}**{d - i}" for i, c in enumerate(cs)) + ")"


def xs(*vs):
    """x = -5 or x = 4, smallest first."""
    return " or ".join(f"$x = {rat(v)}$" for v in sorted({Q(v) for v in vs}))


def xa(*vs):
    """The same after "the solutions are"."""
    return xs(*vs).replace(" or ", " and ")


def ln(m, b):
    """mx + b, but 12 - x rather than -x + 12."""
    return f"{rat(b)} - {lin(-Q(m), 0)}" if m < 0 < b else lin(m, b)


def lst(*vs):
    return "$" + ",\\ ".join(rat(v) for v in sorted({Q(v) for v in vs})) + "$"


def xm(r):
    return lin(1, -Q(r))


def br(r):
    return "x" if r == 0 else f"({xm(r)})"


def sol(l, r, *vs):
    """Each value satisfies l = r, given as sympy strings in x."""
    return [f"Eq(simplify((({l}) - ({r})).subs(x, {Q(v)})), 0)" for v in vs]


def nosol(l, r, *vs):
    return [f"Ne(simplify((({l}) - ({r})).subs(x, {Q(v)})), 0)" for v in vs]


# ---------------------------------------------------------------- A
A = Part("A", 1, "Quadratic equations: factoring and square roots",
         "Make one side zero before you factor. Find all solutions.",
         "Solve a quadratic equation by factoring or by taking roots.",
         "A product is zero only when one of its factors is zero.")


@A.kind("direct", 1, [(2, -3, 14), (1, 6, 24), (-4, -2, 35)])
def _(p, q, k):
    b, c = -(p + q), p * q - k
    d = int((b * b - 4 * c)**.5 + .5)
    r, s = Q(-b - d, 2), Q(-b + d, 2)
    return E(f"What are all solutions of $({xm(p)})({xm(q)}) = {k}$?",
             xs(r, s), [(xs(p, q), "zero-product", f"These numbers make the left side $0$, not ${k}$."),
                        (xs(p + k, q + k), "zero-product", f"A product of ${k}$ does not mean that one factor is ${k}$."),
                        (xs(-r, -s), "sign", "The factors were read with the wrong signs.")],
             f"Expand and make one side zero: ${po([1, b, c])} = 0$. Factor: ${br(r)}{br(s)} = 0$. So {xs(r, s)}.",
             f"Expand the left side first and subtract ${k}$.", sol(f"(x-({p}))*(x-({q}))", k, r, s))


@A.kind("direct", 1, [(3, 4, -5, 5), (2, -1, 6, 7), (5, 3, 10, 4)])
def _(a, h, c, k):
    t = a * k * k + c
    return E(f"What are all solutions of ${a}({xm(h)})^2 {sg(c)} = {t}$?",
             xs(h - k, h + k), [(xs(h + k), "one-of-two", f"The equation $({xm(h)})^2 = {k*k}$ has a negative root to use too."),
                                (xs(-h - k, -h + k), "sign", f"${xm(h)} = \\pm {k}$, so ${abs(h)}$ moves to the other side with the opposite sign."),
                                (xs(h - k * k, h + k * k), "no-root", f"The square root of ${k*k}$ was not taken.")],
             f"${a}({xm(h)})^2 = {t - c}$, so $({xm(h)})^2 = {k*k}$ and ${xm(h)} = \\pm {k}$. This gives {xs(h-k, h+k)}.",
             "Get the square alone. Then take both square roots.", sol(f"{a}*(x-({h}))**2 + ({c})", t, h - k, h + k))


@A.kind("find-the-mistake", 1, [("x(x - 6) = 4(x - 6)", "x - 6", 4, 6, -6, "x*(x-6)", "4*(x-6)"),
                                ("x(x + 5) = 3(x + 5)", "x + 5", 3, -5, 5, "x*(x+5)", "3*(x+5)"),
                                ("x^2 = 7x", "x", 7, 0, 1, "x**2", "7*x")])
def _(eq_, by, got, lost, w, l, r):
    return E(f"Nina solves ${eq_}$. She divides both sides by ${by}$ and gets only $x = {got}$. What solution did she lose?",
             f"$x = {lost}$", [(f"$x = {got}$", "halfway", "That is the solution she found."), (f"$x = {w}$", "sign", f"Put this number into the equation. It does not fit."),
                               (f"$x = {-got}$", "sign", "Put this number into the equation. It does not fit.")],
             f"Dividing by ${by}$ is allowed only when ${by}$ is not $0$. When $x = {lost}$, both sides are $0$, so this is a solution too. The solutions are {xa(got, lost)}.",
             f"Dividing by ${by}$ is not allowed when it is $0$. Test that case in the first equation.", sol(l, r, got, lost))


@A.kind("figure", 2, [(12, 8, 2), (15, 9, 3), (20, 10, Q(5, 2))])
def _(w, h, x):
    ar = (w + 2 * x) * (h + 2 * x)
    other = -Q(w + h, 2) - x
    X = float(x)
    pts = {"a": (0, 0), "b": (w + 2*X, 0), "c": (w + 2*X, h + 2*X), "d": (0, h + 2*X), "e": (X, X), "f": (X + w, X), "g": (X + w, X + h), "h": (X, X + h),
           "m": (X + w / 2, 0), "k": (X + w / 2, X)}
    O = [polygon("a", "b", "c", "d", fill=True), polygon("e", "f", "g", "h", fill="paper"), seg("h", "g", str(w)), seg("e", "h", str(h)), seg("m", "k", "x")]
    return E(f"A photo is ${w}$ cm by ${h}$ cm. A frame of the same width $x$ cm goes all around it. The photo and the frame together have an area of ${rat(ar)}$ square centimeters. What is the value of $x$?",
             n(x), [(n(2 * x), "setup", "The frame is on both sides, so each side of the photo grows by $2x$."),
                    (n(other), "keeps-false", "That number solves the equation, but a width is positive."),
                    (n(Q(ar - w * h, 2 * (w + h))), "setup", "The four corners of the frame were left out.")],
             f"The outer sides are ${w} + 2x$ and ${h} + 2x$. So $({w} + 2x)({h} + 2x) = {rat(ar)}$, which becomes ${po([4, 2*(w+h), w*h-ar])} = 0$. The solutions are $x = {rat(x)}$ and $x = {rat(other)}$. Only $x = {rat(x)}$ is a width.",
             "How long are the outer sides of the frame?", sol(f"({w}+2*x)*({h}+2*x)", ar, x, other), fig=geo_fig(pts, O, height=190))


@A.kind("figure", 2, [(1, 1, -4, 5, 3), (1, -2, -5, 4, 3), (-1, -1, 4, -5, 3)])
def _(a, h, k, v, d):
    f = lambda x: a * (x - h)**2 + k
    e = f"{'-' if a < 0 else ''}x^2 + bx + c"
    return E(f"The graph of $y = {e}$ is shown, where $b$ and $c$ are constants. What are all solutions of ${e} = {v}$?",
             xs(h - d, h + d), [(xs(h + d), "one-of-two", f"The graph reaches the height ${v}$ at two points."),
                                (xs(-h - d, -h + d), "sign", "The $x$-coordinates were read with the wrong sign."),
                                (xs(h), "read-graph", f"That is where the turning point is. Look at the height ${v}$.")],
             f"Look for the points of the graph at height $y = {v}$. They are $({h-d}, {v})$ and $({h+d}, {v})$. So {xs(h-d, h+d)}. You do not need $b$ and $c$.",
             f"Imagine the line $y = {v}$. Where does it meet the graph?", sol(f"{a}*(x-({h}))**2 + ({k})", v, h - d, h + d),
             fig=plane(paths=curve(f, (-6, 6), (-6, 6), 120)))


@A.kind("reverse", 2, [(-3, 1, 1, 2), (4, 1, -2, 3), (3, 2, 1, 2)])
def _(p, q, r, s):
    c = [q * s, -(p * s + q * r), p * r]
    a, b = Q(p, q), Q(r, s)
    eqn = lambda t: f"${po(t)} = 0$"
    return E(f"A quadratic equation $ax^2 + bx + c = 0$ has the solutions ${rat(a)}$ and ${rat(b)}$. Its coefficients are integers and $a$ is positive and as small as possible. Write the equation.",
             eqn(c), [(eqn([c[0], -c[1], c[2]]), "sign", f"A solution $x = r$ belongs to the factor $x - r$."),
                      (eqn([c[0], c[1], -c[2]]), "sign", "Check the product of the two solutions against $\\frac{c}{a}$."),
                      (eqn([c[0], c[1] * 2, c[2]]), "sum-product")],
             f"The factors are ${lin(q, -p)}$ and ${lin(s, -r)}$, because they are $0$ at $x = {rat(a)}$ and at $x = {rat(b)}$. Expand $({lin(q, -p)})({lin(s, -r)}) = {po(c)}$.",
             f"Write a factor with integers that is $0$ at $x = {rat(b)}$.", sol(ps(c), 0, a, b) + [f"Eq(gcd(gcd({c[0]}, {c[1]}), {c[2]}), 1)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Formula, sum and product",
         "Give exact answers. Look for a way without solving when only a sum or a product is needed.",
         "Use the quadratic formula and the sum and product of the solutions.",
         "Sum $-\\frac{b}{a}$, product $\\frac{c}{a}$, for $ax^2 + bx + c = 0$.")


@B.kind("direct", 2, [(-3, 11), (4, 6), (-1, 7)])
def _(h, m):
    c = h * h - m
    f = lambda a, s, k="": f"${a} {s} {k}\\sqrt{{{m}}}$"
    return E(f"What is the larger solution of ${po([1, -2*h, c])} = 0$? Give the exact value.",
             f(h, "+"), [(f(h, "-"), "halfway", "That is the smaller solution."), (f(-h, "+"), "sign", "The formula starts with $-b$."),
                         (f(h, "+", 2), "half-divided", "The root must also be divided by $2$.")],
             f"The formula gives $x = \\frac{{{2*h} \\pm \\sqrt{{{4*m}}}}}{{2}}$. Since $\\sqrt{{{4*m}}} = 2\\sqrt{{{m}}}$, this is $x = {h} \\pm \\sqrt{{{m}}}$. The larger solution is {f(h, '+')}.",
             "Use the quadratic formula and simplify the root.",
             [f"Eq(expand(({h} + sqrt({m}))**2 + ({-2*h})*({h} + sqrt({m})) + ({c})), 0)"])


@B.kind("reverse", 2, [(3, 8, 2), (2, -6, -5), (5, -12, 6)])
def _(a, b, c):
    k = (b // 2)**2 - a * c
    return E(f"The solutions of ${po([a, b, c])} = 0$ can be written as $\\frac{{{-b//2} \\pm \\sqrt{{k}}}}{{{a}}}$. What is the value of $k$?",
             n(k), [(n(4 * k), "half-divided", f"That is $b^2 - 4ac$. The denominator here is ${a}$, not ${2*a}$, so the root was divided by $2$."),
                    (n((b // 2)**2 + a * c), "discriminant", "Check the sign of the term $-4ac$."),
                    (n(b * b - a * c), "discriminant", "Check the factor $4$ in the term $-4ac$, and compare the denominators.")],
             f"The formula gives $\\frac{{{-b} \\pm \\sqrt{{{4*k}}}}}{{{2*a}}}$. Since $\\sqrt{{{4*k}}} = 2\\sqrt{{{k}}}$, divide everything by $2$: $\\frac{{{-b//2} \\pm \\sqrt{{{k}}}}}{{{a}}}$. So $k = {k}$.",
             f"The usual denominator is $2a = {2*a}$. What happens to the root when it becomes ${a}$?",
             [f"Eq(expand({a}*(({-b//2} + sqrt({k}))/{a})**2 + ({b})*({-b//2} + sqrt({k}))/{a} + ({c})), 0)"])


@B.kind("multi-step", 2, [((2, -7, 0), (3, 11)), ((3, 4, 0), (-8, 1)), ((4, -5, 2), (-3, 9))])
def _(l, r):
    a, b, c = l[0], l[1] - r[0], l[2] - r[1]
    s = Q(-b, a)
    return E(f"What is the sum of the solutions of ${po(l)} = {ln(*r)}$?",
             n(s), [(n(-s), "sum-product", "The sum is $-\\frac{b}{a}$. The minus sign is missing."),
                    (n(Q(-l[1], a)), "setup", "First move every term to one side. The right side also has an $x$ term."),
                    (n(-b), "sum-product", f"That is $-b$. It still has to be divided by $a = {a}$.")],
             f"Move everything to one side: ${po([a, b, c])} = 0$. The sum of the solutions is $-\\frac{{b}}{{a}} = {rat(s)}$. Solving is not needed.",
             "Write the equation as $ax^2 + bx + c = 0$ first.",
             [f"Eq(simplify(({-b} + sqrt({b*b-4*a*c}))/{2*a} + ({-b} - sqrt({b*b-4*a*c}))/{2*a}), {s})", f"Eq(simplify(({ps(l)} - ({r[0]}*x + {r[1]})) - {ps([a, b, c])}), 0)"])


@B.kind("reverse", 2, [(2, -30, 5), (3, 24, 2), (5, -12, -2)])
def _(a, c, r):
    v = Q(c, a * r)
    k = -a * (r + v)
    return E(f"One solution of ${a}x^2 + kx {sg(c)} = 0$ is $x = {r}$, where $k$ is a constant. What is the other solution?",
             f"$x = {rat(v)}$", [(f"$x = {rat(-v)}$", "sign", f"The product of the solutions is ${rat(Q(c, a))}$. Check the sign."),
                                 (f"$x = {rat(Q(c, r))}$", "sum-product", f"The product of the solutions is $\\frac{{c}}{{a}}$, not $c$."),
                                 (f"$x = {rat(Q(c, a))}$", "halfway", "That is the product of the two solutions.")],
             f"The product of the solutions is $\\frac{{c}}{{a}} = {rat(Q(c, a))}$. So the other solution is ${rat(Q(c, a))} \\div {par(r)} = {rat(v)}$. The constant $k$ is not needed.",
             "What do you know about the product of the two solutions?", sol(f"{a}*x**2 + ({k})*x + ({c})", 0, r, v))


@B.kind("recall", 3, [(3, 11, 1), (-2, 8, 10), (4, 9, -1)])
def _(p, q, r):
    v = p + q - r
    return E(f"The equation $({xm(p)})({xm(q)}) = k$ has two solutions, where $k$ is a constant. One of them is $x = {r}$. What is the other one?",
             f"$x = {v}$", [(f"$x = {p+q}$", "halfway", "That is the sum of the two solutions."),
                            (f"$x = {-v}$", "sign", "Check the sign of the sum of the solutions."),
                            (f"$x = {p+q+r}$", "sign", f"The number ${r}$ must be subtracted from the sum of the solutions.")],
             f"Expanded, the equation is ${po([1, -(p+q), 0])} + (\\text{{a number}}) = 0$. For every $k$ the sum of the solutions is ${p+q}$. So the other solution is ${p+q} - {par(r)} = {v}$.",
             "How does the sum of the solutions depend on $k$?", sol(f"(x-({p}))*(x-({q}))", (r - p) * (r - q), r, v))


@B.kind("modelling", 2, [(30, 2, 42, 2, 4), (25, 1, 21, 1, 4), (35, 3, 33, 1, 6)])
def _(v, c, h, t1, t2):
    return E(f"A ball is thrown straight up. After $t$ seconds its height is $-5t^2 + {v}t + {c}$ meters. For how many seconds is the ball higher than ${h}$ meters?",
             n(t2 - t1), [(n(t2), "halfway", f"That is the time when the ball comes down to ${h}$ meters."),
                          (n(t1 + t2), "setup", "Subtract the two times. Do not add them."),
                          (n(Q(t1 + t2, 2)), "halfway", "That is the time when the ball is at its highest point.")],
             f"Solve $-5t^2 + {v}t + {c} = {h}$. This gives $t^2 - {t1+t2}t + {t1*t2} = 0$, so $t = {t1}$ or $t = {t2}$. The ball is above ${h}$ meters between these times, for ${t2} - {t1} = {t2-t1}$ seconds.",
             f"When is the height exactly ${h}$ meters?", [f"Eq(-5*{t1}**2 + {v}*{t1} + {c}, {h})", f"Eq(-5*{t2}**2 + {v}*{t2} + {c}, {h})", f"-5*Rational({t1+t2},2)**2 + {v}*Rational({t1+t2},2) + {c} > {h}"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "How many solutions?",
         "Use the discriminant or a graph to count real solutions.",
         "Find a constant that gives no, one or two real solutions.",
         "$b^2 - 4ac$ positive: two. Zero: one. Negative: none.")


@C.kind("reverse", 2, [(1, 2, 16), (1, -3, 25), (4, 1, 9)])
def _(a, m, c):
    r = int((4 * a * c)**.5 + .5)
    K = lambda u, v: f"$k = {min(u, v)}$ or $k = {max(u, v)}$"
    return E(f"The equation ${'' if a == 1 else a}x^2 + (k {sg(m)})x + {c} = 0$ has exactly one real solution. What are all possible values of $k$?",
             K(r - m, -r - m), [(f"$k = {r-m}$", "one-of-two", f"$(k {sg(m)})^2 = {r*r}$ has two roots."),
                                (K(m - r, m + r), "sign", f"From $k {sg(m)} = \\pm {r}$, the number ${abs(m)}$ moves with the opposite sign."),
                                (K(r // 2 - m, -r // 2 - m), "discriminant", "The factor $4$ in $b^2 - 4ac$ was not used.")],
             f"The discriminant must be $0$: $(k {sg(m)})^2 - 4 \\cdot {a} \\cdot {c} = 0$. So $(k {sg(m)})^2 = {r*r}$ and $k {sg(m)} = \\pm {r}$. This gives {K(r-m, -r-m)}.",
             f"Here $b$ is the whole bracket $k {sg(m)}$.", [f"Eq(({v} + ({m}))**2 - 4*{a}*{c}, 0)" for v in (r - m, -r - m)])


@C.kind("reverse", 2, [("2x^2 - 12x + c = 0", "c", 18, "(-12)**2 - 4*2*c", "144 - 8c < 0"), ("3x^2 + 12x + c = 0", "c", 12, "12**2 - 4*3*c", "144 - 12c < 0"), ("ax^2 + 12x + 4 = 0", "a", 9, "12**2 - 4*4*a", "144 - 16a < 0")])
def _(e, v, b, d, st):
    I = lambda s, t: f"${v} {s} {t}$"
    return E(f"For what values of the constant ${v}$ does ${e}$ have no real solutions? Write an inequality.",
             I(">", b), [(I("<", b), "flip"), (I("\\ge", b), "strict", f"When ${v} = {b}$ the discriminant is $0$ and there is one real solution."),
                         (I(">", 4 * b), "discriminant", "The factor $4$ in $b^2 - 4ac$ was not used.")],
             f"There is no real solution when the discriminant is negative: ${st}$. So ${v} > {b}$.",
             "What sign must $b^2 - 4ac$ have?", [f"Eq(({d}).subs({v}, {b}), 0)", f"({d}).subs({v}, {b+1}) < 0", f"({d}).subs({v}, {b-1}) > 0"])


@C.kind("figure", 2, [(1, 2, -4, "no real solutions", "<"), (-1, -1, 3, "two real solutions", "<"), (Q(1, 2), 1, -2, "two real solutions", ">")])
def _(a, h, k, what, s):
    f = lambda x: float(a) * (x - h)**2 + k
    I = lambda s_, v: f"$k {s_} {v}$"
    o = {"<": ">", ">": "<"}[s]
    c = {"<": "\\le", ">": "\\ge"}[s]
    t1, t0 = (k - 1, k + 1) if s == "<" else (k + 1, k - 1)
    up = a > 0
    good = f"({t1} - ({k}))/({Q(a)}) " + (">" if what[0] == "t" else "<") + " 0"
    bad = f"({t0} - ({k}))/({Q(a)}) " + ("<" if what[0] == "t" else ">") + " 0"
    return E(f"The graph of the quadratic function $f$ is shown. For what values of the constant $k$ does the equation $f(x) = k$ have {what}? Write an inequality.",
             I(s, k), [(I(o, k), "flip", f"Imagine the line $y = k$ at such a height and count the points it shares with the graph."),
                       (I(c, k), "strict", f"At $k = {k}$ the line $y = k$ touches the graph at exactly one point."),
                       (I(s, h), "read-graph", "That is the $x$-coordinate of the turning point. The height matters here.")],
             f"The real solutions of $f(x) = k$ are the $x$-coordinates of the points where the horizontal line $y = k$ meets the graph. The {'lowest' if up else 'highest'} point is at height ${k}$. The line has {'no points' if what[0] == 'n' else 'two points'} in common with the graph when ${I(s, k)[1:-1]}$.",
             "Move a horizontal line up and down. When does the number of common points change?", [good, bad], fig=plane(paths=curve(f, (-6, 6), (-6, 6), 120)))


@C.kind("figure", 3, [([("x^2 = -9", "x**2+9", 0), ("(x - 3)^2 = 0", "(x-3)**2", 1), ("x^2 - 5x = 0", "x**2-5*x", 2), ("2x^2 + 3x - 4 = 0", "2*x**2+3*x-4", 2), ("x^2 + 2x + 7 = 0", "x**2+2*x+7", 0)],),
                      ([("x^2 + 6x + 9 = 0", "x**2+6*x+9", 1), ("x^2 - 7 = 0", "x**2-7", 2), ("3x^2 - 2x = 0", "3*x**2-2*x", 2), ("-x^2 + 4x - 1 = 0", "-x**2+4*x-1", 2), ("x^2 + x + 1 = 0", "x**2+x+1", 0)],),
                      ([("(x + 1)^2 = 5", "(x+1)**2-5", 2), ("x^2 + 10 = 1", "x**2+9", 0), ("4x^2 - 4x + 1 = 0", "4*x**2-4*x+1", 1), ("x^2 - x - 1 = 0", "x**2-x-1", 2), ("-2x^2 + 3x + 5 = 0", "-2*x**2+3*x+5", 2), ("3x^2 = 12x", "3*x**2-12*x", 2)],)])
def _(rows):
    v = sum(1 for r in rows if r[2] == 2)
    m = sum(1 for r in rows if r[2] > 0)
    word = {0: "none", 1: "one", 2: "two"}
    return E(f"How many of the equations in the table have two different real solutions?{table(['Number', 'Equation'], [[f'{i+1}', f'${r[0]}$'] for i, r in enumerate(rows)])}",
             n(v), [(n(m), "double-root", "An equation with only one real solution was counted too."),
                    (n(v - 1), "zero-solution", "An equation such as $x^2 = 5x$ has two solutions. One of them is $0$."),
                    (n(len(rows)), "discriminant", "Not every quadratic equation has real solutions.")],
             "Count the real solutions of each equation in order: " + ", ".join(word[r[2]] for r in rows) + f". So ${v}$ of the equations have two.",
             "Use the discriminant, or a square that must equal a number.",
             [f"Eq(sign(discriminant({r[1]}, x)), {r[2]-1})" for r in rows])


@C.kind("modelling", 3, [(40,), (60,), (28,)])
def _(L):
    v = L * L // 8
    pts = {"a": (0, 0), "b": (6, 0), "c": (6, 3), "d": (0, 3), "l": (-1, 3), "r": (7, 3), "u": (-1, 3.35), "v": (7, 3.35)}
    O = [seg("d", "a", "x"), seg("a", "b", f"{L} − 2x"), seg("b", "c", "x"), polygon("l", "r", "v", "u", fill=True)]
    return E(f"A farmer uses ${L}$ meters of fence for three sides of a rectangular yard. A long wall is the fourth side. The equation $x({L} - 2x) = A$ gives the width $x$ of a yard with area $A$ square meters. What is the greatest value of $A$ for which the equation has a real solution?",
             n(v), [(n(L * L // 4), "discriminant", "The number $a = 2$ was left out of $b^2 - 4ac$."),
                    (n(L * L // 16), "setup", "That is the greatest area when the fence goes around all four sides."),
                    (n(Q(L * L, 9)), "setup", "Three equal sides do not give the greatest area.")],
             f"Write the equation as $2x^2 - {L}x + A = 0$. The discriminant is ${L*L} - 8A$. It must not be negative, so $A \\le {v}$. The greatest value is ${v}$, at $x = {Q(L, 4)}$.",
             "Write the equation in standard form and look at the discriminant.",
             [f"Eq({L}**2 - 8*{v}, 0)", f"Eq({Q(L, 4)}*({L} - 2*{Q(L, 4)}), {v})", f"{L}**2 - 8*({v}+1) < 0"], fig=geo_fig(pts, O, height=170))


# ---------------------------------------------------------------- D
D = Part("D", 2, "Equations with roots",
         "Square both sides, then test every number in the original equation.",
         "Solve radical equations and reject false solutions.",
         "A square root is never negative.")


@D.kind("direct", 2, [(2, 15, 5, -3), (3, 28, 7, -4), (4, 12, 6, -2)])
def _(a, b, r, s):
    return E(f"What is the solution of $\\sqrt{{{lin(a, b)}}} = x$?",
             xs(r), [(xs(r, s), "keeps-false", f"At $x = {s}$ the right side is negative, but a root cannot be negative."),
                     (xs(s), "extraneous", f"At $x = {s}$ the right side is negative, but a root cannot be negative."),
                     (xs(Q(b, 1 - a)), "not-squared", "The right side was not squared.")],
             f"Square both sides: ${lin(a, b)} = x^2$, so ${po([1, -a, -b])} = 0$ and ${br(r)}{br(s)} = 0$. The number ${s}$ fails, because $\\sqrt{{{a*s+b}}} = {-s}$ and not ${s}$. So $x = {r}$. On a graph, $y = \\sqrt{{{lin(a, b)}}}$ and $y = x$ meet only there.",
             "Square both sides. Then test both numbers in the original equation.", sol(f"sqrt({a}*x+{b})", "x", r) + nosol(f"sqrt({a}*x+{b})", "x", s))


@D.kind("recall", 2, [(2, 6, 1, 5, -1), (3, 4, 2, 7, 0), (6, -8, 4, 12, 2)])
def _(a, b, c, r, s):
    return E(f"Squaring both sides of $\\sqrt{{{lin(a, b)}}} = x - {c}$ gives a quadratic equation with two solutions. Only one of them solves the original equation. What is the other one, the false solution?",
             xs(s), [(xs(r), "halfway", "This number does solve the original equation."), (xs(c), "halfway", f"At $x = {c}$ only the right side is $0$."),
                     (xs(-r), "sign", "This is not a solution of the quadratic equation.")],
             f"${lin(a, b)} = (x - {c})^2$ gives ${po([1, -2*c-a, c*c-b])} = 0$, so {xs(r, s)}. At $x = {s}$ the left side is $\\sqrt{{{a*s+b}}} = {c-s}$, but the right side is ${s-c}$. So $x = {s}$ is false.",
             "After you solve the quadratic equation, find the number that makes the right side negative.",
             sol(f"{a}*x+({b})", f"(x-{c})**2", r, s) + nosol(f"sqrt({a}*x+({b}))", f"x-{c}", s) + sol(f"sqrt({a}*x+({b}))", f"x-{c}", r))


@D.kind("reverse", 3, [("\\sqrt{x - 3} + k = 2", "2 - k", ">", 2, "2-k"), ("5 - \\sqrt{x + 1} = k", "5 - k", ">", 5, "5-k"), ("\\sqrt{2x} - k = 3", "k + 3", "<", -3, "k+3")])
def _(e, r, s, b, sr):
    I = lambda s_, v: f"$k {s_} {v}$"
    o, c = {">": ("<", "\\ge"), "<": (">", "\\le")}[s]
    t = b + (1 if s == ">" else -1)
    root = e[e.index("\\sqrt"):e.index("}") + 1]
    return E(f"For what values of the constant $k$ does the equation ${e}$ have no real solution? Write an inequality.",
             I(s, b), [(I(o, b), "flip"), (I(c, b), "strict", f"At $k = {b}$ the root equals $0$, which is possible."), (I(s, -b), "sign", f"Get the root alone first: ${root} = {r}$.")],
             f"Get the root alone: ${root} = {r}$. A root can be $0$ or any positive number, but never negative. So there is no solution when ${r} < 0$, which means ${I(s, b)[1:-1]}$.",
             "Get the root alone. What values can a root have?", [f"({sr}).subs(k, {t}) < 0", f"Eq(({sr}).subs(k, {b}), 0)"])


@D.kind("compare", 2, [("2x + 11", "x^2 - 4", "2*x+11", "x**2-4", (-3, 5), ()), ("x + 14", "x^2 + 2", "x+14", "x**2+2", (-3, 4), ()), ("x^2 - 10", "3x", "x**2-10", "3*x", (5,), (-2,))])
def _(l, r, sl, sr, ok, bad):
    al = ok + bad
    w = ([(xs(*al), "keeps-false", f"At $x = {bad[0]}$ both roots have a negative number under them.")] if bad else [(xs(max(ok)), "one-of-two", f"A negative $x$ is allowed when the numbers under the roots are not negative. Test $x = {min(ok)}$.")])
    w += [(xs(*[-v for v in al]), "sign", "The factors were read with the wrong signs."), (xs(min(al)), "extraneous" if bad else "one-of-two")]
    v = min(al)
    test = f"At $x = {v}$ both sides are $\\sqrt{{{sp_(sl, v)}}}$, so it is a solution too." if not bad else f"At $x = {v}$ the number under the roots is ${sp_(sr, v)}$, so $x = {v}$ is rejected."
    q = sorted(al)
    return E(f"What are all real solutions of $\\sqrt{{{l}}} = \\sqrt{{{r}}}$?", xs(*ok), w,
             f"Square both sides: ${l} = {r}$. This gives ${po([1, -sum(al), al[0]*al[1]])} = 0$, so {xs(*q)}. {test}",
             "Square, solve, and test each number under the roots.",
             sol(sl, sr, *al) + [f"({sl}).subs(x, {u}) >= 0" for u in ok] + [f"({sl}).subs(x, {u}) < 0" for u in bad])


def sp_(s, v):
    return eval(s, {"x": v})


@D.kind("modelling", 3, [(5, 2), (3, 1), (7, 3)])
def _(a, r):
    L = r * r
    return E(f"A pendulum of length $L$ meters needs about $2\\sqrt{{L}}$ seconds for one full swing. When the pendulum is made ${a}$ meters longer, one full swing takes $2$ seconds more. What was the original length, in meters?",
             n(L), [(n(L + a), "halfway", "That is the new length."), (n(Q(a - 4, 4)**2), "setup", "The factor $2$ stands in front of both roots. Divide the whole equation by $2$."),
                    (n(r), "halfway", "That is $\\sqrt{L}$. Square it."), (n(2 * r), "halfway", "That is the time of one swing, in seconds.")],
             f"$2\\sqrt{{L + {a}}} = 2\\sqrt{{L}} + 2$, so $\\sqrt{{L + {a}}} = \\sqrt{{L}} + 1$. Square: $L + {a} = L + 2\\sqrt{{L}} + 1$. Then $2\\sqrt{{L}} = {a-1}$, $\\sqrt{{L}} = {r}$ and $L = {L}$.",
             "Write an equation with the old and the new time. Divide by $2$ before you square.", [f"Eq(2*sqrt({L}+{a}), 2*sqrt({L}) + 2)"])


@D.kind("figure", 3, [(6, 24, 8), (5, 30, 12), (8, 40, 15)])
def _(a, P_, x):
    h = P_ - a - x
    pts = {"a": (0, 0), "b": (x, 0), "c": (0, a)}
    fig = geo_fig(pts, [seg("a", "b", "x"), seg("c", "a", str(a)), seg("b", "c"), {"kind": "angle", "at": "a", "from": "b", "to": "c", "right": True}], height=170)
    return E(f"The right triangle in the picture has a perimeter of ${P_}$. What is the value of $x$?",
             n(x), [(n(h), "halfway", "That is the length of the longest side."), (n(Q(P_ - a, 2)), "setup", "The other two sides are not equal."),
                    (n(P_ - a), "halfway", "That is the sum of the other two sides.")],
             f"The longest side is $\\sqrt{{x^2 + {a*a}}}$, and it is also ${P_ - a} - x$. Square $\\sqrt{{x^2 + {a*a}}} = {P_-a} - x$: $x^2 + {a*a} = {(P_-a)**2} - {2*(P_-a)}x + x^2$. So ${2*(P_-a)}x = {(P_-a)**2 - a*a}$ and $x = {x}$.",
             f"Write the longest side in two ways: with the Pythagorean theorem and with the perimeter.", [f"Eq({x} + {a} + sqrt({x}**2 + {a}**2), {P_})"], fig=fig)


# ---------------------------------------------------------------- E
Ep = Part("E", 2, "Equations with fractions",
          "Say which values are not allowed, then clear the denominators.",
          "Solve rational equations and reject values that make a denominator zero.",
          "Multiply every term by the common denominator.")


@Ep.kind("direct", 1, [(5, 1, -3), (12, 2, 3), (8, -3, -1)])
def _(k, p, q):
    b, c = -(p + q), p * q - k
    d = int((b * b - 4 * c)**.5 + .5)
    r, s = (-b - d) // 2, (-b + d) // 2
    return E(f"What are all solutions of ${F(k, xm(p))} = {xm(q)}$?",
             xs(r, s), [(xs(s), "one-of-two", "Negative solutions are fine when the denominator is not zero."), (xs(p, q), "zero-product", f"These numbers make the product $0$, not ${k}$."),
                        (xs(-r, -s), "sign", "The factors were read with the wrong signs.")],
             f"Multiply by ${xm(p)}$: ${k} = ({xm(q)})({xm(p)})$, so ${po([1, b, c])} = 0$. The solutions are {xa(r, s)}. Neither makes the denominator $0$.",
             f"Multiply both sides by ${xm(p)}$.", sol(f"{k}/(x-({p}))", f"x-({q})", r, s))


@Ep.kind("multi-step", 2, [(3, -2), (-4, 3), (5, -3)])
def _(p, r):
    b, c = p + r, -p * r
    den = xm(p)
    return E(f"What are all solutions of ${F('x^2', den)} = {F(ln(b, c), den)}$?",
             xs(r), [(xs(p, r), "keeps-false", f"At $x = {p}$ the denominators are $0$."), (xs(p), "extraneous", f"At $x = {p}$ the denominators are $0$."),
                     (xs(-p, -r), "sign", "The factors were read with the wrong signs.")],
             f"Multiply by ${den}$: $x^2 = {ln(b, c)}$, so ${po([1, -b, -c])} = 0$ and {xs(p, r)}. But $x = {p}$ makes the denominator ${den}$ equal to $0$. Only $x = {r}$ is a solution.",
             "What value of $x$ is not allowed here?", sol(f"x**2/(x-({p}))", f"({b}*x+({c}))/(x-({p}))", r) + sol("x**2", f"{b}*x+({c})", p) + [f"Eq({p} - ({p}), 0)"])


@Ep.kind("reverse", 3, [(2, 3, 1), (3, -2, 5), (4, 1, 2)])
def _(m, p, k):
    a = -m * p
    d = m - k
    return E(f"For what value of the constant $a$ does the equation ${F(f'{m}x + a', xm(p))} = {k}$ have no solution?",
             n(a), [(n(-a), "sign"), (n(p), "halfway", f"That is the value of $x$ that is not allowed. The question asks for $a$."), (n(-k * p), "partial", "For this $a$ the equation has the solution $x = 0$.")],
             f"Clearing the denominator gives ${m}x + a = {xm(p) if k == 1 else f'{k}({xm(p)})'}$. This always gives exactly one number. The equation has no solution only when that number is $x = {p}$, which is not allowed. Put in $x = {p}$: ${m} \\cdot {par(p)} + a = 0$, so $a = {a}$.",
             f"What value of $x$ is not allowed? When does the algebra give exactly that value?",
             [f"Eq(({-k*p} - ({a}))*Rational(1,{d}), {p})" if d > 0 else f"Eq(({-k*p} - ({a}))*Rational(-1,{-d}), {p})", f"Eq({m}*({p}) + ({a}), 0)"])


@Ep.kind("modelling", 3, [("A driver", 180, 15, 45), ("A driver", 240, 20, 60), ("A cyclist", 60, 5, 15)])
def _(who, s, d, v):
    t1, t2 = s // v, s // (v + d)
    assert s % v == 0 and s % (v + d) == 0 and t1 - t2 == 1
    tb = table(["Trip", "Distance (km)", "Speed (km/h)"], [["going", f"${s}$", "$x$"], ["returning", f"${s}$", f"$x + {d}$"]])
    return E(f"The table describes two trips of {who.lower()}.{tb}The return trip took $1$ hour less. What is the value of $x$?",
             n(v), [(n(v + d), "halfway", "That is the speed of the return trip."), (n(-(v + d)), "keeps-false", "That number solves the equation, but a speed is positive."),
                    (n(t1), "halfway", "That is the time of the first trip, in hours.")],
             f"$\\frac{{{s}}}{{x}} - \\frac{{{s}}}{{x + {d}}} = 1$. Multiply by $x(x + {d})$: ${s*d} = x^2 + {d}x$, so ${po([1, d, -s*d])} = 0$. The solutions are $x = {v}$ and $x = {-(v+d)}$. A speed is positive, so $x = {v}$.",
             "Time is distance divided by speed. Write both times with $x$.", [f"Eq(Rational({s},{v}) - Rational({s},{v+d}), 1)"])


@Ep.kind("modelling", 3, [("Two pumps fill a tank together in $4$ hours.", "The small pump alone needs $6$ hours more than the large pump alone.", "How many hours does the large pump need alone?", 4, 6, 6),
                          ("Two printers finish a job together in $2$ hours.", "The old printer alone needs $3$ hours more than the new printer alone.", "How many hours does the new printer need alone?", 2, 3, 3),
                          ("Two teams repair a road together in $12$ days.", "The second team alone needs $10$ days more than the first team alone.", "How many days does the first team need alone?", 12, 10, 20)])
def _(s1, s2, s3, t, d, x):
    return E(f"{s1} {s2} {s3}", n(x), [(n(x + d), "halfway", "That is the time of the slower one."), (n(2 * t), "setup", "That would be right only if both worked equally fast."),
                                       (n(t + d), "setup", "The times cannot be added like this. Add the parts of the work done in one unit of time.")],
             f"Let $x$ be the faster time. Then $\\frac{{1}}{{x}} + \\frac{{1}}{{x + {d}}} = \\frac{{1}}{{{t}}}$. Multiply by ${t}x(x + {d})$: ${t}(2x + {d}) = x^2 + {d}x$, so ${po([1, d-2*t, -t*d])} = 0$. The positive solution is $x = {x}$.",
             "What part of the work does each one do in one unit of time?", [f"Eq(Rational(1,{x}) + Rational(1,{x+d}), Rational(1,{t}))"])


@Ep.kind("find-the-mistake", 2, [(6, 1, 3, -2), (8, 2, 4, -2), (15, -2, 3, -5)])
def _(k, c, r, s):
    m = k + c
    tb = table(["Step", "Mina's work"], [["1", f"$\\frac{{{k}}}{{x}} {sg(c)} = x$"], ["2", f"${k} {sg(c)} = x^2$"], ["3", f"$x = \\pm\\sqrt{{{m}}}$"]])
    return E(f"Mina made a mistake in step 2.{tb}What are the correct solutions of the equation?",
             xs(r, s), [(f"$x = \\pm\\sqrt{{{m}}}$", "partial-multiply", f"The term ${c}$ must be multiplied by $x$ too."), (xs(r), "one-of-two"), (xs(-r, -s), "sign", "The factors were read with the wrong signs.")],
             f"Multiplying by $x$ must change every term: ${k} {'-' if c < 0 else '+'} {'' if abs(c) == 1 else abs(c)}x = x^2$. So ${po([1, -c, -k])} = 0$ and ${br(r)}{br(s)} = 0$. This gives {xs(r, s)}.",
             "Compare every term of step 1 with step 2.", sol(f"{k}/x + ({c})", "x", r, s))


# ---------------------------------------------------------------- F
Fp = Part("F", 2, "Exponential and absolute-value equations",
          "Write both sides with the same base. Split an absolute value into two cases.",
          "Solve exponential equations with a common base and absolute-value equations.",
          "Equal bases give equal exponents. $|A| = k$ gives $A = k$ or $A = -k$.")


def ex(m, b):
    return ln(m, b)


@Fp.kind("direct", 2, [(2, 3, (1, -1), 2, (1, 2)), (3, 2, (1, 1), 3, (1, -1)), (5, 2, (1, 2), 1, (-1, 1))])
def _(b, k, u, j, v):
    f = lambda a1, c1, a2, c2: Q(c2 - c1, a1 - a2)
    x = f(k*u[0], k*u[1], j*v[0], j*v[1])
    B1, B2 = b**k, b**j
    w = [(n(f(k*u[0], u[1], j*v[0], v[1])), "undistributed"), (n(f(k*u[0], k*u[1], j*v[0], v[1])), "undistributed", "On one side the outer exponent did not multiply the whole bracket."),
         (n(f(B1*u[0], B1*u[1], B2*v[0], B2*v[1])), "base-times", "A base and its exponent are not multiplied. Rewrite both sides with the same base."), (n(-x), "sign")]
    rhs = f"= {b}^{{{ex(j*v[0], j*v[1])}}}"
    return E(f"What is the solution of ${B1}^{{{ex(*u)}}} = {B2}^{{{ex(*v)}}}$?",
             n(x), w, f"Write both sides with base ${b}$: ${b}^{{{k}({ex(*u)})}} = {b}^{{{f'{j}({ex(*v)})' if j > 1 else ex(*v)}}}$. The exponents are equal: ${ex(k*u[0], k*u[1])} = {ex(j*v[0], j*v[1])}$, so $x = {rat(x)}$.",
             f"Both ${B1}$ and ${B2}$ are powers of ${b}$.", [f"Eq({B1}**({u[0]}*{x}+({u[1]})), Integer({B2})**({v[0]}*({x})+({v[1]})))"])


@Fp.kind("multi-step", 3, [("3^{x^2} = 9^{x + 4}", "3**(x**2)", "9**(x+4)", 3, "x^2 = 2x + 8", (4, -2), [(0, 2), "The $4$ in the exponent on the right was lost."]),
                           ("2^{x^2} = 8^x \\cdot 16", "2**(x**2)", "8**x*16", 2, "x^2 = 3x + 4", (4, -1), [(0, 12), "Multiplying powers adds the exponents. They were multiplied here."]),
                           ("\\frac{5^{x^2}}{5^x} = 25^3", "5**(x**2)/5**x", "Integer(25)**3", 5, "x^2 - x = 6", (3, -2), [(6,), "Dividing powers subtracts the exponents. They were divided here."])])
def _(e, l, r, b, q, s, w):
    return E(f"What are all solutions of ${e}$?", xs(*s), [(xs(max(s)), "one-of-two"), (xs(*w[0]), "exponent-rule", w[1]), (xs(*[-v for v in s]), "sign", "The factors were read with the wrong signs.")],
             f"Write everything with base ${b}$ and compare exponents: ${q}$. Then ${po([1, -sum(s), s[0]*s[1]])} = 0$, so {xs(*s)}.",
             f"Write both sides as one power of ${b}$.", sol(l, r, *s))


@Fp.kind("direct", 2, [(3, 2, -3, -1, 7), (2, 4, 2, 5, 10), (-1, 1, -2, 5, 9)])
def _(a, m, b, c, k):
    d = a * k + c
    s = [Q(k - b, m), Q(-k - b, m)]
    ab = f"|{lin(m, b)}|"
    left = f"{c} - {ab}" if a == -1 else f"{a}{ab} {sg(c)}"
    return E(f"What are all solutions of ${left} = {d}$?",
             xs(*s), [(xs(s[0]), "one-of-two", f"${ab} = {k}$ has two cases."), (xs(s[0], -s[0]), "branches", "The second solution is not the opposite of the first. Solve the second case separately."),
                      (xs(-s[0], -s[1]), "sign", "Both solutions have the wrong sign.")],
             f"Get the absolute value alone: ${ab} = {k}$. Then ${lin(m, b)} = {k}$ or ${lin(m, b)} = -{k}$. This gives {xs(*s)}.",
             "Get the absolute value alone before you split into two cases.", sol(f"{a}*Abs({m}*x+({b})) + ({c})", d, *s))


@Fp.kind("figure", 2, [(-2, 6, -4, 8), (-7, 1, -8, 2), (2, 7, 0, 8)])
def _(p, q, lo, hi):
    a, b = Q(p + q, 2), Q(q - p, 2)
    f = lambda u, v: f"$|{xm(u)}| = {rat(v)}$"
    return E("The two marked points on the number line are all the solutions of an equation $|x - a| = b$, where $a$ and $b$ are constants. Write the equation.",
             f(a, b), [(f(-a, b), "sign", f"The number between the bars is $0$ at the middle point, $x = {rat(a)}$."), (f(a, 2 * b), "whole-distance", "That is the distance between the two points. The distance from the middle is half of it."),
                       (f(p, q), "read-graph", "The middle point and the distance from it are needed, not the two points themselves.")],
             f"The points are ${p}$ and ${q}$. The middle is $\\frac{{{p} + {par(q)}}}{{2}} = {rat(a)}$, and each point is ${rat(b)}$ away from it. So the equation is {f(a, b)}.",
             "$|x - a|$ is the distance from $x$ to $a$. What point is equally far from both solutions?", sol(f"Abs(x-({a}))", b, p, q), fig=nline(lo, hi, 1, [("P", p), ("Q", q)]))


@Fp.kind("multi-step", 3, [("|x - 6| = 2x", "Abs(x-6)", "2*x", (2,), (-6,)), ("|2x - 5| = x - 1", "Abs(2*x-5)", "x-1", (2, 4), ()), ("|x - 10| = 3x - 2", "Abs(x-10)", "3*x-2", (3,), (-4,))])
def _(e, l, r, ok, bad):
    if bad:
        w = [(xs(*ok, *bad), "keeps-false", f"At $x = {bad[0]}$ the right side is negative. An absolute value never is."), (xs(*bad), "extraneous", f"At $x = {bad[0]}$ the right side is negative. An absolute value never is."), (xs(-ok[0]), "sign")]
        t = f"At $x = {bad[0]}$ the right side is ${sp_(r, bad[0])}$, which an absolute value cannot be. So only $x = {ok[0]}$ is a solution."
    else:
        w = [(xs(4), "one-of-two"), (xs(2), "one-of-two"), (xs(-2, -4), "sign", "Both solutions have the wrong sign.")]
        t = "The right side is positive for both numbers, so both are solutions."
    return E(f"What are all solutions of ${e}$?", xs(*ok), w, f"The two cases give {xs(*ok, *bad)}. {t}",
             "Solve both cases. Then test each number in the original equation.", sol(l, r, *ok) + nosol(l, r, *bad) + sol(l + "**2", f"({r})**2", *ok, *bad))


@Fp.kind("modelling", 2, [("A culture starts with $50$ bacteria. The number doubles every $3$ hours.", "After how many hours are there $1600$ bacteria?", 50, 2, 3, 1600, 5),
                          ("A video has $200$ views. The number of views triples every $4$ days.", "After how many days does it have $5400$ views?", 200, 3, 4, 5400, 3),
                          ("A sample contains $640$ mg of a substance. The amount halves every $6$ hours.", "After how many hours are $40$ mg left?", 640, Q(1, 2), 6, 40, 4)])
def _(s, q, a, b, t, e, k):
    r = Q(e, a)
    big_ = max(r, 1 / r)
    bb = rat(b) if b > 1 else "\\left(\\frac{1}{2}\\right)"
    return E(f"{s} {q}", n(k * t), [(n(k), "halfway", f"That is the number of periods. Each period is ${t}$ {'days' if 'days' in s else 'hours'} long."), (n(big_), "linear-model", "That is the factor between the two amounts, not a time."),
                                    (n(big_ * t / max(b, 1 / Q(b))), "linear-model", "The amount changes by the same factor in each period, not by the same number.")],
             f"${a} \\cdot {bb}^n = {e}$, where $n$ is the number of periods. So ${bb}^n = {rat(r)}$ and $n = {k}$. The time is ${k} \\cdot {t} = {k*t}$ {'days' if 'days' in s else 'hours'}.",
             "First find how many periods are needed.", [f"Eq({a}*Rational({Q(b).p},{Q(b).q})**{k}, {e})", f"Eq({k*t}/{t}, {k})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, "A new letter for a repeated part",
         "Look for a part that repeats, or for factors you can treat one by one.",
         "Reduce an equation to a quadratic, and solve a formula for one letter.",
         "Replace the repeated part, solve, and then go back to $x$.")


@G.kind("direct", 2, [(4, 9), (9, -4), (1, 25)])
def _(p, q):
    rts = [s * int(v**.5 + .5) for v in (p, q) if v > 0 for s in (-1, 1)]
    pos = [v for v in rts if v > 0]
    w = [(lst(p, q), "halfway", "Those are the values of $x^2$. Find $x$."), (lst(*pos), "one-of-two", "Each positive value of $x^2$ gives two values of $x$.")]
    w.append((lst(-3, -2, 2, 3), "keeps-false", "$x^2$ cannot be negative, so one of the two values gives no real solution.") if q < 0 else (lst(-p, -q, p, q), "no-root", "The square root of $x^2$ was not taken."))
    return E(f"What are all real solutions of ${po([1, 0, -(p+q), 0, p*q])} = 0$?", lst(*rts), w,
             f"Let $u = x^2$. Then ${po([1, -(p+q), p*q], 'u')} = 0$, so $u = {p}$ or $u = {q}$. " + (f"$x^2 = {q}$ has no real solution, and $x^2 = {p}$ gives $x = \\pm {pos[0]}$." if q < 0 else f"$x^2 = {p}$ gives $x = \\pm {pos[0]}$, and $x^2 = {q}$ gives $x = \\pm {pos[1]}$."),
             "Let $u = x^2$.", sol(ps([1, 0, -(p + q), 0, p * q]), 0, *rts))


@G.kind("multi-step", 3, [(3, -5), (7, -2), (4, -3)])
def _(r, s):
    b = -(r + s)
    v = f"{'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}\\sqrt{{x}}"
    return E(f"What are all solutions of $x {v} = {-r*s}$?",
             xs(r * r), [(xs(r * r, s * s), "keeps-false", f"At $x = {s*s}$ the root is ${-s}$, not ${s}$."), (xs(s * s), "extraneous", f"At $x = {s*s}$ the root is ${-s}$, not ${s}$."),
                         (xs(r), "halfway", "That is $\\sqrt{x}$. Square it.")],
             f"Let $u = \\sqrt{{x}}$. Then ${po([1, b, r*s], 'u')} = 0$, so $u = {r}$ or $u = {s}$. A root is not negative, so $\\sqrt{{x}} = {r}$ and $x = {r*r}$.",
             "Let $u = \\sqrt{x}$. Then $x = u^2$.", sol(f"x + ({b})*sqrt(x)", -r * s, r * r) + nosol(f"x + ({b})*sqrt(x)", -r * s, s * s))


@G.kind("multi-step", 3, [(2, 1, 3), (3, 1, 2), (2, 0, 3)])
def _(b, p, q):
    u, v = b**p, b**q
    return E(f"What are all solutions of ${b*b}^x - {u+v} \\cdot {b}^x + {u*v} = 0$?",
             xs(p, q), [(xs(u, v), "halfway", f"Those are the values of ${b}^x$. Find $x$."), (xs(q), "one-of-two", f"There is a second value of ${b}^x$."), (xs(-p, -q), "sign", f"Test $x = {-q}$ in the equation. It does not fit.")],
             f"${b*b}^x = ({b}^x)^2$. With $u = {b}^x$ we get ${po([1, -(u+v), u*v], 'u')} = 0$, so $u = {u}$ or $u = {v}$. ${b}^x = {u}$ gives $x = {p}$, and ${b}^x = {v}$ gives $x = {q}$.",
             f"Write ${b*b}^x$ with the base ${b}$.", sol(f"{b*b}**x - {u+v}*{b}**x + {u*v}", 0, p, q))


@G.kind("multi-step", 3, [("The time $T$ of one swing of a pendulum with length $L$ is $T = 2\\pi\\sqrt{\\frac{L}{g}}$, where $g$ is a constant.", "L", "\\frac{gT^2}{4\\pi^2}", [("\\frac{gT^2}{2\\pi}", "The factor $2\\pi$ has to be squared too."), ("\\frac{gT}{4\\pi^2}", "$T$ has to be squared too."), ("\\frac{T^2}{4\\pi^2 g}", "$g$ divides $L$, so it moves to the other side as a factor.")], "Divide by $2\\pi$: $\\frac{T}{2\\pi} = \\sqrt{\\frac{L}{g}}$. Square: $\\frac{T^2}{4\\pi^2} = \\frac{L}{g}$. Multiply by $g$: $L = \\frac{gT^2}{4\\pi^2}$.", "Get the root alone, then square both sides.", ["Eq((2*pi*sqrt(L/g)).subs(L, g*9/(4*pi**2)).subs(g, 5), 3)"]),
                          ("For a lens, $\\frac{1}{f} = \\frac{1}{u} + \\frac{1}{v}$.", "v", "\\frac{fu}{u - f}", [("u - f", "A reciprocal of a difference is not a difference of reciprocals."), ("\\frac{fu}{f - u}", "The terms in the denominator were subtracted in the wrong order."), ("\\frac{fu}{u + f}", "$\\frac{1}{u}$ must be subtracted, not added.")], "$\\frac{1}{v} = \\frac{1}{f} - \\frac{1}{u} = \\frac{u - f}{fu}$. Take the reciprocal of both sides: $v = \\frac{fu}{u - f}$.", "Get $\\frac{1}{v}$ alone and write the other side as one fraction.", ["Eq(simplify(1/u + 1/(f*u/(u-f)) - 1/f), 0)"]),
                          ("After two years, $P$ dollars grow to $A = P(1 + r)^2$ dollars, where $r$ is positive.", "r", "\\sqrt{\\frac{A}{P}} - 1", [("\\sqrt{\\frac{A}{P} - 1}", "Take the root before you subtract $1$."), ("\\frac{A}{P} - 1", "The square on the bracket was not undone."), ("\\sqrt{\\frac{A}{P}} + 1", "The $1$ moves to the other side with the opposite sign.")], "Divide by $P$: $(1 + r)^2 = \\frac{A}{P}$. Since $1 + r$ is positive, $1 + r = \\sqrt{\\frac{A}{P}}$. Subtract $1$: $r = \\sqrt{\\frac{A}{P}} - 1$.", "Undo the steps from the outside: first $P$, then the square, then the $1$.", ["Eq(7*(1 + (sqrt(Rational(63,7)) - 1))**2, 63)", "Eq(simplify((1 + (sqrt(x) - 1))**2 - x), 0)"])])
def _(s, v, a, w, why, h, ch):
    f = lambda t: f"${v} = {t}$"
    others = {"L": "$T$ and $g$", "v": "$f$ and $u$", "r": "$A$ and $P$"}[v]
    return E(f"{s} Write ${v}$ in terms of {others}.", f(a), [(f(t), "rearrange", y) for t, y in w], why, h, ch)


@G.kind("direct", 2, [(4, 3), (-2, 5), (5, 2)])
def _(r, k):
    cs = [1, -r, -k * k, r * k * k]
    return E(f"What are all solutions of ${po(cs)} = 0$?", lst(r, k, -k),
             [(lst(r, k), "one-of-two", f"$x^2 = {k*k}$ has two solutions."), (lst(-r, k, -k), "sign", f"The factor ${xm(r)}$ is $0$ at $x = {r}$."),
              (lst(r, k * k), "no-root", f"The equation $x^2 = {k*k}$ still has to be solved.")],
             f"Group the terms: $x^2({xm(r)}) - {k*k}({xm(r)}) = 0$, so $({xm(r)})(x^2 - {k*k}) = 0$. This gives $x = {r}$ and $x = \\pm {k}$.",
             "Take a common factor out of the first two terms, and out of the last two.", sol(ps(cs), 0, r, k, -k))


@G.kind("compare", 3, [((1, -4, 9), (1, -3, -10), "product"), ((1, 2, 5), (1, -7, 6), "sum"), ((1, 1, 3), (3, -5, -6), "product")])
def _(p, q, w):
    f = (lambda c: Q(c[2], c[0])) if w == "product" else (lambda c: Q(-c[1], c[0]))
    v = f(q)
    tr = f(p) * f(q) if w == "product" else f(p) + f(q)
    dp, dq = (c[1]**2 - 4*c[0]*c[2] for c in (p, q))
    root = lambda s: f"(({-q[1]}) {s} sqrt({dq}))/{2*q[0]}"
    return E(f"What is the {w} of all real solutions of $({po(p)})({po(q)}) = 0$?",
             n(v), [(n(tr), "no-real", "One of the two factors is never $0$ for real $x$. It must not be used."), (n(f(p)), "no-real", "This comes from the factor that has no real zeros."),
                    (n(-v), "sum-product")],
             f"The discriminant of ${po(p)}$ is ${dp}$, which is negative, so this factor gives no real solution. The discriminant of ${po(q)}$ is ${dq}$, so it gives two. Their {w} is $" + ("\\frac{c}{a}" if w == "product" else "-\\frac{b}{a}") + f" = {rat(v)}$.",
             "Check how many real solutions each factor gives.", [f"{dp} < 0", f"{dq} > 0", f"Eq(simplify({root('+')} {'*' if w == 'product' else '+'} {root('-')}), {v})"])


# ---------------------------------------------------------------- Challenge
H = Part("Challenge", 3, "Challenge",
         "Think about the structure or a graph before you calculate.",
         "Decide how solutions depend on a constant.",
         "Check special cases: a zero coefficient, a boundary value, a negative root.")


@H.kind("reverse", 4, [(6, 3), (10, 5), (-12, 4)])
def _(b, c):
    v = Q(b * b, 4 * c)
    K = lambda *a: " or ".join(f"$k = {rat(t)}$" for t in sorted(map(Q, a)))
    return E(f"For what values of the constant $k$ does the equation $kx^2 {sg(b)}x {sg(c)} = 0$ have exactly one real solution? Find all of them.",
             K(0, v), [(K(v), "one-of-two", "What happens when $k = 0$? The equation is then linear."), (K(0, -v), "discriminant", "Check the sign in $b^2 - 4ac$."), (K(0, 4 * v), "discriminant", "The factor $4$ in $b^2 - 4ac$ was not used.")],
             f"If $k = 0$, the equation is ${lin(b, c)} = 0$, which has one solution. If $k$ is not $0$, the discriminant must be $0$: ${b*b} - {4*c}k = 0$, so $k = {rat(v)}$. Both values work.",
             "The equation is quadratic only when $k$ is not $0$.", [f"Eq(({b})**2 - 4*{v}*{c}, 0)", f"Eq(({b})*Rational({-c},{b}) + {c}, 0)" if b > 0 else f"Eq(({b})*Rational({c},{-b}) + {c}, 0)"])


@H.kind("multi-step", 5, [(-7, 3, "+", 2), (4, -6, "+", 1), (-5, 2, "*", 2)])
def _(b, c, op, t):
    if op == "+":
        s, p = -b + 2 * t, c - b * t + t * t
        nw = f"$r + {t}$ and $s + {t}$"
        w = [([1, b + 2 * t, c + b * t + t * t], "sign", f"This equation has the solutions $r - {t}$ and $s - {t}$."), ([1, -s, c], "sum-product", "The sum was changed, but the product changes too."), ([1, -s, c + t * t], "sum-product", f"The product $(r + {t})(s + {t})$ also contains ${'' if t == 1 else t}r + {'' if t == 1 else t}s$.")]
        ex_ = f"The new sum is ${-b} + {2*t} = {s}$. The new product is $rs + {'' if t == 1 else t}(r + s) + {t*t} = {c} {sg(-b*t)} + {t*t} = {p}$."
        sub = f"(x - {t})"
    else:
        s, p = -b * t, c * t * t
        nw = f"${t}r$ and ${t}s$"
        w = [([1, -s, c * t], "sum-product", f"Both solutions are multiplied by ${t}$, so the product is multiplied by ${t*t}$."), ([1, b, p], "sum-product", "The product was changed, but the sum changes too."), ([1, s, p], "sign", "The coefficient of $x$ is the opposite of the sum.")]
        ex_ = f"The new sum is ${t} \\cdot {-b} = {s}$. The new product is ${t*t}rs = {t*t} \\cdot {c} = {p}$."
        sub = f"(x/{t})"
    r1 = f"(({-b} + sqrt({b*b-4*c}))/2)"
    r2 = f"(({-b} - sqrt({b*b-4*c}))/2)"
    g = (lambda r: f"({r} + {t})") if op == "+" else (lambda r: f"({r} * {t})")
    eqn = lambda cs: f"${po(cs)} = 0$"
    return E(f"The solutions of ${po([1, b, c])} = 0$ are $r$ and $s$. Write a quadratic equation of the form $x^2 + bx + c = 0$ whose solutions are {nw}.",
             eqn([1, -s, p]), [(eqn(a), tg, y) for a, tg, y in w],
             f"From the given equation, $r + s = {-b}$ and $rs = {c}$. {ex_} So the equation is {eqn([1, -s, p])}.",
             "You need only the sum and the product of the new solutions.", [f"Eq(simplify({g(r1)} + {g(r2)}), {s})", f"Eq(simplify(expand({g(r1)} * {g(r2)})), {p})"])


@H.kind("reverse", 4, [(40, 3, 5), (24, 5, 3), (36, 9, 3)])
def _(c, d, s):
    r = s + d
    k = r + s
    return E(f"The solutions of $x^2 - kx + {c} = 0$ differ by ${d}$, where $k$ is a positive constant. What is the value of $k$?",
             n(k), [(n(k * k), "halfway", "That is $k^2$. Take the root."), (n(r), "halfway", "That is the larger solution. The question asks for $k$."), (n(-k), "sign", "$k$ is positive.")],
             f"The solutions differ by $\\sqrt{{k^2 - 4 \\cdot {c}}}$. So $k^2 - {4*c} = {d*d}$, $k^2 = {k*k}$ and $k = {k}$. Check: the solutions are ${s}$ and ${r}$.",
             "Subtract the two solutions that the quadratic formula gives.", [f"Eq(sqrt({k}**2 - 4*{c}), {d})", f"Eq({s}**2 - {k}*{s} + {c}, 0)"])


@H.kind("reverse", 5, [(6, 5), (4, -5), (10, 9)])
def _(b, c):
    h = b // 2
    v = h * h - c
    return E(f"For what value of the constant $k$ does $|{po([1, -b, c])}| = k$ have exactly three real solutions?",
             n(v), [(n(-v), "sign", "An absolute value is never negative. Without the bars the lowest value is negative, with them it is positive."), (n(0), "count", "For $k = 0$ there are only two solutions."),
                    (n(h), "halfway", "That is the $x$-coordinate of the turning point."), (n(abs(c)), "count", "That is the height at $x = 0$. The height of the turning point matters.")],
             f"${po([1, -b, c])} = (x - {h})^2 - {v}$, so its lowest value is ${-v}$. The bars turn this part up to the height ${v}$. The line $y = k$ meets the new graph three times only at this height: twice on the outer parts and once at $x = {h}$. So $k = {v}$. You can check this on a graph.",
             "Think of the graph. What do the bars do to the part below the $x$-axis?",
             [f"Eq(({b})**2 - 4*({c} + {v}), 0)", f"({b})**2 - 4*({c} - {v}) > 0", f"Eq({h}**2 - {b}*{h} + ({c}), {-v})"])


@H.kind("figure", 5, [(4,), (2,), (3,)])
def _(a):
    t = a + Q(1, 4)
    path = [(round(-a + (i / 40 * (6 + a)**.5)**2, 4), round(i / 40 * (6 + a)**.5, 4)) for i in range(41)]
    I = lambda l, s1, s2, r: f"${l} {s1} k {s2} {r}$"
    T = f"\\frac{{{t.p}}}{{{t.q}}}"
    return E(f"The graph of $y = \\sqrt{{x + {a}}}$ is shown. For what values of the constant $k$ does the equation $\\sqrt{{x + {a}}} = x + k$ have two real solutions? Write one inequality with two bounds.",
             I(a, "\\le", "<", T), [(f"$k < {T}$", "keeps-false", f"This is the condition after squaring. When $k < {a}$, one of the two numbers is a false solution."),
                                    (I(a, "<", "<", T), "strict", f"At $k = {a}$ the line starts at the end point of the graph and meets it once more. That is two solutions."),
                                    (I(a, "\\le", "\\le", T), "strict", f"At $k = {T}$ the line only touches the graph. That is one solution.")],
             f"Let $u = \\sqrt{{x + {a}}}$, so $u \\ge 0$ and $x = u^2 - {a}$. The equation becomes $u^2 - u + (k - {a}) = 0$. Two different solutions need $1 - 4(k - {a}) > 0$, so $k < {T}$. Both must be at least $0$, so their product $k - {a}$ cannot be negative: $k \\ge {a}$.",
             f"Slide the line $y = x + k$ upward. Look at the line through the end point of the graph and the line that only touches it.",
             [f"Eq(1 - 4*({t} - {a}), 0)", f"Eq(sqrt(-{a} + {a}), -{a} + {a})", f"Eq(sqrt({1-a} + {a}), {1-a} + {a})", f"Eq(sqrt(Rational(1,4)), {Q(1,4) - a} + {t})"], fig=plane(paths=[path], points=[(-a, 0)]))


PARTS = [A, B, C, D, Ep, Fp, G, H]
