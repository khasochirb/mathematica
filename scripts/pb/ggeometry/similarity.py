# -*- coding: utf-8 -*-
"""Geometry · Similarity.

Skill: see that two figures have the same shape, say which test proves it, pair
the matching parts, and turn that into one proportion for a length, a perimeter
or an area.
What goes wrong: sides added to instead of multiplied, a part of a side set
against a whole side, sides paired by position instead of by equal angles, the
wrong angle used in SAS, an area multiplied by the scale factor only once.
Can do it: find the similar pair hidden in a triangle, a trapezoid, a
parallelogram or a story, draw the helping parallel line when it is missing,
and go between lengths and areas in both directions.

Every figure is computed from the given lengths and is to scale unless its
statement says otherwise. Nothing here needs the Pythagorean theorem,
trigonometry or circles, which come later in the course.
"""
from math import cos, hypot, radians, sin, sqrt

from bank_kit import WHY, F, P, Part, Q, S, ang, big, dec, geo_fig, note, polygon, rat, seg, table

UNIT, PREFIX = "similarity", "geo-sm"
TITLE = ("Төстэй байдал", "Similarity")
BLURB = ("Харьцаа ба пропорц, төстэй олон өнцөгт, ӨӨ, ТТТ, ТӨТ шинж, гурвалжны пропорционал хэрчим, төстэй дүрсийн периметр ба талбай, гомотет ба шууд бус хэмжилт.",
         "Ratio and proportion, similar polygons, the AA, SSS and SAS tests, parallel lines in a triangle, perimeters and areas of similar figures, dilations and indirect measurement.")
MASTERY = {
    "skill": ("Төстэй гурвалжнуудыг олж, аль шинжээр төстэйг хэлж, харгалзах талуудаар нь пропорц зохиож урт ба талбайг олно.",
              "Find similar triangles, name the test that proves it, and use matching sides to find lengths and areas."),
    "mistakes": [
        ("Талуудыг ижил тоогоор үржүүлэхийн оронд ижил тоо нэмэх.", "Adding the same number to every side instead of multiplying by it."),
        ("Пропорцод талын хэсгийг бүтэн талтай хослуулах.", "Pairing a part of a side with a whole side in a proportion."),
        ("Талуудыг тэнцүү өнцгөөр нь бус, байрлалаар нь харгалзуулах.", "Matching sides by position instead of by equal angles."),
        ("ТӨТ шинжид хоёр талын хооронд ороогүй өнцгийг авах.", "Using an angle that is not between the two sides in the SAS test."),
        ("Талбайг масштабын коэффициентээр ганц удаа үржүүлэх.", "Multiplying an area by the scale factor only once."),
    ],
    "canDo": ("Гурвалжин, трапец, параллелограмм эсвэл өгүүлбэр дотроос төстэй хосыг өөрөө олж, хэрэгтэй бол туслах параллель шулуун татаж бодно.",
              "Find the similar pair hidden in a triangle, a trapezoid, a parallelogram or a story, and draw a helping parallel line when one is needed."),
}
WHY.update({
    "inverted": ("Харьцааг урвуугаар нь авчээ. Хариу аль уртаас их, алинаас бага байх ёстойг бодоорой.", "The ratio was used upside down. Decide first what the answer must be larger or smaller than."),
    "added": ("Төстэй дүрсийн талуудыг ижил тоогоор үржүүлнэ. Ижил тоо нэмбэл хэлбэр өөрчлөгдөнө.", "The sides of similar figures are multiplied by one number. Adding one number changes the shape."),
    "part-whole": ("Талын хэсгийг бүтэн талтай хольжээ. Төстэй хоёр гурвалжны бүтэн талуудыг авна.", "A part of a side was mixed with a whole side. Take whole sides of the two similar triangles."),
    "mismatch": ("Харгалзахгүй талуудыг хослуулжээ. Тэнцүү өнцгүүдийн эсрэг талууд харгалзана.", "Sides that do not match were paired. Matching sides lie opposite equal angles."),
    "area-once": ("Талбайн харьцаа нь талуудын харьцааны квадрат. Нэг удаа үржүүлэх нь хүрэлцэхгүй.", "The ratio of areas is the square of the ratio of sides. Multiplying once is not enough."),
    "area-for-length": ("Уртын харьцааг олохын тулд талбайн харьцаанаас квадрат язгуур авна.", "Take the square root of the ratio of areas to get the ratio of lengths."),
    "one-of-two": ("Хоёр боломжтой. Нэгийг нь орхижээ.", "There are two possibilities. One is missing."),
    "wrong-line": ("Энэ мөр үнэн. Мөр бүрийг өгөгдсөнтэй нь тулгаарай.", "That line is true. Compare every line with what is given."),
    "wrong-word": ("Өөр өөр хэлбэртэй хэд хэдэн жишээ зурж шалгаарай.", "Draw examples of different shapes and test them."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
ONLY = (("зөвхөн тэнцүү үедээ", "only when congruent"), "wrong-word", ("Төстэй дүрсүүд өөр хэмжээтэй байж болно.", "Similar figures may have different sizes."))


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def rn(v):
    """A decimal when it ends, else a fraction."""
    try:
        return d(v)
    except AssertionError:
        return n(v)


def money(v):
    v = Q(v)
    assert v.q == 1, v
    return f"${big(v)}$ ₮"


def bi(t):
    return (t, t)


def is_(s):
    """'That is the length of AB.'"""
    return (f"Энэ нь ${s}$-ийн урт.", f"That is the length of ${s}$.")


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


def cross(p, q, r, s):
    """Where the line pq meets the line rs."""
    a, b, c, e = q[0] - p[0], q[1] - p[1], s[0] - r[0], s[1] - r[1]
    t = ((r[0] - p[0]) * e - (r[1] - p[1]) * c) / (a * e - b * c)
    return (p[0] + a * t, p[1] + b * t)


def move(pts, k=1, turn=0, flip=False):
    """A scaled, mirrored and turned copy of points."""
    t, k = radians(turn), float(k)
    out = {}
    for i, (x, y) in pts.items():
        x, y = (-x if flip else x) * k, y * k
        out[i] = (x * cos(t) - y * sin(t), x * sin(t) + y * cos(t))
    return out


def beside(T, U, gap):
    """U shifted to stand to the right of T on the same level."""
    dx = max(v[0] for v in T.values()) + gap - min(v[0] for v in U.values())
    dy = min(v[1] for v in T.values()) - min(v[1] for v in U.values())
    return {i: (x + dx, y + dy) for i, (x, y) in U.items()}


def fig(pts, objs, show="", notes=(), height=200, w=9.0, h=5.0):
    """The points in the problem's own units, shrunk evenly to the page.
    notes: (p, q, side, text), text beside the middle of pq, on the left of p to q when side > 0."""
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = min(w / max(max(xs) - min(xs), 1e-9), h / max(max(ys) - min(ys), 1e-9))
    pts = {i: (x * k, y * k) for i, (x, y) in pts.items()}
    objs = list(objs)
    for j, (p, q, side, text) in enumerate(notes):
        a, b = pts[p], pts[q]
        L = dist(a, b) or 1
        o = side * (0.42 + 0.1 * (len(str(text)) - 1) * abs(b[1] - a[1]) / L)
        pts[f"n{j}"] = ((a[0] + b[0]) / 2 - (b[1] - a[1]) / L * o, (a[1] + b[1]) / 2 + (b[0] - a[0]) / L * o)
        objs.append(note(f"n{j}", text))
    return geo_fig(pts, objs, show=list(show) if isinstance(show, str) else show, height=height)


def sides(*names, **kw):
    return [seg(s[0], s[1], **kw) for s in names]


def cut(c, b, a, t):
    """Triangle ABC with D on AB and E on AC, AD = t AB, AE = t AC."""
    T = tri(c, b, a)
    return T | {"D": on(T["A"], T["B"], t), "E": on(T["A"], T["C"], t)}


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Харьцаа ба пропорц", "Ratio and proportion"),
         ("Харьцааг хуваалтаар жишиж, пропорцыг хөндлөн үржвэрээр бодно.", "Compare by dividing, and solve a proportion with cross products."),
         ("Харьцаагаар хэрчим, өнцөг, хэмжээсийг олох.", "Use ratios to find segments, angles and measurements."),
         ("Харьцааны нэг хэсгийг үсгээр тэмдэглээд бүгдийг түүгээр илэрхийлнэ.", "Name one part of the ratio with a letter and write everything with it."))


@A.kind("direct", 1, [(3, 5), (2, 7), (5, 8)])
def _(a, b):
    e = F("x + y", "y - x")
    return P(f"$x : y = {a} : {b}$ бол ${e}$ илэрхийллийн утгыг олоорой.", f"$x : y = {a} : {b}$. Find the value of ${e}$.",
             n(Q(a + b, b - a)), [(n(Q(b - a, a + b)), "inverted", ("Хүртвэр, хуваарийг сольжээ.", "The numerator and the denominator are swapped.")),
                                  (n(-Q(a + b, b - a)), "sign", ("Хуваарьт $y - x$ байгаа. $y$ нь $x$-ээс их.", "The denominator is $y - x$, and $y$ is larger than $x$.")),
                                  (n(a + b), "halfway", ("Энэ нь зөвхөн хүртвэрийн хэсгийн тоо. Хуваарийг мартжээ.", "That is only the number of parts in the numerator. The denominator was left out."))],
             bi(f"$x = {a}t,\\ y = {b}t$. ${e} = {F(f'{a+b}t', f'{b-a}t')} = {rat(Q(a+b, b-a))}$."),
             (f"$x = {a}t$, $y = {b}t$ гэж тэмдэглээрэй.", f"Write $x = {a}t$ and $y = {b}t$."), [f"Eq(({a}+{b})/Integer({b}-{a}), {S(Q(a+b, b-a))})"])


@A.kind("reverse", 1, [(2, 6, 4), (5, 6, 4), (-1, 5, 4)])
def _(c, p, q):
    x = next(v for v in range(1, 30) if v * (v + c) == p * q)
    y = -x - c
    top = f"x {'+' if c > 0 else '-'} {abs(c)}"
    quad = f"x^2 {'+' if c > 0 else '-'} {'' if abs(c) == 1 else abs(c)}x - {p*q} = 0"
    return P(f"${F(top, p)} = {F(q, 'x')}$ пропорцод $x$ нь хэрчмийн урт. $x$-ийг олоорой.", f"In the proportion ${F(top, p)} = {F(q, 'x')}$, $x$ is the length of a segment. Find $x$.",
             n(x), [(n(-y), "sign", ("Квадрат тэгшитгэлийн шийдийн тэмдгийг алджээ.", "The sign of a root of the quadratic was lost.")),
                    (n(p * q), "halfway", ("Энэ нь хөндлөн үржвэр. Тэгшитгэлээ цааш бодоорой.", "That is the cross product. Go on and solve the equation.")),
                    (f"${x},\\ {y}$", "sign", ("Хэрчмийн урт сөрөг байж болохгүй.", "The length of a segment cannot be negative."))],
             (f"Хөндлөн үржвэр: $x({top}) = {p*q}$, ${quad}$. Шийдүүд нь ${x}$ ба ${y}$. Урт эерэг тул $x = {x}$.",
              f"Cross products: $x({top}) = {p*q}$, ${quad}$. The roots are ${x}$ and ${y}$. A length is positive, so $x = {x}$."),
             ("Хөндлөн үржүүлээд квадрат тэгшитгэл гаргаарай.", "Multiply across to get a quadratic equation."), [f"Eq(Rational({x}+({c}),{p}), Rational({q},{x}))", f"Eq({y}*({y}+({c})), {p*q})", f"Gt({x}+({c}), 0)"])


@A.kind("multi-step", 2, [(1, 3, 6, 7), (3, 2, 4, 5), (1, 2, 8, 3)])
def _(a, b, c, e):
    # A : B = a : b and B : C = c : e; b divides c or the other way round
    l = max(b, c)
    x, y, z = a * l // b, l, e * l // c
    s = x + y + z
    A_, B_, C_ = [Q(180 * v, s) for v in (x, y, z)]
    assert l % b == 0 and l % c == 0 and all(v.q == 1 for v in (A_, B_, C_)) and len({A_, B_, C_}) == 3
    return P(f"$ABC$ гурвалжинд $\\angle A : \\angle B = {a} : {b}$, $\\angle B : \\angle C = {c} : {e}$. $\\angle C$ хэдэн градус вэ?", f"In triangle $ABC$, $\\angle A : \\angle B = {a} : {b}$ and $\\angle B : \\angle C = {c} : {e}$. How many degrees is $\\angle C$?",
             n(C_), [(n(A_), "other-part", ("Энэ нь $\\angle A$.", "That is $\\angle A$.")), (n(B_), "other-part", ("Энэ нь $\\angle B$.", "That is $\\angle B$.")),
                     (n(Q(180 * e, c + e)), "part-missed", ("$\\angle A$-г мартжээ. Гурван өнцгийн нийлбэр $180^\\circ$.", "Angle $A$ was left out. The three angles add to $180^\\circ$."))],
             (f"$\\angle B$-г хоёр харьцаанд ижил тоогоор бичвэл $\\angle A : \\angle B : \\angle C = {x} : {y} : {z}$. Нийт ${s}$ хэсэг нь $180^\\circ$, тиймээс $\\angle C = 180^\\circ \\cdot {F(z, s)} = {C_}^\\circ$.",
              f"Write $\\angle B$ with the same number in both ratios: $\\angle A : \\angle B : \\angle C = {x} : {y} : {z}$. All ${s}$ parts make $180^\\circ$, so $\\angle C = 180^\\circ \\cdot {F(z, s)} = {C_}^\\circ$."),
             ("Хоёр харьцаанд $\\angle B$-гийн тоог ижил болгоорой.", "Make the number for $\\angle B$ the same in the two ratios."), [f"Eq({A_}+{B_}+{C_}, 180)", f"Eq(Rational({A_},{B_}), Rational({a},{b}))", f"Eq(Rational({B_},{C_}), Rational({c},{e}))"])


@A.kind("figure", 2, [(2, 3, 7, 3, 6), (1, 3, 2, 1, 10), (1, 4, 3, 5, 7)])
def _(a, b, c, e, t):
    u, v = Q(a, a + b), Q(c, c + e)
    L = t / (v - u)
    assert L.q == 1 and v > u
    pts = {"A": (0, 0), "C": (float(u) * 9, 0), "D": (float(v) * 9, 0), "B": (9, 0)}
    return P(f"Зурагт $AB$ хэрчим дээрх $C$, $D$ цэгийн хувьд $AC : CB = {a} : {b}$, $AD : DB = {c} : {e}$, $CD = {t}$. $AB$ хэрчмийн уртыг олоорой.",
             f"In the figure, $C$ and $D$ lie on segment $AB$ with $AC : CB = {a} : {b}$, $AD : DB = {c} : {e}$ and $CD = {t}$. Find the length of $AB$.",
             n(L), [(n(u * L), "other-part", is_("AC")), (n(v * L), "other-part", is_("AD")), (n((1 - u) * L), "other-part", is_("CB"))],
             (f"$AC = {rat(u)}AB$, $AD = {rat(v)}AB$. $CD = \\left({rat(v)} - {rat(u)}\\right)AB = {rat(v-u)}AB = {t}$ тул $AB = {L}$.", f"$AC = {rat(u)}AB$ and $AD = {rat(v)}AB$. $CD = \\left({rat(v)} - {rat(u)}\\right)AB = {rat(v-u)}AB = {t}$, so $AB = {L}$."),
             ("$AC$ ба $AD$ хоёрыг $AB$-ийн хэсгээр илэрхийлээрэй.", "Write $AC$ and $AD$ as fractions of $AB$."), [f"Eq({S(v)}*{L} - {S(u)}*{L}, {t})"],
             fig=geo_fig(pts, [seg("A", "C"), seg("C", "D", str(t)), seg("D", "B")], show="ACDB", height=80))


@A.kind("modelling", 2, [(48, 36), (64, 48), (80, 60)])
def _(w, h):
    v = Q(9 * w, 16)
    s = (h - v) / 2
    t = float(s)
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "e": (0, t), "f": (w, t), "g": (w, h - t), "i": (0, h - t)}
    return P(f"Дэлгэцийн өргөн ${w}$ см, өндөр ${h}$ см. Өргөн, өндрийн харьцаа нь $16 : 9$ байх бичлэгийг дэлгэцийн бүх өргөнөөр гаргахад дээд, доод талд нь ижил өндөртэй хоёр хоосон зурвас үлдэнэ. Нэг зурвасын өндөр хэдэн см вэ?",
             f"A screen is ${w}$ cm wide and ${h}$ cm high. A video whose width and height are in the ratio $16 : 9$ fills the whole width, so two empty strips of the same height are left above and below it. How many cm high is one strip?",
             d(s), [(d(2 * s), "halfway", ("Энэ нь хоёр зурвасын нийт өндөр.", "That is the height of the two strips together.")), (d(v), "halfway", ("Энэ нь бичлэгийн өндөр.", "That is the height of the video.")), (d(v / 2), "halfway", ("Бичлэгийн өндрийг дэлгэцийн өндрөөс хасаагүй байна.", "The height of the video was not subtracted from the height of the screen."))],
             (f"Бичлэгийн өндөр ${w} \\cdot {F(9, 16)} = {dec(v)}$ см. Хоёр зурваст ${h} - {dec(v)} = {dec(2*s)}$ см үлдэнэ. Нэг нь ${dec(s)}$ см.", f"The video is ${w} \\cdot {F(9, 16)} = {dec(v)}$ cm high. That leaves ${h} - {dec(v)} = {dec(2*s)}$ cm for two strips, ${dec(s)}$ cm each."),
             ("Эхлээд бичлэгийн өндрийг пропорцоор олоорой.", "First find the height of the video with a proportion."), [f"Eq(({h} - {w}*Rational(9,16))/2, {S(s)})"],
             fig=fig(pts, [polygon("e", "f", "g", "i", fill=True, color="blue"), polygon("a", "b", "c", "d")], notes=[("a", "b", -1, w), ("b", "c", -1.2, h), ("e", "g", 0.001, "16 : 9")], height=190, h=4.6))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Төстэй олон өнцөгт", "Similar polygons"),
         ("Харгалзах өнцгүүд тэнцүү, харгалзах талууд пропорционал байвал дүрсүүд төстэй.", "Figures are similar when matching angles are equal and matching sides are in one ratio."),
         ("Харгалзах талыг таньж, дутуу хэмжээг олох.", "Match corresponding sides and find missing measurements."),
         ("Тэнцүү өнцгөөс нь эхэлж харгалзах оройг олоод дараа нь пропорц бичнэ.", "Start from the equal angles to match the vertices, then write a proportion."))


@B.kind("figure", 1, [(6, 8, 9, Q(3, 2), 200), (10, 8, 14, Q(1, 2), 150), (4, 6, 5, Q(5, 2), 170)])
def _(p, q, r, k, turn):
    """AC = p lies opposite B (one arc), AB = q opposite C (two arcs); the copy is mirrored and turned."""
    T = tri(q, p, r)
    U = beside(T, {i + "1": v for i, v in move(T, k, turn, flip=True).items()}, 0.25 * r)
    near(dist(U["A1"], U["C1"]), k * p)
    x = q * k
    return P("Зурагт ижил тэмдэгтэй өнцгүүд тэнцүү. $x$-ийг олоорой.", "Angles with the same mark in the figure are equal. Find $x$.",
             n(x), [(n(Q(p * p * k, q)), "mismatch"), (n(q + p * k - p), "added"), (n(Q(q) / k), "inverted")],
             (f"Хоёр өнцөг тэнцүү тул гурвалжнууд төстэй. ${rat(p*k)}$ ба ${p}$ нь нэг нумтай өнцгийн, $x$ ба ${q}$ нь хоёр нумтай өнцгийн эсрэг талууд. $x = {q} \\cdot {F(rat(p*k), p)} = {rat(x)}$.",
              f"Two angles are equal, so the triangles are similar. ${rat(p*k)}$ and ${p}$ lie opposite the angles with one arc, $x$ and ${q}$ opposite the angles with two arcs. $x = {q} \\cdot {F(rat(p*k), p)} = {rat(x)}$."),
             ("Тал бүр ямар тэмдэгтэй өнцгийн эсрэг байгааг хараарай.", "Look at which marked angle each side is opposite to."), [f"Eq({S(x)}/{q}, {S(p*k)}/{p})"],
             fig=fig(T | U, [*sides("AB", "BC", "CA"), *[seg(a + "1", b + "1") for a, b in ("AB", "BC", "CA")], ang("B", "A", "C", arcs=1), ang("C", "A", "B", arcs=2), ang("B1", "A1", "C1", arcs=1), ang("C1", "A1", "B1", arcs=2)],
                     notes=[("B", "A", 1, q), ("C", "A", -1, p), ("B1", "A1", -1, "x"), ("C1", "A1", 1, rat(p * k))]))


@B.kind("stripped-drill", 1, [(50, 60, (2, 1, 0), "FED"), (35, 65, (1, 2, 0), "FDE"), (40, 85, (2, 0, 1), "EFD")])
def _(a, b, perm, key):
    """perm: which angle of ABC sits at D, E, F."""
    c = 180 - a - b
    A3 = (a, b, c)
    at = {"DEF"[i]: A3[perm[i]] for i in range(3)}
    assert "".join(next(l for l in "DEF" if at[l] == v) for v in A3) == key and len(set(A3)) == 3
    s = lambda t: sin(radians(t))
    T = tri(s(c), s(b), s(a))
    U = tri(s(at["F"]), s(at["E"]), s(at["D"]))
    U = beside(T, {{"A": "D", "B": "E", "C": "F"}[i]: v for i, v in move(U, 0.85).items()}, 0.3)
    shown = [l for l in "DEF" if at[l] != b]  # only one of the two shown angles is also shown in ABC
    return P("Зурагт хоёр гурвалжны зарим өнцгийг өгчээ. $\\triangle ABC$-тэй төстэй хоёр дахь гурвалжны гурван оройг $A$, $B$, $C$ оройд харгалзах дарааллаар нь бичээрэй.",
             "The figure gives some angles of two similar triangles. Write the three vertices of the second triangle in the order that matches $A$, $B$, $C$ in $\\triangle ABC$.",
             f"${key}$", [(f"${o}$", "mismatch", ("Оройнуудын дараалал тэнцүү өнцгүүдийн дараалалтай таарахгүй байна.", "The order of the vertices does not follow the equal angles.")) for o in ("DEF", "EDF", "DFE", "FDE") if o != key],
             (f"$\\angle C = 180^\\circ - {a}^\\circ - {b}^\\circ = {c}^\\circ$. $\\angle A = \\angle {key[0]}$, $\\angle C = \\angle {key[2]}$ тул $\\angle B = \\angle {key[1]}$. Иймд $\\triangle ABC \\sim \\triangle {key}$.",
              f"$\\angle C = 180^\\circ - {a}^\\circ - {b}^\\circ = {c}^\\circ$. $\\angle A = \\angle {key[0]}$ and $\\angle C = \\angle {key[2]}$, so $\\angle B = \\angle {key[1]}$. That gives $\\triangle ABC \\sim \\triangle {key}$."),
             ("Эхлээд дутуу өнцгийг олоорой.", "Find the missing angle first."), [f"Eq(180-{a}-{b}, {c})", f"Eq({at[key[0]]}, {a})", f"Eq({at[key[2]]}, 180-{a}-{b})"],
             fig=fig(T | U, [*sides("AB", "BC", "CA", "DE", "EF", "FD"), ang("A", "B", "C", f"{a}°"), ang("B", "A", "C", f"{b}°"),
                             *[ang(l, *[o for o in "DEF" if o != l], f"{at[l]}°") for l in shown]], show="ABCDEF"))


@B.kind("reverse", 2, [(30, 20, 6), (24, 20, 6), (36, 24, 9)])
def _(w, h, p):
    q = Q(p * h, w)
    y = float(q)
    pts = {"a": (-p, -y), "b": (w + p, -y), "c": (w + p, h + y), "e": (-p, h + y), "f": (0, 0), "g": (w, 0), "i": (w, h), "j": (0, h),
           "l": (-p, h / 2), "r": (0, h / 2), "s": (w / 2, 0), "t": (w / 2, -y)}
    W_, H_ = w + 2 * p, h + 2 * q
    return P(f"${w} \\times {h}$ см зургийг цаасан дээр наав. Цаасны өргөн нь өндрөөсөө их. Зүүн, баруун талд нь тус бүр ${p}$ см зай үлджээ. Цаас зурагтайгаа төстэй байхын тулд дээд, доод талд нь тус бүр хэдэн см зай үлдээх вэ?",
             f"A ${w} \\times {h}$ cm picture is glued onto a sheet of paper that is wider than it is high, with ${p}$ cm of paper showing on the left and on the right. How many cm must show at the top and at the bottom, each, for the sheet to be similar to the picture?",
             n(q), [(n(p), "added", ("Ижил зай үлдээвэл цаас зурагтай төстэй болохгүй. Хоёр хэмжээсийг ижил тоогоор үржүүлнэ.", "Equal margins do not give a similar rectangle. Both measurements must be multiplied by one number.")),
                    (n(2 * q), "halfway", ("Энэ нь дээд, доод зайн нийлбэр.", "That is the top and the bottom margin together.")), (rn(Q(p * w, h)), "inverted")],
             (f"Цаасны өргөн ${w} + 2 \\cdot {p} = {W_}$ см, коэффициент ${F(W_, w)} = {rat(Q(W_, w))}$. Өндөр ${h} \\cdot {rat(Q(W_, w))} = {rat(H_)}$ см. Нэг талын зай ${F(f'{rat(H_)} - {h}', 2)} = {rat(q)}$ см.",
              f"The sheet is ${w} + 2 \\cdot {p} = {W_}$ cm wide, so the factor is ${F(W_, w)} = {rat(Q(W_, w))}$. Its height is ${h} \\cdot {rat(Q(W_, w))} = {rat(H_)}$ cm. One margin is ${F(f'{rat(H_)} - {h}', 2)} = {rat(q)}$ cm."),
             ("Цаасны бүтэн өргөнийг олоод масштабын коэффициентийг бичээрэй.", "Find the full width of the sheet, then the scale factor."), [f"Eq(Rational({w}+2*{p},{w}), ({h}+2*{S(q)})/{h})"],
             fig=fig(pts, [polygon("a", "b", "c", "e"), polygon("f", "g", "i", "j", fill=True, color="blue"), seg("l", "r"), seg("s", "t")],
                     notes=[("l", "r", 1, p), ("s", "t", 1, "?"), ("j", "i", -1, w), ("g", "i", 1.2, h)]))


@B.kind("figure", 3, [(2, 10), (3, 6), (5, 4)])
def _(k, s):
    L = s * sqrt(k)
    pts = {"a": (0, 0), "b": (L, 0), "c": (L, s), "e": (0, s)}
    cuts = []
    for i in range(1, k):
        pts |= {f"u{i}": (L * i / k, 0), f"v{i}": (L * i / k, s)}
        cuts.append(seg(f"u{i}", f"v{i}", dashed=True))
    f = lambda c, r: f"{c}\\sqrt{{{r}}}"
    near(L / s, s / (L / k))
    return P(f"Тэгш өнцөгтийг зурагт үзүүлснээр ${k}$ тэнцүү хэсэгт хуваахад хэсэг бүр нь анхны тэгш өнцөгттэй төстэй болжээ. Анхны тэгш өнцөгтийн богино тал ${s}$. Урт талыг нь хураангуй язгуур хэлбэрээр олоорой.",
             f"A rectangle is cut into ${k}$ equal parts as shown, and every part is similar to the whole rectangle. The short side of the whole rectangle is ${s}$. Find its long side as a simplified square root.",
             f"${f(s, k)}$", [(n(k * s), "mismatch", ("Урт тал нь богино талыг хэсгийн тоогоор үржүүлсэнтэй тэнцүү биш. Анхны богино тал нь хэсгийн урт тал болно.", "The long side is not the short side times the number of parts. The short side of the whole is the long side of a part.")),
                              (n(k * s * s), "no-root", ("Энэ нь урт талын квадрат. Язгуур аваагүй байна.", "That is the square of the long side. The square root was not taken.")), (n(Q(k * s, 2)) if k != 2 else n(Q(3 * s, 2)), "guess", ("Энэ уртаар хоёр тэгш өнцөгтийн талуудын харьцаа ижил гарахгүй.", "With that length the two rectangles do not have the same ratio of sides."))],
             (f"Урт тал $x$ бол хэсгийн талууд ${s}$ ба ${F('x', k)}$. ${F('x', s)} = {s} : {F('x', k)}$ буюу $x^2 = {k} \\cdot {s}^2$. $x = {f(s, k)}$.",
              f"With the long side $x$, a part has sides ${s}$ and ${F('x', k)}$. ${F('x', s)} = {s} : {F('x', k)}$, that is $x^2 = {k} \\cdot {s}^2$. $x = {f(s, k)}$."),
             (f"Хэсгийн урт тал нь ${s}$.", f"The long side of a part is ${s}$."), [f"Eq(({s}*sqrt({k}))/{s}, {s}/({s}*sqrt({k})/{k}))"],
             fig=fig(pts, [polygon("a", "b", "c", "e"), *cuts], notes=[("e", "a", -1.2, s), ("a", "b", -1, "x")], height=190, h=4.6))


@B.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st = [("Нэг ромбын нэг өнцөг нөгөө ромбын нэг өнцөгтэй тэнцүү. Энэ хоёр ромб төстэй байх уу?", "An angle of one rhombus is equal to an angle of another rhombus. Are the rhombuses similar?"),
          ("Хоёр тэгш өнцөгт төстэй байх уу?", "Take two rectangles. Are they similar?"),
          ("Квадрат ба квадрат биш ромб хоёр төстэй байх уу?", "Take a square and a rhombus that is not a square. Are they similar?")][i]
    why = [("Ромбын нэг өнцөг бусад гурвыг нь тодорхойлно. Ромб бүрийн дөрвөн тал тэнцүү тул харгалзах талуудын харьцаа нь мөн ижил. Үргэлж төстэй.", "One angle of a rhombus fixes the other three. The four sides of each rhombus are equal, so matching sides are in one ratio too. They are always similar."),
           ("Өнцгүүд нь бүгд $90^\\circ$, гэхдээ талуудын харьцаа өөр байж болно: $2 \\times 3$ ба $4 \\times 6$ төстэй, $2 \\times 3$ ба $2 \\times 5$ төстэй биш.", "All the angles are $90^\\circ$, but the ratio of the sides can differ: $2 \\times 3$ and $4 \\times 6$ are similar, $2 \\times 3$ and $2 \\times 5$ are not."),
           ("Талууд нь пропорционал, гэхдээ ромбын өнцөг $90^\\circ$ биш. Харгалзах өнцгүүд тэнцүү биш тул хэзээ ч төстэй биш.", "The sides are in one ratio, but the angles of the rhombus are not $90^\\circ$. Matching angles are not equal, so they are never similar.")][i]
    hint = [("Ромбын нэг өнцгөөр бусдыг нь олоорой.", "Find the other angles of a rhombus from one of them."), ("Хоёр өөр хос тэгш өнцөгт зураарай.", "Draw two different pairs of rectangles."), ("Өнцгүүдийг нь жишээрэй.", "Compare their angles.")][i]
    return P(st[0] + " «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", st[1] + " Answer with always, sometimes or never.",
             WORDS[i], [(w, "wrong-word") for j, w in enumerate(WORDS) if j != i] + [ONLY], why, hint, None)


@B.kind("reverse", 2, [(6, 9, 12), (4, 10, 20), (8, 12, 6)])
def _(a, b, s):
    u, v = Q(s * b, a), Q(s * a, b)
    lo, hi = sorted((u, v))
    return P(f"Нэг тэгш өнцөгтийн талууд ${a}$ ба ${b}$. Түүнтэй төстэй тэгш өнцөгтийн нэг тал ${s}$. Нөгөө талынх нь боломжит хоёр уртыг бичээрэй.",
             f"A rectangle has sides ${a}$ and ${b}$. A similar rectangle has one side of length ${s}$. Write the two possible lengths of its other side.",
             f"${rat(lo)},\\ {rat(hi)}$", [(n(u), "one-of-two"), (n(v), "one-of-two"), (f"${rat(s - (b - a))},\\ {rat(s + b - a)}$", "added")],
             (f"${s}$ нь ${a}$ талд харгалзвал нөгөө тал ${s} \\cdot {F(b, a)} = {rat(u)}$. ${s}$ нь ${b}$ талд харгалзвал ${s} \\cdot {F(a, b)} = {rat(v)}$.", f"If ${s}$ matches the side ${a}$, the other side is ${s} \\cdot {F(b, a)} = {rat(u)}$. If ${s}$ matches the side ${b}$, it is ${s} \\cdot {F(a, b)} = {rat(v)}$."),
             (f"${s}$ нь богино ч байж болно, урт ч байж болно.", f"The side ${s}$ may be the short one or the long one."), [f"Eq(Rational({s},{a}), {S(u)}/{b})", f"Eq(Rational({s},{b}), {S(v)}/{a})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Гурвалжны төстэйн шинж", "Proving triangles similar"),
         ("ӨӨ, ТТТ, ТӨТ шинжээр төстэйг тогтоож, дараа нь пропорц бичнэ.", "Prove the triangles similar by AA, SSS or SAS, then write the proportion."),
         ("Төстэйн шинжийг таньж, далд төстэй хосыг олох.", "Recognise the similarity tests and find hidden similar pairs."),
         ("Нийтлэг өнцөг, босоо өнцөг, тэгш өнцөг хайгаарай. Хоёр өнцөг хангалттай.", "Look for a shared angle, vertical angles or right angles. Two angles are enough."))


@C.kind("figure", 1, [("SAS",), ("AA",), ("SSS",)])
def _(t):
    name = {"SAS": ("ТӨТ", "SAS"), "AA": ("ӨӨ", "AA"), "SSS": ("ТТТ", "SSS")}
    k, L1, L2, O = Q(2, 3), {}, {}, []
    if t == "SAS":
        u = radians(40)
        T = {"A": (0, 0), "B": (9, 0), "C": (6 * cos(u), 6 * sin(u))}
        L1, L2, O = {"AB": 9, "AC": 6}, {"AB": 6, "AC": 4}, [ang("A", "B", "C", "40°"), ang("A1", "B1", "C1", "40°")]
        why = (f"${F(6, 4)} = {F(9, 6)} = {F(3, 2)}$, тэдгээр талын хоорондох өнцөг хоёуланд нь $40^\\circ$. ТӨТ шинжээр төстэй.", f"${F(6, 4)} = {F(9, 6)} = {F(3, 2)}$, and the angle between those sides is $40^\\circ$ in both. They are similar by SAS.")
        chk = ["Eq(Rational(6,4), Rational(9,6))"]
    elif t == "AA":
        s = lambda a: 9 * sin(radians(a))
        T = tri(s(45), s(65), s(70))
        O = [ang("A", "B", "C", "70°"), ang("B", "A", "C", "65°"), ang("B1", "A1", "C1", "65°"), ang("C1", "A1", "B1", "45°")]
        why = ("Эхний гурвалжны гурав дахь өнцөг $180^\\circ - 70^\\circ - 65^\\circ = 45^\\circ$. $65^\\circ$ ба $45^\\circ$ өнцөг хоёуланд нь бий. ӨӨ шинжээр төстэй.", "The third angle of the first triangle is $180^\\circ - 70^\\circ - 65^\\circ = 45^\\circ$. Both triangles have angles of $65^\\circ$ and $45^\\circ$. They are similar by AA.")
        chk = ["Eq(180-70-65, 45)"]
    else:
        T = tri(6, 9, 12)
        L1, L2 = {"AB": 6, "AC": 9, "BC": 12}, {"AB": 4, "AC": 6, "BC": 8}
        why = (f"${F(6, 4)} = {F(9, 6)} = {F(12, 8)} = {F(3, 2)}$. Гурван тал пропорционал тул ТТТ шинжээр төстэй.", f"${F(6, 4)} = {F(9, 6)} = {F(12, 8)} = {F(3, 2)}$. All three pairs of sides are in one ratio, so they are similar by SSS.")
        chk = ["Eq(Rational(6,4), Rational(9,6))", "Eq(Rational(9,6), Rational(12,8))"]
    U = beside(T, {i + "1": v for i, v in move(T, k, 0, flip=True).items()}, 1.5)
    if t != "SAS":
        near(dist(U["A1"], U["B1"]) * 1.5, dist(T["A"], T["B"]))
    side_of = {"AB": -1, "AC": 1, "BC": -1} if t == "SAS" else {"AB": -1, "AC": 1, "BC": -1}
    notes = [(a + z, b + z, side_of[a + b] * (1 if z == "" else -1), L[a + b]) for z, L in (("", L1), ("1", L2)) for a, b in ("AB", "AC", "BC") if a + b in L]
    return P("Зурагт өгсөн хэмжээсээр хоёр гурвалжин ямар шинжээр төстэй вэ? ӨӨ, ТТТ, ТӨТ гэсэн товчлолын нэгийг бичээрэй.", "By which test do the measurements in the figure show that the two triangles are similar? Write one of the short names AA, SSS, SAS.",
             name[t], [(name[o], "wrong-test", ("Зурагт хэдэн тал, хэдэн өнцөг өгснийг дахин хараарай.", "Look again at how many sides and how many angles are given.")) for o in name if o != t] + [(("өгөгдөл дутуу", "not enough information"), "wrong-test", ("Өгөгдөл хүрэлцэнэ. Дутуу өнцөг эсвэл талуудын харьцааг бодоорой.", "There is enough. Work out a missing angle or the ratios of the sides."))],
             why, ("Өнцөг өгсөн үү, тал өгсөн үү гэдгийг эхэлж хараарай.", "First see whether angles or sides are given."), chk,
             fig=fig(T | U, [seg(a + z, b + z) for z in ("", "1") for a, b in ("AB", "BC", "CA")] + O, notes=notes, h=4.2, height=190))


@C.kind("find-the-mistake", 2, [("AB", "BC", "DE", "EF", (6, 9, 4, 6), "A", "B", ("Ганаа", "Ganaa")), ("AC", "BC", "DF", "EF", (10, 8, 15, 12), "A", "C", ("Сараа", "Saraa")),
                                ("AB", "AC", "DE", "DF", (12, 15, 8, 10), "B", "A", ("Болд", "Bold"))])
def _(s1, s2, t1, t2, v, w, r, nm):
    pr = {"A": "D", "B": "E", "C": "F"}
    e = lambda x, y: f"$\\angle {x} = \\angle {y}$"
    o = next(x for x in "ABC" if x not in (w, r))
    no = ("Энэ өнцөг өгсөн хоёр талын хооронд ороогүй.", "That angle is not between the two given sides.")
    return P(f"${s1} = {v[0]}$, ${s2} = {v[1]}$, ${t1} = {v[2]}$, ${t2} = {v[3]}$, {e(w, pr[w])}. {nm[0]} «ТӨТ шинжээр $\\triangle ABC \\sim \\triangle DEF$» гэж бичсэн нь алдаатай. ТӨТ шинжийг хэрэглэхийн тулд өөр ямар хоёр өнцөг тэнцүү байх ёстой вэ? Тэнцэтгэлээр бичээрэй.",
             f"${s1} = {v[0]}$, ${s2} = {v[1]}$, ${t1} = {v[2]}$, ${t2} = {v[3]}$, {e(w, pr[w])}. {nm[1]} writes “$\\triangle ABC \\sim \\triangle DEF$ by SAS”, which is a mistake. What other two angles would have to be equal for the SAS test? Write an equality.",
             e(r, pr[r]), [(e(w, pr[w]), "wrong-angle", no), (e(o, pr[o]), "wrong-angle", no), (e(r, pr[w]), "mismatch", ("Энэ хоёр өнцөг харгалзах өнцөг биш.", "Those two angles do not correspond."))],
             (f"${F(v[0], v[2])} = {F(v[1], v[3])}$ үнэн. ${s1}$ ба ${s2}$ талын хоорондох өнцөг нь $\\angle {r}$, ${t1}$ ба ${t2}$ талынх нь $\\angle {pr[r]}$. Тиймээс {e(r, pr[r])} хэрэгтэй.", f"${F(v[0], v[2])} = {F(v[1], v[3])}$ is true. The angle between ${s1}$ and ${s2}$ is $\\angle {r}$, and the one between ${t1}$ and ${t2}$ is $\\angle {pr[r]}$. So {e(r, pr[r])} is needed."),
             ("ТӨТ шинжид өнцөг нь хоёр талын хооронд байна.", "In the SAS test the angle lies between the two sides."), [f"Eq(Rational({v[0]},{v[2]}), Rational({v[1]},{v[3]}))"])


@C.kind("reverse", 3, [((8, 12, 18), (12, 18)), ((9, 12, 16), (12, 16)), ((16, 20, 25), (16, 20))])
def _(t, g):
    third = []
    for x in t:  # every way a scaled copy can hold both given sides
        for y in t:
            if x != y and Q(g[0], x) == Q(g[1], y) != 1:
                k = Q(g[0], x)
                third.append((k, next(k * z for z in t if z not in (x, y))))
    assert len(third) == 1, third
    k, r = third[0]
    left = next(z for z in t if z not in g)
    return P(f"Нэг гурвалжны талууд ${t[0]}$, ${t[1]}$, ${t[2]}$. Түүнтэй төстэй боловч тэнцүү биш өөр гурвалжны хоёр тал нь мөн ${g[0]}$ ба ${g[1]}$. Тэр гурвалжны гурав дахь талыг олоорой.",
             f"A triangle has sides ${t[0]}$, ${t[1]}$ and ${t[2]}$. Another triangle is similar to it but not congruent, and two of its sides are also ${g[0]}$ and ${g[1]}$. Find its third side.",
             n(r), [(n(left), "congruent", ("Ингэвэл хоёр гурвалжин тэнцүү болно.", "Then the two triangles would be congruent.")), (n(Q(left) * k), "mismatch", ("Аль тал аль талд харгалзахыг шалгаарай. Гурван харьцаа бүгд ижил байх ёстой.", "Check which side matches which. All three ratios must be the same.")),
                    (n(g[0] + g[1] - left), "added", ("Талуудыг нэмж хасаж биш, харьцаагаар нь олно.", "Use the ratio of the sides, not sums and differences."))],
             (f"Коэффициент $1$ биш тул ${g[0]}$ ба ${g[1]}$ өөр талуудад харгалзана: ${F(g[0], rat(g[0]/k))} = {F(g[1], rat(g[1]/k))} = {rat(k)}$. Гурав дахь тал ${rat(r/k)} \\cdot {rat(k)} = {rat(r)}$.",
              f"The factor is not $1$, so ${g[0]}$ and ${g[1]}$ match other sides: ${F(g[0], rat(g[0]/k))} = {F(g[1], rat(g[1]/k))} = {rat(k)}$. The third side is ${rat(r/k)} \\cdot {rat(k)} = {rat(r)}$."),
             (f"Хоёр дахь гурвалжны ${g[0]}$ тал эхнийхийн ${g[0]}$ талд харгалзахгүй.", f"The side ${g[0]}$ of the second triangle does not match the side ${g[0]}$ of the first."), [f"Eq({g[0]}/{S(g[0]/k)}, {S(k)})", f"Eq({g[1]}/{S(g[1]/k)}, {S(k)})", f"Eq({S(r)}, {S(k)}*{S(r/k)})"])


@C.kind("figure", 2, [(12, 9, Q(27, 2), Q(1, 3)), (15, 10, 20, Q(2, 5)), (14, 8, 12, Q(1, 2))])
def _(c, b, a, k):
    ad, ae, de = b * k, c * k, a * k
    T = tri(c, b, a)
    T |= {"D": on(T["A"], T["B"], ad / c), "E": on(T["A"], T["C"], ae / b)}
    near(dist(T["D"], T["E"]), de)
    return P(f"Зурагт $AB = {c}$, $AC = {b}$, $BC = {dec(a)}$, $AD = {ad}$, $AE = {ae}$. $DE$-ийн уртыг олоорой.", f"In the figure $AB = {c}$, $AC = {b}$, $BC = {dec(a)}$, $AD = {ad}$ and $AE = {ae}$. Find the length of $DE$.",
             rn(de), [(rn(Q(a) * ad / c), "parallel", ("$DE$ ба $BC$ параллель биш: $\\frac{AD}{AB} \\ne \\frac{AE}{AC}$.", "$DE$ and $BC$ are not parallel: $\\frac{AD}{AB} \\ne \\frac{AE}{AC}$.")), (rn(Q(a) * ae / b), "parallel", ("$AE$-г $AC$-тэй жишжээ. $AE$ ямар талд харгалзахыг шалгаарай.", "$AE$ was compared with $AC$. Check which side $AE$ matches.")), (rn(Q(a) - ad), "added")],
             (f"${F('AD', 'AC')} = {F(ad, b)} = {rat(k)}$, ${F('AE', 'AB')} = {F(ae, c)} = {rat(k)}$, $\\angle A$ нийтлэг. ТӨТ шинжээр $\\triangle ADE \\sim \\triangle ACB$. $DE = {rat(k)}BC = {dec(de)}$.",
              f"${F('AD', 'AC')} = {F(ad, b)} = {rat(k)}$, ${F('AE', 'AB')} = {F(ae, c)} = {rat(k)}$, and $\\angle A$ is shared. By SAS $\\triangle ADE \\sim \\triangle ACB$. $DE = {rat(k)}BC = {dec(de)}$."),
             ("$AD$-г $AC$-тэй, $AE$-г $AB$-тэй жишээрэй.", "Compare $AD$ with $AC$, and $AE$ with $AB$."), [f"Eq({S(Q(ad, b))}, {S(Q(ae, c))})", f"Eq({S(a)}*{S(k)}, {S(de)})", f"Ne({S(Q(ad, c))}, {S(Q(ae, b))})"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("D", "E", color="accent")], show="ABCDE", notes=[("A", "D", -1, ad), ("A", "E", 1, ae)]))


@C.kind("figure", 2, [(4, 5, 7), (3, 9, 9), (9, 16, 18)])
def _(p, q, a):
    b = p + q
    c = int(sqrt(p * b))
    assert c * c == p * b
    T = tri(c, b, a)
    T["D"] = on(T["A"], T["C"], Q(p, b))
    near(dist(T["B"], T["D"]), a * Q(c, b))
    g = int(sqrt(p * q))
    return P(f"Зурагт $\\angle ABD = \\angle C$, $AD = {p}$, $DC = {q}$. $AB$-ийн уртыг олоорой.", f"In the figure $\\angle ABD = \\angle C$, $AD = {p}$ and $DC = {q}$. Find the length of $AB$.",
             n(c), [(n(c * c), "no-root", ("Энэ нь $AB^2$. Квадрат язгуур аваагүй байна.", "That is $AB^2$. The square root was not taken.")), (n(b), "other-part", is_("AC")),
                    (n(g) if g * g == p * q else f"$\\sqrt{{{p*q}}}$", "part-whole", ("$DC$-г биш, бүтэн $AC$ талыг авна.", "Use the whole side $AC$, not $DC$."))],
             (f"$\\angle A$ нийтлэг, $\\angle ABD = \\angle C$ тул $\\triangle ABD \\sim \\triangle ACB$. ${F('AB', 'AC')} = {F('AD', 'AB')}$, $AB^2 = {p} \\cdot {b} = {c*c}$, $AB = {c}$.", f"$\\angle A$ is shared and $\\angle ABD = \\angle C$, so $\\triangle ABD \\sim \\triangle ACB$. ${F('AB', 'AC')} = {F('AD', 'AB')}$, $AB^2 = {p} \\cdot {b} = {c*c}$, $AB = {c}$."),
             ("$ABD$ ба $ACB$ гурвалжны нийтлэг өнцгийг олоорой.", "Find the angle shared by triangles $ABD$ and $ACB$."), [f"Eq({c}**2, {p}*({p}+{q}))"],
             fig=fig(T, [*sides("AB", "BC", "CA", "BD"), ang("B", "A", "D", arcs=1), ang("C", "A", "B", arcs=1)], show="ABCD", notes=[("A", "D", 1, p), ("D", "C", 1, q)]))


@C.kind("figure", 3, [(10, 15, 6), (12, 15, 4), (8, 12, 4)])
def _(b, a, cd):
    ce = Q(a * cd, b)
    h = sqrt(b * b - cd * cd)
    T = {"B": (0, 0), "C": (a, 0), "D": (a - cd, 0), "A": (a - cd, h)}
    T["E"] = on(T["C"], T["A"], ce / b)
    near(T["E"][0] * (T["A"][0] - T["C"][0]) + T["E"][1] * T["A"][1], 0)
    assert ce < b and cd < a
    return P(f"$AD$ ба $BE$ нь $ABC$ гурвалжны өндрүүд. $AC = {b}$, $BC = {a}$, $CD = {cd}$ бол $CE$-г олоорой.", f"$AD$ and $BE$ are altitudes of triangle $ABC$. $AC = {b}$, $BC = {a}$ and $CD = {cd}$. Find $CE$.",
             n(ce), [(n(Q(b * cd, a)), "mismatch", ("Гипотенузуудыг буруу хослуулжээ. $CD$ нь $AC$ гипотенузтай, $CE$ нь $BC$ гипотенузтай гурвалжны катет.", "The hypotenuses are paired wrongly. $CD$ belongs to the triangle with hypotenuse $AC$, and $CE$ to the one with hypotenuse $BC$.")),
                     (n(b - ce), "other-part", is_("AE")), (n(a - cd), "other-part", is_("BD")), (n(cd + a - b), "added")],
             (f"$ADC$ ба $BEC$ нь тэгш өнцөгт гурвалжнууд, $\\angle C$ нийтлэг. ӨӨ шинжээр $\\triangle ADC \\sim \\triangle BEC$. ${F('CE', 'CD')} = {F('BC', 'AC')}$, $CE = {cd} \\cdot {F(a, b)} = {rat(ce)}$.", f"Triangles $ADC$ and $BEC$ each have a right angle, and $\\angle C$ is shared. By AA $\\triangle ADC \\sim \\triangle BEC$. ${F('CE', 'CD')} = {F('BC', 'AC')}$, $CE = {cd} \\cdot {F(a, b)} = {rat(ce)}$."),
             ("$\\angle C$ нийтлэг байх хоёр тэгш өнцөгт гурвалжин хайгаарай.", "Look for two right triangles that share $\\angle C$."), [f"Eq({S(ce)}/{cd}, Rational({a},{b}))"],
             fig=fig(T, [*sides("AB", "BC", "CA", "AD", "BE"), ang("D", "A", "C", right=True), ang("E", "B", "C", right=True)], show="ABCDE"))


@C.kind("recall", 2, [(100, 40, 1), (96, 96, 0), (110, 50, 2)])
def _(a, b, i):
    x, y = rat(Q(180 - a, 2)), rat(Q(180 - b, 2))
    mn = [f"${a}^\\circ$ мохоо тул оройн өнцөг. Хоёр гурвалжны өнцгүүд хоёулаа ${a}^\\circ$, ${x}^\\circ$, ${x}^\\circ$ байна.",
          f"Эхнийх нь ${a}^\\circ$, ${x}^\\circ$, ${x}^\\circ$. Хоёр дахь нь ${b}^\\circ$, ${b}^\\circ$, ${180-2*b}^\\circ$ бол төстэй, ${b}^\\circ$, ${y}^\\circ$, ${y}^\\circ$ бол төстэй биш.",
          f"Эхнийх нь ${a}^\\circ$, ${x}^\\circ$, ${x}^\\circ$. Энд ${b}^\\circ$ өнцөг байхгүй."][i]
    en = [f"${a}^\\circ$ is obtuse, so it is the angle between the equal sides. Both triangles have the angles ${a}^\\circ$, ${x}^\\circ$, ${x}^\\circ$.",
          f"The first one has ${a}^\\circ$, ${x}^\\circ$, ${x}^\\circ$. The second may have ${b}^\\circ$, ${b}^\\circ$, ${180-2*b}^\\circ$, which is similar, or ${b}^\\circ$, ${y}^\\circ$, ${y}^\\circ$, which is not.",
          f"The first one has ${a}^\\circ$, ${x}^\\circ$, ${x}^\\circ$. There is no angle of ${b}^\\circ$ there."][i]
    base = S(Q(180 - a, 2))
    chk = [f"Eq({a}+2*{base}, 180)", f"Eq({base}, {b})", f"Ne({base}, {b})"][i]
    fb = ("Гурвалжин бүрийн гурван өнцгийг олоорой. Өгсөн өнцөг оройд ч, суурьт ч байж болох эсэхийг шалгаарай.", "Find all three angles of each triangle. Check whether the given angle can be at the top or at the base.")
    return P(f"Нэг адил хажуут гурвалжны нэг өнцөг ${a}^\\circ$, өөр нэг адил хажуут гурвалжны нэг өнцөг ${b}^\\circ$. Энэ хоёр гурвалжин төстэй байх уу? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.",
             f"One angle of an isosceles triangle is ${a}^\\circ$, and one angle of another isosceles triangle is ${b}^\\circ$. Are the triangles similar? Answer with always, sometimes or never.",
             WORDS[i], [(w, "wrong-word", fb) for j, w in enumerate(WORDS) if j != i] + [ONLY],
             (mn, en), ("Мохоо өнцөг суурьт байж чадах уу?", "Can an obtuse angle be at the base?"), [chk, f"Gt({a}, 90)"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Гурвалжны пропорционал хэрчим", "Parallel lines in a triangle"),
         ("Нэг талтай параллель шулуун нөгөө хоёр талыг ижил харьцаагаар хуваана.", "A line parallel to one side cuts the other two sides in the same ratio."),
         ("Параллель шулууны үүсгэсэн хэрчмүүдийг олох, параллель эсэхийг шалгах.", "Find segments cut by parallel lines, and test whether lines are parallel."),
         ("Хэсгийг хэсэгтэй, бүтнийг бүтэнтэй нь жишнэ.", "Compare part with part and whole with whole."))


@D.kind("figure", 1, [(2, 6, 9), (3, 4, 8), (3, 5, 8)])
def _(c, p, q):
    x = Q(p * c, q - p)
    AB = 2 * x + c
    assert x.q == 1
    T = cut(AB, p + q, 0.55 * float(AB + p + q), Q(p, p + q))
    return P("Зурагт $DE \\parallel BC$. $AB$-ийн уртыг олоорой.", "In the figure $DE \\parallel BC$. Find the length of $AB$.",
             n(AB), [(n(x), "halfway", ("Энэ нь $x$. $AB$-г олохын тулд хоёр хэсгийг нэмнэ.", "That is $x$. Add the two parts to get $AB$.")), (n(x + c), "other-part", is_("DB")), (n(p + q), "other-part", is_("AC")), (n(2 * x), "part-missed", ("$DB$ нь $x$-ээс урт.", "$DB$ is longer than $x$."))],
             (f"${F('x', f'x + {c}')} = {F(p, q)}$, ${q}x = {p}x + {p*c}$, $x = {x}$. $AB = {x} + {x+c} = {AB}$.", f"${F('x', f'x + {c}')} = {F(p, q)}$, ${q}x = {p}x + {p*c}$, $x = {x}$. $AB = {x} + {x+c} = {AB}$."),
             ("$\\frac{AD}{DB} = \\frac{AE}{EC}$ гэж бичээрэй.", "Write $\\frac{AD}{DB} = \\frac{AE}{EC}$."), [f"Eq(Rational({x},{x+c}), Rational({p},{q}))", f"Eq({x}+{x}+{c}, {AB})"],
             fig=fig(T, [seg("A", "D"), seg("D", "B"), seg("D", "E", arrows=1), seg("B", "C", arrows=1), seg("A", "E"), seg("E", "C")], show="ABCDE", notes=[("A", "D", -1, "x"), ("D", "B", -1, f"x + {c}"), ("A", "E", 1, p), ("E", "C", 1, q)]))


@D.kind("compare", 2, [(15, 6, 20, 5), (12, 8, 18, 9), (10, 4, 25, 13)])
def _(c, ad, b, ae):
    r = Q(b * ad, c)
    mv = abs(r - ae)
    end = "C" if r > ae else "A"
    T = tri(c, b, Q(9 * max(b, c), 10))
    T |= {"D": on(T["A"], T["B"], Q(ad, c)), "E": on(T["A"], T["C"], Q(ae, b))}
    return P(f"Зурагт $AB = {c}$, $AD = {ad}$, $AC = {b}$, $AE = {ae}$. $DE \\parallel BC$ болгохын тулд $E$ цэгийг $AC$ дагуу ${end}$ тийш хэдэн нэгж шилжүүлэх вэ?",
             f"In the figure $AB = {c}$, $AD = {ad}$, $AC = {b}$ and $AE = {ae}$. How many units must $E$ be moved along $AC$ towards ${end}$ to make $DE \\parallel BC$?",
             n(mv), [(n(r), "halfway", ("Энэ нь $AE$-ийн байх ёстой урт. Одоогийн уртаас хэр ялгаатайг олно.", "That is the length $AE$ should have. Find how far it is from the present one.")), (n(abs(ae - ad)), "added", ("$AD = AE$ байх шаардлагагүй. Тал тус бүрийн ижил хэсэг нь байна.", "$AD$ and $AE$ need not be equal. They must be the same fraction of their sides.")), (n(b - r), "other-part", ("Энэ нь $EC$-ийн байх ёстой урт.", "That is the length $EC$ should have.")), (n(ae), "halfway", ("Энэ нь $AE$-ийн одоогийн урт.", "That is the present length of $AE$."))],
             (f"$DE \\parallel BC$ бол ${F('AE', 'AC')} = {F('AD', 'AB')} = {rat(Q(ad, c))}$, $AE = {b} \\cdot {rat(Q(ad, c))} = {rat(r)}$. Одоо $AE = {ae}$ тул ${rat(mv)}$ нэгж шилжүүлнэ.", f"For $DE \\parallel BC$ we need ${F('AE', 'AC')} = {F('AD', 'AB')} = {rat(Q(ad, c))}$, so $AE = {b} \\cdot {rat(Q(ad, c))} = {rat(r)}$. Now $AE = {ae}$, so move it ${rat(mv)}$ units."),
             ("Параллель үед $AE$ ямар урттай байхыг олоорой.", "Find how long $AE$ would be if the lines were parallel."), [f"Eq(Rational({ad},{c}), {S(r)}/{b})", f"Eq(Abs({S(r)}-{ae}), {S(mv)})"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("D", "E", color="accent")], show="ABCDE", notes=[("A", "D", -1, ad), ("A", "E", 1, ae)]))


@D.kind("figure", 2, [(2, 3, 20), (3, 1, 24), (3, 4, 28)])
def _(p, q, a):
    t = Q(p, p + q)
    T = cut(0.8 * a, 0.7 * a, a, t)
    T["F"] = (float(t * a), 0)
    near(dist(T["E"], T["F"]), dist(T["D"], T["B"]))
    r = a - t * a
    return P(f"Зурагт $DE \\parallel BC$, $EF \\parallel AB$, $AD : DB = {p} : {q}$, $BC = {a}$. $FC$-ийн уртыг олоорой.", f"In the figure $DE \\parallel BC$, $EF \\parallel AB$, $AD : DB = {p} : {q}$ and $BC = {a}$. Find the length of $FC$.",
             n(r), [(n(t * a), "other-part", is_("BF")), (n(Q(a * min(p, q), max(p, q))), "part-whole", (f"$AD : DB$ нь хоёр хэсгийн харьцаа. $DB$ нь бүтэн $AB$-ийн ямар хэсэг болохыг олоорой.", "$AD : DB$ compares two parts. Find what fraction of the whole $AB$ is $DB$.")), (n(Q(a, 2)), "midpoint", ("$F$ нь $BC$-ийн дундаж цэг биш.", "$F$ is not the midpoint of $BC$."))],
             (f"$EF \\parallel AB$ тул ${F('FC', 'BC')} = {F('EC', 'AC')}$. $DE \\parallel BC$ тул ${F('EC', 'AC')} = {F('DB', 'AB')} = {F(q, p+q)}$. $FC = {a} \\cdot {F(q, p+q)} = {rat(r)}$.", f"$EF \\parallel AB$ gives ${F('FC', 'BC')} = {F('EC', 'AC')}$, and $DE \\parallel BC$ gives ${F('EC', 'AC')} = {F('DB', 'AB')} = {F(q, p+q)}$. $FC = {a} \\cdot {F(q, p+q)} = {rat(r)}$."),
             ("Харьцааг $AB$-ээс $AC$ руу, тэндээс $BC$ руу шилжүүлээрэй.", "Carry the ratio from $AB$ to $AC$, and from there to $BC$."), [f"Eq({a}*Rational({q},{p+q}), {S(r)})", f"Eq({S(t*a)}/{S(r)}, Rational({p},{q}))"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("D", "E", color="accent"), seg("E", "F", color="accent")], show="ABCDEF"))


@D.kind("figure", 3, [(4, 2), (9, 3), (9, 6)])
def _(f, g):
    ad = f + g
    AB = Q(ad * ad, f)
    assert AB.q == 1
    T = cut(AB, AB * Q(9, 10), AB, ad / AB)
    T["F"] = on(T["A"], T["B"], f / AB)
    near((T["E"][0] - T["F"][0]) * (T["C"][1] - T["D"][1]), (T["E"][1] - T["F"][1]) * (T["C"][0] - T["D"][0]))  # FE is parallel to DC
    r = AB - ad
    return P(f"Зурагт $DE \\parallel BC$, $FE \\parallel DC$, $AF = {f}$, $FD = {g}$. $DB$-ийн уртыг олоорой.", f"In the figure $DE \\parallel BC$, $FE \\parallel DC$, $AF = {f}$ and $FD = {g}$. Find the length of $DB$.",
             n(r), [(n(AB), "other-part", is_("AB")), (n(ad), "other-part", is_("AD")), (n(g), "midpoint", ("$D$ нь $FB$-ийн дундаж цэг биш.", "$D$ is not the midpoint of $FB$."))],
             (f"${F('AF', 'AD')} = {F('AE', 'AC')} = {F('AD', 'AB')}$. $AD = {ad}$ тул ${F(f, ad)} = {F(ad, 'AB')}$, $AB = {AB}$. $DB = {AB} - {ad} = {r}$.", f"${F('AF', 'AD')} = {F('AE', 'AC')} = {F('AD', 'AB')}$. $AD = {ad}$, so ${F(f, ad)} = {F(ad, 'AB')}$, $AB = {AB}$. $DB = {AB} - {ad} = {r}$."),
             ("$\\frac{AE}{AC}$ харьцааг хоёр өөр гурвалжнаас бичээрэй.", "Write the ratio $\\frac{AE}{AC}$ from two different triangles."), [f"Eq(Rational({f},{ad}), Rational({ad},{ad}+{r}))"],
             fig=fig(T, [seg("A", "F"), seg("F", "D"), seg("D", "B"), seg("B", "C", arrows=1), seg("C", "A"), seg("D", "E", arrows=1), seg("D", "C", arrows=2), seg("F", "E", arrows=2)], show="ABCDEF", notes=[("A", "F", -1, f), ("F", "D", -1, g)], height=240, h=6.5))


@D.kind("figure", 2, [(6, 16, 2, 3), (9, 21, 1, 3), (5, 20, 3, 2)])
def _(a, b, p, q):
    t = Q(p, p + q)
    x = a + (b - a) * t
    h = 0.55 * b
    T = {"D": (0, 0), "C": (b, 0), "A": (0.35 * (b - a), h), "B": (0.35 * (b - a) + a, h)}
    T |= {"E": on(T["A"], T["D"], t), "F": on(T["B"], T["C"], t)}
    near(dist(T["E"], T["F"]), x)
    return P(f"$ABCD$ трапецын суурь $AB = {a}$, $DC = {b}$. $EF \\parallel AB$, $AE : ED = {p} : {q}$ бол $EF$-ийн уртыг олоорой.", f"The bases of trapezoid $ABCD$ are $AB = {a}$ and $DC = {b}$. $EF \\parallel AB$ and $AE : ED = {p} : {q}$. Find the length of $EF$.",
             n(x), [(n(Q(a + b, 2)), "midpoint", ("Энэ нь трапецын дундаж шугам. $E$ нь дундаж цэг биш.", "That is the midsegment of the trapezoid. $E$ is not a midpoint.")), (n(a + (b - a) * (1 - t)), "inverted", ("Харьцааг эсрэг суурь талаас нь хэрэглэжээ.", "The ratio was used from the wrong base.")), (n((b - a) * t), "halfway", ("Энэ тоо $EF$ нь $AB$-ээс хэдээр урт болохыг заана.", "That is by how much $EF$ is longer than $AB$."))],
             (f"$A$-гаас $BC$-тэй параллель шулуун татвал $DC$ дээр ${b} - {a} = {b-a}$ хэрчим тасарна. $EF$ дээр ${F(p, p+q)} \\cdot {b-a} = {rat((b-a)*t)}$ хэрчим тасарна. $EF = {a} + {rat((b-a)*t)} = {rat(x)}$.", f"The line through $A$ parallel to $BC$ cuts off ${b} - {a} = {b-a}$ on $DC$. On $EF$ it cuts off ${F(p, p+q)} \\cdot {b-a} = {rat((b-a)*t)}$. $EF = {a} + {rat((b-a)*t)} = {rat(x)}$."),
             ("$A$-гаас $BC$-тэй параллель шулуун татаарай.", "Draw the line through $A$ parallel to $BC$."), [f"Eq({a} + Rational({p},{p+q})*({b}-{a}), {S(x)})"],
             fig=fig(T, [*sides("AB", "BC", "DC", "DA"), seg("E", "F", color="accent")], show="ABCDEF", notes=[("A", "B", 1, a), ("D", "C", -1, b)]))


@D.kind("modelling", 2, [(4, Q(12, 5)), (5, 3), (6, Q(21, 5))])
def _(k, h):
    t = Q(h) * Q(k + 1, 2)
    H_ = 0.42 * k
    pts, objs = {"O": (0, 0), "R": (k, 0), "T": (k, H_)}, []
    for i in range(1, k + 1):
        pts |= {f"u{i}": (i, 0), f"v{i}": (i, H_ * i / k)}
        objs.append(seg(f"u{i}", f"v{i}", color="accent"))
    step = Q(h) / k
    total = " + ".join(dec(step * i) for i in range(1, k + 1))
    return P(f"Зурагт саравчны налуу дээврийг ижил зайтай ${k}$ босоо багана тулжээ. Эхний багана дээврийн доод үзүүрээс мөн тийм зайд байна. Хамгийн өндөр багана ${dec(h)}$ м. Багануудын нийт урт хэдэн метр вэ?", f"In the figure the sloping roof of a shed rests on ${k}$ upright posts at equal distances. The first post is the same distance from the low end of the roof. The tallest post is ${dec(h)}$ m high. What is the total length of the posts, in metres?",
             d(t), [(d(Q(h) * k), "equal", ("Багана бүр хамгийн өндөртэй нь ижил урттай биш.", "The posts are not all as long as the tallest one.")), (d(Q(h) * k / 2), "equal", ("Баганын дундаж өндрийг хамгийн өндрийн хагас гэж авчээ. Хамгийн намхан баганын урт тэг биш.", "This takes the average post to be half the tallest one, but the shortest post is not zero metres long.")), (d(t - h), "part-missed", ("Хамгийн өндөр баганыг оруулаагүй байна.", "The tallest post was left out."))],
             (f"Төстэй гурвалжнуудаас баганын өндөр ижил хэмжээгээр өснө. Хамгийн намхан нь ${dec(h)} : {k} = {dec(step)}$ м. Нийт ${total} = {dec(t)}$ м.", f"By similar triangles the posts grow by equal steps. The shortest is ${dec(h)} : {k} = {dec(step)}$ m. In all ${total} = {dec(t)}$ m."),
             ("Хамгийн намхан багана хамгийн өндрийн ямар хэсэг вэ?", "What fraction of the tallest post is the shortest one?"), [f"Eq({' + '.join(f'{S(step)}*{i}' for i in range(1, k + 1))}, {S(t)})"],
             fig=fig(pts, [seg("O", "R"), seg("O", "T"), *objs], notes=[("R", "T", -1.3, dec(h))], height=170))


@D.kind("figure", 3, [(8, 6, 7), (10, 5, 9), (6, 9, 10)])
def _(c, b, a):
    bd = Q(a * c, b + c)
    T = tri(c, b, a)
    T["D"] = (float(bd), 0)
    T["E"] = on(T["B"], T["A"], a / bd)
    near(dist(T["A"], T["E"]), b)
    r = Q(c, b + c)
    return P(f"Зурагт $AD$ нь $\\angle BAC$-ийн биссектрис, $CE \\parallel DA$. $AB = {c}$, $AC = {b}$, $BC = {a}$ бол $BD$-ийн уртыг олоорой.",
             f"In the figure $AD$ is the bisector of $\\angle BAC$, and $CE \\parallel DA$. $AB = {c}$, $AC = {b}$ and $BC = {a}$. Find the length of $BD$.",
             n(bd), [(n(a - bd), "other-part", is_("DC")), (n(Q(a, 2)), "midpoint", ("Хоёр хажуу тал тэнцүү биш тул биссектрис $BC$ талыг хагаслахгүй.", "The two sides at $A$ are not equal, so the bisector does not cut $BC$ in half.")), (n(b), "halfway", ("Энэ нь $AE$-ийн урт.", "That is the length of $AE$."))],
             (f"$CE \\parallel DA$ тул $\\angle AEC = \\angle BAD$, $\\angle ACE = \\angle DAC$. $AD$ биссектрис тул эдгээр тэнцүү, $AE = AC = {b}$. ${F('BD', 'BC')} = {F('BA', 'BE')} = {F(c, f'{c} + {b}')} = {rat(r)}$, $BD = {a} \\cdot {rat(r)} = {rat(bd)}$.", f"$CE \\parallel DA$ gives $\\angle AEC = \\angle BAD$ and $\\angle ACE = \\angle DAC$. $AD$ is a bisector, so these are equal and $AE = AC = {b}$. ${F('BD', 'BC')} = {F('BA', 'BE')} = {F(c, f'{c} + {b}')} = {rat(r)}$, $BD = {a} \\cdot {rat(r)} = {rat(bd)}$."),
             ("$ACE$ гурвалжны $C$, $E$ дээрх өнцгийг жишиж $AE$-г эхэлж олоорой.", "Compare the angles at $C$ and $E$ in triangle $ACE$ to find $AE$ first."), [f"Eq({S(bd)}/({a}-{S(bd)}), Rational({c},{b}))"],
             fig=fig(T, [*sides("BC", "CA", "BA", "AE"), seg("D", "A", arrows=1), seg("C", "E", arrows=1), ang("A", "B", "D", arcs=2), ang("A", "D", "C", arcs=2)], show="ABCDE", height=240, h=6.5))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Дүрс доторх төстэй гурвалжин", "Similar triangles inside figures"),
          ("Параллелограмм, тэгш өнцөгт гурвалжин, өгүүлбэр дотроос төстэй хосыг олно.", "Find the similar pair inside a parallelogram, a right triangle or a story."),
          ("Бусад дүрсийн дотор үүссэн төстэй гурвалжнаар урт олох.", "Find lengths with similar triangles that appear inside other figures."),
          ("Тэнцүү хоёр өнцгийг нэрлээд харгалзах талуудаа бичнэ.", "Name two pairs of equal angles, then write the matching sides."))


@E_.kind("figure", 1, [(10, 1, 2), (12, 2, 3), (9, 3, 2)])
def _(c, p, q):
    x = Q(c * p, q)
    u = radians(65)
    T = {"A": (0, 0), "B": (c, 0), "D": (0.8 * c * cos(u), 0.8 * c * sin(u))}
    T["C"] = (c + T["D"][0], T["D"][1])
    T["E"] = on(T["B"], T["C"], Q(p, p + q))
    T["F"] = cross(T["D"], T["E"], T["A"], T["B"])
    near(T["F"][0] - c, x)
    return P(f"$ABCD$ параллелограммын $BC$ тал дээр $BE : EC = {p} : {q}$ байх $E$ цэг авчээ. $DE$ ба $AB$ шулуун $F$ цэгт огтлолцоно. $AB = {c}$ бол $BF$-ийг олоорой.",
             f"In parallelogram $ABCD$, the point $E$ on side $BC$ has $BE : EC = {p} : {q}$. The lines $DE$ and $AB$ meet at $F$. $AB = {c}$. Find $BF$.",
             n(x), [(n(Q(c * q, p)), "inverted"), (n(c + x), "other-part", is_("AF")), (n(Q(c * p, p + q)), "part-whole", ("$BE$-г $EC$-тэй жишнэ, бүтэн $BC$-тэй биш.", "Compare $BE$ with $EC$, not with the whole of $BC$."))],
             (f"$BF \\parallel DC$ тул $\\triangle FBE \\sim \\triangle DCE$. ${F('BF', 'CD')} = {F('BE', 'EC')} = {F(p, q)}$, $CD = AB = {c}$. $BF = {rat(x)}$.", f"$BF \\parallel DC$, so $\\triangle FBE \\sim \\triangle DCE$. ${F('BF', 'CD')} = {F('BE', 'EC')} = {F(p, q)}$ and $CD = AB = {c}$. $BF = {rat(x)}$."),
             ("$E$ оройтой хоёр гурвалжныг жишээрэй.", "Compare the two triangles with vertex $E$."), [f"Eq({S(x)}/{c}, Rational({p},{q}))"],
             fig=fig(T, [*sides("AB", "BC", "CD", "DA", "BF"), seg("D", "F", color="accent")], show="ABCDEF"))


@E_.kind("figure", 2, [(5, 5, 18, 11), (4, 8, 20, 12), (6, 3, 25, 20)])
def _(be, ec, bd, ab):
    ad = be + ec
    x = Q(bd * be, be + ad)
    cosA = (ab * ab + ad * ad - bd * bd) / (2 * ab * ad)
    T = {"A": (0, 0), "B": (ab, 0), "D": (ad * cosA, ad * sqrt(1 - cosA * cosA))}
    near(dist(T["B"], T["D"]), bd)
    T["C"] = (ab + T["D"][0], T["D"][1])
    T["E"] = on(T["B"], T["C"], Q(be, ad))
    T["F"] = cross(T["A"], T["E"], T["B"], T["D"])
    near(dist(T["B"], T["F"]), x)
    return P(f"$ABCD$ параллелограммын $BC$ тал дээрх $E$ цэгийн хувьд $BE = {be}$, $EC = {ec}$. $AE$ хэрчим $BD$ диагоналийг $F$ цэгт огтолно. $BD = {bd}$ бол $BF$-ийг олоорой.",
             f"In parallelogram $ABCD$, the point $E$ on side $BC$ has $BE = {be}$ and $EC = {ec}$. Segment $AE$ meets the diagonal $BD$ at $F$. $BD = {bd}$. Find $BF$.",
             n(x), [(n(bd - x), "other-part", is_("FD")), (n(Q(bd * be, ad)), "part-whole", ("$BE : AD$ нь $BF : FD$-тэй тэнцүү, $BF : BD$-тэй биш.", "$BE : AD$ equals $BF : FD$, not $BF : BD$.")), (n(Q(bd, 2)), "midpoint", ("$F$ нь диагоналийн дундаж цэг биш.", "$F$ is not the midpoint of the diagonal.")), (n(Q(bd, 4)), "guess", ("$BE$-г $AD$-тэй жишээрэй.", "Compare $BE$ with $AD$."))],
             (f"$BE \\parallel AD$ тул $\\triangle BEF \\sim \\triangle DAF$. $AD = BC = {ad}$, ${F('BF', 'FD')} = {F(be, ad)} = {rat(Q(be, ad))}$. $BF = {bd} \\cdot {rat(Q(be, be+ad))} = {rat(x)}$.", f"$BE \\parallel AD$, so $\\triangle BEF \\sim \\triangle DAF$. $AD = BC = {ad}$ and ${F('BF', 'FD')} = {F(be, ad)} = {rat(Q(be, ad))}$. $BF = {bd} \\cdot {rat(Q(be, be+ad))} = {rat(x)}$."),
             ("$F$ оройтой, суурь нь $BE$ ба $AD$ байх хоёр гурвалжныг жишээрэй.", "Compare the two triangles with vertex $F$ and bases $BE$ and $AD$."), [f"Eq({S(x)}/({bd}-{S(x)}), Rational({be},{be}+{ec}))"],
             fig=fig(T, [*sides("AB", "BC", "CD", "DA", "BD"), seg("A", "E", color="accent")], show="ABCDEF"))


@E_.kind("modelling", 3, [(3, 6), (4, 12), (10, 15)])
def _(a, b):
    h = Q(a * b, a + b)
    w = 1.6 * b
    T = {"A": (0, 0), "B": (w, 0), "C": (0, a), "D": (w, b)}
    T["E"] = cross(T["A"], T["D"], T["B"], T["C"])
    T["H"] = (T["E"][0], 0)
    near(T["E"][1], h)
    return P(f"Тэгш газарт ${a}$ м ба ${b}$ м өндөр хоёр шон босоо зогсоно. Шон бүрийн оройгоос нөгөө шонгийн ёроол руу утас татжээ. Хоёр утас огтлолцох цэг газраас хэдэн метр өндөрт байх вэ?",
             f"Two upright poles, ${a}$ m and ${b}$ m tall, stand on level ground. A wire runs from the top of each pole to the foot of the other. How many metres above the ground do the wires cross?",
             n(h), [(n(Q(a + b, 2)), "average", ("Огтлолцлын цэг намхан шонгоос доогуур байна. Өндрийн дундаж хамаарахгүй.", "The crossing point is lower than the short pole. The average height does not help.")), (n(Q(a, 2)), "average", ("Намхан шонгийн хагас биш. Хоёр шонгийн өндөр хоёулаа нөлөөлнө.", "It is not half the short pole. Both heights matter.")), (n(b - a), "added", ("Өндрийн ялгавар хариу биш. Төстэй гурвалжны харьцаа бичээрэй.", "The difference of the heights is not the answer. Write ratios from similar triangles.")), (n(Q(b, 2)), "average", ("Өндөр шонгийн хагас биш. Хоёр шонгийн өндөр хоёулаа нөлөөлнө.", "It is not half the tall pole. Both heights matter."))],
             (f"Өндөр $EH = h$ гэе. $\\triangle AHE \\sim \\triangle ABD$, $\\triangle BHE \\sim \\triangle BAC$ тул ${F('h', b)} = {F('AH', 'AB')}$, ${F('h', a)} = {F('HB', 'AB')}$. Нэмбэл ${F('h', a)} + {F('h', b)} = 1$, $h = {F(f'{a} \\cdot {b}', f'{a} + {b}')} = {rat(h)}$ м.",
              f"Let the height be $EH = h$. $\\triangle AHE \\sim \\triangle ABD$ and $\\triangle BHE \\sim \\triangle BAC$, so ${F('h', b)} = {F('AH', 'AB')}$ and ${F('h', a)} = {F('HB', 'AB')}$. Adding gives ${F('h', a)} + {F('h', b)} = 1$, $h = {F(f'{a} \\cdot {b}', f'{a} + {b}')} = {rat(h)}$ m."),
             ("Шонгуудын хоорондох зайг мэдэх шаардлагагүй. Түүнийг үсгээр тэмдэглээрэй.", "You do not need the distance between the poles. Call it by a letter."), [f"Eq({S(h)}/{a} + {S(h)}/{b}, 1)"],
             fig=fig(T, [seg("A", "B"), seg("A", "C"), seg("B", "D"), seg("A", "D", color="accent"), seg("B", "C", color="accent"), seg("E", "H", dashed=True)], show="ABCDEH", notes=[("A", "C", 1.2, a), ("B", "D", -1.2, b)]))


@E_.kind("figure", 2, [(6, 4), (4, 2), (6, 3)])
def _(s, p):
    y = Q(s * s, p)
    T = {"C": (0, 0), "D": (0, s), "B": (0, s + p), "E": (s, s), "F": (s, 0), "A": (float(s + y), 0)}
    near(dist(T["A"], T["E"]) + dist(T["E"], T["B"]), dist(T["A"], T["B"]))
    return P(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$. Зурагт $CDEF$ квадратын тал ${s}$, $BD = {p}$. $AC$ катетын уртыг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$. In the figure $CDEF$ is a square with side ${s}$, and $BD = {p}$. Find the length of the leg $AC$.",
             n(s + y), [(n(y), "other-part", ("Энэ нь $AF$-ийн урт. $FC$-г нэмээрэй.", "That is the length of $AF$. Add $FC$.")), (n(s + p), "other-part", is_("BC")), (n(2 * s + p), "added", ("Талуудыг нэмж олохгүй. Квадратын хажуугийн хоёр жижиг гурвалжин төстэй.", "The sides are not found by adding. The two small triangles beside the square are similar."))],
             (f"$AFE$ ба $EDB$ тэгш өнцөгт гурвалжны талууд параллель тул төстэй: ${F('AF', 'ED')} = {F('FE', 'DB')}$, $AF = {F(f'{s} \\cdot {s}', p)} = {rat(y)}$. $AC = {rat(y)} + {s} = {rat(s+y)}$.", f"The sides of right triangles $AFE$ and $EDB$ are parallel, so they are similar: ${F('AF', 'ED')} = {F('FE', 'DB')}$, $AF = {F(f'{s} \\cdot {s}', p)} = {rat(y)}$. $AC = {rat(y)} + {s} = {rat(s+y)}$."),
             ("$AFE$ ба $EDB$ гурвалжныг жишээрэй.", "Compare triangles $AFE$ and $EDB$."), [f"Eq({S(y)}/{s}, Rational({s},{p}))", f"Eq({S(y)}+{s}, {S(s+y)})"],
             fig=fig(T, [polygon("C", "D", "E", "F", fill=True, color="blue"), *sides("AB", "BC", "CA", "DE", "EF"), ang("C", "D", "F", right=True)], show="ABCDEF", notes=[("D", "B", 1, p), ("C", "D", 1, s)]))


@E_.kind("figure", 3, [(9, 3), (8, 2), (16, 4)])
def _(a, p):
    x = Q(p * (a - p), a)
    T = tri(a, a, a)
    T |= {"D": (p, 0), "E": on(T["C"], T["A"], x / a)}
    u = (T["A"][0] - p, T["A"][1])
    v = (T["E"][0] - p, T["E"][1])
    near((u[0] * v[0] + u[1] * v[1]) / (hypot(*u) * hypot(*v)), 0.5)
    return P(f"Зурагт $ABC$ адил талт гурвалжны тал ${a}$, $\\angle ADE = 60^\\circ$, $BD = {p}$. $CE$-ийн уртыг олоорой.", f"In the figure $ABC$ is an equilateral triangle with side ${a}$, $\\angle ADE = 60^\\circ$ and $BD = {p}$. Find the length of $CE$.",
             n(x), [(n(p), "congruent", ("$ABD$ ба $DCE$ гурвалжин төстэй, гэхдээ тэнцүү биш.", "Triangles $ABD$ and $DCE$ are similar but not congruent.")), (n(a - x), "other-part", is_("AE")), (n(Q(a * p, a - p)), "inverted", ("Харьцааг урвуугаар нь авчээ. $BD$ нь $CE$-д, $AB$ нь $DC$-д харгалзана.", "The ratio is upside down. $BD$ matches $CE$, and $AB$ matches $DC$."))],
             (f"$\\angle BAD = 120^\\circ - \\angle ADB = \\angle CDE$, $\\angle B = \\angle C = 60^\\circ$. ӨӨ шинжээр $\\triangle ABD \\sim \\triangle DCE$. ${F('CE', 'BD')} = {F('DC', 'AB')}$, $CE = {F(f'{p} \\cdot {a-p}', a)} = {rat(x)}$.", f"$\\angle BAD = 120^\\circ - \\angle ADB = \\angle CDE$ and $\\angle B = \\angle C = 60^\\circ$. By AA $\\triangle ABD \\sim \\triangle DCE$. ${F('CE', 'BD')} = {F('DC', 'AB')}$, $CE = {F(f'{p} \\cdot {a-p}', a)} = {rat(x)}$."),
             ("$\\angle BAD$ ба $\\angle CDE$ өнцгийг жишээрэй.", "Compare $\\angle BAD$ with $\\angle CDE$."), [f"Eq({S(x)}/{p}, Rational({a}-{p},{a}))"],
             fig=fig(T, [*sides("AB", "BC", "CA", "AD"), seg("D", "E", color="accent"), ang("D", "A", "E", "60°")], show="ABCDE", notes=[("B", "D", -1, p)], height=230, h=6))


@E_.kind("figure", 2, [(8, 6, 10, 12), (12, 5, 13, 10), (4, 3, 5, 9)])
def _(ae, de, ad, bc):
    k = Q(bc, de)
    ab, ac = ad * k, ae * k
    x = ac - ad
    assert ae * ae + de * de == ad * ad and x > 0 and ab > ae
    T = {"C": (0, 0), "A": (float(ac), 0), "B": (0, bc), "D": (float(x), 0)}
    T["E"] = on(T["A"], T["B"], ae / ab)
    near(dist(T["D"], T["E"]), de)
    return P(f"Зурагт $\\angle C = 90^\\circ$, $DE \\perp AB$, $AE = {ae}$, $DE = {de}$, $AD = {ad}$, $BC = {bc}$. $DC$-ийн уртыг олоорой.", f"In the figure $\\angle C = 90^\\circ$, $DE \\perp AB$, $AE = {ae}$, $DE = {de}$, $AD = {ad}$ and $BC = {bc}$. Find the length of $DC$.",
             n(x), [(n(ac), "other-part", ("Энэ нь $AC$-ийн урт. $AD$-г хасаарай.", "That is the length of $AC$. Subtract $AD$.")), (n(ab - ad), "mismatch", ("$AD$ нь жижиг гурвалжны гипотенуз тул $AC$-д биш, $AB$-д харгалзана.", "$AD$ is the hypotenuse of the small triangle, so it matches $AB$, not $AC$.")), (n(ab - ae), "other-part", ("Энэ нь $EB$-ийн урт.", "That is the length of $EB$."))],
             (f"$\\angle A$ нийтлэг, $\\angle AED = \\angle C = 90^\\circ$ тул $\\triangle AED \\sim \\triangle ACB$. ${F('AC', 'AE')} = {F('BC', 'DE')} = {rat(k)}$, $AC = {rat(ac)}$, $DC = {rat(ac)} - {ad} = {rat(x)}$.", f"$\\angle A$ is shared and $\\angle AED = \\angle C = 90^\\circ$, so $\\triangle AED \\sim \\triangle ACB$. ${F('AC', 'AE')} = {F('BC', 'DE')} = {rat(k)}$, $AC = {rat(ac)}$, $DC = {rat(ac)} - {ad} = {rat(x)}$."),
             ("$AC$ нь жижиг гурвалжны аль талд харгалзахыг олоорой.", "Find the side of the small triangle that matches $AC$."), [f"Eq({ae}*Rational({bc},{de}) - {ad}, {S(x)})"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("D", "E", color="accent"), ang("C", "A", "B", right=True), ang("E", "A", "D", right=True)], show="ABCDE"))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Төстэй дүрсийн периметр ба талбай", "Perimeters and areas of similar figures"),
          ("Талууд $k$ дахин өөрчлөгдвөл периметр $k$, талбай $k^2$ дахин өөрчлөгдөнө.", "When sides are multiplied by $k$, the perimeter is multiplied by $k$ and the area by $k^2$."),
          ("Талбай ба уртын харьцааг хоёр тийш нь хэрэглэх.", "Use the link between ratios of areas and ratios of lengths, both ways."),
          ("Уртаас талбай руу квадрат зэрэгт дэвшүүлж, талбайгаас урт руу язгуур авна.", "Square to go from lengths to areas, take the root to go from areas to lengths."))


@F_.kind("direct", 1, [(24, 36, 40), (30, 20, 63), (40, 16, 75)])
def _(p, q, s):
    k = Q(q, p)
    r = s * k * k
    return P(f"Төстэй хоёр гурвалжны периметр ${p}$ ба ${q}$. Эхний гурвалжны талбай ${s}$. Хоёр дахь гурвалжны талбайг олоорой.", f"Two similar triangles have perimeters ${p}$ and ${q}$. The area of the first is ${s}$. Find the area of the second.",
             n(r), [(n(s * k), "area-once"), (n(s / k / k), "inverted", ("Харьцааг урвуугаар нь авчээ. Аль гурвалжин том болохыг эхэлж хараарай.", "The ratio was used upside down. See first which triangle is larger.")), (n(s + q - p), "added", ("Периметрийн ялгаврыг талбайд нэмж болохгүй.", "The difference of the perimeters cannot be added to an area."))],
             (f"$k = {F(q, p)} = {rat(k)}$. Талбай $k^2$ дахин өөрчлөгдөнө: ${s} \\cdot \\left({rat(k)}\\right)^2 = {rat(r)}$.", f"$k = {F(q, p)} = {rat(k)}$. The area is multiplied by $k^2$: ${s} \\cdot \\left({rat(k)}\\right)^2 = {rat(r)}$."),
             ("Периметрийн харьцаа нь талуудын харьцаатай ижил.", "The ratio of the perimeters is the ratio of the sides."), [f"Eq({s}*Rational({q},{p})**2, {S(r)})"])


@F_.kind("reverse", 2, [(4, 5, 15), (1, 8, 12), (9, 16, 20)])
def _(p, q, c):
    r = int(sqrt(p)), int(sqrt(p + q))
    assert r[0] ** 2 == p and r[1] ** 2 == p + q
    x = Q(c * r[0], r[1])
    T = cut(c, 0.9 * c, 1.1 * c, Q(*r))
    return P(f"Зурагт $DE \\parallel BC$, $AB = {c}$. $ADE$ гурвалжин ба $DBCE$ трапецын талбайн харьцаа ${p} : {q}$. $AD$-ийн уртыг олоорой.", f"In the figure $DE \\parallel BC$ and $AB = {c}$. The areas of triangle $ADE$ and trapezoid $DBCE$ are in the ratio ${p} : {q}$. Find the length of $AD$.",
             n(x), [(n(c - x), "other-part", is_("DB")), (n(Q(c * p, p + q)), "area-for-length"), (n(Q(c * p, q)), "part-whole", ("Трапец нь гурвалжинтай төстэй биш. Бүтэн гурвалжны талбайг авна.", "The trapezoid is not similar to the triangle. Use the area of the whole triangle."))],
             (f"$S_{{ADE}} : S_{{ABC}} = {p} : ({p} + {q}) = {p} : {p+q}$. ${F('AD', 'AB')} = {F(*r)}$, $AD = {c} \\cdot {F(*r)} = {rat(x)}$.", f"$S_{{ADE}} : S_{{ABC}} = {p} : ({p} + {q}) = {p} : {p+q}$. ${F('AD', 'AB')} = {F(*r)}$, $AD = {c} \\cdot {F(*r)} = {rat(x)}$."),
             ("$ABC$ гурвалжны талбай хэдэн хэсэг болох вэ?", "How many parts is the area of triangle $ABC$?"), [f"Eq(({S(x)}/{c})**2, Rational({p},{p+q}))"],
             fig=fig(T, [polygon("D", "B", "C", "E", fill=True, color="blue"), *sides("AB", "BC", "CA", "DE")], show="ABCDE"))


@F_.kind("figure", 2, [(3, 3, 35), (4, 3, 20), (5, 2, 6)])
def _(k, j, s):
    o = 2 * j - 1
    t = Q(s, o)
    whole = k * k * t
    T = tri(8, 7.4, 9)
    lines = []
    for i in range(1, k):
        T |= {f"u{i}": on(T["A"], T["B"], Q(i, k)), f"v{i}": on(T["A"], T["C"], Q(i, k))}
        lines.append(seg(f"u{i}", f"v{i}"))
    U = {i: (f"u{i}", f"v{i}") for i in range(1, k)} | {k: ("B", "C")}
    strip = polygon(U[j - 1][0], U[j][0], U[j][1], U[j - 1][1], fill=True, color="blue")
    lst = ",\\ ".join("t" if i == 1 else f"{i*i}t" for i in range(1, k + 1))
    diff = f"{j*j}t - {'' if j == 2 else (j-1)**2}t = {o}t = {s}"
    return P(f"$ABC$ гурвалжны $AB$ талыг ${k}$ тэнцүү хэсэгт хувааж, хуваалтын цэгүүдээр $BC$-тэй параллель шулуун татжээ. Зурагт будсан зурвасын талбай ${s}$ бол $ABC$ гурвалжны талбайг олоорой.",
             f"Side $AB$ of triangle $ABC$ is divided into ${k}$ equal parts, and lines parallel to $BC$ are drawn through the division points. In the figure the shaded strip has area ${s}$. Find the area of triangle $ABC$.",
             n(whole), [(n(k * s), "equal", ("Зурвасуудын өргөн ижил ч талбай нь ижил биш.", "The strips are equally wide, but their areas are not equal.")), (n(Q(s * k * k, j * j)), "part-whole", ("Будсан хэсэг бүтэн гурвалжин биш, зурвас. Дээд талын гурвалжныг хасаж тооцно.", "The shaded part is a strip, not a whole triangle. The triangle above it has to be taken off.")), (n(t), "halfway", ("Энэ нь хамгийн дээд жижиг гурвалжны талбай.", "That is the area of the smallest triangle at the top."))],
             (f"Хамгийн дээд гурвалжны талбайг $t$ гэе. $A$ оройтой гурвалжнуудын талбай ${lst}$. Будсан зурвас ${diff}$, $t = {rat(t)}$. $ABC$ гурвалжны талбай ${k*k}t = {rat(whole)}$.", f"Call the area of the top triangle $t$. The triangles with vertex $A$ have areas ${lst}$. The shaded strip is ${diff}$, so $t = {rat(t)}$. The area of triangle $ABC$ is ${k*k}t = {rat(whole)}$."),
             ("$A$ оройтой гурвалжнуудын талбайн харьцааг бичээрэй.", "Write the ratio of the areas of the triangles with vertex $A$."), [f"Eq({S(whole)}*(Rational({j},{k})**2 - Rational({j-1},{k})**2), {s})"],
             fig=fig(T, [strip, *sides("AB", "BC", "CA"), *lines], show="ABC"))


@F_.kind("modelling", 2, [(40000, 6000, Q(3, 2)), (36000, 9000, Q(4, 3)), (50000, 8000, Q(6, 5))])
def _(a, b, k):
    r = a * k * k + b * k
    return P(f"Жижиг хивсэнд {money(a)}-ийн эсгий, захыг нь эмжихэд {money(b)}-ийн тууз орно. Түүнтэй төстэй, талууд нь ${rat(k)}$ дахин урт хивсийг ижил эсгий, ижил туузаар хийнэ. Эсгий, туузанд нийт хэдэн төгрөг орох вэ?",
             f"A small rug takes {money(a)} of felt and {money(b)} of ribbon around its edge. A similar rug with sides ${rat(k)}$ times as long is made from the same felt and ribbon. How much do the felt and the ribbon cost together, in tugriks?",
             f"${big(r)}$", [(f"${big((a + b) * k)}$", "area-once", ("Эсгийн хэмжээ талбайгаас хамаарна. Түүний үнийг $k^2$-аар үржүүлнэ.", "The amount of felt depends on the area. Multiply its cost by $k^2$.")), (f"${big((a + b) * k * k)}$", "area-twice", ("Туузны урт нь периметр. Түүний үнийг $k$-аар ганц удаа үржүүлнэ.", "The length of the ribbon is a perimeter. Multiply its cost by $k$ only once.")), (f"${big(a * k + b * k * k)}$", "swapped", ("Талбай ба периметрийн коэффициентийг сольжээ.", "The factors for the area and the perimeter are swapped."))],
             (f"Эсгий талбайгаар: ${big(a)} \\cdot \\left({rat(k)}\\right)^2 = {big(a*k*k)}$. Тууз периметрээр: ${big(b)} \\cdot {rat(k)} = {big(b*k)}$. Нийт {money(r)}.", f"Felt goes with the area: ${big(a)} \\cdot \\left({rat(k)}\\right)^2 = {big(a*k*k)}$. Ribbon goes with the perimeter: ${big(b)} \\cdot {rat(k)} = {big(b*k)}$. In all {money(r)}."),
             ("Аль нь талбайгаас, аль нь периметрээс хамаарах вэ?", "What depends on the area, and what on the perimeter?"), [f"Eq({a}*{S(k)}**2 + {b}*{S(k)}, {r})"])


@F_.kind("figure", 3, [(6, 9, 25), (4, 10, 42), (9, 12, 28)])
def _(a, b, s):
    r = Q(s * a * a, b * b - a * a)
    T = {"D": (0, 0), "C": (b, 0), "P": (0.42 * b, 0.9 * b)}
    T |= {"A": on(T["P"], T["D"], Q(a, b)), "B": on(T["P"], T["C"], Q(a, b))}
    near(dist(T["A"], T["B"]), a)
    e = rat(Q(a * a, b * b))
    return P(f"$ABCD$ трапецын суурь $AB = {a}$, $DC = {b}$, талбай ${s}$. Хажуу талуудыг үргэлжлүүлэхэд $P$ цэгт огтлолцоно. $PAB$ гурвалжны талбайг олоорой.", f"Trapezoid $ABCD$ has bases $AB = {a}$ and $DC = {b}$ and area ${s}$. Its legs, extended, meet at $P$. Find the area of triangle $PAB$.",
             n(r), [(n(r + s), "halfway", ("Энэ нь $PDC$ гурвалжны талбай.", "That is the area of triangle $PDC$.")), (n(Q(s * a * a, b * b)), "part-whole", ("Трапецыг $PDC$ гурвалжин гэж авчээ. Трапец нь хоёр гурвалжны талбайн ялгавар.", "The trapezoid was taken for triangle $PDC$. The trapezoid is the difference of the two triangles.")), (n(Q(s * a, b - a)), "area-once")],
             (f"$\\triangle PAB \\sim \\triangle PDC$, талбайн харьцаа ${F(f'{a}^2', f'{b}^2')} = {e}$. $PAB$-ийн талбай $x$ бол ${F('x', f'x + {s}')} = {e}$, $x = {rat(r)}$.", f"$\\triangle PAB \\sim \\triangle PDC$ and the ratio of their areas is ${F(f'{a}^2', f'{b}^2')} = {e}$. With $x$ the area of $PAB$, ${F('x', f'x + {s}')} = {e}$, $x = {rat(r)}$."),
             ("$PDC$ гурвалжны талбай нь $PAB$ ба трапецын талбайн нийлбэр.", "The area of $PDC$ is the area of $PAB$ plus the trapezoid."), [f"Eq({S(r)}/({S(r)}+{s}), Rational({a},{b})**2)"],
             fig=fig(T, [polygon("A", "B", "C", "D", fill=True, color="blue"), *sides("AB", "BC", "DC", "AD"), seg("P", "A", dashed=True), seg("P", "B", dashed=True)], show="ABCDP", height=240, h=6.5))


@F_.kind("figure", 3, [(1, 4, 80), (2, 5, 100), (1, 5, 75)])
def _(p, q, s):
    k = Q(p, q)
    one = s * k * k
    r = s - 3 * one
    T = tri(8, 7.2, 9)
    for i, (x, y) in enumerate(("AB", "BC", "CA")):
        T |= {f"u{i}": on(T[x], T[y], k), f"v{i}": on(T[y], T[x], k)}
    return P(f"$ABC$ гурвалжны талбай ${s}$. Орой бүрээс нь эсрэг талтай нь параллель шулуунаар жижиг гурвалжин таслав. Таслагдсан гурвалжин бүрийн тал нь $ABC$-ийн харгалзах талын ${rat(k)}$ хэсэг. Үлдсэн зургаан өнцөгтийн талбайг олоорой.",
             f"The area of triangle $ABC$ is ${s}$. A small triangle is cut off at each vertex by a line parallel to the opposite side. The sides of each small triangle are ${rat(k)}$ of the matching sides of $ABC$. Find the area of the hexagon that is left.",
             n(r), [(n(s - one), "part-missed", ("Гурвалжин гурван оройд таслагдсан. Нэгийг нь л хасжээ.", "Triangles are cut off at three vertices. Only one was subtracted.")), (n(3 * one), "halfway", ("Энэ нь таслагдсан гурван гурвалжны талбай.", "That is the area of the three pieces cut off.")), (n(s * (1 - k)), "area-once", ("Талбайн харьцаанд коэффициентийн квадратыг авч, гурван хэсгийг бүгдийг нь хасна.", "The ratio of areas needs the square of the factor, and all three pieces have to be taken off."))],
             (f"Таслагдсан нэг гурвалжны талбай ${s} \\cdot \\left({rat(k)}\\right)^2 = {rat(one)}$. Үлдсэн нь ${s} - 3 \\cdot {rat(one)} = {rat(r)}$.", f"One piece has area ${s} \\cdot \\left({rat(k)}\\right)^2 = {rat(one)}$. What is left is ${s} - 3 \\cdot {rat(one)} = {rat(r)}$."),
             ("Нэг жижиг гурвалжны талбайг эхэлж олоорой.", "Find the area of one small triangle first."), [f"Eq({s} - 3*{s}*{S(k)}**2, {S(r)})"],
             fig=fig(T, [polygon("u0", "v0", "u1", "v1", "u2", "v2", fill=True, color="blue"), *sides("AB", "BC", "CA"), seg("u0", "v2"), seg("v0", "u1"), seg("v1", "u2")], show="ABC"))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Гомотет ба шууд бус хэмжилт", "Dilations and indirect measurement"),
         ("Гомотетод зайг төвөөс нь хэмжинэ. Хүрч чадахгүй уртыг төстэй гурвалжнаар олно.", "In a dilation, distances are measured from the centre. Lengths out of reach come from similar triangles."),
         ("Гомотетын коэффициентийг хэрэглэх, өндөр ба зайг шууд бусаар хэмжих.", "Use the scale factor of a dilation, and measure heights and distances indirectly."),
         ("Бүдүүвч зураг зурж, төстэй хоёр гурвалжныг олоод пропорц бичнэ.", "Draw a sketch, find the two similar triangles and write a proportion."))


@G.kind("figure", 1, [(4, 6, 1, 6), (10, 4, -1, 15), (6, 3, 1, 8)])
def _(oa, aa, sgn, bc):
    o1 = oa + sgn * aa
    k = Q(o1, oa)
    x = bc * k
    pol = lambda r, t: (r * cos(radians(t)), r * sin(radians(t)))
    T = {"O": (0, 0), "A": pol(oa, 48), "B": pol(0.9 * oa, -8)}
    e = pol(bc, 22)
    T["C"] = (T["B"][0] + e[0], T["B"][1] + e[1])
    for i in "ABC":
        T[i + "1"] = (T[i][0] * float(k), T[i][1] * float(k))
    near(dist(T["B1"], T["C1"]), x), near(dist(T["A"], T["A1"]), aa)
    f = fig(T, [*[seg("O", i + ("1" if k > 1 else ""), dashed=True) for i in "ABC"], *sides("AB", "BC", "CA"), *[seg(a + "1", b + "1", color="accent") for a, b in ("AB", "BC", "CA")]],
            show=["O", "A", "B", "C", "A1", "B1", "C1"], height=240, h=6.5)
    for p in f["geo"]["points"]:
        if p["id"] in ("A1", "B1", "C1"):
            p["label"] = p["id"][0] + "′"
    sm = "+" if sgn > 0 else "-"
    frac = F("OA'", "OA")
    return P(f"Зурагт $O$ төвтэй гомотет $ABC$ гурвалжныг $A'B'C'$ гурвалжинд буулгажээ. $OA = {oa}$, $AA' = {aa}$, $BC = {bc}$. $B'C'$-ийн уртыг олоорой.", f"In the figure a dilation with centre $O$ takes triangle $ABC$ to triangle $A'B'C'$. $OA = {oa}$, $AA' = {aa}$ and $BC = {bc}$. Find the length of $B'C'$.",
             n(x), [(n(Q(bc * aa, oa)), "part-whole", ("Коэффициент нь $OA' : OA$ харьцаа. $AA' : OA$ биш.", "The factor compares $OA'$ with $OA$, not $AA'$ with $OA$.")), (n(Q(bc) / k), "inverted"), (n(bc + sgn * aa), "added")],
             (f"$OA' = {oa} {sm} {aa} = {o1}$, $k = {frac} = {F(o1, oa)} = {rat(k)}$. $B'C' = {bc} \\cdot {rat(k)} = {rat(x)}$.",) * 2,
             ("Зургаас $OA'$ ямар урттайг олоорой.", "Use the figure to find $OA'$."), [f"Eq({bc}*Rational({oa}+({sgn*aa}),{oa}), {S(x)})"], fig=f)


@G.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    ab, per, area, alt = ("$AB$ тал", "side $AB$"), ("периметр", "perimeter"), ("талбай", "area"), ("өндөр", "height")
    an = ("$\\angle B$", "$\\angle B$")
    k, rows, right = [
        (Q(3, 2), [(ab, "6", "9"), (an, "90^\\circ", "135^\\circ"), (per, "24", "36"), (area, "24", "54")], 90),
        (Q(2), [(ab, "13", "26"), (alt, "12", "24"), (per, "42", "84"), (area, "84", "168")], 336),
        (Q(1, 2), [(ab, "13", "6.5"), (alt, "12", "6"), (per, "36", "9"), (area, "60", "15")], 18)][i]
    t = [table([("хэмжигдэхүүн", "quantity")[l], ("эх дүрс", "original")[l], ("гарсан дүрс", "image")[l]], [[r[0][l], f"${r[1]}$", f"${r[2]}$"] for r in rows]) for l in (0, 1)]
    given = ("Энэ нь хүснэгтэд байгаа буруу тоо өөрөө.", "That is the wrong number in the table itself.")
    turn = ("Гомотет өнцгийг өөрчлөхгүй.", "A dilation does not change an angle.")
    wrong = [[(135, "angle", given), (60, "angle", turn), (Q(405, 2), "angle", turn)],
             [(168, "area-once", given), (672, "area-twice", ("Коэффициентээр гурван удаа үржүүлжээ. Талбайг хоёр удаа үржүүлнэ.", "The factor was used three times. An area takes it twice.")), (42, "inverted", ("Гарсан дүрс нь эх дүрсээсээ том. Талбай нь багасахгүй, ихэснэ.", "The image is larger than the original, so its area grows. It does not shrink."))],
             [(9, "area-twice", given), (72, "inverted", ("Гарсан дүрс нь эх дүрсээсээ бага. Периметр нь ихсэхгүй, багасна.", "The image is smaller than the original, so its perimeter shrinks. It does not grow.")), (36, "unchanged", ("Энэ нь эх гурвалжны периметр. Гомотет уртыг өөрчилнө.", "That is the perimeter of the original. A dilation changes lengths."))]][i]
    why = [(f"Тал ба периметр ${rat(k)}$ дахин, талбай ${rat(k*k)}$ дахин болсон нь зөв. Өнцөг хэвээр үлдэх ёстой: $90^\\circ$.", f"The side and the perimeter are multiplied by ${rat(k)}$ and the area by ${rat(k*k)}$, which is right. The angle must stay the same: $90^\\circ$."),
           ("Тал, өндөр, периметр бүгд $2$ дахин болсон. Талбай $2^2 = 4$ дахин болно: $84 \\cdot 4 = 336$.", "The side, the height and the perimeter are all multiplied by $2$. The area is multiplied by $2^2 = 4$: $84 \\cdot 4 = 336$."),
           (f"Тал, өндөр ${rat(k)}$ дахин, талбай ${rat(k*k)}$ дахин болсон. Периметр нь урт тул ${rat(k)}$ дахин болно: $36 \\cdot {rat(k)} = 18$.", f"The side and the height are multiplied by ${rat(k)}$ and the area by ${rat(k*k)}$. The perimeter is a length, so it is multiplied by ${rat(k)}$: $36 \\cdot {rat(k)} = 18$.")][i]
    chk = [["Eq(Rational(9,6), Rational(36,24))", "Eq(Rational(54,24), Rational(9,6)**2)"], ["Eq(84*Rational(26,13)**2, 336)", "Eq(Rational(84,42), 2)"], ["Eq(36*Rational(6,12), 18)", "Eq(Rational(15,60), Rational(6,12)**2)"]][i]
    return P("Гурвалжныг гомотетоор хувиргав. Хүснэгтийн «гарсан дүрс» баганын нэг тоо буруу. Түүний оронд байх ёстой тоог бичээрэй." + t[0], "A triangle was dilated. One number in the “image” column of the table is wrong. Write the number that should be there." + t[1],
             n(right), [(n(w[0]), *w[1:]) for w in wrong], why, ("Урт, өнцөг, талбай тус бүр хэрхэн өөрчлөгдөхийг бодоорой.", "Think how a length, an angle and an area each change."), chk)


@G.kind("modelling", 2, [(2, Q(9, 4)), (3, 4), (5, Q(36, 25))])
def _(a, r):
    r = Q(r)
    k = Q(int(sqrt(r.p)), int(sqrt(r.q)))
    assert k * k == r
    b = a * k
    mv = b - a
    hh = 0.3 * float(b)
    T = {"O": (0, 0), "m": (0.4 * a, 0), "a": (a, 0), "p": (a, hh / float(k)), "q": (a, -hh / float(k)), "r": (float(b), hh), "s": (float(b), -hh)}
    return P(f"Проекторын линзээс дэлгэц хүртэл ${a}$ м. Дэлгэц дээрх дүрсийн талбайг ${dec(r)}$ дахин томруулахын тулд проекторыг дэлгэцээс дахин хэдэн метр холдуулах вэ?", f"The lens of a projector is ${a}$ m from the screen. How many more metres away must the projector be moved to make the area of the picture ${dec(r)}$ times as large?",
             n(mv), [(n(b), "halfway", ("Энэ нь дэлгэц хүртэлх шинэ зай.", "That is the new distance to the screen.")), (rn(a * r - a), "area-for-length"), (rn(a * r), "area-for-length", ("Талбайн харьцаанаас язгуур авч, дараа нь анхны зайг хасна.", "Take the square root of the ratio of areas, then subtract the first distance."))],
             (f"Дүрсийн талууд $\\sqrt{{{dec(r)}}} = {dec(k)}$ дахин урт болно. Зай мөн ${dec(k)}$ дахин болно: ${a} \\cdot {dec(k)} = {rat(b)}$ м. ${rat(b)} - {a} = {rat(mv)}$ м холдуулна.", f"The sides of the picture become $\\sqrt{{{dec(r)}}} = {dec(k)}$ times as long. So does the distance: ${a} \\cdot {dec(k)} = {rat(b)}$ m. Move it ${rat(b)} - {a} = {rat(mv)}$ m."),
             ("Талбайн харьцаанаас талуудын харьцааг олоорой.", "Get the ratio of the sides from the ratio of the areas."), [f"Eq((({a}+{S(mv)})/{a})**2, {S(r)})"],
             fig=fig(T, [seg("O", "r"), seg("O", "s"), seg("O", "a", dashed=True), seg("p", "q", color="blue"), seg("r", "s", color="accent")], show=["O"], notes=[("m", "a", 1, a)], h=4.6, height=190))


@G.kind("figure", 2, [(20, 30, 15), (18, 30, 16), (24, 32, 12)])
def _(b, e, c):
    x = Q(b * c, e - b)
    y, t = float(x), float(x + c)
    T = {"A": (0, 0), "B": (0, -y), "D": (0, -t), "C": (b, -y), "E": (e, -t)}
    near(cross(T["B"], T["D"], T["C"], T["E"])[1], 0)
    T |= {"r1": (-0.25 * e, -0.2 * y), "r2": (1.15 * e, -0.2 * y), "r3": (1.15 * e, -0.8 * y), "r4": (-0.25 * e, -0.8 * y)}
    return P(f"Голын нөгөө эрэг дээрх $A$ мод хүртэлх зайг олохын тулд $A$, $B$, $D$ нэг шулуунд, $A$, $C$, $E$ нэг шулуунд байхаар гадас шаажээ. $BC$ ба $DE$ нь $AD$-д перпендикуляр. $BC = {b}$ м, $DE = {e}$ м, $BD = {c}$ м бол $AB$ хэдэн метр вэ?",
             f"To find the distance to a tree $A$ on the far bank of a river, stakes are placed so that $A$, $B$, $D$ are on one line and $A$, $C$, $E$ are on another. $BC$ and $DE$ are perpendicular to $AD$. $BC = {b}$ m, $DE = {e}$ m and $BD = {c}$ m. How many metres is $AB$?",
             n(x), [(n(x + c), "other-part", is_("AD")), (rn(Q(b * c, e)), "part-whole", ("$BC : DE$ нь $AB : AD$-тэй тэнцүү. $BD$ нь том гурвалжны бүтэн тал биш.", "$BC : DE$ equals $AB : AD$. $BD$ is not a whole side of the large triangle.")), (rn(Q(e * c, b)), "part-whole", ("$BD$-г төстэй гурвалжны тал гэж авчээ. Том гурвалжны тал нь $AD = AB + BD$.", "$BD$ was taken for a side of a similar triangle. The side of the large one is $AD = AB + BD$."))],
             (f"$\\triangle ABC \\sim \\triangle ADE$. $AB = x$ бол ${F('x', f'x + {c}')} = {F(b, e)}$, ${e}x = {b}x + {b*c}$, $x = {rat(x)}$ м.", f"$\\triangle ABC \\sim \\triangle ADE$. With $AB = x$, ${F('x', f'x + {c}')} = {F(b, e)}$, ${e}x = {b}x + {b*c}$, $x = {rat(x)}$ m."),
             ("$AB$-г $x$ гэвэл $AD$-г хэрхэн бичих вэ?", "If $AB$ is $x$, how do you write $AD$?"), [f"Eq({S(x)}/({S(x)}+{c}), Rational({b},{e}))"],
             fig=fig(T, [polygon("r1", "r2", "r3", "r4", fill=True, color="blue"), *sides("AD", "AE", "BC", "DE"), ang("B", "D", "C", right=True), ang("D", "A", "E", right=True)], show="ABCDE", notes=[("B", "C", -1, b), ("D", "E", -1, e), ("B", "D", -1.2, c)], height=240, h=6.5))


@G.kind("modelling", 3, [(1, Q(3, 2), 6, 1), (Q(6, 5), Q(8, 5), 8, Q(3, 2)), (1, Q(5, 4), 5, 2)])
def _(s, sh, g, w):
    r = Q(s) / sh
    h = w + g * r
    T = {"A": (0, 0), "B": (0, float(h)), "C": (g, 0), "D": (g, float(w)), "T": (g, float(h) * 0.9)}
    return P(f"Босоо шонгийн сүүдэр газраар ${g}$ м үргэлжлээд, цааш нь босоо хана өгсөж ${dec(w)}$ м өндөрт хүрчээ. Тэр үед босоо барьсан ${dec(s)}$ м урт савааны сүүдэр тэгш газар дээр ${dec(sh)}$ м байв. Шонгийн өндөр хэдэн метр вэ?",
             f"The shadow of an upright pole runs ${g}$ m along level ground and then ${dec(w)}$ m up a vertical wall. At that moment a ${dec(s)}$ m stick held upright casts a ${dec(sh)}$ m shadow on level ground. How many metres tall is the pole?",
             rn(h), [(rn(g * r), "part-missed", ("Ханан дээрх сүүдрийн өндрийг нэмээгүй байна.", "The height of the shadow on the wall was not added.")), (rn((g + w) * r), "part-whole", ("Ханан дээрх хэсэг газрын сүүдэр биш. Түүнийг өндөрт шууд нэмнэ.", "The part on the wall is not shadow on the ground. It is added to the height as it is.")), (rn(w + Q(g) / r), "inverted")],
             (f"Ханан дээрх сүүдрийн оройгоос шон хүртэл хэвтээ шулуун татъя. Түүнээс дээших гурвалжин нь саваа ба түүний сүүдрээр үүссэн гурвалжинтай төстэй: ${g} \\cdot {F(dec(s), dec(sh))} = {dec(g*r)}$ м. Нийт ${dec(g*r)} + {dec(w)} = {dec(h)}$ м.", f"Draw a level line from the top of the shadow to the pole. The part above it makes a triangle similar to the one with the stick: ${g} \\cdot {F(dec(s), dec(sh))} = {dec(g*r)}$ m. In all ${dec(g*r)} + {dec(w)} = {dec(h)}$ m."),
             ("Ханан дээрх сүүдрийн оройгоор хэвтээ шулуун татаарай.", "Draw a level line through the top of the shadow on the wall."), [f"Eq({S(w)} + {g}*{S(s)}/{S(sh)}, {S(h)})"],
             fig=fig(T, [seg("A", "C", color="accent"), seg("A", "B"), seg("C", "D", color="accent"), seg("D", "T"), seg("B", "D", dashed=True), ang("A", "B", "C", right=True)], notes=[("A", "C", -1, g), ("C", "D", -1.2, dec(w)), ("A", "B", 1.2, "?")]))


@G.kind("compare", 3, [(6, Q(3, 2), 6), (Q(24, 5), Q(8, 5), 5), (8, Q(8, 5), 6)])
def _(H_, h, w):
    r = Q(h) / (H_ - h)
    x = w * r
    a = float(w) * 0.6
    T = {"L": (0, 0), "M": (0, float(H_))}
    objs = [seg("L", "S2"), seg("L", "M")]
    for i, t in (("1", a), ("2", a + w)):
        tip = t * float(1 + r)
        T |= {"P" + i: (t, 0), "R" + i: (t, float(h)), "S" + i: (tip, 0)}
        near(float(h) / float(H_), (tip - t) / tip)
        objs += [seg("P" + i, "R" + i, color="blue"), seg("M", "S" + i, dashed=True)]
    return P(f"Шон дээрх чийдэн тэгш газраас ${dec(H_)}$ м өндөрт байна. ${dec(h)}$ м өндөр хүн шонгоос холдож шулуунаар ${w}$ м алхлаа. Түүний сүүдэр хэдэн метрээр уртассан бэ?", f"The lamp on a post is ${dec(H_)}$ m above level ground. A person ${dec(h)}$ m tall walks ${w}$ m straight away from the post. By how many metres does the person's shadow get longer?",
             rn(x), [(rn(w * Q(h) / H_), "part-whole", ("Том гурвалжны суурь нь шон хүртэлх зай ба сүүдрийн нийлбэр.", "The base of the large triangle is the distance to the post plus the shadow.")), (rn(w + x), "other-part", ("Энэ нь сүүдрийн үзүүрийн шилжсэн зай.", "That is how far the tip of the shadow moves.")), (rn(w), "equal", ("Сүүдэр алхсан зайгаар уртсахгүй.", "The shadow does not grow by the distance walked."))],
             (f"Шонгоос $d$ зайд сүүдэр $s$ бол ${F('s', 's + d')} = {F(dec(h), dec(H_))}$, эндээс $s = {rat(r)}d$. $d$ нь ${w}$ м ихэсвэл $s$ нь ${rat(r)} \\cdot {w} = {rn(x)[1:-1]}$ м уртасна.", f"At distance $d$ from the post the shadow $s$ satisfies ${F('s', 's + d')} = {F(dec(h), dec(H_))}$, so $s = {rat(r)}d$. When $d$ grows by ${w}$ m, $s$ grows by ${rat(r)} \\cdot {w} = {rn(x)[1:-1]}$ m."),
             ("Сүүдрийг шон хүртэлх зайгаар илэрхийлээрэй.", "Write the shadow in terms of the distance to the post."), [f"Eq({w}*{S(h)}/({S(H_)}-{S(h)}), {S(x)})"],
             fig=fig(T, objs, notes=[("L", "M", 1.3, dec(H_)), ("P1", "R1", 1.2, dec(h)), ("P1", "P2", -1, w)]))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдаа ба олон алхамт бодлого", "Mistakes and multi-step problems"),
         ("Мөр бүрийг шалгаж, туслах шулуун татаж, урт ба талбайг хамтад нь хэрэглэнэ.", "Check every line, draw a helping line, and use lengths and areas together."),
         ("Алдаатай бодолтыг засах, хэд хэдэн алхмыг холбох.", "Correct wrong solutions and connect several steps."),
         ("Мэдэгдэж байгаа бүхнээ зураг дээр тэмдэглээд, хэрэгтэй төстэй хосоо хайна.", "Mark what is known on the figure, then look for the similar pair you need."))


@H.kind("find-the-mistake", 1, [(4, 6, 6, ("Тэмүүлэн", "Temuulen")), (3, 6, 5, ("Номин", "Nomin")), (6, 8, 9, ("Ананд", "Anand"))])
def _(a, b, de, nm):
    r, w = Q(de * (a + b), a), Q(de * b, a)
    T = cut(a + b, 0.9 * (a + b), r, Q(a, a + b))
    near(dist(T["D"], T["E"]), de)
    return P(f"Зурагт $DE \\parallel BC$. {nm[0]} ${F(a, b)} = {F(de, 'BC')}$ гэж бичээд $BC = {rat(w)}$ гэсэн буруу хариу гаргажээ. $BC$-ийн зөв уртыг олоорой.", f"In the figure $DE \\parallel BC$. {nm[1]} writes ${F(a, b)} = {F(de, 'BC')}$ and gets the wrong answer $BC = {rat(w)}$. Find the correct length of $BC$.",
             n(r), [(n(w), "part-whole", ("Энэ нь алдаатай хариу өөрөө. $DE : BC$ нь $AD : AB$-тэй тэнцүү.", "That is the wrong answer itself. $DE : BC$ equals $AD : AB$.")), (n(de + b), "added"), (n(w + a), "added", ("Уртыг нэмж засахгүй. Пропорцоо зөв бичээрэй.", "Adding a length does not repair it. Write the correct proportion."))],
             (f"$\\triangle ADE \\sim \\triangle ABC$, $AB = {a} + {b} = {a+b}$. ${F(a, a+b)} = {F(de, 'BC')}$, $BC = {rat(r)}$. Сурагч бүтэн $AB$-ийн оронд $DB$-г авчээ.", f"$\\triangle ADE \\sim \\triangle ABC$ and $AB = {a} + {b} = {a+b}$. ${F(a, a+b)} = {F(de, 'BC')}$, $BC = {rat(r)}$. The student used $DB$ in place of the whole side $AB$."),
             ("Төстэй хоёр гурвалжны бүтэн талуудыг жишээрэй.", "Compare whole sides of the two similar triangles."), [f"Eq(Rational({a},{a+b}), {de}/{S(r)})"],
             fig=fig(T, [*sides("AD", "DB", "BC", "CA"), seg("D", "E", color="accent")], show="ABCDE", notes=[("A", "D", -1, a), ("D", "B", -1, b), ("D", "E", -1, de)]))


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    given, rows, bad, why, chk = [
        ("$\\angle A = \\angle D = 50^\\circ$, $\\angle B = \\angle F = 60^\\circ$", ["\\angle C = 70^\\circ", "\\angle E = 70^\\circ", "\\triangle ABC \\sim \\triangle DEF", "AB : DF = AC : DE"], 3,
         ("$\\angle B = \\angle F$, $\\angle C = \\angle E$ тул харгалзах дараалал нь $\\triangle ABC \\sim \\triangle DFE$.", "$\\angle B = \\angle F$ and $\\angle C = \\angle E$, so the matching order is $\\triangle ABC \\sim \\triangle DFE$."), ["Eq(180-50-60, 70)", "Ne(60, 70)"]),
        ("$AB = 8$, $BC = 12$, $DE = 6$, $EF = 9$, $\\angle B = \\angle E$", ["AB : DE = 4 : 3", "BC : EF = 4 : 3", "\\triangle ABC \\sim \\triangle DEF", "\\angle A = \\angle F"], 4,
         ("$\\triangle ABC \\sim \\triangle DEF$ тул $\\angle F = \\angle C$. $AB \\ne BC$ учир $\\angle A \\ne \\angle C$.", "$\\triangle ABC \\sim \\triangle DEF$, so $\\angle F = \\angle C$. As $AB \\ne BC$, we have $\\angle A \\ne \\angle C$."), ["Eq(Rational(8,6), Rational(12,9))", "Ne(8, 12)"]),
        ("$AD = 4$, $DB = 6$, $AE = 6$, $EC = 9$", ["AD : DB = AE : EC", "DE : BC = 2 : 3", "DE \\parallel BC", "\\triangle ADE \\sim \\triangle ABC"], 2,
         ("$DE : BC = AD : AB = 4 : 10 = 2 : 5$. $2 : 3$ нь $AD : DB$ харьцаа.", "$DE : BC = AD : AB = 4 : 10 = 2 : 5$. The ratio $2 : 3$ is $AD : DB$."), ["Eq(Rational(4,6), Rational(6,9))", "Eq(Rational(4,4+6), Rational(2,5))"])][i]
    t = [table([("мөр", "line")[l], ("бичсэн нь", "statement")[l]], [[f"${j}$", f"${r}$"] for j, r in enumerate(rows, 1)]) for l in (0, 1)]
    q = ("$ABC$ ба $DEF$ гурвалжинд ", "In triangles $ABC$ and $DEF$, ") if i < 2 else ("$ABC$ гурвалжны $AB$ тал дээр $D$, $AC$ тал дээр $E$ цэг авав. ", "In triangle $ABC$, the point $D$ lies on side $AB$ and $E$ on side $AC$. ")
    return P(q[0] + given + ". Сурагчийн бичсэн дөрвөн мөрийн нэг нь буруу. Буруу мөрийн дугаарыг бичээрэй." + t[0], q[1] + given + ". A student wrote four lines, and one of them is false. Write the number of the false line." + t[1],
             n(bad), [(n(j), "wrong-line") for j in range(1, 5) if j != bad], why, ("Мөр бүрийг өгөгдсөнтэй тулгаж шалгаарай.", "Check each line from what is given."), chk)


@H.kind("find-the-mistake", 2, [(16, 25, 20, 1), (4, 9, 6, 0), (25, 49, 14, 1)])
def _(a, b, h, down):
    k = Q(int(sqrt(a)), int(sqrt(b)))
    f, sq = (k, Q(a, b)) if down else (1 / k, Q(b, a))
    r, w = h * f, h * sq
    t0, t1 = (("Том", "larger"), ("жижиг", "smaller")) if down else (("Жижиг", "smaller"), ("том", "larger"))
    return P(f"Төстэй хоёр гурвалжны талбай ${a}$ ба ${b}$. {t0[0]} гурвалжны нэг өндөр ${h}$. Сурагч {t1[0]} гурвалжны харгалзах өндрийг ${h} \\cdot {rat(sq)} = {rat(w)}$ гэж буруу олжээ. Зөв өндрийг олоорой.",
             f"Two similar triangles have areas ${a}$ and ${b}$. One height of the {t0[1]} triangle is ${h}$. A student works out the matching height of the {t1[1]} one as ${h} \\cdot {rat(sq)} = {rat(w)}$, which is wrong. Find the correct height.",
             n(r), [(n(w), "area-for-length", ("Энэ нь алдаатай хариу өөрөө. Өндөр бол урт тул язгуур авах хэрэгтэй.", "That is the wrong answer itself. A height is a length, so a square root is needed.")), (n(h / f), "inverted"), (n(b - a), "added", ("Талбайн ялгавар өндрийг өгөхгүй.", "The difference of the areas does not give a height."))],
             (f"Өндрийн харьцаа уртын харьцаатай ижил: $\\sqrt{{{rat(sq)}}} = {rat(f)}$. ${h} \\cdot {rat(f)} = {rat(r)}$.", f"Heights are in the ratio of lengths: $\\sqrt{{{rat(sq)}}} = {rat(f)}$. ${h} \\cdot {rat(f)} = {rat(r)}$."),
             ("Өндөр нь урт уу, талбай юу?", "Is a height a length or an area?"), [f"Eq(({S(r)}/{h})**2, {S(sq)})"])


@H.kind("figure", 3, [(1, 2, 3), (3, 2, 6), (2, 3, 2)])
def _(p, q, af):
    fc = Q(2 * af * q, p)
    T = tri(8, 7.4, 9)
    T["D"] = (4.5, 0)
    T["E"] = on(T["A"], T["D"], Q(p, p + q))
    T["F"] = cross(T["B"], T["E"], T["A"], T["C"])
    near(dist(T["A"], T["F"]) / dist(T["F"], T["C"]), Q(p, 2 * q))
    return P(f"$AD$ нь $ABC$ гурвалжны медиан. $AD$ дээрх $E$ цэгийн хувьд $AE : ED = {p} : {q}$. $BE$ шулуун $AC$ талыг $F$ цэгт огтолно. $AF = {af}$ бол $FC$-г олоорой.", f"$AD$ is a median of triangle $ABC$. The point $E$ on $AD$ has $AE : ED = {p} : {q}$. The line $BE$ meets side $AC$ at $F$. $AF = {af}$. Find $FC$.",
             n(fc), [(n(fc / 2), "halfway", ("Энэ нь $FC$-ийн хагас. $D$-гээр $BF$-тэй параллель татсан шулуун $FC$-г хагаслана.", "That is half of $FC$. The line through $D$ parallel to $BF$ cuts $FC$ in half.")), (n(fc + af), "other-part", is_("AC")), (n(af), "midpoint", ("$F$ нь $AC$-ийн дундаж цэг биш.", "$F$ is not the midpoint of $AC$."))],
             (f"$D$-гээр $BF$-тэй параллель шулуун татаж $AC$-г $G$ цэгт огтлуулъя. $ADG$ гурвалжинд ${F('AF', 'FG')} = {F('AE', 'ED')} = {F(p, q)}$, $FG = {rat(fc/2)}$. $BD = DC$ тул $FG = GC$. $FC = {rat(fc)}$.", f"Draw the line through $D$ parallel to $BF$, meeting $AC$ at $G$. In triangle $ADG$, ${F('AF', 'FG')} = {F('AE', 'ED')} = {F(p, q)}$, so $FG = {rat(fc/2)}$. $BD = DC$ gives $FG = GC$. $FC = {rat(fc)}$."),
             ("$D$ цэгээр $BF$-тэй параллель шулуун татаарай.", "Draw the line through $D$ parallel to $BF$."), [f"Eq(2*{af}*Rational({q},{p}), {S(fc)})"],
             fig=fig(T, [seg("A", "B"), seg("B", "D", ticks=2), seg("D", "C", ticks=2), seg("C", "A"), seg("A", "D"), seg("B", "F", color="accent")], show="ABCDEF"))


@H.kind("recall", 2, [(36,), (54,), (18,)])
def _(s):
    r = Q(5 * s, 9)
    T = cut(8.2, 7.4, 9.4, Q(2, 3))
    T["G"] = ((T["A"][0] + T["B"][0] + T["C"][0]) / 3, T["A"][1] / 3)
    near(T["D"][1], T["G"][1])
    return P(f"$G$ нь $ABC$ гурвалжны хүндийн төв. $G$-гээр $BC$-тэй параллель татсан шулуун $AB$, $AC$ талыг $D$, $E$ цэгт огтолно. $ABC$ гурвалжны талбай ${s}$ бол $DBCE$ трапецын талбайг олоорой.", f"$G$ is the centroid of triangle $ABC$. The line through $G$ parallel to $BC$ meets the sides $AB$ and $AC$ at $D$ and $E$. The area of triangle $ABC$ is ${s}$. Find the area of trapezoid $DBCE$.",
             n(r), [(n(s - r), "other-part", ("Энэ нь $ADE$ гурвалжны талбай.", "That is the area of triangle $ADE$.")), (n(Q(s, 3)), "area-once", ("Талбайн харьцаанд $\\frac{2}{3}$-ын квадратыг авна.", "The ratio of areas needs the square of $\\frac{2}{3}$.")), (n(Q(3 * s, 4)), "midpoint", ("$DE$ нь дундаж шугам биш. Хүндийн төв медианыг $2 : 1$ харьцаагаар хуваана.", "$DE$ is not a midsegment. The centroid divides a median in the ratio $2 : 1$."))],
             (f"Хүндийн төв медианыг оройгоос нь $2 : 1$ харьцаагаар хуваах тул ${F('AD', 'AB')} = {F(2, 3)}$. $ADE$ гурвалжны талбай ${s} \\cdot {F(4, 9)} = {rat(s-r)}$. Трапецынх ${s} - {rat(s-r)} = {rat(r)}$.", f"The centroid divides a median $2 : 1$ from the vertex, so ${F('AD', 'AB')} = {F(2, 3)}$. The area of triangle $ADE$ is ${s} \\cdot {F(4, 9)} = {rat(s-r)}$. The trapezoid has ${s} - {rat(s-r)} = {rat(r)}$."),
             ("Хүндийн төв медианыг ямар харьцаагаар хуваадаг вэ?", "In what ratio does the centroid divide a median?"), [f"Eq({s}*(1 - Rational(2,3)**2), {S(r)})"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("D", "E", color="accent")], show="ABCDEG"))


@H.kind("multi-step", 3, [(2, 3, 4), (1, 2, 5), (3, 1, 18)])
def _(p, q, s):
    k = Q(p + q, p)
    abe, abc = s * k, s * k * k
    r = abc - abe
    T = cut(8.4, 7.4, 9, 1 / k)
    return P(f"Зурагт $DE \\parallel BC$, $AD : DB = {p} : {q}$. $ADE$ гурвалжны талбай ${s}$ бол будсан $BEC$ гурвалжны талбайг олоорой.", f"In the figure $DE \\parallel BC$ and $AD : DB = {p} : {q}$. The area of triangle $ADE$ is ${s}$. Find the area of the shaded triangle $BEC$.",
             n(r), [(n(abc - s), "part-missed", ("Энэ нь $DBCE$ трапецын талбай. $DBE$ гурвалжныг бас хасна.", "That is the area of trapezoid $DBCE$. Triangle $DBE$ must be taken off too.")), (n(abc), "halfway", ("Энэ нь $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$.")), (n(abe), "halfway", ("Энэ нь $ABE$ гурвалжны талбай.", "That is the area of triangle $ABE$."))],
             (f"$AB : AD = {p+q} : {p}$ тул $ABC$-ийн талбай ${s} \\cdot \\left({F(p+q, p)}\\right)^2 = {rat(abc)}$. $ADE$ ба $ABE$ гурвалжны $E$-ээс татсан өндөр нэг тул $ABE$-ийн талбай ${s} \\cdot {F(p+q, p)} = {rat(abe)}$. $BEC$-ийн талбай ${rat(abc)} - {rat(abe)} = {rat(r)}$.", f"$AB : AD = {p+q} : {p}$, so the area of $ABC$ is ${s} \\cdot \\left({F(p+q, p)}\\right)^2 = {rat(abc)}$. Triangles $ADE$ and $ABE$ share the height from $E$, so the area of $ABE$ is ${s} \\cdot {F(p+q, p)} = {rat(abe)}$. The area of $BEC$ is ${rat(abc)} - {rat(abe)} = {rat(r)}$."),
             ("$ABC$ ба $ABE$ гурвалжны талбайг тусад нь олоорой.", "Find the areas of triangles $ABC$ and $ABE$ separately."), [f"Eq({s}*Rational({p+q},{p})**2 - {s}*Rational({p+q},{p}), {S(r)})"],
             fig=fig(T, [polygon("B", "E", "C", fill=True, color="blue"), *sides("AB", "BC", "CA", "DE", "BE")], show="ABCDE"))


@H.kind("reverse", 3, [(10, 4), (13, 6), (15, 6)])
def _(a, b):
    x = next(v for v in range(1, a) if v * (a - v) == b * b)
    T = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "E": (x, 0), "F": (x, b)}
    return P(f"$ABCD$ тэгш өнцөгтийн талууд $AB = {a}$, $AD = {b}$. $AD$-тэй параллель $EF$ хэрчим түүнийг төстэй боловч тэнцүү биш хоёр тэгш өнцөгт болгон хуваажээ. $AE < EB$ бол $AE$-г олоорой.", f"Rectangle $ABCD$ has sides $AB = {a}$ and $AD = {b}$. The segment $EF$, parallel to $AD$, divides it into two rectangles that are similar but not congruent. $AE < EB$. Find $AE$.",
             n(x), [(n(a - x), "other-part", is_("EB")), (n(Q(a, 2)), "congruent", ("Энэ үед хоёр тэгш өнцөгт тэнцүү болно.", "Then the two rectangles are congruent.")), (n(Q(b * b, a)), "part-whole", ("$AEFD$-г $ABCD$-тэй төстэй гэж авчээ. $AEFD$ нь $EBCF$-тэй төстэй.", "This takes $AEFD$ to be similar to $ABCD$. It is similar to $EBCF$."))],
             (f"$AE = x$ гэе. ${b}$ нь зүүн тэгш өнцөгтийн урт тал, баруун тэгш өнцөгтийн богино тал: ${F('x', b)} = {F(b, f'{a} - x')}$, $x({a} - x) = {b*b}$. Шийдүүд ${x}$ ба ${a-x}$. $AE < EB$ тул $AE = {x}$.", f"Let $AE = x$. The side ${b}$ is the long side of the left rectangle and the short side of the right one: ${F('x', b)} = {F(b, f'{a} - x')}$, $x({a} - x) = {b*b}$. The solutions are ${x}$ and ${a-x}$. $AE < EB$, so $AE = {x}$."),
             (f"${b}$ урттай тал нэг тэгш өнцөгтийн урт, нөгөөгийн богино тал болно.", f"The side of length ${b}$ is the long side of one rectangle and the short side of the other."), [f"Eq(Rational({x},{b}), Rational({b},{a}-{x}))", f"Lt({x}, {b})", f"Lt({b}, {a}-{x})"],
             fig=fig(T, [polygon("A", "B", "C", "D"), seg("E", "F", color="accent")], show="ABCDEF", notes=[("A", "D", 1, b)]))


@H.kind("figure", 3, [(12, 8, 18), (15, 10, 26), (20, 12, 28)])
def _(a, h, per):
    half = Q(per, 2)
    y = (half - a) / (1 - Q(a, h))
    w = half - y
    assert 0 < y < h and w > 0 and y.q == 1 and w.q == 1 and w != y
    T = {"B": (0, 0), "C": (a, 0), "A": (0.4 * a, h), "H": (0.4 * a, 0)}
    t = 1 - y / h
    T |= {"M": on(T["A"], T["B"], t), "N": on(T["A"], T["C"], t)}
    T |= {"K": (T["M"][0], 0), "L": (T["N"][0], 0)}
    near(T["N"][0] - T["M"][0], w)
    ah, d1 = rat(Q(a, h)), rat(Q(a, h) - 1)
    return P(f"Зурагт $ABC$ гурвалжны суурь $BC = {a}$, өндөр $AH = {h}$. $KLNM$ тэгш өнцөгтийн $KL$ тал $BC$ дээр, $M$, $N$ орой $AB$, $AC$ тал дээр оршино. Тэгш өнцөгтийн периметр ${per}$ бол $MK$-ийн уртыг олоорой.", f"In the figure triangle $ABC$ has base $BC = {a}$ and height $AH = {h}$. Rectangle $KLNM$ has side $KL$ on $BC$ and vertices $M$, $N$ on $AB$, $AC$. The perimeter of the rectangle is ${per}$. Find the length of $MK$.",
             n(y), [(n(w), "other-part", is_("MN")), (n(h - y), "other-part", ("Энэ нь $AMN$ гурвалжны өндөр.", "That is the height of triangle $AMN$.")), (n(Q(h, 2)), "midpoint", ("$M$ нь $AB$-ийн дундаж цэг биш.", "$M$ is not the midpoint of $AB$.")), (n(Q(per, 4)), "square", ("$KLNM$ квадрат биш.", "$KLNM$ is not a square."))],
             (f"$MK = y$ гэе. $\\triangle AMN \\sim \\triangle ABC$ тул ${F('MN', a)} = {F(f'{h} - y', h)}$, $MN = {a} - {ah}y$. Периметрээс $MN + y = {rat(half)}$, ${a} - {d1}y = {rat(half)}$, $y = {y}$.", f"Let $MK = y$. $\\triangle AMN \\sim \\triangle ABC$, so ${F('MN', a)} = {F(f'{h} - y', h)}$, $MN = {a} - {ah}y$. The perimeter gives $MN + y = {rat(half)}$, ${a} - {d1}y = {rat(half)}$, $y = {y}$."),
             ("$AMN$ гурвалжны өндрийг $MK$-аар илэрхийлээрэй.", "Write the height of triangle $AMN$ in terms of $MK$."), [f"Eq(2*({a}*({h}-{y})/Integer({h}) + {y}), {per})"],
             fig=fig(T, [polygon("K", "L", "N", "M", fill=True, color="blue"), *sides("AB", "BC", "CA", "MN", "MK", "NL"), seg("A", "H", dashed=True), ang("H", "A", "C", right=True)], show="ABCHKLMN", height=240, h=6.2))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Төстэй хосыг өөрөө олж, хэрэгтэй бол дүрсийг үргэлжлүүлж зурна.", "Find the similar pair yourself, and extend the figure when it helps."),
         ("Төстэй байдлыг шинэ, хүнд бодлогод хэрэглэх.", "Use similarity in new and harder problems."),
         ("Тэнцүү өнцгүүдийг тэмдэглээд, дараа нь тэднийг агуулсан гурвалжныг хайна.", "Mark the equal angles, then look for the triangles that contain them."))


@Z.kind("figure", 3, [(4, 9, 25), (1, 4, 9), (4, 16, 25)])
def _(a, b, c):
    r = [int(sqrt(v)) for v in (a, b, c)]
    s = sum(r)
    T = tri(8, 7.6, 9)
    u, v, w = [float(Q(x, s)) for x in r]
    A_, B_, C_ = T["A"], T["B"], T["C"]
    M_ = tuple(u * A_[i] + v * B_[i] + w * C_[i] for i in (0, 1))
    T["M"] = M_
    vec = lambda p, q, t: (M_[0] + (q[0] - p[0]) * t, M_[1] + (q[1] - p[1]) * t)
    # the small triangle with factor u has its base on BC, v on CA, w on AB
    T |= {"a1": vec(A_, B_, u), "a2": vec(A_, C_, u), "b1": vec(B_, A_, v), "b2": vec(B_, C_, v), "c1": vec(C_, A_, w), "c2": vec(C_, B_, w)}
    near(T["a1"][1], 0), near(T["a2"][1], 0), near(dist(T["a1"], T["a2"]), u * 9)
    objs, tri3 = [], [("a1", "a2", a), ("b1", "b2", b), ("c1", "c2", c)]
    for p, q, val in tri3:
        objs.append(polygon("M", p, q, fill=True, color="blue"))
        T["t" + p] = ((M_[0] + T[p][0] + T[q][0]) / 3, (M_[1] + T[p][1] + T[q][1]) / 3)
    objs += sides("AB", "BC", "CA") + [seg("b2", "c2"), seg("a1", "b1"), seg("a2", "c1")] + [note("t" + p, val) for p, q, val in tri3]
    near(T["b2"][1], T["c2"][1])
    f = fig(T, objs, show="ABCM", height=250, h=6.5)
    q = {i["id"]: i for i in f["geo"]["points"]}
    L = hypot(q["A"]["x"] - q["M"]["x"], q["A"]["y"] - q["M"]["y"])
    q["M"]["label"] = " "  # six lines meet here: the letter stands a little higher, between two of them
    f["geo"]["points"].append({"id": "m", "x": round(q["M"]["x"] + (q["A"]["x"] - q["M"]["x"]) * 0.8 / L, 4), "y": round(q["M"]["y"] + (q["A"]["y"] - q["M"]["y"]) * 0.8 / L, 4)})
    f["geo"]["hidePoints"].append("m")
    f["geo"]["objects"].append(note("m", "M"))
    return P(f"$ABC$ гурвалжны дотор авсан $M$ цэгээр талуудтай нь параллель гурван шулуун татав. Зурагт будсан гурван гурвалжны талбай ${a}$, ${b}$, ${c}$. $ABC$ гурвалжны талбайг олоорой.", f"Three lines parallel to the sides are drawn through a point $M$ inside triangle $ABC$. The three shaded triangles in the figure have areas ${a}$, ${b}$ and ${c}$. Find the area of triangle $ABC$.",
             n(s * s), [(n(a + b + c), "part-missed", ("Энэ нь зөвхөн будсан гурвалжнуудын талбай. Гурван параллелограмм үлджээ.", "That is only the shaded triangles. Three parallelograms are left.")), (n(2 * (a + b + c)), "equal", ("Будсан ба будаагүй хэсгийн талбай тэнцүү биш.", "The shaded and the unshaded parts are not equal.")), (n(s), "halfway", ("Энэ нь талбайн квадрат язгуур. Квадрат зэрэгт дэвшүүлээрэй.", "That is the square root of the area. Square it."))],
             (f"Будсан гурвалжин бүр $ABC$-тэй төстэй. Тэдний $BC$-тэй параллель талууд ${r[0]}t$, ${r[1]}t$, ${r[2]}t$. Параллелограммын эсрэг талууд тэнцүү тул нийлбэр нь $BC = {s}t$. Талбайн харьцаа талын харьцааны квадрат тул $S = {s}^2 = {s*s}$.", f"Each shaded triangle is similar to $ABC$. Their sides parallel to $BC$ are ${r[0]}t$, ${r[1]}t$, ${r[2]}t$. Opposite sides of a parallelogram are equal, so together they make $BC = {s}t$. Areas follow the squares of the sides, so $S = {s}^2 = {s*s}$."),
             ("Будсан гурвалжнуудын $BC$-тэй параллель талуудыг нэмбэл юу гарах вэ?", "What do the sides parallel to $BC$ of the shaded triangles add up to?"), [f"Eq((sqrt({a})+sqrt({b})+sqrt({c}))**2, {s*s})"],
             fig=f)


@Z.kind("reverse", 3, [(4, 5), (9, 7), (16, 9)])
def _(b, c):
    a = int(sqrt(b * (b + c)))
    assert a * a == b * (b + c)
    T = tri(c, b, a)
    near(Q(b * b + c * c - a * a, 2 * b * c), 2 * Q(a * a + c * c - b * b, 2 * a * c) ** 2 - 1)
    return P(f"Зурагт $\\angle A = 2\\angle B$, $AC = {b}$, $AB = {c}$. $BC$-ийн уртыг олоорой.", f"In the figure $\\angle A = 2\\angle B$, $AC = {b}$ and $AB = {c}$. Find the length of $BC$.",
             n(a), [(n(a * a), "no-root", ("Энэ нь $BC^2$. Язгуур аваагүй байна.", "That is $BC^2$. The square root was not taken.")), (n(2 * b), "double", ("Өнцөг хоёр дахин их бол эсрэг тал нь хоёр дахин урт гэсэн үг биш.", "An angle twice as large does not make the opposite side twice as long.")), (n(b + c), "added", ("$BC$ нь нөгөө хоёр талын нийлбэрээс бага байх ёстой.", "$BC$ must be shorter than the other two sides together."))],
             (f"$BA$-г $A$-гаас цааш үргэлжлүүлж $AD = AC = {b}$ байх $D$ цэг авъя. $\\angle D = \\angle ACD = \\angle B$ тул $CD = CB$ ба $\\triangle ACD \\sim \\triangle CBD$. ${F('AD', 'CD')} = {F('CD', 'BD')}$, $BC^2 = {b} \\cdot ({b} + {c}) = {a*a}$, $BC = {a}$.", f"Extend $BA$ beyond $A$ to the point $D$ with $AD = AC = {b}$. $\\angle D = \\angle ACD = \\angle B$, so $CD = CB$ and $\\triangle ACD \\sim \\triangle CBD$. ${F('AD', 'CD')} = {F('CD', 'BD')}$, $BC^2 = {b} \\cdot ({b} + {c}) = {a*a}$, $BC = {a}$."),
             ("$BA$-г үргэлжлүүлж $AC$-тэй тэнцүү $AD$ хэрчим тавиарай.", "Extend $BA$ and mark off $AD$ equal to $AC$."), [f"Eq({a}**2, {b}*({b}+{c}))", f"Eq(Rational({b*b+c*c-a*a},{2*b*c}), 2*Rational({a*a+c*c-b*b},{2*a*c})**2 - 1)"],
             fig=fig(T, sides("AB", "BC", "CA"), show="ABC", notes=[("A", "B", -1, c), ("A", "C", 1, b)]))


@Z.kind("figure", 3, [(1, 7), (7, 17), (2, 14)])
def _(a, b):
    t = int(sqrt((a * a + b * b) / 2))
    assert 2 * t * t == a * a + b * b
    T = {"D": (0, 0), "C": (b, 0), "A": (0.3 * (b - a), 0.5 * b), "B": (0.3 * (b - a) + a, 0.5 * b)}
    u = Q(t - a, b - a)
    T |= {"M": on(T["A"], T["D"], u), "N": on(T["B"], T["C"], u)}
    near(dist(T["M"], T["N"]), t)
    s = lambda p, q: (dist(T[p[0]], T[p[1]]) + dist(T[q[0]], T[q[1]])) * abs(T[p[0]][1] - T[q[0]][1])
    near(s("AB", "MN"), s("MN", "DC"))
    return P(f"$ABCD$ трапецын суурь $AB = {a}$, $DC = {b}$. Сууриудтай параллель $MN$ хэрчим трапецыг тэнцүү талбайтай хоёр хэсэгт хуваана. $MN$-ийн уртыг олоорой.", f"Trapezoid $ABCD$ has bases $AB = {a}$ and $DC = {b}$. The segment $MN$, parallel to the bases, divides it into two parts of equal area. Find the length of $MN$.",
             n(t), [(n(Q(a + b, 2)), "midpoint", ("Энэ нь дундаж шугам. Түүний доод хэсгийн талбай илүү.", "That is the midsegment. The part below it has the larger area.")), (n(t * t), "no-root", ("Энэ нь $MN^2$. Язгуур аваагүй байна.", "That is $MN^2$. The square root was not taken.")), (n(b - a), "added", ("Суурийн ялгавар хариу биш.", "The difference of the bases is not the answer."))],
             (f"Хажуу талуудыг $P$ цэгт огтлолцтол үргэлжлүүлье. $PAB$, $PMN$, $PDC$ гурвалжин төстэй тул талбай нь $AB^2$, $MN^2$, $DC^2$ тоонуудтай пропорционал. Хоёр хэсэг тэнцүү: $MN^2 - {a}^2 = {b}^2 - MN^2$, $MN^2 = {F(f'{a}^2 + {b}^2', 2)} = {t*t}$, $MN = {t}$.", f"Extend the legs to meet at $P$. Triangles $PAB$, $PMN$, $PDC$ are similar, so their areas are proportional to $AB^2$, $MN^2$, $DC^2$. The two parts are equal: $MN^2 - {a}^2 = {b}^2 - MN^2$, $MN^2 = {F(f'{a}^2 + {b}^2', 2)} = {t*t}$, $MN = {t}$."),
             ("Хажуу талуудыг огтлолцтол нь үргэлжлүүлээрэй.", "Extend the legs until they meet."), [f"Eq({t}**2 - {a}**2, {b}**2 - {t}**2)"],
             fig=fig(T, [*sides("AB", "BC", "DC", "DA"), seg("M", "N", color="accent")], show="ABCDMN", notes=[("A", "B", 1, a), ("D", "C", -1, b)]))


@Z.kind("reverse", 3, [(2,), (4,), (6,)])
def _(a):
    c = a // 2
    x = a * (sqrt(5) - 1) / 2
    T = tri(a, a, x)
    T["D"] = on(T["C"], T["A"], (a - x) / a)
    near(dist(T["B"], T["D"]), x), near(dist(T["A"], T["D"]), x)
    T = {k: (-v[1], v[0]) for k, v in T.items()}  # lying down, A on the left
    g = "" if c == 1 else c
    f = lambda sgn: f"{g}\\sqrt{{5}} {sgn} {c}"
    return P(f"$ABC$ гурвалжинд $AB = AC = {a}$, $\\angle A = 36^\\circ$. $BD$ нь $\\angle B$-гийн биссектрис. $BC$-ийн уртыг язгууртай илэрхийллээр олоорой.", f"In triangle $ABC$, $AB = AC = {a}$ and $\\angle A = 36^\\circ$. $BD$ is the bisector of $\\angle B$. Find the exact length of $BC$, as an expression with a square root.",
             f"${f('-')}$", [(f"${f('+')}$", "sign", ("Энэ нь $AB$-ээс урт. $36^\\circ$ өнцгийн эсрэг тал хамгийн богино нь байна.", "That is longer than $AB$. The side opposite the $36^\\circ$ angle is the shortest.")), (n(c), "midpoint", ("$D$ нь $AC$-ийн дундаж цэг биш.", "$D$ is not the midpoint of $AC$.")), (f"${3*c} - {g}\\sqrt{{5}}$", "other-part", is_("CD"))],
             (f"$\\angle B = \\angle C = 72^\\circ$, $\\angle ABD = \\angle DBC = 36^\\circ$. Иймд $AD = BD = BC = x$ ба $\\triangle BCD \\sim \\triangle ABC$. ${F(f'{a} - x', 'x')} = {F('x', a)}$, $x^2 + {a}x - {a*a} = 0$, эерэг шийд нь $x = {f('-')}$.", f"$\\angle B = \\angle C = 72^\\circ$ and $\\angle ABD = \\angle DBC = 36^\\circ$. So $AD = BD = BC = x$ and $\\triangle BCD \\sim \\triangle ABC$. ${F(f'{a} - x', 'x')} = {F('x', a)}$, $x^2 + {a}x - {a*a} = 0$, and the positive root is $x = {f('-')}$."),
             ("Зураг дээрх бүх өнцгийг олоорой. $BC$-тэй тэнцүү хэрчмүүд байна.", "Find every angle in the figure. Some segments are equal to $BC$."), [f"Eq(expand(({c}*sqrt(5)-{c})**2 + {a}*({c}*sqrt(5)-{c}) - {a*a}), 0)", "Eq((180-36)/2, 72)"],
             fig=fig(T, [*sides("AB", "BC", "CA"), seg("B", "D", color="accent"), ang("A", "B", "C", "36°"), ang("B", "A", "D", arcs=2), ang("B", "D", "C", arcs=2)], show="ABCD"))


PARTS = [A, B, C, D, E_, F_, G, H, Z]
