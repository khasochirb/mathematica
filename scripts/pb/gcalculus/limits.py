# -*- coding: utf-8 -*-
"""Calculus · Limits and continuity.

Skill: say where a function is heading, from a graph, a table, a formula or a
list of properties, name the form of a limit before working on it, and use
continuity to draw conclusions about values nobody has calculated.
What goes wrong: f(a) taken for the limit, only one side checked, 0/0 called 0
or infinity, c/0 treated like 0/0, a sign change taken as proof of a zero for a
function that jumps, the side forgotten when one function is put into another.
Can do it: works backwards from a limit to the unknown constants, passes a limit
through a second function from the right side, uses symmetry and period, and
knows which statements about limits are always, sometimes or never true.
"""
import math
import re

import sympy as sp

from bank_kit import P as _P
from bank_kit import Part, Q, S, ang, arc, curve, dec, geo_fig, plane, pt, rat, seg, sg, table
from graph_kit import pieces, two

UNIT, PREFIX = "limits-and-continuity", "cal-li"
TITLE = ("Хязгаар ба тасралтгүй байдал", "Limits & Continuity")
BLURB = ("Графикаас уншсан хязгаар, хязгаарын хэлбэр, алгебрийн аргууд, нэг талын хязгаар, хязгааргүй дэх хязгаар, тасралтгүй байдал ба завсрын утгын теорем.",
         "Limits read from graphs, the form of a limit, algebraic methods, one-sided limits, limits at infinity, continuity and the Intermediate Value Theorem.")
MASTERY = {
    "skill": ("Функц хаашаа чиглэж байгааг график, хүснэгт, томьёо, шинж чанараас нь олж, тасралтгүй байдлаас дүгнэлт гаргана.",
              "Find where a function is heading from a graph, a table, a formula or its properties, and draw conclusions from continuity."),
    "mistakes": [
        ("$f(a)$ утгыг хязгаар гэж бичих.", "Writing the value $f(a)$ as the limit."),
        ("Хоёр талын хязгаарын зөвхөн нэг талыг шалгах.", "Checking only one side of a two-sided limit."),
        ("$\\frac{0}{0}$ хэлбэрийг $0$ эсвэл $\\infty$ гэж үзэх.", "Taking the form $\\frac{0}{0}$ for $0$ or $\\infty$."),
        ("Тасралттай функцийн тэмдэг солигдоход заавал тэгтэй гэж дүгнэх.", "Concluding that a discontinuous function has a zero because its sign changes."),
        ("Нэг функцийг нөгөөд орлуулахад аль талаас ойртож байгааг мартах.", "Forgetting the side of the approach when one function is put into another."),
    ],
    "canDo": ("Хязгаарын нөхцөлөөс үл мэдэгдэх тоог олж, томьёо нь мэдэгдэхгүй функцийн тухай зөв дүгнэлт хийнэ.",
              "Find unknown constants from conditions on limits, and reason correctly about a function whose formula is not known."),
}
x = sp.symbols("x")
G = (-6, 6)
INF, NINF = "$\\infty$", "$-\\infty$"
OO = "\\infty"
DNE = ("хязгаар оршин байхгүй", "the limit does not exist")
SAYDNE = ("Хязгаар байхгүй бол «хязгаар оршин байхгүй» гэж бичээрэй.", "If there is none, write “the limit does not exist”.")
AW = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


# --- helpers ----------------------------------------------------------------
def tg(t, k):
    """~ stands for the tangent: tg in Mongolian, tan in English."""
    if isinstance(t, tuple):
        return tg(t[k], k)
    return t.replace("~", "\\text{%s}\\," % ("tg", "tan")[k])


_TO = {"0": "рүү", "1": "рүү", "2": "луу", "4": "рүү", "9": "рүү", "40": "рүү", "60": "луу", "90": "лүү"}


def _toward(t):
    """«руу / рүү / луу / лүү» after a number follows the spoken numeral: хоёр луу, нэг рүү, тав руу."""
    def end(m):
        d = m.group(1)
        last = d if d == "0" else d[-2:] if d[-1] == "0" else d[-1]  # 14 -> four, 40 -> forty, 100 -> hundred
        return f"{d}$ {_TO.get(last, 'руу')}"
    return re.sub(r"(\d+)\$ [рл][уү]{2}(?!\w)", end, t)


def P(mn, en, ans, wrong, why, hint, check, fig=None):
    both = lambda t: (_toward(tg(t, 0)), tg(t, 1))
    return _P(_toward(tg(mn, 0)), tg(en, 1), both(ans), [(both(o[0]), o[1], both(o[2])) for o in wrong], both(why), both(hint), check, fig)


def w(text, tag, mn, en):
    return (text, tag, (mn, en))


def n(v):
    return f"${rat(v)}$"


def pr(a, b):
    return f"${pt(a, b)}$"


def lm(a, body, side=""):
    a = a if isinstance(a, str) else rat(a)
    return f"\\displaystyle\\lim_{{x \\to {a}{'^' + side if side else ''}}} {body}"


def cl(a, e, v, side=None):
    """A check that the limit of e at a really is v."""
    a, v = (t if isinstance(t, str) else S(t) for t in (a, v))
    return f"Eq(limit({e}, x, {a}{', ' + repr(side) if side else ''}), {v})"


def po(*c, v="x"):
    """A polynomial from its coefficients, highest power first."""
    out, k = "", len(c) - 1
    for i, a in enumerate(c):
        a, p = Q(a), k - i
        if a == 0:
            continue
        t = "" if p == 0 else v if p == 1 else f"{v}^{p}"
        b = rat(abs(a)) if abs(a) != 1 or not t else ""
        out += ((" - " if a < 0 else " + ") if out else ("-" if a < 0 else "")) + b + t
    return out or "0"


def fa(r):
    return "x" if r == 0 else f"({po(1, -Q(r))})"


def xs(*v, name="x"):
    return "$" + ",\\ ".join(f"{name} = {rat(a)}" for a in sorted(map(Q, v))) + "$"


def br(v):
    return f"({rat(v)})" if v < 0 else rat(v)


def near(f, a, side, L):
    """The one-sided limit of a real function, tested on numbers."""
    for e in (1e-4, 1e-6):
        v = f(a + e if side == "+" else a - e)
        assert abs(v - float(L)) < 200 * e, (a, side, v, L)


def ends(f, L, neg=False, e=1e-3):
    """The limit at infinity, tested on numbers."""
    assert abs(f(-1e6 if neg else 1e6) - float(L)) < e, (f(1e6), L)


def at(parts, t, side="+"):
    """The one-sided limit at t of a graph given in pieces [(f, from, to), …]."""
    for f, a, b in parts:
        if (a <= t < b) if side == "+" else (a < t <= b):
            return Q(str(round(f(t), 6)))
    raise AssertionError(t)


def ln_(m, b):
    return lambda t: m * t + b


def often(r, claim, why, fb, hint, chk, third=None):
    """How often is a claim true? fb: feedback for the two wrong words."""
    third = third or w(("зөвхөн $x > 0$ үед", "only for $x > 0$"), "claim", "Өгүүлбэр $x$-ийн тэмдгийн тухай биш. Нөхцөлийг нь хангах янз бүрийн жишээг авч үзээрэй.", "The claim is not about the sign of $x$. Try different examples that fit the conditions.")
    return P(f"«{claim[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.",
             f"“{claim[1]}” How often is this true? Write one of the answers “always”, “sometimes”, “never”.",
             AW[r], [(AW[k], "claim", fb[k]) for k in fb] + [third], why, hint, chk)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Графикаас уншсан хязгаар", "Limits read from a graph"),
         ("Хоосон дугуй бол графикт ороогүй цэг. Хязгаар нь график хаашаа чиглэхийг, харин бүтэн цэг нь функцийн утгыг заана.", "An empty ring is a point that is not on the graph. The limit tells where the graph is heading, a filled dot gives the value."),
         ("Хязгаар, нэг талын хязгаарыг тооцоогүйгээр графикаас унших.", "Read limits and one-sided limits from a graph, without calculation."),
         ("График дээр $a$ руу зүүнээс, дараа нь баруунаас явж, хоёр өндрөө харьцуулаарай.", "Move along the graph towards $a$ from the left, then from the right, and compare the two heights."))


@A.kind("figure", 1, [
    (2, [(ln_(1, 6), -6, -2), (ln_(-1, 0), -2, 1), (ln_(1, -2), 1, 6)], [(-2, 4), (1, 2), (4, 5)], [(-2, 2), (1, -1), (4, 2)], (-4, 4), -2, 1),
    (-1, [(ln_(-1, -4), -6, -1), (ln_(1, 0), -1, 2), (ln_(-1, 4), 2, 6)], [(-1, -3), (2, -1), (5, 3)], [(-1, -1), (2, 2), (5, -1)], (-3, 5), -1, 2),
    (1, [(ln_(1, 6), -6, -3), (ln_(-1, -2), -3, 0), (ln_(1, -2), 0, 6)], [(-3, 3), (0, 1), (3, 5)], [(-3, 1), (0, -2), (3, 1)], (-5, 3), -3, 0)])
def _(k, parts, dots, rings, sol, one, val):
    hits = [t for t in range(-5, 6) if at(parts, t, "-") == at(parts, t) == k]
    assert tuple(hits) == sol and at(parts, one) == k != at(parts, one, "-") and (val, k) in dots
    filled, hole = sol
    assert (hole, k) in rings and (filled, k) not in rings
    e = f"{lm('a', 'f(x)')} = {k}"
    return P(f"Зурагт $f$ функцийн графикийг харуулав. $-6 < a < 6$ бөгөөд ${e}$ байх $a$-ийн бүх утгыг олоорой.", f"The figure shows the graph of $f$. Find all values of $a$ with $-6 < a < 6$ for which ${e}$.",
             xs(*sol, name="a"), [w(xs(filled, name="a"), "hole-left-out", f"$x = {hole}$ дээрх цоорхойг орхижээ. Хязгаар оршин байхын тулд график тэнд цэгтэй байх албагүй.", f"The hole at $x = {hole}$ was left out. The graph needs no point there for the limit to exist."),
                                  w(xs(*sol, one, name="a"), "one-side", f"$a = {one}$ үед график зөвхөн баруун талаас ${k}$ өндөрт очно. Зүүн талаас өөр өндөрт очно.", f"At $a = {one}$ the graph heads to the height ${k}$ only from the right. From the left it heads to another height."),
                                  w(xs(*sol, val, name="a"), "value-not-limit", f"$f({val}) = {k}$ боловч график тэнд өөр өндөр лүү чиглэнэ.", f"$f({val}) = {k}$, but the graph heads to another height there.")],
             (f"${k}$ өндөрт хоёр талаас нь очдог хоёр газар бий: $x = {filled}$ ба $x = {hole}$ дээрх цоорхой.", f"There are two places where the graph heads to the height ${k}$ from both sides: $x = {filled}$ and the hole at $x = {hole}$."),
             (f"$y = {k}$ хэвтээ шулууныг төсөөлөөд, түүн дээрх цэг бүрийн хоёр талыг шалгаарай.", f"Picture the horizontal line $y = {k}$ and check both sides of every place on it."), [f"Eq({S(at(parts, s, d))}, {k})" for s in sol for d in "-+"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=dots, open=rings))


@A.kind("figure", 1, [
    ([(ln_(1, 3), -6, -1), (ln_(1, 0), -1, 3), (ln_(-1, 6), 3, 6)], -1, 3, 5, 4),
    ([(ln_(-1, 0), -6, -2), (ln_(1, 1), -2, 2), (ln_(-2, 7), 2, 6)], -2, 2, -4, 3),
    ([(ln_(1, 5), -6, -3), (ln_(-1, 0), -3, 1), (ln_(1, -2), 1, 6)], -3, 1, 4, 2)])
def _(parts, p, q, vq, bad):
    L1, R1, L2 = at(parts, p, "-"), at(parts, p), at(parts, q)
    assert L2 == at(parts, q, "-") != vq and L1 != R1
    vp = L1 if bad == 4 else R1
    rows = [(f"${lm(p, 'f(x)', '-')} = {L1}$",) * 2, (f"${lm(p, 'f(x)', '+')} = {R1 if bad != 2 else L1}$",) * 2,
            (f"${lm(p, 'f(x)')}$ оршин байхгүй", f"${lm(p, 'f(x)')}$ does not exist") if bad != 3 else (f"${lm(p, 'f(x)')} = {R1}$",) * 2,
            (f"${lm(q, 'f(x)')} = {L2 if bad != 4 else vq}$",) * 2, (f"$f({q}) = {vq}$",) * 2]
    T = lambda k: table([("дугаар", "number")[k], ("өгүүлбэр", "statement")[k]], [[f"${i + 1}$", r[k]] for i, r in enumerate(rows)])
    ok = {1: (f"График $x = {p}$ рүү зүүнээс ойртоход ${L1}$ өндөрт очно. Энэ өгүүлбэр үнэн.", f"Coming to $x = {p}$ from the left, the graph heads to the height ${L1}$. This statement is true."),
          2: (f"График $x = {p}$ рүү баруунаас ойртоход ${R1}$ өндөрт очно. Энэ өгүүлбэр үнэн.", f"Coming to $x = {p}$ from the right, the graph heads to the height ${R1}$. This statement is true."),
          3: (f"$x = {p}$ дээр график үсэрнэ. Энэ өгүүлбэр үнэн.", f"The graph jumps at $x = {p}$. This statement is true."),
          4: (f"График $x = {q}$ рүү хоёр талаас ойртоход ${L2}$ өндөрт очно. Энэ өгүүлбэр үнэн.", f"At $x = {q}$ the graph heads to the height ${L2}$ from both sides. This statement is true."),
          5: (f"$x = {q}$ дээрх бүтэн цэг ${vq}$ өндөрт байна. Энэ өгүүлбэр үнэн.", f"The filled dot at $x = {q}$ is at the height ${vq}$. This statement is true.")}
    fix = {4: (f"${vq}$ бол $f({q})$ утга. График хоёр талаас ${L2}$ өндөр лүү чиглэнэ: ${lm(q, 'f(x)')} = {L2}$.", f"${vq}$ is the value $f({q})$. From both sides the graph heads to the height ${L2}$: ${lm(q, 'f(x)')} = {L2}$."),
           3: (f"Зүүн талын хязгаар ${L1}$, баруун талынх ${R1}$. Тэнцүү биш тул хоёр талын хязгаар оршин байхгүй.", f"The left-hand limit is ${L1}$ and the right-hand limit is ${R1}$. They differ, so the two-sided limit does not exist."),
           2: (f"${L1}$ бол зүүн талын хязгаар. Баруун талаас график ${R1}$ өндөр лүү чиглэнэ.", f"${L1}$ is the left-hand limit. From the right the graph heads to the height ${R1}$.")}[bad]
    return P(f"Зурагт $f$ функцийн графикийг харуулав. Хүснэгтийн яг нэг өгүүлбэр худал. Түүний дугаарыг бичээрэй.{T(0)}", f"The figure shows the graph of $f$. Exactly one statement in the table is false. Write its number.{T(1)}",
             n(bad), [w(n(i), "misread", *ok[i]) for i in {4: (5, 3, 2), 3: (2, 4, 5), 2: (1, 3, 4)}[bad]], fix,
             ("Нэг талын хязгаар, хоёр талын хязгаар, функцийн утга гурвыг тусад нь уншаарай.", "Read one-sided limits, two-sided limits and values of the function separately."),
             [f"Ne({L1}, {R1})", f"Eq({L2}, {S(at(parts, q, '-'))})", f"Ne({L2}, {vq})"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=[(p, float(vp)), (q, vq)], open=[(p, float(L1 if vp == R1 else R1)), (q, float(L2))]))


@A.kind("figure", 2, [("o", [(lambda t: 1.5 * t, 0, 2), (ln_(1, -3), 2, 6)], 2, "-"), ("e", [(ln_(-1, 1), 0, 3), (ln_(-1, 7), 3, 6)], 3, "+"), ("o", [(ln_(4, 0), 0, 1), (ln_(-1, 3), 1, 6)], 1, "+")])
def _(k, parts, q, side):
    o = k == "o"
    whole = lambda t: [f(abs(t)) for f, a, b in parts if a <= abs(t) < b][0] * (-1 if o and t < 0 else 1)
    here = {"-": "+", "+": "-"}[side]  # the side of q that mirrors the wanted side of -q
    R_, L_ = at(parts, q, here), at(parts, q, side)
    ans = -R_ if o else R_
    near(whole, -q, side, ans)
    nm = ("сондгой", "odd") if o else ("тэгш", "even")
    sd = {"-": ("зүүн", "left"), "+": ("баруун", "right")}
    law = "f(-x) = -f(x)" if o else "f(-x) = f(x)"
    e = lm(-q, "f(x)", side)
    opp = ("Функц сондгой тул өндрийн тэмдэг солигдоно.", "The function is odd, so the height changes its sign.") if o else ("Функц тэгш тул өндрийн тэмдэг солигдохгүй.", "The function is even, so the height keeps its sign.")
    mirror = (f"Толинд зүүн, баруун тал солигдоно. ${-q}$ рүү {sd[side][0]} талаас ойртох нь ${q}$ рүү {sd[here][0]} талаас ойртохтой тохирно.", f"In the mirror left and right change places. Coming to ${-q}$ from the {sd[side][1]} matches coming to ${q}$ from the {sd[here][1]}.")
    return P(f"$f$ бол {nm[0]} функц. Зурагт түүний графикийн зөвхөн $x \\ge 0$ хэсгийг харуулав. ${e}$ хязгаарыг олоорой.", f"$f$ is an {nm[1]} function. The figure shows only the part of its graph with $x \\ge 0$. Find ${e}$.",
             n(ans), [w(n(-L_ if o else L_), "wrong-side", *mirror), w(n(-ans), "sign", *opp), w(n(L_ if o else -L_), "wrong-side", mirror[0] + " " + opp[0], mirror[1] + " " + opp[1])],
             (f"${law}$. $x$ нь ${-q}$ рүү {sd[side][0]} талаас ойртоход $-x$ нь ${q}$ рүү {sd[here][0]} талаас ойртоно. Тэнд график ${R_}$ өндөр лүү чиглэх тул хязгаар ${ans}$.", f"${law}$. When $x$ comes to ${-q}$ from the {sd[side][1]}, $-x$ comes to ${q}$ from the {sd[here][1]}. There the graph heads to the height ${R_}$, so the limit is ${ans}$."),
             ("Графикийн дутуу хагасыг тоймлон зураад үзээрэй.", "Sketch the missing half of the graph."), [f"Eq({ans}, {'-1' if o else '1'}*({S(R_)}))", f"Ne({S(R_)}, {S(L_)})"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=[(q, float(at(parts, q, "-")))], open=[(q, float(at(parts, q)))]))


@A.kind("figure", 2, [(4, [(ln_(1, 1), 0, 4)], 2028, "-"), (3, [(ln_(-2, 4), 0, 3)], 300, "+"), (5, [(ln_(1, 1), 0, 2), (ln_(1, -3), 2, 5)], 1002, "-")])
def _(T, parts, N, side):
    f = lambda t: [g(t % T) for g, a, b in parts if a <= t % T < b][0]
    r = N % T
    Lh, Rh = at(parts, r or T, "-"), at(parts, r)
    ans, oth = (Lh, Rh) if side == "-" else (Rh, Lh)
    near(f, N, side, ans)
    sd = {"-": ("зүүн", "left"), "+": ("баруун", "right")}
    ot = sd["+" if side == "-" else "-"]
    where = f"${N} = {T} \\cdot {N // T}" + (f" + {r}$" if r else "$")
    spot = r if r else (T if side == "-" else 0)
    dots, rings = [(0, float(parts[0][0](0)))], [(T, float(parts[-1][0](T)))]
    if len(parts) > 1:
        dots.append((2, float(parts[1][0](2)))), rings.append((2, float(parts[0][0](2))))
    e = lm(N, "f(x)", side)
    return P(f"$x$-ийн бүх утганд $f(x + {T}) = f(x)$. Зурагт графикийн $0 \\le x < {T}$ хэсгийг харуулав. ${e}$ хязгаарыг олоорой.", f"$f(x + {T}) = f(x)$ for all $x$. The figure shows the part of the graph with $0 \\le x < {T}$. Find ${e}$.",
             n(ans), [w(n(oth), "wrong-side", f"Энэ бол {ot[0]} талын хязгаар. Бодлогод {sd[side][0]} талынхыг асуусан.", f"That is the {ot[1]}-hand limit. The question is about the {sd[side][1]}-hand one."),
                      w(DNE, "one-side", "Хоёр талын хязгаар оршин байхгүй, харин нэг талын хязгаар оршин байна.", "The two-sided limit does not exist, but the one-sided limit does."),
                      w(n(spot), "x-for-y", "Энэ бол $x$ тэнхлэг дээрх тоо. График чиглэж буй өндрийг $y$ тэнхлэгээс уншина.", "That is a number on the $x$-axis. Read from the $y$-axis the height the graph is heading to.")],
             (f"{where} тул {sd[side][0]} талаас ойртох нь зургийн $x = {spot}$ рүү {sd[side][0]} талаас ойртохтой адил. Тэнд график ${rat(ans)}$ өндөр лүү чиглэнэ.", f"{where}, so coming from the {sd[side][1]} is the same as coming to $x = {spot}$ in the figure from the {sd[side][1]}. There the graph heads to the height ${rat(ans)}$."),
             (f"Үе нь ${T}$. ${N}$ дотор хэдэн бүтэн үе багтах вэ?", f"The period is ${T}$. How many whole periods fit into ${N}$?"), [f"Eq(Mod({N}, {T}), {r})", f"Ne({S(ans)}, {S(oth)})"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=dots, open=rings))


@A.kind("figure", 2, [
    ([(ln_(1, 6), -6, -3), (ln_(1, 0), -3, 1), (ln_(1, -3), 1, 4), (ln_(-1, 7), 4, 6)], -3),
    ([(ln_(-1, -5), -6, -4), (ln_(1, 1), -4, 0), (ln_(1, -4), 0, 2), (ln_(-1, 4), 2, 6)], 2),
    ([(ln_(1, 3), -6, -2), (ln_(1, -4), -2, 1), (ln_(-1, 4), 1, 5), (ln_(1, -9), 5, 6)], 1)])
def _(parts, a):
    J = [p[1] for p in parts[1:]]
    v = {j: (at(parts, j, "-"), at(parts, j)) for j in J}
    assert all(l != r for l, r in v.values()) and [j for j in J if abs(v[j][0]) == abs(v[j][1])] == [a], v
    l, r = v[a]
    b, c = [j for j in J if j != a]
    say = lambda j: (f"$x = {j}$ дээр $f(x)$ зүүн, баруун талаас ${v[j][0]}$ ба ${v[j][1]}$ рүү чиглэнэ. Эдгээрийн абсолют утга тэнцүү биш.", f"At $x = {j}$ the function heads to ${v[j][0]}$ on the left and to ${v[j][1]}$ on the right. Their absolute values are not equal.")
    big = int(abs(l))
    third = big if big not in J else -big
    return P(f"Зурагт харуулсан $f$ функцийн хувьд $x = {J[0]}$, $x = {J[1]}$, $x = {J[2]}$ дээр хязгаар оршин байхгүй. Гэвч эдгээрийн яг нэг дээр $|f(x)|$ функцийн хязгаар оршин байна. Энэ $x$-ийг олоорой.",
             f"For the function $f$ in the figure the limit does not exist at $x = {J[0]}$, $x = {J[1]}$, $x = {J[2]}$. At exactly one of these points, however, the function $|f(x)|$ does have a limit. Find this $x$.",
             n(a), [w(n(b), "heights-differ", *say(b)), w(n(c), "heights-differ", *say(c)), w(n(third), "x-for-y", "Гурван цэгийн нэгийг нь бичих ёстой. Өндрийг биш, $x$-ийг асуусан.", "The answer must be one of the three points. The question is about $x$, not about a height.")],
             (f"$x = {a}$ цэгийн зүүн талд $f(x) \\to {l}$, баруун талд $f(x) \\to {r}$. Хоёуланд нь $|f(x)| \\to {big}$.", f"To the left of $x = {a}$, $f(x) \\to {l}$ and to the right $f(x) \\to {r}$. On both sides $|f(x)| \\to {big}$."),
             ("Абсолют утга авахад $x$ тэнхлэгийн доорх хэсэг дээш тусгагдана.", "Taking the absolute value reflects the part under the $x$-axis upwards."), [f"Eq(Abs({l}), Abs({r}))", f"Ne(Abs({v[b][0]}), Abs({v[b][1]}))", f"Ne(Abs({v[c][0]}), Abs({v[c][1]}))"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=[(j, float(v[j][1])) for j in J], open=[(j, float(v[j][0])) for j in J]))


@A.kind("figure", 3, [
    ("f(x) + g(x)", 1, [(ln_(1, 2), -6, 1), (ln_(-1, 2), 1, 6)], [(lambda t: -2, -6, 1), (ln_(1, -1), 1, 6)], lambda u, v: u + v),
    ("f(x) - g(x)", -2, [(ln_(1, 3), -6, -2), (ln_(-1, 3), -2, 6)], [(lambda t: -2, -6, -2), (ln_(0.5, 3), -2, 6)], lambda u, v: u - v),
    ("f(x)g(x)", 2, [(lambda t: t / 2 + 1, -6, 2), (lambda t: -3, 2, 6)], [(ln_(1, 1), -6, 2), (ln_(1, -4), 2, 6)], lambda u, v: u * v)])
def _(e, a, f, g, op):
    f1, f2, g1, g2 = at(f, a, "-"), at(f, a), at(g, a, "-"), at(g, a)
    L = op(f1, g1)
    assert len({f1, f2, g1, g2}) == 4 and L == op(f2, g2) and f1 != f2 and g1 != g2 and len({L, op(f1, g2), op(f2, g1)}) == 3
    val = lambda pc, t: [q(t) for q, u, v in pc if u <= t < v][0]
    for s in "-+":
        near(lambda t: op(val(f, t), val(g, t)), a, s, L)
    body = f"({e})" if " " in e else e
    return P(f"Зурагт $f$ (улбар шар) ба $g$ (цэнхэр) функцийн графикийг харуулав. ${lm(a, body)}$ хязгаарыг олоорой. {SAYDNE[0]}", f"The figure shows the graphs of $f$ (orange) and $g$ (blue). Find ${lm(a, body)}$. {SAYDNE[1]}",
             n(L), [w(DNE, "both-jump", "Хоёр функц хоёулаа үсэрдэг ч үсрэлтүүд нь нэгнийгээ нөхөж болно. Тал бүрд тусад нь тооцоолоорой.", "Both functions jump, but the jumps can make up for each other. Work out each side separately."),
                    w(n(op(f1, g2)), "sides-mixed", "$f$-ийн зүүн талын, $g$-ийн баруун талын хязгаарыг хольжээ.", "The left-hand limit of $f$ was mixed with the right-hand limit of $g$."),
                    w(n(op(f2, g1)), "sides-mixed", "$f$-ийн баруун талын, $g$-ийн зүүн талын хязгаарыг хольжээ.", "The right-hand limit of $f$ was mixed with the left-hand limit of $g$.")],
             (f"Зүүн талд $f(x) \\to {f1}$, $g(x) \\to {g1}$. Баруун талд $f(x) \\to {f2}$, $g(x) \\to {g2}$. Хоёр талд ${e} \\to {L}$.", f"On the left $f(x) \\to {f1}$ and $g(x) \\to {g1}$. On the right $f(x) \\to {f2}$ and $g(x) \\to {g2}$. On both sides ${e} \\to {L}$."),
             ("Зүүн, баруун талын хязгаарыг тусад нь олж харьцуулаарай.", "Find the left-hand and the right-hand limit separately and compare them."), [f"Eq({S(op(f1, g1))}, {S(op(f2, g2))})"],
             fig=plane(x=G, y=G, **two(pieces(f, G), pieces(g, G)), points=[(a, float(f1)), (a, float(g2))], open=[(a, float(f2)), (a, float(g1))]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дасгал: хязгаарын хэлбэр", "Drill: the form of a limit"),
         ("Орлуулахад гарах хэлбэрийг эхлээд тодорхойлоорой. Аргаа дараа нь шийднэ.", "First find the form you get by substitution. Only then decide on a method."),
         ("Орлуулгаар $\\frac{0}{0}$, $\\frac{c}{0}$, $\\frac{0}{c}$ хэлбэрийг ялгаж, дараагийн алхмыг тодорхойлох.", "Tell the forms $\\frac{0}{0}$, $\\frac{c}{0}$ and $\\frac{0}{c}$ apart by substitution and name the next step."),
         ("$c \\ne 0$ үед $\\frac{0}{c}$ нь $0$, $\\frac{c}{0}$-ийн абсолют утга хязгааргүй өснө, харин $\\frac{0}{0}$ нэмэлт ажил шаардана.", "With $c \\ne 0$, the form $\\frac{0}{c}$ gives $0$ and the size of $\\frac{c}{0}$ grows without bound, but $\\frac{0}{0}$ needs more work."))

FORMS = [
    [("3", "\\frac{x^2 - 9}{x^2 - 4x + 3}", "x**2-9", "x**2-4*x+3"), ("2", "\\frac{x^2 - 4}{x + 2}", "x**2-4", "x+2"), ("0", "\\frac{\\sqrt{x + 4} - 2}{x}", "sqrt(x+4)-2", "x"), ("1", "\\frac{x + 1}{x - 1}", "x+1", "x-1")],
    [("0", "\\frac{\\cos x}{x}", "cos(x)", "x"), ("1", "\\frac{\\ln x}{x^2 - 1}", "log(x)", "x**2-1"), ("\\pi", "\\frac{\\sin x}{1 + \\cos x}", "sin(x)", "1+cos(x)"), ("-1", "\\frac{x^2 - 1}{x - 1}", "x**2-1", "x-1")],
    [("0", "\\frac{e^x - 1}{x^2 + x}", "exp(x)-1", "x**2+x"), ("-2", "\\frac{x + 2}{x^2 + 4}", "x+2", "x**2+4"), ("4", "\\frac{\\sqrt{x} + 2}{x - 4}", "sqrt(x)+2", "x-4"), ("2", "\\frac{x^3 - 8}{|x - 2|}", "x**3-8", "Abs(x-2)")]]


@B.kind("stripped-drill", 1, [0, 1, 2])
def _(i):
    R = FORMS[i]
    pl = lambda a: a.replace("\\pi", "pi")
    v = [tuple(sp.sympify(q).subs(x, sp.sympify(pl(a))) for q in (t, b)) for a, _, t, b in R]
    ok = [k + 1 for k, (t, b) in enumerate(v) if t == 0 and b == 0]
    top = [k + 1 for k, (t, b) in enumerate(v) if t == 0 and b != 0]
    bot = [k + 1 for k, (t, b) in enumerate(v) if t != 0 and b == 0]
    assert len(ok) == 2 and len(top) == len(bot) == 1
    T = lambda k: table([("дугаар", "number")[k], ("хязгаар", "limit")[k]], [[f"${j + 1}$", f"${lm(r[0], r[1])}$"] for j, r in enumerate(R)])
    st = lambda l: "$" + ",\\ ".join(map(str, sorted(l))) + "$"
    chk = [f"Eq(({R[k - 1][c]}).subs(x, {pl(R[k - 1][0])}), 0)" for k in ok for c in (2, 3)]
    return P(f"Орлуулахад $\\frac{{0}}{{0}}$ хэлбэр гарах бүх хязгаарын дугаарыг бичээрэй. Хязгаарыг бодох шаардлагагүй.{T(0)}", f"Write the numbers of all limits that give the form $\\frac{{0}}{{0}}$ on substitution. You do not have to find the limits.{T(1)}",
             st(ok), [w(st(ok + top), "zero-top", f"${top[0]}$ дугаарт зөвхөн хүртвэр тэг болно. Хуваарь нь тэг биш.", f"In number ${top[0]}$ only the numerator becomes zero. The denominator does not."),
                      w(st(ok + bot), "zero-bottom", f"${bot[0]}$ дугаарт зөвхөн хуваарь тэг болно. Хүртвэр нь тэг биш.", f"In number ${bot[0]}$ only the denominator becomes zero. The numerator does not."),
                      w(st(ok[:1]), "one-missing", "Хоёр хязгаар ийм хэлбэртэй. Нэгийг нь орхижээ.", "Two limits have this form. One was left out.")],
             (f"Хүртвэр, хуваарь хоёулаа тэг болох нь {st(ok)} дугаар. ${top[0]}$ дугаарт зөвхөн хүртвэр, ${bot[0]}$ дугаарт зөвхөн хуваарь тэг болно.", f"The numerator and the denominator both become zero in numbers {st(ok)}. In number ${top[0]}$ only the numerator is zero, in number ${bot[0]}$ only the denominator."),
             ("Хүртвэр, хуваарьт тус тусад нь орлуулаарай.", "Substitute into the numerator and the denominator separately."), chk)


@B.kind("stripped-drill", 1, [(3, "\\frac{\\sqrt{2x + 3} - 3}{x - 3}", "\\sqrt{2x + 3}", "3", "2x + 3", "sqrt(2*x+3)", "3"), (2, "\\frac{\\sqrt{x + 7} - \\sqrt{4x + 1}}{x - 2}", "\\sqrt{x + 7}", "\\sqrt{4x + 1}", "x + 7", "sqrt(x+7)", "sqrt(4*x+1)"), (5, "\\frac{x - 5}{\\sqrt{3x + 1} - 4}", "\\sqrt{3x + 1}", "4", "3x + 1", "sqrt(3*x+1)", "4")])
def _(a, f, u, v, ins, su, sv):
    return P(f"${lm(a, f)}$ хязгаарыг бодохдоо хүртвэр, хуваарийг хосмог илэрхийллээр үржүүлнэ. Энэ илэрхийллийг бичээрэй. Хязгаарыг бодох шаардлагагүй.",
             f"To find ${lm(a, f)}$ the numerator and the denominator are multiplied by a conjugate expression. Write this expression. You do not have to find the limit.",
             f"${u} + {v}$", [w(f"${u} - {v}$", "same-sign", "Ижил тэмдгээр үржүүлбэл ялгаврын квадрат гарч, язгуур үлдэнэ.", "Multiplying by the same sign gives the square of a difference, and a root remains."),
                              w(f"${u}$", "root-only", "Зөвхөн язгуураар үржүүлбэл хоёр дахь гишүүнд язгуур үлдэнэ.", "Multiplying by the root alone leaves a root in the second term."),
                              w(f"${ins}$", "root-dropped", "Язгуурын доорх илэрхийллээр үржүүлэхэд язгуур арилахгүй.", "Multiplying by the expression under the root does not remove the root.")],
             (f"$(a - b)(a + b) = a^2 - b^2$ тул хосмог нь ${u} + {v}$. Үржүүлэхэд язгуур арилна.", f"$(a - b)(a + b) = a^2 - b^2$, so the conjugate is ${u} + {v}$. The multiplication removes the root."),
             ("Квадратуудын ялгаврын томьёог санаарай.", "Remember the difference of two squares."), [f"Eq(expand(({su} - {sv})*({su} + {sv}) - (({su})**2 - ({sv})**2)), 0)", f"Eq(({su} - {sv}).subs(x, {a}), 0)"])


@B.kind("figure", 2, [
    (lambda t: (t + 2) * (t - 4) / 2, (-2, 4), lambda t: t + 2, (-2,)),
    (lambda t: 3 - t, (3,), lambda t: (t + 1) * (t - 3), (-1, 3)),
    (lambda t: -(t + 3) * (t - 1), (-3, 1), lambda t: (t - 1) * (t - 5) / 2, (1, 5))])
def _(p, zp, q, zq):
    both = [t for t in zp if t in zq]
    assert len(both) == 1 and all(abs(p(t)) < 1e-9 for t in zp) and all(abs(q(t)) < 1e-9 for t in zq) and p(0) and q(0)
    a = both[0]
    bad = [w(n(t), "zero-top", f"$x = {t}$ үед зөвхөн $p(x) = 0$. Хуваарь тэг биш тул хязгаар нь $0$.", f"At $x = {t}$ only $p(x) = 0$. The denominator is not zero, so the limit is $0$.") for t in zp if t != a] + \
          [w(n(t), "zero-bottom", f"$x = {t}$ үед зөвхөн $q(x) = 0$. Энэ нь $\\frac{{c}}{{0}}$ хэлбэр.", f"At $x = {t}$ only $q(x) = 0$. That is the form $\\frac{{c}}{{0}}$.") for t in zq if t != a] + \
          [w("$0$", "x-for-y", "$x = 0$ үед хоёр график $x$ тэнхлэг дээр байхгүй. Огтлолцлын өндрийг биш, $x$-ийг асуусан.", "At $x = 0$ the two graphs are not on the $x$-axis. The question is about $x$, not about the height of the meeting point."),
           w(n(-a), "sign", "Тэмдгийг эсрэгээр уншжээ. $x$ тэнхлэгийг дахин хараарай.", "The sign was read the wrong way round. Look at the $x$-axis again.")]
    return P("Зурагт $p$ (улбар шар) ба $q$ (цэнхэр) функцийн графикийг харуулав. $\\displaystyle\\lim_{x \\to a} \\frac{p(x)}{q(x)}$ хязгаар $\\frac{0}{0}$ хэлбэртэй байх $a$-г олоорой.", "The figure shows the graphs of $p$ (orange) and $q$ (blue). Find the $a$ for which $\\displaystyle\\lim_{x \\to a} \\frac{p(x)}{q(x)}$ has the form $\\frac{0}{0}$.",
             n(a), bad, (f"$\\frac{{0}}{{0}}$ хэлбэр гарахад $p(a) = 0$ ба $q(a) = 0$ байна. Хоёр график $x$ тэнхлэгтэй хамтдаа $x = {a}$ дээр огтлолцоно.", f"The form $\\frac{{0}}{{0}}$ needs $p(a) = 0$ and $q(a) = 0$. The two graphs meet the $x$-axis together at $x = {a}$."),
             ("$p(a) = 0$ байх цэгүүд графикийн хаана байгаа вэ?", "Where on the graph is $p(a) = 0$?"), [f"Eq({round(p(a), 9):g}, 0)", f"Eq({round(q(a), 9):g}, 0)"],
             fig=plane(x=G, y=G, **two(curve(p, G, G), curve(q, G, G))))


@B.kind("explain", 2, [
    ("a", ("$f$, $g$ нь олон гишүүнтүүд, $g(2) \\ne 0$ бол $\\displaystyle\\lim_{x \\to 2} \\frac{f(x)}{g(x)} = \\frac{f(2)}{g(2)}$.", "If $f$, $g$ are polynomials and $g(2) \\ne 0$, then $\\displaystyle\\lim_{x \\to 2} \\frac{f(x)}{g(x)} = \\frac{f(2)}{g(2)}$."),
     ("Олон гишүүнтийн хязгаар нь утгатайгаа тэнцүү. Хуваарийн хязгаар тэг биш тул ногдворын чанарыг хэрэглэж болно.", "The limit of a polynomial equals its value. The limit of the denominator is not zero, so the law for quotients applies."),
     {"s": ("Хязгаар өөр гарах цорын ганц шалтгаан нь хуваарь тэг болох явдал. $g(2) \\ne 0$ нөхцөл үүнийг хаана.", "The only thing that could go wrong is a denominator of zero. The condition $g(2) \\ne 0$ rules it out."), "n": ("$f(x) = x$, $g(x) = 1$ гэж авч шалгаарай.", "Test it with $f(x) = x$ and $g(x) = 1$.")},
     ("Шууд орлуулж болох нөхцөлийг санаарай.", "Remember when direct substitution is allowed."), ["Eq(limit((x**2 + 1)/(x + 3), x, 2), 1)", "Eq(limit((x - 2)/(x + 3), x, 2), 0)"]),
    ("n", ("$f$, $g$ нь олон гишүүнтүүд, $f(2) = 5$, $g(2) = 0$ бол $\\displaystyle\\lim_{x \\to 2} \\frac{f(x)}{g(x)}$ нь тоо байна.", "If $f$, $g$ are polynomials, $f(2) = 5$ and $g(2) = 0$, then $\\displaystyle\\lim_{x \\to 2} \\frac{f(x)}{g(x)}$ is a number."),
     ("Хязгаар $L$ гэсэн тоо байсан бол $f(x) = \\frac{f(x)}{g(x)} \\cdot g(x) \\to L \\cdot 0 = 0$ болно. Гэтэл $f(x) \\to 5$. Зөрчил.", "If the limit were a number $L$, then $f(x) = \\frac{f(x)}{g(x)} \\cdot g(x) \\to L \\cdot 0 = 0$. But $f(x) \\to 5$, a contradiction."),
     {"s": ("Хүртвэр $5$ руу ойртож байхад тэг болох үржигдэхүүн хураагдах уу?", "Can a factor that becomes zero cancel when the numerator approaches $5$?"), "a": ("$f(x) = 5$, $g(x) = x - 2$ гэж авч шалгаарай.", "Test it with $f(x) = 5$ and $g(x) = x - 2$.")},
     ("Хуваарь $0$ рүү, хүртвэр $5$ руу ойртоход бутархайн абсолют утга яаж өөрчлөгдөх вэ?", "What happens to the size of the fraction when the denominator goes to $0$ and the numerator to $5$?"), ["Eq(limit(5/(x - 2)**2, x, 2), oo)", "Eq(limit(5/(x - 2), x, 2, '-'), -oo)"]),
    ("s", ("$\\displaystyle\\lim_{x \\to 0} f(x) = 0$, $\\displaystyle\\lim_{x \\to 0} g(x) = \\infty$ бол $\\displaystyle\\lim_{x \\to 0} f(x)g(x) = 0$.", "If $\\displaystyle\\lim_{x \\to 0} f(x) = 0$ and $\\displaystyle\\lim_{x \\to 0} g(x) = \\infty$, then $\\displaystyle\\lim_{x \\to 0} f(x)g(x) = 0$."),
     ("$g(x) = \\frac{1}{x^2}$ гэе. $f(x) = x^4$ бол үржвэр $x^2 \\to 0$. Харин $f(x) = 5x^2$ бол үржвэр $5$.", "Let $g(x) = \\frac{1}{x^2}$. With $f(x) = x^4$ the product is $x^2 \\to 0$. With $f(x) = 5x^2$ the product is $5$."),
     {"a": ("$f(x) = 5x^2$, $g(x) = \\frac{1}{x^2}$ гэж авч шалгаарай.", "Test it with $f(x) = 5x^2$ and $g(x) = \\frac{1}{x^2}$."), "n": ("$f(x) = x^4$, $g(x) = \\frac{1}{x^2}$ гэж авч шалгаарай.", "Test it with $f(x) = x^4$ and $g(x) = \\frac{1}{x^2}$.")},
     ("$g(x) = \\frac{1}{x^2}$ гэж аваад янз бүрийн $f$ туршаарай.", "Take $g(x) = \\frac{1}{x^2}$ and try different functions $f$."), ["Eq(limit(x**4/x**2, x, 0), 0)", "Eq(limit(5*x**2/x**2, x, 0), 5)"])])
def _(*a):
    return often(*a)


@B.kind("reverse", 2, [
    (2, "\\frac{x^2 + kx - 10}{x - 2}", lambda k: x**2 + k * x - 10, 3, "(x - 2)(x + 5)", "x + 5", "x - 5", x + 5),
    (-3, "\\frac{x^2 - 2x + k}{x + 3}", lambda k: x**2 - 2 * x + k, -15, "(x + 3)(x - 5)", "x - 5", "x + 5", x - 5),
    (2, "\\frac{kx^2 + x - 10}{x - 2}", lambda k: k * x**2 + x - 10, 2, "(x - 2)(2x + 5)", "2x + 5", "2x - 5", 2 * x + 5)])
def _(a, f, top, k, fac, rest, flip, rs):
    L = rs.subs(x, a)
    assert sp.expand((x - a) * rs - top(k)) == 0
    slip = L - 2 * rs.subs(x, 0)
    return P(f"$k$ бол тогтмол тоо. ${lm(a, f)}$ хязгаар нь тоо болох нь мэдэгдэж байгаа. Энэ хязгаарыг олоорой.", f"$k$ is a constant, and it is known that ${lm(a, f)}$ is a number. Find this limit.",
             n(L), [w(n(k), "stopped-early", "Энэ бол $k$. Үүнийг орлуулаад хязгаарыг олох үлдсэн.", "That is $k$. Now put it in and find the limit."),
                    w("$0$", "zero-form", "Орлуулахад хүртвэр $0$ болох нь хязгаар $0$ гэсэн үг биш. Хуваарь ч $0$ болно.", "The numerator becoming $0$ does not make the limit $0$. The denominator becomes $0$ too."),
                    w(n(slip), "sign", f"Хураасны дараа ${flip}$ биш, ${rest}$ үлдэнэ. Хаалт нээж шалгаарай.", f"After cancelling, ${rest}$ is left, not ${flip}$. Check by multiplying out.")],
             (f"Хуваарь $0$ рүү ойртох тул хязгаар тоо байхын тулд хүртвэр ч $0$ рүү ойртоно. Эндээс $k = {k}$. Хүртвэр ${fac}$ болж, хязгаар ${rat(L)}$.", f"The denominator goes to $0$, so for the limit to be a number the numerator must go to $0$ too. This gives $k = {k}$. The numerator is ${fac}$ and the limit is ${rat(L)}$."),
             (f"$x = {a}$ үед хүртвэр хэд байх ёстой вэ?", f"What must the numerator be at $x = {a}$?"), [cl(a, f"({top(k)})/(x-({a}))", L), f"Eq(({top(k)}).subs(x, {a}), 0)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Алгебраар бодох хязгаар", "Limits by algebra"),
         ("Язгуур, тригонометр, илтгэгч функцийн ард нэг л санаа нуугдана: $0$ рүү ойртож буй үржигдэхүүнийг ил гаргаж хураах.", "Behind roots, trigonometry and exponentials there is one idea: bring out the factor that goes to $0$ and cancel it."),
         ("$\\frac{0}{0}$ хэлбэрийг задлах, хосмогоор үржүүлэх, орлуулга хийх аргаар арилгах.", "Remove the form $\\frac{0}{0}$ by factoring, by a conjugate or by a substitution."),
         ("Хүртвэр, хуваариас $0$ рүү ойртож буй ижил үржигдэхүүнийг олоорой.", "Look for the same factor going to $0$ in the numerator and in the denominator."))


@C.kind("modelling", 2, [10, 12, 15])
def _(f):
    e = f"{f}*x/(x-{f})"
    u0, v0 = 1.6, 1.6 / 0.6  # to scale: focal length 1
    fig = geo_fig({"E": (-2.1, 0), "I": (3.2, 0), "O": (0, 0), "F": (-1, 0), "T": (0, 1.25), "U": (0, -1.25), "C": (-u0, 0), "D": (-u0, 0.6), "M": (0, 0.6), "K": (v0, 0), "L": (v0, -0.6 * v0 / u0),
                   "p": (-u0, -1.5), "q": (-0.04, -1.5), "r": (0.04, -1.5), "s": (v0, -1.5)},
                  [seg("E", "I", dashed=True), seg("T", "U"), seg("C", "D"), seg("K", "L"), seg("D", "M", dashed=True), seg("M", "L", dashed=True), seg("D", "L", dashed=True), seg("p", "q", "u"), seg("r", "s", "v")], show=("F",))
    return P(f"Линзийн фокусын зай ${f}$ см. Линзээс $u$ см зайд ($u > {f}$) байрлуулсан лааны дүрс нөгөө талд нь $v$ см зайд үүсэх ба $\\frac{{1}}{{u}} + \\frac{{1}}{{v}} = \\frac{{1}}{{{f}}}$. Зурагт $F$ нь фокус. Лааг фокус руу ойртуулахад $u \\to {f}^+$. $(u - {f})v$ үржвэрийн хязгаарыг олоорой.",
             f"A lens has focal length ${f}$ cm. A candle $u$ cm from the lens ($u > {f}$) has its image $v$ cm from the lens on the other side, and $\\frac{{1}}{{u}} + \\frac{{1}}{{v}} = \\frac{{1}}{{{f}}}$. In the figure $F$ is the focus. The candle is moved towards the focus, so $u \\to {f}^+$. Find the limit of the product $(u - {f})v$.",
             n(f * f), [w(INF, "one-factor", f"$v$ нь хязгааргүй өснө, гэвч $u - {f}$ нь $0$ рүү ойртоно. Үржвэрийг бүхэлд нь хялбарчлаарай.", f"$v$ does grow without bound, but $u - {f}$ goes to $0$. Simplify the product as a whole."),
                        w("$0$", "one-factor", f"$u - {f} \\to 0$ боловч $v$ хязгааргүй өснө. Үржвэрийг бүхэлд нь хялбарчлаарай.", f"$u - {f} \\to 0$, but $v$ grows without bound. Simplify the product as a whole."),
                        w(n(f), "stopped-early", f"Хялбарчилсны дараа ${f}u$ үлдэнэ. $u$-гийн оронд ${f}$ тавих үлдсэн.", f"After simplifying, ${f}u$ is left. You still have to put ${f}$ in for $u$.")],
             (f"$\\frac{{1}}{{v}} = \\frac{{1}}{{{f}}} - \\frac{{1}}{{u}} = \\frac{{u - {f}}}{{{f}u}}$, тэгэхээр $v = \\frac{{{f}u}}{{u - {f}}}$. Үржвэр ${f}u \\to {f} \\cdot {f} = {f * f}$.", f"$\\frac{{1}}{{v}} = \\frac{{1}}{{{f}}} - \\frac{{1}}{{u}} = \\frac{{u - {f}}}{{{f}u}}$, so $v = \\frac{{{f}u}}{{u - {f}}}$. The product is ${f}u \\to {f} \\cdot {f} = {f * f}$."),
             ("Эхлээд $v$-г $u$-гээр илэрхийлээрэй.", "First write $v$ in terms of $u$."), [cl(f, f"(x-{f})*{e}", f * f, "+"), f"Eq(simplify(1/x + 1/({e}) - Rational(1,{f})), 0)"], fig)


@C.kind("reverse", 2, [
    ("\\frac{x^3 - a^3}{x^2 - a^2}", 3, 2, Q(6)), ("\\frac{x^2 - a^2}{x^3 - a^3}", 2, 3, Q(1, 9)), ("\\frac{x^4 - a^4}{x^2 - a^2}", 4, 2, Q(18))])
def _(f, p, q, L):
    a = {(3, 2): 4, (2, 3): 6, (4, 2): 3}[p, q]
    left = {(3, 2): "\\frac{a^2 + a \\cdot a + a^2}{a + a} = \\frac{3a}{2}", (2, 3): "\\frac{a + a}{a^2 + a \\cdot a + a^2} = \\frac{2}{3a}", (4, 2): "a^2 + a^2 = 2a^2"}[p, q]
    ws = {(3, 2): [("$6$", "\\frac{a^3}{a^2} = a = 6"), ("$3$", None), ("$9$", None)], (2, 3): [("$9$", "\\frac{a^2}{a^3} = \\frac{1}{a} = \\frac{1}{9}"), ("$3$", None), ("$18$", None)], (4, 2): [("$\\sqrt{18}$", "\\frac{a^4}{a^2} = a^2 = 18"), ("$9$", None), ("$6$", None)]}[p, q]
    more = {(3, 2): [("Хүртвэрт гурван гишүүн $a^2$ гарна. $\\frac{4a}{2} = 6$ гэвэл нэг нь илүүджээ.", "The numerator gives three terms $a^2$. Writing $\\frac{4a}{2} = 6$ has one too many."),
                     ("Бутархайг урвуугаар нь бичжээ: $\\frac{2a}{3} = 6$. Хүртвэрт $3a^2$, хуваарьт $2a$ гарна.", "The fraction is upside down: $\\frac{2a}{3} = 6$. The numerator gives $3a^2$ and the denominator $2a$.")],
            (2, 3): [("Хүртвэрт $a + a = 2a$ гарна, $a$ биш.", "The numerator gives $a + a = 2a$, not $a$."), ("Хуваарьт гурван гишүүн $a^2$ гарна, нэг биш.", "The denominator gives three terms $a^2$, not one.")],
            (4, 2): [("Энэ бол $a^2$. Эерэг язгуурыг нь олох үлдсэн.", "That is $a^2$. You still have to take the positive root."), ("Хязгаар $2a^2$ гарна. $3a$ биш.", "The limit is $2a^2$, not $3a$.")]}[p, q]
    fb = [w(ws[0][0], "no-factor", f"Задлахгүйгээр $\\frac{{0}}{{0}}$-ийг ${ws[0][1]}$ гэж хураажээ.", f"The form $\\frac{{0}}{{0}}$ was cancelled as ${ws[0][1]}$ without factoring.")] + [w(ws[i + 1][0], "arith", *more[i]) for i in (0, 1)]
    return P(f"$a > 0$ бөгөөд ${lm('a', f)} = {rat(L)}$. $a$-г олоорой.", f"$a > 0$ and ${lm('a', f)} = {rat(L)}$. Find $a$.",
             n(a), fb, (f"Задлаад $x - a$-г хураавал хязгаар ${left}$ болно. Энэ нь ${rat(L)}$ байх ёстой тул $a = {a}$.", f"Factor and cancel $x - a$: the limit is ${left}$. Setting this equal to ${rat(L)}$ gives $a = {a}$."),
             ("Хүртвэр, хуваарийг задлахад аль алинд нь $x - a$ гарна.", "Both the numerator and the denominator contain the factor $x - a$."), [cl(a, f"(x**{p}-{a}**{p})/(x**{q}-{a}**{q})", L)])


@C.kind("recall", 3, [
    ("\\frac{\\pi}{2}", "pi/2", "\\frac{\\cos^2 x}{1 - \\sin x}", "cos(x)**2/(1-sin(x))", "$2$", "2", [("$0$", "zero"), ("$1$", "half"), (INF, "inf")],
     ("$\\cos^2 x = 1 - \\sin^2 x = (1 - \\sin x)(1 + \\sin x)$. Хураавал $1 + \\sin x \\to 2$.", "$\\cos^2 x = 1 - \\sin^2 x = (1 - \\sin x)(1 + \\sin x)$. After cancelling, $1 + \\sin x \\to 2$."), ("Үлдсэн илэрхийлэл $1 + \\sin x$. Зөвхөн $\\sin x$-ийг авчээ.", "The expression left is $1 + \\sin x$. Only $\\sin x$ was used."), ("$\\cos^2 x$-ийг синусаар илэрхийлээрэй.", "Write $\\cos^2 x$ in terms of the sine.")),
    ("\\frac{\\pi}{4}", "pi/4", "\\frac{\\cos 2x}{\\cos x - \\sin x}", "cos(2*x)/(cos(x)-sin(x))", "$\\sqrt{2}$", "sqrt(2)", [("$0$", "zero"), ("$\\frac{\\sqrt{2}}{2}$", "half"), ("$1$", "one")],
     ("$\\cos 2x = \\cos^2 x - \\sin^2 x = (\\cos x - \\sin x)(\\cos x + \\sin x)$. Хураавал $\\cos x + \\sin x \\to \\sqrt{2}$.", "$\\cos 2x = \\cos^2 x - \\sin^2 x = (\\cos x - \\sin x)(\\cos x + \\sin x)$. After cancelling, $\\cos x + \\sin x \\to \\sqrt{2}$."), ("Үлдсэн илэрхийлэл $\\cos x + \\sin x$. Зөвхөн нэг гишүүнийг нь авчээ.", "The expression left is $\\cos x + \\sin x$. Only one of the two terms was used."), ("Давхар өнцгийн томьёог $\\cos^2 x$, $\\sin^2 x$-ээр бичээрэй.", "Write the double angle formula with $\\cos^2 x$ and $\\sin^2 x$.")),
    ("\\pi", "pi", "\\frac{\\sin 2x}{\\sin x}", "sin(2*x)/sin(x)", "$-2$", "-2", [("$2$", "sign"), ("$-1$", "half"), ("$0$", "zero")],
     ("$\\sin 2x = 2\\sin x \\cos x$. Хураавал $2\\cos x \\to 2 \\cdot (-1) = -2$.", "$\\sin 2x = 2\\sin x \\cos x$. After cancelling, $2\\cos x \\to 2 \\cdot (-1) = -2$."), ("Үлдсэн илэрхийлэл $2\\cos x$. $2$-ыг орхижээ.", "The expression left is $2\\cos x$. The $2$ was left out."), ("Давхар өнцгийн томьёог хэрэглээрэй.", "Use the double angle formula."))])
def _(a, sa, f, e, ans, sans, wr, why, half, hint):
    fb = {"zero": ("Хүртвэр $0$ рүү ойртоно, гэвч хуваарь ч $0$ рүү ойртоно. Энэ нь $\\frac{0}{0}$ хэлбэр.", "The numerator goes to $0$, but so does the denominator. This is the form $\\frac{0}{0}$."),
          "inf": ("Хуваарь $0$ рүү ойртоно, гэвч хүртвэр ч $0$ рүү ойртоно. Энэ нь $\\frac{0}{0}$ хэлбэр.", "The denominator goes to $0$, but so does the numerator. This is the form $\\frac{0}{0}$."),
          "one": ("$\\frac{0}{0}$ хэлбэр $1$ гэсэн үг биш. Эхлээд үржигдэхүүнд задлаарай.", "The form $\\frac{0}{0}$ does not mean $1$. Factor first."),
          "half": half, "sign": ("$\\cos \\pi$-ийн тэмдгийг шалгаарай.", "Check the sign of $\\cos \\pi$.")}
    return P(f"${lm(a, f)}$ хязгаарыг тригонометрийн томьёо ашиглан олоорой.", f"Use a trigonometric identity to find ${lm(a, f)}$.", ans, [w(t, k, *fb[k]) for t, k in wr], why, hint, [cl(sa, e, sans)])


@C.kind("multi-step", 3, [
    ("0", "0", "\\frac{e^{2x} + e^x - 2}{e^x - 1}", "(exp(2*x)+exp(x)-2)/(exp(x)-1)", "e^x", 1, "\\frac{t^2 + t - 2}{t - 1}", -2),
    ("1", "1", "\\frac{9^x + 2 \\cdot 3^x - 15}{3^x - 3}", "(9**x+2*3**x-15)/(3**x-3)", "3^x", 3, "\\frac{t^2 + 2t - 15}{t - 3}", -5),
    ("e^2", "exp(2)", "\\frac{(\\ln x)^2 + \\ln x - 6}{\\ln x - 2}", "(log(x)**2+log(x)-6)/(log(x)-2)", "\\ln x", 2, "\\frac{t^2 + t - 6}{t - 2}", -3)])
def _(a, sa, f, e, sub, t0, ft, r):
    L = t0 - r
    p = sp.lambdify(x, sp.sympify(e), "math")
    a0 = float(sp.sympify(sa))
    near(p, a0, "+", L), near(p, a0, "-", L)
    slip = {"0": 2, "1": 6, "e^2": None}[a]
    third = w(n(slip), "x-for-t", f"${po(1, -r, v='t')}$-д $t$-ийн оронд ${a}$ гэж орлуулжээ. $x \\to {a}$ үед $t \\to {t0}$.", f"In ${po(1, -r, v='t')}$ the letter $t$ was replaced by ${a}$. When $x \\to {a}$, $t \\to {t0}$.") if slip else \
        w("$e^2 + 3$", "x-for-t", f"${po(1, -r, v='t')}$-д $t$-ийн оронд ${a}$ гэж орлуулжээ. $x \\to {a}$ үед $t \\to {t0}$.", f"In ${po(1, -r, v='t')}$ the letter $t$ was replaced by ${a}$. When $x \\to {a}$, $t \\to {t0}$.")
    return P(f"${lm(a, f)}$ хязгаарыг олоорой.", f"Find ${lm(a, f)}$.",
             n(L), [third, w("$0$", "zero-form", "Хүртвэр, хуваарь хоёулаа $0$ рүү ойртоно. Орлуулга хийгээд үржигдэхүүнд задлаарай.", "The numerator and the denominator both go to $0$. Make a substitution and factor."),
                    w(n(t0 + r), "sign", f"Үлдэх үржигдэхүүн ${po(1, -r, v='t')}$. Тэмдгийг нь шалгаарай.", f"The factor left is ${po(1, -r, v='t')}$. Check its sign.")],
             (f"$t = {sub}$ гэвэл $t \\to {t0}$. ${ft} = {po(1, -r, v='t')} \\to {L}$.", f"Let $t = {sub}$, then $t \\to {t0}$. ${ft} = {po(1, -r, v='t')} \\to {L}$."),
             (f"${sub}$-ийг нэг үсгээр тэмдэглээрэй.", f"Write a single letter for ${sub}$."), [cl(t0, ft.replace("\\frac{", "(").replace("}{", ")/(").replace("}", ")").replace("^", "**").replace("2t", "2*t").replace("t", "x"), L)])


@C.kind("multi-step", 3, [
    (3, "x + 6", 3, "x + 1", 2, 1, 1), (4, "x + 5", 3, "2x + 1", 3, 1, 2), (1, "x + 8", 3, "3x + 1", 2, 1, 3)])
def _(a, u, p, v, q, m, k):
    f = f"\\frac{{\\sqrt{{{u}}} - {p}}}{{\\sqrt{{{v}}} - {q}}}"
    L = Q(m * 2 * q, k * 2 * p)
    pyv = re.sub(r"(\d)x", r"\1*x", v)
    e = f"(sqrt({u})-{p})/(sqrt({pyv})-{q})"
    top, bot = po(m, -m * a), (f"{k}(x - {a})" if k > 1 else po(1, -a))
    ws = [w(n(Q(p, q) if Q(p, q) != 1 else Q(2)), "upside-down" if Q(p, q) != 1 else "arith", *((f"Хосмогуудын байр солигджээ. ${q} + {q}$ хүртвэрт, ${p} + {p}$ хуваарьт очно.", f"The conjugates changed places. ${q} + {q}$ goes to the numerator and ${p} + {p}$ to the denominator.") if k == 1 else ("$2$-ыг буруу газар бичжээ. Хуваарийг хосмогоор үржүүлэхэд $2(x - 4)$ гарна.", "The $2$ is in the wrong place. Multiplying the denominator by its conjugate gives $2(x - 4)$."))) if k < 3 else
          w(n(Q(2, 3)), "arith", f"Хуваарийг хосмогоор үржүүлэхэд ${bot}$ гарна. ${k}$-ыг орхижээ.", f"Multiplying the denominator by its conjugate gives ${bot}$. The ${k}$ was left out."),
          w("$0$", "zero-form", "Хүртвэр, хуваарь хоёулаа $0$ рүү ойртоно. Хосмогоор үржүүлээрэй.", "The numerator and the denominator both go to $0$. Multiply by the conjugates."),
          w("$1$", "zero-form", "$\\frac{0}{0}$ хэлбэр $1$ гэсэн үг биш. Хосмогоор үржүүлээрэй.", "The form $\\frac{0}{0}$ does not mean $1$. Multiply by the conjugates.")]
    return P(f"${lm(a, f)}$ хязгаарыг олоорой.", f"Find ${lm(a, f)}$.", n(L), ws,
             (f"Хоёр хосмогоор үржүүлбэл $\\frac{{({top})(\\sqrt{{{v}}} + {q})}}{{{bot if k > 1 else '(' + bot + ')'}(\\sqrt{{{u}}} + {p})}}$. Ижил үржигдэхүүн ${top}$ хураагдаж, хязгаар ${rat(L)}$ болно.", f"Multiplying by both conjugates gives $\\frac{{({top})(\\sqrt{{{v}}} + {q})}}{{{bot if k > 1 else '(' + bot + ')'}(\\sqrt{{{u}}} + {p})}}$. Cancel ${top}$; the limit is ${rat(L)}$."),
             ("Энд хосмог нэг биш, хоёр хэрэгтэй.", "Two conjugates are needed here, not one."), [cl(a, e, L)])


@C.kind("multi-step", 3, [
    (2, "\\frac{f(x)}{x - 2}", 3, "\\frac{f(x)}{x^2 - 4}", "\\frac{f(x)}{x - 2} \\cdot \\frac{1}{x + 2}", "x-2", "x**2-4", "1", Q(3, 4), ("\\frac{1}{x + 2}", Q(1, 4))),
    (3, "\\frac{f(x)}{x - 3}", 4, "\\frac{xf(x)}{x^2 - 5x + 6}", "\\frac{f(x)}{x - 3} \\cdot \\frac{x}{x - 2}", "x-3", "x**2-5*x+6", "x", Q(12), ("\\frac{x}{x - 2}", Q(3))),
    (0, "\\frac{f(x)}{x}", 5, "\\frac{f(x)}{\\sqrt{x + 9} - 3}", "\\frac{f(x)}{x} \\cdot (\\sqrt{x + 9} + 3)", "x", "sqrt(x+9)-3", "1", Q(30), ("\\sqrt{x + 9} + 3", Q(6)))])
def _(a, g, m, h, split, d, den, num, L, rest):
    return P(f"${lm(a, g)} = {m}$. ${lm(a, h)}$ хязгаарыг олоорой.", f"${lm(a, g)} = {m}$. Find ${lm(a, h)}$.",
             n(L), [w(n(m), "same-limit", f"Нэмэлт үржигдэхүүн ${rest[0]}$. Түүний хязгаар $1$ биш, ${rat(rest[1])}$.", f"The extra factor ${rest[0]}$ goes to ${rat(rest[1])}$, not to $1$."),
                    w("$0$", "zero-form", f"$f(x) \\to 0$ боловч хуваарь ч $0$ рүү ойртоно.", f"$f(x) \\to 0$, but the denominator goes to $0$ too."),
                    w(n(rest[1]), "half-done", f"Энэ бол зөвхөн ${rest[0]}$ үржигдэхүүний хязгаар. Өгсөн хязгаараар үржүүлэх үлдсэн.", f"That is the limit of the factor ${rest[0]}$ alone. You still have to multiply by the given limit.")],
             (f"${h} = {split}$. Хязгаар нь ${m} \\cdot {rat(rest[1])} = {rat(L)}$.", f"${h} = {split}$. The limit is ${m} \\cdot {rat(rest[1])} = {rat(L)}$."),
             ("Илэрхийллийг өгсөн бутархай ба өөр нэг үржигдэхүүний үржвэр болгоорой.", "Write the expression as the given fraction times another factor."),
             [cl(a, f"({num})*{m}*({d})/({den})", L), cl(a, f"({num})*({d})*({m}+5*({d}))/({den})", L)])


@C.kind("find-the-mistake", 3, [
    (3, "\\frac{\\sqrt{x + 1} - 2}{x - 3}", ["\\frac{(\\sqrt{x + 1} - 2)(\\sqrt{x + 1} + 2)}{(x - 3)(\\sqrt{x + 1} + 2)}", "\\frac{x + 1 - 2}{(x - 3)(\\sqrt{x + 1} + 2)}", "\\frac{x - 1}{(x - 3)(\\sqrt{x + 1} + 2)}", None], 2,
     ("$2$-ыг квадрат зэрэгт дэвшүүлээгүй: $(\\sqrt{x + 1} - 2)(\\sqrt{x + 1} + 2) = x + 1 - 4 = x - 3$. Зөв хязгаар нь $\\frac{1}{4}$.", "The $2$ was not squared: $(\\sqrt{x + 1} - 2)(\\sqrt{x + 1} + 2) = x + 1 - 4 = x - 3$. The correct limit is $\\frac{1}{4}$."), "Eq(limit((sqrt(x+1)-2)/(x-3), x, 3), Rational(1,4))"),
    (0, "\\frac{\\sqrt{1 + x} - \\sqrt{1 - x}}{x}", ["\\frac{(1 + x) - (1 - x)}{x(\\sqrt{1 + x} + \\sqrt{1 - x})}", "\\frac{2x}{x(\\sqrt{1 + x} + \\sqrt{1 - x})}", "\\frac{2}{\\sqrt{1 + x} + \\sqrt{1 - x}}", "\\frac{2}{0} = \\infty"], 4,
     ("$x \\to 0$ үед $\\sqrt{1 + x} + \\sqrt{1 - x} \\to 1 + 1 = 2$, $0$ биш. Зөв хязгаар нь $\\frac{2}{2} = 1$.", "When $x \\to 0$, $\\sqrt{1 + x} + \\sqrt{1 - x} \\to 1 + 1 = 2$, not $0$. The correct limit is $\\frac{2}{2} = 1$."), "Eq(limit((sqrt(1+x)-sqrt(1-x))/x, x, 0), 1)"),
    (-2, "\\frac{x^2 - 4}{\\sqrt{x + 6} - 2}", ["\\frac{(x^2 - 4)(\\sqrt{x + 6} + 2)}{x + 6 - 4}", "\\frac{(x - 2)(x + 2)(\\sqrt{x + 6} + 2)}{x + 2}", "(x + 2)(\\sqrt{x + 6} + 2)", "0 \\cdot 4 = 0"], 3,
     ("$x + 2$-ыг хураахад $x - 2$ үлдэх ёстой. Зөв хязгаар нь $(-4) \\cdot 4 = -16$.", "Cancelling $x + 2$ must leave $x - 2$. The correct limit is $(-4) \\cdot 4 = -16$."), "Eq(limit((x**2-4)/(sqrt(x+6)-2), x, -2), -16)")])
def _(a, f, rows, bad, why, chk):
    last = ("хязгаар оршин байхгүй", "the limit does not exist")
    T = lambda k: table([("алхам", "step")[k], ("бичлэг", "working")[k]], [[f"${i + 1}$", last[k] if r is None else f"${r}$" if i == 3 else f"$\\displaystyle {r}$"] for i, r in enumerate(rows)])
    good = {1: ("Хосмогоор үржүүлсэн нь зөв.", "The multiplication by the conjugate is correct."), 2: ("Энэ алхам зөв. Дараагийн мөрүүдийг шалгаарай.", "This step is correct. Check the lines after it."), 3: ("Энэ мөр өмнөх мөрөөсөө зөв гарсан.", "This line follows correctly from the one before it."), 4: ("Энэ мөр өмнөх мөрөөсөө гарсан. Алдаа түүнээс өмнө гарчээ.", "This line follows from the one before it. The mistake was made earlier.")}
    return P(f"Дорж ${lm(a, f)}$ хязгаарыг бодсон. Алдаа гарсан анхны алхмын дугаарыг бичээрэй.{T(0)}", f"Dorj worked out ${lm(a, f)}$. Write the number of the first step with a mistake.{T(1)}",
             n(bad), [w(n(i), "wrong-step", *good[i]) for i in (1, 2, 3, 4) if i != bad], why,
             ("Мөр бүрийг өмнөх мөртэй нь харьцуулаарай.", "Compare each line with the one before it."), [chk])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Нэг талын хязгаар", "One-sided limits"),
         ("$x \\to a^-$ үед $x < a$, $x \\to a^+$ үед $x > a$. $[x]$ нь $x$-ээс ихгүй хамгийн их бүхэл тоо.", "For $x \\to a^-$ we have $x < a$, for $x \\to a^+$ we have $x > a$. $[x]$ is the greatest integer that is not greater than $x$."),
         ("Функц цэгийн хоёр талд өөр байх үед талыг зөв хөтөлж, тэмдгийг тогтоох.", "Keep track of the side and the sign when a function behaves differently on the two sides of a point."),
         ("$a$-гийн тухайн талаас ойрхон тоо, жишээ нь $a \\pm 0.01$, авч шалгаарай.", "Test a number close to $a$ on the right side of it, for example $a \\pm 0.01$."))


@D.kind("direct", 2, [(4, None), (None, 30), (-3, None)])
def _(a, L):
    if L:
        a = 6
        assert [t for t in range(1, 50) if t * (t - 1) == L] == [a]
        near(lambda t: t * math.floor(t), a, "-", L)
        return P(f"$[x]$ нь $x$-ээс ихгүй хамгийн их бүхэл тоо. $a$ натурал тоо бөгөөд ${lm('a', 'x[x]', '-')} = {L}$. $a$-г олоорой.", f"$[x]$ is the greatest integer that is not greater than $x$. $a$ is a positive integer and ${lm('a', 'x[x]', '-')} = {L}$. Find $a$.",
                 n(a), [w("$5$", "one-off", "$a = 5$ бол $a$-гийн зүүн талд $[x] = 4$, хязгаар $5 \\cdot 4 = 20$.", "With $a = 5$ we have $[x] = 4$ to the left of $a$, and the limit is $5 \\cdot 4 = 20$."),
                        w("$\\sqrt{30}$", "value-not-limit", "$a$-гийн зүүн талд $[x]$ нь $a$ биш, $a - 1$.", "To the left of $a$, $[x]$ is $a - 1$, not $a$."),
                        w("$-5$", "sign", "$a(a - 1) = 30$-ын нөгөө шийд. $a$ натурал тоо байх ёстой.", "That is the other solution of $a(a - 1) = 30$. The number $a$ must be positive.")],
                 ("$a$-гийн зүүн талд $[x] = a - 1$. $a(a - 1) = 30$ тул $a = 6$.", "To the left of $a$, $[x] = a - 1$. So $a(a - 1) = 30$ and $a = 6$."),
                 ("$x$ нь $a$-аас үл ялиг бага үед $[x]$ хэдтэй тэнцүү вэ?", "What is $[x]$ when $x$ is a little less than $a$?"), ["Eq(6*(6-1), 30)", "Eq(Rational(599,100)*floor(Rational(599,100)), Rational(599,100)*5)"])
    b = a - 1
    ans = a * b
    near(lambda t: t * math.floor(t), a, "-", ans)
    t = Q(a) - Q(1, 100)
    return P(f"$[x]$ нь $x$-ээс ихгүй хамгийн их бүхэл тоо. ${lm(a, 'x[x]', '-')}$ хязгаарыг олоорой.", f"$[x]$ is the greatest integer that is not greater than $x$. Find ${lm(a, 'x[x]', '-')}$.",
             n(ans), [w(n(a * a), "value-not-limit", f"${dec(t)}$-ийг авч үзээрэй: $[{dec(t)}] = {b}$, ${a}$ биш.", f"Look at ${dec(t)}$: $[{dec(t)}] = {b}$, not ${a}$."),
                      w(n(b * b), "both-floored", f"Зөвхөн $[x]$ нь ${b}$ болно. $x$ өөрөө ${a}$ рүү ойртоно.", f"Only $[x]$ becomes ${b}$. The factor $x$ itself goes to ${a}$."),
                      w(n(a * (a + 1)), "wrong-way", f"Зүүн талд $[x]$ нь ${a + 1}$ биш. $[x]$ нь $x$-ээс их байж болохгүй.", f"On the left $[x]$ is not ${a + 1}$. $[x]$ cannot be greater than $x$.")],
             (f"${b} < x < {a}$ үед $[x] = {b}$. Хязгаар ${br(a)} \\cdot {br(b)} = {ans}$.", f"For ${b} < x < {a}$ we have $[x] = {b}$. The limit is ${br(a)} \\cdot {br(b)} = {ans}$."),
             ("$x$ нь энэ тооноос үл ялиг бага үед $[x]$ хэдтэй тэнцүү вэ?", "What is $[x]$ when $x$ is a little less than this number?"), [f"Eq(floor(Rational({t.p},{t.q})), {b})", f"Eq({a}*({b}), {ans})"])


@D.kind("modelling", 2, [0, 1, 2])
def _(i):
    ice, wat = Q("0.917"), Q(1)
    if i == 0:
        m, ans = 1000, Q(83)
        v = ("Яг $1000$ см³ багтаамжтай саванд $T < 0$ °C үед дүүрэн мөс, $T > 0$ °C үед дүүрэн ус байна. $m(T)$ нь саванд байгаа бодисын масс (грамм).", "A container of exactly $1000$ cm³ is full of ice for $T < 0$ °C and full of water for $T > 0$ °C. Let $m(T)$ be the mass in grams of what is in it.")
        qn = (f"${lm(0, 'm(T)', '+').replace('x', 'T')} - {lm(0, 'm(T)', '-').replace('x', 'T')}$ ялгаврыг олоорой.", f"Find the difference ${lm(0, 'm(T)', '+').replace('x', 'T')} - {lm(0, 'm(T)', '-').replace('x', 'T')}$.")
        ws = [w("$-83$", "wrong-side", "Баруун талын хязгаар усных. Ус мөснөөс илүү нягт.", "The right-hand limit belongs to water, and water is denser than ice."), w("$0$", "no-jump", "$0$ °C-д нягт үсэрнэ. Хоёр хязгаар тэнцүү биш.", "The density jumps at $0$ °C. The two limits are not equal."), w("$917$", "half-done", "Энэ бол зөвхөн мөсний масс. Ялгаврыг асуусан.", "That is the mass of the ice alone. The question asks for the difference.")]
        why = ("Баруун талд ус: $1000 \\cdot 1 = 1000$. Зүүн талд мөс: $1000 \\cdot 0.917 = 917$. Ялгавар $83$.", "On the right there is water: $1000 \\cdot 1 = 1000$. On the left there is ice: $1000 \\cdot 0.917 = 917$. The difference is $83$.")
        chk = ["Eq(1000 - 1000*Rational(917,1000), 83)"]
    else:
        v = ("Битүү уутанд байгаа ус $T < 0$ °C үед мөс, $T > 0$ °C үед ус байна. Масс нь өөрчлөгдөхгүй. $V(T)$ нь түүний эзлэхүүн (см³).", "The water in a closed bag is ice for $T < 0$ °C and liquid for $T > 0$ °C. Its mass does not change. Let $V(T)$ be its volume in cm³.")
        r, l = lm(0, "V(T)", "+").replace("x", "T"), lm(0, "V(T)", "-").replace("x", "T")
        if i == 1:
            ans = Q(2000)
            qn = (f"${r} = 1834$. ${l}$ хязгаарыг олоорой.", f"${r} = 1834$. Find ${l}$.")
            ws = [w("$1834$", "no-jump", "$0$ °C-д нягт үсэрнэ, тиймээс эзлэхүүн ч үсэрнэ.", "The density jumps at $0$ °C, so the volume jumps too."), w("$1682$", "wrong-way", "Мөс уснаас бага нягттай тул илүү их зай эзэлнэ.", "Ice is less dense than water, so it takes up more room."), w("$917$", "halved", "Масс $1834$ г. Үүнийг $0.917$-д хуваана.", "The mass is $1834$ g. Divide it by $0.917$.")]
            why = ("Усны масс $1834 \\cdot 1 = 1834$ г. Мөсний эзлэхүүн $1834 : 0.917 = 2000$ см³.", "The mass is $1834 \\cdot 1 = 1834$ g. The volume of the ice is $1834 : 0.917 = 2000$ cm³.")
            chk = ["Eq(1834/Rational(917,1000), 2000)"]
        else:
            ans = Q(2751)
            qn = (f"${l} = 3000$. ${r}$ хязгаарыг олоорой.", f"${l} = 3000$. Find ${r}$.")
            ws = [w("$3000$", "no-jump", "$0$ °C-д нягт үсэрнэ, тиймээс эзлэхүүн ч үсэрнэ.", "The density jumps at $0$ °C, so the volume jumps too."), w("$3272$", "wrong-way", "Мөс хайлахад эзлэхүүн багасна. $3000$-ыг $0.917$-д хуваасан бололтой.", "The volume gets smaller when ice melts. It looks as if $3000$ was divided by $0.917$."), w("$249$", "difference", "Энэ бол эзлэхүүний өөрчлөлт. Усны эзлэхүүнийг асуусан.", "That is the change in volume. The question asks for the volume of the water.")]
            why = ("Масс $3000 \\cdot 0.917 = 2751$ г. Усны эзлэхүүн $2751 : 1 = 2751$ см³.", "The mass is $3000 \\cdot 0.917 = 2751$ g. The volume of the water is $2751 : 1 = 2751$ cm³.")
            chk = ["Eq(3000*Rational(917,1000), 2751)"]
    d = ("$0$ °C орчимд мөсний нягт $0.917$ г/см³, усных $1$ г/см³ гэж үзнэ.", "Close to $0$ °C take the density of ice as $0.917$ g/cm³ and that of water as $1$ g/cm³.")
    return P(f"{v[0]} {d[0]} {qn[0]}", f"{v[1]} {d[1]} {qn[1]}", n(ans), ws, why, ("$T \\to 0^-$ үед мөс үү, ус уу? Масс, нягт, эзлэхүүний хамаарлыг хэрэглээрэй.", "Is it ice or water when $T \\to 0^-$? Use the relation between mass, density and volume."), chk)


@D.kind("reverse", 3, [(1, 2), (1, -3), (2, 1)])
def _(m, p):
    b, c = -2 * m * p, m * p * p
    lead = "x^2" if m == 1 else f"{m}x^2"
    d = po(1, -p)
    f = f"\\frac{{{lead} + bx + c}}{{|{d}|}}"
    sq = f"({d})^2" if m == 1 else f"{m}({d})^2"
    chk = [cl(p, f"({m}*x**2+({b})*x+{c})/Abs(x-({p}))", 0, s) for s in "+-"]
    return P(f"${lm(p, f)}$ хязгаар оршин байх $b$, $c$ тоонуудыг олж, $(b,\\ c)$ хосоор бичээрэй.", f"Find the numbers $b$ and $c$ for which the limit ${lm(p, f)}$ exists. Write them as a pair $(b,\\ c)$.",
             pr(b, c), [w(pr(-b, c), "sign", f"${sq}$-ийн хаалтыг нээж, $x$-ийн коэффициентийн тэмдгийг шалгаарай.", f"Multiply out ${sq}$ and check the sign of the coefficient of $x$."),
                        w(pr(-m * p, 0), "one-factor", f"Хүртвэр $0$ рүү ойртох ч зүүн, баруун талын хязгаар эсрэг тэмдэгтэй. ${d}$ үржигдэхүүн нэг удаа хангалтгүй.", f"The numerator goes to $0$, but the left-hand and right-hand limits have opposite signs. One factor ${d}$ is not enough."),
                        w(pr(c, b), "swapped", "Хос дахь тоонуудын байр солигджээ. Эхэнд нь $b$-г бичнэ.", "The numbers in the pair changed places. Write $b$ first.")],
             (f"Хүртвэр $({d})(\\ldots)$ хэлбэртэй байх ёстой. ${d} > 0$ ба ${d} < 0$ үед $\\frac{{{d}}}{{|{d}|}}$ нь $1$ ба $-1$ тул үлдсэн үржигдэхүүн $0$ рүү ойртоно. Хүртвэр ${sq} = {po(m, b, c)}$.", f"The numerator must have the form $({d})(\\ldots)$. For ${d} > 0$ and ${d} < 0$ the fraction $\\frac{{{d}}}{{|{d}|}}$ is $1$ and $-1$, so the other factor must go to $0$. The numerator is ${sq} = {po(m, b, c)}$."),
             ("Зүүн, баруун талын хязгаар эсрэг тэмдэгтэй бөгөөд тэнцүү байвал тэр нь хэд вэ?", "If the left-hand and right-hand limits have opposite signs and are equal, what must they be?"), chk)


@D.kind("figure", 3, [
    ("f(1 + x^2)", 0, [(ln_(-1, 4), -6, 1), (ln_(1, -3), 1, 6)], 1, "+", 1, lambda t: 1 + t * t, ("$x \\ne 0$ үед $1 + x^2 > 1$", "For $x \\ne 0$ we have $1 + x^2 > 1$")),
    ("f(2 - |x|)", 0, [(ln_(0.5, 3), -6, 2), (ln_(-1, 1), 2, 6)], 2, "-", 1, lambda t: 2 - abs(t), ("$x \\ne 0$ үед $2 - |x| < 2$", "For $x \\ne 0$ we have $2 - |x| < 2$")),
    ("f(\\cos x - 2)", 0, [(ln_(1, -1), -6, -1), (ln_(1, 4), -1, 6)], -1, "-", 1, lambda t: math.cos(t) - 2, ("$0$-ийн ойролцоо $x \\ne 0$ үед $\\cos x - 2 < -1$", "Near $0$, for $x \\ne 0$, we have $\\cos x - 2 < -1$"))])
def _(e, a, parts, p, side, val, inner, why):
    L, R_ = at(parts, p, "-"), at(parts, p)
    ans, oth = (R_, L) if side == "+" else (L, R_)
    assert len({ans, oth, Q(val)}) == 3
    f = lambda t: [g(t) for g, u, v in parts if u <= t < v][0]
    for t in (1e-2, -1e-2):
        assert abs(f(inner(t)) - float(ans)) < 0.02
    sd = {"-": ("зүүн", "left"), "+": ("баруун", "right")}[side]
    return P(f"Зурагт $f$ функцийн графикийг харуулав. ${lm(a, e)}$ хязгаарыг олоорой. {SAYDNE[0]}", f"The figure shows the graph of $f$. Find ${lm(a, e)}$. {SAYDNE[1]}",
             n(ans), [w(DNE, "side-ignored", f"$f$ нь ${p}$ дээр үсэрнэ. Гэвч дотоод илэрхийлэл ${p}$ рүү зөвхөн нэг талаас ойртоно.", f"$f$ jumps at ${p}$, but the inner expression comes to ${p}$ from one side only."),
                      w(n(oth), "wrong-side", f"Дотоод илэрхийллийн утгыг ${p}$ тоотой харьцуулаарай. $x = 0.1$ гэж шалгаарай.", f"Is the inner expression greater or less than ${p}$? Test it with $x = 0.1$."),
                      w(n(val), "value-not-limit", f"Энэ бол $f({p})$ утга. $0$-ийн ойролцоо $x \\ne 0$ үед дотоод илэрхийлэл ${p}$ утгыг авахгүй.", f"That is the value $f({p})$. Near $0$, for $x \\ne 0$, the inner expression is not equal to ${p}$.")],
             (f"{why[0]}. Дотоод илэрхийлэл ${p}$ рүү {sd[0]} талаас ойртоно. Тэнд график ${ans}$ өндөр лүү чиглэнэ.", f"{why[1]}. The inner expression comes to ${p}$ from the {sd[1]}. There the graph heads to the height ${ans}$."),
             ("Дотоод илэрхийлэл аль тоо руу, аль талаас ойртож байна вэ?", "To what number, and from what side, does the inner expression go?"),
             [f"Eq({S(at(parts, p, side))}, {S(ans)})", {1: "Eq(1 + Rational(1,10)**2 > 1, True)", 2: "Eq(2 - Abs(Rational(-1,10)) < 2, True)", -1: "Eq(cos(Rational(1,10)) - 2 < -1, True)"}[p]],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=[(p, val)], open=[(p, float(L)), (p, float(R_))]))


SIDES = [
    [("0", "+", "\\ln x", "log(x)", -1), ("\\frac{\\pi}{2}", "-", "~x", "tan(x)", 1), ("0", "-", "\\frac{1}{x^2}", "1/x**2", 1), ("2", "-", "\\frac{1}{(x - 2)^3}", "1/(x-2)**3", -1)],
    [("1", "+", "\\frac{1}{\\ln x}", "1/log(x)", 1), ("\\pi", "+", "\\frac{1}{\\sin x}", "1/sin(x)", -1), ("3", "+", "\\ln(x - 3)", "log(x-3)", -1), ("0", "-", "\\frac{x - 1}{x}", "(x-1)/x", 1)],
    [("0", "-", "\\frac{1}{1 - \\cos x}", "1/(1-cos(x))", 1), ("0", "-", "\\frac{1}{e^x - 1}", "1/(exp(x)-1)", -1), ("5", "-", "\\frac{x}{x - 5}", "x/(x-5)", -1), ("\\frac{\\pi}{2}", "+", "~x", "tan(x)", -1)]]


@D.kind("stripped-drill", 2, [0, 1, 2])
def _(i):
    R = SIDES[i]
    pl = lambda a: a.replace("\\frac{\\pi}{2}", "pi/2").replace("\\pi", "pi")
    for a, s, _, e, v in R:
        t = float(sp.sympify(pl(a))) + (1e-6 if s == "+" else -1e-6)
        assert sp.sympify(e).subs(x, t) * v > 5
    ok = [k + 1 for k, r in enumerate(R) if r[4] < 0]
    pos = [k + 1 for k, r in enumerate(R) if r[4] > 0]
    T = lambda k: table([("дугаар", "number")[k], ("хязгаар", "limit")[k]], [[f"${j + 1}$", f"${lm(a, f, s)}$"] for j, (a, s, f, e, v) in enumerate(R)])
    st = lambda l: "$" + ",\\ ".join(map(str, sorted(l))) + "$"
    a, s, f, e, v = R[pos[0] - 1]
    ws = [w(st(ok + pos[:1]), "sign", f"${pos[0]}$ дугаарын илэрхийлэл тэр талд эерэг тул хязгаар нь $\\infty$.", f"The expression in number ${pos[0]}$ is positive on that side, so its limit is $\\infty$."),
          w(st(pos), "opposite", "Энэ хариунд $\\infty$-тэй тэнцүү хязгаар орсон. Бодлогод $-\\infty$-тэй тэнцүүг нь асуусан.", "A limit in this answer equals $\\infty$. The question asks for those equal to $-\\infty$."),
          w(st(ok[:-1]), "one-missing", "Дахиад нэг хязгаар $-\\infty$-тэй тэнцүү. Дугаар бүрийг шалгаарай.", "One more limit equals $-\\infty$. Check every number.")]
    return P(f"$-\\infty$-тэй тэнцүү бүх хязгаарын дугаарыг бичээрэй.{T(0)}", f"Write the numbers of all limits that are equal to $-\\infty$.{T(1)}",
             st(ok), ws, (f"Ойролцоо тоо орлуулж тэмдгийг нь тогтоовол {st(ok)} дугаарын илэрхийлэл сөрөг бөгөөд абсолют утга нь хязгааргүй өснө. {st(pos)} дугаарын хязгаар $\\infty$.", f"Putting in a nearby number gives the sign: numbers {st(ok)} are negative and grow without bound in size. {'Numbers' if len(pos) > 1 else 'Number'} {st(pos)} {'go' if len(pos) > 1 else 'goes'} to $\\infty$."),
             ("Заасан талаас нэг ойрхон тоо авч, зөвхөн тэмдгийг нь тогтоогоорой.", "Take one nearby number on the given side and find only the sign."),
             [f"Eq(limit({e}, x, {pl(a)}, '{s}'), {'oo' if v > 0 else '-oo'})" for a, s, f, e, v in R])


@D.kind("multi-step", 3, [
    ("\\frac{2 + 3e^{1/x}}{1 + e^{1/x}}", "e^{1/x}", lambda u: (2 + 3 * u) / (1 + u), math.e, Q(2), Q(3), "(2+3*exp(1/x))/(1+exp(1/x))"),
    ("\\frac{4 \\cdot 2^{1/x} - 1}{2^{1/x} + 1}", "2^{1/x}", lambda u: (4 * u - 1) / (u + 1), 2, Q(-1), Q(4), "(4*2**(1/x)-1)/(2**(1/x)+1)"),
    ("\\frac{6}{2 + 5^{1/x}}", "5^{1/x}", lambda u: 6 / (2 + u), 5, Q(3), Q(0), "6/(2+5**(1/x))")])
def _(f, u, g, base, l, r, e):
    assert abs(g(base ** -40) - float(l)) < 1e-6 and abs(g(base ** 40) - float(r)) < 1e-6
    return P(f"$f(x) = {f}$. $L = {lm(0, 'f(x)', '-')}$, $R = {lm(0, 'f(x)', '+')}$. Хариуг $(L,\\ R)$ хосоор бичээрэй.", f"$f(x) = {f}$. $L = {lm(0, 'f(x)', '-')}$, $R = {lm(0, 'f(x)', '+')}$. Write the answer as a pair $(L,\\ R)$.",
             pr(l, r), [w(pr(r, l), "sides-swapped", "Талууд солигджээ. $x \\to 0^-$ үед $\\frac{1}{x} \\to -\\infty$.", "The sides changed places. When $x \\to 0^-$, $\\frac{1}{x} \\to -\\infty$."),
                        w(pr(l, l), "same-sides", f"$x \\to 0^+$ үед ${u}$ хязгааргүй өснө. Хүртвэр, хуваарийг ${u}$-д хуваагаарай." if l != 3 else f"$x \\to 0^+$ үед ${u}$ хязгааргүй өснө, $0$ рүү ойртохгүй.", f"When $x \\to 0^+$, ${u}$ grows without bound. Divide the numerator and the denominator by ${u}$." if l != 3 else f"When $x \\to 0^+$, ${u}$ grows without bound and does not go to $0$."),
                        w(pr(r, r), "same-sides", f"$x \\to 0^-$ үед ${u}$ нь $0$ рүү ойртоно.", f"When $x \\to 0^-$, ${u}$ goes to $0$.")],
             (f"$x \\to 0^-$ үед $\\frac{{1}}{{x}} \\to -\\infty$, ${u} \\to 0$, тэгэхээр $L = {l}$. $x \\to 0^+$ үед ${u} \\to \\infty$, тэгэхээр $R = {r}$.", f"When $x \\to 0^-$, $\\frac{{1}}{{x}} \\to -\\infty$ and ${u} \\to 0$, so $L = {l}$. When $x \\to 0^+$, ${u} \\to \\infty$, so $R = {r}$."),
             (f"$\\frac{{1}}{{x}}$ тал бүрд хаашаа тэмүүлэх вэ?", "Where does $\\frac{1}{x}$ go on each side?"), [cl(0, e, l, "-"), cl(0, e, r, "+")])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Хязгааргүй дэх хязгаар", "Limits at infinity"),
          ("$x \\to \\infty$ үед хамгийн хурдан өсөх гишүүн бүхнийг шийднэ. $x \\to -\\infty$ үед тэмдгийг тусад нь шалгана.", "For $x \\to \\infty$ the fastest growing term decides everything. For $x \\to -\\infty$ check the sign separately."),
          ("Функцийн алс дахь төлөвийг томьёо, график, бодит нөхцөлөөс олох.", "Find the long-run behaviour of a function from a formula, a graph or a real situation."),
          ("Хүртвэр, хуваарийг хамгийн хурдан өсөх гишүүнд хуваагаад, $0$ рүү ойртох гишүүдийг хасаарай.", "Divide the numerator and the denominator by the fastest growing term and drop what goes to $0$."))


@E_.kind("figure", 2, [
    (3, -1, "\\frac{1}{x}", 0, "+", lambda t: 1 / t, 1), (4, -2, "\\frac{1}{x - 2}", 2, "-", lambda t: 1 / (t - 2), -1), (-4, 2, "\\ln x", 0, "+", lambda t: math.log(t), -1)])
def _(r, l, inner, a, side, g, way):
    m, d = (r + l) // 2, (r - l) // 2
    assert m * 2 == r + l and d * 2 == r - l
    f = lambda t: m + d * t / math.sqrt(1 + t * t)
    ans, oth = (r, l) if way > 0 else (l, r)
    v = g(a + (1e-9 if side == "+" else -1e-9))
    assert v * way > 20 and abs(f(v) - ans) < 0.01
    e = lm(a, f"f\\left({inner}\\right)" if "frac" in inner else f"f({inner})", side)
    where = "\\infty" if way > 0 else "-\\infty"
    return P(f"Зурагт $f$ функцийн график ба түүний хоёр хэвтээ асимптотыг (тасархай) харуулав. ${e}$ хязгаарыг олоорой.", f"The figure shows the graph of $f$ and its two horizontal asymptotes (dashed). Find ${e}$.",
             n(ans), [w(n(oth), "wrong-end", f"${inner}$ нөгөө зүг рүү тэмүүлнэ. Ойрхон тоо орлуулж тэмдгийг нь шалгаарай.", f"${inner}$ goes the other way. Put in a nearby number and check its sign."),
                      w(n(m), "at-zero", f"Энэ бол $f(0)$. ${inner}$ нь $0$ рүү ойртохгүй, абсолют утга нь хязгааргүй өснө.", f"That is $f(0)$. ${inner}$ does not go to $0$, its size grows without bound."),
                      w(INF if way > 0 else NINF, "stopped-early", f"${inner} \\to {where}$ гэдэг зөв. Тэгвэл $f$ ямар өндөр лүү чиглэх вэ?", f"It is true that ${inner} \\to {where}$. To what height does $f$ go then?")],
             (f"$x \\to {a}^{side}$ үед ${inner} \\to {where}$. График тэр төгсгөлдөө $y = {ans}$ асимптот руу ойртоно.", f"When $x \\to {a}^{side}$, ${inner} \\to {where}$. At that end the graph comes close to the asymptote $y = {ans}$."),
             ("Эхлээд хаалтан доторх илэрхийлэл хаашаа тэмүүлэхийг олоорой.", "First find where the expression inside the brackets goes."),
             [f"Eq(limit({ {0: '1/x' if way > 0 else 'log(x)', 2: '1/(x-2)'}[a] }, x, {a}, '{side}'), {'oo' if way > 0 else '-oo'})", f"Eq(limit({m}+({d})*x/sqrt(1+x**2), x, {'oo' if way > 0 else '-oo'}), {ans})"],
             fig=plane(x=G, y=G, paths=curve(f, G, G), lines=[(0, r, None, True), (0, l, None, True)]))


@E_.kind("multi-step", 2, [0, 1, 2])
def _(i):
    f, e, inn, L0, ans, ws, why = [
        ("\\cos \\frac{\\pi x}{3x + 1}", "cos(pi*x/(3*x+1))", "\\frac{\\pi x}{3x + 1} \\to \\frac{\\pi}{3}", "pi/3", "$\\frac{1}{2}$",
         [w("$\\frac{\\pi}{3}$", "outer-forgotten", "Энэ бол дотоод илэрхийллийн хязгаар. Косинусыг нь авах үлдсэн.", "That is the limit of the inner expression. You still have to take the cosine."),
          w(DNE, "wave", "$\\cos x$ хэлбэлзэнэ, гэвч энд косинусын доторх өнцөг хязгааргүй өсөхгүй, нэг тоо руу ойртоно.", "$\\cos x$ keeps oscillating, but here the angle does not grow without bound, it goes to one number."),
          w("$1$", "wrong-ratio", "Бутархай $0$ рүү ойртохгүй. Хүртвэр, хуваарийг $x$-д хуваагаарай.", "The fraction does not go to $0$. Divide the numerator and the denominator by $x$.")], "\\cos \\frac{\\pi}{3} = \\frac{1}{2}"),
        ("\\log_2 \\frac{8x^2 + 1}{x^2 + 5}", "log((8*x**2+1)/(x**2+5))/log(2)", "\\frac{8x^2 + 1}{x^2 + 5} \\to 8", "8", "$3$",
         [w("$8$", "outer-forgotten", "Энэ бол дотоод илэрхийллийн хязгаар. Логарифмыг нь авах үлдсэн.", "That is the limit of the inner expression. You still have to take the logarithm."),
          w(INF, "outer-only", "Логарифмын доторх илэрхийлэл хязгааргүй өсөхгүй. Хүртвэр, хуваарийг $x^2$-д хуваагаарай.", "The expression inside the logarithm does not grow without bound. Divide the numerator and the denominator by $x^2$."),
          w("$4$", "log-slip", "$\\log_2 8$ нь $8 : 2$ биш. $2$-ыг хэдэн зэрэгт дэвшүүлбэл $8$ гарах вэ?", "$\\log_2 8$ is not $8 : 2$. To what power must $2$ be raised to get $8$?")], "\\log_2 8 = 3"),
        ("\\sqrt{\\frac{9x^2 - x}{4x^2 + 1}}", "sqrt((9*x**2-x)/(4*x**2+1))", "\\frac{9x^2 - x}{4x^2 + 1} \\to \\frac{9}{4}", "Rational(9,4)", "$\\frac{3}{2}$",
         [w("$\\frac{9}{4}$", "outer-forgotten", "Энэ бол дотоод илэрхийллийн хязгаар. Язгуурыг нь авах үлдсэн.", "That is the limit of the inner expression. You still have to take the root."),
          w(INF, "outer-only", "Хүртвэр, хуваарь хоёулаа өснө, гэвч бутархай нь нэг тоо руу ойртоно.", "The numerator and the denominator both grow, but the fraction goes to one number."),
          w("$\\frac{9}{8}$", "root-slip", "$\\frac{9}{4}$-ийг $2$-т хуваасан байна. Квадрат язгуур авна.", "$\\frac{9}{4}$ was divided by $2$. Take the square root instead.")], "\\sqrt{\\frac{9}{4}} = \\frac{3}{2}")][i]
    ends(sp.lambdify(x, sp.sympify(e), "math"), sp.sympify(ans.strip("$").replace("\\frac{1}{2}", "1/2").replace("\\frac{3}{2}", "3/2")))
    return P(f"${lm(OO, f)}$ хязгаарыг олоорой.", f"Find ${lm(OO, f)}$.", ans, ws,
             (f"${inn}$. Гаднах функц тэнд тасралтгүй тул хязгаар ${why}$.", f"${inn}$. The outer function is continuous there, so the limit is ${why}$."),
             ("Эхлээд дотоод илэрхийллийн хязгаарыг олоорой.", "First find the limit of the inner expression."),
             [f"Eq(limit({['pi*x/(3*x+1)', '(8*x**2+1)/(x**2+5)', '(9*x**2-x)/(4*x**2+1)'][i]}, x, oo), {L0})", ["Eq(cos(pi/3), Rational(1,2))", "Eq(2**3, 8)", "Eq(sqrt(Rational(9,4)), Rational(3,2))"][i]])


@E_.kind("direct", 2, [
    (OO, "\\frac{6x + \\sin x}{2x - \\cos x}", lambda t: (6 * t + math.sin(t)) / (2 * t - math.cos(t)), Q(3), Q(7), "x", "\\frac{\\sin x}{x}", ("sin(x)/x", "cos(x)/x")),
    (OO, "\\frac{4x^2 + x\\sin 3x}{2x^2 + 5}", lambda t: (4 * t * t + t * math.sin(3 * t)) / (2 * t * t + 5), Q(2), Q(5, 7), "x^2", "\\frac{\\sin 3x}{x}", ("sin(3*x)/x", "5/x**2")),
    ("-" + OO, "\\frac{5x - 2\\cos 3x}{10x + \\sin x}", lambda t: (5 * t - 2 * math.cos(3 * t)) / (10 * t + math.sin(t)), Q(1, 2), Q(3, 11), "x", "\\frac{\\cos 3x}{x}", ("cos(3*x)/x", "sin(x)/x"))])
def _(to, f, g, L, allc, by, small, sm):
    neg = to != OO
    ends(g, L, neg)
    allfb = {Q(7): "\\frac{6 + 1}{2 - 1} = 7", Q(5, 7): "\\frac{4 + 1}{2 + 5} = \\frac{5}{7}", Q(3, 11): "\\frac{5 - 2}{10 + 1} = \\frac{3}{11}"}[allc]
    return P(f"${lm(to, f)}$ хязгаарыг олоорой. {SAYDNE[0]}", f"Find ${lm(to, f)}$. {SAYDNE[1]}",
             n(L), [w(DNE, "wave", f"Синус, косинус хэлбэлзэнэ, гэвч ${by}$-д хуваахад тэдгээр гишүүд $0$ рүү ойртоно.", f"The sine and the cosine keep oscillating, but after dividing by ${by}$ those terms go to $0$."),
                    w(n(allc), "coefficients-added", f"Бүх коэффициентийг нэмжээ: ${allfb}$. Зөвхөн хамгийн хурдан өсөх гишүүдийг харьцуулна.", f"All coefficients were added: ${allfb}$. Compare only the fastest growing terms."),
                    w(n(-L), "sign", f"Хүртвэр, хуваарийн тэргүүлэх гишүүн ижил тэмдэгтэй тул харьцаа нь эерэг.", f"The leading terms of the numerator and the denominator have the same sign, so their ratio is positive.")],
             (f"Хүртвэр, хуваарийг ${by}$-д хуваана. $-1 \\le \\sin t \\le 1$, $-1 \\le \\cos t \\le 1$ тул ${small}$ мэтийн гишүүд $0$ рүү ойртоно. Хязгаар ${rat(L)}$.", f"Divide the numerator and the denominator by ${by}$. Since $-1 \\le \\sin t \\le 1$ and $-1 \\le \\cos t \\le 1$, terms such as ${small}$ go to $0$. The limit is ${rat(L)}$."),
             ("Синус, косинусын утга ямар хоёр тооны хооронд байдаг вэ?", "Between what two numbers do the values of the sine and the cosine lie?"),
             [f"Eq(limit({s}, x, {'-oo' if neg else 'oo'}), 0)" for s in sm])


@E_.kind("figure", 3, [(1, 4, -2), (1, -3, 5), (0, 1, -5)])
def _(first, r, l):
    f = lambda t: (r * math.exp(t) + l) / (math.exp(t) + 1)
    fm = "\\frac{ae^x + b}{e^x + 1}" if first else "\\frac{a + be^x}{e^x + 1}"
    a, b = (r, l) if first else (l, r)
    assert abs(f(30) - r) < 1e-6 and abs(f(-30) - l) < 1e-6
    k = Q(r + l, 2)
    sl = pr(a, k)
    cf = "a" if first else "b"
    return P(f"Зурагт $f(x) = {fm}$ функцийн график ба түүний асимптотуудыг (тасархай) харуулав. $a$, $b$-г олж, $(a,\\ b)$ хосоор бичээрэй.", f"The figure shows the graph of $f(x) = {fm}$ and its asymptotes (dashed). Find $a$ and $b$ and write them as a pair $(a,\\ b)$.",
             pr(a, b), [w(pr(b, a), "ends-swapped", f"$x \\to \\infty$ үед $e^x$ агуулсан гишүүн шийднэ, тиймээс хязгаар нь ${cf}$.", f"When $x \\to \\infty$ the term with $e^x$ decides, so the limit is ${cf}$."),
                        w(sl, "midpoint", f"$y$ тэнхлэгийг огтлох өндөр $\\frac{{a + b}}{{2}}$ болно, $b$ биш.", f"The graph meets the $y$-axis at the height $\\frac{{a + b}}{{2}}$, not at $b$."),
                        w(pr(-a, -b), "sign", "Асимптотуудын өндрийн тэмдгийг дахин уншаарай.", "Read the signs of the heights of the asymptotes again.")],
             (f"$x \\to -\\infty$ үед $e^x \\to 0$ тул хязгаар нь {'$b$' if first else '$a$'}, зурагт ${l}$. $x \\to \\infty$ үед хязгаар нь {'$a$' if first else '$b$'}, зурагт ${r}$.", f"When $x \\to -\\infty$, $e^x \\to 0$ and the limit is {'$b$' if first else '$a$'}, in the figure ${l}$. When $x \\to \\infty$ the limit is {'$a$' if first else '$b$'}, in the figure ${r}$."),
             ("Томьёоноос $x \\to \\infty$ ба $x \\to -\\infty$ үеийн хязгаарыг $a$, $b$-гээр илэрхийлээрэй.", "From the formula, express the limits for $x \\to \\infty$ and $x \\to -\\infty$ in terms of $a$ and $b$."),
             [f"Eq(limit(({r}*exp(x)+({l}))/(exp(x)+1), x, oo), {r})", f"Eq(limit(({r}*exp(x)+({l}))/(exp(x)+1), x, -oo), {l})"],
             fig=plane(x=G, y=G, paths=curve(f, G, G), lines=[(0, r, None, True), (0, l, None, True)]))


@E_.kind("reverse", 3, [
    ("(k^2 - 4)x^3 + (k - 2)x^2 + x", "x^2 + 1", lambda k: (k**2 - 4) * x**3 + (k - 2) * x**2 + x, x**2 + 1, -2, 2, "k - 2", "\\pm 2"),
    ("(k^2 - 9)x^3 + (k + 3)x^2 - 7", "2x^2 + x", lambda k: (k**2 - 9) * x**3 + (k + 3) * x**2 - 7, 2 * x**2 + x, 3, -3, "\\frac{k + 3}{2}", "\\pm 3"),
    ("(k^2 - 5k)x^3 + kx^2 + 4x", "x^2 + 3", lambda k: (k**2 - 5 * k) * x**3 + k * x**2 + 4 * x, x**2 + 3, 5, 0, "k", None)])
def _(t, b, top, bot, k, bad, lead, rt):
    L = sp.limit(top(k) / bot, x, sp.oo)
    assert sp.limit(top(bad) / bot, x, sp.oo) == 0 and L not in (0, sp.oo, -sp.oo)
    both = f"$k = {min(k, bad)},\\ k = {max(k, bad)}$"
    ot = {-2: 0, 3: 1, 5: 1}[k]
    lim_ot = sp.limit(top(ot) / bot, x, sp.oo)
    s = "\\infty" if lim_ot > 0 else "-\\infty"
    return P(f"${lm(OO, f'\\frac{{{t}}}{{{b}}}')}$ хязгаар нь $0$-ээс ялгаатай тоо байх $k$-г олоорой.", f"Find the $k$ for which the limit ${lm(OO, f'\\frac{{{t}}}{{{b}}}')}$ is a number different from $0$.",
             n(k), [w(n(bad), "limit-zero", f"$k = {bad}$ үед $x^2$-ийн коэффициент ч $0$ болж, хязгаар $0$ гарна.", f"With $k = {bad}$ the coefficient of $x^2$ becomes $0$ too, and the limit is $0$."),
                    w(both, "not-checked", f"$k = {bad}$ үед хязгаар $0$ гарна. Утга бүрийг буцааж шалгаарай.", f"With $k = {bad}$ the limit is $0$. Check each value by putting it back."),
                    w(n(ot), "cube-left", f"$k = {ot}$ үед $x^3$ гишүүн үлдэж, хязгаар ${s}$ болно.", f"With $k = {ot}$ the term with $x^3$ stays and the limit is ${s}$.")],
             (f"$x^3$-ийн коэффициент $0$ байх ёстой: {both}. Дараа нь хязгаар ${lead}$ болно. $k = {bad}$ үед энэ нь $0$, $k = {k}$ үед ${rat(L)}$.", f"The coefficient of $x^3$ must be $0$: {both}. The limit is then ${lead}$. For $k = {bad}$ it is $0$, for $k = {k}$ it is ${rat(L)}$."),
             ("$x^3$ гишүүн үлдвэл юу болох вэ?", "What happens if the term with $x^3$ stays?"), [cl("oo", f"({top(k)})/({bot})", L), cl("oo", f"({top(bad)})/({bot})", 0)])


@E_.kind("modelling", 3, [(100, 20, "after"), (60, 40, "after"), (150, 25, "before")])
def _(D, r, what):
    q = Q(r, 100)
    lim_ = D / (1 - q)
    aft = what == "after"
    ans = lim_ if aft else lim_ - D
    a = 0.0
    for _i in range(60):
        a = a * float(q) + D
    assert abs(a - float(lim_)) < 1e-9
    a2 = D * (1 + q)
    T = lambda k: table([("тун", "dose")[k], ("уухын өмнө, мг", "before it, mg")[k], ("уусны дараа, мг", "after it, mg")[k]], [["$1$", "$0$", f"${D}$"], ["$2$", f"${dec(D * q)}$", f"${dec(a2)}$"]])
    w_ = (("уусны дараахан", "just after") if aft else ("уухын өмнөхөн", "just before"))
    other = w(n(lim_ * q), "left-over", "Энэ бол тунгийн өмнөх хэмжээний хязгаар. Тунгийн дараахыг асуусан.", "That is the limit of the amount before a dose. The question asks for the amount after it.") if aft else \
        w(n(lim_), "after-dose", "Энэ бол тунгийн дараах хэмжээний хязгаар. Тунгийн өмнөхийг асуусан.", "That is the limit of the amount after a dose. The question asks for the amount before it.")
    two_ = w(f"${dec(a2)}$", "two-doses", "Энэ бол хоёр дахь тунгийн дараах хэмжээ. Үлдэгдэл цааш хуримтлагдсаар байна.", "That is the amount after the second dose. What is left over keeps building up.") if aft else \
        w(f"${dec(D * q)}$", "two-doses", "Энэ бол хоёр дахь тунгийн өмнөх хэмжээ. Үлдэгдэл цааш хуримтлагдсаар байна.", "That is the amount before the second dose. What is left over keeps building up.")
    end = (f"$L = {rat(lim_)}$.",) * 2 if aft else (f"$L = {rat(lim_)}$. Тунгийн өмнө ${dec(q)} \\cdot {rat(lim_)} = {rat(ans)}$ мг.", f"$L = {rat(lim_)}$. Before a dose there are ${dec(q)} \\cdot {rat(lim_)} = {rat(ans)}$ mg.")
    return P(f"Өвчтөн өдөр бүр яг ижил цагт ${D}$ мг эм ууна. Хоёр тунгийн хооронд бие дэх эмийн хэмжээ үргэлж ижил хувиар багасна. Хүснэгтэд эхний хоёр тунгийн үеийн хэмжээг өгөв. $n$ дэх тунг {w_[0]} бие дэх эмийг $A_n$ мг гэе. $\\displaystyle\\lim_{{n \\to \\infty}} A_n$ хязгаарыг олоорой.{T(0)}",
             f"A patient takes ${D}$ mg of a medicine at the same time every day. Between two doses the amount in the body always falls by the same percentage. The table gives the amounts at the first two doses. Let $A_n$ mg be the amount in the body {w_[1]} dose number $n$. Find $\\displaystyle\\lim_{{n \\to \\infty}} A_n$.{T(1)}",
             n(ans), [two_, w(INF, "grows-forever", "Биед их эм байх тусам нэг өдөрт илүү ихийг нь гадагшлуулна. Тиймээс өсөлт удааширна.", "The more medicine there is in the body, the more of it is lost in a day. So the growth slows down."), other],
             (f"${dec(D * q)} : {D} = {dec(q)}$ хэсэг нь дараагийн тун хүртэл үлдэнэ. Тунгийн дараах хэмжээний хязгаарыг $L$ гэвэл $L = {dec(q)}L + {D}$, {end[0]}", f"The part left by the next dose is ${dec(D * q)} : {D} = {dec(q)}$. If $L$ is the limit of the amount after a dose, then $L = {dec(q)}L + {D}$, {end[1]}"),
             ("Хүснэгтээс нэг өдөрт ямар хэсэг нь үлддэгийг олоорой. Хязгаартаа хүрэхэд өдөр бүр ижил хэмжээ давтагдана.", "Find from the table what part is left after a day. At the limit every day repeats the same amounts."), [f"Eq({lim_}*Rational({r},100) + {D}, {lim_})", f"Eq(limit({D}*(1-Rational({r},100)**x)/(1-Rational({r},100)), x, oo), {lim_})"])


@E_.kind("modelling", 3, [(100, 30, 5, Q(4, 5)), (200, 40, 10, Q(3, 4)), (60, 24, 4, Q(2, 3))])
def _(V, s, q, fr):
    t = fr * V / (q * (1 - fr))
    conc = lambda u: Q(s * q) * u / (V + q * u)
    assert conc(t) == fr * s
    goal = fr * s
    return P(f"Том саванд ${V}$ л цэвэр ус байна. Литр бүрдээ ${s}$ г давстай ус минутад ${q}$ л хурдаар цутгана, сав халихгүй. $t$ минутын дараах концентрацийг $C(t)$ г/л гэе. $C(t)$ нь $\\displaystyle\\lim_{{t \\to \\infty}} C(t)$ хязгаарын ${rat(fr)}$ хэсэгт хүрэх хүртэл хэдэн минут өнгөрөх вэ?",
             f"A large tank holds ${V}$ L of pure water. Water with ${s}$ g of salt per litre flows in at ${q}$ L per minute, and the tank does not overflow. Let $C(t)$ g/L be the concentration after $t$ minutes. How many minutes does it take until $C(t)$ reaches ${rat(fr)}$ of the limit $\\displaystyle\\lim_{{t \\to \\infty}} C(t)$?",
             n(t), [w(n(Q(V, q)), "equal-volumes", f"Энэ хугацаанд ${V}$ л нэмэгдэнэ. Тэгвэл концентраци хязгаарын яг хагаст хүрнэ.", f"In this time ${V}$ L flow in. The concentration is then exactly half of the limit."),
                    w(n(fr * V / q), "volume-fixed", f"Савны усны хэмжээ ${V}$ л хэвээр гэж үзжээ. Ус нэмэгдэх тусам хуваарь ч өснө.", f"The volume was kept at ${V}$ L. As water flows in, the denominator grows too."),
                    w(n(Q(V, q) * (1 - fr) / fr), "wrong-part", f"Тэгвэл концентраци хязгаарын ${rat(1 - fr)}$ хэсэгт л хүрнэ.", f"The concentration then reaches only ${rat(1 - fr)}$ of the limit.")],
             (f"$C(t) = \\frac{{{s * q}t}}{{{V} + {q}t}} \\to {s}$. ${rat(fr)} \\cdot {s} = {rat(goal)}$ тул $\\frac{{{s * q}t}}{{{V} + {q}t}} = {rat(goal)}$, $t = {rat(t)}$.", f"$C(t) = \\frac{{{s * q}t}}{{{V} + {q}t}} \\to {s}$. Since ${rat(fr)} \\cdot {s} = {rat(goal)}$, solve $\\frac{{{s * q}t}}{{{V} + {q}t}} = {rat(goal)}$: $t = {rat(t)}$."),
             ("$t$ минутын дараа саванд хэдэн грамм давс, хэдэн литр ус байх вэ?", "How many grams of salt and how many litres of water are in the tank after $t$ minutes?"), [f"Eq(limit({s * q}*x/({V}+{q}*x), x, oo), {s})", f"Eq(Rational({s * q}*{t}, {V}+{q}*{t}), {goal})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Тасралтгүй байдал", "Continuity"),
          ("$f$ функц $a$ дээр тасралтгүй байх нөхцөл: $\\displaystyle\\lim_{x \\to a} f(x) = f(a)$.", "The condition for $f$ to be continuous at $a$: $\\displaystyle\\lim_{x \\to a} f(x) = f(a)$."),
          ("Тасралтгүй байх нөхцөлийг хэрэглэж, үл мэдэгдэх тоо, утгыг олох.", "Use the condition for continuity to find unknown numbers and values."),
          ("Залгах цэг дээр зүүн талын хязгаар, баруун талын хязгаар, функцийн утга гурвыг тэнцүүлээрэй.", "At the join, set the left-hand limit, the right-hand limit and the value equal to each other."))


@F_.kind("figure", 2, [
    (-2, 3, [(ln_(1, 6), -6, -2), (ln_(1, 1), -2, 3), (ln_(-1, 5), 3, 6)], 5, 7),
    (-3, 1, [(lambda t: -2, -6, -3), (ln_(-1, 0), -3, 1), (ln_(1, 1), 1, 6)], -5, -8),
    (-1, 2, [(ln_(-1, -4), -6, -1), (ln_(2, 0), -1, 2), (ln_(-1, 1), 2, 6)], -1, 4)])
def _(p, q, parts, c, d):
    v = [at(parts, p, "-"), at(parts, p), at(parts, q, "-"), at(parts, q)]
    assert v[1] + c == v[0] and v[3] + d == v[2] + c
    sh = lambda f, k: f if k == 0 else f"{f} {'+' if k > 0 else '-'} {abs(k)}"
    return P(f"Зурагт $f$ функцийн графикийг харуулав. $f$-ийн $x < {p}$ хэсгийг хэвээр үлдээж, ${p} \\le x < {q}$ хэсгийн утга бүр дээр $c$, $x \\ge {q}$ хэсгийн утга бүр дээр $d$ нэмэхэд бүх цэг дээр тасралтгүй функц гарчээ. Хариуг $(c,\\ d)$ хосоор бичээрэй.",
             f"The figure shows the graph of $f$. The part of $f$ with $x < {p}$ is left as it is, $c$ is added to every value with ${p} \\le x < {q}$ and $d$ to every value with $x \\ge {q}$. The new function is continuous everywhere. Write the answer as a pair $(c,\\ d)$.",
             pr(c, d), [w(pr(c, d - c), "middle-forgotten", f"Дунд хэсэг $c$-ээр шилжсэн тул баруун хэсэг шинэ өндөрт нь таарах ёстой.", f"The middle part has moved by $c$, so the right part must meet its new height."),
                        w(pr(-c, -d), "sign", f"Тэмдгээ шалгаарай. $x = {p}$ дээр дунд хэсгийн өндөрт хэдийг нэмбэл зүүн хэсэгтэй таарах вэ?", f"Check the signs. What must be added to the height of the middle part at $x = {p}$ to meet the left part?"),
                        w(pr(d, c), "swapped", "Хос дахь тоонуудын байр солигджээ. Эхэнд нь $c$-г бичнэ.", "The numbers in the pair changed places. Write $c$ first.")],
             (f"$x = {p}$ дээр: ${rat(v[1])} + c = {rat(v[0])}$, $c = {c}$. $x = {q}$ дээр: ${rat(v[3])} + d = {sh(rat(v[2]), c)}$, $d = {d}$.", f"At $x = {p}$: ${rat(v[1])} + c = {rat(v[0])}$, $c = {c}$. At $x = {q}$: ${rat(v[3])} + d = {sh(rat(v[2]), c)}$, $d = {d}$."),
             (f"Эхлээд $x = {p}$ дээрх, дараа нь $x = {q}$ дээрх үсрэлтийг арилгаарай.", f"First remove the jump at $x = {p}$, then the one at $x = {q}$."), [f"Eq({v[1]} + ({c}), {v[0]})", f"Eq({v[3]} + ({d}), {v[2]} + ({c}))"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=[(p, float(v[1])), (q, float(v[3]))], open=[(p, float(v[0])), (q, float(v[2]))]))


@F_.kind("figure", 2, [("x**2/2-3", "x/2", (-2, 3)), ("4-x**2/2", "-x", (-2, 4)), ("x**2-4", "2-x", (-3, 2))])
def _(f, g, sol):
    fe, ge = sp.sympify(f), sp.sympify(g)
    assert tuple(sorted(sp.solve(fe - ge, x))) == sol
    h = [Q(fe.subs(x, s)) for s in sol]
    ff, gg = sp.lambdify(x, fe, "math"), sp.lambdify(x, ge, "math")
    return P("Зурагт $f$ (улбар шар) ба $g$ (цэнхэр) функцийн графикийг харуулав. $h(x) = f(x)$ ($x \\le c$ үед), $h(x) = g(x)$ ($x > c$ үед) гэж тодорхойлъё. $h$ бүх цэг дээр тасралтгүй байх $c$-ийн бүх утгыг олоорой.",
             "The figure shows the graphs of $f$ (orange) and $g$ (blue). Define $h(x) = f(x)$ for $x \\le c$ and $h(x) = g(x)$ for $x > c$. Find all values of $c$ for which $h$ is continuous everywhere.",
             xs(*sol, name="c"), [w(xs(*h, name="c"), "height-for-x", "Эдгээр нь огтлолцлын өндөр. $c$ бол $x$ тэнхлэг дээрх тоо.", "Those are the heights of the meeting points. The number $c$ lies on the $x$-axis."),
                                  w(xs(sol[1], name="c"), "one-missing", f"$c = {sol[1]}$ тохирно, гэвч зүүн талд бас нэг огтлолцол бий.", f"$c = {sol[1]}$ works, but there is another meeting point to the left."),
                                  w(xs(sol[0], name="c"), "one-missing", f"$c = {sol[0]}$ тохирно, гэвч баруун талд бас нэг огтлолцол бий.", f"$c = {sol[0]}$ works, but there is another meeting point to the right.")],
             (f"$c$ дээр $h$-ийн зүүн талын хязгаар $f(c)$, баруун талынх $g(c)$. $f(c) = g(c)$ байх цэгүүд: {xs(*sol, name='c')}.", f"At $c$ the left-hand limit of $h$ is $f(c)$ and the right-hand limit is $g(c)$. The points with $f(c) = g(c)$ are {xs(*sol, name='c')}."),
             ("$x = c$ дээр хоёр график ямар байрлалтай байвал үсрэлт гарахгүй вэ?", "How must the two graphs lie at $x = c$ for there to be no jump?"), [f"Eq(({f}).subs(x, {s}), ({g}).subs(x, {s}))" for s in sol],
             fig=plane(x=G, y=G, **two(curve(ff, G, G), curve(gg, G, G))))


@F_.kind("reverse", 3, [
    (2, "(x - 2)f(x) = \\sqrt{x + 7} - 3", "(sqrt(x+7)-3)/(x-2)", "x \\ge -7", Q(1, 6), "\\frac{1}{\\sqrt{x + 7} + 3}", [(Q(1, 3), "arith", ("$\\sqrt{9} + 3 = 6$, $3$ биш.", "$\\sqrt{9} + 3 = 6$, not $3$.")), (Q(6), "upside-down", ("Бутархай урвуугаар бичигджээ. $x - 2$ хүртвэрээс хураагдаж, язгуур хуваарьт үлдэнэ.", "The fraction is upside down. $x - 2$ cancels and the root stays in the denominator."))]),
    (-1, "(x + 1)f(x) = x^3 + 1", "(x**3+1)/(x+1)", None, Q(3), "x^2 - x + 1", [(Q(1), "sign", ("$x^3 + 1 = (x + 1)(x^2 - x + 1)$. Дунд гишүүний тэмдгийг шалгаарай.", "$x^3 + 1 = (x + 1)(x^2 - x + 1)$. Check the sign of the middle term.")), (Q(2), "term-lost", ("$x^2 - x + 1$-д $x = -1$ гэж орлуулахад гурван гишүүн бүгд $1$ гарна.", "Putting $x = -1$ into $x^2 - x + 1$ makes each of the three terms $1$."))]),
    (0, "xf(x) = (x + 2)^3 - 8", "((x+2)**3-8)/x", None, Q(12), "x^2 + 6x + 12", [(Q(8), "arith", ("$(x + 2)^3 = x^3 + 6x^2 + 12x + 8$. $f(0)$ нь $x$-ийн коэффициент болно.", "$(x + 2)^3 = x^3 + 6x^2 + 12x + 8$. The value $f(0)$ is the coefficient of $x$.")), (Q(6), "wrong-term", ("Энэ бол $x^2$-ийн коэффициент. $x$-д хуваасны дараа $x = 0$ гэж орлуулаарай.", "That is the coefficient of $x^2$. Divide by $x$ and then put $x = 0$."))])])
def _(a, eq, e, dom, L, simp, ws):
    d = (f"${dom}$ байх бүх $x$-ийн хувьд", f"for all $x$ with ${dom}$") if dom else ("бүх $x$-ийн хувьд", "for all $x$")
    return P(f"$f$ функц тасралтгүй бөгөөд {d[0]} ${eq}$. $f({a})$ утгыг олоорой.", f"The function $f$ is continuous and ${eq}$ {d[1]}. Find $f({a})$.",
             n(L), [w("$0$", "substituted", f"$x = {a}$ гэж орлуулахад $0 \\cdot f({a}) = 0$ гарна. Энэ нь $f({a})$-ийн тухай юу ч хэлэхгүй.", f"Putting $x = {a}$ into the equation gives $0 \\cdot f({a}) = 0$. That says nothing about $f({a})$.")] + [w(n(v), t, *fb) for v, t, fb in ws],
             (f"$x \\ne {a}$ үед $f(x) = {simp}$. Тасралтгүй тул $f({a}) = {lm(a, 'f(x)')} = {rat(L)}$.", f"For $x \\ne {a}$ we have $f(x) = {simp}$. By continuity $f({a}) = {lm(a, 'f(x)')} = {rat(L)}$."),
             (f"$x \\ne {a}$ үед $f(x)$ хэдтэй тэнцүү вэ? Тасралтгүй чанар $f({a})$-г юутай холбох вэ?", f"What is $f(x)$ for $x \\ne {a}$? What does continuity say about $f({a})$?"), [cl(a, e, L)])


@F_.kind("explain", 3, [0, 1, 2])
def _(i):
    st, q, ans, ws, why, hint = [
        (("$f$ функц бүх тоон дээр тасралтгүй бөгөөд утга нь үргэлж бүхэл тоо. $f(3) = 7$.", "The function $f$ is continuous for all numbers and its values are always integers. $f(3) = 7$."), 50, 7,
         [("$50$", "x-for-y", ("Утга $x$-тэй хамт өсөх шаардлагагүй. $7$-гоос өөр бүхэл тоонд хүрэхийн тулд завсрын утгыг дайрна.", "The value need not grow with $x$. To get from $7$ to another integer, $f$ would have to pass through the values in between.")),
          ("$54$", "line", ("$f(x) = x + 4$ нь $x = 3.5$ үед бүхэл биш утгатай.", "$f(x) = x + 4$ has a value that is not an integer at $x = 3.5$.")), ("$0$", "guess", ("$7$-гоос $0$ хүртэл тасралтгүй явбал бүхэл биш утгуудыг дайрна.", "Going continuously from $7$ to $0$ would pass through values that are not integers."))],
         ("$f$ өөр бүхэл тоон утга авсан бол завсрын утгын теоремоор $7$ ба тэр тооны хоорондох бүхэл биш утгыг ч авна. Тиймээс $f(x) = 7$.", "If $f$ took another integer value, then by the Intermediate Value Theorem it would also take values between $7$ and that integer. So $f(x) = 7$."),
         ("$f$ нь $7$-гоос $8$ руу очихын тулд ямар утгуудыг дайрах вэ?", "What values must $f$ pass through to get from $7$ to $8$?")),
        (("$f$ функц бүх тоон дээр тасралтгүй бөгөөд бүх $x$-ийн хувьд $(f(x))^2 = 9$. $f(0) = -3$.", "The function $f$ is continuous for all numbers and $(f(x))^2 = 9$ for all $x$. $f(0) = -3$."), 10, -3,
         [("$3$", "other-value", ("$-3$-аас $3$ руу тасралтгүй очвол $0$ утгыг дайрна. Гэтэл $0^2 \\ne 9$.", "Going continuously from $-3$ to $3$ would pass through $0$, but $0^2 \\ne 9$.")), ("$0$", "between", ("$0^2 = 0$, $9$ биш.", "$0^2 = 0$, not $9$.")), ("$9$", "square", ("$9$ бол $f(x)$-ийн квадрат.", "$9$ is the square of $f(x)$."))],
         ("$f(x)$ зөвхөн $3$ эсвэл $-3$ байж болно. $f$ нь $3$ утга авбал завсрын утгын теоремоор $0$ утгыг ч авна, энэ боломжгүй. Тиймээс $f(10) = -3$.", "$f(x)$ can only be $3$ or $-3$. If $f$ took the value $3$, by the Intermediate Value Theorem it would also take the value $0$, which is impossible. So $f(10) = -3$."),
         ("$f(x)$ ямар хоёр утга авч болох вэ? Нэгээс нөгөө рүү шилжиж чадах уу?", "What two values can $f(x)$ have? Can it change from one to the other?")),
        (("$f$ функц бүх тоон дээр тасралтгүй бөгөөд бүх $x$-ийн хувьд $(f(x) - 2)(f(x) - 6) = 0$. $f(4) = 6$.", "The function $f$ is continuous for all numbers and $(f(x) - 2)(f(x) - 6) = 0$ for all $x$. $f(4) = 6$."), -4, 6,
         [("$2$", "other-value", ("$6$-гаас $2$ руу тасралтгүй очвол $4$ утгыг дайрна. Гэтэл $(4 - 2)(4 - 6) \\ne 0$.", "Going continuously from $6$ to $2$ would pass through $4$, but $(4 - 2)(4 - 6) \\ne 0$.")), ("$4$", "between", ("$(4 - 2)(4 - 6) = -4$, $0$ биш.", "$(4 - 2)(4 - 6) = -4$, not $0$.")), ("$-6$", "odd", ("$f$ сондгой функц гэж өгөөгүй. $(-6 - 2)(-6 - 6) \\ne 0$.", "Nothing says that $f$ is odd, and $(-6 - 2)(-6 - 6) \\ne 0$."))],
         ("$f(x)$ зөвхөн $2$ эсвэл $6$ байж болно. $f$ нь $2$ утга авбал завсрын утгын теоремоор $4$ утгыг ч авна, энэ боломжгүй. Тиймээс $f(-4) = 6$.", "$f(x)$ can only be $2$ or $6$. If $f$ took the value $2$, by the Intermediate Value Theorem it would also take the value $4$, which is impossible. So $f(-4) = 6$."),
         ("$f(x)$ ямар хоёр утга авч болох вэ? Нэгээс нөгөө рүү шилжиж чадах уу?", "What two values can $f(x)$ have? Can it change from one to the other?"))][i]
    return P(f"{st[0]} $f({q})$ утгыг олоорой.", f"{st[1]} Find $f({q})$.", n(ans), [w(t, g, *fb) for t, g, fb in ws], why, hint, None)


@F_.kind("explain", 2, [
    ("s", ("$f$ ба $g$ хоёулаа $x = 2$ дээр тасралттай бол $f + g$ нийлбэр $x = 2$ дээр тасралттай.", "If $f$ and $g$ are both discontinuous at $x = 2$, then the sum $f + g$ is discontinuous at $x = 2$."),
     ("$f$ нь $x = 2$ дээр үсэрдэг гэе. $g = -f$ бол нийлбэр нь $0$, тасралтгүй. $g = f$ бол нийлбэр нь $2f$, тасралттай.", "Let $f$ jump at $x = 2$. With $g = -f$ the sum is $0$, which is continuous. With $g = f$ the sum is $2f$, which is discontinuous."),
     {"a": ("$g = -f$ гэж аваарай. Нийлбэр нь юу болох вэ?", "Take $g = -f$. What is the sum?"), "n": ("$g = f$ гэж аваарай. Нийлбэр нь $2f$ болно.", "Take $g = f$. The sum is $2f$.")}, ("Хоёр үсрэлт нэгнийгээ нөхөж чадах уу?", "Can two jumps make up for each other?")),
    ("a", ("$f$ нь $x = 2$ дээр тасралтгүй, $g$ нь $x = 2$ дээр тасралттай бол $f + g$ нийлбэр $x = 2$ дээр тасралттай.", "If $f$ is continuous at $x = 2$ and $g$ is discontinuous at $x = 2$, then the sum $f + g$ is discontinuous at $x = 2$."),
     ("$h = f + g$ тасралтгүй байсан гэвэл $g = h - f$ нь хоёр тасралтгүй функцийн ялгавар болж, тасралтгүй болно. Зөрчил.", "If $h = f + g$ were continuous, then $g = h - f$ would be a difference of two continuous functions and so continuous. That is a contradiction."),
     {"s": ("$g = (f + g) - f$ гэж бичээрэй. $f + g$ тасралтгүй байж чадах уу?", "Write $g = (f + g) - f$. Could $f + g$ be continuous?"), "n": ("$f(x) = 0$ гэж аваарай. Нийлбэр нь $g$ болно.", "Take $f(x) = 0$. The sum is $g$.")}, ("$g$-г нийлбэр ба $f$-ээр илэрхийлээрэй.", "Write $g$ in terms of the sum and $f$.")),
    ("n", ("$f$ нь $x = 2$ дээр тасралтгүй, $\\displaystyle\\lim_{x \\to 2} f(x) = 5$ бол $f(2) = 4$.", "If $f$ is continuous at $x = 2$ and $\\displaystyle\\lim_{x \\to 2} f(x) = 5$, then $f(2) = 4$."),
     ("Тасралтгүй бол $f(2) = \\displaystyle\\lim_{x \\to 2} f(x) = 5$. Утга нь $4$ байж болохгүй.", "Continuity means $f(2) = \\displaystyle\\lim_{x \\to 2} f(x) = 5$. The value cannot be $4$."),
     {"s": ("Хязгаар ба утга өөр байж болно, гэвч зөвхөн тасралттай функцэд. Энд $f$ тасралтгүй.", "The limit and the value can differ, but only for a function that is discontinuous. Here $f$ is continuous."), "a": ("Тасралтгүй байх нөхцөлд хязгаар ба утга хоёр ямар холбоотой вэ?", "How are the limit and the value related when a function is continuous?")}, ("$a$ дээр тасралтгүй байх тодорхойлолтыг бичээрэй.", "Write down the condition for being continuous at $a$."))])
def _(r, c, why, fb, hint):
    return often(r, c, why, fb, hint, None)


@F_.kind("modelling", 2, [0, 1, 2])
def _(i):
    mn, en, ans, ws, why, chk = [
        ("Цахилгааны төлбөр $x$ кВт·ц хэрэглээнд: $x \\le 150$ үед $140x$ төгрөг, $x > 150$ үед $180x - b$ төгрөг. Төлбөр $x$-ээс тасралтгүй хамаарна. $b$-г олоорой.", "The electricity bill for $x$ kWh is $140x$ tugriks for $x \\le 150$ and $180x - b$ tugriks for $x > 150$. The bill is a continuous function of $x$. Find $b$.", 6000,
         [("$0$", "no-shift", ("$b = 0$ бол $x = 150$ дээр $21000$ төгрөгөөс $27000$ руу үсэрнэ.", "With $b = 0$ the bill jumps from $21000$ to $27000$ tugriks at $x = 150$.")), ("$21000$", "one-side", ("Энэ бол $150$ кВт·ц-ийн төлбөр. Хоёр томьёоны утгыг тэнцүүлээрэй.", "That is the bill for $150$ kWh. Set the values of the two formulas equal.")), ("$40$", "rates", ("Энэ бол хоёр үнийн ялгавар. Түүнийг $150$-иар үржүүлнэ.", "That is the difference of the two prices. Multiply it by $150$."))],
         ("$x = 150$ дээр $140 \\cdot 150 = 180 \\cdot 150 - b$ байх ёстой. $b = 27000 - 21000 = 6000$.", "At $x = 150$ we need $140 \\cdot 150 = 180 \\cdot 150 - b$. So $b = 27000 - 21000 = 6000$."), "Eq(140*150, 180*150 - 6000)"),
        ("Таксины үнэ $x$ км замд: $x \\le 3$ үед $4500$ төгрөг, $x > 3$ үед $1200x + b$ төгрөг. Үнэ $x$-ээс тасралтгүй хамаарна. $b$-г олоорой.", "The price of a taxi ride of $x$ km is $4500$ tugriks for $x \\le 3$ and $1200x + b$ tugriks for $x > 3$. The price is a continuous function of $x$. Find $b$.", 900,
         [("$4500$", "one-side", ("$b = 4500$ бол $x = 3$ дээр үнэ $4500$ төгрөгөөс $8100$ руу үсэрнэ.", "With $b = 4500$ the price jumps from $4500$ to $8100$ tugriks at $x = 3$.")), ("$3300$", "one-km", ("$1200$-г зөвхөн нэг удаа хассан. Зай нь $3$ км.", "$1200$ was subtracted only once. The distance is $3$ km.")), ("$-900$", "sign", ("$3600 + b = 4500$ тэгшитгэлийн тэмдгийг шалгаарай.", "Check the sign in $3600 + b = 4500$."))],
         ("$x = 3$ дээр $1200 \\cdot 3 + b = 4500$ байх ёстой. $b = 4500 - 3600 = 900$.", "At $x = 3$ we need $1200 \\cdot 3 + b = 4500$. So $b = 4500 - 3600 = 900$."), "Eq(1200*3 + 900, 4500)"),
        ("Усны төлбөр $x$ м³ хэрэглээнд: $x \\le a$ үед $1500x$ төгрөг, $x > a$ үед $2100x - 7200$ төгрөг. Төлбөр $x$-ээс тасралтгүй хамаарна. $a$-г олоорой.", "The water bill for $x$ m³ is $1500x$ tugriks for $x \\le a$ and $2100x - 7200$ tugriks for $x > a$. The bill is a continuous function of $x$. Find $a$.", 12,
         [("$2$", "rates-added", ("$7200$-г $1500 + 2100$-д хуваажээ. Тэгшитгэлд $x$-тэй гишүүдийн ялгавар гарна.", "$7200$ was divided by $1500 + 2100$. The equation has the difference of the terms with $x$.")), ("$600$", "rates", ("Энэ бол хоёр үнийн ялгавар. $7200$-г түүнд хуваах үлдсэн.", "That is the difference of the two prices. You still have to divide $7200$ by it.")), ("$4.8$", "one-side", ("$7200 : 1500 = 4.8$. Хоёр томьёоны утгыг тэнцүүлээрэй.", "$7200 : 1500 = 4.8$. Set the values of the two formulas equal."))],
         ("$x = a$ дээр $1500a = 2100a - 7200$ байх ёстой. $600a = 7200$, $a = 12$.", "At $x = a$ we need $1500a = 2100a - 7200$. So $600a = 7200$ and $a = 12$."), "Eq(1500*12, 2100*12 - 7200)")][i]
    return P(mn, en, n(ans), [w(t, g, *fb) for t, g, fb in ws], why, ("Томьёо солигдох цэг дээр хоёр томьёоны утга тэнцүү байх ёстой.", "Where the formula changes, both formulas must give the same value."), [chk])


@F_.kind("figure", 3, [
    (2, [(ln_(1, 2), -6, 2), (ln_(-1, 0), 2, 6)], "x^2 + kx - 6", lambda k: x**2 + k * x - 6, 1, Q(3, 2)),
    (-1, [(ln_(1, -2), -6, -1), (ln_(-1, 3), -1, 6)], "x^2 + kx + 4", lambda k: x**2 + k * x + 4, 5, Q(4)),
    (3, [(ln_(0.5, 0.5), -6, 3), (ln_(1, -6), 3, 6)], "kx^2 - x - 15", lambda k: k * x**2 - x - 15, 2, Q(19, 9))])
def _(p, parts, poly, f, k, one):
    L, R_ = at(parts, p, "-"), at(parts, p)
    val = lambda q: f(q).subs(x, p)
    assert val(k) == 0 and val(one) == 1 and L != R_
    return P(f"Зурагт $f$ функцийн графикийг харуулав. $g(x) = ({poly}) \\cdot f(x)$ функц $x = {p}$ дээр тасралтгүй байх $k$-г олоорой.", f"The figure shows the graph of $f$. Find the $k$ for which the function $g(x) = ({poly}) \\cdot f(x)$ is continuous at $x = {p}$.",
             n(k), [w(n(-k), "sign", f"$k = {-k}$ үед олон гишүүнтийн $x = {p}$ дээрх утга ${rat(val(-k))}$, үсрэлт арилахгүй.", f"With $k = {-k}$ the polynomial equals ${rat(val(-k))}$ at $x = {p}$, and the jump stays."),
                    w("$0$", "term-dropped", f"$k = 0$ үед олон гишүүнтийн $x = {p}$ дээрх утга ${rat(val(0))}$, үсрэлт арилахгүй.", f"With $k = 0$ the polynomial equals ${rat(val(0))}$ at $x = {p}$, and the jump stays."),
                    w(n(one), "equals-one", f"Тэгвэл олон гишүүнт $x = {p}$ дээр $1$ болж, $f$-ийн үсрэлт хэвээр үлдэнэ.", f"The polynomial is then $1$ at $x = {p}$, and the jump of $f$ stays as it is.")],
             (f"$x = {p}$ дээр $f$-ийн нэг талын хязгаарууд ${rat(L)}$ ба ${rat(R_)}$. Олон гишүүнтийн утга $m$ гэвэл ${rat(L)}m = {rat(R_)}m$ байх ёстой, тэгэхээр $m = 0$. Эндээс $k = {k}$.", f"At $x = {p}$ the one-sided limits of $f$ are ${rat(L)}$ and ${rat(R_)}$. If the value of the polynomial is $m$, we need ${rat(L)}m = {rat(R_)}m$, so $m = 0$. This gives $k = {k}$."),
             (f"Хоёр өөр тоог ижил $m$-ээр үржүүлэхэд тэнцүү гарвал $m$ хэд вэ?", "If two different numbers become equal when both are multiplied by the same $m$, what is $m$?"), [f"Eq(({f(k)}).subs(x, {p}), 0)", f"Ne({S(L)}, {S(R_)})"],
             fig=plane(x=G, y=G, paths=pieces(parts, G), points=[(p, float(R_))], open=[(p, float(L))]))


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Завсрын утгын теорем", "The Intermediate Value Theorem"),
          ("Тасралтгүй функц хоёр утгынхаа хоорондох бүх утгыг авна. Теорем шийд байгааг л хэлнэ, хэд байгааг нь хэлэхгүй.", "A continuous function takes every value between two of its values. The theorem says that a solution exists, not how many there are."),
          ("Тасралтгүй байдал ба тэмдгийн солилтоос тэгшитгэлийн шийдийн тухай дүгнэлт хийх.", "Draw conclusions about solutions of equations from continuity and changes of sign."),
          ("Ялгаврын функц байгуулж, тэмдэг нь хаана солигдож байгааг хараарай.", "Form the difference of the two functions and see where its sign changes."))


@G_.kind("figure", 2, [
    ((0, 1, 2, 3, 4), (1, 5, 6, 2, 3), (3, 2, 4, 5, 8), 2, 1, 4), ((1, 2, 3, 4, 5), (2, 6, 1, 3, 7), (5, 4, 3, 6, 4), 3, 2, 4), ((0, 2, 4, 6, 8), (5, 4, 1, 0, 6), (2, 4, 3, 5, 1), 2, 1, 3)])
def _(X, f, g, ans, less, more):
    d = [a - b for a, b in zip(f, g)]
    eq = [t for t, v in zip(X, d) if v == 0]
    ch = [(X[i], X[i + 1]) for i in range(len(X) - 1) if d[i] * d[i + 1] < 0]
    assert len(eq) + len(ch) == ans
    T = table(["$x$"] + [f"${v}$" for v in X], [["$f(x)$"] + [f"${v}$" for v in f], ["$g(x)$"] + [f"${v}$" for v in g]])
    sg_ = ",\\ ".join(map(str, d))
    iv = lambda s: ", ".join(f"${a} < x < {b}$" for a, b in ch) + (f" {s} $x = {eq[0]}$" if eq else "")
    return P(f"$f$ ба $g$ тасралтгүй функцийн зарим утгыг хүснэгтэд өгөв. $f(x) = g(x)$ тэгшитгэл ${X[0]} \\le x \\le {X[-1]}$ үед дор хаяж хэдэн шийдтэй вэ?{T}", f"The table gives some values of the continuous functions $f$ and $g$. At least how many solutions must the equation $f(x) = g(x)$ have for ${X[0]} \\le x \\le {X[-1]}$?{T}",
             n(ans), [w("$0$", "table-only", *((f"Хүснэгтэд тэнцүү утга алга, гэвч завсрын цэгүүдэд огтлолцол заавал байна.", "The table shows no equal values, but between its points the graphs must meet.") if not eq else (f"$x = {eq[0]}$ дээр хоёр функц тэнцүү байгааг хараарай.", f"Look at $x = {eq[0]}$, where the two functions are equal."))),
                      w(n(less), "one-missing", "Ялгаврын тэмдэг бас нэг газар солигдоно, эсвэл ялгавар нь $0$ болно. Бүх баганыг шалгаарай.", "The difference changes its sign, or is $0$, in one more place. Check every column."),
                      w(n(more), "counted-too-many", "Зарим хөрш багануудад ялгаврын тэмдэг солигдоогүй, эсвэл нэг шийдийг хоёр удаа тоолжээ.", "Between some neighbouring columns the sign of the difference does not change, or one solution was counted twice.")],
             (f"$f(x) - g(x)$ ялгаврын утгууд: ${sg_}$. Шийд заавал байх газрууд: {iv('ба')}. Нийт дор хаяж ${ans}$.", f"The values of the difference $f(x) - g(x)$ are ${sg_}$. There must be a solution in each of these places: {iv('and')}. Altogether at least ${ans}$."),
             ("$f(x) - g(x)$ ялгаврын мөр нэмж бичээрэй.", "Add a row for the difference $f(x) - g(x)$."), [f"Eq({a}-{b}, {c})" for a, b, c in zip(f, g, d)])


@G_.kind("explain", 2, [
    ("a", ("Дорж бямба гарагт $8$ цагт хөдөлж, нэг жимээр ууланд гараад $12$ цагт оргилд хүрэв. Ням гарагт $8$ цагт оргилоос хөдөлж, мөн жимээр бууж $12$ цагт эхний цэгтээ ирэв. Тэгвэл хоёр өдөр хоёуланд нь яг ижил цагт байсан газар жим дээр бий.", "On Saturday Dorj leaves at $8$ a.m., walks up a mountain path and reaches the top at $12$ noon. On Sunday he leaves the top at $8$ a.m. and is back at the start at $12$ noon by the same path. Then there is a place on the path where he was at exactly the same time on both days."),
     ("$t$ цагт эхлэлээс хэр зайтай байсныг $u(t)$ (бямба), $v(t)$ (ням) гэе. $u - v$ ялгавар $8$ цагт сөрөг, $12$ цагт эерэг, тасралтгүй. Тиймээс нэг агшинд $0$ болно.", "Let $u(t)$ (Saturday) and $v(t)$ (Sunday) be his distance from the start at time $t$. The difference $u - v$ is negative at $8$ a.m., positive at $12$ noon and continuous. So at some moment it is $0$."),
     {"s": ("Хурд нь ямар ч байсан хамаагүй. Хоёр өдрийн замыг нэг график дээр зураад үзээрэй.", "His speed does not matter. Draw both days in the same graph."), "n": ("Хоёр хүн нэг өдөр эсрэг зүгээс явсан гэж төсөөлөөрэй. Тэд уулзах уу?", "Imagine two people walking from opposite ends on the same day. Do they meet?")}, ("Хоёр өдрийн хөдөлгөөнийг нэг өдөр болсон мэт төсөөлөөрэй.", "Imagine that both walks happen on the same day.")),
    ("s", ("$f(1) = -2$, $f(3) = 5$ бол $f(x) = 0$ тэгшитгэл $1 < x < 3$ үед шийдтэй.", "If $f(1) = -2$ and $f(3) = 5$, then the equation $f(x) = 0$ has a solution with $1 < x < 3$."),
     ("$f$ тасралтгүй бол шийдтэй. Гэвч тасралтгүй гэж өгөөгүй: $x < 2$ үед $-2$, $x \\ge 2$ үед $5$ утгатай функц шийдгүй.", "If $f$ is continuous, there is a solution. But that is not given: a function equal to $-2$ for $x < 2$ and to $5$ for $x \\ge 2$ has none."),
     {"a": ("Теоремын нөхцөл бүгд өгөгдсөн үү? $f$ үсэрч болох уу?", "Are all the conditions of the theorem given? Could $f$ jump?"), "n": ("$(1,\\ -2)$ ба $(3,\\ 5)$ цэгийг холбосон шулууныг авч үзээрэй.", "Look at the straight line through $(1,\\ -2)$ and $(3,\\ 5)$.")}, ("Завсрын утгын теоремын нөхцөлийг санаарай.", "Remember the conditions of the Intermediate Value Theorem.")),
    ("n", ("$f$ бүх тоон дээр тасралтгүй, $f(x) = 0$ тэгшитгэл шийдгүй бол $f(1) < 0 < f(4)$.", "If $f$ is continuous for all numbers and the equation $f(x) = 0$ has no solution, then $f(1) < 0 < f(4)$."),
     ("$f(1) < 0 < f(4)$ байсан бол завсрын утгын теоремоор $1 < x < 4$ үед шийд гарах байсан. Тиймээс шийдгүй тасралтгүй функц нэг л тэмдэгтэй.", "If $f(1) < 0 < f(4)$, the Intermediate Value Theorem would give a solution with $1 < x < 4$. So a continuous function without a zero has only one sign."),
     {"s": ("Жишээ олоод үзээрэй. График $x$ тэнхлэгийг огтлохгүйгээр доороос дээш гарч чадах уу?", "Try to find an example. Can the graph get from below the $x$-axis to above it without meeting it?"), "a": ("$f(x) = 1$ функц нөхцөлийг хангана. $f(1) < 0$ үнэн үү?", "The function $f(x) = 1$ fits the conditions. Is $f(1) < 0$ true?")}, ("$f(1) < 0 < f(4)$ байсан гэж үзээд теоремыг хэрэглээрэй.", "Suppose that $f(1) < 0 < f(4)$ and use the theorem."))])
def _(r, c, why, fb, hint):
    return often(r, c, why, fb, hint, None, w(("зөвхөн хурд нь тогтмол бол", "only if his speed is constant"), "claim", "Хурд өөрчлөгдсөн ч зай нь тасралтгүй өөрчлөгдөнө. Хурдын тухай нөхцөл хэрэггүй.", "Even if the speed changes, the distance changes continuously. No condition on the speed is needed.") if r == "a" else None)


@G_.kind("reverse", 3, [
    ("x^3 + 2x - k", lambda t: t**3 + 2 * t, 1, 2), ("x^3 - 5x + k", lambda t: -(t**3 - 5 * t), 2, 3), ("2^x + x - k", lambda t: 2**t + t, 1, 3)])
def _(f, h, a, b):
    lo, hi = sorted((h(a), h(b)))
    plus = f.endswith("+ k")
    v = lambda t: f"{h(t)} - k" if not plus else (f"{-h(t)} + k")
    fa_, fb_ = v(a), v(b)
    other = w(f"${-hi} < k < {-lo}$", "sign", f"$k$-ийн тэмдгийг шалгаарай: $f({a}) = {fa_}$, $f({b}) = {fb_}$.", f"Check the sign of $k$: $f({a}) = {fa_}$, $f({b}) = {fb_}$.")
    return P(f"$f(x) = {f}$ функц ${a} \\le x \\le {b}$ үед өсдөг. $f(x) = 0$ тэгшитгэл ${a} < x < {b}$ үед шийдтэй байх $k$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The function $f(x) = {f}$ is increasing for ${a} \\le x \\le {b}$. For what values of $k$ does the equation $f(x) = 0$ have a solution with ${a} < x < {b}$? Write the answer as a double inequality.",
             f"${lo} < k < {hi}$", [w(f"${lo} \\le k \\le {hi}$", "ends-included", f"$k = {lo}$ эсвэл $k = {hi}$ үед шийд нь завсрын захын цэг болно. ${a} < x < {b}$ гэж асуусан.", f"With $k = {lo}$ or $k = {hi}$ the solution is an end point. The question asks for ${a} < x < {b}$."), other,
                                    w(f"${a} < k < {b}$", "x-for-k", "Энэ бол $x$-ийн завсар. $k$-ийн завсрыг асуусан.", "That is the interval for $x$. The question asks about $k$.")],
             (f"$f({a}) = {fa_}$, $f({b}) = {fb_}$. $f$ өсдөг, тасралтгүй тул $f({a}) < 0 < f({b})$ үед л шийдтэй. Эндээс ${lo} < k < {hi}$.", f"$f({a}) = {fa_}$ and $f({b}) = {fb_}$. Since $f$ is increasing and continuous, there is a solution exactly when $f({a}) < 0 < f({b})$. This gives ${lo} < k < {hi}$."),
             (f"$f({a})$ ба $f({b})$ ямар тэмдэгтэй байх ёстой вэ?", f"What signs must $f({a})$ and $f({b})$ have?"),
             [f"Eq({'-' if plus else ''}({f.replace(' - k', '').replace(' + k', '').replace('^', '**').replace('2x', '2*x').replace('5x', '5*x')}).subs(x, {t}), {h(t)})" for t in (a, b)])


@G_.kind("figure", 3, [((0, 3, 5), (2, -4, 1)), ((1, 2, 6), (-2, 6, 0)), ((-3, 0, 4), (7, -3, 4))])
def _(X, Y):
    ks = [k for k in range(-20, 21) if sum((min(Y[i], Y[i + 1]) < k < max(Y[i], Y[i + 1])) for i in (0, 1)) + sum(k == y for y in Y) >= 2]
    ans = len(ks)
    T = table(["$x$"] + [f"${v}$" for v in X], [["$f(x)$"] + [f"${v}$" for v in Y]])
    allk = max(Y) - min(Y) + 1
    return P(f"$f$ тасралтгүй функцийн гурван утгыг хүснэгтэд өгөв. Ийм утгатай ямар ч тасралтгүй функцийн хувьд $f(x) = k$ тэгшитгэл ${X[0]} \\le x \\le {X[2]}$ үед заавал дор хаяж хоёр шийдтэй байх бүхэл $k$ тоо хэчнээн байх вэ?{T}", f"The table gives three values of the continuous function $f$. For how many integers $k$ is it certain that the equation $f(x) = k$ has at least two solutions with ${X[0]} \\le x \\le {X[2]}$?{T}",
             n(ans), [w(n(ans - 1), "end-left-out", f"$k = {Y[2]}$ ч тохирно: $x = {X[2]}$ өөрөө нэг шийд, нөгөө нь ${X[0]} < x < {X[1]}$ үед байна.", f"$k = {Y[2]}$ works too: $x = {X[2]}$ is one solution and the other has ${X[0]} < x < {X[1]}$."),
                      w(n(ans + 1), "turning-value", f"$k = {Y[1]}$ үед заавал байх шийд нь зөвхөн $x = {X[1]}$.", f"For $k = {Y[1]}$ the only certain solution is $x = {X[1]}$."),
                      w(n(allk), "one-solution", f"Дор хаяж нэг шийдтэй байх $k$-г тоолжээ. Хоёр шийд хэрэгтэй.", f"The $k$ with at least one solution were counted. Two solutions are needed.")],
             (f"${X[0]} \\le x \\le {X[1]}$ ба ${X[1]} \\le x \\le {X[2]}$ хоёуланд нь шийд байхад ${min(ks)} \\le k \\le {max(ks)}$ байна. Ийм бүхэл тоо ${ans}$ ширхэг.", f"There is a solution both with ${X[0]} \\le x \\le {X[1]}$ and with ${X[1]} \\le x \\le {X[2]}$ for ${min(ks)} \\le k \\le {max(ks)}$. There are ${ans}$ such integers."),
             ("Хүснэгтийн гурван цэгийг дайрсан графикийг тоймлоод, хэвтээ шулуун зөөгөөрэй.", "Sketch a graph through the three points and move a horizontal line."), [f"Eq({max(ks)} - ({min(ks)}) + 1, {ans})", f"Eq(Min(Abs({Y[0]} - ({Y[1]})), Abs({Y[2]} - ({Y[1]}))), {ans})"])


JUMPS = [
    [("x^3 - x - 4", 1, 2, "1", "2", "x**3-x-4"), ("\\frac{1}{x - 2}", 1, 3, "1", "3", "1/(x-2)"), ("\\ln x - 1", 1, 3, "1", "3", "log(x)-1"), ("\\cos x", 0, 3.1416, "0", "\\pi", "cos(x)")],
    [("e^x - 2", 0, 1, "0", "1", "exp(x)-2"), ("\\sqrt{x} - 2", 1, 9, "1", "9", "sqrt(x)-2"), ("x^3 - 5", 1, 2, "1", "2", "x**3-5"), ("~x", 0.7854, 2.3562, "\\frac{\\pi}{4}", "\\frac{3\\pi}{4}", "tan(x)")],
    [("\\frac{x + 1}{x - 3}", 2, 4, "2", "4", "(x+1)/(x-3)"), ("\\frac{x - 3}{x + 1}", 2, 4, "2", "4", "(x-3)/(x+1)"), ("2^x - 3", 1, 2, "1", "2", "2**x-3"), ("\\sin x", 1.5708, 4.7124, "\\frac{\\pi}{2}", "\\frac{3\\pi}{2}", "sin(x)")]]


@G_.kind("find-the-mistake", 3, [(0, 2, "2", "x - 2"), (1, 4, "\\frac{\\pi}{2}", None), (2, 1, "3", "x - 3")])
def _(i, bad, at_, den):
    R = JUMPS[i]
    for j, (_f, a, b, _a, _b, e) in enumerate(R):
        g = sp.lambdify(x, sp.sympify(e), "math")
        assert g(a) * g(b) < 0
        m = max(abs(g(a + (b - a) * (k + 0.5) / 2000)) for k in range(2000))
        assert (m > 500) == (j + 1 == bad)
    T = lambda k: table([("дугаар", "number")[k], "$f(x)$", ("завсар", "interval")[k]], [[f"${j + 1}$", f"${r[0]}$", f"${r[3]} \\le x \\le {r[4]}$"] for j, r in enumerate(R)])
    ws = []
    for j in (1, 2, 3, 4):
        if j != bad:
            ws.append(w(n(j), "continuous-one", f"${R[j - 1][0]}$ өгсөн завсарт тасралтгүй. Тэмдэг нь солигдох тул заавал тэгтэй.", f"${R[j - 1][0]}$ is continuous on the given interval. Its sign changes, so it must have a zero."))
    return P(f"Сараа «завсрын хоёр захад тэмдэг нь өөр учраас функц энэ завсарт заавал тэгтэй» гэж дөрвөн удаа бичжээ. Дүгнэлт нь нэг мөрөнд буруу. Тэр мөрийн дугаарыг бичээрэй.{T(0)}", f"Saraa wrote four times: “the signs at the two ends are different, so the function has a zero in this interval”. In one row the conclusion is wrong. Write its number.{T(1)}",
             n(bad), ws, (f"${R[bad - 1][0]}$ функц $x = {at_}$ дээр хязгааргүй тасралттай. Завсрын утгын теоремын нөхцөл биелэхгүй бөгөөд функц энэ завсарт тэг утга авахгүй.", f"The function ${R[bad - 1][0]}$ has an infinite discontinuity at $x = {at_}$. The condition of the Intermediate Value Theorem is not met, and the function is never zero in this interval."),
             ("Теорем ямар функцэд хүчинтэй вэ? Мөр бүрд тэр нөхцөлийг шалгаарай.", "For what functions does the theorem hold? Check that condition in every row."), None)


@G_.kind("multi-step", 3, [0, 1, 2])
def _(i):
    mn, en, v, why = [
        ("$f$ тасралтгүй бөгөөд бүх $x$-ийн хувьд $f(x + 6) = f(x)$. $g(x) = f(x + 3) - f(x)$, $g(0) = 4$. $g(3)$ утгыг олоорой.", "The function $f$ is continuous and $f(x + 6) = f(x)$ for all $x$. $g(x) = f(x + 3) - f(x)$ and $g(0) = 4$. Find $g(3)$.", 4,
         ("$g(3) = f(6) - f(3) = f(0) - f(3) = -g(0) = -4$. Тэмдэг солигдсон тул $0 < x < 3$ үед $f(x + 3) = f(x)$ байх цэг заавал бий.", "$g(3) = f(6) - f(3) = f(0) - f(3) = -g(0) = -4$. The sign changes, so there must be a point with $0 < x < 3$ where $f(x + 3) = f(x)$.")),
        ("Уулын битүү тойрог замын урт $8$ км. Эхлэлээс $s$ км явсан цэгийн өндөр $h(s)$ м. $d(s) = h(s + 4) - h(s)$ бөгөөд $d(0) = -35$. $d(4)$ утгыг олоорой.", "A closed mountain trail is $8$ km long. After $s$ km from the start the height is $h(s)$ m. Let $d(s) = h(s + 4) - h(s)$, and $d(0) = -35$. Find $d(4)$.", -35,
         ("$h(8) = h(0)$ тул $d(4) = h(8) - h(4) = h(0) - h(4) = -d(0) = 35$. Тэмдэг солигдсон тул замын эсрэг талд орших, ижил өндөртэй хоёр цэг заавал бий.", "Since $h(8) = h(0)$, $d(4) = h(8) - h(4) = h(0) - h(4) = -d(0) = 35$. The sign changes, so there must be two opposite points of the trail at the same height.")),
        ("$f$ тасралтгүй бөгөөд бүх $x$-ийн хувьд $f(x + 10) = f(x)$. $g(x) = f(x) - f(x + 5)$, $g(2) = 7$. $g(7)$ утгыг олоорой.", "The function $f$ is continuous and $f(x + 10) = f(x)$ for all $x$. $g(x) = f(x) - f(x + 5)$ and $g(2) = 7$. Find $g(7)$.", 7,
         ("$g(7) = f(7) - f(12) = f(7) - f(2) = -g(2) = -7$. Тэмдэг солигдсон тул $2 < x < 7$ үед $f(x) = f(x + 5)$ байх цэг заавал бий.", "$g(7) = f(7) - f(12) = f(7) - f(2) = -g(2) = -7$. The sign changes, so there must be a point with $2 < x < 7$ where $f(x) = f(x + 5)$."))][i]
    chk = ["Eq(simplify((cos(pi*(x+6)/3) - cos(pi*(x+3)/3)) + (cos(pi*(x+3)/3) - cos(pi*x/3))), 0)", "Eq(simplify((sin(pi*(x+8)/4) - sin(pi*(x+4)/4)) + (sin(pi*(x+4)/4) - sin(pi*x/4))), 0)", "Eq(simplify((sin(pi*(x+5)/5) - sin(pi*(x+10)/5)) + (sin(pi*x/5) - sin(pi*(x+5)/5))), 0)"][i]
    return P(mn, en, n(-v), [w(n(v), "same-sign", *(("Замын хагасаар шилжихэд хасах үйлдлийн хоёр тоо байраа солино.", "Moving by half of the trail swaps the two numbers in the subtraction.") if i == 1 else ("Хагас үе шилжүүлэхэд хасах үйлдлийн хоёр тоо байраа солино.", "Moving by half a period swaps the two numbers in the subtraction."))), w("$0$", "zero-somewhere", "Ялгавар завсрын нэг цэг дээр $0$ болно, гэвч энэ цэг дээр биш.", "The difference is $0$ somewhere in between, but not at this point."),
                             w(("олох боломжгүй", "it cannot be found"), "not-enough", *(("Томьёо хэрэггүй. Тодорхойлолтод орлуулаад, зам битүү гэдгийг хэрэглээрэй.", "No formula is needed. Put the number into the definition and use that the trail is closed.") if i == 1 else ("Томьёо хэрэггүй. Тодорхойлолтод орлуулаад үечлэлийг хэрэглээрэй.", "No formula is needed. Put the number into the definition and use the period.")))], why,
             ("Асуусан утгыг тодорхойлолтоор нь бичээрэй. Зам битүү бол $h(8)$ ба $h(0)$ ямар холбоотой вэ?", "Write out the value with the definition. The trail is closed: how are $h(8)$ and $h(0)$ related?") if i == 1 else ("Асуусан утгыг тодорхойлолтоор нь бичээд, үеийг ашиглан хялбарчлаарай.", "Write out the value with the definition, then use the period to simplify."), [chk])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэг бодлогод хэд хэдэн санаа нийлнэ. Ямар мэдээлэл өгснийг эхлээд жагсаагаарай.", "Each problem brings several ideas together. First list what you are told."),
         ("Хязгаарын нөхцөлүүдийг алгебр, график, геометртэй холбож бодох.", "Combine conditions on limits with algebra, graphs and geometry."),
         ("Нөхцөл бүр ямар нэг тоог тогтооно. Нэг нэгээр нь ашиглаарай.", "Every condition fixes one number. Use them one at a time."))


@H.kind("reverse", 3, [(3, 1, 12, 2), (2, -1, -6, 3), (-2, 0, 6, 2)])
def _(A_, r, M, q):
    s = Q(r) - Q(M, A_)
    f = lambda s_: Q(A_) * (q - r) * (q - s_)
    fx = po(A_, -A_ * (r + s), A_ * r * s)
    fr = f"{A_}{fa(r)}{fa(s)}"
    den = po(1, -r)
    return P(f"$f$ нь олон гишүүнт. ${lm(OO, '\\frac{f(x)}{x^2}')} = {A_}$, ${lm(r, f'\\frac{{f(x)}}{{{den}}}')} = {M}$. $f({q})$ утгыг олоорой.", f"$f$ is a polynomial. ${lm(OO, '\\frac{f(x)}{x^2}')} = {A_}$ and ${lm(r, f'\\frac{{f(x)}}{{{den}}}')} = {M}$. Find $f({q})$.",
             n(f(s)), [w(n(f(-s)), "sign", f"Хоёр дахь тэгийн тэмдгийг шалгаарай. $x \\to {r}$ үед хязгаар ${M}$ гарах ёстой.", f"Check the sign of the second zero. The limit for $x \\to {r}$ must be ${M}$."),
                       w(n(f(Q(r) - M)), "coefficient-forgotten", f"Хоёр дахь хязгаарт ${A_}$ коэффициентийг орхижээ.", f"The coefficient ${A_}$ was left out in the second limit."),
                       w(n(A_ * q * q), "leading-only", f"Энэ бол зөвхөн ${A_}x^2$ гишүүний утга. Бусад гишүүнийг хоёр дахь хязгаараас олоорой.", f"That is the value of the term ${A_}x^2$ alone. Find the other terms from the second limit.")],
             (f"Эхний хязгаараас $f$ нь хоёрдугаар зэргийн олон гишүүнт, тэргүүлэх гишүүн нь ${A_}x^2$. Хоёр дахь хязгаар тоо тул $f({r}) = 0$, $f(x) = {A_}{fa(r)}(x - s)$. ${A_}({r} - s) = {M}$, $s = {rat(s)}$. $f({q}) = {rat(f(s))}$.", f"By the first limit $f$ is a quadratic with leading term ${A_}x^2$. The second limit is a number, so $f({r}) = 0$ and $f(x) = {A_}{fa(r)}(x - s)$. ${A_}({r} - s) = {M}$ gives $s = {rat(s)}$. So $f({q}) = {rat(f(s))}$."),
             (f"Эхний хязгаар зэрэг, тэргүүлэх коэффициентийг, хоёр дахь нь $f({r})$ утгыг тогтооно.", f"The first limit gives the degree and the leading coefficient, the second gives $f({r})$."),
             [cl("oo", f"({A_})*(x-({r}))*(x-({S(s)}))/x**2", A_), cl(r, f"({A_})*(x-({r}))*(x-({S(s)}))/(x-({r}))", M)])


@H.kind("reverse", 2, [(3, 2, -1, 4), (-2, -2, 5, 2), (4, 3, 2, 5)])
def _(a, c, L, q):
    b = -c * L
    f = lambda b_: Q(a * q + b_, q - c)
    den = po(1, -c)
    return P(f"$f(x) = \\frac{{ax + b}}{{x - c}}$. ${lm(OO, 'f(x)')} = {a}$, ${lm(0, 'f(x)')} = {L}$, $x = {c}$ нь босоо асимптот. $f({q})$ утгыг олоорой.", f"$f(x) = \\frac{{ax + b}}{{x - c}}$. ${lm(OO, 'f(x)')} = {a}$, ${lm(0, 'f(x)')} = {L}$, and $x = {c}$ is a vertical asymptote. Find $f({q})$.",
             n(f(b)), [w(n(f(-b)), "sign", f"$f(0) = \\frac{{b}}{{-c}}$. $b$-ийн тэмдгийг шалгаарай.", f"$f(0) = \\frac{{b}}{{-c}}$. Check the sign of $b$."),
                       w(n(f(L)), "b-is-limit", f"$b = {L}$ гэж авчээ. $x \\to 0$ үеийн хязгаар $\\frac{{b}}{{-c}}$ болно.", f"The number $b = {L}$ was used. The limit for $x \\to 0$ is $\\frac{{b}}{{-c}}$."),
                       w(n(f(0)), "b-forgotten", "$b$-г орхижээ. Түүнийг $x \\to 0$ үеийн хязгаараас олоорой.", "The $b$ was left out. Find it from the limit for $x \\to 0$.")],
             (f"$a = {a}$, $c = {c}$. $\\frac{{b}}{{{-c}}} = {L}$ тул $b = {b}$. $f(x) = \\frac{{{po(a, b)}}}{{{den}}}$, $f({q}) = {rat(f(b))}$.", f"$a = {a}$ and $c = {c}$. From $\\frac{{b}}{{{-c}}} = {L}$ we get $b = {b}$. So $f(x) = \\frac{{{po(a, b)}}}{{{den}}}$ and $f({q}) = {rat(f(b))}$."),
             ("Гурван нөхцөл $a$, $b$, $c$-г нэг нэгээр нь тогтооно.", "The three conditions fix $a$, $b$ and $c$ one at a time."), [cl("oo", f"({a}*x+({b}))/(x-({c}))", a), cl(0, f"({a}*x+({b}))/(x-({c}))", L), f"Eq((({a}*x+({b}))/(x-({c}))).subs(x, {q}), {S(f(b))})"])


@H.kind("figure", 3, [(2, 3, 8, "inf"), (4, 1, 6, "near"), (1, 4, 5, "area")])
def _(p, h, t0, k):
    y = lambda t: h * t / (t - p)
    base = (f"Зурагт $P{pt(p, h)}$ цэгийг дайрсан шулуун $x$ тэнхлэгийг $Q(t,\\ 0)$, $y$ тэнхлэгийг $R$ цэгт огтолно, $t > {p}$.", f"In the figure a line through $P{pt(p, h)}$ meets the $x$-axis at $Q(t,\\ 0)$ and the $y$-axis at $R$, where $t > {p}$.")
    ry = f"\\frac{{{h if h != 1 else ''}t}}{{t - {p}}}"
    form = (f"$R$ цэгийн өндөр ${ry}$.", f"The height of $R$ is ${ry}$.")
    e = f"{h}*x/(x-{p})"
    if k == "inf":
        near(lambda u: y(1 / u), 0, "+", h)
        q = ("$t \\to \\infty$ үед $R$ цэгийн $y$ координатын хязгаарыг олоорой.", "Find the limit of the $y$-coordinate of $R$ as $t \\to \\infty$.")
        ans, ws, why = n(h), [w(INF, "grows", "$Q$ холдох тусам шулуун хэвтээ байрлал руу ойртоно. $R$ дээш холдохгүй.", "As $Q$ moves away the line becomes nearly horizontal. $R$ does not move away upwards."), w("$0$", "x-axis", "Шулуун $P$-г үргэлж дайрна, тиймээс $x$ тэнхлэгтэй давхцахгүй.", "The line always passes through $P$, so it does not become the $x$-axis."), w(n(p), "wrong-coordinate", "Энэ бол $P$-ийн $x$ координат. Шулуун хэвтээ байрлал руу ойртоход ямар өндөр хадгалагдах вэ?", "That is the $x$-coordinate of $P$. What height is kept when the line becomes nearly horizontal?")], \
            (f"{form[0]} $t \\to \\infty$ үед ${h}$ рүү ойртоно. Шулуун $y = {h}$ хэвтээ шулуун руу ойртоно.", f"{form[1]} For $t \\to \\infty$ it goes to ${h}$. The line comes close to the horizontal line $y = {h}$.")
        chk = [cl("oo", e, h)]
    elif k == "near":
        assert y(p + 1e-6) > 1e5
        q = (f"$t \\to {p}^+$ үед $R$ цэгийн $y$ координат хаашаа тэмүүлэх вэ?", f"Where does the $y$-coordinate of $R$ go as $t \\to {p}^+$?")
        ans, ws, why = INF, [w(n(h), "wrong-end", f"Энэ бол $t \\to \\infty$ үеийн хязгаар. Энд $Q$ нь $P$-ийн яг доорх цэг рүү ойртоно.", f"That is the limit for $t \\to \\infty$. Here $Q$ comes close to the point right under $P$."), w("$0$", "wrong-way", "Шулуун босоо байрлал руу ойртоход $y$ тэнхлэгийг улам өндөрт огтолно.", "As the line becomes nearly vertical it meets the $y$-axis higher and higher."), w(NINF, "sign", f"$t > {p}$ үед ${ry}$ эерэг.", f"For $t > {p}$ the fraction ${ry}$ is positive.")], \
            (f"{form[0]} Хүртвэр ${p}$ рүү, хуваарь $0$ рүү эерэг талаас ойртоно. Өндөр хязгааргүй өснө.", f"{form[1]} The numerator goes to ${p}$ and the denominator to $0$ through positive numbers. The height grows without bound.")
        chk = [cl(p, e, "oo", "+")]
    else:
        near(lambda u: y(1 / u) / 2, 0, "+", Q(h, 2))
        q = ("$OQR$ гурвалжны талбайг $S(t)$ гэе. $\\displaystyle\\lim_{t \\to \\infty} \\frac{S(t)}{t}$ хязгаарыг олоорой.", "Let $S(t)$ be the area of the triangle $OQR$. Find $\\displaystyle\\lim_{t \\to \\infty} \\frac{S(t)}{t}$.")
        ans, ws, why = n(Q(h, 2)), [w(n(h), "half-forgotten", "Гурвалжны талбайн томьёоны $\\frac{1}{2}$-ийг орхижээ.", "The $\\frac{1}{2}$ in the area of a triangle was left out."), w(INF, "not-divided", "$S(t)$ хязгааргүй өснө, гэвч $t$-д хуваахад нэг тоо руу ойртоно.", "$S(t)$ grows without bound, but divided by $t$ it goes to one number."), w("$0$", "flat", "Гурвалжны өндөр $0$ рүү ойртохгүй, учир нь шулуун $P$-г дайрна.", "The height of the triangle does not go to $0$, because the line passes through $P$.")], \
            (f"{form[0]} $\\frac{{S(t)}}{{t}} = \\frac{{1}}{{2}} \\cdot {ry} \\to \\frac{{{h}}}{{2}} = {rat(Q(h, 2))}$.", f"{form[1]} $\\frac{{S(t)}}{{t}} = \\frac{{1}}{{2}} \\cdot {ry} \\to \\frac{{{h}}}{{2}} = {rat(Q(h, 2))}$.")
        chk = [cl("oo", f"({e})/2", Q(h, 2))]
    r0 = y(t0)
    return P(f"{base[0]} {q[0]}", f"{base[1]} {q[1]}", ans, ws, why, ("Төсөөтэй гурвалжнаар $R$ цэгийн өндрийг $t$-ээр илэрхийлээрэй.", "Use similar triangles to write the height of $R$ in terms of $t$."), chk,
             fig=plane(x=(-1, 9), y=(-1, 7), lines=[(-r0 / t0, r0)], points=[(p, h, "P"), (t0, 0, "Q"), (0, r0, "R")]))


@H.kind("explain", 3, [
    ("\\sin \\frac{\\pi}{x}", (1, 2, 3, 4), 0, "\\frac{2}{4n + 1}", "\\sin\\left(2\\pi n + \\frac{\\pi}{2}\\right)", 1, [-1, 0, 2], lambda t: math.sin(math.pi / t), lambda m: 2 / (4 * m + 1)),
    ("\\cos \\frac{2\\pi}{x}", (1, 2, 3, 4), 1, "\\frac{2}{2n + 1}", "\\cos(2\\pi n + \\pi)", -1, [1, 0, -2], lambda t: math.cos(2 * math.pi / t), lambda m: 2 / (2 * m + 1)),
    ("\\cos \\frac{\\pi}{x}", (2, 4, 6, 8), 1, "\\frac{2}{2n + 1}", "\\cos\\left(\\pi n + \\frac{\\pi}{2}\\right)", 0, [1, -1, None], lambda t: math.cos(math.pi / t), lambda m: 2 / (2 * m + 1))])
def _(f, xx, val, seq, inner, ans, wr, g, sq):
    assert all(abs(g(sq(m)) - ans) < 1e-9 for m in range(1, 9))
    assert all(abs(g(1 / d) - val) < 1e-9 for d in xx)
    T = table(["$x$"] + [f"${rat(Q(1, d))}$" for d in xx], [[f"${f}$"] + [f"${val}$"] * 4])
    nm = f.split()[0]
    fb = {val: (f"Энэ бол Доржийн цэгүүд дээрх утга. Шинэ цэгүүд дээр тусад нь тооцоолоорой.", "That is the value at Dorj's points. Work it out for the new points."),
          -ans if ans else -1: ("Өнцгийг $\\pi$-ээр илэрхийлж, тэмдгийг нь тригонометрийн тойргоор шалгаарай.", "Write the angle in terms of $\\pi$ and check the sign on the unit circle."),
          0: ("Өнцгийг $\\pi$-ээр илэрхийлээд тригонометрийн тойргоос утгыг нь уншаарай.", "Write the angle in terms of $\\pi$ and read the value from the unit circle."),
          2: ("Синусын утга $1$-ээс их байж болохгүй.", "A sine cannot be greater than $1$."), -2: ("Косинусын утга $-1$-ээс бага байж болохгүй.", "A cosine cannot be less than $-1$.")}
    ws = [w(n(v), "wrong-value", *fb[v]) if v is not None else w("$\\frac{1}{2}$", "wrong-value", "$n$ солигдоход өнцөг ямар цэгүүдээр эргэлдэхийг тригонометрийн тойрог дээр тэмдэглээрэй.", "Mark on the unit circle where the angle lies as $n$ changes.") for v in wr]
    lim_ = lm(0, f)
    return P(f"Дорж хүснэгтийн утгуудыг тооцоолоод ${lim_} = {val}$ гэж дүгнэжээ. Үүнийг шалгахын тулд $x = {seq}$ цэгүүдийг авъя ($n$ натурал тоо). Эдгээр цэг дээр ${f}$ хэдтэй тэнцүү вэ?{T}",
             f"Dorj works out the values in the table and concludes that ${lim_} = {val}$. To test this, take the points $x = {seq}$, where $n$ is a positive integer. What is ${f}$ equal to at these points?{T}",
             n(ans), ws, (f"${inner} = {ans}$. $x = {seq} \\to 0$ боловч утга нь үргэлж ${ans}$. Хоёр янзаар ойртоход ${val}$ ба ${ans}$ гарах тул хязгаар оршин байхгүй.", f"${inner} = {ans}$. Here $x = {seq} \\to 0$, but the value is always ${ans}$. Two ways of coming close give ${val}$ and ${ans}$, so the limit does not exist."),
             (f"$x = {seq}$ үед ${f[len(nm) + 1:]}$ хэдтэй тэнцүү вэ?", f"What is ${f[len(nm) + 1:]}$ when $x = {seq}$?"),
             [f"Eq({f.replace(nm, nm[1:] + '(', 1).replace('\\frac{\\pi}{x}', 'pi/x').replace('\\frac{2\\pi}{x}', '2*pi/x')}).subs(x, Rational(2, {q})), {ans})" for q in ((5, 9) if "4n" in seq else (3, 5))])


@H.kind("figure", 3, [0, 1, 2])
def _(i):
    if i == 0:
        f = lambda t: t / 2 + 0.5
        fig = plane(x=G, y=G, paths=curve(f, G, G), open=[(3, 2)])
        a, side, ans = "2", "", 3
        ws = [w("$2$", "not-swapped", "Энэ бол $\\displaystyle\\lim_{x \\to 3} f(x)$. $f^{-1}$-д өндөр ба $x$ байраа солино.", "That is $\\displaystyle\\lim_{x \\to 3} f(x)$. For $f^{-1}$ the height and $x$ change places."), w(DNE, "hole", "Цоорхой хязгаарт саад болохгүй. Ойролцоох цэгүүдийг хараарай.", "The hole does not stop the limit from existing. Look at the points nearby."), w("$\\frac{3}{2}$", "read-f", "Энэ бол $f(2)$. $f(x) = 2$ байх $x$-ийн ойролцоог хараарай.", "That is $f(2)$. Look near the $x$ for which $f(x) = 2$.")]
        why = ("$y$ нь $2$ рүү ойртоход график дээрх цэгийн $x$ нь $3$ руу ойртоно. $f(3)$ утга байхгүй ч хязгаар $3$.", "When $y$ goes to $2$, the $x$ of the point on the graph goes to $3$. There is no value $f(3)$, but the limit is $3$.")
        chk = ["Eq(limit(2*x - 1, x, 2), 3)", "Eq((x/2 + Rational(1,2)).subs(x, 3), 2)"]
        d = ("", "")
    elif i == 1:
        f = lambda t: 4 - 2 * 2 ** (-t / 2)
        fig = plane(x=G, y=G, paths=curve(f, G, G), lines=[(0, 4, None, True)])
        a, side, ans = "4", "-", OO
        ws = [w("$4$", "not-swapped", "Энэ бол $\\displaystyle\\lim_{x \\to \\infty} f(x)$. $f^{-1}$-д өндөр ба $x$ байраа солино.", "That is $\\displaystyle\\lim_{x \\to \\infty} f(x)$. For $f^{-1}$ the height and $x$ change places."), w(NINF, "wrong-way", "График баруун тийш явахдаа $4$ өндөрт ойртоно, зүүн тийш биш.", "The graph comes close to the height $4$ on its way to the right, not to the left."), w("$\\frac{7}{2}$", "read-f", "Энэ бол $f(4)$. $f(x)$ нь $4$-т ойртоход $x$ хаашаа явах вэ?", "That is $f(4)$. Where does $x$ go when $f(x)$ comes close to $4$?")]
        why = ("$y \\to 4^-$ болоход график дээрх цэг баруун тийш хязгааргүй холдоно. Хэвтээ асимптот $f^{-1}$-ийн босоо асимптот болно.", "When $y \\to 4^-$ the point on the graph moves to the right without bound. The horizontal asymptote becomes a vertical asymptote of $f^{-1}$.")
        chk = ["Eq(limit(-2*log((4-x)/2)/log(2), x, 4, '-'), oo)", "Eq(4 - 2*2**(-2), Rational(7,2))"]
        d = (" Тасархай шулуун нь асимптот.", " The dashed line is an asymptote.")
    else:
        f = lambda t: 2 * math.log(t + 2) if t > -2 else None
        fig = plane(x=G, y=G, paths=curve(f, (-1.9999, 6), G), verticals=[dict(x=-2, dashed=True)])
        a, side, ans = "-" + OO, "", -2
        ws = [w(NINF, "not-swapped", "Энэ бол $\\displaystyle\\lim_{x \\to -2^+} f(x)$. $f^{-1}$-д өндөр ба $x$ байраа солино.", "That is $\\displaystyle\\lim_{x \\to -2^+} f(x)$. For $f^{-1}$ the height and $x$ change places."), w("$-1$", "zero-read", "Энэ бол графикийн $x$ тэнхлэгийг огтлох цэг. График доошоо холдох төгсгөлийг хараарай.", "That is where the graph meets the $x$-axis. Look at the end where the graph goes down."), w(INF, "wrong-end", "Энэ нь $f$ дээшээ хязгааргүй өсөх төгсгөл. Энд өндөр $-\\infty$ рүү тэмүүлнэ.", "That is the end where $f$ grows upwards without bound. Here the height goes to $-\\infty$.")]
        why = ("Өндөр $-\\infty$ рүү тэмүүлэхэд график дээрх цэгийн $x$ нь $-2$ руу ойртоно. Босоо асимптот $f^{-1}$-ийн хэвтээ асимптот болно.", "When the height goes to $-\\infty$, the $x$ of the point on the graph goes to $-2$. The vertical asymptote becomes a horizontal asymptote of $f^{-1}$.")
        chk = ["Eq(limit(exp(x/2) - 2, x, -oo), -2)", "Eq(limit(2*log(x+2), x, -2, '+'), -oo)"]
        d = (" Тасархай шулуун нь асимптот.", " The dashed line is an asymptote.")
    e = lm(a, "f^{-1}(x)", side)
    return P(f"Зурагт өсөх $f$ функцийн графикийг харуулав.{d[0]} $f^{{-1}}$ нь $f$-ийн урвуу функц. ${e}$ хязгаарыг олоорой.", f"The figure shows the graph of an increasing function $f$.{d[1]} $f^{{-1}}$ is the inverse of $f$. Find ${e}$.",
             f"${ans}$", ws, why, ("Урвуу функцийн $x$-ийг $f$-ийн графикийн $y$ тэнхлэгээс уншина.", "The $x$ of the inverse function is read on the $y$-axis of the graph of $f$."), chk, fig=fig)


@H.kind("figure", 3, [(10, 0), (None, 1), (6, 2)])
def _(d, k):
    D = d or 10
    a = math.radians(74)
    pts = {"A": (0, 0), "B": (D, 0), "O": (D / 2, 0), "P": (D / 2 - D / 2 * math.cos(a), D / 2 * math.sin(a)), "H": (D / 2 - D / 2 * math.cos(a), 0)}
    fig = geo_fig(pts, [arc("O", D / 2, 0, 180), seg("A", "B"), seg("P", "H"), seg("A", "P"), seg("P", "B"), ang("H", "P", "B", right=True)], show=("A", "B", "P", "H"))
    base = ("$P$ нь $AB$ диаметртэй хагас тойргийн цэг, $H$ нь $P$-ээс $AB$ руу буулгасан перпендикулярын суурь.", "$P$ is a point on the semicircle with diameter $AB$, and $H$ is the foot of the perpendicular from $P$ to $AB$.")
    law = ("$APB$ өнцөг $90^\\circ$ тул $HP^2 = AH \\cdot HB$", "The angle $APB$ is $90^\\circ$, so $HP^2 = AH \\cdot HB$")
    near(lambda h: (h * (D - h)) / h, 0, "+", D)
    if k == 0:
        q = (f"$AB = {D}$. $H$ цэг $A$ руу ойртоход $\\frac{{HP^2}}{{AH}}$ харьцааны хязгаарыг олоорой.", f"$AB = {D}$. Find the limit of the ratio $\\frac{{HP^2}}{{AH}}$ as $H$ goes to $A$.")
        ans, ws = n(D), [w("$0$", "zero-form", "$HP$ нь $0$ рүү ойртоно, гэвч $AH$ ч мөн адил. Энэ нь $\\frac{0}{0}$ хэлбэр.", "$HP$ goes to $0$, but so does $AH$. This is the form $\\frac{0}{0}$."), w(n(Q(D, 2)), "radius", "Энэ бол радиус. $H$ нь $A$ руу ойртоход $HB$ бүтэн диаметр лүү ойртоно.", "That is the radius. As $H$ goes to $A$, $HB$ goes to the whole diameter."), w("$1$", "zero-form", "$\\frac{0}{0}$ хэлбэр $1$ гэсэн үг биш. $HP^2$-ыг $AH$, $HB$-ээр илэрхийлээрэй.", "The form $\\frac{0}{0}$ does not mean $1$. Write $HP^2$ in terms of $AH$ and $HB$.")]
        why = (f"{law[0]}. $\\frac{{HP^2}}{{AH}} = HB \\to AB = {D}$.", f"{law[1]}. $\\frac{{HP^2}}{{AH}} = HB \\to AB = {D}$.")
        chk = [cl(0, f"x*({D}-x)/x", D)]
    elif k == 1:
        q = ("$H$ цэг $A$ руу ойртоход $\\frac{HP^2}{AH}$ харьцаа $14$ рүү ойртоно. Хагас тойргийн радиусыг олоорой.", "As $H$ goes to $A$, the ratio $\\frac{HP^2}{AH}$ goes to $14$. Find the radius of the semicircle.")
        ans, ws = "$7$", [w("$14$", "diameter", "Энэ бол диаметр. Радиусыг асуусан.", "That is the diameter. The question asks for the radius."), w("$28$", "doubled", "Харьцаа диаметр лүү ойртоно. Радиусыг олохдоо $2$-оор үржүүлэх биш, хуваана.", "The ratio goes to the diameter. To get the radius divide by $2$, do not multiply."), w("$\\sqrt{14}$", "root", "$HP^2$-ыг $AH$-д хуваасан тул язгуур авах шаардлагагүй.", "$HP^2$ is divided by $AH$, so no root is needed.")]
        why = (f"{law[0]}. $\\frac{{HP^2}}{{AH}} = HB \\to AB$. $AB = 14$, радиус $7$.", f"{law[1]}. $\\frac{{HP^2}}{{AH}} = HB \\to AB$. So $AB = 14$ and the radius is $7$.")
        chk = [cl(0, "x*(2*7-x)/x", 14)]
    else:
        near(lambda h: math.sqrt(D / (D - h)), 0, "+", 1)
        q = (f"$AB = {D}$. $H$ цэг $A$ руу ойртоход $\\frac{{AP}}{{HP}}$ харьцааны хязгаарыг олоорой.", f"$AB = {D}$. Find the limit of the ratio $\\frac{{AP}}{{HP}}$ as $H$ goes to $A$.")
        ans, ws = "$1$", [w("$0$", "zero-form", "$AP$ нь $0$ рүү ойртоно, гэвч $HP$ ч мөн адил. Энэ нь $\\frac{0}{0}$ хэлбэр.", "$AP$ goes to $0$, but so does $HP$. This is the form $\\frac{0}{0}$."), w(INF, "one-factor", "$HP$ нь $0$ рүү ойртоно, гэвч $AP$ ч мөн адил.", "$HP$ goes to $0$, but so does $AP$."), w("$6$", "diameter", "Энэ бол диаметр. $AP^2 = AH \\cdot AB$ ба $HP^2 = AH \\cdot HB$-г хуваагаарай.", "That is the diameter. Divide $AP^2 = AH \\cdot AB$ by $HP^2 = AH \\cdot HB$.")]
        why = (f"{law[0]}, $AP^2 = AH \\cdot AB$. $\\frac{{AP^2}}{{HP^2}} = \\frac{{AB}}{{HB}} \\to \\frac{{6}}{{6}} = 1$, тэгэхээр $\\frac{{AP}}{{HP}} \\to 1$.", f"{law[1]} and $AP^2 = AH \\cdot AB$. $\\frac{{AP^2}}{{HP^2}} = \\frac{{AB}}{{HB}} \\to \\frac{{6}}{{6}} = 1$, so $\\frac{{AP}}{{HP}} \\to 1$.")
        chk = [cl(0, "sqrt(x*6/(x*(6-x)))", 1, "+")]
    return P(f"{base[0]} {q[0]}", f"{base[1]} {q[1]}", ans, ws, why, ("$APB$ өнцөг хэдэн градус вэ? Төсөөтэй гурвалжнуудыг хайгаарай.", "What is the size of the angle $APB$? Look for similar triangles."), chk, fig=fig)


# ---------------------------------------------------------------- X
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бэлэн аргагүй бодлогууд. Жижиг тохиолдлоос эхлээрэй.", "Problems without a ready method. Start with a small case."),
         ("Хязгаар, тасралтгүй байдлын санааг шинэ нөхцөлд бие даан хэрэглэх.", "Use the ideas of limits and continuity on your own in a new situation."),
         ("Тодорхой тоо орлуулж зүй тогтлыг нь олоод, дараа нь яагаад үргэлж тийм болохыг тайлбарлаарай.", "Put in actual numbers to find the pattern, then explain why it always holds."))


@X.kind("multi-step", 5, [(4, -3, "pos"), (-6, 3, "small"), (-5, 2, "scaled")])
def _(b, c, k):
    eq = f"a{po(1, 0, 0)} {'+' if b > 0 else '-'} {abs(b)}x {'+' if c > 0 else '-'} {abs(c)} = 0"
    root = lambda a, s: (-b + s * math.sqrt(b * b - 4 * a * c)) / (2 * a)
    line = f"x \\to {rat(Q(-c, b))}"
    if k == "pos":
        near(lambda a: root(a, 1), 0, "+", Q(3, 4))
        q, ans, chk = ("эерэг шийдийг", "the positive solution"), "\\frac{3}{4}", "Eq(limit((-4+sqrt(16+12*x))/(2*x), x, 0, '+'), Rational(3,4))"
        ws = [w(INF, "wrong-root", "$a \\to 0^+$ үед сөрөг шийдийн абсолют утга хязгааргүй өснө. Эерэг шийдийн хүртвэр, хуваарь хоёулаа $0$ рүү ойртоно.", "It is the negative solution that grows without bound in size. For the positive one the numerator and the denominator both go to $0$."), w("$0$", "zero-form", "$\\frac{-4 + \\sqrt{16 + 12a}}{2a}$ нь $\\frac{0}{0}$ хэлбэртэй. Хосмогоор үржүүлээрэй.", "$\\frac{-4 + \\sqrt{16 + 12a}}{2a}$ has the form $\\frac{0}{0}$. Multiply by the conjugate."), w("$\\frac{4}{3}$", "upside-down", "$4x - 3 = 0$ тэгшитгэлийн шийдийг дахин шалгаарай.", "Check the solution of $4x - 3 = 0$ again.")]
    elif k == "small":
        near(lambda a: root(a, -1), 0, "+", Q(1, 2))
        q, ans, chk = ("бага шийдийг", "the smaller solution"), "\\frac{1}{2}", "Eq(limit((6-sqrt(36-12*x))/(2*x), x, 0, '+'), Rational(1,2))"
        ws = [w(INF, "wrong-root", "Хязгааргүй өсөх нь их шийд. Бага шийдийн хүртвэр, хуваарь хоёулаа $0$ рүү ойртоно.", "It is the greater solution that grows without bound. For the smaller one the numerator and the denominator both go to $0$."), w("$0$", "zero-form", "$\\frac{6 - \\sqrt{36 - 12a}}{2a}$ нь $\\frac{0}{0}$ хэлбэртэй. Хосмогоор үржүүлээрэй.", "$\\frac{6 - \\sqrt{36 - 12a}}{2a}$ has the form $\\frac{0}{0}$. Multiply by the conjugate."), w("$2$", "upside-down", "$-6x + 3 = 0$ тэгшитгэлийн шийдийг дахин шалгаарай.", "Check the solution of $-6x + 3 = 0$ again.")]
    else:
        near(lambda a: a * root(a, 1), 0, "+", 5)
        q, ans, chk = ("их шийдийг", "the greater solution"), "5", "Eq(limit((5+sqrt(25-8*x))/2, x, 0, '+'), 5)"
        ws = [w("$\\frac{2}{5}$", "wrong-root", "Энэ бол бага шийдийн хязгаар. $a \\cdot x(a)$ үржвэрийг асуусан, $x(a)$ нь их шийд.", "That is the limit of the smaller solution. The question is about $a \\cdot x(a)$, where $x(a)$ is the greater one."), w(INF, "not-multiplied", "$x(a)$ хязгааргүй өснө, гэвч $a \\cdot x(a)$ үржвэр нэг тоо руу ойртоно.", "$x(a)$ grows without bound, but the product $a \\cdot x(a)$ goes to one number."), w("$0$", "one-factor", "$a \\to 0$ боловч $x(a)$ хязгааргүй өснө.", "$a \\to 0$, but $x(a)$ grows without bound.")]
    what = "a \\cdot x(a)" if k == "scaled" else "x(a)"
    why = {"pos": ("Хосмогоор үржүүлбэл $x(a) = \\frac{-4 + \\sqrt{16 + 12a}}{2a} = \\frac{6}{4 + \\sqrt{16 + 12a}} \\to \\frac{6}{8} = \\frac{3}{4}$. Энэ нь $4x - 3 = 0$ тэгшитгэлийн шийд.", "Multiplying by the conjugate, $x(a) = \\frac{-4 + \\sqrt{16 + 12a}}{2a} = \\frac{6}{4 + \\sqrt{16 + 12a}} \\to \\frac{6}{8} = \\frac{3}{4}$. This is the solution of $4x - 3 = 0$."),
           "small": ("Хосмогоор үржүүлбэл $x(a) = \\frac{6 - \\sqrt{36 - 12a}}{2a} = \\frac{6}{6 + \\sqrt{36 - 12a}} \\to \\frac{6}{12} = \\frac{1}{2}$. Энэ нь $-6x + 3 = 0$ тэгшитгэлийн шийд.", "Multiplying by the conjugate, $x(a) = \\frac{6 - \\sqrt{36 - 12a}}{2a} = \\frac{6}{6 + \\sqrt{36 - 12a}} \\to \\frac{6}{12} = \\frac{1}{2}$. This is the solution of $-6x + 3 = 0$."),
           "scaled": ("$x(a) = \\frac{5 + \\sqrt{25 - 8a}}{2a}$ тул $a \\cdot x(a) = \\frac{5 + \\sqrt{25 - 8a}}{2} \\to \\frac{5 + 5}{2} = 5$.", "$x(a) = \\frac{5 + \\sqrt{25 - 8a}}{2a}$, so $a \\cdot x(a) = \\frac{5 + \\sqrt{25 - 8a}}{2} \\to \\frac{5 + 5}{2} = 5$.")}[k]
    return P(f"$a$ нь маш бага эерэг тоо, ${eq}$ тэгшитгэлийн {q[0]} $x(a)$ гэе. $\\displaystyle\\lim_{{a \\to 0^+}} {what}$ хязгаарыг олоорой.", f"Let $a$ be a very small positive number and let $x(a)$ be {q[1]} of ${eq}$. Find $\\displaystyle\\lim_{{a \\to 0^+}} {what}$.",
             f"${ans}$", ws, why, ("Квадрат тэгшитгэлийн томьёогоор $x(a)$-г бичээрэй. Орлуулахад ямар хэлбэр гарах вэ?", "Write $x(a)$ with the quadratic formula. What form do you get on substitution?"), [chk])


@X.kind("multi-step", 5, [
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "\\left[\\frac{1}{x}\\right] + \\left[\\frac{2}{x}\\right] + \\ldots + \\left[\\frac{10}{x}\\right]", "1 + 2 + \\ldots + 10"),
    (list(range(1, 20, 2)), "\\left[\\frac{1}{x}\\right] + \\left[\\frac{3}{x}\\right] + \\ldots + \\left[\\frac{19}{x}\\right]", "1 + 3 + \\ldots + 19"),
    ([1, 2, 4, 8, 16, 32, 64], "\\left[\\frac{1}{x}\\right] + \\left[\\frac{2}{x}\\right] + \\left[\\frac{4}{x}\\right] + \\ldots + \\left[\\frac{64}{x}\\right]", "1 + 2 + 4 + \\ldots + 64")])
def _(ks, s, tot):
    L = sum(ks)
    near(lambda t: t * sum(math.floor(k / t) for k in ks), 0.0, "+", L)
    N = len(ks)
    return P(f"$[t]$ нь $t$-ээс ихгүй хамгийн их бүхэл тоо. ${lm(0, f'x\\left({s}\\right)', '+')}$ хязгаарыг олоорой.", f"$[t]$ is the greatest integer that is not greater than $t$. Find ${lm(0, f'x\\left({s}\\right)', '+')}$.",
             n(L), [w("$0$", "one-factor", "$x \\to 0$ боловч хаалтан доторх нийлбэр хязгааргүй өснө.", "$x \\to 0$, but the sum in the brackets grows without bound."), w(INF, "one-factor", "Хаалтан доторх нийлбэр хязгааргүй өснө, гэвч $x \\to 0$. Үржвэрийг хоёр талаас нь хязгаарлаж үзээрэй.", "The sum in the brackets grows without bound, but $x \\to 0$. Find bounds for the product from both sides."),
                    w(n(N), "terms-counted", f"Нэмэгдэхүүн бүрийн хязгаар $1$ биш. $x \\left[\\frac{{k}}{{x}}\\right]$ нь $k$ рүү ойртоно.", f"The limit of each term is not $1$. $x \\left[\\frac{{k}}{{x}}\\right]$ goes to $k$.")],
             (f"$\\frac{{k}}{{x}} - 1 < \\left[\\frac{{k}}{{x}}\\right] \\le \\frac{{k}}{{x}}$. $x > 0$-ээр үржүүлбэл $k - x < x\\left[\\frac{{k}}{{x}}\\right] \\le k$, тэгэхээр хязгаар нь $k$. Нийлбэр ${tot} = {L}$.", f"$\\frac{{k}}{{x}} - 1 < \\left[\\frac{{k}}{{x}}\\right] \\le \\frac{{k}}{{x}}$. Multiplying by $x > 0$ gives $k - x < x\\left[\\frac{{k}}{{x}}\\right] \\le k$, so the limit is $k$. The sum is ${tot} = {L}$."),
             ("Нэг нэмэгдэхүүнээс эхлээрэй: $[t]$ нь $t$-ээс хамгийн ихдээ хэдээр бага байж болох вэ?", "Start with one term: by how much at most can $[t]$ be less than $t$?"),
             [f"Eq({' + '.join(map(str, ks))}, {L})", f"Eq(Rational(1,1000)*({' + '.join(f'floor({k}*1000)' for k in ks)}), {L})"])


@X.kind("explain", 5, [("x^2", "2x + 3", x**2, 2 * x + 3, [-1, 3]), ("x^3", "4x", x**3, 4 * x, [-2, 0, 2]), ("2x^2", "x + 6", 2 * x**2, x + 6, [Q(-3, 2), 2])])
def _(f, g, fe, ge, sol):
    assert sorted(sp.solve(fe - ge, x)) == sorted(sol)
    ints = [s for s in sol if s != 0 and s > 0]
    flip = xs(*[-s for s in sol]) if len(sol) == 2 else xs(-4, 0, 4)
    third = w(flip, "sign", "Шийдүүдийн тэмдгийг тэгшитгэлд орлуулж шалгаарай.", "Check the signs of the solutions by putting them into the equation.") if len(sol) == 2 else w(flip, "root-slip", "$x^2 = 4$ тэгшитгэлийн шийдийг шалгаарай.", "Check the solutions of $x^2 = 4$.")
    return P(f"$x$ рационал бол $f(x) = {f}$, $x$ иррационал бол $f(x) = {g}$. $f$ функц тасралтгүй байх бүх цэгийг олоорой.", f"$f(x) = {f}$ if $x$ is rational and $f(x) = {g}$ if $x$ is irrational. Find all points at which $f$ is continuous.",
             xs(*sol), [w(xs(*ints), "one-missing", "Тэгшитгэл өөр шийдтэй. Сөрөг тоо ба $0$-ийг ч шалгаарай.", "The equation has other solutions. Check negative numbers and $0$ too."), third,
                        w(("ийм цэг байхгүй", "there are no such points"), "nowhere", f"Рационал ба иррационал тоо хаа сайгүй холилдсон ч ${f}$ ба ${g}$ тэнцэх цэг дээр хоёулаа ижил тоо руу ойртоно.", f"Rational and irrational numbers are mixed everywhere, but where ${f}$ and ${g}$ are equal both go to the same number.")],
             (f"Ямар ч $a$-гийн ойролцоо рационал, иррационал тоо хоёулаа бий. Хязгаар оршин байхын тулд ${f}$ ба ${g}$ нь $a$ дээр ижил утгатай байх ёстой. ${f} = {g}$ тэгшитгэлийн шийд: {xs(*sol)}.", f"Close to every $a$ there are both rational and irrational numbers. For the limit to exist, ${f}$ and ${g}$ must have the same value at $a$. The solutions of ${f} = {g}$ are {xs(*sol)}."),
             ("$a$ руу рационал тоогоор, дараа нь иррационал тоогоор ойртоорой.", "Come to $a$ through rational numbers, then through irrational numbers."), [f"Eq(({fe} - ({ge})).subs(x, {S(s)}), 0)" for s in sol])


@X.kind("multi-step", 5, [0, 1, 2])
def _(i):
    mn, tex, term, k0, prod, L, ws, why, hint = [
        ("үржвэр", "\\left(1 - \\frac{1}{2^2}\\right)\\left(1 - \\frac{1}{3^2}\\right) \\cdots \\left(1 - \\frac{1}{n^2}\\right)", lambda k: 1 - 1 / k**2, 2, True, Q(1, 2),
         [("$0$", "always-smaller", ("Үржвэр буурна, гэвч $0$ рүү ойртохгүй. $n = 2,\\ 3,\\ 4$ үеийн утгыг бодож үзээрэй.", "The product gets smaller, but it does not go to $0$. Work it out for $n = 2,\\ 3,\\ 4$.")), ("$1$", "last-factor", ("Энэ бол сүүлчийн үржигдэхүүний хязгаар. Үржвэрийг бүхэлд нь хураагаарай.", "That is the limit of the last factor. Cancel in the whole product.")), ("$\\frac{3}{4}$", "first-only", ("Энэ бол зөвхөн $n = 2$ үеийн утга.", "That is the value for $n = 2$ only."))],
         ("$1 - \\frac{1}{k^2} = \\frac{k - 1}{k} \\cdot \\frac{k + 1}{k}$. Хураахад $a_n = \\frac{1}{2} \\cdot \\frac{n + 1}{n} \\to \\frac{1}{2}$.", "$1 - \\frac{1}{k^2} = \\frac{k - 1}{k} \\cdot \\frac{k + 1}{k}$. After cancelling, $a_n = \\frac{1}{2} \\cdot \\frac{n + 1}{n} \\to \\frac{1}{2}$."), ("Үржигдэхүүн бүрийг квадратуудын ялгавраар задлаарай.", "Factor each bracket as a difference of two squares.")),
        ("нийлбэр", "\\frac{1}{1 \\cdot 3} + \\frac{1}{2 \\cdot 4} + \\frac{1}{3 \\cdot 5} + \\ldots + \\frac{1}{n(n + 2)}", lambda k: 1 / (k * (k + 2)), 1, False, Q(3, 4),
         [("$0$", "last-term", ("Энэ бол сүүлчийн нэмэгдэхүүний хязгаар. Нийлбэр нь өссөөр байна.", "That is the limit of the last term. The sum keeps growing.")), (INF, "always-bigger", ("Нийлбэр өсдөг ч хязгааргүй өсөхгүй. Нэмэгдэхүүнүүд хурдан багасна.", "The sum grows, but not without bound. The terms get small quickly.")), ("$\\frac{3}{2}$", "half-forgotten", ("$\\frac{1}{k} - \\frac{1}{k + 2} = \\frac{2}{k(k + 2)}$ тул $\\frac{1}{2}$-оор үржүүлэх ёстой.", "$\\frac{1}{k} - \\frac{1}{k + 2} = \\frac{2}{k(k + 2)}$, so a factor $\\frac{1}{2}$ is needed."))],
         ("$\\frac{1}{k(k + 2)} = \\frac{1}{2}\\left(\\frac{1}{k} - \\frac{1}{k + 2}\\right)$. Хураахад $a_n = \\frac{1}{2}\\left(1 + \\frac{1}{2} - \\frac{1}{n + 1} - \\frac{1}{n + 2}\\right) \\to \\frac{3}{4}$.", "$\\frac{1}{k(k + 2)} = \\frac{1}{2}\\left(\\frac{1}{k} - \\frac{1}{k + 2}\\right)$. After cancelling, $a_n = \\frac{1}{2}\\left(1 + \\frac{1}{2} - \\frac{1}{n + 1} - \\frac{1}{n + 2}\\right) \\to \\frac{3}{4}$."), ("$\\frac{1}{k} - \\frac{1}{k + 2}$ ялгаврыг тооцоолж үзээрэй.", "Work out the difference $\\frac{1}{k} - \\frac{1}{k + 2}$.")),
        ("үржвэр", "\\left(1 - \\frac{4}{3^2}\\right)\\left(1 - \\frac{4}{4^2}\\right) \\cdots \\left(1 - \\frac{4}{n^2}\\right)", lambda k: 1 - 4 / k**2, 3, True, Q(1, 6),
         [("$0$", "always-smaller", ("Үржвэр буурна, гэвч $0$ рүү ойртохгүй. $n = 3,\\ 4,\\ 5$ үеийн утгыг бодож үзээрэй.", "The product gets smaller, but it does not go to $0$. Work it out for $n = 3,\\ 4,\\ 5$.")), ("$1$", "last-factor", ("Энэ бол сүүлчийн үржигдэхүүний хязгаар. Үржвэрийг бүхэлд нь хураагаарай.", "That is the limit of the last factor. Cancel in the whole product.")), ("$\\frac{5}{9}$", "first-only", ("Энэ бол зөвхөн $n = 3$ үеийн утга.", "That is the value for $n = 3$ only."))],
         ("$1 - \\frac{4}{k^2} = \\frac{k - 2}{k} \\cdot \\frac{k + 2}{k}$. Хураахад $a_n = \\frac{1 \\cdot 2}{n(n - 1)} \\cdot \\frac{(n + 1)(n + 2)}{3 \\cdot 4} \\to \\frac{2}{12} = \\frac{1}{6}$.", "$1 - \\frac{4}{k^2} = \\frac{k - 2}{k} \\cdot \\frac{k + 2}{k}$. After cancelling, $a_n = \\frac{1 \\cdot 2}{n(n - 1)} \\cdot \\frac{(n + 1)(n + 2)}{3 \\cdot 4} \\to \\frac{2}{12} = \\frac{1}{6}$."), ("Үржигдэхүүн бүрийг квадратуудын ялгавраар задлаарай.", "Factor each bracket as a difference of two squares."))][i]
    v = 1.0 if prod else 0.0
    for k in range(k0, 200001):
        v = v * term(k) if prod else v + term(k)
    assert abs(v - float(L)) < 1e-4
    chk = [["Eq(limit((x+1)/(2*x), x, oo), Rational(1,2))", "Eq((1-Rational(1,4))*(1-Rational(1,9))*(1-Rational(1,16)), Rational(5,8))"], ["Eq(limit((Rational(3,2)-1/(x+1)-1/(x+2))/2, x, oo), Rational(3,4))", "Eq(Rational(1,3)+Rational(1,8), (Rational(3,2)-Rational(1,3)-Rational(1,4))/2)"], ["Eq(limit(2*(x+1)*(x+2)/(12*x*(x-1)), x, oo), Rational(1,6))", "Eq((1-Rational(4,9))*(1-Rational(4,16)), Rational(2*5*6, 12*4*3))"]][i]
    return P(f"$a_n = {tex}$. $\\displaystyle\\lim_{{n \\to \\infty}} a_n$ хязгаарыг олоорой.", f"$a_n = {tex}$. Find $\\displaystyle\\lim_{{n \\to \\infty}} a_n$.", n(L), [w(t, g, *fb) for t, g, fb in ws], why, hint, chk)


@X.kind("explain", 5, [(2, 1, 1, 6), (3, 4, -2, 5), (4, 6, 3, 2)])
def _(q, m, f0, a):
    c = Q(m) * q / (q - 1)
    ans = f0 + c * a
    s, u = 0.0, float(a)
    for _i in range(60):
        s, u = s + m * u, u / q
    assert abs(s + f0 - float(ans)) < 1e-9
    mx = "x" if m == 1 else f"{m}x"
    first = Q(m) * a
    terms = " + ".join(rat(first / q**j) for j in range(3))
    f0s = f"{f0}"
    return P(f"$f$ функц $x = 0$ дээр тасралтгүй, $f(0) = {f0}$ бөгөөд бүх $x$-ийн хувьд $f(x) = f\\left(\\frac{{x}}{{{q}}}\\right) + {mx}$. $f({a})$ утгыг олоорой.", f"The function $f$ is continuous at $x = 0$, $f(0) = {f0}$ and $f(x) = f\\left(\\frac{{x}}{{{q}}}\\right) + {mx}$ for all $x$. Find $f({a})$.",
             n(ans), [w(n(f0 + first), "one-step", f"Зөвхөн нэг удаа хэрэглэж, $f\\left(\\frac{{{a}}}{{{q}}}\\right)$-г $f(0)$-ээр сольжээ.", f"The rule was used only once, and $f\\left(\\frac{{{a}}}{{{q}}}\\right)$ was replaced by $f(0)$."),
                      w(n(ans - f0), "start-forgotten", f"$f(0) = {f0}$ утгыг нэмээгүй байна.", f"The value $f(0) = {f0}$ was not added."),
                      w(n(f0 + first + first / q), "two-steps", f"Хоёр алхмын дараа зогсжээ. Нэмэгдэхүүнүүд төгсгөлгүй үргэлжилнэ.", f"This stops after two steps. The terms go on without end.")],
             (f"Дүрмийг давтвал $f({a}) = f\\left(\\frac{{{a}}}{{{q}^n}}\\right) + {terms} + \\ldots$ ($n$ нэмэгдэхүүн). $n \\to \\infty$ үед $\\frac{{{a}}}{{{q}^n}} \\to 0$, тасралтгүй тул $f\\left(\\frac{{{a}}}{{{q}^n}}\\right) \\to {f0s}$. Геометр прогрессын нийлбэр ${rat(c * a)}$, $f({a}) = {rat(ans)}$.", f"Repeating the rule gives $f({a}) = f\\left(\\frac{{{a}}}{{{q}^n}}\\right) + {terms} + \\ldots$ ($n$ terms). When $n \\to \\infty$, $\\frac{{{a}}}{{{q}^n}} \\to 0$, and by continuity $f\\left(\\frac{{{a}}}{{{q}^n}}\\right) \\to {f0s}$. The geometric series has the sum ${rat(c * a)}$, so $f({a}) = {rat(ans)}$."),
             (f"Дүрмийг $\\frac{{{a}}}{{{q}}}$ дээр дахин хэрэглээрэй. $f$-ийн хаалтан доторх тоо хаашаа ойртож байна вэ?", f"Use the rule again at $\\frac{{{a}}}{{{q}}}$. Where does the number inside the brackets of $f$ go?"), [f"Eq(simplify(({S(c)}*x + ({f0})) - ({S(c)}*x/{q} + ({f0})) - {m}*x), 0)", f"Eq({S(c)}*{a} + ({f0}), {ans})"])


PARTS = [A, B, C, D, E_, F_, G_, H, X]
