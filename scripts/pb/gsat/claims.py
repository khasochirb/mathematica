# -*- coding: utf-8 -*-
"""SAT · Evaluating Statistical Claims (English only).

Skill: read how a study was made and say what it may claim: random selection
from a population extends the result to that population, random assignment of
the treatment supports a claim about cause, and neither does the other's job.
What goes wrong: an association read as a cause, volunteers taken for a random
sample, a large sample trusted because it is large, counts compared where
rates are needed, a third variable or a missing control group overlooked.
Can do it: repairs a claim that says too much, measures an effect against a
control group, and shows with numbers how a mix of groups or missing answers
can make a difference on its own.

Intervals and margins of error belong to inference.py.
"""
from bank_kit import WHY, E, Part, Q, big, dec, plane, table

ENGLISH = True
UNIT, PREFIX = "evaluating-statistical-claims", "sat-cl"
TITLE = "Evaluating Statistical Claims"
BLURB = "Random selection and random assignment, observational studies and experiments, control groups, hidden variables, and how far a claim may go."
MASTERY = {
    "skill": "Decide from the way a study was made who its result is about and whether it can show a cause.",
    "mistakes": [
        "Reading an association as a cause when nobody was assigned at random.",
        "Extending a result to people who had no chance of being in the sample.",
        "Trusting a sample because it is large, even when people chose themselves.",
        "Comparing counts when the groups have different sizes.",
        "Giving the treatment credit for a change that also happened without it.",
    ],
    "canDo": "Repair a claim that says too much, measure an effect against a control group, and explain a difference that a hidden variable makes.",
}
WHY.update({
    "sample-not-population": "This is only the sample. A random sample tells you about everyone it was drawn from.",
    "too-far": "Some of these people had no chance of being in the sample.",
    "added-not-scaled": "Compare the groups by dividing, not by subtracting.",
    "upside-down": "The ratio is upside down.",
    "missed-one": "Check every item again. This count or list is not complete, or it has one too many.",
    "the-rest": "This is the other part, the one that was not asked for.",
    "no-control": "Some of this change happens without the treatment too. Compare with the other group.",
    "misread": "This number answers a different question. Read the last sentence again.",
    "one-step-short": "The working stops too early. Read the question again.",
    "counts-not-rates": "The groups have different sizes, so compare rates, not counts.",
    "edge-value": "Check what happens when the two values are equal.",
    "cause-from-observation": "The people were not assigned at random, so the study cannot show a cause.",
    "selection-for-assignment": "Selection decides who the result is about. Assignment decides if a cause can be shown.",
    "mix": "The two groups are different mixes of people. Look at each kind of person separately.",
    "missing-people": "Some of the people have been left out of the total.",
    "wrong-idea": "This does not follow from the way the study was made.",
    "wrong-way": "This is the opposite direction.",
    "arith": "There is a slip in the calculation.",
})


# --- helpers ---------------------------------------------------------------
def n_(v):
    v = Q(v)
    return ("-" if v < 0 else "") + (big(abs(v)) if v.q == 1 else dec(abs(v)))


def m(v):
    return f"${n_(v)}$"


def pc(v):
    return f"${n_(v)}\\%$"


def ws(*pairs, f=m):
    return [(f(p[0]), *p[1:]) for p in pairs]


def S_(v):
    v = Q(v)
    return f"Rational({v.p},{v.q})"


def eq(a, v):
    return f"Eq({a}, {S_(v)})"


def whole(*vs):
    for v in vs:
        assert Q(v).q == 1 and v > 0, ("not a whole number", v)


def tally(flags):
    """How many of the listed facts are true, added up one by one."""
    return "+".join("1" if f else "0" for f in flags)


def names(ls):
    return ls[0] if len(ls) == 1 else ", ".join(ls[:-1]) + " and " + ls[-1]


def dots(count, x, xl, yl):
    pts = [(v, i) for v, c in count.items() for i in range(1, c + 1)]
    return plane(x=x, y=(0, max(count.values()) + 1), points=pts, data=True, xStep=1, yStep=1, xLabel=xl, yLabel=yl)


# --- A ---------------------------------------------------------------------
A = Part("A", 1, "Who was asked?",
         "In a random sample, chance decides who is chosen. The result is about the group that the sample was drawn from.",
         "Say which people a sample can speak for.",
         "Ask who had a chance of being chosen.")


@A.kind("direct", 1, [
    (80, 640, 31000, "A city has $31\\,000$ school students. A computer picks $80$ names at random from the list of all $640$ students at one school, and these students are asked about their sleep.", "students"),
    (60, 210, 1150, "A school has $1150$ students, and $210$ of them are in grade 10. The names of all grade 10 students are put in a box, and $60$ names are drawn without looking. These students are asked about homework.", "students"),
    (90, 480, 2700, "A company has $2700$ workers, and $480$ of them work at night. A computer picks $90$ of the night workers at random, and they are asked about their health.", "workers")])
def _(n, N, B_, st, who):
    return E(f"{st} The result can be extended to a group of how many {who} at most?",
             m(N), ws((n, "sample-not-population"), (B_, "too-far"), (B_ - N, "the-rest", "These people had no chance of being chosen."), (N - n, "misread", "The people who were asked belong to the group too.")),
             f"The ${n}$ people were drawn at random from a group of ${N}$, so the result is about those ${N}$ {who}. The others had no chance of being chosen.",
             "From which list were the people drawn?", [eq(f"{B_}-{B_ - N}", N), f"{n} < {N}", f"{N} < {B_}"])


@A.kind("compare", 1, [
    ("a school wants to ask $50$ of its students", "student in the school", "Plan", [
        ("Draw $50$ names without looking from a box with all names", 1), ("Ask the first $50$ students at the gate", 0), ("Let a computer pick $50$ student numbers at random", 1), ("Ask all $50$ members of the math club", 0), ("Use the first $50$ answers to an online form", 0)]),
    ("a town wants to ask $200$ of its homes", "home in the town", "Plan", [
        ("Knock on doors in the streets near the town hall", 0), ("Let a computer pick $200$ homes at random from the full list", 1), ("Ask people to call if they want to take part", 0), ("Ask the $200$ newest homes", 0)]),
    ("a factory wants to test $30$ of the $900$ lamps it made today", "lamp", "Plan", [
        ("Number the lamps and let a computer pick $30$ numbers at random", 1), ("Test the last $30$ lamps made", 0), ("Mix $900$ cards, one for each lamp, and draw $30$ without looking", 1), ("Test $30$ lamps that look different", 0), ("Pick one of the first $30$ lamps at random, then take every 30th lamp after it", 1)])])
def _(st, unit, head, rows):
    a = sum(f for _, f in rows)
    good = [str(i + 1) for i, (_, f) in enumerate(rows) if f]
    return E(f"The table shows ways to take a sample: {st}.{table(['No.', head], [[m(i + 1), t] for i, (t, _) in enumerate(rows)])}How many of the plans give every {unit} the same chance of being chosen?",
             m(a), ws((len(rows) - a, "the-rest", "These are the plans that are not fair to everyone."), (len(rows), "wrong-idea", "In some plans, many had no chance at all."), (a + 1, "missed-one"), (a - 1, "missed-one"), (a + 2, "missed-one")),
             f"Only chance decides in plan{'s' if a > 1 else ''} {names([m(int(g)) for g in good])}. In the others, something other than chance decides.",
             "In each plan, ask what decides which ones are chosen.", [eq(tally(f for _, f in rows), a)])


@A.kind("explain", 1, [
    ("A town wants to know the mean number of books that its adults read in a year. It asks $300$ adults as they leave the public library.", "higher", "People who use a library usually read more than others."),
    ("A city wants to know the mean number of hours that its adults work in a week. It visits homes at noon on a weekday and asks the $400$ adults who open the door.", "lower", "Adults who are at home at noon on a weekday usually work fewer hours than others."),
    ("A country wants to know the mean distance that its adults cycle in a week. It asks $2000$ readers of a cycling magazine.", "higher", "People who read about cycling usually cycle more than others.")])
def _(st, a, why):
    b = "lower" if a == "higher" else "higher"
    return E(f"{st} Is the mean of this sample likely to be higher than, lower than or about equal to the mean for all adults?",
             a, [(b, "wrong-way"), ("about equal", "wrong-idea", "The people were not chosen at random, and they differ from other adults in exactly the thing that is measured."), ("impossible to say", "wrong-idea", "Think about what kind of people are asked here.")],
             f"{why} So the sample mean is likely to be {a}. A larger sample taken in the same way would not help.",
             "How are the people in this sample different from other adults?", None)


@A.kind("compare", 2, [("P", 18, "Q", 45), ("R", 16, "S", 24), ("K", 20, "L", 32)])
def _(p, n1, q, n2):
    a = Q(n2, n1)
    return E(f"A teacher draws one name at random from each class. Class {p} has ${n1}$ students and class {q} has ${n2}$. A student in class {p} is how many times as likely to be chosen as a student in class {q}?",
             m(a), [("$1$", "wrong-idea", "One name is drawn from each class, but the classes have different sizes."), (f"$\\frac{{{Q(n1, n2).p}}}{{{Q(n1, n2).q}}}$", "upside-down"), (m(n2 - n1), "added-not-scaled"), (m(a * 2), "arith")],
             f"The chances are $\\frac{{1}}{{{n1}}}$ and $\\frac{{1}}{{{n2}}}$. The ratio is $\\frac{{1}}{{{n1}}} \\div \\frac{{1}}{{{n2}}} = \\frac{{{n2}}}{{{n1}}} = {n_(a)}$. So this plan does not give every student the same chance.",
             "What is the chance for one student in each class?", [eq(f"Rational(1,{n1})/Rational(1,{n2})", a)])


@A.kind("figure", 2, [((20, 35, 30, 15), (56, 60, 64, 20)), ((25, 30, 25, 20), (50, 90, 60, 50)), ((20, 30, 25, 25), (40, 52, 42, 26))])
def _(t, c):
    n = sum(c)
    s = [Q(100 * x, n) for x in c]
    assert sum(t) == 100
    ag = ("$18$ to $29$", "$30$ to $44$", "$45$ to $64$", "$65$ and over")
    ov = [i for i in range(4) if s[i] > t[i]]
    a = len(ov)
    eqs = sum(s[i] == t[i] for i in range(4))
    return E(f"The table compares the adults of a town with a sample of ${n}$ of them.{table(['Age', 'Share of the town', 'People in the sample'], [[ag[i], pc(t[i]), m(c[i])] for i in range(4)])}How many age groups have a greater share of the sample than of the town?",
             m(a), ws((4, "counts-not-rates", "The last column shows people, not percents. Change them to percents first."), (4 - a, "the-rest"), (a + 1, "missed-one") if not eqs else (a + eqs, "edge-value"), (a - 1, "missed-one"), (a + 2, "missed-one")),
             f"In percent, the sample has {', '.join(m(x) for x in s)} from top to bottom. The town has {', '.join(m(x) for x in t)}. The share of the sample is greater in ${a}$ age group{'' if a == 1 else 's'}.",
             f"Write each number of people as a percent of ${n}$.",
             [eq("+".join(f"Piecewise((1, 100*Rational({c[i]},{n}) > {t[i]}), (0, True))" for i in range(4)), a)])


@A.kind("modelling", 2, [((240, 200, 160), 75, 2), ((300, 250, 350), 90, 2), ((420, 280, 300), 50, 1)])
def _(g, n, i):
    N = sum(g)
    a = Q(n * g[i], N)
    whole(*[Q(n * x, N) for x in g])
    return E(f"A school has ${g[0]}$ students in grade 10, ${g[1]}$ in grade 11 and ${g[2]}$ in grade 12. A sample of ${n}$ students must have the same shares of the three grades as the school. How many students must be drawn from grade {10 + i}?",
             m(a), ws((Q(n * g[i - 1], N), "misread", "This is the number for another grade."), (Q(n, 3), "wrong-idea", "The grades have different sizes, so equal numbers do not match the school.") if n % 3 == 0 else (Q(n * g[(i + 1) % 3], N), "misread", "This is the number for another grade."), (n - a, "the-rest", "This is the number for the other two grades together."), (Q(100 * g[i], N), "misread", "This is the percent of the school, not the number to draw.") if 100 * g[i] % N == 0 else (a + 2, "arith"), (a + 2, "arith")),
             f"Grade {10 + i} is $\\frac{{{g[i]}}}{{{N}}}$ of the school. The same share of the sample is $\\frac{{{g[i]}}}{{{N}}} \\cdot {n} = {a}$.",
             "What part of the whole school is in this grade?", [eq(f"Rational({a},{n})", Q(g[i], N)), eq(f"Rational({g[i]},{'+'.join(map(str, g))})*{n}", a)])


# --- B ---------------------------------------------------------------------
B = Part("B", 1, "Observation or experiment?",
         "In an experiment the researcher decides who gets the treatment. In an observational study the researcher only records what people already do.",
         "Tell an experiment from an observational study, and random selection from random assignment.",
         "Ask two questions: who was chosen at random, and who decided the groups?")


@B.kind("compare", 1, [
    [("Record how much coffee people drink and how well they sleep", 0), ("Give half of the plants a new plant food and measure all of them", 1), ("Compare the grades of students who have a pet with the others", 0), ("Toss a coin to decide if a patient gets medicine P or Q", 1), ("Ask drivers about the age of their car", 0)],
    [("Let a computer decide which students study with music and which in silence", 1), ("Look at old hospital records of smokers and others", 0), ("Paint half of the bus stops green and count the litter at all of them", 1), ("Give every second visitor of a website a new page design", 1), ("Count birds in parks with a lake and without a lake", 0)],
    [("Ask people if they walk to work and measure their weight", 0), ("Compare towns with a swimming pool with towns without one", 0), ("Put new lights in $20$ of $40$ classrooms and test the students in all of them", 1), ("Follow $500$ children who chose to play football", 0)]])
def _(rows):
    a = sum(f for _, f in rows)
    good = [m(i + 1) for i, (_, f) in enumerate(rows) if f]
    return E(f"The table describes some studies.{table(['No.', 'What the researcher does'], [[m(i + 1), t] for i, (t, _) in enumerate(rows)])}How many of these studies are experiments?",
             m(a), ws((len(rows) - a, "the-rest", "These are the observational studies."), (len(rows), "wrong-idea", "In some of them the researcher only records or asks."), (a + 1, "missed-one"), (a - 1, "missed-one"), (0, "missed-one")),
             f"In stud{'ies' if a > 1 else 'y'} {names(good)} the researcher gives a treatment to some and not to others. In the rest the researcher only looks at what is already there.",
             "Does the researcher change something, or only watch and ask?", [eq(tally(f for _, f in rows), a)])


@B.kind("direct", 1, [
    ([(1, 0), (0, 1), (1, 1), (0, 0), (1, 0)], "s", "a result that can be extended to all adults in the city"),
    ([(0, 1), (1, 0), (0, 0), (1, 1), (0, 1)], "a", "a claim about cause, at least for the people in the study"),
    ([(1, 1), (0, 1), (1, 0), (1, 1), (0, 0)], "b", "a claim about cause for all adults in the city")])
def _(rows, ask, what):
    L = "PQRST"
    test = {"s": lambda r: r[0], "a": lambda r: r[1], "b": lambda r: r[0] and r[1]}
    pick = lambda k: [L[i] for i, r in enumerate(rows) if test[k](r)]
    j = lambda xs: ", ".join(xs)
    ok = pick(ask)
    yn = ("no", "yes")
    why = {"s": "Only random selection from the city extends the result to the city.", "a": "Only random assignment supports a claim about cause. Selection is not needed for the people in the study.", "b": "Random assignment is needed for the cause, and random selection from the city is needed for all adults."}[ask]
    wrong = {"s": [("a", "selection-for-assignment"), ("b", "wrong-idea", "Random assignment is not needed to extend a result.")],
             "a": [("s", "selection-for-assignment"), ("b", "wrong-idea", "Random selection is not needed for a claim about the people in the study.")],
             "b": [("s", "selection-for-assignment", "Random selection alone does not show a cause."), ("a", "too-far", "Random assignment alone does not extend the result to the city.")]}[ask]
    return E(f"Five studies were done with adults in one city.{table(['Study', 'Selected at random from the city', 'Assigned to groups at random'], [[L[i], yn[r[0]], yn[r[1]]] for i, r in enumerate(rows)])}Write the letters of all studies that support {what}.",
             j(ok), [*[(j(pick(k)), *t) for k, *t in wrong], (j([L[i] for i, r in enumerate(rows) if r[0] or r[1]]), "wrong-idea", "One yes is not always the right one. Check what each column gives you."), (j([L[i] for i in range(5) if L[i] not in ok]), "the-rest")],
             f"{why} That gives {names(ok)}.",
             "Selection tells you who the result is about. Assignment tells you about cause.",
             [f"Eq({r[0] if ask == 's' else r[1] if ask == 'a' else f'{r[0]}*{r[1]}'}, {int(L[i] in ok)})" for i, r in enumerate(rows)])


@B.kind("compare", 2, [
    (60, [("Toss a coin for each person", 1), ("The first $30$ to arrive get the new drink", 0), ("People say which drink they want", 0), ("A computer mixes the names, and the first $30$ get the new drink", 1)]),
    (80, [("People over $40$ years old get the new drink", 0), ("Each person draws a card without looking from $40$ red and $40$ blue ones, and red means the new drink", 1), ("The researcher picks the $40$ healthiest people", 0), ("People choose a group together with their friends", 0), ("People who come on Monday get the new drink", 0)]),
    (90, [("Each person rolls a die, and an even number means the new drink", 1), ("Draw $45$ of the $90$ names from a box without looking, and these people get the new drink", 1), ("People who ask first get the new drink", 0), ("A computer gives each person the new or the old drink by chance", 1), ("Men get the new drink and women get the old one", 0)])])
def _(n, rows):
    a = sum(f for _, f in rows)
    good = [m(i + 1) for i, (_, f) in enumerate(rows) if f]
    return E(f"${n}$ volunteers will test a new sports drink against an old one. The table shows ways to make the two groups.{table(['No.', 'Way'], [[m(i + 1), t] for i, (t, _) in enumerate(rows)])}How many of these ways are random assignment?",
             m(a), ws((len(rows) - a, "the-rest", "In these ways something other than chance makes the groups."), (0, "wrong-idea", "The people are volunteers, but the groups can still be made at random."), (a + 1, "missed-one"), (len(rows), "wrong-idea"), (a + 2, "missed-one")),
             f"Chance alone makes the groups in way{'s' if a > 1 else ''} {names(good)}. In the others, the groups may differ from the start, for example in age or in interest.",
             "Could you know a person's group from something about that person?", [eq(tally(f for _, f in rows), a)])


@B.kind("open", 2, [
    ("assignment", "She picks $200$ students at random from the district, and each student decides whether to use the app. The users score higher.", "The students were selected at random, but they chose their own group.", ("selection", "both", "neither")),
    ("selection", "She takes $90$ students who offered to help. A coin decides who uses the app. The users score higher.", "The groups were made at random, but the students offered to take part, so they do not stand for the district.", ("assignment", "both", "neither")),
    ("both", "She asks the students who follow her website if they use the app and what they scored. The users score higher.", "The students were not selected at random from the district, and they chose for themselves whether to use the app.", ("selection", "assignment", "neither"))])
def _(a, st, why, w):
    sel, asg = {"assignment": (1, 0), "selection": (0, 1), "both": (0, 0)}[a]  # what the story did at random
    tell = {"selection": "Random selection is what extends a result to the district. Check if it was done.", "assignment": "Random assignment is what supports a claim about cause. Check if it was done.", "both": "One of the two steps was done at random.", "neither": "As it is, the study does not support the whole claim."}
    return E(f"A teacher wants to claim that a new app causes higher scores for all students in her district. {st} Which random step is missing: selection, assignment, both or neither?",
             a, [(x, "selection-for-assignment" if x in ("selection", "assignment") else "wrong-idea", "One missing step is not all. Look at the other one too." if a == "both" and x != "neither" else tell[x]) for x in w],
             f"{why} So {'both steps are' if a == 'both' else 'random ' + a + ' is'} missing.",
             "How did the students get into the study? How did they get into the groups?",
             [eq(f"(1-{sel})+(1-{asg})", 2 if a == "both" else 1), f"Eq({sel}, {int(a == 'assignment')})"])


# --- C ---------------------------------------------------------------------
C = Part("C", 2, "How far may the claim go?",
         "“Is linked with” is safe for any study. “Causes” needs random assignment. “All” needs a random sample of all.",
         "Match a claim to what the study supports, and repair claims that say too much.",
         "Check the verb of the claim first, then the group of people it names.")


@C.kind("multi-step", 2, [
    ("A random sample of $300$ adults in a city was asked about walking, and their blood pressure was measured. Those who walked more had lower blood pressure on average.",
     [("Among adults in this city, more walking is linked with lower blood pressure.", (0, 1, 0)), ("Walking more lowers the blood pressure of adults in this city.", (1, 1, 0)), ("Among all adults in the country, more walking is linked with lower blood pressure.", (0, 2, 0)), ("In the sample, people who walked more had lower blood pressure on average.", (0, 0, 0))],
     "The sample was random, so the link holds for the city, but not for the country. Nobody was assigned to walk, so no cause is shown.", (1, 0)),
    ("$80$ volunteers were assigned at random to a memory exercise or to no exercise. The exercise group had a higher mean score on a memory test.",
     [("In this study, the exercise caused a higher mean score.", (1, 0, 0)), ("The exercise improves memory for all adults.", (1, 2, 0)), ("Everyone who did the exercise scored higher than everyone who did not.", (0, 0, 1)), ("In this study, the exercise group had the higher mean.", (0, 0, 0)), ("The volunteers stand for all adults because the groups were random.", (0, 2, 0))],
     "Random assignment supports a cause for the people in the study. They were volunteers, so it is not about all adults. A higher mean says nothing about every single person.", (0, 1)),
    ("$120$ students were chosen at random from a university, then assigned at random to method P or method Q. The mean score was higher with P.",
     [("Method P gives higher mean scores at every university.", (1, 2, 0)), ("For students at this university, method P causes a higher mean score than Q.", (1, 1, 0)), ("Every student at this university learns better with method P.", (1, 1, 1)), ("Method P is linked with higher scores, but no cause can be claimed.", (0, 1, 1))],
     "Selection from the university extends the result to its students, and random assignment supports the cause. It is about the mean, not about every student, and not about other universities.", (1, 1))])
def _(st, needs, why, has):
    # a statement needs (assignment for a cause, scope: 0 the study, 1 the sampled group, 2 beyond it, 1 if it is about each person or denies a result)
    sel, asg = has
    rows = [(t, int(c <= asg and sc <= sel and not each)) for t, (c, sc, each) in needs]
    ok = [str(i + 1) for i, (_, f) in enumerate(rows) if f]
    no = [str(i + 1) for i, (_, f) in enumerate(rows) if not f]
    f = lambda xs: "$" + ",\\ ".join(sorted(xs)) + "$"
    k = len(rows)
    return E(f"{st}{table(['No.', 'Statement'], [[m(i + 1), t] for i, (t, _) in enumerate(rows)])}Write the numbers of all statements that the study supports.",
             f(ok), [(f([*ok, no[0]]), "wrong-idea", "One of these statements says too much. Check its verb and its group of people."), (f([ok[0], no[-1]]) if len(ok) > 1 else f([no[-1]]), "missed-one"), (f([str(i + 1) for i in range(k)]), "wrong-idea", "Some of the statements say more than the study shows."), (f(no), "the-rest", "These are the statements that are not supported.")],
             why, "For each statement ask: does it speak about cause, and about which people?",
             [f"{'' if f else 'Not'}(And({c} <= {asg}, {sc} <= {sel}, {each} < 1))" for (_, f), (_, (c, sc, each)) in zip(rows, needs)])


@C.kind("explain", 2, [
    ("An observational study uses a random sample.", "sometimes", "Some observational studies draw their people at random and some do not. The two ideas are separate."),
    ("When people choose their own group, a difference between the groups proves that the treatment caused it.", "never", "People who choose differently may also differ in other ways, so the treatment is not the only possible reason."),
    ("When a random sample is drawn from all students of a school, it is reasonable to extend its result to all students of that school.", "always", "That is exactly the group that the sample was drawn from.")])
def _(st, a, why):
    tell = {"always": "Try to find one study where this is false.", "sometimes": "Think about what the design allows. The answer is the same for every such study.", "never": "Try to find one study where this is true."}
    if a == "sometimes":
        tell["sometimes"] = ""
    return E(f"Is this statement always, sometimes or never true? “{st}”",
             a, [(x, "wrong-idea", tell[x]) for x in ("always", "sometimes", "never") if x != a] + [("true only for large samples", "wrong-idea", "The size of the sample does not decide this.")],
             f"This is {a} true. {why}", "Think of two different studies and test the statement on both.", None)


@C.kind("multi-step", 2, [
    (3200, 400, 120, "A company has $3200$ workers. $400$ of them offer to test a new chair. $120$ of these $400$ are drawn at random, and a computer assigns them at random to the new chair or the old one. Back pain is lower with the new chair.", "workers", "the new chair causes less back pain"),
    (1500, 260, 80, "A college has $1500$ students. $260$ of them sign up to test a note-taking method. $80$ of these $260$ are drawn at random and assigned at random to the new method or the old one. Scores are higher with the new method.", "students", "the new method causes higher scores"),
    (9000, 750, 150, "A town has $9000$ adults, and $750$ of them are members of a sports club. $150$ members are drawn at random and assigned at random to two warm-ups. There are fewer injuries with the new warm-up.", "adults", "the new warm-up causes fewer injuries")])
def _(N, k, n, st, who, cl):
    return E(f"{st} The claim “{cl}” can be made about a group of how many {who} at most?",
             m(k), ws((N, "too-far", "Most of these people had no chance of being drawn."), (n, "sample-not-population"), (Q(n, 2), "sample-not-population", "This is only one of the two groups in the study."), (N - k, "the-rest", "These people had no chance of being drawn.")),
             f"Random assignment supports the claim about cause. The ${n}$ {who} were drawn at random from ${k}$, so the claim is about those ${k}$, not about all ${N}$.",
             "Assignment gives the cause. For whom? Look at the group the names were drawn from.", [f"{n} < {k}", f"{k} < {N}", eq(f"{N}-{N - k}", k)])


@C.kind("compare", 2, [(12, 5), (20, 8), (9, -3)])
def _(d1, d2):
    a = d1 - d2
    say = f"${d2}$ points higher" if d2 > 0 else f"${-d2}$ points lower"
    return E(f"In study 1, students decided for themselves whether to take a course, and those who took it scored ${d1}$ points higher on average. In study 2, at the same school, students were assigned at random, and those who took the course scored {say} on average. About how many points of the difference in study 1 come from other differences between the two groups, not from the course?",
             m(a), ws((d2 if d2 > 0 else -d2, "misread", "This is the size of the effect of the course itself."), (d1, "cause-from-observation", "This gives no part of the difference to the course, but study 2 measured its effect." ), (d1 + d2, "wrong-way", "Check the sign. The effect of the course must be taken away from the difference."), (Q(d1 + d2, 2), "wrong-idea", "The mean of the two studies has no meaning here."), f=m),
             f"With random assignment the groups are alike, so study 2 shows the effect of the course: ${d2}$ points. The rest of the difference in study 1 is ${d1} - {'(' + str(d2) + ')' if d2 < 0 else d2} = {a}$ points.",
             "Which study shows the effect of the course alone?", [eq(f"{d2}+{a}", d1)])


@C.kind("find-the-mistake", 2, [
    ("$60$ members of a swimming club were drawn at random from all its members and assigned at random to two warm-ups. With warm-up A the mean time was better. A poster says: “Warm-up A helps all swimmers.”", "members of the club", ["swimmers of the same age", "the $60$ people in the study", "everyone who does sport"], "The $60$ people were drawn at random from the members of the club, so the claim is about the members of the club."),
    ("$90$ adults with back pain answered an advertisement in a city. A coin decided who did daily exercises, and that group had less pain. A newspaper says: “The exercises help all adults with back pain.”", "the $90$ people in the study", ["adults with back pain", "adults in the city", "people who read advertisements"], "The $90$ people offered to take part. They are not a random sample of any larger group, so the claim is only about them."),
    ("$70$ students were drawn at random from grade 11 of a school and assigned at random to two kinds of notes. Colored notes gave a higher mean score. The school says: “Colored notes help all our students.”", "grade 11 students at the school", ["students at the school", "the $70$ people in the study", "teenagers"], "The $70$ students were drawn at random from grade 11 of this school, so the claim is about grade 11 students at the school.")])
def _(st, a, w, why):
    msg = {True: "The people were drawn at random from a larger group, so the claim can go further than the study.", False: "Some of these people had no chance of being in the study."}
    return E(f"{st} The claim says too much. What is the largest group of people that it can be about?",
             a, [(x, "sample-not-population" if "in the study" in x else "too-far", msg["in the study" in x]) for x in w],
             why, "How did the people get into the study?", None)


# --- D ---------------------------------------------------------------------
D = Part("D", 2, "Compared with what?",
         "A control group shows what happens without the treatment. The effect is the difference between the groups.",
         "Measure an effect by comparing with a control group.",
         "Find what would have happened without the treatment, then compare.")


@D.kind("modelling", 2, [(60, 51, 48, 36, "syrup", "a cold"), (80, 60, 50, 30, "tea", "a cough"), (120, 90, 40, 22, "spray", "a sore throat")])
def _(n1, k1, n2, k2, what, ill):
    exp = Q(k2 * n1, n2)
    a = k1 - exp
    whole(exp, a)
    return E(f"People with {ill} were assigned at random to two groups. ${n1}$ people got a new {what}, and ${k1}$ of them were well the next week. ${n2}$ people got no {what}, and ${k2}$ of them were well. About how many of the ${k1}$ people got well because of the {what}?",
             m(a), ws((k1 - k2, "counts-not-rates"), (exp, "one-step-short", f"This is how many of the ${n1}$ would get well without the {what}."), (k1, "no-control", f"Many people got well without the {what} too."), (Q(100 * k1, n1) - Q(100 * k2, n2), "misread", "This is a difference in percent. The question asks for a number of people.")),
             f"Without the {what}, $\\frac{{{k2}}}{{{n2}}} = {n_(Q(100 * k2, n2))}\\%$ got well. In a group of ${n1}$ that is ${n_(exp)}$ people. So ${k1} - {n_(exp)} = {n_(a)}$ people got well because of the {what}.",
             f"How many of the ${n1}$ people would get well without the {what}?", [eq(f"{k1}-Rational({k2},{n2})*{n1}", a)])


@D.kind("figure", 2, [((50, 75), (55, 65), "reading program", (40, 80)), ((40, 70), (35, 40), "new textbook", (30, 75)), ((60, 65), (65, 60), "homework club", (50, 70))])
def _(a_, b_, what, y):
    da, db = a_[1] - a_[0], b_[1] - b_[0]
    a = da - db
    return E(f"Students were assigned at random to groups A and B. Group A had a {what} between test $1$ and test $2$, and group B did not. The graph shows the mean scores. About how many points of the mean of group A at test $2$ are due to the {what}?",
             m(a), ws((da, "no-control", f"Group B changed too, without the {what}. Use its change for comparison."), (a_[1] - b_[1], "one-step-short", "The groups did not start at the same score. Compare the changes, not the final scores."), (da + db, "wrong-way", "The change of group B must be subtracted."), (abs(db), "misread", "This is the change of group B."), (a + 10, "arith")),
             f"Group A changed by ${a_[1]} - {a_[0]} = {da}$ and group B by ${b_[1]} - {b_[0]} = {db}$. The effect is ${da} - {'(' + str(db) + ')' if db < 0 else db} = {a}$ points.",
             f"How would group A have changed without the {what}? Look at group B.", [eq(f"({a_[1]}-{a_[0]})-({b_[1]}-{b_[0]})", a)],
             fig=plane(x=(0, 3), y=y, paths=[[(1, a_[0]), (2, a_[1])], [(1, b_[0]), (2, b_[1])]], points=[(1, a_[0]), (2, a_[1], "A"), (1, b_[0]), (2, b_[1], "B")], data=True, xStep=1, yStep=5, xLabel="Test", yLabel="Mean score"))


@D.kind("figure", 2, [({11: 1, 13: 2, 14: 1, 15: 3, 16: 4, 17: 3, 19: 2}, 14, (9, 21)), ({6: 2, 7: 1, 8: 3, 9: 5, 10: 4, 12: 1}, 8, (4, 14)), ({20: 1, 21: 1, 22: 2, 23: 2, 24: 4, 25: 5, 27: 3}, 23, (18, 29))])
def _(c, mu, x):
    n = sum(c.values())
    a = sum(k for v, k in c.items() if v <= mu)
    lt = sum(k for v, k in c.items() if v < mu)
    mean = Q(sum(v * k for v, k in c.items()), n)
    assert mean > mu and lt < a
    return E(f"The dot plot shows the scores of students who used an app. The students who did not use it had a mean score of ${mu}$. An advertisement says: “Every student with the app scores higher than the mean of the others.” How many students in the dot plot show that this is false?",
             m(a), ws((lt, "edge-value", f"A score of exactly ${mu}$ is not higher than ${mu}$."), (n - a, "the-rest", "These students agree with the advertisement."), (c[mu], "misread", f"This is only the number of students with exactly ${mu}$."), (sum(1 for v in c if v <= mu), "misread", "The columns were counted, not the dots."), (0, "wrong-idea", "A higher mean for the app group does not mean that every student is higher.")),
             f"A student shows that it is false with a score of ${mu}$ or less. There are ${' + '.join(str(k) for v, k in sorted(c.items()) if v <= mu)} = {a}$ such students. The app group has a higher mean, but that is not true for every student.",
             f"Does a score of exactly ${mu}$ agree with the advertisement?", [eq("+".join(f"{k}*Piecewise((1, {v} <= {mu}), (0, True))" for v, k in c.items()), a)],
             fig=dots(c, x, "Score", "Students"))


@D.kind("modelling", 2, [("doubles the risk", 2, 4, 5000), ("raises the risk by $50\\%$", 4, 6, 2500), ("triples the risk", 5, 15, 1200)])
def _(say, r0, r1, N):
    head = say.split(" by ")
    head = f"{head[0]} of a stomach ache" + (f" by {head[1]}" if len(head) > 1 else "")
    a = Q((r1 - r0) * N, 1000)
    whole(a)
    assert "doubles" not in say or r1 == 2 * r0
    return E(f"A headline says: “New snack {head}!” In the experiment, ${r0}$ in $1000$ people without the snack had a stomach ache, and ${r1}$ in $1000$ with it. If ${N}$ people eat the snack, about how many extra cases does it cause?",
             m(a), ws((Q(r1 * N, 1000), "no-control", "Some of these people would have a stomach ache without the snack."), (Q(r0 * N, 1000), "misread", "These cases happen without the snack too.") if Q(r0 * N, 1000) != a else (r1 - r0, "one-step-short", "This is for $1000$ people."), (Q(N, 2), "wrong-idea", "Look at the experiment: the risk itself is very small, with the snack or without it."), (r1 - r0, "one-step-short", "This is for $1000$ people."), (a * 10, "arith")),
             f"The snack adds ${r1} - {r0} = {r1 - r0}$ cases in every $1000$ people. For ${N}$ people: $\\frac{{{r1 - r0}}}{{1000}} \\cdot {N} = {a}$. The headline is true, but the number is small.",
             "How many extra cases are there in every $1000$ people?", [eq(f"Rational({r1},1000)*{N}-Rational({r0},1000)*{N}", a)])


# --- E ---------------------------------------------------------------------
E_ = Part("E", 2, "Another reason for the difference",
          "Two groups can differ in more than one way. Compare people who are alike in the other ways.",
          "Find a difference that comes from group sizes, missing people or a third variable.",
          "Turn counts into rates, and compare inside each kind of person.")


@E_.kind("find-the-mistake", 2, [(30, 300, 10, 40), (24, 400, 12, 50), (45, 300, 15, 50)])
def _(k1, n1, k2, n2):
    r1, r2 = Q(k1, n1), Q(k2, n2)
    a = r2 / r1
    return E(f"On one day ${k1 + k2}$ students were late: ${k1}$ who come by bus and ${k2}$ who walk. A teacher says: “Most late students come by bus, so students who come by bus are more likely to be late.” In fact ${n1}$ students come by bus and only ${n2}$ walk. A student who walks was how many times as likely to be late as a student who comes by bus?",
             m(a), [(m(Q(k1, k2)), "counts-not-rates"), (f"$\\frac{{{(1 / a).p}}}{{{(1 / a).q}}}$", "upside-down"), (m(100 * (r2 - r1)), "added-not-scaled"), (m(Q(n1, n2)), "misread", "This compares the sizes of the two groups.")],
             f"Late by bus: $\\frac{{{k1}}}{{{n1}}} = {n_(100 * r1)}\\%$. Late on foot: $\\frac{{{k2}}}{{{n2}}} = {n_(100 * r2)}\\%$. The ratio is ${n_(100 * r2)} \\div {n_(100 * r1)} = {n_(a)}$, so the teacher is wrong.",
             "What part of each group was late?", [eq(f"Rational({k2},{n2})/Rational({k1},{n1})", a)])


@E_.kind("reverse", 2, [(200, 80, 72, "a driving course"), (150, 90, 81, "a language course"), (250, 100, 95, "a coding course")])
def _(n, f, k, what):
    a, ad = Q(100 * k, n), Q(100 * k, f)
    return E(f"${n}$ people started {what}. Only ${f}$ stayed to the end and took the test, and ${k}$ of them passed. The advertisement says: “${n_(ad)}\\%$ of our students pass!” What percent of the people who started the course passed the test?",
             pc(a), ws((ad, "missing-people", "This leaves out the people who stopped the course."), (Q(100 * f, n), "misread", "This is the percent who stayed to the end."), (100 - a, "the-rest"), (100 - ad, "the-rest", "This is the percent of those who took the test and did not pass."), f=pc),
             f"The whole group is ${n}$ people, not ${f}$: $\\frac{{{k}}}{{{n}}} = {n_(a)}\\%$.",
             "Who is missing from the percent in the advertisement?", [eq(f"100*Rational({k},{n})", a), eq(f"Rational({f},{n})*{S_(ad)}", a)])


@E_.kind("figure", 2, [("dud", (1,)), ("ddd", ()), ("uud", (1,))])
def _(dirs, _x):
    base = [(16, 20), (18, 45), (21, 70)]
    pts = []
    for (x0, y0), d in zip(base, dirs):
        ys = [y0, y0 + 5, y0 + 10, y0 + 15]
        pts += list(zip(range(x0, x0 + 4), ys if d == "u" else ys[::-1]))
    a = dirs.count("u")
    cl = [pts[4 * i:4 * i + 4] for i in range(3)]
    ages = [n for n, d in zip((6, 8, 10), dirs) if d == "u"]
    fig = plane(x=(14, 26), y=(10, 95), points=pts, data=True, xStep=1, yStep=5, xLabel="Foot length (cm)", yLabel="Reading score")
    tail = f"the reading score goes up with the foot length only for age{'s' if a > 1 else ''} {names([m(x) for x in ages])}" if ages else "the points go down in every group"
    return E("Each point shows a child's foot length and reading score. The four lowest points are children of age $6$, the four in the middle are of age $8$, and the four highest are of age $10$. In how many of the three age groups does the reading score go up when the foot length goes up?",
             m(a), ws((3, "mix", "The points go up over all children because older children have longer feet and read better. Look inside each age."), (3 - a if 3 - a != 3 else 1, "the-rest" if a else "missed-one"), (a + 1 if a + 1 < 3 else 0, "missed-one"), (0, "missed-one"), (2, "missed-one")),
             f"Look at the four points of each age: {tail}. The answer is ${a}$. Over all children the points go up because of age: older children have longer feet and read better.",
             "Cover the points of the other ages and look at one age at a time.",
             [eq("+".join(f"Piecewise((1, {c[3][1]}-{c[0][1]} > 0), (0, True))" for c in cl), a)], fig=fig)


@E_.kind("multi-step", 3, [((36, 40, 17, 20), (12, 20, 44, 80), 5), ((45, 50, 16, 20), (21, 30, 48, 80), 10), ((64, 80, 16, 20), (8, 20, 32, 80), 0)])
def _(y1, y2, a):
    rate = lambda k, n: Q(100 * k, n)
    r = [rate(y1[0], y1[1]), rate(y1[2], y1[3]), rate(y2[0], y2[1]), rate(y2[2], y2[3])]
    assert r[0] - r[1] == r[2] - r[3] == a
    all_ = rate(y1[0] + y2[0], y1[1] + y2[1]) - rate(y1[2] + y2[2], y1[3] + y2[3])
    tb = table(["", "Went to the club", "Did not go"], [["Grade 12", f"${y1[0]}$ of ${y1[1]}$", f"${y1[2]}$ of ${y1[3]}$"], ["Grade 9", f"${y2[0]}$ of ${y2[1]}$", f"${y2[2]}$ of ${y2[3]}$"]])
    return E(f"The table shows how many students passed a test, among those who went to a study club and those who did not.{tb}Compare only students of the same grade. In each grade, take the pass rate of those who went to the club minus the pass rate of those who did not. The result is the same in both grades. What is it, in percentage points?",
             m(a), ws((all_, "mix", "The two grades were put together. A greater share of the club students are in grade 12, and grade 12 students pass more often."), (r[0] - r[2], "wrong-way", "This compares the two grades, not the club with the others."), (y1[0] - y1[2], "counts-not-rates"), (r[1] - r[3] + 2 * a + 5, "arith"), (2 * a + 1, "arith")),
             f"Grade 12: ${n_(r[0])}\\%$ and ${n_(r[1])}\\%$. Grade 9: ${n_(r[2])}\\%$ and ${n_(r[3])}\\%$. In each grade the difference is ${a}$ points. All students together give a difference of ${n_(all_)}$ points, because a greater share of the club students are in grade 12.",
             "Find four pass rates, one for each cell of the table.", [eq(f"100*Rational({y1[0]},{y1[1]})-100*Rational({y1[2]},{y1[3]})", a), eq(f"100*Rational({y2[0]},{y2[1]})-100*Rational({y2[2]},{y2[3]})", a)])


# --- F ---------------------------------------------------------------------
G = Part("F", 3, "Behind the numbers",
         "Find what the numbers of a study can hide: a different mix of people, missing answers, people who left their group.",
         "Work out how much of a result comes from the way the study was done.",
         "Write down who is in each group and count everyone.")


@G.kind("reverse", 3, [(80, 60, 30, Q(3, 2), "$1.5$ times", "used a new skin cream", "the cream"), (90, 75, 15, 3, "$3$ times", "slept on a new pillow", "the pillow"), (200, 150, 30, Q(5, 2), "$2.5$ times", "followed a new diet", "the diet")])
def _(n1, n2, k2, r, say, did, what):
    a = r * Q(k2, n2) * n1
    whole(a)
    return E(f"In an experiment ${n1}$ people {did} and ${n2}$ people did not. In the second group ${k2}$ people got better. A report says that the rate of getting better was {say} as high with {what} as without it. How many of the ${n1}$ people got better?",
             m(a), ws((r * k2, "counts-not-rates", "The groups have different sizes. Multiply the rate, not the number of people."), (Q(k2 * n1, n2), "one-step-short", f"This would be the number if {what} did nothing."), (n1 - a, "the-rest"), (100 * r * Q(k2, n2), "misread", "This is the rate in percent. The question asks for people."), (a + 5, "arith")),
             f"Without {what} the rate is $\\frac{{{k2}}}{{{n2}}} = {n_(Q(100 * k2, n2))}\\%$. With it the rate is ${n_(r)} \\cdot {n_(Q(100 * k2, n2))} = {n_(100 * r * Q(k2, n2))}\\%$, and ${n_(100 * r * Q(k2, n2))}\\%$ of ${n1}$ is ${a}$.",
             "Find the rate in the second group first.", [eq(f"Rational({a},{n1})/Rational({k2},{n2})", r)])


@G.kind("multi-step", 3, [(80, 50, (90, 10), (30, 70)), (60, 20, (75, 25), (25, 75)), (90, 40, (20, 80), (60, 40))])
def _(p, q, g1, g2):
    r1, r2 = Q(p * g1[0] + q * g1[1], 100), Q(p * g2[0] + q * g2[1], 100)
    assert sum(g1) == sum(g2) == 100
    up = r1 > r2
    a = abs(r1 - r2)
    tb = table(["", "Pass rate", "App users", "Others"], [["Has a tutor", pc(p), m(g1[0]), m(g2[0])], ["No tutor", pc(q), m(g1[1]), m(g2[1])]])
    return E(f"An app has no effect on a test. The pass rate depends only on whether a student has a tutor.{tb}The last two columns show numbers of students. By how many percentage points is the pass rate of all app users {'higher' if up else 'lower'} than the pass rate of the others?",
             m(a), ws((0, "mix", "The app does nothing, but the two groups are different mixes of students, so the overall rates differ."), (p - q, "misread", "This compares students with and without a tutor."), (abs(g1[0] - g2[0]), "one-step-short", "This is the difference in the number of students with a tutor."), (max(r1, r2), "one-step-short", "This is one of the two pass rates."), (min(r1, r2), "one-step-short", "This is one of the two pass rates.")),
             f"App users: $\\frac{{{g1[0]} \\cdot {p} + {g1[1]} \\cdot {q}}}{{100}} = {n_(r1)}\\%$. Others: $\\frac{{{g2[0]} \\cdot {p} + {g2[1]} \\cdot {q}}}{{100}} = {n_(r2)}\\%$. The difference is ${n_(a)}$ points, and all of it comes from the tutors.",
             "How many of the $100$ students in each column pass?", [eq(f"Abs(({g1[0]}*{p}+{g1[1]}*{q})-({g2[0]}*{p}+{g2[1]}*{q}))/100", a)])


@G.kind("multi-step", 3, [(800, 240, 168, 0), (500, 300, 180, 1), (400, 260, 160, 0)])
def _(n, r, y, up):
    lo, hi = Q(100 * y, n), Q(100 * (y + n - r), n)
    a, b = (hi, lo) if up else (lo, hi)
    return E(f"A hospital sends a form to ${n}$ patients chosen at random. Only ${r}$ of them answer, and ${y}$ of these are happy with their care. Among all ${n}$ patients, what is the {'greatest' if up else 'least'} possible percent who are happy with their care?",
             pc(a), ws((b, "wrong-way", f"This is the {'least' if up else 'greatest'} possible percent."), *([(Q(100 * y, r), "missing-people", "This is the percent among those who answered. The others may think differently.")] if (100 * y) % r == 0 else []), (Q(100 * r, n), "misread", "This is the percent of patients who answered."), (100 - a, "the-rest"), f=pc),
             (f"The percent is greatest if all ${n - r}$ patients who did not answer are happy: $\\frac{{{y} + {n - r}}}{{{n}}} = {n_(a)}\\%$." if up else f"The percent is least if none of the ${n - r}$ patients who did not answer is happy: $\\frac{{{y}}}{{{n}}} = {n_(a)}\\%$."),
             "What do you know about the patients who did not answer?", [eq(f"100*Rational({y}{f'+{n}-{r}' if up else ''},{n})", a)])


@G.kind("multi-step", 4, [(120, 40, 60, 6), (100, 20, 56, 4), (150, 30, 84, 6)])
def _(n, s, k1, k2):
    a = Q(100 * (k1 + k2), n)
    t = Q(100 * k1, n - s)
    return E(f"${2 * n}$ office workers with back pain are assigned at random to standing desks or normal desks, ${n}$ to each. In the first group ${s}$ workers soon go back to a normal desk. Later ${k1}$ of the other ${n - s}$ have less pain, and so do ${k2}$ of the ${s}$ who went back. To keep the two groups random, everyone must be counted in the group they were assigned to. What percent of the standing desk group has less pain?",
             pc(a), ws((t, "missing-people", "This leaves out the workers who went back. They may be the ones with more pain, and then the group is no longer random."), (Q(100 * k1, n), "missing-people", "The workers who went back and have less pain must be counted too."), (Q(100 * k2, s), "misread", "This is only for the workers who went back."), (100 - a, "the-rest"), f=pc),
             f"All ${n}$ assigned workers are counted: $\\frac{{{k1} + {k2}}}{{{n}}} = {n_(a)}\\%$. Without the ${s}$ who went back, the rate would be ${n_(t)}\\%$, but the workers who stay are no longer a random group.",
             f"How many workers were assigned to this group at the start?", [eq(f"100*Rational({k1}+{k2},{n})", a)])


# --- Challenge -------------------------------------------------------------
Z = Part("Challenge", 3, "Challenge",
         "These problems join two or more ideas about samples, groups and claims.",
         "Combine selection, assignment and the numbers of a study.",
         "Decide first which group of people each percent is about.")


@Z.kind("multi-step", 4, [(1800, 100, 58, 43, "back pain", "do daily exercises"), (2500, 50, 34, 22, "sleep problems", "turn off their phones in the evening"), (4000, 80, 52, 38, "headaches", "drink more water")])
def _(N, n, k1, k2, ill, do):
    d = Q(k1 - k2, n)
    a = d * N
    whole(a)
    return E(f"A town has ${N}$ adults with {ill}. ${2 * n}$ of them are drawn at random and assigned at random to two groups of ${n}$. One group must {do}, and the other changes nothing. After two months ${k1}$ people in the first group and ${k2}$ in the second feel better. About how many more of the ${N}$ adults would feel better if all of them did this than if none did?",
             m(a), ws((Q(k1, n) * N, "no-control", "Many of these would feel better without any change."), (k1 - k2, "sample-not-population", "This is the difference between the two groups in the study. It must be extended to the town."), (Q(k1 - k2, 2 * n) * N, "wrong-idea", f"Each rate is out of ${n}$ people, not out of ${2 * n}$."), (100 * d, "misread", "This is a difference in percentage points.")),
             f"Random assignment shows the effect: $\\frac{{{k1}}}{{{n}}} - \\frac{{{k2}}}{{{n}}} = {n_(d)}$. Random selection extends it to the town: ${n_(d)} \\cdot {N} = {a}$.",
             "Find the difference between the two rates. For whom does it hold?", [eq(f"(Rational({k1},{n})-Rational({k2},{n}))*{N}", a)])


@Z.kind("multi-step", 4, [(50, 80, 70, 40), (40, 70, 50, 30), (30, 60, 80, 50)])
def _(t, s, p, q):
    a = Q(t * p + (100 - t) * q, 100)
    raw = Q(s * p + (100 - s) * q, 100)
    tb = table(["Age", "Share of the town", "Share of the sample", "Say yes"], [["Under $40$", pc(t), pc(s), pc(p)], ["$40$ and over", pc(100 - t), pc(100 - s), pc(q)]])
    return E(f"A sample of the adults in a town has too many young people. The last column shows the percent of each age group in the sample who say yes to a new road.{tb}Inside each age group the sample is random. Use the true shares of the town to estimate the percent of all adults in the town who say yes.",
             pc(a), ws((raw, "mix", "This uses the shares of the sample. In the town, young people are a smaller share."), (Q(p + q, 2), "wrong-idea", "The two age groups are not equal parts of the town.") if t != 50 else (100 - a, "the-rest"), (Q(t * q + (100 - t) * p, 100), "upside-down", "The two shares changed places.") if t != 50 else (p - q, "misread", "This is the difference between the two age groups."), (p, "one-step-short", "This is only for the young people."), f=pc),
             f"Take each age group with its share of the town: ${n_(Q(t, 100))} \\cdot {p} + {n_(Q(100 - t, 100))} \\cdot {q} = {n_(a)}$. The sample alone gives ${n_(raw)}\\%$.",
             "Think of $100$ adults in the town. How many are in each age group, and how many of them say yes?", [eq(f"Rational({t},100)*{p}+(1-Rational({t},100))*{q}", a)])


@Z.kind("multi-step", 4, [(1000, 640, 384), (800, 500, 350), (600, 400, 220)])
def _(n, r, y):
    a = n // 2 + 1 - y
    assert 0 < a <= n - r and y > r - y
    return E(f"A city chooses ${n}$ adults at random and asks if they want a new bridge. Only ${r}$ answer, and ${y}$ of them say yes. The mayor says: “Most of the ${n}$ adults want the bridge.” What is the least number of the adults who did not answer that must want the bridge to make this true?",
             m(a), ws((a - 1, "edge-value", "With this number exactly half want the bridge. “Most” means more than half."), (n - r, "misread", "This is everyone who did not answer. Fewer are enough."), (0, "missing-people", f"${y}$ is more than half of those who answered, but not more than half of all ${n}$."), (Q(n - r, 2) + 1, "wrong-idea", "Half of those who did not answer is not the condition. Count all the adults together.")),
             f"More than half of ${n}$ means at least ${n // 2 + 1}$ people. ${y}$ already said yes, so ${n // 2 + 1} - {y} = {a}$ more are needed among the ${n - r}$ who did not answer.",
             f"How many of the ${n}$ adults make more than half?", [f"2*({y}+{a}) > {n}", f"Not(2*({y}+{a}-1) > {n})"])


PARTS = [A, B, C, D, E_, G, Z]
