# -*- coding: utf-8 -*-
"""SAT Math · Linear equations in two variables.

Skill: pass between a line, its points, its equation in any form and the
situation it describes, and use slope to handle parallel and perpendicular
lines.
What goes wrong: slope turned over or with the wrong sign, the sign of B lost
in Ax + By = C, the two intercepts mixed up, a slope multiplied into only one
term, only half of the negative reciprocal, the first row of a table taken
for the y-intercept, the units of a rate ignored.
Can do it: find an unknown constant from a fact about the line, and explain
what stays the same when a line is moved, reflected or rescaled.
"""
from bank_kit import E, F, Part, Q, S, WHY, dec, lin, plane, pt, rat, sg, table

ENGLISH = True
UNIT, PREFIX = "linear-equations-two-variables", "sat-l2"
TITLE = "Linear Equations in Two Variables"
BLURB = "Slope and intercepts in every form of an equation, lines from points, graphs and tables, parallel and perpendicular lines, and the equations that describe real situations."
MASTERY = {
    "skill": "Move between a line, its points, its equation and the situation it describes, and use slope to compare lines.",
    "mistakes": [
        "Turning the slope over, or subtracting the coordinates in different orders.",
        "Losing the minus sign when $Ax + By = C$ is solved for $y$.",
        "Mixing up the two intercepts.",
        "Turning the slope over without changing its sign for a perpendicular line.",
        "Taking the first $y$ of a table for the $y$-intercept.",
    ],
    "canDo": "Find an unknown constant from a fact about a line, and write the equation of a line from a graph, a table or a story.",
}
WHY.update({
    "slope-inverted": "The slope is turned over. It is the change in $y$ divided by the change in $x$.",
    "slope-sign": "The slope has the wrong sign.",
    "sign": "A sign was lost on the way.",
    "arith": "There is a slip in the working. Put your answer back into the problem to check it.",
    "intercepts-swapped": "The two intercepts are mixed up. On the $y$-axis $x = 0$, and on the $x$-axis $y = 0$.",
    "wrong-quantity": "That is another quantity from this problem. Read the last sentence again.",
    "distribute-first-term-only": "The slope multiplies both terms in the brackets.",
    "not-divided": "Every term must be divided by the coefficient of $y$.",
    "first-row-intercept": "The first point of the table is not at $x = 0$, so its $y$ is not the $y$-intercept.",
    "reciprocal-only": "The slope was turned over, but its sign must change too.",
    "negated-only": "The sign was changed, but the slope must be turned over too.",
    "parallel-perpendicular": "That is the condition for the other relation. Parallel lines have equal slopes, perpendicular slopes have the product $-1$.",
    "shift-direction": "The line moved the wrong way.",
    "unit": "The unit of time changed, so the rate changes too.",
    "roles-swapped": "The starting amount and the rate have changed places.",
})


def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def ws(*w, f=n):
    return [(f(v), *r) for v, *r in w]


def eq(m, b):
    return f"$y = {lin(m, b)}$"


def es(*w):
    return [(eq(*v), *r) for v, *r in w]


def std(a, b, c, x="x", y="y"):
    """ax + by = c as printed."""
    return f"{lin(a, 0, x)} {'-' if b < 0 else '+'} {lin(abs(Q(b)), 0, y)} = {rat(c)}"


def P_(x, y):
    return f"${pt(x, y)}$"


def on(m, b, *pts):
    return [f"Eq({S(m)}*({S(x)})+({S(b)}), {S(y)})" for x, y in pts]


def grid(**kw):
    return plane(x=(-6, 6), y=(-6, 6), **kw)


# ---------------------------------------------------------------- A
A = Part("A", 1, "Slope and points",
         "Slope tells how $y$ changes when $x$ changes. Use it to move along the line.",
         "Read a slope from a graph and use it to reach other points of the line.",
         "Slope is the change in $y$ divided by the change in $x$, both taken in the same order.")


@A.kind("figure", 1, [((-4, -2), (2, 2)), ((-3, 4), (5, -2)), ((-1, -5), (3, 5))])
def _(p, q):
    m = Q(q[1] - p[1], q[0] - p[0])
    return E("What is the slope of the line in the figure? Two of its points are marked.",
             n(m), ws((1 / m, "slope-inverted"), (-m, "slope-sign", "Look at the line from left to right. Does it go up or down?"), (-1 / m, "slope-inverted", "The slope is turned over and has the wrong sign."), (p[1] - m * p[0], "wrong-quantity", "That is the $y$-intercept.")),
             f"From {P_(*p)} to {P_(*q)}, $x$ grows by ${q[0] - p[0]}$ and $y$ changes by ${q[1] - p[1]}$. The slope is $\\frac{{{q[1] - p[1]}}}{{{q[0] - p[0]}}} = {rat(m)}$.",
             "Count the squares across and the squares up or down between the marked points.", [f"Eq(Rational({q[1]}-({p[1]}), {q[0]}-({p[0]})), {S(m)})"],
             fig=grid(lines=[(m, p[1] - m * p[0])], points=[p, q]))


@A.kind("reverse", 1, [((2, 5), (6, 11), 23, "x"), ((-3, 7), (1, -1), 4, "y"), ((-6, 1), (10, 9), 7, "x")])
def _(p, q, v, w):
    m = Q(q[1] - p[1], q[0] - p[0])
    k = p[0] + (v - p[1]) / m if w == "x" else p[1] + m * (v - p[0])
    t = f"$(k,\\ {v})$" if w == "x" else f"$({v},\\ k)$"
    if w == "x":
        bad = ws((p[0] + (v - p[1]) * m, "slope-inverted", f"$y$ changes by ${v - p[1]}$. Divide this by the slope to get the change in $x$."), (p[0] + v - p[1], "arith", "The slope is not $1$, so $x$ and $y$ do not change equally."), (p[1] + m * (v - p[0]), "intercepts-swapped", f"${v}$ is the $y$-coordinate of that point, not the $x$-coordinate."), (k - p[0], "arith", f"That is only the change in $x$ from {P_(*p)}."))
    else:
        bad = ws((p[1] - m * (v - p[0]), "slope-sign"), (m * (v - p[0]), "arith", f"That is only the change in $y$ from {P_(*p)}."), (p[1] + (v - p[0]) / m, "slope-inverted"), (p[0] + (v - p[1]) / m, "intercepts-swapped"))
    return E(f"The points {P_(*p)}, {P_(*q)} and {t} lie on one line. What is the value of $k$?",
             n(k), bad,
             f"The slope is $\\frac{{{q[1]} - {p[1] if p[1] >= 0 else f'({p[1]})'}}}{{{q[0]} - {p[0] if p[0] >= 0 else f'({p[0]})'}}} = {rat(m)}$. " + (f"$y$ goes from ${p[1]}$ to ${v}$, a change of ${v - p[1]}$, so $x$ changes by ${v - p[1]} \\div {rat(m)} = {rat(k - p[0])}$ and $k = {rat(k)}$." if w == "x" else f"$x$ goes from ${p[0]}$ to ${v}$, a change of ${v - p[0]}$, so $y$ changes by ${v - p[0]} \\cdot ({rat(m)}) = {rat(k - p[1])}$ and $k = {rat(k)}$."),
             "Find the slope from the two complete points first.", [f"Eq(det(Matrix([[{q[0]}-({p[0]}), {q[1]}-({p[1]})], [{S(k) if w == 'x' else v}-({p[0]}), {v if w == 'x' else S(k)}-({p[1]})]])), 0)"])


@A.kind("multi-step", 2, [(6, -4, 1, 7, 10), (8, 6, -3, 2, 9), (4, -10, 2, 3, 0)])
def _(dx, dy, x0, y0, x):
    m = Q(dy, dx)
    y = y0 + m * (x - x0)
    return E(f"On a line in the $xy$-plane, $y$ {'increases' if dy > 0 else 'decreases'} by ${abs(dy)}$ each time $x$ increases by ${dx}$. The line passes through {P_(x0, y0)}. What is the $y$-coordinate of the point of the line with $x = {x}$?",
             n(y), ws((y0 - m * (x - x0), "slope-sign"), (y0 + m * x, "arith", f"The line has the height ${y0}$ at $x = {x0}$, not at $x = 0$."), (y0 + dy, "arith", f"That is the height after $x$ increases by ${dx}$."), (y0 + dy * (x - x0), "arith", f"$y$ changes by ${dy}$ for every ${dx}$ units of $x$, not for every one."), (y - y0, "arith", "That is only the change in $y$.")),
             f"The slope is ${rat(m)}$. From $x = {x0}$ to $x = {x}$ the change is ${x - x0}$, so $y = {y0} + {rat(m) if m > 0 else f'({rat(m)})'} \\cdot ({x - x0}) = {rat(y)}$.",
             "How much does $y$ change when $x$ increases by $1$?", [f"Eq({y0}+Rational({dy},{dx})*({x}-({x0})), {S(y)})"])


LN = [("the least slope", {"k": (2, 1), "l": (Q(1, 2), -4), "m": (-1, 3), "n": (-3, -2)}, "n", {"m": "That line goes down, but line $n$ goes down faster. A slope of $-3$ is less than $-1$.", "l": "Its slope is positive. A line that goes down has a smaller slope.", "k": "That line has the greatest slope."}, "The slopes are $k: 2$, $l: \\frac{1}{2}$, $m: -1$ and $n: -3$. The least number is $-3$."),
      ("the greatest slope", {"k": (-4, 1), "l": (1, 3), "m": (Q(1, 3), -4), "n": (Q(-1, 2), -3)}, "l", {"k": "That line is the steepest, but it goes down. Its slope is negative.", "m": "That slope is positive, but line $l$ goes up faster.", "n": "That line goes down, so its slope is negative."}, "The slopes are $k: -4$, $l: 1$, $m: \\frac{1}{3}$ and $n: -\\frac{1}{2}$. The greatest number is $1$."),
      ("the slope closest to $0$", {"k": (Q(-1, 3), 4), "l": (1, -1), "m": (3, 3), "n": (Q(-3, 2), -2)}, "k", {"n": "That is the least slope, but it is not the closest to $0$.", "l": "Its slope is $1$. Another line is flatter.", "m": "That line is the steepest, so its slope is the farthest from $0$."}, "The slopes are $k: -\\frac{1}{3}$, $l: 1$, $m: 3$ and $n: -\\frac{3}{2}$. The flattest line has the slope closest to $0$.")]


@A.kind("compare", 2, [0, 1, 2])
def _(i):
    w, L, a, fb, why = LN[i]
    M = [Q(v[0]) for v in L.values()]
    me = S(L[a][0])
    ch = {0: f"Eq(Min({','.join(map(S, M))}), {me})", 1: f"Eq(Max({','.join(map(S, M))}), {me})", 2: f"Eq(Min({','.join(f'Abs({S(v)})' for v in M)}), Abs({me}))"}[i]
    return E(f"The figure shows the lines $k$, $l$, $m$ and $n$. One of them has {w}. Write its letter.",
             f"${a}$", [(f"${q}$", "slope-sign", t) for q, t in fb.items()], why,
             "Lines that go down from left to right have negative slopes.", [ch], fig=grid(lines=[(*v, q) for q, v in L.items()]))


@A.kind("modelling", 3, [(Q(3, 4), 1, 20), (Q(-2, 5), 3, 30), (Q(5, 6), -2, 42)])
def _(m, b, X_):
    k = X_ // m.q + 1
    return E(f"A line has slope ${rat(m)}$ and passes through {P_(0, b)}. How many points of the line with $0 \\le x \\le {X_}$ have two integer coordinates?",
             n(k), ws((k - 1, "arith", f"The point {P_(0, b)} counts too."), (X_ + 1, "arith", "For most integer values of $x$, the value of $y$ is not an integer."), (X_ // abs(m.p) + 1, "slope-inverted", "The denominator of the slope is the step in $x$."), (k + 1, "arith")),
             f"From one such point to the next, $x$ grows by ${m.q}$ and $y$ changes by ${m.p}$. So $x = 0, {m.q}, {2 * m.q}, \\dots, {X_}$, which is ${X_} \\div {m.q} + 1 = {k}$ points.",
             f"Start at {P_(0, b)}. What is the smallest step in $x$ that gives another integer $y$?", [f"Eq(floor({X_}/denom({S(m)}))+1, {k})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Forms and intercepts",
         "Every point of an axis has one coordinate equal to $0$.",
         "Read slope and intercepts from an equation in any form.",
         "Solve for $y$ to see the slope. Put $y = 0$ or $x = 0$ to find an intercept.")


@B.kind("direct", 1, [(5, -2, 14), (-3, 4, 20), (6, 9, -12)])
def _(a, b, c):
    m, k = Q(-a, b), Q(c, b)
    return E(f"Write the equation ${std(a, b, c)}$ in the form $y = mx + b$.",
             eq(m, k), es(((-m, k), "slope-sign", "The $x$ term changes its sign when it moves to the other side."), ((m, -k), "sign", f"The constant ${c}$ is divided by ${b}$, so check its sign."), ((m, c), "not-divided"), ((1 / m, k), "slope-inverted")),
             f"${lin(b, 0, 'y')} = {lin(-a, c)}$. Dividing every term by ${b}$ gives $y = {lin(m, k)}$.",
             "Move the $x$ term first, then divide every term by the coefficient of $y$.", on(m, k, (0, k), (Q(c, a), 0)) + [f"Eq({a}*1+({b})*({S(m)}+({S(k)})), {c})"])


@B.kind("recall", 2, [(6, -4), (5, 3), (-8, 6)])
def _(p, q):
    m = Q(-q, p)
    f = lambda v, x: f"\\frac{{{x}}}{{{abs(v)}}}"
    t = f"{'-' if p < 0 else ''}{f(p, 'x')} {'-' if q < 0 else '+'} {f(q, 'y')} = 1"
    return E(f"What is the slope of the line ${t}$?",
             n(m), ws((-m, "slope-sign"), (1 / m, "slope-inverted"), (Q(1, p), "not-divided", "That is the coefficient of $x$. The equation is not solved for $y$ yet."), (-1 / m, "slope-inverted", "The slope is turned over and has the wrong sign.")),
             f"With $y = 0$ we get $x = {p}$, and with $x = 0$ we get $y = {q}$. The line passes through {P_(p, 0)} and {P_(0, q)}, so its slope is $\\frac{{{q} - 0}}{{0 - {p if p > 0 else f'({p})'}}} = {rat(m)}$.",
             "Both intercepts can be read from this form. Then you have two points.", [f"Eq(solve(x/({p})+y/({q})-1, y)[0].coeff(x), {S(m)})"])


@B.kind("reverse", 2, [("kx - 5y = 30", "x", -6, -5, 5, "-6k = 30", "k*x-5*y-30"), ("4x + ky = 36", "y", -9, -4, 4, "-9k = 36", "4*x+k*y-36"), ("kx + 2y = k + 10", "x", 3, 5, Q(10, 3), "3k = k + 10", "k*x+2*y-k-10")])
def _(t, w, v, k, bad, s, ex):
    p, o = ((v, 0), "y") if w == "x" else ((0, v), "x")
    return E(f"In the equation ${t}$, $k$ is a constant. The graph crosses the ${w}$-axis at {P_(*p)}. What is the value of $k$?",
             n(k), ws((bad, "sign" if bad == -k else "arith", "A sign was lost on the way." if bad == -k else "There is a $k$ on the right side too."), (1 / Q(k), "slope-inverted", "The division was done the wrong way round."), (v, "wrong-quantity", "That is the intercept, not $k$."), (2 * k, "arith")),
             f"At {P_(*p)} the term with ${o}$ is $0$. So ${s}$ and $k = {k}$.",
             "Put the coordinates of the intercept into the equation.", [f"Eq(({ex}).subs(k, {k}).subs(x, {p[0]}).subs(y, {p[1]}), 0)"])


@B.kind("figure", 2, [(4, -3, 12), (-5, 2, 10), (-6, -4, 12)])
def _(p, q, c):
    a, b = Q(c, p), Q(c, q)
    return E(f"The figure shows the graph of $ax + by = {c}$, where $a$ and $b$ are constants. What is the value of $a + b$?",
             n(a + b), ws((p + q, "wrong-quantity", "That is the sum of the intercepts, not of $a$ and $b$."), (a - b, "sign"), (a, "wrong-quantity", "That is the value of $a$ alone."), (b, "wrong-quantity", "That is the value of $b$ alone.")),
             f"The line passes through {P_(p, 0)} and {P_(0, q)}. So ${lin(p, 0, 'a')} = {c}$ and ${lin(q, 0, 'b')} = {c}$, which gives $a = {a}$, $b = {b}$ and $a + b = {a + b}$.",
             "Each intercept makes one of the two terms equal to $0$.", [f"Eq({a}*({p}), {c})", f"Eq({b}*({q}), {c})", f"Eq(Rational({c},{p})+Rational({c},{q}), {a + b})"],
             fig=grid(lines=[(Q(-q, p), q)]))


@B.kind("reverse", 2, [((1, 0), (2, 0), 3, 4, 55), ((1, 0), (1, -3), 2, 5, 13), ((3, 0), (1, 1), 1, -2, 4)])
def _(u, v, a, b, c):
    p = Q(c - b * v[1] - a * u[1], a * u[0] + b * v[0])
    X_, Y_ = lin(*u, "p"), lin(*v, "p")
    y = v[0] * p + v[1]
    x = u[0] * p
    return E(f"The point $({X_},\\ {Y_})$ lies on the graph of ${std(a, b, c)}$. What is the value of $p$?",
             n(p), ws(*([(x, "wrong-quantity", "That is the $x$-coordinate of the point.")] if x != p else []), *([(y, "wrong-quantity", "That is the $y$-coordinate of the point.")] if y != p else []), (Q(c - v[1], a * u[0] + b * v[0]) if v[1] else Q(c, a * u[0] + v[0]), "distribute-first-term-only", f"The coefficient of $y$ multiplies the whole of ${Y_}$."), (Q(c + b * v[1], a * u[0] + b * v[0]) if v[1] else Q(c, a + b), "arith", "Both coordinates depend on $p$. Write each of them with its own coefficient." if not v[1] else "A sign was lost when the constant was moved."), (Q(c, a * u[0]), "arith", "The $y$ term is missing.")),
             f"Put the coordinates in: ${lin(a, 0, f'({X_})' if u[0] != 1 and a != 1 else X_)} {'-' if b < 0 else '+'} {abs(b)}({Y_}) = {c}$. So ${lin(a * u[0] + b * v[0], b * v[1], 'p')} = {c}$ and $p = {p}$.",
             "The coordinates of a point on the graph make the equation true.", [f"Eq({a}*({u[0]}*{p})+({b})*({v[0]}*{p}+({v[1]})), {c})"])


@B.kind("find-the-mistake", 2, [("Nora", -2, -3, 5), ("Ivan", 3, 4, 1), ("Mei", Q(1, 2), -6, -4)])
def _(who, m, h, k):
    bad, good = -h + k, -m * h + k
    return E(f"{who} rewrites $y {sg(-k)} = {lin(m, 0, f'({lin(1, -h)})')}$ as {eq(m, bad)}. This is not correct. Write the equation correctly in the form $y = mx + b$.",
             eq(m, good), es(((m, bad), "distribute-first-term-only"), ((m, m * h + k), "sign"), ((m, -m * h - k), "sign", f"The number ${-k}$ on the left changes its sign when it moves."), ((m, k), "arith", "The constant in the brackets was left out.")),
             f"${rat(m)}$ multiplies both terms: $y {sg(-k)} = {lin(m, -m * h)}$. Then $y = {lin(m, good)}$.",
             f"Both sides must agree at $x = {h}$. There $y$ is ${k}$.", on(m, good, (h, k)) + [f"Ne({S(m)}*({h})+({bad}), {k})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Building a line",
         "Two facts are enough: two points, or a point and a slope.",
         "Write the equation of a line from points, a table or a condition.",
         "Find the slope first, then use one point to find the constant term.")


@C.kind("direct", 1, [((-5, 1), (10, 7)), ((-3, 8), (9, -8)), ((2, -3), (8, 6))])
def _(p, q):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    return E(f"A line passes through {P_(*p)} and {P_(*q)}. Write its equation in the form $y = mx + b$.",
             eq(m, b), es(((m, p[1]), "arith", f"${p[1]}$ is the height at $x = {p[0]}$, not at $x = 0$."), ((-m, p[1] + m * p[0]), "slope-sign"), ((1 / m, p[1] - p[0] / m), "slope-inverted"), ((m, p[1] + m * p[0]), "sign")),
             f"The slope is $\\frac{{{q[1] - p[1]}}}{{{q[0] - p[0]}}} = {rat(m)}$. From {P_(*p)}: ${p[1]} = {rat(m)} \\cdot ({p[0]}) + b$, so $b = {rat(b)}$.",
             "Find the slope, then put one point into $y = mx + b$.", on(m, b, p, q))


@C.kind("figure", 2, [((3, 7, 12), -2, 18), ((-5, 1, 10), 3, -21), ((4, 10, 12), Q(1, 2), 5)])
def _(X_, m, b):
    r = -b / Q(m)
    Y = [m * x + b for x in X_]
    return E(f"The table shows three points of a line. At what value of $x$ does the line cross the $x$-axis?{table(['$x$', *map(n, X_)], [['$y$', *map(n, Y)]])}",
             n(r), ws((b, "intercepts-swapped"), (-r, "sign"), (Y[0], "first-row-intercept"), (m, "wrong-quantity", "That is the slope.")),
             f"The slope is $\\frac{{{rat(Y[1])} - {rat(Y[0]) if Y[0] >= 0 else f'({rat(Y[0])})'}}}{{{X_[1]} - {X_[0] if X_[0] >= 0 else f'({X_[0]})'}}} = {rat(m)}$, and the line is $y = {lin(m, b)}$. With $y = 0$ we get $x = {rat(r)}$.",
             "The columns are not equally spaced. Find the slope from two of them.", on(m, b, *zip(X_, Y)) + [f"Eq({S(m)}*({S(r)})+({b}), 0)"])


@C.kind("explain", 2, [("(k - 1,\\ 4)", "(7,\\ 9)", "vertical", 8, "k - 1 = 7", (6, 10, 5), "k-1", "7"), ("(2,\\ 3k)", "(-5,\\ k + 8)", "horizontal", 4, "3k = k + 8", (2, 8, -4), "3*k", "k+8"), ("(2k + 1,\\ 3)", "(k - 4,\\ -2)", "vertical", -5, "2k + 1 = k - 4", (-3, Q(-5, 3), -1), "2*k+1", "k-4")])
def _(p, q, w, k, s, bad, L, R):
    c = "x" if w == "vertical" else "y"
    return E(f"The line through $({p[1:-1]})$ and $({q[1:-1]})$ is {w}. What is the value of $k$?",
             n(k), ws(*[(v, "arith", f"Check: with that value the two ${c}$-coordinates are different.") for v in bad]),
             f"On a {w} line all points have the same ${c}$-coordinate. So ${s}$ and $k = {k}$.",
             f"What do all the points of a {w} line have in common?", [f"Eq(({L}).subs(k, {k}), ({R}))" if R == "7" else f"Eq(({L}).subs(k, {k}), ({R}).subs(k, {k}))"])


@C.kind("reverse", 3, [(2, 6, 3), (-1, 8, 2), (5, 1, -3)])
def _(p, q, m):
    k = Q(q + m * p, m + 1)
    return E(f"A line with slope ${m}$ passes through $({p},\\ k)$ and $(k,\\ {q})$. What is the value of $k$?",
             n(k), ws((Q(q - m * p, m + 1), "sign"), (Q(m * q + p, m + 1), "slope-inverted"), (Q(q + p, m + 1), "distribute-first-term-only"), (Q(p + q, 2), "arith"), (-k, "sign")),
             f"$\\frac{{{q} - k}}{{k {sg(-p)}}} = {m}$, so ${q} - k = {lin(m, 0, f'(k {sg(-p)})')} = {lin(m, -m * p, 'k')}$. Then ${rat(q + m * p)} = {lin(m + 1, 0, 'k')}$ and $k = {k}$.",
             "Write the slope with $k$ in it and set it equal to the given number.", [f"Eq(({q}-{k})/({k}-({p})), {m})"])


@C.kind("multi-step", 3, [(2, -5, -4, 3), (-3, 4, 2, -1), (Q(1, 2), 1, 6, -2)])
def _(m, b, h, v):
    r = b - m * h + v
    H = f"${abs(h)}$ units {'right' if h > 0 else 'left'}"
    V = f"${abs(v)}$ {'unit' if abs(v) == 1 else 'units'} {'up' if v > 0 else 'down'}"
    return E(f"The line {eq(m, b)} is moved {H} and {V}. What is the $y$-intercept of the new line? Give the $y$-coordinate.",
             n(r), ws((b + m * h + v, "shift-direction", f"To move the line {'right' if h > 0 else 'left'}, replace $x$ by ${lin(1, -h)}$."), (b + v, "arith", "Moving the line sideways changes the $y$-intercept too."), (b - m * h, "arith", f"The move {'up' if v > 0 else 'down'} was left out."), (b - m * h - v, "shift-direction")),
             f"The point {P_(0, b)} moves to {P_(h, b + v)}, and the slope is still ${rat(m)}$. At $x = 0$: ${b + v} - {rat(m) if m > 0 else f'({rat(m)})'} \\cdot {h if h > 0 else f'({h})'} = {rat(r)}$.",
             "Follow one point of the line. The slope does not change.", [f"Eq({S(m)}*(0-({h}))+({b})+({v}), {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Parallel and perpendicular lines",
         "Compare slopes. Parallel lines have equal slopes, and perpendicular slopes have the product $-1$.",
         "Use slopes to find constants, points and equations of parallel and perpendicular lines.",
         "Write each line as $y = mx + b$ before you compare.")


@D.kind("reverse", 1, [(4, 7, 3, -2, 5, 0), (-6, 1, 4, 3, 8, 0), (-6, 1, 2, 3, 5, 1)])
def _(B_, c, a2, b2, c2, perp):
    k = Q(-B_ * b2, a2) if perp else Q(B_ * a2, b2)
    ot = Q(B_ * a2, b2) if perp else Q(-B_ * b2, a2)
    return E(f"The lines $kx {'-' if B_ < 0 else '+'} {abs(B_)}y = {c}$ and ${std(a2, b2, c2)}$ are {'perpendicular' if perp else 'parallel'}. What is the value of the constant $k$?",
             n(k), ws((-k, "slope-sign"), (ot, "parallel-perpendicular"), (Q(-a2, b2), "wrong-quantity", "That is the slope of the second line."), (a2, "arith", "Equal coefficients of $x$ are not enough. The coefficients of $y$ are different.")),
             f"The slopes are ${rat(Q(-1, B_))}k$ and ${rat(Q(-a2, b2))}$. " + (f"The first must be ${rat(Q(b2, a2))}$, so $k = {rat(k)}$." if perp else f"They are equal when $k = {rat(k)}$."),
             "Find the slope of each line. One of them contains $k$.", [f"Eq({S(k)}*{a2}+({B_})*({b2}), 0)" if perp else f"Eq({S(k)}*({b2})-({B_})*({a2}), 0)"])


@D.kind("multi-step", 2, [(2, -3, 6, 4, 3), (4, 1, 9, 2, 3), (3, 5, 20, 1, -10)])
def _(a, b, c, p, q):
    m = Q(-a, b)
    s = -1 / m
    r = p - q / s
    f = lambda t: p - q / Q(t)
    return E(f"Line $p$ passes through {P_(p, q)} and is perpendicular to the line ${std(a, b, c)}$. At what value of $x$ does line $p$ cross the $x$-axis?",
             n(r), ws((f(-s), "reciprocal-only", "The slope was turned over, but its sign must change too."), (f(-m), "negated-only"), (f(m), "parallel-perpendicular", "That is for the parallel line. The slope must change."), (q - s * p, "intercepts-swapped")),
             f"The given line has slope ${rat(m)}$, so line $p$ has slope ${rat(s)}$: $y {sg(-q)} = {lin(s, 0, f'({lin(1, -p)})')}$. With $y = 0$ we get $x = {rat(r)}$.",
             "Find the slope of the given line, then the slope of line $p$.", [f"Eq({S(m)}*{S(s)}, -1)", f"Eq({q}+{S(s)}*({S(r)}-{p}), 0)"])


@D.kind("figure", 2, [(Q(2, 3), -2, (3, 5)), (Q(-1, 2), 2, (4, -4)), (Q(3, 2), 1, (4, 1))])
def _(m, b, p):
    r = p[1] - m * p[0]
    return E("A second line passes through point $P$ and is parallel to the line in the figure. Write the equation of the second line in the form $y = mx + b$.",
             eq(m, r), es(((m, b), "wrong-quantity", "That is the line that is already in the figure."), ((-1 / m, p[1] + p[0] / m), "parallel-perpendicular", "That line is perpendicular to the one in the figure."), ((m, p[1]), "arith", f"${p[1]}$ is the height of $P$, which is not on the $y$-axis."), ((-m, p[1] + m * p[0]), "slope-sign")),
             f"The line in the figure has slope ${rat(m)}$. Through {P_(*p)}: ${p[1]} = {rat(m)} \\cdot {p[0]} + b$, so $b = {rat(r)}$.",
             "Read the slope from the figure and the coordinates of $P$.", on(m, r, p) + [f"Ne({S(r)}, {b})"],
             fig=grid(lines=[(m, b)], points=[(*p, "P")]))


LIST = [("perpendicular to the line $y = \\frac{3}{4}x - 2$", ["4x + 3y = 12", "y = -\\frac{3}{4}x + 5", "8x + 6y = 1", "3x + 4y = 8"], [Q(-4, 3), Q(-3, 4), Q(-4, 3), Q(-3, 4)], Q(-4, 3), "The slope must be $-\\frac{4}{3}$. The slopes in the table are $-\\frac{4}{3}$, $-\\frac{3}{4}$, $-\\frac{4}{3}$ and $-\\frac{3}{4}$.", ["4*x+3*y-12", "y+Rational(3,4)*x-5", "8*x+6*y-1", "3*x+4*y-8"]),
        ("parallel to the line $2x - 5y = 10$", ["y = \\frac{2}{5}x + 7", "4x + 10y = 20", "5x + 2y = 4", "10y = 4x - 3"], [Q(2, 5), Q(-2, 5), Q(-5, 2), Q(2, 5)], Q(2, 5), "The slope must be $\\frac{2}{5}$. The slopes in the table are $\\frac{2}{5}$, $-\\frac{2}{5}$, $-\\frac{5}{2}$ and $\\frac{2}{5}$.", ["y-Rational(2,5)*x-7", "4*x+10*y-20", "5*x+2*y-4", "10*y-4*x+3"]),
        ("perpendicular to the line $x = 4$", ["y = -3", "x = -\\frac{1}{4}", "2y - 5 = 0", "3y = 12"], None, 0, "The line $x = 4$ is vertical, so a perpendicular line is horizontal: its equation has $y$ but no $x$. This is true for lines $1$, $3$ and $4$.", ["y+3", "x+Rational(1,4)", "2*y-5", "3*y-12"])]


@D.kind("compare", 2, [0, 1, 2])
def _(i):
    w, L, M, m, why, X_ = LIST[i]
    k = 3 if M is None else sum(1 for v in M if v == m)
    ch = [f"{'Eq' if v == m else 'Ne'}(solve({e}, y)[0].coeff(x), {S(m)})" for e, v in zip(X_, M)] if M else [f"Eq(diff({X_[j]}, x), {1 if j == 1 else 0})" for j in range(4)]
    return E(f"How many of the four lines in the table are {w}?{table(['Line', 'Equation'], [[f'${j + 1}$', f'${e}$'] for j, e in enumerate(L)])}",
             n(k), [(n(j), "arith", "Find each slope with its sign, then compare it with the slope you need." if M else "Decide for each line whether it is horizontal or vertical.") for j in (1, 2, 3, 4) if j != k], why + (f" That is ${k}$ lines." if M else ""),
             "What slope must such a line have?" if M else "Is the line $x = 4$ horizontal or vertical?", ch)


@D.kind("reverse", 2, [("4x - 6y = c", "6x - 9y = 15", "c", 10, Q(2, 3), (15, 13, -10), "4*x-6*y-c", "6*x-9*y-15"), ("-5x + cy = 20", "2x - 6y = -8", "c", 15, Q(-5, 2), (-15, -13, Q(12, 5)), "-5*x+c*y-20", "2*x-6*y+8"), ("10x - 4y = c", "-15x + 6y = 9", "c", -6, Q(-2, 3), (6, 34, Q(-27, 2)), "10*x-4*y-c", "-15*x+6*y-9")])
def _(p, q, l, c, r, bad, L, R):
    return E(f"In the $xy$-plane, the graphs of ${p}$ and ${q}$ are the same line. What is the value of the constant $c$?",
             n(c), ws((bad[0], "sign" if bad[0] == -c else "arith", "A sign was lost. Compare the two $x$ terms with their signs." if bad[0] == -c else "The equations are not equal term by term. One is a multiple of the other."), (bad[1], "sign" if bad[1] == -c else "arith", "Look for a number that multiplies every term of the second equation, not for a number to add."), (bad[2], "sign" if bad[2] == -c else "arith", "A sign was lost. Compare the two $x$ terms with their signs." if bad[2] == -c else "The multiplier was used the wrong way round.")),
             f"Compare the $x$ terms: the first equation is the second one multiplied by ${rat(r)}$. This holds for every term, so $c = {c}$.",
             "What number takes the $x$ term of the second equation to the $x$ term of the first?", [f"Eq(expand(({L}).subs(c, {c})-({S(r)})*({R})), 0)"])


@D.kind("recall", 3, [((1, 6), (3, 2), 5, "x"), ((-2, -1), (2, 5), 8, "y"), ((0, 4), (5, 2), 7, "y")])
def _(a, b, v, w):
    m = Q(b[1] - a[1], b[0] - a[0])
    s = -1 / m
    f = (lambda t: b[0] + (v - b[1]) / Q(t)) if w == "x" else (lambda t: b[1] + Q(t) * (v - b[0]))
    k = f(s)
    c = f"(k,\\ {v})" if w == "x" else f"({v},\\ k)"
    return E(f"In triangle $ABC$, the vertices are $A{pt(*a)}$, $B{pt(*b)}$ and $C{c}$. Angle $B$ is a right angle. What is the value of $k$?",
             n(k), ws((f(-s), "reciprocal-only"), (f(-m), "negated-only"), (f(m), "parallel-perpendicular", "Then $C$ would lie on line $AB$, and there would be no triangle."), (-k, "sign")),
             f"$AB$ has slope ${rat(m)}$, so $BC$ has slope ${rat(s)}$. From $B$ to $C$, " + (f"$y$ changes by ${v - b[1]}$, so $x$ changes by ${rat(k - b[0])}$ and $k = {rat(k)}$." if w == "x" else f"$x$ changes by ${v - b[0]}$, so $y$ changes by ${rat(k - b[1])}$ and $k = {rat(k)}$."),
             "The sides $AB$ and $BC$ are perpendicular.", [f"Eq(({b[0]}-({a[0]}))*({S(k) if w == 'x' else v}-({b[0]}))+({b[1]}-({a[1]}))*({v if w == 'x' else S(k)}-({b[1]})), 0)"])


@D.kind("explain", 3, [(Q(-3, 4), "bx + ay = 6", Q(-4, 3), "-\\frac{b}{a}"), (Q(2, 5), "bx - ay = 6", Q(-5, 2), "\\frac{b}{a}"), (-3, "ax - by = 6", 3, "\\frac{a}{b}")])
def _(m, t, r, f):
    m = Q(m)
    return E(f"In the equation $ax + by = 6$, $a$ and $b$ are constants. The slope of its graph is ${rat(m)}$. What is the slope of the graph of ${t}$?",
             n(r), ws((-r, "slope-sign"), (m, "wrong-quantity", "That is the slope of the first line. The coefficients have changed."), (-m, "negated-only", "The coefficients changed places, so the slope is turned over."), (1 / m, "slope-inverted", "The coefficients $a$ and $b$ did not change places here." if t.startswith("a") else "The slope is turned over. Check its sign too."), (-1 / m, "slope-inverted", "The coefficients $a$ and $b$ did not change places here." if t.startswith("a") else "The slope is turned over. Check its sign too.")),
             f"The first slope is $-\\frac{{a}}{{b}} = {rat(m)}$. The second slope is ${f} = {rat(r)}$.",
             "Write both slopes with $a$ and $b$.", [f"Eq(solve(({t.split(' = ')[0].replace('bx', 'b*x').replace('ay', 'a*y').replace('ax', 'a*x').replace('by', 'b*y')}-6).subs(a, -({S(m)})*b), y)[0].expand().coeff(x), {S(r)})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "Lines that describe situations",
          "The rate is the slope. The amount at the start is the constant term.",
          "Write and use a linear equation in two variables for a real situation.",
          "Say what $x$ and $y$ count, with units, before you use the numbers.")


def data(x, y, xs, ys, xl, yl, p):
    return plane(x=x, y=y, data=True, xStep=xs, yStep=ys, xLabel=xl, yLabel=yl, paths=[[(float(a), float(b)) for a, b in p]])


@E_.kind("figure", 1, [("the height $h$, in centimeters, of a candle after it burns for $t$ hours", "h", -3, 24, 8, 24, 4, "Height, cm", "Hours"), ("the amount $w$, in liters, of water in a tank after $t$ minutes", "w", 5, 10, 8, 50, 10, "Water, L", "Minutes"), ("the length $s$, in centimeters, of a spring when a mass of $t$ kilograms hangs on it", "s", Q(3, 2), 8, 8, 20, 2, "Length, cm", "Mass, kg")])
def _(st, l, m, b, xm, ym, ys, yl, xl):
    e = lambda p, q: f"${l} = {lin(p, q, 't')}$"
    q = (4, 4 * m + b)
    return E(f"The graph shows {st}. Write an equation for ${l}$ in terms of $t$.",
             e(m, b), [(e(-m, b), "slope-sign"), (e(b, m), "roles-swapped"), (e(Q(1, m) if m.__class__ is int else 1 / m, b), "slope-inverted"), (e(m, 0), "arith", "The amount at $t = 0$ is missing.")],
             f"At $t = 0$ the value is ${b}$, and at $t = 4$ it is ${rat(q[1])}$. The rate is $\\frac{{{rat(q[1])} - {b}}}{{4}} = {rat(m)}$, so ${l} = {lin(m, b, 't')}$.",
             "Read the value at $t = 0$ and at one more point on the grid.", on(m, b, (0, b), q),
             fig=data((0, xm), (0, ym), 1, ys, xl, yl, [(0, b), (xm, m * xm + b)]))


@E_.kind("stripped-drill", 1, [("A basketball team makes $x$ shots worth $2$ points each and $y$ shots worth $3$ points each. It scores $54$ points in all.", (2, 3, 54), "The points are $2x$ and $3y$, and together they are $54$.", ((3, 2, 54), (1, 1, 54), (2, -3, 54)), 1, (12, 10)),
                               ("Karim walks for $x$ hours at $3$ miles per hour and cycles for $y$ hours at $12$ miles per hour. He travels $30$ miles in all.", (3, 12, 30), "Distance is speed times time: $3x$ miles on foot and $12y$ miles by bike, $30$ miles in all.", ((12, 3, 30), (1, 1, 30), (3, -12, 30)), 1, (2, 2)),
                               ("Dish $A$ has $8$ grams of protein in each ounce and dish $B$ has $5$ grams in each ounce. Zoe eats $x$ ounces of $A$ and $y$ ounces of $B$, and gets $49$ grams of protein.", (8, 5, 49), "The protein is $8x$ grams from $A$ and $5y$ grams from $B$, $49$ grams in all.", ((5, 8, 49), (1, 1, 49), (8, -5, 49)), 1, (3, 5))])
def _(st, a, why, bad, _k, s):
    e = lambda t: f"${std(*t)}$"
    return E(f"{st} Write an equation in $x$ and $y$ for this situation.",
             e(a), [(e(bad[0]), "roles-swapped", "The two coefficients have changed places. Check what $x$ counts."), (e(bad[1]), "arith", "That adds the counts themselves. Multiply each one by its rate."), (e(bad[2]), "sign", "The two parts are added to give the total.")], why,
             "What does one unit of $x$ add to the total?", [f"Eq({a[0]}*{s[0]}+{a[1]}*{s[1]}, {a[2]})"])


@E_.kind("reverse", 2, [("a coffee tin", "grams of coffee left", 180, Q(9, 2), 7, "days", "one week"), ("a rainwater barrel", "liters of water left", 96, Q(5, 2), 14, "days", "two weeks"), ("a printer", "sheets of paper left", 500, 12, 30, "minutes", "half an hour")])
def _(it, u, a, m, k, un, w):
    r = m * k
    assert r < a
    return E(f"For {it}, the equation $L = {a} - {dec(m)}t$ gives $L$, the {u} after $t$ {un}. By how much does $L$ decrease in {w}?",
             d(r), ws((a - r, "wrong-quantity", f"That is the value of $L$ after {w}, not the change."), (m, "unit", f"That is the decrease in one {un[:-1]}."), (a, "roles-swapped", "That is the value of $L$ at the start."), f=d),
             f"$L$ decreases by ${dec(m)}$ in one {un[:-1]}. In {w}, that is in ${k}$ {un}, it decreases by ${k} \\cdot {dec(m)} = {dec(r)}$.",
             "The start value does not matter for a change. What does?", [f"Eq(simplify(({a}-{S(m)}*t)-({a}-{S(m)}*(t+{k}))), {S(r)})"])


@E_.kind("reverse", 2, [("adult tickets at $6$ dollars", "child tickets at $4$ dollars", 6, 4, 120, 2, "child tickets"), ("large boxes with $15$ plates each", "small boxes with $10$ plates each", 15, 10, 300, 4, "small boxes"), ("short songs of $3$ minutes", "long songs of $5$ minutes", 3, 5, 90, 10, "long songs")])
def _(u, v, a, b, T, k, w):
    r = Q(a * k, b)
    what = {120: "is worth $120$ dollars", 300: "holds $300$ plates", 90: "lasts $90$ minutes"}[T]
    head = {120: "An order", 300: "A truckload", 90: "A concert"}[T]
    return E(f"{head} of $x$ {u} and $y$ {v} {what}, so ${std(a, b, T)}$. If $x$ grows by ${k}$ and the total stays the same, by how much does $y$ decrease?",
             n(r), ws((Q(b * k, a), "slope-inverted"), (k, "arith", "The two kinds do not count equally in the total."), (a * k, "wrong-quantity", "That is the change of the first term. Divide it by the coefficient of $y$."), (Q(T, b), "wrong-quantity", "That is the value of $y$ when $x = 0$.")),
             f"${a}x$ grows by ${a} \\cdot {k} = {a * k}$, so ${b}y$ must decrease by ${a * k}$. Then $y$ decreases by ${a * k} \\div {b} = {r}$. The slope of the graph is $-{rat(Q(a, b))}$.",
             "The sum stays the same. What does the first term gain?", [f"Eq({a}*{k}-{b}*{r}, 0)"])


@E_.kind("multi-step", 3, [((10, 35), (30, 75)), ((0, -12), (10, 8)), ((5, 20), (20, 26))])
def _(p, q):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    x = b / (1 - m)
    return E(f"Two instruments measure the same temperature on different scales. The readings $P$ and $Q$ are related by a linear equation. At what temperature do both show the same number?{table(['', 'Morning', 'Evening'], [['$P$', n(p[0]), n(q[0])], ['$Q$', n(p[1]), n(q[1])]])}",
             n(x), ws((-x, "sign"), (b, "wrong-quantity", "That is the reading $Q$ when $P = 0$."), (-b / m, "wrong-quantity", "That is the reading $P$ when $Q = 0$."), (Q(p[0] + q[0], 2), "arith", "That is the average of the two readings $P$. The two scales do not agree there."), (m, "wrong-quantity", "That is the rate of change of $Q$ compared with $P$.")),
             f"The slope is $\\frac{{{q[1]} - {p[1] if p[1] >= 0 else f'({p[1]})'}}}{{{q[0]} - {p[0]}}} = {rat(m)}$, so $Q = {lin(m, b, 'P')}$. With $Q = P$ we get $P = {lin(m, b, 'P')}$ and $P = {rat(x)}$.",
             "Write $Q$ in terms of $P$ first.", on(m, b, p, q, (x, x)))


@E_.kind("recall", 2, [("A drone is $40$ meters above the ground and rises $3$ meters each minute, so $d = 3t + 40$ gives its height $d$ after $t$ minutes.", "d", 3, 40, 60, "hours", "h", "minutes"), ("A plant is $6$ centimeters tall and grows $0.5$ centimeters each day, so $s = 0.5t + 6$ gives its height $s$ after $t$ days.", "s", Q(1, 2), 6, 7, "weeks", "w", "days"), ("A game costs $5$ dollars to start and $0.02$ dollars for each second, so $c = 0.02t + 5$ gives the cost $c$ after $t$ seconds.", "c", Q(1, 50), 5, 60, "minutes", "m", "seconds")])
def _(st, y, m, b, k, un, x, old):
    e = lambda p, q: f"${y} = {dec(p) if p != 1 else ''}{x} + {dec(q)}$"
    return E(f"{st} Write ${y}$ in terms of ${x}$, the time in {un}.",
             e(m * k, b), [(e(m, b), "unit"), (e(m * k, b * k), "arith", "The amount at the start does not depend on the unit of time."), (e(b, m * k), "roles-swapped"), (e(m * k + b, b), "arith")],
             f"There are ${k}$ {old} in one {un[:-1]}, so $t = {k}{x}$. Then ${y} = {dec(m)} \\cdot {k}{x} + {b} = {dec(m * k)}{x} + {b}$.",
             f"How many {old} are in ${x}$ {un}?", [f"Eq(expand({S(m)}*({k}*x)+{b}), {S(m * k)}*x+{b})"])


@E_.kind("figure", 3, [("water in a pool, in cubic meters, while it is drained", "Water, m³", (2, 70), (8, 40), 10, 80, 10), ("fuel in a generator, in liters", "Fuel, L", (1, 22), (6, 12), 8, 24, 2), ("wax left in a lamp, in grams", "Wax, g", (2, 50), (6, 40), 8, 60, 10)])
def _(st, yl, p, q, xm, ym, ys):
    m = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    z = -b / m
    assert z > xm
    return E(f"The graph shows the amount of {st}. The amount goes on decreasing at the same rate. How many hours after the start is it $0$?",
             n(z), ws((z - q[0], "wrong-quantity", f"That is the time from hour ${q[0]}$ on."), (b, "intercepts-swapped", "That is the amount at the start."), (xm, "arith", "The graph ends there, but the amount is not $0$ yet."), (Q(-m), "wrong-quantity", "That is the decrease in one hour.")),
             f"From hour ${p[0]}$ to hour ${q[0]}$ the amount falls from ${p[1]}$ to ${q[1]}$, which is ${rat(-m)}$ each hour. It starts at ${b}$, so it is $0$ after ${b} \\div {rat(-m)} = {rat(z)}$ hours.",
             "Find two points on grid lines and the decrease in one hour.", on(m, b, p, q, (z, 0)),
             fig=data((0, xm), (0, ym), 1, ys, "Hours", yl, [(0, b), (xm, m * xm + b)]))


# ---------------------------------------------------------------- F
F_ = Part("F", 3, "Constants and structure",
          "Some letters are fixed numbers. Use what is said about the line to find them.",
          "Reason about slope and intercepts when the equation contains unknown constants.",
          "Write the slope and the intercepts with the letters, then use the condition.")


@F_.kind("reverse", 2, [(3, -12, 5), (4, 10, 6), (-2, 6, 3)])
def _(u, v, w):
    m = Q(v, u)
    r = m * w
    assert r.q == 1
    X_ = lambda k, l: f"{l} {sg(k)}"
    a = lambda t: f"${X_(t, 's')}$"
    return E(f"A line passes through $(r,\\ s)$ and $({X_(u, 'r')},\\ {X_(v, 's')})$, where $r$ and $s$ are constants. What is the $y$-coordinate of the point of the line with $x = {X_(w, 'r')}$? Write it in terms of $s$.",
             a(r), [(a(-r), "slope-sign"), (a(v + w - u), "arith", "The slope is not $1$, so $y$ does not change by the same amount as $x$."), (a(m), "arith", f"That is the change in $y$ when $x$ changes by $1$. Here it changes by ${w}$."), (a(v), "wrong-quantity", "That is the second given point."), (a(v + r), "arith", "Count the change from $(r,\\ s)$, not from the second point.")],
             f"The slope is $\\frac{{{v}}}{{{u}}} = {rat(m)}$. From $x = r$ to $x = {X_(w, 'r')}$, $y$ changes by ${rat(m)} \\cdot {w} = {rat(r)}$, so $y = {X_(r, 's')}$.",
             "The slope does not depend on $r$ and $s$.", [f"Eq(simplify(s+((s+({v})-s)/(r+({u})-r))*(r+{w}-r)), s+({r}))"])


@F_.kind("reverse", 2, [(2, Q(-3, 4)), (-4, -2), (5, Q(2, 3))])
def _(h, m):
    # -k/(k+h) = m
    k = -m * Q(h) / (1 + m)
    return E(f"In the equation $kx + (k {sg(h)})y = 12$, $k$ is a constant. The slope of the graph is ${rat(m)}$. What is the value of $k$?",
             n(k), ws((m * Q(h) / (1 - m), "slope-sign", "For $Ax + By = C$ the slope is $-\\frac{A}{B}$, with a minus sign."), (-k, "sign"), (k + h, "wrong-quantity", "That is the coefficient of $y$."), (-Q(h) / (1 + m), "slope-inverted")),
             f"The slope is $-\\frac{{k}}{{k {sg(h)}}} = {rat(m)}$, so $-k = {rat(m)}(k {sg(h)})$ and $k = {rat(k)}$. The coefficients are then ${rat(k)}$ and ${rat(k + h)}$.",
             "Write the slope in terms of $k$.", [f"Eq(-({S(k)})/({S(k)}+({h})), {S(m)})"])


@F_.kind("explain", 3, [(3, "$c = 3d$"), (-2, "$c = -2d$"), (Q(2, 5), "$5c = 2d$")])
def _(r, t):
    m = Q(-1) / r
    return E(f"A line crosses the $x$-axis at $(c,\\ 0)$ and the $y$-axis at $(0,\\ d)$. The numbers $c$ and $d$ are not zero, and {t}. What is the slope of the line?",
             n(m), ws((-m, "slope-sign", "Take both differences in the same order. One of them has a minus sign."), (r, "slope-inverted"), (-Q(r), "slope-inverted"), (1, "arith")),
             f"The slope is $\\frac{{d - 0}}{{0 - c}} = -\\frac{{d}}{{c}}$. Since {t}, this is ${rat(m)}$. The size of $d$ does not matter.",
             "Use the slope formula with the two intercepts.", [f"Eq(simplify((d-0)/(0-{S(r)}*d)), {S(m)})"])


QD = [("ax + by = c$, where $a > 0$, $b < 0$ and $c > 0", 2, "The slope $-\\frac{a}{b}$ is positive and the $y$-intercept $\\frac{c}{b}$ is negative", "goes up and crosses the $y$-axis below the origin", (2, -3, 6), "The line passes through quadrants $1$, $3$ and $4$."),
      ("ax + by = c$, where $a < 0$, $b < 0$ and $c > 0", 1, "The slope $-\\frac{a}{b}$ is negative and the $y$-intercept $\\frac{c}{b}$ is negative", "goes down and crosses the $y$-axis below the origin", (-2, -3, 6), "The line passes through quadrants $2$, $3$ and $4$."),
      ("ax + by = c$, where $a < 0$, $b > 0$ and $c > 0", 4, "The slope $-\\frac{a}{b}$ is positive and the $y$-intercept $\\frac{c}{b}$ is positive", "goes up and crosses the $y$-axis above the origin", (-2, 3, 6), "The line passes through quadrants $1$, $2$ and $3$.")]


@F_.kind("explain", 3, [0, 1, 2])
def _(i):
    t, q, why, way, (a, b, c), thr = QD[i]
    return E(f"A line has the equation ${t}$. It passes through three of the four quadrants. Which quadrant does it miss? Write its number, $1$, $2$, $3$ or $4$.",
             n(q), [(n(j), "slope-sign", f"The line {way}, so it does pass through that quadrant.") for j in (1, 2, 3, 4) if j != q],
             f"{why}. The line {way}. {thr}",
             "Decide the sign of the slope and of the $y$-intercept, then make a sketch.", [f"Eq(sign(Rational({-a},{b})), {1 if i != 1 else -1})", f"Eq(sign(Rational({c},{b})), {1 if i == 2 else -1})"])


@F_.kind("compare", 3, [(4, 10, 2), (-3, 5, 4), (6, -1, Q(1, 2))])
def _(x, y, k):
    r = y + k * x
    return E(f"The line $y = mx + b$ passes through {P_(x, y)}. The line $y = (m + {rat(k)})x + b$ passes through $({x},\\ t)$. What is the value of $t$?",
             n(r), ws((y + k, "arith", f"The slope grows by ${rat(k)}$, so the height at $x = {x}$ changes by ${rat(k)}$ times ${x}$."), (y - k * x, "sign"), (k * x, "arith", "That is only the change in height."), (y, "arith", "The two lines meet on the $y$-axis, and nowhere else.")),
             f"$t = (m + {rat(k)}) \\cdot {x if x > 0 else f'({x})'} + b = (m \\cdot {x if x > 0 else f'({x})'} + b) + {rat(k)} \\cdot {x if x > 0 else f'({x})'} = {y} {sg(k * x)} = {rat(r)}$.",
             f"Put $x = {x}$ into the second equation and look for $m \\cdot {x if x > 0 else f'({x})'} + b$ in it.", [f"Eq(simplify((m+{S(k)})*({x})+b-(m*({x})+b)+({y})), {S(r)})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, "Lines and shapes",
         "Turn each fact about a shape into a slope or a point.",
         "Combine equations of lines with midpoints, areas and reflections.",
         "Find the points you know first, then the slope.")


@G.kind("reverse", 2, [(Q(-2, 3), 27, 6), (-2, 16, 8), (Q(-3, 4), 54, 9)])
def _(m, ar, k):
    m = Q(m)
    x = -k / m
    return E(f"The line $y = {lin(m, 0)} + k$, where $k > 0$, forms a triangle with the two axes. The area of the triangle is ${ar}$. What is the value of $k$?",
             n(k), ws((x, "intercepts-swapped", "That is the $x$-intercept."), (k * k, "arith", "That is the value of $k^2$.")) + [(f"${k // 2}\\sqrt{{2}}$" if k % 2 == 0 else f"$\\frac{{{k}\\sqrt{{2}}}}{{2}}$", "arith", "The area of a triangle is half of base times height.")] + ws((Q(ar, k), "arith")),
             f"The line meets the axes at $(0,\\ k)$ and $\\left({rat(-1 / m)}k,\\ 0\\right)$. The area is $\\frac{{1}}{{2}} \\cdot k \\cdot {rat(-1 / m)}k = {lin(-1 / m / 2, 0, 'k^2')} = {ar}$, so $k^2 = {k * k}$ and $k = {k}$.",
             "Write both intercepts in terms of $k$.", [f"Eq(Rational(1,2)*{k}*({k}/{S(-m)}), {ar})"])


@G.kind("figure", 2, [((-2, -3), (-1, 5), (5, -3)), ((-4, 5), (-2, -3), (6, 1)), ((-4, -5), (-2, 6), (6, 2))])
def _(a, b, c):
    M = (Q(b[0] + c[0], 2), Q(b[1] + c[1], 2))
    m = (M[1] - a[1]) / (M[0] - a[0])
    k = a[1] - m * a[0]
    s1 = Q(b[1] - a[1], b[0] - a[0])
    s2 = Q(c[1] - a[1], c[0] - a[0])
    s3 = Q(c[1] - b[1], c[0] - b[0])
    return E("A line passes through $A$ and the midpoint of side $BC$. Write its equation in the form $y = mx + b$.",
             eq(m, k), es(((s3, M[1] - s3 * M[0]), "wrong-quantity", "That is the line through $B$ and $C$."), ((s1, a[1] - s1 * a[0]), "wrong-quantity", "That is the line through $A$ and $B$."), ((-1 / s3, a[1] + a[0] / s3), "parallel-perpendicular", "That line is perpendicular to $BC$. It does not pass through its midpoint."), ((-m, a[1] + m * a[0]), "slope-sign"), ((s2, a[1] - s2 * a[0]), "wrong-quantity")),
             f"The midpoint of $BC$ is {P_(*M)}. The slope from $A{pt(*a)}$ is $\\frac{{{rat(M[1] - a[1])}}}{{{rat(M[0] - a[0])}}} = {rat(m)}$, and the equation is $y = {lin(m, k)}$.",
             "The midpoint has the averages of the coordinates of $B$ and $C$.", on(m, k, a, (Q(b[0] + c[0], 2), Q(b[1] + c[1], 2))),
             fig=grid(paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@G.kind("figure", 3, [((-2, -1), (6, 3)), ((-3, 6), (3, -2)), ((-1, -4), (1, 2))])
def _(a, b):
    M = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    s = Q(b[1] - a[1], b[0] - a[0])
    m = -1 / s
    k = M[1] - m * M[0]
    return E("Line $p$ is perpendicular to segment $AB$ and passes through its midpoint. Write the equation of line $p$ in the form $y = mx + b$.",
             eq(m, k), es(((s, M[1] - s * M[0]), "parallel-perpendicular", "That is the line $AB$ itself."), ((1 / s, M[1] - M[0] / s), "reciprocal-only"), ((-s, M[1] + s * M[0]), "negated-only"), ((m, a[1] - m * a[0]), "arith", "That line passes through $A$, not through the midpoint.")),
             f"The midpoint is {P_(*M)}. $AB$ has slope ${rat(s)}$, so line $p$ has slope ${rat(m)}$, and its equation is $y = {lin(m, k)}$.",
             "Find the midpoint and the slope of $AB$.", on(m, k, M) + [f"Eq((({b[0]}-({a[0]}))*1+({b[1]}-({a[1]}))*({S(m)})), 0)"],
             fig=grid(paths=[[a, b]], points=[(*a, "A"), (*b, "B")]))


REF = [(2, -6, "is reflected across the $y$-axis", (-2, -6), "Each point $(x,\\ y)$ goes to $(-x,\\ y)$, so replace $x$ by $-x$.", ((-2, 6), (2, 6), (Q(-1, 2), -6))),
       (Q(3, 4), 5, "is reflected across the $x$-axis", (Q(-3, 4), -5), "Each point $(x,\\ y)$ goes to $(x,\\ -y)$, so both terms change their sign.", ((Q(-3, 4), 5), (Q(3, 4), -5), (Q(-4, 3), -5))),
       (4, -8, "is reflected across the line $y = x$, so each point $(x,\\ y)$ goes to $(y,\\ x)$", (Q(1, 4), 2), "The coordinates change places: $x = 4y - 8$. Solving for $y$ gives $y = \\frac{1}{4}x + 2$.", ((Q(1, 4), -8), (Q(-1, 4), 2), (Q(1, 4), -2)))]


@G.kind("multi-step", 3, [0, 1, 2])
def _(i):
    m, b, t, r, why, bad = REF[i]
    f = [lambda x, y: (-x, y), lambda x, y: (x, -y), lambda x, y: (y, x)][i]
    fb = [["That is the reflection across the $x$-axis.", "The slope must change its sign, and the line must still pass through $(0,\\ -6)$.", "The slope is not turned over in a reflection across an axis."],
          ["That is the reflection across the $y$-axis.", "The slope must change its sign too.", "The slope is not turned over in a reflection across an axis."],
          ["The old line crosses the $x$-axis at $2$, so the new line crosses the $y$-axis at $2$.", "The new slope has the same sign as the old one.", "Solve $x = 4y - 8$ for $y$ again and watch the sign."]][i]
    return E(f"The line {eq(m, b)} {t}. Write the equation of the new line in the form $y = mx + b$.",
             eq(*r), es(*[(v, "sign" if i < 2 else "arith", q) for v, q in zip(bad, fb)]),
             why if i == 2 else f"{why} The new line is $y = {lin(*r)}$.",
             "Take two points of the line and see where each of them goes.", on(*r, f(0, b), f(4, 4 * m + b)))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge",
         "Look for the idea first. The computation is short.",
         "Use the structure of the equation of a line in a new situation.",
         "Try one simple case, then ask what stays the same.")


@X.kind("open", 4, [(5, 3, 60), (4, 7, 84), (2, 5, 50)])
def _(a, b, c):
    sol = [(x, (c - a * x) // b) for x in range(c // a + 1) if (c - a * x) % b == 0]
    k = len(sol)
    return E(f"How many pairs $(x,\\ y)$ of integers with $x \\ge 0$ and $y \\ge 0$ satisfy ${std(a, b, c)}$?",
             n(k), ws((k - 1, "arith", "One pair is missing. Pairs with a zero count too."), (k - 2, "arith", "The two pairs with a zero count too."), (c // a + 1, "arith", "For most values of $x$, the value of $y$ is not an integer."), (k + 1, "arith")),
             f"One pair is {P_(*sol[0])}. From one pair to the next, $x$ grows by ${b}$ and $y$ falls by ${a}$: {', '.join(P_(*s) for s in sol)}. That is ${k}$ pairs.",
             "Start with $x = 0$. How far must $x$ move for $y$ to be an integer again?", [f"Eq({a}*{x}+{b}*{y}, {c})" for x, y in sol] + [f"Eq(floor(Rational({c},{a * b}))+1, {k})"])


@X.kind("figure", 5, [((2, 1), (8, 5), (0, 1), (-1, 9), (-1, 7)), ((-5, -1), (1, 5), (2, -4), (-6, 6), (-6, 6)), ((-2, -4), (4, 2), (-5, 3), (-6, 6), (-6, 6))])
def _(a, c, p, xr, yr):
    M = (Q(a[0] + c[0], 2), Q(a[1] + c[1], 2))
    m = (M[1] - p[1]) / (M[0] - p[0])
    s = lambda q: Q(q[1] - p[1], q[0] - p[0])
    return E("A line passes through point $P$ and cuts the rectangle into two parts of equal area. What is the slope of this line?",
             n(m), ws((1 / m, "slope-inverted"), (-m, "slope-sign"), (s(c), "arith", "That line passes through a corner. The two parts are not equal."), (s((c[0], a[1])), "arith", "That line passes through a corner. The two parts are not equal."), (s((a[0], c[1])), "arith", "That line passes through a corner. The two parts are not equal.")),
             f"A line cuts a rectangle into two equal parts exactly when it passes through the center. The center is {P_(*M)}, so the slope is $\\frac{{{rat(M[1])} - {rat(p[1]) if p[1] >= 0 else f'({p[1]})'}}}{{{rat(M[0])} - {rat(p[0]) if p[0] >= 0 else f'({p[0]})'}}} = {rat(m)}$.",
             "Every line that halves a rectangle passes through one special point.", [f"Eq((Rational({a[1]}+({c[1]}),2)-({p[1]}))/(Rational({a[0]}+({c[0]}),2)-({p[0]})), {S(m)})"],
             fig=plane(x=xr, y=yr, paths=[[a, (c[0], a[1]), c, (a[0], c[1]), a]], points=[(*p, "P")]))


@X.kind("explain", 5, [("kx - y = 3k - 5", (3, 5), "k*x-y-3*k+5", "y - 5 = k(x - 3)"), ("kx + y = 2k + 7", (2, 7), "k*x+y-2*k-7", "y - 7 = -k(x - 2)"), ("y - kx = 4k - 1", (-4, -1), "y-k*x-4*k+1", "y + 1 = k(x + 4)")])
def _(t, p, s, f):
    a, b = p
    return E(f"For every value of the constant $k$, the line ${t}$ passes through the same point. What are the coordinates of this point?",
             P_(a, b), [(P_(a, -b), "sign"), (P_(-a, b), "sign"), (P_(b, a), "intercepts-swapped", "The two coordinates have changed places."), (P_(-a, -b), "sign")],
             f"Write the equation as ${f}$. When $x = {a}$ the right side is $0$ for every $k$, so $y = {b}$. The point is {P_(a, b)}. You can also graph the line for two values of $k$ and read where they meet.",
             "Collect the terms with $k$. When does $k$ have no effect?", [f"Eq(expand(({s}).subs(x, {a}).subs(y, {b})), 0)"])


@X.kind("reverse", 4, [(2, (4, 3), "twice"), (3, (3, 4), "three times"), (Q(1, 2), (1, 6), "half")])
def _(r, p, w):
    # x-intercept = r * y-intercept
    m = -1 / Q(r)
    b = p[1] - m * p[0]
    return E(f"A line passes through {P_(*p)} and does not pass through the origin. Its $x$-intercept is {w} its $y$-intercept. Write the equation of the line in the form $y = mx + b$.",
             eq(m, b), es(((-m, p[1] + m * p[0]), "slope-sign"), ((1 / m, p[1] - p[0] / m), "slope-inverted"), ((m, p[1] + m * p[0]), "sign"), ((m, p[1]), "arith", f"${p[1]}$ is the height at $x = {p[0]}$, not at $x = 0$."), ((m, b + 1), "arith")),
             f"Let the intercepts be $({lin(r, 0, 'd')},\\ 0)$ and $(0,\\ d)$. The slope is $\\frac{{d}}{{-{lin(r, 0, 'd')}}} = {rat(m)}$. Through {P_(*p)}: ${p[1]} = {rat(m)} \\cdot {p[0]} + b$, so $b = {rat(b)}$.",
             "The two intercepts give the slope, even before you know them.", on(m, b, p) + [f"Eq({S(-b / m)}, {S(r)}*{S(b)})"])


PARTS = [A, B, C, D, E_, F_, G, X]
