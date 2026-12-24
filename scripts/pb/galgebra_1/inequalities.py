# -*- coding: utf-8 -*-
"""Algebra 1 · Linear inequalities.

Skill: solve inequalities in one variable, "and" / "or" pairs, equations and
inequalities with an absolute value, and use them to describe every value that
a real condition or an unknown coefficient may take.
What goes wrong: the sign is not turned on multiplying or dividing by a negative
(or by a letter whose sign is unknown), the end number is kept or dropped
without checking, "or" is written as one interval, one case of an absolute value
is lost, a root that fails the original equation is kept, an impossible
condition is solved as if it were an ordinary one.
Can do it: reads |x - a| as a distance, works backwards from a solution set to a
coefficient, and tests one number inside, one outside and the end itself.
No graphs of lines here: functions come later in the course.
"""
import math
import re

from bank_kit import WHY, F, P, Part, W, _named, big, br, dec, geo_fig, lin, polygon, rat, S, seg, sg, table
from sympy import Rational as Q

UNIT, PREFIX = "inequalities", "alg1-in"
TITLE = ("Шугаман тэнцэтгэл биш", "Linear Inequalities")
BLURB = ("Тэнцэтгэл биш бодох, «ба», «эсвэл» нөхцөл, абсолют утгатай тэгшитгэл ба тэнцэтгэл биш, параметр, бодит нөхцөлийн загвар.",
         "Solving inequalities, “and” and “or” conditions, absolute value equations and inequalities, unknown coefficients and real conditions.")
MASTERY = {
    "skill": ("Нэг хувьсагчтай, нийлмэл, абсолют утгатай тэнцэтгэл бишийг бодож, өгсөн шийдээс коэффициентийг нь олж, бодит нөхцөлийг тэнцэтгэл бишээр бичнэ.",
              "Solve one-variable, compound and absolute value inequalities, work back from a solution to a coefficient, and write real conditions as inequalities."),
    "mistakes": [
        ("Сөрөг тоогоор үржүүлэх, хуваахдаа тэмдгийг эргүүлэхгүй орхих.", "Not turning the sign when multiplying or dividing by a negative number."),
        ("Тэмдэг нь мэдэгдэхгүй үсгээр үржүүлэх, хуваах.", "Multiplying or dividing by a letter whose sign is not known."),
        ("Захын тоо шийдэд орох эсэхийг шалгахгүй байх.", "Not checking whether the end number belongs to the solution."),
        ("«Эсвэл» нөхцөлийг нэг давхар тэнцэтгэл биш болгож бичих.", "Writing an “or” condition as one double inequality."),
        ("Абсолют утгын хоёр тохиолдлын нэгийг орхих, эсвэл илүү шийдийг хасахгүй байх.", "Leaving out one case of an absolute value, or keeping a root that does not fit."),
    ],
    "canDo": ("$|x - a|$ илэрхийллийг зай гэж уншиж, шийд нь мэдэгдэж байгаа тэнцэтгэл бишийн коэффициентийг олж, хариугаа завсрын дотор, гадна ба захын тоогоор шалгана.",
              "Reads $|x - a|$ as a distance, finds an unknown coefficient from a known solution, and checks with a number inside, a number outside and the end itself."),
}
WHY.update({
    "not-flipped": ("Сөрөг тоогоор үржүүлэх, хуваахад тэмдэг эргэнэ.", "Multiplying or dividing by a negative number turns the sign around."),
    "flipped-needlessly": ("Энд тэмдэг эргэх шалтгаан алга. Нэг тоо авч шалгаарай.", "There is no reason to turn the sign here. Test one number."),
    "boundary": ("Захын тоо шийдэд орох эсэхийг анхны нөхцөлд орлуулж шалгаарай.", "Put the end number into the original condition to see whether it belongs."),
    "wrong-side": ("Шийд нөгөө талд нь байна. Нэг тоо авч шалгаарай.", "The solutions are on the other side. Test one number."),
    "sign-lost": ("Тооцоонд нэг тэмдэг алдагджээ.", "A sign was lost in the working."),
    "moved-without-sign": ("Гишүүнийг нөгөө талд шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "A term changes its sign when it moves to the other side."),
    "one-case-only": ("Абсолют утга хоёр тохиолдолтой. Нэгийг нь орхижээ.", "An absolute value has two cases. One of them is missing."),
    "and-or-swapped": ("«Ба», «эсвэл» хоёрыг сольжээ. Нэг тоо авч шалгаарай.", "“And” and “or” are mixed up. Test one number."),
    "partial-answer": ("Энэ бол бодолтын дундах тоо. Асуултыг дахин уншаарай.", "That is a number from the middle of the working. Read the question again."),
    "one-step-off": ("Нэгээр зөрсөн байна. Захын тоог шалгаарай.", "Out by one. Check the end numbers."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-reason": ("Хэдэн тоо авч анхны нөхцөлд шалгаж үзээрэй.", "Test a few numbers in the original condition."),
    "same-answer": ("Энэ бол алдаатай бодолтын хариу хэвээрээ.", "That is still the answer of the wrong working."),
})
FLIP = {"<": ">", ">": "<", "\\le": "\\ge", "\\ge": "\\le"}
PY = {"<": "<", ">": ">", "\\le": "<=", "\\ge": ">="}
SOFT = {"<": "\\le", ">": "\\ge", "\\le": "<", "\\ge": ">"}
NONE, ALL = ("шийдгүй", "no solution"), ("дурын тоо", "any number")
OP = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "\\le": lambda a, b: a <= b, "\\ge": lambda a, b: a >= b}


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def ge(s, v, x="x"):
    return f"${x} {s} {rat(v)}$"


def mid(a, s, t, b, x="x", f=rat):
    """a (s) x (t) b as one double inequality."""
    return f"${f(a)} {s} {x} {t} {f(b)}$"


def oro(a, s, b, t, x="x"):
    return f"${x} {s} {rat(a)}$ эсвэл ${x} {t} {rat(b)}$", f"${x} {s} {rat(a)}$ or ${x} {t} {rat(b)}$"


def two(*v):
    """Two roots, the larger first, so that a reordering is not a different option."""
    return "$" + ",\\ ".join(f"x = {rat(q)}" for q in sorted({Q(z) for z in v}, reverse=True)) + "$"


def ab_(a, b, p="a", q="b"):
    return f"${p} = {rat(a)},\\ {q} = {rat(b)}$"


def truth(cond, inside, *ends, skip=()):
    """Checks: cond ({v} for the number) holds exactly where inside(v) does, at, near and far from every end."""
    pts = sorted({Q(e) + d for e in ends for d in (Q(-1, 3), 0, Q(1, 3))} | {Q(-97), Q(-11, 2), Q(0), Q(13, 2), Q(97)})
    return [f"Eq({cond.format(v='(' + S(v) + ')')}, {bool(inside(v))})" for v in pts if v not in skip]


# --- figures ----------------------------------------------------------------
def _nl(lo, hi, pieces, y0=0.0, tag="", side=0):
    """One number line with coloured pieces (a, closed, b, closed); a or b None runs to the arrow. a == b is a dot.
    side: the piece of an open ring that carries its number, 0 the lowest, 8 the highest."""
    k, r = 10 / (hi - lo), 0.2
    pts, objs, dots = [], [], []
    put = lambda i, x, y=0.0, label="": pts.append((tag + i, x, y + y0, label))
    line = lambda i, j, **kw: objs.append({"kind": "segment", "from": tag + i, "to": tag + j, **kw})
    ray = lambda i, j, **kw: objs.append({"kind": "ray", "from": tag + i, "to": tag + j, **kw})
    opens = sorted({e for a, ca, b, cb in pieces for e, c in ((a, ca), (b, cb)) if e is not None and not c})
    put("L", lo * k), put("R", hi * k)
    prev = "L"
    for m, e in enumerate(opens):
        put(f"gl{e}", e * k - r), put(f"gr{e}", e * k + r)
        ray(f"gl{e}", "L") if m == 0 else line(prev, f"gl{e}")
        prev = f"gr{e}"
    if opens:
        ray(prev, "R")
    else:
        objs.append({"kind": "line", "from": tag + "L", "to": tag + "R"})
    for m in range(lo, hi + 1):
        if m in opens:
            continue
        put(f"a{m}", m * k, -0.16), put(f"b{m}", m * k, 0.16), put(f"c{m}", m * k - 0.1), put(f"d{m}", m * k + 0.1)
        line(f"a{m}", f"b{m}"), line(f"c{m}", f"d{m}", label=str(m).replace("-", "−"))
    for m, (a, ca, b, cb) in enumerate(pieces):
        for i, e, c in (("s", a, ca), ("e", b, cb)):
            if e is not None and c:
                put(f"{i}{m}", e * k), put(f"dot{i}{m}", e * k, 0, " "), dots.append(f"{tag}dot{i}{m}")
        if a is not None and a == b:
            continue
        f = f"s{m}" if ca else f"gr{a}"
        t = f"e{m}" if cb else f"gl{b}"
        if a is None:
            ray(t, "L", color="accent")
        elif b is None:
            ray(f, "R", color="accent")
        else:
            line(f, t, color="accent")
    for e in opens:
        for i in range(16):
            w = 2 * math.pi * (i - 0.5) / 16 - math.pi / 2
            put(f"o{e}_{i}", e * k + r * math.cos(w), r * math.sin(w))
        for i in range(16):
            line(f"o{e}_{i}", f"o{e}_{(i+1) % 16}", **({"label": str(e).replace("-", "−")} if i == side else {}))
    used = {o[z] for o in objs for z in ("from", "to")} | set(dots)
    return [p for p in pts if p[0] in used], objs, dots


def nl(lo, hi, *pieces):
    pts, objs, dots = _nl(lo, hi, pieces)
    pts.append(("up", lo * 10 / (hi - lo), 0.5, ""))
    return _named(pts, objs, [p[0] for p in pts if p[0] not in dots], 120)


def nl2(lo, hi, top, low):
    """Two number lines with one scale, one above the other."""
    u, v = _nl(lo, hi, top, 1.9, "p", 8), _nl(lo, hi, low, 0.0, "q")
    pts = u[0] + v[0] + [("up", lo * 10 / (hi - lo), 2.4, "")]
    dots = u[2] + v[2]
    return _named(pts, u[1] + v[1], [p[0] for p in pts if p[0] not in dots], 190)


def marks(lo, hi, letters, numbers=None):
    """A number line in unit steps with lettered points; only the listed numbers are written (all by default)."""
    k = 10 / (hi - lo)
    pts, objs, hide = [], [], []

    def put(i, x, y=0.0, label=""):
        pts.append((i, x * k, y, label))
        if not label:
            hide.append(i)
    put("L_", lo), put("R_", hi), put("up_", lo, 0.6)
    objs.append({"kind": "line", "from": "L_", "to": "R_"})
    for m in range(lo, hi + 1):
        put(f"t{m}", m, -0.16), put(f"u{m}", m, 0.16)
        objs.append({"kind": "segment", "from": f"t{m}", "to": f"u{m}"})
        if numbers is None or m in numbers:
            put(f"v{m}", m - 0.1 / k), put(f"w{m}", m + 0.1 / k)
            objs.append({"kind": "segment", "from": f"v{m}", "to": f"w{m}", "label": str(m).replace("-", "−")})
    for L, v in letters:
        put(L, v, 0.0, L)
    return _named(pts, objs, hide, 120)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Нэг хувьсагчтай тэнцэтгэл биш", "Inequalities in one variable"),
         ("Тэгшитгэл шиг бодно. Сөрөг тоогоор үржүүлэх, хуваахад л тэмдэг эргэнэ.", "Work as with an equation. The sign turns only when multiplying or dividing by a negative number."),
         ("Тэнцэтгэл биш бодох ба шийдээс нь коэффициентийг олох.", "Solve inequalities and find a coefficient from a known solution."),
         ("Шийдийн нэг тоо, шийдээс гадуурх нэг тоог анхны тэнцэтгэл бишид орлуулж шалгана.", "Test one number from the solution and one from outside it in the original inequality."))


@A.kind("direct", 1, [(7, ">", 3, 2, 5), (-4, "\\le", 2, 3, 4), (5, "<", -1, 3, 2)])
def _(m, s, b, p, q):
    # m (s) b - px/q
    e = Q((b - m) * q, p)
    fr = F(f"{p}x", q)
    t = f"{m} {s} {b} - {fr}"
    return P(f"${t}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${t}$.", ge(s, e),
             [(ge(FLIP[s], e), "flipped-needlessly", ("$x$-тэй гишүүнийг шилжүүлэхэд хасах тэмдэг арилна. Дараа нь тэмдэг эргүүлэх шаардлагагүй.", "The minus sign disappears when the $x$ term is moved, so after that there is nothing to turn.")),
              (ge(s, -e), "sign-lost"), (ge(s, Q(b - m, p)), "partial-answer", ("Бутархайн хуваарийг тооцоогүй байна.", "The denominator of the fraction was left out."))],
             (f"$x$-тэй гишүүнийг зүүн талд, тоог баруун талд шилжүүлнэ: ${fr} {s} {b - m}$. ${F(q, p)}$ бутархайгаар үржүүлбэл $x {s} {rat(e)}$.", f"Move the $x$ term to the left and the number to the right: ${fr} {s} {b - m}$. Multiply by ${F(q, p)}$: $x {s} {rat(e)}$."),
             ("$x$-тэй гишүүнийг коэффициент нь эерэг болох талд шилжүүлээрэй.", "Move the $x$ term to the side where its coefficient is positive."),
             truth(f"{m} {PY[s]} {b} - {p}*{{v}}/{q}", lambda v: OP[s](v, e), e))


@A.kind("compare", 1, [("5 - 2{}", "5-2*({})", ">", ("$-2$-оор үржүүлэхэд тэмдэг эргэнэ. Харин $5$-ыг нэмэхэд өөрчлөгдөхгүй.", "Multiplying by $-2$ turns the sign. Adding $5$ does not change it.")),
                       ("\\frac{{{}}}{{3}} - 4", "Rational(1,3)*({})-4", "<", ("$3$ эерэг тул хуваахад тэмдэг эргэхгүй. $4$-ийг хасахад ч өөрчлөгдөхгүй.", "Dividing by the positive number $3$ keeps the sign, and so does subtracting $4$.")),
                       ("-7 - \\frac{{{}}}{{2}}", "-7-Rational(1,2)*({})", ">", ("$-2$-т хуваахад тэмдэг эргэнэ. Харин $7$-г хасахад өөрчлөгдөхгүй.", "Dividing by $-2$ turns the sign. Subtracting $7$ does not change it."))])
def _(t, py, s, why):
    a, b = t.format("a"), t.format("b")
    return P(f"$a < b$ байна. ${a}$ ба ${b}$ илэрхийллийг жишиж, хооронд нь тавих тэмдгийг ($<$, $>$ эсвэл $=$) бичээрэй.", f"It is known that $a < b$. Compare ${a}$ with ${b}$ and write the sign that goes between them: $<$, $>$ or $=$.",
             f"${s}$", [(f"${FLIP[s]}$", "not-flipped" if s == ">" else "flipped-needlessly", why), ("$=$", "wrong-reason", ("$a$ ба $b$ өөр тоо тул хоёр утга ч өөр.", "$a$ and $b$ are different numbers, so the two values differ.")),
                        (("тодорхойлох боломжгүй", "it cannot be decided"), "wrong-reason", ("$a < b$ нөхцөл хангалттай. Үйлдэл бүр тэмдгийг хэрхэн өөрчлөхийг мөрдөөрэй.", "Knowing $a < b$ is enough. Follow what each step does to the sign."))],
             (f"{why[0]} Иймд ${a} {s} {b}$.", f"{why[1]} So ${a} {s} {b}$."), ("$a < b$ гэдгээс эхэлж нэг нэг үйлдэл хийгээрэй.", "Start from $a < b$ and do one step at a time."),
             [f"{py.format(p)} {s} {py.format(q)}" for p, q in ((1, 2), (-5, 3), (-9, -4))])


@A.kind("figure", 2, [(2, -5), (-3, 4), (-2, -5)])
def _(a, b):
    val = {"a": a, "b": b, "-a": -a, "-b": -b}
    o = sorted(val, key=val.get)
    ch = lambda q: "$" + " < ".join(q) + "$"
    assert len(set(val.values())) == 4
    return P("Тоон шулуунд $a$ ба $b$ тоог тэмдэглэжээ. $a$, $b$, $-a$, $-b$ тоонуудыг бага тооноос нь эхлэн $<$ тэмдгээр холбож бичээрэй.", "The numbers $a$ and $b$ are marked on the number line. Write $a$, $b$, $-a$, $-b$ as one chain with the sign $<$, starting from the smallest.",
             ch(o), [(ch(o[::-1]), "wrong-side", ("Их тооноос нь эхэлжээ. Тоон шулууны зүүн талын тоо бага.", "This starts from the largest. On a number line the smaller number is on the left.")),
                     (ch([o[0], o[2], o[1], o[3]]), "sign-lost", ("Тэгд ойр хоёр тоо байраа сольжээ. Аль нь тэгээс зүүн талд байгааг хараарай.", "The two numbers nearest to zero are swapped. See which one is to the left of zero.")),
                     (ch([o[3], o[1], o[2], o[0]]), "sign-lost", ("Тэгээс хол хоёр тоо байраа сольжээ. Аль нь тэгээс зүүн талд байгааг хараарай.", "The two numbers farthest from zero are swapped. See which one is to the left of zero."))],
             (f"Эсрэг тоо нь тэгийн нөгөө талд ижил зайд байна. Зүүнээс баруун тийш: {ch(o)}.", f"The opposite number is on the other side of zero, at the same distance. From left to right: {ch(o)}."),
             ("$-a$ ба $-b$ тоог зураг дээр өөрөө тэмдэглээрэй.", "Mark $-a$ and $-b$ on the picture yourself."), [f"{val[p]} < {val[q]}" for p, q in zip(o, o[1:])], fig=marks(-6, 6, [("a", a), ("b", b)], (0,)))


@A.kind("reverse", 2, [(5, "<", 17, ">", -4), (-2, "\\ge", 10, "\\le", -6), (7, "<", -8, "<", -5)])
def _(b, s, d, r, e):
    k = Q(d - b, e)
    kk = lambda v: f"$k = {rat(v)}$"
    eq = f"{e}k {sg(b)} = {d}"
    return P(f"$kx {sg(b)} {s} {d}$ тэнцэтгэл бишийн шийд нь $x {r} {e}$. $k$ тоог олоорой.", f"The solution of $kx {sg(b)} {s} {d}$ is $x {r} {e}$. Find the number $k$.", kk(k),
             [(kk(-k), "sign-lost", ("$k$-ийн энэ утгаар бодоод үзвэл захын тоо эсрэг тэмдэгтэй гарна.", "With this $k$ the end number comes out with the opposite sign.")), (kk(Q(d + b, e)), "moved-without-sign"), (kk(d - b), "partial-answer", (f"Энэ нь $kx$-ийн захын утга. Түүнийг {W(e, 'dat')} хуваана.", f"That is the end value of $kx$. It still has to be divided by ${e}$."))],
             (f"Захын тоо $x = {e}$ үед хоёр тал тэнцүү: ${eq}$, $k = {rat(k)}$. " + ("Тэмдэг эргэсэн нь $k$ сөрөг гэдэгтэй нийцнэ." if k < 0 else "Тэмдэг эргээгүй нь $k$ эерэг гэдэгтэй нийцнэ."), f"At the end number $x = {e}$ the two sides are equal: ${eq}$, so $k = {rat(k)}$. " + ("The sign turned, which agrees with a negative $k$." if k < 0 else "The sign did not turn, which agrees with a positive $k$.")),
             ("Захын тоог $x$-ийн оронд тавихад хоёр тал тэнцүү болно.", "At the end number the two sides are equal."), truth(f"({k})*{{v}} + ({b}) {PY[s]} {d}", lambda v: OP[r](v, e), e))


@A.kind("multi-step", 2, [(7, 1, -3, 4, "\\le", 12), (5, 2, 1, 8, ">", 9), (2, 3, -4, 9, "\\ge", -14)])
def _(p, a, b, q, s, d):
    X, k = lin(a, b), p - q
    K = Q(d, k)
    r = s if k > 0 else FLIP[s]
    e = (K - b) / a
    t = f"{p}({X}) - {q}({X}) {s} {d}"
    turn = ("тэмдэг эргэнэ", "the sign turns") if k < 0 else ("тэмдэг хэвээр үлдэнэ", "the sign stays")
    return P(f"${t}$ тэнцэтгэл бишийг хаалт нээхгүйгээр бодоорой.", f"Solve ${t}$ without opening the brackets.", ge(r, e),
             [(ge(FLIP[r], e), "not-flipped" if k < 0 else "flipped-needlessly"), (ge(SOFT[r], e), "boundary"), (ge(r, (K + b) / a), "moved-without-sign"), (ge(r, -e), "sign-lost")],
             (f"Хоёр гишүүнд ижил ${X}$ хаалт байна: ${k}({X}) {s} {d}$. {W(k, 'dat')} хуваахад {turn[0]}: ${X} {r} {rat(K)}$. Эндээс $x {r} {rat(e)}$.", f"Both terms contain the same bracket ${X}$: ${k}({X}) {s} {d}$. On dividing by ${k}$ {turn[1]}: ${X} {r} {rat(K)}$. So $x {r} {rat(e)}$."),
             ("Хаалтыг бүхэлд нь нэг тоо гэж үзээрэй. Хоёр гишүүнийг нэгтгэхэд хаалтын өмнө ямар коэффициент гарах вэ?", "Think of the bracket as one number. What coefficient stands in front of it when the two terms are combined?"),
             truth(f"{p}*({a}*{{v}} + ({b})) - {q}*({a}*{{v}} + ({b})) {PY[s]} {d}", lambda v: OP[r](v, e), e))


@A.kind("reverse", 2, [(3, -5, "<", 7, 2, "<", 11), (2, 3, "\\ge", -7, -3, "\\le", 9), (5, -1, ">", 14, 4, ">", 2)])
def _(a, b, s, d, c, t, g):
    e = Q(d - b, a)
    m = g - c * e
    mm = lambda v: f"$m = {rat(v)}$"
    q1, q2 = f"{lin(a, b)} {s} {d}", f"{lin(c, 0)} + m {t} {g}"
    return P(f"${q1}$ ба ${q2}$ тэнцэтгэл бишийн шийд ижил. $m$ тоог олоорой.", f"The inequalities ${q1}$ and ${q2}$ have the same solutions. Find the number $m$.", mm(m),
             [(mm(g + c * e), "moved-without-sign"), (mm(-m), "sign-lost"), (mm(g - e), "partial-answer", ("Захын тоог $x$-ийн коэффициентоор үржүүлээгүй байна.", "The end number was not multiplied by the coefficient of $x$.")), (mm(e), "partial-answer")],
             (f"Эхний тэнцэтгэл бишээс $x {s} {rat(e)}$. Хоёр дахь нь ижил захтай тул ${c} \\cdot {br(e)} + m = {g}$, $m = {rat(m)}$.", f"The first gives $x {s} {rat(e)}$. The second has the same end number, so ${c} \\cdot {br(e)} + m = {g}$ and $m = {rat(m)}$."),
             ("Эхний тэнцэтгэл бишийг бодоод захын тоог нь ашиглаарай.", "Solve the first inequality and use its end number."),
             truth(f"{a}*{{v}} + ({b}) {PY[s]} {d}", lambda v: OP[s](v, e), e) + truth(f"{c}*{{v}} + ({m}) {PY[t]} {g}", lambda v: OP[s](v, e), e))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бүтэн бодох шаардлагагүй. Асуусан алхмыг л бичнэ.", "No full solution is needed. Write only the step asked for."),
         ("Нөхцөлийг тэнцэтгэл бишээр бичих, захын тоог шалгах, абсолют утгын тэмдгийг арилгах.", "Write a condition as an inequality, check the ends, remove absolute value bars."),
         ("«Багагүй», «ихгүй» гэсэн үед захын тоо өөрөө орно.", "With “at least” and “at most” the end number itself belongs."))


@B.kind("stripped-drill", 1, [(3, -4, ">", 2, -15), (-7, 2, "\\le", 5, 8), (10, -1, "<", 3, -6)])
def _(b, a, s, c, d):
    t = (lin(a, b) if b < 0 else f"{b} {'-' if a < 0 else '+'} {lin(abs(a), 0)}") + f" {s} {lin(c, d)}"
    g = lambda u, r, v: f"${u} {r} {lin(v, 0)}$"
    k = c - a
    assert k > 0
    st = f"{b} {sg(-d)} {s} {lin(c, 0)} {'-' if a > 0 else '+'} {lin(abs(a), 0)}"
    return P(f"${t}$ тэнцэтгэл бишийн тоонуудыг зүүн талд, $x$-тэй гишүүдийг баруун талд цуглуулж, хоёр талыг хялбарчлаарай. Цааш бодох шаардлагагүй.", f"In ${t}$ collect the numbers on the left and the $x$ terms on the right, and simplify both sides. Do not solve any further.", g(b - d, s, k),
             [(g(b - d, FLIP[s], k), "flipped-needlessly", ("Гишүүн шилжүүлэхэд тэнцэтгэл бишийн тэмдэг эргэхгүй. Зөвхөн шилжсэн гишүүний тэмдэг өөрчлөгдөнө.", "Moving a term does not turn the inequality sign. Only the sign of the moved term changes.")), (g(b + d, s, k), "moved-without-sign", ("Тоог шилжүүлэхэд тэмдэг нь өөрчлөгдөх ёстой.", "The number changes its sign when it is moved.")), (g(b - d, s, c + a), "moved-without-sign", ("$x$-тэй гишүүнийг шилжүүлэхэд тэмдэг нь өөрчлөгдөх ёстой.", "The $x$ term changes its sign when it is moved."))],
             (f"${st}$, өөрөөр хэлбэл {g(b - d, s, k)}. $x$-ийн коэффициент эерэг тул дараагийн алхамд тэмдэг эргэхгүй.", f"${st}$, that is {g(b - d, s, k)}. The coefficient of $x$ is positive, so the sign will not turn in the next step."),
             ("Шилжсэн гишүүн бүрийн тэмдэг өөрчлөгдөнө.", "Every term that moves changes its sign."), truth(f"Eq({a}*{{v}} + ({b}) {PY[s]} {c}*{{v}} + ({d}), {b - d} {PY[s]} {k}*{{v}})", lambda v: True, Q(b - d, k)))


@B.kind("stripped-drill", 1, [
    (("$x$ тоог $2$ дахин ихэсгээд $5$-ыг хасахад гарах тоо $12$-оос ихгүй.", "When $5$ is subtracted from $2$ times $x$, the result is at most $12$."), "2x - 5", "\\le", 12, "5 - 2x", ("Аль тооноос алийг нь хасаж байгааг дахин уншаарай.", "Read again which number is subtracted from which."), "2(x - 5)", ("Эхлээд $x$-ийг $2$ дахин ихэсгэнэ, дараа нь $5$-ыг хасна.", "First $x$ is doubled, then $5$ is subtracted."), "«Ихгүй» гэдэг нь $\\le$.", "“At most” means $\\le$."),
    (("$x$ тооны $\\frac{1}{3}$ хэсэг дээр $4$-ийг нэмэхэд гарах тоо $9$-өөс багагүй.", "When $4$ is added to $\\frac{1}{3}$ of $x$, the result is at least $9$."), "\\frac{x}{3} + 4", "\\ge", 9, "3x + 4", ("$\\frac{1}{3}$ хэсгийг олохдоо $3$-т хуваана.", "Taking $\\frac{1}{3}$ means dividing by $3$."), "\\frac{x + 4}{3}", ("Эхлээд хуваана, дараа нь $4$-ийг нэмнэ.", "Divide first, then add $4$."), "«Багагүй» гэдэг нь $\\ge$.", "“At least” means $\\ge$."),
    (("$7$ тооноос $3$ дахин ихэсгэсэн $x$-ийг хасахад гарах тоо $-2$-оос их.", "When $3$ times $x$ is subtracted from $7$, the result is greater than $-2$."), "7 - 3x", ">", -2, "3x - 7", ("Аль тооноос алийг нь хасаж байгааг дахин уншаарай.", "Read again which number is subtracted from which."), "3(7 - x)", ("Зөвхөн $x$-ийг $3$ дахин ихэсгэнэ.", "Only $x$ is multiplied by $3$."), "«Их» гэдэг нь $>$. Тэнцүү байх тохиолдол орохгүй.", "“Greater” means $>$. Equality does not count.")])
def _(st, e, s, d, w1, y1, w2, y2, m, en):
    g = lambda t, r: f"${t} {r} {d}$"
    chk = {"2x - 5": "2*x-5", "\\frac{x}{3} + 4": "x/3+4", "7 - 3x": "7-3*x"}[e]
    story = {"2x - 5": "x*2-5", "\\frac{x}{3} + 4": "4+x*Rational(1,3)", "7 - 3x": "7-(x+x+x)"}[e]
    return P(f"{st[0]} Энэ нөхцөлийг тэнцэтгэл бишээр бичээрэй. Бодох шаардлагагүй.", f"{st[1]} Write this condition as an inequality. Do not solve it.", g(e, s),
             [(g(e, SOFT[s]), "boundary", ("Гарах тоо захын утгатай тэнцүү байж болох эсэхийг уншаарай.", "Read whether the result may be equal to the end value.")), (g(w1, s), "wrong-reason", y1), (g(w2, s), "wrong-reason", y2)],
             (f"{m} Иймд {g(e, s)}.", f"{en} So {g(e, s)}."), ("Эхлээд илэрхийллээ, дараа нь тэмдгээ бичээрэй.", "Write the expression first and then the sign."), [f"Eq(simplify(({chk})-({story})), 0)"])


@B.kind("figure", 2, [("or", -2, False, 3, True), ("or", -4, True, 1, False), ("and", -3, False, 2, True)])
def _(m, a, ca, b, cb):
    # what is left uncoloured: every end changes from open to filled or back
    col = ("Энэ бол будсан тоонууд.", "Those are the coloured numbers.")
    dot = ("Битүү цэг будагдсан, онгорхой цэг будагдаагүй. Захын хоёр тоог нэг бүрчлэн шалгаарай.", "A filled point is coloured and an open point is not. Check the two end numbers one by one.")
    if m == "or":
        s, t = ("<" if ca else "\\le"), ("<" if cb else "\\le")
        good = mid(a, s, t, b)
        w = [(mid(a, SOFT[s], SOFT[t], b), "boundary", dot), (oro(a, "\\le" if ca else "<", b, "\\ge" if cb else ">"), "wrong-reason", col), (mid(a, "\\le", "\\le", b), "boundary", dot)]
        fig, inside = nl(a - 3, b + 3, (None, False, a, ca), (b, cb, None, False)), lambda v: OP[s](a, v) and OP[t](v, b)
        cond = f"Or({{v}} {'<=' if ca else '<'} {a}, {{v}} {'>=' if cb else '>'} {b})"
    else:
        s, t = ("<" if ca else "\\le"), (">" if cb else "\\ge")
        good = oro(a, s, b, t)
        w = [(oro(a, SOFT[s], b, SOFT[t]), "boundary", dot), (mid(a, "\\le" if ca else "<", "\\le" if cb else "<", b), "wrong-reason", col), (mid(b, "<", "\\le", a), "and-or-swapped", ("Ийм тоо байхгүй. Хоёр тийш явсан хэсгийг «эсвэл» үгээр холбоно.", "No number does that. Two parts going outwards are joined with the word “or”."))]
        fig, inside = nl(a - 3, b + 3, (a, ca, b, cb)), lambda v: OP[s](v, a) or OP[t](v, b)
        cond = f"And({{v}} {'>=' if ca else '>'} {a}, {{v}} {'<=' if cb else '<'} {b})"
    G_ = good if isinstance(good, tuple) else (good, good)
    return P("Тоон шулуунд зарим тоог будаж тэмдэглэжээ. Будаагүй үлдсэн бүх тоог тэнцэтгэл бишээр бичээрэй.", "Some numbers are coloured on the number line. Write an inequality for all the numbers that are not coloured.", good, w,
             (f"Битүү цэг будсан хэсэгт, онгорхой цэг будаагүй хэсэгт орно. Иймд {G_[0]}.", f"A filled point belongs to the coloured part and an open point to the uncoloured part. So {G_[1]}."),
             ("Захын хоёр тоо тус бүр будагдсан уу?", "Is each of the two end numbers coloured?"), truth(f"Not({cond})", inside, a, b), fig=fig)


@B.kind("stripped-drill", 2, [("x < 3", "x - 3", "3 - x", ["x - 3", "x + 3", "-x - 3"], "x-3", (-5, 0, 2)), ("x > 5", "5 - x", "x - 5", ["5 - x", "x + 5", "-x - 5"], "5-x", (6, 9, 20)), ("x < -3", "2x + 6", "-2x - 6", ["2x + 6", "2x - 6", "-2x + 6"], "2*x+6", (-4, -10, -7))])
def _(c, e, good, w, py, pts):
    one = ("Нэг гишүүний л тэмдгийг өөрчилжээ. Нэг тоо орлуулж шалгаарай.", "Only one term changed its sign. Test with a number.")
    return P(f"${c}$ үед $|{e}|$ илэрхийллийг абсолют утгын тэмдэггүйгээр бичээрэй.", f"Write $|{e}|$ without the absolute value bars for ${c}$.", f"${good}$",
             [(f"${w[0]}$", "sign-lost", (f"${c}$ үед ${e}$ сөрөг. Абсолют утга сөрөг байж болохгүй.", f"For ${c}$ the expression ${e}$ is negative, and an absolute value cannot be negative.")), (f"${w[1]}$", "sign-lost", one), (f"${w[2]}$", "sign-lost", one)],
             (f"${c}$ үед ${e} < 0$ тул абсолют утга нь эсрэг илэрхийлэл: $-({e}) = {good}$.", f"For ${c}$ we have ${e} < 0$, so the absolute value is the opposite expression: $-({e}) = {good}$."),
             ("Доторх илэрхийлэл эерэг үү, сөрөг үү? Нэг тоо орлуулж үзээрэй.", "Is the expression inside positive or negative? Try a number."), [f"Eq(Abs(({py}).subs(x, {v})), -(({py}).subs(x, {v})))" for v in pts] + [f"Eq(expand(({good.replace('2x', '2*x')}) + ({py})), 0)"])


@B.kind("stripped-drill", 1, [(-17, "\\le", "<", 25), (-30, "<", "<", 12), (-9, "\\le", "\\le", 48)])
def _(a, s, t, b):
    off = (s == "<") + (t == "<")
    c = b - a + 1 - off
    return P(f"${a} {s} x {t} {b}$ давхар тэнцэтгэл бишийг хангах бүхэл тоо хэд байх вэ?", f"How many integers satisfy the double inequality ${a} {s} x {t} {b}$?", n(c),
             [(n(c + 1), "one-step-off"), (n(c - 1), "one-step-off"), (n(abs(b + a)), "sign-lost", ("Зүүн захын тоо сөрөг. Тэгээс хоёр тийш байгаа тоонуудыг хоёуланг нь тоолно.", "The left end is negative. Numbers on both sides of zero must be counted."))],
             (f"Хоёр захыг оролцуулбал ${b} + {-a} + 1 = {b - a + 1}$ бүхэл тоо байна. " + ("Хоёр зах хоёулаа орно.", "Нэг зах нь орохгүй тул нэгийг хасна.", "Хоёр зах хоёулаа орохгүй тул хоёрыг хасна.")[off] + f" Хариу: ${c}$.",
              f"With both ends included there are ${b} + {-a} + 1 = {b - a + 1}$ integers. " + ("Both ends belong.", "One end does not belong, so take one away.", "Neither end belongs, so take two away.")[off] + f" Answer: ${c}$."),
             ("Сөрөг тоонууд, тэг, эерэг тоонуудыг тус тусад нь тоолж болно.", "You may count the negative numbers, zero and the positive numbers separately."), [f"Eq({sum(1 for v in range(-200, 200) if OP[s](a, v) and OP[t](v, b))}, {c})", f"Eq({b} - ({a}) + 1 - {off}, {c})"])


@B.kind("stripped-drill", 2, [(3, 1, 30, "\\le", "<", 50), (3, 2, 40, "<", "\\le", 72), (4, 1, 10, "\\le", "\\le", 30)])
def _(k, d, a, s, t, b):
    c = d * k * (k - 1) // 2
    who = ("тэгш", "even numbers") if d == 2 else ("бүхэл", "integers")
    lo = (f"{W(a, 'abl')} багагүй", f"at least ${a}$") if s == "\\le" else (f"{W(a, 'abl')} их", f"greater than ${a}$")
    hi = (f"{W(b, 'abl')} ихгүй", f"at most ${b}$") if t == "\\le" else (f"{W(b, 'abl')} бага", f"less than ${b}$")
    g = lambda m, u=s, v=t: f"${a} {u} {m} {v} {b}$"
    terms = " + ".join(["n"] + [f"(n + {d*i})" for i in range(1, k)])
    return P(f"Дараалсан ${k}$ {who[0]} тооны хамгийн бага нь $n$. Тэдгээрийн нийлбэр {lo[0]}, {hi[0]}. Энэ нөхцөлийг давхар тэнцэтгэл бишээр бичиж, дунд хэсгийг нь хялбарчлаарай. Бодох шаардлагагүй.", f"The smallest of ${k}$ consecutive {who[1]} is $n$. Their sum is {lo[1]} and {hi[1]}. Write this as one double inequality and simplify its middle part. Do not solve it.", g(lin(k, c, "n")),
             [(g(lin(k, 0, "n")), "partial-answer", ("Бүх тоо $n$-тэй тэнцүү биш.", "The numbers are not all equal to $n$.")), (g(lin(k, c + d * k, "n")), "one-step-off", ("Эхний тоо нь $n$ өөрөө.", "The first number is $n$ itself.")), (g(lin(k, c, "n"), SOFT[s], SOFT[t]), "boundary", ("«Багагүй», «ихгүй» гэвэл захын тоо орно, «их», «бага» гэвэл орохгүй.", "With “at least” and “at most” the end belongs, with “greater” and “less” it does not."))],
             (f"Нийлбэр нь ${terms} = {lin(k, c, 'n')}$. Иймд {g(lin(k, c, 'n'))}.", f"The sum is ${terms} = {lin(k, c, 'n')}$. So {g(lin(k, c, 'n'))}."),
             ("Тоо бүрийг $n$-ээр илэрхийлээрэй.", "Write each number with $n$."), [f"Eq(expand({'+'.join(f'n+{d*i}' for i in range(k))} - ({k}*n+{c})), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("«Ба», «эсвэл» нөхцөл", "Conditions joined by “and” and “or”"),
         ("«Ба» үед хоёр нөхцөл зэрэг биелнэ, «эсвэл» үед ядаж нэг нь биелнэ.", "With “and” both conditions hold, with “or” at least one of them holds."),
         ("Нийлмэл тэнцэтгэл бишийг бодож, хоёр нөхцөлийн нийтлэг хэсгийг олох.", "Solve compound inequalities and find what two conditions have in common."),
         ("Хариугаа бичихийн өмнө хоёр нөхцөлийг нэг тоон шулуун дээр зурна.", "Draw both conditions on one number line before you write the answer."))


@C.kind("direct", 2, [(-1, "<", 4, 3, 5, "\\le", 2), (1, "\\le", 7, 1, 2, "<", 5), (-3, "<", 1, 2, 3, "<", 1)])
def _(a, s, p, q, m, t, b):
    lo, hi = Q(p - m * b, q), Q(p - m * a, q)
    top = f"{p} - {lin(q, 0)}"
    ex = f"${a} {s} {F(top, m)} {t} {b}$"
    good = mid(lo, t, s, hi)
    return P(f"{ex} давхар тэнцэтгэл бишийг бодоорой. Хариунд бага тоог зүүн талд нь бичээрэй.", f"Solve {ex}. In the answer write the smaller number on the left.", good,
             [(mid(lo, s, t, hi) if s != t else mid(lo, SOFT[t], SOFT[s], hi), "boundary"), (mid(Q(p - b, q), t, s, Q(p - a, q)), "partial-answer", ("Зөвхөн дунд хэсгийг үржүүлжээ. Гурван хэсгийг бүгдийг нь үржүүлнэ.", "Only the middle part was multiplied. All three parts have to be multiplied.")), (mid(-hi, s, t, -lo), "sign-lost", ("Сөрөг тоонд хуваахад захын тоонуудын тэмдэг бас өөрчлөгдөнө.", "Dividing by a negative number also changes the signs of the end numbers."))],
             (f"{W(m, 'ins')} үржүүлнэ: ${m*a} {s} {top} {t} {m*b}$. {W(p, 'acc')} хасна: ${m*a-p} {s} {lin(-q, 0)} {t} {m*b-p}$. {W(-q, 'dat')} хуваахад хоёр тэмдэг эргэнэ: {good}.", f"Multiply by ${m}$: ${m*a} {s} {top} {t} {m*b}$. Subtract ${p}$: ${m*a-p} {s} {lin(-q, 0)} {t} {m*b-p}$. Dividing by ${-q}$ turns both signs: {good}."),
             ("Алхам бүрийг гурван хэсэгт зэрэг хийгээрэй.", "Do every step to all three parts."), truth(f"And({a} {PY[s]} ({p} - {q}*{{v}})/{m}, ({p} - {q}*{{v}})/{m} {PY[t]} {b})", lambda v: OP[t](lo, v) and OP[s](v, hi), lo, hi))


@C.kind("figure", 2, [((-2, False, None, False), (None, False, 5, True), -2, "<", "\\le", 5, ge(">", -2), "low", ge("\\le", 5), "up"), ((-4, True, 2, False), (-1, False, None, False), -1, "<", "<", 2, mid(-4, "\\le", "<", 2), "low", ge("\\ge", -4), "any"), ((-3, False, 4, True), (1, True, 6, False), 1, "\\le", "\\le", 4, mid(-3, "<", "<", 6), "any", mid(1, "\\le", "<", 6), "up")])
def _(p, q, a, s, t, b, w1, y1, w2, y2):
    good = mid(a, s, t, b)
    c = lambda z: "And(" + ", ".join(([f"{{v}} {'>=' if z[1] else '>'} {z[0]}"] if z[0] is not None else []) + ([f"{{v}} {'<=' if z[3] else '<'} {z[2]}"] if z[2] is not None else [])) + ")"
    fb = {"low": ("Энд доод шулуунд будаагүй тоо ч орсон байна.", "This includes numbers that are not coloured on the lower line."), "up": ("Энд дээд шулуунд будаагүй тоо ч орсон байна.", "This includes numbers that are not coloured on the upper line."), "any": ("Энэ бол ядаж нэг шулуунд будсан тоонууд.", "Those are the numbers coloured on at least one of the lines.")}
    return P("Хоёр тоон шулуунд хоёр тэнцэтгэл бишийн шийдийг тус тусад нь будсан байна. Хоёуланг нь зэрэг хангах бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", "The two number lines show the solutions of two inequalities, one on each line. Write a double inequality for every $x$ that satisfies both.", good,
             [(mid(a, SOFT[s], SOFT[t], b), "boundary", ("Захын тоо хоёр шулуунд хоёуланд нь будагдсан эсэхийг шалгаарай.", "Check whether the end number is coloured on both lines.")), (w1, "partial-answer", fb[y1]), (w2, "partial-answer", fb[y2])],
             (f"Хоёр шулуунд хоёуланд нь будсан хэсэг {good}. Захын тоо хоёр шулуунд хоёуланд нь будсан бол л орно.", f"The part coloured on both lines is {good}. An end number belongs only if it is coloured on both lines."),
             ("Дээд, доод зургийн давхцаж байгаа хэсгийг хараарай.", "Look for the part where the two pictures overlap."), truth(f"And({c(p)}, {c(q)})", lambda v: OP[s](a, v) and OP[t](v, b), a, b), fig=nl2(-6, 7, [p], [q]))


@C.kind("explain", 2, [0, 1, 2])
def _(i):
    a, b, w, good, wr, ex, cond, ins, ends = [
        ("2x - 3 < 7", "x + 4 < 6", 1, ge("<", 5), [(ge("<", 2), "and-or-swapped", ("Энэ нь хоёр нөхцөл зэрэг биелэх тоонууд. Энд ядаж нэг нь биелэхэд хангалттай.", "Those numbers satisfy both conditions. Here one of them is enough.")), (mid(2, "<", "<", 5), "wrong-reason", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ALL, "wrong-reason", ("$x = 10$ авч шалгаарай.", "Test $x = 10$."))],
         ("$x < 5$ эсвэл $x < 2$. Хоёр дахь нь эхнийхийн дотор байгаа тул $x < 5$.", "$x < 5$ or $x < 2$. The second lies inside the first, so $x < 5$."), "Or(2*{v}-3 < 7, {v}+4 < 6)", lambda v: v < 5, (2, 5)),
        ("3x + 1 > -2", "5 - x < 2", 0, ge(">", 3), [(ge(">", -1), "and-or-swapped", ("$x = 0$ хоёр дахь нөхцөлийг хангахгүй. Хоёулаа биелэх ёстой.", "$x = 0$ fails the second condition. Both must hold.")), (mid(-1, "<", "<", 3), "wrong-reason", ("$x = 0$ авч хоёр нөхцөлийг шалгаарай.", "Test both conditions with $x = 0$.")), (NONE, "wrong-reason", ("$x = 10$ авч шалгаарай.", "Test $x = 10$."))],
         ("$x > -1$ ба $x > 3$. Хоёулаа зөвхөн $x > 3$ үед биелнэ.", "$x > -1$ and $x > 3$. Both hold only when $x > 3$."), "And(3*{v}+1 > -2, 5-{v} < 2)", lambda v: v > 3, (-1, 3)),
        ("x - 3 \\le 1", "2x \\ge 2", 1, ALL, [(mid(1, "\\le", "\\le", 4), "and-or-swapped", ("Энэ нь хоёр нөхцөл зэрэг биелэх тоонууд. Энд ядаж нэг нь биелэхэд хангалттай.", "Those numbers satisfy both conditions. Here one of them is enough.")), (NONE, "wrong-reason", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ge("\\le", 4), "partial-answer", ("$x = 10$ хоёр дахь нөхцөлийг хангана.", "$x = 10$ satisfies the second condition."))],
         ("$x \\le 4$ эсвэл $x \\ge 1$. Хоёр цацраг тоон шулууныг бүхэлд нь бүрхэнэ.", "$x \\le 4$ or $x \\ge 1$. The two rays cover the whole number line."), "Or({v}-3 <= 1, 2*{v} >= 2)", lambda v: True, (1, 4)),
    ][i]
    mn, en = ("эсвэл", "or") if w else ("ба", "and")
    return P(f"${a}$ {mn} ${b}$ нөхцөлийг хангах бүх $x$-ийг олоорой. Хариуг аль болох товч бичээрэй.", f"Find every $x$ for which ${a}$ {en} ${b}$. Write the answer as briefly as possible.", good, wr, ex,
             ("Хоёр шийдийг нэг тоон шулуун дээр зураарай.", "Draw both solutions on one number line."), truth(cond, ins, *ends))


@C.kind("multi-step", 3, [("2x + 1 > 7", "10 - x \\ge 4", 3, 6, ">", "\\le", "2*{v}+1 > 7", "10-{v} >= 4"), ("x + 5 \\ge 1", "3x < 6", -4, 2, "\\ge", "<", "{v}+5 >= 1", "3*{v} < 6"), ("4x - 3 \\le 9", "-x < 5", -5, 3, ">", "\\le", "4*{v}-3 <= 9", "-{v} < 5")])
def _(p, q, a, b, s, t, c1, c2):
    # the solutions are x (s) a and x (t) b; outside their overlap exactly one of them holds
    u, w = FLIP[SOFT[s]], FLIP[SOFT[t]]
    good, both = oro(a, u, b, w), mid(a, FLIP[s], t, b)
    r = (ge(s, a), ge(t, b)) if a != -5 else (ge(t, b), ge(s, a))
    z = (a + b) // 2
    return P(f"${p}$ ба ${q}$ гэсэн хоёр нөхцөлийн яг нэгийг нь л хангах бүх $x$-ийг олоорой.", f"Find every $x$ that satisfies exactly one of the two conditions ${p}$ and ${q}$.", good,
             [(both, "and-or-swapped", ("Энэ тоонууд хоёр нөхцөлийг хоёуланг нь хангана.", "These numbers satisfy both conditions.")), (ALL, "wrong-reason", (f"$x = {z}$ хоёр нөхцөлийг хоёуланг нь хангах тул тохирохгүй.", f"$x = {z}$ satisfies both conditions, so it does not count.")), (oro(a, SOFT[u], b, SOFT[w]), "boundary")],
             (f"Тус тусад нь бодвол {r[0]} ба {r[1]}. Хоёулаа биелэх хэсэг {both}. Үүнээс гадуурх тоо бүр яг нэгийг нь хангана: {good[0]}.", f"Separately they give {r[0]} and {r[1]}. Both hold for {both}. Every number outside this satisfies exactly one: {good[1]}."),
             ("Хоёр шийдийг нэг тоон шулуун дээр зурж, нэг удаа л будагдсан хэсгийг хараарай.", "Draw both solutions on one number line and look for the parts coloured only once."), truth(f"Xor({c1}, {c2})", lambda v: OP[u](v, a) or OP[w](v, b), a, b))


@C.kind("reverse", 2, [(-3, "\\le", 1, "<", 2, 9), (4, "<", 1, "\\le", -1, 6), (-6, "<", 2, "\\le", -4, 3)])
def _(l, s, m, t, lo, hi):
    a = l - m * lo
    b = m * hi + a
    e1, e2 = (f"{m} \\cdot {br(lo)} {sg(1)[0]} a = {l}", f"{m} \\cdot {br(hi)} {sg(a)} = b") if m != 1 else (f"{lo} + a = {l}", f"{hi} {sg(a)} = b")
    return P(f"${l} {s} {lin(m, 0)} + a {t} b$ давхар тэнцэтгэл бишийн шийд нь ${lo} {s} x {t} {hi}$. $a$ ба $b$ тоог олоорой.", f"The solution of ${l} {s} {lin(m, 0)} + a {t} b$ is ${lo} {s} x {t} {hi}$. Find the numbers $a$ and $b$.", ab_(a, b),
             [(ab_(-a, m * hi - a), "sign-lost", (f"$x = {lo}$ үед дунд хэсэг {W(l, 'com')} тэнцэх ёстой.", f"At $x = {lo}$ the middle part must equal ${l}$.")), (ab_(a, m * hi - a), "sign-lost", ("$b$-г олохдоо $a$-г хасжээ. Түүнийг нэмнэ.", "$a$ was subtracted when finding $b$. It has to be added.")), (ab_(a, m * hi), "partial-answer", ("$b$-г олохдоо $a$-г мартжээ.", "$a$ was forgotten when finding $b$."))],
             (f"Зүүн зах: ${e1}$, $a = {a}$. Баруун зах: ${e2}$, $b = {b}$.", f"Left end: ${e1}$, so $a = {a}$. Right end: ${e2}$, so $b = {b}$."),
             ("Захын хоёр тоо тус бүрд дунд хэсэг хоёр захын хэсгийн нэгтэй тэнцүү болно.", "At each end number the middle part is equal to one of the outer parts."), truth(f"And({l} {PY[s]} {m}*{{v}} + ({a}), {m}*{{v}} + ({a}) {PY[t]} {b})", lambda v: OP[s](lo, v) and OP[t](v, hi), lo, hi))


@C.kind("reverse", 3, [("x > k - 2", "x < 5", "\\ge", 7, "k - 2 \\ge 5", 3, 5, "{v} - 2 < 5"), ("x \\ge k + 3", "x < 1", "\\ge", -2, "k + 3 \\ge 1", 4, 1, "{v} + 3 < 1"), ("x \\ge 2k", "x \\le 6", ">", 3, "2k > 6", 12, 6, "2*{v} <= 6")])
def _(p, q, s, e, step, other, end, ex):
    g = lambda r, v: f"$k {r} {v}$"
    return P(f"${p}$ ба ${q}$ нөхцөлийг зэрэг хангах $x$ байхгүй. $k$-ийн боломжит бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"No $x$ satisfies both ${p}$ and ${q}$. Write an inequality for all possible values of $k$.", g(s, e),
             [(g(SOFT[s], e), "boundary", (f"$k = {e}$ авч хоёр нөхцөлийг бичээд үзээрэй.", f"Take $k = {e}$ and write down the two conditions.")), (g(FLIP[s], e), "wrong-side", ("$k = -10$ авч шалгаарай. Нийтлэг $x$ олдоно.", "Test $k = -10$. A common $x$ exists.")), (g(s, other), "arith", ("$k$-г олохдоо буруу үйлдэл хийжээ.", "The wrong operation was used to find $k$."))],
             (f"Хоёр цацраг давхцахгүйн тулд ${step}$ байна. Эндээс {g(s, e)}. $k = {e}$ үед " + (f"${end}$ гэсэн захын тоо хоёр нөхцөлийг зэрэг хангахгүй тул энэ утга тохирно." if s == "\\ge" else f"$x = {end}$ хоёр нөхцөлийг зэрэг хангах тул энэ утга тохирохгүй."), f"The two rays do not overlap when ${step}$. This gives {g(s, e)}. For $k = {e}$, " + (f"the end number ${end}$ does not satisfy both conditions, so this value fits." if s == "\\ge" else f"$x = {end}$ satisfies both conditions, so this value does not fit.")),
             ("Хоёр цацраг хэзээ давхцахгүй вэ? Захын тохиолдлыг тусад нь шалгаарай.", "When do the two rays not overlap? Check the end case separately."), truth(f"Not({ex})", lambda v: OP[s](v, e), e))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Абсолют утгатай тэгшитгэл", "Absolute value equations"),
         ("$|x - a|$ нь $x$ ба $a$ хоёрын хоорондох зай. Зай сөрөг байж болохгүй.", "$|x - a|$ is the distance between $x$ and $a$. A distance cannot be negative."),
         ("Абсолют утгатай тэгшитгэлийг бодох, шийдийн тоог тогтоох, коэффициентийг олох.", "Solve absolute value equations, count their solutions and find an unknown coefficient."),
         ("Эхлээд абсолют утгыг ганцааруулж, дараа нь хоёр тохиолдолд салгана.", "Get the absolute value alone first, then split into two cases."))


@D.kind("multi-step", 2, [(5, -2, 2, 12), (1, 3, 5, 24), (7, -2, 1, 15)])
def _(p, q, c, d):
    k = p + q
    K = Q(d, k)
    t = f"{'' if p == 1 else p}|x - {c}| {'-' if q < 0 else '+'} {abs(q)}|{c} - x| = {d}"
    return P(f"${t}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${t}$.", two(c + K, c - K),
             [(two(c + K), "one-case-only"), (two(-c + K, -c - K), "sign-lost", (f"Зайг {W(c, 'abl')} хэмжинэ, {W(-c, 'abl')} биш.", f"The distance is measured from ${c}$, not from ${-c}$.")), (two(K, -K), "partial-answer", (f"Энэ бол $x - {c}$ илэрхийллийн утга.", f"Those are the values of $x - {c}$."))],
             (f"$|{c} - x| = |x - {c}|$ тул ${k}|x - {c}| = {d}$, $|x - {c}| = {rat(K)}$. Эндээс $x = {rat(c + K)}$ эсвэл $x = {rat(c - K)}$.", f"$|{c} - x| = |x - {c}|$, so ${k}|x - {c}| = {d}$ and $|x - {c}| = {rat(K)}$. This gives $x = {rat(c + K)}$ or $x = {rat(c - K)}$."),
             (f"$|x - {c}|$ ба $|{c} - x|$ хоёр ямар холбоотой вэ?", f"How are $|x - {c}|$ and $|{c} - x|$ related?"), [f"Eq({p}*Abs({z}-{c}) + ({q})*Abs({c}-({z})), {d})" for z in (c + K, c - K)])


@D.kind("figure", 2, [("two", ["|x| = 7", "6 - |x| = 1", "|x - 3| = 0", "|x + 2| = -4", "-|x| = -9"], [2, 2, 1, 0, 2]), ("none", ["|x - 1| + 6 = 4", "|x + 8| = 1", "2 - |x| = 5", "9 - |x| = 4", "-|x| = -3"], [0, 2, 0, 2, 2]), ("one", ["3 - |x - 1| = 3", "|2x| = 8", "|x - 4| + 1 = 1", "|x| - 2 = -5", "|5x| = 0"], [1, 2, 1, 0, 1])])
def _(w, eqs, cnt):
    k, mn, en, sign = {"two": (2, "яг хоёр шийдтэй", "exactly two solutions", ("эерэг", "positive")), "none": (0, "шийдгүй", "no solution", ("сөрөг", "negative")), "one": (1, "яг нэг шийдтэй", "exactly one solution", ("тэг", "zero"))}[w]
    c = cnt.count(k)
    ck = []
    for e, m in zip(eqs, cnt):
        t = re.sub(r"\|([^|]+)\|", lambda z: "Abs(" + re.sub(r"(\d)x", r"\1*x", z[1]).replace("x", "{v}") + ")", e)
        L, R_ = t.split(" = ")
        ck.append("Eq(" + " + ".join("Piecewise((1, Eq(" + L.format(v=f"({z})") + f", {R_})), (0, True))" for z in range(-12, 13)) + f", {m})")
    tip = ("Абсолют утга бүрийг ганцааруулж, баруун талын тоог нь хараарай.", "Get each absolute value alone and look at the number on the right.")
    fit = ", ".join(f"${i+1}$" for i in range(5) if cnt[i] == k)
    rows = [[f"${i+1}$", f"${e}$"] for i, e in enumerate(eqs)]
    return P(f"Хүснэгтэд таван тэгшитгэл байна. Тэдгээрийн хэд нь {mn} вэ?" + table(["№", "Тэгшитгэл"], rows), f"There are five equations in the table. How many of them have {en}?" + table(["No.", "Equation"], rows), n(c),
             [(n(c + 1), "one-step-off", (f"Нэгийг илүү тоолжээ. {tip[0]}", f"One too many. {tip[1]}")), (n(c - 1), "one-step-off", (f"Нэгийг орхижээ. {tip[0]}", f"One is missing. {tip[1]}")), (n(5), "wrong-reason", ("Таван тэгшитгэл бүгд ийм биш. " + tip[0], "Not all five are like that. " + tip[1]))],
             (f"Абсолют утгыг ганцааруулахад баруун талд {sign[0]} тоо гарвал {mn}." .replace("тэг тоо", "тэг") + f" Ийм тэгшитгэлийн дугаар: {fit}.", f"With the absolute value alone, an equation has {en} when the number on the right is {sign[1]}. These are equations {fit}."),
             ("Тэгшитгэл бүрд абсолют утгыг ганцааруулж, тэнцүү тооны тэмдгийг нь хараарай.", "In each equation get the absolute value alone and look at the sign of the number it equals."), ck)


@D.kind("figure", 3, [(1, 7, 2), (6, -3, 2), (-4, 4, 3)])
def _(a, b, k):
    inner, outer = Q(a + k * b, k + 1), Q(k * b - a, k - 1)
    grid = [Q(z, 6) for z in range(-300, 301)]
    return P(f"Тоон шулууны $M$ цэгээс $A$ хүртэлх зай нь $B$ хүртэлх зайнаас ${k}$ дахин их. $M$ цэгт харгалзах тоог $x$ гэе. $x$-ийн боломжит бүх утгыг олоорой.", f"On the number line the distance from $M$ to $A$ is ${k}$ times the distance to $B$. Let $x$ be the number at $M$. Find all possible values of $x$.", two(inner, outer),
             [(two(inner), "one-case-only", ("$M$ цэг $A$, $B$ хоёрын хооронд байх албагүй. Өөр нэг байрлал бий.", "$M$ does not have to lie between $A$ and $B$. There is one more position.")), (two(outer), "one-case-only", ("$M$ цэг $A$, $B$ хоёрын хооронд ч байж болно.", "$M$ may also lie between $A$ and $B$.")), (two(Q(b + k * a, k + 1), Q(k * a - b, k - 1)), "wrong-side", ("Хоёр зайг сольжээ. $M$ цэг $B$-д илүү ойр байх ёстой.", "The two distances are swapped. $M$ must be nearer to $B$."))],
             (f"$|{lin(1, -a)}| = {k}|{lin(1, -b)}|$. $M$ хоёр цэгийн хооронд байвал $x = {rat(inner)}$, $B$ цэгийн цаана байвал $x = {rat(outer)}$.", f"$|{lin(1, -a)}| = {k}|{lin(1, -b)}|$. If $M$ is between the two points, $x = {rat(inner)}$. If it is beyond $B$, $x = {rat(outer)}$."),
             ("Хоёр зайг абсолют утгаар бичиж, $M$ хаана байж болохыг бодоорой.", "Write both distances with absolute values and think where $M$ can be."), [f"Eq(Abs({S(z)} - ({a})), {k}*Abs({S(z)} - ({b})))" for z in (inner, outer)] + [f"Eq({sum(1 for z in grid if abs(z - a) == k * abs(z - b))}, 2)"], fig=marks(min(a, b) - 2, max(a, b) + 2, [("A", a), ("B", b)]))


@D.kind("reverse", 2, [("|3x - 6| = k - 4", 4, 2, -4, 6, "k - 4", "Eq(Abs(3*x-6), k-4)"), ("|2x + 10| = k + 3", -3, -5, 3, -10, "k + 3", "Eq(Abs(2*x+10), k+3)"), ("|5x - 15| + k = 7", 7, 3, -7, 15, "7 - k", "Eq(Abs(5*x-15)+k, 7)")])
def _(t, k, x, kw, xw, side, py):
    g = lambda a, b: ab_(a, b, "k", "x")
    ins = t.split("|")[1]
    at = lambda z: f"({py}).subs([(x, {z}), (k, {k})])"
    return P(f"${t}$ тэгшитгэл яг нэг шийдтэй. $k$ тоо ба тэр шийдийг олоорой.", f"The equation ${t}$ has exactly one solution. Find the number $k$ and that solution.", g(k, x),
             [(g(0, x), "wrong-reason", ("$k$ биш, абсолют утгатай тэнцэх илэрхийлэл тэг байх ёстой.", "It is not $k$ that must be zero but the expression the absolute value is equal to.")), (g(kw, x), "sign-lost"), (g(k, -x), "sign-lost"), (g(k, xw), "partial-answer", ("$x$-ийн коэффициентод хуваагаагүй байна.", "It still has to be divided by the coefficient of $x$."))],
             ((f"$|{ins}| = {side}$. " if "+ k" in t else "") + f"Яг нэг шийдтэй байхын тулд ${side} = 0$, $k = {k}$. Тэгвэл ${ins} = 0$, $x = {x}$.", (f"$|{ins}| = {side}$. " if "+ k" in t else "") + f"There is exactly one solution only when ${side} = 0$, so $k = {k}$. Then ${ins} = 0$ and $x = {x}$."),
             ("Абсолют утга ямар тоотой тэнцэхэд нэг л шийд гарах вэ?", "What must an absolute value be equal to for there to be only one solution?"), [at(x), f"Not({at(x + 1)})", f"Not({at(x - 1)})"])


@D.kind("reverse", 2, [("|x - a| = 9", 14, 7, [(-7, "sign-lost"), (14, "partial-answer", ("$a$ нь хоёр шийдийн дундах тоо. Нийлбэрийг хоёрт хуваана.", "$a$ is midway between the solutions. Halve the sum.")), (5, "wrong-reason", ("Нийлбэрээс зайг хасжээ. Хоёр шийдийг нэмэхэд $+9$ ба $-9$ устана.", "The distance was subtracted from the sum. When the solutions are added, $+9$ and $-9$ cancel."))], "a + 9", "a - 9", "2a", ("7+9", "7-9", "Abs({}-7)", 9)),
                       ("|x + a| = 4", -10, 5, [(-5, "sign-lost", ("Шийдүүд $-a$ тооноос ижил зайд байна, $a$ тооноос биш.", "The solutions are at equal distances from $-a$, not from $a$.")), (10, "partial-answer", ("Нийлбэр нь $-2a$, $-a$ биш.", "The sum is $-2a$, not $-a$.")), (-10, "partial-answer", ("Нийлбэр нь $-2a$, $a$ биш.", "The sum is $-2a$, not $a$."))], "-a + 4", "-a - 4", "-2a", ("-5+4", "-5-4", "Abs({}+5)", 4)),
                       ("|2x - a| = 6", 8, 8, [(4, "wrong-reason", ("Хоёр шийдийн дундах тоо нь $\\frac{a}{2}$, $a$ биш.", "The number midway between the solutions is $\\frac{a}{2}$, not $a$.")), (-8, "sign-lost"), (16, "arith", ("Нийлбэрийг хоёр дахин авах шаардлагагүй. Хоёр шийдийг $a$-аар бичиж нэмээрэй.", "There is no need to double the sum. Write both solutions with $a$ and add them."))], "\\frac{a + 6}{2}", "\\frac{a - 6}{2}", "a", ("(8+6)/2", "(8-6)/2", "Abs(2*({})-8)", 6))])
def _(t, tot, a, w, r1, r2, sm, py):
    g = lambda v: f"$a = {v}$"
    return P(f"${t}$ тэгшитгэлийн хоёр шийдийн нийлбэр ${tot}$. $a$ тоог олоорой.", f"The sum of the two solutions of ${t}$ is ${tot}$. Find the number $a$.", g(a), [(g(z[0]), *z[1:]) for z in w],
             (f"Шийдүүд нь $x = {r1}$ ба $x = {r2}$. Нийлбэр нь ${sm}$ тул " + (f"${sm} = {tot}$, эндээс " if sm != "a" else "") + f"$a = {a}$.", f"The solutions are $x = {r1}$ and $x = {r2}$. Their sum is ${sm}$, so " + (f"${sm} = {tot}$ and " if sm != "a" else "") + f"$a = {a}$."),
             ("Хоёр шийдийг $a$-аар илэрхийлээд нэмээрэй.", "Write both solutions with $a$ and add them."), [f"Eq({py[0]} + ({py[1]}), {tot})", f"Eq({py[2].format(py[0])}, {py[3]})", f"Eq({py[2].format(py[1])}, {py[3]})"])


@D.kind("figure", 2, [(-3, 4), (-5, 2), (1, 6)])
def _(p, q):
    a, b = p + q, q - p
    return P("Тоон шулуунд $|2x - a| = b$ тэгшитгэлийн хоёр шийдийг тэмдэглэжээ. $a$ ба $b$ тоог олоорой.", "The two points on the number line are the solutions of $|2x - a| = b$. Find the numbers $a$ and $b$.", ab_(a, b),
             [(ab_(Q(a, 2), Q(b, 2)), "partial-answer", ("Энэ нь $|x - a| = b$ хэлбэрийн тоонууд. Энд $x$-ийн өмнө $2$ байна.", "Those numbers fit $|x - a| = b$. Here there is a $2$ in front of $x$.")), (ab_(-a, b), "sign-lost"), (ab_(a, Q(b, 2)), "partial-answer", ("Тэмдэглэсэн нэг тоог орлуулж $b$-г шалгаарай.", "Put one of the marked numbers in to check $b$."))],
             (f"$2x$ нь ${2*p}$ ба ${2*q}$ утгатай. Эдгээрийн дундах тоо $a = {a}$, түүнээс хүрэх зай $b = {b}$.", f"$2x$ takes the values ${2*p}$ and ${2*q}$. The number midway between them is $a = {a}$, and the distance from it is $b = {b}$."),
             ("$2x$ ямар хоёр утга авах вэ? Тэдгээрийн дундах тоог олоорой.", "Which two values does $2x$ take? Find the number midway between them."), [f"Eq(Abs(2*({z}) - ({a})), {b})" for z in (p, q)], fig=nl(p - 2, q + 2, (p, True, p, True), (q, True, q, True)))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Абсолют утгатай тэнцэтгэл биш", "Absolute value inequalities"),
         ("Зай бага бол хэрчим («ба»), зай их бол хоёр цацраг («эсвэл») гарна.", "A small distance gives a segment (“and”), a large one gives two rays (“or”)."),
         ("Абсолют утгатай тэнцэтгэл бишийг бодох ба зайгаар тайлбарлах.", "Solve absolute value inequalities and explain them with distances."),
         ("Захын тоонуудыг олж, хооронд нь байгаа нэг тоогоор шалгана.", "Find the end numbers and test one number between them."))


@E.kind("direct", 2, [(10, 3, 1, "\\ge", 1), (5, 2, -4, "<", -7), (8, 4, 3, ">", -12)])
def _(p, q, c, s, d):
    K = Q(p - d, q)
    r = FLIP[s]
    lo, hi = -c - K, -c + K
    small = r in ("<", "\\le")
    bars = f"|{lin(1, c)}|"
    good = mid(lo, r, r, hi) if small else oro(lo, FLIP[r], hi, r)
    other = oro(lo, r, hi, FLIP[r]) if small else mid(lo, FLIP[r], FLIP[r], hi)
    soft = mid(lo, SOFT[r], SOFT[r], hi) if small else oro(lo, SOFT[FLIP[r]], hi, SOFT[r])
    G_ = good if isinstance(good, tuple) else (good, good)
    t = f"{p} - {q}{bars} {s} {d}"
    return P(f"${t}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${t}$.", good,
             [(other, "not-flipped", ("Сөрөг тоонд хуваахад тэмдэг эргэх ёстойг мартжээ.", "The sign should have turned when dividing by a negative number.")), (ge(r, hi), "one-case-only"), (soft, "boundary")],
             (f"$-{q}{bars} {s} {d - p}$. {W(-q, 'dat')} хуваахад тэмдэг эргэнэ: ${bars} {r} {rat(K)}$. Эндээс {G_[0]}.", f"$-{q}{bars} {s} {d - p}$. Dividing by $-{q}$ turns the sign: ${bars} {r} {rat(K)}$. So {G_[1]}."),
             ("Эхлээд абсолют утгыг ганцааруулаарай.", "Get the absolute value alone first."), truth(f"{p} - {q}*Abs({{v}} + ({c})) {PY[s]} {d}", lambda v: OP[r](abs(v + c), K), lo, hi))


@E.kind("explain", 2, [0, 1, 2])
def _(i):
    t, good, w, ex, cond, ins, e = [
        ("|x - 4| > 0", "$x \\ne 4$", [(ALL, "boundary", ("$x = 4$ авч шалгаарай: $0 > 0$ худал.", "Test $x = 4$: $0 > 0$ is false.")), (ge(">", 4), "one-case-only", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (NONE, "wrong-reason", ("$x = 0$ авч шалгаарай.", "Test $x = 0$."))],
         ("Абсолют утга хэзээ ч сөрөг биш. Тэгтэй зөвхөн $x = 4$ үед тэнцэнэ. Бусад бүх тоо тохирно: $x \\ne 4$.", "An absolute value is never negative. It is zero only at $x = 4$. Every other number fits: $x \\ne 4$."), "Abs({v}-4) > 0", lambda v: v != 4, 4),
        ("|3x + 6| \\le 0", "$x = -2$", [(NONE, "wrong-reason", ("Абсолют утга тэгтэй тэнцүү байж болно.", "An absolute value may be equal to zero.")), (ge("\\le", -2), "wrong-reason", ("$x = -3$ авч шалгаарай.", "Test $x = -3$.")), (ALL, "wrong-reason", ("$x = 0$ авч шалгаарай.", "Test $x = 0$."))],
         ("Абсолют утга тэгээс бага байж болохгүй тул $3x + 6 = 0$. Эндээс $x = -2$.", "An absolute value cannot be less than zero, so $3x + 6 = 0$. This gives $x = -2$."), "Abs(3*{v}+6) <= 0", lambda v: v == -2, -2),
        ("4 - |x - 1| \\ge 4", "$x = 1$", [(ALL, "wrong-reason", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ge("\\ge", 1), "wrong-reason", ("$x = 2$ авч шалгаарай.", "Test $x = 2$.")), (NONE, "wrong-reason", ("Абсолют утга тэг байх тохиолдлыг шалгаарай.", "Check the case where the absolute value is zero."))],
         ("$-|x - 1| \\ge 0$ тул $|x - 1| \\le 0$. Абсолют утга тэгээс бага байж болохгүй тул $x = 1$.", "$-|x - 1| \\ge 0$, so $|x - 1| \\le 0$. An absolute value cannot be less than zero, so $x = 1$."), "4 - Abs({v}-1) >= 4", lambda v: v == 1, 1),
    ][i]
    return P(f"${t}$ тэнцэтгэл бишийг хангах бүх $x$-ийг олоорой.", f"Find every $x$ that satisfies ${t}$.", good, w, ex, ("Абсолют утга хамгийн багадаа хэд байх вэ?", "What is the smallest value an absolute value can have?"), truth(cond, ins, e))


@E.kind("figure", 3, [(1, 2, 5, "<", "\\le"), (-2, 1, 4, "\\le", "<"), (3, 1, 3, "<", "<")])
def _(c, r, R_, s, t):
    ci, co = s == "\\le", t == "\\le"
    g = lambda q, u=s, v=t: f"${r} {u} |{lin(1, -q)}| {v} {R_}$"
    return P("Тоон шулуунд будсан бүх тоог нэг давхар тэнцэтгэл бишээр бичээрэй. Дунд хэсэгт нь $|x - c|$ хэлбэрийн илэрхийлэл байна.", "Write all the coloured numbers as one double inequality. Its middle part has the form $|x - c|$.", g(c),
             [(g(c, SOFT[s], SOFT[t]), "boundary", ("Битүү цэг орно, онгорхой цэг орохгүй. Захын тоо бүрийг шалгаарай.", "A filled point belongs and an open one does not. Check every end.")), (g(-c), "sign-lost", ("Хоёр хэсгийн дундах тоог орлуулахад абсолют утга тэг болох ёстой.", "The absolute value must be zero at the number midway between the two parts.")), (f"$|{lin(1, -c)}| {t} {R_}$", "partial-answer", ("Энэ нь дундах будаагүй хэсгийг бас агуулна.", "This also includes the uncoloured part in the middle."))],
             (f"Дундах тоо $c = {c}$. Түүнээс дотор талын захууд ${r}$, гадна талын захууд ${R_}$ нэгж зайтай: {g(c)}.", f"The number in the middle is $c = {c}$. The inner ends are ${r}$ from it and the outer ends are ${R_}$ from it: {g(c)}."),
             ("Хоёр будсан хэсгийн яг дундах тоог олоорой.", "Find the number exactly in the middle of the two coloured parts."), truth(f"And({r} {PY[s]} Abs({{v}} - ({c})), Abs({{v}} - ({c})) {PY[t]} {R_})", lambda v: (OP[t](c - R_, v) and OP[s](v, c - r)) or (OP[s](c + r, v) and OP[t](v, c + R_)), c - R_, c - r, c + r, c + R_),
             fig=nl(c - R_ - 1, c + R_ + 1, (c - R_, co, c - r, ci), (c + r, ci, c + R_, co)))


@E.kind("reverse", 3, [(3, 2), (-4, 3), (-2, 9)])
def _(c, r):
    lo, hi = c - r, c + r
    k = max(abs(lo), abs(hi))
    far = lo if abs(lo) == k else hi
    return P(f"$|{lin(1, -c)}| < {r}$ тэнцэтгэл бишийн шийд бүр $|x| < k$ тэнцэтгэл бишийг хангана. $k$-ийн хамгийн бага утгыг олоорой.", f"Every solution of $|{lin(1, -c)}| < {r}$ also satisfies $|x| < k$. Find the least possible value of $k$.", n(k),
             [(n(min(abs(lo), abs(hi))), "wrong-side", ("Нөгөө захын тоо тэгээс илүү хол байна.", "The other end is farther from zero.")), (n(r), "wrong-reason", (f"Энэ нь {W(c, 'abl')} хэмжсэн зай. $|x|$ нь тэгээс хэмжсэн зай.", f"That is a distance from ${c}$. But $|x|$ is the distance from zero.")), (n(k + 1), "one-step-off", (f"$k = {k}$ байхад ч хангалттай, учир нь ${far}$ өөрөө шийд биш.", f"$k = {k}$ is already enough, because ${far}$ is not a solution itself."))],
             (f"Шийд нь ${lo} < x < {hi}$. Тэгээс хамгийн хол зах нь ${far}$. Иймд $k = {k}$.", f"The solution is ${lo} < x < {hi}$. The end farthest from zero is ${far}$. So $k = {k}$."),
             ("Эхний тэнцэтгэл бишийн шийдийг тоон шулуун дээр зураарай.", "Draw the solution of the first inequality on a number line."), [f"Eq(Max(Abs({lo}), Abs({hi})), {k})", f"Eq(Abs({lo} - ({c})), {r})", f"Eq(Abs({hi} - ({c})), {r})"])


@E.kind("multi-step", 2, [(40, "\\le", "\\le", 100), (15, "<", "\\le", 30), (8, "\\le", "<", 20)])
def _(a, s, t, b):
    first, last = a + (s == "<"), b - (t == "<")
    h = last - first + 1
    return P(f"${a} {s} |x| {t} {b}$ тэнцэтгэл бишийг хангах бүхэл тоо хэд байх вэ?", f"How many integers satisfy ${a} {s} |x| {t} {b}$?", n(2 * h),
             [(n(h), "one-case-only", ("Зөвхөн эерэг тоог тоолжээ.", "Only the positive numbers were counted.")), (n(2 * h - 2), "one-step-off", ("Тал бүрд нэг тоо дутуу тоолжээ.", "One number is missing on each side.")), (n(2 * h + 1), "wrong-reason", ("Тэг энэ нөхцөлийг хангахгүй.", "Zero does not satisfy the condition."))],
             (f"Эерэг тоонууд нь {W(first, 'abl')} ${last}$ хүртэл ${h}$ ширхэг. Эсрэг тоонууд нь ч бас ${h}$. Нийт ${2*h}$.", f"The positive ones run from ${first}$ to ${last}$, which is ${h}$ numbers. Their opposites are another ${h}$. That makes ${2*h}$."),
             ("Эхлээд эерэг тоонуудыг тоолоорой.", "Count the positive numbers first."), [f"Eq({sum(1 for v in range(-400, 400) if OP[s](a, abs(v)) and OP[t](abs(v), b))}, {2*h})", f"Eq(2*({last} - {first} + 1), {2*h})"])


@E.kind("figure", 2, [(-4, 8, "<"), (5, -3, "<"), (-7, 2, "\\le")])
def _(a, b, s):
    m = Q(a + b, 2)
    r = s if a < b else FLIP[s]
    q = ("бага", "less than") if s == "<" else ("ихгүй", "not greater than")
    g = lambda u, v: f"$x {u} {dec(v)}$"
    return P(f"Тоон шулуунд $A$ ба $B$ цэгийг тэмдэглэжээ. $x$ тооноос $A$ хүртэлх зай нь $B$ хүртэлх зайнаас {q[0]}. Ийм бүх $x$-ийг абсолют утга ашиглахгүйгээр, тэнцэтгэл бишээр бичээрэй.", f"The points $A$ and $B$ are marked on the number line. The distance from $x$ to $A$ is {q[1]} the distance to $B$. Write an inequality without absolute values for all such $x$.", g(r, m),
             [(g(FLIP[r], m), "wrong-side", ("Энэ тоонууд $B$-д ойр.", "These numbers are nearer to $B$.")), (g(SOFT[r], m), "boundary", ("Дундах цэг дээр хоёр зай тэнцүү. Энэ тоо нөхцөлийг хангах уу?", "At the midpoint the two distances are equal. Does that number satisfy the condition?")), (mid(min(a, b), "<", "<", max(a, b)), "wrong-reason", ("$B$-д ойр тоонууд ч энд орсон байна.", "This also includes numbers that are nearer to $B$."))],
             (f"$|{lin(1, -a)}| {s} |{lin(1, -b)}|$. Хоёр зай тэнцэх цэг нь дундах ${dec(m)}$. $A$ байгаа талын тоонууд тохирно: {g(r, m)}.", f"$|{lin(1, -a)}| {s} |{lin(1, -b)}|$. The distances are equal at the midpoint ${dec(m)}$. The numbers on the side of $A$ fit: {g(r, m)}."),
             ("Хоёр цэгээс ижил зайтай цэг хаана байна вэ?", "Where is the point at equal distances from both?"), truth(f"Abs({{v}} - ({a})) {PY[s]} Abs({{v}} - ({b}))", lambda v: OP[r](v, m), m, a, b), fig=marks(min(a, b) - 2, max(a, b) + 2, [("A", a), ("B", b)], None if abs(b - a) < 13 else tuple(range(-6, 13, 2))))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Бодит нөхцөлийн загвар", "Modelling real conditions"),
          ("Хувьсагчаа тодорхойлж, нөхцөлийг тэнцэтгэл бишээр бичээд бодно. Хариуг нөхцөлд нь шалгана.", "Name the variable, write the condition as an inequality and solve it. Check the answer in the story."),
          ("Үнэ, нас, уусмал, хэмжилтийн нөхцөлийг тэнцэтгэл бишээр загварчлах.", "Model conditions on prices, ages, mixtures and measurements with inequalities."),
          ("Захын тоо нөхцөлийг хангах эсэхийг эцэст нь шалгана.", "At the end check whether the end number satisfies the condition."))


@F_.kind("modelling", 2, [(41, 9, 3, 0), (38, 6, 4, 1), (70, 10, 5, 2)])
def _(a, b, k, i):
    big_, sm, g1, g2, en1, en2, w1, w2 = [("Аав", "хүү", "Аавын", "хүүгийн", "A father", "his son", "father", "son"), ("Ээж", "охин", "Ээжийн", "охины", "A mother", "her daughter", "mother", "daughter"), ("Өвөө", "ач хүү", "Өвөөгийн", "ач хүүгийн", "A grandfather", "his grandson", "grandfather", "grandson")][i]
    e = Q(a - k * b, k - 1)
    y, w = math.floor(e) + 1, math.floor(Q(a - k * b, k)) + 1
    U = lambda v: (f"${v}$ жил", f"${v}$ years")
    return P(f"{big_} ${a}$, {sm} нь ${b}$ настай. Хамгийн багадаа хэдэн бүтэн жилийн дараа {g1.lower()} нас {g2} насыг {W(k, 'ins')} үржүүлснээс бага болох вэ?", f"{en1} is ${a}$ and {en2} is ${b}$ years old. What is the least whole number of years after which the {w1}'s age is less than ${k}$ times the {w2}'s age?", U(y),
             [(U(w), "partial-answer", (f"{g1} нас ч бас нэмэгдэнэ.", f"The {w1} also gets older.")), (U(y - 1), "one-step-off", ("Энэ үед нөхцөл хараахан биелээгүй байна.", "By then the condition does not hold yet.")), (U(y + 1), "one-step-off", ("Нөхцөл үүнээс өмнө аль хэдийн биелсэн.", "The condition holds earlier than that.")), (U(a - k * b), "partial-answer")],
             (f"$t$ жилийн дараа ${a} + t < {k}({b} + t)$ байна. ${a} + t < {k*b} + {k}t$, ${a - k*b} < {k-1}t$, $t > {rat(e)}$. Хамгийн бага бүхэл тоо нь ${y}$.", f"After $t$ years ${a} + t < {k}({b} + t)$. This is ${a} + t < {k*b} + {k}t$, so ${a - k*b} < {k-1}t$ and $t > {rat(e)}$. The least whole number is ${y}$."),
             ("$t$ жилийн дараа хоёр хүн тус бүр хэдэн настай болох вэ?", "How old is each of them after $t$ years?"), [f"{a} + {y} < {k}*({b} + {y})", f"Not({a} + {y-1} < {k}*({b} + {y-1}))"])


@F_.kind("figure", 2, [("t", 1, 3, 4), ("t", 2, 5, 3), ("s", 1, 5, 6)])
def _(kind, p, w, h):
    m = 3 if kind == "t" else 4
    e = Q(2 * h + 2 * w - m * p, m - 2)
    assert e > 0
    if kind == "t":
        pts, sh = {"a": (0, 0), "b": (4, 0), "c": (2, 3.46)}, [polygon("a", "b", "c"), seg("a", "b", f"x + {p}"), seg("c", "a", f"x + {p}")]
        nm = ("зөв гурвалжин", "Гурвалжны", "equilateral triangle", "triangle", "гурван", "three")
    else:
        pts, sh = {"a": (0, 0), "b": (3.4, 0), "c": (3.4, 3.4), "d": (0, 3.4)}, [polygon("a", "b", "c", "d"), seg("a", "b", f"x + {p}"), seg("d", "a", f"x + {p}")]
        nm = ("квадрат", "Квадратын", "square", "square", "дөрвөн", "four")
    pts.update(q=(6, 0), r=(11, 0), s=(11, 2.4), t=(6, 2.4))
    sh += [polygon("q", "r", "s", "t"), seg("q", "r", f"x + {h}"), seg("r", "s", str(w))]
    return P(f"Зурагт {nm[0]} ба тэгш өнцөгтийн талын уртыг сантиметрээр өгчээ. {nm[1]} периметр тэгш өнцөгтийн периметрээс их байх бүх $x$-ийг тэнцэтгэл бишээр бичээрэй. Зургийг масштабгүй зурсан.", f"The sides of the {nm[2]} and the rectangle are given in centimetres. Write an inequality for all $x$ for which the perimeter of the {nm[3]} is greater than the perimeter of the rectangle. The figure is not to scale.", ge(">", e),
             [(ge("<", e), "wrong-side"), (ge(">", Q(h + w - m * p, m - 1)), "partial-answer", ("Тэгш өнцөгтийн периметрт тал бүр хоёр удаа орно.", "In the perimeter of a rectangle each side is counted twice.")), (ge(">", Q(2 * h + 2 * w - p, m - 2)), "partial-answer", (f"$x + {p}$ урттай тал {nm[4]} ширхэг. ${p}$ мөн {nm[4]} удаа нэмэгдэнэ.", f"There are {nm[5]} sides of length $x + {p}$, so the ${p}$ is added {nm[5]} times too."))],
             (f"${m}(x + {p}) > 2(x + {h}) + 2 \\cdot {w}$, ${m}x + {m*p} > 2x + {2*h+2*w}$. Эндээс $x > {rat(e)}$.", f"${m}(x + {p}) > 2(x + {h}) + 2 \\cdot {w}$, that is ${m}x + {m*p} > 2x + {2*h+2*w}$. So $x > {rat(e)}$."),
             ("Хоёр периметрийг $x$-ээр илэрхийлээрэй.", "Write both perimeters with $x$."), truth(f"{m}*({{v}} + {p}) > 2*({{v}} + {h}) + 2*{w}", lambda v: v > e, e), fig=geo_fig(pts, sh))


@F_.kind("modelling", 3, [(12, 20, 15), (8, 25, 10), (30, 8, 5)])
def _(m, p, q):
    salt = Q(m * p, 100)
    e = salt * 100 / q - m
    U = lambda v: (f"${dec(v)}$ кг", f"${dec(v)}$ kg")
    return P(f"${m}$ кг уусмалын ${p}\\%$ нь давс. Давсны агууламжийг ${q}\\%$-иас ихгүй болгохын тулд хамгийн багадаа хэдэн килограмм ус нэмэх вэ?", f"A solution of ${m}$ kg contains ${p}\\%$ salt. What is the least number of kilograms of water that must be added so that the salt content is at most ${q}\\%$?", U(e),
             [(U(e + m), "partial-answer", ("Энэ бол шинэ уусмалын нийт масс.", "That is the total mass of the new solution.")), (U(Q(m * (p - q), 100)), "wrong-reason", ("Хоёр хувийн ялгаврыг анхны массаас олжээ. Ус нэмэхэд нийт масс өөрчлөгдөнө.", "The difference of the percentages was taken from the original mass. Adding water changes the total mass.")), (U(Q(m * (p - q), p)), "wrong-reason", ("Нийт масс нь ус нэмэхэд өсөхийг тооцоогүй байна.", "This does not take into account that the total mass grows when water is added."))],
             (f"Давс ${dec(salt)}$ кг хэвээр үлдэнэ. $w$ кг ус нэмбэл ${dec(salt)} \\le {dec(Q(q, 100))}({m} + w)$, ${m} + w \\ge {rat(e + m)}$, $w \\ge {rat(e)}$.", f"The salt stays at ${dec(salt)}$ kg. With $w$ kg of water added ${dec(salt)} \\le {dec(Q(q, 100))}({m} + w)$, so ${m} + w \\ge {rat(e + m)}$ and $w \\ge {rat(e)}$."),
             ("Ус нэмэхэд давсны масс өөрчлөгдөх үү?", "Does the mass of the salt change when water is added?"), [f"Eq({S(salt)}/({m} + {S(e)}), Rational({q}, 100))", f"{S(salt)}/({m} + {S(e)} - Rational(1,10)) > Rational({q}, 100)"])


@F_.kind("figure", 3, [((0, 500), (6000, 300), (18000, 200)), ((0, 400), (5000, 200), (15000, 150)), ((3000, 500), (9000, 350), (24000, 200))])
def _(pa, pb, pc):
    x = lambda p, q: Q(q[0] - p[0], p[1] - q[1])
    lo, hi, ac = x(pa, pb), x(pb, pc), x(pa, pc)
    assert lo < ac < hi
    g = lambda a, s, t, b: mid(a, s, t, b, "n")
    good = g(lo, "<", "<", hi)
    rows = lambda h: [[h[0], *(f"${big(p[0])}$" for p in (pa, pb, pc))], [h[1], *(f"${big(p[1])}$" for p in (pa, pb, pc))]]
    cost = lambda p: f"{p[0]} + {p[1]}*{{v}}"
    f = lambda p: f"{big(p[0])} + {p[1]}n" if p[0] else f"{p[1]}n"
    return P("Хэвлэлийн газрын гурван үнийн багцыг хүснэгтэд төгрөгөөр өгчээ." + table(["", "$A$", "$B$", "$C$"], rows(("Суурь төлбөр", "Нэг хуудас"))) + "$n$ хуудас хэвлүүлэхэд $B$ багц $A$ ба $C$ багцын аль алинаас нь хямд байна. $n$-ийн утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             "The table gives three price plans of a print shop, in tugriks." + table(["", "$A$", "$B$", "$C$"], rows(("Fixed fee", "One page"))) + "For $n$ pages plan $B$ is cheaper than both $A$ and $C$. Write the values of $n$ as a double inequality.", good,
             [(g(lo, "\\le", "\\le", hi), "boundary", ("Захын утгад $B$ багц өөр нэг багцтай ижил үнэтэй.", "At the end values plan $B$ costs the same as another plan.")), (g(lo, "<", "<", ac), "wrong-reason", ("Энэ дээд зах дээр $A$, $C$ хоёр тэнцэнэ. $B$-г $C$-тэй жишнэ.", "This upper end is where $A$ and $C$ are equal. Compare $B$ with $C$.")), (g(ac, "<", "<", hi), "wrong-reason", ("Энэ доод зах дээр $A$, $C$ хоёр тэнцэнэ. $B$-г $A$-тай жишнэ.", "This lower end is where $A$ and $C$ are equal. Compare $B$ with $A$."))],
             (f"$A$-аас хямд: ${f(pb)} < {f(pa)}$, $n > {rat(lo)}$. $C$-ээс хямд: ${f(pb)} < {f(pc)}$, $n < {rat(hi)}$. Хоёулаа биелнэ: {good}.", f"Cheaper than $A$: ${f(pb)} < {f(pa)}$, $n > {rat(lo)}$. Cheaper than $C$: ${f(pb)} < {f(pc)}$, $n < {rat(hi)}$. Both hold: {good}."),
             ("$B$ багцыг $A$ ба $C$-тэй тус тусад нь жишээрэй.", "Compare plan $B$ with $A$ and with $C$ separately."), truth(f"And({cost(pb)} < {cost(pa)}, {cost(pb)} < {cost(pc)})", lambda v: lo < v < hi, lo, hi))


@F_.kind("modelling", 2, [("\\frac{s}{5} - 20", Q(1, 5), -20, 2, 8), ("\\frac{s}{4} - 10", Q(1, 4), -10, -5, 15), ("50 - \\frac{s}{2}", Q(-1, 2), 50, 10, 30)])
def _(t, k, b, p, q):
    lo, hi = sorted([(p - b) / k, (q - b) / k])
    wl, wh = sorted([(p + b) / k, (q + b) / k])
    good = oro(lo, "<", hi, ">", "s")
    v1, v2 = rat((p - b) / k), rat((q - b) / k)
    return P(f"Мэдрэгчийн заалт $s$ байхад агуулахын температур $t = {t}$ градус байна. $t < {p}$ эсвэл $t > {q}$ болоход дохио дуугарна. Дохио дуугарах $s$-ийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"When a sensor shows $s$, the temperature in a storeroom is $t = {t}$ degrees. An alarm sounds when $t < {p}$ or $t > {q}$. Write inequalities for all values of $s$ at which the alarm sounds.", good,
             [(mid(lo, "\\le", "\\le", hi, "s"), "and-or-swapped", ("Эдгээр утгад дохио дуугарахгүй.", "At these values the alarm is silent.")), (oro(wl, "<", wh, ">", "s"), "moved-without-sign"), (oro(lo, "\\le", hi, "\\ge", "s"), "boundary", ("Захын хоёр утгад дохио дуугарахгүй.", "At the two end values the alarm is silent."))],
             (f"$t = {p}$ үед $s = {v1}$, $t = {q}$ үед $s = {v2}$. " + ("$s$-ийн коэффициент сөрөг тул тэмдэг эргэнэ." if k < 0 else "$s$-ийн коэффициент эерэг тул тэмдэг эргэхгүй.") + f" Иймд {good[0]}.", f"$t = {p}$ gives $s = {v1}$ and $t = {q}$ gives $s = {v2}$. " + ("The coefficient of $s$ is negative, so the signs turn." if k < 0 else "The coefficient of $s$ is positive, so the signs stay.") + f" So {good[1]}."),
             ("$t$-ийн оронд $s$-тэй илэрхийллийг тавьж хоёр тэнцэтгэл бишийг бодоорой.", "Put the expression with $s$ in place of $t$ and solve the two inequalities."), truth(f"Or({S(k)}*{{v}} + ({b}) < {p}, {S(k)}*{{v}} + ({b}) > {q})", lambda v: v < lo or v > hi, lo, hi))


@F_.kind("modelling", 3, [(15, 6000, 10), (20, 5000, 10), (30, 12000, 25)])
def _(p, c, q):
    e, w = Q(c * (100 - q), p - q), Q(c * 100, p - q)
    g = lambda s, v: f"$x {s} {big(v)}$"
    k1, k2, k3, c2 = dec(Q(100 - p, 100)), dec(Q(100 - q, 100)), dec(Q(p - q, 100)), big(c * (100 - q) // 100)
    return P(f"Хоёр дэлгүүр ижил барааг $x$ төгрөгөөр зарна. Эхнийх нь ${p}\\%$ хямдруулна. Хоёр дахь нь эхлээд ${big(c)}$ төгрөг хасаж, үлдсэн үнийг ${q}\\%$ хямдруулна. Эхний дэлгүүрт хямд байх $x$-ийн утгыг тэнцэтгэл бишээр бичээрэй.", f"Two shops sell the same item for $x$ tugriks. The first gives a discount of ${p}\\%$. The second first takes off ${big(c)}$ tugriks and then gives ${q}\\%$ off what is left. Write an inequality for the values of $x$ for which the first shop is cheaper.", g(">", e),
             [(g("<", e), "not-flipped", ("Сөрөг тоонд хуваахад тэмдэг эргэнэ. Том тоо авч шалгаарай.", "Dividing by a negative number turns the sign. Test a large number.")), (g(">", w), "partial-answer", (f"${k2}$ үржигдэхүүн хассан ${big(c)}$ төгрөгт бас хамаарна.", f"The factor ${k2}$ also applies to the ${big(c)}$ tugriks taken off.")), (g("\\ge", e), "boundary", ("Энэ үнэд хоёр дэлгүүрийн үнэ ижил болно.", "At this price the two shops cost the same."))],
             (f"${k1}x < {k2}(x - {big(c)})$, ${k1}x < {k2}x - {c2}$, ${k3}x > {c2}$. Эндээс {g('>', e)}.", f"${k1}x < {k2}(x - {big(c)})$, so ${k1}x < {k2}x - {c2}$ and ${k3}x > {c2}$. This gives {g('>', e)}."),
             (f"${p}\\%$ хямдарсны дараа үнийн хэдэн хувь үлдэх вэ?", f"What percentage of the price is left after a discount of ${p}\\%$?"), [f"Eq({100-p}*{e}, {100-q}*({e} - {c}))", f"{100-p}*({e}+100) < {100-q}*({e} + 100 - {c})", f"{100-p}*({e}-100) > {100-q}*({e} - 100 - {c})"])


@F_.kind("modelling", 3, [(30, "0.2", 50, "0.3"), (12, "0.1", 20, "0.1"), (25, "0.5", 40, "0.2")])
def _(a, r, b, s):
    r_, s_ = Q(r), Q(s)
    c, d = 2 * (a + b), 2 * (r_ + s_)
    g = lambda c_, v: f"$|P - {c_}| \\le {dec(v)}$"
    e1, e2 = f"2({dec(a - r_)} + {dec(b - s_)}) = {dec(c - d)}", f"2({dec(a + r_)} + {dec(b + s_)}) = {dec(c + d)}"
    return P(f"Тэгш өнцөгт хавтангийн өргөн $a$, урт $b$ сантиметр бөгөөд $|a - {a}| \\le {r}$, $|b - {b}| \\le {s}$. Периметр $P$-ийн боломжит бүх утгыг $|P - c| \\le d$ хэлбэрээр бичээрэй.", f"A rectangular plate is $a$ centimetres wide and $b$ centimetres long, where $|a - {a}| \\le {r}$ and $|b - {b}| \\le {s}$. Write all possible values of the perimeter $P$ in the form $|P - c| \\le d$.", g(c, d),
             [(g(c, r_ + s_), "partial-answer", ("Тал бүр периметрт хоёр удаа орох тул зөрүү нь ч хоёр удаа орно.", "Each side is counted twice in the perimeter, so its error is counted twice as well.")), (g(a + b, r_ + s_), "partial-answer", ("Энэ нь зөвхөн хоёр талын нийлбэр.", "That is the sum of two sides only.")), (g(c, r_ * s_), "wrong-reason", ("Хоёр зөрүүг үржүүлэхгүй, нэмнэ.", "The two errors are added, not multiplied."))],
             (f"Хамгийн бага периметр ${e1}$, хамгийн их нь ${e2}$. Дундах утга ${c}$, түүнээс хүрэх зай ${dec(d)}$.", f"The least perimeter is ${e1}$ and the greatest is ${e2}$. The middle is ${c}$ and the distance from it is ${dec(d)}$."),
             ("Хамгийн бага ба хамгийн их периметрийг олоорой.", "Find the least and the greatest perimeter."), [f"Eq(2*({a}+{S(r_)}+{b}+{S(s_)}) - {c}, {S(d)})", f"Eq({c} - 2*({a}-{S(r_)}+{b}-{S(s_)}), {S(d)})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг олоод зөв хариуг бичнэ.", "Each solution has one mistake. Find it and write the right answer."),
         ("Бэлэн бодолтын алдааг олж, зөв шийдийг бичих.", "Find the mistake in a worked solution and write the right one."),
         ("Алдаатай хариунаас нэг тоо авч анхны нөхцөлд орлуулж шалгана.", "Take a number from the wrong answer and test it in the original condition."))


@G.kind("find-the-mistake", 2, [("\\frac{x - 1}{2} - \\frac{x + 3}{4} < 1", 4, "2(x - 1) - x + 3 < 4", "2(x - 1) - (x + 3) < 4", "2x - 2 - x - 3 < 4", "<", 9, 3, 6, "({v}-1)/2 - ({v}+3)/4 < 1"),
                                 ("\\frac{x + 1}{3} - \\frac{x - 2}{6} \\ge 2", 6, "2(x + 1) - x - 2 \\ge 12", "2(x + 1) - (x - 2) \\ge 12", "2x + 2 - x + 2 \\ge 12", "\\ge", 8, 12, -2, "({v}+1)/3 - ({v}-2)/6 >= 2"),
                                 ("\\frac{2x + 1}{3} - \\frac{x - 4}{2} > 2", 6, "2(2x + 1) - 3x - 12 > 12", "2(2x + 1) - 3(x - 4) > 12", "4x + 2 - 3x + 12 > 12", ">", -2, 22, -12, "(2*{v}+1)/3 - ({v}-4)/2 > 2")])
def _(t, m, bad, ok, op, s, e, w, w2, py):
    return P(f"Билгүүн ${t}$ тэнцэтгэл бишийн хоёр талыг {W(m, 'ins')} үржүүлж ${bad}$ гэж бичээд {ge(s, w)} гэсэн хариу гаргав. Алдааг засаж, зөв шийдийг бичээрэй.", f"Bilguun multiplied both sides of ${t}$ by ${m}$, wrote ${bad}$ and got {ge(s, w)}. Correct the mistake and write the right solution.", ge(s, e),
             [(ge(s, w), "same-answer"), (ge(s, w2), "partial-answer", ("Баруун талын тоог бас үржүүлэх ёстой.", "The number on the right must be multiplied too.")), (ge(FLIP[s], e), "flipped-needlessly")],
             (f"Хасах тэмдэг хоёр дахь хүртвэрт бүхэлд нь хамаарна: ${ok}$. Хаалт нээвэл ${op}$, эндээс {ge(s, e)}.", f"The minus sign belongs to the whole second numerator: ${ok}$. Opening the brackets gives ${op}$, so {ge(s, e)}."),
             ("Бутархайн зураас хаалтын үүрэг гүйцэтгэнэ.", "A fraction bar works like a bracket."), truth(py, lambda v: OP[s](v, e), e))


@G.kind("find-the-mistake", 2, [("|x| > -3", ("Нарантуяа", "Narantuya"), 0, [(NONE, "same-answer"), (oro(-3, "<", 3, ">"), "wrong-reason", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ge(">", -3), "wrong-reason", ("$x = -10$ авч шалгаарай.", "Test $x = -10$."))], "", "Abs({v}) > -3"),
                                 ("|x + 5| + 7 < 4", ("Тэмүүлэн", "Temuulen"), 1, [(ALL, "same-answer"), (mid(-8, "<", "<", -2), "sign-lost", ("$x = -5$ авч шалгаарай.", "Test $x = -5$.")), (ge("<", -8), "wrong-reason", ("$x = -10$ авч шалгаарай.", "Test $x = -10$."))], "|x + 5| < -3", "Abs({v}+5)+7 < 4"),
                                 ("5 - |x| \\le 9", ("Нарантуяа", "Narantuya"), 0, [(NONE, "same-answer"), (mid(-4, "\\le", "\\le", 4), "wrong-reason", ("$x = 10$ авч шалгаарай.", "Test $x = 10$.")), (ge("\\ge", -4), "wrong-reason", ("$x = -10$ авч шалгаарай.", "Test $x = -10$."))], "|x| \\ge -4", "5-Abs({v}) <= 9")])
def _(t, nm, none, w, step, py):
    good = NONE if none else ALL
    said = ("дурын тоо шийд болно", "any number is a solution") if none else ("абсолют утга сөрөг байдаггүй тул шийдгүй", "an absolute value is never negative, so there is no solution")
    b = f"${step}$. " if step else ""
    ex = (f"{b}Зай сөрөг тооноос бага байж болохгүй тул шийдгүй.", f"{b}A distance cannot be less than a negative number, so there is no solution.") if none else (f"{b}Зай хэзээ ч сөрөг биш тул сөрөг тооноос үргэлж их. Иймд дурын тоо шийд болно.", f"{b}A distance is never negative, so it is always greater than a negative number. Any number is a solution.")
    return P(f"{nm[0]} ${t}$ тэнцэтгэл бишийг бодоод «{said[0]}» гэж дүгнэв. Энэ дүгнэлт буруу. Зөв хариуг бичээрэй.", f"{nm[1]} looked at ${t}$ and said: “{said[1]}”. This is wrong. Write the right answer.", good, w, ex,
             ("Абсолют утгыг ганцааруулаад нэг тоо орлуулж шалгаарай.", "Get the absolute value alone and test one number."), truth(py, lambda v: not none, -8, -5, -3, 3))


@G.kind("find-the-mistake", 2, [("|x - 6| = 2x", "x - 6 = 2x", "x - 6 = -2x", -6, 2, "Eq(Abs({v}-6), 2*{v})"), ("|x + 9| = 2x", "x + 9 = 2x", "x + 9 = -2x", 9, -3, "Eq(Abs({v}+9), 2*{v})"), ("|x - 12| = 3x", "x - 12 = 3x", "x - 12 = -3x", -6, 3, "Eq(Abs({v}-12), 3*{v})")])
def _(t, e1, e2, r1, r2, py):
    good, bad, k = max(r1, r2), min(r1, r2), int(t[-2])
    return P(f"Сараа ${t}$ тэгшитгэлийг ${e1}$ ба ${e2}$ гэж салгаж бодоод $x = {r1}$, $x = {r2}$ гэсэн хоёр хариу гаргав. Хариуг анхны тэгшитгэлд шалгаж, зөв шийдийг бичээрэй.", f"Saraa split ${t}$ into ${e1}$ and ${e2}$ and got two answers, $x = {r1}$ and $x = {r2}$. Check them in the original equation and write the right solution.", two(good),
             [(two(r1, r2), "same-answer", (f"$x = {bad}$ утгыг анхны тэгшитгэлд орлуулаарай.", f"Put $x = {bad}$ into the original equation.")), (two(bad), "wrong-side", ("Энэ утгад баруун тал сөрөг болно.", "For this value the right side is negative.")), (NONE, "wrong-reason", (f"$x = {good}$ утгыг анхны тэгшитгэлд орлуулаарай.", f"Put $x = {good}$ into the original equation."))],
             (f"$x = {bad}$ үед баруун тал ${k} \\cdot ({bad}) = {k*bad}$ сөрөг, харин абсолют утга сөрөг байж болохгүй. $x = {good}$ үед хоёр тал ${k*good}$. Шийд нь $x = {good}$.", f"At $x = {bad}$ the right side is ${k} \\cdot ({bad}) = {k*bad}$, which is negative, but an absolute value cannot be negative. At $x = {good}$ both sides are ${k*good}$. The solution is $x = {good}$."),
             ("Баруун талын илэрхийлэл сөрөг байж болох уу?", "Can the right side be negative?"), [py.format(v=good), f"Not({py.format(v=f'({bad})')})"])


@G.kind("find-the-mistake", 3, [("(a - 3)x > 2(a - 3)", "a - 3", "a < 3", ">", 2, "({k}-3)*{v} > 2*({k}-3)", 1), ("(k - 5)x \\le 4(k - 5)", "k - 5", "k < 5", "\\le", 4, "({k}-5)*{v} <= 4*({k}-5)", -2), ("(1 - m)x < 3(1 - m)", "1 - m", "m > 1", "<", 3, "(1-({k}))*{v} < 3*(1-({k}))", 6)])
def _(t, d, c, s, e, py, k):
    r = FLIP[s]
    return P(f"Мөнхөө ${t}$ тэнцэтгэл бишийн хоёр талыг ${d}$ илэрхийлэлд хувааж, {ge(s, e)} гэж бичив. Энэ нь ${c}$ үед буруу. ${c}$ үеийн зөв шийдийг бичээрэй.", f"Munkhuu divided both sides of ${t}$ by ${d}$ and wrote {ge(s, e)}. This is wrong when ${c}$. Write the right solution for ${c}$.", ge(r, e),
             [(ge(s, e), "same-answer"), (ge(r, -e), "sign-lost", ("Хоёр тал ижил үржигдэхүүнтэй тул захын тоо хэвээр үлдэнэ.", "Both sides have the same factor, so the end number stays as it is.")), (ge(SOFT[r], e), "boundary")],
             (f"${c}$ үед ${d}$ сөрөг. Сөрөг тоонд хуваахад тэмдэг эргэнэ: {ge(r, e)}.", f"When ${c}$, the number ${d}$ is negative. Dividing by a negative number turns the sign: {ge(r, e)}."),
             (f"${c}$ үед ${d}$ эерэг үү, сөрөг үү?", f"Is ${d}$ positive or negative when ${c}$?"), truth(py.replace("{k}", str(k)), lambda v: OP[r](v, e), e))


@G.kind("find-the-mistake", 3, [("\\frac{12}{x} > 3", ge("<", 4), "$x = -1$ шийд биш", "$x = -1$ is not a solution", mid(0, "<", "<", 4), [(ge("<", 4), "same-answer"), (ge(">", 4), "wrong-side", ("$x = 6$ авч шалгаарай.", "Test $x = 6$.")), (oro(0, "<", 4, ">"), "wrong-side", ("$x = 1$ авч шалгаарай.", "Test $x = 1$."))], ("$x > 0$ үед $12 > 3x$, $x < 4$. $x < 0$ үед бутархай сөрөг тул $3$-аас их байж чадахгүй. Иймд $0 < x < 4$.", "For $x > 0$ we get $12 > 3x$, so $x < 4$. For $x < 0$ the fraction is negative and cannot be greater than $3$. So $0 < x < 4$."), "12/{v} > 3", lambda v: 0 < v < 4, 4),
                                 ("\\frac{18}{x} \\ge 2", ge("\\le", 9), "$x = -1$ шийд биш", "$x = -1$ is not a solution", mid(0, "<", "\\le", 9), [(ge("\\le", 9), "same-answer"), (mid(0, "\\le", "\\le", 9), "boundary", ("Тэгд хувааж болохгүй.", "Division by zero is not possible.")), (ge("\\ge", 9), "wrong-side", ("$x = 18$ авч шалгаарай.", "Test $x = 18$."))], ("$x > 0$ үед $18 \\ge 2x$, $x \\le 9$. $x < 0$ үед бутархай сөрөг тул $2$-оос багагүй байж чадахгүй. Иймд $0 < x \\le 9$.", "For $x > 0$ we get $18 \\ge 2x$, so $x \\le 9$. For $x < 0$ the fraction is negative and cannot be at least $2$. So $0 < x \\le 9$."), "18/{v} >= 2", lambda v: 0 < v <= 9, 9),
                                 ("\\frac{10}{x} < 5", ge(">", 2), "$x = -1$ ч бас шийд", "$x = -1$ is a solution as well", oro(0, "<", 2, ">"), [(ge(">", 2), "same-answer"), (mid(0, "<", "<", 2), "wrong-side", ("$x = 1$ авч шалгаарай.", "Test $x = 1$.")), (ge("<", 2), "wrong-side", ("$x = 1$ авч шалгаарай.", "Test $x = 1$."))], ("$x > 0$ үед $10 < 5x$, $x > 2$. $x < 0$ үед бутархай сөрөг тул $5$-аас үргэлж бага. Иймд $x < 0$ эсвэл $x > 2$.", "For $x > 0$ we get $10 < 5x$, so $x > 2$. For $x < 0$ the fraction is negative and always less than $5$. So $x < 0$ or $x > 2$."), "10/{v} < 5", lambda v: v < 0 or v > 2, 2)])
def _(t, got, f1, f2, good, w, ex, py, ins, e):
    return P(f"Дорж ${t}$ тэнцэтгэл бишийн хоёр талыг $x$-ээр үржүүлээд {got} гэсэн хариу гаргав. Гэтэл {f1}. Зөв шийдийг бичээрэй.", f"Dorj multiplied both sides of ${t}$ by $x$ and got {got}. But {f2}. Write the right solution.", good, w, ex,
             ("$x$ сөрөг байвал үржүүлэхэд юу болох вэ? $x > 0$ ба $x < 0$ тохиолдлыг тусад нь бодоорой.", "What happens on multiplying if $x$ is negative? Treat $x > 0$ and $x < 0$ separately."), truth(py, ins, e, skip=(0,)))


@G.kind("find-the-mistake", 3, [(-4, "<", 3), (-2, "<", 5), (-6, "\\le", 1)])
def _(a, s, b):
    M, m_ = max(a * a, b * b), min(a * a, b * b)
    g = lambda p, u, v, q: mid(p, u, v, q, "x^2")
    far = a if a * a == M else b
    good = g(0, "\\le", s, M)
    samp = [(a + Q(b - a, 60) * i) ** 2 for i in range(61)] + [Q(0)]
    return P(f"${a} {s} x {s} {b}$ байна. Энхжин захын тоонуудыг квадрат зэрэгт дэвшүүлээд {g(m_, s, s, M)} гэж бичив. Энэ буруу. $x^2$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"It is known that ${a} {s} x {s} {b}$. Enkhjin squared the end numbers and wrote {g(m_, s, s, M)}. This is wrong. Write all possible values of $x^2$ as a double inequality.", good,
             [(g(m_, s, s, M), "same-answer", ("$x = 0$ энэ завсарт орно. Түүний квадрат хэд вэ?", "$x = 0$ lies in this interval. What is its square?")), (g(0, "<", s, M), "boundary", ("$x = 0$ үед $x^2 = 0$ болно.", "At $x = 0$ we get $x^2 = 0$.")), (g(0, "\\le", s, m_), "wrong-side", ("Тэгээс хамгийн хол захын тоог авна.", "Take the end that is farthest from zero."))],
             (f"$x = 0$ боломжтой тул хамгийн бага утга $0$. Тэгээс хамгийн хол зах ${far}$, квадрат нь ${M}$. Иймд {good}.", f"$x = 0$ is possible, so the least value is $0$. The end farthest from zero is ${far}$ and its square is ${M}$. So {good}."),
             ("Завсрын дотор ямар тооны квадрат хамгийн бага вэ?", "Which number in the interval has the smallest square?"), [f"Eq({min(samp)}, 0)", f"Eq({max(samp)}, {M})", f"Eq(Max(({a})**2, ({b})**2), {M})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого ба параметр", "Mixed problems and unknown constants"),
         ("Хэд хэдэн нөхцөлийг нэгтгэж бодно. Захын утга бүрийг тусад нь шалгана.", "Put several conditions together. Check every end value on its own."),
         ("Параметрийн боломжит утга, хэд хэдэн нөхцөлийг зэрэг хангах тоог олох.", "Find the possible values of a constant and the numbers that satisfy several conditions."),
         ("Параметрийг захын утгаас бага, тэнцүү, их гэж авч шалгана.", "Test the constant just below, at and just above each end value."))


@H.kind("reverse", 2, [("3x + k < 14", (1, 2, 3, 4), "YYNN", 5, "\\le", "<", 8, "3 \\cdot 2 + k < 14", "3 \\cdot 3 + k \\ge 14", ge("<", 8, "k"), ge("\\ge", 5, "k"), "3*{x}+{v} < 14"),
                       ("2x + k \\ge 9", (2, 3, 4, 5), "NNYY", 1, "\\le", "<", 3, "2 \\cdot 4 + k \\ge 9", "2 \\cdot 3 + k < 9", ge("\\ge", 1, "k"), ge("<", 3, "k"), "2*{x}+{v} >= 9"),
                       ("k - 4x > 1", (1, 2, 3, 4), "YYNN", 9, "<", "\\le", 13, "k - 4 \\cdot 2 > 1", "k - 4 \\cdot 3 \\le 1", ge(">", 9, "k"), ge("\\le", 13, "k"), "{v}-4*{x} > 1")])
def _(t, xs, yn, lo, s, u, hi, c1, c2, l1, l2, py):
    g = lambda p, q: mid(lo, p, q, hi, "k")
    yes, no = [x for x, y in zip(xs, yn) if y == "Y"], [x for x, y in zip(xs, yn) if y == "N"]
    ye, ne = (max(yes), min(no)) if yn[0] == "Y" else (min(yes), max(no))
    tab = lambda head, y, m: table(["$x$", *(f"${x}$" for x in xs)], [[head] + [m[c] for c in yn]])
    cond = "And(" + ", ".join([py.replace("{x}", str(x)) for x in yes] + ["Not(" + py.replace("{x}", str(x)) + ")" for x in no]) + ")"
    return P(f"Хүснэгтэд ${t}$ тэнцэтгэл биш $x$-ийн утга бүрд биелэх эсэхийг бичжээ." + tab("Биелэх үү?", yn, {"Y": "тийм", "N": "үгүй"}) + "$k$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The table shows for which values of $x$ the inequality ${t}$ is true." + tab("True?", yn, {"Y": "yes", "N": "no"}) + "Write all possible values of $k$ as a double inequality.", g(s, u),
             [(g(SOFT[s], SOFT[u]), "boundary"), (l1, "partial-answer", (f"$x = {ne}$ үед биелэхгүй гэдгийг ашиглаагүй байна.", f"The fact that it fails at $x = {ne}$ was not used.")), (l2, "partial-answer", (f"$x = {ye}$ үед биелнэ гэдгийг ашиглаагүй байна.", f"The fact that it holds at $x = {ye}$ was not used."))],
             (f"$x = {ye}$ үед биелнэ: ${c1}$, {l1}. $x = {ne}$ үед биелэхгүй: ${c2}$, {l2}. Хамтад нь {g(s, u)}.", f"It holds at $x = {ye}$: ${c1}$, so {l1}. It fails at $x = {ne}$: ${c2}$, so {l2}. Together {g(s, u)}."),
             ("«Тийм», «үгүй» хариу солигдож байгаа хоёр баганыг ашиглаарай.", "Use the two columns where the answer changes between yes and no."), truth(cond, lambda v: OP[s](lo, v) and OP[u](v, hi), lo, hi))


@H.kind("figure", 3, [((2, -1), (1, 4), 9, 2, 14), ((1, 2), (3, -2), 8, 2, 6), ((1, 0), (2, 3), 15, 4, 12)])
def _(p, q, c, lo, hi):
    s1, s2 = lin(*p), lin(*q)
    pa, pb = f"({p[0]}*{{v}}+({p[1]}))", f"({q[0]}*{{v}}+({q[1]}))"
    small, large = (p, q) if q[0] > p[0] else (q, p)
    good = mid(lo, "<", "<", hi)
    return P("Гурвалжны талуудыг зурагт сантиметрээр өгчээ. $x$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй. Зургийг масштабгүй зурсан.", "The sides of the triangle are given in centimetres. Write all possible values of $x$ as a double inequality. The figure is not to scale.", good,
             [(mid(lo, "\\le", "\\le", hi), "boundary", ("Захын утгад хоёр талын нийлбэр гурав дахьтай тэнцэж, гурвалжин үүсэхгүй.", "At the end values two sides together are equal to the third, and there is no triangle.")), (ge(">", lo), "partial-answer", (f"Дээд хязгаар бас бий. ${lin(*large)}$ тал бусад хоёр талын нийлбэрээс бага байх ёстой.", f"There is an upper limit too. The side ${lin(*large)}$ must be shorter than the other two together.")), (ge("<", hi), "partial-answer", (f"Доод хязгаар бас бий. ${c}$ см тал бусад хоёр талын нийлбэрээс бага байх ёстой.", f"There is a lower limit too. The side of ${c}$ cm must be shorter than the other two together."))],
             (f"${s1} + {s2} > {c}$ нөхцөлөөс $x > {lo}$. ${lin(*small)} + {c} > {lin(*large)}$ нөхцөлөөс $x < {hi}$. $x$-ийн эдгээр утгад гурав дахь нөхцөл мөн биелнэ. Иймд {good}.", f"${s1} + {s2} > {c}$ gives $x > {lo}$. ${lin(*small)} + {c} > {lin(*large)}$ gives $x < {hi}$. For these $x$ the third condition holds as well. So {good}."),
             ("Аль ч хоёр талын нийлбэр гурав дахь талаас их байна.", "Any two sides together are longer than the third."), truth(f"And({pa} + {pb} > {c}, {pa} + {c} > {pb}, {pb} + {c} > {pa})", lambda v: lo < v < hi, lo, hi),
             fig=geo_fig({"a": (0, 0), "b": (6, 0), "c": (2.2, 3.4)}, [polygon("a", "b", "c"), seg("a", "b", str(c)), seg("b", "c", s2.replace("-", "−")), seg("c", "a", s1.replace("-", "−"))]))


@H.kind("reverse", 3, [("3x + k = 5x - 7", "\\frac{k + 7}{2}", 0, "<", 4, "<", -7, "<", "<", 1, "({v}+7)/2", "3*x+k-5*x+7"), ("4x - k = x + 2", "\\frac{k + 2}{3}", 1, "<", 3, "\\le", 1, "<", "\\le", 7, "({v}+2)/3", "4*x-k-x-2"), ("6 - x = 2x + k", "\\frac{6 - k}{3}", -2, "\\le", 1, "<", 3, "<", "\\le", 12, "(6-{v})/3", "6-x-2*x-k")])
def _(t, sol, a, s, b, u, lo, p, q, hi, py, eq):
    g = lambda x, m, r, y: mid(x, m, r, y, "k")
    good = g(lo, p, q, hi)
    L = (f"{W(a, 'abl')} их", f"greater than ${a}$") if s == "<" else (f"{W(a, 'abl')} багагүй", f"at least ${a}$")
    U = (f"{W(b, 'abl')} бага", f"less than ${b}$") if u == "<" else (f"{W(b, 'abl')} ихгүй", f"at most ${b}$")
    turn = lo == 3
    return P(f"${t}$ тэгшитгэлийн шийд $x$ нь {L[0]}, {U[0]}. $k$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The solution $x$ of ${t}$ is {L[1]} and {U[1]}. Write all possible values of $k$ as a double inequality.", good,
             [(g(lo, SOFT[p], SOFT[q], hi), "boundary"), (g(-hi, q, p, -lo), "sign-lost"), (mid(a, s, u, b, "k"), "partial-answer", ("Энэ бол $x$-ийн утга, $k$-ийнх биш.", "Those are the values of $x$, not of $k$."))],
             (f"$x = {sol}$. Иймд ${a} {s} {sol} {u} {b}$" + (". $k$-ийн коэффициент сөрөг тул тэмдэг эргэнэ: " if turn else ", эндээс ") + f"{good}.", f"$x = {sol}$. So ${a} {s} {sol} {u} {b}$" + (". The coefficient of $k$ is negative, so the signs turn: " if turn else ", which gives ") + f"{good}."),
             ("Тэгшитгэлээс $x$-ийг $k$-аар илэрхийлээрэй.", "Solve the equation for $x$ in terms of $k$."), truth(f"And({a} {PY[s]} {py}, {py} {PY[u]} {b})", lambda v: OP[p](lo, v) and OP[q](v, hi), lo, hi) + [f"Eq(expand(({eq}).subs(x, {py.replace('{v}', 'k')})), 0)"])


AW, SO, NE = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")


@H.kind("explain", 2, [0, 1, 2])
def _(i):
    prem, con, good, w, ex, hint, ck = [
        ("a < b", "ac < bc", SO, [(AW, ("$c = -1$ авч шалгаарай.", "Test $c = -1$.")), (NE, ("$c = 1$ авч шалгаарай.", "Test $c = 1$."))], ("$c > 0$ үед үнэн, $c \\le 0$ үед худал. Иймд заримдаа үнэн.", "It is true for $c > 0$ and false for $c \\le 0$. So it is sometimes true."), ("$c$ эерэг, тэг, сөрөг байх тохиолдлыг шалгаарай.", "Check a positive, a zero and a negative $c$."), ["1*2 < 3*2", "Not(1*(-2) < 3*(-2))", "Not(1*0 < 3*0)"]),
        ("a < b", "a - c < b - c", AW, [(SO, ("Хоёр талаас ижил тоо хасахад тэмдэг хэзээ ч өөрчлөгдөхгүй.", "Subtracting the same number from both sides never changes the sign.")), (NE, ("$a = 1$, $b = 2$, $c = 0$ авч шалгаарай.", "Test $a = 1$, $b = 2$, $c = 0$."))], ("Хоёр талаас ижил тоо хасахад тэнцэтгэл биш хэвээр үлдэнэ. $c$ сөрөг байсан ч ялгаагүй. Иймд үргэлж үнэн.", "Subtracting the same number from both sides keeps the inequality, even when $c$ is negative. So it is always true."), ("$c$ эерэг ба сөрөг байх тохиолдлыг шалгаарай.", "Check a positive and a negative $c$."), ["Eq(expand((b-c)-(a-c)), b-a)"]),
        ("a < b < 0", "|a| < |b|", NE, [(AW, ("$a = -5$, $b = -2$ авч шалгаарай.", "Test $a = -5$, $b = -2$.")), (SO, ("$a$ нь тэгээс үргэлж илүү хол байна.", "$a$ is always farther from zero."))], ("$a$ нь $b$-ээс зүүн талд, тэгээс илүү хол байгаа тул $|a| > |b|$. Иймд хэзээ ч үнэн биш.", "$a$ is to the left of $b$ and so farther from zero, which means $|a| > |b|$. So it is never true."), ("Хоёр сөрөг тоог тоон шулуун дээр тэмдэглээрэй.", "Mark two negative numbers on a number line."), ["Not(Abs(-5) < Abs(-2))", "Not(Abs(-1) < Abs(Rational(-1,2)))", "Not(Abs(-100) < Abs(-99))"]),
    ][i]
    third = ("$a = -5$, $b = -2$, $c = 1$ авч шалгаарай.", "Test $a = -5$, $b = -2$, $c = 1$.") if i < 2 else ("Энд $a$ ба $b$ хоёулаа сөрөг гэж өгсөн.", "Here $a$ and $b$ are given as negative.")
    return P(f"«Хэрэв ${prem}$ бол ${con}$ байна» гэсэн өгүүлбэр үнэн байдаг уу? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултаас тохирохыг нь бичээрэй.", f"Is the claim “if ${prem}$, then ${con}$” true always, sometimes or never? Write the word that fits.", good,
             [(o, "wrong-reason", y) for o, y in w] + [(("зөвхөн $a$ ба $b$ хоёулаа эерэг үед", "only if $a$ and $b$ are both positive"), "wrong-reason", third)], ex, hint, ck)


@H.kind("multi-step", 3, [(2, 5, -3, 4), (-4, 2, 1, 6), (-3, -1, -2, 5)])
def _(a, b, c, d):
    v = [p * q for p in (a, b) for q in (c, d)]
    lo, hi = min(v), max(v)
    g = lambda x, y, s="\\le": mid(x, s, s, y, "ab")
    pr = {p * q: f"{p} \\cdot {br(q)}" for p in (a, b) for q in (c, d)}
    half = [Q(x, 2) * Q(y, 2) for x in range(2 * a, 2 * b + 1) for y in range(2 * c, 2 * d + 1)]
    return P(f"${a} \\le a \\le {b}$, ${c} \\le b \\le {d}$ байна. $ab$ үржвэрийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"${a} \\le a \\le {b}$ and ${c} \\le b \\le {d}$. Write all possible values of the product $ab$ as a double inequality.", g(lo, hi),
             [(g(*sorted((a * c, b * d))), "wrong-reason", ("Зөвхөн хоёр хосыг үржүүлжээ. Сөрөг тоо оролцоход захын дөрвөн үржвэрийг бүгдийг нь шалгана.", "Only two pairs were multiplied. With negative numbers all four products of the ends must be checked.")), (g(a + c, b + d), "wrong-reason", ("Захын тоонуудыг нэмжээ. Энд үржвэрийг асуусан.", "The ends were added. The product was asked for.")), (g(lo, hi, "<"), "boundary", ("$a$ ба $b$ захын утгаа авч чадна.", "$a$ and $b$ can take their end values."))],
             (f"Захын тоонуудын дөрвөн үржвэр: ${v[0]}$, ${v[1]}$, ${v[2]}$, ${v[3]}$. Хамгийн бага нь ${pr[lo]} = {lo}$, хамгийн их нь ${pr[hi]} = {hi}$.", f"The four products of the ends are ${v[0]}$, ${v[1]}$, ${v[2]}$, ${v[3]}$. The least is ${pr[lo]} = {lo}$ and the greatest is ${pr[hi]} = {hi}$."),
             ("Захын тоонуудыг дөрвөн янзаар үржүүлж үзээрэй.", "Multiply the end numbers in all four ways."), [f"Eq({min(half)}, {lo})", f"Eq({max(half)}, {hi})", f"Eq(Min({', '.join(map(str, v))}), {lo})", f"Eq(Max({', '.join(map(str, v))}), {hi})"])


@H.kind("modelling", 3, [(-2, 6, 5, ">"), (1, 4, 13, "<"), (-3, 7, 0, ">")])
def _(d, k, c, s):
    ok = [11 * t + d for t in range(1, 10) if 0 <= t + d <= 9 and OP[s](11 * t + d, k * (2 * t + d) + c)]
    total, m = sum(1 for t in range(1, 10) if 0 <= t + d <= 9), len(ok)
    nums = ", ".join(f"${z}$" for z in ok)
    rhs = (f"цифрүүдийнхээ нийлбэрийг {W(k, 'ins')} үржүүлээд {W(c, 'acc')} нэмснээс", f"${k}$ times the sum of its digits plus ${c}$") if c else (f"цифрүүдийнхээ нийлбэрийг {W(k, 'ins')} үржүүлснээс", f"${k}$ times the sum of its digits")
    e = Q(k * d + c - d, 11 - 2 * k)
    r = s if 11 - 2 * k > 0 else FLIP[s]
    n1, n2 = f"10t + (t {sg(d)}) = {lin(11, d, 't')}", lin(2, d, "t")
    ineq = f"{lin(11, d, 't')} {s} {k}({n2})" + (f" + {c}" if c else "")
    low = max(1, -d)
    return P(f"Хоёр оронтой тооны нэгжийн орны цифр аравтын орны цифрээс {W(abs(d), 'ins')} {'бага' if d < 0 else 'их'}. Энэ тоо {rhs[0]} {'их' if s == '>' else 'бага'}. Ийм хэдэн тоо байна вэ?", f"The ones digit of a two-digit number is ${abs(d)}$ {'less' if d < 0 else 'more'} than its tens digit. The number is {'greater' if s == '>' else 'less'} than {rhs[1]}. How many such numbers are there?", n(m),
             [(n(m + 1), "one-step-off", ("Нэгийг илүү тоолжээ. Захын тохиолдлыг шалгаарай.", "One too many. Check the end cases.")), (n(total), "partial-answer", ("Зөвхөн эхний нөхцөлийг шалгажээ. Хоёр дахь нөхцөлийг ашиглаагүй байна.", "Only the first condition was checked. The second one was not used.")), (n(m - 1), "one-step-off", ("Нэг тоо дутуу байна. Захын тохиолдлыг шалгаарай.", "One number is missing. Check the end cases."))],
             (f"Аравтын орны цифр $t$ бол тоо нь ${n1}$, цифрүүдийн нийлбэр ${n2}$. ${ineq}$ тэнцэтгэл бишээс $t {r} {rat(e)}$. Мөн $t \\ge {low}$. Тоонууд нь {nums}.", f"If the tens digit is $t$, the number is ${n1}$ and the sum of the digits is ${n2}$. From ${ineq}$ we get $t {r} {rat(e)}$. Also $t \\ge {low}$. The numbers are {nums}."),
             ("Аравтын орны цифрийг $t$ гэж тэмдэглээд тоог $t$-ээр илэрхийлээрэй.", "Call the tens digit $t$ and write the number with $t$."), [f"Eq({sum(1 for z in range(10, 100) if z % 10 - z // 10 == d and OP[s](z, k * (z % 10 + z // 10) + c))}, {m})"] + [f"{z} {s} {k}*{z % 10 + z // 10} + {c}" for z in ok])


@H.kind("reverse", 3, [("x - 3", 3, "\\le", 7, 3, 4), ("x + 2", -2, "<", 5, 2, 3), ("x - 0.5", Q(1, 2), "\\le", 4, Q(3, 2), Q(5, 2))])
def _(t, c, s, m, lo, hi):
    p, q = ("\\le", "<") if s == "\\le" else ("<", "\\le")
    g = lambda a, u, v, b: mid(a, u, v, b, "k", dec)
    cnt = lambda k: sum(1 for z in range(-60, 60) if OP[s](abs(z - c), k))
    good, one = g(lo, p, q, hi), lo if s == "\\le" else hi
    return P(f"$|{t}| {s} k$ тэнцэтгэл бишийг яг ${m}$ бүхэл тоо хангана. $k$ бүхэл тоо байх албагүй. $k$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Exactly ${m}$ integers satisfy $|{t}| {s} k$. The number $k$ need not be an integer. Write all possible values of $k$ as a double inequality.", good,
             [(g(lo, SOFT[p], SOFT[q], hi), "boundary"), (f"$k = {dec(one)}$", "partial-answer", ("Энэ утга тохирно, гэхдээ өөр утгууд бас бий.", "This value fits, but there are others too.")), (g(lo + 1, p, q, hi + 1), "one-step-off", ("Ингэвэл хоёр бүхэл тоо илүү орно.", "Then two more integers get in."))],
             (f"Бүхэл тоонууд ${dec(c)}$ тооны хоёр талд тэгш хэмтэй байрлана. Яг ${m}$ нь орохын тулд ${dec(lo)}$ нэгж зайтай тоонууд орж, ${dec(hi)}$ нэгж зайтай нь орохгүй: {good}.", f"The integers lie symmetrically on both sides of ${dec(c)}$. For exactly ${m}$ of them, those at a distance of ${dec(lo)}$ must get in and those at a distance of ${dec(hi)}$ must not: {good}."),
             (f"${dec(c)}$ тооноос бүхэл тоонууд ямар зайд байгааг жагсаагаарай.", f"List the distances of the integers from ${dec(c)}$."), [f"Eq({cnt(k)}, {m})" for k in (Q(lo + hi) / 2, one)] + [f"Ne({cnt(k)}, {m})" for k in (hi if s == "\\le" else lo, lo - Q(1, 9), hi + Q(1, 9))])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг нэгтгэх бодлогууд.", "Problems that bring several ideas together."),
         ("Абсолют утга, зай, параметрийг хамтад нь ашиглах.", "Use absolute values, distances and unknown constants together."),
         ("Зураг зурж, абсолют утга бүрийг зай гэж уншина.", "Draw a picture and read every absolute value as a distance."))


@X.kind("multi-step", 4, [("|x - 4| < 2x + 1", ge(">", 1), [(ge(">", -5), "partial-answer", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ge("<", 1), "wrong-side", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (mid(1, "<", "<", 4), "one-case-only", ("$x = 10$ авч шалгаарай.", "Test $x = 10$."))],
                            ("$x \\ge 4$ үед $x - 4 < 2x + 1$, $x > -5$ тул бүгд тохирно. $x < 4$ үед $4 - x < 2x + 1$, $x > 1$. Нийлүүлбэл $x > 1$.", "For $x \\ge 4$: $x - 4 < 2x + 1$ gives $x > -5$, so all of these fit. For $x < 4$: $4 - x < 2x + 1$ gives $x > 1$. Together $x > 1$."), "Abs({v}-4) < 2*{v}+1", lambda v: v > 1, (1, 4, -5)),
                           ("|x + 2| > 3x - 4", ge("<", 3), [(ge(">", 3), "wrong-side", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ge("<", Q(1, 2)), "one-case-only", ("$x = 2$ авч шалгаарай.", "Test $x = 2$.")), (mid(-2, "\\le", "<", 3), "one-case-only", ("$x = -10$ авч шалгаарай.", "Test $x = -10$."))],
                            ("$x \\ge -2$ үед $x + 2 > 3x - 4$, $x < 3$. $x < -2$ үед баруун тал сөрөг тул бүгд тохирно. Нийлүүлбэл $x < 3$.", "For $x \\ge -2$: $x + 2 > 3x - 4$ gives $x < 3$. For $x < -2$ the right side is negative, so all of these fit. Together $x < 3$."), "Abs({v}+2) > 3*{v}-4", lambda v: v < 3, (3, -2, 2)),
                           ("|2x - 1| \\le x + 4", mid(-1, "\\le", "\\le", 5), [(ge("\\le", 5), "one-case-only", ("$x = -3$ авч шалгаарай.", "Test $x = -3$.")), (oro(-1, "\\le", 5, "\\ge"), "and-or-swapped", ("$x = 0$ авч шалгаарай.", "Test $x = 0$.")), (ge("\\ge", -1), "one-case-only", ("$x = 10$ авч шалгаарай.", "Test $x = 10$."))],
                            ("$2x - 1 \\le x + 4$, $x \\le 5$. Мөн $2x - 1 \\ge -(x + 4)$, $3x \\ge -3$, $x \\ge -1$. Хоёулаа биелнэ: $-1 \\le x \\le 5$.", "$2x - 1 \\le x + 4$ gives $x \\le 5$. Also $2x - 1 \\ge -(x + 4)$, so $3x \\ge -3$ and $x \\ge -1$. Both hold: $-1 \\le x \\le 5$."), "Abs(2*{v}-1) <= {v}+4", lambda v: -1 <= v <= 5, (-1, 5))])
def _(t, good, w, ex, py, ins, e):
    return P(f"${t}$ тэнцэтгэл бишийг бодоорой.", f"Solve ${t}$.", good, w, ex, ("Абсолют утгын доторх илэрхийлэл сөрөг байх, сөрөг биш байх хоёр тохиолдлыг авч үзээрэй.", "Consider the case where the expression inside is negative and the case where it is not."), truth(py, ins, *e))


@X.kind("reverse", 4, [(2, 9, 0), (-3, 5, 1), (1, 4, 2)])
def _(a, b, i):
    d = b - a
    t = f"|{lin(1, -a)}| + |{lin(1, -b)}| = k"
    lie = (f"$k = {d}$ үед ${a}$ ба ${b}$ тооны хоорондох бүх тоо шийд болно.", f"For $k = {d}$ all numbers between ${a}$ and ${b}$ are solutions.")
    st, good, w, end = [
        ((f"${t}$ тэгшитгэл шийдгүй байх $k$-ийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The equation ${t}$ has no solution. Write an inequality for all values of $k$ for which this happens."), ge("<", d, "k"),
         [(ge("\\le", d, "k"), "boundary", lie), (ge("<", 0, "k"), "partial-answer", ("$k$ сөрөг үед шийдгүй нь үнэн. Гэхдээ $k = 1$ авч бас шалгаарай.", "It is true that there is no solution for a negative $k$. But test $k = 1$ too.")), (ge(">", d, "k"), "wrong-side", ("Зайнуудын нийлбэр том байж болно.", "The sum of the distances can be large."))], (f"Иймд $k < {d}$ үед шийдгүй.", f"So there is no solution for $k < {d}$.")),
        ((f"${t}$ тэгшитгэл ядаж нэг шийдтэй байх $k$-ийн бүх утгыг тэнцэтгэл бишээр бичээрэй.", f"The equation ${t}$ has at least one solution. Write an inequality for all values of $k$ for which this happens."), ge("\\ge", d, "k"),
         [(ge(">", d, "k"), "boundary", lie), (ge("\\ge", 0, "k"), "partial-answer", ("$k = 1$ авч шалгаарай.", "Test $k = 1$.")), (ge("\\ge", b + a, "k"), "sign-lost", ("Хоёр тооны хоорондох зайг олохдоо тэмдэг алджээ.", "A sign was lost when finding the distance between the two numbers."))], (f"Иймд $k \\ge {d}$ үед шийдтэй.", f"So there is a solution for $k \\ge {d}$.")),
        ((f"${t}$ тэгшитгэл төгсгөлгүй олон шийдтэй байх $k$-ийн утгыг олоорой.", f"The equation ${t}$ has infinitely many solutions. Find the value of $k$ for which this happens."), f"$k = {d}$",
         [(f"$k = {a + b}$", "wrong-reason", (f"${a}$ ба ${b}$ тоог нэмжээ. Хоорондох зайг олно.", f"The numbers ${a}$ and ${b}$ were added. Find the distance between them.")), ("$k = 0$", "wrong-reason", ("Хоёр зай зэрэг тэг байж болохгүй.", "The two distances cannot both be zero.")), (f"$k = {b}$", "partial-answer", (f"Энэ нь тэгээс хэмжсэн зай. ${a}$ ба ${b}$ тооны хоорондох зайг олно.", f"That is a distance from zero. Find the distance between ${a}$ and ${b}$."))], (f"Иймд $k = {d}$ үед ${a} \\le x \\le {b}$ бүгд шийд болно.", f"So for $k = {d}$ every $x$ with ${a} \\le x \\le {b}$ is a solution.")),
    ][i]
    smp = [abs(Q(v, 2) - a) + abs(Q(v, 2) - b) for v in range(-60, 61)]
    return P(*st, good, w,
             (f"Зүүн тал нь $x$ тооноос ${a}$ ба ${b}$ хүртэлх зайнуудын нийлбэр. $x$ энэ хоёр тооны хооронд байвал нийлбэр яг ${d}$, гадна нь байвал ${d}$ тооноос их. {end[0]}", f"The left side is the sum of the distances from $x$ to ${a}$ and to ${b}$. Between them the sum is exactly ${d}$, and outside it is greater than ${d}$. {end[1]}"),
             ("Зүүн талыг хоёр зайн нийлбэр гэж уншаарай. Хамгийн багадаа хэд байх вэ?", "Read the left side as a sum of two distances. What is the least it can be?"), [f"Eq({min(smp)}, {d})", f"{sum(1 for z in smp if z == d)} > 2", f"Eq(Abs({b} - ({a})), {d})"])


@X.kind("figure", 4, [(0, 2, 3, 8, 12), (1, 4, 9, 11), (0, 1, 6, 7, 13)])
def _(*p):
    f = lambda z: sum(abs(Q(z) - q) for q in p)
    best = min(f(Q(z, 4)) for z in range(0, 4 * 14))
    k = len(p)
    pairs = " + ".join(str(p[k - 1 - i] - p[i]) for i in range(k // 2))
    U = lambda v: (f"${v}$ км", f"${v}$ km")
    L = "ABCDE"[:k]
    names = ", ".join(f"${z}$" for z in L)
    place = (f"Дундах ${L[k//2]}$ айлын дэргэд гаргавал бүх хос зэрэг хамгийн бага болно", f"Next to the middle household ${L[k//2]}$ every pair has its least sum") if k % 2 else (f"${L[1]}$ ба ${L[2]}$ айлын хооронд гаргавал бүх хос зэрэг хамгийн бага болно", f"Between ${L[1]}$ and ${L[2]}$ every pair has its least sum")
    return P(f"Шулуун замын дагуух айлуудыг тоон шулуунд {names} цэгээр тэмдэглэжээ. Нэгж хэрчим нь $1$ км. Замын хажууд нэг худаг гаргана. Худгаас айл бүр хүртэлх зайн нийлбэр хамгийн багадаа хэдэн километр байх вэ?", f"The points {names} on the number line are households along a straight road. One unit is $1$ km. One well will be dug beside the road. What is the least possible sum, in kilometres, of the distances from the well to all the households?", U(best),
             [(U(f(p[0])), "wrong-reason", ("Энэ нь худгийг $A$ айлын дэргэд гаргах үеийн нийлбэр.", "That is the sum when the well is next to household $A$.")), (U(p[-1] - p[0]), "partial-answer", ("Энэ нь захын хоёр айл хүртэлх зайн нийлбэр. Бусад айлын зайг нэмээгүй байна.", "That is the sum for the two outer households only. The others were not added.")), (U(f(p[-1])), "wrong-reason", (f"Энэ нь худгийг ${L[-1]}$ айлын дэргэд гаргах үеийн нийлбэр.", f"That is the sum when the well is next to household ${L[-1]}$."))],
             (f"Айлуудыг захаас нь хос хосоор нь авна. Хос хүртэлх зайн нийлбэр нь худаг тэдгээрийн хооронд байхад хамгийн бага. {place[0]}: ${pairs} = {best}$ км.", f"Take the households in pairs from the outside in. The distances to a pair add up to the least when the well is between the two. {place[1]}: ${pairs} = {best}$ km."),
             ("Эхлээд зөвхөн захын хоёр айлыг авч бодоорой.", "Think first about the two outer households only."), [f"Eq({'+'.join(f'Abs({p[k//2]}-{q})' for q in p)}, {best})", *(f"{'+'.join(f'Abs({z}-{q})' for q in p)} >= {best}" for z in range(-2, 16))], fig=marks(-1, 14, list(zip(L, p))))


@X.kind("multi-step", 4, [("x - a", "x", "<", 3, 2, 0, -5, 5, 1), ("x - a", "x - 4", "\\le", 1, 2, 4, 1, 7, 1), ("x + a", "x - 1", "<", 2, 4, 1, -7, 5, -1)])
def _(p, q, u, r1, r2, c, lo, hi, sign):
    good = mid(lo, u, u, hi, "a")
    sm = r1 + r2
    centre = "a" if sign == 1 else "-a"
    step = mid(-sm, u, u, sm, f"{centre} - {c}") if c else good
    assert all(OP[u](abs(sign * Q(v, 2) - c), sm) == (OP[u](lo, Q(v, 2)) and OP[u](Q(v, 2), hi)) for v in range(-40, 41))
    ends = lambda r: sorted([sign * (c - r), sign * (c + r)])
    w1, w2 = ends(r2), ends(abs(r1 - r2))
    tail = ("", "") if step == good else (f" Эндээс {good}.", f" So {good}.")
    less = ("бага", "less than") if u == "<" else ("ихгүй", "at most")
    return P(f"$|{p}| {u} {r1}$ ба $|{q}| {u} {r2}$ тэнцэтгэл бишийг зэрэг хангах $x$ ядаж нэг байна. $a$-ийн боломжит бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"At least one $x$ satisfies both $|{p}| {u} {r1}$ and $|{q}| {u} {r2}$. Write all possible values of $a$ as a double inequality.", good,
             [(mid(lo, SOFT[u], SOFT[u], hi, "a"), "boundary", ("Захын утгад хоёр завсар ганц цэгээр хүрэлцэнэ. Тэр цэг хоёуланд нь орох уу?", "At the end values the two intervals meet in one point. Does that point belong to both?")), (mid(w1[0], u, u, w1[1], "a"), "partial-answer", ("Эхний завсрын дундах цэг хоёр дахь завсрын гадна байсан ч завсрууд давхцаж болно.", "The intervals can overlap even when the middle of the first one is outside the second.")), (mid(w2[0], u, u, w2[1], "a"), "wrong-reason", (f"${r1}$ ба ${r2}$ зайг хасжээ. Завсрууд дөнгөж хүрэлцэхэд дундах цэгүүдийн зай нь энэ хоёрын нийлбэр.", f"The distances ${r1}$ and ${r2}$ were subtracted. When the intervals just meet, the distance between their middle points is the sum of the two."))],
             (f"Эхний завсрын дундах цэг ${centre}$, түүнээс зах хүртэл ${r1}$. Хоёр дахийнх нь дундах цэг ${c}$, зах хүртэл ${r2}$. Завсрууд давхцахын тулд дундах цэгүүдийн зай ${r1} + {r2} = {sm}$ тооноос {less[0]} байна: {step}.{tail[0]}", f"The middle of the first interval is ${centre}$ and its ends are ${r1}$ away. The middle of the second is ${c}$ and its ends are ${r2}$ away. They overlap when the distance between the middle points is {less[1]} ${r1} + {r2} = {sm}$: {step}.{tail[1]}"),
             ("Хоёр завсрын дундах цэгүүд хэр хол байж болох вэ? Зураг зураарай.", "How far apart can the middle points of the two intervals be? Draw a picture."), [f"Eq(Abs({sign}*({lo}) - ({c})), {sm})", f"Eq(Abs({sign}*({hi}) - ({c})), {sm})"])


@X.kind("multi-step", 4, [("-", 3, 2, -2, 4), ("-", -2, 1, 5, 3), ("+", 1, 4, 2, 3)])
def _(o, c, r, d, s):
    e = f"x {o} y"
    f = lambda x, y: abs(x - y) if o == "-" else abs(x + y)
    grid = [f(Q(x, 2), Q(y, 2)) for x in range(2 * (c - r), 2 * (c + r) + 1) for y in range(2 * (d - s), 2 * (d + s) + 1)]
    g, ctr = max(grid), f(c, d)
    lo, hi = (c - r - d - s, c + r - d + s) if o == "-" else (c - r + d - s, c + r + d + s)
    far = hi if abs(hi) == g else lo
    p, q = f"|{lin(1, -c)}| \\le {r}", f"|{lin(1, -d, 'y')}| \\le {s}"
    return P(f"${p}$, ${q}$ бол $|{e}|$ илэрхийллийн хамгийн их утгыг олоорой.", f"${p}$ and ${q}$. Find the greatest value of $|{e}|$.", n(g),
             [(n(ctr), "partial-answer", ("Энэ нь $x$, $y$ хоёул завсрынхаа яг дунд байх үеийн утга.", "That is the value when $x$ and $y$ are both in the middle of their intervals.")), (n(r + s), "partial-answer", ("Хоёр завсрын дундах тоонуудыг тооцоогүй байна.", "The middle numbers of the two intervals were left out.")), (n(ctr + abs(s - r)), "wrong-reason", ("$x$, $y$ хоёрын нэгийг буруу захаас нь авчээ.", "One of $x$ and $y$ was taken at the wrong end of its interval."))],
             (f"${c - r} \\le x \\le {c + r}$, ${d - s} \\le y \\le {d + s}$. Эндээс ${lo} \\le {e} \\le {hi}$. Тэгээс хамгийн хол зах нь ${far}$ тул хамгийн их утга ${g}$.", f"${c - r} \\le x \\le {c + r}$ and ${d - s} \\le y \\le {d + s}$. So ${lo} \\le {e} \\le {hi}$. The end farthest from zero is ${far}$, so the greatest value is ${g}$."),
             ("$x$ ба $y$ тус бүр ямар завсарт байгааг олоорой.", "Find the interval for $x$ and the interval for $y$."), [f"Eq({g}, {ctr + r + s})", f"Eq(Max(Abs({lo}), Abs({hi})), {g})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
