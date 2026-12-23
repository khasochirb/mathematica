# -*- coding: utf-8 -*-
"""Grade 9 · Inequalities and absolute value.

Skill: solve inequalities of several steps, "and" / "or" pairs, equations and
inequalities with an absolute value, show the answer on a number line, and use
them for limits, tolerances, averages and plans.
What goes wrong: the sign is not turned when dividing by a negative number (or is
turned when subtracting), only the middle of a double inequality is changed, one
of the two cases of an absolute value is lost, |x| > k is written as one interval,
the bars are opened before they stand alone, a whole-number answer is rounded the
wrong way.
Can do it: reads |x - a| as a distance, chooses "and" or "or" from its meaning, and
checks one number inside and one outside the answer.
"""
import math

from bank_kit import WHY, F, P, Part, W, _named, big, br, dec, geo_fig, ineq_line, lin, nline, plane, rat, S, seg, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "inequalities-and-absolute-value", "g9-ia"
TITLE = ("Тэнцэтгэл биш ба абсолют утга", "Inequalities & Absolute Value")
BLURB = ("Олон алхамт ба давхар тэнцэтгэл биш, абсолют утгатай тэгшитгэл ба тэнцэтгэл биш, тоон шулуун, хязгаар ба хүлцлийн бодлого.",
         "Multi-step and compound inequalities, equations and inequalities with absolute value, number lines, limits and tolerances.")
MASTERY = {
    "skill": ("Олон алхамт, давхар, абсолют утгатай тэнцэтгэл бишийг бодож, шийдийг тоон шулуунд дүрсэлж, бодит нөхцөлийг тэнцэтгэл бишээр бичнэ.",
              "Solve multi-step, compound and absolute value inequalities, show the solution on a number line, and write real conditions as inequalities."),
    "mistakes": [
        ("Сөрөг тоонд хуваахдаа тэмдгийг эргүүлэхгүй орхих.", "Not turning the sign when dividing by a negative number."),
        ("Сөрөг тоог хасахдаа ч тэмдгийг эргүүлэх.", "Turning the sign when only adding or subtracting."),
        ("Абсолют утгын хоёр тохиолдлын нэгийг орхих.", "Leaving out one of the two cases of an absolute value."),
        ("$|x| > k$ тэнцэтгэл бишийг нэг завсар болгож бичих.", "Writing $|x| > k$ as one interval."),
        ("Абсолют утгыг ганцааранг нь үлдээхээс өмнө хоёр тохиолдолд салгах.", "Splitting into two cases before the absolute value stands alone."),
        ("Бүхэл хариуг буруу тийш нь тоймлох.", "Rounding a whole-number answer the wrong way."),
    ],
    "canDo": ("$|x - a|$ илэрхийллийг зай гэж уншаад «ба», «эсвэл»-ийн аль нь тохирохыг утгаар нь шийдэж, хариугаа завсрын дотор ба гаднаас нэг нэг тоо авч шалгана.",
              "Reads $|x - a|$ as a distance, decides from the meaning whether “and” or “or” fits, and checks one number inside and one outside the answer."),
}
WHY.update({
    "not-flipped": ("Сөрөг тоонд хуваахад тэмдэг эргэнэ.", "Dividing by a negative number turns the sign around."),
    "flipped-needlessly": ("Энд тэмдэг эргэх шалтгаан байхгүй.", "There is no reason to turn the sign here."),
    "boundary": ("Захын тоо шийдэд орох эсэхийг дахин шалгаарай.", "Check again whether the end number belongs."),
    "wrong-side": ("Шийд нөгөө талд нь байна. Нэг тоо авч шалгаарай.", "The solutions are on the other side. Test one number."),
    "moved-without-sign": ("Гишүүнийг нөгөө талд шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "A term changes its sign when it moves to the other side."),
    "distribute-sign": ("Хаалт нээхэд хоёр дахь гишүүний тэмдэг буруу гарчээ.", "The sign of the second term is wrong after opening the bracket."),
    "multiplied-one-term": ("Бүхэл гишүүнийг ч үржүүлэх ёстой.", "The whole numbers have to be multiplied too."),
    "forgot-to-divide": ("$x$-ийн коэффициентод хуваах үлджээ.", "It still has to be divided by the coefficient of $x$."),
    "one-case-only": ("Абсолют утга хоёр тохиолдолтой. Нөгөөг нь орхижээ.", "An absolute value has two cases. One of them is missing."),
    "and-or-swapped": ("Энэ хоёр нөхцөл «ба» уу, «эсвэл» үү?", "Do the two conditions go with “and” or with “or”?"),
    "sign-lost": ("Тэмдэг алдагдсан байна.", "A sign was lost."),
    "split-before-isolating": ("Эхлээд абсолют утгыг ганцааранг нь үлдээнэ.", "First get the absolute value alone."),
    "only-one-part": ("Давхар тэнцэтгэл бишийн гурван хэсэгт ижил үйлдэл хийнэ.", "The same step is done to all three parts."),
    "partial-answer": ("Энэ бол бодолтын дунд гарсан зүйл. Асуултыг дахин уншаарай.", "That is a halfway result. Read the question again."),
    "one-step-off": ("Нэгээр зөрсөн байна. Захын тоог шалгаарай.", "One out. Check the end number."),
    "wrong-operation": ("Үйлдлээ буруу сонгожээ.", "The wrong operation was used."),
    "negative-absolute": ("Абсолют утга хэзээ ч сөрөг болохгүй.", "An absolute value is never negative."),
    "missed-fixed": ("Тогтмол хэсгийг тооцоогүй байна.", "The fixed part was left out."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Энэ нь энд тохирохгүй.", "That does not fit here."),
})
FLIP = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}
PY = {"<": "<", ">": ">", "\\le": "<=", "\\ge": ">="}
SOFT = {"<": "\\le", ">": "\\ge", "\\le": "<", "\\ge": ">"}
NONE, ALL = ("шийдгүй", "no solution"), ("дурын тоо", "any number")
OP = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "\\le": lambda a, b: a <= b, "\\ge": lambda a, b: a >= b}


def ge(s, v, x="x"):
    return f"${x} {s} {rat(v)}$"


def mid(a, s, t, b, x="x"):
    """a (s) x (t) b as one double inequality."""
    return f"${rat(a)} {s} {x} {t} {rat(b)}$"


def oro(a, s, b, t, x="x"):
    return f"${x} {s} {rat(a)}$ эсвэл ${x} {t} {rat(b)}$", f"${x} {s} {rat(a)}$ or ${x} {t} {rat(b)}$"


def two(*v):
    """Two roots, the larger first, so that a reordering is not a different option."""
    return "$" + ",\\ ".join(f"x = {rat(q)}" for q in sorted({Q(z) for z in v}, reverse=True)) + "$"


def truth(cond, inside, *pts):
    """Checks: cond ({v} for the number) holds exactly where inside(v) does, at each of pts."""
    return [f"Eq({cond.format(v='(' + S(Q(v)) + ')')}, {inside(Q(v))})" for v in pts]


def near(*ends):
    return sorted({Q(e) + d for e in ends for d in (Q(-1, 2), 0, Q(1, 2))})


def back(b, m, x="x"):
    return f"{rat(b)} {'-' if m < 0 else '+'} {'' if abs(m) == 1 else rat(abs(Q(m)))}{x}"


# --- figures ----------------------------------------------------------------
def nl(lo, hi, *pieces):
    """Number line with coloured pieces (a, closed, b, closed); a or b None runs to the arrow."""
    k, r = 10 / (hi - lo), 0.2
    pts, objs, dots = [("up", lo * k, 0.5, "")], [], []
    put = lambda i, x, y=0, label="": pts.append((i, x, y, label))
    line = lambda i, j, **kw: objs.append({"kind": "segment", "from": i, "to": j, **kw})
    opens = sorted({e for a, ca, b, cb in pieces for e, c in ((a, ca), (b, cb)) if e is not None and not c})
    put("L", lo * k), put("R", hi * k)
    prev = "L"
    for n, e in enumerate(opens):
        put(f"gl{e}", e * k - r), put(f"gr{e}", e * k + r)
        objs.append({"kind": "ray", "from": f"gl{e}", "to": "L"}) if n == 0 else line(prev, f"gl{e}")
        prev = f"gr{e}"
    objs.append({"kind": "ray", "from": prev, "to": "R"} if opens else {"kind": "line", "from": "L", "to": "R"})
    for n in range(lo, hi + 1):
        if n in opens:
            continue
        put(f"a{n}", n * k, -0.16), put(f"b{n}", n * k, 0.16), put(f"c{n}", n * k - 0.1), put(f"d{n}", n * k + 0.1)
        line(f"a{n}", f"b{n}"), line(f"c{n}", f"d{n}", label=str(n).replace("-", "−"))
    for n, (a, ca, b, cb) in enumerate(pieces):
        for i, e, c, side in (("s", a, ca, "gr"), ("e", b, cb, "gl")):
            if e is not None and c:
                put(f"{i}{n}", e * k), put(f"dot{i}{n}", e * k, 0, " "), dots.append(f"dot{i}{n}")
        f = f"s{n}" if ca else f"gr{a}"
        t = f"e{n}" if cb else f"gl{b}"
        objs.append({"kind": "ray", "from": t, "to": "L", "color": "accent"} if a is None else {"kind": "ray", "from": f, "to": "R", "color": "accent"} if b is None else {"kind": "segment", "from": f, "to": t, "color": "accent"})
    for e in opens:
        for i in range(16):
            w = 2 * math.pi * (i - 0.5) / 16 - math.pi / 2
            put(f"o{e}_{i}", e * k + r * math.cos(w), r * math.sin(w))
        for i in range(16):
            line(f"o{e}_{i}", f"o{e}_{(i+1) % 16}", **({"label": str(e).replace("-", "−")} if i == 0 else {}))
    used = {o[z] for o in objs for z in ("from", "to")} | {"up", *dots}
    pts = [p for p in pts if p[0] in used]
    return _named(pts, objs, [p[0] for p in pts if p[0] not in dots], 120)


def vee(a, c, lo, hi, m=1):
    """The points of y = m|x - a| + c from x = lo to x = hi."""
    return [(lo, m * abs(lo - a) + c), (a, c), (hi, m * abs(hi - a) + c)]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Олон алхамт тэнцэтгэл биш", "Multi-step inequalities"),
         ("Тэгшитгэл шиг бодно. Сөрөг тоогоор үржүүлэх, хуваахад л тэмдэг эргэнэ.", "Work as with an equation. The sign turns only when multiplying or dividing by a negative number."),
         ("Хоёр талдаа хувьсагч, хаалт, бутархайтай тэнцэтгэл бишийг бодох.", "Solve inequalities with the variable on both sides, brackets and fractions."),
         ("Шийдийн нэг тоог анхны тэнцэтгэл бишид орлуулж шалгана.", "Put one number from the answer into the original inequality to check."))


def _solve(a, b, s, c, d):
    e = Q(d - b, a - c)
    return e, (s if a > c else FLIP[s])


@A.kind("direct", 1, [(2, 7, "<", 5, -8), (3, -4, "\\ge", 7, 12), (-2, 9, ">", 3, -6)])
def _(a, b, s, c, d):
    e, r = _solve(a, b, s, c, d)
    k = a - c
    return P(f"${lin(a, b)} {s} {lin(c, d)}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${lin(a, b)} {s} {lin(c, d)}$.", ge(r, e),
             [(ge(FLIP[r], e), "not-flipped"), (ge(r, -e), "sign-lost"), (ge(SOFT[r], e), "boundary"), (ge(r, Q(d + b, k)), "moved-without-sign")],
             (f"${lin(k, 0)} {s} {d - b}$. ${k}$ сөрөг тул хуваахад тэмдэг эргэнэ: $x {r} {rat(e)}$.", f"${lin(k, 0)} {s} {d - b}$. ${k}$ is negative, so the sign turns when we divide: $x {r} {rat(e)}$."),
             ("$x$-тэй гишүүдийг нэг талд цуглуулаарай.", "Collect the $x$ terms on one side."), truth(f"{a}*{{v}} + ({b}) {PY[s]} {c}*{{v}} + ({d})", lambda v: OP[r](v, e), *near(e)))


@A.kind("direct", 2, [(10, 3, 2, "\\le", 1), (4, 2, 5, ">", 5), (-3, 4, 1, "<", -9)])
def _(n, k, b, s, m):
    e, r = _solve(-k, n + k * b, s, m, 0)
    t = f"{n} - {k}(x - {b}) {s} {lin(m, 0)}"
    ch = -k - m
    turn = ("тэмдэг эргэнэ", "the sign turns") if ch < 0 else ("тэмдэг хэвээр", "the sign stays")
    return P(f"${t}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${t}$.", ge(r, e),
             [(ge(FLIP[r], e), "not-flipped" if ch < 0 else "flipped-needlessly"), (ge(r, Q(n - k * b, k + m)), "distribute-sign"), (ge(SOFT[r], e), "boundary"), (ge(r, -e), "sign-lost")],
             (f"${n} - {k}x + {k*b} {s} {lin(m, 0)}$, ${lin(ch, 0)} {s} {-(n + k*b)}$, {turn[0]}: $x {r} {rat(e)}$.", f"${n} - {k}x + {k*b} {s} {lin(m, 0)}$, ${lin(ch, 0)} {s} {-(n + k*b)}$, {turn[1]}: $x {r} {rat(e)}$."),
             (f"$-{k}$ нь хаалтын хоёр гишүүнийг хоёуланг нь үржүүлнэ.", f"$-{k}$ multiplies both terms in the bracket."), truth(f"{n} - {k}*({{v}} - {b}) {PY[s]} {m}*{{v}}", lambda v: OP[r](v, e), *near(e)))


@A.kind("direct", 2, [(2, 1, 3, "<", 2), (4, -2, 3, "\\ge", -3), (6, 3, 4, ">", 1)])
def _(p, n, q, s, d):
    # x/p + n (s) x/q + d
    L = math.lcm(p, q)
    u, v_ = L // p, L // q
    e, r = _solve(Q(1, p), n, s, Q(1, q), d)
    w, _r = _solve(u, n, s, v_, d)
    t = f"{F('x', p)} {sg(n)} {s} {F('x', q)} {sg(d)}"
    return P(f"${t}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${t}$.", ge(r, e),
             [(ge(r, w), "multiplied-one-term"), (ge(FLIP[r], e), "not-flipped" if u < v_ else "flipped-needlessly"), (ge(r, -e), "sign-lost"), (ge(SOFT[r], e), "boundary")],
             (f"{W(L, 'ins')} үржүүлнэ: ${lin(u, n*L)} {s} {lin(v_, d*L)}$. Эндээс $x {r} {rat(e)}$.", f"Multiply by ${L}$: ${lin(u, n*L)} {s} {lin(v_, d*L)}$. This gives $x {r} {rat(e)}$."),
             (f"Хоёр талыг {W(L, 'ins')} үржүүлж бутархайг арилгаарай.", f"Multiply both sides by ${L}$ to clear the fractions."), truth(f"{{v}}/{p} + ({n}) {PY[s]} {{v}}/{q} + ({d})", lambda v: OP[r](v, e), *near(e)))


@A.kind("figure", 2, [(3, "\\le", 7, -2), (-2, "<", 5, 1), (-4, "\\ge", -9, 3)])
def _(a, s, d, e):
    # ax + k (s) d has the drawn solution
    k = d - a * e
    r = s if a > 0 else FLIP[s]
    kk = lambda v: f"$k = {v}$"
    return P(f"Тоон шулуунд ${lin(a, 0)} + k {s} {d}$ тэнцэтгэл бишийн шийдийг дүрсэлжээ. $k$-г олоорой.", f"The number line shows the solution of ${lin(a, 0)} + k {s} {d}$. Find $k$.", kk(k),
             [(kk(d + a * e), "moved-without-sign"), (kk(-k), "sign-lost"), (kk(a * e), "partial-answer"), (kk(d - e), "wrong-operation")],
             (f"Захын тоо $x = {e}$ үед хоёр тал тэнцүү: ${a} \\cdot {br(e)} + k = {d}$, $k = {k}$.", f"At the end number $x = {e}$ the two sides are equal: ${a} \\cdot {br(e)} + k = {d}$, so $k = {k}$."),
             ("Захын тоонд хоёр тал ямар байх вэ?", "What is true of the two sides at the end number?"), truth(f"{a}*{{v}} + ({k}) {PY[s]} {d}", lambda v: OP[r](v, e), *near(e)), fig=ineq_line(e, r, e - 5, e + 5))


@A.kind("figure", 2, [(2, -3, -1, 3, ">"), (-1, -2, 1, 2, "\\ge"), (1, 2, 3, 4, "<")])
def _(a, b, c, d, s):
    e, r = _solve(a, b, s, c, d)
    ab = {">": ("дээгүүр байх", "above"), "<": ("доогуур байх", "below"), "\\ge": ("дээгүүр байх эсвэл түүнтэй огтлолцох", "above or level with")}[s]
    y = a * e + b
    return P(f"$a$ шулуун $b$ шулуунаас {ab[0]} бүх $x$-ийг зургаас олж, тэнцэтгэл бишээр бичээрэй.", f"Use the graph to find every $x$ where line $a$ is {ab[1]} line $b$. Write an inequality.", ge(r, e),
             [(ge(FLIP[r], e), "wrong-side"), (ge(r, y) if y != e else ge(r, -e), "wrong-reason", ("Огтлолцлын цэгийн $x$ координат хэрэгтэй.", "It is the $x$ coordinate of the crossing point that matters.")), (ge(SOFT[r], e), "boundary"), (ge(FLIP[r], y), "wrong-side")],
             (f"Шулуунууд $x = {e}$ үед огтлолцоно. $x {r} {e}$ үед нөхцөл биелнэ.", f"The lines cross at $x = {e}$. The condition holds for $x {r} {e}$."),
             ("Огтлолцлын цэгийн аль талд $a$ шулуун доогуур байна вэ?", "On which side of the crossing point is line $a$ lower?") if s == "<" else ("Огтлолцлын цэгийн аль талд $a$ шулуун дээгүүр байна вэ?", "On which side of the crossing point is line $a$ higher?"), truth(f"{a}*{{v}} + ({b}) {PY[s]} {c}*{{v}} + ({d})", lambda v: OP[r](v, e), *near(e)), fig=plane(lines=[(a, b, "a"), (c, d, "b")]))


@A.kind("explain", 2, [(2, 3, ">", 2, 1), (3, 1, "<", 3, -5), (5, 0, "<", 2, 0)])
def _(k, b, s, c, d):
    if b == 0:
        t = f"{k}x {s} {c}x"
        good, w = ge("<", 0), [(NONE, "wrong-reason", ("Сөрөг тоогоор шалгаж үзээрэй.", "Try a negative number.")), (ALL, "wrong-reason", ("$x = 1$ утгаар шалгаж үзээрэй.", "Try $x = 1$.")), (ge(">", 0), "wrong-side")]
        ex = (f"${k-c}x {s} 0$, $x {s} 0$. Сөрөг тоог ${k}$ дахин авсан нь ${c}$ дахин авснаас бага.", f"${k-c}x {s} 0$, $x {s} 0$. For a negative number, ${k}$ times it is less than ${c}$ times it.")
        ck = truth(f"{k}*{{v}} {PY[s]} {c}*{{v}}", lambda v: v < 0, -2, 0, 2)
    else:
        t = f"{k}(x + {b}) {s} {lin(c, d)}"
        yes = OP[s](k * b, d)
        good = ALL if yes else NONE
        w = [(NONE if yes else ALL, "wrong-reason", ("$x = 0$ утгаар шалгаж үзээрэй.", "Try $x = 0$.")), (ge(s, 0), "wrong-reason", ("$x$ алга болсон нь $x$ тэг гэсэн үг биш.", "The $x$ disappearing does not mean that $x$ is zero.")), (ge(s, d - k * b), "wrong-reason", ("Энэ тоо $x$-ийн зах биш.", "This number is not an end for $x$."))]
        ex = (f"${lin(k, k*b)} {s} {lin(c, d)}$. ${k}x$ хасахад ${k*b} {s} {d}$ үлдэнэ. Энэ нь {'үргэлж үнэн' if yes else 'худал'}.", f"${lin(k, k*b)} {s} {lin(c, d)}$. Taking away ${k}x$ leaves ${k*b} {s} {d}$, which is {'always true' if yes else 'false'}.")
        ck = truth(f"{k}*({{v}} + {b}) {PY[s]} {c}*{{v}} + ({d})", lambda v: yes, -10, 0, 10)
    return P(f"$x$-ийн ямар утгууд ${t}$ тэнцэтгэл бишийг хангах вэ?", f"Which values of $x$ satisfy ${t}$?", good, w, ex, ("$x$-тэй гишүүдийг нэг талд цуглуулахад юу үлдэх вэ?", "What is left when the $x$ terms are collected?"), ck)


@A.kind("multi-step", 2, [(7, -3, "<", 3, 15, "max"), (2, 5, "<", 6, -9, "min"), (-3, 20, "\\ge", 2, 3, "max")])
def _(a, b, s, c, d, w):
    e, r = _solve(a, b, s, c, d)
    n = (math.ceil(e) - 1 if r == "<" else math.floor(e)) if w == "max" else (math.floor(e) + 1 if r == ">" else math.ceil(e))
    up = 1 if w == "max" else -1
    q = ("Хамгийн их", "greatest") if w == "max" else ("Хамгийн бага", "smallest")
    N = lambda v: f"${v}$"
    return P(f"${lin(a, b)} {s} {lin(c, d)}$ тэнцэтгэл бишийн {q[0].lower()} бүхэл шийдийг олоорой.", f"Find the {q[1]} integer solution of ${lin(a, b)} {s} {lin(c, d)}$.", N(n),
             [(N(n + up), "one-step-off", ("Энэ тоог анхны тэнцэтгэл бишид орлуулж үзээрэй.", "Put this number into the original inequality.")), (N(n - up), "one-step-off", ("Арай ойр шийд бий.", "There is a solution closer to the end.")), (f"${rat(e)}$" if e.q != 1 else N(-n), "partial-answer", ("Энэ бол зах. Бүхэл шийдийг асуусан.", "That is the end. An integer solution was asked for.") if e.q != 1 else ("Тэмдгийг шалгаарай.", "Check the sign.")), (N(-n), "sign-lost")],
             (f"$x {r} {rat(e)}$. Үүнийг хангах {q[0].lower()} бүхэл тоо нь ${n}$.", f"$x {r} {rat(e)}$. The {q[1]} integer that fits is ${n}$."), ("Захын тоо өөрөө шийд мөн үү?", "Is the end number itself a solution?"),
             truth(f"{a}*{{v}} + ({b}) {PY[s]} {c}*{{v}} + ({d})", lambda v: v == n or v == n - up, n, n + up, n - up))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бүтэн бодох шаардлагагүй. Асуусан алхмыг л бичнэ.", "No full solution is needed. Write only the step asked for."),
         ("Зайг абсолют утгаар бичих, абсолют утгыг задлах, ганцааранг нь үлдээх.", "Write a distance with an absolute value, open the bars, and get them alone."),
         ("$|x - a|$ нь $x$ ба $a$ хоёрын хоорондох зай.", "$|x - a|$ is the distance between $x$ and $a$."))


@B.kind("stripped-drill", 1, [(7, 3, "\\le"), (-2, 5, ">"), (4, 6, "=")])
def _(a, k, s):
    mn, en = {"\\le": ("хамгийн ихдээ ${k}$", "at most ${k}$"), ">": ("${k}$-аас их", "more than ${k}$"), "=": ("яг ${k}$", "exactly ${k}$")}[s]
    mn, en = mn.replace("{k}", str(k)), en.replace("{k}", str(k))
    f = lambda q, t, v: f"$|{lin(1, q)}| {t} {v}$"
    oth = {"\\le": "<", ">": "<", "=": "\\le"}[s]
    return P(f"Тоон шулуун дээр $x$ ба ${a}$ хоёрын хоорондох зай {mn}. Үүнийг абсолют утга ашиглан бичээрэй.".replace("$5$-аас", W(5, "abl")), f"On the number line the distance between $x$ and ${a}$ is {en}. Write this using an absolute value.", f(-a, s, k),
             [(f(a, s, k), "sign-lost", ("Тэгээс биш, өгсөн тооноос зайг хэмжинэ. Тэмдгийг шалгаарай.", "The distance is measured from the given number. Check the sign.")), (f(-a, oth, k), "wrong-reason", ("Зайн тухай үгийг дахин уншаарай.", "Read again what is said about the distance.")), (f(-k, s, a) if a > 0 else f(-k, s, -a), "wrong-reason", ("Зай ба цэгийг сольжээ.", "The distance and the point are swapped."))],
             (f"Зай нь $|x - {br(a)}|$, өөрөөр хэлбэл $|{lin(1, -a)}|$." if a < 0 else f"Зай нь $|{lin(1, -a)}|$.", f"The distance is $|x - {br(a)}|$, that is $|{lin(1, -a)}|$." if a < 0 else f"The distance is $|{lin(1, -a)}|$."),
             ("Хоёр тооны хоорондох зайг хасах үйлдлээр олно.", "The distance between two numbers comes from subtracting."), truth(f"Abs({{v}} - ({a})) {'==' if s == '=' else PY[s]} {k}" if s != "=" else f"Eq(Abs({{v}} - ({a})), {k})", lambda v: abs(v - a) == k if s == "=" else OP[s](abs(v - a), k), a, a + k, a - k, a + k + 1))


@B.kind("stripped-drill", 2, [(-2, -6, "\\le", "<", 8), (-3, -12, "<", "\\le", 9), (-5, -10, "<", "<", 20)])
def _(m, a, s, t, b):
    lo, hi = Q(b, m), Q(a, m)
    good = mid(lo, t, s, hi)
    return P(f"${a} {s} {lin(m, 0)} {t} {b}$ давхар тэнцэтгэл бишийг {W(m, 'dat')} хувааж, бага тоог зүүн талд нь бичээрэй.", f"Divide the double inequality ${a} {s} {lin(m, 0)} {t} {b}$ by ${m}$ and write the smaller number on the left.", good,
             [(mid(hi * -1, s, t, -lo), "sign-lost"), (mid(lo, s, t, hi) if s != t else mid(lo, SOFT[s], SOFT[t], hi), "boundary", ("Захын тоо бүр өөрийн тэмдгээ авч явна.", "Each end number keeps its own sign.")), (mid(lo, t, s, -hi) if lo < -hi else mid(-hi, t, s, -lo), "only-one-part"), (mid(lo, t, s, hi * -m), "only-one-part")],
             (f"Хоёр тэмдэг хоёулаа эргэнэ: ${rat(hi)} {FLIP[s]} x {FLIP[t]} {rat(lo)}$, өөрөөр хэлбэл {good}.", f"Both signs turn: ${rat(hi)} {FLIP[s]} x {FLIP[t]} {rat(lo)}$, that is {good}."), ("Сөрөг тоонд хуваахад хоёр тэмдэг яах вэ?", "What happens to both signs?"),
             truth(f"And({a} {PY[s]} {m}*{{v}}, {m}*{{v}} {PY[t]} {b})", lambda v: OP[t](lo, v) and OP[s](v, hi), *near(lo, hi)))


@B.kind("stripped-drill", 1, [(2, -1, "<", 5), (1, 3, "\\ge", 4), (3, 2, "=", 7)])
def _(a, b, s, k):
    e = lin(a, b)
    if s == "<":
        g = f"$-{k} < {e} < {k}$"
        w = [((f"${e} < -{k}$ эсвэл ${e} > {k}$", f"${e} < -{k}$ or ${e} > {k}$"), "and-or-swapped"), (f"${e} < {k}$", "one-case-only"), (f"$0 < {e} < {k}$", "one-case-only"), (f"$-{k} < {lin(a, 0)} < {k}$", "partial-answer")]
        ex = (f"Тэгээс ${k}$ нэгжээс бага зайд: {g}.", f"Less than ${k}$ units from zero: {g}.")
    elif s == "=":
        g = (f"${e} = {k}$ эсвэл ${e} = -{k}$", f"${e} = {k}$ or ${e} = -{k}$")
        w = [(f"${e} = {k}$", "one-case-only"), (f"$-{k} < {e} < {k}$", "wrong-reason", ("Зай яг өгсөн тоотой тэнцүү.", "The distance is exactly the given number.")), ((f"${e} = {k}$ эсвэл ${lin(a, -b)} = {k}$", f"${e} = {k}$ or ${lin(a, -b)} = {k}$"), "sign-lost")]
        ex = (f"Тэгээс яг ${k}$ нэгж зайд хоёр тоо байна: ${k}$ ба $-{k}$.", f"Two numbers are exactly ${k}$ units from zero: ${k}$ and $-{k}$.")
    else:
        g = (f"${e} \\le -{k}$ эсвэл ${e} \\ge {k}$", f"${e} \\le -{k}$ or ${e} \\ge {k}$")
        w = [(f"$-{k} \\le {e} \\le {k}$", "and-or-swapped"), (f"${e} \\ge {k}$", "one-case-only"), ((f"${e} \\ge -{k}$ эсвэл ${e} \\ge {k}$", f"${e} \\ge -{k}$ or ${e} \\ge {k}$"), "not-flipped", ("Сөрөг талын тэмдэг эргэх ёстой.", "The sign on the negative side has to turn."))]
        ex = (f"Тэгээс ${k}$ нэгж буюу түүнээс хол тоонууд хоёр талд байна.", f"The numbers ${k}$ units or more from zero lie on two sides.")
    q = "тэгшитгэлийг" if s == "=" else "тэнцэтгэл бишийг"
    lo, hi = Q(-k - b, a), Q(k - b, a)
    c = {"<": f"And(-{k} < {a}*{{v}} + ({b}), {a}*{{v}} + ({b}) < {k})", "\\ge": f"Or({a}*{{v}} + ({b}) <= -{k}, {a}*{{v}} + ({b}) >= {k})", "=": f"Or(Eq({a}*{{v}} + ({b}), {k}), Eq({a}*{{v}} + ({b}), -{k}))"}[s]
    return P(f"$|{e}| {s} {k}$ {q} абсолют утгын тэмдэггүйгээр бичээрэй. Бодох шаардлагагүй.", f"Write $|{e}| {s} {k}$ without the absolute value bars. Do not solve it.", g, w, ex, ("Дотор нь байгаа илэрхийлэл тэгээс ямар зайд байна вэ?", "How far from zero is the expression inside?"),
             truth(c, lambda v: abs(a * v + b) == k if s == "=" else OP[s](abs(a * v + b), k), *near(lo, hi)))


@B.kind("stripped-drill", 2, [(3, 2, -5, "\\le", 7), (-2, -1, 9, ">", 1), (4, 5, 3, "=", 15)])
def _(a, b, c, s, d):
    k = Q(d - c, a)
    r = s if a > 0 or s == "=" else FLIP[s]
    m = f"|{lin(1, b)}|"
    t = (f"{a}{m} {sg(c)}" if a > 0 else f"{c} - {-a}{m}") + f" {s} {d}"
    q = "тэгшитгэлээс" if s == "=" else "тэнцэтгэл бишээс"
    g = lambda r_, v: f"${m} {r_} {rat(v)}$"
    return P(f"${t}$ {q} ${m}$-г ганцааранг нь зүүн талд үлдээж бичээрэй. Цааш бодох шаардлагагүй.", f"Rewrite ${t}$ with ${m}$ alone on the left. Do not solve any further.", g(r, k),
             [(g(FLIP[r], k), "not-flipped" if a < 0 else "flipped-needlessly") if s != "=" else (g(r, d - c), "forgot-to-divide", ("Абсолют утгын өмнөх тоонд хуваах үлджээ.", "It still has to be divided by the number in front of the bars.")), (g(r, Q(d + c, a)), "moved-without-sign"), (g(r, d - c) if a > 0 else g(r, c - d), "forgot-to-divide", ("Абсолют утгын өмнөх тоонд хуваах үлджээ.", "It still has to be divided by the number in front of the bars.")), (g(r, k + 1), "arith")],
             (f"${a}{m} {s} {d - c}$, {W(a, 'dat')} хуваахад {g(r, k)}.", f"${a}{m} {s} {d - c}$, and dividing by ${a}$ gives {g(r, k)}."), ("Нэмэгдсэн тоог эхлээд, дараа нь үржигдсэн тоог арилгаарай.", "Remove the added number first, then the multiplier."),
             truth(f"{a}*Abs({{v}} + ({b})) + ({c}) {PY[s]} {d}", lambda v: OP[r](abs(v + b), k), *near(-b + k, -b - k)) if s != "=" else [f"Eq({a}*{S(k)} + ({c}), {d})"])


@B.kind("figure", 1, [(-4, 3), (-7, -2), (2, -6)])
def _(a, b):
    v = abs(a - b)
    lo, hi = min(a, b, 0) - 1, max(a, b, 0) + 2
    n = lambda q: f"${q}$"
    return P("Тоон шулуунд A ба B цэгүүд $a$ ба $b$ тоог дүрсэлнэ. $|a - b|$-г олоорой.", "On the number line the points A and B stand for the numbers $a$ and $b$. Find $|a - b|$.", n(v),
             [(n(-v), "negative-absolute"), (n(abs(a + b)), "wrong-operation", ("Тоонуудыг нэмсэн байна.", "The numbers were added.")), (n(v + 1), "one-step-off", ("Зурааснуудыг биш, хоорондох алхмыг тоолно.", "Count the steps, not the marks.")), (n(v - 1), "one-step-off")],
             (f"$|{a} - {br(b)}| = {v}$. Энэ нь хоёр цэгийн хоорондох зай.", f"$|{a} - {br(b)}| = {v}$. It is the distance between the two points."), ("A-аас B хүртэл хэдэн нэгж вэ?", "How many units is it from A to B?"), [f"Eq(Abs({a} - ({b})), {v})"], fig=nline(lo, hi, 1, [("A", a), ("B", b)]))


@B.kind("stripped-drill", 1, [((-6, -3, 0, 4, 5), 1, "<", 4), ((-7, -5, -1, 2, 3), -2, "\\ge", 3), ((-4, -1, 2, 5, 9), 3, "\\le", 4)])
def _(xs, a, s, k):
    g = [x for x in xs if OP[s](abs(x - a), k)]
    L = lambda v: "$" + ",\\ ".join(map(str, v)) + "$"
    soft = [x for x in xs if OP[SOFT[s]](abs(x - a), k)]
    ws = [([x for x in xs if x not in g], "wrong-side"), (soft, "boundary"), ([x for x in xs if OP[s](x - a, k)], "one-case-only"), ([x for x in xs if OP[s](abs(x), k)], "wrong-reason", ("Тэгээс биш, өөр цэгээс зайг хэмжинэ.", "The distance is not measured from zero.")), (g[:-1], "one-case-only"), (g[1:], "one-case-only")]
    m = f"|{lin(1, -a)}|"
    return P(f"{L(xs)} тоонуудаас ${m} {s} {k}$ тэнцэтгэл бишийг хангах бүх тоог бичээрэй.", f"From the numbers {L(xs)} write all those that satisfy ${m} {s} {k}$.", L(g), [(L(w[0]), *w[1:]) for w in ws if w[0]],
             (f"${m}$ утгууд дарааллаараа: {L([abs(x - a) for x in xs])}.", f"The values of ${m}$ in order are {L([abs(x - a) for x in xs])}."), ("Тоо бүрийг орлуулж абсолют утгыг нь олоорой.", "Substitute each number and find the absolute value."), truth(f"Abs({{v}} - ({a})) {PY[s]} {k}", lambda v: v in g, *xs))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Давхар тэнцэтгэл биш: «ба», «эсвэл»", "Compound inequalities: and, or"),
         ("«Ба» бол хоёр нөхцөл зэрэг, «эсвэл» бол ядаж нэг нь биелнэ.", "“And” means both conditions hold, “or” means at least one does."),
         ("Давхар тэнцэтгэл бишийг бодож, тоон шулуунаас уншиж, бичих.", "Solve compound inequalities and read and write them from a number line."),
         ("Гурван хэсэгт зэрэг ижил үйлдэл хийнэ. «Эсвэл»-ийн хоёр хэсгийг тусад нь бодно.", "Do the same to all three parts. Solve the two halves of an “or” separately."))


@C.kind("direct", 1, [(-7, "<", 2, -3, "\\le", 5), (1, "\\le", 3, 7, "<", 19), (-4, "<", 5, 6, "<", 16)])
def _(a, s, m, b, t, d):
    lo, hi = Q(a - b, m), Q(d - b, m)
    e = f"{a} {s} {lin(m, b)} {t} {d}"
    return P(f"${e}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${e}$.", mid(lo, s, t, hi),
             [(mid(Q(a, m), s, t, hi) if Q(a, m) < hi else mid(lo, s, t, Q(d, m)), "only-one-part"), (mid(lo, SOFT[s], SOFT[t], hi), "boundary"), (mid(lo, s, t, d - b), "only-one-part", ("Баруун хэсгийг хуваагаагүй байна.", "The right part was not divided.")), (mid(Q(a + b, m), s, t, Q(d + b, m)), "moved-without-sign")],
             (f"Гурван {'хэсгээс' if b > 0 else 'хэсэгт'} ${abs(b)}$ {'хасаад' if b > 0 else 'нэмээд'} {W(m, 'dat')} хуваана: ${a - b} {s} {lin(m, 0)} {t} {d - b}$, {mid(lo, s, t, hi)}.", f"{'Subtract' if b > 0 else 'Add'} ${abs(b)}$ {'from' if b > 0 else 'to'} all three parts and divide by ${m}$: ${a - b} {s} {lin(m, 0)} {t} {d - b}$, {mid(lo, s, t, hi)}."),
             ("Дунд хэсэгт $x$ ганцаараа үлдэх ёстой.", "$x$ has to be left alone in the middle."), truth(f"And({a} {PY[s]} {m}*{{v}} + ({b}), {m}*{{v}} + ({b}) {PY[t]} {d})", lambda v: OP[s](lo, v) and OP[t](v, hi), *near(lo, hi)))


@C.kind("direct", 2, [(-3, "<", 5, 2, "\\le", 9), (-1, "\\le", 8, 3, "<", 14), (2, "<", 4, 1, "<", 7)])
def _(a, s, n, m, t, d):
    lo, hi = Q(n - d, m), Q(n - a, m)
    e = f"{a} {s} {back(n, -m)} {t} {d}"
    return P(f"${e}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${e}$.", mid(lo, t, s, hi),
             [(mid(-hi, s, t, -lo), "sign-lost"), (mid(lo, s, t, hi) if s != t else mid(lo, SOFT[s], SOFT[t], hi), "boundary", ("Захын тоо бүр өөрийн тэмдгээ авч явна.", "Each end number keeps its own sign.")), (mid(lo, t, s, n - a) if m > 1 else mid(lo, t, s, -a), "only-one-part"), (mid(Q(a + n, m), t, s, Q(d + n, m)), "moved-without-sign")],
             (f"${a - n} {s} {lin(-m, 0)} {t} {d - n}$. {W(-m, 'dat')} хуваахад хоёр тэмдэг эргэнэ: {mid(lo, t, s, hi)}.", f"${a - n} {s} {lin(-m, 0)} {t} {d - n}$. Dividing by $-{m}$ turns both signs: {mid(lo, t, s, hi)}."),
             ("Сөрөг тоонд хуваасны дараа бага тоог зүүн талд нь бичээрэй.", "After dividing by a negative number, write the smaller number on the left."), truth(f"And({a} {PY[s]} {n} - {m}*{{v}}, {n} - {m}*{{v}} {PY[t]} {d})", lambda v: OP[t](lo, v) and OP[s](v, hi), *near(lo, hi)))


@C.kind("direct", 2, [(2, 5, "<", 1, 3, -4, "\\ge", 5), (1, -6, "\\le", -9, -2, 3, "<", -5), (4, 1, "<", -11, 1, 7, ">", 9)])
def _(a, b, s, c, p, q, t, r):
    x1, x2 = Q(c - b, a), Q(r - q, p)
    t2 = t if p > 0 else FLIP[t]
    l1, l2 = f"{lin(a, b)} {s} {c}", (f"{lin(p, q)} {t} {r}" if p > 0 else f"{back(q, p)} {t} {r}")
    assert x1 < x2
    j = (f"${l1}$ эсвэл ${l2}$", f"${l1}$ or ${l2}$")
    return P(f"{j[0]} нөхцөлийг хангах бүх $x$-ийг олоорой.", f"Find every $x$ for which {j[1]}.", oro(x1, s, x2, t2),
             [(mid(x1, "\\le" if s == "<" else "<", "<" if t2 == "\\ge" else "\\le", x2), "and-or-swapped"), (oro(x1, SOFT[s], x2, SOFT[t2]), "boundary"), (ge(t2, x2), "partial-answer", ("«Эсвэл» гэсэн тул нөгөө хэсэг нь ч шийд болно.", "The word “or” means the other part gives solutions too.")), (oro(-x2, s, -x1, t2), "sign-lost")],
             (f"Эхнийх нь {ge(s, x1)}, хоёр дахь нь {ge(t2, x2)}. «Эсвэл» тул хоёуланг нь авна.", f"The first gives {ge(s, x1)} and the second {ge(t2, x2)}. The word “or” keeps both."), ("Хоёр хэсгийг тус тусад нь бодоорой.", "Solve the two parts separately."),
             truth(f"Or({a}*{{v}} + ({b}) {PY[s]} {c}, {p}*{{v}} + ({q}) {PY[t]} {r})", lambda v: OP[s](v, x1) or OP[t2](v, x2), *near(x1, x2)))


@C.kind("figure", 1, [("in", -3, "<", "\\le", 4), ("out", -2, "\\le", ">", 3), ("in", -5, "\\le", "<", -1)])
def _(k, a, s, t, b):
    lo, hi = (-6, 6)
    if k == "in":
        f = nl(lo, hi, (a, s == "\\le", b, t == "\\le"))
        g = mid(a, s, t, b)
        w = [(mid(a, SOFT[s], SOFT[t], b), "boundary"), (oro(a, "<", b, ">"), "and-or-swapped"), (mid(-b, t, s, -a), "sign-lost"), (ge(FLIP[s], a), "one-case-only", ("Нөгөө захыг нь ч бичих ёстой.", "The other end has to be written too."))]
        ck = [f"And({a} {PY[s]} {S(Q(a+b, 2))}, {S(Q(a+b, 2))} {PY[t]} {b})", f"Eq({a} {PY[s]} {a}, {s == chr(92) + 'le'})"]
        ex = (f"Захууд нь ${a}$ ба ${b}$. Битүү цэг шийдэд орно, онгорхой нь орохгүй.", f"The ends are ${a}$ and ${b}$. A filled end belongs, an open one does not.")
    else:
        f = nl(lo, hi, (None, False, a, s == "\\le"), (b, t == "\\ge", None, False))
        g = oro(a, s, b, t)
        w = [(mid(a, "<", "\\le", b), "and-or-swapped"), (oro(a, SOFT[s], b, SOFT[t]), "boundary"), (ge(t, b), "one-case-only", ("Зүүн талын хэсгийг орхижээ.", "The left part is missing.")), (oro(-b, s, -a, t), "sign-lost")]
        ck = [f"Or({a-1} {PY[s]} {a}, {a-1} {PY[t]} {b})", f"Eq(Or({a} {PY[s]} {a}, {a} {PY[t]} {b}), {s == chr(92) + 'le'})", f"Eq(Or({b} {PY[s]} {a}, {b} {PY[t]} {b}), {t == chr(92) + 'ge'})"]
        ex = (f"Хоёр тусдаа хэсэг тул «эсвэл». ${a}$ битүү тул орно, ${b}$ онгорхой тул орохгүй.", f"There are two separate parts, so we use “or”. ${a}$ is filled and belongs, ${b}$ is open and does not.")
    return P("Тоон шулуунд будсан бүх $x$-ийг тэнцэтгэл бишээр бичээрэй.", "Write an inequality for all the $x$ coloured on the number line.", g, w, ex, ("Захын цэгүүд битүү юу, онгорхой юу?", "Are the end points filled or open?"), ck, fig=f)


@C.kind("explain", 2, [("and", "<", 2, ">", 5), ("or", ">", -1, "<", 4), ("and", "\\ge", 3, "\\le", 3)])
def _(j, s, a, t, b):
    J = ("ба", "and") if j == "and" else ("эсвэл", "or")
    e = (f"$x {s} {a}$ {J[0]} $x {t} {b}$", f"$x {s} {a}$ {J[1]} $x {t} {b}$")
    in_ = [v for v in range(-9, 10) if (all if j == "and" else any)((OP[s](v, a), OP[t](v, b)))]
    if not in_:
        g, w = NONE, [(ALL, "and-or-swapped"), (mid(a, "<", "<", b), "wrong-side", ("Энэ завсрын тоонууд аль ч нөхцөлийг хангахгүй.", "The numbers in this interval satisfy neither condition.")), (oro(a, s, b, t), "and-or-swapped")]
        ex = (f"${a}$-оос бага, мөн ${b}$-аас их тоо байхгүй.".replace(f"${a}$-оос", W(a, "abl")).replace(f"${b}$-аас", W(b, "abl")), f"No number is less than ${a}$ and more than ${b}$ at once.")
    elif len(in_) == 1:
        g, w = f"$x = {a}$", [(NONE, "boundary", ("Захын тоо хоёр нөхцөлийг зэрэг хангаж байна.", "The end number satisfies both conditions.")), (ALL, "and-or-swapped"), (ge(s, a), "partial-answer", ("Энэ нь зөвхөн нэг нөхцөл.", "That is only one of the conditions."))]
        ex = (f"${a}$ хоёр нөхцөлийг зэрэг хангана. Өөр ямар ч тоо нэгийг нь зөрчинө.", f"${a}$ satisfies both conditions. Every other number breaks one of them.")
    else:
        g, w = ALL, [(mid(a, "<", "<", b), "and-or-swapped"), (NONE, "wrong-reason", ("$x = 0$ утгаар шалгаарай.", "Try $x = 0$.")), (ge(s, a), "partial-answer", ("Нөгөө нөхцөлийг хангах тоо ч шийд болно.", "A number that satisfies the other condition is a solution too."))]
        ex = (f"${a}$-ээс их биш тоо бүр ${b}$-өөс бага. Иймд тоо бүр ядаж нэг нөхцөлийг хангана.".replace(f"${a}$-ээс", W(a, "abl")).replace(f"${b}$-өөс", W(b, "abl")), f"Every number that is not more than ${a}$ is less than ${b}$, so every number satisfies at least one condition.")
    f = ("And" if j == "and" else "Or") + f"({{v}} {PY[s]} {a}, {{v}} {PY[t]} {b})"
    return P(f"{e[0]} нөхцөлийг хангах бүх $x$-ийг олоорой.", f"Find every $x$ for which {e[1]}.", g, w, ex, ("Хоёр нөхцөлийг нэг тоон шулуунд зураарай.", "Draw both conditions on one number line."), truth(f, lambda v: v in in_, a - 1, a, b, b + 1))


@C.kind("figure", 2, [(5, 8), (4, 11), (7, 9)])
def _(a, b):
    lo, hi = b - a, a + b
    fig = geo_fig({"A": (0, 0), "B": (b, 0), "C": ((b * b + a * a - (b * .85) ** 2) / (2 * b), math.sqrt(a * a - ((b * b + a * a - (b * .85) ** 2) / (2 * b)) ** 2))}, [seg("A", "B", str(b)), seg("B", "C", "x"), seg("C", "A", str(a))], height=150)
    return P("Зурагт гурвалжны талуудын уртыг см-ээр өгөв. $x$ ямар утгууд авч болохыг давхар тэнцэтгэл бишээр бичээрэй. Зураг масштабгүй.", "The sides of the triangle are given in cm. Write a double inequality for the possible values of $x$. The figure is not to scale.", mid(lo, "<", "<", hi),
             [(mid(lo, "\\le", "\\le", hi), "boundary", ("Тэнцүү үед гурвалжин биш, хэрчим гарна.", "With equality the triangle collapses to a segment.")), (mid(0, "<", "<", hi), "one-case-only", ("$x$ хэт богино байж бас болохгүй.", "$x$ cannot be too short either.")), (mid(a, "<", "<", b), "wrong-reason", ("$x$ заавал хоёр талын хооронд байх албагүй.", "$x$ does not have to lie between the other two sides."))],
             (f"Аль ч хоёр талын нийлбэр гурав дахиас их: $x < {a} + {b}$ ба $x + {a} > {b}$. Иймд {mid(lo, '<', '<', hi)}.", f"Any two sides together are longer than the third: $x < {a} + {b}$ and $x + {a} > {b}$. So {mid(lo, '<', '<', hi)}."),
             ("Гурвалжны хоёр талын нийлбэр гурав дахь талтай ямар харьцаатай вэ?", "How does the sum of two sides compare with the third side?"), truth(f"And({{v}} < {a} + {b}, {{v}} + {a} > {b}, {{v}} + {b} > {a})", lambda v: lo < v < hi, *near(lo, hi)), fig=fig)


@C.kind("reverse", 2, [(-2, "\\le", "<", 5, 3, -4), (-1, "<", "\\le", 6, -2, 5), (-8, "\\le", "<", 4, Q(1, 2), 3)])
def _(a, s, t, b, m, c):
    l, r = m * a + c, m * b + c
    g = mid(l, s, t, r, "y") if m > 0 else mid(r, t, s, l, "y")
    lo, hi = min(l, r), max(l, r)
    s1, s2 = (s, t) if m > 0 else (t, s)
    e = lin(m, c) if m > 0 and Q(m).q == 1 else back(c, m) if m < 0 else f"{F('x', 2)} {sg(c)}"
    return P(f"${a} {s} x {t} {b}$ ба $y = {e}$. $y$ ямар завсарт байхыг давхар тэнцэтгэл бишээр бичээрэй.", f"${a} {s} x {t} {b}$ and $y = {e}$. Write a double inequality for the values of $y$.", g,
             [(mid(lo - c, s1, s2, hi - c, "y"), "missed-fixed"), (mid(lo, SOFT[s1], SOFT[s2], hi, "y"), "boundary"), (mid(lo, s1, s2, hi + 1, "y"), "arith"), (mid(min(m * a, m * b) - c, s1, s2, max(m * a, m * b) - c, "y"), "sign-lost")],
             (f"$x = {a}$ үед $y = {rat(l)}$, $x = {b}$ үед $y = {rat(r)}$." + (" $x$-ийн өмнө сөрөг тоо байгаа тул захууд байраа солино." if m < 0 else " Захын тэмдгүүд хэвээр."), f"At $x = {a}$, $y = {rat(l)}$, and at $x = {b}$, $y = {rat(r)}$." + (" The number in front of $x$ is negative, so the ends change places." if m < 0 else " The end signs stay as they are.")),
             ("$x$-ийн хоёр захыг $y$-ийн томьёонд орлуулаарай.", "Put the two ends of $x$ into the formula for $y$."), [f"Eq({S(m)}*({a}) + ({c}), {S(l)})", f"Eq({S(m)}*({b}) + ({c}), {S(r)})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Абсолют утгатай тэгшитгэл", "Absolute value equations"),
         ("Нэг зайд хоёр тоо байна: нэг нь баруун, нөгөө нь зүүн талд.", "Two numbers lie at one distance: one on the right and one on the left."),
         ("Абсолют утгатай тэгшитгэлийг хоёр тохиолдолд салгаж бодох.", "Solve absolute value equations by splitting them into two cases."),
         ("Эхлээд абсолют утгыг ганцааранг нь үлдээнэ. Дараа нь хоёр тохиолдолд салгана.", "Get the absolute value alone first. Then split into two cases."))


@D.kind("direct", 1, [(4, 7), (-3, 5), (-6, 2)])
def _(a, k):
    m = f"|{lin(1, -a)}| = {k}"
    return P(f"${m}$ тэгшитгэлийг бодоорой.", f"Solve ${m}$.", two(a + k, a - k),
             [(two(a + k), "one-case-only"), (two(k - a, -k - a), "sign-lost"), (two(a + k, -a - k), "sign-lost", ("Хоёр шийд тэгээс биш, өөр цэгээс ижил зайд байна.", "The two solutions are not at equal distances from zero.")), (two(k, -k), "partial-answer")],
             (f"${lin(1, -a)} = {k}$ эсвэл ${lin(1, -a)} = -{k}$. $x = {a+k}$, $x = {a-k}$.", f"${lin(1, -a)} = {k}$ or ${lin(1, -a)} = -{k}$. $x = {a+k}$, $x = {a-k}$."),
             (f"{W(a, 'abl')} ${k}$ нэгж зайд ямар тоонууд байна вэ?", f"Which numbers are ${k}$ units from ${a}$?"), [f"Eq(Abs({a+k} - ({a})), {k})", f"Eq(Abs({a-k} - ({a})), {k})"])


@D.kind("direct", 2, [(3, -2, 4, 19), (2, 5, -7, 9), (-4, -1, 30, 6)])
def _(p, b, c, d):
    k = Q(d - c, p)
    m = f"|{lin(1, b)}|"
    e = (f"{p}{m} {sg(c)} = {d}" if p > 0 else f"{c} - {-p}{m} = {d}")
    q = Q(d + c, p)
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", two(k - b, -k - b),
             [(two(k - b), "one-case-only"), (two(k + b, b - k), "sign-lost"), (two(abs(q) - b, -abs(q) - b), "moved-without-sign"), (two(abs(d - c) - b, -abs(d - c) - b), "forgot-to-divide", ("Абсолют утгын өмнөх тоонд хуваах үлджээ.", "It still has to be divided by the number in front of the bars."))],
             (f"${m} = {k}$, ${lin(1, b)} = {k}$ эсвэл ${lin(1, b)} = -{k}$. $x = {k-b}$, $x = {-k-b}$.", f"${m} = {k}$, so ${lin(1, b)} = {k}$ or ${lin(1, b)} = -{k}$. $x = {k-b}$, $x = {-k-b}$."),
             (f"${m}$ хэдтэй тэнцүү вэ?", f"What does ${m}$ equal?"), [f"Eq({p}*Abs({v} + ({b})) + ({c}), {d})" for v in (k - b, -k - b)])


@D.kind("direct", 2, [(2, -5, 9), (3, 4, 10), (4, -2, 14)])
def _(a, b, k):
    u, v = Q(k - b, a), Q(-k - b, a)
    m = f"|{lin(a, b)}| = {k}"
    return P(f"${m}$ тэгшитгэлийг бодоорой.", f"Solve ${m}$.", two(u, v),
             [(two(u), "one-case-only"), (two(u, -u), "sign-lost", ("Хоёр дахь тохиолдлыг тусад нь бодно. Шийдийн тэмдгийг солих нь хангалтгүй.", "Solve the second case on its own. Changing the sign of the solution is not enough.")), (two(k - b, -k - b), "forgot-to-divide"), (two(Q(k + b, a), Q(b - k, a)), "moved-without-sign")],
             (f"${lin(a, b)} = {k}$ үед $x = {rat(u)}$. ${lin(a, b)} = -{k}$ үед $x = {rat(v)}$.", f"${lin(a, b)} = {k}$ gives $x = {rat(u)}$. ${lin(a, b)} = -{k}$ gives $x = {rat(v)}$."), ("Дотоод илэрхийлэл ямар хоёр утга авах вэ?", "Which two values can the inside have?"), [f"Eq(Abs({a}*{S(z)} + ({b})), {k})" for z in (u, v)])


@D.kind("explain", 2, [(2, -1, 7, 3), (5, 4, -2, -2), (3, -6, 1, 13)])
def _(p, b, c, d):
    k = Q(d - c, p)
    m = f"|{lin(1, b)}|"
    e = f"{p}{m} {sg(c)} = {d}"
    n = 0 if k < 0 else 1 if k == 0 else 2
    T = {0: NONE, 1: ("нэг шийдтэй", "one solution"), 2: ("хоёр шийдтэй", "two solutions")}
    note = {0: ("Абсолют утга ганцаараа үлдэхэд нөгөө талд ямар тоо байна вэ?", "What is on the other side once the bars stand alone?"), 1: ("Тэгээс тэг зайд хэдэн тоо байдаг вэ?", "How many numbers are at distance zero?"), 2: ("Хоёр талд нь нэг нэг тоо байна.", "There is one number on each side.")}
    ex = {0: ("Абсолют утга сөрөг байж болохгүй тул шийдгүй.", "An absolute value cannot be negative, so there is no solution."), 1: ("Тэг зайд ганц тоо байна.", "Only one number is at distance zero."), 2: ("Эерэг зайд хоёр тоо байна.", "Two numbers lie at a positive distance.")}[n]
    return P(f"${e}$ тэгшитгэл хэдэн шийдтэй вэ?", f"How many solutions does ${e}$ have?", T[n], [(T[z], "negative-absolute" if n == 0 else "wrong-reason", note[n]) for z in (2, 1, 0) if z != n] + [(("төгсгөлгүй олон шийдтэй", "infinitely many solutions"), "wrong-reason", ("$x$ алга болоогүй байна.", "The $x$ has not disappeared."))],
             (f"${m} = {k}$. {ex[0]}", f"${m} = {k}$. {ex[1]}"), ("Абсолют утгыг ганцааранг нь үлдээгээрэй.", "Get the absolute value alone."), [f"Eq(({d} - ({c}))/Integer({p}), {k})", f"{k} {'<' if n == 0 else '==' if n == 1 else '>'} 0" if n != 1 else f"Eq({p}*Abs({-b} + ({b})) + ({c}), {d})"])


@D.kind("reverse", 2, [(-3, 7), (-9, 1), (-2, 11)])
def _(u, v):
    a, b = Q(u + v, 2), Q(v - u, 2)
    g = lambda p, q: f"$a = {rat(p)},\\ b = {rat(q)}$"
    return P(f"$|x - a| = b$ тэгшитгэлийн шийдүүд $x = {u}$ ба $x = {v}$. $a$ ба $b$-г олоорой.", f"The solutions of $|x - a| = b$ are $x = {u}$ and $x = {v}$. Find $a$ and $b$.", g(a, b),
             [(g(-a, b), "sign-lost"), (g(b, a), "wrong-reason", ("Төв ба зайг сольжээ.", "The middle and the distance are swapped.")), (g(a, 2 * b), "partial-answer", ("Энэ нь хоёр шийдийн хоорондох зай. Төвөөс хэмжинэ.", "That is the distance between the two solutions. Measure from the middle.")), (g(u + v, b), "partial-answer", ("Дундаж нь нийлбэрийн хагас.", "The middle is half of the sum."))],
             (f"$a$ нь шийдүүдийн дунд: $\\frac{{{u} + {v}}}{{2}} = {rat(a)}$. $b$ нь дундаас шийд хүртэлх зай: ${v} - {br(a)} = {rat(b)}$.", f"$a$ is halfway between the solutions: $\\frac{{{u} + {v}}}{{2}} = {rat(a)}$. $b$ is the distance from there to a solution: ${v} - {br(a)} = {rat(b)}$."),
             ("Хоёр шийдээс ижил зайд байх тоо аль вэ?", "Which number is equally far from both solutions?"), [f"Eq(Abs({u} - {S(a)}), {S(b)})", f"Eq(Abs({v} - {S(a)}), {S(b)})"])


@D.kind("figure", 2, [(2, -1, 2), (-1, -3, 1), (1, -4, -2)])
def _(a, c, d):
    k = d - c
    m = f"|{lin(1, -a)}| {sg(c)}"
    return P(f"Зурагт $y = {m}$ функцийн график өгөв. ${m} = {d}$ тэгшитгэлийн шийдүүдийг зургаас олоорой.", f"The graph of $y = {m}$ is shown. Use it to find the solutions of ${m} = {d}$.", two(a + k, a - k),
             [(two(a + k), "one-case-only"), (two(a - c, a + c), "wrong-reason", ("Эдгээр нь график $x$ тэнхлэгийг огтлох цэгүүд.", "Those are the points where the graph meets the $x$-axis.")), (two(a), "wrong-reason", ("Энэ нь графикийн хамгийн доод цэг.", "That is the lowest point of the graph.")), (two(d, -d), "wrong-reason", ("$y$-ийн утгыг $x$ гэж авчээ.", "The $y$ value was used as $x$."))],
             (f"График $y = {d}$ өндөрт хоёр удаа хүрнэ: $x = {a+k}$ ба $x = {a-k}$.", f"The graph reaches the height $y = {d}$ twice: at $x = {a+k}$ and $x = {a-k}$."), (f"$y = {d}$ хэвтээ шулууныг төсөөлөөрэй.", f"Imagine the horizontal line $y = {d}$."), [f"Eq(Abs({v} - ({a})) + ({c}), {d})" for v in (a + k, a - k)], fig=plane(paths=[vee(a, c, *(max(-6, a - (6 - c)), min(6, a + 6 - c)))]))


@D.kind("reverse", 2, [(5, -2), (-4, 3), (-1, -10)])
def _(a, u):
    v = 2 * a - u
    m = f"|{lin(1, -a)}| = k"
    o = lambda q: f"$x = {q}$"
    return P(f"${m}$ тэгшитгэлийн нэг шийд $x = {u}$. Нөгөө шийдийг олоорой.", f"One solution of ${m}$ is $x = {u}$. Find the other solution.", o(v),
             [(o(-u), "sign-lost", ("Хоёр шийд тэгээс ижил зайд байх албагүй.", "The two solutions need not be equally far from zero.")), (o(abs(a - u)), "partial-answer", ("Энэ нь $k$-ийн утга.", "That is the value of $k$.")), (o(-v), "sign-lost"), (o(a), "partial-answer", ("Энэ нь хоёр шийдийн дунд байх тоо.", "That is the number halfway between the solutions."))],
             (f"$k = |{u} {sg(-a)}| = {abs(u-a)}$. {W(a, 'abl')} нөгөө тийш ижил зайд $x = {v}$ байна.", f"$k = |{u} {sg(-a)}| = {abs(u-a)}$. At the same distance on the other side of ${a}$ is $x = {v}$."),
             ("Хоёр шийд ямар тооноос ижил зайд байдаг вэ?", "From which number are both solutions equally far?"), [f"Eq(Abs({u} - ({a})), Abs({v} - ({a})))", f"Ne({u}, {v})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Абсолют утгатай тэнцэтгэл биш", "Absolute value inequalities"),
         ("Зай бага бол нэг завсар, зай их бол хоёр тусдаа хэсэг гарна.", "A small distance gives one interval, a large distance gives two separate parts."),
         ("Абсолют утгатай тэнцэтгэл бишийг бодож, графикаас уншиж, тоон шулуунаас зохиох.", "Solve absolute value inequalities, read them from graphs and build them from a number line."),
         ("Хариуг бичихийн өмнө «$x$ төвдөө ойр уу, хол уу» гэж асууна.", "Before writing the answer, ask whether $x$ is near the centre or far from it."))


@E.kind("direct", 1, [(3, "<", 5), (-4, "\\le", 6), (7, "<", 2)])
def _(b, s, k):
    lo, hi = -k - b, k - b
    m = f"|{lin(1, b)}| {s} {k}"
    return P(f"${m}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${m}$.", mid(lo, s, s, hi),
             [(oro(lo, s, hi, FLIP[s]), "and-or-swapped"), (mid(b - k, s, s, b + k), "sign-lost"), (ge(s, hi), "one-case-only"), (mid(lo, SOFT[s], SOFT[s], hi), "boundary")],
             (f"$-{k} {s} {lin(1, b)} {s} {k}$, эндээс {mid(lo, s, s, hi)}.", f"$-{k} {s} {lin(1, b)} {s} {k}$, so {mid(lo, s, s, hi)}."), ("Дотоод илэрхийлэл ямар хоёр тооны хооронд байх вэ?", "Between which two numbers must the inside lie?"), truth(f"Abs({{v}} + ({b})) {PY[s]} {k}", lambda v: OP[s](lo, v) and OP[s](v, hi), *near(lo, hi)))


@E.kind("direct", 2, [(5, 2, "\\ge", 7), (1, 3, ">", 8), (2, 4, "\\ge", 10)])
def _(n, m, s, k):
    lo, hi = Q(n - k, m), Q(n + k, m)
    e = f"|{back(n, -m)}| {s} {k}"
    f = FLIP[s]
    return P(f"${e}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${e}$.", oro(lo, f, hi, s),
             [(mid(lo, f, f, hi), "and-or-swapped"), (ge(f, lo), "one-case-only"), (oro(-hi, f, -lo, s), "sign-lost"), (oro(lo, SOFT[f], hi, SOFT[s]), "boundary")],
             (f"${back(n, -m)} {s} {k}$ үед {ge(f, lo)}. ${back(n, -m)} {f} -{k}$ үед {ge(s, hi)}.", f"${back(n, -m)} {s} {k}$ gives {ge(f, lo)}. ${back(n, -m)} {f} -{k}$ gives {ge(s, hi)}."), ("Хоёр тохиолдолд салгаад тус бүрийг бодоорой.", "Split it into two cases and solve each."), truth(f"Abs({n} - {m}*{{v}}) {PY[s]} {k}", lambda v: OP[f](v, lo) or OP[s](v, hi), *near(lo, hi)))


@E.kind("explain", 2, [(-3, "<", -2), (1, "\\ge", 0), (-4, "\\le", 0)])
def _(b, s, k):
    m = f"|{lin(1, b)}| {s} {k}"
    if k < 0:
        g, w, ex = NONE, [(ALL, "negative-absolute"), (mid(-1, "<", "<", 5), "negative-absolute"), (mid(1, "<", "<", 5), "negative-absolute")], ("Абсолют утга хэзээ ч сөрөг биш тул сөрөг тооноос бага байж чадахгүй.", "An absolute value is never negative, so it cannot be less than a negative number.")
    elif s == "\\ge":
        g, w, ex = ALL, [(ge("\\ge", -b), "one-case-only"), (NONE, "wrong-reason", ("$x = 0$ утгаар шалгаарай.", "Try $x = 0$.")), (f"$x = {-b}$", "boundary", ("Энэ нь зөвхөн тэнцүү байх тохиолдол.", "That is only the case of equality."))], ("Абсолют утга үргэлж тэгээс их буюу тэнцүү.", "An absolute value is always greater than or equal to zero.")
    else:
        g, w, ex = f"$x = {-b}$", [(NONE, "boundary", ("Абсолют утга тэгтэй тэнцүү байж болно.", "An absolute value can equal zero.")), (ge("\\le", -b), "one-case-only"), (ALL, "wrong-reason", ("$x = 0$ утгаар шалгаарай.", "Try $x = 0$."))], (f"Тэгээс бага байж чадахгүй, иймд зөвхөн тэгтэй тэнцүү: ${lin(1, b)} = 0$.", f"It cannot be less than zero, so it must equal zero: ${lin(1, b)} = 0$.")
    return P(f"${m}$ тэнцэтгэл бишийг хангах бүх $x$-ийг олоорой.", f"Find every $x$ that satisfies ${m}$.", g, w, ex, ("Абсолют утга хамгийн багадаа хэд байх вэ?", "What is the least an absolute value can be?"), truth(f"Abs({{v}} + ({b})) {PY[s]} {k}", lambda v: OP[s](abs(v + b), k), -b, -b + 1, -b - 3, 0))


@E.kind("figure", 2, [(-1, 5, "\\le"), (-4, 2, ">"), (-5, -1, "<")])
def _(a, b, s):
    c, r = Q(a + b, 2), Q(b - a, 2)
    cl = "e" in s
    f = nl(-7, 7, (a, cl, b, cl)) if s != ">" else nl(-7, 7, (None, False, a, cl), (b, cl, None, False))
    g = lambda q, t, v: f"$|{lin(1, -q)}| {t} {rat(v)}$"
    return P("Тоон шулуунд будсан тоонуудыг $|x - c|$ хэлбэрийн абсолют утгатай нэг тэнцэтгэл бишээр бичээрэй.", "Write one inequality with an absolute value of the form $|x - c|$ for the numbers coloured on the number line.", g(c, s, r),
             [(g(-c, s, r), "sign-lost"), (g(c, s, 2 * r), "partial-answer", ("Зайг төвөөс зах хүртэл хэмжинэ.", "Measure from the centre to an end.")), (g(c, FLIP[s], r), "wrong-side"), (g(c, SOFT[s], r), "boundary")],
             (f"Төв нь $\\frac{{{a} + {br(b)}}}{{2}} = {c}$, зах хүртэлх зай ${r}$.", f"The centre is $\\frac{{{a} + {br(b)}}}{{2}} = {c}$ and the distance to an end is ${r}$."), ("Хоёр захын яг дунд ямар тоо байна вэ?", "Which number is exactly halfway between the ends?"), truth(f"Abs({{v}} - ({c})) {PY[s]} {r}", lambda v: (v < a or v > b) if s == ">" else (OP[s](a, v) and OP[s](v, b)), *near(a, b)), fig=f)


@E.kind("figure", 2, [(1, -3, 0, "<"), (-2, -2, 1, "\\ge"), (0, -4, -2, "<")])
def _(a, c, d, s):
    k = d - c
    lo, hi = a - k, a + k
    m = f"|{lin(1, -a)}| {sg(c)}" if a else f"|x| {sg(c)}"
    g = mid(lo, s, s, hi) if s in ("<", "\\le") else oro(lo, FLIP[s], hi, s)
    w = [(oro(lo, "<", hi, ">"), "and-or-swapped"), (mid(lo, "\\le", "\\le", hi), "boundary"), (ge("<", hi), "one-case-only"), (ge(">", lo), "one-case-only")] if s == "<" else [(mid(lo, "\\le", "\\le", hi), "and-or-swapped"), (oro(lo, "<", hi, ">"), "boundary"), (ge("\\ge", hi), "one-case-only")]
    pa = [vee(a, c, max(-6, a - (6 - c)), min(6, a + 6 - c)), [(-6, d), (6, d)]] if d else [vee(a, c, max(-6, a - (6 - c)), min(6, a + 6 - c))]
    return P(f"Зурагт $y = {m}$ функцийн график{' ба $y = ' + str(d) + '$ шулуун' if d else ''} өгөв. Зургийг ашиглан ${m} {s} {d}$ тэнцэтгэл бишийг бодоорой.", f"The graph of $y = {m}$ {'and the line $y = ' + str(d) + '$ are' if d else 'is'} shown. Use the picture to solve ${m} {s} {d}$.", g, w,
             (f"График $y = {d}$ өндөрт $x = {lo}$ ба $x = {hi}$ үед хүрнэ. " + ("Тэр хоёрын хооронд доогуур байна." if s == "<" else "Тэр хоёрын гадна дээгүүр байна."), f"The graph is at the height $y = {d}$ for $x = {lo}$ and $x = {hi}$. " + ("Between them it is lower." if s == "<" else "Outside them it is higher.")),
             (f"График ямар $x$-д $y = {d}$ өндөрт хүрэх вэ?", f"For which $x$ does the graph reach $y = {d}$?"), truth(f"Abs({{v}} - ({a})) + ({c}) {PY[s]} {d}", lambda v: lo < v < hi if s == "<" else v <= lo or v >= hi, *near(lo, hi)), fig=plane(paths=pa))


@E.kind("multi-step", 3, [(2, -1, "\\le", 7), (3, 2, "<", 12), (4, -5, "\\le", 11)])
def _(p, b, s, k):
    c = [x for x in range(-60, 60) if OP[s](p * abs(x + b), k)]
    n = len(c)
    r = Q(k, p)
    m = f"{p}|{lin(1, b)}| {s} {k}"
    N = lambda v: f"${v}$"
    h = (n - 1) // 2
    return P(f"${m}$ тэнцэтгэл биш хэдэн бүхэл шийдтэй вэ?", f"How many integers satisfy ${m}$?", N(n),
             [(N(n - 1), "one-step-off", ("Төвийн тоог тоолсон уу?", "Did you count the number in the middle?")), (N(h + 1), "one-case-only"), (N(n + 2), "boundary"), (N(2 * k + 1), "forgot-to-divide", ("Абсолют утгын өмнөх тоонд хуваах үлджээ.", "It still has to be divided by the number in front of the bars."))],
             (f"$|{lin(1, b)}| {s} {rat(r)}$. Бүхэл шийдүүд {W(c[0], 'abl')} ${c[-1]}$ хүртэл, нийт ${n}$.", f"$|{lin(1, b)}| {s} {rat(r)}$. The integers run from ${c[0]}$ to ${c[-1]}$, which makes ${n}$."), ("Эхлээд абсолют утгыг ганцааранг нь үлдээгээрэй.", "Get the absolute value alone first."), truth(f"{p}*Abs({{v}} + ({b})) {PY[s]} {k}", lambda v: v in c, c[0] - 1, c[0], c[-1], c[-1] + 1) + [f"Eq({c[-1]} - ({c[0]}) + 1, {n})"])


@E.kind("reverse", 3, [("x < 5", "|x| < 5", "max", -5), ("x > -3", "|x| < 3", "min", 3), ("|x| > 4", "x > 4", "max", -5)])
def _(p, q, w, g):
    t = ("хамгийн их", "greatest") if w == "max" else ("хамгийн бага", "smallest")
    N = lambda v: f"${v}$"
    up = 1 if w == "max" else -1
    sy = lambda e: e.replace("|x|", "Abs({v})").replace("x", "{v}")
    return P(f"«${p}$ бол ${q}$ байна» гэсэн дүгнэлт буруу. Үүнийг үгүйсгэх {t[0]} бүхэл тоог олоорой.", f"The claim “if ${p}$, then ${q}$” is false. Find the {t[1]} integer that disproves it.", N(g),
             [(N(g + up), "one-step-off", ("Энэ тоонд дүгнэлт биелнэ, эсвэл нөхцөл нь биелэхгүй.", "For this number the claim holds, or its condition fails.")), (N(g - up), "one-step-off", ("Үгүйсгэнэ, гэхдээ арай ойр тоо бий.", "It disproves the claim, but there is a closer number.")), (N(-g), "sign-lost"), (N(0), "wrong-reason", ("Нөхцөл ба дүгнэлтийг хоёуланг нь шалгаарай.", "Check both the condition and the conclusion."))],
             (f"${g}$ нь ${p}$ нөхцөлийг хангах боловч ${q}$ биелэхгүй. Дараагийн тоо ${g+up}$ үгүйсгэхгүй.", f"${g}$ satisfies ${p}$ but not ${q}$. The next number ${g+up}$ does not disprove the claim."), ("Эхний нөхцөлийг хангасан, хоёр дахийг хангаагүй тоо хайгаарай.", "Look for a number that satisfies the first condition but not the second."),
             [f"Eq(And({sy(p).format(v=f'({v})')}, Not({sy(q).format(v=f'({v})')})), {r})" for v, r in ((g, True), (g + up, False))])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Бодит нөхцөл тэнцэтгэл бишээр", "Inequalities from real conditions"),
          ("«Дор хаяж», «хамгийн ихдээ», «хооронд» гэсэн үгийг тэмдэг болгон бичнэ.", "Turn “at least”, “at most” and “between” into signs."),
          ("Дундаж, төсөв, ашиг, температур, хүлцлийн бодлогыг тэнцэтгэл бишээр бодох.", "Use inequalities for averages, budgets, profit, temperature and tolerance."),
          ("Бүхэл тоо асуусан бол захын тоог орлуулж, аль тийш тоймлохоо шийднэ.", "If a whole number is asked for, test the end number and decide which way to round."))


@G_.kind("figure", 1, [((72, 85, 78, 81), 80), ((90, 76, 84, 88), 86), ((65, 70, 82, 74), 74)])
def _(xs, m):
    n = len(xs) + 1
    need = m * n - sum(xs)
    assert 0 < need <= 100
    t = lambda h, r: table([h, *[f"${i+1}$" for i in range(4)]], [[r, *[f"${x}$" for x in xs]]])
    N = lambda v: (f"${v}$ оноо", f"${v}$ points")
    return P(f"Анужин $4$ шалгалтад дараах оноо авчээ.{t('Шалгалт', 'Оноо')}Бүх $5$ шалгалтын дундаж дор хаяж ${m}$ байхын тулд тав дахь шалгалтад дор хаяж хэдэн оноо авах ёстой вэ?", f"Anujin got these points in $4$ tests.{t('Test', 'Points')}What is the least she must get in the fifth test for the mean of all $5$ tests to be at least ${m}$?", N(need),
             [(N(m), "wrong-reason", ("Өмнөх дундаж нь үүнээс өөр байгаа.", "The mean so far is different from this.")), (N(need - 1), "one-step-off"), (N(need + 1), "one-step-off"), (N(m * 5 - sum(xs[:3]) - 100), "arith")],
             (f"$\\frac{{{sum(xs)} + x}}{{5}} \\ge {m}$, ${sum(xs)} + x \\ge {5*m}$, $x \\ge {need}$.",) * 2, ("Таван шалгалтын нийт оноо хэд байх ёстой вэ?", "What must the total of the five tests be?"), [f"Eq(({'+'.join(map(str, xs))} + {need})/Integer(5), {m})", f"({'+'.join(map(str, xs))} + {need - 1})/Integer(5) < {m}"])


@G_.kind("figure", 2, [("500", "5", ("503", "494", "498", "506", "505"), "г", "g"), ("20", "0.3", ("20.2", "19.6", "20.3", "19.8", "20.4"), "мм", "mm"), ("250", "4", ("247", "254", "245", "251", "246"), "мл", "ml")])
def _(c, r, xs, u, ue):
    d = [abs(Q(x) - Q(c)) for x in xs]
    n = sum(bool(v <= Q(r)) for v in d)
    st = sum(bool(v < Q(r)) for v in d)
    t = lambda h, q: table([h, *[f"${i+1}$" for i in range(5)]], [[q, *[f"${x}$" for x in xs]]])
    N = lambda v: f"${v}$"
    q = {"г": ("Жин", "Mass"), "мм": ("Голч", "Diameter"), "мл": ("Хэмжээ", "Volume")}[u]
    return P(f"Бүтээгдэхүүний хэмжилт $x$ нь $|x - {c}| \\le {r}$ нөхцөлийг хангавал тэнцэнэ.{t("Дээж", f'{q[0]} ({u})')}Хэдэн дээж тэнцэх вэ?", f"A product passes if its measurement $x$ satisfies $|x - {c}| \\le {r}$.{t("Sample", f'{q[1]} ({ue})')}How many samples pass?", N(n),
             [(N(5 - n), "wrong-side", ("Энэ нь тэнцээгүй дээжийн тоо.", "That is the number that fail.")), (N(st), "boundary"), (N(sum(bool(Q(x) - Q(c) <= Q(r)) for x in xs)), "one-case-only", ("Хэт бага хэмжээ ч тэнцэхгүй.", "A measurement can also be too small.")), (N(5), "wrong-reason", ("Дээж бүрийн хэмжээ зөвшөөрөгдөх завсарт орох эсэхийг шалгаарай.", "Check whether each sample lies in the allowed range.")), (N(n + 1), "one-step-off"), (N(n - 1), "one-step-off")],
             (f"Тэнцэх завсар ${dec(Q(c)-Q(r))} \\le x \\le {dec(Q(c)+Q(r))}$. Үүнд ${n}$ дээж орно.", f"The allowed range is ${dec(Q(c)-Q(r))} \\le x \\le {dec(Q(c)+Q(r))}$. ${n}$ samples lie in it."), ("Хамгийн бага ба хамгийн их зөвшөөрөгдөх хэмжээг олоорой.", "Find the least and the greatest allowed value."), truth(f"Abs({{v}} - {S(Q(c))}) <= {S(Q(r))}", lambda v: abs(v - Q(c)) <= Q(r), *xs))


@G_.kind("modelling", 2, [(150000, 12000, 500000, 20), (200000, 15000, 620000, 18), (90000, 8000, 300000, 15)])
def _(f, p, m, lo):
    e = Q(m - f, p)
    n = math.floor(e)
    assert n >= lo
    return P(f"Баярын танхимын түрээс ${big(f)}$ төгрөг, зочин бүрийн хоол ${big(p)}$ төгрөг. Нийт зардал ${big(m)}$ төгрөгөөс хэтрэхгүй, зочид дор хаяж ${lo}$ байх ёстой. Зочдын тоо $n$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"Hiring a party hall costs ${big(f)}$ tugriks and food costs ${big(p)}$ tugriks per guest. The total may not exceed ${big(m)}$ tugriks and there must be at least ${lo}$ guests. Write a double inequality for the number of guests $n$.", mid(lo, "\\le", "\\le", n, "n"),
             [(mid(lo, "\\le", "\\le", n + 1, "n"), "one-step-off", ("Энэ олон зочинд төсөв хүрэхгүй.", "The budget does not stretch to this many guests.")), (mid(lo, "\\le", "\\le", m // p, "n"), "missed-fixed", ("Танхимын түрээсийг тооцоогүй байна.", "The hire of the hall was left out.")), (mid(lo, "<", "<", n, "n"), "boundary"), (f"$n \\le {n}$", "partial-answer", ("Хоёр дахь нөхцөлийг бичээгүй байна.", "The second condition is missing."))],
             (f"${big(f)} + {big(p)}n \\le {big(m)}$, $n \\le {rat(e)}$. $n$ бүхэл тоо тул $n \\le {n}$." if e.q != 1 else f"${big(f)} + {big(p)}n \\le {big(m)}$, $n \\le {n}$.", f"${big(f)} + {big(p)}n \\le {big(m)}$, $n \\le {rat(e)}$. $n$ is a whole number, so $n \\le {n}$." if e.q != 1 else f"${big(f)} + {big(p)}n \\le {big(m)}$, so $n \\le {n}$."),
             ("Төсвийн нөхцөл дээд захыг, зочдын нөхцөл доод захыг өгнө.", "The budget gives the upper end and the guest rule gives the lower end."), [f"{f} + {p}*{n} <= {m}", f"{f} + {p}*{n+1} > {m}"])


@G_.kind("modelling", 2, [(180000, 2500, 7000), (270000, 3000, 9000), (96000, 1200, 5000)])
def _(f, c, p):
    e = Q(f, p - c)
    n = math.floor(e) + 1
    N = lambda v: f"${v}$"
    return P(f"Сүхээ тоног төхөөрөмжид ${big(f)}$ төгрөг зарцуулав. Нэг лаа хийхэд ${big(c)}$ төгрөг орж, ${big(p)}$ төгрөгөөр зарна. Ашигтай ажиллахын тулд хамгийн цөөндөө хэдэн лаа зарах вэ?", f"Sukhee spent ${big(f)}$ tugriks on equipment. One candle costs ${big(c)}$ tugriks to make and sells for ${big(p)}$ tugriks. What is the smallest number of candles he must sell to make a profit?", N(n),
             [(N(n - 1), "boundary", ("Энэ үед орлого зардлаас хараахан их биш.", "At this number the income is not yet more than the cost.")), (N(math.floor(Q(f, p)) + 1), "partial-answer", ("Лаа бүрийг хийх зардлыг тооцоогүй байна.", "The cost of making each candle was left out.")), (N(math.floor(Q(f, p + c)) + 1), "wrong-operation"), (N(n + 1), "one-step-off")],
             (f"${big(p)}n > {big(f)} + {big(c)}n$, ${big(p-c)}n > {big(f)}$, $n > {rat(e)}$. Иймд хамгийн цөөндөө ${n}$.", f"${big(p)}n > {big(f)} + {big(c)}n$, ${big(p-c)}n > {big(f)}$, $n > {rat(e)}$. So the smallest number is ${n}$."), ("Нэг лаанаас хэдэн төгрөгийн ашиг үлдэх вэ?", "How much is left from one candle?"), [f"{p}*{n} > {f} + {c}*{n}", f"{p}*{n-1} <= {f} + {c}*{n-1}"])


@G_.kind("modelling", 2, [(5000, 40, 9000, 15), (3000, 60, 10000, 25), (2000, 90, 7000, 35)])
def _(a, m, b, k):
    e = Q(b - a, m - k)
    n = math.floor(e) + 1
    N = lambda v: (f"${v}$ минут", f"${v}$ minutes")
    fa = (f"сард ${big(a)}$ төгрөг, минутад ${m}$ төгрөг", f"${big(a)}$ tugriks a month plus ${m}$ tugriks a minute")
    return P(f"А багц {fa[0]}, Б багц сард ${big(b)}$ төгрөг, минутад ${k}$ төгрөг. Б багц хямд байх хамгийн бага бүхэл минутыг олоорой.", f"Plan A costs {fa[1]} and plan B costs ${big(b)}$ tugriks a month plus ${k}$ tugriks a minute. Find the smallest whole number of minutes for which plan B is cheaper.", N(n),
             [(N(n - 1), "boundary", ("Энэ үед Б багц хараахан хямд биш.", "At this number plan B is not cheaper yet.")), (N(math.floor(Q(b, m - k)) + 1) if a else N(math.floor(Q(b, m)) + 1), "missed-fixed"), (N(math.floor(Q(b - a, m + k)) + 1), "wrong-operation"), (N(n + 1), "one-step-off")],
             (f"${big(b)} + {k}t < {big(a)} + {m}t$, ${big(b-a)} < {m-k}t$, $t > {rat(e)}$. Хамгийн бага нь ${n}$.", f"${big(b)} + {k}t < {big(a)} + {m}t$, ${big(b-a)} < {m-k}t$, $t > {rat(e)}$. The smallest is ${n}$."), ("Хоёр багцын төлбөрийг $t$ минутаар илэрхийлээрэй.", "Write both costs for $t$ minutes."), [f"{b} + {k}*{n} < {a} + {m}*{n}", f"{b} + {k}*{n-1} >= {a} + {m}*{n-1}"])


@G_.kind("modelling", 2, [(59, 77), (14, 50), (-4, 23)])
def _(a, b):
    f = lambda v: Q(5 * (v - 32), 9)
    lo, hi = f(a), f(b)
    return P(f"Нэг өдрийн температур Фаренгейтээр ${a} \\le F \\le {b}$ байв. $F = \\frac{{9}}{{5}}C + 32$ бол $C$-г давхар тэнцэтгэл бишээр бичээрэй.", f"One day the temperature in degrees Fahrenheit was ${a} \\le F \\le {b}$. If $F = \\frac{{9}}{{5}}C + 32$, write a double inequality for $C$.", mid(lo, "\\le", "\\le", hi, "C"),
             [(mid(a - 32, "\\le", "\\le", b - 32, "C"), "partial-answer", ("$\\frac{9}{5}$-д хуваах үлджээ.", "It still has to be divided by $\\frac{9}{5}$.")), (mid(lo, "\\le", "\\le", b, "C"), "only-one-part"), (mid(Q(9 * (a - 32), 5), "\\le", "\\le", Q(9 * (b - 32), 5), "C"), "wrong-operation"), (mid(Q(5 * a, 9), "\\le", "\\le", Q(5 * b, 9), "C"), "missed-fixed")],
             (f"${a - 32} \\le \\frac{{9}}{{5}}C \\le {b - 32}$. Гурван хэсгийг $\\frac{{5}}{{9}}$-аар үржүүлнэ: {mid(lo, chr(92)+'le', chr(92)+'le', hi, 'C')}.", f"${a - 32} \\le \\frac{{9}}{{5}}C \\le {b - 32}$. Multiply all three parts by $\\frac{{5}}{{9}}$: {mid(lo, chr(92)+'le', chr(92)+'le', hi, 'C')}."),
             ("$F$-ийн оронд томьёог нь бичээрэй.", "Write the formula in place of $F$."), [f"Eq(Rational(9,5)*({lo}) + 32, {a})", f"Eq(Rational(9,5)*({hi}) + 32, {b})"])


@G_.kind("modelling", 2, [("t", 2, 8), ("h", 145, 175), ("m", 48, 60)])
def _(x, a, b):
    c, r = Q(a + b, 2), Q(b - a, 2)
    mn, en = {"t": (f"Хөргөгчний температур $t$ нь ${a}$ ба ${b}$ градусын хооронд, захыг нь оруулаад байх ёстой.", f"The temperature $t$ in a fridge must be from ${a}$ to ${b}$ degrees, ends included."),
              "h": (f"Аттракционд ${a}$ см-ээс ${b}$ см хүртэл өндөртэй хүн сууна. Захын өндөр мөн орно. Өндрийг $h$ гэе.", f"A ride takes people from ${a}$ cm to ${b}$ cm tall, ends included. Call the height $h$."),
              "m": (f"Бөхийн жингийн ангилалд ${a}$ кг-аас ${b}$ кг хүртэл жинтэй хүүхэд орно. Захын жин мөн орно. Жинг $m$ гэе.", f"A wrestling weight class takes children from ${a}$ kg to ${b}$ kg, ends included. Call the mass $m$.")}[x]
    g = lambda q, s, v: f"$|{x} - {rat(q)}| {s} {rat(v)}$"
    return P(f"{mn} Нөхцөлийг абсолют утгатай нэг тэнцэтгэл бишээр бичээрэй.", f"{en} Write the condition as one inequality with an absolute value.", g(c, "\\le", r),
             [(g(c, "\\ge", r), "wrong-side"), (g(c, "\\le", 2 * r), "partial-answer", ("Энэ нь хоёр захын хоорондох зай.", "That is the distance between the two ends.")), (g(a, "\\le", b), "wrong-reason", ("Захуудыг биш, дундыг ба зайг бичнэ.", "Write the middle and the distance, not the two ends.")), (g(c, "<", r), "boundary")],
             (f"Дунд нь $\\frac{{{a} + {b}}}{{2}} = {rat(c)}$, зах хүртэл ${rat(r)}$.", f"The middle is $\\frac{{{a} + {b}}}{{2}} = {rat(c)}$ and each end is ${rat(r)}$ away."), ("Зөвшөөрөгдөх завсрын дунд ямар тоо байна вэ?", "Which number is in the middle of the allowed range?"), truth(f"Abs({{v}} - {S(c)}) <= {S(r)}", lambda v: a <= v <= b, *near(a, b)))


@G_.kind("figure", 2, [((1, 3), 5, 24, 40), ((2, 0), 7, 26, 50), ((1, -2), 9, 20, 36)])
def _(p, h, a, b):
    m, c = p
    lo, hi = Q(a - 2 * h - 2 * c, 2 * m), Q(b - 2 * h - 2 * c, 2 * m)
    assert m * lo + c > 0
    fig = geo_fig({"a": (0, 0), "b": (5, 0), "c": (5, 2.4), "d": (0, 2.4)}, [seg("a", "b", lin(m, c).replace("-", "−")), seg("b", "c", str(h)), seg("c", "d"), seg("d", "a")], height=140)
    return P(f"Зурагт тэгш өнцөгтийн талуудыг см-ээр өгөв. Периметр нь ${a}$ см-ээс их, ${b}$ см-ээс бага. $x$-ийн завсрыг давхар тэнцэтгэл бишээр бичээрэй.", f"The sides of the rectangle are marked in cm. Its perimeter is more than ${a}$ cm and less than ${b}$ cm. Write a double inequality for $x$.", mid(lo, "<", "<", hi),
             [(mid(m * lo + c, "<", "<", m * hi + c) if (m, c) != (1, 0) else mid(a, "<", "<", b), "partial-answer", ("Энэ нь талын урт, $x$ биш.", "That is the length of the side, not $x$.")), (mid(Q(a - h - c, m), "<", "<", Q(b - h - c, m)), "wrong-reason", ("Периметрт тал бүр хоёр удаа орно.", "Each side comes twice in the perimeter.")), (mid(lo, "\\le", "\\le", hi), "boundary"), (mid(lo, "<", "<", hi + h), "only-one-part")],
             (f"${a} < 2({lin(m, c)}) + {2*h} < {b}$, ${a - 2*h - 2*c} < {2*m}x < {b - 2*h - 2*c}$, {mid(lo, '<', '<', hi)}.",) * 2, ("Периметрийг $x$-ээр илэрхийлээрэй.", "Write the perimeter in terms of $x$."), truth(f"And({a} < 2*({m}*{{v}} + ({c})) + {2*h}, 2*({m}*{{v}} + ({c})) + {2*h} < {b})", lambda v: lo < v < hi, *near(lo, hi)), fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолтын алдааг олж, зөв хариуг бичнэ.", "Find the mistake in the working and write the right answer."),
         ("Тэнцэтгэл биш ба абсолют утгын түгээмэл алдааг таньж засах.", "Recognise and correct the usual mistakes with inequalities and absolute value."),
         ("Буруу хариунаас нэг тоо аваад анхны нөхцөлд орлуулбал алдаа шууд харагдана.", "Take one number from the wrong answer and put it in the original. The mistake shows at once."))


@G.kind("find-the-mistake", 1, [(3, 8, ">", 2), (5, 14, "\\le", -6), (2, 9, "<", 1)])
def _(a, b, s, d):
    e = Q(d - b, a)
    return P(f"Билгүүн ${lin(a, b)} {s} {d}$ тэнцэтгэл бишээс ${lin(a, 0)} {FLIP[s]} {d - b}$ гэж бичээд {ge(FLIP[s], e)} гаргав. Зөв шийдийг бичээрэй.", f"From ${lin(a, b)} {s} {d}$ Bilguun wrote ${lin(a, 0)} {FLIP[s]} {d - b}$ and got {ge(FLIP[s], e)}. Write the right solution.", ge(s, e),
             [(ge(FLIP[s], e), "flipped-needlessly", ("Хасахад тэмдэг эргэхгүй.", "Subtracting does not turn the sign.")), (ge(s, -e), "sign-lost"), (ge(s, Q(d + b, a)), "moved-without-sign"), (ge(SOFT[s], e), "boundary")],
             (f"${b}$ хасахад тэмдэг эргэхгүй: ${lin(a, 0)} {s} {d - b}$. ${a}$ эерэг тул хуваахад ч эргэхгүй: {ge(s, e)}.", f"Subtracting ${b}$ does not turn the sign: ${lin(a, 0)} {s} {d - b}$. ${a}$ is positive, so dividing does not turn it either: {ge(s, e)}."), ("Тэмдэг яг ямар үйлдлийн үед эргэдэг вэ?", "Which steps turn the sign?"), truth(f"{a}*{{v}} + {b} {PY[s]} {d}", lambda v: OP[s](v, e), *near(e)))


@G.kind("find-the-mistake", 2, [(1, "<", 3, 2, "\\le", 9), (-5, "\\le", 4, 3, "<", 10), (-2, "<", 6, 4, "\\le", 14)])
def _(a, s, n, m, t, d):
    lo, hi = Q(n - d, m), Q(n - a, m)
    bad = f"{a} {s} {lin(-m, 0)} {t} {d}"
    return P(f"Марал ${a} {s} {back(n, -m)} {t} {d}$ тэнцэтгэл бишийн дунд хэсгээс ${n}$ хасаад ${bad}$ гэж бичив. Алдааг засаад шийдийг олоорой.", f"In ${a} {s} {back(n, -m)} {t} {d}$ Maral subtracted ${n}$ from the middle part and wrote ${bad}$. Correct the mistake and find the solution.", mid(lo, t, s, hi),
             [(mid(Q(-d, m), t, s, Q(-a, m)), "only-one-part"), (mid(lo, s, t, hi), "boundary", ("Тэмдэг бүр өөрийн захтай хамт байраа солино.", "Each sign moves together with its own end.")), (mid(-hi, s, t, -lo), "sign-lost"), (mid(Q(-d, m), t, s, hi), "only-one-part")],
             (f"${n}$-ийг гурван хэсгээс хасна: ${a-n} {s} {lin(-m, 0)} {t} {d-n}$. {W(-m, 'dat')} хуваана: {mid(lo, t, s, hi)}.".replace(f"${n}$-ийг", W(n, "acc")), f"Subtract ${n}$ from all three parts: ${a-n} {s} {lin(-m, 0)} {t} {d-n}$. Divide by $-{m}$: {mid(lo, t, s, hi)}."), ("Зөвхөн дунд хэсгийг өөрчилж болох уу?", "Is it allowed to change only the middle part?"), truth(f"And({a} {PY[s]} {n} - {m}*{{v}}, {n} - {m}*{{v}} {PY[t]} {d})", lambda v: OP[t](lo, v) and OP[s](v, hi), *near(lo, hi)))


@G.kind("find-the-mistake", 1, [(2, ">", 6), (-3, "\\ge", 4), (-5, ">", 1)])
def _(c, s, k):
    f = FLIP[s]
    m = f"|{lin(1, -c)}| {s} {k}"
    return P(f"Номин ${m}$ тэнцэтгэл бишийг $-{k} {s} {lin(1, -c)} {s} {k}$ гэж бичив. Зөв шийдийг олоорой.", f"Nomin wrote ${m}$ as $-{k} {s} {lin(1, -c)} {s} {k}$. Find the right solution.", oro(c - k, f, c + k, s),
             [(mid(c - k, f, f, c + k), "and-or-swapped"), (ge(s, c + k), "one-case-only"), (oro(-c - k, f, k - c, s), "sign-lost"), (oro(c - k, SOFT[f], c + k, SOFT[s]), "boundary")],
             (f"$-{k}$ нь ${k}$-аас их биш тул Номины бичлэг боломжгүй. ${lin(1, -c)} {f} -{k}$ эсвэл ${lin(1, -c)} {s} {k}$.".replace(f"${k}$-аас", W(k, "abl")), f"$-{k}$ is not more than ${k}$, so what Nomin wrote is impossible. ${lin(1, -c)} {f} -{k}$ or ${lin(1, -c)} {s} {k}$."), (f"{W(c, 'abl')} хол байгаа тоонууд хаана байрлах вэ?", f"Where are the numbers that are far from ${c}$?"), truth(f"Abs({{v}} - ({c})) {PY[s]} {k}", lambda v: OP[f](v, c - k) or OP[s](v, c + k), *near(c - k, c + k)))


@G.kind("find-the-mistake", 2, [(2, 1, 3, 11), (3, 2, 4, 19), (5, 3, 10, 20)])
def _(p, a, c, d):
    # p|x - a| + c = d ; wrong: p(x - a) + c = -d
    k = Q(d - c, p)
    good, bad = a - k, Q(-d - c, p) + a
    m = f"{p}|x - {a}| + {c} = {d}"
    return P(f"Тэмүүлэн ${m}$ тэгшитгэлийг шууд ${p}(x - {a}) + {c} = {d}$ эсвэл ${p}(x - {a}) + {c} = -{d}$ гэж салгав. Анхны тэгшитгэлийн зөв шийдүүдийг олоорой.", f"Temuulen split ${m}$ straight into ${p}(x - {a}) + {c} = {d}$ or ${p}(x - {a}) + {c} = -{d}$. Find the right solutions of the original equation.", two(a + k, good),
             [(two(a + k, bad), "split-before-isolating"), (two(a + k), "one-case-only"), (two(a + k, -a - k), "sign-lost"), (two(k, -k), "partial-answer")],
             (f"Эхлээд $|x - {a}| = {k}$. Дараа нь $x - {a} = {k}$ эсвэл $x - {a} = -{k}$. $x = {a+k}$, $x = {good}$.", f"First $|x - {a}| = {k}$. Then $x - {a} = {k}$ or $x - {a} = -{k}$. $x = {a+k}$, $x = {good}$."), ("Салгахын өмнө абсолют утга ганцаараа үлдсэн байх ёстой.", "The absolute value has to stand alone before splitting."), [f"Eq({p}*Abs({v} - {a}) + {c}, {d})" for v in (a + k, good)] + [f"Ne({p}*Abs({S(bad)} - {a}) + {c}, {d})"])


@G.kind("find-the-mistake", 2, [(7, 2, "<", 3), (1, 3, "\\ge", 10), (4, 1, "\\le", 6)])
def _(n, m, s, d):
    e = Q(n - d, m)
    r = FLIP[s]
    return P(f"Анужин ${back(n, -m)} {s} {d}$ тэнцэтгэл бишийн шийдийг тоон шулуунд зурагт үзүүлснээр дүрсэлжээ. Зураг буруу. Зөв шийдийг бичээрэй.", f"Anujin drew the solution of ${back(n, -m)} {s} {d}$ on the number line as shown. The drawing is wrong. Write the right solution.", ge(r, e),
             [(ge(s, e), "not-flipped", ("Зурагт яг үүнийг дүрсэлсэн байна.", "That is exactly what was drawn.")), (ge(SOFT[r], e), "boundary"), (ge(r, -e), "sign-lost") if e else (ge(r, 1), "arith"), (ge(r, Q(n + d, m)), "moved-without-sign")],
             (f"${lin(-m, 0)} {s} {d - n}$. {W(-m, 'dat')} хуваахад тэмдэг эргэнэ: {ge(r, e)}.", f"${lin(-m, 0)} {s} {d - n}$. Dividing by $-{m}$ turns the sign: {ge(r, e)}."), ("Зурагнаас нэг тоо аваад тэнцэтгэл бишид орлуулаарай.", "Take a number from the drawing and put it in the inequality."), truth(f"{n} - {m}*{{v}} {PY[s]} {d}", lambda v: OP[r](v, e), *near(e)), fig=ineq_line(int(e), s, int(e) - 5, int(e) + 5))


@G.kind("find-the-mistake", 1, [(2, 5), (-4, 3), (6, 1)])
def _(a, k):
    m = f"|{lin(1, -a)}| = -{k}"
    return P(f"Сүхээ ${m}$ тэгшитгэлийг бодоод $x = {a+k}$, $x = {a-k}$ гаргав. Зөв хариуг бичээрэй.", f"Sukhee solved ${m}$ and got $x = {a+k}$, $x = {a-k}$. Write the right answer.", NONE,
             [(two(a - k), "negative-absolute"), (two(a + k), "negative-absolute"), (two(a), "negative-absolute"), (ALL, "negative-absolute")],
             (f"$x = {a+k}$ үед зүүн тал ${k}$ болно, $-{k}$ биш. Абсолют утга сөрөг байж болохгүй.", f"For $x = {a+k}$ the left side is ${k}$, not $-{k}$. An absolute value cannot be negative."), ("Сүхээгийн олсон тоог орлуулж шалгаарай.", "Substitute the numbers Sukhee found."), [f"Ne(Abs({v} - ({a})), -{k})" for v in (a + k, a - k)])


@G.kind("find-the-mistake", 3, [(3, 7), (5, 9), (2, 8)])
def _(b, k):
    w = k - b
    return P(f"Дорж $|x + {b}| = |x| + {b}$ гэж үзээд $|x + {b}| = {k}$ тэгшитгэлээс $x = {w}$, $x = -{w}$ гэж гаргав. Зөв шийдүүдийг олоорой.", f"Dorj thought that $|x + {b}| = |x| + {b}$, and from $|x + {b}| = {k}$ he got $x = {w}$, $x = -{w}$. Find the right solutions.", two(w, -k - b),
             [(two(w, -w), "wrong-reason", (f"$x = -{w}$ утгыг анхны тэгшитгэлд орлуулаарай.", f"Put $x = -{w}$ into the original equation.")), (two(w), "one-case-only"), (two(k + b, -w), "sign-lost"), (two(k + b, -k - b), "sign-lost")],
             (f"$x + {b} = {k}$ эсвэл $x + {b} = -{k}$. $x = {w}$, $x = {-k-b}$. Сөрөг $x$-д $|x + {b}|$ ба $|x| + {b}$ тэнцүү биш.", f"$x + {b} = {k}$ or $x + {b} = -{k}$. $x = {w}$, $x = {-k-b}$. For negative $x$, $|x + {b}|$ and $|x| + {b}$ are not equal."), ("Дотоод илэрхийлэл бүхлээрээ хоёр утга авна.", "The whole inside takes two values."), [f"Eq(Abs({w} + {b}), {k})", f"Eq(Abs({-k-b} + {b}), {k})", f"Ne(Abs(-{w} + {b}), {k})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Зай, завсар, тооллогыг хамтад нь ашиглана.", "Use distance, intervals and counting together."),
         ("Хэд хэдэн нөхцөлийг нэгтгэж, абсолют утгыг зай гэж ашиглах.", "Combine conditions and use the absolute value as a distance."),
         ("Тоон шулуун зураад төв, зай, захыг тэмдэглэнэ.", "Draw a number line and mark the centre, the distance and the ends."))


@H.kind("multi-step", 3, [(1, 4, 2, 1, ">", 3), (-2, 5, 3, -1, "\\le", 2), (3, 6, -2, 4, "<", 2)])
def _(a, k, m, b, s, d):
    lo, hi = Q(a - k), Q(a + k)
    e, r = Q(d - b, m), (s if m > 0 else FLIP[s])
    assert lo < e < hi
    j = f"|{lin(1, -a)}| \\le {k}", (f"{lin(m, b)} {s} {d}" if m > 0 else f"{back(b, m)} {s} {d}")
    up = r in (">", "\\ge")
    g = mid(e, FLIP[r], "\\le", hi) if up else mid(lo, "\\le", r, e)
    o = mid(lo, "\\le", "\\le" if r == ">" else "<", e) if up else mid(e, "<" if r == "\\le" else "\\le", "\\le", hi)
    return P(f"${j[0]}$ ба ${j[1]}$ нөхцөлийг зэрэг хангах бүх $x$-ийг олоорой.", f"Find every $x$ that satisfies both ${j[0]}$ and ${j[1]}$.", g,
             [(o, "wrong-side"), (mid(lo, "\\le", "\\le", hi), "partial-answer", ("Энэ нь зөвхөн эхний нөхцөл.", "That is only the first condition.")), (ge(r, e), "partial-answer", ("Энэ нь зөвхөн хоёр дахь нөхцөл.", "That is only the second condition.")), (mid(e, SOFT[FLIP[r]], "\\le", hi) if up else mid(lo, "\\le", SOFT[r], e), "boundary")],
             (f"Эхнийх нь {mid(lo, chr(92)+'le', chr(92)+'le', hi)}, хоёр дахь нь {ge(r, e)}. Давхцах хэсэг нь {g}.", f"The first gives {mid(lo, chr(92)+'le', chr(92)+'le', hi)} and the second {ge(r, e)}. They overlap in {g}."), ("Хоёр шийдийг нэг тоон шулуунд зураад давхцах хэсгийг хараарай.", "Draw both solutions on one number line and look at the overlap."),
             truth(f"And(Abs({{v}} - ({a})) <= {k}, {m}*{{v}} + ({b}) {PY[s]} {d})", lambda v: lo <= v <= hi and OP[r](v, e), *near(lo, e, hi)))


@H.kind("multi-step", 3, [(4, 3), (-2, 5), (10, 6)])
def _(a, k):
    n = 2 * k + 1
    N = lambda v: f"${v}$"
    m = f"|{lin(1, -a)}| \\le {k}"
    return P(f"${m}$ тэнцэтгэл бишийн бүх бүхэл шийдийн нийлбэрийг олоорой.", f"Find the sum of all integer solutions of ${m}$.", N(n * a),
             [(N(n), "partial-answer", ("Энэ нь шийдийн тоо, нийлбэр нь биш.", "That is how many solutions there are, not their sum.")), (N(2 * a), "partial-answer", ("Зөвхөн хоёр захын тоог нэмжээ.", "Only the two end numbers were added.")), (N((n - 1) * a), "one-step-off", ("Төвийн тоог орхисон байж магадгүй.", "The middle number may have been left out.")), (N(-n * a), "sign-lost")],
             (f"Шийдүүд {W(a-k, 'abl')} ${a+k}$ хүртэл, нийт ${n}$ тоо. Төвөөс ижил зайд байх хос бүрийн дундаж ${a}$. Нийлбэр ${n} \\cdot {br(a)} = {n*a}$.", f"The solutions run from ${a-k}$ to ${a+k}$, ${n}$ numbers in all. Each pair equally far from the centre has mean ${a}$. The sum is ${n} \\cdot {br(a)} = {n*a}$."),
             ("Захын хоёр тоог хослуулж нэмээд үзээрэй.", "Try adding the two end numbers as a pair."), [f"Eq({'+'.join(f'({v})' for v in range(a-k, a+k+1))}, {n*a})"])


@H.kind("figure", 3, [(60, 3, 6, 60), (50, 4, 8, 50), (20, 3, 6, 40)])
def _(v, t0, end, r):
    d = Q(2 * r, v)
    mk = lambda xl, yl: plane(x=(0, end), y=(0, v * t0), data=True, xStep=1, yStep=v, xLabel=xl, yLabel=yl, paths=[[(0, v * t0), (t0, 0), (end, v * (end - t0))]])
    N = lambda q: (f"${dec(q)}$ цаг", f"${dec(q)}$ hours")
    return P(f"Машин хотыг дайран өнгөрөв. График хот хүртэлх зайг хугацаагаар харуулна. Машин хотоос ${r}$ км-ээс хэтрэхгүй зайд нийт хэдэн цаг байсан бэ?", f"A car drove through a town. The graph shows its distance from the town over time. For how many hours in all was the car at most ${r}$ km from the town?", N(d),
             [(N(d / 2), "one-case-only", ("Хотод ойртох ба холдох хугацааг хоёуланг нь тооцно.", "Count the time before the town and after it.")), (N(end - d), "wrong-side", ("Энэ нь хол байсан хугацаа.", "That is the time it was farther away.")), (N(t0), "wrong-reason", ("Энэ нь хотод хүрсэн цаг.", "That is when it reached the town.")), (N(d + 1), "arith")],
             (f"Хурд нь ${v}$ км/ц. ${v}|t - {t0}| \\le {r}$, $|t - {t0}| \\le {dec(d/2)}$, завсрын урт ${dec(d)}$ цаг.", f"The speed is ${v}$ km/h. ${v}|t - {t0}| \\le {r}$, $|t - {t0}| \\le {dec(d/2)}$, and the interval is ${dec(d)}$ hours long."), (f"График ${r}$ км-ийн өндөрт хэдэн удаа хүрэх вэ?", f"How many times does the graph reach the height ${r}$ km?"),
             [f"Eq({v}*Abs({S(t0 - d/2)} - {t0}), {r})", f"Eq({v}*Abs({S(t0 + d/2)} - {t0}), {r})", f"Eq({S(t0 + d/2)} - {S(t0 - d/2)}, {S(d)})"], fig=(mk("Цаг", "Км"), mk("Hours", "Km")))


@H.kind("reverse", 3, [(2, 3, 1), (-5, -1, 2), (4, 6, 3)])
def _(b, d, p):
    # p|x + b| + k = d has no solution when k > d
    m = f"|{lin(1, b)}|"
    e = f"{'' if p == 1 else p}{m} + k = {d}"
    K = lambda s, v: f"$k {s} {v}$"
    return P(f"${e}$ тэгшитгэл шийдгүй байх бүх $k$-г олоорой.", f"Find every $k$ for which ${e}$ has no solution.", K(">", d),
             [(K("<", d), "wrong-side"), (K("\\ge", d), "boundary", ("Тэнцүү үед нэг шийд үлдэнэ.", "With equality one solution is left.")), (K("=", d), "boundary", ("Энэ үед яг нэг шийдтэй.", "Then there is exactly one solution.")), (K(">", 0) if d != 0 else K(">", 1), "wrong-reason", ("Тэгшитгэлийн баруун талын тоог тооцоогүй байна.", "The number on the right side was not used."))],
             (f"${'' if p == 1 else p}{m} = {d} - k$. Баруун тал сөрөг бол шийдгүй: ${d} - k < 0$, $k > {d}$.", f"${'' if p == 1 else p}{m} = {d} - k$. There is no solution when the right side is negative: ${d} - k < 0$, $k > {d}$."), ("Абсолют утга ямар тоотой тэнцүү байж болохгүй вэ?", "What can an absolute value never equal?"), truth(f"{d} - {{v}} < 0", lambda v: v > d, *near(d)))


@H.kind("reverse", 3, [(2, 5, 9, 2), (-3, 4, 6, 5), (-1, 7, -10, 2)])
def _(a, p, b, q):
    s = {a + p, a - p} & {b + q, b - q}
    assert len(s) == 1
    x = s.pop()
    al = [v for v in (a + p, a - p, b + q, b - q) if v != x]
    o = lambda v: f"$x = {v}$"
    return P(f"$x$ тоо {W(a, 'abl')} ${p}$ нэгж, {W(b, 'abl')} ${q}$ нэгж зайд байна. $x$-ийг олоорой.", f"The number $x$ is ${p}$ units from ${a}$ and ${q}$ units from ${b}$. Find $x$.", o(x),
             [(o(v), "partial-answer", ("Энэ тоо зөвхөн нэг нөхцөлийг хангана.", "This number satisfies only one of the conditions.")) for v in al] + [(o(-x), "sign-lost")],
             (f"$|{lin(1, -a)}| = {p}$ үед $x = {a+p}$ эсвэл $x = {a-p}$. $|{lin(1, -b)}| = {q}$ үед $x = {b+q}$ эсвэл $x = {b-q}$. Хоёуланд нь байгаа нь ${x}$.", f"$|{lin(1, -a)}| = {p}$ gives $x = {a+p}$ or $x = {a-p}$. $|{lin(1, -b)}| = {q}$ gives $x = {b+q}$ or $x = {b-q}$. The number in both is ${x}$."), ("Нөхцөл тус бүрд хоёр тоо тохирно.", "Two numbers fit each condition."), [f"Eq(Abs({x} - ({a})), {p})", f"Eq(Abs({x} - ({b})), {q})"])


@H.kind("multi-step", 3, [(-4, 3, 1, "max"), (-2, 9, 4, "min"), (-7, 2, -1, "max")])
def _(lo, hi, a, w):
    ends = (abs(lo - a), abs(hi - a))
    g = max(ends) if w == "max" else 0
    q = ("хамгийн их", "greatest") if w == "max" else ("хамгийн бага", "smallest")
    N = lambda v: f"${v}$"
    m = f"|{lin(1, -a)}|"
    oth = [(N(min(ends)), "partial-answer", ("Нөгөө захыг ч шалгаарай." if w == "max" else "Завсрын доторх тоонуудыг ч шалгаарай.", "Check the other end too." if w == "max" else "Check the numbers inside the interval too."))]
    if w == "max":
        oth += [(N(-g), "negative-absolute"), (N(max(abs(lo), abs(hi)) + abs(a) + 1), "arith"), (N(0), "wrong-side", ("Энэ нь хамгийн бага утга.", "That is the smallest value."))]
    else:
        oth += [(N(lo - a), "negative-absolute"), (N(max(ends)), "wrong-side", ("Энэ нь хамгийн их утга.", "That is the greatest value.")), (N(a), "partial-answer", ("Энэ нь $x$-ийн утга, абсолют утгынх биш.", "That is the value of $x$, not of the absolute value."))]
    ex = (f"$|{lo} {sg(-a)}| = {ends[0]}$, $|{hi} {sg(-a)}| = {ends[1]}$. {W(a, 'abl')} хамгийн хол цэг нь зах дээр байна: ${g}$.", f"$|{lo} {sg(-a)}| = {ends[0]}$, $|{hi} {sg(-a)}| = {ends[1]}$. The point farthest from ${a}$ is an end, so the answer is ${g}$.") if w == "max" else (f"$x = {a}$ завсарт байгаа тул ${m} = 0$ болж чадна. Үүнээс бага абсолют утга байхгүй.", f"$x = {a}$ lies in the interval, so ${m} = 0$ is possible. No absolute value is smaller.")
    return P(f"${lo} \\le x \\le {hi}$ үед ${m}$-ийн {q[0]} утгыг олоорой.", f"Find the {q[1]} value of ${m}$ for ${lo} \\le x \\le {hi}$.", N(g), oth, ex, (f"${m}$ нь $x$ тооноос ямар тоо хүртэлх зай вэ?", f"${m}$ is the distance from $x$ to which number?"),
             [f"Eq(Max(Abs({lo} - ({a})), Abs({hi} - ({a}))), {g})"] if w == "max" else [f"Eq(Abs({a} - ({a})), 0)", f"And({lo} <= {a}, {a} <= {hi})"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хоёр абсолют утгатай, шийдээ шалгах шаардлагатай бодлого.", "Problems with two absolute values, or with solutions that must be checked."),
         ("Абсолют утгыг зай гэж ойлгож, шинэ хэлбэрийн тэгшитгэлд ашиглах.", "Use the distance meaning of absolute value in new kinds of equation."),
         ("Хоёр тохиолдолд салгаад олсон тоо бүрээ анхны тэгшитгэлд орлуулна.", "Split into cases, then put every number you find into the original equation."))


@X.kind("multi-step", 5, [(2, -1, 1, 4), (3, 2, 1, -8), (2, 5, 1, -2)])
def _(a, b, c, d):
    u, v = Q(d - b, a - c), Q(-d - b, a + c)
    e = f"|{lin(a, b)}| = |{lin(c, d)}|"
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", two(u, v),
             [(two(u), "one-case-only"), (two(v), "one-case-only"), (two(u, -v), "sign-lost"), (two(-u, -v), "sign-lost")],
             (f"${lin(a, b)} = {lin(c, d)}$ үед $x = {rat(u)}$. ${lin(a, b)} = {lin(-c, -d)}$ үед $x = {rat(v)}$.", f"${lin(a, b)} = {lin(c, d)}$ gives $x = {rat(u)}$. ${lin(a, b)} = {lin(-c, -d)}$ gives $x = {rat(v)}$."), ("Абсолют утга нь тэнцүү хоёр тоо хоорондоо ямар холбоотой вэ?", "How are two numbers with the same absolute value related?"), [f"Eq(Abs({a}*{S(z)} + ({b})), Abs({c}*{S(z)} + ({d})))" for z in (u, v)])


@X.kind("multi-step", 5, [(1, 5), (-2, 4), (-6, -3)])
def _(a, b):
    k = b - a
    n = k + 1
    N = lambda v: f"${v}$"
    e = f"|{lin(1, -a)}| + |{lin(1, -b)}| = {k}"
    return P(f"${e}$ тэгшитгэлийг нийт хэдэн бүхэл тоо хангах вэ?", f"How many integers satisfy ${e}$?", N(n),
             [(N(2), "partial-answer", ("Хоёр захын хоорондох тоонуудыг ч шалгаарай.", "Check the numbers between the two ends too.")), (N(k), "one-step-off"), (N(k - 1), "one-step-off", ("Захын тоонууд ч тэгшитгэлийг хангана.", "The end numbers satisfy the equation too.")), (N(1), "partial-answer"), (N(n + 1), "one-step-off")],
             (f"$x$-ээс ${a}$ ба ${b}$ хүртэлх зайн нийлбэр ${k}$. Энэ нь тэр хоёрын хоорондох зай тул $x$ тэдний хооронд байна: ${a} \\le x \\le {b}$. Нийт ${n}$ бүхэл тоо.", f"The distances from $x$ to ${a}$ and to ${b}$ add up to ${k}$. That is the distance between those two, so $x$ lies between them: ${a} \\le x \\le {b}$. That makes ${n}$ integers."),
             ("Хоёр абсолют утгыг хоёр зай гэж уншаарай.", "Read the two absolute values as two distances."), truth(f"Eq(Abs({{v}} - ({a})) + Abs({{v}} - ({b})), {k})", lambda v: a <= v <= b, *range(a - 1, b + 2)))


@X.kind("multi-step", 5, [(2, -7, 1, -5), (3, -2, 1, -4), (1, -1, 2, -5)])
def _(a, b, c, d):
    cand = [Q(d - b, a - c), Q(-d - b, a + c)]
    ok = [z for z in cand if c * z + d >= 0]
    no = [z for z in cand if z not in ok]
    e = f"|{lin(a, b)}| = {lin(c, d)}"
    if ok:
        g, w = two(*ok), [(two(*cand), "wrong-reason", ("Олсон хоёр тоогоо анхны тэгшитгэлд орлуулж шалгаарай.", "Put both numbers you found into the original equation.")), (two(*no), "wrong-reason", ("Энэ тоонд баруун тал сөрөг болно.", "For this number the right side is negative.")), (NONE, "partial-answer", ("Олсон тоонуудын нэг нь тэгшитгэлийг хангана.", "One of the numbers found does satisfy the equation."))]
    else:
        g, w = NONE, [(two(*cand), "wrong-reason", ("Олсон хоёр тоогоо анхны тэгшитгэлд орлуулж шалгаарай.", "Put both numbers you found into the original equation.")), (two(cand[0]), "wrong-reason", ("Энэ тоонд баруун тал сөрөг болно.", "For this number the right side is negative.")), (two(cand[1]), "wrong-reason", ("Энэ тоонд баруун тал сөрөг болно.", "For this number the right side is negative."))]
    val = lambda z: rat(c * z + d)
    end = (f"Баруун тал $x = {rat(no[0])}$ үед ${val(no[0])}$ тул энэ нь шийд биш.", f"For $x = {rat(no[0])}$ the right side is ${val(no[0])}$, so it is not a solution.") if ok else (f"Баруун тал ${val(cand[0])}$ ба ${val(cand[1])}$ буюу хоёулаа сөрөг тул шийдгүй.", f"The right side is ${val(cand[0])}$ and ${val(cand[1])}$, both negative, so there is no solution.")
    return P(f"${e}$ тэгшитгэлийг бодоорой.", f"Solve ${e}$.", g, w,
             (f"Хоёр тохиолдлоос $x = {rat(cand[0])}$ ба $x = {rat(cand[1])}$ гарна. {end[0]}", f"The two cases give $x = {rat(cand[0])}$ and $x = {rat(cand[1])}$. {end[1]}"), ("Баруун тал сөрөг байж болох уу?", "Can the right side be negative?"),
             [f"Eq(Eq(Abs({a}*{S(z)} + ({b})), {c}*{S(z)} + ({d})), {z in ok})" for z in cand])


@X.kind("multi-step", 5, [(5, 2), (6, 4), (3, 5)])
def _(a, k):
    sol = sorted({s * v for v in (a + k, a - k) if v >= 0 for s in (1, -1)}, reverse=True)
    L = lambda v: "$" + ",\\ ".join(f"x = {z}" for z in sorted(set(v), reverse=True)) + "$"
    inner = f"$|x| = {a+k}$ эсвэл $|x| = {a-k}$", f"$|x| = {a+k}$ or $|x| = {a-k}$"
    neg = a - k < 0
    return P(f"$||x| - {a}| = {k}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of $||x| - {a}| = {k}$.", L(sol),
             [(L([a + k, a - k]), "one-case-only", ("$|x|$ бас хоёр тохиолдолтой, гэхдээ сөрөг байж болохгүй.", "$|x|$ has two cases as well, but it cannot be negative.")), (L([a + k]), "one-case-only"), (L([a + k, k - a, a - k, -a - k]) if neg else L([a + k, -a - k]), "negative-absolute" if neg else "one-case-only"), (L([a - k, k - a]), "partial-answer")],
             (f"{inner[0]}. " + ("Хоёр дахь нь боломжгүй." if neg else "Тус бүр хоёр шийд өгнө."), f"{inner[1]}. " + ("The second is impossible." if neg else "Each gives two solutions.")), ("Гадна талын абсолют утгаас эхлээрэй.", "Start with the outer absolute value."), [f"Eq(Abs(Abs({z}) - {a}), {k})" for z in sol] + [f"Ne(Abs(Abs({abs(a-k)+1}) - {a}), {k})"])


PARTS = [A, B, C, D, E, G_, G, H, X]
