# -*- coding: utf-8 -*-
"""SAT · Linear Inequalities (English only).

Skill: solve inequalities in one variable, write conditions from words, read and
write half-planes, combine two conditions, and find constants from a solution set.
What goes wrong: the sign is not turned when dividing by a negative number (or is
turned for no reason), the end number is counted or dropped by mistake, a whole
answer is rounded the wrong way, shading follows the sign before y stands alone,
a point is tested in only one inequality of a system.
Can do it: chooses the sign from the meaning, checks the end number, and works
back from a solution set to an unknown constant.
"""
import math

from bank_kit import WHY, E, Part, Q, S, dec, geo_fig, ineq_line, lin, par, plane, pt, rat, region, seg, sg, table

ENGLISH = True
UNIT, PREFIX = "linear-inequalities", "sat-iq"
TITLE = "Linear Inequalities"
BLURB = "Solving and writing inequalities, whole-number limits, ranges, shaded regions, systems of conditions and unknown constants."
MASTERY = {
    "skill": "Solve and write linear inequalities in one and two variables, read shaded regions, and combine several conditions in a real situation.",
    "mistakes": [
        "Keeping the direction of the sign when dividing by a negative number.",
        "Turning the sign because a negative number appears, not because of a division by it.",
        "Counting the end number when the inequality is strict, or leaving it out when it belongs.",
        "Rounding a whole-number answer the wrong way.",
        "Testing a point in only one inequality of a system.",
    ],
    "canDo": "Chooses the sign from the meaning, checks the end number, reads a region both ways, and works back from the solutions to an unknown constant.",
}
WHY.update({
    "not-flipped": "Dividing both sides by a negative number turns the sign around.",
    "flipped": "The sign points the wrong way. Test one number.",
    "boundary": "Check the end number. Does it make the condition true?",
    "sign": "A sign was lost in the working.",
    "round": "The answer was rounded the wrong way for this condition.",
    "fixed-part": "The fixed part was left out.",
    "one-side": "Only half of the condition is used here.",
    "swapped": "The numbers belong to the other quantities.",
    "stopped-early": "That is a step on the way, not the final answer.",
    "distribute": "The factor multiplies every term in the brackets.",
    "count-not-weight": "That counts the items. Each one has to be multiplied by its own amount.",
    "off-by-one": "Count again and check both ends.",
    "slope": "Read the slope of the boundary line again.",
    "arith": "There is a slip in the arithmetic.",
})

# --- helpers ----------------------------------------------------------------
LE, GE = "\\le", "\\ge"
FLIP = {"<": ">", ">": "<", LE: GE, GE: LE}
SOFT = {"<": LE, ">": GE, LE: "<", GE: ">"}
PY = {"<": "<", ">": ">", LE: "<=", GE: ">="}
OP = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, LE: lambda a, b: a <= b, GE: lambda a, b: a >= b}


def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def iq(s, v, x="x"):
    return f"${x} {s} {v if isinstance(v, str) else rat(v)}$"


def mid(a, s, t, b, x="x"):
    return f"${rat(a)} {s} {x} {t} {rat(b)}$"


def test(cond, x, yes, no):
    """cond in Python signs holds for every number in yes and for none in no."""
    side = [c for c in ("<=", ">=", "<", ">") if c in cond][0]
    a, b = cond.split(side)
    f = lambda v: f"({a}).subs({x}, {S(v)}) {side} ({b}).subs({x}, {S(v)})"
    return [f(v) for v in yes] + [f"Not({f(v)})" for v in no]


def ends(s, v):
    """One number inside and one outside x (s) v, and v itself."""
    v = Q(v)
    inn, out = (v - 1, v + 1) if s in ("<", LE) else (v + 1, v - 1)
    return ([v, inn], [out]) if s in (LE, GE) else ([inn], [v, out])


def half(m, b, s):
    """y (s) mx + b as (a, b, c) for region()."""
    return (-Q(m), 1, b) if s in ("<", LE) else (Q(m), -1, -Q(b))


def shaded(*hs, x=(-6, 6), y=(-6, 6)):
    return plane(x=x, y=y, regions=[region(x, y, [half(*h) for h in hs])], lines=[(m, b, None, s in ("<", ">")) for m, b, s in hs])


def yq(s, m, b):
    return f"$y {s} {lin(m, b)}$"


# ---------------------------------------------------------------- A
A = Part("A", 1, "Solving inequalities", "Solve like an equation. The sign turns only when you multiply or divide by a negative number.",
         "Solve a linear inequality in one variable and decide what happens at the end number.",
         "Solve, then test the end number and one number inside.")


@A.kind("direct", 1, [(5, 3, "<", 17), (-2, 4, GE, 18), (1, 5, LE, -14)])
def _(a, b, s, c):
    v = Q(c - a, -b)
    t = FLIP[s]
    return E(f"Solve ${a} - {b}x {s} {c}$. Write the answer as an inequality for $x$.",
             iq(t, v), [(iq(s, v), "not-flipped"), (iq(t, -v), "sign"), (iq(SOFT[t], v), "boundary")],
             f"{'Subtract' if a > 0 else 'Add'} ${abs(a)}$: ${-b}x {s} {c-a}$. Divide by ${-b}$ and turn the sign: $x {t} {rat(v)}$.",
             "What is the coefficient of $x$ when you divide?", test(f"{a}-{b}*x {PY[s]} {c}", "x", *ends(t, v)))


@A.kind("find-the-mistake", 1, [("Ivo", 3, 20, LE, 8), ("Hana", 5, 7, "<", -28), ("Tariq", 4, -2, ">", -26)])
def _(who, m, b, s, c):
    v = Q(c - b, m)
    return E(f"{who} solves ${lin(m, b)} {s} {c}$. The first line is ${m}x {s} {c-b}$ and the second line is $x {FLIP[s]} {rat(v)}$. One of these lines is wrong. Write the correct solution as an inequality for $x$.",
             iq(s, v), [(iq(FLIP[s], v), "flipped", f"This repeats the mistake. The division is by ${m}$, which is positive."), (iq(s, -v), "sign"), (iq(SOFT[s], v), "boundary")],
             f"The first line is right. Dividing by ${m}$, a positive number, does not turn the sign, so $x {s} {rat(v)}$.",
             "By which number is the inequality divided in the last step?", test(f"{m}*x+({b}) {PY[s]} {c}", "x", *ends(s, v)))


@A.kind("figure", 2, [(2, LE, 11, 3, LE, -1, 7), (3, ">", 4, -2, ">", -6, 2), (-2, "<", 9, 4, ">", 0, 8)])
def _(m, s, c, a, t, lo, hi):
    k = c - m * a
    return E(f"The number line shows all the solutions of ${lin(m, 0)} + k {s} {c}$, where $k$ is a constant. What is the value of $k$?",
             n(k), [(n(c + m * a), "sign", f"At the end number, ${m} \\cdot {par(a)} + k$ equals ${c}$. Solve this for $k$."), (n(a), "stopped-early", "That is the end number of the solutions, not $k$."), (n(c - a), "arith", f"The end number has to be multiplied by ${m}$ first."), (n(c), "stopped-early", "That is the right side of the inequality.")],
             f"The solutions end at $x = {a}$, where both sides are equal: ${m} \\cdot {par(a)} + k = {c}$, so $k = {k}$.",
             "What is true of the two sides at the end number?", test(f"{m}*x+({k}) {PY[s]} {c}", "x", *ends(t, a)), fig=ineq_line(a, t, lo, hi))


@A.kind("multi-step", 2, [(5, -2, ">", 2, 9), (2, 3, ">", 5, -4), (4, 1, GE, 6, -7)])
def _(p, q, s, r, t):
    def ans(k):  # px + k (s) rx + t
        v = Q(t - k, p - r)
        u = s if p > r else FLIP[s]
        i = (math.floor(v) + 1 if u == ">" else math.ceil(v)) if u in (">", GE) else (math.ceil(v) - 1 if u == "<" else math.floor(v))
        return v, u, i
    v, u, i = ans(p * q)
    up = u in (">", GE)
    assert v.q != 1
    return E(f"What is the {'least' if up else 'greatest'} integer $x$ that satisfies ${p}({lin(1, q)}) {s} {lin(r, t)}$?",
             n(i), [(n(i - 1 if up else i + 1), "round", f"Test this number. The solutions are $x {u} {rat(v)}$."), (n(ans(q)[2]), "distribute"), (n(v), "stopped-early", "That is the end number. The question asks for an integer.")],
             f"${lin(p, p*q)} {s} {lin(r, t)}$, so ${lin(p-r, 0)} {s} {t-p*q}$ and $x {u} {rat(v)}$. The {'least' if up else 'greatest'} integer is ${i}$.",
             "Expand the brackets and collect the terms with $x$ on one side.", test(f"{p}*(x+({q})) {PY[s]} {r}*x+({t})", "x", [i], [i - 1 if up else i + 1]))


@A.kind("reverse", 3, [(3, -5, 7, 2, 1), (2, 3, 9, 3, -4), (5, 2, -8, 3, 4)])
def _(m, b, c, t, e):
    v = t * (c - b) + e
    return E(f"If ${lin(m, b)} < {c}$, then ${lin(t*m, e)} < k$. What is the least value of $k$ for which this is always true?",
             n(v), [(n(t * c + e), "arith", f"The constant ${b}$ was not taken into account."), (n(Q(c - b, m)), "stopped-early", f"That is the limit for $x$, not for ${lin(t*m, e)}$."), (n(t * (c + b) + e), "sign")],
             f"${lin(m, 0)} < {c-b}$. Multiply by ${t}$: ${lin(t*m, 0)} < {t*(c-b)}$. So ${lin(t*m, e)} < {v}$, and ${v}$ is the least such $k$.",
             f"You do not need $x$. How is ${t*m}x$ related to ${m}x$?", [f"Eq(({t*m}*x+({e})).subs(x, solve(Eq({m}*x+({b}), {c}), x)[0]), {v})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, "From words to an inequality", "Write the inequality only. Do not solve it.",
         "Turn “at most”, “at least”, “more than” and “for every” into an inequality.",
         "Name the quantity that has a limit, write it with the variable, then choose the sign.")


@B.kind("stripped-drill", 1, [("A lift can carry at most $600$ kilograms. Two workers with a total mass of $150$ kilograms ride with $n$ boxes of $22$ kilograms each. Write an inequality for $n$", 150, 22, LE, 600, "n"),
                              ("Rosa has $40$ dollars and saves $15$ dollars every week. After $w$ weeks she wants to have more than $250$ dollars. Write an inequality for $w$", 40, 15, ">", 250, "w"),
                              ("A tank holds $500$ litres and loses $12$ litres every minute. After $t$ minutes there must still be at least $80$ litres. Write an inequality for $t$", 500, -12, GE, 80, "t")])
def _(st, a, m, s, c, x):
    A_ = lambda p, q, z: f"${q} {'-' if m < 0 else '+'} {lin(abs(p), 0, x)} {z} {c}$"
    v = Q(c - a, m)
    return E(f"{st}. Do not solve it.", A_(m, a, s),
             [(A_(m, a, FLIP[s]), "flipped", "Which side of the limit is allowed?"), (A_(m, a, SOFT[s]), "boundary", "Is the limit itself allowed?"), (A_(a, abs(m), s), "swapped", f"The number that repeats must multiply ${x}$. The fixed number stands alone.")],
             f"The amount is ${a} {sg(m).split()[0]} {lin(abs(m), 0, x)}$. The words give the sign ${s}$: {A_(m, a, s)}.",
             "Write the total amount first. Then ask whether the limit itself is allowed.",
             test(f"{a}+({m})*{x} {PY[s]} {c}", x, *ends(s if m > 0 else FLIP[s], v)))


@B.kind("stripped-drill", 1, [("Omar earns $12$ dollars an hour as a tutor and $15$ dollars an hour in a shop. He works $x$ hours as a tutor and $y$ hours in the shop. He wants to earn at least $180$ dollars", 12, 15, GE, 180),
                              ("A van carries $x$ crates of $30$ kilograms and $y$ boxes of $12$ kilograms. The total mass must not be more than $900$ kilograms", 30, 12, LE, 900),
                              ("A meal has $x$ grams of rice with $4$ calories in each gram and $y$ grams of oil with $9$ calories in each gram. The two together must have fewer than $700$ calories", 4, 9, "<", 700)])
def _(st, p, q, s, c):
    A_ = lambda a, b, z: f"${lin(a, 0)} + {lin(b, 0, 'y')} {z} {c}$"
    return E(f"{st}. Write an inequality for $x$ and $y$.", A_(p, q, s),
             [(A_(1, 1, s), "count-not-weight", "This adds $x$ and $y$ without their rates."), (A_(p, q, FLIP[s]), "flipped", "Read the limit again. Must the total stay above it or below it?"), (A_(q, p, s), "swapped", "Each number must multiply its own variable.")],
             f"The total is ${p}x + {q}y$. Its limit gives {A_(p, q, s)}.",
             "What does the first part give for $x$, and the second part for $y$?",
             [f"Eq(({p}*x+{q}*y).subs([(x, {S(Q(c, p))}), (y, 0)]), {c})", f"Eq(({p}*x+{q}*y).subs([(x, 0), (y, {S(Q(c, q))})]), {c})"])


@B.kind("compare", 2, [("A summer camp needs at least $1$ adult for every $6$ children. There are $a$ adults and $c$ children", "a", "c", 6, "$c \\le 6a$", "$a \\ge 6c$", "$c \\ge 6a$", "$c < 6a$", "adults"),
                       ("A mixture must have at least $3$ grams of flour for every gram of sugar. It has $f$ grams of flour and $s$ grams of sugar", "s", "f", 3, "$f \\ge 3s$", "$s \\ge 3f$", "$f \\le 3s$", "$f > 3s$", "sugar"),
                       ("A library orders no more than $4$ novels for every textbook. It orders $n$ novels and $t$ textbooks", "t", "n", 4, "$n \\le 4t$", "$t \\ge 4n$", "$n \\ge 4t$", "$n < 4t$", "textbooks")])
def _(st, x, y, k, ans, sw, fl, so, what):
    op = "<=" if "\\le" in ans else ">="
    f = lambda v: f"({v} {op} {k}*{x}).subs({x}, 2)"
    return E(f"{st}. Write an inequality for ${x}$ and ${y}$ without fractions.", ans,
             [(sw, "swapped", f"Test it with ${x} = 1$ and ${y} = {k}$. This must be allowed."), (fl, "flipped", f"Test it with ${x} = 1$ and a large ${y}$, then a small ${y}$. Which one is allowed?"), (so, "boundary", f"With ${x} = 1$ and ${y} = {k}$ the condition is exactly met, and this is allowed.")],
             f"The end of what is allowed is ${y} = {k}{x}$: ${x} = 1$ goes with ${y} = {k}$. {'More' if op == '>=' else 'Fewer'} is allowed too, so {ans}.",
             f"Try ${x} = 1$. Which values of ${y}$ are allowed?",
             [f"{2*k} {op} {k}*2", f"{2*k + (1 if op == '>=' else -1)} {op} {k}*2", f"Not({2*k - (1 if op == '>=' else -1)} {op} {k}*2)"])


@B.kind("explain", 2, [("The temperature $t$ in a greenhouse must stay within $3$ degrees of $21$ degrees. Exactly $3$ degrees away is still allowed", 21, 3, LE, "t"),
                       ("A bottle should hold $500$ millilitres. The real volume $v$ may differ from this by at most $15$ millilitres", 500, 15, LE, "v"),
                       ("The speed $s$ of a train must differ from $90$ kilometres an hour by less than $8$ kilometres an hour", 90, 8, "<", "s")])
def _(st, c, r, s, x):
    return E(f"{st}. Write all allowed values of ${x}$ as one double inequality.", mid(c - r, s, s, c + r, x),
             [(iq(s, c + r, x), "one-side", "This gives no lower limit."), (mid(c - r, SOFT[s], SOFT[s], c + r, x), "boundary", f"Is a difference of exactly ${r}$ allowed?"), (mid(r, s, s, c, x), "swapped", f"${r}$ is a distance from ${c}$, not the lower limit.")],
             f"The lower limit is ${c} - {r} = {c-r}$ and the upper limit is ${c} + {r} = {c+r}$. So {mid(c-r, s, s, c+r, x)}.",
             f"The value can be below ${c}$ or above it.", [f"Eq(({c-r}+{c+r})/2, {c})", f"Eq({c+r}-{c}, {r})"])


def rect(a, b):
    return geo_fig({"A": (0, 0), "B": (5, 0), "C": (5, 2.6), "D": (0, 2.6)}, [seg("A", "B", b), seg("B", "C", a), seg("C", "D"), seg("D", "A")], height=140)


@B.kind("figure", 2, [(1, 3, LE, 50, "at most"), (2, -1, GE, 40, "at least"), (1, 5, "<", 62, "less than")])
def _(m, b, s, c, words):
    M, K = 2 * (1 + m), 2 * b
    A_ = lambda p, q, z: f"${lin(p, q, 'w')} {z} {c}$"
    v = Q(c - K, M)
    return E(f"The side lengths of the rectangle are in metres. Its perimeter must be {words} ${c}$ metres. Write an inequality for $w$ in the form $aw + b {s} c$. Do not solve it.",
             A_(M, K, s), [(A_(M // 2, b, s), "one-side", "This adds only two of the four sides."), (A_(M, b, s), "distribute", "The longer side comes twice, with its constant."), (A_(M, K, FLIP[s]), "flipped", f"“{words.capitalize()}” gives the sign ${s}$.")],
             f"The perimeter is $2w + 2({lin(m, b, 'w')}) = {lin(M, K, 'w')}$. So {A_(M, K, s)}.",
             "A rectangle has four sides. Add all of them.", test(f"2*w+2*({m}*w+({b})) {PY[s]} {c}", "w", *ends(s, v)), fig=rect("w", lin(m, b, "w").replace("-", "−")))


# ---------------------------------------------------------------- C
C = Part("C", 2, "Whole numbers and limits", "The answer counts things, so it is a whole number. Decide from the story which way to round.",
         "Model a limit in one variable and round to the right whole number.",
         "Solve the inequality, then test the whole numbers next to the end number.")


@C.kind("modelling", 2, [("A lift can carry at most $600$ kilograms. Two workers with masses of $75$ and $85$ kilograms ride with every load of boxes. Each box has a mass of $24$ kilograms. What is the greatest number of boxes in one load?", 600, 75, 85, 24),
                         ("A memory card holds at most $500$ megabytes. Two videos of $110$ and $95$ megabytes are on it. Each photo needs $7$ megabytes. What is the greatest number of photos that still fit?", 500, 110, 95, 7),
                         ("A truck can carry at most $2000$ kilograms. The driver has a mass of $80$ kilograms and a machine has a mass of $650$ kilograms. Each sack has a mass of $45$ kilograms. What is the greatest number of sacks the truck can carry with them?", 2000, 80, 650, 45)])
def _(st, L, a, b, k):
    v = Q(L - a - b, k)
    i = math.floor(v)
    assert v.q != 1
    return E(st, n(i), [(n(i + 1), "round", f"With ${i+1}$ the total is ${a+b+k*(i+1)}$, which is over the limit."), (n(math.floor(Q(L, k))), "fixed-part", f"The ${a}$ and the ${b}$ also count towards the limit."), (n(math.floor(Q(L - a, k))), "fixed-part", f"The ${b}$ was left out of the total.")],
             f"${a} + {b} + {k}n \\le {L}$, so ${k}n \\le {L-a-b}$ and $n \\le {rat(v)}$, which is a little more than ${i}$. The greatest whole number is ${i}$.",
             "What already counts towards the limit? Take it away first.", [f"{a}+{b}+{k}*{i} <= {L}", f"Not({a}+{b}+{k}*{i+1} <= {L})"])


@C.kind("modelling", 2, [("A band has $140$ dollars and earns $35$ dollars at each concert. The band wants to buy a drum for $500$ dollars. What is the least number of concerts it needs?", 140, 35, 500, "concerts"),
                         ("Nina has read $60$ pages of a book and reads $18$ pages every day from now on. The book has $300$ pages. What is the least number of days she needs to finish it?", 60, 18, 300, "days"),
                         ("A bakery has $95$ rolls ready and bakes $45$ rolls in each batch. A customer orders $500$ rolls. What is the least number of batches it still needs to bake?", 95, 45, 500, "batches")])
def _(st, a, m, c, u):
    v = Q(c - a, m)
    i = math.ceil(v)
    w = (n(i + 1), "boundary", f"${i}$ {u} give exactly ${c}$, and this is enough.") if v.q == 1 else (n(i - 1), "round", f"With ${i-1}$ {u} the total is only ${a+m*(i-1)}$.")
    return E(st, n(i), [w, (n(math.ceil(Q(c, m))), "fixed-part", f"The ${a}$ at the start already count."), (n(math.ceil(Q(c + a, m))), "sign", f"The ${a}$ at the start make the missing amount smaller, not larger.")],
             f"${a} + {m}n \\ge {c}$, so ${m}n \\ge {c-a}$ and $n \\ge {rat(v)}$. The least whole number is ${i}$.",
             "How much is still missing at the start?", [f"{a}+{m}*{i} >= {c}", f"Not({a}+{m}*{i-1} >= {c})"])


@C.kind("compare", 2, [("swimming pool", 45, 4, 9), ("climbing hall", 60, 5, 13), ("tennis club", 36, 3, 9)])
def _(what, f, a, b):
    v = Q(f, b - a)
    i = math.floor(v) + 1
    return E(f"At a {what}, members pay ${f}$ dollars a month and ${a}$ dollars for each visit. Other people pay ${b}$ dollars for each visit. What is the least number of visits in a month for which a member pays less in total?",
             n(i), [(n(i - 1), "boundary", f"For ${i-1}$ visits a member pays ${f+a*(i-1)}$ dollars and other people pay ${b*(i-1)}$ dollars. This is not less."), (n(math.floor(Q(f, b)) + 1), "fixed-part", f"A member also pays ${a}$ dollars for each visit."), (n(math.floor(Q(f, a + b)) + 1), "sign", "Subtract the two prices of a visit. The difference is what a member saves each time.")],
             f"${f} + {a}v < {b}v$, so ${f} < {b-a}v$ and $v > {rat(v)}$. The least whole number is ${i}$.",
             "How much does a member save on each visit? These savings must be more than the monthly payment.", [f"{f}+{a}*{i} < {b}*{i}", f"Not({f}+{a}*{i-1} < {b}*{i-1})"])


@C.kind("figure", 2, [((3, 2, Q(3, 2)), (6, 2), 42), ((4, 2, Q(6, 5)), (5, 3), 50), ((5, 3, Q(7, 5)), (4, 2), 41)])
def _(p, k, B_):
    left = B_ - p[0] * k[0] - p[1] * k[1]
    v = left / p[2]
    i = math.floor(v)
    return E(f"The table shows prices in a shop.{table(['', 'Notebook', 'Ruler', 'Pen'], [['Price (dollars)', *[d(x) for x in p]]])}Mia has ${B_}$ dollars. She buys ${k[0]}$ notebooks and ${k[1]}$ rulers. What is the greatest number of pens she can buy with the rest of the money?",
             n(i), [(n(i + 1), "round", f"${i+1}$ pens cost ${dec(p[2]*(i+1))}$ dollars, but only ${left}$ dollars are left."), (n(math.floor((B_ - p[0] - p[1]) / p[2])), "count-not-weight", "The prices of the notebooks and rulers were counted only once each."), (n(math.floor((B_ - p[0] * k[0]) / p[2])), "fixed-part", "The rulers were not paid for.")],
             f"The notebooks and rulers cost ${k[0]} \\cdot {p[0]} + {k[1]} \\cdot {p[1]} = {B_-left}$ dollars, so ${left}$ dollars are left. ${dec(p[2])}n \\le {left}$ gives $n \\le {rat(v)}$, so $n = {i}$.",
             "First find how much money is left for pens.", [f"{k[0]}*{p[0]}+{k[1]}*{p[1]}+{i}*{S(p[2])} <= {B_}", f"Not({k[0]}*{p[0]}+{k[1]}*{p[1]}+{i+1}*{S(p[2])} <= {B_})"])


@C.kind("multi-step", 3, [(12, 100, 170, "cans"), (15, 90, 200, "bottles"), (8, 50, 110, "jars")])
def _(k, a, b, u):
    lo, hi = math.ceil(Q(a, k)), math.floor(Q(b, k))
    c = hi - lo + 1
    return E(f"One box holds ${k}$ {u}. A shop orders only full boxes and needs at least ${a}$ but not more than ${b}$ {u}. How many different numbers of boxes can it order?",
             n(c), [(n(c - 1), "off-by-one", f"The numbers from ${lo}$ to ${hi}$ include both ends."), (n(hi), "stopped-early", "That is the greatest number of boxes. The question asks how many numbers are possible."), (n(c + 1), "off-by-one", "Test the least and the greatest number of boxes you counted.")],
             f"${a} \\le {k}n \\le {b}$, so ${rat(Q(a, k))} \\le n \\le {rat(Q(b, k))}$. The whole numbers from ${lo}$ to ${hi}$ work, and there are ${c}$ of them.",
             "Find the least and the greatest number of boxes first.", [f"Eq(floor(Rational({b},{k}))-ceiling(Rational({a},{k}))+1, {c})"])


@C.kind("reverse", 3, [(4, 76, 80), (3, 70, 78), (5, 81, 85)])
def _(k, m, g):
    t = g * (k + 2) - m * k
    v = t - 100
    return E(f"The average of the first ${k}$ test scores of Kai is ${m}$. There are $2$ more tests, and the highest possible score on a test is $100$. What is the least score on the next test with which an average of at least ${g}$ on all ${k+2}$ tests is still possible?",
             n(v), [(d(Q(t, 2)), "stopped-early", "That is the average needed on the two tests. The last test can be as high as $100$."), (n(t), "stopped-early", "That is the sum needed on the last two tests."), (n(g), "arith", "The earlier scores are below this average, and the last test can balance only a part. Work with the sums.")],
             f"All tests need a sum of ${k+2} \\cdot {g} = {g*(k+2)}$, and ${k} \\cdot {m} = {m*k}$ is already there. So the two tests need at least ${t}$. With $100$ on the last test, the next one needs ${t} - 100 = {v}$.",
             "What is the best possible score on the last test?", [f"({k}*{m}+{v}+100)/{k+2} >= {g}", f"Not(({k}*{m}+{v-1}+100)/{k+2} >= {g})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, "Between two limits", "A double inequality has three parts. Do the same to all three.",
         "Solve double inequalities and find the range of an expression.",
         "Work on all three parts. If you divide by a negative number, both signs turn.")


@D.kind("direct", 2, [(3, 2, -5, 11, LE, "<"), (1, 3, -11, 10, "<", LE), (7, 1, 2, 12, "<", LE)])
def _(a, b, lo, hi, s, t):
    L, H_ = Q(a - hi, b), Q(a - lo, b)
    return E(f"Solve ${lo} {s} {a} - {lin(b, 0)} {t} {hi}$. Write the answer as one double inequality with the smaller number on the left.",
             mid(L, t, s, H_), [(mid(L, s, t, H_), "boundary", "When the two ends change places, each sign goes with its own end."), (mid(L, LE, LE, H_), "boundary"), (mid(L, "<", "<", H_), "boundary")],
             f"Subtract ${a}$: ${lo-a} {s} {lin(-b, 0)} {t} {hi-a}$. Divide by ${-b}$ and turn both signs: ${rat(H_)} {FLIP[s]} x {FLIP[t]} {rat(L)}$. This is {mid(L, t, s, H_)}.",
             "Subtract the constant from all three parts first. Then test both end numbers.",
             test(f"{a}-{b}*x {PY[t]} {hi}", "x", *([[L, L + 1], [L - 1]] if t == LE else [[L + 1], [L, L - 1]])) + test(f"{lo} {PY[s]} {a}-{b}*x", "x", *([[H_, H_ - 1], [H_ + 1]] if s == LE else [[H_ - 1], [H_, H_ + 1]])))


@D.kind("reverse", 2, [(10, 3, 2, 5), (4, 2, -1, 3), (-1, 5, 0, 2)])
def _(a, b, p, q):
    lo, hi = a - b * q, a - b * p
    return E(f"$y = {a} - {b}x$ and ${p} \\le x \\le {q}$. Write all possible values of $y$ as one double inequality.",
             mid(lo, LE, LE, hi, "y"), [(mid(hi, LE, LE, lo, "y"), "not-flipped", f"No number is at least ${hi}$ and at most ${lo}$ at once. The largest $x$ gives the smallest $y$."), (mid(a + b * p, LE, LE, a + b * q, "y"), "sign", f"${b}x$ is subtracted here, not added."), (mid(-b * q, LE, LE, -b * p, "y"), "fixed-part", f"The constant ${a}$ was left out.")],
             f"$x = {p}$ gives $y = {hi}$ and $x = {q}$ gives $y = {lo}$. As $x$ grows, $y$ falls, so {mid(lo, LE, LE, hi, 'y')}.",
             "Find $y$ at both ends. Which one is smaller?", [f"Eq({a}-{b}*({q}), {lo})", f"Eq({a}-{b}*({p}), {hi})", f"{lo} < {hi}"])


@D.kind("recall", 2, [(7, 12), (5, 9), (6, 13)])
def _(a, b):
    c = 2 * a - 1
    X_ = b - 0.5
    px = (X_ ** 2 + b * b - a * a) / (2 * X_)
    P_ = {"A": (0, 0), "B": (X_, 0), "C": (px, (b * b - px * px) ** 0.5)}
    return E(f"The triangle has sides of length ${a}$, ${b}$ and $x$. It is not drawn to scale. How many integer values of $x$ are possible?",
             n(c), [(n(c + 2), "boundary", f"With $x = {b-a}$ or $x = {a+b}$ the three sides lie on one line, so there is no triangle."), (n(a + b - 1), "one-side", f"$x$ also has a lower limit. With $x = 1$ the sides ${a}$ and ${b}$ cannot meet."), (n(c + 1), "off-by-one")],
             f"Any side is shorter than the sum of the other two: $x < {a} + {b}$ and $x + {a} > {b}$. So ${b-a} < x < {a+b}$, and this gives ${a+b-1} - {b-a} = {c}$ integers.",
             "Each side of a triangle is shorter than the other two together. Use this twice.",
             [f"Eq(({a+b}-1)-({b}-{a}+1)+1, {c})"], fig=geo_fig(P_, [seg("A", "B", "x"), seg("B", "C", str(a)), seg("C", "A", str(b))], height=150))


@D.kind("multi-step", 3, [((1, 0), (3, -4), (2, 5), "<", "<", 2, 9), ((1, 1), (4, -8), (3, 2), "<", LE, 3, 10), ((2, -7), (5, 2), (4, 6), LE, "<", -3, 4)])
def _(p, q, r, s, t, lo, hi):
    return E(f"Solve ${lin(*p)} {s} {lin(*q)} {t} {lin(*r)}$. Write the answer as one double inequality.",
             mid(lo, s, t, hi), [(iq(t, hi), "one-side", "This uses only the second half. The first half must be true too."), (mid(lo, SOFT[s], SOFT[t], hi), "boundary"), (mid(-hi, t, s, -lo), "sign")],
             f"Solve the two halves separately. ${lin(*p)} {s} {lin(*q)}$ gives $x {FLIP[s]} {lo}$. ${lin(*q)} {t} {lin(*r)}$ gives $x {t} {hi}$. Together: {mid(lo, s, t, hi)}.",
             "There is an $x$ in all three parts, so split it into two inequalities.",
             test(f"{p[0]}*x+({p[1]}) {PY[s]} {q[0]}*x+({q[1]})", "x", *ends(FLIP[s], lo)) + test(f"{q[0]}*x+({q[1]}) {PY[t]} {r[0]}*x+({r[1]})", "x", *ends(t, hi)))


@D.kind("modelling", 3, [("A pump moves at least $12$ and at most $15$ litres of water each minute. It fills a tank of $360$ litres. Write the possible filling times $t$, in minutes", 12, 15, 360),
                         ("Leo types at least $40$ and at most $60$ words each minute. His text has $1800$ words. Write the possible typing times $t$, in minutes", 40, 60, 1800),
                         ("Ada cycles at a speed of at least $10$ and at most $15$ kilometres an hour. Her trip is $30$ kilometres long. Write the possible travel times $t$, in hours", 10, 15, 30)])
def _(st, a, b, k):
    lo, hi = Q(k, b), Q(k, a)
    return E(f"{st}, as one double inequality.", mid(lo, LE, LE, hi, "t"),
             [(mid(hi, LE, LE, lo, "t"), "not-flipped", "The highest rate gives the shortest time, so the ends change places."), (iq(LE, hi, "t"), "one-side", "There is also a shortest possible time."), (mid(a * k, LE, LE, b * k, "t"), "arith", "Time is the whole amount divided by the rate, not multiplied by it.")],
             f"At the highest rate the time is $\\frac{{{k}}}{{{b}}} = {rat(lo)}$, at the lowest rate it is $\\frac{{{k}}}{{{a}}} = {rat(hi)}$. So {mid(lo, LE, LE, hi, 't')}.",
             "Which rate gives the shortest time?", [f"Eq({a}*{S(hi)}, {k})", f"Eq({b}*{S(lo)}, {k})", f"{S(lo)} < {S(hi)}"])


@D.kind("multi-step", 3, [(3, 7, 2, 5), (-1, 4, 1, 3), (5, 9, -2, 1)])
def _(a, b, p, q):
    lo, hi = a - q, b - p
    A_ = lambda u, v: mid(u, LE, LE, v, "a - b")
    return E(f"${a} \\le a \\le {b}$ and ${p} \\le b \\le {q}$. Write all possible values of $a - b$ as one double inequality.",
             A_(lo, hi), [(A_(a - p, b - q), "swapped", "The difference is least when $a$ is least and $b$ is greatest."), (A_(a + p, b + q), "sign", "That is the range of $a + b$."), (A_(-hi, -lo), "sign", "That is the range of $b - a$.")],
             f"The least value is ${a} - {par(q)} = {lo}$ and the greatest is ${b} - {par(p)} = {hi}$.",
             "How must you choose $a$ and $b$ to make the difference as small as possible?",
             [f"Eq(Min({', '.join(f'({u})-({v})' for u in (a, b) for v in (p, q))}), {lo})", f"Eq(Max({', '.join(f'({u})-({v})' for u in (a, b) for v in (p, q))}), {hi})"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, "Two variables and regions", "Solid line: the points on it belong. Dashed line: they do not. With $y$ alone, greater means above and less means below.",
          "Read and write linear inequalities in two variables.",
          "Find the boundary line, look at how it is drawn, then test one point.")


@E_.kind("figure", 2, [(Q(-1, 2), 2, ">"), (2, -3, LE), (-3, 1, "<")])
def _(m, b, s):
    m = Q(m)
    return E("Write the inequality for the shaded region, with $y$ alone on the left side.",
             yq(s, m, b), [(yq(FLIP[s], m, b), "flipped", "Look at which side of the line is shaded."), (yq(SOFT[s], m, b), "boundary", "Look at how the line is drawn, solid or dashed."), (yq(s, -m, b), "slope", "Does the line rise or fall from left to right?")],
             f"The boundary crosses the $y$-axis at ${b}$ and has slope ${rat(m)}$. It is {'solid' if s in (LE, GE) else 'dashed'} and the region {'below' if s in ('<', LE) else 'above'} it is shaded, so {yq(s, m, b)}.",
             "Find the equation of the line first.", [f"{b}{'+' if s in ('>', GE) else '-'}1 {PY[s]} ({S(m)}*x+({b})).subs(x, 0)", f"Eq(({S(m)}*x+({b})).subs(x, 2), {S(2*m+b)})"], fig=shaded((m, b, s)))


@E_.kind("find-the-mistake", 2, [("Paul", 3, -2, "<", 8, "below"), ("Mei", 1, -4, GE, 12, "above"), ("Sofia", -4, -2, ">", 10, "above")])
def _(who, a, b, s, c, where):
    m, k, t = Q(-a, b), Q(c, b), FLIP[s]
    l = f"{lin(a, 0)} - {lin(-b, 0, 'y')}"
    return E(f"{who} says that the solutions of ${l} {s} {c}$ lie {where} the line, because the sign is ${s}$. This is wrong. Solve the inequality for $y$ and write it in the form of $y$, a sign, and $mx + b$.",
             yq(t, m, k), [(yq(s, m, k), "not-flipped"), (yq(t, m, -k), "sign", f"Dividing ${c}$ by ${b}$ gives a negative number."), (yq(t, -m, k), "slope", f"Divide the term with $x$ by ${b}$ too, and check its sign.")],
             f"${lin(b, 0, 'y')} {s} {lin(-a, c)}$. Divide by ${b}$ and turn the sign: {yq(t, m, k)}. The solutions lie {'above' if t in ('>', GE) else 'below'} the line.",
             "The sign tells you above or below only when $y$ stands alone.",
             [f"({a}*x+({b})*y).subs([(x, 0), (y, {S(k + (1 if t in ('>', GE) else -1))})]) {PY[s]} {c}", f"Eq(expand({a}*x+({b})*({S(m)}*x+({S(k)}))), {c})"])


@E_.kind("figure", 2, [(Q(1, 2), 2, -1, 5), (-2, -1, 1, 2), (1, 1, 2, -1)])
def _(m, b, p, q):
    m = Q(m)
    x = (q - b) / (m - p)
    s = ">" if m > p else "<"
    v = m * x + b
    assert x.q == v.q == 1
    return E("The graphs of the linear functions $f$ and $g$ are shown. For which $x$ is $f(x) > g(x)$? Write the answer as an inequality for $x$.",
             iq(s, x), [(iq(FLIP[s], x), "flipped", "There the line of $f$ is below the line of $g$."), (iq(SOFT[s], x), "boundary", "At the crossing point the two values are equal, so $f(x)$ is not greater."), (iq(s, v), "swapped", "That is the height of the crossing point. The answer needs its $x$-coordinate.")],
             f"The lines cross at ${pt(x, v)}$. To the {'right' if s == '>' else 'left'} of this point the line of $f$ is higher, so $x {s} {rat(x)}$.",
             "Find the part of the graph where the line of $f$ is higher.", test(f"{S(m)}*x+({b}) > {p}*x+({q})", "x", *ends(s, x)), fig=plane(lines=[(m, b, "f"), (p, q, "g")]))


@E_.kind("reverse", 2, [(2, -5, ">", 1, 3, 0, "greatest", [(1, "boundary", "At this value both sides are equal, and the sign is strict."), (2, "not-flipped"), (-2, "sign")]),
                        (3, -4, "<", 20, 2, -3, "least", [(-4, "round", "Test this value. The left side becomes $22$."), (4, "sign"), (-6, "sign")]),
                        (-1, -2, GE, 5, 3, -4, "greatest", [(-5, "boundary", "The end value itself also works, because the sign is $\\ge$."), (4, "sign"), (-1, "sign")])])
def _(a, b, s, c, x, k, w, wrong):
    l = f"{lin(a, 0)} - {lin(-b, 0, 'y')}"
    v = Q(c - a * x, b)
    return E(f"The point $({x},\\ k)$ is a solution of ${l} {s} {c}$, and $k$ is an integer. What is the {w} possible value of $k$?",
             n(k), [(n(i[0]), *i[1:]) for i in wrong],
             f"${a*x} - {-b}k {s} {c}$, so ${b}k {s} {c-a*x}$ and $k {FLIP[s]} {rat(v)}$. The {w} integer is ${k}$.",
             f"Put $x = {x}$ and $y = k$ into the inequality.", test(f"{a}*{x}+({b})*k {PY[s]} {c}", "k", [k], [k + 1 if w == "greatest" else k - 1]))


@E_.kind("figure", 3, [(8, 6, 3, "apples", "cherries"), (10, 4, 2, "carrots", "mushrooms"), (6, 9, 6, "nuts", "raisins")])
def _(p, q, c, u, w):
    X_, Y_ = (0, p + 2), (0, q + 2)
    v = Q(p * c, q)
    return E(f"The shaded region shows how many kilograms of {u} ($x$) and {w} ($y$) Ines can buy with her money. The {u} cost ${c}$ dollars per kilogram. How many dollars does one kilogram of {w} cost?",
             n(v), [(n(Q(q * c, p)), "swapped", "The ratio is upside down. For the same money she gets a larger mass of the cheaper food."), (n(p * c), "stopped-early", "That is all the money Ines has."), (n(c), "arith", "The prices would be equal only if the line met both axes at the same number.")],
             f"With all her money Ines can buy ${p}$ kilograms of {u}, so she has ${p} \\cdot {c} = {p*c}$ dollars. The same money buys ${q}$ kilograms of {w}: $\\frac{{{p*c}}}{{{q}}} = {rat(v)}$ dollars per kilogram.",
             "How much money does Ines have? Look at the point where the line meets the $x$-axis.", [f"Eq({c}*{p}, {v}*{q})"],
             fig=plane(x=X_, y=Y_, data=True, xStep=1, yStep=1, xLabel=f"{u} (kg)", yLabel=f"{w} (kg)", regions=[[(0, 0), (p, 0), (0, q)]], paths=[[(0, q), (p, 0)]]))


@E_.kind("multi-step", 3, [(3, 2, 12), (2, 5, 20), (4, 3, 20)])
def _(a, b, c):
    cnt = lambda lo, ok: sum(1 for x in range(lo, c + 1) for y in range(lo, c + 1) if ok(a * x + b * y))
    v = cnt(1, lambda t: t <= c)
    rows = [sum(1 for y in range(1, c) if a * x + b * y <= c) for x in range(1, c) if a * x + b <= c]
    return E(f"How many pairs $(x,\\ y)$ of positive integers satisfy ${a}x + {b}y \\le {c}$?",
             n(v), [(n(cnt(1, lambda t: t < c)), "boundary", f"Pairs with ${a}x + {b}y = {c}$ also count."), (n(cnt(0, lambda t: t <= c)), "boundary", "Zero is not a positive integer."), (n(len(rows) * rows[0]), "arith", "Not every $x$ goes with every $y$. Count the values of $y$ for each $x$.")],
             f"Take $x = 1,\\ 2,\\ 3,\\ \\dots$ and count the possible $y$ each time: ${' + '.join(map(str, rows))} = {v}$.",
             "Fix $x = 1$ and find the possible values of $y$. Then go on with $x = 2$.", [f"Eq({'+'.join(f'floor(Rational({c}-{a}*{i}, {b}))' for i in range(1, len(rows)+1))}, {v})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 3, "Several conditions at once", "A solution of a system must make every inequality in it true.",
          "Work with systems of two linear inequalities, on a graph and in a story.",
          "Use each condition separately, then keep only what satisfies both.")


@F_.kind("figure", 2, [((2, -3, GE), (-1, 6, "<"), [(0, 0), (1, -1), (3, 3), (0, 8), (4, 1)]),
                       ((1, 2, LE), (-2, 1, ">"), [(1, 3), (2, 0), (0, 1), (-3, -2), (4, 5)]),
                       ((-1, 4, "<"), (3, -5, GE), [(1, -2), (1, 3), (1, 0), (0, 1), (2, 5)])])
def _(p, q, pts):
    on = lambda h, P_, s=None: OP[s or h[2]](P_[1], h[0] * P_[0] + h[1])
    # with the strict sign first, "first" is the condition without it
    st, so = (p, q) if p[2] in "<>" else (q, p)
    v = sum(on(p, P_) and on(q, P_) for P_ in pts)
    acc = sum(on(so, P_) and on(st, P_, SOFT[st[2]]) for P_ in pts)
    rej = sum(on(st, P_) and on(so, P_, SOFT[so[2]]) for P_ in pts)
    one = sum(on(p, P_) for P_ in pts)
    two = sum(on(q, P_) for P_ in pts)
    good = ", ".join(L for L, P_ in zip("ABCDE", pts) if on(p, P_) and on(q, P_))
    return E(f"The table gives five points.{table(['', *'ABCDE'], [['$x$', *[n(P_[0]) for P_ in pts]], ['$y$', *[n(P_[1]) for P_ in pts]]])}How many of them are solutions of the system {yq(p[2], *p[:2])}, {yq(q[2], *q[:2])}?",
             n(v), [(n(acc), "boundary", "A point exactly on the line does not count when the sign is strict."), (n(rej), "boundary", f"A point exactly on the line counts when the sign is ${so[2]}$."), (n(one), "one-side", "This tests only the first inequality."), (n(two), "one-side", "This tests only the second inequality.")],
             f"Put each point into both inequalities. Both are true only for {good}, so the number is ${v}$.",
             "Test every point in both inequalities. Take care with points on a line.",
             [f"Eq({'+'.join(f'Piecewise((1, ({y} {PY[p[2]]} {p[0]}*({x})+({p[1]})) & ({y} {PY[q[2]]} {q[0]}*({x})+({q[1]}))), (0, True))' for x, y in pts)}, {v})"])


@F_.kind("figure", 2, [((1, 2, LE), (Q(-1, 2), -1, ">")), ((-1, 3, "<"), (2, -1, GE)), ((Q(1, 2), 1, GE), (-2, 4, LE))])
def _(g, h):
    m, b, s = Q(h[0]), h[1], h[2]
    return E(f"The shaded region shows the solutions of a system of two inequalities. One of them is {yq(g[2], *g[:2])}. Write the other one, with $y$ alone on the left side.",
             yq(s, m, b), [(yq(FLIP[s], m, b), "flipped", "Look at which side of this line is shaded."), (yq(SOFT[s], m, b), "boundary", "Look at how this line is drawn, solid or dashed."), (yq(s, -m, b), "slope", "Does this line rise or fall from left to right?")],
             f"The other line crosses the $y$-axis at ${b}$ with slope ${rat(m)}$. It is {'solid' if s in (LE, GE) else 'dashed'} and the shading is {'below' if s in ('<', LE) else 'above'} it, so {yq(s, m, b)}.",
             f"First find the line $y = {lin(*g[:2])}$ in the graph. Then work with the second line.",
             [f"{b}{'+' if s in ('>', GE) else '-'}1 {PY[s]} ({S(m)}*x+({b})).subs(x, 0)", f"Eq(({S(m)}*x+({b})).subs(x, -2), {S(-2*m+b)})"], fig=shaded(g, h))


@F_.kind("modelling", 3, [("Rita buys notebooks for $4$ dollars and pens for $2$ dollars each. She needs at least $20$ items and can spend at most $50$ dollars. What is the greatest number of notebooks she can buy?", 4, 2, 20, 50, "notebooks", "pens"),
                          ("A cook prepares fish meals for $9$ dollars and rice meals for $5$ dollars each. He needs at least $30$ meals and can spend at most $180$ dollars. What is the greatest number of fish meals he can prepare?", 9, 5, 30, 180, "fish meals", "rice meals"),
                          ("A teacher buys adult tickets for $12$ dollars and child tickets for $6$ dollars each. She needs at least $16$ tickets and can spend at most $120$ dollars. What is the greatest number of adult tickets she can buy?", 12, 6, 16, 120, "adult tickets", "child tickets")])
def _(st, p, q, N_, B_, u, w):
    v = Q(B_ - q * N_, p - q)
    i = math.floor(v)
    return E(st, n(i), [(n(B_ // p), "one-side", f"Then there is not enough money left to reach ${N_}$ in total."), (n(N_ - i), "swapped", f"That is the number of {w}."), (n(B_ // (p + q)), "arith", f"This buys equal numbers of both. The number of {w} should be as large as the count needs.")],
             f"With $x$ {u}, at least ${N_} - x$ {w} are needed. ${p}x + {q}({N_} - x) \\le {B_}$ gives ${p-q}x \\le {B_-q*N_}$, so $x \\le {rat(v)}$ and the greatest whole number is ${i}$.",
             f"To afford as many {u} as possible, the total should not be more than ${N_}$.", [f"{p}*{i}+{q}*({N_}-{i}) <= {B_}", f"Not({p}*{i+1}+{q}*({N_}-{i+1}) <= {B_})"])


@F_.kind("recall", 3, [((2, -1), (1, 2, ">"), (-1, 14, "<"), (3, "<", "<", 5)), ((3, 1), (1, -5, GE), (-2, 16, LE), (-3, LE, LE, 3)), ((-1, 4), (2, -8, ">"), (1, 8, LE), (-2, LE, "<", 4))])
def _(l, g, h, a):
    lo, s, t, hi = a
    f = lambda e: f"{lin(*l, 'k')} {e[2]} {lin(e[0], e[1], 'k')}"
    first_low = l[0] > g[0]
    r = (f"$k {FLIP[s]} {lo}$", f"$k {t} {hi}$")
    r = r if first_low else r[::-1]
    return E(f"The point $(k,\\ {lin(*l, 'k')})$ is a solution of the system {yq(g[2], *g[:2])}, {yq(h[2], *h[:2])}. Write all possible values of $k$ as one double inequality.",
             mid(lo, s, t, hi, "k"), [(iq(t, hi, "k"), "one-side"), (iq(FLIP[s], lo, "k"), "one-side"), (mid(lo, SOFT[s], SOFT[t], hi, "k"), "boundary")],
             f"Put $x = k$ and $y = {lin(*l, 'k')}$ into both. ${f(g)}$ gives {r[0]}. ${f(h)}$ gives {r[1]}. Together: {mid(lo, s, t, hi, 'k')}.",
             "The two coordinates must satisfy each inequality.",
             test(f"{l[0]}*k+({l[1]}) {PY[g[2]]} {g[0]}*k+({g[1]})", "k", *(ends(FLIP[s], lo) if first_low else ends(t, hi))) + test(f"{l[0]}*k+({l[1]}) {PY[h[2]]} {h[0]}*k+({h[1]})", "k", *(ends(t, hi) if first_low else ends(FLIP[s], lo))))


@F_.kind("explain", 3, [(3, ">", "<", -4, True), (-2, "<", ">", 5, True), (Q(1, 2), GE, LE, -1, False)])
def _(m, s, t, b, some):
    # y (s) mx + k, y (t) mx + b
    a = (FLIP[s]) if some else ">"
    low = "k" if s in (">", GE) else rat(b)
    m = Q(m)
    L = lambda c: f"{lin(m, 0)} {c}"
    q = "at least one solution" if some else "no solution"
    return E(f"For which values of the constant $k$ does the system $y {s} {L('+ k')}$, $y {t} {L(sg(b))}$ have {q}? Write the answer as an inequality for $k$.",
             iq(a, b, "k"), [(iq(FLIP[a], b, "k"), "flipped", "Compare the two parallel lines. Which one must be higher?"), (iq(SOFT[a], b, "k"), "boundary", f"Test $k = {b}$, when the two lines are the same."), (iq(a, -b, "k"), "sign", f"Look at the constant ${b}$ again.")],
             f"The lines are parallel. The solutions lie {'above' if s in ('>', GE) else 'below'} $y = {L('+ k')}$ and {'above' if t in ('>', GE) else 'below'} $y = {L(sg(b))}$. " + (f"Points between them exist only if the lower line really is lower, so $k {a} {b}$." if some else f"There are none if the first line is higher than the second, so $k {a} {b}$. For $k = {b}$ the points on the line itself are solutions."),
             "Both lines have the same slope. Imagine one of them moving up or down.",
             ([f"Rational({b}*2+({b}{'-1' if s == '>' else '+1'}), 3) {PY[s]} {b}{'-1' if s == '>' else '+1'}", f"Rational({b}*2+({b}{'-1' if s == '>' else '+1'}), 3) {PY[t]} {b}"] if some else [f"Not(({b}+1) <= {b})", f"{b} >= {b}"]))


@F_.kind("multi-step", 3, [(2, -1, 1, 5), (Q(1, 2), 3, 0, 4), (3, -4, -1, 5)])
def _(m, b, lo, X_):
    m = Q(m)
    x0 = (lo - b) / m
    w, h = X_ - x0, m * X_ + b - lo
    v = w * h / 2
    yl = f"$y \\ge {lo}$"
    return E(f"In the $xy$-plane, the solutions of the system {yq(LE, m, b)}, {yl}, $x \\le {X_}$ form a triangle. What is the area of this triangle?",
             n(v), [(n(w * h), "arith", "The area of a triangle is half of base times height."), (n(X_ * h / 2), "sign", f"The base starts at $x = {rat(x0)}$, not at $x = 0$."), (n((m * X_ + b) * w / 2), "fixed-part", f"The base lies on $y = {lo}$, not on the $x$-axis."), (n(w + h), "arith", "That adds the two shorter sides.")],
             f"The corners are ${pt(x0, lo)}$, ${pt(X_, lo)}$ and ${pt(X_, m*X_+b)}$. The base is ${rat(w)}$ and the height is ${rat(h)}$, so the area is $\\frac{{{rat(w)} \\cdot {rat(h)}}}{{2}} = {rat(v)}$.",
             "Find the three corners. Each one is where two boundary lines meet.", [f"Eq(integrate({S(m)}*x+({b})-({lo}), (x, {S(x0)}, {X_})), {S(v)})"])


# ---------------------------------------------------------------- G
G = Part("G", 3, "Unknown constants", "The end number of the solutions is where both sides are equal. The direction of the sign tells you about the coefficient.",
         "Find the constants of an inequality from facts about its solutions.",
         "Write the solutions in terms of the constant, then compare with what is given.")


@G.kind("reverse", 2, [(3, "<", 15, -4), (-5, GE, 7, -6), (10, ">", -10, 5)])
def _(b, s, c, v):
    a = Q(c - b, v)
    assert a < 0
    t = FLIP[s]
    return E(f"The solution of $ax {sg(b)} {s} {c}$ is $x {t} {v}$, where $a$ is a constant. What is the value of $a$?",
             n(a), [(n(-a), "not-flipped", "With a positive $a$ the sign would not turn."), (n(Q(c + b, v)), "sign", f"Subtract ${b}$ from ${c}$ with care for the sign."), (n(c - b), "stopped-early", f"That is the value of $ax$ at $x = {v}$.")],
             f"At $x = {v}$ both sides are equal: ${v}a {sg(b)} = {c}$, so $a = {rat(a)}$. It is negative, and this agrees with the sign turning.",
             f"What is true of the two sides at $x = {v}$?", test(f"{S(a)}*x+({b}) {PY[s]} {c}", "x", *ends(t, v)))


@G.kind("explain", 3, [(4, 2, ">"), (3, -2, LE), (-2, 5, "<")])
def _(p, q, s):
    t = FLIP[s]
    v = p * q
    return E(f"The inequality ${p}({lin(1, q)}) {s} {lin(p, 0)} + k$ is true for every value of $x$. Write all possible values of the constant $k$ as an inequality.",
             iq(t, v, "k"), [(iq(s, v, "k"), "flipped", f"Test it with $x = 0$. Then ${v} {s} k$ must be true."), (iq(SOFT[t], v, "k"), "boundary", f"Test $k = {v}$. Then both sides are equal."), (iq(t, q, "k"), "distribute")],
             f"${lin(p, v)} {s} {lin(p, 0)} + k$. The terms with $x$ cancel and leave ${v} {s} k$, so $k {t} {v}$.",
             "Expand the brackets. What happens to the terms with $x$?", [f"Eq(expand({p}*(x+({q}))-({p})*x), {v})"] + test(f"{v} {PY[s]} k", "k", *ends(t, v)))


@G.kind("multi-step", 3, [(">", 1, 3), (LE, -1, 4), ("<", -2, 6)])
def _(s, kind, r):
    # a < 0. kind 1: ax + b > 3b; -1: ax - b <= 4b; -2: b - ax < 6b
    left = {1: "ax + b", -1: "ax - b", -2: "b - ax"}[kind]
    c = r - 1 if kind == 1 else r + 1 if kind == -1 else -(r - 1)
    t = FLIP[s] if kind != -2 else s
    fr = lambda k: ("-" if k < 0 else "") + f"\\frac{{{abs(k)}b}}{{a}}"
    good, bad = ends(t, Q(c * 2, -1))
    step = f"$ax {s} {c}b$" if kind != -2 else f"$-ax {s} {-c}b$"
    why = "Since $a$ is negative, dividing by $a$ turns the sign" if kind != -2 else "Since $a$ is negative, $-a$ is positive, and dividing by $-a$ keeps the sign"
    return E(f"In the inequality ${left} {s} {r}b$, $a$ and $b$ are constants and $a$ is negative. Solve it for $x$ in terms of $a$ and $b$.",
             iq(t, fr(c)), [(iq(FLIP[t], fr(c)), "not-flipped" if kind != -2 else "flipped", "Decide whether you divide by a positive or a negative number. Here $a$ is negative."), (iq(t, fr(-c)), "sign"), (iq(t, fr(r if kind != -2 else -r)), "fixed-part", "The term with $b$ on the left has to move to the other side.")],
             f"{step}. {why}: ${'x ' + t + ' ' + fr(c)}$.",
             "Leave the term with $x$ alone on one side. Then ask whether you divide by a positive or a negative number.",
             test({1: "-x+2", -1: "-x-2", -2: "2+x"}[kind] + f" {PY[s]} {2*r}", "x", good, bad))


@G.kind("recall", 3, [("always", "If $x > y$, then $5 - 2x < 5 - 2y$.", "Multiplying by $-2$ turns the sign, and adding $5$ keeps it. So this is true for all $x > y$.", "Start with $x > y$, multiply by $-2$, then add $5$."),
                      ("sometimes", "If $x > y$ and $k$ is a constant that is not zero, then $kx > ky$.", "It is true for a positive $k$ and false for a negative $k$. So the claim is true only for some values of $k$.", "Try $k = 2$ and then $k = -2$."),
                      ("never", "If $x > y$, then $x - 3 < y - 3$.", "Subtracting $3$ from both sides keeps the sign, so $x - 3 > y - 3$ for all $x > y$.", "Try $x = 5$ and $y = 4$. Then ask whether other numbers could change the result.")])
def _(ans, claim, why, hint):
    w = {"always": "Look for one pair of numbers for which the claim is false.", "sometimes": "Can you find both a case where it is true and a case where it is false?", "never": "Look for one pair of numbers for which the claim is true."}
    if ans == "sometimes":
        w["always"], w["never"] = "Find a value of $k$ for which the claim is false.", "Find a value of $k$ for which the claim is true."
    return E(f"Is this claim always, sometimes or never true? {claim} Write one word.", ans,
             [(k, "flipped", v) for k, v in w.items() if k != ans] + [("only for positive $x$", "swapped", "The result does not depend on whether $x$ is positive.")], why, hint, None)


@G.kind("reverse", 3, [(50, 7), (75, 8), (90, 8)])
def _(B_, k):
    ps = [p for p in range(1, B_) if B_ // p == k]
    assert len(ps) == 1
    p = ps[0]
    return E(f"The price of one ticket is a whole number of dollars. With ${B_}$ dollars, Aron can buy ${k}$ tickets but not ${k+1}$. What is the price of one ticket, in dollars?",
             n(p), [(n(p + 1), "round", f"${k}$ tickets would cost ${k*(p+1)}$ dollars, which is too much."), (n(p - 1), "round", f"${k+1}$ tickets would cost ${(k+1)*(p-1)}$ dollars, and Aron could pay for them."), (n(Q(B_, k)), "stopped-early", "That is the highest possible price, but it is not a whole number.")],
             f"${k}p \\le {B_}$ and ${k+1}p > {B_}$, so ${rat(Q(B_, k+1))} < p \\le {rat(Q(B_, k))}$. The only whole number here is ${p}$.",
             f"Write one inequality for ${k}$ tickets and another for ${k+1}$ tickets.", [f"{k}*{p} <= {B_}", f"{k+1}*{p} > {B_}", f"Not({k}*{p+1} <= {B_})", f"Not({k+1}*{p-1} > {B_})"])


@G.kind("reverse", 3, [(2, "<", 20, 6), (3, "<", 17, 4), (5, LE, 30, 3)])
def _(m, s, c, i):
    # mx + k (s) c with greatest integer solution i
    lo, hi = c - m * (i + 1), c - m * i
    a, b = (LE, "<") if s == "<" else ("<", LE)
    return E(f"The greatest integer solution of ${m}x + k {s} {c}$ is ${i}$. Write all possible values of the constant $k$ as one double inequality.",
             mid(lo, a, b, hi, "k"), [(mid(lo, b, a, hi, "k"), "boundary", f"Test both ends. For $k = {lo}$ and $k = {hi}$, what is the greatest integer solution?"), (mid(lo, LE, LE, hi, "k"), "boundary", "Only one of the two ends belongs. Test both."), (mid(lo + m, a, b, hi + m, "k"), "off-by-one", f"For these $k$ the greatest integer solution is ${i-1}$.")],
             f"$x = {i}$ must work: ${m*i} + k {s} {c}$, so $k {b} {hi}$. And $x = {i+1}$ must not work: ${m*(i+1)} + k {FLIP[SOFT[s]]} {c}$, so $k {FLIP[a]} {lo}$. Together: {mid(lo, a, b, hi, 'k')}.",
             f"The number ${i}$ must be a solution and ${i+1}$ must not be one.",
             test(f"{m}*{i}+k {PY[s]} {c}", "k", *ends(b, hi)) + test(f"{m}*{i+1}+k {PY[FLIP[SOFT[s]]]} {c}", "k", *ends(FLIP[a], lo)))


# ---------------------------------------------------------------- H
H = Part("H", 3, "Models that need several steps", "Name the unknown, write each limit in terms of it, then answer the question in the story.",
         "Set up inequalities for situations with percentages, times and several limits.",
         "Write the quantity that has a limit in terms of one variable.")


@H.kind("compare", 2, [("shop A pays $300$ dollars a week and $8\\%$ of the sales. Shop B pays $460$ dollars a week", 300, 8, 460), ("shop A pays $250$ dollars a week and $5\\%$ of the sales. Shop B pays $400$ dollars a week", 250, 5, 400), ("shop A pays $420$ dollars a week and $6\\%$ of the sales. Shop B pays $570$ dollars a week", 420, 6, 570)])
def _(st, a, p, b):
    v = Q((b - a) * 100, p)
    return E(f"Ema has two job offers: {st}. For which weekly sales $s$, in dollars, does shop A pay more? Write the answer as an inequality for $s$.",
             iq(">", v, "s"), [(iq("<", v, "s"), "flipped", f"Test $s = 0$. Then shop A pays ${a}$ dollars."), (iq(GE, v, "s"), "boundary", f"At $s = {v}$ both shops pay the same."), (iq(">", Q(b * 100, p), "s"), "fixed-part", f"Shop A also pays the fixed ${a}$ dollars.")],
             f"${a} + {dec(Q(p, 100))}s > {b}$, so ${dec(Q(p, 100))}s > {b-a}$ and $s > {rat(v)}$.",
             f"How many dollars of the pay at shop A must come from the ${p}\\%$?", test(f"{a}+{S(Q(p, 100))}*s > {b}", "s", *ends(">", v)))


@H.kind("modelling", 3, [(28, 20, 30), (30, 10, 40), (45, 20, 25)])
def _(L, p, q):
    v = Q(L * (q - p), 100 - q)
    return E(f"A drink of ${L}$ litres contains ${p}\\%$ fruit juice. Pure fruit juice is added so that the new drink contains at least ${q}\\%$ fruit juice. What is the least number of litres that must be added?",
             n(v), [(d(Q(L * (q - p), 100)), "fixed-part", "The added juice also makes the whole drink larger."), (d(Q(L * q, 100)), "stopped-early", f"That is ${q}\\%$ of the first ${L}$ litres. The drink already contains some juice."), (d(Q(L * p, 100)), "stopped-early", "That is the juice in the drink at the start.")],
             f"With $x$ litres added, ${dec(Q(L*p, 100))} + x \\ge {dec(Q(q, 100))}({L} + x)$. Then ${dec(1-Q(q, 100))}x \\ge {dec(Q(L*(q-p), 100))}$ and $x \\ge {rat(v)}$.",
             "Write the litres of juice and the litres of the whole drink after adding $x$ litres.", test(f"{S(Q(L*p, 100))}+x >= {S(Q(q, 100))}*({L}+x)", "x", *ends(GE, v)))


@H.kind("modelling", 3, [("Nora", 10, 6, 8, 60), ("Diego", 12, 5, 9, 80), ("Yuki", 14, 6, 7, 50)])
def _(who, w, r, L, T):
    v = Q(w * L - T, w - r)
    assert 0 < v < L
    return E(f"{who} walks a kilometre in ${w}$ minutes and runs a kilometre in ${r}$ minutes. The route is ${L}$ kilometres long and must take at most ${T}$ minutes. What is the least number of kilometres that {who} must run?",
             n(v), [(n(L - v), "swapped", "That is the distance that can be walked."), (n(w * L - T), "stopped-early", "That is the number of minutes to save, not a distance."), (n(Q(w * L - T, w)), "arith", f"A kilometre of running saves only ${w} - {r} = {w-r}$ minutes, because running also takes time.")],
             f"With $x$ kilometres of running, ${r}x + {w}({L} - x) \\le {T}$. Then ${w*L} - {w-r}x \\le {T}$, so ${w-r}x \\ge {w*L-T}$ and $x \\ge {rat(v)}$.",
             "How long does it take to walk the whole route? How much time does each kilometre of running save?", test(f"{r}*x+{w}*({L}-x) <= {T}", "x", *ends(GE, v)))


@H.kind("figure", 3, [(6, 10, 2, 3, 9, 75, 26), (8, 12, 3, 5, 10, 90, 45), (5, 8, 4, 6, 12, 70, 64)])
def _(a, b, p, q, N_, need, money):
    lo, hi = math.ceil(Q(need - a * N_, b - a)), math.floor(Q(money - p * N_, q - p))
    c = hi - lo + 1
    return E(f"The table shows two sizes of egg box.{table(['', 'Small', 'Large'], [['Eggs', n(a), n(b)], ['Price (dollars)', n(p), n(q)]])}A cook buys exactly ${N_}$ boxes. He needs at least ${need}$ eggs and can spend at most ${money}$ dollars. How many different numbers of large boxes are possible?",
             n(c), [(n(lo), "one-side", "That is the least number of large boxes. The question asks how many numbers are possible."), (n(hi), "one-side", "That is the greatest number of large boxes. The question asks how many numbers are possible."), (n(c - 1), "off-by-one"), (n(c + 1), "off-by-one")],
             f"With $x$ large boxes there are ${N_} - x$ small ones. Eggs: ${a*N_} + {b-a}x \\ge {need}$, so $x \\ge {lo}$ for whole $x$. Money: ${p*N_} + {lin(q-p, 0)} \\le {money}$, so $x \\le {hi}$ for whole $x$. From ${lo}$ to ${hi}$ there are ${c}$ numbers.",
             f"Call the number of large boxes $x$. Then there are ${N_} - x$ small boxes.", [f"Eq({'+'.join(f'Piecewise((1, ({a}*({N_}-{i})+{b}*{i} >= {need}) & ({p}*({N_}-{i})+{q}*{i} <= {money})), (0, True))' for i in range(N_+1))}, {c})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, "Challenge", "Look at the ends of the solutions first.",
         "Combine several conditions, constants and whole-number limits.",
         "Turn every condition into a statement about end numbers, and test each end.")


@X.kind("reverse", 3, [(2, 4, 5), (3, 9, 7), (4, -6, 3)])
def _(m, c, v):
    a = m * v - c
    return E(f"Every solution of ${m}x - a > {c}$ is also a solution of $x > {v}$. What is the least possible value of the constant $a$?",
             n(a), [(n(m * v + c), "sign", f"The end number of the first inequality is $\\frac{{a {sg(c)}}}{{{m}}}$. Set it equal to ${v}$ and solve again."), (n(a + 1), "boundary", f"With $a = {a}$ the two inequalities have the same solutions, and this is allowed."), (n(v), "stopped-early", "That is the end number of the second inequality.")],
             f"The first inequality gives $x > \\frac{{a {sg(c)}}}{{{m}}}$. All these numbers are greater than ${v}$ only if $\\frac{{a {sg(c)}}}{{{m}}} \\ge {v}$, so $a \\ge {a}$.",
             "Draw both sets of solutions on a number line. Which one must start further to the right?", [f"Eq(solve(Eq({m}*x-{a}, {c}), x)[0], {v})", f"solve(Eq({m}*x-{a-1}, {c}), x)[0] < {v}"])


@X.kind("reverse", 3, [(2, 1, 5, 3), (3, -2, 4, 5), (4, 3, 7, 2)])
def _(m, b, u, c):
    L = u - c
    lo, hi = m * (L - 1) + b, m * L + b
    return E(f"Exactly ${c}$ integers satisfy both $x < {u}$ and ${lin(m, b)} > k$. Write all possible values of the constant $k$ as one double inequality.",
             mid(lo, LE, "<", hi, "k"), [(mid(lo, "<", LE, hi, "k"), "boundary", f"Test $k = {lo}$ and $k = {hi}$. How many integers are there?"), (mid(lo, LE, LE, hi, "k"), "boundary", f"With $k = {hi}$, is ${L}$ still a solution?"), (mid(lo + m, LE, "<", hi + m, "k"), "off-by-one", f"For these $k$ there are not enough integers, only ${c-1}$.")],
             f"The integers must be those from ${L}$ to ${u-1}$. So ${L}$ works: ${m} \\cdot ({L}) {sg(b)} > k$, which is $k < {hi}$. And ${L-1}$ does not work: $k \\ge {lo}$. Together: {mid(lo, LE, '<', hi, 'k')}.",
             f"Count ${c}$ integers down from the greatest one below ${u}$. Which one is the least?",
             [f"Eq({u-1}-({L})+1, {c})"] + test(f"{m}*({L})+({b}) > k", "k", *ends("<", hi)) + test(f"{m}*({L-1})+({b}) <= k", "k", *ends(GE, lo)))


@X.kind("figure", 3, [("Chairs", "Stools", (2, 30), (1, 18), 10, 7), ("Lamps", "Vases", (3, 40), (1, 20), 15, 9), ("Shelves", "Frames", (4, 50), (2, 30), 20, 8)])
def _(u, w, p, q, T, N_):
    best = max((p[1] * x + q[1] * y, x, y) for x in range(N_ + 1) for y in range(N_ + 1 - x) if p[0] * x + q[0] * y <= T)
    v, x, y = best
    assert x + y == N_ and p[0] * x + q[0] * y == T
    return E(f"A workshop makes two products. The table shows the hours of work and the profit for one piece.{table(['', u, w], [['Hours', n(p[0]), n(q[0])], ['Profit (dollars)', n(p[1]), n(q[1])]])}In one week it can work at most ${T}$ hours and sell at most ${N_}$ pieces in total. What is the greatest possible profit in one week, in dollars?",
             n(v), [(n(p[1] * (T // p[0])), "one-side", f"This makes only {u.lower()}. It uses all the hours, but fewer than ${N_}$ pieces are made."), (n(q[1] * N_), "one-side", f"This makes only {w.lower()}. Some hours are left over."), (n(p[1] * (T // p[0]) + q[1] * N_), "arith", "The two products share the same hours, so both limits are broken here.")],
             f"With $x$ and $y$ pieces, ${p[0]}x + {lin(q[0], 0, 'y')} \\le {T}$ and $x + y \\le {N_}$. The profit ${p[1]}x + {q[1]}y$ is greatest at a corner of the region. Both limits are reached at $x = {x}$, $y = {y}$: ${p[1]} \\cdot {x} + {q[1]} \\cdot {y} = {v}$. The other corners give less.",
             f"Start with ${N_}$ of the second product. What changes when one of them is replaced by the first product?",
             [f"Eq({p[1]}*{x}+{q[1]}*{y}, {v})", f"{p[0]}*{x}+{q[0]}*{y} <= {T}", f"{x}+{y} <= {N_}", f"{v} >= {p[1]*(T//p[0])}", f"{v} >= {q[1]*N_}"])


@X.kind("multi-step", 3, [(4,), (-3,), (Q(1, 2),)])
def _(v):
    v = Q(v)
    r = 1 / v
    s = ">" if v > 0 else "<"
    b = "positive" if v > 0 else "negative"
    return E(f"The solution of $ax + b > 0$ is $x < {rat(v)}$, where $a$ and $b$ are constants. Solve $bx + a > 0$ and write the answer as an inequality for $x$.",
             iq(s, r), [(iq(FLIP[s], r), "flipped", f"Find the sign of $b$ before you divide by it."), (iq(s, -r), "sign", "Check the value of $-\\frac{a}{b}$."), (iq("<", v), "swapped", "That is the solution of the first inequality. In the second one $a$ and $b$ have changed places."), (iq(">", v), "swapped", "The end number changes too, because $a$ and $b$ have changed places.")],
             f"The sign turned, so $a$ is negative. At $x = {rat(v)}$ the left side is zero, so $b = {lin(-v, 0, 'a')}$, which is {b}. Then $bx > -a$, and dividing by $b$ gives $x {s} -\\frac{{a}}{{b}} = {rat(r)}$.",
             "Is $a$ positive or negative? Write $b$ in terms of $a$.", test("-x+(%s) > 0" % S(v), "x", *ends("<", v)) + test("(%s)*x-1 > 0" % S(v), "x", *ends(s, r)))


PARTS = [A, B, C, D, E_, F_, G, H, X]
