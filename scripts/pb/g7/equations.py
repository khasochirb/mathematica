# -*- coding: utf-8 -*-
"""Grade 7 · Equations and inequalities.

Skill: simplify an expression with negative terms, solve px + q = r and
p(x + q) = r with whole, fraction and decimal numbers, solve one-variable
inequalities, and turn a story into one of these.
What goes wrong: a minus before a bracket changes only the first term, only one
term is divided, x and plain numbers are combined, the inequality is not
reversed after dividing by a negative (or is reversed for no reason), and the
answer to a story is not rounded to fit the story.
Can do it: reads a story, decides between an equation and an inequality, solves
it, and answers in the units of the story.
"""
import math
from decimal import Decimal

from bank_kit import big, br, dec, F, ineq_line, lin, P, Part, rat, S, sg, table, W, WHY
from sympy import Rational as Q

UNIT, PREFIX = "equations-and-inequalities", "g7-eq"
TITLE = ("Тэгшитгэл ба тэнцэтгэл биш", "Equations & Inequalities")
BLURB = ("Төсөөтэй гишүүдийг нэгтгэх, хаалт нээх, хоёр алхамт тэгшитгэл ба тэнцэтгэл биш бодох, өгүүлбэртэй бодлогод тэгшитгэл зохиох.",
         "Combining like terms, opening brackets, solving two-step equations and inequalities, and writing them from stories.")
MASTERY = {
    "skill": ("$px + q = r$, $p(x + q) = r$ хэлбэрийн тэгшитгэл ба нэг хувьсагчтай тэнцэтгэл бишийг бодож, бодлогын нөхцөлөөр өөрөө зохионо.",
              "Solve equations $px + q = r$ and $p(x + q) = r$ and one-variable inequalities, and write them from a story."),
    "mistakes": [
        ("Хаалтын өмнөх сөрөг тоогоор зөвхөн эхний гишүүнийг үржүүлэх.", "Multiplying only the first term in a bracket by the negative in front."),
        ("$x$-тэй гишүүнийг сул гишүүнтэй нэгтгэх.", "Combining an $x$ term with a plain number."),
        ("Хоёр талыг хуваахдаа нэг гишүүнийг хуваалгүй орхих.", "Leaving one term undivided when dividing both sides."),
        ("Сөрөг тоонд хуваахад тэнцэтгэл бишийн тэмдгийг эргүүлэхгүй орхих.", "Not reversing an inequality when dividing by a negative."),
        ("Бодлогын хариуг буруу тал руу тоймлох.", "Rounding the answer to a story the wrong way."),
    ],
    "canDo": ("Өгүүлбэртэй бодлогод тэгшитгэл, тэнцэтгэл бишийн аль тохирохыг сонгож, бодоод, хариуг нэгжтэй нь бичнэ.",
              "Decide whether a story needs an equation or an inequality, solve it, and answer with units."),
}
WHY.update({
    "sign-lost": ("Тэмдэг алдагдсан байна.", "A sign was lost."),
    "distribute-first-term-only": ("Хаалтын өмнөх тоогоор хаалт доторх гишүүн бүрийг үржүүлнэ.", "The number in front multiplies every term in the bracket."),
    "distribute-sign": ("Хаалт нээхэд хоёр дахь гишүүний тэмдэг буруу гарчээ.", "The sign of the second term is wrong after opening the bracket."),
    "unlike-terms": ("$x$-тэй гишүүнийг сул гишүүнтэй нэгтгэж болохгүй.", "A term with $x$ cannot be combined with a plain number."),
    "wrong-inverse": ("Урвуу үйлдлийг буруу сонгожээ: нэмснийг хасаж, хассаныг нэмж буцаана.", "The wrong inverse was used: undo adding by subtracting and subtracting by adding."),
    "forgot-to-divide": ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$."),
    "divided-one-term": ("Хоёр талын гишүүн бүрийг хуваах ёстой.", "Every term on both sides has to be divided."),
    "multiplied-one-term": ("Хоёр талын гишүүн бүрийг үржүүлэх ёстой.", "Every term on both sides has to be multiplied."),
    "not-flipped": ("Сөрөг тоонд хуваахад тэнцэтгэл бишийн тэмдэг эргэнэ.", "Dividing by a negative reverses the inequality."),
    "flipped-needlessly": ("Эерэг тоонд хуваахад тэнцэтгэл бишийн тэмдэг эргэхгүй.", "Dividing by a positive does not reverse the inequality."),
    "boundary": ("Захын тоо шийдэд орох эсэхийг шалгаарай.", "Check whether the end value counts."),
    "wrong-side": ("Шийд захын тооны нөгөө талд байна.", "The solutions are on the other side of the end value."),
    "wrong-rounding": ("Бодлогын нөхцөлд тохируулж, зөв тал руу тоймлоорой.", "Round the way the story needs."),
    "missed-fixed": ("Тогтмол хэсгийг тооцоогүй байна.", "The fixed part was left out."),
    "swap-rate-fixed": ("Тогтмол хэсэг ба нэгжийн үнийг сольжээ.", "The fixed part and the price for one were swapped."),
    "partial-answer": ("Энэ нь завсрын хариу. Бодлого өөр зүйл асуусан.", "That is a halfway result. The question asks for something else."),
    "one-step-off": ("Нэг нэгжээр зөрсөн байна.", "One out."),
    "wrong-operation": ("Үйлдлээ буруу сонгожээ.", "The wrong operation was used."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ нь энд гарсан алдаа биш.", "That is not the mistake made here."),
})
FLIP = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}
PY = {"<": "<", ">": ">", "\\le": "<=", "\\ge": ">="}
SOFT = {"<": "\\le", ">": "\\ge", "\\le": "<", "\\ge": ">"}


# --- numbers and expressions ------------------------------------------------


def dlin(m, b, x="x"):
    """mx + b with decimal numbers."""
    m, b = Q(m), Q(b)
    t = x if m == 1 else "-" + x if m == -1 else dec(m) + x
    return t if b == 0 else f"{t} {'-' if b < 0 else '+'} {dec(abs(b))}"


def back(m, b, x="x"):
    """The same expression with the plain number first: 5 - 3x."""
    t = "" if abs(m) == 1 else rat(abs(Q(m)))
    return f"{rat(b)} {'-' if m < 0 else '+'} {t}{x}"


def num(v):
    return f"${rat(v)}$"


def ineq(s, v, x="x"):
    return f"${x} {s} {rat(v)}$"


def solved(p, q, r, x, var="x"):
    """The check that x solves px + q = r."""
    return f"Eq({S(p)}*{S(x)} + {S(q)}, {S(r)})"


def isolve(p, q, s, r, end, res):
    """Checks for px + q (s) r being the same as x (res) end: the end value, and one point each side."""
    o = [f"Eq({S(p)}*{S(end)} + {S(q)}, {S(r)})"]
    for d in (-1, 1):
        v = end + d
        inside = eval(f"d {PY[res][0]} 0")  # noqa: S307 - our own string
        o.append(f"Eq({S(p)}*{S(v)} + {S(q)} {PY[s]} {S(r)}, {inside})")
    return o


# --- figures ----------------------------------------------------------------
def geo(pts, objs, hide, height=130):
    return {"mode": "geo", "geo": {"points": [{"id": i, "x": round(float(x), 3), "y": round(float(y), 3), "label": l} for i, x, y, l in pts], "objects": objs, "hidePoints": hide, "height": height}}


def shape(corners, labels, height=150):
    """A polygon whose sides carry labels (None for no label)."""
    pts = [(f"p{i}", x, y, "") for i, (x, y) in enumerate(corners)]
    n = len(pts)
    return geo(pts, [{"kind": "segment", "from": f"p{i}", "to": f"p{(i+1) % n}", **({"label": l.replace("-", "−")} if l else {})} for i, l in enumerate(labels)], [p[0] for p in pts], height)


def rect(w, h):
    return shape([(0, 0), (5, 0), (5, 2.6), (0, 2.6)], [w, h, None, None])


def bar(parts, total):
    """A bar cut into labelled parts, with the total underneath. parts: [(label, width)]."""
    pts, objs, x = [], [], 0.0
    for i, (l, w) in enumerate(parts):
        pts += [(f"a{i}", x, 0, ""), (f"b{i}", x, 1, ""), (f"m{i}", x + 0.02, 0.62, ""), (f"n{i}", x + w - 0.02, 0.62, "")]
        objs += [{"kind": "segment", "from": f"a{i}", "to": f"b{i}"}]
        x += w
    pts += [("ae", x, 0, ""), ("be", x, 1, ""), ("ta", 0, -0.55, ""), ("tb", x, -0.55, "")]
    pts += [("t1", 0, -0.75, ""), ("t2", 0, -0.35, ""), ("t3", x, -0.75, ""), ("t4", x, -0.35, "")]
    ids = [f"b{i}" for i in range(len(parts))] + ["be"]
    objs += [{"kind": "segment", "from": "ae", "to": "be"}, {"kind": "segment", "from": "a0", "to": "ae"}]
    objs += [{"kind": "segment", "from": ids[i], "to": ids[i + 1], "label": parts[i][0]} for i in range(len(parts))]
    objs += [{"kind": "segment", "from": "ta", "to": "tb", "label": total}, {"kind": "segment", "from": "t1", "to": "t2"}, {"kind": "segment", "from": "t3", "to": "t4"}]
    return geo(pts, objs, [p[0] for p in pts], 150)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Илэрхийлэл хялбарчлах", "Simplifying expressions"),
         ("Төсөөтэй гишүүдийг нэгтгэнэ. Тэмдэг нь гишүүнээ дагана.", "Combine like terms. A sign travels with its term."),
         ("Сөрөг коэффициенттэй төсөөтэй гишүүдийг нэгтгэх, хаалт нээх.", "Combine like terms with negative coefficients and open brackets."),
         ("Эхлээд хаалтаа нээнэ, дараа нь төсөөтэй гишүүдийг нэгтгэнэ.", "Open the brackets first, then combine like terms."))


@A.kind("direct", 1, [(3, 2, -5, 7), (-4, -6, 1, -3), (2, -9, 6, 4)])
def _(a, b, c, d):
    m, n = a + c, b + d
    e = f"{lin(a, b)} {'-' if c < 0 else '+'} {lin(abs(c), d)}"
    return P(f"${e}$ илэрхийллийг хялбарчлаарай.", f"Simplify ${e}$.", f"${lin(m, n)}$",
             [(f"${lin(-m, n)}$", "sign-lost"), (f"${lin(m, -n)}$", "sign-lost"), (f"${lin(m + n, 0)}$", "unlike-terms"), (f"${lin(a - c, n)}$", "sign-lost")],
             (f"${a}x {sg(c)}x = {lin(m, 0)}$, ${b} {sg(d)} = {n}$.",) * 2, ("$x$-тэй гишүүдийг, мөн сул гишүүдийг тус тусад нь нэмээрэй.", "Add the $x$ terms and the plain numbers separately."),
             [f"Eq(expand({a}*x + ({b}) + ({c})*x + ({d}) - (({m})*x + ({n}))), 0)"])


@A.kind("direct", 1, [(-2, 1, -4), (-1, 3, -7), (-5, -2, 3)])
def _(k, a, b):
    e = f"{'-' if k == -1 else k}({lin(a, b)})"
    m, n = k * a, k * b
    return P(f"${e}$ илэрхийллийн хаалтыг нээгээрэй.", f"Open the bracket in ${e}$.", f"${lin(m, n)}$",
             [(f"${lin(m, b)}$", "distribute-first-term-only"), (f"${lin(m, -n)}$", "distribute-sign"), (f"${lin(-m, n)}$", "sign-lost"), (f"${lin(-m, -n)}$", "sign-lost")],
             (f"${k} \\cdot {br(a)}x = {lin(m, 0)}$, ${k} \\cdot {br(b)} = {n}$." if a != 1 else f"${k} \\cdot x = {lin(m, 0)}$, ${k} \\cdot {br(b)} = {n}$.",) * 2,
             ("Гадна талын тоогоор хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "The number outside multiplies both terms."), [f"Eq(expand({k}*({a}*x + ({b})) - (({m})*x + ({n}))), 0)"])


@A.kind("direct", 2, [(Q(1, 2), Q(-3, 4), Q(1, 4)), (Q(-2, 3), Q(1, 6), Q(-5)), (Q(2, 5), Q(-7, 10), Q(3))])
def _(a, b, c):
    m = a + b
    e = f"{rat(a)}x {sg(b)}x {sg(c)}"
    n = max(a.q, b.q)
    return P(f"${e}$ илэрхийллийг хялбарчлаарай.", f"Simplify ${e}$.", f"${lin(m, c)}$",
             [(f"${lin(-m, c)}$", "sign-lost"), (f"${lin(a - b, c)}$", "sign-lost"), (f"${lin(m, -c)}$", "sign-lost"), (f"${lin(m + c, 0)}$", "unlike-terms")],
             (f"${rat(a)} {sg(b)} = {rat(m)}$ тул ${lin(m, c)}$.", f"${rat(a)} {sg(b)} = {rat(m)}$, so it is ${lin(m, c)}$."), (f"Коэффициентуудын ерөнхий хуваарь нь ${n}$.", f"The coefficients have the common denominator ${n}$."),
             [f"Eq(expand(({S(a)} + {S(b)})*x + {S(c)} - ({S(m)}*x + {S(c)})), 0)"])


@A.kind("figure", 2, [("r", (2, -3), (1, 4)), ("t", (3, 1), (2, -5), (2, 7)), ("r", (4, 1), (1, -2))])
def _(sh, *sides):
    k = 2 if sh == "r" else 1
    m, n = k * sum(s[0] for s in sides), k * sum(s[1] for s in sides)
    lb = [lin(*s) for s in sides]
    fig = rect(lb[0], lb[1]) if sh == "r" else shape([(0, 0), (6, 0), (2, 3)], lb)
    nm = ("Тэгш өнцөгтийн", "rectangle") if sh == "r" else ("Гурвалжны", "triangle")
    h = m // 2, n // 2
    return P(f"{nm[0]} периметрийг $x$-ээр илэрхийлж, хялбарчлаарай.", f"Write the perimeter of the {nm[1]} in terms of $x$ and simplify.", f"${lin(m, n)}$",
             [(f"${lin(h[0], h[1])}$" if sh == "r" else f"${lin(m - sides[2][0], n - sides[2][1])}$", "partial-answer", ("Бүх талыг нэмээгүй байна.", "Not all the sides were added.")), (f"${lin(m, -n)}$", "sign-lost"), (f"${lin(m + n, 0)}$", "unlike-terms"), (f"${lin(m, k * sum(abs(s[1]) for s in sides))}$", "sign-lost")],
             (f"${' + '.join(f'({l})' for l in lb)} = {lin(m // k, n // k)}$" + (f". Хоёр дахин авбал ${lin(m, n)}$." if k == 2 else "."), f"${' + '.join(f'({l})' for l in lb)} = {lin(m // k, n // k)}$" + (f". Twice this is ${lin(m, n)}$." if k == 2 else ".")),
             ("Периметр нь бүх талын уртын нийлбэр.", "The perimeter is the sum of all the sides."), [f"Eq(expand({k}*({' + '.join(f'{a}*x + ({b})' for a, b in sides)}) - ({m}*x + ({n}))), 0)"], fig=fig)


@A.kind("multi-step", 2, [(4, 3, 2, -1), (7, 2, 1, -5), (-1, 4, 3, -2)])
def _(c, k, a, b):
    e = f"{c} - {k}({lin(a, b)})"
    m, n = -k * a, c - k * b
    return P(f"${e}$ илэрхийллийг хялбарчлаарай.", f"Simplify ${e}$.", f"${lin(m, n)}$",
             [(f"${lin(m, c + k*b)}$", "distribute-sign"), (f"${lin((c-k)*a, (c-k)*b)}$", "wrong-operation", (f"Үржүүлэх үйлдлийг хасахаас түрүүлж хийнэ.", "Multiply before subtracting.")), (f"${lin(m, c + b)}$", "distribute-first-term-only"), (f"${lin(-m, n)}$", "sign-lost")],
             (f"${e} = {c} {sg(m)}x {sg(-k*b)} = {lin(m, n)}$.",) * 2, (f"Хаалтыг $-{k}$ тоогоор үржүүлж нээнэ.", f"Open the bracket by multiplying by $-{k}$."), [f"Eq(expand({c} - {k}*({a}*x + ({b})) - (({m})*x + ({n}))), 0)"])


@A.kind("reverse", 2, [((3, -5), (-1, 2)), ((-2, 7), (4, 1)), ((5, 4), (5, -3))])
def _(f, g):
    m, n = g[0] - f[0], g[1] - f[1]
    return P(f"${lin(*f)}$ илэрхийлэл дээр ямар илэрхийлэл нэмбэл ${lin(*g)}$ гарах вэ?", f"What must be added to ${lin(*f)}$ to give ${lin(*g)}$?", f"${lin(m, n)}$",
             [(f"${lin(f[0]+g[0], f[1]+g[1])}$", "wrong-operation", ("Нэмсэн байна. Гарах илэрхийллээс анхныхыг хасна.", "They were added. Subtract the first from the result.")), (f"${lin(-m, -n)}$", "wrong-operation", ("Хасах дарааллыг сольжээ.", "The subtraction is the wrong way round.")), (f"${lin(m, g[1]+f[1])}$", "distribute-sign"), (f"${lin(m, n + 1)}$", "arith")],
             (f"${lin(*g)} - ({lin(*f)}) = {lin(*g)} {sg(-f[0])}x {sg(-f[1])} = {lin(m, n)}$.",) * 2, ("Гарах илэрхийллээс анхныхыг хасаарай.", "Subtract the first expression from the result."),
             [f"Eq(expand({f[0]}*x + ({f[1]}) + ({m})*x + ({n}) - (({g[0]})*x + ({g[1]}))), 0)"])


@A.kind("compare", 3, [(5, 1, 2, 3, "5 - (2x - 3)", "8 - 2x", True), (4, 1, 3, 2, "4 - (3x - 2)", "2 - 3x", False), (1, 2, 1, 3, "1 - 2(x - 3)", "7 - 2x", True)])
def _(c, k, a, b, e, g, same):
    n = c + k * b
    m = -k * a
    ok, no = ("Тийм", "yes"), ("Үгүй", "no")
    A1, A0 = (ok, no) if same else (no, ok)
    f = back(m, n)
    w = back(m, c - k * b)
    j = lambda t, v: (f"{t[0]}, ${v}$", f"{t[1]}, ${v}$")
    return P(f"${e}$ ба ${g}$ илэрхийлэл $x$-ийн бүх утганд тэнцүү юу? Эхнийхийг хялбарчилж үндэслээрэй.", f"Are ${e}$ and ${g}$ equal for every $x$? Simplify the first to show it.", j(A1, f),
             [(j(A0, w), "distribute-sign"), (j(A0, f), "wrong-reason", ("Хялбарчилсан хэлбэрийг хоёр дахь илэрхийлэлтэй дахин жишээрэй.", "Compare the simplified form with the second expression again.")), (j(A1, w), "distribute-sign")],
             (f"${e} = {c} {sg(m)}x + {k*b} = {f}$. Энэ нь ${g}$ илэрхийлэлтэй {'ижил' if same else 'ижил биш'}.", f"${e} = {c} {sg(m)}x + {k*b} = {f}$. This is {'the same as' if same else 'not the same as'} ${g}$."),
             ("Хаалт нээхэд хоёр дахь гишүүн ямар тэмдэгтэй болох вэ?", "What sign does the second term get when the bracket opens?"), [f"Eq(expand({c} - {k}*({a}*x - {b}) - ({n} + ({m})*x)), 0)", f"{'Eq' if same else 'Ne'}(({c} - {k}*({a}*7 - {b})), {g.replace('x', '*7')})"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Хоёр алхамт тэгшитгэл", "Two-step equations"),
         ("Эхлээд сул гишүүнийг нөгөө талд гаргаж, дараа нь коэффициентод хуваана.", "Move the plain number first, then divide by the coefficient."),
         ("Нэмэх, үржүүлэх үйлдлийг урвуу дарааллаар нь буцааж тэгшитгэл бодох.", "Solve an equation by undoing the operations in reverse order."),
         ("Хоёр талд ижил үйлдэл хийнэ. Олсон шийдээ орлуулж шалгана.", "Do the same thing to both sides. Substitute the solution to check."))


def eqw(p, q, r, v="x"):
    """Wrong solutions of px + q = r, where the unknown is v."""
    return [(num(Q(r + q, p)), "wrong-inverse"), (num(-Q(r - q, p)), "sign-lost"), (num(r - q), "forgot-to-divide", (f"${v}$-ийн коэффициентод хуваах үлджээ.", f"It still has to be divided by the coefficient of ${v}$.")), (num(Q(r, p) - q), "divided-one-term"), (num((r - q) * p), "wrong-operation", ("Коэффициентод хуваахын оронд үржүүлжээ.", "Multiplied by the coefficient instead of dividing."))]


@B.kind("direct", 1, [(2, 3, 13, "x"), (5, -4, -29, "y"), (3, 10, -8, "m")])
def _(p, q, r, v):
    x = Q(r - q, p)
    return P(f"${lin(p, q, v)} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${lin(p, q, v)} = {r}$.", f"${v} = {x}$", [(f"${v} = {w[0][1:-1]}$", *w[1:]) for w in eqw(p, q, r, v)],
             (f"${p}{v} = {r} {sg(-q)} = {r-q}$, ${v} = {x}$.",) * 2, (f"Эхлээд {'нэмсэн' if q > 0 else 'хассан'} тоог буцаагаарай.", f"First undo the {'addition' if q > 0 else 'subtraction'}."), [solved(p, q, r, x)])


@B.kind("direct", 2, [(17, 5, -3), (-6, 8, -2), (-20, -2, -6)])
def _(r, q, p):
    x = Q(r - q, p)
    return P(f"${r} = {back(p, q, 'n')}$ тэгшитгэлээс $n$-ийг олоорой.", f"Find $n$ if ${r} = {back(p, q, 'n')}$.", f"$n = {x}$", [(f"$n = {w[0][1:-1]}$", *w[1:]) for w in eqw(p, q, r, "n")],
             (f"${r} {sg(-q)} = {lin(p, 0, 'n')}$, ${r-q} = {lin(p, 0, 'n')}$, $n = {x}$.",) * 2, ("Хувьсагч баруун талд байсан ч адил бодно. Коэффициент сөрөг байна.", "It works the same with the variable on the right. The coefficient is negative."), [solved(p, q, r, x)])


@B.kind("direct", 2, [(5, -2, 4), (-3, 7, 5), (4, 6, 1)])
def _(d, q, r):
    x = (r - q) * d
    e = f"{F('x', d)}" if d > 0 else f"-{F('x', -d)}"
    return P(f"${e} {sg(q)} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${e} {sg(q)} = {r}$.", f"$x = {x}$",
             [(f"$x = {rat(Q(r - q, d))}$", "wrong-operation", ("Хуваасныг үржүүлж буцаана.", "Undo the division by multiplying.")), (f"$x = {(r + q) * d}$", "wrong-inverse"), (f"$x = {-x}$", "sign-lost"), (f"$x = {r * d - q}$", "multiplied-one-term")],
             (f"${e} = {r-q}$, $x = {r-q} \\cdot {br(d)} = {x}$.",) * 2, ("Хуваасныг юугаар буцаах вэ?", "What undoes a division?"), [f"Eq({S(x)}/({d}) + ({q}), {r})"])


@B.kind("figure", 1, [(3, 5, 26), (4, 9, 41), (2, 14, 40)])
def _(k, q, t):
    x = Q(t - q, k)
    w = 7.0 / k
    return P("Зурваст хэсгүүдийн урт ба нийт уртыг тэмдэглэжээ. $x$-ийг олоорой.", "The bar shows the lengths of its parts and the total length. Find $x$.", f"$x = {x}$",
             [(f"$x = {rat(Q(t + q, k))}$", "wrong-inverse"), (f"$x = {t - q}$", "forgot-to-divide", (f"Энэ нь $x$ бүхий ${k}$ хэсгийн нийт урт.", f"That is the length of all ${k}$ parts marked $x$.")), (f"$x = {rat(Q(t, k + 1))}$", "unlike-terms", ("Хэсгүүд бүгд тэнцүү биш.", "The parts are not all equal.")), (f"$x = {t - q - k}$", "wrong-operation")],
             (f"${k}x + {q} = {t}$, ${k}x = {t-q}$, $x = {x}$.",) * 2, ("Хэдэн $x$ байна вэ? Тэгшитгэл зохиогоорой.", "How many $x$ parts are there? Write an equation."), [solved(k, q, t, x)], fig=bar([("x", w)] * k + [(str(q), 2.6)], str(t)))


@B.kind("compare", 2, [(-3, -4, 5, -3, True), (4, 9, -7, 4, False), (-2, 1, 7, 3, False)])
def _(p, q, r, x, ok):
    v = p * x + q
    y, n = ("Тийм", "yes"), ("Үгүй", "no")
    a, b = (y, n) if ok else (n, y)
    j = lambda t, u: (f"{t[0]}, зүүн тал ${u}$", f"{t[1]}, the left side is ${u}$")
    return P(f"$x = {x}$ нь ${lin(p, q)} = {r}$ тэгшитгэлийн шийд мөн үү? Орлуулж шалгаарай.", f"Is $x = {x}$ a solution of ${lin(p, q)} = {r}$? Substitute to check.", j(a, v),
             [(j(b, r) if not ok else j(b, -p * x + q), "sign-lost"), (j(b, p * x - q), "sign-lost"), (j(n, p + x + q), "wrong-operation", ("Коэффициент $x$-ийг үржүүлнэ, нэмэхгүй.", "The coefficient multiplies $x$, it is not added.")), (j(n, -v), "sign-lost")],
             (f"${p} \\cdot {br(x)} {sg(q)} = {v}$. Баруун тал ${r}$, {'тэнцүү' if ok else 'тэнцүү биш'}.", f"${p} \\cdot {br(x)} {sg(q)} = {v}$. The right side is ${r}$, so they are {'equal' if ok else 'not equal'}."),
             ("$x$-ийн оронд тоог хаалттай бичээрэй.", "Put the number in brackets in place of $x$."), [f"Eq({p}*({x}) + ({q}), {v})", f"{'Eq' if ok else 'Ne'}({v}, {r})"])


@B.kind("reverse", 2, [(-3, 2, 5), (4, -5, -8), (-6, -1, 2)])
def _(p, x, r):
    k = r - p * x
    return P(f"${lin(p, 0)} + k = {r}$ тэгшитгэлийн шийд $x = {x}$. $k$-г олоорой.", f"The solution of ${lin(p, 0)} + k = {r}$ is $x = {x}$. Find $k$.", f"$k = {k}$",
             [(f"$k = {r + p*x}$", "wrong-inverse"), (f"$k = {-k}$", "sign-lost"), (f"$k = {rat(Q(r - x, p))}$", "wrong-operation", ("$x$-ийн утгыг $x$-ийн оронд тавина.", "Put the value in place of $x$.")), (f"$k = {r - p - x}$", "wrong-operation")],
             (f"${p} \\cdot {br(x)} + k = {r}$, ${p*x} + k = {r}$, $k = {k}$.",) * 2, ("Шийдийг тэгшитгэлд орлуулаарай.", "Substitute the solution."), [f"Eq({p}*({x}) + ({k}), {r})"])


@B.kind("modelling", 2, [(4, "-", 9, -21), (6, "+", 11, -13), (3, "-", 7, 20)])
def _(p, o, b, r):
    q = -b if o == "-" else b
    x = Q(r - q, p)
    verb = ("хасахад", "is subtracted") if o == "-" else ("нэмэхэд", "is added")
    mid = f"гарсан тооноос {W(b, 'acc')}" if o == "-" else f"гарсан тоон дээр {W(b, 'acc')}"
    return P(f"Бодсон тоог {W(p, 'ins')} үржүүлээд, {mid} {verb[0]} ${r}$ гарчээ. Бодсон тоог олоорой.", f"A number is multiplied by ${p}$, then ${b}$ {verb[1]}, and the result is ${r}$. Find the number.", num(x), [w for w in eqw(p, q, r)],
             (f"${lin(p, q)} = {r}$, ${p}x = {r-q}$, $x = {x}$.",) * 2, ("Бодсон тоог $x$ гээд тэгшитгэл бичээрэй.", "Call the number $x$ and write an equation."), [solved(p, q, r, x)])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: ганц алхам", "Drill: one step only"),
         ("Бүрэн бодох шаардлагагүй. Зөвхөн асуусан алхмыг бичнэ.", "Do not solve completely. Write only the step asked for."),
         ("Дараагийн мөрийг зөв бичих, өгүүлбэрийг тэгшитгэл, тэнцэтгэл биш болгох.", "Write the next line correctly and turn words into an equation or an inequality."),
         ("Нэг мөрөөс нөгөөд шилжихэд хоёр талд яг ижил үйлдэл хийнэ.", "From one line to the next, exactly the same thing happens to both sides."))


@C.kind("stripped-drill", 1, [(-4, 7, 19), (6, -5, -17), (-9, -8, 10)])
def _(p, q, r):
    return P(f"${lin(p, q)} = {r}$. Сул гишүүнийг баруун талд шилжүүлж, баруун талыг хялбарчлаад гарах тэгшитгэлийг бичээрэй.", f"${lin(p, q)} = {r}$. Move the plain number to the right side, simplify the right side, and write the equation you get.", f"${lin(p, 0)} = {r-q}$",
             [(f"${lin(p, 0)} = {r+q}$", "wrong-inverse"), (f"${lin(p, 0)} = {q-r}$", "sign-lost"), (f"${lin(-p, 0)} = {r-q}$", "sign-lost", ("$x$-тэй гишүүн байрандаа үлдсэн, тэмдэг нь өөрчлөгдөхгүй.", "The $x$ term stays where it is, so its sign does not change.")), (f"${lin(p+q, 0)} = {r}$", "unlike-terms")],
             (f"{'Хоёр талаас' if q > 0 else 'Хоёр талд'} ${abs(q)}$ тоог {'хасна' if q > 0 else 'нэмнэ'}: ${lin(p, 0)} = {r-q}$.", f"{'Subtract' if q > 0 else 'Add'} ${abs(q)}$ on both sides: ${lin(p, 0)} = {r-q}$."),
             ("Хоёр талд ямар үйлдэл хийвэл сул гишүүн алга болох вэ?", "What must be done to both sides to clear the plain number?"), [f"Eq({r} - ({q}), {r-q})"])


@C.kind("stripped-drill", 2, [(1, 4, 5, 6, 1, 3), (-2, 3, 1, 2, 3, 4), (3, 10, -1, 4, 2, 5)])
def _(a, b, c, d, e, f):
    n = math.lcm(b, d, f)
    lhs = f"{'-' if a < 0 else ''}{F('x' if abs(a) == 1 else f'{abs(a)}x', b)} {'-' if c < 0 else '+'} {F(abs(c), d)} = {F(e, f)}"
    p, q, r = a * n // b, c * n // d, e * n // f
    return P(f"${lhs}$ тэгшитгэлийн хоёр талыг хуваариудын хамгийн бага ерөнхий хуваариар үржүүлж, бутархайгүй болгож бичээрэй. Бодох шаардлагагүй.", f"Multiply both sides of ${lhs}$ by the least common denominator and write the equation without fractions. Do not solve it.", f"${lin(p, q)} = {r}$",
             [(f"${lin(p, q)} = {rat(Q(e, f))}$", "multiplied-one-term"), (f"${lin(p, Q(c, d))} = {r}$", "multiplied-one-term"), (f"${lin(a, c)} = {e}$", "multiplied-one-term", ("Хуваарийг зүгээр л орхиж болохгүй.", "The denominators cannot simply be dropped.")), (f"${lin(p, -q)} = {r}$", "sign-lost")],
             (f"Ерөнхий хуваарь ${n}$. Гишүүн бүрийг {W(n, 'ins')} үржүүлбэл ${lin(p, q)} = {r}$.", f"The common denominator is ${n}$. Multiplying every term by ${n}$ gives ${lin(p, q)} = {r}$."),
             (f"${b}$, ${d}$, ${f}$ гурвын хамгийн бага ерөнхий хуваарийг олоорой.", f"Find the least common denominator of ${b}$, ${d}$ and ${f}$."), [f"Eq({n}*{S(Q(a, b))}, {p})", f"Eq({n}*{S(Q(c, d))}, {q})", f"Eq({n}*{S(Q(e, f))}, {r})"])


@C.kind("stripped-drill", 2, [(-5, "<", 20), (4, ">", -12), (-3, "\\ge", -18)])
def _(p, s, r):
    x = Q(r, p)
    t = FLIP[s] if p < 0 else s
    y = ("эргэнэ", "it reverses") if p < 0 else ("эргэхгүй", "it does not reverse")
    n = ("эргэхгүй", "it does not reverse") if p < 0 else ("эргэнэ", "it reverses")
    tag = "not-flipped" if p < 0 else "flipped-needlessly"
    j = lambda k, a, b: (f"{k[0]}, ${'x'} {a} {rat(b)}$", f"{k[1]}, ${'x'} {a} {rat(b)}$")
    return P(f"${p}x {s} {r}$. Хоёр талыг $x$-ийн коэффициентод хуваахад тэмдэг эргэх үү? Дараагийн мөрийг бичээрэй.", f"${p}x {s} {r}$. Does the sign reverse when both sides are divided by the coefficient of $x$? Write the next line.", j(y, t, x),
             [(j(n, FLIP[t], x), tag), (j(y, t, -x), "sign-lost"), (j(n, FLIP[t], -x), tag)],
             (f"{'Сөрөг' if p < 0 else 'Эерэг'} тоонд хуваах тул тэмдэг {y[0]}: $x {t} {x}$.", f"We divide by a {'negative' if p < 0 else 'positive'}, so {y[1]}: $x {t} {x}$."),
             ("Хуваагч эерэг үү, сөрөг үү?", "Is the divisor positive or negative?"), isolve(p, 0, s, r, x, t))


PH = {"\\le": [("$n$ нь ${a}$ тооноос ихгүй", "$n$ is at most ${a}$"), ("$n$ нь хамгийн ихдээ ${a}$", "$n$ is no more than ${a}$")], "\\ge": [("$n$ нь ${a}$ тооноос багагүй", "$n$ is at least ${a}$")], "<": [("$n$ нь ${a}$ тооноос бага", "$n$ is less than ${a}$")]}


@C.kind("stripped-drill", 1, [("\\le", 12, 0), ("\\ge", -5, 0), ("\\le", 30, 1)])
def _(s, a, i):
    mn, en = PH[s][i]
    return P(f"«{mn.replace('{a}', str(a))}» гэснийг тэнцэтгэл бишээр бичээрэй.", f"Write as an inequality: “{en.replace('{a}', str(a))}”.", f"$n {s} {a}$",
             [(f"$n {FLIP[s]} {a}$", "wrong-side"), (f"$n {SOFT[s]} {a}$", "boundary", (f"$n = {a}$ байж болно.", f"$n = {a}$ is allowed.")), (f"$n {SOFT[FLIP[s]]} {a}$", "wrong-side")],
             (f"$n = {a}$ байж болно, {'түүнээс бага ч' if s == '\\le' else 'түүнээс их ч'} байж болно: $n {s} {a}$.", f"$n = {a}$ is allowed, and so is anything {'smaller' if s == '\\le' else 'larger'}: $n {s} {a}$."),
             (f"$n = {a}$ тохирох уу? $n = {a+1}$ тохирох уу?", f"Does $n = {a}$ fit? Does $n = {a+1}$?"), [f"{a} {PY[s]} {a}", f"Eq({a+1} {PY[s]} {a}, {s == '\\ge'})"])


@C.kind("stripped-drill", 1, [("\\le", -3), (">", 2), ("\\ge", 0)])
def _(s, a):
    cl, rt = s in ("\\le", "\\ge"), s in (">", "\\ge")
    d = lambda c, r: (f"{'битүү' if c else 'онгорхой'} цэг, {'баруун' if r else 'зүүн'} тийш", f"{'closed' if c else 'open'} dot, to the {'right' if r else 'left'}")
    return P(f"$x {s} {a}$ шийдийг тоон шулуун дээр дүрслэхэд ${a}$ дээрх цэг битүү юу, онгорхой юу? Сум аль тийш чиглэх вэ?", f"You draw $x {s} {a}$ on a number line. Is the dot at ${a}$ closed or open? Which way does the arrow point?", d(cl, rt),
             [(d(not cl, rt), "boundary"), (d(cl, not rt), "wrong-side"), (d(not cl, not rt), "wrong-side")],
             (f"${a}$ тоо шийдэд {'орно' if cl else 'орохгүй'}, шийд нь ${a}$ тооноос {'их' if rt else 'бага'} талд байна.", f"${a}$ is {'' if cl else 'not '}a solution, and the solutions are {'larger' if rt else 'smaller'} than ${a}$."),
             (f"$x = {a}$ тэнцэтгэл бишийг хангах уу?", f"Does $x = {a}$ satisfy the inequality?"), [f"Eq({a} {PY[s]} {a}, {cl})", f"Eq({a+1} {PY[s]} {a}, {rt})"])


STORY = [
    (("Лаа ${a}$ см өндөр, цаг тутамд ${b}$ см богиносно. $x$ цагийн дараа ${c}$ см үлдсэн.", "A candle is ${a}$ cm tall and gets ${b}$ cm shorter each hour. After $x$ hours ${c}$ cm is left."), 30, -2, 12),
    (("Номын сангийн гишүүний хураамж ${a}$ төгрөг, ном түрээслэх нь өдөрт ${b}$ төгрөг. $x$ өдөрт нийт ${c}$ төгрөг төлсөн.", "A library card costs ${a}$ tugriks and borrowing a book costs ${b}$ tugriks a day. For $x$ days the total was ${c}$ tugriks."), 5000, 300, 8600),
    (("Саванд ${a}$ л ус байв. Минут тутамд ${b}$ л ус асгарна. $x$ минутын дараа ${c}$ л үлдсэн.", "A tank held ${a}$ L of water and loses ${b}$ L a minute. After $x$ minutes ${c}$ L is left."), 90, -4, 26),
]


@C.kind("stripped-drill", 2, [(0,), (1,), (2,)])
def _(i):
    (mn, en), a, m, c = STORY[i]
    b = abs(m)
    f = lambda t: t.replace("{a}", str(a)).replace("{b}", str(b)).replace("{c}", str(c))
    good = f"{a} {'-' if m < 0 else '+'} {b}x = {c}"
    x = Q(c - a, m)
    return P(f"{f(mn)} Тэгшитгэлийг бичээрэй. Бодох шаардлагагүй.", f"{f(en)} Write the equation. Do not solve it.", f"${good}$",
             [(f"${a} {'+' if m < 0 else '-'} {b}x = {c}$", "sign-lost", (f"Хэмжээ {'буурч' if m < 0 else 'нэмэгдэж'} байна.", f"The amount is {'going down' if m < 0 else 'going up'}.")), (f"${b} {'-' if m < 0 else '+'} {a}x = {c}$", "swap-rate-fixed", *([("Эхний хэмжээ ба нэгж тутмын өөрчлөлтийг сольжээ.", "The starting amount and the change each time were swapped.")] if m < 0 else [])), (f"${b}x = {c}$", "missed-fixed")],
             (f"Эхний хэмжээ ${a}$, нэгж тутмын өөрчлөлт ${b}$: ${good}$.", f"The starting amount is ${a}$ and the change each time is ${b}$: ${good}$."), ("Аль тоо $x$-ээр үржигдэх вэ?", "Which number is multiplied by $x$?"), [f"Eq({a} + ({m})*{x}, {c})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хаалттай ба бутархайтай тэгшитгэл", "Brackets, fractions and decimals"),
         ("Хаалт нээх, эхлээд хуваах хоёр аргын хялбарыг нь хэрэглэнэ.", "Open the bracket or divide first, whichever is easier."),
         ("$p(x + q) = r$ хэлбэрийн болон бутархай коэффициенттэй тэгшитгэл бодох.", "Solve equations $p(x + q) = r$ and equations with fraction or decimal coefficients."),
         ("Бутархай коэффициентыг арилгахын тулд урвуу тоогоор нь үржүүлнэ.", "Multiply by the reciprocal to clear a fraction coefficient."))


@D.kind("direct", 1, [(-3, 4, 15), (5, -7, -10), (-2, -6, -8)])
def _(p, q, r):
    x = Q(r, p) - q
    return P(f"${p}({lin(1, q)}) = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${p}({lin(1, q)}) = {r}$.", f"$x = {x}$",
             [(f"$x = {rat(Q(r - q, p))}$", "distribute-first-term-only"), (f"$x = {rat(Q(r, p) + q)}$", "wrong-inverse"), (f"$x = {rat(Q(r, p))}$", "partial-answer", ("Энэ нь хаалт доторх илэрхийллийн утга.", "That is the value of the bracket.")), (f"$x = {-x}$", "sign-lost")],
             (f"Хоёр талыг ${p}$ тоонд хуваана: ${lin(1, q)} = {Q(r, p)}$, $x = {x}$.", f"Divide both sides by ${p}$: ${lin(1, q)} = {Q(r, p)}$, so $x = {x}$."), ("Хаалт доторх илэрхийлэл хэдтэй тэнцүү вэ?", "What does the bracket equal?"), [f"Eq({p}*({x} + ({q})), {r})"])


@D.kind("direct", 2, [(Q(2, 3), -4, 2), (Q(-3, 4), 5, -1), (Q(5, 2), 7, -8)])
def _(p, q, r):
    x = (r - q) / p
    return P(f"${rat(p)}x {sg(q)} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${rat(p)}x {sg(q)} = {r}$.", f"$x = {rat(x)}$",
             [(f"$x = {rat((r - q) * p)}$", "wrong-operation", ("Урвуу тоогоор нь үржүүлэх ёстой.", "Multiply by the reciprocal.")), (f"$x = {rat((r + q) / p)}$", "wrong-inverse"), (f"$x = {rat(-x)}$", "sign-lost"), (f"$x = {rat(Q(r - q, p.p))}$", "forgot-to-divide", ("Зөвхөн хүртвэрт нь хуваажээ.", "Only the top of the fraction was used."))],
             (f"${rat(p)}x = {r-q}$, $x = {r-q} \\cdot {br(1/p)} = {rat(x)}$.",) * 2, ("Коэффициентын урвуу тоогоор үржүүлнэ.", "Multiply by the reciprocal of the coefficient."), [solved(p, q, r, x)])


@D.kind("direct", 2, [("0.4", "1.5", "0.3"), ("-1.2", "0.6", "4.2"), ("2.5", "-3.75", "-10")])
def _(a, b, c):
    p, q, r = Q(a), Q(b), Q(c)
    x = (r - q) / p
    n = 10 if all((10 * v).q == 1 for v in (p, q, r)) else 100
    o = lambda v: f"$x = {dec(v)}$"
    return P(f"${dlin(p, q)} = {c}$ тэгшитгэлийг бодоорой.", f"Solve ${dlin(p, q)} = {c}$.", o(x),
             [(f"$x = {rat((r + q) / p)}$", "wrong-inverse"), (o(-x), "sign-lost"), (o(x / 10), "arith", ("Аравтын орныг буруу тоолжээ.", "The decimal place was miscounted.")), (o(r - q), "forgot-to-divide")],
             (f"${dlin(p, 0)} = {dec(r-q)}$, $x = {dec(r-q)} \\div {br(p, dec)} = {dec(x)}$.",) * 2, (f"Хоёр талыг {W(n, 'ins')} үржүүлж бүхэл тоотой болгож болно.", f"You can multiply both sides by ${n}$ to clear the decimals."), [solved(p, q, r, x)])


@D.kind("multi-step", 2, [(5, -8, 4, 19), (-2, 7, -6, 14), (3, -9, 10, -8)])
def _(a, b, c, r):
    p = a + b
    x = Q(r - c, p)
    e = f"{lin(a, 0)} {sg(b)}x {sg(c)}"
    return P(f"${e} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${e} = {r}$.", f"$x = {rat(x)}$",
             [(f"$x = {rat(-x)}$", "sign-lost"), (f"$x = {rat(Q(r - c, a - b))}$", "sign-lost", ("Коэффициентуудыг тэмдэгтэй нь нэмнэ.", "Add the coefficients with their signs.")), (f"$x = {rat(Q(r + c, p))}$", "wrong-inverse"), (f"$x = {r - c}$", "forgot-to-divide")],
             (f"${lin(p, c)} = {r}$, ${lin(p, 0)} = {r-c}$, $x = {rat(x)}$.",) * 2, ("Эхлээд төсөөтэй гишүүдийг нэгтгээрэй.", "Combine the like terms first."), [f"Eq({a}*({S(x)}) + ({b})*({S(x)}) + ({c}), {r})"])


@D.kind("multi-step", 3, [(7, 2, 3, 11), (4, 5, -1, -6), (-3, 4, -2, 13)])
def _(c, k, b, r):
    x = Q(c - k * b - r, k)
    e = f"{c} - {k}({lin(1, b)})"
    n = c - k * b
    return P(f"${e} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${e} = {r}$.", f"$x = {rat(x)}$",
             [(f"$x = {rat(Q(c + k*b - r, k))}$", "distribute-sign"), (f"$x = {rat(Q(r, c - k) - b)}$", "wrong-operation", ("Үржүүлэх үйлдлийг хасахаас түрүүлж хийнэ.", "Multiply before subtracting.")), (f"$x = {rat(-x)}$" if x else "$x = 1$", "sign-lost"), (f"$x = {rat(Q(c + b - r, k))}$", "distribute-first-term-only")],
             (f"${c} - {k}x {sg(-k*b)} = {r}$, ${back(-k, n)} = {r}$, $-{k}x = {r-n}$, $x = {rat(x)}$.",) * 2, (f"Хаалтыг $-{k}$ тоогоор үржүүлж нээнэ.", f"Open the bracket by multiplying by $-{k}$."), [f"Eq({c} - {k}*({S(x)} + ({b})), {r})"])


@D.kind("figure", 2, [(5, 26, 1, 0), (4, 30, 2, 1), (6, 31, 1, -2)])
def _(w, per, a, b):
    # sides w and ax + b
    x = (Q(per, 2) - w - b) / a
    lb = lin(a, b)
    return P(f"Тэгш өнцөгтийн периметр ${per}$ см, талуудын урт см-ээр өгөгдсөн. $x$-ийг олоорой.", f"The perimeter of the rectangle is ${per}$ cm and its sides are given in cm. Find $x$.", f"$x = {dec(x)}$",
             [(f"$x = {rat((Q(per) - w - b) / a)}$", "partial-answer", ("Тал бүр хоёр удаа орно.", "Each side appears twice.")), (f"$x = {rat((Q(per) - 2*w - 2*b) / a)}$", "forgot-to-divide"), (f"$x = {rat((Q(per, 2) + w - b) / a)}$", "wrong-inverse"), (f"$x = {rat(x + 1)}$", "arith")],
             (f"$2({lb} + {w}) = {per}$, ${lb} + {w} = {dec(Q(per, 2))}$, $x = {dec(x)}$.",) * 2, ("Урт ба өргөний нийлбэр периметрийн хагастай тэнцүү.", "Length and width add to half the perimeter."), [f"Eq(2*({a}*{S(x)} + ({b}) + {w}), {per})"], fig=rect(lb, str(w)))


@D.kind("reverse", 3, [(3, -7, 20), (-2, 5, -9), (-6, -1, 14)])
def _(q, x, r):
    k = Q(r, x + q)
    return P(f"$k({lin(1, q)}) = {r}$ тэгшитгэлийн шийд $x = {x}$ бол $k$-г олоорой.", f"The solution of $k({lin(1, q)}) = {r}$ is $x = {x}$. Find $k$.", f"$k = {rat(k)}$",
             [(f"$k = {rat(-k)}$", "sign-lost"), (f"$k = {r - x - q}$", "wrong-operation", ("$k$ хаалтыг үржүүлж байгаа, нэмж байгаа биш.", "$k$ multiplies the bracket, it is not added.")), (f"$k = {rat(Q(r - q, x))}$", "distribute-first-term-only"), (f"$k = {rat(Q(x + q, r))}$", "wrong-operation", ("Хуваах дарааллыг сольжээ.", "The division is the wrong way round."))],
             (f"${x} {sg(q)} = {x+q}$, ${lin(x+q, 0, 'k')} = {r}$, $k = {rat(k)}$.",) * 2, ("Хаалт доторх утгыг эхлээд олоорой.", "Find the value of the bracket first."), [f"Eq({S(k)}*({x} + ({q})), {r})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Тэнцэтгэл биш", "Inequalities"),
         ("Тэгшитгэл шиг бодно. Сөрөг тоогоор үржүүлэх, хуваахад тэмдэг эргэнэ.", "Solve like an equation. Multiplying or dividing by a negative reverses the sign."),
         ("Нэг ба хоёр алхамт тэнцэтгэл биш бодож, шийдийг тоон шулуунтай холбох.", "Solve one- and two-step inequalities and connect them to the number line."),
         ("Олсон шийдээс нэг тоо сонгож, анхны тэнцэтгэл бишид орлуулж шалгана.", "Pick a number from your solution and test it in the original."))


def iw(end, s):
    return [(ineq(FLIP[s], end), "wrong-side"), (ineq(s, -end), "sign-lost"), (ineq(SOFT[s], end), "boundary"), (ineq(FLIP[s], -end), "sign-lost")]


@E.kind("direct", 1, [(3, -5, ">", 7), (4, 9, "\\le", -3), (2, 1, "<", -9)])
def _(p, q, s, r):
    x = Q(r - q, p)
    w = iw(x, s)
    w[0] = (w[0][0], "flipped-needlessly")
    return P(f"${lin(p, q)} {s} {r}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${lin(p, q)} {s} {r}$.", ineq(s, x), [w[0], (ineq(s, Q(r + q, p)), "wrong-inverse"), w[2], w[1]],
             (f"${p}x {s} {r-q}$, $x {s} {x}$. Эерэг тоонд хуваасан тул тэмдэг хэвээр.", f"${p}x {s} {r-q}$, so $x {s} {x}$. Dividing by a positive keeps the sign."), ("Тэгшитгэл шиг хоёр алхмаар бодоорой.", "Two steps, just like an equation."), isolve(p, q, s, r, x, s))


@E.kind("figure", 1, [(-2, "\\ge", -6, 3), (1, "<", -4, 5), (3, "\\le", -3, 6)])
def _(a, s, lo, hi):
    return P("Тоон шулуун дээр ямар тэнцэтгэл бишийн шийдийг дүрсэлсэн бэ? $x$-ээр бичээрэй.", "Write the inequality in $x$ that the number line shows.", ineq(s, a), iw(a, s)[:1] + [iw(a, s)[2], (ineq(SOFT[FLIP[s]], a), "wrong-side")],
             (f"Цэг {'битүү тул захын тоо орно' if s in ('\\le', '\\ge') else 'онгорхой тул захын тоо орохгүй'}, сум {'баруун' if s in ('>', '\\ge') else 'зүүн'} тийш: $x {s} {a}$.", f"The dot is {'closed, so the end value counts' if s in ('\\le', '\\ge') else 'open, so the end value does not count'}, and the arrow points {'right' if s in ('>', '\\ge') else 'left'}: $x {s} {a}$."),
             ("Цэг битүү юу, онгорхой юу?", "Is the dot closed or open?"), [f"Eq({a} {PY[s]} {a}, {s in ('\\le', '\\ge')})", f"Eq({a+1} {PY[s]} {a}, {s in ('>', '\\ge')})"], fig=ineq_line(a, s, lo, hi))


@E.kind("recall", 2, [(-4, 6, -2), (-9, -3, -3), (2, 10, -1)])
def _(a, b, d):
    x, y = Q(a, d), Q(b, d)
    return P(f"${a} < {b}$ үнэн. Хоёр талыг ${d}$ тоонд хуваагаад үнэн тэнцэтгэл биш бичээрэй.", f"${a} < {b}$ is true. Divide both sides by ${d}$ and write a true inequality.", f"${x} > {y}$",
             [(f"${x} < {y}$", "not-flipped"), (f"${-x} > {y}$" if -x != y else f"${-x} > {-y}$", "sign-lost"), (f"${-x} > {-y}$" if x != 0 else "$0 > 1$", "sign-lost"), (f"${x} = {y}$", "arith", ("Хоёр тоо тэнцүү биш.", "The two numbers are not equal."))],
             (f"${a} \\div {br(d)} = {x}$, ${b} \\div {br(d)} = {y}$. Тоон шулуун дээр дараалал нь солигдоно: ${x} > {y}$.", f"${a} \\div {br(d)} = {x}$ and ${b} \\div {br(d)} = {y}$. Their order on the number line changes: ${x} > {y}$."),
             ("Хоёр хариуг тоон шулуун дээр байрлуулж үзээрэй.", "Place both results on the number line."), [f"{a} < {b}", f"{S(x)} > {S(y)}", f"Eq({x}*({d}), {a})", f"Eq({y}*({d}), {b})"])


@E.kind("direct", 2, [(-2, 3, "\\le", 11), (-5, -4, ">", 16), (-3, 8, "<", -10)])
def _(p, q, s, r):
    x = Q(r - q, p)
    t = FLIP[s]
    w = iw(x, t)
    return P(f"${back(p, q) if q > 0 else lin(p, q)} {s} {r}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${back(p, q) if q > 0 else lin(p, q)} {s} {r}$.", ineq(t, x), [(w[0][0], "not-flipped"), (ineq(t, -x), "sign-lost"), w[2], w[3]],
             (f"${lin(p, 0)} {s} {r-q}$. ${p}$ тоонд хуваахад тэмдэг эргэнэ: $x {t} {x}$.", f"${lin(p, 0)} {s} {r-q}$. Dividing by ${p}$ reverses the sign: $x {t} {x}$."), ("Сүүлийн алхамд ямар тоонд хуваах вэ?", "What do you divide by in the last step?"), isolve(p, q, s, r, x, t))


@E.kind("direct", 2, [(-3, 1, "<", 2), (-4, -2, "\\ge", 1), (6, 5, "\\le", 3)])
def _(d, q, s, r):
    t = FLIP[s] if d < 0 else s
    x = (r - q) * d
    e = f"{F('x', d)}"
    w = iw(x, t)
    return P(f"${e} {sg(q)} {s} {r}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${e} {sg(q)} {s} {r}$.", ineq(t, x), [(w[0][0], "not-flipped" if d < 0 else "flipped-needlessly", ("Сөрөг тоогоор үржүүлэхэд ч тэмдэг эргэнэ.", "Multiplying by a negative reverses the sign too.") if d < 0 else ("Эерэг тоогоор үржүүлэхэд тэмдэг эргэхгүй.", "Multiplying by a positive keeps the sign.")), (ineq(t, Q(r - q, d)), "wrong-operation", ("Хуваасныг үржүүлж буцаана.", "Undo the division by multiplying.")), w[2], w[1]],
             (f"${e} {s} {r-q}$. {W(abs(d), 'ins') if d > 0 else f'${d}$ тоогоор'} үржүүлэхэд тэмдэг {'эргэнэ' if d < 0 else 'эргэхгүй'}: $x {t} {x}$.", f"${e} {s} {r-q}$. Multiplying by ${d}$ {'reverses' if d < 0 else 'keeps'} the sign: $x {t} {x}$."), ("Хоёр талыг ямар тоогоор үржүүлэх вэ? Тэр нь сөрөг үү?", "What do you multiply by? Is it negative?"), isolve(Q(1, d), q, s, r, Q(x), t))


@E.kind("reverse", 3, [(-4, 1, ">", 18), (3, -2, "\\ge", 9), (-2, 7, "<", 0)])
def _(p, q, s, r):
    x = Q(r - q, p)
    t = FLIP[s] if p < 0 else s
    up = t in ("<", "\\le")
    f = math.floor(x)
    about = f" = {dec(x)}" if x.q in (2, 4) else ""
    n = (f if t == "\\le" else (f if x.q != 1 else f - 1)) if up else (f + 1 if t == ">" or x.q != 1 else f)
    return P(f"${back(p, q) if p < 0 else lin(p, q)} {s} {r}$ тэнцэтгэл бишийг хангах хамгийн {'их' if up else 'бага'} бүхэл тоог олоорой.", f"Find the {'greatest' if up else 'least'} integer that satisfies ${back(p, q) if p < 0 else lin(p, q)} {s} {r}$.", num(n),
             [(num(n + (1 if up else -1)), "boundary", ("Энэ тоо тэнцэтгэл бишийг хангахгүй. Орлуулж шалгаарай.", "This number does not satisfy it. Substitute to check.")), (num(-n), "sign-lost"), (num(n - (1 if up else -1)), "one-step-off", ("Энэ нь хангана, гэхдээ захын нь биш.", "It works, but there is a nearer one to the end."))],
             (f"$x {t} {rat(x)}{about}$. Хариу ${n}$.", f"$x {t} {rat(x)}{about}$. The answer is ${n}$."),
             ("Эхлээд бодоод, дараа нь шийдийн захын бүхэл тоог хайна.", "Solve it first, then look at the integers near the end."), [f"{p}*({n}) + ({q}) {PY[s]} {r}", f"Eq({p}*({n + (1 if up else -1)}) + ({q}) {PY[s]} {r}, False)"])


@E.kind("compare", 2, [(-3, -1, "\\ge", 5, -2), (4, 7, "<", -5, -3), (-2, 9, ">", 1, 5)])
def _(p, q, s, r, x):
    v = p * x + q
    ok = eval(f"{v} {PY[s]} {r}")  # noqa: S307
    y, n = ("Тийм", "yes"), ("Үгүй", "no")
    g, b = (y, n) if ok else (n, y)
    j = lambda t, u, z: (f"{t[0]}, ${u} {z} {r}$", f"{t[1]}, ${u} {z} {r}$")
    good = s if ok else ("=" if v == r else SOFT[FLIP[s]] if s in ("\\le", "\\ge") else ("<" if v < r else ">"))
    return P(f"$x = {x}$ нь ${lin(p, q)} {s} {r}$ тэнцэтгэл бишийг хангах уу? Орлуулж үзүүлээрэй.", f"Does $x = {x}$ satisfy ${lin(p, q)} {s} {r}$? Substitute to show it.", j(g, v, good),
             [(j(b, v, good), "boundary", *([] if v == r else [(f"${v} {s} {r}$ {'үнэн' if ok else 'худал'} тул $x = {x}$ энэ тэнцэтгэл бишийг {'хангана' if ok else 'хангахгүй'}.", f"${v} {s} {r}$ is {'true' if ok else 'false'}, so $x = {x}$ {'satisfies' if ok else 'does not satisfy'} it.")])), (j(n, p*x - q, "<" if p*x - q < r else ">"), "sign-lost"), (j(n, -p*x + q, "<" if -p*x + q < r else ">"), "sign-lost"), (j(y, v + 1, s), "arith")],
             (f"${p} \\cdot {br(x)} {sg(q)} = {v}$. {'Хоёр тал тэнцүү, ' if v == r else ''}${v} {s} {r}$ {'үнэн' if ok else 'худал'}.", f"${p} \\cdot {br(x)} {sg(q)} = {v}$. {'The two sides are equal, and ' if v == r else ''}${v} {s} {r}$ is {'true' if ok else 'false'}."),
             ("$x$-ийн оронд тоог хаалттай бичээрэй.", "Put the number in brackets in place of $x$."), [f"Eq({p}*({x}) + ({q}), {v})", f"Eq({v} {PY[s]} {r}, {ok})"])


@E.kind("figure", 3, [(2, "<", 9, 3, -2, 7), (-3, "\\le", 10, -2, -6, 4), (4, "\\ge", -1, 1, -4, 5)])
def _(p, s, r, a, lo, hi):
    k = r - p * a
    t = FLIP[s] if p < 0 else s
    return P(f"Зурагт ${lin(p, 0)} + k {s} {r}$ тэнцэтгэл бишийн шийдийг дүрсэлжээ. $k$-г олоорой.", f"The number line shows the solutions of ${lin(p, 0)} + k {s} {r}$. Find $k$.", f"$k = {k}$",
             [(f"$k = {r + p*a}$", "wrong-inverse"), (f"$k = {a}$", "partial-answer", ("Энэ нь захын тоо, $k$ биш.", "That is the end value, not $k$.")), (f"$k = {-k}$", "sign-lost"), (f"$k = {r - a}$", "forgot-to-divide", ("$x$-ийн коэффициентыг тооцоогүй байна.", "The coefficient of $x$ was left out."))],
             (f"Захын тоо $x = {a}$ үед хоёр тал тэнцэнэ: ${p} \\cdot {br(a)} + k = {r}$, $k = {k}$.", f"At the end value $x = {a}$ the two sides are equal: ${p} \\cdot {br(a)} + k = {r}$, so $k = {k}$."),
             ("Захын тоог тэнцэтгэлд орлуулаарай.", "At the end value the two sides are equal."), isolve(p, k, s, r, Q(a), t), fig=ineq_line(a, t, lo, hi))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Өгүүлбэртэй бодлого", "Word problems"),
          ("Үл мэдэгдэгчээ нэрлээд тэгшитгэл эсвэл тэнцэтгэл биш бичнэ. Хариуг нэгжтэй нь бичнэ.", "Name the unknown, write an equation or inequality, and answer with units."),
          ("Бодлогын нөхцөлийг тэгшитгэл, тэнцэтгэл бишээр загварчлах.", "Model a situation with an equation or an inequality."),
          ("Яг тэнцэх бол тэгшитгэл, хязгаар байвал тэнцэтгэл биш.", "An exact amount means an equation, a limit means an inequality."))
T = lambda n: (f"${big(n)}$ төгрөг", f"${big(n)}$ tugriks")


def unit(mn, en):
    return lambda v: (f"${rat(v)}$ {mn}", f"${rat(v)}$ {en}")


@G_.kind("modelling", 1, [(12000, 8000, 44000), (9000, 6500, 48000), (15000, 7000, 57000)])
def _(q, p, r):
    x = Q(r - q, p)
    u = unit("цаг", "hours")
    return P(f"Авиралтын зааланд гутлын түрээс ${big(q)}$ төгрөг, цагийн төлбөр ${big(p)}$ төгрөг. Тэмүүлэн нийт ${big(r)}$ төгрөг төлжээ. Хэдэн цаг авирсан бэ?", f"At a climbing hall shoes cost ${big(q)}$ tugriks to rent and each hour costs ${big(p)}$ tugriks. Temuulen paid ${big(r)}$ tugriks in all. How many hours did he climb?", u(x),
             [(u(Q(r, p)), "missed-fixed"), (u(Q(r + q, p)), "wrong-inverse"), (u(x + 1), "one-step-off"), (u(Q(r, p + q)), "unlike-terms", ("Гутлын түрээсийг нэг л удаа төлнө.", "The shoes are paid for only once."))],
             (f"${big(p)}x + {big(q)} = {big(r)}$, ${big(p)}x = {big(r-q)}$, $x = {x}$.",) * 2, ("Аль төлбөр цаг бүрд давтагдах вэ?", "Which charge repeats every hour?"), [solved(p, q, r, x)])


@G_.kind("figure", 2, [(50000, 7250, 13750), (40000, 5600, 6400), (60000, 6800, 12400)])
def _(q, p, r):
    x = Q(q - r, p)
    v = [q - p * i for i in range(3)]
    u = unit("удаа", "lunches")
    t = lambda a, b: table([a, "$0$", "$1$", "$2$"], [[b, *[f"${big(n)}$" for n in v]]])
    return P(f"Хоолны картын үлдэгдэл (төгрөг) хооллох бүрд ижил хэмжээгээр буурна.{t('Хооллосон тоо', 'Үлдэгдэл')}Хэдэн удаа хооллосны дараа ${big(r)}$ төгрөг үлдэх вэ?", f"A lunch card loses the same amount (in tugriks) at each lunch.{t('Lunches', 'Balance')}After how many lunches is ${big(r)}$ tugriks left?", u(x),
             [(u(math.ceil(Q(q, p))), "missed-fixed", ("Үлдэх ёстой мөнгийг хасаж тооцоогүй байна.", "The money that must be left was not taken into account.")), (u(x - 1), "one-step-off"), (u(x + 1), "one-step-off"), (u(x - 2), "one-step-off", ("Хүснэгтийн эхнээс нь тоолоорой.", "Count from the start of the table."))],
             (f"Нэг удаад ${big(q)} - {big(v[1])} = {big(p)}$ төгрөг хасагдана. ${big(q)} - {big(p)}x = {big(r)}$, ${big(p)}x = {big(q-r)}$, $x = {x}$.", f"Each lunch costs ${big(q)} - {big(v[1])} = {big(p)}$ tugriks. ${big(q)} - {big(p)}x = {big(r)}$, ${big(p)}x = {big(q-r)}$, $x = {x}$."),
             ("Нэг удаад хэдэн төгрөг хасагдаж байна вэ?", "How much comes off at each lunch?"), [f"Eq({q} - {p}*{x}, {r})", f"Eq({v[1]} - {v[2]}, {p})"])


@G_.kind("modelling", 2, [(3, 6000, 25500), (4, 4500, 30000), (5, 8000, 52500)])
def _(n, a, t):
    x = Q(t, n) - a
    return P(f"${n}$ найз тус бүр ${big(a)}$ төгрөгийн нэг тасалбар, нэг савтай ус авав. Савтай ус бүгд ижил үнэтэй. Нийт ${big(t)}$ төгрөг төлсөн бол нэг савтай ус ямар үнэтэй вэ?", f"Each of ${n}$ friends bought one ticket for ${big(a)}$ tugriks and one bottle of water. All the bottles cost the same. They paid ${big(t)}$ tugriks in all. How much was one bottle?", T(x),
             [(T(t - n * a), "forgot-to-divide", ("Энэ нь бүх усны үнэ.", "That is the price of all the bottles.")), (T(Q(t - a, n)), "distribute-first-term-only", ("Тасалбарын үнийг хүн бүрд тооцно.", "Everyone bought a ticket.")) if Q(t - a, n).q == 1 else (T(t - a), "distribute-first-term-only"), (T(Q(t, n)), "partial-answer", ("Энэ нь нэг хүний нийт зардал.", "That is what one person spent.")), (T(x + a * 2), "wrong-inverse")],
             (f"${n}(x + {big(a)}) = {big(t)}$, $x + {big(a)} = {big(Q(t, n))}$, $x = {big(x)}$.",) * 2, ("Нэг хүн нийт хэдийг төлсөн бэ?", "What did one person pay in all?"), [f"Eq({n}*({x} + {a}), {t})"])


@G_.kind("modelling", 2, [(150000, 40000, 18000), (120000, 25000, 16000), (200000, 60000, 22000)])
def _(b, f, p):
    x = Q(b - f, p)
    n = math.floor(x)
    assert x.q != 1
    u = unit("пицца", "pizzas")
    t = lambda h, c: table([h, c], [[f"${big(f)}$", f"${big(p)}$"]])
    return P(f"Үдэшлэгийн төсөв ${big(b)}$ төгрөг. Танхимыг нэг удаа түрээслэнэ. Үнийг төгрөгөөр өгөв.{t('Танхимын түрээс', 'Нэг пицца')}Хамгийн олондоо хэдэн пицца захиалж болох вэ?", f"A party has a budget of ${big(b)}$ tugriks. The hall is rented once. Prices are in tugriks.{t('Hall rent', 'One pizza')}What is the greatest number of pizzas that can be ordered?", u(n),
             [(u(n + 1), "wrong-rounding", ("Энэ тоогоор төсөв хэтэрнэ.", "That goes over the budget.")), (u(math.floor(Q(b, p))), "missed-fixed"), (u(n - 1), "one-step-off", ("Дахиад нэг пиццад мөнгө хүрнэ.", "There is still money for one more."))],
             (f"${big(p)}x + {big(f)} \\le {big(b)}$, $x \\le {rat(x)}$. ${big(p)} \\cdot {n} = {big(p*n)}$, харин ${big(p)} \\cdot {n+1} = {big(p*(n+1))}$ нь үлдсэн ${big(b-f)}$ төгрөгөөс их.", f"${big(p)}x + {big(f)} \\le {big(b)}$, $x \\le {rat(x)}$. ${big(p)} \\cdot {n} = {big(p*n)}$, but ${big(p)} \\cdot {n+1} = {big(p*(n+1))}$ is more than the ${big(b-f)}$ tugriks left."),
             ("Танхимын дараа хэдэн төгрөг үлдэх вэ?", "How much is left after the hall?"), [f"{p}*{n} + {f} <= {b}", f"{p}*{n+1} + {f} > {b}"])


@G_.kind("modelling", 3, [(35000, 12000, 120000), (18000, 8000, 95000), (50000, 15000, 180000)])
def _(s, w, g):
    x = Q(g - s, w)
    n = math.ceil(x)
    assert x.q != 1
    u = unit("долоо хоног", "weeks")
    return P(f"Номинд ${big(s)}$ төгрөг бий. Долоо хоног бүр ${big(w)}$ төгрөг хураана. Дор хаяж ${big(g)}$ төгрөгтэй болоход хамгийн цөөндөө хэдэн долоо хоног шаардлагатай вэ?", f"Nomin has ${big(s)}$ tugriks and saves ${big(w)}$ tugriks every week. What is the smallest number of weeks after which she has at least ${big(g)}$ tugriks?", u(n),
             [(u(n - 1), "wrong-rounding", ("Энэ үед мөнгө нь арай хүрэхгүй.", "The money is not quite enough yet.")), (u(math.ceil(Q(g, w))), "missed-fixed"), (u(n + 1), "one-step-off")],
             (f"${big(w)}x + {big(s)} \\ge {big(g)}$, $x \\ge {rat(x)}$. ${n-1}$ долоо хоногт ${big(w*(n-1)+s)}$, ${n}$ долоо хоногт ${big(w*n+s)}$ төгрөг болно.", f"${big(w)}x + {big(s)} \\ge {big(g)}$, $x \\ge {rat(x)}$. After ${n-1}$ weeks she has ${big(w*(n-1)+s)}$ and after ${n}$ weeks ${big(w*n+s)}$ tugriks."),
             ("«Дор хаяж» гэдэг нь $\\ge$ тэмдэг.", "“At least” means $\\ge$."), [f"{w}*{n} + {s} >= {g}", f"{w}*{n-1} + {s} < {g}"])


@G_.kind("modelling", 3, [(4, "1.5", -11), (6, "2.5", -14), (3, "0.5", -5)])
def _(a, m, r):
    k = Q(m)
    x = (a - r) / k
    u = lambda s, v: (f"$t {s} {rat(v)}$", f"$t {s} {rat(v)}$")
    return P(f"Хөлдөөгчийн температур ${a}^\\circ$ байв. Асааснаас хойш минут тутамд ${m}^\\circ$ буурна. $t$ минутын дараа температур ${r}$ градусаас доош байхын тулд $t$ ямар байх вэ? Тэнцэтгэл биш зохиож бодоорой.", f"A freezer is at ${a}^\\circ$. After it is switched on it cools by ${m}^\\circ$ a minute. What must $t$ be so that after $t$ minutes it is below ${r}$ degrees? Write and solve an inequality.", u(">", x)[0],
             [(u("<", x)[0], "not-flipped"), (u(">", -x)[0], "sign-lost"), (f"$t > {rat(-(a + r) / k)}$", "wrong-inverse"), (u("\\ge", x)[0], "boundary", (f"Яг ${r}$ градус нь доош гэсэн үг биш.", f"Exactly ${r}$ degrees is not below it."))],
             (f"${a} - {m}t < {r}$, $-{m}t < {r-a}$. Сөрөг тоонд хуваах тул тэмдэг эргэнэ: $t > {rat(x)}$.", f"${a} - {m}t < {r}$, $-{m}t < {r-a}$. Dividing by a negative reverses the sign: $t > {rat(x)}$."),
             ("$t$ минутын дараах температурыг илэрхийлээрэй.", "Write the temperature after $t$ minutes."), isolve(-k, a, "<", r, x, ">"))


@G_.kind("multi-step", 3, [(-48, 1), (75, 1), (-60, 2)])
def _(s, d):
    # three numbers x, x + d, x + 2d
    x = Q(s - 3 * d, 3)
    ns = [x, x + d, x + 2 * d]
    j = lambda v: "$" + ",\\ ".join(str(i) for i in v) + "$"
    nm = ("Дараалсан гурван бүхэл тооны", "three consecutive integers") if d == 1 else ("Дараалсан гурван тэгш тооны", "three consecutive even numbers")
    return P(f"{nm[0]} нийлбэр ${s}$. Эдгээр тоог багаас нь их рүү бичээрэй.", f"The sum of {nm[1]} is ${s}$. Write the numbers from least to greatest.", j(ns),
             [(j([i + d for i in ns]), "one-step-off", ("Нийлбэрийг нь шалгаарай.", "Check the sum.")), (j([-i for i in ns]), "sign-lost"), (j([Q(s, 3)] + [Q(s, 3) + d, Q(s, 3) + 2 * d]), "partial-answer", ("Нийлбэрийн гуравны нэг нь эхний биш, дундах тоо.", "A third of the sum is the middle number, not the first.")), (j([x - d, x, x + d]), "one-step-off", ("Нийлбэрийг нь шалгаарай.", "Check the sum."))],
             (f"$x + (x + {d}) + (x + {2*d}) = {s}$, $3x + {3*d} = {s}$, $x = {x}$.",) * 2, ("Эхний тоог $x$ гэвэл дараагийнх нь юу вэ?", "If the first is $x$, what is the next?"), [f"Eq({'+'.join(f'({i})' for i in ns)}, {s})", f"Eq({ns[1]} - ({ns[0]}), {d})"] + ([f"Eq(Mod({x}, 2), 0)"] if d == 2 else []))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Алдаатай алхмыг олж, зөв хариуг бичнэ.", "Find the faulty step and give the right answer."),
         ("Хаалт нээх, хуваах, тэмдэг эргүүлэхэд гардаг түгээмэл алдааг таних.", "Recognise the usual mistakes with brackets, division and reversing."),
         ("Мөр бүрд хоёр талд ижил үйлдэл хийсэн эсэхийг шалгана.", "Check that each line does the same to both sides."))


@G.kind("find-the-mistake", 1, [(-3, 1, -5), (-4, 2, 3), (-2, 5, -8)])
def _(k, a, b):
    m, n = k * a, k * b
    return P(f"Анужин ${k}({lin(a, b)}) = {lin(m, -n)}$ гэж бичив. Баруун талыг засаж бичээрэй.", f"Anujin wrote ${k}({lin(a, b)}) = {lin(m, -n)}$. Correct the right side.", f"${lin(m, n)}$",
             [(f"${lin(-m, -n)}$", "sign-lost"), (f"${lin(m, b)}$", "distribute-first-term-only"), (f"${lin(-m, n)}$", "sign-lost"), (f"${lin(m, -n)}$", "distribute-sign")],
             (f"${k} \\cdot {br(b)} = {n}$ тул хоёр дахь гишүүн ${sg(n)}$ байх ёстой: ${lin(m, n)}$.", f"${k} \\cdot {br(b)} = {n}$, so the second term should be ${sg(n)}$: ${lin(m, n)}$."),
             ("Хоёр дахь гишүүний тэмдгийг шалгаарай.", "Check the sign of the second term."), [f"Eq(expand({k}*({a}*x + ({b})) - (({m})*x + ({n}))), 0)", f"Ne({n}, {-n})"])


@G.kind("find-the-mistake", 1, [(4, 8, 20), (5, -10, 35), (-3, 6, 21)])
def _(p, q, r):
    x = Q(r - q, p)
    w = Q(r, p) - q
    return P(f"Билгүүн ${lin(p, q)} = {r}$ тэгшитгэлийн хоёр талыг ${p}$ тоонд хуваагаад $x {sg(q)} = {rat(Q(r, p))}$ гэж бичив. Алдааг хэлж, зөв шийдийг бичээрэй.", f"Bilguun divided both sides of ${lin(p, q)} = {r}$ by ${p}$ and wrote $x {sg(q)} = {rat(Q(r, p))}$. Say what went wrong and give the right solution.",
             (f"${q}$ хуваагдаагүй, $x = {x}$", f"${q}$ was not divided, $x = {x}$"), [((f"${q}$ хуваагдаагүй, $x = {-x}$", f"${q}$ was not divided, $x = {-x}$"), "sign-lost"), ((f"${r}$ буруу хуваагдсан, $x = {rat(w)}$", f"${r}$ was divided wrongly, $x = {rat(w)}$"), "divided-one-term"), ((f"алдаагүй, $x = {rat(w)}$", f"there is no mistake, $x = {rat(w)}$"), "divided-one-term")],
             (f"Гишүүн бүрийг хуваана: $x {sg(Q(q, p))} = {rat(Q(r, p))}$, $x = {x}$.", f"Every term is divided: $x {sg(Q(q, p))} = {rat(Q(r, p))}$, so $x = {x}$."), ("Зүүн талын гишүүн бүр хуваагдсан уу?", "Was every term on the left divided?"), [solved(p, q, r, x), f"Ne({p}*{S(w)} + ({q}), {r})"])


@G.kind("find-the-mistake", 2, [(5, 2, 11), (9, 4, 1), (-3, 5, 12)])
def _(q, k, r):
    x = Q(q - r, k)
    w = q - k
    return P(f"Сүхээ ${q} - {k}x = {r}$ тэгшитгэлийн зүүн талыг хялбарчлаад ${lin(w, 0)} = {r}$ гэж бичив. Алдааг хэлж, зөв шийдийг бичээрэй.", f"Sukhee simplified the left side of ${q} - {k}x = {r}$ and wrote ${lin(w, 0)} = {r}$. Say what went wrong and give the right solution.",
             (f"төсөөтэй биш гишүүдийг нэгтгэсэн, $x = {rat(x)}$", f"unlike terms were combined, $x = {rat(x)}$"), [((f"төсөөтэй биш гишүүдийг нэгтгэсэн, $x = {rat(-x)}$", f"unlike terms were combined, $x = {rat(-x)}$"), "sign-lost"), ((f"хасахын оронд нэмэх ёстой, $x = {rat(Q(r, q + k))}$", f"they should be added, $x = {rat(Q(r, q + k))}$"), "unlike-terms"), ((f"алдаагүй, $x = {rat(Q(r, w))}$", f"there is no mistake, $x = {rat(Q(r, w))}$"), "unlike-terms")],
             (f"${q}$ ба $-{k}x$ төсөөтэй биш. $-{k}x = {r} {sg(-q)} = {r-q}$, $x = {rat(x)}$.", f"${q}$ and $-{k}x$ are not like terms. $-{k}x = {r} {sg(-q)} = {r-q}$, so $x = {rat(x)}$."), (f"${q}$ гишүүнд $x$ байна уу?", f"Is there an $x$ in the term ${q}$?"), [solved(-k, q, r, x)])


@G.kind("find-the-mistake", 2, [(-2, 5, ">", 11), (6, 4, "<", -8), (-4, -3, "\\le", 9)])
def _(p, q, s, r):
    x = Q(r - q, p)
    t = FLIP[s] if p < 0 else s
    why = ("сөрөг тоонд хуваахад тэмдэг эргэнэ", "dividing by a negative reverses the sign") if p < 0 else ("эерэг тоонд хуваахад тэмдэг эргэхгүй", "dividing by a positive keeps the sign")
    return P(f"Номин ${lin(p, q)} {s} {r}$ тэнцэтгэл бишийг бодож, ${p}x {s} {r-q}$ гээд $x {FLIP[t]} {x}$ хариу гаргав. Зөв хариуг бичиж, шалтгааныг хэлээрэй.", f"Nomin solved ${lin(p, q)} {s} {r}$: she wrote ${p}x {s} {r-q}$ and then $x {FLIP[t]} {x}$. Give the right answer and the reason.",
             (f"$x {t} {x}$, {why[0]}", f"$x {t} {x}$, {why[1]}"), [((f"$x {FLIP[t]} {x}$, алдаагүй", f"$x {FLIP[t]} {x}$, there is no mistake"), "not-flipped" if p < 0 else "flipped-needlessly"), ((f"$x {t} {-x}$, тоон дээрх тэмдэг буруу", f"$x {t} {-x}$, the number has the wrong sign"), "sign-lost"), ((f"$x {FLIP[t]} {-x}$, тоон дээрх тэмдэг буруу", f"$x {FLIP[t]} {-x}$, the number has the wrong sign"), "sign-lost")],
             (f"Энд ${p}$ тоонд хуваасан. {why[0].capitalize()}: $x {t} {x}$.", f"Here we divide by ${p}$, and {why[1]}: $x {t} {x}$."), ("Сүүлийн алхамд ямар тоонд хуваасан бэ?", "What was the last division by?"), isolve(p, q, s, r, x, t))


@G.kind("find-the-mistake", 2, [(3, 7, "\\ge", 1, -2, -6, 3), (-2, 3, "<", 1, 1, -4, 5), (5, -4, "\\le", 11, 3, -2, 7)])
def _(p, q, s, r, a, lo, hi):
    t = FLIP[s] if p < 0 else s
    closed, right = t in ("\\le", "\\ge"), t in (">", "\\ge")
    # the picture gets one thing wrong
    bad = SOFT[t] if p > 0 else FLIP[t]
    d = lambda c, g: (f"{'битүү' if c else 'онгорхой'} цэг, {'баруун' if g else 'зүүн'} тийш", f"{'closed' if c else 'open'} dot, to the {'right' if g else 'left'}")
    bc, bg = bad in ("\\le", "\\ge"), bad in (">", "\\ge")
    opts = [x for x in ((True, True), (True, False), (False, True), (False, False)) if x != (closed, right)]
    return P(f"Марал ${lin(p, q)} {s} {r}$ тэнцэтгэл бишийн шийдийг зурагт буруу дүрсэлжээ. Цэг ямар байх, сум аль тийш чиглэх ёстой вэ?", f"The picture shows how Maral drew the solutions of ${lin(p, q)} {s} {r}$. It is wrong. What should the dot be, and which way should the arrow point?", d(closed, right),
             [(d(*x), "boundary" if x[1] == right else "wrong-side", (("Захын тоо шийдэд орох эсэхийг шалгаарай.", "Check whether the end value counts.") if x[1] == right else ("Сумны чиглэлийг дахин шалгаарай.", "Check the direction of the arrow again."))) for x in opts],
             (f"Шийд нь $x {t} {a}$. Захын тоо {'орно' if closed else 'орохгүй'}, шийд {'баруун' if right else 'зүүн'} талд.", f"The solution is $x {t} {a}$. The end value {'counts' if closed else 'does not count'} and the solutions lie to the {'right' if right else 'left'}."),
             ("Эхлээд тэнцэтгэл бишийг бодоорой.", "Solve the inequality first."), isolve(p, q, s, r, Q(a), t), fig=ineq_line(a, bad, lo, hi))


@G.kind("find-the-mistake", 3, [(40, 12, ("сурагч", "pupils"), 100), (45, 20, ("хүн", "people"), 250), (22, 8, ("хүүхэд", "children"), 95)])
def _(c, w, who, n):
    # buses / rooms: c seats each, w already placed, n people in all
    x = Q(n - w, c)
    k = math.ceil(x)
    assert x.q != 1 and n - w > 0
    u = lambda v: (f"${rat(v)}$ автобус", f"${rat(v)}$ buses")
    return P(f"${n}$ {who[0]} аялалд явна. {W(w, 'acc')} нь эцэг эхийн машинд суулгаж, үлдсэнийг ${c}$ суудалтай автобусанд суулгана. Тэмүүлэн ${c}x \\ge {n-w}$ тэнцэтгэл бишээс ${math.floor(x)}$ автобус хангалттай гэв. Зөв хариуг бичээрэй.", f"${n}$ {who[1]} are going on a trip. ${w}$ of them go in parents' cars and the rest in buses with ${c}$ seats. From ${c}x \\ge {n-w}$ Temuulen said ${math.floor(x)}$ buses are enough. Give the right answer.", u(k),
             [(u(x), "wrong-rounding", ("Автобусны тоо бүхэл байна.", "The number of buses is whole.")), (u(k + 1), "one-step-off"), (u(k - 1), "wrong-rounding", ("Зарим хүн суудалгүй үлдэнэ.", "Some people would have no seat."))],
             (f"${math.floor(x)}$ автобусанд ${c*math.floor(x)}$ суудал бий, ${n-w}$ хүнд хүрэхгүй. ${k}$ автобусанд ${c*k}$ суудал бий.", f"${math.floor(x)}$ buses have ${c*math.floor(x)}$ seats, not enough for ${n-w}$ people. ${k}$ buses have ${c*k}$ seats."),
             ("Тэмүүлэнгийн хариуг орлуулж шалгаарай.", "Substitute Temuulen's answer."), [f"{c}*{k} >= {n} - {w}", f"{c}*{k-1} < {n} - {w}"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Хялбарчлаад бодно, дараа нь асуусан зүйлд хариулна.", "Simplify, solve, then answer what was asked."),
         ("Хаалт, төсөөтэй гишүүд, тэгшитгэл, тэнцэтгэл бишийг хослуулах.", "Combine brackets, like terms, equations and inequalities."),
         ("$x$-ийг олсны дараа асуултыг дахин уншина.", "After finding $x$, read the question again."))


@H.kind("multi-step", 2, [(Q(1, 2), 4, -6, -5, 9), (Q(-1, 3), 6, 9, 5, -12), (Q(3, 4), 8, -4, -2, 5)])
def _(k, a, b, c, r):
    p, q = k * a + c, k * b
    x = (r - q) / p
    e = f"{rat(k)}({lin(a, b)}) {sg(c)}x"
    return P(f"${e} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${e} = {r}$.", f"$x = {rat(x)}$",
             [(f"$x = {rat((r + q) / p)}$", "distribute-sign"), (f"$x = {rat(-x)}$", "sign-lost"), (f"$x = {rat((r - b) / p)}$", "distribute-first-term-only"), (f"$x = {rat(r - q)}$", "forgot-to-divide"), (f"$x = {rat(x + 1)}$", "arith")],
             (f"${lin(k*a, q)} {sg(c)}x = {r}$, ${lin(p, q)} = {r}$, $x = {rat(x)}$.",) * 2, ("Хаалтыг нээгээд төсөөтэй гишүүдийг нэгтгээрэй.", "Open the bracket, then combine like terms."), [f"Eq({S(k)}*({a}*{S(x)} + ({b})) + ({c})*{S(x)}, {r})"])


@H.kind("figure", 2, [((1, 2), (2, -1), (3, 0), 31), ((2, 3), (1, 5), (4, -6), 30), ((3, -2), (2, 3), (1, 8), 45)])
def _(a, b, c, per):
    m, n = a[0] + b[0] + c[0], a[1] + b[1] + c[1]
    x = Q(per - n, m)
    L = [s[0] * x + s[1] for s in (a, b, c)]
    mx = max(L)
    assert L.count(mx) == 1 and mx < sum(L) - mx and min(L) > 0 and x.q == 1
    u = unit("см", "cm")
    return P(f"Гурвалжны талуудын урт см-ээр өгөгдсөн, периметр нь ${per}$ см. Хамгийн урт талыг олоорой.", f"The sides of the triangle are given in cm and its perimeter is ${per}$ cm. Find the longest side.", u(mx),
             [(u(x), "partial-answer", ("Энэ нь зөвхөн $x$-ийн утга.", "That is only the value of $x$.")), (u(sorted(L)[1]), "partial-answer", ("Гурван талыг бүгдийг нь бодоод жишээрэй.", "Work out all three sides and compare.")), (u(min(L)), "partial-answer", ("Гурван талыг бүгдийг нь бодоод жишээрэй.", "Work out all three sides and compare.")), (u(mx + 1), "arith")],
             (f"${lin(m, n)} = {per}$, $x = {x}$. Талууд нь ${',\\ '.join(map(str, L))}$ см.", f"${lin(m, n)} = {per}$, so $x = {x}$. The sides are ${',\\ '.join(map(str, L))}$ cm."),
             ("Гурван талын нийлбэрийг периметртэй тэнцүүлээрэй.", "Set the sum of the sides equal to the perimeter."), [f"Eq({'+'.join(f'({s[0]}*{x}+({s[1]}))' for s in (a, b, c))}, {per})", f"Eq(Max({','.join(map(str, L))}), {mx})"], fig=shape([(0, 0), (6, 0), (2.2, 3)], [lin(*c), lin(*b), lin(*a)]))


@H.kind("reverse", 2, [(2, 5, -3, 10, -3), (-3, 4, 19, 7, 2), (4, -1, 9, -6, -2)])
def _(p, q, r, c, m):
    x = Q(r - q, p)
    v = c + m * x
    return P(f"${lin(p, q)} = {r}$ бол ${back(m, c)}$ илэрхийллийн утгыг олоорой.", f"If ${lin(p, q)} = {r}$, find the value of ${back(m, c)}$.", num(v),
             [(num(x), "partial-answer", ("Энэ нь $x$-ийн утга. Илэрхийлэлд орлуулах үлджээ.", "That is $x$. It still has to be substituted.")), (num(c - m * x), "sign-lost"), (num((c + m) * x), "unlike-terms"), (num(-v), "sign-lost")],
             (f"$x = {rat(x)}$. ${c} {sg(m)} \\cdot {br(x)} = {rat(v)}$.",) * 2, ("Эхлээд $x$-ийг олоорой.", "Find $x$ first."), [solved(p, q, r, x), f"Eq({c} + ({m})*({x}), {v})"])


@H.kind("reverse", 3, [(3, -7, 8, 2, -13), (-2, 9, 1, 5, 25), (5, 6, -9, -4, 11)])
def _(p, q, r, d, s):
    x = Q(r - q, p)
    k = Q(s - d, x)
    return P(f"${lin(p, q)} = {r}$ ба $kx {sg(d)} = {s}$ тэгшитгэлийн шийд ижил. $k$-г олоорой.", f"The equations ${lin(p, q)} = {r}$ and $kx {sg(d)} = {s}$ have the same solution. Find $k$.", f"$k = {rat(k)}$",
             [(f"$k = {x}$", "partial-answer", ("Энэ нь ижил шийд, $k$ биш.", "That is the shared solution, not $k$.")), (f"$k = {rat(-k)}$", "sign-lost"), (f"$k = {rat(Q(s + d, x))}$", "wrong-inverse"), (f"$k = {s - d - x}$", "wrong-operation")],
             (f"$x = {x}$. ${lin(x, 0, 'k')} {sg(d)} = {s}$, ${lin(x, 0, 'k')} = {s-d}$, $k = {rat(k)}$.",) * 2, ("Эхний тэгшитгэлийн шийдийг хоёр дахь тэгшитгэлд орлуулаарай.", "Put the solution of the first into the second."), [solved(p, q, r, x), f"Eq({S(k)}*({x}) + ({d}), {s})"])


@H.kind("multi-step", 3, [(11, 2, -3, 5), (20, 3, 1, -7), (4, 5, -6, 14)])
def _(c, k, b, r):
    # c - k(x + b) > r
    x = Q(c - k * b - r, k)
    n = math.ceil(x) - 1
    return P(f"${c} - {k}({lin(1, b)}) > {r}$ тэнцэтгэл бишийг хангах хэдэн натурал тоо байдаг вэ?", f"How many positive integers satisfy ${c} - {k}({lin(1, b)}) > {r}$?", num(n),
             [(num(n + 1), "boundary", ("Захын тоог буруу тооцжээ.", "The end value was counted wrongly.")), (num(n + 2), "boundary", ("Тэг натурал тоо биш, захын тоо ч орохгүй.", "Zero is not positive, and the end value does not count.")), (num(n - 1), "one-step-off")],
             (f"${back(-k, c - k*b)} > {r}$, $-{k}x > {r - c + k*b}$, $x < {rat(x)}$. Натурал шийд нь $1$-ээс ${n}$ хүртэл, нийт ${n}$.", f"${back(-k, c - k*b)} > {r}$, $-{k}x > {r - c + k*b}$, $x < {rat(x)}$. The positive integers from $1$ to ${n}$ work, which makes ${n}$."),
             ("Тэнцэтгэл бишийг бодоод, натурал шийдүүдийг нь жагсаагаарай.", "Solve it, then list the positive integers that work."), [f"{c} - {k}*({n} + ({b})) > {r}", f"Eq({c} - {k}*({n+1} + ({b})) > {r}, False)"])


@H.kind("reverse", 3, [("\\le", 12, "\\ge", -3), ("<", -20, "<", -5), (">", 14, "<", -2)])
def _(s, r, t, x):
    a = Q(r, x)
    return P(f"$ax {s} {r}$ тэнцэтгэл бишийн шийд $x {t} {x}$ байв. $a$-г олоорой.", f"The solution of $ax {s} {r}$ is $x {t} {x}$. Find $a$.", f"$a = {a}$",
             [(f"$a = {-a}$", "sign-lost", ("Тэмдэг эргэсэн эсэхийг хараарай. Энэ нь $a$-гийн тэмдгийг өгнө.", "See whether the sign reversed. That gives the sign of $a$.")), (f"$a = {r * x}$", "wrong-operation"), (f"$a = {r - x}$", "wrong-operation"), (f"$a = {r + x}$", "wrong-operation")],
             (f"Захын тоо $x = {x}$ үед $ax = {r}$ тул $a = {a}$. Тэмдэг {'эргэсэн, тиймээс $a < 0$' if a < 0 else 'эргээгүй, тиймээс $a > 0$'}, таарч байна.", f"At the end value $x = {x}$ we have $ax = {r}$, so $a = {a}$. The sign {'reversed, so $a < 0$' if a < 0 else 'did not reverse, so $a > 0$'}, which fits."),
             ("Захын тоон дээр хоёр тал тэнцүү. Тэмдэг эргэсэн үү?", "The two sides are equal at the end value. Did the sign reverse?"), isolve(a, 0, s, r, Q(x), t))


@H.kind("modelling", 3, [((72, 85), 80, 100), ((64, 90, 68), 75, 100), ((88, 79), 85, 100)])
def _(g, m, mx):
    n = len(g) + 1
    x = m * n - sum(g)
    assert 0 < x <= mx and Q(sum(g), n - 1) < m
    s = " + ".join(map(str, g))
    t = lambda h, k: table([h, *[f"${i + 1}$" for i in range(n)]], [[k, *[f"${i}$" for i in g], "?"]])
    return P(f"Хүснэгтэд Маралын шалгалтын оноог өгөв.{t('Шалгалт', 'Оноо')}Бүх шалгалтын дундаж оноо дор хаяж ${m}$ байхын тулд Марал сүүлийн шалгалтад хамгийн багадаа хэдэн оноо авах ёстой вэ?", f"The table shows Maral's test scores.{t('Test', 'Score')}What is the lowest score she can get on the last test to have a mean of at least ${m}$ over all the tests?", num(x),
             [(num(m), "wrong-reason", ("Өмнөх шалгалтуудын дундаж үүнээс бага тул энэ оноо хүрэлцэхгүй.", "The mean so far is lower than this, so this score is not enough.")), (num(Q(m * n) - sum(g) - 1), "boundary"), (num(2 * m - Q(sum(g), n - 1)), "wrong-operation", ("Дунджийг биш, нийлбэрийг тооцно.", "Work with totals, not means.")), (num(x + 5), "arith")],
             (f"$\\frac{{{s} + x}}{{{n}}} \\ge {m}$, ${sum(g)} + x \\ge {m*n}$, $x \\ge {x}$.",) * 2, ("Нийлбэр хэд байх ёстой вэ?", "What must the total be?"), [f"({s} + {x})/Integer({n}) >= {m}", f"({s} + {x-1})/Integer({n}) < {m}"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн алхамтай, арга олж бодох бодлого.", "Stretch problems that need a plan and several steps."),
         ("Тэгшитгэл, тэнцэтгэл бишийн бүх аргыг хамтад нь ашиглах.", "Use everything about equations and inequalities together."),
         ("Үл мэдэгдэгчээ нэрлээд, бусад хэмжигдэхүүнийг түүгээр илэрхийлнэ.", "Name one unknown and write everything else in terms of it."))


@X.kind("modelling", 5, [(20, 56), (35, 110), (28, 82)])
def _(n, f):
    # sheep x, hens n - x
    x = Q(f - 2 * n, 2)
    assert x.q == 1 and 0 < x < n
    u = unit("хонь", "sheep")
    return P(f"Хашаанд хонь, тахиа нийлээд ${n}$ толгой, ${f}$ хөлтэй. Хэдэн хонь байна вэ?", f"A yard has sheep and hens. There are ${n}$ heads and ${f}$ legs in all. How many sheep are there?", u(x),
             [(u(n - x), "partial-answer", ("Энэ нь тахианы тоо.", "That is the number of hens.")), (u(Q(f, 4)), "missed-fixed", ("Тахианы хөлийг тооцоогүй байна.", "The hens' legs were left out.")), (u(f - 2 * n), "forgot-to-divide"), (u(Q(f, 2) - 1 if Q(f, 2).q == 1 else Q(f)), "arith")],
             (f"Хонь $x$, тахиа ${n} - x$. $4x + 2({n} - x) = {f}$, $2x + {2*n} = {f}$, $x = {x}$.", f"Let there be $x$ sheep and ${n} - x$ hens. $4x + 2({n} - x) = {f}$, $2x + {2*n} = {f}$, $x = {x}$."),
             ("Хонийг $x$ гэвэл тахианы тоог $x$-ээр илэрхийлээрэй.", "If there are $x$ sheep, write the number of hens using $x$."), [f"Eq(4*{x} + 2*({n} - {x}), {f})"])


@X.kind("multi-step", 5, [(3, 1, 2, 2, -1), (2, -5, 3, 4, 2), (4, 3, 5, -1, 1)])
def _(a, b, c, d, r):
    # (1/c)( (x + b)/a - d ) = r
    x = (r * c + d) * a - b
    e = f"\\frac{{1}}{{{c}}}\\left({F(lin(1, b), a)} {sg(-d)}\\right)"
    return P(f"${e} = {r}$ тэгшитгэлийг бодоорой.", f"Solve ${e} = {r}$.", f"$x = {x}$",
             [(f"$x = {(r*c + d)*a + b}$", "wrong-inverse"), (f"$x = {(r*c - d)*a - b}$", "wrong-inverse"), (f"$x = {(r*c + d)*a}$", "partial-answer", ("Сүүлийн алхам дутуу байна.", "The last step is missing.")), (f"$x = {-x}$", "sign-lost")],
             (f"${F(lin(1, b), a)} {sg(-d)} = {r*c}$, ${F(lin(1, b), a)} = {r*c+d}$, ${lin(1, b)} = {(r*c+d)*a}$, $x = {x}$.",) * 2, ("Хамгийн гадна талын үйлдлээс эхэлж буцаагаарай.", "Undo the outermost operation first."), [f"Eq((({x} + ({b}))/Integer({a}) - ({d}))/Integer({c}), {r})"])


@X.kind("multi-step", 5, [(2, 3, -5, -3, 2, -7), (3, -4, -10, -2, 5, -3), (4, 1, -11, -5, 3, -22)])
def _(p, q, r, m, b, s):
    # px + q > r  and  mx + b >= s, m < 0
    lo, hi = Q(r - q, p), Q(s - b, m)
    ns = [n for n in range(-20, 21) if p * n + q > r and m * n + b >= s]
    k = len(ns)
    return P(f"Бүхэл тоо $x$ нь ${lin(p, q)} > {r}$ ба ${back(m, b)} \\ge {s}$ хоёр нөхцөлийг зэрэг хангана. Ийм $x$ хэд байдаг вэ?", f"An integer $x$ satisfies both ${lin(p, q)} > {r}$ and ${back(m, b)} \\ge {s}$. How many such $x$ are there?", num(k),
             [(num(k + 1), "boundary"), (num(k - 1), "boundary"), (num(k + 2), "boundary")],
             (f"$x > {rat(lo)}$ ба $x \\le {rat(hi)}$. Тохирох тоонууд: ${',\\ '.join(map(str, ns))}$. Нийт ${k}$.", f"$x > {rat(lo)}$ and $x \\le {rat(hi)}$. The integers are ${',\\ '.join(map(str, ns))}$, which makes ${k}$."),
             ("Хоёр тэнцэтгэл бишийг тус тусад нь бодоод, нэг тоон шулуун дээр зураарай.", "Solve each one, then draw both on one number line."),
             [f"{p}*({ns[0]}) + ({q}) > {r}", f"Eq({p}*({ns[0]-1}) + ({q}) > {r}, False)", f"{m}*({ns[-1]}) + {b} >= {s}", f"Eq({m}*({ns[-1]+1}) + {b} >= {s}, False)", f"Eq({ns[-1]} - ({ns[0]}) + 1, {k})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
