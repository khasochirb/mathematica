# -*- coding: utf-8 -*-
"""IB Mathematics AA SL · Statistics and probability.

Skill: say how a sample was taken and what a diagram or a summary number shows,
use correlation and both regression lines with care, and work with events,
discrete variables, the binomial and the normal distribution in both directions.
What goes wrong: cumulative points put at midpoints, the wrong regression line
rearranged, P(A | B) read as P(B | A), "at least" cut one place too late, the
variance in N(mu, sigma^2) used as sigma, the sign of z lost for a left area.
Can do it: choose the model, write the probability as a statement, find it, and
work back from a probability to n, p, mu, sigma or a boundary.

A calculator is used in parts C, D, H, I, K, L, M and the Challenge where the
statement asks for 3 significant figures. Standard deviations divide by n.
"""
import math

import sympy as sp

from bank_kit import WHY, E, F, Part, Q, circle, geo_fig, plane, rat, seg, table

ENGLISH = True
UNIT, PREFIX = "statistics-and-probability", "ibsl-sp"
TITLE = "Statistics & Probability"
BLURB = "Sampling, diagrams for data, mean and standard deviation, correlation and both regression lines, combined events, conditional probability, discrete random variables, and the binomial and normal distributions."
MASTERY = {
    "skill": "Describe and compare data, predict with the correct regression line, and find probabilities for events, discrete variables, and binomial and normal models in both directions.",
    "mistakes": [
        "Plotting or reading a cumulative frequency at the middle of a class.",
        "Rearranging the line of $y$ on $x$ to predict $x$.",
        "Mixing up $P(A \\mid B)$ and $P(B \\mid A)$.",
        "Moving the boundary the wrong way when “at least” is turned into “at most”.",
        "Using the variance in $\\mathrm{N}(\\mu,\\ \\sigma^2)$ as the standard deviation, or losing the sign of $z$.",
    ],
    "canDo": "Choose a model, write the question as a probability statement, find it, and work back from a probability to an unknown $n$, $p$, $\\mu$, $\\sigma$ or boundary.",
}
WHY.update({
    "complement": "That is the probability of the complementary event.",
    "stops-early": "This is only a step on the way. Read again what is asked.",
    "rearranged": "This comes from the other regression line, rearranged. The two lines are different, so each one predicts only its own variable.",
    "swapped": "The two numbers are in the wrong order.",
    "variance-as-sd": "The second number in $\\mathrm{N}(\\mu,\\ \\sigma^2)$ is the variance. Take its square root first.",
    "sign-of-z": "The sign of $z$ is wrong. Make a sketch: is the value to the left or to the right of the mean?",
    "wrong-tail": "The area was taken on the wrong side of the value.",
    "exactly": "That is the probability of exactly this number, not of the whole range.",
    "boundary": "The boundary is one place out. List the numbers that belong to the event.",
    "replacement": "This puts the first item back before the second is taken.",
    "plain-mean": "Every value was given the same weight. Each value has to be multiplied by its probability.",
    "wrong-condition": "The condition is the other event. The event after the bar gives the denominator.",
    "joint": "That is the probability of both events. It still has to be divided by the probability of the condition.",
    "one-path": "There is more than one path that ends in this event. Add all of them.",
    "as-exclusive": "This treats the events as mutually exclusive.",
    "other-boundary": "This value cuts off the correct percentage, but at the other end.",
    "x-axis-percent": "This is a percentage of the length of the horizontal axis, not of the data.",
})


# --- helpers ---------------------------------------------------------------
def n_(v):
    """A decimal when it ends within four places, otherwise a fraction."""
    v = Q(v)
    if (v * 10000).q == 1:
        return f"{float(v):.4f}".rstrip("0").rstrip(".") if v.q > 1 else str(v.p)
    return rat(v)


def m(v):
    return f"${n_(v)}$"


def fr(v):
    return f"${rat(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def pair(a, b, f=n_):
    return f"$({f(a)},\\ {f(b)})$"


def S(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def eq(a, v):
    return f"Eq({a}, {S(v)})"


def N(st, key, wrong, why, hint, check, fig=None, f=m):
    """E for a number: wrong values equal to the key or to each other are dropped."""
    seen, out = [Q(key)], []
    for w in wrong:
        if w[0] is None or Q(w[0]) in seen:
            continue
        seen.append(Q(w[0]))
        out.append((f(w[0]), *w[1:]))
    return E(st, f(key), out, why, hint, check, fig)


def sf(v, d=3, safe=False):
    """v to d significant figures as a student writes it; safe=True refuses a value too close to a rounding edge."""
    v = float(v)
    k = d - 1 - math.floor(math.log10(abs(v)))
    if safe:
        r = abs(v) * 10**k % 1
        assert abs(r - 0.5) > 0.04, ("rounding is not safe", v)
    s = f"{round(v * 10**k) / 10**k:.{max(k, 0)}f}"
    return s


def G(st, v, wrong, why, hint, check, fig=None):
    """E for an answer to 3 significant figures; `why` holds {v} for the longer value and {a} for the answer."""
    key = sf(v, safe=True)
    seen, out = [key], []
    for w in wrong:
        t = sf(w[0]) if not isinstance(w[0], str) else w[0]
        if t in seen:
            continue
        seen.append(t)
        out.append((f"${t}$", *w[1:]))
    long = sf(v, 5)
    return E(st, f"${key}$", out, why.replace("@v", long).replace("@a", key), hint, check, fig)


SF3 = "Give your answer correct to $3$ significant figures."


def half(key):
    """Half a unit of the third significant figure."""
    return Q(10)**(math.floor(math.log10(abs(float(key)))) - 2) / 2


def near(expr, key):
    """The exact expression rounds to the key."""
    return f"Abs(N({expr}, 25) - {S(Q(str(key)))}) < {S(half(key))}"


def phi(z):
    return (1 + math.erf(float(z) / math.sqrt(2))) / 2


def inv(p):
    """z with P(Z < z) = p."""
    a, b = -8.0, 8.0
    for _ in range(100):
        c = (a + b) / 2
        a, b = (c, b) if phi(c) < p else (a, c)
    return (a + b) / 2


def ph(z):
    """P(Z < z) as text for sympy; z is text or a number."""
    return f"((1+erf(({z if isinstance(z, str) else S(z)})/sqrt(2)))/2)"


def zt(x, mu, sd):
    return f"({S(Q(str(x)))}-({S(Q(str(mu)))}))/({S(Q(str(sd)))})"


def between(fn, key, p, up=True):
    """The true answer of fn(x) = p lies within half a unit of the key: fn is checked on both sides."""
    lo, hi = Q(str(key)) - half(key), Q(str(key)) + half(key)
    a, b = (lo, hi) if up else (hi, lo)
    return [f"N({fn(a)}, 25) < {S(p)}", f"N({fn(b)}, 25) > {S(p)}"]


def bt(n, p, ks):
    """Binomial probabilities added, as text for sympy."""
    p = S(p)
    return "(" + "+".join(f"binomial({n},{k})*{p}**{k}*(1-{p})**{n - k}" for k in ks) + ")"


def bp(n, p, ks):
    p = Q(p)
    return sum((math.comb(n, k) * p**k * (1 - p)**(n - k) for k in ks), Q(0))


def B_(n, p):
    return f"X \\sim \\mathrm{{B}}({n},\\ {n_(p)})"


def N_(mu, var):
    return f"\\mathrm{{N}}({n_(mu)},\\ {n_(var)})"


def reg(x, y):
    """Exact gradient and intercept of y on x."""
    n = len(x)
    mx, my = Q(sum(x), n), Q(sum(y), n)
    g = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx)**2 for a in x)
    return g, my - g * mx


def rtx(x, y):
    """The gradient of y on x as text for sympy."""
    n = len(x)
    s = lambda v: "(" + "+".join(f"({a})" for a in v) + ")"
    sxy, sxx = "(" + "+".join(f"({a})*({b})" for a, b in zip(x, y)) + ")", "(" + "+".join(f"({a})**2" for a in x) + ")"
    return f"(({n}*{sxy}-{s(x)}*{s(y)})/Rational({n}*{sxx}-{s(x)}**2,1))"


def ln(a, b, v="x", o="y"):
    """y = ax + b with decimals."""
    a, b = Q(a), Q(b)
    c = "" if a == 1 else "-" if a == -1 else n_(a)
    return f"{o} = {c}{v}" + (f" {'-' if b < 0 else '+'} {n_(abs(b))}" if b else "")


# --- figures ---------------------------------------------------------------
def hist(lo, w, fs, xl, yl, yStep=2):
    r = [[(lo + i * w, 0), (lo + i * w, f), (lo + (i + 1) * w, f), (lo + (i + 1) * w, 0)] for i, f in enumerate(fs)]
    return plane(x=(lo, lo + w * len(fs)), y=(0, max(fs) + yStep), regions=r, paths=r, data=True, xStep=w, yStep=yStep, xLabel=xl, yLabel=yl)


def smooth(kn):
    """A rising curve through the knots (monotone cubic)."""
    h = [b[0] - a[0] for a, b in zip(kn, kn[1:])]
    d = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(kn, kn[1:])]
    t = [d[0] * 0.6] + [2 * a * b / (a + b) for a, b in zip(d, d[1:])] + [d[-1] * 0.4]
    out = []
    for i, (a, b) in enumerate(zip(kn, kn[1:])):
        for j in range(16):
            u = j / 16
            out.append((round(a[0] + u * h[i], 4), round((1 + 2 * u) * (1 - u)**2 * a[1] + u * (1 - u)**2 * h[i] * t[i] + u * u * (3 - 2 * u) * b[1] + u * u * (u - 1) * h[i] * t[i + 1], 4)))
    return out + [tuple(map(float, kn[-1]))]


def cum(kn, xs, ys, xl):
    assert all((x - kn[0][0]) % xs == 0 and y % ys == 0 for x, y in kn), "a value to be read must lie on the grid"
    return plane(x=(kn[0][0], kn[-1][0]), y=(0, kn[-1][1]), paths=[smooth(kn)], data=True, xStep=xs, yStep=ys, xLabel=xl, yLabel="Cumulative frequency")


def boxes(rows, x, st, xl):
    return {"mode": "plane", "plane": {"x": list(x), "y": [0, 1], "xStep": st, "xLabel": xl, "boxes": [
        {**dict(zip(("min", "q1", "median", "q3", "max"), map(float, r[1:]))), **({"label": r[0]} if r[0] else {})} for r in rows]}}


def bars(xs, vals, step, yl):
    """A bar chart of a distribution over the whole numbers xs."""
    vals, step = [Q(str(v)) for v in vals], Q(str(step))
    assert all((v / step).q == 1 for v in vals), "a bar must end on a grid line"
    f = lambda v: round(float(v), 4)
    b = [[(x - 0.25, 0), (x - 0.25, f(v)), (x + 0.25, f(v)), (x + 0.25, 0)] for x, v in zip(xs, vals)]
    return plane(x=(xs[0] - 1, xs[-1] + 1), y=(0, f(max(vals) + step)), regions=b, paths=b, data=True, xStep=1, yStep=f(step), xLabel="x", yLabel=yl)


def bell(mu, sd, shades, x, step, xl):
    """A normal curve; shades = [(a, b)] with None for an open end."""
    lo, hi = map(float, x)
    g = lambda v: round(1 + math.exp(-((v - mu) / sd)**2 / 2), 4)
    ln_ = lambda a, b, n: [(round(a + (b - a) * i / n, 4), g(a + (b - a) * i / n)) for i in range(n + 1)]
    r = []
    for a, b in shades:
        a, b = lo if a is None else float(a), hi if b is None else float(b)
        r.append([(a, 1), *ln_(a, b, 40), (b, 1)])
    return plane(x=(lo, hi), y=(1, 2.2), data=True, xStep=step, yStep=100, xLabel=xl, paths=[ln_(lo, hi, 120)], regions=r)


def venn(a, c, b, out):
    pts, objs = {"o0": (0, 0), "o1": (3.4, 0)}, [circle("o0", 2.9), circle("o1", 2.9)]
    for j, (x, y, t) in enumerate(((-1.7, 2.75, "A"), (5.1, 2.75, "B"), (-1.25, -.3, a), (1.7, -.3, c), (4.65, -.3, b), (6.9, -2.3, out))):
        pts[f"a{j}"], pts[f"b{j}"] = (x - .17, y), (x + .17, y)
        objs.append(seg(f"a{j}", f"b{j}", str(t), bare=True))
    for i, (x, y) in enumerate(((-3.6, -4.1), (8.1, -4.1), (8.1, 4.5), (-3.6, 4.5))):
        pts[f"c{i}"] = (x, y)
    objs += [seg(f"c{i}", f"c{(i + 1) % 4}") for i in range(4)]
    for j in range(90):  # weight at the bottom: every number then sits above its stroke
        pts[f"w{j}"] = (1.7, -3)
    return geo_fig(pts, objs, height=190)


def tree(first, names, after, ends):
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


def dist(xs, ps, f=n_):
    """The table of a discrete random variable."""
    c = lambda v: v if isinstance(v, str) else f"${f(v)}$"
    return table(["$x$", *(f"${x}$" for x in xs)], [["$P(X = x)$", *(c(p) for p in ps)]])


# ---------------------------------------------------------------- A
A = Part("A", 1, "Populations and samples", "Before any calculation, ask who was measured and how these people or things were chosen.",
         "Name a sampling technique, find the numbers in a sample and see where a sample is not fair.",
         "In a stratified sample every group keeps its share of the population. In a systematic sample the step is the same from start to end.")


@A.kind("direct", 1, [(("Grade", "$10$", "$11$", "$12$"), (180, 120, 150), 60, 0, 1), (("Shift", "Morning", "Afternoon", "Night"), (160, 90, 110), 36, 0, 1), (("Village", "$A$", "$B$", "$C$"), (75, 200, 125), 80, 1, 0)])
def _(nm, g, n, i, j):
    T = sum(g)
    s = [Q(n * v, T) for v in g]
    assert all(v.q == 1 for v in s)
    names = {"Grade": ("students", "from grade "), "Shift": ("workers", "from the "), "Village": ("people", "from village ")}[nm[0]]
    lab = lambda k: names[1] + (nm[k + 1].lower() + " shift" if nm[0] == "Shift" else nm[k + 1])
    return N(f"The table shows the number of {names[0]} in each group. A stratified sample of ${n}$ {names[0]} is taken. How many more {names[0]} {lab(i)} than {lab(j)} are in the sample?" + table(list(nm), [["Number", *(f"${v}$" for v in g)]]),
             s[i] - s[j], [(g[i] - g[j], "stops-early", "That is the difference in the whole population, not in the sample."), (s[i], "stops-early", "That is the number for one group only. The difference is asked."), (0, "equal-shares", "This takes the same number from each group. In a stratified sample larger groups give more."), (s[i] + s[j], "added", "The two numbers were added. The difference is asked.")],
             f"The population is ${T}$, so each group gives the fraction ${F(n, T)} = {rat(Q(n, T))}$ of its members. The two numbers are ${rat(Q(n, T))} \\cdot {g[i]} = {s[i]}$ and ${rat(Q(n, T))} \\cdot {g[j]} = {s[j]}$. The difference is ${s[i] - s[j]}$.",
             "What fraction of the whole population is in the sample?", [eq(f"{S(Q(n, T))}*({g[i]}-{g[j]})", s[i] - s[j]), eq("+".join(map(str, g)), T)])


DEF = {"random": "In simple random sampling every person has the same chance, and chance alone decides who is chosen.",
       "convenience": "Convenience sampling takes the people who are easiest to reach.",
       "systematic": "Systematic sampling goes through a list in equal steps, for example every tenth name.",
       "stratified": "In stratified sampling the people inside each group are chosen at random.",
       "quota": "In quota sampling the interviewer fills fixed numbers from each group without random choice."}


@A.kind("explain", 1, [("A student stands at the school gate and asks the first $30$ people who walk past.", "convenience", ("random", "systematic", "quota")),
                       ("An interviewer must speak to $20$ men and $20$ women. She stops people in the street until she has enough of each.", "quota", ("stratified", "random", "systematic")),
                       ("A club has $60$ juniors and $90$ seniors. A computer picks $10$ of the juniors and $15$ of the seniors by chance.", "stratified", ("quota", "systematic", "convenience"))])
def _(t, k, w):
    return E(f"{t} Name the sampling technique. Write one of these words: random, convenience, systematic, stratified, quota.", k, [(x, "technique", DEF[x] + " That is not what happens here.") for x in w],
             DEF[k] + " That is what happens here.", "Are there groups? If so, who decides which people inside a group are taken?", None)


@A.kind("reverse", 2, [(3, 29, 10, 113), (4, 29, 9, 69), (2, 22, 7, 97)])
def _(i, a, j, b):
    k = Q(b - a, j - i)
    v = a - (i - 1) * k
    assert k.q == 1 and 0 < v <= k
    o = lambda n: {2: "second", 3: "third", 4: "fourth", 7: "seventh", 9: "ninth", 10: "tenth"}[n]
    return N(f"The members of a club are numbered $1$, $2$, $3$ and so on. A systematic sample is taken from the list. The {o(i)} member chosen has number ${a}$ and the {o(j)} has number ${b}$. Find the number of the first member chosen.", v,
             [(k, "stops-early", "That is the step between two chosen members."), (v + k, "one-step-short", "That is the second member chosen. Go back one more step."), (1, "starts-at-one", "The start is chosen at random. It does not have to be $1$."), (a, "stops-early")],
             f"From the {o(i)} to the {o(j)} there are ${j - i}$ equal steps, so one step is $\\frac{{{b} - {a}}}{{{j - i}}} = {k}$. The first number is ${a} - {i - 1} \\cdot {k} = {v}$.",
             "How many equal steps are there between the two members that you know?", [eq(f"{v}+{i - 1}*{k}", a), eq(f"{v}+{j - 1}*{k}", b)])


def draw(xs, n, k, rep, rng):
    """The k-th member chosen; rep and rng say which rule is followed."""
    out = []
    for x in xs:
        if (rng and not 1 <= x <= n) or (rep and x in out):
            continue
        out.append(x)
        if len(out) == k:
            return x


@A.kind("multi-step", 2, [(60, (83, 47, 12, 47, 12, 28, 60, 33), 4), (45, (31, 8, 77, 31, 52, 19, 44, 8, 25, 16), 5), (75, (64, 90, 23, 64, 81, 23, 57, 38, 6, 11), 4)])
def _(n, xs, k):
    v = draw(xs, n, k, 1, 1)
    good = [x for i, x in enumerate(xs) if x <= n and x not in xs[:i]]
    return N(f"${n}$ people are numbered from $1$ to ${n}$. For a simple random sample without repeats a computer gives these random numbers from $1$ to $99$, in this order: " + ", ".join(f"${x}$" for x in xs) + f". Find the number of the {'fourth' if k == 4 else 'fifth'} person chosen.", v,
             [(draw(xs, n, k, 0, 0), "no-rule", "This counts every number in the list. Some of them cannot be used."), (draw(xs, n, k, 1, 0), "out-of-range", f"A number greater than ${n}$ was counted. Nobody has that number."), (draw(xs, n, k, 0, 1), "repeat", "The same person was counted twice.")],
             f"Leave out numbers greater than ${n}$ and numbers that came before. The people chosen are " + ", ".join(f"${x}$" for x in good[:k]) + f". The last of these is ${v}$.",
             "Which numbers belong to nobody, and which came before?", [eq("+".join(f"Piecewise((1,({x}<={n})),(0,True))" for x in dict.fromkeys(xs[:xs.index(v) + 1])), k)])


ORD = {5: "fifth", 6: "sixth", 8: "eighth"}


@A.kind("compare", 2, [(100, 5, 43, 68), (240, 8, 21, 61), (90, 6, 25, 45)])
def _(T, k, a, b):
    same = a % k == b % k
    ra, rb = a % k or k, b % k or k
    return N(f"The members of a club are numbered from $1$ to ${T}$. A systematic sample takes every {ORD[k]} member, starting from a random number from $1$ to ${k}$. Find the probability that members ${a}$ and ${b}$ are both in the sample.", Q(1, k) if same else 0,
             [(Q(1, k * k), "as-independent", "The two choices are not independent. The start decides everything."), (Q(1, k), "one-only", "That is the probability for one of them alone. Check the starts of both."), (Q(2, k), "added", "The two probabilities were added. Both members are needed at the same time."), (0, "never-both", "One start does reach both of them."), (Q(1, 2), "two-outcomes", "The outcomes “both” and “not both” are not equally likely. Count the possible starts.")],
             f"Member ${a}$ is chosen only when the start is ${ra}$. Member ${b}$ is chosen only when the start is ${rb}$. " + (f"It is the same start, one of ${k}$, so the probability is ${rat(Q(1, k))}$." if same else "These are different starts, so both can never be chosen. The probability is $0$."),
             f"From which start is member ${a}$ reached? Ask the same for member ${b}$.", [eq(f"Rational(1,{k})*Piecewise((1, Eq(Mod({a},{k}),Mod({b},{k}))),(0,True))", Q(1, k) if same else 0)], f=fr)


@A.kind("multi-step", 3, [("are under $30$ years old", 40, 140, 200, 60, 30), ("live in the centre", 25, 120, 150, 80, 40), ("own a car", 70, 50, 200, 20, 50)])
def _(g, share, k, n, a, b):
    s = Q(share, 100)
    v, naive = s * a + (1 - s) * b, Q(k, n) * a + (1 - Q(k, n)) * b
    return E(f"In a town ${share}\\%$ of the people {g}. In a convenience sample of ${n}$ people, ${k}$ {g}. In the sample ${a}\\%$ of these ${k}$ people and ${b}\\%$ of the others want a new bus line. Use the true share of each group to estimate the percentage of the whole town that wants the bus line.", pc(v),
             [(pc(naive), "sample-share", "This uses the shares in the sample, and the sample does not have the same shares as the town."), (pc(Q(a + b, 2)), "simple-average", "The two groups are not equally large in the town."), (pc(s * b + (1 - s) * a), "swapped-weights", "The weights of the two groups are swapped.")],
             f"In the town the groups make up ${share}\\%$ and ${100 - share}\\%$. The estimate is ${n_(s)} \\cdot {a} + {n_(1 - s)} \\cdot {b} = {n_(v)}$, so ${n_(v)}\\%$.",
             "How large is each group in the town, not in the sample?", [eq(f"({share}*{a}+(100-{share})*{b})/Integer(100)", v)])


# ---------------------------------------------------------------- B
B = Part("B", 1, "Histograms, cumulative frequency and box plots", "Decide first what the vertical axis counts: one class, or everything up to a value.",
         "Read a histogram, a cumulative frequency graph and a box plot, and compare two groups.",
         "On a cumulative frequency graph the median is read at $\\frac{n}{2}$ and the quartiles at $\\frac{n}{4}$ and $\\frac{3n}{4}$.")


@B.kind("figure", 1, [(0, 10, (10, 12, 4, 2, 14), "Age (years)", "t"), (10, 5, (12, 10, 8, 6, 4), "Time (minutes)", "t"), (0, 20, (4, 6, 8, 12, 14, 6), "Distance (km)", "d")])
def _(lo, w, fs, xl, v):
    n, c, k = sum(fs), 0, 0
    while c + fs[k] < Q(n, 2):
        c += fs[k]
        k += 1
    it = lambda i: f"${lo + i * w} \\le {v} < {lo + (i + 1) * w}$"
    top = fs.index(max(fs))
    cs = [sum(fs[:i + 1]) for i in range(k + 1)]
    what = {"Age (years)": "ages $t$, in years, of", "Time (minutes)": "journey times $t$, in minutes, of", "Distance (km)": "distances $d$, in km, travelled by"}[xl]
    wr = [(it(top), "modal-class", "That is the modal class, the one with the highest bar."), *([(it(len(fs) // 2), "middle-of-axis", "That is in the middle of the axis. The median is in the middle of the data.")] if len(fs) % 2 else []), (it(k + 1), "next-class", "Half of the data is reached before this class."), (it(k - 1), "next-class", "Up to the end of this class there is less than half of the data."), (it(k + 2), "next-class", "Much more than half of the data is reached before this class.")]
    return E(f"The histogram shows the {what} ${n}$ people. Find the class that contains the median. Write it as an inequality for ${v}$, in the form $a \\le {v} < b$.", it(k), wr,
             f"In order of size, the median lies halfway between value number ${n // 2}$ and value number ${n // 2 + 1}$. Adding the bars from the left gives ${',\\ '.join(map(str, cs))}$, so both values lie in the class {it(k)}.",
             "Add the bars from the left until you reach half of the data.", [f"{'+'.join(map(str, fs[:k])) or 0} < {S(Q(n, 2))}", f"{'+'.join(map(str, fs[:k + 1]))} >= {n // 2 + 1}"], hist(lo, w, fs, xl, "Frequency"))


@B.kind("stripped-drill", 1, [((0, 10), (5, 12, 18, 9), 2, "t"), ((20, 5), (8, 14, 11, 7), 1, "m"), ((100, 20), (6, 9, 15, 10), 2, "h")])
def _(ax, fs, i, v):
    a, w = ax
    lo, hi, c = a + i * w, a + (i + 1) * w, sum(fs[:i + 1])
    rows = [[f"${a + j * w} \\le {v} < {a + (j + 1) * w}$", f"${f}$"] for j, f in enumerate(fs)]
    return E(f"A cumulative frequency graph is drawn from this table. Write down the coordinates of the point that is plotted for the class ${lo} \\le {v} < {hi}$." + table(["Class", "Frequency"], rows), pair(hi, c),
             [(pair(Q(lo + hi, 2), c), "midpoint", "The count is complete only at the end of the class, not in the middle."), (pair(hi, fs[i]), "not-cumulative", "That is the frequency of one class. Add all the classes before it."), (pair(lo, c), "lower-end", "At the lower end of the class these values are not counted yet.")],
             f"Up to the value ${hi}$ there are ${' + '.join(map(str, fs[:i + 1]))} = {c}$ values. The point is $({hi},\\ {c})$.",
             "At which value are all the data of this class counted?", [eq("+".join(map(str, fs[:i + 1])), c), eq(f"{a}+{i + 1}*{w}", hi)])


@B.kind("figure", 2, [([(0, 0), (20, 20), (30, 40), (40, 60), (60, 80)], 5, 10, "Time (minutes)"), ([(0, 0), (10, 30), (25, 60), (35, 90), (50, 120)], 5, 10, "Mark"), ([(40, 0), (55, 50), (60, 100), (70, 150), (90, 200)], 5, 25, "Mass (kg)")])
def _(kn, xs, ys, xl):
    n, (q1, md, q3) = kn[-1][1], (kn[1][0], kn[2][0], kn[3][0])
    return N(f"The cumulative frequency graph shows data for ${n}$ people. Find the interquartile range.", q3 - q1,
             [(n // 2, "count-not-value", "That is a number of people. Read the values on the horizontal axis and subtract them."), (md, "stops-early", "That is the median."), (kn[-1][0] - kn[0][0], "range", "That is the range of all the data."), (q3, "stops-early", "That is the upper quartile. The lower quartile still has to be subtracted.")],
             f"The quartiles are at the cumulative frequencies ${n // 4}$ and ${3 * n // 4}$. The graph gives $Q_1 = {q1}$ and $Q_3 = {q3}$, so the interquartile range is ${q3} - {q1} = {q3 - q1}$.",
             "At which heights on the vertical axis do you read the two quartiles?", [eq(f"{q3}-{q1}", q3 - q1), eq(f"Rational({n},4)", kn[1][1]), eq(f"Rational(3*{n},4)", kn[3][1])], cum(kn, xs, ys, xl))


@B.kind("reverse", 2, [([(20, 0), (40, 20), (50, 50), (65, 80), (80, 100)], 5, 10, 20, "Mark", "The marks of ${n}$ students are shown. The best ${p}\\%$ get a certificate. Estimate the lowest mark that gets a certificate."),
                       ([(0, 0), (10, 18), (15, 30), (20, 42), (40, 60)], 5, 6, 30, "Time (minutes)", "The graph shows the parking times of ${n}$ cars. The ${p}\\%$ of cars that stay longest pay more. Estimate, in minutes, the shortest time for which a driver pays more."),
                       ([(100, 0), (120, 20), (150, 100), (170, 180), (200, 200)], 10, 20, 10, "Mass (g)", "The graph shows the masses of ${n}$ apples. The heaviest ${p}\\%$ are sold as large. Estimate, in grams, the least mass of a large apple.")])
def _(kn, xs, ys, p, xl, t):
    n, lo, hi = kn[-1][1], kn[0][0], kn[-1][0]
    c = n * (100 - p) // 100
    at = {y: x for x, y in kn}
    return N(t.replace("{n}", str(n)).replace("{p}", str(p)), at[c],
             [(at[n * p // 100], "other-boundary"), (lo + Q((hi - lo) * (100 - p), 100), "x-axis-percent"), (c, "count-not-value", "That is a cumulative frequency. The answer is read on the horizontal axis.")],
             f"The top ${p}\\%$ is ${n * p // 100}$ of the ${n}$, so ${n} - {n * p // 100} = {c}$ are below the boundary. At the cumulative frequency ${c}$ the graph gives ${at[c]}$.",
             "How many of the data values are below the boundary?", [eq(f"{n}*(1-Rational({p},100))", c)], cum(kn, xs, ys, xl))


@B.kind("reverse", 2, [((10, 20, 30, 40, 55), (5, 75), 5, 1, "Mass (kg)"), ((30, 40, 46, 52, 60), (26, 64), 2, 0, "Speed (km/h)"), ((4, 12, 16, 20, 30), (0, 34), 2, 1, "Time (minutes)")])
def _(b, x, st, up, xl):
    q1, md, q3 = b[1:4]
    i = q3 - q1
    v = q3 + Q(3, 2) * i if up else q1 - Q(3, 2) * i
    s = 1 if up else -1
    e = q3 if up else q1
    return N(f"A value is an outlier if it is more than $1.5$ times the interquartile range above the upper quartile or below the lower quartile. For the box plot shown, find the {'greatest' if up else 'least'} possible value that is not an outlier.", v,
             [(e + s * i, "factor-lost", "The interquartile range was not multiplied by $1.5$."), (md + s * Q(3, 2) * i, "from-median", "The distance is measured from the quartile, not from the median."), (b[4] if up else b[0], "data-end", "That is the end of the data. The boundary can lie further out."), (e + s * Q(3, 2) * (b[4] - b[0]), "range", "The range was used in place of the interquartile range.")],
             f"The quartiles are ${q1}$ and ${q3}$, so the interquartile range is ${i}$ and $1.5 \\cdot {i} = {n_(Q(3, 2) * i)}$. The boundary is ${e} {'+' if up else '-'} {n_(Q(3, 2) * i)} = {n_(v)}$. A value on the boundary is not an outlier.",
             "Read the two ends of the box. How long is the box?", [eq(f"{e}+({s})*Rational(3,2)*({q3}-{q1})", v)], boxes([(None, *b)], x, st, xl))


@B.kind("compare", 2, [((10, 20, 30, 40, 50), (15, 30, 40, 45, 60), 80, 2, "median", 1), ((10, 25, 30, 40, 55), (5, 15, 25, 30, 45), 120, 2, "median", 3), ((5, 10, 20, 25, 40), (15, 25, 35, 40, 50), 60, 1, "lower quartile", 1)])
def _(a, b, n, i, nm, k):
    v = Q(n * k, 4)
    assert a[4 - k] == b[i]
    return N(f"The box plots show the journey times of two bus lines. Line $A$ has data for ${n}$ journeys. About how many of the journeys on line $A$ took longer than the {nm} of line $B$?", v,
             [(n - v, "complement", "That is the number of journeys that took less time."), (Q(n, 2), "own-median", "Half of the journeys are longer than the median of their own line. Read the value for line $B$ on line $A$."), (b[i], "value-not-count", f"That is the {nm} of line $B$ in minutes, not a number of journeys."), (n, "all", "Some journeys on line $A$ were shorter.")],
             f"The {nm} of line $B$ is ${b[i]}$ minutes. On line $A$ this is the {'upper' if k == 1 else 'lower'} quartile, so about ${25 * k}\\%$ of its journeys took longer: ${n_(Q(k, 4))} \\cdot {n} = {v}$.",
             f"Read the {nm} of line $B$. Which part of the box plot of line $A$ has the same value?", [eq(f"Rational({k},4)*{n}", v), eq(str(a[4 - k]), b[i])], boxes([("A", *a), ("B", *b)], (0, 65), 5, "Time (minutes)"))


# ---------------------------------------------------------------- C
C = Part("C", 1, "Centre and spread", "Ask what each number measures: the middle of the data, or how far the data spread. Standard deviations here divide by $n$.",
         "Work with the mean, the median and the standard deviation, and see how a change of the data changes them.",
         "Adding a number moves the mean and leaves the standard deviation alone. Multiplying by $a$ multiplies the standard deviation by $|a|$ and the variance by $a^2$.")


@C.kind("find-the-mistake", 1, [("Omar", Q("34.6"), 10, "upper"), ("Lea", Q("17.2"), 5, "lower"), ("Tuya", Q("62.5"), 20, "upper")])
def _(nm, u, w, side):
    s = -1 if side == "upper" else 1
    v = u + s * Q(w, 2)
    return N(f"{nm} estimates a mean from a grouped frequency table. All the classes have width ${w}$. {nm} uses the {side} end of each class in place of the midpoint and gets ${n_(u)}$. Find the correct estimate.", v,
             [(u + s * w, "whole-class", "The midpoint is half a class away from the end, not a whole class."), (u - s * Q(w, 2), "wrong-way", f"The {side} ends are {'greater' if s < 0 else 'less'} than the midpoints, so the correction goes the other way."), (u, "no-change", "Every value that was used is wrong by the same amount, so the mean is wrong too.")],
             f"Each midpoint is ${n_(Q(w, 2))}$ {'less' if s < 0 else 'more'} than the {side} end. When every value changes by the same number, the mean changes by that number: ${n_(u)} {'-' if s < 0 else '+'} {n_(Q(w, 2))} = {n_(v)}$.",
             "By how much is every value that was used wrong?", [eq(f"{S(u)}+({s})*Rational({w},2)", v)])


@C.kind("reverse", 2, [((0, 10), (4, 15, 6, 5), 1, Q(19), "t"), ((0, 4), (4, 12, 6, 8), 1, Q("8.4"), "d"), ((20, 20), (4, 11, 5, 10), 1, Q(64), "m")])
def _(ax, fs, j, mean, v):
    a, w = ax
    mid = [Q(2 * a + (2 * i + 1) * w, 2) for i in range(4)]
    k = fs[j]
    n0, t0 = sum(fs) - k, sum(x * f for i, (x, f) in enumerate(zip(mid, fs)) if i != j)
    rows = [[f"${a + i * w} \\le {v} < {a + (i + 1) * w}$", "$k$" if i == j else f"${f}$"] for i, f in enumerate(fs)]
    lo = [x - Q(w, 2) for x in mid]
    # the same equation with upper class ends, when it gives a sensible number
    up = [x + Q(w, 2) for x in mid]
    bad = (sum(x * f for i, (x, f) in enumerate(zip(up, fs)) if i != j) - mean * n0) / (mean - up[j]) if mean != up[j] else None
    return N(f"The estimate of the mean from this table is ${n_(mean)}$. Find the value of $k$." + table(["Class", "Frequency"], rows), k,
             [(sum(fs), "stops-early", "That is the total frequency with $k$ included."), (bad if bad and 0 < bad < 60 and bad.q == 1 else None, "class-end", "The upper ends of the classes were used in place of the midpoints."), (Q(n0, 3), "average-frequency", "The missing frequency does not have to be the mean of the others."), (n0, "stops-early", "That is the sum of the other frequencies."), (mean, "mean-not-frequency", "That is the mean itself.")],
             f"The midpoints are ${',\\ '.join(n_(x) for x in mid)}$. So $\\frac{{{n_(t0)} + {n_(mid[j])}k}}{{{n0} + k}} = {n_(mean)}$. This gives ${n_(t0)} + {n_(mid[j])}k = {n_(mean * n0)} + {n_(mean)}k$ and $k = {k}$.",
             "Write the mean as a fraction with $k$ in the numerator and in the denominator.", [eq("(" + "+".join(f"{S(x)}*{f}" for x, f in zip(mid, fs)) + f")/({'+'.join(map(str, fs))})", mean)])


@C.kind("multi-step", 2, [((0, 1, 2, 3, 4, 5), (6, 9, 12, 7, 4, 2), "goals", "the number of goals in each of $40$ matches", 1), ((1, 2, 3, 4, 5, 6), (3, 4, 5, 8, 14, 6), "books", "the number of books that each of $40$ people read last month", -1), ((10, 12, 14, 16, 18, 20), (5, 8, 11, 9, 4, 3), "kilometres", "the length, in kilometres, of each of $40$ walks", 0)])
def _(xs, fs, a, b, side):
    n = sum(fs)
    mu = Q(sum(x * f for x, f in zip(xs, fs)), n)
    var = sum(f * (x - mu)**2 for x, f in zip(xs, fs)) / n
    sd = math.sqrt(var)
    ok = (lambda x: x > mu + sd) if side == 1 else (lambda x: x < mu - sd) if side == -1 else (lambda x: abs(x - mu) < sd)
    v = Q(100 * sum(f for x, f in zip(xs, fs) if ok(x)), n)
    what = ["are less than one standard deviation from the mean", "are more than one standard deviation above the mean", "are more than one standard deviation below the mean"][side]
    good = [x for x in xs if ok(x)]
    model = {1: Q(16), -1: Q(16), 0: Q(68)}[side]
    vx = f"(({'+'.join(f'{f}*{x}**2' for x, f in zip(xs, fs))})/Integer({n})-({S(mu)})**2)"
    return E(f"The table shows {b}. Use technology to find the mean and the standard deviation. What percentage of the ${n}$ values {what}?" + table([a.capitalize(), *(f"${x}$" for x in xs)], [["Frequency", *(f"${f}$" for f in fs)]]), pc(v),
             [(pc(sum(f for x, f in zip(xs, fs) if ok(x))), "count-not-percent", "That is the number of values. Turn it into a percentage."), (pc(model), "normal-rule", "That is the rule for a normal distribution. Here the values have to be counted."), (pc(100 - v), "complement", "That is the percentage of the other values."), (pc(Q(100 * len(good), len(xs))), "values-not-frequencies", "The different values were counted, not their frequencies.")],
             f"A calculator gives $\\bar{{x}} = {n_(mu)}$ and $\\sigma \\approx {sf(sd)}$. The values that fit are ${',\\ '.join(map(str, good))}$, with total frequency ${sum(f for x, f in zip(xs, fs) if ok(x))}$. This is ${n_(v)}\\%$ of ${n}$.",
             "Find the mean plus or minus one standard deviation. Which values lie in the part that is asked?",
             [eq(f"({'+'.join(f'{f}*{x}' for x, f in zip(xs, fs))})/Integer({n})", mu), *[f"({x}-{S(mu)})**2 {'>' if (abs(x - mu) > sd) else '<'} {vx}" for x in xs], eq(f"100*({'+'.join(str(f) for x, f in zip(xs, fs) if ok(x))})/Integer({n})", v)])


@C.kind("reverse", 2, [("reduced by $20\\%$", Q("0.8"), 3, 6), ("increased by $50\\%$", Q("1.5"), 4, 9), ("reduced by $10\\%$", Q("0.9"), 2, Q("4.5"))])
def _(t, a, c, s):
    o = Q(s) / a
    return N(f"All the prices in a shop, in euros, are {t}. Then ${c}$ euros for delivery is added to each price. The final prices have a standard deviation of ${n_(s)}$ euros. Find the variance of the original prices.", o**2,
             [(o, "sd-not-variance", "That is the standard deviation of the original prices. The variance is its square."), (Q(s)**2 / a, "factor-not-squared", "The variance is multiplied by the square of the factor."), ((Q(s) * a)**2, "wrong-direction", "The change was made again, not undone."), (((Q(s) - c) / a)**2, "shift-counted", "Adding the same number to every price does not change the spread.")],
             f"The added ${c}$ euros does not change the spread. The factor is ${n_(a)}$, so the original standard deviation was ${n_(s)} \\div {n_(a)} = {n_(o)}$ and the variance was ${n_(o)}^2 = {n_(o**2)}$.",
             "Which of the two changes affects the spread?", [eq(f"({S(o**2)})*({S(a)})**2", Q(s)**2)])


@C.kind("multi-step", 3, [(4, 6, 7, 8), (3, 8, 8, 12), (10, 13, 14, 9)])
def _(mo, md, mean, rg):
    e = mo + rg
    d = 5 * mean - 2 * mo - md - e
    assert md < d < e
    return N(f"Five positive integers are written in order, from least to greatest. Their only mode is ${mo}$, their median is ${md}$, their mean is ${mean}$ and their range is ${rg}$. Find the fourth integer.", d,
             [(e, "stops-early", "That is the greatest of the five integers."), (5 * mean - 2 * mo - md - rg, "range-as-greatest", "The range is not the greatest number. It is the greatest minus the least."), (5 * mean - mo - md - e, "mode-once", "The mode has to be there at least twice."), (Q(md + e, 2), "halfway", "The fourth integer does not have to be halfway between the third and the fifth."), (d + 1, "arith", "Check that the five numbers have the correct total.")],
             f"The mode ${mo}$ is less than the median, so the first two integers are both ${mo}$. The greatest is ${mo} + {rg} = {e}$. The total is $5 \\cdot {mean} = {5 * mean}$, so the fourth is ${5 * mean} - {mo} - {mo} - {md} - {e} = {d}$.",
             "Where must the two equal numbers stand if the mode is less than the median?", [eq(f"Rational({mo}+{mo}+{md}+{d}+{e},5)", mean), eq(f"{e}-{mo}", rg), f"{md} < {d}", f"{d} < {e}"])


# ---------------------------------------------------------------- D
D = Part("D", 1, "Correlation and the regression line of $y$ on $x$".replace("$", ""), "The number $r$ measures how close the points are to a straight line. The regression line predicts $y$ from $x$.",
         "Read and find $r$, use the regression line and know when a prediction can be trusted.",
         "The regression line always passes through the mean point $(\\bar{x},\\ \\bar{y})$.")


@D.kind("figure", 1, [((1, 9), Q(-1, 2), (0, 2, 4, 8, 10), (0, 12), (0, 10)), ((-1, 0), 2, (1, 2, 3, 5, 6), (0, 8), (0, 12)), ((0, 11), -3, (0, 1, 2, 3), (0, 6), (0, 12))])
def _(p, g, xs, x, y):
    b = {Q(-1, 2): 9, 2: 0, -3: 11}[g]
    pts = [(v, float(g * v + b)) for v in xs]
    k = 1 if g > 0 else -1
    return N("Write down the value of the correlation coefficient $r$ for the data in the scatter diagram.", k,
             [(g, "gradient", "That is the gradient of the line. The size of $r$ does not depend on how steep the line is."), (-k, "wrong-sign", "The sign of $r$ shows whether the points rise or fall."), (0, "no-correlation", "$r = 0$ means that there is no linear pattern. Here the points lie on a line."), (-Q(g), "gradient", "The size of $r$ does not depend on the gradient, and it is never greater than $1$.")],
             f"All the points lie exactly on one straight line, and the line {'rises' if k > 0 else 'falls'}. So $r = {k}$. The gradient does not matter.",
             "How close are the points to a straight line? Do they rise or fall?", [eq(f"{rtx(xs, [S(g * v + b) for v in xs])}*{rtx([S(g * v + b) for v in xs], xs)}", 1), f"{S(g)} {'>' if k > 0 else '<'} 0"],
             plane(x=x, y=y, points=pts, data=True, xStep=1, yStep=1, xLabel="x", yLabel="y"))


@D.kind("reverse", 2, [((2, 4, 6, 8), (1, -1, -1, 1), 2, 3, 2), ((3, 5, 8, 10), (-1, 1, 1, -1), 4, -6, 1), ((10, 20, 30, 40), (1, -2, 1, 0), Q(-1, 2), 40, 2)])
def _(xs, e, a, b, i):
    ys = [a * x + b + d for x, d in zip(xs, e)]
    g, c = reg(xs, ys)
    assert g == a and c == b
    p, mx, my = ys[i], Q(sum(xs), 4), Q(sum(ys), 4)
    r = sum(ys) - p
    return N(f"The regression line of $y$ on $x$ for the data in the table is ${ln(a, b)}$. Find the value of $p$." + table(["$x$", *(f"${x}$" for x in xs)], [["$y$", *("$p$" if j == i else m(v) for j, v in enumerate(ys))]]), p,
             [(a * xs[i] + b, "point-on-line", "This puts the data point on the line. Data points do not have to lie on the regression line."), (my, "stops-early", "That is the mean of the four $y$-values."), (Q(r, 3), "average-of-rest", "That is the mean of the other three $y$-values."), (my * 4, "stops-early", "That is the sum of all four $y$-values.")],
             f"The line passes through the mean point. $\\bar{{x}} = {n_(mx)}$, so $\\bar{{y}} = {n_(Q(a) * mx + b)}$. The $y$-values add up to $4 \\cdot {n_(my)} = {n_(4 * my)}$, so $p = {n_(4 * my)} - {n_(r)} = {n_(p)}$.",
             "Which point does every regression line pass through?", [eq(f"{S(a)}*Rational({'+'.join(map(str, xs))},4)+({b})", my), eq(f"({'+'.join(f'({S(v)})' for v in ys)})/4", my), eq(rtx(xs, [S(v) for v in ys]), a)])


@D.kind("compare", 2, [("The number of drinks sold from a machine and the temperature in degrees Celsius have correlation coefficient $r = {r}$. The machine starts every day with $200$ drinks. The temperatures are changed to degrees Fahrenheit, and the number sold is replaced by the number left in the machine.", Q("0.86"), -1, Q("1.8"), "The number left falls when the number sold rises, so one direction is reversed. A change to degrees Fahrenheit does not reverse it."),
                       ("The times of runners in a race, in minutes, and their hours of training in a week have correlation coefficient $r = {r}$. The times are changed to hours, and $2$ hours are added to every training time.", Q("-0.72"), 1, Q(1, 60), "Dividing by $60$ and adding $2$ keep the order of the values, so no direction is reversed."),
                       ("The number of wrong answers in a test of $40$ questions and the hours of sleep before it have correlation coefficient $r = {r}$. Every question was answered. The wrong answers are replaced by the number of correct answers, and the hours of sleep are changed to minutes.", Q("-0.64"), -1, 60, "The number of correct answers falls when the number of wrong answers rises, so one direction is reversed. A change to minutes does not reverse it.")])
def _(t, r, s, k, why):
    return N(t.replace("{r}", n_(r)) + " Write down the new value of $r$.", s * r,
             [(-s * r, "direction", "Look again at which variables change direction."), (s * (1 - abs(r)), "one-minus", "$r$ is not a probability. Do not subtract it from $1$."), (s * r * k if (s * r * k * 10000).q == 1 else 0, "scaled", "A change of units does not change the size of $r$."), (s * r / 2, "scaled", "A change of units does not change the size of $r$.")],
             f"A change of units or of the starting point does not change the size of $r$. {why} The new value is $r = {n_(s * r)}$.",
             "Does either variable now rise when it fell before?", [eq(f"({s})*({S(r)})", s * r), f"Abs({S(s * r)}) <= 1"])


@D.kind("figure", 2, [((2, 3, 5, 6, 8, 9), (1, -1, 0, 0, -1, 1), 1, 3, (0, 12), (0, 14), 2, 9), ((3, 4, 6, 7, 9, 10), (-1, 1, 0, 0, 1, -1), -1, 14, (0, 12), (0, 14), 3, 10), ((1, 2, 4, 5, 7, 8), (1, -1, 0, 0, -1, 1), Q(3, 2), Q(1, 2), (0, 10), (0, 16), 1, 8)])
def _(xs, e, a, b, x, y, lo, hi):
    ys = [a * v + b + d for v, d in zip(xs, e)]
    assert reg(xs, ys) == (a, b)
    u, v = sorted((a * lo + b, a * hi + b))
    it = lambda p, q, z="y": f"${n_(p)} \\le {z} \\le {n_(q)}$"
    st0 = sorted((Q(b), a * hi + b))
    return E(f"The scatter diagram shows some data and the regression line ${ln(a, b)}$. The line is used only inside the range of the $x$-values in the data. Find the range of the predicted values of $y$. Write it in the form $p \\le y \\le q$.", it(u, v),
             [(it(lo, hi), "x-range", "That is the range of $x$. Put these two values into the line."), (it(min(ys), max(ys)), "data-range", "These are the least and the greatest $y$ of the data points. Predictions lie on the line."), (it(*st0), "extrapolation", f"Values of $x$ below ${lo}$ are outside the data. The line may not be used there."), (it(u - 1, v + 1), "arith", "Put the two ends into the equation of the line again.")],
             f"In the data $x$ goes from ${lo}$ to ${hi}$. The line gives ${n_(a * lo + b)}$ at $x = {lo}$ and ${n_(a * hi + b)}$ at $x = {hi}$. So {it(u, v)}.",
             "What are the least and the greatest $x$ in the data?", [eq(f"{S(a)}*{lo}+{S(b)}", a * lo + b), eq(f"{S(a)}*{hi}+{S(b)}", a * hi + b)],
             plane(x=x, y=y, points=[(p, float(q)) for p, q in zip(xs, ys)], lines=[(a, b)], data=True, xStep=1, yStep=1, xLabel="x", yLabel="y"))


@D.kind("multi-step", 2, [("hours of practice $x$ and the test score $y$ of six students", (2, 3, 5, 6, 8, 10), (31, 38, 45, 52, 60, 69), 7, "the score of a student with ${x}$ hours of practice"),
                          ("age $x$ in years and the battery life $y$ in hours of six phones of one kind", (1, 2, 3, 5, 6, 8), (19, 17, 16, 12, 11, 6), 4, "the battery life in hours of a phone that is ${x}$ years old"),
                          ("temperature $x$ in degrees Celsius and the number of visitors $y$, in hundreds, on six days at a pool", (12, 15, 19, 22, 26, 30), (5, 9, 10, 15, 17, 22), 20, "the number of visitors, in hundreds, on a day of ${x}$ degrees")])
def _(t, xs, ys, x0, q):
    a, b = reg(xs, ys)
    c, d = reg(ys, xs)
    v = a * x0 + b
    k = min(range(6), key=lambda i: abs(xs[i] - x0))
    sg_ = "-" if b < 0 else "+"
    return G(f"The table shows the {t}. Use technology to find the regression line of $y$ on $x$ and use it to estimate {q.replace('{x}', str(x0))}. {SF3}" + table(["$x$", *(f"${x}$" for x in xs)], [["$y$", *(f"${y}$" for y in ys)]]), v,
             [((x0 - d) / c, "other-line", "This uses the line of $x$ on $y$. To predict $y$ you need the line of $y$ on $x$."), (a * x0, "intercept-lost", "The constant term of the line is missing."), (Q(sum(ys), 6), "mean", "That is the mean of the $y$-values. Use the line at the given $x$."), (str(ys[k]), "nearest", "That is the $y$-value of one data point close to this $x$. Use the line.")],
             f"A calculator gives $y \\approx {sf(a, 4)}x {sg_} {sf(abs(b), 4)}$. At $x = {x0}$, with the values not rounded, $y = @v$, so the estimate is $@a$. The value $x = {x0}$ is inside the data.",
             "Enter the two lists, find $a$ and $b$ in $y = ax + b$, then put in the value of $x$.", [near(f"Rational({'+'.join(map(str, ys))},6)+{rtx(xs, ys)}*({x0}-Rational({'+'.join(map(str, xs))},6))", sf(v))])


@D.kind("explain", 3, [((1, 2, 3, 4, 5), (6, 3, 2, 3, 6)), ((2, 4, 6, 8), (1, 5, 5, 1)), ((10, 20, 30, 40, 50), (7, 13, 15, 13, 7))])
def _(xs, ys):
    assert reg(xs, ys)[0] == 0
    return N("Find the correlation coefficient $r$ between $x$ and $y$." + table(["$x$", *(f"${x}$" for x in xs)], [["$y$", *(f"${y}$" for y in ys)]]), 0,
             [(1, "curve-as-line", "$r = 1$ needs all the points on a rising straight line. These points follow a curve."), (-1, "curve-as-line", "$r = -1$ needs all the points on a falling straight line. These points follow a curve."), (Q(1, 2), "half", "The rising part and the falling part do not give one half. They cancel each other.")],
             f"The $y$-values are symmetric about the middle $x = {n_(Q(xs[0] + xs[-1], 2))}$. The rising part and the falling part cancel, so $r = 0$. There is a clear pattern, but it is not linear.",
             "Imagine the points. Is there a symmetry?", [eq(rtx(xs, ys), 0)])


# ---------------------------------------------------------------- E
Ee = Part("E", 1, "The language of probability", "List or count all the equally likely outcomes before you write a probability.",
          "Find probabilities from a sample space, use the complement and connect a probability with an expected number.",
          "$P(A) = \\frac{n(A)}{n(U)}$ and $P(A') = 1 - P(A)$. In $n$ trials the event is expected $n \\cdot P(A)$ times.")


@Ee.kind("reverse", 1, [(Q(4),), (Q(3, 2),), (Q(2, 3),)])
def _(k):
    v = 1 / (1 + k)
    return N(f"For an event $A$, $P(A') = {rat(k)} P(A)$. Find $P(A)$.", v,
             [(1 - v, "complement", "That is $P(A')$."), (1 / k if k > 1 else k, "ratio", "The ratio compares $A$ with $A'$, not with all the outcomes."), (abs(1 - k) / (1 + k), "difference", "That is the difference of the two probabilities."), (Q(1, 2), "equal", "The two probabilities are not equal.")],
             f"The two probabilities add up to $1$, so $P(A) + {rat(k)} P(A) = 1$. Then ${rat(1 + k)} P(A) = 1$ and $P(A) = {rat(v)}$.",
             "What do $P(A)$ and $P(A')$ add up to?", [eq(f"{S(v)}+{S(k)}*{S(v)}", 1)], f=fr)


@Ee.kind("figure", 1, [(4, 6), (3, 8), (6, 4)])
def _(a, b):
    al = [(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    n = a * b
    g = sum(j > i for i, j in al)
    e = min(a, b)
    return N(f"A fair die with ${a}$ faces, numbered $1$ to ${a}$, and a fair die with ${b}$ faces, numbered $1$ to ${b}$, are rolled. Each point in the diagram is one outcome. Find the probability that the second score is greater than the first.", Q(g, n),
             [(Q(g + e, n), "equal-included", "The outcomes with equal scores were counted too."), (Q(n - g - e, n), "other-die", "That is the probability that the first score is greater."), (Q(1, 2), "symmetry", "The dice are not the same, and equal scores are possible too."), (Q(1, 3), "three-cases", "Greater, equal and less are not equally likely.")],
             f"There are ${a} \\cdot {b} = {n}$ equally likely outcomes. In ${g}$ of them the second score is greater. The probability is ${F(g, n)}{'' if Q(g, n).q == n else ' = ' + rat(Q(g, n))}$.",
             "Which points of the diagram have a second coordinate greater than the first?", [eq("(" + "+".join(f"Max(0, {b}-{i})" for i in range(1, a + 1)) + f")/Integer({n})", Q(g, n))],
             plane(x=(0, a + 1), y=(0, b + 1), points=al, data=True, xStep=1, yStep=1, xLabel="First score", yLabel="Second score"), f=fr)


@Ee.kind("multi-step", 2, [(("red", "blue", "green", "yellow"), (Q("0.35"), 1, 2, Q("0.2")), 2, 90), (("home win", "draw", "away win"), (3, Q("0.28"), 1), 0, 270), (("sun", "cloud", "rain", "snow"), (Q("0.4"), 4, 1, Q("0.1")), 1, 60)])
def _(nm, ps, i, e):
    rest = 1 - sum(p for p in ps if p < 1)
    k = Q(rest) / sum(p for p in ps if p >= 1)
    v = [p if p < 1 else p * k for p in ps]
    n = Q(e) / v[i]
    assert n.q == 1
    who = {"red": ("spins of a spinner", "green", "spins"), "home win": ("football matches", "a home win", "matches"), "sun": ("days", "cloud", "days")}[nm[0]]
    head = {"red": "Colour", "home win": "Result", "sun": "Weather"}[nm[0]]
    return N(f"The table gives the probability of each outcome. In $n$ {who[0]}, {who[1]} is expected ${e}$ times. Find the value of $n$." + table([head, *(x.capitalize() for x in nm)], [["Probability", *(f"${n_(p)}$" if p < 1 else f"${'' if p == 1 else p}k$" for p in ps)]]), n,
             [(Q(e) / k, "wrong-outcome", "This uses $k$, not the probability of the outcome in the question."), (Q(e) / rest, "two-outcomes", "This uses the probability of two outcomes together."), (e * v[i], "multiplied", "The number of trials must be greater than the expected number."), (e * len(nm), "equally-likely", "The outcomes do not all have the same probability.")],
             f"The probabilities add up to $1$, so ${n_(sum(p for p in ps if p >= 1))}k = {n_(rest)}$ and $k = {n_(k)}$. The probability of {who[1]} is ${n_(v[i])}$. From ${n_(v[i])}n = {e}$ we get $n = {n}$.",
             "First find $k$. The expected number is $n$ times the probability.", [eq("+".join(S(p) for p in v), 1), eq(f"{n}*{S(v[i])}", e)])


@Ee.kind("reverse", 2, [(50, Q("0.36"), 200, Q("0.42")), (40, Q("0.25"), 100, Q("0.4")), (80, Q("0.55"), 200, Q("0.46"))])
def _(n1, f1, n2, f2):
    a, b = n1 * f1, n2 * f2
    v = (b - a) / (n2 - n1)
    return N(f"A drawing pin is dropped many times. The relative frequency of “point up” is ${n_(f1)}$ after ${n1}$ drops and ${n_(f2)}$ after ${n2}$ drops. Find the relative frequency of “point up” in the last ${n2 - n1}$ drops.", v,
             [(f2, "all-drops", f"That is the relative frequency in all ${n2}$ drops."), ((f1 + f2) / 2, "average", "The mean of the two given numbers is not the answer. Work with numbers of drops."), (2 * f2 - f1, "steps", "This would be correct only if the two parts had the same number of drops."), ((b - a) / n2, "wrong-total", f"Divide by the number of the last drops, not by ${n2}$.")],
             f"“Point up” came ${n_(f1)} \\cdot {n1} = {n_(a)}$ times in the first ${n1}$ drops and ${n_(f2)} \\cdot {n2} = {n_(b)}$ times in all. So it came ${n_(b - a)}$ times in the last ${n2 - n1}$ drops: $\\frac{{{n_(b - a)}}}{{{n2 - n1}}} = {n_(v)}$.",
             "How many times did it land “point up” in the first part, and how many times in all?", [eq(f"({S(f1)}*{n1}+{S(v)}*{n2 - n1})/{n2}", f2)])


@Ee.kind("multi-step", 2, [((2, 3, 4, 6), "a multiple of $4$", lambda v: v % 4 == 0), ((2, 3, 5, 7), "prime", sp.isprime), ((1, 2, 5, 8), "a multiple of $3$", lambda v: v % 3 == 0)])
def _(cs, t, ok):
    al = [10 * a + b for a in cs for b in cs if a != b]
    g = [v for v in al if ok(v)]
    r = [10 * a + b for a in cs for b in cs if ok(10 * a + b)]
    test = {"a multiple of $4$": lambda v: f"Piecewise((1,Eq(Mod({v},4),0)),(0,True))", "prime": lambda v: f"Piecewise((1,Eq(totient({v}),{v - 1})),(0,True))", "a multiple of $3$": lambda v: f"Piecewise((1,Eq(Mod({v},3),0)),(0,True))"}[t]
    return N(f"Four cards show the digits ${',\\ '.join(map(str, cs))}$. Two cards are taken at random, one after the other, without replacement. The first digit and then the second digit make a two-digit number. Find the probability that the number is {t}.", Q(len(g), 12),
             [(Q(len(r), 16), "replacement", "This allows the same card twice. The first card is not put back."), (Q(len(g), 16), "total", "The same card cannot be taken twice, so there are fewer than $16$ outcomes."), (Q(len(g) - 1, 12), "one-missed", "One of the numbers is missing from the list."), (Q(len(g) + 1, 12), "one-too-many", "One of the numbers in the list does not fit."), (Q(len(g), 6), "order-ignored", "The order of the two digits matters, so there are more than $6$ outcomes.")],
             f"There are $4 \\cdot 3 = 12$ possible numbers. The ones that fit are ${',\\ '.join(map(str, g))}$. The probability is $\\frac{{{len(g)}}}{{12}} = {rat(Q(len(g), 12))}$.",
             "How many numbers are possible? List the ones that fit.", [eq("(" + "+".join(test(v) for v in al) + ")/Integer(12)", Q(len(g), 12))], f=fr)


# ---------------------------------------------------------------- F
Fp = Part("F", 2, "Combined events", "Events that overlap: use a Venn diagram. Events that follow one another: use a tree diagram.",
          "Use Venn diagrams, tree diagrams and the addition rule, and work back to an unknown probability.",
          "$P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$. For independent events $P(A \\cap B) = P(A) P(B)$.")


def lx(a, b):
    return f"{'' if a == 1 else a}x" + (f" + {b}" if b else "") if a else str(b)


@Fp.kind("figure", 1, [((2, 0), (1, 0), (1, 4), (0, 6), 30, "A"), ((3, 0), (0, 4), (1, 0), (0, 8), 32, "A"), ((1, 6), (1, 0), (2, 0), (0, 10), 40, "B")])
def _(a, c, b, o, T, w):
    k, d = sum(v[0] for v in (a, b, c, o)), sum(v[1] for v in (a, b, c, o))
    x = Q(T - d, k)
    A_, C_, B__, O_ = (v[0] * x + v[1] for v in (a, c, b, o))
    own = A_ if w == "A" else B__
    n = own + C_
    return N(f"The Venn diagram shows the numbers of students in two clubs, $A$ and $B$. There are ${T}$ students. One of them is chosen at random. Find $P({w})$.", Q(n, T),
             [(Q(own, T), "overlap-left-out", f"The students in both clubs also belong to ${w}$."), (Q(A_ + B__ + C_, T), "union", "That is the probability of $A \\cup B$."), (Q(n, A_ + B__ + C_), "wrong-total", "The students outside both circles are part of the total."), (Q(C_, T), "joint", "That is the probability of being in both clubs.")],
             f"The four numbers add up to ${T}$: ${k}x + {d} = {T}$, so $x = {x}$. Club ${w}$ has ${own} + {C_} = {n}$ students. $P({w}) = {F(n, T)}{'' if Q(n, T).q == T else ' = ' + rat(Q(n, T))}$.",
             "Add the four regions to find $x$.", [eq(f"{k}*{x}+{d}", T), eq(f"Rational({own}+{C_},{T})", Q(n, T))], venn(lx(*a), lx(*c), lx(*b), lx(*o)), f=fr)


@Fp.kind("reverse", 2, [(Q(2), Q("0.1"), Q("0.8")), (Q(3), Q("0.1"), Q("0.7")), (Q("1.5"), Q("0.2"), Q("0.8"))])
def _(k, i, u):
    v = (u + i) / (k + 1)
    return N(f"$P(A) = {n_(k)} P(B)$, $P(A \\cap B) = {n_(i)}$ and $P(A \\cup B) = {n_(u)}$. Find $P(B)$.", v,
             [(k * v, "other-event", "That is $P(A)$."), (u / (k + 1), "as-exclusive"), ((u - i) / (k + 1), "sign", "The overlap has the wrong sign. In the addition rule it is subtracted from the sum."), (v - i, "only-b", "That is the probability of $B$ without $A$.")],
             f"Let $P(B) = p$. The addition rule gives ${n_(k)}p + p - {n_(i)} = {n_(u)}$. So ${n_(k + 1)}p = {n_(u + i)}$ and $p = {n_(v)}$.",
             "Write the addition rule with $P(B) = p$.", [eq(f"{S(k)}*{S(v)}+{S(v)}-{S(i)}", u)])


@Fp.kind("compare", 2, [(Q("0.2"), Q("0.6")), (Q("0.5"), Q("0.8")), (Q("0.3"), Q("0.72"))])
def _(a, u):
    e, i = u - a, (u - a) / (1 - a)
    return E(f"$P(A) = {n_(a)}$ and $P(A \\cup B) = {n_(u)}$. Find $P(B)$ if $A$ and $B$ are mutually exclusive, and find $P(B)$ if they are independent. Write the two answers in this order, as a pair.", pair(e, i),
             [(pair(i, e), "swapped"), (pair(e, e), "same-rule", "For independent events the overlap is not $0$. It is $P(A) P(B)$."), (pair(u, i), "rule", "For mutually exclusive events $P(A)$ still has to be subtracted from the union."), (pair(e, u / a if u / a < 1 else e * a), "independent-rule", "For independent events use $P(A) + P(B) - P(A) P(B)$.")],
             f"Mutually exclusive: $P(B) = {n_(u)} - {n_(a)} = {n_(e)}$. Independent, with $P(B) = b$: ${n_(a)} + b - {n_(a)}b = {n_(u)}$, so ${n_(1 - a)}b = {n_(e)}$ and $b = {n_(i)}$.",
             "What is $P(A \\cap B)$ in each of the two cases?", [eq(f"{S(a)}+{S(e)}", u), eq(f"{S(a)}+{S(i)}-{S(a)}*{S(i)}", u)])


@Fp.kind("reverse", 3, [(Q("0.3"), Q("0.2")), (Q("0.5"), Q("0.3")), (Q("0.2"), Q("0.5"))])
def _(x, d):
    i = x * (x + d)
    return N(f"$A$ and $B$ are independent events. $P(A) = x$, $P(B) = x + {n_(d)}$ and $P(A \\cap B) = {n_(i)}$. Find the value of $x$.", x,
             [(x + d, "other-event", "That is $P(B)$."), (-(x + d), "negative-root", "This also solves the quadratic equation, but a probability cannot be negative."), (i, "stops-early", "That is the probability of both events."), (i / d, "square-lost", "The term $x^2$ is missing from the equation.")],
             f"Independent events give $x(x + {n_(d)}) = {n_(i)}$, so $x^2 + {n_(d)}x - {n_(i)} = 0$. The solutions are $x = {n_(x)}$ and $x = {n_(-(x + d))}$. A probability is not negative, so $x = {n_(x)}$.",
             "Multiply the two probabilities and solve the quadratic equation.", [eq(f"{S(x)}*({S(x)}+{S(d)})", i), eq(f"{S(-(x + d))}*({S(-(x + d))}+{S(d)})", i)])


@Fp.kind("reverse", 3, [(4, Q(1, 6), "white", "counters"), (3, Q(1, 15), "broken", "lamps"), (6, Q(1, 7), "green", "pens")])
def _(w, p, t, u):
    n = (1 + math.isqrt(1 + 4 * int(w * (w - 1) / p))) // 2
    return N(f"A box holds $n$ {u}, and ${w}$ of them are {t}. Two {u} are taken at random without replacement. The probability that both are {t} is ${rat(p)}$. Find the value of $n$.", n,
             [(n - w, "others", f"That is the number of the other {u}."), (n * (n - 1), "stops-early", "That is the product $n(n - 1)$, not $n$."), (w / p, "one-draw", f"This is the answer for one draw. Here two {u} are taken."), (n - 1, "smaller-factor", "$n$ is the greater of the two factors.")],
             f"$\\frac{{{w}}}{{n}} \\cdot \\frac{{{w - 1}}}{{n - 1}} = {rat(p)}$, so $n(n - 1) = {n * (n - 1)} = {n} \\cdot {n - 1}$. The quadratic $n^2 - n - {n * (n - 1)} = 0$ has one positive solution, $n = {n}$.",
             "Multiply the probabilities of the first and the second draw. What stands in the two denominators?", [eq(f"Rational({w},{n})*Rational({w - 1},{n - 1})", p)])


@Fp.kind("figure", 3, [("Ana", Q("0.5"), Q("0.7"), Q("0.4")), ("Ivan", Q("0.6"), Q("0.8"), Q("0.5")), ("Sara", Q("0.4"), Q("0.5"), Q("0.3"))])
def _(nm, p, w, l):
    a, b, c = p * w, p * (1 - w) * l, (1 - p) * l * w
    v = a + b + c
    f = lambda q: (n_(q), n_(1 - q))
    return N(f"{nm} plays games against a friend until one of them has won two games. No game is drawn. The tree diagram shows the first two games: $W$ means that {nm} wins and $L$ that {nm} loses. After a win {nm} wins the next game with probability ${n_(w)}$, and after a loss with probability ${n_(l)}$. Find the probability that {nm} is the first to win two games.", v,
             [(a, "one-path"), (a + b, "one-path", "The path that begins with a loss is missing."), (a + p * (1 - w) * p + (1 - p) * l * p, "third-game", "In the third game the probability depends on the result of the second game."), (1 - v, "complement")],
             f"There are three ways: $WW$, $WLW$ and $LWW$. ${n_(p)} \\cdot {n_(w)} + {n_(p)} \\cdot {n_(1 - w)} \\cdot {n_(l)} + {n_(1 - p)} \\cdot {n_(l)} \\cdot {n_(w)} = {n_(a)} + {n_(b)} + {n_(c)} = {n_(v)}$.",
             "After which two games is a third game needed? Continue the tree there.", [eq(f"{S(p)}*{S(w)}+{S(p)}*(1-{S(w)})*{S(l)}+(1-{S(p)})*{S(l)}*{S(w)}", v)], tree(f(p), ("W", "L"), (f(w), f(l)), ("W", "L")))


# ---------------------------------------------------------------- G
Gp = Part("G", 2, "Discrete random variables", "The probabilities in the table add up to $1$. Use this before anything else.",
          "Complete a probability distribution, find an expected value and decide when a game is fair.",
          "$E(X) = \\sum x P(X = x)$. A game is fair when the expected gain is $0$.")


@Gp.kind("reverse", 1, [((1, 2, 3), (4, "k^2"), (1, "k"), Q(1, 4)), ((0, 1, 2), (2, "k^2"), (1, "k"), Q(1, 3)), ((2, 4, 6), (3, "k^2"), (2, "k"), Q(1, 5))])
def _(xs, a, b, k):
    a, b = a[0], b[0]
    c = 1 - a * k * k - b * k
    o = -Q(b, a) - k
    tx = f"{a}k^2"
    ty = f"{'' if b == 1 else b}k"
    return N("The table shows the probability distribution of $X$. Find the value of $k$." + dist(xs, (f"${tx}$", f"${ty}$", c), rat), k,
             [(o, "negative-root", "With this value one of the probabilities in the table is negative."), ((1 - c) / (a + b), "square-ignored", "The term with $k^2$ was treated like the term with $k$."), (1 - c, "stops-early", "That is the sum of the two unknown probabilities."), (a * k * k, "stops-early", "That is one of the probabilities, not $k$.")],
             f"The sum is $1$: ${tx} + {ty} + {rat(c)} = 1$, so ${tx} + {ty} - {rat(1 - c)} = 0$. The solutions are $k = {rat(k)}$ and $k = {rat(o)}$. The probability ${ty}$ cannot be negative, so $k = {rat(k)}$.",
             "Write that the probabilities add up to $1$. How many solutions of the equation can be used?", [eq(f"{a}*{S(k)}**2+{b}*{S(k)}+{S(c)}", 1), eq(f"{a}*({S(o)})**2+{b}*({S(o)})+{S(c)}", 1), f"{S(o)} < 0"], f=fr)


@Gp.kind("reverse", 2, [((1, 2, 3, 4), Q("0.2"), Q("0.3"), Q("0.3"), Q("0.2")), ((0, 2, 5, 10), Q("0.4"), Q("0.2"), Q("0.3"), Q("0.1")), ((-1, 0, 1, 3), Q("0.2"), Q("0.25"), Q("0.4"), Q("0.15"))])
def _(xs, p, s, q, t):
    ev = xs[0] * p + xs[1] * s + xs[2] * q + xs[3] * t
    r = 1 - s - t
    known = xs[1] * s + xs[3] * t
    lhs = "".join([{0: "", 1: "p", -1: "-p"}.get(xs[0], f"{xs[0]}p"), " + " if xs[0] else "", f"{'' if xs[2] == 1 else xs[2]}q"])
    return E(f"The table shows the probability distribution of $X$. It is given that $E(X) = {n_(ev)}$. Find $p$ and $q$. Write your answer as $(p,\\ q)$." + dist(xs, ("$p$", s, "$q$", t)), pair(p, q),
             [(pair(q, p), "swapped"), (pair(r / 2, r / 2), "equal-shares", "This makes the two probabilities equal. Use the expected value to find them."), (pair(p + Q(1, 10), q - Q(1, 10)), "arith", "The sum is correct, but the expected value is not."), (pair(r, 0), "one-only", "The expected value is not correct with these numbers.")],
             f"The sum is $1$, so $p + q = {n_(r)}$. The expected value gives ${lhs} + {n_(known)} = {n_(ev)}$, so ${lhs} = {n_(ev - known)}$. Together $p = {n_(p)}$ and $q = {n_(q)}$.",
             "You need two equations: one from the sum and one from $E(X)$.", [eq(f"{S(p)}+{S(s)}+{S(q)}+{S(t)}", 1), eq(f"({xs[0]})*{S(p)}+({xs[1]})*{S(s)}+({xs[2]})*{S(q)}+({xs[3]})*{S(t)}", ev)])


@Gp.kind("multi-step", 2, [("k(5 - x)", (1, 2, 3, 4), lambda x: 5 - x), ("kx^2", (1, 2, 3), lambda x: x * x), ("k(x + 2)", (0, 1, 2, 3), lambda x: x + 2)])
def _(t, xs, w):
    ws = [w(x) for x in xs]
    T, s = sum(ws), sum(x * v for x, v in zip(xs, ws))
    return N(f"The random variable $X$ has $P(X = x) = {t}$ for $x = {',\\ '.join(map(str, xs))}$, where $k$ is a constant. Find $E(X)$.", Q(s, T),
             [(Q(sum(xs), len(xs)), "plain-mean"), (s, "k-lost", "The constant $k$ is missing. The probabilities have to add up to $1$."), (Q(1, T), "stops-early", "That is the value of $k$."), (Q(s, len(xs)), "wrong-divisor", "The sum was divided by the number of values, not by the sum of the weights.")],
             f"The probabilities are ${',\\ '.join(f'{v}k' if v > 1 else 'k' for v in ws)}$, so ${T}k = 1$ and $k = \\frac{{1}}{{{T}}}$. $E(X) = {' + '.join(f'{x} \\cdot {F(v, T)}' for x, v in zip(xs, ws))} = {F(s, T)}{'' if Q(s, T).q == T else ' = ' + rat(Q(s, T))}$.",
             "First write the four probabilities in terms of $k$." if len(xs) == 4 else "First write the three probabilities in terms of $k$.", [eq(f"({'+'.join(f'{x}*{v}' for x, v in zip(xs, ws))})/Integer({'+'.join(map(str, ws))})", Q(s, T))], f=fr)


@Gp.kind("figure", 2, [((0, 1, 2, 3, 4), ("0.1", "0.2", "0.4", "0.1", "0.2")), ((1, 2, 3, 4, 5), ("0.3", "0.3", "0.1", "0.1", "0.2")), ((0, 1, 2, 3), ("0.1", "0.1", "0.3", "0.5"))])
def _(xs, ps):
    ps = [Q(p) for p in ps]
    ev = sum(x * p for x, p in zip(xs, ps))
    v = sum(p for x, p in zip(xs, ps) if x < ev)
    near_ = min(range(len(xs)), key=lambda i: abs(xs[i] - ev))
    return N("The bar chart shows the probability distribution of $X$. Find $P(X < E(X))$.", v,
             [(1 - v, "complement"), (Q(1, 2), "mean-as-median", "The mean does not have to cut the distribution into two equal halves."), (ev, "stops-early", "That is $E(X)$. A probability is asked."), (ps[near_], "exactly", "That is the probability of one single value."), (v - ps[0], "one-missed", "The first bar also belongs to the event.")],
             f"$E(X) = {' + '.join(f'{x} \\cdot {n_(p)}' for x, p in zip(xs, ps))} = {n_(ev)}$. The values less than this are ${',\\ '.join(str(x) for x in xs if x < ev)}$, so the probability is ${' + '.join(n_(p) for x, p in zip(xs, ps) if x < ev)} = {n_(v)}$.",
             "Read the probabilities and find $E(X)$ first.", [eq("+".join(f"{x}*{S(p)}" for x, p in zip(xs, ps)), ev), eq("+".join(S(p) for p in ps), 1), eq("+".join(f"Piecewise(({S(p)},({x}<{S(ev)})),(0,True))" for x, p in zip(xs, ps)), v)], bars(xs, ps, "0.1", "P(X = x)"))


@Gp.kind("modelling", 2, [(3, Q("0.1"), Q("0.3"), 4), (5, Q("0.2"), Q("0.5"), 4), (2, Q("0.05"), Q("0.25"), 3)])
def _(c, p, q, s):
    w = (c - q * s) / p
    assert w.q == 1
    return N(f"A player pays ${c}$ euros to play a game. The machine pays out the main prize of $w$ euros with probability ${n_(p)}$ and pays out ${s}$ euros with probability ${n_(q)}$. Otherwise it pays nothing. The game is fair. Find the value of $w$.", w,
             [(w - c, "net-prize", "That is the gain after the cost of the game. $w$ is the amount that is paid out."), (c / p, "one-prize", "The smaller prize was left out."), (w + c, "cost-twice", "The cost of the game was counted twice."), ((c - s) / p if c != s else None, "no-probability", "The smaller prize has to be multiplied by its probability."), (c + s, "added", "Use the probabilities. In a fair game the expected amount paid out is equal to the cost.")],
             f"In a fair game the expected amount paid out is equal to the cost: ${n_(p)}w + {n_(q)} \\cdot {s} = {c}$. So ${n_(p)}w = {n_(c - q * s)}$ and $w = {n_(w)}$.",
             "What must the expected amount paid out be if the game is fair?", [eq(f"{S(p)}*({w}-{c})+{S(q)}*({s}-{c})+(1-{S(p)}-{S(q)})*(-{c})", 0)])


@Gp.kind("multi-step", 3, [(2, 3), (2, 4), (3, 3)])
def _(r, b):
    ps, left = [], Q(1)
    for i in range(b + 1):
        h = Q(r, r + b - i)
        ps.append(left * h)
        left *= 1 - h
    ev = sum((i + 1) * p for i, p in enumerate(ps))
    assert ev == Q(r + b + 1, r + 1)
    T = r + b
    txt = [f"Rational({r},{T})", *("*".join([f"Rational({b - j},{T - j})" for j in range(i)] + [f"Rational({r},{T - i})"]) for i in range(1, b + 1))]
    return N(f"A bag holds ${r}$ red counters and ${b}$ blue counters. Counters are taken at random one by one, without replacement, until a red counter is taken. $X$ is the number of counters taken. Find $E(X)$.", ev,
             [(Q(b + 2, 2), "plain-mean"), (ev - 1, "blue-only", "This counts only the blue counters. The last counter, the red one, is taken too."), (Q(T, r), "replacement", "This is the result when every counter is put back."), (ps[0], "stops-early", "That is $P(X = 1)$."), (ev - (b + 1) * ps[-1], "one-missed", "The greatest possible value of $X$ is missing.")],
             f"$X$ can be $1$ to ${b + 1}$. The probabilities are ${',\\ '.join(rat(p) for p in ps)}$ in order, and they add up to $1$. $E(X) = {' + '.join(f'{i + 1} \\cdot {rat(p)}' for i, p in enumerate(ps))} = {rat(ev)}$.",
             "Find $P(X = 1)$, $P(X = 2)$ and so on from a tree. When must the drawing stop?", [eq("+".join(f"{i + 1}*{t}" for i, t in enumerate(txt)), ev), eq("+".join(txt), 1)], f=fr)


# ---------------------------------------------------------------- H
H = Part("H", 2, "The binomial distribution", "Name $n$ and $p$, write the event with an inequality, and only then calculate.",
         "Set up a binomial model, translate words into inequalities and find an unknown $n$ or $p$.",
         "$P(X = r) = \\binom{n}{r} p^r (1 - p)^{n - r}$, $E(X) = np$ and $\\mathrm{Var}(X) = np(1 - p)$.")


@H.kind("stripped-drill", 1, [("4 \\le X < 9", 8, 3), ("2 < X \\le 7", 7, 2), ("5 < X < 12", 11, 5)])
def _(t, a, b):
    raw = [int(c) for c in t.replace("X", " ").replace("\\le", " ").replace("<", " ").split()]
    lo, hi = raw
    return E(f"$X$ is a binomial random variable. The probability $P({t})$ can be written as $P(X \\le a) - P(X \\le b)$, where $a$ and $b$ are integers. Find $a$ and $b$. Write your answer as $(a,\\ b)$.", pair(a, b),
             [(pair(b, a), "swapped"), (pair(hi, lo), "boundary", f"The numbers were copied from the question. Check whether ${lo}$ and ${hi}$ belong to the event."), (pair(a, b + 1), "boundary", f"This takes away $P(X = {b + 1})$, but ${b + 1}$ belongs to the event."), (pair(a, b - 1), "boundary", f"This leaves ${b}$ in the event, but ${b}$ does not belong to it."), (pair(a + 1, b), "boundary", f"${a + 1}$ does not belong to the event.")],
             f"The event is $X = {b + 1},\\ {b + 2},\\ \\ldots,\\ {a}$. Take all values up to ${a}$ and take away all values up to ${b}$: $P(X \\le {a}) - P(X \\le {b})$.",
             "What are the least and the greatest integers in the event?", [eq(f"{bt(15, Q(1, 3), range(a + 1))}-{bt(15, Q(1, 3), range(b + 1))}", bp(15, Q(1, 3), range(b + 1, a + 1)))])


@H.kind("reverse", 2, [(12, Q("4.8")), (6, Q("4.5")), (9, Q("6.3"))])
def _(e, v):
    q = v / e
    p = 1 - q
    n = e / p
    return N(f"$X \\sim \\mathrm{{B}}(n,\\ p)$ with $E(X) = {e}$ and $\\mathrm{{Var}}(X) = {n_(v)}$. Find the value of $n$.", n,
             [(e / q, "q-as-p", "The quotient of the variance and the mean is $1 - p$, not $p$."), (v / p, "wrong-divisor", "The mean, not the variance, is $np$."), (e * v, "multiplied", "Divide the variance by the mean to find $1 - p$."), (e + v, "added", "The mean is $np$ and the variance is $np(1 - p)$. Divide one by the other.")],
             f"$np = {e}$ and $np(1 - p) = {n_(v)}$, so $1 - p = {n_(v)} \\div {e} = {n_(q)}$ and $p = {n_(p)}$. Then $n = {e} \\div {n_(p)} = {n}$.",
             "What is left when you divide $np(1 - p)$ by $np$?", [eq(f"{n}*{S(p)}", e), eq(f"{n}*{S(p)}*(1-{S(p)})", v)])


@H.kind("figure", 2, [(Q("0.4"),), (Q("0.2"),), (Q("0.8"),)])
def _(p):
    ps = [bp(2, p, [k]) for k in range(3)]
    return N("The bar chart shows the distribution of $X \\sim \\mathrm{B}(2,\\ p)$. Find the value of $p$.", p,
             [(1 - p, "failure", "That is $1 - p$. The bar at $0$ shows $(1 - p)^2$."), (ps[1], "middle-bar", "That is $P(X = 1)$, which is $2p(1 - p)$."), (ps[2], "no-root", "That is $P(X = 2) = p^2$. Take the square root."), (ps[1] / 2, "both-orders", "That is $p(1 - p)$.")],
             f"The bar at $2$ shows $P(X = 2) = p^2 = {n_(ps[2])}$, so $p = {n_(p)}$. The bar at $0$ agrees: $(1 - p)^2 = {n_(ps[0])}$.",
             "Which bar is equal to $p^2$?", [eq(f"{S(p)}**2", ps[2]), eq(f"(1-{S(p)})**2", ps[0]), eq(f"2*{S(p)}*(1-{S(p)})", ps[1])], bars((0, 1, 2), ps, "0.04", "P(X = x)"))


@H.kind("modelling", 2, [("A basketball player scores on each free throw with probability $0.35$, independently. She takes $20$ throws.", 20, Q("0.35"), range(9, 21), "she scores at least $9$ times", 9, "ge"),
                         ("Each seed of one kind grows with probability $0.8$, independently. $15$ seeds are planted.", 15, Q("0.8"), range(0, 11), "fewer than $11$ seeds grow", 11, "lt"),
                         ("Each letter is delivered late with probability $0.1$, independently. An office sends $40$ letters.", 40, Q("0.1"), range(6, 41), "more than $5$ letters are late", 5, "gt")])
def _(t, n, p, ks, ev, b, op):
    v = bp(n, p, ks)
    ks = list(ks)
    if op == "ge":
        bad, tr = bp(n, p, range(b + 1, n + 1)), f"P(X \\ge {b}) = 1 - P(X \\le {b - 1})"
        mis = f"This is $P(X > {b})$. The number ${b}$ belongs to the event."
    elif op == "lt":
        bad, tr = bp(n, p, range(0, b + 1)), f"P(X < {b}) = P(X \\le {b - 1})"
        mis = f"This is $P(X \\le {b})$. The number ${b}$ does not belong to the event."
    else:
        bad, tr = bp(n, p, range(b, n + 1)), f"P(X > {b}) = 1 - P(X \\le {b})"
        mis = f"This is $P(X \\ge {b})$. The number ${b}$ does not belong to the event."
    return G(f"{t} Find the probability that {ev}. {SF3}", v, [(bad, "boundary", mis), (1 - v, "complement"), (bp(n, p, [b]), "exactly", f"That is $P(X = {b})$, not the whole range.")],
             f"Let $X$ be this number, so ${B_(n, p)}$. ${tr} = @v$, which is $@a$ to $3$ significant figures.",
             "Write the event with an inequality for $X$. Which whole numbers belong to it?", [near(bt(n, p, ks), sf(v))])


@H.kind("reverse", 3, [(8, 2), (11, 2), (14, 2)])
def _(n, r):
    a, b = math.comb(n, r), math.comb(n, r + 1)
    p = Q(a, a + b)
    return N(f"$X \\sim \\mathrm{{B}}({n},\\ p)$, where $0 < p < 1$, and $P(X = {r}) = P(X = {r + 1})$. Find the exact value of $p$.", p,
             [(1 - p, "failure", "That is $1 - p$."), (Q(a, b), "one-factor", "After division one side still has the factor $1 - p$."), (Q(r, n), "mean-guess", f"With this $p$ the mean is ${r}$, but the two probabilities are not equal."), (Q(1, 2), "no-coefficients", "The binomial coefficients on the two sides are different."), (Q(r + 1, n), "mean-guess", f"With this $p$ the mean is ${r + 1}$, but the two probabilities are not equal.")],
             f"$\\binom{{{n}}}{{{r}}} p^{r}(1 - p)^{{{n - r}}} = \\binom{{{n}}}{{{r + 1}}} p^{r + 1}(1 - p)^{{{n - r - 1}}}$. Divide by $p^{r}(1 - p)^{{{n - r - 1}}}$: ${a}(1 - p) = {b}p$. So ${a} = {a + b}p$ and $p = {rat(p)}$.",
             "Write both probabilities with the formula and divide by the common factors.", [eq(f"{bt(n, p, [r])}-{bt(n, p, [r + 1])}", 0)], f=fr)


@H.kind("reverse", 3, [(Q("0.15"), Q("0.9")), (Q("0.3"), Q("0.95")), (Q("0.08"), Q("0.8"))])
def _(p, c):
    def least(k):
        n = k
        while 1 - bp(n, p, range(k)) <= c:
            n += 1
        return n
    n = least(2)
    g = lambda i: 1 - bp(i, p, range(2))
    return N(f"$X \\sim \\mathrm{{B}}(n,\\ {n_(p)})$. Find the least value of $n$ for which $P(X \\ge 2) > {n_(c)}$.", n,
             [(least(1), "at-least-one", "This is the answer for $P(X \\ge 1)$."), (n - 1, "one-short", f"With this $n$ the probability is still less than ${n_(c)}$."), (least(3), "boundary", "This is the answer for $P(X \\ge 3)$."), (math.ceil(2 / p), "mean-guess", "This makes the mean equal to about $2$. That is not the condition.")],
             f"$P(X \\ge 2) = 1 - P(X = 0) - P(X = 1) = 1 - {n_(1 - p)}^n - {n_(p)}n \\cdot {n_(1 - p)}^{{n - 1}}$. A table on the calculator gives ${sf(g(n - 1), 4)}$ for $n = {n - 1}$ and ${sf(g(n), 4)}$ for $n = {n}$. The least value is $n = {n}$.",
             "Write $P(X \\ge 2)$ with the two cases that are left out, then look at a table for different $n$.", [f"1-{bt(n, p, (0, 1))} > {S(c)}", f"1-{bt(n - 1, p, (0, 1))} < {S(c)}"])


# ---------------------------------------------------------------- I
I = Part("I", 2, "The normal distribution", "Sketch the curve and shade the area first. Then you see whether the answer is reasonable.",
         "Find normal probabilities, and find a value or an interval from a given probability.",
         "In $\\mathrm{N}(\\mu,\\ \\sigma^2)$ the second number is the variance. Areas are probabilities, and the curve is symmetric about $\\mu$.")


@I.kind("figure", 1, [(40, 68, 9, (26, 82), 4, "Mass (kg)"), (15, 33, 6, (6, 42), 3, "Time (minutes)"), (110, 150, 16, (80, 180), 10, "Height (cm)")])
def _(a, b, sd, x, st, xl):
    v = Q(a + b, 2)
    return N(f"$X$ is normally distributed. The two shaded areas in the diagram, $X < {a}$ and $X > {b}$, are equal. Find the mean of $X$.", v,
             [(Q(b - a, 2), "half-distance", "That is the distance from the mean to each boundary."), (b - a, "distance", "That is the distance between the two boundaries."), (a + b, "not-halved", "The sum still has to be divided by $2$.")],
             f"The curve is symmetric about the mean. Equal areas at the two ends begin at equal distances from the mean, so $\\mu = \\frac{{{a} + {b}}}{{2}} = {v}$.",
             "Where is the line of symmetry of the curve?", [eq(f"{v}-{a}", b - v)], bell(float(v), sd, [(None, a), (b, None)], x, st, xl))


@I.kind("stripped-drill", 1, [(30, 4, 95), (75, 5, 68), (120, 9, Q("99.7"))])
def _(mu, s, pr_):
    k = {68: 1, 95: 2}.get(pr_, 3)
    return E(f"In a normal distribution about $68\\%$, $95\\%$ and $99.7\\%$ of the values are within $1$, $2$ and $3$ standard deviations of the mean. For $X \\sim {N_(mu, s * s)}$ the interval from $a$ to $b$ has the mean at its centre and holds about ${n_(pr_)}\\%$ of the values. Find $a$ and $b$. Write your answer as $(a,\\ b)$.", pair(mu - k * s, mu + k * s),
             [(pair(mu - k * s * s, mu + k * s * s), "variance-as-sd"), (pair(mu - (k % 3 + 1) * s, mu + (k % 3 + 1) * s), "wrong-step", "The number of standard deviations does not fit the percentage."), (pair(mu, mu + k * s), "one-side", "The interval has to go to both sides of the mean."), (pair(mu - Q(k * s, 2), mu + Q(k * s, 2)), "halved", "The distance was halved. The number of standard deviations is counted on each side.")],
             f"$\\sigma = \\sqrt{{{s * s}}} = {s}$. For ${n_(pr_)}\\%$ go ${k}$ standard deviation{'s' if k > 1 else ''} to each side: ${mu} - {k * s} = {mu - k * s}$ and ${mu} + {k * s} = {mu + k * s}$.",
             "What is $\\sigma$ here? The second number is $\\sigma^2$.", [eq(f"{mu}-{k}*sqrt({s * s})", mu - k * s), f"Abs(N(erf({k}/sqrt(2)))*100 - {S(Q(str(pr_)))}) < 1"])


@I.kind("modelling", 2, [("A machine fills jars. The mass of the contents, in grams, is normally distributed with mean $500$ and standard deviation $8$. How many of $800$ jars are expected to hold less than $487$ grams?", 500, 8, 800, None, 487),
                         ("The life of a battery, in hours, is normally distributed with mean $40$ and standard deviation $5$. How many of $500$ batteries are expected to last longer than $47$ hours?", 40, 5, 500, 47, None),
                         ("The height of a kind of plant, in cm, is normally distributed with mean $62$ and standard deviation $9$. How many of $240$ plants are expected to be between $50$ cm and $70$ cm tall?", 62, 9, 240, 50, 70)])
def _(t, mu, sd, n, a, b):
    f = lambda s: (phi((b - mu) / s) if b is not None else 1) - (phi((a - mu) / s) if a is not None else 0)
    p = f(sd)
    v = round(n * p)
    assert abs(n * p - v) < 0.42
    ev = (f"P(X < {b})" if a is None else f"P(X > {a})" if b is None else f"P({a} < X < {b})")
    ex = f"({ph(zt(b, mu, sd)) if b is not None else 1})-({ph(zt(a, mu, sd)) if a is not None else 0})"
    one = round(n * phi((b - mu) / sd)) if a is not None and b is not None else round(n / 2)
    return N(f"{t} Give your answer to the nearest whole number.", v,
             [(n - v, "complement", "That is the expected number outside the event."), (round(n * f(sd * sd)), "sd-squared", "The standard deviation was squared. Here $\\sigma$ itself is given."), (one, "one-tail-missing", "This also counts the plants that are too short." if a is not None and b is not None else "Half of them are on each side of the mean, but the boundary is not the mean."), (round(n * f(math.sqrt(sd))), "sd-root", "The square root was taken, but the standard deviation is already given.")],
             f"Let $X$ be the value. A calculator gives ${ev} = {sf(p, 4)}$. The expected number is ${n} \\cdot {sf(p, 4)} \\approx {v}$.",
             "Find the probability for one, then multiply by the number.", [f"Abs({n}*N({ex}, 25)-{v}) < Rational(1,2)"])


@I.kind("reverse", 2, [("Marks in a test are normally distributed with mean $62$ and standard deviation $11$. The best $12\\%$ of the students get a prize. Find the lowest mark that gets a prize.", 62, 11, Q("0.88")),
                       ("The times of the runners in a race, in minutes, are normally distributed with mean $35$ and standard deviation $4$. The fastest $20\\%$ go to the final. Find, in minutes, the slowest time that is good enough for the final.", 35, 4, Q("0.2")),
                       ("The masses of melons, in grams, are normally distributed with mean $650$ and standard deviation $40$. The heaviest $5\\%$ are sold as extra large. Find, in grams, the least mass of an extra large melon.", 650, 40, Q("0.95"))])
def _(t, mu, sd, p):
    z = inv(float(p))
    v = mu + z * sd
    q = 1 - p if p > Q(1, 2) else p
    return G(f"{t} {SF3}", v, [(mu - z * sd, "other-boundary"), (mu + sd * math.copysign(float(q), z), "percent-of-sd", "The percentage was used as a number of standard deviations. Use the inverse normal function."), (mu + sd * (1 if z > 0 else -1), "one-sigma", "That is exactly one standard deviation from the mean. The percentage there is about $16\\%$.")],
             f"Let the boundary be $k$. The area to the left of $k$ is ${n_(p)}$, so $P(X < k) = {n_(p)}$. The inverse normal function gives $k = @v$, so $k \\approx @a$.",
             "What is the area to the left of the boundary?", between(lambda x: ph(zt(x, mu, sd)), sf(v), p))


@I.kind("multi-step", 3, [(50, 36, 6), (200, 100, 10), (18, Q("20.25"), Q("4.5"))])
def _(mu, var, s):
    z = inv(0.75)
    v = 2 * z * float(s)
    return G(f"$X \\sim {N_(mu, var)}$. Find the interquartile range of $X$. {SF3}", v,
             [(2 * z * float(var), "variance-as-sd"), (v / 2, "one-side", "That is the distance from the mean to one quartile."), (mu + z * float(s), "stops-early", "That is the upper quartile."), (2.0 * float(s), "one-sigma", "The quartiles are not one standard deviation from the mean. That interval holds about $68\\%$, not $50\\%$.")],
             f"$\\sigma = \\sqrt{{{n_(var)}}} = {n_(s)}$. The inverse normal function gives $Q_1 = {sf(mu - z * float(s), 5)}$ for the area $0.25$ and $Q_3 = {sf(mu + z * float(s), 5)}$ for the area $0.75$. The difference is $@v \\approx @a$.",
             "Which areas lie to the left of the two quartiles?", between(lambda x: ph(f"{S(x / 2)}/sqrt({S(var)})"), sf(v), Q(3, 4)))


@I.kind("reverse", 3, [(20, 5, Q("0.8")), (100, 12, Q("0.9")), (60, 7, Q("0.6"))])
def _(mu, s, p):
    z = inv((1 + float(p)) / 2)
    v = z * s
    return G(f"$X$ is normally distributed with mean ${mu}$ and standard deviation ${s}$. It is given that $P({mu} - k < X < {mu} + k) = {n_(p)}$. Find the value of $k$. {SF3}", v,
             [(abs(inv(float(p))) * s, "left-area", f"This takes ${n_(p)}$ as the whole area to the left. The area on the left of the interval was forgotten."), (mu + v, "stops-early", "That is the upper end of the interval. $k$ is the distance from the mean."), (2 * v, "whole-width", "That is the whole width of the interval."), (float(p) * s, "percent-of-sd", "The probability was used as a number of standard deviations.")],
             f"The two ends share the area $1 - {n_(p)} = {n_(1 - p)}$, so each has ${n_((1 - p) / 2)}$. Then $P(X < {mu} + k) = {n_((1 + p) / 2)}$, which gives ${mu} + k = {sf(mu + v, 5)}$ and $k \\approx @a$.",
             f"How much area lies to the left of ${mu} + k$?", between(lambda x: f"erf({S(x / s)}/sqrt(2))", sf(v), p))


# ---------------------------------------------------------------- J
J = Part("J", 2, "The regression line of x on y", "Ask first which variable is unknown. The unknown variable is always the one that the line gives.",
         "Choose the correct regression line and use the point where the two lines meet.",
         "To predict $x$, use the line of $x$ on $y$. Do not rearrange the line of $y$ on $x$. Both lines pass through $(\\bar{x},\\ \\bar{y})$.")


@J.kind("compare", 1, [("the hours of sunshine $x$ and the number of ice creams sold $y$ on some summer days", Q(40), Q(60), Q("0.018"), Q("0.6"), 400, "Estimate the hours of sunshine on a day when ${y}$ ice creams were sold.", 6),
                       ("the hours of study $x$ and the mark $y$ of some students", Q("2.5"), Q(35), Q("0.3"), Q("-7.5"), 80, "Estimate the hours of study of a student with mark ${y}$.", 12),
                       ("the age $x$ in years and the price $y$ in thousands of euros of some used cars", Q(-2), Q(26), Q("-0.4"), Q("11.6"), 18, "Estimate the age in years of a car that costs ${y}$ thousand euros.", 6)])
def _(t, a, b, c, d, y, q, mx):
    assert c * (a * mx + b) + d == mx and 0 < a * c < 1
    v = c * y + d
    return N(f"For {t}, the regression line of $y$ on $x$ is ${ln(a, b)}$ and the regression line of $x$ on $y$ is ${ln(c, d, 'y', 'x')}$. {q.replace('{y}', str(y))}", v,
             [((y - b) / a, "rearranged"), (a * y + b, "wrong-variable", "The given value is a value of $y$. It was put in as $x$."), (mx, "mean", "That is the mean of $x$. Use the given value of $y$."), (c * y, "constant-lost", "The constant term of the line is missing.")],
             f"$x$ is unknown and $y$ is known, so use the line of $x$ on $y$: $x = {n_(c)} \\cdot {y} {'-' if d < 0 else '+'} {n_(abs(d))} = {n_(v)}$.",
             "Which variable do you know, and which one do you want to predict?", [eq(f"{S(c)}*{y}+({S(d)})", v)])


@J.kind("multi-step", 2, [(10, 14, Q("0.8"), Q("0.5")), (20, 15, Q("0.6"), Q("1.2")), (8, 30, Q(-2), Q("-0.3"))])
def _(mx, my, a, c):
    b, d = my - a * mx, mx - c * my
    return E(f"For a set of data the regression line of $y$ on $x$ is ${ln(a, b)}$ and the regression line of $x$ on $y$ is ${ln(c, d, 'y', 'x')}$. Find the mean of $x$ and the mean of $y$. Write your answer as $(\\bar{{x}},\\ \\bar{{y}})$.", pair(mx, my),
             [(pair(my, mx), "swapped"), (pair(d, b), "constants", "Those are the constant terms of the two lines. The means are the point where the lines meet."), (pair(0, b), "intercept", "That is where the first line meets the $y$-axis."), (pair(d, 0), "intercept", "That is where the second line meets the $x$-axis.")],
             f"Both lines pass through $(\\bar{{x}},\\ \\bar{{y}})$. Put $y = {ln(a, b)[4:]}$ into the second line: $x = {n_(c)}({ln(a, b)[4:]}) {'-' if d < 0 else '+'} {n_(abs(d))}$. This gives $x = {mx}$ and then $y = {my}$.",
             "Which point do the two lines have in common?", [eq(f"{S(a)}*{mx}+({S(b)})", my), eq(f"{S(c)}*{my}+({S(d)})", mx)])


@J.kind("figure", 2, [(8, 12, 15, "y", Q(5, 4), Q(5, 2), (0, 16), (0, 20)), (10, 6, 12, "x", Q(-1, 2), Q(-1), (0, 16), (0, 14)), (6, 9, 20, "y", Q(1, 2), Q(3, 2), (0, 14), (0, 16))])
def _(mx, my, n, w, m1, m2, x, y):
    v = (my if w == "y" else mx)
    o = mx if w == "y" else my
    return N(f"The diagram shows the regression line of $y$ on $x$ and the regression line of $x$ on $y$ for ${n}$ data points. Find the sum of all the ${w}$-values of the data.", n * v,
             [(n * o, "other-variable", f"This uses the mean of the other variable."), (v, "stops-early", f"That is the mean of the ${w}$-values. The sum is asked."), (n * (mx + my), "both-variables", "The two coordinates were added. Only one of the variables is asked."), (n + v, "added", "The sum of the values is the mean multiplied by the number of values.")],
             f"The two lines meet at $({mx},\\ {my})$, and this is the mean point. So $\\bar{{{w}}} = {v}$ and the sum is ${n} \\cdot {v} = {n * v}$.",
             "What does the point where the lines meet tell you?", [eq(f"({n}*{v})/Integer({n})", v), eq(f"{S(m1)}*{mx}+({S(my - m1 * mx)})-({S(m2)}*{mx}+({S(my - m2 * mx)}))", 0)],
             plane(x=x, y=y, lines=[(m1, my - m1 * mx), (m2, my - m2 * mx)], data=True, xStep=1, yStep=1, xLabel="x", yLabel="y"))


@J.kind("reverse", 2, [(Q("1.5"), Q("0.4"), 2, 10), (Q("-1.5"), Q("-0.5"), 20, 12), (Q("0.5"), Q("1.6"), -12, 20)])
def _(a, c, d, mx):
    my = (mx - d) / c
    b = my - a * mx
    ca = n_(a) + "x + c"
    return N(f"The regression line of $y$ on $x$ is $y = {ca}$, where $c$ is a constant. The regression line of $x$ on $y$ is ${ln(c, d, 'y', 'x')}$. The mean of $x$ is ${mx}$. Find the value of $c$.", b,
             [(my, "stops-early", "That is the mean of $y$."), (mx - a * (c * mx + d), "wrong-variable", "The mean of $x$ was put in as $y$."), (my + a * mx, "sign", "Subtract the term with $x$ from the mean of $y$."), (-Q(d) / c, "rearranged", "That is the constant term of the second line after it is rearranged. The two lines are different.")],
             f"The mean point is on both lines. ${mx} = {n_(c)}\\bar{{y}} {'-' if d < 0 else '+'} {abs(d)}$ gives $\\bar{{y}} = {n_(my)}$. Then ${n_(my)} = {n_(a)} \\cdot {mx} + c$, so $c = {n_(b)}$.",
             "First find the mean of $y$ from the second line.", [eq(f"{S(c)}*{S(my)}+({d})", mx), eq(f"{S(a)}*{mx}+({S(b)})", my)])


@J.kind("explain", 3, [(Q(2), -6, 1), (Q(-4), 12, -1), (Q("0.4"), 2, 1)])
def _(a, b, r):
    c, d = 1 / a, -b / a
    e = lambda p, q: f"${ln(p, q, 'y', 'x')}$"
    return E(f"For a set of data $r = {r}$, and the regression line of $y$ on $x$ is ${ln(a, b)}$. Find the equation of the regression line of $x$ on $y$. Write it in the form $x = ay + b$.", e(c, d),
             [(e(a, b), "letters-swapped", "Only the letters were swapped. Solve the equation for $x$."), (e(c, -d), "sign", "The constant term has the wrong sign."), (e(c, b), "constant-not-divided", "The constant term also has to be divided by the coefficient of $x$."), (e(-c, d), "sign", "The gradient has the wrong sign.")],
             f"When $r = {r}$, all the data points lie on one line, so both regression lines are this line. Solve ${ln(a, b)}$ for $x$: {e(c, d)}. This is allowed only because $r = {r}$.",
             "Where do all the data points lie for this value of $r$?", [f"Eq(expand({S(c)}*({S(a)}*x+({b}))+({S(d)})), x)"])


# ---------------------------------------------------------------- K
K = Part("K", 2, "Conditional probability", "The event after the bar is the new whole. Find its probability first.",
         "Use the formula for conditional probability in both directions and test whether events are independent.",
         "$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$. The events are independent when $P(A \\cap B) = P(A) P(B)$.")


@K.kind("figure", 1, [(9, 6, 12, 5), (4, 10, 15, 7), (21, 6, 8, 3)])
def _(a, x, b, o):
    p, v = Q(x, x + b), Q(x, x + a)
    return N(f"The Venn diagram shows numbers of people. One person is chosen at random, and $P(A \\mid B) = {rat(p)}$. Find $P(B \\mid A)$.", v,
             [(p, "wrong-condition", "That is $P(A \\mid B)$. Now $A$ is the condition."), (Q(x, a + b + x + o), "joint", "That is $P(A \\cap B)$. The denominator has to be the number in $A$."), (Q(x, a) if x < a else None, "ratio", "The people in both sets also belong to $A$, so they are part of the denominator."), (Q(a, a + x), "other-part", "That is $P(B' \\mid A)$.")],
             f"$\\frac{{x}}{{x + {b}}} = {rat(p)}$ gives $x = {x}$. Set $A$ has ${a} + {x} = {a + x}$ people, and ${x}$ of them are also in $B$. $P(B \\mid A) = {F(x, a + x)}{'' if v.q == a + x else ' = ' + rat(v)}$.",
             "Write $P(A \\mid B)$ with $x$ and find $x$.", [eq(f"Rational({x},{x}+{b})", p), eq(f"Rational({x},{a}+{x})", v)], venn(a, "x", b, o), f=fr)


@K.kind("multi-step", 2, [(Q("0.4"), Q("0.5"), Q("0.2")), (Q("0.3"), Q("0.6"), Q("0.15")), (Q("0.25"), Q("0.2"), Q("0.1"))])
def _(ab, ba, i):
    b, a = i / ab, i / ba
    return N(f"$P(A \\mid B) = {n_(ab)}$, $P(B \\mid A) = {n_(ba)}$ and $P(A \\cap B) = {n_(i)}$. Find $P(A \\cup B)$.", a + b - i,
             [(a + b, "overlap-twice", "The overlap was counted twice."), (ab + ba - i, "conditional-as-plain", "$P(A \\mid B)$ is not $P(A)$. First find $P(A)$ and $P(B)$."), (a + b - 2 * i, "exactly-one", "That is the probability of exactly one of the events."), (1 - (a + b - i), "complement")],
             f"$P(B) = {n_(i)} \\div {n_(ab)} = {n_(b)}$ and $P(A) = {n_(i)} \\div {n_(ba)} = {n_(a)}$. So $P(A \\cup B) = {n_(a)} + {n_(b)} - {n_(i)} = {n_(a + b - i)}$.",
             "Rearrange the formula to find $P(B)$ from $P(A \\mid B)$.", [eq(f"{S(i)}/{S(ab)}+{S(i)}/{S(ba)}-{S(i)}", a + b - i)])


@K.kind("multi-step", 2, [(Q("0.4"), Q("0.18")), (Q("0.75"), Q("0.15")), (Q("0.7"), Q("0.12"))])
def _(a, w):
    b = w / (1 - a)
    return N(f"$A$ and $B$ are independent events with $P(A) = {n_(a)}$ and $P(A' \\cap B) = {n_(w)}$. Find $P(A \\cap B)$.", a * b,
             [(b, "stops-early", "That is $P(B)$."), (a * w, "wrong-factor", f"${n_(w)}$ is only a part of $P(B)$. First find the whole of $P(B)$."), (a - w, "subtracted", f"${n_(w)}$ is not a part of $A$, so it cannot be subtracted from $P(A)$."), (a + b - a * b, "union", "That is $P(A \\cup B)$.")],
             f"$A'$ and $B$ are independent too, so ${n_(1 - a)} P(B) = {n_(w)}$ and $P(B) = {n_(b)}$. Then $P(A \\cap B) = {n_(a)} \\cdot {n_(b)} = {n_(a * b)}$.",
             "If $A$ and $B$ are independent, so are $A'$ and $B$.", [eq(f"(1-{S(a)})*{S(b)}", w), eq(f"{S(a)}*{S(b)}+{S(w)}", b)])


@K.kind("explain", 2, [(Q("0.2"), Q("0.7")), (Q("0.1"), Q("0.6")), (Q("0.3"), Q("0.8"))])
def _(i, u):
    v = (u + i) / 2
    return N(f"For two events, $P(A \\mid B) = P(B \\mid A)$. Also $P(A \\cap B) = {n_(i)}$ and $P(A \\cup B) = {n_(u)}$. Find $P(A)$.", v,
             [(u / 2, "overlap-lost", "The overlap was left out of the addition rule."), ((u - i) / 2, "only-a", "That is the probability of $A$ without $B$."), (i / v, "stops-early", "That is $P(A \\mid B)$."), (u - i, "exactly-one", "That is the probability of exactly one of the events.")],
             f"$\\frac{{P(A \\cap B)}}{{P(B)}} = \\frac{{P(A \\cap B)}}{{P(A)}}$, and $P(A \\cap B)$ is not $0$, so $P(A) = P(B)$. Then $2P(A) - {n_(i)} = {n_(u)}$ and $P(A) = {n_(v)}$.",
             "Write both conditional probabilities as fractions. What do their denominators have to be?", [eq(f"{S(v)}+{S(v)}-{S(i)}", u)])


@K.kind("figure", 3, [(4, 6), (3, 5), (6, 4)])
def _(r, b):
    T = r + b
    v = Q(r - 1, T - 1)
    rr, br_ = Q(r * (r - 1), T * (T - 1)), Q(b * r, T * (T - 1))
    f = lambda p, q: f"{p}/{q}"
    return N(f"A bag holds ${r}$ red counters and ${b}$ blue counters. Two are taken at random without replacement. The tree diagram shows the draws: $R$ is red and $B$ is blue. The second counter is red. Find the probability that the first counter was red too.", v,
             [(rr, "joint"), (Q(r, T), "no-condition", "That is the probability before anything is known about the second counter."), (Q(r, T - 1), "after-blue", "That is the probability of red after a blue counter."), (br_ / (rr + br_), "other-path", "That is the probability that the first counter was blue.")],
             f"$P(\\text{{second red}}) = {F(r, T)} \\cdot {F(r - 1, T - 1)} + {F(b, T)} \\cdot {F(r, T - 1)} = {F(r * (r - 1) + b * r, T * (T - 1))}$. The path with two reds has probability ${F(r * (r - 1), T * (T - 1))}$. Divide: $\\frac{{{r * (r - 1)}}}{{{r * (r - 1) + b * r}}} = {rat(v)}$.",
             "Which two paths end in a red counter? The condition is these two paths together.", [eq(f"(Rational({r},{T})*Rational({r - 1},{T - 1}))/(Rational({r},{T})*Rational({r - 1},{T - 1})+Rational({b},{T})*Rational({r},{T - 1}))", v)],
             tree((f(r, T), f(b, T)), ("R", "B"), ((f(r - 1, T - 1), f(b, T - 1)), (f(r, T - 1), f(b - 1, T - 1))), ("R", "B")), f=fr)


@K.kind("multi-step", 3, [("The mass of a parcel, in kg, is normally distributed with mean $15$ and standard deviation $2$. A parcel has a mass of more than $16$ kg. Find the probability that its mass is more than $17$ kg.", 15, 2, 16, 17, 1),
                          ("The life of a lamp, in months, is normally distributed with mean $12$ and standard deviation $3$. A lamp lasted less than $10$ months. Find the probability that it lasted less than $8$ months.", 12, 3, 10, 8, -1),
                          ("The mark in a test is normally distributed with mean $72$ and standard deviation $6$. A student has a mark above $75$. Find the probability that the mark is above $80$.", 72, 6, 75, 80, 1)])
def _(t, mu, sd, c, k, s):
    P_ = lambda x: phi(s * (mu - x) / sd)
    v = P_(k) / P_(c)
    e = lambda x: ph(f"({s})*({S(Q(mu - x, sd))})")
    g = ">" if s > 0 else "<"
    return G(f"{t} {SF3}", v, [(P_(k), "joint"), (P_(k) * P_(c), "multiplied", "The two events are not independent. Divide by the probability of the condition."), (P_(c), "condition-only", "That is the probability of the condition."), (1 - v, "complement"), (P_(c) - P_(k), "difference", "That is the probability of being between the two values.")],
             f"$P(X {g} {k} \\mid X {g} {c}) = \\frac{{P(X {g} {k})}}{{P(X {g} {c})}} = \\frac{{{sf(P_(k), 4)}}}{{{sf(P_(c), 4)}}} = @a$. When $X {g} {k}$ is true, $X {g} {c}$ is true as well.",
             f"What is the overlap of $X {g} {k}$ and $X {g} {c}$?", [near(f"{e(k)}/{e(c)}", sf(v))])


# ---------------------------------------------------------------- L
L = Part("L", 3, "Standardised values", "A value of $z$ tells how many standard deviations a number is from the mean, and on which side.",
         "Use standardised values to connect normal distributions and to find an unknown mean or standard deviation.",
         "$z = \\frac{x - \\mu}{\\sigma}$. For an unknown $\\mu$ or $\\sigma$ find $z$ from the probability, then write this equation.")


@L.kind("multi-step", 1, [(Q("1.2"), Q("0.885"), 50, 10, (38, 62), 2), (Q("0.8"), Q("0.788"), 20, 5, (None, 16), 0), (Q("1.5"), Q("0.933"), 100, 8, (88, 100), 1)])
def _(z, p, mu, sd, iv, mode):
    a, b = iv
    v = {2: 2 * p - 1, 0: 1 - p, 1: p - Q(1, 2)}[mode]
    ev = f"P(X < {b})" if a is None else f"P({a} < X < {b})"
    zz = lambda x: n_(Q(x - mu, sd))
    zs = f"$z = {zz(b)}$" if a is None else f"$z = {zz(a)}$ and $z = {zz(b)}$"
    rest = {2: f"The area to the left of $-{n_(z)}$ is $1 - {n_(p)} = {n_(1 - p)}$, so the probability is ${n_(p)} - {n_(1 - p)} = {n_(v)}$.", 0: f"By symmetry the area to the left of $-{n_(z)}$ is $1 - {n_(p)} = {n_(v)}$.",
            1: f"By symmetry this is the area from $0$ to ${n_(z)}$, which is ${n_(p)} - 0.5 = {n_(v)}$."}[mode]
    return N(f"$Z \\sim \\mathrm{{N}}(0,\\ 1)$ and $P(Z < {n_(z)}) = {n_(p)}$. The variable $X$ is normally distributed with mean ${mu}$ and standard deviation ${sd}$. Use this information to find ${ev}$.", v,
             [(p, "left-area", f"That is the area to the left of $z = {n_(z)}$. Sketch the area that is asked."), (1 - p, "wrong-tail", "That is the area of one end only."), (2 * p - 1, "both-sides", "That is the area between the two values at equal distances from the mean."), (p - Q(1, 2), "from-mean", f"That is the area between the mean and $z = {n_(z)}$."), (2 * (1 - p), "two-tails", "That is the area of the two ends together.")],
             f"Standardise: the boundary gives {zs}. {rest}" if a is None else f"Standardise: the boundaries give {zs}. {rest}",
             "Change the boundaries into values of $z$ and use the symmetry of the curve.", [f"Abs(N({ph(z)})-{S(p)}) < Rational(1,1000)", f"Abs(N({ph(zt(b, mu, sd))}-{ph(zt(a, mu, sd)) if a is not None else 0})-{S(v)}) < Rational(15,10000)"])


@L.kind("multi-step", 2, [("\\sigma = \\frac{\\mu}{4}", 4, "P(X < 1.5\\mu)", None, Q("1.5")), ("\\mu = 5\\sigma", 5, "P(X > 1.3\\mu)", Q("1.3"), None), ("\\sigma = \\frac{\\mu}{5}", 5, "P(0.8\\mu < X < 1.2\\mu)", Q("0.8"), Q("1.2"))])
def _(t, k, ev, a, b):
    za, zb = (None if a is None else (a - 1) * k), (None if b is None else (b - 1) * k)
    f = lambda c: (phi(zb * c) if b is not None else 1) - (phi(za * c) if a is not None else 0)
    v = f(1)
    zs = " and ".join(f"${n_(z)}$" for z in (za, zb) if z is not None)
    raw = [(1 - v, "complement"), (f(Q(1, k)), "k-lost", "The distance was measured in means, not in standard deviations. Divide by $\\sigma$."), (phi(float(za if b is None else zb)), "left-area", "That is the area to the left of the upper boundary." if a is not None and b is not None else "The area is on the wrong side."), ("0.5", "mean-only", "The boundary is not at the mean.")]
    return G(f"$X \\sim \\mathrm{{N}}(\\mu,\\ \\sigma^2)$, where $\\mu > 0$ and ${t}$. Find ${ev}$. {SF3}", v, raw,
             f"Standardise with $\\sigma = \\frac{{\\mu}}{{{k}}}$. Then $\\mu$ cancels, and the boundary value of $z$ is {zs}. The normal distribution function gives $@v \\approx @a$." if a is None or b is None else f"Standardise with $\\sigma = \\frac{{\\mu}}{{{k}}}$. Then $\\mu$ cancels, and the boundary values of $z$ are {zs}. The normal distribution function gives $@v \\approx @a$.",
             "Write $z$ for the boundary. What happens to $\\mu$?", [near(f"({ph(zb) if b is not None else 1})-({ph(za) if a is not None else 0})", sf(v))])


@L.kind("reverse", 2, [("A machine fills bottles. The volume, in ml, is normally distributed with standard deviation $4$. The mean is set so that only $2\\%$ of the bottles hold less than $500$ ml. Find this mean in ml.", 500, 4, Q("0.02")),
                       ("The time that a guest waits in a cafe, in minutes, is normally distributed with standard deviation $6$. $15\\%$ of the guests wait longer than $30$ minutes. Find the mean time in minutes.", 30, 6, Q("0.85")),
                       ("The length of a leaf, in cm, is normally distributed with standard deviation $2.5$. $30\\%$ of the leaves are shorter than $12$ cm. Find the mean length in cm.", 12, Q("2.5"), Q("0.3"))])
def _(t, x, s, p):
    z = inv(float(p))
    v = x - z * float(s)
    q = p if p < Q(1, 2) else 1 - p
    return G(f"{t} {SF3}", v, [(x + z * float(s), "sign-of-z"), (x + (1 if z < 0 else -1) * float(q * s), "percent-as-z", "The probability itself was used as $z$. Use the inverse normal function."), (x + (1 if z < 0 else -1) * float(s), "one-sigma", "That is one standard deviation away. This fits about $16\\%$, not the given percentage."), (x + (1 if z < 0 else -1) * 2 * float(s), "two-sigma", "That is two standard deviations away. This fits about $2.5\\%$, not the given percentage.")],
             f"The area to the left of ${x}$ is ${n_(p)}$, so $z = {sf(z, 4)}$. Then $\\frac{{{x} - \\mu}}{{{n_(s)}}} = {sf(z, 4)}$ and $\\mu = @v \\approx @a$.",
             f"Is ${x}$ to the left or to the right of the mean? This gives the sign of $z$.", between(lambda m_: ph(f"({x}-({S(m_)}))/({S(s)})"), sf(v), p, up=False))


@L.kind("figure", 2, [((10, 40, 50, 60, 90), (0, 100), 10, "Mark"), ((0, 12, 20, 28, 40), (0, 44), 4, "Time (minutes)"), ((60, 100, 115, 130, 170), (50, 180), 10, "Mass (g)")])
def _(b, x, st, xl):
    q1, md, q3 = b[1:4]
    z = inv(0.75)
    v = (q3 - md) / z
    return G(f"The box plot shows a large set of data. The data are modelled by a normal distribution with the same quartiles. Find the standard deviation of the model. {SF3}", v,
             [(str(q3 - md), "one-sigma", "The quartiles are not one standard deviation from the mean. Between them there is $50\\%$, not $68\\%$."), ((q3 - q1) / z, "whole-box", "The whole box was used. The distance from the mean to a quartile is half of it."), ((q3 - md) * z, "multiplied", "Divide by $z$. The standard deviation is greater than the distance to the quartile."), (str(q3 - q1), "iqr", "That is the interquartile range.")],
             f"The mean is ${md}$ and the upper quartile is ${q3}$. The area to the left of the upper quartile is $0.75$, so $z = {sf(z, 4)}$. Then $\\frac{{{q3} - {md}}}{{\\sigma}} = {sf(z, 4)}$ and $\\sigma = @v \\approx @a$.",
             "What is the area to the left of the upper quartile?", between(lambda s: ph(f"({q3}-{md})/({S(s)})"), sf(v), Q(3, 4), up=False), boxes([(None, *b)], x, st, xl))


@L.kind("compare", 3, [((20, 4), (50, 6)), ((30, 5), (60, 10)), ((12, 2), (27, 3))])
def _(X, Y):
    (a, s), (b, t) = X, Y
    k = Q(a * t + b * s, s + t)
    return N(f"$X \\sim {N_(a, s * s)}$ and $Y \\sim {N_(b, t * t)}$. It is given that $P(X > k) = P(Y < k)$. Find the value of $k$.", k,
             [(Q(a + b, 2), "midpoint", "The two standard deviations are different, so $k$ is not halfway between the means."), (Q(a * t - b * s, t - s), "same-sign", "The areas are on opposite sides, so the two values of $z$ have opposite signs."), (Q(a * s + b * t, s + t), "weights", "$k$ is closer to the mean with the smaller standard deviation."), (Q(a * t * t + b * s * s, s * s + t * t), "variance-as-sd")],
             f"The area is to the right for $X$ and to the left for $Y$, so the values of $z$ are opposite: $\\frac{{k - {a}}}{{{s}}} = -\\frac{{k - {b}}}{{{t}}}$. Then ${t}(k - {a}) = {s}({b} - k)$, so ${s + t}k = {a * t + b * s}$ and $k = {n_(k)}$.",
             "Standardise $k$ for each variable. How are the two values of $z$ connected?", [eq(f"({S(k)}-{a})/{s}+({S(k)}-{b})/{t}", 0)])


@L.kind("reverse", 3, [(42, Q("0.1"), 60, Q("0.2")), (15, Q("0.05"), 24, Q("0.25")), (150, Q("0.3"), 195, Q("0.1"))])
def _(a, p, b, q):
    z1, z2 = inv(float(p)), inv(1 - float(q))
    s = (b - a) / (z2 - z1)
    mu = b - z2 * s
    A_, B2 = sf(mu, safe=True), sf(s, safe=True)
    s2 = (b - a) / abs(z2 + z1) if abs(z2 + z1) > .05 else 2 * s
    t = lambda u, v: f"$({u},\\ {v})$"
    s0 = Q(b - a, 2)
    ex = lambda z: z
    # sigma and mu recomputed from their own equations with 30 digits, then compared with the key
    ez = lambda pr_: f"(sqrt(2)*erfinv(2*{S(pr_)}-1))"
    ss = f"({b - a})/({ez(1 - q)}-{ez(p)})"
    return E(f"$X$ is normally distributed with mean $\\mu$ and standard deviation $\\sigma$. It is given that $P(X < {a}) = {n_(p)}$ and $P(X > {b}) = {n_(q)}$. Find $\\mu$ and $\\sigma$, each correct to $3$ significant figures. Write your answer as $(\\mu,\\ \\sigma)$.", t(A_, B2),
             [(t(B2, A_), "swapped"), (t(sf(b - z2 * s2), sf(s2)), "sign-of-z", f"The value of $z$ for ${a}$ must be negative, because ${a}$ is below the mean."), (t(n_(Q(a + b, 2)), B2), "midpoint", "The two areas are not equal, so the mean is not halfway between the two values."), (t(A_, sf(s * s)), "variance", "That is the variance. The standard deviation is asked.")],
             f"The left areas are ${n_(p)}$ and ${n_(1 - q)}$, so $z_1 = {sf(z1, 4)}$ and $z_2 = {sf(z2, 4)}$. The equations are ${a} = \\mu {'-' if z1 < 0 else '+'} {sf(abs(z1), 4)}\\sigma$ and ${b} = \\mu + {sf(z2, 4)}\\sigma$. Subtract: ${b - a} = {sf(z2 - z1, 4)}\\sigma$, so $\\sigma \\approx {B2}$ and $\\mu \\approx {A_}$.",
             "Write one equation with $z$ for each of the two probabilities.", [near(ss, B2), near(f"{b}-{ez(1 - q)}*{ss}", A_)])


# ---------------------------------------------------------------- M
M = Part("M", 3, "Exam-style problems", "Each problem joins two ideas. Decide which model you need first and write down its result before you go on.",
         "Join a diagram, a distribution or a regression line with another idea of the topic.",
         "Write each part as a probability statement. The result of the first model is often the $p$ of the second.")


@M.kind("multi-step", 1, [(5, Q("0.2")), (4, Q("0.3")), (3, Q("0.4"))])
def _(n, p):
    u = 1 - (1 - p)**n
    v = n * p * (1 - p)
    us = format(float(u), ".10g")
    return N(f"$X \\sim \\mathrm{{B}}({n},\\ p)$ and $P(X \\ge 1) = {us}$. Find the variance of $X$.", v,
             [(n * p, "mean", "That is the mean, $np$."), (p, "stops-early", "That is the value of $p$."), (p * (1 - p), "n-lost", "The factor $n$ is missing."), (n * (1 - p), "failures", "That is the expected number of failures.")],
             f"$P(X = 0) = 1 - {us} = {format(float((1 - p)**n), '.10g')}$. This is $(1 - p)^{n}$, so $1 - p = {n_(1 - p)}$ and $p = {n_(p)}$. The variance is ${n} \\cdot {n_(p)} \\cdot {n_(1 - p)} = {n_(v)}$.",
             "Which event is the complement of “at least $1$”? Write its probability in terms of $p$.", [eq(f"1-(1-{S(p)})**{n}", Q(us)), eq(f"{n}*{S(p)}*(1-{S(p)})", v)])


@M.kind("figure", 2, [([(0, 0), (10, 20), (20, 60), (30, 76), (40, 80)], 5, 4, 20, "Time (minutes)", "more than", 1), ([(0, 0), (4, 6), (8, 18), (12, 36), (20, 40)], 2, 2, 8, "Distance (km)", "more than", 1), ([(50, 0), (60, 15), (70, 35), (80, 45), (90, 50)], 5, 5, 60, "Mass (kg)", "less than", 0)])
def _(kn, xs, ys, t, xl, w, up):
    n = kn[-1][1]
    c = dict(kn)[t]
    g = n - c if up else c
    v = Q(g * (g - 1), n * (n - 1))
    u = xl.split("(")[1][:-1]
    W_ = {"Time": ("the waiting times", "patients", "waited"), "Distance": ("the distances to school", "students", "live"), "Mass": ("the masses", "athletes", "have a mass of")}[xl.split(" (")[0]]
    if W_[2] == "live":
        u += " from school"
    return N(f"The cumulative frequency graph shows {W_[0]} of ${n}$ {W_[1]}. Two different {W_[1]} are chosen at random. Find the probability that both {W_[2]} {w} ${t}$ {u}.", v,
             [(Q(g * g, n * n), "replacement", "This allows the same one to be chosen twice."), (Q((n - g) * (n - g - 1), n * (n - 1)), "other-side", f"This uses the values on the other side of ${t}$."), (Q(g, n), "one-person", "That is the probability for one of them only."), (Q(g, n) * Q(g - 1, n), "denominator", "After the first choice there is one fewer in the total too.")],
             (f"At ${t}$ the graph gives ${c}$, so ${n} - {c} = {g}$ of them have more." if up else f"At ${t}$ the graph gives ${c}$, so ${c}$ of them have less.") + f" The probability is $\\frac{{{g}}}{{{n}}} \\cdot \\frac{{{g - 1}}}{{{n - 1}}} = {rat(v)}$.",
             f"How many of the ${n}$ values are {w} ${t}$?", [eq(f"Rational({g},{n})*Rational({g - 1},{n - 1})", v), eq(f"{c}+{n - c}", n)], cum(kn, xs, ys, xl), f=fr)


@M.kind("explain", 2, [(Q(2), Q(5), 4, 3), (Q("-0.5"), Q(12), 6, 2), (Q("1.2"), Q(-4), -5, 10)])
def _(a, b, h, k):
    A_, B2 = k * a, k * (b - a * h)
    e = lambda p, q: f"${ln(p, q)}$"
    ch = f"increased by ${h}$" if h > 0 else f"reduced by ${-h}$"
    return E(f"The regression line of $y$ on $x$ for some data is ${ln(a, b)}$. Then every $x$-value is {ch} and every $y$-value is multiplied by ${k}$. Find the equation of the new regression line of $y$ on $x$ in the form $y = ax + b$.", e(A_, B2),
             [(e(A_, k * b), "shift-ignored", "The change of the $x$-values also changes the constant term."), (e(A_, k * (b + a * h)), "wrong-direction", "The change of the $x$-values was made in the wrong direction."), (e(a, B2), "gradient-kept", "The gradient is multiplied by the factor as well."), (e(A_, b - a * h), "constant-not-multiplied", "The constant term has to be multiplied by the factor as well.")],
             f"An old $x$ is the new $x$ {'minus' if h > 0 else 'plus'} ${abs(h)}$, and a new $y$ is ${k}$ times the old one. So $y = {k}({n_(a)}(x {'-' if h > 0 else '+'} {abs(h)}) {'-' if b < 0 else '+'} {n_(abs(b))}) = {ln(A_, B2)[4:]}$.",
             "Take a point on the old line. Where does it move?", [f"Eq(expand({k}*({S(a)}*(x-({h}))+({S(b)}))-({S(A_)}*x+({S(B2)}))), 0)"])


@M.kind("modelling", 2, [("The mass of a bag of sugar, in grams, is normally distributed with mean $250$ and standard deviation $5$. A bag is too light if its mass is less than $242$ g. A shop buys $12$ bags. Find the probability that at least $2$ of them are too light.", 250, 5, None, 242, 12, range(2, 13), "P(Y \\ge 2)", (1,)),
                         ("The length of a bus ride, in minutes, is normally distributed with mean $30$ and standard deviation $4$. A ride is late if it is longer than $35$ minutes. Mia takes $20$ rides. Find the probability that at most $1$ of them is late.", 30, 4, 35, None, 20, range(0, 2), "P(Y \\le 1)", (1,)),
                         ("The length of a rod, in cm, is normally distributed with mean $8$ and standard deviation $0.5$. A rod can be used if its length is between $7.4$ cm and $8.6$ cm. Find the probability that exactly $8$ of $10$ rods can be used.", 8, Q("0.5"), Q("7.4"), Q("8.6"), 10, (8,), "P(Y = 8)", (8,))])
def _(t, mu, sd, a, b, n, ks, ev, one):
    p = (phi(float((b - mu) / sd)) if b is not None else 1) - (phi(float((a - mu) / sd)) if a is not None else 0)
    f = lambda p, ks: sum(math.comb(n, k) * p**k * (1 - p)**(n - k) for k in ks)
    ks = list(ks)
    sg1 = {250: "bag", 30: "ride", 8: "rod"}[mu]
    v = f(p, ks)
    px = f"(({ph(zt(b, mu, sd)) if b is not None else 1})-({ph(zt(a, mu, sd)) if a is not None else 0}))"
    rest = [k for k in range(n + 1) if k not in ks]
    ex = "+".join(f"binomial({n},{k})*{px}**{k}*(1-{px})**{n - k}" for k in (ks if len(ks) < 4 else rest))
    ex = ex if len(ks) < 4 else f"1-({ex})"
    return G(f"{t} The items are independent. {SF3}".replace("The items", {250: "The bags", 30: "The rides", 8: "The rods"}[mu]), v,
             [(p, "stops-early", f"That is the probability for one {sg1}. Now a binomial distribution is needed."), (f(p, [1]) if len(ks) > 1 else p**8, "exactly" if len(ks) > 1 else "no-coefficient", "That is the probability of exactly $1$." if len(ks) > 1 else "The binomial coefficient and the other two rods are missing."), (1 - v, "complement"), (f(1 - p, ks), "p-swapped", "The probabilities of the event and of its complement were swapped.")],
             f"The probability for one {sg1} is $p = {sf(p, 4)}$. Let $Y$ be the number of such {sg1}s among ${n}$, so $Y \\sim \\mathrm{{B}}({n},\\ p)$. With $p$ not rounded, ${ev} = @v \\approx @a$.",
             "Find the normal probability first. It is the $p$ of a binomial distribution.", [near(ex, sf(v))])


@M.kind("multi-step", 3, [("eggs", "box", "broken", 10, Q("0.05"), 1, 8, 2), ("bulbs", "pack", "faulty", 6, Q("0.12"), 0, 5, 3), ("apples", "bag", "bad", 12, Q("0.08"), 2, 10, 1)])
def _(it, bx, bad, n, p, r, N2, k):
    q = 1 - bp(n, p, range(r + 1))
    v = math.comb(N2, k) * q**k * (1 - q)**(N2 - k)
    lim = {0: f"at least one of the {it} is {bad}", 1: f"more than one of the {it} is {bad}", 2: f"more than two of the {it} are {bad}"}[r]
    pl = {"box": "boxes", "pack": "packs", "bag": "bags"}[bx]
    qs = f"(1-{bt(n, p, range(r + 1))})"
    q1 = bp(n, p, [r + 1])
    return G(f"Each {bx} holds ${n}$ {it}. Each of the {it} is {bad} with probability ${n_(p)}$, independently. A {bx} is sent back if {lim}. A shop gets ${N2}$ {pl}. Find the probability that exactly ${k}$ of them {'is' if k == 1 else 'are'} sent back. {SF3}", v,
             [(q, "stops-early", f"That is the probability that one {bx} is sent back."), (q**k * (1 - q)**(N2 - k), "no-coefficient", f"The binomial coefficient is missing. Any ${k}$ of the ${N2}$ {pl} can be sent back." if k > 1 else f"The binomial coefficient is missing. Any one of the ${N2}$ {pl} can be sent back."), (bp(N2, p, [k]), "first-model-skipped", f"The probability for one of the {it} was used for a whole {bx}."), (math.comb(N2, k) * q1**k * (1 - q1)**(N2 - k), "exactly", f"A {bx} is also sent back with a larger number of {bad} {it}.")],
             f"For one {bx}, $X \\sim \\mathrm{{B}}({n},\\ {n_(p)})$ and $P(X > {r}) = {sf(q, 5)}$. Let $Y$ be the number of {pl} sent back, so $Y \\sim \\mathrm{{B}}({N2},\\ {sf(q, 5)})$. With the value not rounded, $P(Y = {k}) = @v \\approx @a$.",
             f"First find the probability that one {bx} is sent back.", [near(f"binomial({N2},{k})*{qs}**{k}*(1-{qs})**{N2 - k}", sf(v))])


@M.kind("modelling", 3, [("melons", "kg", Q("1.5"), Q("0.2"), Q("1.3"), Q("1.8"), Q("1.2"), Q("2"), Q("3"), 1000), ("fish", "cm", 40, 6, 32, 46, 2, 5, 8, 500), ("pumpkins", "kg", 5, Q("1.2"), 4, 7, 3, 4, 6, 200)])
def _(it, u, mu, sd, a, b, pa, pm, pb, n):
    p1, p3 = phi(float((a - mu) / Q(sd))), 1 - phi(float((b - mu) / Q(sd)))
    p2 = 1 - p1 - p3
    f = lambda x, y, z: n * (float(pa) * x + float(pm) * y + float(pb) * z)
    v = f(p1, p2, p3)
    e1, e3 = ph(zt(a, mu, sd)), f"(1-{ph(zt(b, mu, sd))})"
    w = "length" if u == "cm" else "mass"
    return G(f"The {w} of the {it} on a farm, in {u}, is normally distributed with mean ${n_(mu)}$ and standard deviation ${n_(sd)}$. The table shows the price of one {it.rstrip("s")}. The farm sells ${n}$ {it}. Find the expected income in euros. {SF3}" + table([w.capitalize(), f"Less than ${n_(a)}$", f"${n_(a)}$ to ${n_(b)}$", f"More than ${n_(b)}$"], [["Price (euros)", m(pa), m(pm), m(pb)]]), v,
             [(n * float(pa + pm + pb) / 3, "plain-mean", "The three prices were given the same weight. Use the probability of each group."), (v / n, "one-item", "That is the expected income from one. Multiply by the number that is sold."), (f(p3, p2, p1), "swapped", "The probabilities of the small and the large ones are swapped."), (str(int(n * pm)), "middle-only", "Not all of them are in the middle group.")],
             f"The probabilities are ${sf(p1, 4)}$, ${sf(p2, 4)}$ and ${sf(p3, 4)}$. The expected price of one is ${n_(pa)} \\cdot {sf(p1, 4)} + {n_(pm)} \\cdot {sf(p2, 4)} + {n_(pb)} \\cdot {sf(p3, 4)} = {sf(v / n, 5)}$. For ${n}$ the income is about $@a$ euros.",
             "The price is a discrete random variable. Which three probabilities do you need?", [near(f"{n}*({S(pa)}*{e1}+{S(pm)}*(1-{e1}-{e3})+{S(pb)}*{e3})", sf(v))])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Take your time. A small case or a sketch often shows the way.",
         "Join several ideas of statistics and probability in one longer argument.",
         "Write what is unknown with one letter, then use every condition, also that no probability is negative.")


@Z.kind("multi-step", 1, [(8, Q(3), Q(2), 5, 35), (9, Q(2), Q(-1), 6, 31), (11, Q("-1.5"), Q(40), 10, 1)])
def _(n, a, b, mx, y):
    my = a * mx + b
    ny = (n * my + y) / (n + 1)
    c = ny - a * mx
    # a real data set with this line and this mean, to be sure of the idea
    xs = [mx + i - Q(n - 1, 2) for i in range(n)]
    e = [0] * n
    e[0], e[1], e[-2], e[-1] = 1, -1, -1, 1
    ys = [a * v + b + d for v, d in zip(xs, e)]
    assert reg(xs, ys) == (a, b) and reg(xs + [Q(mx)], ys + [Q(y)]) == (a, c)
    s = lambda v: "[" + ",".join(S(q) for q in v) + "]"
    X, Y = xs + [Q(mx)], ys + [Q(y)]
    return E(f"The regression line of $y$ on $x$ for ${n}$ data points is ${ln(a, b)}$, and $\\bar{{x}} = {mx}$. The point $({mx},\\ {y})$ is added to the data. Find the equation of the new regression line of $y$ on $x$.", f"${ln(a, c)}$",
             [(f"${ln(a, b)}$", "no-change", f"The new point is not on the line. At $x = {mx}$ the line gives ${n_(my)}$."), (f"${ln(a, y - a * mx)}$", "through-new-point", "This line passes through the new point. The line has to pass through the new mean point."), (f"${ln(a, (my + y) / 2 - a * mx)}$", "equal-weight", f"The old mean stands for ${n}$ points and the new point for only one."), (f"${ln(a + 1, c - mx)}$", "gradient", "The new point lies at the mean of $x$, so it does not turn the line.")],
             f"The new point has $x = \\bar{{x}}$, so it adds nothing to $\\sum (x - \\bar{{x}})^2$ or to $\\sum (x - \\bar{{x}})(y - \\bar{{y}})$. The gradient stays ${n_(a)}$. The old mean of $y$ is ${n_(my)}$, and the new one is $\\frac{{{n} \\cdot {n_(my)} + {y}}}{{{n + 1}}} = {n_(ny)}$. The line passes through $({mx},\\ {n_(ny)})$, so it is ${ln(a, c)}$.",
             "What happens to the mean of $x$, and to the mean of $y$? Does the new point turn the line or only move it?", [eq(rtx([S(q) for q in X], [S(q) for q in Y]), a), eq(f"({'+'.join(f'({S(q)})' for q in Y)})/{n + 1}-({S(a)})*{mx}", c)])


@Z.kind("multi-step", 2, [((1, 2, 3), Q("2.2"), Q("0.2"), Q("0.6")), ((0, 1, 2), Q("0.7"), Q(0), Q("0.35")), ((0, 1, 3), Q("1.5"), Q("0.25"), Q("0.5"))])
def _(xs, ev, lo, hi):
    a, b, c = xs
    # with t = P(X = c): P(X = b) = u - vt and P(X = a) = 1 - t - P(X = b)
    u, v = Q(ev - a) / (b - a), Q(c - a, b - a)
    p, q = max(Q(0), Q(u - 1) / (v - 1)), min(Q(1), u / v)
    assert (p, q) == (lo, hi)
    it = lambda x, y: f"${n_(x)} \\le t \\le {n_(y)}$"
    f1, f0 = f"{n_(u)} - {n_(v)}t", f"{n_(1 - u)} + {'' if v == 2 else n_(v - 1)}t" if u != 1 else f"{n_(v - 1)}t"
    if 1 - u < 0:
        f0 = f"{'' if v == 2 else n_(v - 1)}t - {n_(u - 1)}"
    return E(f"The random variable $X$ takes no values other than ${a}$, ${b}$ and ${c}$, and $E(X) = {n_(ev)}$. Let $t = P(X = {c})$. Find all possible values of $t$. Write your answer in the form $p \\le t \\le q$.", it(lo, hi),
             [(it(0, 1), "no-condition", "Not every $t$ from $0$ to $1$ works. The other two probabilities must not be negative either."), (it(0, hi) if lo else it(0, min(Q(1), ev)), "one-condition", f"The condition $P(X = {a}) \\ge 0$ was not used." if lo else f"The expected value is not an upper limit for $t$. Use ${b} \\cdot P(X = {b}) + {c}t = {n_(ev)}$."), (it(lo, 1), "one-condition", f"The condition $P(X = {b}) \\ge 0$ was not used."), (it(lo, hi / 2 + Q(1, 2)), "arith", f"Check whether $P(X = {b})$ is negative at the upper end.")],
             f"The sum and the expected value give $P(X = {b}) = {f1}$ and $P(X = {a}) = {f0}$. Neither may be negative. The first gives $t \\le {n_(hi)}$. The second{' gives $t \\ge ' + n_(lo) + '$' if lo else ' is positive for every $t \\ge 0$'}. So {it(lo, hi)}.",
             f"Write $P(X = {a})$ and $P(X = {b})$ in terms of $t$. What must be true of them?", [eq(f"{a}*(1-{S(t)}-({S(u - v * t)}))+{b}*({S(u - v * t)})+{c}*{S(t)}", ev) for t in (lo, hi)] + [eq(str(S(u - v * hi)), 0), eq(f"Min(1-{S(lo)}-{S(u - v * lo)}, {S(lo)})", 0)])


@Z.kind("multi-step", 2, [("Ana", "Ben", Q(1, 3), Q(1, 4)), ("Mina", "Leo", Q(1, 4), Q(1, 3)), ("Bat", "Nora", Q(2, 5), Q(1, 2))])
def _(x, y, p, q):
    r = (1 - p) * (1 - q)
    v = p / (1 - r)
    return N(f"{x} and {y} throw at a target in turn. {x} throws first. {x} hits with probability ${rat(p)}$ and {y} with probability ${rat(q)}$, independently. The first to hit wins. Find the probability that {x} wins.", v,
             [(1 - v, "complement", f"That is the probability that {y} wins."), (p, "first-throw", f"{x} can also win on a later throw."), (p + r * p, "two-rounds", "This stops after two rounds. The game can go on for any number of rounds."), (p / (p + q), "ratio-only", f"This gives no advantage for throwing first."), (r, "ratio", "That is the probability that nobody hits in the first round.")],
             f"Nobody hits in a round with probability ${rat(1 - p)} \\cdot {rat(1 - q)} = {rat(r)}$. {x} wins in round $1$, $2$, $3$ and so on with probability ${rat(p)} + {rat(p)} \\cdot {rat(r)} + {rat(p)} \\cdot \\left({rat(r)}\\right)^2 + \\ldots$ This is a geometric series with sum ${rat(p)} \\div \\left(1 - {rat(r)}\\right) = {rat(v)}$.",
             f"What must happen before {x} can win on the second throw? Look for a geometric series.", [eq(f"{S(p)}*Sum({S(r)}**k, (k, 0, oo)).doit()", v), eq(f"{S(p)}+(1-{S(p)})*(1-{S(q)})*{S(v)}", v)], f=fr)


@Z.kind("reverse", 3, [(5, Q("0.3")), (6, Q("0.4")), (3, Q("0.2"))])
def _(k, p):
    ns = [n for n in range(k, 80) if all(bp(n, p, [j]) < bp(n, p, [k]) for j in range(n + 1) if j != k)]
    j = lambda v: f"${',\\ '.join(map(str, v))}$"
    lo, hi = k / p, (k + 1) / p
    mean = [n for n in range(1, 90) if k <= n * p < k + 1]
    return E(f"$X \\sim \\mathrm{{B}}(n,\\ {n_(p)})$, and the only mode of $X$ is ${k}$. This means that $P(X = {k})$ is greater than $P(X = r)$ for every other $r$. Find all possible values of $n$.", j(ns),
             [(j([n + 1 for n in ns]), "n-plus-one", "These are the values of $n + 1$."), (j(mean), "mean-rule", f"This looks for a mean from ${k}$ to ${k + 1}$. The mode follows a slightly different rule."), (j(ns + [ns[-1] + 1]), "extra", "For the greatest of these the mode is not only the given number."), (j(ns[1:]), "one-missed", "One value of $n$ is missing.")],
             f"$\\frac{{P(X = r)}}{{P(X = r - 1)}} = \\frac{{(n - r + 1) \\cdot {n_(p)}}}{{r \\cdot {n_(1 - p)}}}$, and this is greater than $1$ when $r < {n_(p)}(n + 1)$. So the only mode is ${k}$ when ${k} < {n_(p)}(n + 1) < {k + 1}$, that is ${n_(lo)} < n + 1 < {n_(hi)}$. This gives $n = {j(ns)[1:]}.",
             "Compare $P(X = r)$ with $P(X = r - 1)$. When are the probabilities still growing?",
             [f"{bt(n, p, [k])} > Max({bt(n, p, [k - 1])}, {bt(n, p, [k + 1])})" for n in ns] + [f"{bt(ns[0] - 1, p, [k])} <= {bt(ns[0] - 1, p, [k - 1])}", f"{bt(ns[-1] + 1, p, [k])} <= {bt(ns[-1] + 1, p, [k + 1])}"])


@Z.kind("modelling", 3, [("bolts", "length", "mm", 60, 50, 2, 52, 3, 53), ("candles", "burning time", "hours", 70, 20, Q("1.5"), 22, 2, 23), ("loaves", "mass", "g", 40, 500, 10, 510, 8, 515)])
def _(it, w, u, sh, a, s, b, t, k):
    pa, pb = 1 - phi(float((k - a) / Q(s))), 1 - phi(float((k - b) / Q(t)))
    g = sh / 100
    A_, B2 = g * pa, (1 - g) * pb
    v = B2 / (A_ + B2)
    ea, eb = f"(1-{ph(zt(k, a, s))})", f"(1-{ph(zt(k, b, t))})"
    return G(f"Machine $A$ makes ${sh}\\%$ of the {it} in a factory and machine $B$ makes the rest. The {w} in {u} is normally distributed. For $A$ the mean is ${a}$ and the standard deviation is ${n_(s)}$. For $B$ they are ${b}$ and ${t}$. One of the {it} is chosen at random, and its {w} is more than ${k}$ {u}. Find the probability that it was made by machine $B$. {SF3}", v,
             [(1 - v, "complement", "That is the probability for machine $A$."), (B2, "joint"), (pb, "wrong-condition", "Here machine $B$ is the condition. The question is the other way round."), (pb / (pa + pb), "shares-lost", "The two machines do not make the same number. Use their shares.")],
             f"$P(X > {k})$ is ${sf(pa, 4)}$ for $A$ and ${sf(pb, 4)}$ for $B$. The two paths of the tree are ${n_(Q(sh, 100))} \\cdot {sf(pa, 4)} = {sf(A_, 4)}$ and ${n_(1 - Q(sh, 100))} \\cdot {sf(pb, 4)} = {sf(B2, 4)}$. The answer is $\\frac{{{sf(B2, 4)}}}{{{sf(A_, 4)} + {sf(B2, 4)}}} \\approx @a$.",
             "Make a tree: first the machine, then more or less than the given value.", [near(f"((1-Rational({sh},100))*{eb})/(Rational({sh},100)*{ea}+(1-Rational({sh},100))*{eb})", sf(v))])


PARTS = [A, B, C, D, Ee, Fp, Gp, H, I, J, K, L, M, Z]
