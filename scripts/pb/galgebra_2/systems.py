# -*- coding: utf-8 -*-
"""Algebra 2 · Systems and nonlinear models.

Skill: solve linear systems in two and three unknowns, systems in which a line
or a curve meets a curve, and find the best plan on a feasible region.
What goes wrong: a pair tested in one equation only, a subtraction that forgets
a sign, two different unknowns removed at the two steps of a 3 by 3 system,
every x paired with every y, D = 0 used where the equation is not quadratic,
a corner that is not looked at.
Can do it: choose the shortest road through a system, say for which parameter
it has 0, 1, 2 or 3 solutions, and turn a story into equations or constraints.
"""
import math

from bank_kit import WHY, F, P, Part, Q, R, S, W, big, circle, curve, dec, geo_fig, lin, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "systems-and-nonlinear-models", "alg2-sy"
TITLE = ("Систем ба шугаман биш загвар", "Systems & Nonlinear Models")
BLURB = ("Шугаман систем ба параметр, гурван хувьсагчтай систем, шулуун ба муруйн огтлолцол, шугаман биш систем, боломжит муж ба оройн зарчим.",
         "Linear systems and parameters, three unknowns, lines meeting curves, nonlinear systems, and feasible regions with the corner principle.")
MASTERY = {
    "skill": ("Хоёр ба гурван хувьсагчтай шугаман систем, шулуун ба муруйн системийг бодож, шийдийн тоог тогтоож, боломжит муж дээр хамгийн сайн утгыг олно.",
              "Solve linear systems in two and three unknowns and systems with curves, say how many solutions they have, and find the best value on a feasible region."),
    "mistakes": [
        ("Тэгшитгэлүүдийг хасахдаа хоёр дахь тэгшитгэлийн бүх гишүүний тэмдгийг солихгүй байх.", "Subtracting equations without changing the sign of every term of the second one."),
        ("Гурван хувьсагчтай системийн шийдийг бүх тэгшитгэлд шалгахгүй байх.", "Not testing a solution in all three equations."),
        ("Олсон $x$ бүрийг $y$ бүртэй хослуулах.", "Pairing every $x$ with every $y$."),
        ("Хувьсагчтай илэрхийлэлд хувааж шийд алдах.", "Losing solutions by dividing by an expression with an unknown."),
        ("Боломжит мужийн бүх оройг шалгахгүй байх.", "Not checking every corner of the feasible region."),
    ],
    "canDo": ("Системийн бүтцийг ашиглан товч замаар бодож, параметрийн ямар утгад хэдэн шийдтэйг тогтоож, бодит нөхцөлөөр систем зохионо.",
              "Use the structure of a system to solve it briefly, find how many solutions each value of a parameter gives, and build a system from a real situation."),
}
WHY.update({
    "one-equation": ("Энэ нь бүх тэгшитгэлийг зэрэг хангахгүй. Тэгшитгэл бүрд орлуулж шалгаарай.", "This does not satisfy all the equations at once. Test it in every one."),
    "swap-xy": ("$x$ ба $y$-ийн утгын байрыг сольжээ.", "The values of $x$ and $y$ are swapped."),
    "sign": ("Тэмдгээ дахин шалгаарай.", "Check the signs again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Хариугаа нөхцөлд орлуулж шалгаарай.", "There is a slip in the calculation. Test the answer in the conditions."),
    "stopped": ("Энэ бол завсрын утга. Юуг асуусныг дахин уншаарай.", "That is a value on the way. Read again what is asked."),
    "one-of-two": ("Нэг шийдийг орхижээ.", "One solution is missing."),
    "boundary": ("Захын утгыг өөрийг нь шалгаарай.", "Test the end values themselves."),
    "count": ("Нэг бүрчлэн жагсааж тоолоорой.", "List them one by one and count."),
    "wrong-story": ("Энэ хариу бодлогын нэг нөхцөлийг хангахгүй.", "This answer does not meet one of the conditions."),
    "right-side": ("Тэгшитгэлийн баруун талыг бас үржүүлнэ.", "The right side of the equation is multiplied too."),
    "flip": ("Тэнцэтгэл бишийн тэмдэг эсрэг байна. Мужийн нэг цэгийг орлуулж шалгаарай.", "An inequality points the wrong way. Test one point of the region."),
    "claim": ("Хэд хэдэн жишээ зурж шалгаарай.", "Draw a few examples and test the claim."),
    "reversed": ("Хоёр хэмжигдэхүүнийг сольжээ.", "The two quantities are swapped."),
    "mispaired": ("$x$ бүрийн $y$-ийг шулууны тэгшитгэлээс олно. Энд хосууд хольцолдсон.", "Each $x$ gets its $y$ from the line. Here the pairs are mixed up."),
    "missed-corner": ("Нэг оройг орхижээ. Дөрвөн оройг бүгдийг нь шалгаарай.", "One corner was left out. Check all four."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def cf(k, v):
    k = Q(k)
    return v if k == 1 else "-" + v if k == -1 else rat(k) + v


def ex(*ts):
    """ex((3, 'x'), (-2, 'y'), (5, '')) -> 3x - 2y + 5."""
    out = ""
    for k, v in ts:
        if k == 0:
            continue
        t = cf(abs(Q(k)), v) if v else rat(abs(Q(k)))
        out += (("-" if k < 0 else "") if not out else (" - " if k < 0 else " + ")) + t
    return out or "0"


def e2(a, b, c=None):
    return ex((a, "x"), (b, "y")) + ("" if c is None else f" = {rat(c)}")


def e3(e):
    return f"{ex((e[0], 'x'), (e[1], 'y'), (e[2], 'z'))} = {rat(e[3])}"


def two(*es):
    return "\\begin{cases} " + " \\\\ ".join(es) + " \\end{cases}"


def ck(a, b, c, x, y):
    return f"Eq({S(a)}*({S(x)}) + {S(b)}*({S(y)}), {S(c)})"


def ck3(e, s):
    return f"Eq({e[0]}*({s[0]}) + ({e[1]})*({s[1]}) + ({e[2]})*({s[2]}), {e[3]})"


def det3(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])


def jn(xs):
    return ",\\ ".join(map(str, xs))


def pp(*ps):
    return "$" + jn(pt(*p) for p in ps) + "$"


def tr(t):
    return "(" + jn(map(rat, t)) + ")"


def comb(p, e, q, f):
    return tuple(p * a + q * b for a, b in zip(e, f))


def qd(a, b, c, x="x"):
    return ex((a, x + "^2"), (b, x), (c, ""))


def dbl(lo, hi, v="x", s="<"):
    return f"${rat(lo)} {s} {v} {s} {rat(hi)}$"


def vals(v, *zs):
    """$k = -2,\\ k = 5$: every value found, smallest first."""
    return "$" + jn(f"{v} = {rat(z)}" for z in sorted(zs)) + "$"


def ring(r):
    return [[(round(r * math.cos(math.pi * i / 36), 4), round(r * math.sin(math.pi * i / 36), 4)) for i in range(73)]]


def between(f, g, lo, hi, m=40):
    """The region between two graphs over lo..hi, as one polygon."""
    xs = [lo + (hi - lo) * i / m for i in range(m + 1)]
    return [(round(x, 4), round(f(x), 4)) for x in xs] + [(round(x, 4), round(g(x), 4)) for x in reversed(xs)]


ALWAYS, SOME, NEVER = ("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")
THREE = (" Энэ өгүүлбэр хэр олон тохиолдолд үнэн бэ? Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр бичээрэй.", " How often is this statement true? Answer with one of the words “always”, “sometimes”, “never”.")
CANT = (("тогтоох боломжгүй", "it cannot be decided"), "claim", ("Боломжтой. Жишээ аваад дүгнэнэ.", "It can. Take examples and decide."))


def claim(k, whys):
    return [(w, "claim", y) for w, y in zip([w for w in (ALWAYS, SOME, NEVER) if w is not k], whys)] + [CANT]


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр хувьсагчтай шугаман систем", "Linear systems in two unknowns"),
         ("Орлуулах эсвэл устгах аргаар бодож, хариугаа бүх нөхцөлд шалгаарай.", "Use substitution or elimination and test the answer in every condition."),
         ("Хоёр нөхцөлийг систем болгож, тохирох аргаар бодох.", "Turn two conditions into a system and solve it by a suitable method."),
         ("Хувьсагч ганцаараа байвал орлуулна, үгүй бол нэг хувьсагчийг устгана.", "Substitute when an unknown stands alone, otherwise eliminate one."))


@A.kind("direct", 1, [(1, 2, 3, -1, 6, 4), (3, -1, 1, 3, -4, -2), (2, 3, 1, -1, 8, -2)])
def _(a, b, c, d, x, y):
    v = a * x + b * y
    k = Q(d - b, a - c)
    assert c * x + d * y == v and k * y == x
    l, r = e2(a, b), e2(c, d)
    return P(f"${l} = {r} = {v}$ байх $x$, $y$-ийг олж, $(x,\\ y)$ хэлбэрээр бичээрэй.", f"Find the $x$ and $y$ for which ${l} = {r} = {v}$. Write them as $(x,\\ y)$.",
             pp((x, y)), [(pp((Q(v, a), 0)), "one-equation"), (pp((y, x)), "swap-xy"), (pp((-x, y)), "sign"), (pp((x, -y)), "sign")],
             (f"${l} = {r}$ тул $x = {cf(k, 'y')}$. Үүнийг ${l} = {v}$ тэгшитгэлд орлуулбал ${cf(a*k+b, 'y')} = {v}$, $y = {y}$, $x = {x}$.", f"From ${l} = {r}$ we get $x = {cf(k, 'y')}$. Putting this into ${l} = {v}$ gives ${cf(a*k+b, 'y')} = {v}$, so $y = {y}$ and $x = {x}$."),
             ("Эхлээд хоёр илэрхийллийг хооронд нь тэнцүүлээрэй.", "First set the two expressions equal to each other."), [ck(a, b, v, x, y), ck(c, d, v, x, y)])


@A.kind("multi-step", 2, [((2, 3, 5), (1, -1, 4), 2, 3), ((5, -2, 7), (1, 4, 3), 2, -1), ((3, 1, 8), (1, -2, 5), 3, 2)])
def _(e, f, p, q):
    t = comb(p, e, q, f)
    g = e2(*t[:2])
    s = "-" if q < 0 else "+"
    m = "" if abs(q) == 1 else str(abs(q))
    sm = f"{p} \\cdot {e[2]} {s} {m + ' \\cdot ' if m else ''}{f[2]}"
    lhs = f"{p}({e2(*e[:2])}) {s} {m}({e2(*f[:2])})"
    return P(f"${two(e2(*e), e2(*f))}$ бол ${g}$ илэрхийллийн утгыг $x$, $y$-ийг олохгүйгээр бодоорой.", f"Given ${two(e2(*e), e2(*f))}$, work out the value of ${g}$ without finding $x$ and $y$.",
             n(t[2]), [(n(e[2] + f[2]), "right-side", ("Хоёр тэгшитгэлийг зүгээр нэмжээ. Тэгвэл зүүн тал нь асуусан илэрхийлэл болохгүй.", "The two equations were simply added. The left side is then not the expression asked for.")),
                       (n(p * f[2] + q * e[2]), "reversed", ("Хоёр үржүүлэгчийн байрыг сольжээ.", "The two multipliers are swapped.")), (n(p * e[2] - q * f[2]), "sign"), (n(p * e[2]), "stopped", ("Нэг тэгшитгэлийг л ашигласан байна.", "Only one of the equations was used."))],
             (f"${lhs} = {g}$. Иймд утга нь ${sm} = {t[2]}$.", f"${lhs} = {g}$. So the value is ${sm} = {t[2]}$."),
             (f"Хоёр тэгшитгэлийг ямар тоогоор үржүүлээд нэмбэл эсвэл хасвал ${g}$ гарах вэ?", f"By what numbers must the two equations be multiplied so that adding or subtracting them gives ${g}$?"),
             [f"Eq(expand({p}*({e[0]}*x+({e[1]})*y)+({q})*({f[0]}*x+({f[1]})*y)), {t[0]}*x+({t[1]})*y)", f"Eq({p}*({e[2]})+({q})*({f[2]}), {t[2]})"])


@A.kind("figure", 2, [(((2, 1, 0), (1, 3, 0)), ((1, 0, 1), (0, 3, -1)), (4, 2)), (((3, -1, 0), (1, 2, 0)), ((0, 1, 3), (2, 0, -5)), (6, 4)), (((4, -1, 0), (2, 1, 0)), ((1, 0, 4), (0, 3, -6)), (5, 5))])
def _(h, v, s):
    val = lambda e: e[0] * s[0] + e[1] * s[1] + e[2]
    t = lambda e: ex((e[0], "x"), (e[1], "y"), (e[2], ""))
    w, d = val(h[0]), val(v[0])
    assert w == val(h[1]) and d == val(v[1]) and w > 0 and d > 0
    L = lambda e: t(e).replace("-", "−")
    cm = lambda k: (f"${k}$ см", f"${k}$ cm")
    fig = geo_fig({"A": (0, 0), "B": (6, 0), "C": (6, 3), "D": (0, 3)}, [seg("A", "B", L(h[1])), seg("B", "C", L(v[1])), seg("C", "D", L(h[0])), seg("D", "A", L(v[0]))])
    return P("Зурагт тэгш өнцөгтийн талуудын уртыг сантиметрээр өгчээ. Периметрийг нь олоорой.", "The figure gives the sides of a rectangle in centimetres. Find its perimeter.",
             cm(2 * (w + d)), [(cm(w + d), "stopped", ("Энэ нь зэргэлдээ хоёр талын нийлбэр. Периметрт дөрвөн тал бүгд орно.", "That is the sum of two neighbouring sides. The perimeter has all four.")), ((f"${w*d}$ см²", f"${w*d}$ cm²"), "wrong-story", ("Энэ нь талбай.", "That is the area.")), (cm(s[0] + s[1]), "stopped", ("Энэ нь $x + y$. Талуудын уртыг олоорой.", "That is $x + y$. Find the sides."))],
             (f"Эсрэг талууд тэнцүү: ${t(h[0])} = {t(h[1])}$, ${t(v[0])} = {t(v[1])}$. Эндээс $x = {s[0]}$, $y = {s[1]}$. Талууд нь ${w}$ ба ${d}$. Периметр: $2({w} + {d}) = {2*(w+d)}$.", f"Opposite sides are equal: ${t(h[0])} = {t(h[1])}$ and ${t(v[0])} = {t(v[1])}$. So $x = {s[0]}$, $y = {s[1]}$. The sides are ${w}$ and ${d}$, and the perimeter is $2({w} + {d}) = {2*(w+d)}$."),
             ("Тэгш өнцөгтийн эсрэг талууд тэнцүү.", "Opposite sides of a rectangle are equal."),
             [f"Eq({val(h[0])}, {val(h[1])})", f"Eq({val(v[0])}, {val(v[1])})", f"Eq(2*(({h[0][0]})*{s[0]}+({h[0][1]})*{s[1]}+({h[0][2]}) + ({v[0][0]})*{s[0]}+({v[0][1]})*{s[1]}+({v[0][2]})), {2*(w+d)})"], fig=fig)


@A.kind("compare", 3, [(6000, 2000, 10000, 1000, 22000), (3000, 1500, 9000, 500, 15000), (4000, 3000, 14000, 1000, 29000)])
def _(f1, r1, f2, r2, f3):
    lo, hi, w = Q(f2 - f1, r1 - r2), Q(f3 - f2, r2), Q(f3 - f1, r1)
    assert lo < w < hi and lo.q == hi.q == 1
    row = [["$P$", f"${big(f1)}$", f"${r1}$"], ["$Q$", f"${big(f2)}$", f"${r2}$"], ["$R$", f"${big(f3)}$", "$0$"]]
    return P(f"Интернэтийн гурван багцын сарын төлбөр (₮):{table(['Багц', 'Суурь төлбөр', 'Гигабайт бүрд'], row)}Сард $x$ гигабайт хэрэглэнэ. $Q$ багц нөгөө хоёроосоо хямд байх $x$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The monthly prices of three internet plans (₮):{table(['Plan', 'Fixed price', 'For each gigabyte'], row)}You use $x$ gigabytes a month. For what values of $x$ is plan $Q$ cheaper than both other plans? Write a double inequality.",
             dbl(lo, hi), [(dbl(lo, w), "wrong-story", ("Баруун хил нь $P$ ба $R$ тэнцэх утга. $Q$ ба $R$-ийг жишээрэй.", "The right end is where $P$ and $R$ cost the same. Compare $Q$ and $R$.")), (dbl(w, hi), "wrong-story", ("Зүүн хил нь $P$ ба $R$ тэнцэх утга. $P$ ба $Q$-г жишээрэй.", "The left end is where $P$ and $R$ cost the same. Compare $P$ and $Q$.")), (f"$x > {lo}$", "one-equation", ("Зөвхөн $P$-тэй жишжээ. $x$ их болоход $R$ илүү хямд болно.", "Only $P$ was compared. For large $x$ plan $R$ is cheaper."))],
             (f"$P$-ээс хямд: ${big(f2)} + {r2}x < {big(f1)} + {r1}x$, $x > {lo}$. $R$-ээс хямд: ${big(f2)} + {r2}x < {big(f3)}$, $x < {hi}$. Иймд ${lo} < x < {hi}$.", f"Cheaper than $P$: ${big(f2)} + {r2}x < {big(f1)} + {r1}x$, so $x > {lo}$. Cheaper than $R$: ${big(f2)} + {r2}x < {big(f3)}$, so $x < {hi}$. Together: ${lo} < x < {hi}$."),
             ("$Q$-г $P$-тэй, дараа нь $R$-тэй тус тусад нь жишээрэй.", "Compare $Q$ with $P$, and then separately with $R$."),
             [f"Eq({f2}+{r2}*{lo}, {f1}+{r1}*{lo})", f"Eq({f2}+{r2}*{hi}, {f3})", f"{f2}+{r2}*{lo+1} < {f1}+{r1}*{lo+1}", f"{f2}+{r2}*{lo+1} < {f3}"])


@A.kind("find-the-mistake", 3, [(300, 200, 10, 5), (240, 160, 5, 10), (250, 350, 20, 10)])
def _(b, g, u, d):
    up, dn, bad = dec(Q(100 + u, 100)), dec(Q(100 - d, 100)), dec(Q(d, 100))
    bn = b * Q(100 + u, 100)
    new = bn + g * Q(100 - d, 100)
    s = b + g
    assert new.q == bn.q == 1
    fin = f"{dec(Q(u + d, 100))}x = {rat(new - Q(100 - d, 100) * s)}"
    return P(f"Өнгөрсөн жил сургуульд ${s}$ сурагч байв. Энэ жил хөвгүүдийн тоо ${u}\\%$-иар нэмэгдэж, охидын тоо ${d}\\%$-иар цөөрч, бүгд ${new}$ сурагч болжээ. Өнгөрсөн жил $x$ хөвгүүн, $y$ охин байсан гэж аваад Болд $x + y = {s}$, ${up}x + {bad}y = {new}$ гэж бичив. Нэг коэффициент буруу. Алдааг засаж $x$-ийг олоорой.",
             f"Last year a school had ${s}$ pupils. This year the number of boys went up by ${u}\\%$, the number of girls went down by ${d}\\%$, and there are ${new}$ pupils in all. Bold let $x$ be last year's boys and $y$ last year's girls, and wrote $x + y = {s}$, ${up}x + {bad}y = {new}$. One coefficient is wrong. Correct it and find $x$.",
             n(b), [(n(g), "reversed", ("Энэ нь өнгөрсөн жилийн охидын тоо.", "That is the number of girls last year.")), (n(bn), "stopped", ("Энэ нь энэ жилийн хөвгүүдийн тоо. $x$ нь өнгөрсөн жилийнх.", "That is the number of boys this year. $x$ is last year's.")), (n(new - bn), "reversed", ("Энэ нь энэ жилийн охидын тоо.", "That is the number of girls this year."))],
             (f"${d}\\%$-иар цөөрвөл ${100-d}\\%$ нь үлдэнэ: ${up}x + {dn}y = {new}$. $y = {s} - x$ гэж орлуулбал ${fin}$, $x = {b}$.", f"After a drop of ${d}\\%$, ${100-d}\\%$ is left: ${up}x + {dn}y = {new}$. Substituting $y = {s} - x$ gives ${fin}$, so $x = {b}$."),
             (f"Охидын тоо ${d}\\%$-иар цөөрсний дараа хэдэн хувь нь үлдэх вэ?", f"What percentage of the girls is left after a drop of ${d}\\%$?"),
             [f"Eq({b}+{g}, {s})", f"Eq({b}+{b}*Rational({u},100)+{g}-{g}*Rational({d},100), {new})"])


@A.kind("modelling", 3, [(3, 7, 1, 1), (7, 10, 2, 1), (5, 8, 1, 2)])
def _(a, b, p, q):
    u, v = Q(a + p, b + p), Q(a - q, b - q)
    fr = lambda s, t: f"${F(s, t)}$"
    side = lambda w, k: f"{w.q}(x {sg(k)}) = {'' if w.p == 1 else w.p}{'(' if w.p != 1 else ''}y {sg(k)}{')' if w.p != 1 else ''}"
    e, f = side(u, p), side(v, -q)
    return P(f"Бутархайн хүртвэр, хуваарь тус бүр дээр {W(p, 'acc')} нэмбэл ${rat(u)}$, тус бүрээс {W(q, 'acc')} хасвал ${rat(v)}$ бутархайтай тэнцүү болно. Анхны бутархайг олоорой.",
             f"If ${p}$ is added to both the numerator and the denominator of a fraction, it becomes equal to ${rat(u)}$. If ${q}$ is subtracted from both, it becomes equal to ${rat(v)}$. Find the original fraction.",
             fr(a, b), [(fr(b, a), "reversed", ("Хүртвэр ба хуваарийн байрыг сольжээ.", "The numerator and the denominator are swapped.")), (fr(a + p, b + p), "stopped", ("Энэ нь тоо нэмсний дараах бутархай.", "That is the fraction after adding.")), (fr(a - q, b - q), "stopped", ("Энэ нь тоо хассаны дараах бутархай.", "That is the fraction after subtracting."))],
             (f"Бутархайг ${F('x', 'y')}$ гэвэл ${e}$, ${f}$. Системийг бодоход $x = {a}$, $y = {b}$.", f"Call the fraction ${F('x', 'y')}$. Then ${e}$ and ${f}$. The system gives $x = {a}$, $y = {b}$."),
             ("Хүртвэрийг $x$, хуваарийг $y$ гэж тэмдэглээд пропорцоос шугаман тэгшитгэл гаргаарай.", "Call the numerator $x$ and the denominator $y$, and turn each proportion into a linear equation."),
             [f"Eq(Rational({a}+{p}, {b}+{p}), {S(u)})", f"Eq(Rational({a}-{q}, {b}-{q}), {S(v)})", f"Ne({u.q}*{v.p}, {v.q}*{u.p})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Параметртэй шугаман систем", "Linear systems with a parameter"),
         ("Параметрийг мэдэгдэж байгаа тоо мэт үзээд бодно.", "Treat the parameter as a known number and solve."),
         ("Параметрээс хамаарч шийд, шийдийн тоо яаж өөрчлөгдөхийг тогтоох.", "Find how a parameter changes the solution and the number of solutions."),
         ("Зүүн талын коэффициентууд пропорциональ үед л систем ганц шийдгүй болно.", "A system stops having a single solution only when the coefficients on the left are proportional."))


@B.kind("direct", 1, [(2, 3, 1, 2, 5), (3, -2, 4, 3, 1), (-1, 4, 3, 2, 7)])
def _(p, q, c2, k, c1):
    a = k * p
    assert c1 != k * c2
    f = f"{ex((1, 'ax'), (k*q, 'y'))} = {c1}"
    return P(f"$a$-гийн нэг утгаас бусад бүх утганд ${two(f, e2(p, q, c2))}$ систем ганц шийдтэй. Тэр нэг утгыг олоорой.", f"The system ${two(f, e2(p, q, c2))}$ has exactly one solution for every value of $a$ except one. Find that value.",
             n(a), [(n(-a), "sign"), (n(p), "arith", ("$x$-ийн коэффициентуудыг тэнцүүлжээ. $y$-ийн коэффициентууд хэд дахин ялгаатайг хараарай.", "The coefficients of $x$ were made equal. Look at how many times the coefficients of $y$ differ.")), (n(k * q), "reversed", ("Энэ нь $y$-ийн коэффициент.", "That is the coefficient of $y$.")), (n(k), "stopped", ("Энэ нь зөвхөн үржүүлэгч.", "That is only the multiplier."))],
             (f"$y$-ийн коэффициентууд ${k}$ дахин ялгаатай: ${k*q} = {k} \\cdot {par(q)}$. $x$-ийнх ч мөн адил бол шулуунууд параллель: $a = {k} \\cdot {par(p)} = {a}$.", f"The coefficients of $y$ differ by a factor of ${k}$: ${k*q} = {k} \\cdot {par(q)}$. If those of $x$ do too, the lines are parallel: $a = {k} \\cdot {par(p)} = {a}$."),
             ("Хоёр шулуун ямар үед ганц цэгт огтлолцохгүй вэ?", "When do two lines not meet in a single point?"), [f"Eq(({a})*({q}) - ({k*q})*({p}), 0)", f"Ne({k}*({c2}), {c1})"])


@B.kind("explain", 2, [0, 1, 2])
def _(i):
    s, a, w, why, c = [
        (("«$ax + by = 0$, $cx + dy = 0$ систем $(0,\\ 0)$-ээс өөр шийдгүй.»", "“The system $ax + by = 0$, $cx + dy = 0$ has no solution other than $(0,\\ 0)$.”"), SOME,
         [("$x + y = 0$ ба $2x + 2y = 0$ системийг шалгаарай.", "Look at the system $x + y = 0$, $2x + 2y = 0$."), ("$x + y = 0$ ба $x - y = 0$ системийг шалгаарай.", "Look at the system $x + y = 0$, $x - y = 0$.")],
         ("$(0,\\ 0)$ үргэлж шийд болно. $x + y = 0$, $x - y = 0$ үед өөр шийд байхгүй, харин $x + y = 0$, $2x + 2y = 0$ үед $(1,\\ -1)$ зэрэг олон шийд бий.", "$(0,\\ 0)$ is always a solution. For $x + y = 0$, $x - y = 0$ there is no other, but $x + y = 0$, $2x + 2y = 0$ has many more, such as $(1,\\ -1)$."), ["Eq(1 + (-1), 0)", "Eq(2*1 + 2*(-1), 0)", "Ne(1 - (-1), 0)"]),
        (("«$(1,\\ 2)$ ба $(3,\\ 5)$ хоёулаа хоёр хувьсагчтай шугаман системийн шийд бол систем төгсгөлгүй олон шийдтэй.»", "“If $(1,\\ 2)$ and $(3,\\ 5)$ are both solutions of a linear system in two unknowns, the system has infinitely many solutions.”"), ALWAYS,
         [("Хоёр өөр цэгийг дайрсан шулуун хэд вэ?", "How many lines pass through two different points?"), ("$3x - 2y = -1$ ба $6x - 4y = -2$ системийг шалгаарай.", "Look at the system $3x - 2y = -1$, $6x - 4y = -2$.")],
         ("Хоёр цэгийг ганц шулуун дайрна. Тиймээс тэгшитгэл бүр нэг ижил шулууныг илэрхийлнэ, түүний цэг бүр шийд болно.", "Only one line passes through two points. So every equation describes that same line, and each of its points is a solution."), ["Eq(3*1 - 2*2, -1)", "Eq(3*3 - 2*5, -1)"]),
        (("«$x$, $y$ хувьсагчтай хоёр шугаман тэгшитгэлийн систем яг хоёр шийдтэй.»", "“A system of two linear equations in $x$ and $y$ has exactly two solutions.”"), NEVER,
         [("Хоёр шулуун яг хоёр ерөнхий цэгтэй байж чадах уу?", "Can two lines have exactly two points in common?"), ("Хоёр шулуун хоёр ерөнхий цэгтэй бол давхцана. Тэгвэл шийд нь хэд болох вэ?", "If two lines share two points, they are the same line. How many solutions are there then?")],
         ("Хоёр шулуун $0$, $1$ эсвэл төгсгөлгүй олон ерөнхий цэгтэй. Яг $2$ байж чадахгүй.", "Two lines have $0$, $1$ or infinitely many points in common. It can never be exactly $2$."), None)][i]
    return P(s[0] + THREE[0], s[1] + THREE[1], a, claim(a, w), why, ("Хоёр шулууны байрлалыг төсөөлөөрэй.", "Picture how the two lines can lie."), c)


@B.kind("reverse", 3, [(4, 9, 8, 12, 6), (2, 8, 3, 6, 4), (1, 9, 2, -6, -3)])
def _(p, q, c, d, a):
    assert a * a == p * q and Q(a, q) == Q(p, a) == Q(c, d) and Q(-a, q) != Q(c, d)
    s = two(f"ax + {cf(p, 'y')} = {c}", f"{q}x + ay = {d}")
    chain = f"{F('a', q)} = {rat(Q(c, d))}"
    return P(f"${s}$ систем төгсгөлгүй олон шийдтэй байх $a$-г олоорой.", f"Find the value of $a$ for which the system ${s}$ has infinitely many solutions.",
             vals("a", a), [(vals("a", -a), "sign", ("Энэ утганд зүүн талууд пропорциональ боловч баруун талууд тэгж харьцахгүй. Систем шийдгүй болно.", "For this value the left sides are proportional but the right sides are not. The system has no solution.")),
                            (vals("a", -a, a), "one-equation", ("Хоёр утганд зүүн талууд пропорциональ. Баруун талыг бас шалгаарай.", "For both values the left sides are proportional. Check the right sides as well.")), (vals("a", p * q), "arith", (f"$a^2 = {p*q}$ гэж гарна. Квадрат язгуур аваагүй байна.", f"The condition is $a^2 = {p*q}$. The square root was not taken."))],
             (f"Зүүн тал: ${F('a', q)} = {F(p, 'a')}$, $a^2 = {p*q}$, $a = \\pm {abs(a)}$. Баруун талуудын харьцаа ${rat(Q(c, d))}$ тул ${chain}$, $a = {a}$.", f"Left sides: ${F('a', q)} = {F(p, 'a')}$, so $a^2 = {p*q}$ and $a = \\pm {abs(a)}$. The ratio of the right sides is ${rat(Q(c, d))}$, so ${chain}$ and $a = {a}$."),
             ("Нэг тэгшитгэл нөгөөгийн үржвэр байх ёстой. Гурван харьцааг бүгдийг нь шалгаарай.", "One equation must be a multiple of the other. Check all three ratios."),
             [f"Eq(Rational({a},{q}), Rational({p},{a}))", f"Eq(Rational({a},{q}), Rational({c},{d}))", f"Ne(Rational({-a},{q}), Rational({c},{d}))"])


@B.kind("multi-step", 3, [((2, 1), (1, -1), (2, 1), (3, 1), 3), ((1, 1), (1, -1), (3, -2), (2, 5), -3), ((2, 1), (3, -1), (1, 4), (1, 1), 8)])
def _(e, f, u, g, a):
    k1, k2 = e[0] * u[0] + e[1] * u[1], f[0] * u[0] + f[1] * u[1]
    k = g[0] * u[0] + g[1] * u[1]
    c = k * a
    x, y = u[0] * a, u[1] * a
    s = two(f"{e2(*e)} = {cf(k1, 'a')}", f"{e2(*f)} = {cf(k2, 'a')}")
    return P(f"${s}$ системийн шийд ${e2(*g, c)}$ тэгшитгэлийг бас хангана. $a$-г олоорой.", f"The solution of the system ${s}$ also satisfies ${e2(*g, c)}$. Find $a$.",
             n(a), [(n(x), "stopped", ("Энэ нь $x$-ийн утга.", "That is the value of $x$.")), (n(y), "stopped", ("Энэ нь $y$-ийн утга.", "That is the value of $y$.")), (n(c), "stopped", ("Баруун талын тоог авчээ. $x$, $y$-ийг эхлээд $a$-гаар илэрхийлнэ.", "That is the number on the right. First write $x$ and $y$ in terms of $a$.")), (n(-a), "sign")],
             (f"Системээс $x = {cf(u[0], 'a')}$, $y = {cf(u[1], 'a')}$. Орлуулбал ${cf(k, 'a')} = {c}$, $a = {a}$.", f"The system gives $x = {cf(u[0], 'a')}$, $y = {cf(u[1], 'a')}$. Substituting, ${cf(k, 'a')} = {c}$ and $a = {a}$."),
             ("Эхлээд $x$, $y$-ийг $a$-гаар илэрхийлээрэй.", "First write $x$ and $y$ in terms of $a$."), [ck(*e, k1 * a, x, y), ck(*f, k2 * a, x, y), ck(*g, c, x, y)])


@B.kind("figure", 3, [((0, 1), (1, 5), (4, 3)), ((0, -2), (2, 4), (5, 3)), ((0, 4), (3, -2), (4, 6))])
def _(p, a, b):
    b0 = p[1]
    ka, kb = Q(a[1] - b0, a[0]), Q(b[1] - b0, b[0])
    lo, hi = sorted((ka, kb))
    I = lambda u, v, s="\\le": dbl(*sorted((u, v)), "k", s)
    f = f"kx {sg(b0)}"
    return P(f"Зурагт $AB$ хэрчмийг өгчээ. $y = {f}$ шулуун $P$ цэгийг дайрна. Энэ шулуун $AB$ хэрчимтэй ерөнхий цэгтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the segment $AB$. The line $y = {f}$ passes through $P$. Write, as a double inequality, all the values of $k$ for which this line has a point in common with the segment $AB$.",
             I(lo, hi), [(I(lo, hi, "<"), "boundary", ("Шулуун $A$ эсвэл $B$ цэгийг дайрахад ч ерөнхий цэгтэй.", "When the line passes through $A$ or $B$, it also has a common point.")), (I(a[1], b[1]), "wrong-story", ("Энэ нь хэрчмийн цэгүүдийн $y$ координат. $k$ бол налалт.", "Those are the $y$-coordinates on the segment. $k$ is a slope.")), (I(1 / lo, 1 / hi), "reversed", ("Налалтыг $x$-ийн өөрчлөлтийг $y$-ийнхэд хувааж олжээ. Эсрэгээр хуваана.", "The change in $x$ was divided by the change in $y$. It is the other way round."))],
             (f"Шулуун $A$-г дайрахад $k = {rat(ka)}$, $B$-г дайрахад $k = {rat(kb)}$. Шулуун $P$ цэгийг тойрон эргэхэд хэрчмийг энэ хоёр байрлалын хооронд огтолно.", f"Through $A$: $k = {rat(ka)}$. Through $B$: $k = {rat(kb)}$. As the line turns about $P$, it cuts the segment between these two positions."),
             ("Шулуун $A$ ба $B$ цэгийг дайрах үеийн налалтыг олоорой.", "Find the slopes of the lines from $P$ through $A$ and through $B$."),
             [f"Eq(({S(ka)})*{a[0]}+({b0}), {a[1]})", f"Eq(({S(kb)})*{b[0]}+({b0}), {b[1]})", f"{S(lo)} < {S(hi)}"],
             fig=plane(x=(-2, 6), y=(-3, 7), paths=[[a, b]], points=[(*p, "P"), (*a, "A"), (*b, "B")]))


@B.kind("multi-step", 4, [((1, 2), (2, -1)), ((1, -1), (-3, 2)), ((2, 1), (1, 3))])
def _(u, v):
    x, y = ex((u[0], "t"), (u[1], "")), ex((v[0], "t"), (v[1], ""))
    m = Q(v[0], u[0])
    b = v[1] - m * u[1]
    s = two(f"x + y = {ex((u[0]+v[0], 't'), (u[1]+v[1], ''))}", f"x - y = {ex((u[0]-v[0], 't'), (u[1]-v[1], ''))}")
    L = lambda p, q: f"$y = {lin(p, q)}$"
    t = ex((1, "x"), (-u[1], ""))
    t = t if u[0] == 1 else F(t, u[0])
    return P(f"$t$-гийн утга бүрд ${s}$ систем ганц шийдтэй. Эдгээр бүх $(x,\\ y)$ цэг нэг шулуун дээр оршино. Шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"For every value of $t$ the system ${s}$ has one solution. All these points $(x,\\ y)$ lie on one line. Write its equation in the form $y = mx + b$.",
             L(m, b), [(L(m, v[1]), "arith", ("$t$-г $x$-ээр илэрхийлэхдээ тогтмол тоог нь орхижээ.", "The constant was dropped when $t$ was written in terms of $x$.")), (L(-m, b), "sign", ("Налалтын тэмдгийг шалгаарай.", "Check the sign of the slope.")), (L(m, -b), "sign", ("Сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant term."))],
             (f"Тэгшитгэлүүдийг нэмж, хасаад $x = {x}$, $y = {y}$. Эхнийхээс $t = {t}$. $y$-ийн илэрхийлэлд орлуулбал $y = {lin(m, b)}$.", f"Adding and subtracting the equations gives $x = {x}$, $y = {y}$. From the first, $t = {t}$. Putting this into $y$ gives $y = {lin(m, b)}$."),
             ("$x$, $y$-ийг $t$-гээр илэрхийлээд, дараа нь $t$-г зайлуулаарай.", "Write $x$ and $y$ in terms of $t$, then remove $t$."), [f"Eq(expand({S(m)}*({u[0]}*t+({u[1]}))+({S(b)})), {v[0]}*t+({v[1]}))"])


@B.kind("multi-step", 4, [(2, 1, 5), (3, 2, 2), (-1, 4, 8)])
def _(m, k, c):
    N = c + k
    d = [i for i in range(1, N + 1) if N % i == 0]
    r = 2 * len(d)
    q = ex((1, "a"), (-m, ""))
    s = two(f"y = {lin(m, k)}", f"ax - y = {c}")
    dv = f"\\pm {',\\ \\pm '.join(map(str, d))}"
    return P(f"$a$ нь бүхэл тоо. $a$-гийн хэдэн утганд ${s}$ системийн шийд дэх $x$, $y$ хоёулаа бүхэл тоо байх вэ?", f"$a$ is an integer. For how many values of $a$ does the system ${s}$ have a solution in which $x$ and $y$ are both integers?",
             n(r), [(n(len(d)), "one-of-two", (f"{W(N, 'gen')} сөрөг хуваагчдыг орхижээ.", f"The negative divisors of ${N}$ were left out.")), (n(r - 1), "count"), (n(r + 1), "count", (f"${q} = 0$ байж болохгүй.", f"${q}$ cannot be $0$."))],
             (f"Орлуулбал $({q})x = {N}$. $x$ бүхэл байхын тулд ${q}$ нь {W(N, 'gen')} хуваагч байна: ${dv}$. Нийт ${r}$ утга. Тэр үед $y$ ч бүхэл.", f"Substituting gives $({q})x = {N}$. For an integer $x$, ${q}$ must divide ${N}$: ${dv}$. That is ${r}$ values, and $y$ is then an integer too."),
             ("Нэг тэгшитгэлийг нөгөөд орлуулж, $x$-ийн өмнөх үржигдэхүүнийг хараарай.", "Substitute one equation into the other and look at the factor in front of $x$."),
             [f"Eq(2*divisor_count({N}), {r})", f"Eq({c}+{k}, {N})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Гурван хувьсагчтай систем", "Systems in three unknowns"),
         ("Нэг хувьсагчийг хоёр удаа устгаад хоёр хувьсагчтай системд шилжинэ. Шийдийг $(x,\\ y,\\ z)$ хэлбэрээр бичнэ.", "Remove the same unknown twice to reach a system in two unknowns. Write solutions as $(x,\\ y,\\ z)$."),
         ("Гурван хувьсагчтай шугаман системийг үе шаттай устгаж бодох.", "Solve a linear system in three unknowns by elimination in stages."),
         ("$3 \\times 3$ системээс $2 \\times 2$ систем, дараа нь нэг хувьсагчтай тэгшитгэл гаргана.", "Go from a $3 \\times 3$ system to a $2 \\times 2$ system, then to one equation in one unknown."))


def t3(s):
    x, y, z = s
    tt = lambda *t: f"${tr(t)}$"
    opp = lambda v: (f"${v}$-ийн тэмдэг эсрэг байна.", f"The sign of ${v}$ is the opposite.")
    return [(tt(z, y, x), "reversed", ("Утгуудыг $z,\\ y,\\ x$ дарааллаар бичжээ.", "The values are written in the order $z,\\ y,\\ x$.")), (tt(x, -y, z), "sign", opp("y")), (tt(-x, y, z), "sign", opp("x")), (tt(x, y, -z), "sign", opp("z"))]


def with_rhs(e, s):
    return (*e, sum(i * j for i, j in zip(e, s)))


@C.kind("direct", 1, [((1, 2, -1), (0, 3, 1), 2, (4, 1, 3)), ((3, -1, 2), (0, 2, -1), 3, (-2, 3, 5)), ((2, 3, 1), (0, 1, -2), -4, (-1, 4, 2))])
def _(p, q, r, s):
    a, b, c = with_rhs(p, s), with_rhs(q, s), (0, 0, r, r * s[2])
    sy = two(e3(a), e3(b), e3(c))
    return P(f"Системийг доод тэгшитгэлээс нь эхэлж бодоорой: ${sy}$ Шийдийг $(x,\\ y,\\ z)$ хэлбэрээр бичээрэй.", f"Solve the system, starting from the last equation: ${sy}$ Write the solution as $(x,\\ y,\\ z)$.",
             f"${tr(s)}$", t3(s),
             (f"$z = {s[2]}$. Хоёр дахь тэгшитгэлээс $y = {s[1]}$, эхнийхээс $x = {s[0]}$.", f"$z = {s[2]}$. The second equation then gives $y = {s[1]}$, and the first gives $x = {s[0]}$."),
             ("Доод тэгшитгэлд нэг л хувьсагч байна.", "The last equation has only one unknown."), [ck3(a, s), ck3(b, s), ck3(c, s)])


@C.kind("stripped-drill", 1, [((2, 3, -1, 4), (1, -1, 2, 5), 2, "z"), ((1, -2, 3, 1), (4, 1, -9, 2), 3, "z"), ((3, 1, 2, 6), (2, -4, 3, 1), 4, "y")])
def _(e, f, m, v):
    g, h = comb(m, e, 1, f), comb(m, e, -1, f)
    me = tuple(m * i for i in e)
    assert g["xyz".index(v)] == 0
    E_ = lambda t: f"${e3(t)}$"
    sy = two(e3(e), e3(f))
    return P(f"${sy}$ системийн эхний тэгшитгэлийг {W(m, 'ins')} үржүүлж хоёр дахь дээр нэмэв. Гарсан тэгшитгэлийг бичээрэй.", f"In the system ${sy}$ the first equation is multiplied by ${m}$ and added to the second. Write the equation that comes out.",
             E_(g), [(E_((*g[:3], e[3] + f[3])), "right-side"), (E_((e[0] + f[0], *g[1:])), "arith", ("$x$-ийн гишүүнийг үржүүлэхээ мартжээ.", "The $x$ term was not multiplied.")), (E_(h), "sign", ("Нэмэхийн оронд хасжээ.", "The equations were subtracted, not added."))],
             (f"Үржүүлэхэд ${e3(me)}$. Хоёр дахь тэгшитгэлийг нэмэхэд ${v}$ устаж, ${e3(g)}$ гарна.", f"Multiplying gives ${e3(me)}$. Adding the second equation removes ${v}$ and leaves ${e3(g)}$."),
             ("Гишүүн бүрийг, баруун талыг ч мөн үржүүлнэ.", "Multiply every term, and the right side as well."),
             [f"Eq(expand({m}*({e[0]}*x+({e[1]})*y+({e[2]})*z)+({f[0]}*x+({f[1]})*y+({f[2]})*z)), {g[0]}*x+({g[1]})*y+({g[2]})*z)", f"Eq({m}*({e[3]})+({f[3]}), {g[3]})"])


@C.kind("find-the-mistake", 2, [((3, 2, 1, 13), (1, -4, 1, 3)), ((5, -1, 2, 8), (2, -3, 2, 4)), ((4, 3, -1, 9), (6, -2, -1, 1))])
def _(e, f):
    g = comb(1, e, -1, f)
    bad = (g[0], e[1] + f[1], 0, g[3])
    E_ = lambda t: f"${e3(t)}$"
    sy = two(e3(e), e3(f))
    return P(f"${sy}$ системээс $z$-ийг устгахын тулд Номин эхний тэгшитгэлээс хоёр дахийг хасаж, ${e3(bad)}$ гэж бичжээ. Алдааг засаж, хасахад гарах зөв тэгшитгэлийг бичээрэй.", f"To remove $z$ from the system ${sy}$, Nomin subtracted the second equation from the first and wrote ${e3(bad)}$. Correct the mistake and write the equation that the subtraction really gives.",
             E_(g), [(E_(bad), "sign", ("Энэ нь Номингийн бичсэн тэгшитгэл. $y$-ийн гишүүнийг шалгаарай.", "That is the equation Nomin wrote. Check the $y$ term.")), (E_((*g[:3], e[3] + f[3])), "sign", ("Баруун талуудыг нэмжээ. Тэднийг бас хасна.", "The right sides were added. They are subtracted too.")), (E_((g[0], -g[1], 0, g[3])), "sign", ("$y$-ийн гишүүний тэмдэг эсрэг байна.", "The sign of the $y$ term is the opposite."))],
             (f"$y$-ийн коэффициент: ${e[1]} - ({f[1]}) = {g[1]}$. Зөв тэгшитгэл: ${e3(g)}$.", f"The coefficient of $y$ is ${e[1]} - ({f[1]}) = {g[1]}$. The right equation is ${e3(g)}$."),
             ("Хасахдаа хоёр дахь тэгшитгэлийн гишүүн бүрийн тэмдгийг солино.", "When you subtract, every term of the second equation changes sign."),
             [f"Eq(expand(({e[0]}*x+({e[1]})*y+({e[2]})*z)-({f[0]}*x+({f[1]})*y+({f[2]})*z)), {g[0]}*x+({g[1]})*y)", f"Eq({e[3]}-({f[3]}), {g[3]})"])


# the last two entries say how z is removed: (i, j, p, q) is p * equation i + q * equation j
@C.kind("direct", 2, [((1, 1, 1), (2, -1, 3), (3, 2, -1), (2, -1, 3), (1, 3, 1, 1), (2, 3, 1, 3)), ((2, 1, -1), (1, 3, 1), (3, -2, 2), (-1, 2, 4), (1, 2, 1, 1), (1, 3, 2, 1)), ((1, -1, 2), (2, 3, 1), (4, 1, -1), (3, 1, -2), (2, 3, 1, 1), (1, 3, 1, 2))])
def _(a, b, c, s, u, v):
    E_ = [with_rhs(e, s) for e in (a, b, c)]
    g, h = (comb(w[2], E_[w[0] - 1], w[3], E_[w[1] - 1]) for w in (u, v))
    assert g[2] == h[2] == 0 and det3(a, b, c)
    MN, EN = ["эхний", "хоёр дахь", "гурав дахь"], ["first", "second", "third"]

    def step(w, t):
        i, j, k, m = w[0] - 1, w[1] - 1, w[2], w[3]
        if k > 1:
            i, j, k, m = j, i, m, k
        if m == 1:
            return (f"{MN[i].capitalize()} ба {MN[j]} тэгшитгэлийг нэмбэл ${e3(t)}$.", f"Adding the {EN[i]} and {EN[j]} equations gives ${e3(t)}$.")
        return (f"{MN[j].capitalize()} тэгшитгэлийг {W(m, 'ins')} үржүүлээд {MN[i]} дээр нэмбэл ${e3(t)}$.", f"Multiplying the {EN[j]} equation by ${m}$ and adding the {EN[i]} gives ${e3(t)}$.")
    st1, st2 = step(u, g), step(v, h)
    sy = two(*map(e3, E_))
    return P(f"Системийг бодоорой: ${sy}$ Шийдийг $(x,\\ y,\\ z)$ хэлбэрээр бичээрэй.", f"Solve the system: ${sy}$ Write the solution as $(x,\\ y,\\ z)$.",
             f"${tr(s)}$", t3(s),
             (f"$z$-ийг хоёр удаа устгая. {st1[0]} {st2[0]} Эндээс $x = {s[0]}$, $y = {s[1]}$, дараа нь $z = {s[2]}$.", f"Remove $z$ twice. {st1[1]} {st2[1]} So $x = {s[0]}$, $y = {s[1]}$, and then $z = {s[2]}$."),
             ("$z$-ийг устгах нь хялбар. Хоёр өөр хос тэгшитгэлээс $z$-ийг устгаарай.", "It is easy to remove $z$. Do it with two different pairs of equations."), [ck3(e, s) for e in E_] + [f"Ne({det3(a, b, c)}, 0)"])


@C.kind("multi-step", 3, [(2, 5, 4), (-1, 3, 6), (7, 2, -3)])
def _(x, y, z):
    a, b, c = y + z - x, x - y + z, x + y - z
    s = (x, y, z)
    T = a + b + c
    sy = two(f"-x + y + z = {a}", f"x - y + z = {b}", f"x + y - z = {c}")
    return P(f"Эхлээд гурван тэгшитгэлийг нэмээд, системийг бодоорой: ${sy}$ Шийдийг $(x,\\ y,\\ z)$ хэлбэрээр бичээрэй.", f"Solve the system, starting by adding all three equations: ${sy}$ Write the solution as $(x,\\ y,\\ z)$.",
             f"${tr(s)}$", [(f"${tr((2*x, 2*y, 2*z))}$", "arith", ("$x + y + z$-ээс эхний тэгшитгэлийг хасахад $x$ биш, $2x$ гарна.", "Subtracting the first equation from $x + y + z$ gives $2x$, not $x$.")), (f"${tr((a, b, c))}$", "one-equation", ("Энэ нь баруун талын тоонууд.", "Those are the numbers on the right sides.")), *t3(s)],
             (f"Нэмбэл $x + y + z = {T}$. Үүнээс эхний тэгшитгэлийг хасвал $2x = {2*x}$, хоёр дахийг хасвал $2y = {2*y}$, гурав дахийг хасвал $2z = {2*z}$.", f"Adding gives $x + y + z = {T}$. Subtracting the first equation leaves $2x = {2*x}$, the second $2y = {2*y}$, the third $2z = {2*z}$."),
             ("Нийлбэрээс тэгшитгэл бүрийг хасаж үзээрэй.", "Subtract each equation from the sum."), [ck3((-1, 1, 1, a), s), ck3((1, -1, 1, b), s), ck3((1, 1, -1, c), s)])


@C.kind("reverse", 3, [((1, 1, 1, 4), (1, -1, 2, 1), 2, 1), ((2, -1, 1, 3), (1, 2, -1, 5), 1, 2), ((1, 2, 3, 7), (1, 1, -1, 2), 3, -2)])
def _(e, f, p, q):
    g = comb(p, e, q, f)
    assert det3(e, f, g) == 0
    sy = two(e3(e), e3(f), f"{ex((g[0], 'x'), (g[1], 'y'), (g[2], 'z'))} = k")
    s = "-" if q < 0 else "+"
    m = lambda k, i: f"{'' if abs(k) == 1 else str(abs(k)) + ' \\cdot '}{i}"
    L = lambda t: ex((t[0], "x"), (t[1], "y"), (t[2], "z"))
    br = lambda k, t: f"{'' if abs(k) == 1 else abs(k)}({L(t)})" if abs(k) > 1 or s == "-" else L(t)
    rule = f"{br(p, e) if p > 1 else L(e)} {s} {br(q, f)}"
    num = f"{m(p, e[3])} {s} {m(q, f[3])}"
    return P(f"${sy}$ систем $k$-гийн зөвхөн нэг утганд шийдтэй. Тэр утгыг олоорой.", f"The system ${sy}$ has solutions for only one value of $k$. Find it.",
             n(g[3]), [(n(e[3] + f[3]), "arith", ("Эхний хоёр тэгшитгэлийг үржүүлэлгүй нэмжээ. Тэгвэл зүүн тал нь гурав дахьтай таарахгүй.", "The first two equations were added without multiplying. The left side then does not match the third.")), (n(p * f[3] + q * e[3]), "reversed", ("Хоёр үржүүлэгчийн байрыг сольжээ.", "The two multipliers are swapped.")), (n(p * e[3] - q * f[3]), "sign"), (n(p * e[3]), "stopped", ("Зөвхөн эхний тэгшитгэлийг ашиглажээ.", "Only the first equation was used."))],
             (f"${L(g)} = {rule}$. Гурав дахь тэгшитгэлийн баруун тал эхний хоёроос мөн ийм замаар гарах ёстой: $k = {num} = {g[3]}$. Өөр $k$-д $0 = 0$ биш, худал тэнцэтгэл гарна.", f"${L(g)} = {rule}$. The right side of the third equation must come from the first two in the same way: $k = {num} = {g[3]}$. For any other $k$ we get a false equality instead of $0 = 0$."),
             ("Гурав дахь тэгшитгэлийн зүүн талыг эхний хоёроос хэрхэн гаргах вэ?", "How can the left side of the third equation be made from the first two?"),
             [f"Eq(expand({p}*({e[0]}*x+({e[1]})*y+({e[2]})*z)+({q})*({f[0]}*x+({f[1]})*y+({f[2]})*z)), {g[0]}*x+({g[1]})*y+({g[2]})*z)", f"Eq({p}*{e[3]}+({q})*{f[3]}, {g[3]})"])


@C.kind("open", 3, [(12, 21), (10, 18), (15, 26)])
def _(a, b):
    d = b - a
    sol = [(a - d + z, d - 2 * z, z) for z in range(0, a + 1) if d - 2 * z >= 0]
    nat = [s for s in sol if min(s) > 0]
    r = len(nat)
    sy = two(f"x + y + z = {a}", f"x + 2y + 3z = {b}")
    lst = jn(map(tr, nat))
    return P(f"$x$, $y$, $z$ нь натурал тоонууд. ${sy}$ систем хэдэн шийдтэй вэ?", f"$x$, $y$ and $z$ are natural numbers. How many solutions does the system ${sy}$ have?",
             n(r), [(n(len(sol)), "boundary", ("$0$ натурал тоо биш.", "$0$ is not a natural number.")), (n(r - 1), "count"), (n(r + 2), "count"), (("төгсгөлгүй олон", "infinitely many"), "wrong-story", ("Бодит тоон дунд тийм. Энд зөвхөн натурал тоог авна.", "That is so for real numbers. Here only natural numbers count."))],
             (f"Хасвал $y + 2z = {d}$. Натурал $y$, $z$ бүрд $x = {a} - y - z$. Шийдүүд: ${lst}$. Нийт ${r}$.", f"Subtracting gives $y + 2z = {d}$. For each natural $y$ and $z$, $x = {a} - y - z$. The solutions are ${lst}$, ${r}$ in all."),
             ("Тэгшитгэлүүдийг хасаад $y$-ийг $z$-ээр илэрхийлээрэй.", "Subtract the equations and write $y$ in terms of $z$."), [f"Eq({s[0]}+{s[1]}+{s[2]}, {a})" for s in nat] + [f"Eq({s[0]}+2*{s[1]}+3*{s[2]}, {b})" for s in nat] + [f"Eq(floor(Rational({d}-1, 2)), {r})"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Гурван үл мэдэгдэгчтэй бодлого", "Problems with three unknowns"),
         ("Үл мэдэгдэгч бүрийг үсгээр тэмдэглэж, нөхцөл бүрээс нэг тэгшитгэл бичээрэй.", "Name each unknown and write one equation for each condition."),
         ("Хүснэгт, зураг, өгүүлбэрээс гурван хувьсагчтай систем зохиож бодох.", "Build and solve a system in three unknowns from a table, a figure or a story."),
         ("Гурван үл мэдэгдэгчид гурван нөхцөл хэрэгтэй.", "Three unknowns need three conditions."))


@D.kind("modelling", 2, [((2500, 1500, 6000), ((2, 1, 1), (3, 2, 1), (1, 1, 2)), 2), ((3000, 1000, 5500), ((1, 2, 1), (2, 1, 1), (4, 1, 2)), 0), ((2800, 1200, 7000), ((3, 1, 1), (2, 2, 1), (1, 3, 2)), 1)])
def _(pr, rows, w):
    assert det3(*rows)
    E_ = [with_rhs(r, pr) for r in rows]
    g, h = comb(1, E_[1], -1, E_[0]), comb(1, E_[2], -2, E_[0])
    assert g[2] == h[2] == 0
    nm = [("Хуушуур", "Meat pastry"), ("Цай", "Tea"), ("Салат", "Salad")]
    bod = lambda t: [[f"{t} ${i+1}$", *[f"${v}$" for v in r[:3]], f"${big(r[3])}$"] for i, r in enumerate(E_)]
    T = lambda v: (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")
    pos = lambda t: t if (t[0] or t[1]) > 0 else tuple(-i for i in t)
    e = lambda t: f"{ex((t[0], 'x'), (t[1], 'y'))} = {big(t[3])}"
    wr = [(T(pr[i]), "reversed", (f"Энэ нь {['хуушуурын', 'цайны', 'салатын'][i]} үнэ.", f"That is the price of a {nm[i][1].lower()}.")) for i in range(3) if i != w]
    return P(f"Гурван ширээний захиалга ба төлбөр (₮):{table(['', *[q[0] for q in nm], 'Төлбөр'], bod('Ширээ'))}Нэг {nm[w][0].lower()} хэдэн төгрөг вэ?", f"The orders and bills (₮) of three tables:{table(['', *[q[1] for q in nm], 'Bill'], bod('Table'))}How many tugriks does one {nm[w][1].lower()} cost?",
             T(pr[w]), [*wr, (T(sum(pr)), "stopped", ("Энэ нь гурван зүйлийн үнийн нийлбэр.", "That is the price of all three together."))],
             (f"Хуушуур $x$, цай $y$, салат $z$ төгрөг гэе. Эхний хоёр ширээний тэгшитгэлээс $z$-ийг устгавал ${e(pos(g))}$, эхний ба гурав дахиас устгавал ${e(pos(h))}$. Эндээс $x = {pr[0]}$, $y = {pr[1]}$, $z = {pr[2]}$.", f"Let a pastry cost $x$, a tea $y$ and a salad $z$ tugriks. Removing $z$ from the equations of tables one and two gives ${e(pos(g))}$, and from tables one and three ${e(pos(h))}$. So $x = {pr[0]}$, $y = {pr[1]}$, $z = {pr[2]}$."),
             ("Салатын үнийг хоёр удаа устгаж болно.", "The price of a salad can be removed twice."), [ck3(t, pr) for t in E_])


@D.kind("figure", 2, [((3, 4, 5), 2), ((2, 3, 4), 0), ((6, 3, 5), 1)])
def _(r, w):
    a, b, c = r
    ab, bc, ca = a + b, b + c, c + a
    X_ = (ca * ca + ab * ab - bc * bc) / (2 * ab)
    Y_ = math.sqrt(ca * ca - X_ * X_)
    nm, opp = "ABC"[w], [bc, ca, ab][w]
    near = [ab, ab, bc][w]
    fig = geo_fig({"A": (0, 0), "B": (ab, 0), "C": (X_, Y_)}, [circle("A", a), circle("B", b), circle("C", c), seg("A", "B"), seg("B", "C"), seg("C", "A")], show="ABC", height=210)
    cm = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    return P(f"Зурагт $A$, $B$, $C$ төвтэй гурван тойрог хос хосоороо шүргэлцэнэ. Төвүүдийн хоорондох зай: $AB = {ab}$ см, $BC = {bc}$ см, $CA = {ca}$ см. ${nm}$ төвтэй тойргийн радиусыг олоорой.", f"In the figure the circles with centres $A$, $B$ and $C$ touch each other in pairs. The distances between the centres are $AB = {ab}$ cm, $BC = {bc}$ cm and $CA = {ca}$ cm. Find the radius of the circle with centre ${nm}$.",
             cm(r[w]), [*[(cm(r[i]), "reversed", (f"Энэ нь ${'ABC'[i]}$ төвтэй тойргийн радиус.", f"That is the radius of the circle with centre ${'ABC'[i]}$.")) for i in range(3) if i != w], (cm(Q(near, 2)), "arith", ("Төвүүдийн зайг хагасалжээ. Хоёр радиус тэнцүү биш.", "The distance between two centres was halved. The two radii are not equal."))],
             (f"Радиусуудыг $a$, $b$, $c$ гэвэл $a + b = {ab}$, $b + c = {bc}$, $a + c = {ca}$. Нэмж $2$-т хуваавал $a + b + c = {a+b+c}$. Асуусан радиус: ${a+b+c} - {opp} = {r[w]}$.", f"Call the radii $a$, $b$, $c$. Then $a + b = {ab}$, $b + c = {bc}$, $a + c = {ca}$. Adding and halving gives $a + b + c = {a+b+c}$. The radius asked for is ${a+b+c} - {opp} = {r[w]}$."),
             ("Гадна талаараа шүргэлцсэн хоёр тойргийн төвийн хоорондох зай радиусуудын нийлбэртэй тэнцүү.", "When two circles touch from outside, the distance between the centres is the sum of the radii."), [f"Eq(Rational({ab}+{bc}+{ca}, 2) - {opp}, {r[w]})"], fig=fig)


@D.kind("modelling", 3, [(275, 0), (384, 1), (631, 2)])
def _(N, i):
    h, t, u = N // 100, N // 10 % 10, N % 10
    rv = 100 * u + 10 * t + h
    d = rv - N
    s, e, w = [(("Аравтын орны цифр нь нөгөө хоёр цифрийн нийлбэртэй тэнцүү.", "The tens digit equals the sum of the other two digits."), "y = x + z", [176, 365]),
               (("Аравтын орны цифр нь нэгжийн орны цифрээс $2$ дахин их.", "The tens digit is $2$ times the units digit."), "y = 2z", [663, 267]),
               (("Зуутын орны цифр нь аравтын орны цифрээс $2$ дахин их.", "The hundreds digit is $2$ times the tens digit."), "x = 2y", [532, 424])][i]
    assert [t == h + u, t == 2 * u, h == 2 * t][i] and all(sum(map(int, str(q))) == h + t + u for q in w)
    mo = ("их", "larger") if d > 0 else ("бага", "smaller")
    return P(f"Гурван оронтой тооны цифрүүдийн нийлбэр ${h+t+u}$. {s[0]} Цифрүүдийг эсрэг дарааллаар бичвэл тоо {W(abs(d), 'ins')} {mo[0]} болно. Анхны тоог олоорой.", f"The digits of a three-digit number add up to ${h+t+u}$. {s[1]} Writing the digits in reverse order makes the number ${abs(d)}$ {mo[1]}. Find the original number.",
             n(N), [(n(rv), "reversed", ("Энэ нь цифрүүдийг эсрэгээр бичсэн тоо.", "That is the number with its digits reversed.")), *[(n(q), "wrong-story", ("Цифрүүдийн нийлбэр зөв. Нөгөө хоёр нөхцөлийг шалгаарай.", "The digit sum is right. Check the other two conditions.")) for q in w]],
             (f"Цифрүүдийг $x$, $y$, $z$ гэе. $x + y + z = {h+t+u}$, ${e}$, $(100z + 10y + x) - (100x + 10y + z) = {d}$. Сүүлийнхээс $z - x = {u-h}$. Эндээс $x = {h}$, $y = {t}$, $z = {u}$.", f"Call the digits $x$, $y$, $z$. Then $x + y + z = {h+t+u}$, ${e}$ and $(100z + 10y + x) - (100x + 10y + z) = {d}$. The last one gives $z - x = {u-h}$. So $x = {h}$, $y = {t}$, $z = {u}$."),
             ("Тоог $100x + 10y + z$ гэж бичээрэй.", "Write the number as $100x + 10y + z$."), [f"Eq(100*{u}+10*{t}+{h} - {N}, {d})", f"Eq({h}+{t}+{u}, {h+t+u})", [f"Eq({t}, {h}+{u})", f"Eq({t}, 2*{u})", f"Eq({h}, 2*{t})"][i]])


@D.kind("figure", 3, [(2, -3, 1), (-1, 4, 3), (3, 1, -4)])
def _(a, b, c):
    y = [a * x * x + b * x + c for x in (-1, 1, 2)]
    q = lambda *t: f"$y = {qd(*t)}$"
    tb = table(["$x$", "$-1$", "$1$", "$2$"], [["$y$", *map(n, y)]])
    return P(f"Хүснэгтийн гурван цэг $y = ax^2 + bx + c$ парабол дээр оршино.{tb}$a$, $b$, $c$-г олж, параболын тэгшитгэлийг бичээрэй.", f"The three points in the table lie on the parabola $y = ax^2 + bx + c$.{tb}Find $a$, $b$ and $c$, and write the equation of the parabola.",
             q(a, b, c), [(q(a, -b, c), "sign", ("$x = 1$ ба $x = -1$ дэх утгууд солигджээ.", "The values at $x = 1$ and $x = -1$ are swapped.")), (q(c, b, a), "reversed", ("$a$ ба $c$-гийн байрыг сольжээ. $x = 2$-ыг шалгаарай.", "$a$ and $c$ are swapped. Check $x = 2$.")), (q(-a, b, c + 2 * a), "one-equation", ("$x = 1$ ба $x = -1$ үед таарна. $x = 2$ үед шалгаарай.", "This fits at $x = 1$ and $x = -1$. Check $x = 2$."))],
             (f"$a - b + c = {y[0]}$, $a + b + c = {y[1]}$, $4a + 2b + c = {y[2]}$. Эхний хоёроос $2b = {y[1]-y[0]}$, $b = {b}$ ба $a + c = {a+c}$. Гурав дахиас $4a + c = {y[2]-2*b}$, иймд $a = {a}$, $c = {c}$.", f"$a - b + c = {y[0]}$, $a + b + c = {y[1]}$, $4a + 2b + c = {y[2]}$. The first two give $2b = {y[1]-y[0]}$, so $b = {b}$ and $a + c = {a+c}$. The third gives $4a + c = {y[2]-2*b}$, so $a = {a}$ and $c = {c}$."),
             ("$x$, $y$-ийн утгуудыг орлуулж гурван тэгшитгэл бичээрэй.", "Put in the values of $x$ and $y$ to get three equations."), [f"Eq({a}*({x})**2+({b})*({x})+({c}), {v})" for x, v in zip((-1, 1, 2), y)])


@D.kind("modelling", 3, [(3, 8, 1, ("Пропан", "propane")), (1, 4, 1, ("Метан", "methane")), (2, 6, 2, ("Этан", "ethane"))])
def _(c, h, k, nm):
    y, z = k * c, k * h // 2
    assert (2 * y + z) % 2 == 0
    x = (2 * y + z) // 2
    fm = f"\\text{{C}}{'' if c == 1 else f'_{c}'}\\text{{H}}_{h}"
    e = f"{'' if k == 1 else k}{fm} + x\\,\\text{{O}}_2 \\to y\\,\\text{{CO}}_2 + z\\,\\text{{H}}_2\\text{{O}}"
    kk = lambda v: f"{k} \\cdot {v}" if k > 1 else str(v)
    T = lambda *t: f"${tr(t)}$"
    return P(f"{nm[0]} шатах химийн урвалын тэгшитгэл: ${e}$. Элемент бүрийн атомын тоо сумны хоёр талд тэнцүү байна. $(x,\\ y,\\ z)$-ийг олоорой.", f"When {nm[1]} burns, the chemical equation is ${e}$. Each element has the same number of atoms on both sides of the arrow. Find $(x,\\ y,\\ z)$.",
             T(x, y, z), [(T(y + z, y, z), "arith", ("$\\text{CO}_2$ хүчилтөрөгчийн $2$ атомтай, $\\text{O}_2$ бас $2$ атомтай. Хүчилтөрөгчийн тэгшитгэлийг шалгаарай.", "$\\text{CO}_2$ holds $2$ oxygen atoms and so does $\\text{O}_2$. Check the equation for oxygen.")), (T(x, z, y), "swap-xy", ("$y$ ба $z$-ийн байрыг сольжээ.", "$y$ and $z$ are swapped.")), (T(y + z, y, 2 * z), "arith", ("$\\text{H}_2\\text{O}$ устөрөгчийн $2$ атомтай. $z$-ийг $2$-т хуваагаагүй байна.", "$\\text{H}_2\\text{O}$ holds $2$ hydrogen atoms. $z$ was not divided by $2$."))],
             (f"Нүүрстөрөгч: ${kk(c)} = y$. Устөрөгч: ${kk(h)} = 2z$. Хүчилтөрөгч: $2x = 2y + z$. Иймд $y = {y}$, $z = {z}$, $x = {x}$.", f"Carbon: ${kk(c)} = y$. Hydrogen: ${kk(h)} = 2z$. Oxygen: $2x = 2y + z$. So $y = {y}$, $z = {z}$, $x = {x}$."),
             ("Нүүрстөрөгч ($\\text{C}$), устөрөгч ($\\text{H}$), хүчилтөрөгч ($\\text{O}$) тус бүрд нэг тэгшитгэл бичээрэй.", "Write one equation each for carbon ($\\text{C}$), hydrogen ($\\text{H}$) and oxygen ($\\text{O}$)."), [f"Eq({k}*{c}, {y})", f"Eq({k}*{h}, 2*{z})", f"Eq(2*{x}, 2*{y}+{z})"])


@D.kind("modelling", 4, [(12, 15, 20), (10, 12, 15), (20, 24, 30)])
def _(a, b, c):
    s = Q(1, a) + Q(1, b) + Q(1, c)
    t = 2 / s
    assert t.q == 1 and all(s / 2 > Q(1, k) for k in (a, b, c))
    H_ = lambda v: (f"${rat(v)}$ цаг", f"${rat(v)}$ hours")
    return P(f"Усан санг эхний ба хоёр дахь хоолой хамтдаа ${a}$ цагт, хоёр ба гурав дахь нь ${b}$ цагт, эхний ба гурав дахь нь ${c}$ цагт дүүргэнэ. Гурвуулаа хамтдаа хэдэн цагт дүүргэх вэ?", f"The first and second pipes together fill a pool in ${a}$ hours, the second and third in ${b}$ hours, and the first and third in ${c}$ hours. In how many hours do all three fill it together?",
             H_(t), [(H_(t / 2), "stopped", ("Хоолой бүрийг хоёр удаа тоолжээ.", "Each pipe was counted twice.")), (H_(Q(a + b + c, 2)), "wrong-story", ("Хугацааг нэмж болохгүй. Нэг цагт дүүргэх хэсгүүдийг нэмнэ.", "Times cannot be added. Add the parts filled in one hour.")), (H_(Q(a + b + c, 3)), "wrong-story", ("Энэ нь гурван хугацааны дундаж. Гурван хоолой хамгийн хурдан хосоос ч хурдан дүүргэнэ.", "That is the average of the three times. Three pipes are faster than even the fastest pair."))],
             (f"Нэг цагт дүүргэх хэсгийг $x$, $y$, $z$ гэвэл $x + y = {F(1, a)}$, $y + z = {F(1, b)}$, $x + z = {F(1, c)}$. Нэмбэл $2(x + y + z) = {rat(s)}$, $x + y + z = {rat(s/2)}$. Иймд ${t}$ цаг.", f"Let the pipes fill $x$, $y$, $z$ of the pool in one hour: $x + y = {F(1, a)}$, $y + z = {F(1, b)}$, $x + z = {F(1, c)}$. Adding, $2(x + y + z) = {rat(s)}$, so $x + y + z = {rat(s/2)}$. That means ${t}$ hours."),
             ("Хоолой бүр нэг цагт сангийн ямар хэсгийг дүүргэхийг үл мэдэгдэгч болгоорой.", "Take as unknowns the part of the pool each pipe fills in one hour."), [f"Eq((Rational(1,{a})+Rational(1,{b})+Rational(1,{c}))/2, Rational(1,{t}))"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Шулуун ба муруй", "A line and a curve"),
         ("Шулууны тэгшитгэлийг муруйд орлуулж, $y$ бүрийг шулуунаас олоорой.", "Substitute the line into the curve and take each $y$ from the line."),
         ("Шулуун ба парабол, шулуун ба тойргийн огтлолцлыг олж хэрэглэх.", "Find and use the points where a line meets a parabola or a circle."),
         ("Орлуулахад нэг хувьсагчтай квадрат тэгшитгэл гарна.", "Substitution leaves a quadratic equation in one unknown."))


@E.kind("direct", 2, [(2, 1, -1, 4), (-1, 3, -2, 3), (3, -2, 1, 5)])
def _(m, b, r, s):
    B_, C_ = m - r - s, b + r * s
    p, q = (r, m * r + b), (s, m * s + b)
    f, l = qd(1, B_, C_), lin(m, b)
    return P(f"$y = {f}$ парабол, $y = {l}$ шулуун хоёрын огтлолцох бүх цэгийг $(x,\\ y)$ хэлбэрээр бичээрэй.", f"Find all the points where the parabola $y = {f}$ meets the line $y = {l}$. Write them as $(x,\\ y)$.",
             pp(p, q), [(pp((r, q[1]), (s, p[1])), "mispaired"), (pp(q), "one-of-two"), (vals("x", r, s), "stopped", ("Огтлолцол нь цэг. $y$ координатыг нь бас олоорой.", "The graphs meet in points. Find the $y$-coordinates too.")), (pp((r, 0), (s, 0)), "arith")],
             (f"${f} = {l}$ буюу ${qd(1, -r-s, r*s)} = 0$. $x = {r}$ эсвэл $x = {s}$. Шулуунаас харгалзан $y = {p[1]}$, $y = {q[1]}$.", f"${f} = {l}$, that is ${qd(1, -r-s, r*s)} = 0$, so $x = {r}$ or $x = {s}$. The line gives $y = {p[1]}$ and $y = {q[1]}$ in turn."),
             ("Хоёр баруун талыг тэнцүүлээрэй.", "Set the two right sides equal."), [f"Eq(({x})**2+({B_})*({x})+({C_}), {m}*({x})+({b}))" for x in (r, s)])


@E.kind("find-the-mistake", 2, [(13, 1, 2, -3), (34, -2, 5, -3), (20, 2, 2, -4)])
def _(r2, b, x1, x2):
    y1, y2 = x1 + b, x2 + b
    assert x1**2 + y1**2 == r2 == x2**2 + y2**2
    A4 = pp((x1, abs(y1)), (x1, -abs(y1)), (x2, abs(y2)), (x2, -abs(y2)))
    sy = two(f"x^2 + y^2 = {r2}", f"y = {lin(1, b)}")
    one = ("Хос бүрийг шулууны тэгшитгэлд шалгаарай. $x$-ийн утга бүрээс нэг хос хасагдана.", "Test each pair in the equation of the line. One pair goes for each value of $x$.")
    return P(f"${sy}$ системээс Дөлгөөн $x = {x1}$, $x = {x2}$ гэж зөв олоод, эдгээрийг тойргийн тэгшитгэлд орлуулж дөрвөн хос гаргажээ: {A4}. Эдгээрээс системийн шийд биш хоёр хосыг бичээрэй.", f"From the system ${sy}$ Dulguun correctly found $x = {x1}$ and $x = {x2}$. She put them into the equation of the circle and got four pairs: {A4}. Write the two pairs that are not solutions of the system.",
             pp((x1, -y1), (x2, -y2)), [(pp((x1, y1), (x2, y2)), "reversed", ("Энэ хоёр хос хоёр тэгшитгэлийг хоёуланг нь хангана.", "These two pairs satisfy both equations.")), (pp((x1, y1), (x1, -y1)), "one-equation", one), (pp((x2, y2), (x2, -y2)), "one-equation", one)],
             (f"$y = {lin(1, b)}$ шулуунаас $x = {x1}$ үед $y = {y1}$, $x = {x2}$ үед $y = {y2}$. Нөгөө хоёр хос тойрог дээр байгаа ч шулуун дээр байхгүй.", f"On the line $y = {lin(1, b)}$, $x = {x1}$ gives $y = {y1}$ and $x = {x2}$ gives $y = {y2}$. The other two pairs are on the circle but not on the line."),
             ("Хос бүрийг шулууны тэгшитгэлд орлуулаарай.", "Put each pair into the equation of the line."), [f"Eq(({x1})**2+({y1})**2, {r2})", f"Eq(({x2})**2+({y2})**2, {r2})", f"Ne({-y1}, {x1}+({b}))", f"Ne({-y2}, {x2}+({b}))"])


@E.kind("figure", 3, [(2, -2, (3, 4)), (-2, 11, (4, 3)), (3, -9, (4, 3))])
def _(m, b, p):
    x2 = Q(-2 * m * b, 1 + m * m) - p[0]
    q = (x2, m * x2 + b)
    assert q[0]**2 + q[1]**2 == 25 and p[0] * m + b == p[1]
    pr = Q(b * b - 25, 1 + m * m)
    l, qq = lin(m, b), qd(1 + m * m, 2 * m * b, b * b - 25)
    return P(f"Зурагт $x^2 + y^2 = 25$ тойрог ба $y = {l}$ шулууныг өгчээ. Нэг огтлолцох цэг нь ${pt(*p)}$. Нөгөө огтлолцох цэгийг бодож олоорой. Координатыг нь бутархайгаар бичээрэй.", f"The figure shows the circle $x^2 + y^2 = 25$ and the line $y = {l}$. They meet at ${pt(*p)}$. Calculate the other point where they meet. Write its coordinates as fractions.",
             pp(q), [(pp((q[1], q[0])), "swap-xy"), (pp((q[0], -q[1])), "sign", ("Энэ цэг тойрог дээр байгаа ч шулуун дээр байхгүй.", "This point is on the circle but not on the line.")), (pp((-p[0], -p[1])), "wrong-story", ("Энэ нь төвийн нөгөө талын цэг. Шулуун төвийг дайраагүй.", "That is the point opposite the centre. The line does not pass through the centre."))],
             (f"$x^2 + ({l})^2 = 25$, ${qq} = 0$. Нэг шийд нь $x = {p[0]}$, шийдүүдийн үржвэр ${rat(pr)}$ тул нөгөө нь $x = {rat(x2)}$, $y = {rat(q[1])}$.", f"$x^2 + ({l})^2 = 25$, so ${qq} = 0$. One solution is $x = {p[0]}$ and the product of the solutions is ${rat(pr)}$, so the other is $x = {rat(x2)}$, and $y = {rat(q[1])}$."),
             ("Орлуулахад гарах квадрат тэгшитгэлийн нэг шийд мэдэгдэж байна.", "You already know one solution of the quadratic equation that substitution gives."), [f"Eq({S(q[0])}**2+({S(q[1])})**2, 25)", f"Eq({m}*{S(q[0])}+({b}), {S(q[1])})", f"Eq({p[0]}**2+{p[1]}**2, 25)", f"Eq({m}*{p[0]}+({b}), {p[1]})"],
             fig=plane(paths=ring(5), lines=[(m, b)], points=[p]))


@E.kind("figure", 3, [(-4, 1, 2, -2, 3, 16), (-3, 2, 0, -1, 3, 7), (-5, 0, 4, -3, 3, 30)])
def _(c, m, b, r, s, N):
    g = {x: m * x + b - x * x - c - 1 for x in range(r + 1, s)}
    assert sum(g.values()) == N and m * r + b == r * r + c and m * s + b == s * s + c
    w = s - r
    f, l = qd(1, 0, c), lin(m, b)
    return P(f"Зурагт $y = {f}$ парабол ба $y = {l}$ шулууныг өгчээ. $x$, $y$ нь бүхэл тоо, ${f} < y < {l}$ байх $(x,\\ y)$ цэг хэд байна вэ?", f"The figure shows the parabola $y = {f}$ and the line $y = {l}$. How many points $(x,\\ y)$ with integers $x$ and $y$ satisfy ${f} < y < {l}$?",
             n(N), [(n(N + 2 * w), "boundary", ("Парабол ба шулуун дээрх цэгүүдийг ч тоолжээ. Хоёр тэмдэг хоёулаа хатуу.", "The points on the parabola and on the line were counted too. Both signs are strict.")), (n(N + w - 1), "boundary", ("Нэг хилийн цэгүүдийг ч тоолжээ.", "The points on one of the boundaries were counted too.")), (n(w - 1), "stopped", ("Энэ нь зөвхөн $x$-ийн боломжит утгын тоо.", "That is only the number of possible values of $x$."))],
             (f"$x = {r}$ ба $x = {s}$ үед графикууд огтлолцоно. $x = {jn(g)}$ үед цэгийн тоо харгалзан ${jn(g.values())}$. Нийт ${N}$.", f"The graphs meet at $x = {r}$ and $x = {s}$. For $x = {jn(g)}$ the numbers of points are ${jn(g.values())}$. In all there are ${N}$."),
             ("Бүхэл $x$ бүрийн хувьд парабол ба шулууны хооронд хэдэн бүхэл $y$ байгааг тоолоорой.", "For each integer $x$ count the integers $y$ between the parabola and the line."),
             [f"Eq(summation({m}*x+({b})-x**2-({c})-1, (x, {r+1}, {s-1})), {N})", f"Eq({r}**2+({c}), {m}*({r})+({b}))".replace(f"Eq({r}**2", f"Eq(({r})**2"), f"Eq({s}**2+({c}), {m}*({s})+({b}))"],
             fig=plane(paths=curve(lambda x: x * x + c, (-6, 6), (-6, 7)), lines=[(m, b)], y=(-6, 7)))


@E.kind("figure", 4, [(1, -2, 2, 1, -1, 3, 0), (-1, 4, 1, -2, -3, 2, 1), (Q(1, 2), -4, 1, 0, -2, 4, 0)])
def _(a, c, m, b, r, s, at):
    # parabola y = a x^2 + c, line y = m x + b; drawn at x = at, not at the best place
    pa, ln = (lambda x: a * x * x + c), (lambda x: m * x + b)
    xm = Q(m) / (2 * a)
    g = (-a, m, b - c) if a > 0 else (a, -m, c - b)  # the vertical distance as a quadratic in x
    h = lambda x: g[0] * x * x + g[1] * x + g[2]
    d = h(xm)
    assert h(r) == h(s) == 0 and at != xm and r < at < s
    D_ = Q(g[1])**2 - 4 * Q(g[0]) * g[2]
    lo, hi = sorted((float(pa(Q(at))), float(ln(Q(at)))))
    f, l = qd(a, 0, c), lin(m, b)
    return P(f"Зурагт $y = {f}$ парабол ба $y = {l}$ шулуун өгөгдсөн. Босоо $AB$ хэрчмийн нэг үзүүр парабол, нөгөө нь шулуун дээр, графикуудын хоёр огтлолцох цэгийн хооронд оршино. $AB$-ийн хамгийн их уртыг олоорой.", f"The figure shows the parabola $y = {f}$ and the line $y = {l}$. The vertical segment $AB$ has one end on the parabola and the other on the line, and it stays between the two points where the graphs meet. Find the greatest length of $AB$.",
             n(d), [(n(xm), "stopped", ("Энэ нь урт хамгийн их байх $x$.", "That is the $x$ at which the length is greatest.")), (n(D_), "arith", ("Энэ нь дискриминант.", "That is the discriminant.")), (n(h(0)), "wrong-story", ("Энэ нь $x = 0$ үеийн урт.", "That is the length at $x = 0$."))],
             (f"Урт нь $h(x) = {qd(*g)}$. Салаа нь доошоо харсан энэ параболын орой $x = {rat(xm)}$ дээр байна: $h = {rat(d)}$.", f"The length is $h(x) = {qd(*g)}$. This parabola opens down and has its vertex at $x = {rat(xm)}$, where $h = {rat(d)}$."),
             ("Дээд графикийн $y$-ээс доод графикийн $y$-ийг хасаж, хамгийн их утгыг нь олоорой.", "Subtract the lower $y$ from the upper $y$ and find the greatest value."),
             [f"Eq(({S(g[0])})*({S(x)})**2+({S(g[1])})*({S(x)})+({S(g[2])}), {S(v)})" for x, v in ((xm, d), (r, 0), (s, 0))] + [f"{S(g[0])} < 0"],
             fig=plane(paths=curve(lambda x: float(a) * x * x + c, (-6, 6), (-6, 7)) + [[(at, lo), (at, hi)]], lines=[(m, b)], y=(-6, 7), points=[(at, hi, "A"), (at, lo, "B")]))


@E.kind("modelling", 4, [(Q(3, 2), 20, Q(1, 2), (0, 15), (-5, 15)), (2, 20, Q(1, 2), (0, 25), (-5, 25)), (Q(7, 4), 20, Q(3, 4), (0, 15), (-5, 20))])
def _(a, k, m, X_, Y_):
    x = (a - m) * k
    assert X_[1] < x
    y, full, top = m * x, a * k, Q(a)**2 * k / 4
    M = lambda v: (f"${rat(v)}$ м", f"${rat(v)}$ m")
    f, l = f"{cf(a, 'x')} - {F('x^2', k)}", cf(m, "x")
    mid = f"x\\left({rat(a-m)} - {F('x', k)}\\right) = 0"
    return P(f"Толгойн энгэр $y = {l}$ шулуунаар дүрслэгдэнэ. Бэлээс нь шидсэн бөмбөг $y = {f}$ муруйгаар нисжээ ($x$, $y$ метрээр). Зурагт нислэгийн эхний хэсгийг харуулав. Бөмбөг энгэр дээр бэлээс хэдэн метрийн өндөрт буусан бэ?", f"A hillside follows the line $y = {l}$. A ball thrown from the foot of the hill flies along the curve $y = {f}$, with $x$ and $y$ in metres. The figure shows the first part of the flight. How many metres above the foot of the hill does the ball land on the hillside?",
             M(y), [(M(x), "stopped", ("Энэ нь буусан цэгийн $x$ координат. Өндөр нь $y$.", "That is the $x$-coordinate of the landing point. The height is $y$.")), (M(full), "wrong-story", ("Энэ нь тэгш газарт буух хүртэлх хэвтээ зай. Энд энгэр байгаа.", "That is the distance to the landing point on flat ground. Here there is a slope.")), (M(top), "wrong-story", ("Энэ нь бөмбөгийн ниссэн хамгийн их өндөр.", "That is the greatest height of the ball."))],
             (f"${f} = {l}$, ${mid}$. $x = 0$ нь шидсэн цэг, иймд $x = {x}$, $y = {rat(y)}$.", f"${f} = {l}$, so ${mid}$. $x = 0$ is where the ball was thrown, so $x = {x}$ and $y = {rat(y)}$."),
             ("Муруй ба шулууны хоёр дахь огтлолцох цэгийг олоорой.", "Find the second point where the curve meets the line."), [f"Eq({S(a)}*{x} - Rational({x}**2, {k}), {S(m)}*{x})", f"Eq({S(m)}*{x}, {S(y)})", f"{S(y)} <= {S(top)}"],
             fig=plane(x=X_, y=Y_, xStep=5, yStep=5, lines=[(m, 0)], paths=curve(lambda t: float(a) * t - t * t / k, X_, Y_)))


# ---------------------------------------------------------------- F
NL = Part("F", 2, ("Шугаман биш систем", "Nonlinear systems"),
          ("Орлуулах, үржигдэхүүнд задлах, хураангуй үржүүлэхийн томьёо ашиглаарай. Бүх шийдийг бичнэ.", "Use substitution, factoring and the formula for a square of a sum. Write every solution."),
          ("Үржвэр, квадратын нийлбэр орсон системийг бүтцээр нь бодох.", "Solve systems with products and sums of squares by using their structure."),
          ("Үржвэр $0$ бол үржигдэхүүн бүрийг тусад нь тэгтэй тэнцүүлнэ.", "When a product is $0$, set each factor equal to zero separately."))


@NL.kind("direct", 2, [((1, -1, 3), 10, (5, 2), (-2, -5)), ((2, 1, 7), 6, (2, 3), (Q(3, 2), 4)), ((1, -2, 1), 15, (6, Q(5, 2)), (-5, -3))])
def _(e, p, s, t):
    a, b, c = e
    if abs(b) == 1:
        v, i, sub, co = "x", 0, ex((-a * b, "x"), (c * b, "")), (-a * b, c * b, -p)
    else:
        v, i, sub, co = "y", 1, ex((-b, "y"), (c, "")), (-b, c, -p)
    if co[0] < 0:
        co = tuple(-j for j in co)
    sub = f"{'yx'[i]} = {sub}"
    sy = two(e2(a, b, c), f"xy = {p}")
    return P(f"Системийн бүх шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй: ${sy}$", f"Find all solutions $(x,\\ y)$ of the system: ${sy}$",
             pp(s, t), [(pp(s), "one-of-two"), (pp((s[1], s[0]), (t[1], t[0])), "swap-xy", ("$x$ ба $y$-ийн байрыг сольжээ. Үржвэр хэвээр боловч шугаман тэгшитгэл биелэхгүй.", "$x$ and $y$ are swapped. The product is the same, but the linear equation fails.")), (pp((s[0], t[1]), (t[0], s[1])), "mispaired", ("Хосууд хольцолдсон. Үржвэрийг нь шалгаарай.", "The pairs are mixed up. Check their products."))],
             (f"${sub}$ гэж илэрхийлээд орлуулбал ${qd(*co, v)} = 0$. Эндээс ${v} = {rat(s[i])}$ эсвэл ${v} = {rat(t[i])}$. Нөгөө хувьсагчийг ${sub}$ тэнцэтгэлээс олно.", f"Substituting ${sub}$ gives ${qd(*co, v)} = 0$, so ${v} = {rat(s[i])}$ or ${v} = {rat(t[i])}$. The other unknown comes from ${sub}$."),
             ("Шугаман тэгшитгэлээс нэг хувьсагчийг илэрхийлээрэй.", "Express one unknown from the linear equation."), [ck(a, b, c, *s), ck(a, b, c, *t), f"Eq({S(s[0])}*({S(s[1])}), {p})", f"Eq({S(t[0])}*({S(t[1])}), {p})"])


@NL.kind("figure", 2, [(7, 5), (8, 3), (9, 6)])
def _(x, y):
    s, a = x + y, x * x + y * y
    cm = lambda v: (f"${rat(v)}$ см", f"${rat(v)}$ cm")
    k = 6 / s
    X_, Y_ = x * k, y * k
    fig = geo_fig({"A": (0, 0), "B": (X_, 0), "C": (X_ + Y_, 0), "D": (X_ + Y_, Y_), "E": (X_, Y_), "F": (X_, X_), "G": (0, X_), "u": (0, -0.55), "v": (X_ + Y_, -0.55), "u1": (0, -0.75), "u2": (0, -0.35), "v1": (X_ + Y_, -0.75), "v2": (X_ + Y_, -0.35)},
                  [polygon("A", "B", "F", "G", fill=True), polygon("B", "C", "D", "E", fill=True), seg("F", "G", "x"), seg("C", "D", "y"), seg("u", "v", f"{s}"), seg("u1", "u2"), seg("v1", "v2")], height=190)
    return P(f"Зурагт хоёр квадратыг зэрэгцүүлэн тавьжээ. Нийт урт нь ${s}$ см, талбайнуудын нийлбэр нь ${a}$ см². Бага квадратын талыг олоорой.", f"Two squares stand side by side in the figure. Their total length is ${s}$ cm and their areas add up to ${a}$ cm². Find the side of the smaller square.",
             cm(y), [(cm(x), "reversed", ("Энэ нь их квадратын тал.", "That is the side of the larger square.")), (cm(x - y), "stopped", ("Энэ нь талуудын ялгавар.", "That is the difference of the sides.")), (cm(Q(s, 2)), "wrong-story", ("Хоёр квадрат тэнцүү биш.", "The two squares are not equal."))],
             (f"$x + y = {s}$, $x^2 + y^2 = {a}$. Нийлбэрийг квадрат зэрэгт дэвшүүлбэл $2xy = {s*s} - {a} = {2*x*y}$, $xy = {x*y}$. Нийлбэр нь ${s}$, үржвэр нь ${x*y}$ байх тоонууд ${x}$ ба ${y}$.", f"$x + y = {s}$ and $x^2 + y^2 = {a}$. Squaring the sum gives $2xy = {s*s} - {a} = {2*x*y}$, so $xy = {x*y}$. The numbers with sum ${s}$ and product ${x*y}$ are ${x}$ and ${y}$."),
             ("$(x + y)^2 = x^2 + 2xy + y^2$ томьёогоор $xy$-ийг олоорой.", "Use $(x + y)^2 = x^2 + 2xy + y^2$ to find $xy$."), [f"Eq({x}+{y}, {s})", f"Eq({x}**2+{y}**2, {a})", f"{y} < {x}"], fig=fig)


@NL.kind("figure", 2, [(5, 3, 2), (5, 4, 3), (7, 4, 2)])
def _(x, y, z):
    V = x * y * z
    a, b, c = x * y, y * z, z * x
    cc = lambda v: (f"${rat(v)}$ см³", f"${rat(v)}$ cm³")
    k = 5 / x
    X_, Z_, dx, dy = x * k, z * k, y * k * 0.55, y * k * 0.42
    fig = geo_fig({"A": (0, 0), "B": (X_, 0), "C": (X_, Z_), "D": (0, Z_), "E": (X_ + dx, dy), "F": (X_ + dx, Z_ + dy), "G": (dx, Z_ + dy)},
                  [seg("A", "B", "x"), seg("B", "C"), seg("C", "D"), seg("D", "A", "z"), seg("B", "E", "y"), seg("E", "F"), seg("F", "C"), seg("F", "G"), seg("G", "D")])
    return P(f"Зурагт тэгш өнцөгт параллелепипед хэлбэртэй хайрцгийг өгчээ. Ирмэгүүд нь сантиметрээр $x$, $y$, $z$ бөгөөд $xy = {a}$, $yz = {b}$, $xz = {c}$. Эзэлхүүнийг олоорой.", f"The box in the figure has edges $x$, $y$, $z$ in centimetres, and $xy = {a}$, $yz = {b}$, $xz = {c}$. Find its volume.",
             cc(V), [(cc(a + b + c), "wrong-story", ("Гурван талсын талбайг нэмжээ.", "The areas of three faces were added.")), (cc(V * V), "stopped", ("Энэ нь $(xyz)^2$. Квадрат язгуур авна.", "That is $(xyz)^2$. Take the square root.")), (cc(V * V // 2), "arith", ("$(xyz)^2$-ийг хагасалжээ. Хагаслах биш, квадрат язгуур авна.", "$(xyz)^2$ was halved. Take the square root instead."))],
             (f"Гурвыг үржүүлбэл $(xyz)^2 = {a} \\cdot {b} \\cdot {c} = {V*V}$. Иймд $xyz = {V}$.", f"Multiplying all three gives $(xyz)^2 = {a} \\cdot {b} \\cdot {c} = {V*V}$. So $xyz = {V}$."),
             ("Гурван тэгшитгэлийг нэмэх биш, үржүүлээрэй.", "Do not add the three equations. Multiply them."), [f"Eq(sqrt({a}*{b}*{c}), {V})", f"Eq({V}, {x}*{y}*{z})"], fig=fig)


@NL.kind("modelling", 3, [(30, 4, 10, 1), (40, 3, 20, 1), (45, 8, 15, 2)])
def _(v, t, dv, dt):
    d = v * t
    assert (v + dv) * (t - dt) == d
    K = lambda w: (f"${rat(w)}$ км/ц", f"${rat(w)}$ km/h")
    c = Q(d * dv, dt)
    return P(f"Машин ${d}$ км замыг тогтмол хурдаар туулав. Хэрэв хурд нь ${dv}$ км/ц-аар их байсан бол ${dt}$ цагаар эрт хүрэх байжээ. Машины хурдыг олоорой.", f"A car covered ${d}$ km at a steady speed. If its speed had been ${dv}$ km/h higher, it would have arrived ${dt}$ {'hour' if dt == 1 else 'hours'} earlier. Find the speed of the car.",
             K(v), [(K(v + dv), "stopped", ("Энэ нь өсгөсөн хурд.", "That is the higher speed.")), (K(Q(dv, dt)), "wrong-story", ("Хурдны өөрчлөлтийг хугацааны өөрчлөлтөд хуваахад анхны хурд гарахгүй.", "Dividing the change in speed by the change in time does not give the speed.")), (K(v + 2 * dv), "arith")],
             (f"Хурд $v$, хугацаа $t$ бол $vt = {d}$, $(v + {dv})(t - {dt}) = {d}$. Хаалт нээвэл ${ex((dv, 't'), (-dt, 'v'))} = {dv*dt}$. $t = {F(d, 'v')}$ гэж орлуулбал $v^2 + {dv}v - {rat(c)} = 0$, $v > 0$ тул $v = {v}$.", f"With speed $v$ and time $t$, $vt = {d}$ and $(v + {dv})(t - {dt}) = {d}$. Expanding gives ${ex((dv, 't'), (-dt, 'v'))} = {dv*dt}$. Substituting $t = {F(d, 'v')}$, $v^2 + {dv}v - {rat(c)} = 0$, and since $v > 0$, $v = {v}$."),
             ("Хурдыг $v$, хугацааг $t$ гэж тэмдэглээд хоёр тэгшитгэл бичээрэй.", "Call the speed $v$ and the time $t$, and write two equations."), [f"Eq(Rational({d},{v}) - Rational({d},{v}+{dv}), {dt})", f"Eq({v}**2+{dv}*{v}-{S(c)}, 0)"])


@NL.kind("find-the-mistake", 3, [(3, 5), (6, 10), (-5, 13)])
def _(a, r):
    h = math.isqrt(r * r - a * a)
    assert a * a + h * h == r * r
    sy = two(f"xy = {cf(a, 'y')}", f"x^2 + y^2 = {r*r}")
    return P(f"${sy}$ системийг бодохдоо Бат эхний тэгшитгэлийг $y$-д хувааж $x = {a}$ гэж аваад, ${pt(a, -h)}$, ${pt(a, h)}$ шийдийг олжээ. Түүний орхисон бүх шийдийг бичээрэй.", f"Solving the system ${sy}$, Bat divided the first equation by $y$, got $x = {a}$ and found the solutions ${pt(a, -h)}$ and ${pt(a, h)}$. Write all the solutions he missed.",
             pp((-r, 0), (r, 0)), [(pp((0, -r), (0, r)), "swap-xy"), (pp((r, 0)), "one-of-two", ("$x^2$-ийн утга мэдэгдэхэд $x$ хоёр утгатай.", "Once $x^2$ is known, there are two values of $x$.")), (pp((-a, -h), (-a, h)), "one-equation", ("Эхний тэгшитгэлд орлуулж шалгаарай.", "Test these in the first equation."))],
             (f"$y$ нь $0$ байж болох тул хувааж болохгүй. $y(x {sg(-a)}) = 0$ тул $y = 0$ эсвэл $x = {a}$. $y = 0$ үед $x^2 = {r*r}$, $x = \\pm {r}$.", f"$y$ may be $0$, so dividing by it is not allowed. $y(x {sg(-a)}) = 0$ means $y = 0$ or $x = {a}$. With $y = 0$, $x^2 = {r*r}$ and $x = \\pm {r}$."),
             ("$y = 0$ байж болох уу?", "Can $y$ be $0$?"), [f"Eq(({r})*0, {a}*0)", f"Eq((-{r})**2+0**2, {r*r})", f"Eq(({a})**2+({h})**2, {r*r})"])


@NL.kind("multi-step", 4, [(1, 2, 12), (1, 3, 12), (2, -3, 6)])
def _(p, q, s):
    b, c = -(p + q), p * q
    y1, y2 = Q(s, p + 1), Q(s, q + 1)
    u, v = (p * y1, y1), (q * y2, y2)
    fac = lambda k: f"(x {'-' if k > 0 else '+'} {cf(abs(k), 'y')})"
    sy = two(f"{ex((1, 'x^2'), (b, 'xy'), (c, 'y^2'))} = 0", f"x + y = {s}")
    half = ("Нэг үржигдэхүүнийг л тэгтэй тэнцүүлжээ.", "Only one of the factors was set equal to zero.")
    return P(f"Системийн бүх шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй: ${sy}$", f"Find all solutions $(x,\\ y)$ of the system: ${sy}$",
             pp(u, v), [(pp(u), "one-of-two", half), (pp(v), "one-of-two", half), (pp((v[1], v[0])), "swap-xy")],
             (f"${fac(p)}{fac(q)} = 0$ тул $x = {cf(p, 'y')}$ эсвэл $x = {cf(q, 'y')}$. Тус бүрийг $x + y = {s}$ тэгшитгэлд орлуулбал харгалзан $y = {rat(y1)}$, $y = {rat(y2)}$.", f"${fac(p)}{fac(q)} = 0$, so $x = {cf(p, 'y')}$ or $x = {cf(q, 'y')}$. Putting each into $x + y = {s}$ gives $y = {rat(y1)}$ and $y = {rat(y2)}$ in turn."),
             ("Эхний тэгшитгэлийн зүүн талыг үржигдэхүүн болгон задлаарай.", "Factor the left side of the first equation."), [f"Eq(({S(t[0])})**2+({b})*({S(t[0])})*({S(t[1])})+({c})*({S(t[1])})**2, 0)" for t in (u, v)] + [ck(1, 1, s, *u), ck(1, 1, s, *v)])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Шийдийн тоо ба шүргэлт", "Number of solutions and tangency"),
         ("Орлуулж гарсан тэгшитгэлийн дискриминантыг шинжилнэ. Графикийг төсөөлж шалгаарай.", "Study the discriminant of the equation you get after substituting. Picture the graphs to check."),
         ("Шулуун ба муруйн ерөнхий цэгийн тоог параметрээс хамааруулан тогтоох.", "Find how the number of common points of a line and a curve depends on a parameter."),
         ("Квадрат тэгшитгэлд $D > 0$ бол хоёр, $D = 0$ бол нэг, $D < 0$ бол бодит шийдгүй.", "For a quadratic equation $D > 0$ gives two solutions, $D = 0$ one, $D < 0$ no real one."))


@G.kind("figure", 2, [((1, -3), {"p": -4, "q": (3, 2), "r": (0, -4)}, (1, 2, 0)), ((1, -2), {"p": (1, -4), "q": 2, "r": (-3, 3)}, (0, 1, 2)), ((-1, 3), {"p": (3, -1), "q": (0, 4), "r": 3}, (2, 0, 1))])
def _(t, ls, a):
    k, c = t
    f = lambda x: k * x * x / 2 + c
    disc = {L: Q(l[0])**2 - 2 * k * Q(c - l[1]) for L, l in ls.items() if isinstance(l, tuple)}
    vL = next(L for L in ls if L not in disc)
    qn = next(L for L in disc if disc[L] > 0)
    o = next(L for L in disc if disc[L] < 0)
    assert a["pqr".index(vL)] == 1 and a["pqr".index(qn)] == 2 and a["pqr".index(o)] == 0
    T = lambda **ch: f"${tr([ch.get(L, v) for L, v in zip('pqr', a)])}$"
    fq = f"{'' if k > 0 else '-'}{F('x^2', 2)} {sg(c)}"
    return P(f"Зурагт $y = {fq}$ парабол ба $p$, $q$, $r$ шулуунууд өгөгдсөн, ${vL}$ нь босоо шулуун. Графикууд зургаас цааш үргэлжилнэ. Парабол эдгээр шулуун тус бүртэй хэдэн ерөнхий цэгтэй вэ? Гурван тоог $(p,\\ q,\\ r)$ дарааллаар бичээрэй.", f"The figure shows the parabola $y = {fq}$ and the lines $p$, $q$, $r$, of which ${vL}$ is vertical. The graphs go on beyond the picture. How many points does the parabola have in common with each line? Write three numbers in the order $(p,\\ q,\\ r)$.",
             T(), [(T(**{qn: 1}), "wrong-story", (f"Зурагт ${qn}$ шулуун параболыг нэг удаа огтолно. Гэвч хоёр дахь огтлолцол зургийн гадна бий.", f"In the picture the line ${qn}$ cuts the parabola once. The second point is outside the picture.")), (T(**{vL: 2}), "claim", ("Босоо шулуун параболыг яг нэг цэгт огтолно.", "A vertical line meets the parabola at exactly one point.")), (T(**{vL: 0}), "arith", ("Босоо шулуун параболыг заавал огтолно.", "A vertical line always meets the parabola."))],
             (f"Босоо ${vL}$ шулуун дээр $x$ тогтмол, параболын $y$ нэг л утгатай: $1$ цэг. ${qn}$ шулууны хувьд $D = {rat(disc[qn])} > 0$ тул $2$ цэг, нэг нь зургийн гадна. ${o}$ шулууны хувьд $D = {rat(disc[o])} < 0$ тул ерөнхий цэггүй.", f"On the vertical line ${vL}$, $x$ is fixed and the parabola has one value of $y$: $1$ point. For ${qn}$, $D = {rat(disc[qn])} > 0$, so there are $2$ points, one of them outside the picture. For ${o}$, $D = {rat(disc[o])} < 0$, so there is no common point."),
             ("Зурагт харагдаагүй хэсгийг тооцооллоор шалгаарай.", "Check by calculation what the picture does not show."), [f"{S(disc[qn])} > 0", f"{S(disc[o])} < 0", f"Eq(({ls[qn][0]})**2 - 2*({k})*({c}-({ls[qn][1]})), {S(disc[qn])})"],
             fig=plane(paths=curve(f, (-6, 6), (-6, 6)), lines=[(l[0], l[1], L) for L, l in ls.items() if L in disc], verticals=[dict(x=ls[vL], label=vL)]))


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    s, a, w, why, c = [
        (("«Шулуун параболын нэг цэгийг дайрвал шулуун ба параболын систем яг нэг шийдтэй.»", "“If a line passes through a point of a parabola, the system of the line and the parabola has exactly one solution.”"), SOME,
         [("$y = x^2$ ба $y = x$ хоёр $(0,\\ 0)$ цэгээс гадна $(1,\\ 1)$ цэгт огтлолцоно.", "$y = x^2$ and $y = x$ meet at $(1,\\ 1)$ as well as at $(0,\\ 0)$."), ("$y = x^2$ ба $y = 0$ хоёр ганц ерөнхий цэгтэй.", "$y = x^2$ and $y = 0$ have a single point in common.")],
         ("$y = 0$ шулуун $y = x^2$ параболтой нэг, $y = x$ шулуун хоёр ерөнхий цэгтэй. Хоёулаа $(0,\\ 0)$ цэгийг дайрна.", "The line $y = 0$ has one point in common with $y = x^2$, and $y = x$ has two. Both pass through $(0,\\ 0)$."), ["Eq(1**2, 1)", "Eq(0**2, 0)"]),
        (("«Шулуун тойргийн дотор орших цэгийг дайрвал шулуун ба тойргийн систем яг хоёр шийдтэй.»", "“If a line passes through a point inside a circle, the system of the line and the circle has exactly two solutions.”"), ALWAYS,
         [("Дотоод цэгээс шулууны дагуу хоёр тийш явахад тойргийг хэдэн удаа огтлох вэ?", "Go along the line both ways from the inside point. How often do you cross the circle?"), ("Тойргийн төвийг дайрсан шулууныг шалгаарай.", "Look at a line through the centre of the circle.")],
         ("Дотоод цэгээс шулууны дагуу хоёр тийш явахад тойргийг тус бүр нэг удаа огтолно. Тиймээс үргэлж хоёр ерөнхий цэгтэй.", "Going both ways along the line from the inside point, you cross the circle once on each side. So there are always two common points."), None),
        (("«$x^2 + y^2 = r^2$ тойрог ба шулууны систем яг гурван шийдтэй.»", "“The system of a circle $x^2 + y^2 = r^2$ and a line has exactly three solutions.”"), NEVER,
         [("Орлуулахад квадрат тэгшитгэл гарна. Түүний шийдийн тоо хэдээс хэтрэхгүй вэ?", "Substituting gives a quadratic equation. What is the greatest number of solutions it can have?"), ("Гурван ерөнхий цэгтэй жишээ олох гээд үзээрэй.", "Try to find an example with three common points.")],
         ("Шулууныг орлуулахад квадрат тэгшитгэл гарна. Түүний шийд хоёроос олон байж чадахгүй.", "Substituting the line gives a quadratic equation, and it cannot have more than two solutions."), ["Eq(degree(expand(x**2 + (2*x+1)**2 - 9), x), 2)"])][i]
    return P(s[0] + THREE[0], s[1] + THREE[1], a, claim(a, w), why, ("Хэд хэдэн байрлалыг зурж үзээрэй.", "Sketch a few positions."), c)


@G.kind("reverse", 2, [(-2, 5, 4), (4, 1, -2), (-5, 2, -1)])
def _(b, c, m):
    x = Q(m - b, 2)
    f = lambda t: t * t + b * t + c
    y, vx = f(x), Q(-b, 2)
    k = y - m * x
    l, q = ex((m, "x"), (1, "k")), qd(1, b, c)
    qq = f"x^2 {'-' if b < m else '+'} {cf(abs(b-m), 'x')} + ({c} - k) = 0"
    return P(f"$y = {l}$ шулуун $y = {q}$ параболыг шүргэнэ. Шүргэх цэгийг $(x,\\ y)$ хэлбэрээр бичээрэй.", f"The line $y = {l}$ touches the parabola $y = {q}$. Write the point where they touch as $(x,\\ y)$.",
             pp((x, y)), [(pp((vx, f(vx))), "wrong-story", ("Энэ нь параболын орой. Тэнд шүргэгч нь хэвтээ.", "That is the vertex of the parabola, where the tangent is horizontal.")), (pp((-x, f(-x))), "sign", ("$x$-ийн тэмдгийг шалгаарай.", "Check the sign of $x$.")), (pp((x, k)), "stopped", ("Хоёр дахь тоо нь $k$. $y$ координатыг олно.", "The second number is $k$. Find the $y$-coordinate."))],
             (f"${q} = {l}$ буюу ${qq}$. Шүргэхэд $D = 0$ тул ганц шийд нь $x = {rat(x)}$. Параболоос $y = {rat(y)}$.", f"${q} = {l}$, that is ${qq}$. The line touches, so $D = 0$ and the only solution is $x = {rat(x)}$. The parabola gives $y = {rat(y)}$."),
             ("$D = 0$ үед $ax^2 + bx + c = 0$ тэгшитгэлийн шийд нь $x = -\\frac{b}{2a}$. $k$-г мэдэх шаардлагагүй.", "When $D = 0$, the solution of $ax^2 + bx + c = 0$ is $x = -\\frac{b}{2a}$. You do not need $k$."), [f"Eq(({S(x)})**2+({b})*({S(x)})+({c}), {S(y)})", f"Eq(({b-m})**2-4*({c}-({S(k)})), 0)", f"Eq({m}*({S(x)})+({S(k)}), {S(y)})"])


@G.kind("reverse", 3, [(8, 1, 4), (18, -1, 6), (50, 1, 10)])
def _(r2, m, K):
    assert K * K == 2 * r2
    l = ex((m, "x"), (1, "k"))
    qq = f"2x^2 {'+' if m > 0 else '-'} 2kx + k^2 - {r2} = 0"
    return P(f"$x^2 + y^2 = {r2}$ тойрог ба $y = {l}$ шулуун яг хоёр ерөнхий цэгтэй байх $k$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write, as a double inequality, all the values of $k$ for which the circle $x^2 + y^2 = {r2}$ and the line $y = {l}$ have exactly two points in common.",
             dbl(-K, K, "k"), [(dbl(-K, K, "k", "\\le"), "boundary", (f"$k = \\pm {K}$ үед шулуун тойргийг шүргэж, нэг л ерөнхий цэгтэй болно.", f"At $k = \\pm {K}$ the line touches the circle and there is only one common point.")), (f"$k < {K}$", "one-of-two", (f"$k = {-K-1}$ гэж шалгаарай. Шулуун тойргийн доогуур өнгөрнө.", f"Test $k = {-K-1}$. The line passes below the circle.")), (dbl(-2 * r2, 2 * r2, "k"), "arith", (f"$k^2 < {2*r2}$ нөхцөлөөс квадрат язгуур аваагүй байна.", f"The square root was not taken in $k^2 < {2*r2}$."))],
             (f"$x^2 + ({l})^2 = {r2}$, ${qq}$. $D = 4k^2 - 8(k^2 - {r2}) = {8*r2} - 4k^2 > 0$, $k^2 < {K*K}$.", f"$x^2 + ({l})^2 = {r2}$, so ${qq}$. $D = 4k^2 - 8(k^2 - {r2}) = {8*r2} - 4k^2 > 0$, so $k^2 < {K*K}$."),
             ("Орлуулж гарсан квадрат тэгшитгэлийн дискриминант эерэг байна.", "The quadratic equation you get by substituting must have a positive discriminant."), [f"Eq(expand((2*k)**2 - 8*(k**2-{r2})), {8*r2}-4*k**2)", f"Eq({8*r2}-4*{K}**2, 0)", f"{8*r2}-4*0**2 > 0"])


@G.kind("figure", 4, [(-1, 5), (1, 3), (-2, 4)])
def _(p, q):
    a, b = Q(p + q, 2), p * q
    assert a.q == 1 and b < a * a
    y = (-10, 10) if abs(b) > 6 else (-6, 6)
    C_ = f"{cf(a, 'm')} {sg(-b)}"
    return P(f"Зурагт $y = x^2$ парабол ба $P{pt(a, b)}$ цэгийг өгчээ. $P$ цэгийг дайрч, параболыг шүргэх $y = mx + b$ шулууны $m$-ийн бүх утгыг олоорой.", f"The figure shows the parabola $y = x^2$ and the point $P{pt(a, b)}$. The line $y = mx + b$ passes through $P$ and touches the parabola. Find every possible value of $m$.",
             vals("m", 2 * p, 2 * q), [(vals("m", p, q), "stopped", ("Энэ нь шүргэх цэгүүдийн $x$ координат.", "Those are the $x$-coordinates of the points of contact.")), (vals("m", 2 * q), "one-of-two", ("$P$ цэгээс параболд хоёр шүргэгч татагдана.", "Two tangents can be drawn from $P$ to the parabola.")), (vals("m", -2 * p, -2 * q), "sign")],
             (f"Шулуун $P$-г дайрах тул $b = {b} - {cf(a, 'm')}$. $x^2 = mx + b$ буюу $x^2 - mx + {C_} = 0$. $D = m^2 - 4({C_}) = 0$, $m = {2*p}$ эсвэл $m = {2*q}$.", f"The line passes through $P$, so $b = {b} - {cf(a, 'm')}$. Then $x^2 = mx + b$, that is $x^2 - mx + {C_} = 0$. $D = m^2 - 4({C_}) = 0$, so $m = {2*p}$ or $m = {2*q}$."),
             ("$b$-г $m$-ээр илэрхийлээд, орлуулсан тэгшитгэлийн $D$-г тэгтэй тэнцүүлээрэй.", "Write $b$ in terms of $m$, substitute, and set $D$ equal to zero."), [f"Eq(({v})**2 - 4*(({a})*({v}) - ({b})), 0)" for v in (2 * p, 2 * q)],
             fig=plane(x=(-6, 6), y=y, paths=curve(lambda x: x * x, (-6, 6), y), points=[(int(a), b, "P")]))


@G.kind("reverse", 4, [3, 2, 5])
def _(r):
    rt = 3 if r == 5 else R(2 * r - 1)
    return P(f"$x^2 + y^2 = {r*r}$ тойрог ба $y = x^2 + k$ парабол яг гурван ерөнхий цэгтэй байх $k$-г олоорой.", f"Find the value of $k$ for which the circle $x^2 + y^2 = {r*r}$ and the parabola $y = x^2 + k$ have exactly three points in common.",
             vals("k", -r), [(vals("k", r), "sign", (f"$k = {r}$ үед параболын орой тойргийн хамгийн дээд цэг дээр байна. Тэнд ганц ерөнхий цэгтэй.", f"With $k = {r}$ the vertex is at the top of the circle. Then there is only one common point.")), (vals("k", -r, r), "one-equation", ("Хоёр утгыг тус тусад нь шалгаарай. Нэгэнд нь ерөнхий цэг ганц байна.", "Check each value. One of them gives only one common point.")), (vals("k", -r * r), "arith", ("Тойргийн тэгшитгэлийн баруун тал нь радиусын квадрат.", "The right side of the equation of the circle is the square of the radius."))],
             (f"Хоёр муруй $y$ тэнхлэгийн хувьд тэгш хэмтэй. Ерөнхий цэгийн тоо сондгой тул нэг цэг нь тэнхлэг дээр байна. Тэр нь параболын орой: $k = \\pm {r}$. $k = {-r}$ үед $x^2 = y + {r}$, $y^2 + y - {r*r-r} = 0$, $y = {-r}$ эсвэл $y = {r-1}$. Эндээс $x = 0$ ба $x = \\pm {rt}$, гурван цэг. $k = {r}$ үед ганц цэг гарна.", f"Both curves are symmetric about the $y$-axis. The number of common points is odd, so one of them is on the axis, and it is the vertex: $k = \\pm {r}$. With $k = {-r}$, $x^2 = y + {r}$ and $y^2 + y - {r*r-r} = 0$, so $y = {-r}$ or $y = {r-1}$. That gives $x = 0$ and $x = \\pm {rt}$, three points. With $k = {r}$ there is only one."),
             ("Хоёр муруй $y$ тэнхлэгийн хувьд тэгш хэмтэй. Гурав дахь цэг хаана байх вэ?", "Both curves are symmetric about the $y$-axis. Where must the third point be?"), [f"Eq(expand((y+{r})*(y-{r-1})), y**2+y-{r*r-r})", f"Eq({2*r-1}+({r-1})**2, {r*r})", f"Eq(sqrt({2*r-1})**2-{r}, {r-1})", f"Eq(expand((y-{r})*(y+{r+1})), y**2+y-{r*r+r})"])


@G.kind("multi-step", 4, [1, 2, -1])
def _(b):
    k0 = Q(1, 4 * b)
    l = f"kx {sg(b)}"
    D_ = f"1 {'-' if b > 0 else '+'} {4*abs(b)}k"
    return P(f"$x = y^2$ парабол ба $y = {l}$ шулуун яг нэг ерөнхий цэгтэй байх $k$-гийн бүх утгыг олоорой.", f"Find every value of $k$ for which the parabola $x = y^2$ and the line $y = {l}$ have exactly one point in common.",
             vals("k", 0, k0), [(vals("k", k0), "one-of-two", ("$k = 0$ үед тэгшитгэл квадрат биш болно. Энэ тохиолдлыг тусад нь шалгаарай.", "For $k = 0$ the equation is not quadratic. Check that case separately.")), (vals("k", 0), "one-of-two", ("Шулуун параболыг шүргэх утга бас бий.", "There is also a value for which the line touches the parabola.")), (vals("k", 0, -k0), "sign", ("Дискриминант дахь тэмдгийг шалгаарай.", "Check the sign in the discriminant."))],
             (f"$x$-ийн оронд $y^2$ гэж орлуулбал $ky^2 - y {sg(b)} = 0$. $k = 0$ бол $y = {b}$, нэг шийд. $k \\ne 0$ бол $D = {D_} = 0$, $k = {rat(k0)}$.", f"Putting $y^2$ in place of $x$ gives $ky^2 - y {sg(b)} = 0$. If $k = 0$, then $y = {b}$, one solution. If $k \\ne 0$, then $D = {D_} = 0$ and $k = {rat(k0)}$."),
             ("Гарсан тэгшитгэл $k$-гийн бүх утганд квадрат байх уу?", "Is the equation you get quadratic for every value of $k$?"), [f"Eq(1-4*({S(k0)})*({b}), 0)", f"Eq(0*({b})**2-({b})+({b}), 0)"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Боломжит муж ба оройн зарчим", "Feasible regions and the corner principle"),
         ("Мужийн бүх оройг олж, зорилгын функцийн утгыг орой бүрд бодоорой.", "Find every corner of the region and work out the objective function at each."),
         ("Боломжит мужийг бичиж, шугаман функцийн хамгийн их ба бага утгыг олох.", "Describe a feasible region and find the greatest and least values of a linear function on it."),
         ("Хязгаартай олон өнцөгт муж дээр шугаман функц хамгийн их ба бага утгаа орой дээр авна.", "On a bounded region with straight sides a linear function takes its greatest and least values at corners."))


@H.kind("figure", 2, [(1, -4, 1, 2, -2, 3), (-1, 4, 1, -2, -3, 2), (1, -3, 2, 0, -1, 3)])
def _(k, c, m, b, r, s):
    f, g = (lambda x: k * x * x + c), (lambda x: m * x + b)
    assert f(r) == g(r) and f(s) == g(s)
    u, v = ("\\ge", "\\le") if k > 0 else ("\\le", "\\ge")
    q, l = qd(k, 0, c), lin(m, b)
    I = lambda a_, x, y: f"$y {x} {a_},\\ y {y} {l}$"
    form = "x^2 + c" if k > 0 else "-x^2 + c"
    return P(f"Зурагт $y = {form}$ хэлбэрийн парабол ба шулууны хоорондох мужийг будав. Хил нь мужид орно. Мужийг зүүн талд нь зөвхөн $y$ байх хоёр тэнцэтгэл бишийн системээр бичээрэй.", f"The figure shows the region between a parabola of the form $y = {form}$ and a line. The boundary belongs to the region. Write the region as a system of two inequalities with $y$ alone on the left.",
             I(q, u, v), [(I(q, v, u), "flip"), (I(q, u, u), "flip"), (I(q, v, v), "flip")],
             (f"Парабол ${pt(0, c)}$ цэгийг, шулуун ${pt(r, g(r))}$ ба ${pt(s, g(s))}$ цэгийг дайрна: $y = {q}$, $y = {l}$. Муж {'параболоос дээш, шулуунаас доош' if k > 0 else 'параболоос доош, шулуунаас дээш'} байна.", f"The parabola passes through ${pt(0, c)}$ and the line through ${pt(r, g(r))}$ and ${pt(s, g(s))}$: $y = {q}$, $y = {l}$. The region is {'above the parabola and below the line' if k > 0 else 'below the parabola and above the line'}."),
             ("Эхлээд хоёр хилийн тэгшитгэлийг бичээрэй.", "First write the equations of the two boundaries."), [f"Eq({k}*({r})**2+({c}), {m}*({r})+({b}))", f"Eq({k}*({s})**2+({c}), {m}*({s})+({b}))", f"{k}*0**2+({c}) {'<' if k > 0 else '>'} {m}*0+({b})"],
             fig=plane(paths=curve(f, (-6, 6), (-6, 7)), lines=[(m, b)], y=(-6, 7), regions=[between(f, g, r, s)]))


@H.kind("figure", 2, [([(0, 1), (4, 0), (5, 3), (2, 5)], 1, -2), ([(-2, 0), (1, -2), (4, 1), (0, 4)], 3, -1), ([(1, 1), (5, 0), (6, 4), (3, 6)], -2, 1)])
def _(v, a, b):
    val = [a * x + b * y for x, y in v]
    st = sorted(val)
    assert len(set(val)) == 4
    for i in range(4):  # convex, anticlockwise
        (x0, y0), (x1, y1), (x2, y2) = v[i], v[(i + 1) % 4], v[(i + 2) % 4]
        assert (x1 - x0) * (y2 - y1) - (y1 - y0) * (x2 - x1) > 0
    I = lambda p, q: dbl(p, q, "P", "\\le")
    f = e2(a, b)
    mn = ", ".join(f"${pt(*p)}$ дээр ${q}$" for p, q in zip(v, val))
    en = ", ".join(f"${q}$ at ${pt(*p)}$" for p, q in zip(v, val))
    return P(f"Зурагт будсан мужийг хилтэй нь хамт авна. Энэ муж дээр $P = {f}$ ямар утгууд авах вэ? Давхар тэнцэтгэл бишээр бичээрэй.", f"Take the shaded region in the figure together with its boundary. What values does $P = {f}$ take on this region? Write a double inequality.",
             I(st[0], st[3]), [(I(st[1], st[3]), "missed-corner"), (I(st[0], st[2]), "missed-corner"), (I(st[1], st[2]), "missed-corner", ("Хамгийн их ба бага утга өгдөг хоёр оройг орхижээ.", "The two corners with the greatest and the least value were left out."))],
             (f"Оройнууд дээрх утга: {mn}. Хамгийн бага нь ${st[0]}$, хамгийн их нь ${st[3]}$.", f"The values at the corners: {en}. The least is ${st[0]}$ and the greatest is ${st[3]}$."),
             ("Дөрвөн орой бүрд $P$-г бодоорой.", "Work out $P$ at each of the four corners."), [f"Eq({a}*({x})+({b})*({y}), {q})" for (x, y), q in zip(v, val)] + [f"Eq(Min({', '.join(map(str, val))}), {st[0]})", f"Eq(Max({', '.join(map(str, val))}), {st[3]})"],
             fig=plane(x=(-3, 7), y=(-3, 7), regions=[v], paths=[[*v, v[0]]]))


@H.kind("modelling", 3, [((2, 1), (1, 3), (10, 15), (600, 800)), ((3, 1), (1, 2), (15, 10), (900, 700)), ((1, 2), (2, 1), (8, 10), (500, 1500))])
def _(p, m, need, c):
    d = p[0] * m[1] - p[1] * m[0]
    x, y = Q(need[0] * m[1] - p[1] * need[1], d), Q(p[0] * need[1] - need[0] * m[0], d)
    cs = [(max(Q(need[0], p[0]), Q(need[1], m[0])), 0), (x, y), (0, max(Q(need[0], p[1]), Q(need[1], m[1])))]
    cost = [c[0] * u + c[1] * v for u, v in cs]
    best = min(cost)
    assert all(Q(q).q == 1 for q in cost) and cost.count(best) == 1 and x > 0 and y > 0
    T = lambda v: (f"${big(v)}$ төгрөг", f"${big(v)}$ tugriks")
    bod = lambda a, b, e: [[a, *[f"${v}$" for v in p], f"${need[0]}$"], [b, *[f"${v}$" for v in m], f"${need[1]}$"], [e, *[f"${v}$" for v in c], ""]]
    small = min(Q(need[0], p[0]), Q(need[1], m[0]))
    e, f = e2(*p), e2(*m)
    mn = ", ".join(f"${pt(*q)}$ дээр ${big(w)}$" for q, w in zip(cs, cost))
    en = ", ".join(f"${big(w)}$ at ${pt(*q)}$" for q, w in zip(cs, cost))
    return P(f"Малыг $x$ кг $A$ тэжээл, $y$ кг $B$ тэжээлийн хольцоор тэжээнэ. $1$ кг тэжээлд байх уураг ба эрдсийн нэгжийн тоо, шаардлагатай хамгийн бага хэмжээ, үнийг хүснэгтэд өгчээ.{table(['', '$A$', '$B$', 'Дор хаяж'], bod('Уураг', 'Эрдэс', 'Үнэ (₮)'))}Шаардлага хангах хольцын хамгийн бага үнийг олоорой.", f"An animal is fed a mixture of $x$ kg of feed $A$ and $y$ kg of feed $B$. The table gives the units of protein and minerals in $1$ kg of feed, the least amounts needed, and the prices.{table(['', '$A$', '$B$', 'At least'], bod('Protein', 'Minerals', 'Price (₮)'))}Find the lowest price of a mixture that meets the needs.",
             T(best), [*[(T(q), "missed-corner", ("Энэ нь өөр оройн үнэ. Мужийн гурван оройг бүгдийг нь жишээрэй.", "That is the price at another corner. Compare all three corners of the region.")) for q in cost if q != best], (T(c[0] * small), "wrong-story", ("Энэ хольц нэг шаардлагыг л хангана.", "This mixture meets only one of the needs."))],
             (f"${e} \\ge {need[0]}$, ${f} \\ge {need[1]}$, $x \\ge 0$, $y \\ge 0$. Мужийн орой дээрх үнэ: {mn}. Хамгийн бага нь ${big(best)}$.", f"${e} \\ge {need[0]}$, ${f} \\ge {need[1]}$, $x \\ge 0$, $y \\ge 0$. The prices at the corners: {en}. The lowest is ${big(best)}$."),
             ("Хоёр шаардлагыг $\\ge$ тэмдэгтэй бичээд мужийн оройнуудыг олоорой.", "Write both needs with $\\ge$ and find the corners of the region."), [f"{p[0]}*({S(u)})+{p[1]}*({S(v)}) >= {need[0]}" for u, v in cs] + [f"{m[0]}*({S(u)})+{m[1]}*({S(v)}) >= {need[1]}" for u, v in cs] + [f"Eq(Min({', '.join(f'{c[0]}*({S(u)})+{c[1]}*({S(v)})' for u, v in cs)}), {best})"])


@H.kind("find-the-mistake", 3, [(4, 3, 2), (5, 4, 7), (6, 2, 5)])
def _(s, a, b):
    g, l, far = max(a, b) * s, min(a, b) * s, 10 * s
    return P(f"$x \\ge 0$, $y \\ge 0$, $x + y \\ge {s}$ муж дээр Энх $P = {e2(a, b)}$ функцийн утгыг ${pt(s, 0)}$, ${pt(0, s)}$ оройд бодож, ${a*s}$ ба ${b*s}$ гэж олжээ. Тэгээд «$P$-гийн хамгийн их утга ${g}$» гэв. Энэ нь буруу. $P$ энэ муж дээр ямар утгууд авах вэ? Хариуг $P$-тэй дан эсвэл давхар тэнцэтгэл бишээр бичээрэй.", f"On the region $x \\ge 0$, $y \\ge 0$, $x + y \\ge {s}$ Enkh worked out $P = {e2(a, b)}$ at the corners ${pt(s, 0)}$ and ${pt(0, s)}$ and got ${a*s}$ and ${b*s}$. He said “the greatest value of $P$ is ${g}$”. This is wrong. What values does $P$ take on this region? Answer with a single or a double inequality in $P$.",
             f"$P \\ge {l}$", [(dbl(l, g, "P", "\\le"), "claim", (f"${pt(far, 0)}$ цэг мужид орно. Тэнд $P$ хэд вэ?", f"The point ${pt(far, 0)}$ is in the region. What is $P$ there?")), (f"$P \\ge {g}$", "reversed", (f"$P = {l}$ байх орой мужид бас бий.", f"The region also has a corner where $P = {l}$.")), (f"$P \\le {g}$", "flip", ("Муж аль зүг рүү хязгааргүй үргэлжлэхийг хараарай.", "Look at the directions in which the region goes on for ever."))],
             (f"Муж баруун тийш, дээш хязгааргүй үргэлжилнэ. Жишээ нь ${pt(far, 0)}$ дээр $P = {a*far}$, цааш бүр их болно. Иймд хамгийн их утга байхгүй. Хамгийн бага утга нь ${l}$ тул $P \\ge {l}$.", f"The region goes on for ever to the right and upwards. At ${pt(far, 0)}$, for example, $P = {a*far}$, and further on it is larger still. So there is no greatest value. The least value is ${l}$, so $P \\ge {l}$."),
             ("Муж хязгаартай юу, хязгааргүй юу? $x$-ийг маш их болгож үзээрэй.", "Is the region bounded? Try a very large $x$."), [f"{far} + 0 >= {s}", f"{a}*{far} > {g}", f"Eq(Min({a*s}, {b*s}), {l})", f"Eq({a}*{far}, {a*far})"])


@H.kind("modelling", 3, [(5, 4, 6, 30), (6, 7, 9, 40), (8, 9, 12, 25)])
def _(a, b, s, pr):
    lo, hi = s - b, a
    k = hi - lo + 1
    assert lo >= 0 and a <= s
    p2 = f"{pr}x + {pr}y"
    return P(f"Цех өдөрт $x$ ширээ, $y$ тавиур хийнэ. Ширээ {W(a, 'abl')}, тавиур {W(b, 'abl')}, нийт бүтээгдэхүүн {W(s, 'abl')} олон байж болохгүй. Ширээ, тавиур тус бүр ${pr}$ мянган төгрөгийн ашигтай. Хамгийн их ашиг өгөх хэдэн өөр $(x,\\ y)$ төлөвлөгөө байна вэ?", f"A workshop makes $x$ tables and $y$ shelves a day. It can make at most ${a}$ tables, at most ${b}$ shelves and at most ${s}$ items in all. A table and a shelf each bring a profit of ${pr}$ thousand tugriks. How many different plans $(x,\\ y)$ give the greatest profit?",
             n(k), [(n(2), "missed-corner", ("Зөвхөн хоёр оройг тоолжээ. Тэдгээрийг холбосон тал дээр өөр бүхэл цэгүүд бий.", "Only the two corners were counted. There are more whole-number points on the side between them.")), (n(1), "claim", (f"$P = {p2}$ нь $x + y = {s}$ талын бүх цэгт ижил утгатай.", f"$P = {p2}$ has the same value at every point of the side $x + y = {s}$.")), (n(s + 1), "wrong-story", ("Ширээ ба тавиурын тус тусын хязгаарыг тооцоогүй байна.", "The separate limits for tables and shelves were not used."))],
             (f"Ашиг ${pr}(x + y)$ нь $x + y = {s}$ үед хамгийн их. $x \\le {a}$, $y = {s} - x \\le {b}$ тул ${lo} \\le x \\le {hi}$. Ийм бүхэл $x$ нь ${k}$ ширхэг.", f"The profit ${pr}(x + y)$ is greatest when $x + y = {s}$. Since $x \\le {a}$ and $y = {s} - x \\le {b}$, we have ${lo} \\le x \\le {hi}$. That is ${k}$ whole numbers."),
             ("Ашиг $x + y$ нийлбэрээс л хамаарна.", "The profit depends only on the sum $x + y$."), [f"Eq({a} - ({s}-{b}) + 1, {k})", f"{s}-{b} >= 0", f"{a} <= {s}"])


@H.kind("reverse", 4, [((2, 1, 8), (1, 1, 5)), ((1, 1, 6), (1, 2, 10)), ((3, 1, 12), (1, 1, 6))])
def _(e, f):
    (a, b, c), (p, q, r) = e, f
    d = a * q - b * p
    x, y = Q(c * q - b * r, d), Q(a * r - c * p, d)
    lo, hi = sorted((Q(a, b), Q(p, q)))
    mid = (lo + hi) / 2
    I = lambda s: dbl(lo, hi, "a", s)
    X_, Y_ = min(Q(c, a), Q(r, p)), min(Q(c, b), Q(r, q))
    s = f"$x \\ge 0$, $y \\ge 0$, ${e2(a, b)} \\le {c}$, ${e2(p, q)} \\le {r}$"
    at = ex((x, "a"), (y, ""))
    return P(f"Боломжит муж: {s}. $P = ax + y$ хамгийн их утгаа ${pt(x, y)}$ орой дээр авах $a$-гийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй. Өөр оройд тэнцүү утга авч болно.", f"A feasible region is {s}. Write, as a double inequality, all the values of $a$ for which $P = ax + y$ has its greatest value at the corner ${pt(x, y)}$. An equal value at another corner is allowed.",
             I("\\le"), [(I("<"), "boundary", ("Захын утганд хоёр оройд ижил утга гарна. Бодлого үүнийг зөвшөөрсөн.", "At the end values two corners give the same $P$, and the problem allows this.")), (f"$a \\ge {rat(lo)}$", "one-of-two", (f"$a$ хэт том бол ${pt(X_, 0)}$ орой дээр $P$ илүү их болно.", f"If $a$ is too large, $P$ is greater at the corner ${pt(X_, 0)}$.")), (f"$a \\le {rat(hi)}$", "one-of-two", (f"$a$ хэт бага бол ${pt(0, Y_)}$ орой дээр $P$ илүү их болно.", f"If $a$ is too small, $P$ is greater at the corner ${pt(0, Y_)}$."))],
             (f"${pt(x, y)}$ дээр $P = {at}$. ${pt(X_, 0)}$ дээр $P = {cf(X_, 'a')}$: ${at} \\ge {cf(X_, 'a')}$ тул $a \\le {rat(hi)}$. ${pt(0, Y_)}$ дээр $P = {rat(Y_)}$: ${at} \\ge {rat(Y_)}$ тул $a \\ge {rat(lo)}$. ${pt(0, 0)}$ дээр $P = 0$ нь бага.", f"At ${pt(x, y)}$, $P = {at}$. At ${pt(X_, 0)}$, $P = {cf(X_, 'a')}$: ${at} \\ge {cf(X_, 'a')}$ gives $a \\le {rat(hi)}$. At ${pt(0, Y_)}$, $P = {rat(Y_)}$: ${at} \\ge {rat(Y_)}$ gives $a \\ge {rat(lo)}$. At ${pt(0, 0)}$, $P = 0$ is smaller."),
             ("$P$-гийн утгыг хөрш хоёр орой дээрх утгатай жишээрэй.", "Compare $P$ with its value at the two neighbouring corners."), [ck(a, b, c, x, y), ck(p, q, r, x, y), f"Eq({S(hi)}*({x})+({y}), {S(hi)}*({S(X_)}))", f"Eq({S(lo)}*({x})+({y}), {S(Y_)})", f"{S(mid)}*({x})+({y}) > {S(mid)}*({S(X_)})", f"{S(mid)}*({x})+({y}) > {S(Y_)}"])


@H.kind("compare", 4, [((1, 1, 7), (1, 3, 15), 19, (4, 6)), ((2, 1, 12), (1, 1, 8), 10, (5, 3)), ((3, 1, 18), (1, 1, 10), 12, (5, 4))])
def _(e, f, new, pr):
    def best(r2):
        (a, b, c), (p, q, _) = e, f
        d = a * q - b * p
        x, y = Q(c * q - b * r2, d), Q(a * r2 - c * p, d)
        cs = [(min(Q(c, a), Q(r2, p)), Q(0)), (x, y), (Q(0), min(Q(c, b), Q(r2, q)))]
        v = [pr[0] * u + pr[1] * w for u, w in cs]
        assert x >= 0 and y >= 0 and x.q == y.q == 1 and max(v) == v[1] and v.count(v[1]) == 1
        return (x, y), v
    p1, v1 = best(f[2])
    p2, v2 = best(new)
    d = v2[1] - v1[1]
    bod = lambda a, b, g: [[a, *[f"${v}$" for v in e]], [b, *[f"${v}$" for v in f]], [g, *[f"${v}$" for v in pr], ""]]
    T = lambda v: (f"${rat(v)}$ мянган төгрөг", f"${rat(v)}$ thousand tugriks")
    c1, c2, ob = f"{e2(*e[:2])} \\le {e[2]}", f"{e2(*f[:2])} \\le {f[2]}", e2(*pr)
    return P(f"Цех долоо хоногт $A$ загварын $x$ тавиур, $B$ загварын $y$ тавиур хийнэ. Нэг тавиурт орох материал, цаг, түүний ашиг ба долоо хоногийн нийт нөөцийг хүснэгтэд өгчээ.{table(['', '$A$', '$B$', 'Нийт нөөц'], bod('Материал (м²)', 'Цаг', 'Ашиг (мянган ₮)'))}Ажлын цагийн нийт хязгаарыг {W(f[2], 'abl')} ${new}$ болговол хамгийн их ашиг хэдэн мянган төгрөгөөр нэмэгдэх вэ?", f"A workshop makes $x$ shelves of model $A$ and $y$ shelves of model $B$ a week. The table gives the material and hours for one shelf, the profit on it, and the amounts available in a week.{table(['', '$A$', '$B$', 'Available'], bod('Material (m²)', 'Hours', 'Profit (thousand ₮)'))}By how many thousand tugriks does the greatest profit grow if the total limit on hours goes from ${f[2]}$ to ${new}$?",
             T(d), [(T(v2[1]), "stopped", ("Энэ нь шинэ хамгийн их ашиг. Өсөлтийг асуусан.", "That is the new greatest profit. The question is how much it grew.")), (T(v1[1]), "stopped", ("Энэ нь хуучин хамгийн их ашиг.", "That is the old greatest profit.")), (T((new - f[2]) * pr[1]), "wrong-story", ("Нэмэгдсэн цагийг $B$ загварын ашгаар үржүүлжээ. Материал ч бас хязгаартай.", "The extra hours were multiplied by the profit on model $B$. The material is limited too."))],
             (f"${c1}$, ${c2}$, $P = {ob}$. Хамгийн сайн орой ${pt(*p1)}$: $P = {v1[1]}$. Цаг ${new}$ болоход орой ${pt(*p2)}$ цэгт шилжинэ: $P = {v2[1]}$. Хоёр тохиолдолд ч бусад оройд $P$ үүнээс бага. Өсөлт: ${v2[1]} - {v1[1]} = {d}$.", f"${c1}$, ${c2}$, $P = {ob}$. The best corner is ${pt(*p1)}$ with $P = {v1[1]}$. With ${new}$ hours it moves to ${pt(*p2)}$ with $P = {v2[1]}$. Both times the other corners give less. The growth is ${v2[1]} - {v1[1]} = {d}$."),
             ("Бодлогыг хоёр удаа, цагийн хоёр хязгаараар тус тусад нь бодоорой.", "Solve the problem twice, once for each limit on the hours."), [f"Eq(Max({', '.join(S(v) for v in v2)}) - Max({', '.join(S(v) for v in v1)}), {d})", ck(*e, *p1), ck(*f, *p1), ck(*e, *p2), ck(f[0], f[1], new, *p2)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Эхлээд бүтцийг нь ажиглаарай. Богино зам бий.", "Look at the structure first. There is a short way."),
         ("Системийн бүтцийг ашиглан стандарт бус бодлого бодох.", "Use the structure of a system to solve unusual problems."),
         ("Нэмэх, хасах, үржүүлэх, шинэ хувьсагч оруулах аргаас тохирохыг хайна.", "Try adding, subtracting, multiplying or bringing in new unknowns."))


@X.kind("modelling", 5, [(3, 4, 6, 6, 4, 3, 0), (10, 12, 15, 30, 6, 15, 1), (40, 48, 60, 120, 48, 60, 2)])
def _(u, f, d, a, b, c, i):
    t1, t2 = Q(a, u) + Q(b, f) + Q(c, d), Q(a, d) + Q(b, f) + Q(c, u)
    L = a + b + c
    assert Q(1, u) + Q(1, d) == Q(2, f) and L == Q(f) * (t1 + t2) / 2
    who, en = [("Аялагч", "A hiker"), ("Дугуйчин", "A cyclist"), ("Жолооч", "A driver")][i]
    K = lambda v: (f"${dec(v)}$ км", f"${dec(v)}$ km")
    e1 = f"{F('x', u)} + {F('y', f)} + {F('z', d)} = {dec(t1)}"
    e_2 = f"{F('x', d)} + {F('y', f)} + {F('z', u)} = {dec(t2)}"
    key, sm = f"{F(1, u)} + {F(1, d)} = {rat(Q(2, f))}", f"{F('2(x + y + z)', f)} = {dec(t1+t2)}"
    one = (f"Нэг тийш явах дундаж хурд ${f}$ км/ц биш. Хоёр хугацааг хамтад нь авч үзээрэй.", f"The average speed one way is not ${f}$ km/h. Take the two times together.")
    return P(f"$A$ ба $B$ суурингийн хоорондох зам өгсүүр, тэгш, уруу хэсгүүдтэй. {who} өгсүүр замд ${u}$ км/ц, тэгш замд ${f}$ км/ц, уруу замд ${d}$ км/ц хурдтай явдаг. $A$-аас $B$ хүртэл ${dec(t1)}$ цаг, тэр замаараа буцахад ${dec(t2)}$ цаг явжээ. $A$-аас $B$ хүртэлх замын уртыг олоорой.", f"The road from village $A$ to village $B$ has uphill, flat and downhill parts. {en} goes ${u}$ km/h uphill, ${f}$ km/h on the flat and ${d}$ km/h downhill. The trip from $A$ to $B$ takes ${dec(t1)}$ hours and the way back along the same road ${dec(t2)}$ hours. How long is the road from $A$ to $B$?",
             K(L), [(K(2 * L), "stopped", ("Энэ нь хоёр тийш явсан зам.", "That is the distance there and back.")), (K(f * t1), "wrong-story", one), (K(f * t2), "wrong-story", one)],
             (f"$A$-аас явахад өгсүүр $x$, тэгш $y$, уруу $z$ км гэе. ${e1}$, ${e_2}$. ${key}$ тул нэмбэл ${sm}$, $x + y + z = {L}$.", f"Going from $A$, let $x$ km be uphill, $y$ km flat and $z$ km downhill. ${e1}$ and ${e_2}$. Since ${key}$, adding gives ${sm}$ and $x + y + z = {L}$."),
             ("Буцахад өгсүүр нь уруу болно. Хоёр хугацааг нэмээрэй.", "On the way back uphill becomes downhill. Add the two times."), [f"Eq(Rational(1,{u})+Rational(1,{d}), Rational(2,{f}))", f"Eq({f}*({S(t1)}+{S(t2)})/2, {L})", f"Eq({S(t1)}, Rational({a},{u})+Rational({b},{f})+Rational({c},{d}))"])


@X.kind("multi-step", 5, [(11, 30), (17, 70), (20, 96)])
def _(s, p):
    sol = [(x, y) for x in range(1, s) for y in range(x + 1, s) if x * y * (x + y) == p and x * y + x + y == s]
    a, b = [v for v in range(1, s) if v * (s - v) == p]
    q = next(t for t in sol if sum(t) == a)
    mid = (pp((a, b)), "stopped", ("Энэ хоёр тоо бол $x + y$ ба $xy$.", "Those two numbers are $x + y$ and $xy$."))
    if len(sol) == 2:
        q2 = next(t for t in sol if sum(t) == b)
        w = ("$x + y$ ба $xy$-ийн утгыг хооронд нь сольсон тохиолдлыг бас шалгаарай.", "Check the case where the values of $x + y$ and $xy$ trade places too.")
        wr = [(pp(q), "one-of-two", w), (pp(q2), "one-of-two", w), mid]
        end = (f"$x + y = {b}$, $xy = {a}$ бол ${pt(*q2)}$.", f"If $x + y = {b}$ and $xy = {a}$, it is ${pt(*q2)}$.")
    else:
        assert len(sol) == 1
        wr = [mid, (pp((q[1], q[0])), "swap-xy", ("$x < y$ байх ёстой.", "It must be $x < y$.")), (pp((q[0] - 1, q[1] + 1)) if q[0] > 1 and (q[0] - 1) * (q[1] + 1) != b else pp((1, a - 2)), "one-equation", ("Нийлбэр нь таарч байгаа ч үржвэрийг шалгаарай.", "The sum fits, but check the product."))]
        end = (f"$x + y = {b}$, $xy = {a}$ байх натурал тоо байхгүй.", f"No natural numbers have $x + y = {b}$ and $xy = {a}$.")
    sy = two(f"xy + x + y = {s}", f"x^2y + xy^2 = {p}")
    return P(f"$x$, $y$ нь натурал тоо, $x < y$. Системийн бүх шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй: ${sy}$", f"$x$ and $y$ are natural numbers and $x < y$. Find all solutions $(x,\\ y)$ of the system: ${sy}$",
             pp(*sorted(sol)), wr, (f"$u = x + y$, $v = xy$ гэе. $u + v = {s}$, $uv = {p}$ тул $u$, $v$ нь ${a}$ ба ${b}$. $x + y = {a}$, $xy = {b}$ бол ${pt(*q)}$. {end[0]}", f"Let $u = x + y$ and $v = xy$. Then $u + v = {s}$ and $uv = {p}$, so $u$ and $v$ are ${a}$ and ${b}$. If $x + y = {a}$ and $xy = {b}$, the pair is ${pt(*q)}$. {end[1]}"),
             ("$x^2y + xy^2$ илэрхийллийг үржигдэхүүн болгон задлаарай.", "Factor $x^2y + xy^2$."), [f"Eq({x}*{y}+{x}+{y}, {s})" for x, y in sol] + [f"Eq({x}**2*{y}+{x}*{y}**2, {p})" for x, y in sol] + [f"Eq({a}+{b}, {s})", f"Eq({a}*{b}, {p})"])


@X.kind("multi-step", 5, [(3, 2), (7, 3), (7, 6)])
def _(a, b):
    s = a - b
    r = math.isqrt(s * s + 4 * b * s)
    x, y = (s + r) // 2, (s - r) // 2
    assert x * x == a * x + b * y and y * y == a * y + b * x and x != y
    sy = two(f"x^2 = {e2(a, b)}", f"y^2 = {e2(b, a)}")
    df = "x - y" if s == 1 else f"{s}(x - y)"
    return P(f"$x \\ne y$ байх бүх шийдийг $(x,\\ y)$ хэлбэрээр бичээрэй: ${sy}$", f"Find all solutions $(x,\\ y)$ of the system in which $x \\ne y$: ${sy}$",
             pp((y, x), (x, y)), [(pp((0, 0), (a + b, a + b)), "wrong-story", ("Энэ нь $x = y$ үеийн шийдүүд. $x \\ne y$ гэсэн нөхцөлийг хараарай.", "Those are the solutions with $x = y$. Look at the condition $x \\ne y$.")), (pp((x, y)), "one-of-two", ("$x$, $y$-ийн байрыг солиход систем өөрчлөгдөхгүй. Тиймээс хоёр дахь шийд бий.", "The system stays the same when $x$ and $y$ trade places. So there is a second solution.")), (pp((-x, -y), (-y, -x)), "sign")],
             (f"Хасвал $x^2 - y^2 = {df}$. $x \\ne y$ тул $x + y = {s}$. $y = {s} - x$ гэж орлуулбал ${qd(1, -s, -b*s)} = 0$, $x = {y}$ эсвэл $x = {x}$.", f"Subtracting gives $x^2 - y^2 = {df}$. Since $x \\ne y$, $x + y = {s}$. Substituting $y = {s} - x$, ${qd(1, -s, -b*s)} = 0$, so $x = {y}$ or $x = {x}$."),
             ("Нэг тэгшитгэлээс нөгөөг хасаад $x - y$ үржигдэхүүнийг ялгаарай.", "Subtract one equation from the other and take out the factor $x - y$."), [f"Eq(({x})**2, {a}*({x})+{b}*({y}))", f"Eq(({y})**2, {b}*({x})+{a}*({y}))", f"Ne({x}, {y})"])


@X.kind("figure", 5, [2, 3, 1])
def _(a):
    A2 = a * a
    k2 = A2 + Q(1, 4)
    y = (-2, 10) if a == 3 else (-2, 8)
    return P(f"Зурагт $y = |x^2 - {A2}|$ функцийн графикийг өгчээ. $y = x + k$ шулуун энэ графиктай яг гурван ерөнхий цэгтэй байх $k$-гийн бүх утгыг олоорой.", f"The figure shows the graph of $y = |x^2 - {A2}|$. Find every value of $k$ for which the line $y = x + k$ has exactly three points in common with this graph.",
             vals("k", a, k2), [(vals("k", a), "one-of-two", ("Шулуун графикийн дунд хэсгийг шүргэх тохиолдол бас бий.", "There is also the case where the line touches the middle part of the graph.")), (vals("k", k2), "one-of-two", (f"Шулуун ${pt(-a, 0)}$ цэгийг дайрах тохиолдлыг бас шалгаарай.", f"Check also the line through ${pt(-a, 0)}$.")), (vals("k", -a, a), "wrong-story", (f"$k = {-a}$ үед шулуун ${pt(a, 0)}$ цэгийг дайрна. Тэр үед ерөнхий цэг ганц.", f"With $k = {-a}$ the line passes through ${pt(a, 0)}$. Then there is only one common point."))],
             (f"$k = {a}$ үед шулуун ${pt(-a, 0)}$ цэгийг дайрч, $x = {-a}$, $x = {a-1}$, $x = {a+1}$ дээр гурван ерөнхий цэгтэй. Дунд хэсэгт $y = {A2} - x^2$. ${A2} - x^2 = x + k$ буюу $x^2 + x + k - {A2} = 0$, $D = {1+4*A2} - 4k = 0$, $k = {rat(k2)}$. Энэ үед нэг шүргэх цэг, гадна талын хоёр хэсэг тус бүр дээр нэг цэг байна. Бусад $k$-д ерөнхий цэгийн тоо $3$ биш.", f"With $k = {a}$ the line passes through ${pt(-a, 0)}$ and there are three common points, at $x = {-a}$, $x = {a-1}$, $x = {a+1}$. In the middle part $y = {A2} - x^2$. Then ${A2} - x^2 = x + k$, that is $x^2 + x + k - {A2} = 0$, and $D = {1+4*A2} - 4k = 0$ gives $k = {rat(k2)}$. There is one point of contact and one point on each outer part. For any other $k$ the number of common points is not $3$."),
             ("$y = x + k$ шулууныг доороос дээш шилжүүлж, ерөнхий цэгийн тоо хаана өөрчлөгдөхийг ажиглаарай.", "Move the line $y = x + k$ upwards and watch where the number of common points changes."),
             [f"Eq(Abs(({x})**2-{A2}), ({x})+{a})" for x in (-a, a - 1, a + 1)] + [f"Eq({1+4*A2}-4*{S(k2)}, 0)", f"Rational(1,2) < {a}", f"1+4*({A2}+{S(k2)}) > 0"],
             fig=plane(x=(-5, 5), y=y, paths=curve(lambda x: abs(x * x - A2), (-5, 5), y, 200)))


PARTS = [A, B, C, D, E, NL, G, H, X]
