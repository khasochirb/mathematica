# -*- coding: utf-8 -*-
"""SAT Math · Nonlinear functions (English only).

Skill: read a quadratic, exponential, polynomial, rational or radical function
from its formula, graph, table or story, know which form shows which feature,
and move between them.
What goes wrong: the x of a vertex given for its value, the sign inside the
bracket, the constant not multiplied when completing the square, a base read as
the part lost, a period multiplied instead of divided, a repeated factor
counted twice, a shift inside the bracket taken the wrong way.
Can do it: work back from a condition (one intercept, equal values, a graph)
to the unknown constants and explain what each number of a model means.
"""
from bank_kit import WHY, E, Part, Q, S, big, curve, dec, lin, par, plane, pt, rat, sg, table

ENGLISH = True
UNIT, PREFIX = "nonlinear-functions", "sat-nf"
TITLE = "Nonlinear Functions"
BLURB = "Quadratics in all three forms, exponential growth and decay, polynomial, rational and radical graphs, shifts, and the form that shows the feature you were asked about."
MASTERY = {
    "skill": "Read and build quadratic, exponential, polynomial, rational and radical functions, and use the form that shows the feature asked for.",
    "mistakes": [
        "Giving the $x$-coordinate of the vertex when the greatest or least value is asked for.",
        "Taking the vertex of $(x+3)^2$ to be at $x = 3$.",
        "Reading a base of $0.85$ as a loss of $85\\%$.",
        "Writing $2^{3t}$ for a quantity that doubles every $3$ hours.",
        "Counting a squared factor as two $x$-intercepts.",
        "Shifting the graph of $f(x-3)$ to the left.",
    ],
    "canDo": "Find the unknown constants of a function from its graph, a table, a story or a condition such as one $x$-intercept, and say what each constant means.",
}
WHY.update({
    "x-for-value": "That is the $x$-coordinate of the vertex, not the value of the function there.",
    "forgot-a": "The factor in front of the brackets was left out.",
    "y-intercept": "That is the value at $x = 0$, not the value asked for.",
    "bracket-sign": "The sign in the bracket is the opposite of the vertex: $(x - h)^2$ has its vertex at $x = h$.",
    "sign": "A sign was lost in the working.",
    "square-not-scaled": "When the factor in front is taken out, the square that is subtracted must be multiplied by it too.",
    "arith": "There is a slip in the arithmetic. Check it again.",
    "added-not-multiplied": "An exponential function multiplies by the same factor each step. It does not add the same amount.",
    "kept-lost": "The base is the part that is kept, not the change.",
    "period-times": "The period divides the time in the exponent. It does not multiply it.",
    "period-lost": "The factor belongs to a whole period, not to one unit of time.",
    "ends": "Look again at the end values: check whether each one counts.",
    "repeat": "A repeated factor gives the same $x$-intercept, so it counts once.",
    "shift-inside": "A change inside the bracket moves the graph the opposite way to its sign.",
    "halfway": "That is a number from the middle of the working, not the answer to the question.",
    "unchanged": "The function has changed, so this value changes too.",
    "one-condition": "That uses only one of the conditions in the problem.",
    "root-forgot": "The square root was not taken.",
    "half": "The number was halved or doubled at the wrong moment.",
    "case": "Test it with a few different functions that fit the conditions.",
})


# --- helpers ---------------------------------------------------------------
def n(v):
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else dec(v) if q == 1 else rat(v)


def m(v):
    return f"${n(v)}$"


def r1(v):
    """To one decimal place, for a wrong answer that does not come out."""
    return Q(round(Q(v) * 10), 10)


def pc(v):
    return f"${n(v)}\\%$"


def co(a, t):
    a = Q(a)
    return t if a == 1 else "-" + t if a == -1 else rat(a) + t


def tail(k):
    return f" {sg(k)}" if k else ""


def xh(h, x="x"):
    return f"{x} {sg(-Q(h))}" if h else x


def fac(h, p=1):
    return (f"({xh(h)})" if h else "x") + (f"^{p}" if p > 1 else "")


def vf(a, h, k):
    return co(a, fac(h, 2)) + tail(k)


def qd(a, b, c, x="x"):
    t = co(a, f"{x}^2")
    if b:
        t += f" {'-' if b < 0 else '+'} {co(abs(Q(b)), x)}"
    return t + tail(c)


def tab(xs, ys, f="$f(x)$"):
    return table(["$x$", *map(m, xs)], [[f, *map(m, ys)]])


def gr(*paths, x=(-6, 6), y=(-6, 6), **kw):
    return plane(x=x, y=y, paths=[q for p in paths for q in p], **kw)


def X(*v):
    return "$" + ",\\ ".join(f"x = {rat(t)}" for t in sorted(v)) + "$"


# ---------------------------------------------------------------- A
A = Part("A", 1, "What each form of a quadratic shows", "Read the feature from the form that shows it, or change the form.",
         "Read intercepts, the vertex and the least or greatest value from any form of a quadratic function.",
         "Factored form shows the $x$-intercepts, vertex form shows the vertex, and the vertex is halfway between the intercepts.")


@A.kind("direct", 1, [(2, 3, -7), (-2, -1, 5), (1, -3, 9)])
def _(a, p, q):
    h = Q(p + q, 2)
    v = a * (h - p) * (h - q)
    w = "least" if a > 0 else "greatest"
    f = co(a, fac(p) + fac(q))
    return E(f"The function $f$ is defined by $f(x) = {f}$. What is the {w} value of $f(x)$?", m(v),
             [(m(h), "x-for-value"), (m(a * p * q), "y-intercept"), (m(-v), "sign"), (m(v / a), "forgot-a"), (m(2 * v), "arith")],
             f"The $x$-intercepts are ${p}$ and ${q}$, so the vertex is at $x = \\frac{{{p} + {par(q)}}}{{2}} = {h}$. Then $f({h}) = {n(v)}$.",
             "The vertex is halfway between the two $x$-intercepts.", [f"Eq(({a})*(Rational({p}+({q}),2)-({p}))*(Rational({p}+({q}),2)-({q})), {v})"])


@A.kind("figure", 1, [(2, 1, -4, 3), (-1, -2, 5, 0), (Q(1, 2), 2, -3, 6)])
def _(a, h, k, u):
    y = a * (u - h) ** 2 + k
    f = lambda *t: f"$f(x) = {vf(*t)}$"
    fl = lambda x: float(a) * (x - h) ** 2 + k
    return E("The graph of the quadratic function $f$ is shown. Two of its points are marked. Write $f(x)$ in the form $f(x) = a(x - h)^2 + k$.", f(a, h, k),
             [(f(a, -h, k), "bracket-sign"), (f(1 if a != 1 else 2, h, k) if a != -1 else f(1, h, k), "forgot-a", "The second marked point does not fit this equation. Use it to find $a$."), (f(a, k, h), "arith", "The two coordinates of the vertex are swapped."), (f(-a, h, k), "sign", "This parabola opens the other way.")],
             f"The vertex is ${pt(h, k)}$, so $f(x) = a({xh(h)})^2 {sg(k)}$. The point ${pt(u, y)}$ gives ${rat(y)} = {co((u - h) ** 2, 'a')} {sg(k)}$, so $a = {rat(a)}$.",
             "Read the vertex first. Then use the other marked point to find $a$.", [f"Eq(({S(a)})*({u}-({h}))**2+({k}), {S(y)})", f"Eq((({S(y)})-({k}))/({u}-({h}))**2, {S(a)})"],
             fig=gr(curve(fl, (-6, 6), (-6, 6), 160), points=[(h, k), (u, float(y))]))


@A.kind("figure", 2, [(1, 3, -5, (1, 5, 6), 0), (2, 2, 1, (-1, 5, 4), 0), (-1, -1, 10, (-4, 2, 3), -5)])
def _(a, h, k, xs, u):
    f = lambda x: a * (x - h) ** 2 + k
    ys = [f(x) for x in xs]
    assert ys[0] == ys[1] and f(u) == ys[2] and k not in ys
    lin_ = ys[0] + (ys[1] - ys[2])
    return E(f"The table gives three values of the quadratic function $f$. What is the value of $f({u})$?{tab(xs, ys)}", m(ys[2]),
             [(m(ys[0]), "unchanged", f"That is the value at $x = {xs[0]}$ and $x = {xs[1]}$. The number ${u}$ has a different mirror image."), (m(h), "halfway", "That is the $x$-coordinate of the vertex."), (m(lin_), "added-not-multiplied", "The values of a quadratic function do not change by equal steps. Use its symmetry."), (m(-ys[2]), "sign")],
             f"$f({xs[0]}) = f({xs[1]})$, so the axis of symmetry is $x = {h}$. The inputs ${u}$ and ${xs[2]}$ are both ${abs(u - h)}$ away from it, so $f({u}) = f({xs[2]}) = {ys[2]}$.",
             "Two equal values show where the axis of symmetry is.", [f"Eq({xs[0]}+({xs[1]}), {u}+({xs[2]}))", f"Eq(interpolate([({xs[0]},{ys[0]}),({xs[1]},{ys[1]}),({xs[2]},{ys[2]})], x).subs(x, {u}), {ys[2]})"])


@A.kind("direct", 2, [(2, -3, 5), (3, 2, -7), (-1, 4, 6)])
def _(a, h, k):
    b, c = -2 * a * h, a * h * h + k
    f = lambda *t: f"$f(x) = {vf(*t)}$"
    return E(f"Write $f(x) = {qd(a, b, c)}$ in the form $f(x) = a(x - h)^2 + k$.", f(a, h, k),
             [(f(a, -h, k), "bracket-sign"), (f(a, h, c - h * h), "square-not-scaled"), (f(a, h, c), "arith", "Completing the square adds a number inside the bracket. It must be taken away again outside."), (f(a, 2 * h, k), "half", "Half of the coefficient of $x$ goes into the bracket.")],
             f"$f(x) = {co(a, f'({qd(1, -2 * h, 0)})')} {sg(c)} = {co(a, f'(({xh(h)})^2 - {h * h})')} {sg(c)} = {vf(a, h, k)}$.",
             f"Take ${a}$ out of the first two terms before you complete the square.", [f"Eq(expand(({a})*(x-({h}))**2+({k})), ({a})*x**2+({b})*x+({c}))"])


@A.kind("find-the-mistake", 2, [(3, 4, "Kai"), (-2, 5, "Leila"), (6, 3, "Tomas")])
def _(h, r, who):
    return E(f"The function $f$ is defined by $f(x) = {vf(1, h, -r * r)}$. {who} says that its graph crosses the $x$-axis at $x = {h}$ and $x = {-r * r}$. What are the two correct $x$-intercepts?", X(h - r, h + r),
             [(X(-h - r, -h + r), "bracket-sign", "The sign of the number in the bracket changes when the equation is solved for $x$."), (X(h - r * r, h + r * r), "root-forgot"), (X(-r, r), "arith", f"The bracket is $({xh(h)})$, so its value is not yet $x$."), (X(h, -r * r), "halfway", "These two numbers are the coordinates of the vertex.")],
             f"${fac(h, 2)} = {r * r}$, so ${xh(h)} = \\pm {r}$ and $x = {h - r}$ or $x = {h + r}$. The numbers ${h}$ and ${-r * r}$ are the coordinates of the vertex.",
             "On the $x$-axis $f(x) = 0$. Solve that equation.", [f"Eq(({h - r}-({h}))**2-{r}**2, 0)", f"Eq(({h + r}-({h}))**2-{r}**2, 0)"])


# ---------------------------------------------------------------- B
B = Part("B", 2, "Quadratic models", "Decide which feature of the parabola answers the question.",
         "Build a quadratic model from a story, a graph or conditions and read its vertex, intercepts and symmetry.",
         "Greatest or least means the vertex. Equal heights lie at equal distances from the axis of symmetry.")


@B.kind("modelling", 2, [(20, 25), (30, 10), (10, 40)])
def _(v, s):
    r = Q(v * v, 20)
    t = Q(v, 10)
    return E(f"A ball is thrown straight up from a platform. Its height above the ground after $t$ seconds is $h(t) = -5t^2 + {v}t + {s}$ metres. How many metres does the ball rise above the platform?", m(r),
             [(m(r + s), "halfway", "That is the greatest height above the ground. The ball started from the platform, not from the ground."), (m(t), "x-for-value", "That is the time in seconds when the ball is highest."), (m(s), "y-intercept", "That is the height of the platform."), (m(v), "arith", "That is the coefficient of $t$. Find the height at the vertex.")],
             f"The vertex is at $t = \\frac{{{v}}}{{10}} = {n(t)}$, where $h({n(t)}) = {n(r + s)}$. The platform is at $h(0) = {s}$, so the ball rises ${n(r + s)} - {s} = {n(r)}$ metres. On a graph, compare the top of the curve with its starting point.",
             "Find the greatest height and the starting height.", [f"Eq((-5*x**2+{v}*x+{s}).subs(x, Rational({v},10)) - {s}, {S(r)})"])


@B.kind("modelling", 2, [("T-shirts", "week", 10, 80, 4), ("candles", "day", 6, 100, 5), ("lamps", "month", 20, 150, 3)])
def _(what, per, p, q, k):
    x = Q(Q(q, k) - p, 2)
    assert x.q == 1 and x > 0
    return E(f"At a price of ${p}$ dollars a shop sells ${q}$ {what} a {per}. Each increase of $1$ dollar in the price means ${k}$ fewer sales. What price, in dollars, gives the greatest income from the {what}?", m(p + x),
             [(m(x), "halfway", "That is the increase in the price, not the new price."), (m(Q(q, k)), "arith", "With this increase nothing is sold at all."), (m(p + Q(q, k)), "arith", "At this price nothing is sold at all."), (m(q - k * x), "halfway", "That is the number sold at the best price.")],
             f"With an increase of $x$ dollars the income is $({p} + x)({q} - {k}x)$. It is zero at $x = {-p}$ and $x = {n(Q(q, k))}$, and greatest halfway between, at $x = {x}$. The price is ${p} + {x} = {p + x}$ dollars.",
             "Write the income as price times number sold, with $x$ for the increase.", [f"Eq(solve(diff(({p}+x)*({q}-{k}*x), x), x)[0] + {p}, {p + x})", f"{q}-{k}*{x} > 0"])


@B.kind("reverse", 2, [(-2, 4, 50), (-1, 7, 60), (-3, 5, 90)])
def _(a, h, k):
    s = a * h * h + k
    assert s > 0
    return E(f"A drone's height above the ground after $t$ seconds is $h(t) = {co(a, f'(t - {h})^2')} + {k}$ metres. At $t = 0$ it is at a certain height. After how many seconds is it back at that height?", m(2 * h),
             [(m(h), "halfway", "At that time the drone is at its highest point."), (m(s), "x-for-value", "That is the height at $t = 0$. The question asks for a time."), (m(k), "x-for-value", "That is the greatest height. The question asks for a time."), (m(h * h), "arith", "Use the symmetry of the graph about its vertex.")],
             f"The graph is symmetric about $t = {h}$. The time $t = 0$ is ${h}$ seconds before the vertex, so the same height comes ${h}$ seconds after it, at $t = {2 * h}$.",
             "Where is the axis of symmetry of the graph?", [f"Eq(({a})*(0-{h})**2+{k}, ({a})*({2 * h}-{h})**2+{k})"])


@B.kind("figure", 3, [(12, 9, 2, "an arch of a bridge"), (20, 10, 5, "the roof of a tunnel"), (16, 16, 2, "a stone gate")])
def _(w, H, d, what):
    y = Q(4 * H * d * (w - d), w * w)
    f = lambda x: 4 * H * x * (w - x) / w / w
    return E(f"The graph shows {what} in the shape of a parabola. It is ${w}$ metres wide at the ground and ${H}$ metres high in the middle. How high is the curve, in metres, above the point on the ground that is ${d}$ metres from one end?", m(y),
             [(m(Q(2 * H * d, w)), "added-not-multiplied", "The curve is not a straight line from the end to the top."), (m(H - y), "halfway", "That is how far the curve is below the top."), (m(Q(H * d, w)), "arith", "The top is above the middle, not above the other end."), (m(d * (w - d)), "forgot-a")],
             f"With one end at $x = 0$ the curve is $y = ax(x - {w})$. At $x = {w // 2}$, $y = {H}$, so $a = {rat(-Q(4 * H, w * w))}$. At $x = {d}$ this gives $y = {n(y)}$.",
             "Use factored form with the two ends on the ground as intercepts.", [f"Eq(solve(z*{w // 2}*({w // 2}-{w})-{H}, z)[0]*{d}*({d}-{w}), {S(y)})"],
             fig=plane(x=(0, w), y=(0, H), data=True, xStep=w // 2, yStep=H, xLabel="metres", yLabel="metres", paths=curve(f, (0, w), (0, H + 1))))


@B.kind("compare", 2, [(-1, 2, 4, -2, 12, -11), (-1, -1, 3, -1, 10, -16), (Q(-1, 2), 1, 5, -3, 12, -4)])
def _(a, h, k, A_, B_, C_):
    v = C_ - Q(B_ * B_, 4 * A_)
    d = v - k
    assert d > 0
    f = lambda x: float(a) * (x - h) ** 2 + k
    return E(f"The graph of the quadratic function $f$ is shown. The function $g$ is defined by $g(x) = {qd(A_, B_, C_)}$. How much greater is the maximum value of $g$ than the maximum value of $f$?", m(d),
             [(m(v), "halfway", "That is the maximum value of $g$. Subtract the maximum value of $f$."), (m(abs(Q(-B_, 2 * A_) - h)), "x-for-value", "That compares where the maximum values are, not how big they are."), (m(abs(C_ - k)), "y-intercept", "The constant in $g(x)$ is the value at $x = 0$, not the maximum value."), (m(v + k), "arith", "The two values were added, not subtracted.")],
             f"The graph shows that the maximum value of $f$ is ${k}$. For $g$ the vertex is at $x = {n(Q(-B_, 2 * A_))}$ and $g({n(Q(-B_, 2 * A_))}) = {n(v)}$. The difference is ${n(v)} - {k} = {n(d)}$.",
             "For $g$, find the $x$-coordinate of the vertex first.", [f"Eq(({A_}*x**2+{B_}*x+({C_})).subs(x, Rational(-({B_}), 2*({A_}))) - {k}, {S(d)})"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 160)))


@B.kind("reverse", 2, [(1, 3, -4), (2, -1, 5), (-1, 4, 7)])
def _(a, h, k):
    b, c = -2 * a * h, a * h * h + k
    return E(f"The graph of $y = {co(a, 'x^2')} + bx + c$ is a parabola with vertex ${pt(h, k)}$. The numbers $b$ and $c$ are constants. What is the value of $b + c$?", m(b + c),
             [(m(-b + c), "bracket-sign"), (m(b + k), "arith", "The number $c$ is not the $y$-coordinate of the vertex. Expand the square."), (m(h + k), "halfway", "That adds the coordinates of the vertex."), (m(c), "halfway", "That is $c$ alone."), (m(b), "halfway", "That is $b$ alone.")],
             f"$y = {vf(a, h, k)} = {qd(a, b, c)}$. So $b = {b}$, $c = {c}$ and $b + c = {b + c}$.",
             "Write the vertex form with the same leading coefficient and expand it.", [f"Eq(expand(({a})*(x-({h}))**2+({k})).subs(x, 1) - ({a}), {b + c})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, "Building exponential functions", "Find the starting value, the factor and the time one factor takes.",
         "Build an exponential function from a graph, a table or a story and read its constants.",
         "In $a \\cdot b^{t/k}$ the start is $a$ and the quantity is multiplied by $b$ every $k$ units of time.")


@C.kind("figure", 1, [(3, 2, 3, 15), (2, 3, 2, 18), (16, Q(1, 2), 4, 20)])
def _(a, b, st, top):
    f = lambda x: float(a) * float(b) ** x
    g = lambda u, v: f"$f(x) = {u}({n(v)})^x$"
    ps = [(x, float(a * b ** x)) for x in (0, 1, 2)]
    return E("The graph of $f(x) = a(b)^x$ is shown with three points marked. Write $f(x)$ with the values of $a$ and $b$.", g(a, b),
             [(g(n(b), a), "arith", "The start and the factor are swapped."), (g(n(a * b), b), "arith", "That starts from the value at $x = 1$. The start $a$ is the value at $x = 0$."), (g(a, a * b), "arith", "The factor is $f(1)$ divided by $f(0)$, not $f(1)$ itself."), (f"$f(x) = {n(a * b - a)}x + {a}$".replace("+ -", "- "), "added-not-multiplied")],
             f"$f(0) = {a}$, so $a = {a}$. From $x = 0$ to $x = 1$ the value goes from ${a}$ to ${n(a * b)}$, so $b = \\frac{{{n(a * b)}}}{{{a}}} = {n(b)}$. The point $(2,\\ {n(a * b * b)})$ agrees.",
             "Read the value at $x = 0$. Then compare it with the value at $x = 1$.", [f"Eq({S(a * b)}/{a}, {S(b)})", f"Eq({a}*({S(b)})**2, {S(a * b * b)})"],
             fig=plane(x=(0, 4), y=(0, top), data=True, xStep=1, yStep=st, xLabel="x", yLabel="y", points=ps, paths=curve(f, (0, 4), (0, top))))


@C.kind("figure", 2, [(3, 2, 1), (5, 3, 3), (64, Q(1, 2), 5)])
def _(a, b, u):
    xs = (0, 2, 4)
    ys = [a * b ** x for x in xs]
    v = a * b ** u
    lo = ys[(u - 1) // 2]
    hi = ys[(u + 1) // 2] if u < 5 else None
    near = Q(lo + hi, 2) if hi is not None else ys[2] - (ys[1] - ys[2]) / 2
    return E(f"The function $f$ has the form $f(x) = a(b)^x$, where $a$ and $b$ are positive constants. The table gives some of its values. What is the value of $f({u})$?{tab(xs, ys)}", m(v),
             [(m(near), "added-not-multiplied"), (m(lo * b * b), "period-lost", f"The factor from one column to the next belongs to two steps of $x$. For one step take its square root."), (m(b), "halfway", "That is the factor $b$ for one step."), (m(b ** u), "halfway", "The starting value was left out.")],
             f"From $x = 0$ to $x = 2$ the value is multiplied by $b^2 = {n(b * b)}$, so $b = {n(b)}$. Then $f({u}) = {n(lo)} \\cdot {n(b)} = {n(v)}$.",
             "By what is $f(x)$ multiplied when $x$ increases by $2$? What does that say about an increase of $1$?", [f"Eq({S(lo)}*sqrt({S(ys[1])}/{S(ys[0])}), {S(v)})"])


@C.kind("modelling", 2, [("A sample has a mass of $160$ grams and loses half of its mass every $8$ days", "the mass in grams", "M", "days", 160, Q(1, 2), 8), ("A culture starts with $200$ cells and the number of cells triples every $5$ hours", "the number of cells", "N", "hours", 200, 3, 5), ("A machine is worth $5000$ dollars and loses $20\\%$ of its value every $3$ years", "the value in dollars", "V", "years", 5000, Q(4, 5), 3)])
def _(story, what, L, unit, a, b, k):
    g = lambda q, e: f"${L}(t) = {a}({n(q)})^{{{e}}}$"
    third = (g(1 - b, f"t/{k}"), "kept-lost") if b == Q(4, 5) else (g(b, "t"), "period-lost")
    return E(f"{story}. Write {what} after $t$ {unit} in the form ${L}(t) = a(b)^{{t/k}}$, with numbers for $a$, $b$ and $k$.", g(b, f"t/{k}"),
             [(g(b, f"{k}t"), "period-times"), third, (g(Q(3, 2) if b != Q(4, 5) else Q(6, 5), f"t/{k}"), "kept-lost", f"With this base the quantity would not change in the way the story says. Test it at $t = {k}$."), (g(b, f"t - {k}"), "arith", "The time is divided by the length of one period.")],
             f"The start is $a = {a}$. In ${k}$ {unit} the quantity is multiplied by $b = {n(b)}$, so the exponent must be $1$ when $t = {k}$. This gives ${L}(t) = {a}({n(b)})^{{t/{k}}}$.",
             f"What must the exponent be when $t = {k}$?", [f"Eq(({a}*({S(b)})**(x/{k})).subs(x, {k}), {S(a * b)})", f"Eq(({a}*({S(b)})**(x/{k})).subs(x, {2 * k}), {S(a * b * b)})"])


@C.kind("find-the-mistake", 2, [(3, 400, "Nora"), (4, 250, "Emil"), (5, 600, "Aisha")])
def _(k, a, who):
    return E(f"A culture of ${a}$ bacteria doubles every ${k}$ hours. {who} writes $P(t) = {a}(2)^{{{k}t}}$, where $t$ is the time in hours. According to this incorrect formula, how many minutes does one doubling take?", m(60 // k),
             [(m(60 * k), "period-times", "That is the true doubling time. The incorrect formula doubles much faster."), (m(k), "halfway", f"The formula gives ${k}$ doublings in each hour. How long is one of them?"), (m(60), "arith", f"In $60$ minutes the exponent ${k}t$ goes up by ${k}$, not by $1$."), (m(Q(120, k)), "half")],
             f"One doubling needs the exponent ${k}t$ to increase by $1$, so $t = \\frac{{1}}{{{k}}}$ hour, which is ${60 // k}$ minutes. The correct exponent is $\\frac{{t}}{{{k}}}$.",
             f"By how much must $t$ increase for ${k}t$ to increase by $1$?", [f"Eq(solve({k}*x-1, x)[0]*60, {60 // k})"])


@C.kind("conceptual", 2, [("A cup of tea", 22, 68, "0.93"), ("A bowl of soup", 18, 60, "0.95"), ("An iron pan", 25, 150, "0.9")])
def _(what, r, d, b):
    return E(f"{what} is left to cool in a room. Its temperature after $t$ minutes is $T(t) = {r} + {d}({b})^t$ degrees Celsius. What was its temperature at the start, in degrees Celsius?", m(r + d),
             [(m(d), "halfway", f"At $t = 0$ the power is $1$, but the ${r}$ is still added."), (m(r), "arith", "That is the temperature it slowly approaches, the temperature of the room."), (m(r + Q(d) * Q(b)), "arith", "That is the temperature after $1$ minute."), (m(d - r), "sign")],
             f"$({b})^0 = 1$, so $T(0) = {r} + {d} = {r + d}$. The number ${r}$ is the room temperature, which $T(t)$ approaches as the power gets close to $0$.",
             "Put $t = 0$ into the whole formula.", [f"Eq(({r}+{d}*Rational('{b}')**x).subs(x, 0), {r + d})"])


@C.kind("compare", 2, [(1000, 500, 50, 7), (300, 100, 30, 5), (2000, 100, 10, 9)])
def _(a, d, b, w):
    fA, fB = (lambda t: a + d * t), (lambda t: b * 2 ** t)
    assert fB(w) > fA(w) and fB(w - 1) <= fA(w - 1)
    return E(f"Channel A has ${a}$ followers and gains ${d}$ each week. Channel B has ${b}$ followers and doubles its number each week. After how many whole weeks does Channel B first have more followers than Channel A?", m(w),
             [(m(w - 1), "ends", f"After ${w - 1}$ weeks Channel A is still ahead: ${big(fA(w - 1))}$ against ${big(fB(w - 1))}$."), (m(w + 1), "ends", "Channel B is ahead one week earlier than that."), (m(w - 2), "ends", f"After ${w - 2}$ weeks Channel A is still ahead."), (m(Q(a, b)), "arith", "That compares only the starting numbers.")],
             f"A has ${a} + {d}t$ and B has ${b}(2)^t$. After ${w - 1}$ weeks: ${big(fA(w - 1))}$ and ${big(fB(w - 1))}$. After ${w}$ weeks: ${big(fA(w))}$ and ${big(fB(w))}$. On a graph, look for the point where the curve passes the line.",
             "Write a formula for each channel and make a table, or graph both.", [f"{b}*2**{w} > {a}+{d}*{w}", f"{b}*2**{w - 1} <= {a}+{d}*{w - 1}"])


# ---------------------------------------------------------------- D
D = Part("D", 3, "Rewriting exponential functions", "Change the exponent or the base without changing the function.",
         "Rewrite an exponential function to show the factor for another unit of time.",
         "$b^{t/k} = \\left(b^{1/k}\\right)^t$ and $b^{x+n} = b^n \\cdot b^x$.")


@D.kind("direct", 2, [("1.44", 2, 20, 1, 500, "A town's population"), ("0.81", 2, 10, -1, 8000, "The value of a van in dollars"), ("3.375", 3, 50, 1, 40, "The number of users of an app")])
def _(b, k, p, s, a, what):
    B_ = Q(b)
    r = 1 + Q(s * p, 100)
    w = "increase" if s > 0 else "decrease"
    pk = abs(B_ - 1) * 100
    return E(f"{what} after $t$ years is modelled by $N(t) = {a}({b})^{{t/{k}}}$. By what percent does it {w} each year?", pc(p),
             [(pc(pk), "period-lost", f"That is the change in ${k}$ years."), (pc(pk / k if (100 * pk / k).q == 1 else r1(pk / k)), "arith", f"The yearly factor is not found by dividing the change by ${k}$. Take a root of the base."), (pc(100 * r), "kept-lost", "That is the value after one year as a percent of the value before it. The question asks only for the change."), (pc(B_ * 100), "kept-lost"), (pc(2 * p + 1), "arith")],
             f"$({b})^{{t/{k}}} = \\left({b}^{{1/{k}}}\\right)^t = ({n(r)})^t$, because ${n(r)}^{k} = {b}$. A yearly factor of ${n(r)}$ is {'an' if s > 0 else 'a'} {w} of ${p}\\%$.",
             f"What number, raised to the power ${k}$, gives ${b}$?", [f"Eq(Rational('{b}')**Rational(1,{k}), 1+Rational({s * p},100))"])


@D.kind("reverse", 2, [("years", "m", "months", 12, 300, "2", 5, "the number of birds on an island"), ("hours", "m", "minutes", 60, 45, "3", 2, "the number of cells in a dish"), ("days", "h", "hours", 24, 80, "0.5", 3, "the mass in grams of a substance")])
def _(big_, v, small, c, a, b, k, what):
    g = lambda e: f"$N = {a}({b})^{{{e}}}$"
    return E(f"The formula $N = {a}({b})^{{t/{k}}}$ gives $N$, {what}, after $t$ {big_}. Write a formula for $N$ after ${v}$ {small}.", g(f"{v}/{c * k}"),
             [(g(f"{c}{v}/{k}"), "period-times", f"One {small[:-1]} is only $\\frac{{1}}{{{c}}}$ of one {big_[:-1]}. Divide by ${c}$, do not multiply."), (g(f"{v}/{k}"), "unchanged", f"The exponent still treats ${v}$ as a number of {big_}."), (g(f"{c * k}{v}"), "period-times"), (g(f"{v}/{c}"), "arith", f"The ${k}$ was lost.")],
             f"${v}$ {small} is $t = \\frac{{{v}}}{{{c}}}$ {big_}. So the exponent is $\\frac{{{v}}}{{{c}}} \\div {k} = \\frac{{{v}}}{{{c * k}}}$.",
             f"Write $t$ in terms of ${v}$ first.", [f"Eq((x/{c})/{k}, x/{c * k})"])


@D.kind("conceptual", 2, [(4, "1.03", 3, 800), (2, "1.05", 5, 1200), (6, "1.01", 1, 3000)])
def _(k, b, p, a):
    return E(f"The number of subscribers of a magazine after $t$ years is modelled by $A(t) = {a}({b})^{{{k}t}}$. This number increases by ${p}\\%$ every $n$ months. What is the value of $n$?", m(12 // k),
             [(m(12 * k), "period-times", f"The exponent ${k}t$ grows faster than $t$, so the time is shorter than a year."), (m(k), "halfway", f"That is how many times a year the number increases by ${p}\\%$."), (m(12), "arith", f"In $12$ months the exponent goes up by ${k}$, not by $1$."), (m(Q(24, k)), "half")],
             f"The number is multiplied by ${b}$ when ${k}t$ goes up by $1$, so $t$ goes up by $\\frac{{1}}{{{k}}}$ of a year. That is ${12 // k}$ months.",
             f"How long does it take for ${k}t$ to increase by $1$?", [f"Eq(solve({k}*x-1, x)[0]*12, {12 // k})", f"Eq(Rational('{b}'), 1+Rational({p},100))"])


@D.kind("direct", 2, [(3, 2, 1, 4), (2, 3, 2, 1), (40, 2, 1, -3)])
def _(a, b, c, d):
    A_, B_ = a * Q(b) ** d, b ** c
    e = f"{'' if c == 1 else c}x {sg(d)}"
    g = lambda u, v: f"$f(x) = {n(u)}({n(v)})^x$"
    return E(f"The function $f$ is defined by $f(x) = {a}({b})^{{{e}}}$. Write $f(x)$ in the form $f(x) = a(b)^x$.", g(A_, B_),
             [(g(a, Q(b) ** (c + d)), "arith", "The number added in the exponent does not change the base. It gives a separate factor."), (g(a * b * d, B_), "arith", f"The factor is ${b}^{{{d}}}$, not ${b} \\cdot {par(d)}$."), (g(a + Q(b) ** d, B_), "added-not-multiplied", "A sum in the exponent means a product of powers, not a sum."), (g(a, B_), "forgot-a", "The number added in the exponent cannot just be left out.")],
             f"${a}({b})^{{{e}}} = {a} \\cdot {b}^{{{d}}} \\cdot {b if c == 1 else f'({b}^{c})'}^x = {n(A_)}({B_})^x$. The new form shows the value at $x = 0$, which is ${n(A_)}$.",
             "Split the power: $b^{m+n} = b^m \\cdot b^n$.", [f"Eq(({a}*Rational({b})**({c}*x+({d}))).subs(x, 0), {A_})", f"Eq(({a}*Rational({b})**({c}*x+({d}))).subs(x, 2), {A_ * B_ ** 2})"])


@D.kind("multi-step", 3, [(3200, 50, 5, "hours"), (800, 50, 6, "days"), (2560, 10, 2, "years")])
def _(a, b, k, unit):
    r = Q(a, b)
    s = 0
    while 2 ** s < r:
        s += 1
    assert 2 ** s == r and s % 2 == 0
    t = s // 2 * k
    return E(f"Colony A has ${a}$ insects and halves every ${k}$ {unit}. Colony B has ${b}$ insects and doubles every ${k}$ {unit}. After how many {unit} do the two colonies have the same number of insects?", m(t),
             [(m(s * k), "half", "That is the time for one colony alone to cover the whole difference. Both colonies are changing."), (m(s // 2), "period-lost", f"That is the number of periods. Each period lasts ${k}$ {unit}."), (m(s), "halfway", "That is how many doublings separate the two starting numbers."), (m(t + k), "ends", "By this time Colony B already has more insects.")],
             f"After $n$ periods: ${a} \\div 2^n = {b} \\cdot 2^n$, so $2^{{2n}} = {n(r)} = 2^{{{s}}}$ and $n = {s // 2}$. The time is ${s // 2} \\cdot {k} = {t}$ {unit}. A graph of both functions shows the same crossing point.",
             f"Let $n$ be the number of periods of ${k}$ {unit}.", [f"Eq({a}*Rational(1,2)**Rational({t},{k}), {b}*2**Rational({t},{k}))"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Zeros and graphs of polynomials", "Each different factor gives one $x$-intercept. Its power tells how the graph meets the axis.",
          "Connect factors, zeros, values and graphs of polynomial functions.",
          "Odd power: the graph crosses. Even power: the graph touches and turns back.")


@EE.kind("figure", 2, [(1, -1, 2, 0), (Q(-1, 2), 3, -1, 1), (Q(1, 2), 1, -2, 0)])
def _(a, c, t, u):
    f = lambda x: float(a) * (x - c) * (x - t) ** 2
    y = a * (u - c) * (u - t) ** 2
    g = lambda a, p, q, r=1, s=2: f"$p(x) = {co(a, fac(p, r) + fac(q, s))}$"
    return E("The graph of the cubic polynomial $p$ is shown. Two $x$-intercepts and one more point are marked. Write $p(x)$ in factored form.", g(a, c, t),
             [(g(a, c, t, 2, 1), "arith", "The squared factor belongs to the intercept where the graph touches the axis and turns back."), (g(a, -c, -t), "bracket-sign", "Each factor must be zero at its intercept. Check the signs."), (g(a, c, t, 1, 1), "repeat", "With only two factors the graph would be a parabola."), (g(-a, c, t), "sign", "The other marked point does not fit this sign.")],
             f"The graph crosses at $x = {c}$ and touches at $x = {t}$, so $p(x) = a{fac(c)}{fac(t, 2)}$. The point ${pt(u, y)}$ gives $a = {rat(a)}$.",
             "At which intercept does the graph only touch the axis?", [f"Eq({S(y)}/(({u}-({c}))*({u}-({t}))**2), {S(a)})"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 200), points=[(c, 0), (t, 0), (u, float(y))]))


@EE.kind("conceptual", 2, [("x(x^2 - 9)(x - 3)^2", "x*(x**2-9)*(x-3)**2", (-3, 0, 3), 5, "x^2 - 9 = (x - 3)(x + 3)"), ("(x^2 - 4)(x^2 + 4)(x + 2)", "(x**2-4)*(x**2+4)*(x+2)", (-2, 2), 5, "x^2 - 4 = (x - 2)(x + 2)"), ("x^2(x^2 - x - 6)(x^2 - 9)", "x**2*(x**2-x-6)*(x**2-9)", (-3, -2, 0, 3), 6, "x^2 - x - 6 = (x - 3)(x + 2)")])
def _(t, s, r, deg, h):
    k = len(r)
    more = " The factor $x^2 + 4$ is never zero." if "+ 4" in t else ""
    return E(f"The function $p$ is defined by $p(x) = {t}$. How many different $x$-intercepts does the graph of $p$ have in the $xy$-plane?", m(k),
             [(m(deg), "repeat", "That is the degree. Repeated zeros count once, and a factor may have no real zeros."), (m(k + 1), "repeat", "Factor completely and list the zeros. One of them may appear twice in your count."), (m(k - 1), "arith", "One intercept is missing. A difference of squares has two zeros."), (m(k + 2), "repeat")],
             f"${h}$, so the zeros are ${',\\ '.join(map(str, r))}$.{more} Repeated factors give the same intercept, so there are ${k}$.",
             "Factor every bracket as far as you can and list the different zeros.", [f"Eq(len(real_roots(expand({s}), multiple=False)), {k})"])


@EE.kind("figure", 3, [(1, 0, 1), (Q(3, 2), 1, -1), (2, -1, 1)])
def _(a, h, k):
    f = lambda x: float(a) * ((x - h) ** 3 - 3 * (x - h)) + k
    hi, lo = k + 2 * a, k - 2 * a
    c = int(hi - lo - 1)
    return E("The graph of the cubic polynomial $f$ is shown, with its two turning points marked. For how many integer values of $k$ does the equation $f(x) = k$ have exactly three real solutions?", m(c),
             [(m(c + 2), "ends", "At the height of a turning point the line $y = k$ meets the graph only twice."), (m(c + 1), "ends", "Neither turning point counts: there the line touches the graph and gives only two solutions."), (m(3), "arith", "That is the number of solutions, not the number of values of $k$.") if c != 3 else (m(1), "arith", "The value $k = 0$ is not the only one. Move a horizontal line up and down."), (m(2), "halfway", "That is the number of turning points.")],
             f"The horizontal line $y = k$ meets the graph three times when it is strictly between the turning points: ${rat(lo)} < k < {rat(hi)}$. There are ${c}$ integers in between.",
             "Move a horizontal line up and down the graph and count the intersections.", [f"Eq(({S(a)}*(x**3-3*x)+({k})).subs(x, 1), {lo})", f"Eq(({S(a)}*(x**3-3*x)+({k})).subs(x, -1), {hi})", f"Eq({hi}-({lo})-1, {c})"],
             fig=gr(curve(f, (-6, 6), (-6, 6), 240), points=[(h - 1, float(hi)), (h + 1, float(lo))]))


@EE.kind("multi-step", 3, [(3, -2, 1), (2, -1, 4), (-3, 1, 5)])
def _(r, u, v):
    b, c, d = -(r + u + v), r * u + r * v + u * v, -r * u * v
    f = lambda z: f"x^3 {'-' if b < 0 else '+'} {co(abs(b), 'x^2')} {z} {sg(d)}"
    q = qd(1, -(u + v), u * v)
    return E(f"The function $p$ is defined by $p(x) = {f('+ kx')}$, where $k$ is a constant. The graph of $p$ passes through ${pt(r, 0)}$. Write the other two $x$-intercepts of the graph.", X(u, v),
             [(X(-u, -v), "bracket-sign", "Each factor $x - r$ gives the zero $x = r$. Check the signs."), (X(c, d), "halfway", "These are coefficients of the polynomial. Set each factor equal to zero."), (X(u, v + 1), "arith", "Put both numbers into $p(x)$. One of them does not give $0$."), (X(-r, v), "sign")],
             f"$p({r}) = 0$ gives $k = {c}$. Dividing by ${xh(r)}$ gives $p(x) = {fac(r)}({q}) = {fac(r)}{fac(u)}{fac(v)}$. With $k$ known, a graph shows the same intercepts.",
             f"Use $p({r}) = 0$ to find $k$ first.", [f"Eq(solve(({r})**3+({b})*({r})**2+x*({r})+({d}), x)[0], {c})", f"Eq(({u})**3+({b})*({u})**2+({c})*({u})+({d}), 0)", f"Eq(({v})**3+({b})*({v})**2+({c})*({v})+({d}), 0)"])


@EE.kind("figure", 2, [((-2, 0, 1, 3, 5), (5, -1, -4, 2, 6)), ((-3, -1, 2, 4, 6), (4, -2, 3, 1, -5)), ((-4, -2, 0, 1, 3), (-3, 2, -1, 5, -2))])
def _(xs, ys):
    ch = [(xs[i], xs[i + 1]) for i in range(4) if ys[i] * ys[i + 1] < 0]
    k = len(ch)
    neg = sum(y < 0 for y in ys)
    return E(f"The table gives some values of the polynomial function $p$. What is the least possible number of $x$-intercepts of the graph of $p$?{tab(xs, ys, '$p(x)$')}", m(k),
             [(m(0), "arith", "No value in the table is $0$, but the graph has no breaks. It must cross the axis to change sign."), (m(k + 1), "ends", "There may be more intercepts, but the question asks for the least number that is certain."), (m(k - 1), "arith", "One change of sign was missed."), (m(5), "arith", "That is the number of points in the table.")],
             f"The sign of $p(x)$ changes between {', '.join(f'${a}$ and ${b}$' for a, b in ch[:-1])}, and between ${ch[-1][0]}$ and ${ch[-1][1]}$. Each change needs an intercept, so there are at least ${k}$.".replace(", and between", " and between" if k == 2 else ", and between"),
             "The graph of a polynomial has no breaks. What happens between a positive and a negative value?", ["Eq(" + "+".join(f"(1-sign({ys[i]})*sign({ys[i + 1]}))/2" for i in range(4)) + f", {k})"])


# ---------------------------------------------------------------- F
FF = Part("F", 2, "Rational, radical and absolute value functions", "Find where the function is defined, where it is zero and where its graph starts or turns.",
          "Read constants, missing points and restrictions of rational, radical and absolute value functions.",
          "A fraction is zero when only its numerator is zero, and is not defined when its denominator is zero.")


@FF.kind("figure", 2, [(3, -1, 22), (-2, 1, 38), (5, -2, 44)])
def _(a, b, u):
    f = lambda x: (x + a) ** 0.5 + b if x + a >= 0 else None
    s = int((u + a) ** 0.5)
    assert s * s == u + a
    path = [(-a + (6 + a) * (i / 60) ** 2, (6 + a) ** 0.5 * i / 60 + b) for i in range(61)]
    ps = [(-a + j * j, j + b) for j in range(0, 4) if -a + j * j <= 6]
    return E(f"The graph shows $f(x) = \\sqrt{{x + a}} + b$, where $a$ and $b$ are constants. What is the value of $f({u})$?", m(s + b),
             [(m(s), "halfway", "The number added after the root was forgotten."), (m(s - b), "sign", f"The graph starts at the height ${b}$. Check the sign of $b$."), (m(u + a + b), "root-forgot"), (m(s + b + 2), "arith")],
             f"The graph starts at ${pt(-a, b)}$, so $x + a = 0$ at $x = {-a}$, which gives $a = {a}$ and $b = {b}$. Then $f({u}) = \\sqrt{{{u + a}}} {sg(b)} = {s + b}$.",
             "What is under the root at the point where the graph starts?", [f"Eq(sqrt({u}+({a}))+({b}), {s + b})", f"Eq(sqrt({ps[1][0]}+({a}))+({b}), {ps[1][1]})"],
             fig=plane(x=(-6, 6), y=(-5, 5), paths=[path], points=ps[:3]))


@FF.kind("direct", 2, [(1, 3, 2), (1, -4, -2), (2, 2, -1)])
def _(a, h, c):
    b = c  # the numerator is (x - h)(ax + b)
    N = qd(a, b - a * h, -b * h)
    y = a * h + b
    return E(f"The graph of $f(x) = \\frac{{{N}}}{{{xh(h)}}}$ in the $xy$-plane is a straight line with one point missing. What are the coordinates of the missing point?", f"${pt(h, y)}$",
             [(f"${pt(h, 0)}$", "arith", "The factor is cancelled, so the height at the gap is not $0$. Use the line."), (f"${pt(-h, -a * h + b)}$", "sign", "The gap is where the denominator is zero. Check the sign."), (f"${pt(Q(-b, a), 0)}$", "arith", "That is where the line crosses the $x$-axis. The graph is not broken there."), (f"${pt(y, h)}$", "arith", "The two coordinates are swapped.")],
             f"${N} = {fac(h)}({lin(a, b)})$, so $f(x) = {lin(a, b)}$ for every $x$ except ${h}$. The line has height ${y}$ there, so the missing point is ${pt(h, y)}$.",
             "Factor the numerator and cancel.", [f"Eq(limit(({a}*x**2+({b - a * h})*x+({-b * h}))/(x-({h})), x, {h}), {y})"])


@FF.kind("reverse", 3, [("x + 5", "x^2 + kx + 16", 8, "k^2 - 4 \\cdot 16 = 0", "k**2-64", (4, 16, 64)), ("x - 3", "x^2 - kx + 25", 10, "k^2 - 4 \\cdot 25 = 0", "k**2-100", (5, 25, 50)), ("2x + 1", "x^2 + 6x + k", 9, "36 - 4k = 0", "36-4*k", (36, 3, 6))])
def _(N, D_, k, eq, s, w):
    pos = ", where $k$ is a positive constant" if k != 9 else ", where $k$ is a constant"
    return E(f"The function $f$ is defined by $f(x) = \\frac{{{N}}}{{{D_}}}${pos}. There is exactly one real number $x$ for which $f(x)$ is not defined. What is the value of $k$?", m(k),
             [(m(w[0]), "half", "Put this value in and check whether the denominator is a perfect square."), (m(w[1]), "arith", "Put this value in and count the zeros of the denominator."), (m(w[2]), "root-forgot", "Set the discriminant of the denominator equal to zero and check the last step.")],
             f"The denominator must have exactly one zero, so its discriminant is $0$: ${eq}$. This gives $k = {k}$, and the denominator is a perfect square.",
             "How many zeros must the denominator have?", [f"Eq(({s}).subs(k, {k}), 0)"])


@FF.kind("modelling", 2, [("T-shirts", 240, 8, 12), ("notebooks", 120, 5, 8), ("mugs", 520, 8, 13)])
def _(what, s, c, v):
    x = Q(s, v - c)
    assert x.q == 1
    return E(f"A print shop charges ${s}$ dollars to prepare a design and ${c}$ dollars for each item. The average cost per item for $x$ {what} is $A(x) = \\frac{{{s} + {c}x}}{{x}}$ dollars. For how many {what} is the average cost ${v}$ dollars?", m(x),
             [(m(Q(s, v)), "arith", f"This spreads only the ${s}$ dollars. Each item also costs ${c}$ dollars."), (m(Q(s, c)), "arith", f"With this number the average is ${2 * c}$ dollars."), (m(2 * x), "half", f"With this number each item carries only half of the ${v - c}$ dollars that are needed."), (m(v - c), "halfway", f"That is the part of the ${s}$ dollars that each item must carry.")],
             f"$A(x) = {c} + \\frac{{{s}}}{{x}}$. For an average of ${v}$ each item carries ${v} - {c} = {v - c}$ dollars of the ${s}$, so $x = \\frac{{{s}}}{{{v - c}}} = {x}$.",
             "Split the fraction into two parts.", [f"Eq(solve(({s}+{c}*x)/x-{v}, x)[0], {x})"])


@FF.kind("reverse", 2, [(2, 1, 9, 11), (3, -4, 2, 10), (-1, 2, 12, 4)])
def _(a, p, q, v):
    h = Q(p + q, 2)
    k = v - a * abs(p - h)
    w = "least" if a > 0 else "greatest"
    return E(f"The function $f$ is defined by $f(x) = {co(a, '|x - h|')} + k$, where $h$ and $k$ are constants. If $f({p}) = f({q}) = {v}$, what is the {w} value of $f(x)$?", m(k),
             [(m(h), "x-for-value"), (m(v), "ends", f"This value is reached at two inputs, so it is not the {w} one."), (m(v - abs(p - h)), *(("forgot-a", "The factor in front of the absolute value was left out.") if abs(a) != 1 else ("sign",))), (m(v - a * (q - p)), "half", "Use the distance to the middle, not the whole distance."), (m(v + a * abs(p - h)), "sign")],
             f"The graph is symmetric about $x = h$, so $h = \\frac{{{p} + {q}}}{{2}} = {n(h)}$. Then ${v} = {co(a, f'|{p} {sg(-h)}|')} + k$ gives $k = {n(k)}$, the {w} value.",
             "The graph is a V, or a V upside down, with a vertical line of symmetry. Where is that line?", [f"Eq({v}-({a})*Abs({p}-Rational({p}+({q}),2)), {k})"])


@FF.kind("figure", 3, [(4, 1, 2, 3, 41), (-6, -1, 1, 2, 29), (2, 3, -2, 4, 23)])
def _(a, h, k, u, z):
    f = lambda x: a / (x - h) + k
    v = Q(a, z - h) + k
    y = Q(a, u - h) + k
    ps = curve(f, (-6, h - 0.02), (-6, 6), 300) + curve(f, (h + 0.02, 6), (-6, 6), 300)
    return E(f"The graph shows $f(x) = \\frac{{a}}{{x - h}} + k$, where $a$, $h$ and $k$ are constants. The dashed lines are its asymptotes, and one point is marked. What is the value of $f({z})$?", m(v),
             [(m(k), "arith", f"The graph gets close to ${k}$ but never reaches it."), (m(Q(a, z - h)), "halfway", "The number $k$ was not added."), (m(-Q(a, z - h) + k), "sign"), (m(k + 1), "arith", "The fraction is close to $0$ for a large $x$, not close to $1$.")],
             f"The asymptotes are $x = {h}$ and $y = {k}$, so $h = {h}$ and $k = {k}$. The point ${pt(u, y)}$ gives $a = ({rat(y)} - {par(k)})({u} - {par(h)}) = {a}$. Then $f({z}) = {n(Q(a, z - h))} {sg(k)} = {n(v)}$.",
             "Each dashed line gives one constant. The marked point gives the third.", [f"Eq((({S(y)})-({k}))*({u}-({h}))/({z}-({h}))+({k}), {S(v)})"],
             fig=gr(ps, points=[(u, float(y))], verticals=[dict(x=h, dashed=True)], lines=[(0, k, None, True)]))


# ---------------------------------------------------------------- G
G = Part("G", 2, "Moving and stretching graphs", "Outside the bracket the change is in $y$. Inside the bracket it is in $x$, the opposite way.",
         "Follow points, formulas and greatest or least values through shifts, stretches and reflections.",
         "$f(x - h) + k$ moves the graph $h$ to the right and $k$ up.")


def ip(p, x):
    for (a, b), (c, d) in zip(p, p[1:]):
        if a <= x <= c:
            return b + Q((d - b) * (x - a), c - a)
    raise AssertionError(x)


@G.kind("figure", 2, [([(-5, -2), (-2, 4), (2, 0), (5, 3)], 3, 2, 1), ([(-5, 4), (-1, -4), (2, 5), (5, 2)], -2, -3, 3), ([(-6, 1), (-3, -5), (1, 3), (6, -2)], 4, -1, 5)])
def _(p, h, k, u):
    v = ip(p, u - h)
    o = ip(p, u + h) if -5 <= u + h <= 5 else ip(p, u)
    assert Q(v).q == 1
    f = [[(float(a), float(b)) for a, b in p]]
    return E(f"The graph of $f$ is shown. The function $g$ is defined by $g(x) = f({xh(h)}) {sg(k)}$. What is the value of $g({u})$?", m(v + k),
             [(m(v), "halfway", f"That is $f({u - h})$. The change outside the bracket was left out."), (m(o + k), "shift-inside", f"The input for $f$ must be ${u} {sg(-h)}$."), (m(ip(p, u) + k), "unchanged", f"This uses $f({u})$. The input for $f$ is ${u} {sg(-h)}$."), (m(v - k), "sign"), (m(v + k + 2), "arith")],
             f"$g({u}) = f({u} {sg(-h)}) {sg(k)} = f({u - h}) {sg(k)}$. The graph gives $f({u - h}) = {v}$, so $g({u}) = {v + k}$.",
             f"What number goes into $f$ when $x = {u}$?", [f"Eq(interpolate([{','.join(f'({a},{b})' for a, b in next((s for s in zip(p, p[1:]) if s[0][0] <= u - h <= s[1][0])))}], x).subs(x, {u}-({h})) + ({k}), {v + k})"],
             fig=gr(f, points=p))


@G.kind("figure", 3, [((-3, -1), (1, 2), Q(1, 1)), ((2, 3), (-3, -2), -1), ((-2, -4), (3, -1), Q(1, 2))])
def _(f_, g_, a):
    h, k = g_[0] - f_[0], g_[1] - f_[1]
    c = lambda v: curve(lambda x: float(a) * (x - v[0]) ** 2 + v[1], (-6, 6), (-6, 6), 200)
    return E("Two congruent parabolas are shown. The graph of $f$ has vertex $A$ and the graph of $g$ has vertex $B$. If $g(x) = f(x + p) + q$, where $p$ and $q$ are constants, write the ordered pair $(p,\\ q)$.", f"${pt(-h, k)}$",
             [(f"${pt(h, k)}$", "shift-inside"), (f"${pt(-h, -k)}$", "sign", "The change outside the bracket goes the way its sign says."), (f"${pt(h, -k)}$", "shift-inside", "That moves the graph of $g$ onto the graph of $f$."), (f"${pt(*g_)}$", "halfway", "Those are the coordinates of $B$. Compare them with $A$.")],
             f"From $A{pt(*f_)}$ to $B{pt(*g_)}$ the graph moves ${abs(h)}$ to the {'right' if h > 0 else 'left'} and ${abs(k)}$ {'up' if k > 0 else 'down'}. So $g(x) = f({xh(h)}) {sg(k)}$, which means $p = {-h}$ and $q = {k}$.",
             "Find how far and in which direction the vertex moves.", [f"Eq({f_[0]}-({g_[0]}), {-h})", f"Eq(({S(a)}*(x+({-h})-({f_[0]}))**2+({f_[1]})+({k})).subs(x, {g_[0]}), {g_[1]})"],
             fig=gr(c(f_), c(g_), points=[(*f_, "A"), (*g_, "B")]))


@G.kind("direct", 2, [(-4, 1, 3), (6, -5, -2), (-2, 4, 5)])
def _(b, c, h):
    B_, C_ = b - 2 * h, h * h - b * h + c
    return E(f"The function $f$ is defined by $f(x) = {qd(1, b, c)}$, and $g(x) = f({xh(h)})$. Write $g(x)$ in the form $g(x) = x^2 + bx + c$.", f"$g(x) = {qd(1, B_, C_)}$",
             [(f"$g(x) = {qd(1, b + 2 * h, h * h + b * h + c)}$", "shift-inside", f"This is the expansion of $f(x {sg(h)})$."), (f"$g(x) = {qd(1, b, c - h)}$", "arith", f"This is $f(x) {sg(-h)}$. The shift must go inside, in place of $x$."), (f"$g(x) = {qd(1, b - 2 * h, h * h + c)}$", "one-condition", f"The term ${co(b, 'x')}$ also contains $x$. Replace that $x$ too."), (f"$g(x) = {qd(1, B_, C_ + 2)}$", "arith")],
             f"$g(x) = ({xh(h)})^2 {'-' if b < 0 else '+'} {abs(b)}({xh(h)}) {sg(c)} = {qd(1, B_, C_)}$.",
             f"Write ${xh(h)}$ in place of every $x$ in $f(x)$.", [f"Eq(expand((x-({h}))**2+({b})*(x-({h}))+({c})), x**2+({B_})*x+({C_}))"])


@G.kind("reverse", 2, [(2, 3, 0, -4, 5), (-1, 1, 6, 0, 4), (4, 2, -3, 1, 1)])
def _(s, a, b, c, u):
    f = lambda x: a * x * x + b * x + c
    x = u - s
    return E(f"For every real number $x$, $f(x {sg(s)}) = {qd(a, b, c)}$. What is the value of $f({u})$?", m(f(x)),
             [(m(f(u)), "unchanged", f"Putting $x = {u}$ into the right side gives $f({u + s})$, not $f({u})$."), (m(f(u + s)), "shift-inside", f"The expression in the bracket must equal ${u}$. Solve $x {sg(s)} = {u}$."), (m(x), "halfway", f"That is the $x$ that makes the bracket ${u}$."), (m(f(x) + s), "arith"), (m(-f(x)), "sign")],
             f"$x {sg(s)} = {u}$ when $x = {x}$. Put $x = {x}$ into the right side: $f({u}) = {f(x)}$.",
             f"For what $x$ is the expression in the bracket equal to ${u}$?", [f"Eq(({a}*x**2+({b})*x+({c})).subs(x, solve(x+({s})-({u}), x)[0]), {f(x)})"])


@G.kind("conceptual", 3, [(6, -1, -2, 3, "greatest"), (4, -3, -3, 1, "greatest"), (5, -2, -4, 7, "least")])
def _(M, mi, a, k, w):
    r = a * mi + k if w == "greatest" else a * M + k
    o = a * M + k if w == "greatest" else a * mi + k
    return E(f"The least value of the function $f$ is ${mi}$ and its greatest value is ${M}$. The function $g$ is defined by $g(x) = {a}f(x) + {k}$. What is the {w} value of $g(x)$?", m(r),
             [(m(o), "sign", f"Multiplying by the negative number ${a}$ reverses the order, so this is the {'least' if w == 'greatest' else 'greatest'} value of $g$."), (m(r - k), "halfway", f"The ${k}$ was not added."), (m(-a * (M if w == "greatest" else mi) + k), "sign"), (m(a * ((mi if w == 'greatest' else M) + k)), "arith", f"The ${k}$ is added after the multiplication.")],
             f"Multiplying by ${a}$ turns the {'least' if w == 'greatest' else 'greatest'} value of $f$ into the {w} value of $g$: ${a} \\cdot {par(mi if w == 'greatest' else M)} + {k} = {r}$.",
             "What does a negative factor do to the order of two numbers?", [f"Eq({'Max' if w == 'greatest' else 'Min'}(({a})*({mi})+{k}, ({a})*({M})+{k}), {r})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, "Conditions on the constants", "Turn each condition into an equation or an inequality for the constants.",
         "Work back from a condition on the graph to the constants of the function.",
         "One $x$-intercept means the vertex is on the $x$-axis. Equal values mean equal distances from the axis of symmetry.")


@H.kind("reverse", 3, [(1, 3, 11), (1, -2, 8), (2, 1, 7)])
def _(a, p, q):
    h = Q(p + q, 2)
    k = a * Q(q - p, 2) ** 2
    return E(f"The function $f$ is defined by $f(x) = {co(a, fac(p) + fac(q))} + k$, where $k$ is a constant. The graph of $y = f(x)$ meets the $x$-axis at exactly one point. What is the value of $k$?", m(k),
             [(m(-k), "sign", "That is the least value before $k$ is added. The number $k$ must bring it up to $0$."), (m(h), "x-for-value", "That is the $x$-coordinate of the vertex."), (m(0), "one-condition", "With $k = 0$ the graph has two $x$-intercepts."), (m(Q(q - p, 2)), "root-forgot", "That is the distance from the vertex to each zero of the product. It must be squared."), (m(a * p * q), "y-intercept")],
             f"The product has zeros ${p}$ and ${q}$, so the vertex is at $x = {n(h)}$, where the product is ${n(-k)}$. The vertex must be on the $x$-axis, so $k = {n(k)}$.",
             "Where is the vertex of a parabola with only one $x$-intercept?", [f"Eq(discriminant({a}*(x-({p}))*(x-({q}))+{S(k)}, x), 0)"])


@H.kind("conceptual", 3, [(4, -9, "least"), (3, -20, "least"), (2, 5, "greatest")])
def _(h, k, w):
    a = 1 if w == "least" else -1
    c = a * h * h + k
    return E(f"The graph of $y = ax^2 + bx + c$ has vertex ${pt(h, k)}$ and two $x$-intercepts. The numbers $a$, $b$ and $c$ are integers. What is the {w} possible value of $c$?", m(c),
             [(m(k), "one-condition", "That would need $a = 0$, and then the graph is not a parabola."), (m(2 * a * h * h + k), "ends", f"Another allowed value of $a$ gives a {'smaller' if w == 'least' else 'larger'} $c$."), (m(-a * h * h + k), "sign", "With this sign of $a$ the graph has no $x$-intercepts."), (m(c + a), "ends", "The value of $c$ depends on $a$, and $a$ is an integer.")],
             f"$y = a(x - {h})^2 {sg(k)}$, so $c = {h * h}a {sg(k)}$. The vertex is {'below' if k < 0 else 'above'} the axis and there are two intercepts, so $a$ is {'positive' if a > 0 else 'negative'}. The best integer is $a = {a}$, which gives $c = {c}$.",
             "Write $c$ in terms of $a$. What do two $x$-intercepts say about the sign of $a$?", [f"Eq(expand(({a})*(x-{h})**2+({k})).subs(x, 0), {c})", f"({a})*({k}) < 0"])


@H.kind("reverse", 3, [(3, 9, 200, 2), (5, 64, 300, 3), (2, 16, 100, 4)])
def _(a, r, p, j):
    b = 1 + p // 100
    return E(f"The function $f$ is defined by $f(x) = {a}(b)^x$, where $b$ is a positive constant. For every $x$, $f(x + {j}) = {r}f(x)$. By what percent does $f(x)$ increase each time $x$ increases by $1$?", pc(p),
             [(pc(b * 100), "kept-lost", f"The value is multiplied by ${b}$. The increase is what is added to the original $100\\%$."), (pc((r - 1) * 100), "period-lost", f"That is the increase when $x$ increases by ${j}$."), (pc(Q(r * 100, j) if r % j == 0 else r1(Q(r * 100, j))), "arith", "The factor for one step is a root, not a quotient."), (pc(b), "arith", f"That is the factor. Multiplying by ${b}$ is a much larger percent increase.")],
             f"$f(x + {j}) = b^{j} \\cdot f(x)$, so $b^{j} = {r}$ and $b = {b}$. Multiplying by ${b}$ adds ${b - 1}$ times the original value, which is ${p}\\%$.",
             f"Show that $f(x + {j})$ equals $b^{j}$ times $f(x)$.", [f"Eq((root({r}, {j})-1)*100, {p})"])


@H.kind("reverse", 3, [(5, -18, 6), (-2, 8, 4), (3, -8, 8)])
def _(h, k, d):
    r = Q(d, 2)
    a = -Q(k) / r ** 2
    return E(f"The graph of $y = ax^2 + bx + c$ has vertex ${pt(h, k)}$. The distance between its two $x$-intercepts is ${d}$. What is the value of $a$?", m(a),
             [(m(-a), "sign", "With this sign the graph would not meet the $x$-axis."), (m(-Q(k, d * d)), "half", "Each intercept is half of the distance away from the axis of symmetry."), (m(-Q(k) / r), "arith", "The distance from the axis of symmetry must be squared."), (m(-Q(k, d)), "arith")],
             f"The intercepts are ${n(r)}$ on each side of $x = {h}$. In $y = a({xh(h)})^2 {sg(k)}$ this gives $0 = {n(r * r)}a {sg(k)}$, so $a = {rat(a)}$.",
             "How far is each intercept from the axis of symmetry?", [f"Eq({S(a)}*Rational({d},2)**2+({k}), 0)"])


@H.kind("conceptual", 3, [("If $c < 0$, the graph of $y = x^2 + bx + c$ has two $x$-intercepts", "Always", "The parabola opens upward and passes through $(0,\\ c)$, below the $x$-axis. It must cross the axis on both sides of that point.", "Where is the point with $x = 0$?"),
                           ("If $f$ is a quadratic function and $f(1) = f(7)$, then the least value of $f(x)$ is at $x = 4$", "Sometimes", "The axis of symmetry is $x = 4$. If the parabola opens upward, the least value is there. If it opens downward, the greatest value is there.", "Think about both directions in which a parabola can open."),
                           ("If $a > 0$ and $b > 1$, the graph of $y = a(b)^x + 5$ crosses the $x$-axis", "Never", "$a(b)^x$ is always positive, so $y$ is always greater than $5$.", "Can $a(b)^x$ be negative?")])
def _(s, r, why, hint):
    w = [(f"{x} true", "case") for x in ("Always", "Sometimes", "Never") if x != r] + [("Only true for whole numbers", "case", "The kind of number does not matter here.")]
    return E(f"Is this statement always true, sometimes true or never true? “{s}.”", f"{r} true", w, why, hint, None)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Look for the structure before you calculate.",
         "Combine structure, symmetry and conditions in functions with unknown constants.",
         "Name the hidden quadratic, or the hidden constant, and write the conditions for it.")


@Z.kind("multi-step", 4, [(6,), (10,), (8,)])
def _(s):
    r = Q(s * s, 4)
    return E(f"The function $f$ is defined by $f(x) = x^2 - 2kx + {s}k$, where $k$ is a constant. The least value of $f(x)$ depends on $k$. What is the greatest possible value of this least value?", m(r),
             [(m(Q(s, 2)), "x-for-value", "That is the best value of $k$, not the least value of $f(x)$."), (m(s), "arith", f"Write the least value as an expression in $k$. It is not ${s}$."), (m(s * s), "half", f"Put the best value of $k$ into ${s}k - k^2$ again."), (m(Q(s * s, 2)), "half")],
             f"$f(x) = (x - k)^2 + {s}k - k^2$, so the least value is ${s}k - k^2$. This is a quadratic in $k$ that opens downward, with vertex at $k = {s // 2}$. Its greatest value is ${s} \\cdot {s // 2} - {s // 2}^2 = {n(r)}$.",
             "Find the least value of $f(x)$ as an expression in $k$. Then look at that expression as a new function.", [f"Eq(({s}*k-k**2).subs(k, solve(diff({s}*k-k**2, k), k)[0]), {r})", f"Eq(expand((x-k)**2+{s}*k-k**2), x**2-2*k*x+{s}*k)"])


@Z.kind("multi-step", 4, [(2, 4, 6, 11), (3, 9, 10, 30), (5, 25, 4, 1)])
def _(b, B_, p, q):
    h = p // 2
    v = q - h * h
    return E(f"The function $f$ is defined by $f(x) = {B_}^x - {p}({b})^x {sg(q)}$. What is the least value of $f(x)$?", m(v),
             [(m(h), "x-for-value", f"That is the value of ${b}^x$ at the lowest point."), (m(1 - p + q), "y-intercept"), (m(q), "arith", f"The value ${q}$ is approached far to the left, but the graph goes lower."), (m(q + h * h), "sign")],
             f"With $u = {b}^x$, ${B_}^x = u^2$ and $f(x) = u^2 - {p}u {sg(q)} = (u - {h})^2 {sg(v)}$. Since $u$ can be any positive number, $u = {h}$ is possible and the least value is ${v}$. A graph of $f$ shows the same lowest height.",
             f"Write ${B_}^x$ as $({b}^x)^2$.", [f"Eq((x**2-{p}*x+({q})).subs(x, {h}), {v})", f"Eq({b}**2, {B_})", f"{h} > 0"])


@Z.kind("multi-step", 4, [(2, 1, 2, 3, 5, 4), (1, -1, 2, 4, 7, 3), (3, -2, 0, 1, -4, 2)])
def _(a, p, q, r, v, u):
    y = a * (u - p) * (u - q) * (u - r) + v
    return E(f"A cubic polynomial $p$ has leading coefficient ${a}$, and $p({p}) = p({q}) = p({r}) = {v}$. What is the value of $p({u})$?", m(y),
             [(m(v), "unchanged", "A cubic takes the same value at most three times, so a fourth input gives another value."), (m(y - v), "halfway", f"That is $p({u}) {sg(-v)}$."), (m((y - v) // a + v), "forgot-a", "The leading coefficient was left out."), (m(-(y - v) + v), "sign")],
             f"$p(x) {sg(-v)}$ is zero at ${p}$, ${q}$ and ${r}$, so $p(x) {sg(-v)} = {co(a, fac(p) + fac(q) + fac(r))}$. At $x = {u}$ this is ${y - v}$, so $p({u}) = {y - v} {sg(v)} = {y}$.",
             f"Look at the function $p(x) {sg(-v)}$. What are its zeros?", [f"Eq(expand({a}*(x-({p}))*(x-({q}))*(x-({r}))+({v})).subs(x, {u}), {y})"])


@Z.kind("multi-step", 4, [(5, 3), (3, 2), (-1, 4)])
def _(h, d):
    ar = d ** 3
    c = h * h - d * d
    return E(f"The graph of $y = {qd(1, -2 * h, 0)} + c$, where $c$ is a constant, has two $x$-intercepts. The triangle formed by the two $x$-intercepts and the vertex has area ${ar}$. What is the value of $c$?", m(c),
             [(m(h * h - d), "root-forgot", "The depth of the vertex is the square of its distance to each intercept."), (m(h * h - 4 * d * d), "half", "Use half of the distance between the intercepts."), (m(h * h), "one-condition", "With this value the graph has only one $x$-intercept."), (m(-d * d), "halfway", "That is the $y$-coordinate of the vertex."), (m(h * h + d * d), "sign")],
             f"$y = {fac(h, 2)} + c - {h * h}$. If the intercepts are $d$ on each side of $x = {h}$, the vertex is $d^2$ below the axis. The area is $\\frac{{1}}{{2}} \\cdot 2d \\cdot d^2 = d^3 = {ar}$, so $d = {d}$ and $c = {h * h} - {d * d} = {c}$.",
             "Let $d$ be the distance from the axis of symmetry to each intercept. How deep is the vertex?", [f"Eq(Rational(1,2)*(({h}+{d})-({h}-{d}))*Abs((x**2-2*({h})*x+({c})).subs(x, {h})), {ar})", f"Eq(({h}+{d})**2-2*({h})*({h}+{d})+({c}), 0)"])


PARTS = [A, B, C, D, EE, FF, G, H, Z]
