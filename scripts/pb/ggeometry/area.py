# -*- coding: utf-8 -*-
"""Geometry · Area and perimeter.

Skill: find the area and the perimeter of triangles, quadrilaterals, regular
polygons, circles and sectors, and of figures put together from them.
What goes wrong: a slanted side taken for the height, the half left out, a
diameter or a polygon's radius used in place of the radius or the apothem,
radii subtracted instead of areas, straight edges forgotten in the perimeter of
a sector, a similar-triangle rule used where the triangles only share a height.
Can do it: see the pieces in a figure, choose which to add and which to take
off, use one area in two ways to find a length, and share an area in a ratio.

Every figure is computed from the given lengths and is to scale unless its
statement says otherwise. Volumes and coordinates belong to later units.
"""
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin, sqrt, tan

from bank_kit import WHY, F, P, Part, Q, R, S, W, ang, arc, circle, dec, geo_fig, note, polygon, rat, seg, table

UNIT, PREFIX = "area-and-perimeter", "geo-ar"
TITLE = ("Талбай ба периметр", "Area & Perimeter")
BLURB = ("Гурвалжин, дөрвөн өнцөгт, зөв олон өнцөгт, дугуй, секторын талбай ба периметр; талбайг харьцаагаар хуваах, нийлмэл ба будсан дүрс.",
         "Areas and perimeters of triangles, quadrilaterals, regular polygons, circles and sectors, areas shared in a ratio, and composite and shaded figures.")
MASTERY = {
    "skill": ("Гурвалжин, дөрвөн өнцөгт, зөв олон өнцөгт, дугуй ба тэдгээрээс тогтсон дүрсийн талбай, периметрийг олно.",
              "Find areas and perimeters of triangles, quadrilaterals, regular polygons, circles and figures made of them."),
    "mistakes": [
        ("Налуу талыг өндөр гэж авах.", "Taking a slanted side for the height."),
        ("Гурвалжин, ромбын талбайд хагаслахаа мартах.", "Leaving out the half in the area of a triangle or a rhombus."),
        ("Диаметрийг радиусын, олон өнцөгтийн радиусыг апофемийн оронд хэрэглэх.", "Using a diameter for the radius, or the radius of a polygon for its apothem."),
        ("Цагирагт талбайн оронд радиусуудыг хасах.", "Subtracting the radii of a ring instead of the areas."),
        ("Секторын периметрт хоёр радиусыг нэмэхээ мартах.", "Forgetting the two radii in the perimeter of a sector."),
    ],
    "canDo": ("Нийлмэл дүрсийн хэсгүүдийг өөрөө олж нэмж хасна, нэг талбайг хоёр янзаар бичиж үл мэдэгдэх уртыг олно, талбайг өгсөн харьцаагаар хуваана.",
              "See the pieces of a composite figure and add or subtract them, write one area in two ways to find a length, and share an area in a given ratio."),
}
WHY.update({
    "slant": ("Налуу талыг өндөр гэж авчээ. Өндөр сууринд перпендикуляр байна.", "A slanted side was taken for the height. The height is perpendicular to the base."),
    "no-half": ("Хагаслахаа мартжээ. Энэ нь хариунаас хоёр дахин их.", "The half was left out. This is twice the answer."),
    "too-halved": ("Нэг удаа илүү хагасалжээ. Энэ нь хариуны хагас.", "It was halved once too often. This is half of the answer."),
    "one-of-two": ("Хоёр боломжтой. Нэгийг нь орхижээ.", "There are two possibilities. One is missing."),
    "wrong-word": ("Хэд хэдэн өөр дүрс зурж шалгаарай.", "Test it on several different figures."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def tm(c, u):
    """c times the symbol u: 3\\sqrt{2}, \\frac{9\\pi}{2}."""
    c = Q(c)
    a = "" if abs(c.p) == 1 else str(abs(c.p))
    t = f"{a}{u}" if c.q == 1 else F(f"{a}{u}", c.q)
    return ("-" if c < 0 else "") + t


def mix(*ts):
    """A sum of terms (coefficient, symbol): mix((25, "π"), (-48, "")) -> 25\\pi - 48; a number after √ is that root."""
    out = ""
    for c, u in ts:
        if c == 0:
            continue
        u = "\\pi" if u == "π" else R(u[1:]) if u else ""
        t = tm(abs(Q(c)), u) if u else rat(abs(Q(c)))
        out += (" - " if c < 0 else " + ") + t if out else ("-" if c < 0 else "") + t
    return out


def m(*ts):
    return f"${mix(*ts)}$"


def p_(c):
    return m((c, "π"))


def ch(*ts):
    """The same sum for sympy."""
    return "(" + "+".join(f"{S(c)}*{'pi' if u == 'π' else f'sqrt({u[1:]})' if u else '1'}" for c, u in ts) + ")"


def bi(t):
    return (t, t)


def tri(AB, AC, BC):
    """A, B, C with BC along the bottom, from the three sides."""
    AB, AC, BC = float(AB), float(AC), float(BC)
    assert AB + AC > BC and AB + BC > AC and AC + BC > AB, (AB, AC, BC)
    x = (AB * AB + BC * BC - AC * AC) / (2 * BC)
    return {"A": (x, sqrt(AB * AB - x * x)), "B": (0.0, 0.0), "C": (BC, 0.0)}


def on(p, q, t):
    t = float(t)
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def dist(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def near(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (float(a), float(b))


def area(*ps):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ps, ps[1:] + ps[:1]))) / 2


def cross(p, q, r, s):
    """Where the line pq meets the line rs."""
    a, b, c, e = q[0] - p[0], q[1] - p[1], s[0] - r[0], s[1] - r[1]
    t = ((r[0] - p[0]) * e - (r[1] - p[1]) * c) / (a * e - b * c)
    return (p[0] + a * t, p[1] + b * t)


def bow(c, r, a0, a1, k=36):
    """Points along an arc from a0 to a1 degrees, either way round."""
    return [(c[0] + r * cos(radians(a0 + (a1 - a0) * i / k)), c[1] + r * sin(radians(a0 + (a1 - a0) * i / k))) for i in range(k + 1)]


def ring(N, r, turn=0):
    return [(r * cos(radians(turn + 360 * i / N)), r * sin(radians(turn + 360 * i / N))) for i in range(N)]


def fig(pts, objs, show="", notes=(), height=190, w=9.0, h=5.0, free=()):
    """Points and radii in the problem's own units, shrunk evenly to the page.
    objs may hold ("fill", [(x, y), …], colour) for a shaded outline of any shape.
    notes: (p, q, side, text), text beside the middle of pq, on the left of p to q when side > 0. free: (x, y, text)."""
    pts, out = dict(pts), []
    for j, o in enumerate(objs):
        if isinstance(o, tuple):
            ids = [f"z{j}_{i}" for i in range(len(o[1]))]
            pts |= dict(zip(ids, o[1]))
            o = polygon(*ids, fill=o[2] if o[2] == "paper" else True, color="blue")
        out.append(dict(o))
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    for o in out:
        if o["kind"] == "circle":
            xs += [pts[o["at"]][0] - o["r"], pts[o["at"]][0] + o["r"]]
            ys += [pts[o["at"]][1] - o["r"], pts[o["at"]][1] + o["r"]]
        if o["kind"] == "arc":
            for x, y in bow(pts[o["at"]], o["r"], o["start"], o["end"]):
                xs.append(x), ys.append(y)
    k = min(w / max(max(xs) - min(xs), 1e-9), h / max(max(ys) - min(ys), 1e-9))
    for o in out:
        if "r" in o:
            o["r"] = round(o["r"] * k, 4)
    pts = {i: (x * k, y * k) for i, (x, y) in pts.items()}
    for j, (p, q, side, text) in enumerate(notes):
        a, b = pts[p], pts[q]
        L = dist(a, b) or 1
        o = side * (0.42 + 0.1 * (len(str(text)) - 1) * abs(b[1] - a[1]) / L)
        pts[f"n{j}"] = ((a[0] + b[0]) / 2 - (b[1] - a[1]) / L * o, (a[1] + b[1]) / 2 + (b[0] - a[0]) / L * o)
        out.append(note(f"n{j}", text))
    for j, (x, y, text) in enumerate(free):
        pts[f"f{j}"] = (x * k, y * k)
        out.append(note(f"f{j}", text))
    return geo_fig(pts, out, show=list(show), height=height)


def sides(*names, **kw):
    return [seg(s[0], s[1], **kw) for s in names]


def mid(*ps):
    return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Параллелограмм ба гурвалжин", "Parallelograms and triangles"),
         ("Өндрийг сууринд перпендикуляр авна. Хэрэгтэй бол Пифагорын теоремоор олно.", "The height is perpendicular to the base. Find it with the Pythagorean theorem when it is not given."),
         ("Параллелограмм, гурвалжны талбайг өндөр, өнцөг, талуудаар нь олох.", "Find the area of a parallelogram or a triangle from heights, angles and sides."),
         ("Нэг дүрсийн талбайг хоёр өөр суурь, өндрөөр бичиж тэнцүүлж болно.", "One area can be written with two different bases and heights, and the two are equal."))


@A.kind("figure", 1, [(20, 13, 5), (15, 10, 6), (12, 17, 8)])
def _(b, s, f):
    h = int(sqrt(s * s - f * f))
    assert h * h + f * f == s * s and f < b
    T = {"A": (0, 0), "B": (b, 0), "C": (b + f, h), "D": (f, h), "H": (f, 0)}
    return P(f"Зурагт $ABCD$ параллелограмм, $DH \\perp AB$, $AB = {b}$, $AD = {s}$, $AH = {f}$. Параллелограммын талбайг олоорой.",
             f"In the figure $ABCD$ is a parallelogram, $DH \\perp AB$, $AB = {b}$, $AD = {s}$ and $AH = {f}$. Find the area of the parallelogram.",
             n(b * h), [(n(b * s), "slant"), (n(Q(b * h, 2)), "too-halved", ("Энэ нь $ABD$ гурвалжны талбай. Параллелограмм хоёр дахин том.", "That is the area of triangle $ABD$. The parallelogram is twice as large.")), (n(b * f), "slant", ("$AH$ нь суурийн хэсэг. Өндөр нь $DH$.", "$AH$ is a part of the base. The height is $DH$."))],
             bi(f"$DH = {R(f'{s}^2 - {f}^2')} = {h}$, $S = {b} \\cdot {h} = {b*h}$."),
             ("$AHD$ гурвалжнаас $DH$-ийг олоорой.", "Find $DH$ from triangle $AHD$."), [f"Eq({b}*sqrt({s}**2-{f}**2), {b*h})"],
             fig=fig(T, [*sides("AB", "BC", "CD", "DA"), seg("D", "H", dashed=True), ang("H", "D", "B", right=True)], show="ABCDH", notes=[("A", "D", 1, s), ("A", "H", -1, f)]))


@A.kind("reverse", 2, [(4, 6, 60), (3, 5, 75), (5, 8, 120)])
def _(h1, h2, s):
    a, b = Q(s, h1), Q(s, h2)
    p = 2 * (a + b)
    assert a.q == b.q == 1 and h1 <= b and h2 <= a
    return P(f"Параллелограммын периметр ${p}$, өндрүүд нь ${h1}$ ба ${h2}$. Талбайг олоорой.", f"A parallelogram has perimeter ${p}$ and heights ${h1}$ and ${h2}$. Find its area.",
             n(s), [(n(a * b), "slant", ("Хоёр талыг хооронд нь үржүүлжээ. Талыг өөрийнх нь өндрөөр үржүүлнэ.", "The two sides were multiplied together. Multiply a side by its own height.")), (n(Q(s, 2)), "too-halved"), (n(h1 * h2), "halfway", ("Хоёр өндрийн үржвэр талбай болохгүй. Эхлээд талуудыг олоорой.", "The product of the two heights is not the area. Find the sides first."))],
             (f"Талуудыг $a$, $b$ гэе. ${h1}a = {h2}b$ ба $a + b = {p/2}$, эндээс $a = {a}$, $b = {b}$. $S = {h1} \\cdot {a} = {s}$.", f"Call the sides $a$ and $b$. ${h1}a = {h2}b$ and $a + b = {p/2}$, so $a = {a}$ and $b = {b}$. $S = {h1} \\cdot {a} = {s}$."),
             ("Талбайг хоёр янзаар бичээд тэнцүүлээрэй.", "Write the area in two ways and set them equal."), [f"Eq({h1}*{a}, {h2}*{b})", f"Eq(2*({a}+{b}), {p})", f"Eq({h1}*{a}, {s})"])


@A.kind("modelling", 2, [(12, 10, Q(1, 2), 30, "", 1), (10, 8, Q(1, 2), 45, R(2), 2), (14, 6, Q(1, 2), 60, R(3), 3)])
def _(a, b, k, x, u, r):
    s = tm(a * b * k, u) if u else rat(a * b * k)
    sn = {30: F(1, 2), 45: F(R(2), 2), 60: F(R(3), 2)}
    ar = {30: rat(Q(a * b, 2)), 45: tm(Q(a * b, 2), R(2)), 60: tm(Q(a * b, 2), R(3)), 135: ""}
    bad = lambda v: (f"${v}^\\circ$", "wrong-angle", (f"Хурц өнцөг ${v}^\\circ$ бол талбай ${ar[v]}$ см² болно.", f"With an acute angle of ${v}^\\circ$ the area would be ${ar[v]}$ cm²."))
    return P(f"Модон саваагаар хийсэн тэгш өнцөгт хүрээний талууд ${a}$ см ба ${b}$ см. Булангууд нь эргэдэг тул хүрээг хажуу тийш дарахад талбай нь ${s}$ см² параллелограмм болжээ. Түүний хурц өнцөг хэдэн градус вэ?",
             f"A rectangular frame made of wooden rods has sides ${a}$ cm and ${b}$ cm. Its corners can turn, so when it was pushed sideways it became a parallelogram with area ${s}$ cm². How many degrees is the acute angle of the parallelogram?",
             f"${x}^\\circ$", [(f"${180-x}^\\circ$", "obtuse", ("Энэ нь мохоо өнцөг.", "That is the obtuse angle.")), *[bad(v) for v in (30, 45, 60) if v != x]],
             (f"Хурц өнцгийг $\\alpha$ гэе. Өндөр ${b}\\sin\\alpha$ тул ${a} \\cdot {b}\\sin\\alpha = {s}$. Эндээс $\\sin\\alpha = {sn[x]}$, $\\alpha = {x}^\\circ$.", f"Let the acute angle be $\\alpha$. The height is ${b}\\sin\\alpha$, so ${a} \\cdot {b}\\sin\\alpha = {s}$. Then $\\sin\\alpha = {sn[x]}$ and $\\alpha = {x}^\\circ$."),
             ("Дарахад талуудын урт өөрчлөгдөхгүй, өндөр нь багасна.", "The sides keep their lengths. Only the height becomes smaller."), [f"Eq({a}*{b}*sin(pi*{x}/180), {S(a*b*k)}*sqrt({r}))"])


@A.kind("figure", 2, [(13, 14, 15), (17, 28, 25), (13, 21, 20)])
def _(c, a, b):
    x = Q(c * c + a * a - b * b, 2 * a)
    h = int(sqrt(c * c - x * x))
    assert x.q == 1 and h * h + x * x == c * c
    T = tri(c, b, a)
    T["H"] = (float(x), 0)
    near(T["A"][1], h)
    s = Q(a * h, 2)
    return P(f"Зурагт $AB = {c}$, $BC = {a}$, $AC = {b}$, $AH$ нь өндөр. $ABC$ гурвалжны талбайг олоорой.", f"In the figure $AB = {c}$, $BC = {a}$, $AC = {b}$ and $AH$ is a height. Find the area of triangle $ABC$.",
             n(s), [(n(Q(a * c, 2)), "slant", ("$AB$ талыг өндөр гэж авчээ. Өндөр нь $AH$.", "The side $AB$ was taken for the height. The height is $AH$.")), (n(2 * s), "no-half"), (n(h), "halfway", ("Энэ нь $AH$ өндрийн урт.", "That is the length of the height $AH$."))],
             (f"$BH = x$ гэе. ${c}^2 - x^2 = {b}^2 - ({a} - x)^2$, эндээс $x = {x}$, $AH = {R(f'{c}^2 - {x}^2')} = {h}$. $S = {F(1, 2)} \\cdot {a} \\cdot {h} = {s}$.", f"Let $BH = x$. ${c}^2 - x^2 = {b}^2 - ({a} - x)^2$ gives $x = {x}$, so $AH = {R(f'{c}^2 - {x}^2')} = {h}$. $S = {F(1, 2)} \\cdot {a} \\cdot {h} = {s}$."),
             ("$BH = x$ гэж тэмдэглээд $AH^2$-ийг хоёр гурвалжнаас бичээрэй.", "Let $BH = x$ and write $AH^2$ from both right triangles."), [f"Eq({c}**2-{x}**2, {b}**2-({a}-{x})**2)", f"Eq(Rational({a},2)*sqrt({c}**2-{x}**2), {s})"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("A", "H", dashed=True), ang("H", "A", "C", right=True)], show="ABCH", notes=[("B", "A", 1, c), ("A", "C", 1, b)]))


@A.kind("reverse", 2, [(8, 10, 1, 30), (6, 8, 3, 60), (10, 6, 2, 45)])
def _(a, b, r, x):
    st = (Q(a * b, 4), f"√{r}") if r > 1 else (Q(a * b, 4), "")
    s = mix(st)
    sn = F(R(r), 2) if r > 1 else F(1, 2)
    L = lambda *v: "$" + ",\\ ".join(f"{t}^\\circ" for t in v) + "$"
    o = {30: 60, 60: 30, 45: 60}[x]
    return P(f"Гурвалжны хоёр тал ${a}$ ба ${b}$, талбай нь ${s}$. Эдгээр хоёр талын хоорондох өнцгийн боломжит бүх утгыг олоорой.", f"Two sides of a triangle are ${a}$ and ${b}$, and its area is ${s}$. Find all possible values of the angle between these two sides.",
             L(x, 180 - x), [(L(x), "one-of-two", (f"Мохоо өнцөг бас болно: $\\sin {180-x}^\\circ = \\sin {x}^\\circ$.", f"An obtuse angle works too: $\\sin {180-x}^\\circ = \\sin {x}^\\circ$.")), (L(o, 180 - o), "wrong-angle", (f"$\\sin {o}^\\circ$ нь ${sn}$ биш.", f"$\\sin {o}^\\circ$ is not ${sn}$.")), (L(180 - x), "one-of-two", ("Хурц өнцөг бас болно.", "An acute angle works too."))],
             (f"Хоёр талын хоорондох өнцгийг $\\gamma$ гэе. ${F(1, 2)} \\cdot {a} \\cdot {b} \\cdot \\sin\\gamma = {s}$, $\\sin\\gamma = {sn}$. Гурвалжны өнцөг $\\gamma = {x}^\\circ$ эсвэл $\\gamma = {180-x}^\\circ$.", f"Let the angle between the two sides be $\\gamma$. ${F(1, 2)} \\cdot {a} \\cdot {b} \\cdot \\sin\\gamma = {s}$, so $\\sin\\gamma = {sn}$. In a triangle $\\gamma = {x}^\\circ$ or $\\gamma = {180-x}^\\circ$."),
             ("$S = \\frac{1}{2}ab\\sin C$ томьёог хэрэглээрэй.", "Use $S = \\frac{1}{2}ab\\sin C$."), [f"Eq(Rational({a*b},2)*sin(pi*{x}/180), {ch(st)})", f"Eq(sin(pi*{180-x}/180), sin(pi*{x}/180))"])


@A.kind("explain", 2, [
    (("Параллелограммын диагональ түүнийг талбай нь тэнцүү хоёр хэсэгт хуваана.", "A diagonal of a parallelogram divides it into two parts of equal area."), 0, ("Хоёр гурвалжин гурван талаараа тэнцүү тул талбай нь ч тэнцүү.", "The two triangles have three equal sides, so they are congruent and have equal areas."), ("Диагоналийн хоёр талд гарсан гурвалжнуудыг жишээрэй.", "Compare the triangles on the two sides of the diagonal."), "Eq(Rational(1,2)*8*5+Rational(1,2)*8*5, 8*5)"),
    (("Талбай нь тэнцүү хоёр гурвалжин хоорондоо тэнцүү байна.", "Two triangles with equal areas are congruent."), 1, ("Суурь $4$, өндөр $6$ ба суурь $3$, өндөр $8$ гурвалжнуудын талбай $12$ боловч тэдгээр тэнцүү биш. Харин тэнцүү гурвалжнуудын талбай мөн тэнцүү.", "A triangle with base $4$ and height $6$ and one with base $3$ and height $8$ both have area $12$ and need not be congruent. But congruent triangles do have equal areas."), ("Талбай нь $12$ байх өөр өөр гурвалжин зураарай.", "Draw different triangles with area $12$."), "Eq(Rational(1,2)*4*6, Rational(1,2)*3*8)"),
    (("$6$ ба $8$ талтай гурвалжны талбай $25$ байна.", "A triangle with sides $6$ and $8$ has area $25$."), 2, ("Нэг талыг суурь гэвэл өндөр нь нөгөө талаас уртгүй. Талбай хамгийн ихдээ $\\frac{1}{2} \\cdot 6 \\cdot 8 = 24$.", "Take one side as the base. The height is not longer than the other side, so the area is at most $\\frac{1}{2} \\cdot 6 \\cdot 8 = 24$."), ("$8$ суурьтай бол өндөр хамгийн ихдээ хэд байх вэ?", "With base $8$, how long can the height be at most?"), "Gt(25, Rational(1,2)*6*8)")])
def _(t, i, why, hint, c):
    return P(f"«{t[0]}» Энэ өгүүлбэр хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{t[1]}” When is this statement true? Write one of the three answers: always, sometimes, never.",
             WORDS[i], [(w, "wrong-word") for j, w in enumerate(WORDS) if j != i] + [(("зөвхөн тэгш өнцөгт дүрсэд", "only for right-angled figures"), "wrong-word")],
             why, hint, [c])


@A.kind("compare", 3, [(9, 12, 15), (8, 15, 17), (20, 21, 29)])
def _(a, b, c):
    return P(f"Гурвалжны хоёр тал ${a}$ ба ${b}$, гурав дахь талыг өөрчилж болно. Талбай нь хамгийн их байхад гурав дахь тал хэдтэй тэнцүү вэ?", f"Two sides of a triangle are ${a}$ and ${b}$, and the third side can change. How long is the third side when the area is greatest?",
             n(c), [(n(a + b), "too-long", ("Ийм урттай бол гурван цэг нэг шулуун дээр орж, талбай тэг болно.", "With this length the three points lie on one line and the area is zero.")), (n(Q(a * b, 2)), "halfway", ("Энэ нь хамгийн их талбайн утга. Бодлого талын уртыг асуусан.", "That is the greatest area. The question asks for the side.")), (n(b - a), "too-long", ("Ийм урттай бол гурвалжин үүсэхгүй, талбай тэг болно.", "With this length there is no triangle and the area is zero."))],
             (f"${b}$ талыг суурь гэвэл өндөр нь ${a}$-аас их байж чадахгүй. Хоёр тал перпендикуляр үед өндөр яг ${a}$ болно. Гурав дахь тал ${R(f'{a}^2 + {b}^2')} = {c}$.".replace(f"${a}$-аас", W(a, "abl")), f"With base ${b}$ the height cannot be more than ${a}$. It is exactly ${a}$ when the two sides are perpendicular. The third side is ${R(f'{a}^2 + {b}^2')} = {c}$."),
             ("Нэг талыг суурь болгоод нөгөөг нь эргүүлж төсөөлөөрэй. Өндөр хэзээ хамгийн их вэ?", "Keep one side as the base and turn the other. When is the height greatest?"), [f"Eq(sqrt({a}**2+{b}**2), {c})"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Талбайг харьцаагаар хуваах", "Sharing an area in a ratio"),
         ("Өндөр нь ижил гурвалжнуудын талбай сууриуд шигээ харьцана.", "Triangles with the same height have areas in the ratio of their bases."),
         ("Дүрсийн хэсгүүдийн талбайг суурийн харьцаагаар олох.", "Find the areas of parts of a figure from the ratio of their bases."),
         ("Нэг оройтой, суурь нь нэг шулуун дээр байх гурвалжнуудыг олоорой.", "Look for triangles with a common vertex and bases on one line."))


@B.kind("figure", 1, [(6, 9, 14), (8, 12, 18), (9, 3, 24)])
def _(p, q, s):
    r = Q(s * (p + q), p)
    T = tri(0.75 * (p + q), 0.85 * (p + q), p + q)
    T["D"] = (p, 0)
    return P(f"Зурагт $BD = {p}$, $DC = {q}$, $ABD$ гурвалжны талбай ${s}$. $ABC$ гурвалжны талбайг олоорой.", f"In the figure $BD = {p}$, $DC = {q}$ and the area of triangle $ABD$ is ${s}$. Find the area of triangle $ABC$.",
             n(r), [(n(Q(s * q, p)), "other-part", ("Энэ нь $ADC$ гурвалжны талбай.", "That is the area of triangle $ADC$.")), (n(Q(s * (p + q), q)), "mismatch", ("$DC$ суурийг $ABD$ гурвалжны талбайтай хослуулжээ. Түүний суурь нь $BD$.", "The base $DC$ was paired with the area of $ABD$. Its base is $BD$.")), (n(2 * s), "equal", ("$D$ нь $BC$-ийн дундаж цэг биш.", "$D$ is not the midpoint of $BC$."))],
             (f"$ABD$ ба $ABC$ гурвалжнууд $A$ оройгоос буулгасан ижил өндөртэй. $S_{{ABC}} = {s} \\cdot {F(p+q, p)} = {rat(r)}$.", f"Triangles $ABD$ and $ABC$ have the same height from $A$. $S_{{ABC}} = {s} \\cdot {F(p+q, p)} = {rat(r)}$."),
             ("Хоёр гурвалжны $A$ оройн өндөр ижил.", "The two triangles have the same height from $A$."), [f"Eq({s}*Rational({p+q},{p}), {S(r)})"],
             fig=fig(T, [polygon("A", "B", "D", fill=True, color="blue"), *sides("AB", "BC", "CA", "AD")], show="ABCD", notes=[("B", "D", -1, p), ("D", "C", -1, q)]))


@B.kind("figure", 2, [("quad", 36), ("six", 42), ("back", 15)])
def _(k, s):
    T = tri(7, 8, 10)
    T |= {"M": mid(T["B"], T["C"]), "N": mid(T["A"], T["C"]), "G": mid(T["A"], T["B"], T["C"])}
    base = ("$AM$, $BN$ медианууд $G$ цэгт огтлолцоно.", "The medians $AM$ and $BN$ meet at $G$.")
    shade = {"quad": "GMCN", "six": "GBM", "back": "GAB"}[k]
    f = fig(T, [polygon(*shade, fill=True, color="blue"), *sides("AB", "BC", "CA", "AM", "BN")], show="ABCMNG")
    r = {"quad": Q(s, 3), "six": Q(s, 6), "back": Q(3 * s)}[k]
    frac = {"quad": 3, "six": 6, "back": 3}[k]
    near(area(*[T[c] for c in shade]) * frac, area(T["A"], T["B"], T["C"]))
    six = ("Гурван медиан гурвалжныг талбай нь тэнцүү зургаан гурвалжинд хуваана.", "The three medians divide the triangle into six triangles of equal area.")
    if k == "back":
        return P(f"{base[0]} Зурагт будсан $ABG$ гурвалжны талбай ${s}$. $ABC$ гурвалжны талбайг олоорой.", f"{base[1]} The shaded triangle $ABG$ in the figure has area ${s}$. Find the area of triangle $ABC$.",
                 n(r), [(n(2 * s), "equal", ("$ABG$ нь бүтэн гурвалжны тал хувь биш.", "$ABG$ is not half of the whole triangle.")), (n(6 * s), "equal", ("$ABG$ нь зургаан тэнцүү гурвалжны хоёроос тогтоно, нэгээс биш.", "$ABG$ is made of two of the six equal triangles, not one.")), (n(4 * s), "equal", ("$G$ цэг медианыг $2 : 1$ харьцаагаар хуваана. Дөрвөн тэнцүү хэсэг гарахгүй.", "$G$ divides a median in the ratio $2 : 1$. That does not give four equal parts."))],
                 (f"{six[0]} $ABG$ нь хоёроос нь тогтоно: $S_{{ABC}} = 3 \\cdot {s} = {r}$.", f"{six[1]} $ABG$ is made of two of them: $S_{{ABC}} = 3 \\cdot {s} = {r}$."),
                 ("Гурав дахь медианыг татаад тэнцүү талбайтай хэсгүүдийг тоолоорой.", "Draw the third median and count the parts of equal area."), [f"Eq({r}*Rational(1,2)*Rational(2,3), {s})"], fig=f)
    nm = {"quad": ("$GMCN$ дөрвөн өнцөгтийн", "quadrilateral $GMCN$"), "six": ("$BGM$ гурвалжны", "triangle $BGM$")}[k]
    q1 = [(n(Q(s, 4)), "equal", ("Бүтэн гурвалжин дөрвөн тэнцүү хэсэгт хуваагдаагүй.", "The triangle is not cut into four equal parts.")), (n(Q(s, 2)), "equal", ("Медиан бүр талбайг хагаслана. Будсан хэсэг түүнээс бага.", "One median halves the area. The shaded part is smaller than that.")),
          (n(Q(s, 6) if k == "quad" else Q(s, 3)), "halfway", ("Энэ нь зургаан тэнцүү гурвалжны нэг нь. Будсан хэсэгт хоёр нь бий.", "That is one of the six equal triangles. The shaded part holds two of them.") if k == "quad" else ("Энэ нь зургаан тэнцүү гурвалжны хоёр нь. Будсан хэсэг нэг л гурвалжин.", "That is two of the six equal triangles. The shaded part is only one."))]
    return P(f"{base[0]} $ABC$ гурвалжны талбай ${s}$. Зурагт будсан {nm[0]} талбайг олоорой.", f"{base[1]} Triangle $ABC$ has area ${s}$. Find the area of the shaded {nm[1]} in the figure.",
             n(r), q1,
             (f"{six[0]} Нэгийнх нь талбай ${Q(s, 6)}$. Будсан хэсэгт {'хоёр' if k == 'quad' else 'нэг'} нь байна: ${r}$.", f"{six[1]} One of them has area ${Q(s, 6)}$. The shaded part holds {'two' if k == 'quad' else 'one'}: ${r}$."),
             ("Гурав дахь медианыг татаад тэнцүү талбайтай хэсгүүдийг тоолоорой.", "Draw the third median and count the parts of equal area."), [f"Eq({s}*Rational(1,{frac}), {r})"], fig=f)


@B.kind("figure", 2, [(4, 2, 3, 5, 48), (3, 6, 8, 4, 45), (5, 5, 9, 3, 40)])
def _(a, b, c, e, s):
    p, q = Q(a, a + b), Q(c, c + e)
    t = s * p * q
    assert p != q and t.q == 1
    T = tri(a + b, c + e, 0.95 * (a + b + c + e) * 0.62)
    T |= {"D": on(T["A"], T["B"], p), "E": on(T["A"], T["C"], q)}
    near(area(T["A"], T["D"], T["E"]) / area(T["A"], T["B"], T["C"]), p * q)
    return P(f"Зурагт $AD = {a}$, $DB = {b}$, $AE = {c}$, $EC = {e}$, $ABC$ гурвалжны талбай ${s}$. Будсан $DBCE$ дөрвөн өнцөгтийн талбайг олоорой.", f"In the figure $AD = {a}$, $DB = {b}$, $AE = {c}$, $EC = {e}$ and the area of triangle $ABC$ is ${s}$. Find the area of the shaded quadrilateral $DBCE$.",
             n(s - t), [(n(t), "other-part", ("Энэ нь $ADE$ гурвалжны талбай.", "That is the area of triangle $ADE$.")), (n(s * (1 - p)), "one-ratio", ("Зөвхөн $AB$ талын харьцааг авчээ. $E$ цэгийн байрлал бас нөлөөлнө.", "Only the ratio on $AB$ was used. The position of $E$ matters too.")), (n(s * (1 - q)), "one-ratio", ("Зөвхөн $AC$ талын харьцааг авчээ. $D$ цэгийн байрлал бас нөлөөлнө.", "Only the ratio on $AC$ was used. The position of $D$ matters too.")), (n(s * (1 - p) * (1 - q)), "mismatch", ("Үлдсэн хэсгүүдийн харьцааг үржүүлжээ. Харьцаагаа $A$ оройтой $ADE$ гурвалжинд хэрэглэнэ.", "The ratios of the remaining parts were multiplied. Use the ratios for triangle $ADE$, which has the angle $A$."))],
             (f"$ADE$, $ABC$ гурвалжнуудын $A$ өнцөг нийтлэг тул $S_{{ADE}} = {s} \\cdot {F(a, a+b)} \\cdot {F(c, c+e)} = {t}$. $S_{{DBCE}} = {s} - {t} = {s-t}$.", f"Triangles $ADE$ and $ABC$ share the angle $A$, so $S_{{ADE}} = {s} \\cdot {F(a, a+b)} \\cdot {F(c, c+e)} = {t}$. $S_{{DBCE}} = {s} - {t} = {s-t}$."),
             ("Хоёр гурвалжны талбайг $\\frac{1}{2}ab\\sin A$ хэлбэрээр бичиж харьцуулаарай.", "Write both areas as $\\frac{1}{2}ab\\sin A$ and compare them."), [f"Eq({s}-{s}*Rational({a},{a+b})*Rational({c},{c+e}), {s-t})"],
             fig=fig(T, [polygon("D", "B", "C", "E", fill=True, color="blue"), *sides("AB", "BC", "CA", "DE")], show="ABCDE", notes=[("D", "A", 1, a), ("B", "D", 1, b), ("A", "E", 1, c), ("E", "C", 1, e)]))


@B.kind("modelling", 2, [(40, 30, 36, 44), (50, 40, 48, 60), (60, 36, 42, 54)])
def _(ab, ae, ac, bc):
    p = Q(ae, ab)
    x = ac / (2 * p)
    assert x.q == 1 and x < ac
    T = tri(ab, ac, bc)
    T |= {"E": on(T["A"], T["B"], p), "F": on(T["A"], T["C"], Q(x, ac))}
    near(2 * area(T["A"], T["E"], T["F"]), area(T["A"], T["B"], T["C"]))
    return P(f"$ABC$ гурвалжин хэлбэртэй газрын $AB = {ab}$ м, $AC = {ac}$ м. $A$ булангаас ${ae}$ м зайд $AB$ дээр $E$ шон бий. $E$ шонгоос $AC$ хүртэл $EF$ шулуун хашаа барьж газрыг талбай нь тэнцүү хоёр хэсэгт хуваана. $AF$ хэдэн метр байх вэ?",
             f"A plot of land is a triangle $ABC$ with $AB = {ab}$ m and $AC = {ac}$ m. There is a post $E$ on $AB$, ${ae}$ m from the corner $A$. A straight fence $EF$ from $E$ to $AC$ will divide the plot into two parts of equal area. How many meters is $AF$?",
             n(x), [(n(Q(ac, 2)), "one-ratio", (f"$F$ нь дундаж цэг бол $AEF$-ийн талбай бүтнийх нь ${rat(p / 2)}$ болно.", f"With $F$ at the midpoint, $AEF$ is ${rat(p / 2)}$ of the whole area.")), (n(ac * p), "similar", ("Ингэвэл $EF$ нь $BC$-тэй параллель болж, $AEF$-ийн талбай бүтнийхээ хагасаас өөр гарна.", "That makes $EF$ parallel to $BC$, and the area of $AEF$ is then not half of the whole.")), (n(ac - x), "other-part", ("Энэ нь $FC$-ийн урт.", "That is the length of $FC$."))],
             (f"${F('AE', 'AB')} \\cdot {F('AF', 'AC')} = {F(1, 2)}$, ${rat(p)} \\cdot {F('AF', ac)} = {F(1, 2)}$, $AF = {x}$ м.", f"${F('AE', 'AB')} \\cdot {F('AF', 'AC')} = {F(1, 2)}$, ${rat(p)} \\cdot {F('AF', ac)} = {F(1, 2)}$, $AF = {x}$ m."),
             ("$AEF$ ба $ABC$ гурвалжнуудын $A$ өнцөг нийтлэг.", "Triangles $AEF$ and $ABC$ share the angle $A$."), [f"Eq(Rational({ae},{ab})*Rational({x},{ac}), Rational(1,2))"],
             fig=fig(T, sides("AB", "BC", "CA", "EF"), show="ABCEF"))


@B.kind("figure", 3, [(11, 8, 9), (14, 9, 10), (10, 12, 11)])
def _(a, b, c):
    e = a + c - b
    h = a + c
    assert e > 0
    T = {"A": (0, 0), "B": (10, 0), "C": (12.5, 5.2), "D": (2.5, 5.2)}
    u, v = 1 - b / h, a / h  # P = A + u AB + v AD
    T["P"] = (10 * u + 2.5 * v, 5.2 * v)
    U = area(T["A"], T["B"], T["C"], T["D"]) / (2 * h)
    for t, w in (("ABP", a), ("BCP", b), ("CDP", c), ("DAP", e)):
        near(area(*[T[i] for i in t]) / U, w)
    return P(f"$P$ цэг $ABCD$ параллелограммын дотор оршино. Зурагт $ABP$, $BCP$, $CDP$ гурвалжнуудын талбай харгалзан ${a}$, ${b}$, ${c}$. $DAP$ гурвалжны талбайг олоорой.", f"The point $P$ lies inside parallelogram $ABCD$. In the figure triangles $ABP$, $BCP$ and $CDP$ have areas ${a}$, ${b}$ and ${c}$ in that order. Find the area of triangle $DAP$.",
             n(e), [(n(b), "equal", ("Эсрэг орших гурвалжнууд тэнцүү биш. Тэдгээрийн нийлбэр нь тогтмол.", "Opposite triangles are not equal. It is their sum that is fixed.")), (n(a + b - c) if a + b - c != b else n(a), "mismatch", ("Зэргэлдээ гурвалжнуудыг хослуулжээ. Эсрэг орших гурвалжнуудыг хослуулна.", "Neighboring triangles were paired. Pair the opposite ones.")), (n(a + c), "halfway", ("Энэ нь параллелограммын талбайн хагас.", "That is half of the area of the parallelogram.")), (n(b + c - a), "mismatch", ("Зэргэлдээ гурвалжнуудыг хослуулжээ. Эсрэг орших гурвалжнуудыг хослуулна.", "Neighboring triangles were paired. Pair the opposite ones."))],
             (f"$ABP$, $CDP$ гурвалжны суурь тэнцүү, өндрүүдийн нийлбэр нь параллелограммын өндөр. Иймд талбайнуудын нийлбэр нь параллелограммын хагас: ${a} + {c} = {a+c}$. Нөгөө хос мөн ийм: $S_{{DAP}} = {a+c} - {b} = {e}$.", f"Triangles $ABP$ and $CDP$ have equal bases, and their heights add up to the height of the parallelogram. So their areas add up to half of it: ${a} + {c} = {a+c}$. The same holds for the other pair: $S_{{DAP}} = {a+c} - {b} = {e}$."),
             ("Эсрэг орших хоёр гурвалжны өндрийн нийлбэр хэдтэй тэнцүү вэ?", "What do the heights of two opposite triangles add up to?"), [f"Eq({a}+{c}, {b}+{e})"],
             fig=fig(T, sides("AB", "BC", "CD", "DA", "AP", "BP", "CP", "DP"), show="ABCDP", height=200))


@B.kind("figure", 3, [(4, 9), (4, 25), (9, 25)])
def _(p, q):
    a, b = int(sqrt(p)), int(sqrt(q))
    r = (a + b) ** 2
    k = 8.6 / b
    h = 5.0
    T = {"A": (0, 0), "D": (b * k, 0), "B": (0.34 * (b - a) * k, h), "C": (0.34 * (b - a) * k + a * k, h)}
    T["O"] = cross(T["A"], T["C"], T["B"], T["D"])
    near(area(T["B"], T["C"], T["O"]) / area(T["A"], T["D"], T["O"]), Q(p, q))
    near(area(T["A"], T["B"], T["C"], T["D"]) / area(T["A"], T["D"], T["O"]), Q(r, q))
    return P(f"$ABCD$ трапецын суурь нь $AD$ ба $BC$, диагоналиуд нь $O$ цэгт огтлолцоно. $BOC$, $AOD$ гурвалжны талбай ${p}$ ба ${q}$. Трапецын талбайг олоорой.", f"Trapezoid $ABCD$ has bases $AD$ and $BC$, and its diagonals meet at $O$. Triangles $BOC$ and $AOD$ have areas ${p}$ and ${q}$. Find the area of the trapezoid.",
             n(r), [(n(p + q), "missing-part", ("$AOB$ ба $COD$ гурвалжныг орхижээ.", "Triangles $AOB$ and $COD$ were left out.")), (n(p + q + a * b), "missing-part", ("Хажуугийн хоёр гурвалжны зөвхөн нэгийг нь нэмжээ.", "Only one of the two side triangles was added.")), (n(2 * (p + q)), "equal", ("Хажуугийн хоёр гурвалжны нийлбэр нөгөө хоёрынхтой тэнцүү биш.", "The two side triangles do not add up to the other two."))],
             (f"$BOC$ ба $AOD$ төстэй, $OC : OA = {a} : {b}$. $AOB$ ба $BOC$ гурвалжин $B$ оройн ижил өндөртэй тул $S_{{AOB}} = {p} \\cdot {F(b, a)} = {a*b}$. $S_{{COD}}$ мөн ${a*b}$. Нийт ${p} + {q} + 2 \\cdot {a*b} = {r}$.", f"$BOC$ and $AOD$ are similar with $OC : OA = {a} : {b}$. Triangles $AOB$ and $BOC$ have the same height from $B$, so $S_{{AOB}} = {p} \\cdot {F(b, a)} = {a*b}$. $S_{{COD}}$ is also ${a*b}$. In all ${p} + {q} + 2 \\cdot {a*b} = {r}$."),
             ("Эхлээд $OC : OA$ харьцааг талбайн харьцаанаас олоорой.", "First find $OC : OA$ from the ratio of the areas."), [f"Eq({p}+{q}+2*sqrt({p}*{q}), {r})"],
             fig=fig(T, sides("AB", "BC", "CD", "DA", "AC", "BD"), show="ABCDO"))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Трапец, ромб, цаасан шувуу", "Trapezoids, rhombi and kites"),
         ("Дутуу хэмжээсийг тэгш өнцөгт гурвалжнаас олоод талбайн томьёонд орлуулна.", "Find the missing length from a right triangle, then use the area formula."),
         ("Дөрвөн өнцөгтийн талбайг талууд, диагоналиудаар нь олох.", "Find the area of a quadrilateral from its sides and diagonals."),
         ("Трапецад дундаж суурийг өндрөөр, перпендикуляр диагональтай дүрсэд диагоналиудын үржвэрийн хагасыг авна.", "For a trapezoid use the mean of the bases times the height. When the diagonals are perpendicular use half of their product."))


@C.kind("figure", 1, [(22, 10, 10), (24, 10, 25), (26, 16, 13)])
def _(a, b, c):
    e = Q(a - b, 2)
    h = int(sqrt(c * c - e * e))
    assert h * h + e * e == c * c
    s = Q((a + b) * h, 2)
    T = {"A": (0, 0), "D": (a, 0), "B": (float(e), h), "C": (float(a - e), h)}
    return P(f"$ABCD$ адил хажуут трапецын суурь $AD = {a}$, $BC = {b}$, периметр ${a+b+2*c}$. Талбайг олоорой.", f"The isosceles trapezoid $ABCD$ has bases $AD = {a}$ and $BC = {b}$ and perimeter ${a+b+2*c}$. Find its area.",
             n(s), [(n(Q((a + b) * c, 2)), "slant", ("Хажуу талыг өндөр гэж авчээ.", "A leg was taken for the height.")), (n(2 * s), "no-half"), (n(a * h), "one-base", ("Зөвхөн урт суурийг авчээ. Хоёр суурийн дундаж хэрэгтэй.", "Only the longer base was used. The mean of the two bases is needed."))],
             (f"Хажуу тал $({a+b+2*c} - {a} - {b}) : 2 = {c}$. $B$ оройгоос буулгасан өндөр $AD$-г $A$ оройгоос $({a} - {b}) : 2 = {e}$ зайд огтолно. $h = {R(f'{c}^2 - {e}^2')} = {h}$, $S = {F(f'{a} + {b}', 2)} \\cdot {h} = {s}$.", f"Each leg is $({a+b+2*c} - {a} - {b}) : 2 = {c}$. The height from $B$ meets $AD$ at a distance $({a} - {b}) : 2 = {e}$ from $A$. $h = {R(f'{c}^2 - {e}^2')} = {h}$ and $S = {F(f'{a} + {b}', 2)} \\cdot {h} = {s}$."),
             ("Эхлээд хажуу талыг, дараа нь өндрийг олоорой.", "Find a leg first, then the height."), [f"Eq(Rational({a+b},2)*sqrt({c}**2-{S(e)}**2), {s})"],
             fig=fig(T, [seg("A", "D"), seg("B", "C"), seg("A", "B", ticks=1), seg("C", "D", ticks=1)], show="ABCD", notes=[("A", "D", -1, a), ("B", "C", 1, b)]))


@C.kind("multi-step", 2, [(12, 16), (30, 40), (14, 48)])
def _(p, q):
    c = int(sqrt(p * p + q * q)) // 2
    assert 4 * c * c == p * p + q * q
    h = Q(p * q, 2 * c)
    T = {"A": (-q / 2, 0), "B": (0, p / 2), "C": (q / 2, 0), "D": (0, -p / 2)}
    u = ((T["C"][0] - T["D"][0]) * (T["B"][0] - T["D"][0]) + (T["C"][1] - T["D"][1]) * (T["B"][1] - T["D"][1])) / c ** 2
    T["H"] = on(T["D"], T["C"], u)
    near(dist(T["B"], T["H"]), h)
    return P(f"Зурагт $ABCD$ ромбын диагоналиуд $BD = {p}$, $AC = {q}$, өндөр нь $BH$. $BH$-ийн уртыг аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.", f"In the figure rhombus $ABCD$ has diagonals $BD = {p}$ and $AC = {q}$, and $BH$ is a height. Write the length of $BH$ as a decimal or a whole number.",
             d(h), [(d(2 * h), "no-half"), (n(c), "slant", ("Энэ нь ромбын талын урт.", "That is the side of the rhombus.")), (n(Q(p * q, 2)), "halfway", ("Энэ нь ромбын талбай. Түүнийг талд нь хуваана.", "That is the area of the rhombus. Divide it by the side."))],
             (f"$S = {F(f'{p} \\cdot {q}', 2)} = {p*q//2}$. Тал ${R(f'{p//2}^2 + {q//2}^2')} = {c}$. $BH = {F(p*q//2, c)} = {dec(h)}$.", f"$S = {F(f'{p} \\cdot {q}', 2)} = {p*q//2}$. The side is ${R(f'{p//2}^2 + {q//2}^2')} = {c}$. $BH = {F(p*q//2, c)} = {dec(h)}$."),
             ("Ромбын талбайг диагоналиудаар нь нэг, тал ба өндрөөр нь нэг бичээд тэнцүүлээрэй.", "Write the area with the diagonals, then with a side and its height, and set them equal."), [f"Eq(sqrt(Rational({p},2)**2+Rational({q},2)**2)*{S(h)}, Rational({p*q},2))"],
             fig=fig(T, [*sides("AB", "BC", "CD", "DA"), seg("A", "C"), seg("B", "D"), seg("B", "H", dashed=True, color="accent"), ang("H", "B", "D", right=True)], show="ABCDH", height=220))


@C.kind("figure", 2, [(24, 13, 15), (30, 17, 25), (24, 13, 20)])
def _(e, p, q):
    u, v = int(sqrt(p * p - e * e // 4)), int(sqrt(q * q - e * e // 4))
    assert u * u + e * e // 4 == p * p and v * v + e * e // 4 == q * q
    s = e * (u + v) // 2
    T = {"A": (0, 0), "O": (u, 0), "C": (u + v, 0), "B": (u, e / 2), "D": (u, -e / 2)}
    return P(f"$ABCD$ цаасан шувууны $AB = AD = {p}$, $CB = CD = {q}$, $BD = {e}$. Талбайг олоорой.", f"In the kite $ABCD$, $AB = AD = {p}$, $CB = CD = {q}$ and $BD = {e}$. Find its area.",
             n(s), [(n(2 * s), "no-half"), (n(p * q), "slant", ("Хоёр талыг үржүүлжээ. $B$ өнцөг тэгш биш тул энэ нь талбай болохгүй.", "Two sides were multiplied. The angle $B$ is not a right angle, so this is not the area.")), (n(Q(s, 2)), "too-halved", ("Энэ нь зөвхөн $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$ alone."))],
             (f"$AC$ нь $BD$-г $O$ цэгт хагаслан перпендикуляр огтлоно. $AO = {R(f'{p}^2 - {e//2}^2')} = {u}$, $CO = {R(f'{q}^2 - {e//2}^2')} = {v}$, $AC = {u+v}$. $S = {F(1, 2)} \\cdot {u+v} \\cdot {e} = {s}$.", f"$AC$ is perpendicular to $BD$ and halves it at $O$. $AO = {R(f'{p}^2 - {e//2}^2')} = {u}$, $CO = {R(f'{q}^2 - {e//2}^2')} = {v}$, $AC = {u+v}$. $S = {F(1, 2)} \\cdot {u+v} \\cdot {e} = {s}$."),
             ("$AC$ диагоналийг хоёр хэсгээр нь олоорой.", "Find the diagonal $AC$ in two pieces."), [f"Eq(Rational({e},2)*(sqrt({p}**2-{e//2}**2)+sqrt({q}**2-{e//2}**2)), {s})"],
             fig=fig(T, [seg("A", "B", ticks=1), seg("A", "D", ticks=1), seg("B", "C", ticks=2), seg("C", "D", ticks=2), *sides("BD", "AC", dashed=True)], show="ABCD", height=230))


@C.kind("figure", 2, [(6, 10, 7), (5, 11, 9), (8, 14, 6)])
def _(a, b, h):
    s = Q((a + b) * h, 4)
    T = {"A": (0, 0), "D": (b, 0), "B": (0.3 * (b - a), h), "C": (0.3 * (b - a) + a, h)}
    T["M"] = mid(T["C"], T["D"])
    near(area(T["A"], T["B"], T["M"]), s)
    return P(f"$ABCD$ трапецын суурь $AD = {b}$, $BC = {a}$, өндөр ${h}$. $M$ нь $CD$ талын дундаж цэг. Зурагт будсан $ABM$ гурвалжны талбайг олоорой.", f"Trapezoid $ABCD$ has bases $AD = {b}$ and $BC = {a}$ and height ${h}$. $M$ is the midpoint of $CD$. Find the area of the shaded triangle $ABM$ in the figure.",
             n(s), [(n(2 * s), "no-half", ("Энэ нь бүтэн трапецын талбай.", "That is the area of the whole trapezoid.")), (n(Q(b * h, 4)), "other-part", ("Энэ нь $AMD$ гурвалжны талбай.", "That is the area of triangle $AMD$.")), (n(Q(b * h, 2)), "mismatch", (f"Энэ нь $AD$ суурьтай, ${h}$ өндөртэй гурвалжны талбай. $ABM$ тийм гурвалжин биш.", f"That is the area of a triangle with base $AD$ and height ${h}$. $ABM$ is not such a triangle."))],
             (f"$M$ цэг суурь бүрээс ${rat(Q(h, 2))}$ зайд оршино. $S_{{BCM}} = {F(1, 2)} \\cdot {a} \\cdot {rat(Q(h, 2))} = {rat(Q(a*h, 4))}$, $S_{{AMD}} = {F(1, 2)} \\cdot {b} \\cdot {rat(Q(h, 2))} = {rat(Q(b*h, 4))}$. Трапецын талбай ${rat(2*s)}$ тул $S_{{ABM}} = {rat(2*s)} - {rat(Q(a*h, 4))} - {rat(Q(b*h, 4))} = {rat(s)}$.", f"$M$ is ${rat(Q(h, 2))}$ away from each base. $S_{{BCM}} = {F(1, 2)} \\cdot {a} \\cdot {rat(Q(h, 2))} = {rat(Q(a*h, 4))}$ and $S_{{AMD}} = {F(1, 2)} \\cdot {b} \\cdot {rat(Q(h, 2))} = {rat(Q(b*h, 4))}$. The trapezoid has area ${rat(2*s)}$, so $S_{{ABM}} = {rat(2*s)} - {rat(Q(a*h, 4))} - {rat(Q(b*h, 4))} = {rat(s)}$."),
             ("Трапецаас $BCM$, $AMD$ гурвалжнуудыг хасаарай.", "Take triangles $BCM$ and $AMD$ off the trapezoid."), [f"Eq(Rational({(a+b)*h},2)-Rational({a*h},4)-Rational({b*h},4), {S(s)})"],
             fig=fig(T, [polygon("A", "B", "M", fill=True, color="blue"), *sides("AB", "BC", "CD", "DA", "AM", "BM")], show="ABCDM"))


@C.kind("reverse", 3, [(15, 20), (7, 24), (30, 40)])
def _(p, q):
    c = int(sqrt(p * p + q * q))
    k, h = Q(c, 2), Q(p * q, c)
    b = 0.3 * c
    x = sqrt(q * q - float(h) ** 2)
    T = {"A": (0, 0), "D": (c - b, 0), "C": (x, float(h)), "B": (x - b, float(h))}
    near(dist(T["A"], T["C"]), q), near(dist(T["B"], T["D"]), p)
    T["O"] = cross(T["A"], T["C"], T["B"], T["D"])
    return P(f"Зурагт $ABCD$ трапецын диагоналиуд перпендикуляр, $AC = {q}$, $BD = {p}$, дундаж шугам нь ${dec(k)}$. Трапецын өндрийг аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.", f"In the figure the diagonals of trapezoid $ABCD$ are perpendicular, $AC = {q}$, $BD = {p}$ and the midsegment is ${dec(k)}$. Write the height of the trapezoid as a decimal or a whole number.",
             d(h), [(d(2 * h), "no-half"), (n(Q(p * q, 2)), "halfway", ("Энэ нь трапецын талбай. Одоо дундаж шугамд хуваана.", "That is the area of the trapezoid. Now divide it by the midsegment.")), (d(h / 2), "too-halved", ("Дундаж шугам нь аль хэдийн сууриудын нийлбэрийн хагас. Дахин хагаслахгүй.", "The midsegment is already half of the sum of the bases. Do not halve again."))],
             (f"Диагоналиуд перпендикуляр тул $S = {F(1, 2)} \\cdot {q} \\cdot {p} = {p*q//2}$. Нөгөө талаас $S = {dec(k)}h$. $h = {p*q//2} : {dec(k)} = {dec(h)}$.", f"The diagonals are perpendicular, so $S = {F(1, 2)} \\cdot {q} \\cdot {p} = {p*q//2}$. Also $S = {dec(k)}h$. $h = {p*q//2} : {dec(k)} = {dec(h)}$."),
             ("Перпендикуляр диагональтай дөрвөн өнцөгт бүрийн талбай диагоналиудын үржвэрийн хагас.", "Any quadrilateral with perpendicular diagonals has area half of their product."), [f"Eq({S(k)}*{S(h)}, Rational({p*q},2))"],
             fig=fig(T, [*sides("AB", "BC", "CD", "DA", "AC", "BD"), ang("O", "A", "B", right=True)], show="ABCD"))


@C.kind("multi-step", 3, [(6, 8, 10), (5, 12, 13), (8, 15, 17)])
def _(a, b, c):
    s = 2 * a * b
    return P(f"Ромбын периметр ${4*c}$, талбай ${s}$. Диагоналиудын уртын нийлбэрийг олоорой.", f"A rhombus has perimeter ${4*c}$ and area ${s}$. Find the sum of the lengths of its diagonals.",
             n(2 * (a + b)), [(n(a + b), "too-halved", ("Энэ нь диагоналиудын хагасуудын нийлбэр.", "That is the sum of the halves of the diagonals.")), (n(2 * s), "halfway", ("Энэ нь диагоналиудын үржвэр.", "That is the product of the diagonals.")), (n(2 * (b - a)), "sign", ("Энэ нь диагоналиудын ялгавар.", "That is the difference of the diagonals."))],
             (f"Диагоналиудыг $2x$, $2y$ гэе. $x^2 + y^2 = {c}^2 = {c*c}$, $2xy = {s}$. $(x + y)^2 = {c*c} + {s} = {(a+b)**2}$, $x + y = {a+b}$. Нийлбэр $2x + 2y = {2*(a+b)}$.", f"Call the diagonals $2x$ and $2y$. $x^2 + y^2 = {c}^2 = {c*c}$ and $2xy = {s}$. $(x + y)^2 = {c*c} + {s} = {(a+b)**2}$, $x + y = {a+b}$. The sum is $2x + 2y = {2*(a+b)}$."),
             ("Диагоналиудыг $2x$, $2y$ гэж тэмдэглээд $(x + y)^2$-ийг олоорой.", "Call the diagonals $2x$ and $2y$ and find $(x + y)^2$."), [f"Eq(2*sqrt({c}**2+{s}), {2*(a+b)})", f"Eq({a}**2+{b}**2, {c}**2)"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Зөв олон өнцөгт", "Regular polygons"),
         ("Зөв олон өнцөгтийг төвөөс нь тэнцүү гурвалжнуудад хуваана.", "Cut a regular polygon into equal triangles from its center."),
         ("Зөв олон өнцөгт ба түүний хэсгийн талбайг олох.", "Find the area of a regular polygon and of its parts."),
         ("Талбай нь апофем ба периметрийн үржвэрийн хагас: $S = \\frac{1}{2}aP$.", "The area is half of the apothem times the perimeter: $S = \\frac{1}{2}aP$."))


@D.kind("figure", 1, [8, 12, 20])
def _(e):
    s = e // 2
    r = Q(3 * s * s, 2)
    T = dict(zip("ABCDEF", ring(6, s, 0)))
    return P(f"Зурагт зөв зургаан өнцөгтийн урт диагональ $AD = {e}$. Талбайг хураангуй язгуур хэлбэрээр олоорой.", f"In the figure the long diagonal of the regular hexagon is $AD = {e}$. Find the area of the hexagon in simplest radical form.",
             m((r, "√3")), [(m((4 * r, "√3")), "diameter", ("$AD$-г талын урт гэж авчээ. Тал нь түүний хагас.", "$AD$ was taken for the side. The side is half of it.")), (m((r / 6, "√3")), "halfway", ("Энэ нь зургаан гурвалжны зөвхөн нэгнийх нь талбай.", "That is the area of only one of the six triangles.")), (m((2 * r, "√3")), "no-half")],
             (f"Тал ба радиус ${e} : 2 = {s}$. Зургаан өнцөгт зургаан зөв гурвалжинд хуваагдана: $S = 6 \\cdot {F(f'{s}^2' + R(3), 4)} = {mix((r, '√3'))}$.", f"The side and the radius are ${e} : 2 = {s}$. The hexagon is made of six equilateral triangles: $S = 6 \\cdot {F(f'{s}^2' + R(3), 4)} = {mix((r, '√3'))}$."),
             ("Төвийг оройнуудтай холбоход ямар гурвалжнууд гарах вэ?", "What triangles appear when the center is joined to the corners?"), [f"Eq(Rational(3,2)*sqrt(3)*Rational({e},2)**2, {ch((r, '√3'))})"],
             fig=fig(T, [*sides("AB", "BC", "CD", "DE", "EF", "FA"), seg("A", "D", dashed=True)], show="ABCDEF"))


@D.kind("reverse", 2, [(5, Q(6), 8), (8, Q(11, 2), 5), (4, Q(31, 5), 10)])
def _(t, a, N):
    assert abs(t / 2 / tan(pi / N) - float(a)) < 0.051
    s = a * t * N / 2
    P_ = N * t
    return P(f"Зөв олон өнцөгтийн тал ${t}$, апофем нь ойролцоогоор ${dec(a)}$, талбай нь ойролцоогоор ${dec(s)}$. Энэ олон өнцөгт хэдэн талтай вэ?", f"A regular polygon has side ${t}$, an apothem of about ${dec(a)}$ and an area of about ${dec(s)}$. How many sides does it have?",
             n(N), [(n(P_), "halfway", ("Энэ нь периметр. Түүнийг талын уртад хуваана.", "That is the perimeter. Divide it by the side.")), (n(2 * N), "no-half", ("Хоёр дахин их гарчээ. $S = \\frac{1}{2}aP$ томьёоноос $P = 2S : a$.", "That is twice too many. From $S = \\frac{1}{2}aP$ we get $P = 2S : a$.")), (d(Q(N, 2)), "too-halved", ("Талбайг хоёроор үржүүлэхээ мартжээ: $P = 2S : a$.", "The area was not doubled: $P = 2S : a$."))],
             (f"$S = {F(1, 2)}aP$ тул $P = 2 \\cdot {dec(s)} : {dec(a)} = {P_}$. Талын тоо ${P_} : {t} = {N}$.", f"$S = {F(1, 2)}aP$, so $P = 2 \\cdot {dec(s)} : {dec(a)} = {P_}$. The number of sides is ${P_} : {t} = {N}$."),
             ("Талбай ба апофемоос эхлээд периметрийг олоорой.", "Find the perimeter first, from the area and the apothem."), [f"Eq(2*{S(s)}/{S(a)}/{t}, {N})"])


@D.kind("figure", 2, [(3, Q(4), "2"), (4, Q(2), "\\sqrt{2}"), (6, Q(4, 3), "\\frac{2}{\\sqrt{3}}")])
def _(N, k, u):
    turn = {3: 90, 4: 45, 6: 0}[N]
    r = 1.0
    q = r / cos(pi / N)
    near(q * q, k)
    o, i = ring(N, q, turn), ring(N, r, turn)
    T = {"O": (0, 0)} | {f"o{j}": v for j, v in enumerate(o)} | {f"i{j}": v for j, v in enumerate(i)}
    ob = [circle("O", r)] + [seg(f"{c}{j}", f"{c}{(j+1)%N}") for c in "oi" for j in range(N)]
    nm = {3: ("гурвалжин", "triangle", "гурвалжны"), 4: ("квадрат", "square", "квадратын"), 6: ("зургаан өнцөгт", "hexagon", "зургаан өнцөгтийн")}[N]
    zov = "" if N == 4 else "зөв "
    reg = {3: "equilateral ", 4: "", 6: "regular "}[N]
    return P(f"Нэг тойрогт нэг {zov}{nm[0]} багтаж, нөгөө {zov}{nm[0]} уг тойргийг багтаажээ. Зурагт байгаа том {nm[2]} талбай жижгийнхээс хэд дахин их вэ? Бүхэл тоо эсвэл энгийн бутархайгаар бичээрэй.", f"{'One' if N != 3 else 'An'} {reg}{nm[1]} is inscribed in a circle, and another {reg}{nm[1]} is drawn around the same circle, as in the figure. How many times the area of the small {nm[1]} is the area of the large one? Write a whole number or a fraction.",
             n(k), [(f"${u}$", "area-once", ("Энэ нь талуудын харьцаа. Талбайн харьцаа түүний квадрат.", "That is the ratio of the sides. The ratio of the areas is its square.")), (n(1 / k), "inverted", ("Харьцааг урвуугаар нь авчээ. Том дүрсийн талбайг жижгийнхэд хуваана.", "The ratio is upside down. Divide the large area by the small one.")), (n(k * k), "area-twice", ("Талбайн харьцааг дахин квадрат зэрэгт дэвшүүлжээ.", "The ratio of the areas was squared once more."))],
             (f"Тойргийн радиус $r$ гэе. Жижиг дүрсийн радиус $r$, апофем нь $r\\cos{180//N}^\\circ$. Том дүрсийн апофем $r$. Талуудын харьцаа $1 : \\cos{180//N}^\\circ = {u}$, талбайн харьцаа ${rat(k)}$.", f"Let the circle have radius $r$. The small figure has radius $r$ and apothem $r\\cos{180//N}^\\circ$. The large one has apothem $r$. The ratio of the sides is $1 : \\cos{180//N}^\\circ = {u}$, and the ratio of the areas is ${rat(k)}$."),
             ("Хоёр дүрсийн апофемийг тойргийн радиусаар илэрхийлээрэй.", "Write the apothems of both figures with the radius of the circle."), [f"Eq(1/cos(pi/{N})**2, {S(k)})"],
             fig=fig(T, ob, height=200))


@D.kind("figure", 2, [("ACE", 2, 48), ("ABDE", 3, 36), ("ABC", 6, 54)])
def _(t, k, s):
    T = dict(zip("ABCDEF", ring(6, 3, 0)))
    fr = {2: Q(1, 2), 3: Q(2, 3), 6: Q(1, 6)}[k]
    near(area(*[T[c] for c in t]) / area(*T.values()), fr)
    r = s * fr
    name = (f"${t}$ {'тэгш өнцөгтийн' if len(t) == 4 else 'гурвалжны'}", f"{'rectangle' if len(t) == 4 else 'triangle'} ${t}$")
    why = {2: ("Үлдсэн $ABC$, $CDE$, $EFA$ гурвалжин бүр зургаан өнцөгтийн $\\frac{1}{6}$. Хамтдаа хагас.", "Each of the other triangles $ABC$, $CDE$, $EFA$ is $\\frac{1}{6}$ of the hexagon. Together they are half."),
           3: ("Үлдсэн $BCD$, $EFA$ гурвалжин бүр зургаан өнцөгтийн $\\frac{1}{6}$. Тэгш өнцөгт нь $1 - \\frac{2}{6} = \\frac{2}{3}$.", "Each of the other triangles $BCD$, $EFA$ is $\\frac{1}{6}$ of the hexagon. The rectangle is $1 - \\frac{2}{6} = \\frac{2}{3}$."),
           6: ("$O$ нь төв бол $ABCO$ ромб хоёр зөв гурвалжнаас тогтоно. $AC$ түүнийг хагаслах тул $ABC$ нь нэг зөв гурвалжинтай тэнцүү талбайтай, өөрөөр хэлбэл $\\frac{1}{6}$.", "With $O$ the center, the rhombus $ABCO$ is made of two equilateral triangles. $AC$ halves it, so $ABC$ has the area of one of them, which is $\\frac{1}{6}$.")}[k]
    bad = [f for f in (Q(1, 3), Q(1, 2), Q(3, 4), Q(1, 4)) if f != fr]
    return P(f"$ABCDEF$ зөв зургаан өнцөгтийн талбай ${s}$. Зурагт будсан {name[0]} талбайг олоорой.", f"The regular hexagon $ABCDEF$ has area ${s}$. Find the area of the shaded {name[1]} in the figure.",
             n(r), [(n(s * f), "wrong-share", (f"Энэ нь зургаан өнцөгтийн ${rat(f)}$ хэсэг. Будсан хэсэг өөр хувь эзэлнэ.", f"That is ${rat(f)}$ of the hexagon. The shaded part is a different share.")) for f in bad],
             (f"{why[0]} Талбай ${s} \\cdot {rat(fr)} = {rat(r)}$.", f"{why[1]} The area is ${s} \\cdot {rat(fr)} = {rat(r)}$."),
             ("Төвийг оройнуудтай холбож зургаан тэнцүү гурвалжин үүсгээрэй.", "Join the center to the corners to get six equal triangles."), [f"Eq({s}*{S(fr)}, {S(r)})"],
             fig=fig(T, [polygon(*t, fill=True, color="blue"), *sides("AB", "BC", "CD", "DE", "EF", "FA"), *[seg(a, b) for a, b in zip(t, t[1:] + t[0])]], show="ABCDEF"))


@D.kind("compare", 3, [("t", 24), ("h", 54), ("P", 36)])
def _(k, v):
    base = ("Зөв гурвалжин ба зөв зургаан өнцөгтийн периметр тэнцүү", "An equilateral triangle and a regular hexagon have equal perimeters")
    why = ("Зургаан өнцөгтийн тал $x$ бол гурвалжны тал $2x$. $x$ талтай зөв гурвалжны талбайг $t$ гэвэл зургаан өнцөгтийн талбай $6t$, гурвалжных $4t$.", "If the hexagon has side $x$, the triangle has side $2x$. Let $t$ be the area of an equilateral triangle with side $x$. The hexagon has area $6t$ and the triangle $4t$.")
    hint = ("Хоёр дүрсийг $x$ талтай ижил жижиг зөв гурвалжнуудад хуваагаарай.", "Cut both figures into the same small equilateral triangles.")
    eq = ("Периметр тэнцүү ч талбай тэнцүү биш.", "The perimeters are equal, but the areas are not.")
    if k == "P":
        a, b = Q(v, 3), Q(v, 6)
        s, h = a * a / 4, 6 * b * b / 4
        return P(f"Зөв гурвалжин ба зөв зургаан өнцөгтийн периметр тус бүр ${v}$. Тэдгээрийн талбайн ялгаврыг хураангуй язгуур хэлбэрээр олоорой.", f"An equilateral triangle and a regular hexagon each have perimeter ${v}$. Find the difference of their areas in simplest radical form.",
                 m((h - s, "√3")), [(m((h, "√3")), "halfway", ("Энэ нь зургаан өнцөгтийн талбай.", "That is the area of the hexagon.")), (m((s, "√3")), "halfway", ("Энэ нь гурвалжны талбай.", "That is the area of the triangle.")), ("$0$", "equal", eq)],
                 (f"Гурвалжны тал ${a}$, талбай ${mix((s, '√3'))}$. Зургаан өнцөгтийн тал ${b}$, талбай ${mix((h, '√3'))}$. Ялгавар ${mix((h-s, '√3'))}$.", f"The triangle has side ${a}$ and area ${mix((s, '√3'))}$. The hexagon has side ${b}$ and area ${mix((h, '√3'))}$. The difference is ${mix((h-s, '√3'))}$."),
                 ("Эхлээд хоёр дүрсийн талыг олоорой.", "Find the side of each figure first."), [f"Eq(6*sqrt(3)/4*{b}**2-sqrt(3)/4*{a}**2, {ch((h-s, '√3'))})"])
    r = Q(3 * v, 2) if k == "t" else Q(2 * v, 3)
    given, ask, en1, en2 = ("Гурвалжны", "зургаан өнцөгтийн", "triangle", "hexagon") if k == "t" else ("Зургаан өнцөгтийн", "гурвалжны", "hexagon", "triangle")
    t = Q(v, 4 if k == "t" else 6)
    return P(f"{base[0]}. {given} талбай ${v}$ бол {ask} талбайг олоорой.", f"{base[1]}. The {en1} has area ${v}$. Find the area of the {en2}.",
             n(r), [(n(v), "equal", eq), (n(2 * v if k == "t" else Q(v, 2)), "mismatch", ("Талын тоо хоёр дахин ялгаатай ч талын урт нь бас ялгаатай.", "One has twice as many sides, but the sides are also of different length.")), (n(t), "halfway", ("Энэ нь $x$ талтай нэг жижиг гурвалжны талбай.", "That is the area of one small triangle with side $x$."))],
             (f"{why[0]} $t = {rat(t)}$, хариу ${rat(r)}$.", f"{why[1]} $t = {rat(t)}$, and the answer is ${rat(r)}$."), hint, [f"Eq({v}*{'Rational(6,4)' if k == 't' else 'Rational(4,6)'}, {S(r)})"])


@D.kind("figure", 3, [2, 4, 6])
def _(t):
    c = t / sqrt(2)
    L = t + 2 * c
    o = [(c, 0), (c + t, 0), (L, c), (L, c + t), (c + t, L), (c, L), (0, c + t), (0, c)]
    T = {f"o{i}": v for i, v in enumerate(o)} | {"a": (0, 0), "b": (L, 0), "c": (L, L), "e": (0, L)}
    for i in range(8):
        near(dist(o[i], o[(i + 1) % 8]), t)
    k = t * t
    near(area(*o), 2 * k * (1 + sqrt(2)))
    return P(f"Квадратын дөрвөн буланг таслахад тал нь ${t}$ зөв найман өнцөгт үлджээ. Найман өнцөгтийн талбайг $a + b\\sqrt{{2}}$ хэлбэрээр бичээрэй.", f"The four corners of a square were cut off, leaving a regular octagon with side ${t}$. Write the area of the octagon in the form $a + b\\sqrt{{2}}$.",
             m((2 * k, ""), (2 * k, "√2")), [(m((3 * k, ""), (2 * k, "√2")), "missing-part", ("Энэ нь бүтэн квадратын талбай. Дөрвөн буланг хасаарай.", "That is the area of the whole square. Take off the four corners.")), (m((Q(11 * k, 4), ""), (2 * k, "√2")), "missing-part", ("Зөвхөн нэг буланг хасжээ.", "Only one corner was taken off.")), (m((k, ""), (k, "√2")), "too-halved")],
             (f"Таслагдсан гурвалжны катет ${mix((Q(t, 2), '√2'))}$. Квадратын тал ${t} + 2 \\cdot {mix((Q(t, 2), '√2'))} = {mix((t, ''), (t, '√2'))}$, талбай нь ${mix((3*k, ''), (2*k, '√2'))}$. Дөрвөн буланг нийлүүлбэл ${k}$. Үлдэх нь ${mix((2*k, ''), (2*k, '√2'))}$.", f"Each corner is a right triangle with legs ${mix((Q(t, 2), '√2'))}$. The square has side ${t} + 2 \\cdot {mix((Q(t, 2), '√2'))} = {mix((t, ''), (t, '√2'))}$ and area ${mix((3*k, ''), (2*k, '√2'))}$. The four corners together are ${k}$. What is left is ${mix((2*k, ''), (2*k, '√2'))}$."),
             ("Таслагдсан булан бүр адил хажуут тэгш өнцөгт гурвалжин, гипотенуз нь найман өнцөгтийн тал.", "Each corner is an isosceles right triangle whose hypotenuse is a side of the octagon."), [f"Eq(expand(({t}+{t}*sqrt(2))**2-{k}), {2*k}+{2*k}*sqrt(2))"],
             fig=fig(T, [("fill", o, "blue"), *[seg(f"o{i}", f"o{(i+1)%8}") for i in range(8)], *[seg(a, b, dashed=True) for a, b in (("o7", "a"), ("a", "o0"), ("o1", "b"), ("b", "o2"), ("o3", "c"), ("c", "o4"), ("o5", "e"), ("e", "o6"))]], notes=[("o4", "o5", -1, t)]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Дугуй ба сектор", "Circles and sectors"),
         ("Дугуйн талбай $\\pi r^2$, тойргийн урт $2\\pi r$, $\\theta$ градусын төв өнцөгтэй сектор, түүний нум нь тэдгээрийн $\\frac{\\theta}{360}$ хэсэг.", "A circle has area $\\pi r^2$ and circumference $2\\pi r$. A sector with a central angle of $\\theta$ degrees and its arc take $\\frac{\\theta}{360}$ of them."),
         ("Дугуй, сектор, сегментийн талбайг олох ба урвуугаар бодох.", "Find areas of circles, sectors and segments, and work back from them."),
         ("Диаметр өгсөн бол эхлээд хагасалж радиусыг олно.", "If a diameter is given, halve it first to get the radius."))


@E.kind("reverse", 1, [(5, 2), (7, 3), (4, 6)])
def _(r, k):
    v = k * (2 * r + k)
    return P(f"Дугуйн радиусыг ${k}$ см уртасгахад талбай нь ${v}\\pi$ см² нэмэгджээ. Анхны радиус хэдэн см байсан бэ?", f"When the radius of a circle was made ${k}$ cm longer, its area grew by ${v}\\pi$ cm². How many centimeters was the original radius?",
             n(r), [(n(r + k), "other-part", ("Энэ нь шинэ радиус.", "That is the new radius.")), (n(Q(v, 2 * k)), "arith", (f"$(r + {k})^2$-ийн ${k}^2$ гишүүнийг орхижээ.", f"The term ${k}^2$ of $(r + {k})^2$ was left out.")), (n(2 * r), "diameter", ("Энэ нь анхны диаметр.", "That is the original diameter."))],
             (f"$\\pi(r + {k})^2 - \\pi r^2 = {v}\\pi$, ${2*k}r + {k*k} = {v}$, $r = {r}$.",) * 2,
             ("Анхны радиусыг $r$ гээд хоёр талбайн ялгаврыг бичээрэй.", "Call the original radius $r$ and write the difference of the two areas."), [f"Eq(({r}+{k})**2-{r}**2, {v})"])


@E.kind("compare", 2, [(36, 20), (19, 10), (51, 30)])
def _(a, b):
    return P(f"Дугуйн талбай ${a}\\%$-иар багасжээ. Тойргийн урт нь хэдэн хувиар багассан бэ?", f"The area of a circle has become ${a}\\%$ smaller. By what percent has its circumference become smaller?",
             f"${b}\\%$", [(f"${a}\\%$", "area-for-length", ("Талбай радиусын квадратаар, тойргийн урт радиусаар өөрчлөгдөнө. Хувь нь өөр гарна.", "The area changes with the square of the radius, the circumference with the radius. The percents differ.")), (f"${dec(Q(a, 2))}\\%$", "area-for-length", ("Хувийг хоёрт хуваах биш, үлдсэн хэсгээс квадрат язгуур авна.", "Do not halve the percent. Take the square root of the share that is left.")), (f"${100-b}\\%$", "other-part", ("Энэ нь үлдсэн хувь.", "That is the percent that is left."))],
             (f"Талбайн үлдсэн хэсэг ${dec(Q(100-a, 100))} = {dec(Q(100-b, 100))}^2$ тул радиус өмнөхийнхөө ${dec(Q(100-b, 100))}$ хэсэг болсон. Тойргийн урт мөн адил, өөрөөр хэлбэл ${b}\\%$-иар багассан.", f"The share of the area left is ${dec(Q(100-a, 100))} = {dec(Q(100-b, 100))}^2$, so the radius was multiplied by ${dec(Q(100-b, 100))}$. The circumference changes in the same way, so it is ${b}\\%$ smaller."),
             ("Радиус $k$ дахин өөрчлөгдвөл талбай $k^2$ дахин өөрчлөгдөнө.", "When the radius is multiplied by $k$, the area is multiplied by $k^2$."), [f"Eq((1-Rational({b},100))**2, 1-Rational({a},100))"])


@E.kind("reverse", 2, [(6, 2), (10, 5), (9, 6)])
def _(R_, r):
    t = Q(360 * r * r, R_ * R_)
    return P(f"${R_}$ радиустай секторын талбай ${r}$ радиустай дугуйн талбайтай тэнцүү. Секторын төв өнцөг хэдэн градус вэ?", f"A sector with radius ${R_}$ has the same area as a circle with radius ${r}$. How many degrees is the central angle of the sector?",
             f"${t}^\\circ$", [(f"${rat(Q(360*r, R_))}^\\circ$", "area-once", ("Радиусуудын харьцааг квадрат зэрэгт дэвшүүлээгүй байна.", "The ratio of the radii was not squared.")), (f"${360-t}^\\circ$", "other-part", ("Энэ нь дугуйн үлдсэн хэсгийн төв өнцөг.", "That is the central angle of the rest of the circle.")), (f"${rat(t/2)}^\\circ$", "too-halved")],
             (f"Секторын төв өнцгийг $\\theta$ гэе. ${F('\\theta', 360)} \\cdot \\pi \\cdot {R_}^2 = \\pi \\cdot {r}^2$, $\\theta = 360^\\circ \\cdot {F(r*r, R_*R_)} = {t}^\\circ$.", f"Let the central angle be $\\theta$. ${F('\\theta', 360)} \\cdot \\pi \\cdot {R_}^2 = \\pi \\cdot {r}^2$, $\\theta = 360^\\circ \\cdot {F(r*r, R_*R_)} = {t}^\\circ$."),
             ("Хоёр талбайг бичээд тэнцүүлээрэй.", "Write both areas and set them equal."), [f"Eq(Rational({t},360)*{R_}**2, {r}**2)"])


@E.kind("multi-step", 2, [(5, 18), (6, 22), (8, 28)])
def _(r, p):
    l = p - 2 * r
    assert 0 < l < 2 * pi * r
    s = Q(l * r, 2)
    return P(f"Секторын радиус ${r}$, периметр ${p}$. Секторын талбайг олоорой.", f"A sector has radius ${r}$ and perimeter ${p}$. Find its area.",
             n(s), [(n(Q(p * r, 2)), "whole-for-part", ("Бүтэн периметрийг нумын урт гэж авчээ. Хоёр радиусыг хасаарай.", "The whole perimeter was taken for the arc. Take off the two radii.")), (n(2 * s), "no-half"), (n(l), "halfway", ("Энэ нь нумын урт.", "That is the length of the arc."))],
             (f"Нумын урт ${p} - 2 \\cdot {r} = {l}$. Сектор нь дугуйн ${F(l, f'2\\pi \\cdot {r}')}$ хэсэг тул $S = {F(l, f'2\\pi \\cdot {r}')} \\cdot \\pi \\cdot {r}^2 = {F(f'{l} \\cdot {r}', 2)} = {s}$.", f"The arc is ${p} - 2 \\cdot {r} = {l}$ long. The sector is ${F(l, f'2\\pi \\cdot {r}')}$ of the circle, so $S = {F(l, f'2\\pi \\cdot {r}')} \\cdot \\pi \\cdot {r}^2 = {F(f'{l} \\cdot {r}', 2)} = {s}$."),
             ("Нум тойргийн уртын ямар хэсэг байна, сектор дугуйн талбайн мөн тийм хэсэг байна.", "The sector is the same share of the circle as its arc is of the circumference."), [f"Eq(Rational({p}-2*{r},2*{r})*{r}**2, {s})"])


@E.kind("figure", 2, [(8, 6), (24, 10), (15, 8)])
def _(a, b):
    c2 = a * a + b * b
    c = int(sqrt(c2))
    assert c * c == c2
    k = Q(c2, 4)
    T = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "O": (a / 2, b / 2)}
    q = [("fill", bow(T["O"], c / 2, 0, 360, 72), "blue"), ("fill", [T[i] for i in "ABCD"], "paper"), circle("O", c / 2), *sides("AB", "BC", "CD", "DA")]
    return P(f"Зурагт ${a} \\times {b}$ хэмжээтэй $ABCD$ тэгш өнцөгт тойрогт багтжээ. Будсан хэсгийн талбайг $\\pi$-ээр илэрхийлээрэй.", f"In the figure the ${a} \\times {b}$ rectangle $ABCD$ is inscribed in a circle. Find the area of the shaded part in terms of $\\pi$.",
             m((k, "π"), (-a * b, "")), [(m((4 * k, "π"), (-a * b, "")), "diameter", ("Диагональ нь диаметр. Радиус нь түүний хагас.", "The diagonal is the diameter. The radius is half of it.")), (m((c, "π"), (-a * b, "")), "circumference", ("Талбайн оронд тойргийн уртыг авчээ.", "The circumference was used in place of the area.")), (p_(k), "missing-part", ("Энэ нь бүтэн дугуйн талбай. Тэгш өнцөгтийг хасаарай.", "That is the area of the whole circle. Take off the rectangle."))],
             (f"$ABC$ өнцөг тэгш тул $AC$ нь диаметр: $AC = {R(f'{a}^2 + {b}^2')} = {c}$, $r = {rat(Q(c, 2))}$. Дугуйн талбай ${mix((k, 'π'))}$, тэгш өнцөгтийнх ${a*b}$. Будсан хэсэг ${mix((k, 'π'), (-a*b, ''))}$.", f"Angle $ABC$ is a right angle, so $AC$ is a diameter: $AC = {R(f'{a}^2 + {b}^2')} = {c}$, $r = {rat(Q(c, 2))}$. The circle has area ${mix((k, 'π'))}$ and the rectangle ${a*b}$. The shaded part is ${mix((k, 'π'), (-a*b, ''))}$."),
             ("Тэгш өнцөгтийн диагональ тойргийн юу нь болох вэ?", "What is the diagonal of the rectangle for the circle?"), [f"Eq(pi*({a}**2+{b}**2)/4-{a*b}, {ch((k, 'π'), (-a*b, ''))})"],
             fig=fig(T, q, show="ABCD", notes=[("A", "B", 1, a), ("B", "C", 1, b)], height=200))


@E.kind("figure", 3, [(6, 90), (12, 60), (6, 120)])
def _(r, t):
    k = Q(360 - t, 360) * r * r
    tr = (Q(r * r, 2), "") if t == 90 else (Q(r * r, 4), "√3")
    neg = (-tr[0], tr[1])
    a0, a1 = 90 - t / 2, 90 + t / 2
    T = {"O": (0, 0), "A": bow((0, 0), r, a1, a1, 1)[0], "B": bow((0, 0), r, a0, a0, 1)[0]}
    near(area(T["O"], T["A"], T["B"]), float(tr[0]) * (sqrt(3) if tr[1] else 1))
    return P(f"Зурагт $O$ төвтэй, ${r}$ радиустай дугуйг $AB$ хөвч хоёр хуваажээ. $\\angle AOB = {t}^\\circ$ бол будсан том хэсгийн талбайн яг утгыг олоорой.", f"In the figure the chord $AB$ cuts the circle with center $O$ and radius ${r}$ into two parts, and $\\angle AOB = {t}^\\circ$. Find the exact area of the larger, shaded part.",
             m((k, "π"), tr), [(m((k, "π"), neg), "sign", ("$OAB$ гурвалжин будсан хэсэгт орно. Түүнийг хасах биш, нэмнэ.", "Triangle $OAB$ is in the shaded part. Add it instead of taking it off.")), (p_(k), "missing-part", ("$OAB$ гурвалжныг орхижээ.", "Triangle $OAB$ was left out.")), (m((Q(t, 360) * r * r, "π"), neg), "other-part", ("Энэ нь жижиг хэсгийн талбай.", "That is the area of the smaller part."))],
             (f"Будсан хэсэг ${360-t}^\\circ$ сектор ба $OAB$ гурвалжнаас тогтоно. Сектор ${F(360-t, 360)} \\cdot \\pi \\cdot {r}^2 = {mix((k, 'π'))}$, гурвалжин ${F(1, 2)} \\cdot {r}^2 \\cdot \\sin{t}^\\circ = {mix(tr)}$. Нийт ${mix((k, 'π'), tr)}$.", f"The shaded part is a sector of ${360-t}^\\circ$ together with triangle $OAB$. The sector is ${F(360-t, 360)} \\cdot \\pi \\cdot {r}^2 = {mix((k, 'π'))}$ and the triangle is ${F(1, 2)} \\cdot {r}^2 \\cdot \\sin{t}^\\circ = {mix(tr)}$. In all ${mix((k, 'π'), tr)}$."),
             ("Том хэсгийг сектор ба гурвалжинд хуваагаарай.", "Split the larger part into a sector and a triangle."), [f"Eq(pi*{r}**2*Rational({360-t},360)+Rational({r*r},2)*sin(pi*{t}/180), {ch((k, 'π'), tr)})"],
             fig=fig(T, [("fill", bow((0, 0), r, a1, a0 + 360, 60), "blue"), circle("O", r), *sides("OA", "OB", "AB")], show="OAB", height=210))


# ---------------------------------------------------------------- F
FF = Part("F", 3, ("Нийлмэл ба будсан дүрс", "Composite and shaded figures"),
          ("Дүрсийг мэддэг хэсгүүдэд хувааж, хэрэгтэйг нь нэмж, илүүг нь хасна.", "Split the figure into shapes you know, add what belongs and take off what does not."),
          ("Нум ба хэрчмээр хүрээлэгдсэн дүрсийн талбай, периметрийг олох.", "Find areas and perimeters of figures bounded by arcs and segments."),
          ("Нумыг нөхөж бүтэн дугуй, сектор болгоорой. Хариунд $\\pi$-г үлдээнэ.", "Complete the arcs to circles or sectors. Leave $\\pi$ in the answer."))


@FF.kind("figure", 1, [(9, 6), (10, 7), (8, 3)])
def _(a, b):
    T = {"a": (0, 0), "b": (a, 0), "c": (a, a), "e": (0, a), "p": (a - 0.4 * b, 0.35 * a), "q": (a + 0.6 * b, 0.35 * a), "r": (a + 0.6 * b, 0.35 * a + b), "s": (a - 0.4 * b, 0.35 * a + b), "u": (a, 0.35 * a), "v": (a, min(a, 0.35 * a + b)), "w": (a - 0.4 * b, min(a, 0.35 * a + b))}
    ob = [polygon("a", "b", "c", "e", fill=True, color="blue"), polygon("p", "q", "r", "s", fill=True, color="blue"), polygon("p", "u", "v", "w", fill="paper")]
    return P(f"Зурагт талууд нь ${a}$ ба ${b}$ хоёр квадрат давхцаж, давхцаагүй хоёр хэсэг нь будагджээ. Будсан хоёр хэсгийн талбайн ялгаврыг олоорой.", f"In the figure two squares with sides ${a}$ and ${b}$ overlap, and the two parts that do not overlap are shaded. Find the difference between the areas of the two shaded parts.",
             n(a * a - b * b), [(n((a - b) ** 2), "arith", ("Талуудын ялгаврыг квадрат зэрэгт дэвшүүлжээ. Талбайнуудыг хасна.", "The difference of the sides was squared. Subtract the areas.")), (n(a * a + b * b), "sign", ("Талбайнуудыг нэмжээ. Ялгаврыг асуусан.", "The areas were added. The question asks for the difference.")), (n(a - b), "halfway", ("Энэ нь талуудын ялгавар.", "That is the difference of the sides."))],
             (f"Давхцсан хэсгийг $x$ гэе. Ялгавар $({a}^2 - x) - ({b}^2 - x) = {a*a} - {b*b} = {a*a-b*b}$. $x$ хэд байх нь хамаагүй.", f"Let $x$ be the area of the overlap. The difference is $({a}^2 - x) - ({b}^2 - x) = {a*a} - {b*b} = {a*a-b*b}$, whatever $x$ is."),
             ("Давхцсан хэсгийн талбайг $x$ гэж тэмдэглээрэй.", "Call the area of the overlap $x$."), [f"Eq(expand(({a}**2-x)-({b}**2-x)), {a*a-b*b})"],
             fig=fig(T, [*ob, *sides("ab", "bc", "ce", "ea", "pq", "qr", "rs", "sp")], notes=[("a", "b", -1, a), ("q", "r", -1, b)]))


@FF.kind("figure", 2, [("star", 8), ("wave", 6), ("bumps", 5)])
def _(k, a):
    r = a / 2
    sq = [(0, 0), (a, 0), (a, a), (0, a)]
    T = dict(zip("abce", sq))
    if k == "star":
        out = bow((0, 0), r, 90, 0) + bow((a, 0), r, 180, 90) + bow((a, a), r, 270, 180) + bow((0, a), r, 360, 270)
        st = (f"Зурагт квадратын тал ${a}$. Будсан дүрсийг квадратын оройнууд дээр төвтэй, ${a//2}$ радиустай дөрвөн нум хүрээлнэ.", f"In the figure the square has side ${a}$. The shaded figure is bounded by four arcs with radius ${a//2}$ and centers at the corners of the square.")
        ts, wh = [(a, "π")], (f"Дөрвөн нум нийлээд ${a//2}$ радиустай нэг бүтэн тойрог болно: $2\\pi \\cdot {a//2} = {a}\\pi$.", f"The four arcs together make one whole circle with radius ${a//2}$: $2\\pi \\cdot {a//2} = {a}\\pi$.")
        bad = [(m((4 * a, ""), (a, "π")), "extra-part", ("Квадратын талууд будсан дүрсийн хүрээнд орохгүй.", "The sides of the square are not on the edge of the shaded figure.")), (m((a * a, ""), (-Q(a * a, 4), "π")), "area", ("Энэ нь будсан дүрсийн талбай.", "That is the area of the shaded figure.")), (p_(2 * a), "diameter", ("Нумын радиус нь квадратын талын хагас.", "The radius of the arcs is half of the side."))]
    elif k == "wave":
        out = [(0, 0), (a, 0)] + bow((a, r), r, -90, 90) + [(0, a)] + bow((0, r), r, 90, -90)
        st = (f"Зурагт тал нь ${a}$ квадратын зүүн талаас хагас дугуй таслан авч, баруун талд нь ижил хагас дугуй нэмжээ.", f"In the figure a semicircle was cut out of the left side of a square with side ${a}$, and an equal semicircle was added on the right side.")
        ts, wh = [(2 * a, ""), (a, "π")], (f"Хоёр хэвтээ тал $2 \\cdot {a} = {2*a}$. Хоёр хагас тойрог нийлээд ${a//2}$ радиустай бүтэн тойрог: ${a}\\pi$.", f"The two horizontal sides are $2 \\cdot {a} = {2*a}$. The two semicircles together make a whole circle with radius ${a//2}$: ${a}\\pi$.")
        bad = [(n(4 * a), "area", ("Талбай өөрчлөгдөөгүй ч периметр өөрчлөгдсөн. Нум хэрчмээс урт.", "The area has not changed, but the perimeter has. An arc is longer than the segment.")), (m((4 * a, ""), (a, "π")), "extra-part", ("Хоёр босоо тал хүрээнд орохоо больсон.", "The two vertical sides are no longer on the edge.")), (m((2 * a, ""), (2 * a, "π")), "diameter", ("Хагас тойргийн диаметр нь квадратын тал.", "The side of the square is the diameter of a semicircle."))]
    else:
        out = bow((r, 0), r, 180, 360) + bow((a, r), r, -90, 90) + bow((r, a), r, 0, 180) + bow((0, r), r, 90, 270)
        st = (f"Зурагт тал нь ${a}$ квадратын тал бүр дээр гадагш нь хагас дугуй байгуулжээ.", f"In the figure a semicircle is drawn outwards on each side of a square with side ${a}$.")
        ts, wh = [(2 * a, "π")], (f"Нэг хагас тойргийн урт ${F(1, 2)} \\cdot \\pi \\cdot {a}$. Дөрөв нь $4 \\cdot {F(1, 2)} \\cdot \\pi \\cdot {a} = {2*a}\\pi$.", f"One semicircle has length ${F(1, 2)} \\cdot \\pi \\cdot {a}$. All four are $4 \\cdot {F(1, 2)} \\cdot \\pi \\cdot {a} = {2*a}\\pi$.")
        bad = [(m((4 * a, ""), (2 * a, "π")), "extra-part", ("Квадратын талууд дүрсийн дотор үлдсэн, хүрээнд орохгүй.", "The sides of the square are inside the figure, not on its edge.")), (p_(4 * a), "diameter", ("Диаметрийг радиус гэж авчээ.", "The diameter was taken for the radius.")), (m((a * a, ""), (Q(a * a, 2), "π")), "area", ("Энэ нь дүрсийн талбай.", "That is the area of the figure."))]
    return P(f"{st[0]} Будсан дүрсийн периметрийн яг утгыг олоорой.", f"{st[1]} Find the exact perimeter of the shaded figure.",
             m(*ts), bad, wh, ("Дүрсийн хүрээг нэг тойрч, ямар нум, хэрчмүүд орж байгааг тоолоорой.", "Go once around the edge and count the arcs and segments on it."),
             [f"Eq({ch(*ts)}, {dict(star=f'4*2*pi*Rational({a},2)/4', wave=f'2*{a}+2*pi*Rational({a},2)', bumps=f'4*pi*Rational({a},2)')[k]})"],
             fig=fig(T, [("fill", out, "blue"), *sides("ab", "bc", "ce", "ea", **({} if k == "star" else {"dashed": True}))], notes=[("a", "b", -1 if k != "bumps" else 1, a)], height=200))


@FF.kind("figure", 2, [10, 14, 12])
def _(c):
    e = c // 2
    r = 0.75 * e
    Rr = hypot(r, e)
    T = {"O": (0, 0), "A": (-e, r), "B": (e, r), "T": (0, r)}
    return P(f"Зурагт нэг төвтэй хоёр тойрог байна. Том тойргийн $AB = {c}$ хөвч жижиг тойргийг шүргэнэ. Будсан цагирагийн талбайг $\\pi$-ээр илэрхийлээрэй.", f"The two circles in the figure have the same center. The chord $AB = {c}$ of the large circle is tangent to the small one. Find the area of the shaded ring in terms of $\\pi$.",
             p_(e * e), [(p_(c * c), "diameter", ("Хөвчийг хагаслаагүй байна. Шүргэлтийн цэг $AB$-г хагаслана.", "The chord was not halved. The point of tangency is the midpoint of $AB$.")), (p_(c), "circumference", ("Тойргийн уртын томьёог хэрэглэжээ. Талбайд радиусуудын квадратын ялгавар хэрэгтэй.", "The formula for circumference was used. The area needs the difference of the squares of the radii.")), (p_(Q(e * e, 2)), "too-halved")],
             (f"$O$ нь төв, $T$ нь шүргэлтийн цэг бол $OT \\perp AB$, $AT = {e}$. Радиусууд $R$, $r$ бол $R^2 - r^2 = AT^2 = {e*e}$. Цагирагийн талбай $\\pi R^2 - \\pi r^2 = {e*e}\\pi$.", f"Let $O$ be the center and $T$ the point of tangency. Then $OT \\perp AB$ and $AT = {e}$. For the radii $R$ and $r$, $R^2 - r^2 = AT^2 = {e*e}$. The ring has area $\\pi R^2 - \\pi r^2 = {e*e}\\pi$."),
             ("Радиусуудыг тус тусад нь олох шаардлагагүй. Зөвхөн $R^2 - r^2$ хэрэгтэй.", "There is no need to find the two radii. Only $R^2 - r^2$ matters."), [f"Eq(pi*((9+Rational({c},2)**2)-9), {e*e}*pi)"],
             fig=fig(T, [("fill", bow((0, 0), Rr, 0, 360, 72), "blue"), ("fill", bow((0, 0), r, 0, 360, 72), "paper"), circle("O", Rr), circle("O", r), seg("A", "B")], show="AB", height=200))


@FF.kind("modelling", 2, [(20, 10, 2), (25, 12, 3), (15, 8, 1)])
def _(l, w, t):
    k = 2 * (l + w) * t
    T = {"a": (0, 0), "b": (l, 0), "c": (l, w), "e": (0, w)}
    out = bow((0, 0), t, 180, 270) + bow((l, 0), t, 270, 360) + bow((l, w), t, 0, 90) + bow((0, w), t, 90, 180)
    T |= {"u": (l * 0.5, w), "v": (l * 0.5, w + t)}
    return P(f"${l}$ м урт, ${w}$ м өргөн тэгш өнцөгт усан сангийн гадуур зам тавьжээ. Замд усан сангийн ирмэг хүртэлх зай нь ${t}$ м-ээс ихгүй бүх газар орсон тул зураг дээрх шиг булан нь дугуй. Замын талбай хэдэн м² вэ? $\\pi$-ээр илэрхийлээрэй.",
             f"A path was laid around a rectangular pool ${l}$ m long and ${w}$ m wide. It covers all the ground that is not more than ${t}$ m from the edge of the pool, so its corners are round, as in the figure. How many square meters is the path? Give the answer in terms of $\\pi$.",
             m((k, ""), (t * t, "π")), [(n(k + 4 * t * t), "shape", ("Булангууд квадрат биш, радиус нь замын өргөнтэй тэнцүү секторууд.", "The corners are not squares. They are sectors whose radius is the width of the path.")), (n(k), "missing-part", ("Дөрвөн буланг орхижээ.", "The four corners were left out.")), (m((k, ""), (Q(t * t, 4), "π")), "missing-part", ("Дөрвөн булангаас зөвхөн нэгийг нь нэмжээ.", "Only one of the four corners was added."))],
             (f"Дөрвөн тэгш өнцөгт зурвас: $2 \\cdot ({l} + {w}) \\cdot {t} = {k}$. Дөрвөн булангийн сектор тус бүр $90^\\circ$, нийлээд ${t}$ м радиустай бүтэн дугуй: ${mix((t*t, 'π'))}$. Нийт ${mix((k, ''), (t*t, 'π'))}$ м².", f"The four rectangular strips are $2 \\cdot ({l} + {w}) \\cdot {t} = {k}$. The four corner sectors of $90^\\circ$ make one whole circle with radius ${t}$ m: ${mix((t*t, 'π'))}$. In all ${mix((k, ''), (t*t, 'π'))}$ m²."),
             ("Замыг дөрвөн зурвас, дөрвөн буланд хуваагаарай.", "Split the path into four strips and four corners."), [f"Eq(2*({l}+{w})*{t}+4*pi*{t}**2/4, {ch((k, ''), (t*t, 'π'))})"],
             fig=fig(T, [("fill", out, "blue"), ("fill", [T[i] for i in "abce"], "paper"), *sides("ab", "bc", "ce", "ea")], notes=[("a", "b", 1, l), ("b", "c", 1, w)]))


@FF.kind("modelling", 3, [(3, 5), (4, 3), (2, 7)])
def _(N, r):
    c = {2: [(0, 0), (2 * r, 0)], 3: [(0, 0), (2 * r, 0), (r, r * sqrt(3))], 4: [(0, 0), (2 * r, 0), (2 * r, 2 * r), (0, 2 * r)]}[N]
    T = {f"c{i}": v for i, v in enumerate(c)}
    ob = [circle(f"c{i}", r) for i in range(N)]
    out = []
    for i in range(N):
        a, b, z = c[i], c[(i + 1) % N], c[i - 1]
        nx = lambda p, q: degrees(atan2(q[1] - p[1], q[0] - p[0])) - 90
        s, e = nx(z, a), nx(a, b)
        while e < s:
            e += 360
        out += bow(a, r, s, e, 24)
    ob_ = [polygon_line(T, out)]
    word = {2: ("хоёр", "Two"), 3: ("гурван", "Three"), 4: ("дөрвөн", "Four")}[N]
    k = 2 * r * N
    shp = {2: ("хоёр хэрчим тус бүр", "Two straight pieces, each"), 3: ("гурван хэрчим тус бүр", "Three straight pieces, each"), 4: ("дөрвөн хэрчим тус бүр", "Four straight pieces, each")}[N]
    per = {2: ("хоёр", "two"), 3: ("гурван", "three"), 4: ("дөрвөн", "four")}[N]
    return P(f"Радиус нь ${r}$ см {word[0]} хоолойг утсаар чанга боожээ. Зурагт хоолойнуудыг үзүүр талаас нь харуулав. Утасны нэг ороолтын урт хэдэн см вэ? $\\pi$-ээр илэрхийлээрэй.", f"{word[1]} pipes with radius ${r}$ cm are tied tightly with wire. The figure shows the pipes from the end. How many centimeters of wire go once around them? Give the answer in terms of $\\pi$.",
             m((k, ""), (2 * r, "π")), [(n(k), "missing-part", ("Хоолойг ороосон нумуудыг орхижээ.", "The arcs around the pipes were left out.")), (m((k, ""), (2 * r * N, "π")), "extra-part", ("Хоолой бүрийн бүтэн тойргийг нэмжээ. Нумууд нийлээд нэг л тойрог болно.", "A whole circle was added for every pipe. The arcs together make only one circle.")), (m((2 * k, ""), (2 * r, "π")), "diameter", ("Шулуун хэрчим бүр нэг диаметртэй тэнцүү.", "Each straight piece is one diameter long."))],
             (f"{shp[0].capitalize()} төвүүдийн хоорондох зай ${2*r}$-тай тэнцүү: ${N} \\cdot {2*r} = {k}$. Нумууд нийлээд нэг бүтэн тойрог: $2\\pi \\cdot {r} = {2*r}\\pi$. Нийт ${mix((k, ''), (2*r, 'π'))}$ см.".replace(f"${2*r}$-тай", W(2 * r, "com")), f"{shp[1]} as long as the distance between centers, ${2*r}$: ${N} \\cdot {2*r} = {k}$. The arcs together make one whole circle: $2\\pi \\cdot {r} = {2*r}\\pi$. In all ${mix((k, ''), (2*r, 'π'))}$ cm."),
             ("Утсыг шулуун хэрчим ба нумуудад хуваагаарай. Нумууд нийлээд хэдэн градус болох вэ?", "Split the wire into straight pieces and arcs. How many degrees do the arcs make together?"), [f"Eq({N}*2*{r}+2*pi*{r}, {ch((k, ''), (2*r, 'π'))})"],
             fig=fig(T, [*ob, *ob_], height=190))


def polygon_line(T, pts):
    """An unfilled closed outline through sampled points, added to T."""
    ids = [f"w{i}" for i in range(len(pts))]
    T |= dict(zip(ids, pts))
    return polygon(*ids, color="accent")


@FF.kind("figure", 2, [6, 10, 4])
def _(a):
    T = {"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a)}
    leaf = bow((0, a), a, 270, 360) + bow((a, 0), a, 90, 180)
    k = Q(a * a, 2)
    return P(f"Зурагт $ABCD$ квадратын тал ${a}$. $B$ ба $D$ оройд төвтэй, ${a}$ радиустай хоёр нумын хоорондох хэсгийг буджээ. Будсан хэсгийн талбайг $\\pi$-ээр илэрхийлээрэй.", f"In the figure the square $ABCD$ has side ${a}$. The part between two arcs with radius ${a}$ and centers at $B$ and $D$ is shaded. Find its area in terms of $\\pi$.",
             m((k, "π"), (-a * a, "")), [(m((a * a, ""), (-k / 2, "π")), "other-part", ("Энэ нь квадратын нэг секторт ороогүй хэсэг.", "That is the part of the square outside one of the sectors.")), (p_(k), "double", ("Хоёр секторын нийлбэрээс квадратыг хасаагүй байна.", "The square was not taken off the sum of the two sectors.")), (p_(k / 2), "halfway", ("Энэ нь нэг секторын талбай.", "That is the area of one sector."))],
             (f"Хоёр $90^\\circ$ сектор нийлээд квадратыг бүрхэхдээ будсан хэсгийг хоёр удаа тоолно. Иймд талбай $2 \\cdot {F(1, 4)} \\cdot \\pi \\cdot {a}^2 - {a}^2 = {mix((k, 'π'), (-a*a, ''))}$.", f"Two sectors of $90^\\circ$ cover the square and count the shaded part twice. So its area is $2 \\cdot {F(1, 4)} \\cdot \\pi \\cdot {a}^2 - {a}^2 = {mix((k, 'π'), (-a*a, ''))}$."),
             ("Хоёр секторын талбайг нэмбэл квадратаас хэдээр илүү гарах вэ?", "Add the areas of the two sectors. By how much is that more than the square?"), [f"Eq(2*pi*{a}**2/4-{a}**2, {ch((k, 'π'), (-a*a, ''))})"],
             fig=fig(T, [("fill", leaf, "blue"), *sides("AB", "BC", "CD", "DA")], show="ABCD", height=200))


@FF.kind("modelling", 3, [(6, 4, 2), (8, 6, 4), (10, 8, 6)])
def _(L, a, b):
    assert a < L and b < L and L <= a + b
    k = Q(3 * L * L, 4) + Q((L - a) ** 2, 4) + Q((L - b) ** 2, 4)
    assert k.q == 1
    # the shed is to the left and below the corner O = (0, 0): a wide, b deep
    T = {"O": (0, 0), "p": (-a, 0), "q": (-a, -b), "r": (0, -b), "t": (-4, -b)}
    gr = bow((0, 0), L, -90, 180, 60) + bow((-a, 0), L - a, 180, 270) + [(-a, 0), (0, 0), (0, -b)] + bow((0, -b), L - b, 180, 270)
    return P(f"${a}$ м урт, ${b}$ м өргөн тэгш өнцөгт саравчны $O$ буланд ямааг ${L}$ м олсоор гаднаас нь уяжээ. Зурагт ямаа хүрч идэж чадах бэлчээрийг буджээ. Түүний талбай хэдэн м² вэ? $\\pi$-ээр илэрхийлээрэй.", f"A goat is tied outside to the corner $O$ of a rectangular shed ${a}$ m long and ${b}$ m wide, with a rope of ${L}$ m. The grass it can reach is shaded in the figure. How many square meters is it? Give the answer in terms of $\\pi$.",
             p_(k), [(p_(L * L), "extra-part", ("Энэ нь бүтэн дугуй. Саравч нэг хэсгийг нь халхална.", "That is a whole circle. The shed is in the way.")), (p_(Q(3 * L * L, 4)), "missing-part", ("Олс хоёр буланг тойрох үеийн жижиг секторуудыг орхижээ.", "The small sectors were left out. They appear when the rope bends round the other corners.")), (p_(Q(3 * L * L, 4) + Q((L - b) ** 2, 4)), "missing-part", ("Жижиг хоёр секторын зөвхөн нэгийг нь нэмжээ.", "Only one of the two small sectors was added."))],
             (f"$270^\\circ$ сектор: ${F(3, 4)} \\cdot \\pi \\cdot {L}^2 = {mix((Q(3*L*L, 4), 'π'))}$. Саравчны талыг дагаад олс буланг тойроход ${L} - {a} = {L-a}$ ба ${L} - {b} = {L-b}$ м радиустай $90^\\circ$ секторууд нэмэгдэнэ: ${mix((Q((L-a)**2, 4), 'π'))}$ ба ${mix((Q((L-b)**2, 4), 'π'))}$. Нийт ${k}\\pi$ м².", f"The sector of $270^\\circ$ is ${F(3, 4)} \\cdot \\pi \\cdot {L}^2 = {mix((Q(3*L*L, 4), 'π'))}$. When the rope runs along a wall and bends round the next corner, it adds sectors of $90^\\circ$ with radii ${L} - {a} = {L-a}$ and ${L} - {b} = {L-b}$ m: ${mix((Q((L-a)**2, 4), 'π'))}$ and ${mix((Q((L-b)**2, 4), 'π'))}$. In all ${k}\\pi$ m²."),
             ("Олс саравчны буланг тойрсны дараа хэдэн метр үлдэх вэ?", "How many meters of rope are left after it reaches the next corner?"), [f"Eq(Rational(3,4)*{L}**2+Rational(({L}-{a})**2,4)+Rational(({L}-{b})**2,4), {k})"],
             fig=fig(T, [("fill", gr, "blue"), *sides("Op", "pq", "qr", "rO")], show="O", notes=[("t", "r", -1, a), ("r", "O", -1, b)], height=210))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг ол, боломжтойг шалга", "Find the mistake and test the data"),
         ("Хэн нэгний бодолтыг уншиж, алдааг нь олоод зөв хариуг бичнэ.", "Read the work, find what went wrong and write the correct answer."),
         ("Талбай, периметрийн түгээмэл алдааг таньж засах.", "Recognize and correct common mistakes with area and perimeter."),
         ("Өндөр перпендикуляр уу, радиус мөн үү, хүрээнд бүх хэсэг орсон уу гэж шалгаарай.", "Ask whether the height is perpendicular, whether it is really the radius, and whether the whole edge was counted."))


@G.kind("find-the-mistake", 1, [("Номин", "Nomin", 10, 12), ("Тулга", "Tulga", 13, 10), ("Сараа", "Saraa", 17, 16)])
def _(mn, en, c, a):
    h = int(sqrt(c * c - a * a // 4))
    assert h * h + a * a // 4 == c * c
    s = a * h // 2
    return P(f"Гурвалжны талууд ${c}$, ${c}$, ${a}$. {mn} талбайг нь ${F(1, 2)} \\cdot {a} \\cdot {c} = {a*c//2}$ гэж олжээ. Зөв талбайг олоорой.", f"A triangle has sides ${c}$, ${c}$ and ${a}$. {en} found its area as ${F(1, 2)} \\cdot {a} \\cdot {c} = {a*c//2}$. Find the correct area.",
             n(s), [(n(a * c // 2), "slant", ("Энэ бол бодлогод өгсөн алдаатай хариу. Налуу талыг өндөр гэж авсан.", "That is the wrong answer in the problem. A slanted side was used as the height.")), (n(2 * s), "no-half"), (n(h), "halfway", ("Энэ нь өндөр.", "That is the height."))],
             (f"${a}$ суурьт буулгасан өндөр түүнийг хагаслана: $h = {R(f'{c}^2 - {a//2}^2')} = {h}$. $S = {F(1, 2)} \\cdot {a} \\cdot {h} = {s}$. {mn} өндрийн оронд ${c}$ талыг авчээ.", f"The height to the base ${a}$ halves it: $h = {R(f'{c}^2 - {a//2}^2')} = {h}$. $S = {F(1, 2)} \\cdot {a} \\cdot {h} = {s}$. {en} used the side ${c}$ in place of the height."),
             ("Адил хажуут гурвалжны өндөр суурийг хагаслана.", "The height of an isosceles triangle halves the base."), [f"Eq(Rational({a},2)*sqrt({c}**2-Rational({a},2)**2), {s})"])


@G.kind("find-the-mistake", 2, [("Бат", "Bat", 7, 3), ("Анар", "Anar", 10, 6), ("Оюу", "Oyu", 9, 5)])
def _(mn, en, a, b):
    w, r = (a - b) ** 2, a * a - b * b
    return P(f"Цагирагийн гадна радиус ${a}$, дотор радиус ${b}$. {mn} талбайг нь $\\pi({a} - {b})^2 = {w}\\pi$ гэж олжээ. Зөв талбай үүнээс хэдээр их вэ? $\\pi$-ээр илэрхийлээрэй.", f"A ring has outer radius ${a}$ and inner radius ${b}$. {en} found its area as $\\pi({a} - {b})^2 = {w}\\pi$. By how much is the correct area greater? Give the answer in terms of $\\pi$.",
             p_(r - w), [(p_(r), "halfway", ("Энэ нь зөв талбай. Хоёр хариуны ялгаврыг асуусан.", "That is the correct area. The question asks for the difference of the two answers.")), (p_(w), "mismatch", ("Энэ бол бодлогод өгсөн буруу талбай.", f"That is the wrong area that {en} found.")), (p_(r + w), "sign", ("Хоёр талбайг нэмжээ. Хасах ёстой.", "The two areas were added. Subtract them."))],
             (f"Зөв талбай $\\pi \\cdot {a}^2 - \\pi \\cdot {b}^2 = {r}\\pi$. Ялгавар ${r}\\pi - {w}\\pi = {r-w}\\pi$.", f"The correct area is $\\pi \\cdot {a}^2 - \\pi \\cdot {b}^2 = {r}\\pi$. The difference is ${r}\\pi - {w}\\pi = {r-w}\\pi$."),
             ("Цагираг бол том дугуйгаас жижиг дугуйг хассан хэсэг.", "A ring is a large circle with a small circle taken out."), [f"Eq({a}**2-{b}**2-({a}-{b})**2, {r-w})"])


TAB = [([(10, 6, 3, 5), (8, 12, 6, 4), (9, 5, 4, Q(36, 5)), (6, 4, 5, Q(15, 2))], 3), ([(10, 5, 3, 6), (12, 8, 6, 10), (15, 10, 4, 6), (7, 14, 8, 4)], 1), ([(5, 4, 6, Q(15, 2)), (20, 15, 9, 12), (6, 9, 6, 4), (16, 10, 5, 8)], 0)]


@G.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    rows, bad = TAB[i]
    L = "KLMN"
    ok = lambda a, b, h, k: a * h == b * k and h <= b and k <= a
    assert [j for j, r in enumerate(rows) if not ok(*r)] == [bad]
    a, b, h, k = rows[bad]
    tb = table(["", "$a$", "$b$", "$h_a$", "$h_b$"], [[f"${L[j]}$", *[d(v) for v in r]] for j, r in enumerate(rows)])
    if a * h == b * k:
        why = (f"${L[bad]}$ параллелограммд $h_a = {dec(h)}$ нь $b = {b}$ талаас урт. Өндөр налуу талаасаа урт байж чадахгүй.", f"In ${L[bad]}$ the height $h_a = {dec(h)}$ is longer than the side $b = {b}$. A height cannot be longer than the slanted side.")
    else:
        why = (f"${L[bad]}$ параллелограммд $a \\cdot h_a = {a*h}$, харин $b \\cdot h_b = {b*k}$. Нэг дүрс хоёр өөр талбайтай байж болохгүй.", f"In ${L[bad]}$, $a \\cdot h_a = {a*h}$ but $b \\cdot h_b = {b*k}$. One figure cannot have two different areas.")
    return P(f"Хүснэгтэд дөрвөн параллелограммын $a$, $b$ тал, тэдгээрт буулгасан $h_a$, $h_b$ өндрийг бичжээ. Эдгээрийн нэг нь байх боломжгүй. Түүний үсгийг бичээрэй.{tb}", f"The table gives the sides $a$ and $b$ of four parallelograms and the heights $h_a$ and $h_b$ to them. One of these parallelograms cannot exist. Write its letter.{tb}",
             f"${L[bad]}$", [(f"${L[j]}$", "example", (f"Энд $a \\cdot h_a = b \\cdot h_b = {dec(r[0]*r[2])}$, өндөр бүр нөгөө талаасаа урт биш. Ийм параллелограмм бий.", f"Here $a \\cdot h_a = b \\cdot h_b = {dec(r[0]*r[2])}$, and neither height is longer than the other side. Such a parallelogram exists.")) for j, r in enumerate(rows) if j != bad],
             why, ("Хоёр зүйлийг шалгаарай: $a \\cdot h_a$ ба $b \\cdot h_b$ тэнцүү юу, өндөр нөгөө талаасаа урт биш үү?", "Check two things: are $a \\cdot h_a$ and $b \\cdot h_b$ equal, and is each height no longer than the other side?"),
             [f"Or(Ne({a}*{S(h)}, {b}*{S(k)}), Gt({S(h)}, {b}))"])


@G.kind("find-the-mistake", 2, [("Дөлгөөн", "Dulguun", 5, 10, Q(17, 2), Q(69, 10)), ("Энхүүн", "Enkhuun", 8, 10, Q(131, 10), Q(121, 10)), ("Мишээл", "Misheel", 10, 6, Q(97, 10), Q(92, 10))])
def _(mn, en, N, t, R_, a):
    assert abs(t / 2 / tan(pi / N) - float(a)) < 0.051 and abs(t / 2 / sin(pi / N) - float(R_)) < 0.051
    nm = {5: ("таван", "pentagon"), 8: ("найман", "octagon"), 10: ("арван", "decagon")}[N]
    s, w = a * N * t / 2, R_ * N * t / 2
    V = ring(N, float(R_), -90 - 180 / N)
    T = {"O": (0, 0)} | {f"v{i}": v for i, v in enumerate(V)}
    T["h"] = mid(V[0], V[1])
    return P(f"Зурагт зөв {nm[0]} өнцөгтийн тал ${t}$, төвөөс орой хүртэлх зай ${dec(R_)}$, төвөөс тал хүртэлх зай ${dec(a)}$ (дугуйруулсан). {mn} талбайг ${F(1, 2)} \\cdot {dec(R_)} \\cdot {N*t} = {dec(w)}$ гэж олжээ. Дугуйруулсан утгуудыг ашиглан зөв талбайг олоорой.", f"In the figure the regular {nm[1]} has side ${t}$. Its center is ${dec(R_)}$ from a corner and ${dec(a)}$ from a side (rounded). {en} found the area as ${F(1, 2)} \\cdot {dec(R_)} \\cdot {N*t} = {dec(w)}$. Use the rounded values to find the correct area.",
             d(s), [(d(w), "radius", (f"Энэ бол бодлогод өгсөн алдаатай хариу. Гурвалжин бүрийн өндөр нь төвөөс тал хүртэлх зай, өөрөөр хэлбэл апофем.", f"That is the answer {en} found. The height of each triangle is the distance from the center to a side, the apothem.")), (d(2 * s), "no-half"), (d(s / N), "halfway", ("Энэ нь зөвхөн нэг гурвалжны талбай.", "That is the area of only one triangle."))],
             (f"$P = {N} \\cdot {t} = {N*t}$, апофем ${dec(a)}$. $S = {F(1, 2)} \\cdot {dec(a)} \\cdot {N*t} = {dec(s)}$. {mn} апофемийн оронд радиусыг хэрэглэжээ.", f"$P = {N} \\cdot {t} = {N*t}$ and the apothem is ${dec(a)}$. $S = {F(1, 2)} \\cdot {dec(a)} \\cdot {N*t} = {dec(s)}$. {en} used the radius in place of the apothem."),
             ("Төвөөс татсан хоёр хэрчмийн аль нь талдаа перпендикуляр вэ?", "Which of the two segments from the center is perpendicular to the side?"), [f"Eq(Rational(1,2)*{S(a)}*{N}*{t}, {S(s)})"],
             fig=fig(T, [*[seg(f"v{i}", f"v{(i+1)%N}") for i in range(N)], seg("O", "v0"), seg("O", "h", dashed=True), ang("h", "O", "v1", right=True)], notes=[("O", "v0", -1, dec(R_)), ("O", "h", 1, dec(a)), ("v0", "v1", -1, t)], height=230))


@G.kind("find-the-mistake", 2, [("Тэмүүлэн", "Temuulen", 6, 60), ("Хулан", "Khulan", 8, 45), ("Ирмүүн", "Irmuun", 9, 120)])
def _(mn, en, r, t):
    l = Q(t * 2 * r, 360)
    return P(f"${r}$ радиустай, ${t}^\\circ$ төв өнцөгтэй секторын периметрийг {mn} ${F(t, 360)} \\cdot 2\\pi \\cdot {r} = {mix((l, 'π'))}$ гэж олжээ. Зөв периметрийг олоорой.", f"A sector has radius ${r}$ and central angle ${t}^\\circ$. {en} found its perimeter as ${F(t, 360)} \\cdot 2\\pi \\cdot {r} = {mix((l, 'π'))}$. Find the correct perimeter.",
             m((2 * r, ""), (l, "π")), [(p_(l), "missing-part", (f"Энэ бол бодлогод өгсөн алдаатай хариу. Зөвхөн нумын урт байна.", f"That is the answer {en} found. It is only the arc.")), (m((r, ""), (l, "π")), "missing-part", ("Хоёр радиусын зөвхөн нэгийг нь нэмжээ.", "Only one of the two radii was added.")), (p_(Q(t * r * r, 360)), "area", ("Энэ нь секторын талбай.", "That is the area of the sector."))],
             (f"Секторын хүрээ нум ба хоёр радиусаас тогтоно: ${mix((l, 'π'))} + 2 \\cdot {r} = {mix((2*r, ''), (l, 'π'))}$.", f"The edge of a sector is the arc and two radii: ${mix((l, 'π'))} + 2 \\cdot {r} = {mix((2*r, ''), (l, 'π'))}$."),
             ("Секторыг зураад хүрээг нь нэг тойроорой.", "Draw the sector and go once around its edge."), [f"Eq(2*{r}+Rational({t},360)*2*pi*{r}, {ch((2*r, ''), (l, 'π'))})"])


@G.kind("compare", 2, [(20, 12, 3), (30, 14, 4), (18, 10, 2)])
def _(L, H, w):
    br = [(0.3, 0), (0.5, 0.3), (0.28, 0.65), (0.45, 1)]
    lp = [(L * x, H * y) for x, y in br]
    rp = [(x + w, y) for x, y in lp]
    T = {"a": (0, 0), "b": (L, 0), "c": (L, H), "e": (0, H), "p": lp[0], "q": rp[0]}
    T |= {f"l{i}": v for i, v in enumerate(lp)} | {f"r{i}": v for i, v in enumerate(rp)}
    near(area(*lp, *rp[::-1]), w * H)
    s = (L - w) * H
    return P(f"${L}$ м урт, ${H}$ м өргөн тэгш өнцөгт зүлгийг тахир зам гаталжээ. Замын нэг ирмэгийг хажуу тийш ${w}$ м зөөвөл нөгөө ирмэг нь гарна. Зурагт будсан зүлгийн талбай хэдэн м² вэ?", f"A crooked path crosses a rectangular lawn ${L}$ m long and ${H}$ m wide. If one edge of the path is moved ${w}$ m sideways, it becomes the other edge. How many square meters is the grass that is shaded in the figure?",
             n(s), [(n(w * H), "other-part", ("Энэ нь замын талбай.", "That is the area of the path.")), (n(L * (H - w)), "mismatch", ("Зам зүлгийг дээрээс доош гаталсан. Уртаас нь замын өргөнийг хасна.", "The path crosses from top to bottom. Its width comes off the length of the lawn.")), (n(L * H), "missing-part", ("Замыг хасаагүй байна.", "The path was not taken off."))],
             (f"Замын баруун талын зүлгийг ${w}$ м зүүн тийш зөөхөд хоёр хэсэг завсаргүй нийлж ${L-w} \\times {H}$ тэгш өнцөгт болно. Талбай нь ${s}$ м².", f"Move the grass on the right ${w}$ m to the left. The two parts fit together and make a ${L-w} \\times {H}$ rectangle with area ${s}$ m²."),
             ("Замыг хасаад зүлгийн хоёр хэсгийг нийлүүлж төсөөлөөрэй.", "Imagine taking the path out and pushing the two parts of the lawn together."), [f"Eq({L}*{H}-{w}*{H}, {s})"],
             fig=fig(T, [("fill", [T["a"], *lp, T["e"]], "blue"), ("fill", [T["b"], *rp, T["c"]], "blue"), *sides("ab", "bc", "ce", "ea"), *[seg(f"{k}{i}", f"{k}{i+1}") for k in "lr" for i in range(3)]], notes=[("e", "c", 1, L), ("b", "c", -1, H), ("p", "q", -1, w)]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Дүрсийн чанарыг талбайн томьёотой хослуулна.", "Combine what you know about the figure with the area formulas."),
         ("Багтсан, багтаасан, эвхсэн дүрсийн талбайг олох.", "Find areas in inscribed, circumscribed and folded figures."),
         ("Талбайг хоёр янзаар бичээрэй: нэг нь мэдэгдэх уртаар, нөгөө нь хайж буй уртаар.", "Write the area in two ways, once with known lengths and once with the length you want."))


@H.kind("figure", 2, [(6, 8), (5, 12), (15, 8)])
def _(a, b):
    c = int(sqrt(a * a + b * b))
    r = Q(a * b, a + b + c)
    assert r.q == 1
    s = Q(a * b, 2)
    T = {"C": (0, 0), "A": (max(a, b), 0), "B": (0, min(a, b)), "O": (int(r), int(r))}
    near(abs(min(a, b) * int(r) + max(a, b) * int(r) - a * b) / c, r)
    return P(f"Катетууд нь ${a}$ ба ${b}$ тэгш өнцөгт гурвалжинд тойрог багтжээ. Зурагт будсан хэсгийн талбайг $\\pi$-ээр илэрхийлээрэй.", f"A circle is inscribed in a right triangle with legs ${a}$ and ${b}$. Find the area of the shaded part of the figure in terms of $\\pi$.",
             m((s, ""), (-r * r, "π")), [(m((s, ""), (-2 * r, "π")) if r != 2 else m((s, ""), (-1, "π")), "circumference" if r != 2 else "arith", ("Дугуйн талбайн оронд тойргийн уртыг хасжээ.", "The circumference was subtracted in place of the area.") if r != 2 else ("Тойргийн радиус $1$ биш. $S = \\frac{1}{2}Pr$-ээс дахин олоорой.", "The radius of the circle is not $1$. Find it again from $S = \\frac{1}{2}Pr$.")), (m((2 * s, ""), (-r * r, "π")), "no-half", ("Гурвалжны талбайг хагаслаагүй байна.", "The area of the triangle was not halved.")), (m((s, ""), (-4 * r * r, "π")), "diameter", ("Тойргийн диаметрийг радиус гэж авчээ.", "The diameter of the circle was used as the radius."))],
             (f"Гипотенуз ${c}$, периметр ${a+b+c}$, талбай ${s}$. Төвийг оройнуудтай холбоход $S = {F(1, 2)}Pr$, эндээс $r = {F(2*s, a+b+c)} = {r}$. Будсан хэсэг ${mix((s, ''), (-r*r, 'π'))}$.", f"The hypotenuse is ${c}$, the perimeter ${a+b+c}$ and the area ${s}$. Joining the center to the corners gives $S = {F(1, 2)}Pr$, so $r = {F(2*s, a+b+c)} = {r}$. The shaded part is ${mix((s, ''), (-r*r, 'π'))}$."),
             ("Тойргийн төвийг оройнуудтай холбож гурван гурвалжин үүсгээрэй. Бүгдийнх нь өндөр $r$.", "Join the center to the corners. The three triangles all have height $r$."), [f"Eq(Rational({a*b},2)-pi*(Rational({a*b},{a+b+c}))**2, {ch((s, ''), (-r*r, 'π'))})", f"Eq({a}**2+{b}**2, {c}**2)"],
             fig=fig(T, [polygon("A", "B", "C", fill=True, color="blue"), circle("O", r, fill="paper"), circle("O", r), *sides("AB", "BC", "CA"), ang("C", "A", "B", right=True)], notes=[("C", "A", -1, max(a, b)), ("B", "C", -1, min(a, b))], height=200))


@H.kind("figure", 3, [(4, 9), (2, 8), (9, 16)])
def _(a, b):
    h = int(sqrt(a * b))
    c = Q(a + b, 2)
    near(c * c, h * h + Q(b - a, 2) ** 2)
    s = c * h
    T = {"A": (0, 0), "D": (b, 0), "B": ((b - a) / 2, h), "C": ((b + a) / 2, h), "O": (b / 2, h / 2)}
    near(abs(h * (b / 2) - (b - a) / 2 * h / 2) / float(c), h / 2)
    return P(f"Зурагт $ABCD$ адил хажуут трапецын дөрвөн тал тойргийг шүргэнэ. $AD = {b}$, $BC = {a}$ бол трапецын талбайг олоорой.", f"In the figure all four sides of the isosceles trapezoid $ABCD$ are tangent to the circle, $AD = {b}$ and $BC = {a}$. Find the area of the trapezoid.",
             n(s), [(n(c * c), "slant", ("Хажуу талыг өндөр гэж авчээ.", "A leg was taken for the height.")), (n(2 * s), "no-half"), (n(a * b), "arith", ("Сууриудын үржвэр нь өндрийн квадраттай тэнцүү, талбайтай биш.", "The product of the bases is the square of the height, not the area."))],
             (f"Нэг оройгоос татсан шүргэгчид тэнцүү тул $AB + CD = AD + BC = {a+b}$, $AB = {rat(c)}$. Өндөр $h = {R(f'AB^2 - \\left({F(b-a, 2)}\\right)^2')} = {h}$. $S = {F(a+b, 2)} \\cdot {h} = {s}$.", f"Tangents from one corner are equal, so $AB + CD = AD + BC = {a+b}$ and $AB = {rat(c)}$. The height is $h = {R(f'AB^2 - \\left({F(b-a, 2)}\\right)^2')} = {h}$. $S = {F(a+b, 2)} \\cdot {h} = {s}$."),
             ("Орой бүрээс татсан хоёр шүргэгч тэнцүү. Үүнээс хажуу талыг олоорой.", "The two tangents from each corner are equal. Use that to find a leg."), [f"Eq(Rational({a+b},2)*sqrt(Rational({a+b},2)**2-Rational({b-a},2)**2), {s})"],
             fig=fig(T, [circle("O", h / 2), *sides("AB", "BC", "CD", "DA")], show="ABCD"))


@H.kind("multi-step", 3, [(8, 4), (9, 3), (18, 12)])
def _(w, h):
    x = Q(w * w + h * h, 2 * w)
    s = x * h / 2
    assert x.q == 1
    A_, B_, C_, D_ = (0.0, 0.0), (float(w), 0.0), (float(w), float(h)), (0.0, float(h))
    L2 = w * w + h * h
    t = (D_[0] * w + D_[1] * h) / L2
    K = (2 * t * w - D_[0], 2 * t * h - D_[1])  # D mirrored in AC
    T = {"A": A_, "B": B_, "C": C_, "D": D_, "K": K, "E": (float(x), 0.0)}
    near(dist(K, A_), h), near(dist(K, C_), w), near(dist(T["E"], C_), x)
    near(area(K, C_, T["E"]), 0), near(area(K, T["E"], A_) + area(A_, T["E"], C_), w * h / 2)
    return P(f"$ABCD$ тэгш өнцөгт цаасны $AB = {w}$ см, $BC = {h}$ см. Цаасыг $AC$ диагоналиар нугалахад $D$ орой $K$ цэгт буужээ. Зурагт будсан, хоёр давхар болсон хэсгийн талбай хэдэн см² вэ? Аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.", f"A sheet of paper $ABCD$ is a rectangle with $AB = {w}$ cm and $BC = {h}$ cm. It is folded along the diagonal $AC$, and the corner $D$ lands on the point $K$. How many square centimeters is the shaded part, where the paper is double? Write a decimal or a whole number.",
             d(s), [(n(Q(w * h, 2)), "whole-for-part", ("Энэ нь бүтэн $ABC$ гурвалжны талбай. Зөвхөн нэг хэсэг нь хоёр давхар болно.", "That is the whole triangle $ABC$. Only a part of it is double.")), (d(Q(w * h, 2) - s), "other-part", ("Энэ нь $EBC$ гурвалжны талбай. Тэр хэсэг дан цаас.", "That is the area of triangle $EBC$, where the paper is single.")), (d(2 * s), "no-half"), (d(Q(w * h, 4)), "equal", ("$E$ нь $AB$-ийн дундаж цэг биш.", "$E$ is not the midpoint of $AB$."))],
             (f"$KC$ ба $AB$ нь $E$ цэгт огтлолцоно. $\\angle EAC = \\angle DCA = \\angle ECA$ тул $AE = EC = x$. $EBC$ гурвалжнаас $x^2 = ({w} - x)^2 + {h}^2$, $x = {x}$. $S_{{AEC}} = {F(1, 2)} \\cdot {x} \\cdot {h} = {dec(s)}$ см².", f"Let $KC$ and $AB$ meet at $E$. $\\angle EAC = \\angle DCA = \\angle ECA$, so $AE = EC = x$. In triangle $EBC$, $x^2 = ({w} - x)^2 + {h}^2$, so $x = {x}$. $S_{{AEC}} = {F(1, 2)} \\cdot {x} \\cdot {h} = {dec(s)}$ cm²."),
             ("Будсан гурвалжин адил хажуут. Яагаад?", "The shaded triangle is isosceles. Why?"), [f"Eq({x}**2, ({w}-{x})**2+{h}**2)", f"Eq(Rational({x}*{h},2), {S(s)})"],
             fig=fig(T, [polygon("A", "E", "C", fill=True, color="blue"), *sides("AB", "BC", "CA", "AK", "KC"), *sides("AD", "DC", dashed=True)], show="ABCDKE", height=220))


@H.kind("figure", 3, [8, 12, 20])
def _(a):
    r = a // 2
    k = Q(r, 2)
    bc = float(k) * pi
    T = {"A": (0, 0), "B": (a, 0), "C": (a, bc)}
    th = degrees(atan2(bc, a))
    p = 2 * th  # P on the circle seen from its center (r, 0)
    T["P"] = (r + r * cos(radians(p)), r * sin(radians(p)))
    near((T["P"][0]) * bc, T["P"][1] * a)
    return P(f"Зурагт $AB = {a}$ нь хагас тойргийн диаметр, $BC \\perp AB$. $AC$ шулуунаар үүссэн, будсан хоёр хэсгийн талбай тэнцүү. $BC$-ийн уртыг $\\pi$-ээр илэрхийлээрэй.", f"In the figure $AB = {a}$ is the diameter of a semicircle and $BC \\perp AB$. The two shaded parts cut off by the line $AC$ have equal areas. Find the length of $BC$ in terms of $\\pi$.",
             p_(k), [(p_(2 * k), "no-half"), (p_(Q(k, 2)), "too-halved"), (p_(4 * k), "diameter", ("Диаметрийг радиус гэж авчээ.", "The diameter was used as the radius."))],
             (f"Будаагүй хэсэг хагас дугуйд ч, $ABC$ гурвалжинд ч орно. Түүнийг нэмбэл хагас дугуй ба гурвалжны талбай тэнцүү: ${F(1, 2)} \\cdot \\pi \\cdot {r}^2 = {F(1, 2)} \\cdot {a} \\cdot BC$. $BC = {mix((k, 'π'))}$.", f"The unshaded part belongs to both the semicircle and triangle $ABC$. Add it to each shaded part: the semicircle and the triangle have equal areas. ${F(1, 2)} \\cdot \\pi \\cdot {r}^2 = {F(1, 2)} \\cdot {a} \\cdot BC$, $BC = {mix((k, 'π'))}$."),
             ("Будсан хэсэг тус бүр дээр ижил будаагүй хэсгийг нэмээрэй.", "Add the same unshaded part to each of the shaded parts."), [f"Eq(pi*{r}**2/2, Rational({a},2)*{S(k)}*pi)"],
             fig=fig(T | {"o": (r, 0)}, [("fill", bow((r, 0), r, p, 180), "blue"), ("fill", [T["B"], T["C"], *bow((r, 0), r, p, 0)], "blue"), arc("o", r, 0, 180), *sides("AB", "BC", "CA"), ang("B", "A", "C", right=True)], show="ABC", height=200))


@H.kind("modelling", 3, [(12, 8), (20, 9), (16, 10)])
def _(a, h):
    s = Q(a * h, 4)
    y = 0.36 * h
    ax = 0.38 * a
    T = {"B": (0, 0), "C": (a, 0), "A": (ax, h)}
    T |= {"M": on(T["B"], T["A"], 0.36), "N": on(T["C"], T["A"], 0.36)}
    T |= {"K": (T["M"][0], 0), "L": (T["N"][0], 0), "H": (ax, 0)}
    near(dist(T["M"], T["N"]), a * (1 - y / h))
    return P(f"Суурь нь ${a}$ дм, өндөр нь ${h}$ дм гурвалжин хавтангаас нэг тал нь суурь дээр орших тэгш өнцөгт хайчилж авна. Зурагт нэг боломжийг харуулав. Ийм тэгш өнцөгтийн талбай хамгийн ихдээ хэдэн дм² байх вэ?", f"A rectangle with one side on the base is to be cut from a triangular board with base ${a}$ dm and height ${h}$ dm. The figure shows one possibility. What is the greatest possible area of such a rectangle, in dm²?",
             n(s), [(n(2 * s), "whole-for-part", ("Энэ нь бүтэн гурвалжны талбай.", "That is the area of the whole triangle.")), (n(Q(a * h, 8)), "too-halved"), (n(Q(2 * a * h, 9)), "example", (f"Энэ талбай $x = {rat(Q(h, 3))}$ үед гарна. Түүнээс их болгож болно.", f"This area appears at $x = {rat(Q(h, 3))}$. It can be made larger."))],
             (f"Тэгш өнцөгтийн өндрийг $x$ гэвэл төстэй гурвалжнуудаас өргөн нь ${a} \\cdot {F(f'{h} - x', h)}$. Талбай $S = {F(a, h)}x({h} - x)$. $x({h} - x)$ үржвэр $x = {rat(Q(h, 2))}$ үед хамгийн их: $S = {rat(Q(a, 2))} \\cdot {rat(Q(h, 2))} = {rat(s)}$ дм².", f"If the rectangle has height $x$, similar triangles give its width as ${a} \\cdot {F(f'{h} - x', h)}$. The area is $S = {F(a, h)}x({h} - x)$. The product $x({h} - x)$ is greatest at $x = {rat(Q(h, 2))}$: $S = {rat(Q(a, 2))} \\cdot {rat(Q(h, 2))} = {rat(s)}$ dm²."),
             ("Тэгш өнцөгтийн өндрийг $x$ гээд өргөнийг нь дээд талын төстэй гурвалжнаас илэрхийлээрэй.", "Let the rectangle have height $x$ and find its width from the similar triangle above it."), [f"Eq(Rational({a},{h})*Rational({h},2)*({h}-Rational({h},2)), {S(s)})", f"Eq(diff({a}*x*({h}-x)/{h}, x).subs(x, Rational({h},2)), 0)"],
             fig=fig(T, [polygon("K", "L", "N", "M", fill=True, color="blue"), *sides("AB", "BC", "CA", "KM", "MN", "NL"), seg("A", "H", dashed=True), ang("H", "A", "C", right=True)], notes=[("B", "C", -1, a)]))


@H.kind("figure", 3, [6, 12, 18])
def _(r):
    k, q = Q(2 * r * r, 3), Q(r * r, 2)
    T = {"A": (0, 0), "B": (r, 0)}
    lens = bow((0, 0), r, -60, 60) + bow((r, 0), r, 120, 240)
    x = [r / 2, r * sqrt(3) / 2]
    T |= {"C": tuple(x), "D": (x[0], -x[1])}
    return P(f"Радиус нь ${r}$ хоёр тойрог бие биеийнхээ $A$ ба $B$ төвийг дайрна. Зурагт будсан нийтлэг хэсгийн талбайн яг утгыг олоорой.", f"Two circles with radius ${r}$ pass through each other's centers $A$ and $B$. Find the exact area of their common part, shaded in the figure.",
             m((k, "π"), (-q, "√3")), [(p_(k), "double", ("Хоёр сектор $ACBD$ ромбыг хоёр удаа тоолно. Нэг удаа хасаарай.", "The two sectors count the rhombus $ACBD$ twice. Take it off once.")), (m((k / 2, "π"), (-q, "√3")), "arith", ("Зөвхөн нэг секторыг авчээ.", "Only one sector was used.")), (m((k, "π"), (-q / 2, "√3")), "missing-part", ("Ромбын зөвхөн хагасыг хасжээ.", "Only half of the rhombus was taken off."))],
             (f"Тойргууд $C$, $D$ цэгт огтлолцоно. $ABC$, $ABD$ зөв гурвалжин тул $\\angle CAD = \\angle CBD = 120^\\circ$. Хоёр сектор $2 \\cdot {F(1, 3)} \\cdot \\pi \\cdot {r}^2 = {mix((k, 'π'))}$. Хоёр удаа тоологдсон $ACBD$ ромбын талбай $2 \\cdot {F(f'{r}^2' + R(3), 4)} = {mix((q, '√3'))}$. Хариу ${mix((k, 'π'), (-q, '√3'))}$.", f"The circles meet at $C$ and $D$. Triangles $ABC$ and $ABD$ are equilateral, so $\\angle CAD = \\angle CBD = 120^\\circ$. Two sectors are $2 \\cdot {F(1, 3)} \\cdot \\pi \\cdot {r}^2 = {mix((k, 'π'))}$. They count the rhombus $ACBD$ twice, and its area is $2 \\cdot {F(f'{r}^2' + R(3), 4)} = {mix((q, '√3'))}$. The answer is ${mix((k, 'π'), (-q, '√3'))}$."),
             ("Огтлолцлын цэгүүдийг төвүүдтэй холбоход зөв гурвалжнууд гарна.", "Join the points where the circles meet to the centers. Equilateral triangles appear."), [f"Eq(2*pi*{r}**2/3-2*sqrt(3)/4*{r}**2, {ch((k, 'π'), (-q, '√3'))})"],
             fig=fig(T, [("fill", lens, "blue"), circle("A", r), circle("B", r)], show="ABCD", height=200))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Томьёо бичихээс өмнө дүрсийн хэсгүүдийг зөөж, нийлүүлж үзээрэй.", "Before writing a formula, try moving and joining the parts of the figure."),
         ("Талбайг хэд хэдэн аргаар бичиж хүнд бодлого бодох.", "Solve hard problems by writing one area in several ways."),
         ("Тэнцүү, төстэй хэсгүүд ба хоёр удаа тоологдсон хэсгийг хайгаарай.", "Look for congruent and similar parts, and for parts that are counted twice."))


@Z.kind("figure", 3, [10, 5, 15])
def _(a):
    s = Q(a * a, 5)
    T = {"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a), "K": (a / 2, 0), "L": (a, a / 2), "M": (a / 2, a), "N": (0, a / 2)}
    X = [cross(T["A"], T["L"], T["B"], T["M"]), cross(T["B"], T["M"], T["C"], T["N"]), cross(T["C"], T["N"], T["D"], T["K"]), cross(T["D"], T["K"], T["A"], T["L"])]
    near(area(*X), s)
    return P(f"$ABCD$ квадратын тал ${a}$. $K$, $L$, $M$, $N$ нь $AB$, $BC$, $CD$, $DA$ талуудын дундаж цэг. $AL$, $BM$, $CN$, $DK$ хэрчмээр хүрээлэгдсэн, зурагт будсан дөрвөн өнцөгтийн талбайг олоорой.", f"The square $ABCD$ has side ${a}$. $K$, $L$, $M$ and $N$ are the midpoints of $AB$, $BC$, $CD$ and $DA$. Find the area of the quadrilateral bounded by $AL$, $BM$, $CN$ and $DK$, shaded in the figure.",
             n(s), [(n(Q(a * a, 4)), "equal", ("Таслагдсан дөрвөн хэсгийг зөөж нийлүүлбэл дөрөв биш, таван тэнцүү квадрат гарна.", "Move the cut pieces together and you get five equal squares, not four.")), (n(Q(a * a, 9)), "equal", ("Будсан дүрсийн тал нь квадратын талын гуравны нэг биш.", "The side of the shaded figure is not a third of the side of the square.")), (n(Q(4 * a * a, 5)), "other-part", ("Энэ нь будаагүй хэсгийн талбай.", "That is the area of the unshaded part."))],
             (f"$AL \\perp BM$, учир нь $ABL$, $BCM$ гурвалжин тэнцүү. Будсан дүрс нь квадрат. Жижиг тэгш өнцөгт гурвалжнуудыг талын дундаж цэгээр эргүүлж зөөхөд квадрат таван тэнцүү жижиг квадрат болно. Талбай ${a}^2 : 5 = {rat(s)}$.", f"Triangles $ABL$ and $BCM$ are congruent, so $AL \\perp BM$, and the shaded figure is a square. Turn each small right triangle about the midpoint of the side it touches. The large square becomes five equal small squares. The area is ${a}^2 : 5 = {rat(s)}$."),
             ("$AL$ ба $BM$ ямар өнцгөөр огтлолцох вэ? Дараа нь жижиг гурвалжнуудыг эргүүлж зөөгөөрэй.", "At what angle do $AL$ and $BM$ cross? Then turn and move the small triangles."), [f"Eq(({a}/sqrt(5))**2, {S(s)})"],
             fig=fig(T, [("fill", X, "blue"), *sides("AB", "BC", "CD", "DA", "AL", "BM", "CN", "DK")], show="ABCDKLMN", height=230))


@Z.kind("figure", 3, [(2, 3, 4), (1, 2, 3), (3, 4, 5)])
def _(p, q, r):
    h = p + q + r
    k = Q(h * h, 3)
    a = 2 * h / sqrt(3)
    # P is p above BC, q from CA, r from AB
    B_, C_, A_ = (0, 0), (a, 0), (a / 2, h)
    s3 = sqrt(3)
    x = (r + p / 2) * 2 / s3
    T = {"A": A_, "B": B_, "C": C_, "P": (x, p)}
    f = lambda u, v: on(u, v, ((x - u[0]) * (v[0] - u[0]) + (p - u[1]) * (v[1] - u[1])) / a ** 2)
    T |= {"K": f(B_, C_), "L": f(C_, A_), "M": f(A_, B_)}
    near(dist(T["P"], T["L"]), q), near(dist(T["P"], T["M"]), r)
    return P(f"Зөв гурвалжны доторх $P$ цэгээс талууд хүртэлх зай ${p}$, ${q}$, ${r}$. Гурвалжны талбайг хураангуй язгуур хэлбэрээр олоорой.", f"A point $P$ inside an equilateral triangle is ${p}$, ${q}$ and ${r}$ away from the sides. Find the area of the triangle in simplest radical form.",
             m((k, "√3")), [(m((3 * k, "√3")), "arith", ("Өндрийн квадратыг $3$-т хуваагаагүй байна: $S = \\frac{h^2}{\\sqrt{3}} = \\frac{h^2\\sqrt{3}}{3}$.", "The square of the height was not divided by $3$: $S = \\frac{h^2}{\\sqrt{3}} = \\frac{h^2\\sqrt{3}}{3}$.")), (m((2 * k, "√3")), "no-half"), (n(h), "halfway", ("Энэ нь гурвалжны өндөр.", "That is the height of the triangle."))],
             (f"Гурвалжны тал $a$, өндөр $h$ гэе. $P$-г оройнуудтай холбоход ${F(1, 2)}a \\cdot {p} + {F(1, 2)}a \\cdot {q} + {F(1, 2)}a \\cdot {r} = {F(1, 2)}ah$, эндээс $h = {h}$. $a = {F('2h', R(3))}$ тул $S = {F(1, 2)}ah = {F('h^2', R(3))} = {mix((k, '√3'))}$.", f"Let the side be $a$ and the height $h$. Join $P$ to the corners: ${F(1, 2)}a \\cdot {p} + {F(1, 2)}a \\cdot {q} + {F(1, 2)}a \\cdot {r} = {F(1, 2)}ah$, so $h = {h}$. As $a = {F('2h', R(3))}$, $S = {F(1, 2)}ah = {F('h^2', R(3))} = {mix((k, '√3'))}$."),
             ("$P$-г оройнуудтай холбоод гурван гурвалжны талбайг нэмээрэй.", "Join $P$ to the corners and add the areas of the three triangles."), [f"Eq(({p}+{q}+{r})**2/sqrt(3), {ch((k, '√3'))})"],
             fig=fig(T, [*sides("AB", "BC", "CA"), *sides("PK", "PL", "PM", dashed=True), ang("K", "P", "C", right=True), ang("L", "P", "A", right=True), ang("M", "P", "B", right=True)], show="P", notes=[("K", "P", 1, p), ("P", "L", -1, q), ("P", "M", -1, r)], height=220))


@Z.kind("figure", 3, [(6, 8), (5, 12), (8, 15)])
def _(a, b):
    c = int(sqrt(a * a + b * b))
    assert c * c == a * a + b * b
    s = a * b // 2
    # hypotenuse AB on the x axis
    x = b * b / c
    y = a * b / c
    T = {"A": (0, 0), "B": (c, 0), "C": (x, y), "o": (c / 2, 0)}
    def lune(P_, Q_):  # from P_ to Q_ on the big circle, back on the semicircle over Q_P_
        m_ = mid(P_, Q_)
        t0 = degrees(atan2(P_[1], P_[0] - c / 2))
        t1 = degrees(atan2(Q_[1], Q_[0] - c / 2))
        u = degrees(atan2(P_[1] - m_[1], P_[0] - m_[0]))
        return bow((c / 2, 0), c / 2, t0, t1), bow(m_, dist(P_, Q_) / 2, u + 180, u, 48), m_
    o1 = lune(T["A"], T["C"])
    o2 = lune(T["C"], T["B"])
    ob = []
    for i, (arc1, arc2, m_) in enumerate((o1, o2)):
        # arc2 runs from Q back to P on the outer side
        top = arc2[24]
        if (top[1] - m_[1]) < 0:
            q0 = degrees(atan2(arc2[0][1] - m_[1], arc2[0][0] - m_[0]))
            arc2 = bow(m_, dist(arc2[0], m_), q0, q0 + 180, 48)
        assert arc2[24][1] > m_[1]
        ob.append(("fill", arc1 + arc2, "blue"))
    return P(f"Катетууд нь ${a}$ ба ${b}$ тэгш өнцөгт гурвалжны гурван тал дээр зурагт үзүүлснээр хагас тойрог байгуулжээ. Будсан хоёр хэсгийн талбайн нийлбэрийг олоорой.", f"Semicircles are drawn on the three sides of a right triangle with legs ${a}$ and ${b}$, as in the figure. Find the sum of the areas of the two shaded parts.",
             n(s), [(p_(Q(a * a + b * b, 8)), "missing-part", ("Энэ нь катет дээрх хоёр хагас дугуйн нийлбэр. Том хагас дугуйд орсон хэсгийг хасаарай.", "That is the sum of the semicircles on the legs. Take off what lies inside the large semicircle.")), (n(2 * s), "no-half"), (m((Q(c * c, 8), "π"), (-s, "")), "other-part", ("Энэ нь том хагас дугуйгаас гурвалжныг хассан, будаагүй хэсэг.", "That is the large semicircle without the triangle, which is not shaded."))],
             (f"Катет дээрх хоёр хагас дугуй ба гурвалжны нийлбэрээс гипотенуз дээрх хагас дугуйг хасахад будсан хэсэг үлдэнэ. ${a}^2 + {b}^2 = {c}^2$ тул хагас дугуйнууд хасагдана: ${F('\\pi', 8)}({a}^2 + {b}^2) + S - {F('\\pi', 8)} \\cdot {c}^2 = S$. $S = {F(1, 2)} \\cdot {a} \\cdot {b} = {s}$.", f"Add the two semicircles on the legs and the triangle, then take off the semicircle on the hypotenuse. The shaded parts are left. As ${a}^2 + {b}^2 = {c}^2$, the semicircles cancel: ${F('\\pi', 8)}({a}^2 + {b}^2) + S - {F('\\pi', 8)} \\cdot {c}^2 = S$. $S = {F(1, 2)} \\cdot {a} \\cdot {b} = {s}$."),
             ("Гурван хагас дугуйн талбайг бичээд Пифагорын теоремыг хэрэглээрэй.", "Write the areas of the three semicircles and use the Pythagorean theorem."), [f"Eq(pi*{a}**2/8+pi*{b}**2/8+Rational({a*b},2)-pi*({a}**2+{b}**2)/8, {s})"],
             fig=fig(T, [*ob, arc("o", c / 2, 0, 180), *sides("AB", "BC", "CA"), ang("C", "A", "B", right=True)], notes=[("A", "C", -1, b), ("C", "B", -1, a)], height=210))


@Z.kind("figure", 3, [(2, 14), (7, 17), (7, 23)])
def _(a, b):
    x = int(sqrt(Q(a * a + b * b, 2)))
    assert 2 * x * x == a * a + b * b
    h = 0.55 * b
    t = (b - x) / (b - a)
    T = {"A": (0, 0), "D": (b, 0), "B": (0.35 * (b - a), h), "C": (0.35 * (b - a) + a, h)}
    T |= {"E": on(T["A"], T["B"], t), "F": on(T["D"], T["C"], t)}
    near(dist(T["E"], T["F"]), x), near(2 * area(T["A"], T["E"], T["F"], T["D"]), area(T["A"], T["B"], T["C"], T["D"]))
    return P(f"$ABCD$ трапецын суурь $AD = {b}$, $BC = {a}$. Суурьтай параллель $EF$ хэрчим трапецыг талбай нь тэнцүү хоёр хэсэгт хуваана. $EF$-ийн уртыг олоорой.", f"Trapezoid $ABCD$ has bases $AD = {b}$ and $BC = {a}$. The segment $EF$, parallel to the bases, divides the trapezoid into two parts of equal area. Find the length of $EF$.",
             n(x), [(n(Q(a + b, 2)), "equal", ("Энэ нь дундаж шугам. Тэр өндрийг хагаслах боловч талбайг хагаслахгүй.", "That is the midsegment. It halves the height, not the area.")), (m((1, f"√{a*b}")) if int(sqrt(a * b)) ** 2 != a * b else n(int(sqrt(a * b))), "mismatch", ("Сууриудын үржвэрээс язгуур авчээ. Тийм хэрчим төстэй хоёр трапец үүсгэнэ.", "The root of the product of the bases was taken. Such a segment makes two similar trapezoids.")), (n(Q(a * a + b * b, 2)), "halfway", ("Энэ нь $EF$-ийн квадрат.", "That is the square of $EF$."))],
             (f"Хажуу талуудыг $P$ цэгт огтлолцтол үргэлжлүүлье. $PBC$, $PEF$, $PAD$ төстэй тул талбай нь суурийн квадраттай пропорционал. Пропорционалын коэффициентийг $t$ гэвэл талбай нь ${a}^2 t$, $EF^2 \\cdot t$, ${b}^2 t$. Хоёр хэсэг тэнцүү: $EF^2 - {a}^2 = {b}^2 - EF^2$. $EF^2 = {F(f'{a}^2 + {b}^2', 2)} = {x*x}$, $EF = {x}$.", f"Extend the legs until they meet at $P$. Triangles $PBC$, $PEF$ and $PAD$ are similar, so their areas are proportional to the squares of the bases. Let the coefficient be $t$. The areas are ${a}^2 t$, $EF^2 \\cdot t$ and ${b}^2 t$. The two parts are equal: $EF^2 - {a}^2 = {b}^2 - EF^2$. $EF^2 = {F(f'{a}^2 + {b}^2', 2)} = {x*x}$, $EF = {x}$."),
             ("Хажуу талуудыг огтлолцтол нь үргэлжлүүлж төстэй гурвалжнууд үүсгээрэй.", "Extend the legs until they meet and compare similar triangles."), [f"Eq({x}**2-{a}**2, {b}**2-{x}**2)"],
             fig=fig(T, sides("AB", "BC", "CD", "DA", "EF"), show="ABCDEF"))


@Z.kind("figure", 3, [2, 6, 4])
def _(r):
    R_ = 3 * r
    k, q = Q(11 * r * r, 6), 4 * r * r
    d_ = 2 * sqrt(3) * r
    T = {"A": (0, R_), "B": (d_, r), "K": (0, 0), "L": (d_, 0)}
    near(dist(T["A"], T["B"]), 4 * r)
    reg = [(0, 0), (d_, 0)] + bow((d_, r), r, 270, 150) + bow((0, R_), R_, -30, -90)
    near(dist(reg[38], reg[39]), 0)
    T |= {"u": (-R_ * 1.0, 0), "v": (d_ + r * 1.6, 0)}
    return P(f"Радиус нь ${R_}$ ба ${r}$ хоёр тойрог гадна талаараа шүргэлцэж, нэг шулууныг $K$, $L$ цэгт шүргэнэ. Зурагт хоёр тойрог, шулууны хооронд будсан хэсгийн талбайн яг утгыг олоорой.", f"Two circles with radii ${R_}$ and ${r}$ touch each other from outside and are tangent to one line at $K$ and $L$. Find the exact area of the part between the circles and the line, shaded in the figure.",
             m((q, "√3"), (-k, "π")), [(m((q, "√3"),), "missing-part", ("Энэ нь бүтэн трапецын талбай. Хоёр секторыг хасаарай.", "That is the area of the whole trapezoid. Take off the two sectors.")), (m((q, "√3"), (-Q(3 * r * r, 2), "π")), "missing-part", ("Зөвхөн том тойргийн секторыг хасжээ.", "Only the sector of the large circle was taken off.")), (m((q, "√3"), (-Q(5 * r * r, 2), "π")), "wrong-angle", ("Хоёр секторын өнцөг тэгш биш, $60^\\circ$ ба $120^\\circ$.", "The angles of the sectors are not right angles. They are $60^\\circ$ and $120^\\circ$."))],
             (f"$A$, $B$ нь том, жижиг тойргийн төв. $AKLB$ тэгш өнцөгт трапец: $AK = {R_}$, $BL = {r}$, $AB = {4*r}$, $KL = {R(f'{4*r}^2 - {2*r}^2')} = {mix((2*r, '√3'))}$. Талбай нь ${mix((q, '√3'))}$. $\\cos A = {F(2*r, 4*r)} = {F(1, 2)}$ тул $\\angle A = 60^\\circ$, $\\angle B = 120^\\circ$. Секторууд ${mix((Q(3*r*r, 2), 'π'))}$ ба ${mix((Q(r*r, 3), 'π'))}$. Хариу ${mix((q, '√3'), (-k, 'π'))}$.", f"Let $A$ and $B$ be the centers of the large and the small circle. $AKLB$ is a right trapezoid: $AK = {R_}$, $BL = {r}$, $AB = {4*r}$, $KL = {R(f'{4*r}^2 - {2*r}^2')} = {mix((2*r, '√3'))}$. Its area is ${mix((q, '√3'))}$. $\\cos A = {F(2*r, 4*r)} = {F(1, 2)}$, so $\\angle A = 60^\\circ$ and $\\angle B = 120^\\circ$. The sectors are ${mix((Q(3*r*r, 2), 'π'))}$ and ${mix((Q(r*r, 3), 'π'))}$. The answer is ${mix((q, '√3'), (-k, 'π'))}$."),
             ("Төвүүдийг хооронд нь болон $K$, $L$ цэгтэй холбож трапец үүсгээрэй.", "Join the centers to each other and to $K$ and $L$ to make a trapezoid."), [f"Eq(Rational({R_}+{r},2)*sqrt({4*r}**2-{2*r}**2)-pi*{R_}**2/6-pi*{r}**2/3, {ch((q, '√3'), (-k, 'π'))})"],
             fig=fig(T, [("fill", reg, "blue"), circle("A", R_), circle("B", r), seg("u", "v")], show="KL", height=220))


PARTS = [A, B, C, D, E, FF, G, H, Z]
