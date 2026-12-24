# -*- coding: utf-8 -*-
"""SAT Math · Probability and conditional probability.

Skill: read a probability from a two-way table, a diagram or a description, and
decide from the words which group goes below the fraction line.
What goes wrong: the grand total used under a condition, a condition read the
other way round, an overlap counted twice, a percentage of a group taken as a
percentage of everyone, two group percentages averaged without their sizes.
Can do it: builds a table from words, finds unknown cells from a probability,
turns a condition round, and works with an overlap that is not given.
"""
from math import cos, gcd, pi, sin

from bank_kit import WHY, E, Part, circle, geo_fig, plane, rat, seg, table
from sympy import Rational as Q

ENGLISH = True
UNIT, PREFIX = "probability-and-conditional-probability", "sat-pr"
TITLE = "Probability and Conditional Probability"
BLURB = "Two-way tables, overlapping groups, conditions that change the denominator, and tables with unknown entries."
MASTERY = {
    "skill": "Find a probability from a table, a diagram or a description by choosing the right group to divide by.",
    "mistakes": [
        "Dividing by the grand total when the question names a smaller group.",
        "Reading a condition the other way round.",
        "Adding two groups that overlap and counting the overlap twice.",
        "Taking a percentage of one group as a percentage of everyone.",
        "Averaging two probabilities when the groups have different sizes.",
    ],
    "canDo": "Build the table from a description with ratios or percentages, find a missing entry from a given probability, and reverse a condition.",
}
WHY.update({
    "grand-total": "This divides by the total of all the groups. The selection is made from a smaller group.",
    "wrong-group": "This divides by the total of a different group. Look again at the group the selection is made from.",
    "one-cell": "That uses only one of the numbers that are needed.",
    "overlap-twice": "The people in both groups were counted twice.",
    "complement": "That is the probability of the opposite event.",
    "stop-early": "This is a step on the way. Read the question again.",
    "average": "The groups have different sizes, so their probabilities cannot simply be averaged.",
    "additive": "Adding or subtracting the same number does not keep a probability equal.",
})


def f_(v):
    return f"${rat(v)}$"


def n_(v):
    v = Q(v)
    q = v.q
    for k in (2, 5):
        while q % k == 0:
            q //= k
    return rat(v) if v.q == 1 or q > 1 else f"{float(v):.10f}".rstrip("0")


def m(v):
    return f"${n_(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def ws(*pairs, f=f_):
    """Wrong values; one that is not a possible probability is still shown as the student would write it."""
    return [(f(p[0]), *p[1:]) for p in pairs]


def fq(a, b):
    """a/b as counted, before simplifying, then simplified when that changes it."""
    v = Q(a, b)
    s = f"\\frac{{{a}}}{{{b}}}"
    return s if v.q == b else f"{s} = {rat(v)}"


def eq(a, v):
    v = Q(v)
    return f"Eq({a}, Rational({v.p},{v.q}))"


def plus(xs):
    return " + ".join(str(x) for x in xs)


def sm(xs):
    return "(" + "+".join(str(x) for x in xs) + ")"


def tw(rows, cols, cells, totals=False):
    """A two-way table; cells may hold text such as '$x$'."""
    c = lambda v: v if isinstance(v, str) else f"${v}$"
    body = [[r, *(c(v) for v in line)] for r, line in zip(rows, cells)]
    head = ["", *cols]
    if totals:
        head.append("Total")
        for b, line in zip(body, cells):
            b.append(c(sum(line)))
        col = [sum(line[j] for line in cells) for j in range(len(cols))]
        body.append(["Total", *(c(v) for v in col), c(sum(col))])
    return table(head, body)


def spinner(labels, height=170):
    n = len(labels)
    ring = n * 6
    pts, obj = [{"id": "o", "x": 0, "y": 0}], []
    for i in range(ring):
        t = pi / 2 - 2 * pi * i / ring
        pts.append({"id": f"p{i}", "x": round(6 * cos(t), 3), "y": round(6 * sin(t), 3)})
        obj.append({"kind": "segment", "from": f"p{i}", "to": f"p{(i + 1) % ring}"})
    for i, lab in enumerate(labels):
        a, b = f"p{i * 6}", f"p{(i + 1) % n * 6}"
        obj.append({"kind": "segment", "from": "o", "to": a})
        obj.append({"kind": "angle", "at": "o", "from": a, "to": b, "label": str(lab), "radius": 0.01, "color": "var(--fg)"})
    return {"mode": "geo", "geo": {"points": pts, "hidePoints": [p["id"] for p in pts], "height": height, "objects": obj}}


def bars(labels, vals, step, unit, ink=("#3b82f6",) * 9):
    assert all(v % step == 0 for v in vals), "a bar must end on a grid line"
    return {"mode": "barChart", "barChart": {"categories": [{"label": a, "value": v, "color": c} for a, v, c in zip(labels, vals, ink)], "step": step, "unit": unit}}


def dots(count, xl, yl):
    return plane(x=(min(count) - 1, max(count) + 1), y=(0, max(count.values()) + 1), points=[(v, i) for v, c in count.items() for i in range(1, c + 1)], data=True, xStep=1, yStep=1, xLabel=xl, yLabel=yl)


def venn(a, c, b, A_="A", B_="B"):
    pts, objs = {"o0": (0, 0), "o1": (3.4, 0)}, [circle("o0", 2.9), circle("o1", 2.9)]
    for j, (x, y, t) in enumerate(((-1.7, 2.75, A_), (5.1, 2.75, B_), (-1.2, -.3, a), (1.7, -.3, c), (4.6, -.3, b))):
        pts[f"a{j}"], pts[f"b{j}"] = (x - .17, y), (x + .17, y)
        objs.append(seg(f"a{j}", f"b{j}", str(t), bare=True))
    for j in range(90):  # weight at the bottom: every number then sits above its stroke
        pts[f"w{j}"] = (1.7, -3)
    return geo_fig(pts, objs, height=170)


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


# ---------------------------------------------------------------- A
A = Part("A", 1, "Wanted outcomes over all outcomes", "Count the outcomes you want, then divide by all the outcomes.",
         "Find a probability when all outcomes are equally likely.", "Write the number of wanted outcomes over the number of all outcomes. All probabilities together make 1.")


@A.kind("figure", 1, [((3, 4, 1, 6, 2, 8, 5, 4), "an even number greater than $2$", lambda x: x % 2 == 0, lambda x: x > 2, "even", "greater than $2$"),
                      ((6, 9, 2, 12, 5, 3, 9, 10, 15, 8), "an odd multiple of $3$", lambda x: x % 3 == 0, lambda x: x % 2, "a multiple of $3$", "odd"),
                      ((7, 12, 15, 20, 4, 12, 9, 1), "an even number less than $15$", lambda x: x % 2 == 0, lambda x: x < 15, "even", "less than $15$")])
def _(xs, what, p, q, pn, qn):
    n = len(xs)
    ok = [x for x in xs if p(x) and q(x)]
    v = Q(len(ok), n)
    return E(f"The spinner has equal sectors. It is spun once. What is the probability that it stops on {what}? Write a fraction.",
             f_(v), ws((Q(sum(1 for x in xs if p(x)), n), "one-cell", f"The number must also be {qn}."), (Q(len(set(ok)), n), "one-cell", "Two sectors have the same number. Count both of them."), (Q(sum(1 for x in xs if q(x)), n), "one-cell", f"The number must also be {pn}.")),
             f"The sectors that fit are {', '.join(f'${x}$' for x in sorted(ok))}, so ${len(ok)}$ of the ${n}$ sectors: ${fq(len(ok), n)}$.",
             "Check both conditions for every sector.", [eq(f"Rational({'+'.join('1' if p(x) and q(x) else '0' for x in xs)},{n})", v)], fig=spinner(xs))


@A.kind("reverse", 2, [(4, 12, 1, 2), (5, 15, 2, 5), (3, 10, 1, 3)])
def _(r, o, p, q):
    x = Q(p * (r + o) - q * r, q - p)
    assert x.q == 1 and x > 0
    return E(f"A bag holds ${r}$ red marbles and ${o}$ blue marbles. How many red marbles must be added so that the probability of taking a red marble at random is $\\frac{{{p}}}{{{q}}}$?",
             m(x), ws((r + x, "stop-early", "That is the number of red marbles at the end."), (Q(p * (r + o), q) - r, "stop-early", "The total was kept the same, but it grows when marbles are added."), (r + o + x, "stop-early", "That is the number of all marbles at the end."), (o, "one-cell", "That is the number of blue marbles."), f=m),
             f"After adding $x$ red marbles, $\\frac{{{r} + x}}{{{r + o} + x}} = \\frac{{{p}}}{{{q}}}$. So ${'' if q == 1 else q}({r} + x) = {f'{r + o} + x' if p == 1 else f'{p}({r + o} + x)'}$ and $x = {x}$. Another way: the ${o}$ blue marbles are ${rat(1 - Q(p, q))}$ of the new total ${r + o + x}$.",
             "Both the number of red marbles and the total change.", [eq(f"Rational({r}+{x},{r}+{o}+{x})", Q(p, q))])


@A.kind("figure", 1, [("0.2", "0.35", 2, "twice"), ("0.1", "0.3", 3, "three times"), ("0.25", "0.15", 2, "twice")])
def _(a, b, k, w):
    rest = 1 - Q(a) - Q(b)
    bl = rest / (k + 1)
    y = k * bl
    return E(f"A spinner has four colours. The table shows two of the probabilities. Yellow is {w} as likely as blue. What is the probability that the spinner does not stop on yellow?" + table(["Colour", "Red", "Green", "Blue", "Yellow"], [["Probability", f"${a}$", f"${b}$", "$?$", "$?$"]]),
             m(1 - y), ws((y, "complement", "That is the probability of yellow."), (1 - rest / 2, "average", f"Blue and yellow were made equal, but yellow is {w} as likely."), (bl, "stop-early", "That is the probability of blue."), (1 - rest, "stop-early", "Blue is not yellow either."), f=m),
             f"Blue and yellow together have probability $1 - {a} - {b} = {n_(rest)}$. That is ${k + 1}$ equal parts, so blue is ${n_(bl)}$ and yellow is ${n_(y)}$. The answer is $1 - {n_(y)} = {n_(1 - y)}$.",
             "The four probabilities add up to $1$.", [eq(f"1-{k}*(1-Rational('{a}')-Rational('{b}'))/({k}+1)", 1 - y)])


@A.kind("explain", 2, [(3, 10, 1, 4), (1, 6, 3, 4), (2, 9, 5, 12)])
def _(a, b, c, d):
    L = b * d // gcd(b, d)
    return E(f"One marble is taken at random from a bag. The probability that it is green is $\\frac{{{a}}}{{{b}}}$, and the probability that it is red is $\\frac{{{c}}}{{{d}}}$. What is the smallest possible number of marbles in the bag?",
             m(L), ws((b * d, "stop-early", "That number works, but a smaller one works too."), (b + d, "additive", "The denominators were added. The total must be divisible by both of them."), (max(b, d), "one-cell", "With that total, the number of marbles of one of the colours is not whole."), f=m),
             f"$\\frac{{{a}}}{{{b}}}$ and $\\frac{{{c}}}{{{d}}}$ of the total must be whole numbers, so the total is a multiple of both ${b}$ and ${d}$. The smallest one is ${L}$, with ${a * L // b}$ green and ${c * L // d}$ red.",
             "The number of green marbles and the number of red marbles are whole.", [f"Eq(ilcm({b},{d}), {L})", f"Le({a * L // b}+{c * L // d}, {L})"])


@A.kind("figure", 1, [((4, 6, 5, 3, 2), 3), ((2, 5, 8, 6, 4), 2), ((3, 9, 6, 4, 2), 1)])
def _(c, k):
    n, w = sum(c), sum(c[k:])
    v = Q(w, n)
    return E(f"The bar chart shows how many books the students in a group read in one month. If one of these students is selected at random, what is the probability that the student read at least ${k}$ {'book' if k == 1 else 'books'}? Write a fraction.",
             f_(v), ws((Q(sum(c[k + 1:]), n), "one-cell", f"“At least ${k}$” includes the students who read exactly ${k}$."), (Q(5 - k, 5), "stop-early", "The bars were counted, not the students."), (Q(c[k], n), "one-cell", f"That is the probability of exactly ${k}$."), (1 - v, "complement")),
             f"There are ${plus(c)} = {n}$ students. At least ${k}$: ${plus(c[k:])} = {w}$. The probability is ${fq(w, n)}$.",
             "The height of a bar is a number of students.", [eq(f"Rational({sm(c[k:])},{sm(c)})", v)], fig=bars(["0", "1", "2", "3", "4"], c, 1, "Students"))


@A.kind("figure", 2, [((6, 5), ((1, 1), (5, 1), (3, 4)), "4 \\cdot 3"), ((8, 4), ((0, 0), (6, 0), (6, 4)), "6 \\cdot 4"), ((6, 6), ((1, 1), (5, 1), (4, 4), (2, 4)), "(4 + 2) \\cdot 3")])
def _(R, P_, how):
    n = R[0] * R[1]
    ar = abs(sum(Q(a * d - c * b) for (a, b), (c, d) in zip(P_, P_[1:] + P_[:1]))) / 2
    xs, ys = [p[0] for p in P_], [p[1] for p in P_]
    box = (max(xs) - min(xs)) * (max(ys) - min(ys))
    v = ar / n
    return E("The figure is drawn on squared paper. A point is chosen at random inside the large rectangle. What is the probability that the point is in the shaded shape? Write a fraction.",
             f_(v), ws((Q(box, n), "stop-early", "That uses the area of a rectangle around the shaded shape, not of the shape itself."), (ar / (n - ar), "wrong-group", "The shaded area was divided by the white area. Divide by the area of the whole rectangle."), (1 - v, "complement", "That is the probability that the point is in the white part."), (2 * ar / n, "stop-early", "The product was not divided by $2$.")),
             f"The large rectangle has area ${R[0]} \\cdot {R[1]} = {n}$. The shaded area is ${how} \\div 2 = {ar}$. The probability is ${fq(ar, n)}$.",
             "Compare the two areas.", [eq(f"Rational({how.replace(chr(92) + 'cdot', '*')},2)/{n}", v)],
             fig=plane(x=(0, R[0]), y=(0, R[1]), bare=True, regions=[list(P_)], paths=[list(P_) + [P_[0]], [(0, 0), (R[0], 0), (R[0], R[1]), (0, R[1]), (0, 0)]]))


# ---------------------------------------------------------------- B
B = Part("B", 1, "One selection from a two-way table", "When someone is selected from everyone, divide by the total of the whole table.",
         "Read “and”, “or” and “not” from a two-way table.", "“And” is one cell or a few cells of one row. “Or” is both groups with the overlap counted once.")


@B.kind("figure", 1, [(("Morning shift", "Evening shift"), ("Bus", "Car", "Walk"), ((12, 18, 6), (9, 10, 5)), 0, "The table shows how the workers of a factory travel to work", "worker", "travels by bus"),
                      (("Under 30", "30 or older"), ("Swim", "Run", "Cycle"), ((14, 10, 8), (6, 12, 10)), 1, "The table shows the favourite sport of the members of a club", "member", "prefers to run"),
                      (("Novels", "Science"), ("Paper", "E-book", "Audio"), ((20, 12, 8), (15, 5, 20)), 2, "The table shows the books in a collection", "book", "is an audio book")])
def _(rows, cols, T, j, st, one, what):
    N, c = sum(map(sum, T)), [r[j] for r in T]
    v = Q(sum(c), N)
    return E(f"{st}. If one {one} is selected at random, what is the probability that the {one} {what}? Write a fraction." + tw(rows, cols, T),
             f_(v), ws((Q(c[0], N), "one-cell", f"Only the first row was used. The {one} can be from either row."), (Q(c[0], sum(T[0])), "wrong-group", "The first row was used as if it were the whole table."), (Q(c[0], sum(c)), "wrong-group", "This compares two cells of the column. Divide by the total of the whole table."), (1 - v, "complement")),
             f"The column has ${plus(c)} = {sum(c)}$. The whole table has ${N}$. The probability is ${fq(sum(c), N)}$.",
             "Add the column, then add the whole table.", [eq(f"Rational({sm(c)},{sm([x for r in T for x in r])})", v)])


@B.kind("figure", 2, [(("Adults", "Children"), ("Tea", "Juice", "Water"), ((15, 9, 6), (10, 20, 20)), 1, 0, "The table shows what the guests at a party drank", "guest", "is a child who did not drink tea"),
                      (("Day tickets", "Season tickets"), ("Train", "Car", "Bicycle"), ((18, 7, 5), (6, 10, 14)), 0, 0, "The table shows how the visitors to a park arrived", "visitor", "has a day ticket and did not come by train"),
                      (("Beginners", "Advanced"), ("Guitar", "Piano", "Violin"), ((10, 14, 16), (9, 12, 9)), 0, 1, "The table shows the students of a music school", "student", "is a beginner who does not play the piano")])
def _(rows, cols, T, i, j, st, one, what):
    N, r = sum(map(sum, T)), T[i]
    w = [x for k, x in enumerate(r) if k != j]
    nc = sum(x for L in T for k, x in enumerate(L) if k != j)
    v = Q(sum(w), N)
    return E(f"{st}. If one {one} is selected at random, what is the probability that the {one} {what}? Write a fraction." + tw(rows, cols, T, True),
             f_(v), ws((Q(sum(w), sum(r)), "wrong-group", f"The {one} is selected from the whole table, not from one row."), (Q(sum(r), N), "stop-early", "The second condition was not used."), (Q(nc, N), "stop-early", "The first condition was not used. Only one row fits."), (Q(r[j], N), "complement", "That cell is the one to leave out.")),
             f"The cells that fit are ${w[0]}$ and ${w[1]}$, together ${sum(w)}$. The {one} is selected from all ${N}$: ${fq(sum(w), N)}$.",
             "Find the row first. Which cell of it must be left out?", [eq(f"Rational({sum(r)}-{r[j]},{sm([x for L in T for x in L])})", v)])


@B.kind("find-the-mistake", 2, [(("Car", "No car"), ("Bicycle", "No bicycle"), ((24, 36), (32, 28)), "families", "family", "has a car or a bicycle"),
                                (("Cat", "No cat"), ("Dog", "No dog"), ((15, 30), (20, 35)), "homes", "home", "has a cat or a dog"),
                                (("Skis", "No skis"), ("Skates", "No skates"), ((18, 22), (12, 28)), "students", "student", "owns skis or skates")])
def _(rows, cols, T, many, one, what):
    (a, b), (c, d) = T
    N, r, k = a + b + c + d, a + b, a + c
    w = r + k - a
    return E(f"The table describes ${N}$ {many}. Tom says that the probability that a randomly selected {one} {what} is $\\frac{{{r} + {k}}}{{{N}}}$. He is wrong. What is the correct probability? Write a fraction." + tw(rows, cols, T, True),
             f_(Q(w, N)), ws((Q(r + k, N), "overlap-twice", f"That is Tom's answer. The ${a}$ {many} with both are in ${r}$ and also in ${k}$."), (Q(a, N), "stop-early", "That is the probability of both together."), (Q(b + c, N), "stop-early", "That leaves out the ones that have both. “Or” includes them."), (Q(d, N), "complement")),
             f"The ${a}$ {many} with both were counted twice. ${r} + {k} - {a} = {w}$, and ${fq(w, N)}$. Check: ${N} - {d} = {w}$.",
             "Which cell of the table is counted in both totals?", [eq(f"Rational({a}+{b}+{c},{N})", Q(w, N)), f"Eq({r}+{k}-{a}, {N}-{d})"])


@B.kind("reverse", 2, [(("Shade", "Sun"), ("Flowered", "Did not flower"), 160, 60, 90, 20, "The table is about the plants in a garden", "plant", "was in the sun and did not flower"),
                       (("Weekday", "Weekend"), ("Online", "At the door"), 200, 80, 110, 38, "The table is about the tickets for a show", "ticket", "was for the weekend and was sold at the door"),
                       (("Boys", "Girls"), ("Choir", "Drama"), 120, 50, 45, 15, "The table is about the students at a summer school", "student", "is a girl in the drama group")])
def _(rows, cols, N, r, c, x, st, one, what):
    y = c - x
    d = N - r - y
    g = lambda *t: [f"${v}$" for v in t]
    return E(f"{st}, but some numbers are missing. If one {one} is selected at random, what is the probability that the {one} {what}? Write a fraction."
             + table(["", *cols, "Total"], [[rows[0], *g(x, "?", r)], [rows[1], *g("?", "?", "?")], ["Total", *g(c, "?", N)]]),
             f_(Q(d, N)), ws((Q(y, N), "one-cell", "That is the other cell of the second row."), (Q(d, N - r), "grand-total", f"The {one} is selected from all ${N}$, not from the second row only."), (Q(r - x, N), "one-cell", "That is the cell in the first row."), (Q(N - c, N), "stop-early", "That is the whole second column.")),
             f"The second row has ${N} - {r} = {N - r}$. Its first cell is ${c} - {x} = {y}$, so its second cell is ${N - r} - {y} = {d}$. The probability is ${fq(d, N)}$.",
             "Fill in the second row: its total, then its first cell.", [eq(f"Rational({N}-{r}-({c}-{x}),{N})", Q(d, N))])


# ---------------------------------------------------------------- C
C = Part("C", 2, "The condition gives the denominator", "Find the group the person is chosen from. Its total goes below the line.",
         "Find a conditional probability from a table or a graph.", "Words such as “of those who” or “if a student who … is selected” name a smaller group. Divide by the total of that group only.")

THEATRE = (("Adults", "Children"), ("Loved it", "Liked it", "Disliked it"))


@C.kind("stripped-drill", 1, [(((24, 15, 6), (30, 10, 5)), "c", 1, 0, "A visitor who answered “Liked it” is selected at random. The probability that this visitor is an adult"),
                              (((18, 20, 12), (16, 9, 5)), "r", 1, 0, "A child is selected at random. The probability that this child answered “Loved it”"),
                              (((21, 14, 9), (32, 8, 6)), "c", 2, 1, "A visitor who answered “Disliked it” is selected at random. The probability that this visitor is a child")])
def _(T, k, g, o, q):
    col = [r[g] if k == "c" else r[o] for r in T]
    grp = [r[g] for r in T] if k == "c" else list(T[g])
    cell = T[o][g] if k == "c" else T[g][o]
    other = sum(T[o]) if k == "c" else sum(col)
    N = sum(map(sum, T))
    return E(f"The table shows how visitors answered a question about a show. {q} is written as a fraction of two numbers of visitors, without simplifying. What is the denominator?" + tw(*THEATRE, T),
             m(sum(grp)), ws((N, "grand-total", "That is the number of all visitors. This visitor is selected from a smaller group."), (other, "wrong-group", "That is the total of the group the question asks about. The denominator is the total of the group the visitor is selected from."), (cell, "stop-early", "That is the numerator."), f=m),
             f"The visitor is selected from one group only, and that group has ${plus(grp)} = {sum(grp)}$ visitors.",
             "From which group is the visitor selected?", [f"Eq({'+'.join(map(str, grp))}, {sum(grp)})", f"Eq({N}-{sum(grp)}, {N - sum(grp)})"])


@C.kind("figure", 1, [(("Under 20", "20 to 40", "Over 40"), ("Tea", "Coffee"), ((8, 16), (15, 10), (12, 9)), 0, 1, "The table shows the orders in a cafe, by the age of the customer", "customer who ordered tea", "the customer is from $20$ to $40$ years old"),
                      (("Bronze", "Silver", "Gold"), ("Women", "Men"), ((9, 11), (6, 14), (15, 5)), 0, 0, "The table shows the medals of a team", "medal won by a woman", "it is bronze"),
                      (("Cakes", "Pies", "Breads"), ("Sold", "Left over"), ((24, 6), (10, 16), (6, 18)), 1, 1, "The table shows what a bakery made in one day", "item that was left over", "it is a pie")])
def _(rows, cols, T, j, i, st, who, what):
    c = [r[j] for r in T]
    v = Q(c[i], sum(c))
    N = sum(map(sum, T))
    return E(f"{st}. If {'an' if who[0] in 'aeiou' else 'a'} {who} is selected at random, what is the probability that {what}? Write a fraction." + tw(rows, cols, T),
             f_(v), ws((Q(c[i], N), "grand-total", "This divides by the whole table. The choice is made from one column."), (Q(c[i], sum(T[i])), "wrong-group", "This divides by the row total. The choice is made from one column."), (Q(sum(c), N), "stop-early", "That is the probability of the condition itself."), (1 - v, "complement")),
             f"The choice is made from one column with ${plus(c)} = {sum(c)}$. The wanted cell is ${c[i]}$: ${fq(c[i], sum(c))}$.",
             "Cover the other column. What is left?", [eq(f"Rational({c[i]},{sm(c)})", v)])


@C.kind("figure", 2, [(("Morning shift", "Evening shift"), ("Bus", "Car", "Walk"), ((12, 18, 6), (10, 14, 8)), (0, 2), 1, "The table shows how nurses travel to a hospital", "nurse", "take the bus or walk", "works the evening shift"),
                      (("Members", "Guests"), ("Pool", "Gym", "Sauna"), ((14, 10, 8), (6, 12, 10)), (1, 2), 0, "The table shows where the people in a sports centre are", "person", "are in the gym or the sauna", "is a member"),
                      (("First year", "Second year"), ("French", "German", "Spanish"), ((20, 12, 8), (15, 5, 20)), (0, 1), 1, "The table shows the language each student studies", "student", "study French or German", "is in the second year")])
def _(rows, cols, T, js, i, st, one, cond, what):
    cs = [[r[j] for r in T] for j in js]
    top = [T[i][j] for j in js]
    G_, N = sum(map(sum, cs)), sum(map(sum, T))
    v = Q(sum(top), G_)
    return E(f"{st}. One {one} is selected at random from those who {cond}. What is the probability that this {one} {what}? Write a fraction." + tw(rows, cols, T),
             f_(v), ws((Q(sum(top), N), "grand-total", f"This divides by the whole table. The {one} is selected from two of the columns."), (Q(sum(top), sum(T[i])), "wrong-group", "This divides by the row total. The condition names two columns."), (Q(top[0], sum(cs[0])), "one-cell", "Only one of the two columns was used."), (1 - v, "complement")),
             f"The two columns have ${plus(cs[0] + cs[1])} = {G_}$ in total. In the wanted row there are ${plus(top)} = {sum(top)}$. The probability is ${fq(sum(top), G_)}$.",
             "Treat the two columns as one group.", [eq(f"Rational({sm(top)},{sm(cs[0] + cs[1])})", v)])


@C.kind("figure", 2, [(((15, 25), (18, 12), (12, 18)), 0), (((12, 13), (18, 12), (6, 19)), 1), (((22, 18), (14, 26), (5, 15)), 2)])
def _(T, i):
    G_ = ("Grade 10", "Grade 11", "Grade 12")
    rs = [r for k, r in enumerate(T) if k != i]
    a, b, N = sum(r[0] for r in rs), sum(map(sum, rs)), sum(map(sum, T))
    v = Q(100 * a, b)
    return E(f"The table shows how students voted on a new timetable. Of the students who are not in grade ${10 + i}$, what percentage voted yes?" + tw(G_, ("Yes", "No"), T),
             pc(v), ws((Q(100 * a, N), "grand-total", f"This divides by all ${N}$ students, but grade ${10 + i}$ must be left out."), (Q(100 * (a + T[i][0]), N), "stop-early", f"Grade ${10 + i}$ was not left out."), (Q(100 * T[i][0], sum(T[i])), "wrong-group", f"That is the percentage for grade ${10 + i}$ itself."), (100 - v, "complement", "That is the percentage who voted no."), f=pc),
             f"The other two grades have ${plus(x for r in rs for x in r)} = {b}$ students, and ${plus(r[0] for r in rs)} = {a}$ of them voted yes. $\\frac{{{a}}}{{{b}}} = {n_(v)}\\%$.",
             f"Cross out the row for grade ${10 + i}$ first.", [eq(f"100*Rational({sm(r[0] for r in rs)},{sm(x for r in rs for x in r)})", v)])


@C.kind("compare", 3, [(("Watered", "Not watered"), ("Grew", "Did not grow"), ((42, 18), (28, 32)), "The table is about some seeds", "a watered seed grew", "a seed that grew was watered"),
                       (("Trained", "Did not train"), ("Finished", "Did not finish"), ((20, 30), (20, 10)), "The table is about the runners in a race", "a runner who trained finished", "a runner who finished had trained"),
                       (("Sweet", "Sour"), ("Ripe", "Not ripe"), ((45, 15), (30, 10)), "The table is about a box of plums", "a sweet plum is ripe", "a ripe plum is sweet")])
def _(rows, cols, T, st, A_, B_):
    a, r, c = T[0][0], sum(T[0]), T[0][0] + T[1][0]
    v = Q(c, r)
    return E(f"{st}. Let $p$ be the probability that {A_}, and let $q$ be the probability that {B_}. What is the value of $\\frac{{p}}{{q}}$? Write a fraction." + tw(rows, cols, T),
             f_(v), ws((1, "wrong-group", "The two probabilities have the same numerator but different denominators."), (1 / v, "wrong-group", "That is $\\frac{q}{p}$."), (Q(a, r), "stop-early", "That is $p$."), (Q(a, c), "stop-early", "That is $q$.")),
             f"$p = \\frac{{{a}}}{{{r}}}$ and $q = \\frac{{{a}}}{{{c}}}$. The numerators are equal, so $\\frac{{p}}{{q}} = {fq(c, r)}$.",
             "Write both as fractions before you simplify.", [eq(f"Rational({a},{sm(T[0])})/Rational({a},{sm(x[0] for x in T)})", v)])


@C.kind("explain", 2, [(("Adults", "Teenagers"), ("Tea", "Coffee"), ((21, 14), (19, 26)), 14, 35, "Adults", "what some customers ordered", "customer"),
                       (("Girls", "Boys"), ("Football", "Tennis"), ((16, 24), (20, 15)), 20, 36, "Football", "which sport some students play", "student"),
                       (("Buses", "Trains"), ("Early", "Late"), ((45, 10), (36, 14)), 14, 24, "Late", "how some buses and trains arrived", "vehicle")])
def _(rows, cols, T, a, b, ans, st, one):
    tot = {**{r: L for r, L in zip(rows, T)}, **{c: [L[j] for L in T] for j, c in enumerate(cols)}}
    assert [k for k, L in tot.items() if sum(L) == b] == [ans]
    return E(f"The table shows {st}. The fraction $\\frac{{{a}}}{{{b}}}$ is the probability of an event when one {one} is selected at random from a single row or column. Write the heading of that row or column." + tw(rows, cols, T),
             ans, [(k, "wrong-group", f"The total for this heading is ${sum(L)}$, not ${b}$.") for k, L in tot.items() if k != ans],
             f"The denominator is the total of the group. Only “{ans}” has the total ${plus(tot[ans])} = {b}$.",
             "Find the totals of the rows and the columns.", [f"Eq({'+'.join(map(str, tot[ans]))}, {b})", *[f"Ne({'+'.join(map(str, L))}, {b})" for k, L in tot.items() if k != ans]])


@C.kind("figure", 2, [({1: 3, 2: 6, 3: 4, 4: 3, 5: 2}, 2, 4), ({1: 2, 2: 5, 3: 6, 4: 4, 5: 3}, 3, 5), ({1: 4, 2: 3, 3: 6, 4: 4, 5: 2, 6: 2}, 3, 5)])
def _(c, g, k):
    G_ = [v for x, v in c.items() if x >= g]
    W_ = [v for x, v in c.items() if x >= k]
    n, s = sum(G_), sum(W_)
    v = Q(s, n)
    t = lambda x: f"{'at least' if x < max(c) else 'exactly'} ${x}$ goals"
    return E(f"Each dot stands for one player. The dot plot shows how many goals the players of a club scored in one season. If a player with {t(g)} is selected at random, what is the probability that the player scored {t(k)}? Write a fraction.",
             f_(v), ws((Q(s, sum(c.values())), "grand-total", "This divides by all the players. The player is selected from a smaller group."), (Q(s, n - c[g]), "wrong-group", f"“At least ${g}$” includes ${g}$."), (Q(len(W_), len(G_)), "stop-early", "The columns were counted, not the dots."), (1 - v, "complement")),
             f"There are ${plus(G_)} = {n}$ players with at least ${g}$ goals. " + (f"Of them ${plus(W_)} = {s}$ have at least ${k}$" if len(W_) > 1 else f"Of them ${s}$ scored exactly ${k}$") + f". The probability is ${fq(s, n)}$.",
             "Which dots belong to the group the player is selected from?", [eq(f"Rational({sm(W_)},{sm(G_)})", v)], fig=dots(c, "Goals", "Players"))


# ---------------------------------------------------------------- D
Dp = Part("D", 2, "Comparing groups of different sizes", "Compare probabilities, not numbers of people.",
          "Compare groups and combine them correctly.", "Find the probability inside each group first. To combine two groups, add the numbers of people, not the percentages.")


@Dp.kind("compare", 2, [(("Lake camp", "Forest camp"), ("Can swim", "Cannot swim"), ((18, 12), (24, 26)), "camper", "can swim"),
                        (("Red team", "Blue team"), ("Trains daily", "Does not"), ((14, 6), (24, 16)), "player", "trains daily"),
                        (("North farm", "South farm"), ("Organic", "Not organic"), ((27, 33), (10, 30)), "field", "is organic")])
def _(rows, cols, T, one, what):
    p, q = (Q(r[0], sum(r)) for r in T)
    a, b = rows[0].lower(), rows[1].lower()
    N = sum(map(sum, T))
    return E(f"One {one} is selected at random from the {a} and one from the {b}. How much greater is the probability that the {one} {what} for the {a} than for the {b}? Write a decimal." + tw(rows, cols, T),
             m(p - q), ws((Q(abs(T[0][0] - T[1][0]), N), "grand-total", "Divide each number by the total of its own row."), (p, "stop-early", f"That is the probability for the {a}."), (q, "stop-early", f"That is the probability for the {b}."), (p + q, "additive", "The probabilities were added."), f=m),
             f"For the {a}: ${fq(T[0][0], sum(T[0]))} = {n_(p)}$. For the {b}: ${fq(T[1][0], sum(T[1]))} = {n_(q)}$. The difference is ${n_(p - q)}$.",
             "Each row has its own total.", [eq(f"Rational({T[0][0]},{sm(T[0])})-Rational({T[1][0]},{sm(T[1])})", p - q)])


@Dp.kind("figure", 2, [((12, 8, 18, 22), 2, 0, 1), ((10, 15, 5, 20), 5, 0, 0), ((16, 4, 12, 8), 4, 1, 1)])
def _(v4, step, col, box):
    name, cn = "AB"[box], ("red", "green")[col]
    c = [v4[col], v4[2 + col]]
    v = Q(c[box], sum(c))
    bx = v4[2 * box] + v4[2 * box + 1]
    return E(f"The bar chart shows the apples in two boxes, A and B. If a {cn} apple is selected at random, what is the probability that it comes from box {name}? Write a fraction.",
             f_(v), ws((Q(c[box], sum(v4)), "grand-total", f"This divides by all the apples. The apple is selected from the {cn} ones."), (Q(c[box], bx), "wrong-group", f"This is the probability that an apple from box {name} is {cn}. The condition is the other way round."), (1 - v, "complement", "That is the probability for the other box."), (Q(sum(c), sum(v4)), "stop-early", f"That is the probability that an apple is {cn}.")),
             f"There are ${plus(c)} = {sum(c)}$ {cn} apples, and ${c[box]}$ of them are in box {name}: ${fq(c[box], sum(c))}$.",
             f"Look only at the bars for {cn} apples.", [eq(f"Rational({c[box]},{sm(c)})", v)], fig=bars(["A red", "A green", "B red", "B green"], v4, step, "Apples", ("#dc2626", "#16a34a") * 2))


@Dp.kind("compare", 2, [(("Adults", "Children"), ("Monday", "Tuesday", "Saturday"), ((12, 9, 20), (8, 3, 20)), "The table shows the visitors to a museum on three days", "day", "visitor on that day", "is an adult"),
                        (("Good", "Damaged"), ("Line A", "Line B", "Line C"), ((45, 36, 14), (15, 9, 6)), "The table shows the cups made on three lines in a factory", "line", "cup from that line", "is good"),
                        (("Won", "Lost"), ("Ana", "Ben", "Cem"), ((21, 18, 16), (9, 7, 9)), "The table shows the chess games of three players", "player", "game of that player", "was won")])
def _(rows, cols, T, st, grp, who, what):
    ps = [Q(T[0][j], T[0][j] + T[1][j]) for j in range(3)]
    b = max(ps)
    j = ps.index(b)
    big = max(range(3), key=lambda k: T[0][k])
    oth = [k for k in range(3) if k != j]
    if ps.count(b) > 1:
        raise AssertionError("two best groups")
    return E(f"{st}. For each {grp}, find the probability that a randomly selected {who} {what}. What is the greatest of the three probabilities? Write a decimal." + tw(rows, cols, T),
             m(b), ws(*[(ps[k], "wrong-group", "That column has the greatest number, but its total is large too." if k == big else "Another column has a greater probability.") for k in oth], (Q(T[0][j], sum(T[0])), "wrong-group", "This divides by the row total. Each column is a separate group."), (Q(T[0][j], sum(map(sum, T))), "grand-total"), f=m),
             "Divide by the total of each column: " + ", ".join(f"$\\frac{{{T[0][k]}}}{{{T[0][k] + T[1][k]}}} = {n_(ps[k])}$" for k in range(3)) + f". The greatest is ${n_(b)}$.",
             "Find the total of each column first.", [f"Eq(Max({','.join(f'Rational({T[0][k]},{T[0][k]}+{T[1][k]})' for k in range(3))}), Rational({b.p},{b.q}))"])


@Dp.kind("figure", 2, [(("Local", "Tourist"), ("Bus", "Taxi"), (("0.15", "0.25"), ("0.45", "0.15")), "c", 0, 0, "passengers in a city", "a passenger who took the bus", "the passenger is a local"),
                       (("Student", "Teacher"), ("Print", "Digital"), (("0.12", "0.38"), ("0.18", "0.32")), "c", 0, 0, "loans in a library", "a loan of a print book", "it was made to a student"),
                       (("Small", "Large"), ("Hot", "Cold"), (("0.3", "0.1"), ("0.2", "0.4")), "r", 1, 1, "drinks sold by a kiosk", "a large drink", "it is cold")])
def _(rows, cols, T, k, g, o, st, who, what):
    t = [[Q(x) for x in r] for r in T]
    grp = [r[g] for r in t] if k == "c" else t[g]
    cell = t[o][g] if k == "c" else t[g][o]
    other = sum(t[o]) if k == "c" else sum(r[o] for r in t)
    v = cell / sum(grp)
    return E(f"Each number in the table is a fraction of all the {st}. If {who} is selected at random, what is the probability that {what}? Write a fraction." + tw(rows, cols, [[f"${x}$" for x in r] for r in T]),
             f_(v), ws((cell, "grand-total", "That is a fraction of the whole table. Divide it by the total of the group."), (cell / other, "wrong-group"), (sum(grp), "stop-early", "That is the part of the whole table that the group makes."), (1 - v, "complement")),
             f"The group makes ${' + '.join(n_(x) for x in grp)} = {n_(sum(grp))}$ of the whole. The wanted part is ${n_(cell)}$, so the probability is $\\frac{{{n_(cell)}}}{{{n_(sum(grp))}}} = {rat(v)}$.",
             "Imagine $100$ in total. How many are in the group?", [eq(f"Rational('{n_(cell)}')/({'+'.join(f'Rational({x.p},{x.q})' for x in grp)})", v)])


@Dp.kind("multi-step", 2, [(40, 35, 60, 60, "Team A", "Team B"), (50, 20, 150, 40, "Morning class", "Evening class"), (80, 75, 20, 25, "Club P", "Club Q")])
def _(a, p, b, q, A_, B_):
    x, y = Q(a * p, 100), Q(b * q, 100)
    v = (x + y) / (a + b)
    return E("If one of all the people in the table is selected at random, what is the probability that this person trains every day? Write a decimal." + table(["Group", "People", "Train every day"], [[A_, f"${a}$", f"${p}\\%$"], [B_, f"${b}$", f"${q}\\%$"]]),
             m(v), ws((Q(p + q, 200), "average"), (x / (a + b), "one-cell", "Only the first group was counted."), (y / (a + b), "one-cell", "Only the second group was counted."), (Q(p + q, 100), "additive", "Percentages of different groups cannot be added."), f=m),
             f"${n_(Q(p, 100))} \\cdot {a} = {x}$ and ${n_(Q(q, 100))} \\cdot {b} = {y}$ people train every day. The probability is $\\frac{{{x} + {y}}}{{{a + b}}} = {n_(v)}$.",
             "Change the percentages to numbers of people.", [eq(f"Rational({a}*{p}+{b}*{q},100*({a}+{b}))", v)])


# ---------------------------------------------------------------- E
Ep = Part("E", 2, "From words or a diagram to a table", "Write the numbers in a small table before you divide.",
          "Organise a description, then find a conditional probability.", "Draw a table with rows, columns and totals. Fill in what you know and find the rest by subtracting.")


@Ep.kind("modelling", 2, [(200, 120, 45, 20, "visitors to a castle", "visitor", "are adults and the others are children", "adults", "children", "bought a guidebook", "did not buy a guidebook", "is an adult"),
                          (150, 90, 50, 20, "passengers on a ferry", "passenger", "are tourists and the others are locals", "tourists", "locals", "came with a car", "did not come with a car", "is a tourist"),
                          (120, 70, 30, 15, "students in a school", "student", "are in grade $11$ and the others are in grade $12$", "grade $11$ students", "grade $12$ students", "chose chemistry", "did not choose chemistry", "is in grade $11$")])
def _(N, r, a, c, pl, one, gr, A_, B_, did, didnt, what):
    top, bot = r - a, N - a - c
    v = Q(top, bot)
    return E(f"Of ${N}$ {pl}, ${r}$ {gr}. ${a}$ of the {A_} and ${c}$ of the {B_} {did}. If a {one} who {didnt} is selected at random, what is the probability that the {one} {what}? Write a fraction.",
             f_(v), ws((Q(top, N), "grand-total"), (Q(top, r), "wrong-group", f"This divides by all the {A_}. The {one} is selected from those who {didnt}."), (Q(a, a + c), "wrong-group", f"That is the answer for a {one} who {did}."), (1 - v, "complement")),
             f"${N} - {a} - {c} = {bot}$ {pl.split()[0]} {didnt}. Of these, ${r} - {a} = {top}$ are {A_}. The probability is ${fq(top, bot)}$.",
             f"How many of the ${N}$ are in the group the {one} is selected from?", [eq(f"Rational({r}-{a},({r}-{a})+({N}-{r}-{c}))", v)])


@Ep.kind("figure", 2, [(9, 6, 12, 5), (10, 5, 15, 8), (14, 8, 6, 12)])
def _(a, c, b, o):
    v = Q(a, a + b)
    return E(f"The diagram shows how many people belong to clubs A and B. Another ${o}$ people belong to neither club. If a person who belongs to exactly one of the clubs is selected at random, what is the probability that the person belongs to club A? Write a fraction.",
             f_(v), ws((Q(a, a + b + c), "wrong-group", "The people in both clubs were included. They do not belong to exactly one club."), (Q(a, a + b + c + o), "grand-total"), (Q(a, a + c), "wrong-group", "This divides by all the members of club A."), (Q(a + c, a + b + c), "wrong-group", "The people in both clubs do not count here, neither on top nor below.")),
             f"Exactly one club: ${a} + {b} = {a + b}$ people. Of them ${a}$ belong to club A. The probability is ${fq(a, a + b)}$.",
             "Which two parts of the diagram are “exactly one”?", [eq(f"Rational({a},{a}+{b})", v)], fig=venn(a, c, b))


@Ep.kind("multi-step", 3, [(50, 28, 24, 8, "students", "student", "study music", "study art", "study neither", "studies at least one of the two", "studies both"),
                           (60, 30, 27, 15, "neighbours", "neighbour", "have a cat", "have a dog", "have neither", "has at least one of the two", "has both"),
                           (80, 45, 35, 20, "tourists", "tourist", "speak Spanish", "speak French", "speak neither", "speaks at least one of the two", "speaks both")])
def _(N, a, b, o, many, one, A_, B_, no, some, both):
    k = N - o
    c = a + b - k
    v = Q(c, k)
    return E(f"Of ${N}$ {many}, ${a}$ {A_}, ${b}$ {B_} and ${o}$ {no}. If a {one} who {some} is selected at random, what is the probability that this {one} {both}? Write a fraction.",
             f_(v), ws((Q(c, N), "grand-total", f"The ${o}$ {many} with neither must be left out."), (Q(c, a), "wrong-group", f"This divides by the ${a}$ {many} who {A_}."), (Q(c, b), "wrong-group", f"This divides by the ${b}$ {many} who {B_}."), (1 - v, "complement")),
             f"At least one: ${N} - {o} = {k}$. Both: ${a} + {b} - {k} = {c}$. The probability is ${fq(c, k)}$.",
             f"Compare ${a} + {b}$ with the number of {many} in at least one of the two groups.", [eq(f"Rational({a}+{b}-({N}-{o}),{N}-{o})", v)])


@Ep.kind("reverse", 2, [(45, 18, "employees of a company", "have a car", "have both a car and a bicycle", "have a bicycle"), (60, 21, "students at a college", "have a job", "have a job and also play a sport", "play a sport"), (80, 52, "guests of a hotel", "eat breakfast there", "eat both breakfast and dinner there", "eat dinner there")])
def _(p, b, pl, A_, both, B_):
    v = Q(100 * b, p)
    return E(f"Of the {pl}, ${p}\\%$ {A_} and ${b}\\%$ {both}. What percentage of those who {A_} also {B_}?",
             pc(v), ws((b, "grand-total", f"That is a percentage of all the {pl.split()[0]}, not of those who {A_}."), (Q(p * b, 100), "stop-early", "The percentages were multiplied. Here the part and the whole are known, so divide."), (p - b, "complement", f"That is the percentage of all the {pl.split()[0]} who {A_} but do not {B_}."), f=pc),
             f"Imagine $100$ people. ${p}$ of them {A_}, and ${b}$ of these also {B_}. $\\frac{{{b}}}{{{p}}} = {n_(v)}\\%$.",
             "Imagine that there are $100$ people.", [eq(f"Rational({v.p},{v.q})*{p}/100", b)])


@Ep.kind("multi-step", 2, [((3, 5), (3, 4), (1, 3), "In a school", "the students", "study a language", "study Spanish", "those who study Spanish", "have been to Spain", "studies Spanish but has not been to Spain", "student"),
                           ((1, 2), (4, 5), (3, 8), "In a village", "the homes", "have a garden", "have apple trees", "those with apple trees", "have a greenhouse", "has apple trees but no greenhouse", "home"),
                           ((2, 3), (3, 5), (1, 6), "In a shop", "the books", "are novels", "are translated", "the translated novels", "are signed by the author", "is a translated novel that is not signed", "book")])
def _(a, b, c, pl, many, A_, B_, last, C_, what, one):
    p, q, r = Q(*a), Q(*b), Q(*c)
    v = p * q * (1 - r)
    return E(f"{pl}, {f_(p)} of {many} {A_}. Of those, {f_(q)} {B_}. Of {last}, {f_(r)} {C_}. If one of {many} is selected at random, what is the probability that the {one} {what}? Write a fraction.",
             f_(v), ws((q * (1 - r), "stop-early", f"The first fraction, {f_(p)}, was not used."), (p * q * r, "complement", "The last condition must not be true."), (p * q, "stop-early", "The last condition was not used."), (1 - r, "stop-early", "That is a fraction of the smallest group only.")),
             f"Each fraction is a part of the group before it. The part without the last property is $1 - {rat(r)} = {rat(1 - r)}$. So ${rat(p)} \\cdot {rat(q)} \\cdot {rat(1 - r)} = {rat(v)}$.",
             "Which group is each fraction a part of?", [eq(f"Rational({p.p},{p.q})*Rational({q.p},{q.q})*(1-Rational({r.p},{r.q}))", v)])


# ---------------------------------------------------------------- F
Fp = Part("F", 3, "Unknown numbers in the table", "Turn the given probability into an equation.",
          "Find a missing number from a probability.", "Write the probability as a fraction with the unknown in it, then cross-multiply. Check that the unknown is in the total as well.")


@Fp.kind("reverse", 2, [(("Girls", "Boys"), ("Chess", "Dance"), (("$x$", 12), (18, "$x + 6$")), "a student in the chess group is selected at random, the probability that the student is a girl", Q(2, 5), "\\frac{x}{x + 18}", 12, "x/(x+18)",
                         ((72, "grand-total", "The whole table was used below the line. The student is from the chess group."), (8, "wrong-group", "The first row was used below the line. The condition names the chess column."), (27, "complement", "That makes $\\frac{2}{5}$ the probability of a boy."))),
                        (("Paper", "Plastic"), ("Reused", "Thrown away"), (("$2x$", 15), ("$x$", 9)), "a paper bag is selected at random, the probability that it was thrown away", Q(3, 7), "\\frac{15}{2x + 15}", 10, "15/(2*x+15)",
                         ((20, "stop-early", "That is the value of $2x$."), (Q(45, 8), "complement", "That makes $\\frac{3}{7}$ the probability that the bag was reused."), (Q(11, 3), "grand-total", "The whole table was used below the line. The bag is a paper one."))),
                        (("Morning", "Evening"), ("On time", "Late"), (("$x + 4$", "$x$"), (20, 10)), "a morning flight is selected at random, the probability that it was on time", Q(3, 5), "\\frac{x + 4}{2x + 4}", 8, "(x+4)/(2*x+4)",
                         ((26, "wrong-group", "The column was used below the line. The flight is a morning one."), (12, "stop-early", "That is the value of $x + 4$."), (20, "stop-early", "That is the number of morning flights.")))])
def _(rows, cols, T, q, p, frac, x, ex, wr):
    return E(f"If {q} is {f_(p)}. What is the value of $x$?" + tw(rows, cols, T), m(x), [(m(w), t, s) for w, t, s in wr],
             f"${frac} = {rat(p)}$. Cross-multiply and solve: $x = {x}$. A graph of $y = {frac}$ and $y = {rat(p)}$ gives the same $x$.",
             "Add the group named by the condition. The unknown can be in the total too.", [f"Eq({ex.replace('x', f'Rational({x})')}, Rational({p.p},{p.q}))"])


@Fp.kind("multi-step", 3, [(8, 15, Q(2, 5), Q(1, 2)), (6, 12, Q(3, 5), Q(2, 5)), (9, 20, Q(1, 3), Q(2, 5))])
def _(c, d, p, r):
    a = d * p / (1 - p)
    L = a + d
    R_ = L * r / (1 - r)
    b = R_ - c
    assert a.q == b.q == 1 and b > 0
    return E(f"The table shows the members of a club. If a left-handed member is selected at random, the probability that the member is new is {f_(p)}. If any member is selected at random, the probability that the member is right-handed is {f_(r)}. What is the value of $b$?" + tw(("New", "Old"), ("Left-handed", "Right-handed"), (("$a$", c), (d, "$b$"))),
             m(b), ws((a, "stop-early", "That is the value of $a$."), (R_, "stop-early", f"That is the number of all right-handed members. Subtract the ${c}$ new ones."), (a + b, "stop-early", "That is $a + b$."), (L, "stop-early", "That is the number of left-handed members."), f=m),
             f"$\\frac{{a}}{{a + {d}}} = {rat(p)}$ gives $a = {a}$, so there are ${L}$ left-handed members. They are $1 - {rat(r)} = {rat(1 - r)}$ of the club, so the club has ${L + R_}$ members and ${R_}$ are right-handed. $b = {R_} - {c} = {b}$.",
             "Find $a$ first. Then find the size of the whole club.", [eq(f"Rational({a},{a}+{d})", p), eq(f"Rational({c}+{b},{a}+{c}+{d}+{b})", r)])


@Fp.kind("explain", 3, [((4, 7), (3, 5), 41, 3, 4), ((2, 5), (3, 8), 49, 5, 3), ((5, 6), (2, 7), 45, 4, 3)])
def _(p, q, N, a, b):
    s, t = p[1], q[1]
    sol = [(i, (N - s * i) // t) for i in range(1, N) if N - s * i > 0 and (N - s * i) % t == 0]
    assert sol == [(a, b)]
    return E(f"There are ${N}$ people on a train, adults and children. If an adult is selected at random, the probability that the adult has a seat is $\\frac{{{p[0]}}}{{{s}}}$. For a child it is $\\frac{{{q[0]}}}{{{t}}}$. How many adults are on the train?",
             m(s * a), ws((t * b, "wrong-group", "That is the number of children."), (p[0] * a, "stop-early", "That is the number of adults with a seat."), (N // s * s, "one-cell", f"The rest of the people must be a multiple of ${t}$."), f=m),
             f"The number of adults is a multiple of ${s}$ and the number of children is a multiple of ${t}$, so ${s}m + {t}n = {N}$ with whole numbers $m$ and $n$. The only solution is $m = {a}$, $n = {b}$, so there are ${s} \\cdot {a} = {s * a}$ adults.",
             f"What does the denominator ${s}$ say about the number of adults?", [f"Eq({s}*{a}+{t}*{b}, {N})", *[f"Ne(Mod({N}-{s}*{i},{t}), 0)" for i in range(1, (N - 1) // s + 1) if i != a]])


@Fp.kind("reverse", 2, [(("Girls", "Boys"), ("Maths", "History"), 12, 20, 18, None, "a student prefers maths"), (("City", "Village"), ("Has a bicycle", "No bicycle"), 9, 24, 15, None, "a family has a bicycle"), (("Machine A", "Machine B"), ("Good", "Faulty"), 14, None, 21, 12, "a part is good")])
def _(rows, cols, a, b, c, d, what):
    v = Q(b * c, a) if d is None else Q(a * d, c)
    k = b if d is None else d
    T = ((a, b if b else "$x$"), (c, d if d else "$x$"))
    ad = k + (c - a if d is None else a - c)
    return E(f"In the table, the probability that {what} is the same for both rows. What is the value of $x$?" + tw(rows, cols, T),
             m(v), ws((ad, "additive"), (k, "additive", "Equal numbers do not give equal probabilities, because the first numbers in the rows are different."), (Q(k * k) / v, "wrong-group", "The ratio of the rows was used upside down."), f=m),
             f"The two rows must have the same ratio of the first number to the second: $\\frac{{{a}}}{{{b if b else 'x'}}} = \\frac{{{c}}}{{{d if d else 'x'}}}$. So $x = {n_(v)}$.",
             "When two groups have equal probabilities, their rows are proportional.", [f"Eq(Rational({a},{a}+{b if b else v}), Rational({c},{c}+{d if d else v}))"])


@Fp.kind("explain", 3, [(30, 18, 20, "students", "student who has a brother", "have a brother", "have a sister", "also has a sister"), (40, 25, 30, "workers", "worker who speaks English", "speak English", "speak French", "also speaks French"), (50, 36, 24, "flats", "flat with a balcony", "have a balcony", "have a garage", "also has a garage")])
def _(N, a, b, many, one, A_, B_, B1):
    c = a + b - N
    v = Q(c, a)
    w = one.split()[0]
    return E(f"Of ${N}$ {many}, ${a}$ {A_} and ${b}$ {B_}. If a {one} is selected at random, what is the least possible probability that this {w} {B1}? Write a fraction.",
             f_(v), ws((Q(c, N), "grand-total", f"The {w} is selected from the ${a}$, not from all ${N}$."), (Q(c, b), "wrong-group", f"This divides by the ${b}$ {many} of the other group."), (0, "overlap-twice", f"${a} + {b}$ is more than ${N}$, so some {many} must be in both groups."), (Q(b, N), "stop-early", f"That is the probability when any of the {many} can be selected.")),
             f"${a} + {b} = {a + b}$ is ${c}$ more than ${N}$, so at least ${c}$ {many} are in both groups. The least probability is ${fq(c, a)}$.",
             "How small can the overlap of the two groups be?", [eq(f"Rational(Max(0,{a}+{b}-{N}),{a})", v)])


@Fp.kind("multi-step", 3, [(3, 2, Q(2, 3), Q(1, 2), "at a lake", "can swim"), (5, 3, Q(2, 5), Q(2, 3), "in a cinema", "bought popcorn"), (1, 2, Q(3, 4), Q(1, 8), "in a museum", "have a guidebook")])
def _(a, b, p, q, pl, did):
    x, y = a * p, b * q
    v = y / (x + y)
    one = did.replace("have", "has")
    return E(f"The ratio of adults to children {pl} is ${a} : {b}$. Of the adults, {f_(p)} {did}, and of the children, {f_(q)} {did}. If a person who {one} is selected at random, what is the probability that the person is a child? Write a fraction.",
             f_(v), ws((q / (p + q), "average", "The two fractions were used without the ratio of adults to children."), (Q(b, a + b), "stop-early", "That is the fraction of children among all the people."), (y / (a + b), "grand-total"), (q, "wrong-group", "That is the probability in the other direction: a child is selected first."), (1 - v, "complement", "That is the probability of an adult.")),
             f"Take ${a}$ {'part' if a == 1 else 'parts'} of adults and ${b}$ parts of children. The adults give ${a} \\cdot {rat(p)} = {rat(x)}$ and the children ${b} \\cdot {rat(q)} = {rat(y)}$. The probability is ${rat(y)} \\div \\left({rat(x)} + {rat(y)}\\right) = {rat(v)}$.",
             "Choose numbers of adults and children that fit the ratio.", [eq(f"{b}*Rational({q.p},{q.q})/({a}*Rational({p.p},{p.q})+{b}*Rational({q.p},{q.q}))", v)])


# ---------------------------------------------------------------- G
G = Part("G", 3, "Turning a condition round", "Write both conditions as fractions and see what they share.",
         "Reverse a condition and work with general expressions.", "A condition and its reverse have the same numerator, the overlap. Find the overlap first, then divide by the right total.")


@G.kind("modelling", 3, [(10, 90, 10), (20, 90, 15), (10, 80, 20)])
def _(f, s, w):
    n = 1000
    a = Q(n * f * s, 10000)
    b = Q(n * (100 - f) * w, 10000)
    v = a / (a + b)
    assert a.q == b.q == 1
    return E(f"In a factory, ${f}\\%$ of the lamps are faulty. A test gives a warning for ${s}\\%$ of the faulty lamps and for ${w}\\%$ of the good lamps. If a lamp with a warning is selected at random, what is the probability that it is faulty? Write a fraction.",
             f_(v), ws((Q(s, 100), "wrong-group", "That is the probability in the other direction: a warning when the lamp is faulty."), (a / n, "grand-total", "That is a fraction of all the lamps. Divide by the lamps with a warning only."), (1 - v, "complement", "That is the probability that the lamp is good."), (Q(s, s + w), "average", "The two percentages are of groups with different sizes."), ((a + b) / n, "stop-early", "That is the probability that a lamp gets a warning.")),
             f"Imagine ${n}$ lamps: ${n * f // 100}$ faulty and ${n * (100 - f) // 100}$ good. Warnings: ${a}$ faulty lamps and ${b}$ good ones, ${a + b}$ in total. The probability is ${fq(a, a + b)}$.",
             f"Imagine ${n}$ lamps and fill in a table.", [eq(f"Rational({f}*{s},{f}*{s}+(100-{f})*{w})", v)])


@G.kind("figure", 3, [("0.4", "0.3", "0.24", "Bus", "Train"), ("0.3", "0.5", "0.22", "Car", "Tram"), ("0.8", "0.15", "0.2", "Metro", "Taxi")])
def _(p, q, t, A_, B_):
    P1, Q1, T = Q(p), Q(q), Q(t)
    j = T - P1 * Q1
    v = j / (1 - P1)
    a, b = A_.lower(), B_.lower()
    return E(f"The tree diagram shows how Dana travels to work and whether she is late. On a randomly selected day, the probability that she is late is ${t}$. What is the probability that she is late on a day when she takes the {b}?",
             m(v), ws((j, "stop-early", f"That is the probability that she takes the {b} and is late. Divide it by the probability of the {b}."), *([(2 * T - Q1, "average", f"${t}$ is not the middle of the two values, because the {a} and the {b} are not equally likely.")] if 2 * T > Q1 else []), (abs(T - Q1), "additive", f"${t}$ is for all days and ${q}$ is only for days with the {a}, so they cannot be subtracted."), (Q1, "wrong-group", f"That is the probability that she is late when she takes the {a}."), f=m),
             f"Late with the {a}: ${p} \\cdot {q} = {n_(P1 * Q1)}$. Late with the {b}: ${t} - {n_(P1 * Q1)} = {n_(j)}$. The probability is ${n_(j)} \\div {n_(1 - P1)} = {n_(v)}$.",
             f"What part of ${t}$ comes from days with the {a}?", [eq(f"Rational('{p}')*Rational('{q}')+(1-Rational('{p}'))*Rational({v.p},{v.q})", T)],
             fig=tree((p, n_(1 - P1)), (A_, B_), ((q, ""), ("", "")), ("late", "on time")))


@G.kind("modelling", 3, [("If a person who plays a sport is selected at random, what is the probability that the person has a pet?", "\\frac{a}{a + c}", (("\\frac{a}{a + b}", "wrong-group", "This divides by all the people with a pet. The person is selected from those who play a sport."), ("\\frac{a}{a + b + c + d}", "grand-total"), ("\\frac{a}{c}", "wrong-group", "The total of the column is $a + c$, not $c$.")), "The people who play a sport are in the first column, $a + c$ in total. Of them $a$ have a pet.", "(a/(a+b+c+d))/((a+c)/(a+b+c+d)) - a/(a+c)"),
                         ("If one of all the people is selected at random, what is the probability that the person has a pet or plays a sport?", "\\frac{a + b + c}{a + b + c + d}", (("\\frac{2a + b + c}{a + b + c + d}", "overlap-twice"), ("\\frac{b + c}{a + b + c + d}", "stop-early", "The $a$ people with both belong here too."), ("\\frac{a}{a + b + c + d}", "stop-early", "That is the probability of both together.")), "Everyone except the $d$ people with neither fits, so the numerator is $a + b + c$.", "1 - d/(a+b+c+d) - (a+b+c)/(a+b+c+d)"),
                         ("One person is selected at random from all the people except those who have a pet and also play a sport. What is the probability that this person has no pet and does not play a sport?", "\\frac{d}{b + c + d}", (("\\frac{d}{a + b + c + d}", "grand-total", "The $a$ people with both must be left out of the total."), ("\\frac{d}{c + d}", "wrong-group", "This divides by the people without a pet only."), ("\\frac{b + c}{b + c + d}", "complement")), "The $a$ people with both are left out, so the total is $b + c + d$. Of them $d$ have neither.", "(d/(a+b+c+d))/(1 - a/(a+b+c+d)) - d/(b+c+d)")])
def _(q, ans, wr, why, ck):
    return E(f"The letters in the table are numbers of people. {q} Write an expression." + tw(("Pet", "No pet"), ("Sport", "No sport"), (("$a$", "$b$"), ("$c$", "$d$"))),
             f"${ans}$", [(f"${w[0]}$", *w[1:]) for w in wr], why, "Mark the cells that make up the group, then the cells you want.", [f"Eq(simplify({ck}), 0)"])


@G.kind("explain", 3, [(20, 8, "women", "men"), (25, 15, "men", "women"), (30, 12, "women", "men")])
def _(w, c, A_, B_):
    one = {"women": "woman", "men": "man"}[A_]
    return E(f"There are ${w}$ {A_} at a sports camp, and ${c}$ of them are coaches. The probability that a randomly selected {one} is a coach is equal to the probability that a randomly selected coach is a {one}. How many coaches are {B_}?",
             m(w - c), ws((w, "stop-early", "That is the number of all the coaches."), (c, "wrong-group", f"That is the number of coaches who are {A_}."), (w + c, "additive", f"The coaches who are {A_} must be subtracted, not added."), f=m),
             f"$\\frac{{{c}}}{{{w}}} = \\frac{{{c}}}{{n}}$, where $n$ is the number of coaches. The numerators are equal, so $n = {w}$. Then ${w} - {c} = {w - c}$ coaches are {B_}.",
             "Write both probabilities as fractions with the same numerator.", [eq(f"Rational({c},{c}+{w - c})", Q(c, w))])


# ---------------------------------------------------------------- Challenge
H = Part("Challenge", 3, "Challenge", "Name the unknown part, then write what the probabilities say about it.",
         "Solve problems where the overlap or the group sizes are not given.", "Choose a letter for the overlap or for the size of one group. Write each fact as an equation.")


@H.kind("multi-step", 4, [(50, 40, 70, "swim", "swims", "run", "runs"), (60, 45, 78, "sing", "sings", "dance", "dances"), (35, 50, 65, "paint", "paints", "draw", "draws")])
def _(a, b, u, A_, A1, B_, B1):
    c = a + b - u
    v = Q(c, b)
    return E(f"In a club, ${a}\\%$ of the members {A_}, ${b}\\%$ {B_}, and ${u}\\%$ do at least one of the two. If a member who {B1} is selected at random, what is the probability that this member also {A1}? Write a fraction.",
             f_(v), ws((Q(c, 100), "grand-total", "That is a fraction of all the members."), (Q(c, a), "wrong-group", f"This divides by the members who {A_}. The member is selected from those who {B_}."), (Q(c, u), "wrong-group", "This divides by the members who do at least one of the two."), (Q(a, 100), "stop-early", f"That is the probability for a member selected from the whole club.")),
             f"Both: ${a} + {b} - {u} = {c}$ percent of the members. They are part of the ${b}$ percent who {B_}: ${fq(c, b)}$.",
             "Imagine $100$ members. How many do both?", [eq(f"Rational({a}+{b}-{u},{b})", v)])


@H.kind("compare", 4, [(18, 20, 24, 80, 64, 80, 4, 20), (9, 10, 12, 40, 32, 40, 1, 10), (27, 30, 21, 70, 56, 70, 6, 30)])
def _(a, b, c, d, e, f, g, h):
    p, q = Q(a + c, b + d), Q(e + g, f + h)
    assert Q(a, b) > Q(e, f) and Q(c, d) > Q(g, h) and p < q
    o = lambda x, y: f"${x}$ of ${y}$"
    av = (Q(a, b) + Q(c, d)) / 2 - (Q(e, f) + Q(g, h)) / 2
    return E("The table shows how many shots two players scored. Player P is better from each distance. But for all the shots together, a randomly selected shot of player Q is more likely to be scored. By how much is that probability greater? Write a decimal." + table(["Player", "Near", "Far"], [["P", o(a, b), o(c, d)], ["Q", o(e, f), o(g, h)]]),
             m(q - p), ws((av, "average", "The near and far probabilities were averaged, but the numbers of shots are different."), (p, "stop-early", "That is the probability for player P."), (q, "stop-early", "That is the probability for player Q."), f=m),
             f"P scored ${a} + {c} = {a + c}$ of ${b + d}$ shots, which is ${n_(p)}$. Q scored ${e} + {g} = {e + g}$ of ${f + h}$, which is ${n_(q)}$. The difference is ${n_(q - p)}$. P took most shots from far away, where scoring is less likely.",
             "Add the shots of each player before you divide.", [eq(f"Rational({e}+{g},{f}+{h})-Rational({a}+{c},{b}+{d})", q - p)])


@H.kind("reverse", 5, [(Q(2, 5), Q(1, 4), 12), (Q(1, 2), Q(1, 4), 10), (Q(2, 3), Q(1, 2), 25)])
def _(p, q, n):
    x = Q(100 - n) / (1 / p + 1 / q - 1)
    assert x.q == 1
    return E(f"In a school, {f_(p)} of the students who play the piano also sing, and {f_(q)} of the students who sing also play the piano. ${n}\\%$ of the students do neither. What percentage of the students do both?",
             pc(x), ws((x / p, "stop-early", "That is the percentage who play the piano."), (x / q, "stop-early", "That is the percentage who sing."), (100 - n, "stop-early", "That is the percentage who do at least one of the two."), (100 * p * q, "average", "The two fractions are of different groups, so their product has no meaning here."), f=pc),
             f"Let $x$ percent do both. Then ${n_(1 / p)}x$ percent play the piano and ${n_(1 / q)}x$ percent sing. At least one: ${n_(1 / p)}x + {n_(1 / q)}x - x = {n_(1 / p + 1 / q - 1)}x = {100 - n}$, so $x = {x}$.",
             "Let $x$ percent do both. Write the other groups with $x$.", [eq(f"{x}*Rational({p.q},{p.p})+{x}*Rational({q.q},{q.p})-{x}+{n}", 100)])


@H.kind("reverse", 5, [(Q(2, 3), Q(1, 2), Q(5, 8), "At a ski resort", "guests", "ski", "skate"), (Q(3, 4), Q(1, 3), Q(1, 2), "At a summer camp", "children", "sail", "fish"), (Q(4, 5), Q(2, 5), Q(1, 2), "In an office", "workers", "cycle to work", "bring their own lunch")])
def _(p, q, r, pl, many, A_, B_):
    s = (r - q) / (p - q)
    return E(f"{pl}, {f_(p)} of the {many} who {A_} also {B_}. Of the {many} who do not {A_}, {f_(q)} {B_}. Of all the {many}, {f_(r)} {B_}. What fraction of all the {many} {A_}?",
             f_(s), ws((1 - s, "complement", f"That is the fraction who do not {A_}."), (p * s, "stop-early", "That is the fraction who do both."), (p * s / r, "wrong-group", f"That is the fraction of those who {B_}, not of everyone."), (r - q, "stop-early", "This difference must still be divided by the difference of the two group fractions.")),
             f"Let $s$ be the fraction who {A_}. Then ${rat(p)}s + {rat(q)}(1 - s) = {rat(r)}$. So ${rat(p - q)}s = {rat(r - q)}$ and $s = {rat(s)}$.",
             f"Let $s$ be the fraction who {A_}. Then $1 - s$ do not.", [eq(f"Rational({p.p},{p.q})*Rational({s.p},{s.q})+Rational({q.p},{q.q})*(1-Rational({s.p},{s.q}))", r)])


PARTS = [A, B, C, Dp, Ep, Fp, G, H]
