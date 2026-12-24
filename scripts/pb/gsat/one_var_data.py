# -*- coding: utf-8 -*-
"""SAT Math · One-Variable Data.

Skill: find and compare mean, median, range, interquartile range and standard
deviation from lists, tables, dot plots, histograms and box plots, and say
which of them a change in the data moves.
What goes wrong: a median taken from an unsorted list, the rows of a frequency
table averaged without weights, means averaged instead of totals added, a
constant added to the standard deviation, a long box plot section read as many
values, skew named after the peak.
Can do it: works back from a mean or a median to unknown values, bounds a mean
from a histogram, and finds every value that meets a condition.
"""
from bank_kit import WHY, E, F, Part, big, boxplots, plane, rat, table
from sympy import Rational as Q, sqrt

ENGLISH = True
UNIT, PREFIX = "one-variable-data", "sat-d1"
TITLE = "One-Variable Data"
BLURB = "Mean, median and spread from lists, tables and graphs: work with totals, see what an extreme value moves, and compare spread without computing it."
MASTERY = {
    "skill": "Find and compare the center and spread of a data set, and predict how they change when the data changes.",
    "mistakes": [
        "Taking the middle of a list that is not in order.",
        "Averaging the values in a frequency table without their frequencies.",
        "Averaging two means when the groups have different sizes.",
        "Adding a constant to the standard deviation when every value is shifted.",
        "Reading a long section of a box plot as more values.",
    ],
    "canDo": "Work back from a mean, a median or a graph to unknown values, and find every value that meets a condition.",
}
WHY.update({
    "unsorted": "Put the numbers in order before you look for the middle.",
    "one-middle": "The number of values is even, so the median is the average of the two middle values.",
    "mean-not-median": "This is the mean. The question asks for the median.",
    "median-not-mean": "This is the median. The question asks for the mean.",
    "neighbor": "This value is one place away from the middle.",
    "mode": "This is the most frequent value, not the middle one.",
    "arith": "There is a slip in the arithmetic. Check each step.",
    "sign": "A difference was taken the wrong way round. Check whether to add or subtract.",
    "one-of-two": "There is another answer as well.",
    "wrong-end": "The range was measured from the wrong end of the list.",
    "rows": "Divide by the number of values, not by the number of rows.",
    "unweighted": "Each value has to be counted as many times as it occurs.",
    "cumulative": "The numbers in the table are running totals. Subtract to find how many have each value.",
    "tallest": "The tallest bar shows the most frequent interval, not the middle value.",
    "middle-bar": "Count values, not bars.",
    "not-divided": "The change in the total has to be shared among all the values.",
    "average-of-means": "The means cannot be averaged like this, because the groups have different sizes.",
    "other-part": "This belongs to the other part of the data.",
    "wrong-count": "Check how many values there are after the change.",
    "stops-early": "This is a step on the way. Read the question again.",
    "total-not-mean": "This is a total. Divide by the number of values.",
    "outlier-median": "The median depends only on the order of the values, so check what is in the middle now.",
    "shift-spread": "Adding the same number to every value does not change the spread.",
    "scale-spread": "Multiplying every value also multiplies every distance from the mean.",
    "length-is-count": "The length of a section shows how far the values reach. Each section holds about a quarter of the values.",
    "wrong-quartile": "This is a different mark of the box plot.",
    "wrong-group": "This was read from the other group.",
    "peak": "The long tail gives the direction, not the peak.",
    "spread-look": "Look at how far the values lie from the mean, not at how many different values there are.",
    "edge": "Check the values at the ends.",
    "half-condition": "This meets only part of the condition.",
    "not-pulled": "The mean is pulled toward the long tail.",
    "wrong-idea": "Test this on a short list of numbers.",
    "midpoint": "The position of the value depends on the data, not only on this average.",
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


def eq(a, v):
    return f"Eq({a}, {v if isinstance(v, str) else 'Rational(%s, %s)' % (Q(v).p, Q(v).q)})"


def lst(xs):
    return ", ".join(m(x) for x in xs)


def both(a, b):
    return f"{m(a)} and {m(b)}"


def ad(xs):
    """2 + 3 + (-1)"""
    return " + ".join(f"({n_(x)})" if Q(x) < 0 and i else n_(x) for i, x in enumerate(xs))


def wt(vs, fs):
    return " + ".join(f"{n_(v)} \\cdot {n_(f)}" for v, f in zip(vs, fs))


def cx(xs):
    return "(" + "+".join(f"({x})" for x in xs) + ")"


def med(xs):
    s = sorted(xs)
    k = len(s)
    return Q(s[k // 2]) if k % 2 else Q(s[k // 2 - 1] + s[k // 2]) / 2


def mx(xs):
    """The median of a list, as something for sympy to work out."""
    s, k = sorted(xs), len(xs)
    return f"Rational({Q(s[k // 2]).p}, {Q(s[k // 2]).q})" if k % 2 else f"(({s[k // 2 - 1]})+({s[k // 2]}))/2"


def mean(xs):
    return Q(sum(Q(x) for x in xs)) / len(xs)


def pull(c):
    return [v for v, k in sorted(c.items()) for _ in range(k)]


def wx(vs, fs):
    return "(" + "+".join(f"({v})*({f})" for v, f in zip(vs, fs)) + ")"


def dots(c, x, xl, yl, xStep=1):
    pts = [(v, i) for v, k in c.items() for i in range(1, k + 1)]
    return plane(x=x, y=(0, max(c.values()) + 1), points=pts, data=True, xStep=xStep, yStep=1, xLabel=xl, yLabel=yl)


def hist(a, w, cs, xl, yl, yStep=1):
    top = (max(cs) // yStep + 1) * yStep
    bars = [[(a + i * w, 0), (a + i * w, c), (a + (i + 1) * w, c), (a + (i + 1) * w, 0)] for i, c in enumerate(cs) if c]
    return plane(x=(a, a + w * len(cs)), y=(0, top), regions=bars, paths=bars, data=True, xStep=w, yStep=yStep, xLabel=xl, yLabel=yl)


EDGE = "Each interval includes its left end but not its right end."

# ---------------------------------------------------------------- A
A = Part("A", 1, "Mean, median and range", "Put a list in order before you use its middle. A mean times the number of values is the total.",
         "Find the mean, the median and the range, and work back from them.",
         "The mean uses the size of every value: total divided by count. The median uses only the order: the middle value, or the average of the two middle values.")


@A.kind("direct", 1, [((12, 5, 19, 8, 15),), ((31, 18, 25, 40, 22, 28),), ((-3, 6, -8, 1, 4, -5),)])
def _(xs):
    s, k = sorted(xs), len(xs)
    raw = Q(xs[k // 2]) if k % 2 else Q(xs[k // 2 - 1] + xs[k // 2]) / 2
    return E(f"What is the median of the numbers {lst(xs)}?",
             m(med(xs)), ws((raw, "unsorted"), *([(s[k // 2 - 1], "one-middle"), (s[k // 2], "one-middle")] if k % 2 == 0 else [(s[k // 2 - 1], "neighbor"), (s[k // 2 + 1], "neighbor")]), (mean(xs), "mean-not-median")),
             f"In order: {lst(s)}. " + (f"The middle value is {m(med(xs))}." if k % 2 else f"The two middle values are {both(s[k // 2 - 1], s[k // 2])}, and their average is {m(med(xs))}."),
             "Write the numbers from least to greatest first.", [eq(mx(xs), med(xs))])


@A.kind("reverse", 1, [((14, 9, None, 22, 11), 15), ((3, None, 8, 1), 2), ((6, 10, 4, None, 7, 9), Q(15, 2))])
def _(xs, a):
    known = [x for x in xs if x is not None]
    k = len(xs)
    x = k * Q(a) - sum(known)
    return E(f"The numbers {', '.join('$x$' if v is None else m(v) for v in xs)} have a mean of {m(a)}. What is the value of $x$?",
             m(x), ws((a, "stops-early", "This is the mean of the numbers, not the missing number."), ((k - 1) * Q(a) - sum(known), "wrong-count", "The missing number is one of the values, so the total is the mean times the full count."), (sum(known), "stops-early", "This is the sum of the numbers that are given."), (-x, "sign"), (x + 1, "arith")),
             f"The total is ${k} \\cdot {n_(a)} = {n_(k * Q(a))}$. The known numbers add up to {m(sum(known))}, so $x = {n_(k * Q(a))} - {n_(sum(known))} = {n_(x)}$.",
             "Find the total of all the numbers from the mean.", [eq(f"({cx(known)} + {x})/{k}", a)])


@A.kind("reverse", 2, [((4, 7, None, 15, 18, 20), 12), ((2, 5, 8, None, 17, 30), 10), ((-6, -1, None, 9, 10, 14), 5)])
def _(xs, md):
    i = xs.index(None)
    other = xs[5 - i]
    x = 2 * md - other
    full = [x if v is None else v for v in xs]
    assert full == sorted(full) and len(set(full)) == 6
    return E(f"Six numbers are written in increasing order: {', '.join('$x$' if v is None else m(v) for v in xs)}. Their median is {m(md)}. What is the value of $x$?",
             m(x), ws((md, "one-middle", "With six numbers the median lies halfway between the two middle numbers, so it is not $x$ itself."), (md + abs(other - md), "wrong-end", "The other middle number is already on that side of the median, so $x$ is on the opposite side."), (Q(md + other) / 2, "stops-early", "This is halfway between the median and the known middle number."), (x + 1, "arith")),
             f"The two middle numbers are $x$ and {m(other)}, so $\\frac{{x {'-' if other < 0 else '+'} {abs(other)}}}{{2}} = {md}$. This gives $x = {n_(2 * md)} - {n_(other)} = {n_(x)}$.",
             "Find the two numbers in the middle of the list.", [eq(f"(({x})+({other}))/2", md)])


@A.kind("multi-step", 2, [(8, (-2, 3, -1, 4)), (60, (-7, -4, 6, -3)), (24, (5, -2, 4, -1))])
def _(a, ds):
    s = sum(ds)
    x = a - s
    show = ", ".join(f"${'+' if d > 0 else '-'}{abs(d)}$" for d in ds)
    return E(f"The mean mass of five parcels is ${a}$ kg. Four of the parcels differ from the mean by {show} kg, where a plus sign means heavier. What is the mass, in kilograms, of the fifth parcel?",
             m(x), ws((a + s, "sign"), (a, "stops-early", "This would leave the differences from the mean unbalanced."), (abs(s), "stops-early", "This is the size of the last difference, not the mass."), (x + 1, "arith")),
             f"Differences from the mean add up to $0$. The four given ones add up to ${s}$, so the fifth is ${-s}$. The mass is ${a} {'-' if s > 0 else '+'} {abs(s)} = {x}$ kg.",
             "What must all five differences from the mean add up to?", [eq(f"({cx([a + d for d in ds])}+{x})/5", a)])


@A.kind("reverse", 2, [((14, 9, 20), 15), ((-3, 4, 1), 10), ((32, 25, 28, 30), 12)])
def _(xs, r):
    lo, hi = min(xs), max(xs)
    assert hi - lo < r
    a, b = hi - r, lo + r
    return E(f"The numbers {lst(xs)} and $x$ have a range of ${r}$. Find all possible values of $x$.",
             both(a, b), [(m(b), "one-of-two"), (m(a), "one-of-two"), (both(lo - r, hi + r), "wrong-end"), (both(lo, hi), "stops-early")],
             f"The given numbers have a range of only ${hi - lo}$, so $x$ is the least or the greatest. If it is the greatest, $x = {n_(lo)} + {r} = {b}$. If it is the least, $x = {n_(hi)} - {r} = {a}$.",
             "Could $x$ be the greatest number? Could it be the least?", [eq(f"{hi}-({a})", r), eq(f"{b}-({lo})", r)])


@A.kind("figure", 2, [({1: 3, 2: 2, 3: 2, 4: 1, 6: 1, 8: 1}, (0, 9)), ({2: 4, 3: 1, 4: 2, 9: 1}, (0, 10)), ({3: 2, 4: 4, 5: 1, 6: 1, 7: 1, 11: 1}, (2, 12))])
def _(c, x):
    xs = pull(c)
    d = mean(xs) - med(xs)
    assert d > 0
    return E("The dot plot shows how many messages some students sent in one hour. How much greater is the mean than the median?",
             m(d), ws((mean(xs), "stops-early", "This is the mean. Now compare it with the median."), (med(xs), "stops-early", "This is the median. Now compare it with the mean."), (mean(list(c)) - med(xs), "unweighted"), (d + 1, "arith"), (d + 2, "arith")),
             f"There are ${len(xs)}$ dots and the total is ${ad([v * k for v, k in c.items()])} = {sum(xs)}$, so the mean is {m(mean(xs))}. The median is {m(med(xs))}. The difference is {m(d)}.",
             "Each dot is one student. Find the total number of messages first.", [eq(f"{wx(c, c.values())}/{cx(c.values())} - {mx(xs)}", d)], fig=dots(c, x, "Messages", "Students"))


# ---------------------------------------------------------------- B
B = Part("B", 2, "Frequency tables and histograms", "A frequency tells how many times a value occurs. Count values, not rows or bars.",
         "Find means, medians and missing frequencies from tables and histograms.",
         "For the mean, multiply each value by its frequency, add, and divide by the total frequency. For the median, count through the frequencies to the middle place.")


@B.kind("find-the-mistake", 1, [("pets", "families", (1, 2, 3, 4), (5, 8, 4, 3)), ("late buses", "days", (0, 1, 2, 3, 4), (4, 6, 7, 2, 1)), ("goals", "matches", (2, 3, 5, 6), (4, 3, 1, 2))])
def _(what, who, vs, fs):
    t, n = sum(v * f for v, f in zip(vs, fs)), sum(fs)
    r = len(vs)
    u = {"pets": "family", "late buses": "day", "goals": "match"}[what]
    return E(f"Omar wants the mean number of {what} per {u}. He finds ${wt(vs, fs)} = {t}$, then divides by ${r}$ because the table has ${r}$ rows. What is the correct mean?" + table([what.capitalize(), who.capitalize()], [[m(v), m(f)] for v, f in zip(vs, fs)]),
             m(Q(t, n)), ws((Q(t, r), "rows"), (mean(vs), "unweighted"), (Q(n, r), "stops-early", "This is the mean of the frequencies."), (Q(t, n - 1), "arith")),
             f"The total ${t}$ is right. There are ${ad(fs)} = {n}$ {who}, so the mean is ${F(t, n)} = {n_(Q(t, n))}$.",
             f"How many {who} does the table describe?", [eq(f"{wx(vs, fs)}/{cx(fs)}", Q(t, n))])


@B.kind("figure", 2, [((5, 6, 7, 8, 9, 10), (5, 13, 8, 9, 7, 3)), ((0, 1, 2, 3, 4), (9, 11, 8, 7, 5)), ((20, 25, 30, 40), (14, 12, 9, 16))])
def _(vs, fs):
    xs = pull(dict(zip(vs, fs)))
    n = len(xs)
    md = med(xs)
    p = n // 2
    top = vs[fs.index(max(fs))]
    cum = ", ".join(m(sum(fs[:i + 1])) for i in range(len(fs)))
    return E(f"The table shows the scores of ${n}$ players in a game. What is the median score?" + table(["Score", "Players"], [[m(v), m(f)] for v, f in zip(vs, fs)]),
             m(md), ws((top, "mode"), (med(vs), "unweighted", "This is the middle of the scores in the table, without their frequencies."), (med(fs), "stops-early", "This is the median of the frequencies."), (vs[-2], "arith"), (vs[-1], "arith"), (vs[0], "arith")),
             f"The running totals are {cum}. " + (f"The middle place is number ${p + 1}$, and the score there is {m(md)}." if n % 2 else f"The middle places are ${p}$ and ${p + 1}$, with scores {both(xs[p - 1], xs[p])}. Their average is {m(md)}."),
             "Which place is in the middle when all the scores are in order?",
             [eq(mx(xs), md), f"{cx([f for v, f in zip(vs, fs) if v < md])} <= {n}/2", f"{cx([f for v, f in zip(vs, fs) if v > md])} <= {n}/2"])


@B.kind("reverse", 2, [((1, 2, 3, 4), (3, None, 5, 2), Q(12, 5)), ((0, 5, 10), (4, 6, None), Q(13, 2)), ((2, 3, 6), (None, 8, 2), Q(14, 5))])
def _(vs, fs, a):
    kn = sum(f for f in fs if f)
    kt = sum(v * f for v, f in zip(vs, fs) if f)
    v = vs[fs.index(None)]
    k = (Q(a) * kn - kt) / (v - Q(a))
    assert k.q == 1 and k > 0
    return E(f"The table shows the points scored in some throws. The mean is {m(a)} points per throw. What is the value of $k$?" + table(["Points", "Throws"], [[m(p), "$k$" if f is None else m(f)] for p, f in zip(vs, fs)]),
             m(k), ws((kn, "stops-early", "This is the number of throws that are already known."), (kn + k, "stops-early", "This is the number of all the throws."), (v * k, "stops-early", "These are the points from the $k$ throws, not the number of throws."), (k + 1, "arith"), (k - 1, "arith")),
             f"There are ${kn} + k$ throws and ${kt} + {v}k$ points. From ${kt} + {v}k = {n_(a)}({kn} + k)$ we get $k = {k}$.",
             "Write the total points and the number of throws using $k$.", [eq(f"({kt}+{v}*{k})/({kn}+{k})", a), eq(cx([p * f for p, f in zip(vs, fs) if f]), kt)])


@B.kind("figure", 2, [((0, 1, 2, 3), (20, 35, 30, 15)), ((1, 2, 3), (50, 30, 20)), ((0, 1, 2, 4), (10, 25, 40, 25))])
def _(vs, ps):
    a = Q(sum(v * p for v, p in zip(vs, ps)), 100)
    assert sum(ps) == 100
    return E("A clinic looks at how many visits each patient made last year. The table shows the percent of patients for each number of visits. What is the mean number of visits per patient?" + table(["Visits", "Percent of patients"], [[m(v), f"${p}\\%$"] for v, p in zip(vs, ps)]),
             m(a), ws((mean(vs), "unweighted"), (100 * a / len(vs), "rows", "Divide by $100$ percent, not by the number of rows."), (100 * a, "not-divided", "This is the total for $100$ patients. Divide by $100$."), (vs[ps.index(max(ps))], "mode"), (a + Q(1, 10), "arith")),
             f"Imagine $100$ patients. They made ${wt(vs, ps)} = {n_(100 * a)}$ visits, so the mean is ${n_(100 * a)} \\div 100 = {n_(a)}$.",
             "Imagine that there are exactly $100$ patients.", [eq(f"{wx(vs, ps)}/{cx(ps)}", a)])


@B.kind("multi-step", 3, [((0, 1, 2, 3, 4), (4, 10, 18, 24, 25)), ((1, 2, 3, 4), (7, 13, 18, 20)), ((0, 1, 2, 3), (3, 7, 9, 10))])
def _(vs, cs):
    fs = [c - (cs[i - 1] if i else 0) for i, c in enumerate(cs)]
    n, t = cs[-1], sum(v * f for v, f in zip(vs, fs))
    bad = sum(v * c for v, c in zip(vs, cs))
    return E(f"The table shows how many of ${n}$ students read at most a given number of books last month. What is the mean number of books per student?" + table(["Books", "Students who read at most this many"], [[m(v), m(c)] for v, c in zip(vs, cs)]),
             m(Q(t, n)), ws((Q(bad, n), "cumulative"), (Q(bad, sum(cs)), "cumulative") if Q(bad, sum(cs)) * 100 % 1 == 0 else (mean(vs) + 1, "arith"), (mean(vs), "unweighted"), (Q(t, len(vs)), "rows"), (Q(t, n) + 1, "arith")),
             f"The number of students for each number of books is {lst(fs)}. The total is ${wt(vs, fs)} = {t}$ books, so the mean is ${F(t, n)} = {n_(Q(t, n))}$.",
             "Subtract to find how many students read exactly each number of books.",
             [eq("(" + "+".join(f"({v})*({c}-({cs[i - 1] if i else 0}))" for i, (v, c) in enumerate(zip(vs, cs))) + f")/{n}", Q(t, n))])


@B.kind("figure", 2, [(0, 10, (8, 6, 5, 3, 1)), (0, 10, (2, 3, 8, 7, 7)), (0, 5, (4, 9, 3, 5, 6, 2))])
def _(a, w, cs):
    n = sum(cs)
    p = n // 2 + 1
    assert n % 2
    i = next(j for j in range(len(cs)) if sum(cs[:j + 1]) >= p)
    iv = lambda j: both(a + j * w, a + (j + 1) * w)
    t = cs.index(max(cs))
    near = [j for j in (i - 1, i + 1, i + 2, i - 2) if 0 <= j < len(cs)]
    return E(f"The histogram shows the waiting times, in minutes, of ${n}$ patients. {EDGE} In which interval does the median lie? Write its two ends.",
             iv(i), [(iv(t), "tallest")] + ([(iv(len(cs) // 2), "middle-bar")] if len(cs) % 2 else []) + [(iv(j), "neighbor", "Count the values again. The middle one is not in this interval.") for j in near],
             f"The median is value number ${p}$ of ${n}$. The running totals of the bars are {', '.join(m(sum(cs[:j + 1])) for j in range(i + 1))}, so value number ${p}$ lies between {iv(i)}.",
             "Find the middle place, then add the bar heights from the left.", [f"{cx(cs[:i] or [0])} < ({cx(cs)}+1)/2", f"{cx(cs[:i + 1])} >= ({cx(cs)}+1)/2"],
             fig=hist(a, w, cs, "Minutes", "Patients"))


# ---------------------------------------------------------------- C
C = Part("C", 2, "Means that change", "Turn each mean into a total: mean times the number of values.",
         "Use totals when values are added, removed, corrected or combined.",
         "Totals add, means do not. Write the total before and the total after, and compare them.")


@C.kind("find-the-mistake", 2, [(12, 74, 91, 19, "test scores", "score"), (9, 42, 36, 63, "ages", "age"), (25, Q(32, 5), 12, 2, "journey times, in minutes,", "time")])
def _(n, a, right, wrong, what, one):
    d = Q(right - wrong, n)
    return E(f"The mean of ${n}$ {what} was calculated as {m(a)}. Then someone saw that one {one} of ${right}$ had been entered as ${wrong}$. What is the correct mean?",
             m(a + d), ws((a - d, "sign"), (a + right - wrong, "not-divided"), (a, "wrong-idea", "The total changes when an entry is corrected, so the mean changes too."), (a + 2 * d, "arith"), (Q(a + right) / 2, "average-of-means", "One value and the old mean cannot simply be averaged.")),
             f"The total changes by ${right} - {wrong} = {right - wrong}$. Shared among ${n}$ values, this is ${F(right - wrong, n) if right > wrong else '-' + F(wrong - right, n)} = {n_(d)}$. The correct mean is ${n_(a)} {'+' if d > 0 else '-'} {n_(abs(d))} = {n_(a + d)}$.",
             "By how much is the total wrong?", [eq(f"({n}*Rational({Q(a).p},{Q(a).q})-({wrong})+({right}))/{n}", a + d)])


@C.kind("multi-step", 2, [(6, 14, 4, 16), (5, 22, 3, 25), (8, Q(7, 2), 2, 4)])
def _(n, a, k, b):
    x = (Q(b) * (n + k) - n * Q(a)) / k
    return E(f"In the first ${n}$ games of a season, a team scored a mean of {m(a)} points per game. What must its mean be over the next ${k}$ games so that its mean over all ${n + k}$ games is {m(b)}?",
             m(x), ws((2 * Q(b) - a, "average-of-means"), (b, "wrong-idea", "The earlier games were below this mean, so the next games must be above it."), (k * x, "total-not-mean"), (Q(b) * (n + k) - n * Q(a) + 1, "arith"), (x + 1, "arith")),
             f"All ${n + k}$ games need ${n + k} \\cdot {n_(b)} = {n_(Q(b) * (n + k))}$ points. The team has ${n} \\cdot {n_(a)} = {n_(n * Q(a))}$. It needs {m(k * x)} more in ${k}$ games, a mean of {m(x)}.",
             "How many points are needed altogether?", [eq(f"({n}*Rational({Q(a).p},{Q(a).q})+{k}*{x})/({n}+{k})", b)])


@C.kind("reverse", 2, [(20, 50, 23), (15, 3, 13), (40, 64, 42)])
def _(a, v, b):
    n = Q(v - b, b - a)
    assert n.q == 1 and n > 0
    return E(f"The mean of $n$ numbers is ${a}$. When the number ${v}$ is included with them, the mean becomes ${b}$. What is the value of $n$?",
             m(n), ws((n + 1, "wrong-count", "This counts the new number too."), (abs(v - a), "stops-early", "This is the distance from the new number to the old mean."), (abs(v - b), "stops-early", "This is how far the new number is from the new mean. Divide by the change for each old number."), (n + 2, "arith")),
             f"The totals give ${a}n + {v} = {b}(n + 1)$. So ${abs(b - a)}n = {abs(v - b)}$ and $n = {n}$.",
             "Write the new total in two ways.", [eq(f"({a}*{n}+{v})/({n}+1)", b)])


@C.kind("multi-step", 2, [(4, 16, 7), (4, 14, 8), (5, 20, 15)])
def _(a, b, c):
    x = Q(c - a, b - a)
    f = lambda v: f"${rat(v)}$"
    return E(f"In an animal shelter the mean mass of the cats is ${a}$ kg, the mean mass of the dogs is ${b}$ kg, and the mean mass of all the cats and dogs is ${c}$ kg. What fraction of these animals are dogs?",
             f(x), ws((1 - x, "other-part", "This is the fraction that are cats."), (Q(c, b), "wrong-idea", "Dividing two means does not give a share of the animals."), (Q(1, 2), "average-of-means", "Half would put the mean exactly in the middle."), (Q(a, b), "wrong-idea", "Dividing two means does not give a share of the animals."), (Q(c - a, b), "arith"), f=f),
             f"Let $x$ be the fraction that are dogs. Then ${a}(1 - x) + {b}x = {c}$, so ${b - a}x = {c - a}$ and $x = {rat(x)}$.",
             "Call the fraction of dogs $x$. What fraction are cats?", [eq(f"{a}*(1-Rational({x.p},{x.q}))+{b}*Rational({x.p},{x.q})", c)])


@C.kind("multi-step", 2, [(10, 2, (1, 3, 8)), (9, 3, (-2, 4, 7)), (-4, 5, (6, 1, 5))])
def _(a, k, cs):
    s = sum(cs)
    x = k * a + Q(s, 3)
    sg_ = lambda c: f"{'-' if c < 0 else '+'} {abs(c)}"
    return E(f"The mean of $p$, $q$ and $r$ is ${a}$. What is the mean of ${k}p {sg_(cs[0])}$, ${k}q {sg_(cs[1])}$ and ${k}r {sg_(cs[2])}$?",
             m(x), ws((k * a, "stops-early", "The numbers added at the ends change the mean too."), (k * a + s, "not-divided", "The added numbers have to be shared among the three values."), (3 * x, "total-not-mean"), (a + Q(s, 3), "arith", "Multiplying each number also multiplies the mean.")),
             f"$p + q + r = {3 * a}$. The new total is ${k} \\cdot {f'({3 * a})' if a < 0 else 3 * a} + {s} = {3 * k * a + s}$, and dividing by $3$ gives ${n_(x)}$.",
             "Find $p + q + r$. You do not need the three numbers.", [eq(f"simplify(({k}*p+({cs[0]})+{k}*q+({cs[1]})+{k}*({3 * a}-p-q)+({cs[2]}))/3)", x)])


@C.kind("reverse", 3, [(12, 30, 1, "add"), (9, 4, -1, "remove"), (15, 8, 2, "two")])
def _(a, v, k, how):
    tail = {"add": f"The number ${v}$ is then included. Write the mean of all $n + 1$ numbers in terms of $n$.",
            "remove": f"One of them, ${v}$, is then removed. Write the mean of the other $n - 1$ numbers in terms of $n$.",
            "two": f"Two more numbers with a mean of ${v}$ are then included. Write the mean of all $n + 2$ numbers in terms of $n$."}[how]
    t = k * v
    s = lambda c: f"{'-' if c < 0 else '+'} {abs(c)}"
    fr = lambda p, q: f"$\\frac{{{p}}}{{{q}}}$"
    return E(f"The mean of $n$ numbers is ${a}$. {tail}",
             fr(f"{a}n {s(t)}", f"n {s(k)}"), [(fr(f"{a} {s(t)}", f"n {s(k)}"), "total-not-mean", f"The total of the first $n$ numbers is ${a}n$, not ${a}$."), (fr(f"{a}n {s(t)}", "n"), "wrong-count"), (fr(f"{a} {s(t)}", "2"), "average-of-means"), (fr(f"{a}n {s(-t)}", f"n {s(k)}"), "sign")],
             f"The $n$ numbers have a total of ${a}n$. The new total is ${a}n {s(t)}$ and there are now $n {s(k)}$ numbers. Divide the total by the count.",
             "What is the total of the first $n$ numbers?", [eq(f"(({a}*7)+({t}))/(7+({k}))", Q(7 * a + t, 7 + k)), eq(f"simplify(((n*{a})+({k})*({v}))/(n+({k})) - ({a}*n+({t}))/(n+({k})))", 0)])


@C.kind("multi-step", 3, [(10, 14, 15), (7, 12, 11), (Q(13, 2), 9, Q(9, 2))])
def _(p, q, r):
    s = Q(p + q + r)
    c = s - 2 * Q(p)
    return E(f"The mean of $a$ and $b$ is {m(p)}, the mean of $b$ and $c$ is {m(q)}, and the mean of $a$ and $c$ is {m(r)}. What is the value of $c$?",
             m(c), ws((s, "stops-early", "This is $a + b + c$."), (s / 3, "stops-early", "This is the mean of $a$, $b$ and $c$."), (s - p, "not-divided", "The mean of $a$ and $b$ is given, so their sum is twice as large."), (s - 2 * Q(q), "stops-early", "This is the value of $a$."), (s - 2 * Q(r), "stops-early", "This is the value of $b$.")),
             f"The sums are $a + b = {n_(2 * p)}$, $b + c = {n_(2 * q)}$, $a + c = {n_(2 * r)}$. Adding them gives $2(a + b + c) = {n_(2 * s)}$, so $a + b + c = {n_(s)}$ and $c = {n_(s)} - {n_(2 * p)} = {n_(c)}$.",
             "Turn each mean into a sum, then add the three sums.", [eq(f"(({s - 2 * Q(q)})+({s - 2 * Q(r)}))/2", p), eq(f"(({s - 2 * Q(r)})+({c}))/2", q), eq(f"(({s - 2 * Q(q)})+({c}))/2", r)])


# ---------------------------------------------------------------- D
D = Part("D", 2, "What moves and what stays", "Ask two questions about each change: does the total change, and does the middle place hold a new value?",
         "Predict how the mean, the median and the spread respond to a change in the data.",
         "The mean follows the size of every value. The median follows the order. The spread follows the distances between values, so a shift leaves it alone and a multiplication changes it.")


def duo(a, b):
    """The two changes as an ordered pair, so that the order counts."""
    return f"$({n_(a)},\\ {n_(b)})$"


@D.kind("direct", 1, [(9, "The greatest number is increased by $36$.", 36), (8, "The least number is decreased by $20$.", 20), (10, "The two greatest numbers are each increased by $12$.", 24)])
def _(n, change, t):
    d = Q(t, n)
    return E(f"A list has ${n}$ different numbers. {change} By how much does the mean change, and by how much does the median change? Write the answer as (mean, median).",
             duo(d, 0), [(duo(d, d), "outlier-median"), (duo(t, 0), "not-divided"), (duo(0, 0), "wrong-idea", "The total changes, so the mean must change."), (duo(t, t), "not-divided")],
             f"The total changes by ${t}$, so the mean changes by ${F(t, n)} = {n_(d)}$. The order of the numbers is the same and the middle is not touched, so the median changes by $0$.",
             "Is any number in the middle of the list different after the change?",
             [eq(f"{cx(range(1, n + 1))}/{n} + {d} - ({cx(range(1, n + 1))}+{t})/{n}", 0)])


@D.kind("figure", 3, [({2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1, 13: 1}, 13, (0, 14)), ({3: 1, 12: 2, 13: 3, 15: 3, 16: 2}, 3, (2, 18)), ({3: 1, 4: 2, 5: 1, 14: 1}, 14, (0, 16))])
def _(c, o, x):
    xs = pull(c)
    ys = [v for v in xs if v != o]
    dm, dd = abs(mean(ys) - mean(xs)), abs(med(ys) - med(xs))
    up = mean(ys) > mean(xs)
    return E(f"The dot plot shows the ages, in years, of the dogs at a show. The value ${o}$ is removed. By how much does the mean change, and by how much does the median change? Write the answer as (mean, median).",
             duo(dm, dd), [(duo(dm, 0 if dd else dm), "outlier-median"), (duo(mean(ys), med(ys)), "stops-early", "These are the new mean and median. Compare them with the old ones."), (duo(Q(o, len(xs)), dd), "wrong-count", "The number of values changes too, so find the new mean from the new total."), (duo(dm + 1, dd), "arith")],
             f"The mean goes from ${F(sum(xs), len(xs))} = {n_(mean(xs))}$ to ${F(sum(ys), len(ys))} = {n_(mean(ys))}$. The median goes from {m(med(xs))} to {m(med(ys))}. The changes are {both(dm, dd)}.",
             "Find both measures before and after. The number of dots changes too.", [eq(f"Abs({cx(xs)}/{len(xs)} - {cx(ys)}/{len(ys)})", dm), eq(f"Abs({mx(xs)} - {mx(ys)})", dd)],
             fig=dots(c, x, "Age (years)", "Dogs"))


@D.kind("multi-step", 2, [("The daily high temperatures in a town have a standard deviation of $5$ degrees Celsius. Each one is changed to degrees Fahrenheit with $F = 1.8C + 32$. What is the standard deviation in degrees Fahrenheit?", Q(9, 5), 32, 5),
                          ("The lengths of some taxi rides have a standard deviation of $4$ km. A ride of $k$ km costs $2k + 3$ dollars. What is the standard deviation of the costs, in dollars?", 2, 3, 4),
                          ("In a quiz with $20$ questions, the numbers of wrong answers have a standard deviation of $1.5$. A student with $w$ wrong answers gets a score of $100 - 5w$. What is the standard deviation of the scores?", -5, 100, Q(3, 2))])
def _(st, a, b, s):
    x = abs(Q(a)) * s
    return E(st, m(x), ws((Q(a) * s + b, "shift-spread"), (s, "scale-spread"), *([(-x, "sign", "A standard deviation is never negative.")] if a < 0 else []), (s + b, "shift-spread"), (abs(Q(a)) * (s + b), "shift-spread"), (x + 1, "arith")),
             f"Adding or subtracting ${b}$ shifts every value and leaves the spread alone. Multiplying by {m(abs(Q(a)))} multiplies every distance from the mean, so the standard deviation is ${n_(abs(Q(a)))} \\cdot {n_(s)} = {n_(x)}$.",
             "What does the added number do to the distances between the values?",
             [eq(f"sqrt((({S_(a)}*({S_(s)})+{b})-({S_(a)}*(-({S_(s)}))+{b}))**2/4)", x)])


def S_(v):
    return f"Rational({Q(v).p},{Q(v).q})"


@D.kind("compare", 2, [("the number $3$ is added to every number", lambda i, v: v + 3, "The mean and the median rise by $3$. All distances between numbers stay the same, so the other three do not change."),
                       ("every number is doubled", lambda i, v: 2 * v, "The mean and the median double. All distances between numbers double too, so the range, the interquartile range and the standard deviation double."),
                       ("only the greatest number is increased", lambda i, v: v + 10 if i == 8 else v, "The total grows, so the mean rises. The range grows, and the greatest number is farther from the mean, so the standard deviation grows. The middle and both quartiles stay the same.")])
def _(change, f, why):
    xs = [1, 3, 4, 6, 7, 9, 12, 14, 16]
    ys = [f(i, v) for i, v in enumerate(xs)]
    q = lambda s: f"((({s[6]})+({s[7]}))/2-(({s[1]})+({s[2]}))/2)"
    va = lambda s: f"({cx([v * v for v in s])}/9-({cx(s)}/9)**2)"
    ms = [lambda s: f"{cx(s)}/9", lambda s: f"Rational({s[4]})", lambda s: f"({s[8]}-({s[0]}))", q, va]
    import sympy as sp
    x = sum(1 for g in ms if sp.sympify(g(xs)) != sp.sympify(g(ys)))
    return E(f"A list has nine different positive numbers. Look at five measures of the list: the mean, the median, the range, the interquartile range and the standard deviation. How many of the five change when {change}?",
             m(x), ws(*[(v, "wrong-idea", "Check the five measures one at a time on a short list of your own.") for v in (3, 2, 4, 1, 5) if v != x]),
             why, "Take the five measures one at a time.",
             [eq("+".join(f"Piecewise((1, Ne({g(xs)}, {g(ys)})), (0, True))" for g in ms), x)])


@D.kind("compare", 2, [((32, 35, 30, 148, 38, 36, 41, 40),), ((12, 60, 14, 15, 100, 15, 18, 20, 22, 24),), ((52, 50, 5, 54, 60, 55),)])
def _(xs):
    a = mean(xs)
    k = sum(1 for x in xs if x < a)
    h = len(xs) // 2
    return E(f"The monthly phone bills of ${len(xs)}$ people, in dollars, are {lst(xs)}. How many of these people pay less than the mean?",
             m(k), ws((h, "median-not-mean", "Half of the people pay less than the median. The mean can be somewhere else."), (len(xs) - k, "other-part", "These people pay more than the mean." if len(xs) - k > 1 else "Only this many pay more than the mean. The question asks who pays less."), (a, "stops-early", "This is the mean. Now count the bills below it."), (k - 1, "arith"), (k + 1, "arith"), (h + 1, "arith")),
             f"The mean is ${F(sum(xs), len(xs))} = {n_(a)}$ dollars. An extreme bill pulls the mean toward it, so the people are not split in half: ${k}$ of them {'pay' if k > 1 else 'pays'} less than {m(a)} dollars.",
             "Find the mean, then count.", [eq("+".join(f"Piecewise((1, {x} < {cx(xs)}/{len(xs)}), (0, True))" for x in xs), k)])


@D.kind("reverse", 3, [(9, 4, "greater"), (11, 6, "less"), (15, 6, "greater")])
def _(n, k, side):
    new = (n + k + 1) // 2
    x = new if side == "greater" else new - k
    old = (n + 1) // 2
    return E(f"A list has ${n}$ different numbers. Then ${k}$ new numbers, all {side} than every number in the list, are included. The new median is one of the old numbers. Counting from the least, what was its place in the old list?",
             m(x), ws((old, "outlier-median", "This was the place of the old median. The middle moves when new numbers come in on one side."), (new if side == "less" else old + k, "wrong-count", "Count the place again: the middle moves by half as many places as there are new numbers." if side == "greater" else "This is its place in the new list. The new numbers stand before it."), (old - k // 2 if side == "greater" else old + k // 2, "sign", "The median moves toward the new numbers."), (x + 1, "arith")),
             f"There are now ${n + k}$ numbers, so the median is in place ${new}$ of the new list. " + (f"The new numbers all come at the end, so it was also in place ${new}$ of the old list." if side == "greater" else f"The ${k}$ new numbers all come first, so its old place was ${new} - {k} = {x}$."),
             "How many numbers are there now, and which place is in the middle?", [eq(f"({n}+{k}+1)/2 - {0 if side == 'greater' else k}", x)])


@D.kind("explain", 2, [("The least and the greatest of five different numbers are removed. The median of the other three is the same as the median of all five.", "always", "One number is taken from each side of the middle, so the middle number stays in the middle."),
                       ("The least and the greatest of five different numbers are removed. The mean of the other three is the same as the mean of all five.", "sometimes", "It is true for $1, 2, 3, 4, 5$ but not for $1, 2, 3, 4, 10$."),
                       ("Every number in a list of five different positive numbers is doubled. The range stays the same.", "never", "The range is positive and it doubles too, so it cannot stay the same.")])
def _(st, a, why):
    return E(f"{st} Is this true always, sometimes or never?",
             a, [(w, "wrong-idea") for w in ("always", "sometimes", "never") if w != a] + [("only for whole numbers", "wrong-idea", "The kind of numbers does not matter here.")],
             why, "Try two very different lists of five numbers.", None)


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "Spread and box plots", "Standard deviation shows how far values typically lie from the mean. In a box plot each of the four sections holds about a quarter of the values.",
          "Compare spread by looking at distances from the mean, and read shares of the data from a box plot.",
          "Values far from the mean make the standard deviation large. Equal values make it zero. In a box plot, count quarters, not lengths.")


@E_.kind("figure", 2, [("greatest", ((5, 0, 0, 0, 5), (2, 2, 2, 2, 2), (0, 3, 4, 3, 0), (1, 2, 4, 2, 1))),
                       ("least", ((1, 2, 4, 2, 1), (5, 3, 1, 1, 0), (0, 1, 8, 1, 0), (3, 1, 2, 1, 3))),
                       ("same", ((1, 3, 1, 0, 0), (1, 1, 1, 1, 1), (0, 0, 1, 3, 1), (2, 0, 1, 0, 2)))])
def _(ask, gs):
    L = "PQRS"
    va = []
    for g in gs:
        xs = pull(dict(zip(range(1, 6), g)))
        va.append(mean([x * x for x in xs]) - mean(xs) ** 2)
    vx = lambda g: f"({wx([1, 4, 9, 16, 25], g)}/{cx(g)}-({wx(range(1, 6), g)}/{cx(g)})**2)"
    tb = table(["Rating", *[f"${c}$" for c in L]], [[m(i + 1), *[m(g[i]) for g in gs]] for i in range(5)])
    st = "Four groups of people each rate a film from $1$ to $5$. The table shows how many people in each group give each rating. "
    if ask == "same":
        i, j = [(a, b) for a in range(4) for b in range(a + 1, 4) if va[a] == va[b]][0]
        pr = lambda a, b: f"${L[a]}$ and ${L[b]}$"
        return E(st + "Two of the groups have the same standard deviation. Write their letters." + tb,
                 pr(i, j), [(pr(a, b), "spread-look") for a, b in ((1, 3), (0, 1), (2, 3)) if (a, b) != (i, j)],
                 f"The ratings of group ${L[j]}$ are those of group ${L[i]}$ with $2$ added to each one. A shift changes the mean but not the distances from it, so the standard deviations are equal.",
                 "Look for a group whose ratings are those of another group, all moved by the same amount.", [eq(vx(gs[i]), vx(gs[j]))])
    k = va.index(max(va) if ask == "greatest" else min(va))
    assert sorted(va).count(va[k]) == 1
    why = {"greatest": f"Every rating in group ${L[k]}$ is $2$ away from the mean of $3$. In the other groups many ratings lie closer to the mean.",
           "least": f"In group ${L[k]}$ almost every rating equals the mean of $3$. In the other groups more ratings lie away from the mean."}[ask]
    return E(st + f"Write the letter of the group with the {ask} standard deviation." + tb,
             f"${L[k]}$", [(f"${L[j]}$", "spread-look") for j in range(4) if j != k], why,
             "Find each mean, then look at how far the ratings lie from it.", [f"{vx(gs[k])} {'>' if ask == 'greatest' else '<'} {vx(gs[j])}" for j in range(4) if j != k])


@E_.kind("reverse", 2, [((1, 3), (2, -1)), ((3, -4), (1, 6)), ((-2, 14), (3, -1))])
def _(p, q):
    x = Q(q[1] - p[1], p[0] - q[0])
    k = p[0] * x + p[1]
    f = lambda a, b: (f"{b} - {abs(a) if a != -1 else ''}x" if a < 0 else f"{'' if a == 1 else a}x {'-' if b < 0 else '+'} {abs(b)}")
    return E(f"The three numbers ${f(*p)}$, ${f(*q)}$ and $k$ have a standard deviation of $0$. What is the value of $k$?",
             m(k), ws((x, "stops-early", "This is the value of $x$. Use it to find the common value."), (0, "wrong-idea", "A standard deviation of $0$ means that the numbers are equal, not that they are $0$."), (k + x, "arith"), (k - 1, "arith")),
             f"A standard deviation of $0$ means that all three numbers are equal. From ${f(*p)} = {f(*q)}$ we get $x = {n_(x)}$, and then $k = {n_(k)}$.",
             "What must be true of numbers that have no spread at all?", [eq(f"{p[0]}*({x})+({p[1]})", k), eq(f"{q[0]}*({x})+({q[1]})", k)])


@E_.kind("figure", 1, [(60, (2, 8, 11, 14, 28), (0, 30), "longer than $8$ minutes", 3, 20), (80, (4, 6, 14, 24, 26), (0, 30), "between $6$ and $24$ minutes", 2, 18), (120, (1, 5, 9, 12, 27), (0, 30), "longer than $12$ minutes", 1, 15)])
def _(n, f, x, ask, q, ln):
    a = Q(n * q, 4)
    fake = Q(n * ln, f[4] - f[0])
    return E(f"The box plot shows the waiting times of ${n}$ customers. About how many of them waited {ask}?",
             m(a), ws((round(fake), "length-is-count"), (n - a, "other-part"), (n // 2, "wrong-quartile", "Half of the values lie on each side of the median. Look at which marks are named here."), (Q(n, 4), "other-part", "This is one section only."), (n // 3, "arith"), (Q(3 * n, 4), "other-part", "Count the sections again.")),
             f"Each section holds about a quarter of the customers, which is ${n} \\div 4 = {n // 4}$. The times named cover ${q}$ {'section' if q == 1 else 'sections'}, so about ${n_(a)}$ customers.",
             "How many of the four sections do these times cover?", [eq(f"{n}*{q}/4", a)], fig=boxplots([(None, *f)], x, 2, ("Minutes", "Minutes"))[1])


@E_.kind("figure", 2, [((20, 26, 32, 40, 48), (16, 24, 28, 34, 50), 3, "About $25\\%$ of the trips of company $A$ take longer than $40$ minutes."),
                       ((14, 22, 30, 38, 44), (20, 28, 34, 36, 52), 1, "About $75\\%$ of the trips of company $A$ take longer than $22$ minutes."),
                       ((12, 20, 24, 36, 46), (18, 22, 30, 42, 48), 2, "About half of the trips of company $A$ take less than $24$ minutes.")])
def _(p, q, i, st):
    assert str(p[i]) in st
    return E(f"The box plots show the trip times of two bus companies. {st} What time, in minutes, makes the same sentence true for company $B$?",
             m(q[i]), ws((p[i], "wrong-group"), *[(q[j], "wrong-quartile") for j in (2, 1, 3, 4) if j != i]),
             f"For company $A$, ${p[i]}$ is {['', 'the lower quartile, with three quarters of the times above it', 'the median, with half of the times below it', 'the upper quartile, with one quarter of the times above it'][i]}. The same mark for company $B$ is at ${q[i]}$.",
             f"Which mark of the box plot of $A$ is at ${p[i]}$?", [eq(f"4*{[0, Q(3, 4), Q(1, 2), Q(1, 4)][i]}", 4 - i), f"{q[i - 1]} < {q[i]}", f"{q[i]} < {q[i + 1]}"],
             fig=boxplots([("A", *p), ("B", *q)], (10, 54), 2, ("Minutes", "Minutes"))[1])


@E_.kind("figure", 2, [({3: 1, 4: 2, 5: 3, 6: 4, 7: 3, 8: 2, 9: 1}, (2, 10)), ({10: 3, 11: 2, 12: 1, 13: 2, 14: 3}, (9, 15)), ({1: 3, 2: 4, 3: 2, 13: 1}, (0, 14))])
def _(c, x):
    xs = pull(c)
    a = mean(xs)
    sd = float(sqrt(mean([v * v for v in xs]) - a * a))
    s = Q(round(sd * 10), 10)
    inn = [v for v in xs if a - s <= v <= a + s]
    assert all(abs(abs(v - a) - sd) > 0.15 for v in xs)
    k = len(inn)
    return E(f"The dot plot shows the numbers of eggs collected on ${len(xs)}$ days. The mean is {m(a)} and the standard deviation is about {m(s)}. On how many of the days is the number within one standard deviation of the mean?",
             m(k), ws((len(xs) - k, "other-part", "These are the days outside that distance."), (len(set(inn)), "rows", "Count the dots, not the columns."), (c.get(int(a), 0), "stops-early", "These days are exactly at the mean."), (len(xs), "wrong-idea", "Some days are farther from the mean than that."), (k + 1, "arith"), (k - 1, "arith")),
             f"One standard deviation each way gives the numbers from ${n_(a)} - {n_(s)} = {n_(a - s)}$ to ${n_(a)} + {n_(s)} = {n_(a + s)}$. There are ${k}$ dots between them.",
             "Subtract the standard deviation from the mean and add it to the mean.",
             [eq("+".join(f"Piecewise((1, Abs({v}-({a})) <= {s}), (0, True))" for v in xs), k), f"Abs(sqrt({cx([v * v for v in xs])}/{len(xs)}-({a})**2)-{s}) < 0.06"], fig=dots(c, x, "Eggs", "Days"))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, "Shape and matching pictures", "The mean is pulled toward the long tail. The median stays with the bulk of the data.",
          "Connect the shape of a distribution with its mean, median and quartiles, and match two pictures of the same data.",
          "A long tail on the right puts the mean above the median. A long tail on the left puts it below. In a symmetric distribution, equal distances from the center hold equal numbers of values.")


@G_.kind("recall", 1, [("travel times", "minutes", 31, 24), ("test scores", "points", 66, 74), ("visitor ages", "years", 29, 22)])
def _(what, u, a, b):
    r = a > b
    return E(f"A histogram of some {what} has one peak and one long tail. The mean is ${a}$ {u} and the median is ${b}$ {u}. Is the long tail on the left or on the right?",
             "right" if r else "left", [("left" if r else "right", "not-pulled"), ("on both sides", "wrong-idea", "Tails of equal length on both sides would keep the mean close to the median."), ("neither side", "wrong-idea", "Without a long tail, the mean and the median would be close.")],
             f"The mean is {'greater' if r else 'less'} than the median, so a few very {'large' if r else 'small'} values pull it. The tail is on the {'right' if r else 'left'}.",
             "Which of the two measures is pulled by extreme values?", [f"{a} {'>' if r else '<'} {b}"])


@G_.kind("figure", 2, [(0, 2, (12, 9, 3, 2, 1, 1, 1, 1), Q(5, 2), (Q(3, 2), Q(5, 2), 4)), (0, 2, (1, 1, 1, 1, 2, 3, 9, 12), Q(27, 2), (12, Q(27, 2), Q(29, 2))), (20, 5, (10, 14, 6, 3, 0, 2, 2, 3), 28, (26, 28, 32))])
def _(a, w, cs, md, cand):
    n = sum(cs)
    lo = Q(sum(c * (a + i * w) for i, c in enumerate(cs)), n)
    hi = lo + w
    ok = [v for v in cand if lo <= v <= hi]
    p = [i for i in range(len(cs)) if sum(cs[:i]) < Q(n, 2) and sum(cs[:i + 1]) > Q(n, 2)][0]
    assert len(ok) == 1 and a + p * w <= md < a + (p + 1) * w
    x = ok[0]
    r = x > md
    return E(f"The histogram shows the lengths of ${n}$ phone calls, in minutes. The median is {m(md)}. The mean is one of the numbers {m(cand[0])}, {m(cand[1])} and {m(cand[2])}. What is the mean?",
             m(x), ws(*[(v, "not-pulled") for v in cand if v not in (x, md)], (md, "median-not-mean", "With one long tail, the mean and the median are different."), (a + (len(cs) * w) // 2, "midpoint", "This is the middle of the axis. Most calls are not near it.")),
             f"The long tail is on the {'right' if r else 'left'}, so it pulls the mean {'above' if r else 'below'} the median of {m(md)}. The only number that fits is {m(x)}.",
             "On which side is the long tail?", [f"{wx([a + i * w for i in range(len(cs))], cs)}/{n} <= {x}", f"{x} <= {wx([a + i * w + w for i in range(len(cs))], cs)}/{n}", f"{x} {'>' if r else '<'} {md}"],
             fig=hist(a, w, cs, "Minutes", "Calls", 1 if max(cs) < 13 else 2))


@G_.kind("figure", 3, [((4, 7, 8, 11, 14, 15, 20), (1, 3), (8, 20, 14, 4, 15), (2, 22)), ((10, 13, 15, 19, 22, 26, 30), (0, 5), (15, 22, 13, 30, 19), (8, 32)), ((2, 5, 6, 9, 12, 16, 18), (3, 6), (5, 16, 2, 12, 6), (0, 20))])
def _(s, ij, show, x):
    p, q = s[ij[0]], s[ij[1]]
    assert sorted((*show, p, q)) == list(s)
    nm = ["the least value", "the lower quartile", "", "the median", "", "the upper quartile", "the greatest value"]
    return E(f"A data set has seven numbers: {lst(show)}, $p$ and $q$, where $p < q$. Its box plot is shown. The quartiles are the second and the sixth numbers in order. Find $p$ and $q$.",
             f"$p = {p}$, $q = {q}$", [(f"$p = {a}$, $q = {b}$", t, w) for a, b, t, w in ((p, s[ij[1] - 1] + 1 if s[ij[1] - 1] + 1 != q else q - 1, "wrong-quartile", "This $q$ does not give the box plot. Compare each mark with the ordered list."), (p + 1, q, "wrong-quartile", "This $p$ does not give the box plot. Compare each mark with the ordered list."), (s[1] if ij[0] != 1 else s[0], s[5] if ij[1] != 5 else s[6], "stops-early", "Some of the marks already belong to the numbers that are given."))],
             f"The box plot shows ${s[0]}, {s[1]}, {s[3]}, {s[5]}, {s[6]}$. The marks missing from the list are {nm[ij[0]]} ${p}$ and {nm[ij[1]]} ${q}$. In order the data is {lst(s)}, which fits.",
             "Read the five marks. Which of them are not in the list?", [eq(cx(show) + f"+{p}+{q}", cx(s)), eq(mx([*show, p, q]), s[3])],
             fig=boxplots([(None, s[0], s[1], s[3], s[5], s[6])], x, 1, ("Value", "Value"))[1])


@G_.kind("figure", 2, [(10, (3, 6, 8, 5, 4, 2), 2), (10, (2, 7, 5, 9, 6, 1), 2), (5, (4, 7, 6, 8, 3, 2), 3)])
def _(w, cs, g):
    new = [sum(cs[i:i + g]) for i in range(0, 6, g)]
    seq = lambda v: "$" + ",\\ ".join(n_(x) for x in v) + "$"
    return E(f"The histogram shows the scores of some players. The same scores are shown again with intervals of width ${w * g}$, starting at $0$. Write the heights of the new bars in order.",
             seq(new), [(seq([max(cs[i:i + g]) for i in range(0, 6, g)]), "tallest", "Put the values of the old bars together. Do not keep only the tallest one."), (seq([Q(v, g) for v in new]), "not-divided", "A bar shows how many values there are, so the heights are added, not averaged."), (seq([new[0], sum(cs[:g * 2]), sum(cs)][:len(new)]), "cumulative", "Each bar counts only its own interval."), (seq([new[0] + 1, new[1] - 1, *new[2:]]), "arith")],
             f"Each new interval covers ${g}$ old ones, so add their heights: {', '.join('$' + ad(cs[i:i + g]) + ' = ' + str(sum(cs[i:i + g])) + '$' for i in range(0, 6, g))}.",
             "How many old bars fit into one new bar?", [eq(cx(cs[i * g:i * g + g]), v) for i, v in enumerate(new)], fig=hist(0, w, cs, "Score", "Players"))


@G_.kind("multi-step", 2, [("$50$ values and a center of $30$. Exactly $8$ of the values are greater than $38$. How many values are from $22$ to $38$?", 50 - 16, "50-2*8", "Since $22$ and $38$ are both $8$ away from $30$, there are also $8$ values less than $22$. This leaves $50 - 8 - 8 = 34$.", (42, "half-condition"), (16, "other-part"), (17, "arith")),
                           ("$60$ values and a center of $100$. Exactly $45$ of the values are less than $112$. How many values are between $88$ and $112$, not including these two?", 30, "60-2*(60-45)", "There are $60 - 45 = 15$ values that are $112$ or more. Since $88$ is as far from $100$ as $112$ is, $15$ values are $88$ or less. This leaves $60 - 15 - 15 = 30$.", (45, "half-condition"), (15, "other-part"), (22, "arith")),
                           ("$36$ values and a center of $5$. Exactly $10$ of the values are less than $2$. How many values are at most $8$?", 26, "36-10", "Since $2$ and $8$ are both $3$ away from $5$, there are also $10$ values greater than $8$. The other $36 - 10 = 26$ values are at most $8$.", (16, "half-condition", "The values below $2$ are at most $8$ too."), (10, "other-part"), (18, "arith"))])
def _(st, a, ch, why, *w):
    return E(f"A symmetric distribution has {st}", m(a), ws(*w), why, "How far is each number from the center? What is on the other side at the same distance?", [eq(ch, a)])


# ---------------------------------------------------------------- G
H = Part("G", 3, "Conditions on unknown values", "Write the condition as an equation or as an order, then check every case.",
         "Find the values that give a chosen mean, median or range.",
         "For a mean, write the total with the unknown in it. For a median, ask which places the unknown may take in the ordered list.")


@H.kind("reverse", 2, [((3, 8, 12, 20), "x"), ((0, 5, 9, 14), 9), ((-2, 1, 7, 10), 1)])
def _(xs, md):
    b, c = xs[1], xs[2]
    if md == "x":
        a = f"${b} \\le x \\le {c}$"
        wr = [(f"${b} < x < {c}$", "edge"), (f"$x \\ge {b}$", "half-condition"), (f"${xs[0]} \\le x \\le {xs[3]}$", "half-condition", "Two numbers must stand on each side of $x$."), (f"$x = {n_(Q(b + c) / 2)}$", "midpoint", "Many other values work too.")]
        why = f"Two numbers must be at or below $x$ and two at or above it. So $x$ lies between ${b}$ and ${c}$, and both ends work: ${b} \\le x \\le {c}$."
        ch = [eq(mx([*xs, v]), v) for v in (b, c, Q(b + c) / 2)] + [f"Ne({mx([*xs, b - 1])}, {b - 1})", f"Ne({mx([*xs, c + 1])}, {c + 1})"]
        q = "equal to $x$"
    else:
        up = md == c
        a = f"$x {'\\ge' if up else '\\le'} {md}$"
        o = xs[3] if up else xs[0]
        wr = [(f"$x {'>' if up else '<'} {md}$", "edge"), (f"$x {'\\le' if up else '\\ge'} {md}$", "sign", "Try a value on each side and find the median."), (f"$x {'\\ge' if up else '\\le'} {o}$", "half-condition", "More values than these work."), (f"$x = {md}$", "half-condition", "Other values work too.")]
        why = f"With $x$ included there are five numbers, and the middle one must be ${md}$. Two of the given numbers are {'below' if up else 'above'} ${md}$ and one is {'above' if up else 'below'} it, so $x$ must be at or {'above' if up else 'below'} ${md}$."
        d = 1 if up else -1
        ch = [eq(mx([*xs, v]), md) for v in (md, md + d, md + 50 * d)] + [f"Ne({mx([*xs, md - d])}, {md})"]
        q = f"equal to ${md}$"
    return E(f"For what values of $x$ is the median of the five numbers {lst(xs)} and $x$ {q}? Write your answer as an inequality.",
             a, wr, why, "Put the four known numbers in order. Where may $x$ stand?", ch)


@H.kind("reverse", 2, [((2, 5, 9, 12), ">", 3), ((3, 7, 8, 10, 14), ">", 2), ((20, 26, 27, 32), "<", -4)])
def _(xs, s, d):
    e = xs[-1] if s == ">" else xs[0]
    md = med([*xs, e + (100 if s == ">" else -100)])
    k = len(xs) + 1
    x = k * (md + d) - sum(xs)
    assert (x > e) if s == ">" else (x < e)
    return E(f"In the list {lst(xs)}, $x$, we know that $x {s} {e}$. The mean of the list is ${abs(d)}$ {'more' if d > 0 else 'less'} than its median. What is the value of $x$?",
             m(x), ws((md + d, "stops-early", "This is the mean of the list."), (k * md - sum(xs), "half-condition", "This makes the mean equal to the median."), (k * (md - d) - sum(xs), "sign"), (x + k, "arith"), (md, "stops-early", "This is the median.")),
             f"Since $x {s} {e}$, the median is {m(md)} whatever $x$ is. The mean must be {m(md + d)}, so the total is ${k} \\cdot {n_(md + d)} = {n_(k * (md + d))}$ and $x = {n_(k * (md + d))} - {sum(xs)} = {n_(x)}$.",
             "The place of $x$ in the list is known, so you can find the median first.", [eq(f"({cx(xs)}+({x}))/{k} - {mx([*xs, x])}", d)])


@H.kind("figure", 3, [((1, 2, 3, 4), (6, 9, 5, None), 2, "greatest"), ((1, 2, 3, 4), (7, 6, 4, None), 3, "least"), ((4, 5, 6, 7), (None, 3, 8, 4), 5, "greatest")])
def _(vs, fs, md, ask):
    ok = [k for k in range(0, 200) if med([v for v, f in zip(vs, fs) for _ in range(k if f is None else f)]) == md]
    x = max(ok) if ask == "greatest" else min(ok)
    assert max(ok) < 199 or ask == "least"
    g = lambda k: [v for v, f in zip(vs, fs) for _ in range(k if f is None else f)]
    last = fs[-1] is None
    kn = sum(f for f in fs if f)
    le, gt = sum(f for v, f in zip(vs, fs) if f and v <= md), sum(f for v, f in zip(vs, fs) if f and v > md)
    lt, ge = sum(f for v, f in zip(vs, fs) if f and v < md), sum(f for v, f in zip(vs, fs) if f and v >= md)
    why = (f"There are ${le}$ values of ${md}$ or less. For the middle value to be ${md}$, there may be at most ${le - 1}$ greater values. So ${gt} + k \\le {le - 1}$, and the greatest $k$ is ${x}$." if last and ask == "greatest" else
           f"There are ${lt}$ values less than ${md}$. For the middle value to be ${md}$, there must be at least ${lt + 1}$ values of ${md}$ or more. So ${ge} + k \\ge {lt + 1}$, and the least $k$ is ${x}$." if last else
           f"There are ${ge}$ values of ${md}$ or more. For the middle value to be ${md}$, there may be at most ${ge - 1}$ smaller values. So the greatest $k$ is ${x}$.")
    return E(f"The table shows the shoe sizes of some children. The median size is ${md}$. What is the {ask} possible value of $k$?" + table(["Size", "Children"], [[m(v), "$k$" if f is None else m(f)] for v, f in zip(vs, fs)]),
             m(x), ws((x + (1 if ask == "greatest" else -1), "edge", "Check this value: the two middle sizes are then different, so the median is not a size in the table."), (kn + x, "stops-early", "This is the number of all the children."), (kn, "stops-early", "This is the number of children that are already counted."), (le if last and ask == "greatest" else lt if last else ge, "stops-early", "This counts only one side of the middle."), (x + 3, "arith")),
             why, "Compare the number of children on each side of the median.",
             [eq(mx(g(x)), md), f"Ne({mx(g(x + (1 if ask == 'greatest' else -1)))}, {md})"])


@H.kind("multi-step", 2, [(((1, 0), (1, 4), (2, 0), (3, 1)), 10), (((1, -3), (2, 0), (1, 5), (4, -2)), 14), (((-1, 5), (1, 0), (3, 0), (1, 6), (2, 4)), 9)])
def _(ls, a):
    A_, B_ = sum(p for p, _ in ls), sum(q for _, q in ls)
    k = Q(len(ls) * a - B_, A_)
    f = lambda p, q: (f"{q} - k" if p == -1 else ("" if p == 1 else str(p)) + "k" + ("" if q == 0 else f" {'-' if q < 0 else '+'} {abs(q)}"))
    xs = [p * k + q for p, q in ls]
    md = med(xs)
    raw = Q(xs[(len(xs) - 1) // 2] + xs[len(xs) // 2]) / 2
    return E(f"The mean of the numbers {', '.join('$' + f(p, q) + '$' for p, q in ls)} is ${a}$. What is their median?",
             m(md), ws((k, "stops-early", "This is the value of $k$. Now find the numbers."), (a, "mean-not-median"), *([(raw, "unsorted")] if raw != md else []), (max(xs), "stops-early", "This is the greatest of the numbers."), (min(xs), "stops-early", "This is the least of the numbers."), (md + 1, "arith")),
             f"The total is ${A_}k {'+' if B_ >= 0 else '-'} {abs(B_)} = {len(ls) * a}$, so $k = {k}$." + f" The numbers in order are {lst(sorted(xs))}, and the median is {m(md)}." if B_ else f"The total is ${A_}k = {len(ls) * a}$, so $k = {k}$. The numbers in order are {lst(sorted(xs))}, and the median is {m(md)}.",
             "Use the mean to find $k$, then write the numbers in order.", [eq("(" + "+".join(f"({p})*({k})+({q})" for p, q in ls) + f")/{len(ls)}", a), eq(mx(xs), md)])


@H.kind("figure", 3, [(10, (2, 5, 8, 5), "least"), (10, (4, 7, 6, 3), "greatest"), (5, (3, 6, 1, 8, 2), "least")])
def _(w, cs, ask):
    n = sum(cs)
    lo = Q(sum(c * i * w for i, c in enumerate(cs)), n)
    x = lo if ask == "least" else lo + w - 1
    ends = [i * w + (0 if ask == "least" else w - 1) for i in range(len(cs))]
    return E(f"The histogram shows the scores of ${n}$ players. {EDGE} All the scores are whole numbers. What is the {ask} possible mean score?",
             m(x), ws((lo + Q(w, 2), "midpoint", "The middle of each interval gives an estimate, not the extreme case."), (lo + w if ask == "greatest" else lo + w - 1, "edge", "The right end of an interval does not belong to it." if ask == "greatest" else "This is the greatest possible mean."), (lo if ask == "greatest" else lo + w, "sign", "This uses the other ends of the intervals."), (mean(ends), "unweighted"), (x + 1, "arith")),
             f"Give every score its {ask} possible value: {lst(ends)}. The total is ${wt(ends, cs)} = {n_(x * n)}$, so the mean is ${n_(x * n)} \\div {n} = {n_(x)}$.",
             f"What is the {ask} whole number in each interval?", [eq(f"{wx(ends, cs)}/{cx(cs)}", x)], fig=hist(0, w, cs, "Score", "Players"))


@H.kind("multi-step", 3, [(5, 20, 17, 24, "greatest"), (6, 15, 17, 30, "least"), (8, 12, 10, 22, "greatest")])
def _(n, a, b, r, end):
    e = n * a - (n - 1) * b
    x = e - r if end == "greatest" else e + r
    other = "least" if end == "greatest" else "greatest"
    rest = Q((n - 1) * b - x, n - 2)
    assert min(e, x) < rest < max(e, x)
    return E(f"The mean of ${n}$ numbers is ${a}$ and their range is ${r}$. When the {end} number is removed, the mean of the others is ${b}$. What is the {other} number?",
             m(x), ws((e, "stops-early", f"This is the {end} number. Use the range next."), (e + r if end == "greatest" else e - r, "sign"), (abs(b - r), "wrong-end", "The range is measured between the least and the greatest number, not from a mean."), (a - r if a > r else a + r, "wrong-end", "The range is measured between the two ends, not from the mean."), (x + 1, "arith")),
             f"The totals are ${n} \\cdot {a} = {n * a}$ and ${n - 1} \\cdot {b} = {(n - 1) * b}$, so the {end} number is ${e}$. The {other} is ${e} {'-' if end == 'greatest' else '+'} {r} = {x}$.",
             f"Compare the two totals to find the {end} number.", [eq(f"({n}*{a}-({e}))/({n}-1)", b), eq(f"Abs(({e})-({x}))", r)])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Think about every case before you calculate.",
         "Combine conditions on the mean, the median and the spread.",
         "Decide first what the ordered list looks like. Then the mean gives an equation.")


@Z.kind("multi-step", 5, [(4, 10), (-1, 5), (6, 14)])
def _(a, b):
    xs = (2 * a - b, Q(a + b, 2), 2 * b - a)
    j = lambda *v: "$" + ",\\ ".join(n_(t) for t in v) + "$"
    return E(f"The mean of the three numbers ${a}$, ${b}$ and $x$ is equal to their median. Find all possible values of $x$.",
             j(*xs), [(j(xs[1]), "half-condition", "This is the case where $x$ is in the middle. It can also be the least or the greatest."), (j(xs[0], xs[2]), "half-condition", "The case where $x$ is in the middle is missing."), (j(xs[1], xs[2]), "half-condition", "The case where $x$ is the least is missing.")],
             f"The median is ${a}$, $x$ or ${b}$. If it is ${a}$: ${n_(a + b)} + x = {3 * a}$ and $x = {xs[0]}$. If it is $x$: ${n_(a + b)} + x = 3x$ and $x = {n_(xs[1])}$. If it is ${b}$: ${n_(a + b)} + x = {3 * b}$ and $x = {xs[2]}$. Each value fits its case.",
             "The median can be any one of the three numbers. Take the three cases.", [eq(f"(({a})+({b})+({x}))/3", mx([a, b, x])) for x in xs])


@Z.kind("multi-step", 5, [(20, 1, 5, 2), (30, 0, 10, 4), (24, 1, 5, Q(7, 2))])
def _(n, lo, hi, a):
    k = n * (Q(a) - lo) / (hi - lo)
    assert k.q == 1
    return E(f"Each of ${n}$ people gives a rating from ${lo}$ to ${hi}$. The mean rating is {m(a)}, and the standard deviation is as large as it can be. How many people give the rating ${hi}$?",
             m(k), ws((n // 2, "wrong-idea", "Half at each end would put the mean in the middle of the scale."), (n - k, "other-part", f"These people give the rating ${lo}$."), (n * Q(a) / hi, "arith", f"The people who give ${lo}$ count too. Write an equation for the total."), (k + 1, "arith"), (k - 1, "arith")),
             f"The spread is greatest when every rating is ${lo}$ or ${hi}$. If $k$ people give ${hi}$, the total is ${hi}k + {lo}({n} - k) = {n_(n * Q(a))}$, so $k = {k}$.",
             "To be as far from the mean as possible, where must all the ratings be?", [eq(f"({hi}*{k}+{lo}*({n}-{k}))/{n}", a)])


@Z.kind("reverse", 4, [(15, 20, 15, 30), (11, 48, 21, 35), (9, 6, 25, 14)])
def _(n, a, k, b):
    lo, hi = min(a, b), max(a, b)
    return E(f"A group of ${n}$ numbers has a median of ${a}$. Another group of ${k}$ numbers has a median of ${b}$. The two groups are put together, and the median of all the numbers is $m$. What is known for certain about $m$? Write it as an inequality with both ends.",
             f"${lo} \\le m \\le {hi}$", [(f"${lo} < m < {hi}$", "edge", "Many equal values can put the median exactly at an end."), (f"$m = {n_(Q(a + b) / 2)}$", "midpoint"), (f"$m \\ge {lo}$", "half-condition"), (f"$m \\le {hi}$", "half-condition")],
             f"At least half of each group is ${hi}$ or less, so at least half of all the numbers are, and $m \\le {hi}$. In the same way at least half of all the numbers are ${lo}$ or more, so $m \\ge {lo}$. Either end is possible.",
             f"What part of each group is at most ${hi}$?", [f"({(n + 1) // 2})+({(k + 1) // 2}) > ({n}+{k})/2", f"{lo} < {hi}"])


@Z.kind("multi-step", 5, [(5, 8, 10, "g"), (7, 10, 12, "g"), (5, None, 12, "m")])
def _(n, md, a, how):
    h = n // 2
    if how == "g":
        low, up = list(range(1, h + 1)), [md + i for i in range(1, h)]
        x = n * a - sum(low) - md - sum(up)
        assert x > up[-1]
        return E(f"The mean of ${n}$ different positive whole numbers is ${a}$ and their median is ${md}$. What is the greatest possible value of the greatest number?",
                 m(x), ws((n * a - h - h * md, "half-condition", "The numbers must all be different."), (x + 1, "arith"), (n * a - md, "half-condition", "The other numbers are positive too."), (n * a - sum(low) - h * md, "half-condition", "The numbers above the median must be different from it."), (x - 1, "arith")),
                 f"The total is ${n * a}$. Make the other numbers as small as possible: {lst(low)} below the median, then ${md}$, then {lst(up)}. The greatest number is ${n * a} - {sum(low) + md + sum(up)} = {x}$.",
                 "Make all the other numbers as small as the conditions allow.", [eq(f"({cx([*low, md, *up])}+{x})/{n}", a), eq(mx([*low, md, *up, x]), md)])
    x = max(v for v in range(3, 60) if 3 + 3 * v + 3 <= n * a)
    assert 3 + 3 * x + 3 == n * a
    return E(f"The mean of ${n}$ different positive whole numbers is ${a}$. What is the greatest possible value of their median?",
             m(x), ws((x + 1, "half-condition", "The numbers must all be different."), (a, "wrong-idea", "The median can be greater than the mean."), (x + 2, "stops-early", "This is the greatest of the numbers in that case."), (n * a // 3, "half-condition", "The two smallest numbers are positive too.")),
             f"The total is ${n * a}$. Make the two smallest numbers $1$ and $2$, and let the others be as close together as possible: $k$, $k + 1$, $k + 2$. Then $3 + 3k + 3 = {n * a}$, so $k = {x}$.",
             "Make the numbers below the median as small as possible.", [eq(f"(1+2+{x}+({x}+1)+({x}+2))/{n}", a), f"1+2+3*({x}+1)+3 > {n}*{a}"])


PARTS = [A, B, C, D, E_, G_, H, Z]
