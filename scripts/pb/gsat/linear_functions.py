# -*- coding: utf-8 -*-
"""SAT · Linear Functions (English only).

Skill: run a linear rule forwards and backwards, write it from words, a graph, a
table or two values, say what each number means, and use constant change.
What goes wrong: f(x + 3) read as f(x) + 3, the rate and the starting value
swapped, the first row of a table taken for f(0), rise and run upside down, a
shift inside the brackets treated like one outside, the crossing value given for
the crossing input.
Can do it: works back to an unknown constant, moves between story, table, graph
and rule, and uses equal steps instead of long algebra.
"""
from bank_kit import WHY, E, Part, Q, S, dec, geo_fig, lin, par, plane, pt, rat, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "linear-functions", "sat-lf"
TITLE = "Linear Functions"
BLURB = "Function notation forwards and backwards, rules from words, graphs and tables, what each number means, and unknown constants."
MASTERY = {
    "skill": "Write, read and compare linear functions given by a rule, a graph, a table or a story, and find unknown constants in them.",
    "mistakes": [
        "Reading $f(x + 3)$ as $f(x) + 3$.",
        "Mixing up the rate of change and the starting value.",
        "Taking the first output in a table for $f(0)$.",
        "Dividing the change in input by the change in output.",
        "Giving the output where the question asks for the input.",
    ],
    "canDo": "Moves freely between story, table, graph and rule, uses constant change to skip long algebra, and works back to an unknown constant.",
}
WHY.update({
    "sign": "A sign was lost in the working.",
    "forward": "That uses the given output as an input. Set the rule equal to it and solve instead.",
    "whole-input": "The whole input goes in place of $x$, in brackets, and the coefficient multiplies all of it.",
    "rate-start": "The rate of change and the starting value are mixed up.",
    "output-for-input": "That is the value of the function there. The question asks for something else.",
    "upside-down": "The slope is upside down. Divide the change in output by the change in input.",
    "first-row": "The first row is not $f(0)$. Step back to an input of $0$.",
    "stopped-early": "That is a step on the way, not the final answer.",
    "inside-outside": "A change inside the brackets acts on the input, not on the output.",
    "wrong-way": "The change was made in the wrong direction.",
    "constant-too": "Check what happens to the constant term as well.",
    "one-step": "The inputs in this table do not go up by $1$. Look at the size of the step.",
    "not-proportional": "The output is not proportional to the input, because the starting value is not zero.",
    "units": "The two amounts are in different units. Convert first.",
    "arith": "There is a slip in the arithmetic.",
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def fx(m, b, f="f", x="x"):
    return f"${f}({x}) = {lin(m, b, x)}$"


def dl(m, b, x):
    """mx + b with decimals."""
    m, b = Q(m), Q(b)
    t = x if m == 1 else dec(m) + x
    return t if b == 0 else f"{t} {'-' if b < 0 else '+'} {dec(abs(b))}"


def row(head, xs):
    return [head, *[f"${x if isinstance(x, str) else rat(x)}$" for x in xs]]


def tab(top, xs, bottom, ys):
    """A table lying on its side: inputs above, outputs below."""
    return table(row(top, xs), [row(bottom, ys)])


def on_grid(m, b, *xs):
    assert all((Q(m) * x + Q(b)).q == 1 for x in xs), (m, b, xs)


# ---------------------------------------------------------------- A
A = Part("A", 1, "Inputs and outputs", "$f(x)$ is the output for the input $x$. Decide first which of the two you are given.",
         "Evaluate a linear function at a number or an expression, and find the input for a given output.",
         "Input given: substitute. Output given: set the rule equal to it and solve.")


@A.kind("direct", 1, [(20, 3, 2, -4), (6, 5, 4, -2), (1, 4, 3, -5)])
def _(a, b, c, x):
    v = Q(a - b * x, c)
    return E(f"The function $f$ is defined by $f(x) = \\frac{{{a} - {b}x}}{{{c}}}$. What is the value of $f({x})$?",
             n(v), [(n(Q(a + b * x, c)), "sign", f"Subtracting ${b} \\cdot ({x})$ adds ${-b*x}$. The number in the numerator should grow."),
                    (n(a - b * x), "stopped-early", f"That is the numerator only. It still has to be divided by ${c}$."),
                    (n(a - Q(b * x, c)), "arith", f"The whole numerator is divided by ${c}$, not only its second term.")],
             f"$f({x}) = \\frac{{{a} - {b} \\cdot ({x})}}{{{c}}} = \\frac{{{a - b*x}}}{{{c}}} = {rat(v)}$.",
             f"Put $({x})$, with its brackets, in place of $x$.", [f"Eq(({a}-{b}*x)/{c}, {S(v)}).subs(x, {x})"])


@A.kind("figure", 1, [(-2, 3, -1), (Q(1, 2), 1, -1), (Q(-3, 2), 1, 4)])
def _(m, b, v):
    x = Q(v - b) / Q(m)
    on_grid(m, b, x, 0)
    return E(f"The graph of the linear function $f$ is shown. For what value of $x$ is $f(x) = {v}$?",
             n(x), [(n(Q(m) * v + b), "forward", f"That is $f({v})$. Here ${v}$ is an output, so look for it on the $y$-axis."),
                    (n(-x), "sign", "Check on which side of the $y$-axis the point lies."),
                    (n(b), "output-for-input", "That is $f(0)$, the height where the line crosses the $y$-axis.")],
             f"Find ${v}$ on the $y$-axis and go across to the line. The point is ${pt(x, v)}$, so $x = {rat(x)}$.",
             f"The output is a height. Start from ${v}$ on the $y$-axis.",
             [f"Eq({S(m)}*({S(x)})+({b}), {v})"], fig=plane(lines=[(m, b)]))


@A.kind("find-the-mistake", 2, [("Dana", 5, 2, 3), ("Marco", 4, -7, 2), ("Aiko", -3, 1, 4)])
def _(who, m, b, h):
    return E(f"For $f(x) = {lin(m, b)}$, {who} writes $f(x + {h}) = {lin(m, b + h)}$. This is wrong. Write the correct $f(x + {h})$ in the form $mx + b$.",
             f"${lin(m, m*h + b)}$",
             [(f"${lin(m, b + h)}$", "whole-input", f"This is $f(x) + {h}$, the same mistake again. The number ${h}$ belongs to the input."),
              (f"${lin(m, m*h)}$", "constant-too", "The constant term of $f$ was left out."),
              (f"${lin(m, m*h + 2*b)}$", "whole-input", f"This is $f(x) + f({h})$. The constant term is added only once.")],
             f"$f(x + {h}) = {m}(x + {h}) {sg(b)} = {lin(m, m*h)} {sg(b)} = {lin(m, m*h+b)}$.",
             f"Write $(x + {h})$ in brackets in place of $x$, then expand.",
             [f"Eq(expand(({m}*x+({b})).subs(x, x+{h})), {m}*x+({m*h+b}))"])


@A.kind("reverse", 2, [(3, -10), (-2, 12), (Q(1, 2), 6)])
def _(m, b):
    x = Q(b) / (1 - Q(m))
    return E(f"The function $f$ is defined by $f(x) = {lin(m, b)}$. For one number, the output of $f$ is equal to the input. What is this number?",
             n(x), [(n(-Q(b) / Q(m)), "stopped-early", "At this input the output is $0$, not the input itself."),
                    (n(b), "output-for-input", "That is $f(0)$. Its input is $0$, so the two are not equal."),
                    (n(-Q(b) / (Q(m) + 1)), "sign", "When $x$ moves to the other side it is subtracted, not added."),
                    (n(-x), "sign")],
             f"Output equal to input means ${lin(m, b)} = x$. Then ${lin(1 - Q(m), 0)} = {b}$ and $x = {rat(x)}$.",
             "Call the number $x$. Its output is $f(x)$, and this must equal $x$.",
             [f"Eq({S(m)}*({S(x)})+({b}), {S(x)})"])


@A.kind("multi-step", 2, [(3, -6), (-2, 5), (4, 6)])
def _(m, b):
    a = Q(-2 * b, m)
    return E(f"The function $f$ is defined by $f(x) = {lin(m, b)}$. For what value of $a$ is $f(2a) = 3f(a)$?",
             n(a), [(n(0), "constant-too", f"The $3$ multiplies all of $f(a)$, the constant ${b}$ too."),
                    (n(-a), "sign"),
                    (n(a / 2), "stopped-early", "This input makes $f(a) = 0$, but then $f(2a)$ is not $0$.")],
             f"${lin(2*m, b, 'a')} = 3({lin(m, b, 'a')}) = {lin(3*m, 3*b, 'a')}$. So ${lin(m, 0, 'a')} = {-2*b}$ and $a = {rat(a)}$.",
             "Write both sides with the rule. Keep the brackets on the right.",
             [f"Eq({m}*2*({S(a)})+({b}), 3*({m}*({S(a)})+({b})))"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "What the numbers mean", "In $f(x) = mx + b$, $m$ is the change for each unit of $x$ and $b$ is the value at $x = 0$.",
         "Read the rate of change and the starting value of a model in context.",
         "Ask of each number: does it repeat with every unit, or is it there from the start?")


@B.kind("direct", 1, [("A candle is $h(t) = 24 - 1.5t$ centimetres tall after burning for $t$ hours. By how many centimetres does it get shorter every $4$ hours?", 24, Q(3, 2), 4, "h"),
                      ("After $t$ hours of use, the charge of a phone is $B(t) = 96 - 8t$ percent. By how many percentage points does the charge fall every $3$ hours?", 96, 8, 3, "B"),
                      ("After $t$ minutes, a tank holds $V(t) = 500 - 12.5t$ litres of water. How many litres leave the tank every $6$ minutes?", 500, Q(25, 2), 6, "V")])
def _(st, a, r, k, f):
    return E(st, d(r * k), [(d(a - r * k), "output-for-input", f"That is ${f}({k})$, the amount that is left."),
                            (d(r), "stopped-early", "That is the change for one unit of time only."),
                            (n(a), "rate-start", "That is the starting value. It does not say how fast the amount changes.")],
             f"The coefficient of $t$ gives the change for one unit of time, ${dec(r)}$. For ${k}$ units it is ${k} \\cdot {dec(r)} = {dec(r*k)}$.",
             "The starting value does not matter here. Use only the number that multiplies $t$.",
             [f"Eq(({a}-{S(r)}*5)-({a}-{S(r)}*(5+{k})), {S(r*k)})"])


@B.kind("figure", 1, [("a taxi ride", "distance (km)", "kilometre", 4, Q(3, 2), (0, 8), (0, 16), 1), ("a boat rental", "time (hours)", "hour", 6, Q(5, 2), (0, 8), (0, 26), 2), ("a courier", "mass (kg)", "kilogram", 3, Q(3, 4), (0, 8), (0, 10), 1)])
def _(what, xl, u, b, m, X, Y, st):
    v = b + 4 * m
    assert v.q == 1 and v % st == 0 and b % st == 0
    return E(f"The graph shows the cost of {what}. How many dollars does each extra {u} add to the cost?",
             d(m), [(n(b), "rate-start", "That is the cost at $0$. It is paid once, not again and again."),
                    (d(v / 4), "not-proportional", f"That divides the whole cost by the number of units. Take away the starting ${b}$ dollars first."),
                    (n(1 / m), "upside-down")],
             f"The line passes through ${pt(0, b)}$ and ${pt(4, v)}$. The slope is $\\frac{{{v} - {b}}}{{4}} = {dec(m)}$ dollars for each {u}.",
             "Pick two points where the line crosses the corners of the grid.",
             [f"Eq(Rational({v}-{b}, 4-0), {S(m)})"], fig=plane(x=X, y=Y, data=True, xStep=1, yStep=st, xLabel=xl, yLabel="cost (dollars)", lines=[(m, b)]))


@B.kind("figure", 2, [("bike", 3, 2, (2, 5, 9)), ("meeting room", 10, 4, (3, 4, 8)), ("kayak", 15, 6, (2, 6, 7))])
def _(what, b, m, xs):
    y = [m * x + b for x in xs]
    return E(f"Renting a {what} costs a fixed fee plus the same amount for every hour. The table shows three rentals.{tab('Hours', xs, 'Cost (dollars)', y)}What is the fixed fee, in dollars?",
             n(b), [(n(y[0]), "first-row", f"That is the cost of ${xs[0]}$ hours, and it includes those hours."), (n(m), "rate-start", "That is the price of one hour."),
                    (n(b + m), "stopped-early", "That is the fee together with one hour.")],
             f"From ${xs[0]}$ to ${xs[1]}$ hours the cost grows by ${y[1]-y[0]}$ dollars, so one hour costs ${m}$ dollars. The fee is ${y[0]} - {xs[0]} \\cdot {m} = {b}$ dollars.",
             "First find the price of one hour. Look at the number of hours between two columns.",
             [f"Eq({y[0]} - {xs[0]}*Rational({y[2]-y[0]}, {xs[2]-xs[0]}), {b})"])


@B.kind("explain", 2, [("boat trip", 80, 18, 2), ("pottery class", 120, 15, 4), ("museum tour", 65, 9, 3)])
def _(what, a, r, k):
    return E(f"For a group of $n$ people, with $n \\ge {k}$, a {what} costs $C(n) = {a} + {r}(n - {k})$ dollars. What does the number ${a}$ represent?",
             f"total cost for ${k}$ people",
             [("price for each person", "rate-start", f"The amount that repeats for each person is ${r}$."),
              ("booking fee before any people are counted", "first-row", f"The part ${r}(n - {k})$ is zero at $n = {k}$, not at $n = 0$."),
              (f"extra charge for each person after the first ${k}$", "rate-start", f"That is the meaning of ${r}$.")],
             f"At $n = {k}$ the second part is $0$, so $C({k}) = {a}$. The number ${a}$ is the total cost for ${k}$ people.",
             f"For which $n$ is the part ${r}(n - {k})$ equal to zero?", [f"Eq(solve(Eq({a}+{r}*(n-{k}), {a}), n)[0], {k})"])


@B.kind("explain", 2, [("After a drive of $d$ kilometres, a car has $G(d) = 48 - \\frac{d}{12}$ litres of fuel left. How many kilometres does the car drive on each litre?", 48, 12, "kilometres", "kilometre"),
                       ("After $n$ pages, a printer has $P(n) = 100 - \\frac{n}{25}$ percent of its ink left. How many pages does it print for each $1\\%$ of ink?", 100, 25, "pages", "page"),
                       ("After $t$ seconds, a leaking bucket holds $W(t) = 9 - \\frac{t}{40}$ litres. How many seconds does it take to lose each litre?", 9, 40, "seconds", "second")])
def _(st, a, k, u, one):
    return E(st, n(k), [(n(Q(1, k)), "upside-down", f"That is the amount lost for each {one}. The question asks the opposite."),
                        (n(a * k), "stopped-early", "That is what the whole starting amount is enough for, not one unit of it."),
                        (n(a), "rate-start", "That is the starting amount.")],
             f"The amount falls by $\\frac{{1}}{{{k}}}$ for each {one}. So it falls by $1$ for every ${k}$ {u}.",
             "How large must the fraction be for the amount to fall by exactly $1$?",
             [f"Eq(solve(Eq({a}-x/{k}, {a}-1), x)[0], {k})"])


@B.kind("recall", 2, [("At $h$ kilometres above sea level, the air temperature is $T(h) = 18 - 6.5h$ degrees Celsius. A climber goes $400$ metres higher. By how many degrees does the temperature fall?", 18, Q(-13, 2), 400, 1000, "metres to kilometres"),
                      ("After $t$ hours, a pool holds $V(t) = 250 + 80t$ litres of water. How many litres flow into it in $45$ minutes?", 250, Q(80), 45, 60, "minutes to hours"),
                      ("Sending a parcel of $w$ kilograms costs $C(w) = 5 + 6w$ dollars. How many dollars more does a parcel cost if it is $250$ grams heavier?", 5, Q(6), 250, 1000, "grams to kilograms")])
def _(st, a, r, k, u, how):
    v = abs(r) * Q(k, u)
    return E(st, d(v), [(d(abs(r) * k), "units"), (d(abs(r)), "units", "That is the change for one whole unit of the input. The step here is smaller."),
                        (d(a + r * Q(k, u)), "output-for-input", "That is a value of the function. Only the change is asked for.")],
             f"Change {how}: $\\frac{{{k}}}{{{u}}} = {dec(Q(k, u))}$. The change in the output is ${dec(abs(r))} \\cdot {dec(Q(k, u))} = {dec(v)}$.",
             "Compare the unit of the input in the rule with the unit in the question.",
             [f"Eq(Abs({S(r)}*(3+Rational({k},{u}))-{S(r)}*3), {S(v)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Writing the rule", "Write the function only. There is nothing else to calculate.",
         "Write a linear function from words, two values, a graph or a pattern.",
         "Find the change for one unit of the input, then the output at the input $0$.")


@C.kind("stripped-drill", 2, [("A tank holds $60$ litres of water and loses $4$ litres every $3$ minutes. Write the volume $V(t)$, in litres, after $t$ minutes", 60, -4, 3, "V", "t"),
                              ("A plant is $25$ centimetres tall and grows $5$ centimetres every $2$ weeks. Write its height $H(w)$, in centimetres, after $w$ weeks", 25, 5, 2, "H", "w"),
                              ("A laptop is charged to $90$ percent and loses $8$ percentage points every $3$ hours. Write its charge $C(t)$, in percent, after $t$ hours", 90, -8, 3, "C", "t")])
def _(st, b, a, k, f, x):
    m = Q(a, k)
    A_ = lambda p, q: f"${f}({x}) = {lin(p, q, x)}$"
    return E(f"{st}, in the form ${f}({x}) = m{x} + b$.", A_(m, b),
             [(A_(1 / m, b), "upside-down"), (A_(a, b), "units", f"The change ${abs(a)}$ happens in ${k}$ units of time, not in one."), (A_(-m, b), "wrong-way", "Check whether the amount grows or falls.")],
             f"In one unit of time the amount changes by $\\frac{{{a}}}{{{k}}}$. It starts at ${b}$. So {A_(m, b)}.",
             f"The change is given for ${k}$ units of time. How much is it for one?",
             [f"Eq(({b}+{S(m)}*x).subs(x, {k})-{b}, {a})"])


@C.kind("direct", 2, [(-2, 7, 4, -2), (3, 1, 9, 5), (-4, -3, 2, 12)])
def _(p, q, r, s):
    m = Q(s - q, r - p)
    b = q - m * p
    return E(f"The function $f$ is linear, $f({p}) = {q}$ and $f({r}) = {s}$. Write $f(x)$ in the form $f(x) = mx + b$.",
             fx(m, b), [(fx(m, q), "first-row", f"${q}$ is the output at $x = {p}$, not at $x = 0$."), (fx(-m, q + m * p), "sign", "Does the output grow or fall as $x$ grows?"),
                        (fx(m, s), "first-row", f"${s}$ is the output at $x = {r}$, not at $x = 0$.")],
             f"$m = \\frac{{{s} {sg(-q)}}}{{{r} {sg(-p)}}} = {rat(m)}$. From $f({p}) = {q}$: ${q} = {rat(m*p)} + b$, so $b = {rat(b)}$.",
             "The two values are two points of the line. Find the slope first.",
             [f"Eq({S(m)}*({p})+({S(b)}), {q})", f"Eq({S(m)}*({r})+({S(b)}), {s})"])


@C.kind("figure", 2, [(Q(2, 3), Q(-1, 3), -1, 5), (Q(-3, 2), Q(1, 2), -1, 3), (Q(3, 4), Q(-1, 2), -2, 6)])
def _(m, b, p, r):
    on_grid(m, b, p, r)
    P1, P2 = (p, m * p + b), (r, m * r + b)
    return E("The graph of the linear function $f$ passes through the two marked points. Write $f(x)$ in the form $f(x) = mx + b$.",
             fx(m, b), [(fx(1 / m, b), "upside-down"), (fx(m, -b), "sign", "Look at whether the line crosses the $y$-axis above or below the origin."), (fx(-m, b), "sign", "Look at whether the line rises or falls from left to right.")],
             f"The points are ${pt(*P1)}$ and ${pt(*P2)}$, so $m = \\frac{{{P2[1]-P1[1]}}}{{{r-p}}} = {rat(m)}$. Then $b = {P1[1]} - {par(m)} \\cdot {par(p)} = {rat(b)}$.",
             "The line does not cross the $y$-axis at a corner of the grid, so calculate $b$ from one of the points.",
             [f"Eq({S(m)}*({p})+({S(b)}), {P1[1]})", f"Eq({S(m)}*({r})+({S(b)}), {P2[1]})"],
             fig=plane(lines=[(m, b)], points=[tuple(map(int, P1)), tuple(map(int, P2))]))


@C.kind("recall", 2, [("A shop takes $20\\%$ off the price of a jacket and then adds $6$ dollars for delivery. The price is $p$ dollars. Write the total $T(p)$", "p", -20, 6),
                      ("A shop takes $15\\%$ off the price of a chair and then adds $9$ dollars for delivery. The price is $p$ dollars. Write the total $T(p)$", "p", -15, 9),
                      ("A restaurant adds a service charge of $10\\%$ to a bill of $p$ dollars. Then the guest uses a voucher worth $5$ dollars. Write the total $T(p)$", "p", 10, -5)])
def _(st, x, c, k):
    m = 1 + Q(c, 100)
    A_ = lambda p, q: f"$T(p) = {dl(p, q, x)}$"
    return E(f"{st}, in dollars, in the form $T(p) = mp + b$, with $m$ as a decimal.", A_(m, k),
             [(A_(abs(Q(c, 100)), k), "stopped-early", f"${abs(c)}\\%$ of the price is only the part that is {'taken off' if c < 0 else 'added'}."),
              (A_(m, m * k), "constant-too", f"The ${abs(k)}$ dollars come after the percentage, so they do not change with it."),
              (A_(1, c + k), "units", f"${abs(c)}\\%$ of the price is not ${abs(c)}$ dollars.")],
             f"After the change of ${abs(c)}\\%$ the price is ${dec(m)}p$. Then {'add' if k > 0 else 'subtract'} ${abs(k)}$: {A_(m, k)}.",
             f"What number must $p$ be multiplied by for the change of ${abs(c)}\\%$?",
             [f"Eq((x*(100+({c}))/100+({k})).subs(x, 40), {S(m*40+k)})"])


def sticks(kind):
    """A row of three squares or hexagons, or of five triangles: every stick once."""
    h = 3 ** 0.5 / 2
    P_, segs = {}, []

    def at(x, y):
        k = (round(x, 3), round(y, 3))
        return P_.setdefault(k, f"p{len(P_)}")

    def side(p, q):
        s = tuple(sorted((at(*p), at(*q))))
        if s not in segs:
            segs.append(s)
    if kind == "squares":
        cells = [[(i, 0), (i + 1, 0), (i + 1, 1), (i, 1)] for i in range(3)]
    elif kind == "triangles":
        cells = [[(i / 2, h * (i % 2)), (i / 2 + 1, h * (i % 2)), (i / 2 + 0.5, h * (1 - i % 2))] for i in range(5)]
    else:
        cells = [[(2 * h * i, 0), (2 * h * i + h, -0.5), (2 * h * i + 2 * h, 0), (2 * h * i + 2 * h, 1), (2 * h * i + h, 1.5), (2 * h * i, 1)] for i in range(3)]
    for c in cells:
        for p, q in zip(c, c[1:] + c[:1]):
            side(p, q)
    return len(cells), len(segs), geo_fig({i: p for p, i in P_.items()}, [seg(a, b) for a, b in segs], height=130)


@C.kind("figure", 2, [("squares", 4), ("triangles", 3), ("hexagons", 6)])
def _(kind, s):
    k, c, fig = sticks(kind)
    A_ = lambda p, q: f"$S(n) = {lin(p, q, 'n')}$"
    return E(f"Sticks of equal length make a row of {kind}. The picture shows a row of ${k}$. Write the number of sticks $S(n)$ in a row of $n$ {kind}, in the form $S(n) = mn + b$.",
             A_(s - 1, 1), [(A_(s, 0), "constant-too", "That counts every shared stick twice."), (A_(s - 1, 0), "constant-too", f"One of the {kind} alone needs ${s}$ sticks. Test $n = 1$."),
                            (A_(s, -1), "arith", f"With every new one, one more stick is shared. Count the picture: it has ${c}$ sticks.")],
             f"The first one needs ${s}$ sticks and each new one adds ${s-1}$. So $S(n) = {s} + {s-1}(n - 1) = {lin(s-1, 1, 'n')}$.",
             "How many new sticks does one more shape need?", [f"Eq({s-1}*{k}+1, {c})", f"Eq({s-1}*1+1, {s})"], fig=fig)


@C.kind("modelling", 2, [("Parking costs $20$ dollars in total for the first $3$ hours and $6$ dollars for each hour after that", 3, 20, 6, "h", "hours"),
                         ("A phone plan costs $18$ dollars a month with the first $5$ gigabytes included. Each gigabyte after that costs $4$ dollars", 5, 18, 4, "g", "gigabytes"),
                         ("A plumber charges $30$ dollars in total for the first $2$ hours and $7$ dollars for each hour after that", 2, 30, 7, "h", "hours")])
def _(st, k, a, m, x, u):
    A_ = lambda p, q: f"$C({x}) = {lin(p, q, x)}$"
    return E(f"{st}. Write the cost $C({x})$, in dollars, of ${x}$ {u} when ${x} \\ge {k}$, in the form $C({x}) = m{x} + b$.",
             A_(m, a - m * k), [(A_(m, a), "whole-input", f"The first ${k}$ {u} are paid for twice here."), (A_(m, a + m * k), "wrong-way", f"The number of extra {u} is ${x} - {k}$, not ${x} + {k}$."),
                                (A_(a, m), "rate-start")],
             f"There are ${x} - {k}$ extra {u}. $C({x}) = {a} + {m}({x} - {k}) = {lin(m, a-m*k, x)}$.",
             f"How many of the ${x}$ {u} cost ${m}$ dollars each?", [f"Eq(({m}*x+({a-m*k})).subs(x, {k}), {a})", f"Eq(({m}*x+({a-m*k})).subs(x, {k+4}), {a}+4*{m})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Constant change", "In a linear function, equal steps in $x$ always give equal steps in the output.",
         "Use constant change to move between values without writing the whole rule.",
         "Change in output $= m \\cdot$ change in input, wherever you start.")


@D.kind("multi-step", 2, [(10, 4, 15, 20, 6), (7, 1, -9, 3, -5), (9, 5, 6, 2, 12)])
def _(p, q, v, r, s):
    m = Q(v, p - q)
    w = m * (r - s)
    return E(f"The function $f$ is linear and $f({p}) - f({q}) = {v}$. What is the value of $f({r}) - f({s})$?",
             n(w), [(n(v + (r - s) - (p - q)), "arith", "The change in the output grows in the same ratio as the change in the input, not by the same number."),
                    (n(m), "stopped-early", "That is the slope, the change for one unit of $x$."), (n(-w), "sign", "Keep the order: the first input minus the second.")],
             f"The slope is $\\frac{{{v}}}{{{p-q}}} = {rat(m)}$. The new change in $x$ is ${r} - {par(s)} = {r-s}$, so the output changes by ${rat(m)} \\cdot {par(r-s)} = {rat(w)}$.",
             "The constant term cancels in a difference. What is the slope?",
             [f"Eq(({S(m)}*{p}+b)-({S(m)}*{q}+b), {v})", f"Eq(expand(({S(m)}*({r})+b)-({S(m)}*({s})+b)), {S(w)})"])


@D.kind("find-the-mistake", 2, [((-1, 1, 3, 5, 7), 3, 4, 2, 2), ((0, 3, 6, 9, 12), -2, 20, 1, -2), ((2, 6, 10, 14, 18), Q(1, 2), -3, 3, 1)])
def _(xs, m, b, i, e):
    y = [Q(m) * x + b for x in xs]
    z = [v + e if j == i else v for j, v in enumerate(y)]
    return E(f"The table should show values of a linear function $f$, but one output is wrong.{tab('$x$', xs, '$f(x)$', z)}What is the correct value of that output?",
             n(y[i]), [(n(z[i]), "stopped-early", "That is the wrong output itself. Find what should be there."), (n(y[i] + 2 * e), "wrong-way", "The correction goes in the wrong direction."),
                       (n(y[i - 1] + Q(m)), "one-step")],
             f"The outputs should change by ${rat(y[1]-y[0])}$ each time. Only $f({xs[i]}) = {rat(z[i])}$ breaks this. It should be ${rat(y[i])}$.",
             "Write down the change from each output to the next. Which two changes do not fit?",
             [f"Eq(({S(y[i-1])}+{S(y[i+1])})/2, {S(y[i])})", f"Eq({S(y[0])}+({xs[i]}-({xs[0]}))*{S((y[4]-y[0])/(xs[4]-xs[0]))}, {S(y[i])})"])


@D.kind("figure", 3, [(2, 7, 7, 3), (3, 4, 18, -4), (4, 10, -5, Q(3, 2))])
def _(p, q, y0, m):
    m = Q(m)
    y1, k = y0 + m * p, y0 + m * q
    return E(f"The table shows three values of the linear function $f$, where $a$ and $k$ are constants.{tab('$x$', ['a', f'a + {p}', f'a + {q}'], '$f(x)$', [y0, y1, 'k'])}What is the value of $k$?",
             n(k), [(n(y1 + m * p), "one-step", "The second step in $x$ is not the same size as the first."), (n(y1 + m * q), "wrong-way", f"The input $a + {q}$ is ${q}$ more than $a$, not than $a + {p}$."),
                    (n(m), "stopped-early", "That is the slope.")],
             f"When $x$ grows by ${p}$ the output changes by ${rat(y1-y0)}$, so the slope is ${rat(m)}$. Then $k = {y0} + {q} \\cdot {par(m)} = {rat(k)}$.",
             "You do not need $a$. Look only at how far apart the inputs are.",
             [f"Eq({y0}+{q}*Rational({y1-y0}, {p}), {S(k)})"])


@D.kind("multi-step", 3, [(3, 11, 40), (-2, 8, 18), (1, 6, 25)])
def _(p, q, s):
    mid = Q(p + q, 2)
    A_ = f"f({rat(mid)})" if mid.q == 1 else f"f({dec(mid)})"
    return E(f"The function $f$ is linear and $f({p}) + f({q}) = {s}$. What is the value of ${A_}$?",
             d(Q(s, 2)), [(n(s), "stopped-early", "That is the sum of two outputs, not one output."), (d(Q(s, 4)), "arith", "Half of the sum was halved once more."), (d(s - mid), "forward", "An input cannot be subtracted from a sum of outputs.")],
             f"The input ${dec(mid)}$ is halfway between ${p}$ and ${q}$. On a line its output is halfway between the two outputs: ${s} \\div 2 = {dec(Q(s, 2))}$.",
             f"Where does the input ${dec(mid)}$ lie between ${p}$ and ${q}$?",
             [f"Eq(expand(2*(m*{S(mid)}+b) - ((m*({p})+b)+(m*({q})+b))), 0)", f"Eq(2*{S(Q(s, 2))}, {s})"])


@D.kind("reverse", 3, [(3, 1, 2, (1, 3, 6)), (-4, 9, 3, (2, 5, 6)), (1, -5, -4, (-1, 2, 4))])
def _(m, b, k, xs):
    y = [(m + k) * x + b for x in xs]
    h = f"$f(x) {sg(k)}x$"
    return E(f"The function $f$ is linear. The table shows values of {h}.{tab('$x$', xs, h, y)}Write $f(x)$ in the form $f(x) = mx + b$.",
             fx(m, b), [(fx(m + k, b), "stopped-early", f"That is the rule for {h}. Take the term with ${rat(abs(k))}x$ away again."), (fx(m + 2 * k, b), "wrong-way", f"The term with ${rat(abs(k))}x$ has to be removed, not used once more."),
                        (fx(m + k, b - k), "whole-input", f"The part that was put in is ${rat(k)}x$, not the number ${rat(k)}$.")],
             f"From the table, {h} has slope $\\frac{{{y[1]} {sg(-y[0])}}}{{{xs[1]} {sg(-xs[0])}}} = {m+k}$ and equals ${lin(m+k, b)}$. So $f(x) = {lin(m+k, b)} {sg(-k)}x = {lin(m, b)}$.",
             "Find the rule for the second row first.", [f"Eq(({m}*x+({b})+({k})*x).subs(x, {x}), {v})" for x, v in zip(xs, y)])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "A new function from an old one", "A change outside the brackets acts on the output. A change inside acts on the input.",
          "Move and scale the graph of a linear function, and work back from the new graph.",
          "$f(x) + k$ moves the graph up by $k$. $f(x + k)$ moves it left by $k$.")


@E_.kind("figure", 2, [(2, -1, 3), (-1, 2, -4), (Q(1, 2), 3, 5)])
def _(m, b, k):
    return E(f"The graph of $y = f(x) {sg(k)}$ is shown. Write $f(x)$ in the form $f(x) = mx + b$.",
             fx(m, b - k), [(fx(m, b), "stopped-early", f"That is the line in the graph. It shows $f(x) {sg(k)}$, not $f(x)$."), (fx(m, b + k), "wrong-way", f"The graph already includes the {'added' if k > 0 else 'subtracted'} ${abs(k)}$. Undo it."),
                            (fx(m, b - Q(m) * k), "inside-outside", "The number is outside the brackets, so it changes only the output."), (fx(m, -k), "constant-too")],
             f"The line in the graph is $y = {lin(m, b)}$. So $f(x) {sg(k)} = {lin(m, b)}$ and $f(x) = {lin(m, b-k)}$.",
             "Write the equation of the line you see. Then solve for $f(x)$.", [f"Eq(expand(({S(m)}*x+({b-k}))+({k})), {S(m)}*x+({b}))"], fig=plane(lines=[(m, b)]))


@E_.kind("reverse", 2, [(3, -5, 7), (-2, 9, 15), (5, 4, -6)])
def _(m, b, c):
    k = Q(c - b, m)
    return E(f"The function $f$ is defined by $f(x) = {lin(m, b)}$, and $g(x) = f(x + k)$, where $k$ is a constant. The graph of $g$ crosses the $y$-axis at ${pt(0, c)}$. What is the value of $k$?",
             n(k), [(n(c - b), "inside-outside", "That would be right for $f(x) + k$. Here $k$ is added to the input."), (n(-k), "sign"), (n(m * c + b), "forward")],
             f"$g(0) = f(k)$, so ${lin(m, b, 'k')} = {c}$. Then ${m}k = {c-b}$ and $k = {rat(k)}$.",
             "What is $g(0)$ in terms of $f$?", [f"Eq({m}*(0+({S(k)}))+({b}), {c})"])


@E_.kind("compare", 3, [(3, -2, 12), (Q(5, 2), 1, 15), (Q(3, 4), 5, 6)])
def _(m, b, u):
    m = Q(m)
    k = u / m
    return E(f"The graph of $f(x) = {lin(m, b)}$ is moved up ${u}$ units. The same new line appears if the graph of $f$ is moved to the left instead. By how many units?",
             n(k), [(n(u), "inside-outside", "Moving a line left and moving it up by the same number give different lines unless the slope is $1$."), (n(u * m), "upside-down", "This multiplies by the slope. One unit to the left already adds the slope to the output, so divide."),
                    (n((u + b) / m), "constant-too", "The constant term of $f$ was included. It does not matter here.")],
             f"Moving left by $k$ gives $f(x + k)$, and this is ${rat(m)}k$ more than $f(x)$. So ${rat(m)}k = {u}$ and $k = {rat(k)}$.",
             "By how much does the output grow when the input grows by $k$?", [f"Eq(expand({S(m)}*(x+{S(k)})+({b})), {S(m)}*x+({b})+{u})"])


@E_.kind("multi-step", 3, [(8, -5, 3, Q(2)), (-6, 4, 2, Q(3)), (10, 3, -2, Q(1, 2))])
def _(p, q, a, c):
    inner = f"({rat(c)}x)" if c.q == 1 else f"\\left(\\frac{{x}}{{{c.q}}}\\right)"
    A_ = lambda u, v: f"${pt(u, 0)}$ and ${pt(0, v)}$"
    return E(f"The graph of the linear function $f$ crosses the axes at {A_(p, q)}. At which two points does the graph of $g(x) = {a}f{inner}$ cross the axes?",
             A_(p / c, a * q), [(A_(p * c, a * q), "wrong-way", f"At the $x$-intercept of $g$ the input of $f$ must be ${p}$. Solve for $x$."), (A_(p / c, q), "constant-too", f"The outputs are multiplied by ${a}$ as well."),
                                (A_(p * a, q * c), "inside-outside", "The two numbers have changed places. The one inside the brackets acts on $x$.")],
             f"$g(x) = 0$ when the input of $f$ is ${p}$, so $x = {rat(p/c)}$. And $g(0) = {a}f(0) = {a} \\cdot {par(q)} = {a*q}$.",
             "Find $g(0)$ first. Then ask what the input of $f$ must be for an output of $0$.",
             [f"Eq({a}*({S(Q(-q, p))}*({S(c)}*({S(p/c)}))+({q})), 0)", f"Eq({a}*({S(Q(-q, p))}*0+({q})), {a*q})"])


@E_.kind("modelling", 3, [("An electrician charges $C(t) = 90t + 20$ dollars for a job of $t$ hours. Write the charge $D(m)$, in dollars, for a job of $m$ minutes", 90, 20, 60, "m", "hours", "minutes", "An hour is longer than a minute", "an hour"),
                          ("A tank holds $C(t) = 30t + 45$ litres of water after $t$ minutes. Write the volume $D(s)$, in litres, after $s$ seconds", 30, 45, 60, "s", "minutes", "seconds", "A minute is longer than a second", "a minute"),
                          ("Lena has saved $C(t) = 35t + 80$ dollars after $t$ weeks. Write her savings $D(n)$, in dollars, after $n$ days", 35, 80, 7, "n", "weeks", "days", "A week is longer than a day", "a week")])
def _(st, a, b, k, x, U, u, long, one):
    A_ = lambda p, q: f"$D({x}) = {lin(p, q, x)}$"
    m = Q(a, k)
    return E(f"{st}, in the form $D({x}) = p{x} + q$.", A_(m, b),
             [(A_(a * k, b), "upside-down", f"{long}, so the new rate must be smaller."), (A_(m, Q(b, k)), "constant-too", "The starting value does not depend on the unit of time."), (A_(a, b), "units", f"The rate ${a}$ is for {one}.")],
             f"${x}$ {u} are $\\frac{{{x}}}{{{k}}}$ {U}. So $D({x}) = {a} \\cdot \\frac{{{x}}}{{{k}}} + {b} = {lin(m, b, x)}$.",
             f"Write $t$ in terms of ${x}$.", [f"Eq(({a}*t+{b}).subs(t, 2), ({S(m)}*x+{b}).subs(x, 2*{k}))"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, "Two functions together", "Two linear functions are equal where their rules are equal. The answer is an input, unless an output is asked for.",
          "Compare two linear functions given by graphs, tables or stories.",
          "Write both rules, set them equal and solve. Then check what the question asks for.")


@F_.kind("figure", 2, [(2, -3, -1, 9, (1, 3, 6)), (-1, 4, 3, -6, (-1, 1, 4)), (Q(1, 2), 1, -1, -5, (-6, -3, 2))])
def _(m, b, p, q, xs):
    m = Q(m)
    x = Q(q - b) / (m - p)
    assert x not in xs
    return E(f"The graph shows the linear function $f$. The table shows the linear function $g$.{tab('$x$', xs, '$g(x)$', [p*t+q for t in xs])}For what value of $x$ is $f(x) = g(x)$?",
             n(x), [(n(m * x + b), "output-for-input", "That is the value both functions have there. The question asks for $x$."), (n(-x), "sign"), (n(Q(q - b) / (m + p)), "sign", "When the $x$ terms are collected on one side, one of them changes its sign.")],
             f"From the graph $f(x) = {lin(m, b)}$. From the table $g(x) = {lin(p, q)}$. Then ${lin(m, b)} = {lin(p, q)}$ gives $x = {rat(x)}$.",
             "The table does not show the answer. Find the rule of each function first.", [f"Eq({S(m)}*({S(x)})+({b}), {p}*({S(x)})+({q}))"], fig=plane(lines=[(m, b)]))


@F_.kind("reverse", 2, [("Jar A holds $120$ coins and gets $4$ more each day. Jar B holds $30$ coins. How many coins must be added to jar B each day so that both jars hold the same number after $15$ days?", 120, 4, 30, 15, "days"),
                        ("Tank A holds $200$ litres and loses $5$ litres each minute. Tank B holds $20$ litres. How many litres must flow into tank B each minute so that both tanks hold the same amount after $15$ minutes?", 200, -5, 20, 15, "minutes"),
                        ("Amir has $90$ dollars and saves $8$ dollars each week. Zoe has $50$ dollars. How many dollars must Zoe save each week so that both have the same amount after $10$ weeks?", 90, 8, 50, 10, "weeks")])
def _(st, a, r, c, t, u):
    k = Q(a + r * t - c, t)
    return E(st, n(k), [(n(Q(a - c, t)), "stopped-early", "The first amount does not stay the same. It changes too."), (n(Q(a + r * t, t)), "constant-too", "The second amount does not start from zero."),
                        (n(Q(a - r * t - c, t)), "sign", "The change of the first amount was used in the wrong direction.")],
             f"After ${t}$ {u} the first amount is ${a} {sg(r)} \\cdot {t} = {a+r*t}$. The second needs ${a+r*t} - {c} = {a+r*t-c}$ more, and $\\frac{{{a+r*t-c}}}{{{t}}} = {rat(k)}$.",
             f"How large is the first amount after ${t}$ {u}?", [f"Eq({a}+({r})*{t}, {c}+{k}*{t})"])


@F_.kind("figure", 2, [(12, 1, 4, 3, 20, (0, 8), (0, 28), 4, 4), (10, 2, 0, 4, 25, (0, 10), (0, 40), 5, 5), (30, 5, 10, 10, 12, (0, 8), (0, 90), 10, 4)])
def _(b1, m1, b2, m2, t, X, Y, st, c):
    assert b1 + m1 * c == b2 + m2 * c
    v, w = b1 + m1 * t, b2 + m2 * t
    return E(f"The graph shows the cost of renting a tool from shop A and from shop B. What is the lowest cost, in dollars, of renting the tool for ${t}$ hours?",
             n(v), [(n(w), "wrong-way", "That is the cost at the more expensive shop. After the lines cross, the order changes."), (n(b1 + m1 * c), "stopped-early", "That is the cost where both shops charge the same."),
                    (n(Q((b1 + m1 * 2 * c) * t, 2 * c)), "not-proportional")],
             f"To the right of the crossing point shop A is cheaper. Its line starts at ${b1}$ and rises by ${m1}$ for each hour: ${b1} + {m1} \\cdot {t} = {v}$ dollars.",
             f"${t}$ hours lies to the right of the graph. Which line is lower there?", [f"Eq(Min({b1}+{m1}*{t}, {b2}+{m2}*{t}), {v})"],
             fig=plane(x=X, y=Y, data=True, xStep=1, yStep=st, xLabel="time (hours)", yLabel="cost (dollars)", lines=[(m1, b1, "A"), (m2, b2, "B")]))


@F_.kind("modelling", 3, [("Ben", "Ana", 2, 40, 5, 28), ("Lucas", "Noor", 3, 50, 7, 30), ("Ivan", "Maya", 4, 80, 10, 50)])
def _(p, q, t1, g1, t2, g2):
    r = Q(g1 - g2, t2 - t1)
    t = t1 + g1 / r
    return E(f"{p} and {q} run in the same direction, each at a constant speed. {p} is ${g1}$ metres ahead of {q} ${t1}$ minutes after the start and ${g2}$ metres ahead ${t2}$ minutes after the start. How many minutes after the start does {q} catch up with {p}?",
             n(t), [(n(t - t2), "stopped-early", f"That is the time counted from minute ${t2}$, not from the start."), (n(t - t1), "stopped-early", f"That is the time counted from minute ${t1}$, not from the start."),
                    (n(g1 + r * t1), "output-for-input", "That is the distance between them at the start, in metres.")],
             f"The distance between them is a linear function of time. It falls by $\\frac{{{g1} - {g2}}}{{{t2} - {t1}}} = {rat(r)}$ metres each minute. From minute ${t2}$ it takes $\\frac{{{g2}}}{{{rat(r)}}} = {rat(g2/r)}$ more minutes: ${t2} + {rat(g2/r)} = {rat(t)}$.",
             "Look at the distance between the runners as one function. How fast does it fall?", [f"Eq({g1}-{S(r)}*({S(t)}-{t1}), 0)", f"Eq({g1}-{S(r)}*({t2}-{t1}), {g2})"])


@F_.kind("figure", 3, [(1, 2, -1, 0, 6), (-1, 2, Q(1, 2), -1, 6), (2, 1, 1, -2, 5)])
def _(m, b, p, q, k):
    m, p = Q(m), Q(p)
    x = (k - b + q) / (m - p)
    on_grid(m, b, x), on_grid(p, q, x)
    return E(f"The graphs of the linear functions $f$ and $g$ are shown. For what value of $x$ is $f(x)$ exactly ${k}$ greater than $g(x)$?",
             n(x), [(n(Q(q - b) / (m - p)), "stopped-early", "There the two functions are equal."), (n((-k - b + q) / (m - p)), "wrong-way", f"There $g(x)$ is ${k}$ greater than $f(x)$."),
                    (n(m * x + b), "output-for-input", "That is the value of $f$ at the right place. The question asks for $x$.")],
             f"At $x = {rat(x)}$ the graph gives $f(x) = {rat(m*x+b)}$ and $g(x) = {rat(p*x+q)}$, and ${rat(m*x+b)} - {par(p*x+q)} = {k}$.",
             f"Find the place where the line of $f$ is ${k}$ units above the line of $g$.", [f"Eq(({S(m)}*({S(x)})+({b}))-({S(p)}*({S(x)})+({q})), {k})"], fig=plane(lines=[(m, b, "f"), (p, q, "g")]))


# ---------------------------------------------------------------- G
G = Part("G", 3, "Unknown constants", "Treat every constant as a number you do not know yet. Turn each fact into an equation.",
         "Find constants and values of a linear function from conditions on it.",
         "Substitute each input together with its output, then look for what cancels.")


@G.kind("explain", 3, [("cx - 3c + 5", 3, 5, "c*x-3*c+5", "c(x - 3) + 5"), ("cx + 2c - 4", -2, -4, "c*x+2*c-4", "c(x + 2) - 4"), ("4c - cx + 1", 4, 1, "4*c-c*x+1", "c(4 - x) + 1")])
def _(t, p, q, s, g):
    return E(f"For every value of the constant $c$, the graph of $f(x) = {t}$ passes through the same point. What are the coordinates of this point?",
             f"${pt(p, q)}$", [(f"${pt(-p, q)}$", "sign", "Which $x$ makes the bracket with $c$ equal to zero?"), (f"${pt(0, q)}$", "constant-too", "At $x = 0$ the output still depends on $c$."), (f"${pt(q, p)}$", "output-for-input", "The two coordinates have changed places.")],
             f"$f(x) = {g}$. At $x = {p}$ the part with $c$ is zero, so $f({p}) = {q}$ for every $c$.",
             "Group the terms with $c$ and take out the common factor.", [f"Eq(({s}).subs(x, {p}), {q})"])


@G.kind("reverse", 3, [(6, 5), (2, 8), (-3, 4)])
def _(p, k):
    x = p - k
    return E(f"The function $f$ is defined by $f(x) = mx + b$, where $m$ and $b$ are constants and $m$ is not zero. If $f({p}) = {k}m$, for what value of $x$ is $f(x) = 0$?",
             n(x), [(n(p + k), "sign", f"To lose an output of ${k}m$, the input must go down by ${k}$."), (n(-x), "sign", "Check the sign of $b$ in terms of $m$, and then the sign of $-\\frac{b}{m}$."), (n(k), "stopped-early", f"${k}$ is the number of steps of size $m$ in the output, not the input.")],
             f"${p}m + b = {k}m$ gives $b = {lin(k-p, 0, 'm')}$. Then $f(x) = mx {'-' if k-p < 0 else '+'} {lin(abs(k-p), 0, 'm')} = m(x {sg(k-p)})$, which is zero at $x = {x}$.",
             "Write $b$ in terms of $m$.", [f"Eq(expand((m*x+({k-p})*m).subs(x, {p})), {k}*m)", f"Eq((m*x+({k-p})*m).subs(x, {x}), 0)"])


@G.kind("multi-step", 3, [(2, 1, 19), (3, 2, -2), (-2, 3, 5)])
def _(m, a, t):
    k = Q(t - m * m * a, m + 1)
    return E(f"The function $f$ is defined by $f(x) = {lin(m, 0)} + k$, where $k$ is a constant. If $f(f({a})) = {t}$, what is the value of $k$?",
             n(k), [(n(t - m * a), "stopped-early", f"That makes $f({a}) = {t}$, but $f$ has to be used twice."), (n(t - m * m * a), "constant-too", f"In the second step the first $k$ is multiplied by ${m}$ and another $k$ is added."), (n(m * a + k), "output-for-input", f"That is $f({a})$, not $k$.")],
             f"$f({a}) = {m*a} + k$. Then $f(f({a})) = {m}({m*a} + k) + k = {m*m*a} {'+' if m+1 > 0 else '-'} {lin(abs(m+1), 0, 'k')}$. This equals ${t}$ when $k = {rat(k)}$.",
             f"Write $f({a})$ first. It is the input of the second step.", [f"Eq({m}*({m}*{a}+({S(k)}))+({S(k)}), {t})"])


@G.kind("figure", 3, [(5, 4, 6), (3, 2, -5), (-2, 3, 7)])
def _(m, p, v):
    t = (m + 1) * v
    return E(f"The table shows three values of the linear function $f$, where $n$ is a constant.{tab('$x$', [0, p, 'n'], '$f(x)$', ['n', f'n {sg(m*p)}', t])}What is the value of $n$?",
             n(v), [(n(t - m * p), "one-step", f"That treats the last column as if its input were ${p}$."), (n(Q(t, m)), "constant-too", "The constant term of $f$ is $n$, not zero."), (n(m), "stopped-early", "That is the slope.")],
             f"The slope is $\\frac{{{m*p}}}{{{p}}} = {m}$ and $f(0) = n$, so $f(x) = {lin(m, 0)} + n$. Then $f(n) = {lin(m+1, 0, 'n')} = {t}$ and $n = {v}$.",
             "Write the rule of $f$ from the first two columns. Then use the last column.", [f"Eq({m}*({v})+({v}), {t})"])


@G.kind("explain", 3, [(3, 4, 8, -1), (-2, 6, 1, -1), (5, 2, 1, 1)])
def _(p, q, r, s):
    v = q + s * (r - p)
    w = "a negative" if s < 0 else "a positive"
    return E(f"In $f(x) = mx + b$, the constant $m$ is {w} integer, and $f({p}) = {q}$. What is the greatest possible value of $f({r})$?",
             n(v), [(n(q), "stopped-early", f"That needs $m = 0$, which is not {w[2:]}."), (n(q - s * (r - p)), "sign", f"That needs a slope that is not {w[2:]}."), (n(q - 1), "one-step", f"The input changes by ${abs(r-p)}$, so the output changes by at least ${abs(r-p)}$.")],
             f"$f({r}) = {q} {'+' if r > p else '-'} {abs(r-p)}m$. This is greatest when $m = {s}$: $f({r}) = {v}$.",
             f"Write $f({r})$ in terms of $m$. Which {w[2:]} integer makes it as large as possible?",
             [f"Eq(Max({', '.join(f'{q}+({s*i})*({r}-({p}))' for i in range(1, 6))}), {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, "Models that need several steps", "Say in words what the input and the output are before you calculate.",
         "Set up and use linear models that need more than one step.",
         "Write the rule from the story, use it, and check the answer against the story.")


@H.kind("modelling", 3, [("A theatre sells tickets for $15$ dollars each. Its costs are $6$ dollars for each ticket and $270$ dollars for the evening. How many more tickets must it sell to raise its profit by $90$ dollars?", 15, 6, 270, 90),
                         ("A baker sells cakes for $20$ dollars each. Her costs are $8$ dollars for each cake and $480$ dollars a week for the shop. How many more cakes must she sell in a week to raise her profit by $60$ dollars?", 20, 8, 480, 60),
                         ("A club sells shirts for $12$ dollars each. Its costs are $5$ dollars for each shirt and $350$ dollars for the design. How many more shirts must it sell to raise its profit by $84$ dollars?", 12, 5, 350, 84)])
def _(st, p, c, k, d_):
    v = Q(d_, p - c)
    return E(st, n(v), [(n(Q(d_, p)), "constant-too", f"Each sale brings ${p}$ dollars but also costs ${c}$ dollars."), (n(Q(d_ + k, p - c)), "stopped-early", f"That is the total number needed for a profit of ${d_}$ dollars. The question asks how many more."),
                        (n(Q(k, p - c)), "stopped-early", "That is the number needed for a profit of zero.")],
             f"The profit is ${p}n - ({c}n + {k}) = {p-c}n - {k}$ dollars, so each sale adds ${p-c}$ dollars. To gain ${d_}$ dollars takes $\\frac{{{d_}}}{{{p-c}}} = {rat(v)}$ more.",
             "By how much does the profit grow with one more sale? The fixed cost is already counted.", [f"Eq(({p-c}*(50+{v})-{k})-({p}*50-({c}*50+{k})), {d_})"])


@H.kind("modelling", 3, [(10, 160), (-40, 160), (25, 75)])
def _(a, b):
    m = Q(b - a, 100)
    x = a / (1 - m)
    return E(f"A home-made thermometer has a linear scale in degrees Z. It shows ${a}$ at $0$ degrees Celsius and ${b}$ at $100$ degrees Celsius. At what temperature, in degrees Celsius, do both scales show the same number?",
             n(x), [(n(-x), "sign"), (n(a), "rate-start", "That is what the home-made scale shows at $0$ degrees Celsius."), (n(a / (1 + m)), "sign", "When the terms with $C$ are collected on one side, one of them changes its sign."), (n(Q(a + b, 2)), "output-for-input", "That is what the home-made scale shows at $50$ degrees Celsius.")],
             f"The rate is $\\frac{{{b} {sg(-a)}}}{{100}} = {dec(m)}$, so $Z = {dl(m, a, 'C')}$. Set ${dl(m, a, 'C')} = C$. Then $C = {rat(x)}$.",
             "Write $Z$ as a linear function of the Celsius temperature $C$.", [f"Eq({S(m)}*({S(x)})+({a}), {S(x)})", f"Eq({S(m)}*100+({a}), {b})"])


@H.kind("figure", 3, [("Sara", (0, 10), (2, 50), (5, 80)), ("Tom", (0, 20), (3, 80), (6, 100)), ("Elif", (0, 40), (2, 100), (5, 110))])
def _(who, p, q, r):
    m = Q(q[1] - p[1], q[0])
    v = p[1] + m * r[0]
    return E(f"{who} drives away from the city. The graph shows the distance from the city. How many kilometres farther from the city would {who} be after ${r[0]}$ hours if the first speed had not changed?",
             n(v - r[1]), [(n(v), "stopped-early", "That is the whole distance at the first speed. Compare it with the distance in the graph."), (n(m * r[0] - r[1]), "constant-too", f"The drive starts ${p[1]}$ kilometres from the city, not at $0$."), (n(r[1]), "stopped-early", "That is the real distance in the graph.")],
             f"The first speed is $\\frac{{{q[1]} - {p[1]}}}{{{q[0]}}} = {m}$ kilometres an hour. At that speed the distance would be ${p[1]} + {m} \\cdot {r[0]} = {v}$. The graph shows ${r[1]}$, so the difference is ${v-r[1]}$.",
             "Write the rule for the first part of the graph and use it for the whole time.", [f"Eq({p[1]}+Rational({q[1]}-{p[1]}, {q[0]})*{r[0]}-{r[1]}, {v-r[1]})"],
             fig=plane(x=(0, 7), y=(0, 120), data=True, xStep=1, yStep=10, xLabel="time (hours)", yLabel="distance (km)", paths=[[p, q, r]]))


@H.kind("recall", 3, [("the number of members of a chess club", 40, 2015, 600, 2010), ("the number of pupils at a school", -25, 2018, 900, 2012), ("the number of trees in a park", 30, 2010, 250, 2014)])
def _(what, m, y0, a, y1):
    b = a + m * (y1 - y0)
    s = y1 - y0
    A_ = lambda q: f"$N(t) = {lin(m, q, 't')}$"
    return E(f"In the year $y$, {what} is $P(y) = {m}(y - {y0}) + {a}$. Write the same number as $N(t) = mt + b$, where $t$ is the number of years after ${y1}$.",
             A_(b), [(A_(a), "first-row", f"${a}$ is the number in ${y0}$, not in ${y1}$."), (A_(a - m * s), "wrong-way", f"Check whether ${y1}$ comes before or after ${y0}$."), (A_(a + s), "arith", f"The number changes by ${abs(m)}$ in each of the ${abs(s)}$ years, not by $1$.")],
             f"$y = {y1} + t$, so $y - {y0} = t {sg(s)}$. Then $N(t) = {m}(t {sg(s)}) + {a} = {lin(m, b, 't')}$.",
             f"What is $P({y1})$? That is the value at $t = 0$.", [f"Eq(expand({m}*(({y1}+t)-{y0})+{a}), {m}*t+({b}))"])


@H.kind("find-the-mistake", 3, [("Lena", 2, 10, 8, 7), ("Omar", 4, 9, 10, 12), ("Priya", -6, 2, 3, -4)])
def _(who, p, q, r, s):
    m = Q(s - q, r - p)
    w = 1 / m
    return E(f"The function $f$ is linear, $f({p}) = {q}$ and $f({r}) = {s}$. {who} writes the slope as $\\frac{{{r} {sg(-p)}}}{{{s} {sg(-q)}}} = {rat(w)}$ and gets $f(0) = {rat(q-w*p)}$. What is the correct value of $f(0)$?",
             n(q - m * p), [(n(q - w * p), "upside-down", f"This is {who}'s answer. The slope is upside down."), (n(q + m * p), "wrong-way", f"Going from $x = {p}$ to $x = 0$, check whether the output grows or falls."), (n(m), "stopped-early", "That is the correct slope. Now find $f(0)$.")],
             f"The slope is output over input: $\\frac{{{s} {sg(-q)}}}{{{r} {sg(-p)}}} = {rat(m)}$. Then $f(0) = {q} - {par(m)} \\cdot {par(p)} = {rat(q-m*p)}$.",
             "Which change belongs on top of the fraction for the slope?", [f"Eq({q}-Rational({s}-({q}), {r}-({p}))*({p}), {S(q-m*p)})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Look for the structure before you calculate.",
         "Combine constant change, function notation and unknown constants.",
         "Write $f(x) = mx + b$ and turn every condition into a statement about $m$ and $b$.")


@X.kind("reverse", 3, [(-3, 4), (-2, 5), (-4, -2)])
def _(m, b):
    c = b * (m + 1)
    return E(f"The function $f$ is linear and decreasing, and $f(f(x)) = {lin(m*m, c)}$ for all values of $x$. Write $f(x)$ in the form $f(x) = mx + b$.",
             fx(m, b), [(fx(-m, Q(c, 1 - m)), "sign", "This function also gives the right $f(f(x))$, but it is increasing."), (fx(m, -b), "sign", "The slope is right. Check the equation for the constant term."), (fx(m, c), "stopped-early", f"${c}$ is the constant term of $f(f(x))$, not of $f(x)$."), (fx(-m, b), "sign", "With this constant term the slope has to be negative. Test $f(f(0))$.")],
             f"$f(f(x)) = m(mx + b) + b = m^2x + (m + 1)b$. So $m^2 = {m*m}$, and $m = {m}$ because $f$ is decreasing. Then ${m+1 if m+1 != -1 else '-'}b = {c}$ and $b = {b}$.",
             "Write $f(f(x))$ with $m$ and $b$ and compare the coefficients.", [f"Eq(expand(({m}*({m}*x+({b}))+({b}))), {m*m}*x+({c}))", f"{m} < 0"])


@X.kind("explain", 3, [(2, -3, -1, 9), (1, 4, -3, -8), (3, -5, -2, 10)])
def _(m, b, p, q):
    x = Q(q - b, m - p)
    v = m * x + b
    return E(f"Let $f(x) = {lin(m, b)}$ and $g(x) = {lin(p, q)}$. For each $x$, $h(x)$ is the larger of the two numbers $f(x)$ and $g(x)$. What is the least value of $h$?",
             n(v), [(n(x), "output-for-input", "That is the $x$ where $h$ is least. The question asks for the value of $h$."), (n(b), "first-row", "That is $f(0)$, where the line of $f$ crosses the $y$-axis. Look for the lowest point of $h$."), (n(q), "first-row", "That is $g(0)$. The function $h$ is not least at $x = 0$.")],
             f"$f$ rises and $g$ falls, so the larger one is least where they meet. ${lin(m, b)} = {lin(p, q)}$ gives $x = {rat(x)}$, and $f({rat(x)}) = {rat(v)}$. A graph of both lines shows the lowest corner at ${pt(x, v)}$.",
             "Sketch the two lines and follow the upper one from left to right.", [f"Eq({m}*({x})+({b}), {v})", f"Eq({p}*({x})+({q}), {v})", f"Max({m}*({x-1})+({b}), {p}*({x-1})+({q})) > {v}", f"Max({m}*({x+1})+({b}), {p}*({x+1})+({q})) > {v}"])


@X.kind("multi-step", 3, [(9, 180, 8, 29), (7, 70, 6, 4), (11, 66, 10, 14)])
def _(N_, s, p, v):
    c, a = (N_ + 1) // 2, Q(s, N_)
    m = Q(v - a, p - c)
    b = a - m * c
    return E(f"The function $f$ is linear, $f(1) + f(2) + f(3) + \\dots + f({N_}) = {s}$ and $f({p}) = {v}$. What is the value of $f(0)$?",
             n(b), [(n(a), "stopped-early", f"That is the average of the outputs, which is $f({c})$."), (n(m), "stopped-early", "That is the slope."), (n(b + m), "first-row", "That is $f(1)$. One more step back is needed.")],
             f"The outputs change in equal steps, so their average is the middle one: $f({c}) = \\frac{{{s}}}{{{N_}}} = {a}$. The slope is $\\frac{{{v} - {a}}}{{{p} - {c}}} = {m}$, and $f(0) = {a} - {par(m)} \\cdot {c} = {b}$.",
             f"The ${N_}$ outputs are equally spaced. What can you say about the middle one?", [f"Eq({'+'.join(f'(({m})*{i}+({b}))' for i in range(1, N_+1))}, {s})", f"Eq(({m})*{p}+({b}), {v})"])


@X.kind("reverse", 3, [(2, 1, 3, -8, 10), (3, -2, -2, 9, 7), (4, 3, Q(1, 2), Q(1, 2), 9)])
def _(a, c, m, b, t):
    M, K = Q(m) * a, Q(m) * c + b
    x = Q(t - c, a)
    g = lambda u: M * u + K
    v = Q(m) * t + b
    return E(f"For all values of $x$, $f({lin(a, c)}) = {lin(M, K)}$. What is the value of $f({t})$?",
             n(v), [(n(g(t)), "whole-input", f"With $x = {t}$ the input of $f$ is ${a*t+c}$, not ${t}$."), (n(g(Q(t + c, a))), "sign", f"Solve ${lin(a, c)} = {t}$ again and watch the sign of the constant."), (n(g(Q(t, a))), "constant-too", f"The input of $f$ is ${lin(a, c)}$, not only ${lin(a, 0)}$.")],
             f"The input must be ${t}$: ${lin(a, c)} = {t}$ gives $x = {rat(x)}$. Then $f({t}) = {rat(M)} \\cdot {par(x)} {sg(K)} = {rat(v)}$.",
             f"Which $x$ makes the input ${lin(a, c)}$ equal to ${t}$?", [f"Eq({S(M)}*solve(Eq({a}*x+({c}), {t}), x)[0]+({S(K)}), {S(v)})"])


PARTS = [A, B, C, D, E_, F_, G, H, X]
