# -*- coding: utf-8 -*-
"""IB Mathematics AA SL · Functions (English only), SL 2.1 to 2.11.

Skill: read and build functions from a formula, a graph, a table or a story:
lines, domain and range, composites and inverses, quadratics and the
discriminant, rational, exponential and logarithmic graphs, transformations.
What goes wrong: the perpendicular gradient only negated, the range taken from
the end points, composites done in the wrong order, f^-1 read as 1/f, the
leading coefficient forgotten, a parameter inequality solved without a sketch,
the substituted unknown given as the answer, changes to x taken the wrong way.
Can do it: turn a condition on a graph (touches, never meets, takes every value)
into an equation or inequality for a constant, and solve it exactly.
"""
import math

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, curve, dec, lin, par, plane, pt, rat, sg, table

ENGLISH = True
UNIT, PREFIX = "functions", "ibsl-fn"
TITLE = "Functions"
BLURB = "Lines, domain and range, composite and inverse functions, quadratics and the discriminant, rational, exponential and logarithmic graphs, equations and transformations."
MASTERY = {
    "skill": "Read, build, combine, reverse and transform functions, and turn a condition on a graph into an equation or inequality for an unknown constant.",
    "mistakes": [
        "Changing only the sign of a gradient to get the perpendicular gradient.",
        "Finding the range from the end points alone and missing the turning point.",
        "Working out $(f \\circ g)(x)$ as $g(f(x))$.",
        "Reading $f^{-1}(x)$ as $\\frac{1}{f(x)}$.",
        "Taking the leading coefficient of a quadratic to be $1$ without checking.",
        "Giving the value of $u$ after a substitution and not the value of $x$.",
        "Moving the graph of $y = f(x - 3)$ to the left.",
    ],
    "canDo": "Find all values of a constant for which a graph touches, crosses or never meets another graph, and explain the answer with a sketch.",
}
WHY.update({
    "sign": "A sign was lost in the working.",
    "arith": "There is a slip in the algebra. Check each line again.",
    "negate-only": "For a perpendicular line the gradient is turned over and its sign is changed. Only the sign was changed here.",
    "invert-only": "The gradient was turned over, but its sign was not changed.",
    "parallel": "That uses the gradient of a parallel line.",
    "halfway": "That is a number from the middle of the working, not the answer to the question.",
    "strict": "Check the end values: does each one count or not?",
    "ends-only": "That uses only the two end points. The turning point matters too.",
    "domain-for-range": "Those are values of $x$. The range is made of values of $y$.",
    "order": "The functions were used in the wrong order. In $(f \\circ g)(x)$ the function $g$ comes first.",
    "reciprocal": "$f^{-1}$ is the inverse function. It is not $1$ divided by $f$.",
    "a-one": "The coefficient in front was taken to be $1$. Use the other information to find it.",
    "bracket-sign": "Look at the sign in the bracket again: $(x - h)$ is zero at $x = h$.",
    "wrong-region": "That is the other part of the number line. A quick sketch shows which part is needed.",
    "one-side": "Only one part of the answer is given.",
    "one-root": "There are two solutions. One is missing.",
    "not-rooted": "The square root was not taken at the end.",
    "extra-root": "One of these values does not work in the original equation. Check them both.",
    "u-for-x": "That is the value of the substituted expression. The question asks for $x$.",
    "inside-out": "A change to $x$ inside the function acts the opposite way to what it seems.",
    "case": "Test the statement with a few quick sketches.",
    "forgot-half": "The area of a triangle is half of base times height.",
    "not-swapped": "The graphs of $f$ and $f^{-1}$ have their asymptotes swapped: $x$ and $y$ change places.",
    "linear": "The change is not by equal steps, so a straight-line method does not work here.",
})


# --- helpers ---------------------------------------------------------------
def m(v):
    return f"${rat(v)}$"


def ex(e):
    """A sympy number in LaTeX, in maths."""
    return f"${sp.latex(sp.nsimplify(e))}$"


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def tail(k):
    return f" {sg(k)}" if k else ""


def xh(h, x="x"):
    """x - h."""
    return f"{x} {sg(-Q(h))}" if h else x


def sq(h):
    return f"({xh(h)})^2" if h else "x^2"


def vf(a, h, k):
    return co(a, sq(h)) + tail(k)


def fac(h):
    return f"({xh(h)})" if h else "x"


def qd(a, b, c, x="x"):
    if a == 0:
        return lin(b, c, x)
    t = co(a, f"{x}^2")
    if b:
        t += f" {'-' if b < 0 else '+'} {co(abs(Q(b)), x)}"
    return t + tail(c)


def fr(a, b):
    return f"\\frac{{{a}}}{{{b}}}"


def between(a, b, v="x", s="<", t="<"):
    return f"${rat(a)} {s} {v} {t} {rat(b)}$"


LE, GE = "\\le", "\\ge"


def outside(a, b, v="x", s="<", t=">"):
    return f"${v} {s} {rat(a)}$ or ${v} {t} {rat(b)}$"


def X(*v):
    v = sorted(set(map(Q, v)))
    return "$" + ",\\ ".join(f"x = {rat(t)}" for t in v) + "$"


def two(p, a, q, b):
    return f"${p} = {rat(a)},\\ {q} = {rat(b)}$"


def P2(x, y):
    return f"${pt(x, y)}$"


def gr(*paths, x=(-6, 6), y=(-6, 6), **kw):
    return plane(x=x, y=y, paths=[q for p in paths for q in p], **kw)


def sf(v, d=3):
    """v correct to d significant figures, as printed."""
    v = float(v)
    e = d - 1 - math.floor(math.log10(abs(v)))
    r = round(v * 10**e)
    assert abs(abs(v * 10**e - r) - 0.5) > 0.015, ("unsafe rounding", v)
    return f"{r / 10**e:.{max(e, 0)}f}"


def near(expr, s):
    """The printed value s is expr rounded."""
    d = len(s.split(".")[1]) if "." in s else 0
    return f"Abs(N({expr}) - {S(Q(s))}) < {S(Q(1, 2 * 10**d))}"


# ---------------------------------------------------------------- A
A = Part("A", 1, "Straight lines", "Find the gradient first, then use one point.",
         "Find and use equations of lines, with parallel and perpendicular gradients.",
         "Through a point $(x_1,\\ y_1)$ with gradient $m$: $y - y_1 = m(x - x_1)$. Perpendicular gradients multiply to $-1$.")


@A.kind("figure", 1, [(2, -1, 4, 1), (Q(-1, 2), 2, -1, -5), (Q(3, 2), 1, 3, -1)])
def _(g, b, px, py):
    f = lambda k: f"$y = {lin(k, py - k * px)}$"
    k = -1 / Q(g)
    return E("The line $L$ and the point $P$ are shown. Find the equation of the line through $P$ that is perpendicular to $L$. Give your answer in the form $y = mx + c$.", f(k),
             [(f(-Q(g)), "negate-only"), (f(1 / Q(g)), "invert-only"), (f(g), "parallel")],
             f"The gradient of $L$ is ${rat(g)}$, so the perpendicular gradient is ${rat(k)}$. Through $P{pt(px, py)}$: $y {sg(-py)} = {rat(k)}(x {sg(-px)})$, which gives $y = {lin(k, py - k * px)}$.",
             "Read the gradient of $L$ from two points where it crosses the grid exactly.", [f"Eq({S(g)}*({S(k)}), -1)", f"Eq(({S(k)})*({px})+({S(py - k * px)}), {py})"],
             fig=plane(lines=[(g, b, "L")], points=[(px, py, "P")]))


def geq(g, px, py):
    g = Q(g)
    p, q, d = g.p, -g.q, g.q * py - g.p * px
    if p < 0:
        p, q, d = -p, -q, -d
    d = Q(d)
    return p, q, int(d)


def ge(g, px, py):
    p, q, d = geq(g, px, py)
    return f"${co(p, 'x')} {'-' if q < 0 else '+'} {co(abs(q), 'y')}{tail(d)} = 0$"


@A.kind("multi-step", 2, [(1, 2, 5, 10), (-3, 4, 3, 0), (2, -5, 6, 7)])
def _(a, b, c, d):
    g, mx, my = Q(d - b, c - a), Q(a + c, 2), Q(b + d, 2)
    k = -1 / g
    p, q, r = geq(k, mx, my)
    return E(f"The points $A{pt(a, b)}$ and $B{pt(c, d)}$ are given. Find the equation of the perpendicular bisector of $[AB]$. Give your answer in the form $ax + by + d = 0$, where $a$, $b$ and $d$ are integers.", ge(k, mx, my),
             [(ge(g, mx, my), "parallel", "That line goes through the midpoint, but it is the line $(AB)$ itself."), (ge(k, a, b), "halfway", "That line is perpendicular to $[AB]$, but it goes through $A$ and not through the midpoint."), (ge(-g, mx, my), "negate-only")],
             f"The midpoint is ${pt(mx, my)}$. The gradient of $(AB)$ is ${rat(g)}$, so the bisector has gradient ${rat(k)}$: $y {sg(-my) if my else ''} = {rat(k)}{fac(mx)}$. Multiply by ${Q(k).q}$ and collect all terms on one side.".replace("y  =", "y ="),
             "The perpendicular bisector goes through the midpoint of the segment.", [f"Eq(({p})*{S(mx)}+({q})*{S(my)}+({r}), 0)", f"Eq(Rational(-({p}), {q})*Rational({d}-({b}), {c}-({a})), -1)"])


@A.kind("reverse", 2, [(2, 6, -3), (1, 7, 2), (-3, 5, Q(1, 3))])
def _(u, v, g):
    g = Q(g)
    k = (v * g + u) / (1 + g)
    return E(f"The line through the points $(k,\\ {u})$ and $({v},\\ k)$ has gradient ${rat(g)}$. Find the value of $k$.", m(k),
             [(m((v + u * g) / (g + 1)), "invert-only", "The gradient was turned over: the change in $y$ goes on top."), (m((u - g * v) / (1 - g)), "sign", "The two points were subtracted in different orders on the top and on the bottom."), (m((g * v + u) / 2), "arith", "The gradient multiplies both terms of the bracket."), (m(-k), "sign")],
             f"$\\frac{{k {sg(-u)}}}{{{v} - k}} = {rat(g)}$, so $k {sg(-u)} = {rat(g)}({v} - k)$. This gives $k = {rat(k)}$.",
             "Write the gradient of the line in terms of $k$.", [f"Eq(solve((x-({u}))-({S(g)})*({v}-x), x)[0], {S(k)})", f"Ne({S(k)}, {v})"])


@A.kind("reverse", 2, [(3, 4, 6), (2, 5, 20), (1, 6, 27)])
def _(p, q, T):
    c = sp.sqrt(2 * p * q * T)
    return E(f"The line ${co(p, 'x')} + {q}y = c$, where $c > 0$, forms a triangle with the two axes. The area of this triangle is ${T}$ square units. Find the value of $c$.", ex(c),
             [(ex(sp.sqrt(p * q * T)), "forgot-half"), (m(c**2), "not-rooted"), (ex(sp.sqrt(2 * T)), "arith", "The intercepts are not both $c$. Put $y = 0$, then $x = 0$, in the equation.")],
             f"The intercepts are ${'c' if p == 1 else fr('c', p)}$ and ${fr('c', q)}$, so the area is $\\frac{{c^2}}{{{2 * p * q}}} = {T}$. Then $c^2 = {c**2}$ and $c = {c}$.",
             "Write both intercepts in terms of $c$.", [f"Eq(Rational(1,2)*Rational({c},{p})*Rational({c},{q}), {T})"])


@A.kind("modelling", 2, [("A tank", 5, 420, 20, 240), ("A garden pool", 10, 330, 25, 180), ("A fish pond", 4, 510, 14, 360)])
def _(what, t1, v1, t2, v2):
    r = Q(v1 - v2, t2 - t1)
    v0 = v1 + r * t1
    t = v0 / r
    assert t.q == 1
    return E(f"{what} is emptied by a pump at a constant rate. The table shows the volume of water left $t$ minutes after the pump starts. Find the value of $t$ when no water is left.{table(['Time $t$ (minutes)', m(t1), m(t2)], [['Volume (litres)', m(v1), m(v2)]])}", m(t),
             [(m(v2 / r), "halfway", f"That is the time that is still needed after $t = {t2}$."), (m(v1 / r), "arith", f"The pump had already worked for ${t1}$ minutes when ${v1}$ litres were left."), (m(v0), "halfway", "That is the volume at the start, in litres.")],
             f"The gradient is $\\frac{{{v2} - {v1}}}{{{t2} - {t1}}} = {rat(-r)}$ litres per minute. From $t = {t2}$ the last ${v2}$ litres need ${rat(v2 / r)}$ minutes more, so $t = {t2} + {rat(v2 / r)} = {t}$.",
             "How many litres leave each minute?", [f"Eq(solve({v1}+Rational({v2}-{v1},{t2}-{t1})*(x-{t1}), x)[0], {t})"])


@A.kind("find-the-mistake", 1, [(3, 4, 12, "Amira"), (5, -2, 10, "Jonas"), (2, 7, 14, "Sofia")])
def _(p, q, c, who):
    r = lambda v: m(v)
    return E(f"The line $L$ has equation ${p}x {'-' if q < 0 else '+'} {co(abs(q), 'y')} = {c}$. {who} says: “The gradient of $L$ is ${p}$, so a line perpendicular to $L$ has gradient $-\\frac{{1}}{{{p}}}$.” Find the correct gradient of a line perpendicular to $L$.", r(Q(q, p)),
             [(r(Q(-1, p)), "arith", f"The number ${p}$ is not the gradient. Write the equation with $y$ alone on one side first."), (r(Q(-p, q)), "halfway", "That is the gradient of $L$ itself."), (r(Q(-q, p)), "sign")],
             f"With $y$ alone, $y = {lin(Q(-p, q), Q(c, q))}$, so $L$ has gradient ${rat(Q(-p, q))}$. The perpendicular gradient is ${rat(Q(q, p))}$, because the two gradients multiply to $-1$.",
             "Write the equation in the form $y = mx + c$.", [f"Eq(solve(diff(solve({p}*x+({q})*y-{c}, y)[0], x)*z+1, z)[0], Rational({q},{p}))"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Functions, domain and range", "The domain is about values of $x$. The range is about values of $y$.",
         "Use function notation and find domains and ranges from formulas, graphs and stories.",
         "No zero in a denominator, no negative number under a square root, only positive numbers in a logarithm. For the range, check the end points and the turning points.")


@B.kind("figure", 1, [(Q(1, 2), 1, -3, -3, 3, False), (Q(-1, 2), -1, 4, -5, 1, False), (Q(1, 2), -2, -5, -4, 2, True)])
def _(a, h, k, lo, hi, op):
    f = lambda x: float(a) * (x - h) ** 2 + k
    u, v = Q(a) * (lo - h) ** 2 + k, Q(a) * (hi - h) ** 2 + k
    L, H = min(u, v, k), max(u, v, k)
    t = "<" if op else LE
    e1, e2 = sorted((u, v))
    return E(f"The whole graph of $y = f(x)$ is shown. {'The open circle marks a point that is not on the graph. ' if op else ''}Write down the range of $f$ as an inequality in $y$.", between(L, H, "y", LE, t),
             [(between(e1, e2, "y", LE, t), "ends-only"), (between(lo, hi, "y", LE, t), "domain-for-range"), (between(L, H, "y", LE if op else "<", LE if op else "<"), "strict")],
             (f"The lowest point has $y = {rat(L)}$. At the open circle $y = {rat(H)}$, but this value is not reached." if op else f"The lowest $y$-value on the graph is ${rat(L)}$ and the highest is ${rat(H)}$. Both are reached.") + f" The turning point ${pt(h, k)}$ gives one of these values.",
             "Look for the lowest and the highest point of the graph.", [f"Eq(({S(a)})*({lo}-({h}))**2+({k}), {S(u)})", f"Eq(({S(a)})*({hi}-({h}))**2+({k}), {S(v)})", f"Eq(Min({S(u)}, {S(v)}, {k}), {S(L)})", f"Eq(Max({S(u)}, {S(v)}, {k}), {S(H)})"],
             fig=gr([[(float(x), f(x)) for x in [lo + (hi - lo) * i / 60 for i in range(61)]]], points=[(lo, float(u))] + ([] if op else [(hi, float(v))]), **({"open": [(hi, float(v))]} if op else {})))


@B.kind("direct", 1, [(1, 3, -5), (1, -7, 4), (3, -2, -6)])
def _(p, b, c):
    g = lambda *t: f"${qd(*t, x='a')}$"
    return E(f"The function $f$ is defined by $f(x) = {qd(p, b, c)}$. Find $f(2a) - 2f(a)$ in terms of $a$. Simplify your answer.", g(2 * p, 0, -c),
             [("$0$", "arith", "$f(2a)$ is not the same as $2f(a)$."), (m(-c), "arith", "The whole of $2a$ is squared: $(2a)^2 = 4a^2$."), (g(2 * p, 0, 0), "arith", f"The constant ${c}$ in $f(a)$ must be doubled too."), (g(2 * p, 4 * b, 3 * c), "sign", "The minus sign belongs to every term of $2f(a)$.")],
             f"$f(2a) = {qd(4 * p, 2 * b, c, 'a')}$ and $2f(a) = {qd(2 * p, 2 * b, 2 * c, 'a')}$. The difference is ${qd(2 * p, 0, -c, 'a')}$.",
             "Put $2a$ in brackets in place of $x$.", [f"Eq(expand(({p}*(2*x)**2+({b})*(2*x)+({c}))-2*({p}*x**2+({b})*x+({c}))), {2 * p}*x**2-({c}))"])


@B.kind("multi-step", 2, [(2, -6, 10), (3, 6, 1), (4, -2, 5)])
def _(p, q, r):
    a = Q(-q, p)
    return E(f"Find the largest possible domain of $f(x) = \\ln({lin(p, q)}) + \\sqrt{{{r} - x}}$. Write it as a double inequality.", between(a, r, "x", "<", LE),
             [(between(a, r, "x", LE, LE), "strict", "The logarithm of $0$ does not exist."), (between(a, r), "strict", "The square root of $0$ exists: it is $0$."), (between(a, r, "x", LE, "<"), "strict", "The two end values are the wrong way round: $\\ln 0$ does not exist, but $\\sqrt{0}$ does."), (f"$x > {rat(a)}$", "one-side", "The square root gives a second condition.")],
             f"The logarithm needs ${lin(p, q)} > 0$, so $x > {rat(a)}$. The square root needs ${r} - x \\ge 0$, so $x \\le {r}$. Both must be true.",
             "Write one condition for the logarithm and one for the square root.", [f"Eq({p}*{S(a)}+({q}), 0)", f"{S(a)} < {r}", f"solveset({p}*x+({q}) > 0, x, Reals).intersect(solveset({r}-x >= 0, x, Reals)) == Interval.Lopen({S(a)}, {r})"])


@B.kind("reverse", 2, [(-2, 7, 6, GE), (5, -3, 4, LE), (-1, 2, 3, GE)])
def _(h, u, v, s):
    a = Q(v * v, u - h)
    return E(f"The largest possible domain of $f(x) = \\sqrt{{ax + b}}$ is $x {s} {h}$, and $f({u}) = {v}$. Find the value of $a$.", m(a),
             [(m(Q(v, u - h)), "arith", f"If $\\sqrt{{ax + b}} = {v}$, then $ax + b = {v}^2$."), (m(-a), "sign"), (m(Q(v * v, u + h)), "bracket-sign", f"The expression $ax + b$ is zero at $x = {h}$, so it is $a({xh(h)})$."), (m(-a * h), "halfway", "That is the value of $b$.")],
             f"$ax + b$ is zero at $x = {h}$, so it equals $a({xh(h)})$. At $x = {u}$: ${co(u - h, 'a')} = {v}^2 = {v * v}$, so $a = {rat(a)}$.",
             "Where is $ax + b$ equal to zero?", [f"Eq(solve(x*({u}-({h}))-{v}**2, x)[0], {S(a)})", f"{S(a)} {'>' if s == GE else '<'} 0"])


@B.kind("multi-step", 2, [(1, 2, -3, 0, 5), (-1, -1, 9, -4, 1), (1, 1, -4, 2, 5)])
def _(a, h, k, lo, hi):
    b, c = -2 * a * h, a * h * h + k
    u, v = a * (lo - h) ** 2 + k, a * (hi - h) ** 2 + k
    ins = lo < h < hi
    vals = [u, v] + ([k] if ins else [])
    L, H = min(vals), max(vals)
    first = (between(min(u, v), max(u, v), "y", LE, LE), "ends-only") if ins else (between(min(k, u, v), max(k, u, v), "y", LE, LE), "halfway", f"The turning point is at $x = {h}$. Is this value of $x$ in the domain?")
    return E(f"The function $f$ is defined by $f(x) = {qd(a, b, c)}$ for ${lo} \\le x \\le {hi}$. Find the range of $f$ as a double inequality in $y$.", between(L, H, "y", LE, LE),
             [first, (f"$y {GE if a > 0 else LE} {k}$", "one-side", f"That is the range when $x$ can be any real number. Here $x$ stays between ${lo}$ and ${hi}$."), (between(lo, hi, "y", LE, LE), "domain-for-range")],
             f"$f(x) = {vf(a, h, k)}$ has its turning point at ${pt(h, k)}$, " + ("inside" if ins else "outside") + f" the domain. The end values are $f({lo}) = {u}$ and $f({hi}) = {v}$. So the range is ${L} \\le y \\le {H}$.",
             "Find the turning point and check whether its $x$-value is in the domain.", [f"Eq(({a}*x**2+({b})*x+({c})).subs(x,{lo}), {u})", f"Eq(({a}*x**2+({b})*x+({c})).subs(x,{hi}), {v})", f"imageset(Lambda(x, {a}*x**2+({b})*x+({c})), Interval({lo},{hi})) == Interval({L},{H})"])


@B.kind("modelling", 3, [(60, "wire"), (84, "string"), (50, "ribbon")])
def _(p, what):
    return E(f"A piece of {what} ${p}$ cm long is formed into an isosceles triangle. The two equal sides are $x$ cm each, so the third side is $b(x) = {p} - 2x$ cm. Find the domain of $b$ for which the triangle exists, as a double inequality.", between(Q(p, 4), Q(p, 2)),
             [(between(0, Q(p, 2)), "halfway", "The third side must also be shorter than the two equal sides together."), (between(0, p), "arith", f"With $x = {p // 2}$ the whole length is already used."), (between(Q(p, 4), Q(p, 2), "x", LE, LE), "strict", "At the end values the triangle is flat, so it is not a triangle."), (f"$x > {rat(Q(p, 4))}$", "one-side", "The third side must also be longer than $0$ cm.")],
             f"The third side is positive: ${p} - 2x > 0$, so $x < {rat(Q(p, 2))}$. It is shorter than the other two together: ${p} - 2x < 2x$, so $x > {rat(Q(p, 4))}$.",
             "In every triangle, two sides together are longer than the third side.", [f"solveset({p}-2*x > 0, x, Reals).intersect(solveset({p}-2*x < 2*x, x, Reals)) == Interval.open({S(Q(p, 4))}, {S(Q(p, 2))})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, "Graphs and their key features", "Decide which coordinate the question asks for.",
         "Read turning points, zeros and intersections from graphs, and use them to solve equations and inequalities.",
         "Zeros solve $f(x) = 0$. Intersections solve $f(x) = g(x)$. A greatest value is a $y$-coordinate.")


@C.kind("figure", 1, [(2, 4, 1), (1, 2, -1), (2, -3, 2)])
def _(w, amp, c):
    f = lambda x: amp * (x**3 - 3 * w * w * x) / (2 * w**3) + c
    L, H = c - abs(amp), c + abs(amp)
    e = f"({amp}*(x**3-3*{w * w}*x)/{2 * w**3}+({c}))"
    return E("The graph of $y = f(x)$ is shown, with its two turning points marked. The graph continues in the same way beyond the grid. Find all values of $k$ for which the equation $f(x) = k$ has exactly three solutions. Give an inequality.", between(L, H, "k"),
             [(between(L, H, "k", LE, LE), "strict", "At the height of a turning point the horizontal line meets the graph only twice."), (between(-w, w, "k"), "domain-for-range", "Those are the $x$-coordinates of the turning points. The line $y = k$ is horizontal."), (outside(L, H, "k"), "wrong-region", "There the line $y = k$ meets the graph only once.")],
             f"The solutions of $f(x) = k$ are the points where the horizontal line $y = k$ meets the graph. It meets the graph three times when it lies between the turning points, at heights ${L}$ and ${H}$.",
             "Imagine the horizontal line $y = k$ moving up and down.", [f"Eq({e}.subs(x,{w}), {c - amp})", f"Eq({e}.subs(x,-{w}), {c + amp})", f"Eq(diff({e}, x).subs(x,{w}), 0)"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 240), points=[(-w, c + amp), (w, c - amp)]))


@C.kind("multi-step", 2, [(12, 1, 4), (20, -2, 5), (24, 5, 3)])
def _(N, h, k):
    b, c = -2 * h, h * h + k
    return E(f"Find the greatest value of $f(x) = {fr(N, qd(1, b, c))}$.", m(Q(N, k)),
             [(m(Q(N, c)), "arith", "That is the value at $x = 0$. The denominator can be smaller."), (m(h), "halfway", "That is the value of $x$ where the greatest value occurs."), (m(k), "halfway", "That is the least value of the denominator.")],
             f"The denominator is ${vf(1, h, k)}$. It is always positive and its least value is ${k}$, at $x = {h}$. So the greatest value of $f$ is $\\frac{{{N}}}{{{k}}} = {rat(Q(N, k))}$.",
             "The fraction is greatest when its denominator is least.", [f"Eq({N}/(x**2+({b})*x+({c})).subs(x, solve(diff(x**2+({b})*x+({c}), x), x)[0]), {S(Q(N, k))})"])


@C.kind("multi-step", 2, [(1, 2, -1, 3), (2, 1, -2, 1), (-3, 5, 1, 3)])
def _(g, d, r, s):
    b, c = -(r + s) + g, r * s + d
    dx, dy = s - r, abs(g) * (s - r)
    L = dx * sp.sqrt(1 + g * g)
    return E(f"The curve $y = {qd(1, b, c)}$ and the line $y = {lin(g, d)}$ meet at the points $A$ and $B$. Find the length of $[AB]$. Give your answer in the form $a\\sqrt{{b}}$, where $a$ and $b$ are integers and $b$ is as small as possible.", ex(L),
             [(m(dx), "halfway", "That is only the difference of the $x$-coordinates."), (m(dx + dy), "arith", "The two differences must be squared before they are added, and then the root is taken."), (ex(sp.sqrt(dx + dy)), "arith", "The differences must be squared before they are added."), (ex(abs(r + s) * sp.sqrt(1 + g * g)), "sign", "The $x$-coordinates must be subtracted, not added.")],
             f"${qd(1, b, c)} = {lin(g, d)}$ gives ${qd(1, -(r + s), r * s)} = 0$, so $x = {r}$ or $x = {s}$. The points are ${pt(r, g * r + d)}$ and ${pt(s, g * s + d)}$. Then $AB = \\sqrt{{{dx}^2 + {dy}^2}} = {sp.latex(L)}$.",
             "Find the coordinates of both points first.", [f"solve(x**2+({b})*x+({c})-(({g})*x+({d})), x) == [{r}, {s}]", f"Eq(sqrt(({s}-({r}))**2+(({g})*({s}-({r})))**2), {sp.sstr(L)})"])


@C.kind("direct", 2, [("5x\\mathrm{e}^{-\\frac{x}{3}}", "5*x*exp(-x/3)", "3"), ("4x^2\\mathrm{e}^{-x}", "4*x**2*exp(-x)", "2"), ("10x \\cdot 2^{-x}", "10*x*2**(-x)", "1/log(2)")])
def _(t, e, at):
    x = sp.Symbol("x")
    F = sp.sympify(e)
    X0 = sp.sympify(at)
    v = float(F.subs(x, X0))
    key = sf(v)
    cut = f"{math.floor(v * 100) / 100:.2f}"
    x0 = str(X0) if X0.is_Integer else sf(X0)
    return E(f"The function $f$ is defined by $f(x) = {t}$ for $x \\ge 0$. Use a graphic display calculator to find the greatest value of $f$, correct to $3$ significant figures.", f"${key}$",
             [(f"${x0}$", "halfway", "That is the value of $x$ at the highest point. The greatest value is its $y$-coordinate."), (f"${sf(F.subs(x, 1))}$", "arith", "That is $f(1)$. The graph goes higher than this."), (f"${cut}$", "arith", "The extra digits were cut off. Round to the nearest value."), ("$0$", "arith", "That is $f(0)$, the least value.")],
             f"Draw the graph and use the maximum command. The highest point is about $({x0},\\ {key})$. The greatest value is the $y$-coordinate, ${key}$.",
             "Draw the graph with a window such as $0 \\le x \\le 10$ and look for the highest point.", [f"Eq(diff({e}, x).subs(x, {at}).simplify(), 0)", near(f"({e}).subs(x, {at})", key)])


@C.kind("figure", 2, [(-1, -1, 3, 1, -2, GE), (Q(1, 2), -2, 4, Q(-1, 2), 1, ">"), (Q(-1, 2), -4, 2, 1, 1, LE)])
def _(a, r, s, g, d, rel):
    b, c = -Q(a) * (r + s) + g, Q(a) * r * s + d
    f = lambda x: float(a) * x * x + float(b) * x + float(c)
    ins = (a > 0) == (rel == LE)
    st = rel == ">"
    lo, hi = ("<", "<") if st else (LE, LE)
    out = outside(r, s) if st else outside(r, s, "x", LE, GE)
    inn = between(r, s, "x", lo, hi)
    ks = (inn, out) if ins else (out, inn)
    other = (between(r, s, "x", LE, LE) if st else between(r, s)) if ins else (outside(r, s, "x", LE, GE) if st else outside(r, s))
    sym = {GE: ">=", LE: "<=", ">": ">"}[rel]
    setk = {(True, False): f"Interval({r},{s})", (False, True): f"Union(Interval.open(-oo,{r}), Interval.open({s},oo))", (False, False): f"Union(Interval(-oo,{r}), Interval({s},oo))"}[(ins, st)]
    return E(f"The curve $y = f(x)$ and the line $y = g(x)$ meet at the points $A$ and $B$, as shown. Solve the inequality $f(x) {rel} g(x)$.", ks[0],
             [(ks[1], "wrong-region", "There the curve is on the other side of the line."), (other, "strict"), (f"$x {'>' if st else GE} {s}$" if not ins else f"$x {LE} {s}$", "one-side"), (between(min(g * r + d, g * s + d), max(g * r + d, g * s + d), "x", lo, hi), "domain-for-range", "Those are the $y$-coordinates of $A$ and $B$. The inequality is about $x$.")],
             f"The curve and the line meet at $x = {r}$ and $x = {s}$. The curve is {'below' if rel == LE else 'above'} the line {'between these values' if ins else 'to the left of the first value and to the right of the second'}" + (". The points $A$ and $B$ do not count, because the sign is strict." if st else ". The points $A$ and $B$ count too."),
             f"Where is the curve {'below' if rel == LE else 'above'} the line?", [f"solveset(({S(a)})*x**2+({S(b)})*x+({S(c)}) {sym} ({S(g)})*x+({d}), x, Reals) == {setk}"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 200), lines=[(g, d)], points=[(r, float(g * r + d), "A"), (s, float(g * s + d), "B")]))


@C.kind("compare", 2, [((4, -1, -2, -5, 3, -5), 3), ((-6, -2, 1, 5, 2, -1), 2), ((3, -1, 2, 5, -4, 1), 4)])
def _(ys, k):
    xs = range(-2, 4)
    neg = sum(y < 0 for y in ys)
    return E(f"The graph of $y = f(x)$ is one unbroken curve. The table gives some of its values. Find the least possible number of zeros of $f$ for $-2 \\le x \\le 3$.{table(['$x$', *map(m, xs)], [['$f(x)$', *map(m, ys)]])}", m(k),
             [(m(0), "arith", "A zero can lie between two values of $x$ in the table."), (m(neg), "arith", "That counts the negative values. Count the places where the sign changes."), (m(5), "arith", "Not every gap between two columns must hold a zero.")],
             f"An unbroken curve that goes from a positive to a negative value, or back, must cross the $x$-axis between them. The sign changes ${k}$ times in the table, so there are at least ${k}$ zeros.",
             "What must happen between a positive value and a negative value?", ["Eq(" + "+".join(f"Heaviside(-({a})*({b}))" for a, b in zip(ys, ys[1:])) + f", {k})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Composite functions", "In $(f \\circ g)(x)$ the function $g$ is used first.",
         "Work out composite functions, find a missing part of one, and find where a composite exists.",
         "$(f \\circ g)(x) = f(g(x))$: put the whole of $g(x)$ in place of $x$ in $f$.")


@D.kind("figure", 1, [((Q(1, 2), -3), (-1, 2), "gf", -2), ((Q(-1, 2), 4), (1, 2), "fg", 2), ((1, -5), (-1, -1), "gf", -3)])
def _(f_, g_, o, u):
    a, c = f_
    p, q = g_
    f, g = (lambda x: Q(a) * x * x + c), (lambda x: Q(p) * x + q)
    k, w = (g(f(u)), f(g(u))) if o == "gf" else (f(g(u)), g(f(u)))
    i = f(u) if o == "gf" else g(u)
    A_, B_ = ("g", "f") if o == "gf" else ("f", "g")
    e = {"f": lambda t: f"(({S(a)})*({t})**2+({c}))", "g": lambda t: f"(({p})*({t})+({q}))"}
    return E(f"The curve is the graph of $f$ and the straight line is the graph of $g$. Find $({A_} \\circ {B_})({u})$.", m(k),
             [(m(w), "order", f"In $({A_} \\circ {B_})(x)$ the function ${B_}$ comes first."), (m(f(u) * g(u)), "arith", "The two values were multiplied. The first result must go into the second function."), (m(i), "halfway", f"That is only ${B_}({u})$. Now use the graph of ${A_}$."), (m(f(u) + g(u)), "arith", "The two values were added.")],
             f"From the graphs, ${B_}({u}) = {rat(i)}$ and then ${A_}({rat(i)}) = {rat(k)}$.",
             f"Read ${B_}({u})$ first. Use the result as the next value of $x$.", [f"Eq({e[A_](e[B_](u))}, {S(k)})"],
             fig=gr(curve(lambda x: float(f(Q(x))), (-6, 6), (-6, 6), 200), lines=[(p, q)]))


@D.kind("reverse", 2, [((2, -1), (0, 3, 5)), ((-3, 4), (0, 2, -5)), ((5, 2), (1, -2, 3))])
def _(f_, g_):
    p, q = f_
    h = (p * g_[0], p * g_[1], p * g_[2] + q)
    G = lambda *t: f"$g(x) = {qd(*t)}$"
    d = lambda t: tuple(Q(v, p) for v in t)
    fs = f"{p}x {sg(q)}" if p > 0 else f"{q} - {-p}x"
    return E(f"It is given that $f(x) = {fs}$ and $(f \\circ g)(x) = {qd(*h)}$. Find $g(x)$.", G(*g_),
             [(G(*d(h)), "arith", f"Before you divide by ${p}$, remove the constant term of $f$."), (G(h[0], h[1], h[2] - q), "arith", f"The division by ${p}$ was forgotten."), (G(*d((h[0], h[1], h[2] + q))), "sign", "The constant term of $f$ was moved with the wrong sign.")],
             f"$f(g(x)) = {co(p, 'g(x)')} {sg(q)}$, so ${co(p, 'g(x)')} = {qd(h[0], h[1], h[2] - q)}$ and $g(x) = {qd(*g_)}$.",
             "Write $f(g(x))$ with $g(x)$ in place of $x$, then solve for $g(x)$.", [f"Eq(expand(({p})*(({g_[0]})*x**2+({g_[1]})*x+({g_[2]}))+({q})), ({h[0]})*x**2+({h[1]})*x+({h[2]}))"])


@D.kind("reverse", 3, [(2, 0, 5), (-3, 1, -4), (1, -4, 7)])
def _(s, b, c):
    B_, C_ = 2 * s + b, s * s + b * s + c
    F = lambda *t: f"$f(x) = {qd(*t)}$"
    return E(f"It is given that $g(x) = {lin(1, s)}$ and $(f \\circ g)(x) = {qd(1, B_, C_)}$. Find $f(x)$.", F(1, b, c),
             [(F(1, 2 * s + B_, s * s + B_ * s + C_), "inside-out", f"That puts ${lin(1, s)}$ into the composite once more. The step must be undone: replace $x$ by ${lin(1, -s)}$."), (F(1, B_, C_ - s), "arith", "Here $g$ acts before $f$, so its constant cannot simply be taken away at the end."), (F(1, B_ - 2 * s, s * s + C_), "arith", f"The replacement of $x$ by ${lin(1, -s)}$ must be made in every term, not only in $x^2$.")],
             f"Let $t = {lin(1, s)}$, so $x = {lin(1, -s, 't')}$. Then $f(t) = ({lin(1, -s, 't')})^2 {sg(B_)[0]} {co(abs(B_), '(' + lin(1, -s, 't') + ')')} {sg(C_)} = {qd(1, b, c, 't')}$.",
             "Call $g(x) = t$ and write $x$ in terms of $t$.", [f"Eq(expand((x+({s}))**2+({b})*(x+({s}))+({c})), x**2+({B_})*x+({C_}))"])


@D.kind("multi-step", 2, [(3, 1), (5, 4), (-7, 32)])
def _(p, q):
    r = int(sp.sqrt(p + q))
    rt = lambda v: f"$x = {sp.latex(-sp.sqrt(v))},\\ x = {sp.latex(sp.sqrt(v))}$"
    return E(f"The functions $f$ and $g$ are defined by $f(x) = {fr(1, xh(p))}$, $x \\ne {p}$, and $g(x) = x^2 - {q}$. Find both values of $x$ that are not in the domain of $f \\circ g$.", X(-r, r),
             [(m(p).replace("$", "$x = ", 1), "halfway", f"That value is not allowed in $f$ itself. In $f \\circ g$ it is $g(x)$ that must not equal ${p}$."), (rt(q), "arith", f"These values make $g(x) = 0$. The problem comes when $g(x) = {p}$."), (X(-(p + q), p + q), "not-rooted"), (X(r), "one-root")],
             f"$f(g(x))$ does not exist when $g(x) = {p}$. Then $x^2 - {q} = {p}$, so $x^2 = {p + q}$ and $x = \\pm {r}$.",
             "Which value must $g(x)$ not take?", [f"solve(x**2-{q}-({p}), x) == [{-r}, {r}]"])


@D.kind("figure", 3, [(Q(1, 2), 2, -4, 0, 6), (Q(-1, 2), -1, 4, -3, 3), (Q(1, 2), -2, -3, 0, 2)])
def _(a, h, k, lo, hi):
    f = lambda x: Q(a) * (Q(x) - h) ** 2 + k
    ins = lo < h < hi
    u, v = f(lo), f(hi)
    L, H = (min(u, v, k), max(u, v, k)) if ins else (min(u, v), max(u, v))
    w = (between(min(u, v), max(u, v), "y", LE, LE), "ends-only", "That uses only the two end values of $g$. The turning point of $f$ lies between them.") if ins else (between(min(u, v, k), max(u, v, k), "y", LE, LE), "halfway", f"The turning point of $f$ is at $x = {h}$, and $g(x)$ never takes this value.")
    return E(f"The graph of $f$ is shown. The range of another function $g$ is ${lo} \\le y \\le {hi}$. Find the range of $f \\circ g$ as a double inequality in $y$.", between(L, H, "y", LE, LE),
             [w, (f"$y {GE if a > 0 else LE} {k}$", "one-side", "That is the range of $f$ when every value of $x$ is allowed. Here only the outputs of $g$ go into $f$."), (between(lo, hi, "y", LE, LE), "halfway", "That is the range of $g$. These values still have to go into $f$.")],
             f"The outputs of $g$ are the inputs of $f$, so look at the graph of $f$ only for ${lo} \\le x \\le {hi}$. There $f({lo}) = {rat(u)}$ and $f({hi}) = {rat(v)}$" + (f", and the turning point ${pt(h, k)}$ is included." if ins else ", and there is no turning point in this part.") + f" So ${rat(L)} \\le y \\le {rat(H)}$.",
             "The outputs of $g$ are the inputs of $f$. Which part of the graph is used?", [f"imageset(Lambda(x, {S(a)}*(x-({h}))**2+({k})), Interval({lo},{hi})) == Interval({S(L)},{S(H)})"],
             fig=gr(curve(lambda x: float(f(x)), (-6, 6), (-6, 6), 200)))


@D.kind("reverse", 2, [((3, 5, 2, 1, 4), 1), ((4, 1, 5, 3, 2), 4), ((2, 5, 4, 1, 3), 5)])
def _(ys, t):
    f = dict(zip(range(1, 6), ys))
    inv = {v: k for k, v in f.items()}
    k = inv[inv[t]]
    return E(f"The table shows all the values of a function $f$. Solve the equation $(f \\circ f)(x) = {t}$.{table(['$x$', *map(m, range(1, 6))], [['$f(x)$', *map(m, ys)]])}", X(k),
             [(X(inv[t]), "halfway", f"That solves $f(x) = {t}$. The function is used twice, so go back one more step."), (X(f[f[t]]), "order", f"That is $(f \\circ f)({t})$. Here ${t}$ is the result, not the start."), (X(f[t]), "order", f"That is $f({t})$. Here ${t}$ is the result, not the start.")],
             f"The last step gives ${t}$, and $f({inv[t]}) = {t}$. So $f(x) = {inv[t]}$, and the table gives $x = {k}$.",
             f"Work backwards. For which number is $f$ equal to ${t}$?", [f"Eq(Matrix([{', '.join(map(str, ys))}])[Matrix([{', '.join(map(str, ys))}])[{k}-1]-1], {t})"])


# ---------------------------------------------------------------- E
Ep = Part("E", 2, "Inverse functions", "If $f(a) = b$, then $f^{-1}(b) = a$.",
          "Find and use inverse functions from formulas, graphs and given values, and find their domains.",
          "Write $y = f(x)$, swap $x$ and $y$, and solve for $y$. Domain and range change places, and the graphs are reflections in $y = x$.")


@Ep.kind("figure", 1, [(((-5, -4), (0, -1), (3, 2), (5, 3), (6, 6)), 3), (((-6, 5), (-4, 2), (0, 0), (2, -3), (5, -5)), 2), (((-5, -6), (-1, -4), (3, -1), (5, 4)), -1)])
def _(ps, t):
    d = dict(ps)
    k = {y: x for x, y in ps}[t]
    r = d[t]
    return E(f"The graph shows $y = f^{{-1}}(x)$, the inverse of a function $f$. Find $f({t})$.", m(k),
             [(m(r), "order", f"That is $f^{{-1}}({t})$, read from the graph directly."), (m(Q(1, r)), "reciprocal", "$f$ is the inverse of the function shown. It is not $1$ divided by it."), (m(-k), "sign")],
             f"The point ${pt(k, t)}$ is on the graph of $f^{{-1}}$, so $f^{{-1}}({k}) = {t}$. This means $f({t}) = {k}$.",
             f"For the graph shown, which input gives the output ${t}$?", [f"Eq(interpolate([({k}, {t}), ({t}, {r})], x).subs(x, {k}), {t})"],
             fig=plane(paths=[ps], points=[p for p in ps]))


@Ep.kind("direct", 2, [(2, 1, 1, -3), (4, -1, 2, -5), (3, 2, 1, 0)])
def _(a, b, c, d):
    G = lambda n1, n0, d1, d0: f"$f^{{-1}}(x) = {fr(lin(n1, n0), lin(d1, d0))}$"
    return E(f"The function $f$ is defined by $f(x) = {fr(lin(a, b), lin(c, d))}$, $x \\ne {rat(Q(-d, c))}$. Find $f^{{-1}}(x)$.", G(-d, b, c, -a),
             [(G(c, d, a, b), "reciprocal"), (G(-d, b, c, a), "sign"), (G(d, b, c, -a), "sign"), (G(-d, -b, c, -a), "sign")],
             f"Swap $x$ and $y$: ${'xy' if d == 0 else f"x({lin(c, d, chr(121))})"} = {lin(a, b, 'y')}$. Collect the terms with $y$: $y({lin(c, -a)}) = {lin(-d, b)}$. Divide by ${lin(c, -a)}$.",
             "After you swap $x$ and $y$, bring all terms with $y$ to one side and factorise.", [f"simplify((({a})*x+({b}))/(({c})*x+({d})) - (({a})*x+({b}))/(({c})*x+({d}))) == 0", f"simplify((({a})*z+({b}))/(({c})*z+({d}))).subs(z, (({-d})*x+({b}))/(({c})*x+({-a}))).simplify() == x"][1:])


@Ep.kind("multi-step", 2, [(3, 2, -1), (-1, -4, 1), (5, -3, -1)])
def _(h, k, s):
    r = lambda h_, k_, s_: "$f^{-1}(x) = " + (f"{h_} {'+' if s_ > 0 else '-'} \\sqrt{{{lin(1, -k_)}}}") + "$"
    return E(f"The function $f$ is defined by $f(x) = {qd(1, -2 * h, h * h + k)}$ for $x {GE if s > 0 else LE} {h}$. Find $f^{{-1}}(x)$.", r(h, k, s),
             [(r(h, k, -s), "wrong-region", f"The outputs of $f^{{-1}}$ must be in the domain of $f$, so they must satisfy $y {GE if s > 0 else LE} {h}$."), (r(-h, k, s), "bracket-sign"), (r(h, -k, s), "sign", "The constant outside the bracket moves to the other side with the opposite sign.")],
             f"$f(x) = {vf(1, h, k)}$. From $x = ({xh(h, 'y')})^2 {sg(k)}$ we get ${xh(h, 'y')} = \\pm\\sqrt{{{lin(1, -k)}}}$. The domain of $f$ gives $y {GE if s > 0 else LE} {h}$, so the {'positive' if s > 0 else 'negative'} root is needed.",
             "Complete the square first. Then decide which sign the square root needs.", [f"expand((({h})+({s})*sqrt(x-({k})))**2 + ({-2 * h})*(({h})+({s})*sqrt(x-({k}))) + ({h * h + k})) == x", f"Rational({s}) {'>' if s > 0 else '<'} 0"])


@Ep.kind("reverse", 2, [(12, 1, 1, 5), (24, 2, 1, 10), (18, -1, 3, 10)])
def _(N, p, lo, hi):
    u, v = Q(N, lo + p), Q(N, hi + p)
    return E(f"The function $f$ is defined by $f(x) = {fr(N, lin(1, p))}$ for ${lo} \\le x \\le {hi}$. Find the domain of $f^{{-1}}$ as a double inequality in $x$.", between(v, u, "x", LE, LE),
             [(between(lo, hi, "x", LE, LE), "not-swapped", "That is the domain of $f$. The domain of $f^{-1}$ is the range of $f$."), (between(u, v, "x", LE, LE), "arith", f"No number is at least ${rat(u)}$ and at most ${rat(v)}$. Put the smaller number first."), (between(v, u), "strict")],
             f"The domain of $f^{{-1}}$ is the range of $f$. Here $f$ decreases from $f({lo}) = {rat(u)}$ to $f({hi}) = {rat(v)}$, so the domain of $f^{{-1}}$ is ${rat(v)} \\le x \\le {rat(u)}$.",
             "The domain of $f^{-1}$ is the range of $f$.", [f"Eq(({N}/(x+({p}))).subs(x,{lo}), {S(u)})", f"Eq(({N}/(x+({p}))).subs(x,{hi}), {S(v)})"])


@Ep.kind("multi-step", 3, [(2, 1, 11, 8, 3), (3, -4, 14, -2, 9), (-1, 10, 3, 4, -5)])
def _(p, q, u, w, z):
    v = Q(u - q, p)
    fs = lin(p, q) if p > 0 else f"{q} - {co(-p, 'x')}"
    return E(f"The function $f$ is defined by $f(x) = {fs}$. The function $g$ has an inverse, with $g^{{-1}}({v}) = {w}$ and $g^{{-1}}({u}) = {z}$. Find $(f \\circ g)^{{-1}}({u})$.", m(w),
             [(m(z), "halfway", f"That undoes only $g$. The function $f$ must be undone first."), (m(v), "halfway", f"That is $f^{{-1}}({u})$. Now undo $g$."), (m(Q(z - q, p)), "order", "The two functions were undone in the wrong order. The last one used is the first one undone.")],
             f"We need $x$ with $f(g(x)) = {u}$. From $f$: $g(x) = {v}$. Then $x = g^{{-1}}({v}) = {w}$.",
             f"Let $x$ be the answer. Then $f(g(x)) = {u}$. What is $g(x)$?", [f"Eq(solve(({p})*x+({q})-({u}), x)[0], {v})", f"Eq(Piecewise(({w}, Eq(x, {v})), ({z}, Eq(x, {u}))).subs(x, solve(({p})*x+({q})-({u}), x)[0]), {w})"])


@Ep.kind("multi-step", 3, [(3, 1, 2, 5), (2, 0, 1, 4), (4, -2, 2, 7)])
def _(h, k, r, s):
    return E(f"The function $f$ is defined by $f(x) = {vf(1, h, k)}$ for $x \\ge {h}$. The graphs of $f$ and $f^{{-1}}$ meet at one point. Find its coordinates.", P2(s, s),
             [(P2(r, r), "extra-root", f"This point has $x = {r}$, which is not in the domain of $f$."), (P2(h, k), "halfway", "That is the vertex of the graph of $f$."), (P2(k, h), "halfway", "That is the end point of the graph of $f^{-1}$.")],
             f"$f$ is increasing, so its graph can meet the graph of $f^{{-1}}$ only on the line $y = x$. ${vf(1, h, k)} = x$ gives ${qd(1, -2 * h - 1, h * h + k)} = 0$, so $x = {r}$ or $x = {s}$. Only $x = {s}$ is in the domain.",
             "The two graphs are reflections of each other in the line $y = x$. Look for the point on that line.", [f"solve((x-{h})**2+({k})-x, x) == [{r}, {s}]", f"{r} < {h}", f"{s} >= {h}"])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, "Quadratic functions in three forms", "Choose the form that shows what you know.",
          "Move between the three forms of a quadratic function and build one from given features.",
          "$a(x - p)(x - q)$ shows the zeros, $a(x - h)^2 + k$ shows the vertex, $ax^2 + bx + c$ shows the $y$-intercept. The number $a$ is the same in all three.")


@Fp.kind("figure", 1, [(Q(1, 2), -2, 4), (-1, 1, 3), (2, -1, 2)])
def _(a, p, q):
    c = Q(a) * p * q
    G = lambda a_, p_, q_: f"$f(x) = {co(a_, fac(p_) + fac(q_))}$"
    return E("The graph of a quadratic function $f$ is shown. Three of its points are marked. Find $f(x)$ in the form $f(x) = a(x - p)(x - q)$.", G(a, p, q),
             [(G(a, -p, -q), "bracket-sign"), (G(1, p, q), "a-one", "The marked point on the $y$-axis does not fit this value of $a$."), (G(c, p, q), "arith", "The $y$-intercept is not $a$. Put $x = 0$ into the whole formula."), (G(-Q(a), p, q), "sign", "This parabola opens the other way.")],
             f"The zeros are ${p}$ and ${q}$, so $f(x) = a{fac(p)}{fac(q)}$. The point $(0,\\ {rat(c)})$ gives ${rat(c)} = {co(p * q, 'a')}$, so $a = {rat(a)}$.",
             "Start with the two $x$-intercepts. Then use the third marked point.", [f"Eq({S(a)}*(0-({p}))*(0-({q})), {S(c)})"],
             fig=gr(curve(lambda x: float(a) * (x - p) * (x - q), (-6, 6), (-6, 6), 240), points=[(p, 0), (q, 0), (0, float(c))]))


@Fp.kind("reverse", 2, [(1, 7, -5), (-5, 1, 3), (2, 4, 6)])
def _(p, q, k):
    h = Q(p + q, 2)
    c = h * h + k
    return E(f"The function $f(x) = x^2 + bx + c$ satisfies $f({p}) = f({q})$, and its least value is ${k}$. Find the value of $c$.", m(c),
             [(m(k), "halfway", "That is the $y$-coordinate of the vertex. The number $c$ is the value at $x = 0$."), (m(k - h * h), "sign"), (m(-2 * h), "halfway", "That is the value of $b$."), (m(p * q + k), "arith", f"The numbers ${p}$ and ${q}$ are not the zeros of $f$. They only give equal values.")],
             f"Equal values lie at equal distances from the axis of symmetry, so the axis is $x = {rat(h)}$. Then $f(x) = {vf(1, h, k)}$ and $c = f(0) = {rat(c)}$.",
             "Where is the axis of symmetry?", [f"Eq(({p}-{S(h)})**2, ({q}-({S(h)}))**2)", f"Eq(expand((x-({S(h)}))**2+({k})).subs(x,0), {S(c)})"])


@Fp.kind("reverse", 2, [(2, 4, -18), (-3, -1, 12), (Q(1, 2), 3, -8)])
def _(a, h, k):
    d2 = Q(-k) / a
    d = int(sp.sqrt(d2))
    G = lambda u, v: two("p", min(u, v), "q", max(u, v))
    return E(f"The graph of $y = {co(a, '(x - p)(x - q)')}$, where $p < q$, has its vertex at ${pt(h, k)}$. Find the values of $p$ and $q$.", G(h - d, h + d),
             [(G(h - d2, h + d2), "not-rooted"), (G(-d, d), "halfway", f"Those are the distances from the axis $x = {h}$, not the zeros."), (G(-h - d, -h + d), "bracket-sign")],
             f"$y = {vf(a, h, k)}$. At the zeros $({xh(h)})^2 = {d2}$, so ${xh(h)} = \\pm {d}$. This gives $p = {h - d}$ and $q = {h + d}$.",
             "Write the function in vertex form and find its zeros.", [f"Eq({S(a)}*({h}-({h - d}))*({h}-({h + d})), {k})", f"Eq(({h - d})+({h + d}), 2*({h}))"])


@Fp.kind("reverse", 3, [(3, 10, 2, -5), (-2, 15, 5, -3), (1, 12, 3, -4)])
def _(g, c, k, o):
    return E(f"The vertex of the parabola $y = x^2 - 2kx + {c}$, where $k > 0$, lies on the line $y = {lin(g, 0)}$. Find the value of $k$.", m(k),
             [(m(-o), "bracket-sign", "The vertex is at $x = k$, not at $x = -k$."), (m(Q(c, g)), "arith", f"The $y$-coordinate of the vertex is not ${c}$. Put $x = k$ into the equation."), (m(o), "wrong-region", "This value solves the equation, but the question says $k > 0$.")],
             f"$y = (x - k)^2 + {c} - k^2$, so the vertex is $(k,\\ {c} - k^2)$. On the line, ${c} - k^2 = {lin(g, 0, 'k')}$, so ${qd(1, g, -c, 'k')} = 0$ and $k = {k}$ or $k = {o}$. Since $k > 0$, $k = {k}$.",
             "Write both coordinates of the vertex in terms of $k$.", [f"solve({c}-x**2-({g})*x, x) == [{o}, {k}]"])


@Fp.kind("modelling", 3, [(12, 9, 5, "An arch of a bridge over a river", "water", "A boat with a rectangular front"), (20, 16, 7, "The entrance of a tunnel", "ground", "A machine with a rectangular front"), (18, 9, 8, "A stone gate", "ground", "A carnival float with a rectangular front")])
def _(w, H, v, what, base, veh):
    r = sp.sqrt(1 - Q(v, H))
    k = w * r
    assert k.is_rational
    f = lambda x: 4 * H * x * (w - x) / w / w
    return E(f"{what} has the shape of a parabola, as shown. It is ${w}$ metres wide at the {base} and ${H}$ metres high in the middle. {veh} reaches ${v}$ metres above the {base}. Find the greatest width, in metres, that can just pass through.", m(k),
             [(m(k / 2), "halfway", "That is the distance from the middle to one side. The width is twice as much."), (m(w * (1 - Q(v, H))), "linear", "The sides of the opening are curved, so the width does not shrink by equal steps."), (m(Q(w * v, H)), "linear", "The width is not in proportion to the height.")],
             f"With the origin in the middle of the base, $y = {H} - {fr(4 * H, w * w) if Q(4 * H, w * w).q == w * w else rat(Q(4 * H, w * w))}x^2$. Put $y = {v}$: $x^2 = {rat(Q(H - v) * w * w / (4 * H))}$, so $x = \\pm {rat(k / 2)}$. The width is ${rat(k)}$ metres.",
             "Put the origin in the middle of the base and write the equation of the parabola.", [f"Eq(solve({H}-Rational(4*{H},{w * w})*x**2-{v}, x)[1]*2, {S(k)})"],
             fig=plane(x=(0, w), y=(0, H), data=True, xStep=w // 2, yStep=H, xLabel="metres", yLabel="metres", paths=curve(f, (0, w), (0, H + 1))))


@Fp.kind("find-the-mistake", 2, [(-1, 6, -2, "Rosa"), (-2, 8, 1, "Daniel"), (-3, -6, 4, "Mei")])
def _(a, b, c, who):
    h = Q(-b, 2 * a)
    k = c - a * h * h
    return E(f"{who} completes the square for $f(x) = {qd(a, b, c)}$. The first line is $f(x) = {co(a, '(' + qd(1, -Q(b, a), 0) + ')')} {sg(c)}$, and it has a mistake. Find the correct coordinates of the vertex of the graph of $f$.".replace(qd(1, -Q(b, a), 0), qd(1, 2 * h, 0)), P2(h, k),
             [(P2(-h, k), "bracket-sign", f"That is the vertex you get from the wrong first line. The sign of the $x$-term changes when ${a}$ is taken out."), (P2(h, c), "arith", "The square that was added inside the bracket must be balanced outside."), (P2(h, c + a * h * h), "sign", "The number taken out of the bracket is multiplied by a negative number, so it is added.")],
             f"Taking out ${a}$ gives $f(x) = {co(a, '(' + qd(1, -2 * h, 0) + ')')} {sg(c)} = {vf(a, h, k)}$. The vertex is ${pt(h, k)}$.",
             "Multiply out the first line and compare it with $f(x)$.", [f"Eq(expand(({a})*(x-({S(h)}))**2+({S(k)})), ({a})*x**2+({b})*x+({c}))"])


# ---------------------------------------------------------------- G
G_ = Part("G", 2, "The discriminant and quadratic inequalities", "Turn the words about roots into a condition on $b^2 - 4ac$.",
          "Use the discriminant to find constants and solve quadratic inequalities with a sketch.",
          "$\\Delta > 0$: two real roots. $\\Delta = 0$: equal roots. $\\Delta < 0$: no real roots. For an inequality find the roots, sketch the parabola and read the region.")


@G_.kind("figure", 1, [(Q(1, 2), 1, -3), (-1, -2, 4), (Q(1, 2), -1, 2)])
def _(a, h, v):
    up = a > 0
    s, t = (">", "<") if up else ("<", ">")
    r = lambda z, y: f"$k {z} {rat(y)}$"
    return E("The graph of the quadratic function $f$ is shown. Find all values of the constant $k$ for which the graph of $y = f(x) + k$ does not meet the $x$-axis. Give an inequality.", r(s, -v),
             [(r(t, -v), "wrong-region", "With these values the graph crosses the $x$-axis."), (r(s, v), "sign", f"The vertex moves to the height ${rat(v)} + k$. Compare this height with $0$."), (r(GE if up else LE, -v), "strict", "At the end value the graph touches the $x$-axis, so it meets it.")],
             f"The parabola opens {'upwards' if up else 'downwards'} and its vertex is at height ${rat(v)}$. After the shift the height is ${rat(v)} + k$. The graph misses the $x$-axis when ${rat(v)} + k {s} 0$, so $k {s} {rat(-v)}$.",
             "Where is the vertex after the graph is moved by $k$?", [f"solveset({v}+x {s} 0, x, Reals) == {f'Interval.open({-v}, oo)' if up else f'Interval.open(-oo, {-v})'}", f"Eq({S(a)}*(x-({h}))**2+({v}), {S(a)}*(x-({h}))**2+({v}))"][:1],
             fig=gr(curve(lambda x: float(a) * (x - h) ** 2 + v, (-6, 6), (-6, 6), 200), points=[(h, v)]))


@G_.kind("reverse", 2, [(1, -2, 5, "<"), (2, -3, 1, "<"), (-1, 2, 6, ">")])
def _(a, r, s, z):
    b, c = -a * (r + s), a * r * s
    G = lambda u, v: two("b", u, "c", v)
    return E(f"The solution of the inequality ${co(a, 'x^2')} + bx + c {z} 0$ is ${r} < x < {s}$. Find the values of $b$ and $c$.", G(b, c),
             [(G(-b, c), "sign", "The sum of the two end values enters with a minus sign when the brackets are multiplied out." if a > 0 else f"Multiply out ${co(a, fac(r) + fac(s))}$ again. The minus sign in front changes the sign of every term."), (G(b, -c), "sign"), (G(-(r + s), r * s), "a-one"), (G(c, b), "arith", "The two values are the wrong way round.")],
             f"The end values are the roots, so the expression is ${co(a, fac(r) + fac(s))} = {qd(a, b, c)}$. So $b = {b}$ and $c = {c}$.",
             "The end values of the solution are the roots of the quadratic.", [f"Eq(expand(({a})*(x-({r}))*(x-({s}))), ({a})*x**2+({b})*x+({c}))", f"solveset(({a})*x**2+({b})*x+({c}) {z} 0, x, Reals) == Interval.open({r},{s})"])


@G_.kind("find-the-mistake", 2, [(1, -4, 6, "Marco"), (2, -3, 14, "Hana"), (-1, -5, 12, "Oscar")])
def _(p, q, c, who):
    r, s = sorted(sp.solve(sp.Symbol("x") ** 2 + (p + q) * sp.Symbol("x") + p * q - c))
    assert r.is_integer
    r1, r2 = sorted((-p, -q))
    return E(f"To solve $({lin(1, p)})({lin(1, q)}) \\le {c}$, {who} writes ${lin(1, p)} \\le {c}$ and ${lin(1, q)} \\le {c}$. This method is wrong. Solve the inequality correctly.", between(r, s, "x", LE, LE),
             [(between(r1, r2, "x", LE, LE), "arith", f"Those are the zeros of the product. The product is compared with ${c}$, not with $0$."), (outside(r, s, "x", LE, GE), "wrong-region"), (f"$x \\le {c - p}$", "arith", "That comes from the wrong method. Multiply out and bring everything to one side."), (between(r, s), "strict")],
             f"Multiply out and subtract ${c}$: ${qd(1, p + q, p * q - c)} \\le 0$, so ${fac(r)}{fac(s)} \\le 0$. The parabola opens upwards, so it is below or on the $x$-axis between its roots: ${r} \\le x \\le {s}$.",
             "Bring all terms to one side so that the other side is $0$.", [f"solveset((x+({p}))*(x+({q})) <= {c}, x, Reals) == Interval({r},{s})"])


@G_.kind("reverse", 2, [(1, 3, -2, 6), (2, -3, 2, 6), (-1, 8, -8, 4)])
def _(p, q, r, s):
    e = lin(p, q, "k") if p > 0 else f"{q} - k"
    return E(f"The equation $x^2 + kx + ({e}) = 0$ has two distinct real roots. Find all possible values of $k$.", outside(r, s, "k"),
             [(between(r, s, "k"), "wrong-region"), (outside(r, s, "k", LE, GE), "strict", "At the end values the two roots are equal, so they are not distinct."), (f"$k > {s}$", "one-side"), (f"$k < {r}$", "one-side")],
             f"$\\Delta = k^2 - 4({e}) = {qd(1, -4 * p, -4 * q, 'k')} > 0$. This is ${'k' if not r else f'(k {sg(-r)})'}(k {sg(-s)}) > 0$, and the parabola opens upwards, so $k < {r}$ or $k > {s}$.",
             "Write the discriminant in terms of $k$. It must be positive.", [f"solveset(x**2-4*(({p})*x+({q})) > 0, x, Reals) == Union(Interval.open(-oo,{r}), Interval.open({s},oo))"])


@G_.kind("multi-step", 3, [(2, 5, 1), (-1, 10, 1), (4, 3, -6)])
def _(b, c, d):
    r = int(sp.sqrt(4 * (c - d)))
    M = lambda *v: "$" + ",\\ ".join(f"m = {t}" for t in sorted(v)) + "$"
    return E(f"The line $y = mx {sg(d)}$ is a tangent to the curve $y = {qd(1, b, c)}$. Find both possible values of $m$.", M(b - r, b + r),
             [(M(-r, r), "arith", f"The term ${co(b, 'x')}$ of the curve must be joined with $mx$ before the discriminant is found."), (M(-b - r, -b + r), "sign"), (M(b + r), "one-root")],
             f"At the common point $x^2 + ({b} - m)x + {c - d} = 0$. A tangent means equal roots: $({b} - m)^2 - {4 * (c - d)} = 0$, so ${b} - m = \\pm {r}$. This gives $m = {b - r}$ or $m = {b + r}$.",
             "A tangent meets the curve at one point only. What does this say about the discriminant?", [f"solve(({b}-x)**2-4*({c}-({d})), x) == [{b - r}, {b + r}]"])


@G_.kind("reverse", 3, [(4, 1), (6, 9), (-10, 1)])
def _(p, q):
    r = Q(abs(p), 2 * int(sp.sqrt(q)))
    t = f"kx^2 {'-' if p < 0 else '+'} {abs(p)}x + {'k' if q == 1 else f'{q}k'}"
    return E(f"It is given that ${t} > 0$ for all real values of $x$. Find all possible values of the constant $k$.", f"$k > {rat(r)}$",
             [(outside(-r, r, "k"), "halfway", "With a negative $k$ the parabola opens downwards, so the values cannot all be positive."), (between(-r, r, "k"), "wrong-region", "For these values the graph meets the $x$-axis, so the expression is not always positive."), (f"$k {GE} {rat(r)}$", "strict", "At this value the graph touches the $x$-axis, so the expression is $0$ there."), ("$k > 0$", "one-side", "The parabola then opens upwards, but it may still meet the $x$-axis.")],
             f"The graph must open upwards, so $k > 0$, and must not meet the $x$-axis, so ${p * p} - {4 * q}k^2 < 0$. The second condition gives $k < {rat(-r)}$ or $k > {rat(r)}$. Together, $k > {rat(r)}$.",
             "Two conditions are needed: one on the sign of $k$ and one on the discriminant.", [f"solveset({p * p}-{4 * q}*x**2 < 0, x, Reals).intersect(Interval.open(0, oo)) == Interval.open({S(r)}, oo)"])


T3 = {"always": "always true", "sometimes": "sometimes true", "never": "never true"}


@G_.kind("explain", 2, [("If $a$ and $c$ have opposite signs, then $ax^2 + bx + c = 0$ has two distinct real roots.", "always", "Then $ac < 0$, so $-4ac > 0$ and $b^2 - 4ac$ is always positive.", "What sign does $-4ac$ have?", "The sign of $b^2 - 4ac$ decides this. Find it when $ac < 0$."),
                        ("If $b = 0$ and $a \\ne 0$, then $ax^2 + bx + c = 0$ has no real roots.", "sometimes", "For $x^2 + 1 = 0$ there are no real roots, but $x^2 - 1 = 0$ has the roots $-1$ and $1$.", "Try two equations of the form $x^2 + c = 0$.", "Compare $x^2 + 1 = 0$ with $x^2 - 1 = 0$. In both equations $a = 1$."),
                        ("If $a > 0$ and $b^2 < 4ac$, then the graph of $y = ax^2 + bx + c$ has a point below the $x$-axis.", "never", "The parabola opens upwards and does not meet the $x$-axis, so every point is above it.", "Sketch a parabola that fits both conditions.", "The two conditions say that the parabola opens upwards and that it does not meet the $x$-axis.")])
def _(claim, k, why, hint, wr):
    return E(f"The numbers $a$, $b$ and $c$ are real. Is this statement always true, sometimes true or never true? “{claim}”", T3[k],
             [(v, "case", wr) for q, v in T3.items() if q != k] + [("true only when $a = 1$", "case", wr)], why, hint, None)


# ---------------------------------------------------------------- H
H = Part("H", 2, "Rational functions", "Find the two asymptotes first.",
         "Find asymptotes and intercepts of rational functions, build a formula from a graph, and solve rational equations.",
         "For $\\frac{ax + b}{cx + d}$ the vertical asymptote is where the denominator is zero, and the horizontal asymptote is $y = \\frac{a}{c}$.")


@H.kind("direct", 1, [("5 - 2x", "4x + 1", 5, -2, 1, 4), ("7 + 6x", "2x - 3", 7, 6, -3, 2), ("1 - 4x", "5 - 2x", 1, -4, 5, -2)])
def _(nu, de, p, q, s, r):
    return E(f"The function $f$ is defined by $f(x) = {fr(nu, de)}$, $x \\ne {rat(Q(-s, r))}$. There is exactly one real number that $f(x)$ can never equal. Find this number.", m(Q(q, r)),
             [(m(Q(p, r)), "arith", "Compare the coefficients of $x$. In the numerator the constant is written first."), (m(Q(p, s)), "halfway", "That is $f(0)$, the $y$-intercept."), (m(Q(-s, r)), "domain-for-range", "That is the value that $x$ cannot take.")],
             f"The number is given by the horizontal asymptote: the coefficients of $x$ are ${q}$ and ${r}$, so $y = {rat(Q(q, r))}$. If $f(x)$ were equal to it, the terms in $x$ would cancel and leave a false statement.",
             "Which horizontal line does the graph approach but never meet?", [f"Eq(limit((({p})+({q})*x)/(({r})*x+({s})), x, oo), {S(Q(q, r))})", f"solve(({p})+({q})*x-({S(Q(q, r))})*(({r})*x+({s})), x) == []"])


@H.kind("figure", 2, [(2, 1, 3), (-1, -2, 4), (3, 2, -2)])
def _(a, p, r):
    b = r - a * p
    y0 = Q(b, -p)
    f = lambda x: None if abs(x - p) < 1e-9 else a + r / (x - p)
    G = lambda a_, b_, p_: f"$f(x) = {fr(lin(a_, b_), lin(1, -p_))}$"
    eps = 1e-3
    return E("The graph of $f(x) = \\frac{ax + b}{x + c}$ and its asymptotes are shown. The marked point is on the graph. Find $f(x)$ with the values of $a$, $b$ and $c$.", G(a, b, p),
             [(G(a, y0 * p, -p), "bracket-sign", f"The denominator must be zero at $x = {p}$."), (G(p, y0 * -a, a), "not-swapped", "The two asymptotes are the wrong way round."), (G(a, y0, p), "arith", "The number $b$ is not the $y$-intercept. Put $x = 0$ into the whole fraction."), (G(a, -b, p), "sign")],
             f"The vertical asymptote $x = {p}$ gives $c = {-p}$, and the horizontal asymptote $y = {a}$ gives $a = {a}$. At $x = 0$: $\\frac{{b}}{{{-p}}} = {rat(y0)}$, so $b = {b}$.",
             "The asymptotes give $a$ and $c$. The marked point gives $b$.", [f"Eq((({a})*x+({b}))/(x-({p})).subs(x, 0) - (({a})*x)/(-({p})), {S(y0)})", f"Eq(limit((({a})*x+({b}))/(x-({p})), x, oo), {a})"],
             fig=gr(curve(f, (-6, p - eps), (-6, 6), 400), curve(f, (p + eps, 6), (-6, 6), 400), lines=[(0, a, None, True)], verticals=[dict(x=p, dashed=True)], points=[(0, float(y0))]))


@H.kind("modelling", 2, [("A club hires a hall", "guest", 240, 8, 11), ("A school hires a ferry for a trip", "student", 450, 12, 17), ("A group hires a studio for a course", "member", 360, 5, 14)])
def _(what, who, F_, v, T):
    k = Q(F_, T - v)
    assert k.q == 1
    return E(f"{what}. The total cost is ${F_}$ dollars plus ${v}$ dollars for each {who}. For $n$ {who}s the mean cost per {who} is $A(n) = {fr(f'{F_} + {v}n', 'n')}$ dollars. Find the least number of {who}s for which the mean cost is less than ${T}$ dollars.", m(k + 1),
             [(m(k), "strict", f"With ${k}$ {who}s the mean cost is exactly ${T}$ dollars, not less."), (m(math.floor(Q(F_, T)) + 1), "arith", f"The ${v}$ dollars for each {who} was left out."), (m(v), "halfway", f"That is the value the mean cost approaches when $n$ is very large."), (m(math.floor(Q(F_, T + v)) + 1), "sign")],
             f"$\\frac{{{F_}}}{{n}} + {v} < {T}$ gives $\\frac{{{F_}}}{{n}} < {T - v}$, so $n > {k}$. The least whole number is ${k + 1}$.",
             f"Write $A(n)$ as $\\frac{{{F_}}}{{n}} + {v}$.", [f"Rational({F_}+{v}*{k + 1}, {k + 1}) < {T}", f"Rational({F_}+{v}*{k}, {k}) >= {T}"])


@H.kind("multi-step", 2, [(3, -5), (2, -7), (-4, 6)])
def _(p, s):
    b, c = -(p + s), -p * s
    d = lin(1, -p)
    return E(f"Find all solutions of the equation ${fr(qd(1, b, 0), d)} = {fr(c, d)}$.", X(s),
             [(X(p, s), "extra-root", f"At $x = {p}$ the denominator is zero, so this value is not allowed."), (X(p), "extra-root", f"At $x = {p}$ the denominator is zero."), (X(-s), "sign"), ("no solutions", "arith", "One of the two values makes the denominator zero, but the other one works.")],
             f"The denominators are equal, so ${qd(1, b, -c)} = 0$. This is ${fac(p)}{fac(s)} = 0$, so $x = {p}$ or $x = {s}$. At $x = {p}$ the denominator is zero, so only $x = {s}$ is a solution.",
             "Solve the equation of the numerators, then check each value in the denominator.", [f"solve(x**2+({b})*x-({c}), x) == [{min(p, s)}, {max(p, s)}]", f"Eq({p}-({p}), 0)", f"Eq(Rational({s * s + b * s}, {s - p}), Rational({c}, {s - p}))"])


@H.kind("reverse", 3, [(3, 4, 5, 7), (-1, 2, 3, -1), (2, -3, 6, 1)])
def _(p, a, u, y):
    b = (y - a) * (u - p)
    w = 2 * p - u
    k = 2 * a - y
    return E(f"The graph of $f(x) = a + {fr('b', lin(1, -p))}$ has the horizontal asymptote $y = {a}$ and passes through the point ${pt(u, y)}$. Find $f({w})$.", m(k),
             [(m(y), "arith", "This graph has no mirror line at the vertical asymptote. On the other side the fraction has the opposite sign."), (m(a - y), "halfway", f"That is only the fraction. The number $a$ must be added."), (m(b), "halfway", "That is the value of $b$."), (m(-y), "sign", "The sign changes for the fraction only, not for the whole value.")],
             f"$a = {a}$. At ${pt(u, y)}$ the fraction is ${y} {sg(-a)} = {y - a}$. The value $x = {w}$ is just as far from ${p}$ on the other side, so the fraction is ${a - y}$ there. Then $f({w}) = {a} {sg(a - y)} = {k}$.",
             f"How far are ${u}$ and ${w}$ from the vertical asymptote $x = {p}$?", [f"Eq({a}+Rational(({y}-({a}))*({u}-({p})), {w}-({p})), {k})"])


@H.kind("reverse", 3, [(4, 1), (3, 3), (8, 2)])
def _(c, g):
    r = int(sp.sqrt(4 * c * g))
    return E(f"The line $y = k - {co(g, 'x')}$ does not meet the curve $y = {fr(c, 'x')}$. Find all possible values of $k$ as a double inequality.", between(-r, r, "k"),
             [(f"$k < {r}$", "one-side", "A negative $k$ can also give a line that meets the other branch of the curve."), (between(-r, r, "k", LE, LE), "strict", "At the end values the line touches the curve."), (outside(-r, r, "k"), "wrong-region", "With these values the line crosses the curve twice."), (between(0, r, "k"), "one-side", "Negative values of $k$ are possible too.")],
             f"$k - {co(g, 'x')} = {fr(c, 'x')}$ gives ${co(g, 'x^2')} - kx + {c} = 0$. There must be no real roots: $k^2 - {4 * c * g} < 0$, so $-{r} < k < {r}$.",
             "Make a quadratic equation in $x$ and look at its discriminant.", [f"solveset(x**2-4*{g}*{c} < 0, x, Reals) == Interval.open(-{r},{r})"])


# ---------------------------------------------------------------- I
I = Part("I", 2, "Exponential and logarithmic graphs", "Start with the asymptote and one point.",
         "Use graphs, asymptotes and inverses of exponential and logarithmic functions.",
         "$y = a^x$ has the asymptote $y = 0$ and passes through $(0,\\ 1)$. $y = \\log_a x$ has the asymptote $x = 0$ and passes through $(1,\\ 0)$. They are inverses.")


@I.kind("figure", 1, [(2, 3, -2), (2, -2, 5), (3, 2, -5)])
def _(b, a, c):
    f = lambda x: a * b**x + c
    G = lambda u, v: two("a", u, "c", v)
    return E(f"The graph of $y = a \\cdot {b}^x + c$ and its asymptote are shown. The marked point is on the graph. Find the values of $a$ and $c$.", G(a, c),
             [(G(a + c, c), "arith", f"The $y$-intercept is $a + c$, not $a$, because ${b}^0 = 1$."), (G(a, a + c), "arith", "The number $c$ is the height of the asymptote."), (G(c, a), "arith", "The two values are the wrong way round."), (G(a, -c), "sign")],
             f"The asymptote is $y = {c}$, so $c = {c}$. At $x = 0$ the power is $1$, so $a {sg(c)} = {a + c}$ and $a = {a}$.",
             "What does the power become at $x = 0$? What happens to it far to the left?", [f"Eq({a}*{b}**0+({c}), {a + c})", f"Eq(limit(({a})*{b}**x+({c}), x, -oo), {c})"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 300), lines=[(0, c, None, True)], points=[(0, a + c)]))


@I.kind("reverse", 1, [(2, 3, 5), (3, 2, 4), (5, 2, 3)])
def _(a, e, t):
    return E(f"The graph of $y = \\log_a x$ passes through the point ${pt(a**e, e)}$. The graph of $y = a^x$ passes through the point $({t},\\ k)$. Find the value of $k$.", m(a**t),
             [(m(a * t), "arith", f"The number $a$ is raised to the power ${t}$, not multiplied by it."), (m(a), "halfway", "That is the value of $a$."), (m(t**a), "order", f"The base is $a$ and the exponent is ${t}$.")],
             f"$\\log_a {a**e} = {e}$ means $a^{e} = {a**e}$, so $a = {a}$. Then $k = {a}^{t} = {a**t}$.",
             "Write the logarithm as a power to find $a$.", [f"Eq(Rational({a**e})**Rational(1,{e}), {a})", f"Eq((Rational({a**e})**Rational(1,{e}))**{t}, {a**t})"])


def epow(q):
    return "\\mathrm{e}" if q == 1 else f"\\mathrm{{e}}^{{{q}}}"


@I.kind("direct", 2, [(3, 2), (-1, -3), (4, 1)])
def _(p, q):
    f = lambda u, v: "$x = " + (f"{u} + {epow(v)}" if u > 0 else f"{epow(v)} - {-u}") + "$"
    return E(f"The graph of $y = \\ln({lin(1, -p)}) {sg(q)}$ crosses the $x$-axis at one point. Find the exact $x$-coordinate of this point.", f(p, -q),
             [(f(p, q), "sign", "The constant moves to the other side with the opposite sign."), (f(-p, -q), "bracket-sign"), (X(p - q), "arith", "The logarithm cannot be left out. Undo it with a power of $\\mathrm{e}$."), (X(p), "halfway", "That is the vertical asymptote.")],
             f"$\\ln({lin(1, -p)}) = {-q}$, so ${lin(1, -p)} = {epow(-q)}$. This gives {f(p, -q)}.",
             "Put $y = 0$ and undo the logarithm with a power of $\\mathrm{e}$.", [f"Eq(log(({p}+exp({-q}))-({p}))+({q}), 0)"])


@I.kind("direct", 2, [(1, 2, -3), (1, 3, 4), (5, 4, 2)])
def _(A_, a, c):
    def g(k, c_, d=A_):
        t = lin(1, -c_)
        return f"$f^{{-1}}(x) = {k} \\ln\\left({fr(t, d) if d != 1 else t}\\right)$".replace("\\left(", "(" if d == 1 else "\\left(").replace("\\right)", ")" if d == 1 else "\\right)")
    ax = f"\\mathrm{{e}}^{{{a}x}}"
    return E(f"The function $f$ is defined by $f(x) = {co(A_, ax)} {sg(c)}$. Find $f^{{-1}}(x)$.", g(fr(1, a), c),
             [(g(fr(1, a), -c), "sign", "The constant moves to the other side with the opposite sign."), (g(a, c), "arith", f"At the end divide by ${a}$. Do not multiply."), (g("", c, A_ * a).replace("=  ", "= "), "arith", f"The ${a}$ is in the exponent, so it divides the logarithm, not the number inside it.")],
             f"$x = {co(A_, f'{chr(92)}mathrm{{e}}^{{{a}y}}')} {sg(c)}$ gives $\\mathrm{{e}}^{{{a}y}} = {fr(lin(1, -c), A_) if A_ != 1 else lin(1, -c)}$. Take logarithms: ${a}y = \\ln{'(' + lin(1, -c) + ')' if A_ == 1 else chr(92) + 'left(' + fr(lin(1, -c), A_) + chr(92) + 'right)'}$. Divide by ${a}$.",
             "Swap $x$ and $y$, then get the power of $\\mathrm{e}$ alone.", [f"Eq(simplify({A_}*exp({a}*log((x-({c}))/{A_})/{a})+({c})), x)"])


@I.kind("figure", 2, [(2, 3, 1), (2, -1, -2), (3, 2, -1)])
def _(b, p, q):
    f = lambda x: None if x + p <= 0 else math.log(x + p) / math.log(b) + q
    G = lambda u, v: two("p", u, "q", v)
    return E(f"The graph of $y = \\log_{b}(x + p) + q$ and its asymptote are shown. The marked point is on the graph. Find the values of $p$ and $q$.", G(p, q),
             [(G(-p, q), "bracket-sign", "The bracket $x + p$ is zero at the asymptote."), (G(p, q + 1), "arith", f"At the marked point the logarithm is $\\log_{b} {b} = 1$, not $0$."), (G(q, p), "arith", "The two values are the wrong way round."), (G(p, -q), "sign")],
             f"The asymptote is $x = {-p}$, so $p = {p}$. At the marked point ${pt(b - p, q + 1)}$ the logarithm is $\\log_{b} {b} = 1$, so $1 + q = {q + 1}$ and $q = {q}$.",
             "The logarithm needs $x + p > 0$. For which $x$ is $x + p$ equal to zero?", [f"Eq(log({b - p}+({p}), {b})+({q}), {q + 1})", f"Eq({-p}+({p}), 0)"],
             fig=gr(curve(f, (-p + 1e-4, 6), (-6, 6), 600), verticals=[dict(x=-p, dashed=True)], points=[(b - p, q + 1)]))


@I.kind("modelling", 3, [("A metal plate", 22, 60, 2, 10), ("A slice of pizza", 20, 75, 3, 8), ("A bottle in a fridge", 4, 24, 5, 40)])
def _(what, r, d, q, t):
    T = r + Q(d, q)
    L = lambda a, b=t: f"$k = {fr(f'{chr(92)}ln {a}', b)}$"
    Q1 = Q(r + d, 1) / T
    T = T if T.q > 1 else int(T)
    return E(f"{what} cools so that its temperature after $t$ minutes is $T(t) = {r} + {d}\\mathrm{{e}}^{{-kt}}$ degrees Celsius. After ${t}$ minutes its temperature is ${dec(T)}$ degrees Celsius. Find the exact value of $k$.", L(q),
             [(f"$k = \\frac{{1}}{{{t}}}\\ln{chr(92)}left({rat(Q1)}{chr(92)}right)$", "arith", f"The number ${r}$ must be subtracted before you take logarithms."), (f"$k = \\ln {q}$", "halfway", f"That is ${t}k$. Divide by ${t}$."), (f"$k = -{fr(f'{chr(92)}ln {q}', t)}$", "sign", "The temperature falls, so $k$ is positive here."), (f"$k = {t}\\ln {q}$", "arith", f"At the end divide by ${t}$. Do not multiply.")],
             f"${d}\\mathrm{{e}}^{{-{t}k}} = {rat(T - r)}$, so $\\mathrm{{e}}^{{-{t}k}} = {rat(Q(1, q))}$ and $-{t}k = -\\ln {q}$. This gives $k = \\frac{{\\ln {q}}}{{{t}}}$.",
             f"Subtract ${r}$ first. Then divide by ${d}$.", [f"Eq(simplify({r}+{d}*exp(-{t}*log({q})/{t})), {S(T)})"])


# ---------------------------------------------------------------- J
J = Part("J", 2, "Solving equations", "Look at the structure before you choose a method.",
         "Solve equations with a substitution, with exact logarithms, or with graphs on a calculator.",
         "If one expression appears both alone and squared, call it $u$. Solve for $u$, reject impossible values, and return to $x$.")


@J.kind("multi-step", 2, [(3, 4), (2, 5), (5, 1)])
def _(r, n):
    b, c = n - r * r, -n * r * r
    q = f"x^4 {'-' if b < 0 else '+'} {co(abs(b), 'x^2')} - {-c}"
    rn = sp.sqrt(n)
    return E(f"Find all real solutions of the equation ${q} = 0$.", X(-r, r),
             [(X(-n, r * r), "u-for-x", "Those are the values of $x^2$. The question asks for $x$."), (f"$x = \\pm {r},\\ x = \\pm {sp.latex(rn)}$", "extra-root", f"$x^2 = -{n}$ has no real solutions."), (X(r), "one-root")],
             f"Let $u = x^2$: ${qd(1, b, c, 'u')} = (u - {r * r})(u + {n}) = 0$. So $x^2 = {r * r}$ or $x^2 = -{n}$. The second is impossible, and the first gives $x = \\pm {r}$.",
             "Let $u = x^2$. Can $u$ be negative?", [f"solveset(x**4+({b})*x**2+({c}), x, Reals) == FiniteSet({-r},{r})"])


@J.kind("multi-step", 2, [(3, 2), (5, 2), (6, 4)])
def _(p, q):
    return E(f"Solve the equation $x - {co(p - q, chr(92) + 'sqrt{x}')} - {p * q} = 0$.", X(p * p),
             [(X(p), "u-for-x", "That is the value of $\\sqrt{x}$."), (X(q * q, p * p), "extra-root", f"At $x = {q * q}$ the root $\\sqrt{{x}}$ is ${q}$, not $-{q}$. This value does not fit."), (X(-q, p), "u-for-x", "Those are the two values of $u = \\sqrt{x}$. The question asks for $x$.")],
             f"Let $u = \\sqrt{{x}}$: ${qd(1, q - p, -p * q, 'u')} = (u - {p})(u + {q}) = 0$. A square root is never negative, so $\\sqrt{{x}} = {p}$ and $x = {p * p}$.",
             "Let $u = \\sqrt{x}$, so that $x = u^2$.", [f"solve(x-{p - q}*sqrt(x)-{p * q}, x) == [{p * p}]"])


@J.kind("multi-step", 3, [(3, 2), (7, 2), (5, 4)])
def _(p, q):
    e = "\\mathrm{e}"
    d = p - q
    return E(f"Find the exact solution of the equation ${e}^x - {p * q}{e}^{{-x}} = {d}$.", f"$x = \\ln {p}$",
             [(X(p), "u-for-x", f"That is the value of ${e}^x$."), (f"$x = \\ln {p},\\ x = \\ln {q}$", "extra-root", f"The other value is ${e}^x = -{q}$, and a power of ${e}$ is never negative."), (f"$x = \\ln {q}$", "sign"), (f"$x = \\ln {p * q}$", "arith", f"Multiply every term by ${e}^x$ first.")],
             f"Multiply by ${e}^x$ and let $u = {e}^x$: ${qd(1, -d, -p * q, 'u')} = (u - {p})(u + {q}) = 0$. Since ${e}^x > 0$, ${e}^x = {p}$ and $x = \\ln {p}$.",
             f"Multiply the whole equation by ${e}^x$.", [f"Eq(simplify(exp(log({p}))-{p * q}*exp(-log({p}))), {d})", f"solve(x**2-{d}*x-{p * q}, x) == [{-q}, {p}]"])


@J.kind("figure", 2, [((1, -2, 0), (-3, -1)), ((1, 0, -4), (2, -5)), ((-1, 0, 4), (-1, -3))])
def _(g, e):
    s, b, c = g
    B_, C_ = e
    m_, k = b - s * B_, c - s * C_
    L = lambda u, v: f"$y = {lin(u, v)}$"
    f = lambda x: s * x * x + b * x + c
    return E(f"The graph of $y = {qd(s, b, c)}$ is shown. One straight line is added to the diagram. The $x$-coordinates of its points of intersection with the curve are the solutions of ${qd(1, B_, C_)} = 0$. Find the equation of this line.", L(m_, k),
             [(L(-m_, -k), "sign", "The terms were subtracted the wrong way round."), (L(B_, C_), "arith", f"The curve is $y = {qd(s, b, c)}$, not $y = x^2$, and the terms must move to the other side."), (L(-B_, -C_), "arith", f"That line works with the curve $y = x^2$. The curve here is $y = {qd(s, b, c)}$.")],
             f"The equation can be written as $x^2 = {lin(-B_, -C_)}$. Then ${qd(s, b, c)} = {lin(m_, k)}$, so the line is $y = {lin(m_, k)}$.",
             f"Change ${qd(1, B_, C_)} = 0$ so that one side is ${qd(s, b, c)}$.", [f"Eq(expand(({s})*(x**2+({B_})*x+({C_}))), expand(({s})*x**2+({b})*x+({c})-(({m_})*x+({k}))))"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 200)))


@J.kind("direct", 2, [("\\mathrm{e}^x", "exp(x)", "5 - x^2", "5-x**2", -2), ("2^x", "2**x", "6 - x^2", "6-x**2", -2), ("\\mathrm{e}^x", "exp(x)", "x + 3", "x+3", -3)])
def _(l, le, r, re_, a):
    x = sp.Symbol("x")
    F = sp.sympify(f"{le}-({re_})")
    n_, p_ = sp.nsolve(F, a), sp.nsolve(F, 1.6)
    assert n_ < 0 < p_
    k = sf(n_)
    y = sf(sp.sympify(le).subs(x, n_))
    d = Q(1, 200)
    return E(f"The equation ${l} = {r}$ has two solutions. Use a graphic display calculator to find the negative solution, correct to $3$ significant figures.", f"${k}$",
             [(f"${sf(p_)}$", "wrong-region", "That is the positive solution."), (f"${y}$", "domain-for-range", "That is the $y$-coordinate of the point of intersection. The solution is its $x$-coordinate."), (f"${k[1:]}$", "sign", "The minus sign is missing.")],
             f"Draw $y = {l}$ and $y = {r}$ and find the points of intersection. The left one has $x \\approx {k}$. The methods of this course give no exact answer here, because $x$ is both in the exponent and outside it.",
             "Draw both sides as graphs and look to the left of the $y$-axis.", [f"(({le})-({re_})).subs(x, {S(Q(k) - d)})*(({le})-({re_})).subs(x, {S(Q(k) + d)}) < 0"])


@J.kind("modelling", 3, [("Two towns are studied", "Town A has", "people", 2000, 8, "Town B has", 3500, 3, "years", "year"), ("Two apps are compared", "App A has", "users", 1200, 15, "App B has", 3000, 6, "months", "month"), ("Two colonies of bacteria are observed", "Colony A has", "cells", 500, 30, "Colony B has", 4000, 5, "hours", "hour")])
def _(intro, a1, what, a, p, b1, b, q, unit, one):
    u, v = Q(100 + p, 100), Q(100 + q, 100)
    t = math.log(b / a) / math.log(float(u / v))
    k = sf(t)
    ds = lambda z: f"{float(z):.2f}"
    return E(f"{intro}. At first {a1} ${a}$ {what} and the number grows by ${p}\\%$ each {one}. At the same time {b1} ${b}$ {what} and the number grows by ${q}\\%$ each {one}. After how many {unit} are the two numbers equal? Give your answer correct to $3$ significant figures.", f"${k}$",
             [(f"${sf(math.log(b / a) / math.log(float(u)))}$", "arith", "The larger number grows too. Use a model for each of them."), (f"${sf(math.log(b / a) / math.log(1 + (p - q) / 100))}$", "arith", "The growth factors are divided, not the percentages subtracted."), (f"${sf((b - a) / (Q(a * p, 100) - Q(b * q, 100)))}$" if a * p != b * q and a * p > b * q else f"${sf(Q(b, a))}$", "linear", "The growth is not by equal amounts each time." if a * p > b * q else "That only compares the two numbers at the start.")],
             f"Solve ${a}({ds(u)})^t = {b}({ds(v)})^t$. Dividing gives $\\left(\\frac{{{ds(u)}}}{{{ds(v)}}}\\right)^t = {rat(Q(b, a))}$, so $t = \\frac{{\\ln {chr(92) + 'left(' + rat(Q(b, a)) + chr(92) + 'right)' if Q(b, a).q > 1 else rat(Q(b, a))}}}{{\\ln({ds(u)}) - \\ln({ds(v)})}} \\approx {k}$. On a calculator this is where the two graphs meet.",
             "Write one exponential model for each and make them equal.", [near(f"log(Rational({b},{a}))/log({S(u / v)})", k)])


# ---------------------------------------------------------------- K
K = Part("K", 2, "Transformations of graphs", "Changes outside $f$ act on $y$. Changes inside $f$ act on $x$, the opposite way.",
         "Move, stretch and reflect graphs, follow a point, and find the transformation between two graphs.",
         "$y = p\\,f(q(x - a)) + b$: divide $x$-coordinates by $q$ and add $a$, multiply $y$-coordinates by $p$ and add $b$.")


@K.kind("figure", 1, [(2, ((-6, 0), (-4, 5), (2, -2), (4, 0))), (Q(1, 2), ((-3, 0), (-2, 3), (1, -4), (3, 0))), (3, ((-6, 0), (-3, 5), (3, -3), (6, 0)))])
def _(k, ps):
    qs = [(float(Q(x) / k), y) for x, y in ps]
    v = qs[1]
    assert Q(v[0]).q == 1
    return E("The diagram shows the graphs of $y = f(x)$ and $y = g(x)$. Corresponding highest points are marked with the letters f and g. It is given that $g(x) = f(kx)$. Find the value of $k$.", m(k),
             [(m(1 / Q(k)), "inside-out", "That is the scale factor of the horizontal stretch. It is $\\frac{1}{k}$, not $k$."), (m(-k), "sign", "The graph is not reflected in the $y$-axis."), (m(Q(k) ** 2), "arith", "The factor was used twice.")],
             f"The highest point has $x = {ps[1][0]}$ on the graph of $f$ and $x = {rat(Q(v[0]))}$ on the graph of $g$. At this point $kx$ must equal ${ps[1][0]}$, so $k = {rat(k)}$.",
             "Compare the $x$-coordinates of two corresponding points. The heights are the same.", [f"Eq(Rational({ps[1][0]})/({S(Q(v[0]))}), {S(k)})", f"Eq(({S(k)})*({S(Q(qs[2][0]))}), {ps[2][0]})"],
             fig=plane(paths=[ps, qs], points=[(*ps[1], "f"), (*v, "g")]))


@K.kind("direct", 2, [(6, 4, 3, 2, -1), (-8, 5, -2, Q(1, 2), 3), (9, -2, Q(1, 2), 3, 4)])
def _(u, v, p, q, r):
    X_, Y_ = Q(u) / q, Q(p) * v + r
    return E(f"The point ${pt(u, v)}$ is on the graph of $y = f(x)$. Find the coordinates of the corresponding point on the graph of $y = {co(p, f'f({co(q, chr(120))})' if Q(q).q == 1 else f'f{chr(92)}left({co(q, chr(120))}{chr(92)}right)')} {sg(r)}$.", P2(X_, Y_),
             [(P2(Q(u) * q, Y_), "inside-out", f"The $x$-coordinate must be divided by ${rat(q)}$, not multiplied."), (P2(X_, Q(p) * (v + r)), "order", f"Multiply $y$ by ${rat(p)}$ first. Then add ${rat(r)}$."), (P2(u, Y_), "arith", "The change inside the bracket was left out."), (P2(X_, v), "arith", "The changes outside the bracket were left out.")],
             f"The input of $f$ must still be ${u}$: ${co(q, 'x')} = {u}$, so $x = {rat(X_)}$. The output ${v}$ becomes ${rat(p)} \\cdot {par(v)} {sg(r)} = {rat(Y_)}$.",
             f"For which $x$ is the expression inside $f$ equal to ${u}$?", [f"Eq({S(q)}*({S(X_)}), {u})", f"Eq({S(p)}*({v})+({r}), {S(Y_)})"])


@K.kind("multi-step", 2, [("x^2", "x**2", 3, -2, "x"), ("\\sqrt{x}", "sqrt(x)", 2, 1, "y"), ("\\frac{1}{x}", "1/x", -4, 5, "x")])
def _(t, e, a, b, ax):
    x = sp.Symbol("x")
    f = sp.sympify(e)
    if ax == "x":
        key = {"x^2": vf(-1, a, -b), "\\frac{1}{x}": f"-{fr(1, xh(a))} {sg(-b)}"}[t]
        w1 = {"x^2": vf(-1, a, b), "\\frac{1}{x}": f"-{fr(1, xh(a))} {sg(b)}"}[t]
        w2 = {"x^2": vf(-1, -a, -b), "\\frac{1}{x}": f"-{fr(1, xh(-a))} {sg(-b)}"}[t]
        w3 = {"x^2": vf(1, -a, b), "\\frac{1}{x}": f"{fr(1, xh(-a))} {sg(b)}"}[t]
        ws = [(w1, "order", "The translation was done after the reflection. The reflection comes last, so it changes the sign of everything."), (w2, "inside-out", f"A translation of ${a}$ in the $x$-direction replaces $x$ by ${xh(a)}$."), (w3, "wrong-region", "The reflection was made in the $y$-axis.")]
        if t == "\\frac{1}{x}":
            ws[2] = (f"{fr(1, xh(a))} {sg(b)}", "halfway", "The reflection was left out.")
            chk = f"simplify(-((1/x).subs(x, x-({a}))+({b})) - (-1/(x-({a}))+({-b}))) == 0"
        else:
            chk = f"expand(-((x-({a}))**2+({b})) - (-(x-({a}))**2+({-b}))) == 0"
        mid = {"x^2": vf(1, a, b), "\\frac{1}{x}": f"{fr(1, xh(a))} {sg(b)}"}[t]
        step = "The reflection changes the sign of every $y$-value"
        nm = "$x$-axis"
    else:
        key = f"\\sqrt{{-x - {a}}} {sg(b)}"
        ws = [(f"\\sqrt{{-x + {a}}} {sg(b)}", "order", "The translation was done after the reflection. In the correct order, $x$ alone changes its sign at the end."), (f"-\\sqrt{{x - {a}}} {sg(-b)}", "wrong-region", "The reflection was made in the $x$-axis."), (f"\\sqrt{{x - {a}}} {sg(b)}", "halfway", "The reflection was left out.")]
        chk = f"Eq((sqrt(x-{a})+{b}).subs(x, -x).subs(x, -11), sqrt(11-{a})+{b})"
        mid = f"\\sqrt{{x - {a}}} {sg(b)}"
        step = "The reflection replaces $x$ by $-x$"
        nm = "$y$-axis"
    return E(f"The graph of $y = {t}$ is translated by the vector $\\begin{{pmatrix}} {a} \\\\ {b} \\end{{pmatrix}}$ and is then reflected in the {nm}. Find the equation of the new graph.", f"$y = {key}$",
             [(f"$y = {w}$", *r) for w, *r in ws],
             f"After the translation: $y = {mid}$. {step}, so the new graph is $y = {key}$.",
             "Write the equation after the translation first. Then reflect that new graph.", [chk])


@K.kind("reverse", 2, [(2, -6), (3, 12), (Q(1, 2), -5)])
def _(q, b):
    c = -Q(b) / q
    return E(f"The graph of $y = f(x)$ is stretched horizontally with scale factor ${rat(1 / Q(q))}$ and is then translated by the vector $\\begin{{pmatrix}} c \\\\ 0 \\end{{pmatrix}}$. The result is the graph of $y = f\\left({lin(q, b)}\\right)$. Find the value of $c$.", m(c),
             [(m(-b), "arith", f"Take the factor ${rat(q)}$ out of the whole bracket first."), (m(-c), "inside-out"), (m(-Q(b) * q), "arith", f"The constant is divided by ${rat(q)}$ when this factor is taken out."), (m(b), "inside-out", "Take the factor out first, and look again at the direction.")],
             f"${lin(q, b)} = {rat(q)}({lin(1, Q(b) / q)})$. The stretch gives $y = f({co(q, 'x')})$, and then $x$ is replaced by ${lin(1, -c)}$. So $c = {rat(c)}$.",
             f"Factorise ${lin(q, b)}$.", [f"Eq(expand({S(q)}*(x-({S(c)}))), {S(q)}*x+({b}))"])


@K.kind("figure", 2, [(2, 3, 6, 5), (-3, 1, -4, 7), (-1, -4, -8, 18)])
def _(h, k, b, c):
    H_, K_ = Q(-b, 2), c - Q(b * b, 4)
    p, q = H_ - h, K_ - k
    G = lambda u, v: two("p", u, "q", v)
    return E(f"The graph of $y = f(x)$ is shown. The translation by the vector $\\begin{{pmatrix}} p \\\\ q \\end{{pmatrix}}$ moves it to the graph of $y = {qd(1, b, c)}$. Find the values of $p$ and $q$.", G(p, q),
             [(G(-p, -q), "order", "That translation goes back from the new graph to the graph of $f$."), (G(-H_ - h, q), "bracket-sign"), (G(p, c - k), "arith", "The constant term is the $y$-intercept, not the height of the vertex.")],
             f"The vertex moves from ${pt(h, k)}$ to the vertex of $y = {vf(1, H_, K_)}$, which is ${pt(H_, K_)}$. So $p = {rat(H_)} {sg(-h)} = {rat(p)}$ and $q = {rat(K_)} {sg(-k)} = {rat(q)}$.",
             "Compare the two vertices.", [f"Eq(expand((x-({h})-({p}))**2+({k})+({q})), x**2+({b})*x+({c}))"],
             fig=gr(curve(lambda x: (x - h) ** 2 + k, (-6, 6), (-6, 6), 240), points=[(h, k)]))


@K.kind("conceptual", 3, [("\\ln x", "\\ln(4x)", "\\ln 4", "log(4*x)-log(x)", "log(4)", "4", "-\\ln 4", "\\frac{1}{4}", "\\ln(4x) = \\ln 4 + \\ln x"), ("\\ln x", "\\ln\\left(\\frac{x}{3}\\right)", "-\\ln 3", "log(x/3)-log(x)", "-log(3)", "\\frac{1}{3}", "\\ln 3", "-3", "\\ln\\left(\\frac{x}{3}\\right) = \\ln x - \\ln 3"), ("\\log_2 x", "\\log_2(8x)", "3", "log(8*x,2)-log(x,2)", "3", "8", "-3", "\\frac{1}{8}", "\\log_2(8x) = \\log_2 8 + \\log_2 x")])
def _(f, g, k, e, ke, w1, w2, w3, st):
    return E(f"The graph of $y = {f}$ can be moved to the graph of $y = {g}$ by a vertical translation of $c$ units, where $c > 0$ means upwards. Find the exact value of $c$.", f"$c = {k}$",
             [(f"$c = {w1}$", "arith", "The number multiplies $x$. It must first be written as a separate logarithm."), (f"$c = {w2}$", "sign"), (f"$c = {w3}$", "arith", "The logarithm of the number is needed, not the number itself.")],
             f"By the laws of logarithms, ${st}$. So every point moves by the same amount, $c = {k}$.",
             "Use a law of logarithms to separate the number from $x$.", [f"Eq(simplify(({e}).subs(x, 7) - ({ke})), 0)"])


@K.kind("conceptual", 3, [("x^2", Q(1, 3), 9, "(3x)^2 = 9x^2", "x**2"), ("\\sqrt{x}", 4, Q(1, 2), "\\sqrt{\\frac{x}{4}} = \\frac{1}{2}\\sqrt{x}", "sqrt(x)"), ("\\frac{1}{x}", 5, 5, "\\frac{1}{x/5} = \\frac{5}{x}", "1/x")])
def _(t, s, k, st, e):
    st = st.replace("\\frac{1}{x/5}", "1 \\div \\frac{x}{5}")
    return E(f"A horizontal stretch of the graph of $y = {t}$ with scale factor ${rat(s)}$ gives the same graph as a vertical stretch. Find the scale factor of the vertical stretch.", m(k),
             [(m(s), "arith", "The two scale factors are not the same number here. Write the equation of the stretched graph."), (m(1 / Q(s)), "arith", "The factor is changed by the function too. Simplify the equation of the stretched graph."), (m(1 / Q(k)), "inside-out"), (m(Q(s) ** 2), "arith", "Write the equation of the stretched graph and simplify it."), (m(-Q(k)), "sign", "The graph is not reflected.")],
             f"The horizontal stretch replaces $x$ by ${'3x' if s == Q(1, 3) else fr('x', s)}$. Then ${st}$, which is the vertical stretch with scale factor ${rat(k)}$.",
             "Write the equation after the horizontal stretch and simplify it.", [f"Eq((({e}).subs(x, 9/({S(s)})))/(({e}).subs(x, 9)), {S(k)})"])


# ---------------------------------------------------------------- L
L = Part("L", 3, "Exam-style problems", "Each problem joins two or more ideas of this unit.",
         "Join ideas about graphs, inverses, composites and discriminants in one problem.",
         "Translate each sentence into one equation or inequality. Then solve them in a good order and check the domain.")


@L.kind("multi-step", 2, [((3, 40), (5, 80), 11, "The number of beetles in a laboratory"), ((2, 810), (6, 270), 14, "The mass of a substance in grams"), ((1, 20), (4, 60), 10, "The number of cells in a sample, in thousands,")])
def _(p, q, T, what):
    (a, u), (b, v) = p, q
    r, n = Q(v, u), Q(T - b, b - a)
    k = v * r**n
    w = "e^{kt}".replace("e", "\\mathrm{e}")
    return E(f"{what} after $t$ days is $N(t) = A{w}$, where $A$ and $k$ are constants. The table gives two values. Find $N({T})$.{table(['$t$', m(a), m(b)], [['$N(t)$', m(u), m(v)]])}", m(k),
             [(m(v + (v - u) * n), "linear"), (m(v * r), "halfway", f"That is the value at $t = {2 * b - a}$."), (m(v * r ** (n + 1)), "arith", f"From $t = {b}$ to $t = {T}$ there are ${n}$ steps of ${b - a}$ days, not ${n + 1}$."), (m(v * n * r), "arith", "The factor is used once for each step, so it becomes a power.")],
             f"From $t = {a}$ to $t = {b}$, that is in ${b - a}$ days, the value is multiplied by ${rat(r)}$. From $t = {b}$ to $t = {T}$ there are ${n}$ such steps, so $N({T}) = {v} \\cdot {(chr(92) + 'left(' + rat(r) + chr(92) + 'right)') if r.q > 1 else rat(r)}^{n} = {rat(k)}$.",
             f"By what is $N$ multiplied in ${b - a}$ days? You do not need $k$.", [f"Eq(simplify({u}*exp(({T}-{a})*log({S(r)})/({b}-{a}))), {S(k)})"])


@L.kind("multi-step", 3, [(3, -2, -4), (-1, 4, 2), (2, 5, -1)])
def _(va, ha, y0):
    b = -ha * y0
    G = lambda a_, b_, p_: f"$f(x) = {fr(lin(a_, b_), lin(1, -p_))}$"
    return E(f"The function $f$ has the form $f(x) = \\frac{{ax + b}}{{x + c}}$, and $f(0) = {y0}$. The graph of $f^{{-1}}$ has the asymptotes $x = {va}$ and $y = {ha}$. Find $f(x)$.", G(va, b, ha),
             [(G(ha, -va * y0, va), "not-swapped"), (G(va, y0, ha), "arith", "The value $f(0)$ is $\\frac{b}{c}$, not $b$."), (G(va, ha * y0, -ha), "bracket-sign", f"The denominator of $f$ must be zero at $x = {ha}$.")],
             f"The asymptotes of $f$ are $x = {ha}$ and $y = {va}$, because $x$ and $y$ change places. So $c = {-ha}$ and $a = {va}$. From $f(0) = \\frac{{b}}{{{-ha}}} = {y0}$ we get $b = {b}$.",
             "First find the asymptotes of $f$ itself.", [f"Eq(limit((({va})*x+({b}))/(x-({ha})), x, oo), {va})", f"Eq(Rational({b}, {-ha}), {y0})", f"Eq(limit((({ha})*x+({b}))/(x-({va})), x, oo), {ha})"])


@L.kind("multi-step", 3, [(2, -4, 15), (-3, 1, 13), (4, -2, 21)])
def _(g, b, d):
    c = d - Q((b - g) ** 2, 4)
    T = c * c / (2 * abs(g))
    return E(f"The line $y = {lin(g, 0)} + c$ is a tangent to the curve $y = {qd(1, b, d)}$. It meets the axes at the points $P$ and $Q$, and $O$ is the origin. Find the area of triangle $OPQ$.", m(T),
             [(m(2 * T), "forgot-half"), (m(c), "halfway", "That is the value of $c$."), (m(c * c * abs(g) / 2), "arith", f"The $x$-intercept is found by dividing $c$ by the gradient, not by multiplying."), (m(c * c), "arith", "The two intercepts do not have the same length.")],
             f"${qd(1, b - g, 0)} + {d} - c = 0$ must have equal roots: ${(b - g) ** 2} - 4({d} - c) = 0$, so $c = {rat(c)}$. The intercepts are at distances ${rat(c)}$ and ${rat(c / abs(g))}$ from $O$, so the area is ${rat(T)}$.",
             "Find $c$ from the discriminant first.", [f"Eq(solve(({b}-({g}))**2-4*({d}-x), x)[0]**2/(2*Abs({g})), {S(T)})"])


@L.kind("multi-step", 3, [(3, 25, 2, -8), (-1, 16, 5, -3), (5, 4, -3, -7)])
def _(s, r, k, o):
    return E(f"The functions $f$ and $g$ are defined by $f(x) = \\mathrm{{e}}^{{2x}}$ and $g(x) = \\ln({lin(1, s)})$, $x > {-s}$. Solve the equation $(f \\circ g)(x) = {r}$.", X(k),
             [(X(o, k), "extra-root", f"The logarithm needs $x > {-s}$. One of these values is too small."), (X(Q(r, 2) - s), "arith", "$\\mathrm{e}^{2\\ln a}$ is $a^2$, not $2a$."), (X(o), "extra-root", f"The logarithm needs $x > {-s}$."), (X(r - s), "not-rooted", "The $2$ in the exponent gives a square, which was forgotten.")],
             f"$(f \\circ g)(x) = \\mathrm{{e}}^{{2\\ln({lin(1, s)})}} = ({lin(1, s)})^2$. So ${lin(1, s)} = \\pm {int(sp.sqrt(r))}$, which gives $x = {k}$ or $x = {o}$. The domain of $g$ is $x > {-s}$, so only $x = {k}$ remains.",
             "Simplify $\\mathrm{e}^{2\\ln a}$ with a law of logarithms.", [f"Eq(simplify(exp(2*log({k}+({s})))), {r})", f"solve((x+({s}))**2-{r}, x) == [{min(k, o)}, {max(k, o)}]", f"{o} < {-s}"])


@L.kind("reverse", 3, [(1, 9, 6), (1, 4, 4), (2, 25, 5)])
def _(j, c, r):
    t = f"x^2 + {co(j, 'kx')} + {c}"
    return E(f"The domain of the function $f(x) = \\ln({t})$ is all real numbers. Find all possible values of the constant $k$ as a double inequality.", between(-r, r, "k"),
             [(between(-r, r, "k", LE, LE), "strict", "At the end values the quadratic is zero for one $x$, and $\\ln 0$ does not exist."), (outside(-r, r, "k"), "wrong-region", "Then the quadratic has two roots and is negative between them."), (f"$k < {r}$", "one-side", "There is a lower bound too. Negative values of $k$ below it also give real roots."), (between(0, r, "k"), "one-side", "Negative values of $k$ are possible too.")],
             f"The quadratic must be positive for every $x$. It opens upwards, so it must have no real roots: ${co(j * j, 'k^2')} - {4 * c} < 0$. This gives $-{r} < k < {r}$.",
             "What must be true about the quadratic for every $x$?", [f"solveset(({j}*x)**2-4*{c} < 0, x, Reals) == Interval.open(-{r},{r})"])


@L.kind("figure", 3, [((-4, 0, 2), 3, 3, 2), ((-3, 1, 5), 4, 2, 4), ((-2, 2, 4), 5, 4, 3)])
def _(b, h, p, q):
    A0 = Q((b[2] - b[0]) * h, 2)
    k = A0 * p / q
    ps = ((b[0], 0), (b[1], h), (b[2], 0))
    return E(f"The graph of $y = f(x)$ is shown. It forms a triangle with the $x$-axis. Find the area of the triangle that the graph of $y = {p}f({q}x)$ forms with the $x$-axis, in square units.", m(k),
             [(m(A0 * p), "arith", "The horizontal change was left out. It changes the base of the triangle."), (m(A0 * p * q), "inside-out", f"The base is divided by ${q}$, not multiplied by ${q}$."), (m(A0), "halfway", "That is the area for the graph of $f$."), (m(A0 / q), "arith", "The vertical stretch was left out.")],
             f"The triangle in the diagram has base ${b[2] - b[0]}$ and height ${h}$, so its area is ${rat(A0)}$. For $y = {p}f({q}x)$ the height is multiplied by ${p}$ and the base is divided by ${q}$. The new area is ${rat(A0)} \\cdot {fr(p, q)} = {rat(k)}$.",
             "What happens to the height of the triangle? What happens to its base?", [f"Eq(Rational(1,2)*({h}*{p})*Rational({b[2]}-({b[0]}), {q}), {S(k)})"],
             fig=plane(paths=[ps]))


@L.kind("figure", 3, [(6, 1, -2, 3), (4, 0, -2, 2), (3, -2, -3, 1)])
def _(c, p, r, s):
    f = lambda x: None if abs(x - p) < 1e-9 else c / (x - p)
    d = lin(1, -p)
    eq = lambda u, a, z, b, w: f"$x {u} {a}$ or ${b} {z} x {w} {s}$"
    e = 1e-3
    return E(f"The diagram shows the curve $y = {fr(c, d)}$ and the line $y = x$. They meet at the points $A$ and $B$. Solve the inequality ${fr(c, d)} \\ge x$.", eq(LE, r, "<", p, LE),
             [(between(r, s, "x", LE, LE), "wrong-region", f"The asymptote $x = {p}$ also separates the regions. Check both sides of it."), (eq(LE, r, LE, p, LE), "strict", f"At $x = {p}$ the left side does not exist."), (f"${r} \\le x < {p}$ or $x \\ge {s}$", "wrong-region", "There the curve is below the line."), (f"$x \\le {s}$", "arith", f"The inequality was multiplied by ${d}$, which can be negative.")],
             f"The curve and the line meet at $x = {r}$ and $x = {s}$, and the curve breaks at $x = {p}$. The curve is above the line, or meets it, for $x \\le {r}$ and for ${p} < x \\le {s}$.",
             "Find the parts of the diagram where the curve is above the line. Look at each branch separately.", [f"solveset({c}/(x-({p})) >= x, x, Reals) == Union(Interval(-oo,{r}), Interval.Lopen({p},{s}))"],
             fig=gr(curve(f, (-6, p - e), (-6, 6), 500), curve(f, (p + e, 6), (-6, 6), 500), lines=[(1, 0)], verticals=[dict(x=p, dashed=True)] if p else [], points=[(r, r, "A"), (s, s, "B")]))


# ---------------------------------------------------------------- Challenge
M = Part("Challenge", 3, "Challenge", "Take your time. A sketch or a good substitution helps in each problem.",
         "Solve longer problems about functions that need an idea of your own.",
         "Look for structure: a hidden quadratic, a symmetry, or a condition on the discriminant.")


@M.kind("reverse", 3, [(6, 9), (8, 16), (10, 25)])
def _(b, r):
    return E(f"The equation $x^4 - {b}x^2 + k = 0$ has exactly four different real solutions. Find all possible values of $k$ as a double inequality.", between(0, r, "k"),
             [(f"$k < {r}$", "one-side", "The two values of $x^2$ must be different, but they must also both be positive."), (between(0, r, "k", LE, "<"), "strict", "With $k = 0$ one of the values of $x^2$ is $0$, so there are only three solutions."), (between(-r, r, "k"), "arith", "With a negative $k$ one of the values of $x^2$ is negative."), (between(0, b * b, "k"), "arith", "The discriminant is $b^2 - 4ac$. The factor $4$ was left out.")],
             f"Let $u = x^2$: $u^2 - {b}u + k = 0$ must have two different positive roots. Different roots: ${b * b} - 4k > 0$, so $k < {r}$. The parabola in $u$ has its axis at $u = {b // 2}$, so both roots are positive when its value at $u = 0$, which is $k$, is positive.",
             "Let $u = x^2$. What kind of values of $u$ give two values of $x$ each?", [f"solveset({b * b}-4*x > 0, x, Reals).intersect(Interval.open(0, oo)) == Interval.open(0, {r})", f"solveset(x**4-{b}*x**2+1, x, Reals).__len__() == 4", f"solveset(x**4-{b}*x**2, x, Reals).__len__() == 3"])


@M.kind("reverse", 3, [(3, 1, -6, 2), (5, 2, -10, 2), (8, -1, -4, 8)])
def _(c, d, r, s):
    return E(f"Find all values of $k$ for which the equation ${fr(f'x^2 + {c}', lin(1, d))} = k$ has at least one real solution.", outside(r, s, "k", LE, GE),
             [(outside(r, s, "k"), "strict", "At the end values there is still one solution."), (between(r, s, "k", LE, LE), "wrong-region", "Between these values the discriminant is negative."), (f"$k \\ge {s}$", "one-side", "Negative values are possible too, when the denominator is negative."), (f"$k \\ge {c}$" if s != c else "$k > 0$", "arith", "The least value of the numerator does not give the least value of the fraction.")],
             f"Multiply out: $x^2 - kx + {c} {'-' if d > 0 else '+'} {co(abs(d), 'k')} = 0$. Real solutions need $k^2 - 4({c} {'-' if d > 0 else '+'} {co(abs(d), 'k')}) \\ge 0$, that is ${qd(1, 4 * d, -4 * c, 'k')} \\ge 0$. So $k \\le {r}$ or $k \\ge {s}$. The value $x = {-d}$ is never a root, so nothing is lost.",
             "Make a quadratic equation in $x$ and ask when it has real roots.", [f"solveset(x**2-4*({c}-({d})*x) >= 0, x, Reals) == Union(Interval(-oo,{r}), Interval({s},oo))", f"Ne(({-d})**2+{c}, 0)"])


@M.kind("reverse", 3, [(0,), (2,), (-3,)])
def _(h):
    t = Q(4 * h + 1, 4)
    return E(f"The function $f$ is defined by $f(x) = {sq(h)} + c$ for $x \\ge {h}$. The graph of $f$ meets the graph of $f^{{-1}}$ at exactly two points. Find all possible values of $c$ as a double inequality.", between(h, t, "c", LE, "<"),
             [(f"$c < {rat(t)}$", "one-side", f"Both points must also satisfy $x \\ge {h}$."), (between(h, t, "c"), "strict", f"Check $c = {h}$: the vertex itself is then one of the two points."), (between(h, t, "c", LE, LE), "strict", f"With $c = {rat(t)}$ the graphs only touch, at one point.")],
             f"$f$ is increasing, so the graphs meet only on $y = x$: ${qd(1, -2 * h - 1, h * h)} + c = 0$. Two roots need $c < {rat(t)}$. The smaller root is at least ${h}$ when the parabola $y = f(x) - x$ is not negative at $x = {h}$, so $c {sg(-h) if h else '- 0'} \\ge 0$. Together, ${h} \\le c < {rat(t)}$.".replace("c - 0", "c"),
             f"The two graphs can meet only on the line $y = x$. Remember that $x \\ge {h}$.", [f"solveset((2*({h})+1)**2-4*(({h})**2+x) > 0, x, Reals) == Interval.open(-oo, {S(t)})", f"solve((x-({h}))**2+({h})-x, x) == [{h}, {h + 1}]", f"2*({h})+1 > 2*({h})"])


@M.kind("multi-step", 3, [(2,), (1,), (-3,)])
def _(h):
    b, c = -2 * h, h * h + h
    N = 256 + h
    f = f"(x**2+({b})*x+({c}))"
    return E(f"The function $f$ is defined by $f(x) = {qd(1, b, c)}$. Find both real solutions of the equation $(f \\circ f \\circ f)(x) = {N}$.", X(h - 2, h + 2),
             [(X(h - 4, h + 4), "arith", "The function is used three times, so the bracket is squared three times. The power is $8$, not $4$."), (X(-2, 2), "halfway", f"Those are the values of ${xh(h)}$."), (X(h + 2), "one-root"), (X(-h - 2, -h + 2), "bracket-sign")],
             f"$f(x) = ({xh(h)})^2 {sg(h)}$, so $f(x) {sg(-h)} = ({xh(h)})^2$. Each use of $f$ squares the distance from ${h}$, so $(f \\circ f \\circ f)(x) {sg(-h)} = ({xh(h)})^8$. Then $({xh(h)})^8 = 256$ and ${xh(h)} = \\pm 2$.",
             f"Complete the square and look at $f(x) {sg(-h)}$.", [f"Eq({f}.subs(x, {f}.subs(x, {f}.subs(x, {h - 2}))), {N})", f"Eq({f}.subs(x, {f}.subs(x, {f}.subs(x, {h + 2}))), {N})", f"solveset((x-({h}))**8-256, x, Reals) == FiniteSet({h - 2},{h + 2})"])


@M.kind("multi-step", 3, [(0, 1), (-3, 2), (1, 3)])
def _(a, d):
    fs = "".join(fac(-(a + i * d)) for i in range(4))
    e = "*".join(f"(x+({a + i * d}))" for i in range(4))
    B_, C1, C2 = 2 * a + 3 * d, a * (a + 3 * d), (a + d) * (a + 2 * d)
    u = -d * d - C1
    q = lambda c: qd(1, B_, c)
    return E(f"Find the least value of $f(x) = {fs}$.", m(-(d**4)),
             [(m(Q(9 * d**4, 16)), "arith", "That is the value in the middle, at the axis of symmetry. The graph is lower on both sides of it."), (m(0), "arith", "That is the value at the zeros. Between some of the zeros the function is negative."), (m(d**4), "sign"), (m(-d * d), "halfway", "That is the value of one of the two brackets. Multiply it by the other one."), (m(-2 * d * d), "arith", "Look again at the two brackets after you pair the factors.")],
             f"Pair the outer and the inner factors: $f(x) = ({q(C1)})({q(C2)})$. Let $u = {q(C1)}$. Then $f(x) = u(u + {2 * d * d}) = (u + {d * d})^2 - {d**4}$. The value $u = -{d * d}$ is possible, because the least value of $u$ is ${rat(Q(-9 * d * d, 4))}$. So the least value of $f$ is ${-(d**4)}$.",
             "Multiply the first factor by the last one, and the two middle ones together. What do the results have in common?", [f"Eq(expand({e}-((x**2+({B_})*x+({C1})+{d * d})**2-{d**4})), 0)", f"Rational(-9*{d * d},4) <= -{d * d}"])


PARTS = [A, B, C, D, Ep, Fp, G_, H, I, J, K, L, M]
