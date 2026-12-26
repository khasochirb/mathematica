# -*- coding: utf-8 -*-
"""Integrated Math 1 · Transformations, congruence and proof.

Skill: treat slides, reflections and rotations as rules on points; decide with
them when figures are congruent; explain a compass-and-straightedge
construction by equal lengths; prove and use the facts about lines, angles,
triangles and parallelograms.
What goes wrong: a quarter turn done as a reflection in y = x; a chain of
motions done in the wrong order; SSA taken for a congruence test; the compass
opening changed halfway; parallel-line facts used when nothing says the lines
are parallel; a midsegment taken as long as the third side.
Can do it: choose the motion that explains a figure, turn it into an equation,
an inequality or a count, and say why the answer must hold.
"""
from itertools import product
from math import atan2, cos, degrees, gcd, hypot, pi, radians, sin

from bank_kit import WHY, F, P, Part, Q, S, W, ang, arc, circle, dec, geo_fig, lin, note, plane, polygon, pt, rat, region, seg, table  # noqa: F401

UNIT, PREFIX = "transformations-and-congruence", "im1-tc"
TITLE = ("Хувиргалт ба тэнцүү байдал", "Transformations & Congruence")
BLURB = ("Параллель зөөлт, тэгш хэм, эргүүлэлт ба тэдгээрийн дараалал, хөдөлгөөнөөр тодорхойлсон тэнцүү байдал, циркуль ба шугамын байгуулалт, шулуун, өнцөг, гурвалжин, параллелограммын баримтууд.",
         "Slides, reflections, rotations and their sequences, congruence by rigid motion, compass-and-straightedge constructions, and the facts about lines, angles, triangles and parallelograms.")
MASTERY = {
    "skill": ("Хөдөлгөөнийг цэгийн дүрэм болгон хэрэглэж, тэнцүү байдлыг үндэслэн, байгуулалт ба өнцөг, гурвалжин, параллелограммын баримтуудыг ашиглана.",
              "Use motions as rules on points, justify congruence, and use constructions and the facts about angles, triangles and parallelograms."),
    "mistakes": [
        ("$90^\\circ$-ын эргүүлэлтийг $y = x$ шулууны хувьд тэгш хэмтэй андуурах.", "Doing a turn of $90^\\circ$ as a reflection across $y = x$."),
        ("Дараалсан хувиргалтыг буруу дарааллаар хийх.", "Doing the steps of a sequence in the wrong order."),
        ("ТТӨ нөхцөлийг тэнцүүгийн шинж гэж үзэх.", "Taking SSA for a congruence test."),
        ("Байгуулалтын дундуур циркулийн радиусыг өөрчлөх.", "Changing the compass opening in the middle of a construction."),
        ("Параллель гэж өгөөгүй байхад параллель шулууны өнцгийн баримтыг ашиглах.", "Using the facts about parallel lines when nothing says that the lines are parallel."),
        ("Дундаж шугамыг гурав дахь талтай тэнцүү гэж авах.", "Taking a midsegment to be as long as the third side."),
    ],
    "canDo": ("Зургийг тайлбарлах хөдөлгөөнийг олж, түүнээс тэгшитгэл, тэнцэтгэл биш эсвэл тоолол гаргаад, хариу яагаад зөвийг хэлнэ.",
              "Find the motion that explains a figure, turn it into an equation, an inequality or a count, and say why the answer must hold."),
}
WHY.update({
    "sign": ("Чиглэлийн тэмдгийг дахин шалгаарай.", "Check the sign of the direction again."),
    "one-only": ("Энэ нь зөв утгуудын нэг нь. Нөгөө тохиолдлыг бас олоорой.", "That is only one of the values. Find the other case too."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "example": ("Хэд хэдэн жишээ зурж шалгаарай.", "Draw several examples and check."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${rat(v)}^\\circ$"


def pp(x, y):
    return f"${pt(x, y)}$"


def u(v, mn, en):
    return (f"${v}$ {mn}", f"${v}$ {en}")


def two(L, a, b):
    a, b = sorted((Q(a), Q(b)))
    return f"${L} = {rat(a)},\\ {L} = {rat(b)}$"


def w(t, mn, en, tag="arith"):
    return (t, tag, (mn, en))


def names(s):
    return ", ".join(f"${c}$" for c in s)


def loop(*p):
    return [*p, p[0]]


def rot(p, t, c=(0, 0)):
    a = radians(t)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * cos(a) - y * sin(a), c[1] + x * sin(a) + y * cos(a))


def ray(p, t, r):
    return (p[0] + r * cos(radians(t)), p[1] + r * sin(radians(t)))


def meet(p, t, q, s):
    """Where the line from p in direction t meets the line from q in direction s (degrees)."""
    a, b, c, e = cos(radians(t)), sin(radians(t)), cos(radians(s)), sin(radians(s))
    k = ((q[0] - p[0]) * e - (q[1] - p[1]) * c) / (a * e - b * c)
    return (p[0] + k * a, p[1] + k * b)


def turn(a, b, c):
    """Positive when a, b, c run anticlockwise."""
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def by_angles(A, B, c):
    C = meet((0, 0), A, (c, 0), 180 - B)
    return (0.0, 0.0), (float(c), 0.0), C


def poly_area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:] + p[:1]))) / 2


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хувиргалт цэгийн дүрэм болох нь", "Motions as rules on points"),
         ("Параллель зөөлт, тэгш хэм, эргүүлэлт нь цэг бүрийг өөр цэгт аваачих дүрэм. Гурвуулаа бүх уртыг хадгална.", "Slides, reflections and rotations are rules that send every point to a point. All three keep every length."),
         ("Хувиргалтын дүрмийг цэгт хэрэглэж, нөхцөлөөс дүрмийг нь олох.", "Apply the rule of a motion to points and find the rule from a condition."),
         ("Параллель зөөлт: $(x,\\ y) \\to (x + a,\\ y + b)$. Координатын эхийг тойрсон цагийн зүүний эсрэг $90^\\circ$: $(x,\\ y) \\to (-y,\\ x)$.", "A slide: $(x,\\ y) \\to (x + a,\\ y + b)$. A turn of $90^\\circ$ anticlockwise about the origin: $(x,\\ y) \\to (-y,\\ x)$."))


@A.kind("figure", 1, [((1, 3), (4, 5), (5, 1)), ((-5, -2), (-3, 3), (-1, -4)), ((2, -4), (-4, -1), (-1, -5))])
def _(a, b, c):
    v = (-b[0], -a[1])
    r = (c[0] + v[0], c[1] + v[1])
    return P("Зурагт өгсөн $ABC$ гурвалжныг параллель зөөхөд $A'$ нь $x$ тэнхлэг дээр, $B'$ нь $y$ тэнхлэг дээр буув. $C'$ цэгийн координатыг олоорой.", "Triangle $ABC$ in the figure is translated so that $A'$ is on the $x$-axis and $B'$ is on the $y$-axis. Find the coordinates of $C'$.",
             pp(*r), [w(pp(c[0] - a[0], c[1] - b[1]), "$A$ ба $B$ цэгийн үүргийг сольжээ. $x$ тэнхлэг дээр $A'$ буух ёстой.", "The roles of $A$ and $B$ are swapped. It is $A'$ that must land on the $x$-axis.", "roles"),
                      w(pp(c[0] - v[0], c[1] - v[1]), "Дүрсийг эсрэг зүг рүү зөөжээ.", "The figure was moved the opposite way.", "sign"),
                      w(pp(c[0] + v[0], c[1]), "Зөвхөн хажуу тийш зөөжээ. $A'$ хараахан $x$ тэнхлэг дээр буугаагүй.", "That moves only sideways. $A'$ is not on the $x$-axis yet.", "half"),
                      w(pp(c[0], c[1] + v[1]), "Зөвхөн босоо чиглэлд зөөжээ. $B'$ хараахан $y$ тэнхлэг дээр буугаагүй.", "That moves only up or down. $B'$ is not on the $y$-axis yet.", "half")],
             (f"$x$ тэнхлэг дээр $y = 0$ тул $A{pt(*a)}$ цэгийн $y$ координатад ${rat(v[1])}$ нэмнэ. $y$ тэнхлэг дээр $x = 0$ тул $B{pt(*b)}$ цэгийн $x$ координатад ${rat(v[0])}$ нэмнэ. Иймд $C{pt(*c)} \\to C'{pt(*r)}$.",
              f"On the $x$-axis $y = 0$, so ${rat(v[1])}$ is added to the $y$-coordinate of $A{pt(*a)}$. On the $y$-axis $x = 0$, so ${rat(v[0])}$ is added to the $x$-coordinate of $B{pt(*b)}$. So $C{pt(*c)} \\to C'{pt(*r)}$."),
             ("$A'$ нь $x$ тэнхлэг дээр бол түүний аль координат $0$ вэ?", "If $A'$ is on the $x$-axis, which of its coordinates is $0$?"),
             [f"Eq({a[1]} + ({r[1] - c[1]}), 0)", f"Eq({b[0]} + ({r[0] - c[0]}), 0)"], fig=plane(paths=[loop(a, b, c)], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@A.kind("reverse", 2, [("(k - 2)x + 3", "-y", 1, -2), ("y", "(k + 3)x - 1", 1, 3), ("(2k - 1)x", "y + 5", 2, -1)])
def _(f, g, p, q):
    a, b = sorted((Q(1 - q, p), Q(-1 - q, p)))
    ex = f"{'' if p == 1 else p}k {'-' if q < 0 else '+'} {abs(q)}"
    for k in (a, b, a + 1, b + Q(1, 3)):  # lengths of sample segments
        m = p * k + q
        keeps = all((m * dx) ** 2 + dy ** 2 == dx ** 2 + dy ** 2 for dx, dy in product(range(-3, 4), repeat=2))
        assert keeps == (k in (a, b))
    return P(f"$(x,\\ y) \\to ({f},\\ {g})$ дүрэм цэг бүрийг шинэ цэгт аваачна. Энэ дүрэм бүх хэрчмийн уртыг хадгалдаг байх $k$-ийн бүх утгыг олоорой.", f"The rule $(x,\\ y) \\to ({f},\\ {g})$ sends every point to a new point. Find all values of $k$ for which the rule keeps the length of every segment.",
             two("k", a, b), [(f"$k = {rat(max(a, b))}$", "one-only"), (f"$k = {rat(min(a, b))}$", "one-only"), w(f"$k = {rat(Q(-q, p))}$", f"Энэ утгад ${ex} = 0$ болж, олон цэг нэг цэгт давхацна.", f"Then ${ex} = 0$ and many points fall on one point.", "zero"), w(two("k", -a, -b), "Тэмдгийг сольжээ. Утгаа дүрэмд орлуулж шалгаарай.", "The signs are changed. Put your values back into the rule.", "sign")],
             (f"$x$-ийн коэффициент $1$ эсвэл $-1$ үед л $x$-ийн дагуух урт хадгалагдана: ${ex} = 1$ эсвэл ${ex} = -1$. Эндээс {two('k', a, b)}.", f"Lengths along $x$ stay the same only when the coefficient of $x$ is $1$ or $-1$: ${ex} = 1$ or ${ex} = -1$. So {two('k', a, b)}."),
             ("$x$ тэнхлэг дээрх $1$ урттай хэрчим хэдэн урттай болох вэ?", "How long does a segment of length $1$ on the $x$-axis become?"),
             [f"Eq(Abs({p}*{S(a)} + ({q})), 1)", f"Eq(Abs({p}*{S(b)} + ({q})), 1)", f"Ne({S(a)}, {S(b)})"])


MV = [("x", 1, 6, dict(A=(4, 3), B=(-2, -4), C=(3, -2), D=(-5, 2), E=(-1, 4), F=(4, -5))),
      ("y", -1, 8, dict(A=(2, 3), B=(-3, 4), C=(5, -5), D=(-4, -3), E=(-1, 3), F=(1, -2))),
      ("x", -2, 4, dict(A=(0, 5), B=(2, 1), C=(-4, -3), D=(-3, 3), E=(-6, 4), F=(0, -4)))]


@A.kind("figure", 1, [0, 1, 2])
def _(i):
    ax, m, D, T = MV[i]
    k = 0 if ax == "x" else 1
    far = {c: 2 * abs(p[k] - m) for c, p in T.items()}
    good = "".join(c for c in T if far[c] == D)
    dbl = "".join(c for c in T if far[c] == 2 * D)
    side = [c for c in good if T[c][k] > m]
    assert len(good) == 3 and 0 < len(side) < 3
    oth = "".join(c for c in T if far[c] != D)
    return P(f"Зурагт өгсөн зургаан цэгийг ${ax} = {m}$ шулууны хувьд тэгш хэмтэй хувиргав. Яг ${D}$ нэгж зайд шилжсэн бүх цэгийн үсгийг таслалаар тусгаарлан бичээрэй.", f"The six points in the figure are reflected across the line ${ax} = {m}$. Write the letters of all the points that move exactly ${D}$ units, separated by commas.",
             names(good), [w(names(side), "Шулууны нөгөө талыг бас шалгаарай.", "Check the other side of the line too.", "one-side"),
                           w(names([c for c in good if c not in side]), "Шулууны нөгөө талыг бас шалгаарай.", "Check the other side of the line too.", "one-side"),
                           w(names(oth), "Эдгээр цэг өөр зайд шилжинэ. Цэгээс шулуун хүртэлх зайг хоёр дахин авна.", "These points move other distances. Take twice the distance from the point to the line.", "double"), *([w(names(dbl), f"Эдгээр цэг шулуунаас ${D}$ нэгж зайтай тул ${2*D}$ нэгж шилжинэ.", f"These points are ${D}$ units from the line, so they move ${2*D}$ units.", "double")] if dbl else [])],
             (f"Цэг шулуун хүртэл, дараа нь нөгөө талд нь мөн тийм зай явна. Иймд шулуунаас ${D} \\div 2 = {D//2}$ нэгж зайтай цэгүүд тохирно: {names(good)}.", f"A point goes to the line and then the same distance beyond it. So the points ${D} \\div 2 = {D//2}$ units from the line fit: {names(good)}."),
             ("Цэг өөрөөсөө шулуун хүртэлх зайг хэдэн удаа туулах вэ?", "How many times does the point cover its distance to the line?"),
             [f"Eq(2*Abs({T[c][k]} - ({m})), {D})" for c in good] + [f"Ne(2*Abs({T[c][k]} - ({m})), {D})" for c in oth], fig=plane(points=[(*p, c) for c, p in T.items()]))


@A.kind("find-the-mistake", 2, [(5, 8), (-3, 12), (7, 10)])
def _(a, D):
    y = D // 2
    assert hypot(y - (-y), a - a) == D
    return P(f"$A({a},\\ y)$ цэгийг координатын эхийг тойруулан цагийн зүүний эсрэг $90^\\circ$ эргүүлэх ёстой, $y > 0$. Номин $(x,\\ y) \\to (y,\\ x)$ дүрэм хэрэглэжээ. Түүний цэг зөв цэгээс ${D}$ нэгж зайд байв. Зөв цэгийн координатыг олоорой.",
             f"The point $A({a},\\ y)$ with $y > 0$ must be rotated $90^\\circ$ anticlockwise about the origin. Nomin used the rule $(x,\\ y) \\to (y,\\ x)$. Her point was ${D}$ units from the correct one. Find the coordinates of the correct point.",
             pp(-y, a), [w(pp(y, a), "Энэ нь Номингийн цэг. Энэ дүрэм $y = x$ шулууны хувьд тэгш хэм.", "That is Nomin's point. Her rule is a reflection across $y = x$.", "swap"),
                         w(pp(-D, a), f"${D}$ нь $y$ ба $-y$ хоёрын хоорондох зай, өөрөөр хэлбэл $2y$.", f"${D}$ is the distance between $y$ and $-y$, that is, $2y$.", "double"),
                         w(pp(y, -a), "Цагийн зүүний дагуу эргүүлжээ.", "That turns clockwise.", "sign")],
             (f"Зөв цэг $(-y,\\ {a})$, Номингийн цэг $(y,\\ {a})$. Хоорондох зай $2y = {D}$ тул $y = {y}$. Зөв цэг {pp(-y, a)}.", f"The correct point is $(-y,\\ {a})$ and Nomin's is $(y,\\ {a})$. The distance is $2y = {D}$, so $y = {y}$. The correct point is {pp(-y, a)}."),
             ("Зөв цэг ба Номингийн цэгийг $y$-ээр бичээд харьцуулаарай.", "Write the correct point and Nomin's point with $y$ and compare them."), [f"Eq(({y} - (-{y}))**2 + ({a} - ({a}))**2, {D}**2)"])


@A.kind("modelling", 2, [(12, 24, 10), (8, 16, 38), (10, 30, 12)])
def _(N, T, t):
    s = Q(t * N, T)
    assert s.q == 1
    s = int(s)
    seat = lambda k: (k - 1) % N + 1
    r = seat(1 - s)
    # simulate: cabin c starts at angle -90 + 360(c-1)/N and turns anticlockwise
    low = [c for c in range(1, N + 1) if abs(sin(radians(-90 + 360 * (c - 1) / N + 360 * t / T)) + 1) < 1e-9]
    assert low == [r]
    pts, ob = {"O": (0, 0)}, [circle("O", 3)]
    for c in range(1, N + 1):
        a = -90 + 360 * (c - 1) / N
        pts[f"p{c}"], pts[f"q{c}"] = ray((0, 0), a, 3), ray((0, 0), a, 3.65)
        ob += [seg("O", f"p{c}"), note(f"q{c}", c)]
    return P(f"Зурагт паркийн том хүрдний ${N}$ бүхээгийг дугаарлажээ. $1$ дугаартай бүхээг хамгийн доор байна. Хүрд цагийн зүүний эсрэг жигд эргэж, нэг бүтэн эргэлтийг ${T}$ минутад хийдэг. ${t}$ минутын дараа хэд дугаартай бүхээг хамгийн доор байх вэ?",
             f"The ${N}$ cabins of a Ferris wheel are numbered in the figure. Cabin $1$ is at the bottom. The wheel turns anticlockwise at a steady speed, one full turn in ${T}$ minutes. What is the number of the cabin at the bottom after ${t}$ minutes?",
             n(r), [w(n(seat(1 + s)), "Хүрдийг эсрэг зүг рүү эргүүлжээ.", "The wheel was turned the wrong way.", "sign"),
                    w(n(seat(s)), "Энэ тоо шилжсэн байрын тооноос гарсан. $1$ дугаартай бүхээг биш, доор ирэх бүхээгийг хайж байна.", "That comes from the number of places moved. We need the cabin that arrives at the bottom.", "count"),
                    w(n(seat(r + 1)), "Нэг байраар зөрсөн байна.", "That is one place off.", "off-one"), w(n(seat(r - 1)), "Нэг байраар зөрсөн байна.", "That is one place off.", "off-one")],
             (f"Нэг байраар ${T} \\div {N} = {T//N}$ минутад шилжинэ. ${t}$ минутад ${t} \\div {T//N} = {s}$ байраар шилжинэ. Доор ирэх бүхээг $1$ дугаартай бүхээгээс цагийн зүүний дагуу ${s}$ байрны цаана байсан: энэ нь {n(r)} дугаартай.",
              f"The wheel moves one place in ${T} \\div {N} = {T//N}$ minutes. In ${t}$ minutes it moves ${t} \\div {T//N} = {s}$ places. The cabin that arrives at the bottom was ${s}$ places clockwise from cabin $1$: it is number {n(r)}."),
             ("Нэг байраар шилжихэд хэдэн минут болох вэ?", "How many minutes does it take to move one place?"), [f"Eq(Mod({r} - 1 + {t}*{N}/{T}, {N}), 0)"],
             fig=geo_fig(pts, ob, height=210))


@A.kind("figure", 2, [((-5, 9), (2, -1), 1, 0, "b"), ((-6, 7), (1, -2), Q(1, 2), -2, "b"), ((-7, -3), (2, 1), -1, 5, "a")])
def _(a, v, m, b, side):
    f = lambda k: (a[1] + v[1] * k) - (Q(m) * (a[0] + v[0] * k) + b)
    ok = (lambda t: t < 0) if side == "b" else (lambda t: t > 0)
    r = next(k for k in range(1, 40) if ok(f(k)))
    assert not ok(f(0)) and all(ok(f(k)) for k in range(r, 40))
    st, gain = abs(f(0)), abs(f(1) - f(0))
    L = lin(m, b)
    ps = ("доор", "below") if side == "b" else ("дээр", "above")
    x, y = f"{a[0]} + {'' if v[0] == 1 else v[0]}n", f"{a[1]} {'-' if v[1] < 0 else '+'} {'' if abs(v[1]) == 1 else abs(v[1])}n"
    rule = f"(x {'-' if v[0] < 0 else '+'} {abs(v[0])},\\ y {'-' if v[1] < 0 else '+'} {abs(v[1])})"
    sgn = "<" if side == "b" else ">"
    on = f(r - 1) == 0
    return P(f"Зурагт өгсөн $A$ цэгийг $(x,\\ y) \\to {rule}$ дүрмээр дахин дахин зөөв. Хэд дэх зөөлтийн дараа цэг анх удаа $y = {L}$ шулууны {'доод' if side == 'b' else 'дээд'} талд гарах вэ? Шулуун дээр буувал {'доод' if side == 'b' else 'дээд'} талд гарсанд тооцохгүй.",
             f"The point $A$ in the figure is moved again and again by the rule $(x,\\ y) \\to {rule}$. After how many moves is it {ps[1]} the line $y = {L}$ for the first time? A point on the line does not count as {ps[1]} it.",
             n(r), [w(n(r - 1), "Энэ үед цэг яг шулуун дээр байна." if on else "Энэ үед цэг шулууныг хараахан өнгөрөөгүй байна.", "Then the point is exactly on the line." if on else "Then the point has not passed the line yet.", "off-one"),
                    w(n(r + 1), "Цэг үүнээс нэг зөөлтийн өмнө шулууныг өнгөрсөн.", "The point has already passed the line one move earlier.", "off-one"),
                    w(n(st), "Энэ нь эхний босоо зай. Нэг зөөлтөд хэдээр өөрчлөгдөхийг бас тооцоорой.", "That is the height difference at the start. Find how much it changes in one move.", "start"), w(n(r + 3), "Хэт олон удаа зөөжээ.", "That is too many moves.", "arith")],
             (f"$n$ зөөлтийн дараа цэг $({x},\\ {y})$ болно. ${y} {sgn} {_put(m, b, x)}$ тэнцэтгэл бишээс $n > {rat(Q(st) / gain)}$. Хамгийн бага бүхэл $n$ нь {n(r)}.",
              f"After $n$ moves the point is $({x},\\ {y})$. The inequality ${y} {sgn} {_put(m, b, x)}$ gives $n > {rat(Q(st) / gain)}$. The least whole $n$ is {n(r)}."),
             ("$n$ зөөлтийн дараах цэгийн координатыг $n$-ээр бичээрэй.", "Write the coordinates after $n$ moves in terms of $n$."),
             [f"{a[1]} + ({v[1]})*{r} {sgn} {S(m)}*({a[0]} + {v[0]}*{r}) + ({b})", f"Not({a[1]} + ({v[1]})*{r - 1} {sgn} {S(m)}*({a[0]} + {v[0]}*{r - 1}) + ({b}))"],
             fig=plane(x=(-8, 10), y=(-6, 10), xStep=2, yStep=2, lines=[(m, b)], points=[(*a, "A")]) if side == "a" or a[1] == 9 or m != 1 else plane(lines=[(m, b)], points=[(*a, "A")]))


def _put(m, b, x):
    m = Q(m)
    t = f"({x})" if m != 1 or b else x
    t = t if m == 1 and not b else f"{'' if m == 1 else '-' if m == -1 else rat(m)}{t}"
    return t + (f" {'-' if b < 0 else '+'} {abs(b)}" if b else "")


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тэнхлэг ба төвийг олох", "Finding mirrors and centres"),
         ("Тэгш хэмийн тэнхлэг нь цэг ба түүний дүрсийн яг дунд, эргүүлэлтийн төв нь хоёулангаас нь ижил зайд оршино.", "A mirror line lies exactly midway between a point and its image. The centre of a rotation is equally far from both."),
         ("Дүрс ба дүрснээс нь тэнхлэг, төв, шулууны тэгшитгэлийг олох.", "Find a mirror, a centre or the equation of an image line from a figure and its image."),
         ("$x = m$ шулууны хувьд $x \\to 2m - x$. $P(p,\\ q)$ цэгийг тойрсон $180^\\circ$: $(x,\\ y) \\to (2p - x,\\ 2q - y)$.", "Across the line $x = m$: $x \\to 2m - x$. A turn of $180^\\circ$ about $P(p,\\ q)$: $(x,\\ y) \\to (2p - x,\\ 2q - y)$."))


@B.kind("figure", 1, [((-2, 4), (4, -2), dict(K=(1, 1), L=(3, 0), M=(-3, -3), N=(0, -3), T=(4, 4)), "KMT"), ((-4, 0), (2, 2), dict(K=(0, -2), L=(2, -3), M=(-1, 1), N=(-2, 4), T=(-4, 5)), "KMN"), ((0, 5), (4, -3), dict(K=(5, 1), L=(4, 2), M=(-3, 1), N=(0, 0), T=(-2, -1)), "LNT")])
def _(a, a1, T, good):
    dist = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    assert good == "".join(c for c in T if dist(a, T[c]) == dist(a1, T[c]))
    mid = next(c for c in good if 2 * T[c][0] == a[0] + a1[0] and 2 * T[c][1] == a[1] + a1[1]) if any(2 * T[c][0] == a[0] + a1[0] and 2 * T[c][1] == a[1] + a1[1] for c in good) else None
    bad = [c for c in T if c not in good]
    g = good[0]
    s = dist(a, T[g])
    return P("Ямар нэг эргүүлэлт зурагт өгсөн $A$ цэгийг $A'$ цэгт буулгана. $K$, $L$, $M$, $N$, $T$ цэгүүдээс энэ эргүүлэлтийн төв байж болох бүх цэгийг таслалаар тусгаарлан бичээрэй.", "Some rotation takes the point $A$ in the figure to $A'$. Write all of the points $K$, $L$, $M$, $N$, $T$ that can be the centre of that rotation, separated by commas.",
             names(good), [w(names(mid), "Энэ нь зөвхөн $180^\\circ$ эргүүлэх үеийн төв. Өөр өнцгөөр эргүүлж болно.", "That is the centre only for a turn of $180^\\circ$. Other angles are possible.", "one-only") if mid else w(names(good[:1]), "Энэ цэг болно, гэхдээ ганц биш.", "This point works, but it is not the only one.", "one-only"),
                           w(names(good[:2]), "Ижил зайд орших цэг бас бий.", "There is one more point at equal distances.", "one-only"),
                           w(names("".join(sorted(good + bad[0]))), f"${bad[0]}$ цэгээс $A$ ба $A'$ хүртэлх зай ялгаатай.", f"The distances from ${bad[0]}$ to $A$ and $A'$ are different.", "distance"), w(names(T), "Төв бүр $A$ ба $A'$-аас ижил зайд байх ёстой.", "A centre must be equally far from $A$ and $A'$.", "distance")],
             (f"Эргүүлэхэд төв хүртэлх зай хадгалагдах тул төв нь $A$, $A'$ хоёроос ижил зайд байна. Жишээлбэл ${g}A^2 = {abs(a[0]-T[g][0])}^2 + {abs(a[1]-T[g][1])}^2 = {s}$, ${g}A'^2 = {abs(a1[0]-T[g][0])}^2 + {abs(a1[1]-T[g][1])}^2 = {s}$. Ингэж шалгахад {names(good)} тохирно.",
              f"A rotation keeps the distance to its centre, so the centre is equally far from $A$ and $A'$. For example ${g}A^2 = {abs(a[0]-T[g][0])}^2 + {abs(a[1]-T[g][1])}^2 = {s}$ and ${g}A'^2 = {abs(a1[0]-T[g][0])}^2 + {abs(a1[1]-T[g][1])}^2 = {s}$. Checking each point this way leaves {names(good)}."),
             ("Төвөөс $A$ хүртэлх зай ба $A'$ хүртэлх зай хоорондоо ямар байх ёстой вэ?", "How must the distances from the centre to $A$ and to $A'$ compare?"),
             [f"{'Eq' if c in good else 'Ne'}(({a[0]}-({T[c][0]}))**2+({a[1]}-({T[c][1]}))**2, ({a1[0]}-({T[c][0]}))**2+({a1[1]}-({T[c][1]}))**2)" for c in T], fig=plane(points=[(*a, "A"), (*a1, "A'"), *[(*p, c) for c, p in T.items()]]))


@B.kind("find-the-mistake", 1, [(6, 1, 2), (-3, 4, 1), (1, -3, -2)])
def _(a, b, c):
    good, bad = (a, 2 * c - b), (2 * c - a, b)
    v = (good[0] - bad[0], good[1] - bad[1])
    return P(f"$A{pt(a, b)}$ цэгийг $y = {c}$ шулууны хувьд тэгш хэмтэй хувиргах ёстой байтал Бат $x = {c}$ шулууныг авчээ. Түүний цэгийг зөв цэг дээр нь буулгах параллель зөөлт $(x,\\ y) \\to (x + a,\\ y + b)$ бол $(a,\\ b)$ хосыг олоорой.",
             f"The point $A{pt(a, b)}$ had to be reflected across the line $y = {c}$, but Bat used the line $x = {c}$. The translation $(x,\\ y) \\to (x + a,\\ y + b)$ takes his point to the correct one. Find the pair $(a,\\ b)$.",
             pp(*v), [w(pp(-v[0], -v[1]), "Энэ нь зөв цэгээс Батын цэг рүү зөөнө.", "That moves from the correct point to Bat's.", "sign"),
                      w(pp(*good), "Энэ нь зөв цэгийн координат. Зөөлтийг асуусан.", "Those are the coordinates of the correct point. The question asks for the translation.", "halfway"),
                      w(pp(good[0] - a, good[1] - b), "Энэ нь $A$-аас зөв цэг рүү зөөнө. Батын цэгээс эхлэх ёстой.", "That moves $A$ to the correct point. Start from Bat's point.", "start"), w(pp(v[1], v[0]), "Хоёр координатын байрыг сольжээ.", "The two coordinates are swapped.", "swap")],
             (f"Зөв цэг $({a},\\ 2 \\cdot {_b(c)} - {_b(b)}) = {pt(*good)}$. Батын цэг $(2 \\cdot {_b(c)} - {_b(a)},\\ {b}) = {pt(*bad)}$. Зөрүү нь {pp(*v)}.", f"The correct point is $({a},\\ 2 \\cdot {_b(c)} - {_b(b)}) = {pt(*good)}$. Bat's point is $(2 \\cdot {_b(c)} - {_b(a)},\\ {b}) = {pt(*bad)}$. The difference is {pp(*v)}."),
             ("Эхлээд хоёр цэгийг хоёуланг нь олоорой.", "First find both points."), [f"Eq({2*c - a} + ({v[0]}), {a})", f"Eq({b} + ({v[1]}), 2*({c}) - ({b}))"])


def _b(v):
    return f"({rat(v)})" if v < 0 else rat(v)


@B.kind("multi-step", 2, [(2, 1, 1, -1), (-3, 4, 2, 1), (Q(1, 2), -2, -2, 1)])
def _(m, b, p, q):
    m = Q(m)
    k = 2 * q - b - 2 * p * m
    assert m * p + b != q
    for x in (-3, 0, 5):
        assert 2 * q - (m * x + b) == m * (2 * p - x) + k
    Y = lambda s, t: f"$y = {lin(s, t)}$"
    x0 = 0
    im = (2 * p, 2 * q - b)
    return P(f"$y = {lin(m, b)}$ шулууныг $P{pt(p, q)}$ цэгийг тойруулан $180^\\circ$ эргүүлэв. Гарсан шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", f"The line $y = {lin(m, b)}$ is rotated $180^\\circ$ about the point $P{pt(p, q)}$. Write the equation of its image in the form $y = mx + b$.",
             Y(m, k), [w(Y(m, -b), "Энэ нь координатын эхийг тойруулсан дүрс. Төв нь $P$ цэг.", "That is the image for a turn about the origin. The centre is $P$.", "centre"),
                       w(Y(m, 2 * q - b), f"$P$ цэгийн $x$ координатыг тооцоогүй байна. ${pt(0, b)}$ цэг ${pt(0, 2*q-b)}$ биш, ${pt(*im)}$ цэгт очно.", f"The $x$-coordinate of $P$ is left out. The point ${pt(0, b)}$ goes to ${pt(*im)}$, not to ${pt(0, 2*q-b)}$.", "half"),
                       w(Y(-m, k), "Налалтын тэмдгийг сольжээ. $180^\\circ$ эргүүлэхэд шулуун өөртэйгөө параллель болно.", "The sign of the slope is changed. A turn of $180^\\circ$ gives a parallel line.", "sign")],
             (f"$180^\\circ$ эргүүлэхэд шулуун параллель шулуунд очих тул налалт ${rat(m)}$ хэвээр. ${pt(0, b)}$ цэг ${pt(*im)}$ цэгт очно. Энэ цэгийг дайрах шулуун: {Y(m, k)}.", f"A turn of $180^\\circ$ takes a line to a parallel line, so the slope stays ${rat(m)}$. The point ${pt(0, b)}$ goes to ${pt(*im)}$. The line through it is {Y(m, k)}."),
             ("Шулууны налалт өөрчлөгдөх үү? Нэг цэг нь хаана очихыг олоорой.", "Does the slope change? Find where one point of the line goes."),
             [f"Eq({S(m)}*({im[0]}) + ({S(k)}), {S(im[1])})", f"Eq({S(m)}*(2*({p}) - 1) + ({S(k)}), 2*({q}) - ({S(m)} + ({b})))"])


@B.kind("figure", 2, [(1, 9, 1, 4, 12), (-6, 4, 2, 4, 8), (-3, 3, -2, 3, 20)])
def _(x1, x2, y1, y2, ar):
    h, L = y2 - y1, x2 - x1
    k = Q(ar, h)
    a, b = Q(x1 + x2, 2) - (L - k) / 2, Q(x1 + x2, 2) + (L - k) / 2
    ov = lambda m: min(x2, 2 * m - x1) - max(x1, 2 * m - x2)
    assert ov(a) == ov(b) == k and a.q == b.q == 1 and [m for m in range(-20, 21) if ov(m) == k] == [a, b]
    ax = (min(-1, x1 - 1), max(1, x2 + 1))
    return P(f"Зурагт өгсөн тэгш өнцөгтийг $x = m$ шулууны хувьд тэгш хэмтэй хувиргав. Анхны ба гарсан тэгш өнцөгтийн давхцсан хэсгийн талбай ${ar}$ квадрат нэгж болжээ. $m$-ийн бүх утгыг олоорой.",
             f"The rectangle in the figure is reflected across the line $x = m$. The part where the rectangle and its image overlap has area ${ar}$ square units. Find all values of $m$.",
             two("m", a, b), [(f"$m = {rat(b)}$", "one-only"), (f"$m = {rat(a)}$", "one-only"), w(f"$m = {rat(Q(x1 + x2, 2))}$", "Энэ үед хоёр тэгш өнцөгт бүтнээрээ давхцана.", "Then the two rectangles overlap completely.", "full")],
             (f"Өндөр ${h}$ тул давхцсан хэсгийн өргөн ${ar} \\div {h} = {rat(k)}$. Тэнхлэг давхцсан хэсгийн голд байх ба энэ хэсэг тэгш өнцөгтийн баруун эсвэл зүүн захад тулна: $m = {x2} - {rat(k/2)} = {rat(b)}$ эсвэл $m = {x1} + {rat(k/2)} = {rat(a)}$.",
              f"The height is ${h}$, so the overlap is ${ar} \\div {h} = {rat(k)}$ wide. The mirror is in the middle of the overlap, and the overlap reaches the right or the left side of the rectangle: $m = {x2} - {rat(k/2)} = {rat(b)}$ or $m = {x1} + {rat(k/2)} = {rat(a)}$."),
             ("Давхцсан хэсэг $x = m$ шулууны хувьд тэгш хэмтэй. Өргөн нь хэд вэ?", "The overlap is symmetric about $x = m$. How wide is it?"),
             [f"Eq((Min({x2}, 2*({S(t)}) - ({x1})) - Max({x1}, 2*({S(t)}) - ({x2})))*{h}, {ar})" for t in (a, b)], fig=plane(x=(0, 10) if x1 == 1 else (-8, 8) if x1 == -6 else (-6, 6), y=(0, 6) if x1 == 1 else (-2, 6) if x1 == -6 else (-4, 4), paths=[loop((x1, y1), (x2, y1), (x2, y2), (x1, y2))]))


@B.kind("reverse", 3, [(1, 10), (-2, 6), (3, 14)])
def _(a, D):
    p, q = a - D // 2, a + D // 2
    assert D % 2 == 0 and all(abs((2 * a - t) - (2 * r - t)) == D for t in (-4, 0, 7) for r in (p, q))
    return P(f"$A$ цэгийг $x = {a}$ шулууны хувьд тэгш хэмтэй хувиргахад $B$ цэг, харин $x = p$ шулууны хувьд тэгш хэмтэй хувиргахад $C$ цэг гарав. $BC = {D}$ бол $p$-ийн бүх утгыг олоорой.", f"The point $A$ is reflected across the line $x = {a}$, which gives $B$. It is also reflected across the line $x = p$, which gives $C$. If $BC = {D}$, find all values of $p$.",
             two("p", p, q), [(f"$p = {q}$", "one-only"), (f"$p = {p}$", "one-only"), w(two("p", a - D, a + D), "Тэнхлэг $d$ нэгжээр шилжихэд дүрс $2d$ нэгжээр шилжинэ.", "When the mirror moves $d$ units, the image moves $2d$ units.", "double"), w(two("p", -p, -q), "Тэмдгийг сольжээ.", "The signs are changed.", "sign")],
             (f"$A$-гийн эхний координатыг $t$ гэвэл $B$-д $2 \\cdot {_b(a)} - t$, $C$-д $2p - t$ болно. Ялгавар нь $2p - {_b(2*a)}$, $t$ хасагдана. $|2p - {_b(2*a)}| = {D}$ тул {two('p', p, q)}.", f"Let $t$ be the first coordinate of $A$. Then $B$ has $2 \\cdot {_b(a)} - t$ and $C$ has $2p - t$. The difference is $2p - {_b(2*a)}$, because $t$ cancels. From $|2p - {_b(2*a)}| = {D}$ we get {two('p', p, q)}."),
             ("$A$-гийн эхний координатыг $t$ гээд $B$, $C$ цэгийн эхний координатыг бичээрэй.", "Call the first coordinate of $A$ $t$ and write the first coordinates of $B$ and $C$."), [f"Eq(Abs(2*({p}) - 2*({a})), {D})", f"Eq(Abs(2*({q}) - 2*({a})), {D})"])


@B.kind("multi-step", 3, [(2, 4), (Q(1, 2), 3), (3, 6)])
def _(m, b):
    m = Q(m)
    x = Q(b) / m
    r = 2 * b * x
    assert poly_area([(float(x), 0), (0, b), (-float(x), 0), (0, -b)]) == float(r)
    return P("Зурагт өгсөн шулууныг $x$ тэнхлэгийн хувьд, мөн $y$ тэнхлэгийн хувьд тэгш хэмтэй хувиргаж, мөн координатын эхийг тойруулан $180^\\circ$ эргүүлэв. Анхны шулуун ба гарсан гурван шулуунаар хүрээлэгдсэн дөрвөн өнцөгтийн талбайг олоорой.",
             "The line in the figure is reflected across the $x$-axis, it is also reflected across the $y$-axis, and it is also rotated $180^\\circ$ about the origin. Find the area of the quadrilateral enclosed by the line and these three images.",
             n(r), [w(n(r / 4), "Энэ нь зөвхөн дөрөвний нэг нь: анхны шулуун тэнхлэгүүдтэй үүсгэсэн гурвалжны талбай.", "That is only one quarter: the triangle that the first line makes with the axes.", "quarter"), w(n(r / 2), "Энэ нь дүрсийн зөвхөн хагас нь.", "That is only half of the figure.", "half"),
                    w(n(2 * r), "Диагоналиудын үржвэрийг авчээ. Түүний хагас нь талбай.", "That is the product of the diagonals. The area is half of it.", "double")],
             (f"Шулуун тэнхлэгүүдийг ${pt(-x, 0)}$ ба ${pt(0, b)}$ цэгт огтолно. Гурван дүрс нь ${pt(x, 0)}$ ба ${pt(0, -b)}$ цэгийг нэмнэ. Диагоналиуд нь ${rat(2*x)}$ ба ${2*b}$ урттай ромб гарч, талбай нь ${rat(2*x)} \\cdot {2*b} \\div 2 = {rat(r)}$.",
              f"The line meets the axes at ${pt(-x, 0)}$ and ${pt(0, b)}$. The images add the points ${pt(x, 0)}$ and ${pt(0, -b)}$. This is a rhombus with diagonals ${rat(2*x)}$ and ${2*b}$, so its area is ${rat(2*x)} \\cdot {2*b} \\div 2 = {rat(r)}$."),
             ("Шулуун тэнхлэгүүдийг хаана огтолж байна вэ? Тэр цэгүүдийн дүрсийг олоорой.", "Where does the line meet the axes? Find the images of those points."), [f"Eq(4*({b}*({b}/{S(m)})/2), {S(r)})"], fig=plane(x=(-8, 8), y=(-8, 8), lines=[(m, b)]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Дараалсан хувиргалт ба тэгш хэм", "Sequences of motions and symmetry"),
         ("Дараалсан хөдөлгөөнийг алхам алхмаар хийнэ. Тэгш хэм бол дүрсийг өөр дээр нь буулгадаг хөдөлгөөн.", "Do a sequence of motions step by step. A symmetry is a motion that carries a figure onto itself."),
         ("Дараалсан хувиргалтыг нэгээр солих, дутуу алхмыг олох, тэгш хэмийг тоолоход ашиглах.", "Replace a sequence by one motion, find a missing step and use symmetry to count."),
         ("Тэгш хэмийг тэгш тооны удаа хийвэл дүрсийн чиглэл (оройнуудын тойрох чиглэл) хэвээр, сондгой удаа хийвэл эсрэгээрээ болно. Зөв $n$ өнцөгтийн хамгийн бага эргэлт $360^\\circ \\div n$.", "An even number of reflections restores the orientation and an odd number reverses it. The smallest turn of a regular polygon with $n$ sides is $360^\\circ \\div n$."))


@C.kind("reverse", 1, [(("$x$ тэнхлэгийн хувьд тэгш хэм", "reflection across the $x$-axis"), (2, 5), (2, -5), ("координатын эхийг тойрсон $180^\\circ$ эргүүлэлт", "rotation of $180^\\circ$ about the origin"), (3, -1), (-3, 1)),
                       (("координатын эхийг тойрсон цагийн зүүний эсрэг $90^\\circ$ эргүүлэлт", "rotation of $90^\\circ$ anticlockwise about the origin"), (-4, 1), (-1, -4), ("$y$ тэнхлэгийн хувьд тэгш хэм", "reflection across the $y$-axis"), (-3, 2), (3, 2)),
                       (("$y = x$ шулууны хувьд тэгш хэм", "reflection across $y = x$"), (3, -2), (-2, 3), ("координатын эхийг тойрсон цагийн зүүний эсрэг $90^\\circ$ эргүүлэлт", "rotation of $90^\\circ$ anticlockwise about the origin"), (4, 1), (1, -4))])
def _(s1, a, p, s3, e, q):
    r90 = lambda t: (-t[1], t[0])
    fx = {"reflection across the $x$-axis": lambda t: (t[0], -t[1]), "reflection across the $y$-axis": lambda t: (-t[0], t[1]), "reflection across $y = x$": lambda t: (t[1], t[0]), "rotation of $180^\\circ$ about the origin": lambda t: (-t[0], -t[1]), "rotation of $90^\\circ$ anticlockwise about the origin": r90}
    v = (q[0] - p[0], q[1] - p[1])
    assert fx[s1[1]](a) == p and fx[s3[1]](q) == e
    tb = lambda k, h: table(h, [["$1$", s1[k]], ["$2$", "$(x,\\ y) \\to (x + a,\\ y + b)$"], ["$3$", s3[k]]])
    return P(f"$A{pt(*a)}$ цэгт хүснэгтийн гурван алхмыг дараалан хийхэд {pp(*e)} цэг гарав. $(a,\\ b)$ хосыг олоорой.{tb(0, ['алхам', 'хөдөлгөөн'])}", f"The three steps of the table were done to the point $A{pt(*a)}$ one after another, and the result was {pp(*e)}. Find the pair $(a,\\ b)$.{tb(1, ['step', 'motion'])}",
             pp(*v), [w(pp(e[0] - p[0], e[1] - p[1]), "Гурав дахь алхмыг буцаагаагүй байна.", "Step $3$ was not undone.", "undo"), w(pp(-v[0], -v[1]), "Зөөлтийн чиглэл эсрэгээрээ байна.", "The translation points the wrong way.", "sign"),
                      w(pp(q[0] - a[0], q[1] - a[1]), "Эхний алхмыг хийгээгүй байна.", "Step $1$ was left out.", "order"), w(pp(e[0] - a[0], e[1] - a[1]), "Эхний ба гурав дахь алхмыг тооцоогүй байна.", "Steps $1$ and $3$ were left out.", "order")],
             (f"$1$ дүгээр алхмын дараа {pp(*p)}. Төгсгөлөөс нь буцвал $3$ дугаар алхмын өмнө {pp(*q)} байсан. $2$ дугаар алхам {pp(*p)} цэгийг {pp(*q)} цэгт аваачсан тул $(a,\\ b) = {pt(*v)}$.", f"After step $1$ the point is {pp(*p)}. Working back from the end, before step $3$ it was {pp(*q)}. Step $2$ took {pp(*p)} to {pp(*q)}, so $(a,\\ b) = {pt(*v)}$."),
             ("Урагшаа эхний алхмыг, хойшоо гурав дахь алхмыг хийгээрэй.", "Do step $1$ forwards and undo step $3$ from the end."), [f"Eq({p[0]} + ({v[0]}), {q[0]})", f"Eq({p[1]} + ({v[1]}), {q[1]})"])


@C.kind("figure", 2, [(4, 1, 10), (5, 2, 13), (6, 1, 20)])
def _(L, h, k):
    hole = lambda j: j * L - h if j % 2 == 0 else (j - 1) * L + h
    r = hole(k)
    x, i = h, 1  # unfold: reflect the last hole in the next fold
    while i < k:
        x, i = 2 * i * L - x, i + 1
    assert x == r and 2 * h != L
    pts = {"a": (0, 0), "b": (5 * L, 0), "c": (5 * L, 2.4), "e": (0, 2.4), "h": (h, 1.2), "t": (L / 2, -1.4), "u": (0, 3.2), "v": (h, 3.2), "hh": (h / 2, 3.9), "s": (0, -.5), "r": (L, -.5)}
    ob = [seg("a", "b"), seg("b", "c"), seg("c", "e"), seg("e", "a"), circle("h", .28, fill=True), note("t", L), note("hh", h), seg("u", "v"), seg("s", "r")]
    for j in range(1, 5):
        pts[f"p{j}"], pts[f"q{j}"] = (j * L, 0), (j * L, 2.4)
        ob.append(seg(f"p{j}", f"q{j}", dashed=True))
    return P(f"Урт цаасан туузыг ${L}$ см тутамд нэг урагш, нэг хойш нугалж давхарлав. Дараа нь бүх үеийг нэвт цоолоход хамгийн зүүн хэсгийн нүх туузны зүүн захаас ${h}$ см зайтай байв (зураг). Туузыг дэлгэхэд зүүн захаас ${k}$ дахь нүх зүүн захаас хэдэн см зайтай вэ?",
             f"A long paper strip is folded every ${L}$ cm like an accordion. A hole is then punched through all the layers. In the leftmost part it is ${h}$ cm from the left end of the strip (see the figure). The strip is opened out. How many cm from the left end is hole number ${k}$ from the left?",
             u(r, "см", "cm"), [*([w(u((k - 1) * L + h, "см", "cm"), f"Нүхийг зөвхөн зөөжээ. Тэгш дугаартай хэсэг бүрт нүх нугалаасын хувьд тэгш хэмтэй байрлана.", "The hole was only shifted. In every even part it is mirrored.", "slide")] if k % 2 == 0 else [w(u(k * L - h, "см", "cm"), "Сондгой дугаартай хэсэгт нүх анхныхаараа, зүүн нугалаасаас хэмжигдэнэ.", "In an odd part the hole lies as in the first part, measured from the fold on its left.", "slide")]),
                                w(u(r - L, "см", "cm"), f"Нэг хэсэг буюу ${L}$ см дутуу байна.", f"That is one part, ${L}$ cm, too short.", "off-one"), w(u(r + L, "см", "cm"), f"Нэг хэсэг буюу ${L}$ см илүү байна.", f"That is one part, ${L}$ cm, too long.", "off-one"), w(u(k * h, "см", "cm"), "Нүхнүүдийн хоорондох зай ижил биш.", "The holes are not equally spaced.", "spacing")],
             ((f"Нугалаас бүр тэгш хэмийн тэнхлэг. Тэгш дугаартай хэсэгт нүх баруун нугалаасаас ${h}$ см зайтай. Иймд ${k} \\cdot {L} - {h} = {r}$ см.", f"Every fold is a mirror line. In an even part the hole is ${h}$ cm from the fold on its right. So the distance is ${k} \\cdot {L} - {h} = {r}$ cm.") if k % 2 == 0 else
              (f"Нугалаас бүр тэгш хэмийн тэнхлэг. Сондгой дугаартай хэсэгт нүх зүүн нугалаасаас ${h}$ см зайтай. Түүний өмнө ${k - 1}$ хэсэг бий. Иймд ${k-1} \\cdot {L} + {h} = {r}$ см.", f"Every fold is a mirror line. In an odd part the hole is ${h}$ cm from the fold on its left, and ${k - 1}$ parts come before it. So the distance is ${k-1} \\cdot {L} + {h} = {r}$ cm.")),
             ("Хоёр, гурав дахь нүхийг олж, тэгш ба сондгой дугаарыг тусад нь хараарай.", "Find holes two and three, and look at even and odd numbers separately."), [f"Eq({r}, {k}*{L} - {h})" if k % 2 == 0 else f"Eq({r}, {k - 1}*{L} + {h})", f"Eq(Mod({r} + {h}, {2*L}), 0)" if k % 2 == 0 else f"Eq(Mod({r} - {h}, {2*L}), 0)"],
             fig=geo_fig(pts, ob, height=110))


@C.kind("multi-step", 2, [("x", 1, 4, 10), ("y", -2, 3, 1), ("x", 5, -1, 2)])
def _(ax, p, q, s):
    r = p - q + s
    assert all(2 * s - (2 * q - (2 * p - t)) == 2 * r - t for t in (-5, 0, 3))
    e = lambda v: f"${ax} = {rat(v)}$"
    t2, t3 = 2 * (q - p), 2 * (s - q + p)
    return P(f"Дүрсийг {e(p)}, дараа нь {e(q)}, дараа нь {e(s)} шулууны хувьд дараалан тэгш хэмтэй хувиргав. Энэ гурвыг нэг шулууны хувьд хийсэн тэгш хэмээр сольж болно. Тэр шулууны тэгшитгэлийг бичээрэй.",
             f"A figure is reflected across the line {e(p)}, then across {e(q)}, and then across {e(s)}. The three can be replaced by a reflection across a single line. Write the equation of that line.",
             e(r), [w(e(p + q + s), "Гурван тоог нэмжээ. Нэг цэгийг алхам алхмаар дагаарай.", "The three numbers were added. Follow one point step by step.", "sum"), w(e(s - q - p), "Эхний тэнхлэгийн тоог эсрэг тэмдэгтэй авчээ.", "The number of the first mirror has the wrong sign.", "sign"),
                    w(e(2 * r), f"Энэ нь ${ax} = 0$ дээрх цэгийн дүрс. Тэнхлэг нь цэг ба дүрсийн дунд байна.", f"That is where a point with ${ax} = 0$ lands. The mirror is halfway between the point and its image.", "halfway"), w(e(q - p + s), "Тэмдгүүдийг сольжээ. Нэг цэг дээр шалгаарай.", "The signs are mixed up. Test your line with one point.", "sign")],
             (f"${ax}$ координат нь $t$ байх цэгийг дагая: $t \\to {_m(2*p)}t \\to {_t(t2)} \\to {_m(t3)}t$. Энэ нь {e(r)} шулууны хувьд тэгш хэм, учир нь $2 \\cdot {_b(r)} = {t3}$.", f"Follow a point whose ${ax}$-coordinate is $t$: $t \\to {_m(2*p)}t \\to {_t(t2)} \\to {_m(t3)}t$. This is the reflection across {e(r)}, because $2 \\cdot {_b(r)} = {t3}$."),
             (f"${ax} = m$ шулууны хувьд тэгш хэм ${ax}$ координатыг $2m - {ax}$ болгоно.", f"A reflection across ${ax} = m$ turns the ${ax}$-coordinate into $2m - {ax}$."), [f"Eq(2*({s}) - (2*({q}) - (2*({p}) - {t})), 2*({r}) - {t})" for t in (0, 7)])


def _m(v):
    return f"{v} - "


def _t(v):
    return f"t {'-' if v < 0 else '+'} {abs(v)}"


@C.kind("figure", 2, [(4, 6), (6, 9), (8, 12)])
def _(a, b):
    g = gcd(a, b)
    r = Q(360, g)
    fits = lambda t: t * a % 360 == 0 and t * b % 360 == 0
    assert min(t for t in range(1, 361) if fits(t)) == r
    pts, ob = {"O": (0, 0)}, []
    for k, (m, R) in enumerate(((b, 3), (a, 1.9))):
        for i in range(m):
            pts[f"{'uv'[k]}{i}"] = ray((0, 0), 90 + 360 * i / m, R)
        ob.append(polygon(*[f"{'uv'[k]}{i}" for i in range(m)]))
    lc = a * b // g
    return P(f"Зурагт нэг төвтэй зөв ${a}$ өнцөгт ба зөв ${b}$ өнцөгтийг зуржээ. Хоёулаа яг дээр нь нэг оройтой. Энэ зургийг төвийг нь тойруулан хамгийн багадаа хэдэн градус эргүүлэхэд бүхэлдээ өөр дээрээ давхцах вэ?", f"The figure shows a regular polygon with ${a}$ sides and one with ${b}$ sides that have the same centre. Both have a vertex exactly at the top. What is the smallest angle, in degrees, through which the whole figure can be turned about the centre to fit onto itself?",
             d(r), [w(d(Q(360, lc)), f"${rat(Q(360, lc))}^\\circ$ эргүүлэхэд нэг ч олон өнцөгт байрандаа буухгүй.", f"After a turn of ${rat(Q(360, lc))}^\\circ$ neither polygon fits onto itself.", "lcm"), w(d(Q(360, b)), f"Энэ эргэлтэд зөвхөн ${b}$ өнцөгт өөр дээрээ буух ба ${a}$ өнцөгт буухгүй.", f"Only the polygon with ${b}$ sides fits then. The one with ${a}$ sides does not.", "one-only"),
                    w(d(Q(360, a)), f"Энэ эргэлтэд зөвхөн ${a}$ өнцөгт өөр дээрээ буух ба ${b}$ өнцөгт буухгүй.", f"Only the polygon with ${a}$ sides fits then. The one with ${b}$ sides does not.", "one-only")],
             (f"Нэг нь ${rat(Q(360, a))}^\\circ$-т, нөгөө нь ${rat(Q(360, b))}^\\circ$-т хуваагддаг өнцгөөр эргүүлэхэд өөр дээрээ бууна. Хоёуланд нь тохирох хамгийн бага өнцөг нь ${rat(r)}^\\circ$: ${rat(r)} = {rat(r*a/360)} \\cdot {rat(Q(360, a))} = {rat(r*b/360)} \\cdot {rat(Q(360, b))}$.", f"One fits onto itself after multiples of ${rat(Q(360, a))}^\\circ$ and the other after multiples of ${rat(Q(360, b))}^\\circ$. The first turn that suits both is ${rat(r)}^\\circ$: ${rat(r)} = {rat(r*a/360)} \\cdot {rat(Q(360, a))} = {rat(r*b/360)} \\cdot {rat(Q(360, b))}$."),
             ("Олон өнцөгт тус бүрийн хамгийн бага эргэлтийг олоод, хоёуланд нь тохирохыг хайгаарай.", "Find the smallest turn of each polygon, then look for a turn that suits both."), [f"Eq({S(r)}, ilcm({360 // a}, {360 // b}))"], fig=geo_fig(pts, ob, height=170))


FLIP = {0: 0, 1: 1, 6: 9, 8: 8, 9: 6}


@C.kind("modelling", 3, [3, 4, 5])
def _(k):
    same = sum(1 for t in range(10 ** (k - 1), 10 ** k) if all(int(c) in FLIP for c in str(t)) and "".join(str(FLIP[int(c)]) for c in reversed(str(t))) == str(t))
    h, odd = k // 2, k % 2
    r = 4 * 5 ** (h - 1) * (3 if odd else 1)
    assert r == same
    wr = [w(n(r * 5 // 4), "$0$-ээр эхэлсэн бичлэгийг бас тоолжээ. Тоо $0$-ээр эхлэхгүй.", "Strings that begin with $0$ were counted too. A number does not begin with $0$.", "zero"), w(n(2 * 3 ** (h - 1) * (3 if odd else 1)), "$6$ ба $9$ цифрийг орхижээ. $6$ нэг захад, $9$ нөгөө захад байж болно.", "The digits $6$ and $9$ were left out. A $6$ at one end can pair with a $9$ at the other.", "pairs"),
          w(n(4 * 5 ** (k - 1)), "Энэ нь эдгээр таван цифрээр бичиж болох бүх тооны тоо. Эргүүлэхэд хэвээр үлддэгийг нь л тоолно.", "That counts every number written with these five digits, not only those that stay the same.", "all"), w(n(r * 2), "Цифр бүр сүүлээсээ тоолоход тохирох цифрээ тодорхойлдгийг анхаараарай.", "Remember that each digit fixes the matching digit from the other end.", "pairs")]
    mid = (f"Голын цифр өөрөө хэвээр үлдэх ёстой тул $0$, $1$, $8$ гэсэн $3$ боломжтой.", "The middle digit must stay itself, so it has $3$ choices: $0$, $1$, $8$.") if odd else ("Голын цифр байхгүй.", "There is no middle digit.")
    mul = " \\cdot ".join(["4"] + ["5"] * (h - 1) + (["3"] if odd else []))
    nm = {3: ("гурван", "three"), 4: ("дөрвөн", "four"), 5: ("таван", "five")}[k]
    return P(f"Карт дээр бичсэн тоог $180^\\circ$ эргүүлэхэд $0$, $1$, $8$ цифр хэвээр харагдана, $6$ нь $9$, $9$ нь $6$ болно, бусад цифр цифр болж уншигдахгүй. {nm[0].capitalize()} оронтой хэдэн тоо $180^\\circ$ эргүүлэхэд яг өөрөөрөө уншигдах вэ?",
             f"When a card with a number is turned through $180^\\circ$, the digits $0$, $1$, $8$ look the same, $6$ turns into $9$ and $9$ into $6$, and the other digits do not turn into digits. How many {nm[1]}-digit numbers read exactly the same after a turn of $180^\\circ$?",
             n(r), wr, (f"Эхний цифр нь $1$, $6$, $8$, $9$: $4$ боломж." + (f" Хоёр дахь цифр $5$ боломжтой." if h > 1 else "") + f" Сүүлийн талын цифр тэдгээрээс тодорхойлогдоно. {mid[0]} Нийт ${mul}{'' if '\\cdot' not in mul else f' = {r}'}$.", "The first digit is $1$, $6$, $8$ or $9$: $4$ choices." + (" The second digit has $5$ choices." if h > 1 else "") + f" These fix the digits at the other end. {mid[1]} In all ${mul}{'' if '\\cdot' not in mul else f' = {r}'}$."),
             ("Эхний цифрийг мэдвэл сүүлийн цифр юу болох вэ?", "Once you know the first digit, what must the last digit be?"), [f"Eq({mul.replace(' \\cdot ', '*')}, {same})"])


ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))
CL = [(1, "Хоёр тэгш хэмийг дараалан хийхэд параллель зөөлт гарна.", "Two reflections done one after the other give a translation.",
       "Тэнхлэгүүд параллель бол зөөлт, огтлолцвол эргүүлэлт гарна.", "Parallel mirrors give a translation, but crossing mirrors give a rotation.", "Тэнхлэгүүд огтлолцож байвал яах вэ?", "What if the mirrors cross?"),
      (2, "Гурван тэгш хэмийг дараалан хийсэн үр дүнг нэг эргүүлэлтээр сольж болно.", "Three reflections done one after another can be replaced by one rotation.",
       "Гурван тэгш хэм чиглэлийг гурван удаа эргүүлж, эсрэгээр нь үлдээнэ. Эргүүлэлт чиглэлийг хадгална.", "Three reflections reverse the orientation three times, so it ends up reversed. A rotation keeps the orientation.", "Оройнуудын тойрох чиглэл юу болохыг ажиглаарай.", "Watch the direction in which the corners go round."),
      (0, "Дүрс хоёр перпендикуляр шулуун тус бүрийн хувьд тэгш хэмтэй бол огтлолцлыг нь тойруулан $180^\\circ$ эргүүлэхэд ч өөр дээрээ буудаг.", "If a figure is symmetric about each of two perpendicular lines, it also fits onto itself after a turn of $180^\\circ$ about their crossing point.",
       "Хоёр тэгш хэмийг дараалан хийхэд дүрс байрандаа үлдэнэ. Хоёр перпендикуляр тэнхлэгийн хувьд дараалсан тэгш хэм нь $2 \\cdot 90^\\circ = 180^\\circ$ эргүүлэлт.", "Doing the two reflections one after the other leaves the figure in place. Reflections across two perpendicular lines make a turn of $2 \\cdot 90^\\circ = 180^\\circ$.", "Хоёр тэгш хэмийг дараалан хийвэл ямар ганц хөдөлгөөн гарах вэ?", "What single motion do the two reflections make together?")]


_or = ("Гурван тэгш хэм оройнуудын тойрох чиглэлийг эсрэгээр болгоно. Эргүүлэлт ингэдэг үү?", "Three reflections reverse the direction in which the corners go round. Does a rotation do that?")
CF = [{0: ("Тэнхлэгүүд огтлолцож байвал эргүүлэлт гарна.", "If the mirrors cross, the result is a rotation."), 2: ("Тэнхлэгүүд параллель байвал параллель зөөлт гарна.", "If the mirrors are parallel, the result is a translation.")}, {0: _or, 1: _or},
      {k: ("Хоёр тэгш хэмийг дараалан хийхэд яг ийм эргүүлэлт гарна. Тэнхлэгүүд нь үргэлж перпендикуляр.", "The two reflections one after the other always make exactly this turn, because the mirrors are perpendicular.") for k in (1, 2)}]


@C.kind("explain", 2, [0, 1, 2])
def _(i):
    r, mn, en, ym, ye, hm, he = CL[i]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурвын нэгээр хариулаарай.", f"“{en}” How often is this true? Answer with one of these three: always, sometimes, never.",
             ASN[r], [w(ASN[k], *CF[i][k], "example") for k in range(3) if k != r] + [w(("энэ мэдээллээр шийдэж болохгүй", "cannot be decided"), "Гурван үгийн нэгээр хариулна. Тохиолдлуудыг нэг бүрчлэн шалгаарай.", "Answer with one of the three words. Go through the possible cases.", "example")], (ym, ye), (hm, he), None)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэнцүү байдал ба хөдөлгөөн", "Congruence and motions"),
         ("Нэг дүрсийг нөгөө дээр нь яг буулгадаг хөдөлгөөн (хатуу биеийн хөдөлгөөн) байвал хоёр дүрс тэнцүү.", "Two figures are congruent when some rigid motion carries one exactly onto the other."),
         ("Тэнцүү байдлыг хөдөлгөөнөөр тайлбарлаж, харгалзах хэсэг ба шинжийг зөв ашиглах.", "Explain congruence by motions and use corresponding parts and the tests correctly."),
         ("Тэнцүүгийн шинж: ТТТ, ТӨТ, ӨТӨ. ТТӨ ба ӨӨӨ хангалтгүй.", "Congruence tests: SSS, SAS, ASA. SSA and AAA are not enough."))


@D.kind("reverse", 1, [((14, 15, 13), 84, "QRP", "P"), ((17, 10, 21), 84, "RPQ", "P"), ((17, 28, 25), 210, "QPR", "Q")])
def _(sd, ar, to, wh):
    # sd = AB, BC, CA; the motion takes A, B, C to the letters of `to`
    op = {"A": ("BC", sd[1]), "B": ("CA", sd[2]), "C": ("AB", sd[0])}
    p2 = sum(sd)
    assert p2 * (p2 - 2 * sd[0]) * (p2 - 2 * sd[1]) * (p2 - 2 * sd[2]) == 16 * ar * ar and sorted(to) == ["P", "Q", "R"]
    src = "ABC"[to.index(wh)]
    bad = {"P": "A", "Q": "B", "R": "C"}[wh]  # reads the letters in alphabetical order
    b, wb = op[src][1], op[bad][1]
    third = op[({"A", "B", "C"} - {src, bad}).pop()][1]
    img = {k: to["ABC".index(k)] for k in "ABC"}
    base = "".join(img[k] for k in op[src][0])
    r = Q(2 * ar, b)
    assert r.q == 1 and b != wb
    return P(f"Хөдөлгөөн $ABC$ гурвалжныг $PQR$ гурвалжин дээр яг буулгана: $A$ нь ${to[0]}$-д, $B$ нь ${to[1]}$-д, $C$ нь ${to[2]}$-д очно. $AB = {sd[0]}$ см, $BC = {sd[1]}$ см, $CA = {sd[2]}$ см, $ABC$ гурвалжны талбай ${ar}$ см². $PQR$ гурвалжны ${wh}$ оройгоос буулгасан өндөр хэдэн см вэ?",
             f"A rigid motion carries triangle $ABC$ exactly onto triangle $PQR$: it takes $A$ to ${to[0]}$, $B$ to ${to[1]}$ and $C$ to ${to[2]}$. $AB = {sd[0]}$ cm, $BC = {sd[1]}$ cm, $CA = {sd[2]}$ cm, and triangle $ABC$ has area ${ar}$ cm². How many cm long is the height of triangle $PQR$ from the vertex ${wh}$?",
             u(rat(r), "см", "cm"), [w(u(dec(Q(2 * ar, wb)), "см", "cm"), f"${wh}$ оройг ${bad}$ оройн дүр гэж үзжээ. Аль орой ${wh}$-д очсоныг дахин хараарай.", f"The vertex ${wh}$ was taken for the image of ${bad}$. Look again which vertex goes to ${wh}$.", "corresponding"),
                                     w(u(dec(r / 2), "см", "cm"), "Талбай нь суурь ба өндрийн үржвэрийн хагас. Талбайг $2$ дахин өсгөөгүй байна.", "The area is half of base times height. The area was not doubled.", "half"),
                                     w(u(rat(b), "см", "cm"), f"Энэ нь ${base}$ талын урт. Түүн дээр буусан өндрийг олоорой.", f"That is the length of the side ${base}$. Find the height that falls on it.", "halfway")],
             (f"${wh}$ нь ${src}$ оройн дүр тул эсрэг талын ${base}$ нь ${op[src][0]}$ талын дүр. Хөдөлгөөн урт ба талбайг хадгална: ${base} = {b}$ см, $PQR$ гурвалжны талбай ${ar}$ см². Өндөр нь $2 \\cdot {ar} \\div {b} = {rat(r)}$ см.",
              f"${wh}$ is the image of ${src}$, so the opposite side ${base}$ is the image of ${op[src][0]}$. The motion keeps lengths and areas: ${base} = {b}$ cm and triangle $PQR$ has area ${ar}$ cm². The height is $2 \\cdot {ar} \\div {b} = {rat(r)}$ cm."),
             (f"Аль орой ${wh}$-д очсон бэ? Түүний эсрэг талын уртыг хараарай.", f"Which vertex goes to ${wh}$? Look at the length of the side opposite it."),
             [f"Eq(Rational({b}*{rat(r)}, 2), {ar})", f"Eq(16*{ar}**2, {p2}*({p2} - 2*{sd[0]})*({p2} - 2*{sd[1]})*({p2} - 2*{sd[2]}))"])


@D.kind("figure", 2, [((-5, 1), (-1, 1), (-4, 4), (3, -5), (3, -1), 2), ((-5, -2), (-1, -2), (-4, -5), (5, 2), (1, 2), 3), ((-4, -1), (-4, 3), (-2, 0), (1, -2), (5, -2), 4)])
def _(a, b, c, a1, b1, m):
    L = hypot(b[0] - a[0], b[1] - a[1])
    e, f = ((b[0] - a[0]) / L, (b[1] - a[1]) / L), ((b1[0] - a1[0]) / L, (b1[1] - a1[1]) / L)
    al, le = (c[0] - a[0]) * e[0] + (c[1] - a[1]) * e[1], turn(a, b, c) / L
    put = lambda s, t: (round(a1[0] + s * f[0] - t * f[1]), round(a1[1] + s * f[1] + t * f[0]))
    sgn = -1 if m % 2 else 1
    r, o = put(al, sgn * le), put(al, -sgn * le)
    dd = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    assert dd(a1, b1) == dd(a, b) and dd(r, a1) == dd(c, a) and dd(r, b1) == dd(c, b) and (turn(a, b, c) * turn(a1, b1, r) > 0) == (m % 2 == 0)
    nm = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four")}[m]
    keep = m % 2 == 0
    tr, en_tr = {2: ("нэг параллель зөөлт, хоёр тэгш хэм, нэг эргүүлэлт", "one translation, two reflections and one rotation"), 3: ("нэг эргүүлэлт, гурван тэгш хэм", "one rotation and three reflections"), 4: ("дөрвөн тэгш хэм, нэг параллель зөөлт", "four reflections and one translation")}[m]
    return P(f"$ABC$ гурвалжинд {tr} дараалан хийхэд $A'B'C'$ гурвалжин гарав. Зурагт $ABC$ гурвалжин ба $A'B'$ талыг өгөв. $C'$ цэгийн координатыг олоорой.", f"Triangle $ABC$ went through {en_tr}, one after another, and became triangle $A'B'C'$. The figure shows triangle $ABC$ and the side $A'B'$. Find the coordinates of $C'$.",
             pp(*r), [w(pp(*o), "Уртууд таарч байгаа ч оройнуудын тойрох чиглэл таарахгүй. Тэгш хэмийн тоог тоолоорой.", "The lengths fit, but the corners go round the wrong way. Count the reflections.", "orientation"),
                      w(pp(*put(L - al, sgn * le)), "$C'$ нь $A'$ ба $B'$-ийн алинд ойр байхыг шалгаарай.", "Check whether $C'$ is nearer to $A'$ or to $B'$.", "wrong-end"), w(pp(*put(L - al, -sgn * le)), "Зай ч, чиглэл ч таарахгүй байна.", "Neither the distances nor the direction fits.", "wrong-end")],
             (f"Уртыг хадгалах хоёр байрлал бий: {pp(*r)} ба {pp(*o)}. Тэгш хэмийн тоо {'тэгш тул оройнуудын тойрох чиглэл хэвээр үлдэнэ' if keep else 'сондгой тул оройнуудын тойрох чиглэл эсрэгээрээ болно'}. Иймд $C'{pt(*r)}$.", f"Two positions keep the lengths: {pp(*r)} and {pp(*o)}. The number of reflections is {'even, so the corners go round the same way as before' if keep else 'odd, so the corners go round the opposite way'}. So $C'{pt(*r)}$."),
             ("$A'B'$-ийн хоёр талд $C'$ байж болно. Тэгш хэмийн тоо тэгш үү, сондгой юу?", "There are two places for $C'$, one on each side of $A'B'$. Is the number of reflections even or odd?"),
             [f"Eq({dd(r, a1)}, {dd(c, a)})", f"Eq({dd(r, b1)}, {dd(c, b)})", f"{turn(a, b, c)}*({turn(a1, b1, r)}) {'>' if keep else '<'} 0"], fig=plane(paths=[loop(a, b, c), [a1, b1]], points=[(*a, "A"), (*b, "B"), (*c, "C"), (*a1, "A'"), (*b1, "B'")]))


@D.kind("figure", 2, [((-4, 1), (-1, 1), (-4, 3), 1), ((-5, -1), (-2, -1), (-5, -5), 3), ((-5, 1), (-2, 1), (-4, 5), 2)])
def _(a, b, c, r):
    mv = {1: lambda p: (p[1] - 1, p[0] + 1), 2: lambda p: (-p[1] + 6, p[0]), 3: lambda p: (p[0] + 7, -p[1])}[r]
    t = [mv(p) for p in (a, b, c)]
    T = [a, b, c]
    det = turn(*T) * turn(*t)
    mids = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(T, t)]
    vs = [(q[0] - p[0], q[1] - p[1]) for p, q in zip(T, t)]
    par = all(vs[0][0] * v[1] == vs[0][1] * v[0] for v in vs)
    on = par and all((m[0] - mids[0][0]) * vs[0][0] + (m[1] - mids[0][1]) * vs[0][1] == 0 for m in mids)
    need = 0 if T == t else (1 if on else 3) if det < 0 else 2
    assert need == r and all((T[i][0] - T[j][0]) ** 2 + (T[i][1] - T[j][1]) ** 2 == (t[i][0] - t[j][0]) ** 2 + (t[i][1] - t[j][1]) ** 2 for i in range(3) for j in range(3))
    ex = {1: ("Оройнуудын тойрох чиглэл эсрэгээрээ болсон тул тоо нь сондгой. $AA'$, $BB'$, $CC'$ хэрчмүүдийн дундаж цэг $y = x + 1$ шулуун дээр байна, энэ шулууны хувьд нэг тэгш хэм хангалттай. Хариу $1$.", "The corners go round the opposite way, so the number is odd. The midpoints of $AA'$, $BB'$ and $CC'$ lie on the line $y = x + 1$, and one reflection across it is enough. The answer is $1$."),
          2: ("Оройнуудын тойрох чиглэл хэвээр тул тоо нь тэгш. Гурвалжин хөдөлсөн тул $0$ биш. Энэ бол эргүүлэлт, түүнийг огтлолцох хоёр шулууны хувьд тэгш хэмээр сольж болно. Хариу $2$.", "The corners go round the same way, so the number is even. The triangle has moved, so it is not $0$. This is a rotation, and two reflections across crossing lines can replace it. The answer is $2$."),
          3: ("Оройнуудын тойрох чиглэл эсрэгээрээ болсон тул тоо нь сондгой. $AA'$ ба $CC'$ хэрчим параллель биш тул нэг тэнхлэг хүрэлцэхгүй. Нэг тэгш хэм ба нэг зөөлт болно, зөөлт нь хоёр тэгш хэм. Хариу $3$.", "The corners go round the opposite way, so the number is odd. The segments $AA'$ and $CC'$ are not parallel, so one mirror is not enough. One reflection and one translation do it, and a translation is two reflections. The answer is $3$.")}[r]
    fb = {0: ("Гурвалжин байраа сольсон байна.", "The triangle has moved."), 1: ("Нэг тэгш хэм хангалттай юу? $A$, $B$, $C$ гурвыг бүгдийг нь шалгаарай.", "Is one reflection enough? Check all three of $A$, $B$ and $C$."), 2: ("Хоёр тэгш хэм оройнуудын тойрох чиглэлийг хэвээр үлдээнэ. Энд тийм үү?", "Two reflections keep the direction in which the corners go round. Is that so here?"),
          3: ("Гурван тэгш хэм оройнуудын тойрох чиглэлийг эсрэгээр эргүүлнэ. Энд тийм үү?", "Three reflections reverse the direction in which the corners go round. Is that so here?") if r == 2 else ("Үүнээс цөөн тэгш хэмээр болно.", "Fewer reflections are enough."), 4: ("Хавтгайд гурваас олон тэгш хэм хэзээ ч хэрэггүй.", "In the plane more than three reflections are never needed.")}
    return P("Зурагт $ABC$ гурвалжин ба түүнтэй тэнцүү $A'B'C'$ гурвалжныг өгөв. Зөвхөн тэгш хэм ашиглаж, хамгийн цөөндөө хэдэн тэгш хэмээр $A$-г $A'$, $B$-г $B'$, $C$-г $C'$ дээр буулгаж болох вэ?", "The figure shows triangle $ABC$ and the congruent triangle $A'B'C'$. Only reflections may be used. What is the least number of reflections that takes $A$ to $A'$, $B$ to $B'$ and $C$ to $C'$?",
             n(r), [w(n(k), *fb[k], "orientation") for k in (1, 2, 3, 4, 0) if k != r], ex, ("Эхлээд $A$, $B$, $C$ ба $A'$, $B'$, $C'$ аль зүг рүү тойрч байгааг харьцуулаарай.", "First compare the directions in which $A$, $B$, $C$ and $A'$, $B'$, $C'$ go round."),
             [f"{turn(*T)}*({turn(*t)}) {'>' if r == 2 else '<'} 0", *([f"Eq({p[0] + 1}, {q[1]})" for p, q in zip(T, t)] if r == 1 else [f"Ne({vs[0][0]}*({vs[2][1]}), {vs[0][1]}*({vs[2][0]}))"])],
             fig=plane(paths=[loop(*T), loop(*t)], blue=[1], points=[(*p, k) for p, k in zip(T + t, ("A", "B", "C", "A'", "B'", "C'"))]))


SH = {"sq": (("квадрат", "square"), 4, 8), "tri": (("адил талт гурвалжин", "equilateral triangle"), 3, 6), "rect": (("квадрат биш тэгш өнцөгт", "rectangle that is not a square"), 2, 4)}


@D.kind("figure", 3, ["sq", "tri", "rect"])
def _(k):
    nm, tn, r = SH[k]
    base = {"sq": [(-1, -1), (1, -1), (1, 1), (-1, 1)], "tri": [ray((0, 0), 90 + 120 * i, 1.35) for i in range(3)], "rect": [(-1.5, -.8), (1.5, -.8), (1.5, .8), (-1.5, .8)]}[k]
    m = len(base)
    cnt = 0  # corner orders that keep all distances
    from itertools import permutations
    dd = lambda p, q: round((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2, 6)
    for pm in permutations(range(m)):
        cnt += all(dd(base[i], base[j]) == dd(base[pm[i]], base[pm[j]]) for i in range(m) for j in range(m))
    assert cnt == r
    pts, ob = {"g": (0, -2.1), "h": (5, -2.1)}, [note("g", "K"), note("h", "L")]
    for s, (dx, t) in enumerate(((0, 0), (5, 25))):
        for i, p in enumerate(base):
            q = rot(p, t)
            pts[f"{'uv'[s]}{i}"] = (q[0] + dx, q[1])
        ob.append(polygon(*[f"{'uv'[s]}{i}" for i in range(m)]))
    pair = {"sq": ("Нэг оройг $4$ орой дээр буулгаж болно. Дараа нь хөрш орой $2$ байрлалтай", "One corner can land on any of $4$ corners, and then the neighbouring corner has $2$ places", 4), "tri": ("Нэг оройг $3$ орой дээр буулгаж болно. Дараа нь хөрш орой $2$ байрлалтай", "One corner can land on any of $3$ corners, and then the next corner has $2$ places", 3),
            "rect": ("Нэг оройг $4$ орой дээр буулгаж болно. Дараа нь урт талын нөгөө орой $1$ байрлалтай", "One corner can land on any of $4$ corners, and then the other end of its long side has $1$ place", 4)}[k]
    return P(f"Зурагт $K$ ба $L$ хоёр тэнцүү дүрс байна. Аль аль нь {nm[0]}. $K$-г $L$ дээр яг буулгадаг хэдэн өөр хөдөлгөөн бий вэ? Тэгш хэм орсон хөдөлгөөнийг бас тоолно. Цэг бүрийг ижил газарт аваачдаг хоёрыг нэг гэж үзнэ.",
             f"The figure shows two congruent shapes $K$ and $L$. Each is {'an' if k == 'tri' else 'a'} {nm[1]}. How many different rigid motions carry $K$ exactly onto $L$? Motions with a reflection count too. Two motions that send every point to the same place are counted as one.",
             n(r), [w(n(tn), "Чиглэлийг хадгалдаг хөдөлгөөнийг л тоолжээ. Тэгш хэм орсныг нь нэмээрэй.", "Only the motions that keep the orientation were counted. Add those with a reflection.", "orientation"), w(n(1), "Нэг орой хэд хэдэн өөр орой дээр бууж болно.", "One corner can land on several different corners.", "one-only"),
                    w(n(m * (m - 1)), "Хөрш орой хөрш орой дээр л, зай нь хадгалагдахаар буух ёстой.", "The distances between corners must be kept, so not every pair of places is allowed.", "distance") if m * (m - 1) != r else w(n(3 + 1), "Гурван орой тус бүр дээр хоёр арга бий.", "There are two ways for each of the three corners.", "arith"), w(n(2 * r), "Зарим хөдөлгөөнийг хоёр удаа тоолжээ.", "Some motions were counted twice.", "double")],
             (f"{pair[0]}. Хоёр хөрш орой тогтвол бусад нь тодорхойлогдоно. Нийт ${pair[2]} \\cdot {r // pair[2]} = {r}$.", f"{pair[1]}. Once two neighbouring corners are fixed, the rest is decided. In all ${pair[2]} \\cdot {r // pair[2]} = {r}$."),
             ("$K$-гийн нэг орой хаана бууж болохыг, дараа нь хөрш орой нь хаана буухыг тоолоорой.", "Count where one corner of $K$ can land, and then where the next corner can land."), [f"Eq({pair[2]}*{r // pair[2]}, {cnt})"], fig=geo_fig(pts, ob, height=130))


CG = {  # condition: does it force congruence?
    "sq-area": (1, "Талбай нь тэнцүү хоёр квадрат", "Two squares with equal areas"), "circ": (1, "Тойргийн урт нь тэнцүү хоёр дугуй", "Two circles with equal circumferences"), "rect-pa": (1, "Талбай нь ч, периметр нь ч тэнцүү хоёр тэгш өнцөгт", "Two rectangles with equal areas and also equal perimeters"),
    "iso-hyp": (1, "Гипотенуз нь тэнцүү хоёр адил хажуут тэгш өнцөгт гурвалжин", "Two isosceles right triangles with equal hypotenuses"), "sq-dia": (1, "Диагональ нь тэнцүү хоёр квадрат", "Two squares with equal diagonals"),
    "rect-a": (0, "Талбай нь тэнцүү хоёр тэгш өнцөгт", "Two rectangles with equal areas"), "rhomb": (0, "Периметр нь тэнцүү хоёр ромб", "Two rhombuses with equal perimeters"), "aaa": (0, "Гурван өнцөг нь харгалзан тэнцүү хоёр гурвалжин", "Two triangles whose three angles are equal in pairs"),
    "iso-per": (0, "Периметр нь тэнцүү хоёр адил хажуут гурвалжин", "Two isosceles triangles with equal perimeters"), "hyp": (0, "Гипотенуз нь тэнцүү хоёр тэгш өнцөгт гурвалжин", "Two right triangles with equal hypotenuses"), "par": (0, "Хоёр хөрш тал нь харгалзан тэнцүү хоёр параллелограмм", "Two parallelograms whose two neighbouring sides are equal in pairs")}


@D.kind("recall", 2, [(("sq-area", "rect-a", "circ", "rhomb", "aaa"),), (("hyp", "rect-pa", "par", "sq-dia", "iso-hyp"),), (("rhomb", "iso-per", "rect-pa", "aaa", "hyp"),)])
def _(ks):
    good = [i + 1 for i, k in enumerate(ks) if CG[k][0]]
    r = len(good)
    L = ", ".join(f"${i}$" for i in good)
    tb = lambda k, h: table(h, [[f"${i + 1}$", CG[c][k + 1]] for i, c in enumerate(ks)])
    return P(f"Хүснэгтийн мөр бүр хоёр дүрсийг тодорхойлно. Хэдэн мөрөнд хоёр дүрс заавал тэнцүү (хооронд нь яг давхцуулж болдог) байх вэ?{tb(0, ['№', 'хоёр дүрс'])}", f"Every row of the table describes two figures. In how many rows must the two figures be congruent, that is, fit exactly onto each other?{tb(1, ['No.', 'the two figures'])}",
             n(r), [w(n(k), *(("Зарим мөрөнд нөхцөлийг хангах хоёр өөр дүрс зурж болно. Мөр бүрийг туршаарай.", "In some of these rows two different figures fit the description. Try to draw them.") if k > r else ("Өгсөн хэмжээ дүрсийг бүрэн тодорхойлдог мөр үүнээс олон.", "There are more rows where the given size fixes the figure completely.")), "example") for k in (r + 1, r - 1, 5, 4) if k != r and k >= 0],
             (f"Заавал тэнцүү байх нь {L}: өгсөн хэмжээ дүрсийг бүрэн тодорхойлно. Бусад мөрөнд өнцөг, хэлбэр эсвэл хэмжээ нь өөр байж болно.", f"The figures must be congruent in {L}: what is given fixes the figure completely. In the other rows an angle, the shape or the size can still change."),
             ("Өгсөн хэмжээнээс дүрсийн бүх тал ба өнцгийг олж болох уу?", "Can you find all the sides and angles of the figure from the given size?"), None)


@D.kind("multi-step", 3, [(3, 4, 5, 9, 1), (6, 8, 10, 16, 2), (5, 12, 13, 18, 2)])
def _(p, q, r5, top, st):
    b = p + q
    assert p * p + q * q == r5 * r5 and [c for c in range(1, 60) if c * c + (b - c) ** 2 == r5 * r5] == [p, q]
    r = Q(b * (q - p), 2)
    f = lambda v: f"${dec(v)}$"
    return P(f"$A(0,\\ 0)$, $B({b},\\ 0)$ цэг өгөв. $C$ цэг зурагт өгсөн $y = x$ шулуун дээр $x$ тэнхлэгийн дээд талд оршино, $BC = {r5}$. Ийм $ABC$ гурвалжин хоёр бий: $AB$, $BC$ тал ба $A$ өнцөг нь ижил ч гурвалжнууд тэнцүү биш. Талбай нь хэдэн квадрат нэгжээр зөрөх вэ?",
             f"The points are $A(0,\\ 0)$ and $B({b},\\ 0)$. The point $C$ lies on the line $y = x$ in the figure, above the $x$-axis, and $BC = {r5}$. There are two such triangles $ABC$: the sides $AB$, $BC$ and the angle at $A$ are the same, yet the triangles are not congruent. By how many square units do their areas differ?",
             f(r), [w(f(2 * r), "Гурвалжны талбайд $2$-т хуваана.", "Divide by $2$ for the area of a triangle.", "half"), w(f(q - p), "Энэ нь хоёр өндрийн ялгавар.", "That is the difference of the two heights.", "halfway"), w(f(Q(b * p, 2)), "Энэ нь жижиг гурвалжны талбай.", "That is the area of the smaller triangle.", "halfway"), w(f(Q(b * q, 2)), "Энэ нь том гурвалжны талбай.", "That is the area of the larger triangle.", "halfway")],
             (f"$C(c,\\ c)$ гэвэл $C$-ээс $AB$-д буулгасан перпендикуляр $c$ ба ${b} - c$ катеттай, ${r5}$ гипотенузтай тэгш өнцөгт гурвалжин үүсгэнэ. Нийлбэр нь ${b}$ байх катетууд ${p}$ ба ${q}$. Иймд өндөр нь $c = {p}$ эсвэл $c = {q}$. Ялгавар нь ${b} \\cdot ({q} - {p}) \\div 2 = {dec(r)}$.",
              f"Let $C(c,\\ c)$. The perpendicular from $C$ to $AB$ makes a right triangle with legs $c$ and ${b} - c$ and hypotenuse ${r5}$. The legs with sum ${b}$ are ${p}$ and ${q}$. So the height is $c = {p}$ or $c = {q}$. The difference is ${b} \\cdot ({q} - {p}) \\div 2 = {dec(r)}$."),
             (f"$C$-ээс $AB$-д перпендикуляр буулгаарай. Гипотенуз нь ${r5}$ байх бүхэл катетуудыг туршаарай.", f"Drop a perpendicular from $C$ to $AB$. Try whole-number legs with hypotenuse ${r5}$."),
             [f"Eq(({b} - {p})**2 + {p}**2, {r5}**2)", f"Eq(({b} - {q})**2 + {q}**2, {r5}**2)", f"Eq(Rational({b}*{q}, 2) - Rational({b}*{p}, 2), {S(r)})"], fig=plane(x=(0, top), y=(0, top), xStep=st, yStep=st, paths=[[(0, 0), (top, top)]], points=[(0, 0, "A"), (b, 0, "B")]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Циркуль ба шугамын байгуулалт", "Compass and straightedge"),
         ("Циркуль тэнцүү зайг, шугам хоёр цэгийг дайрсан шулууныг өгнө. Хуваарь, өнцөг хэмжигч хэрэглэхгүй.", "The compass gives equal distances and the straightedge gives lines through two points. No ruler marks and no protractor."),
         ("Байгуулалт яагаад зөв болохыг тэнцүү зай ба тэнцүү гурвалжнаар тайлбарлаж ашиглах.", "Explain and use a construction through equal distances and congruent triangles."),
         ("$PA = PB$ бол $P$ нь $AB$ хэрчмийн перпендикуляр биссектрис дээр оршино. Урвуу нь ч үнэн.", "If $PA = PB$, then $P$ lies on the perpendicular bisector of $AB$, and the other way round."))


@E.kind("figure", 1, [((-2, 5), (6, 5), 2, -1), ((5, -1), (5, 5), -1, -1), ((-5, -2), (3, -2), -2, 3)])
def _(a, b, m, c):
    hor = a[1] == b[1]
    if hor:
        x = Q(a[0] + b[0], 2)
        r = (x, m * x + c)
    else:
        y = Q(a[1] + b[1], 2)
        r = ((y - c) / Q(m), y)
    assert all(v.q == 1 for v in map(Q, r)) and (r[0] - a[0]) ** 2 + (r[1] - a[1]) ** 2 == (r[0] - b[0]) ** 2 + (r[1] - b[1]) ** 2
    k = Q(a[0] + b[0], 2), Q(a[1] + b[1], 2)
    line = f"x = {rat(k[0])}" if hor else f"y = {rat(k[1])}"
    return P("Зурагт $A$, $B$ хоёр суурин ба шулуун зам өгөгдөв. Хоёр суурингаас ижил зайд, зам дээр цамхаг барина. Цамхаг барих цэгийн координатыг бичээрэй.", "The figure shows two villages $A$ and $B$ and a straight road. A mast will stand on the road, equally far from both villages. Write the coordinates of the point where it will stand.",
             pp(*r), [w(pp(*k), "Энэ нь $AB$-ийн дундаж цэг, гэхдээ зам дээр биш.", "That is the midpoint of $AB$, but it is not on the road.", "midpoint"), w(pp(r[1], r[0]), "Хоёр координатын байрыг сольжээ.", "The two coordinates are swapped.", "swap"),
                      w(pp(0, c), "Энэ цэг зам дээр боловч $A$, $B$-ээс ижил зайд биш.", "That point is on the road but not equally far from $A$ and $B$.", "distance"), w(pp(-r[0], r[1]), "Координатын тэмдгийг шалгаарай.", "Check the sign of the coordinate.", "sign"), w(pp(r[0], -r[1]), "Координатын тэмдгийг шалгаарай.", "Check the sign of the coordinate.", "sign")],
             (f"$A$, $B$-ээс ижил зайтай цэгүүд $AB$-ийн перпендикуляр биссектрис дээр оршино. Энэ нь ${line}$ шулуун. Зурагт энэ шулуун замыг {pp(*r)} цэгт огтолно.", f"The points equally far from $A$ and $B$ lie on the perpendicular bisector of $AB$. It is the line ${line}$. In the figure it meets the road at {pp(*r)}."),
             ("$A$ ба $B$-ээс ижил зайтай бүх цэг ямар шулуун дээр орших вэ?", "On what line do all the points equally far from $A$ and $B$ lie?"), [f"Eq(({r[0]} - ({a[0]}))**2 + ({r[1]} - ({a[1]}))**2, ({r[0]} - ({b[0]}))**2 + ({r[1]} - ({b[1]}))**2)", f"Eq({m}*({r[0]}) + ({c}), {r[1]})"], fig=plane(lines=[(m, c)], points=[(*a, "A"), (*b, "B")]))


@E.kind("figure", 2, [(16, 10, 12), (24, 13, 10), (12, 10, 16)])
def _(ab, r, pq):
    assert (ab / 2) ** 2 + (pq / 2) ** 2 == r * r
    pts = {"A": (0, 0), "B": (ab, 0), "P": (ab / 2, pq / 2), "Q": (ab / 2, -pq / 2)}
    t = degrees(atan2(pq / 2, ab / 2))
    ob = [seg("A", "B"), arc("A", r, t - 14, t + 14), arc("A", r, -t - 14, -t + 14), arc("B", r, 180 - t - 14, 180 - t + 14), arc("B", r, 180 + t - 14, 180 + t + 14), seg("P", "Q", dashed=True)]
    return P(f"$AB = {ab}$ см хэрчмийн перпендикуляр биссектрисыг байгуулахын тулд $A$ ба $B$-ээс циркулийн ${r}$ см радиусаар нумууд татав. Нумууд $P$ ба $Q$ цэгт огтлолцов (зураг). $PQ$ хэдэн см вэ?", f"To construct the perpendicular bisector of the segment $AB = {ab}$ cm, arcs with compass opening ${r}$ cm were drawn from $A$ and from $B$. They meet at $P$ and $Q$, as in the figure. How many cm is $PQ$?",
             u(pq, "см", "cm"), [w(u(pq // 2, "см", "cm"), "Энэ нь $P$-ээс $AB$ хүртэлх зай. $Q$ нөгөө талд нь ижил зайд байна.", "That is the distance from $P$ to $AB$. $Q$ is just as far on the other side.", "half"), w(u(r, "см", "cm"), "Энэ нь циркулийн радиус, өөрөөр хэлбэл $PA$.", "That is the compass opening, which is $PA$.", "radius"), w(u(2 * r, "см", "cm"), "Радиусыг хоёр дахин авчээ. $P$, $A$, $Q$ нэг шулуун дээр биш.", "That is twice the opening. $P$, $A$, $Q$ are not on one line.", "radius"), w(u(ab, "см", "cm"), "Энэ нь $AB$-ийн урт.", "That is the length of $AB$.", "halfway")],
             (f"$PQ$ нь $AB$-г дундаж $M$ цэгт нь тэгш өнцгөөр огтолно, $AM = {ab // 2}$. $PAM$ гурвалжинд $PM^2 = {r}^2 - {ab // 2}^2 = {(pq // 2) ** 2}$, $PM = {pq // 2}$. Иймд $PQ = 2 \\cdot {pq // 2} = {pq}$ см.", f"$PQ$ cuts $AB$ at its midpoint $M$ at a right angle, and $AM = {ab // 2}$. In triangle $PAM$, $PM^2 = {r}^2 - {ab // 2}^2 = {(pq // 2) ** 2}$, so $PM = {pq // 2}$. Then $PQ = 2 \\cdot {pq // 2} = {pq}$ cm."),
             ("$AB$-ийн дундаж цэгийг $M$ гээд $PAM$ тэгш өнцөгт гурвалжныг хараарай.", "Let $M$ be the midpoint of $AB$ and look at the right triangle $PAM$."), [f"Eq(Rational({ab}, 2)**2 + Rational({pq}, 2)**2, {r}**2)"], fig=geo_fig(pts, ob, show="ABPQ", height=180))


@E.kind("multi-step", 2, [(60, 4), (90, 3), (120, 1)])
def _(a, lim):
    k = 0
    v = Q(a)
    while v >= lim:
        v, k = v / 2, k + 1
    pv = v * 2
    return P(f"$\\angle AOB = {a}^\\circ$. Циркуль ба шугамаар биссектрисыг нь байгуулав. Дараа нь $OA$ талтай хэсгийг дахин хагаслав гэх мэтээр үргэлжлүүлэв. Хэд дэх хагаслалтын дараа $OA$ талтай өнцөг анх удаа ${lim}^\\circ$-аас бага болох вэ?",
             f"$\\angle AOB = {a}^\\circ$. Its bisector is constructed with compass and straightedge. Then the part next to $OA$ is bisected again, and so on. After how many bisections is the angle next to $OA$ less than ${lim}^\\circ$ for the first time?",
             n(k), [w(n(k - 1), f"Энэ үед өнцөг ${dec(pv)}^\\circ$ байна, ${lim}^\\circ$-аас бага биш.", f"Then the angle is ${dec(pv)}^\\circ$, which is not less than ${lim}^\\circ$.", "off-one"), w(n(k + 1), f"Үүнээс нэг хагаслалтын өмнө өнцөг аль хэдийн ${lim}^\\circ$-аас бага болсон.", f"The angle was already less than ${lim}^\\circ$ one bisection earlier.", "off-one"), w(n(a // lim), "Өнцөг тогтмол хэмжээгээр багасахгүй, алхам бүрт хоёр дахин багасна.", "The angle does not drop by a fixed amount. It halves at every step.", "linear")],
             (f"Алхам бүрт өнцөг хоёр дахин багасна. ${k - 1}$ хагаслалтын дараа ${a} \\div {2 ** (k - 1)} = {dec(pv)}$, ${k}$ хагаслалтын дараа ${a} \\div {2 ** k} = {dec(v)}$ градус. ${dec(v)} < {lim}$ тул хариу ${k}$.", f"The angle halves at every step. After ${k - 1}$ bisections it is ${a} \\div {2 ** (k - 1)} = {dec(pv)}$ degrees and after ${k}$ it is ${a} \\div {2 ** k} = {dec(v)}$ degrees. Since ${dec(v)} < {lim}$, the answer is ${k}$."),
             ("Хагаслалт бүрийн дараах өнцгийг дараалан бичээрэй.", "Write down the angle after each bisection."), [f"{a}/2**{k} < {lim}", f"{a}/2**{k - 1} >= {lim}"])


@E.kind("explain", 2, [("P", "Q", "R", 6, 5, 7), ("K", "L", "M", 9, 8, 6), ("D", "E", "T", 10, 7, 9)])
def _(p, q, r, a, u1, v1):
    small, big = (p, q) if u1 < v1 else (q, p)
    # A at the origin, P and Q symmetric about the x-axis; R beyond PQ from the two openings
    for half in (20, 30, 35):
        P0, Q0 = ray((0, 0), half, a), ray((0, 0), -half, a)
        h = P0[1]
        y = (v1 ** 2 - u1 ** 2) / (4 * h)
        x = P0[0] + (u1 ** 2 - (y - h) ** 2) ** .5
        assert abs(hypot(x - Q0[0], y - Q0[1]) - v1) < 1e-9 and abs(degrees(atan2(y, x))) < half
        assert (half - degrees(atan2(y, x)) < half + degrees(atan2(y, x))) == (small == p)
    return P(f"$\\angle A$-ийн биссектрисыг байгуулахдаа талууд дээр нь $A{p} = A{q} = {a}$ см хэрчим тэмдэглэв. ${p}$-ээс нум татаад ${q}$-ээс нум татахын өмнө циркулийн радиус өөрчлөгджээ. Нумууд өнцгийн дотор ${r}$ цэгт огтлолцсон, ${p}{r} = {u1}$ см, ${q}{r} = {v1}$ см. $\\angle {p}A{r}$ ба $\\angle {q}A{r}$ хоёроос бага өнцгийг нэрлээрэй.",
             f"To bisect $\\angle A$, the lengths $A{p} = A{q} = {a}$ cm were marked on its sides. An arc was drawn from ${p}$, but the compass opening changed before the arc from ${q}$. The arcs met inside the angle at ${r}$, with ${p}{r} = {u1}$ cm and ${q}{r} = {v1}$ cm. Name the smaller of the angles $\\angle {p}A{r}$ and $\\angle {q}A{r}$.",
             f"$\\angle {small}A{r}$", [w(f"$\\angle {big}A{r}$", f"${r}$ цэг ${small}$-д ойр тул биссектрисын ${small}$ талд байна.", f"${r}$ is nearer to ${small}$, so it is on the side of ${small}$ of the bisector.", "side"), w(f"$\\angle {p}A{q}$", "Энэ нь хуваагдсан бүтэн өнцөг.", "That is the whole angle that was divided.", "whole"), w(f"$\\angle A{small}{r}$", f"Энэ өнцгийн орой ${small}$ дээр байна. $A$ орой дээрх өнцгийг асуусан.", f"The vertex of this angle is ${small}$. The question is about angles at $A$.", "vertex")],
             (f"$A$-гаас ${p}$, ${q}$ хүртэл ижил зайтай тул $\\angle A$-ийн биссектрис нь ${p}{q}$-ийн перпендикуляр биссектрис мөн. ${small}{r} < {big}{r}$ тул ${r}$ цэг түүний ${small}$ талд байна. Иймд $\\angle {small}A{r}$ бага.", f"$A$ is equally far from ${p}$ and ${q}$, so the bisector of $\\angle A$ is also the perpendicular bisector of ${p}{q}$. Since ${small}{r} < {big}{r}$, the point ${r}$ is on the side of ${small}$. So $\\angle {small}A{r}$ is smaller."),
             (f"$\\angle A$-ийн биссектрис нь ${p}{q}$-ийн перпендикуляр биссектрис мөн. ${r}$ цэг түүний аль талд байна вэ?", f"The bisector of $\\angle A$ is also the perpendicular bisector of ${p}{q}$. On which side of it is ${r}$?"), [f"{min(u1, v1)}**2 < {max(u1, v1)}**2"])


@E.kind("reverse", 2, [(12, 5), (9, 12), (10, 6)])
def _(ab, ra):
    lo, hi = abs(ab - ra), ab + ra
    pts = {"A": (0, 0), "B": (ab, 0), "k": ray((0, 0), 115, ra), "r": (ray((0, 0), 115, ra / 2)[0] - .09 * hi, ray((0, 0), 115, ra / 2)[1]), "m": (ab / 2 if ra < ab / 2 else ab * .5, -.075 * hi)}
    f = lambda a, b, s="<": f"${a} {s} r {s} {b}$"
    return P(f"$AB = {ab}$ см. $A$ төвтэй ${ra}$ см радиустай тойрог зурав (зураг). $B$ төвтэй $r$ см радиустай тойрог энэ тойргийг яг хоёр цэгт огтлох $r$-ийн бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"$AB = {ab}$ cm. A circle with centre $A$ and radius ${ra}$ cm is drawn, as in the figure. Write, as a double inequality, all values of $r$ for which the circle with centre $B$ and radius $r$ cm meets this circle at exactly two points.",
             f(lo, hi), [w(f(0, hi), f"$r$ хэт бага бол тойргууд хүрэлцэхгүй. $r = 1$ үед шалгаарай.", f"If $r$ is too small the circles do not meet. Try $r = 1$.", "lower"), w(f(lo, hi, "\\le"), "Захын утганд тойргууд нэг л цэгт шүргэлцэнэ.", "At the end values the circles touch at one point only.", "endpoint"), w(f(ra, ab) if ra < ab else f(ab, ra), "$r$ нь өгсөн хоёр уртын хооронд байх албагүй. Огтлолцох цэгээр гурвалжин зураарай.", "$r$ need not lie between the two given lengths. Draw a triangle with a crossing point.", "between"), w(f(Q(ab, 2) if ab % 2 == 0 else "4.5", hi), "$AB$-ийн хагас нь хоёр радиус тэнцүү үед л хэрэгтэй.", "Half of $AB$ matters only when both openings are equal.", "half")],
             (f"Огтлолцох $P$ цэг $AB = {ab}$, $AP = {ra}$, $BP = r$ талтай гурвалжин үүсгэнэ. Гурвалжны тэнцэтгэл бишээр $r < {ab} + {ra}$ ба $r > {max(ab, ra)} - {min(ab, ra)}$. Иймд {f(lo, hi)}.", f"A crossing point $P$ makes a triangle with sides $AB = {ab}$, $AP = {ra}$ and $BP = r$. By the triangle inequality $r < {ab} + {ra}$ and $r > {max(ab, ra)} - {min(ab, ra)}$. So {f(lo, hi)}."),
             ("Огтлолцох цэг, $A$, $B$ гурав гурвалжин үүсгэнэ. Гурвалжин хэзээ оршин байх вэ?", "A crossing point makes a triangle with $A$ and $B$. When does such a triangle exist?"), [f"Eq({ab} + {ra}, {hi})", f"Eq(Abs({ab} - {ra}), {lo})", f"Eq({lo} + {min(ab, ra)}, {max(ab, ra)})"],
             fig=geo_fig(pts, [circle("A", ra), seg("A", "B"), note("m", ab), seg("A", "k"), note("r", ra)], show="AB", height=170))


def _reach(L, goal):
    """The least number of midpoint constructions between marked points that reaches `goal`; starts from the two ends."""
    level, k = {frozenset((Q(0), Q(L)))}, 0
    while not any(goal in s for s in level):
        level = {s | {(a + b) / 2} for s in level for a in s for b in s if a < b and (a + b) / 2 not in s and ((a + b) / 2).q == 1}
        k += 1
    return k


@E.kind("open", 3, [(24, 9, (12, 6, 9)), (48, 15, (24, 12, 18, 15)), (64, 22, (32, 16, 24, 20, 22))])
def _(L, g, way):
    r = _reach(L, g)
    assert r == len(way)
    marks = [0, L]
    parts = []
    for v in way:
        a, b = next((a, b) for a in marks for b in marks if a < b and a + b == 2 * v)
        parts.append(f"({a} + {b}) \\div 2 = {v}")
        marks.append(v)
    ch = "$, $".join(parts)
    return P(f"$AB = {L}$ см хэрчим өгөв. Хуваарьгүй шугам ба циркулиар перпендикуляр биссектрис байгуулах бүрд өмнө нь тэмдэглэсэн аль хүссэн хоёр цэгийн дундаж цэгийг тэмдэглэнэ. $AP = {g}$ см байх $P$ цэгийг тэмдэглэхэд хамгийн цөөндөө хэдэн перпендикуляр биссектрис байгуулах вэ?",
             f"A segment $AB = {L}$ cm is given. Each time a perpendicular bisector is constructed with compass and unmarked straightedge, it marks the midpoint between two marked points that you pick yourself. What is the least number of perpendicular bisectors needed to mark the point $P$ with $AP = {g}$ cm?",
             n(r), [w(n(r - 1), "Ийм цөөн хагаслалтаар энэ цэгт хүрэхгүй. Гарч ирэх уртуудыг жагсаагаарай.", "So few bisectors do not reach this point. List the lengths that can appear.", "off-one"), w(n(r + 1), "Үүнээс нэгээр цөөн байгуулалтаар болно.", "It can be done with one fewer.", "off-one"), w(n(g), "Урт биш, байгуулалтын тоог асуусан.", "The question asks for the number of constructions, not a length.", "count"), w(n(2), "Хоёр байгуулалтаар зөвхөн хагас ба дөрөвний нэгүүд гарна.", "Two constructions give only halves and quarters.", "arith")],
             (f"$A$-аас хэмжсэн зайг дараалан олно: ${ch}$. $\\frac{{{g}}}{{{L}}} = \\frac{{{Q(g, L).p}}}{{{Q(g, L).q}}}$ бөгөөд нэг байгуулалт хуваарийг хамгийн ихдээ $2$ дахин өсгөнө. ${Q(g, L).q} = 2^{{{r}}}$ тул цөөн байгуулалт хүрэлцэхгүй, хариу ${r}$.",
              f"Find the distances from $A$ one after another: ${ch}$. $\\frac{{{g}}}{{{L}}} = \\frac{{{Q(g, L).p}}}{{{Q(g, L).q}}}$, and one construction can at most double the denominator. Since ${Q(g, L).q} = 2^{{{r}}}$, fewer are not enough and the answer is ${r}$."),
             (f"${g}$ нь ${L}$-ийн ямар хэсэг вэ? Хуваарийг нь хараарай.", f"What fraction of ${L}$ is ${g}$? Look at the denominator."), [f"Eq(Rational({g}, {L})*2**{r}, {Q(g, L).p})", f"Ne(Mod({g}*2**{r - 1}, {L}), 0)"])


@E.kind("figure", 3, [((-2, 3), (2, -1), "A", 1, 1, ">"), ((3, 4), (-1, 0), "B", -1, 3, "<"), ((-1, -2), (3, 2), "A", -1, 1, "<")])
def _(a, b, nr, m, c, s):
    near, far = (a, b) if nr == "A" else (b, a)
    dd = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    for x, y in product(range(-7, 8), repeat=2):
        t = y - (m * x + c)
        assert (dd((x, y), near) < dd((x, y), far)) == (t > 0 if s == ">" else t < 0)
    L = lin(m, c)
    fr = "B" if nr == "A" else "A"
    o = "<" if s == ">" else ">"
    mid = ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)
    return P(f"$P(x,\\ y)$ цэг зурагт өгсөн ${fr}$ цэгээс илүү ${nr}$ цэгт ойр оршино. Ийм бүх цэгийг дүрсэлсэн тэнцэтгэл бишийг $y$ зүүн талдаа байхаар бичээрэй.", f"The point $P(x,\\ y)$ is nearer to ${nr}$ than to ${fr}$ in the figure. Write an inequality with $y$ on the left side that describes all such points.",
             f"$y {s} {L}$", [w(f"$y {o} {L}$", f"Энэ нь ${fr}$ цэгт ойр тал. ${nr}$ цэгийг орлуулж шалгаарай.", f"That is the side nearer to ${fr}$. Test it with the point ${nr}$.", "side"), w(f"$y {s} {lin(-m, mid[1] + m * mid[0])}$", "Энэ хил $AB$ шулуун өөрөө байна. Түүнд перпендикуляр шулуун хэрэгтэй.", "That boundary is the line $AB$ itself. We need the line perpendicular to it.", "direction"),
                              w(f"$y {'\\ge' if s == '>' else '\\le'} {L}$", "Хил дээр хоёр зай тэнцүү тул хил орохгүй.", "On the boundary the two distances are equal, so it is not included.", "boundary"), w(f"$y {s} {lin(m, -c)}$", "Сул гишүүний тэмдгийг шалгаарай.", "Check the sign of the constant term.", "sign")],
             (f"Хил нь $AB$-ийн перпендикуляр биссектрис. Тэр $AB$-ийн {pp(*mid)} дундаж цэгийг дайрч, торны нүднүүдийн диагоналиар явна: $y = {L}$. ${nr}{pt(*near)}$ цэг өөрөө шаардлагатай талд байх тул $y {s} {L}$.", f"The boundary is the perpendicular bisector of $AB$. It passes through the midpoint {pp(*mid)} and runs along the diagonals of the grid squares: $y = {L}$. The point ${nr}{pt(*near)}$ itself is on the side we need, so $y {s} {L}$."),
             ("$A$ ба $B$-ээс ижил зайтай цэгүүдийн шулуун хил болно. Торны диагоналиудыг хараарай.", "The points equally far from $A$ and $B$ form the boundary line. Look at the diagonals of the grid."),
             [f"{near[1]} {s} {m}*({near[0]}) + ({c})", f"{far[1]} {o} {m}*({far[0]}) + ({c})", f"Eq({mid[1]}, {m}*({mid[0]}) + ({c}))", f"Eq((2 - ({a[0]}))**2 + ({2 * m + c} - ({a[1]}))**2, (2 - ({b[0]}))**2 + ({2 * m + c} - ({b[1]}))**2)"], fig=plane(points=[(*a, "A"), (*b, "B")]))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Шулуун ба өнцгийн баталгаа", "Proving facts about lines and angles"),
          ("Харгалзах, дотоод солбисон, нэг талын дотоод өнцгийн баримтуудыг шулуунууд параллель гэдэг нь мэдэгдсэн үед л хэрэглэнэ.", "The facts about corresponding, alternate and co-interior angles may be used only when the lines are known to be parallel."),
          ("Өнцгийн тухай дүгнэлтийг өгсөн нөхцөлөөс үндэслэж, параллель болох үеийг олох.", "Draw conclusions about angles from what is given and find when lines are parallel."),
          ("Параллель шулуунуудын харгалзах өнцөг тэнцүү. Урвуугаар, харгалзах өнцөг тэнцүү бол шулуунууд параллель.", "Corresponding angles at parallel lines are equal. Conversely, if corresponding angles are equal, the lines are parallel."))


def lines_fig(k, tilt, ts, mark=None, height=170, labels="kmn", tl="ts"):
    """k horizontal parallel lines, transversals through the bottom at x0 with direction t; mark = (line, transversal, text)."""
    pts, ob = {}, []
    for i in range(k):
        y = 2.4 * (k - 1 - i)
        pts[f"a{i}"], pts[f"b{i}"], pts[f"n{i}"] = (-1.5, y), (8, y), (8.5, y)
        ob += [seg(f"a{i}", f"b{i}"), note(f"n{i}", labels[i])]
    H = 2.4 * (k - 1)
    for j, (x0, t) in enumerate(ts):
        f = lambda y: (x0 + y * cos(radians(t)) / sin(radians(t)), y)
        pts[f"s{j}"], pts[f"e{j}"], pts[f"m{j}"] = f(-1.3), f(H + 1.3), f(H + 1.9)
        ob += [seg(f"s{j}", f"e{j}"), note(f"m{j}", tl[j])]
        for i in range(k):
            pts[f"X{i}{j}"] = f(2.4 * (k - 1 - i))
    if mark:
        i, j, tx = mark
        ob.append(ang(f"X{i}{j}", f"b{i}", f"e{j}", tx))
    return geo_fig(pts, ob, height=height)


@FF.kind("figure", 1, [(70, "no"), (65, "two"), (58, "three")])
def _(v, k):
    if k == "no":
        r, tot = 3, 7
        fig = lines_fig(2, 0, [(2, v)], (1, 0, f"{v}°"))
        st = ("$k$, $m$ хоёр шулууныг $t$ шулуун огтолж, найман өнцөг үүсэв. Нэг нь", "The line $t$ cuts the lines $k$ and $m$ and makes eight angles. One of them is")
        note_ = ("$k \\parallel m$ эсэхийг хэлээгүй.", "It is not said whether $k \\parallel m$.")
        ex = (f"$t$ ба $m$ огтлолцсон цэгт босоо ба хамар өнцгүүдээр $3$ өнцөг олдоно. $k$ шулуун $m$-тэй параллель гэж өгөөгүй тул $k$ дээрх $4$ өнцгийн талаар юу ч хэлж болохгүй. Хариу $3$.", f"At the point where $t$ meets $m$, vertical angles and linear pairs give $3$ angles. Nothing says that $k$ is parallel to $m$, so nothing is known about the $4$ angles on $k$. The answer is $3$.")
        wr = [w(n(7), "Шулуунууд параллель гэж үзжээ. Тийм нөхцөл өгөөгүй.", "That assumes the lines are parallel. This is not given.", "parallel"), w(n(1), "Босоо өнцгөөс гадна хамар өнцгүүд бий.", "Besides the vertical angle there are linear pairs.", "missing"), w(n(4), "Өгсөн өнцгийг өөрийг нь бас тоолжээ.", "The given angle itself was counted too.", "count")]
    elif k == "two":
        r, tot = 7, 15
        fig = lines_fig(2, 0, [(.6, v), (6.6, 118)], (1, 0, f"{v}°"))
        st = ("$k$, $m$ хоёр шулууныг $t$, $s$ шулуун огтолж, арван зургаан өнцөг үүсэв. Нэг нь", "The lines $t$ and $s$ cut the lines $k$ and $m$ and make sixteen angles. One of them is")
        note_ = ("$k \\parallel m$.", "$k \\parallel m$.")
        ex = (f"$t$ шулуун дээр $8$ өнцөг байна. $k \\parallel m$ тул үлдсэн $7$ нь бүгд олдоно. $s$ шулуун ямар налуу болох нь өгөөгүй тул түүн дээрх өнцгүүд олдохгүй. Хариу $7$.", f"There are $8$ angles on the line $t$. Since $k \\parallel m$, the other $7$ can all be found. Nothing tells how $s$ is tilted, so its angles stay unknown. The answer is $7$.")
        wr = [w(n(15), "$s$ шулууны налалтын талаар юу ч өгөөгүй.", "Nothing is given about the tilt of $s$.", "parallel"), w(n(3), "$k \\parallel m$ тул $k$ дээрх өнцгүүд бас олдоно.", "Since $k \\parallel m$, the angles on $k$ can be found too.", "missing"), w(n(8), "Өгсөн өнцгийг өөрийг нь бас тоолжээ.", "The given angle itself was counted too.", "count")]
    else:
        r, tot = 7, 11
        fig = lines_fig(3, 0, [(2, v)], (1, 0, f"{v}°"), height=200)
        st = ("$k$, $m$, $n$ гурван шулууныг $t$ шулуун огтолж, арван хоёр өнцөг үүсэв. Нэг нь", "The line $t$ cuts the lines $k$, $m$ and $n$ and makes twelve angles. One of them is")
        note_ = ("$k \\parallel m$, харин $n$ шулуун тэдэнтэй параллель эсэхийг хэлээгүй.", "$k \\parallel m$, but it is not said whether $n$ is parallel to them.")
        ex = ("$k \\parallel m$ тул эдгээр хоёр шулуун дээрх $8$ өнцгөөс үлдсэн $7$ нь олдоно. $n$ шулууны талаар юу ч мэдэхгүй тул түүн дээрх $4$ өнцөг олдохгүй. Хариу $7$.", "Since $k \\parallel m$, the other $7$ of the $8$ angles on these two lines can be found. Nothing is known about $n$, so the $4$ angles on it stay unknown. The answer is $7$.")
        wr = [w(n(11), "$n$ шулуун параллель гэж үзжээ. Тийм нөхцөл өгөөгүй.", "That assumes that $n$ is parallel too. This is not given.", "parallel"), w(n(3), "$k \\parallel m$ тул $k$ дээрх өнцгүүд бас олдоно.", "Since $k \\parallel m$, the angles on $k$ can be found too.", "missing"), w(n(8), "Өгсөн өнцгийг өөрийг нь бас тоолжээ.", "The given angle itself was counted too.", "count")]
    chk = {"no": "Eq(4*1 - 1, 3)", "two": "Eq(4*2 - 1, 7)", "three": "Eq(4*2 - 1, 7)"}[k]
    return P(f"Зурагт {st[0]} ${v}^\\circ$. {note_[0]} Үлдсэн ${tot}$ өнцгөөс хэдийнх нь хэмжээг баттай олж болох вэ?", f"In the figure {st[1][0].lower() + st[1][1:]} ${v}^\\circ$. {note_[1]} For how many of the other ${tot}$ angles can the size be found for certain?",
             n(r), wr, ex, ("Зургаас харагдах биш, өгсөн нөхцөлөөс гарах өнцгүүдийг л тоолоорой.", "Count only the angles that follow from what is given, not from how the figure looks."), [chk], fig=fig)


@FF.kind("modelling", 2, [(40, 3, 100, 1), (25, 4, 81, 2), (30, 5, 90, 1)])
def _(a, p, b, q):
    t = Q(b - a, p - q)
    assert t.q == 1 and a + p * t < 180 and all((a + p * s - b - q * s) % 180 != 0 for s in range(0, int(t)))
    pts = {"A": (0, 0), "B": (5.5, 0), "l": (-1.6, 0), "r": (8.6, 0), "c": ray((0, 0), a, 4.2), "e": ray((5.5, 0), b, 3.4)}
    return P(f"$A$ ба $B$ дээрх гэрэлтүүлэгчийн туяа $AB$ шулуунтай ${a}^\\circ$ ба ${b}^\\circ$ өнцөг үүсгэж байна (зураг). Хоёул цагийн зүүний эсрэг эргэнэ: $A$ дээрх нь секундэд ${p}^\\circ$, $B$ дээрх нь секундэд ${q}^\\circ$. Хэдэн секундийн дараа туяанууд анх удаа параллель болох вэ?",
             f"The beams of two lamps at $A$ and $B$ make angles of ${a}^\\circ$ and ${b}^\\circ$ with the line $AB$, as in the figure. Both turn anticlockwise, the one at $A$ through ${p}^\\circ$ and the one at $B$ through ${q}^\\circ$ every second. After how many seconds are the beams parallel for the first time?",
             n(t), [w(n(Q(b - a, p + q)), "Хурдуудыг нэмжээ. Хоёул нэг зүг рүү эргэж байгаа тул ялгаврыг нь авна.", "The speeds were added. Both turn the same way, so use their difference.", "sum"), w(n(Q(b - a, p)), "$B$ дээрх туяа бас эргэж байгааг тооцоогүй байна.", "The beam at $B$ turns too.", "one-moves"), w(n(a + p * t), "Энэ нь параллель болох үеийн өнцөг.", "That is the angle at the moment when they are parallel.", "halfway"), w(n(b - a), "Энэ нь эхний өнцгүүдийн ялгавар.", "That is the difference of the first angles.", "halfway")],
             (f"Хоёр өнцөг харгалзах өнцөг тул тэнцүү болоход туяанууд параллель болно: ${a} + {p}t = {b} + {'' if q == 1 else q}t$. Эндээс $t = {t}$ секунд.", f"The two angles are corresponding angles, so the beams are parallel when they are equal: ${a} + {p}t = {b} + {'' if q == 1 else q}t$. So $t = {t}$ seconds."),
             ("$t$ секундийн дараах хоёр өнцгийг бичээрэй. Тэдгээр ямар байвал туяанууд параллель вэ?", "Write the two angles after $t$ seconds. What must be true of them for the beams to be parallel?"), [f"Eq({a} + {p}*{t}, {b} + {q}*{t})"],
             fig=geo_fig(pts, [seg("l", "r"), {"kind": "ray", "from": "A", "to": "c"}, {"kind": "ray", "from": "B", "to": "e"}, ang("A", "r", "c", f"{a}°"), ang("B", "r", "e", f"{b}°", right=False)], show="AB", height=170))


@FF.kind("explain", 2, [(3, 1), (4, 2), (2, 4)])
def _(row, r):
    rs = (("Цэгийг дайрсан, өгсөн шулуунтай параллель шулуун ганц байдаг.", "Through a point there is only one line parallel to a given line."), ("Хөдөлгөөн өнцгийн хэмжээг хадгална.", "A rigid motion keeps the size of an angle."), ("$M$ нь $AB$ хэрчмийн дундаж цэг.", "$M$ is the midpoint of $AB$."), ("$180^\\circ$ эргүүлэлт шулууныг түүнтэй параллель шулуунд буулгана.", "A turn of $180^\\circ$ takes a line to a line parallel to it."))
    st = (("Эргүүлэлт $A$-г $B$-д буулгана.", "The turn takes $A$ to $B$."), ("Эргүүлэлт $k$-г $B$-г дайрсан, $k$-тэй параллель шулуунд буулгана.", "The turn takes $k$ to a line through $B$ parallel to $k$."), ("Тэр шулуун нь $m$.", "That line is $m$."), ("$\\angle 1 = \\angle 2$", "$\\angle 1 = \\angle 2$"))
    right = {1: 3, 2: 4, 3: 1, 4: 2}
    assert right[row] == r
    tb = lambda i, h1, h2: table(h1, [[f"${j + 1}$", s[i]] for j, s in enumerate(st)]) + table(h2, [[f"${j + 1}$", s[i]] for j, s in enumerate(rs)])
    pts = {"A": (4.4, 3), "B": (2, 0), "M": (3.2, 1.5), "k0": (-1, 3), "k1": (8, 3), "m0": (-1, 0), "m1": (8, 0), "kl": (8.5, 3), "ml": (8.5, 0), "t0": (5.4, 4.25), "t1": (1, -1.25), "i": (3.35, 2.55), "j": (3.05, .45)}
    why = {3: ("$k \\parallel m$ бөгөөд $m$ нь $B$-г дайрна. $B$-г дайрсан ийм шулуун ганц тул эргүүлсэн шулуун $m$-тэй давхцана.", "$k \\parallel m$ and $m$ passes through $B$. There is only one such line through $B$, so the turned line is $m$."), 4: ("Эргүүлэлт $\\angle 1$-ийг $\\angle 2$ дээр буулгасан. Хөдөлгөөн өнцгийн хэмжээг хадгалах тул тэдгээр тэнцүү.", "The turn has carried $\\angle 1$ onto $\\angle 2$. A rigid motion keeps the size of an angle, so they are equal."), 2: ("$180^\\circ$ эргүүлэхэд шулуун бүр өөртэйгөө параллель шулуунд очно.", "A turn of $180^\\circ$ takes every line to a line parallel to it.")}[row]
    fb = {1: ("Энэ үндэслэл шулуун ганц болохыг хэлнэ. Энэ мөр тийм зүйл хэлж байна уу?", "This reason says that a line is the only one. Is that what this line needs?"), 2: ("Энэ үндэслэл өнцгийн хэмжээний тухай. Энэ мөр өнцгийг харьцуулж байна уу?", "This reason is about the size of angles. Does this line compare angles?"), 3: ("Энэ нь эхний мөрийн үндэслэл: дундаж цэгийг тойруулахад төгсгөлүүд байраа солино.", "That is the reason for the first line: a half turn about the midpoint swaps the ends."), 4: ("Энэ үндэслэл шинэ шулууны чиглэлийг л хэлнэ.", "This reason gives only the direction of the new line.")}
    return P(f"Зурагт $k \\parallel m$. $AB$-ийн дундаж $M$ цэгийг тойруулан $180^\\circ$ эргүүлж $\\angle 1 = \\angle 2$ гэж баталжээ. Эхний хүснэгтэд баталгааны мөрүүд, хоёр дахьд үндэслэлүүд байна. ${row}$ {'дүгээр' if row == 4 else 'дугаар'} мөрийн үндэслэлийн дугаарыг бичээрэй.{tb(0, ['мөр', 'баталгаа'], ['№', 'үндэслэл'])}",
             f"In the figure $k \\parallel m$. A turn of $180^\\circ$ about the midpoint $M$ of $AB$ is used to prove that $\\angle 1 = \\angle 2$. The first table gives the lines of the proof and the second table gives reasons. Write the number of the reason for line ${row}$.{tb(1, ['line', 'proof'], ['No.', 'reason'])}",
             n(r), [w(n(j), *fb[j], "reason") for j in (1, 2, 3, 4) if j != r], why, ("Энэ мөр юуг шинээр хэлж байна вэ: цэг, чиглэл, ганц шулуун, эсвэл өнцөг үү?", "What new thing does this line say: something about a point, a direction, a single line or an angle?"), None,
             fig=geo_fig(pts, [seg("k0", "k1"), seg("m0", "m1"), seg("t0", "t1"), note("kl", "k"), note("ml", "m"), note("i", "1"), note("j", "2")], show="ABM", height=160))


@FF.kind("multi-step", 3, [(7, 6, 5, 10), (9, 7, 4, 9), (10, 8, 12, 18)])
def _(a, p, b, q):
    A1, B1 = [a + p * i for i in range(40) if a + p * i < 180], [b + q * i for i in range(40) if b + q * i < 180]
    com = [v for v in A1 if v in B1]
    r = com[0]
    i, j = A1.index(r) + 1, B1.index(r) + 1
    tb = lambda h: table(h, [[f"${c + 1}$", f"${A1[c]}^\\circ$", f"${B1[c]}^\\circ$"] for c in range(3)])
    return P(f"Босоо шулуун дээр $A$ цэгийн доор $B$ цэг оршино. Хоёр цэгээс баруун тийш цацрагууд татжээ. Хүснэгтэд цацраг бүрийн дээш чиглэлтэй үүсгэх өнцгийг бичив. Өнцгүүд цааш мөн ижил хэмжээгээр нэмэгдэнэ. $A$-гийн нэг цацраг $B$-гийн нэг цацрагтай параллель болох хамгийн бага өнцөг хэдэн градус вэ?{tb(['цацраг', 'A дээр', 'B дээр'])}",
             f"On a vertical line the point $B$ lies below the point $A$. Rays are drawn to the right from both points. The table gives the angle that each ray makes with the upward direction. The angles go on growing by the same steps. What is the smallest angle, in degrees, at which a ray from $A$ is parallel to a ray from $B$?{tb(['ray', 'at A', 'at B'])}",
             d(r), [w(d(r - p), f"Энэ өнцөг $A$ дээр бий, $B$ дээр байхгүй.", f"This angle occurs at $A$ but not at $B$.", "one-list"), w(d(r - q), f"Энэ өнцөг $B$ дээр бий, $A$ дээр байхгүй.", f"This angle occurs at $B$ but not at $A$.", "one-list"), w(d(r + p * q // gcd(p, q)), "Үүнээс бага тохирох өнцөг бий.", "A smaller angle works.", "next"), w(d(r + p), f"Энэ өнцөг $A$ дээр бий, $B$ дээр байхгүй.", f"This angle occurs at $A$ but not at $B$.", "one-list")],
             (f"Харгалзах өнцөг тэнцүү байх ёстой. $B$ дээрх өнцгүүд: ${', '.join(map(str, B1[:j]))}$. Эдгээрээс ${r} = {a} + {i - 1} \\cdot {p}$ нь $A$ дээр анх таарна.", f"The corresponding angles must be equal. The angles at $B$ are ${', '.join(map(str, B1[:j]))}$. Of these, ${r} = {a} + {i - 1} \\cdot {p}$ is the first that also occurs at $A$."),
             ("Хоёр цацраг параллель байхын тулд дээш чиглэлтэй үүсгэх өнцөг нь ямар байх ёстой вэ?", "For two rays to be parallel, how must their angles with the upward direction compare?"), [f"Eq({a} + {i - 1}*{p}, {r})", f"Eq({b} + {j - 1}*{q}, {r})", *[f"Ne(Mod({v} - {a}, {p}), 0)" for v in B1[:j - 1] if v >= a]])


@FF.kind("modelling", 3, [(12, None, 0), (None, 5, 0), (None, Q(3, 2), 5)])
def _(s, g, k):
    base = 8
    pts = {"l": (-1, 0), "r": (12, 0), "A": (1, 0), "B": (1 + 6, 0), "c": ray((1, 0), 30, 7), "e": ray((7, 0), 30, 5.4)}
    ft = ray((1, 0), 30, 6 * cos(radians(30)))  # foot of the perpendicular from B
    pts["H"] = ft
    assert abs(hypot(ft[0] - 7, ft[1]) - 3) < 1e-9
    fig = geo_fig(pts, [seg("l", "r"), seg("A", "c"), seg("B", "e"), ang("A", "r", "c", "30°"), ang("B", "r", "e", "30°"), seg("B", "H", dashed=True), ang("H", "A", "B", right=True)], show="AB", height=150)
    intro = ("Дархан гурвалжин шугамыг захын шугамын дагуу гулсуулж, нэг ирмэгээр нь зураас татдаг. Ирмэг захын шугамтай $30^\\circ$ өнцөг үүсгэнэ (зураг).", "A carpenter slides a set square along a straight guide and draws lines along one of its edges. The edge makes an angle of $30^\\circ$ with the guide, as in the figure.")
    half = ("$30^\\circ$ өнцгийн эсрэг катет гипотенузын хагастай тэнцүү: ийм хоёр гурвалжныг наавал адил талт гурвалжин гарна.", "In a right triangle the leg opposite $30^\\circ$ is half of the hypotenuse: two such triangles together make an equilateral triangle.")
    if s:
        r = Q(s, 2)
        return P(f"{intro[0]} Шугамыг ${s}$ см гулсуулаад хоёр дахь зураасыг татав. Параллель хоёр зураасын хоорондох зай хэдэн см вэ?", f"{intro[1]} The square is slid ${s}$ cm and a second line is drawn. How many cm apart are the two parallel lines?",
                 u(rat(r), "см", "cm"), [w(u(s, "см", "cm"), "Энэ нь гулссан зай. Зураас хоорондын зайг перпендикулярын дагуу хэмжинэ.", "That is how far it slid. The distance between the lines is measured along a perpendicular.", "slide"), w(u(2 * s, "см", "cm"), "Хоёр дахин ихэсгэжээ. Перпендикуляр зай гулссан зайнаас богино.", "That was doubled. The perpendicular distance is shorter than the slide.", "double"), w(u(rat(Q(s, 3)), "см", "cm"), "$30^\\circ$ нь $90^\\circ$-ын гуравны нэг ч урт гуравны нэг болохгүй.", "$30^\\circ$ is a third of $90^\\circ$, but the length is not a third.", "third")],
                 (f"Гулсалт өнцгийг хадгалах тул зураасууд параллель. $AB = {s}$ нь гипотенуз, хоорондох зай нь $30^\\circ$-ын эсрэг катет. {half[0]} Зай нь ${s} \\div 2 = {rat(r)}$ см.", f"A slide keeps the angle, so the lines are parallel. $AB = {s}$ is the hypotenuse and the distance is the leg opposite $30^\\circ$. {half[1]} The distance is ${s} \\div 2 = {rat(r)}$ cm."),
                 ("Зурган дахь тэгш өнцөгт гурвалжныг өөртэй нь тэнцүү гурвалжнаар нөхөж, адил талт гурвалжин болгоорой.", "Complete the right triangle in the figure with an equal one to an equilateral triangle."), [f"Eq(sin(pi/6)*{s}, {S(r)})"], fig=fig)
    if not k:
        r = 2 * g
        return P(f"{intro[0]} Параллель хоёр зураасын хоорондох зай ${g}$ см байх ёстой. Шугамыг хэдэн см гулсуулах вэ?", f"{intro[1]} The two parallel lines must be ${g}$ cm apart. How many cm must the square be slid?",
                 u(r, "см", "cm"), [w(u(g, "см", "cm"), "Гулсах зай нь зураасуудад перпендикуляр биш тул хоорондох зайнаас урт.", "The slide is not perpendicular to the lines, so it is longer than the gap.", "slide"), w(u(dec(Q(g, 2)), "см", "cm"), "Хоёрт хуваажээ. Гулсах зай хоорондох зайнаас урт.", "That was halved. The slide is longer than the gap.", "half"), w(u(3 * g, "см", "cm"), "$30^\\circ$ нь $90^\\circ$-ын гуравны нэг ч урт гурав дахин болохгүй.", "$30^\\circ$ is a third of $90^\\circ$, but the length is not three times as long.", "third")],
                 (f"Гулсалт өнцгийг хадгалах тул зураасууд параллель. Хоорондох зай нь $AB$ гипотенузтай гурвалжны $30^\\circ$-ын эсрэг катет. {half[0]} Иймд $AB = 2 \\cdot {g} = {r}$ см.", f"A slide keeps the angle, so the lines are parallel. The gap is the leg opposite $30^\\circ$ in a triangle with hypotenuse $AB$. {half[1]} So $AB = 2 \\cdot {g} = {r}$ cm."),
                 ("Зурган дахь тэгш өнцөгт гурвалжныг өөртэй нь тэнцүү гурвалжнаар нөхөж, адил талт гурвалжин болгоорой.", "Complete the right triangle in the figure with an equal one to an equilateral triangle."), [f"Eq(sin(pi/6)*{r}, {g})"], fig=fig)
    r = 2 * g * (k - 1)
    return P(f"{intro[0]} Дархан ${k}$ параллель зураас татах ба хөрш хоёр зураасын хоорондох зай ${dec(g)}$ см. Эхний зурааснаас сүүлийнх хүртэл шугамыг нийт хэдэн см гулсуулах вэ?", f"{intro[1]} The carpenter draws ${k}$ parallel lines, and neighbouring lines are ${dec(g)}$ cm apart. How many cm is the square slid in all from the first line to the last?",
             u(rat(r), "см", "cm"), [w(u(rat(2 * g * k), "см", "cm"), f"${k}$ зураасын хооронд ${k - 1}$ завсар бий.", f"There are ${k - 1}$ gaps between ${k}$ lines.", "off-one"), w(u(rat(g * (k - 1)), "см", "cm"), "Энэ нь эхний ба сүүлийн зураасын хоорондох зай. Гулсах зай түүнээс урт.", "That is the distance from the first line to the last. The slide is longer.", "slide"), w(u(rat(2 * g), "см", "cm"), "Энэ нь нэг завсрын гулсалт.", "That is the slide for one gap.", "halfway")],
             (f"Нэг завсрын хувьд хоорондох зай нь $AB$ гипотенузтай гурвалжны $30^\\circ$-ын эсрэг катет. {half[0]} Нэг удаад $2 \\cdot {dec(g)} = {rat(2 * g)}$ см гулсана. ${k - 1}$ завсарт ${k - 1} \\cdot {rat(2 * g)} = {rat(r)}$ см.", f"For one gap the distance is the leg opposite $30^\\circ$ in a triangle with hypotenuse $AB$. {half[1]} One slide is $2 \\cdot {dec(g)} = {rat(2 * g)}$ cm. For ${k - 1}$ gaps that is ${k - 1} \\cdot {rat(2 * g)} = {rat(r)}$ cm."),
             ("Эхлээд нэг завсрын гулсалтыг олоорой. Завсар хэд байна вэ?", "First find the slide for one gap. How many gaps are there?"), [f"Eq(sin(pi/6)*{S(r)}/{k - 1}, {S(g)})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Гурвалжны теоремууд", "Triangle theorems"),
         ("Өнцгийн нийлбэр $180^\\circ$, гадаад өнцөг, адил хажуут гурвалжин, дундаж шугам.", "The angle sum of $180^\\circ$, exterior angles, isosceles triangles and midsegments."),
         ("Гурвалжны теоремуудыг тэгшитгэл, муж, хөдөлгөөнтэй холбож хэрэглэх.", "Use the triangle theorems together with equations, regions and motions."),
         ("Гадаад өнцөг хамар бус хоёр дотоод өнцгийн нийлбэртэй тэнцүү. Дундаж шугам гурав дахь талын хагастай тэнцүү.", "An exterior angle equals the sum of the two remote interior angles. A midsegment is half as long as the third side."))


@G.kind("figure", 1, [(62, 70), (55, 50), (40, 80)])
def _(a, b):
    c = 180 - a - b
    A0, B0, C0 = by_angles(a, b, 5)
    pts = {"A": A0, "B": B0, "C": C0, "D": (10, 0), "E": (C0[0] + 5, C0[1])}
    return P(f"Зурагт $ABC$ гурвалжныг $BC$-ийн дундаж цэгийг тойруулан $180^\\circ$ эргүүлж $ECB$ гурвалжин, параллель зөөж $BDE$ гурвалжин гаргав. $A$, $B$, $D$ нэг шулуун дээр оршино. $\\angle ABE = {b + c}^\\circ$, $\\angle CBD = {a + c}^\\circ$ бол $\\angle ACB$-г олоорой.",
             f"In the figure triangle $ABC$ was turned $180^\\circ$ about the midpoint of $BC$ to give triangle $ECB$, and it was translated to give triangle $BDE$. The points $A$, $B$, $D$ lie on one line. $\\angle ABE = {b + c}^\\circ$ and $\\angle CBD = {a + c}^\\circ$. Find $\\angle ACB$.",
             d(c), [w(d(a), "Энэ нь $\\angle A$. Асуусан өнцөг биш.", "That is $\\angle A$, not the angle asked for.", "wrong-angle"), w(d(b), "Энэ нь $\\angle ABC$. Асуусан өнцөг биш.", "That is $\\angle ABC$, not the angle asked for.", "wrong-angle"), w(d(180 - c), "$\\angle A$ ба $\\angle ABC$ хоёрын нийлбэрийг авчээ.", "That is the sum of $\\angle A$ and $\\angle ABC$.", "wrong-angle")],
             (f"$B$ оройн гурван өнцгийн нийлбэр $180^\\circ$. $\\angle ABE$ ба $\\angle CBD$ нийлэхэд дундах $\\angle CBE$ хоёр удаа тоологдоно: $\\angle CBE = {b + c} + {a + c} - 180 = {c}^\\circ$. $180^\\circ$ эргүүлэлт $\\angle ACB$-г $\\angle EBC$ дээр буулгах тул $\\angle ACB = {c}^\\circ$.", f"The three angles at $B$ make $180^\\circ$. In $\\angle ABE$ and $\\angle CBD$ together the middle angle $\\angle CBE$ is counted twice: $\\angle CBE = {b + c} + {a + c} - 180 = {c}^\\circ$. The half turn carries $\\angle ACB$ onto $\\angle EBC$, so $\\angle ACB = {c}^\\circ$."),
             ("$B$ оройн гурван өнцгийн алинд нь $C$ оройн өнцөг буусан бэ?", "On which of the three angles at $B$ does the angle at $C$ land?"), [f"Eq({b + c} + {a + c} - {c}, 180)", f"Eq({a} + {b} + {c}, 180)"],
             fig=geo_fig(pts, [seg("A", "D"), seg("A", "C"), seg("B", "C"), seg("C", "E"), seg("B", "E"), seg("D", "E")], show="ABCDE", height=150))


@G.kind("multi-step", 2, [((4, 5, 6), "min"), ((5, 6, 9), "min"), ((5, 6, 7), "max")])
def _(rt, wh):
    k = Q(360, sum(rt))
    ex = [k * t for t in rt]
    it = [180 - e for e in ex]
    r = min(it) if wh == "min" else max(it)
    e = max(ex) if wh == "min" else min(ex)
    t = max(rt) if wh == "min" else min(rt)
    assert sum(it) == 180 and all(v > 0 for v in it)
    q = (rt[0], rt[-1])[wh == "max"]
    return P(f"Гурвалжны гурван орой дээрх гадаад өнцгүүдийн (орой бүрт нэг) харьцаа ${rt[0]} : {rt[1]} : {rt[2]}$. Гурвалжны хамгийн {'бага' if wh == 'min' else 'их'} дотоод өнцгийг олоорой.", f"The exterior angles of a triangle, one at each vertex, are in the ratio ${rt[0]} : {rt[1]} : {rt[2]}$. Find the {'smallest' if wh == 'min' else 'largest'} interior angle of the triangle.",
             d(r), [w(d(Q(180 * q, sum(rt))), "Энэ харьцаагаар $180^\\circ$-ыг хуваажээ. Харьцаа нь гадаад өнцгүүдийнх, нийлбэр нь $360^\\circ$.", "$180^\\circ$ was shared in this ratio. The ratio is for the exterior angles, whose sum is $360^\\circ$.", "sum"), w(d(e), "Энэ нь гадаад өнцөг. Дотоод нь түүнтэй нийлээд $180^\\circ$.", "That is an exterior angle. The interior angle and it make $180^\\circ$.", "halfway"), w(d(max(it) if wh == "min" else min(it)), "Гадаад өнцөг том бол дотоод нь бага. Аль нь асуугдсаныг хараарай.", "A large exterior angle goes with a small interior angle. Check which one is asked for.", "wrong-one"), w(d(sorted(it)[1]), "Энэ нь дунд өнцөг.", "That is the middle angle.", "wrong-one")],
             (f"Гадаад өнцөг бүр $180^\\circ$-аас дотоод өнцгийг хассантай тэнцүү тул нийлбэр нь $3 \\cdot 180 - 180 = 360$. Нэг хэсэг $360 \\div {sum(rt)} = {rat(k)}$. Асуусан өнцөг ${t} \\cdot {rat(k)} = {rat(e)}$ градусын гадаад өнцгийн хажууд байна: $180 - {rat(e)} = {rat(r)}$.", f"Each exterior angle is $180^\\circ$ minus the interior one, so their sum is $3 \\cdot 180 - 180 = 360$. One part is $360 \\div {sum(rt)} = {rat(k)}$. The angle we want is next to the exterior angle of ${t} \\cdot {rat(k)} = {rat(e)}$ degrees: $180 - {rat(e)} = {rat(r)}$."),
             ("Гурван гадаад өнцгийн нийлбэрийг дотоод өнцгүүдээр нь олоорой.", "Find the sum of the three exterior angles from the interior ones."), [f"Eq(180 - 360*{t}/{sum(rt)}, {S(r)})", f"Eq({'+'.join(S(v) for v in it)}, 180)"])


@G.kind("modelling", 2, [(28, 18, 20), (35, 24, 25), (33, 30, 14)])
def _(a, v, t):
    r = Q(v * t, 60)
    assert r.q == 1 and 2 * a < 90
    pts = {"A": (0, 0), "B": (6, 0), "T": meet((0, 0), a, (6, 0), 2 * a), "x": (11.5, 0)}
    assert abs(hypot(pts["T"][0] - 6, pts["T"][1]) - 6) < 1e-9
    other = Q(v, 60) * t * 2
    return P(f"Завь нуураар шулуун явахдаа $A$ цэгээс эргийн $T$ модыг явах чиглэлээсээ ${a}^\\circ$ өнцгөөр харав. ${t}$ минутын дараа $B$ цэгээс тэр модыг ${2*a}^\\circ$ өнцгөөр харав (зураг). Завины хурд ${v}$ км/ц бол $BT$ зай хэдэн км вэ?",
             f"A boat crosses a lake in a straight line. From $A$ a tree $T$ on the shore is seen at an angle of ${a}^\\circ$ to the direction of travel. After ${t}$ minutes, at $B$, it is seen at an angle of ${2*a}^\\circ$, as in the figure. The boat travels at ${v}$ km/h. How many km is the distance $BT$?",
             u(rat(r), "км", "km"), [w(u(rat(other), "км", "km"), "Өнцөг хоёр дахин өссөн ч зай хоёр дахин болохгүй. $ABT$ гурвалжны өнцгүүдийг олоорой.", "The angle has doubled, but the distance has not. Find the angles of triangle $ABT$.", "double"), w(u(v, "км", "km"), "Энэ нь нэг цагт явах зай.", "That is the distance covered in an hour.", "unit"), w(u(dec(r / 2), "км", "km"), "Хоёрт хуваах шалтгаан алга. $AB$ ба $BT$-г харьцуулаарай.", "There is no reason to halve. Compare $AB$ and $BT$.", "half"), w(u(rat(r + 1), "км", "km"), "$AB$ зайг дахин тооцоолоорой.", "Work out the distance $AB$ again.", "arith")],
             (f"${2*a}^\\circ$ нь $ABT$ гурвалжны гадаад өнцөг тул $\\angle ATB = {2*a} - {a} = {a}^\\circ = \\angle A$. Тэнцүү өнцгийн эсрэг талууд тэнцүү: $BT = AB$. $AB = {v} \\cdot \\frac{{{t}}}{{60}} = {rat(r)}$ км.", f"${2*a}^\\circ$ is an exterior angle of triangle $ABT$, so $\\angle ATB = {2*a} - {a} = {a}^\\circ = \\angle A$. Sides opposite equal angles are equal: $BT = AB$. $AB = {v} \\cdot \\frac{{{t}}}{{60}} = {rat(r)}$ km."),
             ("$ABT$ гурвалжинд $T$ оройн өнцөг хэд вэ?", "How large is the angle at $T$ in triangle $ABT$?"), [f"Eq({2*a} - {a}, {a})", f"Eq(Rational({v}*{t}, 60), {S(r)})"],
             fig=geo_fig(pts, [seg("A", "x"), seg("A", "T"), seg("B", "T"), ang("A", "x", "T", f"{a}°"), ang("B", "x", "T", f"{2*a}°")], show="ABT", height=170))


@G.kind("figure", 2, [(64, 3), (48, 2), (80, 4)])
def _(p, k):
    L = [Q(p, 2 ** i) for i in range(k + 1)]
    r = sum(L)
    T = [(0, 0), (9, 0), (3.2, 6.6)]
    pts, ob = {}, []
    for i in range(k + 1):
        for j, q in enumerate(T):
            pts[f"p{i}{j}"] = q
        ob.append(polygon(*[f"p{i}{j}" for j in range(3)]))
        T = [((T[j][0] + T[(j + 1) % 3][0]) / 2, (T[j][1] + T[(j + 1) % 3][1]) / 2) for j in range(3)]
    ch = " + ".join(rat(v) for v in L)
    return P(f"Гадна талын гурвалжны периметр ${p}$ см. Талуудынх нь дундаж цэгүүдийг холбож шинэ гурвалжин, түүний дундаж цэгүүдийг холбож дараагийнхыг гэх мэтээр зурагт үзүүлснээр зурав. Зургийн бүх хэрчмийн нийт урт хэдэн см вэ?", f"The outer triangle has perimeter ${p}$ cm. The midpoints of its sides are joined to make a new triangle, the midpoints of that one are joined to make the next, and so on, as the figure shows. How many cm is the total length of all the lines in the figure?",
             u(rat(r), "см", "cm"), [w(u(rat(r - p), "см", "cm"), "Гадна талын гурвалжныг нэмээгүй байна.", "The outer triangle is left out.", "missing"), w(u(rat(r - L[-1]), "см", "cm"), "Хамгийн дотор талын гурвалжныг нэмээгүй байна.", "The innermost triangle is left out.", "missing"), w(u(2 * p, "см", "cm"), "Нийлбэр $2$ дахин периметрт ойртоно, гэхдээ хүрэхгүй.", "The sum gets close to twice the perimeter but does not reach it.", "limit"), w(u((k + 1) * p, "см", "cm"), "Дотор талын гурвалжнууд гадна талынхтай ижил периметртэй биш.", "The inner triangles do not have the same perimeter as the outer one.", "same")],
             (f"Дундаж шугам гурав дахь талын хагастай тэнцүү тул дараагийн гурвалжин бүрийн периметр хоёр дахин бага. Зурагт ${k + 1}$ гурвалжин бий: ${ch} = {rat(r)}$ см.", f"A midsegment is half of the third side, so each new triangle has half the perimeter of the one before. The figure has ${k + 1}$ such triangles, one inside another: ${ch} = {rat(r)}$ cm."),
             ("Дундаж цэгүүдийг холбосон гурвалжны тал бүр ямар урттай вэ?", "How long is each side of the triangle made by joining the midpoints?"), [f"Eq({'+'.join(f'Rational({p},{2**i})' for i in range(k + 1))}, {S(r)})"], fig=geo_fig(pts, ob, height=170 if k < 4 else 260))


@G.kind("find-the-mistake", 3, [(12, 16, 20), (10, 14, 18), (18, 20, 26)])
def _(ab, ac, bc):
    bad, r = Q(ab + ac, 2) + 2 * bc, Q(ab + ac, 2) + Q(3 * bc, 2)
    x = (ab ** 2 + bc ** 2 - ac ** 2) / (2 * bc)
    T = {"B": (0, 0), "C": (bc, 0), "A": (x, (ab * ab - x * x) ** .5)}
    T["M"], T["N"] = tuple((p + q) / 2 for p, q in zip(T["A"], T["B"])), tuple((p + q) / 2 for p, q in zip(T["A"], T["C"]))
    h = Q(ab + ac, 2)
    return P(f"$M$ ба $N$ нь $ABC$ гурвалжны $AB = {ab}$, $AC = {ac}$ талуудын дундаж цэг. Тэмүүлэн дундаж шугамыг $MN = BC$ гэж буруу бодоод $MBCN$ дөрвөн өнцөгтийн периметрийг {n(bad)} гэж олжээ. Зөв периметрийг олоорой.", f"$M$ and $N$ are the midpoints of the sides $AB = {ab}$ and $AC = {ac}$ of triangle $ABC$. Temuulen wrongly took the midsegment to be $MN = BC$ and found the perimeter of quadrilateral $MBCN$ to be {n(bad)}. Find the correct perimeter.",
             n(r), [w(n(bc), "Энэ нь $BC$ талын урт.", "That is the length of $BC$.", "halfway"), w(n(bad / 2), "Бүх периметрийг хагасалжээ. Зөвхөн $MN$ буруу байсан.", "The whole perimeter was halved. Only $MN$ was wrong.", "all-half"), w(n(bad - bc), "$MN$-ийг бүрмөсөн хасжээ. Зөв $MN$-ийг нь тавих ёстой.", "$MN$ was removed altogether. Put in its correct length.", "missing"), w(n(ab + ac + bc), "Энэ нь $ABC$ гурвалжны периметр.", "That is the perimeter of triangle $ABC$.", "whole")],
             (f"$MB + NC = {ab // 2} + {ac // 2} = {rat(h)}$. Тэмүүлэнгийнхээр ${rat(h)} + 2 \\cdot BC = {rat(bad)}$ тул $BC = {bc}$. Үнэндээ $MN = {bc} \\div 2 = {bc // 2}$. Зөв периметр ${rat(h)} + {bc} + {bc // 2} = {rat(r)}$.", f"$MB + NC = {ab // 2} + {ac // 2} = {rat(h)}$. Temuulen had ${rat(h)} + 2 \\cdot BC = {rat(bad)}$, so $BC = {bc}$. In fact $MN = {bc} \\div 2 = {bc // 2}$. The correct perimeter is ${rat(h)} + {bc} + {bc // 2} = {rat(r)}$."),
             ("Эхлээд Тэмүүлэнгийн буруу нийлбэрээс $BC$-г олоорой.", "First find $BC$ from Temuulen's wrong sum."), [f"Eq({S(h)} + 2*{bc}, {S(bad)})", f"Eq({S(h)} + {bc} + Rational({bc}, 2), {S(r)})", f"{ab} + {ac} > {bc}"],
             fig=geo_fig(T, [seg("A", "B"), seg("A", "C"), seg("B", "C"), seg("M", "N")], show="ABCMN", height=160))


@G.kind("figure", 3, [(30, 120), (90, 150), (60, 90)])
def _(p, q):
    lo, hi = 180 - q, 180 - p
    f = lambda a, b, s="<": f"${a} {s} z {s} {b}$"
    X = (0, 180)
    return P("$x$ ба $y$ нь гурвалжны хоёр өнцгийн градусын хэмжээ. $(x,\\ y)$ цэг зурагт будсан мужийн дотор, хил дээр биш, оршино. Гурав дахь өнцөг $z^\\circ$ бол $z$-ийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.", "Two angles of a triangle measure $x$ and $y$ degrees. The point $(x,\\ y)$ lies inside the shaded region of the figure, not on its boundary. The third angle is $z^\\circ$. Write all possible values of $z$ as a double inequality.",
             f(lo, hi), [w(f(p, q), "Энэ нь $x + y$ нийлбэрийн хязгаар. $z$-г түүнээс олоорой.", "Those are the bounds of the sum $x + y$. Find $z$ from it.", "halfway") if (p, q) != (lo, hi) else w(f(0, q), "Муж зүүн доод хилтэй.", "The region has a lower boundary too.", "lower"), w(f(0, hi), "Мужийн дээд хилийг тооцоогүй байна.", "The upper boundary of the region is left out.", "one-side"), w(f(lo, 180), "Мужийн доод хилийг тооцоогүй байна.", "The lower boundary of the region is left out.", "one-side"), w(f(lo, hi, "\\le"), "Хил орохгүй гэж өгсөн.", "The boundary is not included.", "endpoint")],
             (f"Мужийн хилүүд $x + y = {p}$ ба $x + y = {q}$ тул ${p} < x + y < {q}$. $z = 180 - (x + y)$ тул {f(lo, hi)}.", f"The slanted boundaries are $x + y = {p}$ and $x + y = {q}$, so ${p} < x + y < {q}$. Since $z = 180 - (x + y)$, {f(lo, hi)}."),
             ("Ташуу хил бүр дээр $x + y$ хэдтэй тэнцүү вэ?", "What does $x + y$ equal on each slanted boundary?"), [f"Eq(180 - {q}, {lo})", f"Eq(180 - {p}, {hi})"],
             fig=plane(x=X, y=X, xStep=30, yStep=30, regions=[region(X, X, [(-1, -1, -p), (1, 1, q)])], paths=[[(0, p), (p, 0)], [(0, q), (q, 0)]]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Параллелограмм ба хосолмол бодлого", "Parallelograms and mixed problems"),
         ("Гурвалжныг талынх нь дундаж цэгийг тойруулан $180^\\circ$ эргүүлэхэд параллелограмм гарна. Эсрэг талууд тэнцүү ба параллель.", "Turning a triangle $180^\\circ$ about the midpoint of a side completes a parallelogram. Its opposite sides are equal and parallel."),
         ("Параллелограммын чанарыг хөдөлгөөн, тэгшитгэл, тоололтой хослуулж хэрэглэх.", "Combine the properties of parallelograms with motions, equations and counting."),
         ("Параллелограммын эсрэг талууд тэнцүү, хөрш хоёр өнцөг нийлээд $180^\\circ$, диагоналиуд нэг нэгнээ хагасална.", "In a parallelogram opposite sides are equal, neighbouring angles add up to $180^\\circ$ and the diagonals bisect each other."))


@H.kind("multi-step", 2, [("all", 23), ("back", 140), ("side", 96, 26)])
def _(k, v, one=None):
    intro = ("$ABC$ гурвалжныг нэг талынх нь дундаж цэгийг тойруулан $180^\\circ$ эргүүлэхэд анхныхтайгаа хамт параллелограмм үүсгэнэ. Үүнийг гурван тал бүрийн хувьд тусад нь хийж, гурван параллелограмм гаргав.", "Triangle $ABC$ is turned $180^\\circ$ about the midpoint of one side, and together with the original it makes a parallelogram. This is done separately for each of the three sides, which gives three parallelograms.")
    why = ("Параллелограмм бүрт хоёр тал хоёр удаа орно: $2a + 2b$, $2b + 2c$, $2c + 2a$. Нийлбэр нь $4(a + b + c)$, өөрөөр хэлбэл гурвалжны периметрийг $4$ дахин авсантай тэнцүү.", "Each parallelogram uses two of the sides twice: $2a + 2b$, $2b + 2c$, $2c + 2a$. The sum is $4(a + b + c)$, that is, $4$ times the perimeter of the triangle.")
    hint = ("Гурвалжны талуудыг $a$, $b$, $c$ гээд параллелограмм бүрийн периметрийг бичээрэй.", "Call the sides of the triangle $a$, $b$, $c$ and write the perimeter of each parallelogram.")
    if k == "all":
        r = 4 * v
        return P(f"{intro[0]} Гурвалжны периметр ${v}$ см бол гурван параллелограммын периметрийн нийлбэр хэдэн см вэ?", f"{intro[1]} The perimeter of the triangle is ${v}$ cm. How many cm is the sum of the perimeters of the three parallelograms?",
                 u(r, "см", "cm"), [w(u(6 * v, "см", "cm"), "Нийтлэг тал параллелограммын дотор үлдэнэ, периметрт орохгүй.", "The shared side is inside the parallelogram and is not part of its perimeter.", "shared"), w(u(3 * v, "см", "cm"), "Параллелограммын периметр гурвалжныхтай тэнцүү биш.", "A parallelogram does not have the same perimeter as the triangle.", "same"), w(u(2 * v, "см", "cm"), "Тал бүр нэг параллелограммд хоёр удаа орж, хоёр параллелограммд таарна.", "Each side counts twice in a parallelogram, and in two parallelograms.", "half")],
                 (f"{why[0]} $4 \\cdot {v} = {r}$ см.", f"{why[1]} $4 \\cdot {v} = {r}$ cm."), hint, [f"Eq(2*(7+8)+2*(8+({v}-15))+2*(({v}-15)+7), {r})"])
    if k == "back":
        r = v // 4
        return P(f"{intro[0]} Гурван параллелограммын периметрийн нийлбэр ${v}$ см бол гурвалжны периметр хэдэн см вэ?", f"{intro[1]} The sum of the perimeters of the three parallelograms is ${v}$ cm. How many cm is the perimeter of the triangle?",
                 u(r, "см", "cm"), [w(u(v // 2, "см", "cm"), "Тал бүр нийлбэрт хоёр биш, дөрвөн удаа орно.", "Each side occurs four times in the sum, not twice.", "half"), w(u(rat(Q(v, 3)), "см", "cm"), "Энэ нь нэг параллелограммын дундаж периметр.", "That is the average perimeter of one parallelogram.", "average"), w(u(rat(Q(v, 6)), "см", "cm"), "Нийтлэг тал периметрт орохгүй.", "The shared side is not part of the perimeter.", "shared")],
                 (f"{why[0]} ${v} \\div 4 = {r}$ см.", f"{why[1]} ${v} \\div 4 = {r}$ cm."), hint, [f"Eq(2*(10+12)+2*(12+({r}-22))+2*(({r}-22)+10), {v})"])
    p, half = v // 4, one // 2
    r = p - half
    assert half > r > 0
    return P(f"{intro[0]} Периметрүүдийн нийлбэр ${v}$ см, нэг параллелограммын периметр ${one}$ см. Энэ параллелограммын дотор үлдсэн гурвалжны тал хэдэн см вэ?", f"{intro[1]} Their perimeters add up to ${v}$ cm, and one of the parallelograms has perimeter ${one}$ cm. How many cm long is the side of the triangle that lies inside this parallelogram?",
             u(r, "см", "cm"), [w(u(p, "см", "cm"), "Энэ нь гурвалжны бүтэн периметр.", "That is the whole perimeter of the triangle.", "halfway"), w(u(half, "см", "cm"), "Энэ нь нөгөө хоёр талын нийлбэр.", "That is the sum of the other two sides.", "halfway"), w(u(v // 2 - one, "см", "cm"), "Гурвалжны периметрийг нийлбэрээс $4$-т хувааж олно.", "Divide the sum by $4$ to get the perimeter of the triangle.", "half")],
             (f"{why[0]} Гурвалжны периметр ${v} \\div 4 = {p}$. Нөгөө хоёр тал ${one} \\div 2 = {half}$. Дотор үлдсэн тал ${p} - {half} = {r}$ см.", f"{why[1]} The triangle has perimeter ${v} \\div 4 = {p}$. The other two sides add up to ${one} \\div 2 = {half}$. The side inside is ${p} - {half} = {r}$ cm."), hint, [f"Eq(4*({half} + {r}), {v})", f"Eq(2*{half}, {one})"])


@H.kind("figure", 2, [((-4, 0), (-2, 3), (2, 4), (5, 1), "E"), ((-5, -2), (-5, 1), (-2, 4), (4, 3), "F"), ((-3, 1), (0, 3), (4, 2), (5, -2), "E")])
def _(a, b, c, e, wh):
    s = (a[0] + e[0], a[1] + e[1])
    im = lambda p: (s[0] - p[0], s[1] - p[1])
    hx = [a, b, c, e, im(b), im(c)]
    tn = [turn(hx[i], hx[(i + 1) % 6], hx[(i + 2) % 6]) for i in range(6)]
    assert all(t < 0 for t in tn), tn
    src, sn = (b, "B") if wh == "E" else (c, "C")
    r = im(src)
    wr = [w(pp(*((c[0] + e[0] - b[0], c[1] + e[1] - b[1]) if wh == "E" else (a[0] + c[0] - b[0], a[1] + c[1] - b[1]))), "Дөрвөн цэгээр параллелограмм гаргажээ. Энд эсрэг талууд $AB$ ба $DE$, $BC$ ба $EF$, $CD$ ба $FA$.", "That completes a parallelogram. Here the opposite sides are $AB$ and $DE$, $BC$ and $EF$, $CD$ and $FA$.", "wrong-pair"),
          w(pp(e[0] + b[0] - a[0], e[1] + b[1] - a[1]) if wh == "E" else pp(a[0] + c[0] - e[0], a[1] + c[1] - e[1]), "Шилжилтийг буруу чиглэлд хийжээ.", "The step was made in the wrong direction.", "sign"),
          w(pp(-src[0], -src[1]), f"Координатын эхийг тойруулан эргүүлжээ. Төв нь $AD$-ийн дундаж цэг.", "That turns about the origin. The centre is the midpoint of $AD$.", "centre"), w(pp(*(im(c) if wh == "E" else im(b))), f"Энэ нь нөгөө оройн координат.", "Those are the coordinates of the other missing vertex.", "wrong-one")]
    return P(f"$ABCDEF$ зургаан өнцөгтийн эсрэг талууд ($AB$ ба $DE$, $BC$ ба $EF$, $CD$ ба $FA$) тэнцүү ба параллель. Зурагт $A$, $B$, $C$, $D$ оройг өгөв. ${wh}$ оройн координатыг олоорой.", f"In the hexagon $ABCDEF$ opposite sides ($AB$ and $DE$, $BC$ and $EF$, $CD$ and $FA$) are equal and parallel. The figure shows the vertices $A$, $B$, $C$, $D$. Find the coordinates of ${wh}$.",
             pp(*r), wr, (f"Эсрэг талууд тэнцүү ба параллель тул зургаан өнцөгт $180^\\circ$ эргүүлэхэд өөр дээрээ бууна. $A$ нь $D$-д очих тул координатуудын нийлбэр үргэлж ${pt(*s)}$. ${sn}{pt(*src)}$ нь ${wh}$-д очно: ${wh}{pt(*r)}$.", f"Opposite sides are equal and parallel, so the hexagon fits onto itself after a half turn. $A$ goes to $D$, so the coordinates of opposite vertices always add up to ${pt(*s)}$. ${sn}{pt(*src)}$ goes to ${wh}$: ${wh}{pt(*r)}$."),
             ("Зургаан өнцөгт ямар цэгийг тойруулахад өөр дээрээ буух вэ? $A$ хаана очих вэ?", "About what point does the hexagon turn onto itself? Where does $A$ go?"),
             [f"Eq({r[0]} + ({src[0]}), {a[0]} + ({e[0]}))", f"Eq({r[1]} + ({src[1]}), {a[1]} + ({e[1]}))", f"Eq(({im(b)[0]} - ({e[0]})), {a[0]} - ({b[0]}))"], fig=plane(paths=[[a, b, c, e]], points=[(*a, "A"), (*b, "B"), (*c, "C"), (*e, "D")]))


@H.kind("modelling", 2, [(25, 130), (20, 150), (30, 200)])
def _(s, W_):
    r = -(-W_ // s)
    h = 3 ** .5
    pts, ob = {}, []
    for i in range(4):
        pts |= {f"l{i}": (i, 0), f"t{i}": (i + .5, h / 2), f"b{i}": (i + .5, -h / 2)}
        ob.append(polygon(f"l{i}", f"b{i}", f"l{i + 1}", f"t{i}"))
    pts["l4"] = (4, 0)
    ob.append(ang("t0", "l0", "l1", "60°"))
    return P(f"Нугалдаг хаалга ${s}$ см талтай ижил ромбуудаас бүтнэ. Ромбууд эгнэж, оройгоороо холбогдсон. Зурагт эхний дөрвийг нь харуулав. Зураг масштабгүй. Дэлгэх үед ромбын дээд оройн өнцөг хамгийн ихдээ $60^\\circ$ болно. ${W_}$ см өргөн үүдийг бүрэн хаахад хамгийн цөөндөө хэдэн ромб хэрэгтэй вэ?",
             f"A folding gate is made of equal rhombuses with side ${s}$ cm. They stand in a row and are joined at their vertices. The figure shows the first four. It is not to scale. When the gate is opened out, the angle at the top of each rhombus is at most $60^\\circ$. What is the least number of rhombuses needed to close a doorway ${W_}$ cm wide?",
             n(r), [w(n(r - 1), f"Ийм хаалга ${(r - 1) * s}$ см хүртэл л дэлгэгдэнэ.", f"Such a gate opens only to ${(r - 1) * s}$ cm.", "round-down"), w(n(-(-W_ // (2 * s))), "Нэг ромбыг хоёр тал шиг өргөн гэж авчээ.", "One rhombus was taken to be as wide as two sides.", "double"), w(n(r + 1), "Үүнээс нэгээр цөөн ромбоор болно.", "One rhombus fewer is enough.", "off-one"), w(n(4), "Зурагт зөвхөн эхний дөрөв нь байна.", "The figure shows only the first four.", "figure")],
             (f"Дээд өнцөг $60^\\circ$, түүний хоёр тал тэнцүү тул хэвтээ диагональ адил талт гурвалжны тал болно: ${s}$ см. $n$ ромб ${s}n$ см хаана. ${s}n \\ge {W_}$ байх хамгийн бага бүхэл тоо $n = {r}$.", f"The top angle is $60^\\circ$ and its two sides are equal, so the horizontal diagonal is a side of an equilateral triangle: ${s}$ cm. Then $n$ rhombuses cover ${s}n$ cm. The least whole number with ${s}n \\ge {W_}$ is $n = {r}$."),
             ("Дээд өнцөг нь $60^\\circ$ үед хэвтээ диагональ ромбын талтай ямар харьцаатай вэ?", "When the top angle is $60^\\circ$, how does the horizontal diagonal compare with the side?"), [f"{s}*{r} >= {W_}", f"{s}*({r} - 1) < {W_}"], fig=geo_fig(pts, ob, height=190))


@H.kind("explain", 2, [1, 2, 3])
def _(i):
    rows = lambda k, miss: [["$1$", ("$\\angle A = \\angle C = x$, $\\angle B = \\angle D = y$")], ["$2$", "$?$" if miss == 2 else "$2x + 2y = 360^\\circ$"], ["$3$", "$?$" if miss == 3 else "$x + y = 180^\\circ$"], ["$4$", ("$AD \\parallel BC$, учир нь $\\angle A$, $\\angle B$ нэг талын дотоод өнцөг", "$AD \\parallel BC$, because $\\angle A$ and $\\angle B$ are co-interior angles")[k] if miss != 4 else ("$?$, учир нь $\\angle A$, $\\angle B$ нэг талын дотоод өнцөг", "$?$, because $\\angle A$ and $\\angle B$ are co-interior angles")[k]]]
    miss = {1: 3, 2: 2, 3: 4}[i]
    tb = lambda k, h: table(h, rows(k, miss))
    enq = {3: "Write the equation that belongs in place of the question mark, in terms of $x$ and $y$ in its simplest form", 2: "Write the equation that belongs in place of the question mark, in terms of $x$ and $y$ with like terms collected", 4: "Write the two parallel sides that belong in place of the question mark, with the sign $\\parallel$"}[miss]
    mnq = {3: "Асуултын тэмдгийн оронд байх тэгшитгэлийг $x$, $y$-ээр хамгийн хялбар хэлбэрээр бичээрэй", 2: "Асуултын тэмдгийн оронд байх тэгшитгэлийг $x$, $y$-ээр, төсөөтэй гишүүдийг нь нэгтгэж бичээрэй", 4: "Асуултын тэмдгийн оронд байх параллель хоёр талыг $\\parallel$ тэмдгээр бичээрэй"}[miss]
    ans = {3: "$x + y = 180^\\circ$", 2: "$2x + 2y = 360^\\circ$", 4: "$AD \\parallel BC$"}[miss]
    wr = {3: [w("$x + y = 360^\\circ$", "Зүүн талыг $2$-т хуваасан бол баруун талыг бас хуваана.", "If the left side is divided by $2$, the right side is divided too.", "one-side"), w("$x = y$", "Хөрш өнцгүүд тэнцүү байх албагүй.", "Neighbouring angles need not be equal.", "equal"), w("$x + y = 90^\\circ$", "$360 \\div 2$ хэд вэ?", "What is $360 \\div 2$?", "arith")],
          2: [w("$2x + 2y = 180^\\circ$", "$180^\\circ$ нь гурвалжны өнцгийн нийлбэр. Дөрвөн өнцөгт хоёр гурвалжинд хуваагдана.", "$180^\\circ$ is the angle sum of a triangle. A quadrilateral is made of two triangles.", "sum"), w("$x + y = 360^\\circ$", "Дөрвөн өнцгийг бүгдийг нэмэх ёстой.", "All four angles must be added.", "missing"), w("$2x = 2y$", "Энэ нь өгсөн нөхцөлөөс гарахгүй.", "That does not follow from what is given.", "equal")],
          4: [w("$AB \\parallel DC$", "$\\angle A$, $\\angle B$ өнцгийн нийтлэг тал $AB$ нь огтлогч. Түүний огтолсон хоёр тал параллель.", "The angles $\\angle A$ and $\\angle B$ share the side $AB$, so $AB$ is the transversal. The two sides it cuts are parallel.", "transversal"), w("$AC \\parallel BD$", "Эдгээр нь диагоналиуд, огтлолцдог.", "Those are the diagonals, and they cross.", "diagonal"), w("$AB \\parallel BC$", "Нэг оройтой хоёр тал параллель байж чадахгүй.", "Two sides with a common vertex cannot be parallel.", "common")]}[miss]
    why = {3: ("$2x + 2y = 360^\\circ$ тэнцэтгэлийн хоёр талыг $2$-т хуваана: $x + y = 180^\\circ$. Энэ нь $4$ дүгээр мөрд хэрэгтэй.", "Divide both sides of $2x + 2y = 360^\\circ$ by $2$: $x + y = 180^\\circ$. This is what line $4$ needs."), 2: ("Дөрвөн өнцөгтийн өнцгийн нийлбэр $360^\\circ$: $x + y + x + y = 360^\\circ$, өөрөөр хэлбэл $2x + 2y = 360^\\circ$.", "The angles of a quadrilateral add up to $360^\\circ$: $x + y + x + y = 360^\\circ$, that is, $2x + 2y = 360^\\circ$."),
           4: ("$\\angle A$ ба $\\angle B$ нь $AB$ огтлогчийн нэг талд байх ба нийлбэр нь $180^\\circ$. Иймд $AB$-ийн огтолсон $AD$ ба $BC$ шулуун параллель.", "$\\angle A$ and $\\angle B$ lie on the same side of the transversal $AB$ and add up to $180^\\circ$. So the lines $AD$ and $BC$ that $AB$ cuts are parallel.")}[miss]
    chk = {3: ["Eq(360/2, 180)"], 2: ["Eq(2*70 + 2*110, 360)"], 4: ["Eq(70 + (360 - 2*70)/2, 180)"]}[miss]
    return P(f"$ABCD$ дөрвөн өнцөгтийн эсрэг өнцгүүд тэнцүү. $ABCD$ параллелограмм болохыг баталж байна. {mnq}.{tb(0, ['мөр', 'баталгаа'])}", f"In the quadrilateral $ABCD$ opposite angles are equal. The table is part of a proof that $ABCD$ is a parallelogram. {enq}.{tb(1, ['line', 'proof'])}",
             ans, wr, why, {3: ("Өмнөх мөрийн тэгшитгэлийг хялбарчлаарай.", "Make the line before it simpler."), 2: ("Дөрвөн өнцгийг бүгдийг нэмээрэй.", "Add all four angles."), 4: ("$\\angle A$ ба $\\angle B$ өнцгийн нийтлэг тал аль нь вэ?", "What side do the angles $\\angle A$ and $\\angle B$ share?")}[miss], chk)


@H.kind("reverse", 3, [(2, 1, 4, 20), (3, 2, 6, 24), (Q(1, 2), -1, 2, 20)])
def _(m, b, h, ar):
    m = Q(m)
    gap = Q(ar, h)
    v = gap * m
    p, q = b - v, b + v
    for t in (p, q):
        c = [((0 - b) / m, 0), ((0 - t) / m, 0), ((h - t) / m, h), ((h - b) / m, h)]
        assert poly_area([(float(x), float(y)) for x, y in c]) == ar
    return P(f"$y = {lin(m, b)}$, $y = {lin(m, 0)} + b$, $y = 0$, $y = {h}$ дөрвөн шулуун ${ar}$ квадрат нэгж талбайтай параллелограммыг хүрээлнэ. $b$-ийн бүх утгыг олоорой.", f"The four lines $y = {lin(m, b)}$, $y = {lin(m, 0)} + b$, $y = 0$ and $y = {h}$ enclose a parallelogram with area ${ar}$ square units. Find all values of $b$.",
             two("b", p, q), [(f"$b = {rat(q)}$", "one-only"), (f"$b = {rat(p)}$", "one-only"), w(two("b", b - gap, b + gap), "Энэ нь хэвтээ зайг $b$-ийн зөрүү гэж авсан хариу. Налалтыг бас тооцоорой.", "That takes the horizontal gap for the change in $b$. Use the slope too.", "slope"), w(two("b", -v, v), f"Өгсөн шулууны сул гишүүнээс буюу ${b}$ тооноос эхэлж тоолоорой.", f"Count from the constant term ${b}$ of the given line.", "start")],
             (f"Өндөр ${h}$ тул хэвтээ суурь ${ar} \\div {h} = {rat(gap)}$. Налалт ${rat(m)}$ тул $x$ тэнхлэгийн дагуу ${rat(gap)}$ зайтай параллель шулуунуудын $b$ нь ${rat(gap)} \\cdot {rat(m)} = {rat(v)}$ зөрнө. $b = {b} + {rat(v)} = {rat(q)}$ эсвэл $b = {b} - {rat(v)} = {rat(p)}$.", f"The height is ${h}$, so the horizontal base is ${ar} \\div {h} = {rat(gap)}$. The slope is ${rat(m)}$, so parallel lines ${rat(gap)}$ apart along the $x$-axis differ in $b$ by ${rat(gap)} \\cdot {rat(m)} = {rat(v)}$. So $b = {b} + {rat(v)} = {rat(q)}$ or $b = {b} - {rat(v)} = {rat(p)}$."),
             ("Параллелограммын өндөр нь хэд вэ? Эндээс хэвтээ суурийг олоорой.", "What is the height of the parallelogram? Use it to find the horizontal base."), [f"Eq(Abs({S(p)} - ({b}))/{S(m)}*{h}, {ar})", f"Eq(Abs({S(q)} - ({b}))/{S(m)}*{h}, {ar})"])


@H.kind("figure", 3, [(4, 5, 6, 15), (3, 5, 7, 20), (6, 4, 5, 31)])
def _(a, b, c, k):
    # a along the row, b = left side, c = the other side
    x = (a * a + b * b - c * c) / (2 * a)
    y = (b * b - x * x) ** .5
    A0, B0, C0 = (0, 0), (a, 0), (x, y)
    outline = lambda m: m * a + (2 * b if m % 2 == 0 else b + c)
    # count the outline by gluing: each new triangle adds two sides and hides one
    glue = [c if j % 2 == 1 else b for j in range(1, k)]
    assert k * (a + b + c) - 2 * sum(glue) == outline(k)
    r = outline(k)
    pts = {"A": A0, "B": B0, "C": C0, "E": (x + a, y), "D": (2 * a, 0)}
    pts |= {"u": (a / 2, -.13 * (y + 2)), "v": (x / 2 - .16 * (y + 1), y / 2 + .1), "z": ((a + x) / 2 + .02 * a, y / 2)}
    lab = {"u": a, "v": b}
    g = {"B": B0, "C": C0}
    dx, dy = C0[0] - B0[0], C0[1] - B0[1]
    L = hypot(dx, dy)
    pts["z"] = ((a + x) / 2 - .5, y / 2 - .25)
    even = k % 2 == 0
    end = (f"тэгш тул хоёр захад ${b}$ урттай тал үлдэнэ", f"even, so a side of length ${b}$ is left at both ends") if even else (f"сондгой тул захуудад ${b}$ ба ${c}$ урттай тал үлдэнэ", f"odd, so sides of length ${b}$ and ${c}$ are left at the ends")
    es = f"2 \\cdot {b}" if even else f"{b} + {c}"
    return P(f"${a}$ см, ${b}$ см, ${c}$ см талтай тэнцүү гурвалжнуудыг ээлжлэн $180^\\circ$ эргүүлж, зурагт үзүүлснээр эгнүүлэн наав. Зурагт эхний гурав нь байна. Ийм ${k}$ гурвалжнаас бүтсэн дүрсийн периметр хэдэн см вэ?", f"Congruent triangles with sides ${a}$ cm, ${b}$ cm and ${c}$ cm are joined in a row, every second one turned through $180^\\circ$, as in the figure. The figure shows the first three. How many cm is the perimeter of the shape made of ${k}$ such triangles?",
             u(r, "см", "cm"), [w(u(k * a + (b + c if even else 2 * b), "см", "cm"), "Баруун захад аль тал үлдэхийг шалгаарай.", "Check which side is left at the right end.", "parity"), w(u(k * (a + b + c), "см", "cm"), "Наасан талууд дотор үлдэнэ, периметрт орохгүй.", "The glued sides are inside and are not part of the perimeter.", "shared"), w(u(k * a, "см", "cm"), "Хоёр захын талыг нэмээгүй байна.", "The two end sides are left out.", "missing")],
             (f"Гурвалжин бүр дээд эсвэл доод ирмэгт нэг ${a}$ см тал өгнө: ${k} \\cdot {a} = {k * a}$. Гурвалжны тоо {end[0]}. Периметр ${k * a} + {es} = {r}$ см.", f"Every triangle gives one ${a}$ cm side to the top or the bottom edge: ${k} \\cdot {a} = {k * a}$. The number of triangles is {end[1]}. The perimeter is ${k * a} + {es} = {r}$ cm."),
             ("Хоёр ба гурван гурвалжны периметрийг эхэлж олоорой. Захын талууд юугаараа ялгаатай вэ?", "First find the perimeter for two and for three triangles. How do the end sides differ?"), [f"Eq({k}*({a}+{b}+{c}) - 2*({sum(glue)}), {r})", f"{a} + {b} > {c}"],
             fig=geo_fig(pts, [polygon("A", "B", "C"), polygon("B", "E", "C"), polygon("B", "D", "E"), note("u", a), note("v", b), note("z", c)], height=140))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Дүрсийг эргүүлж, тусгаж үзээрэй. Өгөөгүй хэмжээ хэрэггүй байж болно.", "Try turning or reflecting the figure. A size that is not given may not be needed."),
         ("Хэд хэдэн хөдөлгөөнийг нэгтгэж, өөрчлөгдөхгүй зүйлийг олох.", "Combine several motions and find what stays the same."),
         ("$X$, $Y$ хоёр цэг нэг нь нөгөөгөө $P$ цэгийг тойруулан $180^\\circ$ эргүүлэхэд гардаг бол $P$ нь $XY$-ийн дундаж цэг.", "If a turn of $180^\\circ$ about $P$ takes $X$ to $Y$, then $P$ is the midpoint of $XY$."))


@X.kind("figure", 3, [((1, 2), (3, -1), (3, -1), 10), ((-2, 1), (1, 4), (-1, -3), 9), ((3, -2), (-2, -4), (-4, 3), 12)])
def _(a, p, v, k):
    b = (a[0] + v[0], a[1] + v[1])
    q = p
    for i in range(k):
        c = b if i % 2 else a
        q = (2 * c[0] - q[0], 2 * c[1] - q[1])
    m = k // 2  # pairs of turns
    e = (p[0] + 2 * m * v[0], p[1] + 2 * m * v[1])  # after the last full pair
    assert q == ((2 * a[0] - e[0], 2 * a[1] - e[1]) if k % 2 else e) and b != p
    s = (e[0] - p[0], e[1] - p[1])
    odd = k % 2 == 1
    last = (f"Сүүлийн, ${k}$ дэх эргүүлэлт $A$-г тойрсон. Түүнийг буцаавал ${k - 1}$ эргүүлэлтийн дараах цэг ${pt(*e)}$ болно. ", f"The last turn, number ${k}$, was about $A$. Undo it: after ${k - 1}$ turns the point was ${pt(*e)}$. ") if odd else ("", "")
    return P(f"Зурагт өгсөн $P$ цэгийг эхлээд $A$ цэгийг, дараа нь зурагт байхгүй $B$ цэгийг, дахин $A$-г, дахин $B$-г гэх мэтээр ээлжлэн тойруулж, алхам бүрд $180^\\circ$ эргүүлэв. ${k}$ эргүүлэлтийн дараа цэг ${pt(*q)}$ байрлалд очжээ. $B$ цэгийн координатыг олоорой.",
             f"The point $P$ in the figure is turned $180^\\circ$ about $A$, then the result is turned in the same way about a point $B$ that is not shown, then again about $A$, again about $B$, and so on in turn. After ${k}$ turns the point is at ${pt(*q)}$. Find the coordinates of $B$.",
             pp(*b), [w(pp(a[0] + 2 * v[0], a[1] + 2 * v[1]), "Хоёр эргүүлэлт цэгийг $AB$-ийн уртаар биш, түүнээс $2$ дахин хол зөөнө.", "Two turns move the point by twice the length of $AB$, not by $AB$.", "double"),
                      w(pp(a[0] - v[0], a[1] - v[1]), "Чиглэл эсрэгээрээ байна. Эхний хоёр эргүүлэлтийг хийж шалгаарай.", "The direction is opposite. Do the first two turns and check.", "sign"),
                      w(pp(*v), "Энэ нь $A$-аас $B$ хүрэх шилжилт. Түүнийг $A$ цэгээс эхлүүлээрэй.", "That is the step from $A$ to $B$. Start it from the point $A$.", "halfway")],
             (f"$A(a,\\ c)$, $B(b,\\ d)$ гэвэл эхний координат $x \\to 2a - x \\to 2b - 2a + x$ болно. Хоёр эргүүлэлт бүр $x$-д $2(b - a)$, $y$-д $2(d - c)$ нэмнэ. {last[0]}${2 * m}$ эргүүлэлт буюу ${m}$ хос цэгийг $x$-ээр ${s[0]}$, $y$-ээр ${s[1]}$ зөөсөн тул $b - a = {_b(s[0])} \\div {2 * m} = {v[0]}$, $d - c = {_b(s[1])} \\div {2 * m} = {v[1]}$. Иймд $B{pt(*b)}$.",
              f"Let $A(a,\\ c)$ and $B(b,\\ d)$. The first coordinate goes $x \\to 2a - x \\to 2b - 2a + x$. Every two turns add $2(b - a)$ to $x$ and $2(d - c)$ to $y$. {last[1]}The ${2 * m}$ turns, ${m}$ pairs, moved the point by ${s[0]}$ in $x$ and by ${s[1]}$ in $y$, so $b - a = {_b(s[0])} \\div {2 * m} = {v[0]}$ and $d - c = {_b(s[1])} \\div {2 * m} = {v[1]}$. So $B{pt(*b)}$."),
             ("Эхний хоёр эргүүлэлтийг нийлүүлбэл ямар хөдөлгөөн гарах вэ?", "What single motion do the first two turns make together?"),
             [f"Eq({p[i]} + {2 * m}*(({b[i]}) - ({a[i]})), {f'2*({a[i]}) - ({q[i]})' if odd else q[i]})" for i in (0, 1)], fig=plane(points=[(*p, "P"), (*a, "A")]))


PG = {3: ("адил талт гурвалжин", "an equilateral triangle"), 6: ("зөв зургаан өнцөгт", "a regular hexagon"), 8: ("зөв найман өнцөгт", "a regular octagon")}


@X.kind("figure", 3, [(6, 120, 54, 17), (3, 120, 45, 25), (8, 90, 56, 12)])
def _(m, t, ar, off):
    k = 360 // t
    r = Q(ar, k)
    assert m % k == 0
    V = [ray((0, 0), 90 + 360 * i / m, 3) for i in range(m)]
    # cut the polygon by the two rays
    def hit(a):
        for i in range(m):
            p, q = V[i], V[(i + 1) % m]
            e = degrees(atan2(q[1] - p[1], q[0] - p[0]))
            z = meet((0, 0), a, p, e)
            if z[0] * cos(radians(a)) + z[1] * sin(radians(a)) > 0 and min(p[0], q[0]) - 1e-9 <= z[0] <= max(p[0], q[0]) + 1e-9 and min(p[1], q[1]) - 1e-9 <= z[1] <= max(p[1], q[1]) + 1e-9:
                return z
    a0, a1 = -off, -off + t
    ins = [v for g, v in sorted(((degrees(atan2(v[1], v[0])) - a0) % 360, v) for v in V) if 0 < g < t]
    cut = [(0, 0), hit(a0), *ins, hit(a1)]
    assert abs(poly_area(cut) / poly_area(V) - 1 / k) < 1e-9
    pts = {"O": (0, 0), **{f"v{i}": v for i, v in enumerate(V)}, **{f"c{i}": v for i, v in enumerate(cut)}, "p": ray((0, 0), a0, 3.9), "q": ray((0, 0), a1, 3.9)}
    ob = [polygon(*[f"c{i}" for i in range(len(cut))], fill=True), polygon(*[f"v{i}" for i in range(m)]), seg("O", "p"), seg("O", "q"), ang("O", "p", "q", f"{t}°", right=False)]
    nm = PG[m]
    return P(f"Зурагт {nm[0]} байна, талбай нь ${ar}$ см². ${t}^\\circ$ өнцгийн орой $O$ нь дүрсийн төвд байна. Өнцгийг ямар байрлалтай тавьсан нь мэдэгдэхгүй. Будсан хэсгийн талбай хэдэн см² вэ?", f"The figure shows {nm[1]} with area ${ar}$ cm². The vertex $O$ of an angle of ${t}^\\circ$ is at its centre. It is not known how the angle is turned. What is the area of the shaded part in cm²?",
             n(r), [w(n(Q(ar, 2)), "Будсан хэсэг дүрсийн хагасаас бага.", "The shaded part is less than half of the figure.", "half"), w(n(Q(ar, m)) if m != k else n(Q(ar, 6)), "Хэтэрхий бага. Будсан хэсгийг төвийг тойруулан эргүүлээд хэдэн ийм хэсэг бүтэн дүрсийг дүүргэхийг хараарай.", "Too small. Turn the shaded part about the centre and see how many copies fill the figure.", "count"), w(n(ar - r), "Энэ нь будаагүй хэсгийн талбай.", "That is the area of the part that is not shaded.", "rest"), w(n(Q(ar, k + 1)), "Хэдэн ижил хэсэг бүтэн дүрсийг дүүргэхийг дахин тоолоорой.", "Count again how many equal parts fill the figure.", "count")],
             (f"Дүрсийг төвийг нь тойруулан ${t}^\\circ$ эргүүлэхэд өөр дээрээ бууна. Будсан хэсгийг ${t}^\\circ$-аар дахин дахин эргүүлбэл ${k}$ тэнцүү хэсэг бүтэн дүрсийг давхцалгүй дүүргэнэ. Талбай ${ar} \\div {k} = {rat(r)}$ см².", f"A turn of ${t}^\\circ$ about the centre carries the figure onto itself. Turning the shaded part again and again by ${t}^\\circ$ gives ${k}$ congruent parts that fill the figure without overlap. The area is ${ar} \\div {k} = {rat(r)}$ cm²."),
             (f"Зургийг төвийг нь тойруулан ${t}^\\circ$ эргүүлэхэд юу өөрчлөгдөх вэ?", f"What changes when the picture is turned by ${t}^\\circ$ about the centre?"), [f"Eq({S(r)}*360/{t}, {ar})", f"Eq(Mod({m}*{t}, 360), 0)"], fig=geo_fig(pts, ob, show="O", height=190))


@X.kind("figure", 3, [(65, 62), (70, 52), (75, 50)])
def _(th, al):
    be = 180 - th - al
    r = 180 - 2 * th
    r = abs(r)
    O0, H1 = (0, 0), (4, 0)
    H2 = meet(O0, th, H1, 180 - al)
    # the first ray arrives at H1 making al with the mirror on the side away from O; the last leaves H2 making be on the far side
    inn, out = al, th + 180 + be + 0
    Xp = meet(H1, al, H2, th - be)
    pts = {"O": O0, "a": (8, 0), "b": ray(O0, th, 8), "K": H1, "L": H2, "p": None, "q": None}
    dirq = th - be if (Xp[0] - H2[0]) * cos(radians(th - be)) + (Xp[1] - H2[1]) * sin(radians(th - be)) > 0 else th - be + 180
    pts["q"] = ray(H2, dirq, hypot(Xp[0] - H2[0], Xp[1] - H2[1]) + 1.3)
    pts["p"] = ray(H1, al, hypot(Xp[0] - H1[0], Xp[1] - H1[1]) + 1.3)
    ax = (degrees(atan2(H1[1] - Xp[1], H1[0] - Xp[0])) - degrees(atan2(H2[1] - Xp[1], H2[0] - Xp[0]))) % 360
    ax = min(ax, 360 - ax)
    assert abs(ax - r) < 1e-6 and Xp[1] > 0, (ax, r)
    pts["X"] = Xp
    return P(f"$OA$ ба $OB$ толь ${th}^\\circ$ өнцөг үүсгэнэ. Гэрлийн туяа эхлээд $OA$, дараа нь $OB$ толинд ойв (зураг). Туяа толинд ирсэн өнцгөөрөө буцаж ойдог. Эхний ба сүүлийн туяаны хоорондох $x$ өнцөг хэдэн градус вэ?", f"The mirrors $OA$ and $OB$ make an angle of ${th}^\\circ$. A ray of light bounces first off $OA$ and then off $OB$, as in the figure. It leaves a mirror at the same angle to it at which it arrives. How many degrees is the angle $x$ between the first and the last part of the ray?",
             d(r), [w(d(th), "Энэ нь толинуудын хоорондох өнцөг.", "That is the angle between the mirrors.", "given"), w(d(180 - th), "Энэ нь туяаны толинуудтай үүсгэх хоёр өнцгийн нийлбэр.", "That is the sum of the two angles that the ray makes with the mirrors.", "halfway"), w(d(2 * th), "Энэ нь $x$-ийн хамар өнцөг.", "That angle and $x$ form a linear pair.", "supplement"), w(d(90 - th), "Гурвалжны хоёр өнцгийг дахин тооцоолоорой.", "Work out the two angles of the triangle again.", "arith")],
             (f"Туяа толинуудтай $a$, $b$ өнцөг үүсгэг. Толинуудын хоорондох гурвалжнаас $a + b = 180 - {th} = {180 - th}$. Туяаны үүсгэсэн гурвалжны өнцгүүд $180 - 2a$, $180 - 2b$, $x$. Иймд $x = 180 - (360 - 2(a + b)) = 2 \\cdot {180 - th} - 180 = {r}$. $a$, $b$-г тус тусад нь мэдэх шаардлагагүй.", f"Let the ray make angles $a$ and $b$ with the mirrors. The triangle between the mirrors gives $a + b = 180 - {th} = {180 - th}$. The triangle made by the ray has angles $180 - 2a$, $180 - 2b$ and $x$. So $x = 180 - (360 - 2(a + b)) = 2 \\cdot {180 - th} - 180 = {r}$. The separate values of $a$ and $b$ are not needed."),
             ("Туяаны толинуудтай үүсгэх өнцгийг $a$, $b$ гээд нийлбэрийг нь олоорой.", "Call the angles of the ray with the mirrors $a$ and $b$ and find their sum."), [f"Eq(180 - (180 - 2*{al}) - (180 - 2*{be}), {r})", f"Eq({al} + {be} + {th}, 180)"],
             fig=_mir(pts, th))


def _mir(pts, th):
    f = geo_fig(pts, [seg("O", "a"), seg("O", "b"), seg("p", "K", color="accent"), seg("K", "L", color="accent"), seg("L", "q", color="accent"), ang("O", "a", "b", f"{th}°"), ang("X", "K", "L", "x")], show=["O", "a", "b"], height=230)
    for p in f["geo"]["points"]:
        if p["id"] in "ab":
            p["label"] = p["id"].upper()
    return f


@X.kind("figure", 3, [(3, 1, 50), (2, 1, 45), (4, 3, 99)])
def _(a, h, k):
    pts4 = [(Q(0), Q(0)), (Q(a), Q(0)), (Q(a), Q(h)), (Q(0), Q(h))]  # A B C D
    for i in range(k):  # roll clockwise about the lowest right corner
        c = max((p for p in pts4 if p[1] == 0), key=lambda p: p[0])
        pts4 = [(c[0] + (p[1] - c[1]), c[1] - (p[0] - c[0])) for p in pts4]
        assert min(p[1] for p in pts4) == 0
    r = pts4[0]
    full, rest = divmod(k, 4)
    per = 2 * (a + h)
    one = {1: (a, a), 2: (2 * a + h, h), 3: (2 * a + 2 * h, 0)}[rest]
    assert r == (full * per + one[0], one[1])
    pos = {1: "1", 2: "2", 3: "3"}[rest]
    names_ = {1: ("$B$ оройг тойруулахад", "The turn about $B$ takes"), 2: ("$B$, дараа нь $C$ оройг тойруулахад", "The turns about $B$ and then $C$ take"), 3: ("$B$, $C$, $D$ оройг дараалан тойруулахад", "The turns about $B$, $C$ and $D$ take")}[rest]
    return P(f"Зурагт өгсөн $ABCD$ тэгш өнцөгтийг $x$ тэнхлэгийн дагуу баруун тийш гулсуулахгүйгээр өнхрүүлнэ. Нэг өнхрөлт нь баруун доод оройг тойрсон цагийн зүүний дагуу $90^\\circ$ эргүүлэлт. ${k}$ өнхрөлтийн дараа $A$ оройн координат ямар байх вэ?", f"The rectangle $ABCD$ in the figure rolls to the right along the $x$-axis without slipping. One roll is a turn of $90^\\circ$ clockwise about the lower right corner. What are the coordinates of the corner $A$ after ${k}$ rolls?",
             pp(*r), [w(pp(full * per, 0), f"Энэ нь ${4 * full}$ өнхрөлтийн дараах байрлал. Үлдсэн өнхрөлтийг хийгээрэй.", f"That is the position after ${4 * full}$ rolls. Do the remaining ones.", "rest"), w(pp((full + 1) * per, 0) if rest != 3 else pp(full * per + 2 * a + h, h), f"Энэ нь ${4 * full + (4 if rest != 3 else 2)}$ өнхрөлтийн дараах байрлал.", f"That is the position after ${4 * full + (4 if rest != 3 else 2)}$ rolls.", "count"), w(pp(k * a, 0), "Өнхрөлт бүрт өргөнөөр шилжихгүй: өргөн ба өндрөөр ээлжлэн шилжинэ.", "It does not move by its width in every roll: width and height take turns.", "width"), w(pp(one[0], one[1]), "Бүтэн тойргийн шилжилтийг нэмээгүй байна.", "The distance covered in the full rounds is left out.", "rounds")],
             (f"$4$ өнхрөлтөд тэгш өнцөгт анхны байрлалтайгаа ижил болж, периметрээрээ буюу ${per}$ нэгж шилжинэ. ${k} = 4 \\cdot {full} + {rest}$, ${full} \\cdot {per} = {full * per}$. Үлдсэн ${rest}$ өнхрөлт: {names_[0]} $A(0,\\ 0)$ нь {pp(*one)} цэгт очно. Иймд {pp(*r)}.", f"After $4$ rolls the rectangle stands as at the start, moved by its perimeter, ${per}$ units. ${k} = 4 \\cdot {full} + {rest}$ and ${full} \\cdot {per} = {full * per}$. That leaves ${rest}$. {names_[1]} $A(0,\\ 0)$ to {pp(*one)}. So the answer is {pp(*r)}."),
             ("Хэдэн өнхрөлтийн дараа тэгш өнцөгт дахин анхныхтайгаа ижил байрлах вэ? Тэр хооронд хэр хол явах вэ?", "After how many rolls does the rectangle stand as at the start again? How far has it moved by then?"), [f"Eq({k}, 4*{full} + {rest})", f"Eq({full}*2*({a} + {h}) + {one[0]}, {r[0]})"], fig=plane(x=(-1, 9), y=(-1, 5), paths=[loop((0, 0), (a, 0), (a, h), (0, h))], points=[(0, 0, "A"), (a, 0, "B"), (a, h, "C"), (0, h, "D")]))


PARTS = [A, B, C, D, E, FF, G, H, X]
