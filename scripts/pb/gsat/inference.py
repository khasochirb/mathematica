# -*- coding: utf-8 -*-
"""SAT · Inference and Margin of Error (English only).

Skill: scale a random sample up to its population, turn an estimate and a
margin of error into an interval of plausible values, decide what the whole
interval supports, and know what makes the margin smaller.
What goes wrong: the estimate treated as the exact population value, a claim
accepted because the estimate alone is on the right side, percentage points
mixed up with percent of the estimate, the margin thought to halve when the
sample doubles, a large population thought to need a wider margin.
Can do it: works back from a claim or an interval to the sample, and finds the
sample size or the count at which a claim starts to be supported.

Study design (who was asked, cause and effect) belongs to claims.py.
Plausible intervals include both ends, so "more than 50%" needs a lower end
above 50.
"""
from bank_kit import WHY, E, Part, Q, big, dec, plane, table

ENGLISH = True
UNIT, PREFIX = "inference-and-margin-of-error", "sat-in"
TITLE = "Inference and Margin of Error"
BLURB = "From a random sample to the whole population: estimates, plausible intervals, the claims an interval supports, and what makes the margin of error smaller."
MASTERY = {
    "skill": "Use a random sample to estimate a value for the whole population, give the interval of plausible values, and decide which claims it supports.",
    "mistakes": [
        "Treating the sample estimate as the exact value for the population.",
        "Accepting a claim because the estimate is on the right side, when part of the interval is not.",
        "Taking a margin in percentage points as a percent of the estimate.",
        "Expecting twice the sample to halve the margin of error.",
        "Thinking that a larger population needs a larger margin of error.",
    ],
    "canDo": "Work back from an interval or a claim to the sample behind it, and find the sample size that a claim needs.",
}
WHY.update({
    "percent-not-count": "This is a percent. The question asks for a number.",
    "the-rest": "This is the part of the population that is left over.",
    "added-not-scaled": "Sizes are compared by multiplying, not by adding or subtracting.",
    "upside-down": "The ratio is upside down.",
    "misread": "This number answers a different question. Read the last sentence again.",
    "one-step-short": "The working stops too early. Read the question again.",
    "estimate-only": "This uses the estimate alone. The margin of error has been left out.",
    "wrong-end": "This uses the other end of the interval.",
    "half-margin": "The full margin goes on each side of the estimate, not half of it.",
    "double-margin": "The margin was used twice on one side.",
    "one-sided": "The margin goes on both sides of the estimate.",
    "width-not-margin": "This is the whole width of the interval. The margin is half of it.",
    "points-not-percent": "The margin is in percentage points. Do not take a percent of the estimate.",
    "edge-value": "Check the value at the end of the interval.",
    "no-root": "The margin changes with the square root of the sample size, not with the sample size itself.",
    "linear-n": "To divide the margin by $k$, the sample must be multiplied by $k^2$, not by $k$.",
    "population-size": "The size of the population does not set the margin. The size of the sample does.",
    "arith": "There is a slip in the calculation.",
    "wrong-group": "This is the other group.",
    "wrong-idea": "This does not follow from the sample.",
    "missed-one": "Check every item again. This count or list is not complete, or it has one too many.",
})
RULE = "Plausible values run from estimate $-$ margin to estimate $+$ margin, both ends included."


# --- helpers ---------------------------------------------------------------
def n_(v):
    v = Q(v)
    return big(v) if v.q == 1 else dec(v)


def m(v):
    return f"${n_(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def ws(*pairs, f=m):
    return [(f(p[0]), *p[1:]) for p in pairs]


def eq(a, v):
    return f"Eq({a}, {S_(v)})"


def S_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def whole(*vs):
    for v in vs:
        assert Q(v).q == 1 and v > 0, ("not a whole number", v)


def bars(labels, vals, step, unit):
    return {"mode": "barChart", "barChart": {"categories": [{"label": l, "value": v} for l, v in zip(labels, vals)], "step": step, "unit": unit}}


def spans(rows, x, step, xl):
    """Intervals drawn one above another, the first row on top. rows = [(label, low, high)]."""
    k = len(rows)
    paths, pts = [], []
    for i, (lab, lo, hi) in enumerate(rows):
        assert x[0] < lo < hi < x[1] and (lo - x[0]) % step == 0 == (hi - x[0]) % step, "interval ends must be on grid lines"
        y = k - i
        paths += [[(lo, y), (hi, y)], [(lo, y - .2), (lo, y + .2)], [(hi, y - .2), (hi, y + .2)]]
        if lab:
            pts.append((Q(lo + hi, 2), y, lab))
    pts = [(float(a), b, c) for a, b, c in pts]
    return plane(x=x, y=(0.3, k + 0.9), paths=paths, points=pts, data=True, xStep=step, yStep=100, xLabel=xl)


def dots(count, x, xl, yl):
    pts = [(v, i) for v, c in count.items() for i in range(1, c + 1)]
    return plane(x=x, y=(0, max(count.values()) + 1), points=pts, data=True, xStep=1, yStep=1, xLabel=xl, yLabel=yl)


def between(a, b, x):
    return f"${n_(a)} \\le {x} \\le {n_(b)}$"


# --- A ---------------------------------------------------------------------
A = Part("A", 1, "From a sample to the population",
         "A random sample is a small picture of its population. Use the same share for both.",
         "Estimate a number for the whole population from a random sample.",
         "Find the share in the sample, then take the same share of the population.")


@A.kind("direct", 1, [
    (80, 12, 1400, "An orchard has $1400$ trees. A random sample of $80$ trees is checked, and $12$ of them have a leaf disease.", "trees in the orchard have the disease"),
    (120, 18, 2600, "A store has $2600$ light bulbs. A random sample of $120$ bulbs is tested, and $18$ of them do not work.", "bulbs in the store do not work"),
    (75, 9, 1250, "A library has $1250$ old maps. A random sample of $75$ maps is looked at, and $9$ of them need repair.", "maps in the library need repair")])
def _(n, k, N, st, what):
    a = Q(k * N, n)
    whole(a)
    return E(f"{st} Estimate how many {what}.", m(a),
             ws((N - a, "the-rest"), (N - n + k, "added-not-scaled"), (Q(100 * k, n), "percent-not-count"), (k, "misread", "This is the number in the sample. The question is about all of them.")),
             f"The share in the sample is $\\frac{{{k}}}{{{n}}} = {n_(Q(k, n))}$. For the whole group: ${n_(Q(k, n))} \\cdot {N} = {n_(a)}$.",
             "What share of the sample is it?", [eq(f"Rational({k},{n})*{N}", a)])


@A.kind("reverse", 1, [(120, 1800, 450, "Nora"), (150, 2400, 640, "Daniel"), (90, 1350, 525, "Priya")])
def _(n, N, e, who):
    a = Q(e * n, N)
    whole(a)
    return E(f"{who} asks a random sample of ${n}$ of the ${N}$ students at a school whether they walk to school. From the answers, she estimates that ${e}$ students at the school walk. How many students in the sample said that they walk?".replace("she", "he" if who == "Daniel" else "she"),
             m(a), ws((n - a, "the-rest", "This is the number in the sample who do not walk."), (Q(N, n), "one-step-short", "This is how many students of the school each person in the sample stands for."), (n + e - N if n + e > N else e - n, "added-not-scaled"), (2 * a, "arith")),
             f"The share is the same in the sample and in the school: $\\frac{{x}}{{{n}}} = \\frac{{{e}}}{{{N}}}$, so $x = \\frac{{{e} \\cdot {n}}}{{{N}}} = {a}$.",
             "Write two equal fractions, one for the sample and one for the school.", [eq(f"Rational({a},{n})*{N}", e)])


@A.kind("figure", 2, [((20, 14, 10, 6), 700, 0, 1), ((8, 16, 12, 4), 900, 1, 2), ((18, 24, 6, 12), 1500, 0, 3)])
def _(cs, N, i, j):
    lab = ("Bus", "Walk", "Bike", "Car")
    n = sum(cs)
    a = Q((cs[i] - cs[j]) * N, n)
    whole(a)
    verb = ("come by bus", "walk", "come by bike", "come by car")
    return E(f"The bar chart shows how a random sample of students at a school come to school. The school has ${N}$ students. About how many more students at the school {verb[i]} than {verb[j]}?",
             m(a), ws((cs[i] - cs[j], "misread", "This is the difference in the sample only."), (Q(cs[i] * N, n), "one-step-short", "This is the estimate for one bar only."), (Q((cs[i] + cs[j]) * N, n), "misread", "The two groups were added, not subtracted."), (Q(100 * (cs[i] - cs[j]), n), "percent-not-count")),
             f"The sample has ${' + '.join(map(str, cs))} = {n}$ students. The difference is ${cs[i]} - {cs[j]} = {cs[i] - cs[j]}$ of them. For the school: $\\frac{{{cs[i] - cs[j]}}}{{{n}}} \\cdot {N} = {n_(a)}$.",
             "Add all four bars to find the size of the sample.", [eq(f"Rational({cs[i]},{'+'.join(map(str, cs))})*{N} - Rational({cs[j]},{n})*{N}", a)],
             fig=bars(lab, cs, 2, "students"))


@A.kind("modelling", 2, [(60, 80, 12), (90, 120, 15), (150, 200, 24)])
def _(T, n, k):
    a = Q(T * n, k)
    whole(a)
    return E(f"Rangers catch ${T}$ fish in a lake, mark them and put them back. A week later they take a random sample of ${n}$ fish from the lake, and ${k}$ of them have a mark. Estimate the number of fish in the lake.",
             m(a), ws((T + n - k, "added-not-scaled"), *([(Q(T * k, n), "upside-down")] if T * k % n == 0 else []), (a - T, "the-rest", "This is the number of fish without a mark."), (a + n, "arith")),
             f"About $\\frac{{{k}}}{{{n}}}$ of all fish are marked, and there are ${T}$ marked fish. So $\\frac{{{k}}}{{{n}}} \\cdot N = {T}$ and $N = {T} \\cdot \\frac{{{n}}}{{{k}}} = {a}$.",
             "What share of the fish in the lake has a mark?", [eq(f"Rational({k},{n})*{a}", T)])


@A.kind("multi-step", 3, [(300, 50, 20, 200, 50, 30), (400, 40, 10, 100, 40, 30), (600, 50, 15, 200, 50, 35)])
def _(N1, n1, k1, N2, n2, k2):
    e1, e2 = Q(k1 * N1, n1), Q(k2 * N2, n2)
    a = e1 + e2
    pooled = Q((k1 + k2) * (N1 + N2), n1 + n2)
    whole(e1, e2, a, pooled)
    tb = table(["Department", "Workers", "Asked", "Said yes"], [["Factory", m(N1), m(n1), m(k1)], ["Office", m(N2), m(n2), m(k2)]])
    return E(f"A company asks a random sample from each of its two departments whether they want to start work earlier.{tb}Estimate how many of all ${N1 + N2}$ workers would say yes.",
             m(a), ws((pooled, "wrong-idea", "The two samples were joined, but each one stands for a department of a different size."), (e1, "one-step-short", "This is the estimate for the factory only."), (e2, "one-step-short", "This is the estimate for the office only."), (k1 + k2, "misread", "This counts only the people who were asked.")),
             f"Factory: $\\frac{{{k1}}}{{{n1}}} \\cdot {N1} = {e1}$. Office: $\\frac{{{k2}}}{{{n2}}} \\cdot {N2} = {e2}$. Together: ${e1} + {e2} = {a}$.",
             "Make a separate estimate for each department first.", [eq(f"Rational({k1},{n1})*{N1}+Rational({k2},{n2})*{N2}", a)])


# --- B ---------------------------------------------------------------------
B = Part("B", 1, "Estimate and margin of error",
         RULE, "Build an interval from an estimate and a margin, and read them back from an interval.",
         "The estimate is the middle of the interval and the margin is half of its width.")


@B.kind("direct", 1, [(Q(42, 10), Q(3, 10), "parcels at a post office has a mean mass of", "kg", "mean mass, in kg, of all the parcels"),
                      (Q(265, 10), Q(15, 10), "bus trips in a city has a mean time of", "minutes", "mean time, in minutes, of all bus trips in the city"),
                      (138, 6, "young pine trees in a forest has a mean height of", "cm", "mean height, in cm, of all young pine trees in the forest")])
def _(e, d, who, u, what):
    return E(f"A random sample of {who} ${n_(e)}$ {u}, with a margin of error of ${n_(d)}$ {u}. Let $m$ be the {what}. Write an inequality for all plausible values of $m$, ends included.",
             between(e - d, e + d, "m"), [(between(e, e + d, "m"), "one-sided"), (between(e - d / Q(2), e + d / Q(2), "m"), "half-margin"), (between(e - 2 * d, e + 2 * d, "m"), "double-margin")],
             f"Subtract and add the margin: ${n_(e)} - {n_(d)} = {n_(e - d)}$ and ${n_(e)} + {n_(d)} = {n_(e + d)}$. So {between(e - d, e + d, 'm')}.",
             "The estimate is in the middle. How far can the true mean be on each side?", [eq(f"{S_(e)}-{S_(d)}", e - d), eq(f"{S_(e)}+{S_(d)}", e + d)])


@B.kind("figure", 1, [(34, 44, (20, 60), 2, "cycle to work"), (52, 60, (40, 70), 2, "have a pet"), (15, 45, (0, 60), 5, "grow vegetables")])
def _(lo, hi, x, step, what):
    d = Q(hi - lo, 2)
    whole(d)
    return E(f"The segment shows all plausible values for the percent of adults in a town who {what}, found from a random sample. What is the margin of error, in percentage points?",
             m(d), ws((hi - lo, "width-not-margin"), (Q(hi + lo, 2), "misread", "This is the estimate, the middle of the interval."), (d + step, "arith"), (hi, "wrong-end", "This is the upper end of the interval.")),
             f"The interval runs from ${lo}$ to ${hi}$. Its width is ${hi - lo}$, and the margin is half of the width: ${hi - lo} \\div 2 = {d}$.",
             "Where is the estimate? How far is it from an end?", [eq(f"({hi}-{lo})/Rational(2)", d), eq(f"{Q(hi + lo, 2)}+{d}", hi)],
             fig=spans([("", lo, hi)], x, step, "Percent of adults"))


@B.kind("compare", 2, [(37, 4, "own a bicycle", "do not own a bicycle"), (28, 3, "read a newspaper", "do not read a newspaper"), (64, 5, "eat breakfast every day", "do not eat breakfast every day")])
def _(e, d, yes, no):
    a = 100 - (e - d)
    return E(f"In a random sample of adults in a city, ${e}\\%$ {yes}. The margin of error is ${d}$ percentage points. What is the greatest plausible percent of adults in the city who {no}?",
             pc(a), ws((100 - e - d, "wrong-end", "When one share is as large as possible, the other is as small as possible."), (100 - e, "estimate-only"), (e + d, "misread", f"This is for those who {yes}."), (e - d, "one-step-short", f"This is for those who {yes}."), f=pc),
             f"The plausible share who {yes} is at least ${e} - {d} = {e - d}\\%$. Then at most $100 - {e - d} = {a}\\%$ {no}.",
             "The two shares add up to $100\\%$. When is the second one largest?", [eq(f"100-({e}-{d})", a), eq(f"(100-{e})+{d}", a)])


@B.kind("find-the-mistake", 2, [(40, 5, "Kenji"), (60, 10, "Lucia"), (20, 5, "Omar")])
def _(e, d, who):
    w = Q(e * d, 100)
    return E(f"A random sample gives an estimate of ${e}\\%$ with a margin of error of ${d}$ percentage points. {who} says: “${d}\\%$ of ${e}$ is ${n_(w)}$, so the least plausible value is ${n_(e - w)}\\%$.” What is the correct least plausible value?",
             pc(e - d), ws((e - w, "points-not-percent"), (e + d, "wrong-end"), (e + w, "points-not-percent"), (e - Q(d, 2), "half-margin"), f=pc),
             f"Percentage points are subtracted directly from the percent: ${e} - {d} = {e - d}$. {who} took a percent of the estimate.",
             "What is the difference between percent and percentage points?", [eq(f"{e}-{d}", e - d)])


@B.kind("open", 2, [(39, 45), (52, 66), (17, 25)])
def _(a, b):
    c, r = Q(a + b, 200), Q(b - a, 200)
    f = lambda c_, r_, s="\\le": f"$|p - {n_(c_)}| {s} {n_(r_)}$"
    return E(f"A random sample shows that the plausible values for the share $p$ of voters who support a plan are ${n_(Q(a, 100))} \\le p \\le {n_(Q(b, 100))}$. Write this as one inequality of the form $|p - a| \\le b$.",
             f(c, r), [(f(c, 2 * r), "width-not-margin"), (f(Q(a, 100), 2 * r), "one-sided", "The number inside must be the middle of the interval, not its lower end."), (f(c, r, "\\ge"), "wrong-idea", "This describes the values outside the interval."), (f(r, c), "upside-down", "The estimate and the margin changed places.")],
             f"The estimate is the middle: $\\frac{{{n_(Q(a, 100))} + {n_(Q(b, 100))}}}{{2}} = {n_(c)}$. The margin is the distance to an end: ${n_(Q(b, 100))} - {n_(c)} = {n_(r)}$. The distance from $p$ to ${n_(c)}$ is at most ${n_(r)}$.",
             "$|p - a|$ is the distance from $p$ to $a$. What point is in the middle of the interval?",
             [eq(f"{S_(c)}-{S_(r)}", Q(a, 100)), eq(f"{S_(c)}+{S_(r)}", Q(b, 100))])


@B.kind("multi-step", 3, [(500, 180, 3, 8000, "in a town", "in the town", "use the new bus line"), (400, 100, 4, 6000, "on an island", "on the island", "work at night"), (250, 160, 5, 3000, "in a village", "in the village", "have a garden")])
def _(n, k, d, N, where, there, what):
    e = Q(100 * k, n)
    a = (e + d) * N / 100
    whole(e, a, e * N / 100, (e - d) * N / 100)
    return E(f"There are ${big(N)}$ adults {where}. In a random sample of ${n}$ of them, ${k}$ {what}. The margin of error is ${d}$ percentage points. What is the greatest plausible number of adults {there} who {what}?",
             m(a), ws((e * N / 100, "estimate-only"), ((e - d) * N / 100, "wrong-end"), (Q((k + d) * N, n), "wrong-idea", "The margin is in percentage points, so it is added to the percent, not to the number of people."), (e + d, "percent-not-count")),
             f"The estimate is $\\frac{{{k}}}{{{n}}} = {n_(e)}\\%$. The greatest plausible percent is ${n_(e)} + {d} = {n_(e + d)}\\%$, and ${n_(e + d)}\\%$ of ${big(N)}$ is ${n_(a)}$.",
             "Find the percent in the sample first. Add the margin before you go back to people.", [eq(f"(Rational({k},{n})+Rational({d},100))*{N}", a)])


# --- C ---------------------------------------------------------------------
C = Part("C", 2, "What the interval supports",
         "A claim is supported only when every plausible value agrees with it. " + RULE,
         "Decide which claims about the population a sample supports.",
         "Find both ends of the interval, then check whether all of it is on the side of the claim.")


@C.kind("compare", 2, [(((54, 3), (52, 4), (58, 5), (55, 5), (61, 9)), 50, 1), (((47, 2), (45, 6), (41, 8), (44, 6), (49, 3)), 50, -1), (((66, 4), (63, 4), (70, 9), (65, 5), (72, 12)), 60, 1)])
def _(rows, thr, s):
    ok = [(e - d > thr) if s > 0 else (e + d < thr) for e, d in rows]
    a = sum(ok)
    est = sum((e > thr) if s > 0 else (e < thr) for e, d in rows)
    edge = sum((e - d >= thr) if s > 0 else (e + d <= thr) for e, d in rows)
    assert a < edge < est
    tb = table(["Town", "Estimate", "Margin (points)"], [[t, pc(e), m(d)] for t, (e, d) in zip("PQRST", rows)])
    word = "more than" if s > 0 else "fewer than"
    ends = ", ".join(f"{t}: ${e - s * d}$" for t, (e, d) in zip("PQRST", rows))
    say = {50: "half of the adults" if s > 0 else "half of the adults", 60: "$60\\%$ of the adults"}[thr]
    return E(f"Random samples in five towns estimate the percent of adults who support a new park.{tb}In how many of the towns does the sample support the claim that {word} {say} support the park?",
             m(a), ws((est, "estimate-only", "This counts every town whose estimate is on the right side. The whole interval must be there."), (edge, "edge-value", f"An interval that ends exactly at ${thr}\\%$ still contains ${thr}\\%$, so it does not support the claim."), (5 - a, "the-rest", "This counts the towns where the claim is not supported."), (a - 1 if a > 1 else 0, "missed-one")),
             f"The {'lower' if s > 0 else 'upper'} ends of the intervals, in percent, are {ends}. The claim needs {'a lower end above' if s > 0 else 'an upper end below'} ${thr}$, and that is true for ${a}$ of the towns.",
             f"Find the {'lower' if s > 0 else 'upper'} end of each interval.",
             [eq("+".join(f"Piecewise((1, {e}{'-' if s > 0 else '+'}{d} {'>' if s > 0 else '<'} {thr}), (0, True))" for e, d in rows), a)])


@C.kind("figure", 2, [(((22, 30), (32, 38), (26, 34), (20, 28)), 30, (16, 42)), (((44, 52), (50, 56), (46, 60), (40, 48)), 52, (36, 64)), (((10, 16), (14, 24), (4, 12), (12, 18)), 14, (0, 28))])
def _(iv, v, x):
    L = "ABCD"
    ok = [L[i] for i, (a, b) in enumerate(iv) if a <= v <= b]
    strict = [L[i] for i, (a, b) in enumerate(iv) if a < v < b]
    out = [l for l in L if l not in ok]
    assert strict and strict != ok and len(ok) > 1 and out
    j = lambda z: ", ".join(z)
    return E(f"The segments show the plausible values for the mean travel time to work, in minutes, in four cities. Each one comes from a random sample. Write the letters of all cities where the mean time could be ${v}$ minutes.",
             j(ok), [(j(strict), "edge-value", "The end of an interval is a plausible value too."), (j(out), "the-rest", f"The value ${v}$ is outside the interval of every city in this answer."), (j(list(L)), "missed-one"), (j([ok[0], out[0]]), "missed-one"), (j([*ok, out[0]]), "missed-one")],
             f"Look above ${v}$ on the axis. The segment covers it, or ends exactly there, in {' and '.join(ok) if len(ok) == 2 else ', '.join(ok[:-1]) + ' and ' + ok[-1]}.",
             f"Draw a vertical line at ${v}$. Which segments does it touch?",
             [f"{'' if L[i] in ok else 'Not('}And({a} <= {v}, {v} <= {b}){'' if L[i] in ok else ')'}" for i, (a, b) in enumerate(iv)],
             fig=spans([(L[i], a, b) for i, (a, b) in enumerate(iv)], x, 2, "Minutes"))


@C.kind("reverse", 2, [(56, 50, "more than half of the members"), (43, 50, "fewer than half of the members"), (71, 60, "more than $60\\%$ of the members")])
def _(e, thr, say):
    g = abs(e - thr)
    a = g - 1
    up = e > thr
    return E(f"In a random sample of the members of a sports club, ${e}\\%$ want longer opening hours. The margin of error is a whole number of percentage points. What is its greatest value for which the sample supports the claim that {say} want longer hours?",
             m(a), ws((g, "edge-value", f"With this margin the interval still contains ${thr}\\%$."), (g + 1, "edge-value", f"With this margin the interval passes ${thr}\\%$."), (2 * g, "width-not-margin", "The margin goes on each side of the estimate."), (abs(100 - e - thr) + 2 * g + 1, "arith")),
             (f"The interval must stay above ${thr}\\%$: ${e} - M > {thr}$, so $M < {g}$." if up else f"The interval must stay below ${thr}\\%$: ${e} + M < {thr}$, so $M < {g}$.") + f" The greatest whole number is ${a}$.",
             f"What happens if the end of the interval is exactly ${thr}\\%$?",
             [f"{e}-{a} > {thr}", f"Not({e}-{g} > {thr})"] if up else [f"{e}+{a} < {thr}", f"Not({e}+{g} < {thr})"])


@C.kind("open", 2, [(4, 50), (3, 25), (6, 80)])
def _(d, v):
    return E(f"A random sample will be taken, and the margin of error will be ${d}$ percentage points. The estimate will be $p\\%$. For what values of $p$ will ${v}\\%$ be a plausible value for the population? Write an inequality, ends included.",
             between(v - d, v + d, "p"), [(f"$p \\ge {v - d}$", "one-sided", "The estimate can also be too far above."), (f"$p \\le {v + d}$", "one-sided", "The estimate can also be too far below."), (between(v, v + d, "p"), "one-sided"), (between(v - 2 * d, v + 2 * d, "p"), "double-margin")],
             f"The value ${v}$ must be between $p - {d}$ and $p + {d}$. From $p - {d} \\le {v}$ we get $p \\le {v + d}$, and from ${v} \\le p + {d}$ we get $p \\ge {v - d}$.",
             f"How far from ${v}$ can the estimate be?", [eq(f"{v}-{d}", v - d), eq(f"({v + d})-{d}", v), eq(f"({v - d})+{d}", v)])


@C.kind("multi-step", 2, [(48, 3, 55, 5), (36, 4, 41, 3), (62, 6, 57, 4)])
def _(e1, d1, e2, d2):
    lo, hi = max(e1 - d1, e2 - d2), min(e1 + d1, e2 + d2)
    assert lo < hi
    LO, HI = min(e1 - d1, e2 - d2), max(e1 + d1, e2 + d2)
    return E(f"Two different random samples from the same city are used to estimate the percent $p$ of homes with a smoke alarm. The first gives ${e1}\\%$ with a margin of ${d1}$ points, and the second gives ${e2}\\%$ with a margin of ${d2}$ points. Write an inequality for the values of $p$ that are plausible in both samples, ends included.",
             between(lo, hi, "p"), [(between(LO, HI, "p"), "wrong-idea", "This includes values that only one of the samples allows."), (between(min(e1, e2), max(e1, e2), "p"), "estimate-only"), (between(e1 - d1, e1 + d1, "p"), "one-step-short", "This is the interval of the first sample only."), (between(e2 - d2, e2 + d2, "p"), "one-step-short", "This is the interval of the second sample only.")],
             f"First sample: {between(e1 - d1, e1 + d1, 'p')}. Second sample: {between(e2 - d2, e2 + d2, 'p')}. Both are true for {between(lo, hi, 'p')}.",
             "Write the two intervals one under the other. Where do they overlap?",
             [f"Eq(Intersection(Interval({e1}-{d1},{e1}+{d1}),Interval({e2}-{d2},{e2}+{d2})), Interval({lo},{hi}))"])


@C.kind("explain", 2, [("$200$ light bulbs", "life", "$900$ hours", "$20$ hours", "bulbs from this factory", "bulbs"),
                       ("$150$ customers of a bank", "waiting time", "$12$ minutes", "$2$ minutes", "customers of this bank", "customers"),
                       ("$90$ apples from an orchard", "mass", "$160$ grams", "$8$ grams", "apples in this orchard", "apples")])
def _(smp, q, e, d, pop, short):
    return E(f"A random sample of {smp} has a mean {q} of {e}, and the margin of error is {d}. The interval of plausible values describes the mean of what group?".replace("light bulbs has", "light bulbs from a factory has"),
             f"all {pop}", [(f"the {short} in the sample", "wrong-idea", "The mean of the sample is already known exactly. It needs no interval."), (f"one of the {pop}", "wrong-idea", "Single values can be far outside the interval. It is about the mean."), (f"most of the {pop}", "wrong-idea", "The interval does not say where most single values are. It is about one mean for everyone in the group.")],
             f"The mean of the sample is known: {e}. What is not known is the mean of all {pop}, and the interval gives its plausible values. It does not say that single values are in the interval.",
             "Whose mean is still unknown after the sample is taken?", None)


@C.kind("reverse", 3, [(Q(714, 10), Q(29, 10), "mean score, out of $100$, of all students on a national test"), (Q(158, 10), Q(12, 10), "mean age, in years, of all players in a youth league"), (Q(2405, 10), Q(65, 10), "mean mass, in grams, of all packets of tea from a factory")])
def _(e, d, what):
    lo = e - d
    a = lo.p // lo.q if lo.q != 1 else lo - 1
    return E(f"A random sample gives an estimate of ${n_(e)}$ for the {what}, with a margin of error of ${n_(d)}$. The sample supports the claim “the mean is greater than $k$”. What is the greatest possible whole number $k$?",
             m(a), ws((a + 1, "edge-value", "Part of the interval is not above this number."), ((e.p // e.q), "estimate-only"), ((e + d).p // (e + d).q, "wrong-end"), (a - 1, "arith", "A greater whole number still works.")),
             f"The least plausible mean is ${n_(e)} - {n_(d)} = {n_(lo)}$. Every plausible value must be greater than $k$, so $k < {n_(lo)}$ and the greatest whole number is ${n_(a)}$.",
             "Every value in the interval must be greater than $k$. Find the smallest one.", [f"{S_(e)}-{S_(d)} > {a}", f"Not({S_(e)}-{S_(d)} > {a}+1)"])


# --- D ---------------------------------------------------------------------
D = Part("D", 2, "What changes the margin",
         "For similar results, the margin of error is proportional to $\\frac{1}{\\sqrt{n}}$, where $n$ is the size of the random sample.",
         "Say how the sample size, the spread and the level of confidence change the margin of error.",
         "To divide the margin by $k$, multiply the sample size by $k^2$.")


@D.kind("compare", 1, [((800, 8000), (1200, 3000000), (500, 20000), (950, 40000)), ((300, 9000), (450, 4500), (150, 60000), (620, 250000)), ((1000, 25000), (640, 6400), (2000, 5000000), (1500, 30000))])
def _(*rows):
    L = "ABCD"
    n = [r[0] for r in rows]
    i = n.index(max(n))
    share = max(range(4), key=lambda k: Q(rows[k][0], rows[k][1]))
    big_, small = n.index(min(n)), min(range(4), key=lambda k: rows[k][1])
    assert i != share and all(10 * r[0] <= r[1] for r in rows)  # a sample near its whole population has a smaller margin
    tb = table(["Survey", "People asked", "Population"], [[L[k], f"${big(rows[k][0])}$", f"${big(rows[k][1])}$"] for k in range(4)])
    why = {share: ("population-size", "This sample is the largest part of its population, but the number of people asked is what counts."), big_: ("wrong-idea", "This sample is the smallest, so its margin is the largest.")}
    return E(f"Four surveys ask the same question. All the samples are random, and the results are close to $40\\%$ in each one.{tb}Write the letter of the survey with the smallest margin of error.",
             L[i], [(L[k], *why.get(k, ("missed-one", "Another survey asked more people."))) for k in range(4) if k != i],
             f"With similar results, the largest random sample has the smallest margin. Survey {L[i]} asked ${big(n[i])}$ people. Every population here is much larger than its sample, so its size hardly matters.",
             "Which column decides the margin?", [f"Eq({max(n)}, Max({','.join(map(str, n))}))", *[f"1/sqrt({n[i]}) < 1/sqrt({n[k]})" for k in range(4) if k != i]])


@D.kind("reverse", 2, [(400, 6, 2), (150, 8, 4), (225, 5, 3)])
def _(n, M, M2):
    a = n * Q(M, M2) ** 2
    whole(a)
    return E(f"A random sample of ${n}$ people gives a margin of error of ${M}$ percentage points. About how many people must be in a random sample to get a margin of ${M2}$ points, if the results are similar?",
             m(a), ws((n * Q(M, M2), "linear-n"), (a - n, "misread", "This is how many more people are needed, not the size of the new sample."), (n * (Q(M, M2) + 1), "arith"), (n * (M - M2 + 1), "arith")),
             f"The margin is divided by $\\frac{{{M}}}{{{M2}}}{'' if Q(M, M2).q != 1 else ' = ' + str(Q(M, M2))}$, so the sample is multiplied by its square: ${n} \\cdot \\left(\\frac{{{M}}}{{{M2}}}\\right)^2 = {n_(a)}$.",
             "By what number is the margin divided? What happens to $n$ under the square root?", [eq(f"{M}*sqrt({n})/sqrt({a})", M2)])


@D.kind("figure", 2, [(100, 400, 1600, (0, 1800), 200, Q(5, 2), 15), (60, 100, 400, (0, 1000), 100, 1, 10), (120, 400, 900, (0, 1000), 100, 1, 13)])
def _(c, n1, n2, x, xs, ys, top):
    from math import isqrt, sqrt
    M1, M2 = Q(c, isqrt(n1)), Q(c, isqrt(n2))
    assert M1 % ys == 0 == M2 % ys and n1 % xs == 0 == n2 % xs
    start = (c / top) ** 2
    path = [(round(start + (x[1] - start) * (i / 60) ** 2, 2), round(c / sqrt(start + (x[1] - start) * (i / 60) ** 2), 4)) for i in range(61)]
    path = [(p, min(q, float(top))) for p, q in path]
    return E(f"The graph shows the margin of error of a survey, in percentage points, for random samples of different sizes. How many more people must be asked to bring the margin from ${n_(M1)}$ down to ${n_(M2)}$?",
             m(n2 - n1), ws((n2, "misread", "This is the size of the larger sample, not the number of extra people."), (n1, "linear-n", "This adds as many people as before. Read the size of each sample from the graph."), (n2 - n1 + xs, "arith"), (n2 - n1 - xs if n2 - n1 > 2 * xs else n2 + n1, "arith")),
             f"The graph passes through $({n1},\\ {n_(M1)})$ and $({n2},\\ {n_(M2)})$. The difference is ${n2} - {n1} = {n2 - n1}$ people.",
             "Find the two margins on the vertical axis and read the sample size for each.", [eq(f"{c}/sqrt({n1})", M1), eq(f"{c}/sqrt({n2})", M2), eq(f"({c}/{S_(M2)})**2-({c}/{S_(M1)})**2", n2 - n1)],
             fig=plane(x=x, y=(0, float(top)), paths=[path], data=True, xStep=xs, yStep=float(ys), xLabel="People in the sample", yLabel="Margin"))


@D.kind("figure", 2, [("North farm", "South farm", (110, 135, 160, 185, 210), (125, 145, 155, 165, 180), (100, 220), 1, "Mass (grams)", "apples", "mass"),
                      ("Red line", "Blue line", (12, 18, 20, 22, 26), (4, 12, 18, 26, 34), (0, 40), 0, "Minutes", "trips", "time"),
                      ("Old machine", "New machine", (40, 48, 58, 68, 78), (52, 58, 62, 66, 72), (30, 90), 1, "Length (mm)", "screws", "length")])
def _(g1, g2, b1, b2, x, i, xl, things, q):
    g, b = (g1, g2), (b1, b2)
    iqr = [t[3] - t[1] for t in b]
    rng = [t[4] - t[0] for t in b]
    assert iqr[i] < iqr[1 - i] and rng[i] < rng[1 - i]
    step = {120: 10, 40: 2, 60: 5}[x[1] - x[0]]
    fig = {"mode": "plane", "plane": {"x": list(x), "y": [0, 1], "xStep": step, "xLabel": xl, "boxes": [{**dict(zip(("min", "q1", "median", "q3", "max"), map(float, t))), "label": n} for n, t in zip(g, b)]}}
    group = {"apples": "farm", "trips": "bus line", "screws": "machine"}[things]
    return E(f"The box plots show two random samples of $80$ {things} each. They are used to estimate the mean {q} for each {group}. For which {group} is the margin of error smaller?",
             g[i], [(g[1 - i], "wrong-group", "Its values are more spread out, so its margin is larger."), ("the margins are equal", "wrong-idea", "The samples have the same size, but the spread is different."), ("impossible to say", "wrong-idea", "The box plots show how spread out the values are, and that is enough.")],
             f"The samples have the same size, so the spread decides. The interquartile ranges are ${iqr[0]}$ ({g1}) and ${iqr[1]}$ ({g2}). Less spread gives a smaller margin.",
             "The sample sizes are equal. What else is different in the two plots?",
             [f"{b[i][3]}-{b[i][1]} < {b[1 - i][3]}-{b[1 - i][1]}", f"{b[i][4]}-{b[i][0]} < {b[1 - i][4]}-{b[1 - i][0]}"], fig=fig)


@D.kind("recall", 2, [(1000, 3, 50000, 200000), (1200, 2, 30000, 270000), (600, 4, 90000, 360000)])
def _(n, M, N1, N2):
    r = Q(N2, N1)
    t = {4: 2, 9: 3}[int(r)]
    return E(f"A random sample of ${n}$ adults from a town of ${big(N1)}$ people gives a margin of error of ${M}$ percentage points. A random sample of ${n}$ adults from a city of ${big(N2)}$ people gives a similar percent. About what margin of error, in percentage points, does the city sample have?",
             m(M), ws((M * r, "population-size"), (M * t, "population-size"), (M + 1, "arith"), (M + r, "arith")),
             f"The margin depends on the size of the sample, and both samples have ${n}$ people. The population is much larger than the sample in both places, so the margin is about the same: ${M}$ points.",
             "What is the same in the two samples?", [eq(f"{M}*sqrt({n})/sqrt({n})", M)])


@D.kind("multi-step", 3, [(40, 48, 99, Q(53, 10), 0), (61, 69, 90, Q(34, 10), 1), (22, 28, 99, Q(39, 10), 1)])
def _(lo, hi, conf, d, up):
    e = Q(lo + hi, 2)
    d0 = Q(hi - lo, 2)
    a = e + d if up else e - d
    end = "greatest" if up else "least"
    assert (d > d0) == (conf > 95)
    return E(f"At a confidence level of $95\\%$, a sample gives plausible values from ${lo}\\%$ to ${hi}\\%$. At ${conf}\\%$ confidence, the same sample gives a margin of error of ${n_(d)}$ percentage points. What is the {end} plausible value at ${conf}\\%$ confidence?",
             pc(a), ws(((hi if up else lo) + (d if up else -d), "one-sided", "Start from the estimate in the middle, not from an end of the old interval."), (e - d if up else e + d, "wrong-end"), (e, "one-step-short", "This is the estimate. The margin has not been used yet."), (hi if up else lo, "wrong-idea", "The margin is different now, so the ends move."), f=pc),
             f"The estimate does not change: $\\frac{{{lo} + {hi}}}{{2}} = {n_(e)}$. With the new margin: ${n_(e)} {'+' if up else '-'} {n_(d)} = {n_(a)}$.",
             "It is the same sample. What stays the same when the confidence level changes?", [eq(f"Rational({lo}+{hi},2){'+' if up else '-'}{S_(d)}", a)])


# --- E ---------------------------------------------------------------------
E_ = Part("E", 2, "More than one sample",
          "Every random sample gives its own estimate and its own interval. " + RULE,
          "Compare intervals from different samples and groups.",
          "Write down both ends of each interval before you compare.")


@E_.kind("figure", 2, [((((20, 28), (26, 36), (32, 38), (40, 46))), (16, 50)), ((((50, 56), (62, 70), (44, 52), (58, 64))), (40, 74)), ((((8, 14), (12, 20), (18, 24), (10, 16))), (4, 28))])
def _(iv, x):
    L = "ABCD"
    prs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    sep = [(i, j) for i, j in prs if iv[i][1] < iv[j][0] or iv[j][1] < iv[i][0]]
    a = len(sep)
    names = ", ".join(L[i] + " and " + L[j] for i, j in sep)
    return E("The segments show the plausible values for the mean battery life, in hours, of four headphone models. Two models are called clearly different when no value is plausible for both. How many pairs of models are clearly different?",
             m(a), ws((6 - a, "the-rest", "This is the number of pairs that share a plausible value."), (6, "estimate-only", "All four means in the samples are different, but some intervals overlap."), (a + 1, "missed-one"), (a - 1, "missed-one")),
             f"There are $6$ pairs. The segments have no common value for {names}. That is ${a}$ pairs.",
             "Four models make six pairs. Check the pairs one by one.",
             [eq("+".join(f"Piecewise((1, Or({iv[i][1]} < {iv[j][0]}, {iv[j][1]} < {iv[i][0]})), (0, True))" for i, j in prs), a)],
             fig=spans([(L[i], p, q) for i, (p, q) in enumerate(iv)], x, 2, "Hours"))


@E_.kind("figure", 3, [({45: 1, 47: 2, 48: 3, 49: 4, 50: 3, 51: 4, 52: 2, 54: 1}, 50, 3, (43, 57)), ({15: 1, 16: 2, 18: 4, 19: 5, 20: 3, 21: 2, 23: 2, 25: 1}, 19, 3, (13, 27)), ({28: 2, 30: 3, 31: 2, 32: 5, 33: 4, 34: 2, 36: 1, 37: 1}, 32, 4, (26, 39))])
def _(c, mu, d, x):
    n = sum(c.values())
    a = sum(k for v, k in c.items() if abs(v - mu) <= d)
    strict = sum(k for v, k in c.items() if abs(v - mu) < d)
    assert strict < a < n
    miss = [v for v in c if abs(v - mu) > d]
    return E(f"A teacher has a large box of number cards. The mean of all the cards is ${mu}$. Each of ${n}$ students takes a random sample of cards and finds its mean. The dot plot shows these ${n}$ means. Every student uses a margin of error of ${d}$. How many of the students get an interval that contains ${mu}$?",
             m(a), ws((strict, "edge-value"), (n - a, "the-rest", f"These are the students whose interval misses ${mu}$."), (n, "wrong-idea", f"Some of the means are more than ${d}$ away from ${mu}$."), (c.get(mu, 0), "misread", f"These students got a mean of exactly ${mu}$.")),
             f"An interval contains ${mu}$ when the student's mean is from ${mu - d}$ to ${mu + d}$. Outside that range there {'is' if n - a == 1 else 'are'} ${n - a}$ dot{'' if n - a == 1 else 's'}, at {m(miss[0]) if len(miss) == 1 else ', '.join(m(v) for v in miss[:-1]) + ' and ' + m(miss[-1])}. So ${n} - {n - a} = {a}$.",
             f"How far from ${mu}$ can a mean be if its interval still reaches ${mu}$?",
             [eq("+".join(f"{k}*Piecewise((1, Abs({v}-{mu}) <= {d}), (0, True))" for v, k in c.items()), a)], fig=dots(c, x, "Mean of the sample", "Students"))


@E_.kind("reverse", 2, [(95, 240), (90, 350), (99, 600)])
def _(p, n):
    a = Q((100 - p) * n, 100)
    whole(a)
    return E(f"A method makes intervals that contain the true value in ${p}\\%$ of all random samples. It is used on ${n}$ different random samples from one city. About how many of the ${n}$ intervals do not contain the true value?",
             m(a), ws((n - a, "the-rest", "This is the number of intervals that do contain it."), (100 - p, "percent-not-count"), (0, "wrong-idea", "The method does not work every time."), (2 * a, "arith")),
             f"The method misses in $100 - {p} = {100 - p}\\%$ of samples. ${100 - p}\\%$ of ${n}$ is ${a}$.",
             "In what percent of samples does the method fail?", [eq(f"{n}-Rational({p},100)*{n}", a)])


@E_.kind("compare", 2, [(5000, 71, 1, 400, 58, 5, "want a new stadium"), (3200, 34, 2, 250, 47, 6, "are happy with the buses"), (8000, 82, 1, 600, 66, 4, "want shorter shop hours")])
def _(n1, e1, d1, n2, e2, d2, what):
    return E(f"A radio station asks its listeners to call: ${n1}$ people call, and ${e1}\\%$ {what} (margin ${d1}$ point{'s' if d1 > 1 else ''}). A random sample of ${n2}$ adults in the city gives ${e2}\\%$ (margin ${d2}$ points). Use the result that can be trusted for the whole city. What is the least plausible percent of adults who {what}?",
             pc(e2 - d2), ws((e1 - d1, "wrong-idea", "The people who called chose themselves. A small margin does not repair that."), (e2 + d2, "wrong-end"), (e2, "estimate-only"), (Q(e1 + e2, 2), "wrong-idea", "A result that cannot be trusted should not be mixed in."), f=pc),
             f"The callers chose themselves, so they do not stand for the city, however many they are. The random sample does: ${e2} - {d2} = {e2 - d2}\\%$.",
             "Which people were picked at random?", [eq(f"{e2}-{d2}", e2 - d2)])


# --- F ---------------------------------------------------------------------
G = Part("F", 3, "Working back to the sample",
         "Here the interval or the claim is given. Find the numbers behind it. " + RULE,
         "Find an unknown estimate, margin or count from what is known about the interval.",
         "Write the two ends with letters, then use what is given.")


@G.kind("reverse", 3, [(5000, 1200, 1800, 250, "want to learn to swim"), (8000, 3600, 4400, 180, "use the public library"), (6000, 900, 1500, 350, "are left-handed or use both hands")])
def _(N, lo, hi, n, what):
    e = Q(lo + hi, 2 * N)
    a = e * n
    whole(a)
    return E(f"A random sample of ${n}$ people is taken in a town of ${big(N)}$. The report says: “It is plausible that between ${lo}$ and ${hi}$ people in the town {what}.” How many people in the sample {what}?",
             m(a), ws(*([(Q(lo * n, N), "wrong-end", "This comes from the lower end of the interval."), (Q(hi * n, N), "wrong-end", "This comes from the upper end of the interval.")] if lo * n % N == 0 else []), (e * 100, "percent-not-count"), (n - a, "the-rest", "This is the number of people in the sample who do not belong to this group."), ((hi - lo) * n // N, "width-not-margin", "This uses the width of the interval, not its middle.")),
             f"The estimate is the middle of the interval: $\\frac{{{lo} + {hi}}}{{2}} = {n_(e * N)}$ people. That is $\\frac{{{n_(e * N)}}}{{{N}}} = {n_(e)}$ of the town, and ${n_(e)} \\cdot {n} = {a}$.",
             "The estimate from the sample is in the middle of the interval.", [eq(f"Rational({a},{n})*{N}", Q(lo + hi, 2))])


@G.kind("multi-step", 3, [(2, 40, 43), (3, 51, 57), (2, Q(265, 10), 29)])
def _(r, l1, l2):
    d2 = Q(l2 - l1) / (r - 1)
    d1, e = r * d2, l2 + d2
    a = e + d1
    word = {2: "twice", 3: "three times"}[r]
    return E(f"Two random samples give the same estimate for a population mean. The margin of error of the first is {word} the margin of the second. The least plausible value is ${n_(l1)}$ for the first sample and ${n_(l2)}$ for the second. What is the greatest plausible value for the first sample?",
             m(a), ws((e + d2, "wrong-group", "This is the greatest value for the second sample."), (e, "one-step-short", "This is the estimate. Add the margin of the first sample."), (a + d2, "arith"), (l2 + d1, "one-sided", "The margin must be added to the estimate, not to the lower end.")),
             f"Let the second margin be $M$. The estimate is ${n_(l1)} + {r}M = {n_(l2)} + M$, so $M = {n_(d2)}$ and the estimate is ${n_(e)}$. For the first sample: ${n_(e)} + {n_(d1)} = {n_(a)}$.",
             "Write the estimate in two ways, once from each sample.", [eq(f"{S_(l1)}+{r}*{S_(d2)}", l2 + d2), eq(f"{S_(l1)}+2*{r}*{S_(d2)}", a)])


@G.kind("modelling", 3, [(400, 10, 3, 27), (500, 20, 4, 79), (250, 12, 2, 24)])
def _(n, thr, d, a):
    b = Q((thr - d) * n, 100)
    whole(b)
    assert a == b - 1
    return E(f"A factory checks a random sample of ${n}$ phone cases. The margin of error is ${d}$ percentage points. The factory wants the sample to support the claim that fewer than ${thr}\\%$ of all its cases have a fault. What is the greatest number of cases with a fault that the sample can have?",
             m(a), ws((b, "edge-value", f"With this number ${thr}\\%$ is still plausible."), (Q(thr * n, 100) - 1, "estimate-only"), (Q((thr + d) * n, 100) - 1, "wrong-end", "The margin must be subtracted here. The upper end has to stay below the limit."), (thr - d, "percent-not-count")),
             f"Let $p\\%$ of the sample have a fault. The upper end must be below ${thr}$: $p + {d} < {thr}$, so $p < {thr - d}$. ${thr - d}\\%$ of ${n}$ is ${b}$, so there can be at most ${a}$.",
             f"The upper end of the interval must be less than ${thr}\\%$.", [f"Rational(100*{a},{n})+{d} < {thr}", f"Not(Rational(100*({a}+1),{n})+{d} < {thr})"])


@G.kind("multi-step", 3, [(120, Q(25, 2), Q(5, 2)), (90, 15, 3), (210, Q(35, 2), Q(5, 2))])
def _(T, e, d):
    hi, lo = Q(e) + d, Q(e) - d
    a, b = T * 100 / hi, T * 100 / lo
    whole(a, b)
    est = Q(T * 100) / e
    return E(f"A park has ${T}$ deer with a tag on the ear. In a random sample of deer from the park, ${n_(e)}\\%$ have a tag, with a margin of error of ${n_(d)}$ percentage points. What is the least plausible number of deer in the park?",
             m(a), ws((b, "wrong-end", "The smallest share of tagged deer means the largest number of deer."), (a - T, "the-rest", "This is the number of deer without a tag."), (est, "estimate-only"), (a + T, "arith")),
             f"Between ${n_(lo)}\\%$ and ${n_(hi)}\\%$ of the deer have a tag. The number of deer is least when the tagged share is greatest: $0.{int(hi):02d}N = {T}$, so $N = {n_(a)}$.",
             "The number of tagged deer is fixed. Which share gives the smallest total?", [eq(f"({S_(e)}+{S_(d)})/100*{a}", T), f"{a} < {b}"])


# --- Challenge -------------------------------------------------------------
Z = Part("Challenge", 3, "Challenge",
         "These problems join two or more ideas. " + RULE,
         "Combine intervals, claims and the size of the sample.",
         "Turn the claim into an inequality for the end of the interval.")


@Z.kind("multi-step", 4, [(54,), (55,), (52,)])
def _(e):
    g = e - 50
    b = Q(100, g) ** 2
    whole(b)
    return E(f"For a random sample of $n$ people, use $\\frac{{100}}{{\\sqrt{{n}}}}$ percentage points as the margin of error. In a poll, ${e}\\%$ say yes. What is the least $n$ for which the poll supports the claim that more than half of the population would say yes?",
             m(b + 1), ws((b, "edge-value", "With this $n$ the interval still contains $50\\%$."), (Q(100, g), "no-root", "This is $\\sqrt{n}$. Square it."), (Q(100, g) + 1, "no-root", "This is $\\sqrt{n}$ with one added. Square before you add."), (4 * b + 1, "width-not-margin", "Only one margin fits between the estimate and $50\\%$.")),
             f"The lower end must be above $50$: ${e} - \\frac{{100}}{{\\sqrt{{n}}}} > 50$. Then $\\frac{{100}}{{\\sqrt{{n}}}} < {g}$, so $\\sqrt{{n}} > {Q(100, g)}$ and $n > {n_(b)}$. The least $n$ is ${n_(b + 1)}$.",
             "How large can the margin be if the interval stays above $50\\%$?", [f"{e}-100/sqrt({b + 1}) > 50", f"Not({e}-100/sqrt({b}) > 50)"])


@Z.kind("multi-step", 4, [(20,), (60,), (75,)])
def _(p):
    r = Q(100, 100 - p)
    a = (r ** 2 - 1) * 100
    return E(f"A company repeats a survey with a larger random sample and gets similar results. The margin of error is ${p}\\%$ smaller than before. By what percent did the size of the sample increase?",
             pc(a), ws((r ** 2 * 100, "misread", "This is the new size as a percent of the old size, not the increase."), ((r - 1) * 100, "no-root"), (p, "wrong-idea", "The margin and the sample size do not change by the same percent."), (2 * p, "wrong-idea", "The change is found by squaring, not by doubling."), f=pc),
             f"The new margin is ${n_(1 - Q(p, 100))}$ of the old one, so the sample size is multiplied by $\\frac{{1}}{{{n_(1 - Q(p, 100))}^2}} = {n_(r ** 2)}$. That is an increase of ${n_(a)}\\%$.",
             "Let the old margin be $1$. What is the new one? The margin is proportional to $\\frac{1}{\\sqrt{n}}$.", [eq(f"1/sqrt(1+{S_(a)}/100)", 1 - Q(p, 100))])


@Z.kind("multi-step", 5, [(400, 5), (200, 4), (600, 3)])
def _(n, d):
    lo, hi = Q((50 - d) * n, 100), Q((50 + d) * n, 100)
    whole(lo, hi)
    a = hi - lo + 1
    return E(f"In a random sample of ${n}$ voters, $x$ say yes to a plan. The margin of error is ${d}$ percentage points. For how many whole numbers $x$ does the sample support neither “more than half of all voters say yes” nor “fewer than half say yes”?",
             m(a), ws((a - 1, "edge-value", "Both ends count too. Subtracting the ends gives one too few."), (a - 2, "edge-value", "At both ends $50\\%$ is still plausible, so they count."), (2 * d + 1, "percent-not-count", "This counts percents. Go back to numbers of voters."), (Q(d * n, 100) + 1, "one-sided")),
             f"Neither claim is supported when $50\\%$ is plausible: the estimate is from ${50 - d}\\%$ to ${50 + d}\\%$. So ${lo} \\le x \\le {hi}$, and that is ${hi} - {lo} + 1 = {a}$ whole numbers.",
             "Neither claim is supported when $50\\%$ is inside the interval, or at its end.",
             [f"Not(Rational(100*{lo},{n})+{d} < 50)", f"Rational(100*({lo}-1),{n})+{d} < 50", f"Not(Rational(100*{hi},{n})-{d} > 50)", f"Rational(100*({hi}+1),{n})-{d} > 50", eq(f"{hi}-{lo}+1", a)])


@Z.kind("modelling", 4, [(1000, 1, 2, "half"), (1300, 2, 3, "two thirds of"), (1700, 1, 4, "one quarter of")])
def _(T, a_, b_, word):
    r = Q(b_, a_) ** 2
    y = T / (r + 1)
    x = T - y
    whole(x, y)
    lin_ = Q(T * b_, a_ + b_)
    return E(f"A team will ask ${T}$ people in all, at random, in cities P and Q. It expects similar results in both cities. It wants the margin of error for P to be {word} the margin for Q. How many people should it ask in P?",
             m(x), ws((y, "wrong-group", "This is the number for Q. The smaller margin needs more people."), *([(lin_, "no-root")] if lin_.q == 1 else []), (Q(T, 2), "wrong-idea", "Equal samples would give equal margins."), (x - y, "misread", "This is how many more people are asked in P than in Q."), (T * Q(3, 4), "arith")),
             f"The margin of P is $\\frac{{{a_}}}{{{b_}}}$ of the margin of Q, so the sample in P is $\\left(\\frac{{{b_}}}{{{a_}}}\\right)^2 = {n_(r)}$ times as large. If Q has $y$ people, then ${n_(r)}y + y = {T}$, so $y = {y}$ and P has ${x}$.",
             "How many times as large must the sample in P be?", [eq(f"{x}+{y}", T), eq(f"sqrt(Rational({y},{x}))", Q(a_, b_))])


PARTS = [A, B, C, D, E_, G, Z]
