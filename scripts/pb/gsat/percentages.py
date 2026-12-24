# -*- coding: utf-8 -*-
"""SAT Math · Percentages (English only).

Skill: turn every percent into a multiplier of a clearly named base, forwards
and backwards, once or several times.
What goes wrong: the change divided by the new amount, a percent added back to
undo a discount, successive percents added, a percent of a subgroup taken of
the whole, percents of different groups averaged, points read as percent.
Can do it: find the base in a story, write one equation with multipliers and
solve it for a price, a percent, a share or a mixture.
"""
from bank_kit import WHY, E, Part, Q, S, big, dec, plane, rat, table

ENGLISH = True
UNIT, PREFIX = "percentages", "sat-pc"
TITLE = "Percentages"
BLURB = "Percent change as a multiplier, working back to the original amount, successive changes, subgroups and mixtures, and the question behind every hard percent problem: a percent of what?"
MASTERY = {
    "skill": "Name the amount a percent is taken of, write the percent as a multiplier, and work forwards or backwards with it.",
    "mistakes": [
        "Dividing the change by the new amount instead of the original amount.",
        "Adding $20\\%$ back to undo a discount of $20\\%$.",
        "Adding successive percent changes instead of multiplying their factors.",
        "Taking a percent of the whole group when it belongs to a smaller group.",
        "Averaging the percents of two groups of different sizes.",
        "Calling a rise from $8\\%$ to $10\\%$ a $2\\%$ increase.",
    ],
    "canDo": "Solve a problem with several changes, groups or mixtures by writing one equation with multipliers, and explain which amount each percent refers to.",
}
WHY.update({
    "wrong-base": "This divides by the wrong amount. A percent change is always a percent of the original amount.",
    "halfway": "That is a number from the middle of the working, not the answer to the question.",
    "multiplier-as-change": "That is the percent that is there after the change, not the change itself.",
    "added-percents": "The percents were added. Each one is taken of a different amount, so multiply the factors.",
    "added-back": "The percent was taken of the final amount. It belongs to the original amount, so divide by the factor.",
    "change-only": "That is only the change. The question asks for the whole amount.",
    "whole-group": "This percent was taken of the whole group. It belongs to the smaller group.",
    "averaged": "The percents were averaged. The two groups or amounts do not have the same size.",
    "points": "That is the change in percentage points, not the percent change.",
    "place-value": "Check the decimal point: $1\\% = 0.01$.",
    "arith": "There is a slip in the arithmetic. Check it again.",
    "one-step": "Only one of the two changes was used.",
    "complement": "This is the other part of the $100\\%$.",
    "order": "The steps were undone in the wrong order. Start with the last one.",
    "read": "Read the figure or the table again. This uses another value.",
    "same-amount": "The change was treated as the same number each time. It is the percent that stays the same.",
})


# --- helpers ---------------------------------------------------------------
def n(v):
    v = Q(v)
    q = v.q
    for f in (2, 5):
        while q % f == 0:
            q //= f
    return big(v) if v.q == 1 else dec(v) if q == 1 else rat(v)


def m(v):
    return f"${n(v)}$"


def r1(v):
    """To one decimal place, for a wrong answer that does not come out."""
    v = Q(v)
    return Q(round(v * 10), 10)


def pc(v):
    v = Q(v)
    return f"${n(v if (100 * v).q == 1 else r1(v))}\\%$"


def up(p, s=1):
    return 1 + Q(s) * Q(p) / 100


def word(p):
    return "increase" if p > 0 else "decrease"


def bars(labels, vals, step, unit):
    assert all(v % step == 0 for v in vals)
    return {"mode": "barChart", "barChart": {"categories": [{"label": l, "value": v} for l, v in zip(labels, vals)], "step": step, "unit": unit}}


def trend(labels, vals, step, unit, top):
    assert all(v % step == 0 for v in vals)
    return {"mode": "lineGraph", "lineGraph": {"points": [{"label": l, "value": v} for l, v in zip(labels, vals)], "step": step, "max": top, "unit": unit}}


# ---------------------------------------------------------------- A
A = Part("A", 1, "Part, whole and percent", "Decide which number is the whole. It is the amount after the word “of”.",
         "Find a part, a whole or a percent, and write a percent change as one multiplier.",
         "part $=$ percent as a decimal $\\cdot$ whole.")


@A.kind("reverse", 1, [(30, 45, 80), (15, 36, 40), (120, 90, 60)])
def _(p, a, q):
    N = Q(a * 100, p)
    v = N * q / 100
    return E(f"${p}\\%$ of a number is ${a}$. What is ${q}\\%$ of the same number?", m(v),
             [(m(N), "halfway", "That is the number itself."), (m(Q(a * q, 100)), "wrong-base", f"This takes ${q}\\%$ of ${a}$, not of the number."), (m(Q(a * p, 100) * q / 100), "wrong-base", f"The number ${a}$ is the part, not the whole."), (m(a + q - p), "arith", "A difference of percents is not a difference of numbers.")],
             f"The number is $\\frac{{{a}}}{{{n(Q(p, 100))}}} = {n(N)}$. Then ${n(Q(q, 100))} \\cdot {n(N)} = {n(v)}$. Or use a proportion: ${a} \\cdot \\frac{{{q}}}{{{p}}} = {n(v)}$.",
             "Find the number first, or compare the two percents.", [f"Eq(solve(Rational({p},100)*x-{a}, x)[0]*Rational({q},100), {S(v)})"])


@A.kind("direct", 1, [(62, 40), (60, 25), (50, 80)])
def _(a, b):
    v = Q(100 * a, b)
    return E(f"The number ${a}$ is what percent of ${b}$?", pc(v),
             [(pc(Q(100 * b, a)), "wrong-base", f"The whole is ${b}$, the number after the word “of”."), (pc(abs(v - 100)), "arith", f"That is how far ${a}$ is from ${b}$ in percent."), (pc(Q(a * b, 100)), "arith", f"That is ${a}\\%$ of ${b}$."), (pc(abs(a - b)), "arith", "That is the difference of the two numbers.")],
             f"$\\frac{{{a}}}{{{b}}} = {n(Q(a, b))}$, which is ${n(v)}\\%$.",
             f"Divide by the whole. Is the answer more or less than $100\\%$?", [f"Eq({S(v)}*{b}/100, {a})"])


@A.kind("multi-step", 2, [(36, 50, 60), (48, 75, 90), (15, 160, 30)])
def _(p, a, b):
    v = Q(p * a, 100)
    k = 100 * v / b
    return E(f"${p}\\%$ of ${a}$ is equal to $k\\%$ of ${b}$. What is the value of $k$?", m(k),
             [(m(v), "halfway", f"That is ${p}\\%$ of ${a}$."), (m(Q(p * b, a)), "arith", "The two wholes are in the wrong places in the proportion."), (m(k / 100), "place-value"), (m(Q(100 * b, v)) if Q(100 * b, v).q == 1 else m(p), "wrong-base", "Check which number is the whole on the right side.")],
             f"${n(Q(p, 100))} \\cdot {a} = {n(v)}$. Then $\\frac{{k}}{{100}} \\cdot {b} = {n(v)}$, so $k = {n(k)}$.",
             "Work out the left side. Then write an equation for the right side.", [f"Eq(solve(Rational({p},100)*{a}-x/100*{b}, x)[0], {S(k)})"])


@A.kind("stripped-drill", 1, [(Q(9, 2), -1), (Q(4, 5), 1), (130, 1)])
def _(p, s):
    v = up(p, s)
    return E(f"An amount {'increases' if s > 0 else 'decreases'} by ${n(p)}\\%$. By what number is it multiplied? Write a decimal.", m(v),
             [(m(Q(p) / 100), "change-only", "That gives only the change. The original $100\\%$ must stay in the multiplier."), (m(up(p, -s)) if up(p, -s) > 0 else m(Q(p)), *(("arith", "Check whether the amount gets larger or smaller.") if up(p, -s) > 0 else ("place-value",))), (m(1 + s * Q(p) / 10), "place-value"), (m(1 + s * Q(p) / 1000), "place-value")],
             f"The new amount is $100\\% {'+' if s > 0 else '-'} {n(p)}\\% = {n(100 * v)}\\%$ of the original, so the multiplier is ${n(v)}$.",
             "What percent of the original amount is there after the change?", [f"Eq((100+({S(s * Q(p))}))/100, {S(v)})"])


@A.kind("figure", 1, [(["Tea", "Milk", "Juice", "Water"], [14, 6, 12, 8], 2, "drinks", 0), (["Red", "Blue", "Green", "White"], [10, 12, 22, 6], 2, "shirts", 2), (["Bus", "Car", "Bike", "Walk"], [36, 8, 16, 20], 4, "people", 0)])
def _(L, v, st, unit, i):
    T = sum(v)
    p = Q(100 * v[i], T)
    what = {"drinks": f"The bar chart shows the drinks that a café sold in one hour. What percent of the drinks were {L[i].lower()}?",
            "shirts": f"The bar chart shows the shirts in a shop by colour. What percent of the shirts are {L[i].lower()}?",
            "people": f"The bar chart shows how a group of people travel to work. What percent of the group go by {L[i].lower()}?"}[unit]
    return E(what, pc(p),
             [(pc(v[i]), "arith", f"That is the number of {unit}, not the percent."), (pc(Q(100 * v[i], T - v[i])), "wrong-base", "The whole is the total of all the bars, with this bar included."), (pc(100 - p), "complement"), (pc(Q(100 * v[i], max(x for j, x in enumerate(v) if j != i))), "wrong-base", "This compares it with one other bar, not with the total.")],
             f"The total is ${' + '.join(map(str, v))} = {T}$. Then $\\frac{{{v[i]}}}{{{T}}} = {n(p / 100)}$, which is ${n(p)}\\%$.",
             "Add all the bars to find the whole.", [f"Eq(100*Rational({v[i]}, {'+'.join(map(str, v))}), {S(p)})"], fig=bars(L, v, st, unit))


@A.kind("figure", 2, [(8, 5, 10, 45), (10, 5, 14, 60), (6, 5, 9, 70)])
def _(w, h, s, p):
    T = w * h
    need = Q(T * p, 100)
    k = need - s
    assert need.q == 1
    full, rest = divmod(s, w)
    reg = [[(0, h - full), (0, h), (w, h), (w, h - full)]] if full else []
    if rest:
        reg.append([(0, h - full - 1), (0, h - full), (rest, h - full), (rest, h - full - 1)])
    return E(f"Some of the small squares in the rectangle are shaded. How many more small squares must be shaded so that ${p}\\%$ of the rectangle is shaded?", m(k),
             [(m(need), "halfway", "That is the number of squares that must be shaded in all. Some are shaded already."), (m(p - s), "arith", "A percent and a number of squares cannot be subtracted."), (m(T - s), "complement", "That is the number of squares that are not shaded now."), (m(T - need), "complement", "That is the number of squares that will stay white.")],
             f"There are ${w} \\cdot {h} = {T}$ squares, and ${n(Q(p, 100))} \\cdot {T} = {need}$. Now ${s}$ are shaded, so ${need} - {s} = {k}$ more are needed.",
             "Count all the squares first.", [f"Eq(Rational({p},100)*{w}*{h}-{s}, {k})"],
             fig=plane(x=(0, w), y=(0, h), bare=True, regions=reg, paths=[[(0, 0), (w, 0), (w, h), (0, h), (0, 0)]]))


# ---------------------------------------------------------------- B
B = Part("B", 1, "Percent change", "Divide the change by the amount before the change.",
         "Find a percent change from two amounts and tell it apart from other comparisons.",
         "percent change $= \\frac{\\text{new} - \\text{old}}{\\text{old}} \\cdot 100\\%$.")


@B.kind("figure", 1, [([80, 100, 60, 120], 20, 140, "visitors"), ([40, 50, 80, 60], 10, 90, "orders"), ([120, 80, 100, 60], 20, 140, "calls")])
def _(v, st, top, unit):
    a, b = v[1], v[2]
    d = Q(100 * (b - a), a)
    return E(f"The graph shows the number of {unit} that a small company received in each of four months. By what percent did the number {word(d)} from February to March?", pc(abs(d)),
             [(pc(Q(100 * abs(b - a), b)), "wrong-base"), (pc(abs(b - a)), "arith", f"That is the change in the number of {unit}, not a percent."), (pc(Q(100 * b, a)), "multiplier-as-change"), (pc(Q(100 * abs(b - v[0]), v[0])), "read", "This compares March with January.")],
             f"The number went from ${a}$ to ${b}$, a change of ${abs(b - a)}$. $\\frac{{{abs(b - a)}}}{{{a}}} = {n(abs(d) / 100)}$, which is ${n(abs(d))}\\%$.",
             "Read both months. The percent is of the February number.", [f"Eq(100*Abs(Rational({b},{a})-1), {S(abs(d))})"], fig=trend(["Jan", "Feb", "Mar", "Apr"], v, st, unit, top))


@B.kind("find-the-mistake", 2, [("Daniel", "The price of a ticket", 80, 100, "dollars"), ("Sara", "The mass of a parcel", 50, 40, "kilograms"), ("Ivan", "The length of a wire", 50, 80, "metres")])
def _(who, what, a, b, u):
    d = Q(100 * (b - a), a)
    w = Q(100 * abs(b - a), b)
    return E(f"{what} changed from ${a}$ {u} to ${b}$ {u}. {who} calculated $\\frac{{{abs(b - a)}}}{{{b}}}$ and wrote “${n(w)}\\%$ {word(d)}”. What is the correct percent {word(d)}?", pc(abs(d)),
             [(pc(w), "wrong-base", "That repeats the mistake: the change was divided by the new amount."), (pc(abs(b - a)), "arith", "That is the change itself, not a percent."), (pc(Q(100 * b, a)), "multiplier-as-change"), (pc(Q(100 * a, b)), "wrong-base", "That is the old amount as a percent of the new amount, not the change.")],
             f"The change must be divided by the original amount: $\\frac{{{abs(b - a)}}}{{{a}}} = {n(abs(d) / 100)}$, a ${n(abs(d))}\\%$ {word(d)}. {who} divided by the new amount.",
             "Which of the two amounts is the original one?", [f"Eq(100*Abs({b}-{a})/Rational({a}), {S(abs(d))})"])


@B.kind("compare", 2, [("Anna", "Ben", 25), ("Lena", "Omar", 60), ("Maya", "Juan", 300)])
def _(x, y, p):
    v = 100 - 10000 / Q(100 + p)
    return E(f"{x} earned ${p}\\%$ more than {y} last month. By what percent is {y}'s amount less than {x}'s amount?", pc(v),
             [(pc(p), "wrong-base", f"The same difference is now a percent of {x}'s amount, which is larger."), (pc(100 - v), "complement", f"That is what percent {y}'s amount is of {x}'s amount."), (pc(100 - p) if 0 < 100 - p < 100 else pc(p - 100), "arith", f"Take $100$ dollars for {y} and find {x}'s amount.")],
             f"If {y} earned $100$ dollars, {x} earned ${100 + p}$. The difference is ${p}$ dollars, and $\\frac{{{p}}}{{{100 + p}}} = {n(v / 100)}$, which is ${n(v)}\\%$.",
             f"Take $100$ dollars for {y}. The percent is now of {x}'s amount.", [f"Eq(100*(1-1/(1+Rational({p},100))), {S(v)})"])


@B.kind("conceptual", 2, [("In a town, the percent of households that have a pet", 8, 10), ("In an online shop, the percent of customers who return an item", 5, 8), ("In a company, the percent of employees who drive to work", 40, 30)])
def _(what, a, b):
    d = Q(100 * (b - a), a)
    return E(f"{what} changed from ${a}\\%$ to ${b}\\%$. By what percent did this rate {word(d)}?", pc(abs(d)),
             [(pc(abs(b - a)), "points"), (pc(Q(100 * abs(b - a), b)), "wrong-base", "The change was divided by the new rate."), (pc(Q(100 * b, a)), "multiplier-as-change"), (pc(a + b), "arith")],
             f"The rate changed by ${abs(b - a)}$ percentage points. As a percent of the original rate this is $\\frac{{{abs(b - a)}}}{{{a}}} = {n(abs(d) / 100)}$, which is ${n(abs(d))}\\%$.",
             f"Treat ${a}$ and ${b}$ as two ordinary numbers.", [f"Eq(100*Abs(Rational({b},{a})-1), {S(abs(d))})"])


@B.kind("figure", 2, [((("North", 200, 240), ("South", 50, 65), ("East", 400, 450), ("West", 120, 150)), "South"), ((("Pine", 80, 100), ("Lake", 300, 345), ("Hill", 40, 54), ("River", 250, 300)), "Hill"), ((("Alpha", 500, 580), ("Beta", 60, 81), ("Gamma", 160, 208), ("Delta", 90, 108)), "Beta")])
def _(rows, best):
    g = {r[0]: Q(100 * (r[2] - r[1]), r[1]) for r in rows}
    d = {r[0]: r[2] - r[1] for r in rows}
    assert max(g, key=g.get) == best and len(set(g.values())) == 4 and max(d, key=d.get) != best
    o = sorted((r for r in rows if r[0] != best), key=lambda r: -d[r[0]])
    w = [(r[0], "arith" if i == 0 else "wrong-base", f"{r[0]} grew by ${n(d[r[0]])}$ members, which is ${n(g[r[0]])}\\%$ of ${r[1]}$. Another club has a larger percent.") for i, r in enumerate(o)]
    return E(f"The table shows the number of members of four clubs. Write the name of the club with the greatest percent increase.{table(['Club', 'Last year', 'This year'], [[r[0], m(r[1]), m(r[2])] for r in rows])}", best, w,
             "The percent increases are " + ", ".join(f"{r[0]} ${n(g[r[0]])}\\%$" for r in rows) + f". The greatest is {best}, although it did not gain the most members.",
             "Divide each increase by the number of members last year.", [f"{S(g[best])} > {S(g[r[0]])}" for r in o] + [f"Eq(100*Rational({next(r[2] for r in rows if r[0] == best)}, {next(r[1] for r in rows if r[0] == best)})-100, {S(g[best])})"])


@B.kind("reverse", 2, [(18, 15, 1), (21, 35, 1), (24, 40, -1)])
def _(d, p, s):
    a = Q(100 * d, p)
    v = a + s * d
    w = "increases" if s > 0 else "decreases"
    return E(f"A number {w} by ${d}$. This is {'an increase' if s > 0 else 'a decrease'} of ${p}\\%$. What is the new number?", m(v),
             [(m(a), "halfway", "That is the original number."), (m(a - s * d), "arith", "The change was made in the wrong direction."), (m(Q(d * (100 + s * p), 100)), "wrong-base", f"The percent is of the original number, not of ${d}$."), (m(d + s * p), "arith", "A number and a percent cannot be added or subtracted.")],
             f"${n(Q(p, 100))}x = {d}$ gives the original number $x = {n(a)}$. The new number is ${n(a)} {'+' if s > 0 else '-'} {d} = {n(v)}$.",
             f"${d}$ is ${p}\\%$ of which number?", [f"Eq(solve(Rational({p},100)*x-{d}, x)[0]+({s * d}), {S(v)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, "Working back to the original", "Write the change as a multiplier and divide by it.",
         "Find an original amount from the final amount after one or two changes.",
         "original $=$ final $\\div$ multiplier.")


@C.kind("reverse", 2, [(8, 54), (5, 84), (12, Q(336, 5))])
def _(p, t):
    a = Q(t) / up(p)
    return E(f"A customer pays ${n(t)}$ dollars for a lamp, with a sales tax of ${p}\\%$ included. What is the price of the lamp before tax, in dollars?", m(a),
             [(m(Q(t) * up(p, -1)), "added-back", "The tax was taken as a percent of the total. It is a percent of the price before tax."), (m(Q(t) - a), "change-only", "That is the tax, not the price."), (m(Q(t) - p), "arith", "The tax is a percent, not a number of dollars."), (m(Q(t) * up(p)), "arith", "That adds the tax a second time.")],
             f"${n(up(p))}x = {n(t)}$, so $x = \\frac{{{n(t)}}}{{{n(up(p))}}} = {n(a)}$ dollars.",
             "The total is what percent of the price before tax?", [f"Eq({S(a)}+Rational({p},100)*{S(a)}, {S(t)})"])


@C.kind("find-the-mistake", 2, [("Mia", "jacket", 20, 100), ("Noah", "bag", 25, 80), ("Elif", "chair", 40, 60)])
def _(who, what, p, a):
    s = a * up(p, -1)
    w = s * up(p)
    return E(f"After a discount of ${p}\\%$ a {what} costs ${n(s)}$ dollars. To find the original price, {who} adds ${p}\\%$ of ${n(s)}$ to ${n(s)}$. By how many dollars is this result lower than the original price?", m(a - w),
             [(m(0), "added-back", f"Adding ${p}\\%$ does not undo a discount of ${p}\\%$, because the two are taken of different amounts."), (m(w), "halfway", f"That is {who}'s result."), (m(a), "halfway", "That is the original price. Compare it with the incorrect result."), (m(a - s), "change-only", "That is the discount in dollars.")],
             f"The original price is $\\frac{{{n(s)}}}{{{n(up(p, -1))}}} = {a}$ dollars. {who} gets ${n(up(p))} \\cdot {n(s)} = {n(w)}$ dollars. The difference is ${n(a - w)}$ dollars.",
             "Find both prices: the correct one and the incorrect one.", [f"Eq({S(s)}/(1-Rational({p},100)) - {S(s)}*(1+Rational({p},100)), {S(a - w)})"])


@C.kind("multi-step", 3, [(25, 8, 100), (20, 5, 150), (30, 10, 200)])
def _(d, t, a):
    f = a * up(d, -1) * up(t)
    return E(f"A bicycle has a discount of ${d}\\%$. A tax of ${t}\\%$ is then added to the reduced price, and the customer pays ${n(f)}$ dollars. What was the price before the discount, in dollars?", m(a),
             [(m(f / up(t)), "one-step", "That is the reduced price before tax. The discount is not undone yet."), (m(f / up(d, -1)), "one-step", "Only the discount was undone. The tax is still in this amount."), (m(r1(f / (1 - Q(d - t, 100)))), "added-percents"), (m(f * up(d) * up(t, -1)), "added-back", "Divide by the multipliers. Opposite percents do not undo the changes.")],
             f"${n(up(d, -1))} \\cdot {n(up(t))}x = {n(f)}$, so ${n(up(d, -1) * up(t))}x = {n(f)}$ and $x = {a}$ dollars.",
             "Write one equation with two multipliers.", [f"Eq({a}*(1-Rational({d},100))*(1+Rational({t},100)), {S(f)})"])


@C.kind("multi-step", 2, [("Amir", 35, 40, 39), ("Julia", 25, 20, 72), ("Petra", 50, 30, 28)])
def _(who, p, q, left):
    k = up(p, -1) * up(q, -1)
    a = left / k
    return E(f"{who} spends ${p}\\%$ of a sum of money on books and then ${q}\\%$ of the rest on food. Now ${left}$ dollars are left. How much money was there at the start, in dollars?", m(a),
             [(m(left / up(q, -1)), "one-step", "That is the money left after the books."), (m(r1(left / (1 - Q(p + q, 100)))), "added-percents", f"The ${q}\\%$ is a percent of the rest, not of the starting sum."), (m(left * (1 + Q(p + q, 100))), "added-back"), (m(a - left), "change-only", "That is the money that was spent.")],
             f"After the books ${n(up(p, -1))}$ of the money is left, and after the food ${n(up(q, -1))}$ of that: ${n(up(p, -1))} \\cdot {n(up(q, -1))}x = {left}$. So ${n(k)}x = {left}$ and $x = {n(a)}$.",
             "What part of the money is left after each purchase?", [f"Eq({S(a)}*(1-Rational({p},100))*(1-Rational({q},100)), {left})"])


@C.kind("reverse", 3, [(15, 20, 90), (10, 30, 80), (25, 10, 125)])
def _(c, p, a):
    f = (a - c) * up(p, -1)
    return E(f"A shop takes ${c}$ dollars off the price of a coat and then takes ${p}\\%$ off the reduced price. The final price is ${n(f)}$ dollars. What was the price at the start, in dollars?", m(a),
             [(m((f + c) / up(p, -1) if (100 * (f + c) / up(p, -1)).q == 1 else r1((f + c) / up(p, -1))), "order"), (m(f / up(p, -1)), "one-step", f"The ${c}$ dollars were not added back."), (m(f * up(p) + c), "added-back"), (m(f + c), "one-step", f"The discount of ${p}\\%$ was not undone.")],
             f"${n(up(p, -1))}(x - {c}) = {n(f)}$, so $x - {c} = {n(f / up(p, -1))}$ and $x = {a}$ dollars.",
             "Undo the last step first.", [f"Eq(({a}-{c})*(1-Rational({p},100)), {S(f)})"])


@C.kind("figure", 2, [(50, 40), (50, 30), (40, 30)])
def _(x, y):
    d = 100 - Q(100 * y, x)
    k = Q(y, x)
    return E("In a sale, every price is reduced by the same percent. The graph shows how the sale price depends on the original price. What is the percent discount?", pc(d),
             [(pc(100 - d), "complement", "That is the percent of the original price that a customer still pays."), (pc(x - y), "arith", "That is the discount in dollars at the marked point.") if x - y != d else (pc(y), "arith", "That is the sale price at the marked point."), (pc(Q(100 * (x - y), y)), "wrong-base", "The discount must be compared with the original price, not with the sale price."), (pc(x), "read", "That is the original price at the marked point.")],
             f"At the marked point an original price of ${x}$ dollars becomes ${y}$ dollars. $\\frac{{{y}}}{{{x}}} = {n(k)}$, so customers pay ${n(100 * k)}\\%$ and the discount is ${n(d)}\\%$.",
             "Read both coordinates of the marked point.", [f"Eq(100*(1-Rational({y},{x})), {S(d)})"],
             fig=plane(x=(0, 60), y=(0, 60), data=True, xStep=10, yStep=10, xLabel="original price, dollars", yLabel="sale price, dollars", lines=[(k, 0)], points=[(x, y)]))


# ---------------------------------------------------------------- D
D = Part("D", 2, "Several changes in a row", "Multiply the multipliers. Never add the percents.",
         "Combine percent changes and find a missing one.",
         "overall multiplier $=$ first multiplier $\\cdot$ second multiplier.")


@D.kind("multi-step", 2, [(20, -30), (-20, 50), (-40, 60)])
def _(p, q):
    k = up(p) * up(q)
    d = 100 * (k - 1)
    ph = lambda v: f"{'rises' if v > 0 else 'falls'} by ${abs(v)}\\%$"
    return E(f"The price of a share {ph(p)} and then {ph(q)}. By what percent is the final price {'higher' if d > 0 else 'lower'} than the starting price?", pc(abs(d)),
             [(pc(abs(p + q)), "added-percents"), (pc(100 * k), "multiplier-as-change"), (pc(abs(q)), "one-step"), (pc(abs(p)), "one-step")],
             f"${n(up(p))} \\cdot {n(up(q))} = {n(k)}$. The final price is ${n(100 * k)}\\%$ of the starting price, so it is ${n(abs(d))}\\%$ {'higher' if d > 0 else 'lower'}.",
             "Start with $100$ dollars, or multiply the two multipliers.", [f"Eq(100*((1+Rational({p},100))*(1+Rational({q},100))-1), {S(d)})"])


@D.kind("reverse", 3, [(20, -10), (50, 5), (25, -5)])
def _(p, e):
    k = up(e) / up(p)
    v = 100 * (1 - k)
    return E(f"A price rises by ${p}\\%$ and then falls by $x\\%$. It is now ${abs(e)}\\%$ {'above' if e > 0 else 'below'} the starting price. What is the value of $x$?", m(v),
             [(m(p - e), "added-percents", "The second percent is taken of the raised price, so the percents cannot be subtracted."), (m(100 * k), "complement"), (m(p), "one-step", "A fall by the same percent does not lead to this result. Test it with $100$ dollars."), (m(abs(e)), "one-step")],
             f"${n(up(p))}k = {n(up(e))}$, so the second multiplier is $k = {n(k)}$. That is a fall of ${n(v)}\\%$, so $x = {n(v)}$.",
             "Find the second multiplier by dividing.", [f"Eq((1+Rational({p},100))*(1-{S(v)}/100), 1+Rational({e},100))"])


@D.kind("modelling", 2, [("tickets", 10, -20), ("cakes", 25, -16), ("photos", -20, 30)])
def _(what, p, q):
    k = up(p) * up(q)
    d = 100 * (k - 1)
    ph = lambda v: f"{'increased' if v > 0 else 'decreased'} by ${abs(v)}\\%$"
    return E(f"A business {'raised' if p > 0 else 'lowered'} the price of its {what} by ${abs(p)}\\%$. The number of {what} sold then {ph(q)}. By what percent did the income from the {what} {word(d)}?", pc(abs(d)),
             [(pc(abs(p + q)), "added-percents", "Income is price times number sold, so the two factors are multiplied."), (pc(100 * k), "multiplier-as-change"), (pc(abs(Q(p * q, 100))), "arith", "Multiply the multipliers, not the percents."), (pc(abs(p) + abs(q)), "added-percents")],
             f"Income $=$ price $\\cdot$ number sold, so it is multiplied by ${n(up(p))} \\cdot {n(up(q))} = {n(k)}$. That is {'an' if d > 0 else 'a'} {word(d)} of ${n(abs(d))}\\%$.",
             "Income is price times number sold.", [f"Eq(100*(1+Rational({p},100))*(1+Rational({q},100))-100, {S(d)})"])


@D.kind("compare", 3, [(20, 10, 80), (15, 20, 120), (30, 15, 90)])
def _(p, c, a):
    v = Q(c * p, 100)
    x, y = a * up(p, -1) - c, (a - c) * up(p, -1)
    assert y - x == v
    return E(f"A pair of boots costs ${a}$ dollars. A customer has a coupon for ${c}$ dollars off and a coupon for ${p}\\%$ off, and may use both in any order. How many dollars does the better order save compared with the other order?", m(v),
             [(m(0), "order", "The order matters, because the percent is taken of a different amount."), (m(c), "arith", f"The ${c}$ dollars are taken off in both orders."), (m(x), "halfway", "That is the final price with the better order."), (m(a - x), "change-only", "That is the whole saving with the better order. Compare the two orders.")],
             f"Percent first: ${n(up(p, -1))} \\cdot {a} - {c} = {n(x)}$ dollars. Coupon for ${c}$ dollars first: ${n(up(p, -1))}({a} - {c}) = {n(y)}$ dollars. The difference is ${n(v)}$ dollars, which is ${p}\\%$ of ${c}$.",
             "Work out the final price for each order.", [f"Eq((1-Rational({p},100))*({a}-{c}) - ((1-Rational({p},100))*{a}-{c}), {S(v)})"])


@D.kind("reverse", 3, [(36, -1, 20), (21, 1, 10), (51, -1, 30)])
def _(t, s, p):
    return E(f"A price {'rises' if s > 0 else 'falls'} by $r\\%$, and then {'rises' if s > 0 else 'falls'} by $r\\%$ again. It is now ${t}\\%$ {'higher' if s > 0 else 'lower'} than at the start. What is the value of $r$?", m(p),
             [(m(Q(t, 2)), "added-percents", "Half of the total would be right only if the percents could be added."), (m(100 + s * p), "multiplier-as-change"), (m(t), "one-step"), (m(100 - t) if s < 0 else m(100 + t), "multiplier-as-change")],
             f"If each multiplier is $m$, then $m^2 = {n(up(t, s))}$ and $m = {n(up(p, s))}$. Each change is {'an increase' if s > 0 else 'a decrease'} of ${p}\\%$, so $r = {p}$.",
             "Two equal multipliers give the overall multiplier.", [f"Eq((1+Rational({s * p},100))**2, 1+Rational({s * t},100))"])


@D.kind("figure", 2, [(50, 60, 10), (80, 60, 20), (40, 50, 10)])
def _(a, b, st):
    v = Q(b * b, a)
    return E(f"The bar chart shows the monthly rent for a small shop, in dollars per square metre, in year $1$ and year $2$. From year $2$ to year $3$ the rent changes by the same percent as from year $1$ to year $2$. What is the rent in year $3$, in dollars per square metre?", m(v),
             [(m(2 * b - a), "same-amount"), (m(b), "read", "That is the rent in year $2$."), (m(a), "arith", "The rent does not go back. The same change happens once more."), (m(abs(b - a) * 100 / Q(a)), "halfway", "That is the percent change.")],
             f"From year $1$ to year $2$ the rent is multiplied by $\\frac{{{b}}}{{{a}}} = {n(Q(b, a))}$. Then ${n(Q(b, a))} \\cdot {b} = {n(v)}$.",
             "Find the multiplier from year $1$ to year $2$.", [f"Eq(Rational({b},{a})*{b}, {S(v)})"], fig=bars(["Year 1", "Year 2"], [a, b], st, "dollars"))


# ---------------------------------------------------------------- E
EE = Part("E", 2, "Groups inside groups", "Before you divide, name the group that the percent is taken of.",
          "Use percents of a subgroup, of a whole group and of two groups together.",
          "“Of those” means the group that was just named.")


@EE.kind("reverse", 2, [("members of a sports club play tennis", "tennis players", "are juniors", "junior tennis players", "members", 40, 25, 18), ("employees of a company work in shifts", "shift workers", "work at night", "night workers", "employees", 60, 15, 27), ("guests of a hotel come from abroad", "guests from abroad", "speak Spanish", "Spanish speakers from abroad", "guests", 35, 20, 14)])
def _(first, sub, second, both, unit, p, q, k):
    N = Q(k * 10000, p * q)
    assert N.q == 1
    return E(f"${p}\\%$ of the {first}. Of those, ${q}\\%$ {second}. There are ${k}$ {both}. How many {unit} are there in total?", m(N),
             [(m(Q(100 * k, q)), "halfway", f"That is the number of {sub}."), (m(r1(Q(100 * k, p))), "one-step", f"The ${k}$ people are only ${q}\\%$ of the {sub}."), (m(r1(Q(100 * k, p + q))), "added-percents", "A percent of a percent is found by multiplying."), (m(100 * k), "place-value")],
             f"${n(Q(p, 100))} \\cdot {n(Q(q, 100))} = {n(Q(p * q, 10000))}$, so ${n(Q(p * q, 100))}\\%$ of all {unit} is ${k}$. The total is $\\frac{{{k}}}{{{n(Q(p * q, 10000))}}} = {N}$.",
             f"Find the number of {sub} first.", [f"Eq(Rational({p},100)*Rational({q},100)*{N}, {k})"])


@EE.kind("figure", 2, [(18, 22, 12, 28, "walk"), (27, 33, 13, 27, "row"), (12, 38, 18, 32, "all")])
def _(a, b, c, d, ask):
    T = a + b + c + d
    st, num, den, base = {"walk": ("What percent of the students who walk are in grade 11?", a, a + c, "students who walk"),
                          "row": ("What percent of the grade 11 students walk?", a, a + b, "grade 11 students"),
                          "all": ("What percent of all the students are in grade 12 and take the bus?", d, T, "students")}[ask]
    v = Q(100 * num, den)
    cand = [(Q(100 * num, a + b), "wrong-base", "This is a percent of the students in one grade."), (Q(100 * num, a + c), "wrong-base", "This is a percent of the students who walk."), (Q(100 * num, T), "wrong-base", "This is a percent of all the students."), (Q(100 * num, c + d), "wrong-base", "This is a percent of the students in one grade."), (Q(100 * num, b + d), "wrong-base", "This is a percent of the students who take the bus.")]
    ok = {"walk": (0, 2), "row": (1, 2), "all": (3, 4)}[ask]
    return E(f"The table shows how the students of two grades come to school. {st}{table(['', 'Walk', 'Bus', 'Total'], [['Grade 11', m(a), m(b), m(a + b)], ['Grade 12', m(c), m(d), m(c + d)], ['Total', m(a + c), m(b + d), m(T)]])}", pc(v),
             [(pc(cand[i][0]), *cand[i][1:]) for i in ok] + [(pc(100 - v), "complement"), (pc(num), "read", "That is a number of students, not a percent.")],
             f"The percent is of the {base}, and there are ${den}$ of them. $\\frac{{{num}}}{{{den}}} = {n(Q(num, den))}$, which is ${n(v)}\\%$.",
             "Which total is the group after the word “of”?", [f"Eq(100*Rational({num},{den}), {S(v)})", f"Eq({a}+{b}+{c}+{d}, {T})"])


@EE.kind("figure", 2, [("A", "B", 30, 60, 20, 80), ("1", "2", 40, 25, 60, 75), ("East", "West", 50, 80, 30, 40)])
def _(x, y, n1, p1, n2, p2):
    s = Q(n1 * p1 + n2 * p2, 100)
    v = 100 * s / (n1 + n2)
    return E(f"The table shows the results of a driving test for two groups. What percent of all the people in the two groups passed?{table(['Group', 'People', 'Passed'], [[x, m(n1), pc(p1)], [y, m(n2), pc(p2)]])}", pc(v),
             [(pc(Q(p1 + p2, 2)), "averaged"), (pc(s), "arith", "That is the number of people who passed, not the percent."), (pc(100 - v), "complement"), (pc(p1 + p2 - 100 if p1 + p2 > 100 else p1 + p2), "added-percents", "Percents of two different groups cannot be added.")],
             f"${n(Q(p1, 100))} \\cdot {n1} + {n(Q(p2, 100))} \\cdot {n2} = {n(Q(n1 * p1, 100))} + {n(Q(n2 * p2, 100))} = {n(s)}$ people passed out of ${n1 + n2}$. That is ${n(v)}\\%$.",
             "Find how many people passed in each group.", [f"Eq(100*(Rational({p1},100)*{n1}+Rational({p2},100)*{n2})/({n1}+{n2}), {S(v)})"])


@EE.kind("conceptual", 3, [(48, 20, "vase"), (36, 10, "mirror"), (63, 30, "clock")])
def _(c, p, what):
    v = c / up(p, -1)
    return E(f"A shop buys a {what} for ${c}$ dollars. It wants a profit equal to ${p}\\%$ of the selling price. What must the selling price be, in dollars?", m(v),
             [(m(c * up(p)), "wrong-base", f"Here the profit is ${p}\\%$ of the cost. It must be ${p}\\%$ of the selling price."), (m(v - c), "change-only", "That is the profit."), (m(c * up(p, -1)), "arith", "With this price the shop loses money."), (m(c + p), "arith", "The profit is a percent, not a number of dollars.")],
             f"If the selling price is $x$, the cost is the other ${100 - p}\\%$ of it: ${n(up(p, -1))}x = {c}$, so $x = {n(v)}$ dollars.",
             "Let $x$ be the selling price. What percent of $x$ is the cost?", [f"Eq(({S(v)}-{c})/{S(v)}, Rational({p},100))"])


@EE.kind("multi-step", 3, [("a bicycle", "a scooter", 70, 45, 13), ("a cat", "a dog", 50, 60, 20), ("a laptop", "a tablet", 80, 35, 5)])
def _(x, y, a, b, z):
    both = a + b + z - 100
    v = Q(100 * both, a)
    return E(f"In a survey ${a}\\%$ of the people have {x}, ${b}\\%$ have {y} and ${z}\\%$ have neither. What percent of the people with {x} also have {y}?", pc(v),
             [(pc(both), "whole-group", f"That is a percent of all the people in the survey. The question is about the people with {x}."), (pc(b), "whole-group", f"That is the percent of all the people who have {y}."), (pc(Q(100 * both, b)), "wrong-base", f"That is a percent of the people with {y}."), (pc(100 - v), "complement")],
             f"${100 - z}\\%$ have at least one of the two, so ${a} + {b} - {100 - z} = {both}$ percent have both. Of the people with {x} this is $\\frac{{{both}}}{{{a}}} = {n(v / 100)}$, which is ${n(v)}\\%$.",
             "Imagine $100$ people. How many of them have both?", [f"Eq(100*Rational({a}+{b}-(100-{z}), {a}), {S(v)})"])


# ---------------------------------------------------------------- F
FF = Part("F", 3, "Mixtures and shares that change", "Find the amount that stays the same, or add up the pure parts.",
          "Solve mixture and share problems with an equation for the pure amount.",
          "pure amount $=$ percent as a decimal $\\cdot$ whole amount.")


@FF.kind("modelling", 3, [(40, 30, 20), (24, 25, 15), (50, 40, 25)])
def _(V, p, q):
    s = Q(V * p, 100)
    x = s * 100 / q - V
    return E(f"A tank holds ${V}$ litres of a mixture that is ${p}\\%$ juice and the rest water. How many litres of water must be added so that the mixture is ${q}\\%$ juice?", m(x),
             [(m(s * 100 / q), "halfway", "That is the new total amount. The question asks for the added water."), (m(Q(V * (p - q), 100)), "wrong-base", "The new percent is taken of a larger amount, because the water is added."), (m(s), "halfway", "That is the amount of juice."), (m(V), "arith", f"Doubling the amount would halve the percent to ${n(Q(p, 2))}\\%$.")],
             f"The juice stays at ${n(Q(p, 100))} \\cdot {V} = {n(s)}$ litres. It must be ${q}\\%$ of ${V} + x$: ${n(Q(q, 100))}({V} + x) = {n(s)}$, so $x = {n(x)}$.",
             "The amount of juice does not change.", [f"Eq(Rational({p},100)*{V}/({V}+{S(x)}), Rational({q},100))"])


@FF.kind("modelling", 3, [(30, 20, 50, 30), (40, 10, 60, 35), (20, 15, 40, 30)])
def _(V, p, q, t):
    x = Q(V * (t - p), q - t)
    return E(f"A chemist has ${V}$ millilitres of a ${p}\\%$ salt solution. How many millilitres of a ${q}\\%$ salt solution must be added to get a ${t}\\%$ salt solution?", m(x),
             [(m(r1(Q(V * (q - t), t - p))) if q - t != t - p else m(2 * V), "averaged", *(("The larger amount belongs to the solution whose percent is closer to the final one.",) if q - t != t - p else (f"The final percent is exactly halfway between ${p}\\%$ and ${q}\\%$. What does that say about the two amounts?",))), (m(V + x), "halfway", "That is the total amount after mixing."), (m(Q(V * (t - p), 100)), "one-step", "That is the amount of salt that is missing. The added solution is not pure salt."), (m(Q(V * t, 100)), "one-step", f"That is ${t}\\%$ of the first ${V}$ millilitres only. The added solution also changes the total amount."), (m(Q(V, 4)), "arith")],
             f"Salt before and after: ${n(Q(p, 100))} \\cdot {V} + {n(Q(q, 100))}x = {n(Q(t, 100))}({V} + x)$. So ${n(Q(q - t, 100))}x = {n(Q(V * (t - p), 100))}$ and $x = {n(x)}$.",
             "Write an equation for the amount of salt.", [f"Eq(Rational({p},100)*{V}+Rational({q},100)*{S(x)}, Rational({t},100)*({V}+{S(x)}))"])


@FF.kind("modelling", 3, [("mushrooms", 90, 20, 40), ("apples", 80, 10, 45), ("tomatoes", 95, 20, 64)])
def _(what, w, z, M):
    dry = Q(M * (100 - w), 100)
    v = dry * 100 / (100 - z)
    return E(f"Fresh {what} are ${w}\\%$ water by mass. Dried {what} are ${z}\\%$ water. How many kilograms of dried {what} can be made from ${M}$ kilograms of fresh ones?", m(v),
             [(m(dry), "one-step", f"That is the mass without any water. Dried {what} still hold ${z}\\%$ water."), (m(Q(M * (100 - w + z), 100)), "added-percents", "The two percents are taken of different masses, so they cannot be combined."), (m(Q(M * z, 100)), "wrong-base", f"The ${z}\\%$ is a part of the dried mass, not of the fresh mass."), (m(M - dry), "complement", "That is the mass of the water in the fresh ones.")],
             f"The part that is not water stays the same: ${n(Q(100 - w, 100))} \\cdot {M} = {n(dry)}$ kilograms. It is ${100 - z}\\%$ of the dried mass, so the dried mass is $\\frac{{{n(dry)}}}{{{n(Q(100 - z, 100))}}} = {n(v)}$ kilograms.",
             "Which part does not change when the water dries out?", [f"Eq((1-Rational({z},100))*{S(v)}, (1-Rational({w},100))*{M})"])


@FF.kind("modelling", 3, [("Zara", 50, 30, 60, 70), ("Leo", 80, 60, 75, 80), ("Hana", 40, 25, 40, 55)])
def _(who, T, a, p, t):
    r, w = Q(a * p, 100), Q(T * t, 100)
    v = 100 * (w - r) / (T - a)
    assert r.q == w.q == 1
    return E(f"A quiz has ${T}$ questions. {who} answered ${p}\\%$ of the first ${a}$ questions correctly. What percent of the other ${T - a}$ questions must be correct so that the result for the whole quiz is ${t}\\%$?", pc(v),
             [(pc(2 * t - p), "averaged", f"This works only if both parts have the same number of questions."), (pc(w - r), "arith", "That is the number of questions, not the percent."), (pc(t), "whole-group", f"The first part was below ${t}\\%$, so the second part must be above it."), (pc(100 * (w - r) / T), "wrong-base", "This is a percent of the whole quiz, not of the other questions.")],
             f"In total ${n(Q(t, 100))} \\cdot {T} = {w}$ correct answers are needed, and ${n(Q(p, 100))} \\cdot {a} = {r}$ are there. The other ${w - r}$ must come from ${T - a}$ questions: $\\frac{{{w - r}}}{{{T - a}}} = {n(v / 100)}$, which is ${n(v)}\\%$.",
             "How many correct answers are still needed?", [f"Eq((Rational({p},100)*{a}+{S(v)}/100*({T}-{a}))/{T}, Rational({t},100))"])


@FF.kind("figure", 3, [([400, 300, 200, 100], 50), ([250, 350, 250, 150], 100), ([500, 200, 200, 100], -40)])
def _(v, p):
    T = sum(v)
    a = v[0]
    b = a * up(p)
    k = 100 * b / (T - a + b)
    return E(f"The bar chart shows how a family spends its money each month. The rent {'rises' if p > 0 else 'falls'} by ${abs(p)}\\%$ and all the other amounts stay the same. What percent of the new total is the rent?", pc(k),
             [(pc(100 * b / T), "wrong-base", "The total changes too, because the rent is a part of it."), (pc(Q(100 * a, T)), "read", "That is the share of the rent before the change."), (pc(abs(100 * (b - a) / T)), "change-only", "This uses only the change in the rent."), (pc(100 * b / (T - a)), "wrong-base", "This compares the rent with the other costs. The total includes the rent.")],
             f"The new rent is ${n(up(p))} \\cdot {a} = {n(b)}$ dollars. The other costs are ${T - a}$ dollars, so the new total is ${n(T - a + b)}$. $\\frac{{{n(b)}}}{{{n(T - a + b)}}} = {n(k / 100)}$, which is ${n(k)}\\%$.",
             "Find the new rent and then the new total.", [f"Eq(100*{a}*(1+Rational({p},100))/({'+'.join(map(str, v[1:]))}+{a}*(1+Rational({p},100))), {S(k)})"],
             fig=bars(["Rent", "Food", "Travel", "Other"], v, 50, "dollars"))


# ---------------------------------------------------------------- G
G = Part("G", 3, "Percents with letters", "Write every percent as a multiplier of its own base.",
         "Build and read expressions and equations with percents of unknown amounts.",
         "$x$ increased by $p\\%$ is $\\left(1 + \\frac{p}{100}\\right)x$.")


@G.kind("conceptual", 2, [("0.85", "1.06"), ("0.7", "1.08"), ("0.92", "1.05")])
def _(d, t):
    p, q = 100 * (1 - Q(d)), 100 * (Q(t) - 1)
    return E(f"The price of a phone is $x$ dollars. The expression ${t}({d}x)$ gives the amount a customer pays after a discount and then a tax. What is the discount as a percent?", pc(p),
             [(pc(100 * Q(d)), "multiplier-as-change", "That is the percent of the price that is left after the discount."), (pc(q), "one-step", "That is the tax."), (pc(100 * (1 - Q(d) * Q(t))), "halfway", "That is how much lower the final amount is than the price, with the tax included."), (pc(p / 10), "place-value")],
             f"The multiplier less than $1$ is the discount: ${d} = 1 - {n(1 - Q(d))}$, a discount of ${n(p)}\\%$. The multiplier ${t}$ is a tax of ${n(q)}\\%$.",
             "One of the two multipliers makes the amount smaller.", [f"Eq(100*(1-Rational('{d}')), {n(p)})"])


@G.kind("direct", 2, [(30, -20), (40, -25), (60, -50)])
def _(p, q):
    k = up(p) * up(q)
    return E(f"A price of $p$ dollars is increased by ${p}\\%$, and the new price is then decreased by ${-q}\\%$. Write the final price in the form $kp$, where $k$ is a decimal.", f"${n(k)}p$",
             [(f"${n(up(p + q))}p$", "added-percents"), (f"${n(up(p))}p$", "one-step", "The decrease was left out."), (f"${n(Q(p, 100) * Q(-q, 100))}p$", "change-only", "Multiply the multipliers, not the percents."), (f"${n(up(p) + up(q))}p$", "added-percents", "The multipliers were added. They must be multiplied.")],
             f"${n(up(q))} \\cdot {n(up(p))}p = {n(k)}p$.",
             "Write a multiplier for each change.", [f"Eq((x+Rational({p},100)*x)*(1-Rational({-q},100)), {S(k)}*x)"])


@G.kind("multi-step", 2, [(40, 150), (250, 30), (80, 45)])
def _(p, q):
    v = Q(p * q, 100)
    return E(f"The number $a$ is ${p}\\%$ of $b$, and $b$ is ${q}\\%$ of $c$. All three numbers are positive. What percent of $c$ is $a$?", pc(v),
             [(pc(p + q), "added-percents", "A percent of a percent is found by multiplying."), (pc(Q(100 * p, q)), "arith", "The multipliers must be multiplied, not divided."), (pc(Q(100 * q, p)), "arith", "The multipliers must be multiplied, not divided."), (pc(v / 10), "place-value")],
             f"$a = {n(Q(p, 100))}b$ and $b = {n(Q(q, 100))}c$, so $a = {n(Q(p, 100))} \\cdot {n(Q(q, 100))}c = {n(v / 100)}c$. That is ${n(v)}\\%$ of $c$.",
             "Write $a$ in terms of $b$, and $b$ in terms of $c$.", [f"Eq(100*Rational({p},100)*Rational({q},100), {S(v)})"])


@G.kind("multi-step", 3, [(20, 20), (50, 25), (10, 45)])
def _(p, q):
    k = up(p) / up(q, -1)
    return E(f"When the positive number $x$ is increased by ${p}\\%$, the result is the same as when $y$ is decreased by ${q}\\%$. By what percent is $y$ greater than $x$?", pc(100 * (k - 1)),
             [(pc(100 * k), "multiplier-as-change", "That is what percent $y$ is of $x$."), (pc(p + q), "added-percents", "The two percents are taken of different numbers."), (pc(100 * (up(p) * up(q) - 1)), "added-back", f"Divide by ${n(up(q, -1))}$. Multiplying by ${n(up(q))}$ does not undo the decrease."), (pc(100 * (1 - 1 / k)), "wrong-base", "That is by what percent $x$ is less than $y$.")],
             f"${n(up(p))}x = {n(up(q, -1))}y$, so $y = \\frac{{{n(up(p))}}}{{{n(up(q, -1))}}}x = {n(k)}x$. So $y$ is ${n(100 * (k - 1))}\\%$ greater than $x$.",
             "Write an equation with a multiplier on each side.", [f"Eq(100*(solve((1+Rational({p},100))-(1-Rational({q},100))*x, x)[0]-1), {S(100 * (k - 1))})"])


@G.kind("conceptual", 3, [("A price rises by $p\\%$ and then falls by $p\\%$, where $0 < p < 100$. The final price is lower than the starting price", "Always", "The multiplier is $\\left(1 + \\frac{p}{100}\\right)\\left(1 - \\frac{p}{100}\\right) = 1 - \\left(\\frac{p}{100}\\right)^2$, which is less than $1$."),
                           ("Anna is paid $p\\%$ more than Ben, where $p > 0$. Then Ben is paid $p\\%$ less than Anna", "Never", "The difference is the same number of dollars, but Anna's pay is larger than Ben's. So it is a smaller percent of Anna's pay."),
                           ("A price rises by $20\\%$ and then falls by $p\\%$, where $0 < p < 100$. The final price is lower than the starting price", "Sometimes", "With $p = 10$ the multiplier is $1.2 \\cdot 0.9 = 1.08$, which is higher. With $p = 50$ it is $1.2 \\cdot 0.5 = 0.6$, which is lower.")])
def _(s, r, why):
    w = [(f"{x} true", "arith", "Test the statement with $100$ dollars and a few values of $p$.") for x in ("Always", "Sometimes", "Never") if x != r] + [("Only true for whole percents", "arith", "It does not matter whether $p$ is a whole number.")]
    return E(f"Is this statement always true, sometimes true or never true? “{s}.”", f"{r} true", w, why, "Take a starting amount of $100$ dollars and try a small and a large value of $p$.", None)


# ---------------------------------------------------------------- H
H = Part("H", 3, "Deals, fees and rates", "Take a simple starting amount, or name it with a letter, and follow the money.",
         "Set up and solve longer percent problems from everyday life.",
         "When no amount is given, use $100$ or a letter for it.")


@H.kind("reverse", 3, [(5, 2000, 8, 220), (4, 3000, 10, 320), (10, 1000, 15, 250)])
def _(p, c, q, e):
    first = Q(c * p, 100)
    v = c + (e - first) * 100 / q
    return E(f"The table shows the commission a salesperson earns on the sales of one week. Last week the commission was ${e}$ dollars. What were the sales, in dollars?{table(['Sales', 'Commission'], [[f'first ${c}$ dollars', pc(p)], [f'every dollar above ${c}$', pc(q)]])}", m(v),
             [(m(v - c), "halfway", f"That is only the part of the sales above ${c}$ dollars."), (m(Q(100 * e, p)), "one-step", f"The rate of ${p}\\%$ is only for the first ${c}$ dollars."), (m(r1(Q(100 * e, q))), "one-step", f"The first ${c}$ dollars have the lower rate."), (m(r1(Q(100 * e, p + q))), "added-percents", "The two rates are for different parts of the sales.")],
             f"The first ${c}$ dollars give ${n(first)}$ dollars. The other ${n(e - first)}$ dollars are ${q}\\%$ of the sales above ${c}$: $\\frac{{{n(e - first)}}}{{{n(Q(q, 100))}}} = {n(v - c)}$. The total is ${n(v)}$ dollars.",
             f"How much commission do the first ${c}$ dollars give?", [f"Eq(Rational({p},100)*{c}+Rational({q},100)*({S(v)}-{c}), {e})"])


@H.kind("modelling", 2, [(3, 100, "soap bars"), (4, 50, "notebooks"), (1, 70, "pizzas")])
def _(k, r, what):
    v = Q(r, k + 1)
    off = "is free" if r == 100 else f"is ${r}\\%$ off"
    pay = k + up(r, -1)
    s = f"A shop sells {what} that all cost the same. If a customer buys ${k}$ at the full price, one more {off}. A customer takes ${k + 1}$ with this deal. What is the discount on the whole purchase, as a percent?"
    return E(s, pc(v),
             [(pc(r), "wrong-base", "That is the discount on one item only."), (pc(r / pay), "wrong-base", f"This compares the saving with the price paid. Compare it with the full price of {'both' if k == 1 else f'all ${k + 1}$'} items."), (pc(100 - v), "complement", "That is the percent of the normal cost that is paid."), (pc(k + 1), "arith")],
             f"At the full price ${k + 1}$ items cost ${k + 1}p$. With the deal they cost ${n(pay)}p$, so ${n(Q(r, 100)) if r < 100 else ''}p$ is saved. $\\frac{{{n(Q(r, 100))}}}{{{k + 1}}} = {n(v / 100)}$, which is ${n(v)}\\%$.",
             f"Compare the cost with the deal and the normal cost of ${k + 1}$ items.", [f"Eq(100*(1-({k}+1-Rational({r},100))/({k}+1)), {S(v)})"])


@H.kind("compare", 3, [("cereal", 25, -10), ("rice", 60, -20), ("coffee", 20, 8)])
def _(what, p, q):
    k = up(q) / up(p)
    v = 100 * (1 - k)
    return E(f"A new pack of {what} holds ${p}\\%$ more than the old pack, and its price is ${abs(q)}\\%$ {'higher' if q > 0 else 'lower'}. By what percent is the price per gram lower than before?", pc(v),
             [(pc(p - q), "added-percents", "The price per gram is a quotient, so the percents cannot be added or subtracted."), (pc(100 * k), "multiplier-as-change"), (pc(abs(100 * (up(p) * up(q) - 1))), "arith", "The price must be divided by the amount, not multiplied."), (pc(100 * (1 / k - 1)), "wrong-base", "This compares with the new price per gram, not with the old one.")],
             f"The price per gram is price divided by mass, so it is multiplied by $\\frac{{{n(up(q))}}}{{{n(up(p))}}} = {n(k)}$. It is ${n(v)}\\%$ lower.",
             "Take an old pack of $100$ grams for $100$ cents.", [f"Eq(100*(1-(1+Rational({q},100))/(1+Rational({p},100))), {S(v)})"])


@H.kind("multi-step", 3, [(63, 20, 10), (40, 50, 20), (56, 25, 30)])
def _(c, p, f):
    v = c * up(p) / up(f, -1)
    return E(f"It costs Nadia ${c}$ dollars to make a table. She sells it on a website that keeps ${f}\\%$ of the selling price. What selling price, in dollars, leaves her with a profit of ${p}\\%$ of her cost?", m(v),
             [(m(c * up(p)), "one-step", "That is the amount she must receive. The website takes its part of the selling price first."), (m(c * up(p) * up(f)), "added-back", f"The fee is ${f}\\%$ of the selling price, not of the amount she receives."), (m(c * up(p + f)), "added-percents", "The two percents are taken of different amounts."), (m(c / up(f, -1)), "one-step", "With this price she only gets her cost back.")],
             f"She must receive ${n(up(p))} \\cdot {c} = {n(c * up(p))}$ dollars. This is ${100 - f}\\%$ of the selling price: ${n(up(f, -1))}x = {n(c * up(p))}$, so $x = {n(v)}$ dollars.",
             "How much must she receive after the fee?", [f"Eq(({S(v)}*(1-Rational({f},100))-{c})/{c}, Rational({p},100))"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, "Challenge", "Use a letter for the unknown percent and write one equation.",
         "Solve percent problems in which the unknown is itself a share or a rate.",
         "Take the whole as $1$ or $100$ and write the equation for the overall result.")


@Z.kind("reverse", 4, [(64, 44, 56), (80, 50, 62), (35, 75, 45)])
def _(a, b, t):
    v = Q(100 * (t - b), a - b)
    return E(f"In a survey, ${a}\\%$ of the women and ${b}\\%$ of the men like a new logo. Of all the women and men together, ${t}\\%$ like it. What percent of the people in the survey are women?", pc(v),
             [(pc(100 - v), "complement", "That is the percent of men."), (pc(50), "averaged", f"With equal groups the overall result would be ${n(Q(a + b, 2))}\\%$."), (pc(Q(100 * t, a + b)), "added-percents", "Percents of two different groups cannot be added."), (pc(abs(a - t)), "arith", "That is only a difference of two of the percents.")],
             f"Let $w$ be the part of the people who are women. Then ${n(Q(a, 100))}w + {n(Q(b, 100))}(1 - w) = {n(Q(t, 100))}$, so ${n(Q(a - b, 100))}w = {n(Q(t - b, 100))}$ and $w = {n(v / 100)}$. That is ${n(v)}\\%$.",
             "If women are the part $w$ of all the people, men are the part $1 - w$.", [f"Eq(solve(Rational({a},100)*x+Rational({b},100)*(1-x)-Rational({t},100), x)[0]*100, {S(v)})"])


@Z.kind("reverse", 4, [(4, 20), (9, 30), (25, 50)])
def _(t, r):
    return E(f"A price rises by $r\\%$ and then falls by $r\\%$, where $r > 0$. The final price is ${t}\\%$ lower than the starting price. What is the value of $r$?", m(r),
             [(m(Q(t, 2)), "averaged", "The two changes nearly cancel, so $r$ is much larger than the final loss."), (m(t), "one-step", f"Test $r = {t}$ with a price of $100$ dollars."), (m(min(2 * r, 75)), "arith", f"With $r = {min(2 * r, 75)}$ the final price would be ${n(Q(min(2 * r, 75) ** 2, 100))}\\%$ lower."), (m(100 - t), "multiplier-as-change", "That is the final price as a percent of the starting price.")],
             f"$\\left(1 + \\frac{{r}}{{100}}\\right)\\left(1 - \\frac{{r}}{{100}}\\right) = {n(up(t, -1))}$, so $1 - \\frac{{r^2}}{{100^2}} = {n(up(t, -1))}$ and $\\frac{{r}}{{100}} = {n(Q(r, 100))}$. So $r = {r}$.",
             "The product of the two multipliers is a difference of squares.", [f"Eq((1+Rational({r},100))*(1-Rational({r},100)), 1-Rational({t},100))", f"{r} > 0"])


@Z.kind("multi-step", 4, [(20, 50, 4), (10, 80, 5), (30, 90, 15)])
def _(V, p, d):
    k = 1 - Q(d, V)
    v = p * k * k
    return E(f"A container holds ${V}$ litres of {'an' if p == 80 else 'a'} ${p}\\%$ syrup solution. A worker takes out ${d}$ litres, replaces them with water and mixes well. Then the worker does the same once more. What percent of the final mixture is syrup?", pc(v),
             [(pc(p * k), "one-step", "That is the percent after the first time only."), (pc(p * (1 - 2 * Q(d, V))), "same-amount", "The second time the solution is already weaker, so less syrup is taken out."), (pc(p * k ** 3), "arith", "That would be the result after three times."), (pc(100 * k * k), "halfway", "That is the percent of the syrup that is left, not the percent of syrup in the mixture.")],
             f"Each time $\\frac{{{V - d}}}{{{V}}} = {n(k)}$ of the syrup stays, and the volume is ${V}$ litres again. So the percent becomes ${p} \\cdot {n(k)}^2 = {n(v)}$.",
             "What part of the syrup stays in the container each time?", [f"Eq({p}*(1-Rational({d},{V}))**2, {S(v)})"])


@Z.kind("multi-step", 4, [("scarves", 50, 60, 40), ("shoes", 40, 50, 25), ("toys", 60, 75, 50)])
def _(what, u, s, d):
    k = Q(s, 100) * up(u) + (1 - Q(s, 100)) * up(u) * up(d, -1)
    v = 100 * (k - 1)
    return E(f"A shop sets the price of its {what} ${u}\\%$ above cost. It sells ${s}\\%$ of them at this price and the rest at a discount of ${d}\\%$ from this price. All the {what} cost the shop the same. What is the total profit as a percent of the total cost?", pc(v),
             [(pc(u), "one-step", "That would be the profit without the discount."), (pc(100 * k), "multiplier-as-change", "That is the total income as a percent of the cost."), (pc(u - Q((100 - s) * d, 100)), "wrong-base", "The discount is a percent of the raised price, not of the cost."), (pc(abs(100 * (up(u) * up(d, -1) - 1))), "one-step", "This is about the discounted items only.")],
             f"Let each item cost $1$ dollar. The income per item is ${n(Q(s, 100))} \\cdot {n(up(u))} + {n(1 - Q(s, 100))} \\cdot {n(up(u))} \\cdot {n(up(d, -1))} = {n(k)}$ dollars. The profit is ${n(v)}\\%$ of the cost.",
             "Let each item cost $1$ dollar and find the average income per item.", [f"Eq(100*((1+Rational({u},100))*(Rational({s},100)+(1-Rational({s},100))*(1-Rational({d},100)))-1), {S(v)})"])


PARTS = [A, B, C, D, EE, FF, G, H, Z]
