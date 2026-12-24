# -*- coding: utf-8 -*-
"""SAT Math · Two-Variable Data.

Skill: read scatterplots, use a line or curve of best fit in the units of the
story, find residuals and say what they show, and build a linear, exponential
or quadratic model from points, a table or a graph.
What goes wrong: the data point read instead of the line, slope read upside
down, predicted minus actual, a starting value read off an axis that does not
start at zero, a linear step used for an exponential model, a prediction
trusted far outside the data.
Can do it: finds an unknown in a model from its misses, rewrites a model for
new units or a new starting year, and compares two kinds of model.
"""
from bank_kit import WHY, E, F, Part, big, curve, plane, rat, scatter, table
from sympy import Rational as Q

ENGLISH = True
UNIT, PREFIX = "two-variable-data", "sat-d2"
TITLE = "Two-Variable Data"
BLURB = "Scatterplots, lines and curves of best fit: read them, give their numbers a meaning, measure their misses and build new models."
MASTERY = {
    "skill": "Use a line or curve of best fit to predict, explain its numbers in context, and judge it by its residuals.",
    "mistakes": [
        "Reading a data point when the question asks for the prediction of the line.",
        "Taking a slope upside down or without its units.",
        "Subtracting the actual value from the predicted one to find a residual.",
        "Reading the starting value from an axis that does not begin at zero.",
        "Using equal steps for a model that grows by equal factors.",
        "Trusting a prediction far outside the data.",
    ],
    "canDo": "Find unknown constants in a model from its misses, and rewrite or compare models without losing their meaning.",
}
WHY.update({
    "point-not-line": "This is the actual value from the data. The question asks about the line.",
    "line-not-point": "This is the value on the line. Compare it with the data point.",
    "other-side": "These points are on the other side of the line.",
    "all-points": "This counts every point.",
    "axes-swapped": "The two axes were mixed up.",
    "one-more": "Count or read once more. This is one step away.",
    "read-scale": "Check how much one square is worth on the axis.",
    "slope-upside-down": "The slope is the change in $y$ divided by the change in $x$, not the other way round.",
    "one-step": "This is the change for one unit only.",
    "intercept-included": "The starting value does not affect a change between two predictions.",
    "stops-early": "This is a step on the way. Read the question again.",
    "residual-order": "A residual is the actual value minus the predicted value, in that order.",
    "sign": "A sign is the wrong way round.",
    "arith": "There is a slip in the arithmetic. Check each step.",
    "axis-start": "The horizontal axis does not start at $0$, so the left edge does not show the value at $0$.",
    "intercept-kept": "The constant has to change too.",
    "slope-kept": "The slope has to change too.",
    "slope-changed": "The slope stays the same here.",
    "wrong-way": "The conversion goes in the opposite direction.",
    "same-amount": "The model changes by the same factor, not by the same amount.",
    "same-factor": "The model changes by the same amount, not by the same factor.",
    "wrong-factor": "Check the factor for one step, and how many steps there are.",
    "one-input": "This uses only one of the conditions.",
    "too-wide": "This goes beyond the data that was collected.",
    "direction": "Think about which way the line has to turn.",
    "signed-sum": "Add the sizes of the misses. Positive and negative misses must not cancel.",
    "other-model": "This belongs to the other model.",
    "not-common": "This is not something that could drive both quantities.",
    "wrong-base": "The percent is taken of the actual value.",
    "wrong-idea": "Check this against the numbers in the problem.",
})


# --- helpers ---------------------------------------------------------------
def n_(v):
    """12/5 -> 2.4 (use inside $…$)."""
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else f"{float(v):g}" if q == 1 else rat(v)


def m(v):
    return f"${n_(v)}$"


def ws(*pairs, f=m):
    return [(f(p[0]), *p[1:]) for p in pairs]


def S(v):
    return f"Rational({Q(v).p},{Q(v).q})"


def eq(a, v):
    return f"Eq({a}, {S(v)})"


def ln(a, b, x="x"):
    """ax + b with decimals."""
    a, b = Q(a), Q(b)
    t = x if a == 1 else f"-{x}" if a == -1 else f"{n_(a)}{x}"
    return t if b == 0 else f"{t} {'-' if b < 0 else '+'} {n_(abs(b))}"


def Y(a, b, x="x", y="y"):
    return f"${y} = {ln(a, b, x)}$"


def pm(v):
    return f"{'-' if Q(v) < 0 else '+'} {n_(abs(Q(v)))}"


def br(v):
    return f"({n_(v)})" if Q(v) < 0 else n_(v)


def pt(p):
    return f"$({n_(p[0])},\\ {n_(p[1])})$"


def pts(ps):
    return ", ".join(pt(p) for p in ps)


def sc(points, x, y, xl, yl, xs, ys, lines=()):
    return scatter([(float(p[0]), float(p[1]), *p[2:]) for p in points], x, y, (xl, xl), (yl, yl), xs, ys, lines)[1]


def cx(xs):
    return "(" + "+".join(f"({S(x)})" for x in xs) + ")"


def ols(ps):
    k = len(ps)
    mx_, my = Q(sum(Q(p[0]) for p in ps)) / k, Q(sum(Q(p[1]) for p in ps)) / k
    return sum((Q(p[0]) - mx_) * (Q(p[1]) - my) for p in ps) / sum((Q(p[0]) - mx_) ** 2 for p in ps), mx_, my


def sse(ps):
    s, a, b = ols(ps)
    return sum((p[1] - b - s * (p[0] - a)) ** 2 for p in ps)

# ---------------------------------------------------------------- A
A = Part("A", 1, "Reading a scatterplot", "Each point is one observation. The line shows what the model predicts.",
         "Tell the data from the model on a graph, and read both.",
         "For an actual value, read a point. For a predicted value, go to the line. Always check what one square is worth.")


@A.kind("figure", 1, [((5, 10), ((1, 20), (2, 15), (3, 30), (4, 25), (5, 40), (6, 45), (7, 40), (8, 55), (9, 50)), "Weeks", "Height (cm)", "plants", "height", (0, 10), (0, 60), 1, 5),
                      ((-4, 48), ((1, 40), (2, 44), (3, 32), (4, 36), (5, 24), (6, 20), (7, 24), (8, 12), (9, 8), (10, 4)), "Age (years)", "Value (thousand dollars)", "used cars", "value", (0, 12), (0, 48), 1, 4),
                      ((Q(5, 2), 5), ((1, 10), (2, 5), (3, 15), (4, 20), (5, 15), (6, 25), (7, 25), (9, 30)), "Distance (km)", "Time (minutes)", "bike rides", "time", (0, 10), (0, 35), 1, 5)])
def _(l, ps, xl, yl, who, what, x, y, xs, ys):
    ab = [p for p in ps if p[1] > l[0] * p[0] + l[1]]
    be = [p for p in ps if p[1] < l[0] * p[0] + l[1]]
    assert len(ab) + len(be) == len(ps) and all(abs(p[1] - l[0] * p[0] - l[1]) >= Q(y[1], 28) for p in ps)
    a = len(ab)
    return E(f"The scatterplot shows data for ${len(ps)}$ {who} and a line of best fit. For how many of them is the actual {what} greater than the {what} predicted by the line?",
             m(a), ws((len(be), "other-side"), (len(ps), "all-points"), (a - 1, "one-more"), (a + 1, "one-more"), (a + 2, "one-more")),
             f"The actual value is greater than the prediction when the point is above the line. There are ${a}$ points above it and ${len(be)}$ below it.",
             "Where is a point when its actual value is greater than the prediction?",
             [eq("+".join(f"Piecewise((1, {p[1]} > {S(l[0])}*{p[0]}+{S(l[1])}), (0, True))" for p in ps), a)], fig=sc(ps, x, y, xl, yl, xs, ys, [l]))


@A.kind("figure", 1, [((1, 12), (2, 18), (3, 20), (4, 28), (5, 30), (6, 12), (7, 40), (8, 44)), ((2, 50), (4, 46), (6, 38), (8, 36), (10, 28), (12, 48), (14, 18), (16, 12)), ((10, 10), (15, 14), (20, 22), (25, 48), (30, 30), (35, 32), (40, 40), (45, 42))])
def _(*ps):
    ps = [tuple(p) for p in ps]
    i = min(range(len(ps)), key=lambda k: sse([q for j, q in enumerate(ps) if j != k]))  # the one point off the pattern
    o = ps[i]
    step = {8: 1, 16: 2, 45: 5}[ps[-1][0]]
    s, a, b = ols([q for q in ps if q != o])
    line = b + s * (o[0] - a)
    return E("In the scatterplot, all the points except one follow a linear pattern closely. Write the coordinates of the point that does not follow the pattern.",
             pt(o), [(pt((o[1], o[0])), "axes-swapped"), (pt(ps[i - 1]), "wrong-idea", "This point is close to the pattern."), (pt(ps[-1]), "wrong-idea", "This point is close to the pattern."), (pt((o[0], o[1] + 2)), "read-scale")],
             f"The other points lie close to a line. At $x = {o[0]}$ that line would be near $y = {round(line)}$, but the point is at $y = {o[1]}$. It is the point {pt(o)}.",
             "Imagine a line through most of the points. Which point is far from it?",
             [f"Abs({o[1]}-({S(line)})) > 10"] + [f"Abs({p[1]}-({S(b + s * (p[0] - a))})) < 4" for p in ps if p != o],
             fig=sc(ps, (0, ps[-1][0] + step), (0, 52), "x", "y", step, 4))


@A.kind("figure", 1, [((4, 8), (0, 12), (0, 56), 1, 4, "Hours of training", "Score", "points", "score", "hour", (2, 7), ((1, 16), (3, 16), (4, 28), (5, 24), (6, 36), (8, 36), (9, 48), (11, 48)), "increase"),
                      ((-Q(5, 2), 60), (0, 20), (0, 60), 2, 5, "Speed (km/h)", "Range (km)", "km", "range", "km/h", (4, 16), ((2, 50), (6, 50), (8, 35), (10, 40), (12, 25), (14, 30), (18, 10)), "decrease"),
                      ((Q(3, 2), 15), (0, 20), (0, 48), 2, 3, "Temperature (°C)", "Ice creams sold", "ice creams", "number of ice creams", "degree", (2, 14), ((4, 24), (6, 21), (8, 30), (10, 27), (12, 36), (16, 36), (18, 45)), "increase")])
def _(l, x, y, xs, ys, xl, yl, u, what, per, g, ps, way):
    a, b = [(v, l[0] * v + l[1]) for v in g]
    s = abs(Q(l[0]))
    return E(f"The scatterplot shows a line of best fit. By how many {u} does the predicted {what} {way} for each additional {per}?",
             m(s), ws((1 / s, "slope-upside-down"), (abs(b[1] - a[1]), "stops-early", "This is the change over several units of $x$. Divide by the change in $x$."), (l[1], "stops-early", "This is the predicted value at $0$."), (2 * s, "read-scale"), (s + 1, "arith")),
             f"The line passes through {pt(a)} and {pt(b)}. The change is ${F(n_(abs(b[1] - a[1])), b[0] - a[0])} = {n_(s)}$ for each unit.",
             "Find two places where the line crosses a corner of the grid.", [eq(f"Abs(({S(b[1])}-({S(a[1])}))/({b[0]}-{a[0]}))", s)],
             fig=sc(ps, x, y, xl, yl, xs, ys, [l]))


@A.kind("figure", 1, [((3, 9), 7, 24, (0, 10), (0, 39), 1, 3, "Years since planting", "Height (feet)", ((1, 15), (2, 12), (3, 21), (4, 18), (6, 30), (7, 24), (8, 36), (9, 33)), "a tree was planted $7$ years ago", "feet", "its height", 1),
                      ((-5, 60), 4, 50, (0, 10), (0, 60), 1, 5, "Time (hours)", "Charge (%)", ((1, 50), (2, 55), (3, 40), (4, 50), (6, 25), (7, 30), (8, 15), (9, 20)), "a phone has been used for $4$ hours", "percentage points", "its charge", 1),
                      ((Q(5, 2), 10), 12, 35, (0, 20), (0, 60), 2, 5, "Area (square meters)", "Cost (dollars)", ((2, 20), (4, 15), (6, 30), (8, 25), (10, 40), (12, 35), (14, 50), (16, 45), (18, 60)), "a floor has an area of $12$ square meters", "dollars", "its cost", 2)])
def _(l, x0, act, x, y, xs, ys, xl, yl, ps, when, unit, what, st):
    p = l[0] * x0 + l[1]
    d = abs(act - p)
    hi = act > p
    f = lambda v: l[0] * v + l[1]
    return E(f"The scatterplot shows a line of best fit. In the data, {when}. By how many {unit} is {what} {'greater' if hi else 'less'} than the line predicts?",
             m(d), ws((act, "point-not-line", "This is the actual value. Compare it with the line."), (p, "line-not-point"), (d + ys, "read-scale"), (Q(d, ys), "read-scale"), (d + 1, "arith")),
             f"At ${x0}$ on the horizontal axis the line shows ${n_(p)}$ and the point is at ${act}$. The difference is ${n_(max(act, p))} - {n_(min(act, p))} = {n_(d)}$.",
             "Read two values at the same place: one on the line and one at the point.", [eq(f"Abs({act}-({S(l[0])}*{x0}+{S(l[1])}))", d)], fig=sc(ps, x, y, xl, yl, xs, ys, [l]))


@A.kind("figure", 2, [((4, 12), 36, (0, 10), (0, 56), 1, 4, "Years of work", "Salary (thousand dollars)", ((1, 20), (2, 16), (3, 28), (5, 36), (6, 32), (7, 44), (8, 40), (9, 52)), "For how many years of work does the line predict a salary of $36$ thousand dollars?"),
                      ((-3, 45), 24, (0, 14), (0, 48), 1, 3, "Price (dollars)", "Cakes sold", ((1, 39), (2, 42), (4, 30), (5, 33), (8, 24), (9, 15), (10, 18), (12, 6)), "For what price, in dollars, does the line predict that $24$ cakes are sold?"),
                      ((Q(5, 2), 5), 40, (0, 20), (0, 55), 2, 5, "Distance (km)", "Time (minutes)", ((2, 15), (4, 10), (6, 25), (8, 20), (10, 35), (12, 40), (16, 40), (18, 55)), "For what distance, in kilometers, does the line predict a time of $40$ minutes?")])
def _(l, v, x, y, xs, ys, xl, yl, ps, st):
    a = (Q(v) - l[1]) / l[0]
    near = [p[0] for p in ps if p[1] == v]
    assert near and near[0] != a
    return E(f"The scatterplot shows a line of best fit. {st}",
             m(a), ws((near[0], "point-not-line", f"There is a data point with the value ${v}$ there, but the line has a different value at that place."), (a + xs, "read-scale"), (a - xs, "read-scale"), (l[1], "stops-early", "This is the predicted value at $0$.")),
             f"Go across from ${v}$ on the vertical axis to the line, then down. The line passes through {pt((a, v))}, so the answer is {m(a)}.",
             "Start on the vertical axis and move across to the line.", [eq(f"{S(l[0])}*({S(a)})+{S(l[1])}", v)], fig=sc(ps, x, y, xl, yl, xs, ys, [l]))


# ---------------------------------------------------------------- B
B = Part("B", 1, "What the numbers mean", "In $y = mx + b$, the slope $m$ is the predicted change in $y$ for each unit of $x$, and $b$ is the prediction at $x = 0$.",
         "Give the slope and the constant of a model their meaning and their units, and rewrite a model for new units.",
         "Read the slope as a rate: units of $y$ for each unit of $x$. When you change the variable, replace $x$ by an expression in the new variable.")


@B.kind("direct", 1, [("The model $h = 6.5a + 78$ gives the predicted height $h$, in centimeters, of a child who is $a$ years old, for ages from $2$ to $12$. By how many centimeters does the predicted height increase every $4$ years?", Q(13, 2), 78, 4),
                      ("The model $T = -6.5k + 15$ gives the predicted air temperature $T$, in degrees Celsius, at a height of $k$ kilometers. By how many degrees does the predicted temperature fall when the height increases by $3$ kilometers?", Q(-13, 2), 15, 3),
                      ("The model $V = -1.2t + 20$ gives the predicted value $V$, in thousands of dollars, of a car that is $t$ years old, for ages from $1$ to $12$. By how many thousand dollars does the predicted value fall in $5$ years?", Q(-6, 5), 20, 5)])
def _(st, a, b, k):
    x = abs(a) * k
    return E(st, m(x), ws((abs(a), "one-step"), (abs(a * k + b), "intercept-included"), (b, "stops-early", "This is the prediction at $0$."), (x + abs(a), "arith")),
             f"The slope gives a change of {m(abs(a))} for each unit. For ${k}$ units the change is ${n_(abs(a))} \\cdot {k} = {n_(x)}$.",
             "Which number in the model is the change for one unit?", [eq(f"Abs(({S(a)}*(7+{k})+{b})-({S(a)}*7+{b}))", x)])


@B.kind("reverse", 1, [("Dan uses the model $s = 6h + 41$, where $h$ is hours of study and $s$ is the predicted score in points. He says: “One more point needs $6$ more hours.” By this model, how many more hours go with $15$ more points?", 6, 41, 15, "hour", "points", "hours"),
                       ("Lina uses the model $c = 8n + 35$, where $n$ is the number of guests and $c$ is the predicted cost of a dinner in dollars. She says: “Each dollar pays for $8$ guests.” By this model, how many more guests go with a cost that is $96$ dollars higher?", 8, 35, 96, "guest", "dollars", "guests"),
                       ("Sam uses the model $d = 4t + 52$, where $t$ is the temperature in degrees and $d$ is the predicted number of drinks sold. He says: “One more drink goes with $4$ more degrees.” By this model, how many degrees warmer is a day with $14$ more drinks sold?", 4, 52, 14, "degree", "drinks", "degrees")])
def _(st, a, b, k, one, ys, xs):
    x = Q(k, a)
    return E(st, m(x), ws((a * k, "slope-upside-down", f"This repeats the mistake in the sentence. The slope ${a}$ belongs to one unit on the horizontal axis."), (Q(1, a), "one-step"), (abs(Q(k - b, a)), "intercept-included"), (x + 1, "arith")),
             f"The slope says that $1$ more {one} goes with ${a}$ more {ys}, not the other way round. So ${k}$ more {ys} go with ${k} \\div {a} = {n_(x)}$ more {xs}.",
             f"By how much does the prediction change for $1$ more {one}?", [eq(f"({a}*(10+{S(x)})+{b})-({a}*10+{b})", k)])


@B.kind("explain", 2, [("The number of people in a town, $P$ thousand, in year $t$ is modeled by $P = 1.8(t - 2010) + 42$. In what year does the model predict $42$ thousand people?", 2010, Q(9, 5), 42, 1),
                       ("The mass of a kitten, $W$ grams, at an age of $d$ days is modeled by $W = 12(d - 20) + 350$. At what age, in days, does the model predict a mass of $350$ grams?", 20, 12, 350, -1),
                       ("The number of cups of tea, $C$, sold in a day with a temperature of $t$ degrees is modeled by $C = -2.5(t - 8) + 70$. At what temperature, in degrees, does the model predict $70$ cups?", 8, Q(-5, 2), 70, -1)])
def _(st, x, a, b, k):
    return E(st, m(x), ws((0, "wrong-idea", f"At $0$ the bracket is not zero, so the prediction is not ${b}$."), (b, "stops-early", "This is the predicted value, not the place where it is predicted."), (-x, "sign"), (x + 1, "arith"), (x + 10, "arith")),
             f"The prediction equals ${b}$ exactly when the term with the bracket is $0$. The bracket is $0$ at ${x}$.",
             f"What must the bracket be equal to if the prediction is ${b}$?", [eq(f"{S(a)}*({x}-{x})+{b}", b), f"Eq(solve({S(a)}*(t-{x})+{b}-{b}, t)[0], {x})"])


@B.kind("multi-step", 2, [("$y = 3x + 20$, where $x$ is the time in hours", "y", 3, 20, "m", "the time in minutes", Q(1, 60)),
                          ("$y = 1.5x + 30$, where $x$ is the time in months", "y", Q(3, 2), 30, "n", "the time in years", 12),
                          ("$y = 0.4x + 12$, where $x$ is the length in meters", "y", Q(2, 5), 12, "c", "the length in centimeters", Q(1, 100))])
def _(st, y, a, b, v, what, k):
    ans = Y(a * k, b, v)
    back = f"x = {F(v, k.q)}" if isinstance(k, Q) and k.q > 1 else f"x = {k}{v}"
    return E(f"A line of best fit is {st}. Write the same model with ${v}$, {what}, in place of $x$. Use the form $y = p{v} + q$.",
             ans, [(Y(a / Q(k), b, v), "wrong-way"), (Y(a * k, b * k, v), "wrong-idea", "The constant is a value of $y$, so its units do not change."), (Y(a, b, v), "slope-kept"), (Y(a, b * k, v), "slope-kept")],
             f"Here ${back}$. So $y = {n_(a)} \\cdot {F(v, Q(k).q) if Q(k).q > 1 else str(k) + v} + {b}$, which is {ans}.",
             f"Write $x$ in terms of ${v}$ first. Try one easy value to check.", [f"Eq(simplify({S(a)}*({S(k)}*v)+{b} - ({S(a * k)}*v+{b})), 0)", eq(f"{S(a)}*1+{b}", a * k * (1 / Q(k)) + b)])


@B.kind("multi-step", 2, [("Two seedlings are measured every day for three weeks. The predicted heights, in centimeters, after $d$ days are $2d + 5$ for the first and $1.5d + 9$ for the second. After how many days are the predicted heights equal?", (2, 5), (Q(3, 2), 9)),
                          ("Two trucks burn fuel on a long trip. The predicted amounts left, in liters, after $t$ hours are $60 - 5t$ for the first and $45 - 2.5t$ for the second. After how many hours are the predicted amounts equal?", (-5, 60), (Q(-5, 2), 45)),
                          ("Two shops change their prices each month. The predicted prices of the same lamp, in dollars, after $m$ months are $36 - 0.5m$ in the first shop and $24 + m$ in the second. After how many months are the predicted prices equal?", (Q(-1, 2), 36), (1, 24))])
def _(st, p, q):
    x = Q(q[1] - p[1]) / (Q(p[0]) - q[0])
    v = p[0] * x + p[1]
    return E(st, m(x), ws((v, "stops-early", "This is the common predicted value, not the time."), (abs(q[1] - p[1]), "stops-early", "This is the difference at the start. Divide it by the difference between the two rates."), (abs(Q(q[1] - p[1]) / (abs(Q(p[0])) + abs(Q(q[0])))), "sign"), (x + 1, "arith"), (x + 2, "arith")),
             f"At the start the predictions differ by ${abs(q[1] - p[1])}$. The difference shrinks by {m(abs(Q(p[0]) - q[0]))} for each unit of time, so they are equal after ${abs(q[1] - p[1])} \\div {n_(abs(Q(p[0]) - q[0]))} = {n_(x)}$. On a graph, this is where the two lines cross.",
             "Set the two expressions equal.", [eq(f"{S(p[0])}*{S(x)}+{p[1]}", v), eq(f"{S(q[0])}*{S(x)}+{q[1]}", v)])


@B.kind("modelling", 2, [("The charge of a tablet, in percent, after $h$ hours of use is modeled by $C = 96 - 8h$. The model makes sense only while the predicted charge is not negative. What is the greatest value of $h$ for which it makes sense?", -8, 96, 0),
                         ("The percent of homes in a district with solar panels, $t$ years after 2020, is modeled by $p = 4t + 36$. The model makes sense only while the prediction is at most $100$ percent. What is the greatest value of $t$ for which it makes sense?", 4, 36, 100),
                         ("The length of a candle, in centimeters, after burning for $h$ hours is modeled by $L = 21 - 1.5h$. The model makes sense only while the predicted length is not negative. What is the greatest value of $h$ for which it makes sense?", Q(-3, 2), 21, 0)])
def _(st, a, b, lim):
    x = Q(lim - b) / a
    return E(st, m(x), ws((b, "stops-early", "This is the prediction at the start."), (b * abs(Q(a)) if lim == 0 else Q(lim, a), "wrong-idea", "Divide by the change for each unit, do not multiply." if lim == 0 else "The model does not start at $0$. Use the constant too."), (x - 1, "arith"), (x + 1, "arith", "At this value the prediction is no longer possible."), (abs(lim - b), "stops-early", "Divide by the change for each unit.")),
             f"Solve ${ln(a, b, 't') if lim else str(b) + ' - ' + n_(-a) + 'h'} = {lim}$. This gives {m(x)}, and beyond it the prediction is impossible.",
             "At what moment does the prediction reach the last possible value?", [eq(f"{S(a)}*{S(x)}+{b}", lim)])


@B.kind("multi-step", 3, [("the number of books in a library, in thousands", Q(3, 2), 20, 2010, 2000), ("the number of trees in a park", 4, 60, 2005, 2000), ("the length of a city's bike paths, in kilometers", Q(4, 5), 12, 2000, 2010)])
def _(what, a, b, y0, y1):
    d = y1 - y0
    nb = b + a * d
    ans = Y(a, nb, "s")
    rel = f"t = s {pm(d)}"
    return E(f"The model $y = {ln(a, b, 't')}$ gives {what}, $t$ years after ${y0}$. Write the same model with $s$, the number of years after ${y1}$. Use the form $y = ps + q$.",
             ans, [(Y(a, b - a * d, "s"), "wrong-way"), (Y(a, b, "s"), "intercept-kept"), (Y(a, b + d, "s"), "intercept-kept", "The start moves by several years, and each year changes $y$ by the slope."), (Y(a * abs(d), b, "s"), "slope-changed")],
             f"In the year ${y0} + t = {y1} + s$, so ${rel}$. Then $y = {n_(a)}(s {pm(d)}) {pm(b)} = {ln(a, nb, 's')}$. The slope is the same because one year is still one year.",
             f"What is the value of $t$ in the year ${y1}$?", [f"Eq(simplify({S(a)}*((s+{y1})-{y0})+{b} - ({S(a)}*s+{S(nb)})), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Residuals", "A residual is the actual value minus the predicted value. It is positive when the point is above the line.",
         "Find residuals, work back from them, and see what they say about a model.",
         "Write actual minus predicted every time. The size shows how far the model missed, and the sign shows in which direction.")


@C.kind("reverse", 1, [(-3, 50, 8, -4), (Q(5, 2), 12, 6, 3), (Q(4, 5), 15, 20, Q(-5, 2))])
def _(a, b, x, r):
    p = Q(a) * x + b
    v = p + r
    return E(f"A line of best fit is ${'y = ' + ln(a, b)}$. For the data point with $x = {x}$, the residual (actual value minus predicted value) is {m(r)}. What is the actual value of $y$?",
             m(v), ws((p - r, "residual-order"), (p, "line-not-point", "This is the prediction. Use the residual to find the actual value."), (v - b, "arith", "The constant is missing."), (v + 1, "arith")),
             f"The prediction is ${n_(a)} \\cdot {x} + {b} = {n_(p)}$. From $y - {n_(p)} = {n_(r)}$ we get $y = {n_(v)}$.",
             "Find the prediction first. Is the point above or below the line?", [eq(f"{S(v)}-({S(a)}*{x}+{b})", r)])


@C.kind("figure", 2, [((2, 6), ((1, 9), (3, 11), (4, 16), (6, 14), (8, 25))), ((-3, 40), ((2, 36), (4, 30), (5, 22), (7, 19), (9, 18))), ((Q(1, 2), 10), ((4, 14), (8, 11), (10, 16), (14, 18), (20, 21)))])
def _(l, ps):
    rs = [p[1] - (Q(l[0]) * p[0] + l[1]) for p in ps]
    i = max(range(5), key=lambda j: abs(rs[j]))
    assert sorted(map(abs, rs))[-1] > sorted(map(abs, rs))[-2]
    mxs = max(range(5), key=lambda j: rs[j]) if rs[i] < 0 else min(range(5), key=lambda j: rs[j])
    return E(f"The table shows five data points. The line of best fit is ${'y = ' + ln(*l)}$. For what value of $x$ in the table is the prediction farthest from the actual value?" + table(["$x$", *[m(p[0]) for p in ps]], [["$y$", *[m(p[1]) for p in ps]]]),
             m(ps[i][0]), ws((ps[mxs][0], "sign", "Compare the sizes of the residuals. This one is the farthest only on its own side of the line."), *[(p[0], "wrong-idea", "At another value of $x$ the distance is greater.") for j, p in enumerate(ps) if j not in (i, mxs)]),
             f"The residuals are {', '.join(m(r) for r in rs)}. The largest in size is {m(rs[i])}, at $x = {ps[i][0]}$.",
             "Find the residual for each point and compare the sizes.", [f"Abs({ps[i][1]}-({S(l[0])}*{ps[i][0]}+{l[1]})) > Abs({p[1]}-({S(l[0])}*{p[0]}+{l[1]}))" for p in ps if p != ps[i]])


@C.kind("reverse", 2, [(12, (5, 40), 3), (60, (4, 45), -3), (8, (10, 21), -2)])
def _(b, p, r):
    k = Q(p[1] - r - b, p[0])
    return E(f"The line $y = kx + {b}$ is used as a model. For the data point {pt(p)}, the residual (actual value minus predicted value) is ${r}$. What is the value of $k$?",
             m(k), ws((Q(p[1] + r - b, p[0]), "residual-order"), (Q(p[1] - b, p[0]), "one-input", "This line passes through the point, so its residual would be $0$."), (p[1] - r, "stops-early", "This is the predicted value."), (k + 1, "arith"), (-k, "sign")),
             f"The prediction is ${p[1]} - {br(r)} = {p[1] - r}$. So ${p[0]}k + {b} = {p[1] - r}$ and $k = {n_(k)}$.",
             "What does the line predict at this value of $x$?", [eq(f"{p[1]}-({S(k)}*{p[0]}+{b})", r)])


@C.kind("multi-step", 3, [(4, 6, (2, -3, 1, Q(-3, 2)), 5), (-2, 40, (-1, 4, -2, 1), 6), (Q(3, 2), 10, (3, -1, -4, Q(1, 2)), 8)])
def _(a, b, rs, x):
    r = -sum(Q(v) for v in rs)
    p = Q(a) * x + b
    v = p + r
    return E(f"The line of best fit for five data points is ${'y = ' + ln(a, b)}$. Its residuals add up to $0$. Four of the residuals are {', '.join(m(v) for v in rs)}, and the fifth point has $x = {x}$. What is the actual $y$-value of the fifth point?",
             m(v), ws((p, "line-not-point", "This is the prediction for the fifth point. Use its residual too."), (p - r, "sign"), (r, "stops-early", "This is the fifth residual."), (v + 1, "arith")),
             f"The four residuals add up to {m(-r)}, so the fifth is {m(r)}. The prediction at $x = {x}$ is ${n_(p)}$, and the actual value is ${n_(p)} {pm(r)} = {n_(v)}$.",
             "Find the fifth residual first.", [eq(f"{cx(rs)}+({S(v)}-({S(a)}*{x}+{b}))", 0)])


@C.kind("figure", 2, [((2, 5), ((1, 2), (2, -1), (3, -3), (4, 1), (5, 3), (6, -2), (7, 0), (8, 1)), 6), ((-4, 50), ((1, -2), (2, 1), (3, 3), (4, -1), (5, 0), (7, 2), (8, -3)), 7), ((Q(1, 2), 20), ((1, 1), (2, -2), (4, 3), (5, 1), (6, -1), (8, -4), (9, 2)), 8)])
def _(l, rs, x):
    r = dict(rs)[x]
    p = Q(l[0]) * x + l[1]
    v = p + r
    return E(f"A line of best fit is ${'y = ' + ln(*l)}$. The graph shows the residual (actual value minus predicted value) for each value of $x$. What is the actual value of $y$ at $x = {x}$?",
             m(v), ws((p, "line-not-point", "This is the prediction. Now use the graph."), (p - r, "residual-order"), (r, "stops-early", "This is the residual, not the actual value."), (v + 1, "arith")),
             f"The line predicts ${n_(l[0])} \\cdot {x} + {l[1]} = {n_(p)}$. The graph shows a residual of ${r}$. The actual value is ${n_(p)} {pm(r)} = {n_(v)}$.",
             "The graph shows the misses, not the values of $y$.", [eq(f"{S(v)}-({S(l[0])}*{x}+{l[1]})", r)],
             fig=plane(x=(0, 10), y=(-5, 5), points=[(float(a), float(b)) for a, b in rs], xLabel="x", yLabel="Residual"))


@C.kind("explain", 2, [(((1, 3), (2, 1), (3, -1), (4, -2), (5, -3), (6, -2), (7, -1), (8, 1), (9, 3)), "no"), (((1, 1), (2, -2), (3, 0), (4, 2), (5, -1), (6, -2), (7, 2), (8, 1), (9, -1)), "yes"), (((1, -4), (2, -2), (3, 0), (4, 2), (5, 3), (6, 2), (7, 1), (8, -1), (9, -3)), "no")])
def _(rs, a):
    return E("A line was fitted to some data. The graph shows the residual for each value of $x$. Is a straight line a suitable kind of model for these data? Write yes or no.",
             a, [("yes" if a == "no" else "no", "wrong-idea", "The residuals follow a clear curve, so the data bend away from the line in a regular way." if a == "no" else "The residuals are small and show no pattern, and this is what a good fit looks like."), ("only for small $x$", "wrong-idea", "Look at the pattern of all the residuals together."), ("only for large $x$", "wrong-idea", "Look at the pattern of all the residuals together.")],
             "The residuals follow a curve: one sign at both ends and the other sign in the middle. The data bend, so a curved model fits better." if a == "no" else "The residuals are small, some positive and some negative, with no pattern. A straight line is suitable.",
             "Do the residuals follow a pattern, or are they scattered around zero?", None,
             fig=plane(x=(0, 10), y=(-5, 5), points=[(float(p), float(q)) for p, q in rs], xLabel="x", yLabel="Residual"))


@C.kind("multi-step", 2, [(6, 10, 6, 40), (-2, 60, 8, 50), (5, 24, 12, 80)])
def _(a, b, x, act):
    p = a * x + b
    d = Q(100 * abs(p - act), act)
    pc = lambda v: f"${n_(v)}\\%$"
    w = Q(round(1000 * abs(p - act) / p), 10)
    return E(f"A line of best fit is ${'y = ' + ln(a, b)}$. At $x = {x}$ the actual value of $y$ is ${act}$. By what percent of the actual value is the prediction too {'high' if p > act else 'low'}?",
             pc(d), ws((w, "wrong-base"), (abs(p - act), "stops-early", "This is the difference, not a percent."), (Q(100 * p, act), "stops-early", "This is the prediction as a percent of the actual value. Find the difference from $100\\%$."), (d + 5, "arith"), f=pc),
             f"The prediction is ${p}$, which differs from ${act}$ by ${abs(p - act)}$. As a percent of the actual value this is ${F(abs(p - act), act)} = {n_(d)}\\%$.",
             "Compare the difference with the actual value.", [eq(f"100*Abs({a}*{x}+{b}-{act})/{act}", d)])


@C.kind("reverse", 2, [(2, 5, 3), (-3, 40, -4), (Q(1, 2), 7, Q(3, 2))])
def _(a, b, r):
    return E(f"The line ${'y = ' + ln(a, b)}$ is used as a model, and every data point has the same residual, {m(r)} (actual value minus predicted value). Write the equation of the line that passes through all the data points. Use the form $y = mx + b$.",
             Y(a, b + r), [(Y(a, b - r), "residual-order"), (Y(Q(a) + r, b), "slope-changed"), (Y(a, r), "wrong-idea", "This keeps only the residual. The old constant matters too."), (Y(a, b), "wrong-idea", "This line misses every point.")],
             f"Each actual value is the prediction {'plus' if r > 0 else 'minus'} {m(abs(Q(r)))}. So the points lie on $y = {ln(a, b)} {pm(r)}$, which is {Y(a, b + r)}.",
             "How far, and in which direction, must the line move to hit every point?", [f"Eq(simplify(({S(a)}*x+{S(b + r)})-({S(a)}*x+{b})), {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Building a model", "Decide first what kind of model fits: equal steps, equal factors, or a turning point.",
         "Write or complete a linear, exponential or quadratic model from a graph, a table or two predictions.",
         "Equal changes for equal steps mean a line. Equal factors for equal steps mean an exponential model. A turning point with matching sides means a parabola.")


@D.kind("figure", 2, [((10, 20), (20, 45), (10, 24), (0, 60), 2, 5, ((12, 30), (14, 25), (16, 40), (18, 35), (22, 55))), ((20, 56), (36, 24), (20, 40), (0, 64), 2, 8, ((22, 48), (26, 40), (30, 40), (34, 24), (38, 16))), ((50, 15), (90, 35), (50, 100), (0, 45), 5, 5, ((55, 20), (65, 20), (70, 30), (80, 25), (85, 35), (95, 35)))])
def _(p, q, x, y, xs, ys, ps):
    a = Q(q[1] - p[1], q[0] - p[0])
    b = p[1] - a * p[0]
    return E("The line of best fit in the scatterplot passes through the data points $A$ and $B$. Write its equation in the form $y = mx + b$.",
             Y(a, b), [(Y(a, p[1]), "axis-start"), (Y(1 / a, p[1]), "slope-upside-down"), (Y(-a, p[1] + a * p[0]), "sign"), (Y(a, b + 5), "arith")],
             f"The points are $A${pt(p)} and $B${pt(q)}. The slope is ${'-' if a < 0 else ''}{F(abs(q[1] - p[1]), q[0] - p[0])} = {n_(a)}$. From ${p[1]} = {n_(a)} \\cdot {p[0]} + b$ we get $b = {n_(b)}$.".replace("$A$$(", "$A(").replace("$B$$(", "$B("),
             "Does the horizontal axis start at $0$?", [eq(f"{S(a)}*{p[0]}+({S(b)})", p[1]), eq(f"{S(a)}*{q[0]}+({S(b)})", q[1])],
             fig=sc([(*p, "A"), (*q, "B"), *ps], x, y, "x", "y", xs, ys, [(a, b)]))


@D.kind("reverse", 2, [("A line of best fit predicts that a plant is $34$ cm tall after $4$ weeks and $49$ cm tall after $10$ weeks. What height, in centimeters, does it predict after $15$ weeks?", (4, 34), (10, 49), 15),
                       ("A line of best fit predicts that a shop sells $62$ hats at a price of $5$ dollars and $38$ hats at a price of $20$ dollars. How many hats does it predict at a price of $15$ dollars?", (5, 62), (20, 38), 15),
                       ("A line of best fit predicts that a taxi ride costs $10.5$ dollars for $3$ km and $18$ dollars for $8$ km. What cost, in dollars, does it predict for a ride of $5$ km?", (3, Q(21, 2)), (8, 18), 5)])
def _(st, p, q, x):
    a = (Q(q[1]) - p[1]) / (q[0] - p[0])
    v = p[1] + a * (x - p[0])
    return E(st, m(v), ws((Q(p[1], p[0]) * x if (Q(p[1], p[0]) * x).q < 9 else v + 3, "wrong-idea", "The prediction is not proportional, because the line does not pass through the origin."), (a, "stops-early", "This is the slope of the line."), (v - a, "arith"), (v + a, "arith"), ((Q(p[1]) + q[1]) / 2, "wrong-idea", "This is halfway between the two predictions.")),
             f"The slope is ${'-' if a < 0 else ''}{F(n_(abs(q[1] - p[1])), q[0] - p[0])} = {n_(a)}$. From $x = {p[0]}$ to $x = {x}$ there are ${x - p[0]}$ units, so the prediction is ${n_(p[1])} {pm(a)} \\cdot {x - p[0]} = {n_(v)}$.",
             "By how much does the prediction change for one unit?", [f"Eq(({S(q[1])}-{S(p[1])})/({q[0]}-{p[0]}), ({S(v)}-{S(p[1])})/({x}-{p[0]}))"])


@D.kind("multi-step", 3, [(((2, 9), (4, 12), (6, 20), (8, 23)), Q(5, 2)), (((1, 25), (2, 20), (3, 21), (6, 14)), -2), (((10, 18), (20, 19), (30, 26), (40, 29), (50, 33)), Q(2, 5))])
def _(ps, a):
    s, mx_, my = ols(ps)
    assert s == a and mx_.q == my.q == 1
    b = my - a * mx_
    k = len(ps)
    return E(f"The line of best fit for the data in the table has a slope of {m(a)}. It passes through the point whose coordinates are the mean of the $x$-values and the mean of the $y$-values. Write the equation of the line in the form $y = mx + b$." + table(["$x$", *[m(p[0]) for p in ps]], [["$y$", *[m(p[1]) for p in ps]]]),
             Y(a, b), [(Y(a, my), "intercept-kept", "The mean of the $y$-values is the height of the line at the mean of the $x$-values, not at $0$."), (Y(a, ps[0][1] - a * ps[0][0]), "point-not-line", "This line passes through the first data point, not through the point of the means."), (Y(a, my + a * mx_), "sign"), (Y(a, b + 1), "arith")],
             f"The mean of $x$ is ${mx_}$ and the mean of $y$ is ${my}$. From ${my} = {n_(a)} \\cdot {mx_} + b$ we get $b = {n_(b)}$.",
             "Find the two means first.", [eq(f"{S(a)}*{cx([p[0] for p in ps])}/{k}+({S(b)})-{cx([p[1] for p in ps])}/{k}", 0)])


@D.kind("figure", 2, [((0, 1, 2, 3), 81, Q(2, 3)), ((0, 1, 2, 3), 5, Q(3)), ((0, 2, 4, 6), 192, Q(1, 2))])
def _(ts, a, r):
    ys = [a * r ** t for t in ts]
    assert all(v.q == 1 for v in map(Q, ys))
    rr = lambda v: f"\\left({rat(v)}\\right)" if Q(v).q > 1 else rat(v)
    f = lambda c, v: f"$y = {c} \\cdot {rr(v)}^t$"
    d = ts[1]
    return E("An exponential model gives the values in the table. Write the model in the form $y = a \\cdot b^t$." + table(["$t$", *[m(t) for t in ts]], [["$y$", *[m(v) for v in ys]]]),
             f(a, r), [(f(a, 1 / r), "wrong-factor", "This factor makes the values change in the opposite direction."), (f(a, r ** 2), "wrong-factor"), (f(ys[1], r), "wrong-idea", "The value of $a$ is the value of $y$ at $t = 0$."), (f(a, abs(ys[1] - ys[0])), "same-amount")],
             f"At $t = 0$ the value is ${a}$, so $a = {a}$. From one column to the next the values are multiplied by ${rat(r ** d)}$" + (f", but that is a step of ${d}$ in $t$, so $b^{d} = {rat(r ** d)}$ and $b = {rat(r)}$." if d > 1 else f", so $b = {rat(r)}$."),
             "By what number is $y$ multiplied when $t$ increases by $1$?", [eq(f"{a}*{S(r)}**{t}", v) for t, v in zip(ts, ys)])


@D.kind("figure", 2, [((10, 14, 20, 27, 38, 54, 75), "exponential"), ((12, 19, 25, 33, 39, 46, 52), "linear"), ((80, 56, 39, 28, 19, 14, 10), "exponential")])
def _(ys, a):
    e = a == "exponential"
    df = [abs(q - p) for p, q in zip(ys, ys[1:])]
    return E("The scatterplot shows the number of insects in a jar on seven days. Which type of model fits these data better, linear or exponential?",
             a, [("linear" if e else "exponential", "same-factor" if not e else "same-amount", "The steps are not equal, so a line does not follow the points." if e else "The steps are almost equal. An exponential model would bend."), ("both fit equally well", "wrong-idea", "Only one of the two types follows the points closely. Compare the changes from one day to the next."), ("neither of them", "wrong-idea", "The points follow a clear pattern.")],
             f"The changes from day to day are about {', '.join(m(q - p) for p, q in zip(ys, ys[1:]))}. " + ("They are far from equal, but each value is close to the same multiple of the one before it. An exponential model fits better." if e else "They are almost equal, so a linear model fits better."),
             "Are the steps from day to day almost equal?",
             ([f"Max{tuple(df)} > 3*Min{tuple(df)}"] + [f"Abs(Rational({ys[i + 1]},{ys[i]}) - Rational({7 if ys[-1] < ys[0] else 14},10)) < Rational(1,10)" for i in range(6)]) if e else [f"Max{tuple(df)} < 1.5*Min{tuple(df)}"],
             fig=sc(list(enumerate(ys)), (0, 7), (0, 85 if e else 60), "Day", "Insects", 1, 5))


@D.kind("figure", 3, [(10, 2, 3, 12, (0, 8), (0, 60), 10, "cells", "Hours", "cells"), (80, Q(1, 2), 2, 8, (0, 7), (0, 90), 10, "grams", "Hours", "grams"), (5, 3, 2, 6, (0, 5), (0, 50), 5, "views (hundreds)", "Days", "hundred views")])
def _(a, r, d, t, x, y, ys, yl, xl, unit):
    v = a * Q(r) ** Q(t, d)
    p = [(0, a), (d, a * r), (2 * d, a * r * r)]
    f = lambda u: float(a) * float(r) ** (u / d)
    lin = a + Q(t, d) * (a * r - a)
    return E(f"The graph shows an exponential curve of best fit. The curve passes through the three marked points. How many {unit} does this model predict at $t = {t}$, where $t$ is in {xl.lower()}?",
             m(v), ws((lin, "same-amount") if lin > 0 else (0, "same-amount"), (a * r * r, "stops-early", "This is the last marked value. Continue the pattern."), (v * r, "wrong-factor"), (v / r, "wrong-factor"), (v + 5, "arith")),
             f"The marked points are {pts(p)}. Every ${d}$ {xl.lower()} the value is multiplied by ${rat(r)}$. From $0$ to ${t}$ there are ${t // d}$ such steps, so the prediction is ${a} \\cdot {f'({rat(r)})' if Q(r).q == 1 else chr(92) + 'left(' + rat(r) + chr(92) + 'right)'}^{t // d} = {n_(v)}$.".replace(f"({rat(r)})^", f"{rat(r)}^") if Q(r).q == 1 else
             f"The marked points are {pts(p)}. Every ${d}$ {xl.lower()} the value is multiplied by ${rat(r)}$. From $0$ to ${t}$ there are ${t // d}$ such steps, so the prediction is ${a} \\cdot \\left({rat(r)}\\right)^{t // d} = {n_(v)}$.",
             "By what number is the value multiplied from one marked point to the next?", [eq(f"{a}*{S(r)}**({t}/{d})", v), eq(f"{S(p[2][1])}*{p[0][1]}-({S(p[1][1])})**2", 0)],
             fig=plane(x=x, y=y, paths=curve(f, x, y), points=[(float(u), float(w)) for u, w in p], data=True, xStep=1, yStep=ys, xLabel=xl, yLabel=yl.capitalize()))


@D.kind("figure", 3, [(Q(-5, 4), 6, 40, (0, 8), (0, 50), 1, 5, 2, "greatest"), (Q(5, 2), 5, 10, (0, 7), (0, 60), 1, 10, 1, "least"), (Q(-1, 10), 30, 60, (0, 40), (0, 70), 5, 10, 10, "greatest")])
def _(a, h, k, x, y, xs, ys, x1, ex):
    f = lambda u: a * (Q(u) - h) ** 2 + k
    x2 = 2 * h - x1
    v = f(x1)
    assert x2 > x[1] and v.q == 1
    return E(f"The graph shows a quadratic curve of best fit. Its {ex} value is at $x = {h}$. Use the curve to find the value that this model predicts at $x = {x2}$.",
             m(v), ws((k, "stops-early", f"This is the {ex} value of the model."), (2 * k - v, "sign", "The curve turns, so the values go back the way they came."), (f(x[1]), "too-wide", "This is the value at the right edge of the graph, not at the place in the question.") if f(x[1]).q == 1 else (v + 2, "arith"), (v + ys, "read-scale"), (v - 5, "read-scale")),
             f"A parabola is symmetric about $x = {h}$. The value $x = {x2}$ is ${x2 - h}$ to the right, so it has the same prediction as $x = {h} - {x2 - h} = {x1}$. The graph shows ${v}$ there.",
             "What point of the curve is the mirror image of the point you need?", [eq(f"{S(a)}*({x2}-{h})**2+{k}", v), eq(f"{S(a)}*({x1}-{h})**2+{k}", v)],
             fig=plane(x=x, y=y, paths=curve(lambda u: float(a) * (u - h) ** 2 + k, x, y), points=[(float(x1), float(v)), (float(h), float(k))], data=True, xStep=xs, yStep=ys, xLabel="x", yLabel="y"))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "How far to trust a model", "A model is supported only by the data behind it. Ask where the data ends and what else could explain the pattern.",
          "See the limits of a model, compare models, and predict how changed data change the line.",
          "Predictions inside the data are reasonable, and predictions far outside it can fail badly. A pattern between two quantities does not show that one causes the other.")


@E_.kind("figure", 1, [((4, 12), (6, 20), (7, 18), (9, 28), (11, 30), (12, 38), (15, 42), (18, 52)), ((2, 50), (3, 44), (5, 46), (6, 36), (8, 34), (9, 26), (11, 24)), ((7, 14), (8, 20), (10, 18), (13, 30), (14, 28), (16, 38), (17, 36))])
def _(*ps):
    ps = [tuple(p) for p in ps]
    lo, hi = min(p[0] for p in ps), max(p[0] for p in ps)
    ylo, yhi = min(p[1] for p in ps), max(p[1] for p in ps)
    return E("A line of best fit will be drawn for these data. A prediction is supported by the data only when $x$ is between the least and the greatest $x$-values in the data, including those two. Write these values of $x$ as an inequality.",
             f"${lo} \\le x \\le {hi}$", [(f"${ylo} \\le x \\le {yhi}$", "axes-swapped"), (f"$0 \\le x \\le {hi}$", "too-wide"), (f"$0 \\le x \\le 20$", "too-wide", "This is the whole axis, not the data."), (f"$x \\ge {lo}$", "too-wide")],
             f"The first point is at $x = {lo}$ and the last one is at $x = {hi}$, so ${lo} \\le x \\le {hi}$.",
             "Find the first and the last point from left to right.", [f"Eq(Min{tuple(p[0] for p in ps)}, {lo})", f"Eq(Max{tuple(p[0] for p in ps)}, {hi})"],
             fig=sc(ps, (0, 20), (0, 56), "x", "y", 1, 4))


@E_.kind("modelling", 2, [("The model $m = 1.2w + 0.8$ gives the mass $m$, in kilograms, of puppies of one breed at an age of $w$ weeks. It was fitted to data from week $2$ to week $16$. A dog of this breed has a mass of $26$ kg at week $50$. How many kilograms too high is the prediction for week $50$?", Q(6, 5), Q(4, 5), 50, 26),
                          ("The model $h = 7a + 74$ gives the height $h$, in centimeters, of children who are $a$ years old. It was fitted to data for ages from $2$ to $10$. A woman aged $30$ is $168$ cm tall. How many centimeters too high is the prediction for age $30$?", 7, 74, 30, 168),
                          ("The model $h = 2.5d + 5$ gives the height $h$, in centimeters, of sunflowers $d$ days after planting. It was fitted to data from day $5$ to day $40$. A sunflower is $180$ cm tall on day $100$. How many centimeters too high is the prediction for day $100$?", Q(5, 2), 5, 100, 180)])
def _(st, a, b, x, act):
    p = Q(a) * x + b
    return E(st, m(p - act), ws((p, "stops-early", "This is the prediction. Compare it with the real value."), (p - b - act, "arith", "The constant is missing."), (act, "stops-early", "This is the real value."), (p - act + 10, "arith")),
             f"The prediction is ${n_(a)} \\cdot {x} + {n_(b)} = {n_(p)}$, which is ${n_(p)} - {act} = {n_(p - act)}$ too high. The value ${x}$ is far outside the data, and growth slows down later.",
             "Use the model first, then compare.", [eq(f"{S(a)}*{x}+{S(b)}-{act}", p - act)])


@E_.kind("explain", 2, [("Towns with more fire stations also have more fires each year. One quantity makes both of these numbers larger. What is it?", "the population of the town", "A town with more people needs more fire stations and also has more fires. The fire stations do not cause the fires.", ("smoke", "money for the firefighters", "bigger fires")),
                        ("Among children in a primary school, those with bigger feet read better. One quantity makes both foot size and reading skill grow. What is it?", "age", "Older children have bigger feet and have had more years of reading. Big feet do not improve reading.", ("shoe size", "the number of books at school", "height")),
                        ("In a coastal town, months with higher ice cream sales also have more swimming accidents. One quantity makes both of these numbers larger. What is it?", "hot weather", "In hot weather more people buy ice cream and more people swim. Ice cream does not cause the accidents.", ("the price of ice cream", "sharks", "bad swimmers"))])
def _(st, a, why, wrong):
    return E(st, a, [(w, "not-common") for w in wrong], why, "Think of something that changes first and pulls both numbers with it.", None)


@E_.kind("figure", 3, [(((1, 8), (2, 14), (3, 16), (4, 22), (5, 26), (6, 30)), (9, 12), "increases", (0, 10)), (((1, 10), (2, 10), (3, 14), (4, 14), (5, 18), (6, 18)), (9, 36), "decreases", (0, 10)), (((1, 8), (3, 16), (4, 16), (6, 26), (7, 26), (9, 34)), (5, 38), "stays the same", (0, 10))])
def _(ps, A0, a, x):
    s1, s0 = ols([*ps, A0])[0], ols(ps)[0]
    assert {"increases": s0 > s1, "decreases": s0 < s1, "stays the same": s0 == s1}[a]
    sl = lambda q: f"(({len(q)}*{cx([u * v for u, v in q])}-{cx([u for u, _ in q])}*{cx([v for _, v in q])})/({len(q)}*{cx([u * u for u, _ in q])}-{cx([u for u, _ in q])}**2))"
    why = {"increases": "Point $A$ is far to the right and far below the pattern, so it pulls the right end of the line down. Without it the line is steeper.",
           "decreases": "Point $A$ is far to the right and far above the pattern, so it pulls the right end of the line up. Without it the line is less steep.",
           "stays the same": "The $x$-value of point $A$ is the mean of the other $x$-values. It lifts both ends of the line equally, so without it the line only moves down."}[a]
    al = ["increases", "decreases", "stays the same", "becomes zero"]
    return E("A line of best fit is found for all the points in the scatterplot. Then point $A$ is removed and a new line of best fit is found. What happens to the slope? Write increases, decreases or stays the same.",
             a, [(w, "direction", "The other points still go up from left to right." if w == "becomes zero" else "Think about how point $A$ pulls the line, and what happens when the pull is gone.") for w in al if w != a],
             why, "Is point $A$ above or below the pattern, and is it at an end or in the middle?", [f"{sl(ps)} {'>' if a == 'increases' else '<'} {sl([*ps, A0])}"] if a[0] in "id" else [f"Eq({sl(ps)}, {sl([*ps, A0])})"],
             fig=sc([*ps, (*A0, "A")], x, (0, 40), "x", "y", 1, 2))


@E_.kind("multi-step", 2, [(5, 30, Q(6, 5), "increased by $20\\%$"), (-4, 60, Q(9, 10), "decreased by $10\\%$"), (Q(1, 2), 18, Q(3, 2), "increased by $50\\%$")])
def _(a, b, k, how):
    return E(f"The line of best fit for a data set is ${'y = ' + ln(a, b)}$. Every $y$-value in the data is {how}, and the $x$-values stay the same. Write the equation of the new line of best fit in the form $y = mx + b$.",
             Y(a * k, b * k), [(Y(a * k, b), "intercept-kept"), (Y(a, b * k), "slope-kept"), (Y(a / k, b / k) if (Q(a) / k).q < 9 and (Q(b) / k).q < 9 else Y(a, b + 100 * (k - 1)), "wrong-way" if (Q(a) / k).q < 9 and (Q(b) / k).q < 9 else "slope-kept"), (Y(a, b), "wrong-idea", "The data changed, so the line changes too.")],
             f"Every $y$-value is multiplied by {m(k)}, so the whole line is multiplied by {m(k)}: ${n_(k)} \\cdot {br(a) if Q(a) < 0 else n_(a)} = {n_(a * k)}$ and ${n_(k)} \\cdot {b} = {n_(b * k)}$.",
             "By what number is each $y$-value multiplied?", [f"Eq(simplify({S(k)}*({S(a)}*x+{b})-({S(a * k)}*x+{S(b * k)})), 0)"])


@E_.kind("compare", 2, [((2, 1), (3, -1), ((1, 4), (2, 4), (3, 8), (4, 9))), ((-2, 20), (-3, 24), ((1, 21), (3, 16), (4, 12), (6, 5))), ((Q(1, 2), 6), (1, 3), ((2, 7), (4, 9), (6, 8), (8, 12)))])
def _(p, q, ps):
    rp = [v - (Q(p[0]) * u + p[1]) for u, v in ps]
    rq = [v - (Q(q[0]) * u + q[1]) for u, v in ps]
    sp_, sq = sum(map(abs, rp)), sum(map(abs, rq))
    assert sp_ != sq
    x = min(sp_, sq)
    r = rp if sp_ < sq else rq
    sz = lambda l: "(" + "+".join(f"Abs({v}-({S(l[0])}*{u}+({l[1]})))" for u, v in ps) + ")"
    return E(f"Two models for the data in the table are ${'y = ' + ln(*p)}$ and ${'y = ' + ln(*q)}$. For each model, add the sizes of the four residuals, all taken as positive. Write the smaller of the two sums." + table(["$x$", *[m(u) for u, _ in ps]], [["$y$", *[m(v) for _, v in ps]]]),
             m(x), ws((max(sp_, sq), "other-model"), (abs(sum(r)), "signed-sum"), (abs(sum(rq if r is rp else rp)), "signed-sum"), (sp_ + sq, "stops-early", "This is both sums together."), (x + 1, "arith")),
             f"For {Y(*p)} the sizes are {', '.join(m(abs(v)) for v in rp)}, with a sum of {m(sp_)}. For {Y(*q)} they are {', '.join(m(abs(v)) for v in rq)}, with a sum of {m(sq)}. The model with the sum {m(x)} is closer to the data.",
             "Find four predictions for each model.", [f"Eq(Min({sz(p)}, {sz(q)}), {S(x)})"])


# ---------------------------------------------------------------- F
G = Part("F", 3, "Unknown constants", "Turn each sentence about the model into an equation for its constants.",
         "Find or bound the constants of a model from conditions on its predictions.",
         "A sentence about a miss gives a predicted value. A sentence about a change gives the slope. Solve for the constants last.")


@G.kind("multi-step", 3, [((2, 10, 3), (6, 27, -2)), ((5, 40, -2), (15, 17, 1)), ((4, 11, 1), (10, 18, -3))])
def _(p, q):
    P_, Q_ = (p[0], p[1] + p[2]), (q[0], q[1] + q[2])
    a = Q(Q_[1] - P_[1], Q_[0] - P_[0])
    b = P_[1] - a * P_[0]
    s = lambda t: f"At $x = {t[0]}$ the actual value is ${t[1]}$, and the prediction is ${abs(t[2])}$ too {'high' if t[2] > 0 else 'low'}."
    w = lambda u, v: (Q(v[1] - u[1], v[0] - u[0]), u[1] - Q(v[1] - u[1], v[0] - u[0]) * u[0])
    return E(f"A linear model is used for some data. {s(p)} {s(q)} Write the model in the form $y = mx + b$.",
             Y(a, b), [(Y(*w((p[0], p[1] - p[2]), (q[0], q[1] - q[2]))), "residual-order", "The misses were used in the opposite direction."), (Y(*w(p, q)), "point-not-line", "This line passes through the two data points, so it does not miss them."), (Y(a, P_[1]), "intercept-kept", "This constant is the prediction at the first $x$, not at $0$."), (Y(a, b + 1), "arith")],
             f"The model passes through {pt(P_)} and {pt(Q_)}. The slope is ${'-' if a < 0 else ''}{F(abs(Q_[1] - P_[1]), Q_[0] - P_[0])} = {n_(a)}$, and $b = {P_[1]} - {br(a)} \\cdot {P_[0]} = {n_(b)}$.".replace(f"- {n_(a)} \\cdot", f"- {n_(a)} \\cdot"),
             "What two values does the model predict?", [eq(f"{S(a)}*{p[0]}+({S(b)})-{p[1]}", p[2]), eq(f"{S(a)}*{q[0]}+({S(b)})-{q[1]}", q[2])])


@G.kind("reverse", 2, [("The number of bacteria in a sample after $t$ hours is modeled by $N = 200(1.5)^{\\frac{t}{4}}$. After how many hours does the model predict $450$ bacteria?", 200, Q(3, 2), 4, 450),
                       ("The amount of a medicine in the blood, in milligrams, after $t$ hours is modeled by $N = 640(0.5)^{\\frac{t}{3}}$. After how many hours does the model predict $80$ milligrams?", 640, Q(1, 2), 3, 80),
                       ("The number of members of a club after $t$ years is modeled by $N = 50(1.2)^{\\frac{t}{2}}$. After how many years does the model predict $72$ members?", 50, Q(6, 5), 2, 72)])
def _(st, a, r, d, v):
    k = next(i for i in range(1, 9) if a * r ** i == v)
    x = k * d
    lin = Q(v - a) / (a * r - a) * d
    return E(st, m(x), ws((k, "stops-early", "This is the exponent. Now find $t$."), (Q(k, d), "wrong-way", "Multiply the exponent by the number under $t$."), (lin, "same-amount") if lin.q < 9 else (x + d, "arith"), (x + 1, "arith"), (x - 1, "arith")),
             f"Divide by ${a}$: ${n_(r)}^{{\\frac{{t}}{{{d}}}}} = {n_(Q(v, a))} = {n_(r)}^{k}$. So $\\frac{{t}}{{{d}}} = {k}$ and $t = {x}$. You can also graph the model and read where it reaches ${v}$.",
             f"What power of ${n_(r)}$ do you need?", [eq(f"{a}*{S(r)}**({x}/{d})", v)])


@G.kind("multi-step", 3, [(100, Q(6, 5), 2020, 2022), (80, Q(3, 2), 2015, 2017), (40, Q(2), 2010, 2007)])
def _(a, r, y0, y1):
    d = y1 - y0
    na = a * r ** d
    f = lambda c, v, e="s": f"$P = {n_(c)} \\cdot {n_(v)}^{e}$"
    return E(f"The model $P = {a} \\cdot {n_(r)}^t$ gives the number of users of a website, in thousands, $t$ years after ${y0}$. Write the same model with $s$, the number of years after ${y1}$. Use the form $P = a \\cdot b^s$.",
             f(na, r), [(f(a, r), "intercept-kept", "The constant is the prediction for the new starting year, so it changes."), (f(a / r ** d, r), "wrong-way") if Q(a / r ** d).q == 1 else (f(a * r, r), "wrong-factor"), (f(a, r ** abs(d)), "wrong-factor", "The factor for one year stays the same."), (f(a + a * (r - 1) * d if a + a * (r - 1) * d > 0 else a * r, r), "same-amount")],
             f"Here $t = s {pm(d)}$. So $P = {a} \\cdot {n_(r)}^{{s {pm(d)}}} = {a} \\cdot " + (f"{n_(r)}^{{{d}}}" if d > 0 else F(1, f"{n_(r)}^{{{-d}}}")) + f" \\cdot {n_(r)}^s = {n_(na)} \\cdot {n_(r)}^s$.",
             f"What does the model predict for the year ${y1}$?", [f"Eq(simplify({a}*{S(r)}**(s+({d})) / ({S(na)}*{S(r)}**s)), 1)"])


@G.kind("multi-step", 3, [(2, ((1, 9), (3, 10), (5, 18), (6, 17)), "g"), (3, ((2, 11), (4, 20), (5, 18), (7, 28)), "l"), (-2, ((1, 20), (4, 17), (6, 9), (8, 10)), "g")])
def _(a, ps, how):
    cs = [v - a * u for u, v in ps]
    x = min(cs) if how == "g" else max(cs)
    o = max(cs) if how == "g" else min(cs)
    g = how == "g"
    return E(f"The model $y = {ln(a, 1).replace('+ 1', '+ b')}$ must never predict {'more' if g else 'less'} than the actual value for any point in the table. What is the {'greatest' if g else 'least'} possible value of $b$?" + table(["$x$", *[m(u) for u, _ in ps]], [["$y$", *[m(v) for _, v in ps]]]),
             m(x), ws((o, "one-input", "With this value the condition fails at another point."), *[(c, "one-input", "With this value the condition fails at another point." if (c > x) == g else "A better value is possible.") for c in cs if c not in (x, o)], (x - 1 if g else x + 1, "arith", "A better value is possible."), (x + 1 if g else x - 1, "arith", "Check every point with this value.")),
             f"At each point ${ln(a, 1).replace('+ 1', '+ b')}$ must be at {'most' if g else 'least'} $y$, so $b$ must be at {'most' if g else 'least'} $y {pm(-a)}x$. These values are {', '.join(m(c) for c in cs)}, and the {'least' if g else 'greatest'} of them is ${x}$.",
             "Find the condition on $b$ from each point.", [f"Eq({'Min' if g else 'Max'}({', '.join(f'{v}-({a})*{u}' for u, v in ps)}), {x})"])


@G.kind("multi-step", 2, [(2, (3, 11), (8, 17)), (-1, (2, 15), (7, 6)), (Q(3, 2), (4, 10), (10, 16))])
def _(a, p, q):
    c, d = p[1] - Q(a) * p[0], q[1] - Q(a) * q[0]
    b = (c + d) / 2
    e = abs(c - b)
    body = ln(a, 1).replace("+ 1", "+ b")
    return E(f"The line $y = {body}$ passes below the point {pt(p)} and above the point {pt(q)}. The vertical distance from the line to each point is the same. What is the value of $b$?",
             m(b), ws((c, "one-input", "This line passes through the first point."), (d, "one-input", "This line passes through the second point."), (e, "stops-early", "This is the distance to each point."), (c - d, "stops-early", "This is the sum of the two distances."), (b + 1, "arith")),
             f"The line passes through the first point when $b = {n_(c)}$ and through the second when $b = {n_(d)}$. For equal distances, $b$ is halfway between: $b = {n_(b)}$.",
             "Write the two distances using $b$.", [f"Eq({p[1]}-({S(a)}*{p[0]}+{S(b)}), ({S(a)}*{q[0]}+{S(b)})-{q[1]})", f"{p[1]}-({S(a)}*{p[0]}+{S(b)}) > 0"])


@G.kind("multi-step", 3, [(10, 4, 15, 8, 1, 2), (7, 2, 15, 9, 1, 3), (8, 3, -10, 2, 9, 2)])
def _(u, v, d, p, q, k):
    a = Q(d, u - v)
    b = (a * p - k * a * q) / (k - 1)
    f = lambda t: a * t + b
    assert f(p) == k * f(q) and f(q) > 0
    word = {2: "twice", 3: "three times"}[k]
    return E(f"For a linear model, the prediction at $x = {u}$ is ${abs(d)}$ {'more' if d > 0 else 'less'} than the prediction at $x = {v}$. The prediction at $x = {p}$ is {word} the prediction at $x = {q}$. What does the model predict at $x = 0$?",
             m(b), ws((f(q), "stops-early", f"This is the prediction at $x = {q}$."), (f(p), "stops-early", f"This is the prediction at $x = {p}$."), (a, "stops-early", "This is the slope of the model."), (b + 1, "arith")),
             f"The slope is ${'-' if d < 0 else ''}{F(abs(d), u - v)} = {n_(a)}$, so the model is $y = {ln(a, 1).replace('+ 1', '+ b')}$. Then ${n_(a * p)} + b = {k}({n_(a * q)} + b)$, which gives $b = {n_(b)}$.",
             "Find the slope from the first sentence.", [eq(f"({S(a)}*{u}+{S(b)})-({S(a)}*{v}+{S(b)})", d), f"Eq({S(a)}*{p}+{S(b)}, {k}*({S(a)}*{q}+{S(b)}))"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Draw a small sketch first, then calculate.",
         "Combine several facts about models and data.",
         "Name the unknown numbers, write one equation for each fact, and check the result against every fact.")


@Z.kind("compare", 4, [(40, 60, 3, 6), (16, 36, 2, 4), (80, 40, 2, 4)])
def _(a, b, d, t):
    lin = a + Q(b - a, d) * t
    ex = a * Q(b, a) ** Q(t, d)
    x = abs(ex - lin)
    return E(f"A linear model and an exponential model both predict ${a}$ on day $0$ and ${b}$ on day ${d}$. By how much do their predictions for day ${t}$ differ?",
             m(x), ws((ex, "stops-early", "This is the prediction of the exponential model."), (lin, "stops-early", "This is the prediction of the linear model."), (0, "wrong-idea", "The models agree on two days, but not on all days."), (abs(b - a), "stops-early", "This is the change over the first days."), (x + 1, "arith"), (x + 5, "arith")),
             f"In each further ${d}$ days the linear model {'adds' if b > a else 'subtracts'} ${abs(b - a)}$, so it gives ${n_(lin)}$. The exponential model multiplies by ${rat(Q(b, a))}$, so it gives ${n_(ex)}$. The difference is ${n_(x)}$.",
             f"What does each model do to the prediction in every ${d}$ days?", [eq(f"Abs({a}*Rational({b},{a})**({t}/{d}) - ({a}+Rational({b - a},{d})*{t}))", x)])


@Z.kind("multi-step", 5, [((1, 1), (2, 5), (3, 8)), ((1, 2), (2, 4), (5, 7)), ((1, 5), (2, 4), (3, 5))])
def _(*ps):
    ps = [tuple(p) for p in ps]
    sxy, sxx = sum(p[0] * p[1] for p in ps), sum(p[0] ** 2 for p in ps)
    syy = sum(p[1] ** 2 for p in ps)
    k = Q(sxy, sxx)
    r = lambda p: f"({p[1]} - {'' if p[0] == 1 else p[0]}k)^2"
    return E(f"The model $y = kx$ is used for the data points {pts(ps)}. For what value of $k$ is the sum of the squares of the three residuals as small as possible?",
             m(k), ws((Q(sum(p[1] for p in ps), sum(p[0] for p in ps)), "wrong-idea", "This makes the residuals add up to $0$, but the sum of their squares is not the smallest."), (Q(ps[-1][1], ps[-1][0]), "one-input", "This line passes through the last point only."), (Q(ps[0][1], ps[0][0]), "one-input", "This line passes through the first point only." if ps[1][1] * ps[0][0] != ps[0][1] * ps[1][0] else "This line passes through the first two points only."), (2 * k, "arith", "The lowest point of $ak^2 - bk + c$ is at $k = \\frac{b}{2a}$."), (k + 1, "arith")),
             f"The sum is ${' + '.join(r(p) for p in ps)} = {sxx}k^2 - {2 * sxy}k + {syy}$. This parabola in $k$ is lowest at $k = {F(2 * sxy, f'2 {chr(92)}cdot {sxx}')} = {n_(k)}$. You can also graph the sum and read its lowest point.",
             "Write the sum using $k$. What kind of expression is it?", [f"Eq(solve(diff({'+'.join(f'({p[1]}-{p[0]}*k)**2' for p in ps)}, k), k)[0], {S(k)})"])


@Z.kind("multi-step", 5, [((0, 5), (4, 7), (8, 17)), ((2, 20), (5, 18), (8, 8)), ((1, 4), (3, 10), (7, 10))])
def _(p, q, r):
    a = Q(r[1] - p[1], r[0] - p[0])
    b1 = p[1] - a * p[0]
    b2 = q[1] - a * q[0]
    b = (b1 + b2) / 2
    up = b1 > b2
    e = abs(b1 - b)
    return E(f"The line $y = mx + b$ passes {'below' if up else 'above'} the points {pt(p)} and {pt(r)} and {'above' if up else 'below'} the point {pt(q)}. Its vertical distance from each of the three points is the same. Write the equation of the line.",
             Y(a, b), [(Y(a, b1), "one-input", "This line passes through the first and the last point."), (Y(a, b2), "one-input", "This line passes through the middle point."), (Y(Q(q[1] - p[1], q[0] - p[0]), p[1] - Q(q[1] - p[1], q[0] - p[0]) * p[0]), "one-input", "This line passes through the first two points."), (Y(a, b + 1), "arith")],
             f"The line misses {pt(p)} and {pt(r)} by the same amount on the same side, so it is parallel to the line through them: $m = {n_(a)}$. That line has $b = {n_(b1)}$, and the parallel line through {pt(q)} has $b = {n_(b2)}$. The line we want is halfway between them, so $b = {n_(b)}$.",
             "Compare the first and the last point. What do they tell you about the slope?",
             [f"Eq({p[1]}-({S(a)}*{p[0]}+{S(b)}), {r[1]}-({S(a)}*{r[0]}+{S(b)}))", f"Eq({p[1]}-({S(a)}*{p[0]}+{S(b)}), -({q[1]}-({S(a)}*{q[0]}+{S(b)})))", f"{p[1]}-({S(a)}*{p[0]}+{S(b)}) {'>' if up else '<'} 0"])


@Z.kind("figure", 4, [(((1, 60), (2, 65), (3, 70)), ((5, 30), (6, 35), (7, 40)), (0, 8), (20, 80), 5), (((1, 40), (2, 45), (3, 50)), ((6, 20), (7, 25), (8, 30)), (0, 9), (10, 60), 5), (((1, 30), (2, 25), (3, 20)), ((6, 60), (7, 55), (8, 50)), (0, 9), (10, 70), 5)])
def _(g, h, x, y, ys):
    a, b = g[1], h[1]
    s = Q(b[1] - a[1], b[0] - a[0])
    inn = g[1][1] - g[0][1]
    return E("The scatterplot shows data for two groups, $A$ and $B$, with three points each. For each group, find the point given by the mean of the $x$-values and the mean of the $y$-values. What is the slope of the line through these two points?",
             m(s), ws((inn, "one-input", "This is the slope inside each group, not between the groups."), (1 / s, "slope-upside-down"), (-s, "sign"), (b[1] - a[1], "stops-early", "This is the change in $y$. Divide by the change in $x$."), (s + 1, "arith")),
             f"The means are {pt(a)} for group $A$ and {pt(b)} for group $B$. The slope is $\\frac{{{b[1]} - {a[1]}}}{{{b[0]} - {a[0]}}} = {n_(s)}$. Inside each group the trend goes {'up' if inn > 0 else 'down'}, but from one group to the other it goes {'down' if inn > 0 else 'up'}. Mixing groups can turn a trend around.",
             "Find the middle of each group first.", [eq(f"({cx([p[1] for p in h])}/3-{cx([p[1] for p in g])}/3)/({cx([p[0] for p in h])}/3-{cx([p[0] for p in g])}/3)", s)],
             fig=sc([*[(*p, "A") for p in g], *[(*p, "B") for p in h]], x, y, "x", "y", 1, ys))


PARTS = [A, B, C, D, E_, G, Z]
