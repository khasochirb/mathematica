# -*- coding: utf-8 -*-
"""SAT Math · Ratios, rates, proportional relationships and units.

Skill: turn a ratio or a rate into an amount and back, tell a proportional
relationship from a line that misses the origin, and carry units correctly.
What goes wrong: dividing by one side of a ratio, keeping a difference instead
of a ratio, turning a rate upside down, converting only one of two units,
using a length factor for an area or a volume, averaging two rates.
Can do it: links two ratios, works with a rate that changes part way, mixes two
mixtures and finds an unknown distance from two arrival times.
"""
from math import gcd

from bank_kit import WHY, E, Part, big, geo_fig, lin, plane, rat, seg, table
from sympy import Rational as Q

ENGLISH = True
UNIT, PREFIX = "ratios-rates-proportions-units", "sat-rr"
TITLE = "Ratios, Rates, Proportional Relationships and Units"
BLURB = "Sharing by a ratio, rates that work together, proportional graphs and tables, scales, densities and conversions of units."
MASTERY = {
    "skill": "Turn a ratio or a rate into an amount and back, recognise a proportional relationship, and keep the units right from start to end.",
    "mistakes": [
        "Dividing a total by one side of a ratio instead of by all the parts.",
        "Adding the same amount to both sides of a ratio and expecting it to stay the same.",
        "Turning a rate upside down.",
        "Converting only one of the two units in a rate, or using a length factor for an area.",
        "Taking the average of two speeds when the times are different.",
    ],
    "canDo": "Link two ratios, combine rates that start or stop at different times, and find how much of each mixture gives a required ratio.",
}
WHY.update({
    "one-group": "That is only one of the groups. The question asks for more than that.",
    "upside-down": "The rate is upside down. Check what goes on top.",
    "additive": "A ratio is kept by multiplying, not by adding the same number.",
    "no-convert": "The units do not match yet. One conversion is missing.",
    "stop-early": "This is a step on the way. Read the question again.",
    "length-factor": "That factor is for lengths. An area uses its square and a volume its cube.",
    "average-of-rates": "Rates cannot be averaged when they last for different times or cover different amounts.",
    "ignored-part": "One of the facts in the problem was not used.",
})


def n_(v):
    """12/5 -> 2.4, 1/3 -> a fraction (use inside $...$)."""
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    if v.q == 1:
        return big(v)
    return f"{float(v):.10f}".rstrip("0") if q == 1 and v.q <= 10000 else rat(v)


def m(v):
    return f"${n_(v)}$"


def ws(*pairs):
    return [(m(p[0]), *p[1:]) for p in pairs]


def fr(v):
    return f"${rat(v)}$"


def eq(a, v):
    v = Q(v)
    return f"Eq({a}, Rational({v.p},{v.q}))"


D = lambda s: Q(str(s))  # a decimal written as text, exactly

# ---------------------------------------------------------------- A
A = Part("A", 1, "What a ratio tells you", "Find the size of one part, then multiply.",
         "Turn a ratio into amounts.", "A ratio counts equal parts. Find which quantity you know, count how many parts it covers, and divide.")


@A.kind("direct", 1, [(3, 7, 24, "A farm keeps only cows and sheep", "sheep", "cows", "animals"),
                      (2, 5, 27, "A shelf holds only poetry books and novels", "novels", "poetry books", "books"),
                      (5, 8, 36, "A car park holds only vans and cars", "cars", "vans", "vehicles")])
def _(a, b, d, st, B, A_, all_):
    u = Q(d, b - a)
    assert u.q == 1
    return E(f"{st}, in the ratio ${a} : {b}$. There are ${d}$ more {B} than {A_}. How many {all_} are there altogether?",
             m(u * (a + b)), ws((u * b, "one-group", f"That is only the number of {B}."), (u * a, "one-group", f"That is only the number of {A_}."),
                                (d * (a + b), "stop-early", f"${d}$ is not one part. It is the difference of ${b}$ parts and ${a}$ parts."), (u, "stop-early", "That is the size of one part.")),
             f"The difference is ${b} - {a} = {b - a}$ parts, so one part is ${d} \\div {b - a} = {u}$. Altogether there are ${a + b}$ parts: ${a + b} \\cdot {u} = {u * (a + b)}$.",
             f"By how many parts is the group of {B} larger than the group of {A_}?", [eq(f"Rational({d},{b}-{a})*({a}+{b})", u * (a + b)), eq(f"{u}*{b}-{u}*{a}", d)])


@A.kind("figure", 1, [(6, 4, 5, 3, 5), (6, 5, 8, 7, 8), (7, 4, 3, 3, 4)])
def _(w, h, k, p, q):
    N = w * h
    need = Q(N * p, p + q)
    assert need.q == 1 and need > k
    sq = [(i % w, h - 1 - i // w) for i in range(k)]
    return E(f"The figure is made of equal squares. How many more squares must be shaded so that the ratio of shaded squares to white squares is ${p} : {q}$?",
             m(need - k), ws((need, "stop-early", "That is the total number of shaded squares. Some are shaded already."), (Q(N * q, p + q) - k, "upside-down", "The ratio is shaded to white, not white to shaded."),
                             (p, "stop-early", f"${p}$ is a number of parts, not a number of squares."), (N - k, "ignored-part", "That would leave no white squares.")),
             f"There are ${N}$ squares and ${p} + {q} = {p + q}$ parts, so one part is ${N // (p + q)}$ squares. ${p} \\cdot {N // (p + q)} = {need}$ squares must be shaded, and ${k}$ already are: ${need} - {k} = {need - k}$.",
             "Shading a square does not change the total number of squares.", [eq(f"Rational({w}*{h}*{p},{p}+{q})-{k}", need - k), eq(f"Rational({k}+{need - k},{w}*{h}-{k}-{need - k})", Q(p, q))],
             fig=plane(x=(0, w), y=(0, h), bare=True, regions=[[(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)] for x, y in sq]))


@A.kind("recall", 1, [(2, 9, "On a school trip, the ratio of teachers to all people", "teachers to students", "Everyone on the trip is a teacher or a student."),
                      (3, 8, "In a box of red and green apples, the ratio of green apples to all apples", "green apples to red apples", ""),
                      (4, 15, "In a cinema, the ratio of empty seats to all seats", "empty seats to taken seats", "")])
def _(a, w, st, ask, more):
    b = w - a
    assert gcd(a, b) == 1
    r = lambda x, y: f"${x} : {y}$"
    one, two = ask.split(" to ")
    return E(f"{st} is ${a} : {w}$. {more + ' ' if more else ''}What is the ratio of {ask}? Write it with whole numbers, in the form $a : b$.",
             r(a, b), [(r(a, w), "stop-early", "That is the ratio of a part to the whole. The question compares two parts."), (r(a, w + a), "additive", "The whole already contains the first part, so subtract, do not add."),
                       (r(b, w), "stop-early", "That compares the other part with the whole."), (r(w, b), "upside-down", "The first number must be the group named first.")],
             f"Out of every ${w}$, ${a}$ are {one}, so ${w} - {a} = {b}$ are {two}. The ratio is ${a} : {b}$.",
             f"Think of ${w}$ in all. How many of them are not {one}?", [f"Eq(Rational({a},{w})/(1-Rational({a},{w})), Rational({a},{b}))"])


@A.kind("multi-step", 2, [(5, 3, 64), (3, 2, 50), (7, 4, 66)])
def _(a, b, P_):
    u = Q(P_, 2 * (a + b))
    assert u.q == 1
    ar = u * a * u * b
    return E(f"The length and the width of a rectangle are in the ratio ${a} : {b}$. The perimeter is ${P_}$ centimetres. What is the area of the rectangle, in square centimetres?",
             m(ar), ws((4 * ar, "stop-early", "The perimeter holds two lengths and two widths. Only half of it is one length and one width."), (a * b * u, "length-factor", "Both the length and the width must be multiplied by the size of one part."),
                       (u * a, "one-group", "That is only the length."), (u * (a + b), "stop-early", "That is the sum of the length and the width.")),
             f"One length and one width make ${P_} \\div 2 = {P_ // 2}$ cm, which is ${a + b}$ parts, so one part is ${u}$ cm. The sides are ${u * a}$ and ${u * b}$, and the area is ${u * a} \\cdot {u * b} = {ar}$.",
             "What do one length and one width add up to?", [eq(f"Rational({P_},2*({a}+{b}))**2*{a}*{b}", ar), eq(f"2*({u * a}+{u * b})", P_)])


@A.kind("explain", 2, [(4, 7, 80, "A box holds only pens and pencils", "pens and pencils"), (3, 5, 50, "A bus carries only adults and children", "people"), (5, 8, 120, "A garden has only roses and tulips", "flowers")])
def _(a, b, L, st, all_):
    s = a + b
    k = (L - 1) // s
    return E(f"{st}, in the ratio ${a} : {b}$. There are fewer than ${L}$ {all_} in total. What is the greatest possible total?",
             m(s * k), ws((L - 1, "ignored-part", f"With ${L - 1}$ in total, the two groups would not be whole numbers."), (s * (k + 1), "ignored-part", f"That total is not less than ${L}$."),
                          (b * k, "one-group"), (a * k, "one-group")),
             f"The groups are ${a}k$ and ${b}k$ for a whole number $k$, so the total ${s}k$ is a multiple of ${s}$. The greatest multiple of ${s}$ below ${L}$ is ${s * k}$.",
             f"The total splits into groups of ${a} + {b}$.", [eq(f"({a}+{b})*floor(Rational({L}-1,{a}+{b}))", s * k)])


@A.kind("find-the-mistake", 2, [(3, 4, 6, "Green paint is mixed from blue and yellow", "blue", "yellow"), (2, 5, 6, "Pink paint is mixed from red and white", "red", "white"), (5, 3, 10, "Orange paint is mixed from yellow and red", "yellow", "red")])
def _(p, q, k, st, A_, B):
    v = Q(k * q, p)
    return E(f"{st} in the ratio ${p} : {q}$. Mira made the right mix, but then poured in ${k}$ more litres of {A_}. She plans to add ${k}$ litres of {B} to correct it, which is wrong. How many litres of {B} should she add?",
             m(v), ws((Q(k * p, q), "upside-down", f"The ratio was used the wrong way round. There are ${q}$ litres of {B} for every ${p}$ litres of {A_}."), (k + q - p, "additive", "The ratio is not kept by a fixed difference."),
                      (k + p + q, "additive", f"${p} + {q}$ was added to ${k}$. A ratio is kept by multiplying, not by adding."), (Q(k * (p + q), p), "stop-early", "That is the total extra paint, both colours together.")),
             f"The extra paint must be in the ratio ${p} : {q}$ too. ${k}$ litres of {A_} is ${n_(Q(k, p))}$ times ${p}$, so add ${n_(Q(k, p))} \\cdot {q} = {n_(v)}$ litres of {B}.",
             "The added amounts must have the same ratio as the mix.", [f"Eq(Rational({k},{v}), Rational({p},{q}))"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Rates and prices for one unit", "Find the rate for one unit first.",
         "Find and use a unit rate.", "Divide to get the amount for one unit, then multiply or divide. Write the units of the rate in words.")


@B.kind("figure", 1, [(4, 30, 10, 2, 80, 10, 120, "The graph shows how a tank fills with water", "Litres", "How many minutes does it take to fill a tank of", "litres"),
                      (3, 10, 9, 1, 35, 5, 60, "The graph shows how many boxes a machine packs", "Boxes", "How many minutes does the machine need for", "boxes"),
                      (5, 20, 10, 1, 40, 5, 90, "The graph shows how many pages a printer prints", "Pages", "How many minutes does the printer need for", "pages")])
def _(x0, y0, X, xs, Y, ys, V, st, yl, ask, un):
    k = Q(y0, x0)
    t = V / k
    return E(f"{st} at a constant rate. {ask} ${V}$ {un}?",
             m(t), ws((V * k, "upside-down", "The rate was multiplied. To find a time, divide the amount by the rate."), (V - y0 + x0, "additive"), (k, "stop-early", "That is the amount in one minute."),
                      (Q(V, y0), "stop-early", f"That says how many times as large ${V}$ is as ${y0}$. The time grows the same number of times.")),
             f"The marked point shows ${y0}$ {un} in ${x0}$ minutes. ${V}$ is ${n_(Q(V, y0))}$ times ${y0}$, so the time is ${n_(Q(V, y0))} \\cdot {x0} = {n_(t)}$ minutes.",
             "Read the coordinates of the marked point.", [eq(f"{V}/Rational({y0},{x0})", t)],
             fig=plane(x=(0, X), y=(0, Y), xStep=xs, yStep=ys, data=True, xLabel="Minutes", yLabel=yl, lines=[(k, 0)], points=[(x0, y0)]))


@B.kind("figure", 1, [(4, 6, 21, 10), (6, 4, 12, 21), (8, 20, 25, 6)])
def _(x1, y1, y2, x3):
    k = Q(y1, x1)
    p, q, d = y2 / k, x3 * k, y1 - x1
    return E(f"In the table, $y$ is proportional to $x$. What is the value of $p + q$?" + table(["$x$", f"${x1}$", "$p$", f"${x3}$"], [["$y$", f"${y1}$", f"${y2}$", "$q$"]]),
             m(p + q), ws((y2 - d + x3 + d, "additive", "A constant difference was used. In a proportional relationship the quotient $y \\div x$ is constant."), (p, "one-group", "That is $p$ alone."), (q, "one-group", "That is $q$ alone."),
                          (y2 * k + x3 / k, "upside-down")),
             f"$\\frac{{y}}{{x}} = \\frac{{{y1}}}{{{x1}}} = {n_(k)}$ in every column. So $p = {y2} \\div {rat(k) if k.q == 3 else n_(k)} = {n_(p)}$ and $q = {x3} \\cdot {n_(k)} = {n_(q)}$. The sum is ${n_(p + q)}$.",
             "Which operation takes $x$ to $y$ in the first column?", [eq(f"{y2}*Rational({x1},{y1})+{x3}*Rational({y1},{x1})", p + q)])


@B.kind("compare", 1, [("Rice is sold in three bags", "g", ((250, "3.00"), (400, "4.40"), (750, "8.70")), "grams"),
                       ("Juice is sold in three bottles", "mL", ((330, "1.65"), (500, "2.30"), (1500, "7.20")), "millilitres"),
                       ("Shampoo is sold in three bottles", "mL", ((200, "1.90"), (450, "3.60"), (1000, "8.50")), "millilitres")])
def _(st, u, rows, name):
    pr = [D(p) * 100 / s for s, p in rows]
    b = min(pr)
    assert b == pr[1]
    return E(f"{st}. What is the lowest price per $100$ {name}, in dollars?" + table([f"Size ({u})", "Price (dollars)"], [[f"${s}$", f"${p}$"] for s, p in rows]),
             m(b), ws((pr[2], "stop-early", "That is the price for the largest size. Larger is not always cheaper."), (pr[0], "stop-early", "That is the price for the smallest size. Compare all three."),
                      (b / 100, "no-convert", f"That is the price of one unit, not of $100$ {name}."), (D(rows[0][1]), "ignored-part", "That is the lowest price of a whole pack, without looking at its size.")),
             "Divide each price by the number of hundreds: " + ", ".join(f"${p} \\div {n_(Q(s, 100))} = {n_(v)}$" for (s, p), v in zip(rows, pr)) + f". The lowest is ${n_(b)}$ dollars.",
             "How many hundreds are in each size?", [f"Eq(Min({','.join(f'Rational({D(p).p},{D(p).q})*100/{s}' for s, p in rows)}), Rational({b.p},{b.q}))"])


@B.kind("explain", 2, [("2.5", 10, "The equation $c = 2.5w$ gives the cost $c$, in dollars, of $w$ kilograms of apples. How many more kilograms can you buy for every extra", "dollars", "kilograms"),
                       ("1.25", 20, "The equation $c = 1.25n$ gives the cost $c$, in dollars, of $n$ notebooks. How many more notebooks can you buy for every extra", "dollars", "notebooks"),
                       ("12.5", 75, "The equation $V = 12.5t$ gives the number of litres $V$ that a pump moves in $t$ minutes. How many more minutes does the pump need for every extra", "litres", "minutes")])
def _(k, d, st, un, rs):
    K = D(k)
    return E(f"{st} ${d}$ {un}?", m(d / K), ws((d * K, "upside-down", f"${k}$ is the change in the left side for one unit on the right. Going back means dividing by it."), (K, "stop-early", "That is the rate in the equation, not the amount asked for."),
                                               (abs(d - K), "additive", "Subtracting has no meaning here. The two numbers have different units."), (d, "ignored-part", "The number in the equation was not used.")),
             f"One unit on the right adds ${k}$ {un}. So ${d}$ extra {un} come from ${d} \\div {k} = {n_(d / K)}$ {rs}.", "What happens to the left side when the variable on the right grows by $1$?",
             [eq(f"{d}/Rational({K.p},{K.q})", d / K)])


@B.kind("multi-step", 2, [(18, 45, 3, 60), (24, 100, 5, 36), (9, 28, 4, 30)])
def _(r, y, t, d):
    s = Q(y, t)
    v = d / (r - s)
    return E(f"Printer A prints ${r}$ pages per minute. Printer B prints ${y}$ pages every ${t}$ minutes. They start together. After how many minutes has printer A printed ${d}$ pages more than printer B?",
             m(v), ws((d / (r + s), "ignored-part", "The rates were added. That gives the time to print the pages together."), (Q(d, r), "ignored-part", "Printer B is printing too."),
                      (Q(d, abs(r - y)), "no-convert", f"${y}$ pages is for ${t}$ minutes, not for one minute."), (r - s, "stop-early", "That is how many pages printer A gains in one minute.")),
             f"Printer B prints ${y} \\div {t} = {n_(s)}$ pages per minute. Printer A gains ${r} - {n_(s)} = {n_(r - s)}$ pages each minute, so it needs ${d} \\div {n_(r - s)} = {n_(v)}$ minutes.",
             "How many pages does printer A gain in one minute?", [eq(f"{r}*{v}-Rational({y},{t})*{v}", d)])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Proportional or only linear", "A proportional relationship has the form $y = kx$.",
         "Recognise a proportional relationship and use its constant.", "Divide y by x. If the quotient is always the same, the relationship is proportional and its graph passes through the origin.")


@C.kind("find-the-mistake", 1, [((3, 5, 8, 12), "2.5", 2, 22), ((2, 6, 9, 14), "1.5", 1, 8), ((3, 5, 8, 10), "4", 2, 28)])
def _(xs, k, i, bad):
    k = D(k)
    ys = [k * x for x in xs]
    good = ys[i]
    ys[i] = Q(bad)
    return E("In the table, $y$ should be proportional to $x$, but one value of $y$ is wrong. What should that value be?" + table(["$x$", *(m(x) for x in xs)], [["$y$", *(m(y) for y in ys)]]),
             m(good), ws((bad, "stop-early", f"That is the wrong value itself. ${bad} \\div {xs[i]}$ is different from the other quotients."), (xs[i] + ys[0] - xs[0], "additive", "The difference $y - x$ was kept. The quotient $y \\div x$ must be the same."),
                         ((ys[i - 1] + ys[i + 1]) / 2, "additive", "The two neighbours were averaged, but $x$ does not grow in equal steps."), (xs[i] / k, "upside-down", "Divided by the constant instead of multiplying.")),
             f"$\\frac{{y}}{{x}} = {n_(k)}$ in the other columns, but $\\frac{{{bad}}}{{{xs[i]}}}$ is not. The value should be ${n_(k)} \\cdot {xs[i]} = {n_(good)}$.",
             "Find $y \\div x$ in every column.", [eq(f"Rational({ys[0].p},{ys[0].q})/{xs[0]}*{xs[i]}", good), eq(f"Rational({ys[3].p},{ys[3].q})/{xs[3]}*{xs[i]}", good), f"Ne({bad}, Rational({good.p},{good.q}))"])


@C.kind("figure", 2, [(3, Q(3, 2), (0, 8), (0, 12), 12, "walnuts"), (Q(5, 2), Q(1, 2), (0, 8), (0, 10), 15, "beans"), (Q(4, 3), Q(2, 3), (0, 9), (0, 10), 18, "flour")])
def _(p, q, X, Y, n, food):
    p, q = Q(p), Q(q)
    return E(f"The graph shows the cost of two kinds of {food}, P and Q. How many dollars more do ${n}$ kilograms of P cost than ${n}$ kilograms of Q?",
             m((p - q) * n), ws((p * n, "one-group", "That is the cost of P alone."), (q * n, "one-group", "That is the cost of Q alone."), (p - q, "stop-early", "That is the difference for one kilogram."), ((p + q) * n, "ignored-part", "The two costs were added.")),
             f"Both lines pass through the origin, so read one grid point on each. P costs ${rat(p) if p.q == 3 else n_(p)}$ dollars per kilogram and Q costs ${rat(q) if q.q == 3 else n_(q)}$. For ${n}$ kilograms the costs are ${n_(p * n)}$ and ${n_(q * n)}$, a difference of ${n_((p - q) * n)}$.",
             "Find a point on each line where both coordinates are whole numbers.", [eq(f"{n}*(Rational({p.p},{p.q})-Rational({q.p},{q.q}))", (p - q) * n)],
             fig=plane(x=X, y=Y, xStep=1, yStep=1, data=True, xLabel="Kilograms", yLabel="Dollars", lines=[(p, 0, "P"), (q, 0, "Q")]))


@C.kind("explain", 2, [(3, 6, 2, 2), (5, 10, 2, 3), (2, 12, 4, 2)])
def _(k, b, x, t):
    y1, y2 = k * x + b, k * x * t + b
    word = {2: "doubles", 3: "triples"}[t]
    return E(f"On the line $y = {lin(k, b)}$, the value of $x$ {word} from ${x}$ to ${x * t}$. By what number is $y$ multiplied?",
             m(Q(y2, y1)), ws((t, "additive", f"That would be true only if the line passed through the origin."), (y2 - y1, "additive", "That is the amount added to $y$. The question asks for the multiplier."),
                              (Q(y1, y2), "upside-down", "The new value must be on top."), (k, "stop-early", "That is the slope.")),
             f"At $x = {x}$, $y = {y1}$. At $x = {x * t}$, $y = {y2}$. The multiplier is $\\frac{{{y2}}}{{{y1}}} = {n_(Q(y2, y1))}$. It is not ${t}$, because the line does not pass through the origin.",
             "Find $y$ for both values of $x$ and divide.", [eq(f"Rational({k}*{x * t}+{b},{k}*{x}+{b})", Q(y2, y1))])


@C.kind("reverse", 2, [(12, 3, 30), (20, 4, 28), (40, -2, 24)])
def _(y1, d, y2):
    a = Q(y1 * d, y2 - y1)
    e = f"a {'+' if d > 0 else '-'} {abs(d)}"
    k = y1 / a
    return E(f"The graph of a proportional relationship passes through the points $(a,\\ {y1})$ and $({e},\\ {y2})$. What is the value of $a$?",
             m(a), ws((k, "stop-early", "That is the constant of proportionality."), (a + d, "stop-early", f"That is ${e}$, not $a$."), (Q(y1, abs(d)), "ignored-part", f"${y1}$ was divided by ${abs(d)}$, the difference of the two $x$-values. That is not $a$, because the difference of the $y$-values is ${abs(y2 - y1)}$, not ${y1}$.")),
             f"$\\frac{{{y1}}}{{a}} = \\frac{{{y2}}}{{{e}}}$, so ${y1}({e}) = {y2}a$ and $a = {n_(a)}$. Another way: $y$ changes by ${y2 - y1}$ while $x$ changes by ${d}$, so $k = {n_(k)}$ and $a = {y1} \\div {n_(k)} = {n_(a)}$.",
             "What is equal at every point of a proportional relationship?", [f"Eq(Rational({y1})/{a}, Rational({y2})/({a}+({d})))"])


@C.kind("multi-step", 3, [("c + 2", "3c - 12", 1, 2, 3, -12), ("9 - c", "2c - 10", -1, 9, 2, -10), ("2c + 3", "4c - 6", 2, 3, 4, -6)])
def _(s1, s2, p, q, r, s):
    c = Q(-s, r)
    k = p * c + q
    return E(f"In the equation $y = ({s1})x + {s2}$, $c$ is a constant, and $y$ is proportional to $x$. What is the constant of proportionality?",
             m(k), ws((c, "stop-early", "That is $c$. The constant of proportionality is the coefficient of $x$."), (q, "ignored-part", f"That is the coefficient of $x$ when $c = 0$, but then the graph misses the origin."),
                      (Q(-q, p), "upside-down", "That value of $c$ makes the coefficient of $x$ zero. The other term must be zero."), (q - p * c, "ignored-part", "The sign of $c$ is wrong.")),
             f"The graph must pass through the origin, so ${s2} = 0$ and $c = {n_(c)}$. Then ${s1} = {n_(k)}$ and $y = {n_(k)}x$.",
             "What must the term without $x$ be?", [f"Eq({r}*Rational({c.p},{c.q})+({s}), 0)", eq(f"{p}*Rational({c.p},{c.q})+{q}", k)])


# ---------------------------------------------------------------- D
Dp = Part("D", 2, "Changing units", "Change every unit in the rate before you calculate.",
          "Convert units in rates, areas and volumes.", "Write the rate as a fraction with units, then multiply by fractions equal to one until the unwanted units cancel.")


@Dp.kind("stripped-drill", 1, [("A speed in kilometres per hour is changed to metres per second", 1000, 3600, "1 kilometre is 1000 metres", "1 hour is 3600 seconds"),
                               ("A flow in litres per minute is changed to millilitres per second", 1000, 60, "1 litre is 1000 millilitres", "1 minute is 60 seconds"),
                               ("A speed in metres per minute is changed to kilometres per hour", 60, 1000, "1 hour is 60 minutes", "1 kilometre is 1000 metres")])
def _(st, up, dn, f1, f2):
    v = Q(up, dn)
    f1, f2 = (" ".join(f"${w}$" if w.isdigit() else w for w in f.split()) for f in (f1, f2))
    return E(f"{st}. By what fraction is the number multiplied?",
             fr(v), [(fr(1 / v), "upside-down", "That changes the units in the opposite direction."), (fr(up), "no-convert", f"Only one unit was changed. Remember that {f2}."), (fr(Q(1, dn)), "no-convert", f"Only one unit was changed. Remember that {f1}.")],
             f"{f1[:1].upper() + f1[1:]} and {f2}, so multiply by ${up}$ and divide by ${dn}$: $\\frac{{{up}}}{{{dn}}} = {rat(v)}$.",
             "Start from a rate of $1$ and change one unit at a time.", [f"Eq(Rational({up},{dn}), Rational({v.p},{v.q}))"])


@Dp.kind("direct", 2, [("A snail moves $8$ centimetres per minute. What is its speed in metres per hour?", 8, 60, 100, "centimetres", "metre", ""), ("A walkway moves $25$ centimetres per second. What is its speed in kilometres per hour?", 25, 3600, 100000, "centimetres", "kilometre", ""),
                       ("A tap drips $3$ millilitres every $2$ seconds. How many litres does it lose in one hour?", Q(3, 2), 3600, 1000, "millilitres", "litre", "$3 \\div 2 = 1.5$ millilitres per second. ")])
def _(st, v, t, l, sm, lg, pre):
    a = Q(v) * t / l
    return E(st, m(a), ws((Q(v) / l, "no-convert", "The time was not changed to hours."), (Q(v) * t, "no-convert", "The time was changed, but the other unit was not."), (Q(v) * l / t, "upside-down", "The multiplying and the dividing were swapped."), (a / 60, "no-convert", "One factor of $60$ is missing.")),
             f"{pre}In one hour the amount is ${n_(v)} \\cdot {t} = {n_(Q(v) * t)}$ {sm}. There are ${big(l)}$ {sm} in one {lg}: ${n_(Q(v) * t)} \\div {big(l)} = {n_(a)}$.",
             "First find the amount in one hour. Then change the other unit.", [eq(f"Rational({Q(v).p},{Q(v).q})*{t}/{l}", a)])


@Dp.kind("find-the-mistake", 2, [("yard", "feet", 3, 108, "A floor has an area of", "square feet", "square yards"), ("foot", "inches", 12, 720, "A tray has an area of", "square inches", "square feet"), ("centimetre", "millimetres", 10, 450, "A stamp has an area of", "square millimetres", "square centimetres")])
def _(big_, small, k, ar, st, u1, u2):
    a = Q(ar, k * k)
    return E(f"{st} ${ar}$ {u1}. Omar divides by ${k}$ to change this to {u2}, because $1$ {big_} is ${k}$ {small}. He is wrong. What is the area in {u2}?",
             m(a), ws((Q(ar, k), "length-factor", f"That is Omar's answer. A square with side $1$ {big_} holds ${k} \\cdot {k}$ small squares."), (Q(ar, 2 * k), "length-factor", f"The factor is ${k}$ squared, not ${k}$ doubled."), (Q(ar, k ** 3), "length-factor", "That factor is for volumes."), (ar * k * k, "upside-down", "A larger unit gives a smaller number.")),
             f"A square with side $1$ {big_} is ${k}$ by ${k}$ {small}, so it holds ${k * k}$ small squares. ${ar} \\div {k * k} = {n_(a)}$.",
             f"Draw a square with side $1$ {big_}. How many small squares fit in it?", [eq(f"Rational({ar},{k}**2)", a)])


@Dp.kind("multi-step", 2, [("0.6", 250), ("0.9", 500), ("1.2", 400)])
def _(V, r):
    v = D(V)
    s = v * 10 ** 6 / r
    return E(f"An empty tank holds ${V}$ cubic metres. Water flows in at ${r}$ cubic centimetres per second. How many minutes does it take to fill the tank? ($1$ metre is $100$ centimetres.)",
             m(s / 60), ws((s, "no-convert", "That is the time in seconds."), (v * 100 / r / 60, "length-factor", "A cubic metre is $100 \\cdot 100 \\cdot 100$ cubic centimetres, not $100$."), (v * 10 ** 4 / r / 60, "length-factor", "The factor $100 \\cdot 100$ is for areas. A volume needs one more factor of $100$."), (s / 3600, "no-convert", "That is the time in hours.")),
             f"$1$ cubic metre is $100^3 = 1\\,000\\,000$ cubic centimetres, so the tank holds ${big(v * 10 ** 6)}$. The time is ${big(v * 10 ** 6)} \\div {r} = {s}$ seconds, or ${s} \\div 60 = {n_(s / 60)}$ minutes.",
             "How many cubic centimetres are in one cubic metre?", [eq(f"Rational({v.p},{v.q})*100**3/{r}/60", s / 60)])


@Dp.kind("figure", 1, [("bushel", 4, "pecks", "peck", 8, "quarts", 240), ("mile", 8, "furlongs", "furlong", 220, "yards", 5720), ("gallon", 4, "quarts", "quart", 32, "fluid ounces", 320)])
def _(a, k, b, b1, l, c, n):
    v = Q(n, k * l)
    return E(f"The table shows how some units are related. How many {a}s are equal to ${big(n)}$ {c}?" + table(["Unit", "Equal to"], [[f"$1$ {a}", f"${k}$ {b}"], [f"$1$ {b1}", f"${l}$ {c}"]]),
             m(v), ws((Q(n, l), "stop-early", f"That is the number of {b}."), (Q(n, k), "ignored-part", f"The {c} were divided as if they were {b}."), (Q(n, k + l), "additive", "The two factors must be multiplied, not added.")),
             f"$1$ {a} is ${k} \\cdot {l} = {k * l}$ {c}. So ${big(n)} \\div {k * l} = {n_(v)}$.", f"How many {c} are in $1$ {a}?", [eq(f"Rational({n},{k}*{l})", v)])


@Dp.kind("figure", 2, [(20, 15, 30, 25, "A bus"), (25, 20, 30, 30, "A tram"), (15, 20, 30, 45, "A train")])
def _(x, y, X, Y, who):
    v = Q(60 * y, x)
    return E(f"{who} moves at a constant speed. The graph shows its distance from the station. What is its speed in kilometres per hour?",
             m(v), ws((Q(y, x), "no-convert", "That is the speed in kilometres per minute."), (Q(60 * x, y), "upside-down", "The minutes were divided by the kilometres."), (Q(x, y), "upside-down", "That is the number of minutes for one kilometre."), (y * 60, "ignored-part", f"The distance ${y}$ kilometres takes ${x}$ minutes, not one minute.")),
             f"The marked point shows ${y}$ kilometres in ${x}$ minutes. In $60$ minutes the distance is ${y} \\cdot \\frac{{60}}{{{x}}} = {n_(v)}$ kilometres.",
             "Read the marked point. What part of an hour is that time?", [eq(f"Rational({y},1)/Rational({x},60)", v)],
             fig=plane(x=(0, X), y=(0, Y), xStep=5, yStep=5, data=True, xLabel="Minutes", yLabel="Kilometres", lines=[(Q(y, x), 0)], points=[(x, y)]))


# ---------------------------------------------------------------- E
Ep = Part("E", 2, "Scale and density", "A density is an amount for one unit of volume or area.",
          "Use a scale or a density, forwards and backwards.", "Write what one unit stands for. Lengths use the scale factor, areas use its square.")


@Ep.kind("figure", 1, [([(1, 1), (1, 5), (5, 5), (5, 3)], (7, 6), 200, 4, "Ana walks"), ([(1, 5), (4, 5), (4, 1), (8, 1), (8, 2)], (9, 6), 250, 5, "Ben jogs"), ([(1, 1), (4, 1), (4, 4), (7, 4)], (8, 5), 500, 15, "Lena cycles")])
def _(path, size, s, v, who):
    n = sum(abs(a - c) + abs(b - d) for (a, b), (c, d) in zip(path, path[1:]))
    km = Q(n * s, 1000)
    t = km / v * 60
    return E(f"On the map, the side of each square represents ${s}$ metres. {who} along the marked path from A to B at ${v}$ kilometres per hour. How many minutes does this take?",
             m(t), ws((km / v, "no-convert", "That is the time in hours."), (60 * v / km, "upside-down", "The speed was divided by the distance."), (Q(n * s, v), "no-convert", "The distance is in metres but the speed is in kilometres."), (km, "stop-early", "That is the length of the path in kilometres.")),
             f"The path is ${n}$ squares long: ${n} \\cdot {s} = {n * s}$ metres, or ${n_(km)}$ kilometres. The time is ${n_(km)} \\div {v} = {n_(km / v)}$ hours, which is ${n_(t)}$ minutes.",
             "Count the sides of squares along the path.", [eq(f"Rational({n}*{s},1000)/{v}*60", t)],
             fig=plane(x=(0, size[0]), y=(0, size[1]), bare=True, paths=[path], points=[(*path[0], "A"), (*path[-1], "B")]))


@Ep.kind("reverse", 2, [(6, "5", "1.08"), (5, "8", "1"), (4, "7.5", "0.48")])
def _(e, d, M):
    de, ma = D(d), D(M)
    assert e ** 3 * de == ma * 1000
    return E(f"A solid metal cube has a mass of ${M}$ {'kilogram' if M == '1' else 'kilograms'}. The density of the metal is ${d}$ grams per cubic centimetre. What is the length of an edge of the cube, in centimetres?",
             m(e), ws((e ** 3, "stop-early", "That is the volume of the cube."), (Q(e ** 3, 3), "length-factor", "The volume was divided by $3$. The edge is the cube root of the volume."), (ma * 1000 * de, "upside-down", "The volume is the mass divided by the density."), (Q(e ** 3, 1000), "no-convert", "The mass must be in grams.")),
             f"The mass is ${n_(ma * 1000)}$ grams, so the volume is ${n_(ma * 1000)} \\div {d} = {e ** 3}$ cubic centimetres. The edge is $\\sqrt[3]{{{e ** 3}}} = {e}$.",
             "Change the mass to grams, then find the volume.", [eq(f"cbrt(Rational({ma.p},{ma.q})*1000/Rational({de.p},{de.q}))", e)])


@Ep.kind("figure", 2, [("North", 10, 300, "South", 30, 100), ("East", 20, 450, "West", 40, 150), ("Old", 15, 600, "New", 5, 200)])
def _(a, s1, d1, b, s2, d2):
    T = s1 * d1 + s2 * d2
    v = Q(T, s1 + s2)
    return E("A town has two districts, shown in the table. How many people per square kilometre live in the whole town?" + table(["District", "Area (square km)", "People per square km"], [[a, f"${s1}$", f"${d1}$"], [b, f"${s2}$", f"${d2}$"]]),
             m(v), ws((Q(d1 + d2, 2), "average-of-rates", "The two densities were averaged, but the areas are different."), (d1 + d2, "average-of-rates", "Densities cannot be added."), (T, "stop-early", "That is the number of people in the town."), (Q(T, 2), "ignored-part", "Divide by the total area, not by the number of districts.")),
             f"People: ${s1} \\cdot {d1} + {s2} \\cdot {d2} = {big(T)}$. Area: ${s1} + {s2} = {s1 + s2}$. The density is ${big(T)} \\div {s1 + s2} = {n_(v)}$.",
             "Find the total number of people and the total area.", [eq(f"Rational({s1}*{d1}+{s2}*{d2},{s1}+{s2})", v)])


@Ep.kind("multi-step", 2, [(1, 4, 15, "A garden"), (2, 5, 12, "A hall"), (1, 3, 8, "A room")])
def _(c, r, ar, what):
    k = Q(r, c)
    v = ar * k * k
    return E(f"On a plan, ${c}$ {'centimetre represents' if c == 1 else 'centimetres represent'} ${r}$ metres. {what} has an area of ${ar}$ square centimetres on the plan. What is its real area, in square metres?",
             m(v), ws((ar * k, "length-factor"), (ar * k * 2, "length-factor", "The scale factor was doubled. It must be squared."), (ar + k * k, "additive", "Multiply the area by the square of the scale factor, do not add."), (ar / k, "length-factor", "The real area must be found by multiplying, and an area needs the factor squared.")),
             f"$1$ centimetre represents ${n_(k)}$ metres, so $1$ square centimetre represents ${n_(k)}^2 = {n_(k * k)}$ square metres. The real area is ${ar} \\cdot {n_(k * k)} = {n_(v)}$.",
             "What real area does one square centimetre represent?", [eq(f"{ar}*Rational({r},{c})**2", v)])


@Ep.kind("reverse", 3, [(3, 2, 5, 4), (4, 3, 2, 5), (5, 6, 3, 4)])
def _(a, b, c, d):
    v = Q(a * d, b * c)
    return E(f"The masses of solids P and Q are in the ratio ${a} : {b}$. Their volumes are in the ratio ${c} : {d}$. How many times the density of Q is the density of P? Write a fraction.",
             fr(v), [(fr(Q(a * c, b * d)), "upside-down", "The ratios were multiplied. Density is mass divided by volume."), (fr(1 / v), "upside-down", "That compares Q with P."), (fr(Q(a, b)), "ignored-part", "That is the ratio of the masses. The volumes are different too."), (fr(Q(c, d)), "ignored-part", "That is the ratio of the volumes.")],
             f"Take masses ${a}$ and ${b}$, volumes ${c}$ and ${d}$. The densities are $\\frac{{{a}}}{{{c}}}$ and $\\frac{{{b}}}{{{d}}}$, and $\\frac{{{a}}}{{{c}}} \\div \\frac{{{b}}}{{{d}}} = \\frac{{{a}}}{{{c}}} \\cdot \\frac{{{d}}}{{{b}}} = {rat(v)}$.",
             "Choose easy masses and volumes that fit the ratios.", [eq(f"Rational({a},{c})/Rational({b},{d})", v)])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, "Rates that work together", "Add or subtract amounts per minute, never minutes.",
          "Combine rates in one situation.", "Write each rate for the same unit of time. Then add them, subtract them, or find the total amount and the total time.")


@Fp.kind("multi-step", 2, [(40, 5, 3, 60, 360), (54, 6, 2, 50, 400), (60, 4, 5, 80, 280)])
def _(p, t, l, s, V):
    r = Q(p, t)
    v = Q(V - s) / (r - l)
    return E(f"A tank holds ${V}$ litres and now contains ${s}$ litres of water. A pump adds ${p}$ litres every ${t}$ minutes, and a leak loses ${l}$ litres every minute. After how many minutes is the tank full?",
             m(v), ws(((V - s) / r, "ignored-part", "The leak was not used."), (V / (r - l), "ignored-part", f"The tank is not empty at the start. It already contains ${s}$ litres."), ((V - s) / (r + l), "ignored-part", "The leak takes water away, so its rate is subtracted."), (r - l, "stop-early", "That is the number of litres gained in one minute.")),
             f"The pump adds ${p} \\div {t} = {n_(r)}$ litres per minute, so the tank gains ${n_(r)} - {l} = {n_(r - l)}$ litres per minute. It needs ${V} - {s} = {V - s}$ litres: ${V - s} \\div {n_(r - l)} = {n_(v)}$ minutes.",
             "By how many litres does the water rise in one minute?", [eq(f"{s}+(Rational({p},{t})-{l})*{v}", V)])


@Fp.kind("figure", 2, [([(0, 0), (20, 10), (30, 10), (50, 40)], 10), ([(0, 0), (20, 15), (50, 15), (80, 60)], 5), ([(0, 0), (30, 20), (60, 20), (90, 45)], 5)])
def _(ps, ys):
    T, S_ = ps[-1]
    mv = T - (ps[2][0] - ps[1][0])
    v1, v2 = Q(60 * ps[1][1], ps[1][0]), Q(60 * (S_ - ps[2][1]), T - ps[2][0])
    v = Q(60 * S_, T)
    return E("The graph shows a car trip with one stop. What is the average speed for the whole trip, including the stop, in kilometres per hour?",
             m(v), ws((Q(60 * S_, mv), "ignored-part", "The time of the stop was left out."), ((v1 + v2) / 2, "average-of-rates", "The speeds of the two moving parts were averaged. Use the total distance and the total time."), (Q(S_, T), "no-convert", "That is in kilometres per minute."), (v2, "stop-early", "That is the speed of the last part only.")),
             f"The car travels ${S_}$ kilometres in ${T}$ minutes. $\\frac{{{S_}}}{{{T}}} \\cdot 60 = {n_(v)}$ kilometres per hour.",
             "Only the end point of the graph is needed.", [eq(f"Rational({S_})/Rational({T},60)", v)],
             fig=plane(x=(0, T), y=(0, S_), xStep=10, yStep=ys, data=True, xLabel="Minutes", yLabel="Kilometres", paths=[ps]))


@Fp.kind("reverse", 2, [(6, "1.75", 63), (8, "1.5", 60), (5, "1.6", 56)])
def _(f, p, b):
    pr = D(p)
    L = b / pr
    v = L * 100 / f
    return E(f"A car uses ${f}$ litres of fuel for every $100$ kilometres. Fuel costs ${p}$ dollars per litre. How many kilometres can the car travel on ${b}$ dollars of fuel?",
             m(v), ws((L, "stop-early", "That is the number of litres."), (L * f, "upside-down", "The number of litres was multiplied by the fuel use. Divide by it, then multiply by $100$."), (Q(100 * b, f), "ignored-part", "The dollars were used as if they were litres."), (Q(L, f), "stop-early", "That is the number of hundreds of kilometres.")),
             f"${b}$ dollars buys ${b} \\div {p} = {n_(L)}$ litres. That is ${n_(L)} \\div {f} = {n_(L / f)}$ times ${f}$ litres, so the car travels ${n_(L / f)} \\cdot 100 = {n_(v)}$ kilometres.",
             "How many litres does the money buy?", [eq(f"{v}/Rational(100)*{f}*Rational({pr.p},{pr.q})", b)])


@Fp.kind("explain", 2, [(30, 60, "drives"), (40, 60, "drives"), (12, 24, "cycles")])
def _(a, b, vb):
    v = Q(2 * a * b, a + b)
    d = a * b // gcd(a, b)
    return E(f"Sara {vb} from her village to the city at ${a}$ kilometres per hour and returns along the same road at ${b}$ kilometres per hour. What is her average speed for the two journeys together, in kilometres per hour?",
             m(v), ws((Q(a + b, 2), "average-of-rates", "She spends more time at the lower speed, so the average is not in the middle."), (v / 2, "ignored-part", "The distance was counted once, but she travels it twice."), (b - a, "ignored-part", "The difference of the speeds is not an average.")),
             f"The distance does not matter, so take ${d}$ kilometres each way. The times are ${d // a}$ and ${d // b}$ hours. The average speed is $\\frac{{{2 * d}}}{{{d // a + d // b}}} = {n_(v)}$.",
             "Choose a distance that is easy to divide by both speeds.", [eq(f"Rational(2*{d})/(Rational({d},{a})+Rational({d},{b}))", v)])


@Fp.kind("recall", 3, [(8, 15, 6, "printers", "print a book", "minutes"), (6, 20, 8, "pumps", "empty a pool", "hours"), (10, 12, 8, "ovens", "bake an order of bread", "hours")])
def _(n, t, u, th, job, un):
    v = Q(n * t, u) - n
    return E(f"${n}$ identical {th} {job} in ${t}$ {un}. How many more of these {th} are needed to do the same job in ${u}$ {un}?",
             m(v), ws((v + n, "stop-early", f"That is the total number of {th}. The question asks how many more."), (t - u, "additive", f"The time saved is not a number of {th}."), (Q(n * u, t), "upside-down", f"That would mean fewer {th} for a shorter time."), (Q(n * t, u) + n, "ignored-part", f"The first ${n}$ {th} are part of the total. Subtract them.")),
             f"The job takes ${n} \\cdot {t} = {n * t}$ {un} for one {th[:-1]}. To finish in ${u}$ {un}, ${n * t} \\div {u} = {n * t // u}$ are needed, so ${n * t // u} - {n} = {v}$ more.",
             f"How long would one {th[:-1]} need for the whole job?", [eq(f"Rational({n}*{t},{u})-{n}", v), eq(f"({n}+{v})*{u}", n * t)])


# ---------------------------------------------------------------- G
G = Part("G", 3, "Unknown amounts and linked ratios", "Write the amounts as $ak$ and $bk$, or make the common quantity equal.",
         "Solve problems where a ratio changes or two ratios are linked.", "Use one letter for the size of a part. Two ratios are joined through the quantity they share.")


@G.kind("reverse", 2, [(3, 5, 6, 3, 4, "boys", "girls", "a club"), (2, 3, 10, 1, 1, "men", "women", "a choir"), (5, 8, 7, 3, 4, "adults", "children", "a swimming class")])
def _(a, b, d, p, q, X, Y, pl):
    k = Q(d * q, p * b - a * q)
    assert k.q == 1
    return E(f"The ratio of {X} to {Y} in {pl} is ${a} : {b}$. After ${d}$ more {X} join, the ratio is ${p} : {q}$. How many people were there at first?",
             m(k * (a + b)), ws((k * (a + b) + d, "stop-early", f"That is the number after ${d}$ more people join."), (k * a, "one-group", f"That is only the number of {X} at first."), (k * b, "one-group", f"That is only the number of {Y}.")),
             f"Let there be ${a}k$ {X} and ${b}k$ {Y}. Then $\\frac{{{a}k + {d}}}{{{b}k}} = \\frac{{{p}}}{{{q}}}$" + (f", so ${q}({a}k + {d}) = {p * b}k$" if q > 1 else f", so ${a}k + {d} = {b}k$") + f" and $k = {k}$. At first there were ${a + b} \\cdot {k} = {k * (a + b)}$ people.",
             f"The number of {Y} does not change.", [eq(f"Rational({a}*{k}+{d},{b}*{k})", Q(p, q))])


def _two(p, q):
    """pa + qb, starting with a positive term."""
    t = lambda c, x: x if abs(c) == 1 else f"{abs(c)}{x}"
    return f"{t(p, 'a')} {'+' if q > 0 else '-'} {t(q, 'b')}" if p > 0 else f"{t(q, 'b')} - {t(p, 'a')}"


@G.kind("direct", 2, [(3, 5, (1, 2), (-1, 3)), (2, 7, (3, 1), (1, 1)), (5, 4, (2, -1), (1, 3))])
def _(a, b, u, w):
    f = lambda c, x, y: c[0] * x + c[1] * y
    v, sw = Q(f(u, a, b), f(w, a, b)), Q(f(u, b, a), f(w, b, a))
    return E(f"If $\\frac{{a}}{{b}} = \\frac{{{a}}}{{{b}}}$, what is the value of $\\frac{{{_two(*u)}}}{{{_two(*w)}}}$? Write a fraction.",
             fr(v), [(fr(sw), "upside-down", f"The values were swapped: $a$ goes with ${a}$ and $b$ with ${b}$."), (fr(1 / v), "upside-down", "The fraction is upside down."), (fr(Q(a, b)), "ignored-part", "That is only the given ratio."), (fr(Q(sum(u), sum(w)) * Q(a, b)), "additive", "The fraction cannot be split up like that. Use $a$ and $b$ in both the top and the bottom.")],
             f"Only the ratio matters, so use $a = {a}$ and $b = {b}$. The top is ${f(u, a, b)}$ and the bottom is ${f(w, a, b)}$, which gives ${rat(v)}$.",
             "The answer is the same for every pair with this ratio. Pick the easiest pair.", [f"Eq(simplify(({u[0]}*{a}*t+({u[1]})*{b}*t)/(({w[0]})*{a}*t+({w[1]})*{b}*t)), Rational({v.p},{v.q}))"])


@G.kind("figure", 3, [(2, 3, 4, 1, 46), (3, 2, 5, 4, 66), (1, 4, 6, 5, 50)])
def _(a, b, c, d, T):
    L = b * c // gcd(b, c)
    x, y, z = a * L // b, L, d * L // c
    u = Q(T, x + y + z)
    assert u.q == 1
    ln = 12 / (x + y + z)
    pts = {"A": (0, 0), "B": (x * ln, 0), "C": ((x + y) * ln, 0), "D": (12, 0), "h": (6, 1)}
    f1 = f"$AB : BC = {a} : {b} = {x} : {y}$"
    return E(f"Points $A$, $B$, $C$ and $D$ lie on a line in this order. $AB : BC = {a} : {b}$, $BC : CD = {c} : {d}$ and $AD = {T}$. What is the length of $BC$?",
             m(u * y), ws((Q(T * b, a + b + d), "ignored-part", f"The ratios were joined without making $BC$ the same number of parts in both."), (u * x, "one-group", "That is $AB$."), (u * z, "one-group", "That is $CD$."), (Q(T, 3), "ignored-part", "The three parts are not equal.")),
             f"Make $BC$ the same in both ratios: {f1} and $BC : CD = {c} : {d} = {y} : {z}$. So $AB : BC : CD = {x} : {y} : {z}$, which is ${x + y + z}$ parts. One part is ${u}$ and $BC = {y} \\cdot {u} = {u * y}$.",
             f"$BC$ is ${b}$ parts in one ratio and ${c}$ parts in the other. Find a common multiple.", [eq(f"{u * y}*(Rational({a},{b})+1+Rational({d},{c}))", T)],
             fig=geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "D")], show="ABCD", height=90))


@G.kind("compare", 3, [(1, 3, 2, 3), (1, 2, 3, 5), (1, 1, 1, 4)])
def _(a, b, c, d):
    p, q = Q(a, a + b), Q(c, c + d)
    v = (p + q) / 2
    return E(f"Drink P has juice and water in the ratio ${a} : {b}$. Drink Q has juice and water in the ratio ${c} : {d}$. Equal volumes of P and Q are mixed. What fraction of the mixture is juice?",
             fr(v), [(fr(Q(a + c, a + b + c + d)), "additive", "The parts were added, but a part of P and a part of Q have different sizes."), (fr(p + q), "ignored-part", "The two fractions were added. The mixture has twice the volume, so divide by $2$."), (fr((Q(a, b) + Q(c, d)) / 2), "stop-early", "Those are ratios of juice to water, not fractions of the whole drink."), (fr(1 - v), "one-group", "That is the fraction of water.")],
             f"Juice is $\\frac{{{a}}}{{{a + b}}}$ of P and $\\frac{{{c}}}{{{c + d}}}$ of Q. With $1$ litre of each, the $2$ litres hold $\\frac{{{a}}}{{{a + b}}} + \\frac{{{c}}}{{{c + d}}} = {rat(p + q)}$ litres of juice, which is ${rat(v)}$ of the mixture.",
             "Take $1$ litre of each drink. How much juice is in each litre?", [eq(f"(Rational({a},{a + b})+Rational({c},{c + d}))/2", v)])


@G.kind("modelling", 3, [("A machine fills $b$ bottles in $s$ seconds. Write an expression for the number of minutes it needs to fill $n$ bottles.", "\\frac{ns}{60b}", ["\\frac{60ns}{b}", "\\frac{nb}{60s}", "\\frac{ns}{b}"], "One bottle takes $\\frac{s}{b}$ seconds, so $n$ bottles take $\\frac{ns}{b}$ seconds. Divide by $60$ to get minutes.", "Eq(simplify(n*(s/b)/60 - n*s/(60*b)), 0)"),
                          ("A printer prints $p$ pages in $m$ minutes. Write an expression for the number of pages it prints in $h$ hours.", "\\frac{60hp}{m}", ["\\frac{hp}{60m}", "\\frac{60hm}{p}", "\\frac{hp}{m}"], "It prints $\\frac{p}{m}$ pages in one minute, and $h$ hours is $60h$ minutes. The number of pages is $60h \\cdot \\frac{p}{m}$.", "Eq(simplify((p/m)*(60*h) - 60*h*p/m), 0)"),
                          ("A car uses $f$ litres of fuel for every $k$ kilometres. Fuel costs $c$ cents per litre. Write an expression for the cost, in dollars, of driving $n$ kilometres.", "\\frac{cfn}{100k}", ["\\frac{100cfn}{k}", "\\frac{ckn}{100f}", "\\frac{cfn}{k}"], "One kilometre uses $\\frac{f}{k}$ litres, so $n$ kilometres use $\\frac{fn}{k}$ litres and cost $\\frac{cfn}{k}$ cents. Divide by $100$ to get dollars.", "Eq(simplify((f/k)*n*c/100 - c*f*n/(100*k)), 0)")])
def _(st, ans, wr, why, ck):
    return E(st, f"${ans}$", [(f"${wr[0]}$", "upside-down", "The unit was changed in the wrong direction."), (f"${wr[1]}$", "upside-down"), (f"${wr[2]}$", "no-convert")],
             why, "Put numbers in place of the letters. What would you do with them?", [ck])


@G.kind("multi-step", 3, [(4, 6, 4, 10, 8), (6, 9, 12, 8, 10), (10, 4, 6, 21, 25)])
def _(x1, y1, y2, z2, x):
    y = Q(y1 * x, x1)
    z = y * Q(z2, y2)
    return E(f"$y$ is proportional to $x$, and $z$ is proportional to $y$. When $x = {x1}$, $y = {y1}$. When $y = {y2}$, $z = {z2}$. What is the value of $z$ when $x = {x}$?",
             m(z), ws((y, "stop-early", "That is the value of $y$."), (Q(z2 * x, y2), "ignored-part", f"The value ${x}$ was used for $y$. It is a value of $x$."), (x * Q(x1, y1) * Q(z2, y2), "upside-down", "The first constant is upside down."), (y * Q(y2, z2), "upside-down", "The second constant is upside down.")),
             f"$y = \\frac{{{y1}}}{{{x1}}}x$, so $x = {x}$ gives $y = {n_(y)}$. $z = \\frac{{{z2}}}{{{y2}}}y$, so $z = \\frac{{{z2}}}{{{y2}}} \\cdot {n_(y)} = {n_(z)}$.",
             "First find $y$ for the given $x$.", [eq(f"Rational({y1},{x1})*{x}*Rational({z2},{y2})", z)])


# ---------------------------------------------------------------- Challenge
H = Part("Challenge", 3, "Challenge", "Write what stays the same, then build an equation.",
         "Combine several rates or ratios in one problem.", "Look for the quantity that is equal in both situations: the distance, the time or the finished part of the job.")


@H.kind("reverse", 4, [(40, 60, 10, 5, "drives"), (60, 80, 12, 8, "drives"), (12, 15, 6, 4, "cycles")])
def _(v, w, l, e, vb):
    d = Q(l + e, 60) / (Q(1, v) - Q(1, w))
    k = Q(v * w, w - v)
    return E(f"Ivan {vb} to work along the same road and leaves at the same time every day. At ${v}$ kilometres per hour he is ${l}$ minutes late. At ${w}$ kilometres per hour he is ${e}$ minutes early. How many kilometres long is the road?",
             m(d), ws((Q(l - e, 60) * k, "ignored-part", f"${l}$ minutes late and ${e}$ minutes early are on opposite sides of the start of work. Add them."), (Q(l, 60) * k, "ignored-part", f"The ${e}$ minutes were not used."), (Q(l + e, 60) * (w - v), "average-of-rates", "The difference of the speeds was multiplied by the difference of the times. That is not the distance."), (Q(l + e, 60) * w, "ignored-part", f"${l + e}$ minutes is the difference of the two times, not the time of a trip.")),
             f"The two trips differ by ${l} + {e} = {l + e}$ minutes, or ${rat(Q(l + e, 60))}$ hour. So $\\frac{{d}}{{{v}}} - \\frac{{d}}{{{w}}} = {rat(Q(l + e, 60))}$, which is $\\frac{{d}}{{{n_(k)}}} = {rat(Q(l + e, 60))}$, and $d = {n_(d)}$.",
             "How many minutes shorter is the faster trip?", [eq(f"{d}/Rational({v})-{d}/Rational({w})", Q(l + e, 60))])


@H.kind("multi-step", 4, [(12, 6, 2), (10, 15, 3), (18, 9, 4)])
def _(a, b, t):
    done = t * (Q(1, a) + Q(1, b))
    v = (1 - done) * a
    return E(f"Pump A alone fills a pool in ${a}$ hours. Pump B alone fills it in ${b}$ hours. They start together, but pump B stops after ${t}$ hours. How many more hours does pump A need to finish filling the pool?",
             m(v), ws((v + t, "stop-early", "That is the total time from the start. The question asks for the time after pump B stops."), (a - t, "ignored-part", "The water from pump B was not counted."), ((1 - done) * b, "ignored-part", "That is the time pump B would need. Pump B has stopped.")),
             f"In one hour the pumps fill $\\frac{{1}}{{{a}}} + \\frac{{1}}{{{b}}} = {rat(done / t)}$ of the pool. After ${t}$ hours ${rat(done)}$ is full and ${rat(1 - done)}$ is empty. Pump A needs ${rat(1 - done)} \\cdot {a} = {n_(v)}$ hours.",
             "What part of the pool does each pump fill in one hour?", [eq(f"Rational({t},{a})+Rational({t},{b})+Rational({v})/{a}", 1)])


@H.kind("compare", 5, [(100, 80), (120, 100), (200, 160)])
def _(L, b):
    v = Q(L * L, b) - L
    g = L - b
    return E(f"Ana and Bea run a ${L}$ metre race. When Ana finishes, Bea has run ${b}$ metres. They race again at the same speeds, but Ana starts some distance behind the starting line, and they finish together. How many metres behind the line does Ana start?",
             m(v), ws((g, "additive", f"While Bea runs the last ${g}$ metres, Ana runs farther than ${g}$ metres."), (Q(g * b, L), "upside-down", "The ratio of the speeds was used the wrong way round. Ana is the faster runner."), (2 * g, "additive", "The distance is not doubled. Use the ratio of the speeds."), (v + L, "stop-early", "That is the whole distance that Ana runs.")),
             f"Ana runs ${L}$ metres while Bea runs ${b}$, so Ana's speed is $\\frac{{{L}}}{{{b}}} = {rat(Q(L, b))}$ of Bea's. While Bea runs ${L}$ metres, Ana runs ${L} \\cdot {rat(Q(L, b))} = {n_(v + L)}$ metres. She starts ${n_(v + L)} - {L} = {n_(v)}$ metres behind the line.",
             f"How far does Ana run while Bea runs the full ${L}$ metres?", [eq(f"Rational({L}+{v},{L})", Q(L, b))])


@H.kind("modelling", 5, [(3, 2, 1, 4, 1, 1, 10), (3, 1, 1, 3, 2, 3, 14), (4, 1, 1, 1, 3, 2, 20)])
def _(a, b, c, d, e, f, q):
    p1, p2, t = Q(a, a + b), Q(c, c + d), Q(e, e + f)
    x = q * (t - p2) / (p1 - t)
    assert x > 0
    return E(f"Alloy P contains copper and zinc in the ratio ${a} : {b}$ by mass. Alloy Q contains them in the ratio ${c} : {d}$. How many kilograms of P must be melted with ${q}$ kilograms of Q to get copper and zinc in the ratio ${e} : {f}$?",
             m(x), ws((q, "average-of-rates", "Equal masses give a different ratio. Check how much copper they contain."), (Q(q * q) / x, "upside-down", "The two alloys were swapped."), (x + q, "stop-early", "That is the mass of the whole new alloy.")),
             f"Copper is ${rat(p1)}$ of P, ${rat(p2)}$ of Q and ${rat(t)}$ of the new alloy. With $x$ kilograms of P, ${rat(p1)}x + {rat(p2)} \\cdot {q} = {rat(t)}(x + {q})$. This gives $x = {n_(x)}$. You can also graph both sides and read the $x$-coordinate of the point where they meet.",
             "Write the mass of copper before and after melting.", [eq(f"(Rational({p1.p},{p1.q})*{x}+Rational({p2.p},{p2.q})*{q})/({x}+{q})", t)])


PARTS = [A, B, C, Dp, Ep, Fp, G, H]
