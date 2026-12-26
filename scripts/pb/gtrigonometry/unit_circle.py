# -*- coding: utf-8 -*-
"""Trigonometry · Radians and the unit circle.

Skill: measure angles by arc length, use s = r*theta and S = r^2*theta/2, see
cosine and sine as the coordinates of a point on the unit circle, and turn any
angle into a first-quadrant one by whole turns, reference angle and sign.
What goes wrong: degrees put into s = r*theta, the half in the sector area
dropped, x and y swapped, the reference angle taken to the y-axis, the sign of
the quadrant forgotten, cosine treated as odd or sine as even.
Can do it: combine arcs, exact values and symmetry in a problem of several
steps (a rolling wheel, a belt, overlapping circles, equally spaced points).
No graphs, no identities beyond cos^2 + sin^2 = 1, no equations beyond reading
the points off the circle.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, ang, arc, circle, dec, geo_fig, lin, note, plane, polygon, rat, seg, table

UNIT, PREFIX = "radians-and-the-unit-circle", "tri-uc"
TITLE = ("Радиан ба нэгж тойрог", "Radians & the Unit Circle")
BLURB = ("Радиан, нумын урт ба секторын талбай, нэгж тойргийн цэг, мөчийн тэмдэг ба жишиг өнцөг, тойргийг тойрсон яг утгууд, тэгш хэм.",
         "Radians, arc length and sector area, points on the unit circle, signs and reference angles, exact values around the circle, and symmetry.")
MASTERY = {
    "skill": ("Өнцгийг радианаар хэмжиж нумын урт, секторын талбайг олно. Косинус ба синусыг нэгж тойргийн цэгийн координат гэж ойлгож, дурын мөч дэх онцгой өнцгийн яг утгыг олно.",
              "Measure angles in radians and find arc lengths and sector areas. Understand cosine and sine as the coordinates of a point on the unit circle and find exact values of special angles in any quadrant."),
    "mistakes": [
        ("$s = r\\theta$ томьёонд өнцгийг градусаар орлуулах.", "Putting an angle in degrees into $s = r\\theta$."),
        ("Секторын талбайн томьёоны $\\frac{1}{2}$-ийг орхих.", "Dropping the $\\frac{1}{2}$ in the area of a sector."),
        ("Косинус ба синусыг, өөрөөр хэлбэл $x$ ба $y$ координатыг солих.", "Swapping cosine and sine, that is, the $x$ and $y$ coordinates."),
        ("Жишиг өнцгийг $x$ тэнхлэгээс биш, $y$ тэнхлэгээс хэмжих.", "Measuring the reference angle from the $y$-axis, not from the $x$-axis."),
        ("Утгын хэмжээг олоод мөчийн тэмдгийг мартах.", "Finding the size of a value but forgetting the sign of the quadrant."),
        ("$\\cos(-\\theta)$-г $-\\cos\\theta$ гэж бичих.", "Writing $\\cos(-\\theta)$ as $-\\cos\\theta$."),
    ],
    "canDo": ("Нум, талбай, яг утга, тэгш хэмийг хослуулан өнхөрч буй дугуй, хоёр дугуйг ороосон оосор, огтлолцсон тойргийн олон алхамт бодлогыг бодно.",
              "Combine arcs, areas, exact values and symmetry in problems of several steps: a rolling wheel, a belt round two wheels, overlapping circles."),
}
WHY.update({
    "no-pi": ("$\\pi$-г орхижээ.", "The $\\pi$ was left out."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "forgot-half": ("$\\frac{1}{2}$ үржигдэхүүнийг орхижээ.", "The factor $\\frac{1}{2}$ was left out."),
    "not-asked": ("Энэ нь завсрын утга. Бодлого өөр зүйл асуусан.", "That is a step on the way, not what the problem asks for."),
    "swap-xy": ("Косинус нь $x$, синус нь $y$ координат. Байрыг нь сольжээ.", "Cosine is the $x$ coordinate and sine is the $y$ coordinate. They are swapped."),
    "sign": ("Тэмдэг буруу байна. Цэг аль мөчид байгааг хараарай.", "The sign is wrong. Look at the quadrant of the point."),
    "special-swap": ("Онцгой өнцгүүдийн утгыг сольжээ. Том хурц өнцгийн синус нь том.", "The special values are swapped. A larger acute angle has a larger sine."),
    "one-of-two": ("Ийм өнцөг хоёр бий. Нэгийг нь орхижээ.", "There are two such angles. One is missing."),
})
PI, r2, r3, HALF = sp.pi, sp.sqrt(2), sp.sqrt(3), sp.Rational(1, 2)
CM, MT = ("см", "cm"), ("м", "m")


# --- helpers ----------------------------------------------------------------
def _l(v):
    t = sp.latex(v).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def L(v):
    """A sympy value in LaTeX, a positive term first: 24\\pi - 18\\sqrt{3}."""
    if isinstance(v, str):
        return v
    v = sp.sympify(v)
    if not isinstance(v, sp.Add):
        return _l(v)
    ts = sorted(v.args, key=lambda t: (float(t) < 0, bool(t.has(r2) or t.has(r3)), t.has(PI)))
    out = _l(ts[0])
    for t in ts[1:]:
        out += f" - {_l(-t)}" if float(t) < 0 else f" + {_l(t)}"
    return out


def m(v):
    return f"${L(v)}$"


def pf(q):
    """q half-turns: pf(5/6) -> \\frac{5\\pi}{6}."""
    return L(Q(q) * PI)


def plain(q):
    """The same angle as text inside a drawing: 5π/6."""
    q = Q(q)
    return ("" if q.p == 1 else str(q.p)) + "π" + ("" if q.q == 1 else f"/{q.q}")


def co(q):
    return sp.cos(Q(q) * PI)


def si(q):
    return sp.sin(Q(q) * PI)


def pr(a, b):
    return f"({L(a)},\\ {L(b)})"


def lst(vs):
    return "$" + ",\\ ".join(L(v) for v in vs) + "$"


def hp(qs):
    """A list of angles given in half-turns."""
    return lst([Q(z) * PI for z in qs])


def neg(v):
    """A value after an operation: brackets when negative."""
    t = L(v)
    return f"\\left({t}\\right)" if t.startswith("-") else t


QD = {k: "$\\text{%s}$" % t for k, t in zip((1, 2, 3, 4), ("I", "II", "III", "IV"))}


def ch(q):
    return "$" + " < ".join(q) + "$"


def orders(o, fb):
    a, b, c = o
    return [(ch(q), "order", fb) for q in ((c, b, a), (b, a, c), (a, c, b))]


def bi(t):
    """~ stands for the tangent: tg in Mongolian, tan in English; ~2 is its square."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\d}k])~", r"\1\\,~", t)
    return tuple(t.replace("~2", "\\text{%s}^2" % f).replace("~", "\\text{%s}\\," % f) for f in ("tg", "tan"))


def PT(mn, en, ans, wrong, why, hint, check, fig=None):
    """P with ~ for the tangent in every text; answers may be bare sympy values."""
    g = lambda v: v if isinstance(v, (str, tuple)) else m(v)
    w2 = [(bi(g(w[0])), w[1], bi(w[2] if len(w) > 2 else WHY[w[1]])) for w in wrong]
    return P(bi(mn)[0], bi(en)[1], bi(g(ans)), w2, bi(why), bi(hint), check, fig=fig)


def on(r, d, c=(0, 0)):
    return (c[0] + r * math.cos(math.radians(d)), c[1] + r * math.sin(math.radians(d)))


def deg(q):
    return float(q) * 180


def circ(pts=(), objs=(), show=(), extra=None, r=4, height=200):
    """The unit circle (drawn with radius r) with its axes; pts = {"P": degrees}."""
    p = {"O": (0, 0), "l": (-r - 0.5, 0), "r": (r + 0.5, 0), "d": (0, -r - 0.5), "u": (0, r + 0.5)}
    p.update({k: on(r, d) for k, d in dict(pts).items()})
    p.update(extra or {})
    return geo_fig(p, [{"kind": "ray", "from": "l", "to": "r"}, {"kind": "ray", "from": "d", "to": "u"}, circle("O", r), *objs], show=show, height=height)


def both(f):
    """A figure with units: f(0) Mongolian, f(1) English."""
    return f(0), f(1)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Радиан гэж юу вэ", "What a radian is"),
         ("Нэг радиан өнцгийн нум яг нэг радиусын урттай. Хагас эргэлт нь $\\pi$ радиан.", "An angle of one radian has an arc exactly one radius long. Half a turn is $\\pi$ radians."),
         ("Радианыг радиусаар хэмжсэн нум гэж ойлгох, градустай холбох.", "Understand a radian as an arc measured in radii, and connect it with degrees."),
         ("$180^\\circ = \\pi$ радиан. Радиан руу $\\frac{\\pi}{180}$-ээр, градус руу $\\frac{180}{\\pi}$-ээр үржүүлнэ.", "$180^\\circ = \\pi$ radians. Multiply by $\\frac{\\pi}{180}$ to get radians and by $\\frac{180}{\\pi}$ to get degrees."))


@A.kind("figure", 1, [("Хагас тойрогт", "half of the circle", "\\pi", "3.14", "pi"), ("Тойргийн дөрөвний гурван хэсэгт", "three quarters of the circle", "\\frac{3\\pi}{2}", "4.71", "3*pi/2"), ("Бүтэн тойрогт", "the whole circle", "2\\pi", "6.28", "2*pi")])
def _(mn, en, t, ap, py):
    v = int(float(ap))
    bad = [(v + 1, "arith", (f"${ap} < {v+1}$ тул сүүлийн утас бүтнээрээ багтахгүй.", f"${ap} < {v+1}$, so the last string does not fit completely.")),
           (6, "not-asked", ("Энэ нь бүтэн тойрогт багтах тоо.", "That is how many fit round the whole circle.")),
           (3, "not-asked", ("Энэ нь хагас тойрогт багтах тоо.", "That is how many fit on half of the circle.")),
           (2, "arith", ("Хоёр радиус нь диаметрийн урт. Нум түүнээс урт.", "Two radii make the diameter. The arc is longer than that."))]
    fg = geo_fig({"O": (0, 0), "A": (4, 0), "B": on(4, math.degrees(1)), "n": on(4.7, math.degrees(.5))},
                 [circle("O", 4), arc("O", 4, 0, math.degrees(1), color="accent"), seg("O", "A", "r"), seg("O", "B"), note("n", "r", color="accent")], show="O", height=170)
    return PT(f"Тойргийн радиустай тэнцүү урттай утаснуудыг тойргийн дагуу завсаргүй, давхцуулахгүй тавина. Зурагт эхний утсыг ялгажээ. {mn} хамгийн олондоо хэдэн утас бүтнээрээ багтах вэ?",
              f"Strings as long as the radius are laid along a circle without gaps or overlaps. The first string is highlighted in the figure. What is the greatest number of whole strings that fit on {en}?",
              v, bad,
              (f"Утас бүр $1$ радиан төв өнцөгт харгалзана. Энэ хэсгийн төв өнцөг ${t} \\approx {ap}$ радиан тул ${v}$ утас бүтнээрээ багтана.", f"Each string takes up an angle of $1$ radian at the centre. This part has a central angle of ${t} \\approx {ap}$ radians, so ${v}$ whole strings fit."),
              ("Нэг утас хэдэн радиан төв өнцөгт харгалзах вэ?", "How many radians at the centre does one string take up?"), [f"Eq(floor({py}), {v})"], fg)


@A.kind("compare", 1, [((Q(5, 6), Q(7, 9), Q(3, 4)), 1, -1), ((Q(7, 6), Q(9, 8), Q(6, 5)), 1, 1), ((Q(15, 8), Q(9, 5), Q(11, 6)), 2, -1)])
def _(q, base, s):
    at = dict(zip("abc", q))
    o = sorted("abc", key=at.get)
    B0 = pf(base)
    d = ", ".join(f"${B0} - {k} = {pf(base - x)}$" if s < 0 else f"${k} - {B0} = {pf(x - base)}$" for k, x in at.items())
    end = ("Дутуу нь их бол өнцөг нь бага.", "The angle that falls short by more is smaller.") if s < 0 else ("Илүү нь их бол өнцөг нь их.", "The angle with the larger excess is larger.")
    return PT(f"$a = {pf(q[0])}$, $b = {pf(q[1])}$, $c = {pf(q[2])}$. Градус руу хөрвүүлэхгүйгээр $a$, $b$, $c$-г жишиж, $<$ тэмдгээр өсөх дарааллаар бичээрэй.",
              f"$a = {pf(q[0])}$, $b = {pf(q[1])}$, $c = {pf(q[2])}$. Without converting to degrees, compare $a$, $b$, $c$ and write them in increasing order with $<$ signs.",
              ch(o), orders(o, (f"Өнцөг бүр ${B0}$ өнцгөөс хэдээр зөрж байгааг дахин жишээрэй.", f"Compare once more how far each angle is from ${B0}$.")),
              (f"{d}. {end[0]} Иймд {ch(o)}.", f"{d}. {end[1]} So {ch(o)}."),
              (f"Гурван өнцөг бүгд ${B0}$ өнцөгт ойрхон. Зөрүү бүрийг олоорой.", f"All three angles are close to ${B0}$. Find each difference."),
              [f"{S(at[o[0]])} < {S(at[o[1]])}", f"{S(at[o[1]])} < {S(at[o[2]])}"])


@A.kind("find-the-mistake", 1, [([(40, None), (75, None), (210, Q(6, 7)), (108, None)],), ([(36, None), (150, Q(5, 12)), (105, None), (240, None)],), ([(54, Q(3, 5)), (126, None), (144, None), (315, None)],)])
def _(rows):
    d, bad = next((a, b) for a, b in rows if b)
    v = Q(d, 180)
    t = [table(h, [[f"${a}^\\circ$", f"${pf(b or Q(a, 180))}$"] for a, b in rows]) for h in (["Градус", "Радиан"], ["Degrees", "Radians"])]
    cand = [(1 / v * PI, "upside-down"), (v / 2 * PI, "arith", ("$180$-д биш, $360$-д хуваажээ.", "It was divided by $360$, not by $180$.")), (2 * v * PI, "arith", ("$180$-д биш, $90$-д хуваажээ.", "It was divided by $90$, not by $180$.")), (v, "no-pi")]
    return PT(f"Хүснэгтийн нэг мөрөнд алдаа бий. Тэр мөрийн градусаар өгсөн өнцгийг радианаар зөв бичээрэй.{t[0]}", f"One row of the table has a mistake. Write the degree measure of that row correctly in radians.{t[1]}",
              v * PI, cand, (f"Алдаа ${d}^\\circ$ өнцгийн мөрөнд бий: ${d} \\cdot \\frac{{\\pi}}{{180}} = {pf(v)}$. Бусад мөр зөв.", f"The mistake is in the row of ${d}^\\circ$: ${d} \\cdot \\frac{{\\pi}}{{180}} = {pf(v)}$. The other rows are right."),
              ("$90^\\circ = \\frac{\\pi}{2}$, $180^\\circ = \\pi$ гэдгийг ашиглан мөр бүрийг ойролцоогоор шалгаарай.", "Use $90^\\circ = \\frac{\\pi}{2}$ and $180^\\circ = \\pi$ to check each row roughly."),
              [f"Eq({d}*pi/180, {S(v)}*pi)", f"Ne({S(bad)}, {S(v)})"])


@A.kind("multi-step", 2, [(Q(3, 4), 15), (Q(7, 6), 30), (Q(5, 4), 45)])
def _(s, d):
    e = Q(d, 180)
    v = (s + e) / 2
    return PT(f"Хоёр өнцгийн нийлбэр ${pf(s)}$ радиан, ялгавар ${d}^\\circ$. Их өнцгийг радианаар олоорой.", f"Two angles have the sum ${pf(s)}$ radians and the difference ${d}^\\circ$. Find the larger angle in radians.",
              v * PI, [((s - e) / 2 * PI, "not-asked", ("Энэ нь бага өнцөг.", "That is the smaller angle.")), ((s + e) * PI, "forgot-half", ("Нийлбэр дээр ялгаврыг нэмбэл их өнцгийг хоёр дахин авсантай тэнцүү. $2$-т хуваах үлджээ.", "The sum plus the difference is twice the larger angle. It still has to be halved.")), (s / 2 * PI, "arith", ("Нийлбэрийг тэнцүү хуваажээ. Өнцгүүд тэнцүү биш.", "The sum was split equally, but the angles are not equal."))],
              (f"${d}^\\circ = {pf(e)}$. Их өнцөг: $\\left({pf(s)} + {pf(e)}\\right) \\div 2 = {pf(v)}$.", f"${d}^\\circ = {pf(e)}$. The larger angle is $\\left({pf(s)} + {pf(e)}\\right) \\div 2 = {pf(v)}$."),
              ("Эхлээд нийлбэр ба ялгаврыг нэг нэгжээр бичээрэй.", "First write the sum and the difference in the same unit."), [f"Eq({S(v)}*pi + {S(s-v)}*pi, {S(s)}*pi)", f"Eq({S(v)} - {S(s-v)}, Rational({d},180))"])


@A.kind("reverse", 2, [(Q(5, 6),), (Q(4, 5),), (Q(9, 10),)])
def _(q):
    n = int(2 / (1 - q))
    return PT(f"Зөв олон өнцөгтийн дотоод өнцөг бүр ${pf(q)}$ радиан. Олон өнцөгт хэдэн талтай вэ?", f"Every interior angle of a regular polygon is ${pf(q)}$ radians. How many sides does the polygon have?",
              n, [(n // 2, "arith", ("Гадаад өнцгүүдийн нийлбэр $\\pi$ биш, $2\\pi$.", "The exterior angles add up to $2\\pi$, not $\\pi$.")), (n - 2, "not-asked", ("Дотоод өнцгүүдийн нийлбэр $(n - 2)\\pi$. Энэ нь $n$ биш, $n - 2$.", "The interior angles add up to $(n - 2)\\pi$. This is $n - 2$, not $n$.")), (2 * n, "arith", ("Гадаад өнцгүүдийн нийлбэр $4\\pi$ биш, $2\\pi$.", "The exterior angles add up to $2\\pi$, not $4\\pi$."))],
              (f"Гадаад өнцөг $\\pi - {pf(q)} = {pf(1-q)}$. Гадаад өнцгүүдийн нийлбэр $2\\pi$ тул $2\\pi \\div {pf(1-q)} = {n}$.", f"The exterior angle is $\\pi - {pf(q)} = {pf(1-q)}$. The exterior angles add up to $2\\pi$, so $2\\pi \\div {pf(1-q)} = {n}$."),
              ("Гадаад өнцөг хэдэн радиан вэ?", "How many radians is the exterior angle?"), [f"Eq(({n}-2)*pi/{n}, {S(q)}*pi)"])


@A.kind("modelling", 2, [(30,), (50,), (100,)])
def _(t):
    v = int(t / (2 * math.pi))
    a, b = dec(v * Q("6.28")), dec((v + 1) * Q("6.28"))
    return PT(f"Тоглоомын дугуй нийт ${t}$ радиан эргээд зогсов. Хэдэн бүтэн эргэлт хийсэн бэ? $2\\pi \\approx 6.28$.", f"A toy wheel turned through ${t}$ radians altogether and stopped. How many complete turns did it make? $2\\pi \\approx 6.28$.",
              v, [(v + 1, "arith", ("Сүүлийн эргэлт дуусаагүй.", "The last turn was not finished.")), (int(t / math.pi), "arith", ("Энэ нь бүтэн хийсэн хагас эргэлтийн тоо. Бүтэн эргэлт $2\\pi$ радиан.", "That is the number of complete half turns. A full turn is $2\\pi$ radians.")), (0, "arith", (f"${t}$ градус биш, ${t}$ радиан эргэсэн.", f"The wheel turned ${t}$ radians, not ${t}$ degrees."))],
              (f"${v} \\cdot 6.28 = {a} < {t}$, ${v+1} \\cdot 6.28 = {b} > {t}$. Иймд ${v}$ бүтэн эргэлт.", f"${v} \\cdot 6.28 = {a} < {t}$, ${v+1} \\cdot 6.28 = {b} > {t}$. So ${v}$ complete turns."),
              ("Нэг бүтэн эргэлт хэдэн радиан вэ?", "How many radians is one complete turn?"), [f"{v}*2*pi < {t}", f"{v+1}*2*pi > {t}"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нумын урт", "Arc length"),
         ("Өнцөг радианаар байвал нумын урт $s = r\\theta$. Хариунд $\\pi$ гарвал тэр чигээр нь үлдээгээрэй.", "With the angle in radians, the arc length is $s = r\\theta$. If $\\pi$ appears in the answer, leave it there."),
         ("$s = r\\theta$ томьёог нэг өнцөгт харгалзах хэд хэдэн нум, эргэлтийн хурданд хэрэглэх.", "Use $s = r\\theta$ for several arcs with the same angle and for speeds of turning."),
         ("$s$ нь нумын урт, $r$ нь радиус, $\\theta$ нь радианаар хэмжсэн төв өнцөг: $s = r\\theta$, $\\theta = \\frac{s}{r}$.", "$s$ is the arc length, $r$ the radius and $\\theta$ the central angle in radians: $s = r\\theta$, $\\theta = \\frac{s}{r}$."))


@B.kind("figure", 1, [(2, Q(3, 2)), (3, Q(4, 3)), (4, Q(5, 4))])
def _(d, q):
    a = deg(q)
    fg = both(lambda i: geo_fig({"O": (0, 0), "a": (2.6, 0), "b": (4, 0), "c": on(2.6, a), "e": on(4, a), "n": (3.4, -.6)},
                                [arc("O", 2.6, 0, a), arc("O", 4, 0, a), seg("O", "a", dashed=True), seg("O", "c", dashed=True), seg("a", "b", color="accent"), note("n", f"{d} {MT[i]}", color="accent"), seg("c", "e")], show="O", height=180))
    x = L(d * q * PI)
    return PT(f"Хоёр гүйгч нэг төвтэй хоёр тойрог замаар зэрэгцэн гүйнэ. Гадна замын радиус дотор замынхаас ${d}$ м илүү. Тэд төвийг тойрон ${pf(q)}$ радиан гүйхэд гадна замын гүйгч нөгөөгөөсөө хэдэн м илүү гүйх вэ?",
              f"Two runners run side by side on two circular tracks with the same centre. The radius of the outer track is ${d}$ m greater than that of the inner one. They run ${pf(q)}$ radians round the centre. How many metres more does the outer runner run?",
              d * q * PI, [(d * q, "no-pi"), (2 * d * q * PI, "arith", ("Диаметрийн зөрүүг авчээ. $s = r\\theta$ томьёонд радиус орно.", "The difference of the diameters was used. $s = r\\theta$ needs the radius.")), (q * PI, "not-asked", ("Энэ нь зөвхөн өнцөг. Радиусын зөрүүгээр үржүүлээгүй байна.", "That is only the angle. It was not multiplied by the difference of the radii."))],
              (f"Дотор радиусыг $r$ гэвэл илүү зам $(r + {d}) \\cdot {pf(q)} - r \\cdot {pf(q)} = {d} \\cdot {pf(q)} = {x}$ м. $r$ хасагдана.", f"If the inner radius is $r$, the extra distance is $(r + {d}) \\cdot {pf(q)} - r \\cdot {pf(q)} = {d} \\cdot {pf(q)} = {x}$ m. The $r$ cancels."),
              ("Дотор радиусыг $r$ гэж тэмдэглээд хоёр нумыг бичээрэй.", "Call the inner radius $r$ and write both arcs."), [f"Eq(expand((x+{d})*{S(q)}*pi - x*{S(q)}*pi), {S(d*q)}*pi)"], fg)


@B.kind("figure", 2, [(10, 40, 6), (12, 30, 5), (15, 45, 9)])
def _(r, R, s):
    v = Q(s * r, R)
    k = 4 / R
    t = rat(Q(s * 100, R))

    def draw(i):
        x = -r * k
        return geo_fig({"O": (0, 0), "H": on(4, 35), "a": (x, 0), "b": (x, -4.6), "c": (x - .7, -4.6), "d": (x + .7, -4.6), "e": (x + .5, -5.8), "f": (x - .5, -5.8), "g": on(r * k, -55), "n": on(r * k + 1.1, -42)},
                       [circle("O", r * k, fill=True), circle("O", 4, dashed=True), seg("O", "H", f"{R} {CM[i]}", color="accent"), seg("O", "g"), note("n", f"{r} {CM[i]}"), seg("a", "b"), polygon("c", "d", "e", "f")], show=("H",), height=230)
    return PT(f"Худгийн олс ${r}$ см радиустай тэнхлэг дээр ороогдоно. Бариулын $H$ үзүүр тэнхлэгийн төвөөс ${R}$ см зайтай. $H$ үзүүр тойргоор ${s}$ м зам туулахад хувин хэдэн м дээшлэх вэ?",
              f"The rope of a well winds onto an axle of radius ${r}$ cm. The end $H$ of the handle is ${R}$ cm from the centre of the axle. The point $H$ travels ${s}$ m along its circle. How many metres does the bucket rise?",
              f"${dec(v)}$", [(f"${dec(Q(s*R, r))}$", "upside-down"), (f"${s}$", "arith", ("Өнцөг нь ижил ч радиус өөр тул хоёр нум тэнцүү биш.", "The angle is the same, but the radii differ, so the two arcs are not equal.")), (f"${dec(s-v)}$", "arith", ("Энэ нь хоёр замын зөрүү.", "That is the difference of the two distances."))],
              (f"Тэнхлэг ба бариул ижил өнцгөөр эргэнэ: $\\theta = \\frac{{{s*100}}}{{{R}}} = {t}$ радиан. Хувин ${r} \\cdot {t} = {rat(v*100)}$ см, өөрөөр хэлбэл ${dec(v)}$ м дээшилнэ.", f"The axle and the handle turn through the same angle: $\\theta = \\frac{{{s*100}}}{{{R}}} = {t}$ radians. The bucket rises ${r} \\cdot {t} = {rat(v*100)}$ cm, which is ${dec(v)}$ m."),
              ("Бариул эргэсэн өнцгийг радианаар олоорой. Тэнхлэг ч мөн адил эргэнэ.", "Find the angle of the handle in radians. The axle turns through the same angle."), [f"Eq(Rational({s*100},{R})*{r}, {S(v*100)})"], both(draw))


@B.kind("figure", 2, [(6, 10, "2"), (5, 8, "2"), (9, 12, "2.5")])
def _(a, b, g):
    g = Q(g)
    t = Q(b - a) / g
    r = a / t
    k = 4.6 / float(r + g)
    d = math.degrees(float(t))
    s = 90 - d / 2
    q, R = float(r) * k, float(r + g) * k

    def draw(i):
        return geo_fig({"O": (0, 0), "a": on(q, s), "b": on(R, s), "c": on(q, s + d), "e": on(R, s + d), "n": (0, q - .55), "k": (0, R + .55)},
                       [arc("O", q, s, s + d), arc("O", R, s, s + d), seg("O", "a", dashed=True), seg("O", "c", dashed=True), seg("a", "b", f"{dec(g)} {CM[i]}"), seg("c", "e"), ang("O", "a", "c", "θ", radius=.5), note("n", f"{a} {CM[i]}"), note("k", f"{b} {CM[i]}")], show="O", height=200)
    return PT(f"Зурагт $O$ төвтэй хоёр нумын урт ${a}$ см ба ${b}$ см, радиусуудынх нь зөрүү ${dec(g)}$ см. $\\theta$ төв өнцгийг радианаар олж, аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.", f"In the figure two arcs with centre $O$ are ${a}$ cm and ${b}$ cm long, and their radii differ by ${dec(g)}$ cm. Find the central angle $\\theta$ in radians, as a decimal or a whole number.",
              f"${dec(t)}$", [(f"${dec(Q(b)/g)}$", "arith", ("Зөвхөн том нумыг авчээ. Түүний радиус нь өгсөн зөрүү биш.", "Only the longer arc was used. Its radius is not the given difference.")), (f"${dec(Q(a)/g)}$", "arith", ("Зөвхөн бага нумыг авчээ. Түүний радиус нь өгсөн зөрүү биш.", "Only the shorter arc was used. Its radius is not the given difference.")), (f"${b-a}$", "not-asked", ("Энэ нь нумуудын зөрүү. Радиусуудын зөрүүд хуваах үлджээ.", "That is the difference of the arcs. It still has to be divided by the difference of the radii."))],
              (f"Бага радиусыг $r$ гэвэл $r\\theta = {a}$, $(r + {dec(g)})\\theta = {b}$. Хасвал ${dec(g)}\\theta = {b-a}$, $\\theta = {dec(t)}$.", f"If the smaller radius is $r$, then $r\\theta = {a}$, $(r + {dec(g)})\\theta = {b}$. Subtracting gives ${dec(g)}\\theta = {b-a}$, $\\theta = {dec(t)}$."),
              ("Хоёр нумд $s = r\\theta$ бичээд нэгийг нь нөгөөгөөс нь хасаарай.", "Write $s = r\\theta$ for both arcs and subtract one from the other."), [f"Eq({S(r)}*{S(t)}, {a})", f"Eq(({S(r)}+{S(g)})*{S(t)}, {b})", f"{S(t)} < 3"], both(draw))


@B.kind("modelling", 2, [(40, 15), (50, 9), (45, 12)])
def _(r, n):
    v = Q(r * n, 30)
    w = L(Q(n, 30) * PI)
    return PT(f"Салхин цахилгаан үүсгүүрийн далавчны үзүүр төвөөсөө ${r}$ м зайтай. Далавч минутад ${n}$ удаа эргэнэ. Үзүүр нь секундэд хэдэн м зам туулах вэ?", f"The tip of a wind turbine blade is ${r}$ m from the centre. The blade makes ${n}$ turns per minute. How many metres does the tip travel in one second?",
              v * PI, [(v * PI / 2, "arith", ("Нэг эргэлтийг $\\pi$ радиан гэж авчээ. Бүтэн эргэлт $2\\pi$.", "One turn was taken as $\\pi$ radians. A full turn is $2\\pi$.")), (v * 60 * PI, "not-asked", ("Энэ нь минутад туулах зам.", "That is the distance in one minute.")), (v, "no-pi")],
              (f"Секундэд эргэх өнцөг: $\\frac{{{n} \\cdot 2\\pi}}{{60}} = {w}$ радиан. Туулах зам: ${r} \\cdot {w} = {L(v*PI)}$ м.", f"The angle per second is $\\frac{{{n} \\cdot 2\\pi}}{{60}} = {w}$ radians. The distance is ${r} \\cdot {w} = {L(v*PI)}$ m."),
              ("Далавч нэг секундэд хэдэн радиан эргэх вэ?", "Through how many radians does the blade turn in one second?"), [f"Eq({r}*{n}*2*pi/60, {S(v)}*pi)"])


@B.kind("reverse", 2, [(4, "$r$ талтай квадратын", "a square with side $r$"), (3, "$r$ талтай адил талт гурвалжны", "an equilateral triangle with side $r$"), (6, "$r$ талтай зөв зургаан өнцөгтийн", "a regular hexagon with side $r$")])
def _(k, mn, en):
    return PT(f"$r$ радиустай секторын периметр {mn} периметртэй тэнцүү. Секторын төв өнцөг хэдэн радиан вэ?", f"The perimeter of a sector of radius $r$ is equal to the perimeter of {en}. How many radians is the central angle of the sector?",
              k - 2, [(k, "arith", ("Секторын периметрт хоёр радиус бас орно.", "The perimeter of the sector also contains two radii.")), (k - 1, "arith", ("Нэг л радиус хасжээ. Секторын хилд хоёр радиус бий.", "Only one radius was subtracted. The border of a sector has two.")), ((k - 2) * PI, "arith", ("$s = r\\theta$ томьёонд нэмэлт $\\pi$ байхгүй.", "There is no extra $\\pi$ in $s = r\\theta$."))],
              (f"$2r + r\\theta = {k}r$, эндээс $\\theta = {k} - 2 = {k-2}$.", f"$2r + r\\theta = {k}r$, so $\\theta = {k} - 2 = {k-2}$."),
              ("Хоёр периметрийг $r$ ба $\\theta$ үсгээр илэрхийлээрэй.", "Write both perimeters with $r$ and $\\theta$."), [f"Eq(2 + ({k-2}), {k})", f"{k-2} < 2*pi"])


@B.kind("compare", 2, [(10, 6), (15, 10), (14, 8)])
def _(a, b):
    v = Q(12 * a, b)
    return PT(f"Цагны минутын зүү ${a}$ см, цагийн зүү ${b}$ см урт. Ижил хугацаанд минутын зүүний үзүүр цагийн зүүний үзүүрээс хэд дахин урт зам туулах вэ?", f"The minute hand of a clock is ${a}$ cm long and the hour hand is ${b}$ cm long. In the same time, how many times as far does the tip of the minute hand travel as the tip of the hour hand?",
              v, [(12, "arith", ("Энэ нь зөвхөн өнцгүүдийн харьцаа. Зүүнүүд ижил урттай биш.", "That is only the ratio of the angles. The hands are not equally long.")), (Q(a, b), "arith", ("Энэ нь зөвхөн уртуудын харьцаа. Зүүнүүд өөр өөр өнцгөөр эргэнэ.", "That is only the ratio of the lengths. The hands turn through different angles.")), (Q(60 * a, b), "arith", ("Минутын зүү цагийн зүүнээс $60$ биш, $12$ дахин хурдан эргэнэ.", "The minute hand turns $12$ times as fast as the hour hand, not $60$ times."))],
              (f"$12$ цагийн турш минутын зүү $24\\pi$, цагийн зүү $2\\pi$ радиан эргэнэ. $\\frac{{{a} \\cdot 24\\pi}}{{{b} \\cdot 2\\pi}} = {rat(v)}$.", f"In $12$ hours the minute hand turns $24\\pi$ radians and the hour hand $2\\pi$. $\\frac{{{a} \\cdot 24\\pi}}{{{b} \\cdot 2\\pi}} = {rat(v)}$."),
              ("$12$ цагийн турш зүү бүр хэдэн радиан эргэх вэ?", "Through how many radians does each hand turn in $12$ hours?"), [f"Eq({a}*24*pi/({b}*2*pi), {S(v)})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Секторын талбай", "Area of a sector"),
         ("Өнцөг радианаар байвал секторын талбай $S = \\frac{1}{2}r^2\\theta = \\frac{1}{2}rs$. Хариунд $\\pi$ ба язгуурыг үлдээгээрэй.", "With the angle in radians, the area of a sector is $S = \\frac{1}{2}r^2\\theta = \\frac{1}{2}rs$. Leave $\\pi$ and roots in the answer."),
         ("Секторын талбайг нумын урт, хөвч, шүргэгчтэй холбож олох.", "Find sector areas together with arcs, chords and tangents."),
         ("$r$ нь радиус, $\\theta$ нь радианаар хэмжсэн төв өнцөг, $s$ нь нумын урт. Дугуйн $\\frac{\\theta}{2\\pi}$ хэсгийг авна: $S = \\frac{\\theta}{2\\pi} \\cdot \\pi r^2 = \\frac{1}{2}r^2\\theta$.", "$r$ is the radius, $\\theta$ the central angle in radians, $s$ the arc length. Take the part $\\frac{\\theta}{2\\pi}$ of the disc: $S = \\frac{\\theta}{2\\pi} \\cdot \\pi r^2 = \\frac{1}{2}r^2\\theta$."))


@C.kind("reverse", 1, [(3,), (5,), (4,)])
def _(k):
    return PT(f"Секторын талбайг см²-ээр, нумын уртыг см-ээр хэмжихэд талбайн тоо нь нумын уртын тооноос ${k}$ дахин их гарав. Радиус хэдэн см вэ?", f"The area of a sector in cm² is a number ${k}$ times as large as its arc length in cm. How many centimetres is the radius?",
              2 * k, [(k, "forgot-half"), (4 * k, "not-asked", ("Энэ нь диаметр.", "That is the diameter.")), (Q(k, 2), "arith", ("$2$-оор үржүүлэхийн оронд $2$-т хуваажээ.", "It was divided by $2$, not multiplied by $2$."))],
              (f"$S = \\frac{{1}}{{2}}rs$, $S = {k}s$. Иймд $\\frac{{1}}{{2}}r = {k}$, $r = {2*k}$.", f"$S = \\frac{{1}}{{2}}rs$, $S = {k}s$. So $\\frac{{1}}{{2}}r = {k}$, $r = {2*k}$."),
              ("Талбайг нумын урт $s$-ээр илэрхийлээрэй.", "Write the area with the arc length $s$."), [f"Eq(Rational(1,2)*{2*k}, {k})"])


@C.kind("reverse", 1, [("1.5", 12), ("0.8", 8), ("2.5", 15)])
def _(t, s):
    T = Q(t)
    r = s / T
    v = r * s / 2
    tb = table(["$r$", "$\\theta$", "$s$", "$S$"], [["$4$", "$2$", "$8$", "$16$"], [" ", f"${t}$", f"${s}$", "?"]])
    return PT(f"Хүснэгтийн мөр бүр нэг секторын радиус, радианаар хэмжсэн төв өнцөг, нумын урт, талбайг заана. Асуултын тэмдгийн оронд ямар тоо байх вэ?{tb}", f"Each row of the table gives the radius, the central angle in radians, the arc length and the area of a sector. What number belongs in place of the question mark?{tb}",
              v, [(r, "not-asked", ("Энэ нь радиус. Талбайг олох үлджээ.", "That is the radius. The area is still to be found.")), (2 * v, "forgot-half"), (f"${dec(s * T * s / 2)}$", "arith", ("Радиусыг олохдоо $s$-ийг $\\theta$-д хуваахын оронд үржүүлжээ.", "To find the radius, $s$ was multiplied by $\\theta$ in place of being divided."))],
              (f"$r = \\frac{{s}}{{\\theta}} = {s} \\div {t} = {rat(r)}$. $S = \\frac{{1}}{{2}} \\cdot {rat(r)} \\cdot {s} = {rat(v)}$.",) * 2, ("Эхлээд $s = r\\theta$ томьёогоор радиусыг олоорой.", "First find the radius from $s = r\\theta$."), [f"Eq({S(r)}*{S(T)}, {s})", f"Eq(Rational(1,2)*{S(r)}**2*{S(T)}, {S(v)})"])


@C.kind("figure", 2, [(Q(1, 3), sp.Integer(6)), (Q(1, 2), sp.Integer(8)), (Q(2, 3), 6 * r3)])
def _(q, c):
    r = sp.simplify(c / 2 / si(q / 2))
    v = r**2 * q / 2 * PI
    tri = r**2 * si(q) / 2
    a = deg(q)
    s = 90 - a / 2
    fg = geo_fig({"O": (0, 0), "A": on(4, s), "B": on(4, s + a)}, [arc("O", 4, s, s + a, sector=True, fill=True), seg("A", "B", color="accent"), ang("O", "A", "B", plain(q), right=False)], show="OAB", height=190)
    how = {Q(1, 3): ("$OAB$ адил талт гурвалжин", "Triangle $OAB$ is equilateral"), Q(1, 2): ("$OAB$ адил хажуут тэгш өнцөгт гурвалжин", "Triangle $OAB$ is an isosceles right triangle"), Q(2, 3): ("$O$ цэгээс $AB$ хөвчид өндөр буулгавал $r$ гипотенузтай тэгш өнцөгт гурвалжин гарна. Хөвчийн хагас $3\\sqrt{3}$ нь түүний $\\frac{\\pi}{3}$ өнцгийн эсрэг катет", "The height from $O$ to $AB$ gives a right triangle with hypotenuse $r$. Half of the chord, $3\\sqrt{3}$, is its leg opposite the angle $\\frac{\\pi}{3}$")}[q]
    return PT(f"Зурагт $O$ төвтэй секторын төв өнцөг ${pf(q)}$ радиан, $AB$ хөвч ${L(c)}$ урттай. Секторын талбайг олоорой.", f"In the figure the sector with centre $O$ has central angle ${pf(q)}$ radians, and the chord $AB$ has length ${L(c)}$. Find the area of the sector.",
              v, [(2 * v, "forgot-half"), (r * q * PI, "not-asked", ("Энэ нь нумын урт.", "That is the arc length.")), (sp.expand(v - tri), "not-asked", ("Энэ нь хөвч ба нумын хоорондох хэсгийн талбай.", "That is the area between the chord and the arc."))],
              (f"{how[0]} тул $r = {L(r)}$. $S = \\frac{{1}}{{2}} \\cdot {L(r**2)} \\cdot {pf(q)} = {L(v)}$.", f"{how[1]}, so $r = {L(r)}$. $S = \\frac{{1}}{{2}} \\cdot {L(r**2)} \\cdot {pf(q)} = {L(v)}$."),
              ("$OAB$ гурвалжнаас радиусыг олоорой.", "Find the radius from triangle $OAB$."), [f"Eq(simplify(2*({r})*sin({S(q/2)}*pi) - ({c})), 0)", f"Eq(simplify(({r})**2*{S(q)}*pi/2 - ({v})), 0)"], fg)


@C.kind("figure", 2, [(10, 1), (12, 2), (15, 4)])
def _(R, k):
    r = R / sp.sqrt(k + 1)
    q = float(r) / R * 4.5
    fg = both(lambda i: geo_fig({"O": (0, 0), "a": on(4.5, 45), "b": on(4.5, 135)}, [arc("O", 4.5, 45, 135, sector=True, fill=True), arc("O", q, 45, 135, sector=True, fill="paper"), seg("O", "a", f"{R} {CM[i]}"), seg("O", "b")], show="O", height=180))
    return PT(f"Радиус нь ${R}$ см секторыг ижил төвтэй нумаар хоёр хуваажээ. Зурагт будсан гадна хэсэг ба дотор талын секторын талбайн харьцаа ${k} : 1$. Дотор талын секторын радиус хэдэн см вэ?", f"A sector of radius ${R}$ cm is cut in two by an arc with the same centre. The areas of the shaded outer part and of the inner sector are in the ratio ${k} : 1$. How many centimetres is the radius of the inner sector?",
              r, [(Q(R, k + 1), "arith", ("Талбай радиусын квадраттай пропорционал. Радиусыг шууд хуваажээ.", "The area is proportional to the square of the radius. The radius itself was divided.")), (Q(R * R, k + 1), "not-asked", ("Энэ нь радиусын квадрат.", "That is the square of the radius.")), (R - r, "not-asked", ("Энэ нь гадна хэсгийн өргөн.", "That is the width of the outer part."))],
              (f"Бүтэн сектор ба дотор талын секторын талбайн харьцаа ${k+1} : 1$, өнцөг нь ижил. Дотор радиусыг $r$ гэвэл ${R}^2 = {k+1}r^2$, $r = {L(r)}$.", f"The areas of the whole sector and the inner sector are in the ratio ${k+1} : 1$, with the same angle. If the inner radius is $r$, then ${R}^2 = {k+1}r^2$, $r = {L(r)}$."),
              ("Бүтэн секторын талбай дотор талынхаас хэд дахин их вэ?", "How many times as large as the inner sector is the whole sector?"), [f"Eq(({R}**2 - ({r})**2)/({r})**2, {k})"], fg)


@C.kind("figure", 3, [(6, Q(1, 3)), (8, Q(1, 4)), (6, Q(1, 6))])
def _(r, q):
    t = sp.tan(q * PI)
    tri, sec = r * r * t / 2, r * r * q * PI / 2
    v = tri - sec
    fg = both(lambda i: geo_fig({"O": (0, 0), "A": (4, 0), "B": (4, 4 * float(t))}, [polygon("O", "A", "B", fill=True, color="accent"), arc("O", 4, 0, deg(q), sector=True, fill="paper"), seg("O", "A", f"{r} {CM[i]}"), ang("A", "O", "B", right=True), ang("O", "A", "B", plain(q), radius=.6)], show="OAB", height=220 if q > Q(1, 4) else 180))
    calc = f"\\frac{{1}}{{2}} \\cdot {r} \\cdot {L(r*t)} = {L(tri)}", f"\\frac{{1}}{{2}} \\cdot {r}^2 \\cdot {pf(q)} = {L(sec)}"
    return PT(f"$AB$ шулуун $O$ төвтэй, ${r}$ см радиустай тойргийг $A$ цэгт шүргэнэ. $\\angle AOB = {pf(q)}$ радиан. $AB$, $OB$ хэрчим ба нумаар хүрээлэгдсэн, зурагт будсан хэсгийн талбай хэдэн см² вэ?", f"The line $AB$ touches the circle with centre $O$ and radius ${r}$ cm at the point $A$. $\\angle AOB = {pf(q)}$ radians. How many cm² is the shaded area between $AB$, $OB$ and the arc?",
              v, [(tri, "not-asked", ("Энэ нь бүтэн гурвалжны талбай. Секторыг хасаагүй байна.", "That is the whole triangle. The sector was not subtracted.")), (sec, "not-asked", ("Энэ нь секторын талбай.", "That is the area of the sector.")), (2 * v, "forgot-half")],
              (f"$AB = {r} \\cdot ~{pf(q)} = {L(r*t)}$. Гурвалжин: ${calc[0]}$. Сектор: ${calc[1]}$. Ялгавар: ${L(v)}$.", f"$AB = {r} \\cdot ~{pf(q)} = {L(r*t)}$. Triangle: ${calc[0]}$. Sector: ${calc[1]}$. Difference: ${L(v)}$."),
              ("Шүргэгч радиустай перпендикуляр. Тэгш өнцөгт гурвалжнаас секторыг хасаарай.", "A tangent is perpendicular to the radius. Take the sector away from the right triangle."), [f"Eq(simplify({r}*{r}*tan({S(q)}*pi)/2 - {r}**2*{S(q)}*pi/2 - ({v})), 0)"], fg)


@C.kind("multi-step", 3, [(20,), (24,), (32,)])
def _(p):
    k = p // 4
    return PT(f"${p}$ см утсыг бүтнээр нь ашиглан секторын хил гаргав. Секторын талбай хамгийн ихдээ хэдэн см² байх вэ?", f"A wire ${p}$ cm long is bent, using all of it, into the border of a sector. What is the greatest possible area of the sector in cm²?",
              k * k, [(2 * k * k, "forgot-half"), (k, "not-asked", ("Энэ нь талбай хамгийн их байх үеийн радиус.", "That is the radius that gives the greatest area.")), (2, "not-asked", ("Энэ нь талбай хамгийн их байх үеийн төв өнцөг.", "That is the central angle that gives the greatest area."))],
              (f"Радиус $r$ бол нум ${p} - 2r$, талбай $S = \\frac{{1}}{{2}}r({p} - 2r) = {2*k}r - r^2 = {k*k} - (r - {k})^2$. Хамгийн их утга нь $r = {k}$ үед ${k*k}$.", f"If the radius is $r$, the arc is ${p} - 2r$ and the area is $S = \\frac{{1}}{{2}}r({p} - 2r) = {2*k}r - r^2 = {k*k} - (r - {k})^2$. The greatest value is ${k*k}$, when $r = {k}$."),
              ("Нумыг $r$ радиусаар илэрхийлээд талбайг $r$-ийн квадрат функц болгоорой.", "Write the arc with the radius $r$ and turn the area into a quadratic function of $r$."), [f"Eq(expand({k*k} - (x-{k})**2 - x*({p}-2*x)/2), 0)", f"Rational({p}-2*{k},{k}) < 2*pi"])


# ---------------------------------------------------------------- D
D = Part("D", 1, ("Нэгж тойргийн цэг", "Points on the unit circle"),
         ("$\\theta$ өнцгийн цэг нь $(\\cos\\theta,\\ \\sin\\theta)$. Өнцгийг $x$ тэнхлэгийн эерэг хагасаас цагийн зүүний эсрэг хэмжинэ. Язгуурыг хуваарьт бүү үлдээгээрэй.", "The point of the angle $\\theta$ is $(\\cos\\theta,\\ \\sin\\theta)$. Angles are measured anticlockwise from the positive $x$-axis. Leave no root in a denominator."),
         ("Косинус, синус, тангенсийг цэгийн координатаар унших, $x^2 + y^2 = 1$ тэгшитгэлийг хэрэглэх.", "Read cosine, sine and tangent from coordinates and use $x^2 + y^2 = 1$."),
         bi(("Нэгж тойрог дээр $x = \\cos\\theta$, $y = \\sin\\theta$, $~\\theta = \\frac{y}{x}$, $\\cos^2\\theta + \\sin^2\\theta = 1$.", "On the unit circle $x = \\cos\\theta$, $y = \\sin\\theta$, $~\\theta = \\frac{y}{x}$, $\\cos^2\\theta + \\sin^2\\theta = 1$.")))


@D.kind("figure", 1, [(-3, 4, "cos"), (-2, -4, "sin"), (4, -2, "tan")])
def _(x, y, f):
    r = sp.sqrt(x * x + y * y)
    v = sp.radsimp({"cos": x / r, "sin": y / r, "tan": Q(y, x)}[f])
    nm = {"cos": "\\cos", "sin": "\\sin", "tan": "~"}[f]
    p = f"$P({x},\\ {y})$. "
    if f == "tan":
        bad = [(Q(x, y), "upside-down"), (-v, "sign"), (sp.radsimp(y / r), "not-asked", ("Энэ нь $\\sin\\theta$.", "That is $\\sin\\theta$."))]
        how = (p + f"$~\\theta = \\frac{{y}}{{x}} = {L(v)}$. $OP$ зайд хуваах нь энэ харьцааг өөрчлөхгүй.", p + f"$~\\theta = \\frac{{y}}{{x}} = {L(v)}$. Dividing by $OP$ does not change this ratio.")
        chk = f"Eq(Rational({y},{x}), {S(v)})"
    else:
        c, o = (x, y) if f == "cos" else (y, x)
        bad = [(c, "arith", ("$P$ цэг нэгж тойрог дээр биш. Координатыг $OP$ зайд хуваана.", "$P$ is not on the unit circle. The coordinate has to be divided by the distance $OP$.")), (-v, "sign"), (sp.radsimp(o / r), "swap-xy")]
        how = tuple(p + f"$OP = \\sqrt{{{x*x} + {y*y}}} = {L(r)}$. {w} $\\{f}\\theta = {L(v)}$." for w in ("Нэгж тойргийн цэгийг олохдоо координатуудыг $OP$ зайд хуваана:", "To get the point on the unit circle, divide the coordinates by $OP$:"))
        chk = f"Eq(simplify(({c})/sqrt({x*x+y*y}) - ({v})), 0)"
    return PT(f"$O$ цэгээс татсан $\\theta$ өнцгийн цацраг $P$ цэгийг дайрна. Зургаас $P$ цэгийн координатыг уншиж, ${nm}\\theta$ утгыг олоорой.", f"The ray of the angle $\\theta$ from $O$ passes through the point $P$. Read the coordinates of $P$ from the figure and find the value of ${nm}\\theta$.",
              v, bad, how, ("$P$ цэгийн координат ба $OP$ зайг хэрэглээрэй.", "Use the coordinates of $P$ and the distance $OP$."), [chk],
              plane(x=(-5, 5), y=(-5, 5), paths=[[(0, 0), (x * 1.2, y * 1.2)]], points=[(x, y, "P"), (0, 0, "O")]))


@D.kind("recall", 1, [(90, 1, Q(3, 2)), (270, -1, Q(5, 2)), (180, 1, Q(7, 2))])
def _(s, g, q):
    p = lambda d: (int(round(math.cos(math.radians(d)))), int(round(math.sin(math.radians(d)))))
    t = g * int(q * 180)
    v = p(s + t)
    zero, back = p(t), p(s - t)
    left = q - 2 * int(q / 2)
    w = []
    for d in (0, 90, 180, 270):
        c = p(d)
        if c == v:
            continue
        fb = (("Хөдөлгөөнийг $(1,\\ 0)$ цэгээс эхлүүлжээ.", "The motion was started from $(1,\\ 0)$.") if c == zero else ("Эсрэг зүгт эргүүлжээ.", "It was turned in the opposite direction.") if c == back
              else (f"Цэг яг ${pf(q)}$ радиан эргэсэн эсэхийг дөрөвний нэг эргэлтээр тоолж шалгаарай.", f"Count in quarter turns to check that the point turned exactly ${pf(q)}$ radians."))
        w.append((f"${pr(*c)}$", "arith", fb))
    way = ("цагийн зүүний эсрэг", "anticlockwise") if g > 0 else ("цагийн зүүний дагуу", "clockwise")
    qn = int(left * 2)
    return PT(f"Цэг нэгж тойргийн ${pr(*p(s))}$ цэгээс хөдөлж, {way[0]} ${pf(q)}$ радиан эргэв. Хаана зогссон бэ? Координатыг нь бичээрэй.", f"A point starts at ${pr(*p(s))}$ on the unit circle and turns {way[1]} through ${pf(q)}$ radians. Where does it stop? Write the coordinates.",
              f"${pr(*v)}$", w, (f"${pf(q)}$ радиан нь {'бүтэн эргэлт ба ' if q > 2 else ''}дөрөвний {['', 'нэг', '', 'гурван'][qn]} эргэлт. ${pr(*p(s))}$ цэгээс {way[0]} эргэвэл ${pr(*v)}$ цэгт ирнэ.", f"${pf(q)}$ radians is {'a full turn and ' if q > 2 else ''}{['', 'a quarter turn', '', 'three quarter turns'][qn]}. Turning {way[1]} from ${pr(*p(s))}$ leads to ${pr(*v)}$."),
              ("Дөрөвний нэг эргэлт $\\frac{\\pi}{2}$ радиан.", "A quarter turn is $\\frac{\\pi}{2}$ radians."), [f"Eq(cos({s}*pi/180 + ({g})*{S(q)}*pi), {v[0]})", f"Eq(sin({s}*pi/180 + ({g})*{S(q)}*pi), {v[1]})"])


@D.kind("find-the-mistake", 1, [([("0.6", "-0.8"), ("-0.28", "0.96"), ("0.5", "0.5"), ("-1", "0")],), ([("-0.8", "0.6"), ("0.7", "0.3"), ("0", "-1"), ("0.96", "-0.28")],), ([("0.28", "0.96"), ("-0.6", "0.8"), ("0", "1"), ("-0.4", "-0.6")],)])
def _(rows):
    ok = [Q(a)**2 + Q(b)**2 for a, b in rows]
    i = next(k for k, v in enumerate(ok) if v != 1)
    t = [table([h, "$\\cos\\theta$", "$\\sin\\theta$"], [[f"${k+1}$", f"${x}$", f"${y}$"] for k, (x, y) in enumerate(rows)]) for h in ("Дугаар", "Number")]
    b_ = lambda z: f"({z})" if z.startswith("-") else z
    a, b = map(b_, rows[i])
    return PT(f"Хүснэгтийн мөр бүр нэг өнцгийн косинус ба синус байх ёстой. Гэвч нэг мөр ямар ч өнцөгт тохирохгүй. Тэр мөрийн дугаарыг бичээрэй.{t[0]}", f"Each row of the table should be the cosine and the sine of one angle, but one row does not fit any angle. Write the number of that row.{t[1]}",
              i + 1, [(k + 1, "arith", (f"${b_(rows[k][0])}^2 + {b_(rows[k][1])}^2 = 1$ тул энэ цэг нэгж тойрог дээр байна.", f"${b_(rows[k][0])}^2 + {b_(rows[k][1])}^2 = 1$, so this point is on the unit circle.")) for k in range(4) if k != i],
              (f"${a}^2 + {b}^2 = {dec(ok[i])} \\ne 1$. Энэ цэг нэгж тойрог дээр байхгүй. Бусад мөрд квадратуудын нийлбэр $1$.", f"${a}^2 + {b}^2 = {dec(ok[i])} \\ne 1$, so this point is not on the unit circle. In the other rows the squares add up to $1$."),
              ("Координатуудыг биш, квадратуудыг нь нэмээрэй.", "Add the squares of the coordinates, not the coordinates."), [f"Ne(Rational('{rows[i][0]}')**2+Rational('{rows[i][1]}')**2, 1)"] + [f"Eq(Rational('{x}')**2+Rational('{y}')**2, 1)" for k, (x, y) in enumerate(rows) if k != i])


@D.kind("reverse", 2, [(Q(2), 3), (Q(-3), 4), (Q(-1, 2), 2)])
def _(k, q):
    s = 1 if q in (1, 4) else -1
    n = 1 + k * k
    v = sp.radsimp(s / sp.sqrt(n))
    y = {Q(2): "2a", Q(-3): "-3a", Q(-1, 2): "-\\frac{a}{2}"}[k]
    sq = f"\\left({y}\\right)^2" if "frac" in y else f"({y})^2"
    return PT(f"$P(a,\\ {y})$ цэг нэгж тойргийн {QD[q]} мөчид оршино. $a$ тоог олж, хуваарьт язгуургүй бичээрэй.", f"The point $P(a,\\ {y})$ is on the unit circle in quadrant {QD[q]}. Find $a$ and write it without a root in the denominator.",
              v, [(-v, "sign"), (sp.radsimp(k * v), "not-asked", ("Энэ нь $y$ координат.", "That is the $y$ coordinate.")), (1 / n, "not-asked", ("Энэ нь $a^2$. Язгуур авч, тэмдгийг нь тавина.", "That is $a^2$. Take the root and give it its sign."))],
              (f"$a^2 + {sq} = {rat(n)}a^2 = 1$, $a^2 = {rat(1/n)}$. {QD[q]} мөчид $a {'>' if s > 0 else '<'} 0$ тул $a = {L(v)}$.", f"$a^2 + {sq} = {rat(n)}a^2 = 1$, $a^2 = {rat(1/n)}$. In quadrant {QD[q]}, $a {'>' if s > 0 else '<'} 0$, so $a = {L(v)}$."),
              ("Координатуудыг $x^2 + y^2 = 1$ тэгшитгэлд орлуулаарай.", "Substitute the coordinates into $x^2 + y^2 = 1$."), [f"Eq(simplify(({v})**2 + ({S(k)}*({v}))**2), 1)", f"({v})*({s}) > 0"])


@D.kind("figure", 2, [(Q(-7, 25),), (Q(-1, 8),), (Q(7, 25),)])
def _(c):
    v2 = 2 - 2 * c
    v = sp.sqrt(v2)
    a = math.degrees(math.acos(float(c)))
    fg = circ({"P": a, "A": 0}, [seg("O", "P"), seg("A", "P", color="accent"), ang("O", "A", "P", "θ")], show="AP")
    return PT(f"Зурагт нэгж тойрог дээр $A(1,\\ 0)$ ба $\\theta$ өнцгийн $P$ цэгийг тэмдэглэв. $\\cos\\theta = {rat(c)}$. $AP$ хэрчмийн уртыг бутархайгаар олоорой.", f"In the figure $A(1,\\ 0)$ and the point $P$ of the angle $\\theta$ are on the unit circle. $\\cos\\theta = {rat(c)}$. Find the length of $AP$ as a fraction.",
              v, [(v2, "not-asked", ("Энэ нь $AP^2$. Язгуур аваагүй байна.", "That is $AP^2$. The root was not taken.")), (1 - c, "arith", ("Энэ нь зөвхөн хэвтээ зай. $P$ цэгийн өндөр ч нөлөөлнө.", "That is only the horizontal distance. The height of $P$ counts too.")), (v / 2, "not-asked", ("Энэ нь $AP$ хэрчмийн хагас.", "That is half of $AP$."))],
              (f"$AP^2 = (1 - \\cos\\theta)^2 + \\sin^2\\theta = 1 - 2\\cos\\theta + 1 = 2 - 2 \\cdot {neg(c)} = {rat(v2)}$, $AP = {rat(v)}$.",) * 2,
              ("$P$ цэг $(\\cos\\theta,\\ \\sin\\theta)$. Хоёр цэгийн хоорондох зайн квадратыг бичээрэй.", "$P$ is $(\\cos\\theta,\\ \\sin\\theta)$. Write the square of the distance between the two points."), [f"Eq((1-{S(c)})**2 + (1-{S(c)}**2), {S(v)}**2)"], fg)


@D.kind("reverse", 2, [(1, -3, 4, "sin"), (2, 1, 5, "cos"), (-1, 4, 3, "sin")])
def _(a, b, d, f):
    ends = lambda lo, hi: sorted([Q(lo - b, a), Q(hi - b, a)])
    iv = lambda p, s="\\le": f"${rat(p[0])} {s} k {s} {rat(p[1])}$"
    v = ends(-d, d)
    num = "4 - k" if a < 0 else lin(a, b, "k")
    nm = {"sin": ("Синусын", "A sine"), "cos": ("Косинусын", "A cosine")}[f]
    return PT(f"$\\{f}\\theta = {F(num, d)}$ байх $\\theta$ өнцөг олддог $k$ тооны бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"Write, as a double inequality, all values of $k$ for which there is an angle $\\theta$ with $\\{f}\\theta = {F(num, d)}$.",
              iv(v), [(iv(ends(0, d)), "arith", (f"{nm[0]} утга сөрөг ч байж болно.", f"{nm[1]} can be negative too.")), (iv(ends(-1, 1)), "arith", ("Хүртвэр биш, бүтэн бутархай $-1$ ба $1$ тооны хооронд байна.", "It is the whole fraction, not the numerator, that lies between $-1$ and $1$.")), (iv(v, "<"), "arith", ("Захын $-1$ ба $1$ утга бас болно.", "The end values $-1$ and $1$ are also possible."))],
              (f"$-1 \\le {F(num, d)} \\le 1$, эндээс $-{d} \\le {num} \\le {d}$, {iv(v)}.", f"$-1 \\le {F(num, d)} \\le 1$, so $-{d} \\le {num} \\le {d}$ and {iv(v)}."),
              ("Нэгж тойргийн цэгийн координат ямар хоёр тооны хооронд байх вэ?", "Between what two numbers do the coordinates of a point on the unit circle lie?"), [f"Eq(({a}*({S(z)})+({b}))**2, {d}**2)" for z in v] + [f"{S(v[0])} < {S(v[1])}"])


@D.kind("figure", 3, [(Q(4, 3), 5), (Q(5, 12), 13), (Q(-3, 4), 5)])
def _(t, h):
    x, y = Q(t.q, h), Q(t.p, h)
    assert x * x + y * y == 1
    T = (4, 4 * float(t))
    fg = circ({"P": math.degrees(math.atan(float(t)))}, [seg("n", "k", color="blue"), seg("O", "T")], show=("P", "T", "O"), extra={"T": T, "n": (4, min(-3, T[1] - 1)), "k": (4, max(3, T[1] + 1))}, height=230)
    ot = rat(Q(h, t.q))
    return PT(f"$\\theta$ өнцгийн цацраг нэгж тойргийг $P$ цэгт, $(1,\\ 0)$ цэгт татсан шүргэгчийг $T\\left(1,\\ {rat(t)}\\right)$ цэгт огтолно. $P$ цэгийн координатыг олоорой.", f"The ray of the angle $\\theta$ meets the unit circle at $P$ and the tangent at $(1,\\ 0)$ at the point $T\\left(1,\\ {rat(t)}\\right)$. Find the coordinates of $P$.",
              f"${pr(x, y)}$", [(f"${pr(y, x)}$", "swap-xy"), (f"${pr(x, -y)}$", "sign"), (f"${pr(1/(1+abs(t)), t/(1+abs(t)))}$", "arith", ("Координатуудын модулийн нийлбэрт хуваажээ. $OT$ зайд хуваана.", "It was divided by the sum of the sizes of the coordinates. Divide by the distance $OT$."))],
              (f"$OT = \\sqrt{{1 + {rat(t*t)}}} = {ot}$. $T$ цэгийн координатыг $OT$ зайд хуваавал $P{pr(x, y)}$.", f"$OT = \\sqrt{{1 + {rat(t*t)}}} = {ot}$. Dividing the coordinates of $T$ by $OT$ gives $P{pr(x, y)}$."),
              ("$P$ ба $T$ нэг цацраг дээр байна, $OP = 1$. $OT$ хэд вэ?", "$P$ and $T$ are on the same ray, $OP = 1$. How long is $OT$?"), [f"Eq({S(x)}**2 + {S(y)}**2, 1)", f"Eq({S(y)}/{S(x)}, {S(t)})", f"{S(x)} > 0"], fg)


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Мөчийн тэмдэг ба жишиг өнцөг", "Signs and reference angles"),
          ("Мөч тэмдгийг, жишиг өнцөг хэмжээг шийднэ. Жишиг өнцгийг үргэлж $x$ тэнхлэгээс хэмжинэ.", "The quadrant decides the sign and the reference angle decides the size. A reference angle is always measured from the $x$-axis."),
          ("Мөчийг тогтоох, жишиг өнцгийг олох, тэмдэг ба хэмжээг нэгтгэх.", "Find the quadrant and the reference angle, and put sign and size together."),
          (f"$0$ ба $2\\pi$ хоёрын хоорондох $\\theta$ өнцгийн жишиг өнцөг: {QD[2]} мөчид $\\pi - \\theta$, {QD[3]} мөчид $\\theta - \\pi$, {QD[4]} мөчид $2\\pi - \\theta$.", f"For $\\theta$ between $0$ and $2\\pi$ the reference angle is $\\pi - \\theta$ in quadrant {QD[2]}, $\\theta - \\pi$ in quadrant {QD[3]} and $2\\pi - \\theta$ in quadrant {QD[4]}."))


@E_.kind("stripped-drill", 1, [(Q(2, 9), 2, 1), (Q(3, 10), 3, -1), (Q(1, 5), 4, 1)])
def _(b, q, g):
    ax = Q(1, 2) if q == 2 else Q(3, 2)
    v = ax + g * b
    ref = {2: 1 - v, 3: v - 1, 4: 2 - v}[q]
    asref = {2: 1 - b, 3: 1 + b, 4: 2 - b}[q]
    up = q == 2
    fg = circ({"P": deg(v)}, [seg("O", "P"), ang("O", "u" if up else "d", "P", plain(b))], show=("P", "O"))
    half = ("эерэг", "positive") if up else ("сөрөг", "negative")
    calc = f"$\\theta = {pf(ax)} {'+' if g > 0 else '-'} {pf(b)} = {pf(v)}$"
    return PT(f"$P$ цэг нэгж тойргийн {QD[q]} мөчид оршино. Зурагт $OP$ радиус $y$ тэнхлэгийн {half[0]} хагастай ${pf(b)}$ радиан өнцөг үүсгэнэ. $P$ цэгийн $\\theta$ өнцгийг радианаар олоорой. $0 \\le \\theta < 2\\pi$.", f"The point $P$ is on the unit circle in quadrant {QD[q]}. In the figure the radius $OP$ makes an angle of ${pf(b)}$ radians with the {half[1]} half of the $y$-axis. Find the angle $\\theta$ of $P$ in radians, where $0 \\le \\theta < 2\\pi$.",
              v * PI, [(asref * PI, "arith", ("Өгсөн өнцгийг $x$ тэнхлэгээс хэмжсэн гэж үзжээ. Энэ нь $y$ тэнхлэгээс хэмжсэн өнцөг.", "The given angle was treated as measured from the $x$-axis. It is measured from the $y$-axis.")), (ref * PI, "not-asked", ("Энэ нь жишиг өнцөг.", "That is the reference angle.")), ((ax - g * b) * PI, "arith", ("Энэ цэг $y$ тэнхлэгийн нөгөө талд, өөр мөчид байна.", "This point is on the other side of the $y$-axis, in another quadrant.")), ((2 - v) * PI, "arith", ("Цагийн зүүний дагуу хэмжжээ.", "It was measured clockwise."))],
              (f"$y$ тэнхлэгийн энэ хагас ${pf(ax)}$ өнцөгт байна. {calc}.", f"This half of the $y$-axis is at the angle ${pf(ax)}$. {calc}."),
              (f"$y$ тэнхлэгийн {half[0]} хагас ямар өнцөгт байна вэ?", f"At what angle is the {half[1]} half of the $y$-axis?"), [f"Eq({S(ax)} + ({g})*{S(b)}, {S(v)})", f"{S(Q(q-1, 2))} < {S(v)}", f"{S(v)} < {S(Q(q, 2))}"], fg)


@E_.kind("reverse", 1, [(Q(1, 5), "\\cos", "cos", (2, 3)), (Q(1, 7), "\\sin", "sin", (3, 4)), (Q(2, 9), "~", "tan", (2, 4))])
def _(b, f, py, qs):
    at = {1: b, 2: 1 - b, 3: 1 + b, 4: 2 - b}
    v = [at[q] for q in qs]
    h = Q(1, 2)
    ya = {"cos": [h + b, 3 * h - b], "sin": [3 * h - b, 3 * h + b], "tan": [h + b, 3 * h + b]}[py]
    each = ["$" + {2: "\\pi - ", 3: "\\pi + ", 4: "2\\pi - "}[q] + f"{pf(b)} = {pf(at[q])}$" for q in qs]
    return PT(f"$0 < \\theta < 2\\pi$, ${f}\\theta < 0$. $\\theta$ өнцгийн жишиг өнцөг ${pf(b)}$. $\\theta$ өнцгийн боломжит хоёр утгыг радианаар олоорой.", f"$0 < \\theta < 2\\pi$, ${f}\\theta < 0$. The reference angle of $\\theta$ is ${pf(b)}$. Find both possible values of $\\theta$ in radians.",
              hp(v), [(hp([at[q] for q in (1, 2, 3, 4) if q not in qs]), "sign", ("Жишиг өнцөг зөв ч эдгээр мөчид тэмдгийн нөхцөл биелэхгүй.", "The reference angle is right, but the sign condition fails in these quadrants.")),
                      (hp([b, at[qs[0]]]), "sign", (f"Жишиг өнцөг өөрөө нөхцөлийг хангахгүй: {QD[1]} мөчид бүх утга эерэг.", f"The reference angle itself does not fit: in quadrant {QD[1]} all values are positive.")),
                      (hp(ya), "arith", ("Жишиг өнцгийг $y$ тэнхлэгээс хэмжжээ.", "The reference angle was measured from the $y$-axis."))],
              (f"Нөхцөл {QD[qs[0]]} ба {QD[qs[1]]} мөчид биелнэ: {each[0]}, {each[1]}.", f"The condition holds in quadrants {QD[qs[0]]} and {QD[qs[1]]}: {each[0]}, {each[1]}."),
              ("Нөхцөл аль хоёр мөчид биелэх вэ?", "In what two quadrants does the condition hold?"), [f"{py}({S(z)}*pi) < 0" for z in v])


@E_.kind("find-the-mistake", 2, [("\\sin", Q(5, 3), 4, "\\frac{5\\pi}{3} - \\frac{3\\pi}{2}"), ("\\cos", Q(4, 3), 3, "\\frac{3\\pi}{2} - \\frac{4\\pi}{3}"), ("~", Q(2, 3), 2, "\\frac{2\\pi}{3} - \\frac{\\pi}{2}")])
def _(f, q, k, st):
    g = {"\\sin": sp.sin, "\\cos": sp.cos, "~": sp.tan}[f]
    v, bad = g(q * PI), sp.radsimp(-g(PI / 6))
    ref = {2: 1 - q, 3: q - 1, 4: 2 - q}[k]
    nm = {"\\sin": ("синус", "sine"), "\\cos": ("косинус", "cosine"), "~": ("тангенс", "tangent")}[f]
    a = pf(q)
    calc = {2: f"\\pi - {a}", 3: f"{a} - \\pi", 4: f"2\\pi - {a}"}[k] + f" = {pf(ref)}"
    res = f"${f}{a} = -{f}{pf(ref)} = {L(v)}$"
    return PT(f"Ганаа ${f}{a}$ утгыг ингэж олов: «Цэг {QD[k]} мөчид тул {nm[0]} сөрөг. Жишиг өнцөг ${st} = \\frac{{\\pi}}{{6}}$. Иймд утга нь ${L(bad)}$.» Нэг алхам нь буруу. Зөв утгыг олоорой.", f"Ganaa found the value of ${f}{a}$ like this: “The point is in quadrant {QD[k]}, so the {nm[1]} is negative. The reference angle is ${st} = \\frac{{\\pi}}{{6}}$. So the value is ${L(bad)}$.” One step is wrong. Find the correct value.",
              v, [(-v, "sign", ("Тэмдгийг Ганаа зөв тогтоосон.", "Ganaa found the right sign.")), (bad, "arith", ("Энэ нь Ганаагийн хариу. Жишиг өнцгийг нь шалгаарай.", "That is Ganaa's answer. Check the reference angle.")), (-bad, "arith", ("Ганаагийн тэмдэг зөв байсан. Засах ёстой нь жишиг өнцөг.", "Ganaa's sign was right. It is the reference angle that has to be corrected."))],
              (f"Жишиг өнцгийг $x$ тэнхлэгээс хэмжинэ: ${calc}$. Иймд {res}.", f"The reference angle is measured from the $x$-axis: ${calc}$. So {res}."),
              ("Ганаа жишиг өнцгийг аль тэнхлэгээс хэмжсэн бэ?", "From what axis did Ganaa measure the reference angle?"), [f"Eq(simplify({g.__name__}({S(q)}*pi) - ({v})), 0)", f"Eq(-{g.__name__}({S(ref)}*pi), {v})"])


@E_.kind("compare", 2, [((Q(6, 7), Q(9, 8), Q(4, 7)),), ((Q(6, 5), Q(8, 9), Q(9, 7)),), ((Q(5, 3), Q(11, 10), Q(13, 7)),)])
def _(qs):
    at = dict(zip("abc", qs))
    o = sorted(at, key=lambda k: math.tan(float(at[k]) * math.pi))

    def red(q):
        k = int(q * 2) + 1
        return ("" if k == 3 else "-") + "~" + pf({2: 1 - q, 3: q - 1, 4: 2 - q}[k])
    how = ", ".join(f"${k} = {red(q)}$" for k, q in at.items())
    c = [f"tan({S(at[z])}*pi)" for z in o]
    giv = ", ".join(f"${k} = ~{pf(q)}$" for k, q in at.items())
    return PT(f"{giv}. Тооны машингүйгээр жишиж, $a$, $b$, $c$-г $<$ тэмдгээр өсөх дарааллаар бичээрэй.", f"{giv}. Compare them without a calculator and write $a$, $b$, $c$ in increasing order with $<$ signs.",
              ch(o), orders(o, ("Утга бүрийн тэмдгийг тогтоож, жишиг өнцгүүдийг жишээрэй. Хоёр сөрөг тооноос модуль ихтэй нь бага.", "Find the sign of each value and compare the reference angles. Of two negative numbers, the one with the larger size is smaller.")),
              (f"{how}. Хурц өнцөг ихсэхэд тангенс нь ихэснэ. Иймд {ch(o)}.", f"{how}. The tangent of an acute angle grows with the angle. So {ch(o)}."),
              ("Тангенс бүрийг жишиг өнцгийн тангенсээр, тэмдэгтэй нь бичээрэй.", "Write each tangent as the tangent of its reference angle, with its sign."), [f"{c[0]} < {c[1]}", f"{c[1]} < {c[2]}"])


@E_.kind("multi-step", 2, [(Q(-3, 4), "\\sin\\theta > 0", "cos", (-4, 3, 5), 2), (Q(12, 5), "\\cos\\theta < 0", "sin", (-5, -12, 13), 3), (Q(-15, 8), "\\cos\\theta > 0", "sin", (8, -15, 17), 4)])
def _(t, c, f, p, q):
    x, y, r = p
    v, o = (Q(x, r), Q(y, r)) if f == "cos" else (Q(y, r), Q(x, r))
    g = "sin" if f == "cos" else "cos"
    d = f"\\sqrt{{{x*x} + {y*y}}} = {r}"
    return PT(f"$~\\theta = {rat(t)}$, ${c}$. $\\{f}\\theta$ утгыг бутархайгаар олоорой.", f"$~\\theta = {rat(t)}$, ${c}$. Find $\\{f}\\theta$ as a fraction.",
              v, [(-v, "sign"), (o, "swap-xy", (f"Энэ нь $\\{g}\\theta$.", f"That is $\\{g}\\theta$.")), (x if f == "cos" else y, "arith", ("Энэ нь нэгж тойргийн цэгийн координат биш. Эх хүртэлх зайд хуваах үлджээ.", "That is not a coordinate on the unit circle. It still has to be divided by the distance from the origin."))],
              (f"Нөхцөлүүд {QD[q]} мөчид биелнэ. Цацраг $({x},\\ {y})$ цэгийг дайрна, эх хүртэлх зай ${d}$. $\\{f}\\theta = {rat(v)}$.", f"The conditions hold in quadrant {QD[q]}. The ray passes through $({x},\\ {y})$, whose distance from the origin is ${d}$. $\\{f}\\theta = {rat(v)}$."),
              ("Мөчийг тогтоогоод цацраг дээрх бүхэл координаттай нэг цэг олоорой.", "Find the quadrant, then a point with whole coordinates on the ray."), [f"Eq(Rational({y},{x}), {S(t)})", f"Eq(({x})**2+({y})**2, {r}**2)", f"{'-' if '<' in c else ''}({y if 'sin' in c else x}) > 0"])


@E_.kind("explain", 3, [("\\sin\\theta < 0", "~\\theta > 0", 3, "\\frac{\\theta}{2}", 2), ("\\sin\\theta > 0", "\\cos\\theta < 0", 2, "\\frac{\\theta}{2}", 1), ("\\cos\\theta > 0", "~\\theta < 0", 4, "\\pi - \\theta", 3)])
def _(a, b, q, e, v):
    lo, hi = Q(q - 1, 2), Q(q, 2)
    half = "frac" in e
    A2, B2 = (lo / 2, hi / 2) if half else (1 - hi, 1 - lo)
    w = [(q, "not-asked", ("Энэ нь $\\theta$ өнцгийн мөч.", "That is the quadrant of $\\theta$."))]
    w += [(k, "arith", (f"${pf(lo)} < \\theta < {pf(hi)}$ тэнцэтгэл бишээс ${e}$ өнцгийн завсрыг гаргаарай.", f"From ${pf(lo)} < \\theta < {pf(hi)}$ work out the interval for ${e}$.")) for k in (1, 2, 3, 4) if k not in (q, v)]
    up = 2 if A2 < 0 else 0
    return PT(f"$0 < \\theta < 2\\pi$, ${a}$, ${b}$. ${e}$ өнцгийн цэг аль мөчид байх вэ? Мөчийн дугаарыг араб тоогоор бичээрэй.", f"$0 < \\theta < 2\\pi$, ${a}$, ${b}$. In what quadrant is the point of the angle ${e}$? Write its number as an ordinary digit.",
              v, w, (f"$\\theta$ өнцөг {QD[q]} мөчид: ${pf(lo)} < \\theta < {pf(hi)}$. Иймд ${pf(A2)} < {e} < {pf(B2)}$, энэ нь {QD[v]} мөч.", f"$\\theta$ is in quadrant {QD[q]}: ${pf(lo)} < \\theta < {pf(hi)}$. So ${pf(A2)} < {e} < {pf(B2)}$, which is in quadrant {QD[v]}."),
              ("Эхлээд $\\theta$ өнцгийн мөчийг олж, давхар тэнцэтгэл бишээр бичээрэй.", "First find the quadrant of $\\theta$ and write it as a double inequality."), [f"{S(A2 + up)} >= {S(Q(v-1, 2))}", f"{S(B2 + up)} <= {S(Q(v, 2))}"])


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Тойргийг тойрсон яг утгууд", "Exact values around the circle"),
          ("Тооны машингүйгээр яг утгыг бичээрэй. Язгуурыг хуваарьт бүү үлдээгээрэй.", "Give exact values without a calculator. Leave no root in a denominator."),
          ("$\\frac{\\pi}{6}$ ба $\\frac{\\pi}{4}$ өнцгийн үржвэр бүрийн яг утгыг олох, буцааж өнцгийг нь олох.", "Find exact values for all multiples of $\\frac{\\pi}{6}$ and $\\frac{\\pi}{4}$, and go back from values to angles."),
          ("Бүтэн эргэлтийг хасах, мөчөөр тэмдгийг, жишиг өнцгөөр хэмжээг олох, нэгтгэх. Тангенс нь $\\frac{y}{x}$.", "Take away whole turns, get the sign from the quadrant and the size from the reference angle, then combine. The tangent is $\\frac{y}{x}$."))


@FF.kind("figure", 1, [(12, 7), (8, 5), (12, 10)])
def _(n, k):
    q = Q(2 * k, n)
    c, s = co(q), si(q)
    fg = geo_fig({"O": (0, 0), **{str(i): on(4, 360 * i / n) for i in range(n)}}, [circle("O", 4), *[seg("O", str(i), dashed=True) for i in range(n)]], show=[str(i) for i in range(n)], height=210)
    st = lambda a, b: f"${pr(a, b)}$"
    bad = [(st(-c, -s), "sign", ("Энэ нь тойргийн эсрэг талын цэг.", "That is the point on the opposite side of the circle.")), (st(c, -s), "sign", ("Цагийн зүүний дагуу тоолжээ.", "It was counted clockwise.")), (st(s, c), "swap-xy"), (st(-c, s), "sign", ("Энэ цэг $y$ тэнхлэгийн нөгөө талд байна.", "This point is on the other side of the $y$-axis."))]
    u = pf(Q(2, n))
    return PT(f"Нэгж тойргийг ${n}$ тэнцүү нумд хуваажээ. Зурагт цэгүүдийг $(1,\\ 0)$ цэгээс эхлэн цагийн зүүний эсрэг $0$, $1$, $2$ гэх мэтээр дугаарлав. ${k}$ дугаартай цэгийн координатын яг утгыг бичээрэй.", f"The unit circle is cut into ${n}$ equal arcs. In the figure the points are numbered $0$, $1$, $2$ and so on, anticlockwise from $(1,\\ 0)$. Write the exact coordinates of the point with number ${k}$.",
              st(c, s), bad, (f"Нэг нумд ${u}$ радиан ногдоно. ${k}$ дугаартай цэгийн өнцөг ${k} \\cdot {u} = {pf(q)}$, координат нь ${pr(c, s)}$.", f"One arc is ${u}$ radians. The point with number ${k}$ has the angle ${k} \\cdot {u} = {pf(q)}$ and the coordinates ${pr(c, s)}$."),
              ("Хоёр хөрш цэгийн хоорондох төв өнцөг хэдэн радиан вэ?", "How many radians at the centre are there between two neighbouring points?"), [f"Eq(cos({S(q)}*pi), {c})", f"Eq(sin({S(q)}*pi), {s})"], fg)


@FF.kind("reverse", 1, [(Q(5, 6),), (Q(7, 4),), (Q(4, 3),)])
def _(q):
    c, s = co(q), si(q)
    k = int(q * 2) + 1
    b = {2: 1 - q, 3: q - 1, 4: 2 - q}[k]
    at = lambda z: {1: z, 2: 1 - z, 3: 1 + z, 4: 2 - z}
    bad = [] if b == Q(1, 4) else [(at(Q(1, 2) - b)[k] * PI, "special-swap", ("Мөч зөв, гэхдээ жишиг өнцгийн синус ба косинусыг сольжээ.", "The quadrant is right, but the sine and cosine of the reference angle are swapped."))]
    bad += [(at(b)[z] * PI, "sign", ("Жишиг өнцөг зөв, мөч нь буруу. Хоёр тэмдгийг хоёуланг нь хараарай.", "The reference angle is right, but the quadrant is wrong. Look at both signs.")) for z in (3, 2, 1, 4) if z != k]
    return PT(f"$0 \\le \\theta < 2\\pi$, $\\cos\\theta = {L(c)}$, $\\sin\\theta = {L(s)}$. $\\theta$ өнцгийг радианаар олоорой.", f"$0 \\le \\theta < 2\\pi$, $\\cos\\theta = {L(c)}$, $\\sin\\theta = {L(s)}$. Find $\\theta$ in radians.",
              q * PI, bad, (f"Тэмдгүүд {QD[k]} мөчийг заана. Жишиг өнцөг ${pf(b)}$. $\\theta = {pf(q)}$.", f"The signs give quadrant {QD[k]}. The reference angle is ${pf(b)}$. $\\theta = {pf(q)}$."),
              ("Тэмдгүүдээс мөчийг, хэмжээнээс жишиг өнцгийг олоорой.", "The signs give the quadrant and the sizes give the reference angle."), [f"Eq(cos({S(q)}*pi), {c})", f"Eq(sin({S(q)}*pi), {s})"])


@FF.kind("figure", 1, [("y", -r2 / 2, "−√2/2", (Q(5, 4), Q(7, 4)), (Q(3, 4), Q(5, 4))), ("x", HALF, "1/2", (Q(1, 3), Q(5, 3)), (Q(1, 6), Q(5, 6))), ("y", r3 / 2, "√3/2", (Q(1, 3), Q(2, 3)), (Q(1, 6), Q(11, 6)))])
def _(ax, k, tx, v, sw):
    K = 4 * float(k)
    pts = {"a": (-5.2, K), "b": (5.2, K), "n": (6.9, K)} if ax == "y" else {"a": (K, -5.2), "b": (K, 5.2), "n": (K + 1.5, 5.2)}
    fg = circ({"A": deg(v[0]), "B": deg(v[1])}, [seg("a", "b", color="blue"), note("n", f"{ax} = {tx}", color="blue")], show="AB", extra=pts, height=210)
    fn, ot = ("sin", "cos") if ax == "y" else ("cos", "sin")
    ref = pf(min(v[0] % 1, 1 - v[0] % 1))
    return PT(f"${ax} = {L(k)}$ шулуун нэгж тойргийг зурагт үзүүлснээр $A$ ба $B$ цэгт огтолно. $\\{fn}\\theta = {L(k)}$, $0 \\le \\theta < 2\\pi$ байх бүх $\\theta$ өнцгийг радианаар олоорой.", f"The line ${ax} = {L(k)}$ cuts the unit circle at $A$ and $B$, as in the figure. Find all angles $\\theta$ with $\\{fn}\\theta = {L(k)}$, $0 \\le \\theta < 2\\pi$, in radians.",
              hp(v), [(m(v[0] * PI), "one-of-two"), (hp(sorted((z + 1) % 2 for z in v)), "sign", ("Тэмдэг буруу. Эдгээр цэг тойргийн эсрэг талд байна.", "The sign is wrong. These points are on the opposite side of the circle.")), (hp(sw), "swap-xy", (f"Энэ хоёр өнцгийн $\\{ot}\\theta$ нь өгсөн тоотой тэнцүү, $\\{fn}\\theta$ нь биш.", f"For these two angles it is $\\{ot}\\theta$ that equals the given number, not $\\{fn}\\theta$."))],
              (f"Жишиг өнцөг ${ref}$. $A$ ба $B$ цэгийн өнцөг {hp(v)}.", f"The reference angle is ${ref}$. The angles of $A$ and $B$ are {hp(v)}."),
              ("$A$ ба $B$ аль мөчид байна, жишиг өнцөг нь хэд вэ?", "In what quadrants are $A$ and $B$, and what is the reference angle?"), [f"Eq({fn}({S(z)}*pi), {k})" for z in v] + [f"Eq({ot}({S(z)}*pi), {k})" for z in sw], fg)


@FF.kind("figure", 2, [(Q(1, 6), Q(1, 3)), (Q(0), Q(1, 4)), (Q(-1, 6), Q(1, 3))])
def _(a, b):
    ca, cb, sa, sb = co(a), co(b), si(a), si(b)
    v = sp.expand((ca + cb) * (sb - sa))
    A4 = [a % 2, b, 1 - b, 1 - a]
    fg = circ(dict(zip("ABCD", map(deg, A4))), [polygon("A", "B", "C", "D", color="accent")], show="ABCD")
    names = ", ".join(f"${pf(z)}$" for z in A4)
    calc = f"$AD = 2\\cos {pf(a % 2)} = {L(2*ca)}$, $BC = 2\\cos {pf(b)} = {L(2*cb)}$"
    hh = f"${L(sb)} - {neg(sa)} = {L(sb-sa)}$"
    ar = f"$S = \\frac{{1}}{{2}}\\left({L(2*ca)} + {L(2*cb)}\\right) \\cdot \\left({L(sb-sa)}\\right) = {L(v)}$"
    return PT(f"Нэгж тойрог дээр $A$, $B$, $C$, $D$ цэгүүдийн өнцөг харгалзан {names}. $ABCD$ трапецын талбайг олоорой.", f"On the unit circle the points $A$, $B$, $C$, $D$ have the angles {names}, in that order. Find the area of trapezoid $ABCD$.",
              v, [(sp.expand(2 * v), "forgot-half"), (sp.expand(v / 2), "arith", ("Суурийн уртад нэг оройн $x$ координатыг авчээ. Суурь түүнээс хоёр дахин урт.", "The $x$ coordinate of one corner was used as a base. The base is twice as long.")), (sp.expand(2 * (ca + cb)), "not-asked", ("Энэ нь хоёр суурийн нийлбэр.", "That is the sum of the two bases."))],
              (f"{calc}. Өндөр: {hh}. {ar}.", f"{calc}. Height: {hh}. {ar}."),
              ("Дөрвөн цэгийн координатыг бичээрэй. Трапец $y$ тэнхлэгийн хувьд тэгш хэмтэй.", "Write the coordinates of the four points. The trapezoid is symmetric about the $y$-axis."), [f"Eq(simplify((2*cos({S(a)}*pi)+2*cos({S(b)}*pi))*(sin({S(b)}*pi)-sin({S(a)}*pi))/2 - ({v})), 0)"], fg)


_TIMES = ("Хоёр утгыг нэмэхийн оронд үржүүлжээ.", "The two values were multiplied, not added.")
_BAT = ("Энэ нь Батын хариу. Өнцгүүдийг нэмж болохгүй.", "That is Bat's answer. The angles may not be added.")


@FF.kind("find-the-mistake", 2, [("sin", Q(1, 3), Q(1, 6), "\\frac{1 + \\sqrt{3}}{2}", [(r3 / 4, "arith", _TIMES), (1, "arith", _BAT), (r3, "special-swap", ("$\\sin\\frac{\\pi}{6}$ нь $\\frac{\\sqrt{3}}{2}$ биш, $\\frac{1}{2}$.", "$\\sin\\frac{\\pi}{6}$ is $\\frac{1}{2}$, not $\\frac{\\sqrt{3}}{2}$."))]),
                                 ("cos", Q(2, 3), Q(1, 3), "0", [(Q(-1, 4), "arith", _TIMES), (-1, "arith", _BAT), (1, "sign", ("$\\cos\\frac{2\\pi}{3}$ сөрөг.", "$\\cos\\frac{2\\pi}{3}$ is negative."))]),
                                 ("sin", Q(5, 6), Q(1, 6), "1", [(Q(1, 4), "arith", _TIMES), (0, "arith", _BAT), (HALF, "not-asked", ("Энэ нь зөвхөн нэг нэмэгдэхүүний утга.", "That is the value of one term only."))])])
def _(f, a, b, s, bad):
    g = {"sin": sp.sin, "cos": sp.cos}[f]
    x, y = g(a * PI), g(b * PI)
    e = f"\\{f}{pf(a)} + \\{f}{pf(b)}"
    calc = f"${e} = {L(x)} + {neg(y)} = {s}$"
    return PT(f"Бат ${e} = \\{f}{pf(a+b)} = {L(g((a+b)*PI))}$ гэж бичжээ. Энэ буруу. Нийлбэрийн зөв утгыг олоорой.", f"Bat wrote ${e} = \\{f}{pf(a+b)} = {L(g((a+b)*PI))}$. This is wrong. Find the correct value of the sum.",
              f"${s}$", bad, (f"Утга бүрийг тусад нь олно: {calc}.", f"Find each value on its own: {calc}."),
              ("Нэмэгдэхүүн бүрийн утгыг тусад нь олоорой.", "Find the value of each term on its own."), [f"Eq(simplify({f}({S(a)}*pi)+{f}({S(b)}*pi)-({x+y})), 0)", f"Ne({f}({S(a+b)}*pi), {x+y})"])


@FF.kind("multi-step", 2, [("\\sin\\left(\\frac{4\\pi}{3} \\cdot \\cos\\frac{\\pi}{3}\\right)", "\\cos\\frac{\\pi}{3} = \\frac{1}{2}", "\\sin\\frac{2\\pi}{3}", "sin(4*pi/3*cos(pi/3))", r3 / 2, [(-r3 / 2, "sign"), (HALF, "special-swap"), (-r3 / 4, "arith", ("Бүх үржвэр синусын дотор байна. $\\sin\\frac{4\\pi}{3}$ утгыг тусад нь авч болохгүй.", "The whole product is inside the sine. $\\sin\\frac{4\\pi}{3}$ may not be taken on its own."))]),
                             ("\\cos\\left(\\frac{5\\pi}{3} \\cdot \\sin\\frac{7\\pi}{6}\\right)", "\\sin\\frac{7\\pi}{6} = -\\frac{1}{2}", "\\cos\\left(-\\frac{5\\pi}{6}\\right)", "cos(5*pi/3*sin(7*pi/6))", -r3 / 2, [(r3 / 2, "sign"), (-HALF, "special-swap"), (Q(-1, 4), "arith", ("Бүх үржвэр косинусын дотор байна. $\\cos\\frac{5\\pi}{3}$ утгыг тусад нь авч болохгүй.", "The whole product is inside the cosine. $\\cos\\frac{5\\pi}{3}$ may not be taken on its own."))]),
                             ("~\\left(\\frac{\\pi}{2} \\cdot \\cos\\frac{2\\pi}{3}\\right)", "\\cos\\frac{2\\pi}{3} = -\\frac{1}{2}", "~\\left(-\\frac{\\pi}{4}\\right)", "tan(pi/2*cos(2*pi/3))", sp.Integer(-1), [(1, "sign", ("$\\cos\\frac{2\\pi}{3}$ сөрөг, тангенс сондгой функц.", "$\\cos\\frac{2\\pi}{3}$ is negative, and tangent is an odd function.")), (-r3, "arith", ("$\\frac{\\pi}{2} \\cdot \\frac{1}{2}$ нь $\\frac{\\pi}{3}$ биш, $\\frac{\\pi}{4}$.", "$\\frac{\\pi}{2} \\cdot \\frac{1}{2}$ is $\\frac{\\pi}{4}$, not $\\frac{\\pi}{3}$.")), (-r3 / 3, "arith", ("$\\frac{\\pi}{2} \\cdot \\frac{1}{2}$ нь $\\frac{\\pi}{6}$ биш, $\\frac{\\pi}{4}$.", "$\\frac{\\pi}{2} \\cdot \\frac{1}{2}$ is $\\frac{\\pi}{4}$, not $\\frac{\\pi}{6}$."))])])
def _(e, s1, s2, c, v, bad):
    return PT(f"${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$.", v, bad, (f"${s1}$. Иймд утга нь ${s2} = {L(v)}$.", f"${s1}$, so the value is ${s2} = {L(v)}$."),
              ("Хаалтын доторх утгыг эхлээд олоорой. Энэ нь шинэ өнцөг болно.", "Work out the inside of the brackets first. It is a new angle."), [f"Eq({c}, {v})"])


@FF.kind("reverse", 3, [("k\\sin\\frac{5\\pi}{6} + 3 = k~\\frac{3\\pi}{4}", "\\frac{k}{2} + 3 = -k", -2, "k*sin(5*pi/6)+3-k*tan(3*pi/4)", [(-6, "arith", ("Баруун талын гишүүнийг $0$ гэж авчээ.", "The term on the right side was taken as $0$.")), (6, "sign", ("$~\\frac{3\\pi}{4}$ эерэг биш, сөрөг.", "$~\\frac{3\\pi}{4}$ is negative, not positive.")), (2, "sign", ("$\\frac{3k}{2} = -3$. Тэмдгийг алджээ.", "$\\frac{3k}{2} = -3$. The sign was lost."))]),
                         ("k\\cos\\frac{5\\pi}{3} + k\\sin\\frac{3\\pi}{2} = 4", "\\frac{k}{2} - k = 4", -8, "k*cos(5*pi/3)+k*sin(3*pi/2)-4", [(8, "sign", ("$\\frac{k}{2} - k = -\\frac{k}{2}$. Тэмдгийг алджээ.", "$\\frac{k}{2} - k = -\\frac{k}{2}$. The sign was lost.")), (Q(8, 3), "sign", ("$\\sin\\frac{3\\pi}{2}$ нь $1$ биш, $-1$.", "$\\sin\\frac{3\\pi}{2}$ is $-1$, not $1$.")), (-2, "upside-down", ("$-\\frac{1}{2}$ тоонд хуваахын оронд үржүүлжээ.", "It was multiplied by $-\\frac{1}{2}$ in place of being divided."))]),
                         ("k~2\\frac{2\\pi}{3} + 12 = k\\cos\\pi", "3k + 12 = -k", -3, "k*tan(2*pi/3)**2+12-k*cos(pi)", [(-6, "sign", ("$\\cos\\pi$ нь $1$ биш, $-1$.", "$\\cos\\pi$ is $-1$, not $1$.")), (3, "sign", ("$4k = -12$. Тэмдгийг алджээ.", "$4k = -12$. The sign was lost.")), (6, "sign", ("Сөрөг тооны квадрат эерэг: $~2\\frac{2\\pi}{3} = 3$.", "The square of a negative number is positive: $~2\\frac{2\\pi}{3} = 3$."))])])
def _(e, s, v, c, bad):
    return PT(f"${e}$ бол $k$ тоог олоорой.", f"Find $k$ if ${e}$.", v, bad, (f"Утгуудыг орлуулбал ${s}$. Эндээс $k = {v}$.", f"Putting in the values gives ${s}$, so $k = {v}$."),
              ("Тригонометрийн утга бүрийг тоогоор солиод шугаман тэгшитгэл гаргаарай.", "Replace every trigonometric value by a number to get a linear equation."), [f"Eq(simplify(({c}).subs(k, {v})), 0)"])


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Тэгш хэм ба давтагдах цэгүүд", "Symmetry and repeating points"),
         ("Бодохын өмнө цэгүүдийг тойрог дээр тэмдэглээд тэгш хэмийг нь хараарай.", "Before calculating, mark the points on the circle and look for symmetry."),
         ("Тэгш хэм, бүтэн эргэлт, тэгш ба сондгой чанарыг хэрэглэх.", "Use symmetry, whole turns, and the even and odd rules."),
         ("$\\cos(-\\theta) = \\cos\\theta$, $\\sin(-\\theta) = -\\sin\\theta$. Бүтэн эргэлт буюу $2\\pi$ нэмэх, хасахад цэг өөрчлөгдөхгүй.", "$\\cos(-\\theta) = \\cos\\theta$, $\\sin(-\\theta) = -\\sin\\theta$. Adding or taking away a whole turn of $2\\pi$ does not change the point."))
_BOTH = ("Жишиг өнцөг ч, тэмдэг ч буруу байна.", "Both the reference angle and the sign are wrong.")
_R36 = ("Жишиг өнцөг нь $\\frac{\\pi}{6}$ биш, $\\frac{\\pi}{3}$.", "The reference angle is $\\frac{\\pi}{3}$, not $\\frac{\\pi}{6}$.")
_R4 = ("Жишиг өнцөг нь $\\frac{\\pi}{4}$. Өөр онцгой өнцгийн утга авчээ.", "The reference angle is $\\frac{\\pi}{4}$. The value of another special angle was used.")


@G.kind("find-the-mistake", 1, [("\\cos", Q(2, 3), [(-r3 / 2, "special-swap", _R36), (r3 / 2, "special-swap", _BOTH)]), ("\\sin", Q(5, 4), [(HALF, "special-swap", _R4), (r3 / 2, "special-swap", _R4)]), ("~", Q(2, 3), [(r3 / 3, "special-swap", _R36), (-r3 / 3, "special-swap", _BOTH)])])
def _(f, q, bad):
    g = {"\\sin": sp.sin, "\\cos": sp.cos, "~": sp.tan}[f]
    even = f == "\\cos"
    v = g(q * PI) if even else -g(q * PI)
    a = pf(q)
    claim = f"-{f}{a}" if even else f"{f}{a}"
    rule = {"\\cos": ("Косинус тэгш функц", "Cosine is even"), "\\sin": ("Синус сондгой функц", "Sine is odd"), "~": ("Тангенс сондгой функц", "Tangent is odd")}[f]
    how = f"${f}\\left(-{a}\\right) = {'' if even else '-'}{f}{a} = {L(v)}$"
    return PT(f"Сараа ${f}\\left(-{a}\\right) = {claim} = {L(-v)}$ гэж бичив. Алдааг нь засаж, зөв утгыг олоорой.", f"Saraa wrote ${f}\\left(-{a}\\right) = {claim} = {L(-v)}$. Correct the mistake and find the right value.",
              v, [(-v, "sign", ("Энэ нь Сараагийн хариу. Хасах тэмдгийг яаж авч үзсэнийг нь шалгаарай.", "That is Saraa's answer. Check what she did with the minus sign.")), *bad],
              (f"{rule[0]}: {how}.", f"{rule[1]}: {how}."), ("$\\theta$ ба $-\\theta$ өнцгийн цэгүүд $x$ тэнхлэгийн хувьд тэгш хэмтэй. Аль координат нь тэмдгээ солих вэ?", "The points of $\\theta$ and $-\\theta$ are mirror images in the $x$-axis. What coordinate changes its sign?"), [f"Eq({g.__name__}(-{S(q)}*pi), {v})"])


@G.kind("figure", 1, [("$y = x$ шулууны", "the line $y = x$", 45, "\\frac{\\pi}{2} - \\theta", ("sin(x)", "cos(x)")), ("$y = -x$ шулууны", "the line $y = -x$", 135, "\\frac{3\\pi}{2} - \\theta", ("-sin(x)", "-cos(x)")), ("$y$ тэнхлэгийн", "the $y$-axis", 90, "\\pi - \\theta", ("-cos(x)", "sin(x)"))])
def _(mn, en, ln, v, xy):
    t, tot = 28, 2 * ln
    fg = circ({"P": t, "Q": tot - t, "a": ln, "b": ln + 180}, [*([seg("a", "b", dashed=True, color="blue")] if ln != 90 else []), seg("O", "P"), seg("O", "Q"), seg("P", "Q", dashed=True, color="accent"), arc("O", 1.1, 0, t), note("n", "θ")], show="PQ", extra={"n": on(1.75, t / 2)}, height=210)
    f1 = lambda a, b: (f"Энэ нь {a} хувьд тэгш хэмтэй цэгийн өнцөг.", f"That is the angle of the mirror image in {b}.")
    fb = {"\\pi + \\theta": ("Энэ нь тойргийн эсрэг талын цэгийн өнцөг.", "That is the angle of the point on the opposite side of the circle."), "2\\pi - \\theta": f1("$x$ тэнхлэгийн", "the $x$-axis"), "\\frac{\\pi}{2} - \\theta": f1("$y = x$ шулууны", "the line $y = x$"), "\\pi - \\theta": f1("$y$ тэнхлэгийн", "the $y$-axis")}
    ax = pf(Q(ln, 180))
    return PT(f"$P$ нь хурц $\\theta$ өнцгийн цэг. Зурагт $Q$ цэг $P$ цэгтэй {mn} хувьд тэгш хэмтэй. $Q$ цэгийн өнцгийг $\\theta$ үсгээр илэрхийлээрэй. Хариу $0$ ба $2\\pi$ хоёрын хооронд байна.", f"$P$ is the point of an acute angle $\\theta$. In the figure $Q$ is the mirror image of $P$ in {en}. Write the angle of $Q$ in terms of $\\theta$. The answer lies between $0$ and $2\\pi$.",
              f"${v}$", [(f"${k}$", "arith", z) for k, z in fb.items() if k != v],
              (f"Тэгш хэмийн тэнхлэг ${ax}$ өнцөгт байна. Энэ нь $P$ ба $Q$ цэгийн өнцгийн дундаж. Иймд $Q$ цэгийн өнцөг $2 \\cdot {ax} - \\theta = {v}$.", f"The mirror line is at the angle ${ax}$, which is the average of the angles of $P$ and $Q$. So the angle of $Q$ is $2 \\cdot {ax} - \\theta = {v}$."),
              ("Тэгш хэмийн тэнхлэг хоёр радиусын хоорондох өнцгийг таллан хуваана.", "The mirror line cuts the angle between the two radii in half."), [f"Eq(simplify(cos(Rational({tot},180)*pi - x) - ({xy[0]})), 0)", f"Eq(simplify(sin(Rational({tot},180)*pi - x) - ({xy[1]})), 0)"], fg)


@G.kind("reverse", 2, [("cos", Q(11, 9)), ("sin", Q(8, 7)), ("tan", Q(5, 11))])
def _(f, q):
    v = {"cos": 2 - q, "sin": (1 - q) % 2, "tan": (q + 1) % 2}[f]
    fn = "~" if f == "tan" else f"\\{f}"
    o = [((q + 1) % 2, ("Энэ нь тойргийн эсрэг талын цэг. Тэнд синус ба косинусын тэмдэг өөрчлөгдөнө.", "That is the opposite point. There the sine and the cosine change sign.")), (2 - q, ("Энэ нь $x$ тэнхлэгийн хувьд тэгш хэмтэй цэг. Тэнд синус ба тангенсийн тэмдэг өөрчлөгдөнө.", "That is the mirror image in the $x$-axis. There the sine and the tangent change sign.")), ((1 - q) % 2, ("Энэ нь $y$ тэнхлэгийн хувьд тэгш хэмтэй цэг. Тэнд косинус ба тангенсийн тэмдэг өөрчлөгдөнө.", "That is the mirror image in the $y$-axis. There the cosine and the tangent change sign.")), ((Q(1, 2) - q) % 2, ("Энэ нь $y = x$ шулууны хувьд тэгш хэмтэй цэг. Тэнд синус ба косинусын байр солигдоно.", "That is the mirror image in the line $y = x$. There sine and cosine change places."))]
    how = {"cos": ("Косинус нь тэнцүү цэгүүд $x$ тэнхлэгийн хувьд тэгш хэмтэй", "Points with equal cosines are mirror images in the $x$-axis", f"2\\pi - {pf(q)} = {pf(v)}"), "sin": ("Синус нь тэнцүү цэгүүд $y$ тэнхлэгийн хувьд тэгш хэмтэй", "Points with equal sines are mirror images in the $y$-axis", f"\\pi - {pf(q)} + 2\\pi = {pf(v)}"), "tan": ("Тангенс нь тэнцүү цэгүүд нэг диаметрийн хоёр үзүүр", "Points with equal tangents are the two ends of a diameter", f"{pf(q)} + \\pi = {pf(v)}")}[f]
    return PT(f"$0 \\le \\theta < 2\\pi$, $\\theta \\ne {pf(q)}$, ${fn}\\theta = {fn}{pf(q)}$. $\\theta$ өнцгийг радианаар олоорой.", f"$0 \\le \\theta < 2\\pi$, $\\theta \\ne {pf(q)}$, ${fn}\\theta = {fn}{pf(q)}$. Find $\\theta$ in radians.",
              v * PI, [(z * PI, "arith", fb) for z, fb in o if z != v], (f"{how[0]}: ${how[2]}$.", f"{how[1]}: ${how[2]}$."), ("Цэгийг тойрог дээр тэмдэглээд ижил утгатай нөгөө цэгийг олоорой.", "Mark the point on the circle and find the other point with the same value."), [f"Abs({f}({S(v)}*pi) - {f}({S(q)}*pi)) < 1/10**12", f"Ne({S(v)}, {S(q)})"])


@G.kind("explain", 2, [("\\cos\\theta \\cdot \\cos(-\\theta) \\ge 0", 0, ("$\\cos(-\\theta) = \\cos\\theta$ тул үржвэр нь $\\cos^2\\theta$, энэ нь хэзээ ч сөрөг биш.", "$\\cos(-\\theta) = \\cos\\theta$, so the product is $\\cos^2\\theta$, which is never negative."), "cos(1)*cos(-1) >= 0"),
                      ("\\cos(-\\theta) = -\\cos\\theta", 1, ("$\\cos(-\\theta) = \\cos\\theta$ тул тэнцэтгэл зөвхөн $\\cos\\theta = 0$ үед биелнэ. $\\theta = \\frac{\\pi}{2}$ үед биелж, $\\theta = 0$ үед биелэхгүй.", "$\\cos(-\\theta) = \\cos\\theta$, so it holds only when $\\cos\\theta = 0$. It is true for $\\theta = \\frac{\\pi}{2}$ but not for $\\theta = 0$."), "Eq(cos(-pi/2), -cos(pi/2)) & Ne(cos(0), -cos(0))"),
                      ("\\sin\\theta \\cdot \\sin(-\\theta) > 0", 2, ("$\\sin(-\\theta) = -\\sin\\theta$ тул үржвэр нь $-\\sin^2\\theta$, энэ нь хэзээ ч эерэг биш.", "$\\sin(-\\theta) = -\\sin\\theta$, so the product is $-\\sin^2\\theta$, which is never positive."), "sin(1)*sin(-1) < 0")])
def _(e, i, how, c):
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    fb = [("Энэ нь биелэхгүй өнцөг бий. $\\theta = 0$ үед шалгаарай.", "There are angles for which it fails. Test $\\theta = 0$."), ("Хэдхэн өнцөг шалгаад дүгнэжээ. Тэгш, сондгой чанарыг хэрэглэвэл бүх өнцгийг нэг дор шалгана.", "That was decided from a few angles. The even and odd rules settle all angles at once."), ("Энэ нь биелэх өнцөг бий. $\\theta = \\frac{\\pi}{2}$ үед шалгаарай.", "There are angles for which it holds. Test $\\theta = \\frac{\\pi}{2}$.")]
    return PT(f"$\\theta$ нь дурын өнцөг. ${e}$ гэсэн дүгнэлт хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"$\\theta$ is any angle. Is the claim ${e}$ always, sometimes or never true? Write one of the three words.",
              w[i], [(w[k], "test-it", fb[k]) for k in (0, 1, 2) if k != i] + [(("зөвхөн хурц өнцөгт", "only for acute angles"), "test-it", ("Хурц биш өнцгөөр ч шалгаарай.", "Test angles that are not acute as well.") if i < 2 else ("Энэ нь хурц өнцөгт ч биелэхгүй. $\\theta = \\frac{\\pi}{6}$ үед шалгаарай.", "It fails for acute angles too. Test $\\theta = \\frac{\\pi}{6}$."))],
              how, ("Хаалтын доторх хасах тэмдгийг тэгш, сондгой чанараар арилгаарай.", "Remove the minus sign in the brackets with the even and odd rules."), [c])


@G.kind("multi-step", 2, [(Q(3, 4), 50), (Q(2, 3), 100), (Q(5, 6), 31)])
def _(q, n):
    t = q * n
    e = t % 2
    c, s = co(e), si(e)
    k = int(t / 2)
    st = lambda a, b: f"${pr(a, b)}$"
    bad = [(st(-c, -s), "sign", ("Хагас эргэлт илүү эсвэл дутуу хасжээ. Зөвхөн бүтэн эргэлтийг хасна.", "Half a turn too many or too few was taken away. Only whole turns may be removed.")), (st(co(q), si(q)), "arith", ("Энэ нь эхний үсрэлтийн дараах цэг.", "That is the point after the first jump.")), (st(c, -s), "sign", ("Цагийн зүүний дагуу эргүүлжээ.", "It was turned clockwise.")), (st(s, c), "swap-xy")]
    bad = [b for b in bad if b[0] != st(c, s)]
    return PT(f"Цэг нэгж тойргийн $(1,\\ 0)$ цэгээс эхэлж, үсрэлт бүрд цагийн зүүний эсрэг ${pf(q)}$ радиан эргэнэ. ${n}$ үсрэлтийн дараа цэгийн координат ямар байх вэ?", f"A point starts at $(1,\\ 0)$ on the unit circle. With every jump it turns anticlockwise through ${pf(q)}$ radians. What are its coordinates after ${n}$ jumps?",
              st(c, s), bad, (f"Нийт ${n} \\cdot {pf(q)} = {pf(t)}$ радиан. ${k}$ бүтэн эргэлт хасвал ${pf(t)} - {2*k}\\pi = {pf(e)}$. Энэ өнцгийн цэг ${pr(c, s)}$.", f"Altogether ${n} \\cdot {pf(q)} = {pf(t)}$ radians. Taking away ${k}$ whole turns gives ${pf(t)} - {2*k}\\pi = {pf(e)}$. The point of this angle is ${pr(c, s)}$."),
              ("Нийт өнцгийг олоод бүтэн эргэлтүүдийг хасаарай.", "Find the total angle and take away the whole turns."), [f"Eq(cos({n}*{S(q)}*pi), {c})", f"Eq(sin({n}*{S(q)}*pi), {s})"])


@G.kind("figure", 3, [(Q(3, 4),), (Q(5, 6),), (Q(3, 5),)])
def _(q):
    n = next(k for k in range(1, 100) if (k * q) % 2 == 0)
    turns = int(n * q / 2)
    fg = geo_fig({"O": (0, 0), **{"ABCD"[i]: on(4, deg(q) * i) for i in range(4)}}, [circle("O", 4), *[seg(*"ABCD"[i:i + 2], color="accent") for i in range(3)]], show="ABCD", height=200)
    return PT(f"Цэг тойргийн $A$ цэгээс эхэлж, үсрэлт бүрд цагийн зүүний эсрэг ${pf(q)}$ радиан эргэнэ. Зурагт эхний гурван үсрэлтийг үзүүлэв. Хэдэн үсрэлтийн дараа цэг $A$ дээр анх удаа буцаж ирэх вэ?", f"A point starts at $A$ on a circle. With every jump it turns anticlockwise through ${pf(q)}$ radians. The figure shows the first three jumps. After how many jumps does the point first come back to $A$?",
              n, [(turns, "not-asked", ("Энэ нь тойргийг тойрсон бүтэн эргэлтийн тоо.", "That is the number of full turns round the circle.")), (q.q, "arith", ("Энэ үед нийт өнцөг бүтэн эргэлтүүд ба хагас эргэлт болно. Цэг эсрэг талд нь байна.", "Then the total angle is some full turns and a half turn, and the point is on the opposite side.")), (2 * n, "arith", ("Энэ үед цэг хоёр дахь удаагаа буцаж ирнэ.", "Then the point comes back for the second time."))],
              (f"$k$ үсрэлтийн дараах өнцөг $k \\cdot {pf(q)}$. Энэ нь бүтэн эргэлтүүд болох хамгийн бага $k$ нь ${n}$: ${n} \\cdot {pf(q)} = {2*turns}\\pi$, өөрөөр хэлбэл ${turns}$ бүтэн эргэлт.", f"After $k$ jumps the angle is $k \\cdot {pf(q)}$. The smallest $k$ that gives whole turns is ${n}$: ${n} \\cdot {pf(q)} = {2*turns}\\pi$, which is ${turns}$ whole turns."),
              ("Буцаж ирэхэд нийт өнцөг $2\\pi$, $4\\pi$, $6\\pi$ гэх мэт байх ёстой.", "To come back, the total angle must be $2\\pi$, $4\\pi$, $6\\pi$ and so on."), [f"Eq(Mod({n}*{S(q)}, 2), 0)"] + [f"Ne(Mod({k}*{S(q)}, 2), 0)" for k in range(1, n)], fg)


@G.kind("compare", 3, [(7, 1, 6, 0), (9, 1, 9, -1), (6, 0, 12, 1)])
def _(n, a, b, v):
    t = lambda k: "\\cos 0" if k == 0 else f"\\cos {pf(Q(k, n))}"
    e = f"{t(a)} + {t(a+1)} + {t(a+2)} + \\ldots + {t(b)}"
    how = {0: ("$\\cos(\\pi - x) = -\\cos x$ тул эхний ба сүүлийн гишүүн, хоёр дахь ба сүүлээсээ хоёр дахь гишүүн гэх мэт хос бүрийн нийлбэр $0$. Нийлбэр $0$.", "$\\cos(\\pi - x) = -\\cos x$, so the first and the last terms, the second and the second to last, and so on, add up to $0$. The sum is $0$."),
           -1: ("$\\cos(\\pi - x) = -\\cos x$ тул сүүлийнхээс бусад гишүүд хосоороо $0$ болно. Зөвхөн $\\cos\\pi = -1$ үлдэнэ.", "$\\cos(\\pi - x) = -\\cos x$, so all terms except the last one cancel in pairs. Only $\\cos\\pi = -1$ is left."),
           1: ("Эхний $12$ гишүүн тойргийг тэнцүү хуваасан $12$ цэгийн $x$ координат. Эсрэг талын хоёр цэгийнх нь нийлээд $0$. Зөвхөн $\\cos 2\\pi = 1$ үлдэнэ.", "The first $12$ terms are the $x$ coordinates of $12$ equally spaced points. Those of opposite points add up to $0$. Only $\\cos 2\\pi = 1$ is left.")}[v]
    pos = ("Хосоороо $0$ болох гишүүдийг дахин хараарай. $1$ үлдэхгүй.", "Look again at the terms that cancel in pairs. No $1$ is left over.")
    mns = ("Хосоороо $0$ болох гишүүдийг дахин хараарай. $-1$ үлдэхгүй.", "Look again at the terms that cancel in pairs. No $-1$ is left over.")
    bad = [(z, "arith", fb) for z, fb in [(1, pos), (0, ("Нэг гишүүн хосгүй үлдэнэ.", "One term is left without a partner.")), (-1, mns), (b - a + 1, ("Энэ нь гишүүдийн тоо.", "That is the number of terms."))] if z != v]
    d = pf(Q(1, n))
    return PT(f"${e}$ нийлбэрийг олоорой. Өнцөг бүр өмнөхөөсөө ${d}$ радианаар их.", f"Find the sum ${e}$. Each angle is ${d}$ radians larger than the one before it.",
              v, bad, how, ("Гишүүн бүр нэгж тойргийн цэгийн $x$ координат. Ямар хоёр цэгийн $x$ координатын нийлбэр $0$ байх вэ?", "Each term is the $x$ coordinate of a point on the unit circle. What two points have $x$ coordinates that add up to $0$?"), [f"Abs({'+'.join(f'cos({k}*pi/{n})' for k in range(a, b+1))} - ({v})) < 1/10**12"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Эхлээд өнцгийг радианаар олоод дараа нь координат, нум эсвэл талбай руу шилжээрэй. Яг утгаар хариулна.", "Find the angle in radians first, then go on to coordinates, arcs or areas. Give exact answers."),
         ("Нумын урт, секторын талбай, яг утгыг нэг бодлогод хослуулах.", "Combine arc length, sector area and exact values in one problem."),
         ("$r$ радиустай, $O(0,\\ 0)$ төвтэй тойргийн $\\theta$ өнцгийн цэг $(r\\cos\\theta,\\ r\\sin\\theta)$. Нум $r\\theta$, сектор $\\frac{1}{2}r^2\\theta$.", "On a circle with radius $r$ and centre $O(0,\\ 0)$ the point of the angle $\\theta$ is $(r\\cos\\theta,\\ r\\sin\\theta)$. The arc is $r\\theta$ and the sector $\\frac{1}{2}r^2\\theta$."))


@H.kind("figure", 2, [(6, 2), (4, 1), (12, 2)])
def _(l, s):
    q = Q(s, l)
    c = co(q)
    v = l - l * c
    k = 5.0
    B_ = on(k, -90 + deg(q))
    fg = both(lambda i: geo_fig({"O": (0, 0), "A": (0, -k), "B": B_, "f": (B_[0], -k), "h": (-1.2, 0), "j": (1.2, 0)},
                                [seg("h", "j"), seg("O", "A", f"{l} {MT[i]}", dashed=True), seg("O", "B"), arc("O", k, -90, -90 + deg(q), color="accent"), seg("A", "f", dashed=True), seg("B", "f", color="blue")], show="OAB", height=230))
    t = L(s * PI)
    dif = L(v) if not v.is_Rational else f"{l} - {L(l*c)} = {L(v)}"
    return PT(f"${l}$ м урт дүүжин босоо байрлалаас зурагт үзүүлснээр хазайв. Үзүүр нь $AB$ нумаар ${t}$ м явсан. $B$ цэг $A$ цэгээс хэдэн м дээр байх вэ?", f"A pendulum ${l}$ m long swings away from its vertical position as in the figure. Its end moves ${t}$ m along the arc $AB$. How many metres higher than $A$ is $B$?",
              v, [(l * c, "not-asked", ("Энэ нь $B$ цэг $O$ цэгээс хэдэн м доор байгааг заана.", "That is how many metres $B$ is below $O$.")), (sp.expand(l - l * si(q)), "swap-xy", ("Босоо зайд синус биш, косинус орно.", "The vertical distance needs the cosine, not the sine.")), (s * PI, "not-asked", ("Энэ нь туулсан нумын урт, өндрийн зөрүү биш.", "That is the length of the arc, not the difference in height.")), (l, "arith", ("Ингэвэл $B$ цэг $O$ цэгтэй нэг түвшинд байх болно.", "Then $B$ would be level with $O$."))],
              (f"$\\theta = {t} \\div {l} = {pf(q)}$. $B$ цэг $O$ цэгээс ${l}\\cos {pf(q)} = {L(l*c)}$ м доор байна. Өндрийн зөрүү ${dif}$ м.", f"$\\theta = {t} \\div {l} = {pf(q)}$. $B$ is ${l}\\cos {pf(q)} = {L(l*c)}$ m below $O$. The difference in height is ${dif}$ m."),
              ("Нумын уртыг ашиглан хазайлтын өнцгийг олоорой. $B$ цэг $O$ цэгээс хэдэн м доор байна вэ?", "Find the angle of the swing from the arc length. How far below $O$ is $B$?"), [f"Eq(simplify({l} - {l}*cos({s}*pi/{l}) - ({v})), 0)"], fg)


@H.kind("figure", 2, [(30, 20), (40, 30), (30, 35)])
def _(r, d):
    q = Q(d, r)
    c = co(q)
    v = sp.expand(r - r * c)
    k = 2.6
    g = deg(q) * math.pi / 180 * k
    fg = geo_fig({"O": (0, 0), "A": (0, -k), "C": (g, 0), "B": on(k, -90 - deg(q), (g, 0)), "l": (-3, -k), "r": (g + 3.2, -k)}, [seg("l", "r"), circle("O", k, dashed=True), circle("C", k), seg("O", "A", dashed=True), seg("C", "B", color="accent")], show="AB", height=170)
    return PT(f"${r}$ см радиустай дугуй баруун тийш гулсахгүйгээр ${d}\\pi$ см өнхрөв. Дугуйн захын нэг цэг эхэндээ газарт $A$ байрлалд байсан, одоо $B$ байрлалд байна. $B$ цэг газраас хэдэн см өндөрт байх вэ?", f"A wheel of radius ${r}$ cm rolls ${d}\\pi$ cm to the right without slipping. A point of its rim was on the ground at $A$ and is now at $B$. How many centimetres above the ground is $B$?",
              v, [(sp.expand(r + r * c), "sign", ("Цэг доод байрлалаас эхэлсэн тул $\\cos\\theta$ агуулсан гишүүнийг нэмэхгүй, хасна.", "The point starts at the bottom, so the term with $\\cos\\theta$ is subtracted, not added.")), (abs(r * c), "not-asked", ("Энэ нь зөвхөн $B$ цэг ба төвийн өндрийн зөрүү.", "That is only the difference in height between $B$ and the centre.")), (sp.expand(r - r * si(q)), "swap-xy", ("Босоо зайд синус биш, косинус орно.", "The vertical distance needs the cosine, not the sine.")), (2 * r, "arith", ("Энэ нь дугуйн хамгийн дээд цэгийн өндөр.", "That is the height of the highest point of the wheel."))],
              (f"Эргэсэн өнцөг $\\theta = {d}\\pi \\div {r} = {pf(q)}$. Төв ${r}$ см өндөрт, цэг доод байрлалаас $\\theta$ өнцгөөр эргэсэн тул өндөр ${r} - {r}\\cos {pf(q)} = {L(v)}$ см.", f"The angle turned is $\\theta = {d}\\pi \\div {r} = {pf(q)}$. The centre is ${r}$ cm high and the point has turned through $\\theta$ from the bottom, so its height is ${r} - {r}\\cos {pf(q)} = {L(v)}$ cm."),
              ("Гулсахгүй өнхрөхөд туулсан зай нь эргэсэн нумын урттай тэнцүү.", "When a wheel rolls without slipping, the distance equals the arc it has turned."), [f"Eq(simplify({r} - {r}*cos({d}*pi/{r}) - ({v})), 0)"], fg)


@H.kind("figure", 2, [(4, Q(2, 3), 2, Q(1, 6)), (6, Q(1, 6), 4, Q(2, 3)), (4, Q(1, 3), 2, Q(11, 6))])
def _(a, p, b, q):
    x1, y1, x2, y2 = a * co(p), a * si(p), b * co(q), b * si(q)
    x, y = x1 + x2, y1 + y2
    A_, B_ = (float(x1), float(y1)), (float(x), float(y))
    lo, hi = min(-1.2, A_[0], B_[0]) - .4, max(1.6, A_[0], B_[0]) + 1.2
    fg = geo_fig({"O": (0, 0), "l": (lo, 0), "r": (hi, 0), "u": (0, max(A_[1], B_[1]) + .6), "d": (0, -.5), "A": A_, "B": B_},
                 [{"kind": "ray", "from": "l", "to": "r"}, {"kind": "ray", "from": "d", "to": "u"}, seg("O", "A", str(a), color="accent"), seg("A", "B", str(b), color="accent")], show="OAB", height=210)
    mv = f"${b}\\cos {pf(q)} = {L(x2)}$", f"${b}\\sin {pf(q)} = {L(y2)}$"
    return PT(f"Роботын гар $OA = {a}$, $AB = {b}$ хоёр хэсэгтэй, $O$ нь координатын эх. $x$ тэнхлэгийн эерэг чиглэлээс цагийн зүүний эсрэг хэмжихэд $OA$ цацраг ${pf(p)}$ радиан, $AB$ цацраг ${pf(q)}$ радиан өнцөгтэй. $B$ цэгийн координатыг олоорой.", f"A robot arm has two parts, $OA = {a}$ and $AB = {b}$, and $O$ is the origin. Measured anticlockwise from the positive direction of the $x$-axis, the ray $OA$ is at ${pf(p)}$ radians and the ray $AB$ at ${pf(q)}$ radians. Find the coordinates of $B$.",
              f"${pr(x, y)}$", [(f"${pr(x1, y1)}$", "not-asked", ("Энэ нь $A$ цэг. $AB$ хэсгийг нэмээгүй байна.", "That is the point $A$. The part $AB$ was not added.")), (f"${pr(y, x)}$", "swap-xy"), (f"${pr(x1 - x2, y1 - y2)}$", "sign", ("Хоёр дахь хэсгийг хасжээ. $A$ цэгээс цааш нэмнэ.", "The second part was subtracted. It has to be added on from $A$."))],
              (f"$A{pr(x1, y1)}$. $A$ цэгээс $B$ хүртэл $x$ координатад {mv[0]}, $y$ координатад {mv[1]} нэмнэ. $B{pr(x, y)}$.", f"$A{pr(x1, y1)}$. From $A$ to $B$, add {mv[0]} to the $x$ coordinate and {mv[1]} to the $y$ coordinate. $B{pr(x, y)}$."),
              ("Эхлээд $A$ цэгийн координатыг, дараа нь $A$ цэгээс $B$ хүртэлх шилжилтийг олоорой.", "First find the coordinates of $A$, then the move from $A$ to $B$."), [f"Eq(simplify({a}*cos({S(p)}*pi)+{b}*cos({S(q)}*pi)-({x})), 0)", f"Eq(simplify({a}*sin({S(p)}*pi)+{b}*sin({S(q)}*pi)-({y})), 0)"], fg)


@H.kind("modelling", 2, [(Q(1, 3), Q(1, 4)), (Q(1, 4), Q(1, 2)), (Q(1, 6), Q(1, 3))])
def _(f, l):
    r = 6400 * co(f)
    v = r * l * PI
    a = deg(f)
    P_ = on(4, a)
    third = ((6400 * si(f) * l * PI, "swap-xy", ("$CP$ радиусыг олоход синус биш, косинус орно.", "The radius $CP$ needs the cosine, not the sine.")) if f != Q(1, 4)
             else (6400 * f * PI, "arith", ("Энэ нь экватораас $P$ цэг хүртэлх уртрагийн шугамын нум.", "That is the arc of the meridian from the equator to $P$.")))
    fg = geo_fig({"O": (0, 0), "P": P_, "C": (0, P_[1]), "N": (0, 4), "S": (0, -4), "E": (4, 0)}, [circle("O", 4), seg("S", "N", dashed=True), seg("O", "E"), seg("O", "P"), arc("C", P_[0], 180, 360, ry=.5), arc("C", P_[0], 0, 180, ry=.5, dashed=True), seg("C", "P", color="accent"), ang("O", "E", "P", plain(f))], show="OPCN", height=230)
    return PT(f"Дэлхийг $6400$ км радиустай бөмбөрцөг гэж үзье. Зурагт $P$ цэгийн өргөрөг ${pf(f)}$ радиан, $C$ нь энэ өргөргийн тойргийн төв. Онгоц $P$ цэгээс энэ тойргийн дагуу яг зүүн тийш нисэж, уртраг нь ${pf(l)}$ радианаар өөрчлөгдөв. Гадаргуу дээрх зам хэдэн км вэ?", f"Take the Earth as a ball of radius $6400$ km. In the figure $P$ is at latitude ${pf(f)}$ radians and $C$ is the centre of the circle of that latitude. A plane flies from $P$ due east along this circle and its longitude changes by ${pf(l)}$ radians. How many kilometres is that along the surface?",
              v, [(6400 * l * PI, "arith", ("Өргөргийн тойргийн радиус $6400$ км биш, $CP$.", "The radius of the circle of latitude is $CP$, not $6400$ km.")), (r, "not-asked", ("Энэ нь $CP$ радиус.", "That is the radius $CP$.")), third],
              (f"$CP = 6400\\cos {pf(f)} = {L(r)}$ км. Зам: ${L(r)} \\cdot {pf(l)} = {L(v)}$ км.", f"$CP = 6400\\cos {pf(f)} = {L(r)}$ km. The distance is ${L(r)} \\cdot {pf(l)} = {L(v)}$ km."),
              ("$OCP$ тэгш өнцөгт гурвалжнаас $CP$ радиусыг олоорой.", "Find the radius $CP$ from the right triangle $OCP$."), [f"Eq(simplify(6400*cos({S(f)}*pi)*{S(l)}*pi - ({v})), 0)"], fg)


@H.kind("figure", 3, [(6, sp.Integer(6), Q(2, 3)), (6, 6 * r2, Q(1, 2)), (6, 6 * r3, Q(1, 3))])
def _(r, d, q):
    v = sp.expand(r * r * (q * PI - si(q)))
    k = 3.0
    D_ = float(d) / r * k
    a = deg(q) / 2
    n = 24
    pts = {"A": (0, 0), "B": (D_, 0), "M": on(k, a), "N": on(k, -a)}
    ids = []
    for i in range(n + 1):
        pts[f"a{i}"] = on(k, -a + 2 * a * i / n)
        ids.append(f"a{i}")
    for i in range(1, n):
        pts[f"b{i}"] = on(k, 180 - a + 2 * a * i / n, (D_, 0))
        ids.append(f"b{i}")
    fg = geo_fig(pts, [polygon(*ids, fill=True, color="accent"), circle("A", k), circle("B", k), seg("A", "B", dashed=True)], show="ABMN", height=190)
    sec, tri = r * r * q * PI / 2, r * r * si(q) / 2
    return PT(f"$A$ ба $B$ төвтэй хоёр тойргийн радиус тус бүр ${r}$, $AB = {L(d)}$. Тойргууд $M$ ба $N$ цэгт огтлолцоно. Зурагт будсан ерөнхий хэсгийн талбайг олоорой.", f"Two circles with centres $A$ and $B$ both have radius ${r}$, and $AB = {L(d)}$. The circles meet at $M$ and $N$. Find the area of the shaded common part.",
              v, [(sp.expand(v / 2), "forgot-half", ("Энэ нь ерөнхий хэсгийн хагас. Хоёр ижил хэсгийг хоёуланг нь тооцно.", "That is half of the common part. Both equal pieces count.")), (2 * sec, "not-asked", ("Энэ нь хоёр секторын нийлбэр. Гурвалжнуудыг хасаагүй байна.", "That is the sum of the two sectors. The triangles were not subtracted.")), (sp.expand(2 * sec - tri), "arith", ("Зөвхөн нэг гурвалжин хасжээ.", "Only one of the two triangles was subtracted."))],
              (f"$MN$ хөвчийн дундаж цэг $A$ төвөөс ${L(d/2)}$ зайтай тул $\\angle MAN$ өнцгийн хагасын косинус ${L(co(q/2))}$, $\\angle MAN = {pf(q)}$. Хөвчийн нэг талд сектороос $AMN$ гурвалжныг хассан ${L(sec)} - {L(tri)}$ талбай бий. Хоёр талд нийт ${L(v)}$.", f"The midpoint of $MN$ is ${L(d/2)}$ from $A$, so half of $\\angle MAN$ has cosine ${L(co(q/2))}$ and $\\angle MAN = {pf(q)}$. On one side of the chord the area is the sector minus triangle $AMN$: ${L(sec)} - {L(tri)}$. On both sides together it is ${L(v)}$."),
              ("$MN$ хөвч ерөнхий хэсгийг хоёр тэнцүү хуваана. $\\angle MAN$ хэдэн радиан вэ?", "The chord $MN$ cuts the common part in half. How many radians is $\\angle MAN$?"), [f"Eq(simplify({r}*cos({S(q/2)}*pi) - ({d})/2), 0)", f"Eq(simplify({r}**2*({S(q)}*pi - sin({S(q)}*pi)) - ({v})), 0)"], fg)


@H.kind("figure", 3, [(12, "y", ">", HALF, "1/2", Q(1, 6), Q(5, 6)), (24, "x", "<", -r2 / 2, "−√2/2", Q(3, 4), Q(5, 4)), (30, "y", ">", -r3 / 2, "−√3/2", Q(-1, 3), Q(4, 3))])
def _(T, ax, g, k, tx, a, b):
    v = T * (b - a) / 2
    K = 4 * float(k)
    pts = {"a": (-5, K), "b": (5, K), "n": (6.7, K)} if ax == "y" else {"a": (K, -5), "b": (K, 5), "n": (K - 1.9, 5)}
    fg = circ({}, [seg("a", "b", color="blue"), note("n", f"{ax} = {tx}", color="blue")], extra=pts, height=210)
    fn = "sin" if ax == "y" else "cos"
    calc = f"{pf(b)} - {neg(a * PI)} = {pf(b-a)}"
    fr = rat((b - a) / 2)
    tot = f"${fr} \\cdot {T} = {rat(v)}$"
    return PT(f"Цэг нэгж тойргоор жигд хөдөлж, нэг эргэлтийг ${T}$ секундэд хийнэ. Нэг эргэлтийн турш цэгийн ${ax}$ координат ${L(k)}$ тооноос {'их' if g == '>' else 'бага'} байх хугацаа нийт хэдэн секунд вэ?", f"A point moves evenly round the unit circle and makes one turn in ${T}$ seconds. During one turn, for how many seconds altogether is its ${ax}$ coordinate {'greater' if g == '>' else 'less'} than ${L(k)}$?",
              v, [(T - v, "arith", ("Энэ нь нөхцөл биелэхгүй байх хугацаа.", "That is the time when the condition does not hold.")), (Q(T, 2), "arith", ("Энэ нь хагас эргэлтийн хугацаа. Зургийн шулуун төвийг дайрахгүй.", "That is the time for half a turn. The line in the figure does not go through the centre.")), (Q(T, 4) if v != Q(T, 4) else T // 8, "arith", ("Энэ нь дөрөвний нэг эргэлтийн хугацаа." if v != Q(T, 4) else "Энэ нь дөрөвний нэг эргэлтийн хугацааны хагас. Нум $x$ тэнхлэгийн хоёр талд бий.", "That is the time for a quarter turn." if v != Q(T, 4) else "That is only half of the time. The arc lies on both sides of the $x$-axis."))],
              (f"Нөхцөл ${pf(a)}$ өнцгөөс ${pf(b)}$ өнцөг хүртэл биелнэ. Энэ нум ${calc}$ радиан, тойргийн ${fr}$ хэсэг: {tot} секунд.", f"The condition holds from the angle ${pf(a)}$ to the angle ${pf(b)}$. This arc is ${calc}$ radians, ${fr}$ of the circle: {tot} seconds."),
              ("Зургийн шулуун тойргийг ямар өнцгүүдэд огтлох вэ?", "At what angles does the line in the figure cut the circle?"), [f"Eq({fn}({S(a)}*pi), {k})", f"Eq({fn}({S(b)}*pi), {k})", f"{fn}({S((a+b)/2)}*pi) {g} {k}", f"Eq({T}*{S(b-a)}/2, {S(v)})"], fg)


@H.kind("explain", 3, [(4, 0, [Q(2, 3), Q(4, 3)], [([Q(2, 3)], "one-of-two"), ([Q(1, 2), Q(1), Q(3, 2)], "arith", ("Өнцгүүдийн зөрүү $4\\theta$ биш, $3\\theta$.", "The angles differ by $3\\theta$, not by $4\\theta$.")), ([Q(1, 3), Q(1), Q(5, 3)], "arith", ("Эдгээр өнцөгт хоёр цэг эсрэг талдаа байна.", "At these angles the two points are opposite each other."))]),
                       (5, 0, [Q(1, 2), Q(1), Q(3, 2)], [([Q(1)], "arith", ("Өөр хоёр өнцөг бас бий.", "There are two more angles.")), ([Q(2, 5), Q(4, 5), Q(6, 5), Q(8, 5)], "arith", ("Өнцгүүдийн зөрүү $5\\theta$ биш, $4\\theta$.", "The angles differ by $4\\theta$, not by $5\\theta$.")), ([Q(1, 2), Q(3, 2)], "arith", ("$\\theta = \\pi$ бас тохирно: $5\\pi$ ба $\\pi$ өнцгийн цэг нэг.", "$\\theta = \\pi$ works too: $5\\pi$ and $\\pi$ have the same point."))]),
                       (3, 1, [Q(1, 2), Q(3, 2)], [([Q(1, 2)], "one-of-two"), ([Q(1)], "arith", ("$\\theta = \\pi$ үед хоёр цэг давхцана.", "At $\\theta = \\pi$ the two points are the same.")), ([Q(1, 3), Q(1), Q(5, 3)], "arith", ("Өнцгүүдийн зөрүү $3\\theta$ биш, $2\\theta$.", "The angles differ by $2\\theta$, not by $3\\theta$."))])])
def _(n, opp, v, bad):
    d = n - 1
    rel = ("давхцах", "are the same point") if not opp else ("нэг диаметрийн хоёр үзүүр болох", "are the two ends of a diameter")
    rhs = ("$2\\pi$, $4\\pi$ гэх мэт бүтэн эргэлтүүд", "whole turns, $2\\pi$, $4\\pi$ and so on") if not opp else ("$\\pi$, $3\\pi$ гэх мэт хагас ба бүтэн эргэлтүүдийн нийлбэр", "a half turn and any number of whole turns, $\\pi$, $3\\pi$ and so on")
    sg_ = "+" if opp else "-"
    return PT(f"$0 < \\theta < 2\\pi$. $\\theta$ ба ${n}\\theta$ өнцгийн цэгүүд нэгж тойрог дээр {rel[0]} бүх $\\theta$ өнцгийг радианаар олоорой.", f"$0 < \\theta < 2\\pi$. Find all angles $\\theta$ for which the points of $\\theta$ and ${n}\\theta$ on the unit circle {rel[1]}. Give them in radians.",
              hp(v), [(hp(w[0]), *w[1:]) for w in bad], (f"${n}\\theta - \\theta = {d}\\theta$ зөрүү нь {rhs[0]} байна. $0$ ба $2\\pi$ хоёрын хоорондох өнцгүүд: {hp(v)}.", f"The difference ${n}\\theta - \\theta = {d}\\theta$ must be {rhs[1]}. The angles between $0$ and $2\\pi$ are {hp(v)}."),
              ("Хоёр өнцгийн зөрүү ямар байх ёстой вэ?", "What must the difference of the two angles be?"), [f"Eq(simplify({t}({n}*{S(z)}*pi) {sg_} {t}({S(z)}*pi)), 0)" for z in v for t in ("cos", "sin")])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тэгш хэм эсвэл нэмэлт радиус бодолтыг богиносгоно.", "Symmetry or an extra radius makes these short."),
         ("Нэгж тойрог ба радианыг бэлэн арга байхгүй бодлогод хэрэглэх.", "Use the unit circle and radians in problems without a ready method."),
         ("Радиусуудыг зурж тэгш өнцөгт гурвалжин гаргах, эсвэл цэгүүдийг тэгш хэмээр нь хослуулах.", "Draw radii to get right triangles, or pair the points by symmetry."))


@X.kind("figure", 4, [(9, Q(1, 3)), (6, Q(1, 2)), (4, Q(2, 3))])
def _(R, q):
    s = si(q / 2)
    v = sp.expand(sp.radsimp(R * s / (1 + s)))
    a = deg(q)
    k = 5.0
    rho = k * float(s) / (1 + float(s))
    b = 90 - a / 2
    fg = geo_fig({"O": (0, 0), "A": on(k, b), "B": on(k, b + a), "C": (0, k - rho)}, [arc("O", k, b, b + a, sector=True), circle("C", rho, fill=True), seg("O", "A", str(R))], show="OABC", height=210)
    return PT(f"Зурагт секторын радиус ${R}$, төв өнцөг ${pf(q)}$ радиан. $C$ төвтэй тойрог секторын хоёр радиус ба нумыг шүргэнэ. Энэ тойргийн радиусыг олоорой.", f"In the figure the sector has radius ${R}$ and central angle ${pf(q)}$ radians. The circle with centre $C$ touches both radii and the arc. Find the radius of this circle.",
              v, [(sp.expand(R * s), "arith", (f"$OC$ хэрчмийг ${R}$ гэж авчээ. $C$ төв нуман дээр биш, секторын дотор байна.", f"$OC$ was taken as ${R}$. The centre $C$ is inside the sector, not on the arc.")), (sp.expand(R - v), "not-asked", ("Энэ нь $OC$ зай.", "That is the distance $OC$.")), (sp.expand(2 * v), "not-asked", ("Энэ нь диаметр.", "That is the diameter.")), (sp.expand(sp.radsimp(R * si(q) / (1 + si(q)))), "arith", ("Төв өнцгийг таллаагүй байна. $OC$ нь төв өнцгийн хагастай гурвалжин үүсгэнэ.", "The central angle was not halved. $OC$ makes a triangle with half of the central angle."))],
              (f"Тойргийн радиусыг $x$ гэвэл $OC = {R} - x$. $C$ төвөөс секторын радиус хүртэлх зай $x$ тул $\\sin {pf(q/2)} = \\frac{{x}}{{{R} - x}}$, өөрөөр хэлбэл $x = {L(s)}({R} - x)$. Эндээс $x = {L(v)}$.", f"If the radius of the circle is $x$, then $OC = {R} - x$. The distance from $C$ to a radius of the sector is $x$, so $\\sin {pf(q/2)} = \\frac{{x}}{{{R} - x}}$, that is, $x = {L(s)}({R} - x)$. So $x = {L(v)}$."),
              ("$OC$ шулуун төв өнцгийг таллана. $OC$ зайг тойргийн радиусаар илэрхийлээрэй.", "The line $OC$ cuts the central angle in half. Write $OC$ with the radius of the circle."), [f"Eq(simplify(({R}-({v}))*sin({S(q/2)}*pi) - ({v})), 0)"], fg)


@X.kind("figure", 4, [(4, 1, 6), (5, 1, 8), (7, 2, 10)])
def _(R, r, d):
    assert 2 * (R - r) == d > R + r
    st = 2 * sp.sqrt(d * d - (R - r)**2)
    ar = Q(4 * R + 2 * r, 3)
    v = st + ar * PI
    form = lambda s, a: f"${L(s)} + {L(a * PI)}$"
    k = 7.0 / (R + r + d)
    f = 60
    B_ = (d * k, 0)
    fg = geo_fig({"A": (0, 0), "B": B_, "a": on(R * k, f), "b": on(r * k, f, B_), "c": on(R * k, -f), "e": on(r * k, -f, B_), "n": (B_[0] + r * k + .5, 0)}, [circle("A", R * k, dashed=True), circle("B", r * k, dashed=True), arc("A", R * k, f, 360 - f, color="accent"), arc("B", r * k, -f, f, color="accent"), seg("a", "b", color="accent"), seg("c", "e", color="accent"), seg("A", "B"), circle("B", .07, fill=True), note("n", "B")], show=("A",), height=190)
    arcs = f"${R} \\cdot \\frac{{4\\pi}}{{3}} + {r} \\cdot \\frac{{2\\pi}}{{3}} = {L(ar*PI)}$"
    return PT(f"$A$ ба $B$ төвтэй хоёр дугуйн радиус харгалзан ${R}$ дм ба ${r}$ дм, $AB = {d}$ дм. Зурагт үзүүлснээр тэдгээрийг оосроор чанга ороожээ. Оосрын урт хэдэн дм вэ? Хариуг $a\\sqrt{{3}} + b\\pi$ хэлбэрээр бичээрэй.", f"Two wheels with centres $A$ and $B$ have radii ${R}$ dm and ${r}$ dm, in that order, and $AB = {d}$ dm. A tight belt goes round them as in the figure. How many dm long is the belt? Write the answer in the form $a\\sqrt{{3}} + b\\pi$.",
              form(st, ar), [(form(st, R + r), "arith", ("Нум бүрийг хагас тойрог гэж авчээ. Том дугуйн нум хагас тойргоос урт, багынх богино.", "Both arcs were taken as half circles. The arc on the large wheel is longer than that and on the small one shorter.")), (form(st / 2, ar), "arith", ("Шулуун хэсэг хоёр байна. Нэгийг нь л тооцжээ.", "There are two straight parts, but only one was counted.")), (form(st, Q(2 * R + 4 * r, 3)), "arith", ("Хоёр нумын өнцгийг сольжээ.", "The angles of the two arcs are exchanged."))],
              (f"$B$ төвөөс том дугуйн шүргэлтийн цэгт татсан радиуст перпендикуляр буулгавал гипотенуз ${d}$, катет ${R} - {r} = {R-r}$ болно. Нөгөө катет нь нэг шулуун хэсэг: ${L(st/2)}$. $A$ дахь хурц өнцгийн косинус $\\frac{{1}}{{2}}$, өнцөг $\\frac{{\\pi}}{{3}}$. Нумууд: {arcs}. Оосор {form(st, ar)} дм.", f"Drop a perpendicular from $B$ to the radius of the large wheel at a point of contact. This gives hypotenuse ${d}$ and leg ${R} - {r} = {R-r}$. The other leg equals one straight part: ${L(st/2)}$. The acute angle at $A$ has cosine $\\frac{{1}}{{2}}$, so it is $\\frac{{\\pi}}{{3}}$. The arcs: {arcs}. The belt is {form(st, ar)} dm."),
              ("Шүргэлтийн цэгүүдэд радиус татаарай. Шулуун хэсэг радиустай перпендикуляр.", "Draw the radii to the points of contact. The straight parts are perpendicular to them."), [f"Eq(cos(pi/3), Rational({R-r},{d}))", f"Eq(simplify(2*{d}*sin(pi/3) + {R}*(2*pi-2*pi/3) + {r}*2*pi/3 - ({v})), 0)"], fg)


@X.kind("figure", 4, [(12,), (8,), (10,)])
def _(n):
    fg = circ({"A": 0, **{f"P{i}": 360 * i / n for i in range(1, n)}}, [seg("A", f"P{i}", color="accent") for i in range(1, n)], show="A", height=220)
    return PT(f"Нэгж тойргийг $A(1,\\ 0)$ цэгээс эхлэн ${n}$ цэгээр тэнцүү хуваажээ. Зурагт $A$ цэгийг бусад ${n-1}$ цэгтэй холбов. Энэ ${n-1}$ хэрчмийн уртын квадратуудын нийлбэрийг олоорой.", f"The unit circle is divided equally by ${n}$ points, starting at $A(1,\\ 0)$. The figure joins $A$ to the other ${n-1}$ points. Find the sum of the squares of the lengths of these ${n-1}$ segments.",
              2 * n, [(2 * (n - 1), "arith", (f"$A$ цэгээс бусад ${n-1}$ цэгийн косинусын нийлбэр $0$ биш, $-1$.", f"The cosines of the other ${n-1}$ points add up to $-1$, not to $0$.")), (n, "arith", ("Квадрат бүрд $\\cos^2\\theta + \\sin^2\\theta = 1$ дээр нэмээд бас нэг $1$ бий.", "Besides $\\cos^2\\theta + \\sin^2\\theta = 1$ there is one more $1$ in each square.")), (4 * n, "arith", ("Урт нь $2$ байх хэрчим ганц, бусад нь богино.", "Only one segment has length $2$. The others are shorter."))],
              (f"$\\theta$ өнцгийн цэг хүртэлх зайн квадрат $(1 - \\cos\\theta)^2 + \\sin^2\\theta = 2 - 2\\cos\\theta$. $A$ цэг өөрөө $0$ өгөх тул ${n}$ цэгийг бүгдийг нэмж болно. Эсрэг талын хоёр цэгийн косинус нийлээд $0$ тул нийлбэр ${n} \\cdot 2 = {2*n}$.", f"The squared distance to the point of the angle $\\theta$ is $(1 - \\cos\\theta)^2 + \\sin^2\\theta = 2 - 2\\cos\\theta$. $A$ itself gives $0$, so all ${n}$ points may be added. The cosines of two opposite points add up to $0$, so the sum is ${n} \\cdot 2 = {2*n}$."),
              ("$\\theta$ өнцгийн цэг хүртэлх зайн квадратыг $\\cos\\theta$ утгаар илэрхийлээрэй.", "Write the squared distance to the point of the angle $\\theta$ with $\\cos\\theta$."), [f"Abs({'+'.join(f'(2-2*cos({k}*2*pi/{n}))' for k in range(1, n))} - {2*n}) < 1/10**12"], fg)


@X.kind("multi-step", 4, [("sin", 6, HALF, 100, (1, 5)), ("cos", 4, r2 / 2, 100, (1, 7)), ("sin", 3, -r3 / 2, 50, (4, 5))])
def _(f, d, k, N, res):
    T = 2 * d
    v = sum(n % T in res for n in range(1, N + 1))
    full = N // T
    left = [n for n in range(full * T + 1, N + 1) if n % T in res]
    assert len(left) < 2
    tail = (f"{W(full * T + 1, 'abl')} ${N}$ хүртэлх тоонуудаас ${left[0]}$ бас тохирно" if left else "Үлдсэн тоонуудаас тохирох нь алга", f"From ${full*T+1}$ to ${N}$ the number ${left[0]}$ fits too" if left else "None of the remaining numbers fits")
    bad = [(full + len(left), "one-of-two", ("Эргэлт бүрд нэг биш, хоёр тоо тохирно.", "In every turn two numbers fit, not one.")), (2 * full + 2 - 2 * len(left), "arith", ("Сүүлийн бүтэн бус эргэлтийн тоонуудыг нэг бүрчлэн шалгаарай.", "Check the numbers of the last, incomplete turn one by one.")), (2 * full + 2 if left else 2 * full + 1, "arith", ("Сүүлийн бүтэн бус эргэлтэд тохирох тоог илүү тоолжээ.", "Too many numbers were counted in the last, incomplete turn."))]
    return PT(f"$1$-ээс ${N}$ хүртэлх натурал $n$ тоонуудын хэдэд нь $\\{f}\\frac{{\\pi n}}{{{d}}} = {L(k)}$ биелэх вэ?", f"For how many natural numbers $n$ from $1$ to ${N}$ is $\\{f}\\frac{{\\pi n}}{{{d}}} = {L(k)}$ true?",
              v, bad,
              (f"Утга ${T}$ тоо тутамд давтагдана. $1$-ээс ${T}$ хүртэлх тоонуудаас ${res[0]}$ ба ${res[1]}$ тохирно. ${N} = {full} \\cdot {T} + {N - full*T}$ тул бүтэн ${full}$ эргэлтэд ${2*full}$ тоо бий. {tail[0]}. Нийт ${v}$.", f"The value repeats after every ${T}$ numbers. From $1$ to ${T}$ the numbers ${res[0]}$ and ${res[1]}$ fit. ${N} = {full} \\cdot {T} + {N - full*T}$, so the ${full}$ complete turns give ${2*full}$ numbers. {tail[1]}. Altogether ${v}$."),
              ("$n$ хэдээр ихсэхэд цэг бүтэн эргэлт хийх вэ?", "By how much must $n$ grow for the point to make a full turn?"), [f"Eq({f}({z}*pi/{d}), {k})" for z in res] + [f"Eq({full}*2 + {len(left)}, {v})"])


PARTS = [A, B, C, D, E_, FF, G, H, X]
