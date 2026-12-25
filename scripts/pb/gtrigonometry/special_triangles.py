# -*- coding: utf-8 -*-
"""Trigonometry · Special triangles and exact values.

Skill: see the 45-45-90 and the 30-60-90 triangle inside a figure, pass from any
side to the others, know the exact values for 0, 30, 45, 60 and 90 degrees, and
get the values for 15, 75 and 22.5 degrees from a figure.
What goes wrong: multiplying by sqrt 2 where one must divide, sqrt 3 put on the
wrong leg, the sine and the cosine of 30 and 60 swapped, sqrt 2 + sqrt 3 written
as sqrt 5, sines added as if they were angles, tan 90 taken for a number.
Can do it: draw the altitude, diagonal or fold that makes a special triangle and
finish a problem of several steps without one decimal.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, P, Part, Q, ang, arc, box_fig, circle, dec, note, polygon, seg, table
from ggeometry.trigonometry import S_, an, dist, geo_fig, loop, mid, ok, pol, turn, tx, z

UNIT, PREFIX = "special-triangles-and-exact-values", "tri-sp"
TITLE = ("Онцгой гурвалжин ба яг утгууд", "Special Triangles & Exact Values")
BLURB = ("$45^\\circ$, $45^\\circ$, $90^\\circ$ ба $30^\\circ$, $60^\\circ$, $90^\\circ$ өнцөгтэй гурвалжин, яг утгын хүснэгт, дүрсийг онцгой гурвалжинд задлах, $15^\\circ$, $75^\\circ$, $22.5^\\circ$ өнцгийн утгууд.",
         "Triangles with angles $45^\\circ$, $45^\\circ$, $90^\\circ$ and $30^\\circ$, $60^\\circ$, $90^\\circ$, the table of exact values, figures cut into special triangles, and values for $15^\\circ$, $75^\\circ$ and $22.5^\\circ$.")
MASTERY = {
    "skill": ("Онцгой хоёр гурвалжны талуудыг нэг талаар нь олж, $30^\\circ$, $45^\\circ$, $60^\\circ$ өнцгийн яг утгыг тооцоо, дүрсэд хэрэглэнэ.",
              "Find the sides of the two special triangles from one side, and use the exact values for $30^\\circ$, $45^\\circ$ and $60^\\circ$ in calculations and figures."),
    "mistakes": [
        ("Гипотенузаас катет олохдоо $\\sqrt{2}$-т хуваахын оронд үржүүлэх.", "Multiplying by $\\sqrt{2}$, in place of dividing, to get a leg from the hypotenuse."),
        ("$\\sqrt{3}$-ыг богино катетад залгах, эсвэл урт катетыг хоёр хувааж богино катет олох.", "Putting $\\sqrt{3}$ on the shorter leg, or halving the longer leg to get the shorter one."),
        ("$30^\\circ$ ба $60^\\circ$ өнцгийн синус, косинусыг солих.", "Swapping the sine and the cosine of $30^\\circ$ and $60^\\circ$."),
        ("$\\sqrt{2} + \\sqrt{3} = \\sqrt{5}$ гэж нэмэх.", "Adding $\\sqrt{2} + \\sqrt{3}$ to get $\\sqrt{5}$."),
        ("Өнцгүүдийг нэмэхэд синус, тангенс нь нэмэгдэнэ гэж үзэх.", "Thinking that sines or tangents add when the angles are added."),
    ],
    "canDo": ("Өндөр, диагональ эсвэл нугалаас татаж онцгой гурвалжин гарган, олон алхамт бодлогыг тоймлолгүй, яг утгаар нь бодно.",
              "Draw an altitude, a diagonal or a fold that makes a special triangle and solve problems of several steps exactly, without rounding."),
}
WHY.update({
    "special": ("Онцгой гурвалжны харьцааг сольжээ. $45^\\circ$ үед $1 : 1 : \\sqrt{2}$, $30^\\circ$ ба $60^\\circ$ үед $1 : \\sqrt{3} : 2$.", "The special triangles are mixed up. For $45^\\circ$ the sides are $1 : 1 : \\sqrt{2}$, for $30^\\circ$ and $60^\\circ$ they are $1 : \\sqrt{3} : 2$."),
    "wrong-way": ("Үржүүлэх, хуваахаа сольжээ. Гипотенуз хамгийн урт тал байх ёстой.", "Multiplying and dividing are swapped. The hypotenuse must be the longest side."),
    "forgot-half": ("Гурвалжны талбайд хагас үржигдэхүүн бий.", "The area of a triangle has a factor of one half."),
    "root-sum": ("Өөр өөр язгуурыг нэг язгуур дор нэмж болохгүй. $\\sqrt{a} + \\sqrt{b}$ ба $\\sqrt{a + b}$ тэнцүү биш.", "Different roots cannot be added under one root. $\\sqrt{a} + \\sqrt{b}$ is not $\\sqrt{a + b}$."),
})
r2, r3, r6 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(6)
SIN = {0: sp.Integer(0), 30: Q(1, 2), 45: r2 / 2, 60: r3 / 2, 90: sp.Integer(1)}
COS = {a: SIN[90 - a] for a in SIN}
TAN = {a: sp.radsimp(SIN[a] / COS[a]) for a in SIN if a != 90}


# --- helpers ----------------------------------------------------------------
def X(v):
    """Expanded, with no root in a denominator."""
    return sp.expand(sp.radsimp(sp.sympify(v)))


def L(v):
    """An exact sum of roots over one denominator, as a textbook prints it."""
    ts = [t.as_coeff_Mul() for t in sp.Add.make_args(X(v))]
    d = math.lcm(*[int(c.q) for c, _ in ts])
    ts = sorted(((c * d, r) for c, r in ts), key=lambda t: (bool(t[0] < 0), bool(t[1] != 1), -float(t[1])))
    s = ""
    for c, r in ts:
        root = "" if r == 1 else sp.latex(r)
        t = (str(abs(c)) if abs(c) != 1 or not root else "") + root
        s += ((" - " if c < 0 else " + ") if s else ("-" if c < 0 else "")) + t
    if d == 1:
        return s
    return f"-\\frac{{{s[1:]}}}{{{d}}}" if len(ts) == 1 and s[0] == "-" else f"\\frac{{{s}}}{{{d}}}"


def n(v):
    return f"${L(v)}$"


def g(a):
    """An angle in degrees."""
    return f"${dec(Q(str(a)))}^\\circ$"


def bi(t):
    """~ stands for the tangent: tg in Mongolian, tan in English."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\d}a])~", r"\1\\,~", t).replace("~^2", "¤^2\\,").replace("~", "¤\\,")
    return tuple(t.replace("¤", "\\text{%s}" % f) for f in ("tg", "tan"))


def PT(mn, en, ans, wrong, why, hint, check, fig=None):
    """P with ~ for the tangent in every text."""
    w2 = [(bi(w[0]), w[1], bi(w[2] if len(w) > 2 else WHY[w[1]])) for w in wrong]
    return P(bi(mn)[0], bi(en)[1], bi(ans), w2, bi(why), bi(hint), check, fig=fig)


def that(s, en=None):
    """The feedback 'that is s'."""
    return (f"Энэ нь {s}.", f"That is {en}.") if en else (f"Энэ нь ${s}$.", f"That is ${s}$.")


def fg(pts, objects, show=(), height=180):
    return geo_fig({k: (float(x), float(y)) for k, (x, y) in pts.items()}, objects, show=show, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Квадратын хагас: 45° өнцөгтэй гурвалжин", "Half a square: the 45-45-90 triangle"),
         ("Тоон хариуг яг утгаар нь, хураангуй язгуур хэлбэрээр бичээрэй. Хуваарьт язгуур үлдээхгүй. Ойролцоо утга өгсөн бол түүнийг хэрэглэнэ.", "Give exact answers in simplest radical form, with no root in a denominator. Use an approximation only where one is given."),
         ("$45^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжны нэг талаар бусад талыг олох.", "Find the sides of a right triangle with an angle of $45^\\circ$ from one of them."),
         ("Катет нь $x$ бол талууд $x : x : x\\sqrt{2}$. Гипотенузаас катет руу $\\sqrt{2}$-т хуваана.", "If a leg is $x$, the sides are $x : x : x\\sqrt{2}$. From the hypotenuse to a leg, divide by $\\sqrt{2}$."))


@A.kind("figure", 1, [("leg", 3 * r2, 0), ("hyp", 7 * r2, 90), ("leg", r6, 180)])
def _(given, v, w):
    up = given == "leg"
    leg = v if up else X(v / r2)
    hyp = X(leg * r2)
    a = 4
    pts = turn({"A": (0, 0), "B": (a * 2 ** .5, 0), "C": (a / 2 ** .5, a / 2 ** .5)}, w)
    fig = fg(pts, [seg("A", "B", None if up else tx(v)), seg("B", "C", ticks=0 if up else 1), seg("C", "A", tx(v) if up else None, ticks=0 if up else 1), ang("C", "A", "B", right=True)], show="ABC")
    ask, ans, back = ("AB", hyp, X(v / r2)) if up else ("AC", leg, X(v * r2))
    why = f"$AB = AC \\cdot \\sqrt{{2}} = {L(v)} \\cdot \\sqrt{{2}} = {L(ans)}$." if up else f"$AC = \\frac{{AB}}{{\\sqrt{{2}}}} = \\frac{{{L(v)}}}{{\\sqrt{{2}}}} = {L(ans)}$."
    return PT(f"Зурагт $\\angle C = 90^\\circ$, $AC = BC$. ${ask}$-г олоорой.", f"In the figure $\\angle C = 90^\\circ$ and $AC = BC$. Find ${ask}$.",
              n(ans), [(n(back), "wrong-way"),
                       (n(2 * v if up else v / 2), "special", ("Гипотенуз катетаас $2$ биш, $\\sqrt{2}$ дахин урт.", "The hypotenuse is $\\sqrt{2}$ times a leg, not $2$ times.")),
                       (n(v * r3 if up else v * r3 / 2), "special", ("$\\sqrt{3}$ нь $30^\\circ$ ба $60^\\circ$ өнцөгтэй гурвалжинд гардаг. Энд $\\sqrt{2}$ хэрэгтэй.", "The factor $\\sqrt{3}$ belongs to the triangle with $30^\\circ$ and $60^\\circ$. Here you need $\\sqrt{2}$."))],
              (why, why), ("Хоёр хурц өнцөг нь $45^\\circ$. $AB$ бол гипотенуз.", "Both acute angles are $45^\\circ$. $AB$ is the hypotenuse."),
              [z(f"sqrt(2*({leg})**2)", hyp), z(v, leg if up else hyp)], fig=fig)


@A.kind("multi-step", 1, [(3, 4), (1, 5), (5, 3)])
def _(a, k):
    P0 = {"O": (0, 0), **{f"p{i}": pol((0, 0), 2 ** (i / 2), 45 * i) for i in range(k + 1)}}
    objs = [seg("O", "p0", str(a))]
    for i in range(k):
        ok(an(P0[f"p{i}"], P0["O"], P0[f"p{i+1}"]), 90)
        ok(dist(P0[f"p{i}"], P0[f"p{i+1}"]), dist(P0["O"], P0[f"p{i}"]))
        objs += [seg(f"p{i}", f"p{i+1}"), seg("O", f"p{i+1}"), ang(f"p{i}", "O", f"p{i+1}", right=True)]
    ans = X(a * r2 ** k)
    return PT(f"Зурагт ${k}$ адил хажуут тэгш өнцөгт гурвалжин байна. Эхний гурвалжны катет ${a}$. Гурвалжин бүрийн гипотенуз нь дараагийн гурвалжны катет болдог. Сүүлчийн гурвалжны гипотенузыг олоорой.",
              f"The figure shows ${k}$ isosceles right triangles. A leg of the first one is ${a}$. The hypotenuse of each triangle is a leg of the next one. Find the hypotenuse of the last triangle.",
              n(ans), [(n(a * r2 ** (k - 1)), "one-part", ("Энэ нь сүүлчийн гурвалжны катет. Дахин нэг удаа үржүүлнэ.", "That is a leg of the last triangle. Multiply once more.")),
                       (n(a * k * r2), "wrong-way", (f"$\\sqrt{{2}}$-оор нэг удаа үржүүлээд ${k}$ дахин авчээ. Алхам бүрд $\\sqrt{{2}}$-оор үржүүлнэ.", f"One product with $\\sqrt{{2}}$ was taken ${k}$ times. Multiply by $\\sqrt{{2}}$ at every step.")),
                       (n(a * 2 ** k), "special", ("Гипотенуз катетаас $2$ биш, $\\sqrt{2}$ дахин урт.", "The hypotenuse is $\\sqrt{2}$ times a leg, not $2$ times."))],
              (f"Алхам бүрд урт $\\sqrt{{2}}$ дахин нэмэгдэнэ. ${a} \\cdot (\\sqrt{{2}})^{k} = {L(ans)}$.", f"At every step the length grows $\\sqrt{{2}}$ times. ${a} \\cdot (\\sqrt{{2}})^{k} = {L(ans)}$."),
              ("$\\sqrt{2} \\cdot \\sqrt{2} = 2$ болохыг ашиглаарай.", "Use $\\sqrt{2} \\cdot \\sqrt{2} = 2$."), [z(f"{a}*sqrt(2**{k})", ans)], fig=fg(P0, objs, height=300 if k == 5 else 190))


@A.kind("find-the-mistake", 1, [(6,), (10,), (14,)])
def _(d):
    return PT(f"Квадратын диагональ ${d}$. Тэмүүлэн талыг нь ${d}\\sqrt{{2}}$ гэж аваад талбайг ${2*d*d}$ гэж олжээ. Зөв талбайг олоорой.", f"The diagonal of a square is ${d}$. Temuulen takes its side as ${d}\\sqrt{{2}}$ and finds the area ${2*d*d}$. Find the correct area.",
              n(Q(d * d, 2)), [(n(d * d), "wrong-way", ("Энэ нь тал нь диагональтай нь тэнцүү квадратын талбай.", "That is the area of a square whose side is as long as the diagonal.")),
                               (n(Q(d * d, 4)), "special", ("Квадратын тал диагоналийн хагас биш. $\\sqrt{2}$-т хуваана.", "The side of a square is not half of the diagonal. Divide by $\\sqrt{2}$.")),
                               (n(2 * d * d), "wrong-way", ("Тал нь диагональаас урт байж болохгүй. $\\sqrt{2}$-т хуваана.", "The side cannot be longer than the diagonal. Divide by $\\sqrt{2}$."))],
              (f"Тал нь $\\frac{{{d}}}{{\\sqrt{{2}}}} = {L(d*r2/2)}$. Талбай $({L(d*r2/2)})^2 = {d*d//2}$, өөрөөр хэлбэл диагоналийн квадратын хагас.", f"The side is $\\frac{{{d}}}{{\\sqrt{{2}}}} = {L(d*r2/2)}$. The area is $({L(d*r2/2)})^2 = {d*d//2}$, half of the square of the diagonal."),
              ("Диагональ нь катетууд нь квадратын тал болох гурвалжны гипотенуз.", "The diagonal is the hypotenuse of a triangle whose legs are sides of the square."), [z(f"({d}*cos(pi/4))**2", Q(d * d, 2))])


@A.kind("reverse", 2, [(1,), (3,), (5,)])
def _(d):
    ans = X(d * (r2 + 1))
    return PT(f"Адил хажуут тэгш өнцөгт гурвалжны гипотенуз ба катетын ялгавар ${d}$. Катетыг олоорой.", f"In an isosceles right triangle the difference between the hypotenuse and a leg is ${d}$. Find the leg.",
              n(ans), [(n(d * (r2 - 1)), "wrong-way", ("$\\sqrt{2} - 1$ тоонд хуваахын оронд үржүүлжээ.", "The difference was multiplied by $\\sqrt{2} - 1$ in place of being divided by it.")),
                       (n(d), "special", ("Гипотенузыг катетаас хоёр дахин урт гэж үзжээ.", "The hypotenuse was taken as twice the leg.")),
                       (n(d * (r2 + 2)), "one-part", that("гипотенуз", "the hypotenuse"))],
              (f"Катет $x$ бол $x\\sqrt{{2}} - x = {d}$, $x = \\frac{{{d}}}{{\\sqrt{{2}} - 1}} = {L(ans)}$.", f"Let the leg be $x$. Then $x\\sqrt{{2}} - x = {d}$, so $x = \\frac{{{d}}}{{\\sqrt{{2}} - 1}} = {L(ans)}$."),
              ("Гипотенузыг $x\\sqrt{2}$ гэж бичээд $x$-ийг хаалтын гадна гаргаарай.", "Write the hypotenuse as $x\\sqrt{2}$ and take $x$ out as a common factor."), [z(f"({ans})*sqrt(2)-({ans})", d)])


@A.kind("modelling", 2, [(50,), (60,), (40,)])
def _(s):
    ans = Q(141 * s, 100)
    h = 5
    P0 = {**{f"a{i}": pol((0, 0), h, 90 * i) for i in range(4)}, **{f"b{i}": pol((0, 0), h, 45 + 90 * i) for i in range(4)},
          "l0": (-h, -1.2 * h), "l1": (-h, 1.2 * h), "r0": (h, -1.2 * h), "r1": (h, 1.2 * h)}
    ok(dist(P0["a0"], P0["a2"]), dist(P0["b0"], P0["b1"]) * 2 ** .5)
    fig = fg(P0, [seg("l0", "l1"), seg("r0", "r1"), seg("b0", "b1", str(s)), seg("b1", "b2"), seg("b2", "b3"), seg("b3", "b0"), *[seg(f"a{i}", f"a{(i+1)%4}", dashed=True) for i in range(4)]], height=200)
    return PT(f"Суурь нь ${s}$ см талтай квадрат шүүгээг хоёр зэрэгцээ хананы хооронд байран дээр нь эргүүлнэ. Зурагт дээрээс нь харуулав. Ханануудын хоорондох зай хамгийн багадаа хэдэн сантиметр байх вэ? $\\sqrt{{2}} \\approx 1.41$ гэж аваарай.",
              f"A cupboard with a square base of side ${s}$ cm is turned around on the spot between two parallel walls. The figure shows it from above. What is the smallest possible distance between the walls, in centimeters? Take $\\sqrt{{2}} \\approx 1.41$.",
              f"${dec(ans)}$", [(f"${s}$", "one-part", ("Эргэх үед булангууд талаасаа илүү зай эзэлнэ.", "While it turns, the corners need more room than the side.")),
                                (f"${2*s}$", "special", ("Диагональ нь хоёр талын нийлбэрээс богино.", "The diagonal is shorter than two sides together.")),
                                (f"${dec(Q(173*s, 100))}$", "special", ("$\\sqrt{3} \\approx 1.73$ тоогоор үржүүлжээ. Квадратын диагональд $\\sqrt{2}$ хэрэгтэй.", "That is a product with $\\sqrt{3} \\approx 1.73$. The diagonal of a square needs $\\sqrt{2}$."))],
              (f"Хамгийн их өргөн нь диагональ. ${s}\\sqrt{{2}} \\approx {s} \\cdot 1.41 = {dec(ans)}$ см.", f"The greatest width is the diagonal. ${s}\\sqrt{{2}} \\approx {s} \\cdot 1.41 = {dec(ans)}$ cm."),
              ("Шүүгээ ямар байрлалд хамгийн их зай эзлэх вэ?", "In what position does the cupboard need the most room?"), [f"Eq({s}*Rational(141,100), {S_(ans)})", f"Abs(N({s}*sqrt(2)) - {S_(ans)}) < 1"], fig=fig)


@A.kind("multi-step", 2, [(8, 2), (12, 3), (20, 4)])
def _(s, k):
    leg = lambda j: X(s * r2 / r2 ** j)
    per = lambda j: X(leg(j) * (2 + r2))
    ans = per(k)
    fig = fg({"A": (0, 0), "B": (4, 0), "C": (4, 4), "D": (0, 4)}, [seg("A", "B", str(s)), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C", dashed=True)], height=160)
    return PT(f"${s}$ талтай квадрат цаасыг зургийн тасархай шугамаар, диагоналиар нь нугалав. Гарсан гурвалжныг хоёр катет нь давхцахаар дахин нугална. Ингэж нийт ${k}$ удаа нугалахад гарах гурвалжны периметрийг олоорой.",
              f"A square sheet of paper with side ${s}$ is folded along its diagonal, the dashed line in the figure. The triangle is then folded again so that its two legs meet, and so on. Find the perimeter of the triangle after ${k}$ folds in all.",
              n(ans), [(n(per(k - 1)), "one-part", ("Нугалалт нэгээр дутуу байна.", "One fold is missing.")), (n(per(k + 1)), "one-part", ("Нэг нугалалт илүү тоолжээ.", "One fold too many was counted.")), (n(2 * leg(k)), "one-part", ("Гипотенуз дутуу байна.", "The hypotenuse is missing."))],
              (f"Нугалах бүрд катет нь дараагийн гурвалжны гипотенуз болж, уртууд $\\sqrt{{2}}$ дахин богиносно. Эхний катет ${s}$, сүүлчийнх ${L(leg(k))}$, гипотенуз ${L(leg(k)*r2)}$. Периметр ${L(ans)}$.", f"With every fold a leg becomes the hypotenuse of the next triangle, and lengths shrink $\\sqrt{{2}}$ times. The first leg is ${s}$, the last is ${L(leg(k))}$ and the last hypotenuse is ${L(leg(k)*r2)}$. The perimeter is ${L(ans)}$."),
              ("Нугалсны дараа өмнөх катет нь ямар тал болох вэ?", "What side does the old leg become after a fold?"), [z(f"(2+sqrt(2))*{s}*sqrt(Rational(1,2))**{k-1}", ans)], fig=fig)


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Адил талт гурвалжны хагас: 30° ба 60° өнцөг", "Half an equilateral triangle: 30° and 60°"),
         ("$30^\\circ$ өнцгийн эсрэг орших богино катетыг эхэлж олоорой. Хариуг яг утгаар нь, хуваарьт язгуургүй бичнэ.", "Find the shorter leg, opposite the $30^\\circ$ angle, first. Give exact answers with no root in a denominator."),
         ("$30^\\circ$ ба $60^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжны нэг талаар бусдыг олох.", "Find the sides of a right triangle with angles $30^\\circ$ and $60^\\circ$ from one of them."),
         ("Богино катет нь $x$ бол талууд $x : x\\sqrt{3} : 2x$.", "If the shorter leg is $x$, the sides are $x : x\\sqrt{3} : 2x$."))


@B.kind("figure", 1, [("AB", 4 * r3, "AC", 0), ("AC", 5 * r3, "AB", 90), ("BC", 4 * r3, "AC", 200)])
def _(gv, v, ask, w):
    x = X({"AB": v / 2, "AC": v / r3, "BC": v}[gv])
    val = {"AB": 2 * x, "AC": X(x * r3), "BC": x}
    nm = {"AB": that("гипотенуз", "the hypotenuse"), "BC": that("богино катет", "the shorter leg")}
    third = ({"AB", "AC", "BC"} - {gv, ask}).pop()
    c = 6
    pts = turn({"A": (0, 0), "C": (c * 3 ** .5 / 2, 0), "B": (c * 3 ** .5 / 2, c / 2)}, w)
    ok(an(pts["A"], pts["B"], pts["C"]), 30)
    lab = lambda q: tx(v) if q == gv else None
    fig = fg(pts, [seg("A", "B", lab("AB")), seg("B", "C", lab("BC")), seg("C", "A", lab("AC")), ang("C", "A", "B", right=True), ang("A", "B", "C", "30°")], show="ABC")
    slip = {"AB": (v * r3, ("Гипотенузыг $\\sqrt{3}$-аар үржүүлжээ. Эхлээд хоёр хувааж богино катетыг олно.", "The hypotenuse was multiplied by $\\sqrt{3}$. First halve it to get the shorter leg.")),
            "AC": (2 * v, ("Урт катетыг хоёр дахин авчээ. Гипотенуз нь богино катетаас хоёр дахин урт.", "The longer leg was doubled. The hypotenuse is twice the shorter leg.")),
            "BC": (v / r3, ("Урт катет өгсөн катетаас урт байх ёстой. $\\sqrt{3}$-аар үржүүлнэ.", "The longer leg must be longer than the given one. Multiply by $\\sqrt{3}$."))}[gv]
    step = {"AB": f"$BC = \\frac{{{L(v)}}}{{2}} = {L(x)}$, ", "AC": f"$BC = \\frac{{{L(v)}}}{{\\sqrt{{3}}}} = {L(x)}$, ", "BC": ""}[gv]
    last = f"$AC = {L(x)} \\cdot \\sqrt{{3}} = {L(val['AC'])}$" if ask == "AC" else f"$AB = 2 \\cdot {L(x)} = {L(val['AB'])}$"
    return PT(f"Зурагт $\\angle C = 90^\\circ$, $\\angle A = 30^\\circ$. ${ask}$-г олоорой.", f"In the figure $\\angle C = 90^\\circ$ and $\\angle A = 30^\\circ$. Find ${ask}$.",
              n(val[ask]), [(n(val[third]), "one-part", nm[third]), (n(slip[0]), "special", slip[1]), (n(v / r2 if gv == "AB" else v * r2), "special", ("$45^\\circ$ өнцөгтэй гурвалжны $\\sqrt{2}$-ыг хэрэглэжээ.", "That uses the $\\sqrt{2}$ of the triangle with $45^\\circ$."))],
              (f"$BC$ нь $30^\\circ$ өнцгийн эсрэг орших богино катет. {step}{last}.", f"$BC$ is the shorter leg, opposite $30^\\circ$. {step}{last}."),
              ("Аль тал $30^\\circ$ өнцгийн эсрэг оршиж байна вэ?", "Which side is opposite the $30^\\circ$ angle?"), [z(f"({val['AB']})*cos(pi/6)", val["AC"]), z(f"({val['AB']})*sin(pi/6)", val["BC"]), z(v, val[gv])], fig=fig)


@B.kind("compare", 1, [((3, 2 * r3, 4, r3), 3), ((5, 4, 3 * r3, 1), 1), ((2, r3, 5 * r3, r2), 4)])
def _(xs, bad):
    rows = [[f"${i}$", n(x), n(x * (r2 if i == bad else r3)), n(x * r3 if i == bad else 2 * x)] for i, x in enumerate(xs, 1)]
    t = [table([h, "$a$", "$b$", "$c$"], rows) for h in ("Дугаар", "Number")]
    x = sp.sympify(xs[bad - 1])
    return PT(f"Хүснэгтийн мөр бүр нэг тэгш өнцөгт гурвалжны $a < b < c$ талууд. Гурвынх нь өнцгүүд $30^\\circ$, $60^\\circ$, $90^\\circ$. Үлдсэн нэг гурвалжны дугаарыг бичээрэй.{t[0]}", f"Each row of the table gives the sides $a < b < c$ of a right triangle. Three of the triangles have angles $30^\\circ$, $60^\\circ$, $90^\\circ$. Write the number of the one that does not.{t[1]}",
              f"${bad}$", [(f"${i}$", "special", ("Энэ мөрөнд $c$ нь $a$-аас хоёр дахин урт тул өнцгүүд нь $30^\\circ$, $60^\\circ$, $90^\\circ$.", "In that row $c$ is twice $a$, so the angles are $30^\\circ$, $60^\\circ$, $90^\\circ$.")) for i in range(1, 5) if i != bad],
              (f"$30^\\circ$ өнцөгтэй бол $c = 2a$ байна. ${bad}$ дугаартай гурвалжинд $2a = {L(2*x)}$, харин $c = {L(x*r3)}$.", f"With an angle of $30^\\circ$ we need $c = 2a$. In triangle ${bad}$ we have $2a = {L(2*x)}$, but $c = {L(x*r3)}$."),
              ("Хамгийн богино ба хамгийн урт талыг л харьцуулахад хангалттай.", "It is enough to compare the shortest and the longest side."),
              [z(f"({x})**2+(({x})*sqrt(2))**2", 3 * x ** 2), f"Ne(simplify(({x})*sqrt(3)/({x})), 2)"])


@B.kind("multi-step", 2, [(3, "BH", "AB"), (4, "AH", "BC"), (6, "CH", "AB")])
def _(x, gv, ask):
    val = {"BH": x, "BC": 2 * x, "CH": x * r3, "AH": 3 * x, "AB": 4 * x, "AC": 2 * x * r3}
    P0 = {"A": (0, 0), "B": (8, 0), "H": (6, 0), "C": (6, 2 * 3 ** .5)}
    ok(an(P0["C"], P0["A"], P0["B"]), 90), ok(an(P0["A"], P0["C"], P0["B"]), 30)
    lab = lambda q: tx(val[q]) if q == gv else None
    fig = fg(P0, [seg("A", "H", lab("AH")), seg("H", "B", lab("BH")), seg("B", "C"), seg("C", "A"), seg("C", "H", lab("CH")), ang("C", "A", "B", right=True), ang("H", "A", "C", right=True), ang("A", "B", "C", "30°")], show="ABCH")
    oth = [q for q in ("BC", "AC", "AH", "CH", "AB") if q not in (gv, ask)][:3]
    rel = {"BH": f"$x = {x}$", "AH": f"$3x = {3*x}$, $x = {x}$", "CH": f"$x\\sqrt{{3}} = {L(val['CH'])}$, $x = {x}$"}[gv]
    return PT(f"Зурагт $\\angle ACB = 90^\\circ$, $\\angle A = 30^\\circ$, $CH$ нь өндөр, ${gv} = {L(val[gv])}$. ${ask}$-г олоорой.", f"In the figure $\\angle ACB = 90^\\circ$, $\\angle A = 30^\\circ$, $CH$ is an altitude and ${gv} = {L(val[gv])}$. Find ${ask}$.",
              n(val[ask]), [(n(val[q]), "one-part", that(q)) for q in oth],
              (f"$BH = x$ гэе. $\\angle BCH = 30^\\circ$ тул $BC = 2x$, $CH = x\\sqrt{{3}}$. Том гурвалжинд $AB = 2 \\cdot BC = 4x$, $AH = 3x$. {rel}, ${ask} = {L(val[ask])}$.", f"Let $BH = x$. Since $\\angle BCH = 30^\\circ$, $BC = 2x$ and $CH = x\\sqrt{{3}}$. In the large triangle $AB = 2 \\cdot BC = 4x$ and $AH = 3x$. {rel}, ${ask} = {L(val[ask])}$."),
              ("Гурван гурвалжин бүгд $30^\\circ$ өнцөгтэй. $BH = x$ гэж тэмдэглээрэй.", "All three triangles have an angle of $30^\\circ$. Let $BH = x$."),
              [z(f"({val['AB']})*sin(pi/6)*cos(pi/3)", x), z(f"({val['AB']})*cos(pi/6)**2", val["AH"]), z(f"({val['BC']})*sin(pi/3)", val["CH"])], fig=fig)


@B.kind("modelling", 2, [(20, 30, 60), (16, 45, 60), (12, 30, 45)])
def _(l, a, b):
    ha, hb = l * SIN[a], l * SIN[b]
    ans = X(hb - ha)
    P1, P2 = pol((0, 0), 6, a), pol((0, 0), 6, b)
    fig = fg({"O": (0, 0), "g": (6.6, 0), "P": P1, "Q": P2}, [seg("O", "g"), seg("O", "P", str(l)), seg("O", "Q", dashed=True), arc("O", 6, a, b, dashed=True, color="accent"), ang("O", "g", "P", f"{a}°")], show="OPQ", height=190)
    return PT(f"Краны ${l}$ м урт сум хэвтээ чиглэлтэй ${a}^\\circ$ өнцөг үүсгэж байв. Сумыг $OP$ байрлалаас $OQ$ руу өргөхөд өнцөг нь ${b}^\\circ$ болжээ. Сумны үзүүр хэдэн метрээр дээшилсэн бэ? Яг утгыг бичээрэй.", f"The arm of a crane is ${l}$ m long and makes an angle of ${a}^\\circ$ with the horizontal. It is raised from $OP$ to $OQ$, and the angle becomes ${b}^\\circ$. By how many meters does the tip rise? Give the exact value.",
              n(ans), [(n(hb), "one-part", ("Энэ нь $O$-оос дээш эцсийн өндөр. Эхний өндрийг хасна.", "That is the final height above $O$. Subtract the first height.")), (n(ha), "one-part", ("Энэ нь $O$-оос дээш эхний өндөр.", "That is the first height above $O$.")),
                       (n(hb + ha), "one-part", ("Хоёр өндрийг нэмжээ. Өөрчлөлт нь ялгавар.", "The two heights were added. The change is their difference."))],
              (f"Эцсийн өндөр ${l}\\sin {b}^\\circ = {L(hb)}$, эхнийх ${l}\\sin {a}^\\circ = {L(ha)}$. Ялгавар ${L(ans)}$ м.", f"The final height is ${l}\\sin {b}^\\circ = {L(hb)}$ and the first is ${l}\\sin {a}^\\circ = {L(ha)}$. The difference is ${L(ans)}$ m."),
              ("Байрлал бүрд үзүүр $O$-оос хэр өндөрт байгааг олоорой.", "Find how high the tip is above $O$ in each position."), [z(f"{l}*(sin(pi*{b}/180)-sin(pi*{a}/180))", ans)], fig=fig)


@B.kind("multi-step", 2, [(16, 1), (64, 2), (64, 3)])
def _(S, k):
    P0, objs = {"a0": (0.0, 0.0), "b0": (6.0, 0.0)}, []
    ia, ib = "a0", "b0"
    for i in range(k + 1):  # an equilateral triangle on the left of ia -> ib, then the next one on its altitude
        (ax, ay), (bx, by) = P0[ia], P0[ib]
        c, m = f"c{i}", f"m{i}"
        P0[c] = (ax + (bx - ax) / 2 - (by - ay) * 3 ** .5 / 2, ay + (by - ay) / 2 + (bx - ax) * 3 ** .5 / 2)
        ok(dist(P0[ia], P0[c]), dist(P0[ia], P0[ib]))
        kw = {"color": "accent"} if i == k else {}
        if i == k:
            objs.append(polygon(ia, ib, c, fill=True, color="accent"))
        objs += [*([seg(ia, ib)] if i == 0 else []), seg(ib, c, **kw), seg(c, ia, **kw)]
        if i < k:
            P0[m] = mid(P0[ia], P0[ib])
            objs += [seg(m, c), ang(m, ib, c, right=True)]
            ia, ib = c, m
    ans = S * Q(3, 4) ** k
    if k == 1:
        s0 = ("Адил талт гурвалжны өндрийг тал болгон шинэ адил талт гурвалжин байгуулав.", "A new equilateral triangle is built with the altitude of an equilateral triangle as its side.")
        s1, calc = ("шинэ", "new"), f"{S} \\cdot \\frac{{3}}{{4}}"
    else:
        s0 = (f"Адил талт гурвалжны өндрийг тал болгон шинэ адил талт гурвалжин байгуулав. Шинэ гурвалжны өндөр дээр мөн ингэж дараагийнхыг байгуулав. Ингээд нийт ${k}$ шинэ гурвалжин гарчээ.", f"A new equilateral triangle is built with the altitude of an equilateral triangle as its side. The next one is built on the altitude of the new triangle in the same way. In all ${k}$ new triangles are built.")
        s1, calc = ("сүүлчийн", "last"), f"{S} \\cdot \\left(\\frac{{3}}{{4}}\\right)^{k}"
    return PT(f"{s0[0]} Эхний гурвалжны талбай ${S}$. Зурагт будсан {s1[0]} гурвалжны талбайг олоорой.", f"{s0[1]} The first triangle has area ${S}$. Find the area of the {s1[1]} triangle, shaded in the figure.",
              n(ans), [(n(S * (r3 / 2) ** k), "special", ("Талууд $\\frac{\\sqrt{3}}{2}$ харьцаатай. Талбай нь энэ харьцааны квадратаар өөрчлөгдөнө.", "The sides are in the ratio $\\frac{\\sqrt{3}}{2}$. Areas change by the square of that ratio.")),
                       (n(Q(S, 2 ** k)), "special", ("Шинэ гурвалжин өмнөхийн хагас биш. Талуудынх нь харьцааг олоорой.", "The new triangle is not half of the one before. Find the ratio of the sides.")),
                       (n(ans * Q(3, 4)), "one-part", ("Нэг алхам илүү хийжээ.", "One step too many was made."))],
              (f"Тал $a$ бол өндөр $\\frac{{a\\sqrt{{3}}}}{{2}}$. Талбай алхам бүрд $\\left(\\frac{{\\sqrt{{3}}}}{{2}}\\right)^2 = \\frac{{3}}{{4}}$ гэсэн тоогоор үржигдэнэ. ${calc} = {L(ans)}$.", f"For side $a$ the altitude is $\\frac{{a\\sqrt{{3}}}}{{2}}$. At each step the area is multiplied by $\\left(\\frac{{\\sqrt{{3}}}}{{2}}\\right)^2 = \\frac{{3}}{{4}}$. ${calc} = {L(ans)}$."),
              ("Бүх адил талт гурвалжин төстэй. Талуудын харьцаа хэд вэ?", "All equilateral triangles are similar. What is the ratio of the sides?"), [z(f"{S}*sin(pi/3)**{2*k}", ans)], fig=fg(P0, objs, height=190))


ASN = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


@B.kind("explain", 2, [(0, "s"), (1, "a"), (2, "n")])
def _(i, r):
    cl = [("Тэгш өнцөгт гурвалжны нэг тал нөгөө нэг талаасаа хоёр дахин урт бол $30^\\circ$ өнцөгтэй.", "If one side of a right triangle is twice another side, the triangle has an angle of $30^\\circ$."),
          ("Тэгш өнцөгт гурвалжны гипотенузад татсан медиан нэг катеттай нь тэнцүү бол $30^\\circ$ өнцөгтэй.", "If the median to the hypotenuse of a right triangle is equal to one of the legs, the triangle has an angle of $30^\\circ$."),
          ("$30^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжны гурван талын урт бүгд натурал тоо байна.", "The three sides of a right triangle with an angle of $30^\\circ$ are all natural numbers.")][i]
    why = [("Гипотенуз катетаас хоёр дахин урт бол үнэн. Харин катетууд нь $1$ ба $2$ байж болно. Тэгвэл гипотенуз $\\sqrt{5}$, $30^\\circ$ өнцөг байхгүй.", "It is true when the hypotenuse is twice a leg. But the legs can be $1$ and $2$. Then the hypotenuse is $\\sqrt{5}$ and there is no angle of $30^\\circ$."),
           ("Энэ медиан гипотенузын хагастай тэнцүү. Тэгэхээр тэр катет гипотенузын хагас болж, эсрэг орших өнцөг нь $30^\\circ$.", "This median is half of the hypotenuse. So that leg is half of the hypotenuse, and the angle opposite it is $30^\\circ$."),
           ("Богино катет $x$ бол урт катет $x\\sqrt{3}$. $x$ натурал тоо бол $x\\sqrt{3}$ иррационал тоо.", "If the shorter leg is $x$, the longer leg is $x\\sqrt{3}$. When $x$ is a natural number, $x\\sqrt{3}$ is irrational.")][i]
    fb = [("Хоёр талын урт нь катет ч, гипотенуз ч байж болно. Хоёр тохиолдлыг шалгаарай.", "The longer of the two sides may be a leg or the hypotenuse. Check both cases."), ("Медианыг гипотенузтай харьцуулаарай.", "Compare the median with the hypotenuse."), ("Урт катет богиноосоо хэд дахин урт вэ?", "How many times the shorter leg is the longer leg?")][i]
    ck = [["Ne(tan(pi/6), Rational(1,2))", "Eq(sin(pi/6), Rational(1,2))"], ["Eq(asin(Rational(1,2)), pi/6)"], ["Eq(tan(pi/3), sqrt(3))", "Ne(floor(sqrt(3)), sqrt(3))"]][i]
    return PT(f"«{cl[0]}» Энэ өгүүлбэр үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурвын аль үед нь үнэн бэ? Тэр үгийг бичээрэй.", f"“{cl[1]}” Is this statement true always, sometimes or never? Write that word.",
              ASN[r], [(ASN[q], "test-it", fb) for q in "asn" if q != r] + [(("тодорхойлох боломжгүй", "cannot be decided"), "test-it", fb)], why, fb, ck)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Яг утгын хүснэгт", "The table of exact values"),
         ("$0^\\circ$, $30^\\circ$, $45^\\circ$, $60^\\circ$, $90^\\circ$ өнцгийн яг утгыг ашиглаарай. Хариуны хуваарьт язгуур үлдээхгүй.", "Use the exact values for $0^\\circ$, $30^\\circ$, $45^\\circ$, $60^\\circ$ and $90^\\circ$. Leave no root in a denominator."),
         ("Синус, косинус, тангенсийн яг утгыг санаж, хоёр тийш нь хэрэглэх.", "Know the exact values of sine, cosine and tangent and use them in both directions."),
         bi(("$n = 0, 1, 2, 3, 4$ үед $\\frac{\\sqrt{n}}{2}$ нь синусын утгууд, косинус эсрэг дарааллаар, $~\\alpha = \\frac{\\sin \\alpha}{\\cos \\alpha}$.", "For $n = 0, 1, 2, 3, 4$ the sines are $\\frac{\\sqrt{n}}{2}$, the cosines are the same in reverse order, and $~\\alpha = \\frac{\\sin \\alpha}{\\cos \\alpha}$.")))


@C.kind("stripped-drill", 1, [("\\cos", 60, 1), ("\\sin", 60, 3), ("\\cos", 0, 4)])
def _(f, a, m):
    at = {0: 0, 1: 30, 2: 45, 3: 60, 4: 90}
    why = f"${f} {a}^\\circ = {L((SIN if f == chr(92) + 'sin' else COS)[a])} = \\frac{{\\sqrt{{{m}}}}}{{2}}$, $n = {m}$."
    return PT(f"$0^\\circ$, $30^\\circ$, $45^\\circ$, $60^\\circ$, $90^\\circ$ өнцгийн синус, косинус бүрийг $\\frac{{\\sqrt{{n}}}}{{2}}$ хэлбэрээр бичиж болно. ${f} {a}^\\circ = \\frac{{\\sqrt{{n}}}}{{2}}$ бол $n$ хэд вэ?", f"Every sine and cosine of $0^\\circ$, $30^\\circ$, $45^\\circ$, $60^\\circ$ and $90^\\circ$ can be written as $\\frac{{\\sqrt{{n}}}}{{2}}$. Find $n$ if ${f} {a}^\\circ = \\frac{{\\sqrt{{n}}}}{{2}}$.",
              f"${m}$", [(f"${q}$", "swap", (f"$n = {q}$ үед гарах тоо нь $\\sin {at[q]}^\\circ$ буюу $\\cos {90-at[q]}^\\circ$.", f"For $n = {q}$ the number is $\\sin {at[q]}^\\circ$, which is also $\\cos {90-at[q]}^\\circ$.")) for q in dict.fromkeys((4 - m, 2, 1, 3, 0)) if q != m],
              (why, why), ("Эхлээд яг утгыг нь бичээд, хуваарийг $2$ болгоорой.", "Write the exact value first and make the denominator $2$."), [z(f"{f[1:]}(pi*{a}/180)", sp.sqrt(m) / 2)])


@C.kind("find-the-mistake", 1, [("cos", 30, Q(1, 2)), ("tan", 30, r3), ("sin", 45, r2)])
def _(f, a, shown):
    T = {"sin": SIN, "cos": COS, "tan": TAN}
    nm = {"sin": "\\sin \\alpha", "cos": "\\cos \\alpha", "tan": "~\\alpha"}
    t = table(["$\\alpha$", "$30^\\circ$", "$45^\\circ$", "$60^\\circ$"], [[f"${nm[q]}$", *[n(shown if (q, b) == (f, a) else T[q][b]) for b in (30, 45, 60)]] for q in T])
    ans = T[f][a]
    fb = {"cos": [(Q(1, 2), "swap", ("Энэ нь хүснэгт дэх буруу утга. $\\cos 60^\\circ = \\frac{1}{2}$.", "That is the wrong value in the table. $\\cos 60^\\circ = \\frac{1}{2}$.")), (r2 / 2, "swap", that("\\cos 45^\\circ")), (r3 / 3, "swap", that("~30^\\circ"))],
          "tan": [(r3, "swap", ("Энэ нь хүснэгт дэх буруу утга. $~60^\\circ = \\sqrt{3}$.", "That is the wrong value in the table. $~60^\\circ = \\sqrt{3}$.")), (1, "swap", that("~45^\\circ")), (r3 / 2, "swap", that("\\cos 30^\\circ"))],
          "sin": [(r2, "wrong-way", ("Энэ нь хүснэгт дэх буруу утга. Синус $1$-ээс их байж болохгүй.", "That is the wrong value in the table. A sine cannot be greater than $1$.")), (Q(1, 2), "swap", that("\\sin 30^\\circ")), (1, "swap", that("~45^\\circ"))]}[f]
    sides = {"cos": "\\frac{x\\sqrt{3}}{2x}", "tan": "\\frac{x}{x\\sqrt{3}}", "sin": "\\frac{x}{x\\sqrt{2}}"}[f]
    q = nm[f].replace("\\alpha", f"{a}^\\circ")
    return PT(f"Хүснэгтийн яг нэг утга буруу. Түүний оронд байх зөв утгыг бичээрэй.{t}", f"Exactly one value in the table is wrong. Write the correct value that belongs in its place.{t}",
              n(ans), [(n(v), tg, w) for v, tg, w in fb], (f"Буруу утга нь ${q}$. Онцгой гурвалжны талуудаас ${q} = {sides} = {L(ans)}$.", f"The wrong value is ${q}$. From the sides of the special triangle, ${q} = {sides} = {L(ans)}$."),
              ("Синус өсөж, косинус буурах ёстой. Тангенсийг синус, косинусаас шалгаарай.", "The sines must grow and the cosines must fall. Check the tangents from the sines and cosines."), [z(f"{f}(pi*{a}/180)", ans), f"Ne(simplify({f}(pi*{a}/180)-({shown})), 0)"])


@C.kind("reverse", 1, [("4\\cos^2 \\alpha", 3, 30, lambda a: 4 * COS[a] ** 2, "4*cos(T)**2", "\\cos \\alpha = \\frac{\\sqrt{3}}{2}"), ("2\\sin^2 \\alpha", 1, 45, lambda a: 2 * SIN[a] ** 2, "2*sin(T)**2", "\\sin \\alpha = \\frac{\\sqrt{2}}{2}"), ("~^2 \\alpha", 3, 60, lambda a: TAN[a] ** 2, "tan(T)**2", "~\\alpha = \\sqrt{3}")])
def _(ex, v, a, f, s, st):
    return PT(f"$\\alpha$ нь хурц өнцөг, ${ex} = {v}$. $\\alpha$ хэдэн градус вэ?", f"$\\alpha$ is an acute angle and ${ex} = {v}$. How many degrees is $\\alpha$?",
              g(a), [(g(b), "swap", (f"$\\alpha = {b}^\\circ$ үед зүүн тал ${L(f(b))}$ болно.", f"For $\\alpha = {b}^\\circ$ the left side is ${L(f(b))}$.")) for b in (60, 30, 45, 0) if b != a],
              (f"$\\alpha$ хурц тул утга нь эерэг. ${st}$, $\\alpha = {a}^\\circ$.", f"$\\alpha$ is acute, so the value is positive. ${st}$, $\\alpha = {a}^\\circ$."),
              ("Эхлээд квадратыг олоод язгуур аваарай.", "Find the square first, then take the root."), [f"Eq({s.replace('T', f'pi*{a}/180')}, {v})"])


@C.kind("compare", 2, [(("\\sin 45^\\circ", "\\cos 60^\\circ", "~30^\\circ"), ("sin(pi/4)", "cos(pi/3)", "tan(pi/6)")), (("\\cos 45^\\circ", "~30^\\circ", "\\sin^2 60^\\circ"), ("cos(pi/4)", "tan(pi/6)", "sin(pi/3)**2")), (("2\\cos 30^\\circ", "~45^\\circ", "2\\sin 45^\\circ"), ("2*cos(pi/6)", "tan(pi/4)", "2*sin(pi/4)"))])
def _(t, s):
    v = [sp.sympify(x) for x in s]
    a, b, c = sorted(range(3), key=lambda i: float(v[i]))
    ch = lambda *p: "$" + " < ".join(t[i] for i in p) + "$"
    sq = ", ".join(n(x ** 2) for x in v)
    fb = ("Утга бүрийн квадратыг олж жишээрэй. Бүгд эерэг тул дараалал нь хадгалагдана.", "Compare the squares of the values. All are positive, so the order stays the same.")
    return PT(f"${t[0]}$, ${t[1]}$, ${t[2]}$ утгуудыг багаас нь их рүү $<$ тэмдгээр холбож бичээрэй. Тооны машин хэрэглэхгүй.", f"Write ${t[0]}$, ${t[1]}$, ${t[2]}$ in increasing order, joined by $<$ signs. Do not use a calculator.",
              ch(a, b, c), [(ch(*p), "test-it", fb) for p in ((b, a, c), (a, c, b), (c, a, b))],
              (f"Өгсөн дарааллаар нь квадратуудыг бичвэл {sq}. Тиймээс {ch(a, b, c)}.", f"In the given order the squares are {sq}. So {ch(a, b, c)}."),
              ("Яг утгуудыг бичээд квадрат зэрэгт дэвшүүлээрэй.", "Write the exact values and square them."), [f"{s[a]} < {s[b]}", f"{s[b]} < {s[c]}"])


@C.kind("find-the-mistake", 2, [("\\sin 45^\\circ + \\sin 30^\\circ", "\\frac{\\sqrt{2}}{2} + \\frac{\\sqrt{1}}{2} = \\frac{\\sqrt{3}}{2}", r3 / 2, r2 / 2, Q(1, 2), "sin(pi/4)+sin(pi/6)"),
                                ("\\cos 45^\\circ + \\cos 30^\\circ", "\\frac{\\sqrt{2}}{2} + \\frac{\\sqrt{3}}{2} = \\frac{\\sqrt{5}}{2}", sp.sqrt(5) / 2, r2 / 2, r3 / 2, "cos(pi/4)+cos(pi/6)"),
                                ("~60^\\circ + 2\\sin 45^\\circ", "\\sqrt{3} + \\sqrt{2} = \\sqrt{5}", sp.sqrt(5), r3, r2, "tan(pi/3)+2*sin(pi/4)")])
def _(ex, bad, his, u, v, s):
    ans, halves = X(u + v), ex[0] == "\\"
    last = (n(2 * ans), "one-part", ("Хуваарь дахь $2$-ыг орхижээ.", "The denominator $2$ was dropped.")) if halves else (n(r3 + 2 * r2), "one-part", ("$2\\sin 45^\\circ = 2 \\cdot \\frac{\\sqrt{2}}{2} = \\sqrt{2}$.",) * 2)
    if halves:
        body = (f"Язгуур дорх тоонуудыг нэмж болохгүй. ${ex} = {L(u)} + {L(v)} = {L(ans)}$.", f"The numbers under the roots cannot be added. ${ex} = {L(u)} + {L(v)} = {L(ans)}$.")
    else:
        body = (f"Язгуур дорх тоонуудыг нэмж болохгүй. ${ex} = {L(ans)}$. Цааш хялбарчлагдахгүй.", f"The numbers under the roots cannot be added. ${ex} = {L(ans)}$. This does not simplify further.")
    return PT(f"Номин ${ex} = {bad}$ гэж бодсон нь буруу. Илэрхийллийн зөв яг утгыг бичээрэй.", f"Nomin writes ${ex} = {bad}$, which is wrong. Write the correct exact value of the expression.",
              n(ans), [(n(his), "root-sum"), (n(u * v), "wrong-way", ("Хоёр утгыг нэмэхийн оронд үржүүлжээ.", "The two values were multiplied, not added.")), last],
              body, ("$\\sqrt{4} + \\sqrt{9}$ ба $\\sqrt{13}$ тэнцүү юу?", "Is $\\sqrt{4} + \\sqrt{9}$ equal to $\\sqrt{13}$?"), [z(s, ans)])


@C.kind("recall", 2, [("\\frac{~\\alpha}{2\\sin \\alpha - 1}", 30, "2\\sin \\alpha = 1", "2*sin(pi/6)-1", 60), ("\\frac{1}{~\\alpha - \\sqrt{3}}", 60, "~\\alpha = \\sqrt{3}", "tan(pi/3)-sqrt(3)", 30), ("\\frac{~\\alpha}{1 - 2\\cos^2 \\alpha}", 45, "2\\cos^2 \\alpha = 1", "1-2*cos(pi/4)**2", 60)])
def _(ex, a, eq, s, other):
    pr = lambda *x: ", ".join(g(q) for q in x)
    return PT(f"$\\alpha$ нь $0^\\circ$, $30^\\circ$, $45^\\circ$, $60^\\circ$, $90^\\circ$ гэсэн утга авна. $\\alpha$-гийн ямар утганд ${ex}$ илэрхийлэл тодорхойлогдохгүй вэ? Ийм бүх өнцгийг бичээрэй.", f"$\\alpha$ can be $0^\\circ$, $30^\\circ$, $45^\\circ$, $60^\\circ$ or $90^\\circ$. For what values of $\\alpha$ is ${ex}$ undefined? Write all such angles.",
              pr(a, 90), [(pr(a), "undefined", ("$~90^\\circ$ утгатай юу? $\\cos 90^\\circ = 0$.", "Does $~90^\\circ$ have a value? $\\cos 90^\\circ = 0$.")), (pr(90), "undefined", ("Бутархайн хуваарь ямар өнцөгт тэг болохыг бас шалгаарай.", "Check as well for what angle the denominator of the fraction is zero.")),
                          (pr(other, 90), "undefined", (f"$\\alpha = {other}^\\circ$ үед хуваарь тэг биш. ${eq}$ болох өнцгийг олоорой.", f"For $\\alpha = {other}^\\circ$ the denominator is not zero. Find the angle with ${eq}$."))],
              (f"$~90^\\circ$ тодорхойлогдохгүй. Мөн хуваарь тэг байж болохгүй. ${eq}$ нь $\\alpha = {a}^\\circ$ үед биелнэ.", f"$~90^\\circ$ is undefined. Also the denominator must not be zero, and ${eq}$ holds for $\\alpha = {a}^\\circ$."),
              ("Хоёр зүйлийг шалгаарай: тангенс өөрөө утгатай юу, хуваарь тэг болох уу?", "Check two things: does the tangent itself have a value, and can the denominator be zero?"), [f"Eq({s}, 0)", "Eq(cos(pi/2), 0)"])


@C.kind("figure", 2, [(6, "base", 120), (10, "height", 90), (8, "height", 60)])
def _(s, gv, top):
    half = top // 2
    b, h = 2 * s * SIN[half], s * COS[half]
    P0 = {"B": (-float(b) / 2, 0), "C": (float(b) / 2, 0), "A": (0, float(h)), "H": (0, 0)}
    ok(dist(P0["A"], P0["B"]), s), ok(an(P0["A"], P0["B"], P0["C"]), top)
    if gv == "base":
        P0.pop("H")
        fig = fg(P0, [seg("A", "B", str(s)), seg("A", "C", str(s)), seg("B", "C", tx(b))], show="ABC", height=160)
        g1, g2 = (f"$BC = {L(b)}$",) * 2
        st = f"\\sin \\angle BAH = \\frac{{{L(b/2)}}}{{{s}}} = {L(SIN[half])}"
    else:
        fig = fg(P0, [seg("A", "B", str(s)), seg("A", "C", str(s)), seg("B", "H"), seg("H", "C"), seg("A", "H", tx(h)), ang("H", "A", "C", right=True)], show="ABCH", height=180)
        g1, g2 = f"$BC$ талд буулгасан өндөр $AH = {L(h)}$", f"the altitude to $BC$ is $AH = {L(h)}$"
        st = f"\\cos \\angle BAH = \\frac{{{L(h)}}}{{{s}}} = {L(COS[half])}"
    fb = lambda q: (g(q), "swap", (f"Тийм бол өнцгийн хагас нь {g(q/2)} байх ёстой. Хагас гурвалжны харьцааг хүснэгттэй дахин тулгаарай.", f"Then half of the angle would be {g(q/2)}. Compare the ratio in half of the triangle with the table again."))
    return PT(f"$ABC$ гурвалжинд $AB = AC = {s}$, {g1}. $\\angle BAC$ хэдэн градус вэ?", f"In triangle $ABC$, $AB = AC = {s}$ and {g2}. How many degrees is $\\angle BAC$?",
              g(top), [(g(half), "one-part", ("Энэ нь $\\angle BAC$ өнцгийн хагас.", "That is half of $\\angle BAC$.")), *[fb(q) for q in (90, 60, 120) if q not in (top, half)]] + [fb(150)],
              (f"$AH$ өндөр суурь ба оройн өнцгийг таллан хуваана. ${st}$, $\\angle BAH = {half}^\\circ$, $\\angle BAC = {top}^\\circ$.", f"The altitude $AH$ halves the base and the apex angle. ${st}$, so $\\angle BAH = {half}^\\circ$ and $\\angle BAC = {top}^\\circ$."),
              ("$A$ оройгоос буулгасан өндөр гурвалжныг хоёр тэнцүү хэсэгт хуваана. Нэгийг нь авч үзээрэй.", "The altitude from $A$ cuts the triangle into two congruent parts. Look at one of them."), [z(f"2*{s}*sin(pi*{half}/180)", b), z(f"{s}*cos(pi*{half}/180)", h)], fig=fig)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Яг утгатай илэрхийлэл", "Expressions with exact values"),
         ("Яг утгуудыг орлуулж, язгуурыг хялбарчлаарай. Хариунд хуваарь дахь язгуурыг арилгана.", "Put in the exact values and simplify the roots. Leave no root in a denominator."),
         ("Яг утгатай илэрхийллийг хялбарчилж, хуваарийг иррационалаас чөлөөлөх.", "Simplify expressions with exact values and rationalize denominators."),
         ("$\\frac{1}{\\sqrt{a} - \\sqrt{b}} = \\frac{\\sqrt{a} + \\sqrt{b}}{a - b}$, $a$ ба $b$ ялгаатай эерэг тоо.", "$\\frac{1}{\\sqrt{a} - \\sqrt{b}} = \\frac{\\sqrt{a} + \\sqrt{b}}{a - b}$ for different positive numbers $a$ and $b$."))


@D.kind("direct", 1, [("\\frac{6}{\\sin 60^\\circ} + \\frac{2}{~30^\\circ}", 6, SIN[60], 2, TAN[30], 1, "6/sin(pi/3)+2/tan(pi/6)"), ("\\frac{8}{\\cos 45^\\circ} - \\frac{3}{\\sin 45^\\circ}", 8, COS[45], 3, SIN[45], -1, "8/cos(pi/4)-3/sin(pi/4)"), ("\\frac{9}{~60^\\circ} + \\frac{3}{\\cos 30^\\circ}", 9, TAN[60], 3, COS[30], 1, "9/tan(pi/3)+3/cos(pi/6)")])
def _(ex, p, u, q, v, s, ck):
    x, y = X(p / u), X(q / v)
    ans = X(x + s * y)
    sm = f"${L(x)} {'+' if s > 0 else '-'} {L(y)} = {L(ans)}$"
    return PT(f"${ex}$ илэрхийллийн яг утгыг олоорой.", f"Find the exact value of ${ex}$.",
              n(ans), [(n(p * u + s * q * v), "wrong-way", ("Хуваахын оронд үржүүлжээ.", "The values were multiplied in place of dividing.")), (n(x), "one-part", ("Энэ нь зөвхөн эхний бутархай.", "That is only the first fraction.")), (n(y), "one-part", ("Энэ нь зөвхөн хоёр дахь бутархай.", "That is only the second fraction."))],
              (f"Эхний бутархай ${L(x)}$, хоёр дахь нь ${L(y)}$. {sm}.", f"The first fraction is ${L(x)}$ and the second is ${L(y)}$. {sm}."),
              ("Бутархай бүрийг тусад нь хялбарчлаарай. Хүртвэр, хуваарийг ижил язгуураар үржүүлнэ.", "Simplify each fraction by itself. Multiply top and bottom by the same root."), [z(ck, ans)])


@D.kind("direct", 2, [("~60^\\circ", "~45^\\circ", r3, 1, "tan(pi/3)", "tan(pi/4)"), ("\\sin 60^\\circ", "\\sin 45^\\circ", r3 / 2, r2 / 2, "sin(pi/3)", "sin(pi/4)"), ("\\cos 30^\\circ", "\\cos 60^\\circ", r3 / 2, Q(1, 2), "cos(pi/6)", "cos(pi/3)")])
def _(a, b, u, v, s, t):
    u, v = sp.sympify(u), sp.sympify(v)
    ans = X(u ** 2 - v ** 2)
    return PT(f"$({a} + {b})({a} - {b})$ үржвэрийн яг утгыг олоорой.", f"Find the exact value of the product $({a} + {b})({a} - {b})$.",
              n(ans), [(n(u ** 2 + v ** 2), "wrong-way", ("Квадратуудыг нэмжээ. $(a + b)(a - b) = a^2 - b^2$.", "The squares were added. $(a + b)(a - b) = a^2 - b^2$.")), (n((u - v) ** 2), "wrong-way", ("Энэ нь ялгаврын квадрат. Хаалтуудын тэмдэг ялгаатай байна.", "That is the square of the difference. The two brackets have different signs.")), (n(u - v), "one-part", ("Энэ нь зөвхөн хоёр дахь хаалтын утга.", "That is only the value of the second bracket."))],
              (f"$(a + b)(a - b) = a^2 - b^2$ томьёогоор ${L(u**2)} - {L(v**2)} = {L(ans)}$.", f"By the formula $(a + b)(a - b) = a^2 - b^2$ we get ${L(u**2)} - {L(v**2)} = {L(ans)}$."),
              ("Үржүүлэхээс өмнө квадратуудын ялгаврын томьёог санаарай.", "Before multiplying out, think of the difference of two squares."), [z(f"({s}+{t})*({s}-{t})", ans)])


@D.kind("reverse", 2, [("a \\cdot ~30^\\circ - 2\\sin 60^\\circ = ~60^\\circ", 6, [(0, "Хоёр дахь гишүүнийг баруун тал руу шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "The second term changes its sign when it goes to the right side."), (2, "Сүүлийн алхамд $\\sqrt{3}$-т хуваажээ. $~30^\\circ$ утганд хуваах нь $\\sqrt{3}$-аар үржүүлэхтэй адил.", "The last step divided by $\\sqrt{3}$. Dividing by $~30^\\circ$ is the same as multiplying by $\\sqrt{3}$."), (Q(9, 2), "$2\\sin 60^\\circ$ гишүүний $2$ үржигдэхүүнийг орхижээ.", "The factor $2$ of $2\\sin 60^\\circ$ was dropped.")], "\\frac{a\\sqrt{3}}{3} - \\sqrt{3} = \\sqrt{3}", "\\frac{a\\sqrt{3}}{3} = 2\\sqrt{3}", "{a}*tan(pi/6)-2*sin(pi/3)-tan(pi/3)"),
                      ("a\\sin^2 45^\\circ - ~^2 60^\\circ = 2\\cos 60^\\circ", 8, [(-4, "$~^2 60^\\circ$ гишүүнийг баруун тал руу шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "The term $~^2 60^\\circ$ changes its sign when it goes to the right side."), (4 * r2, "Синусыг квадрат зэрэгт дэвшүүлээгүй байна.", "The sine was not squared."), (2, "Сүүлийн алхамд $\\frac{1}{2}$-д хуваахын оронд $\\frac{1}{2}$-ээр үржүүлжээ.", "The last step multiplied by $\\frac{1}{2}$ in place of dividing by $\\frac{1}{2}$.")], "\\frac{a}{2} - 3 = 1", "\\frac{a}{2} = 4", "{a}*sin(pi/4)**2-tan(pi/3)**2-2*cos(pi/3)"),
                      ("a\\cos 30^\\circ \\cdot ~60^\\circ + \\sin 30^\\circ = 5", 3, [(Q(11, 3), "$\\sin 30^\\circ$ гишүүнийг баруун тал руу шилжүүлэхэд тэмдэг нь өөрчлөгдөнө.", "The term $\\sin 30^\\circ$ changes its sign when it goes to the right side."), (Q(9, 2), "$a$-ийн коэффициентэд хуваагаагүй байна.", "The division by the coefficient of $a$ is missing."), (9, "$~60^\\circ$-ын оронд $~30^\\circ$-ын утгыг авчээ.", "The value of $~30^\\circ$ was used for $~60^\\circ$.")], "\\frac{3a}{2} + \\frac{1}{2} = 5", "\\frac{3a}{2} = \\frac{9}{2}", "{a}*cos(pi/6)*tan(pi/3)+sin(pi/6)-5")])
def _(ex, a, wr, s1, s2, ck):
    return PT(f"${ex}$ тэнцэтгэл биелэх $a$ тоог олоорой.", f"Find the number $a$ for which ${ex}$.",
              n(a), [(n(v), "equation", (m, e)) for v, m, e in wr], (f"Утгуудыг орлуулбал ${s1}$. ${s2}$, $a = {a}$.", f"With the exact values, ${s1}$. ${s2}$, $a = {a}$."),
              ("Эхлээд бүх яг утгыг орлуулж, $a$-тай гишүүнийг нэг талд ганцааранг нь үлдээгээрэй.", "Put in all the exact values first, then leave the term with $a$ alone on one side."), [f"Eq(simplify({ck.format(a=a)}), 0)"])


@D.kind("recall", 2, [("4\\sin 45^\\circ", "6\\cos 30^\\circ", 8, 27, "4*sin(pi/4)", "6*cos(pi/6)"), ("2~60^\\circ", "10\\cos 45^\\circ", 12, 50, "2*tan(pi/3)", "10*cos(pi/4)"), ("10\\sin 60^\\circ", "20\\sin 45^\\circ", 75, 200, "10*sin(pi/3)", "20*sin(pi/4)")])
def _(a, b, p, q, s, t):
    lo, hi = math.isqrt(p) + 1, math.isqrt(q)
    k = hi - lo + 1
    lst = ", ".join(f"${i}$" for i in range(lo, hi + 1))
    return PT(f"${a} < m < {b}$ байх натурал $m$ тоо хэд байна вэ? Тооны машин хэрэглэхгүй.", f"How many natural numbers $m$ satisfy ${a} < m < {b}$? Do not use a calculator.",
              f"${k}$", [(f"${q - p - 1}$", "root-sum", (f"${p}$ ба ${q}$ хоёрын хоорондох тоог тоолжээ. Тэдний квадрат язгуурын хоорондохыг тоолно.", f"The numbers between ${p}$ and ${q}$ were counted. Count between their square roots.")), (f"${k + 1}$", "one-part", ("Нэг тоо илүү тоолжээ. Хоёр захыг квадратаар нь шалгаарай.", "One number too many was counted. Check both ends with squares.")), (f"${k - 1}$", "one-part", ("Нэг тоо дутуу байна. Хоёр захыг квадратаар нь шалгаарай.", "One number is missing. Check both ends with squares."))],
              (f"${a} = \\sqrt{{{p}}}$, ${b} = \\sqrt{{{q}}}$. ${(lo-1)**2} < {p} < {lo**2}$ ба ${hi**2} < {q} < {(hi+1)**2}$ тул тохирох тоонууд нь {lst}. Нийт ${k}$.", f"${a} = \\sqrt{{{p}}}$ and ${b} = \\sqrt{{{q}}}$. Since ${(lo-1)**2} < {p} < {lo**2}$ and ${hi**2} < {q} < {(hi+1)**2}$, the numbers are {lst}. There are ${k}$."),
              ("Хоёр захыг нэг язгуур хэлбэрт оруулаад бүтэн квадраттай жишээрэй.", "Write both ends as one square root and compare with perfect squares."), [z(f"({s})**2", p), z(f"({t})**2", q), f"Eq(floor({t})-floor({s}), {k})"])


@D.kind("open", 2, [(45, 60), (60, 30), (30, 45)])
def _(a, b):
    f = lambda x, y: sp.nsimplify(SIN[x] ** 2 + TAN[y] ** 2)
    v = f(a, b)
    allp = [(x, y) for x in (30, 45, 60) for y in (30, 45, 60)]
    assert sum(f(*p) == v for p in allp) == 1
    wr = [p for p in allp if p != (a, b) and p != (b, a) and (p[0] == a or p[1] == b)]
    one = f"${L(SIN[a]**2)} + {L(TAN[b]**2)} = {L(v)}$"
    return PT(f"$\\alpha$ ба $\\beta$ өнцөг тус бүр $30^\\circ$, $45^\\circ$, $60^\\circ$-ын аль нэг. $\\sin^2 \\alpha + ~^2 \\beta = {L(v)}$ бол $(\\alpha,\\ \\beta)$ хосыг олоорой.", f"Each of the angles $\\alpha$ and $\\beta$ is $30^\\circ$, $45^\\circ$ or $60^\\circ$. Find the pair $(\\alpha,\\ \\beta)$ if $\\sin^2 \\alpha + ~^2 \\beta = {L(v)}$.",
              f"$({a}^\\circ,\\ {b}^\\circ)$", [(f"$({x}^\\circ,\\ {y}^\\circ)$", "test-it", (f"Энэ хосын хувьд нийлбэр ${L(SIN[x]**2)} + {L(TAN[y]**2)} = {L(f(x, y))}$.", f"For this pair the sum is ${L(SIN[x]**2)} + {L(TAN[y]**2)} = {L(f(x, y))}$.")) for x, y in wr],
              (f"$\\sin^2 \\alpha$ нь $\\frac{{1}}{{4}}$, $\\frac{{1}}{{2}}$, $\\frac{{3}}{{4}}$, $~^2 \\beta$ нь $\\frac{{1}}{{3}}$, $1$, $3$ байж болно. Зөвхөн {one} тохирно.", f"$\\sin^2 \\alpha$ is $\\frac{{1}}{{4}}$, $\\frac{{1}}{{2}}$ or $\\frac{{3}}{{4}}$ and $~^2 \\beta$ is $\\frac{{1}}{{3}}$, $1$ or $3$. Only {one} fits."),
              ("Хоёр квадратын боломжит гурван утгыг тус тусад нь жагсаагаарай.", "List the three possible values of each square."), [f"Eq(sin(pi*{a}/180)**2+tan(pi*{b}/180)**2, {S_(v)})"])


@D.kind("direct", 3, [("\\sin 60^\\circ", "\\cos 60^\\circ", r3 / 2, Q(1, 2), "sin(pi/3)", "cos(pi/3)"), ("\\sin 45^\\circ", "\\sin 30^\\circ", r2 / 2, Q(1, 2), "sin(pi/4)", "sin(pi/6)"), ("\\cos 30^\\circ", "\\cos 45^\\circ", r3 / 2, r2 / 2, "cos(pi/6)", "cos(pi/4)")])
def _(a, b, u, v, s, t):
    ans = X(1 / (u - v))
    U, V = L(2 * u), L(2 * v)
    return PT(f"$\\frac{{1}}{{{a} - {b}}}$ бутархайн яг утгыг олоорой.", f"Find the exact value of $\\frac{{1}}{{{a} - {b}}}$.",
              n(ans), [(n(X(1 / u) - X(1 / v)), "root-sum", ("Ялгаврын урвууг хоёр урвуугийн ялгавраар сольж болохгүй.", "The reciprocal of a difference is not the difference of the reciprocals.")), (n(1 / (u + v)), "wrong-way", ("Хуваарийн тэмдгийг сольчихжээ. Энэ нь нийлбэрийн урвуу.", "The sign in the denominator was changed. That is the reciprocal of the sum.")), (n(ans / 2), "one-part", (f"Хуваарь нь $\\frac{{{U} - {V}}}{{2}}$ тул хуваахад хүртвэрт $2$ гарна.", f"The denominator is $\\frac{{{U} - {V}}}{{2}}$, so the division puts $2$ on top."))],
              (f"$\\frac{{1}}{{{a} - {b}}} = \\frac{{2}}{{{U} - {V}}}$. Хүртвэр, хуваарийг ${U} + {V}$ илэрхийллээр үржүүлбэл ${L(ans)}$.", f"$\\frac{{1}}{{{a} - {b}}} = \\frac{{2}}{{{U} - {V}}}$. Multiplying top and bottom by ${U} + {V}$ gives ${L(ans)}$."),
              ("Хуваарийг нэг бутархай болгоод, дараа нь хосмог илэрхийллээр үржүүлээрэй.", "Write the denominator as one fraction, then multiply by the conjugate."), [z(f"1/({s}-{t})", ans)])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Онцгой гурвалжинд задардаг дүрс", "Figures made of special triangles"),
          ("Өндөр эсвэл диагональ татаж онцгой гурвалжин гаргаарай. Хариуг яг утгаар нь, хуваарьт язгуургүй бичнэ.", "Draw an altitude or a diagonal to get special triangles. Give exact answers with no root in a denominator."),
          ("Дүрсийг $45^\\circ$, $30^\\circ$, $60^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжинд хувааж урт, талбайг олох.", "Cut a figure into right triangles with $45^\\circ$, $30^\\circ$ and $60^\\circ$ to find lengths and areas."),
          ("Нийтлэг талыг $x$ гэж авч, бусдыг $x$-ээр илэрхийлнэ.", "Call the shared side $x$ and write the other sides in terms of $x$."))


@E_.kind("figure", 1, [("hyp", 16), ("short", 6), ("leg", 15)])
def _(gv, v):
    s = X({"hyp": Q(v, 2), "short": v, "leg": v * r2 / r3}[gv])  # AD
    com, t = X(s * r3), X(s * r3 / r2)
    k = 4 / 3 ** .5
    P0 = {"A": (0, 0), "C": (4, 0), "D": (0, -k), "B": (2, 2)}
    ok(an(P0["C"], P0["A"], P0["D"]), 30), ok(an(P0["B"], P0["A"], P0["C"]), 90)
    lab = lambda q: str(v) if gv == q else None
    fig = fg(P0, [seg("A", "B", lab("leg")), seg("B", "C"), seg("C", "A"), seg("A", "D", lab("short")), seg("D", "C", lab("hyp")), ang("B", "A", "C", right=True), ang("A", "C", "D", right=True), ang("C", "A", "D", "30°"), ang("C", "B", "A", "45°")], show="ABCD", height=200)
    what = {"hyp": "CD", "short": "AD", "leg": "AB"}[gv]
    if gv != "leg":
        q, ans = "AB", t
        wr = [(com, "one-part", that("AC")), (com * r2, "wrong-way", ("$AC$ нь $ABC$ гурвалжны гипотенуз. $\\sqrt{2}$-т хуваана.", "$AC$ is the hypotenuse of triangle $ABC$. Divide by $\\sqrt{2}$.")), (com / 2, "special", ("$45^\\circ$ өнцөгтэй гурвалжны катет гипотенузын хагас биш.", "In the triangle with $45^\\circ$ a leg is not half of the hypotenuse."))]
        st = (f"$AD = {L(s)}$, " if gv == "hyp" else "") + f"$AC = AD \\cdot \\sqrt{{3}} = {L(com)}$, $AB = \\frac{{AC}}{{\\sqrt{{2}}}} = {L(t)}$."
    else:
        q, ans = "AD", s
        wr = [(com, "one-part", that("AC")), (com * r3, "wrong-way", ("$AC$ нь урт катет. Богино катет олохдоо $\\sqrt{3}$-т хуваана.", "$AC$ is the longer leg. Divide by $\\sqrt{3}$ to get the shorter one.")), (com / 2, "special", ("Урт катетыг хоёр хуваажээ. $\\sqrt{3}$-т хуваана.", "The longer leg was halved. Divide by $\\sqrt{3}$."))]
        st = f"$AC = AB \\cdot \\sqrt{{2}} = {L(com)}$, $AD = \\frac{{AC}}{{\\sqrt{{3}}}} = {L(s)}$."
    return PT(f"$45^\\circ$ өнцөгтэй ба $30^\\circ$ өнцөгтэй хоёр гурвалжин шугамыг $AC$ талаар нь зурагт үзүүлснээр нийлүүлэв. $\\angle ABC = \\angle CAD = 90^\\circ$, ${what} = {v}$. ${q}$-г олоорой.", f"Two set squares, one with an angle of $45^\\circ$ and one with an angle of $30^\\circ$, are joined along $AC$ as in the figure. $\\angle ABC = \\angle CAD = 90^\\circ$ and ${what} = {v}$. Find ${q}$.",
              n(ans), [(n(a), b, c) for a, b, c in wr], (st, st), ("Эхлээд хоёр гурвалжны нийтлэг $AC$ талыг олоорой.", "First find $AC$, the side the two triangles share."),
              [z(f"({s})*tan(pi/3)", com), z(f"({com})*cos(pi/4)", t), z(v, {"hyp": 2 * s, "short": s, "leg": t}[gv])], fig=fig)


@E_.kind("multi-step", 1, [(8, 30, 45, 5), (6, 45, 60, 4), (12, 60, 30, 3)])
def _(l, a, b, top):
    h, x = X(l * SIN[a]), X(l * COS[a])
    y = X(h / TAN[b])
    ans = X(x + top + y)
    fx, fh = float(x), float(h)
    P0 = {"A": (0, 0), "B": (fx, fh), "C": (fx + top, fh), "D": (float(ans), 0)}
    ok(an(P0["D"], P0["A"], P0["C"]), b), ok(dist(P0["A"], P0["B"]), l)
    fig = fg(P0, [seg("A", "B", str(l)), seg("B", "C", str(top)), seg("C", "D"), seg("D", "A"), ang("A", "B", "D", f"{a}°"), ang("D", "C", "A", f"{b}°")], show="ABCD", height=170)
    yy = f"\\frac{{{L(h)}}}{{~{b}^\\circ}}"
    return PT(f"$ABCD$ трапецын суурь нь $AD$ ба $BC$. $AB = {l}$, $BC = {top}$, $\\angle A = {a}^\\circ$, $\\angle D = {b}^\\circ$. $AD$ суурийг олоорой.", f"Trapezoid $ABCD$ has bases $AD$ and $BC$. $AB = {l}$, $BC = {top}$, $\\angle A = {a}^\\circ$ and $\\angle D = {b}^\\circ$. Find the base $AD$.",
              n(ans), [(n(x + top + h * TAN[b]), "special", (f"$D$ оройтой гурвалжинд налсан ба эсрэг катетыг сольжээ. Налсан катет нь ${yy}$.", f"In the triangle at $D$ the opposite and adjacent legs were swapped. The adjacent leg is ${yy}$.")),
                       (n(x + top), "one-part", ("$D$ оройтой гурвалжны катет дутуу байна.", "The leg of the triangle at $D$ is missing.")), (n(x + y), "one-part", ("$BC$-тэй тэнцүү дундах хэсэг дутуу байна.", "The middle part, equal to $BC$, is missing.")), (n(2 * x + top), "special", ("Трапец адил хажуут биш. Хоёр захын хэсэг ялгаатай.", "The trapezoid is not isosceles. The two end parts are different."))],
              (f"$B$ ба $C$ оройгоос өндөр буулгана. Өндөр ${l}\\sin {a}^\\circ = {L(h)}$. Захын хэсгүүд ${l}\\cos {a}^\\circ = {L(x)}$ ба ${yy} = {L(y)}$. $AD = {L(x)} + {top} + {L(y)} = {L(ans)}$.", f"Draw altitudes from $B$ and $C$. The height is ${l}\\sin {a}^\\circ = {L(h)}$. The end parts are ${l}\\cos {a}^\\circ = {L(x)}$ and ${yy} = {L(y)}$. $AD = {L(x)} + {top} + {L(y)} = {L(ans)}$."),
              ("$B$ ба $C$ оройгоос өндөр буулгавал нэг тэгш өнцөгт, хоёр гурвалжин гарна.", "Altitudes from $B$ and $C$ give a rectangle and two triangles."), [z(f"{l}*cos(pi*{a}/180)+{top}+{l}*sin(pi*{a}/180)/tan(pi*{b}/180)", ans)], fig=fig)


@E_.kind("multi-step", 2, [(6,), (10,), (4,)])
def _(a):
    P0 = {k: pol((0, 0), 4, 120 - 60 * i) for i, k in enumerate("ABCDEF")}
    ok(an(P0["C"], P0["B"], P0["E"]), 90), ok(an(P0["B"], P0["C"], P0["F"]), 90), ok(dist(P0["B"], P0["F"]), 4 * 3 ** .5)
    ans = X(2 * a + 2 * a * r3)
    fig = fg(P0, [polygon("B", "C", "E", "F", fill=True), seg("A", "B", str(a)), seg("C", "D"), seg("D", "E"), seg("F", "A"), *[seg(p, q, color="accent") for p, q in ("BC", "CE", "EF", "FB")]], show="ABCDEF", height=200)
    return PT(f"$ABCDEF$ зөв зургаан өнцөгтийн тал ${a}$. Зурагт будсан $BCEF$ тэгш өнцөгтийн периметрийг олоорой.", f"The regular hexagon $ABCDEF$ has side ${a}$. Find the perimeter of the rectangle $BCEF$, shaded in the figure.",
              n(ans), [(n(6 * a), "special", ("$BF$-г талаас хоёр дахин урт гэж авчээ. Хоёр дахин урт нь эсрэг оройнуудыг холбосон диагональ.", "$BF$ was taken as twice the side. Twice the side is the diagonal joining opposite vertices.")), (n(2 * a + a * r3), "one-part", ("Периметрт $BF$ ба $CE$ хоёулаа орно.", "Both $BF$ and $CE$ belong to the perimeter.")), (n(a * a * r3), "one-part", ("Энэ нь талбай, периметр биш.", "That is the area, not the perimeter."))],
              (f"$ABF$ адил хажуут гурвалжинд $\\angle A = 120^\\circ$. $A$ оройгоос өндөр буулгавал $30^\\circ$, $60^\\circ$, $90^\\circ$ өнцөгтэй хоёр гурвалжин гарна. $BF = 2 \\cdot {L(a*r3/2)} = {L(a*r3)}$. Периметр ${L(ans)}$.", f"In the isosceles triangle $ABF$, $\\angle A = 120^\\circ$. The altitude from $A$ gives two triangles with angles $30^\\circ$, $60^\\circ$, $90^\\circ$. $BF = 2 \\cdot {L(a*r3/2)} = {L(a*r3)}$. The perimeter is ${L(ans)}$."),
              ("Зөв зургаан өнцөгтийн дотоод өнцөг $120^\\circ$. $ABF$ гурвалжныг авч үзээрэй.", "Each angle of a regular hexagon is $120^\\circ$. Look at triangle $ABF$."), [z(f"2*{a}+2*2*{a}*sin(pi/3)", ans)], fig=fig)


@E_.kind("compare", 2, [(4, 1), (6, 0), (10, 1)])
def _(a, inside):
    h, s = a * r3 / 2, 1 if inside else -1
    ans = X(a - s * h)
    P0 = {"A": (0, 0), "B": (4, 0), "C": (4, 4), "D": (0, 4), "E": (2, s * 2 * 3 ** .5)}
    ok(dist(P0["A"], P0["E"]), 4)
    fig = fg(P0, [seg("A", "B"), seg("B", "C", str(a)), seg("C", "D"), seg("D", "A"), seg("A", "E"), seg("B", "E")], show="ABCDE", height=190 if inside else 230)
    w = ("дотор", "inside") if inside else ("гадна", "outside")
    sm = f"{a} {'-' if inside else '+'} {L(h)}"
    return PT(f"$ABCD$ квадратын тал ${a}$. $AB$ тал дээр квадратын {w[0]} талд $ABE$ адил талт гурвалжин байгуулжээ. $E$ цэгээс $CD$ шулуун хүртэлх зайг олоорой.", f"The square $ABCD$ has side ${a}$. The equilateral triangle $ABE$ is built on side $AB$, {w[1]} the square. Find the distance from $E$ to the line $CD$.",
              n(ans), [(n(h), "one-part", ("Энэ нь $E$ цэгээс $AB$ хүртэлх зай.", "That is the distance from $E$ to $AB$.")), (n(a + s * h), "wrong-way", (f"$E$ цэг квадратын {w[0]} талд байгааг анхаараарай. Нэмэх, хасахаа сольжээ.", f"Note that $E$ is {w[1]} the square. Adding and subtracting are swapped.")), (n(a - s * Q(a, 2)), "special", ("Адил талт гурвалжны өндрийг талын хагас гэж авчээ.", "The altitude of the equilateral triangle was taken as half of its side."))],
              (f"$ABE$ гурвалжны өндөр ${L(h)}$. Зай нь ${sm}$.", f"The altitude of triangle $ABE$ is ${L(h)}$. The distance is ${sm}$."),
              ("$ABE$ гурвалжны $E$ оройгоос буулгасан өндрийг олоорой.", "Find the altitude of triangle $ABE$ from $E$."), [z(f"{a}{'-' if inside else '+'}{a}*sin(pi/3)", ans)], fig=fig)


@E_.kind("figure", 2, [("K", 8), ("L", 12), ("M", 20)])
def _(piece, s):
    P0 = {"A": (0, 0), "B": (4, 0), "C": (4, 4), "D": (0, 4), "O": (2, 2), "p": (2, 0), "q": (4, 2), "r": (1, 1), "s": (3, 1), "t": (3, 3)}
    P0 |= {"K": (1.5, 0.5), "L": (2, 1.36), "M": (3.36, 0.62)}
    fill = {"K": ("A", "p", "s", "r"), "L": ("r", "s", "O"), "M": ("p", "B", "q")}[piece]
    fig = fg(P0, [polygon(*fill, fill=True), *loop("A", "B", "C", "D", lab=(None, None, str(s))), seg("A", "C"), seg("D", "O"), seg("O", "s"), seg("r", "s"), seg("p", "s"), seg("s", "q"), seg("p", "q"), seg("t", "q"), note(piece, piece)], height=220)
    h, q = Q(s, 2), s * r2 / 4
    ans, wr, sides = {"K": (X(s + 2 * q), [(h + q, "one-part", ("Энэ нь хоёр талын нийлбэр буюу периметрийн хагас.", "That is the sum of two sides, half of the perimeter.")), (Q(3 * s, 2), "special", ("Богино талыг квадратын талын дөрөвний нэг гэж авчээ. Энэ нь диагоналийн дөрөвний нэг.", "The shorter side was taken as a quarter of the side of the square. It is a quarter of the diagonal.")), (s + s * r2, "one-part", ("Богино тал нь диагоналийн хагас биш, дөрөвний нэг.", "The shorter side is a quarter of the diagonal, not half."))], (h, q)),
                      "L": (X(h + 2 * q), [(h + q, "one-part", ("Нэг катет дутуу байна.", "One leg is missing.")), (3 * h, "special", ("Гурвалжин адил талт биш. Катетууд нь гипотенузаас богино.", "The triangle is not equilateral. The legs are shorter than the hypotenuse.")), (h + 2 * h * r2, "wrong-way")], (q, h)),
                      "M": (X(2 * h + h * r2), [(h + h * r2, "one-part", ("Нэг катет дутуу байна.", "One leg is missing.")), (3 * h, "special", ("Гурвалжин адил талт биш. Гипотенуз катетаас $\\sqrt{2}$ дахин урт.", "The triangle is not equilateral. The hypotenuse is $\\sqrt{2}$ times a leg.")), (2 * h + s * r2, "one-part", ("Гипотенуз нь квадратын диагональ биш, түүний хагас.", "The hypotenuse is half of the diagonal of the square, not all of it."))], (h, h * r2))}[piece]
    d = sum(dist(P0[a], P0[b]) for a, b in zip(fill, fill[1:] + fill[:1]))
    ok(d * s / 4, ans)
    e, f = L(sides[0]), L(sides[1])
    txt = (f"Урт тал нь квадратын талын хагас, ${e}$. Богино тал нь диагоналийн дөрөвний нэг, ${f}$.", f"The longer side is half of the side of the square, ${e}$. The shorter side is a quarter of the diagonal, ${f}$.") if piece == "K" else ((f"Катет бүр диагоналийн дөрөвний нэг, ${e}$. Гипотенуз ${f}$.", f"Each leg is a quarter of the diagonal, ${e}$. The hypotenuse is ${f}$.") if piece == "L" else (f"Катет бүр квадратын талын хагас, ${e}$. Гипотенуз ${f}$.", f"Each leg is half of the side of the square, ${e}$. The hypotenuse is ${f}$."))
    legs = {"K": f"2*(Rational({s},2)+{s}*sqrt(2)/4)", "L": f"Rational({s},2)*(1+2*cos(pi/4))", "M": f"Rational({s},2)*(2+1/cos(pi/4))"}[piece]
    return PT(f"${s}$ талтай квадратыг зурагт үзүүлснээр долоон хэсэгт хуваажээ. Хуваасан хэрчмүүдийн үзүүр бүр квадратын орой, талын дундаж цэг, эсвэл диагоналийг дөрвөн тэнцүү хэсэгт хуваах цэг. Будсан ${piece}$ хэсгийн периметрийг олоорой.", f"A square with side ${s}$ is cut into seven pieces as in the figure. Every end of a cut is a vertex of the square, the midpoint of a side, or a point that divides a diagonal into four equal parts. Find the perimeter of the shaded piece ${piece}$.",
              n(ans), [(n(a), b, *c) for a, b, *c in wr], (f"{txt[0]} Периметр ${L(ans)}$.", f"{txt[1]} The perimeter is ${L(ans)}$."),
              (f"Квадратын диагональ ${L(s*r2)}$. Бүх гурвалжин $45^\\circ$ өнцөгтэй.", f"The diagonal of the square is ${L(s*r2)}$. All the triangles have $45^\\circ$ angles."), [z(legs, ans)], fig=fig)


@E_.kind("multi-step", 2, [(60, 6), (120, 4), (60, 9)])
def _(a, s):
    h = a // 2
    t = TAN[h]
    bc, ans = X(s * t), X(s * s * t)
    P0 = {"A": (0, 0), "C": (4 / math.cos(math.radians(h)), 0), "B": pol((0, 0), 4, h), "D": pol((0, 0), 4, -h)}
    ok(an(P0["B"], P0["A"], P0["C"]), 90)
    fig = fg(P0, [seg("A", "B", str(s)), seg("B", "C"), seg("C", "D"), seg("D", "A", str(s)), ang("B", "A", "C", right=True), ang("D", "A", "C", right=True), ang("A", "B", "D", f"{a}°")], show="ABCD", height=200)
    return PT(f"$ABCD$ дөрвөн өнцөгтөд $\\angle B = \\angle D = 90^\\circ$, $\\angle A = {a}^\\circ$, $AB = AD = {s}$. Талбайг нь олоорой.", f"In quadrilateral $ABCD$, $\\angle B = \\angle D = 90^\\circ$, $\\angle A = {a}^\\circ$ and $AB = AD = {s}$. Find its area.",
              n(ans), [(n(ans / 2), "one-part", ("Энэ нь зөвхөн нэг гурвалжны талбай.", "That is the area of only one triangle.")), (n(s * s / t), "special", (f"$BC$-г буруу олжээ. $BC = {s} \\cdot ~{h}^\\circ$.", f"$BC$ is wrong. $BC = {s} \\cdot ~{h}^\\circ$.")), (n(s * s), "special", ("Энэ дөрвөн өнцөгт квадрат биш.", "This quadrilateral is not a square."))],
              (f"$AC$ диагональ дүрсийг тэнцүү хоёр тэгш өнцөгт гурвалжинд хуваана. $\\angle BAC = {h}^\\circ$, $BC = {s} \\cdot ~{h}^\\circ = {L(bc)}$. Талбай $2 \\cdot \\frac{{1}}{{2}} \\cdot {s} \\cdot {L(bc)} = {L(ans)}$.", f"The diagonal $AC$ cuts the figure into two congruent right triangles. $\\angle BAC = {h}^\\circ$ and $BC = {s} \\cdot ~{h}^\\circ = {L(bc)}$. The area is $2 \\cdot \\frac{{1}}{{2}} \\cdot {s} \\cdot {L(bc)} = {L(ans)}$."),
              ("$AC$ диагоналийг татаарай.", "Draw the diagonal $AC$."), [z(f"{s}**2*tan(pi*{h}/180)", ans)], fig=fig)


@E_.kind("reverse", 3, [(8, 45, 30), (6, 45, 60), (12, 30, 60)])
def _(c, a, b):
    h = X(c / X(1 / TAN[a] + 1 / TAN[b]))
    x = X(h / TAN[a])
    f = 8 / c
    P0 = {"A": (0, 0), "B": (8, 0), "C": (float(x) * f, float(h) * f), "H": (float(x) * f, 0)}
    ok(an(P0["A"], P0["B"], P0["C"]), a), ok(an(P0["B"], P0["A"], P0["C"]), b)
    fig = fg(P0, [seg("A", "H"), seg("H", "B"), seg("B", "C"), seg("C", "A"), seg("C", "H"), ang("H", "C", "B", right=True), ang("A", "B", "C", f"{a}°"), ang("B", "A", "C", f"{b}°")], show="ABCH", height=180)
    part = {45: "h", 30: "h\\sqrt{3}", 60: "\\frac{h\\sqrt{3}}{3}"}
    return PT(f"Зурагт $AB = {c}$, $\\angle A = {a}^\\circ$, $\\angle B = {b}^\\circ$. $CH$ өндрийг олоорой.", f"In the figure $AB = {c}$, $\\angle A = {a}^\\circ$ and $\\angle B = {b}^\\circ$. Find the altitude $CH$.",
              n(h), [(n(Q(c, 2)), "special", ("Өндөр энд $AB$ талын хагастай тэнцүү биш.", "Here the altitude is not half of $AB$.")), (n(2 * h), "wrong-way", ("Хоёр дахин их гарчээ. Сүүлийн хуваалтыг шалгаарай.", "That is twice too large. Check the last division.")), (n(c - x), "one-part", that("BH")), (n(x), "one-part", that("AH"))],
              (f"$CH = h$ гэвэл $AH = {part[a]}$, $BH = {part[b]}$. ${part[a]} + {part[b]} = {c}$, $h = {L(h)}$.", f"Let $CH = h$. Then $AH = {part[a]}$ and $BH = {part[b]}$. ${part[a]} + {part[b]} = {c}$, so $h = {L(h)}$."),
              ("$AH$ ба $BH$-г $CH$-аар илэрхийлээд нийлбэрийг нь $AB$-тэй тэнцүүлээрэй.", "Write $AH$ and $BH$ in terms of $CH$ and set their sum equal to $AB$."), [z(f"({h})/tan(pi*{a}/180)+({h})/tan(pi*{b}/180)", c)], fig=fig)


# ---------------------------------------------------------------- F
F = Part("F", 2, ("Амьдрал дээрх онцгой гурвалжин", "Special triangles in real situations"),
         ("Зургаас онцгой гурвалжныг олоорой. Нэмэлт хэрчим хэрэг болж магадгүй. Яг утгыг хуваарьт язгуургүй бичнэ.", "Find the special triangle in the figure. An extra segment may be needed. Write exact values with no root in a denominator."),
         ("Бодит нөхцөлөөс онцгой гурвалжин олж, асуусан уртыг яг утгаар нь илэрхийлэх.", "Find a special triangle in a real situation and write the length asked for exactly."),
         ("Тойм зураг, онцгой гурвалжин, талуудын харьцаа, асуултад хариулах.", "Sketch, special triangle, ratio of the sides, answer to the question."))


@F.kind("modelling", 1, [(4, 30), (2, 45), (3, 30)])
def _(l, a):
    c = l * COS[a]
    ans = X(l - c)
    P0 = {"O": (0, 0), "A": (0, -5), "B": pol((0, 0), 5, -90 + a)}
    fig = fg(P0, [seg("O", "A", str(l)), seg("O", "B", dashed=True), ang("O", "A", "B", f"{a}°"), arc("O", 5, -90, -90 + a, dashed=True, color="accent")], show="OAB", height=190)
    return PT(f"Савлуурын олс ${l}$ м урт. Савлуур $OA$ босоо байрлалаас ${a}^\\circ$ хазайж $OB$ байрлалд очив. Суудал хэдэн метрээр дээшилсэн бэ? Яг утгыг бичээрэй.", f"The ropes of a swing are ${l}$ m long. The swing moves from the vertical position $OA$ through ${a}^\\circ$ to the position $OB$. By how many meters does the seat rise? Give the exact value.",
              n(ans), [(n(c), "one-part", ("Энэ нь $B$ цэг $O$-оос хэр доор байгааг харуулна. Олсны уртаас хасна.", "That is how far $B$ is below $O$. Subtract it from the length of the rope.")), (n(Q(l, 2)), "special", ("Суудал олсны уртын хагасаар дээшлэхийн тулд $60^\\circ$ хазайх ёстой.", "To rise by half of the rope, the swing has to turn through $60^\\circ$.")), (n(l / COS[a] - l), "wrong-way", ("Косинусаар үржүүлэхийн оронд хуваажээ. $OB$ нь гипотенуз.", "The rope was divided by the cosine in place of being multiplied. $OB$ is the hypotenuse."))],
              (f"$B$ цэг $O$-оос ${l}\\cos {a}^\\circ = {L(c)}$ м доор байна. Анх ${l}$ м доор байсан тул ${L(ans)}$ м дээшилжээ.", f"The point $B$ is ${l}\\cos {a}^\\circ = {L(c)}$ m below $O$. At first the seat was ${l}$ m below, so it rises by ${L(ans)}$ m."),
              ("$B$ цэгээс $OA$ руу перпендикуляр буулгаад тэгш өнцөгт гурвалжин гаргаарай.", "Draw the perpendicular from $B$ to $OA$ to get a right triangle."), [z(f"{l}-{l}*cos(pi*{a}/180)", ans)], fig=fig)


@F.kind("modelling", 1, [(21, "A4"), (15, "A5"), (30, "A3")])
def _(a, nm):
    k = 5
    P0 = {"A": (0, 0), "B": (k * 2 ** .5, 0), "C": (k * 2 ** .5, k), "D": (0, k), "E": (k, 0), "F": (k, k)}
    ok(an(P0["D"], P0["A"], P0["E"]), 45)
    fig = fg(P0, [seg("A", "E"), seg("E", "B"), seg("B", "C"), seg("F", "C"), seg("D", "F"), seg("A", "D", str(a)), seg("D", "E", dashed=True), seg("E", "F")], show="ABCDEF", height=170)
    ans = 2 * a * r2
    return PT(f"{nm} цаасны талууд $1 : \\sqrt{{2}}$ харьцаатай. Богино талыг ${a}$ см гэж авъя. $AD$ тал $AB$ дээр давхцахаар цаасыг $DE$-ээр нугалаад, илүү гарсан $EBCF$ тэгш өнцөгт зурвасыг $EF$-ээр хайчилж авав. Зурвасын периметр хэдэн сантиметр вэ? Яг утгыг бичээрэй.", f"The sides of a sheet of {nm} paper are in the ratio $1 : \\sqrt{{2}}$. Take the shorter side as ${a}$ cm. The sheet is folded along $DE$ so that $AD$ lands on $AB$, and the rectangular strip $EBCF$ that is left over is cut off along $EF$. Find the perimeter of the strip in centimeters. Give the exact value.",
              n(ans), [(n(ans / 2), "one-part", ("Энэ нь хоёр зэргэлдээ талын нийлбэр. Периметр хоёр дахин их.", "That is the sum of two neighboring sides. The perimeter is twice as much.")), (n(2 * a * r2 + 2 * a), "one-part", ("Энэ нь бүтэн цаасны периметр.", "That is the perimeter of the whole sheet.")), (n(2 * a * r2 - 2 * a), "one-part", ("$BC$ ба $EF$ талууд дутуу байна.", "The sides $BC$ and $EF$ are missing."))],
              (f"$AE = AD = {a}$, $AB = {L(a*r2)}$ тул $EB = {L(a*r2-a)}$. Периметр $2 \\cdot (EB + BC) = 2 \\cdot ({L(a*r2-a)} + {a}) = {L(ans)}$ см.", f"$AE = AD = {a}$ and $AB = {L(a*r2)}$, so $EB = {L(a*r2-a)}$. The perimeter is $2 \\cdot (EB + BC) = 2 \\cdot ({L(a*r2-a)} + {a}) = {L(ans)}$ cm."),
              ("Нугаларсан $ADE$ гурвалжин $45^\\circ$ өнцөгтэй. $AE$ хэд вэ?", "The folded triangle $ADE$ has $45^\\circ$ angles. What is $AE$?"), [z(f"2*(({a}*sqrt(2)-{a}*tan(pi/4))+{a})", ans)], fig=fig)


@F.kind("modelling", 2, [(10, 3), (20, 2), (5, 5)])
def _(r, k):
    P0, objs = {}, []
    for i in range(k):
        for j in range(k - i):
            P0[f"o{i}{j}"] = (2 * j + i + 1, 1 + i * 3 ** .5)
            objs.append(circle(f"o{i}{j}", 1))
    ok(dist(P0["o00"], P0["o10"]), 2)
    P0 |= {"g0": (-0.4, 0), "g1": (2 * k + 0.4, 0)}
    ans = X(2 * r + (k - 1) * r * r3)
    return PT(f"Радиус нь ${r}$ см ижил дугуй модыг зурагт үзүүлснээр ${k}$ давхар өрөв. Хөрш моднууд шүргэлцэнэ. Өрөлтийн өндөр хэдэн сантиметр вэ? Яг утгыг бичээрэй.", f"Equal round logs with radius ${r}$ cm are stacked in ${k}$ layers as in the figure. Neighboring logs touch. How high is the stack, in centimeters? Give the exact value.",
              n(ans), [(n(2 * r * k), "special", ("Дээд давхрын мод доод давхрын завсарт сууна. Тиймээс өндөр нь диаметрүүдийн нийлбэрээс бага.", "The logs of a layer sit in the gaps of the layer below. So the height is less than the sum of the diameters.")), (n((k - 1) * r * r3), "one-part", ("Хамгийн доод ба хамгийн дээд модны радиус дутуу байна.", "The radii of the lowest and the highest logs are missing.")), (n(2 * r + k * r * r3), "one-part", (f"${k}$ давхрын төвүүдийн хооронд зөвхөн ${k-1}$ завсар бий.", f"The centers of ${k}$ layers have only ${k-1}$ {'step' if k == 2 else 'steps'} between them."))],
              (f"Шүргэлцсэн гурван модны төв ${2*r}$ см талтай адил талт гурвалжин үүсгэнэ. Өндөр нь ${L(r*r3)}$ см. Ийм ${k-1}$ өндөр дээр доод, дээд модны радиусыг нэмбэл ${L(ans)}$ см.", f"The centers of three touching logs form an equilateral triangle with side ${2*r}$ cm. Its altitude is ${L(r*r3)}$ cm. Take ${k-1}$ such {'altitude' if k == 2 else 'altitudes'} and add the radii of the lowest and the highest log: ${L(ans)}$ cm."),
              ("Шүргэлцсэн гурван модны төвийг холбоорой.", "Join the centers of three logs that touch each other."), [z(f"2*{r}+{k-1}*2*{r}*sin(pi/3)", ans)], fig=fg(P0, [seg("g0", "g1"), *objs], height=190))


@F.kind("modelling", 2, [(7, 8, 13), (6, 10, 14), (5, 16, 19)])
def _(a, b, c):
    f = 8 / c
    P0 = {"A": (0, 0), "B": (a * f, 0), "e": ((a + 0.62 * b) * f, 0), "C": pol((a * f, 0), b * f, 60)}
    ok(dist(P0["A"], P0["C"]), c * f)
    fig = fg(P0, [seg("A", "B", str(a)), seg("B", "C", str(b)), seg("B", "e", dashed=True), seg("A", "C", dashed=True, color="accent"), ang("B", "e", "C", "60°")], show="ABC", height=190)
    return PT(f"Аялагчид $A$ цэгээс шулуунаар ${a}$ км яваад $B$ цэг дээр зүүн гар тийш $60^\\circ$ эргэж, дахин ${b}$ км шулуун явж $C$ цэгт хүрэв. $AC$ зай хэдэн километр вэ?", f"Hikers walk ${a}$ km in a straight line from $A$ to $B$. There they turn $60^\\circ$ to the left and walk another ${b}$ km in a straight line to $C$. How many kilometers is the distance $AC$?",
              f"${c}$", [(f"${a + b}$", "one-part", ("Энэ нь явсан замын урт. Шулуун зай богино.", "That is the length of the path. The straight distance is shorter.")), (n(sp.sqrt(a * a + b * b)), "special", ("$ABC$ нь тэгш өнцөгт гурвалжин биш.", "$ABC$ is not a right triangle.")), (n(sp.sqrt(a * a + b * b - a * b)), "wrong-way", (f"$C$ цэгээс $AB$ шулуунд буулгасан перпендикулярын суурь $B$-ээс цааш байна. $AB$ дээр ${b//2}$ км-ийг нэмнэ, хасахгүй.", f"The foot of the perpendicular from $C$ to the line $AB$ lies beyond $B$. Add ${b//2}$ km to $AB$, do not subtract it."))],
              (f"$C$ цэгээс $AB$ шулуунд $CH$ перпендикуляр буулгана. $BH = \\frac{{{b}}}{{2}} = {b//2}$, $CH = {L(b*r3/2)}$. $AC^2 = {a+b//2}^2 + ({L(b*r3/2)})^2 = {c*c}$, $AC = {c}$ км.", f"Draw the perpendicular $CH$ from $C$ to the line $AB$. $BH = \\frac{{{b}}}{{2}} = {b//2}$ and $CH = {L(b*r3/2)}$. $AC^2 = {a+b//2}^2 + ({L(b*r3/2)})^2 = {c*c}$, so $AC = {c}$ km."),
              ("$AB$-г үргэлжлүүлж, $C$ цэгээс перпендикуляр буулгаарай.", "Extend $AB$ and draw the perpendicular from $C$."), [z(f"sqrt(({a}+{b}*cos(pi/3))**2+({b}*sin(pi/3))**2)", c)], fig=fig)


@F.kind("modelling", 2, [(10, 60), (8, 45), (12, 30)])
def _(b, a):
    h, x = b * SIN[a], b * COS[a]
    ans = X((b + x) * h)
    fx, fh = 4 * float(COS[a]), 4 * float(SIN[a])
    P0 = {"A": (0, 0), "B": (4, 0), "C": (4 + fx, fh), "D": (-fx, fh), "g": (4 + max(fx, 2.4) + 0.6, 0)}
    ok(dist(P0["B"], P0["C"]), 4)
    fig = fg(P0, [seg("D", "A", str(b)), seg("A", "B", str(b)), seg("B", "C", str(b)), seg("B", "g", dashed=True), seg("D", "C", dashed=True), ang("B", "g", "C", f"{a}°")], show="ABCD", height=170)
    return PT(f"${3*b}$ см өргөн төмөр хуудсыг гурван тэнцүү зурваст хувааж, захын хоёрыг хэвтээ чиглэлээс ${a}^\\circ$ өнцгөөр дээш нугалж ус зайлуулах суваг хийв. Зурагт $ABCD$ хөндлөн огтлолыг үзүүлэв. Огтлолын талбай хэдэн см² вэ? Яг утгыг бичээрэй.", f"A metal sheet ${3*b}$ cm wide is divided into three equal strips, and the two outer strips are bent upwards at ${a}^\\circ$ to the horizontal to make a water channel. The figure shows its cross-section $ABCD$. Find the area of the cross-section in cm². Give the exact value.",
              n(ans), [(n(b * h), "one-part", ("Энэ нь зөвхөн дундах тэгш өнцөгт. Хоёр захын гурвалжин дутуу байна.", "That is only the rectangle in the middle. The two triangles at the sides are missing.")), (n(b * (b + x)), "special", (f"Өндрийг ${b}$ гэж авчээ. Захын зурвас налуу тул өндөр нь ${L(h)}$ см.", f"The height was taken as ${b}$. The outer strips are slanted, so the height is ${L(h)}$ cm.")), (n((b + 2 * x) * h), "forgot-half", ("Өндрийг дээд суурь $DC$-ээр үржүүлжээ. Хоёр суурийн дундаж хэрэгтэй.", "The height was multiplied by the upper base $DC$. Use the average of the two bases.")), (n(x * h), "one-part", ("Энэ нь зөвхөн захын хоёр гурвалжны талбайн нийлбэр. Дундах тэгш өнцөгт дутуу байна.", "That is only the two triangles at the sides together. The rectangle in the middle is missing."))],
              (f"Өндөр ${b}\\sin {a}^\\circ = {L(h)}$, захын зурвас бүрийн хэвтээ урт ${b}\\cos {a}^\\circ = {L(x)}$. $DC = {L(b+2*x)}$. Талбай $\\frac{{AB + DC}}{{2}} \\cdot {L(h)} = {L(ans)}$ см².", f"The height is ${b}\\sin {a}^\\circ = {L(h)}$, and each outer strip covers ${b}\\cos {a}^\\circ = {L(x)}$ horizontally. $DC = {L(b+2*x)}$. The area is $\\frac{{AB + DC}}{{2}} \\cdot {L(h)} = {L(ans)}$ cm²."),
              ("$A$ ба $B$ цэгээс дээш перпендикуляр босговол дунд нь тэгш өнцөгт гарна.", "Draw vertical segments up from $A$ and $B$. A rectangle appears in the middle."), [z(f"({b}+{b}+2*{b}*cos(pi*{a}/180))/2*{b}*sin(pi*{a}/180)", ans)], fig=fig)


@F.kind("modelling", 3, [(3, 60, 12), (6, 60, 30), (3, 120, 30)])
def _(h, w, l):
    t = TAN[w // 2]
    d = X(2 * h * t)
    k, half, sw = (int(sp.ceiling(l / v)) for v in (d, h * t, X(2 * h / t)))
    e = 3 * float(t)
    P0 = {"S": (0, 3), "A": (-e, 0), "B": (e, 0), "l": (-e - 1, 0), "r": (e + 1, 0), "u": (-e - 1, 3), "v": (e + 1, 3)}
    ok(an(P0["S"], P0["A"], P0["B"]), w)
    fig = fg(P0, [seg("u", "S"), seg("S", "v"), seg("l", "A"), seg("A", "B"), seg("B", "r"), seg("u", "l", str(h), dashed=True), seg("S", "A", color="accent"), seg("S", "B", color="accent"), ang("S", "A", "B", f"{w}°"), ang("l", "u", "A", right=True)], show="SAB", height=180)
    sq = sp.nsimplify(d ** 2)
    one = f"${k-1}\\sqrt{{{sq}}} < {l} < {k}\\sqrt{{{sq}}}$" if k > 2 else f"$\\sqrt{{{sq}}} < {l} < {k}\\sqrt{{{sq}}}$"
    return PT(f"Агуулахын шал ${l}$ м урт, таазны гэрлүүд шалнаас ${h}$ м өндөрт байна. Гэрэл бүр шууд доошоо, зурагт үзүүлснээр ${w}^\\circ$ өнцөгт тусна. Шалны голоор уртын дагуу татсан шугамыг бүхэлд нь гэрэлтүүлэхэд хамгийн цөөндөө хэдэн гэрэл хэрэгтэй вэ?", f"The floor of a warehouse is ${l}$ m long, and its ceiling lamps are ${h}$ m above the floor. Each lamp shines straight down in an angle of ${w}^\\circ$, as in the figure. What is the smallest number of lamps that lights the whole line drawn lengthwise along the middle of the floor?",
              f"${k}$", [(f"${k - 1}$", "one-part", (f"${k-1}$ гэрэл хүрэлцэхгүй, шугамын хэсэг харанхуй үлдэнэ.", f"With ${k-1}$ {'lamp' if k == 2 else 'lamps'} a part of the line stays dark.")), (f"${half}$", "one-part", ("Гэрэлтсэн $AB$ хэрчмийн зөвхөн хагасыг авчээ.", "Only half of the lit segment $AB$ was used.")), (f"${sw}$", "special", ("$SAB$ гурвалжны хагаст эсрэг ба налсан катетыг сольжээ. $AB$-ийн хагас нь $S$ дэх хагас өнцгийн эсрэг оршино.", "In half of triangle $SAB$ the opposite and adjacent legs were swapped. Half of $AB$ is opposite half of the angle at $S$."))],
              (f"$AB = 2 \\cdot {h} \\cdot ~{w//2}^\\circ = {L(d)} = \\sqrt{{{sq}}}$ м. {one}, учир нь ${(k-1)**2*sq} < {l*l} < {k*k*sq}$. Хамгийн цөөндөө ${k}$ гэрэл.", f"$AB = 2 \\cdot {h} \\cdot ~{w//2}^\\circ = {L(d)} = \\sqrt{{{sq}}}$ m. {one}, because ${(k-1)**2*sq} < {l*l} < {k*k*sq}$. At least ${k}$ lamps are needed."),
              ("Нэг гэрэл шалны шугамын хэдэн метрийг гэрэлтүүлэхийг олоорой.", "Find how many meters of the line one lamp lights."), [f"Eq(ceiling({l}/(2*{h}*tan(pi*{w//2}/180))), {k})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("15°, 75°, 22.5° өнцгийн утгыг зургаас олох", "Values for 15°, 75° and 22.5° from a figure"),
         ("Онцгой гурвалжнуудыг нийлүүлж эсвэл хувааж шинэ өнцөг гаргана. Хариуг яг утгаар нь, хуваарьт язгуургүй бичнэ.", "Join or cut special triangles to get the new angles. Give exact answers with no root in a denominator."),
         ("Онцгой гурвалжнуудаас $15^\\circ$, $75^\\circ$, $22.5^\\circ$ өнцгийн синус, косинус, тангенсийг гаргах.", "Get the sine, cosine and tangent of $15^\\circ$, $75^\\circ$ and $22.5^\\circ$ from special triangles."),
         ("$75^\\circ = 45^\\circ + 30^\\circ$, $15^\\circ = 45^\\circ - 30^\\circ$, $22.5^\\circ = \\frac{45^\\circ}{2}$. Харин синус, тангенс нь ингэж нэмэгдэхгүй.", "$75^\\circ = 45^\\circ + 30^\\circ$, $15^\\circ = 45^\\circ - 30^\\circ$, $22.5^\\circ = \\frac{45^\\circ}{2}$. Sines and tangents do not add this way."))


@G.kind("figure", 1, [("cross", 45, 60), ("over", 60, 45), ("cross", 45, 30)])
def _(mode, a, b):
    ta, tb = math.tan(math.radians(a)), math.tan(math.radians(b))
    if mode == "cross":
        x, ans = 4 * tb / (ta + tb), 180 - a - b
        P0 = {"A": (0, 0), "B": (4, 0), "C": (4, 4 * ta), "D": (0, 4 * tb), "K": (x, x * ta)}
        ok(an(P0["K"], P0["A"], P0["B"]), ans)
        fig = fg(P0, [seg("A", "B"), seg("B", "C"), seg("A", "K"), seg("K", "C"), seg("A", "D"), seg("D", "K"), seg("K", "B"), ang("A", "B", "K", f"{a}°"), ang("B", "A", "K", f"{b}°")], show="ABCDK", height=230)
        st = (f"Зурагт $45^\\circ$ өнцөгтэй ба $30^\\circ$ өнцөгтэй хоёр гурвалжин шугамыг $AB$ талаар нь давхцуулж тавьжээ. $\\angle CAB = {a}^\\circ$, $\\angle DBA = {b}^\\circ$. $\\angle AKB$ өнцгийг олоорой.", f"In the figure two set squares, one with an angle of $45^\\circ$ and one with an angle of $30^\\circ$, are placed with a common side $AB$. $\\angle CAB = {a}^\\circ$ and $\\angle DBA = {b}^\\circ$. Find $\\angle AKB$.")
        wr = [(a + b, "one-part", ("Энэ нь $AKB$ гурвалжны нөгөө хоёр өнцгийн нийлбэр.", "That is the sum of the other two angles of triangle $AKB$.")), (abs(a - b), "angles-added", ("Өнцгүүдийг хасжээ. $AKB$ гурвалжны өнцгийн нийлбэрийг ашиглаарай.", "The angles were subtracted. Use the angle sum of triangle $AKB$.")), (90, "test-it", ("$K$ цэг дээр тэгш өнцөг гэж өгөөгүй.", "Nothing says that the angle at $K$ is a right angle."))]
        why, hint, ck = f"$180^\\circ - {a}^\\circ - {b}^\\circ = {ans}^\\circ$.", ("$AKB$ гурвалжны хоёр өнцгийг мэднэ.", "You know two angles of triangle $AKB$."), f"Eq(180-{a}-{b}, {ans})"
    else:
        ans = a - b
        P0 = {"A": (0, 0), "B": (5, 0), "C": pol((0, 0), 5 * math.cos(math.radians(a)), a), "D": (5, 5 * tb)}
        ok(an(P0["C"], P0["A"], P0["B"]), 90), ok(an(P0["A"], P0["C"], P0["D"]), ans)
        fig = fg(P0, [seg("A", "B"), seg("B", "D"), seg("D", "A"), seg("A", "C"), seg("C", "B"), ang("B", "A", "D", right=True), ang("C", "A", "B", right=True)], show="ABCD", height=230)
        st = (f"Зурагт $45^\\circ$ өнцөгтэй ба $30^\\circ$ өнцөгтэй хоёр гурвалжин шугамыг давхцуулж тавьжээ. $\\angle CAB = {a}^\\circ$, $\\angle DAB = {b}^\\circ$. $\\angle CAD$ өнцгийг олоорой.", f"In the figure two set squares, one with an angle of $45^\\circ$ and one with an angle of $30^\\circ$, are placed one over the other. $\\angle CAB = {a}^\\circ$ and $\\angle DAB = {b}^\\circ$. Find $\\angle CAD$.")
        wr = [(a + b, "one-part", ("Өнцгүүд давхцаж байгаа тул нэмэх биш, хасна.", "The angles overlap, so subtract in place of adding.")), (90 - a, "one-part", that("\\angle CBA")), (75, "test-it", ("$45^\\circ$ ба $30^\\circ$ өнцгийг нэмжээ. $A$ орой дээрх өнцгүүдийг хараарай.", "That adds $45^\\circ$ and $30^\\circ$. Look at the angles at $A$."))]
        why, hint, ck = f"$\\angle CAD = {a}^\\circ - {b}^\\circ = {ans}^\\circ$.", ("$\\angle CAB$ ба $\\angle DAB$ хоёр $AB$ гэсэн нэг талтай.", "$\\angle CAB$ and $\\angle DAB$ share the side $AB$."), f"Eq({a}-{b}, {ans})"
    return PT(*st, g(ans), [(g(q), t, w) for q, t, w in wr], (why, why), hint, [ck], fig=fig)


def _rect(af, ad=None, df=None):
    """A rectangle around a 30-60-90 triangle AEF whose leg AE stands at 45 degrees."""
    k = 5
    e, f = pol((0, 0), k * 3 ** .5 / 2, 45), pol((0, 0), k, 75)
    P0 = {"A": (0, 0), "B": (e[0], 0), "E": e, "C": (e[0], f[1]), "F": f, "D": (0, f[1])}
    ok(an(e, P0["A"], f), 90), ok(an(P0["A"], P0["D"], f), 15), ok(an(e, P0["C"], f), 45)
    objs = [seg("A", "B"), seg("B", "E"), seg("E", "C"), seg("C", "F"), seg("F", "D", df), seg("D", "A", ad), seg("A", "E"), seg("E", "F"), seg("A", "F", af), ang("E", "A", "F", right=True), ang("A", "B", "E", "45°"), ang("A", "E", "F", "30°")]
    return P0, fg(P0, objs, show="ABCDEF", height=260)


@G.kind("multi-step", 2, [(4, "AD"), (8, "DF"), (12, "AD")])
def _(h, ask):
    P0, fig = _rect(str(h))
    s = 1 if ask == "AD" else -1
    ae, ef = h * r3 / 2, Q(h, 2)
    be, ec = X(ae * r2 / 2), X(ef * r2 / 2)
    ans = X(be + s * ec)
    ok(float(ans) * 5 / h, dist(P0["A"], P0["D"]) if s > 0 else dist(P0["D"], P0["F"]))
    st = f"$AD = BC = BE + EC = {L(be)} + {L(ec)}$" if s > 0 else f"$DF = DC - CF = AB - CF = {L(be)} - {L(ec)}$"
    return PT(f"$AEF$ гурвалжин $ABCD$ тэгш өнцөгт дотор байрлажээ. $\\angle AEF = 90^\\circ$, $\\angle EAF = 30^\\circ$, $\\angle BAE = 45^\\circ$, $AF = {h}$. ${ask}$-г олоорой.", f"Triangle $AEF$ lies inside rectangle $ABCD$. $\\angle AEF = 90^\\circ$, $\\angle EAF = 30^\\circ$, $\\angle BAE = 45^\\circ$ and $AF = {h}$. Find ${ask}$.",
              n(ans), [(n(ae + s * ef), "one-part", ("$AE$, $EF$ хэрчмүүд тэгш өнцөгтийн талтай $45^\\circ$ өнцөг үүсгэнэ. Уртуудыг нь шууд нэмж, хасаж болохгүй.", "$AE$ and $EF$ make $45^\\circ$ with the sides of the rectangle, so their lengths are not added or subtracted directly.")), (n(be - s * ec), "wrong-way", that("DF" if s > 0 else "AD")), (n(be), "one-part", that("$AB$ ба $BE$ талын урт", "the length of $AB$ and of $BE$"))],
              (f"$AE = {L(ae)}$, $EF = {L(ef)}$. $ABE$ ба $ECF$ гурвалжин $45^\\circ$ өнцөгтэй тул $AB = BE = {L(be)}$, $EC = CF = {L(ec)}$. {st}.", f"$AE = {L(ae)}$ and $EF = {L(ef)}$. Triangles $ABE$ and $ECF$ have $45^\\circ$ angles, so $AB = BE = {L(be)}$ and $EC = CF = {L(ec)}$. {st}."),
              ("$AE$ ба $EF$-ийг олоод, $ABE$ ба $ECF$ гурвалжин руу шилжээрэй.", "Find $AE$ and $EF$, then go on to triangles $ABE$ and $ECF$."), [z(f"{h}*cos(pi/6)*sin(pi/4){'+' if s > 0 else '-'}{h}*sin(pi/6)*sin(pi/4)", ans)], fig=fig)


@G.kind("multi-step", 2, [("\\cos 15^\\circ", 0), ("\\sin 15^\\circ", 1), ("~75^\\circ", 2)])
def _(q, i):
    _p, fig = _rect("4", "√6 + √2", "√6 − √2")
    AD, DF = r6 + r2, r6 - r2
    ans = [AD / 4, DF / 4, 2 + r3][i]
    wr = [[(DF / 4, "swap", that("\\sin 15^\\circ")), (COS[45] + COS[30], "angles-added", ("Энэ тоо $1$-ээс их тул косинус байж чадахгүй. Зургаас $AFD$ гурвалжны талуудыг ашиглаарай.", "That is greater than $1$, so it cannot be a cosine. Use the sides of triangle $AFD$ in the figure.")), (4 / AD, "wrong-way", ("Харьцааг урвуугаар нь бичжээ. Косинус олохдоо налсан катетыг гипотенузад хуваана.", "The ratio is upside down. The cosine is the adjacent leg divided by the hypotenuse."))],
          [(AD / 4, "swap", that("\\cos 15^\\circ")), (SIN[45] - SIN[30], "angles-added", ("Энэ нь $\\sin 45^\\circ - \\sin 30^\\circ$. Өнцгийг хасахад синус нь ингэж хасагдахгүй.", "That is $\\sin 45^\\circ - \\sin 30^\\circ$. Sines are not subtracted when angles are.")), (DF / AD, "wrong-way", that("~15^\\circ"))],
          [(2 - r3, "wrong-way", ("Энэ нь $~15^\\circ$. $75^\\circ$ өнцгийн эсрэг орших катет нь $AD$.", "That is $~15^\\circ$. The leg opposite the angle of $75^\\circ$ is $AD$.")), (1 + r3 / 3, "angles-added", ("Энэ нь $~45^\\circ + ~30^\\circ$. Тангенс ингэж нэмэгдэхгүй.", "That is $~45^\\circ + ~30^\\circ$. Tangents do not add this way.")), (AD / 4, "one-part", that("\\sin 75^\\circ"))]][i]
    tri = "$\\angle DAF = 90^\\circ - 45^\\circ - 30^\\circ = 15^\\circ$" + (", $\\angle AFD = 75^\\circ$" if i == 2 else "")
    fr = ["\\frac{AD}{AF}", "\\frac{DF}{AF}", "\\frac{AD}{DF}"][i]
    num = ["", "", " = \\frac{\\sqrt{6} + \\sqrt{2}}{\\sqrt{6} - \\sqrt{2}}"][i]
    return PT(f"$ABCD$ тэгш өнцөгтөд $AF = 4$, $AD = \\sqrt{{6}} + \\sqrt{{2}}$, $DF = \\sqrt{{6}} - \\sqrt{{2}}$, $\\angle BAE = 45^\\circ$, $\\angle EAF = 30^\\circ$. Зургийг ашиглан ${q}$ гэсэн тоог яг утгаар нь олоорой.", f"In rectangle $ABCD$, $AF = 4$, $AD = \\sqrt{{6}} + \\sqrt{{2}}$, $DF = \\sqrt{{6}} - \\sqrt{{2}}$, $\\angle BAE = 45^\\circ$ and $\\angle EAF = 30^\\circ$. Use the figure to find the exact value of ${q}$.",
              n(ans), [(n(v), t, w) for v, t, w in wr], (f"{tri}. $AFD$ гурвалжнаас ${q} = {fr}{num} = {L(ans)}$.", f"{tri}. From triangle $AFD$, ${q} = {fr}{num} = {L(ans)}$."),
              ("$\\angle DAF$ хэдэн градус вэ? $AFD$ тэгш өнцөгт гурвалжныг авч үзээрэй.", "How many degrees is $\\angle DAF$? Look at the right triangle $AFD$."), [z(["cos(pi/12)", "sin(pi/12)", "tan(5*pi/12)"][i], ans)], fig=fig)


@G.kind("multi-step", 3, [(4, "BE"), (1, "~22.5^\\circ"), (1, "~67.5^\\circ")])
def _(a, ask):
    e = 5 * (2 ** .5 - 1)
    P0 = {"A": (0, 0), "B": (5, 0), "C": (5, 5), "D": (0, 5), "E": (5, e), "F": pol((0, 0), 5, 45)}
    ok(an(P0["A"], P0["B"], P0["E"]), 22.5), ok(dist(P0["E"], P0["F"]), e), ok(an(P0["F"], P0["A"], P0["E"]), 90)
    fig = fg(P0, [seg("A", "B", str(a)), seg("B", "E"), seg("E", "C"), seg("C", "D"), seg("D", "A"), seg("A", "F"), seg("F", "C"), seg("A", "E", dashed=True), seg("E", "F")], show="ABCDEF", height=230)
    be = X(a * (r2 - 1))
    q = (f"${ask}$ гэсэн тоог яг утгаар нь олоорой.", f"Use the figure to find the exact value of ${ask}$.")
    if ask == "BE":
        ans, q = be, ("$BE$-г олоорой.", "Find $BE$.")
        wr = [(Q(a, 2), "angles-added", ("$E$ нь $BC$-ийн дундаж цэг биш. Өнцгийг таллахад тал нь таллагдахгүй.", "$E$ is not the midpoint of $BC$. Halving the angle does not halve the side.")), (a - be, "one-part", that("EC")), (a * r2 / 2, "special", ("$F$ нь диагоналийн дундаж цэг биш. $FC = AC - AF$.", "$F$ is not the midpoint of the diagonal. $FC = AC - AF$."))]
        tail, ck = ("", ""), f"{a}*tan(pi/8)"
    elif "22" in ask:
        ans = r2 - 1
        wr = [(Q(1, 2), "angles-added", ("$~45^\\circ$-ыг хоёр хуваажээ. Өнцгийг хоёр хуваахад тангенс нь хоёр хуваагдахгүй.", "That is half of $~45^\\circ$. When the angle is halved, the tangent is not.")), (2 - r2, "one-part", that("EC")), (r2 + 1, "wrong-way", ("Харьцааг урвуугаар нь бичжээ.", "The ratio is upside down."))]
        tail = (" $\\angle BAE = 22.5^\\circ$ тул $~22.5^\\circ = \\frac{BE}{AB} = \\sqrt{2} - 1$.", " Since $\\angle BAE = 22.5^\\circ$, $~22.5^\\circ = \\frac{BE}{AB} = \\sqrt{2} - 1$.")
        ck = "tan(pi/8)"
    else:
        ans = r2 + 1
        wr = [(Q(3, 2), "angles-added", ("Өнцөг $1.5$ дахин томроход тангенс нь $1.5$ дахин томордоггүй.", "When the angle grows $1.5$ times, the tangent does not grow $1.5$ times.")), (r2 - 1, "wrong-way", ("Энэ нь $~22.5^\\circ$. $\\angle AEB$ өнцгийн эсрэг орших катет нь $AB$.", "That is $~22.5^\\circ$. The leg opposite $\\angle AEB$ is $AB$.")), (r2, "one-part", that("$AC$ диагоналийн урт", "the length of the diagonal $AC$"))]
        tail = (" $\\angle AEB = 67.5^\\circ$ тул $~67.5^\\circ = \\frac{AB}{BE} = \\frac{1}{\\sqrt{2} - 1} = \\sqrt{2} + 1$.", " Since $\\angle AEB = 67.5^\\circ$, $~67.5^\\circ = \\frac{AB}{BE} = \\frac{1}{\\sqrt{2} - 1} = \\sqrt{2} + 1$.")
        ck = "tan(3*pi/8)"
    return PT(f"$ABCD$ квадрат цаасны тал ${a}$. $AB$ тал $AC$ диагональ дээр давхцахаар цаасыг $AE$-ээр нугалахад $B$ цэг $F$ цэг дээр буув. {q[0]}", f"A square sheet of paper $ABCD$ with side ${a}$ is folded along $AE$ so that the side $AB$ lands on the diagonal $AC$ and $B$ lands on $F$. {q[1]}",
              n(ans), [(n(v), t, w) for v, t, w in wr],
              (f"Нугалахад $EF = BE$, $AF = AB = {a}$, $\\angle AFE = 90^\\circ$ болно. $FEC$ гурвалжин $45^\\circ$ өнцөгтэй тул $EF = FC = AC - AF = {L(be)}$. Тэгэхээр $BE = {L(be)}$.{tail[0]}", f"The fold gives $EF = BE$, $AF = AB = {a}$ and $\\angle AFE = 90^\\circ$. Triangle $FEC$ has a $45^\\circ$ angle, so $EF = FC = AC - AF = {L(be)}$ and $BE = {L(be)}$.{tail[1]}"),
              ("$FEC$ ямар гурвалжин бэ? $FC$-г диагоналиас олоорой.", "What kind of triangle is $FEC$? Find $FC$ from the diagonal."), [z(ck, ans)], fig=fig)


@G.kind("multi-step", 3, [("15", 12), ("22.5", 8), ("15", 20)])
def _(aa, c):
    a = float(aa)
    d2 = int(2 * a)
    P0 = {"A": (0, 0), "B": (8, 0), "C": pol((4, 0), 4, d2)}
    ok(an(P0["A"], P0["B"], P0["C"]), a), ok(an(P0["C"], P0["A"], P0["B"]), 90)
    h = X(Q(c, 2) * SIN[d2])
    ans = X(Q(c, 2) * h)
    fig = fg(P0, [seg("A", "B", str(c)), seg("B", "C"), seg("C", "A"), ang("C", "A", "B", right=True), ang("A", "B", "C", f"{aa}°")], show="ABC", height=150)
    hh = f"{c//2} \\cdot \\sin {d2}^\\circ = {L(h)}"
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $\\angle A = {aa}^\\circ$, $AB = {c}$. Талбайг нь олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $\\angle A = {aa}^\\circ$ and $AB = {c}$. Find its area.",
              n(ans), [(n(2 * ans), "forgot-half"), (n(ans / 2), "one-part", ("Энэ нь гипотенузад татсан медианаар хуваагдсан хоёр хэсгийн нэгнийх нь талбай.", "That is the area of one of the two parts made by the median to the hypotenuse.")), (n(h), "one-part", ("Энэ нь гипотенузад буулгасан өндөр.", "That is the altitude to the hypotenuse."))],
              (f"$M$ нь $AB$-ийн дундаж цэг бол $CM = AM = {c//2}$. Тиймээс $\\angle CMB = 2 \\cdot {aa}^\\circ = {d2}^\\circ$. $C$ оройгоос $AB$ талд буулгасан өндөр ${hh}$. Талбай $\\frac{{1}}{{2}} \\cdot {c} \\cdot {L(h)} = {L(ans)}$.", f"Let $M$ be the midpoint of $AB$. Then $CM = AM = {c//2}$, so $\\angle CMB = 2 \\cdot {aa}^\\circ = {d2}^\\circ$. The altitude from $C$ to $AB$ is ${hh}$. The area is $\\frac{{1}}{{2}} \\cdot {c} \\cdot {L(h)} = {L(ans)}$."),
              ("Гипотенузад медиан татаарай. Ямар онцгой өнцөг гарах вэ?", "Draw the median to the hypotenuse. What special angle appears?"), [z(f"{c}*cos(pi*{Q(aa)}/180)*{c}*sin(pi*{Q(aa)}/180)/2", ans)], fig=fig)


@G.kind("direct", 3, [(0,), (1,), (2,)])
def _(i):
    s, c = (r6 - r2) / 4, (r6 + r2) / 4
    ex = ["\\sin 15^\\circ \\cdot \\cos 15^\\circ", "\\sin^2 15^\\circ", "\\cos^2 15^\\circ - \\sin^2 15^\\circ"][i]
    ans = X([s * c, s * s, c * c - s * s][i])
    wr = [[(1, "one-part", ("Хуваарь $4 \\cdot 4 = 16$ болно. Зөвхөн $4$-т хуваажээ.", "The denominator is $4 \\cdot 4 = 16$. Only one $4$ was used.")), (Q(1, 2), "root-sum", ("Хүртвэрт $6$ ба $2$-ын нийлбэр биш, ялгавар гарна.", "The numerator is the difference of $6$ and $2$, not their sum.")), (r6 / 2, "wrong-way", ("Энэ нь хоёр утгын нийлбэр.", "That is the sum of the two values."))],
          [(Q(1, 4), "root-sum", ("Энэ нь $\\frac{6 - 2}{16}$. Ялгаврын квадратад дундах гишүүн бас бий.", "That is $\\frac{6 - 2}{16}$. The square of a difference also has a middle term.")), (2 - r3, "one-part", ("Хуваарь дахь $4$-ийг бас квадрат зэрэгт дэвшүүлнэ.", "The $4$ in the denominator is squared too.")), ((2 + r3) / 4, "wrong-way", that("\\cos^2 15^\\circ"))],
          [(1, "wrong-way", ("Энэ нь квадратуудын нийлбэр.", "That is the sum of the squares.")), (r2 / 2, "one-part", ("Энэ нь $\\cos 15^\\circ - \\sin 15^\\circ$. Утгуудыг эхлээд квадрат зэрэгт дэвшүүлнэ.", "That is $\\cos 15^\\circ - \\sin 15^\\circ$. Square the values first.")), (r3 / 4, "one-part", ("Хоёр дахин бага гарчээ. Дундах гишүүнүүд хасахад хорогдохгүй, хоёр дахин болно.", "That is half of the value. In the subtraction the middle terms do not cancel, they double."))]][i]
    why = ["\\frac{(\\sqrt{6} - \\sqrt{2})(\\sqrt{6} + \\sqrt{2})}{16} = \\frac{6 - 2}{16} = \\frac{1}{4}", "\\frac{(\\sqrt{6} - \\sqrt{2})^2}{16} = \\frac{8 - 4\\sqrt{3}}{16} = \\frac{2 - \\sqrt{3}}{4}", "\\frac{8 + 4\\sqrt{3}}{16} - \\frac{8 - 4\\sqrt{3}}{16} = \\frac{8\\sqrt{3}}{16} = \\frac{\\sqrt{3}}{2}"][i]
    return PT(f"$\\sin 15^\\circ = \\frac{{\\sqrt{{6}} - \\sqrt{{2}}}}{{4}}$, $\\cos 15^\\circ = \\frac{{\\sqrt{{6}} + \\sqrt{{2}}}}{{4}}$ гэж мэдэгдэж байгаа. ${ex}$ илэрхийллийн яг утгыг хялбарчилсан хэлбэрээр олоорой.", f"It is known that $\\sin 15^\\circ = \\frac{{\\sqrt{{6}} - \\sqrt{{2}}}}{{4}}$ and $\\cos 15^\\circ = \\frac{{\\sqrt{{6}} + \\sqrt{{2}}}}{{4}}$. Find the exact value of ${ex}$ in simplest form.",
              n(ans), [(n(v), t, w) for v, t, w in wr], (f"${why}$.",) * 2, ("Хураангуй үржүүлэхийн томьёо туслана.", "The formulas for squares and for the difference of squares will help."), [z(["sin(pi/12)*cos(pi/12)", "sin(pi/12)**2", "cos(pi/12)**2-sin(pi/12)**2"][i], ans)])


@G.kind("find-the-mistake", 3, [("~75^\\circ", "~45^\\circ + ~30^\\circ", 1 + r3 / 3, 2 + r3, "tan(5*pi/12)-tan(pi/4)-tan(pi/6)"), ("~15^\\circ", "~45^\\circ - ~30^\\circ", 1 - r3 / 3, 2 - r3, "tan(pi/4)-tan(pi/6)-tan(pi/12)"), ("\\sin 75^\\circ", "\\sin 45^\\circ + \\sin 30^\\circ", r2 / 2 + Q(1, 2), (r6 + r2) / 4, "sin(pi/4)+sin(pi/6)-sin(5*pi/12)")])
def _(q, bad, his, true, ck):
    more = float(true) > float(his)
    big_, small = (true, his) if more else (his, true)
    ans = X(big_ - small)
    sub = L(small) if "frac" in L(small) else f"({L(small)})"
    return PT(f"Сараа ${q} = {bad}$ гэж бодов. Үнэндээ ${q} = {L(true)}$. Сараагийн олсон утга зөв утгаас хэдээр {'бага' if more else 'их'} вэ? Яг утгыг бичээрэй.", f"Saraa writes ${q} = {bad}$. In fact ${q} = {L(true)}$. By how much is her value {'less' if more else 'greater'} than the correct one? Give the exact value.",
              n(ans), [(n(his), "angles-added", ("Энэ нь Сараагийн олсон утга. Зөв утгатай жишээрэй.", "That is the value Saraa gets. Compare it with the correct one.")), (n(-ans), "wrong-way", ("Хасах дарааллыг сольжээ. Ихээс нь багыг нь хасна.", "The subtraction is the wrong way round. Take the smaller from the larger.")), (n(his + true), "wrong-way", ("Хоёр утгыг нэмжээ. Ялгавар хэрэгтэй.", "The two values were added. Find their difference."))],
              (f"Сараагийн олсон утга ${bad} = {L(his)}$. Ялгавар ${L(big_)} - {sub} = {L(ans)}$.", f"Her value is ${bad} = {L(his)}$. The difference is ${L(big_)} - {sub} = {L(ans)}$."),
              ("Сараагийн илэрхийллийн яг утгыг эхэлж олоорой.", "First find the exact value of Saraa's expression."), [z(ck, ans)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("Нэмэлт хэрчим татаж, үл мэдэгдэгчийг $x$ гээд тэгшитгэл зохиогоорой. Хариуг яг утгаар нь, хуваарьт язгуургүй бичнэ.", "Draw an extra segment, call the unknown $x$ and write an equation. Give exact answers with no root in a denominator."),
         ("Нуугдсан онцгой гурвалжнуудыг олж, хэд хэдэн алхмаар бодох.", "Find hidden special triangles and solve problems in several steps."),
         ("Нэг хэрчмийг хоёр аргаар илэрхийлж тэнцүүлнэ. Дараа нь хуваарийг иррационалаас чөлөөлнө.", "Write one segment in two ways and set them equal. Then rationalize the denominator."))


@H.kind("multi-step", 2, [(4,), (6,), (10,)])
def _(a):
    s = a * r2
    ans = X(s ** 2 * r3 / 4)
    fig = box_fig(3, 3, 3, labels=(str(a), None, None), letters="ABFEDCGH", extra=[seg("P1", "P3", color="accent"), seg("P1", "Q0", color="accent", dashed=True), seg("P3", "Q0", color="accent", dashed=True)], height=210)
    calc = f"\\frac{{1}}{{2}} \\cdot {L(s)} \\cdot {L(s*r3/2)} = {L(ans)}"
    return PT(f"$ABCDEFGH$ кубийн ирмэг ${a}$. $B$, $D$, $E$ оройг хооронд нь холбов. $BDE$ гурвалжны талбайг олоорой.", f"The cube $ABCDEFGH$ has edge ${a}$. The vertices $B$, $D$ and $E$ are joined. Find the area of triangle $BDE$.",
              n(ans), [(n(a * a * r3 / 4), "one-part", ("Гурвалжны тал нь кубийн ирмэг биш, талсын диагональ.", "The side of the triangle is the diagonal of a face, not an edge.")), (n(2 * ans), "forgot-half"), (n(a * a), "special", ("$BDE$ тэгш өнцөгт гурвалжин биш. Гурван тал нь тэнцүү.", "$BDE$ is not a right triangle. Its three sides are equal."))],
              (f"$BD = DE = EB = {L(s)}$, учир нь бүгд талсын диагональ. Адил талт гурвалжны өндөр ${L(s*r3/2)}$. Талбай ${calc}$.", f"$BD = DE = EB = {L(s)}$, because all are diagonals of faces. The altitude of this equilateral triangle is ${L(s*r3/2)}$. The area is ${calc}$."),
              ("$BD$, $DE$, $EB$ хэрчим бүр кубийн ямар талс дээр байна вэ?", "On what face of the cube does each of $BD$, $DE$ and $EB$ lie?"), [z(f"({a}*sqrt(2))**2*sin(pi/3)/2", ans)], fig=fig)


@H.kind("multi-step", 2, [(6,), (2,), (4,)])
def _(a):
    x = X(a * (2 * r3 - 3))
    k = 6
    f = k * (2 * 3 ** .5 - 3)
    u, v = (k - f) / 2, (k + f) / 2
    P0 = {"A": (0, 0), "B": (k, 0), "C": (k / 2, k * 3 ** .5 / 2), "K": (u, 0), "L": (v, 0), "M": (v, f), "N": (u, f)}
    ok(an(P0["A"], P0["K"], P0["N"]), 60)
    fig = fg(P0, [polygon("K", "L", "M", "N", fill=True), seg("A", "K"), seg("K", "L"), seg("L", "B"), seg("B", "M"), seg("M", "C"), seg("C", "N"), seg("N", "A"), seg("L", "M"), seg("M", "N"), seg("N", "K")], show="ABCKLMN", height=220)
    return PT(f"$ABC$ адил талт гурвалжны тал ${a}$. $KLMN$ квадратын $KL$ тал нь $AB$ дээр, $M$ ба $N$ орой нь нөгөө хоёр тал дээр оршино. Квадратын талыг олоорой.", f"The equilateral triangle $ABC$ has side ${a}$. The square $KLMN$ has its side $KL$ on $AB$ and its vertices $M$ and $N$ on the other two sides. Find the side of the square.",
              n(x), [(n(a * (3 - r3) / 2), "one-part", ("$AB$ дээр квадратын хоёр талд хэрчим үлдэнэ. Нэгийг нь орхижээ.", "On $AB$ there is a segment on each side of the square. One was missed.")), (n(Q(a, 2)), "special", ("$MN$ нь гурвалжны дундаж шугам биш.", "$MN$ is not a midsegment of the triangle.")), (n(a / (1 + 2 * r3)), "special", ("$AK$-г олохдоо $\\sqrt{3}$-аар үржүүлжээ. $AK$ нь $NK$-аас богино тул $\\sqrt{3}$-т хуваана.", "$AK$ was found by multiplying by $\\sqrt{3}$. $AK$ is shorter than $NK$, so divide by $\\sqrt{3}$."))],
              (f"Квадратын тал $x$ бол $AK = LB = \\frac{{x}}{{\\sqrt{{3}}}}$. $x + \\frac{{2x}}{{\\sqrt{{3}}}} = {a}$, $x = \\frac{{{a}\\sqrt{{3}}}}{{\\sqrt{{3}} + 2}} = {L(x)}$.", f"Let the side of the square be $x$. Then $AK = LB = \\frac{{x}}{{\\sqrt{{3}}}}$. $x + \\frac{{2x}}{{\\sqrt{{3}}}} = {a}$, so $x = \\frac{{{a}\\sqrt{{3}}}}{{\\sqrt{{3}} + 2}} = {L(x)}$."),
              ("$AKN$ гурвалжны $AK$ талыг квадратын талаар илэрхийлээрэй.", "Write $AK$ in triangle $AKN$ in terms of the side of the square."), [z(f"({x})+2*({x})/tan(pi/3)", a)], fig=fig)


@H.kind("modelling", 3, [(45, 4), (30, 4), (30, 6)])
def _(a, s):
    lng, hy = (sp.Integer(s), s * r2) if a == 45 else (s * r3, sp.Integer(2 * s))
    r = X((s + lng - hy) / 2)
    f = 5 / float(lng)
    p, q = s * f, float(r) * f
    P0 = {"C": (0, 0), "A": (5, 0), "B": (0, p), "O": (q, q)}
    ok((5 * p - p * q - 5 * q) / math.hypot(5, p), q)
    fig = fg(P0, [circle("O", q, fill=True), seg("C", "A"), seg("A", "B"), seg("B", "C", str(s)), ang("C", "A", "B", right=True), ang("A", "B", "C", f"{a}°")], show="ABC", height=200)
    return PT(f"$ABC$ гурвалжин хэлбэртэй модон хавтангаас хамгийн том дугуй хавтан хөрөөдөж авна. $\\angle C = 90^\\circ$, $\\angle A = {a}^\\circ$, $BC = {s}$ дм. Дугуйн радиус хэдэн дециметр вэ? Яг утгыг бичээрэй.", f"The largest possible round disc is cut from a wooden board in the shape of triangle $ABC$. $\\angle C = 90^\\circ$, $\\angle A = {a}^\\circ$ and $BC = {s}$ dm. Find the radius of the disc in decimeters. Give the exact value.",
              n(r), [(n(2 * r), "one-part", that("диаметр", "the diameter")), (n(hy / 2), "special", ("Энэ нь гурвалжныг багтаасан тойргийн радиус, гипотенузын хагас.", "That is the radius of the circle around the triangle, half of the hypotenuse.")), (n(Q(s, 2)), "special", ("Дугуйн диаметр $BC$-тэй тэнцүү бол дугуй гурвалжинд багтахгүй.", "A disc whose diameter is equal to $BC$ does not fit into the triangle."))],
              (f"$AC = {L(lng)}$, $AB = {L(hy)}$. Радиус $r$ бол шүргэгч хэрчмүүдээс $AB = (BC - r) + (AC - r)$. $r = \\frac{{AC + BC - AB}}{{2}} = {L(r)}$ дм.", f"$AC = {L(lng)}$ and $AB = {L(hy)}$. If the radius is $r$, the tangent segments give $AB = (BC - r) + (AC - r)$. $r = \\frac{{AC + BC - AB}}{{2}} = {L(r)}$ dm."),
              ("Гурван талыг олоод, нэг цэгээс татсан шүргэгч хэрчмүүд тэнцүү болохыг ашиглаарай.", "Find the three sides and use the fact that tangent segments from one point are equal."), [z(f"({s}*({lng})/2)/((({s})+({lng})+({hy}))/2)", r), z(f"{s}/tan(pi*{a}/180)", lng), z(f"{s}/sin(pi*{a}/180)", hy)], fig=fig)


@H.kind("reverse", 3, [(4, "AB"), (6, "BH"), (10, "AB")])
def _(b, ask):
    x = X(b * (r3 + 1) / 2)
    y = float(x) * 3 / b
    P0 = {"A": (0, 0), "C": (3, 0), "H": (3 + y, 0), "B": (3 + y, y), "s": (1.2, 0.27), "t": (2.8, 0.92)}
    ok(an(P0["A"], P0["C"], P0["B"]), 30), ok(an(P0["C"], P0["A"], P0["B"]), 135)
    objs, show, up = [seg("A", "C", str(b)), seg("C", "B"), seg("A", "B"), ang("A", "C", "B"), ang("C", "A", "B"), note("s", "30°"), note("t", "135°")], "ABC", ask == "AB"
    if up:
        P0.pop("H")
        ans, k, q = X(2 * x), 2, ("$AB$ талыг олоорой.", "Find side $AB$.")
        w = (n(x), "one-part", ("Энэ нь $B$ оройгоос $AC$ шулуун хүртэлх зай. $AB$ хоёр дахин урт.", "That is the distance from $B$ to the line $AC$. $AB$ is twice as long."))
    else:
        objs, show = objs + [seg("C", "H", dashed=True), seg("B", "H", dashed=True), ang("H", "C", "B", right=True)], "ABCH"
        ans, k, q = x, 1, ("$B$ оройгоос $AC$ шулуунд буулгасан $BH$ перпендикулярын уртыг олоорой.", "Find the length of the perpendicular $BH$ from $B$ to the line $AC$.")
        w = (n(2 * x), "one-part", that("AB"))
    end = f" $AB = 2x = {L(2*x)}$." if up else ""
    return PT(f"$ABC$ гурвалжинд $\\angle A = 30^\\circ$, $\\angle C = 135^\\circ$, $AC = {b}$. {q[0]}", f"In triangle $ABC$, $\\angle A = 30^\\circ$, $\\angle C = 135^\\circ$ and $AC = {b}$. {q[1]}",
              n(ans), [(n(k * b * (r3 - 1) / 2), "wrong-way", ("Өндрийн суурийг $AC$ хэрчим дээр гэж үзжээ. $C$ өнцөг мохоо тул суурь нь $C$-ээс цааш байна.", "The foot of the altitude was put on the segment $AC$. The angle at $C$ is obtuse, so the foot lies beyond $C$.")), (n(x * r2), "one-part", that("BC")), w],
              (f"$AC$-г үргэлжлүүлж $BH$ перпендикуляр буулгана. $\\angle BCH = 45^\\circ$ тул $BH = CH = x$. $\\angle A = 30^\\circ$ тул $AH = x\\sqrt{{3}}$. $x\\sqrt{{3}} = {b} + x$, $x = {L(x)}$.{end}", f"Extend $AC$ and draw the perpendicular $BH$. Since $\\angle BCH = 45^\\circ$, $BH = CH = x$. Since $\\angle A = 30^\\circ$, $AH = x\\sqrt{{3}}$. $x\\sqrt{{3}} = {b} + x$, so $x = {L(x)}$.{end}"),
              ("$AC$-гийн үргэлжлэл дээр $B$ оройгоос перпендикуляр буулгаарай. Хоёр онцгой гурвалжин гарна.", "Draw the perpendicular from $B$ to the extension of $AC$. Two special triangles appear."), [z(f"({x})/tan(pi/6)-({x})", b)], fig=fg(P0, objs, show=show, height=170))


@H.kind("multi-step", 3, [(6, 30), (4, 45), (9, 30)])
def _(a, t):
    k = 5
    ed = k * math.tan(math.radians((90 - t) / 2))
    P0 = {"A": (0, 0), "B": (k, 0), "C": (k, k), "D": (0, k), "K": pol((0, 0), k, t), "L": pol((0, 0), k * 2 ** .5, t + 45), "M": pol((0, 0), k, t + 90), "P": (ed, k)}
    ok(an(P0["K"], P0["A"], P0["P"]), 90), ok(dist(P0["K"], P0["P"]), ed)
    fig = fg(P0, [polygon("A", "K", "P", "D", fill=True), *loop("A", "B", "C", "D"), seg("A", "K"), seg("K", "L"), seg("L", "M"), seg("M", "A"), ang("A", "B", "K", f"{t}°")], show="ABCDKLMP", height=250)
    tn = r3 / 3 if t == 30 else r2 - 1
    ans, dp = X(a * a * tn), X(a * tn)
    ha = dec(Q(90 - t, 2))
    giv = "" if t == 30 else " $~22.5^\\circ = \\sqrt{2} - 1$."
    return PT(f"${a}$ талтай $ABCD$ квадратыг $A$ оройг нь тойруулан цагийн зүүний эсрэг ${t}^\\circ$ эргүүлж $AKLM$ квадрат гаргав. Хоёр квадратын давхацсан хэсгийг зурагт будав. Талбайг нь олоорой.{giv}", f"The square $ABCD$ with side ${a}$ is turned counterclockwise about its vertex $A$ through ${t}^\\circ$ to give the square $AKLM$. The common part of the two squares is shaded in the figure. Find its area.{giv}",
              n(ans), [(n(ans / 2), "one-part", ("Энэ нь будсан хэсгийн зөвхөн хагас, нэг гурвалжны талбай.", "That is only half of the shaded part, the area of one triangle.")), (n(Q(a * a * (90 - t), 90)), "special", ("Талбай өнцөгтэй пропорциональ буурахгүй.", "The area does not go down in proportion to the angle.")), (n(a * a * SIN[90 - t]), "special", ("Давхацсан хэсэг параллелограмм биш. $AP$-ээр хуваагаарай.", "The common part is not a parallelogram. Cut it along $AP$."))],
              (f"$AP$ давхацсан хэсгийг тэнцүү хоёр тэгш өнцөгт гурвалжинд хуваана. $\\angle KAD = 90^\\circ - {t}^\\circ = {90-t}^\\circ$ тул $\\angle PAD = {ha}^\\circ$. $DP = {a} \\cdot ~{ha}^\\circ = {L(dp)}$. Талбай $2 \\cdot \\frac{{1}}{{2}} \\cdot AD \\cdot DP = {L(ans)}$.", f"$AP$ cuts the common part into two congruent right triangles. $\\angle KAD = 90^\\circ - {t}^\\circ = {90-t}^\\circ$, so $\\angle PAD = {ha}^\\circ$. $DP = {a} \\cdot ~{ha}^\\circ = {L(dp)}$. The area is $2 \\cdot \\frac{{1}}{{2}} \\cdot AD \\cdot DP = {L(ans)}$."),
              ("$AP$ хэрчмийг татаад $ADP$ ба $AKP$ гурвалжныг жишээрэй.", "Draw $AP$ and compare triangles $ADP$ and $AKP$."), [z(f"{a}**2*tan(pi*{90-t}/360)", ans)], fig=fig)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Яарах хэрэггүй. Зураг дээр нэмэлт цэг, хэрчим тэмдэглээд үзээрэй. Хариуг яг утгаар нь, хуваарьт язгуургүй бичнэ.", "Take your time. Try extra points and segments on the figure. Give exact answers with no root in a denominator."),
         ("Онцгой гурвалжныг тэгш хэм, талбай, тэгшитгэлтэй хослуулан хүнд бодлого бодох.", "Combine special triangles with symmetry, areas and equations in hard problems."),
         ("Тэгш хэм, тэнцүү гурвалжин, талбайг хоёр аргаар олох гэсэн санаанууд тусална.", "Symmetry, congruent triangles and an area found in two ways are useful ideas."))


@Z.kind("multi-step", 3, [(6, 12), (5, 8), (10, 12)])
def _(r, k):
    c = 360 // k
    ans = X(Q(k, 2) * r * r * SIN[c])
    N = [f"p{i}" for i in range(k)]
    P0 = {"O": (0, 0), **{N[i]: pol((0, 0), 4, c * i) for i in range(k)}}
    fig = fg(P0, [circle("O", 4), *loop(*N), seg("O", "p0", str(r)), seg("O", "p1")], show="O", height=210)
    h = r * SIN[c]
    calc = f"{k} \\cdot \\frac{{1}}{{2}} \\cdot {r} \\cdot {L(h)} = {L(ans)}"
    return PT(f"Радиус нь ${r}$ тойрогт ${k}$ талтай зөв олон өнцөгт багтжээ. Олон өнцөгтийн талбайг олоорой.", f"A regular polygon with ${k}$ sides is inscribed in a circle with radius ${r}$. Find the area of the polygon.",
              n(ans), [(n(2 * ans), "forgot-half"), (n(Q(k, 4) * r * r * SIN[2 * c]), "one-part", (f"Энэ нь ${k//2}$ талтай зөв олон өнцөгтийн талбай.", f"That is the area of the regular polygon with ${k//2}$ sides.")), (n(ans / k), "one-part", (f"Энэ нь ${k}$ гурвалжны зөвхөн нэгнийх нь талбай.", f"That is the area of only one of the ${k}$ triangles."))],
              (f"Төвийг оройнуудтай холбоход ${k}$ тэнцүү гурвалжин гарна. Нэгнийх нь $O$ дэх өнцөг ${c}^\\circ$, хажуу тал ${r}$. Хажуу талд буулгасан өндөр ${r}\\sin {c}^\\circ = {L(h)}$. Талбай ${calc}$.", f"Joining the center to the vertices gives ${k}$ congruent triangles. Each has the angle ${c}^\\circ$ at $O$ and equal sides ${r}$. The altitude to one of the equal sides is ${r}\\sin {c}^\\circ = {L(h)}$. The area is ${calc}$."),
              ("Нэг гурвалжинд өндрийг $O$-оос биш, тойрог дээрх оройгоос буулгаарай.", "In one triangle draw the altitude from the vertex on the circle, not from $O$."), [z(f"{k}*{r}**2*sin(2*pi/{k})/2", ans)], fig=fig)


@Z.kind("multi-step", 3, [(4,), (6,), (10,)])
def _(a):
    k = 5
    h = k * 3 ** .5 / 2
    P0 = {"A": (0, 0), "B": (k, 0), "C": (k, k), "D": (0, k), "K": (k / 2, h), "L": (k - h, k / 2), "M": (k / 2, k - h), "N": (h, k / 2)}
    ok(dist(P0["B"], P0["L"]), k), ok(dist(P0["D"], P0["N"]), k), ok(an(P0["K"], P0["L"], P0["N"]), 90)
    fig = fg(P0, [polygon("K", "L", "M", "N", fill=True), seg("A", "B", str(a)), seg("B", "C"), seg("C", "D"), seg("D", "A"), *[seg(p, q) for p, q in ("AK", "BK", "BL", "CL", "CM", "DM", "DN", "AN")], *[seg(p, q, color="accent") for p, q in ("KL", "LM", "MN", "NK")]], show="ABCDKLMN", height=300)
    ans, d = X(a * a * (2 - r3)), X(a * (r3 - 1))
    return PT(f"$ABCD$ квадратын тал ${a}$. Квадратын дотор $ABK$, $BCL$, $CDM$, $DAN$ адил талт гурвалжнууд байгуулжээ. $KLMN$ дөрвөн өнцөгтийн талбайг олоорой.", f"The square $ABCD$ has side ${a}$. Equilateral triangles $ABK$, $BCL$, $CDM$ and $DAN$ are built inside the square. Find the area of the quadrilateral $KLMN$.",
              n(ans), [(n(2 * ans), "forgot-half", ("Энэ нь $KM^2$. Квадратын талбай диагоналийн квадратын хагас.", "That is $KM^2$. The area of a square is half of the square of its diagonal.")), (n(d), "one-part", that("KM")), (n(Q(a * a, 4)), "special", ("$KLMN$ квадратын тал $ABCD$-гийн талын хагас биш. $KM$-ийг яг утгаар нь олоорой.", "The side of $KLMN$ is not half of the side of $ABCD$. Find $KM$ exactly."))],
              (f"$K$ цэг $AB$-ээс, $M$ цэг $CD$-ээс ${L(a*r3/2)}$ зайд байна. $KM = 2 \\cdot {L(a*r3/2)} - {a} = {L(d)}$. Тэгш хэмээр $LN = KM$, $LN \\perp KM$. $KLMN$ нь квадрат, талбай нь $\\frac{{KM^2}}{{2}} = {L(ans)}$.", f"$K$ is ${L(a*r3/2)}$ away from $AB$, and $M$ is just as far from $CD$. $KM = 2 \\cdot {L(a*r3/2)} - {a} = {L(d)}$. By symmetry $LN = KM$ and $LN \\perp KM$. $KLMN$ is a square with area $\\frac{{KM^2}}{{2}} = {L(ans)}$."),
              ("Тэгш хэмээс $KLMN$ ямар дөрвөн өнцөгт болох вэ? $KM$ диагоналийг олоорой.", "What kind of quadrilateral is $KLMN$, by symmetry? Find its diagonal $KM$."), [z(f"(2*{a}*sin(pi/3)-{a})**2/2", ans)], fig=fig)


@Z.kind("reverse", 3, [(2,), (4,), (6,)])
def _(a):
    k = 5
    y = k * (3 ** .5 - 1)
    P0 = {"A": (0, 0), "B": (k, 0), "C": (k, k), "D": (0, k), "E": (k, k - y), "F": (k - y, k)}
    ok(dist(P0["A"], P0["E"]), dist(P0["E"], P0["F"])), ok(an(P0["A"], P0["B"], P0["E"]), 15)
    fig = fg(P0, [polygon("A", "E", "F", fill=True), seg("A", "B", str(a)), seg("B", "E"), seg("E", "C"), seg("C", "F"), seg("F", "D"), seg("D", "A"), *[seg(p, q, color="accent") for p, q in ("AE", "EF", "FA")]], show="ABCDEF", height=220)
    ans, ce = X(a * (r6 - r2)), X(a * (r3 - 1))
    return PT(f"$ABCD$ квадратын тал ${a}$. $E$ цэг $BC$ дээр, $F$ цэг $CD$ дээр оршино. $AEF$ гурвалжин адил талт бол талыг нь олоорой.", f"The square $ABCD$ has side ${a}$. The point $E$ is on $BC$ and $F$ is on $CD$. Triangle $AEF$ is equilateral. Find its side.",
              n(ans), [(n(ce), "one-part", that("CE")), (n(2 * a * r3 / 3), "special", ("$\\angle BAE$-г $30^\\circ$ гэж үзжээ. $\\angle BAE$ ба $\\angle DAF$ тэнцүү тул тус бүр нь $15^\\circ$.", "$\\angle BAE$ was taken as $30^\\circ$. $\\angle BAE$ and $\\angle DAF$ are equal, so each is $15^\\circ$.")), (n(a), "special", ("$AE$ нь $ABE$ гурвалжны гипотенуз тул квадратын талаас урт.", "$AE$ is the hypotenuse of triangle $ABE$, so it is longer than the side of the square."))],
              (f"$ABE$ ба $ADF$ тэнцүү гурвалжин тул $CE = CF = y$, $EF = y\\sqrt{{2}}$. $AC$ диагональ $EF$-ийг $H$ дундаж цэгт нь перпендикуляр огтолно. $CH = \\frac{{y\\sqrt{{2}}}}{{2}}$, $AH = \\frac{{y\\sqrt{{6}}}}{{2}}$. $CH + AH = AC = {L(a*r2)}$ тул $y = {L(ce)}$, $EF = {L(ans)}$.", f"Triangles $ABE$ and $ADF$ are congruent, so $CE = CF = y$ and $EF = y\\sqrt{{2}}$. The diagonal $AC$ is perpendicular to $EF$ and crosses it at its midpoint $H$. $CH = \\frac{{y\\sqrt{{2}}}}{{2}}$ and $AH = \\frac{{y\\sqrt{{6}}}}{{2}}$. $CH + AH = AC = {L(a*r2)}$, so $y = {L(ce)}$ and $EF = {L(ans)}$."),
              ("$AC$ диагональ $EF$-тэй ямар өнцгөөр огтлолцох вэ? Диагоналийг хоёр хэсгийн нийлбэрээр бичээрэй.", "At what angle does the diagonal $AC$ cross $EF$? Write the diagonal as a sum of two parts."), [z(f"{a}/cos(pi/12)", ans), z(f"({ans})/2+({ans})*sin(pi/3)", a * r2)], fig=fig)


@Z.kind("multi-step", 3, [(4,), (8,), (12,)])
def _(c):
    h, k = c // 4, 8 / c
    P0 = {"A": (0, 0), "B": (8, 0), "C": pol((4, 0), 4, 30)}
    P0["H"] = (P0["C"][0], 0)
    P0["h"] = (P0["C"][0] - 0.32, 1)
    ok(P0["C"][1], h * k), ok(an(P0["C"], P0["A"], P0["B"]), 90)
    fig = fg(P0, [seg("A", "H"), seg("H", "B"), seg("B", "C"), seg("C", "A"), seg("C", "H"), note("h", str(h)), ang("C", "A", "B", right=True), ang("H", "A", "C", right=True)], show="ABCH", height=150)
    ans, s2 = X(c + c * r6 / 2), Q(3 * c * c, 2)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, гипотенуз $AB = {c}$, түүнд буулгасан өндөр $CH = {h}$. Гурвалжны периметрийг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, the hypotenuse is $AB = {c}$ and the altitude to it is $CH = {h}$. Find the perimeter of the triangle.",
              n(ans), [(n(ans - c), "one-part", ("Энэ нь зөвхөн катетуудын нийлбэр.", "That is only the sum of the legs.")), (n(c + c * r2 / 2), "wrong-way", ("Катетуудын нийлбэрийн оронд ялгаврыг нь авчээ. $2 \\cdot AC \\cdot BC$-г нэмнэ, хасахгүй.", "The difference of the legs was used for their sum. Add $2 \\cdot AC \\cdot BC$, do not subtract it.")), (n(c * (3 + r3) / 2), "special", ("Гурвалжны нэг өнцгийг $30^\\circ$ гэж үзжээ. Тэгвэл $CH$ өндөр өөр гарна.", "One angle was taken as $30^\\circ$. Then the altitude $CH$ would be different."))],
              (f"$AC^2 + BC^2 = {c*c}$. Талбайг хоёр аргаар бичвэл $AC \\cdot BC = AB \\cdot CH = {c*h}$. $(AC + BC)^2 = {c*c} + 2 \\cdot {c*h} = {s2}$, $AC + BC = {L(c*r6/2)}$. Периметр ${L(ans)}$. Энэ гурвалжны хурц өнцгүүд $15^\\circ$ ба $75^\\circ$.", f"$AC^2 + BC^2 = {c*c}$. Writing the area in two ways gives $AC \\cdot BC = AB \\cdot CH = {c*h}$. $(AC + BC)^2 = {c*c} + 2 \\cdot {c*h} = {s2}$, so $AC + BC = {L(c*r6/2)}$. The perimeter is ${L(ans)}$. The acute angles of this triangle are $15^\\circ$ and $75^\\circ$."),
              ("Катет бүрийг олох шаардлагагүй. Нийлбэрийнх нь квадратыг олоорой.", "You do not need each leg. Find the square of their sum."), [z(f"{c}+{c}*sin(pi/12)+{c}*cos(pi/12)", ans), z(f"{c}*sin(pi/12)*cos(pi/12)", h)], fig=fig)


@Z.kind("modelling", 3, [(30, 10), (45, 8), (60, 6)])
def _(a, d):
    ans = X(2 * d * SIN[a])
    p1, p2 = pol((0, 0), 5, -a * 0.45), pol((0, 0), 5, a * 1.55)  # the mirror images of P
    ok(an((0, 0), p1, p2), 2 * a), ok(dist(p1, p2) * d / 5, ans)
    P0 = {"O": (0, 0), "u": (7.4, 0), "v": pol((0, 0), 7.4, a), "P": pol((0, 0), 5, a * 0.45), "Q": (3.2, 0), "R": pol((0, 0), 5.6, a)}
    fig = fg(P0, [seg("O", "Q"), seg("Q", "u"), seg("O", "R"), seg("R", "v"), seg("O", "P", str(d), dashed=True), *[seg(p, q, color="accent") for p, q in ("PQ", "QR", "RP")]], show="OPQR", height=240)
    third = (X(2 * d * COS[a]), ("Синусын оронд косинус авчээ. $P$-ийн хоёр тэгш хэмт цэгийн хоорондох зайг олохдоо $O$ дэх хагас өнцгийн эсрэг катетыг авна.", "The cosine was used in place of the sine. For the distance between the two mirror images of $P$, take the leg opposite the half angle at $O$.")) if a == 30 else (d, ("Энэ нь $OP$. $P$-ийн хоёр тэгш хэмт цэгийн хоорондох зайг олоорой.", "That is $OP$. Find the distance between the two mirror images of $P$."))
    return PT(f"Хоёр шулуун зам $O$ цэгт ${a}^\\circ$ өнцгөөр огтлолцоно. $P$ цэг дээрх отог тэр өнцгийн дотор байрлана. $OP = {d}$ км. $P$-ээс гараад нэг замын $Q$ цэгт, дараа нь нөгөө замын $R$ цэгт хүрээд $P$-д буцаж ирэх хамгийн богино аяллын уртыг километрээр олоорой. Яг утгыг бичээрэй. Зурагт нэг боломжит аяллыг үзүүлэв.", f"Two straight roads meet at $O$ at an angle of ${a}^\\circ$. A camp $P$ lies inside this angle, and $OP = {d}$ km. A trip starts at $P$, goes to a point $Q$ on one road, then to a point $R$ on the other road, and back to $P$. Find the length of the shortest such trip in kilometers. Give the exact value. The figure shows one possible trip.",
              n(ans), [(n(2 * d), "one-part", ("$O$ хүртэл яваад буцах зам ийм урт. Үүнээс богино аялал бий.", "That is the way to $O$ and back. There is a shorter trip.")), (n(ans / 2), "one-part", ("Энэ нь хамгийн богино аяллын хагас.", "That is half of the shortest trip.")), (n(third[0]), "special", third[1])],
              (f"$P$-г хоёр замын хувьд тэгш хэмээр хувиргаж $P_1$, $P_2$ цэгийг авна. $PQ + QR + RP = P_1Q + QR + RP_2$, хамгийн бага нь $P_1P_2$. $OP_1 = OP_2 = {d}$, $\\angle P_1OP_2 = {2*a}^\\circ$. $P_1P_2 = 2 \\cdot {d}\\sin {a}^\\circ = {L(ans)}$ км.", f"Reflect $P$ in the two roads to get $P_1$ and $P_2$. Then $PQ + QR + RP = P_1Q + QR + RP_2$, and its least value is $P_1P_2$. $OP_1 = OP_2 = {d}$ and $\\angle P_1OP_2 = {2*a}^\\circ$. $P_1P_2 = 2 \\cdot {d}\\sin {a}^\\circ = {L(ans)}$ km."),
              ("$P$ цэгийг зам бүрийн хувьд тэгш хэмээр хувиргаарай. Тахир замыг шулуун болгож болох уу?", "Reflect $P$ in each road. Can the bent path be made straight?"), [z(f"2*{d}*sin(pi*{a}/180)", ans)], fig=fig)


PARTS = [A, B, C, D, E_, F, G, H, Z]
