# -*- coding: utf-8 -*-
"""IB AA HL · Statistics & Probability (AHL 4.13 and 4.14).

Skill: reverse a conditional probability with Bayes' theorem, find the variance
of a discrete random variable and follow it through a linear change, and work
with a continuous random variable through its density and its cumulative
distribution function.
What goes wrong: P(B | A) reported for P(A | B), a branch left out of the
denominator, E(X^2) taken as E(X)^2, Var(aX + b) = a Var(X) + b, a density read
as a probability, the median taken from the height of the curve, the mode
sought only where f' = 0, the constant lost when F is built.
Can do it: choose the right description of a random variable, set up its
equation (total 1, area one half, given mean), and join it with Bayes, counting
and the binomial distribution.
"""
import re
from itertools import permutations
from math import comb

import sympy as sp

from bank_kit import WHY, E, Part, Q, S, curve, dec, geo_fig, plane, rat, seg, table

ENGLISH = True
UNIT, PREFIX = "statistics-and-probability", "ibhl-sp"
TITLE = "Statistics & Probability (AHL)"
BLURB = ("Bayes' theorem for two and three causes, counting inside conditional probability, the variance of a discrete random variable and of $aX + b$, "
         "probability density functions, mode, median, mean and variance by integration, and cumulative distribution functions.")
MASTERY = {
    "skill": "Reverse conditional probabilities with Bayes' theorem, and find probabilities, centres and spread of discrete and continuous random variables.",
    "mistakes": [
        "Giving $P(B \\mid A)$ when $P(A \\mid B)$ is asked, or leaving a branch out of the denominator.",
        "Taking $\\mathrm{E}(X^2)$ as $[\\mathrm{E}(X)]^2$.",
        "Using $a$ instead of $a^2$ in $\\mathrm{Var}(aX + b)$, or adding $b$ to the variance.",
        "Reading the height of a density as a probability, or solving $f(m) = \\frac{1}{2}$ for the median.",
        "Looking for the mode only where $f'(x) = 0$ and forgetting the end points.",
        "Losing the constant when a density is integrated to give $F(x)$.",
    ],
    "canDo": "Set up the equation that fixes an unknown constant, find any centre or spread from $f$ or $F$, and combine these with Bayes' theorem, counting and the binomial distribution.",
}
WHY.update({
    "reversed": "That is the probability with the condition the other way round.",
    "one-branch": "The denominator needs every path that gives the observed event.",
    "joint": "That is the probability that both things happen. It still has to be divided by the probability of what was observed.",
    "denominator": "That is only the denominator, the probability of what was observed.",
    "prior": "That is the probability before anything was observed. The observation changes it.",
    "complement": "That is the probability of the other possibility.",
    "weights": "The causes are not equally likely. Each path starts with the probability of its cause.",
    "no-subtract": "That is $\\mathrm{E}(X^2)$. The square of the mean still has to be subtracted.",
    "sd-var": "The variance and the standard deviation are mixed up.",
    "not-squared": "In the variance the multiplier has to be squared.",
    "shift": "Adding a constant moves every value equally, so it does not change the spread.",
    "neg-var": "A variance or a standard deviation is never negative.",
    "one-of-two": "The equation has two solutions. One is missing.",
    "sign": "One of the signs is wrong. Put the values back into the conditions.",
    "height": "The height of the curve is not a probability. Use the area.",
    "inverse": "The equation is $k$ times the integral equals $1$. This is upside down.",
    "lower-limit": "The lower limit of the integral was left out.",
    "median-mean": "The mean, the median and the mode are different things. Read again which one is asked.",
    "swap": "The two numbers are in the wrong order.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "arith": "There is a slip in the calculation. Check it again.",
    "outside": "This value is outside the interval of possible values of $X$.",
})


# --- helpers ---------------------------------------------------------------
def L(v):
    """A value in LaTeX with ln, plus terms before minus terms."""
    v = sp.sympify(v)
    if v.is_Add:
        out = ""
        for t in sorted(v.args, key=lambda t: (t.could_extract_minus_sign(), not t.is_Rational)):
            neg = t.could_extract_minus_sign()
            out += (" - " if neg else " + ") * bool(out) + ("-" if neg and not out else "") + L(-t if neg else t)
        return out
    t = re.sub(r"^- ", "-", sp.latex(v, ln_notation=True)).replace(" \\sqrt", "\\sqrt").replace(" \\pi", "\\pi")
    t = re.sub(r"(?<![A-Za-z\\])e(?![A-Za-z])", r"\\mathrm{e}", t)
    t = re.sub(r"\\ln\{\\left\((\d+) \\right\)\}", r"\\ln \1", t)
    return re.sub(r"\\ln\{\\left\((.+?) \\right\)\}", r"\\ln\\left(\1\\right)", t)


def m(v):
    return f"${L(v)}$"


def d(v):
    """A decimal as a decimal, anything endless as a fraction."""
    v = Q(v)
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return dec(v) if q == 1 else rat(v)


def md(v):
    return f"${d(v)}$"


def s3(v, key=False):
    """Correct to 3 significant figures; an answer too close to a rounding edge is refused."""
    v = float(v)
    k = 2 - sp.floor(sp.log(abs(v), 10))
    k = int(k)
    t = abs(v) * 10**k
    assert not key or 0.03 < abs(t % 1 - .5), ("rounding edge", v)
    return f"{v:.{max(k, 0)}f}"


def m3(v):
    return f"${s3(v)}$"


def N(st, key, wrong, why, hint, check, fig=None, f=m):
    """A numerical answer: wrong values that print like the key are dropped; f prints the numbers."""
    if f is m3:
        assert not s3(key, True).endswith("0"), ("last figure is 0", key)
    seen, out = {f(key)}, []
    for w in wrong:
        if w is None:
            continue
        t = w[0] if isinstance(w[0], str) else f(w[0])
        if t not in seen and (isinstance(w[0], str) or abs(float(w[0]) - float(key)) > 1e-9):
            seen.add(t)
            out.append((t, *w[1:]))
    return E(st, f(key), out, why, hint, check, fig)


def same(a, b):
    return f"Eq(simplify(({a})-({b})), 0)"


def near(a, b):
    """a is b rounded to 3 significant figures: b is the printed text."""
    n = len(b.split(".")[1]) if "." in b else 0
    return f"Abs(N({a}) - {S(Q(b))}) < {S(Q(1, 2 * 10**n))}"


def I(f, a, b):
    return f"integrate({f}, (x, {a}, {b}))"


def pdf(t, dom, v="X", x="x"):
    return f"The continuous random variable ${v}$ has probability density function $f({x}) = {t}$ for ${dom}$, and $f({x}) = 0$ otherwise."


def cdf(t, a, b):
    return f"The continuous random variable $X$ has cumulative distribution function $F(x) = {t}$ for ${a} \\le x \\le {b}$, with $F(x) = 0$ for $x < {a}$ and $F(x) = 1$ for $x > {b}$."


def pairs(*v):
    return "$(" + ",\\ ".join(L(x) for x in v) + ")$"


def lst(*v):
    return "$" + ",\\ ".join(L(x) for x in v) + "$"


def tree(first, after, names=("A", "A′"), ends=("B", "B′")):
    pts, objs, lab = {"t": (0, 0)}, [], {}
    for i, y in ((0, 3.4), (1, -3.4)):
        k = f"n{i}"
        pts[k], lab[k] = (7, y), names[i]
        objs.append(seg("t", k, first[i]))
        for j, z in ((0, 1.6), (1, -1.6)):
            e = f"e{i}{j}"
            pts[e], lab[e] = (14, y + z), ends[j]
            objs.append(seg(k, e, after[i][j]))
    f = geo_fig(pts, objs, show=[p for p in pts if p != "t"], height=230)
    for p in f["geo"]["points"]:
        p["label"] = lab.get(p["id"], "")
    return f


def graph(paths, x, y, ys, xs=1, yl="f(x)", xl="x", **kw):
    return plane(x=x, y=y, xStep=xs, yStep=ys, data=True, xLabel=xl, yLabel=yl, paths=[[(float(a), float(b)) for a, b in p] for p in paths], **kw)


def at(path, x):
    """The height of a broken line."""
    for (a, u), (b, v) in zip(path, path[1:]):
        if a <= x <= b:
            return Q(u) + (Q(v) - Q(u)) * Q(x - a) / (b - a)


def area(path, lo, hi):
    xs = [lo] + [p[0] for p in path if lo < p[0] < hi] + [hi]
    return sum(Q(b - a) * (at(path, a) + at(path, b)) / 2 for a, b in zip(xs, xs[1:]))


x = sp.Symbol("x")
rt, ln, e, pi = sp.sqrt, sp.log, sp.E, sp.pi


# ---------------------------------------------------------------- A
A = Part("A", 1, "Bayes' theorem with two causes", "Put the cause on the first branches and what was observed on the second branches.",
         "Reverse a conditional probability when there are two possible causes.",
         "$P(A \\mid B) = \\frac{P(A)P(B \\mid A)}{P(A)P(B \\mid A) + P(A')P(B \\mid A')}$: the path you want over all the paths that give $B$.")


@A.kind("figure", 1, [(Q(3, 10), Q(4, 10), Q(2, 10), 0), (Q(6, 10), Q(5, 10), Q(1, 10), 0), (Q(2, 10), Q(9, 10), Q(4, 10), 1)])
def _(p, u, v, w):
    j = [p * u, (1 - p) * v]
    t = sum(j)
    k, c = j[w] / t, "A'" if w else "A"
    return N(f"The tree diagram shows the events $A$ and $B$. Find $P({c} \\mid B)$ as a fraction in its simplest form.", k,
             [([u, v][w], "reversed"), (j[w], "joint"), (t, "denominator"), (1 - k, "complement")],
             f"The path you want has probability ${d([p, 1 - p][w])} \\cdot {d([u, v][w])} = {d(j[w])}$. All paths to $B$ give $P(B) = {d(j[0])} + {d(j[1])} = {d(t)}$. So $P({c} \\mid B) = \\frac{{{d(j[w])}}}{{{d(t)}}} = {rat(k)}$.",
             "Which two paths end at $B$?", [f"Eq({S([p, 1 - p][w])}*{S([u, v][w])}/({S(p)}*{S(u)}+(1-{S(p)})*{S(v)}), {S(k)})"],
             tree((d(p), d(1 - p)), ((d(u), d(1 - u)), (d(v), d(1 - v)))))


@A.kind("stripped-drill", 1, [
    ("It rains on $25\\%$ of days. A train is late with probability $0.4$ on a rainy day and $0.12$ on a dry day.", "it rained given that the train is late", Q(1, 4), Q(2, 5), Q(3, 25)),
    ("Machine $A$ packs $55\\%$ of all parcels and machine $B$ packs the rest. Parcels are damaged with probability $0.02$ on machine $A$ and $0.06$ on machine $B$.", "machine $A$ packed a parcel given that it is damaged", Q(11, 20), Q(1, 50), Q(3, 50)),
    ("A gardener takes $70\\%$ of her seeds from an old packet and the rest from a new one. A seed grows with probability $0.6$ if it is old and $0.9$ if it is new.", "a seed is old given that it grows", Q(7, 10), Q(3, 5), Q(9, 10))])
def _(st, what, p, u, v):
    k = p * u + (1 - p) * v
    return N(f"{st} You want the probability that {what}. Find only the denominator in Bayes' theorem, as a decimal.", k,
             [(p * u, "one-branch"), ((u + v) / 2, "weights"), (u + v, "arith", "These two probabilities belong to different conditions, so they cannot simply be added."), (p * u / k, "stops-early", "That is the finished answer. Only its denominator is asked.") if (p * u / k).q in (2, 5, 10) else ((1 - p) * v, "one-branch")],
             f"The denominator is the total probability of what was observed: ${d(p)} \\cdot {d(u)} + {d(1 - p)} \\cdot {d(v)} = {d(p * u)} + {d((1 - p) * v)} = {d(k)}$.",
             "Add the probabilities of both ways to observe this.", [f"Eq({S(p)}*{S(u)}+(1-{S(p)})*{S(v)}, {S(k)})"], f=md)


@A.kind("direct", 2, [
    ("At an airport, $20\\%$ of bags contain a metal object. A scanner sounds for $90\\%$ of the bags with metal and for $4\\%$ of the bags without metal.", "The scanner does not sound for a bag. Find the probability that the bag contains a metal object", Q(20, 100), Q(9, 10), Q(4, 100), "the scanner sounds"),
    ("Of all messages sent to an office, $40\\%$ are spam. A filter blocks $95\\%$ of the spam and $2\\%$ of the other messages.", "A message is not blocked. Find the probability that it is spam", Q(4, 10), Q(95, 100), Q(2, 100), "the message is blocked"),
    ("On a farm, $70\\%$ of the melons are ripe. A sensor accepts $88\\%$ of the ripe melons and $15\\%$ of the melons that are not ripe.", "A melon is not accepted. Find the probability that it is ripe", Q(7, 10), Q(88, 100), Q(15, 100), "the melon is accepted")])
def _(st, ask, p, u, v, ev):
    a, b = p * (1 - u), (1 - p) * (1 - v)
    k = a / (a + b)
    return N(f"{st} {ask}, correct to 3 significant figures.", k,
             [(p * u / (p * u + (1 - p) * v), "arith", f"This is the answer for the case where {ev}. Here it did not happen."), (1 - u, "reversed"), (a, "joint"), (1 - k, "complement")],
             f"The path you want: ${d(p)} \\cdot {d(1 - u)} = {d(a)}$. The other path: ${d(1 - p)} \\cdot {d(1 - v)} = {d(b)}$. The probability is $\\frac{{{d(a)}}}{{{d(a + b)}}} \\approx {s3(k)}$.",
             "The observed event is the one that did not happen. Use the probabilities of its complement on both branches.", [near(f"{S(p)}*(1-{S(u)})/({S(p)}*(1-{S(u)})+(1-{S(p)})*(1-{S(v)}))", s3(k))], f=m3)


@A.kind("figure", 2, [(Q(6, 10), Q(2, 10)), (Q(3, 10), Q(5, 10)), (Q(8, 10), Q(4, 10))])
def _(u, v):
    p = sp.Symbol("p")

    def fr(a, b, c):
        """(ap + b... ) a p over b + c p, whole numbers."""
        g = sp.ilcm(Q(a).q, Q(b).q, Q(c).q)
        a, b, c = [int(z * g) for z in (a, b, c)]
        h = sp.igcd(a, b, c)
        a, b, c = a // h, b // h, c // h
        t = f"{'' if a == 1 else a}p"
        q = f"{b} {'+' if c > 0 else '-'} {'' if abs(c) == 1 else abs(c)}p" if b else f"{c}p"
        return f"$\\frac{{{t}}}{{{q}}}$"
    k = fr(u, v, u - v)
    g = u - v
    rest = f"${rat((1 - u) / (1 - v))}$"
    return E("In the tree diagram $P(A) = p$. Find $P(A \\mid B)$ in terms of $p$, as a single fraction in its simplest form.", k,
             [(fr(u, v, u), "one-branch", "The second path starts with $1 - p$, not with $1$."), (f"${d(u)}p$", "joint"), (f"${d(v)} {'+' if g > 0 else '-'} {d(abs(g))}p$", "denominator"), (rest, "arith")],
             f"$P(A \\cap B) = {d(u)}p$ and $P(B) = {d(u)}p + {d(v)}(1 - p) = {d(v)} {'+' if g > 0 else '-'} {d(abs(g))}p$. Dividing and simplifying gives {k}.",
             "Write both paths to $B$ in terms of $p$.", [same(f"{S(u)}*p/({S(u)}*p+{S(v)}*(1-p))", sp.sstr(sp.simplify(u * p / (v + g * p))))],
             tree(("p", "1 − p"), ((d(u), d(1 - u)), (d(v), d(1 - v)))))


@A.kind("find-the-mistake", 2, [
    ("A test for a plant disease is positive for $90\\%$ of the plants that have it and for $8\\%$ of the plants that do not. In a large nursery $3\\%$ of the plants have the disease.", "A plant tests positive. Lena says that it has the disease with probability $0.9$.", Q(3, 100), Q(9, 10), Q(8, 100)),
    ("A bank program marks $98\\%$ of the false payments and $1\\%$ of the real ones. Only $0.4\\%$ of all payments are false.", "A payment is marked. Marco says that it is false with probability $0.98$.", Q(4, 1000), Q(98, 100), Q(1, 100)),
    ("A camera program reports an owl for $92\\%$ of the photos with an owl and for $6\\%$ of the photos without one. There is an owl in $5\\%$ of the photos.", "The program reports an owl. Yuna says that there is one in the photo with probability $0.92$.", Q(5, 100), Q(92, 100), Q(6, 100))])
def _(st, say, p, u, v):
    a, b = p * u, (1 - p) * v
    k = a / (a + b)
    return N(f"{st} {say} Find the correct probability, to 3 significant figures.", k,
             [(u, "reversed"), (a, "joint"), (1 - k, "complement"), (u / (u + v), "weights")],
             f"The number ${d(u)}$ has the condition the wrong way round. The two paths have probabilities ${d(p)} \\cdot {d(u)} = {d(a)}$ and ${d(1 - p)} \\cdot {d(v)} = {d(b)}$, so the answer is $\\frac{{{d(a)}}}{{{d(a + b)}}} \\approx {s3(k)}$. The case is rare, so many reports are false.",
             "How often is there a report although there is nothing to find?", [near(f"{S(p)}*{S(u)}/({S(p)}*{S(u)}+(1-{S(p)})*{S(v)})", s3(k))], f=m3)


@A.kind("multi-step", 3, [((3, 2), (4, 1), ("white", "black"), 0), ((2, 4), (3, 3), ("red", "green"), 0), ((5, 1), (2, 5), ("blue", "yellow"), 1)])
def _(a, b, c, w):
    # one ball moves from box A to box B; then a ball of colour c[0] is drawn from B
    n, M = sum(a), sum(b) + 1
    j = [Q(a[0], n) * Q(b[0] + 1, M), Q(a[1], n) * Q(b[0], M)]
    k = j[w] / sum(j)
    return N(f"The table shows the balls in two boxes.{table(['Box', '$A$', '$B$'], [[c[i].capitalize(), f'${a[i]}$', f'${b[i]}$'] for i in (0, 1)])}One ball is moved at random from box $A$ to box $B$. Then a ball is taken at random from box $B$, and it is {c[0]}. Find the probability that the moved ball was {c[w]}, as a fraction.", k,
             [(Q(a[w], n), "prior"), (Q(b[0] + 1 - w, M), "reversed"), (j[w], "joint"), (sum(j), "denominator"), (1 - k, "complement")],
             f"After the move box $B$ has ${M}$ balls. Moved {c[0]}, then {c[0]}: $\\frac{{{a[0]}}}{{{n}}} \\cdot \\frac{{{b[0] + 1}}}{{{M}}} = \\frac{{{a[0] * (b[0] + 1)}}}{{{n * M}}}$. Moved {c[1]}, then {c[0]}: $\\frac{{{a[1]}}}{{{n}}} \\cdot \\frac{{{b[0]}}}{{{M}}} = \\frac{{{a[1] * b[0]}}}{{{n * M}}}$. The probability is $\\frac{{{[a[0] * (b[0] + 1), a[1] * b[0]][w]}}}{{{a[0] * (b[0] + 1)} + {a[1] * b[0]}}} = {rat(k)}$.",
             "The colour of the moved ball is the cause. How many balls of each colour are in box $B$ in each case?", [f"Eq(Rational({[a[0] * (b[0] + 1), a[1] * b[0]][w]}, {n * M})/(Rational({a[0]},{n})*Rational({b[0]}+1,{M})+Rational({a[1]},{n})*Rational({b[0]},{M})), {S(k)})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, "Three causes, unknown causes and counting", "List every cause with its probability. Count to find how likely the observation is for each cause.",
         "Use Bayes' theorem with three causes, work back to an unknown probability, and count outcomes inside a condition.",
         "One path on top, all the paths with the observation below. Use $\\binom{n}{r}$ when several objects are taken together.")


@B.kind("direct", 1, [
    ("Three farms supply a shop with eggs.", "Farm", ("Share of the eggs", "Cracked"), (45, 35, 20), (2, 4, 6), 2, 0, "An egg from the shop is cracked. Find the probability that it came from farm $C$"),
    ("Three taxi companies work in a town.", "Company", ("Share of the trips", "Late"), (25, 40, 35), (8, 5, 2), 1, 0, "A taxi trip was late. Find the probability that it was made by company $B$"),
    ("Three workshops make chairs for a school.", "Workshop", ("Share of the chairs", "Not stable"), (60, 25, 15), (5, 8, 12), 0, 1, "A chair is stable. Find the probability that it came from workshop $A$")])
def _(st, h, hs, sh, r, w, good, ask):
    q = [Q(100 - z if good else z, 100) for z in r]
    j = [Q(a, 100) * b for a, b in zip(sh, q)]
    t = sum(j)
    k = j[w] / t
    return N(f"{st} The table shows the share of each one, and how many of its own {hs[0].split(" the ")[1]} are {hs[1].lower()}.{table([h, *hs], [[f'${c}$', f'${a}\\%$', f'${b}\\%$'] for c, a, b in zip('ABC', sh, r)])}{ask}, correct to 3 significant figures.", k,
             [(Q(sh[w], 100), "prior"), (q[w], "reversed"), (t, "denominator"), (q[w] / sum(q), "weights"), (j[w], "joint")],
             f"The three paths have probabilities ${d(j[0])}$, ${d(j[1])}$ and ${d(j[2])}$, together ${d(t)}$. So the probability is $\\frac{{{d(j[w])}}}{{{d(t)}}} \\approx {s3(k)}$.",
             "Multiply each share by the probability of the observation for that row.", [near(f"{S(j[w])}/(" + "+".join(f"{S(Q(a, 100))}*{S(b)}" for a, b in zip(sh, q)) + ")", s3(k))], f=m3)


@B.kind("multi-step", 2, [(7, (3, 4, 5), 2, "both", 2), (8, (2, 4, 6), 2, "different", 0), (6, (3, 4, 5), 3, "both", 1)])
def _(n, rs, k_, mode, w):
    cnt = [r * (n - r) if mode == "different" else comb(r, k_) for r in rs]
    W = (3, 2, 1)
    t = sum(a * b for a, b in zip(W, cnt))
    k = Q(W[w] * cnt[w], t)
    ev = "one is red and one is blue" if mode == "different" else "both are red" if k_ == 2 else "all three are red"
    rep = [r * (n - r) if mode == "different" else r**k_ for r in rs]
    repl = Q(W[w] * rep[w], sum(a * b for a, b in zip(W, rep)))
    how = (lambda r: f"{r} \\cdot {n - r}") if mode == "different" else (lambda r: f"\\binom{{{r}}}{{{k_}}}")
    return N(f"The table shows the counters in three bags.{table(['Bag', '$A$', '$B$', '$C$'], [['Red', *[f'${z}$' for z in rs]], ['Blue', *[f'${n - z}$' for z in rs]]])}A fair die is rolled: $1$, $2$ or $3$ means bag $A$, $4$ or $5$ means bag $B$, and $6$ means bag $C$. Then ${k_}$ counters are taken together from that bag, and {ev}. Find the probability that bag ${'ABC'[w]}$ was used, as a fraction.", k,
             [(Q(cnt[w], sum(cnt)), "weights"), (Q(W[w], 6), "prior"), (repl, "arith", "The counters are taken together, so this is a choice without replacement. Use $\\binom{n}{r}$.") if repl != k else None, (Q(cnt[w], comb(n, k_)), "reversed"), (Q(W[w] * cnt[w], 6 * comb(n, k_)), "joint")],
             f"Every bag has $\\binom{{{n}}}{{{k_}}} = {comb(n, k_)}$ equally likely choices. The number of choices that fit is ${how(rs[0])} = {cnt[0]}$, ${how(rs[1])} = {cnt[1]}$ and ${how(rs[2])} = {cnt[2]}$. With the weights $3$, $2$, $1$ from the die, the probability is $\\frac{{{W[w]} \\cdot {cnt[w]}}}{{3 \\cdot {cnt[0]} + 2 \\cdot {cnt[1]} + 1 \\cdot {cnt[2]}}} = {rat(k)}$.",
             "How many choices of counters fit in each bag? The factor $\\frac{1}{6}$ and the total number of choices cancel.",
             ["Eq(" + (f"{W[w]}*{rs[w]}*({n}-{rs[w]})/(" + "+".join(f"{a}*{r}*({n}-{r})" for a, r in zip(W, rs)) if mode == "different" else f"{W[w]}*binomial({rs[w]},{k_})/(" + "+".join(f"{a}*binomial({r},{k_})" for a, r in zip(W, rs))) + f"), {S(k)})"])


@B.kind("reverse", 2, [(Q(6, 10), Q(2, 10), Q(3, 5)), (Q(4, 10), Q(1, 10), Q(6, 7)), (Q(3, 10), Q(8, 10), Q(1, 5))])
def _(u, v, r):
    f = lambda a, b: Q(r * b, a * (1 - r) + r * b)
    p = f(u, v)
    assert p * u / (p * u + (1 - p) * v) == r
    return N(f"In the tree diagram $P(A) = p$. It is given that $P(A \\mid B) = {rat(r)}$. Find the value of $p$ as a fraction.", p,
             [(1 - p, "complement", "That is $P(A')$."), (r, "prior", "That is $P(A \\mid B)$, the probability when $B$ is known. $P(A)$ is a different number."), (f(v, u), "swap", "The probabilities of $B$ on the two branches are swapped.")],
             f"$\\frac{{{d(u)}p}}{{{d(u)}p + {d(v)}(1 - p)}} = {rat(r)}$, so ${r.q} \\cdot {d(u)}p = {'' if r.p == 1 else str(r.p) + ' ' * 0}{'(' if r.p > 1 else ''}{d(u)}p + {d(v)}(1 - p){')' if r.p > 1 else ''}$. This gives $p = {rat(p)}$.",
             "Write $P(A \\mid B)$ in terms of $p$ and make it equal to the given value.", [f"Eq({S(p)}*{S(u)}/({S(p)}*{S(u)}+(1-{S(p)})*{S(v)}), {S(r)})"],
             tree(("p", "1 − p"), ((d(u), d(1 - u)), (d(v), d(1 - v)))))


@B.kind("compare", 3, [
    ("An alarm for gas leaks is tested. A leak is present in $10\\%$ of the tests, and the alarm then rings with probability $0.9$. When there is no leak, it rings with probability $q$.", "at least half of all the times when the alarm rings", "a leak is present", Q(1, 10), Q(9, 10), Q(1, 2)),
    ("In a mine, $20\\%$ of the stones contain gold. A machine picks out a stone with gold with probability $0.8$ and a stone without gold with probability $q$.", "at least $80\\%$ of the stones that are picked out", "gold is present", Q(2, 10), Q(8, 10), Q(4, 5)),
    ("Ice is on a road on $4\\%$ of mornings. A sensor then gives a warning with probability $0.96$. When there is no ice, it gives a warning with probability $q$.", "at least one third of all the mornings with a warning", "ice is present", Q(4, 100), Q(96, 100), Q(1, 3))])
def _(st, share, what, p, u, r):
    j = p * u
    q = j * (1 - r) / r / (1 - p)
    return N(f"{st} In the long run, {what} in {share}. Find the greatest possible value of $q$, as a decimal.", q,
             [(q * (1 - p), "one-branch", f"The path without the cause starts with ${d(1 - p)}$. Divide by it."), (1 - r, "reversed", "That is the greatest possible share of false reports among all the reports. But $q$ is the share of reports among the cases without the cause."), (1 - q, "complement"), (j, "joint")],
             f"The condition is $\\frac{{{d(j)}}}{{{d(j)} + {d(1 - p)}q}} \\ge {rat(r)}$. So ${d(1 - p)}q \\le {d(j * (1 - r) / r)}$ and $q \\le {d(q)}$.",
             "Write the probability of the cause, given the observation, in terms of $q$. Then solve an inequality.", [f"Eq({S(j)}/({S(j)}+{S(1 - p)}*{S(q)}), {S(r)})", f"{S(j)}/({S(j)}+{S(1 - p)}*({S(q)}+1/1000)) < {S(r)}"], f=md)


@B.kind("multi-step", 3, [(10, (2, 5, 8), "red", "blue", 0), (8, (7, 5, 2), "red", "blue", 1), (6, (1, 2, 5), "white", "black", 0)])
def _(n, rs, a, b, w):
    q = [n - r if w else r for r in rs]
    c = [a, b][w]
    s1, s2 = sum(q), sum(z * z for z in q)
    k = Q(s2, n * s1)
    return N(f"The table shows the balls in three boxes.{table(['Box', '$A$', '$B$', '$C$'], [[a.capitalize(), *[f'${r}$' for r in rs]], [b.capitalize(), *[f'${n - r}$' for r in rs]]])}One box is chosen at random. A ball taken from it is {c}. The ball is put back and a second ball is taken from the same box. Find the probability that the second ball is also {c}, as a fraction.", k,
             [(Q(s1, 3 * n), "prior", "This does not use the colour of the first ball. That colour makes some boxes more likely than others."), (Q(s2, 3 * n * n), "joint", f"That is the probability that both balls are {c}. It is given that the first one is."), (Q(max(q), s1), "stops-early", f"That is only the probability of one of the boxes, given that the first ball is {c}."), (Q(max(q), n), "arith", "The box is not known. All three boxes are possible.")],
             f"First ball {c}: $\\frac{{1}}{{3}} \\cdot \\frac{{{q[0]} + {q[1]} + {q[2]}}}{{{n}}} = {rat(Q(s1, 3 * n))}$. Both balls {c}: $\\frac{{1}}{{3}} \\cdot \\frac{{{q[0]}^2 + {q[1]}^2 + {q[2]}^2}}{{{n}^2}} = {rat(Q(s2, 3 * n * n))}$. Dividing gives ${rat(k)}$.",
             f"Divide $P(\\text{{both {c}}})$ by $P(\\text{{first {c}}})$. Each of them has three paths.", [f"Eq(({'+'.join(f'Rational({z},{n})**2' for z in q)})/({'+'.join(f'Rational({z},{n})' for z in q)}), {S(k)})"])


@B.kind("modelling", 3, [(8, 3, (Q(7, 10), Q(2, 10), Q(1, 10)), "light bulbs", 0), (10, 2, (Q(5, 10), Q(3, 10), Q(2, 10)), "glasses", 0), (12, 4, (Q(6, 10), Q(3, 10), Q(1, 10)), "batteries", 1)])
def _(n, s, p, what, w):
    c = [comb(n - i, s) for i in range(3)]
    l = [Q(z, c[0]) for z in c]
    j = [a * b for a, b in zip(p, l)]
    k = j[w] / sum(j)
    return N(f"A factory packs {what} in boxes of ${n}$. The table shows the distribution of the number of faulty {what} in a box.{table(['Number faulty', *[f'${i}$' for i in range(3)]], [['Probability', *[f'${d(z)}$' for z in p]]])}From one box ${s}$ {what} are taken at random without replacement, and none of them is faulty. Find the probability that the box had {'no faulty ' + what if w == 0 else 'exactly one faulty ' + {'batteries': 'battery'}[what]} at the start, correct to 3 significant figures.", k,
             [(p[w], "prior"), (sum(j), "denominator"), (j[w], "joint"), (p[w] * Q(n - w, n)**s / sum(p[i] * Q(n - i, n)**s for i in range(3)), "arith", f"The {what} are taken without replacement. Count the choices with $\\binom{{n}}{{r}}$.")],
             f"With $i$ faulty {what} in the box, the probability that all the chosen {what} are good is $\\binom{{{n} - i}}{{{s}}} \\div \\binom{{{n}}}{{{s}}}$: $1$, ${rat(l[1])}$ and ${rat(l[2])}$ for $i = 0, 1, 2$. So $\\frac{{{d(p[w])}{'' if w == 0 else ' \\cdot ' + rat(l[1])}}}{{{d(p[0])} + {d(p[1])} \\cdot {rat(l[1])} + {d(p[2])} \\cdot {rat(l[2])}}} \\approx {s3(k)}$.",
             "For each row of causes, count the choices that contain only good ones.", [near(f"{S(p[w])}*binomial({n - w},{s})/(" + "+".join(f"{S(p[i])}*binomial({n - i},{s})" for i in range(3)) + ")", s3(k))], f=m3)


@B.kind("recall", 3, [
    (7, 4, "even", "greater than $4000$", lambda t: t[-1] % 2 == 0, lambda t: t[0] >= 4, "The last digit is $2$, $4$ or $6$. For $2$ there are $4$ choices of the first digit, for $4$ and for $6$ there are $3$. The two middle digits can be chosen in $5 \\cdot 4$ ways."),
    (7, 3, "odd", "greater than $500$", lambda t: t[-1] % 2, lambda t: t[0] >= 5, "The last digit is $1$, $3$, $5$ or $7$. For $1$ and for $3$ there are $3$ choices of the first digit, for $5$ and for $7$ there are $2$. The middle digit can be chosen in $5$ ways."),
    (8, 4, "greater than $5000$", "a multiple of $5$", lambda t: t[0] >= 5, lambda t: t[-1] == 5, "The last digit must be $5$, so the first digit is $6$, $7$ or $8$. The two middle digits can be chosen in $6 \\cdot 5$ ways.")])
def _(n, r, g, a, G, A_, how):
    al = list(permutations(range(1, n + 1), r))
    ng, nb, na = sum(1 for t in al if G(t)), sum(1 for t in al if G(t) and A_(t)), sum(1 for t in al if A_(t))
    k = Q(nb, ng)
    return N(f"A ${r}$-digit number is made at random from the digits $1$ to ${n}$, and no digit is used twice. It is given that the number is {g}. Find the probability that it is {a}, as a fraction.", k,
             [(Q(na, len(al)), "prior", "This does not use the given information."), (Q(nb, len(al)), "joint", "That is the probability that both are true. Count only the numbers that fit the condition."), (Q(nb, na), "reversed")],
             f"There are ${ng}$ numbers that are {g}. {how} That gives ${nb}$ numbers which are also {a}. The probability is $\\frac{{{nb}}}{{{ng}}} = {rat(k)}$.",
             "Count the numbers that fit the condition. Then count those among them that fit both. Fix the digits with a condition first.", [f"Eq(Rational({nb},{len(al)})/Rational({ng},{len(al)}), {S(k)})", f"Eq(ff({n},{r}), {len(al)})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, "Variance and linear changes", "Find the mean first. Square the values, not the probabilities.",
         "Find the variance of a discrete random variable and the mean and variance of $aX + b$.",
         "$\\mathrm{Var}(X) = \\mathrm{E}(X^2) - [\\mathrm{E}(X)]^2$, $\\mathrm{E}(aX + b) = a\\mathrm{E}(X) + b$ and $\\mathrm{Var}(aX + b) = a^2\\mathrm{Var}(X)$.")


def mom(xs, ps, k=1):
    return sum(Q(a)**k * Q(b) for a, b in zip(xs, ps))


def T(*v):
    return [Q(a, 10) for a in v]


def dist(xs, ps, f=d):
    return table(["$x$", *[f"${a}$" for a in xs]], [["$P(X = x)$", *[f"${p if isinstance(p, str) else f(p)}$" for p in ps]]])


@C.kind("figure", 1, [((0, 1, 2, 3), T(1, 4, 3, 2)), ((-1, 0, 1, 2), T(2, 3, 1, 4)), ((2, 4, 6, 8), T(4, 3, 2, 1))])
def _(xs, ps):
    u, v = mom(xs, ps), mom(xs, ps, 2)
    k = v - u * u
    return N("The bar chart shows the probability distribution of the discrete random variable $X$. The probabilities are in per cent. Find $\\mathrm{Var}(X)$.", k,
             [(v, "no-subtract"), (v - u, "arith", "The square of the mean has to be subtracted, not the mean."), (u, "stops-early", "That is the mean."), (rt(k) if rt(k).is_Rational else 10**6, "sd-var"), (sum(Q(a) * b**2 for a, b in zip(xs, ps)), "arith", "The values are squared, not the probabilities.")],
             f"$\\mathrm{{E}}(X) = {d(u)}$ and $\\mathrm{{E}}(X^2) = {' + '.join(f'{f'({a})' if a < 0 else a}^2 \\cdot {d(b)}' for a, b in zip(xs, ps))} = {d(v)}$. So $\\mathrm{{Var}}(X) = {d(v)} - {d(u)}^2 = {d(k)}$.",
             "Read the four probabilities and write them as decimals. Find $\\mathrm{E}(X)$ and $\\mathrm{E}(X^2)$.", ["Eq(" + "+".join(f"({a})**2*{S(b)}" for a, b in zip(xs, ps)) + "-(" + "+".join(f"({a})*{S(b)}" for a, b in zip(xs, ps)) + f")**2, {S(k)})"],
             {"mode": "barChart", "barChart": {"categories": [{"label": str(a).replace("-", "−"), "value": int(100 * b)} for a, b in zip(xs, ps)], "max": 50, "step": 10, "unit": "P(X = x), in %"}}, f=md)


@C.kind("find-the-mistake", 1, [("Omar", 4, Q(3, 2)), ("Ines", -3, 2), ("Jakub", 6, Q(1, 2))])
def _(who, u, s):
    k = u * u + s * s
    return N(f"A random variable $X$ has mean ${u}$ and standard deviation ${d(s)}$. {who} writes $\\mathrm{{E}}(X^2) = {f'({u})' if u < 0 else u}^2 = {u * u}$. Find the correct value of $\\mathrm{{E}}(X^2)$.", k,
             [(u * u, "arith", "That is $[\\mathrm{E}(X)]^2$. The two would be equal only if the variance were $0$."), (u * u + s, "sd-var", "The standard deviation has to be squared to give the variance."), (u * u - s * s, "sign", "The variance is $\\mathrm{E}(X^2)$ minus the square of the mean, so $\\mathrm{E}(X^2)$ is the larger one."), (s * s, "stops-early", "That is the variance.")],
             f"$\\mathrm{{Var}}(X) = \\mathrm{{E}}(X^2) - [\\mathrm{{E}}(X)]^2$, so $\\mathrm{{E}}(X^2) = {d(s)}^2 + {f'({u})' if u < 0 else u}^2 = {d(k)}$.",
             "Which formula connects $\\mathrm{E}(X^2)$, the mean and the variance?", [f"Eq({S(k)}-({u})**2, {S(s)}**2)"], f=md)


@C.kind("direct", 1, [(5, 4, -3, 12, "12 - 3X"), (-2, 9, Q(1, 3), Q(8, 3), "\\frac{X + 8}{3}"), (10, 6, Q(-1, 2), 5, "5 - \\frac{X}{2}")])
def _(u, v, a, b, t):
    M, V = a * u + b, a * a * v
    k = pairs(M, V)
    return E(f"A random variable $X$ has $\\mathrm{{E}}(X) = {u}$ and $\\mathrm{{Var}}(X) = {v}$. The random variable $Y$ is given by $Y = {t}$. Find the mean and the variance of $Y$. Write your answer as (mean, variance).", k,
             [(pairs(M, abs(a) * v), "not-squared"), (pairs(M, V + b), "shift"), (pairs(a * u, V), "arith", "The constant also moves the mean."), (pairs(M, a * v), "neg-var") if a < 0 else (pairs(V, M), "swap")],
             f"In the form $aX + b$: $a = {rat(a)}$ and $b = {rat(b)}$. The mean is ${rat(a)} \\cdot {f'({u})' if u < 0 else u} + {rat(b)} = {rat(M)}$. The variance is $\\left({rat(a)}\\right)^2 \\cdot {v} = {rat(V)}$.",
             "Write $Y$ as $aX + b$. What does each of the two numbers do to the mean and to the variance?", [f"Eq({S(a)}*({u})+{S(b)}, {S(M)})", f"Eq({S(a)}**2*{v}, {S(V)})"])


@C.kind("reverse", 2, [(8, 4, 10, 6), (50, 10, 20, 5), (-3, 2, 5, 8)])
def _(u, s, U, T_):
    r = Q(T_, s)
    a, b = -r, U + r * u
    return E(f"The random variables $X$ and $Y$ are connected by $Y = aX + b$, where $a < 0$.{table(['', 'Mean', 'Standard deviation'], [['$X$', f'${u}$', f'${s}$'], ['$Y$', f'${U}$', f'${T_}$']])}Find $a$ and $b$. Write your answer as $(a,\\ b)$.", pairs(a, b),
             [(pairs(r, U - r * u), "sign", "This fits the table, but $a$ has to be negative."), (pairs(-r * r, U + r * r * u), "not-squared", "The standard deviation is multiplied by $|a|$, not by $a^2$."), (pairs(a, U - r * u), "sign", "The value of $a$ is right, but with this $b$ the mean of $Y$ does not fit the table."), (pairs(b, a), "swap")],
             f"The standard deviation is multiplied by $|a|$, so $|a| = \\frac{{{T_}}}{{{s}}} = {rat(r)}$ and $a = {rat(a)}$. The mean gives ${U} = {rat(a)} \\cdot {f'({u})' if u < 0 else u} + b$, so $b = {rat(b)}$.",
             "The constant $b$ does not change the standard deviation. So find $a$ first.", [f"Eq({S(a)}*({u})+{S(b)}, {U})", f"Eq(sqrt({S(a)}**2*{s}**2), {T_})"])


@C.kind("modelling", 2, [
    ("A quiz has $40$ questions with $4$ options each. Ravi guesses every answer. He gets $3$ points for a correct answer and loses $1$ point for a wrong one.", "Ravi’s total score", 40, Q(1, 4), 3, 1, "correct answers"),
    ("A robot throws $25$ balls at a hoop, and each throw goes in with probability $0.2$, independently. It gets $5$ points for each ball that goes in and loses $1$ point for each miss.", "the total score", 25, Q(1, 5), 5, 1, "balls that go in"),
    ("A drone tries to land $50$ times, and each landing is safe with probability $0.4$, independently. It gets $2$ points for each safe landing and loses $1$ point for each other one.", "the total score", 50, Q(2, 5), 2, 1, "safe landings")])
def _(st, what, n, p, a, b, cnt):
    v = n * p * (1 - p)
    k = (a + b)**2 * v
    return N(f"{st} Find the variance of {what}.", k,
             [(a * a * v, "arith", f"One more success changes the score by ${a + b}$ points, not by ${a}$. A miss that does not happen also counts."), ((a + b) * v, "not-squared"), (v, "stops-early", f"That is the variance of the number of {cnt}."), ((a - b)**2 * v, "sign")],
             f"Let $X$ be the number of {cnt}: $X \\sim \\mathrm{{B}}({n},\\ {d(p)})$ and $\\mathrm{{Var}}(X) = {n} \\cdot {d(p)} \\cdot {d(1 - p)} = {d(v)}$. The score is ${a}X - ({n} - X) = {a + b}X - {n}$. Its variance is ${a + b}^2 \\cdot {d(v)} = {d(k)}$.",
             f"Write the score in terms of the number $X$ of {cnt}.", [f"Eq((({a})-(-{b}))**2*{n}*{S(p)}*(1-{S(p)}), {S(k)})"], f=md)


@C.kind("reverse", 3, [((0, 2), (Q(1, 4), Q(1, 4), Q(1, 2)), 4), ((1, 3), (Q(1, 3),) * 3, 6), ((-1, 2), (Q(2, 5), Q(1, 5), Q(2, 5)), 5)])
def _(xs, ps, k1):
    K = sp.Symbol("k")
    u = xs[0] * ps[0] + xs[1] * ps[1] + K * ps[2]
    V = xs[0]**2 * ps[0] + xs[1]**2 * ps[1] + K**2 * ps[2] - u**2
    v = V.subs(K, k1)
    r = sorted(sp.solve(V - v, K))
    assert len(r) == 2 and k1 in r
    lo, hi = r
    ex = sp.expand(sp.expand(V - v) / sp.Poly(sp.expand(V), K).LC())
    return E(f"The table shows the distribution of the random variable $X$, where $k$ is a constant.{dist((*xs, 'k'), ps, rat)}It is given that $\\mathrm{{Var}}(X) = {rat(v)}$. Find both possible values of $k$. Write the smaller one first.", lst(lo, hi),
             [(m(hi), "one-of-two"), (lst(u.subs(K, lo), u.subs(K, hi)), "stops-early", "These are the two possible means, not the values of $k$."), (m(lo), "one-of-two"), (lst(-hi, -lo) if -hi != lo else m(hi * hi), "sign")],
             f"$\\mathrm{{E}}(X) = {sp.latex(sp.nsimplify(u))}$ and $\\mathrm{{E}}(X^2) = {sp.latex(sp.nsimplify(xs[0]**2 * ps[0] + xs[1]**2 * ps[1] + K**2 * ps[2]))}$. Putting these into $\\mathrm{{E}}(X^2) - [\\mathrm{{E}}(X)]^2 = {rat(v)}$ and simplifying gives ${sp.latex(ex)} = 0$, so $k = {lo}$ or $k = {hi}$.",
             "Write $\\mathrm{E}(X)$ and $\\mathrm{E}(X^2)$ in terms of $k$.", [f"Eq({S(ps[0])}*({xs[0]})**2+{S(ps[1])}*({xs[1]})**2+{S(ps[2])}*({z})**2-({S(ps[0])}*({xs[0]})+{S(ps[1])}*({xs[1]})+{S(ps[2])}*({z}))**2, {S(v)})" for z in r])


@C.kind("multi-step", 3, [(1, 3, Q(1, 3)), (1, 4, Q(1, 2)), (3, 4, Q(1, 4))])
def _(a, b, q):
    # values 0, a, b with p, q, 1 - q - p; Var = E2 - E^2 is greatest when E = b/2
    p = (a * q + b * (1 - q) - Q(b, 2)) / b
    r = 1 - q
    P_ = sp.Symbol("p")
    u = a * q + b * (r - P_)
    V = sp.expand(a * a * q + b * b * (r - P_) - u**2)
    assert 0 < p < r
    return N(f"The table shows the distribution of the random variable $X$.{dist((0, a, b), ('p', q, f'{rat(r)} - p'), rat)}Find the value of $p$ for which $\\mathrm{{Var}}(X)$ is greatest.", p,
             [(r / 2, "arith", f"This makes the two outer probabilities equal. The value ${a}$ is not in the middle of $0$ and ${b}$, so it does not give the greatest variance."), (r - p, "complement", f"That is $P(X = {b})$."), (Q(b, 2), "stops-early", "That is the mean of $X$ when the variance is greatest."), (0, "arith", "This makes $\\mathrm{E}(X^2)$ greatest, but the mean also changes with $p$.")],
             f"$\\mathrm{{E}}(X) = {rat(a * q + b * r)} - {b}p$ and $\\mathrm{{E}}(X^2) = {rat(a * a * q + b * b * r)} - {b * b}p$, so $\\mathrm{{Var}}(X) = {sp.latex(V)}$. The derivative is ${rat(V.coeff(P_, 1))} - {2 * b * b}p$. It is zero at $p = {rat(p)}$, and the parabola opens downwards.",
             "Write the variance as a quadratic function of $p$ and find its greatest value.", [f"Eq(solve(diff({b * b}*({S(r)}-p)+{a * a}*{S(q)}-({b}*({S(r)}-p)+{a}*{S(q)})**2, p), p)[0], {S(p)})"])


@C.kind("explain", 3, [((0, 1, 2, 5), T(1, 5, 2, 2), 1), ((-4, 0, 1, 3), T(2, 2, 2, 4), 1), ((1, 2, 4, 10), T(4, 3, 2, 1), 2)])
def _(xs, ps, med):
    u = mom(xs, ps)
    mo = xs[ps.index(max(ps))]
    assert sum(p for z, p in zip(xs, ps) if z < med) < Q(1, 2) < sum(p for z, p in zip(xs, ps) if z <= med)
    return N(f"The table shows the distribution of the random variable $X$.{dist(xs, ps)}Find the value of the constant $c$ for which $\\mathrm{{E}}\\left((X - c)^2\\right)$ is least.", u,
             [(med, "median-mean", "That is the median. Expand the square before you decide."), (mo, "median-mean", "That is the most likely value. Values that are far away also count."), (Q(xs[0] + xs[-1], 2), "arith", "That is halfway between the least and the greatest value. The probabilities also count."), (Q(sum(xs), 4), "arith", "The values do not all have the same probability."), (mom(xs, ps, 2) - u * u, "stops-early", "That is the least value of the expression, not the value of $c$.")],
             f"$\\mathrm{{E}}\\left((X - c)^2\\right) = \\mathrm{{E}}(X^2) - 2c\\mathrm{{E}}(X) + c^2$. This is a quadratic in $c$ with its least value at $c = \\mathrm{{E}}(X)$. Here $\\mathrm{{E}}(X) = {d(u)}$, and the least value is the variance.",
             "Expand the square and use $\\mathrm{E}(X)$ and $\\mathrm{E}(X^2)$ as numbers.", ["Eq(solve(diff(" + "+".join(f"{S(b)}*(({a})-c)**2" for a, b in zip(xs, ps)) + f", c), c)[0], {S(u)})"], f=md)


# ---------------------------------------------------------------- D
D = Part("D", 1, "Probability density functions", "Probability is area under the graph of $f$. The whole area is $1$.",
         "Find constants and probabilities from the density of a continuous random variable.",
         "$\\int f(x)\\,dx = 1$ over the whole interval, $f(x) \\ge 0$, and $P(a \\le X \\le b) = \\int_a^b f(x)\\,dx$.")


@D.kind("figure", 1, [([(0, 0), (2, 3), (4, 3), (5, 0)], "3 + 6 + 1.5"), ([(1, 0), (3, 4), (7, 0)], "4 + 8"), ([(0, 4), (2, 1), (6, 1)], "5 + 4")])
def _(p, t):
    a = area(p, p[0][0], p[-1][0])
    h, w = max(y for _, y in p), p[-1][0] - p[0][0]
    return N(f"The graph shows the probability density function $f$ of a random variable $X$. Where no graph is drawn, $f(x) = 0$. The vertical scale is in units of a constant $k$, so the highest point is at $f(x) = {h}k$. Find the value of $k$ as a fraction.", 1 / a,
             [(a, "inverse"), (Q(1, h * w), "arith", "That uses the area of a whole rectangle. Part of it is not under the graph."), (Q(1, h), "height", "The greatest height does not have to be $1$. The area has to be $1$."), (Q(1, w), "arith", "That would be the height of a constant density. Here the height changes.")],
             f"Split the area under the graph into simple shapes from left to right: $({t})k = {d(a)}k$. The whole area is $1$, so $k = {rat(1 / a)}$.",
             "Which value must the whole area under the graph have?", ["Eq((" + "+".join(f"Rational({b[0] - c[0]}*({b[1]}+{c[1]}),2)" for c, b in zip(p, p[1:])) + f")*{S(1 / a)}, 1)"],
             graph([p], (0, 8 if p[-1][0] > 6 else 7), (0, 5), 1, yl="f(x), in units of k"))


@D.kind("figure", 2, [([(0, 0), (2, 4), (5, 0)], (2, 5), (1, 5), "X > 2", "X > 1"), ([(0, 1), (2, 1), (4, 3), (6, 1)], (4, 5), (0, 5), "X > 4", "X < 5"), ([(1, 0), (2, 4), (3, 4), (5, 0)], (4, 5), (2, 5), "X > 4", "X > 2")])
def _(p, a, b, ta, tb):
    p = [(i, Q(j, 10)) for i, j in p]
    assert area(p, p[0][0], p[-1][0]) == 1
    n, t = area(p, *a), area(p, *b)
    f = lambda q: "+".join(f"Rational({v[0] - u[0]},2)*({S(at(p, u[0]))}+{S(at(p, v[0]))})" for u, v in zip(q, q[1:]))
    cut = lambda lo, hi: [(z,) for z in [lo] + [u[0] for u in p if lo < u[0] < hi] + [hi]]
    return N(f"The graph shows the probability density function $f$ of a random variable $X$. Where no graph is drawn, $f(x) = 0$. Find $P({ta} \\mid {tb})$ as a fraction.", n / t,
             [(n, "joint", f"That is the area for both conditions together. It still has to be divided by $P({tb})$."), (t, "denominator", f"That is $P({tb})$."), (1 - n / t, "complement"), (Q(a[1] - a[0], b[1] - b[0]), "arith", "This compares only the widths. The heights are different, so compare the areas.")],
             f"The area for both conditions, from $x = {a[0]}$ to $x = {a[1]}$, is ${d(n)}$. The area for $P({tb})$ is ${d(t)}$. So the probability is $\\frac{{{d(n)}}}{{{d(t)}}} = {rat(n / t)}$.",
             "Find two areas with triangles and trapeziums. No integration is needed.", [f"Eq(({f(cut(*a))})/({f(cut(*b))}), {S(n / t)})"],
             graph([p], (0, 7), (0, .5), .1))


@D.kind("direct", 2, [
    ("\\frac{k}{x + 2}", "0 \\le x \\le 4", "1/(x+2)", 0, 4, 1 / ln(3), [(1 / ln(6), "lower-limit"), (ln(3), "inverse"), (Q(9, 2), "arith", "The integral of $\\frac{1}{x + 2}$ is a logarithm, not another fraction.")], "k\\left[\\ln(x + 2)\\right]_0^4 = k(\\ln 6 - \\ln 2) = k\\ln 3"),
    ("k\\sqrt{x}", "1 \\le x \\le 4", "sqrt(x)", 1, 4, Q(3, 14), [(Q(3, 16), "lower-limit"), (Q(14, 3), "inverse"), (Q(1, 7), "arith", "The integral of $\\sqrt{x}$ is $\\frac{2}{3}x\\sqrt{x}$. The factor $\\frac{2}{3}$ is missing."), (1, "arith")], "k\\left[\\frac{2}{3}x^{3/2}\\right]_1^4 = \\frac{2}{3}k(8 - 1) = \\frac{14}{3}k"),
    ("k\\mathrm{e}^{-2x}", "0 \\le x \\le \\ln 3", "exp(-2*x)", 0, "log(3)", Q(9, 4), [(Q(9, 8), "arith", "Integrating $\\mathrm{e}^{-2x}$ gives the factor $-\\frac{1}{2}$, which is missing."), (Q(4, 9), "inverse"), (Q(-18, 1), "lower-limit", "The lower limit does not give $0$ here, because $\\mathrm{e}^0 = 1$."), (3, "arith")], "k\\left[-\\frac{1}{2}\\mathrm{e}^{-2x}\\right]_0^{\\ln 3} = \\frac{1}{2}k\\left(1 - \\frac{1}{9}\\right) = \\frac{4}{9}k")])
def _(t, dom, s, a, b, k, w, st):
    return N(f"{pdf(t, dom)} Find the exact value of the constant $k$.", k, w,
             f"The whole area is $1$: ${st} = 1$. So $k = {L(k)}$.",
             "Integrate over the whole interval and make the result equal to $1$.", [same(f"({k})*{I(s, a, b)}", 1)])


@D.kind("reverse", 2, [
    ("\\frac{1}{x}", "2 \\le x \\le c", "1/x", 2, 2 * e, [(e, "lower-limit"), (e + 2, "arith", "$\\ln c - \\ln 2$ is the logarithm of a quotient, not of a difference."), (2 * rt(e), "median-mean", "That is the median. The whole area has to be $1$.")], "\\ln c - \\ln 2 = 1", "\\ln\\frac{c}{2} = 1"),
    ("2\\mathrm{e}^{-x}", "0 \\le x \\le c", "2*exp(-x)", 0, ln(2), [(-ln(2), "sign"), (ln(Q(4, 3)), "median-mean", "That is the median. The whole area has to be $1$."), (Q(1, 2), "stops-early", "That is the value of $\\mathrm{e}^{-c}$.")], "2 - 2\\mathrm{e}^{-c} = 1", "\\mathrm{e}^{-c} = \\frac{1}{2}"),
    ("\\frac{1}{2\\sqrt{x}}", "4 \\le x \\le c", "1/(2*sqrt(x))", 4, sp.Integer(9), [(3, "stops-early", "That is the value of $\\sqrt{c}$."), (1, "lower-limit"), (5, "arith", "$\\sqrt{c} - \\sqrt{4}$ is not $\\sqrt{c - 4}$."), (Q(25, 4), "median-mean", "That is the median. The whole area has to be $1$.")], "\\sqrt{c} - 2 = 1", "\\sqrt{c} = 3")])
def _(t, dom, s, a, c, w, e1, e2):
    return N(f"{pdf(t, dom)} Find the exact value of the constant $c$.", c, w,
             f"The whole area is $1$, so ${e1}$. This gives ${e2}$ and $c = {L(c)}$.",
             "The unknown is a limit of the integral here. The equation is still “area equals $1$”.", [same(I(s, a, c), 1)])


@D.kind("modelling", 2, [
    ("The time $T$, in minutes, of a phone call to a clinic", "\\frac{3t(8 - t)}{256}", 8, "3*x*(8-x)/256", 6, 8, 640, "calls", "last longer than $6$ minutes", .2, .05),
    ("The time $T$, in hours, that a visitor spends in a zoo", "\\frac{t^2}{72}", 6, "x**2/72", 3, 6, 240, "visitors", "stay longer than $3$ hours", .6, .1),
    ("The distance $T$, in kilometres, that a pupil lives from school", "\\frac{10 - t}{50}", 10, "(10-x)/50", 0, 4, 75, "pupils", "live less than $4$ kilometres from school", .25, .05)])
def _(st, t, w, s, a, b, n, who, ev, top, ys):
    g = sp.sympify(s)
    p = sp.integrate(g, (x, a, b))
    k = n * p
    assert k == int(k) and sp.integrate(g, (x, 0, w)) == 1
    F_ = sp.lambdify(x, g)
    pts = [(a, 0)] + [(a + (b - a) * i / 30, F_(a + (b - a) * i / 30)) for i in range(31)] + [(b, 0)]
    return N(f"{st} is modelled by the probability density function $f(t) = {t}$ for $0 \\le t \\le {w}$, and $f(t) = 0$ otherwise. The graph of $f$ is shown. Of ${n}$ {who}, how many are expected to {ev}?", k,
             [(n - k, "complement", f"That is the number of the other {who}."), (Q(n * (b - a), w), "arith", "This compares only the widths of the intervals. The density is not constant."), (p, "stops-early", "That is the probability. The expected number is asked."), (n * F_(a if a else b) if (n * g.subs(x, a if a else b)).is_Integer else n, "height")],
             f"$\\int_{{{a}}}^{{{b}}} {t}\\,dt = {rat(p)}$. The expected number is ${n} \\cdot {rat(p)} = {k}$. You can also find the integral on your calculator.",
             "Find the probability of the shaded part first.", [f"Eq({n}*{I(s, a, b)}, {k})", f"Eq({I(s, 0, w)}, 1)"],
             graph([[(w * i / 60, F_(w * i / 60)) for i in range(61)]], (0, w), (0, top), ys, yl="f(t)", xl="t", regions=[pts]))


@D.kind("explain", 2, [("1 \\le x \\le 1.25", Q(1, 4), "Kofi"), ("3 \\le x \\le 3.4", Q(2, 5), "Mila"), ("0.5 \\le x \\le 0.55", Q(1, 20), "Deniz")])
def _(dom, w, who):
    return N(f"A continuous random variable $X$ takes only values with ${dom}$. {who} says that its density $f(x)$ can never be greater than $1$. This is wrong. Many different densities are possible for $X$. Let $M$ be the greatest value of $f(x)$. Find the least possible value of $M$.", 1 / w,
             [(1, "height", "A probability is never greater than $1$, but a density can be."), (w, "inverse", "That is the width of the interval."), (2 / w, "arith", "That is the height of a triangle with area $1$. A flatter graph is lower."), (1 - w, "arith")],
             f"The area is $1$ and the interval has width ${d(w)}$. The graph is never higher than $M$, so the area is at most ${d(w)}M$. This gives ${d(w)}M \\ge 1$ and $M \\ge {d(1 / w)}$. The constant density $f(x) = {d(1 / w)}$ has $M = {d(1 / w)}$, so this is the least possible value.",
             "Which shape with area $1$ on this interval is as low as possible?", [f"Eq({S(1 / w)}*{S(w)}, 1)", f"{S(1 / w)} > 1"], f=md)


@D.kind("multi-step", 3, [(4, "a", 1), (3, "a", -1), (5, "b", 1)])
def _(w, c, g):
    k = Q(2 * g, w * w) if c == "a" else Q(2, w)
    ask = f"Find the {'greatest' if g > 0 else 'least'} possible value of ${c}$."
    bad = [(-k, "sign", "At this value the density is zero at the other end. Read again which end of the range is asked."), (k / 2, "arith", f"This uses $b = {rat(Q(1, w))}$, the height of a constant density. But $b$ changes when $a$ changes."), (Q(g, w), "height", "The height of a density does not have to be at most $1$."), (0, "arith", "Then the density is constant. It may also be sloping.")] if c == "a" else \
          [(Q(1, w), "arith", "That is the value for a constant density. It may also be falling."), (1, "height", "The height of a density does not have to be at most $1$, and here it cannot reach $1$."), (Q(2, w * w), "stops-early", "That is $-a$ for this density. The value of $b$ is asked."), (Q(4, w), "arith", "Then $f(x)$ would be negative for some values of $x$.")]
    e1 = f"{'' if w * w % 2 else ''}{rat(Q(w * w, 2))}a + {w}b = 1"
    ends = (f"$f(0) = b \\ge 0$ gives $a \\le {rat(Q(2, w * w))}$." if g > 0 else f"$f({w}) = {w}a + b \\ge 0$ gives $a \\ge {rat(Q(-2, w * w))}$.") if c == "a" else f"$f({w}) = {w}a + b \\ge 0$ with $a = {rat(Q(2, w * w))} - {rat(Q(2, w))}b$ gives ${rat(Q(2, w))} - b \\ge 0$, so $b \\le {rat(Q(2, w))}$."
    return N(f"{pdf('ax + b', f'0 \\le x \\le {w}')} {ask}", k, bad,
             f"The area gives ${e1}$. The density may not be negative at either end of the interval. {ends}",
             "There are two conditions: the area, and $f(x) \\ge 0$ at both ends of the interval.",
             [f"Eq({S(k)}*{w}**2/2 + {w}*((1-{S(k)}*{w}**2/2)/{w}), 1)", (f"Eq((1-{S(k)}*{w}**2/2)/{w}, 0)" if g > 0 else f"Eq({S(k)}*{w}+(1-{S(k)}*{w}**2/2)/{w}, 0)")] if c == "a" else [f"Eq({w}*((1-{w}*{S(k)})*2/{w}**2)+{S(k)}, 0)"])


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Mode, median, mean and variance", "Decide first which centre is asked: the highest point, half of the area, or the balance point.",
          "Find the mode, median, mean and variance of a continuous random variable, and work back from them.",
          "Mode: greatest $f(x)$, ends included. Median: area $\\frac{1}{2}$ on each side. $\\mathrm{E}(X) = \\int x f(x)\\,dx$ and $\\mathrm{Var}(X) = \\int x^2 f(x)\\,dx - [\\mathrm{E}(X)]^2$.")


@EE.kind("figure", 1, [
    (4, 8, "3*x*(8-x)/256", "P(X < 2)", 0, 2, "P(4 < X < 6)", 4, 6, "From $4$ to $6$ there is as much area as from $2$ to $4$, and half of the whole area lies left of $4$: $\\frac{1}{2} - \\frac{5}{32} = \\frac{11}{32}$."),
    (3, 6, "pi*sin(pi*x/6)/12", "P(X < 2)", 0, 2, "P(2 < X < 4)", 2, 4, "By symmetry $P(X > 4)$ is also $\\frac{1}{4}$: $1 - \\frac{1}{4} - \\frac{1}{4} = \\frac{1}{2}$."),
    (4, 8, "(4-Abs(x-4))/16", "P(X < 2)", 0, 2, "P(X < 6)", 0, 6, "By symmetry $P(X > 6)$ is also $\\frac{1}{8}$, so $P(X < 6) = 1 - \\frac{1}{8} = \\frac{7}{8}$.")])
def _(c, w, s, tg, a, b, tk, lo, hi, how):
    g = sp.sympify(s)
    J = lambda u, v: sp.nsimplify(sp.integrate(g, (x, u, v))) if "Abs" not in s else sum(sp.integrate(h, (x, max(u, q), min(v, r))) for h, q, r in ((x / 16, 0, 4), ((8 - x) / 16, 4, 8)) if max(u, q) < min(v, r))
    p, k = J(a, b), J(lo, hi)
    assert J(0, w) == 1
    f = sp.lambdify(x, g, "math")
    chk = f"{I('x/16', 0, 4)}+{I('(8-x)/16', 4, 6)}" if "Abs" in s else I(s, lo, hi)
    return N(f"The graph of the density of a random variable $X$ is symmetric about the line $x = {c}$. It is given that ${tg} = {rat(p)}$. Find ${tk}$ as a fraction.", k,
             [(p, "arith", "That is the given area at one end. Mark the area that is asked."), (1 - 2 * p, "arith", "That is the area between the two mirror points, on both sides of the line of symmetry."), (1 - p, "complement", f"That is $P(X > {b})$."), (Q(hi - lo, w), "arith", "This compares widths. The density is not constant."), (Q(1, 2) - p, "arith", "That is the area on one side of the line of symmetry only.")],
             how, f"Which area on the other side of $x = {c}$ has the same size as the given one?", [same(chk, S(Q(k)))],
             graph([[(w * i / 80, f(w * i / 80)) for i in range(81)]], (0, w), (0, .3), .1, verticals=[dict(x=c, dashed=True)]))


@EE.kind("direct", 2, [
    ("kx^2\\mathrm{e}^{-x/2}", "x \\ge 0", "x**2*exp(-x/2)", 4, [(0, "arith", "There $f(x) = 0$, which is the least value."), (2, "arith", "Differentiating $\\mathrm{e}^{-x/2}$ gives the factor $-\\frac{1}{2}$."), (6, "median-mean", "That is the mean.")], "f'(x) = kx\\mathrm{e}^{-x/2}\\left(2 - \\frac{x}{2}\\right)", "x = 0$ or $x = 4", "The density is zero at $x = 0$"),
    ("kx(12 - x^2)", "0 \\le x \\le 2\\sqrt{3}", "x*(12-x**2)", 2, [(2 * rt(3), "arith", "There $f(x) = 0$, which is the least value."), (rt(3), "arith", "That is the middle of the interval. This graph is not symmetric."), (4, "stops-early", "That is the value of $x^2$.")], "f'(x) = k(12 - 3x^2)", "x = \\pm 2", "Only $x = 2$ is in the interval"),
    ("k\\sin x\\,(1 + \\cos x)", "0 \\le x \\le \\pi", "sin(x)*(1+cos(x))", pi / 3, [(pi / 2, "arith", "That is where $\\sin x$ alone is greatest."), (pi, "arith", "There $f(x) = 0$, which is the least value."), (pi / 6, "arith", "Solve $\\cos x = \\frac{1}{2}$, not $\\sin x = \\frac{1}{2}$.")], "f'(x) = k(2\\cos^2 x + \\cos x - 1) = k(2\\cos x - 1)(\\cos x + 1)", "\\cos x = \\frac{1}{2}$ or $\\cos x = -1", "At $x = \\pi$ the density is zero")])
def _(t, dom, s, k, w, der, sol, end):
    return N(f"{pdf(t, dom)} Here $k$ is a positive constant. Find the exact value of the mode of $X$.", k, w,
             f"${der}$. This is zero when ${sol}$. {end}, so the density is greatest at $x = {L(k)}$. The value of $k$ is not needed.",
             "The mode is the value of $x$ where $f(x)$ is greatest. Differentiate.", [same(f"diff({s}, x).subs(x, {k})", 0), f"N(diff({s}, x, 2).subs(x, {k})) < 0"])


@EE.kind("find-the-mistake", 2, [("Amir", (1, -4, 7), 0, 5), ("Sofia", (1, -6, 10), 0, 4), ("Tenzin", (2, -12, 19), 1, 6)])
def _(who, q, a, b):
    f = lambda z: q[0] * z * z + q[1] * z + q[2]
    s = Q(-q[1], 2 * q[0])
    k, o = (a, b) if f(a) > f(b) else (b, a)
    t = f"k({'' if q[0] == 1 else q[0]}x^2 - {-q[1]}x + {q[2]})"
    return N(f"{pdf(t, f'{a} \\le x \\le {b}')} Here $k$ is a positive constant. {who} solves $f'(x) = 0$, finds $x = {s}$ and says that the mode is ${s}$. Find the correct mode of $X$.", k,
             [(s, "arith", "There the density is least, because this parabola opens upwards."), (o, "arith", "Compare the values of $f$ at both ends."), (f(k), "height", "That is the value of $\\frac{f(x)}{k}$ at the mode. The mode is a value of $x$."), (Q(a + b, 2), "median-mean", "That is the middle of the interval.")],
             f"The parabola opens upwards, so $x = {s}$ gives the least density. Compare the ends: $f({a}) = {f(a)}k$ and $f({b}) = {f(b)}k$. The mode is ${k}$.",
             "Is the turning point of this parabola a maximum or a minimum?", [f"Eq(Max({f(a)}, {f(b)}), ({q[0]}*x**2+({q[1]})*x+{q[2]}).subs(x, {k}))", f"({q[0]}*x**2+({q[1]})*x+{q[2]}).subs(x, {s}) < {f(o)}"])


@EE.kind("direct", 2, [
    ("\\frac{1}{x\\ln 9}", "1 \\le x \\le 9", "1/(x*log(9))", 1, sp.Integer(3), [(5, "median-mean", "That is the middle of the interval. This density is higher on the left."), (Q(9, 2), "arith", "$\\frac{1}{2}\\ln 9$ is $\\ln\\sqrt{9}$, not $\\ln\\frac{9}{2}$."), (1, "median-mean", "That is the mode.")], "\\frac{\\ln m}{\\ln 9} = \\frac{1}{2}", "\\ln m = \\frac{1}{2}\\ln 9 = \\ln 3"),
    ("\\frac{6 - x}{18}", "0 \\le x \\le 6", "(6-x)/18", 0, 6 - 3 * rt(2), [(6 + 3 * rt(2), "outside"), (3, "median-mean", "That is the middle of the interval. This density is higher on the left."), (2, "median-mean", "That is the mean.")], "\\frac{12m - m^2}{36} = \\frac{1}{2}", "m^2 - 12m + 18 = 0$ and $m = 6 \\pm 3\\sqrt{2}"),
    ("\\frac{\\mathrm{e}^x}{\\mathrm{e}^2 - 1}", "0 \\le x \\le 2", "exp(x)/(exp(2)-1)", 0, ln((e**2 + 1) / 2), [(1, "median-mean", "That is the middle of the interval. This density is higher on the right."), (ln((e**2 - 1) / 2), "lower-limit", "The lower limit gives $\\mathrm{e}^0 = 1$, which has to be subtracted."), ((e**2 + 1) / 2, "stops-early", "That is the value of $\\mathrm{e}^m$.")], "\\frac{\\mathrm{e}^m - 1}{\\mathrm{e}^2 - 1} = \\frac{1}{2}", "\\mathrm{e}^m = \\frac{\\mathrm{e}^2 + 1}{2}")])
def _(t, dom, s, a, k, w, e1, e2):
    f = lambda v: "$\\ln\\left(\\frac{\\mathrm{e}^2 + 1}{2}\\right)$" if v == ln((e**2 + 1) / 2) else "$\\ln\\left(\\frac{\\mathrm{e}^2 - 1}{2}\\right)$" if v == ln((e**2 - 1) / 2) else "$\\frac{\\mathrm{e}^2 + 1}{2}$" if v == (e**2 + 1) / 2 else m(v)
    return N(f"{pdf(t, dom)} Find the exact value of the median of $X$.", k, w,
             f"The area from ${a}$ to the median $m$ is $\\frac{{1}}{{2}}$: ${e1}$. So ${e2}$. The median is {f(k)}.",
             "Integrate from the lower end of the interval to $m$.", [f"Abs(N({I(s, a, k)}-1/2)) < 1/10**9"], f=f)


@EE.kind("multi-step", 2, [
    ("\\frac{x\\sin x}{\\pi}", "0 \\le x \\le \\pi", "x*sin(x)/pi", 0, "pi", 3.2),
    ("x\\mathrm{e}^{-x^2/2}", "x \\ge 0", "x*exp(-x**2/2)", 0, "oo", 9),
    ("\\frac{4}{\\pi(1 + x^2)}", "0 \\le x \\le 1", "4/(pi*(1+x**2))", 0, "1", 1)])
def _(t, dom, s, a, b, end):
    g, B_ = sp.sympify(s), sp.sympify(b)
    u = sp.N(sp.integrate(x * g, (x, a, B_)))
    v = sp.N(sp.integrate(x * x * g, (x, a, B_)))
    f = sp.lambdify(x, g, "math")
    n = 4000
    h, acc, med = float(end) / n, 0, None
    for i in range(n):
        acc += h * f(h * (i + .5))
        if acc >= .5 and med is None:
            med = h * (i + 1)
    mode = max((h * i for i in range(n)), key=f)
    return N(f"{pdf(t, dom)} Find $\\mathrm{{E}}(X)$, correct to 3 significant figures.", u,
             [(med, "median-mean", "That is about the median."), (round(mode, 2), "median-mean", "That is about the mode.") if mode > .01 else (u * u, "arith", "That is the square of the mean."), (v, "arith", "That is $\\mathrm{E}(X^2)$. Multiply the density by $x$ only once."), (v - u * u, "stops-early", "That is the variance.")],
             f"$\\mathrm{{E}}(X) = \\int x f(x)\\,dx$ over ${dom}$. Multiply the density by $x$ and find the integral on your calculator: $\\mathrm{{E}}(X) \\approx {s3(u)}$.",
             "Multiply the density by $x$ before you integrate.", [near(I(f"x*({s})", a, b), s3(u))], f=m3)


@EE.kind("reverse", 3, [("a + bx^2", 1, 2, Q(5, 8)), ("a + bx^2", 1, 2, Q(3, 5)), ("a + bx", 2, 1, Q(7, 6))])
def _(t, w, n, u):
    a_, b_ = sp.symbols("a b")
    F1 = a_ * w + b_ * Q(w**(n + 1), n + 1)
    F2 = a_ * Q(w * w, 2) + b_ * Q(w**(n + 2), n + 2)
    s = sp.solve([F1 - 1, F2 - u], [a_, b_])
    a, b = s[a_], s[b_]
    assert a >= 0 and b >= 0
    z = sp.solve([F1 - 1, F1.subs(b_, 0) / 1 + b_ * Q(w**(n + 1), n + 1) * 2 - 1 - u], [a_, b_])
    med = sp.solve([F1 - 1, a_ * u + b_ * Q(u**(n + 1), n + 1) - Q(1, 2)], [a_, b_])
    tx = lambda c, d_: f"{'' if c == 1 else rat(c)}a + {'' if d_ == 1 else rat(d_)}b"
    return E(f"{pdf(t, f'0 \\le x \\le {w}')} It is given that $\\mathrm{{E}}(X) = {rat(u)}$. Find the constants $a$ and $b$. Write your answer as $(a,\\ b)$.", pairs(a, b),
             [(pairs(b, a), "swap") if a != b else (pairs(Q(1, 2), 0), "arith", "This density is constant, so its mean would be $1$."), (pairs(med[a_], med[b_]), "median-mean", "Here the given number was used as the median."), (pairs(0, n + 1) if w == 1 else pairs(0, Q(1, 2)), "arith", "The area is $1$, but the mean does not fit."), (pairs(1, 0) if w == 1 else pairs(1, Q(-1, 2)), "arith", "The area is $1$, but the mean does not fit."), (pairs(-a, b), "sign")],
             f"The area gives ${tx(w, Q(w**(n + 1), n + 1))} = 1$. The mean gives ${tx(Q(w * w, 2), Q(w**(n + 2), n + 2))} = {rat(u)}$. The two equations together give $a = {rat(a)}$ and $b = {rat(b)}$.",
             "You need two equations. One comes from the area and one from the mean.", [f"Eq({I(f'{S(a)}+{S(b)}*x**{n}', 0, w)}, 1)", f"Eq({I(f'x*({S(a)}+{S(b)}*x**{n})', 0, w)}, {S(u)})"])


@EE.kind("multi-step", 3, [("\\frac{3x^2}{64}", 0, 4, "3*x**2/64"), ("\\frac{2(5 - x)}{25}", 0, 5, "2*(5-x)/25"), ("\\frac{1}{2\\sqrt{x}}", 1, 4, "1/(2*sqrt(x))")])
def _(t, a, b, s):
    g = sp.sympify(s)
    u = sp.integrate(x * g, (x, a, b))
    k = sp.integrate(g, (x, a, u))
    med = [z for z in sp.solve(sp.integrate(g, (x, a, sp.Symbol("m", positive=True))) - Q(1, 2)) if a < z < b][0]
    return N(f"{pdf(t, f'{a} \\le x \\le {b}')} Find the exact value of $P\\left(X < \\mathrm{{E}}(X)\\right)$.", k,
             [(Q(1, 2), "median-mean", "Half of the area lies below the median, not below the mean."), (u, "stops-early", "That is the mean. A probability is asked."), (1 - k, "complement"), (Q(u - a) / (b - a), "arith", "This compares widths. The density is not constant.")],
             f"$\\mathrm{{E}}(X) = \\int_{{{a}}}^{{{b}}} x f(x)\\,dx = {rat(u)}$. Then $\\int_{{{a}}}^{{{rat(u)}}} f(x)\\,dx = {L(k)}$. It is not $\\frac{{1}}{{2}}$, because the mean and the median are different here.",
             "Find the mean first. Then use it as a limit of an integral.", [same(I(f"x*({s})", a, b), S(u)), same(I(s, a, S(u)), k)])


@EE.kind("reverse", 3, [(7, 12), (0, Q(1, 3)), (Q(5, 2), Q(3, 4))])
def _(u, v):
    h = rt(3 * v)
    a, b = u - h, u + h
    return E(f"A continuous random variable $X$ has a constant density for $a \\le x \\le b$, and its density is $0$ otherwise. Its mean is ${rat(u)}$ and its variance is ${rat(v)}$. Find $a$ and $b$. Write your answer as $(a,\\ b)$.", pairs(a, b),
             [(pairs(u - 2 * h, u + 2 * h), "arith", "That interval is twice as long as it should be."), (pairs(u - v, u + v), "sd-var", "The variance is not half of the length of the interval."), (pairs(u - rt(v), u + rt(v)), "sd-var", "These points are one standard deviation from the mean. The interval is longer."), (pairs(b, a), "swap")],
             f"By symmetry the mean is in the middle, so the interval goes from ${rat(u) + ' - ' if u else '-'}h$ to ${rat(u) + ' + ' if u else ''}h$ and the density is $\\frac{{1}}{{2h}}$. Then $\\mathrm{{Var}}(X) = \\int_{{-h}}^{{h}} \\frac{{t^2}}{{2h}}\\,dt = \\frac{{h^2}}{{3}} = {rat(v)}$, so $h = {rat(h)}$. The interval is from ${rat(a)}$ to ${rat(b)}$.",
             "Where is the mean of a constant density? Measure $x$ from there.", [f"Eq({I(f'x/({S(b)}-({S(a)}))', S(a), S(b))}, {S(u)})", f"Eq({I(f'(x-({S(u)}))**2/({S(b)}-({S(a)}))', S(a), S(b))}, {S(v)})"])


# ---------------------------------------------------------------- F
FF = Part("F", 2, "Cumulative distribution functions", "$F(x)$ is the probability collected up to $x$. Integrate $f$ to get $F$, differentiate $F$ to get $f$.",
          "Build and read cumulative distribution functions, and find probabilities, medians and quartiles from them.",
          "$F(x) = P(X \\le x)$, $f(x) = F'(x)$, $P(a < X \\le b) = F(b) - F(a)$ and $F(m) = \\frac{1}{2}$.")


def cg(p, x1):
    return graph([[(0, 0)] * (p[0][0] > 0) + [(a, Q(b, 10)) for a, b in p] + [(x1, 1)]], (0, x1), (0, 1), .1 if any(b % 2 for _, b in p) else .2, yl="F(x)")


@FF.kind("figure", 1, [
    ([(0, 0), (2, 1), (4, 5), (6, 9), (8, 10)], 9, "Find $P(2 < X \\le 6)$.", Q(8, 10), [(Q(9, 10), "lower-limit", "That is $P(X \\le 6)$. The part up to $2$ has to be taken away."), (1, "sign", "The two readings were added. Subtract them."), (Q(1, 10), "arith", "That is $P(X \\le 2)$.")], "$P(2 < X \\le 6) = F(6) - F(2) = 0.9 - 0.1 = 0.8$."),
    ([(0, 0), (2, 3), (4, 8), (5, 10)], 6, "Find $P(X > 2)$.", Q(7, 10), [(Q(3, 10), "complement", "That is $P(X \\le 2)$, which is what the graph shows."), (Q(5, 10), "arith", "That is $P(2 < X \\le 4)$. Larger values also count."), (Q(8, 10), "arith", "That is $P(X \\le 4)$.")], "$P(X > 2) = 1 - F(2) = 1 - 0.3 = 0.7$."),
    ([(0, 0), (1, 2), (5, 6), (6, 8), (9, 10)], 10, "Find the value of $a$ for which $P(X > a) = 0.2$.", 6, [(1, "complement", "That is where $F(x) = 0.2$, so $P(X \\le 1) = 0.2$."), (Q(8, 10), "stops-early", "That is the value of $F(a)$. The value of $a$ is asked."), (5, "arith", "There $F(x) = 0.6$. Read the graph again.")], "$P(X > a) = 1 - F(a) = 0.2$, so $F(a) = 0.8$. The graph has this height at $x = 6$, so $a = 6$.")])
def _(p, x1, ask, k, w, why):
    g = dict(p)
    chk = [f"Eq(Rational({g[6]},10)-Rational({g[2]},10), {S(k)})"] if "6)" in ask else [f"Eq(1-Rational({g[2]},10), {S(k)})"] if "> 2" in ask else [f"Eq(1-Rational({g[6]},10), Rational(2,10))"]
    return N(f"The graph shows the cumulative distribution function $F$ of a continuous random variable $X$. {ask}", k, w, why,
             "$F(x)$ is the probability of all values up to $x$.", chk, cg(p, x1), f=md)


@FF.kind("figure", 2, [([(0, 0), (2, 2), (5, 8), (6, 10)], 7, 3), ([(1, 0), (3, 6), (7, 10)], 8, 5), ([(0, 0), (4, 2), (6, 8), (8, 10)], 9, 5)])
def _(p, x1, u):
    q = [(a, Q(b, 10)) for a, b in p]
    (a, y), (b, z) = [(s, t) for s, t in zip(q, q[1:]) if s[0] < u < t[0]][0]
    k = (z - y) / (b - a)
    Fu = at(q, u)
    return N(f"The graph shows the cumulative distribution function $F$ of a continuous random variable $X$. It is made of straight lines. Let $f$ be the probability density function of $X$. Find $f({u})$.", k,
             [(Fu, "height", f"That is $F({u})$, the probability up to ${u}$. The density is the gradient."), (z - y, "stops-early", f"That is $P({a} < X < {b})$. Divide it by the width."), (Fu / u, "arith", f"That is the gradient from the origin to the point, not the gradient at $x = {u}$."), (1 / k, "inverse", "The gradient is upside down.")],
             f"$f(x) = F'(x)$, the gradient of the graph. At $x = {u}$ the line goes from $({a},\\ {d(y)})$ to $({b},\\ {d(z)})$, so $f({u}) = \\frac{{{d(z)} - {d(y)}}}{{{b} - {a}}} = {d(k)}$.",
             "How do you get $f$ from $F$? What does this mean on the graph?", [f"Eq(({S(z)}-{S(y)})/({b}-{a}), {S(k)})"], cg(p, x1), f=lambda v: f"${d(v)}$")


@FF.kind("reverse", 2, [
    ("a - \\frac{b}{x^2}", 2, 4, "", Q(4, 3), Q(16, 3), "$F(2) = a - \\frac{b}{4} = 0$ and $F(4) = a - \\frac{b}{16} = 1$", [("a", "b"), "a-b/x**2"], [((1, 4), "arith", "Here $F(2) = 0$ is right, but $F(4)$ has to be $1$."), ((Q(4, 3), Q(-16, 3)), "sign"), ((Q(16, 3), Q(4, 3)), "swap")]),
    ("ax^2 + bx", 0, 2, " The density of $X$ is $0$ at $x = 2$.", Q(-1, 4), sp.Integer(1), "$F(2) = 4a + 2b = 1$ and $F'(2) = 4a + b = 0$", None, [((Q(1, 4), 0), "arith", "Then $F(2) = 1$ is right, but the density at $x = 2$ is not $0$."), ((1, Q(-1, 4)), "swap"), ((Q(1, 4), 1), "sign")]),
    ("a + b\\ln x", "\\mathrm{e}", "\\mathrm{e}^3", "", Q(-1, 2), Q(1, 2), "$F(\\mathrm{e}) = a + b = 0$ and $F(\\mathrm{e}^3) = a + 3b = 1$", None, [((Q(1, 2), Q(-1, 2)), "swap"), ((0, Q(1, 3)), "lower-limit", "Then $F(\\mathrm{e}^3) = 1$ is right, but $F(\\mathrm{e})$ has to be $0$."), ((Q(1, 2), Q(1, 2)), "sign")])])
def _(t, lo, hi, ex, a, b, eq, _x, w):
    chk = {"a - ": [f"Eq({S(a)}-{S(b)}/4, 0)", f"Eq({S(a)}-{S(b)}/16, 1)"], "ax^2": [f"Eq(({S(a)}*x**2+{S(b)}*x).subs(x,2), 1)", f"Eq(diff({S(a)}*x**2+{S(b)}*x, x).subs(x,2), 0)"], "a + ": [f"Eq({S(a)}+{S(b)}*log(exp(1)), 0)", f"Eq({S(a)}+{S(b)}*log(exp(3)), 1)"]}[t[:4]]
    return E(f"{cdf(t, lo, hi)}{ex} Find the constants $a$ and $b$. Write your answer as $(a,\\ b)$.", pairs(a, b),
             [(pairs(*z[0]), *z[1:]) for z in w],
             f"$F$ grows from $0$ to $1$ without a jump. So {eq}. Together these give $a = {rat(a)}$ and $b = {rat(b)}$.",
             "What are the values of $F$ at the two ends of the interval?" if not ex else "What is $F(2)$? How do you get the density from $F$?", chk)


@FF.kind("multi-step", 2, [
    ("\\frac{x^2}{36}", 0, 6, "x**2/36", 3, 3 * rt(3), "q^2 = 9$ and $q^2 = 27"),
    ("1 - \\frac{1}{x}", 1, None, "1-1/x", Q(4, 3), 4, "\\frac{1}{q} = \\frac{3}{4}$ and $\\frac{1}{q} = \\frac{1}{4}"),
    ("\\sqrt{x} - 1", 1, 4, "sqrt(x)-1", Q(25, 16), Q(49, 16), "\\sqrt{q} = \\frac{5}{4}$ and $\\sqrt{q} = \\frac{7}{4}")])
def _(t, a, b, s, q1, q3, st):
    head = cdf(t, a, b) if b else f"The continuous random variable $X$ has cumulative distribution function $F(x) = {t}$ for $x \\ge {a}$, and $F(x) = 0$ for $x < {a}$."
    g = sp.sympify(s)
    k = q3 - q1
    return N(f"{head} Find the exact value of the interquartile range of $X$.", k,
             [(q3, "stops-early", "That is the upper quartile. Subtract the lower quartile."), (Q(1, 2), "height", "That is the probability between the quartiles. The range is a difference of values of $X$."), (q1, "stops-early", "That is the lower quartile."), (sp.solve(g - Q(1, 2), x)[-1], "median-mean", "That is the median."), (q3 + q1, "sign")],
             f"The quartiles solve $F(q) = \\frac{{1}}{{4}}$ and $F(q) = \\frac{{3}}{{4}}$. This gives ${st}$, so the quartiles are ${L(q1)}$ and ${L(q3)}$. The interquartile range is ${L(k)}$.",
             "At which values is $F(x)$ equal to $\\frac{1}{4}$ and to $\\frac{3}{4}$?", [same(f"({s}).subs(x, {q1})", "1/4"), same(f"({s}).subs(x, {q3})", "3/4"), same(f"{q3}-({q1})", k)])


@FF.kind("direct", 2, [
    ("\\frac{2x + 1}{18}", "1", "4", "(2*x+1)/18", "(x**2+x-2)/18", "\\frac{x^2 + x - 2}{18}", [("\\frac{x^2 + x}{18}", "lower-limit", "$F(1)$ has to be $0$. Use the lower limit $1$."), ("\\frac{1}{9}", "arith", "That is the derivative of $f$. To get $F$ you integrate."), ("\\frac{2x^2 + x - 3}{18}", "arith", "The integral of $2x$ is $x^2$.")], "\\left[\\frac{t^2 + t}{18}\\right]_1^x", "\\frac{2t + 1}{18}"),
    ("\\frac{3}{2x^2}", "1", "3", "3/(2*x**2)", "3/2-3/(2*x)", "\\frac{3}{2} - \\frac{3}{2x}", [("-\\frac{3}{2x}", "lower-limit", "$F(1)$ has to be $0$, and a probability is never negative."), ("-\\frac{3}{x^3}", "arith", "That is the derivative of $f$. To get $F$ you integrate."), ("\\frac{3}{2x} - \\frac{3}{2}", "sign", "$F$ has to grow from $0$ to $1$.")], "\\left[-\\frac{3}{2t}\\right]_1^x", "\\frac{3}{2t^2}"),
    ("2\\sin x", "\\frac{\\pi}{3}", "\\frac{\\pi}{2}", "2*sin(x)", "1-2*cos(x)", "1 - 2\\cos x", [("-2\\cos x", "lower-limit", "$F\\left(\\frac{\\pi}{3}\\right)$ has to be $0$. Use the lower limit $\\frac{\\pi}{3}$."), ("2\\cos x", "arith", "That is the derivative of $f$. To get $F$ you integrate."), ("2 - 2\\cos x", "arith", "$\\cos\\frac{\\pi}{3}$ is $\\frac{1}{2}$, not $1$.")], "\\left[-2\\cos t\\right]_{\\pi/3}^x", "2\\sin t")])
def _(t, a, b, s, F_, k, w, st, tt):
    lo = {"1": "1", "\\frac{\\pi}{3}": "pi/3"}[a]
    hi = {"4": "4", "3": "3", "\\frac{\\pi}{2}": "pi/2"}[b]
    dom = f"{a} \\le x \\le {b}"
    return E(f"{pdf(t, dom)} Find $F(x)$, the cumulative distribution function of $X$, for ${dom}$.", f"${k}$", [(f"${z[0]}$", *z[1:]) for z in w],
             f"$F(x) = \\int_{{{a if a == '1' else '\\pi/3'}}}^x {tt}\\,dt = {st} = {k}$. Check: at the lower end this is $0$ and at the upper end it is $1$.",
             "Integrate from the lower end of the interval to $x$. Which value must $F$ have at the lower end?", [same(f"diff({F_}, x)", s), same(f"({F_}).subs(x, {lo})", 0), same(f"({F_}).subs(x, {hi})", 1)])


@FF.kind("find-the-mistake", 3, [
    ("Hana", "\\frac{6x - x^2}{9}", 0, 3, "(6*x-x**2)/9", 3 - 3 * rt(2) / 2, 3 + 3 * rt(2) / 2, "2m^2 - 12m + 9 = 0", "3 \\pm \\frac{3\\sqrt{2}}{2}"),
    ("Luis", "\\frac{(x - 1)^2}{16}", 1, 5, "(x-1)**2/16", 1 + 2 * rt(2), 1 - 2 * rt(2), "(m - 1)^2 = 8", "1 \\pm 2\\sqrt{2}"),
    ("Aruna", "\\frac{x^2 - 2x}{8}", 2, 4, "(x**2-2*x)/8", 1 + rt(5), 1 - rt(5), "m^2 - 2m - 4 = 0", "1 \\pm \\sqrt{5}")])
def _(who, t, a, b, s, k, o, eq, both):
    g = sp.sympify(s)
    return N(f"{cdf(t, a, b)} {who} solves $f(m) = \\frac{{1}}{{2}}$ to find the median, where $f$ is the density. This is a mistake. Find the exact value of the median of $X$.", k,
             [(o, "outside", "This solves the right equation, but it is outside the interval."), (sp.solve(sp.diff(g, x) - Q(1, 2), x)[0], "height", "That is where the density has the height $\\frac{1}{2}$. The median splits the area."), (Q(a + b, 2), "median-mean", "That is the middle of the interval."), (k - 1, "stops-early", "That is the value of $m - 1$.")],
             f"The median solves $F(m) = \\frac{{1}}{{2}}$. This gives ${eq}$ and $m = {both}$. Only $m = {L(k)}$ lies between ${a}$ and ${b}$.",
             "Which function gives the probability up to $m$, $f$ or $F$?", [same(f"({s}).subs(x, {k})", "1/2"), f"And({a} < N({k}), N({k}) < {b})", f"Or(N({o}) < {a}, N({o}) > {b})"])


@FF.kind("multi-step", 3, [
    ("\\frac{x}{6}$ for $0 \\le x \\le 2$, $f(x) = \\frac{1}{3}$ for $2 < x \\le 4", "x/6", 0, 2, "1/3", Q(5, 2), Q(1, 3), "\\frac{1}{3} + \\frac{1}{3}(m - 2) = \\frac{1}{2}", [(rt(6), "arith", "This uses the first formula beyond $x = 2$. The second one holds there."), (Q(7, 2), "one-branch", "The area up to $x = 2$ was not counted."), (2, "arith", "Only $\\frac{1}{3}$ of the area lies to the left of $2$.")]),
    ("\\frac{1}{9}$ for $0 \\le x \\le 1$, $f(x) = \\frac{5 - x}{9}$ for $1 < x \\le 5", "1/9", 0, 1, "(5-x)/9", sp.Integer(2), Q(1, 9), "\\frac{1}{9} + \\int_1^m \\frac{5 - x}{9}\\,dx = \\frac{1}{2}", [(Q(9, 2), "arith", "This uses the first formula beyond $x = 1$. The second one holds there."), (5 - rt(7), "one-branch", "The area up to $x = 1$ was not counted."), (8, "outside")]),
    ("\\frac{1}{4}$ for $0 \\le x \\le 1$, $f(x) = \\frac{3}{4}\\mathrm{e}^{1 - x}$ for $x > 1", "1/4", 0, 1, "3*exp(1-x)/4", 1 + ln(Q(3, 2)), Q(1, 4), "\\frac{1}{4} + \\frac{3}{4}\\left(1 - \\mathrm{e}^{1 - m}\\right) = \\frac{1}{2}", [(2, "arith", "This uses the first formula beyond $x = 1$. The second one holds there."), (1 + ln(3), "one-branch", "The area up to $x = 1$ was not counted."), (ln(Q(3, 2)), "stops-early", "That is the distance from $1$ to the median.")])])
def _(t, s1, a, c, s2, k, p1, eq, w):
    return N(f"The continuous random variable $X$ has probability density function $f(x) = {t}$, and $f(x) = 0$ otherwise. Find the exact value of the median of $X$.", k, w,
             f"The first part has area ${rat(p1)}$, which is less than $\\frac{{1}}{{2}}$. So the median $m$ is in the second part: ${eq}$. This gives $m = {L(k)}$.",
             "How much area lies in the first part? Is it more or less than $\\frac{1}{2}$?", [same(f"{I(s1, a, c)}+{I(s2, c, k)}", "1/2")])


# ---------------------------------------------------------------- G
G = Part("G", 3, "Exam-style problems", "Name the random variable, find the probability or moment you need, and then use the second idea.",
         "Join densities, Bayes' theorem, counting, linear changes and the binomial distribution in one problem.",
         "Find one number from the density first. It then becomes the probability or the variance in the next step.")


@G.kind("multi-step", 2, [
    ("The lifetime $X$, in years, of a type of battery", "\\frac{2}{x^3}", "x \\ge 1", "2/x**3", 2, "oo", "Five batteries are chosen at random. Find the probability that at least one of them lasts longer than $2$ years", 5, lambda k: k >= 1, "1 - (1 - p)^5", "(1-p)**5", 1),
    ("The time $X$, in minutes, that a customer waits in a shop", "\\frac{10 - x}{50}", "0 \\le x \\le 10", "(10-x)/50", 0, 1, "Four customers are chosen at random. Find the probability that exactly two of them wait less than $1$ minute", 4, lambda k: k == 2, "\\binom{4}{2} p^2 (1 - p)^2", "6*p**2*(1-p)**2", 0),
    ("The time $X$, in years, before a pump needs repair", "\\frac{1}{4}\\mathrm{e}^{-x/4}", "x \\ge 0", "exp(-x/4)/4", 4, "oo", "Six pumps are chosen at random. Find the probability that at least two of them work longer than $4$ years without repair", 6, lambda k: k >= 2, "1 - (1 - p)^6 - 6p(1 - p)^5", "(1-p)**6+6*p*(1-p)**5", 1)])
def _(st, t, dom, s, a, b, ask, n, ok, form, chk, inv):
    p = sp.integrate(sp.sympify(s), (x, a, sp.sympify(b)))
    B_ = lambda q, z: comb(n, z) * q**z * (1 - q)**(n - z)
    k = sum(B_(p, z) for z in range(n + 1) if ok(z))
    pf = float(p)
    first = min(z for z in range(n + 1) if ok(z))
    e1 = f"{'1-(' if inv else '('}{chk})"
    return N(f"{st} has probability density function $f(x) = {t}$ for ${dom}$, and $f(x) = 0$ otherwise. {ask}, correct to 3 significant figures.", k,
             [(p, "stops-early", "That is the probability for one of them."), (sum(B_(1 - p, z) for z in range(n + 1) if ok(z)), "complement", "The probability for one of them was replaced by its complement."), (B_(p, 1) if first == 1 else pf**2 * (1 - pf)**2 if n == 4 else B_(p, 2), "arith", "The number of ways to choose them is missing." if n == 4 else f"That is the probability of exactly {'one' if first == 1 else 'two'}. More are also allowed."), (1 - k, "complement")],
             f"For one of them $p = \\int_{{{a}}}^{{{'\\infty' if b == 'oo' else b}}} f(x)\\,dx = {L(p)}{'' if p.is_Rational else ' \\approx ' + s3(p)}$. The number of them with this property has the distribution $\\mathrm{{B}}({n},\\ p)$, so the probability is ${form} \\approx {s3(k)}$.",
             "First find the probability $p$ for one of them. Then use the binomial distribution.", [near(f"({e1}).subs(p, {I(s, a, b)})", s3(k))], f=m3)


@G.kind("multi-step", 3, [
    ("A shop buys $70\\%$ of its lamps from maker $A$ and $30\\%$ from maker $B$.", "lamp", "years", Q(7, 10), 5, 10, 5, 1, "is still working after $5$ years"),
    ("A hospital buys $40\\%$ of its fans from maker $A$ and $60\\%$ from maker $B$.", "fan", "years", Q(4, 10), 6, 2, 3, 1, "is still working after $3$ years"),
    ("A farm buys $50\\%$ of its fence posts from maker $A$ and $50\\%$ from maker $B$.", "post", "years", Q(1, 2), 8, 20, 4, 0, "has to be replaced within $4$ years")])
def _(st, w, un, p, a, b, t, alive, ev):
    f = lambda c: sp.exp(-Q(t, c)) if alive else 1 - sp.exp(-Q(t, c))
    sf = lambda c: f"exp(-Rational({t},{c}))" if alive else f"(1-exp(-Rational({t},{c})))"
    j = [p * f(a), (1 - p) * f(b)]
    k = j[0] / sum(j)
    return N(f"{st} The lifetime of a {w} in {un} has cumulative distribution function $F(x) = 1 - \\mathrm{{e}}^{{-x/{a}}}$ for maker $A$ and $F(x) = 1 - \\mathrm{{e}}^{{-x/{b}}}$ for maker $B$, where $x \\ge 0$. A {w} {ev}. Find the probability that it came from maker $A$, correct to 3 significant figures.", k,
             [(p, "prior"), (f(a), "reversed"), (sum(j), "denominator"), (1 - k, "complement"), (j[0], "joint")],
             f"For maker $A$ the observation has probability $1 - {'F(' + str(t) + ')' if alive else '\\mathrm{e}^{' + '-' + str(t) + '/' + str(a) + '}'} \\approx {s3(f(a))}$, for maker $B$ it is $\\approx {s3(f(b))}$. The paths are ${d(p)} \\cdot {s3(f(a))}$ and ${d(1 - p)} \\cdot {s3(f(b))}$. The first divided by their sum is about ${s3(k)}$. Keep all the digits on your calculator.",
             f"Use $F({t})$ to find how likely the observation is for each maker.", [near(f"{S(p)}*{sf(a)}/({S(p)}*{sf(a)}+{S(1 - p)}*{sf(b)})", s3(k))], f=m3)


@G.kind("modelling", 3, [
    ("A plumber works $X$ hours on a job.", "\\frac{3}{4}x(2 - x)", 2, "3*x*(2-x)/4", "He charges a fixed $15$ euros plus $20$ euros per hour.", "the cost of a job in euros", "15 + 20X", 20, 15),
    ("A tractor works $X$ hours on a field.", "\\frac{x}{18}", 6, "x/18", "It starts with $60$ litres of fuel and uses $7$ litres per hour.", "the fuel left at the end, in litres", "60 - 7X", -7, 60),
    ("A student rents a boat for $X$ hours.", "\\frac{3x^2}{125}", 5, "3*x**2/125", "The price is a fixed $8$ dollars plus $4$ dollars per hour.", "the price in dollars", "8 + 4X", 4, 8)])
def _(st, t, w, s, rule, what, y, a, b):
    g = sp.sympify(s)
    u, v2 = sp.integrate(x * g, (x, 0, w)), sp.integrate(x * x * g, (x, 0, w))
    v = v2 - u * u
    k = abs(a) * rt(v)
    return N(f"{st} The density of $X$ is $f(x) = {t}$ for $0 \\le x \\le {w}$, and $f(x) = 0$ otherwise. {rule} Find the exact value of the standard deviation of {what}.", k,
             [(rt(v), "stops-early", "That is the standard deviation of $X$ in hours."), (a * a * v, "sd-var", "That is the variance. Take the square root."), (k + b, "shift"), (abs(a) * v, "sd-var", "The variance of $X$ was multiplied by the rate. Use the standard deviation."), (a * u + b, "stops-early", "That is the mean.")],
             f"$\\mathrm{{E}}(X) = {rat(u)}$ and $\\mathrm{{E}}(X^2) = {rat(v2)}$, so $\\mathrm{{Var}}(X) = {rat(v)}$. The quantity is ${y}$. The constant does not matter, so its standard deviation is ${abs(a)} \\cdot {L(rt(v))} = {L(k)}$.",
             "Write the quantity as $aX + b$. Which of these two numbers changes the standard deviation?", [same(f"{abs(a)}*sqrt({I(f'x**2*({s})', 0, w)}-({I(f'x*({s})', 0, w)})**2)", k)])


@G.kind("modelling", 3, [
    ("machine", "\\frac{x}{50}", 10, "x/50", 2, 5, (-30, 10, 20), 200, "euros"),
    ("pump", "\\frac{3x^2}{1000}", 10, "3*x**2/1000", 2, 5, (-50, 20, 40), 500, "dollars"),
    ("toy robot", "\\frac{6 - x}{18}", 6, "(6-x)/18", 1, 3, (-18, 9, 36), 40, "euros")])
def _(w, t, end, s, c1, c2, pr, n, cur):
    g = sp.sympify(s)
    ps = [sp.integrate(g, (x, *z)) for z in ((0, c1), (c1, c2), (c2, end))]
    u = sum(a * b for a, b in zip(ps, pr))
    k = n * u
    simple = n * Q(sum(pr), 3)
    wid = n * sum(Q(b - a, end) * p for (a, b), p in zip(((0, c1), (c1, c2), (c2, end)), pr))
    return N(f"The lifetime $X$ of a {w}, in years, has density $f(x) = {t}$ for $0 \\le x \\le {end}$, and $f(x) = 0$ otherwise. The table shows the profit of the seller for one {w}.{table(['Lifetime in years', 'Profit in ' + cur], [[f'$X < {c1}$', f'${pr[0]}$'], [f'${c1} \\le X < {c2}$', f'${pr[1]}$'], [f'$X \\ge {c2}$', f'${pr[2]}$']])}Find the expected total profit, in {cur}, from ${n}$ {w}s.", k,
             [(u, "stops-early", f"That is the expected profit for one {w}."), (wid, "arith", "This uses the lengths of the intervals. The density is not constant."), (simple if simple != wid else n * pr[1], "arith", "The three profits do not have the same probability."), (n * (u - 2 * ps[0] * pr[0]), "sign", "The first row is a loss, so it has to be subtracted.")],
             f"Integrating $f$ gives the three probabilities ${rat(ps[0])}$, ${rat(ps[1])}$ and ${rat(ps[2])}$. The expected profit for one is ${' + '.join(f'{rat(a)} \\cdot {f'({b})' if b < 0 else b}' for a, b in zip(ps, pr))} = {d(u)}$. For ${n}$ it is ${d(k)}$ {cur}.",
             "The profit is a discrete random variable with three values. Find their probabilities from the density.", [f"Eq({n}*({pr[0]}*{I(s, 0, c1)}+{pr[1]}*{I(s, c1, c2)}+{pr[2]}*{I(s, c2, end)}), {S(k)})"], f=md)


@G.kind("multi-step", 3, [
    ("A bag contains $4$ red and $2$ blue counters. Counters are taken at random, one at a time and without replacement, until the first red one appears.", "counters", 4, 2),
    ("A drawer contains $5$ batteries, and only $2$ of them are charged. Batteries are tried at random, one at a time and without repeating, until the first charged one is found.", "batteries", 2, 3),
    ("A person has $4$ keys, and $2$ of them open a door. The keys are tried at random, one at a time and without repeating, until the door opens.", "keys", 2, 2)])
def _(st, what, r, b):
    n = r + b
    ps, left = [], Q(1)
    for i in range(b + 1):
        ps.append(left * Q(r, n - i))
        left *= Q(b - i, n - i)
    assert sum(ps) == 1
    xs = range(1, b + 2)
    u, v2 = mom(xs, ps), mom(xs, ps, 2)
    k = v2 - u * u
    return N(f"{st} Let $X$ be the number of {what} {'taken' if what == 'counters' else 'tried'}. Find $\\mathrm{{Var}}(X)$ as a fraction or a whole number.", k,
             [(u, "stops-early", "That is the mean."), (v2, "no-subtract"), (v2 - u, "arith", "The square of the mean has to be subtracted, not the mean."), (Q(b, n) / Q(r, n)**2, "arith", f"The {what} are not put back, so the probabilities change after every step.")],
             f"The probabilities of $X = {", ".join(str(i) for i in xs)}$ are " + ", ".join(f"${rat(p)}$" for p in ps) + f". So $\\mathrm{{E}}(X) = {rat(u)}$ and $\\mathrm{{E}}(X^2) = {rat(v2)}$. Then $\\mathrm{{Var}}(X) = {rat(v2)} - {rat(u) if u == int(u) else "\\left(" + rat(u) + "\\right)"}^2 = {rat(k)}$.",
             "What is the greatest possible value of $X$? Make a table of the distribution first.", ["Eq(" + "+".join(f"{i}**2*Rational({b},1)**0*ff({b},{i - 1})*{r}/ff({n},{i})" for i in xs) + "-(" + "+".join(f"{i}*ff({b},{i - 1})*{r}/ff({n},{i})" for i in xs) + f")**2, {S(k)})"])


@G.kind("reverse", 3, [(5, "median"), (3, "prob"), (2, "var")])
def _(n, w):
    u = Q(n + 1, n + 2)
    if w == "median":
        k, key = Q(1, 2)**Q(1, n + 1), f"$\\frac{{1}}{{\\sqrt[{n + 1}]{{2}}}}$"
        ask, how = "Find the exact value of the median of $X$.", f"The median solves $m^{n + 1} = \\frac{{1}}{{2}}$, so $m = \\frac{{1}}{{\\sqrt[{n + 1}]{{2}}}}$."
        w_ = [(f"$\\frac{{1}}{{\\sqrt[{n}]{{2}}}}$", "arith", "Integrating $x^n$ raises the power by one."), (m(u), "median-mean", "That is the given mean."), (m(Q(1, 2)), "median-mean", "That is the middle of the interval. This density is higher on the right.")]
        chk = same(f"(x**{n + 1}).subs(x, 2**(-Rational(1,{n + 1})))", "1/2")
    elif w == "prob":
        k = 1 - Q(1, 2)**(n + 1)
        key, ask, how = m(k), "Find $P\\left(X > \\frac{1}{2}\\right)$ as a fraction.", f"$P\\left(X > \\frac{{1}}{{2}}\\right) = \\left[x^{n + 1}\\right]_{{1/2}}^1 = 1 - \\frac{{1}}{{{2**(n + 1)}}} = {rat(k)}$."
        w_ = [(m(1 - k), "complement"), (m(1 - Q(1, 2)**n), "arith", "Integrating $x^n$ raises the power by one."), (m(Q(1, 2)), "arith", "The density is not constant."), (m(u), "stops-early", "That is the given mean.")]
        chk = f"Eq({I(f'{n + 1}*x**{n}', '1/2', 1)}, {S(k)})"
    else:
        k = Q(n + 1, n + 3) - u * u
        key, ask, how = m(k), "Find $\\mathrm{Var}(X)$ as a fraction.", f"$\\mathrm{{E}}(X^2) = \\int_0^1 {n + 1}x^{n + 2}\\,dx = {rat(Q(n + 1, n + 3))}$, so $\\mathrm{{Var}}(X) = {rat(Q(n + 1, n + 3))} - {rat(u * u)} = {rat(k)}$."
        w_ = [(m(Q(n + 1, n + 3)), "no-subtract"), (m(u * u), "stops-early", "That is the square of the mean."), (m(u - Q(n + 1, n + 3)), "arith", "The square of the mean has to be subtracted from $\\mathrm{E}(X^2)$.")]
        chk = f"Eq({I(f'{n + 1}*x**{n + 2}', 0, 1)}-({I(f'{n + 1}*x**{n + 1}', 0, 1)})**2, {S(k)})"
    return E(f"{pdf('(n + 1)x^n', '0 \\le x \\le 1')} Here $n$ is a positive integer, and $\\mathrm{{E}}(X) = {rat(u)}$. {ask}", key, w_,
             f"$\\mathrm{{E}}(X) = \\int_0^1 (n + 1)x^{{n + 1}}\\,dx = \\frac{{n + 1}}{{n + 2}} = {rat(u)}$, so $n = {n}$. {how}",
             "Find the mean in terms of $n$. This gives the value of $n$.", [chk, f"Eq({I(f'{n + 1}*x**{n + 1}', 0, 1)}, {S(u)})"])


@G.kind("compare", 3, [
    ("A box contains $10$ dice that look the same. Nine of them are fair, and one shows a six with probability $\\frac{1}{2}$. A die is chosen at random and rolled $n$ times. Every roll is a six.", "the probability that the special die was chosen is greater than $0.99$", Q(1, 9), Q(3), Q(99, 100), 1, "\\frac{\\frac{1}{10}\\left(\\frac{1}{2}\\right)^n}{\\frac{1}{10}\\left(\\frac{1}{2}\\right)^n + \\frac{9}{10}\\left(\\frac{1}{6}\\right)^n} > 0.99", "3^n > 891"),
    ("A box contains $5$ coins that look the same. Four of them are fair, and one shows heads with probability $0.9$. A coin is chosen at random and thrown $n$ times. Every throw is a head.", "the probability that the special coin was chosen is greater than $0.95$", Q(1, 4), Q(9, 5), Q(95, 100), 1, "\\frac{0.2 \\cdot 0.9^n}{0.2 \\cdot 0.9^n + 0.8 \\cdot 0.5^n} > 0.95", "1.8^n > 76"),
    ("Machine $A$ makes $90\\%$ of all screws, and $98\\%$ of its screws are good. Machine $B$ makes the rest, and only $80\\%$ of its screws are good. The screws are packed in large bags of equal size, and each bag contains screws from only one machine. A bag is chosen at random. From this bag $n$ screws are tested, and all of them are good.", "the probability that the bag came from machine $A$ is greater than $0.99$", Q(9), Q(49, 40), Q(99, 100), 1, "\\frac{0.9 \\cdot 0.98^n}{0.9 \\cdot 0.98^n + 0.1 \\cdot 0.8^n} > 0.99", "1.225^n > 11")])
def _(st, ask, o, r, lim, _g, ineq, simp):
    need = lim / (1 - lim) / o
    n = next(i for i in range(1, 60) if r**i > need)
    n0 = next(i for i in range(1, 60) if r**i > lim / (1 - lim))
    return N(f"{st} Find the least value of $n$ for which {ask}.", n,
             [(n - 1, "arith", "For this value the probability is still too small. Test it."), (n0, "weights") if n0 != n else (n + 2, "arith"), (n + 1, "arith", "This is large enough, but a smaller value also works."), (1, "arith", "One observation is not enough.")],
             f"Bayes' theorem gives ${ineq}$. This simplifies to ${simp}$. The first whole number that fits is $n = {n}$. A table of values on your calculator shows the same.",
             "Write the probability in terms of $n$. Then divide the top and the bottom by the smaller power.", [f"{S(o)}*{S(r)}**{n}/(1+{S(o)}*{S(r)}**{n}) > {S(lim)}", f"{S(o)}*{S(r)}**{n - 1}/(1+{S(o)}*{S(r)}**{n - 1}) <= {S(lim)}"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Take time to define the new random variable before you calculate.",
         "Solve problems in which several ideas about random variables have to be combined.",
         "For a new random variable, find the cumulative distribution function first and then differentiate it.")


@X.kind("figure", 4, [(6, 4, 4.8), (10, 4, 3.4), (8, 5, 5.6)])
def _(w, md_, drawn):
    c = Q(2 * md_**2, w) if 2 * md_ > w else w - Q(2 * (w - md_)**2, w)
    assert 0 < c < w and (c >= md_) == (2 * md_ > w)
    k = 9 / w
    fig = geo_fig({"O": (0, 0), "W": (9, 0), "P": (drawn * k, 4), "C": (drawn * k, 0), "e": (10, 0), "o1": (-.15, -.75), "o2": (.15, -.75), "w1": (8.85, -.75), "w2": (9.15, -.75), "c1": (drawn * k - .15, -.75), "c2": (drawn * k + .15, -.75), "z": (4.5, -1.6)},
                  [seg("O", "e"), seg("O", "P", color="accent"), seg("P", "W", color="accent"), seg("P", "C", dashed=True), seg("o1", "o2", "0", bare=True), seg("w1", "w2", str(w), bare=True), seg("c1", "c2", "c", bare=True)], height=170)
    mode_mean = 3 * md_ - w
    left = 2 * md_ > w
    return N(f"The graph of the density of a random variable $X$ is a triangle over $0 \\le x \\le {w}$ with its highest point at $x = c$. The figure is not to scale. The median of $X$ is ${md_}$. Find the exact value of $c$.", c,
             [(mode_mean, "median-mean", f"Here ${md_}$ was used as the mean.") if 0 < mode_mean < w and mode_mean != c else (Q(w, 2), "median-mean", "Then the triangle would be symmetric, and the median would be in the middle."), (md_, "median-mean", "The median splits the area. It is not at the highest point here."), (w - c, "arith", "That is the distance from the highest point to the right end."), (Q(w, 2), "median-mean", "Then the triangle would be symmetric, and the median would be in the middle.")],
             f"The area is $1$, so the height is $\\frac{{2}}{{{w}}} = {rat(Q(2, w))}$. " +
             (f"The left part has area $\\frac{{c}}{{{w}}}$. The median ${md_}$ is greater than ${w // 2}$, so it is to the left of $c$. Similar triangles give the area up to ${md_}$: $\\frac{{c}}{{{w}}} \\cdot \\left(\\frac{{{md_}}}{{c}}\\right)^2 = \\frac{{{md_**2}}}{{{w}c}} = \\frac{{1}}{{2}}$. So $c = {rat(c)}$." if left else
              f"The right part has area $\\frac{{{w} - c}}{{{w}}}$. The median ${md_}$ is less than ${w // 2}$, so it is to the right of $c$. Similar triangles give the area beyond ${md_}$: $\\frac{{({w} - {md_})^2}}{{{w}({w} - c)}} = \\frac{{1}}{{2}}$. So ${w} - c = {rat(w - c)}$ and $c = {rat(c)}$."),
             "The two parts of the triangle have areas in the ratio of their bases. On which side of $c$ is the median?",
             [f"Eq({I(f'2*x/({w}*{S(c)})', 0, md_)}, Rational(1,2))" if left else f"Eq({I(f'2*({w}-x)/({w}*({w}-{S(c)}))', md_, w)}, Rational(1,2))"], fig)


@X.kind("multi-step", 5, [
    ("2x", "1", "Two independent values of $X$ are taken, and $M$ is the greater one.", "\\mathrm{E}(M)", Q(4, 5), "P(M \\le m) = (m^2)^2 = m^4$. The density of $M$ is $4m^3", "\\int_0^1 4m^4\\,dm", "4*x**3", 1, Q(2, 3), "Each value has to be at most $m$. So both must be."),
    ("\\frac{1}{4}", "4", "Three independent values of $X$ are taken, and $M$ is the greatest one.", "\\mathrm{E}(M)", sp.Integer(3), "P(M \\le m) = \\left(\\frac{m}{4}\\right)^3 = \\frac{m^3}{64}$. The density of $M$ is $\\frac{3m^2}{64}", "\\int_0^4 \\frac{3m^3}{64}\\,dm", "3*x**2/64", 4, sp.Integer(2), "All three values have to be at most $m$."),
    ("2(1 - x)", "1", "Two independent values of $X$ are taken, and $M$ is the smaller one.", "\\mathrm{E}(M)", Q(1, 5), "P(X > m) = (1 - m)^2$, so $P(M > m) = (1 - m)^4$. The density of $M$ is $4(1 - m)^3", "\\int_0^1 4m(1 - m)^3\\,dm", "4*(1-x)**3", 1, Q(1, 3), "When is the smaller value greater than $m$? Both values must be.")])
def _(t, w, st, ask, k, how, integ, g, end, u, hint):
    small = "smaller" in st
    n = 3 if "Three" in st else 2
    return N(f"{pdf(t, f'0 \\le x \\le {w}')} {st} Find ${ask}$.", k,
             [(u, "median-mean", "That is the mean of a single value of $X$."), (u**n, "arith", "The mean of the greatest or smallest value is not a product of means."), (1 if end == 1 else end, "arith", "That is the greatest possible value, not the mean."), (Q(end, 2), "arith", "That is the middle of the interval.")],
             f"${how}$. So $\\mathrm{{E}}(M) = {integ} = {rat(k)}$.", hint + " Find the cumulative distribution function of $M$ first.",
             [f"Eq({I(f'x*({g})', 0, end)}, {S(k)})", {"2x": f"Eq(expand(diff((x**2)**2, x)-({g})), 0)", "\\frac{1}{4}": f"Eq(expand(diff((x/4)**3, x)-({g})), 0)"}.get(t, f"Eq(expand(-diff((1-(2*x-x**2))**2, x)-({g})), 0)")])


@X.kind("multi-step", 5, [
    ("The side $X$ of a square has probability density function $f(x) = \\frac{3x^2}{8}$ for $0 \\le x \\le 2$, and $f(x) = 0$ otherwise. Let $Y$ be the area of the square.", "0 < y \\le 4", "\\frac{3\\sqrt{y}}{16}", [("\\frac{3y}{8}", "arith", "Replacing $x^2$ by $y$ in the density is not enough. The area under this graph is not $1$."), ("\\frac{y\\sqrt{y}}{8}", "stops-early", "That is the cumulative distribution function of $Y$. Differentiate it."), ("\\frac{3y^4}{8}", "arith", "$X = \\sqrt{Y}$, not $Y^2$.")], "P(Y \\le y) = P(X \\le \\sqrt{y}) = \\frac{(\\sqrt{y})^3}{8} = \\frac{y^{3/2}}{8}", "x**3/8", "sqrt(y)", "3*sqrt(y)/16", 1),
    ("The random variable $X$ has probability density function $f(x) = \\frac{x}{8}$ for $0 \\le x \\le 4$, and $f(x) = 0$ otherwise. Let $Y = \\sqrt{X}$.", "0 \\le y \\le 2", "\\frac{y^3}{4}", [("\\frac{y^2}{8}", "arith", "Replacing $x$ by $y^2$ in the density is not enough. The area under this graph is not $1$."), ("\\frac{y^4}{16}", "stops-early", "That is the cumulative distribution function of $Y$. Differentiate it."), ("\\frac{\\sqrt{y}}{8}", "arith", "$X = Y^2$, not $\\sqrt{Y}$.")], "P(Y \\le y) = P(X \\le y^2) = \\frac{(y^2)^2}{16} = \\frac{y^4}{16}", "x**2/16", "y**2", "y**3/4", 1),
    ("The random variable $X$ has constant density $f(x) = \\frac{1}{4}$ for $1 \\le x \\le 5$, and $f(x) = 0$ otherwise. Let $Y = \\frac{1}{X}$.", "\\frac{1}{5} \\le y \\le 1", "\\frac{1}{4y^2}", [("\\frac{1}{4}", "arith", "$Y$ does not have a constant density. The area under this graph is not $1$."), ("\\frac{5}{4} - \\frac{1}{4y}", "stops-early", "That is the cumulative distribution function of $Y$. Differentiate it."), ("-\\frac{1}{4y^2}", "sign", "A density is never negative. If $Y$ is small, $X$ is large.")], "P(Y \\le y) = P\\left(X \\ge \\frac{1}{y}\\right) = \\frac{1}{4}\\left(5 - \\frac{1}{y}\\right)", "(x-1)/4", "1/y", "1/(4*y**2)", -1)])
def _(st, dom, k, w, how, F_, sub, g, sgn):
    return E(f"{st} Find the probability density function $g(y)$ of $Y$ for ${dom}$.", f"${k}$", [(f"${z[0]}$", *z[1:]) for z in w],
             f"${how}$. The derivative is $g(y) = {k}$.", "Write $P(Y \\le y)$ as a probability for $X$. Then differentiate.",
             [f"Abs(N(({sgn}*diff(({F_}).subs(x, {sub}), y)-({g})).subs(y, {z}))) < 1/10**9" for z in ("7/10", "9/10")])


@X.kind("explain", 5, [
    ("A detective thinks that a suspect is guilty with probability $0.1$. A fingerprint test gives a positive result, and this probability becomes $0.4$.", "Then a second test of the same kind also gives a positive result.", "is guilty", Q(1, 10), Q(2, 5)),
    ("An engineer thinks that a valve is broken with probability $\\frac{1}{4}$. A test indicates a fault, and this probability becomes $\\frac{3}{5}$.", "Then the same test is done again and indicates a fault again.", "is broken", Q(1, 4), Q(3, 5)),
    ("A collector thinks that a coin is genuine with probability $\\frac{1}{2}$. A test gives a bad result, and this probability falls to $\\frac{1}{3}$.", "Then the same test is done again and gives a bad result again.", "is genuine", Q(1, 2), Q(1, 3))])
def _(st, more, what, p, q):
    o = lambda z: z / (1 - z)
    r = o(q) / o(p)
    k = o(q) * r / (1 + o(q) * r)
    wh = {"is guilty": "suspect", "is broken": "valve", "is genuine": "coin"}[what]
    lin_ = q + (q - p)
    no = what.replace("is", "is not", 1)
    times = "" if r == 1 else rat(r)
    return N(f"{st} {more} If the {wh} {what}, each test gives this result with probability $s$. If the {wh} {no}, each test gives this result with probability $t$. In both cases the two tests are independent. The values of $s$ and $t$ are not known. Find the new probability that the {wh} {what}, as a fraction.", k,
             [(lin_, "arith", "The change is not added each time. Use Bayes' theorem again, and start from the probability after the first test."), (q * q / p, "arith", "The probability is not multiplied by the same number each time. Use Bayes' theorem again.") if q < p else (q * q, "arith", "This multiplies the probability after the first test by itself. Use Bayes' theorem again."), (q, "stops-early", "That is the probability after the first result."), (1 - (1 - q)**2 if q > p else q * q, "arith")],
             f"The first test gives $\\frac{{{rat(p)}s}}{{{rat(p)}s + {rat(1 - p)}t}} = {rat(q)}$. Solving this gives $s = {times}t$. Before the second test the probability is ${rat(q)}$. Use Bayes' theorem again with $s = {times}t$: $\\frac{{{rat(q)} \\cdot {times}t}}{{{rat(q)} \\cdot {times}t + {rat(1 - q)}t}} = \\frac{{{rat(q * r)}}}{{{rat(q * r)} + {rat(1 - q)}}} = {rat(k)}$.",
             "Use the first result to write $s$ in terms of $t$. Then use Bayes' theorem again. Which probability do you start from now?", [f"Eq({S(p)}*z/({S(p)}*z+1-{S(p)}), {S(q)}).subs(z, {S(r)})", f"Eq({S(p)}*{S(r)}**2/({S(p)}*{S(r)}**2+1-{S(p)}), {S(k)})"])


@X.kind("reverse", 5, [7, 10, 16])
def _(n):
    v = Q((n - 1) * (n + 2), 18)
    return N(f"A random variable $X$ has distribution $P(X = x) = kx$ for $x = 1, 2, 3, \\ldots, n$, where $k$ is a constant. It is given that $\\mathrm{{Var}}(X) = {rat(v)}$. Find the value of $n$. You may use $\\sum_{{x=1}}^{{n}} x^2 = \\frac{{n(n + 1)(2n + 1)}}{{6}}$ and $\\sum_{{x=1}}^{{n}} x^3 = \\frac{{n^2(n + 1)^2}}{{4}}$.", n,
             [(Q(2 * n + 1, 3), "stops-early", "That is the mean of $X$."), (n + 1, "sign", f"The equation $(n - 1)(n + 2) = {18 * v}$ also has a negative solution. Check the signs of the factors."), (18 * v, "stops-early", "That is the value of $(n - 1)(n + 2)$."), (n - 1, "arith", "That is one of the factors. Solve for $n$.")],
             f"The total is $1$, so $k = \\frac{{2}}{{n(n + 1)}}$. Then $\\mathrm{{E}}(X) = k\\sum x^2 = \\frac{{2n + 1}}{{3}}$ and $\\mathrm{{E}}(X^2) = k\\sum x^3 = \\frac{{n(n + 1)}}{{2}}$. The variance is $\\frac{{n(n + 1)}}{{2}} - \\frac{{(2n + 1)^2}}{{9}} = \\frac{{(n - 1)(n + 2)}}{{18}}$. So $(n - 1)(n + 2) = {18 * v}$ and $n = {n}$.",
             "Find $k$ in terms of $n$. Then write the mean and $\\mathrm{E}(X^2)$ in terms of $n$.", [f"Eq(summation(x**3, (x, 1, {n}))*Rational(2,{n * (n + 1)})-(summation(x**2, (x, 1, {n}))*Rational(2,{n * (n + 1)}))**2, {S(v)})"])


PARTS = [A, B, C, D, EE, FF, G, X]
