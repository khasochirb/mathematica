# -*- coding: utf-8 -*-
"""Integrated Math 2 · Probability.

Skill: list or measure the sample space, join events with the addition rule,
let a condition change the denominator, test independence with a product, and
put the rules together on a tree, also when the numbers come from a graph, an
equation, a circle, similar figures or a solid.
What goes wrong: outcomes that are not equally likely are counted as if they
were, the overlap is counted twice, the old total stays under a condition, a
condition is read the wrong way round, independence is assumed, a ratio of
lengths is taken for a ratio of areas.
Can do it: say what the sample space is, name the rule the wording asks for,
and use algebra or geometry to get the numbers that the rule needs.
"""
import math
from itertools import combinations, product

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, ang, arc, circle, cone_fig, curve, dec, geo_fig, lin, note, plane, polygon, rat, region, seg, table
from chart_kit import spinner, tree, venn

UNIT, PREFIX = "probability", "im2-pr"
TITLE = ("Магадлал", "Probability")
BLURB = ("Боломжит үр дүнгийн орон, нэгдэл ба огтлолцол, хоёр чиглэлт хүснэгт ба нөхцөлт магадлал, хараат бус байдал, дүрмүүдийг хослуулах нь.",
         "Sample spaces, unions and intersections, two-way tables and conditional probability, independence, and the rules put together.")
MASTERY = {
    "skill": ("Боломжит үр дүнг тоолж эсвэл хэмжиж, нийлбэр, үржвэр, нөхцөлийн дүрмийг зөв хэрэглэж магадлал олно.",
              "Count or measure the possible outcomes and use the rules for sums, products and conditions to find a probability."),
    "mistakes": [
        ("Давхцлыг хасахгүйгээр хоёр магадлалыг нэмэх.", "Adding two probabilities without taking away the overlap."),
        ("Нөхцөл мэдэгдсэн хойно нийт дүнд хуваах.", "Dividing by the grand total after a condition is known."),
        ("$P(A \\mid B)$ ба $P(B \\mid A)$ хоёрыг андуурах.", "Mixing up $P(A \\mid B)$ and $P(B \\mid A)$."),
        ("Хараат бус эсэхийг шалгалгүй магадлалуудыг үржүүлэх.", "Multiplying probabilities without testing independence."),
        ("Талбайн харьцааны оронд уртын харьцааг авах.", "Taking a ratio of lengths for a ratio of areas."),
        ("Модны схемийн замын дагуу нэмэх.", "Adding along a path of a tree diagram."),
    ],
    "canDo": ("График, дүрс, тэгшитгэл, хүснэгтээс боломжит үр дүнгийн орныг тодорхойлж, өгүүлбэрт тохирох дүрмээр магадлалыг олж, хариугаа шалгана.",
              "Find the sample space in a graph, a figure, an equation or a table, use the rule the wording asks for, and check the result."),
}
WHY.update({
    "opposite": ("Энэ нь эсрэг үзэгдлийн магадлал.", "That is the probability of the opposite event."),
    "missed": ("Нэг таатай үр дүнг орхижээ.", "One favourable outcome was missed."),
    "extra": ("Тохирохгүй нэг үр дүнг тоолжээ.", "One outcome that does not fit was counted."),
    "no-overlap": ("Давхцлыг хоёр удаа тоолжээ. Нэг удаа хасна.", "The overlap was counted twice. Take it away once."),
    "exactly-one": ("Энэ нь яг нэг нь болох магадлал. «Эсвэл» нь хоёулаа болохыг бас багтаана.", "That is the probability of exactly one. “Or” also includes both."),
    "old-total": ("Нөхцөлийг тооцоогүй: хуваарьт бүх үр дүн үлджээ.", "The condition was not used: the denominator still holds every outcome."),
    "condition-only": ("Энэ нь мэдэгдсэн нөхцөлийн өөрийнх нь магадлал.", "That is the probability of the known condition itself."),
    "length-ratio": ("Уртын харьцааг авчээ. Талбайн харьцаа нь түүний квадрат.", "This is the ratio of lengths. The ratio of areas is its square."),
    "reversed": ("Нөхцөл ба үзэгдлийн байрыг сольжээ.", "The condition and the event have changed places."),
    "one-path": ("Нэг л замыг тооцжээ. Тохирох бусад зам бий.", "Only one path was used. There are other paths that fit."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Try several examples."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
})
FR = (" Хураасан энгийн бутархайгаар бичээрэй.", " Write a fraction in lowest terms.")
DC = (" Аравтын бутархайгаар бичээрэй.", " Write a decimal.")
PT = ("цэгийг санамсаргүйгээр авав", "point is taken at random")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def x_(s):
    return f"${s}$"


def eq(a, v):
    return f"Eq({a}, {S(v)})"


def fs(*pairs, f=n):
    """Wrong values with their tags; None is dropped."""
    return [(f(p[0]), *p[1:]) for p in pairs if p[0] is not None]


def share(ok, space):
    """The part of equally likely outcomes that satisfy ok."""
    space = list(space)
    return Q(sum(1 for s in space if ok(s)), len(space))


def near(v, inside, cond=lambda x, y: True, x=(0, 1), y=(0, 1), N=400):
    """A second look at a ratio of areas: midpoints of a fine grid."""
    a = b = 0
    for i in range(N):
        for j in range(N):
            p = (x[0] + (x[1] - x[0]) * (i + .5) / N, y[0] + (y[1] - y[0]) * (j + .5) / N)
            if cond(*p):
                a += 1
                b += bool(inside(*p))
    assert abs(b / a - float(v)) < .008, (float(v), b / a)


ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


def claim(pre, mn, en, k, why, hint, fb, check):
    """A sentence judged always, sometimes or never."""
    rest = [w for j, w in enumerate(ASN) if j != k]
    return P(f"{pre[0]}«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.",
             f"{pre[1]}“{en}” How often is this true? Answer with one of the three words always, sometimes, never.",
             ASN[k], [*[(w, "example", t) for w, t in zip(rest, fb)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, check)


def par_(k, e):
    return e if k == 1 else f"{k}({e})"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Боломжит үр дүнгийн орон", "The sample space"),
         ("Эхлээд бүх үр дүнг, дараа нь таатайг нь тоолно. Үр дүнгүүд адил боломжтой байх ёстой.", "Count all the outcomes first, then the favourable ones. The outcomes must be equally likely."),
         ("График, тэгшитгэл, дүрсээс боломжит үр дүнгийн орныг гаргаж магадлал олох.", "Find the sample space in a graph, an equation or a figure and work out a probability."),
         ("$P(A) = \\frac{|A|}{|S|}$. Энд $S$ нь бүх үр дүнгийн олонлог, $|A|$ нь $A$ үзэгдэлд тохирох үр дүнгийн тоо.", "$P(A) = \\frac{|A|}{|S|}$. Here $S$ is the set of all outcomes and $|A|$ is the number of outcomes that belong to the event $A$."))


@A.kind("recall", 1, [(1, 20), (2, 20), (3, 30)])
def _(k, N):
    good = [k * i for i in range(1, N + 1) if math.isqrt(k * i) ** 2 == k * i]
    v = Q(len(good), N)
    assert v == share(lambda i: sp.sqrt(k * i).is_rational, range(1, N + 1))
    L = f"$\\sqrt{{{k}}},\\ \\sqrt{{{2 * k}}},\\ \\sqrt{{{3 * k}}},\\ \\ldots,\\ \\sqrt{{{k * N}}}$"
    G = "$" + ",\\ ".join(map(str, good)) + "$"
    return P(f"${N}$ карт дээр {L} гэсэн тоонуудыг нэг нэгээр нь бичжээ. Нэг картыг санамсаргүйгээр авав. Карт дээрх тоо рационал байх магадлал хэд вэ?{FR[0]}", f"The numbers {L} are written on ${N}$ cards, one on each. One card is taken at random. What is the probability that its number is rational?{FR[1]}",
             n(v), fs((1 - v, "opposite", ("Энэ нь иррационал тоо гарах магадлал.", "That is the probability of an irrational number.")), (v - Q(1, N), "missed"), (v + Q(1, N), "extra"), (v / 2, "arith")),
             (f"Язгуур доорх тоо бүтэн квадрат байвал л язгуур нь рационал. Ийм тоо нь {G}. Магадлал: $\\frac{{{len(good)}}}{{{N}}}$.", f"The root is rational only when the number under it is a perfect square. These are {G}. The probability is $\\frac{{{len(good)}}}{{{N}}}$."),
             ("Язгуур доорх тоонуудаас аль нь бүтэн квадрат вэ?", "Which numbers under the roots are perfect squares?"), [eq(f"Rational({len(good)},{N})", v)])


@A.kind("figure", 1, [((1, 0, -4), (1, 2), (-3, 3), "<"), ((1, -2, -2), (1, -2), (-2, 4), ">"), ((-1, 0, 5), (1, -1), (-3, 3), "\\ge")])
def _(p, l, R_, s):
    f, g = (lambda t: p[0] * t * t + p[1] * t + p[2]), (lambda t: l[0] * t + l[1])
    X = range(R_[0], R_[1] + 1)
    assert all(-6 <= h(t) <= 6 for h in (f, g) for t in X)
    lo, up, same = [[t for t in X if c(t)] for c in (lambda t: f(t) < g(t), lambda t: f(t) > g(t), lambda t: f(t) == g(t))]
    good = lo if s == "<" else up if s == ">" else sorted(up + same)
    N = len(X)
    v, w = Q(len(good), N), Q(len(lo if s == "<" else up) + (0 if s == "\\ge" else len(same)), N)
    a, b = min(same), max(same)
    ln = Q(b - a, N - 1) if (s == "<" or p[0] < 0) else 1 - Q(b - a, N - 1)
    G = "$" + ",\\ ".join(map(str, good)) + "$"
    return P(f"Зурагт $f$ функцийн график парабол, $g$ функцийн график шулуун. ${R_[0]}$-ээс ${R_[1]}$ хүртэлх бүхэл тоонуудаас нэг $x$ тоог санамсаргүйгээр авав. $f(x) {s} g(x)$ байх магадлал хэд вэ?{FR[0]}".replace("$-2$-ээс", "$-2$-оос").replace("$-3$-ээс", "$-3$-аас"),
             f"In the figure the graph of $f$ is a parabola and the graph of $g$ is a line. One integer $x$ is taken at random from the integers from ${R_[0]}$ to ${R_[1]}$. What is the probability that $f(x) {s} g(x)$?{FR[1]}",
             n(v), fs((w, "boundary", ("Графикууд огтлолцох хоёр цэгийн $x$-ийг буруу тооцжээ. Тэнд $f(x) = g(x)$.", "The two $x$-values where the graphs meet were treated wrongly. There $f(x) = g(x)$.")), (1 - v, "opposite"),
                      (ln, "length", ("Хэрчмийн уртыг авчээ. Энд бүхэл тоонуудыг тоолно.", "This is a ratio of lengths. Here integers are counted.")), (Q(len(good), N - 1), "total", (f"Завсарт ${N}$ бүхэл тоо бий: хоёр үзүүр нь хоёулаа орно.", f"There are ${N}$ integers in the range: both ends belong to it."))),
             (f"Нийт ${N}$ бүхэл тоо бий. Графикаас нөхцөлд тохирох $x$: {G}. Магадлал: $\\frac{{{len(good)}}}{{{N}}}$.", f"There are ${N}$ integers. From the graph, the values of $x$ that fit are {G}. The probability is $\\frac{{{len(good)}}}{{{N}}}$."),
             ("Бүхэл $x$ бүрд аль график нь дээгүүр байгааг хараарай.", "Above each integer $x$, see which of the two graphs is higher."), [eq(f"Rational({len(good)},{N})", v)],
             fig=plane(x=(-6, 6), y=(-6, 6), lines=[l], paths=curve(f, (-6, 6), (-6, 6))))


@A.kind("recall", 2, [(7, 12), (-6, 10), (8, 20)])
def _(b, N):
    x = sp.symbols("x")
    pairs = [(i, abs(b) - i) for i in range(1, abs(b) // 2 + 1) if i * (abs(b) - i) <= N]
    good = [c for c in range(1, N + 1) if len(sp.factor_list(x ** 2 + b * x + c)[1]) == 2 or sp.factor_list(x ** 2 + b * x + c)[1][0][1] == 2]
    assert good == sorted(i * j for i, j in pairs)
    v = Q(len(good), N)
    T = f"x^2 {'+' if b > 0 else '-'} {abs(b)}x + c"
    sgn = "" if b > 0 else "-"
    G = "$, $".join(f"{sgn}{i} \\cdot {f'(-{j})' if sgn else j} = {i * j}" if not sgn else f"(-{i}) \\cdot (-{j}) = {i * j}" for i, j in pairs)
    return P(f"$1$-ээс ${N}$ хүртэлх натурал тоонуудаас нэгийг санамсаргүйгээр авч ${T}$ гэсэн гурван гишүүнтэд $c$-ийн оронд бичив. Гурван гишүүнт бүхэл коэффициенттэй хоёр шугаман үржигдэхүүнд задрах магадлал хэд вэ?{FR[0]}".replace("$c$-ийн", "$c$-гийн"),
             f"One of the natural numbers from $1$ to ${N}$ is taken at random and written in place of $c$ in the trinomial ${T}$. What is the probability that the trinomial factors into two linear factors with integer coefficients?{FR[1]}",
             n(v), fs((v - Q(1, N), "missed", ("Нэг хос тоог орхижээ.", "One pair of numbers was missed.")), (1 - v, "opposite"), (v + Q(1, N), "extra"), (Q(1, 2), "arith")),
             (f"Нийлбэр нь ${b}$, үржвэр нь $c$ байх бүхэл тоон хосууд: ${G}$. Тохирох ${len(good)}$ утга бий: ${rat(v)}$.", f"The pairs of integers with sum ${b}$ and product $c$ are ${G}$. That is ${len(good)}$ values: ${rat(v)}$."),
             (f"Нийлбэр нь ${b}$ байх хосуудыг бичээд үржвэрийг нь олоорой.", f"Write the pairs with sum ${b}$ and find their products."), [eq(f"Rational({len(good)},{N})", v), *[f"Eq(({b})**2 - 4*{c}, {math.isqrt(b * b - 4 * c)}**2)" for c in good]])


@A.kind("figure", 2, [((1, 3, 2, 6, 4, 5), 15, ">"), ((2, 1, 3, 6, 5, 4), 13, ">"), ((3, 1, 5, 2, 6, 4), 16, "<")])
def _(c, t, s):
    # strip c0 c1 c2 c3, wings c4 above and c5 below c1; opposite: c0-c2, c1-c3, c4-c5
    pr = [(c[0], c[2]), (c[1], c[3]), (c[4], c[5])]
    assert sorted(c) == list(range(1, 7))
    side = [21 - a - b for a, b in pr]
    ok = (lambda q: q > t) if s == ">" else (lambda q: q < t)
    k = sum(map(ok, side))
    v = Q(k, 3)
    bad = Q(sum(ok(21 - a - b) for a, b in ((c[0], c[1]), (c[2], c[3]), (c[4], c[5]))), 3)
    assert 0 < k < 3
    pts, objs = {}, []
    for i, (x, y) in enumerate(((0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (1, -1))):
        for j, (u, w) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            pts[f"p{i}{j}"] = (x + u, y + w)
        pts[f"n{i}"] = (x + .5, y + .5)
        objs += [polygon(*[f"p{i}{j}" for j in range(4)]), note(f"n{i}", c[i])]
    J = "$, $".join(f"{a} + {b} = {a + b}" for a, b in pr)
    W_ = ("их", "greater") if s == ">" else ("бага", "less")
    return P(f"Зургийн дэлгээсээр куб эвхэж, ширээн дээр шидэв. Дээд ба доод талаас бусад нь хажуугийн дөрвөн тал. Хажуугийн дөрвөн тал дээрх тооны нийлбэр ${t}$-аас {W_[0]} байх магадлал хэд вэ?{FR[0]}",
             f"The net in the figure is folded into a cube, and the cube is thrown onto a table. The four faces other than the top and the bottom are the side faces. What is the probability that the sum of the numbers on the four side faces is {W_[1]} than ${t}$?{FR[1]}",
             n(v), fs((1 - v, "opposite"), (Q(1, 6), "one-face", ("Эсрэг талуудын хос бүрийн аль ч тал нь дээшээ харж болно.", "Either face of each opposite pair can be on top.")), (Q(1, 2), "pairs", ("Эсрэг талуудын гурван хос адил боломжтой тул хариуны хуваарь $3$ байна.", "The three pairs of opposite faces are equally likely, so the denominator is $3$.")), (bad, "neighbours", ("Дэлгээсэд зэргэлдээ байгаа талуудыг эсрэг тал гэж авчээ.", "Faces that are neighbours in the net were taken as opposite."))),
             (f"Эсрэг талуудын нийлбэр: ${J}$. Бүх тооны нийлбэр $21$ тул хажуугийн нийлбэр ${side[0]}$, ${side[1]}$ эсвэл ${side[2]}$, эдгээр нь адил боломжтой. Магадлал: ${rat(v)}$.", f"The sums of opposite faces are ${J}$. All the numbers add up to $21$, so the side faces add up to ${side[0]}$, ${side[1]}$ or ${side[2]}$, and these are equally likely. The probability is ${rat(v)}$."),
             ("Дэлгээсэд аль талууд эсрэг тал болохыг эхлээд олоорой.", "First find which faces of the net end up opposite each other."), [eq(f"Rational({k},3)", v), f"Eq(21 - {pr[0][0]} - {pr[0][1]}, {side[0]})"], fig=geo_fig(pts, objs, height=170))


@A.kind("reverse", 3, [6, 10, 8])
def _(N):
    p = Q(4 * N - 4, N * N)
    x = sp.symbols("x")
    r = sp.solve(p * x ** 2 - 4 * x + 4, x)
    other = [t for t in r if t != N][0]
    assert N in r and other.q > 1
    pts, objs = {}, []
    X0 = 0
    for m_ in (3, 4, 5):
        for i in range(m_):
            for j in range(m_):
                q = f"s{m_}{i}{j}"
                for k, (u, w) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                    pts[f"{q}{k}"] = (X0 + i + u, j + w)
                objs.append(polygon(*[f"{q}{k}" for k in range(4)], **({"fill": True} if i in (0, m_ - 1) or j in (0, m_ - 1) else {})))
        pts[f"t{m_}"] = (X0 + m_ / 2, -.8)
        objs.append(note(f"t{m_}", m_))
        X0 += m_ + 1.5
    a, b = p.p, p.q
    return P(f"Зурагт хээний $3$, $4$, $5$ дугаар дүрсийг үзүүлэв. $n$ дугаар дүрс нь $n$ мөр, $n$ баганатай ба захын хавтангууд нь будсан. $n$ дугаар дүрсээс нэг хавтанг санамсаргүйгээр авахад будсан байх магадлал ${rat(p)}$. $n$-ийг олоорой.",
             f"The drawing shows figures $3$, $4$ and $5$ of a pattern. Figure number $n$ has $n$ rows and $n$ columns of tiles, and the tiles on the edge are shaded. If one tile of figure number $n$ is taken at random, the probability that it is shaded is ${rat(p)}$. Find $n$.",
             n(N), fs((N - 2, "inner", ("Энэ нь дотор талын будаагүй квадратын талын урт.", "That is the side of the unshaded square inside.")), (N * N, "tiles", ("Энэ нь бүх хавтангийн тоо. Дүрсийн дугаарыг асуусан.", "That is the number of all the tiles. The number of the figure is asked for.")), (other, "other-root", ("Энэ нь квадрат тэгшитгэлийн нөгөө шийд. Дүрсийн дугаар натурал тоо байна.", "That is the other solution of the quadratic equation. The number of a figure is a natural number.")), (4 * N - 4, "halfway")),
             (f"Захад $n^2 - (n - 2)^2 = 4n - 4$ хавтан бий. $\\frac{{4n - 4}}{{n^2}} = {rat(p)}$, эндээс ${a}n^2 - {4 * b}n + {4 * b} = 0$. Шийд нь $n = {N}$ ба $n = {rat(other)}$. $n$ натурал тоо тул $n = {N}$." , f"There are $n^2 - (n - 2)^2 = 4n - 4$ tiles on the edge. From $\\frac{{4n - 4}}{{n^2}} = {rat(p)}$ we get ${a}n^2 - {4 * b}n + {4 * b} = 0$. The solutions are $n = {N}$ and $n = {rat(other)}$. Since $n$ is a natural number, $n = {N}$."),
             ("Будсан хавтангийн тоог $n$-ээр илэрхийлээрэй: бүх хавтангаас дотор талынхыг хасна.", "Write the number of shaded tiles with $n$: all the tiles minus those inside."), [eq(f"Rational(4*{N}-4, {N}**2)", p), eq(f"{a}*({S(other)})**2 - {4 * b}*({S(other)}) + {4 * b}", 0)], fig=geo_fig(pts, objs, height=150))


@A.kind("figure", 3, [(6, 200, "a"), (3, 180, "a"), (12, 200, "b")])
def _(k, c, w):
    x = sp.symbols("x", positive=True)
    X, = sp.solve(x ** 2 + k * x + c - 360, x)
    ang_ = {"a": X ** 2, "b": k * X, "c": c}
    v = Q(ang_[w], 360)
    oth = Q(ang_["b" if w == "a" else "a"], 360)
    L = "x^2" if w == "a" else f"{k}x"
    return P(f"Зурагт эргэгчийн гурван хэсгийн төв өнцгийг градусаар өгчээ. Сум хаана ч адил боломжтой зогсоно. Сум ${L}$ гэсэн хэсэг дээр зогсох магадлал хэд вэ?{FR[0]}",
             f"In the figure the central angles of the three sectors of a spinner are given in degrees. The pointer is equally likely to stop anywhere. What is the probability that it stops on the sector marked ${L}$?{FR[1]}",
             n(v), fs((oth, "other", ("Энэ нь $x$ орсон нөгөө хэсгийн магадлал.", "That is the probability of the other sector with an $x$.")), (Q(c, 360), "other", (f"Энэ нь ${c}$ гэсэн хэсгийн магадлал.", f"That is the probability of the sector marked ${c}$.")), (Q(X, 360), "halfway", (f"$x = {X}$ бол хэсгийн өнцөг биш. ${L}$-ийг тооцоорой.".replace("x^2$-ийг", "x^2$-ыг"), f"$x = {X}$ is not the angle of the sector. Work out ${L}$."))),
             (f"$x^2 + {k}x + {c} = 360$, $x^2 + {k}x - {360 - c} = 0$, $(x - {X})(x + {X + k}) = 0$. $x > 0$ тул $x = {X}$, хэсгийн өнцөг ${ang_[w]}^\\circ$. Магадлал: $\\frac{{{ang_[w]}}}{{360}} = {rat(v)}$.", f"$x^2 + {k}x + {c} = 360$, $x^2 + {k}x - {360 - c} = 0$, $(x - {X})(x + {X + k}) = 0$. Since $x > 0$, $x = {X}$, and the angle of the sector is ${ang_[w]}^\\circ$. The probability is $\\frac{{{ang_[w]}}}{{360}} = {rat(v)}$."),
             ("Гурван төв өнцгийн нийлбэр хэдэн градус вэ?", "How many degrees do the three central angles add up to?"), [f"Eq({X}**2 + {k}*{X} + {c}, 360)", eq(f"Rational({X ** 2 if w == 'a' else k * X}, 360)", v)],
             fig=spinner([("x²", int(X) ** 2), (f"{k}x", k * int(X)), (str(c), c)]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нэгдэл, огтлолцол, гүйцээлт", "Unions, intersections and complements"),
         ("$A \\cup B$: дор хаяж нэг нь болно. $A \\cap B$: хоёулаа болно. $\\overline{A}$: $A$ болохгүй.", "$A \\cup B$: at least one of them happens. $A \\cap B$: both happen. $\\overline{A}$: $A$ does not happen."),
         ("Давхцлыг олж, магадлалын нийлбэрийн дүрмийг тэгшитгэлтэй хослуулах.", "Find the overlap and join the addition rule with an equation."),
         ("$P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$, $P(\\overline{A}) = 1 - P(A)$. Нийцгүй үзэгдлүүдийн хувьд $P(A \\cap B) = 0$.", "$P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$, $P(\\overline{A}) = 1 - P(A)$. For mutually exclusive events $P(A \\cap B) = 0$."))


@B.kind("recall", 1, [(0, 45, 40, 20), (1, 50, 35, 15), (2, 30, 60, 15)])
def _(i, a, b, c):
    a, b, c = (Q(t, 100) for t in (a, b, c))
    v = a + b - c
    assert c <= min(a, b) and v <= 1
    T = [(("Карт бүр дээр нэг дөрвөн өнцөгт зурсан", "A quadrilateral is drawn on every card"), ("тэгш өнцөгт", "a rectangle"), ("ромбо", "a rhombus"), ("квадрат", "a square"),
          ("Тэгш өнцөгт бөгөөд ромбо байх дөрвөн өнцөгт нь квадрат.", "A quadrilateral that is both a rectangle and a rhombus is a square.")),
         (("Карт бүр дээр нэг гурвалжин зурсан", "A triangle is drawn on every card"), ("адил хажуут гурвалжин", "an isosceles triangle"), ("тэгш өнцөгт гурвалжин", "a right triangle"), ("$45^\\circ$, $45^\\circ$, $90^\\circ$ өнцөгтэй гурвалжин", "a triangle with angles $45^\\circ$, $45^\\circ$, $90^\\circ$"),
          ("Адил хажуут бөгөөд тэгш өнцөгт гурвалжны өнцгүүд $45^\\circ$, $45^\\circ$, $90^\\circ$.", "A triangle that is both isosceles and right has the angles $45^\\circ$, $45^\\circ$, $90^\\circ$.")),
         (("Карт бүр дээр нэг параллелограмм зурсан", "A parallelogram is drawn on every card"), ("диагоналиуд нь тэнцүү", "its diagonals are equal"), ("диагоналиуд нь перпендикуляр", "its diagonals are perpendicular"), ("квадрат", "it is a square"),
          ("Диагоналиуд нь тэнцүү бөгөөд перпендикуляр параллелограмм нь квадрат.", "A parallelogram whose diagonals are equal and perpendicular is a square."))][i]
    return P(f"{T[0][0]}. Нэг картыг санамсаргүйгээр авав. $A$: {T[1][0]}. $B$: {T[2][0]}. $C$: {T[3][0]}. $P(A) = {dec(a)}$, $P(B) = {dec(b)}$, $P(C) = {dec(c)}$. $P(A \\cup B)$-г олоорой.{DC[0]}",
             f"{T[0][1]}. One card is taken at random. $A$: {T[1][1]}. $B$: {T[2][1]}. $C$: {T[3][1]}. $P(A) = {dec(a)}$, $P(B) = {dec(b)}$, $P(C) = {dec(c)}$. Find $P(A \\cup B)$.{DC[1]}",
             d(v), fs((a + b, "no-overlap"), (a + b - 2 * c, "exactly-one"), (1 - v, "opposite"), (a + b + c, "arith"), f=d),
             (f"{T[4][0]} Иймд $P(A \\cap B) = P(C) = {dec(c)}$ ба $P(A \\cup B) = {dec(a)} + {dec(b)} - {dec(c)} = {dec(v)}$.", f"{T[4][1]} So $P(A \\cap B) = P(C) = {dec(c)}$ and $P(A \\cup B) = {dec(a)} + {dec(b)} - {dec(c)} = {dec(v)}$."),
             ("$A$ ба $B$ хоёулаа болсон карт дээр ямар дүрс байх вэ?", "What shape is on the card if both $A$ and $B$ happen?"), [eq(f"{S(a)}+{S(b)}-{S(c)}", v)])


@B.kind("multi-step", 2, [(60, (3, 4), (2, 3)), (100, (1, 4), (4, 5)), (60, (2, 5), (1, 3))])
def _(N, s, t):
    A_, B_ = set(range(s[0], N + 1, s[1])), set(range(t[0], N + 1, t[1]))
    both = sorted(A_ & B_)
    v = share(lambda i: i in A_ or i in B_, range(1, N + 1))
    lst = lambda u: f"${u[0]},\\ {u[0] + u[1]},\\ {u[0] + 2 * u[1]},\\ \\ldots$"
    G = "$" + ",\\ ".join(map(str, both)) + "$"
    a, b, c = len(A_), len(B_), len(both)
    return P(f"$1$-ээс ${N}$ хүртэлх натурал тоонуудаас нэгийг санамсаргүйгээр авав. Тэр тоо {lst(s)} ба {lst(t)} гэсэн хоёр арифметик прогрессын дор хаяж нэгнийх нь гишүүн байх магадлал хэд вэ?{FR[0]}",
             f"One of the natural numbers from $1$ to ${N}$ is taken at random. What is the probability that it is a term of at least one of the two arithmetic sequences {lst(s)} and {lst(t)}?{FR[1]}",
             n(v), fs((Q(a + b, N), "no-overlap"), (Q(a + b - 2 * c, N), "exactly-one"), (Q(c, N), "both", ("Энэ нь хоёр прогрессын ерөнхий гишүүн байх магадлал.", "That is the probability of a term of both sequences.")), (1 - v, "opposite")),
             (f"Прогрессууд энэ завсарт ${a}$ ба ${b}$ гишүүнтэй. Ерөнхий гишүүд нь {G}, нийт ${c}$, тэдний ялгавар ${s[1] * t[1]}$. $\\frac{{{a} + {b} - {c}}}{{{N}}} = {rat(v)}$.", f"In this range the sequences have ${a}$ and ${b}$ terms. The common terms are {G}, ${c}$ in all, with common difference ${s[1] * t[1]}$. $\\frac{{{a} + {b} - {c}}}{{{N}}} = {rat(v)}$."),
             ("Хоёр прогрессын ерөнхий гишүүд өөрсдөө ямар дараалал үүсгэх вэ?", "What sequence do the common terms of the two sequences form?"), [eq(f"Rational({a}+{b}-{c},{N})", v)])


@B.kind("reverse", 2, [(35, 0), (60, 10), (45, -20)])
def _(a, k):
    a, k = Q(a, 100), Q(k, 100)
    v = 1 + k - a
    ok = [x for x in (Q(i, 100) for i in range(101)) if x <= min(a, v) and x - k >= 0 and a + v - x + (x - k) == 1]
    assert ok and 0 < v < 1
    c = ("", "greater" if k > 0 else "less")
    mn = "хоёулаа болох магадлал нь аль нь ч болохгүй байх магадлалтай тэнцүү" if k == 0 else f"хоёулаа болох магадлал нь аль нь ч болохгүй байх магадлалаас ${dec(abs(k))}$-ээр их" if k > 0 else f"хоёулаа болох магадлал нь аль нь ч болохгүй байх магадлалаас ${dec(abs(k))}$-оор бага"
    en = "the probability that both happen is equal to the probability that neither happens" if k == 0 else f"the probability that both happen is ${dec(abs(k))}$ {c[1]} than the probability that neither happens"
    s = "" if k == 0 else f" {'+' if k > 0 else '-'} {dec(abs(k))}"
    return P(f"$A$, $B$ хоёр үзэгдлийн {mn}. $P(A) = {dec(a)}$. $P(B)$-г олоорой.{DC[0]}", f"For two events $A$ and $B$, {en}. $P(A) = {dec(a)}$. Find $P(B)$.{DC[1]}",
             d(v), [*fs((1 - a if k else None, "ignored", ("Хоёр магадлалын зөрүүг тооцоогүй байна.", "The difference between the two probabilities was not used.")), (1 - a - k if k else None, "direction", ("Зөрүүг эсрэг тийш нь тооцжээ.", "The difference was used in the wrong direction.")), (a, "same", ("$P(B) = P(A)$ гэж үзэх шалтгаан алга. Дөрвөн мужийн нийлбэр $1$ байх ёстой.", "There is no reason for $P(B) = P(A)$. The four regions must add up to $1$.")), f=d),
                    (("олох боломжгүй", "cannot be found"), "cannot", ("Огтлолцлын магадлал мэдэгдэхгүй ч $P(B)$ тодорхойлогдоно.", "$P(B)$ is fixed even though the overlap is not known.")), (d(Q(9, 10)), "arith")],
             (f"$P(A \\cap B) = x$ гэе. Аль нь ч болохгүй байх магадлал $1 - ({dec(a)} + P(B) - x)$. Нөхцөлөөр $x = 1 - {dec(a)} - P(B) + x{s}$. Эндээс $x$ хасагдаж, $P(B) = 1 - {dec(a)}{s} = {dec(v)}$.", f"Let $P(A \\cap B) = x$. The probability of neither is $1 - ({dec(a)} + P(B) - x)$. The condition says $x = 1 - {dec(a)} - P(B) + x{s}$. Here $x$ cancels, and $P(B) = 1 - {dec(a)}{s} = {dec(v)}$."),
             ("Хоёулаа болох магадлалыг $x$ гэж тэмдэглээд, аль нь ч болохгүй байх магадлалыг бичээрэй.", "Call the probability of both $x$ and write down the probability of neither."), [eq(f"1-{S(a)}+({S(k)})", v), eq(f"{S(a)}+{S(v)}-{S(ok[0])}+({S(ok[0])}-({S(k)}))", 1)])


@B.kind("figure", 3, [(("x²", "x", "2x", 2), 30, 4, ("$A$, $B$ хоёрын яг нэгэнд нь явдаг", "goes to exactly one of $A$ and $B$"), "xor"), (("3x", "x²", 4, "2x"), 40, 4, ("$A$ дугуйланд явдаг", "goes to club $A$"), "A"), (("2x", 4, "x²", 6), 45, 5, ("$B$ дугуйланд явдаг", "goes to club $B$"), "B")])
def _(c, T, X, e, w):
    x = sp.symbols("x")
    E_ = [sp.sympify(str(t).replace("x²", "x**2").replace("2x", "2*x").replace("3x", "3*x")) for t in c]
    r = sp.solve(sum(E_) - T, x)
    assert max(r) == X and min(r) < 0
    a, ab, b, o = (int(t.subs(x, X)) for t in E_)
    good = {"xor": a + b, "A": a + ab, "B": ab + b}[w]
    bad = {"xor": (a + ab + b, ("Хоёуланд нь явдаг сурагчдыг бас тоолжээ.", "Pupils who go to both were counted too.")), "A": (a, ("Хоёуланд нь явдаг сурагчид $A$ дугуйланд бас явдаг.", "Pupils who go to both go to club $A$ too.")), "B": (b, ("Хоёуланд нь явдаг сурагчид $B$ дугуйланд бас явдаг.", "Pupils who go to both go to club $B$ too."))}[w]
    v = Q(good, T)
    pol = sp.Poly(sum(E_), x)
    p1, p0 = pol.all_coeffs()[1:]
    return P(f"Венн диаграммд ангийн ${T}$ сурагчийг $A$, $B$ дугуйлангаар үзүүлэв. Нэг сурагчийг санамсаргүйгээр дуудав. Тэр {e[0]} байх магадлал хэд вэ?{FR[0]}", f"The Venn diagram shows the ${T}$ pupils of a class in clubs $A$ and $B$. One pupil is called at random. What is the probability that this pupil {e[1]}?{FR[1]}",
             n(v), fs((Q(bad[0], T), "region", bad[1]), (1 - v, "opposite"), (Q(X, T), "halfway", (f"$x = {X}$ нь эцсийн хариу биш. Мужуудын тоог олоорой.", f"$x = {X}$ is not the end. Find the numbers in the regions.")), (Q(o, T), "other", ("Энэ нь аль ч дугуйланд явдаггүй байх магадлал.", "That is the probability of going to neither club."))),
             (f"$x^2 + {p1}x + {p0} = {T}$, $(x - {X})(x + {-min(r)}) = 0$, $x > 0$ тул $x = {X}$. Мужууд: зөвхөн $A$: ${a}$, хоёулаа: ${ab}$, зөвхөн $B$: ${b}$, аль нь ч биш: ${o}$. Магадлал: $\\frac{{{good}}}{{{T}}}$.", f"$x^2 + {p1}x + {p0} = {T}$, $(x - {X})(x + {-min(r)}) = 0$, and $x > 0$, so $x = {X}$. The regions: only $A$: ${a}$, both: ${ab}$, only $B$: ${b}$, neither: ${o}$. The probability is $\\frac{{{good}}}{{{T}}}$."),
             (f"Дөрвөн мужийн нийлбэр ${T}$ байна.", f"The four regions add up to ${T}$."), [f"Eq({X}**2 + {p1}*{X} + {p0}, {T})", eq(f"Rational({good},{T})", v)], fig=venn(c[0], c[1], c[2], c[3]))


@B.kind("explain", 2, [0, 1, 2])
def _(i):
    pre = ("$P(A) > 0$, $P(B) > 0$. ", "$P(A) > 0$ and $P(B) > 0$. ")
    if i == 0:
        return claim(pre, "$P(A) + P(B) > 1$ бол $A$, $B$ хамт болж чадна.", "If $P(A) + P(B) > 1$, then $A$ and $B$ can happen together.", 0,
                     ("Нийцгүй бол $P(A \\cup B) = P(A) + P(B) > 1$ болох байсан. Магадлал $1$-ээс их байж чадахгүй тул $A$, $B$ заавал давхцана.", "If they were mutually exclusive, then $P(A \\cup B) = P(A) + P(B) > 1$. No probability is greater than $1$, so $A$ and $B$ must overlap."),
                     ("Нийцгүй гэж үзээд $P(A \\cup B)$-г бодоод үзээрэй.", "Suppose that they are mutually exclusive and work out $P(A \\cup B)$."),
                     [("Нийцгүй үед нийлбэр $1$-ээс хэтэрч чадах уу?", "Can the sum be greater than $1$ for mutually exclusive events?"), ("Нэг жишээ аваарай: $P(A) = P(B) = 0.7$.", "Take an example: $P(A) = P(B) = 0.7$.")], ["Rational(7,10)+Rational(7,10)-1 > 0"])
    if i == 1:
        return claim(pre, "$P(A \\cup B) = 1$ бол $P(A) + P(B) = 1$.", "If $P(A \\cup B) = 1$, then $P(A) + P(B) = 1$.", 1,
                     ("$P(A) + P(B) = 1 + P(A \\cap B)$. Шоонд «тэгш» ба «сондгой» гэж авбал үнэн. «$5$-аас бага» ба «$2$-оос их» гэж авбал нэгдэл нь бүх үр дүн боловч нийлбэр нь $\\frac{4}{6} + \\frac{4}{6} > 1$.", "$P(A) + P(B) = 1 + P(A \\cap B)$. For a die, “even” and “odd” make it true. For “less than $5$” and “greater than $2$” the union is everything, but the sum is $\\frac{4}{6} + \\frac{4}{6} > 1$."),
                     ("Нийлбэрийн дүрмээс $P(A) + P(B)$-г илэрхийлээрэй.", "Use the addition rule to write $P(A) + P(B)$."),
                     [("$A$, $B$ давхцаж байвал нийлбэр нь $1$-ээс их болно.", "If $A$ and $B$ overlap, the sum is greater than $1$."), ("$B = \\overline{A}$ бол өгүүлбэр үнэн.", "For $B = \\overline{A}$ the sentence is true.")], ["Eq(Rational(1,2)+Rational(1,2), 1)", "Ne(Rational(4,6)+Rational(4,6), 1)"])
    return claim(pre, "$P(A \\cup B) < P(A \\cap B)$.", "$P(A \\cup B) < P(A \\cap B)$.", 2,
                 ("Хоёулаа болсон үр дүн бүр «дор хаяж нэг нь болсон» үр дүнд орно. Иймд $P(A \\cap B) \\le P(A \\cup B)$.", "Every outcome in which both happen is also one in which at least one happens. So $P(A \\cap B) \\le P(A \\cup B)$."),
                 ("$A \\cap B$ муж $A \\cup B$ мужийн дотор байгааг Венн диаграммаас хараарай.", "Look at a Venn diagram: where is $A \\cap B$ and where is $A \\cup B$?"),
                 [("Венн диаграммд огтлолцол нь нэгдлийн дотор байна.", "In a Venn diagram the intersection lies inside the union."), ("Ийм нэг ч жишээ олдохгүй.", "Not a single example of this can be found.")], ["Rational(1,2)+Rational(1,3)-Rational(1,6) > Rational(1,6)"])


@B.kind("reverse", 3, [1, 2, 4])
def _(k):
    p = (-k + sp.sqrt(k * k + 4)) / 2
    assert sp.simplify(p ** 2 + k * p - 1) == 0 and 0 < k * p < 1
    if k == 1:
        ans, w = "\\frac{\\sqrt{5} - 1}{2}", [("\\sqrt{5} - 1", "arith", ("Томьёоны хуваарийг мартжээ. Энэ тоо $1$-ээс их.", "The denominator of the formula was forgotten. This number is greater than $1$.")), ("\\frac{\\sqrt{5} + 1}{2}", "root", ("Энэ тоо $1$-ээс их тул магадлал байж чадахгүй.", "This number is greater than $1$, so it cannot be a probability."))]
    else:
        h, r = k // 2, (k * k + 4) // 4
        ans, w = f"\\sqrt{{{r}}} - {h}", [(f"\\sqrt{{{r}}} + {h}", "root", ("Энэ тоо $1$-ээс их тул магадлал байж чадахгүй.", "This number is greater than $1$, so it cannot be a probability.")), (f"-{h} - \\sqrt{{{r}}}", "root", ("Магадлал сөрөг байж чадахгүй.", "A probability cannot be negative."))]
    kp = "p" if k == 1 else f"{k}p"
    return P(f"$A$, $B$ нийцгүй бөгөөд тэдний нэг нь заавал болно. $P(A) = {kp}$, $P(B) = p^2$. $p$-ийн яг утгыг язгуур ашиглан бичээрэй.", f"$A$ and $B$ are mutually exclusive, and one of them is certain to happen. $P(A) = {kp}$ and $P(B) = p^2$. Write the exact value of $p$ with a root.",
             x_(ans), [*[(x_(t), *r_) for t, *r_ in w], (n(Q(1, k + 1)), "guess", (f"Шалгаарай: $p^2 + {kp}$ нь $1$-тэй тэнцэхгүй байна.", f"Check it: $p^2 + {kp}$ is not equal to $1$."))],
             (f"$p^2 + {kp} = 1$, $p^2 + {kp} - 1 = 0$. $p > 0$ тул $p = {ans}$.", f"$p^2 + {kp} = 1$, so $p^2 + {kp} - 1 = 0$. Since $p > 0$, $p = {ans}$."),
             ("Нийцгүй хоёр үзэгдлийн нэг нь заавал болдог бол магадлалуудын нийлбэр хэд вэ?", "If two events are mutually exclusive and one of them is certain, what do their probabilities add up to?"),
             [f"Eq(expand(((-{k}+sqrt({k * k + 4}))/2)**2 + {k}*(-{k}+sqrt({k * k + 4}))/2), 1)"])


@B.kind("figure", 3, [(2, 4, True, 1), (2, 4, False, 1), (3, 5, True, -1)])
def _(L, r2, closed, s):
    pts = list(product(range(-L, L + 1), repeat=2))
    inA = (lambda p: p[0] ** 2 + p[1] ** 2 <= r2) if closed else (lambda p: p[0] ** 2 + p[1] ** 2 < r2)
    inB = (lambda p: p[1] > s * p[0])
    a, b, c = (sum(map(f, pts)) for f in (inA, inB, lambda p: inA(p) and inB(p)))
    T = len(pts)
    v = share(lambda p: inA(p) or inB(p), pts)
    assert v == Q(a + b - c, T)
    r = math.sqrt(r2)
    ring = [(r * math.cos(2 * math.pi * i / 90), r * math.sin(2 * math.pi * i / 90)) for i in range(91)]
    ln = "y = x" if s == 1 else "y = -x"
    rel = "\\le" if closed else "<"
    return P(f"Зурагт ${T}$ цэг тэмдэглэж, $x^2 + y^2 = {r2}$ тойрог ба ${ln}$ шулууныг зурав. Нэг цэгийг санамсаргүйгээр авав. $A$: цэгийн координат $x^2 + y^2 {rel} {r2}$ нөхцөлийг хангана. $B$: цэг шулууны дээд талд оршино, шулуун дээрх цэг тооцогдохгүй. $P(A \\cup B)$-г олоорой.{FR[0]}",
             f"In the figure ${T}$ points are marked, and the circle $x^2 + y^2 = {r2}$ and the line ${ln}$ are drawn. One of the points is taken at random. $A$: the coordinates of the point satisfy $x^2 + y^2 {rel} {r2}$. $B$: the point is above the line, and points on the line do not count. Find $P(A \\cup B)$.{FR[1]}",
             n(v), fs((Q(a + b, T), "no-overlap"), (Q(c, T), "both", ("Энэ нь $P(A \\cap B)$. Асуултад нэгдэл бий.", "That is $P(A \\cap B)$. The question asks for the union.")), (Q(a + b - 2 * c, T), "exactly-one"), (1 - v, "opposite")),
             (f"$A$: ${a}$ цэг, $B$: ${b}$ цэг, хоёуланд нь орох ${c}$ цэг. $\\frac{{{a} + {b} - {c}}}{{{T}}} = {rat(v)}$.", f"$A$: ${a}$ points, $B$: ${b}$ points, and ${c}$ points belong to both. $\\frac{{{a} + {b} - {c}}}{{{T}}} = {rat(v)}$."),
             ("Тойрог дээрх цэгүүд $A$-д орох эсэхийг тэмдгээс нь хараарай.", "Look at the sign to decide whether the points on the circle belong to $A$."), [eq(f"Rational({a}+{b}-{c},{T})", v)],
             fig=plane(x=(-L - 1, L + 1), y=(-L - 1, L + 1), points=pts, paths=[ring], lines=[(s, 0)]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Магадлал ба дүрсийн хэмжээ", "Probability as a ratio of sizes"),
         ("Цэг хаана ч адил боломжтой бол тоолохын оронд уртыг, өнцгийг, талбайг эсвэл эзэлхүүнийг харьцуулна.", "When a point is equally likely to be anywhere, compare lengths, angles, areas or volumes instead of counting."),
         ("Урт, өнцөг, талбай, эзэлхүүний харьцаагаар магадлал олох.", "Find a probability as a ratio of lengths, angles, areas or volumes."),
         ("Магадлал $= \\frac{\\text{таатай хэсгийн хэмжээ}}{\\text{бүх хэсгийн хэмжээ}}$. Төстэй дүрсийн талбайн харьцаа $r^2$, эзэлхүүний харьцаа $r^3$. Энд $r$ нь уртын харьцаа.", "Probability $= \\frac{\\text{size of the favourable part}}{\\text{size of the whole}}$. For similar figures the ratio of areas is $r^2$ and the ratio of volumes is $r^3$. Here $r$ is the ratio of lengths."))


@C.kind("figure", 1, [0, 1, 2])
def _(i):
    p = sp.pi
    if i == 0:
        pts = {"O": (0, 0), "a": (-3, -3), "b": (3, -3), "c": (3, 3), "e": (-3, 3)}
        fig = geo_fig(pts, [polygon("a", "b", "c", "e"), circle("O", 3, fill=True)])
        T = ("Зурагт квадратад тойрог багтжээ: тойрог дөрвөн талыг нь шүргэнэ. Квадрат дотор", "тойргийн дотор", "In the figure a circle is inscribed in a square: it touches all four sides. A", "inside the square", "inside the circle")
        v, ans, w = p / 4, "\\frac{\\pi}{4}", [("1 - \\frac{\\pi}{4}", "opposite"), ("\\frac{4}{\\pi}", "upside", ("Энэ тоо $1$-ээс их. Багыг ихэд нь хуваана.", "This number is greater than $1$. Divide the smaller area by the larger one.")), ("\\frac{\\pi}{2}", "arith")]
        why = ("Радиусыг $r$ гэвэл квадратын тал $2r$. $\\frac{\\pi r^2}{4r^2} = \\frac{\\pi}{4}$.", "If the radius is $r$, the side of the square is $2r$. $\\frac{\\pi r^2}{4r^2} = \\frac{\\pi}{4}$.")
        near(float(v), lambda x, y: x * x + y * y < 1, x=(-1, 1), y=(-1, 1))
    elif i == 1:
        t = 3 / math.sqrt(2)
        pts = {"O": (0, 0), "a": (-t, -t), "b": (t, -t), "c": (t, t), "e": (-t, t)}
        fig = geo_fig(pts, [circle("O", 3), polygon("a", "b", "c", "e", fill=True)])
        T = ("Зурагт тойрогт квадрат багтжээ: дөрвөн орой нь тойрог дээр оршино. Тойргийн дотор", "квадрат дотор", "In the figure a square is inscribed in a circle: its four vertices are on the circle. A", "inside the circle", "inside the square")
        v, ans, w = 2 / p, "\\frac{2}{\\pi}", [("1 - \\frac{2}{\\pi}", "opposite"), ("\\frac{4}{\\pi}", "side", ("Квадратын тал биш, диагональ нь диаметртэй тэнцүү.", "The diagonal of the square, not its side, is equal to the diameter.")), ("\\frac{1}{\\pi}", "arith")]
        why = ("Радиусыг $r$ гэвэл квадратын диагональ $2r$, талбай $\\frac{(2r)^2}{2} = 2r^2$. $\\frac{2r^2}{\\pi r^2} = \\frac{2}{\\pi}$.", "If the radius is $r$, the diagonal of the square is $2r$ and its area is $\\frac{(2r)^2}{2} = 2r^2$. $\\frac{2r^2}{\\pi r^2} = \\frac{2}{\\pi}$.")
        near(float(v), lambda x, y: abs(x) + abs(y) < 1, lambda x, y: x * x + y * y < 1, (-1, 1), (-1, 1))
    else:
        pts = {"A": (-5, 0), "B": (5, 0), "C": (-1.4, 4.8), "O": (0, 0), "m": (-2.65, 1.95), "k": (1.35, 1.8)}
        assert abs(math.dist(pts["A"], pts["C"]) - 6) < 1e-9 and abs(math.dist(pts["B"], pts["C"]) - 8) < 1e-9
        fig = geo_fig(pts, [circle("O", 5), polygon("A", "B", "C", fill=True), ang("C", "A", "B", right=True), note("m", "6"), note("k", "8")])
        T = ("Зурагт катетууд нь $6$ ба $8$ байх тэгш өнцөгт гурвалжин тойрогт багтжээ. Тойргийн дотор", "гурвалжин дотор", "In the figure a right triangle with legs $6$ and $8$ is inscribed in a circle. A", "inside the circle", "inside the triangle")
        v, ans, w = Q(24, 25) / p, "\\frac{24}{25\\pi}", [("1 - \\frac{24}{25\\pi}", "opposite"), ("\\frac{48}{25\\pi}", "half", ("Гурвалжны талбайн хагасыг мартжээ.", "The half in the area of the triangle was forgotten.")), ("\\frac{6}{25\\pi}", "diameter", ("Диаметрийг радиус гэж авчээ.", "The diameter was taken for the radius."))]
        why = ("Тэгш өнцөг диаметрт тулна: диаметр $\\sqrt{6^2 + 8^2} = 10$, радиус $5$. Гурвалжны талбай $\\frac{6 \\cdot 8}{2} = 24$, дугуйнх $25\\pi$. Магадлал: $\\frac{24}{25\\pi}$.", "A right angle stands on a diameter: the diameter is $\\sqrt{6^2 + 8^2} = 10$ and the radius is $5$. The area of the triangle is $\\frac{6 \\cdot 8}{2} = 24$ and that of the circle is $25\\pi$. The probability is $\\frac{24}{25\\pi}$.")
        near(float(v), lambda x, y: y > 0 and 4.8 * (x + 5) - 3.6 * y > 0 and 4.8 * (5 - x) - 6.4 * y > 0, lambda x, y: x * x + y * y < 25, (-5, 5), (-5, 5))
    return P(f"{T[0]} нэг {PT[0]}. Тэр цэг {T[1]} байх магадлалыг $\\pi$-гээр илэрхийлж бичээрэй.", f"{T[2]} {PT[1]} {T[3]}. Write the probability that it is {T[4]}. Leave $\\pi$ in the answer.",
             x_(ans), [(x_(q[0]), *q[1:]) for q in w], why, ("Хоёр дүрсийн талбайг тойргийн радиусаар илэрхийлээрэй.", "Write both areas with the radius of the circle."),
             ["Eq(pi/(2*2), pi/4)", "Eq(2/pi, (2**2)/(2*pi))", "Eq((6*8/2)/(pi*Rational(10,2)**2), 24/(25*pi))"][i:i + 1], fig=fig)


@C.kind("figure", 2, [(3, 2), (4, 3), (5, 5)])
def _(h, k):
    L, c = 2 * h, h * h - k
    v = 2 * sp.sqrt(k) / L
    ans = f"\\frac{{\\sqrt{{{k}}}}}{{{h}}}"
    assert sp.simplify(v - sp.sqrt(k) / h) == 0
    f = lambda x: x * x - 2 * h * x + c
    m_ = 40000
    assert abs(sum(f(L * (i + .5) / m_) < 0 for i in range(m_)) / m_ - float(v)) < 1e-3
    return P(f"$0$-ээс ${L}$ хүртэлх нэг $x$ тоог санамсаргүйгээр авав. Тоо бүхэл байх албагүй, завсрын аль ч тоо адил боломжтой. Зурагт $y = x^2 - {2 * h}x + {c}$ функцийн графикийг үзүүлэв. $x^2 - {2 * h}x + {c} < 0$ байх магадлалыг язгуур ашиглан яг утгаар нь бичээрэй.",
             f"A number $x$ from $0$ to ${L}$ is taken at random. It need not be a whole number: every number in the interval is equally likely. The figure shows the graph of $y = x^2 - {2 * h}x + {c}$. Write the exact probability that $x^2 - {2 * h}x + {c} < 0$, using a root.",
             x_(ans), [(x_(f"\\frac{{\\sqrt{{{k}}}}}{{{L}}}"), "half", ("Энэ нь тэгш хэмийн тэнхлэгийн нэг талын хэсэг л.", "That is only the part on one side of the axis of symmetry.")), (x_(f"1 - {ans}"), "opposite"), (n(Q(2 * k, L)), "root", ("Квадрат язгуур гаргахаа мартжээ.", "The square root was forgotten.")), (n(Q(k, L)), "root", ("Квадрат язгуур гаргахаа мартжээ.", "The square root was forgotten."))],
             (f"Язгуурууд нь $x = {h} \\pm \\sqrt{{{k}}}$. Тэдний хооронд $y < 0$, энэ завсрын урт $2\\sqrt{{{k}}}$. Магадлал: $\\frac{{2\\sqrt{{{k}}}}}{{{L}}} = {ans}$.", f"The roots are $x = {h} \\pm \\sqrt{{{k}}}$. Between them $y < 0$, and this interval has length $2\\sqrt{{{k}}}$. The probability is $\\frac{{2\\sqrt{{{k}}}}}{{{L}}} = {ans}$."),
             ("Парабол $x$ тэнхлэгээс доош орших завсрын уртыг олоорой.", "Find the length of the interval on which the parabola is below the $x$-axis."), [f"Eq(expand(({h}+sqrt({k}))**2 - {2 * h}*({h}+sqrt({k})) + {c}), 0)", f"Eq(2*sqrt({k})/{L}, sqrt({k})/{h})"],
             fig=plane(x=(0, L), y=(-k - 1, 6), paths=curve(f, (0, L), (-k - 1, 6))))


@C.kind("figure", 2, [("6√3", 6 * math.sqrt(3), 0, 6, "\\frac{\\sqrt{3}}{3}"), ("6", 6, 2 * math.sqrt(3), 6, "\\frac{\\sqrt{3}}{3}"), ("4", 4, 0, 4 * math.sqrt(3), "\\frac{\\sqrt{3}}{3}")])
def _(wl, w, h1, h2, ratio):
    a1, a2 = (math.degrees(math.atan(h / w)) for h in (h1, h2))
    A1, A2 = round(a1), round(a2)
    assert abs(a1 - A1) < 1e-9 and abs(a2 - A2) < 1e-9
    v = Q(A2 - A1, 90)
    E_ = h1 > 0
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, h2), "D": (0, h2), "r": (0, 0)}
    t = math.radians((A1 + A2) / 2)
    pts["X"] = (w * 1.12, w * 1.12 * math.tan(t))
    if E_:
        pts["E"] = (w, h1)
    pts.pop("r")
    objs = [polygon("A", "B", "C", "D"), seg("A", "X", dashed=True, color="accent")]
    off = .09 * max(w, h2)
    pts["w_"] = (w / 2, -off * .75)
    objs.append(note("w_", wl))
    hl = {6: "6", round(4 * math.sqrt(3), 6): "4√3"}[round(h2, 6)]
    if E_:
        pts["e_"] = (w - off * 1.7, h1 * .3)
        pts["h_"] = (-off * .6, h2 / 2)
        objs += [note("e_", "2√3"), note("h_", hl)]
    else:
        pts["h_"] = (-off * (1.2 if len(hl) > 1 else .6), h2 / 2)
        objs.append(note("h_", hl))
    M = (f"$AB = 6$, $AD = 6$, $BE = 2\\sqrt{{3}}$" if E_ else f"$AB = {wl.replace('√3', chr(92) + 'sqrt{3}')}$, $AD = {hl.replace('√3', chr(92) + 'sqrt{3}')}$")
    side = "EC" if E_ else "BC"
    step = (f"$\\frac{{BE}}{{AB}} = \\frac{{2\\sqrt{{3}}}}{{6}} = \\frac{{\\sqrt{{3}}}}{{3}}$ тул $\\angle BAE = 30^\\circ$, харин $\\angle BAC = 45^\\circ$. Таатай өнцөг $45^\\circ - 30^\\circ = 15^\\circ$.",
            f"$\\frac{{BE}}{{AB}} = \\frac{{2\\sqrt{{3}}}}{{6}} = \\frac{{\\sqrt{{3}}}}{{3}}$, so $\\angle BAE = 30^\\circ$, while $\\angle BAC = 45^\\circ$. The favourable angle is $45^\\circ - 30^\\circ = 15^\\circ$.") if E_ else \
           (f"$\\angle BAC$-ийн тангенс нь $BC$ ба $AB$ талын харьцаа тул $\\angle BAC = {A2}^\\circ$.", f"The tangent of $\\angle BAC$ is the ratio of $BC$ to $AB$, so $\\angle BAC = {A2}^\\circ$.")
    return P(f"Зургийн $ABCD$ тэгш өнцөгтөд {M}. $A$ оройгоос тэгш өнцөгтийн дотогш $AX$ цацраг татав. $\\angle BAX$ нь $0^\\circ$-аас $90^\\circ$ хүртэл аль ч хэмжээтэй адил боломжтой байна. Цацраг ${side}$ хэрчмийг огтлох магадлал хэд вэ?{FR[0]}",
             f"In rectangle $ABCD$ in the figure, {M}. A ray $AX$ is drawn from $A$ into the rectangle. The angle $\\angle BAX$ is equally likely to have any size from $0^\\circ$ to $90^\\circ$. What is the probability that the ray crosses segment ${side}$?{FR[1]}",
             n(v), [(x_(ratio), "tangent", ("Энэ нь хоёр уртын харьцаа. Магадлалд өнцгүүдийг харьцуулна.", "That is a ratio of two lengths. For the probability compare angles.")), *fs((v / 2, "half-turn", ("$180^\\circ$-д хуважээ. Цацраг $90^\\circ$-ын дотор л байж болно.", "This divides by $180^\\circ$. The ray can only be within $90^\\circ$.")), (1 - v, "opposite"), (Q(1, 2), "arith"))],
             (step[0] + f" Магадлал: $\\frac{{{A2 - A1}}}{{90}} = {rat(v)}$.", step[1] + f" The probability is $\\frac{{{A2 - A1}}}{{90}} = {rat(v)}$."),
             ("Хэрчмийн үзүүр рүү чиглэсэн цацраг $AB$ талтай ямар өнцөг үүсгэх вэ?", "What angle does a ray make with $AB$ when it goes to an end of the segment?"), [f"Eq(simplify(atan({'6/sqrt(108)' if wl == '6√3' else '1' if E_ else 'sqrt(3)'}) - atan({'sqrt(3)/3' if E_ else '0'})), pi*{A2 - A1}/180)", eq(f"Rational({A2 - A1},90)", v)],
             fig=geo_fig(pts, objs, show=["A", "B", "C", "D", "X"] + (["E"] if E_ else []), height=230 if h2 > w else 190))


@C.kind("figure", 2, [(100, True, False), (80, False, False), (60, True, True)])
def _(a, acute, chord):
    v = Q(360 - a if acute else a, 360)
    cnt = 0
    for i in range(3600):
        t = i / 10 + .05
        same = t < a  # C on the smaller arc AB
        cnt += (not same) if acute else same
    assert abs(cnt / 3600 - float(v)) < .001
    O, r = (0, 0), 3
    q = [(r * math.cos(math.radians(-90 + s * a / 2)), r * math.sin(math.radians(-90 + s * a / 2))) for s in (-1, 1)]
    pts = {"O": O, "A": q[0], "B": q[1]}
    objs = [circle("O", r), seg("A", "B"), seg("O", "A", dashed=True), seg("O", "B", dashed=True)]
    if not chord:
        objs.append(ang("O", "A", "B", f"{a}°"))
    g = ("$AB$ хөвчийн урт тойргийн радиустай тэнцүү", "the chord $AB$ is as long as the radius of the circle") if chord else (f"$\\angle AOB = {a}^\\circ$", f"$\\angle AOB = {a}^\\circ$")
    e = ("хурц", "acute") if acute else ("мохоо", "obtuse")
    pre = ("$AOB$ гурвалжин адил талт тул $\\angle AOB = 60^\\circ$. ", "Triangle $AOB$ is equilateral, so $\\angle AOB = 60^\\circ$. ") if chord else ("", "")
    return P(f"Зурагт $O$ төвтэй тойрог дээр $A$, $B$ цэг өгөгдсөн, {g[0]}. Тойрог дээр $C$ {PT[0]}. $\\angle ACB$ {e[0]} байх магадлал хэд вэ?{FR[0]}",
             f"In the figure $A$ and $B$ are on a circle with centre $O$, and {g[1]}. A {PT[1]} on the circle and called $C$. What is the probability that $\\angle ACB$ is {e[1]}?{FR[1]}",
             n(v), fs((1 - v, "opposite"), (Q(360 - a // 2 if acute else a // 2, 360), "inscribed", ("Нумын оронд түүнд тулсан тойрогт багтсан өнцгийг авчээ.", "The inscribed angle was used instead of the arc.")), (Q(1, 2), "diameter", ("$AB$ диаметр биш тул хоёр нум тэнцүү биш.", "$AB$ is not a diameter, so the two arcs are not equal."))),
             (f"{pre[0]}$C$ их нум дээр байвал $\\angle ACB = {a // 2}^\\circ$, бага нум дээр байвал $\\angle ACB = 180^\\circ - {a // 2}^\\circ = {180 - a // 2}^\\circ$. Таатай нум ${360 - a if acute else a}^\\circ$: ${rat(v)}$.", f"{pre[1]}If $C$ is on the larger arc, $\\angle ACB = {a // 2}^\\circ$; on the smaller arc $\\angle ACB = 180^\\circ - {a // 2}^\\circ = {180 - a // 2}^\\circ$. The favourable arc is ${360 - a if acute else a}^\\circ$: ${rat(v)}$."),
             ("$C$ цэг хоёр нумын аль дээр байхаас өнцөг нь хамаарна.", "The angle depends on which of the two arcs $C$ is on."), [eq(f"Rational({360 - a if acute else a},360)", v)],
             fig=geo_fig(pts, objs, show=["O", "A", "B"], height=190))


@C.kind("figure", 3, [(3, 2, 3), (4, 0, 2), (3, 1, 2)])
def _(H, lo, hi):
    vol = lambda y: Q(H - y, H) ** 3  # the part above height y
    v = vol(lo) - vol(hi)
    N = 6000
    s = [(1 - (i + .5) / N) ** 2 for i in range(N)]
    assert abs(sum(q for i, q in enumerate(s) if lo < H * (i + .5) / N < hi) / sum(s) - float(v)) < 1e-3
    r = 2.6
    cuts = [y for y in (lo, hi) if 0 < y < H]
    more, extra = {}, []
    for y in cuts:
        rr = r * (1 - y / H)
        more[f"c{y}"] = (0, y)
        extra += [arc(f"c{y}", rr, 180, 360, ry=.3 * rr), arc(f"c{y}", rr, 0, 180, ry=.3 * rr, dashed=True)]
    X = r + .9
    for y in [0, *cuts, H]:
        more |= {f"u{y}": (X - .12, y), f"w{y}": (X + .12, y), f"t{y}": (X + .5, y)}
        extra += [seg(f"u{y}", f"w{y}"), note(f"t{y}", y)]
    extra.append(seg("u_", "w_"))
    more |= {"u_": (X, 0), "w_": (X, H)}
    E_ = {(3, 2, 3): ("$2$ м-ээс дээш өндөрт", "higher than $2$ m"), (4, 0, 2): ("$2$ м-ээс доош өндөрт", "lower than $2$ m"), (3, 1, 2): ("$1$ м-ээс $2$ м хүртэлх өндөрт", "at a height between $1$ m and $2$ m")}[(H, lo, hi)]
    a, b = Q(H - lo, H), Q(H - hi, H)
    st = {(3, 2, 3): ("Дээд хэсэг нь бүх конустай төстэй, уртын харьцаа $\\frac{1}{3}$. Эзэлхүүний харьцаа $\\left(\\frac{1}{3}\\right)^3 = \\frac{1}{27}$.", "The top part is a cone similar to the whole one, with ratio of lengths $\\frac{1}{3}$. The ratio of volumes is $\\left(\\frac{1}{3}\\right)^3 = \\frac{1}{27}$."),
          (4, 0, 2): ("Дээд жижиг конусын уртын харьцаа $\\frac{1}{2}$, эзэлхүүний харьцаа $\\left(\\frac{1}{2}\\right)^3 = \\frac{1}{8}$. Доод хэсэг: $1 - \\frac{1}{8} = \\frac{7}{8}$.", "The small cone on top has ratio of lengths $\\frac{1}{2}$ and ratio of volumes $\\left(\\frac{1}{2}\\right)^3 = \\frac{1}{8}$. The lower part is $1 - \\frac{1}{8} = \\frac{7}{8}$."),
          (3, 1, 2): ("$1$ м-ээс дээших конус бүх эзэлхүүний $\\left(\\frac{2}{3}\\right)^3 = \\frac{8}{27}$, $2$ м-ээс дээших нь $\\left(\\frac{1}{3}\\right)^3 = \\frac{1}{27}$. Ялгавар: $\\frac{8}{27} - \\frac{1}{27} = \\frac{7}{27}$.", "The cone above $1$ m is $\\left(\\frac{2}{3}\\right)^3 = \\frac{8}{27}$ of the volume and the one above $2$ m is $\\left(\\frac{1}{3}\\right)^3 = \\frac{1}{27}$. The difference is $\\frac{8}{27} - \\frac{1}{27} = \\frac{7}{27}$.")}[(H, lo, hi)]
    return P(f"Зурагт ${H}$ м өндөр конус хэлбэртэй овоолсон будааг үзүүлэв. Хажуугийн тоо нь метрээр хэмжсэн өндөр. Тэмдэглэсэн нэг үр энэ овоолгын хаана ч адил боломжтой байна. Тэр үр {E_[0]} байх магадлал хэд вэ?{FR[0]}",
             f"The figure shows a cone-shaped pile of grain ${H}$ m high. The numbers beside it are heights in metres. One marked seed is equally likely to be anywhere in the pile. What is the probability that the seed is {E_[1]}?{FR[1]}",
             n(v), fs((Q(hi - lo, H), "linear", ("Өндрийг харьцуулжээ. Конусын доод хэсэг илүү өргөн тул эзэлхүүнийг харьцуулна.", "This compares heights. The cone is wider lower down, so compare volumes.")), (a ** 2 - b ** 2, "squared", ("Уртын харьцааны квадратыг авчээ. Эзэлхүүнд куб хэрэгтэй.", "The ratio of lengths was squared. Volumes need the cube.")), (1 - v, "opposite"), (Q(8, 27) if (lo, hi) == (1, 2) else v / 2, "halfway")),
             st, ("Дээд хэсэгт үүсэх жижиг конус бүх конустай төстэй.", "The small cone at the top is similar to the whole cone."), [eq(f"{S(a)}**3 - {S(b)}**3", v)], fig=cone_fig(r, H, extra=extra, more=more, height=200))


@C.kind("reverse", 3, [(10, Q(1, 2), 0), (9, Q(1, 3), 0), (12, Q(1, 3), 1)])
def _(b, q, trap):
    t = 1 - q if trap else q
    DE = sp.sqrt(t) * b
    assert sp.simplify((DE / b) ** 2 - t) == 0
    c, r = DE.as_coeff_Mul()
    A_, B_, C_ = (2.5, 6), (0, 0), (8, 0)
    s = math.sqrt(float(t))
    at = lambda p: (A_[0] + s * (p[0] - A_[0]), A_[1] + s * (p[1] - A_[1]))
    fig = geo_fig({"A": A_, "B": B_, "C": C_, "D": at(B_), "E": at(C_)}, [polygon("A", "B", "C"), seg("D", "E"), seg("B", "C", str(b))], show="ABCDE", height=180)
    w = ("$DBCE$ трапец", "trapezoid $DBCE$") if trap else ("$ADE$ гурвалжин", "triangle $ADE$")
    l = sp.latex(DE)
    s_ = sp.latex(sp.sqrt(t))
    pre = (f"$ADE$ гурвалжинд тусах магадлал $1 - {rat(q)} = {rat(t)}$. ", f"The probability of triangle $ADE$ is $1 - {rat(q)} = {rat(t)}$. ") if trap else ("", "")
    return P(f"Зурагт $DE \\parallel BC$, $BC = {b}$. $ABC$ гурвалжин дотор нэг {PT[0]}. Цэг {w[0]} дотор байх магадлал ${rat(q)}$. $DE$-ийн уртыг хялбарчилсан язгуураар бичээрэй.", f"In the figure $DE \\parallel BC$ and $BC = {b}$. A {PT[1]} inside triangle $ABC$. The probability that it is inside {w[1]} is ${rat(q)}$. Write the length of $DE$ as a simplified radical.",
             x_(l), [(n(b * t), "length-ratio", ("Талбайн харьцааг уртын харьцаа гэж авчээ. Квадрат язгуур хэрэгтэй.", "The ratio of areas was used as a ratio of lengths. Take the square root.")), *([(x_(sp.latex(sp.sqrt(q) * b)), "part", ("Өгсөн магадлал трапецынх. Гурвалжныхыг эхлээд олно.", "The given probability belongs to the trapezoid. Find the triangle first."))] if trap else []),
                      (x_(f"{b} - {l}"), "rest", ("Энэ нь $BC - DE$.", "That is $BC - DE$.")), (n(b * t * t), "squared", ("Харьцааг квадрат зэрэгт дэвшүүлжээ. Урвуугаар, язгуур авна.", "The ratio was squared. It should be the other way: take the root."))],
             (f"{pre[0]}$ADE$ ба $ABC$ төстэй тул $\\left(\\frac{{DE}}{{{b}}}\\right)^2 = {rat(t)}$. $DE = {b}\\sqrt{{{rat(t)}}} = {l}$.", f"{pre[1]}$ADE$ and $ABC$ are similar, so $\\left(\\frac{{DE}}{{{b}}}\\right)^2 = {rat(t)}$. $DE = {b}\\sqrt{{{rat(t)}}} = {l}$."),
             ("Төстэй гурвалжны талбайн харьцаа уртын харьцаатай ямар холбоотой вэ?", "How is the ratio of the areas of similar triangles related to the ratio of lengths?"), [f"Eq(({l and str(DE)})**2/{b}**2, {S(t)})"], fig=fig)


@C.kind("figure", 3, [((1, 1), (5, 3), "A"), ((0, 1), (4, 3), "A"), ((1, 0), (3, 4), "B")])
def _(p, q, w):
    d2 = lambda x, y, s: (x - s[0]) ** 2 + (y - s[1]) ** 2
    a, b = 2 * (q[0] - p[0]), 2 * (q[1] - p[1])
    c = q[0] ** 2 + q[1] ** 2 - p[0] ** 2 - p[1] ** 2  # ax + by < c is nearer to p
    pol = [tuple(map(Q, map(str, t))) for t in region((0, 6), (0, 6), [(a, b, c)])]
    ar = abs(sum(s[0] * t[1] - t[0] * s[1] for s, t in zip(pol, pol[1:] + pol[:1]))) / 2
    v = ar / 36 if w == "A" else 1 - ar / 36
    near(v, (lambda x, y: d2(x, y, p) < d2(x, y, q)) if w == "A" else (lambda x, y: d2(x, y, p) > d2(x, y, q)), x=(0, 6), y=(0, 6))
    M = (Q(p[0] + q[0], 2), Q(p[1] + q[1], 2))
    s = Q(-a, b)
    k = M[1] - s * M[0]
    sl = -1 / s
    y0 = M[1] - sl * M[0]
    cut = region((0, 6), (0, 6), [(sl, -1, -y0)])
    ab = abs(sum(s_[0] * t[1] - t[0] * s_[1] for s_, t in zip(cut, cut[1:] + cut[:1]))) / 2
    wrong3 = Q(str(round(ab, 4))) / 36
    wrong3 = min(wrong3, 1 - wrong3)
    o = "B" if w == "A" else "A"
    line = f"y = {lin(s, k)}"
    ends = sorted(t for t in pol if t[1] == s * t[0] + k)
    E_ = " ба ".join(f"$({rat(t[0])},\\ {rat(t[1])})$" for t in ends)
    return P(f"Зургийн $6 \\times 6$ хэмжээтэй квадрат дотор нэг {PT[0]}. Тэр цэг ${o}$ цэгээс илүү ${w}$ цэгт ойр байх магадлал хэд вэ?{FR[0]}", f"A {PT[1]} inside the $6 \\times 6$ square in the figure. What is the probability that it is nearer to point ${w}$ than to point ${o}$?{FR[1]}",
             n(v), fs((Q(1, 2), "half", ("$AB$ хэрчмийн дундаж перпендикуляр энэ квадратыг тэнцүү хуваадаггүй.", "The perpendicular bisector of $AB$ does not cut this square into equal parts.")), (1 - v, "opposite"), (wrong3, "not-perpendicular", ("Хилийн шулуун $AB$ хэрчимд перпендикуляр байх ёстой.", "The border line must be perpendicular to $AB$.")), (v / 2, "arith")),
             (f"Хоёр цэгээс тэнцүү зайд орших цэгүүд $AB$-ийн дундаж перпендикуляр дээр байна: ${line}$. Энэ шулуун квадратын хүрээг {E_} цэгт огтолно. ${w}$-д ойр хэсгийн талбай ${rat(v * 36)}$: $\\frac{{{rat(v * 36)}}}{{36}} = {rat(v)}$.",
              f"Points at equal distances from the two points are on the perpendicular bisector of $AB$: ${line}$. It meets the edge of the square at {E_.replace(' ба ', ' and ')}. The part nearer to ${w}$ has area ${rat(v * 36)}$: $\\frac{{{rat(v * 36)}}}{{36}} = {rat(v)}$."),
             ("$A$ ба $B$ цэгээс тэнцүү зайд орших цэгүүд ямар шулуун дээр байх вэ?", "On what line are the points that are equally far from $A$ and $B$?"), [eq(f"({S(v * 36)})/36", v), f"Eq({S(s)}*{S(sl)}, -1)"],
             fig=plane(x=(0, 6), y=(0, 6), points=[(*p, "A"), (*q, "B")]))


@C.kind("reverse", 3, [(6, 3), (9, 6), (10, 8)])
def _(s, x):
    U = 2 * s * s - x * x
    p = Q(x * x, U)
    pts = {}
    for i, (u, w, L) in enumerate(((0, 0, s), (s - x, s - x, s), (s - x, s - x, x))):
        for j, (a, b) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            pts[f"p{i}{j}"] = (u + a * L, w + b * L)
    g = lambda i, **k: polygon(*[f"p{i}{j}" for j in range(4)], **k)
    objs = [g(0), g(1), g(2, fill=True), seg("p00", "p01", str(s)), seg("p13", "p12", str(s))]
    near(p, lambda a, b: a > s - x and b > s - x and a < s and b < s, lambda a, b: (a < s and b < s) or (a > s - x and b > s - x), (0, 2 * s - x), (0, 2 * s - x))
    return P(f"Зурагт ${s}$ см талтай хоёр квадрат давхцаж, будсан жижиг квадрат үүсгэжээ. Хоёр квадратын нийлж бүрхсэн дүрс дотор нэг {PT[0]}. Цэг будсан хэсэгт байх магадлал ${rat(p)}$. Будсан квадратын тал хэдэн см вэ?", f"In the figure two squares with side ${s}$ cm overlap, and the overlap is a small shaded square. A {PT[1]} in the figure that the two squares cover together. The probability that it is in the shaded part is ${rat(p)}$. How many centimetres long is the side of the shaded square?",
             n(x), fs((x * x, "area", ("Энэ нь будсан квадратын талбай. Талыг нь асуусан.", "That is the area of the shaded square. Its side is asked for.")), (U, "union", ("Энэ нь хоёр квадратын нийлж бүрхсэн талбай.", "That is the area the two squares cover together.")), (2 * s - x, "width", ("Энэ нь бүх дүрсийн өргөн.", "That is the width of the whole figure.")), (2 * s * s, "twice", ("Энэ нь хоёр квадратын талбайн нийлбэр.", "That is the sum of the areas of the two squares.")), (s - x, "rest", ("Энэ нь квадратын талын давхцаагүй хэсэг.", "That is the part of a side outside the overlap."))),
             (f"Талыг $x$ гэвэл бүрхсэн талбай $2 \\cdot {s}^2 - x^2 = {2 * s * s} - x^2$. $\\frac{{x^2}}{{{2 * s * s} - x^2}} = {rat(p)}$, ${p.q}x^2 = {par_(p.p, f'{2 * s * s} - x^2')}$, эндээс $x^2 = {x * x}$, $x = {x}$.", f"If the side is $x$, the covered area is $2 \\cdot {s}^2 - x^2 = {2 * s * s} - x^2$. $\\frac{{x^2}}{{{2 * s * s} - x^2}} = {rat(p)}$, ${p.q}x^2 = {par_(p.p, f'{2 * s * s} - x^2')}$, so $x^2 = {x * x}$ and $x = {x}$."),
             ("Нийлж бүрхсэн талбайг олохдоо давхцлыг нэг удаа хасна.", "Take the overlap away once when you find the area covered together."), [eq(f"Rational({x}**2, 2*{s}**2 - {x}**2)", p)], fig=geo_fig(pts, objs, height=190))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хоёр чиглэлт хүснэгт", "Two-way tables"),
         ("Нэг нүдийг гурван өөр тоонд хувааж болно. Асуултад аль бүлгийн дотор гэж байгааг эхлээд олно.", "One cell can be divided by three different totals. First find the group that the question stays inside."),
         ("Хүснэгтээс нөхцөлт магадлалыг уншиж, дутуу тоог тэгшитгэл эсвэл тэнцэтгэл бишээр олох.", "Read conditional probabilities from a table and find missing numbers with an equation or an inequality."),
         ("$P(A \\mid B)$ нь $B$ өгөгдсөн үеийн $A$ үзэгдлийн магадлал: $A$, $B$ хоёуланд нь орсон тоог $B$-ийн нийлбэрт хуваана.", "$P(A \\mid B)$ is the probability of $A$ given $B$: divide the number in both $A$ and $B$ by the total of $B$."))


@D.kind("recall", 1, [((30, 70, 60, 40), 1, 0), ((20, 55, 80, 45), 0, 1), ((35, 60, 65, 40), 1, 0)])
def _(c, i, j):
    g = [[Q(c[0], 100), Q(c[1], 100)], [Q(c[2], 100), Q(c[3], 100)]]
    rows = all(sum(r) == 1 for r in g)
    cols = all(g[0][k] + g[1][k] == 1 for k in (0, 1))
    assert rows != cols and sum(1 for r in g for t in r if t == g[i][j]) == 1
    r, k = "GK"[i], "BW"[j]
    ans, rev = (f"P({k} \\mid {r})", f"P({r} \\mid {k})") if rows else (f"P({r} \\mid {k})", f"P({k} \\mid {r})")
    T = table(["", "$B$", "$W$"], [[f"${'GK'[u]}$", *(d(t) for t in g[u])] for u in (0, 1)])
    why = ("Мөр бүрийн нийлбэр $1$, баганын нийлбэр $1$ биш. Иймд нөхцөл нь мөрийн гарчиг.", "Each row adds up to $1$ and the columns do not. So the condition is the heading of the row.") if rows else ("Багана бүрийн нийлбэр $1$, мөрийн нийлбэр $1$ биш. Иймд нөхцөл нь баганын гарчиг.", "Each column adds up to $1$ and the rows do not. So the condition is the heading of the column.")
    o = "BW"[1 - j]
    return P(f"Нэг сурагчийг санамсаргүйгээр дуудна. $G$: охин, $K$: хөвгүүн, $B$: автобусаар ирдэг, $W$: явган ирдэг. Сурагч бүр энэ хоёр аргын нэгээр ирдэг. Хүснэгтийн дөрвөн тоо бүгд нэг төрлийн нөхцөлт магадлал.{T}${dec(g[i][j])}$ нь ямар магадлал вэ? $P(\\ldots \\mid \\ldots)$ хэлбэрээр бичээрэй.",
             f"One pupil is called at random. $G$: a girl, $K$: a boy, $B$: comes by bus, $W$: walks. Every pupil comes in one of these two ways. The four numbers in the table are conditional probabilities of the same kind.{T}What probability is ${dec(g[i][j])}$? Write it in the form $P(\\ldots \\mid \\ldots)$.",
             x_(ans), [(x_(rev), "reversed"), (x_(f"P({r} \\cap {k})"), "joint", ("Дөрвөн нүдний нийлбэр $1$ биш тул эдгээр нь хамтын магадлал биш.", "The four cells do not add up to $1$, so these are not joint probabilities.")), (x_(f"P({o} \\mid {r})" if rows else f"P({r} \\mid {o})"), "cell", ("Энэ нь зэргэлдээх нүдний магадлал.", "That is the probability in the cell next to it."))],
             (f"{why[0]} ${dec(g[i][j])} = {ans}$.", f"{why[1]} ${dec(g[i][j])} = {ans}$."),
             ("Мөрийн нийлбэр $1$ байна уу, баганынх уу?", "Do the rows add up to $1$, or the columns?"), [eq(f"{S(g[0][0])}+{S(g[0][1] if rows else g[1][0])}", 1), f"Ne({S(g[0][0])}+{S(g[1][0] if rows else g[0][1])}, 1)"])


@D.kind("reverse", 2, [(24, 20, 50, 40), (30, 30, 60, 75), (12, 10, 30, 25)])
def _(c, t, a, b):
    T, A_, B_ = (Q(c * 100, u) for u in (t, a, b))
    assert all(u.q == 1 for u in (T, A_, B_))
    v = T - A_ - B_ + c
    assert v > 0 and c + (A_ - c) + (B_ - c) + v == T
    return P(f"Аравдугаар ангийн сурагчдаас ${c}$ нь хөлбөмбөг ($A$) ба шатрын ($B$) дугуйланд хоёуланд нь явдаг. Энэ ангиас нэг сурагчийг санамсаргүйгээр дуудахад $P(A \\cap B) = {dec(Q(t, 100))}$, $P(B \\mid A) = {dec(Q(a, 100))}$, $P(A \\mid B) = {dec(Q(b, 100))}$. Аль ч дугуйланд явдаггүй хэдэн сурагч байна вэ?",
             f"Among the pupils of the tenth grade, ${c}$ go to both the football club ($A$) and the chess club ($B$). For a pupil of this grade called at random, $P(A \\cap B) = {dec(Q(t, 100))}$, $P(B \\mid A) = {dec(Q(a, 100))}$ and $P(A \\mid B) = {dec(Q(b, 100))}$. How many pupils go to neither club?",
             n(v), fs((T - A_ - B_, "no-overlap", ("Хоёуланд нь явдаг сурагчдыг хоёр удаа хасжээ.", "The pupils who go to both were taken away twice.")), (A_ + B_ - c, "union", ("Энэ нь дор хаяж нэг дугуйланд явдаг сурагчийн тоо.", "That is the number of pupils who go to at least one club.")), (T - c, "both-only", ("Энд нэг л дугуйланд явдаг сурагчид бас орсон байна.", "This also contains the pupils who go to just one club.")), (T, "all", ("Энэ нь бүх сурагчийн тоо.", "That is the number of all the pupils."))),
             (f"Бүх сурагч: $\\frac{{{c}}}{{{dec(Q(t, 100))}}} = {T}$. $A$: $\\frac{{{c}}}{{{dec(Q(a, 100))}}} = {A_}$. $B$: $\\frac{{{c}}}{{{dec(Q(b, 100))}}} = {B_}$. Аль нь ч биш: ${T} - ({A_} + {B_} - {c}) = {v}$.", f"All pupils: $\\frac{{{c}}}{{{dec(Q(t, 100))}}} = {T}$. $A$: $\\frac{{{c}}}{{{dec(Q(a, 100))}}} = {A_}$. $B$: $\\frac{{{c}}}{{{dec(Q(b, 100))}}} = {B_}$. Neither: ${T} - ({A_} + {B_} - {c}) = {v}$."),
             (f"Гурван магадлалын хүртвэрт ижил ${c}$ сурагч, хуваарьт өөр өөр бүлэг байна.", f"The same ${c}$ pupils are on top in all three probabilities; the groups below the line differ."), [eq(f"Rational({c},{T})", Q(t, 100)), eq(f"Rational({c},{A_})", Q(a, 100)), eq(f"Rational({c},{B_})", Q(b, 100)), f"Eq({T}-({A_}+{B_}-{c}), {v})"])


@D.kind("figure", 2, [(40, 30, 60, 70), (30, 60, 20, 40), (50, 20, 30, 50)])
def _(g, a, b, c):
    x, y = Q(g * a, 100), Q(b * c, 100)
    assert x.q == y.q == 1
    v = x / (x + y)
    bar = lambda i, h: [(i - .3, 0), (i - .3, h), (i + .3, h), (i + .3, 0)]
    r = [bar(1, a), bar(2, c)]
    fig = tuple(plane(x=(0, 3), y=(0, 100), regions=r, paths=r, data=True, xStep=1, yStep=10, xLabel=("Бүлэг", "Group")[k], yLabel=("Хувь", "Percent")[k]) for k in (0, 1))
    return P(f"Зурагт хоёр бүлгийн хэдэн хувь нь явган ирдгийг үзүүлэв. $1$-р бүлэг ${g}$ охинтой, $2$-р бүлэг ${b}$ хөвгүүнтэй. Явган ирдэг сурагчдаас нэгийг санамсаргүйгээр дуудав. Тэр охин байх магадлал хэд вэ?{FR[0]}", f"The figure shows what percent of each of two groups walk to school. Group $1$ is ${g}$ girls and group $2$ is ${b}$ boys. One of the pupils who walk is called at random. What is the probability that this pupil is a girl?{FR[1]}",
             n(v), fs((Q(a, a + c), "percents", ("Хувиудыг шууд харьцуулжээ. Бүлгүүдийн хэмжээ өөр.", "The percents were compared directly. The groups have different sizes.")), (1 - v, "opposite"), (x / (g + b), "old-total"), (Q(g, g + b), "condition", ("Энэ нь бүх сурагчдаас дуудахад охин байх магадлал.", "That is the probability of a girl among all the pupils."))),
             (f"Явган ирдэг охин: ${dec(Q(a, 100))} \\cdot {g} = {x}$, хөвгүүн: ${dec(Q(c, 100))} \\cdot {b} = {y}$. $\\frac{{{x}}}{{{x} + {y}}} = {rat(v)}$.", f"Girls who walk: ${dec(Q(a, 100))} \\cdot {g} = {x}$, boys who walk: ${dec(Q(c, 100))} \\cdot {b} = {y}$. $\\frac{{{x}}}{{{x} + {y}}} = {rat(v)}$."),
             ("Хувиудыг эхлээд сурагчийн тоо болгоорой.", "First turn the percents into numbers of pupils."), [eq(f"Rational({g}*{a},100)/(Rational({g}*{a},100)+Rational({b}*{c},100))", v)], fig=fig)


@D.kind("multi-step", 3, [(4, Q(3, 5), 2, 15), (2, Q(4, 5), 4, 10), (6, Q(3, 5), 1, 20)])
def _(a, r, b, c):
    x = sp.symbols("x")
    X = [t for t in sp.solve(x * r.q - r.p * (x + a), x)][0]
    g, h, k = X * X, a * X, b * X
    assert X.q == 1 and Q(g, g + h) == r
    v, T = Q(g, g + k), g + h + k + c
    bx = "x" if b == 1 else f"{b}x"
    H = [table(["", ("Сэлж чадна", "Can swim")[i], ("Чадахгүй", "Cannot")[i]], [[("Охид", "Girls")[i], "$x^2$", f"${a}x$"], [("Хөвгүүд", "Boys")[i], f"${bx}$", f"${c}$"]]) for i in (0, 1)]
    return P(f"Хүснэгтэд сурагчдын тоог өгчээ.{H[0]}Санамсаргүйгээр дуудсан охин сэлж чаддаг байх магадлал ${rat(r)}$. Харин сэлж чаддаг сурагчдаас санамсаргүйгээр дуудсан сурагч охин байх магадлал хэд вэ?{FR[0]}", f"The table gives numbers of pupils.{H[1]}The probability that a girl called at random can swim is ${rat(r)}$. What is the probability that a pupil called at random from those who can swim is a girl?{FR[1]}",
             n(v), fs((r, "reversed"), (1 - v, "opposite"), (Q(g, T), "old-total"), (Q(X, T), "arith")),
             (f"$\\frac{{x^2}}{{x^2 + {a}x}} = \\frac{{x^2}}{{x(x + {a})}} = \\frac{{x}}{{x + {a}}} = {rat(r)}$, эндээс $x = {X}$. Сэлж чаддаг охин ${g}$, хөвгүүн ${k}$: $\\frac{{{g}}}{{{g} + {k}}} = {rat(v)}$.", f"$\\frac{{x^2}}{{x^2 + {a}x}} = \\frac{{x^2}}{{x(x + {a})}} = \\frac{{x}}{{x + {a}}} = {rat(r)}$, so $x = {X}$. ${g}$ girls and ${k}$ boys can swim: $\\frac{{{g}}}{{{g} + {k}}} = {rat(v)}$."),
             ("Охидын мөрийн бутархайн хуваарийг үржигдэхүүнд задлаад хураагаарай.", "Factor the denominator of the fraction for the girls' row and simplify."), [eq(f"Rational({X}**2, {X}**2+{a}*{X})", r), eq(f"Rational({X}**2, {X}**2+{b}*{X})", v)])


@D.kind("reverse", 3, [(12, 10, 15), (10, 9, 15), (14, 20, 10)])
def _(k, p, q):
    r = Q(p, p + q)
    v = next(x for x in range(1, 500) if Q(x, x + k) > r)
    b = r * k / (1 - r)
    assert b.q == 1 and v == b + 1
    H = [table(["", ("Уншсан", "Has read it")[i], ("Уншаагүй", "Has not")[i]], [[("Охид", "Girls")[i], "$x$", f"${k}$"], [("Хөвгүүд", "Boys")[i], f"${p}$", f"${q}$"]]) for i in (0, 1)]
    w3 = math.floor(r * k) + 1
    s = r.q - r.p
    return P(f"Хүснэгтэд номыг уншсан ба уншаагүй сурагчдын тоог өгчээ.{H[0]}Санамсаргүйгээр дуудсан охин номыг уншсан байх магадлал нь санамсаргүйгээр дуудсан хөвгүүнийхээс их. $x$ хамгийн багадаа хэд вэ?", f"The table gives the numbers of pupils who have and have not read a book.{H[1]}A girl called at random is more likely to have read it than a boy called at random. What is the least possible value of $x$?",
             n(v), fs((v - 1, "equal", ("Энэ утгад хоёр магадлал тэнцүү. Охидынх их байх ёстой.", "For this value the two probabilities are equal. The one for the girls must be greater.")), (p + 1, "counts", ("Уншсан сурагчдын тоог жишжээ. Бүлэг бүрийн доторх хувийг жишнэ.", "This compares numbers of pupils. Compare the shares inside each group.")), (w3 if w3 != v else None, "wrong-total", ("$x$-ийг бүх охины тоонд биш, уншаагүй охидын тоонд хуважээ.", "$x$ was divided by the girls who have not read it, not by all the girls.")), (v + 1, "arith")),
             (f"$\\frac{{x}}{{x + {k}}} > \\frac{{{p}}}{{{p + q}}} = {rat(r)}$. $x + {k} > 0$ тул ${r.q}x > {r.p}(x + {k})$, ${s if s > 1 else ''}x > {r.p * k}$, $x > {b}$. Хамгийн бага натурал утга нь ${v}$." if s > 1 else f"$\\frac{{x}}{{x + {k}}} > \\frac{{{p}}}{{{p + q}}} = {rat(r)}$. $x + {k} > 0$ тул ${r.q}x > {r.p}(x + {k})$, $x > {b}$. Хамгийн бага натурал утга нь ${v}$.",
              f"$\\frac{{x}}{{x + {k}}} > \\frac{{{p}}}{{{p + q}}} = {rat(r)}$. Since $x + {k} > 0$, ${r.q}x > {r.p}(x + {k})$, ${s if s > 1 else ''}x > {r.p * k}$, $x > {b}$. The least natural number is ${v}$." if s > 1 else f"$\\frac{{x}}{{x + {k}}} > \\frac{{{p}}}{{{p + q}}} = {rat(r)}$. Since $x + {k} > 0$, ${r.q}x > {r.p}(x + {k})$, $x > {b}$. The least natural number is ${v}$."),
             ("Мөр бүрийн магадлалыг бичээд тэнцэтгэл биш зохиогоорой.", "Write the probability for each row and set up an inequality."), [f"Rational({v},{v}+{k}) > {S(r)}", f"Rational({v}-1,{v}-1+{k}) <= {S(r)}"])


@D.kind("reverse", 3, [((3, 7), (2, 5)), ((2, 3), (4, 9)), ((4, 5), (6, 11))])
def _(s, t):
    c = math.lcm(s[0], t[0])
    K, G = c * s[1] // s[0], c * t[1] // t[0]
    v = K + G - c
    best = min(k + g - b for b in range(1, 60) for k in range(b, 120) for g in range(b, 120) if b * s[1] == k * s[0] and b * t[1] == g * t[0])
    assert best == v
    return P(f"Ангийн бүжгийн дугуйлангийн сурагчдаас нэгийг санамсаргүйгээр дуудахад охин байх магадлал ${F(*s)}$. Ангийн охидоос нэгийг санамсаргүйгээр дуудахад энэ дугуйланд явдаг байх магадлал ${F(*t)}$. Энэ ангид хамгийн цөөндөө хэдэн сурагч байх вэ?", f"If one of the pupils of a class who go to the dance club is called at random, the probability of a girl is ${F(*s)}$. If one of the girls of the class is called at random, the probability that she goes to this club is ${F(*t)}$. What is the least possible number of pupils in the class?",
             n(v), fs((K + G, "no-overlap", ("Дугуйланд явдаг охидыг хоёр удаа тоолжээ.", "The girls in the club were counted twice.")), (math.lcm(s[1], t[1]), "denominators", ("Хоёр бутархай өөр бүлгийнх. Ижил байгаа нь хуваарь биш, хүртвэр дэх охид.", "The two fractions belong to different groups. What they share is the girls on top, not the denominators.")), (G, "girls", ("Энэ нь охидын тоо. Дугуйлангийн хөвгүүдийг нэмэх хэрэгтэй.", "That is the number of girls. The boys in the club must be added.")), (K, "club", ("Энэ нь дугуйлангийн сурагчдын тоо.", "That is the number of pupils in the club."))),
             (f"Дугуйланд явдаг охидын тоо ${s[0]}$-д ч, ${t[0]}$-д ч хуваагдана, хамгийн багадаа ${c}$. Тэгвэл дугуйланд ${K}$ сурагч, ангид ${G}$ охин бий. Бүх сурагч хамгийн цөөндөө ${K} + {G} - {c} = {v}$.", f"The number of girls in the club is divisible by ${s[0]}$ and by ${t[0]}$, so it is at least ${c}$. Then the club has ${K}$ pupils and the class has ${G}$ girls. The class has at least ${K} + {G} - {c} = {v}$ pupils."),
             ("Хоёр бутархайн хүртвэрт нэг л бүлэг хүүхэд байна. Тэр нь хэн бэ?", "The same children are on top in both fractions. Who are they?"), [eq(f"Rational({c},{K})", Q(*s)), eq(f"Rational({c},{G})", Q(*t)), f"Eq({K}+{G}-{c}, {v})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Нөхцөлт магадлал", "Conditional probability"),
         ("Мэдэгдсэн зүйлд тохирохгүй бүхнийг хаяад, үлдсэнээр нь хуваана.", "Throw away everything that does not fit what is known, then divide by what is left."),
         ("Мэдээлэл боломжит үр дүнгийн орныг яаж хумихыг олж, шинэ магадлалыг бодох.", "Find how information cuts down the sample space and work out the new probability."),
         ("$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$. Хэмжээгээр бол $A$, $B$ хоёуланд нь орсон хэсгийг $B$ хэсэгт хуваана.", "$P(A \\mid B) = \\frac{P(A \\cap B)}{P(B)}$. With sizes: divide the part that is in both $A$ and $B$ by the part $B$."))


@E.kind("recall", 1, [((-4, -3, 1, 2, 6), 1, -1), ((-5, -2, -1, 3, 4), -1, 1), ((-6, -3, -1, 2, 5), -1, 1)])
def _(c, sp_, ss):
    al = list(combinations(c, 2))
    B_ = [q for q in al if q[0] * q[1] * sp_ > 0]
    G = [q for q in B_ if (q[0] + q[1]) * ss > 0]
    g0 = [q for q in al if (q[0] + q[1]) * ss > 0]
    assert all(q[0] + q[1] for q in B_)
    v = Q(len(G), len(B_))
    L = "$" + ",\\ ".join(map(str, c)) + "$"
    fmt = lambda q: "$, $".join(f"({a},\\ {b})" for a, b in q)
    a_, b_ = ("эерэг", "positive") if sp_ > 0 else ("сөрөг", "negative"), ("эерэг", "positive") if ss > 0 else ("сөрөг", "negative")
    return P(f"Таван карт дээр {L} гэсэн тоог бичжээ. Хоёр картыг зэрэг санамсаргүйгээр авав. Хоёр тооны үржвэр {a_[0]} гэдэг нь мэдэгдэв. Нийлбэр нь {b_[0]} байх магадлал хэд вэ?{FR[0]}", f"The numbers {L} are written on five cards. Two cards are taken at random at the same time. You learn that the product of the two numbers is {a_[1]}. What is the probability that their sum is {b_[1]}?{FR[1]}",
             n(v), fs((Q(len(G), len(al)), "old-total"), (Q(len(B_), len(al)), "condition-only"), (1 - v, "opposite"), (Q(len(g0), len(al)), "no-condition", ("Энэ нь үржвэрийн тухай юу ч мэдээгүй үеийн магадлал.", "That is the probability when nothing is known about the product."))),
             (f"Үржвэр нь {a_[0]} байх хосууд: ${fmt(B_)}$. Эдгээрээс нийлбэр нь {b_[0]}: ${fmt(G)}$. Магадлал: $\\frac{{{len(G)}}}{{{len(B_)}}}$.", f"The pairs with a {a_[1]} product are ${fmt(B_)}$. Of these the sum is {b_[1]} for ${fmt(G)}$. The probability is $\\frac{{{len(G)}}}{{{len(B_)}}}$."),
             (f"Үржвэр нь {a_[0]} байхын тулд хоёр тооны тэмдэг ямар байх вэ?", f"What must the signs of the two numbers be for a {a_[1]} product?"), [eq(f"Rational({len(G)},{len(al)})/Rational({len(B_)},{len(al)})", v)])


@E.kind("modelling", 2, [(Q(4, 5), 3, 5), (Q(9, 10), 10, 12), (Q(1, 2), 4, 7)])
def _(b, s, t):
    v = b ** (t - s)
    B_ = dec(b)
    assert b ** t / b ** s == v
    return P(f"Нэгэн загвараар чийдэн $t$ жилийн дараа ажиллаж байх магадлал $P = {B_}^t$. Нэг чийдэн ${s}$ жилийн дараа ажиллаж байна. Түүнийг ${t}$ жилийн дараа ч ажиллаж байх магадлалыг аравтын бутархайгаар бичээрэй.", f"In a model, the probability that a lamp still works after $t$ years is $P = {B_}^t$. One lamp still works after ${s}$ years. Write as a decimal the probability that it still works after ${t}$ years.",
             d(v), [(x_(f"{B_}^{{{t}}}"), "no-condition", (f"Энэ нь шинэ чийдэн ${t}$ жил ажиллах магадлал. ${s}$ жил нь аль хэдийн өнгөрсөн.", f"That is the probability that a new lamp works for ${t}$ years. ${s}$ of them have already passed.")), *fs((1 - v, "opposite"), (b, "one-year", (f"Энэ нь дахиад зөвхөн $1$ жил ажиллах магадлал.", f"That is the probability of working just $1$ more year.")), f=d), (x_(f"{B_}^{{{s}}}"), "condition-only")],
             (f"${t}$ жил ажилласан чийдэн ${s}$ жилийн дараа ч ажиллаж байсан. $\\frac{{{B_}^{{{t}}}}}{{{B_}^{{{s}}}}} = {B_}^{{{t - s}}} = {dec(v)}$.", f"A lamp that works after ${t}$ years also worked after ${s}$ years. $\\frac{{{B_}^{{{t}}}}}{{{B_}^{{{s}}}}} = {B_}^{{{t - s}}} = {dec(v)}$."),
             ("Мэдэгдсэн үзэгдлийн магадлал хуваарьт орно.", "The probability of what is known goes into the denominator."), [eq(f"({S(b)})**{t}/({S(b)})**{s}", v)])


@E.kind("figure", 2, [("down", 2, 5), ("find", 3, 7), ("not", 2, 4)])
def _(w, a, b):
    q = Q(1, 2) ** (b - a)
    pts, objs = {}, []
    sq = [(-4, -4), (4, -4), (4, 4), (-4, 4)]
    ar = []
    for i in range(6):
        for j, p in enumerate(sq):
            pts[f"s{i}{j}"] = p
        ar.append(abs(sum(u[0] * z[1] - z[0] * u[1] for u, z in zip(sq, sq[1:] + sq[:1]))) / 2)
        objs.append(polygon(*[f"s{i}{j}" for j in range(4)]))
        sq = [((u[0] + z[0]) / 2, (u[1] + z[1]) / 2) for u, z in zip(sq, sq[1:] + sq[:1])]
    assert all(z / u == .5 for u, z in zip(ar, ar[1:]))
    base = ("Зурагт хамгийн гадна талынх нь $1$ дугаартай квадрат. Дараагийн квадрат бүрийн орой нь өмнөх квадратын талуудын дундаж цэг, дугаар нь дотогшоо нэгээр өснө, ингээд цааш үргэлжилнэ. $1$ дугаартай квадрат дотор нэг " + PT[0] + ".", "In the figure the outermost square is number $1$. The vertices of every next square are the midpoints of the sides of the one before it, its number is one greater, and so on without end. A " + PT[1] + " inside square $1$.")
    known = (f" Цэг ${a}$ дугаартай квадрат дотор туссан нь мэдэгдэв.", f" You learn that it falls inside square number ${a}$.")
    st = f"\\left(\\frac{{1}}{{2}}\\right)^{{{b - a}}} = {rat(q)}"
    why = ("Дараагийн квадратын талбай өмнөхийнхөө хагас.", "Every square has half the area of the one before it.")
    if w == "find":
        return P(f"{base[0]}{known[0]} Тэр цэг $n$ дугаартай квадрат дотор бас байх магадлал ${rat(q)}$. $n$-ийг олоорой.", f"{base[1]}{known[1]} The probability that it is also inside square number $n$ is ${rat(q)}$. Find $n$.",
                 n(b), fs((b - a, "steps", (f"Энэ нь ${a}$ дугаартай квадратаас хэдэн алхам дотогш орохыг заана.", f"That is how many steps further in from square number ${a}$ it lies.")), (b - a + 1, "from-one", (f"$1$ дугаартай квадратаас тоолжээ. Цэг ${a}$ дугаартай квадрат дотор байгаа нь мэдэгдсэн.", f"This counts from square number $1$. It is known that the point is inside square number ${a}$.")), (b - 1, "arith")),
                 (f"{why[0]} ${st}$, иймд ${b - a}$ алхам дотогш: $n = {a} + {b - a} = {b}$.", f"{why[1]} ${st}$, so it is ${b - a}$ steps further in: $n = {a} + {b - a} = {b}$."),
                 ("Зэргэлдээ хоёр квадратын талбайн харьцаа хэд вэ?", "What is the ratio of the areas of two neighbouring squares?"), [eq(f"Rational(1,2)**({b}-{a})", q)], fig=geo_fig(pts, objs, height=190))
    v = 1 - q if w == "not" else q
    ask = (f"Тэр цэг ${b}$ дугаартай квадратын гадна байх", f"it is outside square number ${b}$") if w == "not" else (f"Тэр цэг ${b}$ дугаартай квадрат дотор бас байх", f"it is also inside square number ${b}$")
    end = f" $1 - {rat(q)} = {rat(v)}$." if w == "not" else ""
    return P(f"{base[0]}{known[0]} {ask[0]} магадлал хэд вэ?{FR[0]}", f"{base[1]}{known[1]} What is the probability that {ask[1]}?{FR[1]}",
             n(v), fs((1 - Q(1, 2) ** (b - 1) if w == "not" else Q(1, 2) ** (b - 1), "old-total", (f"$1$ дугаартай квадраттай харьцуулжээ. Цэг ${a}$ дугаартай квадрат дотор байгаа нь мэдэгдсэн.", f"This compares with square number $1$. It is known that the point is inside square number ${a}$.")), (1 - v, "opposite"), (Q(1, 4) ** (b - a), "squared", ("Зэргэлдээ квадратуудын талбайн харьцаа $\\frac{1}{4}$ биш.", "The ratio of the areas of neighbouring squares is not $\\frac{1}{4}$.")), (Q(1, 2), "arith")),
             (f"{why[0]} ${a}$ дугаараас ${b}$ хүртэл ${b - a}$ алхам: ${st}$.{end}", f"{why[1]} From number ${a}$ to number ${b}$ there are ${b - a}$ steps: ${st}$.{end}"),
             ("Зэргэлдээ хоёр квадратын талбайн харьцаа хэд вэ?", "What is the ratio of the areas of two neighbouring squares?"), [eq(f"{'1-' if w == 'not' else ''}Rational(1,2)**({b}-{a})", v)], fig=geo_fig(pts, objs, height=190))


@E.kind("figure", 3, [(1, 1), (2, 1), (3, 2)])
def _(p, q):
    k = Q(p, p + q)
    v = k / (k + 1)
    A_, B_, C_ = (3, 6), (0, 0), (8, 0)
    kk = float(k)
    at = lambda z: (A_[0] + kk * (z[0] - A_[0]), A_[1] + kk * (z[1] - A_[1]))
    D_, E_ = at(B_), at(C_)
    tri = lambda *t: abs((t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) - (t[2][0] - t[0][0]) * (t[1][1] - t[0][1])) / 2
    x1, x2 = tri(D_, B_, E_), tri(B_, C_, E_)
    assert abs(x1 / (x1 + x2) - float(v)) < 1e-9
    fig = geo_fig({"A": A_, "B": B_, "C": C_, "D": D_, "E": E_}, [polygon("D", "B", "E", fill=True), polygon("A", "B", "C"), seg("D", "E"), seg("B", "E")], show="ABCDE", height=190)
    r = f"{p} : {q}"
    return P(f"Зурагт $DE \\parallel BC$, $AD : DB = {r}$. $ABC$ гурвалжин дотор нэг {PT[0]}. Тэр цэг $DBCE$ трапец дотор туссан нь мэдэгдэв. Цэг будсан $DBE$ гурвалжин дотор байх магадлал хэд вэ?{FR[0]}", f"In the figure $DE \\parallel BC$ and $AD : DB = {r}$. A {PT[1]} inside triangle $ABC$. You learn that it falls inside trapezoid $DBCE$. What is the probability that it is inside the shaded triangle $DBE$?{FR[1]}",
             n(v), fs((Q(1, 2), "diagonal", ("Трапецын диагональ түүнийг тэнцүү хоёр хэсэгт хуваадаггүй: суурь нь тэнцүү биш.", "A diagonal does not cut a trapezoid into equal parts: the bases are not equal.")), (k * (1 - k), "old-total", ("$ABC$ гурвалжны талбайд хуважээ. Цэг трапец дотор байгаа нь мэдэгдсэн.", "This divides by the area of triangle $ABC$. It is known that the point is in the trapezoid.")), (1 - v, "opposite"), (k, "ratio", ("Энэ нь хоёр суурийн харьцаа. Трапецын бүх талбайд хуваана.", "That is the ratio of the bases. Divide by the area of the whole trapezoid."))),
             (f"$ADE \\sim ABC$ тул $DE : BC = {p} : {p + q}$. $DBE$ ба $BCE$ гурвалжны өндөр тэнцүү тул талбайн харьцаа нь суурийн харьцаа ${p} : {p + q}$. $\\frac{{{p}}}{{{p} + {p + q}}} = {rat(v)}$.", f"$ADE \\sim ABC$, so $DE : BC = {p} : {p + q}$. Triangles $DBE$ and $BCE$ have equal heights, so their areas are in the ratio of the bases, ${p} : {p + q}$. $\\frac{{{p}}}{{{p} + {p + q}}} = {rat(v)}$."),
             ("Трапецын хоёр суурийн харьцааг төстэй гурвалжнаас олоорой.", "Find the ratio of the two bases of the trapezoid from similar triangles."), [eq(f"Rational({p},{p + q})/(Rational({p},{p + q})+1)", v)], fig=fig)


@E.kind("explain", 3, [0, 1, 2])
def _(i):
    pre = ("$A$, $B$ үзэгдлийн магадлал $0$-ээс их, $1$-ээс бага. ", "The probabilities of $A$ and $B$ are greater than $0$ and less than $1$. ")
    if i == 0:
        return claim(pre, "$P(A \\mid B) > P(A)$ бол $P(B \\mid A) > P(B)$.", "If $P(A \\mid B) > P(A)$, then $P(B \\mid A) > P(B)$.", 0,
                     ("$P(A \\mid B) > P(A)$ гэдэг нь $P(A \\cap B) > P(A) \\cdot P(B)$ гэсэнтэй адил. Үүнийг $P(A)$-д хуваавал $P(B \\mid A) > P(B)$.", "$P(A \\mid B) > P(A)$ means the same as $P(A \\cap B) > P(A) \\cdot P(B)$. Dividing this by $P(A)$ gives $P(B \\mid A) > P(B)$."),
                     ("Хоёр нөхцөлийг $P(A \\cap B)$ ашиглан бичээрэй.", "Write both conditions with $P(A \\cap B)$."),
                     [("Нэг жишээнд биш, $P(A \\cap B)$ ашиглан ерөнхийд нь шалгаарай.", "Do not stop at one example: check it in general with $P(A \\cap B)$."), ("Нэг жишээ: $P(A) = P(B) = 0.5$, $P(A \\cap B) = 0.4$.", "An example: $P(A) = P(B) = 0.5$, $P(A \\cap B) = 0.4$.")], ["Rational(4,10)/Rational(5,10) > Rational(5,10)"])
    if i == 1:
        pre = (pre[0] + "$\\overline{B}$ нь $B$ болохгүй гэсэн үзэгдэл. ", pre[1] + "$\\overline{B}$ is the event that $B$ does not happen. ")
        return claim(pre, "$P(A \\mid B) + P(A \\mid \\overline{B}) = 1$.", "$P(A \\mid B) + P(A \\mid \\overline{B}) = 1$.", 1,
                     ("Хоёр магадлал хоёр өөр бүлэгт хамаарна. Нэг шоонд $A$ «тэгш», $B$ «$4$-өөс бага» бол $\\frac{1}{3} + \\frac{2}{3} = 1$. Харин $A$ «$6$», $B$ «тэгш» бол $\\frac{1}{3} + 0 \\ne 1$.", "The two probabilities belong to two different groups. For one die with $A$ “even” and $B$ “less than $4$”, $\\frac{1}{3} + \\frac{2}{3} = 1$. But with $A$ “a $6$” and $B$ “even” it is $\\frac{1}{3} + 0 \\ne 1$."),
                     ("Нэг шоогоор хоёр өөр жишээ зохиогоорой.", "Make up two different examples with one die."),
                     [("Үргэлж $1$ болох нь $P(A \\mid B) + P(\\overline{A} \\mid B)$.", "What always gives $1$ is $P(A \\mid B) + P(\\overline{A} \\mid B)$."), ("Хараат бус бөгөөд $P(A) = 0.5$ үед үнэн.", "It is true when the events are independent and $P(A) = 0.5$.")], ["Eq(Rational(1,3)+Rational(2,3), 1)", "Ne(Rational(1,3)+0, 1)"])
    return claim(pre, "$P(A \\mid B) = 1$ бөгөөд $P(A) < P(B)$.", "$P(A \\mid B) = 1$ and $P(A) < P(B)$.", 2,
                 ("$P(A \\mid B) = 1$ бол $P(A \\cap B) = P(B)$. $A \\cap B$ нь $A$ дотор оршдог тул $P(A) \\ge P(A \\cap B) = P(B)$.", "If $P(A \\mid B) = 1$, then $P(A \\cap B) = P(B)$. Since $A \\cap B$ lies inside $A$, $P(A) \\ge P(A \\cap B) = P(B)$."),
                 ("$P(A \\mid B) = 1$ бол $P(A \\cap B)$ юутай тэнцүү вэ?", "If $P(A \\mid B) = 1$, what is $P(A \\cap B)$ equal to?"),
                 [("Нэг шоонд $A$ «тэгш», $B$ «$6$» гэж аваарай: $P(A \\mid B) = 1$ боловч $P(A) > P(B)$.", "For one die take $A$ “even” and $B$ “a $6$”: $P(A \\mid B) = 1$, but $P(A) > P(B)$."), ("$P(A \\mid B) = 1$ бол $B$ үзэгдлийн үр дүн бүр $A$-д орно. Тэгвэл $A$ нь $B$-ээс бага магадлалтай байж чадах уу?", "If $P(A \\mid B) = 1$, every outcome of $B$ belongs to $A$. Can $A$ then be less likely than $B$?")], ["Eq(Rational(1,6)/Rational(1,6), 1)", "Rational(3,6) > Rational(1,6)"])


@E.kind("multi-step", 3, [4, 3, 2])
def _(c):
    D2 = list(product(range(1, 7), repeat=2))
    tri = [(a, b) for a, b in D2 if a + b > c and a + c > b and b + c > a]
    iso = [q for q in tri if len({*q, c}) < 3]
    T, k = len(tri), len(iso)
    v = Q(k, T)
    ab, ac = sum(a == b for a, b in tri), sum(c in (a, b) for a, b in tri)
    assert k == ab + ac - 1
    return P(f"Шоог хоёр удаа шидэж, гарсан $a$, $b$ тоог гурвалжны хоёр талын урт гэж авна. Гурав дахь тал нь ${c}$. Ийм гурвалжин байгуулж болох нь мэдэгдэв. Гурвалжин адил хажуут байх магадлал хэд вэ? Адил талт гурвалжин ч адил хажуут гэж тооцогдоно.{FR[0]}", f"A die is rolled twice, and the numbers $a$ and $b$ are taken as the lengths of two sides of a triangle. The third side is ${c}$. You learn that such a triangle exists. What is the probability that it is isosceles? An equilateral triangle counts as isosceles.{FR[1]}",
             n(v), fs((Q(k, 36), "old-total"), (Q(T, 36), "condition-only"), (Q(k + 1, T), "no-overlap", ("Адил талт гурвалжныг хоёр удаа тоолжээ.", "The equilateral triangle was counted twice.")), (Q(ab, T), "part", (f"Зөвхөн $a = b$ тохиолдлыг тоолжээ. $a = {c}$ эсвэл $b = {c}$ байж бас болно.", f"Only $a = b$ was counted. It is also possible that $a = {c}$ or $b = {c}$."))),
             (f"$a + b > {c}$, $|a - b| < {c}$ нөхцөлийг ${T}$ хос хангана. Үүнээс $a = b$ нь ${ab}$, $a = {c}$ эсвэл $b = {c}$ нь ${ac}$, хоёуланд нь орох нь $1$. ${ab} + {ac} - 1 = {k}$, магадлал: $\\frac{{{k}}}{{{T}}}" + ("" if math.gcd(k, T) == 1 else f" = {rat(v)}") + "$.", f"The conditions $a + b > {c}$ and $|a - b| < {c}$ hold for ${T}$ pairs. Of these ${ab}$ have $a = b$, ${ac}$ have $a = {c}$ or $b = {c}$, and $1$ is in both groups. ${ab} + {ac} - 1 = {k}$, and the probability is $\\frac{{{k}}}{{{T}}}" + ("" if math.gcd(k, T) == 1 else f" = {rat(v)}") + "$."),
             ("Гурвалжны хоёр талын нийлбэр гурав дахиас их байх ёстой. Тохирох хосуудыг $6 \\times 6$ хүснэгтэд тэмдэглээрэй.", "Two sides of a triangle add up to more than the third. Mark the pairs that fit in a $6 \\times 6$ table."), [eq(f"Rational({ab}+{ac}-1,36)/Rational({T},36)", v)])


# ---------------------------------------------------------------- F
I = Part("F", 2, ("Хараат бус үзэгдэл", "Independent events"),
         ("Хараат бус эсэхийг таамаглахгүй, үржвэрээр шалгана.", "Independence is not assumed: it is tested with a product."),
         ("Хараат бус байдлыг шалгаж, түүнийг зэрэг, язгуур, квадрат функц, талбайн загвартай хослуулах.", "Test independence and join it with powers, roots, quadratic functions and area models."),
         ("$P(A \\cap B) = P(A) \\cdot P(B)$ бол $A$, $B$ хараат бус. Энэ үед $P(A \\mid B) = P(A)$.", "$A$ and $B$ are independent when $P(A \\cap B) = P(A) \\cdot P(B)$. Then $P(A \\mid B) = P(A)$."))


@I.kind("figure", 1, [(6, 2, 90), (6, 3, 80), (10, 4, 120)])
def _(R_, r, t):
    a, b = Q(t, 360), 1 - Q(r, R_) ** 2
    v = a * b
    near(v, lambda x, y: x * x + y * y > r * r and 0 < math.degrees(math.atan2(y, x)) < t, lambda x, y: x * x + y * y < R_ * R_, (-R_, R_), (-R_, R_))
    p = {"O": (0, 0)}
    K = 3 / R_
    ids = []
    for i in range(41):
        for q, rr in (("o", R_), ("i", r)):
            u = math.radians(t * i / 40)
            p[f"{q}{i}"] = (rr * K * math.cos(u), rr * K * math.sin(u))
    ids = [f"o{i}" for i in range(41)] + [f"i{i}" for i in range(40, -1, -1)]
    objs = [polygon(*ids, fill=True), circle("O", 3), circle("O", r * K), seg("O", "o0"), seg("O", "o40")]
    return P(f"Зурагт нэг төвтэй хоёр тойрог бий, радиусууд нь ${r}$ см ба ${R_}$ см. Том тойргийн дотор нэг {PT[0]}. $A$: цэг ${t}^\\circ$ өнцөгтэй сектор дотор байна. $B$: цэг бага тойргийн гадна байна. $A$, $B$ хараат бус. Цэг будсан хэсэгт байх магадлал хэд вэ?{FR[0]}", f"The figure shows two circles with the same centre and radii ${r}$ cm and ${R_}$ cm. A {PT[1]} inside the large circle. $A$: the point is in the sector with angle ${t}^\\circ$. $B$: the point is outside the small circle. $A$ and $B$ are independent. What is the probability that the point is in the shaded part?{FR[1]}",
             n(v), fs((a, "sector", ("Энэ нь зөвхөн $P(A)$.", "That is $P(A)$ alone.")), (b, "ring", ("Энэ нь зөвхөн $P(B)$.", "That is $P(B)$ alone.")), (a * (1 - Q(r, R_)), "length-ratio"), (a * (1 - b), "opposite", ("Энэ нь секторын бага тойргийн доторх хэсэг.", "That is the part of the sector inside the small circle."))),
             (f"$P(A) = \\frac{{{t}}}{{360}} = {rat(a)}$, $P(B) = 1 - \\left(\\frac{{{r}}}{{{R_}}}\\right)^2 = {rat(b)}$. $P(A \\cap B) = {rat(a)} \\cdot {rat(b)} = {rat(v)}$.", f"$P(A) = \\frac{{{t}}}{{360}} = {rat(a)}$, $P(B) = 1 - \\left(\\frac{{{r}}}{{{R_}}}\\right)^2 = {rat(b)}$. $P(A \\cap B) = {rat(a)} \\cdot {rat(b)} = {rat(v)}$."),
             ("Секторын хувь, цагирагийн хувийг тус тусад нь олоорой.", "Find the share of the sector and the share of the ring separately."), [eq(f"Rational({t},360)*(1-Rational({r},{R_})**2)", v)], fig=geo_fig(p, objs, height=190))


@I.kind("figure", 2, [("0.8", 16, 3), ("0.6", 12, 3), ("0.9", 9, 3)])
def _(b, st, k):
    p = Q(b)
    q = p ** 2
    assert (q / Q(st, 100)).q == 1
    v = 1 - p ** k
    pts = [(i, float(p ** i)) for i in range(2, 7)]
    fig = tuple(plane(x=(0, 7), y=(0, round(st / 100 * math.floor(1 / (st / 100)), 4)), points=pts, data=True, xStep=1, yStep=st / 100, xLabel="n", yLabel="P") for _i in (0, 1))
    return P(f"Багаж $n$ ижил эд ангитай. Эд анги бүр $p$ магадлалтай, бусдаасаа хараат бус ажиллана. Бүх $n$ эд анги ажиллах магадлал $P$-г зурагт $n$-ийн $2$-оос $6$ хүртэлх утгуудад үзүүлэв. $n = 2$ үеийн цэг торын шугам дээр оршино. Багаж ${k}$ эд ангитай бол дор хаяж нэг нь ажиллахгүй байх магадлалыг аравтын бутархайгаар бичээрэй.", f"A device has $n$ identical parts. Each part works with probability $p$, independently of the others. The figure shows the probability $P$ that all $n$ parts work, for $n$ from $2$ to $6$. The point for $n = 2$ lies on a grid line. For a device with ${k}$ parts, write as a decimal the probability that at least one part does not work.",
             d(v), fs((1 - v, "opposite", ("Энэ нь бүх эд анги ажиллах магадлал.", "That is the probability that all the parts work.")), (1 - p, "one-part", ("Энэ нь нэг эд анги ажиллахгүй байх магадлал.", "That is the probability that one part does not work.")), (1 - q, "two-parts", ("Энэ нь хоёр эд ангитай багажийнх.", "That belongs to a device with two parts.")), f=d),
             (f"Графикаас $n = 2$ үед $p^2 = {dec(q)}$, $p > 0$ тул $p = {b}$. $1 - {b}^{k} = 1 - {dec(p ** k)} = {dec(v)}$.", f"From the graph, $p^2 = {dec(q)}$ for $n = 2$, and $p > 0$, so $p = {b}$. $1 - {b}^{k} = 1 - {dec(p ** k)} = {dec(v)}$."),
             ("$n = 2$ үеийн утга $p$-ийн ямар зэрэгтэй тэнцүү вэ?", "Which power of $p$ is the value for $n = 2$?"), [eq(f"{S(p)}**2", q), eq(f"1-{S(p)}**{k}", v)], fig=fig)


@I.kind("multi-step", 2, [("1of2", 2), ("1of3", 3), ("any3", 3)])
def _(w, N):
    p = sp.symbols("p")
    e = {"1of2": 2 * p * (1 - p), "1of3": 3 * p * (1 - p) ** 2, "any3": 1 - (1 - p) ** 3}[w]
    chk = sum(sp.prod([p if s else 1 - p for s in o]) for o in product((0, 1), repeat=N) if (sum(o) == 1 if w != "any3" else any(o)))
    assert sp.expand(chk - e) == 0
    A_ = {"1of2": "2p - 2p^2", "1of3": "3p - 6p^2 + 3p^3", "any3": "3p - 3p^2 + p^3"}[w]
    W_ = {"1of2": [("p - p^2", "one-path"), ("2p", "sum", ("Нөгөө шидэлт алдах магадлалыг үржүүлээгүй.", "The probability of missing the other throw was not used.")), ("p^2", "both", ("Энэ нь хоёр шидэлт хоёулаа орох магадлал.", "That is the probability that both throws go in."))],
          "1of3": [("p - 2p^2 + p^3", "one-path"), ("3p - 3p^2", "one-miss", ("Нэг алдалтыг л үржүүлжээ. Хоёр шидэлт алдах ёстой.", "Only one miss was multiplied in. Two throws must miss.")), ("3p", "sum", ("Бусад шидэлт алдах магадлалыг үржүүлээгүй.", "The probability of missing the other throws was not used.")), ("p^3", "both", ("Энэ нь бүгд орох магадлал.", "That is the probability that all go in."))],
          "any3": [("3p", "sum", ("Магадлалуудыг нэмжээ. $p = 0.5$ үед энэ нь $1$-ээс их.", "The probabilities were added. For $p = 0.5$ this is greater than $1$.")), ("1 - p^3", "all", ("Энэ нь дор хаяж нэг шидэлт алдах магадлал.", "That is the probability that at least one throw misses.")), ("1 - 3p + 3p^2 - p^3", "opposite", ("Энэ нь нэг ч шидэлт орохгүй байх магадлал.", "That is the probability that no throw goes in."))]}[w]
    Y = {"1of2": ("Орох ба алдах, эсвэл алдах ба орох: $2p(1 - p) = 2p - 2p^2$.", "In then miss, or miss then in: $2p(1 - p) = 2p - 2p^2$."),
         "1of3": ("Орох шидэлт гурван байрны аль нэгэнд байна: $3p(1 - p)^2 = 3p(1 - 2p + p^2) = 3p - 6p^2 + 3p^3$.", "The throw that goes in has three possible places: $3p(1 - p)^2 = 3p(1 - 2p + p^2) = 3p - 6p^2 + 3p^3$."),
         "any3": ("Гүйцээлт нь нэг ч орохгүй: $1 - (1 - p)^3 = 1 - (1 - 3p + 3p^2 - p^3) = 3p - 3p^2 + p^3$.", "The complement is that none goes in: $1 - (1 - p)^3 = 1 - (1 - 3p + 3p^2 - p^3) = 3p - 3p^2 + p^3$.")}[w]
    ev = ("дор хаяж нэг нь", "at least one") if w == "any3" else ("яг нэг нь", "exactly one")
    num = {2: ("хоёр", "two"), 3: ("гурван", "three")}[N]
    return P(f"Сагсан бөмбөгчин шидэлт бүрээ $p$ магадлалтай оруулна, шидэлтүүд хараат бус. {num[0].capitalize()} шидэлтийн {ev[0]} орох магадлалыг $p$-ийн олон гишүүнт болгон, хаалт нээж бичээрэй.", f"A basketball player scores on each throw with probability $p$, and the throws are independent. Write the probability that {ev[1]} of {num[1]} throws goes in as a polynomial in $p$, with the brackets opened.",
             x_(A_), [(x_(t[0]), *t[1:]) for t in W_], Y, ("Нэг шидэлт алдах магадлал $1 - p$.", "The probability of missing one throw is $1 - p$."), [f"Eq(expand({sp.sstr(e)} - ({A_.replace('^', '**').replace('2p', '2*p').replace('3p', '3*p').replace('6p', '6*p')})), 0)"])


@I.kind("reverse", 2, [(6, 8, 2), (4, 9, 3), (4, 25, 5)])
def _(N, k, r):
    v = sp.sqrt(r) / r
    assert sp.simplify(v ** N - Q(1, k)) == 0
    A_ = f"\\frac{{\\sqrt{{{r}}}}}{{{r}}}"
    half = N // 2
    return P(f"Мэдээ ${N}$ ижил дамжуулагчаар дараалан дамжина. Дамжуулагч бүр $p$ магадлалтай, бусдаасаа хараат бус зөв дамжуулна. Бүгд зөв дамжуулах магадлал ${rat(Q(1, k))}$. $p$-ийн яг утгыг бичээрэй. Хуваарьт язгуур бүү үлдээгээрэй.", f"A message passes through ${N}$ identical relays one after another. Each relay passes it on correctly with probability $p$, independently of the others. The probability that all of them do so is ${rat(Q(1, k))}$. Write the exact value of $p$ with no root in the denominator.",
             x_(A_), [(n(Q(1, r)), "wrong-root", (f"Энэ утгын ${N}$ зэрэг нь ${rat(Q(1, r ** N))}$.", f"This number to the power ${N}$ is ${rat(Q(1, r ** N))}$.")), (n(Q(1, k * N)), "divided", (f"${N}$-д хуважээ. Ижил тоог ${N}$ удаа үржүүлсэн тул ${N}$ зэргийн язгуур авна.", f"This divides by ${N}$. The same number was multiplied ${N}$ times, so take the root of order ${N}$.")), (x_(f"\\sqrt{{{r}}}"), "upside", ("Энэ тоо $1$-ээс их тул магадлал байж чадахгүй.", "This number is greater than $1$, so it cannot be a probability."))],
             (f"$p^{N} = {rat(Q(1, k))}$, $p = \\left(\\frac{{1}}{{{k}}}\\right)^{{\\frac{{1}}{{{N}}}}}$. ${k} = {r}^{half}$ тул $p = \\left(\\frac{{1}}{{{r}}}\\right)^{{\\frac{{1}}{{2}}}} = {A_}$.", f"$p^{N} = {rat(Q(1, k))}$, $p = \\left(\\frac{{1}}{{{k}}}\\right)^{{\\frac{{1}}{{{N}}}}}$. Since ${k} = {r}^{half}$, $p = \\left(\\frac{{1}}{{{r}}}\\right)^{{\\frac{{1}}{{2}}}} = {A_}$."),
             (f"$p$-г ${N}$ удаа үржүүлбэл өгсөн магадлал гарна.", f"Multiplying $p$ by itself ${N}$ times gives the probability in the problem."), [f"Eq((sqrt({r})/{r})**{N}, Rational(1,{k}))"])


@I.kind("reverse", 3, [(5, 2, 6), (4, 1, 8), (6, 3, 3)])
def _(a, b, X):
    c, T = a * b, (X + a) * (X + b)
    x = sp.symbols("x")
    r = sorted(sp.solve(x ** 2 + (a + b) * x + c - T, x))
    assert r[1] == X and r[0] < 0
    g = [[X * X, a * X], [b * X, c]]
    R1, C1 = sum(g[0]), g[0][0] + g[1][0]
    assert Q(X * X, T) == Q(R1, T) * Q(C1, T)
    bx = "x" if b == 1 else f"{b}x"
    H = [table(["", ("Дугуйтай", "Has a bicycle")[i], ("Дугуйгүй", "Has none")[i]], [[("Охид", "Girls")[i], "$x^2$", f"${a}x$"], [("Хөвгүүд", "Boys")[i], f"${bx}$", "?"]]) for i in (0, 1)]
    f = "$(x + " + str(a) + ")(x + " + str(b) + f") = {T}$"
    return P(f"Хүснэгтэд ${T}$ сурагчийн тоог өгчээ, нэг тоо дутуу.{H[0]}Санамсаргүйгээр дуудсан сурагч охин байх ба дугуйтай байх үзэгдэл хараат бус. $x$-ийг олоорой.", f"The table is about ${T}$ pupils, and one number is missing.{H[1]}For a pupil called at random, being a girl and having a bicycle are independent events. Find $x$.",
             n(X), fs((c, "missing", ("Энэ нь дутуу тоо. $x$-ийг асуусан.", "That is the missing number. The question asks for $x$.")), (r[0], "negative", ("Квадрат тэгшитгэлийн энэ шийд тохирохгүй: сурагчийн тоо сөрөг болно.", "This solution of the quadratic equation does not fit: a number of pupils would be negative.")), (X * X, "cell", ("Энэ нь дугуйтай охидын тоо.", "That is the number of girls with a bicycle.")), (X + a, "factor", ("Энэ нь үржигдэхүүний нэг, $x$ өөрөө биш.", "That is one of the factors, not $x$ itself."))),
             (f"Хараат бус бол хоёр мөрийн харьцаа ижил: $x^2 : {a}x = {bx} : {c}$, дутуу тоо ${c}$. $x^2 + {a + b}x + {c} = {T}$, өөрөөр хэлбэл {f}. $x > 0$ тул $x = {X}$.", f"For independent events the two rows are in the same ratio: $x^2 : {a}x = {bx} : {c}$, so the missing number is ${c}$. $x^2 + {a + b}x + {c} = {T}$, that is {f}. Since $x > 0$, $x = {X}$."),
             ("Дутуу тоог эхлээд олоорой: дугуйтай ба дугуйгүй хүүхдийн харьцаа хоёр мөрд ижил.", "Find the missing number first: those with and without a bicycle are in the same ratio in both rows."), [f"Eq({X}**2+{a + b}*{X}+{c}, {T})", eq(f"Rational({R1},{T})*Rational({C1},{T})", Q(X * X, T))])


@I.kind("open", 3, [(6, 6), (4, 6), (8, 8)])
def _(a, b):
    sp2 = list(product(range(1, a + 1), range(1, b + 1)))
    A_ = lambda s: s[0] == 3
    good = [s for s in range(2, a + b + 1) if share(lambda t: A_(t) and sum(t) == s, sp2) == share(A_, sp2) * share(lambda t: sum(t) == s, sp2)]
    pos = list(range(4, 4 + b))
    J = lambda L: "$" + ",\\ ".join(map(str, L)) + "$"
    k = min(a, b)
    many = len(good) > 1
    W_ = [(J(pos), "possible", ("Энэ бүх нийлбэр боломжтой ч зарим нь бусдаасаа ховор гарна.", "All these sums are possible, but some of them are rarer than others.")), (J([good[0] - 1]), "count", (f"Энэ нийлбэрийг гаргах аргын тоо ${k}$-аас бага.".replace("$4$-аас", "$4$-өөс"), f"This sum can be made in fewer than ${k}$ ways.")), (J([good[-1] + 1]), "count", (f"Энэ нийлбэрийг гаргах аргын тоо ${k}$-аас бага.".replace("$4$-аас", "$4$-өөс"), f"This sum can be made in fewer than ${k}$ ways."))]
    if many:
        W_.append((J([good[1]]), "one-only", ("Ганц биш, өөр тийм нийлбэр бий.", "This is not the only such sum.")))
    return P(f"Хоёр эргэгчийг нэг нэг удаа эргүүлнэ. Эхнийх нь $1$-ээс ${a}$ хүртэл, хоёр дахь нь $1$-ээс ${b}$ хүртэл дугаарласан тэнцүү хэсгүүдтэй. $A$: эхний тоо $3$. $B$: хоёр тооны нийлбэр $s$. $s$-ийн ямар утгад $A$, $B$ хараат бус вэ? Зөвхөн гарч болох нийлбэрийг авч үзнэ. Бүх утгыг таслалаар тусгаарлан бичээрэй.",
             f"Two spinners are spun once each. The first has equal sectors numbered from $1$ to ${a}$, the second has equal sectors numbered from $1$ to ${b}$. $A$: the first number is $3$. $B$: the sum of the two numbers is $s$. For what values of $s$ are $A$ and $B$ independent? Consider only sums that can come up. Write all the values, separated by commas.",
             J(good), W_,
             (f"$s$ нь $4$-өөс ${3 + b}$ хүртэл бол $P(B \\mid A) = \\frac{{1}}{{{b}}}$, бусад үед $0$. Хараат бус бол $P(B) = \\frac{{1}}{{{b}}}$, өөрөөр хэлбэл ${a * b}$ үр дүнгийн ${a}$ нь нийлбэр $s$ өгнө. Эндээс {J(good)}.", f"For $s$ from $4$ to ${3 + b}$, $P(B \\mid A) = \\frac{{1}}{{{b}}}$, and otherwise it is $0$. For independence $P(B) = \\frac{{1}}{{{b}}}$, that is, ${a}$ of the ${a * b}$ outcomes give the sum $s$. That gives {J(good)}."),
             ("Эхний тоо $3$ гэдгийг мэдсэн үед нийлбэр $s$ байх магадлалыг олоод, мэдээгүй үеийнхтэй жишээрэй.", "Find the probability of the sum $s$ when the first number is known to be $3$, and compare it with the probability when nothing is known."),
             [f"Eq(Rational({sum(sum(t) == s for t in sp2)},{a * b}), Rational(1,{b}))" for s in good])


@I.kind("multi-step", 3, [(1, 1), (1, 2), (Q(3, 5), 1)])
def _(c, k):
    c = Q(c)
    p0 = c / (2 * k)
    v = p0 * (c - k * p0)
    assert all(Q(i, 1000) * (c - k * Q(i, 1000)) <= v for i in range(0, int(1000 * c / k) + 1))
    B_ = f"{dec(c)} - {'' if k == 1 else k}p"
    q0 = c - k * p0
    ex = f"-{'' if k == 1 else k}p^2 + {'' if c == 1 else dec(c)}p"
    return P(f"$A$, $B$ хараат бус үзэгдэл. $P(A) = p$, $P(B) = {B_}$. $p$ өөрчлөгдөхөд $P(A \\cap B)$ хамгийн ихдээ хэд байх вэ?{FR[0]}", f"$A$ and $B$ are independent events with $P(A) = p$ and $P(B) = {B_}$. When $p$ changes, what is the greatest possible value of $P(A \\cap B)$?{FR[1]}",
             n(v), fs((p0, "vertex-x", ("Энэ нь параболын оройн $p$ координат. Асуултад хамгийн их утгыг асуусан.", "That is the $p$-coordinate of the vertex. The question asks for the greatest value.")), (v / 2, "arith"), (q0 if q0 != p0 else None, "other", ("Энэ нь $P(B)$-ийн утга.", "That is the value of $P(B)$.")), (p0 + q0, "sum", ("Магадлалуудыг нэмжээ. Хараат бус үзэгдэлд үржүүлнэ.", "The probabilities were added. For independent events multiply.")), (v * 2, "arith")),
             (f"$P(A \\cap B) = p({B_}) = {ex}$. Энэ нь доош харсан парабол, тэг нь $p = 0$ ба $p = {rat(c / k)}$, орой нь дунд нь: $p = {rat(p0)}$. Утга: ${rat(p0)} \\cdot {rat(q0)} = {rat(v)}$.", f"$P(A \\cap B) = p({B_}) = {ex}$. This is a parabola that opens down with zeros $p = 0$ and $p = {rat(c / k)}$, and its vertex is halfway: $p = {rat(p0)}$. The value is ${rat(p0)} \\cdot {rat(q0)} = {rat(v)}$."),
             ("Огтлолцлын магадлалыг $p$-ийн квадрат функц болгон бичээрэй.", "Write the probability of the intersection as a quadratic function of $p$."), [eq(f"{S(p0)}*({S(c)}-{k}*{S(p0)})", v), eq(f"{S(c)}/(2*{k})", p0)])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Дүрмүүдийг хослуулах", "Putting the rules together"),
         ("Замын дагуу үржүүлж, замуудын хооронд нэмнэ.", "Multiply along a path, add across the paths."),
         ("Олон алхамтай туршилтыг модны схемээр задалж, магадлал эсвэл үл мэдэгдэх тоог олох.", "Break an experiment with several steps into a tree and find a probability or an unknown number."),
         ("Салбар бүр дээр нөхцөлт магадлал бичнэ. Нэг цэгээс гарсан салбаруудын нийлбэр $1$.", "Every branch carries a conditional probability. The branches from one point add up to $1$."))


@G.kind("multi-step", 1, [((2, 3), (3, 2), "same"), ((1, 3), (3, 2), "same"), ((4, 2), (3, 5), "fewer")])
def _(a, b, w):
    na, nb = sum(a), sum(b)
    c, e = Q(a[0], na), Q(b[0], nb)
    A_ = [1] * a[0] + [0] * a[1]
    B_ = [1] * b[0] + [0] * b[1]
    ok = (lambda s: s[0] == s[1]) if w == "same" else (lambda s: s[0] > s[1])
    v = share(ok, product(A_, B_))
    if w == "same":
        t1, t2 = c * e, (1 - c) * (1 - e)
        ask = ("$A$ уутан дахь улаан бөмбөлгийн тоо өмнөхтэйгөө адил байх", "bag $A$ has the same number of red marbles as before")
        why = (f"Хоёр бөмбөлөг ижил өнгөтэй байх ёстой: хоёулаа улаан эсвэл хоёулаа цагаан. ${rat(c)} \\cdot {rat(e)} + {rat(1 - c)} \\cdot {rat(1 - e)} = {rat(v)}$.", f"The two marbles must have the same colour: both red or both white. ${rat(c)} \\cdot {rat(e)} + {rat(1 - c)} \\cdot {rat(1 - e)} = {rat(v)}$.")
        W_ = [(t1, "one-path"), (1 - v, "opposite"), (t2, "one-path"), (c * e * (1 - c) * (1 - e), "multiplied", ("Хоёр замыг хооронд нь үржүүлжээ. Замуудыг нэмнэ.", "The two paths were multiplied. Add across paths."))]
    else:
        ask = ("$A$ уутан дахь улаан бөмбөлгийн тоо өмнөхөөсөө цөөн болох", "bag $A$ has fewer red marbles than before")
        why = (f"$A$ уутнаас улаан, $B$ уутнаас цагаан бөмбөлөг гарах ёстой: ${rat(c)} \\cdot {rat(1 - e)} = {rat(v)}$.", f"The marble from $A$ must be red and the one from $B$ white: ${rat(c)} \\cdot {rat(1 - e)} = {rat(v)}$.")
        W_ = [(c, "half", ("$B$ уутнаас улаан бөмбөлөг орж ирвэл тоо өөрчлөгдөхгүй.", "If a red marble comes from bag $B$, the number does not change.")), ((1 - c) * e, "wrong-way", ("Энэ нь $A$ уутан дахь улаан бөмбөлөг олшрох магадлал.", "That is the probability that bag $A$ gets more red marbles.")), (c * e, "wrong-path", ("Хоёр бөмбөлөг хоёулаа улаан бол тоо өөрчлөгдөхгүй.", "If both marbles are red, the number does not change.")), (1 - v, "opposite")]
    T = [table([("Уут", "Bag")[i], ("Улаан", "Red")[i], ("Цагаан", "White")[i]], [["$A$", f"${a[0]}$", f"${a[1]}$"], ["$B$", f"${b[0]}$", f"${b[1]}$"]]) for i in (0, 1)]
    assert v == (t1 + t2 if w == "same" else c * (1 - e))
    return P(f"Хүснэгтэд хоёр уутан дахь бөмбөлгийн тоог өгчээ.{T[0]}Уут бүрээс нэг бөмбөлгийг зэрэг санамсаргүйгээр авч, нөгөө уутанд нь хийв. Үүний дараа {ask[0]} магадлал хэд вэ?{FR[0]}", f"The table gives the numbers of marbles in two bags.{T[1]}One marble is taken at random from each bag at the same time, and the two marbles change bags. What is the probability that afterwards {ask[1]}?{FR[1]}",
             n(v), fs(*W_), why, ("Гарсан хоёр бөмбөлгийн өнгөний бүх тохиолдлыг бичээрэй.", "Write down all the cases for the colours of the two marbles."), [eq(f"{S(c)}*{S(e)}+{S(1 - c)}*{S(1 - e)}" if w == "same" else f"{S(c)}*{S(1 - e)}", v)])


@G.kind("figure", 2, [("half", Q(13, 25), Q(2, 5)), ("twice", Q(18, 25), Q(3, 10)), ("plus", Q(4, 5), Q(1, 2))])
def _(w, t, X):
    x = sp.symbols("x")
    e = {"half": x / 2, "twice": 2 * x, "plus": x + Q(1, 10)}[w]
    r = sp.solve(x + (1 - x) * e - t, x)
    assert X in r and len(r) == 2
    o = [q for q in r if q != X][0]
    assert o > 1 and 0 < e.subs(x, X) < 1
    f2 = {"half": "x/2", "twice": "2x", "plus": "x + 0.1"}[w]
    l2 = {"half": "\\frac{x}{2}", "twice": "2x", "plus": "(x + 0.1)"}[w]
    hit, miss = ("онох", "hit"), ("алдах", "miss")
    # clear the equation to whole coefficients
    pol = sp.Poly(sp.expand(-(x + (1 - x) * e - t)), x)
    cs = pol.all_coeffs()
    m_ = {"half": 2, "twice": 1, "plus": 1}[w]
    a, b, c = (Q(q) * m_ for q in cs)
    q1 = f"{'' if a == 1 else dec(a)}x^2 {'-' if b < 0 else '+'} {'' if abs(b) == 1 else dec(abs(b))}x + {dec(c)} = 0"
    return P(f"Бат байг хамгийн ихдээ хоёр удаа шиднэ, эхнийхээр оновол дахиж шидэхгүй. Магадлалыг зургийн модны схемд бичжээ. Бат бай онох магадлал ${dec(t)}$. $x$-ийг олж аравтын бутархайгаар бичээрэй.", f"Bat throws at a target at most twice: if the first throw hits, he does not throw again. The probabilities are written on the tree in the figure. The probability that Bat hits the target is ${dec(t)}$. Find $x$ and write it as a decimal.",
             d(X), fs((o, "root", ("Квадрат тэгшитгэлийн энэ шийд $1$-ээс их тул магадлал байж чадахгүй.", "This solution of the quadratic equation is greater than $1$, so it cannot be a probability.")), (1 - X, "opposite", ("Энэ нь эхний удаад алдах магадлал.", "That is the probability of missing the first time.")), (t / 2, "halved", ("Хоёр шидэлтийн магадлал ижил биш бөгөөд хоёр дахийг зөвхөн алдсаны дараа шиднэ.", "The two throws do not have the same probability, and the second is made only after a miss.")), (e.subs(x, X), "second", ("Энэ нь хоёр дахь шидэлт онох магадлал.", "That is the probability that the second throw hits.")), f=d),
             (f"Онох хоёр зам бий: $x + (1 - x) \\cdot {l2} = {dec(t)}$. Эндээс ${q1}$, шийд нь $x = {dec(X)}$ ба $x = {dec(o)}$. $x \\le 1$ тул $x = {dec(X)}$.", f"There are two paths to a hit: $x + (1 - x) \\cdot {l2} = {dec(t)}$. This gives ${q1}$ with solutions $x = {dec(X)}$ and $x = {dec(o)}$. Since $x \\le 1$, $x = {dec(X)}$."),
             ("Онох замууд: эхний удаад, эсвэл эхэнд алдаад хоёр дахь удаад.", "The paths to a hit: at the first throw, or at the second after a miss."), [eq(f"{S(X)}+(1-{S(X)})*({sp.sstr(e.subs(x, X))})", t), eq(f"{S(o)}+(1-{S(o)})*({sp.sstr(e.subs(x, o))})", t)],
             fig=tree([("x", hit), ("1 − x", miss, [(f2, hit), (None, miss)])], gap=3.1))


@G.kind("figure", 3, [("K3", 4), ("K4", 3), ("Q", 2)])
def _(w, N):
    adj = {"K3": {"A": "BC", "B": "AC", "C": "AB"}, "K4": {"A": "BCD", "B": "ACD", "C": "ABD", "D": "ABC"}, "Q": {"A": "BCD", "B": "AC", "C": "ABD", "D": "AC"}}[w]
    at = {"K3": {"A": (0, 0), "B": (4, 0), "C": (2, 3.46)}, "K4": {"A": (0, 0), "B": (5, 0), "C": (2.5, 4.33), "D": (2.5, 1.44)}, "Q": {"A": (0, 0), "B": (4, 0), "C": (4, 3.4), "D": (0, 3.4)}}[w]
    cur = {"A": Q(1)}
    for _s in range(N):
        nx = {}
        for u, q in cur.items():
            for z in adj[u]:
                nx[z] = nx.get(z, 0) + q / len(adj[u])
        cur = nx
    v = cur["A"]
    # the same by listing every walk
    walks = [("A", Q(1))]
    for _s in range(N):
        walks = [(s + z, q / len(adj[s[-1]])) for s, q in walks for z in adj[s[-1]]]
    back = [(s, q) for s, q in walks if s[-1] == "A"]
    assert sum(q for _s, q in back) == v
    ed = sorted({tuple(sorted((u, z))) for u in adj for z in adj[u]})
    L = "$, $".join(" \\to ".join(s) for s, _q in back)
    why = {"K3": (f"Буцаж ирэх замууд: ${L}$. Нийт ${2 ** N}$ адил боломжтой зам бий: $\\frac{{{len(back)}}}{{{2 ** N}}} = {rat(v)}$.", f"The walks that come back are ${L}$. There are ${2 ** N}$ equally likely walks: $\\frac{{{len(back)}}}{{{2 ** N}}} = {rat(v)}$."),
           "K4": (f"Буцаж ирэх замууд: ${L}$. Нийт ${3 ** N}$ адил боломжтой зам бий: $\\frac{{{len(back)}}}{{{3 ** N}}} = {rat(v)}$.", f"The walks that come back are ${L}$. There are ${3 ** N}$ equally likely walks: $\\frac{{{len(back)}}}{{{3 ** N}}} = {rat(v)}$."),
           "Q": (f"$B$ эсвэл $D$-ээр дамжвал $\\frac{{1}}{{3}} \\cdot \\frac{{1}}{{2}}$, $C$-ээр дамжвал $\\frac{{1}}{{3}} \\cdot \\frac{{1}}{{3}}$. Нийлбэр: $\\frac{{1}}{{6}} + \\frac{{1}}{{6}} + \\frac{{1}}{{9}} = {rat(v)}$.", f"Through $B$ or $D$ it is $\\frac{{1}}{{3}} \\cdot \\frac{{1}}{{2}}$, through $C$ it is $\\frac{{1}}{{3}} \\cdot \\frac{{1}}{{3}}$. The sum is $\\frac{{1}}{{6}} + \\frac{{1}}{{6}} + \\frac{{1}}{{9}} = {rat(v)}$.")}[w]
    V_ = len(adj)
    num = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four")}[N]
    return P(f"Зурагт цэгүүдийг хэрчмээр холбожээ. Шоргоолж $A$ цэгээс эхэлж, алхам бүрд байгаа цэгээсээ гарсан хэрчмүүдийн нэгийг адил боломжтойгоор авч, дараагийн цэгт очно. Буцаж явж ч болно. {num[0].capitalize()} алхмын дараа $A$ цэг дээр байх магадлал хэд вэ?{FR[0]}", f"In the figure some points are joined by segments. An ant starts at $A$. At every step it takes one of the segments from the point where it is, all equally likely, and goes to the next point. It may go back. What is the probability that it is at $A$ after {num[1]} steps?{FR[1]}",
             n(v), fs((Q(1, V_), "equal", (f"${V_}$ цэг дээр байх магадлалууд хоорондоо тэнцүү биш.", f"The ${V_}$ points are not equally likely.")), (back[0][1], "one-path"), (1 - v, "opposite"), (Q(1, 2), "arith")),
             why, ("$A$ цэгт буцаж ирэх бүх замыг бичээд, зам бүрийн магадлалыг олоорой.", "List every walk that comes back to $A$ and find the probability of each."), [eq("+".join(S(q) for _s, q in back), v)],
             fig=geo_fig(at, [seg(*e) for e in ed], show=list(at), height=170))


@G.kind("compare", 2, [((1, 1), (6, 2)), ((3, 1), (4, 12)), ((2, 3), (8, 2))])
def _(a, b):
    p, q = Q(a[0], sum(a)), Q(b[0], sum(b))
    u, w = (p + q) / 2, Q(a[0] + b[0], sum(a) + sum(b))
    v = abs(u - w)
    hi = 1 if u > w else 2
    T = [table([("Уут", "Bag")[i], ("Улаан", "Red")[i], ("Цагаан", "White")[i]], [["$A$", f"${a[0]}$", f"${a[1]}$"], ["$B$", f"${b[0]}$", f"${b[1]}$"]]) for i in (0, 1)]
    assert v == abs(sum(Q(1, 2) * Q(1, sum(s)) * s[0] for s in (a, b)) - w)
    return P(f"Хүснэгтэд хоёр уутан дахь бөмбөлгийн тоог өгчээ.{T[0]}$1$-р арга: аль нэг уутыг санамсаргүйгээр авч, дотроос нь нэг бөмбөлөг сугална. $2$-р арга: бүх бөмбөлгийг нэг уутанд хийж холиод нэгийг сугална. Улаан бөмбөлөг гарах хоёр магадлалын ихээс багыг хасахад хэд гарах вэ?{FR[0]}", f"The table gives the numbers of marbles in two bags.{T[1]}Way $1$: one of the bags is taken at random and one marble is drawn from it. Way $2$: all the marbles are put into one bag and mixed, and one is drawn. Subtract the smaller of the two probabilities of a red marble from the greater one. What is the result?{FR[1]}",
             n(v), [("$0$", "same", ("Уутнууд өөр тооны бөмбөлөгтэй тул хоёр арга адилхан биш.", "The bags hold different numbers of marbles, so the two ways are not the same.")), *fs((abs(p - q), "bags", ("Энэ нь хоёр уутны магадлалын ялгавар.", "That is the difference between the two bags.")), (max(u, w), "halfway", ("Энэ нь их магадлал өөрөө. Ялгаврыг асуусан.", "That is the greater probability itself. The difference is asked for.")), (min(u, w), "halfway", ("Энэ нь бага магадлал өөрөө. Ялгаврыг асуусан.", "That is the smaller probability itself. The difference is asked for.")))],
             (f"$1$-р арга: $\\frac{{1}}{{2}} \\cdot {rat(p)} + \\frac{{1}}{{2}} \\cdot {rat(q)} = {rat(u)}$. $2$-р арга: $\\frac{{{a[0]} + {b[0]}}}{{{sum(a)} + {sum(b)}}} = {rat(w)}$. Ялгавар: ${rat(max(u, w))} - {rat(min(u, w))} = {rat(v)}$.", f"Way $1$: $\\frac{{1}}{{2}} \\cdot {rat(p)} + \\frac{{1}}{{2}} \\cdot {rat(q)} = {rat(u)}$. Way $2$: $\\frac{{{a[0]} + {b[0]}}}{{{sum(a)} + {sum(b)}}} = {rat(w)}$. The difference is ${rat(max(u, w))} - {rat(min(u, w))} = {rat(v)}$."),
             ("$1$-р аргад уут бүр $\\frac{1}{2}$ магадлалтай. $2$-р аргад бөмбөлөг бүр адил магадлалтай.", "In way $1$ each bag has probability $\\frac{1}{2}$. In way $2$ every marble is equally likely."), [eq(f"{S(max(u, w))}-{S(min(u, w))}", v), eq(f"({S(p)}+{S(q)})/2", u)])


@G.kind("compare", 3, [(Q(1, 2), "\\frac{\\sqrt{3}}{2}", 3, 2), (Q(1, 3), "\\frac{\\sqrt{5}}{3}", 5, 3), (Q(2, 3), "\\frac{2\\sqrt{2}}{3}", 8, 3)])
def _(p, A_, N, k):
    t = 1 - (1 - p) ** 2
    assert t == Q(N, k * k)
    return P(f"Дасгалжуулагч хоёр даалгавар санал болгов. $1$-р даалгавар: холоос хоёр шидээд дор хаяж нэгийг оруулах, шидэлт бүр ${rat(p)}$ магадлалтай орно. $2$-р даалгавар: ойроос хоёр шидээд хоёуланг нь оруулах, шидэлт бүр $q$ магадлалтай орно. Бүх шидэлт хараат бус. $q$-ийн ямар утгад хоёр даалгаврыг биелүүлэх магадлал тэнцүү вэ? Хариуг хялбарчилсан язгуураар бичээрэй.",
             f"A coach offers two tasks. Task $1$: throw twice from far away and score at least once; each throw goes in with probability ${rat(p)}$. Task $2$: throw twice from near and score both times; each throw goes in with probability $q$. All the throws are independent. For what value of $q$ are the two tasks equally likely to be done? Write a simplified radical.",
             x_(A_), fs((t, "square", ("Энэ нь $q^2$-ийн утга. Квадрат язгуур гаргах хэрэгтэй.", "That is the value of $q^2$. Take the square root.")), (1 - p ** 2, "wrong-complement", ("«Нэг ч орохгүй» гэдгийн магадлалыг буруу авчээ.", "The probability of “none goes in” was taken wrongly.")), (p, "same", ("«Дор хаяж нэг» ба «хоёуланг нь» өөр шаардлага тул $q$ нь холын магадлалаас их байх ёстой.", "“At least once” and “both times” are different demands, so $q$ must be greater than the probability from far away.")), (Q(k * k - N, k * k), "opposite"), (Q(3, 4), "arith"), (Q(4, 5), "arith")),
             (f"$1$-р даалгавар: $1 - \\left(1 - {rat(p)}\\right)^2 = {rat(t)}$. $2$-р даалгавар: $q^2$. $q^2 = {rat(t)}$, $q > 0$ тул $q = {A_}$.", f"Task $1$: $1 - \\left(1 - {rat(p)}\\right)^2 = {rat(t)}$. Task $2$: $q^2$. From $q^2 = {rat(t)}$ and $q > 0$, $q = {A_}$."),
             ("«Дор хаяж нэг» гэдгийг гүйцээлтээр нь бодоорой.", "Use the complement for “at least once”."), [eq(f"1-(1-{S(p)})**2", t), f"Eq((sqrt({N})/{k})**2, {S(t)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтод нэг алдаа бий. Алдааг ойлгоод зөв хариуг бичнэ.", "There is one mistake in the working. Understand it and write the correct answer."),
         ("Магадлалын бодолтын түгээмэл алдааг таньж засах.", "Recognise and correct common mistakes in work with probability."),
         ("Алхам бүрд асуугаарай: юунд хувааж байна, давхцал бий юү, үзэгдлүүд хараат бус уу?", "At every step ask: what is the denominator, is there an overlap, are the events independent?"))


@H.kind("figure", 1, [("circle", 2, 6), ("tri", 4, 6), ("sq", 3, 5)])
def _(w, a, b):
    v = Q(a, b) ** 2
    if w == "circle":
        pts, objs = {"O": (0, 0), "a": (a, 0), "b": (0, b), "la": (a / 2, .55), "lb": (.55, (a + b) / 2)}, [circle("O", b), circle("O", a, fill=True), seg("O", "a"), seg("O", "b"), note("la", a), note("lb", b)]
        S1, S2, w1 = ("Зурагт нэг төвтэй хоёр тойрог бий, радиусууд нь", "In the figure two circles have the same centre and their radii are"), ("Том тойргийн", "the large circle"), ("бага тойргийн", "the small circle")
    elif w == "tri":
        h = math.sqrt(3) / 2
        pts, objs = {"A": (0, 0), "B": (b, 0), "C": (b / 2, b * h), "p": (a, 0), "q": (a / 2, a * h)}, [polygon("A", "p", "q", fill=True), polygon("A", "B", "C")]
        S1, S2, w1 = ("Зурагт хоёр адил талт гурвалжин нэг ерөнхий оройтой, талууд нь", "In the figure two equilateral triangles share a vertex and their sides are"), ("Том гурвалжин", "the large triangle"), ("жижиг гурвалжин", "the small triangle")
    else:
        pts, objs = {}, []
        for i, L in enumerate((b, a)):
            for j, (u, z) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
                pts[f"{i}{j}"] = (u * L, z * L)
            objs.append(polygon(*[f"{i}{j}" for j in range(4)], **({"fill": True} if i else {})))
        S1, S2, w1 = ("Зурагт хоёр квадрат нэг ерөнхий оройтой, талууд нь", "In the figure two squares share a vertex and their sides are"), ("Том квадрат", "the large square"), ("жижиг квадрат", "the small square")
    r = Q(a, b)
    return P(f"{S1[0]} ${a}$ ба ${b}$. {S2[0]} дотор нэг {PT[0]}. Цэг {w1[0]} дотор байх магадлалыг Бат $\\frac{{{a}}}{{{b}}}$ гэж бичжээ. Энэ буруу. Зөв магадлалыг олоорой.{FR[0]}", f"{S1[1]} ${a}$ and ${b}$. A {PT[1]} inside {S2[1]}. For the probability that it is inside {w1[1]}, Bat wrote $\\frac{{{a}}}{{{b}}}$. This is wrong. Find the correct probability.{FR[1]}",
             n(v), fs((r, "length-ratio"), (1 - v, "opposite"), (1 - r, "ring", ("Уртын харьцаагаар гүйцээлтийг олжээ. Талбайн харьцаа хэрэгтэй.", "This is a complement made with a ratio of lengths. A ratio of areas is needed.")), (v / 2, "arith")),
             (f"Цэг дүрсийн хаана ч адил боломжтой байх тул талбайг харьцуулна: $\\left(\\frac{{{a}}}{{{b}}}\\right)^2 = {rat(v)}$.", f"The point is equally likely to be anywhere in the figure, so compare areas: $\\left(\\frac{{{a}}}{{{b}}}\\right)^2 = {rat(v)}$."),
             ("Урт хоёр дахин ихсэхэд талбай хэд дахин ихсэх вэ?", "If a length is doubled, how many times as large is the area?"), [eq(f"Rational({a}**2,{b}**2)", v)], fig=geo_fig(pts, objs, height=170))


@H.kind("figure", 1, [(6, 4, 12), (5, 6, 9), (9, 6, 8)])
def _(a, ab, b):
    v = Q(ab, ab + b)
    return P(f"Венн диаграммд $A$, $B$ дугуйланд явдаг сурагчдын тоог өгчээ. $P(A \\mid B)$-г Номин $\\frac{{{ab}}}{{{b}}}$ гэж бичжээ. Энэ буруу. $P(A \\mid B)$-г зөв олоорой.{FR[0]}", f"The Venn diagram gives the numbers of pupils in clubs $A$ and $B$. For $P(A \\mid B)$ Nomin wrote $\\frac{{{ab}}}{{{b}}}$. This is wrong. Find the correct $P(A \\mid B)$.{FR[1]}",
             n(v), fs((Q(ab, a + ab), "reversed"), (Q(ab, a + ab + b), "union", ("Хоёр дугуйлангийн бүх сурагчид хуважээ. Нөхцөл нь зөвхөн $B$.", "This divides by all the pupils in the two clubs. The condition is $B$ alone.")), (Q(ab, b), "region", ("Энэ нь Номины алдаа: $B$ дугуйланд хоёуланд нь явдаг сурагчид бас орно.", "That is Nomin's mistake: the pupils who go to both also belong to club $B$.")), (1 - v, "opposite")),
             (f"$B$ дугуйланд ${ab} + {b} = {ab + b}$ сурагч явдаг. Тэдний ${ab}$ нь $A$-д бас явдаг: $\\frac{{{ab}}}{{{ab + b}}}" + ("" if math.gcd(ab, ab + b) == 1 else f" = {rat(v)}") + "$.", f"Club $B$ has ${ab} + {b} = {ab + b}$ pupils. ${ab}$ of them also go to $A$: $\\frac{{{ab}}}{{{ab + b}}}" + ("" if math.gcd(ab, ab + b) == 1 else f" = {rat(v)}") + "$."),
             ("$B$ дугуйланд нийт хэдэн сурагч явдаг вэ?", "How many pupils go to club $B$ in all?"), [eq(f"Rational({ab},{ab}+{b})", v)], fig=venn(a, ab, b))


@H.kind("find-the-mistake", 2, [(60, 30, 50), (70, 40, 60), (20, 50, 25)])
def _(a, c, e):
    a, c, e = (Q(t, 100) for t in (a, c, e))
    b = 1 - a
    v = a * c + b * e
    bad = (a + c) * (b + e)
    A_, B_, F_, G2 = "A", "B", "F", "G"
    return P(f"Хүүхэд $A$ эсвэл $B$ замаар явна, замдаа найзтайгаа уулзаж ($F$) эсвэл уулзахгүй ($G$) байж болно. Зургийн модны схемээс $F$ үзэгдлийн магадлалыг Дорж $({dec(a)} + {dec(c)}) \\cdot ({dec(b)} + {dec(e)})$ гэж олжээ. Энэ буруу. $P(F)$-г зөв олоорой.{DC[0]}", f"A child takes road $A$ or road $B$ and on the way meets a friend ($F$) or does not ($G$). From the tree in the figure Dorj found the probability of $F$ as $({dec(a)} + {dec(c)}) \\cdot ({dec(b)} + {dec(e)})$. This is wrong. Find the correct $P(F)$.{DC[1]}",
             d(v), fs((a * c, "one-path"), (bad, "swapped", ("Замын дагуу нэмж, замуудыг үржүүлжээ. Урвуугаар нь хийнэ.", "This adds along the paths and multiplies across them. It should be the other way round.")), (1 - v, "opposite"), (b * e, "one-path"), (c + e, "added", ("Эхний салбаруудын магадлалыг тооцоогүй байна.", "The probabilities of the first branches were not used.")), f=d),
             (f"Замын дагуу үржүүлж, замуудын хооронд нэмнэ: ${dec(a)} \\cdot {dec(c)} + {dec(b)} \\cdot {dec(e)} = {dec(a * c)} + {dec(b * e)} = {dec(v)}$.", f"Multiply along a path and add across the paths: ${dec(a)} \\cdot {dec(c)} + {dec(b)} \\cdot {dec(e)} = {dec(a * c)} + {dec(b * e)} = {dec(v)}$."),
             ("Нэг замын хоёр салбар хоёулаа болох ёстой. Аль үйлдэл хэрэгтэй вэ?", "Both branches of a path must happen. Which operation does that need?"), [eq(f"{S(a)}*{S(c)}+{S(b)}*{S(e)}", v)],
             fig=tree([(dec(a), A_, [(dec(c), F_), (dec(1 - c), G2)]), (dec(b), B_, [(dec(e), F_), (dec(1 - e), G2)])]))


@H.kind("find-the-mistake", 2, [(30, 45), (20, 50), (15, 25)])
def _(a, b):
    a, b = Q(a, 100), Q(b, 100)
    v = 1 - a - b
    return P(f"$A$, $B$ нийцгүй, $P(A) = {dec(a)}$, $P(B) = {dec(b)}$. $\\overline{{A}}$ нь $A$ болохгүй гэсэн үзэгдэл. Тэмүүлэн: «$A$, $B$ нийцгүй тул $\\overline{{A}}$, $\\overline{{B}}$ бас нийцгүй. Иймд $P(\\overline{{A}} \\cap \\overline{{B}}) = 0$.» Энэ буруу. $P(\\overline{{A}} \\cap \\overline{{B}})$-г зөв олоорой.{DC[0]}", f"$A$ and $B$ are mutually exclusive, $P(A) = {dec(a)}$ and $P(B) = {dec(b)}$. $\\overline{{A}}$ is the event that $A$ does not happen. Temuulen says, “$A$ and $B$ are mutually exclusive, so $\\overline{{A}}$ and $\\overline{{B}}$ are too. Hence $P(\\overline{{A}} \\cap \\overline{{B}}) = 0$.” This is wrong. Find the correct $P(\\overline{{A}} \\cap \\overline{{B}})$.{DC[1]}",
             d(v), fs(((1 - a) * (1 - b), "independent", ("Үржүүлэхэд хараат бус байх ёстой. Магадлал нь $0$-ээс их нийцгүй хоёр үзэгдэл хараат бус байж чадахгүй.", "Multiplying needs independence. Mutually exclusive events with probabilities greater than $0$ cannot be independent.")), (a + b, "union", ("Энэ нь $P(A \\cup B)$.", "That is $P(A \\cup B)$.")), (1 - a * b, "product", ("$1$-ээс $P(A) \\cdot P(B)$-г хасжээ. $P(A \\cup B)$-г хасах ёстой.", "This takes $P(A) \\cdot P(B)$ from $1$. It is $P(A \\cup B)$ that must be taken away.")), f=d),
             (f"$\\overline{{A}} \\cap \\overline{{B}}$ нь $A$ ч, $B$ ч болохгүй гэсэн үг. $1 - P(A \\cup B) = 1 - ({dec(a)} + {dec(b)}) = {dec(v)}$.", f"$\\overline{{A}} \\cap \\overline{{B}}$ means that neither $A$ nor $B$ happens. $1 - P(A \\cup B) = 1 - ({dec(a)} + {dec(b)}) = {dec(v)}$."),
             ("$A$ ч, $B$ ч болоогүй үр дүн байж болох уу? Венн диаграмм зураарай.", "Can there be outcomes in which neither happens? Draw a Venn diagram."), [eq(f"1-({S(a)}+{S(b)})", v)])


@H.kind("find-the-mistake", 3, [(40, 20, 25, 10, 2), (50, 30, 20, 15, 3), (60, 24, 30, 18, 4)])
def _(N, a, b, c, w):
    pa, pb, pc = Q(a, N), Q(b, N), Q(c, N)
    assert pa * pb != pc and c <= min(a, b) and a + b - c <= N
    u = pa + pb - pc
    ub = pa + pb - pa * pb
    if w == 3:
        l3 = f"P(A \\cup B) = {dec(pa)} + {dec(pb)} - {dec(pa)} \\cdot {dec(pb)} = {dec(ub)}"
        u4 = ub
    else:
        l3 = f"P(A \\cup B) = {dec(pa)} + {dec(pb)} - {dec(pc)} = {dec(u)}"
        u4 = u
    l2 = f"P(A \\mid B) = \\frac{{{c}}}{{{N}}} = {dec(pc)}" if w == 2 else f"P(A \\mid B) = \\frac{{{c}}}{{{b}}} = {rat(Q(c, b))}"
    l4 = f"P(\\overline{{A}} \\cap \\overline{{B}}) = 1 - {dec(pa)} - {dec(pb)} = {dec(1 - pa - pb)}" if w == 4 else f"P(\\overline{{A}} \\cap \\overline{{B}}) = 1 - {dec(u4)} = {dec(1 - u4)}"
    L = [f"P(A) = \\frac{{{a}}}{{{N}}} = {dec(pa)}$, $P(B) = \\frac{{{b}}}{{{N}}} = {dec(pb)}", l2, l3, l4]
    T = [table([("Мөр", "Line")[i], ("Бодолт", "Working")[i]], [[f"${k + 1}$", f"${t}$"] for k, t in enumerate(L)]) for i in (0, 1)]
    why = {2: (f"$2$-р мөрд нөхцөлийг тооцоогүй: $P(A \\mid B) = \\frac{{{c}}}{{{b}}} = {rat(Q(c, b))}$. Бусад мөр зөв.", f"Line $2$ ignores the condition: $P(A \\mid B) = \\frac{{{c}}}{{{b}}} = {rat(Q(c, b))}$. The other lines are right."),
           3: (f"$3$-р мөрд $A$, $B$-г хараат бус гэж үзжээ. Үнэндээ $P(A \\cap B) = \\frac{{{c}}}{{{N}}} = {dec(pc)}$, харин ${dec(pa)} \\cdot {dec(pb)} = {dec(pa * pb)}$. $4$-р мөрийн буруу нь үүнээс үүдсэн.", f"Line $3$ treats $A$ and $B$ as independent. In fact $P(A \\cap B) = \\frac{{{c}}}{{{N}}} = {dec(pc)}$, while ${dec(pa)} \\cdot {dec(pb)} = {dec(pa * pb)}$. Line $4$ is wrong only because of that."),
           4: (f"$4$-р мөрд давхцлыг орхижээ: $1 - {dec(u)} = {dec(1 - u)}$. $1$, $2$, $3$-р мөр зөв.", f"Line $4$ leaves out the overlap: $1 - {dec(u)} = {dec(1 - u)}$. Lines $1$, $2$ and $3$ are right.")}[w]
    ok = ("Энэ мөр зөв.", "This line is right.")
    late = ("Энэ мөрийн буруу нь өмнөх мөрийн алдаанаас үүдсэн. Анхны буруу мөрийг асуусан.", "This line is wrong only because of an earlier one. The first wrong line is asked for.")
    return P(f"${N}$ сурагчийн ${a}$ нь дуулдаг ($A$), ${b}$ нь бүжиглэдэг ($B$), ${c}$ нь хоёуланг нь хийдэг. Нэг сурагчийг санамсаргүйгээр дуудна. $\\overline{{A}}$ нь $A$ болохгүй гэсэн үзэгдэл. Хүснэгтэд Сараагийн бодолтыг үзүүлэв.{T[0]}Анхны буруу мөрийн дугаарыг бичээрэй.", f"Of ${N}$ pupils ${a}$ sing ($A$), ${b}$ dance ($B$) and ${c}$ do both. One pupil is called at random. $\\overline{{A}}$ is the event that $A$ does not happen. The table shows Saraa's working.{T[1]}Write the number of the first wrong line.",
             n(w), [(n(k), "line", late if (w == 3 and k == 4) else ok) for k in range(1, 5) if k != w], why,
             ("Мөр бүрийг өгсөн тоонуудаар өөрөө бодоод жишээрэй.", "Work out every line yourself from the given numbers and compare."), [eq(f"Rational({c},{b})", Q(c, b)), eq(f"Rational({a}+{b}-{c},{N})", u), f"Ne({S(pa)}*{S(pb)}, {S(pc)})", f"Ne(1-{S(pa)}-{S(pb)}, 1-{S(u)})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг холбоно. Эхлээд зураг зурж, тусгай тохиолдлоор туршаарай.", "Several ideas have to meet. Start with a drawing and try a special case."),
         ("Магадлалыг тойрог, шулуун, гурвалжин, илтгэгч өсөлттэй холбох.", "Connect probability with circles, lines, triangles and exponential growth."),
         ("Хариугаа хоёр дахь аргаар эсвэл захын тохиолдлоор шалгаарай.", "Check your answer in a second way or with an extreme case."))


@Z.kind("figure", 4, [60, 100, 40])
def _(a):
    v = Q(a, 360 - a)
    ob = oc = 0
    for i in range(3600):
        t = i / 10 + .05  # C measured from A away from B: larger arc first
        big = 360 - a
        if t < big:
            A_ang, B_ang, C_ang = (big - t) / 2, t / 2, a / 2
        else:
            C_ang = 180 - a / 2
            A_ang, B_ang = (360 - t) / 2, (t - big) / 2
        assert abs(A_ang + B_ang + C_ang - 180) < 1e-9
        m_ = max(A_ang, B_ang, C_ang)
        if m_ > 90:
            ob += 1
            oc += C_ang == m_
    assert abs(oc / ob - float(v)) < 2e-3
    r = 3
    q = [(r * math.cos(math.radians(-90 + s * a / 2)), r * math.sin(math.radians(-90 + s * a / 2))) for s in (-1, 1)]
    objs = [circle("O", r), seg("A", "B"), seg("O", "A", dashed=True), seg("O", "B", dashed=True), ang("O", "A", "B", f"{a}°")]
    return P(f"Зурагт $O$ төвтэй тойрог дээр $A$, $B$ цэг өгөгдсөн, $\\angle AOB = {a}^\\circ$. Тойрог дээр $C$ {PT[0]}. $ABC$ гурвалжин мохоо өнцөгт болох нь мэдэгдэв. Мохоо өнцөг нь $\\angle ACB$ байх магадлал хэд вэ?{FR[0]}", f"In the figure $A$ and $B$ are on a circle with centre $O$, and $\\angle AOB = {a}^\\circ$. A {PT[1]} on the circle and called $C$. You learn that triangle $ABC$ is obtuse. What is the probability that the obtuse angle is $\\angle ACB$?{FR[1]}",
             n(v), fs((Q(a, 360), "old-total", ("Гурвалжин мохоо өнцөгт гэдгийг тооцоогүй: бүх тойрогт хуважээ.", "This ignores that the triangle is obtuse: it divides by the whole circle.")), (Q(1, 3), "equal", ("Гурван өнцөг мохоо байх боломж адил биш.", "The three angles are not equally likely to be obtuse.")), (1 - v, "opposite"), (Q(180 - a, 360 - a), "other-angle", ("Энэ нь $\\angle CAB$ мохоо байх магадлал.", "That is the probability that $\\angle CAB$ is obtuse."))),
             (f"$\\angle ACB$ нь $C$ бага нум дээр, өөрөөр хэлбэл ${a}^\\circ$ нум дээр байхад мохоо. $\\angle CAB$ нь $C$-ийн $180^\\circ - {a}^\\circ = {180 - a}^\\circ$ нумд, $\\angle CBA$ мөн ${180 - a}^\\circ$ нумд мохоо. Нийт ${a}^\\circ + 2 \\cdot {180 - a}^\\circ = {360 - a}^\\circ$. $\\frac{{{a}}}{{{360 - a}}} = {rat(v)}$.", f"$\\angle ACB$ is obtuse when $C$ is on the smaller arc, which has ${a}^\\circ$. $\\angle CAB$ is obtuse for an arc of $180^\\circ - {a}^\\circ = {180 - a}^\\circ$ of positions of $C$, and $\\angle CBA$ for another ${180 - a}^\\circ$. Together ${a}^\\circ + 2 \\cdot {180 - a}^\\circ = {360 - a}^\\circ$. $\\frac{{{a}}}{{{360 - a}}} = {rat(v)}$."),
             ("Тойрогт багтсан өнцөг $180^\\circ$-аас их нумд тулбал мохоо. $C$-ийн ямар байрлалд аль өнцөг мохоо вэ?", "An inscribed angle is obtuse when it stands on an arc greater than $180^\\circ$. For which positions of $C$ is each angle obtuse?"), [eq(f"Rational({a}, {a}+2*(180-{a}))", v)],
             fig=geo_fig({"O": (0, 0), "A": q[0], "B": q[1]}, objs, show=["O", "A", "B"], height=190))


@Z.kind("figure", 4, [(8, 2, 6, 3), (6, 5, 2, 1), (10, 1, 5, 2)])
def _(L, y0, y1, a):
    s = Q(y1 - y0, L)
    ln = lambda t: y0 + s * t
    k = L - a
    pB = Q(y0 + y1, 2 * L)
    x = sp.symbols("x")
    r = [t for t in sp.solve(sp.integrate(y0 + s * x, (x, a, sp.Symbol("k"))) / (L * L) - (sp.Symbol("k") - a) / L * pB, sp.Symbol("k")) if t != a]
    assert r == [k]
    near(float(pB), lambda u, w: w < float(ln(u)), lambda u, w: a < u < k, (0, L), (0, L))
    return P(f"Зургийн квадрат дотор нэг {PT[0]}, түүний координат $(x,\\ y)$. $A$: цэг зурсан шулууны доод талд байна. $B$: ${a} < x < k$, энд $k$ нь ${a}$-ээс их, ${L}$-аас бага тоо. $A$, $B$ хараат бус байх $k$-г олоорой.".replace("$3$-ээс", "$3$-аас").replace("$2$-ээс", "$2$-оос"),
             f"A {PT[1]} inside the square in the figure and has coordinates $(x,\\ y)$. $A$: the point is below the line drawn. $B$: ${a} < x < k$, where $k$ is a number greater than ${a}$ and less than ${L}$. Find the $k$ for which $A$ and $B$ are independent.",
             n(k), fs((Q(L, 2), "middle", ("Энэ нь зурвасын дунд байх ёстой. $k$ бол зурвасын баруун зах.", "That is where the middle of the strip must be. $k$ is its right edge.")), (Q(L, 2) + a, "half-wide", ("Зурвасын өргөнийг квадратын хагастай тэнцүү гэж авчээ. Өргөн нь биш, байрлал нь чухал.", "The strip was made half as wide as the square. Its position matters, not its width.")), (2 * a if 2 * a not in (k, Q(L, 2)) else None, "double", ("Энэ зурваст шулууны доорх хэсгийн хувь бүх квадратынхаас өөр.", "In this strip the share below the line is not the same as in the whole square.")), (L - a - Q(1, 2), "arith")),
             (f"Зурвас доторх шулууны доорх хэсгийн хувь нь шулууны зурвасын дунд дахь өндрөөр тодорхойлогдоно, учир нь тэр хэсэг трапец. Бүх квадратынх нь $x = {rat(Q(L, 2))}$ дахь өндөр. Хувь тэнцэхийн тулд зурвасын дунд нь мөн $x = {rat(Q(L, 2))}$ байна: $\\frac{{{a} + k}}{{2}} = {rat(Q(L, 2))}$, $k = {k}$.", f"The part of the strip below the line is a trapezoid, so its share of the strip is fixed by the height of the line in the middle of the strip. For the whole square that is the height at $x = {rat(Q(L, 2))}$. The shares are equal when the middle of the strip is also at $x = {rat(Q(L, 2))}$: $\\frac{{{a} + k}}{{2}} = {rat(Q(L, 2))}$, $k = {k}$."),
             ("Хараат бус бол $P(A \\mid B) = P(A)$. Зурвас доторх шулууны доорх трапецын талбайг бичээрэй.", "Independence means $P(A \\mid B) = P(A)$. Write the area of the trapezoid below the line inside the strip."), [eq(f"({S(ln(a))}+{S(ln(k))})/2/{L}", pB)],
             fig=plane(x=(0, L), y=(0, L), lines=[(s, y0)]))


@Z.kind("multi-step", 5, [(10, 6), (8, 4), (6, 4)])
def _(L, c):
    t1, t2 = Q(c * c, 2), Q((L - c) ** 2, 2)
    v = 1 - (t1 + 2 * t2) / (L * L)
    near(v, lambda x, y: x + y > c and abs(x - y) < c, x=(0, L), y=(0, L))
    return P(f"$0$-ээс ${L}$ хүртэлх $x$, $y$ хоёр тоог санамсаргүйгээр авна. Тоо бүхэл байх албагүй: $(x,\\ y)$ цэг $0 \\le x \\le {L}$, $0 \\le y \\le {L}$ квадратад хаана ч адил боломжтой. $x$, $y$, ${c}$ урттай гурван хэрчмээр гурвалжин байгуулж болох магадлал хэд вэ?{FR[0]}", f"Two numbers $x$ and $y$ from $0$ to ${L}$ are taken at random. They need not be whole numbers: the point $(x,\\ y)$ is equally likely to be anywhere in the square $0 \\le x \\le {L}$, $0 \\le y \\le {L}$. What is the probability that three segments of lengths $x$, $y$ and ${c}$ can form a triangle?{FR[1]}",
             n(v), fs((1 - t1 / (L * L), "one-condition", (f"Зөвхөн $x + y > {c}$ нөхцөлийг тооцжээ. Нөгөө хоёр тэнцэтгэл биш бас бий.", f"Only $x + y > {c}$ was used. There are two more inequalities.")), (1 - v, "opposite"), (1 - 2 * t2 / (L * L), "one-condition", (f"$x + y > {c}$ нөхцөлийг орхижээ.", f"The condition $x + y > {c}$ was left out.")), (Q(1, 2), "arith")),
             (f"Нөхцөл: $x + y > {c}$, $x < y + {c}$, $y < x + {c}$. Квадратаас гурван тэгш өнцөгт гурвалжин хасагдана: катет нь ${c}$ байх нэг, катет нь ${L} - {c} = {L - c}$ байх хоёр. Талбай: ${L * L} - {rat(t1)} - 2 \\cdot {rat(t2)} = {rat(L * L - t1 - 2 * t2)}$. $\\frac{{{rat(L * L - t1 - 2 * t2)}}}{{{L * L}}} = {rat(v)}$.", f"The conditions are $x + y > {c}$, $x < y + {c}$ and $y < x + {c}$. They cut three right triangles off the square: one with legs ${c}$ and two with legs ${L} - {c} = {L - c}$. The area left is ${L * L} - {rat(t1)} - 2 \\cdot {rat(t2)} = {rat(L * L - t1 - 2 * t2)}$. $\\frac{{{rat(L * L - t1 - 2 * t2)}}}{{{L * L}}} = {rat(v)}$."),
             ("Гурвалжны тэнцэтгэл бишийг гурван удаа бичиж, координатын хавтгайд будаарай.", "Write the triangle inequality three times and shade the region on the coordinate plane."), [eq(f"1-({S(t1)}+2*{S(t2)})/{L}**2", v)])


@Z.kind("reverse", 4, [(4, "0.9"), (10, "0.9"), (3, "0.95")])
def _(N, t):
    T = Q(t)
    post = lambda k: Q(2 ** k, 2 ** k + N - 1)
    v = next(k for k in range(1, 40) if post(k) > T)
    lim = T * (N - 1) / (1 - T)
    b = next(k for k in range(1, 40) if 2 ** k > T / (1 - T))
    return P(f"Хайрцагт ${N}$ зоос бий. Нэгийнх нь хоёр тал хоёулаа сүлдтэй, бусад нь шударга. Нэг зоосыг санамсаргүйгээр авч $n$ удаа шидэхэд бүгд сүлдтэй талаараа буув. Энэ нь хоёр тал нь сүлдтэй зоос байх магадлал ${t}$-ээс их болох хамгийн бага $n$-ийг олоорой.".replace("$0.9$-ээс", "$0.9$-өөс").replace("$0.95$-ээс", "$0.95$-аас"),
             f"A box holds ${N}$ coins. One of them has heads on both sides and the others are fair. A coin is taken at random and tossed $n$ times, and it lands heads every time. Find the least $n$ for which the probability that it is the coin with two heads is greater than ${t}$.",
             n(v), fs((v - 1, "too-few", (f"Энэ $n$-д магадлал ${rat(post(v - 1))}$ бөгөөд ${t}$-ээс их биш.".replace("$0.9$-ээс", "$0.9$-өөс").replace("$0.95$-ээс", "$0.95$-аас"), f"For this $n$ the probability is ${rat(post(v - 1))}$, which is not greater than ${t}$.")), (v + 1, "too-many", ("Үүнээс бага $n$ хангалттай.", "A smaller $n$ is enough.")), (b if b not in (v, v - 1) else None, "coins", (f"Шударга зоосны тоог тооцоогүй байна.", f"The number of fair coins was not used.")), (v + 2, "too-many", ("Үүнээс бага $n$ хангалттай.", "A smaller $n$ is enough."))),
             (f"Бүгд сүлдтэй талаараа буух замууд: $\\frac{{1}}{{{N}}} \\cdot 1$ ба $\\frac{{{N - 1}}}{{{N}}} \\cdot \\frac{{1}}{{2^n}}$. Нөхцөлт магадлал: $\\frac{{2^n}}{{2^n + {N - 1}}} > {t}$, эндээс $2^n > {rat(lim)}$. $2^{v - 1} = {2 ** (v - 1)}$, $2^{v} = {2 ** v}$ тул $n = {v}$.", f"The paths to all heads are $\\frac{{1}}{{{N}}} \\cdot 1$ and $\\frac{{{N - 1}}}{{{N}}} \\cdot \\frac{{1}}{{2^n}}$. The conditional probability is $\\frac{{2^n}}{{2^n + {N - 1}}} > {t}$, so $2^n > {rat(lim)}$. Since $2^{v - 1} = {2 ** (v - 1)}$ and $2^{v} = {2 ** v}$, $n = {v}$."),
             ("Модны схем зураад нөхцөлт магадлалыг $2^n$-ээр илэрхийлээрэй.", "Draw a tree and write the conditional probability with $2^n$."), [f"Rational(2**{v}, 2**{v}+{N}-1) > {S(T)}", f"Rational(2**{v - 1}, 2**{v - 1}+{N}-1) <= {S(T)}"])


@Z.kind("figure", 5, [(8, 6), (12, 5), (15, 8)])
def _(a, b):
    c = math.isqrt(a * a + b * b)
    assert c * c == a * a + b * b
    v = Q(c, a + b + c)
    hyp = lambda x, y: (a * b - b * x - a * y) / c
    near(v, lambda x, y: hyp(x, y) < min(x, y), lambda x, y: hyp(x, y) > 0, (0, a), (0, b))
    r = Q(a * b, a + b + c)
    return P(f"Зурагт тэгш өнцөгт гурвалжны катетуудын уртыг өгчээ. Гурвалжин дотор нэг {PT[0]}. Цэгт хамгийн ойр тал нь гипотенуз байх магадлал хэд вэ?{FR[0]}", f"The figure gives the legs of a right triangle. A {PT[1]} inside the triangle. What is the probability that the side nearest to it is the hypotenuse?{FR[1]}",
             n(v), fs((Q(1, 3), "equal", ("Гурван тал ижил урттай биш тул хэсгүүдийн талбай ч тэнцүү биш.", "The three sides have different lengths, so the parts do not have equal areas.")), (1 - v, "opposite"), (Q(a, a + b + c), "leg", ("Энэ нь хамгийн ойр тал нь урт катет байх магадлал.", "That is the probability that the longer leg is nearest.")), (Q(b, a + b + c), "leg", ("Энэ нь хамгийн ойр тал нь богино катет байх магадлал.", "That is the probability that the shorter leg is nearest."))),
             (f"Гипотенуз $\\sqrt{{{a}^2 + {b}^2}} = {c}$. Гурван талаас тэнцүү $r$ зайд орших цэгийг оройнуудтай холбоход гурвалжин гурван хэсэгт хуваагдана. Хэсэг бүрийн цэгүүдэд өөрийнх нь тал хамгийн ойр. Өндөр нь бүгд $r$ тул талбай нь талын урттай пропорционал: $\\frac{{{c}}}{{{a} + {b} + {c}}} = {rat(v)}$.", f"The hypotenuse is $\\sqrt{{{a}^2 + {b}^2}} = {c}$. Join the vertices to the point that is at the same distance $r$ from all three sides. This cuts the triangle into three parts, and the points of each part are nearest to its own side. All three heights are $r$, so the areas are proportional to the sides: $\\frac{{{c}}}{{{a} + {b} + {c}}} = {rat(v)}$."),
             ("Хоёр талаас тэнцүү зайд орших цэгүүд өнцгийн биссектрис дээр байна.", "Points at equal distances from two sides are on the bisector of the angle."), [f"Eq(sqrt({a}**2+{b}**2), {c})", eq(f"({c}*{S(r)}/2)/(Rational({a}*{b},2))", v)],
             fig=geo_fig({"C": (0, 0), "A": (a, 0), "B": (0, b)}, [seg("C", "A", str(a)), seg("A", "B"), seg("B", "C", str(b)), ang("C", "A", "B", right=True)], height=170))


PARTS = [A, B, C, D, E, I, G, H, Z]
