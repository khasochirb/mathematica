# -*- coding: utf-8 -*-
"""Integrated Math 3 · Trigonometric functions.

Skill: read cosine and sine as the coordinates of a turning point, build and read
waves, recover one value from another with the Pythagorean identity, and solve any
triangle with the laws of sines and cosines, also inside other strands of the course.
What goes wrong: degrees and radians are mixed, the coordinates are swapped, the
reference angle loses its sign or its partners, b is taken for the period, the square
root loses its sign, the second angle with the same sine is forgotten, and the angle
in the law of cosines is not the one between the two sides.
Can do it: see which trigonometric fact a figure, a graph or a story hides, use it as
one step among others, and test the answer against the situation.
"""
from math import acos, atan2, cos, degrees, pi, radians, sin, sqrt

import sympy as sp

from bank_kit import (F, P, Part, Q, R, W, WHY, ang, circle, curve, dec, geo_fig, note, plane, polygon, pt, rat, seg)
from chart_kit import spinner
from graph_kit import gf, pf, two

UNIT, PREFIX = "trigonometric-functions", "im3-tr"
TITLE = ("Тригонометр функц", "Trigonometric Functions")
BLURB = ("Радиан ба нэгж тойрог, жишиг өнцөг, синус ба косинусын график, Пифагорын адилтгал, синусын ба косинусын теорем: дүрс, график, бодит нөхцөлтэй холбон.",
         "Radians and the unit circle, reference angles, graphs of sine and cosine, the Pythagorean identity and the laws of sines and cosines, tied to figures, graphs and real situations.")
MASTERY = {
    "skill": ("Косинус, синусыг эргэж буй цэгийн координат гэж уншиж, долгион, адилтгал, синусын ба косинусын теоремыг дүрс, график, бодит нөхцөлд хэрэглэнэ.",
              "Read cosine and sine as the coordinates of a turning point, and use waves, the identity and the laws of sines and cosines in figures, graphs and real situations."),
    "mistakes": [
        ("Градус ба радианыг хольж хэрэглэх.", "Mixing degrees and radians."),
        ("Цэгийн координатад синусыг эхэнд нь бичих.", "Writing the sine first in the coordinates of a point."),
        ("Жишиг өнцгийн утгад мөчийн тэмдгийг тавихаа мартах, бусад шийдийг орхих.", "Forgetting the sign of the quadrant, or the other angles with the same reference angle."),
        ("$b$-г үе гэж унших.", "Reading $b$ as the period."),
        ("$\\sin^2\\theta + \\cos^2\\theta = 1$-ээс язгуур гаргахдаа тэмдгийг мөчөөр шалгахгүй байх.", "Taking a root from $\\sin^2\\theta + \\cos^2\\theta = 1$ without checking the sign by the quadrant."),
        ("$\\sin B$-ээс $B$-г олохдоо мохоо өнцгийг орхих.", "Forgetting the obtuse angle when finding $B$ from $\\sin B$."),
        ("Косинусын теоремд хоорондох биш өнцөг тавих.", "Putting an angle that is not between the two sides into the law of cosines."),
    ],
    "canDo": ("Зураг, график, өгүүлбэрт нуугдсан өнцөг, долгион, гурвалжныг олж, тригонометрийг алгебр, магадлал, биеийн эзлэхүүн, координаттай хамт хэрэглээд хариугаа нөхцөлтэй нь тулгана.",
              "Find the angle, the wave or the triangle hidden in a figure, a graph or a story, combine trigonometry with algebra, probability, solids and coordinates, and test the answer against the situation."),
}
WHY.update({"x": ("Дахин шалгаарай.", "Check again.")})

x, k_ = sp.symbols("x k")
C_, S_ = sp.cos, sp.sin


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${v if isinstance(v, str) else rat(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, tuple) or (isinstance(v, str) and "$" in v) else n(v), tag, (mn, en))


def pl(q):
    """q times pi: '\\frac{5\\pi}{6}'."""
    q = Q(q)
    if q == 0:
        return "0"
    t = ("" if abs(q.p) == 1 else str(abs(q.p))) + "\\pi"
    return ("-" if q < 0 else "") + (F(t, q.q) if q.q > 1 else t)


def rx(v):
    """A rational number times one square root, as printed."""
    v = sp.radsimp(sp.nsimplify(v))
    if v.is_Rational:
        return rat(v)
    q = sp.Rational(sp.simplify(v * v))
    c, r = 1, q.p * q.q
    for d in range(2, 200):
        while r % (d * d) == 0:
            r, c = r // (d * d), c * d
    c = Q(c, q.q)
    assert sp.simplify(c**2 * r - v * v) == 0
    t = ("" if c.p == 1 else str(c.p)) + R(r)
    return ("-" if v < 0 else "") + (F(t, c.q) if c.q > 1 else t)


def lst(vals, f=pl):
    return ", ".join(f"${f(v)}$" for v in vals)


def pr(a, b):
    return f"$({rx(a)},\\ {rx(b)})$"


def un(v, mn, en):
    """A number with its unit, in both languages."""
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def deg(v):
    return f"{rat(v)}^\\circ"


def pol(r, t, c=(0, 0)):
    return (c[0] + r * cos(radians(t)), c[1] + r * sin(radians(t)))


def ts(t):
    """~ is the tangent: tg in Mongolian, tan in English (inside \\text, so that the kit compares the two)."""
    return tuple(s.replace("~", "\\text{%s}\\," % f) for s, f in zip(t, ("tg", "tan")))


def near(a, b, e=1e-9):
    return abs(float(a) - float(b)) < e


def ax(L, D=None, names=("x", "y")):
    """Axes through the origin for geo_fig: points and objects."""
    D = D or L
    p = {"ax_l": (-L, 0), "ax_r": (L, 0), "ax_d": (0, -D), "ax_u": (0, D), "ax_x": (L * 1.09, 0), "ax_y": (0, D * 1.1)}
    return p, [seg("ax_l", "ax_r"), seg("ax_d", "ax_u"), note("ax_x", names[0]), note("ax_y", names[1])]


SAN = ("Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр бичээрэй.", "Answer with one of the three: “always”, “sometimes”, “never”.")
ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]


def claim(row, pre, hint):
    """row = (index of the right word, claim mn, en, why mn, en, {index: feedback})."""
    r, mn, en, ym, ye, fb = row
    return P(f"{pre[0]} «{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? {SAN[0]}", f"{pre[1]} “{en}” How often is this true? {SAN[1]}",
             ASN[r], [(ASN[i], "claim", fb[i]) for i in range(3) if i != r] + [(("мэдэх боломжгүй", "cannot be decided"), "claim", ("Тодорхой тоон дээр шалгаад шалтгааныг нь олж болно.", "Numbers can be tested and the reason can be found."))],
             (ym, ye), hint, None)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Радиан ба эргэлт", "Radians and turning"),
         ("Бүтэн эргэлт $2\\pi$ радиан. $r$ радиустай тойрогт $\\theta$ радиан өнцгийн нум $r\\theta$ урттай.", "A full turn is $2\\pi$ radians. In a circle of radius $r$ an angle of $\\theta$ radians has an arc of length $r\\theta$."),
         ("Радианаар өгсөн өнцгийг эргэлт, нум, хугацаа, тоотой холбох.", "Connect an angle in radians with turns, arcs, times and numbers."),
         ("Өнцгийг бүтэн эргэлт $2\\pi$ эсвэл хагас эргэлт $\\pi$-тэй харьцуулаад дараа нь хэмжигдэхүүн рүү шилжинэ.", "Compare the angle with a full turn $2\\pi$ or a half turn $\\pi$, then move on to the quantity."))


@A.kind("figure", 1, [((2, 5), (1, 2), 8), ((2, 3), (1, 3), 12), ((1, 3), (3, 5), 5)])
def _(a, b, na):
    a, b = Q(*a), Q(*b)
    c = 2 - a - b
    N = na * 2 / a
    ans, nb = c / 2 * N, b / 2 * N
    assert N.q == ans.q == nb.q == 1 and na + nb + ans == N
    return P(f"Зурагт нэг ангийн сурагчид сургуульдаа юугаар ирдгийг дугуй диаграммаар үзүүлжээ. $A$ сектор автобусаар, $B$ сектор машинаар, $C$ сектор явган ирдэг сурагчдыг заана. $A$, $B$ секторын төв өнцгийг радианаар бичсэн байна. Автобусаар ${na}$ сурагч ирдэг бол явган хэдэн сурагч ирдэг вэ?",
             f"The pie chart in the figure shows how the pupils of a class come to school. Sector $A$ stands for the bus, sector $B$ for a car and sector $C$ for walking. The central angles of $A$ and $B$ are written in radians. ${na}$ pupils come by bus. How many pupils walk?",
             n(ans), [w(nb, "other-sector", "Энэ бол машинаар ирдэг сурагчид.", "These are the pupils who come by car."), w(N, "whole-for-part", "Энэ бол ангийн бүх сурагч.", "This is the whole class."), w(N - na, "whole-for-part", "Энэ тоонд машинаар ирдэг сурагчид ч орсон байна.", "This number still includes the pupils who come by car.")],
             (f"$C$ секторын өнцөг $2\\pi - {pl(a)} - {pl(b)} = {pl(c)}$. ${pl(a)}$ радианд ${na}$ сурагч ноогдоно, бүтэн тойрогт ${na} \\cdot \\left(2\\pi : {pl(a)}\\right) = {rat(N)}$ сурагч. Явган ирдэг нь ${rat(N)} \\cdot \\left({pl(c)} : 2\\pi\\right) = {rat(ans)}$.",
              f"The angle of sector $C$ is $2\\pi - {pl(a)} - {pl(b)} = {pl(c)}$. ${pl(a)}$ radians stand for ${na}$ pupils, so the whole circle stands for ${na} \\cdot \\left(2\\pi : {pl(a)}\\right) = {rat(N)}$ pupils. The number who walk is ${rat(N)} \\cdot \\left({pl(c)} : 2\\pi\\right) = {rat(ans)}$."),
             ("Гурван секторын өнцөг нийлээд хэдэн радиан байх ёстой вэ?", "How many radians do the three angles make together?"),
             [f"Eq({na}*(2 - Rational({a.p},{a.q}) - Rational({b.p},{b.q}))/Rational({a.p},{a.q}), {ans})"],
             fig=spinner([(f"A: {pf(a)}", float(a) * 180), (f"B: {pf(b)}", float(b) * 180), ("C", float(c) * 180)], height=190))


AXP = [("(1,\\ 0)", 0), ("(0,\\ 1)", 1), ("(-1,\\ 0)", 2), ("(0,\\ -1)", 3)]


@A.kind("recall", 1, [(11,), (22,), (33,)])
def _(N):
    q = Q(N * 7, 11)  # quarter turns when pi = 22/7
    assert q.q == 1 and abs(N - q * pi / 2) < 0.02
    q = int(q)
    g = q % 4
    full = (q - g) // 4
    wr = []
    for t, m in AXP:
        if m != g:
            c = min((j for j in range(0, 60) if j % 4 == m), key=lambda j: abs(j * pi / 2 - N))
            wr.append(w(f"${t}$", "wrong-quarter", f"Энэ цэгт хамгийн ойр буух өнцөг нь ${pl(Q(c, 2))} \\approx {c * pi / 2:.2f}$ радиан.", f"The nearest angle that lands at this point is ${pl(Q(c, 2))} \\approx {c * pi / 2:.2f}$ radians."))
    turns = "2\\pi" if full == 1 else f"{full} \\cdot 2\\pi"
    return P(f"$\\pi \\approx {F(22, 7)}$ гэж авбал ${N}$ радиан өнцгийн цэг нэгж тойрог ба координатын тэнхлэгийн нэг огтлолцлын цэгтэй бараг давхцана. Тэр огтлолцлын цэгийн координатыг бичээрэй.",
             f"With $\\pi \\approx {F(22, 7)}$ the point of the angle ${N}$ radians on the unit circle is almost at one of the points where the circle meets the axes. Write the coordinates of that meeting point.",
             f"${AXP[g][0]}$", wr,
             (f"$1$ радиан $\\approx {F(7, 22)}\\pi$, иймд ${N}$ радиан $\\approx {F(7 * N, 22)}\\pi = {pl(Q(q, 2))}$. ${pl(Q(q, 2))} = {turns} + {pl(Q(g, 2))}$. Бүтэн эргэлт байрлалыг өөрчлөхгүй тул ${pl(Q(g, 2))}$ өнцгийн цэг ${AXP[g][0]}$ гарна.",
              f"$1$ radian $\\approx {F(7, 22)}\\pi$, so ${N}$ radians $\\approx {F(7 * N, 22)}\\pi = {pl(Q(q, 2))}$. ${pl(Q(q, 2))} = {turns} + {pl(Q(g, 2))}$. Full turns do not change the position, so it is the point ${AXP[g][0]}$ of the angle ${pl(Q(g, 2))}$."),
             (f"${N}$ нь хэдэн $\\pi$ болох вэ?", f"How many times $\\pi$ is ${N}$?"),
             [f"Eq(Rational({N}*7, 22), Rational({q}, 2))", f"Abs({N} - {q}*pi/2) < Rational(2,100)"])


@A.kind("modelling", 2, [((7, 12), (-1, 4), 15), ((3, 4), (1, 6), 20), ((-1, 2), (2, 3), 6)])
def _(la, lb, t):
    la, lb = Q(*la), Q(*lb)
    d = (lb - la) * 12
    ans = (t + d) % 24
    assert d.q == 1 and 0 <= t + d < 24
    nm = lambda q: (f"{'зүүн' if q > 0 else 'баруун'} уртрагийн ${pl(abs(q))}$", f"${pl(abs(q))}$ {'east' if q > 0 else 'west'}")
    A_, B_ = nm(la), nm(lb)
    opp = (t - d) % 24
    sm = (abs(la) - abs(lb)) * 12
    alt = (t + (-abs(sm) if d < 0 else abs(sm))) if la * lb < 0 else (t - (la + lb) * 12)
    side = ("зүүн", "east") if d > 0 else ("баруун", "west")
    sg_ = "+" if d > 0 else "-"
    return P(f"Дэлхий $1$ цагт баруунаас зүүн тийш ${F('\\pi', 12)}$ радиан эргэнэ. Цагийг нарны байрлалаар тоолно, иймд зүүн талд орших газарт цаг түрүүлж явна. $A$ газар {A_[0]} радианд, $B$ газар {B_[0]} радианд оршино. $A$ газарт ${t}$ цаг болж байхад $B$ газарт хэдэн цаг болж байх вэ? $0$-ээс $23$ хүртэлх бүхэл тоогоор бичээрэй.",
             f"In $1$ hour the Earth turns through ${F('\\pi', 12)}$ radians from west to east. So places further east are ahead in solar time. Place $A$ has longitude {A_[1]} and place $B$ {B_[1]}, in radians. When the solar time at $A$ is ${t}$ hours, what hour is it at $B$? Write a whole number from $0$ to $23$.",
             n(ans), [w(opp, "wrong-direction", f"Цагийн ялгавар зөв, харин чиглэл буруу. $B$ газар $A$-аас {side[0]} талд оршино.", f"The time difference is right but the direction is not. $B$ lies to the {side[1]} of $A$."),
                      w(alt, "longitude-sign", "Уртрагуудын ялгаврыг буруу олжээ. Зүүн уртрагийг эерэг, баруун уртрагийг сөрөг гэж аваарай.", "The difference of the longitudes is wrong. Take east as positive and west as negative."),
                      w(abs(d), "difference-for-time", "Энэ бол хоёр газрын цагийн ялгавар.", "This is the time difference of the two places.")],
             (f"Зүүн уртрагийг эерэг гэвэл $B$, $A$ газрын уртрагийн ялгавар ${pl(lb)} - {pl(la) if la > 0 else '(' + pl(la) + ')'} = {pl(lb - la)}$. Цагаар ${pl(abs(lb - la))} : {F('\\pi', 12)} = {abs(d)}$. $B$ газар {side[0]} талд байгаа тул ${t} {sg_} {abs(d)} = {ans}$ цаг.",
              f"With east as positive, the longitude of $B$ minus that of $A$ is ${pl(lb)} - {pl(la) if la > 0 else '(' + pl(la) + ')'} = {pl(lb - la)}$. In hours this is ${pl(abs(lb - la))} : {F('\\pi', 12)} = {abs(d)}$. $B$ lies to the {side[1]}, so the time there is ${t} {sg_} {abs(d)} = {ans}$ hours."),
             ("Хоёр газрын хооронд хэдэн радиан байна вэ? Аль нь зүүн талд байна вэ?", "How many radians lie between the two places? Which one is further east?"),
             [f"Eq({t} + (Rational({lb.p},{lb.q}) - Rational({la.p},{la.q}))*12, {ans})"])


@A.kind("figure", 2, [(5, 2), (7, 3), (8, 3)])
def _(N, k):
    turn = Q(2 * k, N)
    tip = 1 - turn
    v = [pol(4, 90 + 360 * k * i / N) for i in range(N)]
    a, b, c = v[1], v[0], v[-1]
    m = abs(degrees(atan2(a[1] - b[1], a[0] - b[0]) - atan2(c[1] - b[1], c[0] - b[0])))
    assert near(min(m, 360 - m), float(tip) * 180, 1e-6)
    pts = {f"v{i}": p for i, p in enumerate(v)}
    ids = [f"v{i}" for i in range(N)]
    return P(f"Робот урагш тодорхой зайд яваад байрандаа зүүн тийш ижил өнцгөөр эргэнэ. Үүнийг ${N}$ удаа давтахад анхны цэгтээ, анхны чиглэлээрээ эргэж ирэв. Энэ хугацаанд робот нийт ${k}$ бүтэн эргэлт хийсэн. Түүний мөр нь зурагт үзүүлсэн од юм. Одны нэг үзүүрийн тэмдэглэсэн өнцөг хэдэн радиан вэ?",
             f"A robot goes a fixed distance forward and then turns on the spot to the left, always through the same angle. After doing this ${N}$ times it is back at its first point and faces its first direction. During this time it made ${k}$ full turns in all. Its track is the star in the figure. How many radians is the angle marked at one tip of the star?",
             n(pl(tip)), [w(pl(turn), "turn-for-angle", "Энэ бол роботын нэг удаа эргэх өнцөг. Үзүүрийн өнцөг түүнийг $\\pi$ болтол гүйцээнэ.", "This is the angle of one turn. The angle at the tip completes it to $\\pi$."),
                          w(pl(1 - Q(2, N)), "one-full-turn", f"Нийт эргэлтийг нэг удаа гэж үзжээ. Робот ${k}$ бүтэн эргэлт хийсэн.", f"Only one full turn was counted. The robot made ${k}$."),
                          w(pl(turn / 2), "half-turn", "Энэ бол нэг эргэлтийн өнцгийн хагас.", "This is half of the angle of one turn."), w(pl(2 - turn), "turn-for-angle", "Энэ нь $\\pi$-ээс их. Одны үзүүр хурц өнцөгтэй.", "This is more than $\\pi$. The tip of the star is an acute angle.")],
             (f"${N}$ эргэлт нийлээд ${k} \\cdot 2\\pi = {2 * k}\\pi$, нэг эргэлт ${pl(turn)}$. Робот шулуун явсан бол $\\pi$ өнцөг үүсэх байсан, эргэсэн тул үзүүрийн өнцөг $\\pi - {pl(turn)} = {pl(tip)}$.",
              f"The ${N}$ turns make ${k} \\cdot 2\\pi = {2 * k}\\pi$ together, so one turn is ${pl(turn)}$. Going straight on would make an angle of $\\pi$, and the turn takes away from it: the tip has $\\pi - {pl(turn)} = {pl(tip)}$."),
             ("Нэг удаад хэдэн радиан эргэх вэ? Эргэлт ба үзүүрийн өнцөг нийлээд хэд болох вэ?", "Through how many radians does it turn each time? What do the turn and the angle at the tip make together?"),
             [f"Eq({N}*(1 - Rational({tip.p},{tip.q})), {2 * k})"],
             fig=geo_fig(pts, [seg(ids[i], ids[(i + 1) % N]) for i in range(N)] + [ang("v0", "v1", f"v{N - 1}", color="accent")], height=190))


@A.kind("figure", 3, [(3, 3, (1, 3)), (3, 3, (3, 4)), (3, 2, (1, 2))])
def _(ra, rb, t):
    t = Q(*t)
    ways = {j: (ra - j) + (rb - j) + (float(t) * pi * j) for j in range(0, min(ra, rb) + 1)}
    best = min(ways, key=ways.get)
    assert sorted(ways.values())[1] - ways[best] > .05

    def tx(c, q):
        return rat(c) if q == 0 else pl(q) if c == 0 else f"{rat(c)} + {pl(q)}"
    val = lambda j: tx(ra + rb - 2 * j, t * j)
    ans = val(best)
    st = 60 if t == Q(1, 3) else 45
    pts = {"O": (0, 0), **{f"e{i}": pol(3, st * i) for i in range(360 // st)}, "A": pol(ra, 0), "B": pol(rb, float(t) * 180)}
    objs = [circle("O", i) for i in (1, 2, 3)] + [seg("O", f"e{i}") for i in range(360 // st)]
    more = ra == rb
    big_ = float(t) * pi
    far = min(ra, rb)
    wr = []
    if best:
        wr.append(w(n(ra + rb), "through-centre", f"Энэ бол төвөөр дамжсан зам. Энд өнцөг ${pl(t)} \\approx {big_:.2f}$ радиан, $2$-оос бага тул нумаар явах нь дөт.", f"This is the way through the centre. The angle ${pl(t)} \\approx {big_:.2f}$ is less than $2$ radians, so going along an arc is shorter."))
    else:
        wr.append(w(n(val(far)), "along-the-ring", f"Энэ бол тойрог гудамжаар явсан зам, ойролцоогоор ${ways[far]:.2f}$ км. Төвөөр дамжвал ${ra + rb}$ км.", f"This is the way along the ring, about ${ways[far]:.2f}$ km. Through the centre it is ${ra + rb}$ km."))
    for j in (1, 2):
        if j != best:
            wr.append(w(n(val(j)), "inner-ring", f"Энэ бол ${j}$ км радиустай тойргоор явсан зам, ойролцоогоор ${ways[j]:.2f}$ км. Үүнээс дөт зам бий.", f"This is the way along the ring of radius ${j}$ km, about ${ways[j]:.2f}$ km. There is a shorter one."))
    wr.append(w(n(tx(abs(ra - rb), (2 - t) * far)), "long-way-round", "Тойргоор нөгөө, урт талаар нь тойрчээ.", "This goes round the ring the other, longer way."))
    if best:
        ym = (f"${pl(t)} \\approx {big_:.2f}$ радиан. $r$ радиустай тойргийн нум ${pl(t)} \\cdot r \\approx {big_:.2f}r$, харин төвөөр дамжвал $2r$. Нум богино тул дотогш орох хэрэггүй."
              + (f" Зөвхөн $1$ км дотогш яваад ${rb}$ км радиустай тойргоор явна." if not more else "") + f" Хамгийн дөт зам ${val(best)}$ км.",
              f"${pl(t)} \\approx {big_:.2f}$ radians. On a ring of radius $r$ the arc is ${pl(t)} \\cdot r \\approx {big_:.2f}r$ long, but through the centre it is $2r$. The arc is shorter, so there is no reason to go further in."
              + (f" Go only $1$ km inwards and then along the ring of radius ${rb}$ km." if not more else "") + f" The shortest way is ${val(best)}$ km.")
    else:
        ym = (f"${pl(t)} \\approx {big_:.2f}$ радиан. $r$ радиустай тойргийн нум ${pl(t)} \\cdot r \\approx {big_:.2f}r$, харин төвөөр дамжвал $2r$. $2r$ нь богино тул хамгийн дөт зам төвөөр дамжина: ${ra} + {rb} = {ra + rb}$ км.",
              f"${pl(t)} \\approx {big_:.2f}$ radians. On a ring of radius $r$ the arc is ${pl(t)} \\cdot r \\approx {big_:.2f}r$ long, but through the centre it is $2r$. $2r$ is shorter, so the shortest way goes through the centre: ${ra} + {rb} = {ra + rb}$ km.")
    return P(f"Зурагт хотхоны бүх гудамжийг харуулав: $O$ төвтэй, $1$, $2$, $3$ км радиустай тойргууд ба $O$-оос гарсан шулуун гудамжууд. $OA = {ra}$ км, $OB = {rb}$ км, $\\angle AOB = {pl(t)}$ радиан. Гудамжаар $A$-аас $B$ хүрэх хамгийн дөт зам хэдэн км вэ? Хариуд $\\pi$ гарвал хэвээр үлдээгээрэй.",
             f"The figure shows all the streets of a small town: circles with centre $O$ and radii $1$, $2$ and $3$ km, and straight streets from $O$. $OA = {ra}$ km, $OB = {rb}$ km and $\\angle AOB = {pl(t)}$ radians. How many km long is the shortest way from $A$ to $B$ along the streets? If $\\pi$ appears, leave it in the answer.",
             n(ans), wr, ym,
             ("Нэг тойрог дээрх хоёр цэгийн хооронд нумаар явах уу, төвөөр дамжих уу? Өнцөг хэдэн радианаас их бол төвөөр явах нь дөт вэ?", "Between two points of one ring, is the arc or the way through the centre shorter? From how many radians on does the centre win?"),
             [f"{ra + rb - 2 * best} + {best}*Rational({t.p},{t.q})*pi < {ra + rb - 2 * j} + {j}*Rational({t.p},{t.q})*pi" for j in ways if j != best],
             fig=geo_fig(pts, objs, show="OAB", height=210))


@A.kind("figure", 3, [(1, 2, 7), (1, 3, 5), (3, 2, 6)])
def _(s, m, q):
    d = s * m**q
    vec = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    P_ = lambda dist, j: f"$({dist * vec[j % 4][0]},\\ {dist * vec[j % 4][1]})$"
    f = lambda t: (s * m**(2 * t / pi) * cos(t), s * m**(2 * t / pi) * sin(t))
    path = [tuple(round(c, 4) for c in f(pi * i / 60)) for i in range(61)]
    ends = [(s, 0), (0, s * m), (-s * m * m, 0)]
    for e, t in zip(ends, (0, pi / 2, pi)):
        assert near(f(t)[0], e[0], 1e-9) and near(f(t)[1], e[1], 1e-9)
    big_ = f(q * pi / 2)
    assert near(big_[0], d * vec[q % 4][0], 1e-6) and near(big_[1], d * vec[q % 4][1], 1e-6)
    X = {(1, 2): (-6, 4), (1, 3): (-10, 4), (3, 2): (-14, 6)}[(s, m)]
    Y = {(1, 2): (-2, 4), (1, 3): (-2, 6), (3, 2): (-2, 10)}[(s, m)]
    st = 2 if X[0] < -6 else 1
    if (s, m) == (3, 2):
        X, Y, st = (-15, 6), (-3, 9), 3
    if (s, m) == (1, 3):
        X, Y, st = (-10, 3), (-2, 6), 1
    return P(f"$P$ цэг $O(0,\\ 0)$ цэгийг цагийн зүүний эсрэг тойрон холдсоор мушгиа шугам зурна. Дөрөвний нэг эргэлт бүрд $OP$ зай ижил тоогоор үржигдэнэ. Зурагт энэ шугамын эхний хагас эргэлтийг харуулав. $\\theta$ нь $x$ тэнхлэгийн эерэг чиглэлээс эхэлж хэмжсэн эргэлтийн өнцөг. $\\theta = {pl(Q(q, 2))}$ радиан үед $P$ ямар координаттай байх вэ?",
             f"A point $P$ moves away from $O(0,\\ 0)$ while turning round it anticlockwise, and so draws a spiral. In every quarter turn the distance $OP$ is multiplied by the same number. The figure shows the first half turn of the spiral. $\\theta$ is the angle of turning, measured from the positive $x$-axis. What are the coordinates of $P$ when $\\theta = {pl(Q(q, 2))}$ radians?",
             P_(d, q), [w(P_(d, q + 2), "opposite-side", "Зай зөв, харин цэг тэнхлэгийн эсрэг талд байна.", "The distance is right, but the point is on the other side of the axis."),
                        w(P_(s * m**(q - 1), q), "one-step-short", "Зайг нэг удаа дутуу үржүүлжээ.", "The distance was multiplied once too few."), w(P_(s + q * (m - 1) * s, q), "linear", "Зайг дөрөвний нэг эргэлт бүрд ижил хэмжээгээр нэмжээ. Энд үржүүлнэ.", "The same amount was added in every quarter turn. Here it is multiplied."), w(P_(d, q + 1), "wrong-quarter", "Дөрөвний нэг эргэлтийг нэгээр илүү тоолжээ.", "One quarter turn too many was counted for the direction.")],
             (f"Зургаас $OP$ зай ${s}$, ${s * m}$, ${s * m * m}$ гэж дөрөвний нэг эргэлт бүрд ${m}$ дахин ихэснэ. ${pl(Q(q, 2))} = {q} \\cdot {F('\\pi', 2)}$ тул зай ${'' if s == 1 else str(s) + ' \\cdot '}{m}^{q} = {d}$. Чиглэл нь ${pl(Q(q % 4, 2))}$ өнцгийнхтэй адил, иймд $P{P_(d, q)[1:]}.",
              f"In the figure the distance $OP$ is ${s}$, ${s * m}$, ${s * m * m}$, so every quarter turn multiplies it by ${m}$. ${pl(Q(q, 2))} = {q} \\cdot {F('\\pi', 2)}$, so the distance is ${'' if s == 1 else str(s) + ' \\cdot '}{m}^{q} = {d}$. The direction is that of the angle ${pl(Q(q % 4, 2))}$, so $P{P_(d, q)[1:]}."),
             ("Зургаас мушгиа шугам тэнхлэгүүдийг огтолсон гурван цэгийг уншаарай. Энэ өнцөгт хэдэн дөрөвний нэг эргэлт багтах вэ?", "Read the three points where the spiral meets the axes. How many quarter turns are in this angle?"),
             [f"Eq({s}*{m}**{q}*cos({q}*pi/2), {d * vec[q % 4][0]})", f"Eq({s}*{m}**{q}*sin({q}*pi/2), {d * vec[q % 4][1]})"],
             fig=plane(x=X, y=Y, paths=[path], points=ends, **({"xStep": st, "yStep": st} if st > 1 else {})))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Жишиг өнцөг ба яг утга", "Reference angles and exact values"),
         ("Жишиг өнцөг хэмжээг, мөч тэмдгийг өгнө.", "The reference angle gives the size, the quadrant gives the sign."),
         ("Нэгж тойрог дээрх яг утга, тэмдэг, ижил утгатай бүх өнцгийг олох.", "Find exact values, signs and all angles with the same value on the unit circle."),
         ("Цэгийг нэгж тойрог дээр тавиад $x$ тэнхлэгтэй үүсгэх хурц өнцгийг нь олно. Дараа нь тойргийн бусад тэгш хэмтэй цэгийг шалгана.", "Place the point on the unit circle and find its acute angle with the $x$-axis. Then check the other symmetric points of the circle."))


@B.kind("stripped-drill", 1, [(1, -1, 1), (-1, -1, -1), (1, 1, -1)])
def _(s, c, t):
    quad = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}  # sin, cos
    true = {q: [u == s, v == c, u * v == t] for q, (u, v) in quad.items()}
    none = [q for q in true if not any(true[q])]
    assert len(none) == 1
    z = lambda v: ">" if v > 0 else "<"
    cond = (f"$\\sin\\theta {z(s)} 0$", f"$\\cos\\theta {z(c)} 0$", f"$~\\theta {z(t)} 0$")
    q0 = none[0]
    wr = []
    for q in quad:
        if q != q0:
            h = ", ".join(cd for cd, ok in zip(cond, true[q]) if ok)
            wr.append((n(q), "quadrant-signs", ts((f"Энэ мөчид {h} биелнэ.", f"In this quadrant {h} holds."))))
    u, v = quad[q0]
    st = ts((f"Тэнхлэг дээр ороогүй $\\theta$ өнцгийн цэгийн хувьд гурван нөхцөл өгчээ: {', '.join(cond)}. Гурван мөчид эдгээр нөхцөлийн ядаж нэг нь биелнэ, харин нэг мөчид нэг нь ч биелэхгүй. Тэр мөчийн дугаарыг энгийн цифрээр бичээрэй.",
             f"Three conditions are given for the point of an angle $\\theta$ that is not on an axis: {', '.join(cond)}. In three of the quadrants at least one of them holds, but in one quadrant none of them does. Write the number of that quadrant as an ordinary digit."))
    why = ts((f"Нэг нь ч биелэхгүй бол $\\sin\\theta {z(u)} 0$ ба $\\cos\\theta {z(v)} 0$ байна. Тэр үед $~\\theta {z(u * v)} 0$ болж гурав дахь нөхцөл ч биелэхгүй. Ийм тэмдэгтэй мөчийн дугаар ${q0}$.",
              f"If none holds, then $\\sin\\theta {z(u)} 0$ and $\\cos\\theta {z(v)} 0$. This makes $~\\theta {z(u * v)} 0$, so the third condition fails too. The quadrant with these signs is number ${q0}$."))
    return P(*st, n(q0), wr, why, ("Эхний хоёр нөхцөл хоёулаа биелэхгүй байх мөчийг олоорой.", "Find the quadrant where the first two conditions both fail."),
             [f"{u}*{s} < 0", f"{v}*{c} < 0", f"{u * v}*{t} < 0"])


@B.kind("figure", 2, [(6, 8), (4, 5), (10, 10)])
def _(L, h):
    a = 90 - 30 * h
    X, Y = L * C_(sp.pi * a / 180), L * S_(sp.pi * a / 180)
    X0, Y0 = L * C_(sp.pi * 30 * h / 180), L * S_(sp.pi * 30 * h / 180)
    pts, objs = ax(3.7)
    pts |= {"O": (0, 0)}
    objs += [circle("O", 3)]
    for i in range(1, 13):
        t = 90 - 30 * i
        pts |= {f"i{i}": pol(2.8, t), f"o{i}": pol(3, t), f"n{i}": pol(2.4, t) if i % 3 else pol(2.35, t - 9)}
        objs += [seg(f"i{i}", f"o{i}"), note(f"n{i}", i)]
    ra = a % 360
    ref = min(ra % 180, 180 - ra % 180)
    return P(f"Зурагт цагны нүүрийг координатын хавтгайд байрлуулсан байна. Төв нь координатын эх дээр, $y$ тэнхлэгийн эерэг чиглэл $12$-ыг заана. Цагийн зүүний урт ${L}$ см, $1$ нэгж нь $1$ см. Яг ${h}$ цагт цагийн зүүний үзүүр ямар координаттай байх вэ? Яг утгыг бичээрэй.",
             f"In the figure a clock face is placed on the coordinate plane. Its centre is the origin and the positive $y$-axis points to $12$. The hour hand is ${L}$ cm long and $1$ unit is $1$ cm. What are the coordinates of the tip of the hour hand at exactly ${h}$ o'clock? Give exact values.",
             pr(X, Y), [w(pr(X0, Y0), "clockwise-from-twelve", f"${30 * h}^\\circ$-ыг $x$ тэнхлэгээс цагийн зүүний эсрэг хэмжжээ. Цагийн зүү $y$ тэнхлэгээс цагийн зүүний дагуу эргэдэг.", f"${30 * h}^\\circ$ was measured anticlockwise from the $x$-axis. A clock hand turns clockwise from the $y$-axis."),
                        w(pr(Y, X), "coordinates-swapped", "Координатын байрыг сольжээ. Косинус эхэнд бичигдэнэ.", "The coordinates are swapped. The cosine comes first."), w(pr(-X, Y), "sign", "$x$ координатын тэмдэг буруу. Үзүүр $y$ тэнхлэгийн нөгөө талд байна.", "The sign of the $x$-coordinate is wrong. The tip is on the other side of the $y$-axis."),
                        w(pr(X, -Y), "sign", "$y$ координатын тэмдэг буруу. Үзүүр $x$ тэнхлэгийн нөгөө талд байна.", "The sign of the $y$-coordinate is wrong. The tip is on the other side of the $x$-axis.")],
             (f"$12$-оос ${h}$ хүртэл цагийн зүүний дагуу ${h} \\cdot 30^\\circ = {30 * h}^\\circ$. $x$ тэнхлэгээс хэмжвэл $90^\\circ - {30 * h}^\\circ = {a}^\\circ$, энэ нь ${ra}^\\circ$-тай нэг цэг. Жишиг өнцөг ${ref}^\\circ$. $x = {L}\\cos {ra}^\\circ = {rx(X)}$, $y = {L}\\sin {ra}^\\circ = {rx(Y)}$.",
              f"From $12$ to ${h}$ the hand turns clockwise through ${h} \\cdot 30^\\circ = {30 * h}^\\circ$. Measured from the $x$-axis this is $90^\\circ - {30 * h}^\\circ = {a}^\\circ$, the same point as ${ra}^\\circ$. The reference angle is ${ref}^\\circ$. $x = {L}\\cos {ra}^\\circ = {rx(X)}$, $y = {L}\\sin {ra}^\\circ = {rx(Y)}$."),
             ("Зүүний өнцгийг $x$ тэнхлэгийн эерэг чиглэлээс цагийн зүүний эсрэг хэмжсэн өнцөг болгоорой.", "Change the angle of the hand into one measured anticlockwise from the positive $x$-axis."),
             [f"Eq({L}*sin({h}*pi/6), {X})", f"Eq({L}*cos({h}*pi/6), {Y})"],
             fig=geo_fig(pts, objs, height=210))


@B.kind("figure", 2, [((1, 5),), ((2, 9),), ((3, 8),)])
def _(q):
    q = Q(*q)
    good = [1 - q, 1 + q, 2 - q]
    al = float(q) * pi
    for g in good:
        assert near(abs(sin(float(g) * pi)), sin(al))
    pts, objs = ax(3.9)
    pts |= {"O": (0, 0), "A": (3, 0), "P": pol(3, float(q) * 180)}
    objs += [circle("O", 3), polygon("O", "A", "P", fill=True), seg("O", "P"), seg("P", "A"), ang("O", "A", "P")]
    return P(f"$A(1,\\ 0)$ ба $P$ цэгүүд нэгж тойрог дээр оршино. Зурагт $P$ нь ${pl(q)}$ өнцгийн цэг. $P$ цэг тойргоор хөдлөхөд $OAP$ гурвалжны талбай өөрчлөгдөнө. Талбай нь зурагт байгаатай ижил болох бусад бүх $\\theta$ өнцгийг $0 < \\theta < 2\\pi$ завсарт өсөх дарааллаар бичээрэй.",
             f"The points $A(1,\\ 0)$ and $P$ lie on the unit circle. In the figure $P$ is the point of the angle ${pl(q)}$. When $P$ moves along the circle, the area of triangle $OAP$ changes. Write all the other angles $\\theta$ in the interval $0 < \\theta < 2\\pi$ for which the area is the same as in the figure, in increasing order.",
             lst(good), [w(lst([1 - q]), "lost-solutions", "$x$ тэнхлэгээс доош орших цэгүүдийг орхижээ. Тэнд өндөр нь мөн ижил байж болно.", "The points below the $x$-axis were left out. The height can be the same there too."),
                         w(lst([1 - q, 1 + q]), "lost-solutions", "Дөрөвдүгээр мөчийн өнцгийг орхижээ.", "The angle in the fourth quadrant was left out."), w(lst([Q(1, 2) + q, 1 + q, Q(3, 2) + q]), "quarter-turns", "Цэгийг дөрөвний нэг эргэлтээр эргүүлжээ. Тэгвэл $y$ координатын хэмжээ хадгалагдахгүй.", "The point was turned by quarter turns. That does not keep the size of the $y$-coordinate."),
                         w(lst([2 - q]), "lost-solutions", "Энэ бол зөвхөн $x$ тэнхлэгт тэгш хэмтэй цэг.", "This is only the mirror image in the $x$-axis.")],
             (f"$OA = 1$ суурь өөрчлөгдөхгүй, өндөр нь $|\\sin\\theta|$. Иймд жишиг өнцөг ${pl(q)}$ хэвээр байна: хоёрдугаар мөчид $\\pi - {pl(q)} = {pl(1 - q)}$, гуравдугаар мөчид $\\pi + {pl(q)} = {pl(1 + q)}$, дөрөвдүгээр мөчид $2\\pi - {pl(q)} = {pl(2 - q)}$.",
              f"The base $OA = 1$ stays the same and the height is $|\\sin\\theta|$. So the reference angle is again ${pl(q)}$: $\\pi - {pl(q)} = {pl(1 - q)}$ in the second quadrant, $\\pi + {pl(q)} = {pl(1 + q)}$ in the third and $2\\pi - {pl(q)} = {pl(2 - q)}$ in the fourth."),
             ("$OA$-г суурь гэвэл өндөр нь $P$ цэгийн аль координаттай холбоотой вэ?", "With $OA$ as the base, how is the height related to the coordinates of $P$?"),
             [f"Eq(Abs(sin({sp.sstr(g * sp.pi)})), sin({sp.sstr(q * sp.pi)}))" for g in good], fig=geo_fig(pts, objs, show="OAP", height=200))


@B.kind("explain", 2, [("cos", 6), ("sin", 4), ("cos", 5)])
def _(f, d):
    fn = {"cos": C_, "sin": S_}[f]
    vals = {sp.simplify(fn(sp.pi * i / d)) for i in range(2 * d)}
    num = {round(float(fn(sp.pi * i / d)), 9) + 0.0 for i in range(-60, 60)}
    ans = len(num)
    assert len(vals) == ans
    ax_, ay = ("$x$", "$x$ тэнхлэгт", "in the $x$-axis") if f == "cos" else ("$y$", "$y$ тэнхлэгт", "in the $y$-axis"), None
    same = sum(1 for i in range(2 * d) if near(abs(float(fn(sp.pi * i / d))), 1))
    assert ans == (2 * d - same) // 2 + same
    return P(f"$n$ нь дурын бүхэл тоо. $\\{f} {F('\\pi n', d)}$ илэрхийлэл нийт хэдэн өөр утга авах вэ?",
             f"$n$ can be any integer. How many different values does $\\{f} {F('\\pi n', d)}$ take in all?",
             n(ans), [w(2 * d, "points-for-values", f"Энэ бол тойрог дээрх цэгийн тоо. Өөр цэгүүд {ax_[0]} координатаараа тэнцүү байж болно.", f"This is the number of points on the circle. Different points can have the same {ax_[0]}-coordinate."),
                      w(ans - 1, "one-missing", "Нэг утга дутуу байна. $1$ ба $-1$ утгыг хоёуланг нь тоолсон эсэхээ шалгаарай.", "One value is missing. Check that both $1$ and $-1$ were counted."), w(ans + 1, "one-too-many", "Нэг утгыг хоёр удаа тоолжээ.", "One value was counted twice."), w((ans + 1) // 2, "sign-left-out", "Сөрөг утгуудыг тоолоогүй байна.", "The negative values were left out.")],
             (f"${F('\\pi n', d)}$ өнцгүүд тойрог дээр ${2 * d}$ цэг өгнө, цааш давтагдана. {ax_[1]} тэгш хэмтэй хоёр цэг ижил утгатай. Тэнхлэг дээрх ${same}$ цэг хосгүй, үлдсэн ${2 * d - same}$ цэг хос хосоороо: ${same} + {2 * d - same} : 2 = {ans}$.",
              f"The angles ${F('\\pi n', d)}$ give ${2 * d}$ points on the circle and then repeat. Two points that are mirror images {ax_[2]} have the same value. The ${same}$ points on that axis have no partner, the other ${2 * d - same}$ points form pairs: ${same} + {2 * d - same} : 2 = {ans}$."),
             ("Эдгээр өнцгийн цэгүүдийг тойрог дээр тавиад, ижил координаттайг нь хослуулаарай.", "Mark the points of these angles on the circle and pair those with the same coordinate."),
             [f"Eq({same} + Rational({2 * d - same}, 2), {ans})", f"Ne({f}(pi/{d}), {f}(2*pi/{d}))"])


@B.kind("figure", 3, [((">", (1, 2)), (">", (1, 2)), (30, 60)), ((">", (-1, 2)), (">", "r2"), (45, 120)), (("<", "r2"), (">", (1, 2)), (45, 150))])
def _(cx, cy, iv):
    num = lambda v: (sp.sqrt(2) / 2 if v == "r2" else -sp.sqrt(2) / 2 if v == "-r2" else Q(*v))
    a, b = num(cx[1]), num(cy[1])
    ok = lambda s, u, v: u > v if s == ">" else u < v
    M = 7200
    hit = lambda i: (ok(cx[0], cos(2 * pi * (i + .5) / M), float(a)), ok(cy[0], sin(2 * pi * (i + .5) / M), float(b)))
    both = sum(all(hit(i)) for i in range(M))
    px, py = Q(sum(hit(i)[0] for i in range(M)), M), Q(sum(hit(i)[1] for i in range(M)), M)
    ans = Q(both, M)
    assert ans == Q(iv[1] - iv[0], 360) and all(all(hit(i)) == (iv[0] < 360 * (i + .5) / M < iv[1]) for i in range(M))
    pts, objs = ax(3.9)
    fa, fb = 3 * float(a), 3 * float(b)
    pts |= {"O": (0, 0), "v1": (fa, -3.6), "v2": (fa, 3.6), "h1": (-3.6, fb), "h2": (3.6, fb)}
    objs += [circle("O", 3), seg("v1", "v2", dashed=True), seg("h1", "h2", dashed=True)]
    X, Y = f"x {cx[0]} {rx(a)}", f"y {cy[0]} {rx(b)}"
    return P(f"$0 \\le \\theta < 2\\pi$ байх $\\theta$ өнцгийг санамсаргүйгээр авна. Бүх өнцөг ижил боломжтой. Зурагт нэгж тойрог ба $x = {rx(a)}$, $y = {rx(b)}$ шулуунуудыг (тасархай) харуулав. $\\theta$ өнцгийн цэгийн координат ${X}$ ба ${Y}$ хоёр нөхцөлийг зэрэг хангах магадлалыг бутархайгаар бичээрэй.",
             f"An angle $\\theta$ with $0 \\le \\theta < 2\\pi$ is taken at random, and all angles are equally likely. The figure shows the unit circle and the lines $x = {rx(a)}$ and $y = {rx(b)}$ (dashed). Find the probability that the coordinates of the point of $\\theta$ satisfy both ${X}$ and ${Y}$. Write it as a fraction.",
             n(ans), [w(px, "one-condition", f"Энэ бол зөвхөн ${X}$ нөхцөлийн магадлал.", f"This is the probability of ${X}$ alone."), w(py, "one-condition", f"Энэ бол зөвхөн ${Y}$ нөхцөлийн магадлал.", f"This is the probability of ${Y}$ alone."),
                      w(px * py, "independence-assumed", "Хоёр магадлалыг үржүүлжээ. Нэг цэгийн хоёр координат бие биеэсээ хамааралтай.", "The two probabilities were multiplied. The two coordinates of one point depend on each other."), w(2 * ans, "half-turn-for-whole", "Нумыг $\\pi$-д хуваажээ. Бүтэн эргэлт $2\\pi$.", "The arc was divided by $\\pi$. A full turn is $2\\pi$.")],
             (f"$\\cos\\theta {cx[0]} {rx(a)}$ ба $\\sin\\theta {cy[0]} {rx(b)}$ зэрэг биелэх нум ${pl(Q(iv[0], 180))} < \\theta < {pl(Q(iv[1], 180))}$. Урт нь ${pl(Q(iv[1], 180))} - {pl(Q(iv[0], 180))} = {pl(Q(iv[1] - iv[0], 180))}$. Магадлал ${pl(Q(iv[1] - iv[0], 180))} : 2\\pi = {rat(ans)}$.",
              f"The arc where $\\cos\\theta {cx[0]} {rx(a)}$ and $\\sin\\theta {cy[0]} {rx(b)}$ hold together is ${pl(Q(iv[0], 180))} < \\theta < {pl(Q(iv[1], 180))}$. Its length is ${pl(Q(iv[1], 180))} - {pl(Q(iv[0], 180))} = {pl(Q(iv[1] - iv[0], 180))}$. The probability is ${pl(Q(iv[1] - iv[0], 180))} : 2\\pi = {rat(ans)}$."),
             ("Шулуун бүр тойргийг ямар өнцөг дээр огтлох вэ? Хоёр нөхцөлийг зэрэг хангах нумыг олоорой.", "At what angles does each line cut the circle? Find the arc that satisfies both conditions."),
             [f"Eq(Rational({iv[1]} - {iv[0]}, 360), Rational({ans.p},{ans.q}))"], fig=geo_fig(pts, objs, height=200))


@B.kind("multi-step", 3, [(0,), (1,), (2,)])
def _(i):
    s, c = sp.symbols("s c")
    row = [("\\cos\\theta + 1", "2\\sin^2\\theta - \\sin\\theta", lambda t: 2 * S_(t)**2 - S_(t), "\\sin\\theta(2\\sin\\theta - 1)", ("\\sin\\theta = 0", "\\sin\\theta = \\frac{1}{2}"), ([0, 1], [Q(1, 6), Q(5, 6)])),
           ("\\sin\\theta", "4\\cos^2\\theta - 1", lambda t: 4 * C_(t)**2 - 1, "(2\\cos\\theta - 1)(2\\cos\\theta + 1)", ("\\cos\\theta = \\frac{1}{2}", "\\cos\\theta = -\\frac{1}{2}"), ([Q(1, 3), Q(5, 3)], [Q(2, 3), Q(4, 3)])),
           ("2\\sin\\theta", "\\cos\\theta - 2\\cos^2\\theta", lambda t: C_(t) - 2 * C_(t)**2, "\\cos\\theta(1 - 2\\cos\\theta)", ("\\cos\\theta = 0", "\\cos\\theta = \\frac{1}{2}"), ([Q(1, 2), Q(3, 2)], [Q(1, 3), Q(5, 3)]))][i]
    top, bot, f, fac, eq, (g1, g2) = row
    sol = [Q(j, 60) for j in range(120) if abs(float(f(sp.pi * j / 60))) < 1e-12]
    fl = [float(f(2 * pi * (j + .5) / 5000)) for j in range(5000)]
    assert sol == sorted(g1 + g2) and sum(1 for a, b in zip(fl, fl[1:] + fl[:1]) if a * b < 0) == 4
    return P(f"$0 \\le \\theta < 2\\pi$ завсарт ${F(top, bot)}$ бутархай утгагүй болох бүх $\\theta$ өнцгийг радианаар, өсөх дарааллаар бичээрэй.",
             f"Write all the angles $\\theta$ in $0 \\le \\theta < 2\\pi$ for which the fraction ${F(top, bot)}$ has no value, in radians and in increasing order.",
             lst(sol), [w(lst(g1), "lost-solutions", f"${eq[1]}$ тохиолдлыг орхижээ.", f"The case ${eq[1]}$ was left out."), w(lst(g2), "lost-solutions", f"${eq[0]}$ тохиолдлыг орхижээ.", f"The case ${eq[0]}$ was left out."),
                        w(lst(sorted([g1[0], g2[0]])), "lost-solutions", "Тэгшитгэл бүрээс нэг л өнцөг авчээ. Нэг бүтэн эргэлтэд тус бүр хоёр шийдтэй.", "Only one angle was taken from each equation. In one full turn each has two solutions.")],
             (f"Бутархайн хуваарь $0$ байхад утгагүй. ${bot} = {fac} = 0$. ${eq[0]}$ бол $\\theta = {pl(g1[0])}$, ${pl(g1[1])}$. ${eq[1]}$ бол $\\theta = {pl(g2[0])}$, ${pl(g2[1])}$.",
              f"A fraction has no value when its denominator is $0$. ${bot} = {fac} = 0$. ${eq[0]}$ gives $\\theta = {pl(g1[0])}$, ${pl(g1[1])}$. ${eq[1]}$ gives $\\theta = {pl(g2[0])}$, ${pl(g2[1])}$."),
             ("Хуваарийг үржигдэхүүн болгон задалж, үржигдэхүүн бүрийг тэгтэй тэнцүүлээрэй.", "Factor the denominator and set each factor equal to zero."),
             [f"Eq(simplify({sp.sstr(f(g * sp.pi))}), 0)" for g in sol])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Синус, косинусын график", "Graphs of sine and cosine"),
         ("$y = a\\sin bx + k$ графикийн амплитуд $|a|$, дундаж шугам $y = k$, үе $\\frac{2\\pi}{b}$ ($b > 0$).", "The graph of $y = a\\sin bx + k$ has amplitude $|a|$, midline $y = k$ and period $\\frac{2\\pi}{b}$ ($b > 0$)."),
         ("$a$, $b$, $k$ өөрчлөгдөхөд графикт юу болохыг хэлж, графикаас хөдөлгөөнийг унших.", "Say what $a$, $b$ and $k$ do to the graph, and read a motion from graphs."),
         ("Өндрийг $a$, $k$-аар, хэвтээ зайг $b$-ээр тусад нь шалгана.", "Check heights with $a$ and $k$, and horizontal distances with $b$, one at a time."))


@C.kind("figure", 1, [(3, 8, "cos", -1, "sin", (0, 3), 6), (2, 4, "-cos", -1, "sin", (0, 2), 3), (4, 12, "sin", -1, "cos", (-4, 0), 9)])
def _(r, T, fx, sy, fy, goal, ans):
    om = 2 * pi / T
    X = {"cos": lambda t: r * cos(om * t), "-cos": lambda t: -r * cos(om * t), "sin": lambda t: r * sin(om * t)}[fx]
    Y = {"sin": lambda t: sy * r * sin(om * t), "cos": lambda t: sy * r * cos(om * t)}[fy]
    hit = [t for t in range(T + 1) if near(X(t), goal[0], 1e-9) and near(Y(t), goal[1], 1e-9)]
    assert hit == [ans]
    q = T // 4
    where = {q * j: (round(X(q * j)) + 0, round(Y(q * j)) + 0) for j in range(4)}
    wr = [w(un(t, "секунд", "seconds"), "other-moment", f"$t = {t}$ үед цэг ${pt(*c)}$ дээр байна.", f"At $t = {t}$ the point is at ${pt(*c)}$.") for t, c in where.items() if t != ans]
    zero = "x" if goal[0] == 0 else "y"
    oth, val = ("y", goal[1]) if zero == "x" else ("x", goal[0])
    zs = [t for t in where if where[t][0 if zero == "x" else 1] == 0]
    return P(f"Цэг координатын эх дээр төвтэй тойргоор жигд хөдөлнө. Зурагт түүний $x$ координатыг улбар шараар, $y$ координатыг цэнхрээр, $t$ хугацаанаас (секунд) хамааруулан үзүүлэв. График нэг бүтэн эргэлтийг харуулна. $t$ хэд байхад цэг ${pt(*goal)}$ дээр байх вэ?",
             f"A point moves steadily along a circle with its centre at the origin. The figure shows its $x$-coordinate in orange and its $y$-coordinate in blue, both against the time $t$ in seconds, for one full turn. At what time $t$ is the point at ${pt(*goal)}$?",
             un(ans, "секунд", "seconds"), wr,
             (f"${zero} = 0$ байх мөчүүд: $t = {zs[0]}$ ба $t = {zs[1]}$. Эдгээрээс ${oth} = {val}$ байх нь $t = {ans}$. Хоёр графикийг нэг мөчид зэрэг уншина.",
              f"${zero} = 0$ at $t = {zs[0]}$ and at $t = {zs[1]}$. Of these, ${oth} = {val}$ at $t = {ans}$. Both graphs are read at the same moment."),
             ("Нэг координат $0$ байх мөчүүдийг эхлээд олоорой. Тэнд нөгөө график ямар утгатай вэ?", "First find the moments when one coordinate is $0$. What value does the other graph have there?"),
             [f"Eq({ {'cos': '', '-cos': '-', 'sin': ''}[fx]}{r}*{fx.strip('-')}(2*pi*{ans}/{T}), {goal[0]})", f"Eq({sy}*{r}*{fy}(2*pi*{ans}/{T}), {goal[1]})"],
             fig=plane(x=(0, T), y=(-r - 1, r + 1), data=True, xLabel="t", yLabel="x, y", **two(curve(X, (0, T), (-r - 1, r + 1)), curve(Y, (0, T), (-r - 1, r + 1)))))


@C.kind("modelling", 2, [(0,), (1,), (2,)])
def _(i):
    a, f, c, u, mn, en, big_, var = [
        (20, "sin", Q(1, 5), 60, "Усан дээрх хөвүүр дундаж түвшнээсээ $h$ см дээр байна (доор бол $h < 0$)", "A float on the water is $h$ cm above its middle level ($h < 0$ below it)", (("секунд", "минут"), ("seconds", "minutes")), "T"),
        (30, "cos", Q(1, 15), 60, "Аварга эргэх дугуйн нэг суудал дугуйн төвөөс $h$ м дээр байна (доор бол $h < 0$)", "A seat of a Ferris wheel is $h$ m above the centre of the wheel ($h < 0$ below it)", (("минут", "цаг"), ("minutes", "hours")), "T"),
        (5, "cos", Q(1, 12), 24, "Агаарын температур хоногийн дундаж утгаас $h$ градусаар их байна (бага бол $h < 0$)", "The air temperature is $h$ degrees above the mean of the day ($h < 0$ below it)", (("цаг", "хоног"), ("hours", "days")), "T")][i]
    nw = c * u
    pv = lambda q, v: F(("" if Q(q).p == 1 else str(Q(q).p)) + f"\\pi {v}", Q(q).q) if Q(q).q > 1 else f"{pl(q)} {v}"
    g = lambda q, v: f"h = {a}\\{f} {pv(q, v)}"
    for t in (0.1, 0.37, 1.9):
        assert near(getattr(__import__("math"), f)(float(c) * pi * u * t), getattr(__import__("math"), f)(float(nw) * pi * t), 1e-9)
    per = 2 / nw
    return P(f"{mn}: ${g(c, 't')}$. Энд $t$ нь {big_[0][0]}аар хэмжсэн хугацаа. Ижил хөдөлгөөнийг $T$ {big_[0][1]}аас хамааруулж $h = {a}\\{f} bT$ хэлбэрийн томьёогоор бичээрэй.".replace("минутаас", "минутаас").replace("хоногаас", "хоногоос").replace("секундаар", "секундээр"),
             f"{en}: ${g(c, 't')}$. Here $t$ is the time in {big_[1][0]}. Write a formula of the form $h = {a}\\{f} bT$ for the same motion, with the time $T$ in {big_[1][1]}.",
             n(g(nw, "T")), [w(n(g(c / u, "T")), "wrong-direction", f"${u}$-т хуваажээ. $t = {u}T$ тул үржүүлнэ.".replace(f"${u}$-т", W(u, "dat")), f"The number was divided by ${u}$. Since $t = {u}T$, it has to be multiplied."),
                             w(n(g(c, "T")), "unit-ignored", "Хугацааны нэгж өөрчлөгдсөнийг тооцоогүй байна.", "The change of the unit of time was ignored."), w(n(g(2 * nw, "T")), "factor-two", "Коэффициент $2$ дахин их гарчээ. Томьёонд $t$-г л $T$-ээр солино.", "The coefficient is $2$ times too large. Only $t$ is to be replaced by $T$.")],
             (f"$1$ {big_[0][1]} нь ${u}$ {big_[0][0]}, иймд $t = {u}T$. ${pl(c)} \\cdot {u}T = {pv(nw, 'T')}$, томьёо ${g(nw, 'T')}$. Шалгалт: үе нь ${rat(2 / c)}$ {big_[0][0]}, өөрөөр хэлбэл ${rat(per)}$ {big_[0][1]}.",
              f"$1$ {big_[1][1][:-1]} is ${u}$ {big_[1][0]}, so $t = {u}T$. ${pl(c)} \\cdot {u}T = {pv(nw, 'T')}$ and the formula is ${g(nw, 'T')}$. Check: the period is ${rat(2 / c)}$ {big_[1][0]}, that is ${rat(per)}$ of {'a' if i != 1 else 'an'} {big_[1][1][:-1]}." if per != 1 else
              f"$1$ {big_[1][1][:-1]} is ${u}$ {big_[1][0]}, so $t = {u}T$. ${pl(c)} \\cdot {u}T = {pv(nw, 'T')}$ and the formula is ${g(nw, 'T')}$. Check: the period is ${rat(2 / c)}$ {big_[1][0]}, that is ${rat(per)}$ {big_[1][1][:-1]}."),
             ("$t$-г $T$-ээр илэрхийлээд томьёонд орлуулаарай.", "Write $t$ in terms of $T$ and put it into the formula."),
             [f"Eq(Rational({c.p},{c.q})*{u}, {nw})", f"Eq(2/Rational({c.p},{c.q})/{u}, Rational({per.p},{per.q}))"])


WAVE = [
    (0, "$k > a$ бол график $x$ тэнхлэгийг огтлохгүй.", "If $k > a$, the graph does not meet the $x$-axis.", "Хамгийн бага утга $k - a$. $k > a$ үед энэ нь эерэг тул график бүхэлдээ $x$ тэнхлэгээс дээш байна.", "The least value is $k - a$. For $k > a$ it is positive, so the whole graph lies above the $x$-axis.",
     {1: ("$k > a$ мөртөө тэнхлэгт хүрэх жишээ байхгүй: хамгийн бага утга $k - a > 0$.", "There is no example with $k > a$ that reaches the axis: the least value is $k - a > 0$."), 2: ("$y = \\sin x + 2$ графикийг шалгаарай. Хамгийн бага утга нь $1$.", "Test $y = \\sin x + 2$. Its least value is $1$.")}),
    (2, "Хамгийн их ба хамгийн бага утгын ялгавар нь амплитудтай тэнцүү.", "The greatest value minus the least value is equal to the amplitude.", "Хамгийн их утга $k + a$, хамгийн бага утга $k - a$, ялгавар нь $2a$. $a > 0$ тул $2a \\ne a$.", "The greatest value is $k + a$, the least is $k - a$, and the difference is $2a$. Since $a > 0$, $2a \\ne a$.",
     {0: ("$y = 3\\sin x$ графикт ялгавар $3 - (-3) = 6$, амплитуд $3$.", "For $y = 3\\sin x$ the difference is $3 - (-3) = 6$ and the amplitude is $3$."), 1: ("Ялгавар үргэлж $2a$ байна. $2a = a$ болох нь зөвхөн $a = 0$ үед, харин $a > 0$ гэж өгсөн.", "The difference is always $2a$. $2a = a$ needs $a = 0$, but $a > 0$ is given.")}),
    (1, "График координатын эхийг дайрна.", "The graph passes through the origin.", "$x = 0$ үед $y = k$. $k = 0$ бол дайрна: $y = 2\\sin x$. $k \\ne 0$ бол дайрахгүй: $y = 2\\sin x + 1$.", "At $x = 0$ we have $y = k$. For $k = 0$ it does: $y = 2\\sin x$. For $k \\ne 0$ it does not: $y = 2\\sin x + 1$.",
     {0: ("$y = 2\\sin x + 1$ график $(0,\\ 1)$ цэгийг дайрна.", "The graph of $y = 2\\sin x + 1$ passes through $(0,\\ 1)$."), 2: ("$y = 2\\sin x$ график $(0,\\ 0)$ цэгийг дайрна.", "The graph of $y = 2\\sin x$ passes through $(0,\\ 0)$.")}),
]


@C.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    ex = [(a, k) for a in (.5, 1, 2, 3) for k in (-4, -1, 0, 1, 2.5, 4)]
    truth = [[k - a > 0 for a, k in ex if k > a], [near((k + a) - (k - a), a) for a, k in ex], [k == 0 for a, k in ex]][i]
    assert WAVE[i][0] == (0 if all(truth) else 1 if any(truth) else 2)
    return claim(WAVE[i], ("$y = a\\sin bx + k$ функцийн $a > 0$, $b > 0$ ба $x$ дурын бодит тоо.", "In $y = a\\sin bx + k$ we have $a > 0$, $b > 0$, and $x$ can be any real number."),
                 ("Хамгийн их, хамгийн бага утгыг ба $x = 0$ үеийн утгыг $a$, $k$-аар бичээрэй.", "Write the greatest value, the least value and the value at $x = 0$ in terms of $a$ and $k$."))


@C.kind("figure", 3, [(3, "sin", 6, 0, 12), (2, "sin", 6, 1, 12), (5, "cos", 3, 0, 9)])
def _(a, f, d, k, N):
    fn = {"sin": S_, "cos": C_}[f]
    val = {i: a * fn(sp.pi * i / d) + k for i in range(N + 1)}
    good = [i for i in val if val[i].is_integer]
    ans = len(good)
    peaks = [i for i in good if near(abs(float(val[i] - k)), a)]
    mid = [i for i in good if val[i] == k]
    half = [i for i in good if i not in peaks and i not in mid]
    fl = getattr(__import__("math"), f)
    g = lambda t: a * fl(pi * t / d) + k
    lo, hi = k - a - 1, k + a + 1
    ex = f"{a}\\{f} {F('\\pi x', d)}" + (f" + {k}" if k else "")
    show = lambda L: ", ".join(map(str, L))
    if half:
        yy = (f"$x = {show(half)}$ үед $\\{f} {F('\\pi x', d)} = \\pm {F(1, 2)}$, $y$ бүхэл.", f"For $x = {show(half)}$ we have $\\{f} {F('\\pi x', d)} = \\pm {F(1, 2)}$ and $y$ is whole.")
    else:
        yy = (f"$\\{f} {F('\\pi x', d)} = \\pm {F(1, 2)}$ үед $y = \\pm {rat(Q(a, 2))}$, бүхэл биш.", f"Where $\\{f} {F('\\pi x', d)} = \\pm {F(1, 2)}$ we get $y = \\pm {rat(Q(a, 2))}$, which is not whole.")
    mm = (f"$x = {show(mid)}$ үед $y = {k}$, $x = {show(peaks)}$ үед $y$ хамгийн их эсвэл хамгийн бага утгатай.", f"For $x = {show(mid)}$ we have $y = {k}$, and for $x = {show(peaks)}$ $y$ has its greatest or least value.") if mid else \
         (f"$x = {show(peaks)}$ үед $y$ хамгийн их эсвэл хамгийн бага утгатай.", f"For $x = {show(peaks)}$ $y$ has its greatest or least value.")
    other = [i for i in val if i not in good and i not in (half or [])]
    irr = [i for i in other if not val[i].is_rational]
    im = (" Бусад бүхэл $x$ дээр утга нь иррационал.", " At the other whole $x$ the value is irrational.") if irr else ("", "")
    return P(f"Зурагт $y = {ex}$ функцийн графикийг $0 \\le x \\le {N}$ завсарт харуулав. Энэ графикийн хэдэн цэгийн хоёр координат хоёулаа бүхэл тоо вэ?",
             f"The figure shows the graph of $y = {ex}$ for $0 \\le x \\le {N}$. How many points of this graph have two whole-number coordinates?",
             n(ans), [w(N + 1, "x-only", "Энэ бол бүхэл $x$-ийн тоо. $y$ бас бүхэл байх ёстой.", "This is the number of whole $x$. $y$ has to be whole too."), w(len(peaks) or 1, "peaks-only", "Зөвхөн хамгийн их, хамгийн бага утгатай цэгүүдийг тоолжээ.", "Only the points with the greatest and least values were counted."),
                      w(ans - 1, "end-left-out", "Завсрын нэг үзүүрийг орхижээ. $x = 0$ үеийн цэгийг ч тоолно.", "One end of the interval was left out. The point at $x = 0$ counts too."), w(len(peaks) + len(mid) if half else ans + 2, "wrong-count", "Синус, косинусын $\\pm \\frac{1}{2}$ утгыг дахин шалгаарай.", "Check again the points where the sine or cosine is $\\pm \\frac{1}{2}$.")],
             (f"{mm[0]} {yy[0]}{im[0]} Нийт ${ans}$ цэг.", f"{mm[1]} {yy[1]}{im[1]} That makes ${ans}$ points."),
             (f"Бүхэл $x$ бүрд $\\{f} {F('\\pi x', d)}$-ийн яг утгыг олоорой. Аль нь ${a}$-аар үржүүлэхэд бүхэл болох вэ?".replace(f"${a}$-аар", W(a, "ins")), f"Find the exact value of $\\{f} {F('\\pi x', d)}$ for every whole $x$. Which of them become whole when multiplied by ${a}$?"),
             [f"Eq({len(mid)} + {len(peaks)} + {len(half)}, {ans})"] + [f"Eq({a}*{f}(pi*{i}/{d}) + {k}, {val[i]})" for i in good],
             fig=plane(x=(0, N), y=(lo, hi), data=True, xLabel="x", yLabel="y", paths=curve(g, (0, N), (lo, hi), 160)))


@C.kind("figure", 3, [(3, "sin", 2, (2, 1)), (4, "cos", 3, (1, 2)), (2, "sin", 1, (3, 1))])
def _(a, f, b, p):
    p = Q(*p)
    A2, B2 = a * p, b / p

    def eq(a_, b_):
        b_ = Q(b_)
        arg = "x" if b_ == 1 else f"{b_}x" if b_.q == 1 else F("x" if b_.p == 1 else f"{b_.p}x", b_.q)
        return f"y = {'' if a_ == 1 else rat(a_)}\\{f} {arg}"
    fl = getattr(__import__("math"), f)
    f1, f2 = (lambda t: a * fl(b * t)), (lambda t: float(A2) * fl(float(B2) * t))
    for t in (.3, 1.1, 2.7):
        assert near(f2(float(p) * t), float(p) * f1(t))
    pk = Q(1, 2) / b if f == "sin" else Q(2) / b
    hi = {2: Q(2), Q(1, 2): Q(2), 3: Q(6)}[p]
    m = int(max(a, A2)) + 1
    pts = {"A": (pk, a), "B": (pk * p, A2)}
    fig = gf([f1, f2], 0, hi, hi / 8, (-m, m), nox=True, noy=True, pts=pts, blue=(1,), more=[(0, 0, *(pts["A"] if p < 1 else pts["B"]), {"dashed": True})], height=190)
    pw = rat(p)
    return P(f"Улбар шар график нь ${eq(a, b)}$ функцийнх. Түүний цэг бүрийг координатын эх дээр төвтэй, ${pw}$ коэффициенттэй гомотетоор буулгахад цэнхэр график гарав. $A$ цэг $B$ цэгт буусан. Цэнхэр графикийн тэгшитгэлийг $y = a\\{f} bx$ хэлбэрээр бичээрэй.",
             f"The orange graph is that of ${eq(a, b)}$. Every point of it was mapped by the dilation with centre at the origin and scale factor ${pw}$, which gave the blue graph. The point $A$ went to $B$. Write the equation of the blue graph in the form $y = a\\{f} bx$.",
             n(eq(A2, B2)), [w(n(eq(A2, b)), "height-only", "Зөвхөн өндрийг өөрчилжээ. Гомотет хэвтээ зайг ч өөрчилнө.", "Only the heights were changed. A dilation changes the horizontal distances too."),
                             w(n(eq(A2, b * p)), "inverse-factor", "Үе ба $b$ урвуу хамааралтай: үе ихсэхэд $b$ багасна.", "The period and $b$ go opposite ways: a longer period means a smaller $b$."), w(n(eq(a, B2)), "width-only", "Зөвхөн үеийг өөрчилжээ. Амплитуд ч өөрчлөгдөнө.", "Only the period was changed. The amplitude changes too.")],
             (f"Гомотет бүх уртыг ${pw}$ гэсэн коэффициентоор үржүүлнэ. Амплитуд ${rat(a)} \\cdot {pw} = {rat(A2)}$. Үе ${pl(Q(2) / b)} \\cdot {pw} = {pl(Q(2) / B2)}$ тул $b = 2\\pi : {pl(Q(2) / B2)} = {rat(B2)}$. Тэгшитгэл ${eq(A2, B2)}$.",
              f"The dilation multiplies all lengths by ${pw}$. The amplitude becomes ${rat(a)} \\cdot {pw} = {rat(A2)}$. The period becomes ${pl(Q(2) / b)} \\cdot {pw} = {pl(Q(2) / B2)}$, so $b = 2\\pi : {pl(Q(2) / B2)} = {rat(B2)}$. The equation is ${eq(A2, B2)}$."),
             ("Амплитуд ба үе тус бүр хэд дахин өөрчлөгдөх вэ?", "By what factor do the amplitude and the period change?"),
             [f"Eq({A2}*{f}(Rational({B2.p},{B2.q})*Rational({p.p},{p.q})*pi/7), Rational({p.p},{p.q})*{a}*{f}({b}*pi/7))"], fig=fig)


@C.kind("reverse", 3, [(4, "sin", 1, Q(3), 1), (-2, "cos", 0, Q(5), 1), (3, "cos", 2, Q(4), -1)])
def _(a, f, k, L, up):
    q = 1 if f == "cos" else Q(1, 2)
    b = q / L
    fl = getattr(__import__("math"), f)
    ok = lambda bb: all((a * fl(bb * float(L) * (i + 1) / 400) - a * fl(bb * float(L) * i / 400)) * up >= -1e-12 for i in range(400))
    assert ok(float(b) * pi) and not ok(float(b) * pi * 1.01)
    ex = f"y = {a}\\{f} bx" + (f" + {k}" if k else "")
    lim = pl(q)
    mv = ("буурахгүй", "never decreases") if up > 0 else ("өсөхгүй", "never increases")
    tr = {(4): ("Синус $0$-ээс", "The sine rises from $0$ to"), (-2): ("Косинус $0$-ээс", ""), (3): ("", "")}
    word = ("өснө", "rises") if up > 0 else ("буурна", "falls")
    turn = ("буурч", "falling") if up > 0 else ("өсөж", "rising")
    return P(f"$b > 0$. ${ex}$ функц $0 \\le x \\le {L}$ завсарт огт {mv[0]}. $b$-ийн хамгийн их боломжит утгыг олоорой. $x$ радианаар хэмжигдэх $bx$ өнцөгт орно, $\\pi$-г хариунд үлдээгээрэй.".replace(" $x$ радианаар хэмжигдэх $bx$ өнцөгт орно, $\\pi$-г хариунд үлдээгээрэй.", " $bx$ өнцөг радианаар. Хариунд $\\pi$-г үлдээгээрэй."),
             f"$b > 0$. On the interval $0 \\le x \\le {L}$ the function ${ex}$ {mv[1]}. Find the greatest possible value of $b$. The angle $bx$ is in radians. Leave $\\pi$ in the answer.",
             n(pl(b)), [w(n(pl(2 / L)), "whole-period", f"Тэгвэл завсарт бүтэн нэг үе багтаж, функц өсөх ч, буурах ч болно.", "Then a whole period fits into the interval, and the function both rises and falls."),
                        w(n(pl((Q(3, 2) - q) / L)), "wrong-turning-point", (f"Энэ үед завсрын төгсгөлд $bx = {pl(Q(3, 2) - q)}$ байна. " + ("Функц үүнээс өмнө эргэнэ." if q == Q(1, 2) else "$b$-г цааш ихэсгэж болно.")), (f"Then $bx = {pl(Q(3, 2) - q)}$ at the end of the interval. " + ("The function turns before that." if q == Q(1, 2) else "$b$ can still be made larger."))),
                        w(n(pl(q)), "length-left-out", f"Энэ бол $bx$-ийн хамгийн их утга. Үүнийг завсрын урт ${L}$-д хуваана.".replace(f"${L}$-д", W(int(L), "dat")), f"This is the greatest value of $bx$. It still has to be divided by ${L}$, the length of the interval."), w(n(pl(q * L)), "multiplied", f"$b \\cdot {L}$ нь ${lim}$-ээс хэтэрч болохгүй. Үржүүлэх биш, хуваана.".replace(f"${lim}$-ээс", f"${lim}$ радианаас"), f"$b \\cdot {L}$ must not be greater than ${lim}$. Divide, do not multiply.")],
             (f"$bx$ өнцөг $0$-ээс ${L}b$ хүртэл өснө. ${ex.replace('bx', 't').replace('y = ', '')}$ илэрхийлэл $t = 0$-ээс $t = {lim}$ хүртэл {word[0]}, түүнээс цааш {turn[0]} эхэлнэ. Иймд ${L}b \\le {lim}$, хамгийн их нь $b = {pl(b)}$.",
              f"The angle $bx$ grows from $0$ to ${L}b$. The expression ${ex.replace('bx', 't').replace('y = ', '')}$ {word[1]} from $t = 0$ to $t = {lim}$ and starts {turn[1]} after that. So ${L}b \\le {lim}$, and the greatest value is $b = {pl(b)}$."),
             ("График $x = 0$-ээс эхлээд анх хаана эргэх вэ? Тэр цэг завсраас гадна эсвэл яг төгсгөлд байх ёстой.", "Where does the graph turn for the first time after $x = 0$? That point must not be inside the interval."),
             [f"Eq(Rational({b.p},{b.q})*{L}, Rational({Q(q).p},{Q(q).q}))"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Долгион бусад загвартай уулзахад", "Waves meet other models"),
         ("Долгион бол загвар: бие, гурвалжин, өөр функцтэй холбогдож болно.", "A wave is a model: it can be joined with a solid, a triangle or another function."),
         ("Долгионы томьёо, графикийг эзлэхүүн, талбай, квадрат функц, шулуунтай хамт хэрэглэх.", "Use the formula or graph of a wave together with volume, area, a quadratic function or a line."),
         ("Дундаж шугам, амплитуд, үе юуг илэрхийлж байгааг эхлээд нэрлэнэ.", "First say what the midline, the amplitude and the period stand for."))


@D.kind("modelling", 1, [(3, 36, 9, "sin", 6), (2, 20, 6, "sin", 12), (5, 75, 25, "cos", 4)])
def _(r, k, a, f, d):
    top = Q(k + a, r * r)
    assert a < k
    ex = f"{k}\\pi {'+' if f == 'sin' else '-'} {a}\\pi\\{f} {F('\\pi t', d)}"
    m = lambda v: un(dec(v) if Q(v).q in (2, 4, 5) else v, "м", "m")
    return P(f"$r = {r}$ м радиустай цилиндр саванд байгаа усны эзлэхүүн $V = {ex}$ м³ томьёогоор өөрчлөгдөнө. $t$ нь цагаар хэмжсэн хугацаа, өнцөг радианаар. Усны гүн хамгийн ихдээ хэдэн метр болох вэ?",
             f"The volume of the water in a cylindrical tank of radius $r = {r}$ m changes by the formula $V = {ex}$ m³. $t$ is the time in hours and the angle is in radians. How many metres is the greatest depth of the water?",
             m(top), [w(m(Q(k, r * r)), "midline-for-maximum", "Энэ бол дундаж гүн.", "This is the middle depth."), w(m(Q(k - a, r * r)), "minimum", "Энэ бол хамгийн бага гүн.", "This is the least depth."), w(m(Q(k + a, r)), "radius-not-squared", "Суурийн талбай $\\pi r^2$, $\\pi r$ биш.", "The area of the base is $\\pi r^2$, not $\\pi r$."), w(m(Q(k + a)), "volume-for-depth", "Энэ тоог $\\pi$-ээр үржүүлбэл хамгийн их эзлэхүүн гарна. Гүнийг олохдоо суурийн талбайд хуваана.", "Times $\\pi$ this is the greatest volume. For the depth, divide by the area of the base.")],
             (f"Суурийн талбай $\\pi \\cdot {r}^2 = {r * r}\\pi$ м². Хамгийн их эзлэхүүн ${k}\\pi + {a}\\pi = {k + a}\\pi$ м³. Гүн ${k + a}\\pi : {r * r}\\pi = {dec(top)}$ м.",
              f"The area of the base is $\\pi \\cdot {r}^2 = {r * r}\\pi$ m². The greatest volume is ${k}\\pi + {a}\\pi = {k + a}\\pi$ m³. The depth is ${k + a}\\pi : {r * r}\\pi = {dec(top)}$ m."),
             (f"${ex}$-ийн хамгийн их утга хэд вэ? Цилиндрийн эзлэхүүнээс өндрийг яаж олох вэ?", f"What is the greatest value of ${ex}$? How do you get the height of a cylinder from its volume?"),
             [f"Eq({r}**2*Rational({top.p},{top.q}), {k} + {a})"])


@D.kind("compare", 2, [(12, (1, 2), 10, "усны түвшний", "the water level", "цаг", "hours", 6), (24, (1, 4), 4, "агаарын температурын", "the air temperature", "цаг", "hours", 12), (6, (1, 1), 10, "хөвүүрийн өндрийн", "the height of a float", "секунд", "seconds", 3)])
def _(T, b, N, mn, en, um, ue, d):
    b = Q(*b)
    per = Q(2) / b * Q(314, 100)
    ans = N * (per - T)
    assert Q(2, T) == Q(1, d) and ans > 0
    return P(f"{mn.capitalize()} өөрчлөлтийн үе яг ${T}$ {um}. Үүнийг $y = a\\cos {F('\\pi t', d)} + k$ томьёогоор загварчилна. Анужин ${F('\\pi', d)}$-ийг ${dec(b)}$ болгон тоймлож, $y = a\\cos {'' if b == 1 else dec(b)}t + k$ гэж бичжээ. $t = 0$ үед хоёр загвар хоёулаа оргил дээрээ байна. Дараагийн ${N}$ дахь оргил Анужингийн загварт жинхнээсээ хэдэн {um}аар хожуу гарах вэ? $\\pi \\approx 3.14$.".replace("секундаар", "секундээр"),
             f"The period of {en} is exactly ${T}$ {ue}. It is modelled by $y = a\\cos {F('\\pi t', d)} + k$. Anujin rounded ${F('\\pi', d)}$ to ${dec(b)}$ and wrote $y = a\\cos {'' if b == 1 else dec(b)}t + k$. At $t = 0$ both models are at a peak. By how many {ue} is peak number ${N}$ after that later in Anujin's model than in reality? $\\pi \\approx 3.14$.",
             un(dec(ans), um, ue), [w(un(dec(per - T), um, ue), "one-period-only", "Энэ бол нэг үеийн алдаа. Алдаа үе бүрд хуримтлагдана.", "This is the error of one period. The error adds up with every period."),
                                    w(un(dec(N * per), um, ue), "time-for-delay", "Энэ бол Анужингийн загварт тэр оргил гарах хугацаа.", "This is the time of that peak in Anujin's model."), w(un(dec((N - 1) * (per - T)), um, ue), "one-too-few", f"${N}$ дахь оргил хүртэл ${N}$ үе өнгөрнө.", f"${N}$ periods pass before peak number ${N}$.")],
             (f"Анужингийн загварын үе $2\\pi : {dec(b)} \\approx {dec(per)}$ {um}. Нэг үед ${dec(per)} - {T} = {dec(per - T)}$ {um} хоцорно. ${N}$ үед ${N} \\cdot {dec(per - T)} = {dec(ans)}$ {um}.",
              f"The period of Anujin's model is $2\\pi : {dec(b)} \\approx {dec(per)}$ {ue}. It falls behind by ${dec(per)} - {T} = {dec(per - T)}$ {ue} in one period. In ${N}$ periods this is ${N} \\cdot {dec(per - T)} = {dec(ans)}$ {ue}."),
             ("Анужингийн загварын үеийг олоод жинхэнэ үетэй нь харьцуулаарай.", "Find the period of Anujin's model and compare it with the real one."),
             [f"Eq({N}*(2*Rational(314,100)/Rational({b.p},{b.q}) - {T}), Rational({ans.p},{ans.q}))"])


@D.kind("figure", 2, [(5, 8, 5), (6, 10, 5), (4, 6, 3)])
def _(a, b, st):
    top = Q(a * b, 2)
    assert top.q == 1 and top % st == 0
    top = int(top)
    f = lambda t: a * b / 2 * sin(radians(t))
    m = lambda v: un(v, "см", "cm")
    return P(f"$OA$, $OB$ хоёр савхыг $O$ цэгт нугасаар холбож, $A$, $B$ үзүүрийн хооронд резин татжээ. $OA = {a}$ см. Савхны хоорондох $\\theta$ өнцгийг $0^\\circ$-аас $180^\\circ$ хүртэл өөрчлөхөд $OAB$ гурвалжны талбай $S$ (см²) зурагт үзүүлснээр өөрчлөгдөв. $OB$ савх хэдэн см урт вэ?",
             f"Two rods $OA$ and $OB$ are joined by a hinge at $O$, and a rubber band is stretched between their ends $A$ and $B$. $OA = {a}$ cm. When the angle $\\theta$ between the rods changes from $0^\\circ$ to $180^\\circ$, the area $S$ of triangle $OAB$ in cm² changes as in the figure. How many cm long is the rod $OB$?",
             m(b), [w(m(Q(top, a)), "half-left-out", f"$S = {F(1, 2)} \\cdot OA \\cdot OB \\cdot \\sin\\theta$ томьёоны ${F(1, 2)}$-ийг орхижээ.", f"The ${F(1, 2)}$ in $S = {F(1, 2)} \\cdot OA \\cdot OB \\cdot \\sin\\theta$ was left out."),
                    w(m(top), "area-for-length", "Энэ бол хамгийн их талбай.", "This is the greatest area."), w(m(2 * top), "not-divided", f"Энэ бол $OA \\cdot OB$ үржвэр. $OA$-д хуваах үлджээ.", f"This is the product $OA \\cdot OB$. It still has to be divided by $OA$."), w(m(2 * b), "doubled", "Талбайг хоёр удаа $2$ дахин авчээ.", "The area was doubled twice.")],
             (f"$S = {F(1, 2)} \\cdot {a} \\cdot OB \\cdot \\sin\\theta$. $\\theta = 90^\\circ$ үед $\\sin\\theta = 1$, талбай хамгийн их, графикаас $S = {top}$. ${F(1, 2)} \\cdot {a} \\cdot OB = {top}$ тул $OB = {b}$ см.",
              f"$S = {F(1, 2)} \\cdot {a} \\cdot OB \\cdot \\sin\\theta$. At $\\theta = 90^\\circ$ we have $\\sin\\theta = 1$ and the area is greatest, $S = {top}$ in the graph. From ${F(1, 2)} \\cdot {a} \\cdot OB = {top}$ we get $OB = {b}$ cm."),
             ("Гурвалжны талбайг хоёр тал ба хоорондох өнцгөөр бичээрэй. График хаана хамгийн өндөр байна вэ?", "Write the area with two sides and the angle between them. Where is the graph highest?"),
             [f"Eq(Rational(1,2)*{a}*{b}*sin(pi/2), {top})"],
             fig=gf([f], 0, 180, 30, (0, top + st), pi=False, ys=st, names=("θ", "S"), height=190))


@D.kind("figure", 3, [(1, 2, 8, 6), (4, -3, 12, 12), (3, 1, 8, 8)])
def _(k, A_, T, u):
    q = T // 4
    wave = lambda t: k + A_ * sin(2 * pi * t / T)
    par = lambda t: Q(k + A_) - Q(A_, q * q) * (t - q)**2
    P3 = [(0, k), (q, k + A_), (2 * q, k)]
    for a, b in P3:
        assert near(wave(a), b) and par(a) == b
    fu, gu = par(u), Q(round(wave(u)))
    assert near(wave(u), gu)
    ans = abs(fu - gu)
    co = Q(-A_, q * q)
    pex = f"{'-' if co < 0 else ''}{'' if abs(co) == 1 else rat(abs(co))}(x - {q})^2 + {k + A_}"
    wex = f"{'' if abs(A_) == 1 and A_ > 0 else A_}\\sin {F('\\pi x', T // 2)} + {k}"
    Y = (0, 6)
    X = (0, 2 * q + 2)
    return P(f"Зурагт байгаа гурван цэгийг хоёр функцийн график хоёулаа дайрна. $f$ нь квадрат функц. $g$ нь ${T}$ үетэй, $g(x) = a\\sin bx + k$ хэлбэрийн функц. $|f({u}) - g({u})|$-г олоорой.",
             f"The graphs of two functions both pass through the three points in the figure. $f$ is a quadratic function. $g$ has the form $g(x) = a\\sin bx + k$ and its period is ${T}$. Find $|f({u}) - g({u})|$.",
             n(ans), [w(abs(fu), "one-function", f"Энэ бол $f({u})$-ийн абсолют утга. $g({u})$-г хасаагүй байна.", f"This is the absolute value of $f({u})$. $g({u})$ was not subtracted."), w(abs(fu + gu), "sum-for-difference", "Хоёр утгыг хасахын оронд нэмжээ.", "The two values were added instead of subtracted."),
                      w(0, "same-everywhere", "Гурван цэгт давхцсан функцүүд бусад цэгт ялгаатай байж болно.", "Functions that agree at three points can differ elsewhere."), w(abs(fu - gu) + abs(A_), "midline-for-value", "$f$, $g$-ийн нэгний утгыг амплитудын хэмжээгээр буруу авчээ.", "One of the values of $f$ and $g$ is wrong by the size of the amplitude.")],
             (f"$f$ параболын орой $({q},\\ {k + A_})$, $f(0) = {k}$ тул $f(x) = {pex}$, $f({u}) = {rat(fu)}$. $g$-ийн дундаж шугам $y = {k}$, амплитуд ${abs(A_)}$, $g(x) = {wex}$, $g({u}) = {rat(gu)}$. Ялгаврын абсолют утга ${rat(ans)}$.",
              f"The parabola $f$ has its vertex at $({q},\\ {k + A_})$, and $f(0) = {k}$ gives $f(x) = {pex}$, so $f({u}) = {rat(fu)}$. $g$ has midline $y = {k}$ and amplitude ${abs(A_)}$: $g(x) = {wex}$, so $g({u}) = {rat(gu)}$. The absolute value of the difference is ${rat(ans)}$."),
             ("Дунд цэг нь параболын орой, мөн долгионы оргил эсвэл хамгийн доод цэг болно.", "The middle point is the vertex of the parabola and also a peak or a lowest point of the wave."),
             [f"Eq(Abs(({rat(1)}*{k + A_} - Rational({A_},{q * q})*({u} - {q})**2) - ({k} + {A_}*sin(2*pi*{u}/{T}))), {ans})"],
             fig=plane(x=X, y=Y, points=P3, data=True, xLabel="x", yLabel="y"))


@D.kind("figure", 3, [(3, 4, 10), (4, 8, 20), (5, 2, 8)])
def _(a, T, m):
    c = Q(T, 4)
    peak = lambda i: c + (i - 1) * T
    N = next(i for i in range(1, 500) if Q(a) / peak(i) < Q(1, m))
    assert all(near(a * sin(2 * pi * float(peak(i)) / T), a) for i in range(1, 5))
    d = Q(T, 2)
    lin_ = f"{T}n - {rat(T - c)}"
    f = lambda t: a * sin(2 * pi * t / T)
    X = (0, 3 * T)
    paths = curve(f, X, (-a - 1, a + 1), 200)
    k = len(paths)
    rays = [[(0, 0), (float(peak(i)), a)] for i in (1, 2, 3)]
    s = lambda i: Q(a) / peak(i)
    bar = Q(a * m) + T - c
    arg = "\\pi x" if d == 1 else F("\\pi x", rat(d))
    return P(f"Зурагт $y = {a}\\sin {arg}$ функцийн график ($x \\ge 0$) ба координатын эхийг оргилуудтай нь холбосон хэрчмүүдийг цэнхрээр үзүүлэв. Оргилуудыг зүүнээс нь $1$, $2$, $3$ гэж дугаарлана. Хэддүгээр оргилоос эхлэн хэрчмийн налалт ${F(1, m)}$-ээс бага болох вэ?",
             f"The figure shows the graph of $y = {a}\\sin {arg}$ for $x \\ge 0$ and, in blue, the segments from the origin to its peaks. The peaks are numbered $1$, $2$, $3$ from the left. What is the number of the first peak whose segment has a slope less than ${F(1, m)}$?",
             n(N), [w(N - 1, "rounded-down", f"Энэ оргилд налалт ${rat(s(N - 1))}$, ${F(1, m)}$-ээс багагүй.", f"For this peak the slope is ${rat(s(N - 1))}$, which is not less than ${F(1, m)}$."),
                    w(N + 1, "one-too-many", f"Өмнөх оргилд нь налалт аль хэдийн ${rat(s(N))}$ болсон.", f"For the peak before it the slope is already ${rat(s(N))}$."), w(sp.ceiling(Q(a * m) / 1), "x-for-number", "Энэ бол оргилын $x$ координатын хил, дугаар биш.", "This is the limit for the $x$-coordinate of the peak, not its number.")],
             (f"Эхний оргил $x = {rat(c)}$, үе ${T}$ тул $n$ дүгээр оргил $x = {rat(c)} + {T}(n - 1) = {lin_}$. Налалт ${F(a, lin_)} < {F(1, m)}$ бол ${lin_} > {a * m}$, $n > {rat(bar / T)}$. Хамгийн бага натурал тоо $n = {N}$.",
              f"The first peak is at $x = {rat(c)}$ and the period is ${T}$, so peak number $n$ is at $x = {rat(c)} + {T}(n - 1) = {lin_}$. The slope ${F(a, lin_)} < {F(1, m)}$ gives ${lin_} > {a * m}$, so $n > {rat(bar / T)}$. The least whole number is $n = {N}$."),
             ("$n$ дүгээр оргилын координатыг $n$-ээр илэрхийлээд налалтыг бичээрэй.", "Write the coordinates of peak number $n$ in terms of $n$, and then the slope."),
             [f"Rational({a})/({T}*{N} - Rational({(T - c).p},{(T - c).q})) < Rational(1,{m})", f"Rational({a})/({T}*({N}-1) - Rational({(T - c).p},{(T - c).q})) >= Rational(1,{m})"],
             fig=plane(x=X, y=(-a - 1, a + 1), data=True, xLabel="x", yLabel="y", paths=paths + rays, blue=list(range(k, k + 3)), xStep=max(1, T // 4)))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Пифагорын адилтгал", "The Pythagorean identity"),
         ("$\\sin^2\\theta + \\cos^2\\theta = 1$ бол нэгж тойргийн $x^2 + y^2 = 1$ тэгшитгэл.", "$\\sin^2\\theta + \\cos^2\\theta = 1$ is the equation $x^2 + y^2 = 1$ of the unit circle."),
         ("Адилтгалыг алгебрын хувиргалт, дүрс, тоо сонирхолтой нөхцөлд хэрэглэх.", "Use the identity in algebraic changes, in figures and with whole numbers."),
         ("Квадратуудын нийлбэр эсвэл $1$-ээс хассан квадратыг хайна. Язгуур гаргасны дараа тэмдгийг шалгана.", "Look for a sum of squares or for $1$ minus a square. After taking a root, check the sign."))


@E.kind("find-the-mistake", 1, [("sin", 45), ("cos", 30), ("cos", 60)])
def _(f, d):
    fn = {"sin": S_, "cos": C_}[f]
    sq = d * d
    full, rest = divmod(sq, 360)
    bad = fn(sp.pi * rest / 180)
    v = fn(sp.pi * d / 180)
    ans = v**2
    tail = f" + {rest}^\\circ" if rest else ""
    return P(f"$\\{f}^2 {d}^\\circ$ утгыг Болд ингэж бодов: ${d}^2 = {sq}$, ${sq}^\\circ = {full} \\cdot 360^\\circ{tail}$, иймд хариу $\\{f} {rest}^\\circ = {rx(bad)}$. Энэ буруу. Зөв утгыг нь олоорой.",
             f"Bold worked out $\\{f}^2 {d}^\\circ$ like this: ${d}^2 = {sq}$, ${sq}^\\circ = {full} \\cdot 360^\\circ{tail}$, so the result is $\\{f} {rest}^\\circ = {rx(bad)}$. This is wrong. Find the correct value.",
             n(rx(ans)), [w(rx(v), "not-squared", f"Энэ бол $\\{f} {d}^\\circ$. Квадрат зэрэгт дэвшүүлээгүй байна.", f"This is $\\{f} {d}^\\circ$. It has not been squared."), w(rx(bad), "square-on-angle", "Энэ бол Болдын хариу. Өнцгийг биш, утгыг квадрат зэрэгт дэвшүүлнэ.", "This is Bold's result. The value is squared, not the angle."),
                          w(rx(2 * v), "doubled", "$2$-оор үржүүлсэн байна. Квадрат зэрэг нь өөрийг нь өөрөөр нь үржүүлнэ.", "This multiplies by $2$. Squaring multiplies the number by itself."), w(rx(1 - ans) if ans != Q(1, 2) else Q(1, 4), "other-function", "Утгыг буруу квадрат зэрэгт дэвшүүлжээ." if ans == Q(1, 2) else "Энэ бол нөгөө функцийн квадрат.", "The value was squared wrongly." if ans == Q(1, 2) else "This is the square of the other function.")],
             (f"$\\{f}^2 {d}^\\circ$ гэдэг нь $\\left(\\{f} {d}^\\circ\\right)^2$. Болд өнцгийг квадрат зэрэгт дэвшүүлжээ. $\\left({rx(v)}\\right)^2 = {rx(ans)}$.",
              f"$\\{f}^2 {d}^\\circ$ means $\\left(\\{f} {d}^\\circ\\right)^2$. Bold squared the angle. $\\left({rx(v)}\\right)^2 = {rx(ans)}$."),
             ("Квадрат зэрэг өнцөгт хамаарах уу, функцийн утгад хамаарах уу?", "Does the square belong to the angle or to the value of the function?"),
             [f"Eq({f}(pi*{d}/180)**2, {ans})"])


@E.kind("figure", 1, [((1, 4), 30), ((1, 2), 45), ((3, 4), 60)])
def _(p, t):
    p = Q(*p)
    assert sp.simplify(S_(sp.pi * t / 180)**2 - p) == 0
    r = cos(radians(t))
    u, v = pol(1, 25), pol(1, 205)
    pts = {"O": (0, 0), "R1": pol(3, 25), "R2": pol(3 * r, 205), "l1": ((1.35 if r > .6 else 2.2) * u[0] - .15, (1.35 if r > .6 else 2.2) * u[1] + .35), "l2": (1.5 * r * v[0] + .3, 1.5 * r * v[1] - .42)}
    return P(f"Зурагт нэг төвтэй хоёр тойрог байна. Том тойргийн радиус $1$ см, бага тойргийнх $\\cos\\theta$ см, $\\theta$ хурц өнцөг. Будсан цагирагийн талбай ${pl(p)}$ см². $\\theta$ хэдэн градус вэ?",
             f"The figure shows two circles with the same centre. The radius of the large one is $1$ cm and that of the small one is $\\cos\\theta$ cm, where $\\theta$ is an acute angle. The area of the shaded ring is ${pl(p)}$ cm². How many degrees is $\\theta$?",
             n(deg(t)), [w(deg(90 - t), "other-function", f"Энэ өнцгийн хувьд $\\cos^2\\theta = {rat(p)}$. Цагирагийн талбай $\\pi\\cos^2\\theta$ биш.", f"For this angle $\\cos^2\\theta = {rat(p)}$. The area of the ring is not $\\pi\\cos^2\\theta$.") if t != 45 else w(deg(60), "other-angle", "Энэ өнцөгт $\\cos\\theta = \\frac{1}{2}$, цагирагийн талбай $\\frac{3\\pi}{4}$ болно.", "For this angle $\\cos\\theta = \\frac{1}{2}$, and the ring would have area $\\frac{3\\pi}{4}$."),
                         w(deg(45), "other-angle", "Энэ өнцөгт цагирагийн талбай $\\frac{\\pi}{2}$ болно.", "For this angle the ring would have area $\\frac{\\pi}{2}$."), w(deg(30), "other-angle", "Энэ өнцөгт цагирагийн талбай $\\frac{\\pi}{4}$ болно.", "For this angle the ring would have area $\\frac{\\pi}{4}$."), w(deg(90), "other-angle", "Энэ өнцөгт бага тойргийн радиус $0$ болно.", "For this angle the small circle would have radius $0$."), w(deg(15), "halved", "Өнцгийг биш, $\\sin^2\\theta$-г олоод синусыг нь аваарай.", "Do not halve the angle: find $\\sin^2\\theta$ and then the sine.")],
             (f"Цагирагийн талбай $\\pi \\cdot 1^2 - \\pi\\cos^2\\theta = \\pi(1 - \\cos^2\\theta) = \\pi\\sin^2\\theta$. $\\sin^2\\theta = {rat(p)}$, $\\theta$ хурц тул $\\sin\\theta = {rx(S_(sp.pi * t / 180))}$, $\\theta = {t}^\\circ$.",
              f"The area of the ring is $\\pi \\cdot 1^2 - \\pi\\cos^2\\theta = \\pi(1 - \\cos^2\\theta) = \\pi\\sin^2\\theta$. $\\sin^2\\theta = {rat(p)}$, and $\\theta$ is acute, so $\\sin\\theta = {rx(S_(sp.pi * t / 180))}$ and $\\theta = {t}^\\circ$."),
             ("Хоёр дугуйн талбайн ялгаврыг бичээд $1 - \\cos^2\\theta$-г солиорой.", "Write the difference of the areas of the two discs and replace $1 - \\cos^2\\theta$."),
             [f"Eq(1 - cos(pi*{t}/180)**2, Rational({p.p},{p.q}))"],
             fig=geo_fig(pts, [circle("O", 3, fill=True), circle("O", 3 * r, fill="paper"), seg("O", "R1"), seg("O", "R2"), note("l1", "1"), note("l2", "cos θ")], show="O", height=200))


@E.kind("stripped-drill", 2, [(0,), (1,), (2,)])
def _(i):
    t = sp.symbols("t")
    s, c = S_(t), C_(t)
    ex, val, ans, wr, why = [
        (1 - 2 * c**2 + c**4, "1 - 2\\cos^2\\theta + \\cos^4\\theta", "\\sin^4\\theta", ["\\sin^2\\theta", "\\cos^4\\theta", "\\sin^8\\theta"], "(1 - \\cos^2\\theta)^2 = (\\sin^2\\theta)^2"),
        ((1 - s) * (1 + s) * c**2, "(1 - \\sin\\theta)(1 + \\sin\\theta)\\cos^2\\theta", "\\cos^4\\theta", ["\\cos^2\\theta", "\\cos^3\\theta", "\\sin^4\\theta"], "(1 - \\sin^2\\theta)\\cos^2\\theta = \\cos^2\\theta \\cdot \\cos^2\\theta"),
        (1 - 3 * s**2 + 3 * s**4 - s**6, "1 - 3\\sin^2\\theta + 3\\sin^4\\theta - \\sin^6\\theta", "\\cos^6\\theta", ["\\cos^2\\theta", "\\sin^6\\theta", "\\cos^8\\theta"], "(1 - \\sin^2\\theta)^3 = (\\cos^2\\theta)^3")][i]
    e = lambda z: {"\\sin^": s, "\\cos^": c}[z[:5]]**int(z[5])
    assert sp.simplify(ex - e(ans)) == 0 and all(abs(float((ex - e(z)).subs(t, .7))) > 1e-3 for z in wr)
    at = lambda z: f"{float(e(z).subs(t, sp.pi / 6)):.3g}"
    tv = f"{float(ex.subs(t, sp.pi / 6)):.3g}"
    return P(f"${val}$ илэрхийллийг синус эсвэл косинусын нэг зэрэг болгон хялбарчилж бичээрэй.", f"Simplify ${val}$ to a single power of the sine or the cosine.",
             n(ans), [w(n(z), "wrong-power", f"$\\theta = 30^\\circ$ үед өгсөн илэрхийлэл ойролцоогоор ${tv}$, харин энэ ойролцоогоор ${at(z)}$.", f"For $\\theta = 30^\\circ$ the given expression is about ${tv}$, but this one is about ${at(z)}$.") for z in wr],
             (f"${val} = {why} = {ans}$.", f"${val} = {why} = {ans}$."),
             ("Үржүүлэхийн хураангуй томьёог таньж, дараа нь адилтгалыг хэрэглээрэй.", "Recognise the special product first, then use the identity."),
             [f"Eq(simplify({sp.sstr(ex)} - ({sp.sstr(e(ans))})), 0)"])


IDEN = [
    (1, "$\\sin^2\\alpha + \\sin^2\\beta = 1$ бол $\\alpha + \\beta = 90^\\circ$.", "If $\\sin^2\\alpha + \\sin^2\\beta = 1$, then $\\alpha + \\beta = 90^\\circ$.", "$\\alpha = 30^\\circ$, $\\beta = 60^\\circ$ үед үнэн. $\\alpha = 30^\\circ$, $\\beta = 120^\\circ$ үед квадратуудын нийлбэр мөн $1$, харин $\\alpha + \\beta = 150^\\circ$.", "It is true for $\\alpha = 30^\\circ$, $\\beta = 60^\\circ$. For $\\alpha = 30^\\circ$, $\\beta = 120^\\circ$ the squares also add to $1$, but $\\alpha + \\beta = 150^\\circ$.",
     {0: ("$\\alpha = 30^\\circ$, $\\beta = 120^\\circ$ гэж шалгаарай.", "Test $\\alpha = 30^\\circ$, $\\beta = 120^\\circ$."), 2: ("$\\alpha = 30^\\circ$, $\\beta = 60^\\circ$ гэж шалгаарай.", "Test $\\alpha = 30^\\circ$, $\\beta = 60^\\circ$.")}),
    (0, "$\\sin^2\\alpha \\le |\\sin\\alpha|$.", "$\\sin^2\\alpha \\le |\\sin\\alpha|$.", "$|\\sin\\alpha| \\le 1$. Үүнийг $|\\sin\\alpha| \\ge 0$ тоогоор үржүүлбэл $\\sin^2\\alpha \\le |\\sin\\alpha|$ гарна.", "$|\\sin\\alpha| \\le 1$. Multiplying by $|\\sin\\alpha| \\ge 0$ gives $\\sin^2\\alpha \\le |\\sin\\alpha|$.",
     {1: ("$0$-ээс $1$ хүртэлх тооны квадрат өөрөөсөө их болохгүй.", "The square of a number from $0$ to $1$ is never greater than the number."), 2: ("$\\alpha = 30^\\circ$ үед $\\frac{1}{4} \\le \\frac{1}{2}$.", "For $\\alpha = 30^\\circ$ we have $\\frac{1}{4} \\le \\frac{1}{2}$.")}),
    (2, "$\\sin^4\\alpha + \\cos^4\\alpha > 1$.", "$\\sin^4\\alpha + \\cos^4\\alpha > 1$.", "$\\sin^4\\alpha + \\cos^4\\alpha = (\\sin^2\\alpha + \\cos^2\\alpha)^2 - 2\\sin^2\\alpha\\cos^2\\alpha = 1 - 2\\sin^2\\alpha\\cos^2\\alpha \\le 1$.", "$\\sin^4\\alpha + \\cos^4\\alpha = (\\sin^2\\alpha + \\cos^2\\alpha)^2 - 2\\sin^2\\alpha\\cos^2\\alpha = 1 - 2\\sin^2\\alpha\\cos^2\\alpha \\le 1$.",
     {0: ("$\\alpha = 45^\\circ$ үед нийлбэр $\\frac{1}{4} + \\frac{1}{4} = \\frac{1}{2}$.", "For $\\alpha = 45^\\circ$ the sum is $\\frac{1}{4} + \\frac{1}{4} = \\frac{1}{2}$."), 1: ("Хамгийн их утга нь $1$, жишээ нь $\\alpha = 0^\\circ$ үед. $1$-ээс их болохгүй.", "The greatest value is $1$, for example at $\\alpha = 0^\\circ$. It is never greater than $1$.")}),
]


@E.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    A_ = range(-360, 361, 15)
    s = lambda d: sin(radians(d))
    tr = [[a + b == 90 for a in A_ for b in A_ if near(s(a)**2 + s(b)**2, 1)], [s(a)**2 <= abs(s(a)) + 1e-12 for a in A_], [s(a)**4 + cos(radians(a))**4 > 1 + 1e-12 for a in A_]][i]
    assert IDEN[i][0] == (0 if all(tr) else 1 if any(tr) else 2)
    return claim(IDEN[i], ("$\\alpha$ ба $\\beta$ дурын өнцөг.", "$\\alpha$ and $\\beta$ can be any angles.") if i == 0 else ("$\\alpha$ дурын өнцөг.", "$\\alpha$ can be any angle."),
                 [("Мохоо өнцөг ч орно. $\\sin\\beta$ ба $\\cos\\alpha$-г харьцуулаарай.", "Obtuse angles are allowed too. Compare $\\sin\\beta$ and $\\cos\\alpha$."), ("$|\\sin\\alpha|$ ямар тоонуудын хооронд байх вэ?", "Between what numbers does $|\\sin\\alpha|$ lie?"), ("$\\sin^2\\alpha + \\cos^2\\alpha = 1$-ийг квадрат зэрэгт дэвшүүлээрэй.", "Square $\\sin^2\\alpha + \\cos^2\\alpha = 1$.")][i])


@E.kind("reverse", 2, [(25,), (13,), (65,)])
def _(N):
    sol = [(a, b) for a in range(1, N) for b in range(1, N) if a * a + b * b == N * N]
    ans = len(sol)
    half = [p for p in sol if p[0] < p[1]]
    tx = "; ".join(f"${a}^2 + {b}^2$" for a, b in half)
    return P(f"$\\theta$ нь нэгдүгээр мөчийн өнцөг, $\\cos\\theta = {F('a', N)}$, $\\sin\\theta = {F('b', N)}$, энд $a$, $b$ натурал тоо. Ийм хэдэн $\\theta$ өнцөг $0 < \\theta < {F('\\pi', 2)}$ завсарт байх вэ?",
             f"$\\theta$ is an angle in the first quadrant with $\\cos\\theta = {F('a', N)}$ and $\\sin\\theta = {F('b', N)}$, where $a$ and $b$ are natural numbers. How many such angles $\\theta$ are there in $0 < \\theta < {F('\\pi', 2)}$?",
             n(ans), [w(ans // 2, "order-ignored", "$a$, $b$-ийн байрыг солиход өөр өнцөг гарна.", "Swapping $a$ and $b$ gives another angle."), w(N - 1, "sine-only", f"$b$ бүрд тохирох $a$ заавал натурал тоо болохгүй.", "Not every $b$ has a natural number $a$ that goes with it."), w(4 * ans, "all-quadrants", "Бусад мөчийн өнцгүүдийг ч тоолжээ.", "The angles in the other quadrants were counted too."), w(ans + 2, "axis-points", "Тэнхлэг дээрх цэгүүдийг нэмжээ. Тэнд $a$ эсвэл $b$ нь $0$ болно.", "Points on the axes were added. There $a$ or $b$ would be $0$.")],
             (f"Адилтгалаас $a^2 + b^2 = {N}^2 = {N * N}$. Натурал тоогоор ингэж бичигдэнэ: {tx}. Нэмэгдэхүүний байрыг солиход өөр өнцөг гарах тул $2 \\cdot {ans // 2} = {ans}$.",
              f"The identity gives $a^2 + b^2 = {N}^2 = {N * N}$. With natural numbers this is: {tx}. Swapping the two numbers gives another angle, so there are $2 \\cdot {ans // 2} = {ans}$."),
             (f"${N}$ гипотенузтай, бүхэл талтай тэгш өнцөгт гурвалжнуудыг хайгаарай.", f"Look for right triangles with whole-number sides and hypotenuse ${N}$."),
             [f"Eq({a}**2 + {b}**2, {N}**2)" for a, b in half] + [f"Eq(2*{len(half)}, {ans})"])


@E.kind("multi-step", 3, [(1,), (2,), (3,)])
def _(m):
    N = sp.symbols("n", positive=True)
    c, s = 2 * m * N / (N**2 + m * m), (N**2 - m * m) / (N**2 + m * m)
    assert sp.simplify(c**2 + s**2 - 1) == 0 and all(0 < float(s.subs(N, m + j)) < 1 for j in (1, 2, 5))
    den, top = f"n^2 + {m * m}", f"{2 * m}n"
    sq = f"n^4 + {2 * m * m}n^2 + {m**4}"
    sq2 = f"n^4 - {2 * m * m}n^2 + {m**4}"
    return P(f"$n > {m}$ натурал тоо, $\\theta$ хурц өнцөг ба $\\cos\\theta = {F(top, den)}$. $\\sin\\theta$-г $n$-ээр илэрхийлж, язгуургүй бичээрэй.",
             f"$n > {m}$ is a natural number, $\\theta$ is an acute angle and $\\cos\\theta = {F(top, den)}$. Write $\\sin\\theta$ in terms of $n$, without a root.",
             n(F(f"n^2 - {m * m}", den)), [w(n(F(f"{m * m} - n^2", den)), "sign", f"$n > {m}$ үед энэ сөрөг. Хурц өнцгийн синус эерэг.", f"This is negative for $n > {m}$. The sine of an acute angle is positive."),
                                           w(n(F(f"n^2 - {2 * m}n + {m * m}", den)), "not-squared", "Энэ бол $1 - \\cos\\theta$. Адилтгалд квадратууд байна.", "This is $1 - \\cos\\theta$. The identity has squares."), w(n(F(f"(n^2 - {m * m})^2", f"({den})^2")), "root-left-out", "Энэ бол $\\sin^2\\theta$. Язгуур гаргах үлджээ.", "This is $\\sin^2\\theta$. A root has still to be taken.")],
             (f"$\\sin^2\\theta = 1 - {F(f'{4 * m * m}n^2', f'({den})^2')} = {F(f'({den})^2 - {4 * m * m}n^2', f'({den})^2')}$. Хүртвэр ${sq} - {4 * m * m}n^2 = {sq2} = (n^2 - {m * m})^2$. $n > {m}$ тул $\\sin\\theta = {F(f'n^2 - {m * m}', den)}$.",
              f"$\\sin^2\\theta = 1 - {F(f'{4 * m * m}n^2', f'({den})^2')} = {F(f'({den})^2 - {4 * m * m}n^2', f'({den})^2')}$. The numerator is ${sq} - {4 * m * m}n^2 = {sq2} = (n^2 - {m * m})^2$. Since $n > {m}$, $\\sin\\theta = {F(f'n^2 - {m * m}', den)}$."),
             ("$1 - \\cos^2\\theta$-г нэг бутархай болгоод хүртвэрийг бүтэн квадрат болгоорой.", "Write $1 - \\cos^2\\theta$ as one fraction and turn the numerator into a perfect square."),
             [f"Eq((2*{m}*{j})**2 + ({j}**2 - {m * m})**2, ({j}**2 + {m * m})**2)" for j in (m + 1, m + 4)])


@E.kind("figure", 3, [(2, -3, 4, 8), (3, 4, -3, 12), (4, 3, 4, 4)])
def _(k, u, v, T):
    q = T // 4
    a = sp.sqrt(u * u + v * v)
    assert a.is_Integer and 0 < k < a
    a = int(a)
    fi = atan2(u, v)
    f = lambda t: a * sin(2 * pi * t / T + fi) + k
    Pt = [(0, k + u), (q, k + v), (2 * q, k - u)]
    assert all(near(f(s), y) for s, y in Pt) and near(max(f(i * T / 4000) for i in range(4000)), k + a, 1e-3)
    pts = [(*p, l) for p, l in zip(Pt, "ABC")]
    hi = max(p[1] for p in Pt)
    X, Y = (0, 2 * q + 2 if q > 1 else 4), (min(-1, min(p[1] for p in Pt) - 1), hi + 2)
    m = lambda z: un(z, "дм", "dm")
    dn = lambda z: ("дээш", "above") if z > 0 else ("доош", "below")
    return P(f"Усны урсгал дугуйг жигд эргүүлж, дугуй ${T}$ секундэд нэг бүтэн эргэнэ. Дугуйн захын $P$ цэг усны түвшнээс дээш $h$ дм өндөрт байна. $P$ усан дотор байвал $h < 0$. Зурагт гурван агшны өндрийг $A$, $B$, $C$ цэгээр харуулав. $t$ нь секундээр хэмжсэн хугацаа. $P$ цэг усны түвшнээс дээш хамгийн ихдээ хэдэн дм өндөрт гарах вэ?",
             f"A stream turns a wheel steadily, one full turn in ${T}$ seconds. A point $P$ of its rim is $h$ dm above the level of the water, with $h < 0$ when $P$ is under water. The points $A$, $B$, $C$ in the figure show the height at three moments, and $t$ is the time in seconds. What is the greatest height above the water, in dm, that $P$ reaches?",
             m(k + a), [w(m(hi), "highest-point", "Энэ бол гурван цэгийн хамгийн өндөр нь. $P$ цэг эдгээр агшны хооронд илүү өндөр гарна.", "This is the highest of the three points. $P$ goes higher between these moments."), w(m(a), "radius-for-height", "Энэ бол дугуйн радиус. Төвийн өндрийг нэмнэ.", "This is the radius of the wheel. The height of the centre has to be added."),
                        w(m(k + abs(u) + abs(v)), "root-of-sum", "Радиус нь хоёр катетын нийлбэр биш, квадратуудынх нь нийлбэрийн язгуур.", "The radius is not the sum of the two legs but the root of the sum of their squares."), w(m(a - k), "depth", "Энэ бол $P$ цэгийн усанд орох хамгийн их гүн.", "This is the greatest depth of $P$ under the water.")],
             (f"$A$-аас $C$ хүртэл ${2 * q}$ секунд, хагас эргэлт. Тэр хоёр байрлал диаметрийн хоёр үзүүр тул төвийн өндөр $\\left({k + u} + {'(' + str(k - u) + ')' if k < u else k - u}\\right) : 2 = {k}$ дм. $A$ үед $P$ төвөөс ${abs(u)}$ дм {dn(u)[0]}, $B$ үед ${abs(v)}$ дм {dn(v)[0]} байна. $A$-аас $B$ хүртэл радиус $90^\\circ$ эргэх тул $B$ үеийн босоо зай ${abs(v)}$ нь $A$ үеийн хэвтээ зайтай тэнцүү. Иймд $r^2 = {abs(u)}^2 + {abs(v)}^2 = {a * a}$, $r = {a}$. Хамгийн их өндөр ${k} + {a} = {k + a}$ дм.",
              f"From $A$ to $C$ it takes ${2 * q}$ seconds, half a turn. These two positions are the ends of a diameter, so the centre is at the height $\\left({k + u} + {'(' + str(k - u) + ')' if k < u else k - u}\\right) : 2 = {k}$ dm. At $A$ the point $P$ is ${abs(u)}$ dm {dn(u)[1]} the centre, and at $B$ it is ${abs(v)}$ dm {dn(v)[1]} it. From $A$ to $B$ the radius turns through $90^\\circ$, so the vertical distance ${abs(v)}$ at $B$ is equal to the horizontal distance at $A$. Hence $r^2 = {abs(u)}^2 + {abs(v)}^2 = {a * a}$ and $r = {a}$. The greatest height is ${k} + {a} = {k + a}$ dm."),
             ("$A$-аас $C$ хүртэл, $A$-аас $B$ хүртэл дугуй хэдэн градус эргэх вэ? Радиусыг хоёр байрлалд нь зураарай.", "Through how many degrees does the wheel turn from $A$ to $C$, and from $A$ to $B$? Draw the radius in both positions."),
             [f"Eq(sqrt(({u})**2 + ({v})**2) + ({k}), {k + a})", f"Eq(Rational({k + u} + ({k - u}), 2), {k})"],
             fig=plane(x=X, y=Y, data=True, xLabel="t", yLabel="h", points=pts))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Гурвалжны талбай ба синусын теорем", "Area of a triangle and the law of sines"),
          ("$S = \\frac{1}{2}ab\\sin C$ ба $\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C}$.", "$S = \\frac{1}{2}ab\\sin C$ and $\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C}$."),
          ("Талбайн томьёо ба синусын теоремыг магадлал, зэрэг, хэмжилтийн алдаатай холбох.", "Join the area formula and the law of sines with probability, powers and errors of measurement."),
          ("Тал ба түүний эсрэг орших өнцгийг хос болгож бичнэ. $\\sin B$-ээс $B$-г олохдоо $180^\\circ - B$-г бас шалгана.", "Pair every side with the angle opposite it. When you find $B$ from $\\sin B$, test $180^\\circ - B$ too."))


@F_.kind("figure", 1, [([2, 3, 4, 5, 6], 45), ([4, 6, 5, 8], 60), ([5, 3, 4, 6], 45)])
def _(L, t):
    pr_ = [a * b for a, b in zip(L, L[1:])]
    s = S_(sp.pi * t / 180)
    ans = sum(pr_) * s / 2
    m = len(L)
    st = 90 - (m - 1) * t / 2
    pts = {"O": (0, 0), **{f"A{i}": pol(v, st + i * t) for i, v in enumerate(L)}}
    P_ = [(0, 0)] + [pts[f"A{i}"] for i in range(m)]
    sh = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P_, P_[1:] + P_[:1]))) / 2
    assert near(sh, ans, 1e-9)
    objs = [polygon("O", *[f"A{i}" for i in range(m)], fill=True)] + [seg("O", f"A{i}", v) for i, v in enumerate(L)] + [ang("O", f"A{i}", f"A{i + 1}") for i in range(m - 1)]
    sm = " + ".join(f"{a} \\cdot {b}" for a, b in zip(L, L[1:]))
    return P(f"Зурагт $O$ цэгээс гарсан хэрчмүүдийн уртыг см-ээр бичжээ. Дараалсан хоёр хэрчмийн хоорондох өнцөг бүр ${t}^\\circ$. Будсан дүрсийн талбай хэдэн см² вэ? Яг утгыг бичээрэй.",
             f"In the figure the lengths of the segments from $O$ are given in cm. The angle between every two neighbouring segments is ${t}^\\circ$. How many cm² is the shaded area? Give the exact value.",
             n(rx(ans)), [w(rx(2 * ans), "half-left-out", f"Гурвалжны талбайн томьёоны ${F(1, 2)}$-ийг орхижээ.", f"The ${F(1, 2)}$ of the area formula was left out."), w(rx(Q(sum(pr_), 2)), "sine-left-out", f"$\\sin {t}^\\circ$-аар үржүүлээгүй байна.", f"The factor $\\sin {t}^\\circ$ is missing."), w(rx(L[0] * L[-1] * s / 2), "ends-only", "Зөвхөн хоёр захын хэрчмийг ашиглажээ.", "Only the two outer segments were used.")],
             (f"${m - 1}$ гурвалжин тус бүрийн талбай ${F(1, 2)} \\cdot (\\text{{хоёр хэрчмийн үржвэр}}) \\cdot \\sin {t}^\\circ$.".replace("$" + str(m - 1) + "$ гурвалжин тус бүрийн талбай $" + F(1, 2) + " \\cdot (\\text{хоёр хэрчмийн үржвэр}) \\cdot \\sin " + str(t) + "^\\circ$.", f"${m - 1}$ гурвалжны талбай бүрд ${F(1, 2)}\\sin {t}^\\circ$ гэсэн ерөнхий үржигдэхүүн бий.") + f" ${sm} = {sum(pr_)}$. $S = {F(1, 2)}\\sin {t}^\\circ \\cdot {sum(pr_)} = {rx(ans)}$.",
              f"The areas of the ${m - 1}$ triangles have the common factor ${F(1, 2)}\\sin {t}^\\circ$. ${sm} = {sum(pr_)}$. $S = {F(1, 2)}\\sin {t}^\\circ \\cdot {sum(pr_)} = {rx(ans)}$."),
             ("Гурвалжин бүрийн талбайг бичээд ерөнхий үржигдэхүүнийг гаргаарай.", "Write the area of every triangle and take out the common factor."),
             [f"Eq(simplify(Rational({sum(pr_)},2)*sin(pi*{t}/180) - ({sp.sstr(ans)})), 0)"], fig=geo_fig(pts, objs, show="O", height=210))


@F_.kind("multi-step", 2, [(4, 6, 8, ">"), (5, 8, 15, ">"), (6, 10, 20, "<")])
def _(a, b, k, s):
    A_ = [30, 45, 60, 90, 120, 135, 150]
    ar = {t: a * b / 2 * sin(radians(t)) for t in A_}
    ok = [t for t in A_ if (ar[t] > k if s == ">" else ar[t] < k)]
    assert min(abs(v - k) for v in ar.values()) > .3
    ans = Q(len(ok), 7)
    wd = ("их", "greater") if s == ">" else ("бага", "less")
    h = a * b // 2
    ac = [t for t in ok if t <= 90]
    return P(f"$30$, $45$, $60$, $90$, $120$, $135$, $150$ тоонуудыг тус бүр нэг картад бичжээ. Нэг карт санамсаргүйгээр авч, картын тоотой тэнцүү градусын өнцгийг ${a}$ см ба ${b}$ см хоёр талын хооронд хийж гурвалжин байгуулна. Гурвалжны талбай ${k}$ см²-ээс {wd[0]} гарах магадлалыг олоорой. $\\sqrt{{2}} \\approx 1.41$, $\\sqrt{{3}} \\approx 1.73$.",
             f"The numbers $30$, $45$, $60$, $90$, $120$, $135$, $150$ are written on cards, one on each. One card is drawn at random, and a triangle is made with sides ${a}$ cm and ${b}$ cm and an angle of that many degrees between them. Find the probability that the area of the triangle is {wd[1]} than ${k}$ cm². $\\sqrt{{2}} \\approx 1.41$, $\\sqrt{{3}} \\approx 1.73$.",
             n(ans), [w(Q(len(ac), 7), "obtuse-left-out", "Мохоо өнцгүүдийг шалгаагүй байна. $\\sin(180^\\circ - C) = \\sin C$.", "The obtuse angles were not tested. $\\sin(180^\\circ - C) = \\sin C$."), w(1 - ans, "opposite-event", "Энэ бол эсрэг үзэгдлийн магадлал.", "This is the probability of the opposite event."),
                      w(Q(len(ok) + 1, 7), "one-too-many", "Нэг өнцгийг илүү тоолжээ. Өнцөг бүрд талбайг тооцоорой.", "One angle too many was counted. Work out the area for each angle."), w(Q(1, 7), "one-card", "Нөхцөлийг нэгээс олон карт хангана.", "More than one card satisfies the condition.")],
             (f"$S = {F(1, 2)} \\cdot {a} \\cdot {b}\\sin C = {h}\\sin C$. $S {s} {k}$ байх өнцгүүд: ${', '.join(map(str, ok))}$ градус. Нийт $7$ картын ${len(ok)}$ нь, магадлал ${rat(ans)}$.",
              f"$S = {F(1, 2)} \\cdot {a} \\cdot {b}\\sin C = {h}\\sin C$. The angles with $S {s} {k}$ are ${', '.join(map(str, ok))}$ degrees. That is ${len(ok)}$ of the $7$ cards, so the probability is ${rat(ans)}$."),
             (f"$\\sin C$ ямар тооноос {wd[0]} байх ёстой вэ? Ижил синустай хоёр өнцөг бий.", f"What number must $\\sin C$ be {wd[1]} than? Two angles can have the same sine."),
             [f"{h}*sin(pi*{t}/180) {s} {k}" if t in ok else f"Not({h}*sin(pi*{t}/180) {s} {k})" for t in A_])


@F_.kind("reverse", 2, [(1, 30, 45), (2, 30, 60), (3, 45, 30)])
def _(e, A_, B_):
    base = {1: 2, 2: 9, 3: 8}[e]
    r = sp.simplify(S_(sp.pi * B_ / 180) / S_(sp.pi * A_ / 180))
    ans = {1: Q(1, 2), 2: Q(1, 4), 3: Q(-1, 6)}[e]
    assert near(base**float(ans), r) and near((base**2)**float(ans) / base**float(ans), r)
    p, k = {2: (2, 1), 9: (3, 2), 8: (2, 3)}[base]
    ex = Q(ans * k)
    rr = rx(r)
    pw = f"{p}^x" if k == 1 else f"{p}^{{{k}x}}"
    return P(f"$ABC$ гурвалжинд $\\angle A = {A_}^\\circ$, $\\angle B = {B_}^\\circ$, $BC = {base}^x$ см, $AC = {base * base}^x$ см. $x$-ийг олоорой.",
             f"In triangle $ABC$ we have $\\angle A = {A_}^\\circ$, $\\angle B = {B_}^\\circ$, $BC = {base}^x$ cm and $AC = {base * base}^x$ cm. Find $x$.",
             n(ans), [w(-ans, "ratio-upside-down", "Харьцааг урвуу бичжээ. $BC$ нь $A$ өнцгийн, $AC$ нь $B$ өнцгийн эсрэг оршино.", "The ratio is upside down. $BC$ is opposite angle $A$ and $AC$ is opposite angle $B$."), w(ex if k > 1 else Q(1, 4), "base-ignored" if k > 1 else "halved", f"Энэ бол ${p}$ суурьтай зэргийн илтгэгч. ${base} = {p}^{k}$ гэдгийг тооцоорой." if k > 1 else f"$x = {F(1, 4)}$ үед ${base}^x$ нь ${rr}$ биш.", f"This is the exponent for the base ${p}$. Remember that ${base} = {p}^{k}$." if k > 1 else f"For $x = {F(1, 4)}$ the power ${base}^x$ is not ${rr}$."),
                      w(Q(B_, A_), "angles-for-sines", "Талууд өнцгүүдтэйгээ биш, өнцгүүдийнхээ синустай пропорционал.", "The sides are proportional to the sines of the angles, not to the angles."), w(ans * 3, "x", "Энэ $x$-ийг орлуулж шалгаарай. Талуудын харьцаа таарахгүй.", "Put this $x$ in and check. The ratio of the sides does not fit.")],
             (f"Синусын теоремоор ${F('AC', 'BC')} = {F(f'\\sin {B_}^\\circ', f'\\sin {A_}^\\circ')} = {rr}$. Нөгөө талаас ${F(f'{base * base}^x', f'{base}^x')} = {base}^x{'' if k == 1 else ' = ' + pw}$. ${rr} = {p}^{{{rat(ex)}}}$ тул $x = {rat(ans)}$.",
              f"By the law of sines ${F('AC', 'BC')} = {F(f'\\sin {B_}^\\circ', f'\\sin {A_}^\\circ')} = {rr}$. On the other hand ${F(f'{base * base}^x', f'{base}^x')} = {base}^x{'' if k == 1 else ' = ' + pw}$. Since ${rr} = {p}^{{{rat(ex)}}}$, we get $x = {rat(ans)}$."),
             (f"$AC : BC$ харьцааг хоёр янзаар бичээрэй: өнцгөөр ба ${base}$ суурьтай зэргээр.", f"Write the ratio $AC : BC$ in two ways: with the angles and as a power of ${base}$."),
             [f"Eq({base}**Rational({ans.p},{ans.q})*sin(pi*{A_}/180), sin(pi*{B_}/180))"])


@F_.kind("recall", 2, [(45, sp.sqrt(2) * 2, sp.sqrt(3) * 2, 60, "AB", "min"), (30, sp.Integer(3), 3 * sp.sqrt(2), 45, "AC", "max"), (30, sp.Integer(4), 4 * sp.sqrt(3), 60, "AB", "max")])
def _(A_, a, b, B0, sd, mm):
    s = sp.simplify(b * S_(sp.pi * A_ / 180) / a)
    assert sp.simplify(s - S_(sp.pi * B0 / 180)) == 0
    good = []
    for B_ in (B0, 180 - B0):
        c_ = 180 - A_ - B_
        assert c_ > 0
        ln = {"BC": A_, "AC": B_, "AB": c_}
        if sorted(ln, key=ln.get)[0 if mm == "min" else 2] == sd:
            good.append(B_)
    assert len(good) == 1
    ans = good[0]
    oth = 180 - ans
    word = ("богино", "shortest") if mm == "min" else ("урт", "longest")
    ln = {"BC": A_, "AC": oth, "AB": 180 - A_ - oth}
    real = sorted(ln, key=ln.get)[0 if mm == "min" else 2]
    return P(f"$ABC$ гурвалжинд $\\angle A = {A_}^\\circ$, $BC = {rx(a)}$, $AC = {rx(b)}$. ${sd}$ нь гурвалжны хамгийн {word[0]} тал. $\\angle B$ хэдэн градус вэ?",
             f"In triangle $ABC$ we have $\\angle A = {A_}^\\circ$, $BC = {rx(a)}$ and $AC = {rx(b)}$. $AB$ is the {word[1]} side of the triangle. How many degrees is $\\angle B$?".replace("$AB$ is", f"${sd}$ is"),
             n(deg(ans)), [w(deg(oth), "second-triangle", f"Энэ өнцөгт $\\angle C = {180 - A_ - oth}^\\circ$ болж, хамгийн {word[0]} тал нь ${real}$ болно.", f"With this angle $\\angle C = {180 - A_ - oth}^\\circ$, and the {word[1]} side would be ${real}$."), w(deg(180 - A_ - ans), "other-angle", "Энэ бол $\\angle C$.", "This is $\\angle C$."), w(deg(90), "other-angle", f"$\\sin B = {rx(s)}$, $1$ биш.", f"$\\sin B = {rx(s)}$, not $1$."), w(deg(A_), "other-angle", "Энэ бол $\\angle A$.", "This is $\\angle A$.")],
             (f"$\\sin B = {F(f'AC \\cdot \\sin A', 'BC')} = {rx(s)}$, иймд $\\angle B = {B0}^\\circ$ эсвэл ${180 - B0}^\\circ$. Харгалзан $\\angle C = {180 - A_ - B0}^\\circ$ эсвэл ${B0 - A_}^\\circ$. Их өнцгийн эсрэг их тал оршино. ${sd}$ хамгийн {word[0]} байх нь зөвхөн $\\angle B = {ans}^\\circ$ үед.",
              f"$\\sin B = {F(f'AC \\cdot \\sin A', 'BC')} = {rx(s)}$, so $\\angle B = {B0}^\\circ$ or ${180 - B0}^\\circ$. Then $\\angle C = {180 - A_ - B0}^\\circ$ or ${B0 - A_}^\\circ$. The larger side lies opposite the larger angle. ${sd}$ is the {word[1]} side only when $\\angle B = {ans}^\\circ$."),
             ("$\\sin B$-ээс хоёр өнцөг гарна. Тус бүрд гурван өнцгийг эрэмбэлээрэй.", "$\\sin B$ gives two angles. Put the three angles in order for each of them."),
             [f"Eq(simplify(({sp.sstr(b)})*sin(pi*{A_}/180)/({sp.sstr(a)}) - sin(pi*{ans}/180)), 0)"])


SINE = [
    (0, "$\\sin A = \\sin B$ бол $BC = AC$.", "If $\\sin A = \\sin B$, then $BC = AC$.", "$\\sin A = \\sin B$ бол $A = B$ эсвэл $A + B = 180^\\circ$. Гурвалжинд $A + B < 180^\\circ$ тул $A = B$, эсрэг орших талууд нь тэнцүү.", "$\\sin A = \\sin B$ means $A = B$ or $A + B = 180^\\circ$. In a triangle $A + B < 180^\\circ$, so $A = B$ and the opposite sides are equal.",
     {1: ("$A + B = 180^\\circ$ байх боломжийг бодсон бол гурвалжинд $C$ өнцөг үлдэхгүйг анзаараарай.", "If you thought of $A + B = 180^\\circ$: then nothing would be left for the angle $C$."), 2: ("Адил талт гурвалжинд $\\sin A = \\sin B$ ба $BC = AC$.", "In an equilateral triangle $\\sin A = \\sin B$ and $BC = AC$.")}),
    (1, "$\\sin A = \\frac{1}{2}$ бол $\\angle A = 30^\\circ$.", "If $\\sin A = \\frac{1}{2}$, then $\\angle A = 30^\\circ$.", "$\\angle A = 30^\\circ$ эсвэл $\\angle A = 150^\\circ$ байж болно. $150^\\circ$, $15^\\circ$, $15^\\circ$ өнцөгтэй гурвалжин оршино.", "$\\angle A = 30^\\circ$ and $\\angle A = 150^\\circ$ are both possible. A triangle with the angles $150^\\circ$, $15^\\circ$, $15^\\circ$ exists.",
     {0: ("$\\sin 150^\\circ = \\frac{1}{2}$, мөн $150^\\circ$, $15^\\circ$, $15^\\circ$ өнцөгтэй гурвалжин бий.", "$\\sin 150^\\circ = \\frac{1}{2}$, and there is a triangle with the angles $150^\\circ$, $15^\\circ$, $15^\\circ$."), 2: ("$30^\\circ$ өнцөгтэй гурвалжинд үнэн.", "It is true in every triangle with $\\angle A = 30^\\circ$.")}),
    (2, "$\\sin A + \\sin B < \\sin C$.", "$\\sin A + \\sin B < \\sin C$.", "Синусууд эсрэг орших талуудтай пропорционал. Иймд энэ нь $BC + AC < AB$ гэсэнтэй адил, гурвалжинд ийм байж болохгүй.", "The sines are proportional to the opposite sides. So this says $BC + AC < AB$, which is impossible in a triangle.",
     {0: ("Адил талт гурвалжинд гурван синус тэнцүү, зүүн тал их.", "In an equilateral triangle the three sines are equal and the left side is greater."), 1: ("Синусыг талаар нь солиод гурвалжны тэнцэтгэл биштэй харьцуулаарай.", "Replace the sines by the sides and compare with the triangle inequality.")}),
]


@F_.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    T_ = [(a, b, 180 - a - b) for a in range(5, 175, 5) for b in range(5, 175 - a + 1, 5) if a + b < 180]
    s = lambda d: sin(radians(d))
    tr = [[a == b for a, b, c in T_ if near(s(a), s(b))], [a == 30 for a, b, c in T_ if near(s(a), .5)], [s(a) + s(b) < s(c) - 1e-12 for a, b, c in T_]][i]
    assert SINE[i][0] == (0 if all(tr) else 1 if any(tr) else 2)
    return claim(SINE[i], ("$ABC$ дурын гурвалжин.", "$ABC$ can be any triangle."), ("Ижил синустай хоёр өнцгийг болон синусын теоремыг санаарай.", "Remember the two angles with the same sine, and the law of sines."))


@F_.kind("modelling", 3, [(200, 300, 30, "0.485", "0.515"), (100, 120, 45, "0.695", "0.719"), (100, 200, 60, "0.857", "0.875")])
def _(a, b, t, lo, hi):
    assert near(sin(radians(t - 1)), lo, 6e-4) and near(sin(radians(t + 1)), hi, 6e-4)
    h = a * b // 2
    l, u = Q(lo) * h, Q(hi) * h
    ans = u - l
    assert ans.q == l.q == u.q == 1
    big_ = lambda v: f"{int(v):,}".replace(",", "\\,") if v >= 10000 else str(int(v))
    m = lambda v: un(big_(v), "м²", "m²")
    return P(f"Гурвалжин талбайн хоёр тал ${a}$ м ба ${b}$ м. Хоорондох өнцгийг ${t}^\\circ$ гэж хэмжсэн, харин багаж $1^\\circ$ хүртэл алдаж болно. Талбайн жинхэнэ хэмжээ хамгийн их ба хамгийн бага байж болох хоёр утгын ялгавар хэдэн м² вэ? $\\sin {t - 1}^\\circ \\approx {lo}$, $\\sin {t + 1}^\\circ \\approx {hi}$.",
             f"Two sides of a triangular field are ${a}$ m and ${b}$ m. The angle between them was measured as ${t}^\\circ$, but the instrument can be wrong by up to $1^\\circ$. What is the difference between the greatest and the least possible area of the field, in m²? $\\sin {t - 1}^\\circ \\approx {lo}$, $\\sin {t + 1}^\\circ \\approx {hi}$.",
             m(ans), [w(m(2 * ans), "half-left-out", f"Талбайн томьёоны ${F(1, 2)}$-ийг орхижээ.", f"The ${F(1, 2)}$ of the area formula was left out."), w(m(ans / 2), "one-side-only", "Энэ нь ялгаврын хагас. Хоёр захын утгын бүтэн ялгаврыг олоорой.", "This is half of the difference. Find the whole difference between the two extreme values."), w(m(u), "one-value", "Энэ бол хамгийн их талбай.", "This is the greatest area."), w(m(l), "one-value", "Энэ бол хамгийн бага талбай.", "This is the least area.")],
             (f"Талбай ${F(1, 2)} \\cdot {a} \\cdot {b}\\sin C = {big_(h)}\\sin C$ м². $C$ нь ${t - 1}^\\circ$-аас ${t + 1}^\\circ$ хүртэл. Ялгавар ${big_(h)} \\cdot ({hi} - {lo}) = {big_(h)} \\cdot {dec(Q(hi) - Q(lo))} = {big_(ans)}$ м².",
              f"The area is ${F(1, 2)} \\cdot {a} \\cdot {b}\\sin C = {big_(h)}\\sin C$ m². $C$ lies between ${t - 1}^\\circ$ and ${t + 1}^\\circ$. The difference is ${big_(h)} \\cdot ({hi} - {lo}) = {big_(h)} \\cdot {dec(Q(hi) - Q(lo))} = {big_(ans)}$ m²."),
             ("Талбайг $C$ өнцгөөр илэрхийлээд хоёр захын өнцөгт харьцуулаарай.", "Write the area in terms of the angle $C$ and compare it at the two extreme angles."),
             [f"Eq({h}*(Rational('{hi}') - Rational('{lo}')), {ans})"])


@F_.kind("figure", 3, [(sp.Integer(3), 6, 30, 75), (4 * sp.sqrt(2), 8, 45, 100), (3 * sp.sqrt(3), 6, 60, 110)])
def _(r, d, t, ph):
    fr, seen = float(r), 0
    for i in range(1, 3600):
        a = radians(i / 10)
        px, py = fr * cos(a), fr * sin(a)
        if (px, py) != (d, 0):
            seen = max(seen, abs(degrees(atan2(py, d - px))))
    assert near(seen, t, .01)
    pts = {"S": (0, 0), "E": (d, 0), "P": pol(fr, ph), "dl": (d / 2 if fr > d / 2 + 1 else (fr + d) / 2, -.09 * d)}
    m = degrees(acos(fr / d))
    objs = [circle("S", fr), seg("S", "E"), note("dl", d), seg("S", "P", str(rx(r)).replace("\\sqrt{", "√").replace("}", "")), seg("P", "E"), ang("E", "S", "P")]
    s = rx(r / d)
    return P(f"Зурагт $P$ гариг $S$ одыг ${rx(r)}$ нэгж радиустай тойргоор тойрно. $E$ цэгт ажиглагч байх ба $SE = {d}$ нэгж. $P$ тойргоор хөдлөхөд $\\angle SEP$ өөрчлөгдөнө. Энэ өнцөг хамгийн ихдээ хэдэн градус болох вэ? $E$ цэгийг хөдөлгөөнгүй гэж үзнэ.",
             f"In the figure a planet $P$ moves round the star $S$ on a circle of radius ${rx(r)}$ units. An observer is at $E$, and $SE = {d}$ units. When $P$ moves along the circle, $\\angle SEP$ changes. What is the greatest number of degrees it can have? Take $E$ as not moving.",
             n(deg(t)), [w(deg(90), "wrong-angle", "Энэ бол тэр үеийн $P$ өнцөг, $E$ өнцөг биш.", "This is the angle at $P$ at that moment, not the angle at $E$."), w(deg(90 - t), "wrong-angle", "Энэ бол тэр үеийн $S$ өнцөг.", "This is the angle at $S$ at that moment.") if t != 45 else w(deg(60), "too-large", f"Тэгвэл $\\sin E > {s}$ болно.", f"Then $\\sin E$ would be greater than ${s}$."),
                         w(deg(180 if t != 45 else 30), "no-limit" if t != 45 else "too-small", "$P$ цэгийн тойрог $E$ цэгийг дотроо агуулахгүй тул өнцөг ингэж томрохгүй." if t != 45 else f"Үүнээс их байж болно: $\\sin E$ нь ${s}$ хүрнэ.", "The circle does not go round $E$, so the angle cannot become that large." if t != 45 else f"It can be larger than that: $\\sin E$ reaches ${s}$.")],
             (f"$SEP$ гурвалжинд синусын теорем: ${F('SP', '\\sin E')} = {F('SE', '\\sin P')}$, иймд $\\sin E = {F(rx(r), d)}\\sin P$. $\\sin P \\le 1$ тул $\\sin E \\le {s}$. $P$ өнцөг $90^\\circ$ үед тэнцэнэ. $SP < SE$ тул $E$ хурц өнцөг, хамгийн их нь ${t}^\\circ$.",
              f"The law of sines in triangle $SEP$ is ${F('SP', '\\sin E')} = {F('SE', '\\sin P')}$, so $\\sin E = {F(rx(r), d)}\\sin P$. Since $\\sin P \\le 1$, we have $\\sin E \\le {s}$, with equality when the angle $P$ is $90^\\circ$. As $SP < SE$, the angle $E$ is acute, and its greatest value is ${t}^\\circ$."),
             ("$\\sin E$-г $\\sin P$-ээр илэрхийлээрэй. $\\sin P$ хамгийн ихдээ хэд вэ?", "Write $\\sin E$ in terms of $\\sin P$. What is the greatest value of $\\sin P$?"),
             [f"Eq(({sp.sstr(r)})/{d}, sin(pi*{t}/180))"], fig=geo_fig(pts, objs, show="SEP", height=200))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Косинусын теорем", "The law of cosines"),
         ("$c^2 = a^2 + b^2 - 2ab\\cos C$, энд $C$ нь $a$, $b$ талуудын хоорондох өнцөг.", "$c^2 = a^2 + b^2 - 2ab\\cos C$, where $C$ is the angle between the sides $a$ and $b$."),
         ("Косинусын теоремыг график, эвхсэн дүрс, квадрат илэрхийлэл, хөдөлгөөнд хэрэглэх.", "Use the law of cosines with graphs, folded figures, quadratic expressions and motion."),
         ("Аль өнцөг хоёр талын хооронд байгааг олоод томьёог бичнэ. Мохоо өнцгийн косинус сөрөг.", "Find which angle lies between the two sides and write the formula. The cosine of an obtuse angle is negative."))


@G.kind("figure", 2, [(1, 3, 2), (2, 4, 4), (2, 6, 8)])
def _(a, b, st):
    mid, lo, hi = a * a + b * b, (a - b)**2, (a + b)**2
    assert all(v % st == 0 for v in (mid, lo, hi))
    sol = [(p, q) for p in range(1, 60) for q in range(p, 60) if p * p + q * q == mid and (p + q)**2 == hi]
    assert sol == [(a, b)]
    f = lambda t: a * a + b * b - 2 * a * b * cos(radians(t))
    pp = lambda u, v: f"${pt(u, v)}$"
    return P("Гурвалжны $a < b$ хоёр талын урт тогтмол, хоорондох $C$ өнцөг $0^\\circ$-аас $180^\\circ$ хүртэл өөрчлөгдөнө. Зурагт гурав дахь талын квадрат $y = c^2$ нь $C$ өнцгөөс (градус) хэрхэн хамаарахыг үзүүлэв. $(a,\\ b)$ хосыг олоорой.",
             "Two sides $a < b$ of a triangle have fixed lengths, and the angle $C$ between them changes from $0^\\circ$ to $180^\\circ$. The figure shows how $y = c^2$, the square of the third side, depends on the angle $C$ in degrees. Find the pair $(a,\\ b)$.",
             pp(a, b), [w(pp(lo, hi), "squares-read-off", "Эдгээр нь графикийн хоёр захын өндөр, талуудын урт биш.", "These are the heights at the two ends of the graph, not lengths of sides."), w(pp(b - a, a + b), "sum-and-difference", "Эдгээр нь $b - a$ ба $a + b$. Эндээс $a$, $b$-г олоорой.", "These are $b - a$ and $a + b$. Find $a$ and $b$ from them."),
                        w(pp(a * a, b * b), "squares-for-sides", "Эдгээр нь талуудын квадрат.", "These are the squares of the sides."), w(pp(Q(lo, 2), Q(hi, 2)), "halved", "Графикийн захын утгуудыг хоёр хуваасан байна. Тэд бол $(b - a)^2$ ба $(a + b)^2$.", "The values at the ends of the graph were halved. They are $(b - a)^2$ and $(a + b)^2$.")],
             (f"$c^2 = a^2 + b^2 - 2ab\\cos C$. $C$ нь $0^\\circ$ руу ойртоход $c^2$ нь $(b - a)^2$ утга руу, $180^\\circ$ руу ойртоход $(a + b)^2$ утга руу ойртоно. Графикаас $(b - a)^2 = {lo}$, $(a + b)^2 = {hi}$. $b - a = {b - a}$, $a + b = {a + b}$, эндээс $a = {a}$, $b = {b}$. Шалгалт: $90^\\circ$ үед ${a}^2 + {b}^2 = {mid}$.",
              f"$c^2 = a^2 + b^2 - 2ab\\cos C$. As $C$ approaches $0^\\circ$, $c^2$ approaches $(b - a)^2$, and as $C$ approaches $180^\\circ$, it approaches $(a + b)^2$. The graph shows $(b - a)^2 = {lo}$ and $(a + b)^2 = {hi}$. So $b - a = {b - a}$ and $a + b = {a + b}$, which gives $a = {a}$, $b = {b}$. Check: at $90^\\circ$ we have ${a}^2 + {b}^2 = {mid}$."),
             ("$C = 90^\\circ$ үед $c^2$ юутай тэнцүү вэ? $C$ нь $180^\\circ$-т ойрхон бол гурвалжин ямар болох вэ?", "What is $c^2$ when $C = 90^\\circ$? What does the triangle look like when $C$ is close to $180^\\circ$?"),
             [f"Eq({a}**2 + {b}**2 - 2*{a}*{b}*cos(0), {lo})", f"Eq({a}**2 + {b}**2 - 2*{a}*{b}*cos(pi), {hi})", f"Eq({a}**2 + {b}**2, {mid})"],
             fig=gf([f], 0, 180, 30, (0, hi + st), pi=False, ys=st, names=("C", "y"), height=220))


@G.kind("compare", 2, [(5, 6), (4, 7), (6, 8)])
def _(a, b):
    al = list(range(b - a + 1, a + b))
    cs = lambda u, v, s: Q(u * u + v * v - s * s, 2 * u * v)
    ob = [c for c in al if min(cs(a, b, c), cs(a, c, b), cs(b, c, a)) < 0]
    hi, lo = [c for c in ob if c > b], [c for c in ob if c < b]
    s, d = a * a + b * b, b * b - a * a
    ans = len(ob)
    show = lambda L: ", ".join(map(str, L))
    return P(f"Гурвалжны хоёр тал ${a}$ ба ${b}$, гурав дахь тал $x$ натурал тоо. Гурвалжин мохоо өнцөгтэй байх $x$ хэдэн утга авах вэ?",
             f"Two sides of a triangle are ${a}$ and ${b}$, and the third side $x$ is a natural number. For how many values of $x$ does the triangle have an obtuse angle?",
             n(ans), [w(len(hi), "one-case", f"Зөвхөн $x$ хамгийн том тал байх тохиолдлыг тооцжээ. ${b}$ талын эсрэг өнцөг ч мохоо байж болно.", f"Only the case with $x$ as the longest side was counted. The angle opposite ${b}$ can be obtuse too."), w(len(al), "all-triangles", "Энэ бол бүх боломжит гурвалжны тоо.", "This is the number of all possible triangles."), w(len(al) - ans, "opposite-case", "Энэ бол мохоо өнцөггүй гурвалжнуудын тоо.", "This is the number of triangles without an obtuse angle."), w(len(lo), "one-case", f"Зөвхөн ${b}$ хамгийн том тал байх тохиолдлыг тооцжээ.", f"Only the case with ${b}$ as the longest side was counted.")],
             (f"Гурвалжин оршихын тулд ${b - a} < x < {a + b}$. Мохоо өнцөг хамгийн том талын эсрэг оршиж, косинус нь сөрөг. $x$ хамгийн том бол $x^2 > {a}^2 + {b}^2 = {s}$: $x = {show(hi)}$. ${b}$ хамгийн том бол ${b * b} > {a * a} + x^2$, $x^2 < {d}$: $x = {show(lo)}$. Нийт ${ans}$.",
              f"The triangle exists for ${b - a} < x < {a + b}$. An obtuse angle lies opposite the longest side, and its cosine is negative. If $x$ is the longest, $x^2 > {a}^2 + {b}^2 = {s}$: $x = {show(hi)}$. If ${b}$ is the longest, ${b * b} > {a * a} + x^2$, so $x^2 < {d}$: $x = {show(lo)}$. That makes ${ans}$."),
             (f"Хамгийн том тал $x$ байх, ${b}$ байх гэсэн хоёр тохиолдлыг тусад нь шалгаарай.", f"Test two cases: $x$ is the longest side, or ${b}$ is."),
             [f"Eq({len(hi)} + {len(lo)}, {ans})"] + [f"{c}**2 > {s}" for c in hi] + [f"{c}**2 < {d}" for c in lo])


@G.kind("figure", 3, [(5, 3, 60), (4, 2, 60), (3, 5, 120)])
def _(a, b, t):
    c2 = a * a + b * b - 2 * a * b * C_(sp.pi * t / 180)
    out = (a + b)**2
    assert c2.is_Integer
    ans = out - c2
    pts = {"O": (0, 0), "A": pol(a, 20)}
    now = 140 if t == 60 else 150
    pts["P"] = pol(b, 20 + 180 - now, pts["A"])
    q = lambda v: n(f"{v}\\pi")
    return P(f"Роботын гар $OA = {a}$ дм, $AP = {b}$ дм хоёр хэсэгтэй. $O$ цэг ширээнд бэхлэгдсэн, гар ширээний хавтгайд $O$-г тойрон бүтэн эргэж чадна. $\\angle OAP$ нь ${t}^\\circ$-аас $180^\\circ$ хүртэл өөрчлөгдөнө. $P$ үзүүр хүрч чадах бүх цэгийн эзлэх талбай хэдэн дм² вэ? Хариунд $\\pi$-г үлдээгээрэй.",
             f"A robot arm has two parts, $OA = {a}$ dm and $AP = {b}$ dm. $O$ is fixed on a table, and the arm can make a full turn round $O$ in the plane of the table. $\\angle OAP$ can change from ${t}^\\circ$ to $180^\\circ$. How many dm² is the area of all the points that the tip $P$ can reach? Leave $\\pi$ in the answer.",
             q(ans), [w(q(out), "hole-forgotten", "Энэ бол бүтэн дугуй. $P$ нь $O$-д хэт ойртож чадахгүй.", "This is the whole disc. $P$ cannot come too close to $O$."), w(q(c2), "hole-only", "Энэ бол $P$ хүрч чадахгүй дотор талын дугуй.", "This is the inner disc that $P$ cannot reach."), w(q(out - (a - b)**2), "folded-completely", f"Дотор талын радиусыг ${abs(a - b)}$ гэж авчээ. Гар ${t}^\\circ$-аас бага өнцгөөр нугарахгүй.", f"The inner radius was taken as ${abs(a - b)}$. The arm cannot fold to less than ${t}^\\circ$."), w(q(out - a * a - b * b), "right-angle-used", f"${t}^\\circ$ өнцгийн косинусыг тооцоогүй байна.", f"The cosine of ${t}^\\circ$ was left out.")],
             (f"$\\angle OAP = 180^\\circ$ үед $OP = {a + b}$, хамгийн их. ${t}^\\circ$ үед $OP^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b}\\cos {t}^\\circ = {c2}$, хамгийн бага. $P$ цагираг дүүргэнэ: $\\pi \\cdot {out} - \\pi \\cdot {c2} = {ans}\\pi$ дм².",
              f"At $\\angle OAP = 180^\\circ$ we have $OP = {a + b}$, the greatest distance. At ${t}^\\circ$, $OP^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b}\\cos {t}^\\circ = {c2}$, the least. $P$ fills a ring: $\\pi \\cdot {out} - \\pi \\cdot {c2} = {ans}\\pi$ dm²."),
             ("$OP$ хамгийн их ба хамгийн бага хэд байх вэ? Гар бүтэн эргэхэд ямар дүрс үүсэх вэ?", "What are the greatest and the least $OP$? What figure appears when the arm makes a full turn?"),
             [f"Eq(({a}+{b})**2 - ({a}**2 + {b}**2 - 2*{a}*{b}*cos(pi*{t}/180)), {ans})"],
             fig=geo_fig(pts, [seg("O", "A", a), seg("A", "P", b), ang("A", "O", "P")], show="OAP", height=150))


@G.kind("figure", 3, [(15, 3), (21, 15), (14, 4)])
def _(s, d):
    # E on AB, F on AC: folding along EF puts A on D, so DE = AE and DF = AF
    e, f = Q(s * s - s * d + d * d, 2 * s - d), Q(s * s - s * (s - d) + (s - d)**2, s + d)
    assert 0 < e < s and 0 < f < s
    pts = {"B": (0, 0), "C": (s, 0), "A": pol(s, 60), "D": (d, 0), "E": pol(float(s - e), 60), "F": pol(float(s - f), 120, (s, 0))}
    dist = lambda a, b: sqrt((pts[a][0] - pts[b][0])**2 + (pts[a][1] - pts[b][1])**2)
    assert near(dist("A", "E"), e) and near(dist("D", "E"), e) and near(dist("D", "F"), dist("A", "F"))
    m = lambda v: un(dec(v) if Q(v).q in (2, 4, 5, 10) else v, "см", "cm")
    c1, c0 = 2 * s - d, s * s - s * d + d * d
    return P(f"$ABC$ адил талт гурвалжин цаасны тал ${s}$ см. Цаасыг $EF$ шулуунаар нугалахад $A$ орой $BC$ талын $D$ цэг дээр буув, $BD = {d}$ см. Зурагт нугалсны дараах байрлалыг харуулж, $A$ оройн өмнөх байрлалыг тасархай шугамаар зурав. $AE$ хэрчим хэдэн см урт вэ?",
             f"A sheet of paper is an equilateral triangle $ABC$ with side ${s}$ cm. It is folded along the line $EF$ so that the vertex $A$ lands on the point $D$ of the side $BC$, and $BD = {d}$ cm. The figure shows the paper after the fold, with the old position of $A$ dashed. How many cm long is the segment $AE$?",
             m(e), [w(m(s - e), "other-part", "Энэ бол $BE$. $AE$ нь $AB$ талын үлдсэн хэсэг.", "This is $BE$. $AE$ is the other part of the side $AB$."), w(m(Q(s * s + d * d, 2 * s)), "right-angle-used", "$BDE$ гурвалжинд Пифагорын теорем хэрэглэжээ. $B$ өнцөг $60^\\circ$, тэгш өнцөг биш.", "The theorem of Pythagoras was used in triangle $BDE$. The angle at $B$ is $60^\\circ$, not a right angle."),
                    w(m(Q(s, 2)), "midpoint", "$E$ цэгийг $AB$ талын дунд цэг гэж үзжээ.", "$E$ was taken as the midpoint of $AB$."), w(m(Q(s * s + s * d + d * d, 2 * s + d)), "cosine-sign", "Косинустай гишүүний тэмдэг буруу байна.", "The term with the cosine has the wrong sign.")],
             (f"$AE = x$ гэе. Нугалахад урт хадгалагдах тул $DE = x$, мөн $BE = {s} - x$. $BDE$ гурвалжинд $\\angle B = 60^\\circ$: $x^2 = ({s} - x)^2 + {d}^2 - 2 \\cdot {d}({s} - x)\\cos 60^\\circ$. Хаалтыг задалбал $x^2$ устаж, ${c1}x = {c0}$ гарна. $x = {dec(e)}$ см.",
              f"Let $AE = x$. Folding keeps lengths, so $DE = x$, and $BE = {s} - x$. In triangle $BDE$ we have $\\angle B = 60^\\circ$: $x^2 = ({s} - x)^2 + {d}^2 - 2 \\cdot {d}({s} - x)\\cos 60^\\circ$. When the brackets are expanded, $x^2$ cancels and ${c1}x = {c0}$ is left. $x = {dec(e)}$ cm."),
             ("Нугалсны дараа $AE$ хэрчим хаана байрлах вэ? $BDE$ гурвалжны гурван талыг нэг үл мэдэгдэгчээр бичээрэй.", "Where is the segment $AE$ after the fold? Write the three sides of triangle $BDE$ with one unknown."),
             [f"Eq(({s} - Rational({e.p},{e.q}))**2 + {d}**2 - 2*{d}*({s} - Rational({e.p},{e.q}))*cos(pi/3), Rational({e.p},{e.q})**2)"],
             fig=geo_fig(pts, [polygon("E", "D", "F", fill=True), seg("B", "C"), seg("B", "E"), seg("C", "F"), seg("E", "F"), seg("D", "E"), seg("D", "F"), seg("A", "E", dashed=True), seg("A", "F", dashed=True)], show="ABCDEF", height=210))


@G.kind("multi-step", 3, [(7, 8, 60), (10, 19, 120), (9, 15, 60)])
def _(p, q, t):
    D_ = p * p - 4 * q
    r1, r2 = (p - sqrt(D_)) / 2, (p + sqrt(D_)) / 2
    k = 3 if t == 60 else 1
    c2 = p * p - k * q
    c = sp.sqrt(c2)
    assert c.is_Integer and near(r1 * r1 + r2 * r2 - 2 * r1 * r2 * cos(radians(t)), c2, 1e-9) and r2 < c + r1 and c < r1 + r2 and not sp.sqrt(D_).is_Integer
    sgn = "-" if t == 60 else "+"
    return P(f"Гурвалжны хоёр талын урт нь $x^2 - {p}x + {q} = 0$ тэгшитгэлийн хоёр шийд, хоорондох өнцөг нь ${t}^\\circ$. Гурав дахь талыг олоорой.",
             f"The lengths of two sides of a triangle are the two solutions of $x^2 - {p}x + {q} = 0$, and the angle between them is ${t}^\\circ$. Find the third side.",
             n(c), [w(n(rx(sp.sqrt(p * p - 2 * q))), "right-angle-used", f"Энэ бол $\\sqrt{{a^2 + b^2}}$. ${t}^\\circ$ өнцгийн косинусыг тооцоогүй байна.", f"This is $\\sqrt{{a^2 + b^2}}$. The cosine of ${t}^\\circ$ was left out."), w(n(rx(sp.sqrt(p * p - (4 - k) * q))), "cosine-sign", "Косинустай гишүүний тэмдэг буруу байна.", "The term with the cosine has the wrong sign."), w(c2, "root-left-out", "Энэ бол $c^2$.", "This is $c^2$."), w(p, "sum-of-sides", "Энэ бол хоёр талын нийлбэр. Гурав дахь тал үүнээс богино.", "This is the sum of the two sides. The third side is shorter.")],
             (f"Шийдүүд $a$, $b$ гэвэл $a + b = {p}$, $ab = {q}$. $a^2 + b^2 = {p}^2 - 2 \\cdot {q} = {p * p - 2 * q}$. $c^2 = a^2 + b^2 - 2ab\\cos {t}^\\circ = {p * p - 2 * q} {sgn} {q} = {c2}$, $c = {c}$.",
              f"Let the solutions be $a$ and $b$. Then $a + b = {p}$ and $ab = {q}$. $a^2 + b^2 = {p}^2 - 2 \\cdot {q} = {p * p - 2 * q}$. $c^2 = a^2 + b^2 - 2ab\\cos {t}^\\circ = {p * p - 2 * q} {sgn} {q} = {c2}$, so $c = {c}$."),
             ("Тэгшитгэлийг бодох албагүй. $a + b$ ба $ab$ хэдтэй тэнцүү вэ?", "There is no need to solve the equation. What are $a + b$ and $ab$?"),
             [f"Eq({p}**2 - 2*{q} - 2*{q}*cos(pi*{t}/180), {c}**2)", f"{p}**2 - 4*{q} > 0"])


@G.kind("figure", 3, [(60, 6), (120, 8), (60, 10)])
def _(t, L):
    k = -1 if t == 60 else 1  # sign of the product term
    c = C_(sp.pi * t / 180)
    d2 = sp.expand(x**2 + (L - x)**2 - 2 * x * (L - x) * c)
    m2 = d2.subs(x, Q(L, 2))
    assert min(float(d2.subs(x, L * i / 400)) for i in range(401)) >= float(m2) - 1e-9
    ans = sp.sqrt(m2)
    co = sp.Poly(d2, x).all_coeffs()
    lead = "" if co[0] == 1 else rat(co[0])
    ex = f"{lead}x^2 - {rat(-co[1])}x + {rat(co[2])}"
    sq = f"{lead}(x - {L // 2})^2 + {rat(m2)}"
    pts = {"O": (0, 0), "a1": (2.2, 0), "a2": (L + 1.5, 0), "B": pol(L, t), "b1": pol(L - 2.2, t), "b2": pol(L + 1.5, t)}
    objs = [seg("O", "a2"), seg("O", "b2"), seg("O", "a1", color="accent", arrows=1), seg("B", "b1", color="accent", arrows=1), ang("O", "a1", "B", f"{t}°")]
    m = lambda v: un(rx(v), "км", "km")
    return P(f"Хоёр шулуун зам $O$ уулзварт ${t}^\\circ$ өнцгөөр нийлнэ. Ануд $O$-оос нэг замаар гарч явна. Яг тэр үед Бат нөгөө зам дээрх, $O$-оос ${L}$ км зайтай $B$ цэгээс $O$ руу хөдөлнө (зураг). Хоёулаа ижил тогтмол хурдтай. Бат $O$-д хүрэх хүртэл тэдний хоорондох шулуун зай хамгийн багадаа хэдэн км болох вэ? Яг утгыг бичээрэй.".replace("Ануд", "Ану"),
             f"Two straight roads meet at $O$ at an angle of ${t}^\\circ$. Anu leaves $O$ along one road. At the same moment Bat starts towards $O$ from the point $B$ on the other road, ${L}$ km from $O$ (see the figure). Both move at the same constant speed. What is the least straight-line distance between them in km before Bat reaches $O$? Give the exact value.",
             m(ans), [w(m(sp.Integer(L)), "start-distance", "Энэ бол эхлэх үеийн зай.", "This is the distance at the start."), w(m(Q(L, 2)) if t == 120 else m(sp.sqrt(Q(3 * L * L, 4))), "wrong-angle", f"${t}^\\circ$ өнцгийн косинусын тэмдгийг буруу авчээ.", f"The sign of the cosine of ${t}^\\circ$ is wrong."), w(m(sp.sqrt(Q(L * L, 2))), "right-angle-used", f"Замуудын хоорондох өнцгийг $90^\\circ$ гэж үзжээ.", f"The angle between the roads was taken as $90^\\circ$."), w(m(m2), "root-left-out", "Энэ бол зайн квадрат.", "This is the square of the distance.")],
             (f"Тус бүр $x$ км явсан бол $O$-оос $x$ ба ${L} - x$ км зайд байна. Косинусын теоремоор $d^2 = x^2 + ({L} - x)^2 - 2x({L} - x)\\cos {t}^\\circ = {ex} = {sq}$. $x = {L // 2}$ үед $d^2$ хамгийн бага, $d = {rx(ans)}$ км.",
              f"When each has gone $x$ km, they are $x$ and ${L} - x$ km from $O$. By the law of cosines $d^2 = x^2 + ({L} - x)^2 - 2x({L} - x)\\cos {t}^\\circ = {ex} = {sq}$. $d^2$ is least for $x = {L // 2}$, and then $d = {rx(ans)}$ km."),
             ("Тэд тус бүр $x$ км явсны дараах зайн квадратыг бичиж, бүтэн квадрат ялгаарай.", "Write the square of the distance after each has gone $x$ km, and complete the square."),
             [f"Eq(expand({lead or 1}*(Symbol('x') - {L // 2})**2 + {rat(m2)} - ({sp.sstr(d2)})), 0)"], fig=geo_fig(pts, objs, show="OB", height=190))


@G.kind("multi-step", 3, [(8, 10, 24), (5, 7, 14), (6, 9, 20)])
def _(a, b, S0):
    s = Q(2 * S0, a * b)
    assert 0 < s < 1
    co = sqrt(1 - float(s)**2)
    p2, q2 = a * a + b * b - 2 * a * b * co, a * a + b * b + 2 * a * b * co
    ans = 2 * (a * a + b * b)
    assert near(p2 + q2, ans, 1e-9) and sqrt(q2) < a + b
    ex = Q(4, 5) if (a, b) == (8, 10) else None
    return P(f"Хоёр өөр гурвалжин бүр ${a}$ см ба ${b}$ см урттай талуудтай, талбай нь хоёулаа ${S0}$ см². Гурав дахь талууд нь $p$ см ба $q$ см. $p^2 + q^2$-ийг олоорой.",
             f"Two different triangles both have sides of ${a}$ cm and ${b}$ cm, and both have area ${S0}$ cm². Their third sides are $p$ cm and $q$ cm. Find $p^2 + q^2$.",
             n(ans), [w(a * a + b * b, "one-triangle", f"Энэ бол ${a}^2 + {b}^2$. Гурвалжин бүрийн косинусын теоремд энэ нийлбэр орно.", f"This is ${a}^2 + {b}^2$. It appears in the law of cosines of each triangle."), w(ans - 4 * S0, "area-subtracted", "Талбай $p^2 + q^2$-д нөлөөлөхгүй: косинустай гишүүд устана.", "The area has no effect on $p^2 + q^2$: the terms with the cosine cancel."), w((a + b)**2, "square-of-sum", f"Энэ бол $({a} + {b})^2$.", f"This is $({a} + {b})^2$."), w(2 * (a + b)**2, "square-of-sum", f"Энэ бол $2({a} + {b})^2$. Нийлбэрийн квадрат биш, квадратуудын нийлбэр хэрэгтэй.", f"This is $2({a} + {b})^2$. The sum of the squares is needed, not the square of the sum.")],
             (f"${F(1, 2)} \\cdot {a} \\cdot {b}\\sin C = {S0}$ тул хоёр гурвалжны $\\sin C$ тэнцүү. Гурвалжнууд өөр тул өнцгүүд нь $C$ ба $180^\\circ - C$, косинусууд нь эсрэг тэмдэгтэй. Косинусын теоремуудыг нэмэхэд косинустай гишүүд устана: $p^2 + q^2 = 2({a}^2 + {b}^2) = {ans}$.",
              f"${F(1, 2)} \\cdot {a} \\cdot {b}\\sin C = {S0}$, so $\\sin C$ is the same in both triangles. The triangles differ, so their angles are $C$ and $180^\\circ - C$, with opposite cosines. Adding the two laws of cosines makes the terms with the cosine cancel: $p^2 + q^2 = 2({a}^2 + {b}^2) = {ans}$."),
             ("Ижил синустай хоёр өнцгийн косинусууд хоорондоо ямар холбоотой вэ?", "How are the cosines of two angles with the same sine related?"),
             [f"Eq(simplify(({a * a + b * b} - 2*{a * b}*sqrt(1 - Rational({s.p},{s.q})**2)) + ({a * a + b * b} + 2*{a * b}*sqrt(1 - Rational({s.p},{s.q})**2))), {ans})", f"Rational({s.p},{s.q}) < 1"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэг бодлогод хэд хэдэн санаа уулзана.", "Several ideas meet in one problem."),
         ("Нум, өнцөг, теорем, тэгшитгэлийг дараалуулан хэрэглэх.", "Use arcs, angles, the laws and equations one after another."),
         ("Юуг олох хэрэгтэйг тэмдэглээд, түүнд хүрэх завсрын өнцөг эсвэл талыг эхлээд олно.", "Name what is wanted, and first find the angle or side that leads to it."))


@H.kind("modelling", 1, [(sp.sqrt(3), 60, None, 1), (sp.sqrt(2), None, 30, 2), (Q(3, 2), None, None, 3)])
def _(nn, al, be, i):
    pts = {"O": (0, 0), "sl": (-3.2, 0), "sr": (3.2, 0), "nu": (0, 2.5), "nd": (0, -2.5)}
    A_, B_ = {1: (60, 30), 2: (45, 30), 3: (degrees(acos(sqrt(1 - .81))), degrees(acos(.8)))}[i]
    assert near(sin(radians(A_)) / sin(radians(B_)), nn)
    pts |= {"I": pol(2.6, 90 + A_), "T": pol(2.6, 270 + B_), "la": pol(1.05, 90 + A_ / 2), "lb": pol(1.35, 270 + B_ / 2)}
    objs = [seg("sl", "sr"), seg("nu", "nd", dashed=True), seg("I", "O", color="accent"), seg("O", "T", color="accent"), ang("O", "nu", "I"), ang("O", "nd", "T"), note("la", "α"), note("lb", "β")]
    law = f"{F('\\sin\\alpha', '\\sin\\beta')}"
    base = ("Гэрлийн туяа агаараас тунгалаг биет рүү ороход чиглэлээ өөрчилнө (зураг). Гадаргуугийн перпендикулярт (тасархай) туяаны үүсгэх өнцөг агаарт $\\alpha$, биет дотор $\\beta$. " + f"${law} = n$, энд $n$ нь тухайн биетийн тогтмол тоо. ",
            "A ray of light changes its direction when it goes from air into a transparent body (see the figure). With the perpendicular to the surface (dashed) it makes the angle $\\alpha$ in air and $\\beta$ in the body. " + f"${law} = n$, where $n$ is a constant of the body. ")
    fig = geo_fig(pts, objs, height=190)
    if i == 1:
        return P(base[0] + f"$n = {rx(nn)}$, $\\alpha = {al}^\\circ$ бол $\\beta$ хэдэн градус вэ?", base[1] + f"$n = {rx(nn)}$ and $\\alpha = {al}^\\circ$. How many degrees is $\\beta$?",
                 n(deg(30)), [w(deg(60), "not-divided", "Энэ бол $\\alpha$. $\\beta$ түүнээс бага, учир нь $n > 1$.", "This is $\\alpha$. $\\beta$ is smaller, because $n > 1$."), w(deg(90), "multiplied", "Тэгвэл $\\sin\\beta = 1$ болно. $\\sin\\beta$ нь $\\sin\\alpha$-аас бага байх ёстой.", "Then $\\sin\\beta = 1$. But $\\sin\\beta$ must be less than $\\sin\\alpha$."), w(deg(45), "wrong-value", "$\\sin 45^\\circ = \\frac{\\sqrt{2}}{2}$. Энд $\\sin\\beta$ үүнээс бага.", "$\\sin 45^\\circ = \\frac{\\sqrt{2}}{2}$. Here $\\sin\\beta$ is less than that.")],
                 (f"$\\sin\\beta = \\sin 60^\\circ : \\sqrt{{3}} = {F('\\sqrt{3}', 2)} : \\sqrt{{3}} = {F(1, 2)}$. $\\beta$ хурц тул $\\beta = 30^\\circ$.", f"$\\sin\\beta = \\sin 60^\\circ : \\sqrt{{3}} = {F('\\sqrt{3}', 2)} : \\sqrt{{3}} = {F(1, 2)}$. $\\beta$ is acute, so $\\beta = 30^\\circ$."),
                 ("$\\sin\\beta$-г олоорой.", "Find $\\sin\\beta$."), ["Eq(sin(pi/3)/sin(pi/6), sqrt(3))"], fig=fig)
    if i == 2:
        return P(base[0] + f"$n = {rx(nn)}$, $\\beta = {be}^\\circ$ бол $\\alpha$ хэдэн градус вэ?", base[1] + f"$n = {rx(nn)}$ and $\\beta = {be}^\\circ$. How many degrees is $\\alpha$?",
                 n(deg(45)), [w(deg(30), "not-multiplied", "Энэ бол $\\beta$. $\\alpha$ түүнээс их, учир нь $n > 1$.", "This is $\\beta$. $\\alpha$ is larger, because $n > 1$."), w(deg(60), "wrong-value", "$\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$. Энд $\\sin\\alpha$ үүнээс бага.", "$\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$. Here $\\sin\\alpha$ is less than that."), w(deg(90), "wrong-value", "Тэгвэл $\\sin\\alpha = 1$ болж, $n = 2$ гарна.", "Then $\\sin\\alpha = 1$, which would give $n = 2$.")],
                 (f"$\\sin\\alpha = \\sqrt{{2}} \\cdot \\sin 30^\\circ = {F('\\sqrt{2}', 2)}$. $\\alpha$ хурц тул $\\alpha = 45^\\circ$.", f"$\\sin\\alpha = \\sqrt{{2}} \\cdot \\sin 30^\\circ = {F('\\sqrt{2}', 2)}$. $\\alpha$ is acute, so $\\alpha = 45^\\circ$."),
                 ("$\\sin\\alpha$-г олоорой.", "Find $\\sin\\alpha$."), ["Eq(sin(pi/4)/sin(pi/6), sqrt(2))"], fig=fig)
    return P(base[0] + "$n = 1.5$, $\\sin\\alpha = 0.9$ бол $\\cos\\beta$-г аравтын бутархайгаар олоорой.", base[1] + "$n = 1.5$ and $\\sin\\alpha = 0.9$. Find $\\cos\\beta$ as a decimal.",
             n("0.8"), [w("0.6", "stopped-early", "Энэ бол $\\sin\\beta$.", "This is $\\sin\\beta$."), w("0.4", "not-squared", "$1 - \\sin\\beta$ гэж бодсон байна. Адилтгалд квадратууд байна.", "This is $1 - \\sin\\beta$. The identity has squares."), w("0.64", "root-left-out", "Энэ бол $\\cos^2\\beta$.", "This is $\\cos^2\\beta$.")],
             ("$\\sin\\beta = 0.9 : 1.5 = 0.6$. $\\cos^2\\beta = 1 - 0.36 = 0.64$, $\\beta$ хурц тул $\\cos\\beta = 0.8$.", "$\\sin\\beta = 0.9 : 1.5 = 0.6$. $\\cos^2\\beta = 1 - 0.36 = 0.64$, and $\\beta$ is acute, so $\\cos\\beta = 0.8$."),
             ("Эхлээд $\\sin\\beta$-г олоорой.", "First find $\\sin\\beta$."), ["Eq(sqrt(1 - (Rational(9,10)/Rational(3,2))**2), Rational(8,10))"], fig=fig)


@H.kind("figure", 2, [(3, 2, 5), (9, 7, 12), (5, 10, 3)])
def _(ra, rb, rc):
    c, b, a = ra + rb, ra + rc, rb + rc
    cs = Q(b * b + c * c - a * a, 2 * b * c)
    t = {Q(1, 2): 60, Q(-1, 2): 120}[cs]
    ans = Q(t, 180) * ra
    pts = {"A": (0, 0), "B": pol(c, 0), "C": pol(b, t)}
    assert near(sqrt((pts["B"][0] - pts["C"][0])**2 + pts["C"][1]**2), a, 1e-9)
    m = lambda q: un(pl(q), "см", "cm")
    return P(f"$A$, $B$, $C$ төвтэй, ${ra}$, ${rb}$, ${rc}$ см радиустай гурван тойрог зурагт үзүүлснээр хос хосоороо гаднаасаа шүргэлцэнэ. $A$ төвтэй тойрог нөгөө хоёрыг хоёр цэгт шүргэнэ. Тэр хоёр цэгийн хооронд $A$ төвтэй тойргийн бага нум хэдэн см урт вэ? Хариунд $\\pi$-г үлдээгээрэй.",
             f"Three circles with centres $A$, $B$, $C$ and radii ${ra}$, ${rb}$, ${rc}$ cm touch each other from outside in pairs, as in the figure. The circle with centre $A$ touches the other two at two points. How many cm long is the smaller arc of the circle with centre $A$ between these two points? Leave $\\pi$ in the answer.",
             m(ans), [w(m(Q(t, 180)), "angle-for-arc", "Энэ бол радианаар илэрхийлсэн өнцөг, радиусаар үржүүлээгүй байна.", "This is the angle in radians, not yet multiplied by the radius."), w(m((2 - Q(t, 180)) * ra), "larger-arc", "Энэ бол их нум.", "This is the larger arc."), w(m((1 - Q(t, 180)) * ra), "cosine-sign", "Косинусын тэмдгийг буруу авч, өнцгийг $\\pi$ хүртэл гүйцээсэн өнцгөөр сольжээ.", "The sign of the cosine is wrong, which gives the supplementary angle.")],
             (f"Төвүүдийн хоорондох зай радиусуудын нийлбэр: $AB = {c}$, $AC = {b}$, $BC = {a}$. $\\cos A = {F(f'{c}^2 + {b}^2 - {a}^2', f'2 \\cdot {c} \\cdot {b}')} = {rat(cs)}$, $\\angle A = {t}^\\circ = {pl(Q(t, 180))}$ радиан. Шүргэлтийн цэгүүд $AB$, $AC$ дээр оршино. Нум {f'${pl(Q(t, 180))}$' if ra == 1 else f'${ra} \\cdot {pl(Q(t, 180))} = {pl(ans)}$'} см.",
              f"The distances of the centres are sums of radii: $AB = {c}$, $AC = {b}$, $BC = {a}$. $\\cos A = {F(f'{c}^2 + {b}^2 - {a}^2', f'2 \\cdot {c} \\cdot {b}')} = {rat(cs)}$, so $\\angle A = {t}^\\circ = {pl(Q(t, 180))}$ radians. The touching points lie on $AB$ and $AC$. The arc is {f'${pl(Q(t, 180))}$' if ra == 1 else f'${ra} \\cdot {pl(Q(t, 180))} = {pl(ans)}$'} cm."),
             ("$ABC$ гурвалжны талуудыг радиусуудаар бичээд $A$ өнцгийг олоорой.", "Write the sides of triangle $ABC$ with the radii and find the angle $A$."),
             [f"Eq(({c}**2 + {b}**2 - {a}**2)/Rational(2*{b}*{c}), cos(pi*{t}/180))"], fig=geo_fig(pts, [circle("A", ra), circle("B", rb), circle("C", rc)], show="ABC", height=230))


@H.kind("figure", 2, [(72, 120, -1, sp.sqrt(3), 120, 50), (72, 90, -1, sp.sqrt(2), 90, 40), (60, 90, 1, sp.sqrt(3), 120, 50)])
def _(T1, T2, way, f, t, r):
    w1, w2 = Q(360, T1), Q(360, T2)
    rel = w1 + w2 if way < 0 else w1 - w2
    ans = Q(t) / rel
    ch = lambda s: 2 * r * abs(sin(radians(float(rel) * s / 2)))
    assert ans.q == 1 and near(ch(int(ans)), r * float(f), 1e-9) and all(ch(int(ans) * i / 500) < r * float(f) for i in range(500))
    assert all(1 < 2 * pi * r / T < 7 for T in (T1, T2))
    d = rx(r * f)
    sh = 65 if way < 0 else 95
    a1, a2 = (90 + sh * float(w1 / (w1 + w2)), 90 - sh * float(w2 / (w1 + w2))) if way < 0 else (90 + sh, 90 + sh * .4)
    pts = {"O": (0, 0), "S": pol(3, 90), "A": pol(3, a1), "B": pol(3, a2)}
    m = lambda v: un(v, "секунд", "seconds")
    wd = ("эсрэг чиглэлд", "in opposite directions") if way < 0 else ("ижил чиглэлд", "in the same direction")
    sg_ = "+" if way < 0 else "-"
    other = Q(t) / (w1 - w2 if way < 0 else w1 + w2)
    return P(f"${r}$ м радиустай тойрог замын $S$ цэгээс $A$, $B$ хоёр хүн {wd[0]} зэрэг гарч гүйнэ (зураг). $A$ нэг тойргийг ${T1}$ секундэд, $B$ нь ${T2}$ секундэд гүйнэ. Хэдэн секундийн дараа тэдний хоорондох шулуун зай анх удаа ${d}$ м болох вэ?",
             f"Two people $A$ and $B$ start together at the point $S$ of a circular track of radius ${r}$ m and run {wd[1]} (see the figure). $A$ needs ${T1}$ seconds for one lap and $B$ needs ${T2}$ seconds. After how many seconds is the straight-line distance between them ${d}$ m for the first time?",
             m(ans), [w(m(other), "wrong-relative-speed", f"Тэд {wd[0]} гүйж байгаа тул өнцгийн хурдыг {'нэмнэ' if way < 0 else 'хасна'}.", f"They run {wd[1]}, so their turning speeds are {'added' if way < 0 else 'subtracted'}."), w(m(Q(t) / w1), "one-runner", "Зөвхөн $A$-гийн хөдөлгөөнийг тооцжээ.", "Only the motion of $A$ was used."), w(m(Q(t) / w2), "one-runner", "Зөвхөн $B$-гийн хөдөлгөөнийг тооцжээ.", "Only the motion of $B$ was used."), w(m(Q(180) / rel), "diameter", "Энэ үед тэд диаметрийн хоёр үзүүрт байна, зай нь илүү их.", "At this time they are at the two ends of a diameter, further apart.")],
             (f"$O$ төв, $\\varphi = \\angle AOB$ гэвэл косинусын теоремоор $AB^2 = {r}^2 + {r}^2 - 2 \\cdot {r}^2\\cos\\varphi$. $AB = {d}$ бол $\\cos\\varphi = {rat(C_(sp.pi * t / 180))}$, $\\varphi = {t}^\\circ$. $A$ секундэд ${rat(w1)}^\\circ$, $B$ нь ${rat(w2)}^\\circ$ эргэнэ, хоорондох өнцөг секунд бүрд ${rat(w1)}^\\circ {sg_} {rat(w2)}^\\circ = {rat(rel)}^\\circ$ нэмэгдэнэ. ${t} : {rat(rel)} = {rat(ans)}$ секунд.",
              f"Let $O$ be the centre and $\\varphi = \\angle AOB$. By the law of cosines $AB^2 = {r}^2 + {r}^2 - 2 \\cdot {r}^2\\cos\\varphi$. For $AB = {d}$ we get $\\cos\\varphi = {rat(C_(sp.pi * t / 180))}$ and $\\varphi = {t}^\\circ$. In one second $A$ turns through ${rat(w1)}^\\circ$ and $B$ through ${rat(w2)}^\\circ$, so the angle between them grows by ${rat(w1)}^\\circ {sg_} {rat(w2)}^\\circ = {rat(rel)}^\\circ$ every second. ${t} : {rat(rel)} = {rat(ans)}$ seconds."),
             ("Энэ зайтай хоёр цэг төвөөс ямар өнцгөөр харагдах вэ? Тэр өнцөг секундэд хэдэн градусаар нэмэгдэх вэ?", "At what angle are two points at this distance seen from the centre? By how many degrees does that angle grow in a second?"),
             [f"Eq(2*{r}**2 - 2*{r}**2*cos(pi*{t}/180), ({sp.sstr(r * f)})**2)", f"Eq({ans}*(Rational(360,{T1}) {sg_} Rational(360,{T2})), {t})"],
             fig=geo_fig(pts, [circle("O", 3), seg("A", "B", dashed=True)], show="OSAB", height=190))


@H.kind("multi-step", 2, [(4, "cos", 1, 1), (-4, "sin", 1, 1), (2, "sin", 2, 1)])
def _(b, f, rt_, c):
    # x^2 + b sqrt(rt_) x f(t) + c = 0
    B2 = Q(b * b * rt_)
    v2 = Q(4 * c) / B2
    fn = {"sin": S_, "cos": C_}[f]
    sol = [Q(j, 60) for j in range(120) if near(float(fn(sp.pi * j / 60))**2, float(v2), 1e-12)]
    assert len(sol) == 4
    v = sp.sqrt(v2)
    co = f"{abs(b)}" + (R(rt_) if rt_ > 1 else "")
    eq = f"x^2 {'+' if b > 0 else '-'} {co}x\\{f}\\theta + {c} = 0"
    pos = [s for s in sol if float(fn(sp.pi * s)) > 0]
    neg = [s for s in sol if s not in pos]
    return P(f"$0 \\le \\theta < 2\\pi$. ${eq}$ тэгшитгэл ($x$ үл мэдэгдэгч) яг нэг бодит шийдтэй байх бүх $\\theta$ өнцгийг радианаар, өсөх дарааллаар бичээрэй.",
             f"$0 \\le \\theta < 2\\pi$. Write all the angles $\\theta$, in radians and in increasing order, for which the equation ${eq}$ with the unknown $x$ has exactly one real solution.",
             lst(sol), [w(lst(pos), "negative-root-lost", f"$\\{f}\\theta = -{rx(v)}$ тохиолдлыг орхижээ.", f"The case $\\{f}\\theta = -{rx(v)}$ was left out."), w(lst(neg), "positive-root-lost", f"$\\{f}\\theta = {rx(v)}$ тохиолдлыг орхижээ.", f"The case $\\{f}\\theta = {rx(v)}$ was left out."), w(lst(sorted([pos[0], neg[0]])), "lost-solutions", "Тохиолдол бүрд нэг л өнцөг авчээ.", "Only one angle was taken in each case.")],
             (f"Яг нэг шийдтэй байхын тулд дискриминант $0$ байна: ${rat(B2)}\\{f}^2\\theta - {4 * c} = 0$. $\\{f}^2\\theta = {rat(v2)}$, $\\{f}\\theta = \\pm {rx(v)}$. Жишиг өнцөг ${pl(sol[0])}$, мөч бүрд нэг өнцөг: {lst(sol)}.",
              f"There is exactly one solution when the discriminant is $0$: ${rat(B2)}\\{f}^2\\theta - {4 * c} = 0$. $\\{f}^2\\theta = {rat(v2)}$, so $\\{f}\\theta = \\pm {rx(v)}$. The reference angle is ${pl(sol[0])}$, and there is one angle in every quadrant: {lst(sol)}."),
             ("Квадрат тэгшитгэл ямар үед яг нэг шийдтэй вэ?", "When does a quadratic equation have exactly one solution?"),
             [f"Eq({B2}*{f}({sp.sstr(s * sp.pi)})**2 - {4 * c}, 0)" for s in sol])


@H.kind("explain", 3, [("sin", 12, 0), ("cos", 48, 1), ("cos", 30, -1)])
def _(f, N, v):
    fn = {"sin": S_, "cos": C_}[f]
    sol = [i for i in range(1, 10 * N) if fn(sp.pi * N / i) == v]
    ans = len(sol)
    lst_ = ", ".join(map(str, sol))
    dv = [i for i in range(1, N + 1) if N % i == 0]
    q = F(f"{N}\\pi", "x")
    cond = {("sin", 0): (f"{F(N, 'x')}$ бүхэл тоо", f"{F(N, 'x')}$ is a whole number"), ("cos", 1): (f"{F(N, 'x')}$ тэгш тоо", f"{F(N, 'x')}$ is an even number"), ("cos", -1): (f"{F(N, 'x')}$ сондгой тоо", f"{F(N, 'x')}$ is an odd number")}[(f, v)]
    fb = [w(len(dv) if f == "cos" else 2 * len(dv), "all-divisors" if f == "cos" else "negative-counted", f"{W(N, 'gen')} бүх натурал хуваагчийг тоолжээ. ${F(N, 'x')}$ ямар тоо байх ёстойг дахин шалгаарай." if f == "cos" else "Сөрөг тоог ч тоолжээ. $x$ натурал тоо.", f"All the natural divisors of ${N}$ were counted. Check again what kind of number ${F(N, 'x')}$ must be." if f == "cos" else "Negative numbers were counted too. $x$ is a natural number."),
          w(ans - 1, "one-missing", "Нэг утга дутуу. $x = 1$-ийг бас шалгаарай." if 1 in sol else "Нэг утга дутуу.", "One value is missing. Test $x = 1$ too." if 1 in sol else "One value is missing."), w(ans + 1, "one-too-many", "Нэг утга илүү байна. Бүгдийг нь орлуулж шалгаарай.", "There is one value too many. Put each of them in and check."), w(N, "all-numbers", f"$1$-ээс ${N}$ хүртэлх бүх тоо нөхцөлийг хангахгүй.", f"Not all numbers from $1$ to ${N}$ satisfy the condition.")]
    return P(f"$\\{f} {q} = {v}$ тэнцэтгэл хэдэн натурал $x$ тоонд биелэх вэ?", f"For how many natural numbers $x$ is $\\{f} {q} = {v}$ true?",
             n(ans), fb,
             (f"$\\{f}$ функц ${v}$ утгыг {'$\\pi$-г бүхэл тоогоор үржүүлсэн' if v == 0 else '$\\pi$-г тэгш тоогоор үржүүлсэн' if v == 1 else '$\\pi$-г сондгой тоогоор үржүүлсэн'} өнцөгт авна. Иймд ${cond[0]} байна. Ийм $x$: ${lst_}$. Нийт ${ans}$.",
              f"The {'sine' if f == 'sin' else 'cosine'} is ${v}$ at {'whole' if v == 0 else 'even' if v == 1 else 'odd'} multiples of $\\pi$. So ${cond[1]}. Such $x$ are ${lst_}$. There are ${ans}$ of them.".replace("The sine", f"$\\{f}$").replace("The cosine", f"$\\{f}$")),
             (f"${q}$ нь $\\pi$-ийн хэд дахин байх ёстой вэ? $x$ нь {W(N, 'gen')} хуваагч байх уу?", f"What multiple of $\\pi$ must ${q}$ be? Is $x$ a divisor of ${N}$?"),
             [f"Eq({f}({N}*pi/{i}), {v})" for i in sol] + [f"Ne({f}({N}*pi/{i}), {v})" for i in range(1, N + 1) if i not in sol])


@H.kind("figure", 3, [("x", "x + 1", "x", 9, 3), ("x", "x + 2", "x - 1", 18, 4), ("x", "x + 3", "2x", 10, 2)])
def _(s1, s2, h, V, ans):
    ev = lambda e, v: sp.sympify(e.replace("2x", "2*x")).subs(x, v)
    vol = lambda v: ev(s1, v) * ev(s2, v) * ev(h, v) / 4
    assert vol(Q(ans)) == V and all(vol(Q(i, 4)) != V for i in range(1, 80) if Q(i, 4) != ans)
    pol_ = sp.Poly(sp.expand(ev(s1, x) * ev(s2, x) * ev(h, x)), x)

    def show(p):
        out = ""
        for (k,), c in p.terms():
            out += ((" + " if c > 0 else " - ") if out else ("-" if c < 0 else "")) + ("" if abs(c) == 1 else str(abs(c))) + ("x" if k == 1 else f"x^{k}")
        return out
    P3 = show(pol_)
    pv = lambda v: rat(pol_.eval(v) if True else 0)
    br = lambda e: f"({e})" if " " in e else e
    prod = " \\cdot ".join(br(e) for e in (s1, s2))
    m = lambda v: n(v)
    top = {"A": (0, 0), "B": (4.6, -.8), "C": (3.4, 1.2)}
    pts = {**top, **{c + "1": (u, v - 2.6) for c, (u, v) in top.items()}, "n1": (1.45, .95), "n2": (2.1, -.78), "nh": (-.55, -1.3)}
    f = geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("A", "C"), seg("A", "A1"), seg("B", "B1"), seg("A1", "B1"), seg("C", "C1", dashed=True), seg("A1", "C1", dashed=True), seg("B1", "C1", dashed=True),
                      ang("A", "B", "C", "30°"), note("n1", s1), note("n2", s2), note("nh", h)], show="", height=200)
    return P(f"Зурагт шулуун призм байна. Суурь нь ${s1}$ см ба ${s2}$ см талуудтай гурвалжин, тэдгээрийн хоорондох өнцөг $30^\\circ$. Призмийн өндөр ${h}$ см, эзлэхүүн ${V}$ см³. $x$ натурал тоо бол $x$-ийг олоорой. Зураг масштабгүй.",
             f"The figure shows a right prism. Its base is a triangle with sides ${s1}$ cm and ${s2}$ cm and an angle of $30^\\circ$ between them. The height of the prism is ${h}$ cm and its volume is ${V}$ cm³. $x$ is a natural number. Find $x$. The figure is not to scale.",
             n(ans), [w(ans + 1, "arithmetic", f"$x = {ans + 1}$ үед эзлэхүүн ${rat(vol(ans + 1))}$ см³ болно.", f"For $x = {ans + 1}$ the volume is ${rat(vol(ans + 1))}$ cm³."), w(ans - 1, "arithmetic", f"$x = {ans - 1}$ үед эзлэхүүн ${rat(vol(ans - 1))}$ см³ болно.", f"For $x = {ans - 1}$ the volume is ${rat(vol(ans - 1))}$ cm³."), w(ans + 2, "arithmetic", f"$x = {ans + 2}$ үед эзлэхүүн ${rat(vol(ans + 2))}$ см³ болно.", f"For $x = {ans + 2}$ the volume is ${rat(vol(ans + 2))}$ cm³.")],
             (f"Суурийн талбай ${F(1, 2)} \\cdot {prod} \\cdot \\sin 30^\\circ = {F(f'{s1}({s2})', 4)}$ см². Эзлэхүүн {f'${F(f"{s1}({s2})", 4)} \\cdot {br(h)} = {V}$'}, эндээс ${P3} = {4 * V}$. $x = {ans}$ үед биелнэ. $x$ ихсэхэд эзлэхүүн өсөх тул өөр натурал шийд байхгүй.",
              f"The area of the base is ${F(1, 2)} \\cdot {prod} \\cdot \\sin 30^\\circ = {F(f'{s1}({s2})', 4)}$ cm². The volume is {f'${F(f"{s1}({s2})", 4)} \\cdot {br(h)} = {V}$'}, so ${P3} = {4 * V}$. This holds for $x = {ans}$. The volume grows with $x$, so there is no other natural solution."),
             ("Суурийн талбайг хоёр тал ба хоорондох өнцгөөр бичээрэй. Гарсан тэгшитгэлд бага натурал тоонуудыг орлуулж болно.", "Write the area of the base with the two sides and the angle between them. In the equation you may try small natural numbers."),
             [f"Eq(({s1})*({s2})*({h})/4, {V})".replace("2x", "2*x").replace("x", f"({ans})")], fig=f)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тригонометрийг бүхэл тоо, рационал илэрхийлэл, төсөөтэй гурвалжинтай холбосон бодлогууд.", "Problems that join trigonometry with whole numbers, rational expressions and similarity."),
         ("Теоремыг шинэ өнцгөөс харж, товч санаагаар ашиглах.", "Look at a known law from a new side and use one short idea."),
         ("Томьёог бичээд аль хэсэг нь тогтмол, аль хэсэг нь тэмдгээ солихыг хайгаарай.", "Write the formula and look for the part that is constant and the part that changes its sign."))


@Z.kind("reverse", 4, [(7,), (13,), (19,)])
def _(c):
    sol = [(a, b) for a in range(1, 3 * c) for b in range(a, 3 * c) if a * a + b * b - a * b == c * c and a < b]
    sol = [s for s in sol if c not in s]
    assert len(sol) == 2
    sol.sort(key=sum)
    (a1, b1), (a2, b2) = sol
    p1, p2 = a1 + b1 + c, a2 + b2 + c
    pp = lambda *v: ", ".join(f"${i}$" for i in v)
    return P(f"Гурвалжны гурван тал нь өөр хоорондоо ялгаатай натурал тоо. ${c}$ урттай талын эсрэг өнцөг $60^\\circ$. Ийм гурвалжин хоёр бий. Хоёр гурвалжны периметрийг багаас нь эхлэн таслалаар зааглан бичээрэй.",
             f"The three sides of a triangle are different natural numbers. The angle opposite the side of length ${c}$ is $60^\\circ$. There are two such triangles. Write their perimeters, the smaller one first, separated by a comma.",
             pp(p1, p2), [w(pp(p1, 3 * c), "equilateral", f"${3 * c}$ нь адил талт гурвалжны периметр. Талууд ялгаатай байх ёстой.", f"${3 * c}$ is the perimeter of the equilateral triangle. The sides have to be different."), w(pp(a1 + b1, a2 + b2), "side-left-out", f"${c}$ урттай талыг нэмээгүй байна.", f"The side of length ${c}$ was not added."), w(pp(b1, b2), "sides-for-perimeters", "Эдгээр нь хамгийн урт талууд.", "These are the longest sides.")],
             (f"${c}^2 = a^2 + b^2 - 2ab\\cos 60^\\circ = a^2 + b^2 - ab$. $a < b$ гэе. $60^\\circ$ нь дунд өнцөг тул $a < {c} < b$. $a = 1$, $2$, $3$ гэх мэтээр шалгахад ($a = {a1}$, $b = {b1}$) ба ($a = {a2}$, $b = {b2}$) гарна. Периметрүүд ${a1} + {b1} + {c} = {p1}$, ${a2} + {b2} + {c} = {p2}$.",
              f"${c}^2 = a^2 + b^2 - 2ab\\cos 60^\\circ = a^2 + b^2 - ab$. Let $a < b$. Since $60^\\circ$ is the middle angle, $a < {c} < b$. Trying $a = 1$, $2$, $3$ and so on gives ($a = {a1}$, $b = {b1}$) and ($a = {a2}$, $b = {b2}$). The perimeters are ${a1} + {b1} + {c} = {p1}$ and ${a2} + {b2} + {c} = {p2}$.".replace("$3$ and so on", "$3$ and so on")),
             (f"Косинусын теоремоос $a$, $b$-ийн тэгшитгэл гаргаад ${c}$-аас бага $a$ бүрийг шалгаарай.".replace(f"${c}$-аас", W(c, "abl")), f"Get an equation for $a$ and $b$ from the law of cosines and test every $a$ less than ${c}$."),
             [f"Eq({a}**2 + {b}**2 - 2*{a}*{b}*cos(pi/3), {c}**2)" for a, b in sol])


@Z.kind("multi-step", 4, [(12,), (15,), (20,)])
def _(p):
    ans = Q(3, p)
    for i in range(1, 9):  # other triangles with this angle and perimeter
        a, b = 1.0, i / 4
        c = sqrt(a * a + b * b - a * b)
        z = p / (a + b + c)
        assert near(1 / (z * (b + c)) + 1 / (z * (a + c)), ans)
    lhs = F(1, "AC + AB") + " + " + F(1, "BC + AB")
    return P(f"$ABC$ гурвалжинд $\\angle C = 60^\\circ$, периметр нь ${p}$. ${lhs}$ нийлбэрийг олоорой. Хариуг бутархайгаар бичээрэй.",
             f"In triangle $ABC$ we have $\\angle C = 60^\\circ$, and the perimeter is ${p}$. Find the sum ${lhs}$. Write it as a fraction.",
             n(ans), [w(ans / 2, "one-term", "Адил талт гурвалжинд энэ нь зөвхөн нэг нэмэгдэхүүний утга.", "In the equilateral triangle this is the value of only one of the two terms."), w(1 / ans, "upside-down", "Энэ бол хариуны урвуу тоо.", "This is the reciprocal of the sum."),
                      w(Q(1, p), "factor-lost", "$3$ гэсэн үржигдэхүүнийг орхижээ. Хүртвэрийг периметрээр үржүүлбэл хуваариас $3$ дахин их илэрхийлэл гарна.", "The factor $3$ was lost. The numerator times the perimeter is $3$ times the denominator."), w(2 * ans, "single-sides", "Адил талт гурвалжинд энэ нь $\\frac{1}{AC} + \\frac{1}{BC}$-ийн утга. Хуваарь бүрд хоёр талын нийлбэр байна.", "In the equilateral triangle this is the value of $\\frac{1}{AC} + \\frac{1}{BC}$. Each denominator is a sum of two sides.")],
             (f"$BC = a$, $AC = b$, $AB = c$ гэе. Нийлбэр ${F('a + b + 2c', '(a + c)(b + c)')}$. Косинусын теоремоор $c^2 = a^2 + b^2 - ab$, өөрөөр хэлбэл $a^2 + b^2 = c^2 + ab$. Хүртвэрийг периметрээр үржүүлбэл $(a + b + 2c)(a + b + c) = a^2 + b^2 + 2ab + 3ac + 3bc + 2c^2 = 3(ab + ac + bc + c^2) = 3(a + c)(b + c)$. Иймд нийлбэр ${F(3, 'a + b + c')} = {F(3, p)}{'' if ans.p == 3 else ' = ' + rat(ans)}$.",
              f"Let $BC = a$, $AC = b$, $AB = c$. The sum is ${F('a + b + 2c', '(a + c)(b + c)')}$. The law of cosines gives $c^2 = a^2 + b^2 - ab$, that is $a^2 + b^2 = c^2 + ab$. The numerator times the perimeter is $(a + b + 2c)(a + b + c) = a^2 + b^2 + 2ab + 3ac + 3bc + 2c^2 = 3(ab + ac + bc + c^2) = 3(a + c)(b + c)$. So the sum is ${F(3, 'a + b + c')} = {F(3, p)}{'' if ans.p == 3 else ' = ' + rat(ans)}$."),
             ("Бутархайнуудыг нэмээд, косинусын теоремоос $a^2 + b^2$-ийг олж орлуулаарай. Хүртвэрийг периметрээр үржүүлбэл юу гарах вэ?", "Add the fractions, and use the law of cosines to replace $a^2 + b^2$. What do you get when the numerator is multiplied by the perimeter?"),
             [f"Eq(1/(Rational({p},3) + Rational({p},3)) + 1/(Rational({p},3) + Rational({p},3)), Rational({ans.p},{ans.q}))", "Eq(expand((5 + 8 + 2*7)*(5 + 8 + 7)), 3*(5 + 7)*(8 + 7))"])


@Z.kind("explain", 4, [(0,), (1,), (2,)])
def _(i):
    ptx, pf_, wtx, wf, N, zp, mult = [
        ("(x^2 - 9x + 14)", lambda t: (t - 2) * (t - 7), "\\sin \\pi x", lambda t: sin(pi * t), 10, "$x = 2$, $7$", {2: 1, 7: 1}),
        ("(x - 3)^2(x - 5)", lambda t: (t - 3)**2 * (t - 5), "\\sin \\pi x", lambda t: sin(pi * t), 8, "$x = 3$ (давталт $2$), $x = 5$", {3: 2, 5: 1}),
        ("(x^2 - 25)", lambda t: t * t - 25, "\\sin \\frac{\\pi x}{2}", lambda t: sin(pi * t / 2), 9, "$x = 5$", {5: 1})][i]
    g = lambda t: pf_(t) * wf(t)
    e = 1e-3
    ws = [z for z in range(1, N) if abs(wf(z)) < 1e-12]
    al = sorted(set(ws) | set(mult))
    cross = [z for z in al if g(z - e) * g(z + e) < 0]
    touch = [z for z in al if z not in cross]
    M = 9973
    v = [g(N * (j + .5) / M) for j in range(M)]
    assert sum(1 for a, b in zip(v, v[1:]) if a * b < 0) == len(cross)
    ans = len(cross)
    sh = lambda L: "$x = " + ", ".join(f"${z}$" for z in L)[1:]
    zen = zp.replace("давталт", "multiplicity")
    if i == 0:
        ym = (f"Долгион $x = 1$, $2$, $\\ldots$, ${N - 1}$ дээр тэг болж, тэмдгээ сольно. Олон гишүүнтийн тэг {zp}. Эдгээр цэгт хоёр үржигдэхүүн хоёулаа тэмдгээ солих тул үржвэрийн тэмдэг хэвээр үлдэж, график зөвхөн шүргэнэ. Огтлох тоо ${len(al)} - {len(touch)} = {ans}$.",
              f"The wave is zero at $x = 1$, $2$, $\\ldots$, ${N - 1}$ and changes its sign there. The zeros of the polynomial are {zen}. At these points both factors change sign, so the product keeps its sign and the graph only touches. It crosses ${len(al)} - {len(touch)} = {ans}$ times.")
    elif i == 1:
        ym = (f"Долгион $x = 1$, $2$, $\\ldots$, ${N - 1}$ дээр тэг болж, тэмдгээ сольно. Олон гишүүнтийн тэг {zp}. $x = 3$ дээр $(x - 3)^2$ тэмдгээ солихгүй тул үржвэр тэмдгээ сольж, график огтолно. $x = 5$ дээр хоёр үржигдэхүүн тэмдгээ солих тул график шүргэнэ. Огтлох тоо ${len(al)} - {len(touch)} = {ans}$.",
              f"The wave is zero at $x = 1$, $2$, $\\ldots$, ${N - 1}$ and changes its sign there. The zeros of the polynomial are {zen}. At $x = 3$ the factor $(x - 3)^2$ keeps its sign, so the product changes sign and the graph crosses. At $x = 5$ two factors change sign, so the graph touches. It crosses ${len(al)} - {len(touch)} = {ans}$ times.")
    else:
        ym = (f"Долгион {sh(ws)} дээр тэг болж, тэмдгээ сольно. Олон гишүүнт энэ завсарт {zp} дээр тэг болж, тэмдгээ сольно. Эдгээр цэг давхцахгүй тул цэг бүрд график огтолно: ${len(ws)} + 1 = {ans}$.",
              f"The wave is zero at {sh(ws)} and changes its sign there. In this interval the polynomial is zero at {zen} and changes its sign there. None of these points coincide, so the graph crosses at each of them: ${len(ws)} + 1 = {ans}$.")
    ops = [w(len(al), "touching-counted", "Шүргэх цэгийг ч огтолсон гэж тоолжээ.", "A point where the graph only touches was counted as a crossing."), w(len(ws) + len(mult), "counted-twice", "Долгион ба олон гишүүнтийн давхцсан тэгийг хоёр удаа тоолжээ.", "A common zero of the wave and the polynomial was counted twice."),
           w(len(al) - len(mult), "all-common-removed", "Олон гишүүнтийн бүх тэгийг хассан байна. Цэг бүрд тэмдгийг тусад нь шалгаарай.", "All the zeros of the polynomial were taken out. Check the sign at every point separately."), w(len(mult), "polynomial-only", "Энэ бол зөвхөн олон гишүүнтийн тэгүүд.", "These are the zeros of the polynomial only."), w(N - 1, "wrong-period", "Долгионы тэгүүдийг дахин тоолоорой.", "Count the zeros of the wave again."), w(ans + 2, "ends-counted", "Завсрын үзүүрүүд тооцогдохгүй.", "The ends of the interval do not count.")]
    return P(f"$f(x) = {ptx}{wtx}$ функцийн график $0 < x < {N}$ завсарт $x$ тэнхлэгийг хэдэн удаа огтолж нөгөө талд нь гарах вэ? Зөвхөн шүргэх цэгийг тоолохгүй.",
             f"How many times does the graph of $f(x) = {ptx}{wtx}$ cross the $x$-axis from one side to the other in the interval $0 < x < {N}$? Points where it only touches the axis do not count.",
             n(ans), ops, ym,
             ("Тэг бүрийн хоёр талд үржигдэхүүн бүрийн тэмдгийг шалгаарай.", "Check the sign of each factor on both sides of every zero."),
             [f"Eq({len(al)} - {len(touch)}, {ans})"] + [f"({(sp.sstr(sp.sympify(['x**2-9*x+14', '(x-3)**2*(x-5)', 'x**2-25'][i]).subs(x, z - Q(1, 10))))})*sin(pi*Rational({10 * z - 1},{10 if i < 2 else 20}))*({(sp.sstr(sp.sympify(['x**2-9*x+14', '(x-3)**2*(x-5)', 'x**2-25'][i]).subs(x, z + Q(1, 10))))})*sin(pi*Rational({10 * z + 1},{10 if i < 2 else 20})) < 0" for z in cross])


@Z.kind("multi-step", 4, [(24, Q(5), (6, 8, 10)), (120, Q(13), (10, 24, 26)), (60, Q(17, 2), (8, 15, 17))])
def _(S0, r, sd):
    a, b, c = sd
    p = Q(a + b + c, 2)
    assert p * (p - a) * (p - b) * (p - c) == S0**2 and Q(a * b * c, 4 * S0) == r
    D_ = 2 * r
    ans = Q(S0) / D_**2
    s = [Q(v) / D_ for v in sd]
    q = sum(s) / 2
    assert q * (q - s[0]) * (q - s[1]) * (q - s[2]) == ans**2
    return P(f"$ABC$ гурвалжны талбай ${S0}$, багтаасан тойргийн радиус $R = {rat(r)}$. ${F('BC', '\\sin A')} = 2R$ гэдэг нь мэдэгдэж байгаа. Талууд нь $\\sin A$, $\\sin B$, $\\sin C$ урттай шинэ гурвалжны талбайг бутархайгаар бичээрэй.",
             f"Triangle $ABC$ has area ${S0}$, and the circle through its vertices has radius $R = {rat(r)}$. It is known that ${F('BC', '\\sin A')} = 2R$. A new triangle has sides of length $\\sin A$, $\\sin B$, $\\sin C$. Write its area as a fraction.",
             n(ans), [w(Q(S0) / D_, "factor-not-squared", f"Уртууд ${rat(D_)}$ дахин багасвал талбай ${rat(D_)}^2$ дахин багасна.", f"When the lengths become ${rat(D_)}$ times smaller, the area becomes ${rat(D_)}^2$ times smaller."), w(Q(S0) / r**2, "radius-for-diameter", "$2R$-ийн оронд $R$-г хэрэглэжээ.", "$R$ was used instead of $2R$."), w(Q(S0) / (2 * D_**2), "halved", "Төсөөгийн коэффициентийг зөв олсон ч талбайг дахин $2$-т хуваажээ.", "The scale factor is right, but the area was divided by $2$ once more.")],
             (f"Синусын теоремоор $BC = {rat(D_)}\\sin A$, $AC = {rat(D_)}\\sin B$, $AB = {rat(D_)}\\sin C$. Иймд шинэ гурвалжин $ABC$-тэй төсөөтэй, талууд нь ${rat(D_)}$ дахин богино. Талбай ${S0} : {rat(D_)}^2 = {rat(ans)}$.",
              f"By the law of sines $BC = {rat(D_)}\\sin A$, $AC = {rat(D_)}\\sin B$ and $AB = {rat(D_)}\\sin C$. So the new triangle is similar to $ABC$ with sides ${rat(D_)}$ times shorter. Its area is ${S0} : {rat(D_)}^2 = {rat(ans)}$."),
             ("$ABC$-ийн тал бүрийг эсрэг орших өнцгийнх нь синустай харьцуулаарай. Хоёр гурвалжин ямар холбоотой вэ?", "Compare each side of $ABC$ with the sine of the angle opposite it. How are the two triangles related?"),
             [f"Eq(Rational({S0})/(2*Rational({r.p},{r.q}))**2, Rational({ans.p},{ans.q}))"])


PARTS = [A, B, C, D, E, F_, G, H, Z]
