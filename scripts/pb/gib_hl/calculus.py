# -*- coding: utf-8 -*-
"""IB Mathematics AA HL · Calculus (English only).

Skill: use the additional higher level calculus: derivatives from the limit,
the full derivative library, l'Hopital's rule, implicit differentiation,
related rates, partial fractions, substitution, parts, volumes, first-order
differential equations and Maclaurin series.
What goes wrong: a limit taken before h cancels, l'Hopital used on a form that
is not 0/0, y differentiated without dy/dx, values put in before
differentiating, limits of x kept for u, a lost 1/a in arctan, the difference
squared in a volume, C added after rearranging, a missing factorial.
Can do it: choose the method alone, join two of them in one problem, and work
back from a condition to an unknown constant or function.
"""
import math

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, ang, curve, dec, geo_fig, plane, pt, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "calculus", "ibhl-ca"
TITLE = "Calculus (AHL)"
BLURB = "First principles, the full derivative library, l'Hôpital's rule, implicit differentiation, related rates, partial fractions, substitution, integration by parts, volumes of revolution, differential equations and Maclaurin series."
MASTERY = {
    "skill": "Differentiate and integrate the full library of functions, and use calculus on implicit curves, limits, volumes, differential equations and series.",
    "mistakes": [
        "Using l'Hôpital's rule on a limit that is not of the form $\\frac{0}{0}$ or $\\frac{\\infty}{\\infty}$.",
        "Differentiating $y^2$ as $2y$, without the factor $\\frac{dy}{dx}$.",
        "Keeping the limits of $x$ after changing the variable to $u$.",
        "Forgetting the factor $\\frac{1}{a}$ in $\\int \\frac{1}{a^2 + x^2}\\,dx$.",
        "Squaring the difference of two curves in a volume, not subtracting the squares.",
        "Adding the constant $C$ only after rearranging for $y$.",
        "Leaving out the factorials in a Maclaurin series.",
    ],
    "canDo": "Choose the method without being told, join two methods in one problem, and work back from a condition to an unknown constant or function.",
}
WHY.update({
    "sign": "A sign was lost in the working.",
    "chain": "The derivative of the inner function is missing.",
    "product": "The product rule has two terms. One of them is missing.",
    "form": "The form $\\frac{0}{0}$ is not an answer. It says that more work is needed.",
    "upside-down": "The quotient is upside down.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "no-dydx": "A term in $y$ was differentiated without the factor $\\frac{dy}{dx}$.",
    "x-limits": "After the substitution the limits must be values of $u$, not of $x$.",
    "lower-limit": "The value at the lower limit was left out.",
    "parts-sign": "In integration by parts the second integral is subtracted.",
    "no-square": "Each slice is a disc of area $\\pi y^2$. The radius was not squared.",
    "square-difference": "Subtract the squares of the two radii. The difference of the radii was squared.",
    "outer-only": "The volume of the hole was not subtracted.",
    "c-late": "The constant $C$ must be added at the moment of integrating, before rearranging for $y$.",
    "factorial": "The coefficient of $x^n$ is $\\frac{f^{(n)}(0)}{n!}$. The factorial is missing.",
    "power-inside": "The number inside must be raised to the power too.",
    "swapped": "The two numbers are in the wrong order.",
    "one-of-two": "There are two answers. One is missing.",
    "no-pi": "The factor $\\pi$ is missing.",
    "a-factor": "The factor $\\frac{1}{a}$ in the arctan form is missing.",
    "odd": "The integrand is not an odd function, so the two halves do not cancel.",
    "case": "Test the statement with $f(x) = |x|$ at $x = 0$ and with $f(x) = x^2$.",
    "not-this": "That answers a different question.",
})

ee = r"\mathrm{e}"
DY = r"\frac{dy}{dx}"


# --- helpers ---------------------------------------------------------------
def nn(v):
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return dec(v) if q == 1 else rat(v)


def w(*rows):
    """Wrong options written without dollar signs."""
    return [("$" + r[0] + "$", *r[1:]) for r in rows]


def IN(a, b, f, v="x"):
    return rf"\displaystyle\int_{{{a}}}^{{{b}}} {f}\,d{v}"


def LM(a, f):
    return rf"\displaystyle\lim_{{x \to {a}}} {f}"


def nz(a, b, tol="1e-9"):
    return f"Abs(N(({a})-({b})))<{tol}"


def iz(f, a, b, v, tol="1e-9"):
    return f"Abs(N(Integral({f},(x,{a},{b})))-N({v}))<{tol}"


def lz(e, a, v):
    return f"Eq(simplify(limit({e},x,{a})-({v})),0)"


def pp(a, b):
    return f"${pt(a, b)}$"


def fl(ps):
    return [(float(a), float(b)) for a, b in ps]


def pa(t):
    return f"({t})" if t < 0 else str(t)


def r3(t):
    """Correct to 3 significant figures, zeros kept."""
    t = float(t)
    return f"{t:.{max(0, 2 - math.floor(math.log10(abs(t))))}f}"


def param(fx, fy, a, b, n=160):
    return [(round(fx(a + (b - a) * i / n), 4), round(fy(a + (b - a) * i / n), 4)) for i in range(n + 1)]


# ---------------------------------------------------------------- A
A = Part("A", 1, "Limits, continuity and first principles", "Work from the limit, or read the graph near the point.",
         "Use the limit definition of the derivative and decide where a function is continuous or differentiable.",
         r"$f'(x) = \displaystyle\lim_{h \to 0} \frac{f(x + h) - f(x)}{h}$. A graph with a corner is continuous there, but not differentiable.")


def XX(*v):
    return "$" + ",\\ ".join(f"x = {t}" for t in v) + "$"


@A.kind("figure", 1, [(0, -3, 3, 1), (1, -4, 3, -2), (2, -2, 4, 2)])
def _(i, c1, c2, v):
    p = lambda f, a, b: param(lambda t: t, f, a, b, 40)
    paths, dots, opens, j = [
        ([[(-6, -3), (-3, 3), (0, 0)], p(lambda x: 2 - (x - 1) ** 2, 0, 3) + [(6, 4)]], [(0, 0)], [(0, 1)], 0),
        ([[(-6, 4)] + p(lambda x: 2 - (x + 2) ** 2, -4, -1), [(-1, -3), (3, 1), (6, -5)]], [(-1, 1)], [(-1, -3)], -1),
        ([[(-6, -4), (-2, 4), (1, 1)] + p(lambda x: (x - 2) ** 2 / 2 + 0.5, 1, 4) + [(6, -1.5)]], [(1, -3)], [(1, 1)], 1),
    ][i]
    return E("The graph of a function $f$ is shown for $-6 \\le x \\le 6$. Write down both values of $x$ in $-6 < x < 6$ at which $f$ is continuous but not differentiable.", XX(c1, c2),
             [(XX(c1, j, c2), "stops-early", f"At $x = {j}$ the graph has a break, so $f$ is not continuous there."), (XX(j), "not-this", "That is where $f$ is not continuous. The question asks for the corners."), (XX(*sorted([c1, c2, v])), "case", f"At $x = {v}$ the graph turns smoothly, so $f$ is differentiable there."), (XX(c2), "one-of-two")],
             f"A corner is a point where the gradients on the two sides are different. The graph has corners at $x = {c1}$ and $x = {c2}$. At $x = {j}$ there is a break, and at $x = {v}$ the turn is smooth.",
             "Look for corners where the graph has no break.", [f"Ne({c1}, {c2})", f"Ne({j}, {c1})", f"Ne({v}, {c2})"],
             fig=plane(paths=[fl(q) for q in paths], points=fl(dots), open=fl(opens)))


@A.kind("explain", 1, [("If $f$ is continuous at $x = a$, then $f$ is differentiable at $x = a$.", "sometimes", "The function $|x|$ is continuous at $x = 0$ but has a corner there. The function $x^2$ is both continuous and differentiable there. So the statement is sometimes true.", "Compare $|x|$ and $x^2$ at $x = 0$. The statement is false for one of them and true for the other."),
                       ("If $f$ is differentiable at $x = a$, then $f$ is continuous at $x = a$.", "always", "If the limit of $\\frac{f(a + h) - f(a)}{h}$ exists, the numerator must go to $0$, so $f(a + h) \\to f(a)$. So the statement is always true.", "A function that is not continuous at $x = a$ has no derivative there, so there is no exception."),
                       ("The graph of $f$ has a break at $x = a$, and $f'(a)$ exists.", "never", "If $f'(a)$ exists, then $f(a + h) \\to f(a)$, so there is no break. So the statement is never true.", "If the derivative exists at $x = a$, the graph cannot have a break there.")])
def _(s, a, why, no):
    wr = [(t, "case", no) for t in ("always", "sometimes", "never") if t != a] + [("only when $f(a) = 0$", "case", "The value $f(a)$ plays no part. What matters is how $f$ behaves near $a$.")]
    return E(f"Is this statement always, sometimes or never true? “{s}” Answer with one word.", a, wr, why, "Differentiable needs more than continuous: no break and no corner.", None)


@A.kind("multi-step", 2, [("x^3", "x**3", 2, "12 + h^2", "12+y**2", ("12", "8 + h^2", "24 + 2h^2"), "The gradient contains $f'(2) = 12$, not the value $f(2) = 8$."),
                          (r"\frac{1}{x}", "1/x", 3, r"-\frac{1}{9 - h^2}", "-1/(9-y**2)", (r"-\frac{1}{9}", r"\frac{1}{9 - h^2}", r"-\frac{2}{9 - h^2}"), "The sign is wrong. The curve falls from left to right."),
                          ("x^3 - 5x", "x**3-5*x", 3, "22 + h^2", "22+y**2", ("22", "27 + h^2", "44 + 2h^2"), "The term $-5x$ also changes between the two points.")])
def _(f, s, a, ans, v, wr, mid):
    return E(f"The points $P$ and $Q$ on the curve $y = {f}$ have $x$-coordinates ${a} - h$ and ${a} + h$, where $0 < h < 1$. Find the gradient of the line $PQ$ in terms of $h$, in simplest form.", f"${ans}$",
             w((wr[0], "stops-early", f"That is the gradient of the tangent at $x = {a}$. Here $h$ is not zero."), (wr[1], "sign", mid), (wr[2], "chain", "The two $x$-coordinates are $2h$ apart, not $h$.")),
             f"The gradient is $\\frac{{f({a} + h) - f({a} - h)}}{{2h}}$. Expand the numerator, simplify and cancel $2h$. This gives ${ans}$. As $h \\to 0$ it approaches $f'({a})$.",
             "How far apart are the two $x$-coordinates?", [f"Eq(simplify((({s}).subs(x,{a}+y)-({s}).subs(x,{a}-y))/(2*y)-({v})),0)"])


@A.kind("multi-step", 2, [("x^2 - 9", "x**2-9", 3, "-", -6, "9 - x^2", "negative"), ("x^2 - x - 6", "x**2-x-6", -2, "+", 5, "-(x^2 - x - 6)", "negative"), ("x^2 - 5x + 4", "x**2-5*x+4", 1, "-", -3, "x^2 - 5x + 4", "positive")])
def _(f, s, a, sd, ans, piece, sgn):
    side = "left" if sd == "-" else "right"
    return E(rf"Let $f(x) = |{f}|$. Find $\displaystyle\lim_{{h \to 0^{sd}}} \frac{{f({a} + h) - f({a})}}{{h}}$.", f"${ans}$",
             [(f"${-ans}$", "sign", f"That is the limit from the other side of $x = {a}$."), ("$0$", "form", f"$f({a}) = 0$, but the limit is a gradient, not a value of $f$."), ("the limit does not exist", "case", "The two one-sided limits are different, but each of them exists. Only one side is asked for.")],
             f"Just to the {side} of $x = {a}$, ${f}$ is {sgn}, so $f(x) = {piece}$. The derivative of this expression at $x = {a}$ is ${ans}$.",
             f"Is ${f}$ positive or negative just to the {side} of $x = {a}$?", [f"Eq(limit((Abs(({s}).subs(x,{a}+y)))/y,y,0,'{sd}'),{ans})"])


@A.kind("reverse", 3, [(rf"a{ee}^{{2x}} + b", "6x + 5", "{a}*exp(2*x)+({b})", "6*x+5", (3, 2), "2a = 6", "a + b = 5", [(6, -1, "chain"), (3, 5, "form", f"${ee}^0 = 1$, not $0$, so $b$ is not the whole value at $x = 0$."), (3, 8, "sign")]),
                       (r"a\sin 2x + b\cos x", "4x - 3", "{a}*sin(2*x)+({b})*cos(x)", "4*x-3", (2, -3), "2a = 4", "a \\cdot 0 + b = -3", [(4, -3, "chain"), (2, 3, "sign"), (-3, 2, "swapped")]),
                       (r"a\sqrt{x + 4} + b", "3x - 1", "{a}*sqrt(x+4)+({b})", "3*x-1", (12, -25), r"\frac{a}{4} = 3", "2a + b = -1", [(6, -13, "chain", r"The derivative of $\sqrt{x + 4}$ is $\frac{1}{2\sqrt{x + 4}}$. The factor $\frac{1}{2}$ is missing."), (12, -1, "form", r"$\sqrt{0 + 4} = 2$, not $0$, so the first term counts at $x = 0$."), (12, 23, "sign")])])
def _(f, g, sf, sg_, ab, e1, e2, wr):
    u, v = ("x < 0", "x \\ge 0") if "sqrt" not in f else ("x \\ge 0", "x < 0")
    s = sf.format(a=ab[0], b=ab[1])
    return E(rf"The function $f$ is defined by $f(x) = {f}$ for ${u}$ and $f(x) = {g}$ for ${v}$. The function is differentiable at $x = 0$. Find the pair $(a,\ b)$.", pp(*ab),
             [(pp(a, b), *t) for a, b, *t in wr], f"The gradients agree at $x = 0$: ${e1}$, so $a = {ab[0]}$. The values agree at $x = 0$: ${e2}$, so $b = {ab[1]}$.",
             "At $x = 0$ both the values and the gradients of the two pieces must be equal.", [f"Eq((({s})-({sg_})).subs(x,0),0)", f"Eq(diff(({s})-({sg_}),x).subs(x,0),0)"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "The derivative library", "Combine the standard derivatives with the product, quotient and chain rules.",
         "Differentiate trigonometric, inverse trigonometric, exponential and logarithmic functions, more than once if needed.",
         r"$\tan x \to \sec^2 x$, $a^x \to a^x \ln a$, $\arctan x \to \frac{1}{1 + x^2}$, $\arcsin x \to \frac{1}{\sqrt{1 - x^2}}$. Then use the chain rule.")


@B.kind("direct", 1, [(r"x\tan x", "x*tan(x)", 4, r"1 + \frac{\pi}{2}", "1+pi/2", r"\tan x + x\sec^2 x", [("2", "product", "The derivatives of the two factors were multiplied. Use the product rule."), (r"\frac{\pi}{2}", "product"), (r"1 + \frac{\sqrt{2}\pi}{4}", "power-inside", r"The derivative of $\tan x$ is $\sec^2 x$, not $\sec x$.")]),
                       (r"\tan^2 x", "tan(x)**2", 3, r"8\sqrt{3}", "8*sqrt(3)", r"2\tan x \sec^2 x", [(r"2\sqrt{3}", "chain"), ("8", "chain", r"The factor $\tan x$ was lost. The derivative of $u^2$ is $2u\frac{du}{dx}$."), (r"4\sqrt{3}", "chain", "The factor $2$ from the power was lost.")]),
                       (r"\csc x", "csc(x)", 6, r"-2\sqrt{3}", "-2*sqrt(3)", r"-\csc x\cot x", [(r"2\sqrt{3}", "sign", r"The derivatives of $\cos x$, $\csc x$ and $\cot x$ all carry a minus sign."), (r"-\frac{2\sqrt{3}}{3}", "not-this", r"That uses $\tan x$ where $\cot x$ is needed."), (r"-\sqrt{3}", "product", r"The factor $\csc x = 2$ is missing.")])])
def _(f, s, k, ans, v, d, wr):
    return E(rf"Find the exact gradient of the curve $y = {f}$ at the point where $x = \frac{{\pi}}{{{k}}}$.", f"${ans}$", w(*wr),
             rf"${DY} = {d}$. At $x = \frac{{\pi}}{{{k}}}$ this is ${ans}$.", "Differentiate first. Then put in the exact values of the trigonometric functions.", [nz(f"diff({s},x).subs(x,pi/{k})", v)])


@B.kind("direct", 2, [(r"\arctan\frac{x}{3}", "atan(x/3)", r"\frac{3}{x^2 + 9}", "3/(x**2+9)", r"\frac{1}{3} \cdot \frac{1}{1 + \frac{x^2}{9}}", [(r"\frac{9}{x^2 + 9}", "chain"), (r"\frac{1}{x^2 + 3}", "power-inside"), (r"\frac{1}{x^2 + 9}", "a-factor", r"That mixes up two results. It is $\frac{1}{3}\arctan\frac{x}{3}$ that has this derivative.")]),
                      (r"\arcsin\frac{x}{4}", "asin(x/4)", r"\frac{1}{\sqrt{16 - x^2}}", "1/sqrt(16-x**2)", r"\frac{1}{4} \cdot \frac{1}{\sqrt{1 - \frac{x^2}{16}}}", [(r"\frac{4}{\sqrt{16 - x^2}}", "chain"), (r"\frac{1}{2\sqrt{4 - x^2}}", "power-inside"), (r"\frac{4}{16 + x^2}", "not-this", r"That is the derivative of $\arctan\frac{x}{4}$.")]),
                      (r"\arccos 5x", "acos(5*x)", r"-\frac{5}{\sqrt{1 - 25x^2}}", "-5/sqrt(1-25*x**2)", r"5 \cdot \frac{-1}{\sqrt{1 - (5x)^2}}", [(r"\frac{5}{\sqrt{1 - 25x^2}}", "sign", r"The derivative of $\arccos x$ carries a minus sign."), (r"-\frac{1}{\sqrt{1 - 25x^2}}", "chain"), (r"-\frac{5}{\sqrt{1 - 5x^2}}", "power-inside")])])
def _(f, s, ans, v, mid, wr):
    return E(rf"Find ${DY}$ for $y = {f}$. Give your answer as a single fraction in simplest form.", f"${ans}$", w(*wr),
             rf"By the chain rule ${DY} = {mid} = {ans}$.", "Square the whole inner function, and multiply by its derivative.", [nz(f"diff({s},x).subs(x,Rational(1,7))", f"({v}).subs(x,Rational(1,7))"), nz(f"diff({s},x).subs(x,-Rational(1,11))", f"({v}).subs(x,-Rational(1,11))")])


@B.kind("multi-step", 2, [(r"\log_2 (8x^3)", "log(8*x**3,2)", 2, r"\frac{3}{x\ln 2}", "3/(x*log(2))", r"3 + 3\log_2 x", r"\frac{3}{x}", r"\frac{1}{8x^3\ln 2}", r"\frac{3\ln 2}{x}"),
                          (r"\log_3 (9\sqrt{x})", "log(9*sqrt(x),3)", 3, r"\frac{1}{2x\ln 3}", "1/(2*x*log(3))", r"2 + \frac{1}{2}\log_3 x", r"\frac{1}{2x}", r"\frac{1}{9\sqrt{x}\ln 3}", r"\frac{\ln 3}{2x}"),
                          (r"\log_5 \frac{25}{x^2}", "log(25/x**2,5)", 5, r"-\frac{2}{x\ln 5}", "-2/(x*log(5))", r"2 - 2\log_5 x", r"-\frac{2}{x}", r"\frac{x^2}{25\ln 5}", r"-\frac{2\ln 5}{x}")])
def _(f, s, b, ans, v, mid, w1, w2, w3):
    return E(rf"For $x > 0$, find ${DY}$ when $y = {f}$. Give a single fraction in simplest form.", f"${ans}$",
             w((w1, "a-factor", rf"The base is ${b}$, so the factor $\frac{{1}}{{\ln {b}}}$ is needed."), (w2, "chain"), (w3, "upside-down", rf"Divide by $\ln {b}$. It is the derivative of ${b}^x$ that is multiplied by $\ln {b}$.")),
             rf"The laws of logarithms give $y = {mid}$. The constant disappears, so ${DY} = {ans}$.", "Use the laws of logarithms before you differentiate.", [nz(f"diff({s},x).subs(x,3)", f"({v}).subs(x,3)")])


@B.kind("compare", 2, [(r"\frac{2^{3 + h} - 8}{h}", "2^x", "3", r"8\ln 2", "diff(2**x,x).subs(x,3)", "8*log(2)", [("8", "stops-early", "That is $2^3$, the value of the function. The limit is its derivative."), ("12", "not-this", "The power rule was used. Here the variable is in the exponent."), ("0", "form")]),
                       (r"\frac{\tan\left(\frac{\pi}{4} + h\right) - 1}{h}", r"\tan x", r"\frac{\pi}{4}", "2", "diff(tan(x),x).subs(x,pi/4)", "2", [("1", "stops-early", r"That is $\tan\frac{\pi}{4}$, the value of the function. The limit is its derivative."), (r"\sqrt{2}", "power-inside", r"The derivative of $\tan x$ is $\sec^2 x$, not $\sec x$."), ("0", "form")]),
                       (r"\frac{\arctan(1 + h) - \frac{\pi}{4}}{h}", r"\arctan x", "1", r"\frac{1}{2}", "diff(atan(x),x).subs(x,1)", "Rational(1,2)", [(r"\frac{\pi}{4}", "stops-early", r"That is $\arctan 1$, the value of the function. The limit is its derivative."), (r"\frac{\sqrt{2}}{2}", "not-this", r"There is no square root in the derivative of $\arctan x$."), ("0", "form")])])
def _(f, g, a, ans, s, v, wr):
    return E(rf"Find the exact value of $\displaystyle\lim_{{h \to 0}} {f}$.", f"${ans}$", w(*wr),
             rf"This is the definition of the derivative of ${g}$ at $x = {a}$. The derivative there is ${ans}$.", "Compare the limit with the definition of the derivative. What is the function, and what is the point?", [nz(s, v)])


@B.kind("reverse", 2, [("2", 162, 3, 9, 81, r"9\sqrt{2}"), ("2", 32, 2, 4, 16, r"4\sqrt{2}"), (r"\frac{1}{2}", 16, 2, 16, 4, "256")])
def _(x0, c, b, a, val, root):
    x_ = "Rational(1,2)" if "frac" in x0 else x0
    k = {9: 2, 4: 2, 16: 4}[a]
    return E(rf"The gradient of the curve $y = a^x$, where $a > 1$, is ${c}\ln {b}$ at the point where $x = {x0}$. Find $a$.", f"${a}$",
             w((str(b), "stops-early", rf"With $a = {b}$ the gradient is less than ${c}\ln {b}$. Remember that $\ln a$ can be a multiple of $\ln {b}$."), (root, "chain", rf"That solves $a^{{{x0}}} = {c}$. The factor $\ln a$ also changes with $a$."), (str(val), "stops-early", rf"That is the value of $a^{{{x0}}}$, the $y$-coordinate of the point.")),
             rf"${DY} = a^x\ln a$. Try powers of ${b}$: for $a = {a}$, $\ln a = {k}\ln {b}$ and $a^{{{x0}}} = {val}$. So the gradient is ${val} \cdot {k}\ln {b} = {c}\ln {b}$. The gradient grows as $a$ grows, so there is only one answer.",
             rf"Write $a$ as a power of ${b}$.", [nz(f"diff({a}**x,x).subs(x,{x_})", f"{c}*log({b})")])


@B.kind("multi-step", 2, [(2, 6, "2x", ("(2x + 1)", "(4x + 4)"), "2^n x + n \\cdot 2^{n - 1}", "2^5"), (-1, 9, "-x", ("(-x + 1)", "(x - 2)"), "(-1)^n x + n(-1)^{n - 1}", "(-1)^8"), (3, 4, "3x", ("(3x + 1)", "(9x + 6)"), "3^n x + n \\cdot 3^{n - 1}", "3^3")])
def _(k, n, kx, d, gen, pw):
    v = n * k ** (n - 1)
    ex = rf"{ee}^{{{kx}}}"
    return E(rf"Let $f(x) = x{ex}$. By finding a pattern in the derivatives, find $f^{{({n})}}(0)$.", f"${v}$",
             w((str(k ** n), "product", "That is the coefficient of $x$ in the bracket. At $x = 0$ the other term is left."), (str(n * k ** n), "power-inside", "The power in the constant term is one less than the order of the derivative."), ("0", "form", "Only one of the two terms is zero at $x = 0$.")),
             rf"$f'(x) = {d[0]}{ex}$ and $f''(x) = {d[1]}{ex}$. In general $f^{{(n)}}(x) = \left({gen}\right){ex}$, so $f^{{({n})}}(0) = {n} \cdot {pw} = {v}$.",
             "Find $f'(x)$, $f''(x)$ and $f'''(x)$, and look at the constant term in the bracket.", [f"Eq(diff(x*exp({k}*x),x,{n}).subs(x,0),{v})"])


@B.kind("figure", 3, [(1, 3, [-2, 1, 4], [1, 6, 5], [3, 1, 2], [2, 5, -3], [-1, 3, 7]), (2, 1, [2, -4, 3], [1, 5, -2], [3, 1, 2], [4, -3, 1], [2, 4, -1]), (3, 2, [3, -5, 1], [4, 6, -1], [1, 3, 2], [5, 1, -2], [2, -1, 3])])
def _(a, u, f1, f2, g, g1, g2):
    assert g[a - 1] == u
    p, q, r, s = f2[u - 1], g1[a - 1], f1[u - 1], g2[a - 1]
    v = p * q * q + r * s
    row = lambda l, t: [l, *(f"${i}$" for i in t)]
    t = table(['$x$', '$1$', '$2$', '$3$'], [row("$g(x)$", g), row("$g'(x)$", g1), row("$g''(x)$", g2), row("$f'(x)$", f1), row("$f''(x)$", f2)])
    return E(f"The functions $f$ and $g$ have second derivatives. The table gives some values. Let $h(x) = f(g(x))$. Find $h''({a})$.{t}", f"${v}$",
             w((str(p * q + r * s), "power-inside", f"The factor $g'({a})$ appears twice in the first term, so it is squared."), (str(p * q * q), "product", "$h'(x)$ is a product, so its derivative has two terms."), (str(p * s), "chain", "The second derivatives were multiplied. Differentiate $h'(x)$ with the product rule.")),
             f"$h'(x) = f'(g(x))g'(x)$, so $h''(x) = f''(g(x))(g'(x))^2 + f'(g(x))g''(x)$. With $g({a}) = {u}$ this is ${p} \\cdot {pa(q)}^2 + {pa(r)} \\cdot {pa(s)} = {v}$.",
             "Write $h'(x)$ first. Then use the product rule and the chain rule again.", [f"Eq(diff(({r}*(x-{u})+Rational({p},2)*(x-{u})**2).subs(x,{u}+({q})*(x-{a})+Rational({s},2)*(x-{a})**2),x,2).subs(x,{a}),{v})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "L'Hôpital's rule", "Check the form of the limit first. Differentiate the numerator and the denominator separately.",
         "Evaluate limits of indeterminate form and find constants from a given limit.",
         r"For $\frac{0}{0}$ or $\frac{\infty}{\infty}$ only: $\displaystyle\lim \frac{f(x)}{g(x)} = \lim \frac{f'(x)}{g'(x)}$. Check the form again before each new step.")


@C.kind("direct", 1, [(rf"\frac{{{ee}^{{5x}} - 1}}{{\tan 2x}}", "(exp(5*x)-1)/tan(2*x)", Q(5, 2), rf"5{ee}^{{5x}}", r"2\sec^2 2x"), (r"\frac{\ln(1 + 4x)}{\arcsin 3x}", "log(1+4*x)/asin(3*x)", Q(4, 3), r"\frac{4}{1 + 4x}", r"\frac{3}{\sqrt{1 - 9x^2}}"), (rf"\frac{{\sin 6x}}{{{ee}^{{-2x}} - 1}}", "sin(6*x)/(exp(-2*x)-1)", Q(-3), r"6\cos 6x", rf"-2{ee}^{{-2x}}")])
def _(f, s, v, d1, d2):
    return E(rf"Find ${LM(0, f)}$.", f"${rat(v)}$", w((rat(1 / v), "upside-down"), ("1", "chain", "The derivatives of the inner functions are missing in the numerator and in the denominator."), ("0", "form")),
             rf"The form is $\frac{{0}}{{0}}$. The derivative of the numerator is ${d1}$, and that of the denominator is ${d2}$. At $x = 0$ their quotient is ${rat(v)}$.", "Put $x = 0$ first to see the form. Then differentiate top and bottom separately.", [lz(s, 0, S(v))])


@C.kind("find-the-mistake", 1, [("Omar", r"\frac{\cos 3x + x}{x + 2}", r"\frac{-3\sin 3x + 1}{1}", "1", Q(1, 2), "(cos(3*x)+x)/(x+2)"), ("Lena", rf"\frac{{{ee}^{{2x}} + 4x}}{{3x + 5}}", rf"\frac{{2{ee}^{{2x}} + 4}}{{3}}", "2", Q(1, 5), "(exp(2*x)+4*x)/(3*x+5)"), ("Ravi", r"\frac{\sin x + 6}{x + 2}", r"\frac{\cos x}{1}", "1", Q(3), "(sin(x)+6)/(x+2)")])
def _(who, f, d, bad, v, s):
    return E(rf"To find ${LM(0, f)}$, {who} writes ${LM(0, d)} = {bad}$. This is not correct. Find the correct value of the limit.", f"${rat(v)}$",
             w((bad, "form", r"The rule was used on a form that is not $\frac{0}{0}$ or $\frac{\infty}{\infty}$."), (rat(1 / v), "upside-down"), ("0", "form", "Neither the numerator nor the denominator goes to $0$.")),
             rf"At $x = 0$ the denominator is not $0$, so the form is not indeterminate and l'Hôpital's rule does not apply. Put in $x = 0$: the limit is ${rat(v)}$.", "What are the values of the numerator and the denominator at $x = 0$?", [lz(s, 0, S(v))])


@C.kind("figure", 2, [(2, 2, -1, 1, 1), (-1, Q(1, 2), 2, 1, -1), (1, 3, Q(1, 2), -1, 1)])
def _(a, m1, m2, c1, c2):
    m1, m2 = Q(m1), Q(m2)
    v = m1 / m2
    f = lambda x: float(m1) * (x - a) + 0.35 * c1 * (x - a) ** 2
    g = lambda x: float(m2) * (x - a) + 0.35 * c2 * (x - a) ** 2
    return E(f"The graphs of $f$ and $g$ meet the $x$-axis at $x = {a}$. The dashed lines are their tangents there: the line $p$ is the tangent to the graph of $f$, and the line $q$ is the tangent to the graph of $g$. Find ${LM(a, r'\frac{f(x)}{g(x)}')}$.", f"${rat(v)}$",
             w((rat(1 / v), "upside-down"), (rat(-v), "sign", "Read the sign of each gradient again."), ("1", "form", "Both functions go to $0$, but not at the same rate."), (rat(m1 - m2), "not-this", "Divide the gradients. Do not subtract them.")),
             rf"The form is $\frac{{0}}{{0}}$, so the limit is $\frac{{f'({a})}}{{g'({a})}}$. The tangents have gradients ${rat(m1)}$ and ${rat(m2)}$, and the limit is ${rat(v)}$.",
             "Near this point each graph is almost the same as its tangent.", [lz(f"({S(m1)}*(x-({a}))+(x-({a}))**2)/({S(m2)}*(x-({a}))-(x-({a}))**2)", a, S(v))],
             fig=plane(paths=curve(f, (-6, 6), (-6, 6)) + curve(g, (-6, 6), (-6, 6)), lines=[(m1, -m1 * a, "p", True), (m2, -m2 * a, "q", True)]))


@C.kind("reverse", 2, [(r"\frac{1 - \cos kx}{x^2}", "18", "(1-cos({k}*x))/x**2", 6, r"\frac{k^2}{2}", "36", r"3\sqrt{2}"), (rf"\frac{{{ee}^{{kx}} - 1 - kx}}{{x^2}}", "8", "(exp({k}*x)-1-{k}*x)/x**2", 4, r"\frac{k^2}{2}", "16", r"2\sqrt{2}"), (r"\frac{kx - \sin kx}{x^3}", "36", "({k}*x-sin({k}*x))/x**3", 6, r"\frac{k^3}{6}", "216", r"\sqrt[3]{36}")])
def _(f, L, s, k, e, noroot, nofac):
    t = "three times" if "x^3" in f else "twice"
    return E(rf"It is given that ${LM(0, f)} = {L}$, where $k > 0$. Find $k$.", f"${k}$",
             w((noroot, "stops-early", "The last root was not taken."), (nofac, "factorial", "The number in the denominator from the repeated differentiation was lost."), (L, "chain", "Each differentiation gives another factor $k$, so the limit is not $k$ itself.")),
             rf"The form is $\frac{{0}}{{0}}$, and l'Hôpital's rule has to be used {t}. The limit is ${e}$. So ${e} = {L}$ and $k = {k}$.", "Keep $k$ as a letter and use the rule until the denominator is a number.", [lz(s.format(k=k), 0, L)])


@C.kind("multi-step", 3, [(rf"x\left({ee}^{{\frac{{2}}{{x}}}} - 1\right)", "x*(exp(2/x)-1)", "2", "1", r"\frac{1}{2}", rf"\frac{{{ee}^{{2u}} - 1}}{{u}}", "2"), (r"x(\ln(x + 3) - \ln x)", "x*log(1+3/x)", "3", "1", r"\frac{1}{3}", r"\frac{\ln(1 + 3u)}{u}", "3"), (r"6x\sin\frac{1}{4x}", "6*x*sin(1/(4*x))", r"\frac{3}{2}", "6", "24", r"\frac{6\sin\frac{u}{4}}{u}", "Rational(3,2)")])
def _(f, s, ans, w1, w2, q, v):
    return E(rf"The curve $y = {f}$, where $x > 0$, has a horizontal asymptote. Find its equation.", f"$y = {ans}$",
             w(("y = 0", "form", r"One factor goes to $\infty$ and the other to $0$. That product is not simply $0$."), ("y = " + w1, "chain"), ("y = " + w2, "upside-down", "The number in the inner function was used the wrong way round: multiply where you divided, or divide where you multiplied.")),
             rf"Let $u = \frac{{1}}{{x}}$, so $u \to 0$ as $x \to \infty$. Then $y = {q}$ has the form $\frac{{0}}{{0}}$, and l'Hôpital's rule gives ${ans}$. The asymptote is $y = {ans}$.",
             r"Write the product as a quotient, for example with $u = \frac{1}{x}$.", [lz(s.replace("x", "(1/x)").replace("e(1/x)p", "exp"), 0, v)])


@C.kind("multi-step", 3, [(rf"3{ee}^{{2x}}", "3*exp(2*x)", (-6, -3), [((-3, -3), "chain"), ((-3, -6), "swapped"), ((6, 3), "sign")], "3", "6"), (r"\sqrt{x + 4}", "sqrt(x+4)", (Q(-1, 4), -2), [((Q(-1, 2), -2), "chain", r"The derivative of $\sqrt{x + 4}$ is $\frac{1}{2\sqrt{x + 4}}$. The $2$ is missing."), ((-2, Q(-1, 4)), "swapped"), ((Q(1, 4), 2), "sign")], "2", r"\frac{1}{4}"), (rf"5{ee}^{{-x}}", "5*exp(-x)", (5, -5), [((-5, -5), "chain", "The inner function is $-x$, so the derivative has a minus sign."), ((-5, 5), "swapped"), ((5, 5), "sign")], "5", "-5")])
def _(f, s, ab, wr, v0, v1):
    return E(rf"The limit ${LM(0, rf'\frac{{{f} + ax + b}}{{x^2}}')}$ is a real number. Find the pair $(a,\ b)$.", pp(*ab), [(pp(*t[0]), *t[1:]) for t in wr],
             rf"The numerator must be $0$ at $x = 0$: ${v0} + b = 0$, so $b = {rat(ab[1])}$. After one use of l'Hôpital's rule the denominator is $2x$, so the new numerator must also be $0$ at $x = 0$: ${v1} + a = 0$, so $a = {rat(ab[0])}$.",
             "The denominator goes to $0$. What must happen to the numerator, twice?", [f"Eq(({s}+({S(ab[0])})*x+({S(ab[1])})).subs(x,0),0)", f"Eq(diff({s}+({S(ab[0])})*x,x).subs(x,0),0)"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Implicit differentiation", "Differentiate every term with respect to $x$. Each term in $y$ brings a factor $\\frac{dy}{dx}$.",
         "Find gradients, tangents and second derivatives on curves given by an equation in $x$ and $y$.",
         rf"$\frac{{d}}{{dx}}(y^2) = 2y{DY}$ and $\frac{{d}}{{dx}}(xy) = y + x{DY}$. Collect the terms with ${DY}$ and divide.")


def impl(F, x0, y0, m):
    """dy/dx = -F_x/F_y, and the point lies on the curve."""
    return [f"Eq(simplify(({F}).subs(x,{x0}).subs(y,{y0})),0)", f"Eq(simplify((diff({F},x)+({S(m)})*diff({F},y)).subs(x,{x0}).subs(y,{y0})),0)"]


@D.kind("direct", 1, [(rf"x{ee}^y + y = 3", "x*exp(y)+y-3", (3, 0), Q(-1, 4), rf"{ee}^y + x{ee}^y{DY} + {DY} = 0", rf"1 + 3{DY} + {DY} = 0", [("-1", "product"), (r"-\frac{1}{3}", "no-dydx", rf"The last term $y$ has the derivative ${DY}$, not $0$."), (r"\frac{1}{4}", "sign")]),
                      (rf"y{ee}^x + y^3 = 10", "y*exp(x)+y**3-10", (0, 2), Q(-2, 13), rf"y{ee}^x + {ee}^x{DY} + 3y^2{DY} = 0", rf"2 + {DY} + 12{DY} = 0", [("-14", "no-dydx"), ("0", "product"), (r"\frac{2}{13}", "sign")]),
                      (r"x^2 + xy + \ln y = 6", "x**2+x*y+log(y)-6", (2, 1), Q(-5, 3), rf"2x + y + x{DY} + \frac{{1}}{{y}}{DY} = 0", rf"4 + 1 + 2{DY} + {DY} = 0", [("-3", "no-dydx"), (r"-\frac{4}{3}", "product"), (r"\frac{5}{3}", "sign")])])
def _(c, F, p, m, line, line2, wr):
    return E(f"A curve has equation ${c}$. Find the gradient of the curve at the point {pp(*p)}.", f"${rat(m)}$", w(*wr),
             f"Differentiate: ${line}$. At {pp(*p)} this is ${line2}$, so ${DY} = {rat(m)}$.", "One term contains both $x$ and $y$, so it needs the product rule.", impl(F, *p, m))


@D.kind("multi-step", 2, [("x^2 + xy + y^2 = 12", "x**2+x*y+y**2-12", 0, (2, -4), (4, -2), (2, 4), "2x + y = 0", "3x^2 = 12"), ("x^2 - xy + y^2 = 27", "x**2-x*y+y**2-27", 1, (6, 3), (3, 6), (6, -3), "2y - x = 0", "3y^2 = 27"), ("x^2 + 2xy + 3y^2 = 18", "x**2+2*x*y+3*y**2-18", 0, (3, -3), None, (3, 3), "2x + 2y = 0", "2x^2 = 18")])
def _(c, F, vert, p, other, bad, cond, last):
    two = lambda q: f"{pp(*q)} and {pp(-q[0], -q[1])}"
    oth = two(other) if other else r"$(3\sqrt{3},\ -\sqrt{3})$ and $(-3\sqrt{3},\ \sqrt{3})$"
    ax, no = ("y", "denominator") if vert else ("x", "numerator")
    v = "y" if vert else "x"
    return E(f"A curve has equation ${c}$. Find the coordinates of both points on the curve where the tangent is parallel to the ${ax}$-axis.", two(p),
             [(oth, "not-this", "At these points the tangent is parallel to the other axis."), (two(bad), "sign", "These points do not lie on the curve. Check the sign in the relation between $x$ and $y$."), (pp(*p), "one-of-two")],
             f"Differentiate and write ${DY}$ as a fraction. The tangent is parallel to the ${ax}$-axis where its {no} is zero: ${cond}$. Put this into the equation of the curve: ${last}$, so ${v} = \\pm {abs(p[1] if vert else p[0])}$. The points are {two(p)}.",
             f"Is the numerator or the denominator of ${DY}$ equal to zero there?", [f"Eq(({F}).subs(x,{p[0]}).subs(y,{p[1]}),0)", f"Eq(diff({F},{'y' if vert else 'x'}).subs(x,{p[0]}).subs(y,{p[1]}),0)"])


@D.kind("reverse", 2, [(3, 1, 2), (-1, 3, 1), (5, 2, -1)])
def _(a, x0, y0):
    b = x0 ** 2 + a * x0 * y0 + y0 ** 2
    m = -Q(2 * x0 + a * y0, a * x0 + 2 * y0)
    B_ = lambda t: x0 ** 2 + t * x0 * y0 + y0 ** 2
    a1 = -(2 * x0 + 2 * y0 * m) / (x0 * m)
    a2 = -Q(2 * x0 + 2 * y0) / (y0 + x0 * m)
    lhs = lambda t: 2 * x0 + t * y0 + (t * x0 + 2 * y0) * m
    c0, c1 = lhs(0), lhs(1) - lhs(0)
    return E(rf"The curve $x^2 + axy + y^2 = b$ passes through the point {pp(x0, y0)}, and its gradient there is ${rat(m)}$. Find the pair $(a,\ b)$.", pp(a, b),
             [(pp(a1, B_(a1)), "product"), (pp(a2, B_(a2)), "no-dydx"), (pp(b, a), "swapped"), (pp(-a, B_(-a)), "sign")],
             rf"Differentiate: $2x + ay + ax{DY} + 2y{DY} = 0$. Put in the point and the gradient: ${'' if c1 == 1 else '-' if c1 == -1 else rat(c1)}a {sg(c0)} = 0$, so $a = {a}$. Then the point gives $b = {x0 ** 2} {sg(a * x0 * y0)} + {y0 ** 2} = {b}$.",
             "The gradient gives an equation for $a$ alone.", impl(f"x**2+({a})*x*y+y**2-({b})", x0, y0, m))


@D.kind("figure", 3, [("x^3 + y^3 = 9xy", "x**3+y**3-9*x*y", 2, 4), ("x^2 - xy + y^2 = 7", "x**2-x*y+y**2-7", 3, 2), ("y^2 = x^3 + 1", "y**2-x**3-1", 2, 3)])
def _(c, F, x0, y0):
    x, y = sp.symbols("x y")
    G_ = sp.sympify(F)
    m = Q(-(G_.diff(x) / G_.diff(y)).subs({x: x0, y: y0}))
    v = x0 - y0 / m
    if y0 == 4:
        r = lambda t: 9 * math.cos(t) * math.sin(t) / (math.cos(t) ** 3 + math.sin(t) ** 3)
        paths = [[q for q in param(lambda t: r(t) * math.cos(t), lambda t: r(t) * math.sin(t), -0.7, 2.27, 400) if abs(q[0]) <= 6 and abs(q[1]) <= 6]]
    elif x0 == 3:
        k = math.sqrt(7)
        paths = [param(lambda t: k * math.cos(t) + k / math.sqrt(3) * math.sin(t), lambda t: k * math.cos(t) - k / math.sqrt(3) * math.sin(t), 0, 2 * math.pi)]
    else:
        g = lambda s: param(lambda u: u, lambda u: s * math.sqrt(max(0, u ** 3 + 1)), -1, 3.2, 200)
        paths = [list(reversed(g(-1))) + g(1)]
    assert all(abs(float(G_.subs({x: a, y: b}))) < 0.02 * (1 + abs(a) ** 3 + abs(b) ** 3) for p in paths for a, b in p[::20])
    return E(f"The curve ${c}$ is shown. The point $A$ has coordinates {pp(x0, y0)}. The tangent to the curve at $A$ meets the $x$-axis at $B$. Find the $x$-coordinate of $B$.", f"${rat(v)}$",
             w((rat(x0 + y0 * m), "upside-down", "That is where the normal at $A$ meets the $x$-axis."), (rat(y0 - m * x0), "not-this", "That is where the tangent meets the $y$-axis."), (rat(x0 + y0 / m), "sign", "Put $y = 0$ into the equation of the tangent and check the signs."), (rat(m), "stops-early", "That is the gradient of the tangent.")),
             f"Implicit differentiation gives ${DY} = {rat(m)}$ at $A$. The tangent is $y - {y0} = {rat(m)}(x - {x0})$. With $y = 0$ this gives $x = {rat(v)}$.",
             "Find the gradient at $A$, then the equation of the tangent.", impl(F, x0, y0, m) + [f"Eq({y0}+({S(m)})*({S(v)}-{x0}),0)"], fig=plane(paths=paths, points=[(x0, y0, "A")]))


@D.kind("multi-step", 3, [("x^2 + y^2 = 25", "x**2+y**2-25", (3, 4), Q(-3, 4), Q(-25, 64), Q(-1, 4), rf"2 + 2\left({DY}\right)^2 + 2y\frac{{d^2y}}{{dx^2}} = 0"), ("x^2 - y^2 = 9", "x**2-y**2-9", (5, 4), Q(5, 4), Q(-9, 64), Q(1, 4), rf"2 - 2\left({DY}\right)^2 - 2y\frac{{d^2y}}{{dx^2}} = 0"), ("y^3 + y = 2x", "y**3+y-2*x", (1, 1), Q(1, 2), Q(-3, 8), Q(-3, 4), rf"6y\left({DY}\right)^2 + (3y^2 + 1)\frac{{d^2y}}{{dx^2}} = 0")])
def _(c, F, p, m, v, bad, line):
    msg = "The letter $y$ was treated as a constant in the second differentiation." if bad != Q(-3, 4) else rf"The factor ${DY}$ appears twice in the second differentiation, so it is squared."
    return E(rf"A curve has equation ${c}$. Find the value of $\frac{{d^2y}}{{dx^2}}$ at the point {pp(*p)}.", f"${rat(v)}$",
             w((rat(m), "stops-early", "That is the first derivative at the point."), (rat(bad), "no-dydx", msg), (rat(-v), "sign")),
             rf"The first differentiation gives ${DY} = {rat(m)}$ at {pp(*p)}. Differentiate again: ${line}$. Put in the values: $\frac{{d^2y}}{{dx^2}} = {rat(v)}$.",
             rf"Differentiate the equation twice. In the second step ${DY}$ is also a function of $x$.", impl(F, *p, m) + [f"Eq((diff({F},x,2)+2*({S(m)})*diff({F},x,y)+({S(m)})**2*diff({F},y,2)+({S(v)})*diff({F},y)).subs(x,{p[0]}).subs(y,{p[1]}),0)"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Related rates and optimisation", "Write the relationship first. Differentiate it, and put in the values of the moment last.",
          "Connect the rates of change of linked quantities and find greatest or least values.",
          r"$\frac{dV}{dt} = \frac{dV}{dh} \cdot \frac{dh}{dt}$. A quantity that gets smaller has a negative rate.")


@EE.kind("figure", 2, [(12, 5, 3, -2), (8, 6, -1, 3), (15, 8, -4, -1)])
def _(l, b, dl, db):
    d = math.isqrt(l * l + b * b)
    v = Q(l * dl + b * db, d)
    say = lambda r: f"{'increasing' if r > 0 else 'decreasing'} at ${abs(r)}$ $\\text{{cm s}}^{{-1}}$"
    return E(f"The length $l$ of a rectangle is {say(dl)} and its width $w$ is {say(db)}. Find the rate of change of the diagonal $D$, in $\\text{{cm s}}^{{-1}}$, at the moment when $l = {l}$ cm and $w = {b}$ cm. Use a negative sign for a decrease.", f"${rat(v)}$",
             w((str(dl + db), "not-this", "The rates cannot simply be added. Use Pythagoras for the lengths and then differentiate."), (rf"\sqrt{{{dl * dl + db * db}}}", "not-this", "The rates were put into Pythagoras like lengths. Differentiate the equation for the lengths."), (str(l * db + b * dl), "not-this", "That is the rate of change of the area.")),
             rf"$D^2 = l^2 + w^2$, so $D\frac{{dD}}{{dt}} = l\frac{{dl}}{{dt}} + w\frac{{dw}}{{dt}}$. At this moment $D = {d}$, and ${d}\frac{{dD}}{{dt}} = {l} \cdot {pa(dl)} + {b} \cdot {pa(db)} = {l * dl + b * db}$. The rate is ${rat(v)}$ $\text{{cm s}}^{{-1}}$.",
             "Write an equation that joins the diagonal, the length and the width at every moment.", [f"Eq(diff(sqrt(({l}+({dl})*x)**2+({b}+({db})*x)**2),x).subs(x,0),{S(v)})"],
             fig=geo_fig({"a": (0, 0), "b": (l, 0), "c": (l, b), "d": (0, b)}, [seg("a", "b", "l"), seg("b", "c", "w"), seg("c", "d"), seg("d", "a"), seg("a", "c", "D", color="accent")], height=150))


@EE.kind("figure", 2, [("Nadia", "Her", Q(9, 2), Q(3, 2), Q(6, 5)), ("Hugo", "His", 6, Q(3, 2), Q(3, 2)), ("Sofia", "Her", 5, Q(9, 5), Q(8, 5))])
def _(who, her, L, p, v):
    L = Q(L)
    k = p / (L - p)
    s = k * v
    x = 5.0
    z = x + float(k) * x
    return E(f"{who} is ${nn(p)}$ m tall and walks away from a street lamp that is ${nn(L)}$ m high. {her} speed is ${nn(v)}$ $\\text{{m s}}^{{-1}}$. Find the rate, in $\\text{{m s}}^{{-1}}$, at which the length $s$ of the shadow is increasing.", f"${nn(s)}$",
             w((nn(v + s), "stops-early", "That is the speed of the tip of the shadow along the ground, not the rate at which the shadow gets longer."), (nn(p / L * v), "not-this", "The ratio of the heights equals the ratio of the shadow to the whole distance from the lamp, not to the distance walked."), (nn(v), "not-this", "The shadow does not grow at the walking speed.")),
             rf"Similar triangles give $\frac{{s}}{{x + s}} = \frac{{{nn(p)}}}{{{nn(L)}}}$, so $s = {rat(k)}x$. Then $\frac{{ds}}{{dt}} = {rat(k)} \cdot {nn(v)} = {nn(s)}$ $\text{{m s}}^{{-1}}$.",
             "Two similar triangles share the tip of the shadow.", [f"Eq(solve(z/(x+z)-{S(p)}/{S(L)},z)[0].subs(x,1)*{S(v)},{S(s)})"],
             fig=geo_fig({"O": (0, 0), "L": (0, L), "A": (x, 0), "B": (x, p), "T": (z, 0), "M": (1.08 * z, 0), "N": (1.08 * z, p)}, [seg("O", "L", f"{nn(L)} m"), seg("A", "B"), seg("M", "N", f"{nn(p)} m", dashed=True), seg("O", "A", "x"), seg("A", "T", "s"), seg("L", "T", dashed=True)], height=170))


@EE.kind("figure", 2, [("balloon", "rises", 40, 30, Q(2)), ("drone", "rises", 60, 80, Q(5)), ("drone", "comes down", 24, 18, Q(-3))])
def _(th, does, d, h, v):
    D2 = d * d + h * h
    a = v * d / D2
    cs = rat(Q(d, math.isqrt(D2)))
    return E(f"A {th} {does} vertically at ${nn(abs(v))}$ $\\text{{m s}}^{{-1}}$. An observer stands on level ground ${d}$ m from the point directly below it. Let $\\theta$ be the angle of elevation of the {th} in radians. Find the value of $\\frac{{d\\theta}}{{dt}}$, in radians per second, when the {th} is ${h}$ m above the ground.", f"${nn(a)}$",
             w((nn(v / d), "chain", r"That is the rate of change of $\tan\theta$, not of $\theta$."), (nn(v / d * Q(D2, d * d)), "upside-down", r"Divide by $\sec^2\theta$. It was multiplied."), (nn(v * h / D2), "not-this", r"The factor is $\cos^2\theta$. The product $\sin\theta\cos\theta$ was used."), (nn(-a), "sign")),
             rf"$\tan\theta = \frac{{y}}{{{d}}}$, so $\sec^2\theta\,\frac{{d\theta}}{{dt}} = \frac{{1}}{{{d}}} \cdot \frac{{dy}}{{dt}} = {nn(v / d)}$. When $y = {h}$ the distance to the {th} is ${math.isqrt(D2)}$ m, so $\cos\theta = {cs}$. Then $\frac{{d\theta}}{{dt}} = {nn(v / d)} \cdot \left({cs}\right)^2 = {nn(a)}$ radians per second.",
             r"Write $\tan\theta$ in terms of the height.", [f"Eq(diff(atan(({h}+({S(v)})*x)/{d}),x).subs(x,0),{S(a)})"],
             fig=geo_fig({"O": (0, 0), "A": (d, 0), "B": (d, h)}, [seg("O", "A", f"{d} m"), seg("A", "B", "y"), seg("O", "B", dashed=True), ang("O", "A", "B", "θ")], show=("O", "B"), height=170))


@EE.kind("figure", 2, [(3, 12, 4, 4, "poured in"), (5, 10, 6, 4, "poured in"), (6, 9, -8, 3, "leaking out")])
def _(R, H, q, h, how):
    c = Q(q * H * H, R * R * h * h)
    f = lambda t: ("-" if t < 0 else "") + (rf"\frac{{{abs(t.p)}}}{{\pi}}" if t.q == 1 else rf"\frac{{{abs(t.p)}}}{{{t.q}\pi}}")
    k = Q(R * R, H * H)
    co = lambda t: "" if t == 1 else rat(t)
    return E(f"A container is a cone with its vertex at the bottom. Its height is ${H}$ cm and the radius of the top is ${R}$ cm. Water is {how} at ${abs(q)}$ $\\text{{cm}}^3\\text{{ s}}^{{-1}}$. Find the rate of change of the depth of the water, in $\\text{{cm s}}^{{-1}}$, when the depth is ${h}$ cm. Give an exact answer.", f"${f(c)}$",
             w((f(Q(q, R * R)), "not-this", "The radius of the water surface is not the radius of the top. It changes with the depth."), (f(3 * c), "chain", "The radius was treated as a constant. Write $V$ in terms of $h$ alone before you differentiate."), (f(Q(q * R * R, H * H * h * h)), "upside-down", "The ratio of radius to height is upside down."), (f(-c), "sign")),
             rf"Similar triangles give $r = {rat(Q(R, H))}h$, so $V = \frac{{1}}{{3}}\pi r^2h = {rat(k / 3)}\pi h^3$ and $\frac{{dV}}{{dt}} = {rat(k)}\pi h^2\frac{{dh}}{{dt}}$. With $h = {h}$: ${q} = {co(k * h * h)}\pi\frac{{dh}}{{dt}}$, so $\frac{{dh}}{{dt}} = {f(c)}$.",
             "Use similar triangles to write the radius of the water in terms of its depth.", [f"Eq(simplify(diff(pi*({S(Q(R, H))}*x)**2*x/3,x).subs(x,{h})*({S(c)})/pi-({q})),0)"],
             fig=geo_fig({"V": (0, 0), "A": (-R, H), "B": (R, H), "C": (0, H), "M": (-1.3 * R, 0), "N": (-1.3 * R, H), "P": (-R * h / H, h), "Q": (R * h / H, h)}, [seg("V", "A"), seg("V", "B"), seg("A", "C"), seg("C", "B", f"{R} cm"), seg("V", "C", dashed=True), seg("M", "N", f"{H} cm", dashed=True), seg("P", "Q", color="accent")], height=190))


@EE.kind("multi-step", 3, [(2, 1, 3), (2, 2, 1), (3, 1, 2)])
def _(k, m, y):
    x, c = k * m * y, (k * m * y) ** 2 + k * y * y
    st = "the $y$-coordinate is decreasing at the same rate as the $x$-coordinate is increasing" if m == 1 else "the $y$-coordinate is decreasing at twice the rate at which the $x$-coordinate is increasing"
    r = sp.sqrt(Q(c, m * m + k))
    bad = "$(" + ",\\ ".join(sp.latex(z).replace(" ", "") for z in (m * r, r)) + ")$"
    return E(f"A point $P$ moves along the part of the curve $x^2 + {k}y^2 = {c}$ where $x > 0$ and $y > 0$. At one moment {st}. Find the coordinates of $P$ at this moment.", pp(x, y),
             [(bad, "chain", f"The coefficient ${k}$ of $y^2$ was lost when the equation was differentiated."), (pp(y, x), "swapped"), (pp(x, -y), "sign", r"Both coordinates are positive. It is $\frac{dy}{dt}$ that is negative.")],
             rf"Differentiate with respect to $t$: $2x\frac{{dx}}{{dt}} + {2 * k}y\frac{{dy}}{{dt}} = 0$. Put in $\frac{{dy}}{{dt}} = -{'' if m == 1 else m}\frac{{dx}}{{dt}}$: $2x = {2 * k * m}y$, so $x = {k * m}y$. The equation of the curve gives ${(k * m) ** 2 + k}y^2 = {c}$, so $y = {y}$ and $x = {x}$.",
             r"Write the condition as an equation between $\frac{dx}{dt}$ and $\frac{dy}{dt}$.", [f"Eq({x}**2+{k}*{y}**2,{c})", f"Eq(2*{x}-{m}*2*{k}*{y},0)"])


@EE.kind("figure", 3, [(9, 4, "A film screen", 8), (8, 2, "A large painting", 6), (12, 3, "A large sign", 9)])
def _(a, b, what, d):
    r = math.isqrt(a * b)
    return E(f"{what} hangs on a vertical wall. Its lower edge is ${b}$ m and its upper edge is ${a}$ m above the eye level of a visitor. The visitor stands $x$ m from the wall. The lines from the visitor's eye to the two edges form the angle $\\theta$, as shown. Find the value of $x$ for which $\\theta$ is greatest.", f"${r}$",
             w((nn(Q(a + b, 2)), "not-this", "That is the height of the middle, not the best distance."), (str(a - b), "not-this", "That is the height of the object itself."), (str(a * b), "stops-early", "That is $x^2$. The square root still has to be taken.")),
             rf"$\theta = \arctan\frac{{{a}}}{{x}} - \arctan\frac{{{b}}}{{x}}$, so $\frac{{d\theta}}{{dx}} = -\frac{{{a}}}{{x^2 + {a * a}}} + \frac{{{b}}}{{x^2 + {b * b}}}$. This is zero when ${a}(x^2 + {b * b}) = {b}(x^2 + {a * a})$, so $x^2 = {a * b}$ and $x = {r}$. A graph of $\theta$ shows that this is a maximum.",
             r"Write $\theta$ as a difference of two arctangents.", [f"Eq(simplify(diff(atan({a}/x)-atan({b}/x),x).subs(x,{r})),0)", f"diff(atan({a}/x)-atan({b}/x),x).subs(x,{r - 1}) > 0", f"diff(atan({a}/x)-atan({b}/x),x).subs(x,{r + 1}) < 0"],
             fig=geo_fig({"E": (0, 0), "W": (d, 0), "L": (d, b), "U": (d, a)}, [seg("E", "W", "x"), seg("W", "L", f"{b} m"), seg("L", "U", color="accent"), seg("E", "L"), seg("E", "U"), ang("E", "L", "U", "θ")], show=("E",), height=210))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "Integrating the library and partial fractions", "Change the integrand into standard forms before you integrate.",
          "Integrate with the arctan and arcsin forms, trigonometric identities and partial fractions.",
          r"$\int \frac{1}{a^2 + x^2}\,dx = \frac{1}{a}\arctan\frac{x}{a} + C$ and $\int \frac{1}{\sqrt{a^2 - x^2}}\,dx = \arcsin\frac{x}{a} + C$. Partial fractions lead to logarithms.")


@F_.kind("find-the-mistake", 1, [("Mira", r"\arctan\frac{x}{3}", r"\frac{1}{x^2 + 9}", "atan(x/3)", "1/(x**2+9)", Q(1, 3), r"\frac{3}{x^2 + 9}", [("3", "upside-down", "$F'(x)$ is $3$ times $f(x)$, so divide by $3$. It was multiplied."), (r"\frac{1}{9}", "a-factor", "The factor is one over $a$, not one over $a^2$."), ("1", "a-factor")]),
                                  ("Jonas", r"\frac{1}{4}\arcsin\frac{x}{4}", r"\frac{1}{\sqrt{16 - x^2}}", "asin(x/4)/4", "1/sqrt(16-x**2)", Q(4), r"\frac{1}{4\sqrt{16 - x^2}}", [(r"\frac{1}{4}", "upside-down", r"$F'(x)$ is $\frac{1}{4}$ of $f(x)$, so multiply by $4$. It was divided."), ("1", "a-factor", "The arcsin form has no factor in front. Differentiate $F(x)$ to see this."), ("16", "power-inside", "Differentiate $F(x)$ and compare it with $f(x)$.")]),
                                  ("Amira", r"5\tan 5x", r"\sec^2 5x", "5*tan(5*x)", "sec(5*x)**2", Q(1, 25), r"25\sec^2 5x", [(r"\frac{1}{5}", "chain", r"The derivative of $5\tan 5x$ is $25\sec^2 5x$, not $5\sec^2 5x$."), ("5", "upside-down", "$F'(x)$ is larger than $f(x)$, so the constant must be less than $1$."), ("25", "upside-down", "$F'(x)$ is $25$ times $f(x)$, so divide by $25$. It was multiplied.")])])
def _(who, G_, f, sG, sf, k, d, wr):
    return E(rf"{who} writes $F(x) = {G_}$ as an antiderivative of $f(x) = {f}$. This is not correct. By what constant must $F(x)$ be multiplied to make it correct?", f"${rat(k)}$", w(*wr),
             rf"$F'(x) = {d}$. This is not $f(x)$, but ${rat(k)} \cdot F'(x) = f(x)$. So the constant is ${rat(k)}$.", "Differentiate $F(x)$ and compare the result with $f(x)$.", [nz(f"{S(k)}*diff({sG},x).subs(x,Rational(1,7))", f"({sf}).subs(x,Rational(1,7))")])


@F_.kind("direct", 2, [(r"\frac{3}{2}", r"\frac{1}{4x^2 + 9}", "1/(4*x**2+9)", "Rational(3,2)", "24", r"\frac{1}{6}\arctan\frac{2x}{3}", [("12", "chain", "The factor from the coefficient of $x$ is missing."), ("8", "a-factor"), ("4", "stops-early", r"That is the value of $\arctan 1$. Two factors are still missing.")]),
                       (r"\frac{1}{3}", r"\frac{1}{\sqrt{4 - 9x^2}}", "1/sqrt(4-9*x**2)", "Rational(1,3)", "18", r"\frac{1}{3}\arcsin\frac{3x}{2}", [("6", "chain", "The factor from the coefficient of $x$ is missing."), ("36", "a-factor", r"The arcsin form has no factor $\frac{1}{a}$. Only the coefficient of $x$ matters."), ("9", "not-this", r"$\arcsin\frac{1}{2}$ is $\frac{\pi}{6}$, not $\frac{\pi}{3}$.")]),
                       (r"\frac{\sqrt{3}}{5}", r"\frac{1}{1 + 25x^2}", "1/(1+25*x**2)", "sqrt(3)/5", "15", r"\frac{1}{5}\arctan 5x", [("3", "chain", "The factor from the coefficient of $x$ is missing."), ("30", "not-this", r"$\arctan\sqrt{3}$ is $\frac{\pi}{3}$, not $\frac{\pi}{6}$."), ("75", "chain", "The factor from the coefficient of $x$ is taken once, not twice.")])])
def _(b, f, s, sb, k, G_, wr):
    p = lambda t: rf"\frac{{\pi}}{{{t}}}"
    return E(f"Find the exact value of ${IN(0, b, f)}$.", f"${p(k)}$", w(*[(p(t[0]), *t[1:]) for t in wr]),
             rf"An antiderivative is ${G_}$. At $x = 0$ it is $0$, and at $x = {b}$ it is ${p(k)}$.", "Write the $x$ term as the square of a multiple of $x$. Then use the standard form.", [iz(s, 0, sb, f"pi/{k}")])


@F_.kind("reverse", 2, [(2, -3, 3, 4), (-1, 4, 2, -5), (5, 1, -2, 6)])
def _(r, s, A_, B_):
    k, q = A_ + B_, -A_ * s - B_ * r
    fr = lambda t: f"x {sg(-t)}"
    k2 = Q(A_ * (r + s) - q, r)
    num = f"kx {sg(q)}"
    return E(rf"It is given that $\frac{{{num}}}{{({fr(r)})({fr(s)})}} = \frac{{{A_}}}{{{fr(r)}}} + \frac{{B}}{{{fr(s)}}}$ for all $x$ where both sides are defined. Find the pair $(k,\ B)$.", pp(k, B_),
             [(pp(k2, k2 - A_), "sign", f"At $x = {r}$ the other bracket is ${r} - {pa(s)} = {r - s}$. A sign was lost there."), (pp(B_, k), "swapped"), (pp(A_ - B_, -B_), "sign")],
             rf"Multiply by both brackets: ${num} = {A_}({fr(s)}) + B({fr(r)})$. At $x = {r}$: ${'-k' if r == -1 else f'{r}k'} {sg(q)} = {A_ * (r - s)}$, so $k = {k}$. The coefficients of $x$ give $k = {A_} + B$, so $B = {B_}$.",
             "Multiply both sides by the two brackets. Then put in the value of $x$ that makes the term with $B$ zero.", [f"Eq(simplify((({k})*x+({q}))/((x-({r}))*(x-({s})))-({A_})/(x-({r}))-({B_})/(x-({s}))),0)"])


@F_.kind("multi-step", 2, [(r"\frac{3}{(x - 1)(x + 2)}", 3, 1, -2, 2, 4), (r"\frac{2}{x(x + 2)}", 2, 0, -2, 1, 6), (r"\frac{4}{(x - 3)(x + 1)}", 4, 3, -1, 4, 7)])
def _(f, N_, r, s, a, b):
    assert N_ == r - s
    k = Q(b - r, b - s) / Q(a - r, a - s)
    bad = Q((b - r) * (b - s), (a - r) * (a - s))
    t = lambda v: rf"\ln {rat(v)}" if Q(v).q == 1 else rf"\ln\frac{{{Q(v).p}}}{{{Q(v).q}}}"
    b1 = "x" if r == 0 else f"x - {r}"
    return E(rf"Find the exact value of ${IN(a, b, f)}$. Give your answer in the form $\ln k$, where $k$ is a rational number.", f"${t(k)}$",
             w((t(bad), "sign", "One of the two partial fractions is negative, so its logarithm is subtracted."), (t(k ** N_), "a-factor", f"The two partial fractions have numerators $1$ and $-1$, not ${N_}$ and $-{N_}$."), (t(1 / k), "upside-down")),
             rf"Partial fractions: ${f} = \frac{{1}}{{{b1}}} - \frac{{1}}{{x + {-s}}}$. An antiderivative is $\ln\left|\frac{{{b1}}}{{x + {-s}}}\right|$. Its values at ${b}$ and ${a}$ are $\ln {rat(Q(b - r, b - s))}$ and $\ln {rat(Q(a - r, a - s))}$, and the difference is ${t(k)}$.",
             "Split the integrand into two partial fractions.", [iz(f"{N_}/((x-{r})*(x-({s})))", a, b, f"log({S(k)})")])


@F_.kind("multi-step", 2, [(r"\tan^2 x", r"\frac{\pi}{4}", "tan(x)**2", "pi/4", r"1 - \frac{\pi}{4}", "1-pi/4", r"\sec^2 x - 1", r"\tan x - x", [(r"\frac{1}{3}", "chain", r"The power rule needs the factor $\sec^2 x$ in the integrand. It is not there."), (r"1 + \frac{\pi}{4}", "sign", r"The identity is $\tan^2 x = \sec^2 x - 1$."), ("1", "stops-early", r"The term $-1$ in $\sec^2 x - 1$ was not integrated.")]),
                           (r"\tan^2 x", r"\frac{\pi}{3}", "tan(x)**2", "pi/3", r"\sqrt{3} - \frac{\pi}{3}", "sqrt(3)-pi/3", r"\sec^2 x - 1", r"\tan x - x", [(r"\sqrt{3}", "stops-early", r"The term $-1$ in $\sec^2 x - 1$ was not integrated."), (r"\sqrt{3} + \frac{\pi}{3}", "sign", r"The identity is $\tan^2 x = \sec^2 x - 1$."), ("3", "stops-early", r"That is the value of $\tan^2 x$ at the upper limit. Nothing was integrated.")]),
                           (r"\tan^2\frac{x}{2}", r"\frac{\pi}{2}", "tan(x/2)**2", "pi/2", r"2 - \frac{\pi}{2}", "2-pi/2", r"\sec^2\frac{x}{2} - 1", r"2\tan\frac{x}{2} - x", [(r"1 - \frac{\pi}{2}", "chain", r"An antiderivative of $\sec^2\frac{x}{2}$ is $2\tan\frac{x}{2}$. The factor $2$ is missing."), (r"2 + \frac{\pi}{2}", "sign", r"The identity is $\tan^2 u = \sec^2 u - 1$."), ("2", "stops-early", "The term $-1$ after the identity was not integrated.")])])
def _(f, b, s, sb, ans, v, idn, G_, wr):
    return E(f"Find the exact value of ${IN(0, b, f)}$.", f"${ans}$", w(*wr), rf"${f} = {idn}$, so an antiderivative is ${G_}$. The integral is ${ans}$.",
             r"Use an identity to bring in $\sec^2$, which you can integrate.", [iz(s, 0, sb, v)])


@F_.kind("multi-step", 3, [("x^2 + 4x + 13", "x**2+4*x+13", -2, 1, "(x + 2)^2 + 9", "x + 2", 3, r"\frac{\pi}{12}", "pi/12", (r"\frac{\pi}{4}", r"\frac{\pi}{36}", r"\ln 2")), ("x^2 - 6x + 13", "x**2-6*x+13", 3, 5, "(x - 3)^2 + 4", "x - 3", 2, r"\frac{\pi}{8}", "pi/8", (r"\frac{\pi}{4}", r"\frac{\pi}{16}", r"\ln 2")), ("x^2 - 2x + 4", "x**2-2*x+4", 1, 4, "(x - 1)^2 + 3", "x - 1", r"\sqrt{3}", r"\frac{\sqrt{3}\pi}{9}", "sqrt(3)*pi/9", (r"\frac{\pi}{3}", r"\frac{\pi}{9}", r"\ln 4"))])
def _(q, s, a, b, sq, u, c, ans, v, wr):
    return E(rf"By completing the square, find the exact value of ${IN(a, b, rf'\frac{{1}}{{{q}}}')}$.", f"${ans}$",
             w((wr[0], "a-factor"), (wr[1], "a-factor", rf"The factor in front is $\frac{{1}}{{a}}$, not $\frac{{1}}{{a^2}}$. Here $a = {c}$."), (wr[2], "not-this", "A logarithm appears only when the numerator is a multiple of the derivative of the denominator.")),
             rf"${q} = {sq}$, so an antiderivative is $\frac{{1}}{{{c}}}\arctan\frac{{{u}}}{{{c}}}$. At $x = {a}$ it is $0$ and at $x = {b}$ it is ${ans}$.", "Write the denominator as a square plus a positive number.", [iz(f"1/({s})", a, b, v)])


# ---------------------------------------------------------------- G
G = Part("G", 2, "Integration by substitution", "Take the inner function as $u$. Change $dx$ and the limits too.",
         "Integrate by substitution, with a new variable, a new differential and new limits.",
         r"If $u = g(x)$, then $du = g'(x)\,dx$ and $x = a$ becomes $u = g(a)$.")


@G.kind("direct", 1, [(r"x^2\sqrt{x^3 + 4}", "x**2*sqrt(x**3+4)", "u = x^3 + 4", r"\frac{1}{3}\displaystyle\int u^{\frac{1}{2}}\,du", r"\frac{2}{9}(x^3 + 4)^{\frac{3}{2}}", "2*(x**3+4)**Rational(3,2)/9", [(r"\frac{2}{3}(x^3 + 4)^{\frac{3}{2}}", "chain", r"$du = 3x^2\,dx$, so a factor $\frac{1}{3}$ is needed."), (r"\frac{1}{3}(x^3 + 4)^{\frac{3}{2}}", "power-inside", r"After raising the power to $\frac{3}{2}$, divide by $\frac{3}{2}$."), (r"\frac{2}{9}(x^3 + 4)^{\frac{1}{2}}", "power-inside", "The power must go up by $1$.")]),
                      (rf"{ee}^{{\cos x}}\sin x", "exp(cos(x))*sin(x)", r"u = \cos x", rf"-\displaystyle\int {ee}^u\,du", rf"-{ee}^{{\cos x}}", "-exp(cos(x))", [(rf"{ee}^{{\cos x}}", "sign", r"$du = -\sin x\,dx$, so a minus sign is needed."), (rf"-{ee}^{{\cos x}}\cos x", "not-this", r"The factor $\sin x$ is used up in $du$. It is not integrated separately."), (rf"-{ee}^{{\sin x}}", "not-this", "Put back the original inner function for $u$.")]),
                      (r"\frac{(\ln x)^3}{x}", "log(x)**3/x", r"u = \ln x", r"\displaystyle\int u^3\,du", r"\frac{(\ln x)^4}{4}", "log(x)**4/4", [(r"\frac{(\ln x)^4}{4x}", "not-this", r"The factor $\frac{1}{x}$ is used up in $du$."), (r"(\ln x)^4", "power-inside", "After raising the power, divide by the new power."), (r"3(\ln x)^2", "not-this", "The power was differentiated, not integrated.")])])
def _(f, s, u, mid, ans, v, wr):
    return E(rf"Find $\displaystyle\int {f}\,dx$. Use $C$ for the constant of integration.", f"${ans} + C$", w(*[(t[0] + " + C", *t[1:]) for t in wr]),
             rf"Let ${u}$. The integral becomes ${mid}$, which gives ${ans} + C$.", "Which part of the integrand is the derivative of another part, up to a constant?", [nz(f"diff({v},x).subs(x,2)", f"({s}).subs(x,2)")])


@G.kind("stripped-drill", 2, [("4", r"\frac{x}{\sqrt{x^2 + 9}}", "x^2 + 9", r"u^{-\frac{1}{2}}", (Q(1, 2), 9, 25), "4", "x/sqrt(x**2+9)", "x**(-Rational(1,2))", 4, r"du = 2x\,dx"), ("2", r"x^2(x^3 + 1)^5", "x^3 + 1", "u^5", (Q(1, 3), 1, 9), "2", "x**2*(x**3+1)**5", "x**5", 2, r"du = 3x^2\,dx"), (r"\frac{\pi}{2}", r"\frac{\sin x}{(1 + 2\cos x)^2}", r"1 + 2\cos x", "u^{-2}", (Q(-1, 2), 3, 1), r"\frac{\pi}{2}", "sin(x)/(1+2*cos(x))**2", "x**(-2)", "pi/2", r"du = -2\sin x\,dx")])
def _(b, f, u, g, t, xl, s, sg_, sb, du):
    k, p, q = t
    tr = lambda k_, p_, q_: f"$({rat(k_)},\\ {p_},\\ {q_})$"
    return E(rf"The substitution $u = {u}$ changes ${IN(0, b, f)}$ into $k\displaystyle\int_p^q {g}\,du$, where $x = 0$ gives $u = p$. Find $(k,\ p,\ q)$. Do not evaluate the integral.", tr(*t),
             [(tr(k, 0, xl), "x-limits"), (tr(1 / k, p, q), "upside-down", f"${du}$, so divide by the constant. It was multiplied."), (tr(k, q, p), "swapped", "The lower limit of $u$ comes from $x = 0$, even when it is the larger number."), (tr(1, p, q), "chain", f"${du}$, so a constant is needed in front of the integral.")],
             rf"${du}$, so $k = {rat(k)}$. At $x = 0$, $u = {p}$. At $x = {b}$, $u = {q}$.", "Find $du$ first. Then put each limit of $x$ into $u$.", [f"Abs(N(Integral({s},(x,0,{sb})))-N({S(k)}*Integral({sg_},(x,{p},{q}))))<1e-6"])


@G.kind("figure", 2, [([(0, 2), (2, 4), (4, -2)], IN(0, 2, "xf(x^2)"), "u = x^2", Q(1, 2), 4, 2, "du = 2x\\,dx"), ([(0, 1), (3, 4), (5, 0), (6, -2)], IN(0, 3, "f(2x)"), "u = 2x", Q(1, 2), 6, 3, "du = 2\\,dx"), ([(0, 4), (2, 0), (4, 3)], IN(1, f"{ee}^4", r"\frac{f(\ln x)}{x}"), r"u = \ln x", Q(1), 4, None, r"du = \frac{1}{x}\,dx")])
def _(p, itg, u, k, U, xm, du):
    def ar(lo, hi):
        t = Q(0)
        for (a, b), (c, d) in zip(p, p[1:]):
            l, h = max(a, lo), min(c, hi)
            if l < h:
                f = lambda z: b + Q((d - b) * (z - a), c - a)
                t += (f(l) + f(h)) * (h - l) / 2
        return t
    T = ar(0, U)
    v = k * T
    wr = [(rat(T), "chain", f"${du}$, so a factor $\\frac{{1}}{{2}}$ is needed."), (rat(k * ar(0, xm)), "x-limits"), (rat(2 * T), "upside-down", f"${du}$, so divide by $2$. It was multiplied.")] if xm else [
        (rat(ar(1, 4)), "x-limits", r"At $x = 1$ the new variable is $\ln 1 = 0$, not $1$."), (rat(T / 2), "chain", f"${du}$, so no extra factor is needed."), (str(p[-1][1] - p[0][1]), "not-this", "That is $f(4) - f(0)$. The area is needed, not the change in $f$.")]
    parts = [ar(a[0], b[0]) for a, b in zip(p, p[1:])]
    pw = rat(parts[0]) + "".join(" " + sg(t) for t in parts[1:])
    chk = "+".join(f"integrate({b}+Rational({d - b},{c - a})*(x-{a}),(x,{a},{c}))" for (a, b), (c, d) in zip(p, p[1:]))
    kk = "" if k == 1 else r"\frac{1}{2}"
    return E(f"The graph of $y = f(x)$ is shown. Find ${itg}$.", f"${rat(v)}$", w(*wr),
             rf"Let ${u}$, so ${du}$. The limits of $u$ are $0$ and ${U}$, and the integral is ${kk}\displaystyle\int_0^{U} f(u)\,du$. Areas from the graph give $\displaystyle\int_0^{U} f(u)\,du = {pw} = {rat(T)}$. The answer is ${rat(v)}$.",
             "Substitute first. Then use areas from the graph. An area below the $x$-axis counts as negative.", [f"Eq({S(k)}*({chk}),{S(v)})"], fig=plane(x=(-1, 7), y=(-3, 5), paths=[fl(p)]))


@G.kind("multi-step", 2, [(r"\frac{x}{\sqrt{x + 1}}", "x/sqrt(x+1)", "3", "u = x + 1", Q(8, 3), IN(1, 4, r"\frac{u - 1}{\sqrt{u}}", "u"), [("0", "x-limits"), (rat(Q(20, 3)), "sign", "If $u = x + 1$, then $x = u - 1$."), (rat(Q(14, 3)), "not-this", "The numerator $x$ was replaced by $u$, not by $u - 1$.")]),
                          (r"x(1 - x)^7", "x*(1-x)**7", "1", "u = 1 - x", Q(1, 72), IN(0, 1, r"(1 - u)u^7", "u"), [(rat(Q(-1, 72)), "sign", "The minus sign in $du = -dx$ and the change of the limits belong together."), (rat(Q(17, 72)), "sign", "If $u = 1 - x$, then $x = 1 - u$."), (rat(Q(1, 9)), "not-this", "The factor $x$ was replaced by $u$, not by $1 - u$.")]),
                          (r"x\sqrt{2x + 1}", "x*sqrt(2*x+1)", "4", "u = 2x + 1", Q(298, 15), IN(1, 9, r"\frac{u - 1}{2} \cdot \sqrt{u} \cdot \frac{1}{2}", "u"), [(rat(Q(428, 15)), "sign", r"If $u = 2x + 1$, then $x = \frac{u - 1}{2}$."), (rat(Q(596, 15)), "chain", r"$dx = \frac{1}{2}\,du$. This factor is missing."), (rat(Q(121, 5)), "not-this", r"The factor $x$ was replaced by $\frac{u}{2}$, not by $\frac{u - 1}{2}$.")])])
def _(f, s, b, u, v, mid, wr):
    return E(f"Use the substitution ${u}$ to find the exact value of ${IN(0, b, f)}$.", f"${rat(v)}$", w(*wr),
             rf"With ${u}$ the integral becomes ${mid}$. Expand the integrand and integrate the powers of $u$ to get ${rat(v)}$.", "The factor $x$ must be written in terms of $u$ as well.", [iz(s, 0, b, S(v))])


@G.kind("multi-step", 3, [(r"\sqrt{4 - x^2}", "sqrt(4-x**2)", "1", "1", r"2\sin\theta", r"\frac{\pi}{6}", r"4\cos^2\theta", r"\frac{\pi}{3} + \frac{\sqrt{3}}{2}", "pi/3+sqrt(3)/2", [("1", "chain", r"$dx = 2\cos\theta\,d\theta$. The factor from $dx$ is missing."), (r"\frac{\pi}{3} - \frac{\sqrt{3}}{2}", "sign", r"$\cos^2\theta = \frac{1}{2}(1 + \cos 2\theta)$, with a plus sign."), (r"\frac{2\pi}{3} + \sqrt{3}", "a-factor", r"The factor $\frac{1}{2}$ in $\cos^2\theta = \frac{1}{2}(1 + \cos 2\theta)$ is missing.")]),
                          (r"\sqrt{9 - x^2}", "sqrt(9-x**2)", r"\frac{3\sqrt{2}}{2}", "3*sqrt(2)/2", r"3\sin\theta", r"\frac{\pi}{4}", r"9\cos^2\theta", r"\frac{9\pi}{8} + \frac{9}{4}", "9*pi/8+Rational(9,4)", [(r"\frac{3\sqrt{2}}{2}", "chain", r"$dx = 3\cos\theta\,d\theta$. The factor from $dx$ is missing."), (r"\frac{9\pi}{8} - \frac{9}{4}", "sign", r"$\cos^2\theta = \frac{1}{2}(1 + \cos 2\theta)$, with a plus sign."), (r"\frac{9\pi}{4} + \frac{9}{2}", "a-factor", r"The factor $\frac{1}{2}$ in $\cos^2\theta = \frac{1}{2}(1 + \cos 2\theta)$ is missing.")]),
                          (r"\frac{x^2}{\sqrt{1 - x^2}}", "x**2/sqrt(1-x**2)", r"\frac{1}{2}", "Rational(1,2)", r"\sin\theta", r"\frac{\pi}{6}", r"\sin^2\theta", r"\frac{\pi}{12} - \frac{\sqrt{3}}{8}", "pi/12-sqrt(3)/8", [(r"\frac{1}{24}", "not-this", "That is the integral of $x^2$ alone. The square root was left out."), (r"\frac{\pi}{12} + \frac{\sqrt{3}}{8}", "sign", r"$\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$, with a minus sign."), (r"\frac{\pi}{6} - \frac{\sqrt{3}}{4}", "a-factor", r"The factor $\frac{1}{2}$ in $\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$ is missing.")])])
def _(f, s, b, sb, x_, up, g, ans, v, wr):
    return E(rf"Use the substitution $x = {x_}$ to find the exact value of ${IN(0, b, f)}$.", f"${ans}$", w(*wr),
             rf"The new limits are $0$ and ${up}$. After the square root and $dx$ are changed, the integral is ${IN(0, up, g, r'\theta')}$. A double angle identity gives ${ans}$.",
             r"Change three things: the integrand, $dx$ and the limits. Then use a double angle identity.", [iz(s, 0, sb, v)])


# ---------------------------------------------------------------- H
H = Part("H", 2, "Integration by parts", "Differentiate the factor that becomes simpler and integrate the other one.",
         "Integrate products, logarithms and inverse trigonometric functions by parts, more than once if needed.",
         r"$\int u\frac{dv}{dx}\,dx = uv - \int v\frac{du}{dx}\,dx$. Take $u$ as a logarithm or an inverse function first, then a power of $x$.")
UVONLY = "That is only $uv$. The second integral is missing."


@H.kind("direct", 1, [(r"x\cos 3x", "x*cos(3*x)", r"\frac{\pi}{6}", "pi/6", r"\frac{\pi}{18} - \frac{1}{9}", "pi/18-Rational(1,9)", r"\frac{x\sin 3x}{3} + \frac{\cos 3x}{9}", [(r"\frac{\pi}{18} + \frac{1}{9}", "parts-sign"), (r"\frac{\pi}{6} - 1", "chain", r"Integrating $\cos 3x$ and $\sin 3x$ gives a factor $\frac{1}{3}$ each time."), (r"\frac{\pi}{18}", "stops-early", UVONLY)]),
                      (rf"x{ee}^{{-2x}}", "x*exp(-2*x)", "1", "1", rf"\frac{{1}}{{4}} - \frac{{3}}{{4{ee}^2}}", "Rational(1,4)-3*exp(-2)/4", rf"-\frac{{x{ee}^{{-2x}}}}{{2}} - \frac{{{ee}^{{-2x}}}}{{4}}", [(rf"-\frac{{1}}{{4}} - \frac{{1}}{{4{ee}^2}}", "parts-sign"), (rf"1 - \frac{{2}}{{{ee}^2}}", "chain", rf"Integrating ${ee}^{{-2x}}$ gives a factor $-\frac{{1}}{{2}}$ each time, not $-1$."), (rf"-\frac{{1}}{{2{ee}^2}}", "stops-early", UVONLY)]),
                      (r"x\sec^2 x", "x*sec(x)**2", r"\frac{\pi}{3}", "pi/3", r"\frac{\sqrt{3}\pi}{3} - \ln 2", "sqrt(3)*pi/3-log(2)", r"x\tan x + \ln|\cos x|", [(r"\frac{\sqrt{3}\pi}{3} + \ln 2", "parts-sign"), (r"\frac{\pi}{3} - \ln 2", "stops-early", r"The factor $\tan\frac{\pi}{3} = \sqrt{3}$ is missing in the first term."), (r"\frac{\sqrt{3}\pi}{3}", "stops-early", UVONLY)])])
def _(f, s, b, sb, ans, v, G_, wr):
    return E(f"Find the exact value of ${IN(0, b, f)}$.", f"${ans}$", w(*wr), rf"Integrate by parts with $u = x$. An antiderivative is ${G_}$. Its values at ${b}$ and $0$ give ${ans}$.",
             "Take $u = x$ and integrate the other factor.", [iz(s, 0, sb, v)])


@H.kind("multi-step", 2, [(1, ee, r"x^2\ln x", "x**2*log(x)", "E", rf"\frac{{2{ee}^3 + 1}}{{9}}", "(2*E**3+1)/9", r"\frac{x^3\ln x}{3} - \frac{x^3}{9}", r"u = \ln x", [(rf"\frac{{2{ee}^3 - 1}}{{9}}", "sign", "Subtracting the value at the lower limit changes its sign."), (rf"\frac{{2{ee}^3}}{{9}}", "lower-limit"), (rf"\frac{{{ee}^3}}{{3}}", "stops-early", UVONLY)]),
                          (0, "1", r"\arctan x", "atan(x)", "1", r"\frac{\pi}{4} - \frac{\ln 2}{2}", "pi/4-log(2)/2", r"x\arctan x - \frac{1}{2}\ln(1 + x^2)", r"u = \arctan x", [(r"\frac{\pi}{4} + \frac{\ln 2}{2}", "parts-sign"), (r"\frac{\pi}{4} - \ln 2", "chain", r"$\int \frac{x}{1 + x^2}\,dx = \frac{1}{2}\ln(1 + x^2) + C$. The factor $\frac{1}{2}$ is missing."), (r"\frac{1}{2}", "not-this", r"That is the derivative of $\arctan x$ at $x = 1$. The integral is asked for.")]),
                          (0, r"\frac{1}{2}", r"\arcsin x", "asin(x)", "Rational(1,2)", r"\frac{\pi}{12} + \frac{\sqrt{3}}{2} - 1", "pi/12+sqrt(3)/2-1", r"x\arcsin x + \sqrt{1 - x^2}", r"u = \arcsin x", [(r"\frac{\pi}{12} - \frac{\sqrt{3}}{2} + 1", "sign", r"$\int \frac{x}{\sqrt{1 - x^2}}\,dx = -\sqrt{1 - x^2} + C$. The minus sign was lost."), (r"\frac{\pi}{12} + \frac{\sqrt{3}}{2}", "lower-limit", r"At $x = 0$ the term $\sqrt{1 - x^2}$ is $1$, not $0$."), (r"\frac{\pi}{12}", "stops-early", UVONLY)])])
def _(a, b, f, s, sb, ans, v, G_, u, wr):
    return E(f"Find the exact value of ${IN(a, b, f)}$.", f"${ans}$", w(*wr), rf"Integrate by parts with ${u}$. An antiderivative is ${G_}$, and the integral is ${ans}$.",
             "Differentiate the logarithm or the inverse function. If there is no other factor, use $1$.", [iz(s, a, sb, v)])


def hc(a, b, f, g, v):
    """The cubic with these four values really gives v."""
    x, *c = sp.symbols("x c0:4")
    p = sum(k * x ** i for i, k in enumerate(c))
    s = sp.solve([p.subs(x, a) - f[0], p.subs(x, b) - f[1], p.diff(x).subs(x, a) - g[0], p.diff(x).subs(x, b) - g[1]], c)
    p = p.subs(s)
    return [f"Eq(integrate(x*diff({p},x,2),(x,{a},{b})),{v})", f"Eq(({p}).subs(x,{a}),{f[0]})", f"Eq(diff({p},x).subs(x,{b}),{g[1]})"]


@H.kind("figure", 2, [(1, 4, (3, 5), (2, 6)), (0, 3, (7, 1), (-2, 5)), (2, 5, (-1, 8), (3, -2))])
def _(a, b, f, g):
    first = b * g[1] - a * g[0]
    df = f[1] - f[0]
    v = first - df
    t = table(['$x$', f'${a}$', f'${b}$'], [['$f(x)$', *(f'${t}$' for t in f)], ["$f'(x)$", *(f'${t}$' for t in g)]])
    return E(f"The table gives values of a function $f$ and its derivative $f'$. The second derivative of $f$ is continuous. Find ${IN(a, b, 'xf' + chr(39) * 2 + '(x)')}$.{t}", f"${v}$",
             w((str(first + df), "parts-sign"), (str(first), "stops-early", UVONLY), (str(g[1] - g[0]), "not-this", "That is the integral of $f''(x)$. The factor $x$ was left out.")),
             rf"Take $u = x$ and $\frac{{dv}}{{dx}} = f''(x)$, so $v = f'(x)$. The first term $xf'(x)$ gives ${b} \cdot {pa(g[1])} - {a} \cdot {pa(g[0])} = {first}$. The second integral is $f({b}) - f({a}) = {df}$. The answer is ${first} - {pa(df)} = {v}$.",
             "Which factor becomes simpler when it is differentiated? What is an antiderivative of $f''(x)$?", hc(a, b, f, g, v))


@H.kind("multi-step", 2, [(rf"x^2{ee}^{{-x}}", "x**2*exp(-x)", "1", "1", rf"2 - \frac{{5}}{{{ee}}}", "2-5*exp(-1)", rf"-(x^2 + 2x + 2){ee}^{{-x}}", [(rf"2 - \frac{{1}}{{{ee}}}", "sign", rf"Integrating ${ee}^{{-x}}$ brings a minus sign each time, so all three terms have the same sign."), (rf"-\frac{{5}}{{{ee}}}", "lower-limit"), (rf"-\frac{{1}}{{{ee}}}", "stops-early", "That is only the first $uv$. Two more terms are needed.")]),
                          (r"x^2\cos x", "x**2*cos(x)", r"\frac{\pi}{2}", "pi/2", r"\frac{\pi^2}{4} - 2", "pi**2/4-2", r"x^2\sin x + 2x\cos x - 2\sin x", [(r"\frac{\pi^2}{4} + 2", "parts-sign"), (r"\frac{\pi^2}{4}", "stops-early", "That is only the first $uv$. Two more terms are needed."), (r"\frac{\pi^2}{4} - 1", "chain", "The factor $2$ from the derivative of $x^2$ was lost.")]),
                          (rf"x^2{ee}^{{2x}}", "x**2*exp(2*x)", "1", "1", rf"\frac{{{ee}^2 - 1}}{{4}}", "(E**2-1)/4", rf"\left(\frac{{x^2}}{{2}} - \frac{{x}}{{2}} + \frac{{1}}{{4}}\right){ee}^{{2x}}", [(rf"\frac{{{ee}^2}}{{4}}", "lower-limit"), (rf"\frac{{5{ee}^2 - 1}}{{4}}", "parts-sign"), (rf"{ee}^2 - 2", "chain", rf"Integrating ${ee}^{{2x}}$ gives a factor $\frac{{1}}{{2}}$ each time.")])])
def _(f, s, b, sb, ans, v, G_, wr):
    return E(f"Find the exact value of ${IN(0, b, f)}$.", f"${ans}$", w(*wr), rf"Integrate by parts twice, first with $u = x^2$ and then with the power of $x$ that is left. An antiderivative is ${G_}$. The integral is ${ans}$.",
             "After the first step a product is still left. Use parts again.", [iz(s, 0, sb, v)])


LAST = "The integral comes back after two steps with a factor. The last division is missing."


@H.kind("reverse", 3, [(rf"{ee}^{{2x}}\cos x", rf"{ee}^{{2x}}(a\cos x + b\sin x)", "exp(2*x)*cos(x)", "exp(2*x)*({a}*cos(x)+({b})*sin(x))", (Q(2, 5), Q(1, 5)), [((Q(2, 5), Q(-1, 5)), "sign"), ((Q(1, 5), Q(2, 5)), "swapped"), ((2, 1), "stops-early", LAST)]),
                       (rf"{ee}^x\sin 2x", rf"{ee}^x(a\sin 2x + b\cos 2x)", "exp(x)*sin(2*x)", "exp(x)*({a}*sin(2*x)+({b})*cos(2*x))", (Q(1, 5), Q(-2, 5)), [((Q(1, 5), Q(2, 5)), "sign"), ((Q(-2, 5), Q(1, 5)), "swapped"), ((1, -2), "stops-early", LAST)]),
                       (rf"{ee}^{{-x}}\cos x", rf"{ee}^{{-x}}(a\cos x + b\sin x)", "exp(-x)*cos(x)", "exp(-x)*({a}*cos(x)+({b})*sin(x))", (Q(-1, 2), Q(1, 2)), [((Q(1, 2), Q(1, 2)), "sign"), ((Q(1, 2), Q(-1, 2)), "swapped"), ((-1, 1), "stops-early", LAST)])])
def _(f, form, s, sF, ab, wr):
    a, b = ab
    T = sF.format(a=S(a), b=S(b))
    return E(rf"It is given that $\displaystyle\int {f}\,dx = {form} + C$, where $a$ and $b$ are constants. Find the pair $(a,\ b)$.", pp(a, b), [(pp(*t[0]), *t[1:]) for t in wr],
             rf"Use parts twice. The integral $I = \displaystyle\int {f}\,dx$ comes back on the right with a number in front, so solve for $I$. Or differentiate the given form and compare the coefficients. Both ways give $a = {rat(a)}$ and $b = {rat(b)}$.",
             "Integrate by parts twice, or differentiate the given answer and compare.", [nz(f"diff({T},x).subs(x,1)", f"({s}).subs(x,1)"), nz(f"diff({T},x).subs(x,2)", f"({s}).subs(x,2)")])


@H.kind("multi-step", 3, [(IN(0, 1, "x^n" + ee + "^x"), rf"{ee} - nI_{{n - 1}}", 3, "x**3*exp(x)", 0, "1", rf"6 - 2{ee}", "6-2*E", [rf"{ee} - 1", "1", rf"{ee} - 2"], [(rf"{ee} - 2", "stops-early", "That is $I_2$. One more step is needed."), (rf"4{ee} - 6", "sign", "The formula subtracts $nI_{n - 1}$. In the last step it was added."), (rf"-2{ee}", "lower-limit", rf"$I_0 = {ee} - 1$, not ${ee}$. The lower limit counts.")]),
                          (IN(1, ee, r"(\ln x)^n"), rf"{ee} - nI_{{n - 1}}", 4, "log(x)**4", 1, "E", rf"9{ee} - 24", "9*E-24", [rf"{ee} - 1", "1", rf"{ee} - 2", rf"6 - 2{ee}"], [(rf"6 - 2{ee}", "stops-early", "That is $I_3$. One more step is needed."), (rf"24 - 7{ee}", "sign", "The formula subtracts $nI_{n - 1}$. In the last step it was added."), (rf"9{ee}", "lower-limit", rf"$I_0 = {ee} - 1$, not ${ee}$. The lower limit counts.")]),
                          (IN(0, 1, "x^n" + ee + "^{-x}"), rf"nI_{{n - 1}} - \frac{{1}}{{{ee}}}", 3, "x**3*exp(-x)", 0, "1", rf"6 - \frac{{16}}{{{ee}}}", "6-16*exp(-1)", [rf"1 - \frac{{1}}{{{ee}}}", rf"1 - \frac{{2}}{{{ee}}}", rf"2 - \frac{{5}}{{{ee}}}"], [(rf"2 - \frac{{5}}{{{ee}}}", "stops-early", "That is $I_2$. One more step is needed."), (rf"6 - \frac{{14}}{{{ee}}}", "sign", rf"The number $\frac{{1}}{{{ee}}}$ is subtracted in the last step. It was added."), (rf"-\frac{{16}}{{{ee}}}", "lower-limit", rf"$I_0 = 1 - \frac{{1}}{{{ee}}}$. The lower limit counts.")])])
def _(d, rec, n, s, a, sb, ans, v, st, wr):
    return E(rf"Let $I_n = {d}$ for $n \ge 0$. Integration by parts gives $I_n = {rec}$ for $n \ge 1$. Find the exact value of $I_{n}$.", f"${ans}$", w(*wr),
             f"Find $I_0$ directly: $I_0 = {st[0]}$. Then use the formula step by step: " + ", ".join(f"$I_{i} = {t}$" for i, t in enumerate(st) if i) + f" and $I_{n} = {ans}$.", "Start with $I_0$, which you can integrate directly.", [iz(s, a, sb, v)])


# ---------------------------------------------------------------- I
I_ = Part("I", 2, "Areas and volumes of revolution", "Decide which axis is used. Then write the radius or the width in terms of the right variable.",
          "Find areas between a curve and the $y$-axis and volumes of solids turned about either axis.",
          r"About the $x$-axis: $V = \pi\int y^2\,dx$. About the $y$-axis: $V = \pi\int x^2\,dy$, with limits on the $y$-axis.")


@I_.kind("figure", 1, [("ln", r"y = \ln x", r"the lines $y = 0$ and $y = \ln 3$", "2", "2", "exp(x)", 0, "log(3)", rf"{ee}^y", r"\ln 3", [(r"3\ln 3 - 2", "not-this", "That is the area between the curve and the $x$-axis."), ("3", "lower-limit"), (r"\ln 3", "stops-early", "That is only the height of the region.")]),
                       ("sqrt", r"y = \sqrt{x}", "the lines $y = 1$ and $y = 3$", r"\frac{26}{3}", "Rational(26,3)", "x**2", 1, "3", "y^2", "3", [(r"\frac{52}{3}", "not-this", "That is the area between the curve and the $x$-axis."), ("9", "lower-limit"), ("26", "power-inside", r"An antiderivative of $y^2$ is $\frac{y^3}{3}$. The division by $3$ is missing.")]),
                       ("side", r"x = 4y - y^2", "", r"\frac{32}{3}", "Rational(32,3)", "4*x-x**2", 0, "4", "(4y - y^2)", "4", [(r"\frac{512}{15}", "power-inside", "The square belongs to a volume. For an area integrate $x$ itself."), (r"\frac{16}{3}", "lower-limit", "The curve meets the $y$-axis at $y = 0$ and $y = 4$. Only half of the region was used."), ("32", "stops-early", "The term $-y^2$ was left out.")])])
def _(key, c, lines, ans, v, s, a, sb, g, top, wr):
    if key == "ln":
        t = math.log(3)
        ys = [t * i / 40 for i in range(41)]
        fig = plane(x=(-1, 5), y=(-2, 3), paths=curve(lambda u: math.log(u) if u > 0 else None, (0.001, 5), (-2, 3), 300), lines=[(0, round(t, 5), None, True)], regions=[fl([(math.exp(y), y) for y in ys] + [(0, t), (0, 0)])])
    elif key == "sqrt":
        ys = [1 + 2 * i / 40 for i in range(41)]
        fig = plane(x=(-1, 10), y=(-1, 4), paths=curve(lambda u: math.sqrt(u) if u >= 0 else None, (0, 10), (-1, 4), 200), lines=[(0, 1, None, True), (0, 3, None, True)], regions=[fl([(y * y, y) for y in ys] + [(0, 3), (0, 1)])])
    else:
        ys = [-0.62 + 5.24 * i / 80 for i in range(81)]
        fig = plane(x=(-3, 5), y=(-1, 5), paths=[fl([(4 * y - y * y, y) for y in ys if 4 * y - y * y >= -3])], regions=[fl([(4 * y - y * y, y) for y in [4 * i / 60 for i in range(61)]])])
    st = f"The shaded region is bounded by the curve ${c}$" + (f", the $y$-axis and {lines}." if lines else " and the $y$-axis.")
    x_ = "" if key == "side" else f"Write $x$ in terms of $y$: $x = {g}$. "
    return E(st + " Find the exact area of the region.", f"${ans}$", w(*wr), f"{x_}The area is ${IN(a, top, g, 'y')} = {ans}$.", "Use horizontal strips. The width of a strip is $x$, so integrate $x$ with respect to $y$.", [iz(s, a, sb, v)], fig=fig)


@I_.kind("figure", 2, [(r"y = \sec x", "sec(x)", r"\frac{\pi}{3}", "pi/3", r"\sqrt{3}\pi", "sqrt(3)*pi", r"\sec^2 x", [(r"\pi\ln(2 + \sqrt{3})", "no-square"), (r"\sqrt{3}", "no-pi"), (r"3\pi", "not-this", r"An antiderivative of $\sec^2 x$ is $\tan x$, not $\tan^2 x$.")], (0, 2, 0, 4), 1.0472, 1.4),
                       (rf"y = {ee}^x", "exp(x)", r"\ln 3", "log(3)", r"4\pi", "4*pi", rf"{ee}^{{2x}}", [(r"2\pi", "no-square"), (r"8\pi", "chain", rf"An antiderivative of ${ee}^{{2x}}$ is $\frac{{1}}{{2}}{ee}^{{2x}}$. The factor $\frac{{1}}{{2}}$ is missing."), ("4", "no-pi")], (0, 2, 0, 5), math.log(3), 2),
                       (r"y = \frac{3}{\sqrt{x^2 + 9}}", "3/sqrt(x**2+9)", "3", "3", r"\frac{3\pi^2}{4}", "3*pi**2/4", r"\frac{9}{x^2 + 9}", [(r"\frac{9\pi^2}{4}", "a-factor"), (r"\frac{3\pi}{4}", "no-pi"), (r"\frac{\pi^2}{12}", "power-inside", "The $3$ in the numerator must be squared too, and it must stay in the integral.")], (0, 5, 0, 2), 3, 5)])
def _(c, s, b, sb, ans, v, sq, wr, win, hi, end):
    f = sp.lambdify(sp.Symbol("x"), sp.sympify(s), "math")
    xs = [hi * i / 60 for i in range(61)]
    return E(rf"The shaded region is bounded by the curve ${c}$, the two axes and the line $x = {b}$. It is rotated through $2\pi$ about the $x$-axis. Find the exact volume of the solid formed.", f"${ans}$", w(*wr),
             rf"$V = \pi{IN(0, b, 'y^2')} = \pi{IN(0, b, sq)} = {ans}$.", "Square the function first. The square is a standard form.", [f"Abs(N(pi*Integral(({s})**2,(x,0,{sb})))-N({v}))<1e-9"],
             fig=plane(x=win[:2], y=win[2:], data=True, xLabel="x", yLabel="y", xStep=0.5 if win[1] == 2 else 1, yStep=1 if win[3] > 2 else 0.5, paths=curve(f, (0, end), win[2:], 200) + [fl([(hi, 0), (hi, f(hi))])], regions=[fl([(0, 0)] + [(t, f(t)) for t in xs] + [(hi, 0)])]))


@I_.kind("figure", 2, [("sq", r"y = 4 - x^2$, the $x$-axis and the $y$-axis, where $x \ge 0$", "4-x", 0, "4", r"8\pi", "8*pi", "4 - y", [(r"\frac{256\pi}{15}", "not-this", "That is the volume when the region is rotated about the $x$-axis."), (r"6\pi", "x-limits", "The integral is with respect to $y$, so the limits must be values of $y$."), (r"\frac{16\pi}{3}", "no-square", r"Each slice is a disc of area $\pi x^2$. The radius was not squared.")]),
                       ("ln", r"y = \ln x$, the $x$-axis, the $y$-axis and the line $y = 1$", "exp(2*x)", 0, "1", rf"\frac{{\pi({ee}^2 - 1)}}{{2}}", "pi*(E**2-1)/2", rf"{ee}^{{2y}}", [(rf"\pi({ee} - 1)", "no-square", r"Each slice is a disc of area $\pi x^2$. The radius was not squared."), (rf"\pi({ee}^2 - 1)", "chain", rf"An antiderivative of ${ee}^{{2y}}$ is $\frac{{1}}{{2}}{ee}^{{2y}}$. The factor $\frac{{1}}{{2}}$ is missing."), (rf"\frac{{\pi{ee}^2}}{{2}}", "lower-limit")]),
                       ("inv", r"y = \frac{4}{x^2}$, the $y$-axis and the lines $y = 1$ and $y = 4$, where $x \ge 0$", "4/x", 1, "4", r"4\pi\ln 4", "4*pi*log(4)", r"\frac{4}{y}", [(r"4\pi", "no-square", r"Each slice is a disc of area $\pi x^2$. The radius was not squared."), (r"4\ln 4", "no-pi"), (r"\frac{15\pi}{4}", "power-inside", r"$-\frac{1}{y^2}$ is the derivative of $\frac{1}{y}$. An antiderivative is $\ln y$.")])])
def _(key, c, s, a, sb, ans, v, g, wr):
    b = float(sb)
    X_ = {"sq": lambda y: math.sqrt(max(0, 4 - y)), "ln": math.exp, "inv": lambda y: 2 / math.sqrt(y)}[key]
    f = {"sq": lambda x: 4 - x * x, "ln": lambda x: math.log(x), "inv": lambda x: 4 / x / x}[key]
    ls = {"sq": [], "ln": [(0, 1, None, True)], "inv": [(0, 1, None, True), (0, 4, None, True)]}[key]
    ys = [a + (b - a) * i / 80 for i in range(81)]
    return E(rf"The shaded region is bounded by the curve ${c}. It is rotated through $2\pi$ about the $y$-axis. Find the exact volume of the solid formed.", f"${ans}$", w(*wr),
             rf"On the curve $x^2 = {g}$. So $V = \pi{IN(a, sb, 'x^2', 'y')} = \pi{IN(a, sb, g if key != 'sq' else '(4 - y)', 'y')} = {ans}$.", "You need $x^2$ in terms of $y$, not $x$ itself.", [f"Abs(N(pi*Integral({s},(x,{a},{sb})))-N({v}))<1e-9"],
             fig=plane(x=(-1, 5), y=(-1, 5), paths=curve(f, (0 if key == "sq" else 0.01, 5), (-1, 5), 400), lines=ls, regions=[fl([(0, a)] + [(X_(y), y) for y in ys] + [(0, b)])]))


@I_.kind("figure", 3, [("y = 2x", "y = x^2", "2*x", "x**2", 0, 2, (-1, 3, -1, 5)), (r"y = \sqrt{x}", r"y = \frac{x}{2}", "sqrt(x)", "x/2", 0, 4, (-1, 5, -1, 3)), ("y = x + 4", "y = x^2 + 2", "x+4", "x**2+2", -1, 2, (-3, 3, -1, 7))])
def _(c1, c2, f, g, a, b, win):
    x = sp.Symbol("x", nonnegative=True) if a >= 0 else sp.Symbol("x", real=True)
    F1, G1 = (sp.sympify(t, locals={"x": x}) for t in (f, g))
    it = lambda e: Q(sp.integrate(sp.expand(e), (x, a, b)))
    v, sq, no, out = it(F1 ** 2 - G1 ** 2), it((F1 - G1) ** 2), it(F1 - G1), it(F1 ** 2)
    p = lambda t: r"\pi" if t == 1 else rf"{t.p}\pi" if t.q == 1 else rf"\frac{{{t.p}\pi}}{{{t.q}}}"
    l1, l2 = sp.lambdify(x, F1, "math"), sp.lambdify(x, G1, "math")
    xs = [a + (b - a) * i / 60 for i in range(61)]
    lo = 0 if "sqrt" in f else win[0]
    q1, q2 = {"2*x": ("(2x)^2", "(x^2)^2"), "sqrt(x)": (r"(\sqrt{x})^2", r"\left(\frac{x}{2}\right)^2"), "x+4": ("(x + 4)^2", "(x^2 + 2)^2")}[f]
    return E(rf"The shaded region is enclosed by ${c1}$ and ${c2}$. It is rotated through $2\pi$ about the $x$-axis. Find the exact volume of the solid formed.", f"${p(v)}$",
             w((p(sq), "square-difference"), (p(no), "no-square"), (p(out), "outer-only")),
             rf"The graphs meet at $x = {a}$ and $x = {b}$. The outer radius comes from ${c1}$. So $V = \pi{IN(a, b, rf'\left({q1} - {q2}\right)')} = {p(v)}$.",
             "Find the outer and the inner radius, square each one, and then subtract.", [f"Abs(N(pi*Integral(({f})**2-({g})**2,(x,{a},{b})))-N({S(v)}*pi))<1e-9", f"Eq((({f})-({g})).subs(x,{b}),0)"],
             fig=plane(x=win[:2], y=win[2:], paths=curve(l1, (lo, win[1]), win[2:], 240) + curve(l2, win[:2], win[2:], 240), regions=[fl([(t, l1(t)) for t in xs] + [(t, l2(t)) for t in reversed(xs)])]))


@I_.kind("figure", 3, [(4, 6, 72), (9, 4, 72), (6, 5, 75)])
def _(c, h, V):
    assert V == Q(c * h * h, 2)
    r = sp.latex(sp.sqrt(Q(V, c))).replace(" ", "")
    k = rat(Q(c, 2))
    return E(rf"A bowl is formed by rotating the curve $y = \frac{{x^2}}{{{c}}}$, shown here, through $2\pi$ about the $y$-axis. One unit on each axis is $1$ cm. The bowl stands upright and holds ${V}\pi$ $\text{{cm}}^3$ of water. Find the depth of the water, in cm.", f"${h}$",
             w((r, "power-inside", r"An antiderivative of $y$ is $\frac{y^2}{2}$. The division by $2$ is missing."), (str(h * h), "stops-early", "That is the square of the depth."), (nn(Q(V, c)), "not-this", "That is the depth in a cylinder. In the bowl the radius grows with the height.")),
             rf"On the curve $x^2 = {c}y$. For depth $h$ the volume is $\pi{IN(0, 'h', f'{c}y', 'y')} = {k}\pi h^2$. So ${k}\pi h^2 = {V}\pi$, $h^2 = {h * h}$ and $h = {h}$.",
             "Write the volume of water in terms of its depth $h$.", [f"Eq(integrate({c}*x,(x,0,{h})),{V})"],
             fig=plane(x=(-9, 9), y=(-3, 9), xStep=3, yStep=3, paths=curve(lambda x: x * x / c, (-9, 9), (-1, 9), 200)))


# ---------------------------------------------------------------- J
J = Part("J", 2, "Separable equations and Euler's method", "Put all $y$ on one side and all $x$ on the other, or move forward in small steps.",
         "Solve separable differential equations, use them as models and approximate solutions step by step.",
         r"If $\frac{dy}{dx} = f(x)g(y)$, then $\int \frac{1}{g(y)}\,dy = \int f(x)\,dx$. Euler's method: $y_{n + 1} = y_n + h\,f(x_n, y_n)$.")


@J.kind("direct", 1, [("2x(y + 1)", "2", rf"3{ee}^{{x^2}} - 1", "3*exp(x**2)-1", "2*x*(y+1)", "2", r"\ln|y + 1| = x^2 + C", r"C = \ln 3", [(rf"{ee}^{{x^2}} + 1", "c-late"), (rf"3{ee}^{{x^2}}", "stops-early", "That is $y + 1$, not $y$."), (rf"2{ee}^{{x^2}}", "not-this", "That solves the equation without the $+1$ in the bracket.")]),
                      (r"y^2\cos x", r"\frac{1}{2}", r"\frac{1}{2 - \sin x}", "1/(2-sin(x))", "y**2*cos(x)", "Rational(1,2)", r"-\frac{1}{y} = \sin x + C", "C = -2", [(r"\frac{1}{2 + \sin x}", "sign", r"$\int \frac{1}{y^2}\,dy = -\frac{1}{y} + C$. The minus sign was lost."), (rf"\frac{{1}}{{2}}{ee}^{{\sin x}}", "not-this", r"That solves $\frac{dy}{dx} = y\cos x$. The square was lost."), (r"\frac{1}{\sin x - 2}", "sign", "At $x = 0$ this is negative. Check the condition $y = \\frac{1}{2}$.")]),
                      (rf"{ee}^{{x - y}}", r"\ln 2", rf"\ln({ee}^x + 1)", "log(exp(x)+1)", "exp(x-y)", "log(2)", rf"{ee}^y = {ee}^x + C", "C = 1", [(r"x + \ln 2", "c-late"), (rf"{ee}^x + 1", "stops-early", rf"That is ${ee}^y$. Take the natural logarithm."), (rf"\ln({ee}^x + 2)", "not-this", rf"At $x = 0$, ${ee}^y = 2$ and ${ee}^x = 1$. The constant is their difference.")])])
def _(f, y0, ans, s, sf, sy0, line, C_, wr):
    return E(rf"Solve the differential equation ${DY} = {f}$, given that $y = {y0}$ when $x = 0$. Give your answer in the form $y = f(x)$.", f"$y = {ans}$", w(*[("y = " + t[0], *t[1:]) for t in wr]),
             rf"Separate the variables and integrate: ${line}$. At $x = 0$ this gives ${C_}$. Then $y = {ans}$.", "Separate the variables. Find the constant as soon as you have integrated.", [f"Eq(simplify(({s}).subs(x,0)-{sy0}),0)", nz(f"diff({s},x).subs(x,1)", f"({sf}).subs(y,{s}).subs(x,1)")])


@J.kind("figure", 2, [("x + y^2", "x+y**2", lambda x, y: x + y * y, 1, 1, Q(1, 10)), ("xy", "x*y", lambda x, y: x * y, 1, 2, Q(1, 2)), ("y - x^2", "y-x**2", lambda x, y: y - x * x, 0, 1, Q(1, 5))])
def _(f, s, F, x0, y0, h):
    d0 = Q(F(Q(x0), Q(y0)))
    y1 = y0 + h * d0
    x1 = x0 + h
    d1 = F(x1, y1)
    y2 = y1 + h * d1
    sub = lambda a, b: f"({s}).subs(x,{S(a)}).subs(y,{S(b)})"
    t = table(["$n$", "$x_n$", "$y_n$", f"${f}$"], [["$0$", f"${x0}$", f"${y0}$", f"${nn(d0)}$"], ["$1$", f"${nn(x1)}$", " ", " "]])
    return E(rf"The function $y$ satisfies ${DY} = {f}$, and $y = {y0}$ when $x = {x0}$. Euler's method with step length ${nn(h)}$ is used, and the table shows the start of the work. Find the approximate value of $y$ when $x = {nn(x0 + 2 * h)}$. Do not round.{t}", f"${nn(y2)}$",
             w((nn(y1), "stops-early", f"That is the value at $x = {nn(x1)}$. One more step is needed."), (nn(y0 + 2 * h * d0), "not-this", "The gradient must be worked out again at the new point."), (nn(y1 + h * F(Q(x0), y1)), "not-this", "In the second step the old value of $x$ was used."), (nn(y1 + d1), "chain", "In the second step the gradient was not multiplied by the step length.")),
             rf"$y_1 = {y0} + {nn(h)} \cdot {nn(d0)} = {nn(y1)}$. At $({nn(x1)},\ {nn(y1)})$ the gradient is ${nn(d1)}$, so $y_2 = {nn(y1)} + {nn(h)} \cdot {nn(d1)} = {nn(y2)}$.",
             "Find $y_1$ first. Then work out the gradient at the new point.", [f"Eq({y0}+{S(h)}*{sub(x0, y0)},{S(y1)})", f"Eq({S(y1)}+{S(h)}*{sub(x1, y1)},{S(y2)})"])


@J.kind("figure", 2, [((0, 2, 6), 3, 6, 5, 0.12), ((1, 4), 5, 4, 2, 0.5), ((0, 3, 5), 2, 0, 1, 0.2)])
def _(roots, p0, lim, pk, k):
    f = lambda x: -k * math.prod(x - r for r in roots)
    d = f(p0)
    rr = "*".join(f"(x-{r})" for r in roots)
    wr = [(str(r), "not-this", f"From this start $P$ never reaches ${r}$. Look at the sign of the rate and where it first becomes zero.") for r in roots if r != lim] + [(str(p0), "stops-early", r"At the start $\frac{dP}{dt}$ is not zero, so $P$ does not stay at this value."), (str(pk), "not-this", "Look for the places where the rate is zero.")]
    return E(rf"The number of fish in a lake after $t$ years is $P$ thousand. The graph shows $\frac{{dP}}{{dt}}$ on the vertical axis against $P$ on the horizontal axis. At $t = 0$, $P = {p0}$. Write down the value that $P$ approaches as $t$ increases.", f"${lim}$", w(*wr),
             rf"At $P = {p0}$ the rate $\frac{{dP}}{{dt}}$ is {'positive, so $P$ increases' if d > 0 else 'negative, so $P$ decreases'}. The rate keeps this sign until $P$ comes close to ${lim}$, where the rate is $0$. So $P$ approaches ${lim}$.",
             "Is $P$ increasing or decreasing at the start? Where does the change stop?", [f"Eq(({rr}).subs(x,{lim}),0)", f"(-({rr}).subs(x,{p0}))*({lim}-{p0}) > 0", f"(-({rr}).subs(x,Rational({p0}+3*{lim},4)))*({lim}-{p0}) > 0"],
             fig=plane(x=(-1, 7), y=(-4, 4), xLabel="P", yLabel="dP/dt", paths=curve(f, (0, 7), (-4, 4), 200)))


@J.kind("modelling", 2, [(100, 64, 10), (81, 36, 6), (144, 100, 5)])
def _(h0, h1, t1):
    a, b = math.isqrt(h0), math.isqrt(h1)
    T = Q(a * t1, a - b)
    return E(rf"Water flows out through a hole in the bottom of a tank. The depth $h$ cm after $t$ minutes satisfies $\frac{{dh}}{{dt}} = -k\sqrt{{h}}$, where $k$ is a positive constant. The depth is ${h0}$ cm at $t = 0$ and ${h1}$ cm at $t = {t1}$. Find the time in minutes at which the tank is empty.", f"${rat(T)}$",
             w((rat(Q(h0 * t1, h0 - h1)), "not-this", "The depth does not fall at a constant rate. It is $\\sqrt{h}$ that falls steadily."), (rat(T - t1), "stops-early", f"That is the extra time after $t = {t1}$."), (rat(T / 2), "stops-early", r"At this time $\sqrt{h}$ has only halved. The tank is not empty yet.")),
             rf"Separate: $\int h^{{-\frac{{1}}{{2}}}}\,dh = -\int k\,dt$, so $2\sqrt{{h}} = {2 * a} - kt$. At $t = {t1}$: ${2 * b} = {2 * a} - {t1}k$, so $k = {rat(Q(2 * (a - b), t1))}$. The tank is empty when $kt = {2 * a}$, at $t = {rat(T)}$.",
             "Separate the variables. Which function of $h$ falls at a constant rate?", [f"Eq(sqrt({h0})-(sqrt({h0})-sqrt({h1}))*{S(T)}/{t1},0)"])


@J.kind("modelling", 3, [("rabbits on an island", 800, 100, "0.2", 5), ("bees in a colony", 600, 50, "0.5", 2), ("deer in a forest", 1000, 250, "0.1", 10)])
def _(what, L, p, k, m):
    A_ = Q(L - p, p)
    assert A_.q == 1
    return E(rf"The number $P$ of {what} after $t$ years satisfies $\frac{{dP}}{{dt}} = {k}P\left(1 - \frac{{P}}{{{L}}}\right)$, and $P = {p}$ when $t = 0$. The solution has the form $P = \frac{{{L}}}{{1 + A{ee}^{{-{k}t}}}}$. Find the exact time in years at which $P$ is increasing fastest. Give your answer in the form $a\ln b$.", rf"${m}\ln {A_}$",
             w((rf"{m}\ln {L // p}", "not-this", rf"At $t = 0$, $1 + A = {L // p}$, so $A$ is one less."), (rf"{m}\ln {L // 2 // p}", "not-this", "That is the time for growth without a limit. Use the given form of $P$."), (rf"\frac{{1}}{{{m}}}\ln {A_}", "upside-down", f"Divide by ${k}$ at the end. It was multiplied.")),
             rf"The expression ${k}P\left(1 - \frac{{P}}{{{L}}}\right)$ is quadratic in $P$ and greatest at $P = {L // 2}$. From $P = {p}$ at $t = 0$, $A = {A_}$. Then $1 + {A_}{ee}^{{-{k}t}} = 2$, so ${ee}^{{{k}t}} = {A_}$ and $t = {m}\ln {A_}$.",
             r"For which value of $P$ is $\frac{dP}{dt}$ greatest?", [f"Eq(Rational({L},1+{A_}),{p})", nz(f"{L}/(1+{A_}*exp(-Rational('{k}')*{m}*log({A_})))", f"{L}/2"), f"Eq(solve(diff(x*(1-x/{L}),x),x)[0],{L // 2})"])


@J.kind("multi-step", 3, [(1, 4, Q(3, 100)), (3, 1, Q(1, 20)), (2, 5, Q(7, 100))])
def _(k, c, e):
    bd = Q(k) / e
    n = int(bd) + 1
    return E(rf"The function $y$ satisfies ${DY} = {2 * k}x$, and $y = {c}$ when $x = 0$. Euler's method with $n$ equal steps from $x = 0$ to $x = 1$ gives $y(1) \approx {c + k} - \frac{{{k}}}{{n}}$. Find the least number of steps for which this differs from the exact value of $y(1)$ by less than ${nn(e)}$.", f"${n}$",
             w((str(n - 1), "sign", "With this number of steps the error is not yet less than the given value."), (str(int(2 * bd) + 1), "not-this", rf"The error is $\frac{{{k}}}{{n}}$, not $\frac{{{2 * k}}}{{n}}$. Subtract the approximation from the exact value."), (str(n + 1), "sign", "One step fewer is already enough.")),
             rf"The exact solution is $y = {'' if k == 1 else k}x^2 + {c}$, so $y(1) = {c + k}$. The error is $\frac{{{k}}}{{n}}$. It is less than ${nn(e)}$ when $n > {rat(bd)}$. The least $n$ is ${n}$.",
             "Solve the differential equation exactly first. Then compare the two values of $y(1)$.", [f"Rational({k},{n}) < {S(e)}", f"Rational({k},{n - 1}) >= {S(e)}", f"Eq({c}+integrate({2 * k}*x,(x,0,1)),{c + k})", f"Eq({c}+summation({2 * k}*x/{n}**2,(x,0,{n - 1})),{c + k}-Rational({k},{n}))"])


# ---------------------------------------------------------------- K
K = Part("K", 3, "Homogeneous and linear differential equations", "Look at the form first. Then use $y = vx$ or an integrating factor.",
         "Solve first-order equations with the substitution $y = vx$ or with an integrating factor.",
         r"$y = vx$ gives $\frac{dy}{dx} = v + x\frac{dv}{dx}$. For $\frac{dy}{dx} + P(x)y = Q(x)$ multiply by $\mathrm{e}^{\int P(x)\,dx}$.")
INTP = r"That is $\int P(x)\,dx$. It still has to go into the exponent."


@K.kind("stripped-drill", 1, [(rf"x{DY} + 3y = \sin x", "x > 0", "x^3", "x**3", "3/x", r"\frac{3}{x}", r"3\ln x", [(rf"{ee}^{{3x}}", "not-this", rf"The coefficient of ${DY}$ must be $1$. Divide by $x$ first."), (r"3\ln x", "stops-early", INTP), ("x", "power-inside", rf"${ee}^{{3\ln x}}$ is a power of $x$, but not the first power.")]),
                              (rf"{DY} + y\tan x = \cos^2 x", r"0 \le x < \frac{\pi}{2}", r"\sec x", "sec(x)", "tan(x)", r"\tan x", r"\ln(\sec x)", [(r"\cos x", "sign", r"$\int \tan x\,dx = -\ln(\cos x) + C$ here. The minus sign was lost."), (rf"{ee}^{{\tan x}}", "not-this", r"The exponent is the integral of $\tan x$, not $\tan x$ itself."), (r"\ln(\sec x)", "stops-early", INTP)]),
                              (rf"(x^2 + 1){DY} + 4xy = x", "x \\in \\mathbb{R}", "(x^2 + 1)^2", "(x**2+1)**2", "4*x/(x**2+1)", r"\frac{4x}{x^2 + 1}", r"2\ln(x^2 + 1)", [("x^2 + 1", "power-inside", rf"${ee}^{{2\ln(x^2 + 1)}}$ is the square of $x^2 + 1$."), (rf"{ee}^{{2x^2}}", "not-this", rf"The coefficient of ${DY}$ must be $1$. Divide by $x^2 + 1$ first."), (r"2\ln(x^2 + 1)", "stops-early", INTP)])])
def _(eq, dom, ans, s, sP, P_, lg, wr):
    return E(f"Find an integrating factor for the differential equation ${eq}$, where ${dom}$. Give it in simplest form, without an extra constant. Do not solve the equation.", f"${ans}$", w(*wr),
             rf"Write the equation as ${DY} + P(x)y = Q(x)$ with $P(x) = {P_}$. An antiderivative of $P(x)$ is ${lg}$, and the integrating factor is ${ee}^{{{lg}}} = {ans}$.",
             rf"First make the coefficient of ${DY}$ equal to $1$.", [nz(f"(diff({s},x)/({s})).subs(x,Rational(1,3))", f"({sP}).subs(x,Rational(1,3))"), nz(f"(diff({s},x)/({s})).subs(x,Rational(6,5))", f"({sP}).subs(x,Rational(6,5))")])


@K.kind("stripped-drill", 2, [(r"\frac{x^2 + 3y^2}{2xy}", "(1+3*x**2)/(2*x)", r"\frac{1 + v^2}{2v}", "(1+x**2)/(2*x)", r"\frac{1 + 3v^2}{2v}", r"\frac{1 + 5v^2}{2v}", r"\frac{3 - v^2}{2v}"), (r"\frac{3y - x}{x + y}", "(3*x-1)/(1+x)", r"\frac{2v - 1 - v^2}{1 + v}", "(2*x-1-x**2)/(1+x)", r"\frac{3v - 1}{1 + v}", r"\frac{v^2 + 4v - 1}{1 + v}", r"\frac{3 - 2v - v^2}{1 + v}"), (r"\frac{4x^2 + y^2}{x^2}", "4+x**2", "v^2 - v + 4", "x**2-x+4", "v^2 + 4", "v^2 + v + 4", r"\frac{1}{v^2} + 4 - v")])
def _(f, F, ans, v, no, add, inv):
    form = " as a single fraction" if "frac" in ans else " as a polynomial"
    return E(rf"The substitution $y = vx$ changes the differential equation ${DY} = {f}$ into $x\frac{{dv}}{{dx}} = g(v)$. Find $g(v)${form}.", f"${ans}$",
             w((no, "product", r"$y = vx$ is a product, so $\frac{dy}{dx} = v + x\frac{dv}{dx}$. The $v$ must be subtracted."), (add, "sign", "Moving $v$ to the other side changes its sign."), (inv, "not-this", r"$v$ is $\frac{y}{x}$, not $\frac{x}{y}$.")),
             rf"$\frac{{dy}}{{dx}} = v + x\frac{{dv}}{{dx}}$, and the right side becomes ${no}$. So $x\frac{{dv}}{{dx}} = {no} - v = {ans}$.",
             r"$y = vx$ is a product of two functions of $x$. What is $\frac{dy}{dx}$?", [f"Eq(simplify({F}-x-({v})),0)"])


@K.kind("multi-step", 2, [(rf"{DY} + 3y = {ee}^{{-x}}", 0, "1", rf"\frac{{1}}{{2}}{ee}^{{-x}} + \frac{{1}}{{2}}{ee}^{{-3x}}", "exp(-x)/2+exp(-3*x)/2", "diff(Y,x)+3*Y-exp(-x)", rf"{ee}^{{3x}}", rf"{ee}^{{3x}}y = \frac{{1}}{{2}}{ee}^{{2x}} + C", r"C = \frac{1}{2}", "", [(rf"\frac{{1}}{{2}}{ee}^{{-x}} + \frac{{1}}{{2}}", "c-late", "The constant must be divided by the integrating factor too."), (rf"\frac{{1}}{{2}}{ee}^{{-x}} + {ee}^{{-3x}}", "not-this", r"At $x = 0$ the first term is $\frac{1}{2}$, so $C$ is not $1$."), (rf"{ee}^{{-3x}}", "stops-early", "That solves the equation with $0$ on the right side.")]),
                          (rf"x{DY} + y = \cos x", r"\pi", "0", r"\frac{\sin x}{x}", "sin(x)/x", "x*diff(Y,x)+Y-cos(x)", "x", r"xy = \sin x + C", "C = 0", " for $x > 0$", [(r"\sin x", "stops-early", "That is $xy$, not $y$."), (r"-\frac{\sin x}{x}", "sign", r"$\int \cos x\,dx = \sin x + C$, without a minus sign."), (r"\frac{\cos x}{x}", "stops-early", "The right side was not integrated.")]),
                          (rf"{DY} - \frac{{y}}{{x}} = x^2", 1, "1", r"\frac{x^3 + x}{2}", "(x**3+x)/2", "diff(Y,x)-Y/x-x**2", r"\frac{1}{x}", r"\frac{y}{x} = \frac{x^2}{2} + C", r"C = \frac{1}{2}", " for $x > 0$", [(r"\frac{x^3 + 1}{2}", "c-late", "The constant must be multiplied by $x$ too."), (r"\frac{x^3}{4} + \frac{3}{4x}", "sign", r"$P(x) = -\frac{1}{x}$, so the integrating factor is $\frac{1}{x}$, not $x$."), (r"\frac{x^3}{2} + x", "not-this", r"At $x = 1$ the first term is $\frac{1}{2}$, so $C$ is not $1$.")])])
def _(eq, x0, y0, ans, s, sE, mu, line, C_, dom, wr):
    sx = "pi" if x0 == r"\pi" else x0
    return E(f"Solve the differential equation ${eq}${dom}, given that $y = {y0}$ when $x = {x0}$. Give your answer in the form $y = f(x)$.", f"$y = {ans}$", w(*[("y = " + t[0], *t[1:]) for t in wr]),
             f"The integrating factor is ${mu}$. Multiply and integrate: ${line}$. The condition gives ${C_}$, so $y = {ans}$.", "Write the equation with the coefficient of $\\frac{dy}{dx}$ equal to $1$ and find the integrating factor.",
             [f"Eq(simplify({sE.replace('Y', '(' + s + ')')}),0)", f"Eq(({s}).subs(x,{sx}),{y0})"])


@K.kind("multi-step", 3, [(r"\frac{x + 2y}{x}", "2", "2", "3x^2 - x", "3*x**2-x", "(x+2*y)/x", r"x\frac{dv}{dx} = 1 + v", r"1 + v = 3x", r"x \ge 1", [(r"\frac{5x^3 - x}{2}", "product", r"$\frac{dy}{dx} = v + x\frac{dv}{dx}$. The $v$ was left out."), ("3x - 1", "stops-early", "That is $v$. Multiply by $x$ to get $y$."), ("x^2 + x", "c-late", r"From $\ln(1 + v) = \ln x + C$ follows $1 + v = Ax$, so the constant multiplies $x$.")]),
                          (r"\frac{y}{x} + \frac{y^2}{x^2}", r"\frac{1}{2}", "Rational(1,2)", r"\frac{x}{2 - \ln x}", "x/(2-log(x))", "y/x+y**2/x**2", r"x\frac{dv}{dx} = v^2", r"-\frac{1}{v} = \ln x - 2", r"1 \le x < 7", [(r"\frac{x}{2 + \ln x}", "sign", r"$\int \frac{1}{v^2}\,dv = -\frac{1}{v} + C$. The minus sign was lost."), (r"\frac{1}{2 - \ln x}", "stops-early", "That is $v$. Multiply by $x$ to get $y$."), (r"\frac{x^2}{3 - x}", "product", r"$\frac{dy}{dx} = v + x\frac{dv}{dx}$. The $v$ was left out.")]),
                          (rf"\frac{{y}}{{x}} + {ee}^{{-\frac{{y}}{{x}}}}", "0", "0", r"x\ln(1 + \ln x)", "x*log(1+log(x))", "y/x+exp(-y/x)", rf"x\frac{{dv}}{{dx}} = {ee}^{{-v}}", rf"{ee}^v = \ln x + 1", r"x \ge 1", [(r"\ln(1 + \ln x)", "stops-early", "That is $v$. Multiply by $x$ to get $y$."), (r"x(1 + \ln x)", "not-this", rf"$1 + \ln x$ is ${ee}^v$, not $v$. Take the natural logarithm."), (r"-x\ln(1 - \ln x)", "upside-down", rf"Dividing by ${ee}^{{-v}}$ gives ${ee}^v$, not ${ee}^{{-v}}$.")])])
def _(f, y0, sy, ans, s, sf, e1, e2, dom, wr):
    return E(rf"Use the substitution $y = vx$ to solve ${DY} = {f}$ for ${dom}$, given that $y = {y0}$ when $x = 1$. Give your answer in the form $y = f(x)$.", f"$y = {ans}$", w(*[("y = " + t[0], *t[1:]) for t in wr]),
             rf"With $y = vx$ the equation becomes ${e1}$. Separate, integrate and use $v = {y0}$ at $x = 1$: ${e2}$. Then $y = vx = {ans}$.", "Find the equation for $v$ first. It is separable.",
             [f"Eq(simplify(({s}).subs(x,1)-{sy}),0)", nz(f"diff({s},x).subs(x,2)", f"({sf}).subs(y,{s}).subs(x,2)")])


@K.kind("modelling", 3, [("salt", 200, 10, 3, 0, 15), ("sugar", 100, 4, 5, 50, 20), ("salt", 300, 15, 0, 90, 12)])
def _(what, V, r, c, s0, T):
    lim, d = c * V, s0 - c * V
    k = Q(r, V)
    ex = d * math.exp(-r * T / V)
    val = lim + ex
    inn = f"Water with ${c}$ g of {what} per litre flows in" if c else "Pure water flows in"
    st = f"contains ${s0}$ g of {what} dissolved in water" if s0 else "contains pure water"
    if c == 0:
        eq = rf"\frac{{dS}}{{dt}} = -{nn(k)}S"
        rates = f"Nothing is added. Out: ${nn(k)}S$ g per minute."
        wr = [(r3(s0 - val), "stops-early", "That is the amount that has left the tank."), (nn(s0 - k * s0 * T), "not-this", "The rate at the start was used for the whole time, but the rate changes."), (str(s0), "not-this", "The mixture that flows out carries some of it away.")]
        sol = rf"S = {s0}{ee}^{{-{nn(k)}t}}"
    else:
        eq = rf"\frac{{dS}}{{dt}} + {nn(k)}S = {r * c}"
        rates = f"In: ${r * c}$ g per minute. Out: ${nn(k)}S$ g per minute."
        wr = [(str(s0 + r * c * T), "not-this", "The mixture that flows out also carries some away. That was left out."), (r3(-ex), "stops-early", f"That is how much the amount is still below ${lim}$ g."), (str(lim), "stops-early", "That is the amount after a very long time.")]
        sol = rf"S = {lim} - {-d}{ee}^{{-{nn(k)}t}}"
    return E(f"A tank of ${V}$ litres is full and {st}. {inn} at ${r}$ litres per minute. The mixture is stirred well and flows out at the same rate. Find the mass of {what} in the tank after ${T}$ minutes, in grams, correct to $3$ significant figures.", f"${r3(val)}$", w(*wr),
             rf"Let $S$ be the mass in grams. {rates} So ${eq}$. With $S = {s0}$ at $t = 0$ this gives ${sol}$. At $t = {T}$, $S \approx {r3(val)}$.",
             "Rate of change equals rate in minus rate out. The amount in one litre of the mixture is $S$ divided by the volume, where $S$ is the amount in the tank.", [f"Abs(N({lim}+({d})*exp(-{S(k)}*{T}))-{r3(val)})<{0.05 if val < 100 else 0.5}", f"Eq(simplify(diff({lim}+({d})*exp(-{S(k)}*x),x)-({r * c}-{S(k)}*({lim}+({d})*exp(-{S(k)}*x)))),0)"])


# ---------------------------------------------------------------- L
L_ = Part("L", 3, "Maclaurin series", "Start from a series you know. Substitute, multiply, differentiate or integrate it.",
          "Build Maclaurin series and use them for derivatives at zero, limits, integrals and differential equations.",
          r"The coefficient of $x^n$ is $\frac{f^{(n)}(0)}{n!}$. Put brackets round what you substitute before you take powers.")


@L_.kind("direct", 1, [(rf"{ee}^{{-x^2}}", "exp(-x**2)", 4, r"1 - x^2 + \frac{x^4}{2}", "1-x**2+x**4/2", rf"{ee}^u = 1 + u + \frac{{u^2}}{{2!}} + \ldots", "u = -x^2", [(r"1 + x^2 + \frac{x^4}{2}", "sign"), ("1 - x^2 + x^4", "factorial", "The third term is divided by $2!$."), (r"1 - x^2 - \frac{x^4}{2}", "power-inside", r"$(-x^2)^2 = x^4$, with a plus sign.")]),
                       (r"\sqrt{1 + 4x}", "sqrt(1+4*x)", 3, r"1 + 2x - 2x^2 + 4x^3", "1+2*x-2*x**2+4*x**3", r"(1 + u)^{\frac{1}{2}} = 1 + \frac{u}{2} - \frac{u^2}{8} + \frac{u^3}{16} - \ldots", "u = 4x", [(r"1 + 2x - \frac{x^2}{2} + \frac{x^3}{4}", "power-inside"), (r"1 + 2x - 4x^2 + 24x^3", "factorial", "The terms are divided by $2!$ and $3!$."), (r"1 + 2x + 2x^2 + 4x^3", "sign", r"$\frac{1}{2} - 1$ is negative, so the third term is negative.")]),
                       (r"\ln(1 - 3x)", "log(1-3*x)", 3, r"-3x - \frac{9x^2}{2} - 9x^3", "-3*x-9*x**2/2-9*x**3", r"\ln(1 + u) = u - \frac{u^2}{2} + \frac{u^3}{3} - \ldots", "u = -3x", [(r"-3x + \frac{9x^2}{2} - 9x^3", "sign", r"$-\frac{(-3x)^2}{2}$ is negative."), (r"-3x - 9x^2 - 27x^3", "factorial", "The terms are divided by $2$ and by $3$."), (r"-3x - \frac{3x^2}{2} - x^3", "power-inside")])])
def _(f, s, n, ans, v, base, u, wr):
    return E(f"Find the Maclaurin series of ${f}$ up to and including the term in $x^{n}$.", f"${ans}$", w(*wr),
             rf"Use ${base}$ with ${u}$. This gives ${ans} + \ldots$", "Which standard series has this form? What is put in place of $x$?", [f"Eq(expand(series({s},x,0,{n + 1}).removeO()-({v})),0)"])


PAIR = "More than one pair of terms gives $x^3$. One pair is missing."


@L_.kind("multi-step", 2, [(rf"{ee}^x\cos 2x", "exp(x)*cos(2*x)", Q(-11, 6), r"\left(1 + x + \frac{x^2}{2} + \frac{x^3}{6}\right)\left(1 - 2x^2\right)", r"\frac{1}{6} + 1 \cdot (-2)", [(Q(-5, 6), "power-inside", r"$\cos 2x = 1 - \frac{(2x)^2}{2} + \ldots$. The $2$ must be squared."), (Q(13, 6), "sign"), (Q(1, 6), "product", PAIR)]),
                           (rf"{ee}^{{2x}}\ln(1 + x)", "exp(2*x)*log(1+x)", Q(4, 3), r"\left(1 + 2x + 2x^2\right)\left(x - \frac{x^2}{2} + \frac{x^3}{3}\right)", r"\frac{1}{3} + 2 \cdot \left(-\frac{1}{2}\right) + 2 \cdot 1", [(Q(10, 3), "sign"), (Q(7, 6), "factorial", r"In the series of $\ln(1 + x)$ the third term is divided by $3$, not by $3!$."), (Q(1, 3), "product", "Three pairs of terms give $x^3$. Not all of them were used, or $2x$ was not squared.")]),
                           (r"\frac{\sin x}{1 - 2x}", "sin(x)/(1-2*x)", Q(23, 6), r"\left(x - \frac{x^3}{6}\right)\left(1 + 2x + 4x^2\right)", r"1 \cdot 4 - \frac{1}{6}", [(Q(25, 6), "sign"), (Q(11, 6), "power-inside", r"The third term of $\frac{1}{1 - 2x}$ is $(2x)^2 = 4x^2$."), (Q(4), "product", PAIR)])])
def _(f, s, v, prod, summ, wr):
    return E(f"Find the coefficient of $x^3$ in the Maclaurin series of ${f}$.", f"${rat(v)}$", w(*[(rat(t[0]), *t[1:]) for t in wr]),
             f"Multiply the two series: ${prod}$. The terms in $x^3$ give ${summ} = {rat(v)}$.", "Find every pair of terms, one from each series, whose product is a term in $x^3$.", [f"Eq(series({s},x,0,4).removeO().coeff(x,3),{S(v)})"])


@L_.kind("reverse", 2, [(r"x^2\sin x", "x**2*sin(x)", Q(-1, 6), r"x^2\left(x - \frac{x^3}{6} + \ldots\right)", -20, "20", "sign"), (r"\arctan x", "atan(x)", Q(1, 5), r"\displaystyle\int_0^x (1 - t^2 + t^4 - \ldots)\,dt", 24, "-24", "sign"), (rf"x{ee}^{{x^2}}", "x*exp(x**2)", Q(1, 2), r"x\left(1 + x^2 + \frac{x^4}{2} + \ldots\right)", 60, "120", "factorial")])
def _(f, s, c, ser, v, bad, tag):
    m = "In the exponential series the term in $x^4$ is divided by $2!$." if tag == "factorial" else "Check the sign of the term in $x^5$."
    return E(f"Let $f(x) = {f}$. Use a Maclaurin series to find $f^{{(5)}}(0)$.", f"${v}$",
             w((rat(c), "factorial", "That is the coefficient of $x^5$. The derivative is this number times $5!$."), (bad, tag, m), (rat(c / 120), "upside-down", "Multiply the coefficient by $5!$. It was divided.")),
             rf"$f(x) = {ser}$, so the coefficient of $x^5$ is ${rat(c)}$. It equals $\frac{{f^{{(5)}}(0)}}{{5!}}$, so $f^{{(5)}}(0) = 120 \cdot {rat(c) if c > 0 else rf'\left({rat(c)}\right)'} = {v}$.",
             "How is the coefficient of $x^5$ connected with the fifth derivative?", [f"Eq(simplify(diff({s},x,5).subs(x,0)),{v})"])


@L_.kind("multi-step", 2, [(rf"\frac{{{ee}^{{x^2}} - \cos x}}{{x^2}}", "(exp(x**2)-cos(x))/x**2", Q(3, 2), r"(1 + x^2 + \ldots) - \left(1 - \frac{x^2}{2} + \ldots\right)", [(Q(1, 2), "sign"), (Q(1), "stops-early", r"The term in $x^2$ of $\cos x$ was left out.")]), (r"\frac{\arctan x - \sin x}{x^3}", "(atan(x)-sin(x))/x**3", Q(-1, 6), r"\left(x - \frac{x^3}{3} + \ldots\right) - \left(x - \frac{x^3}{6} + \ldots\right)", [(Q(-1, 2), "sign"), (Q(1, 6), "sign", "The two terms were subtracted in the wrong order.")]), (r"\frac{\sqrt{1 + 2x} - 1 - x}{x^2}", "(sqrt(1+2*x)-1-x)/x**2", Q(-1, 2), r"\left(1 + x - \frac{x^2}{2} + \ldots\right) - 1 - x", [(Q(1, 2), "sign"), (Q(-1, 4), "power-inside")])])
def _(f, s, v, ser, wr):
    return E(f"Use Maclaurin series to find ${LM(0, f)}$.", f"${rat(v)}$", w(*[(rat(t[0]), *t[1:]) for t in wr], ("0", "form")),
             f"The numerator is ${ser}$. Its first term that does not cancel, divided by the denominator, gives ${rat(v)}$. All later terms go to $0$.", "Write each function as a series up to the power in the denominator.", [lz(s, 0, S(v))])


@L_.kind("reverse", 2, [(2, -2), (6, 27), (3, -9)])
def _(c1, c2):
    good = lambda c: (Q(c1) / c, c)
    p = Q(c1 * c1, c1 * c1 - 2 * c2)
    p1 = Q(c1 * c1, c1 * c1 - c2)
    p2 = 1 + Q(2 * c2, c1)
    return E(rf"The Maclaurin series of $(1 + ax)^p$ begins $1 + {c1}x {'-' if c2 < 0 else '+'} {abs(c2)}x^2$, where $a$ and $p$ are constants. Find the pair $(a,\ p)$.", pp(*good(p)),
             [(pp(*good(p1)), "factorial", r"The third term is $\frac{p(p - 1)}{2!}(ax)^2$. The $2!$ is missing."), (pp(*good(p2)), "power-inside", "In the third term $a$ must be squared."), (pp(p, Q(c1) / p), "swapped")],
             rf"The series gives $ap = {c1}$ and $\frac{{p(p - 1)}}{{2}}a^2 = {c2}$. Divide the second equation by the square of the first: $\frac{{p - 1}}{{2p}} = {rat(Q(c2, c1 * c1))}$, so $p = {rat(p)}$ and $a = {rat(Q(c1) / p)}$.",
             "Write two equations, one for each coefficient. Then remove $a$.", [f"Eq({S(p)}*{S(Q(c1) / p)},{c1})", f"Eq({S(p)}*({S(p)}-1)/2*({S(Q(c1) / p)})**2,{c2})"])


@L_.kind("multi-step", 2, [(r"\cos(x^2)", r"\cos x", [Q(1), Q(-1, 10), Q(1, 216)], r"1 - \frac{x^4}{2} + \frac{x^8}{24}", "1-x**4/2+x**8/24", Q(1) - Q(1, 6) + Q(1, 120)), (r"\sin(x^2)", r"\sin x", [Q(1, 3), Q(-1, 42), Q(1, 1320)], r"x^2 - \frac{x^6}{6} + \frac{x^{10}}{120}", "x**2-x**6/6+x**10/120", Q(1, 2) - Q(1, 24) + Q(1, 720)), (rf"{ee}^{{-x^2}}", rf"{ee}^{{-x}}", [Q(1), Q(-1, 3), Q(1, 10)], r"1 - x^2 + \frac{x^4}{2}", "1-x**2+x**4/2", Q(1) - Q(1, 2) + Q(1, 6))])
def _(f, g, ts, ser, s, plain):
    v, allp = sum(ts), sum(abs(t) for t in ts)
    one = Q(sp.sympify(s).subs(sp.Symbol("x"), 1))
    return E(rf"Use the first three non-zero terms of a Maclaurin series to find an approximate value of ${IN(0, 1, f)}$. Give your answer correct to $3$ significant figures.", f"${r3(v)}$",
             w((r3(one), "stops-early", "That is the value of the series at $x = 1$. The terms still have to be integrated."), (r3(plain), "power-inside", f"That is the result for ${g}$. The inner expression contains $x^2$, not $x$."), (r3(allp), "sign", "The signs of the terms alternate.")),
             rf"${f} \approx {ser}$. Integrate term by term from $0$ to $1$: ${rat(ts[0])} - {rat(-ts[1])} + {rat(ts[2])} \approx {r3(v)}$.", "There is no antiderivative in standard functions. Integrate the series term by term.",
             [f"Abs(N(integrate({s},(x,0,1)))-{r3(v)})<0.0005"])


@L_.kind("multi-step", 3, [("x^2 + y^2", "1", (1, 2, 8), (r"2x + 2y\frac{dy}{dx}", r"2 + 2\left(\frac{dy}{dx}\right)^2 + 2y\frac{d^2y}{dx^2}"), Q(1), "1+x+x**2+4*x**3/3", "x**2+y**2"), (rf"{ee}^x + y^2", "0", (1, 1, 3), (rf"{ee}^x + 2y\frac{{dy}}{{dx}}", rf"{ee}^x + 2\left(\frac{{dy}}{{dx}}\right)^2 + 2y\frac{{d^2y}}{{dx^2}}"), Q(1, 6), "x+x**2/2+x**3/2", "exp(x)+y**2"), (r"\cos x + xy", "1", (1, 1, 1), (r"-\sin x + y + x\frac{dy}{dx}", r"-\cos x + 2\frac{dy}{dx} + x\frac{d^2y}{dx^2}"), Q(0), "1+x+x**2/2+x**3/6", "cos(x)+x*y")])
def _(f, y0, ds, lines, bad, s, sf):
    v = Q(ds[2], 6)
    return E(rf"The function $y$ satisfies ${DY} = {f}$, and $y = {y0}$ when $x = 0$. Find the coefficient of $x^3$ in the Maclaurin series of $y$.", f"${rat(v)}$",
             w((str(ds[2]), "factorial"), (rat(Q(ds[2], 3)), "factorial", "Divide by $3!$, not by $3$."), (rat(bad), "product", "One term of the product rule was lost in the third derivative.")),
             rf"At $x = 0$, $\frac{{dy}}{{dx}} = {ds[0]}$. Differentiate the equation: $\frac{{d^2y}}{{dx^2}} = {lines[0]}$, which is ${ds[1]}$ at $x = 0$. Again: $\frac{{d^3y}}{{dx^3}} = {lines[1]}$, which is ${ds[2]}$ at $x = 0$. The coefficient is $\frac{{{ds[2]}}}{{3!}} = {rat(v)}$.",
             "You do not need to solve the equation. Differentiate it twice and put in $x = 0$ each time.", [f"Eq(series(diff({s},x)-({sf}).subs(y,{s}),x,0,3).removeO(),0)", f"Eq(({s}).subs(x,0),{y0})", f"Eq(expand({s}).coeff(x,3),{S(v)})"])


# ---------------------------------------------------------------- M
M = Part("M", 3, "Exam-style problems", "Each problem joins two or more methods. Decide on a plan before you start.",
         "Combine derivatives, integrals, limits and differential equations in one longer problem.",
         "Write down what you know and what you need. Then decide on a method for each step.")


@M.kind("figure", 2, [(rf"x{ee}^{{-2x}}", "x*exp(-2*x)", 0, Q(1, 4), rf"\frac{{1}}{{4}} - \frac{{k}}{{2{ee}^{{2k}}}} - \frac{{1}}{{4{ee}^{{2k}}}}", "(1/4-x/2*exp(-2*x)-exp(-2*x)/4)", "", [(r"\frac{1}{2}", "chain", rf"Integrating ${ee}^{{-2x}}$ gives a factor $-\frac{{1}}{{2}}$ each time."), (r"-\frac{1}{4}", "sign", "An area above the $x$-axis cannot be negative.")], (0, 3, 0, 0.3), 1.5, 1, 0.1),
                      (r"\frac{\ln x}{x^2}", "log(x)/x**2", 1, Q(1), r"1 - \frac{\ln k}{k} - \frac{1}{k}", "(1-log(x)/x-1/x)", " for $x \\ge 1$", [("0", "lower-limit"), ("-1", "sign", "An area above the $x$-axis cannot be negative.")], (0, 8, 0, 0.3), 5, 1, 0.1),
                      (rf"x{ee}^{{-\frac{{x}}{{3}}}}", "x*exp(-x/3)", 0, Q(9), rf"9 - 3k{ee}^{{-\frac{{k}}{{3}}}} - 9{ee}^{{-\frac{{k}}{{3}}}}", "(9-3*x*exp(-x/3)-9*exp(-x/3))", "", [("3", "chain", r"Each integration gives a factor $3$, and there are two."), ("-9", "sign", "An area above the $x$-axis cannot be negative.")], (0, 14, 0, 1.5), 7, 2, 0.5)])
def _(f, s, a, v, Ak, sA, dom, wr, win, k, xs_, ys_):
    fn = sp.lambdify(sp.Symbol("x"), sp.sympify(s), "math")
    xs = [a + (k - a) * i / 60 for i in range(61)]
    return E(rf"The curve $y = {f}${dom} is shown. The region between the curve, the $x$-axis and the line $x = k$ has area $A(k)$. Find the exact value of $\displaystyle\lim_{{k \to \infty}} A(k)$.", f"${rat(v)}$",
             [*w(*wr), (r"$\infty$", "form", "The region gets longer without end, but its area has a limit.")],
             rf"Integration by parts gives $A(k) = {Ak}$. By l'Hôpital's rule the terms with $k$ go to $0$ as $k \to \infty$. The limit is ${rat(v)}$.", "Find $A(k)$ with integration by parts. Then look at each term as $k \\to \\infty$.",
             [f"Eq(simplify(limit({sA},x,oo)-({S(v)})),0)", iz(s, a, S(Q(k)), f"{sA}.subs(x,{S(Q(k))})")],
             fig=plane(x=win[:2], y=win[2:], data=True, xStep=xs_, yStep=ys_, xLabel="x", yLabel="y", paths=curve(fn, (a, win[1]), win[2:], 200), verticals=[dict(x=k, dashed=True, label="x = k")], regions=[fl([(t, fn(t)) for t in xs] + [(k, 0), (a, 0)])]))


@M.kind("figure", 2, [("x^3 + x", "x**3+x", 1, "2", "2", "2", r"\frac{5}{4}", "Rational(5,4)", r"\frac{3}{4}", r"\frac{4}{3}"), (rf"{ee}^x + x - 1", "exp(x)+x-1", 1, ee, "E", ee, r"\frac{3}{2}", "Rational(3,2)", rf"{ee} - \frac{{3}}{{2}}", rf"\frac{{2}}{{2{ee} - 3}}"), ("x^3 + 2x", "x**3+2*x", 2, "12", "12", "24", "16", "16", "8", r"\frac{1}{8}")])
def _(f, s, a, B_, sB, area, ans, v, If, rec):
    g = sp.lambdify(sp.Symbol("x"), sp.sympify(s), "math")
    big_ = a == 2
    return E(rf"The graph of $f(x) = {f}$ for $x \ge 0$ is shown. The point $A$ has coordinates $({a},\ {B_})$. Find the exact value of ${IN(0, B_, 'f^{-1}(x)')}$.", f"${ans}$",
             w((If, "not-this", rf"That is ${IN(0, a, 'f(x)')}$, the area below the graph of $f$."), (area, "stops-early", "That is the area of the whole rectangle with a corner at $A$."), (rec, "upside-down", "The integral of an inverse function is not the reciprocal of an integral.")),
             rf"The integral of $f^{{-1}}$ is the area between the graph of $f$ and the $y$-axis, up to $A$. The rectangle with opposite corners at the origin and $A$ has area ${area}$, and ${IN(0, a, 'f(x)')} = {If}$. The difference is ${ans}$.",
             "You do not need a formula for $f^{-1}$. Which area next to the graph of $f$ does the integral give?", [f"Abs(N({a}*{sB}-Integral({s},(x,0,{a})))-N({v}))<1e-9", f"Eq(({s}).subs(x,{a}),{sB})"],
             fig=plane(x=(0, 3) if big_ else (0, 2), y=(0, 14) if big_ else (0, 4), data=True, xStep=1, yStep=2 if big_ else 1, xLabel="x", yLabel="y", paths=curve(g, (0, 3 if big_ else 2), (0, 14 if big_ else 4), 120), points=[(a, round(g(a), 4), "A")]))


@M.kind("figure", 3, [(Q(1, 5), Q(1), (0, 13)), (Q(1, 4), Q(2), (0, 8)), (Q(1, 6), Q(1, 2), (0, 20))])
def _(a, b, xw):
    r = a / b
    t = lambda q: rf"{ee}^{{-\pi}}" if q == 1 else rf"{ee}^{{-\frac{{{'' if q.p == 1 else q.p}\pi}}{{{q.q}}}}}"
    bx = "x" if b == 1 else "2x" if b == 2 else r"\frac{x}{2}"
    hw = math.pi / float(b)
    hp = r"\pi" if b == 1 else r"\frac{\pi}{2}" if b == 2 else r"2\pi"
    fn = lambda x: math.exp(-float(a) * x) * math.sin(float(b) * x)
    P_ = f"(pi/{S(b)})"
    ar = lambda n: f"Integral(exp(-{S(a)}*x)*sin({S(b)}*x),(x,{n}*{P_},{n + 1}*{P_}))"
    return E(rf"The curve $y = {ee}^{{-\frac{{x}}{{{a.q}}}}}\sin {bx}$, where $x \ge 0$, is shown, and its first three regions with the $x$-axis are shaded. The areas of all the regions between the curve and the $x$-axis, from left to right, are $A_1,\ A_2,\ A_3,\ \ldots$, and they form a geometric sequence. Find the exact value of its common ratio.", f"${t(r)}$",
             w(("-" + t(r), "sign", "The integrals change sign, but areas are positive."), (t(2 * r), "x-limits", "That is the factor for a whole period of the sine. One region is only half a period wide."), (rf"{ee}^{{-\frac{{1}}{{{a.q}}}}}", "x-limits", "The regions are not $1$ unit wide. Find where the curve crosses the axis.")),
             rf"The curve crosses the $x$-axis every ${hp}$ units. If $x$ is replaced by $x + {hp}$, the sine only changes its sign, and the exponential is multiplied by ${t(r)}$. So each area is ${t(r)}$ times the one before.",
             "How wide is one region? What happens to each factor of $y$ when $x$ increases by this width?", [f"Abs(N(-{ar(1)}/{ar(0)}-exp(-{S(r)}*pi)))<1e-9"],
             fig=plane(x=xw, y=(-0.6, 1), data=True, xLabel="x", yLabel="y", xStep=1 if xw[1] < 10 else 2, yStep=0.2, lines=[(0, 0, None, True)], regions=[fl([(j * hw + hw * i / 40, fn(j * hw + hw * i / 40)) for i in range(41)]) for j in range(3)], paths=curve(fn, xw, (-1, 1), 300)))


@M.kind("modelling", 3, [(4, 4, 9), (6, 2, 4), (2, 6, 9)])
def _(c, q, H_):
    k = Q(q, c)
    s = math.isqrt(H_)
    T = Q(2, 3) * s ** 3 / k
    V = Q(c * H_ * H_, 2)
    return E(rf"A bowl is formed by rotating the curve $y = \frac{{x^2}}{{{c}}}$ through $2\pi$ about the $y$-axis. Lengths are in cm. It is filled with water to a depth of ${H_}$ cm. Water then leaks out so that when the depth is $h$ cm, the volume decreases at ${q}\pi\sqrt{{h}}$ $\text{{cm}}^3\text{{ s}}^{{-1}}$. Find the time in seconds until the bowl is empty.", f"${rat(T)}$",
             w((rat(V / (q * s)), "not-this", "The rate at the start was used for the whole time, but the rate gets smaller."), (rat(T * Q(3, 2)), "power-inside", r"An antiderivative of $\sqrt{h}$ is $\frac{2}{3}h^{\frac{3}{2}}$. The factor $\frac{2}{3}$ is missing."), (rat(T / 2), "chain", rf"$\frac{{dV}}{{dh}} = {c}\pi h$. A factor $2$ was lost when $V$ was differentiated.")),
             rf"$V = \pi{IN(0, 'h', f'{c}y', 'y')} = {rat(Q(c, 2)) if c != 2 else ''}\pi h^2$, so $\frac{{dV}}{{dt}} = {c}\pi h\frac{{dh}}{{dt}} = -{q}\pi\sqrt{{h}}$. This gives $\sqrt{{h}}\,\frac{{dh}}{{dt}} = -{rat(k)}$. Integrate from depth ${H_}$ to $0$: $\frac{{2}}{{3}} \cdot {H_}^{{\frac{{3}}{{2}}}} = {'' if k == 1 else rat(k)}T$, so $T = {rat(T)}$.",
             r"Write $V$ in terms of $h$. Then use $\frac{dV}{dt} = \frac{dV}{dh} \cdot \frac{dh}{dt}$.", [f"Eq(integrate({c}*sqrt(x)/{q},(x,0,{H_})),{S(T)})"])


@M.kind("multi-step", 3, [("time", "4 + v^2", "4+x**2", "2", "2", r"\frac{\pi}{8}", "pi/8", [(r"\frac{\pi}{4}", "a-factor"), (r"\frac{\pi}{16}", "a-factor", r"The factor is $\frac{1}{a}$ with $a = 2$, not $\frac{1}{a^2}$."), (r"\frac{\ln 2}{2}", "not-this", "That is the distance in metres. The time is asked for.")]),
                           ("distance", "1 + v^2", "1+x**2", "3", "3", r"\frac{\ln 10}{2}", "log(10)/2", [(r"\ln 10", "chain", r"An antiderivative of $\frac{v}{1 + v^2}$ is $\frac{1}{2}\ln(1 + v^2)$. The factor $\frac{1}{2}$ is missing."), (r"\arctan 3", "not-this", "That is the time in seconds. The distance is asked for."), (r"\frac{\ln 9}{2}", "lower-limit", r"At $v = 3$ the logarithm is $\ln(1 + 9)$.")]),
                           ("time", "9 + v^2", "9+x**2", r"3\sqrt{3}", "3*sqrt(3)", r"\frac{\pi}{9}", "pi/9", [(r"\frac{\pi}{3}", "a-factor"), (r"\frac{\pi}{18}", "not-this", r"$\arctan\sqrt{3}$ is $\frac{\pi}{3}$, not $\frac{\pi}{6}$."), (r"\ln 2", "not-this", "That is the distance in metres. The time is asked for.")])])
def _(what, a, s, v0, sv, ans, v, wr):
    d = what == "distance"
    ask = "Find the exact distance in metres that the particle travels before it stops." if d else "Find the exact time in seconds until the particle stops."
    eq = rf"v\frac{{dv}}{{ds}} = -({a})" if d else rf"\frac{{dv}}{{dt}} = -({a})"
    itg = IN(0, v0, rf"\frac{{v}}{{{a}}}" if d else rf"\frac{{1}}{{{a}}}", "v")
    return E(rf"A particle moves in a straight line. When its velocity is $v$ $\text{{m s}}^{{-1}}$, its acceleration is $-({a})$ $\text{{m s}}^{{-2}}$. Its initial velocity is ${v0}$ $\text{{m s}}^{{-1}}$. {ask}", f"${ans}$", w(*wr),
             (r"The acceleration is $v\frac{dv}{ds}$" if d else r"The acceleration is $\frac{dv}{dt}$") + rf". So ${eq}$. Separate the variables: the {what} is ${itg} = {ans}$.",
             r"Acceleration can be written as $\frac{dv}{dt}$ or as $v\frac{dv}{ds}$. Which one brings in the quantity asked for?", [iz(("x" if d else "1") + f"/({s})", 0, sv, v)])


@M.kind("multi-step", 3, [(r"\left(\frac{x}{2},\ 0\right)", (1, 3), "3x^2", "3*x**2", r"\frac{2y}{x}", "x/2", [(r"3\sqrt{x}", "upside-down", r"The gradient is $y$ divided by $\frac{x}{2}$, which is $\frac{2y}{x}$, not $\frac{y}{2x}$."), ("6x - 3", "not-this", "That is one tangent line. The curve itself is asked for."), ("x^2 + 2", "c-late")]),
                          (r"(2x,\ 0)", (2, 3), r"\frac{6}{x}", "6/x", r"-\frac{y}{x}", "2*x", [(r"\frac{3x}{2}", "sign", "The point $T$ is to the right of $P$, so the gradient is negative."), (r"6 - \frac{3x}{2}", "not-this", "That is one tangent line. The curve itself is asked for."), (r"\frac{1}{x} + \frac{5}{2}", "c-late")]),
                          (r"(x - 2,\ 0)", (0, 4), rf"4{ee}^{{\frac{{x}}{{2}}}}", "4*exp(x/2)", r"\frac{y}{2}", "x-2", [(rf"4{ee}^{{2x}}", "upside-down", r"The gradient is $y$ divided by $2$, not $y$ times $2$."), ("2x + 4", "not-this", "That is one tangent line. The curve itself is asked for."), (rf"{ee}^{{\frac{{x}}{{2}}}} + 3", "c-late")])])
def _(T, p, ans, s, gr, sT, wr):
    dom = "in the region $x > 0,\\ y > 0$" if p[0] else "above the $x$-axis"
    return E(rf"A curve lies {dom}. At every point $P(x,\ y)$ of the curve, the tangent meets the $x$-axis at the point $T{T}$. The curve passes through {pp(*p)}. Find the equation of the curve in the form $y = f(x)$.", f"$y = {ans}$", w(*[("y = " + t[0], *t[1:]) for t in wr]),
             rf"The gradient of the line $PT$ is ${DY} = {gr}$. Separate the variables and integrate. The point {pp(*p)} gives the constant, and $y = {ans}$.",
             "Write the gradient of the line $PT$ in terms of $x$ and $y$. This is a differential equation.", [f"Eq(simplify(({s})+diff({s},x)*({sT}-x)),0)", f"Eq(({s}).subs(x,{p[0]}),{p[1]})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Look for structure before you calculate.",
         "Use series, limits, integrals and differential equations on problems with an unusual start.",
         "Try a simpler case, use symmetry, or give a name to the quantity you want.")


@Z.kind("multi-step", 3, [(r"(\cos 3x)^{\frac{1}{x^2}}", "log(cos(3*x))/x**2", "Rational(-9,2)", rf"{ee}^{{-\frac{{9}}{{2}}}}", r"\frac{\ln(\cos 3x)}{x^2}", r"-\frac{9}{2}", [(rf"{ee}^{{-9}}", "chain", "The $2$ from the derivative of $x^2$ was lost."), (r"-\frac{9}{2}", "stops-early", "That is the limit of the logarithm.")]),
                          (r"(1 + \sin 2x)^{\frac{1}{x}}", "log(1+sin(2*x))/x", "2", rf"{ee}^2", r"\frac{\ln(1 + \sin 2x)}{x}", "2", [(ee, "chain"), ("2", "stops-early", "That is the limit of the logarithm.")]),
                          (rf"\left({ee}^x + 3x\right)^{{\frac{{1}}{{x}}}}", "log(exp(x)+3*x)/x", "4", rf"{ee}^4", rf"\frac{{\ln\left({ee}^x + 3x\right)}}{{x}}", "4", [(rf"{ee}^3", "product", rf"The derivative of ${ee}^x + 3x$ at $x = 0$ is $4$, not $3$."), ("4", "stops-early", "That is the limit of the logarithm.")])])
def _(f, s, v, ans, lg, l, wr):
    return E(f"Find the exact value of ${LM('0^+', f)}$.", f"${ans}$", w(*wr, ("1", "form", "The base goes to $1$, but the exponent grows without bound. The two effects compete.")),
             rf"Let $y$ be the expression. Then $\ln y = {lg}$, which has the form $\frac{{0}}{{0}}$. L'Hôpital's rule gives $\ln y \to {l}$, so $y \to {ans}$.", "Take the natural logarithm of the expression first.", [lz(s, 0, v)])


TMI = r"$\tan^2 x = \sec^2 x - 1$, so the lower integral is subtracted each time."
TPW = r"The power rule needs a factor $\sec^2 x$ in the integrand."


@Z.kind("multi-step", 3, [(4, r"\frac{\pi}{4} - \frac{2}{3}", "pi/4-Rational(2,3)", (r"\frac{\pi}{4} + \frac{4}{3}", r"1 - \frac{\pi}{4}"), [(0, r"\frac{\pi}{4}"), (2, r"1 - \frac{\pi}{4}")]),
                          (6, r"\frac{13}{15} - \frac{\pi}{4}", "Rational(13,15)-pi/4", (r"\frac{\pi}{4} + \frac{23}{15}", r"\frac{\pi}{4} - \frac{2}{3}"), [(0, r"\frac{\pi}{4}"), (2, r"1 - \frac{\pi}{4}"), (4, r"\frac{\pi}{4} - \frac{2}{3}")]),
                          (5, r"\frac{\ln 2}{2} - \frac{1}{4}", "log(2)/2-Rational(1,4)", (r"\frac{\ln 2}{2} + \frac{3}{4}", r"\frac{1}{2} - \frac{\ln 2}{2}"), [(1, r"\frac{\ln 2}{2}"), (3, r"\frac{1}{2} - \frac{\ln 2}{2}")])])
def _(n, ans, v, wr, st):
    up = r"\frac{\pi}{4}"
    return E(rf"Find the exact value of ${IN(0, up, rf'\tan^{n} x')}$.", f"${ans}$",
             w((wr[0], "sign", TMI), (wr[1], "stops-early", rf"That is the integral of $\tan^{n - 2} x$."), (rf"\frac{{1}}{{{n + 1}}}", "chain", TPW)),
             rf"Let $I_n = {IN(0, up, r'\tan^n x')}$. Write $\tan^n x = \tan^{{n - 2}} x(\sec^2 x - 1)$. The first part integrates to $\frac{{1}}{{n - 1}}$, so $I_n = \frac{{1}}{{n - 1}} - I_{{n - 2}}$. Step by step: " + ", ".join(f"$I_{i} = {t}$" for i, t in st) + f" and $I_{n} = {ans}$.",
             r"Take out one factor $\tan^2 x$ and use an identity. The power goes down by $2$.", [iz(f"tan(x)**{n}", 0, "pi/4", v)])


@Z.kind("multi-step", 3, [(rf"\frac{{x^2}}{{1 + {ee}^x}}", "1", "1", "x**2/(1+exp(x))", r"\frac{1}{3}", "Rational(1,3)", "x^2", r"\frac{2}{3}", r"\frac{1}{6}"), (r"\frac{\cos x}{1 + 2^x}", r"\frac{\pi}{2}", "pi/2", "cos(x)/(1+2**x)", "1", "1", r"\cos x", "2", r"\frac{1}{2}"), (r"\frac{1}{(1 + x^2)(1 + 3^x)}", "1", "1", "1/((1+x**2)*(1+3**x))", r"\frac{\pi}{4}", "pi/4", r"\frac{1}{1 + x^2}", r"\frac{\pi}{2}", r"\frac{\pi}{8}")])
def _(f, b, sb, s, ans, v, g, w1, w2):
    return E(f"Find the exact value of ${IN('-' + b, b, f)}$.", f"${ans}$",
             w((w1, "stops-early", f"That is the integral of ${g}$ over the whole interval. Only half of it is needed."), (w2, "not-this", "The result was halved once too often."), ("0", "odd")),
             rf"Let $I$ be the integral. Replacing $x$ by $-x$ gives another integral that is also equal to $I$. Since $\frac{{1}}{{1 + a^x}} + \frac{{1}}{{1 + a^{{-x}}}} = 1$ for every $a > 0$, the sum of the two is $2I = {IN('-' + b, b, g)}$. So $I = {IN(0, b, g)} = {ans}$.",
             "Replace $x$ by $-x$ and add the two integrals.", [iz(s, f"-({sb})", sb, v)])


@Z.kind("multi-step", 3, [(r"\arctan x", "atan(x)", r"x - \frac{x^3}{3} + \frac{x^5}{5}", Q(-1, 3), Q(1, 5)), (r"\sin x", "sin(x)", r"x - \frac{x^3}{6} + \frac{x^5}{120}", Q(-1, 6), Q(1, 120)), (rf"x{ee}^{{x^2}}", "x*exp(x**2)", r"x + x^3 + \frac{x^5}{2}", Q(1), Q(1, 2))])
def _(f, s, ser, c3, c5):
    b = -c5 / c3
    a = c3 + b
    return E(rf"The constants $a$ and $b$ are chosen so that the Maclaurin series of $\frac{{x + ax^3}}{{1 + bx^2}}$ agrees with the Maclaurin series of ${f}$ up to and including the term in $x^5$. Find the pair $(a,\ b)$.", pp(a, b),
             [(pp(c3 - b, b), "sign", "The term in $x^3$ of the quotient has the coefficient $a - b$, not $a + b$."), (pp(b, a), "swapped"), (pp(c3, 0), "stops-early", "This gives the correct term in $x^3$, but not the correct term in $x^5$.")],
             rf"${f} = {ser} + \ldots$ Multiply this series by $1 + bx^2$ and compare with $x + ax^3$. The term in $x^5$ must vanish: ${rat(c5)} {'-' if c3 < 0 else '+'} {'' if abs(c3) == 1 else rat(abs(c3))}b = 0$, so $b = {rat(b)}$. The term in $x^3$ gives $a = {rat(c3)} + b = {rat(a)}$.",
             "Multiply both sides by $1 + bx^2$ and compare the coefficients of $x^3$ and $x^5$.", [f"Eq(expand(series((x+({S(a)})*x**3)/(1+({S(b)})*x**2),x,0,6).removeO()-series({s},x,0,6).removeO()),0)"])


@Z.kind("multi-step", 3, [("area", Q(1, 4), (2, 4), r"\frac{x^3}{2}", "x**3/2", r"3y = x\frac{dy}{dx}", [(r"\frac{x^4}{4}", "product", "The right side is a product of $x$ and $y$. Its derivative has two terms."), ("2x", "not-this", "For a straight line through the origin the fraction would be one half."), ("x^3", "stops-early", "This curve does not pass through the given point.")]),
                          ("volume", Q(1, 5), (3, 18), "2x^2", "2*x**2", r"2y = x\frac{dy}{dx}", [("6x", "not-this", "For a straight line through the origin the solid is a cone, and the fraction would be one third."), ("x^2", "stops-early", "This curve does not pass through the given point."), (r"\frac{2x^4}{9}", "power-inside", "For the volume the radius $y$ must be squared.")]),
                          ("area", Q(2, 3), (4, 6), r"3\sqrt{x}", "3*sqrt(x)", r"y = 2x\frac{dy}{dx}", [(r"\frac{3x^{\frac{3}{2}}}{4}", "product", "The right side is a product of $x$ and $y$. Its derivative has two terms."), (r"\frac{3x}{2}", "not-this", "For a straight line through the origin the fraction would be one half."), (r"\sqrt{x}", "stops-early", "This curve does not pass through the given point.")])])
def _(what, k, p, ans, s, eq, wr):
    st = r"A curve starts at the origin and lies above the $x$-axis for $x > 0$. For every point $P(x,\ y)$ on it, "
    if what == "area":
        st += rf"the area under the curve from the origin to $P$ is ${rat(k)}$ of the area of the rectangle with sides $x$ and $y$."
        line = rf"\displaystyle\int_0^x f(t)\,dt = {rat(k)}xf(x)"
        chk = f"Eq(simplify(integrate({s},x)-({S(k)})*x*({s})),0)"
    else:
        st += rf"the region under the curve from the origin to $P$ is rotated through $2\pi$ about the $x$-axis. The volume of this solid is ${rat(k)}$ of the volume of the cylinder with radius $y$ and height $x$."
        line = rf"\pi\displaystyle\int_0^x (f(t))^2\,dt = {rat(k)}\pi x(f(x))^2"
        chk = f"Eq(simplify(integrate(({s})**2,x)-({S(k)})*x*({s})**2),0)"
    return E(st + f" The curve passes through {pp(*p)}. Find its equation in the form $y = f(x)$.", f"$y = {ans}$", w(*[("y = " + t[0], *t[1:]) for t in wr]),
             rf"The condition is ${line}$. Differentiate both sides with respect to $x$ and simplify: ${eq}$. This is separable. With the point {pp(*p)} it gives $y = {ans}$.",
             "Write the condition with an integral. Then differentiate both sides with respect to $x$.", [chk, f"Eq(({s}).subs(x,{p[0]}),{p[1]})"])


PARTS = [A, B, C, D, EE, F_, G, H, I_, J, K, L_, M, Z]
