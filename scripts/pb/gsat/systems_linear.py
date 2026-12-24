# -*- coding: utf-8 -*-
"""SAT · Systems of two linear equations.

Skill: find the pair that satisfies two linear equations at once, from
equations, graphs, tables or a story, get an expression such as x + y without
finding x and y, and tell from the coefficients whether there is one solution,
none or infinitely many.
What goes wrong: a pair checked in one equation only, a minus sign that reaches
only the first term when equations are subtracted, x given when y was asked,
only the variable terms compared when solutions are counted, totals and
prices put in the wrong equation, "three times as many" written backwards.
Can do it: finds constants from a condition on the solution, builds the two
equations of a harder story and uses their structure to save work.
"""
from bank_kit import WHY, E, F, Part, Q, S, br, geo_fig, lin, plane, pt, rat, seg, table

ENGLISH = True
UNIT, PREFIX = "systems-of-linear-equations", "sat-sy"
TITLE = "Systems of Two Linear Equations"
BLURB = "Substitution, elimination, graphs, tables and stories with two unknowns, and deciding when two lines meet once, never or everywhere."
MASTERY = {
    "skill": "Solve a system of two linear equations by the shortest route, build one from a story, and decide how many solutions it has from its coefficients.",
    "mistakes": [
        "Checking a pair in only one of the two equations.",
        "Subtracting only the first term when one equation is taken from another.",
        "Giving $x$ when the question asks for $y$ or for $x + y$.",
        "Comparing the variable terms but not the constants when counting solutions.",
        "Writing “three times as many” the wrong way round.",
    ],
    "canDo": "Find unknown constants from a condition on the solution, and set up and solve a story whose two facts are not given directly.",
}
WHY.update({
    "other-variable": "That is the value of the other variable. Read what the question asks for.",
    "swap-xy": "The two coordinates are in the wrong order. Write $x$ first.",
    "sign": "A sign was lost. Check each term again.",
    "one-equation": "This works in only one of the two equations.",
    "not-divided": "The last division was forgotten.",
    "arith": "There is a slip in the calculation. Work through it once more.",
    "not-finished": "That is a step on the way. Read the question again.",
    "subtract-first-only": "The minus sign must change every term of the equation that is subtracted.",
    "constants-ignored": "The variable terms match, but compare the constants too.",
    "upside-down": "The ratio is upside down. Check which equation was multiplied.",
    "reversed-words": "The comparison is written the wrong way round. Test it with small numbers.",
    "swap-totals": "The two totals are in the wrong equations. One counts things, the other adds up their values.",
    "swap-unknowns": "The two unknowns were mixed up.",
    "misread": "Read the graph again, at points where the line passes through a corner of the grid.",
    "averaged": "Averaging does not work here, because the two amounts are not equal.",
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def ex(a, b, x="x", y="y"):
    """ax + by as a textbook prints it."""
    if not a:
        return lin(b, 0, y)
    v = lin(abs(Q(b)), 0, y)
    return lin(a, 0, x) if not b else f"{lin(a, 0, x)} {'-' if b < 0 else '+'} {v}"


def eq(a, b, c):
    return f"{ex(a, b)} = {rat(c)}"


def two(p, q):
    """The two equations, one under the other."""
    return f"$${p}$$\n$${q}$$\n"


def z(a, b, c):
    """ax + by - c for a check."""
    return f"({S(a)}*x + {S(b)}*y - ({S(c)}))"


def is_(p, q, e, v, xy="x,y"):
    """The value of e at the one solution of p = 0, q = 0 is v."""
    return f"Eq(({e}).subs(solve([{p}, {q}], [{xy}], dict=True)[0]), {v if isinstance(v, str) else S(v)})"


def at(p, q, x, y):
    return [is_(p, q, "x", x), is_(p, q, "y", y)]


def P2(x, y):
    return f"${pt(x, y)}$"


def cross(l1, l2):
    (a, b, c), (d, e, f) = l1, l2
    D = Q(a * e - b * d)
    return (c * e - b * f) / D, (a * f - c * d) / D


def terms(a, x, b, y):
    """a(x) + b(y) with numbers put in: 2 \\cdot 3 + 5 \\cdot (-1)."""
    t = lambda k, v: f"{rat(abs(Q(k)))} \\cdot {br(v)}" if abs(k) != 1 else br(v)
    return f"{'-' if a < 0 else ''}{t(a, x)} {'-' if b < 0 else '+'} {t(b, y)}"


GR = dict(x=(-6, 6), y=(-6, 6))

# ---------------------------------------------------------------- A
A = Part("A", 1, "What a solution is",
         "A solution is a pair that makes both equations true.",
         "Recognize the solution of a system in a graph, a table or an equation.",
         "Put the pair into both equations, or look for the point that lies on both lines.")


@A.kind("figure", 1, [(1, -1, -2, 5), (Q(1, 2), 3, -1, 0), (Q(1, 3), -3, -1, 1)])
def _(m, b, p, q):
    x = (Q(q) - b) / (Q(m) - p)
    y = m * x + b
    return E("The figure shows the graphs of the two equations of a system. What is the solution $(x,\\ y)$ of the system?",
             P2(x, y), [(P2(y, x), "swap-xy"), (P2(-x, y), "sign", "Check on which side of the $y$-axis the lines cross."), (P2(0, b), "one-equation", "This point is where one of the lines meets the $y$-axis. It is not on the other line."), (P2(0, q), "one-equation")],
             f"The solution is the point that lies on both lines. They cross at {P2(x, y)}.", "Look for the point that belongs to both lines.",
             at(z(-m, 1, b), z(-p, 1, q), x, y), fig=plane(**GR, lines=[(m, b), (p, q)]))


@A.kind("figure", 1, [((2, 1, 4), (1, -1, 5), "C", ((0, 4), (1, -4), (3, -2), (2, 3))),
                      ((1, 2, 2), (3, 1, -4), "A", ((-2, 2), (4, -1), (-1, -1), (2, 4))),
                      ((1, -2, 5), (1, 1, -1), "D", ((5, 0), (-3, 2), (2, 1), (1, -2)))])
def _(p, q, L, pts):
    names = "ABCD"
    on = lambda e, v: e[0] * v[0] + e[1] * v[1] == e[2]
    why = {}
    for k, v in zip(names, pts):
        why[k] = (on(p, v), on(q, v))
    assert [k for k in names if all(why[k])] == [L] and sorted(why.values()) == [(False, False), (False, True), (True, False), (True, True)], why
    say = {(True, False): "This point satisfies the first equation but not the second.", (False, True): "This point satisfies the second equation but not the first.", (False, False): "This point satisfies neither equation."}
    x, y = pts[names.index(L)]
    return E(two(eq(*p), eq(*q)) + "One of the four points in the figure is the solution of the system. Write its letter.",
             f"${L}$", [(f"${k}$", "one-equation", say[why[k]]) for k in names if k != L],
             f"Point ${L}$ is {P2(x, y)}. Both equations are true there: ${terms(p[0], x, p[1], y)} = {rat(p[2])}$ and ${terms(q[0], x, q[1], y)} = {rat(q[2])}$. Each other point fails at least one equation.",
             "Read the coordinates of a point and test them in both equations.", at(z(*p), z(*q), x, y),
             fig=plane(**GR, points=[(*v, k) for k, v in zip(names, pts)]))


@A.kind("figure", 2, [(3, 2, -1, 22), (5, -4, 2, 14), (-2, 30, 3, -5)])
def _(m, b, p, q):
    x = Q(q - b, m - p)
    y = m * x + b
    assert x > 4
    g = abs(q - b)
    return E(f"The table gives points on two lines. At what point $(x,\\ y)$ do the lines cross?{table(['$x$', '$y$ on line 1', '$y$ on line 2'], [[n(i), n(m*i+b), n(p*i+q)] for i in range(4)])}",
             P2(x, y), [(P2(x - 1, m * (x - 1) + b), "arith", "At this value of $x$ the two $y$-values are still different. Go on until they are equal."), (P2(3, m * 3 + b), "one-equation", "This point is on line 1 only. In the last row the two $y$-values are not equal yet."), (P2(y, x), "swap-xy"), (P2(x, q), "arith", "Continue both columns as far as this value of $x$.")],
             f"The difference between the two $y$-values is ${g}$ at $x = 0$ and gets smaller by ${abs(m-p)}$ in each row. It reaches $0$ when $x = {g} \\div {abs(m-p)} = {x}$. There $y = {rat(y)}$ on both lines.",
             "How does the difference between the two columns change from row to row?", at(z(-m, 1, b), z(-p, 1, q), x, y))


@A.kind("reverse", 2, [((2, 3, 22), 5, -2, 7), ((1, -2, 8), 2, 4, -2), ((3, 1, 1), -2, 2, 20)])
def _(p, x, e, f):
    y = Q(p[2] - p[0] * x, p[1])
    k = (f - e * y) / x
    return E(two(eq(*p), f"kx {'-' if e < 0 else '+'} {abs(e)}y = {f}") + f"In the system, $k$ is a constant. The solution of the system is $({x},\\ b)$. What is the value of $k$?",
             n(k), [(n(y), "not-finished", "This is the value of $b$. Use it in the second equation to find $k$."), (n(k * x), "not-divided", "This is the value of $kx$. Divide it by the value of $x$."), (n((f + e * y) / x), "sign", "Check the sign when the $y$ term moves to the other side."), (n(-k), "sign")],
             f"In the first equation $x = {x}$ gives $y = {rat(y)}$. Then the second equation is ${x}k {'-' if e < 0 else '+'} {abs(e)} \\cdot {br(y)} = {f}$, so ${x}k = {rat(k*x)}$ and $k = {rat(k)}$.",
             f"The first equation has no unknown constant. Put $x = {x}$ into it.", [is_(z(*p), f"x - ({x})", f"({f} - ({e})*y)/x", k)])


@A.kind("find-the-mistake", 2, [("Tuya", (1, 2, 6), (3, -2, 12), 4, 1), ("Omar", (4, 1, 9), (2, 3, 1), 2, -1), ("Lena", (5, -2, -11), (3, 4, 11), -1, 3)])
def _(who, p, q, x, y):
    v, w = p[0] * x + p[1] * y, q[0] * x + q[1] * y
    first = v != p[2]
    assert first != (w != q[2])
    bad, v = (p, v) if first else (q, w)
    good = q if first else p
    return E(two(eq(*p), eq(*q)) + f"{who} says that {P2(x, y)} is the solution, but it makes only one of the equations true. What number should be on the right side of the other equation to make {who} right?",
             n(v), [(n(bad[2]), "one-equation", "This number is there already, and it is the equation that fails."), (n(good[2]), "one-equation", "This number belongs to the equation that is true already."), (n(bad[0] * x - bad[1] * y), "sign", "Check the sign of the $y$ term after substituting."), (n(abs(bad[2] - v)), "not-finished", "That is only how far the right side is from the correct number.")],
             f"{P2(x, y)} makes ${eq(*good)}$ true. In the other equation the left side is ${terms(bad[0], x, bad[1], y)} = {v}$, so the right side must be ${v}$, not ${bad[2]}$.",
             "Substitute the pair into both equations and see which one fails.", [f"Eq({bad[0]}*({x}) + ({bad[1]})*({y}), {v})", f"Eq({good[0]}*({x}) + ({good[1]})*({y}), {good[2]})", f"Ne({v}, {bad[2]})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Substitution and elimination",
         "Substitute when a variable is alone. Add or subtract when a term cancels.",
         "Solve a system by substitution or elimination.",
         "Choose the step that removes one variable, solve for the other, then check both equations.")


@B.kind("direct", 1, [((3, 2, 19), "y", 1, -3), ((4, -1, 5), "y", 2, 1), ((5, 3, 21), "x", 2, -1)])
def _(p, v, m, k):
    a, b, c = p
    if v == "y":  # y = mx + k, ask for y
        t = Q(c - b * k, a + b * m)
        x, y, w = t, m * t + k, "x"
        q, sub = z(-m, 1, k), f"{lin(a, 0)} {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}({lin(m, k)}) = {c}"
    else:  # x = my + k, ask for x
        t = Q(c - a * k, a * m + b)
        x, y, w = m * t + k, t, "y"
        q, sub = z(1, -m, k), f"{a}({lin(m, k, 'y')}) + {b}y = {c}"
    A_ = y if v == "y" else x
    return E(two(eq(*p), f"{v} = {lin(m, k, w)}") + f"What is the value of ${v}$?",
             n(A_), [(n(t), "other-variable"), (n(m * t), "not-finished", f"The constant in ${v} = {lin(m, k, w)}$ was left out."), (n(m * t - k), "sign", f"Check the sign of the constant in ${v} = {lin(m, k, w)}$."), (n(A_ + t), "not-finished", "That is $x + y$."), (n(A_ + 1), "arith")],
             f"Substitute the second equation into the first: ${sub}$. This gives ${w} = {rat(t)}$. Then ${v} = {lin(m, k, w)}$ gives ${v} = {rat(A_)}$.",
             f"One equation already has ${v}$ alone. Put that expression, in brackets, into the other equation.", [is_(z(*p), q, v, A_)])


@B.kind("stripped-drill", 2, [((4, 5, 7), (2, -3, 1), 3, "y"), ((3, 4, 2), (5, 6, 8), 3, "y"), ((6, 5, 9), (-4, 7, 3), 2, "x")])
def _(p, q, m, v):
    i = 0 if v == "x" else 1
    k = Q(-m * p[i], q[i])
    return E(two(eq(*p), eq(*q)) + f"The first equation is multiplied by ${m}$ and the second by a number $k$. When the two new equations are added, ${v}$ disappears. What is the value of $k$?",
             n(k), [(n(-k), "sign", f"With this value the two ${v}$ terms would be equal, not opposite. They must add up to $0$."), (n(abs(m * p[i])), "not-finished", f"This is the size of the coefficient of ${v}$ after multiplying, not the number to multiply by."), (n(abs(p[i])), "arith", f"This is the coefficient of ${v}$ in the first equation before it is multiplied by ${m}$."), (n(m), "arith", f"Multiplying both equations by the same number does not make the ${v}$ terms opposite.")],
             f"After multiplying, the ${v}$ term of the first equation is ${m*p[i]}{v}$. The second must give ${-m*p[i]}{v}$, so ${q[i]}k = {-m*p[i]}$ and $k = {rat(k)}$.",
             f"What must the two ${v}$ terms add up to?", [f"Eq({m}*({p[i]}) + ({q[i]})*{S(k)}, 0)"])


@B.kind("find-the-mistake", 2, [("Bat", 5, 4, -3, 4, 5), ("Sofia", 3, 2, -5, 4, -2), ("Ivan", 2, 6, -2, -1, 3)])
def _(who, a, b, d, x, y):
    c, e = a * x + b * y, a * x + d * y
    r = c - e
    bad = b + d
    return E(two(eq(a, b, c), eq(a, d, e)) + f"To remove $x$, {who} subtracts the second equation from the first and writes ${lin(bad, 0, 'y')} = {r}$. The left side is wrong. What is the correct value of $y$?",
             n(y), [(n(Q(r, bad)), "subtract-first-only"), (n(-y), "sign"), (n(x), "other-variable"), (n(r), "not-divided")],
             f"${lin(b, 0, 'y')} - ({lin(d, 0, 'y')}) = {b-d}y$, not ${lin(bad, 0, 'y')}$. So ${b-d}y = {r}$ and $y = {y}$.",
             f"What is ${lin(b, 0, 'y')} - ({lin(d, 0, 'y')})$?", at(z(a, b, c), z(a, d, e), x, y))


@B.kind("direct", 2, [(2, 3, 1, 1, -1, 4, 6), (4, 3, -1, 1, 1, 8, 3), (3, 5, 1, 2, 1, -3, 10)])
def _(p, q, s, a, b, x, y):
    c, d = Q(x, p) + s * Q(y, q), a * x + b * y
    L = p * q
    return E(two(f"{F('x', p)} {'+' if s > 0 else '-'} {F('y', q)} = {rat(c)}", eq(a, b, d)) + "What is the value of $x$?",
             n(x), [(n(y), "other-variable"), (n(-x), "sign"), (n(cross((q, s * p, c), (a, b, d))[0]), "arith", f"The fractions were cleared on the left side only. The right side must be multiplied by ${L}$ too."), (n(x + y), "not-finished", "That is $x + y$.")],
             f"Multiply the first equation by ${L}$: ${eq(q, s*p, c*L)}$. Together with ${eq(a, b, d)}$ this gives $x = {x}$ and $y = {y}$.",
             f"Multiply every term of the first equation by ${L}$ to clear the fractions.", [is_(f"(x/{p} + ({s})*y/{q} - {S(c)})", z(a, b, d), "x", x)])


@B.kind("multi-step", 2, [(6, 5, -8, 3, 2, 4), (4, -3, 7, -5, -2, 5), (9, 2, 15, 2, 1, -3)])
def _(a, p, q, r, x, y):
    assert a * x == p * y + q
    s = a * x + r * y
    k = p + r
    return E(two(f"{a}x = {lin(p, q, 'y')}", eq(a, r, s)) + "What is the value of $y$?",
             n(y), [(n(x), "other-variable"), (n(-y), "sign"), (n(s - q), "not-divided"), (n(Q(s + q, k)), "sign", "Check the sign of the constant when it moves to the right side.")],
             f"The first equation gives all of ${a}x$, so put ${lin(p, q, 'y')}$ in place of ${a}x$ in the second: ${lin(p, q, 'y')} {'-' if r < 0 else '+'} {abs(r)}y = {s}$. So ${k}y = {s-q}$ and $y = {y}$.",
             f"There is no need to find $x$ alone. Both equations contain ${a}x$.", at(f"({a}*x - (({p})*y + ({q})))", z(a, r, s), x, y))


@B.kind("direct", 2, [((1, 2), (3, -1), 6, 4), ((2, 3), (5, -2), 5, 3), ((4, 1), (1, -2), 3, -3)])
def _(p, q, x, y):
    c = p[0] * x + p[1] * y
    assert c == q[0] * x + q[1] * y
    return E(f"$${ex(*p)} = {ex(*q)} = {c}$$\nWhat is the value of $y$?",
             n(y), [(n(x), "other-variable"), (n(-y), "sign"), (n(x + y), "not-finished", "That is $x + y$."), (n(c), "arith", "This is the value of each expression, not of $y$."), (n(y + 1), "arith")],
             f"Both expressions equal ${c}$, so this is the system ${eq(*p, c)}$ and ${eq(*q, c)}$. Its solution is $x = {x}$, $y = {y}$.",
             f"Each of the two expressions equals ${c}$. Write two equations.", at(z(*p, c), z(*q, c), x, y))


# ---------------------------------------------------------------- C
C = Part("C", 2, "Structure that saves work",
         "Look at what is asked before solving for each variable.",
         "Use the structure of a system to find an expression or a constant.",
         "Compare the expression asked for with the sum, the difference or a multiple of the two equations.")


@C.kind("multi-step", 2, [((5, 3, 18), (3, 5, 22), 1), ((7, -4, 19), (4, -7, 14), -1), ((3, 7, 31), (5, 1, 9), 1)])
def _(p, q, s):
    k, t = p[0] + q[0], p[2] + q[2]
    assert p[1] + q[1] == s * k
    v = Q(t, k)
    x, y = cross(p, q)
    e = "x + y" if s > 0 else "x - y"
    return E(two(eq(*p), eq(*q)) + f"What is the value of ${e}$?",
             n(v), [(n(t), "not-divided", f"This is the value of ${ex(k, s*k)}$. Divide by ${k}$."), (n(x), "not-finished", f"That is $x$ alone. The question asks for ${e}$."), (n(y), "not-finished", f"That is $y$ alone. The question asks for ${e}$."), (n(x - s * y), "sign", f"That is ${'x - y' if s > 0 else 'x + y'}$.")],
             f"Add the two equations: ${ex(k, s*k)} = {t}$. Divide by ${k}$: ${e} = {rat(v)}$.",
             "What do you get when you add the two equations?", [is_(z(*p), z(*q), e, v)])


@C.kind("multi-step", 3, [((2, 3), (1, -1), 1, 2), ((3, 1), (1, 2), 1, -2), ((5, -2), (1, 4), 2, 1)])
def _(p, q, i, j):
    t = (i * p[0] + j * q[0], i * p[1] + j * q[1])
    A_ = ex(i, j, "a", "b")
    return E(two(f"{ex(*p)} = a", f"{ex(*q)} = b") + f"In the system, $a$ and $b$ are constants. Write ${ex(*t)}$ in terms of $a$ and $b$.",
             f"${A_}$", [(f"${ex(j, i, 'a', 'b')}$", "swap-unknowns", "The multipliers of the two equations are swapped."), (f"${ex(i, -j, 'a', 'b')}$", "sign", "Check whether the second equation is added or subtracted."), ("$a + b$", "arith", f"Adding the equations as they are gives ${ex(p[0]+q[0], p[1]+q[1])}$."), ("$a - b$", "arith", f"Subtracting the equations as they are gives ${ex(p[0]-q[0], p[1]-q[1])}$.")],
             f"{'Multiply the first equation by $2$ and add the second' if i == 2 else 'Add twice the second equation to the first' if j > 0 else 'Subtract twice the second equation from the first'}. The left side becomes ${ex(*t)}$ and the right side ${A_}$.",
             f"What multiples of the two left sides give ${ex(*t)}$?", [f"Eq(expand(({i})*(({p[0]})*x + ({p[1]})*y) + ({j})*(({q[0]})*x + ({q[1]})*y) - (({t[0]})*x + ({t[1]})*y)), 0)"])


@C.kind("multi-step", 2, [(5, 2, 3, 1, 24, 16), (3, 4, -2, -5, 7, -1), (7, 2, 1, -3, 20, 8)])
def _(a, b, h, k, c, d):
    u, v = Q(c + d, 2 * a), Q(c - d, 2 * b)
    x, y = u + h, v - k
    X, Y = lin(1, -h), lin(1, k, "y")
    return E(two(f"{a}({X}) + {b}({Y}) = {c}", f"{a}({X}) - {b}({Y}) = {d}") + "What is the solution $(x,\\ y)$ of the system?",
             P2(x, y), [(P2(u, v), "not-finished", f"These are the values of ${X}$ and ${Y}$, not of $x$ and $y$."), (P2(u - h, v + k), "sign", f"Check the signs when ${X} = {rat(u)}$ and ${Y} = {rat(v)}$ are solved."), (P2(y, x), "swap-xy"), (P2(x, v), "not-finished", f"The second number is the value of ${Y}$.")],
             f"Treat ${X}$ and ${Y}$ as the two unknowns. Adding gives ${2*a}({X}) = {c+d}$, so ${X} = {rat(u)}$ and $x = {rat(x)}$. Subtracting gives ${2*b}({Y}) = {c-d}$, so ${Y} = {rat(v)}$ and $y = {rat(y)}$.",
             "Do not open the brackets. Add the two equations first.", at(f"({a}*(x - ({h})) + {b}*(y + ({k})) - ({c}))", f"({a}*(x - ({h})) - {b}*(y + ({k})) - ({d}))", x, y))


@C.kind("figure", 3, [((2, 1), (3, 0), (1, 0), (1, 2), 7, 5), ((3, -2), (2, 6), (2, -1), (3, 1), 4, 2), ((4, 0), (3, 2), (1, 4), (2, -3), 5, 6)])
def _(b, t, l, r, x, y):
    w, h = b[0] * x + b[1], l[0] * x + l[1]
    assert w == t[0] * y + t[1] and h == r[0] * y + r[1] and w > 0 and h > 0
    B_, T_, L_, R_ = lin(*b), lin(*t, "y"), lin(*l), lin(*r, "y")
    k = 4.0 / w
    pts = {"A": (0, 0), "B": (4, 0), "C": (4, k * h), "D": (0, k * h)}
    return E("The figure shows a rectangle. The side lengths are in centimeters. What is the perimeter of the rectangle, in centimeters?",
             n(2 * (w + h)), [(n(w + h), "not-finished", "That is the sum of two sides. A rectangle has four."), (n(w * h), "arith", "That is the area. The question asks for the perimeter."), (n(x + y), "not-finished", "That is $x + y$. Use $x$ and $y$ to find the side lengths."), (n(2 * (x + y)), "not-finished", "The sides are not $x$ and $y$ themselves. Put the values into the side lengths.")],
             f"Opposite sides are equal: ${B_} = {T_}$ and ${L_} = {R_}$. The solution is $x = {x}$, $y = {y}$. The sides are ${w}$ cm and ${h}$ cm, so the perimeter is $2({w} + {h}) = {2*(w+h)}$ cm.",
             "Opposite sides of a rectangle are equal. Write two equations.", [is_(f"({b[0]}*x + ({b[1]}) - ({t[0]}*y + ({t[1]})))", f"({l[0]}*x + ({l[1]}) - ({r[0]}*y + ({r[1]})))", f"2*({b[0]}*x + ({b[1]}) + {l[0]}*x + ({l[1]}))", 2 * (w + h))],
             fig=geo_fig(pts, [seg("A", "B", B_), seg("B", "C", R_), seg("C", "D", T_), seg("D", "A", L_)], height=150))


@C.kind("reverse", 3, [((2, 3, 20), (4, -1), "$x$ and $y$ are equal", 1, 1), ((5, 2, 9), (1, -4), "$y$ is the opposite of $x$, so $x + y = 0$", 1, -1), ((3, -1, 20), (1, 5), "$x$ is twice $y$", 2, 1)])
def _(p, q, words, i, j):
    t = Q(p[2], p[0] * i + p[1] * j)
    x, y = i * t, j * t
    k = q[0] * x + q[1] * y
    return E(two(eq(*p), f"{ex(*q)} = k") + f"In the system, $k$ is a constant. In the solution of the system, {words}. What is the value of $k$?",
             n(k), [(n(x), "not-finished", "That is the value of $x$. The question asks for $k$."), (n(q[0] * x - q[1] * y), "sign", "Check the sign of the $y$ term in the second equation."), (n(p[2]), "arith", "That is the constant of the first equation."), (n(-k), "sign")],
             f"Use the condition in the first equation: it gives $x = {rat(x)}$ and $y = {rat(y)}$. Then $k = {terms(q[0], x, q[1], y)} = {rat(k)}$.",
             "The condition and the first equation together are enough to find $x$ and $y$.", [is_(z(*p), f"({j}*x - {i}*y)", f"({q[0]})*x + ({q[1]})*y", k)])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Systems as pairs of lines",
         "The solution of a system is the point where its two lines cross.",
         "Move between the graph of a system and its equations.",
         "Read two exact points on a line to get its equation, then solve with algebra what the graph cannot show.")


@D.kind("figure", 2, [(Q(1, 2), 1, 1, -4), (Q(-1, 2), -1, -1, 4), (2, 3, 1, -5)])
def _(m, b, p, q):
    x = Q(q - b) / (Q(m) - p)
    y = m * x + b
    assert abs(x) > 6 and abs(b) < 5
    return E(f"The line in the figure and the line $y = {lin(p, q)}$ cross outside the grid. At what point $(x,\\ y)$ do they cross?",
             P2(x, y), [(P2(x, -y), "sign"), (P2(y, x), "swap-xy"), (P2(-x, p * -x + q), "sign", "This point is on the given line only. Check the signs when you solve for $x$."), (P2(x, p * x), "arith", "The constant was left out when $y$ was found.")],
             f"The line in the figure is $y = {lin(m, b)}$. From ${lin(m, b)} = {lin(p, q)}$ we get $x = {rat(x)}$, and then $y = {rat(y)}$. You can also graph both lines and zoom out.",
             "Find the slope and the $y$-intercept of the line in the figure first.", at(z(-m, 1, b), z(-p, 1, q), x, y), fig=plane(**GR, lines=[(m, b)]))


@D.kind("figure", 2, [(2, -3, -1, 2), (3, 1, -2, 4), (1, 4, -2, 0)])
def _(m, b, p, q):
    x = Q(q - b, m - p)
    y = m * x + b
    assert x.q > 1
    return E("The figure shows the two lines of a system. What is the exact $x$-coordinate of the point where they cross? Write it as a fraction.",
             n(x), [(n(y), "other-variable", "That is the $y$-coordinate of the crossing point."), (n(Q(q + b, m - p) if q + b and Q(q + b, m - p) != x else -1 / x), "sign", "Check the signs when the constants move to one side."), (n(1 / x), "upside-down", "The fraction is upside down."), (n(-x), "sign")],
             f"The lines are $y = {lin(m, b)}$ and $y = {lin(p, q)}$. So ${lin(m, b)} = {lin(p, q)}$, ${lin(m-p, 0)} = {q-b}$ and $x = {rat(x)}$.",
             "The crossing point is not at a corner of the grid. Write the equation of each line first.", [is_(z(-m, 1, b), z(-p, 1, q), "x", x)], fig=plane(**GR, lines=[(m, b), (p, q)]))


@D.kind("figure", 2, [(2, -4, 3, 5, 7), (Q(-1, 2), 1, -4, 2, 10), (-2, 1, 2, 4, 23)])
def _(m, b, x, a, c):
    y = m * x + b
    k = Q(c - a * x) / y
    return E(f"The line in the figure is the graph of one equation of a system. The other equation is ${a}x + ky = {c}$, where $k$ is a constant. The solution of the system has $x = {x}$. What is the value of $k$?",
             n(k), [(n(y), "not-finished", f"That is the $y$-coordinate of the solution. Now use it in ${a}x + ky = {c}$."), (n(c - a * x), "not-divided", "That is the value of $ky$. Divide it by $y$."), (n(-k), "sign"), (n(Q(c + a * x) / y), "sign", f"Check the sign when ${a} \\cdot {br(x)}$ moves to the right side.")],
             f"On the graph, $x = {x}$ gives $y = {rat(y)}$. Then ${a} \\cdot {br(x)} {'-' if y < 0 else '+'} {lin(abs(y), 0, 'k')} = {c}$, so ${lin(y, 0, 'k')} = {rat(c-a*x)}$ and $k = {rat(k)}$.",
             f"Use the graph to find the $y$-coordinate of the solution at $x = {x}$.", [is_(z(-m, 1, b), f"x - ({x})", f"({c} - {a}*x)/y", k)], fig=plane(**GR, lines=[(m, b)]))


@D.kind("multi-step", 3, [(2, 0, -1, 9, "x"), (1, 3, -1, 7, "x"), (3, -4, -1, 8, "y")])
def _(m, b, p, q, ax):
    x = Q(q - b, m - p)
    y = m * x + b
    u, v = (Q(-b, m), Q(-q, p)) if ax == "x" else (Q(b), Q(q))
    h = y if ax == "x" else x
    g = abs(u - v)
    a = g * h / 2
    ends = f"{P2(u, 0)} and {P2(v, 0)}" if ax == "x" else f"{P2(0, u)} and {P2(0, v)}"
    return E(f"In the $xy$-plane, the lines $y = {lin(m, b)}$ and $y = {lin(p, q)}$ and the ${ax}$-axis form a triangle. What is the area of the triangle?",
             n(a), [(n(2 * a), "not-finished", "That is base times height. The area of a triangle is half of it."), (n(g), "not-finished", f"That is the length of the side on the ${ax}$-axis."), (n(g * (x if ax == "x" else y) / 2), "arith", f"The height is the distance from the crossing point to the ${ax}$-axis, which is ${rat(h)}$."), (n(x * y / 2), "arith", f"The base is the whole distance between the two points on the ${ax}$-axis.")],
             f"The lines meet the ${ax}$-axis at {ends}, so the base is ${rat(g)}$. They cross at {P2(x, y)}, so the height is ${rat(h)}$. The area is $\\frac{{1}}{{2}} \\cdot {rat(g)} \\cdot {rat(h)} = {rat(a)}$.",
             f"Find three corners: the crossing point and the two points on the ${ax}$-axis.",
             [is_(z(-m, 1, b), z(-p, 1, q), f"{ax and ('y' if ax == 'x' else 'x')}*{S(g)}/2", a), f"Eq(Abs({f'({S(-b)})/({m}) - ({S(-q)})/({p})' if ax == 'x' else f'({b}) - ({q})'}), {S(g)})"])


@D.kind("reverse", 4, [(3, -1, 2, 5, "p", 8), (2, -3, 4, 1, "q", 10), (-2, 1, -1, 3, "p", -6)])
def _(m, k, x, y, who, d):
    p, q = y - m * x, y - k * x
    P_, Q_ = (p + d, q) if who == "p" else (p, q + d)
    X = Q(Q_ - P_, m - k)
    Y = m * X + P_
    verb = "increased" if d > 0 else "decreased"
    return E(two(f"y = {lin(m, 0)} + p", f"y = {lin(k, 0)} + q") + f"In the system, $p$ and $q$ are constants, and the solution is {P2(x, y)}. If ${who}$ is {verb} by ${abs(d)}$ and ${'q' if who == 'p' else 'p'}$ stays the same, what is the new solution $(x,\\ y)$?",
             P2(X, Y), [(P2(x, y + d), "one-equation", "Only one line moves. The new point must still be on the line that did not move."), (P2(2 * x - X, 2 * y - Y), "sign", "The crossing point moves the other way along the line that stays."), (P2(X, y), "arith", "When $x$ changes, $y$ changes too."), (P2(Y, X), "swap-xy")],
             f"From {P2(x, y)}, $p = {p}$ and $q = {q}$. The new system is $y = {lin(m, P_)}$ and $y = {lin(k, Q_)}$. Solving it gives $x = {rat(X)}$ and $y = {rat(Y)}$.",
             "Use the first solution to find $p$ and $q$.", at(f"(y - ({m})*x - (({y}) - ({m})*({x}) + ({d if who == 'p' else 0})))", f"(y - ({k})*x - (({y}) - ({k})*({x}) + ({d if who == 'q' else 0})))", X, Y))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "One solution, none, or infinitely many",
          "Compare the slopes first, then the constants.",
          "Decide how many solutions a system has, and find constants that give a certain number.",
          "Same slope and different intercepts: no solution. The same line twice: infinitely many. Different slopes: one.")
INF = "infinitely many"


@E_.kind("compare", 1, [("y = 3x - 2", "6x - 2y = 4", (-3, 1, -2), (6, -2, 4)), ("4x + 6y = 10", "6x + 9y = 14", (4, 6, 10), (6, 9, 14)), ("2x + 5y = 10", "5x + 2y = 10", (2, 5, 10), (5, 2, 10))])
def _(s, t, p, q):
    det, k = p[0] * q[1] - p[1] * q[0], p[0] * q[2] - p[2] * q[0]
    c = 1 if det else 0 if k else 2
    say = ["Halve the first equation and take a third of the second: $2x + 3y = 5$ and $2x + 3y = \\frac{14}{3}$. The same left side cannot have two values, so the lines are parallel.",
           "The slopes are $-\\frac{2}{5}$ and $-\\frac{5}{2}$. They are different, so the lines cross once.",
           "Solve the second equation for $y$: $2y = 6x - 4$, so $y = 3x - 2$. It is the same line, and every point on it is a solution."][c]
    right = {0: n(0), 1: n(1), 2: INF}[c]
    bad = {0: [(n(1), "arith", "One solution needs two different slopes. Here the slopes are equal."), (INF, "constants-ignored"), (n(2), "arith", "Two straight lines can never have exactly two common points.")],
           1: [(n(0), "arith", "No solution needs parallel lines. Here the slopes are different."), (n(2), "arith", "Two straight lines can never have exactly two common points."), (INF, "arith", "Equal constants are not enough. The slopes are different.")],
           2: [(n(0), "constants-ignored", "The slopes are equal, and so are the intercepts. Write both equations in the form $y = mx + b$."), (n(1), "arith", "One solution needs two different slopes. Here the slopes are equal."), (n(2), "arith", "Two straight lines can never have exactly two common points.")]}[c]
    chk = {0: [f"Eq(({p[0]})*({q[1]}), ({p[1]})*({q[0]}))", f"Ne(({p[0]})*({q[2]}), ({p[2]})*({q[0]}))"],
           1: [f"Ne(({p[0]})*({q[1]}), ({p[1]})*({q[0]}))"],
           2: [f"Eq(({p[0]})*({q[1]}), ({p[1]})*({q[0]}))", f"Eq(({p[0]})*({q[2]}), ({p[2]})*({q[0]}))"]}[c]
    return E(two(s, t) + "How many solutions does the system have? Write $0$, $1$ or “infinitely many”.",
             right, bad, say, "Do not solve. Write both equations in the same form and compare them.", chk)


@E_.kind("reverse", 2, [("3x = 4y + 7", "8y = kx + 5", (3, -4, 7), (-1, 0, 8, 5), 6), (f"y = {F(2, 3)}x + 1", "kx + 6y = 5", (Q(-2, 3), 1, 1), (1, 0, 6, 5), -4), ("5x + 2y = 9", "y = kx - 1", (5, 2, 9), (-1, 0, 1, -1), Q(-5, 2))])
def _(s, t, p, q, k):
    m = -Q(p[0]) / p[1]
    a = q[0] * k  # coefficient of x in the second equation
    b, c = q[2], q[3]
    assert Q(p[0]) * b == Q(p[1]) * a and Q(p[0]) * c != Q(p[2]) * a
    m2 = {-1: f"$\\frac{{k}}{{{b}}}$" if b != 1 else "$k$", 1: f"$-\\frac{{k}}{{{b}}}$"}[q[0]]
    return E(two(s, t) + "In the system, $k$ is a constant. For what value of $k$ does the system have no solution?",
             n(k), [(n(-k), "sign", "With this value the slopes are opposite, not equal."), (n(m if m != k else 1 / m), "not-finished" if m != k else "upside-down", "That is the slope of the lines, not the value of $k$." if m != k else "The slope is upside down."), (n(1 / m if 1 / m != k else -1 / m), "upside-down", "The slope is upside down."), (n(-m), "sign", "Check the sign of the slope."), (n(2 * k), "arith")],
             f"No solution means parallel lines, so the slopes are equal. The first slope is ${rat(m)}$ and the second is {m2}. This gives $k = {rat(k)}$. The $y$-intercepts are different, so the lines never meet.",
             "Find the slope of each line. When do two lines never meet?", [f"Eq({S(p[0])}*{b}, {S(p[1])}*({q[0]})*{S(k)})", f"Ne({S(p[0])}*({c}), {S(p[2])}*({q[0]})*{S(k)})"])


@E_.kind("reverse", 3, [(6, 15, 4, 10), (None, 9, None, -6), (-10, 4, 3, -6)])
def _(u, c, v, d):
    r = Q(c, d)  # first = r * second
    if u is None:  # 6x + ay = 9, bx - 4y = -6
        a, b = r * -4, 6 / r
        s, t = f"6x + ay = {c}", f"bx - 4y = {d}"
        chk = [f"Eq(6*({d}), {S(b)}*({c}))", f"Eq({S(a)}*({d}), -4*({c}))"]
    else:
        a, b = r * v, Q(u) / r
        s, t = f"ax {'-' if u < 0 else '+'} {abs(u)}y = {c}", f"{v}x + by = {d}"
        chk = [f"Eq({S(a)}*({d}), {v}*({c}))", f"Eq(({u})*({d}), {S(b)}*({c}))"]
    return E(two(s, t) + "In the system, $a$ and $b$ are constants. The system has infinitely many solutions. What is the value of $a + b$?",
             n(a + b), [(n(a), "not-finished", "That is $a$ alone. The question asks for $a + b$."), (n(b), "not-finished", "That is $b$ alone. The question asks for $a + b$."), (n(a - b), "sign", "That is $a - b$."), (n(a * b), "arith", "That is the product $ab$.")],
             f"The two equations must be the same line. The constants show the factor: ${br(c)} \\div {br(d)} = {rat(r)}$, so every number in the first equation is ${rat(r)}$ times the number below it. So $a = {rat(a)}$, $b = {rat(b)}$ and $a + b = {rat(a+b)}$.",
             "By what number must the second equation be multiplied to give the first? The constants tell you.", chk)


@E_.kind("figure", 2, [(Q(-1, 2), 2, "kx + 4y = 3", 2, lambda k: (k, 4, 3)), (Q(3, 2), -1, "kx + 2y = 7", -3, lambda k: (k, 2, 7)), (-2, 3, "6x + ky = 1", 3, lambda k: (6, k, 1))])
def _(m, b, s, k, f):
    p = f(k)
    assert -Q(p[0]) / p[1] == m and Q(p[2]) / p[1] != b
    return E(f"The line in the figure is the graph of one equation of a system. The other equation is ${s}$, where $k$ is a constant. The system has no solution. What is the value of $k$?",
             n(k), [(n(-k), "sign", "With this value one line rises and the other falls, so they cross."), (n(m), "not-finished", "That is the slope of the line in the figure. The second line must have the same slope."), (n(-p[1] / Q(1, 1) / m if p[0] == k else -6 * m), "upside-down", "The slope was turned upside down. It is the change in $y$ over the change in $x$."), (n(b), "arith", "That is the $y$-intercept of the line in the figure."), (n(k + 1), "arith")],
             f"The slope of the line in the figure is ${rat(m)}$. The slope of ${s}$ is ${'-' + F('k', p[1]) if p[0] == k else '-' + F(6, 'k')}$. The lines are parallel, so these are equal and $k = {k}$.",
             "What must be true about the slopes of two lines that never meet?", [f"Eq(-Rational({p[0]}, {p[1]}), {S(m)})", f"Ne(Rational({p[2]}, {p[1]}), {S(b)})"], fig=plane(**GR, lines=[(m, b)]))


@E_.kind("open", 2, [((3, -1, 4), 2, 9), ((1, 2, 6), 4, 3), ((4, 2, 1), -3, 1)])
def _(p, x, y):
    m = -Q(p[0], p[1])
    b = y - m * x
    assert b != Q(p[2], p[1])
    return E(f"A system of two linear equations has no solution. One equation is ${eq(*p)}$. The graph of the other equation passes through {P2(x, y)}. Write the other equation in the form $y = mx + b$.",
             f"$y = {lin(m, b)}$", [(f"$y = {lin(-m, y + m * x)}$", "sign", f"This line passes through {P2(x, y)}, but its slope has the wrong sign."), (f"$y = {lin(m, y)}$", "arith", f"The slope is right, but this line does not pass through {P2(x, y)}."), (f"$y = {lin(m, Q(p[2], p[1]))}$", "constants-ignored", "This is the same line as the given one, so the system would have infinitely many solutions."), (f"$y = {lin(-1 / m, y + Q(x) / m)}$", "upside-down", "This line is perpendicular to the given one, so they cross.")],
             f"The given line has slope ${rat(m)}$, and a parallel line has the same slope. Put {P2(x, y)} into $y = {lin(m, 0)} + b$: $b = {rat(b)}$. So $y = {lin(m, b)}$.",
             "What slope must the other line have?", [f"Eq(({p[0]}) + ({p[1]})*{S(m)}, 0)", f"Eq({S(m)}*({x}) + {S(b)}, {y})", f"Ne({S(b)}, {S(Q(p[2], p[1]))})"])


@E_.kind("open", 3, [((2, -1, 3), 3, "x"), ((3, 2, 8), 2, "x"), ((1, 5, 2), 2, "y")])
def _(p, k, v):
    a, b, c = p
    w = "y" if v == "x" else "x"
    if v == "x":
        m, d = -Q(a, b), Q(c, b)
    else:
        m, d = -Q(b, a), Q(c, a)
    f = lambda m, d: f"${rat(d)} {'-' if m < 0 else '+'} {lin(abs(Q(m)), 0, 'r')}$" if m < 0 else f"${lin(m, d, 'r')}$"
    return E(two(eq(*p), eq(k * a, k * b, k * c)) + f"The system has infinitely many solutions. For each number $r$, one of the solutions has {v}-coordinate $r$. Write its {w}-coordinate in terms of $r$.".replace(f"{v}-coordinate", f"${v}$-coordinate").replace(f"{w}-coordinate", f"${w}$-coordinate"),
             f(m, d), [(f(-m, d), "sign", "Check the sign of the $r$ term when it moves to the other side."), (f(m, -d), "sign", "Check the sign of the constant."), (f(1 / m, d), "upside-down", f"Divide by the coefficient of ${w}$, not of ${v}$."), (f(m, c * k), "not-divided", "The constant was not divided."), (f(m, d + 1), "arith")],
             f"The second equation is ${k}$ times the first, so any point of the line ${eq(*p)}$ is a solution. Put ${v} = r$ into the first equation and solve for ${w}$: ${w} = {f(m, d)[1:-1]}$.",
             f"Put $r$ in place of ${v}$ and solve one of the equations for ${w}$.", [f"Eq(expand(({a})*({'r' if v == 'x' else f'{S(m)}*r + {S(d)}'}) + ({b})*({'r' if v == 'y' else f'{S(m)}*r + {S(d)}'}) - ({c})), 0)"])


@E_.kind("multi-step", 3, [("y = mx + 2", "y = 3x + 2", -5, 5, 3, "-m + 3", "The value $m = 3$ makes both equations the same line, with infinitely many solutions."),
                           ("2y = mx + 6", "y = 2x - 1", 1, 8, 4, "m/2 - 2", "The value $m = 4$ makes the lines parallel, with no solution."),
                           ("mx + 2y = 5", "3x - y = 1", -10, 10, -6, "-m/2 - 3", "The value $m = -6$ makes the lines parallel, with no solution.")])
def _(s, t, lo, hi, bad, d, say):
    N = hi - lo + 1
    return E(two(s, t) + f"In the system, $m$ is an integer from ${lo}$ to ${hi}$. For how many values of $m$ does the system have exactly one solution?",
             n(N - 1), [(n(N), "arith", "For one of these values the two lines have the same slope."), (n(1), "arith", "That is how many values do not give exactly one solution."), (n(N - 2), "arith", f"There are ${N}$ integers from ${lo}$ to ${hi}$, because both ends count."), (n(bad), "not-finished", "This is the value of $m$ that has to be left out.")],
             f"The system has exactly one solution when the slopes are different. {say} There are ${N}$ integers from ${lo}$ to ${hi}$, and the other ${N-1}$ all work.",
             "For which value of $m$ do the two lines have the same slope?", [f"Eq(Sum(Piecewise((0, Eq({d.replace('m', 'j')}, 0)), (1, True)), (j, {lo}, {hi})).doit(), {N-1})"])


# ---------------------------------------------------------------- F
G = Part("F", 2, "Stories with two unknowns",
         "Name the unknowns, then turn each fact into one equation.",
         "Write, read and solve the system behind a story.",
         "One equation often counts things. The other adds up their prices, lengths or masses.")


@G.kind("stripped-drill", 1, [(4, 6, 13, 62, "A café has $x$ tables with $4$ seats and $y$ tables with $6$ seats. There are $13$ tables and $62$ seats in total."),
                              (12, 20, 30, 456, "A shop packs $x$ small boxes with $12$ eggs each and $y$ large boxes with $20$ eggs each. It packs $30$ boxes and $456$ eggs in total."),
                              (45, 60, 28, 1500, "In a month a piano teacher gives $x$ lessons of $45$ minutes and $y$ lessons of $60$ minutes. She gives $28$ lessons that last $1500$ minutes in total.")])
def _(a, b, c, t, st):
    y = Q(t - a * c, b - a)
    x = c - y
    assert x > 0 and y > 0 and x.q == 1
    return E(f"{st} One equation of the system is $x + y = {c}$. Write the other equation.",
             f"${eq(a, b, t)}$", [(f"${eq(a, b, c)}$", "swap-totals"), (f"${eq(b, a, t)}$", "swap-unknowns", "The two coefficients are swapped. Check what $x$ and $y$ count."), (f"$x + y = {t}$", "swap-totals", "The numbers $x$ and $y$ must first be multiplied by the amount in each one."), (f"${a+b}(x + y) = {t}$", "arith", "Each of the two kinds has its own amount. They cannot be added together first.")],
             f"The first equation counts. The second adds up the amounts: ${a}$ for each $x$ and ${b}$ for each $y$, so ${eq(a, b, t)}$.",
             "What does the other total count? How much of it comes from each kind?", at(z(1, 1, c), z(a, b, t), x, y))


@G.kind("explain", 1, [(14, 20, 35, 370, "A school buys $x$ footballs and $y$ basketballs. The system describes the number of balls and the total cost in dollars.", "How many dollars more does one basketball cost than one football?"),
                       (35, 8, 12, 340, "A truck carries $x$ small boxes and $y$ large boxes. The system describes the number of boxes and their total mass in kilograms.", "How many kilograms heavier is one large box than one small box?"),
                       (40, 3, 5, 164, "Amina reads $x$ pages of poems and $y$ pages of a novel. The system describes the number of pages and the total time in minutes.", "How many minutes longer does she need for one page of the novel than for one page of poems?")])
def _(c, a, b, t, st, q):
    y = Q(t - a * c, b - a)
    x = c - y
    assert x > 0 and y > 0 and y.q == 1
    return E(two(f"x + y = {c}", eq(a, b, t)) + f"{st} {q}",
             n(b - a), [(n(b), "not-finished", "That is the amount for one of the second kind. The question asks for a difference."), (n(abs(y - x)), "swap-unknowns", "That is the difference between the numbers $x$ and $y$, not between the amounts for one of each."), (n(a + b), "sign", "The two amounts were added. The question asks for a difference."), (n(a), "not-finished", "That is the amount for one of the first kind.")],
             f"In ${eq(a, b, t)}$, the number ${a}$ is the amount for one of the first kind and ${b}$ is the amount for one of the second kind. The difference is ${b} - {a} = {b-a}$. There is no need to solve the system.",
             f"What do the numbers ${a}$ and ${b}$ mean in the second equation?", [is_(z(1, 1, c), z(a, b, t), f"({t} - {a}*{c})/y", b - a)])


@G.kind("find-the-mistake", 2, [("At a shelter there are three times as many cats as dogs, and $48$ animals in total.", "cats", "dogs", 3, 48), ("A parking lot has four times as many cars as motorcycles, and $60$ vehicles in total.", "cars", "motorcycles", 4, 60), ("A choir has twice as many girls as boys, and $42$ children in total.", "girls", "boys", 2, 42)])
def _(st, big_, small, k, t):
    y = Q(t, k + 1)
    x = k * y
    w = f"{'the shelter' if k == 3 else 'the parking lot' if k == 4 else 'the choir'}"
    return E(f"{st} With $x$ {big_} and $y$ {small}, a student writes $x + y = {t}$ and $y = {k}x$. One of these equations is wrong. How many {big_} are there really?",
             n(x), [(n(y), "reversed-words", f"This is what the wrong system gives for $x$. There must be more {big_} than {small}."), (n(Q(t, k)), "arith", f"The total was divided by ${k}$. The two groups together make ${k+1}$ equal parts."), (n(x - y), "not-finished", f"That is how many more {big_} than {small} there are."), (n(Q(t + k, 2)), "arith", f"“${k}$ times as many” does not mean “${k}$ more”.")],
             f"There are more {big_}, so $x = {k}y$. Then ${k}y + y = {t}$, $y = {y}$ and $x = {x}$.",
             f"Test $y = {k}x$ with $x = 1$. Are there more {big_} or more {small}?", at(z(1, 1, t), z(1, -k, 0), x, y))


@G.kind("modelling", 2, [("A museum sells student tickets for $5$ dollars and adult tickets for $9$ dollars. One day it sells $150$ tickets for $1030$ dollars.", "How many more student tickets than adult tickets does it sell?", 5, 9, 150, 1030, "tickets"),
                         ("A school trip uses vans with $12$ seats and buses with $40$ seats. There are $13$ vehicles with $296$ seats in total.", "How many more vans than buses are there?", 12, 40, 13, 296, "vehicles"),
                         ("In a quiz, a right answer gives $5$ points and a wrong answer takes away $2$ points. Diego answers all $20$ questions and gets $65$ points.", "How many more right answers than wrong answers does he have?", 5, -2, 20, 65, "answers")])
def _(st, q, a, b, c, t, w):
    y = Q(t - a * c, b - a)
    x = c - y
    assert x > y > 0 and y.q == 1
    return E(f"{st} {q}",
             n(x - y), [(n(x), "not-finished", "That is only the larger of the two numbers."), (n(y), "not-finished", "That is only the smaller of the two numbers."), (n(c), "not-finished", f"That is the total number of {w}."), (n(x - y + 1), "arith")],
             f"Let $x$ and $y$ be the two numbers of {w}. Then $x + y = {c}$ and ${eq(a, b, t)}$. The solution is $x = {x}$, $y = {y}$, and ${x} - {y} = {x-y}$.",
             f"Write one equation for the number of {w} and one for the other total.", [is_(z(1, 1, c), z(a, b, t), "x - y", x - y)])


@G.kind("figure", 2, [("burgers", "juices", "dollars", 7, 3, (2, 3), (4, 1), (3, 2)), ("pens", "notebooks", "dollars", 2, 5, (5, 2), (3, 4), (8, 6)), ("adults", "children", "dollars", 14, 9, (3, 5), (2, 3), (1, 2))])
def _(u, v, m, a, b, p, q, r):
    f = lambda t: a * t[0] + b * t[1]
    R = f(r)
    i, j = cross((p[0], q[0], r[0]), (p[1], q[1], r[1]))
    how = "take the average of the two totals" if i == Q(1, 2) else "add the two totals" if (i, j) == (1, 1) else "subtract the second total from the first"
    what = "ticket prices for three families" if u == "adults" else "three orders"
    same = "Each adult pays the same price, and so does each child." if u == "adults" else "The price of each item does not change."
    return E(f"The table shows {what}. {same}" + table([u.capitalize(), v.capitalize(), f"Total ({m})"], [[n(p[0]), n(p[1]), n(f(p))], [n(q[0]), n(q[1]), n(f(q))], [n(r[0]), n(r[1]), "?"]]) + f"What is the missing total, in {m}?",
             n(R), [(n(b * r[0] + a * r[1]), "swap-unknowns", "The two prices were swapped."), (n(a + b), "not-finished", "That is the price of one of each."), (n(abs(f(p) - f(q)) if abs(f(p) - f(q)) != R else f(p) + f(q)), "arith", "Compare the numbers in the last row with the first two rows."), (n(R + 1), "arith")],
             f"The first two rows give ${ex(*p, 'a', 'b')} = {f(p)}$ and ${ex(*q, 'a', 'b')} = {f(q)}$, so $a = {a}$ and $b = {b}$. The last total is ${terms(r[0], a, r[1], b)} = {R}$. A shorter way is to {how}.",
             "Use the first two rows as two equations. The two prices are the unknowns.", [is_(z(*p, f(p)), z(*q, f(q)), f"{r[0]}*x + {r[1]}*y", R)])


@G.kind("figure", 3, [("The graph shows the cost of a ride with two taxi companies, $A$ and $B$.", "Distance (km)", 3, 4, Q(3, 2), 10, 12, "for a ride of $12$ km", (0, 8), (0, 32), 1, 4),
                      ("The graph shows the cost of renting a bicycle from two shops, $A$ and $B$.", "Time (hours)", 4, 0, 2, 6, 10, "for $10$ hours", (0, 6), (0, 24), 1, 2),
                      ("The graph shows the total cost of joining two gyms, $A$ and $B$.", "Time (months)", 10, 10, 5, 30, 12, "for $12$ months", (0, 6), (0, 70), 1, 10)])
def _(st, xl, m, b, p, q, t, w, X, Y, xs, ys):
    x0 = Q(q - b) / (m - p)
    fa, fb = m * t + b, p * t + q
    d = fa - fb
    assert 0 < x0 < X[1] < t and d > 0
    return E(f"{st} Both costs continue to grow at the same rates. How much less, in dollars, does $B$ cost than $A$ {w}?",
             n(d), [(n(fb), "not-finished", "That is the cost with $B$. The question asks for the difference."), (n(fa), "not-finished", "That is the cost with $A$. The question asks for the difference."), (n((m - p) * t), "arith", "The costs at the start were left out. They are where the lines meet the vertical axis."), (n(abs(q - b)), "arith", "That is the difference at the start, not at the time asked for."), (n(d + 1), "arith")],
             f"$A$ starts at ${b}$ and grows by ${rat(m)}$ for each unit, so its cost is $y = {lin(m, b)}$. For $B$ it is $y = {lin(p, q)}$. At $x = {t}$ the costs are ${rat(fa)}$ and ${rat(fb)}$ dollars, and the difference is ${rat(d)}$ dollars.",
             "Write the equation of each line. Read where it starts and how fast it grows.", [f"Eq(({m}*{t} + {b}) - ({S(p)}*{t} + {q}), {S(d)})", f"Eq({m}*{S(x0)} + {b}, {S(p)}*{S(x0)} + {q})"],
             fig=plane(x=X, y=Y, data=True, xStep=xs, yStep=ys, xLabel=xl, yLabel="Cost (dollars)", lines=[(m, b, "A"), (p, q, "B")]))


@G.kind("figure", 3, [((2, 3), (3, 2), 10, 20, "A"), ((1, 3), (3, 1), 10, 30, "B"), ((1, 2), (2, 1), 12, 24, "A")])
def _(p, q, a, b, who):
    pc = lambda t: Q(a * t[0] + b * t[1], sum(t))
    c, d = pc(p), pc(q)
    assert c.q == d.q == 1
    A_, O_ = (a, b) if who == "A" else (b, a)
    N = sum(p)
    return E("Two salt solutions, $A$ and $B$, are mixed in two ways." + table(["Liters of $A$", "Liters of $B$", "Salt in the mixture"], [[n(t[0]), n(t[1]), f"${rat(v)}\\%$"] for t, v in ((p, c), (q, d))]) + f"What percent of solution ${who}$ is salt?",
             f"${A_}\\%$", [(f"${O_}\\%$", "swap-unknowns", f"That is the percent of salt in solution ${'B' if who == 'A' else 'A'}$."), (f"${rat((c + d) / 2)}\\%$", "averaged", "That is the average of the two mixtures. It does not describe either solution alone."), (f"${rat(abs(c - d))}\\%$", "arith", "That is only the difference between the two mixtures."), (f"${a+b}\\%$", "sign", "Percents of two different solutions cannot be added.")],
             f"Let $a$ and $b$ be the percents. Count the salt in each mixture: ${ex(*p, 'a', 'b')} = {N} \\cdot {c} = {N*c}$ and ${ex(*q, 'a', 'b')} = {N} \\cdot {d} = {N*d}$. The solution is $a = {a}$, $b = {b}$, so ${who}$ is ${A_}\\%$ salt.",
             "The amount of salt in a mixture is the salt from $A$ plus the salt from $B$.", [is_(f"(({p[0]}*x + {p[1]}*y)/{N} - {c})", f"(({q[0]}*x + {q[1]}*y)/{N} - {d})", "x" if who == "A" else "y", A_)])


@G.kind("modelling", 3, [(36, 2, 3, 30), (48, 3, 4, 42), (60, 2, 3, 100)])
def _(s, t, u, d):
    v, w = Q(s, t), Q(s, u)
    b, c = (v + w) / 2, (v - w) / 2
    h = d / b
    assert h.q == 1
    return E(f"A boat travels ${s}$ km down a river in ${t}$ hours and the same distance back up the river in ${u}$ hours. Its speed in still water and the speed of the river do not change. How many hours does the boat need for ${d}$ km on a lake with still water?",
             n(h), [(n(b), "not-finished", "That is the speed in still water, in km per hour. The question asks for a time."), (n(d / v), "one-equation", "That uses the speed down the river. A lake does not push the boat."), (n(d / w), "one-equation", "That uses the speed up the river. A lake does not slow the boat."), (n(c), "not-finished", "That is the speed of the river."), (n(h + 1), "arith")],
             f"Down the river $b + c = {s} \\div {t} = {rat(v)}$, and up the river $b - c = {s} \\div {u} = {rat(w)}$. Adding gives $2b = {rat(v+w)}$, so $b = {rat(b)}$ km per hour. The time on the lake is ${d} \\div {rat(b)} = {h}$ hours.",
             "The river adds its speed one way and takes it away the other way.", [is_(f"({t}*(x + y) - {s})", f"({u}*(x - y) - {s})", f"{d}/x", h)])


# ---------------------------------------------------------------- G
H = Part("G", 3, "Harder models and constants",
         "Turn every condition into an equation, even when it does not look like one.",
         "Build a system from indirect information and solve it.",
         "Say in words what each unknown means, write two equations, then answer the question that was asked.")


@H.kind("reverse", 3, [(2, 1, 5, 3), (3, -2, 4, 1), (-1, 4, 2, 3)])
def _(x, y, a, b):
    c, d = a * x + b * y, b * x + a * y
    return E(two(f"ax + by = {c}", f"bx + ay = {d}") + f"In the system, $a$ and $b$ are constants. The solution of the system is {P2(x, y)}. What is the value of $a$?",
             n(a), [(n(b), "swap-unknowns", "That is the value of $b$."), (n(-a), "sign"), (n(a + b), "not-finished", "That is $a + b$."), (n(a - b), "not-finished", "That is $a - b$."), (n(a * b), "arith")],
             f"Substitute the solution: ${ex(x, y, 'a', 'b')} = {c}$ and ${ex(y, x, 'a', 'b')} = {d}$. This is a new system for $a$ and $b$, with solution $a = {a}$, $b = {b}$.",
             "Put the two numbers in place of $x$ and $y$. Now $a$ and $b$ are the unknowns.", [is_(f"(({x})*x + ({y})*y - ({c}))", f"(({y})*x + ({x})*y - ({d}))", "x", a)])


@H.kind("reverse", 3, [((1, 1, 4), (1, -1, 2), (2, -1, 15)), ((1, 1, 1), (1, -1, 3), (3, 2, 20)), ((1, -1, 1), (1, 1, 7), (1, -2, 14))])
def _(p, q, l):
    x, y = cross(p, q)  # both times c
    k = l[0] * x + l[1] * y
    c = l[2] / k
    L = lambda t: f"{ex(t[0], t[1])} = {lin(t[2], 0, 'c')}"
    return E(two(L(p), L(q)) + f"In the system, $c$ is a constant. The solution of the system is a point on the line ${eq(*l)}$. What is the value of $c$?",
             n(c), [(n(x * c), "not-finished", "That is the $x$-coordinate of the solution."), (n(y * c), "not-finished", "That is the $y$-coordinate of the solution."), (n(-c), "sign"), (n(l[2]), "not-divided", f"Put both coordinates into ${eq(*l)}$ and collect the terms with $c$."), (n(c + 1), "arith")],
             f"Solve for $x$ and $y$ in terms of $c$: $x = {lin(x, 0, 'c')}$ and $y = {lin(y, 0, 'c')}$. On the line ${eq(*l)}$ this gives ${lin(k, 0, 'c')} = {l[2]}$, so $c = {rat(c)}$.",
             "Treat $c$ as a number and find $x$ and $y$ in terms of it.", [is_(f"({p[0]}*x + ({p[1]})*y - {p[2]}*{S(c)})", f"({q[0]}*x + ({q[1]})*y - {q[2]}*{S(c)})", f"{l[0]}*x + ({l[1]})*y", l[2])])


@H.kind("modelling", 3, [("A two-digit number is $4$ times the sum of its digits.", (10 - 4, 1 - 4, 0), 27, 36), ("A two-digit number is $7$ times the sum of its digits.", (10 - 7, 1 - 7, 0), -36, 84), ("The sum of the digits of a two-digit number is $13$.", (1, 1, 13), 45, 49)])
def _(st, p, d, N):
    t, u = N // 10, N % 10
    q = (-9, 9, d)
    e1 = {(6, -3, 0): "10t + u = 4(t + u)", (3, -6, 0): "10t + u = 7(t + u)", (1, 1, 13): "t + u = 13"}[p]
    return E(f"{st} When its digits are written in the opposite order, the new number is ${abs(d)}$ {'greater' if d > 0 else 'less'} than the original number. What is the original number?",
             n(N), [(n(10 * u + t), "swap-unknowns", "That is the new number. The question asks for the original one."), (n(t + u), "not-finished", "That is the sum of the digits."), (n(N + 9), "arith", "Check this number in both facts. The digits must differ by the right amount."), (n(N - 9), "arith", "Check this number in both facts.")],
             f"Let $t$ be the tens digit and $u$ the ones digit. Then ${e1}$ and $(10u + t) - (10t + u) = {d}$, so $u - t = {d//9}$. The solution is $t = {t}$, $u = {u}$, and the number is ${N}$.",
             "With tens digit $t$ and ones digit $u$, the number is $10t + u$. What is the new number?", [is_(z(*p), z(*q), "10*x + y", N), f"Eq({10*u+t} - {N}, {d})"])


@H.kind("modelling", 3, [("Ana", "Ben", "cards", 6, 2), ("Mei", "Tom", "stamps", 8, 3), ("Sara", "Ali", "coins", 5, 2)])
def _(p, q, w, g, k):
    a, b = cross((1, -1, 2 * g), (1, -k, -g * (k + 1)))
    assert a - g == b + g and a + g == k * (b - g) and b > g
    tw = {2: "twice", 3: "three times"}[k]
    return E(f"{p} and {q} collect {w}. If {p} gives {q} ${g}$ {w}, they have the same number. If instead {q} gives {p} ${g}$ {w}, then {p} has {tw} as many as {q}. How many {w} does {p} have now?",
             n(a), [(n(b), "swap-unknowns", f"That is how many {q} has."), (n(a - g), "not-finished", f"That is what {p} has after giving away ${g}$."), (n(a + g), "not-finished", f"That is what {p} has after getting ${g}$ more."), (n(a + b), "not-finished", "That is how many they have together.")],
             f"With $a$ for {p} and $b$ for {q}: $a - {g} = b + {g}$ and $a + {g} = {k}(b - {g})$. The first gives $a = b + {2*g}$. Then $b + {3*g} = {k}b - {k*g}$, so $b = {b}$ and $a = {a}$.",
             f"When {p} gives ${g}$ away, one number goes down by ${g}$ and the other goes up by ${g}$.", at(f"((x - {g}) - (y + {g}))", f"((x + {g}) - {k}*(y - {g}))", a, b))


@H.kind("figure", 4, [("A sports club had $500$ members last year and has $520$ this year. The table shows how the two groups changed.", "Juniors", "Adults", 500, 520, 10, -5, "How many juniors are there this year?"),
                      ("A café sold $400$ drinks last week and $440$ this week. The table shows how the two kinds changed.", "Cold drinks", "Hot drinks", 400, 440, 20, -5, "How many cold drinks did it sell this week?"),
                      ("A farm had $600$ fruit trees last year and has $654$ this year. The table shows how the two kinds changed.", "Apple trees", "Plum trees", 600, 654, 5, 15, "How many apple trees are there this year?")])
def _(st, u, v, s, t, p, q, ask):
    x, y = cross((1, 1, s), (Q(100 + p, 100), Q(100 + q, 100), t))
    X, Y = x * Q(100 + p, 100), y * Q(100 + q, 100)
    assert X.q == Y.q == x.q == 1 and x > 0 and y > 0
    g = lambda k: f"${abs(k)}\\%$ {'more' if k > 0 else 'fewer'}"
    return E(f"{st}{table(['', 'Change'], [[u, g(p)], [v, g(q)]])}{ask}",
             n(X), [(n(x), "not-finished", "That is the number before the change. The question asks for the number after it."), (n(Y), "swap-unknowns", "That is the number for the other group."), (n(y), "swap-unknowns", "That is the other group, before the change."), (n(Q(t * (100 + p), 200)), "averaged", "The two groups are not equal in size, so the total cannot be split in half.")],
             f"Before the change let there be $x$ in the first group and $y$ in the second. Then $x + y = {s}$ and ${(100+p)/100:g}x + {(100+q)/100:g}y = {t}$. The solution is $x = {x}$, $y = {y}$. After the change the first group is ${(100+p)/100:g} \\cdot {x} = {X}$.",
             "Use the numbers before the change as the unknowns. Then write the total after the change.", [is_(z(1, 1, s), f"({S(Q(100+p, 100))}*x + {S(Q(100+q, 100))}*y - {t})", f"{S(Q(100+p, 100))}*x", X)])


@H.kind("modelling", 4, [("The mean score of class $A$ on a test is $70$, and the mean score of class $B$ is $85$. The mean score of all students in the two classes is $79$.", "B", "A", 70, 85, 79, 6),
                         ("The mean age of the singers in choir $A$ is $64$ years, and in choir $B$ it is $24$ years. The mean age of all singers in the two choirs is $39$ years.", "B", "A", 64, 24, 39, 8),
                         ("The mean mass of the melons in crate $A$ is $5$ kg, and in crate $B$ it is $2$ kg. The mean mass of all melons in the two crates is $3$ kg.", "B", "A", 5, 2, 3, 7)])
def _(st, u, v, a, b, m, d):
    x, y = cross((a - m, b - m, 0), (-1, 1, d))
    assert x.q == y.q == 1 and x > 0
    w = {70: ("class", "students", "How many students are in the two classes together?"), 64: ("choir", "singers", "How many singers are in the two choirs together?"), 5: ("crate", "melons", "How many melons are in the two crates together?")}[a]
    c = w[0].capitalize()
    return E(f"{st} {c} $B$ has ${d}$ more {w[1]} than {w[0]} $A$. {w[2]}",
             n(x + y), [(n(x), "not-finished", f"That is {w[0]} $A$ only."), (n(y), "not-finished", f"That is {w[0]} $B$ only."), (n(2 * y), "arith", f"The two numbers are not equal. {c} $A$ has ${d}$ fewer."), (n(x + y + d), "arith")],
             f"Let $x$ and $y$ be the numbers of {w[1]} in $A$ and $B$. The total is the same counted both ways: ${ex(a, b)} = {m}(x + y)$, so ${lin(abs(a-m), 0)} = {lin(abs(b-m), 0, 'y')}$. With $y = x + {d}$ this gives $x = {x}$, $y = {y}$, and ${x} + {y} = {x+y}$.",
             "The sum of all values is the mean times how many there are. Write it for both groups and for everyone.", [is_(f"(({a}*x + {b}*y) - {m}*(x + y))", z(-1, 1, d), "x + y", x + y)])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, "Challenge",
          "Each problem needs an idea before any calculation.",
          "Combine the ideas of the unit in unfamiliar problems.",
          "Ask what stays true, what the condition says about the lines, and what does not need to be found.")


@X_.kind("reverse", 4, [("kx + 8y = 16", "2x + ky = 8", (8, 16, 2, 8), False), ("kx + 3y = 6", "12x + ky = -12", (3, 6, 12, -12), False), ("kx + 5y = 10", "20x + ky = 20", (5, 10, 20, 20), True)])
def _(s, t, p, inf):
    b, c, d, f = p  # kx + by = c, dx + ky = f
    from sympy import sqrt
    r = int(sqrt(b * d))
    assert r * r == b * d
    same = [k for k in (r, -r) if k * f == c * d]
    none = [k for k in (r, -r) if k * f != c * d]
    assert len(same) == len(none) == 1
    A_, O_ = (same[0], none[0]) if inf else (none[0], same[0])
    what = "infinitely many solutions" if inf else "no solution"
    other = "no solution" if inf else "infinitely many solutions"
    return E(two(s, t) + f"In the system, $k$ is a constant. For what value of $k$ does the system have {what}?",
             n(A_), [(n(O_), "constants-ignored", f"The slopes are equal for this value too, but the constants then give {other}."), (n(b * d), "not-finished", "That is $k^2$."), (n(0), "arith", "With $k = 0$ one line is horizontal and the other is vertical, so there is one solution."), (n(Q(c * d, f) if abs(Q(c * d, f)) != r else r + 1), "arith")],
             f"The variable terms are proportional when $k \\cdot k = {b} \\cdot {d}$, so $k = {r}$ or $k = {-r}$. Test each value in the constants. With $k = {same[0]}$ both equations are the same line. With $k = {none[0]}$ the lines are parallel. So $k = {A_}$.",
             "Two values of $k$ make the slopes equal. Check the constants for each of them.", [f"Eq(({A_})**2, {b}*{d})", f"{'Eq' if inf else 'Ne'}(({A_})*({f}), {c}*{d})", f"{'Ne' if inf else 'Eq'}(({O_})*({f}), {c}*{d})"])


@X_.kind("multi-step", 4, [(1, 12), (2, 20), (3, 18)])
def _(a, c):
    ks = [k for k in range(1, c + 1) if c % (k + a) == 0]
    divs = [i for i in range(1, c + 1) if c % i == 0]
    v = [k + a for k in ks]
    lis = ", ".join(f"${i}$" for i in v[:-1]) + f" and ${v[-1]}$"
    return E(two("y = kx", f"{ex(a, 1)} = {c}") + "In the system, $k$ is a positive integer. For how many values of $k$ is the $x$-coordinate of the solution an integer?",
             n(len(ks)), [(n(len(divs)), "arith", f"That is how many positive divisors ${c}$ has. Not all of them can equal $k + {a}$ when $k$ is positive."), (n(len(ks) + 1 if len(ks) + 1 != len(divs) else len(ks) - 1), "arith", f"List the values of $k + {a}$ again. The smallest possible one is ${a+1}$."), (n(ks[-1]), "not-finished", "That is the largest value of $k$, not how many values there are."), (n(c), "arith")],
             f"Substitute: $(k + {a})x = {c}$, so $x = {F(c, f'k + {a}')}$. This is an integer when $k + {a}$ divides ${c}$. Since $k$ is at least $1$, $k + {a}$ is at least ${a+1}$. It can be {lis}, so there are ${len(ks)}$ values.",
             "Find $x$ in terms of $k$. When is that fraction an integer?", [f"Eq(Sum(Piecewise((1, Eq(Mod({c}, j + {a}), 0)), (0, True)), (j, 1, {c})).doit(), {len(ks)})"])


@X_.kind("multi-step", 5, [((3, 4), "3c + 4", (2, -1, 2), -2, (1, 1)), ((-1, 5), "10 - c", (1, 1, 4), 2, (1, 2)), ((2, -3), "2c + 3", (3, 1, 3), -3, (1, -1))])
def _(p, rhs, q, bad, f):
    x, y = p
    L = f"cx {'-' if f[1] < 0 else '+'} {lin(abs(f[1]), 0, 'y')} = {rhs}"
    r = rhs.replace("c", "*c") if rhs[0] != "1" else rhs
    return E(two(L, eq(*q)) + f"In the system, $c$ is a constant. For every value of $c$ except ${bad}$, the system has the same solution. What is this solution $(x,\\ y)$?",
             P2(x, y), [(P2(y, x), "swap-xy"), (P2(-x, -y), "sign"), (P2(x, -y), "sign"), (P2(x + 1, y + 1), "one-equation", "Substitute this pair into both equations and try two different values of $c$.")],
             f"Collect the terms with $c$: the first equation is $c({lin(1, -x)}) {'-' if f[1] < 0 else '+'} {lin(abs(f[1]), 0, 'y')} = {f[1]*y}$. When $x = {x}$ the terms with $c$ disappear, whatever $c$ is, and what is left gives $y = {y}$. The pair {P2(x, y)} also satisfies ${eq(*q)}$.",
             "Try two easy values of $c$, or collect the terms with $c$ in the first equation.", [f"Eq(expand(c*({x}) + ({f[1]})*({y}) - ({r})), 0)", f"Eq(({q[0]})*({x}) + ({q[1]})*({y}), {q[2]})", f"Eq(({bad})*({q[1]}) - ({f[1]})*({q[0]}), 0)"])


@X_.kind("find-the-mistake", 5, [(2, 3, 13, 2, 4, 16, (-2, 5), (5, 1), ("Anar", "Nadia")), (3, 2, 10, 5, 2, 18, (2, 4), (2, 2), ("Pavel", "Rosa")), (3, -1, -11, 4, 2, 2, (-1, 3), (-3, 2), ("Hana", "Marco"))])
def _(A_, b1, c1, a2, B_, c2, P1, P2_, names):
    x, y = cross((A_, b1, c1), (a2, B_, c2))
    s, t = f"ax {'-' if b1 < 0 else '+'} {lin(abs(b1), 0, 'y')} = {c1}", f"{lin(a2, 0)} + by = {c2}"
    u, v = names
    return E(two(s, t) + f"Two students solve this system, where $a$ and $b$ are constants. {u} copies $a$ wrongly and gets {P2(*P1)}. {v} copies $b$ wrongly and gets {P2(*P2_)}. They make no other mistakes. What is the correct solution $(x,\\ y)$?",
             P2(x, y), [(P2(*P1), "one-equation", f"This is what {u} got. It satisfies only the second equation."), (P2(*P2_), "one-equation", f"This is what {v} got. It satisfies only the first equation."), (P2(Q(P1[0] + P2_[0], 2), Q(P1[1] + P2_[1], 2)), "averaged", "The middle of two wrong answers has no reason to be right."), (P2(y, x), "swap-xy")],
             f"{u} used the correct second equation, so {P2(*P1)} satisfies it: this gives $b = {B_}$. {v} used the correct first equation, so {P2(*P2_)} gives $a = {A_}$. Now solve ${eq(A_, b1, c1)}$ and ${eq(a2, B_, c2)}$: $x = {rat(x)}$, $y = {rat(y)}$.",
             f"The equation that {u} copied correctly is still true for {u}'s answer.", [f"Eq(({a2})*({P1[0]}) + ({B_})*({P1[1]}), {c2})", f"Eq(({A_})*({P2_[0]}) + ({b1})*({P2_[1]}), {c1})", *at(z(A_, b1, c1), z(a2, B_, c2), x, y)])


PARTS = [A, B, C, D, E_, G, H, X_]
