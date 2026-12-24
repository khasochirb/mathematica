# -*- coding: utf-8 -*-
"""SAT · Systems of equations in two variables, at least one of them not linear.

Skill: find the points where a line meets a parabola, a circle or another
curve by substitution, read the sum, the product and the number of solutions
from the quadratic without solving it, and find constants from such conditions.
What goes wrong: dividing by x and losing x = 0, squaring (x + 1) term by
term, giving x when the point is asked, the sign inside b^2 - 4ac when c
holds a constant, keeping a root that squaring added.
Can do it: turns "exactly one", "two" or "no" solutions into a condition on a
constant and uses structure when the solutions themselves are not friendly.
"""
import math

from bank_kit import WHY, E, F, Part, Q, R, S, br, circle, curve, geo_fig, lin, plane, pt, rat, seg, table

ENGLISH = True
UNIT, PREFIX = "systems-nonlinear-two-variables", "sat-ns"
TITLE = "Systems of Equations in Two Variables"
BLURB = "A line meeting a parabola, a circle or another curve: finding the points, counting them, and finding the constant that makes the line touch the curve once."
MASTERY = {
    "skill": "Solve a system with a line and a curve by substitution, and use the resulting quadratic to answer questions about its solutions without solving it.",
    "mistakes": [
        "Dividing both sides by $x$ and losing the solution with $x = 0$.",
        "Squaring $x + 1$ as $x^2 + 1$.",
        "Giving only $x$ when the question asks for the point.",
        "Losing the sign of an unknown constant inside $b^2 - 4ac$.",
        "Keeping a value that appeared only after squaring both sides.",
    ],
    "canDo": "Find every value of a constant for which a curve and a line have no, one or two common points, and use sums, products and squares to avoid long calculations.",
}
WHY.update({
    "other-solution": "That belongs to the other solution. Check the condition in the question.",
    "other-variable": "That is the value of the other variable. Read what the question asks for.",
    "swap-xy": "The two coordinates are in the wrong order. Write $x$ first.",
    "sign": "A sign was lost. Check each term again.",
    "one-equation": "This satisfies only one of the two equations.",
    "arith": "There is a slip in the calculation. Work through it once more.",
    "not-finished": "That is a step on the way. Read the question again.",
    "not-divided": "The last division was forgotten.",
    "lost-zero": "Dividing by $x$ loses a solution. Move everything to one side and factor.",
    "square-termwise": "A sum squared has a middle term: $(p + q)^2 = p^2 + 2pq + q^2$.",
    "discriminant-sign": "Check the sign of the constant inside $b^2 - 4ac$.",
    "tangent-count": "Exactly one common point means that $b^2 - 4ac = 0$.",
    "half-only": "Only half of the distance was found.",
    "ends-counted": "At the highest and lowest points the line touches the circle only once.",
    "extraneous": "This value appeared only after squaring. Test it in the original equations.",
    "misread": "Read the graph again.",
    "wrong-direction": "The inequality points the wrong way. Test one value.",
    "boundary": "At this value itself the graphs have exactly one common point.",
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def P2(x, y):
    return f"${pt(x, y)}$"


def two(p, q):
    """The two equations, one under the other."""
    return f"$${p}$$\n$${q}$$\n"


def pol(*c, x="x"):
    """pol(2, -5, -3) -> 2x^2 - 5x - 3."""
    t = ""
    for i, k in enumerate(c):
        k, e = Q(k), len(c) - 1 - i
        if k == 0:
            continue
        v = "" if e == 0 else x if e == 1 else f"{x}^{e}"
        a = v if abs(k) == 1 and v else rat(abs(k)) + v
        t = (("-" if k < 0 else "") + a) if not t else f"{t} {'-' if k < 0 else '+'} {a}"
    return t or "0"


def py(*c, x="x"):
    d = len(c) - 1
    return "(" + " + ".join(f"({S(k)})*{x}**{d-i}" for i, k in enumerate(c)) + ")"


def ev(c, v):
    r = Q(0)
    for k in c:
        r = r * Q(v) + Q(k)
    return r


def fac(r, q, x="x"):
    f = lambda t: x if t == 0 else f"({lin(1, -Q(t), x)})"
    a, b = f(r), f(q)
    return b + a if b == x else a + b


def roots(expr, *rs, x="x"):
    """The real solutions of expr = 0 are exactly rs."""
    return f"Eq(solveset({expr}, {x}, Reals), {'FiniteSet(' + ', '.join(S(r) for r in rs) + ')' if rs else 'EmptySet'})"


def less(f, g):
    """Coefficients of f - g for a quadratic f and a line g = (m, b)."""
    g = [0] * (len(f) - len(g)) + list(g)
    return [Q(a) - Q(b) for a, b in zip(f, g)]


def lst(*v):
    return "$" + ",\\ ".join(rat(t) for t in v) + "$"


def ring(h, k, r):
    """A circle as one path of a grid."""
    return [[(round(h + r * math.cos(math.pi * i / 45), 4), round(k + r * math.sin(math.pi * i / 45), 4)) for i in range(91)]]


def gq(c, X=(-6, 6), Y=(-6, 6)):
    return curve(lambda t: sum(float(k) * t ** (len(c) - 1 - i) for i, k in enumerate(c)), X, Y)


GR = dict(x=(-6, 6), y=(-6, 6))

# ---------------------------------------------------------------- A
A = Part("A", 1, "Points on both graphs",
         "A solution of the system is a point that lies on both graphs.",
         "Recognize solutions of a system with a curve in a graph, a table or an equation.",
         "Look for points that belong to both graphs. A line can meet a curve more than once.")


@A.kind("figure", 1, [((1, 0, -4), (1, 2), (3, 5), (-2, 0), "The solution with positive $x$"), ((-1, 0, 5), (-1, -1), (-2, 1), (3, -4), "The solution with negative $x$"), ((1, 2, -3), (-1, 1), (-4, 5), (1, 0), "The solution with the greater $y$-coordinate")])
def _(f, g, p, q, what):
    return E(f"The figure shows the graphs of the two equations of a system. {what} is $(x,\\ y)$. What is this point?",
             P2(*p), [(P2(*q), "other-solution"), (P2(p[1], p[0]), "swap-xy"), (P2(0, f[2]), "one-equation", "This is where the parabola meets the $y$-axis. The line does not pass through it."), (P2(0, g[1]), "one-equation")],
             f"The graphs cross at {P2(*q)} and {P2(*p)}. The condition in the question picks {P2(*p)}.", "Find both crossing points first, then use the condition.",
             [roots(py(*less(f, g)), p[0], q[0]), f"Eq({py(*f)}.subs(x, {p[0]}), {p[1]})", f"Eq({py(*g)}.subs(x, {q[0]}), {q[1]})"], fig=plane(**GR, lines=[g], paths=gq(f)))


@A.kind("figure", 1, [((3, 4), (-4, -3), 1, 1), ((-4, 3), (0, -5), -2, -5), ((-3, 4), (5, 0), Q(-1, 2), Q(5, 2))])
def _(p, q, m, b):
    s = p[1] + q[1]
    return E("The figure shows the graphs of the two equations of a system: a circle and a line. What is the sum of the $y$-coordinates of the two solutions?",
             n(s), [(n(p[0] + q[0]) if p[0] + q[0] != s else n(p[0] * q[0]), "other-variable", "The $x$-coordinates were used."), (n(max(p[1], q[1])), "not-finished", "That is only one of the two $y$-coordinates."), (n(abs(p[1]) + abs(q[1]) if abs(p[1]) + abs(q[1]) != s else p[1] - q[1]), "sign", "Check the signs of the $y$-coordinates and add them."), (n(p[1] * q[1]), "arith", "That is the product. The question asks for the sum."), (n(b), "one-equation", "That is where the line meets the $y$-axis."), (n(-s), "sign"), (n(s + 1), "misread")],
             f"The line meets the circle at {P2(*p)} and {P2(*q)}. The sum is ${p[1]} + {br(q[1])} = {s}$.", "Read the coordinates of both crossing points.",
             [f"Eq(simplify({S(m)}*Add(*solve(x**2 + ({S(m)}*x + {S(b)})**2 - 25, x)) + 2*{S(b)}), {s})"], fig=plane(**GR, lines=[(m, b)], paths=ring(0, 0, 5)))


@A.kind("reverse", 1, [((1, 0, -4), 2, 3), ((-1, 3, 0), -1, -2), ((1, 1, -1), -3, -1)])
def _(f, m, x):
    k = ev(f, x)
    c = k - m * x
    return E(two(f"y = {pol(*f)}", f"y = {lin(m, 0)} + c") + f"In the system, $c$ is a constant. One solution of the system is $({x},\\ k)$. What is the value of $c$?",
             n(c), [(n(k), "not-finished", "That is the value of $k$. Use the point in the second equation to find $c$."), (n(k + m * x), "sign", f"Check the sign when ${m} \\cdot {br(x)}$ moves to the other side."), (n(-c), "sign"), (n(c + 1), "arith")],
             f"The first equation gives $k = {rat(k)}$. The point ${pt(x, k)}$ is also on the line, so ${rat(k)} = {m} \\cdot {br(x)} + c$ and $c = {rat(c)}$.",
             f"Put $x = {x}$ into the equation that has no unknown constant.", [f"Eq({py(*f)}.subs(x, {x}) - ({m})*({x}), {S(c)})"])


@A.kind("figure", 2, [((1, -1, -2), (1, 1), (-2, 3)), ((-1, 0, 4), (-1, 2), (-2, 3)), ((1, -2, 1), (1, 1), (-1, 4))])
def _(f, g, w):
    xs = range(w[0], w[1] + 1)
    sol = [x for x in xs if ev(f, x) == ev(g, x)]
    zer = [x for x in xs if ev(f, x) == 0]
    assert len(sol) == 2
    ys = [ev(f, x) for x in sol]
    return E("The table gives values of a quadratic function $f$ and a linear function $g$. What are the $x$-coordinates of all solutions of the system $y = f(x)$, $y = g(x)$?" + table(["$x$", "$f(x)$", "$g(x)$"], [[n(x), n(ev(f, x)), n(ev(g, x))] for x in xs]).rstrip("\n"),
             lst(*sol), [(n(sol[1]), "not-finished", "One solution is missing. Look at every row."), (n(sol[0]), "not-finished", "One solution is missing. Look at every row."), (lst(*ys), "other-variable", "These are the $y$-coordinates of the solutions."), (lst(*(zer if len(zer) == 2 else [sol[0], sol[1] + 1])), "one-equation", "Compare the two values in each of these rows. They are not equal in both.")],
             f"A solution is a row where $f(x) = g(x)$. This happens at $x = {sol[0]}$ and $x = {sol[1]}$. A line and a parabola have at most two common points, so there are no others.",
             "In which rows are the two values equal?", [roots(py(*less(f, g)), *sol)])


@A.kind("figure", 2, [("y = 2^x", "2**x", lambda t: 2 ** t, (1, 2), (2, 4)), ("y = 2^x - 3", "2**x - 3", lambda t: 2 ** t - 3, (-1, 0), (1, -1)), (f"y = \\left({F(1, 2)}\\right)^x", "(1/2)**x", lambda t: 0.5 ** t, (Q(1, 2), 5), (-2, 4))])
def _(s, e, f, g, p):
    x, y = p
    return E(f"The figure shows the graphs of ${s}$ and $y = {lin(*g)}$. What is the solution $(x,\\ y)$ of this system in which $x$ and $y$ are both integers?",
             P2(x, y), [(P2(y, x), "swap-xy"), (P2(0, int(f(0))), "one-equation", "This point is on the curve but not on the line."), (P2(0, g[1]), "one-equation", "This point is on the line but not on the curve.") if g[1] else (P2(-x, y), "sign"), (P2(-x, y), "sign", "Check on which side of the $y$-axis the point lies.")],
             f"The graphs cross at the grid corner {P2(x, y)}. Check: ${s[4:].replace('^x', '^{' + str(x) + '}')} = {y}$ and ${lin(*g)} = {y}$ when $x = {x}$.",
             "Look for a crossing point at a corner of the grid, then test it in both equations.", [f"Eq(({e}).subs(x, {x}), {y})", f"Eq({py(*g)}.subs(x, {x}), {y})"], fig=plane(**GR, lines=[g], paths=curve(f, (-6, 6), (-6, 6), 160)))


# ---------------------------------------------------------------- B
B = Part("B", 1, "Substituting into a curve",
         "Put one equation into the other and solve the equation in one variable.",
         "Solve a system with one linear and one nonlinear equation by substitution.",
         "Substitute, move everything to one side, factor, then find the second coordinate from the simpler equation.")


@B.kind("direct", 1, [((1, 0, -5), (4, 0), 5, -1, "x > 0"), ((1, 3, 0), (1, 8), -4, 2, "x < 0"), ((2, 0, -1), (1, 5), Q(-3, 2), 2, "x < 0")])
def _(f, g, r, q, cond):
    h = less(f, g)
    return E(two(f"y = {pol(*f)}", f"y = {lin(*g)}") + f"The system has one solution $(x,\\ y)$ with ${cond}$. What is the value of $x$" + (", as a fraction?" if r.q > 1 else "?") if isinstance(r, type(Q(1, 2))) else two(f"y = {pol(*f)}", f"y = {lin(*g)}") + f"The system has one solution $(x,\\ y)$ with ${cond}$. What is the value of $x$?",
             n(r), [(n(q), "other-solution"), (n(-r), "sign"), (n(ev(g, r)), "other-variable"), (n(r + 1), "arith")],
             f"Set the right sides equal: ${pol(*f)} = {lin(*g)}$, so ${pol(*h)} = 0$. The solutions are $x = {rat(r)}$ and $x = {rat(q)}$, and only $x = {rat(r)}$ has ${cond}$.",
             "Both right sides equal $y$, so set them equal.", [roots(py(*h), r, q)])


@B.kind("find-the-mistake", 2, [((1, 5, 3), (2, 3), "Sam"), ((1, -4, -1), (3, -1), "Aisha"), ((2, 1, 6), (-5, 6), "Leo")])
def _(f, g, who):
    h = less(f, g)
    assert h[2] == 0
    r = -h[1] / h[0]
    c = g[1]
    return E(two(f"y = {pol(*f)}", f"y = {lin(*g)}") + f"{who} gets ${pol(h[0], 0, 0)} = {lin(-h[1], 0)}$, divides both sides by $x$, and finds only one solution, with $x = {rat(r)}$. What solution $(x,\\ y)$ is missing?",
             P2(0, c), [(P2(r, ev(g, r)), "other-solution", f"This is the solution that {who} found."), (P2(0, 0), "one-equation", "The missing $x$ is right, but find its $y$ from one of the equations."), (P2(c, 0), "swap-xy"), (P2(-r, ev(g, -r)), "sign")],
             f"Do not divide by $x$. Write ${pol(*h)} = 0$ and factor: $x({lin(h[0], h[1])}) = 0$. So $x = 0$ is also possible, and then $y = {c}$. The missing solution is {P2(0, c)}.",
             "For what value of $x$ is it not allowed to divide by $x$?", [roots(py(*h), 0, r), f"Eq({py(*f)}.subs(x, 0), {c})"])


@B.kind("direct", 2, [((1, 0, -3), (2, 0), 3, -1, "y > 0"), ((1, 1, 0), (3, 8), -2, 4, "y < 0"), ((-1, 0, 10), (3, 0), 2, -5, "y > 0")])
def _(f, g, r, q, cond):
    h = less(f, g)
    if h[0] < 0:
        h = [-t for t in h]
    x = ev(g, r)
    return E(two(f"x = {pol(*f, x='y')}", f"x = {lin(*g, 'y')}") + f"What is the solution $(x,\\ y)$ of the system with ${cond}$?",
             P2(x, r), [(P2(r, x), "swap-xy", "Here the equation is solved for $y$ first. In the answer $x$ still comes first."), (P2(ev(g, q), q), "other-solution"), (P2(-x, r), "sign"), (P2(x, -r), "sign")],
             f"Set the right sides equal: ${pol(*h, x='y')} = 0$, so $y = {rat(r)}$ or $y = {rat(q)}$. With ${cond}$ we take $y = {rat(r)}$, and then $x = {lin(*g, 'y')} = {rat(x)}$.",
             "Both equations give $x$. Work with an equation in $y$.", [roots(py(*h, x="y"), r, q, x="y"), f"Eq({py(*f, x='y')}.subs(y, {r}), {S(x)})"])


@B.kind("stripped-drill", 2, [("y = x^2 - 2x + 7", "y = 3x + 1", (1, -2, 7), (3, 1), 1), ("y = x^2 + 4x - 3", "y = -x - 9", (1, 4, -3), (-1, -9), 1), ("x^2 + y = 10", "y = 2x - 5", (-1, 0, 10), (2, -5), -1)])
def _(s, t, f, g, k):
    h = [k * v for v in less(f, g)]
    b, c = h[1], h[2]
    return E(two(s, t) + "When $y$ is removed from the system, the result can be written as $x^2 + bx + c = 0$, where $b$ and $c$ are constants. What is the ordered pair $(b,\\ c)$?",
             P2(b, c), [(P2(k * (f[1] + g[0]) if k * (f[1] + g[0]) != b else -b, c), "sign", "Check the $x$ terms. A term changes its sign when it moves to the other side."), (P2(b, k * (f[2] + g[1])), "sign", "Check the constants. A number changes its sign when it moves to the other side."), (P2(-b, -c), "sign"), (P2(c, b), "swap-xy", "The two numbers are in the wrong order. Write $b$ first.")],
             f"Put ${t[4:]}$ in place of $y$ and move every term to one side: ${pol(*h)} = 0$. So $b = {rat(b)}$ and $c = {rat(c)}$.",
             "Replace $y$ by the expression from the second equation, then collect all terms on the side where $x^2$ is positive.", [f"Eq(expand({py(1, b, c)} - ({k})*({py(*f)} - {py(*g)})), 0)"])


@B.kind("direct", 2, [("x + y = 7", 12, (4, 3), (3, 4), "What is the value of $x$ in the solution with $x > y$?", (1, -7, 12)), ("x - y = 7", -10, (5, -2), (2, -5), "What is the greatest value of $x$ in a solution of the system?", (1, -7, 10)), ("2x + y = 11", 15, (3, 5), (Q(5, 2), 6), "In one solution of the system $x$ is an integer. What is this value of $x$?", (2, -11, 15))])
def _(s, p, a, b, ask, h):
    x, y = a
    return E(two(f"xy = {p}", s) + ask,
             n(x), [(n(b[0]), "other-solution"), (n(y) if y != b[0] else n(p - x), "other-variable") if y != b[0] else (n(-x), "sign"), (n(-x), "sign"), (n(p), "arith", "That is the product of $x$ and $y$."), (n(x + y) if x + y != x else n(1), "arith")],
             f"Solve ${s}$ for $y$ and substitute into $xy = {p}$. This gives ${pol(*h)} = 0$, so $x = {rat(a[0])}$ or $x = {rat(b[0])}$. The question asks for $x = {x}$.",
             "Write $y$ in terms of $x$ from the linear equation.", [roots(py(*h), a[0], b[0]), f"Eq(({x})*({y}), {p})", f"Eq(({s.split('=')[0].replace('2x', '2*x')}).subs([(x, {x}), (y, {y})]), {s.split('=')[1]})"])


@B.kind("multi-step", 2, [((2, 1, 5), (1, 0, -3), 2, -4, "greatest"), ((1, -1, 2), (1, 0, -8), 3, -2, "least"), ((3, 1, 4), (1, 0, 0), 1, -4, "greatest")])
def _(l, f, r, q, w):
    a, b, c = l
    g = (Q(-a, b), Q(c, b))
    h = less(f, g)
    yr, yq = ev(f, r), ev(f, q)
    A_, O_ = (max(yr, yq), min(yr, yq)) if w == "greatest" else (min(yr, yq), max(yr, yq))
    xa = r if yr == A_ else q
    s = f"{lin(a, 0)} {'-' if b < 0 else '+'} y = {c}"
    return E(two(s, f"y = {pol(*f)}") + f"The system has two solutions $(x,\\ y)$. What is the {w} value of $y$ in these solutions?",
             n(A_), [(n(O_), "other-solution"), (n(xa), "other-variable", "That is the $x$-coordinate. Now find $y$."), (n(max(r, q) if max(r, q) != O_ else -A_), *(("other-variable", "The question asks for a $y$-coordinate.") if max(r, q) != O_ else ("sign", f"The square of a negative number is positive: $({xa})^2 = {xa*xa}$."))), (n(A_ + 1), "arith")],
             f"From ${s}$ we get $y = {lin(*g)}$. Then ${pol(*f)} = {lin(*g)}$ gives ${pol(*h)} = 0$, so $x = {r}$ or $x = {q}$. The values of $y$ are ${rat(yr)}$ and ${rat(yq)}$, and the {w} is ${rat(A_)}$.",
             "Find $y$ for both values of $x$ before you decide.", [roots(py(*h), r, q), f"Eq({'Max' if w == 'greatest' else 'Min'}({py(*g)}.subs(x, {r}), {py(*g)}.subs(x, {q})), {S(A_)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "A circle and a line",
         "The equation $x^2 + y^2 = r^2$ is a circle with center $(0,\\ 0)$ and radius $r$.",
         "Solve a system with the equation of a circle and the equation of a line.",
         "Substitute the line into the circle and expand every square completely.")


@C.kind("direct", 2, [(5, "x", 3), (13, "y", -5), (10, "x", 6)])
def _(r, v, a):
    h = int(math.sqrt(r * r - a * a))
    assert h * h == r * r - a * a
    w = "y" if v == "x" else "x"
    p = (lambda t: (a, t)) if v == "x" else (lambda t: (t, a))
    return E(two(f"x^2 + y^2 = {r*r}", f"{v} = {a}") + "The two solutions of the system are points in the $xy$-plane. What is the distance between them?",
             n(2 * h), [(n(h), "half-only"), (n(2 * r), "arith", "That is the diameter. This line does not pass through the center."), (n(h * h), "not-finished", f"That is the value of ${w}^2$."), (n(r - abs(a)), "arith", f"Substitute ${v} = {a}$ into the equation of the circle.")],
             f"Substitute: ${w}^2 = {r*r} - {a*a} = {h*h}$, so ${w} = {h}$ or ${w} = {-h}$. The points are {P2(*p(h))} and {P2(*p(-h))}, and the distance between them is ${2*h}$.",
             f"How many values of ${w}$ are possible?", [roots(f"{w}**2 + ({a})**2 - {r*r}", h, -h, x=w), f"Eq({h} - ({-h}), {2*h})"])


@C.kind("direct", 2, [(13, 1, -1, (-2, -3), (3, 2), "x < 0"), (20, -1, -2, (-4, 2), (2, -4), "y > 0"), (10, 2, 5, (-1, 3), (-3, -1), "y > 0")])
def _(k, m, b, p, q, cond):
    A_, B_, C_ = 1 + m * m, 2 * m * b, b * b - k
    return E(two(f"x^2 + y^2 = {k}", f"y = {lin(m, b)}") + f"What is the solution $(x,\\ y)$ of the system with ${cond}$?",
             P2(*p), [(P2(*q), "other-solution"), (P2(p[1], p[0]) if (p[1], p[0]) != q else P2(-p[0], -p[1]), "swap-xy" if (p[1], p[0]) != q else "sign"), (P2(p[0], -p[1]), "one-equation", "This point is on the circle but not on the line."), (P2(-p[0], p[1]), "one-equation", "This point is on the circle but not on the line.")],
             f"Substitute: $x^2 + ({lin(m, b)})^2 = {k}$, so ${pol(A_, B_, C_)} = 0$ and $x = {p[0]}$ or $x = {q[0]}$. The line gives the points {P2(*p)} and {P2(*q)}, and only {P2(*p)} has ${cond}$.",
             f"Replace $y$ by ${lin(m, b)}$ and expand the square completely.", [roots(f"x**2 + {py(m, b)}**2 - {k}", p[0], q[0]), f"Eq({py(m, b)}.subs(x, {p[0]}), {p[1]})"])


@C.kind("find-the-mistake", 2, [(1, 3, 29), (2, -1, 34), (-1, 4, 10)])
def _(m, b, k):
    t = 2 * m * b
    s = lin(m, b) if m > 0 else f"{b} - x"
    sq = pol(m * m, 0, 0)
    return E(two(f"x^2 + y^2 = {k}", f"y = {s}") + f"A student substitutes and writes $x^2 + {sq} + {b*b} = {k}$. One term is missing on the left side. What is the missing term?",
             f"${lin(t, 0)}$", [(f"${lin(-t, 0)}$", "sign", "Check the sign of the middle term."), (f"${lin(Q(t, 2), 0)}$", "square-termwise", "The middle term is twice the product of the two parts."), (f"${rat(t)}$", "arith", "The middle term contains $x$."), (f"${pol(t, 0, 0)}$", "arith", "Check the power of $x$ in the middle term.")],
             f"$({s})^2 = {pol(m*m, t, b*b)}$. The student squared the two parts separately and left out ${lin(t, 0)}$.",
             f"Write $({s})^2$ as a product of two brackets and multiply.", [f"Eq(expand({py(m, b)}**2 - ({m*m}*x**2 + {b*b}) - ({t})*x), 0)", f"Eq(Poly(x**2 + {py(m, b)}**2 - {k}, x).discriminant() > 0, True)"])


@C.kind("figure", 3, [(1, -1, 3, "y"), (-2, 1, 4, "y"), (3, 2, 2, "x")])
def _(h, k, r, v):
    m = k if v == "y" else h
    lo, hi = m - r, m + r
    return E(f"The figure shows a circle. For how many integers $c$ does the line ${v} = c$ meet the circle in exactly two points?",
             n(2 * r - 1), [(n(2 * r + 1), "ends-counted", f"The lines ${v} = {lo}$ and ${v} = {hi}$ touch the circle only once."), (n(2 * r), "ends-counted", "That is the diameter. Count the integers one by one, without the two ends."), (n(r), "arith", "That is the radius."), (n(r - 1), "half-only", "Count the lines on both sides of the center.")],
             f"The ${v}$-coordinates of the points of the circle go from ${lo}$ to ${hi}$. For $c = {lo}$ and $c = {hi}$ the line touches the circle once. The integers strictly between them give two points: there are ${2*r-1}$.",
             f"Which values of ${v}$ does the circle reach? What happens at the two ends?", [f"Eq(Sum(Piecewise((1, {r**2} - (j - ({m}))**2 > 0), (0, True)), (j, -20, 20)).doit(), {2*r-1})"], fig=plane(**GR, paths=ring(h, k, r)))


@C.kind("multi-step", 3, [(40, 1, 3, "y = 3x"), (45, 1, -2, "y = -2x"), (52, 2, 3, "2y = 3x")])
def _(k, q, p, s):
    m = Q(p, q)
    x2 = k / (1 + m * m)
    v = m * x2
    return E(two(f"x^2 + y^2 = {k}", s) + "Both solutions $(x,\\ y)$ of the system give the same value of $xy$. What is this value?",
             n(v), [(n(-v), "sign", "Check whether $x$ and $y$ have the same sign."), (n(x2), "not-finished", "That is the value of $x^2$."), (n(m * m * x2), "not-finished", "That is the value of $y^2$."), (n(k), "one-equation", "That is $x^2 + y^2$.")],
             f"Substitute $y = {lin(m, 0)}$: ${rat(1+m*m)}x^2 = {k}$, so $x^2 = {rat(x2)}$. Then $xy = x \\cdot {br(lin(m, 0), str) if m < 0 else lin(m, 0)} = {rat(m)}x^2 = {rat(v)}$ for both solutions.",
             "Write $xy$ in terms of $x^2$. Then you need only the value of $x^2$.", [f"Eq(FiniteSet(*solve(resultant(x**2 + ({S(m)}*x)**2 - {k}, v - x*({S(m)}*x), x), v)), FiniteSet({S(v)}))"])


@C.kind("multi-step", 3, [(2, 1, 25, 1, 0, (5, 5), (-2, -2)), (-1, 3, 25, -1, 1, (2, -1), (-5, 6)), (3, 0, 10, 1, -1, (4, 3), (0, -1))])
def _(h, k, r2, m, b, p, q):
    X, Y = f"({lin(1, -h)})^2", f"({lin(1, -k, 'y')})^2" if k else "y^2"
    A_, B_, C_ = 1 + m * m, -2 * h + 2 * m * (b - k), h * h + (b - k) ** 2 - r2
    return E(two(f"{X} + {Y} = {r2}", f"y = {lin(m, b)}") + "Of the two solutions $(x,\\ y)$ of the system, what is the one with the greater value of $x$?",
             P2(*p), [(P2(*q), "other-solution"), (P2(p[0] - h, p[1] - k), "sign", "The numbers inside the brackets were not taken into account when finding $x$ and $y$.") if (p[0] - h, p[1] - k) != p else (P2(p[1], p[0]), "swap-xy"), (P2(-q[0], p[1]) if q[0] else P2(p[0], -p[1]), "sign"), (P2(p[0], p[1] + 1), "arith"), (P2(p[0] + 1, p[1]), "arith")],
             f"Substitute $y = {lin(m, b)}$ and expand: ${pol(A_, B_, C_)} = 0$, so $x = {p[0]}$ or $x = {q[0]}$. The greater one gives $y = {p[1]}$, so the solution is {P2(*p)}. A graph of the circle and the line shows the same point.",
             f"Replace $y$ in the first equation and collect the terms before squaring: ${lin(1, -k, 'y')}$ becomes ${lin(m, b - k)}$." if k else "Replace $y$ in the first equation and expand both squares.", [roots(f"(x - ({h}))**2 + ({py(m, b)} - ({k}))**2 - {r2}", p[0], q[0]), f"Eq({py(m, b)}.subs(x, {p[0]}), {p[1]})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Answers without solving",
         "For $ax^2 + bx + c = 0$ the sum of the solutions is $-\\frac{b}{a}$ and the product is $\\frac{c}{a}$.",
         "Use the coefficients of a quadratic or a factored form instead of the solutions themselves.",
         "Reduce the system to one equation, then read what is asked from its coefficients.")


@D.kind("multi-step", 2, [((1, -7, 3), (2, -4)), ((2, 3, -4), (-5, 1)), ((1, 1, -9), (4, -2))])
def _(f, g):
    h = less(f, g)
    s, p = -h[1] / h[0], h[2] / h[0]
    return E(two(f"y = {pol(*f)}", f"y = {lin(*g)}") + "What is the sum of the $x$-coordinates of the solutions of the system?",
             n(s), [(n(-s), "sign", "The sum of the solutions is $-\\frac{b}{a}$, with a minus sign."), (n(p), "arith", "That is the product of the solutions."), (n(-Q(f[1], f[0])), "one-equation", "That comes from the first equation alone. Set the two right sides equal first."), (n(s * h[0]), "not-divided"), (n(s / 2), "half-only", "That is the average of the two values.")],
             f"Set the right sides equal: ${pol(*h)} = 0$. Its solutions are not whole numbers, but their sum is $-\\frac{{b}}{{a}} = {rat(s)}$.",
             "Write one quadratic equation. Do you need its solutions, or only their sum?", [f"Eq(simplify(Add(*solve({py(*h)}, x))), {S(s)})", f"Eq(Poly({py(*h)}, x).discriminant() > 0, True)"])


@D.kind("reverse", 3, [((1, 3), (1, -2), -12), ((1, -6), (1, 3), 5), ((2, 1), (-1, 4), -8)])
def _(f, g, p):
    k = p * f[0] + g[1]
    h = [f[0], f[1] - g[0], k - g[1]]
    assert h[1] ** 2 - 4 * h[0] * h[2] > 0
    con = f"k {'-' if g[1] > 0 else '+'} {abs(g[1])}"
    return E(two(f"y = {pol(*f, 0)} + k", f"y = {lin(*g)}") + f"In the system, $k$ is a constant. The product of the $x$-coordinates of the two solutions is ${p}$. What is the value of $k$?",
             n(k), [(n(p * f[0] - g[1]), "sign", f"Check the sign of the constant when ${lin(*g)}$ moves to the left side."), (n(p * f[0]), "one-equation", "The constant of the line was left out."), (n(p + g[1]) if f[0] > 1 else n(-k), "not-divided" if f[0] > 1 else "sign", *((f"The product is $\\frac{{c}}{{a}}$, and here $a = {f[0]}$.",) if f[0] > 1 else ())), (n(k + 1), "arith")],
             f"Set the right sides equal: ${pol(f[0], h[1], 0)} + ({con}) = 0$. The product of its solutions is ${'k' if f[0] == 1 else F(con, f[0])}{(' - ' if g[1] > 0 else ' + ') + str(abs(g[1])) if f[0] == 1 else ''}$. This equals ${p}$, so $k = {k}$.",
             "What is the constant term after everything is moved to one side?", [f"Eq(simplify(Mul(*solve({py(*h)}, x))), {p})"])


@D.kind("multi-step", 3, [((1, -6, 1), (2, 4)), ((1, 4, -1), (-2, 2)), ((-1, 2, 5), (4, 1))])
def _(f, g):
    h = less(f, g)
    if h[0] < 0:
        h = [-t for t in h]
    s = -h[1] / h[0]
    x = s / 2
    y = ev(g, x)
    return E(f"In the $xy$-plane, the line $y = {lin(*g)}$ meets the parabola $y = {pol(*f)}$ at points $A$ and $B$. What are the coordinates of the midpoint of segment $AB$?",
             P2(x, y), [(P2(s, ev(g, s)), "half-only", "That uses the sum of the two $x$-coordinates. The midpoint uses half of the sum."), (P2(x, ev(f, x)), "one-equation", "The midpoint lies on the line, not on the parabola. Find $y$ from the line."), (P2(-x, ev(g, -x)), "sign", "The sum of the solutions is $-\\frac{b}{a}$, with a minus sign."), (P2(y, x), "swap-xy")],
             f"Set the right sides equal: ${pol(*h)} = 0$. The sum of the two $x$-coordinates is ${rat(s)}$, so the midpoint has $x = {rat(x)}$. It lies on the line, so $y = {rat(y)}$.",
             "The $x$-coordinate of a midpoint is half the sum of the two $x$-coordinates.", [f"Eq(simplify(Add(*solve({py(*h)}, x))/2), {S(x)})", f"Eq({py(*g)}.subs(x, {S(x)}), {S(y)})"])


@D.kind("reverse", 3, [("y = x^2 - 5x + k", "y = 2x + 1", 3, 4, "sum", "x**2 - 5*x + k - 2*x - 1", "x^2 - 7x + (k - 1) = 0", "The sum of the solutions is $7$"), ("y = x^2 + kx - 10", "y = 2", 3, -4, "product", "x**2 + k*x - 12", "x^2 + kx - 12 = 0", "The product of the solutions is $-12$"), ("y = 2x^2 + 3x + k", "y = x - 1", -4, 3, "sum", "2*x**2 + 3*x + k - x + 1", "2x^2 + 2x + (k + 1) = 0", "The sum of the solutions is $-1$")])
def _(s, t, r, q, how, e, h, say):
    tot = r + q if how == "sum" else r * q
    return E(two(s, t) + f"In the system, $k$ is a constant. One solution of the system has $x = {r}$. What is the $x$-coordinate of the other solution?",
             n(q), [(n(-q), "sign"), (n(tot), "not-finished", f"That is the {how} of the two $x$-coordinates."), (n(-tot - r if how == "sum" else tot - r), "sign", f"Check how the {how} of the solutions is found."), (n(-r), "arith", "The two solutions do not have to be opposites."), (n(q + 1), "arith")],
             f"Set the right sides equal: ${h}$. {say}, whatever $k$ is. One of them is ${r}$, so the other is ${q}$. You can also find $k$ first from $x = {r}$.",
             f"Is the {how} of the solutions known, even though $k$ is not?", [f"Eq(FiniteSet(*solve(({e}).subs(k, solve(({e}).subs(x, {r}), k)[0]), x)), FiniteSet({r}, {q}))"])


@D.kind("multi-step", 3, [(1, 24, "-", 3), (1, -35, "+", 7), (2, 36, "-", 4)])
def _(m, c, g, d):
    yv = "y" if m == 1 else "2y"
    v = Q(c, d)
    o = "+" if g == "-" else "-"
    sq = "y^2" if m == 1 else "4y^2"
    return E(two(f"x^2 - {sq} = {c}", f"x {g} {yv} = {d}") + f"What is the value of $x {o} {yv}$?",
             n(v), [(n(-v), "sign"), (n(c * d), "arith", "Divide, do not multiply: the product of the two factors is known."), (n(c - d), "arith", "The two numbers belong to a product, not to a sum."), (n(d), "one-equation", f"That is the value of $x {g} {yv}$.")],
             f"Factor the first equation: $(x {g} {yv})(x {o} {yv}) = {c}$. Since $x {g} {yv} = {d}$, we get $x {o} {yv} = {c} \\div {d} = {rat(v)}$.",
             "Factor the left side of the first equation as a difference of squares.", [f"Eq((x {o} {m}*y).subs(solve([x**2 - {m*m}*y**2 - ({c}), x {g} {m}*y - {d}], [x, y], dict=True)[0]), {S(v)})"])


# ---------------------------------------------------------------- E
G = Part("E", 2, "How many solutions?",
         "After substitution, $b^2 - 4ac$ tells how many common points there are.",
         "Count solutions and find constants that give no, one or two common points.",
         "Positive: two common points. Zero: exactly one. Negative: none.")


@G.kind("compare", 1, [((1, -4, 7), (2, -2)), ((1, 3, 5), (1, 2)), ((-1, 2, 1), (-1, -3))])
def _(f, g):
    h = less(f, g)
    if h[0] < 0:
        h = [-t for t in h]
    d = h[1] ** 2 - 4 * h[0] * h[2]
    c = 0 if d < 0 else 1 if d == 0 else 2
    say = {0: "The number is negative, so the line and the parabola do not meet.", 1: "So the line touches the parabola at one point.", 2: "The number is positive, so the line cuts the parabola twice."}[c]
    bad = [(n(0), "tangent-count", "No common point would need a negative $b^2 - 4ac$."), (n(1), "tangent-count", "One common point would need $b^2 - 4ac = 0$."), (n(2), "tangent-count", "Two common points would need a positive $b^2 - 4ac$."), (n(3), "arith", "A quadratic equation has at most two solutions."), (n(4), "arith", "A quadratic equation has at most two solutions.")]
    return E(two(f"y = {pol(*f)}", f"y = {lin(*g)}") + "How many real solutions $(x,\\ y)$ does the system have?",
             n(c), [w for w in bad if w[0] != n(c)],
             f"Set the right sides equal: ${pol(*h)} = 0$. Here $b^2 - 4ac = {rat(h[1]**2)} - {br(4*h[0]*h[2])} = {rat(d)}$. {say}",
             "Set the right sides equal, move everything to one side and work out $b^2 - 4ac$.", [f"Eq(Poly({py(*h)}, x).count_roots(), {c})"])


@G.kind("figure", 2, [((-1, 2, 3), 1, 4, "exactly two solutions", "<"), ((1, 4, 1), -2, -3, "exactly two solutions", ">"), ((-1, 4, 1), 2, 5, "no solution", ">")])
def _(f, h, v, what, op):
    assert ev(f, h) == v and 2 * f[0] * h + f[1] == 0
    up = f[0] > 0
    flip = {"<": ">", ">": "<"}[op]
    return E(f"The figure shows the graph of $y = f(x)$, where $f$ is a quadratic function. For what values of the constant $k$ does the system $y = f(x)$, $y = k$ have {what}? Write an inequality.",
             f"$k {op} {v}$", [(f"$k {flip} {v}$", "wrong-direction", "Draw one such line and count the points where it meets the parabola."), (f"$k {'\\\\le' if op == '<' else '\\\\ge'} {v}$".replace("\\\\", "\\"), "boundary"), (f"$k {op} {h}$", "misread", "That is the $x$-coordinate of the vertex. A line $y = k$ is horizontal, so its height matters."), (f"$k {op} {f[2]}$", "misread", "That is where the parabola meets the $y$-axis. Look at the vertex.")],
             f"The line $y = k$ is horizontal. The {'lowest' if up else 'highest'} point of the parabola is its vertex {P2(h, v)}. The line meets the parabola twice when $k {'>' if up else '<'} {v}$, once when $k = {v}$, and never when $k {'<' if up else '>'} {v}$. So $k {op} {v}$.",
             "Imagine a horizontal line that moves up and down. When does the number of common points change?", [f"Eq(Poly({py(*f)} - ({v} {'+' if op == '>' else '-'} 1), x).count_roots(), {0 if what[0] == 'n' else 2})", f"Eq(Poly({py(*f)} - ({v} {'-' if op == '>' else '+'} 1), x).count_roots(), {2 if what[0] == 'n' else 0})", f"Eq(Poly({py(*f)} - ({v}), x).discriminant(), 0)"], fig=plane(**GR, paths=gq(f)))


@G.kind("reverse", 2, [((1, -4, 11), 2), ((1, 8, 10), 2), ((-1, 2, 3), -2)])
def _(f, m):
    a, b = f[0], f[1] - m
    c = Q(f[2]) - Q(b * b, 4 * a)
    x = Q(-b, 2 * a)
    q = pol(a, b, 0)
    return E(two(f"y = {pol(*f)}", f"y = {lin(m, 0)} + c") + "In the system, $c$ is a constant. For what value of $c$ does the line touch the parabola at exactly one point?",
             n(c), [(n(-c), "discriminant-sign"), (n(f[2]), "one-equation", "With this value the line and the parabola meet the $y$-axis at the same point, but they meet again elsewhere."), (n(x), "not-finished", "That is the $x$-coordinate of the common point."), (n(ev(f, x)), "not-finished", "That is the $y$-coordinate of the common point."), (n(c + 1), "arith")],
             f"Set the right sides equal: ${q} + ({f[2]} - c) = 0$. Exactly one solution needs $b^2 - 4ac = 0$: ${b*b} - 4 \\cdot {br(a)} \\cdot ({f[2]} - c) = 0$, so $c = {rat(c)}$. The line touches the parabola at $x = {rat(x)}$.",
             "One common point means that the quadratic equation has one solution. What must $b^2 - 4ac$ be?", [f"Eq(Poly({py(*f)} - ({m}*x + {S(c)}), x).discriminant(), 0)"])


@G.kind("reverse", 3, [((1, 0, 9), 0), ((1, 2, 5), 1), ((1, -1, 4), 0)])
def _(f, c):
    b, e = f[1], f[2] - c
    r = int(math.isqrt(4 * e))
    assert r * r == 4 * e
    hi, lo = b + r, b - r
    ln = "kx" + (f" + {c}" if c else "")
    mid = "-kx" if b == 0 else f"+ ({b} - k)x"
    return E(two(f"y = {pol(*f)}", f"y = {ln}") + "In the system, $k$ is a constant. The system has exactly one solution. What are all possible values of $k$?",
             lst(lo, hi), [(n(hi), "not-finished", "There is a second value. A square equal to a positive number gives two cases."), (n(lo), "not-finished", "There is a second value. A square equal to a positive number gives two cases."), (lst(Q(lo, 2), Q(hi, 2)), "other-variable", "These are the $x$-coordinates of the common points, not the values of $k$.") if b == 0 else (lst(-hi, -lo), "sign", "Check the sign of $k$ in the $x$ term."), (n(4 * e), "not-finished", "That is the value of the square, not of $k$.")],
             f"Set the right sides equal: ${'x^2 - kx' if b == 0 else f'x^2 + ({b} - k)x'} + {e} = 0$. Exactly one solution needs ${'k^2' if b == 0 else f'({b} - k)^2'} - 4 \\cdot {e} = 0$. So ${'k' if b == 0 else f'{b} - k'}$ is ${r}$ or ${-r}${'' if b == 0 else f', and $k = {lo}$ or $k = {hi}$'}.",
             "Set $b^2 - 4ac$ equal to $0$ and solve for $k$. How many values are there?", [roots(f"({b} - k)**2 - 4*{e}", lo, hi, x="k"), f"Eq(discriminant({py(*f)} - k*x - {c}, x), expand(({b} - k)**2 - 4*{e}))"])


@G.kind("reverse", 3, [((4, 1), (-2, -2), 3), ((-5, 9), (3, 1), 2), ((2, -1), (-4, 8), -1)])
def _(f, g, a):
    b, c = f[0] - g[0], f[1] - g[1]
    assert Q(b * b, 4 * c) == a
    return E(two(f"y = ax^2 {'-' if f[0] < 0 else '+'} {lin(abs(f[0]), f[1])}", f"y = {lin(*g)}") + "In the system, $a$ is a constant that is not $0$. For what value of $a$ does the system have exactly one solution?",
             n(a), [(n(-a), "discriminant-sign"), (n(4 * a), "not-divided", "The factor $4$ in $b^2 - 4ac$ was forgotten."), (n(Q(b * b, 4 * f[1])), "one-equation", "The constant of the line was left out."), (n(Q(f[0] ** 2, 4 * c)), "one-equation", "The $x$ term of the line was left out."), (n(b * b), "not-finished", "That is $b^2$. It must equal $4ac$.")],
             f"Set the right sides equal: $ax^2 {'-' if b < 0 else '+'} {lin(abs(b), c)} = 0$. Exactly one solution needs ${b*b} - 4a \\cdot {br(c)} = 0$, so $a = {a}$.",
             "Move everything to one side, then set $b^2 - 4ac$ equal to $0$.", [f"Eq(Poly(({a})*x**2 + ({f[0]})*x + ({f[1]}) - {py(*g)}, x).discriminant(), 0)", roots(f"discriminant(a*x**2 + ({f[0]})*x + ({f[1]}) - {py(*g)}, x)", a, x="a")])


@G.kind("reverse", 3, [("y = x^2 + 2x + 5", "y = 4x + k", "no real solution", "x^2 - 2x + (5 - k) = 0", "4 - 4(5 - k)", "<", "<", 4, "x**2 + 2*x + 5 - 4*x - k"), ("y = x^2 - 6x + k", "y = -2x + 3", "two real solutions", "x^2 - 4x + (k - 3) = 0", "16 - 4(k - 3)", ">", "<", 7, "x**2 - 6*x + k + 2*x - 3"), ("y = -x^2 + 4x - 1", "y = k - 2x", "no real solution", "x^2 - 6x + (k + 1) = 0", "36 - 4(k + 1)", "<", ">", 8, "-x**2 + 4*x - 1 - k + 2*x")])
def _(s, t, what, h, disc, op, out, v, e):
    flip = {"<": ">", ">": "<"}[out]
    want = 0 if what[0] == "n" else 2
    d = 1 if out == ">" else -1
    return E(two(s, t) + f"In the system, $k$ is a constant. For what values of $k$ does the system have {what}? Write an inequality.",
             f"$k {out} {v}$", [(f"$k {flip} {v}$", "wrong-direction"), (f"$k {out} {-v}$", "discriminant-sign"), (f"$k \\{'le' if out == '<' else 'ge'} {v}$", "boundary"), (f"$k = {v}$", "tangent-count", "At this value there is exactly one solution.")],
             f"Set the right sides equal: ${h}$. The condition is ${disc} {op} 0$, which gives $k {out} {v}$.",
             f"What sign must $b^2 - 4ac$ have if there {'is no real solution' if want == 0 else 'are two real solutions'}?", [f"Eq(Poly(({e}).subs(k, {v + d}), x).count_roots(), {want})", f"Eq(Poly(({e}).subs(k, {v - d}), x).count_roots(), {2 - want})", roots(f"discriminant({e}, x)", v, x="k")])


@G.kind("find-the-mistake", 3, [((1, 6, 7), 2, "Yusuf"), ((1, -3, 10), 5, "Elena"), ((1, 1, 9), -1, "Dorj")])
def _(f, m, who):
    b, e = f[1] - m, f[2]
    c = Q(4 * e - b * b, 4)
    x = Q(-b, 2)
    return E(two(f"y = {pol(*f)}", f"y = {lin(m, 0)} + c") + f"To find the constant $c$ for which the system has exactly one solution, {who} writes ${pol(1, b, 0)} + ({e} - c) = 0$ and then ${b*b} - {4*e} - 4c = 0$. The second equation has a mistake. What is the correct value of $c$?",
             n(c), [(n(-c), "discriminant-sign", f"This is what the wrong equation gives. In $-4({e} - c)$ the minus sign changes both terms."), (n(4 * c), "not-divided"), (n(x), "not-finished", "That is the $x$-coordinate of the common point."), (n(e), "arith", f"With this value the constant term is $0$, and there are two solutions."), (n(c + 1), "arith")],
             f"$-4({e} - c) = -{4*e} + 4c$, so the equation is ${b*b} - {4*e} + 4c = 0$. Then $4c = {rat(4*c)}$ and $c = {rat(c)}$.",
             f"Open the brackets in $-4({e} - c)$ carefully.", [f"Eq(Poly({py(*f)} - ({m})*x - {S(c)}, x).discriminant(), 0)"])


@G.kind("reverse", 3, [((1, -2), (-1, 6, -1), 7), ((1, 3), (-1, -1, 4), 6), ((2, 0), (-1, 6, 1), 4)])
def _(f, g, c):
    a, b, e = f[0] - g[0], f[1] - g[1], -g[2]
    assert b * b == 4 * a * (c + e)
    con = f"c {'+' if e > 0 else '-'} {abs(e)}"
    return E(two(f"y = {pol(*f, 0)} + c", f"y = {pol(*g)}") + "In the system, $c$ is a constant. The two parabolas have exactly one common point. What is the value of $c$?",
             n(c), [(n(-c), "discriminant-sign"), (n(c + e), "not-finished", f"That is the value of ${con}$."), (n(Q(-b, 2 * a)), "not-finished", "That is the $x$-coordinate of the common point."), (n(g[2]), "one-equation", "With this value the parabolas meet at $x = 0$, but also at another point."), (n(b * b), "not-finished", "That is $b^2$, only one part of $b^2 - 4ac$.")],
             f"Set the right sides equal and move everything to the left: ${pol(a, b, 0)} + ({con}) = 0$. Exactly one solution needs ${b*b} - {4*a}({con}) = 0$, so ${con} = {c+e}$ and $c = {c}$.",
             "Two curves are solved in the same way as a line and a curve: set the right sides equal.", [f"Eq(Poly({py(*f, 0)} + {c} - {py(*g)}, x).discriminant(), 0)"])


@G.kind("multi-step", 4, [(25, -5, 4, -5, 3), (13, -7, 2, -3, 4), (25, 5, 5, -6, 1)])
def _(r2, k, y1, y2, c):
    v = [y1 - k, y2 - k]
    assert y1 * y1 + v[0] == r2 and y2 * y2 + v[1] == r2 and sum(2 if t > 0 else 1 if t == 0 else 0 for t in v) == c
    say = lambda y, t: f"$y = {y}$ gives $x^2 = {t}$, which is {'two points' if t > 0 else 'one point' if t == 0 else 'no point'}"
    return E(two(f"x^2 + y^2 = {r2}", f"y = {pol(1, 0, k)}") + "How many real solutions $(x,\\ y)$ does the system have?",
             n(c), [(n(2), "not-finished", "That is how many values of $y$ the quadratic equation has. Now find $x$ for each of them."), (n(4), "not-finished", "Not every value of $y$ gives two values of $x$."), (n(3), "arith", "Check how many values of $x$ belong to each value of $y$."), (n(1), "arith", "Check both values of $y$."), (n(0), "arith", "Draw both graphs. They do meet.")],
             f"From the second equation $x^2 = {lin(1, -k, 'y')}$. Substitute: ${pol(1, 1, -k-r2, x='y')} = 0$, so $y = {y1}$ or $y = {y2}$. {say(y1, v[0])}. {say(y2, v[1])}. In total there {'is' if c == 1 else 'are'} ${c}$.",
             "Replace $x^2$, not $y$. Then find how many values of $x$ belong to each $y$.", [f"Eq(Poly(x**2 + (x**2 + ({k}))**2 - {r2}, x).count_roots(), {c})"])


# ---------------------------------------------------------------- F
H = Part("F", 2, "Curves and lines in real situations",
         "Write one equation for each fact, then decide which solutions make sense.",
         "Model a situation with a linear and a nonlinear equation.",
         "Define the variables, write both equations, solve, and check the answer against the story.")


@H.kind("modelling", 2, [(30, 5, 0, 0, 5), (30, 5, 20, 1, 4), (35, 5, 25, 1, 5)])
def _(v, m, b, t1, t2):
    st = "is on the ground" if b == 0 else f"is at a height of ${b}$ m"
    return E(f"A ball is thrown up, and its height after $t$ seconds is $h = -5t^2 + {v}t$ meters. At $t = 0$ a drone {st}, and it goes straight up at ${m}$ meters per second. For how many seconds is the ball higher than the drone?",
             n(t2 - t1), [(n(t2) if t1 else n(Q(v, 5)), "not-finished", "That is the time of the second meeting, not the time between the meetings." if t1 else "That is how long the ball is in the air."), (n(Q(v, 5)) if t1 else n(Q(v, 10)), "one-equation", "That is how long the ball is in the air." if t1 else "That is the time when the ball is highest."), (n(m * t2 + b), "other-variable", "That is a height, not a time."), (n(t1 + t2 + 1), "arith")],
             f"The drone's height is $h = {lin(m, b, 't')}$. Equal heights: $-5t^2 + {v}t = {lin(m, b, 't')}$, so ${pol(1, Q(m-v, 5), Q(b, 5), x='t')} = 0$ and $t = {t1}$ or $t = {t2}$. Between these times the ball is higher, so the answer is ${t2} - {t1} = {t2-t1}$ seconds.",
             "At what times are the two heights equal?", [roots(f"-5*t**2 + {v}*t - {m}*t - {b}", t1, t2, x="t"), f"Eq(({-5}*t**2 + {v}*t - {m}*t - {b} > 0).subs(t, 2), True)"])


@H.kind("modelling", 2, [(4, 9, 5), (3, 12, 9), (9, 10, 6)])
def _(d, top, h):
    x = math.isqrt(d * (top - h))
    assert x * x == d * (top - h)
    w = 2 * math.sqrt(d * top)
    return E(f"The arch of a tunnel has the shape of the graph of $y = {top} - {F('x^2', d)}$, where $x$ and $y$ are in meters and the ground is $y = 0$. A straight horizontal bar connects two points of the arch at a height of ${h}$ meters. How long is the bar, in meters?",
             n(2 * x), [(n(x), "half-only"), (n(x * x), "not-finished", "That is the value of $x^2$."), (n(top - h), "arith", "That is the distance from the bar to the top of the arch."), (n(2 * x * x), "arith", "The square root was forgotten.")],
             f"At the bar $y = {h}$, so ${F('x^2', d)} = {top} - {h} = {top-h}$ and $x^2 = {x*x}$. The ends are at $x = {-x}$ and $x = {x}$, so the bar is ${2*x}$ meters long.",
             f"The bar lies on the line $y = {h}$. Where does this line meet the arch?", [roots(f"{top} - x**2/{d} - {h}", -x, x), f"Eq({x} - ({-x}), {2*x})"])


@H.kind("modelling", 3, [(40, 150, 20, 10, 30), (34, 140, 18, 14, 20), (50, 300, 25, 20, 30)])
def _(L, A_, W, y, z):
    x, x2 = Q(A_, y), Q(A_, z)
    assert y < W < z and 2 * x + y == L and 2 * x2 + z == L
    return E(f"A rectangular garden lies along a wall that is ${W}$ m long. A fence of ${L}$ m closes the other three sides, and the area is ${A_}$ square meters. The side along the wall is not longer than the wall. How long is this side, in meters?",
             n(y), [(n(z), "other-solution", f"This side would be longer than the wall, which is only ${W}$ m."), (n(x), "other-variable", "That is the side that goes away from the wall."), (n(x2), "other-variable", "That is the other side, in the case that does not fit the wall."), (n(W), "arith", "That is the length of the whole wall.")],
             f"Let $y$ be the side along the wall and $x$ the other side. Then $2x + y = {L}$ and $xy = {A_}$. Substituting $y = {L} - 2x$ gives $x = {x}$ or $x = {x2}$, so $y = {y}$ or $y = {z}$. Only $y = {y}$ fits the wall.",
             "Only three sides have a fence. Write one equation for the fence and one for the area.", [roots(f"x*({L} - 2*x) - {A_}", x, x2), f"Eq({L} - 2*{x}, {y})", f"{y} <= {W}", f"{z} > {W}"])


@H.kind("figure", 3, [("A workshop makes $n$ chairs in a month.", "chairs", 60, 10, 400, 10, 40, (0, 60), (0, 1000), 100), ("A studio prints $n$ posters in a week.", "posters", 50, 10, 300, 10, 30, (0, 50), (0, 700), 100), ("A bakery makes $n$ cakes in a month.", "cakes", 100, 20, 1200, 20, 60, (0, 100), (0, 2800), 400)])
def _(st, w, v, m, b, r, q, X, Y, ys):
    assert all(v * t - t * t == m * t + b and (m * t + b) % ys == 0 for t in (r, q))
    return E(f"{st} The curve in the figure shows the income and the line shows the cost, both in dollars. For how many whole numbers $n$ is the income greater than the cost?",
             n(q - r - 1), [(n(q - r), "ends-counted", f"At one of the ends the income only equals the cost. Count the numbers strictly between ${r}$ and ${q}$."), (n(q - r + 1), "ends-counted", f"At $n = {r}$ and $n = {q}$ the income only equals the cost."), (n(q), "not-finished", "That is only the larger of the two points where income and cost are equal."), (n(Q(r + q, 2)), "arith", "That is the middle between the two crossing points.")],
             f"Income and cost are equal at $n = {r}$ and $n = {q}$. Between them the curve is above the line. The whole numbers from ${r+1}$ to ${q-1}$ all work, and there are ${q-1} - {r+1} + 1 = {q-r-1}$ of them.",
             "Where do the graphs cross? Is there a profit exactly at a crossing point?", [f"Eq(solveset({v}*j - j**2 - ({m}*j + {b}) > 0, j, Reals), Interval.open({r}, {q}))", f"Eq(Sum(1, (j, {r} + 1, {q} - 1)).doit(), {q-r-1})"],
             fig=plane(x=X, y=Y, data=True, xStep=10, yStep=ys, xLabel=f"Number of {w}", yLabel="Dollars", lines=[(m, b)], paths=curve(lambda t: v * t - t * t, X, Y)))


@H.kind("figure", 3, [(13, 30, 5, 12), (17, 40, 8, 15), (10, 24, 6, 8)])
def _(c, p, a, b):
    assert a * a + b * b == c * c and a + b + c == p
    s = p - c
    k = 4.0 / b
    return E(f"The longest side of the right triangle in the figure is ${c}$ cm, and the perimeter of the triangle is ${p}$ cm. What is the area of the triangle, in square centimeters?",
             n(Q(a * b, 2)), [(n(a * b), "not-finished", "That is the product of the two shorter sides. The area is half of it."), (n(2 * a * b), "not-finished", f"That is ${s}^2 - {c}^2$. It equals $2xy$, which is four times the area."), (n(s), "not-finished", "That is the sum of the two shorter sides."), (n(Q(s * s, 8)), "arith", "The two shorter sides are not equal.")],
             f"Let the shorter sides be $x$ and $y$. Then $x + y = {p} - {c} = {s}$ and $x^2 + y^2 = {c*c}$. Since $(x + y)^2 = x^2 + 2xy + y^2$, we get $2xy = {s*s} - {c*c} = {2*a*b}$. The area is $\\frac{{xy}}{{2}} = {rat(Q(a*b, 2))}$.",
             "You know $x + y$ and $x^2 + y^2$. How is $xy$ connected with them?", [f"Eq(FiniteSet(*solve(resultant(x**2 + ({s} - x)**2 - {c*c}, v - x*({s} - x)/2, x), v)), FiniteSet({S(Q(a*b, 2))}))"],
             fig=geo_fig({"A": (0, 0), "B": (4, 0), "C": (0, k * a)}, [seg("A", "B", "y"), seg("B", "C", f"{c} cm"), seg("C", "A", "x"), {"kind": "angle", "at": "A", "from": "B", "to": "C", "right": True}], height=150))


@H.kind("figure", 4, [(25, (3, 4, 100), (0, 25), (24, 7), 30), (25, (4, -3, 75), (0, -25), (24, 7), 40), (50, (4, 3, 150), (0, 50), (48, -14), 80)])
def _(r, l, p, q, d):
    a, b, c = l
    assert all(a * t[0] + b * t[1] == c and t[0] ** 2 + t[1] ** 2 == r * r for t in (p, q)) and (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 == d * d
    g = 3.0 / r
    T = lambda t: (t[0] * g, t[1] * g)
    e = lambda k: (T(p)[0] + (T(q)[0] - T(p)[0]) * k, T(p)[1] + (T(q)[1] - T(p)[1]) * k)
    s = f"{a}x {'-' if b < 0 else '+'} {abs(b)}y = {c}"
    return E(f"A radio station stands at the point $(0,\\ 0)$ of a map, where one unit is $1$ km. Its signal reaches all points up to ${r}$ km away. A straight road follows the line ${s}$. How many kilometers of the road does the signal reach?",
             n(d), [(n(2 * r), "arith", "That is the diameter. The road does not pass through the station."), (n(Q(d, 2)), "half-only"), (n(abs(p[0] - q[0])), "not-finished", "That is only the change in $x$ between the two points."), (n(abs(p[1] - q[1])), "not-finished", "That is only the change in $y$ between the two points.")],
             f"The edge of the area is $x^2 + y^2 = {r*r}$. Together with ${s}$ this gives the points {P2(*p)} and {P2(*q)}. The distance between them is $\\sqrt{{{abs(p[0]-q[0])}^2 + {abs(p[1]-q[1])}^2}} = {d}$ km. A graph of both equations shows the two points quickly.",
             "The edge of the area is a circle. Find the two points where the road crosses it.", [f"Eq(FiniteSet(*solve([x**2 + y**2 - {r*r}, {a}*x + ({b})*y - {c}], [x, y])), FiniteSet(({p[0]}, {p[1]}), ({q[0]}, {q[1]})))", f"Eq(sqrt(({p[0]} - ({q[0]}))**2 + ({p[1]} - ({q[1]}))**2), {d})"],
             fig=geo_fig({"O": (0, 0), "P": e(-0.2), "Q": e(1.2)}, [circle("O", 3), seg("P", "Q")], show=("O",), height=170))


# ---------------------------------------------------------------- G
K = Part("G", 3, "Constants and other curves",
         "Every system here becomes a short equation once its structure is seen.",
         "Find unknown constants and solve systems with exponential, radical and absolute value equations.",
         "Rewrite the equations so that they can be compared, and check every solution in both of them.")


@K.kind("reverse", 3, [((2, 1), -1, 4), ((-1, 2), -3, 1), ((3, -4), 2, 5)])
def _(g, r, q):
    h = (1, -(r + q), r * q)
    b, c = h[1] + g[0], h[2] + g[1]
    return E(f"In the $xy$-plane, the parabola $y = x^2 + bx + c$ and the line $y = {lin(*g)}$ meet at two points, with $x = {r}$ and $x = {q}$. Here $b$ and $c$ are constants. What is the ordered pair $(b,\\ c)$?",
             P2(b, c), [(P2(h[1], h[2]), "not-finished", "These are the coefficients after the line is subtracted. Add the line back."), (P2(h[1] - g[0], h[2] - g[1]), "sign", "The line must be added to the product of the factors, not subtracted."), (P2(-h[1] + g[0], c), "sign", f"Check the sign of the $x$ term in ${fac(r, q)}$."), (P2(c, b), "swap-xy", "The two numbers are in the wrong order. Write $b$ first.")],
             f"The difference of the two right sides is $0$ at $x = {r}$ and $x = {q}$, so $x^2 + bx + c - ({lin(*g)}) = {fac(r, q)} = {pol(*h)}$. Adding the line back gives $x^2 + bx + c = {pol(1, b, c)}$.",
             "What are the factors of $x^2 + bx + c$ minus the line?", [roots(f"{py(1, b, c)} - {py(*g)}", r, q)])


@K.kind("figure", 3, [((1, -4, 2), (2, 9), -1, 7), ((1, 2, -3), (-1, 15), -6, 3), ((-1, 0, 4), (-1, -16), -4, 5)])
def _(f, g, r, q):
    h = less(f, g)
    if h[0] < 0:
        h = [-t for t in h]
    vx = Q(-f[1], 2 * f[0])
    vy = ev(f, vx)
    assert all(abs(ev(f, t)) > 6 for t in (r, q))
    sq = lin(1, -vx)
    form = f"y = {'-' if f[0] < 0 else ''}{'x^2' if vx == 0 else f'({sq})^2'} {'-' if vy < 0 else '+'} {abs(vy)}"
    return E(f"The figure shows a parabola with equation $y = {'-' if f[0] < 0 else ''}x^2 + bx + c$. The line $y = {lin(*g)}$ meets this parabola at two points outside the grid. What are the $x$-coordinates of these two points?",
             lst(r, q), [(lst(-q, -r), "sign", "Check the signs after factoring."), (n(q), "not-finished", "There are two such points."), (n(r), "not-finished", "There are two such points."), (lst(*sorted((ev(g, r), ev(g, q)))), "other-variable", "These are the $y$-coordinates.")],
             f"The vertex is {P2(vx, vy)}, so the parabola is ${form}${'' if vx == 0 else f', which is $y = {pol(*f)}$'}. Setting this equal to ${lin(*g)}$ gives ${pol(*h)} = 0$, so $x = {r}$ or $x = {q}$.",
             "Read the vertex and write the equation of the parabola first.", [roots(f"{py(*f)} - {py(*g)}", r, q)], fig=plane(**GR, paths=gq(f)))


@K.kind("multi-step", 3, [(4, "2^{x + 3}", 2, 2, 1, 3, 3), (9, "3^{x + 2}", 3, 2, 1, 2, 2), (8, "4^{x + 1}", 2, 3, 2, 2, 2)])
def _(B_, s, b, u, w, k, x):
    y = B_ ** x
    rhs = lin(w, k)
    e = {4: "2**(x + 3)", 9: "3**(x + 2)", 8: "4**(x + 1)"}[B_]
    return E(two(f"y = {B_}^x", f"y = {s}") + "What is the solution $(x,\\ y)$ of the system?",
             P2(x, y), [(P2(y, x), "swap-xy"), (P2(x, B_ * x), "arith", f"The value of ${B_}^x$ is a power, not a product."), (P2(k + 1, B_ ** (k + 1)), "one-equation", "This point is on the first graph only. Compare the exponents again."), (P2(x, y // B_), "arith", "Check the value of the power.")],
             f"Write both sides as powers of ${b}$: ${B_}^x = {b}^{{{u}x}}$" + (f" and ${s} = {b}^{{{rhs}}}$" if B_ == 8 else "") + f". The exponents must be equal: ${u}x = {rhs}$, so $x = {x}$. Then $y = {B_}^{x} = {y}$.",
             f"Write ${B_}$" + (" and $4$" if B_ == 8 else "") + f" as {'powers' if B_ == 8 else 'a power'} of ${b}$.", [f"Eq(({B_}**x).subs(x, {x}), {y})", f"Eq(({e}).subs(x, {x}), {y})", f"Eq(solve({u}*x - ({rhs.replace('2x', '2*x')}), x)[0], {x})"])


@K.kind("find-the-mistake", 3, [((1, 10), (1, -2), 6, -1, "Tara"), ((3, 1), (1, -3), 8, 1, "Hugo"), ((1, 7), (1, -5), 9, 2, "Zoya")])
def _(f, g, r, q, who):
    h = (1, 2 * g[1] - f[0], g[1] ** 2 - f[1])
    y = ev(g, r)
    assert y * y == ev(f, r) and y > 0 and ev(g, q) < 0
    s = R(lin(*f))
    return E(two(f"y = {s}", f"y = {lin(*g)}") + f"{who} squares both sides of ${s} = {lin(*g)}$, gets $x = {r}$ and $x = {q}$, and says that the system has two solutions. In fact it has only one. What is this solution $(x,\\ y)$?",
             P2(r, y), [(P2(q, ev(g, q)), "extraneous", "A square root is never negative, so this point is not on the first graph."), (P2(q, -ev(g, q)), "extraneous", "This point is on the first graph but not on the line."), (P2(r, -y), "sign", "A square root is never negative."), (P2(y, r), "swap-xy")],
             f"At $x = {q}$ the line gives $y = {rat(ev(g, q))}$, but a square root cannot be negative. At $x = {r}$ both equations give $y = {rat(y)}$. The only solution is {P2(r, y)}.",
             "Put each value of $x$ into both original equations.", [f"Eq(FiniteSet(*solve(sqrt({py(*f)}) - {py(*g)}, x)), FiniteSet({r}))", roots(py(*h), r, q), f"Eq({py(*g)}.subs(x, {r}), {S(y)})"])


@K.kind("multi-step", 3, [((1, 1, 25), (1, -1, 7), 4, 3), ((2, 1, 66), (1, -1, 9), 5, 4), ((1, 1, 40), (1, -4, 20), 6, 2)])
def _(p, q, x, y):
    e = lambda t: f"{'' if t[0] == 1 else t[0]}x^2 {'-' if t[1] < 0 else '+'} {'' if abs(t[1]) == 1 else abs(t[1])}y^2 = {t[2]}"
    return E(two(e(p), e(q)) + "What is the greatest possible value of $x + y$ for a solution $(x,\\ y)$ of the system?",
             n(x + y), [(n(x * x + y * y), "not-finished", "That is $x^2 + y^2$, not $x + y$."), (n(x), "not-finished", "That is only the greatest value of $x$."), (n(x - y), "sign", "Choose the signs of $x$ and $y$ so that the sum is as large as possible."), (n(-x - y), "sign", "That is the least possible value.")],
             f"Treat $x^2$ and $y^2$ as the unknowns of a linear system: $x^2 = {x*x}$ and $y^2 = {y*y}$. So $x$ is ${x}$ or ${-x}$, and $y$ is ${y}$ or ${-y}$. The greatest sum is ${x} + {y} = {x+y}$.",
             "Both equations are linear in $x^2$ and $y^2$. Find these two values first.", [f"Eq((sqrt(u) + sqrt(v)).subs(solve([{p[0]}*u + ({p[1]})*v - {p[2]}, {q[0]}*u + ({q[1]})*v - {q[2]}], [u, v], dict=True)[0]), {x+y})"])


@K.kind("figure", 4, [(1, 3, 0, Q(1, 2), 3, (0, 3), (12, 9)), (1, -1, -2, Q(1, 2), 3, (-4, 1), (8, 7)), (-1, 1, 4, Q(1, 2), -1, (4, 1), (-8, -5))])
def _(a, h, k, m, b, p, q):
    f = lambda t: a * abs(Q(t) - h) + k
    assert all(f(t[0]) == t[1] == m * t[0] + b for t in (p, q)) and max(abs(q[0]), abs(q[1])) > 6
    ins = lin(1, -h)
    s = f"{'-' if a < 0 else ''}|{ins}|" + (f" {'-' if k < 0 else '+'} {abs(k)}" if k else "")
    side = q[0] > h
    br_ = lin(a, k - a * h) if side else lin(-a, k + a * h)
    e = f"({a}*Abs(x - ({h})) + ({k}))"
    return E(f"The figure shows the graphs of $y = {s}$ and $y = {lin(m, b)}$. One of the two solutions of the system can be seen in the figure. What is the other solution $(x,\\ y)$?",
             P2(*q), [(P2(*p), "other-solution", "This is the solution that can be seen in the figure."), (P2(q[1], q[0]), "swap-xy"), (P2(-q[0], q[1]), "sign"), (P2(q[0], -q[1]), "sign"), (P2(h, k), "one-equation", "This is the corner of the first graph.")],
             f"The other point lies on the {'right' if side else 'left'} branch, where ${s} = {br_}$. Then ${br_} = {lin(m, b)}$ gives $x = {q[0]}$ and $y = {q[1]}$. A graph with a larger window shows this point too.",
             f"On the {'right' if side else 'left'} side of its corner the first graph is a straight line. What is the equation of that line?", [f"Eq({e}.subs(x, {q[0]}), {q[1]})", f"Eq({S(m)}*({q[0]}) + ({b}), {q[1]})", f"Eq({e}.subs(x, {p[0]}), {S(m)}*({p[0]}) + ({b}))"],
             fig=plane(**GR, lines=[(m, b)], paths=curve(lambda t: a * abs(t - h) + k, (-6, 6), (-6, 6), 120)))


@K.kind("multi-step", 4, [((1, 2), -1, 2), ((2, 3), -1, 3), ((1, 6), -2, 3)])
def _(g, r, q):
    c = g[1]
    a = Q(c * (q - r), 2)
    p1, p2 = (r, r * r), (q, q * q)
    return E(f"In the $xy$-plane, the line $y = {lin(*g)}$ meets the parabola $y = x^2$ at points $A$ and $B$. What is the area of the triangle with vertices $A$, $B$ and $(0,\\ 0)$?",
             n(a), [(n(2 * a), "not-finished", "The factor $\\frac{1}{2}$ was forgotten."), (n(Q(c * q, 2)), "half-only", "That is only the part of the triangle to the right of the $y$-axis."), (n(Q(-c * r, 2)), "half-only", "That is only the part of the triangle to the left of the $y$-axis."), (n(c * q * q), "arith")],
             f"From $x^2 = {lin(*g)}$ we get {P2(*p1)} and {P2(*p2)}. The $y$-axis cuts the triangle into two parts with the common side from $(0,\\ 0)$ to $(0,\\ {c})$, of length ${c}$. Their heights are ${-r}$ and ${q}$, so the area is $\\frac{{1}}{{2}} \\cdot {c} \\cdot ({-r} + {q}) = {rat(a)}$.",
             f"The line meets the $y$-axis at $(0,\\ {c})$. Use the $y$-axis to cut the triangle into two parts.", [roots(f"x**2 - {py(*g)}", r, q), f"Eq(Abs(({p1[0]})*({p2[1]}) - ({p2[0]})*({p1[1]}))/2, {S(a)})"])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, "Challenge",
          "Each problem needs an idea before any calculation.",
          "Combine the ideas of the unit in unfamiliar problems.",
          "Ask what the condition says about the graphs, and use sums, products and squares.")


@X_.kind("reverse", 5, [(20, 10, 2), (10, 10, 3), (18, 6, 1)])
def _(r2, b, k):
    assert b * b == r2 * (1 + k * k)
    return E(two(f"x^2 + y^2 = {r2}", f"y = kx + {b}") + "In the system, $k$ is a positive constant. The system has exactly one solution. What is the value of $k$?",
             n(k), [(n(k * k), "not-finished", "That is the value of $k^2$.") if k > 1 else (n(b), "not-finished", "That is the $y$-coordinate of the point where the line meets the $y$-axis."), (n(Q(b * b, r2)), "not-finished", "That is the value of $k^2 + 1$."), (n(-k), "sign", "The question asks for a positive $k$."), (n(Q(b * b - r2, 4)), "arith"), (n(k + 5), "arith")],
             f"Substitute and expand: $(k^2 + 1)x^2 + {2*b}kx + {b*b-r2} = 0$. Exactly one solution needs $({2*b}k)^2 - 4(k^2 + 1) \\cdot {b*b-r2} = 0$. This gives ${4*r2}k^2 = {4*(b*b-r2)}$, so $k^2 = {k*k}$ and $k = {k}$.",
             "Substitute the line into the circle. The coefficients contain $k$, but $b^2 - 4ac$ works as usual.", [roots(f"discriminant(x**2 + (k*x + {b})**2 - {r2}, x)", -k, k, x="k")])


@X_.kind("multi-step", 5, [((1, 0, 0), 4, 4), ((1, 0, 0), 9, 6), ((1, 0, 1), 2, 2)])
def _(f, c, d):
    e = c - f[2]
    return E(f"For every value of the constant $k$, the line $y = kx + {c}$ meets the parabola $y = {pol(*f)}$ at two points. What is the smallest possible difference between the $x$-coordinates of these two points?",
             n(d), [(n(Q(d, 2)), "half-only", "That is the distance from the $y$-axis to one of the points."), (n(4 * e), "not-finished", "That is the square of the difference."), (n(0), "arith", "The difference is $0$ only if the line touches the parabola. That never happens here."), (n(c + 5), "arith")],
             f"The equation is $x^2 - kx - {e} = 0$, so $x = \\frac{{k \\pm \\sqrt{{k^2 + {4*e}}}}}{{2}}$. The difference of the two values is $\\sqrt{{k^2 + {4*e}}}$. It is smallest when $k = 0$, and then it is $\\sqrt{{{4*e}}} = {d}$.",
             "Write both solutions with the quadratic formula and subtract them.", [f"Eq(minimum(sqrt(discriminant({py(*f)} - k*x - {c}, x)), k, Reals), {d})"])


@X_.kind("reverse", 5, [((1, 0, -9), 9), ((1, -4, 0), 4), ((1, 2, -15), 16)])
def _(f, k):
    x = Q(-f[1], 2)
    v = ev(f, x)
    assert v == -k
    rs = sorted([x - math.isqrt(k), x + math.isqrt(k)])
    return E(two(f"y = |{pol(*f)}|", "y = k") + "In the system, $k$ is a constant. The system has exactly three solutions. What is the value of $k$?",
             n(k), [(n(-k), "sign", "An absolute value is never negative."), (n(0), "arith", "With $k = 0$ there are only two solutions."), (n(x) if x and x != k else n(rs[1]), "not-finished", "That is an $x$-coordinate, not the height of the line."), (n(k + 1), "arith", "A line this high meets the graph only twice."), (n(k - 1), "arith", "A line at this height meets the graph four times.")],
             f"The parabola $y = {pol(*f)}$ has vertex {P2(x, v)}. The absolute value turns the part below the $x$-axis upwards, so the graph has a top at {P2(x, k)} between its two zeros. A horizontal line through this top meets the graph there and once on each outer side. So $k = {k}$.",
             f"Graph $y = {pol(*f)}$ and reflect the part below the $x$-axis. Move a horizontal line up.", [f"Eq(Poly({py(*f)} - {k}, x).count_roots() + Poly({py(*f)} + {k}, x).count_roots(), 3)"])


@X_.kind("multi-step", 5, [(3, 4), (5, 3), (-2, 8)])
def _(x, y):
    p, q = x * x + x * y, y * y + x * y
    s = x + y
    return E(two(f"x^2 + xy = {p}", f"y^2 + xy = {q}") + "The system has one solution $(x,\\ y)$ with $x + y > 0$. What is the value of $x$?",
             n(x), [(n(y), "other-variable"), (n(s), "not-finished", "That is $x + y$."), (n(-x), "other-solution", "This belongs to the solution with $x + y < 0$."), (n(s * s), "not-finished", "That is $(x + y)^2$.")],
             f"Add the equations: $x^2 + 2xy + y^2 = {s*s}$, so $(x + y)^2 = {s*s}$ and $x + y = {s}$. The first equation is $x(x + y) = {p}$, so ${s}x = {p}$ and $x = {x}$.",
             "Add the two equations. What do you recognize on the left side?", [f"Eq(FiniteSet(*solve(resultant(x**2 + x*y - ({p}), y**2 + x*y - ({q}), y), x)), FiniteSet({x}, {-x}))", f"Eq(solve(({x})**2 + ({x})*y - ({p}), y)[0], {y})", f"{x} + {y} > 0"])


PARTS = [A, B, C, D, G, H, K, X_]
