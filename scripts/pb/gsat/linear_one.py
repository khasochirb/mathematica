# -*- coding: utf-8 -*-
"""SAT Math · Linear equations in one variable.

Skill: solve any equation that is linear in one unknown, see the block the
question asks for, decide between none, one and all solutions, and find the
one equation inside a figure, a table or a story.
What goes wrong: a factor or a minus sign that reaches only the first term, a
whole number left out when fractions are cleared, dividing by an expression
that may be zero, "no solution" read as x = 0, answering with the letter
instead of the quantity asked for.
Can do it: work back to an unknown constant from a fact about the solutions,
and set up one equation for a quantity that is described in two ways.
"""
from bank_kit import E, F, Part, Q, S, WHY, _named, dec, geo_fig, lin, plane, rat, seg, sg, table
from math import gcd

ENGLISH = True
UNIT, PREFIX = "linear-equations-one-variable", "sat-l1"
TITLE = "Linear Equations in One Variable"
BLURB = "Seeing the block a question asks for, clearing fractions, working back to an unknown constant, equations with no solution or every solution, and the one equation inside a figure, a table or a story."
MASTERY = {
    "skill": "Solve a linear equation in one variable, decide how many solutions it has, and write one from a figure, a table or a story.",
    "mistakes": [
        "Multiplying only the first term in the brackets, or losing the minus sign on the second.",
        "Clearing fractions without multiplying the whole numbers too.",
        "Dividing both sides by an expression that can be zero.",
        "Reading “no solution” as $x = 0$.",
        "Giving the value of the letter when the question asks for another quantity.",
    ],
    "canDo": "Find an unknown constant from a fact about the solutions, and turn a quantity described in two ways into one equation.",
}
WHY.update({
    "wrong-quantity": "That is another quantity from this problem. Read the last sentence again.",
    "sign": "A sign was lost on the way.",
    "arith": "There is a slip in the working. Put your answer back into the problem to check it.",
    "distribute-first-term-only": "The factor in front of the brackets multiplies every term inside.",
    "minus-before-brackets": "The minus sign changes the sign of every term it stands in front of.",
    "whole-not-multiplied": "Every term must be multiplied, the whole numbers too.",
    "inverse": "The division was done the wrong way round.",
    "subtracted-factor": "The factor multiplies, so undo it by dividing, not by subtracting.",
    "constants-matched": "Here the constant terms were made equal. First compare the coefficients of the variable.",
    "one-side-only": "There are terms with the variable on both sides. All of them count.",
    "other-part": "That is the other part of the total.",
    "decimal-slip": "The decimal point moved by one place.",
    "fee-forgotten": "One fixed amount was left out of the equation.",
    "percent-of-wrong": "The percent is taken of the original amount, not of the final one.",
})


def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def money(v):
    """5.2 -> 5.20, whole dollars stay whole."""
    v = Q(v)
    return rat(v) if v.q == 1 else f"{float(v):.2f}"


def ws(*w, f=n):
    return [(f(v), *r) for v, *r in w]


def sy(m, b, x="x"):
    return f"({S(m)}*{x}+({S(b)}))"


def holds(L, R, v, x="x"):
    return f"Eq(({L}).subs({x}, {S(v)}), ({R}).subs({x}, {S(v)}))"


def many(k, one, more):
    return one if k == 1 else more


# ---------------------------------------------------------------- A
A = Part("A", 1, "See the block",
         "Look at what the question asks for before you start to solve.",
         "Treat an expression that repeats as one unknown, and check each step of a solution.",
         "If the same brackets appear more than once, call them $u$ and solve for $u$ first.")


@A.kind("direct", 1, [(5, 2, 2, -3, 6), (7, -3, 3, 4, 5), (Q(1, 2), Q(1, 4), 4, 1, 12)])
def _(p, q, a, b, u):
    t, s, B = (p + q) * u, p + q, lin(a, b)
    x = Q(u - b, a)
    return E(f"If ${rat(p)}({B}) {'-' if q < 0 else '+'} {rat(abs(Q(q)))}({B}) = {rat(t)}$, what is the value of ${B}$?",
             n(u), ws((x, "wrong-quantity", f"That is the value of $x$. The question asks for ${B}$."), (t - s, "subtracted-factor"), (Q(t) / (p - q), "sign", "The two coefficients were combined with the wrong sign."), (t * s, "inverse", "Divide by the combined coefficient instead of multiplying.")),
             f"Let $u = {B}$. Then ${lin(p, 0, 'u')} {'-' if q < 0 else '+'} {lin(abs(Q(q)), 0, 'u')} = {lin(s, 0, 'u')} = {rat(t)}$, so $u = {u}$.",
             "The same brackets appear twice. Treat them as one unknown $u$ and combine the two terms.", [holds(f"{S(p)}*{sy(a, b)}+({S(q)})*{sy(a, b)}", S(t), x), f"Eq(({sy(a, b)}).subs(x, {S(x)}), {u})"])


@A.kind("compare", 2, [(6, -10, 14, Q(3, 2)), (8, 12, 20, Q(3, 4)), (10, -15, 35, Q(-2, 5))])
def _(a, b, c, r):
    A_, B_ = a * r, b * r
    x = Q(c - b, a)
    return E(f"If ${lin(a, b)} = {c}$, what is the value of ${lin(A_, B_)}$?",
             n(c * r), ws((x, "wrong-quantity", "That is the value of $x$."), (c + B_ - b, "arith", "Only the difference of the constant terms was used. The $x$ terms differ too."), (Q(c) / r, "inverse"), (c, "wrong-quantity", "The two expressions are not equal. One is a multiple of the other."), (A_ * x, "arith", f"That is only the $x$ term, ${lin(A_, 0)}$.")),
             f"${lin(A_, B_)} = {rat(r) if r > 0 else rat(r)}({lin(a, b)})$, so its value is ${rat(r)} \\cdot {c} = {rat(c * r)}$.",
             "Compare the two expressions term by term. What number takes the first to the second?", [f"Eq(expand({S(r)}*{sy(a, b)}), {sy(A_, B_)})", f"Eq(({sy(A_, B_)}).subs(x, {S(x)}), {S(c * r)})", holds(sy(a, b), S(c), x)])


@A.kind("direct", 2, [(4, 7, 3, 50), (9, 2, 5, -42), (6, 5, -3, 8)])
def _(h, p, q, r):
    u = Q(-r, p + q)
    x = u + h
    return E(f"If ${p}({h} - x) = {lin(q, 0, f'(x - {h})')} {sg(r)}$, what is the value of $x - {h}$?",
             n(u), ws((-u, "sign", f"That is the value of ${h} - x$."), (x, "wrong-quantity", "That is the value of $x$."), (Q(r, p - q), "minus-before-brackets", f"${h} - x$ and $x - {h}$ are not equal. They are opposites."), (r, "arith")),
             f"Let $u = x - {h}$. Then ${h} - x = -u$, so ${-p}u = {lin(q, 0, 'u')} {sg(r)}$, ${-p - q}u = {r}$ and $u = {rat(u)}$.",
             f"How is ${h} - x$ related to $x - {h}$?", [holds(f"{p}*({h}-x)", f"{q}*(x-{h})+({r})", x), f"Eq({S(x)}-{h}, {S(u)})"])


STEPS = [
    (["8 - 3(x - 2) = 5x - 10", "8 - 3x - 6 = 5x - 10", "2 - 3x = 5x - 10", "12 = 8x", "x = \\frac{3}{2}"], 2, "$-3 \\cdot (-2) = 6$, so line $2$ should be $8 - 3x + 6 = 5x - 10$", 3, "8-3*(x-2)", "5*x-10", "8-3*x-6", "5*x-10"),
    (["4(x - 1) + 3 = 9 - x", "4x - 4 + 3 = 9 - x", "4x - 1 = 9 - x", "3x = 10", "x = \\frac{10}{3}"], 4, "Adding $x$ to both sides gives $5x$, so line $4$ should be $5x = 10$", 2, "4*x-1", "9-x", "3*x", "10"),
    (["5(x - 2) = 2x + 8", "5x - 10 = 2x + 8", "7x - 10 = 8", "7x = 18", "x = \\frac{18}{7}"], 3, "Subtracting $2x$ from both sides leaves $3x$, so line $3$ should be $3x - 10 = 8$", 6, "5*x-10", "2*x+8", "7*x-10", "8")]


@A.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    L, k, fix, x, a, b, c, e = STEPS[i]
    good = {2: "That line follows correctly from the line above it.", 3: "That line follows correctly from the line above it.", 4: "That line follows correctly from the line above it.", 5: "That line follows from the line above it."}
    late = "By then the solution is already wrong. The first mistake comes earlier."
    return E(f"A student solves an equation. One line does not follow from the line above it. Write the number of that line.{table(['Line', 'Work'], [[f'${j + 1}$', f'${t}$'] for j, t in enumerate(L)])}",
             n(k), [(n(j), "arith", late if j > k else good[j]) for j in (2, 3, 4, 5) if j != k],
             f"{fix}. The correct solution is $x = {x}$.",
             f"Find the true solution first. The last line that it satisfies comes just before the mistake.", [holds(a, b, x), f"Ne(({c}).subs(x, {x}), ({e}).subs(x, {x}))"])


@A.kind("figure", 2, [(3, 5, 1, 19), (2, 9, 4, 3), (5, 2, 2, 14)])
def _(a, b, c, e):
    x = Q(e - b, a - c)
    T = a * x + b
    assert x > 0 and T == c * x + e
    P, O, k = {}, [], Q(20) / T

    def bar(y, m, r, ends):
        cuts = [x * i for i in range(m + 1)] + [T]
        for i, v in enumerate(cuts):
            nm = ends[0] if i == 0 else ends[1] if i == m + 1 else f"{ends[0]}{i}"
            P[nm] = (v * k, y)
            P[nm + "u"], P[nm + "d"] = (v * k, y + 0.35), (v * k, y - 0.35)
            O.append(seg(nm + "u", nm + "d"))
        nms = [ends[0]] + [f"{ends[0]}{i}" for i in range(1, m + 1)] + [ends[1]]
        for i in range(m + 1):
            O.append(seg(nms[i], nms[i + 1], "x" if i < m else str(r)))
    bar(4, a, b, "AB"), bar(0, c, e, "CD")
    return E("In the figure, segments $AB$ and $CD$ have the same length. What is that length?",
             n(T), ws((x, "wrong-quantity", "That is the value of $x$."), (b + e, "arith", "The two known pieces lie on different segments."), (a * x, "arith", "The last piece of $AB$ was not added."), (Q(e + b, a - c), "sign", "Take the known pieces away from each other, do not add them.")),
             f"${lin(a, b)} = {lin(c, e)}$, so ${lin(a - c, 0)} = {e - b}$ and $x = {rat(x)}$. The length is ${a} \\cdot {rat(x)} + {b} = {rat(T)}$.",
             "Write the length of each segment with $x$ and set them equal.", [holds(sy(a, b), sy(c, e), x), f"Eq({a}*{S(x)}+{b}, {S(T)})"],
             fig=geo_fig(P, O, show=("A", "B", "C", "D"), height=170))


# ---------------------------------------------------------------- B
B = Part("B", 1, "Fractions and decimals",
         "Multiply every term by the same number, and keep brackets round each numerator.",
         "Clear fractions and decimals without losing a term or a sign.",
         "Multiply both sides by the least common denominator, then remove the brackets.")


@B.kind("stripped-drill", 1, [("\\frac{3x}{8} - \\frac{5}{6} = \\frac{x}{4}", (8, 6, 4), "3*x/8-Rational(5,6)-x/4"), ("\\frac{x}{10} + 2 = \\frac{7x}{15} - \\frac{1}{6}", (10, 15, 6), "x/10+2-7*x/15+Rational(1,6)"), ("\\frac{2x}{9} = \\frac{5}{12} - \\frac{x}{6}", (9, 12, 6), "2*x/9-Rational(5,12)+x/6")])
def _(t, D, s):
    l = 1
    for v in D:
        l = l * v // gcd(l, v)
    return E(f"Both sides of ${t}$ are multiplied by the same positive integer so that no fractions remain. What is the smallest such integer?",
             n(l), ws((D[0] * D[1] * D[2], "arith", "That works, but it is not the smallest."), (max(D), "arith", "That is the largest denominator. The other denominators do not all divide it."), (sum(D), "arith", "The denominators were added. Look for a common multiple."), (2 * l, "arith", "That works, but half of it works too.")),
             f"The least common multiple of ${D[0]}$, ${D[1]}$ and ${D[2]}$ is ${l}$.",
             "Every denominator must divide the number.", [f"Eq(ilcm({D[0]}, {D[1]}, {D[2]}), {l})", f"Eq(denom(together({l}*({s}))), 1)"])


@B.kind("direct", 2, [(1, 5, 3, 1, -3, 4, 3), (2, -1, 3, 1, 4, 2, 0), (3, 1, 4, 1, -5, 2, 3)])
def _(a, b, p, c, e, q, r):
    l = p * q // gcd(p, q)
    u, v = l // p, l // q
    x = Q(l * r - u * b + v * e, u * a - v * c)
    return E(f"What value of $x$ satisfies the equation $\\frac{{{lin(a, b)}}}{{{p}}} - \\frac{{{lin(c, e)}}}{{{q}}} = {r}$?",
             n(x), ws((Q(l * r - u * b - v * e, u * a - v * c), "minus-before-brackets", "The minus sign belongs to the whole second fraction, so it changes both terms of the numerator."), (Q(l * r - u * b - v * e, u * a + v * c), "sign", "The second fraction is subtracted, not added."), (Q(r - u * b + v * e, u * a - v * c), "whole-not-multiplied"), (Q(l * r - b + e, u * a - v * c), "distribute-first-term-only"), (-x, "sign")),
             f"Multiply by ${l}$: ${lin(u, 0, f'({lin(a, b)})')} - {lin(v, 0, f'({lin(c, e)})')} = {l * r}$. So ${lin(u * a, u * b)} - {lin(v * c, 0)} {sg(-v * e)} = {l * r}$ and $x = {rat(x)}$.",
             "Put each numerator in brackets when you multiply by the common denominator.", [holds(f"{sy(a, b)}/{p}-{sy(c, e)}/{q}", str(r), x)])


@B.kind("direct", 2, [(5, 12, 200, 50), (30, 45, 60, 20), (8, 3, 500, 300)])
def _(p, q, T, x):
    c = Q(p * x + q * (T - x), 100)
    return E(f"If ${dec(Q(p, 100))}x + {dec(Q(q, 100))}({T} - x) = {dec(c)}$, what is the value of $x$?",
             n(x), ws((T - x, "other-part", f"That is the value of ${T} - x$."), (x * 10, "decimal-slip"), (Q(x, 10), "decimal-slip"), (Q(T, 2), "arith")),
             f"Multiply by $100$: ${p}x + {q}({T} - x) = {rat(100 * c)}$. Then ${p}x + {q * T} - {q}x = {rat(100 * c)}$, so ${lin(p - q, 0)} = {rat(100 * c - q * T)}$ and $x = {x}$.",
             "Multiply every term by $100$. The factor in front of the brackets changes, the numbers inside do not.", [holds(f"{S(Q(p, 100))}*x+{S(Q(q, 100))}*({T}-x)", S(c), x)])


@B.kind("find-the-mistake", 2, [("Lena", 4, 3, 6, 5), ("Omar", 2, 1, 5, 4), ("Ruth", 3, 7, 4, 5)])
def _(who, p, a, q, b):
    l = p * q // gcd(p, q)
    u, v = l // p, l // q
    x, bad = Q(l * (b - a), u - v), Q(b - a, u - v)
    return E(f"To solve $\\frac{{x}}{{{p}}} + {a} = \\frac{{x}}{{{q}}} + {b}$, {who} multiplies by ${l}$ and writes ${lin(u, a)} = {lin(v, b)}$. This equation is wrong. What is the correct solution of the original equation?",
             n(x), ws((bad, "whole-not-multiplied", f"That solves the wrong equation. The numbers ${a}$ and ${b}$ must be multiplied by ${l}$ too."), (Q(l * b - a, u - v), "whole-not-multiplied", f"Only one of the two whole numbers was multiplied by ${l}$."), (Q(l * (b - a), u + v), "sign", "The $x$ terms are on different sides, so subtract them."), (-x, "sign"), (l * (b - a) + 1, "arith")),
             f"The whole numbers must be multiplied too: ${lin(u, l * a)} = {lin(v, l * b)}$. So " + (f"${lin(u - v, 0)} = {l * (b - a)}$ and " if u - v != 1 else "") + f"$x = {rat(x)}$.",
             f"Check each of the four terms. Was it multiplied by ${l}$?", [holds(f"x/{p}+{a}", f"x/{q}+{b}", x), f"Ne({S(bad)}/{p}+{a}, {S(bad)}/{q}+{b})"])


@B.kind("reverse", 2, [(5, 20, 4), (3, 12, 2), (6, -18, 9)])
def _(p, x, k):
    s = Q(x, p) + Q(x, k)
    r = Q(x, k)
    return E(f"In the equation $\\frac{{x}}{{{p}}} + \\frac{{x}}{{k}} = {rat(s)}$, $k$ is a constant. The solution of the equation is $x = {x}$. What is the value of $k$?",
             n(k), ws((r, "wrong-quantity", "That is the value of the whole fraction $\\frac{x}{k}$."), (Q(r, x), "inverse"), (s, "arith", "That is the right side of the equation, not $k$."), (-k, "sign"), (k + p, "arith")),
             f"$\\frac{{{x}}}{{{p}}} = {rat(Q(x, p))}$, so $\\frac{{{x}}}{{k}} = {rat(s)} - {rat(Q(x, p)) if x > 0 else '(' + rat(Q(x, p)) + ')'} = {rat(r)}$ and $k = {k}$.",
             "Put the solution in place of $x$. Then only $k$ is unknown.", [f"Eq(Rational({x},{p})+Rational({x},{k}), {S(s)})"])


@B.kind("multi-step", 3, [(2, 3, 6, 5), (3, 4, 9, 2), (2, 5, -10, 3)])
def _(p, q, a, c):
    x = Q(p * q * c - a, q - 1)
    return E(f"What is the solution of $\\frac{{1}}{{{p}}}\\left(x - \\frac{{1}}{{{q}}}({lin(1, -a)})\\right) = {c}$?",
             n(x), ws((Q(p * q * c + a, q - 1), "minus-before-brackets"), (Q(q * c - a, q - 1), "arith", f"The factor $\\frac{{1}}{{{p}}}$ was dropped without multiplying the right side by ${p}$."), (Q(p * q * c - a, q + 1), "sign", "The fraction with $x$ is subtracted from $x$, not added to it."), (p * c, "wrong-quantity", "That is the value of the large brackets.")),
             f"Multiply by ${p}$: $x - \\frac{{1}}{{{q}}}({lin(1, -a)}) = {p * c}$. Multiply by ${q}$: ${q}x - ({lin(1, -a)}) = {p * q * c}$, so ${lin(q - 1, a)} = {p * q * c}$ and $x = {rat(x)}$.",
             "Work from the outside. Remove the outer fraction first.", [holds(f"(x-(x-({a}))/{q})/{p}", str(c), x)])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Unknown constants",
         "A constant is a fixed number you do not know yet. Use what is said about the solution.",
         "Work back from a fact about the solution to a constant in the equation.",
         "Put the known solution in place of $x$ and solve for the constant.")


@C.kind("reverse", 1, [(4, 1, 2, 3, 7, 3), (3, -5, 1, 3, 1, -2), (-2, 7, 3, -10, 5, 4)])
def _(a, b, c, e, x, k):
    r = c * x + e - b
    return E(f"In the equation ${a}(x - k) {sg(b)} = {lin(c, e)}$, $k$ is a constant. The solution of the equation is $x = {x}$. What is the value of $k$?",
             n(k), ws((-k, "sign"), (x - k, "wrong-quantity", "That is the value of $x - k$."), (x, "wrong-quantity", "That is the solution $x$, not $k$."), (x + Q(r, a), "sign", "$k$ is subtracted from $x$ in the brackets.")),
             f"With $x = {x}$ the right side is ${c * x + e}$. So ${a}({x} - k) = {r}$, ${x} - k = {rat(Q(r, a))}$ and $k = {k}$.",
             f"Replace every $x$ by ${x}$.", [f"Eq({a}*({x}-({k}))+({b}), {c}*{x}+({e}))"])


@C.kind("multi-step", 2, [(5, -3, 2, 9, 6, 3, 14), (7, 4, 4, -5, -1, 2, -13), (1, 10, 6, -5, 8, 9, -7)])
def _(a, b, c, e, f, g, h):
    x = Q(e - b, a - c)
    k = Q(g * x + h - f, x)
    assert k.q == 1
    return E(f"The equations ${lin(a, b)} = {lin(c, e)}$ and $kx {sg(f)} = {lin(g, h)}$ have the same solution. What is the value of the constant $k$?",
             n(k), ws((x, "wrong-quantity", "That is the common solution $x$."), (k * x, "arith", "That is the value of $kx$. Divide by $x$."), (Q(g * x + h + f, x), "sign"), (-k, "sign"), (g, "arith", "With that value the $x$ terms are the same on both sides and the second equation has no solution.")),
             f"The first equation gives $x = {rat(x)}$. Then ${rat(x)}k {sg(f)} = {rat(g * x + h)}$, so ${rat(x)}k = {rat(k * x)}$ and $k = {rat(k)}$.",
             "One of the two equations can be solved at once.", [holds(sy(a, b), sy(c, e), x), holds(sy(k, f), sy(g, h), x)])


@C.kind("direct", 2, [(5, -2, 2, -4), (3, 2, 7, -4), (6, -1, 2, 3)])
def _(p, q, r, s):
    v = Q(s - p * q, p - r)
    c = lambda t: lin(1, 0, "a") if t == 1 else f"{'-' if t < 0 else ''}{F(f'{abs(t.p)}a' if abs(t.p) != 1 else 'a', t.q)}" if Q(t).q != 1 else lin(t, 0, "a")
    o = lambda t: f"${c(Q(t))}$"
    return E(f"In the equation ${p}(x {'-' if q < 0 else '+'} {lin(abs(q), 0, 'a')}) = {lin(r, 0)} {'-' if s < 0 else '+'} {lin(abs(s), 0, 'a')}$, $a$ is a constant. Write $x$ in terms of $a$.",
             o(v), [(o(Q(s - q, p - r)), "distribute-first-term-only"), (o(Q(s + p * q, p - r)), "sign"), (o(-v), "sign"), (o(1 / v), "inverse"), (o(Q(s - p * q, p + r)), "sign", "Subtract the $x$ terms, because they are on different sides.")],
             f"${lin(p, 0)} {'-' if q < 0 else '+'} {lin(abs(p * q), 0, 'a')} = {lin(r, 0)} {'-' if s < 0 else '+'} {lin(abs(s), 0, 'a')}$. Collect terms: ${lin(p - r, 0)} = {lin(s - p * q, 0, 'a')}$, so $x = {c(v)}$.",
             "Treat $a$ like a number. Collect $x$ on one side and $a$ on the other.", [f"Eq(expand({p}*({S(v)}*a+({q})*a)), expand({r}*{S(v)}*a+({s})*a))"])


@C.kind("figure", 3, [(3, 4, 5, -14, (1, 3, 5)), (-2, 15, 1, -6, (0, 2, 4)), (4, -3, 6, 11, (0, 1, 2))])
def _(a, b, c, e, X):
    x = Q(e - b, a - c)
    g, h = X[1] - X[0], (a - c) * X[0] + b - e
    T = table(["$x$", *[f"${v}$" for v in X]], [["$P$", *[n(a * v + b) for v in X]], ["$Q$", *[n(c * v + e) for v in X]]])
    return E(f"$P$ and $Q$ are linear expressions in $x$. The table gives some of their values. For what value of $x$ is $P = Q$?{T}",
             n(x), ws(*([(-x, "sign")] if g == 1 else []), (x - X[0], "arith", f"That is how far $x$ must move from ${X[0]}$."), (abs(Q(h, g * (a - c))), "arith", f"That counts steps in the table. Each step changes $x$ by ${g}$."), (a * x + b, "wrong-quantity", "That is the common value of $P$ and $Q$."), (abs(h), "arith", f"That is the difference between $P$ and $Q$ at $x = {X[0]}$."), (-x, "sign"), (X[2] + g, "arith", "$P$ and $Q$ are still different there.")),
             f"From the table $P = {lin(a, b)}$ and $Q = {lin(c, e)}$. Setting them equal gives ${lin(a - c, 0)} = {e - b}$, so $x = {rat(x)}$.",
             "How does the difference $P - Q$ change from one column to the next?", [holds(sy(a, b), sy(c, e), x), f"Eq(({a * X[1] + b}-({a * X[0] + b}))/{g}, {a})", f"Eq(({c * X[1] + e}-({c * X[0] + e}))/{g}, {c})"])


@C.kind("reverse", 3, [("x - 3", "x-3", 5), ("2x + 1", "2*x+1", 9), ("\\frac{x}{4} - 1", "x/4-1", 2)])
def _(t, s, r):
    m, h = {"x-3": (1, -3), "2*x+1": (2, 1), "x/4-1": (Q(1, 4), -1)}[s]
    x = (r - h) / Q(m)
    br = f"\\left({t}\\right)" if "frac" in t else f"({t})"
    return E(f"In the equation $ax + b = c$, the letters $a$, $b$ and $c$ are constants and $a \\ne 0$. Its solution is $x = {r}$. What is the solution of $a{br} + b = c$?",
             n(x), ws((r, "wrong-quantity", f"${r}$ is now the value of the brackets, not of $x$."), (m * r + h, "inverse", f"${r}$ was put into the brackets. The brackets must equal ${r}$."), ((r + h) / Q(m), "sign"), (-h / Q(m), "arith", "That makes the brackets equal to zero.")),
             f"The expression in the brackets now plays the part of $x$, so ${t} = {r}$. This gives $x = {rat(x)}$.",
             "The second equation has the same form. What stands where $x$ was?", [f"Eq(({s}).subs(x, {S(x)}), {r})", f"Eq(simplify((a*({s})+b).subs(x, {S(x)})-(a*{r}+b)), 0)"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "None, one or every number",
         "Compare the coefficients of $x$ first, then the constant terms.",
         "Decide how many solutions an equation has, and choose a constant that gives the number you want.",
         "Write both sides as $px + q$ and $rx + s$. If $p \\ne r$ there is one solution. If $p = r$, look at $q$ and $s$.")
SOL = [("no solution", [("3(x + 2) = 3x + 2", "3*(x+2)-3*x-2", 0), ("5x - 4 = 4x - 5", "5*x-4-4*x+5", 1), ("2x + 6 = 2(x + 3)", "2*x+6-2*(x+3)", 2), ("7x = 2x", "7*x-2*x", 1)], "Equation $1$ becomes $6 = 2$, which is false. Equations $2$ and $4$ have one solution each, $x = -1$ and $x = 0$. Equation $3$ is true for every $x$.", 0),
       ("exactly one solution", [("4x = 9x", "4*x-9*x", 1), ("2(3 - x) = 6 - 2x", "2*(3-x)-6+2*x", 2), ("x + 1 = x - 1", "x+1-x+1", 0), ("5 - x = x - 5", "5-x-x+5", 1)], "Equations $1$ and $4$ have one solution each, $x = 0$ and $x = 5$. Equation $2$ is true for every $x$. Equation $3$ becomes $1 = -1$, which is false.", 1),
       ("infinitely many solutions", [("2(x - 4) + 8 = 2x", "2*(x-4)+8-2*x", 2), ("3 - (x - 1) = 4 - x", "3-(x-1)-4+x", 2), ("6x + 1 = 6(x + 1)", "6*x+1-6*(x+1)", 0), ("\\frac{x + 5}{5} = \\frac{x}{5} + 1", "(x+5)/5-x/5-1", 2)], "In equations $1$, $2$ and $4$ the two sides are the same expression. Equation $3$ becomes $1 = 6$, which is false.", 2)]


@D.kind("compare", 1, [0, 1, 2])
def _(i):
    w, L, why, t = SOL[i]
    k = sum(1 for q in L if q[2] == t)
    ch = []
    for _, s, c in L:
        ch += {0: [f"Eq(diff({s},x), 0)", f"Ne(expand({s}), 0)"], 1: [f"Ne(diff({s},x), 0)"], 2: [f"Eq(expand({s}), 0)"]}[c]
    fb = {0: "An equation such as $7x = 2x$ does have a solution, $x = 0$. Only a false statement without $x$ means no solution.", 1: "When the $x$ terms cancel, the equation has no solution or every number is a solution. It never has exactly one.", 2: "Remove the brackets and fractions first, then compare both sides."}[t]
    return E(f"How many of these four equations have {w}?{table(['', 'Equation'], [[f'${j + 1}$', f'${q[0]}$'] for j, q in enumerate(L)])}",
             n(k), [(n(j), "arith", "Do not forget $x = 0$. It counts as a solution." if t == 1 and j < k else fb) for j in (1, 2, 3, 4) if j != k][:3], why,
             "Take each equation to its simplest form. Is $x$ still there?", ch)


@D.kind("reverse", 2, [(1, 3, -2, 5, 4), (1, -2, 6, 1, 9), (2, -1, 3, 13, 4)])
def _(m, h, q, r, s):
    a = Q(r - q, m)
    assert a * h != s
    return E(f"In the equation $a({lin(m, h)}) {'-' if q < 0 else '+'} {lin(abs(q), 0)} = {lin(r, s)}$, $a$ is a constant. The equation has no solution. What is the value of $a$?",
             n(a), ws((Q(r + q, m), "sign", "The $x$ term on the left has its own sign. Move it with care."), (Q(s, h), "constants-matched"), (Q(r, m), "one-side-only", "There is one more $x$ term on the left side."), (0, "arith", "“No solution” is about the equation. It does not mean that a number is zero."), (-a, "sign")),
             f"The coefficient of $x$ on the left is ${lin(m, 0, 'a')} {sg(q)}$. No solution needs ${lin(m, 0, 'a')} {sg(q)} = {r}$, so $a = {rat(a)}$. The constants are then ${rat(a * h)}$ and ${s}$, which are different.",
             "For no solution the $x$ terms must cancel, but the constants must not.", [f"Eq({S(a)}*{m}+({q}), {r})", f"Ne({S(a)}*({h}), {s})"])


@D.kind("find-the-mistake", 2, [("Tom", 5, 3, 1, -2), ("Aisha", 7, 4, 1, 4), ("Ben", 6, 1, 2, -6)])
def _(who, p, q, a, b):
    x = Q(-b, a)
    B_ = lin(a, b)
    return E(f"To solve ${p}({B_}) = {lin(q, 0, f'({B_})') if q != 1 else B_}$, {who} divides both sides by ${B_}$, gets ${p} = {q}$ and says that there is no solution. In fact there is one. What is it?",
             n(x), ws((-x, "sign"), (0, "arith", "Put $x = 0$ into the equation. The two sides are different."), (p - q, "arith", "That is only the difference of the two factors."), (p * b, "arith", "That is the constant term of the left side.")),
             f"The step is not allowed when ${B_} = 0$. Subtract instead: ${p - q}({B_}) = 0$, so ${B_} = 0$ and $x = {rat(x)}$.",
             "You may not divide by zero. When is the divisor zero?", [holds(f"{p}*{sy(a, b)}", f"{q}*{sy(a, b)}", x), f"Ne({p}, {q})"])


@D.kind("open", 2, [(3, 2, -5, 7, -1), (-2, 1, -4, 3, 1), (5, 1, 3, 6, 20)])
def _(p, q, r, m, t):
    k = t - p * r
    return E(f"The equation ${p}({lin(q, r)}) + {m} = {lin(p * q, t)}$ has no solution. What number must replace the ${m}$ so that every value of $x$ is a solution?",
             n(k), ws((t + p * r, "sign", "Move the constant from the brackets to the other side with the opposite sign."), (t, "arith", "The brackets also give a constant term."), (t - r, "distribute-first-term-only"), (-k, "sign"), (m, "arith", "With that number the equation has no solution.")),
             f"The left side is ${lin(p * q, p * r)}$ plus the number. The constants must be equal: ${p * r} + n = {t}$, so $n = {k}$.",
             "For every $x$ to work, the two sides must be the same expression.", [f"Eq(expand({p}*{sy(q, r)}+({k})-{sy(p * q, t)}), 0)", f"Ne({p * r}+{m}, {t})"])


@D.kind("figure", 3, [(2, 3, -2), (Q(-1, 2), -3, 1), (Q(3, 2), 2, -1)])
def _(m, p, q):
    k = p - q
    return E("The graphs of $y = P$ and $y = Q$ are parallel lines, where $P$ and $Q$ are linear expressions in $x$. For what value of the constant $k$ does the equation $P = Q + k$ have infinitely many solutions?",
             n(k), ws((-k, "sign", "That would be right for $Q = P + k$."), (0, "arith", "With $k = 0$ the equation is $P = Q$. The lines never meet, so it has no solution."), (abs(k / Q(m)), "arith", "That is the horizontal distance between the lines. Compare heights instead."), (p + q, "sign", "Take the difference of the two $y$-intercepts, not the sum.")),
             f"$P$ meets the $y$-axis at ${p}$ and $Q$ at ${q}$, and the slopes are equal. So $P = Q {sg(k)}$ for every $x$, and $k = {k}$.",
             "By how much must line $Q$ move up or down to lie on line $P$?", [f"Eq(expand({sy(m, p)}-{sy(m, q)}), {k})"],
             fig=plane(x=(-6, 6), y=(-6, 6), lines=[(m, p, "P"), (m, q, "Q")]))


@D.kind("explain", 3, [("k(x + 2) = kx + 6", "k*(x+2)-k*x-6", 3, 6, 2), ("k(x - 5) = kx + 20", "k*(x-5)-k*x-20", -4, 20, -5), ("k(4 - x) = 10 - kx", "k*(4-x)-10+k*x", Q(5, 2), 10, 4)])
def _(t, s, k, c, h):
    return E(f"In the equation ${t}$, $k$ is a constant. For all values of $k$ except one, the equation has no solution. For what value of $k$ does it have solutions?",
             n(k), ws((0, "arith", f"With $k = 0$ the equation says $0 = {c}$, which is false."), (-k, "sign"), (Q(h, c), "inverse"), (c, "arith", "The number in the brackets is multiplied by $k$.")),
             f"The $kx$ terms are equal on both sides, so only ${lin(h, 0, 'k')} = {c}$ is left. It is true when $k = {rat(k)}$, and then every $x$ is a solution.",
             "Remove the brackets. What happens to the terms with $x$?", [f"Eq(expand(({s}).subs(k, {S(k)})), 0)", f"Eq(diff(expand({s}), x), 0)"])


@D.kind("recall", 3, [(7, 10, 2, 5, "a + b", "a+b"), (-3, 8, 1, 4, "a - b", "a-b"), (4, -9, -1, 3, "ab", "a*b")])
def _(c, e, u, v, t, s):
    val = {"a+b": c + e, "a-b": c - e, "a*b": c * e}[s]
    return E(f"In the equation $ax + b = {lin(c, e)}$, $a$ and $b$ are constants. Both $x = {u}$ and $x = {v}$ are solutions. What is the value of ${t}$?",
             n(val), ws((c, "wrong-quantity", "That is the value of $a$ alone."), (e, "wrong-quantity", "That is the value of $b$ alone."), (-val, "sign"), (u + v, "arith", "The two solutions only tell you how many solutions there are.")),
             f"A linear equation with two different solutions is true for every $x$. So $a = {c}$ and $b = {e}$, and ${t} = {val}$.",
             "How many solutions can a linear equation have? Two is not one of the cases.", [f"Eq(solve([a*{u}+b-({c * u + e}), a*{v}+b-({c * v + e})], [a, b])[a], {c})", f"Eq(({s}).subs(a, {c}).subs(b, {e}), {val})"])


# ---------------------------------------------------------------- G -> E
E_ = Part("E", 2, "Equations from figures and tables",
          "Read the figure or the table, find a quantity you can write in two ways, and set the two equal.",
          "Take an equation from a picture or a table and answer the question that is asked.",
          "Write down what the letter stands for before you write the equation.")


@E_.kind("figure", 1, [(5, 6), (3, 4), (4, 5)])
def _(h, t):
    x = 3 * t - 2 * h
    P = 4 * x + 2 * h
    s = x + t
    k = 6 / float(max(2 * x, s))
    w, hh, a = 2 * x * k, h * k, s * k
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, hh), "D": (0, hh), "K": (w + 2, 0), "L": (w + 2 + a, 0), "M": (w + 2 + a / 2, a * 0.866)}
    return E("The rectangle and the equilateral triangle have the same perimeter. All lengths are in centimeters. What is this perimeter, in centimeters?",
             n(P), ws((x, "wrong-quantity", "That is the value of $x$."), (2 * x + h, "arith", "That is only two sides of the rectangle."), (2 * s, "arith", "That is only two sides of the triangle."), (s, "wrong-quantity", "That is one side of the triangle.")),
             f"$2(2x + {h}) = 3(x + {t})$, so $4x + {2 * h} = 3x + {3 * t}$ and $x = {x}$. The perimeter is $3({x} + {t}) = {P}$.",
             "Write each perimeter with $x$.", [holds(f"2*(2*x+{h})", f"3*(x+{t})", x), f"Eq(3*({x}+{t}), {P})"],
             fig=geo_fig(pts, [seg("A", "B", "2x"), seg("B", "C"), seg("C", "D"), seg("D", "A", str(h)), seg("K", "L"), seg("L", "M", f"x + {t}"), seg("M", "K")], height=180))


@E_.kind("figure", 2, [(2, -3, 3, 5, 4), (1, -9, 4, 2, 3), (5, -20, 2, 9, 5)])
def _(a, b, c, e, x):
    A0, B0 = a * x + b, c * x + e
    M = Q(A0 + B0, 2)
    lab = lambda m, r: lin(m, r).replace("-", "−")
    pts = [("L", -1.2, 0, ""), ("R", 11.2, 0, ""), ("up", 0, 0.6, ""), ("A", 0, 0, "A"), ("M", 5, 0, "M"), ("B", 10, 0, "B"),
           *[(f"{i}{j}", px + s, 0, "") for i, px in (("a", 0), ("m", 5), ("b", 10)) for j, s in ((0, -0.1), (1, 0.1))]]
    obj = [{"kind": "line", "from": "L", "to": "R"}, *[seg(f"{i}0", f"{i}1", t) for i, t in (("a", lab(a, b)), ("m", str(M)), ("b", lab(c, e)))]]
    hide = [p[0] for p in pts if p[0] not in "AMB"]
    return E("On the number line, $M$ is the midpoint of segment $AB$. The coordinate of each point is written below it. What is the length of $AB$?",
             n(B0 - A0), ws((x, "wrong-quantity", "That is the value of $x$."), (Q(B0 - A0, 2), "arith", "That is the length of $AM$, only half of $AB$."), (B0, "wrong-quantity", "That is the coordinate of $B$."), (A0 + B0, "sign", "Subtract the coordinates to get a length.")),
             f"The midpoint is the average: $({lin(a, b)}) + ({lin(c, e)}) = 2 \\cdot {M}$, so ${lin(a + c, b + e)} = {2 * M}$ and $x = {x}$. Then $A$ is at ${A0}$, $B$ is at ${B0}$ and the length is ${B0 - A0}$.",
             "The coordinate of the midpoint is half the sum of the two ends.", [f"Eq((({sy(a, b)}+{sy(c, e)})/2).subs(x, {x}), {M})", f"Eq(({sy(c, e)}-{sy(a, b)}).subs(x, {x}), {B0 - A0})"],
             fig=_named(pts, obj, hide, 120))


@E_.kind("modelling", 2, [("Adult", "Child", 12, 7, 2, -5, 10), ("Balcony", "Floor", 15, 8, 3, 4, 6), ("Evening", "Matinee", 20, 12, 1, 9, 14)])
def _(u, v, p, q, m, r, k):
    o = m * k + r
    T = p * k + q * o
    return E(f"The table shows the tickets sold for a show. The total income was ${T}$ dollars. How many {v.lower()} tickets were sold?{table(['Ticket', 'Price, dollars', 'Number'], [[u, n(p), '$n$'], [v, n(q), f'${lin(m, r, chr(110))}$']])}",
             n(o), ws((k, "wrong-quantity", f"That is the number of {u.lower()} tickets."), (k + o, "wrong-quantity", "That is the number of all the tickets."), (q * o, "wrong-quantity", f"That is the income from the {v.lower()} tickets, in dollars."), (m * k, "arith")),
             f"${p}n + {q}({lin(m, r, 'n')}) = {T}$, so ${p + q * m}n {sg(q * r)} = {T}$ and $n = {k}$. The number of {v.lower()} tickets is ${lin(m, r, 'n') if m == 1 else f'{m} {chr(92)}cdot {k} {sg(r)}'} = {o}$.",
             "Income is price times number, added over the two rows.", [holds(f"{p}*n+{q}*({m}*n+({r}))", str(T), k, "n"), f"Eq({m}*{k}+({r}), {o})"])


@E_.kind("modelling", 3, [("Dana", (80, 85, 93), 6), ("Leo", (70, 74, 81), -3), ("Marta", (62, 90, 79), 9)])
def _(who, s, k):
    x = Q(sum(s) + 4 * k, 3)
    m = x - k
    assert x.q == 1 and 0 < x <= 100
    w = f"${abs(k)}$ points {'less' if k > 0 else 'more'} than"
    return E(f"The table shows {who}'s scores on four tests. The mean of the four scores is {w} the score on test $4$. What is the score on test $4$?{table(['Test', '$1$', '$2$', '$3$', '$4$'], [['Score', *map(n, s), '$x$']])}",
             n(x), ws((m, "wrong-quantity", "That is the mean of the four scores."), (Q(sum(s) + k, 3), "distribute-first-term-only", f"When the mean ${lin(1, -k)}$ is multiplied by $4$, the ${abs(k)}$ is multiplied too."), (Q(sum(s) - 4 * k, 3), "sign"), (Q(sum(s), 3), "arith", "That is the mean of the first three scores."), (Q(sum(s), 3) + k, "arith", "The fourth score is part of the mean too.")),
             f"The sum is four times the mean: ${sum(s)} + x = 4({lin(1, -k)})$. So $3x = {sum(s) + 4 * k}$ and $x = {x}$.",
             "Write the sum of the four scores in two ways.", [f"Eq(({'+'.join(map(str, s))}+{x})/4, {x}-({k}))"])


@E_.kind("figure", 3, [(Q(1, 2), 1, 3, -4, -4), (-2, 1, 2, 3, -1), (Q(-2, 3), 0, 5, 4, 3)])
def _(m, b, p, q, x):
    v = Q(m * x + b)
    assert v.q == 1
    r = p * v + q
    return E(f"The figure shows the graph of $y = ax + b$, where $a$ and $b$ are constants. What is the solution of the equation ${p}(ax + b) {sg(q)} = {r}$?",
             n(x), ws((v, "wrong-quantity", "That is the value of $ax + b$. Now read $x$ from the graph."), (m * v + b, "inverse", "The axes were mixed up. The height of the graph is known, and $x$ is wanted."), (r, "arith", "That is the right side of the equation, not $x$."), (-x, "sign"), (Q(r - b) / m, "arith", f"That is where the graph has height ${r}$.")),
             f"${p}(ax + b) = {r - q}$, so $ax + b = {v}$. The graph has height ${v}$ at $x = {x}$.",
             "First find the value of $ax + b$. It is the height of the line.", [f"Eq({p}*({S(m)}*({x})+({b}))+({q}), {r})"],
             fig=plane(x=(-6, 6), y=(-6, 6), lines=[(m, b)]))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "One unknown in the words",
          "Name one unknown, write everything else with it, and check what the question asks for.",
          "Turn sentences into one linear equation.",
          "Look for one quantity that the story describes in two ways.")
SAY = [("Seven less than three times a number $n$ is equal to twice the sum of $n$ and $4$.", "3n - 7 = 2(n + 4)", [("7 - 3n = 2(n + 4)", "sign", "“Seven less than” a quantity means that $7$ is subtracted from it."), ("3n - 7 = 2n + 4", "distribute-first-term-only", "Twice the whole sum: the sum needs brackets."), ("3(n - 7) = 2(n + 4)", "arith", "Only $n$ is multiplied by three. The $7$ is subtracted after that.")], "“Three times $n$” is $3n$ and seven less is $3n - 7$. “Twice the sum” is $2(n + 4)$.", 15, "3*n-7", "2*(n+4)"),
       ("Half of a number $n$, increased by $9$, is equal to $5$ less than $n$.", "\\frac{n}{2} + 9 = n - 5", [("\\frac{n + 9}{2} = n - 5", "arith", "Only $n$ is halved. The $9$ is added after that."), ("\\frac{n}{2} + 9 = 5 - n", "sign", "“Five less than $n$” means that $5$ is subtracted from $n$."), ("2n + 9 = n - 5", "inverse", "Half of $n$ is $\\frac{n}{2}$, not $2n$.")], "Half of $n$ is $\\frac{n}{2}$, and increased by $9$ it is $\\frac{n}{2} + 9$. “$5$ less than $n$” is $n - 5$.", 28, "n/2+9", "n-5"),
       ("When a number $n$ is subtracted from $19$, the result is four times the sum of $n$ and $1$.", "19 - n = 4(n + 1)", [("n - 19 = 4(n + 1)", "sign", "The number is taken away from $19$, so $19$ comes first."), ("19 - n = 4n + 1", "distribute-first-term-only", "Four times the whole sum: the sum needs brackets."), ("19 - 4n = n + 1", "arith", "The factor four belongs to the sum.")], "“$n$ subtracted from $19$” is $19 - n$. “Four times the sum” is $4(n + 1)$.", 3, "19-n", "4*(n+1)")]


@F_.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    t, a, w, why, x, L, R = SAY[i]
    return E(f"{t} Write this sentence as an equation in $n$. Do not solve it.", f"${a}$", [(f"${q[0]}$", *q[1:]) for q in w], why,
             "Write each side of “is” on its own.", [holds(L, R, x, "n")])


@F_.kind("modelling", 2, [(40, 16), (33, 12), (50, 9)])
def _(T, q):
    v = 25 * q + 5 * (T - q)
    return E(f"A jar holds ${T}$ coins. Each coin is a nickel, worth $5$ cents, or a quarter, worth $25$ cents. The coins are worth ${money(Q(v, 100))}$ dollars in all. How many quarters are in the jar?",
             n(q), ws((T - q, "other-part", "That is the number of nickels."), (Q(v, 25), "arith", "That would be right if every coin were a quarter."), (Q(v, 30), "arith", "There are not equally many nickels and quarters."), (T - 2 * q, "wrong-quantity"), (q + 5, "arith")),
             f"Let $q$ be the number of quarters. Then $25q + 5({T} - q) = {v}$, so $20q = {v - 5 * T}$ and $q = {q}$.",
             f"If there are $q$ quarters, there are ${T} - q$ nickels. Work in cents.", [holds(f"25*q+5*({T}-q)", str(v), q, "q")])


@F_.kind("modelling", 2, [("A teacher shares books equally among some students.", "books", 4, 7, 5, 8), ("A coach shares tennis balls equally among some players.", "balls", 3, 11, 5, 9), ("A guide shares water bottles equally among some hikers.", "bottles", 6, 5, 7, 3)])
def _(st, it, a, l, b, s):
    k = Q(l + s, b - a)
    T = a * k + l
    assert k.q == 1
    return E(f"{st} With ${a}$ each, ${l}$ {it} are left over. With ${b}$ each, there would be ${s}$ {it} too few. How many {it} are there?",
             n(T), ws((k, "wrong-quantity", f"That is the number of people, not of {it}."), (b * k, "arith", f"There are ${s}$ {it} too few for that."), (a * k, "arith", f"The ${l}$ {it} left over were not counted."), (a * k - l, "sign"), (b * k + s, "sign", f"“${s}$ too few” means that ${s}$ is subtracted.")),
             f"Let $p$ be the number of people. Then ${a}p + {l} = {b}p - {s}$, so $p = {k}$. The number of {it} is ${a} \\cdot {k} + {l} = {T}$.",
             f"The number of {it} is the same in both cases. Write it in two ways.", [holds(f"{a}*p+{l}", f"{b}*p-{s}", k, "p"), f"Eq({a}*{k}+{l}, {T})"])


CAL = [("Four dates form a square of two rows and two columns.", (0, 1, 7, 8), 11), ("Three dates are directly below one another in one column.", (0, 7, 14), 12), ("Three dates are on a diagonal, each one row down and one column to the right of the one before.", (0, 8, 16), 7)]


@F_.kind("recall", 2, [0, 1, 2])
def _(i):
    t, o, a = CAL[i]
    s, k = sum(o) + len(o) * a, len(o)
    assert a + o[-1] <= 28
    return E(f"On a calendar page each row is one week of $7$ days. {t} The sum of these dates is ${s}$. What is the latest of the dates?",
             n(a + o[-1]), ws((a, "wrong-quantity", "That is the earliest of the dates."), (Q(s, k), "arith", "That is the average of the dates."), (Q(s, k) + o[-1], "arith", "The first date is less than the average."), (a + o[-2], "wrong-quantity", "That is not the latest date.")),
             f"Let $n$ be the earliest date. The dates are {', '.join('$n$' if q == 0 else f'$n + {q}$' for q in o)}, so ${k}n + {sum(o)} = {s}$ and $n = {a}$. The latest is ${a} + {o[-1]} = {a + o[-1]}$.",
             "One row down on the page is $7$ days later.", [f"Eq({'+'.join(f'({a}+{q})' for q in o)}, {s})"])


@F_.kind("modelling", 3, [(Q(1, 4), Q(2, 3), 30), (Q(1, 6), Q(3, 4), 35), (Q(4, 5), Q(1, 3), 42)])
def _(p, q, w):
    up = q > p
    C_ = w / abs(q - p)
    assert C_.q == 1
    return E(f"A water tank is ${rat(p)}$ full. After ${w}$ liters are {'added' if up else 'taken out'}, it is ${rat(q)}$ full. How many liters does the full tank hold?",
             n(C_), ws((w / (p + q), "sign", "The change is the difference of the two fractions, not the sum."), (w / q, "arith", f"The tank was not empty at the start." if up else f"The ${w}$ liters are not the water that is left."), (w / p, "arith", f"The ${w}$ liters are the change, not the water at the start."), (q * C_, "wrong-quantity", "That is the amount of water at the end."), (p * C_, "wrong-quantity", "That is the amount of water at the start.")),
             f"Let $c$ be the capacity. The change is ${rat(max(p, q))}c - {rat(min(p, q))}c = {rat(abs(q - p))}c = {w}$, so $c = {rat(C_)}$.",
             f"What fraction of the tank is ${w}$ liters?", [f"Eq({S(p)}*{C_}{'+' if up else '-'}{w}, {S(q)}*{C_})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, "Costs, trips and mixtures",
         "Write the same quantity in two ways: a cost, a distance, or the amount of one ingredient.",
         "Set up and solve a linear equation from a longer story.",
         "A small table with one row for each person, plan or liquid shows what to add and what to set equal.")
MEAN = [("Mia works part time in a shop and in a café, $30$ hours a week in all. The equation $12h + 9(30 - h) = 324$ describes her weekly pay in dollars, where $h$ is the number of hours in the shop.", "30 - h", "hours in the café", ["pay from the café", "all her hours", "time in the shop"]),
        ("A van and a truck carry $26$ boxes in all. The equation $5v + 8(26 - v) = 178$ describes the total mass in kilograms, where $v$ is the number of boxes in the van.", "8(26 - v)", "mass of the boxes in the truck", ["number of boxes in the truck", "total mass of all the boxes", "kilograms carried by the van"]),
        ("Ana buys pens for $2$ dollars each and notebooks for $5$ dollars each, $15$ items in all. The equation $2p + 5(15 - p) = 48$ describes the cost, where $p$ is the number of pens.", "15 - p", "number of notebooks", ["cost of the notebooks", "price of one notebook", "all the items together"])]


@G.kind("explain", 1, [0, 1, 2])
def _(i):
    st, t, a, w = MEAN[i]
    fb = [["$30 - h$ is not yet multiplied by the pay for one hour.", "All her hours are $30$.", "The time in the shop is $h$."],
          ["The number is $26 - v$. Here it is multiplied by the mass of one box.", "The total mass is $178$.", "The boxes in the van give the term $5v$."],
          ["The cost appears only after multiplying by $5$.", "The price of one notebook is $5$ dollars.", "All the items together are $15$."]][i]
    return E(f"{st} What does ${t}$ stand for? Answer in a few words.", a, [(q, "wrong-quantity", f) for q, f in zip(w, fb)],
             {0: "$30$ is the number of all the hours and $h$ is the number in the shop, so $30 - h$ hours are left for the café.", 1: "$26 - v$ boxes are in the truck and each has a mass of $8$ kilograms.", 2: "$15$ is the number of all the items and $p$ of them are pens, so $15 - p$ are notebooks."}[i],
             "What does each number in the expression count?", None)


@G.kind("compare", 2, [("A climbing gym", "visit", 20, 15, 50, 9), ("A music school", "lesson", 12, 28, 60, 20), ("A pool", "swim", 9, 7, 45, 4)])
def _(who, u, a, p, b, q):
    k = Q(b - a, p - q)
    assert k.q == 1
    T = a + p * k
    return E(f"{who} has two plans. Plan $A$ costs ${a}$ dollars to join and ${p}$ dollars for each {u}. Plan $B$ costs ${b}$ dollars to join and ${q}$ dollars for each {u}. For a certain number of {u}s the two plans cost the same. What is that cost, in dollars?",
             n(T), ws((k, "wrong-quantity", f"That is the number of {u}s."), (p * k, "fee-forgotten", "The cost of joining was left out."), (q * k, "fee-forgotten", "The cost of joining was left out."), (b - a, "arith", "That is only the difference of the joining costs.")),
             f"For $v$ {u}s: ${a} + {p}v = {b} + {q}v$, so ${p - q}v = {b - a}$ and $v = {k}$. The cost is ${a} + {p} \\cdot {k} = {T}$ dollars.",
             f"Write both costs for $v$ {u}s and set them equal.", [f"Eq({a}+{p}*{k}, {T})", f"Eq({b}+{q}*{k}, {T})"])


@G.kind("multi-step", 2, [(6, 2, Q(3, 2), Q(1, 2), 15), (10, 3, 2, Q(1, 2), 20), (4, 1, Q(3, 4), Q(1, 4), 10)])
def _(f, h, r, st, T):
    k = Q(T - f) / r
    assert k.q == 1
    ans = h + k * st
    per = {Q(1, 2): "half hour", Q(1, 4): "quarter of an hour"}[st]
    return E(f"A garage charges ${f}$ dollars for the first {many(h, 'hour', f'${h}$ hours')} and ${money(r)}$ dollars for each additional {per}. Rosa paid ${T}$ dollars and used all the time she paid for. How many hours did she park?",
             d(ans), ws((h + k, "arith", f"Each step is a {per}, not a whole hour."), (k * st, "arith", f"The first {many(h, 'hour was', f'${h}$ hours were')} left out."), (k, "wrong-quantity", f"That counts the additional {'half hours' if st == Q(1, 2) else 'quarters of an hour'}."), f=d),
             f"Let $s$ be the number of additional steps. ${f} + {money(r)}s = {T}$ gives $s = {k}$. That is ${dec(k * st)}$ hours, so she parked for ${h} + {dec(k * st)} = {dec(ans)}$ hours.",
             "First find how many additional steps she paid for.", [f"Eq({f}+{S(r)}*(({S(ans)}-{h})/{S(st)}), {T})"])


@G.kind("reverse", 2, [("lamp", 20, 6, 60), ("jacket", 15, 4, 80), ("chair", 30, 9, 120)])
def _(it, p, s, c):
    T = Q(100 - p, 100) * c + s
    k = Q(100 - p, 100)
    w1 = (T - s) * Q(100 + p, 100)
    return E(f"A {it} is sold at ${p}\\%$ off its original price. With ${s}$ dollars for delivery, Sam pays ${rat(T)}$ dollars in all. What was the original price, in dollars?",
             n(c), ws((w1, "percent-of-wrong", f"${p}\\%$ of the lower price was added back. The ${p}\\%$ was taken of the original price."), (T - s, "wrong-quantity", "That is the price after the discount."), (Q(T) / k, "fee-forgotten", "The delivery was not taken off first."), (Q(T + s) / k, "sign", "The delivery is part of what Sam paid, so subtract it.")),
             f"Let $c$ be the original price. Then ${dec(k)}c + {s} = {rat(T)}$, so ${dec(k)}c = {rat(T - s)}$ and $c = {c}$.",
             f"After ${p}\\%$ off, ${100 - p}\\%$ of the price is left.", [holds(f"{S(k)}*c+{s}", S(T), c, "c")])


@G.kind("modelling", 3, [("Ivy", "walks", "Paul", "cycles", 4, 12, 1), ("Nora", "walks", "Max", "runs", 3, 8, Q(5, 2)), ("A bus", "drives", "a car", "drives", 60, 80, Q(1, 2))])
def _(p, v1, q, v2, a, b, w):
    t = Q(b) * w / (b - a)
    D_ = a * t
    lag = {Q(1): "$1$ hour", Q(5, 2): "$2.5$ hours", Q(1, 2): "half an hour"}[Q(w)]
    Pn, Qn = p.split()[-1].capitalize(), q.split()[-1].capitalize()
    T = table(["", "Speed", "Time, h"], [[Pn, f"${a}$ mph", "$t$"], [Qn, f"${b}$ mph", "?"]])
    pl = "park" if p != "A bus" else "station"
    pp, qq = (p, q) if p != "A bus" else ("the bus", "the car")
    return E(f"{p} leaves the {pl} first. {q[0].upper() + q[1:]} leaves {lag} later and follows the same road. The table shows their constant speeds in miles per hour. At what distance from the {pl}, in miles, does {qq} catch up with {pp}?{T}",
             d(D_), ws((t, "wrong-quantity", f"That is the time {pp} is on the road, in hours."), (t - w, "wrong-quantity", f"That is the time {qq} is on the road, in hours."), (b * t, "arith", f"{qq[0].upper() + qq[1:]} is on the road for less time than that."), (a * w, "arith", f"That is how far ahead {pp} is when {qq} starts."), f=d),
             f"{qq[0].upper() + qq[1:]} needs $t - {dec(w)}$ hours. The distances are equal: ${a}t = {b}(t - {dec(w)})$, so $t = {dec(t)}$. The distance is ${a} \\cdot {dec(t)} = {dec(D_)}$ miles.",
             "At the meeting point both have covered the same distance. Who was on the road for less time?", [holds(f"{a}*t", f"{b}*(t-{S(w)})", t, "t"), f"Eq({a}*{S(t)}, {S(D_)})"])


@G.kind("modelling", 3, [(10, 10, 40, 20), (12, 15, 50, 30), (20, 60, 20, 30)])
def _(V, p, q, r):
    x = Q(V * (r - p), q - r)
    assert x.q == 1 and x > 0
    c = lambda v: dec(Q(v, 100))
    return E(f"The table shows two acid solutions that are mixed. How many liters of solution $B$ are needed to make a mixture that is ${r}\\%$ acid?{table(['Solution', 'Liters', 'Acid'], [['$A$', n(V), f'${p}{chr(92)}%$'], ['$B$', '$x$', f'${q}{chr(92)}%$']])}",
             n(x), ws((V + x, "wrong-quantity", "That is the volume of the whole mixture."), (Q(V * abs(r - p), q), "arith", f"Solution $B$ also makes the mixture larger, so the ${r}\\%$ is of more than ${V}$ liters."), (V, "arith", f"Equal volumes would give ${dec(Q(p + q, 2))}\\%$ acid."), (Q(V * abs(q - r), abs(r - p)), "inverse", "The two volumes are the wrong way round."), (2 * x, "arith")),
             f"The amount of acid is ${c(p)} \\cdot {V} + {c(q)}x = {c(r)}({V} + x)$. So ${dec(Q(p * V, 100))} + {c(q)}x = {dec(Q(r * V, 100))} + {c(r)}x$ and $x = {x}$.",
             "Write the liters of acid in each solution. Together they are the acid in the mixture.", [f"Eq({p}*{V}+{q}*{x}, {r}*({V}+{x}))"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge",
         "Look for the idea first. The computation is short.",
         "Use the structure of a linear equation in a new situation.",
         "Collect the terms with the variable and ask what the other letters may be.")


@X.kind("multi-step", 4, [(2, 4, 16), (1, -5, 11), (3, 1, 31)])
def _(c, b, e):
    m = e - b
    dv = [i for i in range(1, m + 1) if m % i == 0]
    return E(f"In the equation $kx {sg(b)} = {lin(c, e)}$, $k$ is an integer. For how many values of $k$ is the solution $x$ a positive integer?",
             n(len(dv)), ws((2 * len(dv), "sign", "Negative divisors would make $x$ negative."), (len(dv) - 1, "arith", "One divisor was missed. Did you count $1$ and the number itself?"), (len(dv) - 2, "arith", "Count $1$ and the number itself among the divisors too."), (m, "arith", f"$k - {c}$ must divide ${m}$ exactly.")),
             f"$(k - {c})x = {m}$. So $x$ is a positive integer exactly when $k - {c}$ is a positive divisor of ${m}$: {', '.join(f'${v}$' for v in dv)}. That gives ${len(dv)}$ values of $k$.",
             "Collect the terms with $x$ and take $x$ out as a factor.", [f"Eq(divisor_count({e}-({b})), {len(dv)})"])


@X.kind("reverse", 5, [("a^2x + 3 = 9x + a", "a**2*x+3-9*x-a", -3, 3, "(a^2 - 9)x = a - 3"), ("a^2x - 2a = 4x + 4", "a**2*x-2*a-4*x-4", 2, -2, "(a^2 - 4)x = 2a + 4"), ("a^2x + 5 = 25x - a", "a**2*x+5-25*x+a", 5, -5, "(a^2 - 25)x = -a - 5")])
def _(t, s, a, o, k):
    return E(f"In the equation ${t}$, $a$ is a constant. For what value of $a$ does the equation have no solution?",
             n(a), ws((o, "arith", f"With $a = {o}$ both sides are the same expression, so every $x$ is a solution."), (0, "arith", "With $a = 0$ the equation has exactly one solution."), (a * a, "arith", "The coefficient of $x$ is $a^2$, not $a$."), (2 * a, "arith")),
             f"${k}$. The left side has no $x$ when $a = {a}$ or $a = {o}$. For $a = {o}$ the right side is also $0$, so every $x$ is a solution. For $a = {a}$ the right side is not $0$, so there is no solution.",
             "Two values of $a$ make the $x$ terms cancel. Test each of them.", [f"Eq(diff(({s}).subs(a, {a}), x), 0)", f"Ne(expand(({s}).subs(a, {a})), 0)", f"Eq(expand(({s}).subs(a, {o})), 0)"])


@X.kind("reverse", 4, [(5, 1), (-3, 1), (4, -1)])
def _(r, s):
    v = Q(1, r) if s == 1 else Q(-1, r)
    t = "bx + a = 0" if s == 1 else "bx - a = 0"
    return E(f"The numbers $a$ and $b$ are not zero, and the solution of $ax + b = 0$ is $x = {r}$. What is the solution of ${t}$?",
             n(v), ws((-v, "sign"), (r, "arith", "The letters have changed places, so the solution changes too."), (-r, "inverse", "The two letters have changed places, so the fraction turns over.")),
             f"From $ax + b = 0$ with $x = {r}$ we get $b = {-r}a$. Then ${t.replace('b', f'{-r}a', 1)}$, and dividing by $a$ gives $x = {rat(v)}$.",
             "Use the first equation to write $b$ in terms of $a$.", [f"Eq(simplify(({-r}*a)*{S(v)}+({s})*a), 0)", f"Eq(a*({r})+({-r}*a), 0)"])


@X.kind("multi-step", 5, [(9, 20), (11, 24), (14, 30)])
def _(k, x):
    s = Q(k, k + 1) * x
    assert s.q == 1
    return E(f"If $\\frac{{x}}{{1 \\cdot 2}} + \\frac{{x}}{{2 \\cdot 3}} + \\frac{{x}}{{3 \\cdot 4}} + \\dots + \\frac{{x}}{{{k} \\cdot {k + 1}}} = {s}$, what is the value of $x$?",
             n(x), ws((s, "arith", f"The fractions add up to $1 - \\frac{{1}}{{{k + 1}}}$, which is a little less than $1$."), (s * (k + 1), "arith", "Only the last denominator was used."), (Q(k, k + 1) * s, "inverse"), (x + k + 1, "arith")),
             f"$\\frac{{1}}{{1 \\cdot 2}} = 1 - \\frac{{1}}{{2}}$, $\\frac{{1}}{{2 \\cdot 3}} = \\frac{{1}}{{2}} - \\frac{{1}}{{3}}$ and so on. The middle terms cancel, and $x\\left(1 - \\frac{{1}}{{{k + 1}}}\\right) = {F(k, k + 1)}x = {s}$. So $x = {x}$.",
             "Write $\\frac{1}{2 \\cdot 3}$ as a difference of two fractions. Do the same with the others.", [f"Eq(summation({x}/(n*(n+1)), (n, 1, {k})), {s})"])


@X.kind("multi-step", 4, [(17, 23), (31, 19), (12, 25)])
def _(a, b):
    return E(f"What value of $x$ satisfies $\\frac{{x - {a}}}{{{b}}} + \\frac{{x - {b}}}{{{a}}} = 2$?",
             n(a + b), ws((a * b, "arith", "That is the product of the two numbers. Put it in: the left side is far more than $2$."), (2 * (a + b), "arith", "Put it in: each fraction alone is already more than $2$."), (abs(b - a), "sign", "Put it in: the sum of the fractions is then negative."), (Q(a + b, 2), "arith", "That is the average of the two numbers. Then the sum is much less than $2$.")),
             f"If $x = {a} + {b} = {a + b}$, then each fraction equals $1$ and the sum is $2$. The equation is linear and $x$ has the coefficient $\\frac{{1}}{{{b}}} + \\frac{{1}}{{{a}}} \\ne 0$, so there is no other solution. A graph of the left side meets $y = 2$ at the same point.",
             "The sum is $2$. Is there an $x$ that makes both fractions equal to $1$?", [f"Eq(Rational({a + b}-{a},{b})+Rational({a + b}-{b},{a}), 2)"])


PARTS = [A, B, C, D, E_, F_, G, X]
