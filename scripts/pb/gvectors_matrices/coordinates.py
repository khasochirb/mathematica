# -*- coding: utf-8 -*-
"""Vectors and Matrices · Vectors & Coordinates.

Skill: see a vector as a length and a direction that may start anywhere, read it
from a picture with or without coordinates, find components and length, decide
equal, opposite and parallel, and build a vector from a unit vector and a length.
What goes wrong: start minus end; equal length taken for equal vectors; the sign
of the multiple ignored, so the opposite direction is accepted; parallel vectors
without a common point taken for points on one line; division by a component
instead of the length; one of the two solutions lost.
Can do it: turn a picture or a story into two components, a condition on
direction or length into an equation, and check the direction of every answer.
Adding vectors, the section formula and the dot product belong to later units.
"""
import math
from itertools import combinations, permutations

import sympy as sp

from bank_kit import WHY, P, Part, Q, S, W, circle, geo_fig, note, plane, rat, seg, sg, table
from vector_kit import arrow, ex, garrow, ov, vc, vectors

UNIT, PREFIX = "vectors-and-coordinates", "vec-co"
TITLE = ("Вектор ба координат", "Vectors & Coordinates")
BLURB = ("Векторыг зургаас ба цэгүүдээс унших, координат ба урт, тэнцүү, эсрэг, параллель векторууд, нэг шулуун дээрх цэгүүд, нэгж вектор, хөдөлгөөн ба хүчний бодлого.",
         "Reading vectors from pictures and points, components and length, equal, opposite and parallel vectors, points on one line, unit vectors, motion and force.")
MASTERY = {
    "skill": ("Векторыг урт ба чиглэлээр нь таньж, координат, уртыг нь олж, параллель эсэхийг шалгаж, өгсөн чиглэл ба урттай вектор байгуулна.",
              "Recognize a vector by its length and direction, find its components and length, test whether vectors are parallel, and build a vector of a given direction and length."),
    "mistakes": [
        ("Төгсгөлөөс эхлэлийг хасахын оронд эсрэгээр нь хасах.", "Taking the end away from the start instead of the start away from the end."),
        ("Урт нь тэнцүү бол векторууд тэнцүү гэж үзэх.", "Thinking that vectors of equal length are equal."),
        ("Параллель векторуудын чиглэл ижил үү, эсрэг үү гэдгийг шалгахгүй байх.", "Not checking whether parallel vectors have the same or opposite directions."),
        ("Нийтлэг цэггүй хоёр параллель вектороос цэгүүд нэг шулуун дээр байна гэж дүгнэх.", "Concluding that points lie on one line from two parallel vectors without a common point."),
        ("Нэгж векторыг олохдоо уртад биш, координатад хуваах.", "Dividing by a component instead of the length to get a unit vector."),
    ],
    "canDo": ("Зураг, өгүүлбэрээс векторын хоёр координатыг олж, чиглэл ба уртын нөхцөлийг тэгшитгэл болгон бодоод, хариуныхаа чиглэлийг шалгана.",
              "Find the two components from a picture or a story, turn conditions on direction and length into equations, and check the direction of the answer."),
}
WHY.update({
    "reversed": ("Төгсгөлийн координатаас эхлэлийнхийг хасна. Энд эсрэгээр нь хасжээ.", "Take the start away from the end. Here it was done the other way round."),
    "swapped": ("Хоёр координатын байрыг сольжээ.", "The two components are swapped."),
    "sign": ("Координат бүрийн тэмдгийг дахин шалгаарай.", "Check the sign of each component again."),
    "opposite": ("Энэ векторын чиглэл эсрэг байна.", "This vector points the opposite way."),
    "count": ("Нэг бүрчлэн дахин шалгаж тоолоорой.", "Check them one by one and count again."),
    "added-lengths": ("Уртыг координатуудыг нэмж биш, Пифагорын теоремоор олно.", "A length comes from the Pythagorean theorem, not from adding the components."),
    "one-only": ("Өөр нэг хариу бас бий.", "There is one more answer."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "half-condition": ("Нөхцөлийн зөвхөн нэг талыг авчээ.", "Only one side of the condition was used."),
    "check-back": ("Хариугаа нөхцөлд буцааж орлуулаарай. Нөхцөл биелэхгүй байна.", "Put the answer back into the condition. It does not hold."),
})
r3 = math.sqrt(3)


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${ex(v)}$"


def V(*c):
    return f"${vc(*c)}$"


def b_(v):
    """A number after an operation: brackets when negative."""
    t = ex(v)
    return t if not t.startswith("-") else f"\\left({t}\\right)" if "frac" in t else f"({t})"


def ln(a, b):
    return sp.sqrt(sp.nsimplify(a) ** 2 + sp.nsimplify(b) ** 2)


def z(a, b):
    """Two exact values are equal."""
    s = lambda v: sp.sstr(sp.nsimplify(v), sympy_integers=True)
    return f"Eq(simplify(({s(a)}) - ({s(b)})), 0)"


def others(v, *c):
    """Wrong counts, the likely ones first."""
    return [(f"${k}$", "count") for k in (*c, v + 1, v - 1, v + 2, v + 3) if k != v and k >= 0]


def step(p, k, s):
    """p + k s, written out before it is worked out."""
    return vc(*[f"{ex(p[i])} + {ex(k)} \\cdot {b_(s[i])}" for i in (0, 1)])


WORD = {"always": ("үргэлж", "always"), "sometimes": ("заримдаа", "sometimes"), "never": ("хэзээ ч үгүй", "never")}


def asn(st, a, extra, why, w4, hint):
    """How often is the statement true? extra: a fourth, false reply."""
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр хариулаарай.",
             f"“{st[1]}” How often is this true? Answer with one of these: “always”, “sometimes”, “never”.", WORD[a],
             [(WORD[k], "generalised", w4) for k in ("always", "sometimes", "never") if k != a] + [(extra, "generalised", w4)], why, hint, None)


# --- figures without coordinates ---------------------------------------------
HEX = {k: (math.cos(math.radians(t)), math.sin(math.radians(t))) for k, t in zip("ABCDEF", (240, 300, 0, 60, 120, 180))}


def hexagon(center=True):
    pts = {**HEX, **({"O": (0.0, 0.0)} if center else {})}
    return pts, [seg(a, b) for a, b in zip("ABCDEF", "BCDEFA")] + ([seg("O", k) for k in "ABCDEF"] if center else [])


def midtri():
    pts = {"A": (0, 0), "B": (2, 0), "C": (1, r3), "D": (1, 0), "E": (1.5, r3 / 2), "F": (.5, r3 / 2)}
    return pts, [seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("D", "E"), seg("E", "F"), seg("F", "D")]


def slant():
    """Six equal parallelograms: A B C D below, E F G H, then I J K L above."""
    L_ = "ABCDEFGHIJKL"
    pts = {L_[4 * j + i]: (i * 1.3 + j * .45, j * .95) for j in range(3) for i in range(4)}
    return pts, [seg(L_[4 * j], L_[4 * j + 3]) for j in range(3)] + [seg(a, b) for a, b in zip("ABCD", "IJKL")]


SHAPE = {
    "hex": (hexagon, ("Зурагт $O$ төвтэй $ABCDEF$ зөв зургаан өнцөгт өгчээ.", "The figure shows the regular hexagon $ABCDEF$ with centre $O$.")),
    "tri": (midtri, ("Зурагт $ABC$ зөв гурвалжин өгчээ. $D$, $E$, $F$ нь талуудынх нь дундаж цэг.", "The figure shows the equilateral triangle $ABC$. The points $D$, $E$, $F$ are the midpoints of its sides.")),
    "slant": (slant, ("Зурагт ижил зургаан параллелограммыг хооронд нь зэрэгцүүлэн тавьжээ.", "The figure is made of six equal parallelograms placed side by side.")),
}


def same(u, v):
    return abs(u[0] - v[0]) + abs(u[1] - v[1]) < 1e-9


def dif(p, a, b):
    return p[b][0] - p[a][0], p[b][1] - p[a][1]


def shape_fig(s, height=180):
    p, o = SHAPE[s][0]()
    return geo_fig(p, o, show=list(p), height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Вектор гэж юу вэ", "What a vector is"),
         ("Урт ба чиглэл хоёулаа ижил бол векторууд тэнцүү. Хаанаас эхэлсэн нь хамаагүй.", "Vectors are equal when both the length and the direction agree. Where they start does not matter."),
         ("Векторыг урт, чиглэлээр нь таньж, зургаас тэнцүү ба эсрэг векторуудыг олно.", "Recognize a vector by its length and direction and find equal and opposite vectors in a picture."),
         ("$\\overrightarrow{AB}$ вектор $A$ цэгээс эхэлж, $B$ цэгт төгсөнө. $\\overrightarrow{BA} = -\\overrightarrow{AB}$: урт нь ижил, чиглэл нь эсрэг.", "The vector $\\overrightarrow{AB}$ starts at $A$ and ends at $B$. $\\overrightarrow{BA} = -\\overrightarrow{AB}$: the same length, the opposite direction."))

_Q = [
    [("Салхи баруунаас зүүн тийш $8$ м/с хурдтай үлээж байна.", "The wind blows from west to east at $8$ m/s.", 1),
     ("Гадаа агаарын температур $-12^\\circ$C байна.", "The air temperature outside is $-12^\\circ$C.", 0),
     ("Явган аялагч нийт $5$ км зам туулав.", "A hiker walked $5$ km in all.", 0),
     ("Кран ачааг эгц дээш $300$ Н хүчээр татаж байна.", "A crane pulls a load straight up with a force of $300$ N.", 1),
     ("Дэвтэр $900$ ₮-ийн үнэтэй.", "A notebook costs $900$ ₮.", 0)],
    [("Завь хойд зүг рүү $3$ км шилжив.", "A boat moved $3$ km to the north.", 1),
     ("Номын масс $2$ кг.", "The mass of a book is $2$ kg.", 0),
     ("Дрон эгц доош $4$ м/с хурдтай бууж байна.", "A drone comes straight down at $4$ m/s.", 1),
     ("Машины хурд хэмжигч $60$ км/ц гэж заав.", "The speedometer of a car showed $60$ km/h.", 0),
     ("Хүү чаргыг зүүн тийш $50$ Н хүчээр түлхэв.", "A boy pushed a sledge to the east with a force of $50$ N.", 1)],
    [("Хичээл $45$ минут үргэлжилнэ.", "A lesson lasts $45$ minutes.", 0),
     ("Гүйгч тойрог замаар $400$ м гүйв.", "A runner ran $400$ m round a track.", 0),
     ("Онгоц баруун зүг рүү $250$ м/с хурдтай нисэж байна.", "A plane flies to the west at $250$ m/s.", 1),
     ("Уулын оройн агаарын даралт $70$ кПа байв.", "The air pressure at the top of a mountain was $70$ kPa.", 0),
     ("Бөмбөг $6$ м/с хурдтай өнхөрч байна.", "A ball rolls at $6$ m/s.", 0)],
]


@A.kind("recall", 1, [(0,), (1,), (2,)])
def _(i):
    rows = _Q[i]
    k = sum(r[2] for r in rows)
    yes = ", ".join(f"${j+1}$" for j, r in enumerate(rows) if r[2])
    t = [[[f"${j+1}$", r[c]] for j, r in enumerate(rows)] for c in (0, 1)]
    return P("Хүснэгтийн хэдэн өгүүлбэрт хэмжээ ба чиглэл хоёуланг нь, өөрөөр хэлбэл векторыг бүрэн өгсөн бэ?" + table(["№", "Өгүүлбэр"], t[0]),
             "How many sentences of the table give both a size and a direction, that is, describe a vector completely?" + table(["No.", "Sentence"], t[1]), n(k),
             others(k, 5 - k, 4),
             (f"Хэмжээ ба чиглэл хоёулаа өгөгдсөн өгүүлбэрийн дугаар: {yes}. Бусдад нь чиглэл алга.", f"Sentences with both a size and a direction: {yes}. The others give no direction."),
             ("Өгүүлбэр бүрд «аль зүг рүү?» гэсэн асуултын хариу бий юу?", "Does each sentence answer the question “which way?”"), None)


@A.kind("figure", 1, [("hex", "AB", 3), ("tri", "DE", 2), ("slant", "AF", 5)])
def _(s, v, k):
    p, _o = SHAPE[s][0]()
    good = [a + b for a, b in permutations(p, 2) if same(dif(p, a, b), dif(p, *v)) and a + b != v]
    assert len(good) == k, good
    g = ", ".join(f"${ov(x)}$" for x in good)
    st = SHAPE[s][1]
    return P(f"{st[0]} Эхлэл, төгсгөл нь зурагт үсгээр тэмдэглэсэн цэгүүд байх векторуудыг авч үзье. ${ov(v)}$ векторыг өөрийг нь тоолохгүйгээр түүнтэй тэнцүү хэдэн вектор байх вэ?",
             f"{st[1]} Take the vectors that start and end at lettered points of the figure. Not counting ${ov(v)}$ itself, how many of them are equal to it?", n(k),
             [(f"${k+1}$", "itself", (f"${ov(v)}$ векторыг өөрийг нь ч тоолсон эсэхээ шалгаарай.", f"Check whether you counted ${ov(v)}$ itself.")),
              (f"${2*k+1}$", "opposite-counted", ("Эсрэг чиглэлтэй векторуудыг ч тоолжээ. Тэд тэнцүү биш.", "Vectors with the opposite direction were counted too. They are not equal.")), *others(k, k - 1)],
             (f"Урт ба чиглэл нь ижил векторууд: {g}.", f"The vectors with the same length and direction: {g}."),
             ("Сумыг эргүүлэхгүйгээр зөөж, өөр хаана таарахыг хараарай.", "Slide the arrow without turning it and see where else it fits."),
             [f"Eq({len(good)}, {k})"], fig=shape_fig(s))


@A.kind("figure", 1, [("slant", "H", "FK"), ("tri", "E", "DB"), ("hex", "A", "CB")])
def _(s, a, v):
    p, _o = SHAPE[s][0]()
    d = dif(p, *v)

    def to(w):
        return next((k for k in p if same(dif(p, a, k), w)), None)
    x, bad = to((-d[0], -d[1])), to(d)
    assert x
    st = SHAPE[s][1]
    pool = [(f"${bad}$", "opposite", (f"Энэ цэгийг авбал вектор ${ov(v)}$-тэй ижил чиглэлтэй болно.", f"With this point the vector has the same direction as ${ov(v)}$."))] if bad else []
    near = sorted((k for k in p if k not in (x, bad, a)), key=lambda k: math.dist(p[k], p[x]))
    pool += [(f"${k}$", "length-or-direction", ("Энэ цэг рүү татсан векторын урт эсвэл чиглэл таарахгүй.", "The vector to this point has a different length or direction.")) for k in near]
    return P(f"{st[0]} ${ov(a + 'X')} = -{ov(v)}$ байх $X$ цэг зурагт ямар үсгээр тэмдэглэгдсэн бэ?", f"{st[1]} What letter in the figure marks the point $X$ for which ${ov(a + 'X')} = -{ov(v)}$?", f"${x}$", pool,
             (f"$-{ov(v)} = {ov(v[::-1])}$. Энэ векторыг ${a}$ цэгээс эхлүүлбэл ${x}$ цэгт төгсөнө.", f"$-{ov(v)} = {ov(v[::-1])}$. When this vector starts at ${a}$, it ends at ${x}$."),
             (f"Эхлээд ${ov(v)}$ векторын эсрэг векторыг олоорой.", f"First find the vector opposite to ${ov(v)}$."),
             [f"Abs({p[x][i] - p[a][i] + d[i]}) < 10**(-9)" for i in (0, 1)], fig=shape_fig(s))


def hourp(h, r=1.0):
    t = math.radians(90 - 30 * h)
    return r * math.cos(t), r * math.sin(t)


def clock(extra=lambda p: [], height=190):
    p = {"O": (0, 0), **{f"n{h}": hourp(h, .72) for h in range(1, 13)}, **{f"m{h}": hourp(h, 1) for h in range(1, 13)}, **{f"q{h}": hourp(h, .93) for h in range(1, 13)}}
    ob = [circle("O", 1)] + [seg(f"q{h}", f"m{h}") for h in range(1, 13)] + [note(f"n{h}", h) for h in range(1, 13)] + extra(p)
    return geo_fig(p, ob, height=height)


@A.kind("figure", 2, [(12, 4), (1, 5), (9, 2)])
def _(a, b):
    def w(h):
        return (h - 1) % 12 + 1

    def d(i, j):
        return hourp(j)[0] - hourp(i)[0], hourp(j)[1] - hourp(i)[1]
    r = [(i, j) for i, j in permutations(range(1, 13), 2) if (i, j) != (a, b) and same(d(i, j), d(a, b))]
    assert r == [(w(b + 6), w(a + 6))]
    p, q = r[0]
    return P(f"Зурагт цагийн нүүр өгчээ. Тойрог дээрх зураас бүрийг дугаараар нь нэрлэе. ${a}$ гэсэн зурааснаас ${b}$ гэсэн зураас хүртэл вектор татав. Үүнтэй тэнцүү өөр ганц вектор $p$ гэсэн зурааснаас $q$ гэсэн зураас хүртэл явна. $(p,\\ q)$ хосыг бичээрэй.",
             f"The figure shows a clock face. Name each mark on the circle by its number. A vector goes from the mark ${a}$ to the mark ${b}$. The only other vector equal to it goes from the mark $p$ to the mark $q$. Write the pair $(p,\\ q)$.", V(p, q),
             [(V(q, p), "opposite", ("Энэ вектор параллель, урт нь ижил, харин чиглэл нь эсрэг.", "This vector is parallel and has the same length but the opposite direction.")),
              (V(b, a), "opposite", ("Энэ бол өгсөн векторын эсрэг вектор.", "That is the opposite of the given vector.")),
              (V(w(a + 1), w(b + 1)), "turned", ("Урт нь ижил боловч вектор эргэж, чиглэл нь өөрчлөгдсөн.", "The length is the same, but the vector is turned, so the direction differs.")),
              (V(w(p + 1), w(q + 1)), "turned", ("Энэ вектор өгсөн вектортой параллель биш.", "This vector is not parallel to the given one."))],
             (f"Тойргийн төвийн хувьд тэгш хэмтэй хөвч нь параллель бөгөөд ижил урттай. ${a}$ гэсэн зураасны эсрэг талд ${q}$, ${b}$ гэсэн зураасны эсрэг талд ${p}$ байна. Чиглэл ижил байхын тулд эхлэл нь ${p}$, төгсгөл нь ${q}$ байна.",
              f"The chord symmetric about the centre of the circle is parallel and equally long. Across from ${a}$ is ${q}$, and across from ${b}$ is ${p}$. For the same direction the start is ${p}$ and the end is ${q}$."),
             ("Төвийн нөгөө талд өгсөн хөвчтэй параллель, ижил урттай хөвч бий. Сумны чиглэлийг анхаараарай.", "On the other side of the centre there is a chord parallel to the given one and equally long. Mind the direction of the arrow."),
             [f"Eq(Mod({b} + 6 - {p}, 12), 0)", f"Eq(Mod({a} + 6 - {q}, 12), 0)"], fig=clock())


_SEGS = ["AB", "FO", "OC", "ED", "BC", "AO", "OD", "FE", "CD", "BO", "OE", "AF"]  # three directions, four of each


@A.kind("figure", 2, [("000001100000", 4), ("010000100101", 6), ("000011010110", 5)])
def _(bits, k):
    pts = dict(hexagon()[0])
    arr = [s if b == "0" else s[::-1] for s, b in zip(_SEGS, bits)]
    diff = []
    for v in (dif(pts, *a) for a in arr):
        if not any(same(v, w) for w in diff):
            diff.append(v)
    assert len(diff) == k, len(diff)
    c3 = [len(set(bits[i:i + 4])) for i in (0, 4, 8)]
    tot = " + ".join(map(str, c3))
    assert sum(c3) == k
    ob = []
    for a in arr:
        m = "m" + a
        pts[m] = tuple(pts[a[0]][i] + .62 * (pts[a[1]][i] - pts[a[0]][i]) for i in (0, 1))
        ob += [seg(m, a[1])] + garrow(pts, a[0], m, size=.15)
    return P("Зөв зургаан өнцөгтийн төвийг оройнуудтай нь холбож, гарсан $12$ хэрчим бүрийг зурагт үзүүлсэн чиглэлтэй вектор болгов. Вектор бүр хэрчмийнхээ нэг үзүүрээс нөгөө хүртэл үргэлжилнэ. Энд хэдэн ялгаатай вектор байна вэ? Тэнцүү векторуудыг нэг гэж тоолно.",
             "The centre of a regular hexagon is joined to its vertices, and each of the $12$ segments is made a vector with the direction shown in the figure. Every vector runs from one end of its segment to the other. How many different vectors are there? Equal vectors count as one.", n(k),
             [("$12$", "place-counts", ("Байрлал нь өөр ч урт ба чиглэл нь ижил векторууд тэнцүү.", "Vectors in different places are equal when the length and the direction agree.")),
              ("$3$", "direction-ignored", ("Параллель хэрчмүүд гурван бүлэг болно. Гэхдээ сумны чиглэл эсрэг бол вектор өөр.", "The parallel segments form three groups. But vectors with opposite arrows are different.")),
              *others(k)],
             (f"Бүх вектор ижил урттай. Хэрчмүүд параллель гурван бүлэг болно. Ялгаатай вектор хэвтээ бүлэгт ${c3[0]}$, баруун дээш өгссөн бүлэгт ${c3[1]}$, баруун доош уруудсан бүлэгт ${c3[2]}$ байна. ${tot} = {k}$.", f"All the vectors have the same length. The segments form three groups of parallel ones. The number of different vectors is ${c3[0]}$ among the horizontal ones, ${c3[1]}$ among those rising to the right and ${c3[2]}$ among those falling to the right. ${tot} = {k}$."),
             ("Параллель хэрчмүүдийг бүлэглээд сумных нь чиглэлийг харьцуулаарай.", "Group the parallel segments and compare their arrows."),
             [f"Eq({len(diff)}, {k})"], fig=geo_fig(pts, ob, height=210))


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    AB, BA, DC, BC = ov("AB"), ov("BA"), ov("DC"), ov("BC")
    return [
        lambda: asn((f"$A$, $B$, $C$, $D$ нь ялгаатай дөрвөн цэг бөгөөд ${AB} = {DC}$ бол $ABCD$ нь параллелограмм.", f"If $A$, $B$, $C$, $D$ are four different points and ${AB} = {DC}$, then $ABCD$ is a parallelogram."), "sometimes",
                    ("зөвхөн тэгш өнцөгтийн хувьд", "only for a rectangle"),
                    ("Цэгүүд нэг шулуун дээр биш бол параллелограмм гарна. Харин дөрвөн цэг нэг шулуун дээр байвал дөрвөн өнцөгт үүсэхгүй.", "When the points are not on one line, we get a parallelogram. But when all four lie on one line, there is no quadrilateral at all."),
                    ("Дөрвөн цэгийг нэг шулуун дээр, дараа нь нэг шулуун дээр биш байхаар авч үзээрэй.", "Try four points on one line, then four points that are not on one line."),
                    ("Хоёр тэнцүү сумыг нэг шулууны дагуу тавьбал юу болох вэ?", "What happens when the two equal arrows are placed along one line?")),
        lambda: asn((f"${AB} = {BA}$ бол $A$ ба $B$ нь нэг цэг.", f"If ${AB} = {BA}$, then $A$ and $B$ are the same point."), "always",
                    ("зөвхөн координатын эх дээр", "only at the origin"),
                    (f"${BA} = -{AB}$. Вектор эсрэг вектортойгоо тэнцүү бол хоёр координат нь $0$, өөрөөр хэлбэл $A$ ба $B$ давхцана.", f"${BA} = -{AB}$. A vector equal to its opposite has both components $0$, so $A$ and $B$ coincide."),
                    ("Урт нь тэгээс ялгаатай сумыг эсрэг тийш эргүүлбэл өмнөх сумтайгаа тэнцүү байх уу?", "Is an arrow whose length is not zero ever equal to the same arrow turned round?"),
                    (f"${AB}$ ба ${BA}$ векторуудын чиглэлийг жишээрэй.", f"Compare the directions of ${AB}$ and ${BA}$.")),
        lambda: asn((f"$ABC$ гурвалжинд ${AB} = {BC}$.", f"In triangle $ABC$ we have ${AB} = {BC}$."), "never",
                    ("зөвхөн адил хажуут гурвалжинд", "only in an isosceles triangle"),
                    ("Тэнцүү векторууд ижил чиглэлтэй тул $A$, $B$, $C$ нэг шулуун дээр байх болно. Тэгвэл гурвалжин үүсэхгүй.", "Equal vectors have the same direction, so $A$, $B$, $C$ would lie on one line. Then there is no triangle."),
                    ("Энд талуудын урт биш, векторууд тэнцүү гэж байна. Чиглэлийг нь ч шалгаарай.", "The statement is about vectors, not about the lengths of the sides. Check the directions too."),
                    ("Хоёр вектор тэнцүү байхад урт нь ижил байх нь хангалттай юу?", "Is it enough for equal vectors to have the same length?")),
    ][i]()


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Векторын координат", "The components of a vector"),
         ("Эхний координат хэвтээ, хоёр дахь нь босоо шилжилтийг тэмдэгтэй нь хэлнэ.", "The first component is the horizontal move, the second the vertical one, each with its sign."),
         ("Векторын координатыг зураг, хүснэгт, өгүүлбэрээс олж, цэгийн координаттай холбоно.", "Find components from a figure, a table or a story and link them with the coordinates of points."),
         ("$A(x_1,\\ y_1)$, $B(x_2,\\ y_2)$ бол $\\overrightarrow{AB} = (x_2 - x_1,\\ y_2 - y_1)$. Координатууд нь тус тусдаа тэнцүү бол векторууд тэнцүү.", "For $A(x_1,\\ y_1)$ and $B(x_2,\\ y_2)$, $\\overrightarrow{AB} = (x_2 - x_1,\\ y_2 - y_1)$. Vectors are equal when both components agree."))


@B.kind("figure", 1, [((1, 6), (6, 2), 1, "A", (-3, 7)), ((7, 5), (2, 2), 2, "B", (4, -1)), ((2, 1), (6, 6), 5, "B", (10, 15))])
def _(a, b, u, given, k):
    sq = (b[0] - a[0], b[1] - a[1])
    d = (sq[0] * u, sq[1] * u)
    e = 1 if given == "A" else -1
    r = (k[0] + e * d[0], k[1] + e * d[1])
    ask = "B" if given == "A" else "A"
    op = "+" if e > 0 else "-"
    calc = f"{vc(f'{k[0]} {op} {b_(d[0])}', f'{k[1]} {op} {b_(d[1])}')} = {vc(*r)}"
    return P(f"Зурагт $A$, $B$ цэгийг өгчээ. Тэнхлэгүүдийг зураагүй: $x$ тэнхлэг баруун тийш, $y$ тэнхлэг дээш чиглэнэ. Нэг нүдний талын урт ${u}$ нэгж. ${given}{vc(*k)}$ бол ${ask}$ цэгийн координатыг олоорой.",
             f"The figure shows the points $A$ and $B$. The axes are not drawn: the $x$-axis points to the right and the $y$-axis up. The side of one square is ${u}$ {'unit' if u == 1 else 'units'} long. If ${given}{vc(*k)}$, find the coordinates of ${ask}$.", V(*r),
             [(V(k[0] - e * d[0], k[1] - e * d[1]), "reversed", ("Векторыг эсрэг зүгт явжээ.", "The vector was followed the wrong way.")),
              *([(V(k[0] + e * sq[0], k[1] + e * sq[1]), "scale", (f"Нүдийг тоолсон боловч нэг нүд ${u}$ нэгж гэдгийг тооцоогүй байна.", f"The squares were counted, but each side stands for ${u}$ units."))] if u > 1 else []),
              (V(r[0], k[1] - e * d[1]), "sign", ("Дээш явах уу, доош явах уу гэдгийг шалгаарай.", "Check whether you move up or down.")),
              (V(k[0] - e * d[0], r[1]), "sign", ("Баруун, зүүн тийш хөдлөх чиглэлийг шалгаарай.", "Check whether you move to the right or to the left.")), (V(*d), "vector-is-point", (f"Энэ бол ${ov('AB')}$ векторын координат.", f"Those are the components of ${ov('AB')}$."))],
             (f"Зургаас ${ov('AB')} = {vc(*d)}$. ${ask}$ цэг: ${calc}$.", f"From the figure ${ov('AB')} = {vc(*d)}$. The point ${ask}$: ${calc}$."),
             (f"Эхлээд ${ov('AB')}$ векторыг нүд тоолж олоорой.", f"First find ${ov('AB')}$ by counting squares."),
             [f"Eq({r[i]} - ({k[i]}), {e * d[i]})" for i in (0, 1)],
             fig=plane(x=(0, 8), y=(0, 7), bare=True, points=[(*a, "A"), (*b, "B")]))


@B.kind("reverse", 2, [(("k", 2), (7, "m"), (1, "m"), (5, "3m"), 1, (3, -2)), ((2, "k"), ("m", 5), ("k", 1), (6, "k"), 1, (3, 5)), ((1, "k"), ("k", 4), ("m", 3), (5, "2k"), -1, (-1, 3))])
def _(a, b, c, d, e, r):
    k, m = sp.symbols("k m")

    def f(t):
        return {"k": k, "m": m, "3m": 3 * m, "2k": 2 * k}[t] if isinstance(t, str) else sp.Integer(t)
    ab, cd = [f(b[i]) - f(a[i]) for i in (0, 1)], [f(d[i]) - f(c[i]) for i in (0, 1)]
    sol = sp.solve([ab[i] - e * cd[i] for i in (0, 1)], [k, m], dict=True)
    assert sol == [{k: r[0], m: r[1]}], sol
    bad = sp.solve([ab[i] + e * cd[i] for i in (0, 1)], [k, m], dict=True)
    con = f"{ov('AB')} = {'-' if e < 0 else ''}{ov('CD')}"

    def tx(x):
        """7 - k, not -k + 7."""
        c0, rest = x.as_coeff_Add()
        return sp.latex(x) if c0 == 0 or not sp.latex(rest).startswith("-") else f"{c0} {sp.latex(rest).replace('-', '- ', 1)}"
    A_, C_ = vc(tx(ab[0]), tx(ab[1])), vc(tx(cd[0]), tx(cd[1]))
    val = {k: r[0], m: r[1]}
    return P(f"$A{vc(*a)}$, $B{vc(*b)}$, $C{vc(*c)}$, $D{vc(*d)}$ цэгүүдийн хувьд ${con}$. $(k,\\ m)$ хосыг олоорой.", f"For the points $A{vc(*a)}$, $B{vc(*b)}$, $C{vc(*c)}$, $D{vc(*d)}$ we have ${con}$. Find the pair $(k,\\ m)$.", V(*r),
             [(V(r[1], r[0]), "swapped", ("Хосын дарааллыг шалгаарай: эхэнд нь $k$, дараа нь $m$.", "Check the order of the pair: first $k$, then $m$.")), *([(V(bad[0][k], bad[0][m]), "direction", ("Векторуудын нэгийг эсрэг чиглэлтэй авчээ.", "One of the vectors was taken with the opposite direction."))] if bad else []),
              (V(r[0], -r[1]), "sign"), (V(-r[0], r[1]), "sign"), (V(r[0], r[1] + 2), "arith")],
             (f"${ov('AB')} = {A_}$, ${ov('CD')} = {C_}$. Координатуудыг тус тусад нь тэгшитгэвэл $k = {r[0]}$, $m = {r[1]}$.", f"${ov('AB')} = {A_}$, ${ov('CD')} = {C_}$. Comparing the components gives $k = {r[0]}$, $m = {r[1]}$."),
             ("Векторуудын хоорондох нэг нөхцөл хоёр тэгшитгэл өгнө: координат бүрээс нэг.", "One condition on vectors gives two equations, one for each component."),
             [f"Eq({ab[i].subs(val)}, ({e})*({cd[i].subs(val)}))" for i in (0, 1)])


_DIR = {"E": ((1, 0), "зүүн", "east"), "W": ((-1, 0), "баруун", "west"), "N": ((0, 1), "хойд", "north"), "S": ((0, -1), "өмнө", "south")}


@B.kind("modelling", 2, [((3, -5), "S", "E"), ((-4, 7), "N", "W"), ((-6, -2), "S", "W")])
def _(v, x, y):
    r = tuple(v[0] * _DIR[k][0][0] + v[1] * _DIR[k][0][1] for k in (x, y))
    assert tuple(r[0] * _DIR[x][0][i] + r[1] * _DIR[y][0][i] for i in (0, 1)) == v
    w = (f"${abs(v[0])}$ нэгж {'зүүн' if v[0] > 0 else 'баруун'}, ${abs(v[1])}$ нэгж {'хойд' if v[1] > 0 else 'өмнө'} зүг рүү", f"${abs(v[0])}$ units to the {'east' if v[0] > 0 else 'west'} and ${abs(v[1])}$ units to the {'north' if v[1] > 0 else 'south'}")
    return P(f"Батын газрын зураг дээр $x$ тэнхлэг зүүн, $y$ тэнхлэг хойд зүг рүү чиглэдэг. Нэг шилжилтийг тэр ${vc(*v)}$ гэж бичжээ. Дуламын газрын зураг дээр $x$ тэнхлэг {_DIR[x][1]}, $y$ тэнхлэг {_DIR[y][1]} зүг рүү чиглэдэг. Нэгжүүд нь ижил. Дулам энэ шилжилтийг ямар координаттай вектороор бичих вэ?",
             f"On Bat's map the $x$-axis points east and the $y$-axis north. He writes a displacement as ${vc(*v)}$. On Dulam's map the $x$-axis points {_DIR[x][2]} and the $y$-axis {_DIR[y][2]}. The units are the same. With what components does Dulam write the same displacement?", V(*r),
             [(V(*v), "same-numbers", ("Шилжилт нь ижил, харин тэнхлэгүүд өөр тул координат өөрчлөгдөнө.", "The displacement is the same, but the axes are different, so the components change.")), (V(v[1], v[0]), "swapped", ("Координатуудын байрыг сольсон ч шинэ тэнхлэгүүдийн чиглэлийг тооцоогүй байна.", "The components were swapped, but the directions of the new axes were not taken into account.")),
              (V(-r[0], -r[1]), "opposite"), (V(r[1], r[0]), "axes-swapped", ("Дуламын хоёр тэнхлэгийг сольж авчээ.", "Dulam's two axes were taken the wrong way round.")), (V(-r[0], r[1]), "sign")],
             (f"Шилжилт нь {w[0]}. Дуламын тэнхлэгүүдээр энэ нь ${vc(*r)}$.", f"The displacement goes {w[1]}. Along Dulam's axes this is ${vc(*r)}$."),
             ("Эхлээд шилжилтийг тэнхлэг хэрэглэлгүй, зүг чигээр нь хэлээрэй.", "First describe the displacement by compass directions, without any axes."),
             [f"Eq(({r[0]})*({_DIR[x][0][i]}) + ({r[1]})*({_DIR[y][0][i]}), {v[i]})" for i in (0, 1)])


@B.kind("reverse", 2, [((1, -3), (2, 1), -1, 1), ((2, 6), (1, -4), 1, -1), ((-1, 5), (1, -8), -1, -1)])
def _(p, q, sx, sy):
    k = sp.Symbol("k", real=True)
    lo, hi = sorted((Q(-p[1], p[0]), Q(-q[1], q[0])))
    assert sp.Interval.open(lo, hi) == sp.And(sx * (p[0] * k + p[1]) > 0, sy * (q[0] * k + q[1]) > 0).as_set()

    def f(c):
        return f"{c[1]} - k" if c[0] == -1 else f"{'' if c[0] == 1 else c[0]}k {sg(c[1])}"

    def ie(c, t):
        return f"{f(c)} {'>' if t > 0 else '<'} 0"
    dr = {(-1, 1): ("зүүн дээш", "to the left and up"), (1, -1): ("баруун доош", "to the right and down"), (-1, -1): ("зүүн доош", "to the left and down")}[(sx, sy)]
    mid = (lo + hi) / 2
    return P(f"${vc(f(p), f(q))}$ вектор {dr[0]} чиглэнэ. $x$ тэнхлэг баруун тийш, $y$ тэнхлэг дээш чиглэдэг. $k$-гийн авч болох бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The vector ${vc(f(p), f(q))}$ points {dr[1]}. The $x$-axis points to the right and the $y$-axis up. Write all possible values of $k$ as a double inequality.", f"${rat(lo)} < k < {rat(hi)}$",
             [(f"$k < {rat(hi)}$", "half-condition"), (f"$k > {rat(lo)}$", "half-condition"), (f"${rat(-hi)} < k < {rat(-lo)}$", "sign", ("Гишүүнийг нөгөө тал руу шилжүүлэхэд тэмдэг нь солигдоно.", "A term changes its sign when it is moved to the other side.")), (f"$k < {rat(lo)}$", "half-condition")],
             (f"${ie(p, sx)}$ ба ${ie(q, sy)}$. Хоёулаа биелэх утгууд: ${rat(lo)} < k < {rat(hi)}$.", f"${ie(p, sx)}$ and ${ie(q, sy)}$. Both hold for ${rat(lo)} < k < {rat(hi)}$."),
             ("Чиглэлээс координат бүрийн тэмдгийг мэднэ.", "The direction tells you the sign of each component."),
             [f"({p[0]}*{S(mid)} + ({p[1]}))*({sx}) > 0", f"({q[0]}*{S(mid)} + ({q[1]}))*({sy}) > 0", *[f"Eq(({p[0]}*{S(t)} + ({p[1]}))*({q[0]}*{S(t)} + ({q[1]})), 0)" for t in (lo, hi)]])


def steady(show):
    """The numbers of the records whose removal leaves a steady motion."""
    out = []
    for i in range(len(show)):
        g = [j for j in range(len(show)) if j != i]
        u = [Q(show[g[1]][m] - show[g[0]][m], g[1] - g[0]) for m in (0, 1)]
        if all(show[j][m] == show[g[0]][m] + u[m] * (j - g[0]) for j in g for m in (0, 1)):
            out.append(i)
    return out


@B.kind("find-the-mistake", 2, [((-7, 10), (3, -4), 3, (1, -2)), ((12, -5), (-5, 2), 2, (2, 1)), ((4, 3), (-2, -6), 4, (-4, -19))])
def _(p, s, t, rec):
    pos = [(p[0] + s[0] * i, p[1] + s[1] * i) for i in range(6)]
    r = pos[t]
    show = pos[:t] + [rec] + pos[t + 1:]
    assert steady(show) == [t]
    rows = [[f"${i}$", V(*q)] for i, q in enumerate(show)]
    return P("Дрон минут бүрд яг ижил вектороор шилжсэн. Хүснэгтэд байрлалыг нь тэмдэглэжээ. Нэг минутын байрлалыг буруу бичсэн байна. Тэр минутын зөв байрлалыг олоорой." + table(["Минут", "Байрлал"], rows),
             "Every minute a drone moved by exactly the same vector. The table records its position. The position at one minute is written wrongly. Find the correct position at that minute." + table(["Minute", "Position"], rows), V(*r),
             [(V(*rec), "wrong-record", ("Энэ бол хүснэгтэд буруу бичсэн байрлал.", "That is the position written wrongly in the table.")), (V(*s), "vector-is-point", ("Энэ бол нэг минутын шилжилтийн вектор.", "That is the displacement in one minute.")), (V(*pos[t + 1]), "off-by-one", ("Энэ бол дараагийн минутын байрлал.", "That is the position one minute later.")), (V(r[0], -r[1]), "sign")],
             (f"Зөв мөрүүдээс нэг минутын шилжилт ${vc(*s)}$. Буруу бичсэн нь ${t}$ минутын байрлал: ${step(p, t, s)} = {vc(*r)}$ байх ёстой.", f"The correct rows give the displacement ${vc(*s)}$ in one minute. The wrong record is at minute ${t}$: it must be ${step(p, t, s)} = {vc(*r)}$."),
             ("Дараалсан хоёр байрлалын хоорондох вектор бүрийг олоорой. Таарахгүй векторууд ямар минуттай холбоотой вэ?", "Find the vector between every two positions in a row. What minute do the odd ones share?"),
             [f"Eq({r[m]} - ({pos[t-1][m]}), {pos[t+1][m]} - ({r[m]}))" for m in (0, 1)])


@B.kind("multi-step", 3, [((4, -3), "x", (1, -9), (2, 0)), ((3, 5), "y", (-1, 6), (0, -2)), ((-2, -6), "line", (2, 0), (3, 6))])
def _(v, start, l, r):
    m, c = l
    e = (r[0] + v[0], r[1] + v[1])
    a, x = sp.symbols("a x")
    st = {"x": (a, sp.Integer(0)), "y": (sp.Integer(0), a), "line": (a, m * a + c)}[start]
    en = (st[0] + v[0], st[1] + v[1])
    rhs = sp.expand(m * en[0] + c) if start != "line" else sp.Integer(0)
    sol = sp.solve(en[1] - rhs, a)
    assert len(sol) == 1 and tuple(t.subs(a, sol[0]) for t in st) == r

    def lt(t):
        k0, rest = sp.expand(t).as_coeff_Add()
        return sp.latex(sp.expand(t)) if k0 == 0 or not sp.latex(rest).startswith("-") else f"{k0} {sp.latex(rest).replace('-', '- ', 1)}"
    where = {"x": ("эхлэл нь $x$ тэнхлэг дээр, төгсгөл нь зурагт өгсөн $l$ шулуун дээр", "its start is on the $x$-axis and its end on the line $l$ in the figure"),
             "y": ("эхлэл нь $y$ тэнхлэг дээр, төгсгөл нь зурагт өгсөн $l$ шулуун дээр", "its start is on the $y$-axis and its end on the line $l$ in the figure"),
             "line": ("төгсгөл нь $x$ тэнхлэг дээр, эхлэл нь зурагт өгсөн $l$ шулуун дээр", "its end is on the $x$-axis and its start on the line $l$ in the figure")}[start]
    ln_ = lt(m * x + c)
    rng = {"x": dict(x=(-2, 11), y=(-9, 3)), "y": dict(x=(-4, 8), y=(-4, 8)), "line": dict(x=(-4, 8), y=(-4, 8))}[start]
    S0, E0, eq = vc(lt(st[0]), lt(st[1])), vc(lt(en[0]), lt(en[1])), f"{lt(en[1])} = {lt(rhs)}"
    return P(f"${vc(*v)}$ векторыг эргүүлэлгүй зөөж, {where[0]} байхаар байрлуулав. Энэ байрлал дахь эхлэлийн цэгийн координатыг олоорой.", f"The vector ${vc(*v)}$ is moved without turning until {where[1]}. Find the coordinates of its start in this position.", V(*r),
             [(V(*e), "end-not-start", ("Энэ бол векторын төгсгөл. Эхлэлийг нь асуусан.", "That is the end of the vector. The question asks for the start.")), (V(-r[0], -r[1]), "sign"), (V(r[1], r[0]), "swapped"), (V(r[0] + 1, r[1] + 1), "check-back")],
             (f"$l$ шулууны тэгшитгэл $y = {ln_}$. Эхлэл ${S0}$ бол төгсгөл ${E0}$. ${eq}$ тул $a = {sol[0]}$, эхлэл нь ${vc(*r)}$.", f"The line $l$ is $y = {ln_}$. If the start is ${S0}$, the end is ${E0}$. ${eq}$ gives $a = {sol[0]}$, so the start is ${vc(*r)}$."),
             ("Эхлэлийн мэдэгдэхгүй $x$ эсвэл $y$ координатыг $a$ гээд төгсгөлийг нь $a$-аар бичээрэй.", "Call the unknown $x$ or $y$ coordinate of the start $a$ and write the end in terms of $a$."),
             ([f"Eq({e[1]}, {m}*({e[0]}) + ({c}))", f"Eq({r[1] if start == 'x' else r[0]}, 0)"] if start != "line" else [f"Eq({r[1]}, {m}*({r[0]}) + ({c}))", f"Eq({e[1]}, 0)"]),
             fig=plane(**rng, lines=[(m, c, "l")]))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Векторын урт", "The length of a vector"),
         ("Уртыг хэвтээ ба босоо шилжилтээс Пифагорын теоремоор олно.", "The length comes from the horizontal and the vertical move by the Pythagorean theorem."),
         ("Векторын уртыг олж, уртын нөхцөлөөс координатыг нь олно.", "Find the length of a vector and get components back from a condition on the length."),
         ("$|(x,\\ y)| = \\sqrt{x^2 + y^2}$. Уртын тухай нөхцөлийг квадрат зэрэгт дэвшүүлж бичвэл хялбар.", "$|(x,\\ y)| = \\sqrt{x^2 + y^2}$. A condition on lengths is easiest to write with squares."))


@C.kind("figure", 1, [((20, 30), (1, 4), (5, 2)), ((40, 25), (4, 1), (1, 3)), ((30, 20), (0, 0), (5, 4))])
def _(t, a, b):
    w, h = t
    dx, dy = abs(b[0] - a[0]), abs(b[1] - a[1])
    X, Y = dx * w, dy * h
    r = ln(X, Y)
    assert r.is_Integer
    k, p, ob = 1 / 30, {}, []
    for i in range(7):
        p[f"v{i}"], p[f"w{i}"] = (i * w * k, 0), (i * w * k, 5 * h * k)
        ob.append(seg(f"v{i}", f"w{i}", color="var(--fg-3)"))
    for j in range(6):
        p[f"g{j}"], p[f"h{j}"] = (0, j * h * k), (6 * w * k, j * h * k)
        ob.append(seg(f"g{j}", f"h{j}", color="var(--fg-3)"))
    p["A"], p["B"] = (a[0] * w * k, a[1] * h * k), (b[0] * w * k, b[1] * h * k)
    ob += garrow(p, "A", "B", color="accent")

    def cm(v):
        return f"${v}$ см", f"${v}$ cm"
    rt = f"\\sqrt{{{X}^2 + {Y}^2}} = {r}"
    return P(f"Ханыг ${w}$ см өргөн, ${h}$ см өндөр ижил тэгш өнцөгт хавтангаар бүрсэн. Зурагт ханын нэг хэсгийг үзүүлжээ. ${ov('AB')}$ векторын урт хэдэн см вэ?", f"A wall is covered with equal rectangular tiles ${w}$ cm wide and ${h}$ cm high. The figure shows a part of the wall. How many cm long is the vector ${ov('AB')}$?", cm(r),
             [(cm(X + Y), "added-lengths"), (cm(abs(X - Y)), "subtracted", ("Хоёр шилжилтийг хасжээ. Квадратуудыг нь нэмж язгуур гаргана.", "The two moves were subtracted. Add their squares and take the root.")), (cm(r + 10), "arith")],
             (f"Хэвтээ шилжилт ${dx} \\cdot {w} = {X}$ см, босоо шилжилт ${dy} \\cdot {h} = {Y}$ см. Урт нь ${rt}$ см.", f"The horizontal move is ${dx} \\cdot {w} = {X}$ cm and the vertical one ${dy} \\cdot {h} = {Y}$ cm. The length is ${rt}$ cm."),
             ("Хөндлөн хэдэн хавтан, босоо хэдэн хавтан явж байгааг тоолоод сантиметрт шилжүүлээрэй.", "Count the tiles across and up or down, then turn them into centimetres."),
             [f"Eq(sqrt(({dx}*{w})**2 + ({dy}*{h})**2), {r})"], fig=geo_fig(p, ob, show=("A", "B"), height=190))


@C.kind("figure", 2, [((1, 0), (3, 1), 1), ((1, 0), (2, 1), 2), ((0, 0), (3, 2), 1)])
def _(a, v, s):
    def f(i, j):
        return i + j / 2, j * r3 / 2
    cols, rows = 5, 3
    p, ob = {}, []

    def edge(u, w, c, d):
        p[u], p[w] = f(*c), f(*d)
        ob.append(seg(u, w, color="var(--fg-3)"))
    for j in range(rows + 1):
        edge(f"l{j}", f"r{j}", (0, j), (cols, j))
    for i in range(cols + 1):
        edge(f"b{i}", f"t{i}", (i, 0), (i, rows))
    for d in range(1, cols + rows):
        q = [(i, d - i) for i in range(cols + 1) if 0 <= d - i <= rows]
        edge(f"c{d}", f"d{d}", q[0], q[-1])
    p["A"], p["B"] = f(*a), f(a[0] + v[0], a[1] + v[1])
    ob += garrow(p, "A", "B", color="accent")
    X, Y = Q(2 * v[0] + v[1], 2) * s, sp.sqrt(3) * Q(v[1], 2) * s
    r = ln(X, Y)
    assert abs(float(r) - s * math.dist(p["A"], p["B"])) < 1e-9 and r == s * sp.sqrt(v[0] ** 2 + v[0] * v[1] + v[1] ** 2)

    def cm(x):
        return f"{n(x)} см", f"{n(x)} cm"
    rt = f"\\sqrt{{{ex(X**2)} + {ex(Y**2)}}} = {ex(r)}"
    return P(f"Зурагт ${s}$ см талтай зөв гурвалжнуудаар хавтгайг бүрхжээ. ${ov('AB')}$ векторын уртыг яг утгаар олоорой.", f"The figure shows a plane covered with equilateral triangles of side ${s}$ cm. Find the exact length of the vector ${ov('AB')}$.", cm(r),
             [(cm(s * (v[0] + v[1])), "path", ("Энэ бол гурвалжнуудын талыг дагаж явсан замын урт. Вектор шулуун явна.", "That is the length of a path along the sides of the triangles. The vector goes straight.")),
              (cm(s * sp.sqrt(v[0]**2 + v[1]**2)), "not-right-angle", ("Талууд хоорондоо тэгш өнцөг үүсгэхгүй. Пифагорын теоремд хэвтээ ба босоо катет хэрэгтэй.", "The sides of the triangles do not meet at right angles. The Pythagorean theorem needs a horizontal and a vertical leg.")),
              (cm(s * sp.sqrt(v[0]**2 - v[0] * v[1] + v[1]**2)), "wrong-side", ("Хэвтээ катетыг олохдоо хагас талыг нэмэхийн оронд хасжээ.", "The half side was subtracted instead of added when finding the horizontal leg."))],
             (f"Гурвалжны өндөр талынхаа $\\frac{{\\sqrt{{3}}}}{{2}}$ хэсэгтэй тэнцүү. Хэвтээ шилжилт ${ex(X)}$ см, босоо шилжилт ${ex(Y)}$ см. Урт нь ${rt}$ см.", f"The height of a triangle is $\\frac{{\\sqrt{{3}}}}{{2}}$ of its side. The horizontal move is ${ex(X)}$ cm and the vertical one ${ex(Y)}$ cm. The length is ${rt}$ cm."),
             ("Вектороор хэвтээ, босоо катеттай тэгш өнцөгт гурвалжин байгуулаарай. Зөв гурвалжны өндөр хэрэг болно.", "Build a right triangle with a horizontal and a vertical leg on the vector. The height of an equilateral triangle helps."),
             [z(r ** 2, X ** 2 + Y ** 2), z(Y ** 2, Q(3, 4) * (s * v[1]) ** 2)], fig=geo_fig(p, ob, show=("A", "B"), height=180))


@C.kind("multi-step", 2, [(25, 12), (13, 8), (65, 16)])
def _(q, k):
    L_ = [(a, b) for a in range(-9, 10) for b in range(-9, 10) if a * a + b * b == q]
    assert len(L_) == k
    base = sorted({tuple(sorted((abs(a), abs(b)))) for a, b in L_})
    bs = ", ".join(f"${q} = {b}^2 + {a}^2$" for a, b in base)
    lt = ex(sp.sqrt(q))
    return P(f"Хоёр координат нь бүхэл тоо, урт нь ${lt}$ байх хэдэн ялгаатай вектор байх вэ?", f"How many different vectors have length ${lt}$ and two integer components?", n(k),
             [(n(sum(1 for a, b in L_ if a >= 0 and b >= 0)), "signs-lost", ("Координатууд сөрөг ч байж болно.", "The components may be negative too.")), (f"${k // 2}$", "half-lost", ("Зарим векторыг орхижээ. Тэмдэг ба координатуудын дарааллыг өөрчилж үзээрэй.", "Some vectors were left out. Try changing the signs and the order of the components.")), (f"${len(base)}$", "only-sums", ("Энэ бол хоёр квадратын нийлбэрт задлах аргын тоо. Тэмдэг, дарааллыг нь тооцоорой.", "That is the number of ways to split into two squares. Count the signs and the order too.")), *others(k, k + 4)],
             (f"{bs}. Тэмдэг ба дарааллыг тооцвол ${k}$ вектор.", f"{bs}. With all signs and both orders there are ${k}$ vectors."),
             (f"Нийлбэр нь ${q}$ болох хоёр бүтэн квадратыг хайгаарай. Нэг нь $0$ байж ч болно.", f"Look for two square numbers that add up to ${q}$. One of them may be $0$."),
             [f"Eq({len(L_)}, {k})", *[f"Eq({a}**2 + {b}**2, {q})" for a, b in base]])


@C.kind("reverse", 2, [(((1, 0), (0, 1)), ((1, -2), (0, 5)), 7), (((1, 3), (0, 2)), ((1, -1), (0, 6)), 3), (((-1, 1), (0, -4)), ((1, 5), (0, 2)), -1)])
def _(u, v, r):
    k = sp.Symbol("k")
    e = [[c[0] * k + c[1] for c in w] for w in (u, v)]
    q = [sp.expand(w[0] ** 2 + w[1] ** 2) for w in e]
    assert sp.solve(q[0] - q[1], k) == [r]

    def t(w):
        return vc(*["k" if c == (1, 0) else f"{c[1]} - k" if c[0] == -1 else f"k {sg(c[1])}" if c[0] else str(c[1]) for c in w])
    l0, l1 = q[0] - k ** 2, q[1] - k ** 2
    length = ln(*[sp.sympify(x).subs(k, r) for x in e[0]])
    eq, eq1 = f"{sp.latex(q[0])} = {sp.latex(q[1])}", f"{sp.latex(l0)} = {sp.latex(l1)}"
    return P(f"${t(u)}$ ба ${t(v)}$ векторууд ижил урттай. $k$-г олоорой.", f"The vectors ${t(u)}$ and ${t(v)}$ have the same length. Find $k$.", n(r),
             [(n(-r), "sign", ("Хаалт нээхдээ эсвэл гишүүн шилжүүлэхдээ тэмдэг алджээ.", "A sign was lost when opening the brackets or moving a term.")), (n(r + 1), "check-back"), (n(r - 2), "check-back"), (n(2 * r), "check-back")],
             (f"Уртын квадратууд тэнцүү: ${eq}$. $k^2$ гишүүд хасагдаж, ${eq1}$, $k = {r}$. Хоёр вектор хоёулаа ${ex(length)}$ урттай.", f"The squares of the lengths are equal: ${eq}$. The terms $k^2$ cancel, ${eq1}$ and $k = {r}$. Both vectors have length ${ex(length)}$."),
             ("Уртуудын квадратыг тэнцүүлээрэй. $k^2$ гишүүд юу болох вэ?", "Set the squares of the lengths equal. What happens to the terms $k^2$?"),
             [f"Eq({q[0].subs(k, r)}, {q[1].subs(k, r)})"])


@C.kind("reverse", 2, [(10, "y", ">", 6), (13, "x", "<", -5), (5, "x", "b", (3, 4))])
def _(L_, given, how, b):
    ask = "x" if given == "y" else "y"
    if how == "b":
        lo, hi = Q(sp.sqrt(L_**2 - b[1]**2)), Q(sp.sqrt(L_**2 - b[0]**2))
        cond = f"${b[0]} \\le {given} \\le {b[1]}$, ${ask} > 0$"
        why = (f"${ask}^2 = {L_*L_} - {given}^2$. ${given} = {b[0]}$ үед ${ask} = {hi}$, ${given} = {b[1]}$ үед ${ask} = {lo}$. Иймд ${lo} \\le {ask} \\le {hi}$.", f"${ask}^2 = {L_*L_} - {given}^2$. For ${given} = {b[0]}$ we get ${ask} = {hi}$, and for ${given} = {b[1]}$ we get ${ask} = {lo}$. Hence ${lo} \\le {ask} \\le {hi}$.")
        wrong = [(f"$-{hi} \\le {ask} \\le {hi}$", "too-wide", (f"${given} \\le {b[1]}$, мөн ${ask} > 0$ гэдгийг тооцоогүй байна.", f"It was not used that ${given} \\le {b[1]}$ and ${ask} > 0$.")), (f"${ask} \\le {hi}$", "half-condition"), (f"${ask} \\ge {lo}$", "half-condition")]
        bound = [f"Eq({lo}**2 + {b[1]}**2, {L_**2})", f"Eq({hi}**2 + {b[0]}**2, {L_**2})"]
    else:
        hi = Q(sp.sqrt(L_**2 - b * b))
        lo, d = -hi, L_ - abs(b)
        cond = f"${given} {'\\ge' if how == '>' else '\\le'} {b}$"
        why = tuple(f"${given}^2 \\ge {b*b}${w} ${ask}^2 \\le {L_*L_} - {b*b} = {hi*hi}$. {x} ${lo} \\le {ask} \\le {hi}$." for w, x in ((" тул", "Иймд"), (", so", "Hence")))
        wrong = [(f"${ask} \\le {hi}$", "half", ("Сөрөг талын хязгаарыг орхижээ.", "The limit on the negative side is missing.")), (f"$0 \\le {ask} \\le {hi}$", "negative-lost", ("Энэ координат сөрөг ч байж болно.", "This component may be negative too.")), (f"$-{d} \\le {ask} \\le {d}$", "added-lengths"), (f"$-{L_} \\le {ask} \\le {L_}$", "condition-lost", (f"${given}$-ийн нөхцөлийг ашиглаагүй байна.", f"The condition on ${given}$ was not used."))]
        bound = [f"Eq({hi}**2 + ({b})**2, {L_**2})"]
    seen = []
    for i in range(4000):  # sampled on the circle itself
        a = 2 * math.pi * i / 4000
        p, q = L_ * math.cos(a), L_ * math.sin(a)
        g, o = (q, p) if given == "y" else (p, q)
        if g >= b if how == ">" else g <= b if how == "<" else b[0] <= g <= b[1] and o > 0:
            seen.append(o)
    assert abs(min(seen) - lo) < .03 and abs(max(seen) - hi) < .03
    return P(f"$\\vec{{v}} = (x,\\ y)$ векторын урт ${L_}$ бөгөөд {cond}. ${ask}$-ийн авч болох бүх утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The vector $\\vec{{v}} = (x,\\ y)$ has length ${L_}$, and {cond}. Write all possible values of ${ask}$ as a double inequality.", f"${lo} \\le {ask} \\le {hi}$", wrong, why,
             ("Урт нь тогтмол үед нэг координатын хэмжээ өсөхөд нөгөөгийнх яах вэ?", "When the length is fixed and one component grows in size, what happens to the size of the other?"), bound)


@C.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    ab = "|(a,\\ b)|"
    return [
        lambda: asn((f"${ab} = |a| + |b|$.",) * 2, "sometimes", ("зөвхөн тэг векторын хувьд", "only for the zero vector"),
                    (f"$a$, $b$ хоёрын ядаж нэг нь $0$ бол тэнцүү: $|(3,\\ 0)| = 3$. Бусад үед урт нь бага: $|(3,\\ 4)| = 5$, харин $3 + 4 = 7$.", f"They are equal when at least one of $a$ and $b$ is $0$: $|(3,\\ 0)| = 3$. Otherwise the length is smaller: $|(3,\\ 4)| = 5$, but $3 + 4 = 7$."),
                    ("$(3,\\ 4)$ ба $(3,\\ 0)$ векторууд дээр шалгаарай.", "Test it on $(3,\\ 4)$ and $(3,\\ 0)$."), ("Нэг координат нь $0$ байх тохиолдлыг мартаж болохгүй.", "Do not forget the case when one component is $0$.")),
        lambda: asn((f"${ab} \\ge |a|$.",) * 2, "always", ("зөвхөн эерэг координаттай үед", "only for positive components"),
                    ("$a^2 + b^2 \\ge a^2$ тул урт нь $|a|$-аас бага байж чадахгүй. $b = 0$ үед тэнцүү.", "$a^2 + b^2 \\ge a^2$, so the length is never less than $|a|$. They are equal when $b = 0$."),
                    ("Вектор бол гипотенуз, $|a|$ бол катет. Тэмдэг квадратад нөлөөлөхгүй.", "The vector is the hypotenuse and $|a|$ is a leg. The signs do not matter in the squares."), ("Тэгш өнцөгт гурвалжны гипотенуз ба катетыг жишээрэй.", "Compare the hypotenuse and a leg of a right triangle.")),
        lambda: asn((f"${ab} < |b|$.",) * 2, "never", ("зөвхөн сөрөг $b$-гийн хувьд", "only for negative $b$"),
                    ("$a^2 + b^2 \\ge b^2$ тул урт нь $|b|$-ээс бага байж чадахгүй.", "$a^2 + b^2 \\ge b^2$, so the length cannot be less than $|b|$."),
                    ("Квадрат зэрэг сөрөг байдаггүй. $a^2$-ийг нэмэхэд утга багасах уу?", "A square is never negative. Can adding $a^2$ make the value smaller?"), ("$\\sqrt{a^2 + b^2}$ ба $\\sqrt{b^2}$ хоёрыг жишээрэй.", "Compare $\\sqrt{a^2 + b^2}$ and $\\sqrt{b^2}$.")),
    ][i]()


@C.kind("reverse", 3, [((3, -4), 0, 2), ((-4, 1), 1, 3), ((-5, -2), 1, 2)])
def _(v, i, k):
    w = tuple(v[j] * (k if j == i else 1) for j in (0, 1))
    L0, L1 = ln(*v), ln(*w)
    x, y = sp.symbols("x y")
    s = sp.solve([x**2 + y**2 - L0**2, (k*x if i == 0 else x)**2 + (k*y if i == 1 else y)**2 - L1**2], [x, y])
    assert [q for q in s if q[0] * v[0] > 0 and q[1] * v[1] > 0] == [v]
    d = (("баруун" if v[0] > 0 else "зүүн") + (" дээш" if v[1] > 0 else " доош"), "to the " + ("right" if v[0] > 0 else "left") + (" and up" if v[1] > 0 else " and down"))
    c = (("нэгдүгээр", "хоёрдугаар")[i], ("first", "second")[i])
    diff, u, o = L1**2 - L0**2, "xy"[i], "xy"[1 - i]
    e1, e2 = f"x^2 + y^2 = {ex(L0**2)}", (f"{k*k}x^2 + y^2" if i == 0 else f"x^2 + {k*k}y^2") + f" = {ex(L1**2)}"
    tail = f"{k*k-1}{u}^2 = {ex(diff)}"
    return P(f"$\\vec{{v}}$ векторын урт ${ex(L0)}$. Зөвхөн {c[0]} координатыг нь ${k}$ дахин авсан векторын урт ${ex(L1)}$. $x$ тэнхлэг баруун тийш, $y$ тэнхлэг дээш чиглэх бөгөөд $\\vec{{v}}$ {d[0]} чиглэнэ. $\\vec{{v}}$-ийн координатыг бичээрэй.",
             f"The vector $\\vec{{v}}$ has length ${ex(L0)}$. When only its {c[1]} component is multiplied by ${k}$, the new vector has length ${ex(L1)}$. The $x$-axis points to the right and the $y$-axis up, and $\\vec{{v}}$ points {d[1]}. Write the components of $\\vec{{v}}$.", V(*v),
             [(V(*w), "after-change", ("Энэ бол координатыг нь өөрчилсний дараах вектор.", "That is the vector after the change.")), (V(-v[0], -v[1]), "opposite"), (V(v[1], v[0]), "swapped"), (V(v[0], -v[1]), "sign", ("Векторын чиглэлээс координатын тэмдгийг тогтооно.", "The direction decides the signs of the components."))],
             (f"${e1}$, харин ${e2}$. Хасвал ${tail}$, ${u}^2 = {v[i]**2}$, ${o}^2 = {v[1-i]**2}$. Чиглэлээс тэмдгийг нь тогтоовол ${vc(*v)}$.", f"${e1}$ and ${e2}$. Subtracting gives ${tail}$, so ${u}^2 = {v[i]**2}$ and ${o}^2 = {v[1-i]**2}$. The direction gives the signs: ${vc(*v)}$."),
             ("Уртуудын квадратыг бичээд $x^2$ ба $y^2$-ийг үл мэдэгдэгч гэж үзээрэй.", "Write the squares of the lengths and treat $x^2$ and $y^2$ as the unknowns."),
             [z(v[0]**2 + v[1]**2, L0**2), z(w[0]**2 + w[1]**2, L1**2)])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Параллель векторууд", "Parallel vectors"),
         ("$\\vec{u} = k\\vec{v}$ бол векторууд параллель. $k > 0$ үед чиглэл ижил, $k < 0$ үед эсрэг.", "When $\\vec{u} = k\\vec{v}$, the vectors are parallel. For $k > 0$ they have the same direction, for $k < 0$ opposite ones."),
         ("Параллель векторуудыг таньж, үржүүлэгч тоог чиглэлтэй нь тогтооно.", "Recognize parallel vectors and find the multiplier together with the direction."),
         ("$(x_1,\\ y_1)$ ба $(x_2,\\ y_2)$ нь $x_1y_2 = x_2y_1$ үед параллель. Энэ шалгуур чиглэл ижил үү, эсрэг үү гэдгийг хэлэхгүй. Түүнийг координатуудын тэмдгээс харна.", "$(x_1,\\ y_1)$ and $(x_2,\\ y_2)$ are parallel when $x_1y_2 = x_2y_1$. This test does not say whether the directions agree. Look at the signs of the components for that."))


@D.kind("figure", 1, [(8, "AC", 5), (5, "AB", 3), (8, "AB", 7)])
def _(m, v, k):
    L_ = "ABCDEFGH"[:m]
    p = {c: (math.cos(math.radians(270 - 180 / m + 360 / m * i)), math.sin(math.radians(270 - 180 / m + 360 / m * i))) for i, c in enumerate(L_)}
    d = dif(p, *v)
    good = [a + b for a, b in permutations(L_, 2) if a + b != v and abs(dif(p, a, b)[0] * d[1] - dif(p, a, b)[1] * d[0]) < 1e-9]
    # a second way: in a regular polygon chords are parallel when the numbers of their ends have equal sums
    assert len(good) == k == len([1 for a, b in permutations(range(m), 2) if (a + b - L_.index(v[0]) - L_.index(v[1])) % m == 0]) - 1
    seg_ = sorted({"".join(sorted(x)) for x in good + [v]})
    nm, h = ", ".join(f"${x}$" for x in seg_), len(seg_)
    w = {5: ("таван", "pentagon"), 8: ("найман", "octagon")}[m]
    return P(f"Зурагт ${L_}$ зөв {w[0]} өнцөгт өгчээ. Ялгаатай хоёр оройг холбосон бүх сумыг төсөөлөөрэй. Өөр байрлалтай сум бүрийг тусад нь тоолно. ${ov(v)}$ сумаас гадна түүнтэй параллель хэдэн сум байх вэ?",
             f"The figure shows the regular {w[1]} ${L_}$. Imagine every arrow that joins two different vertices. Arrows in different places are counted separately. Besides ${ov(v)}$ itself, how many of these arrows are parallel to it?", n(k),
             [(n(h - 1), "same-direction-only", ("Хэрчим бүрд зөвхөн нэг сум тоолжээ. Эсрэг чиглэлтэй сум ч параллель.", "Only one arrow was counted on each segment. An arrow with the opposite direction is parallel too.")),
              (n(k + 1), "itself", (f"${ov(v)}$ сумыг өөрийг нь ч тоолсон эсэхээ шалгаарай.", f"Check whether you counted ${ov(v)}$ itself.")), *others(k, k - 1)],
             (f"${v}$-тэй параллель хэрчмүүдийг ${v}$-тэй нь хамт бичвэл: {nm}. Хэрчим бүр эсрэг чиглэлтэй хоёр сум өгнө. ${h} \\cdot 2 - 1 = {k}$.", f"The segments parallel to ${v}$, with ${v}$ itself, are {nm}. Each segment gives two arrows with opposite directions. ${h} \\cdot 2 - 1 = {k}$."),
             ("Эхлээд параллель хэрчмүүдийг хайгаарай. Нэг хэрчим дээр хэдэн сум зурж болох вэ?", "First look for the parallel segments. How many arrows can be drawn on one segment?"),
             [f"Eq({len(good)}, {k})"], fig=geo_fig(p, [seg(L_[i], L_[(i + 1) % m]) for i in range(m)], show=L_, height=190))


@D.kind("compare", 2, [((18, -30), 1, (3, -5)), ((-28, 42), -1, (2, -3)), ((-45, -60), 1, (-3, -4))])
def _(v, e, r):
    g = math.gcd(*v)
    best = min(((a, b) for a in range(-60, 61) for b in range(-60, 61) if (a, b) != (0, 0) and a * v[1] == b * v[0] and a * v[0] * e >= 0 and b * v[1] * e >= 0), key=lambda p: p[0]**2 + p[1]**2)
    assert best == r
    q = {6: 2, 14: 2, 15: 3}[g]
    dr = ("ижил", "the same direction as") if e > 0 else ("эсрэг", "the opposite direction to")
    return P(f"Координат нь бүхэл тоо, ${vc(*v)}$ вектортой {dr[0]} чиглэлтэй бүх векторын хамгийн богиныг бичээрэй.", f"Of all vectors with integer components and {dr[1]} ${vc(*v)}$, write the shortest one.", V(*r),
             [(V(-r[0], -r[1]), "opposite", ("Чиглэлийг нь дахин шалгаарай.", "Check the direction again.")), (V(e * v[0] // q, e * v[1] // q), "not-shortest", ("Чиглэл зөв ч координатууд нь цааш хуваагдана.", "The direction is right, but the components can be divided further.")), (V(r[1], r[0]), "swapped"), (V(r[0], -r[1]), "sign")],
             (f"${abs(v[0])}$ ба ${abs(v[1])}$ гэсэн тооны хамгийн их ерөнхий хуваагч ${g}$. Координатуудыг ${e*g}$ гэсэн тоонд хуваавал ${vc(*r)}$.", f"The greatest common divisor of ${abs(v[0])}$ and ${abs(v[1])}$ is ${g}$. Dividing the components by ${e*g}$ gives ${vc(*r)}$."),
             ("Хоёр координатыг ижил эерэг тоонд хуваахад чиглэл хадгалагдана. Хамгийн ихдээ ямар тоонд хуваагдах вэ?", "Dividing both components by the same positive number keeps the direction. How large can that number be?"),
             [f"Eq(({r[0]})*({v[1]}), ({r[1]})*({v[0]}))", f"Eq(gcd({r[0]}, {r[1]}), 1)", f"({r[0]})*({v[0]})*({e}) > 0"])


@D.kind("reverse", 2, [(("k", 4), (9, "k"), -1, 0, -6), (("k", -2), (-8, "k"), 1, 0, -4), (("k - 1", 3), (12, "k - 1"), -1, 1, -5)])
def _(u, v, e, sh, r):
    k = sp.Symbol("k")
    a, b = [[k - sh if isinstance(t, str) else sp.Integer(t) for t in w] for w in (u, v)]
    sols = sorted(sp.solve(a[0] * b[1] - a[1] * b[0], k))

    def val(w, s):
        return tuple(t.subs(k, s) for t in w)
    good = [s for s in sols if val(a, s)[0] * val(b, s)[0] * e > 0]
    assert good == [r] and len(sols) == 2
    o = next(s for s in sols if s != r)
    sq = a[1] * b[0]
    c = {1: ("ижил", "the same direction"), -1: ("эсрэг", "opposite directions")}
    g = "k" if sh == 0 else "(k - 1)"
    A_, B_ = vc(*val(a, r)), vc(*val(b, r))
    return P(f"${vc(*u)}$ ба ${vc(*v)}$ векторууд {c[e][0]} чиглэлтэй. $k$-г олоорой.", f"The vectors ${vc(*u)}$ and ${vc(*v)}$ have {c[e][1]}. Find $k$.", n(r),
             [(n(o), "wrong-direction", (f"Энэ утгад векторууд параллель боловч чиглэл нь {c[-e][0]} болно.", f"For this value the vectors are parallel, but they have {c[-e][1]}.")), (f"$k = {sols[0]},\\ {sols[1]}$", "direction-ignored", ("Хоёр утгад хоёуланд нь параллель. Чиглэлийн нөхцөл нэгийг нь хасна.", "The vectors are parallel for both values. The condition on the direction rules one of them out.")), (n(sq + sh), "root-lost", ("Квадрат язгуур гаргахаа мартжээ.", "The square root was forgotten.")), (n(r - 1), "check-back")],
             (f"Параллель байх нөхцөл: ${g}^2 = {sq}$, $k = {sols[0]}$ эсвэл $k = {sols[1]}$. $k = {r}$ үед ${A_}$ ба ${B_}$ нь {c[e][0]} чиглэлтэй.", f"The condition for parallel vectors: ${g}^2 = {sq}$, so $k = {sols[0]}$ or $k = {sols[1]}$. For $k = {r}$ the vectors ${A_}$ and ${B_}$ have {c[e][1]}."),
             ("Эхлээд параллель байх нөхцөлийг бичээд, дараа нь чиглэлийг шалгаарай.", "Write the condition for parallel vectors first, then check the direction."),
             [f"Eq(({val(a, r)[0]})*({val(b, r)[1]}), ({val(a, r)[1]})*({val(b, r)[0]}))", f"({val(a, r)[0]})*({val(b, r)[0]})*({e}) > 0"])


@D.kind("multi-step", 2, [(("a", "b"), ("b", "a"), -1), (("a", "2b"), ("b", "2a"), -2), (("a", "3a + b"), ("b", "4b"), 3)])
def _(p, q, k):
    a, b = sp.symbols("a b")
    f = {"a": a, "b": b, "2a": 2 * a, "2b": 2 * b, "3a + b": 3 * a + b, "4b": 4 * b}
    d = [f[q[i]] - f[p[i]] for i in (0, 1)]
    assert sp.expand(d[1] - k * d[0]) == 0
    t = {-1: "a - b", -2: "2a - 2b", 3: "3b - 3a"}[k]
    fac = {-1: "-(b - a)", -2: "-2(b - a)", 3: "3(b - a)"}[k]
    return P(f"$a \\ne b$ бөгөөд $A{vc(*p)}$, $B{vc(*q)}$ байг. $a$, $b$-гийн ямар ч ийм утганд ${ov('AB')}$ вектор $(1,\\ k)$ вектортой параллель байна. $k$-г олоорой.", f"Let $a \\ne b$, $A{vc(*p)}$ and $B{vc(*q)}$. For all such values of $a$, $b$ the vector ${ov('AB')}$ is parallel to $(1,\\ k)$. Find $k$.", n(k),
             [(n(-k), "sign", ("$a - b$ ба $b - a$ эсрэг тэмдэгтэй.", "$a - b$ and $b - a$ have opposite signs.")), *([(n(Q(1, k)), "inverted", ("Эхний координатыг хоёр дахид нь хуваажээ. $k$ бол үүний урвуу харьцаа.", "The first component was divided by the second. The number $k$ is the other ratio."))] if abs(k) != 1 else []), (n(0), "check-back"), (n(2 * k), "check-back"), (n(k - 2), "check-back")],
             (f"${ov('AB')} = {vc('b - a', t)}$. ${t} = {fac}$ тул хоёр дахь координат нь эхнийхийг $k$ тоогоор үржүүлсэнтэй тэнцүү бөгөөд $k = {k}$.", f"${ov('AB')} = {vc('b - a', t)}$. Since ${t} = {fac}$, the second component is the first one multiplied by $k$ with $k = {k}$."),
             ("Хоёр дахь координатаас $b - a$ гэсэн үржигдэхүүнийг гаргаарай.", "Take the factor $b - a$ out of the second component."),
             [f"Eq(expand(({sp.sstr(d[1])}) - ({k})*({sp.sstr(d[0])})), 0)"])


@D.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return [
        lambda: asn(("Тэг биш $(a,\\ b)$ ба $(b,\\ a)$ векторууд параллель.", "The nonzero vectors $(a,\\ b)$ and $(b,\\ a)$ are parallel."), "sometimes", ("зөвхөн $a = b$ үед", "only when $a = b$"),
                    ("Нөхцөл нь $a^2 = b^2$. $a = b$ эсвэл $a = -b$ үед параллель, бусад үед параллель биш.", "The condition is $a^2 = b^2$. They are parallel when $a = b$ or $a = -b$, and not otherwise."),
                    ("$(1,\\ 2)$, $(3,\\ 3)$, $(2,\\ -2)$ векторууд дээр шалгаарай.", "Test it on $(1,\\ 2)$, $(3,\\ 3)$ and $(2,\\ -2)$."), ("$x_1y_2 = x_2y_1$ нөхцөлийг бичээрэй.", "Write the condition $x_1y_2 = x_2y_1$.")),
        lambda: asn(("Тэг биш $(a,\\ b)$ ба $(-b,\\ a)$ векторууд параллель.", "The nonzero vectors $(a,\\ b)$ and $(-b,\\ a)$ are parallel."), "never", ("зөвхөн $a = b$ үед", "only when $a = b$"),
                    ("Нөхцөл нь $a^2 = -b^2$, өөрөөр хэлбэл $a^2 + b^2 = 0$. Энэ нь зөвхөн $a = b = 0$ үед биелнэ. Харин векторууд тэг биш.", "The condition is $a^2 = -b^2$, that is, $a^2 + b^2 = 0$. This needs $a = b = 0$, but the vectors are not zero."),
                    ("$(1,\\ 1)$ ба $(-1,\\ 1)$ векторуудыг зурж үзээрэй. Дараа нь нөхцөлийг ерөнхийд нь бичээрэй.", "Draw $(1,\\ 1)$ and $(-1,\\ 1)$. Then write the condition in general."), ("$x_1y_2 = x_2y_1$ нөхцөлийг бичээрэй. Квадратуудын нийлбэр тэг байж болох уу?", "Write the condition $x_1y_2 = x_2y_1$. Can a sum of squares be zero?")),
        lambda: asn(("Параллель хоёр векторын урт тэнцүү бол тэд тэнцүү эсвэл эсрэг векторууд.", "If two parallel vectors have equal lengths, they are equal or opposite."), "always", ("зөвхөн чиглэл нь ижил үед", "only when the directions agree"),
                    ("$\\vec{u} = k\\vec{v}$ ба урт нь тэнцүү бол $|k| = 1$. Иймд $k = 1$ эсвэл $k = -1$.", "If $\\vec{u} = k\\vec{v}$ and the lengths are equal, then $|k| = 1$. So $k = 1$ or $k = -1$."),
                    ("Параллель векторууд ижил эсвэл эсрэг чиглэлтэй байна. Урт нь тэнцүү бол хоёрхон боломж үлдэнэ.", "Parallel vectors have the same or opposite directions. With equal lengths only two cases are left."), ("$\\vec{u} = k\\vec{v}$ гэж бичээд $|k|$-г олоорой.", "Write $\\vec{u} = k\\vec{v}$ and find $|k|$.")),
    ][i]()


@D.kind("reverse", 3, [("y", (1, 0, -4), (1, -2), 2, -2), ("x", (1, 0, -9), (1, -3), 3, -3), ("y", (1, -6, 5), (1, -1), 1, 5)])
def _(ax, q, l, zero, r):
    k = sp.Symbol("k")
    e, g = q[0] * k**2 + q[1] * k + q[2], l[0] * k + l[1]
    rt = sorted(sp.solve(e, k))
    assert set(rt) == {zero, r} and g.subs(k, zero) == 0 and g.subs(k, r) != 0
    u = (sp.latex(e), sp.latex(g)) if ax == "y" else (sp.latex(g), sp.latex(e))
    w = (0, g.subs(k, r)) if ax == "y" else (g.subs(k, r), 0)
    c = ("эхний", "first") if ax == "y" else ("хоёр дахь", "second")
    return P(f"${vc(*u)}$ нь тэг вектор биш бөгөөд ${ax}$ тэнхлэгтэй параллель. $k$-г олоорой.", f"The vector ${vc(*u)}$ is not the zero vector and it is parallel to the ${ax}$-axis. Find $k$.", n(r),
             [(n(zero), "zero-vector", ("Энэ утгад хоёр координат хоёулаа $0$ болж, тэг вектор гарна.", "For this value both components are $0$ and we get the zero vector.")), (f"$k = {rt[0]},\\ {rt[1]}$", "zero-kept", ("Нэг утга нь тэг вектор өгнө. Нөхцөлийг дахин уншаарай.", "One of the values gives the zero vector. Read the condition again.")), (n(0), "check-back"), (n(r - 1), "check-back")],
             (f"${ax}$ тэнхлэгтэй параллель векторын {c[0]} координат $0$. ${sp.latex(e)} = 0$ тул $k = {rt[0]}$ эсвэл $k = {rt[1]}$. $k = {zero}$ бол тэг вектор, $k = {r}$ бол ${vc(*w)}$.", f"A vector parallel to the ${ax}$-axis has its {c[1]} component equal to $0$. ${sp.latex(e)} = 0$ gives $k = {rt[0]}$ or $k = {rt[1]}$. For $k = {zero}$ it is the zero vector, for $k = {r}$ it is ${vc(*w)}$."),
             ("Энэ тэнхлэгтэй параллель векторын нэг координат $0$ байх ёстой. Нөгөө нь $0$ байж болохгүй.", "One component of a vector parallel to this axis must be $0$. The other one must not."),
             [f"Eq({e.subs(k, r)}, 0)", f"Ne({g.subs(k, r)}, 0)", f"Eq({g.subs(k, zero)}, 0)"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Нэг шулуун дээрх цэгүүд", "Points on one line"),
          ("Нэг цэгээс эхэлсэн параллель векторууд нэг шулуун дээр орших цэгүүдийг өгнө.", "Parallel vectors with a common start give points on one line."),
          ("Цэгүүд нэг шулуун дээр байгаа эсэх, ямар дарааллаар байрлахыг вектороор тогтооно.", "Use vectors to decide whether points lie on one line and in what order."),
          ("$\\overrightarrow{AC} = t \\cdot \\overrightarrow{AB}$ бол $A$, $B$, $C$ нэг шулуун дээр. $t > 1$ бол $B$ нь $A$, $C$ хоёрын хооронд, $t < 0$ бол $A$ нь $B$, $C$ хоёрын хооронд байна.", "If $\\overrightarrow{AC} = t \\cdot \\overrightarrow{AB}$, then $A$, $B$, $C$ lie on one line. For $t > 1$ the point $B$ is between $A$ and $C$; for $t < 0$ the point $A$ is between $B$ and $C$."))


@E_.kind("figure", 2, [([(-4, 3), (-2, -4), (-1, 4), (1, -4), (2, 5), (3, -3), (5, -2)], 2), ([(-4, 2), (-3, -3), (-3, 4), (-1, 1), (1, -2), (1, 5), (5, -1)], 4), ([(-3, 1), (-1, 0), (0, 4), (1, -1), (1, 2), (3, -2), (4, 5)], 3)])
def _(ps, k):
    p = dict(zip("ABCDEFG", ps))

    def on(a, b, c):
        u, v = dif(p, a, b), dif(p, a, c)
        return u[0] * v[1] == u[1] * v[0]
    ls = sorted({"".join(c for c in p if c in (a, b) or on(a, b, c)) for a, b in permutations(p, 2)})
    ls = [x for x in ls if len(x) > 2]
    # a second way: group the pairs by the equation px + qy = r of their line
    eq = {}
    for a, b in combinations(p, 2):
        (x1, y1), (x2, y2) = p[a], p[b]
        g = sp.gcd_list([y2 - y1, x1 - x2]) * (1 if (y2 - y1, x1 - x2) > (0, 0) else -1)
        eq.setdefault(((y2 - y1) / g, (x1 - x2) / g, ((y2 - y1) * x1 + (x1 - x2) * y1) / g), set()).update((a, b))
    assert len(ls) == k == len([1 for s in eq.values() if len(s) > 2])
    x, e = ls[0], dif(p, ls[0][0], ls[0][1])
    f = dif(p, x[0], x[2])
    nm = "; ".join(", ".join(f"${c}$" for c in s) for s in ls)
    u, v = ov(x[0] + x[1]), ov(x[0] + x[2])
    return P("Зурагт долоон цэг өгчээ. Эдгээр цэгийн гурав буюу түүнээс олныг нь дайрсан хэдэн шулуун байх вэ?", "The figure shows seven points. How many straight lines pass through three or more of them?", n(k),
             others(k),
             (f"Нэг цэгээс бусад руу нь татсан параллель векторуудыг хайна. Жишээ нь ${u} = {vc(*e)}$ ба ${v} = {vc(*f)}$ параллель. Нэг шулуун дээр орших цэгүүд: {nm}. Ийм ${k}$ шулуун бий.", f"Look for parallel vectors from one point to the others. For example, ${u} = {vc(*e)}$ and ${v} = {vc(*f)}$ are parallel. The points on one line are {nm}. There are ${k}$ such lines."),
             ("Нэг цэгээс бусад цэг рүү вектор татаж, параллель хоёр вектор хайгаарай. Дараа нь өөр цэгээс эхлээрэй.", "Draw the vectors from one point to the others and look for two parallel ones. Then start from another point."),
             [f"Eq({len(ls)}, {k})", f"Eq(({e[0]})*({f[1]}), ({e[1]})*({f[0]}))"], fig=plane(x=(-6, 6), y=(-5, 6), points=[(*q, c) for c, q in p.items()]))


@E_.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    AB, AC, CD = ov("AB"), ov("AC"), ov("CD")
    no = ("Иймд $A$, $B$, $C$ цэгүүд нэг шулуун дээр байхгүй.", "So $A$, $B$, $C$ do not lie on one line.")
    pts, ans, rows, why, ck = [
        (("A(1,\\ 1)", "B(3,\\ 5)", "C(0,\\ 4)", "D(3,\\ 10)"), 4,
         [(f"${AB} = (2,\\ 4)$, ${CD} = (3,\\ 6)$",) * 2, ("$2 \\cdot 6 = 3 \\cdot 4$",) * 2,
          (f"Иймд ${AB}$ ба ${CD}$ параллель.", f"So ${AB}$ and ${CD}$ are parallel."),
          ("Иймд $A$, $B$, $C$, $D$ цэгүүд нэг шулуун дээр байна.", "So $A$, $B$, $C$, $D$ lie on one line.")],
         (f"${AB}$ ба ${CD}$ нийтлэг цэггүй тул хоёр өөр параллель шулуун дээр байж болно. ${AC} = (-1,\\ 3)$ нь ${AB}$ вектортой параллель биш.", f"${AB}$ and ${CD}$ have no common point, so they may lie on two different parallel lines. The vector ${AC} = (-1,\\ 3)$ is not parallel to ${AB}$."),
         ["Eq(2*6, 3*4)", "Ne(2*3, (-1)*4)"]),
        (("A(-2,\\ 5)", "B(1,\\ 3)", "C(4,\\ 1)"), 2,
         [(f"${AB} = (3,\\ -2)$",) * 2, (f"${AC} = (2,\\ -4)$",) * 2, ("$3 \\cdot (-4) \\ne 2 \\cdot (-2)$",) * 2, no],
         (f"$4 - (-2) = 6$ тул ${AC} = (6,\\ -4)$. Энэ нь ${AB}$ векторыг $2$ дахин авсантай тэнцүү тул цэгүүд нэг шулуун дээр байна.", f"$4 - (-2) = 6$, so ${AC} = (6,\\ -4)$. This is $2$ times ${AB}$, so the points do lie on one line."),
         ["Eq(4 - (-2), 6)", "Eq(3*(-4), 6*(-2))"]),
        (("A(3,\\ 1)", "B(1,\\ 4)", "C(-3,\\ 10)"), 3,
         [(f"${AB} = (-2,\\ 3)$",) * 2, (f"${AC} = (-6,\\ 9)$",) * 2,
          (f"$|{AB}| \\ne |{AC}|$ тул энэ хоёр вектор параллель биш.", f"$|{AB}| \\ne |{AC}|$, so the two vectors are not parallel."), no],
         (f"Параллель векторууд өөр урттай байж болно. ${AC} = 3 \\cdot {AB}$ тул цэгүүд нэг шулуун дээр байна.", f"Parallel vectors may have different lengths. ${AC} = 3 \\cdot {AB}$, so the points do lie on one line."),
         ["Eq(3*(-2), -6)", "Eq(3*3, 9)"]),
    ][i]
    pl = ", ".join(f"${p}$" for p in pts)
    t = [[[f"${j+1}$", r[c]] for j, r in enumerate(rows)] for c in (0, 1)]
    return P(f"{pl} цэгүүд нэг шулуун дээр байгаа эсэхийг Тэмүүлэн шалгажээ. Хүснэгтэд бодолтыг нь мөр мөрөөр нь өгчээ. Анхны алдаа хэддүгээр мөрөнд байна вэ?" + table(["Мөр", "Бодолт"], t[0]), f"Temuulen checked whether {pl} lie on one line. The table gives the working line by line. What is the number of the line with the first mistake?" + table(["Line", "Working"], t[1]), n(ans),
             [(n(j), "line-is-right", ("Энэ мөр өмнөх мөрүүдээсээ зөв гарсан." if j > ans else "Энэ мөр зөв. Мөр бүрийг дарааллаар нь шалгаарай.", "This line follows correctly from the ones before it." if j > ans else "This line is correct. Check the lines in order.")) for j in (1, 2, 3, 4) if j != ans], why,
             ("Мөр бүрийг өөрөө бодож, дүгнэлт бүрийг дүрмээр шалгаарай.", "Work out each line yourself and check each conclusion against the rule."), ck)


@E_.kind("figure", 2, [((-5, -3), (-2, -1), [(2, 2), (4, 3), (5, 3), (3, 1), (0, 1)]), ((5, 4), (3, 1), [(1, -4), (-3, -5), (2, -2), (-1, -5), (4, -1)]), ((-5, 4), (-1, 2), [(-3, 3), (3, 1), (4, -1), (5, -1), (2, 0)])])
def _(a, b, L_):
    d = (b[0] - a[0], b[1] - a[1])
    t = []
    for p in L_:
        e = (p[0] - a[0], p[1] - a[1])
        t.append(Q(e[0], d[0]) if e[0] * d[1] == e[1] * d[0] else None)
    hid = [i for i, s in enumerate(t) if s is not None and s > 1]
    assert len(hid) == 1
    nm, i = "CDEFG", hid[0]
    p, s = L_[i], t[i]
    e = (p[0] - a[0], p[1] - a[1])
    front = next((j for j, q in enumerate(t) if q is not None and 0 < q < 1), None)
    near = sorted((j for j in range(5) if j != i), key=lambda j: (j != front, math.dist(L_[j], p)))
    AX = ov("A" + nm[i])
    return P("Зурагт талбайг дээрээс нь харуулав. $A$ цэгт ажиглагч, $B$ цэгт нарийн өндөр багана, $C$, $D$, $E$, $F$, $G$ цэг бүрд нэг туг бий. Баганын яг ард нь орж, ажиглагчид харагдахгүй байгаа тугийн цэгийн үсгийг бичээрэй.",
             "The figure shows a field from above. A person stands at $A$, there is a tall thin pole at $B$ and a flag at each of the points $C$, $D$, $E$, $F$, $G$. Write the letter of the point whose flag is exactly behind the pole, so that the person cannot see it.", f"${nm[i]}$",
             [(f"${nm[j]}$", "in-front", ("Энэ туг ажиглагч, багана хоёрын хооронд байгаа тул харагдана.", "This flag is between the person and the pole, so it can be seen.")) if j == front else (f"${nm[j]}$", "not-parallel", ("Энэ цэг $AB$ шулуун дээр байхгүй. Вектороор шалгаарай.", "This point is not on the line $AB$. Check with vectors.")) for j in near],
             (f"${ov('AB')} = {vc(*d)}$, ${AX} = {vc(*e)} = {ex(s)} \\cdot {vc(*d)}$. ${ex(s)} > 1$ тул ${nm[i]}$ цэг баганын ард байна.", f"${ov('AB')} = {vc(*d)}$ and ${AX} = {vc(*e)} = {ex(s)} \\cdot {vc(*d)}$. As ${ex(s)} > 1$, the point ${nm[i]}$ is behind the pole."),
             (f"Харагдахгүй цэг рүү $A$-аас татсан вектор ${ov('AB')}$ вектортой ижил чиглэлтэй бөгөөд түүнээс урт.", f"The vector from $A$ to the hidden point has the same direction as ${ov('AB')}$ and is longer."),
             [f"Eq(({e[0]})*({d[1]}), ({e[1]})*({d[0]}))", f"{S(s)} > 1"],
             fig=plane(x=(-6, 6), y=(-6, 6), points=[(*a, "A"), (*b, "B"), *[(*q, nm[j]) for j, q in enumerate(L_)]]))


@E_.kind("compare", 2, [("A", (-4, 6), "B", (6, -9), "C", "A"), ("B", (9, -3), "A", (6, -2), "C", "C"), ("C", (-8, -12), "A", (-6, -9), "B", "B")])
def _(o, u, p, v, q, r):
    assert u[0] * v[1] == u[1] * v[0]
    t = Q(v[0], u[0])
    pos = {o: Q(0), p: Q(1), q: t}
    assert sorted(pos, key=pos.get)[1] == r
    OP, OQ, OR = ov(o + p), ov(o + q), ov(o + r)
    how = f"${OQ} = {ex(t) if t > 0 else b_(t)} \\cdot {OP}$."
    return P(f"$A$, $B$, $C$ цэгийн хувьд ${OP} = {vc(*u)}$, ${OQ} = {vc(*v)}$. Энэ гурван цэг нэг шулуун дээр оршино. Нөгөө хоёрынхоо хооронд орших цэгийн үсгийг бичээрэй.", f"For the points $A$, $B$, $C$ we have ${OP} = {vc(*u)}$ and ${OQ} = {vc(*v)}$. The three points lie on one line. Write the letter of the point that is between the other two.", f"${r}$",
             [(f"${k}$", "order", (f"${OP}$ ба ${OQ}$ векторуудын чиглэл, уртыг жишээрэй.", f"Compare the directions and the lengths of ${OP}$ and ${OQ}$.")) for k in "ABC" if k != r] + [(("ийм цэг байхгүй", "no such point"), "not-on-line", ("Гурван ялгаатай цэг нэг шулуун дээр байвал нэг нь үргэлж дунд нь байна.", "When three different points lie on one line, one of them is always in the middle."))],
             (f"{how} " + (f"Чиглэл нь эсрэг тул ${r}$ дунд нь байна." if t < 0 else f"Чиглэл нь ижил, ${OR}$ нь богино тул ${r}$ дунд нь байна."), f"{how} " + (f"The directions are opposite, so ${r}$ is in the middle." if t < 0 else f"The directions are the same and ${OR}$ is the shorter one, so ${r}$ is in the middle.")),
             (f"Хоёр вектор хоёулаа ${o}$ цэгээс эхэлж байна. Тэд ижил чиглэлтэй юу?", f"Both vectors start at ${o}$. Do they have the same direction?"),
             [f"Eq(({u[0]})*({v[1]}), ({u[1]})*({v[0]}))", f"{S(t)} < 0" if r == o else (f"{S(t)} > 1" if r == p else f"({S(t)})*(1 - {S(t)}) > 0")])


@E_.kind("multi-step", 2, [((-7, 2), (17, 20)), ((5, -9), (-30, 19)), ((-11, -4), (25, -31))])
def _(a, b):
    d = (b[0] - a[0], b[1] - a[1])
    g = math.gcd(*d)
    cnt = sum(1 for x in range(min(a[0], b[0]) + 1, max(a[0], b[0])) for y in range(min(a[1], b[1]), max(a[1], b[1]) + 1) if (x - a[0]) * d[1] == (y - a[1]) * d[0])
    assert cnt == g - 1
    s = (d[0] // g, d[1] // g)
    e = f"{ov('AB')} = {vc(*d)} = {g} \\cdot {vc(*s)}"
    return P(f"$A{vc(*a)}$, $B{vc(*b)}$ цэгийг холбосон хэрчим дээр хоёр координат нь бүхэл тоо байх хэдэн цэг байх вэ? $A$, $B$-г тоолохгүй.", f"The segment joins $A{vc(*a)}$ and $B{vc(*b)}$. How many points on it have two integer coordinates? Do not count $A$ and $B$.", n(cnt),
             [(n(g), "off-by-one", ("Энэ бол тэнцүү алхмын тоо. Сүүлийн алхам $B$ цэгт хүрнэ.", "That is the number of equal steps. The last step reaches $B$.")), (n(g + 1), "ends-counted", ("Хэрчмийн хоёр үзүүрийг ч тоолжээ.", "The two ends of the segment were counted too.")), (n(min(abs(d[0]), abs(d[1])) - 1), "every-row", ("Хэрчим торны шугамуудыг тэр бүр бүхэл координаттай цэгт огтолдоггүй.", "The segment does not cross every grid line at a point with integer coordinates.")), (n(cnt - 1), "count")],
             (f"${e}$. Бүхэл координаттай хамгийн богино алхам ${vc(*s)}$ тул хэрчмийг ${g}$ алхмаар туулна. Дунд нь ${g} - 1 = {cnt}$ цэг бий.", f"${e}$. The shortest step with integer components is ${vc(*s)}$, so the segment takes ${g}$ steps. Between them there are ${g} - 1 = {cnt}$ points."),
             (f"${ov('AB')}$ векторын чиглэлтэй, бүхэл координаттай хамгийн богино векторыг олоорой.", f"Find the shortest vector with integer components in the direction of ${ov('AB')}$."),
             [f"Eq(gcd({d[0]}, {d[1]}) - 1, {cnt})"])


@E_.kind("compare", 3, [((-8, 13), (5, -3), (0, 1, 3, 4), 2, (2, 8), "CAEBD"), ((9, -4), (-4, -7), (0, 1, 3, 5), 2, (1, -17), "BDACE"), ((-10, -9), (6, 5), (0, 1, 2, 4), 3, (8, 7), "ECBDA")])
def _(p, s, on, off, bad, names):
    def at(t):
        return p[0] + s[0] * t, p[1] + s[1] * t

    def line(q):
        return all((q[1][0] - q[0][0]) * (w[1] - q[0][1]) == (q[1][1] - q[0][1]) * (w[0] - q[0][0]) for w in q[2:])
    assert at(off) != bad
    L_ = dict(zip(names, [at(t) for t in on] + [bad]))
    odd = names[4]
    assert [k for k in L_ if line([v for j, v in L_.items() if j != k])] == [odd]
    ks = sorted(L_)
    o = [k for k in ks if k != odd]
    v = [(L_[k][0] - L_[o[0]][0], L_[k][1] - L_[o[0]][1]) for k in o[1:]]
    w = (L_[odd][0] - L_[o[0]][0], L_[odd][1] - L_[o[0]][1])
    vs = ", ".join(f"${ov(o[0]+k)} = {vc(*x)}$" for k, x in zip(o[1:], v))
    rows = [[f"${k}$", V(*L_[k])] for k in ks]
    return P("Хүснэгтийн таван цэгийн дөрөв нь нэг шулуун дээр оршино. Тэр шулуун дээр байхгүй цэгийн үсгийг бичээрэй." + table(["Цэг", "Координат"], rows), "Four of the five points in the table lie on one line. Write the letter of the point that is not on that line." + table(["Point", "Coordinates"], rows), f"${odd}$",
             [(f"${k}$", "on-the-line", ("Энэ цэг өөр гурван цэгтэй нэг шулуун дээр байна. Векторуудыг дахин шалгаарай.", "This point lies on one line with three others. Check the vectors again.")) for k in o],
             (f"{vs} бүгд ${vc(*s)}$ вектортой параллель. Харин ${ov(o[0]+odd)} = {vc(*w)}$ параллель биш.", f"{vs} are all parallel to ${vc(*s)}$. But ${ov(o[0]+odd)} = {vc(*w)}$ is not."),
             ("Нэг цэгээс бусад цэг рүү вектор татаж, параллель эсэхийг нь жишээрэй. Параллель вектор олдохгүй бол өөр цэгээс эхлээрэй.", "Draw the vectors from one point to the others and see which are parallel. If none are, start from another point."),
             [f"Eq(({x[0]})*({s[1]}), ({x[1]})*({s[0]}))" for x in v] + [f"Ne(({w[0]})*({s[1]}), ({w[1]})*({s[0]}))"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Нэгж вектор ба чиглэл", "Unit vectors and direction"),
          ("Нэгж векторын урт $1$. Тэр зөвхөн чиглэлийг хэлнэ.", "A unit vector has length $1$. It tells only the direction."),
          ("Нэгж векторыг олж, чиглэл ба уртаас векторыг буцааж байгуулна.", "Find unit vectors and rebuild a vector from its direction and length."),
          ("$\\vec{v}$-ийн чиглэл дэх нэгж вектор $\\hat{v} = \\frac{\\vec{v}}{|\\vec{v}|}$. $\\vec{i} = (1,\\ 0)$, $\\vec{j} = (0,\\ 1)$ тул $x\\vec{i} + y\\vec{j} = (x,\\ y)$.", "The unit vector in the direction of $\\vec{v}$ is $\\hat{v} = \\frac{\\vec{v}}{|\\vec{v}|}$. Since $\\vec{i} = (1,\\ 0)$ and $\\vec{j} = (0,\\ 1)$, $x\\vec{i} + y\\vec{j} = (x,\\ y)$."))


@F_.kind("reverse", 1, [((-5, 12), 13, 1, 36), ((3, -4), 5, 0, 21), ((-8, -15), 17, 0, -24)])
def _(u, L_, i, val):
    t = Q(val, u[i])
    r = (int(u[0] * t), int(u[1] * t))
    uh = vc(Q(u[0], L_), Q(u[1], L_))
    c = ("эхний", "first") if i == 0 else ("хоёр дахь", "second")
    o = r[1 - i]

    def mk(x):
        return V(val, x) if i == 0 else V(x, val)
    eq = f"|\\vec{{v}}| \\cdot {b_(Q(u[i], L_))} = {val}"
    return P(f"$\\hat{{v}} = {uh}$ нь $\\vec{{v}}$-ийн чиглэл дэх нэгж вектор. $\\vec{{v}}$-ийн {c[0]} координат ${val}$ бол $\\vec{{v}}$ векторыг координатаар бичээрэй.", f"$\\hat{{v}} = {uh}$ is the unit vector in the direction of $\\vec{{v}}$. The {c[1]} component of $\\vec{{v}}$ is ${val}$. Write $\\vec{{v}}$ with its components.", V(*r),
             [(mk(-o), "sign"), (V(r[1], r[0]), "swapped"), (mk(u[1 - i]), "one-scaled", ("Хоёр координат ижил тоогоор үржигдэнэ.", "Both components are multiplied by the same number.")), (V(-r[0], -r[1]), "opposite")],
             (f"$\\vec{{v}} = |\\vec{{v}}| \\cdot \\hat{{v}}$. ${eq}$ тул $|\\vec{{v}}| = {t * L_}$. Иймд $\\vec{{v}} = {vc(*r)}$.", f"$\\vec{{v}} = |\\vec{{v}}| \\cdot \\hat{{v}}$. From ${eq}$ we get $|\\vec{{v}}| = {t * L_}$. So $\\vec{{v}} = {vc(*r)}$."),
             ("Өгсөн координатаас эхлээд $\\vec{v}$-ийн уртыг олоорой.", "Use the given component to find the length of $\\vec{v}$ first."),
             [f"Eq(({r[0]})*({u[1]}), ({r[1]})*({u[0]}))", f"Eq(sqrt(({r[0]})**2 + ({r[1]})**2)*Rational({u[i]},{L_}), {val})"])


@F_.kind("compare", 2, [((Q(3, 5), Q(-4, 5)), [(6, -8), (-3, 4), (15, -20), (4, -3), (Q(3, 10), Q(-4, 10))], 3), ((Q(-5, 13), Q(12, 13)), [(-10, 24), (5, -12), (12, -5), (Q(-5, 2), 6), (-15, 30)], 2), ((sp.sqrt(2) / 2, -sp.sqrt(2) / 2), [(7, -7), (-2, 2), (Q(1, 2), Q(-1, 2)), (sp.sqrt(2), -sp.sqrt(2)), (100, -100)], 4)])
def _(u, L_, k):
    good = [i for i, v in enumerate(L_) if all(sp.simplify(sp.nsimplify(v[j]) / ln(*v) - u[j]) == 0 for j in (0, 1))]
    assert len(good) == k
    par_ = sum(1 for v in L_ if sp.simplify(v[0] * u[1] - v[1] * u[0]) == 0)
    g = ", ".join(f"${i+1}$" for i in good)
    rows = [[f"${i+1}$", V(*v)] for i, v in enumerate(L_)]
    return P(f"Хүснэгтэд таван вектор өгчээ. Хэдэн векторынх нь чиглэл дэх нэгж вектор ${vc(*u)}$ байх вэ?" + table(["№", "Вектор"], rows), f"The table gives five vectors. For how many of them is ${vc(*u)}$ the unit vector in their direction?" + table(["No.", "Vector"], rows), n(k),
             [(n(par_), "opposite-counted", ("Эсрэг чиглэлтэй векторыг ч тоолжээ.", "A vector with the opposite direction was counted too.")), *others(k, 1)],
             (f"Чиглэл нь таарах векторын дугаар: {g}. Бусдынх нь чиглэл эсрэг эсвэл өөр.", f"Vectors with this direction: numbers {g}. The others point the opposite way or in another direction."),
             (f"${vc(*u)}$ векторыг эерэг тоогоор үржүүлэхэд гардаг векторуудыг хайгаарай.", f"Look for vectors that come from ${vc(*u)}$ by multiplying by a positive number."),
             [f"Eq({len(good)}, {k})", *[z(L_[i][0] * u[1], L_[i][1] * u[0]) for i in good]])


def ji(x, y):
    """The vector (x, y) written with j first."""
    def t(v, s):
        return ("" if abs(v) == 1 else str(abs(v))) + f"\\vec{{{s}}}"
    return ("-" if y < 0 else "") + t(y, "j") + (" - " if x < 0 else " + ") + t(x, "i")


@F_.kind("find-the-mistake", 2, [((-5, 12), 13), ((8, 15), 17), ((-4, -3), 5)])
def _(v, L_):
    assert ln(*v) == L_
    x, y = v
    bad, r = vc(Q(y, L_), Q(x, L_)), (Q(x, L_), Q(y, L_))
    return P(f"$\\vec{{v}} = {ji(x, y)}$. Номин $\\vec{{v}}$ векторыг ${vc(y, x)}$ гэж бичээд, чиглэл дэх нэгж векторыг нь ${bad}$ гэж буруу олжээ. Зөв нэгж векторыг координатаар бичээрэй.", f"$\\vec{{v}} = {ji(x, y)}$. Nomin wrote $\\vec{{v}}$ as ${vc(y, x)}$ and got the wrong unit vector in its direction, ${bad}$. Write the correct unit vector with its components.", V(*r),
             [(f"${bad}$", "order", ("Энэ бол Номингийн буруу хариу. Эхний координат нь $\\vec{i}$-ийн коэффициент.", "That is Nomin's wrong answer. The first component is the coefficient of $\\vec{i}$.")), (V(x, y), "not-unit", ("Координат зөв ч урт нь $1$ биш. Уртад нь хуваах үлджээ.", "The components are right, but the length is not $1$. The vector still has to be divided by its length.")), (V(-r[0], r[1]), "sign"), (V(-r[0], -r[1]), "opposite")],
             (f"$\\vec{{i}}$-ийн коэффициент ${x}$, $\\vec{{j}}$-ийнх ${y}$ тул $\\vec{{v}} = {vc(x, y)}$. $|\\vec{{v}}| = {L_}$ тул нэгж вектор нь ${vc(*r)}$.", f"The coefficient of $\\vec{{i}}$ is ${x}$ and that of $\\vec{{j}}$ is ${y}$, so $\\vec{{v}} = {vc(x, y)}$. As $|\\vec{{v}}| = {L_}$, the unit vector is ${vc(*r)}$."),
             ("$\\vec{i}$ хэвтээ, $\\vec{j}$ босоо чиглэлтэй. Гишүүдийг ямар дарааллаар бичсэнийг анхаараарай.", "$\\vec{i}$ is horizontal and $\\vec{j}$ vertical. Mind the order in which the terms are written."),
             [f"Eq({S(r[0])}**2 + {S(r[1])}**2, 1)", f"Eq(sqrt(({x})**2 + ({y})**2), {L_})"])


@F_.kind("figure", 2, [(4, 6), (8, 10), (11, 4)])
def _(h, L_):
    t = 90 - 30 * h
    r = (L_ * sp.cos(sp.rad(t)), L_ * sp.sin(sp.rad(t)))
    hp = hourp(h, float(L_))
    ac = 30 if h in (4, 8) else 60
    side = {4: ("$3$ гэсэн тооны чиглэлээс $30^\\circ$ доош", "$30^\\circ$ below the direction of the number $3$"), 8: ("$9$ гэсэн тооны чиглэлээс $30^\\circ$ доош", "$30^\\circ$ below the direction of the number $9$"), 11: ("$9$ гэсэн тооны чиглэлээс $60^\\circ$ дээш", "$60^\\circ$ above the direction of the number $9$")}[h]

    def hand(p):
        p["T"] = hourp(h, .5)
        return garrow(p, "O", "T", size=.12, color="accent")
    c1, c2 = f"{L_}\\cos {ac}^\\circ = {ex(abs(r[0]))}", f"{L_}\\sin {ac}^\\circ = {ex(abs(r[1]))}"
    return P(f"Зурагт цагийн зүүг төвөөс гарсан вектороор үзүүлжээ. Зүү яг ${h}$ гэсэн тоо руу чиглэнэ. Зүүний жинхэнэ урт ${L_}$ см. $x$ тэнхлэг $3$, $y$ тэнхлэг $12$ гэсэн тоо руу чиглэнэ. Энэ векторын координатыг см-ээр, яг утгаар бичээрэй.", f"The figure shows the hour hand of a clock as a vector from the centre. It points exactly at the number ${h}$. The hand is really ${L_}$ cm long. The $x$-axis points towards the number $3$ and the $y$-axis towards $12$. Write the exact components of this vector in cm.", V(*r),
             [(V(r[0], -r[1]), "sign"), (V(-r[0], r[1]), "sign"), (V(sp.sign(r[0]) * abs(r[1]), sp.sign(r[1]) * abs(r[0])), "sin-cos", ("Синус ба косинусыг сольжээ. Хэвтээ, босоо катетыг дахин хараарай.", "Sine and cosine are swapped. Look again at the horizontal and the vertical leg.")), (V(-r[0], -r[1]), "opposite")],
             (f"Зүү {side[0]} чиглэнэ. Катетууд нь ${c1}$, ${c2}$. Тэмдгийг нь тооцвол ${vc(*r)}$.", f"The hand points {side[1]}. The legs are ${c1}$ and ${c2}$. With the signs we get ${vc(*r)}$."),
             ("Цагийн нүүрэн дээр зэргэлдээ хоёр тооны хооронд $30^\\circ$ байна.", "On a clock face there are $30^\\circ$ between two neighbouring numbers."),
             [z(r[0]**2 + r[1]**2, L_**2), *[f"Abs(N({sp.sstr(r[i])}) - ({hp[i]})) < 10**(-9)" for i in (0, 1)]], fig=clock(hand))


@F_.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    v = "$\\vec{v}$"
    return [
        lambda: asn((f"Тэг биш {v} векторын чиглэл дэх нэгж векторын эхний координат {v}-ийн эхний координатаас бага.", f"The first component of the unit vector in the direction of a nonzero vector {v} is less than the first component of {v}."), "sometimes",
                    ("зөвхөн урт нь $1$-ээс их үед", "only when the length is greater than $1$"),
                    (f"$\\vec{{v}} = (6,\\ 8)$ бол нэгж вектор нь $(\\frac{{3}}{{5}},\\ \\frac{{4}}{{5}})$ бөгөөд $\\frac{{3}}{{5}} < 6$. Харин $\\vec{{v}} = (-6,\\ 8)$ бол нэгж вектор нь $(-\\frac{{3}}{{5}},\\ \\frac{{4}}{{5}})$ бөгөөд $-\\frac{{3}}{{5}} > -6$.", f"For $\\vec{{v}} = (6,\\ 8)$ the unit vector is $(\\frac{{3}}{{5}},\\ \\frac{{4}}{{5}})$ and $\\frac{{3}}{{5}} < 6$. But for $\\vec{{v}} = (-6,\\ 8)$ it is $(-\\frac{{3}}{{5}},\\ \\frac{{4}}{{5}})$ and $-\\frac{{3}}{{5}} > -6$."),
                    ("$(6,\\ 8)$ ба $(-6,\\ 8)$ векторууд дээр шалгаарай.", "Test it on $(6,\\ 8)$ and $(-6,\\ 8)$."),
                    ("Эхний координат нь сөрөг векторыг ч авч үзээрэй.", "Try a vector with a negative first component too.")),
        lambda: asn((f"Тэг биш {v} векторын хувьд {v} ба $-2\\vec{{v}}$ векторын чиглэл дэх нэгж векторууд бие биеийнхээ эсрэг вектор байна.", f"For a nonzero vector {v}, the unit vectors in the directions of {v} and $-2\\vec{{v}}$ are opposite vectors."), "always",
                    (f"зөвхөн {v} нэгж вектор үед", f"only when {v} is a unit vector"),
                    (f"{v} ба $-2\\vec{{v}}$ эсрэг чиглэлтэй. Нэгж векторуудынх нь урт $1$ тул урт нь ижил, чиглэл нь эсрэг.", f"{v} and $-2\\vec{{v}}$ have opposite directions. Both unit vectors have length $1$, so they have the same length and opposite directions."),
                    ("Нэгж векторт анхны векторын урт хадгалагддаггүй, зөвхөн чиглэл нь хадгалагдана.", "A unit vector does not keep the length of the vector, only its direction."),
                    ("$-2$ тоогоор үржүүлэхэд чиглэл яах вэ? Нэгж векторын урт хэд вэ?", "What does multiplying by $-2$ do to the direction? How long is a unit vector?")),
        lambda: asn(("Нэгж векторын хоёр координат хоёулаа $\\frac{3}{4}$-аас их.", "Both components of a unit vector are greater than $\\frac{3}{4}$."), "never",
                    ("зөвхөн хоёр координат нь тэнцүү үед", "only when the two components are equal"),
                    ("Хоёулаа $\\frac{3}{4}$-аас их бол квадратуудын нийлбэр $\\frac{9}{16} + \\frac{9}{16} = \\frac{9}{8}$-аас их байна. Харин нэгж векторынх яг $1$.", "If both were greater than $\\frac{3}{4}$, the sum of the squares would be greater than $\\frac{9}{16} + \\frac{9}{16} = \\frac{9}{8}$. For a unit vector it is exactly $1$."),
                    ("Ийм хоёр координатын квадратуудын нийлбэрийг $1$-тэй жишээрэй.", "Compare the sum of the squares of two such components with $1$."),
                    ("Нэгж векторын координатуудын квадратын нийлбэр хэд вэ?", "What is the sum of the squares of the components of a unit vector?")),
    ][i]()


@F_.kind("reverse", 3, [(Q(3, 4), "a", -1, (-4, -3), 5), (Q(-12, 5), "b", 1, (-5, 12), 13), (Q(15, 8), "b", -1, (-8, -15), 17)])
def _(m, wh, e, r, L_):
    a = sp.Symbol("a")
    sol = [(s, m * s) for s in sp.solve(a**2 + (m * a)**2 - 1, a)]
    R_ = (Q(r[0], L_), Q(r[1], L_))
    assert [s for s in sol if (s[0] if wh == "a" else s[1]) * e > 0] == [R_]
    c = f"${wh} {'<' if e < 0 else '>'} 0$"
    sq = 1 + m**2
    e1, e2, e3 = f"a^2 + {rat(m**2)}a^2 = 1", f"{rat(sq)}a^2 = 1", f"a^2 = {rat(1/sq)}"
    return P(f"$(a,\\ b)$ нь нэгж вектор, $b = {rat(m)}a$, {c}. Энэ векторын координатыг бичээрэй.", f"$(a,\\ b)$ is a unit vector with $b = {rat(m)}a$ and {c}. Write the components of this vector.", V(*R_),
             [(V(-R_[0], -R_[1]), "opposite", (f"Урт ба харьцаа нь зөв ч {c} нөхцөл биелэхгүй.", f"The length and the ratio are right, but {c} does not hold.")), (V(*r), "not-unit", (f"Чиглэл зөв ч урт нь ${L_}$. Нэгж векторын урт $1$.", f"The direction is right, but the length is ${L_}$. A unit vector has length $1$.")), (V(R_[1], R_[0]), "swapped"), (V(-R_[0], R_[1]), "sign")],
             (f"${e1}$, ${e2}$, ${e3}$. {c} тул $a = {rat(R_[0])}$, $b = {rat(R_[1])}$.", f"${e1}$, ${e2}$, ${e3}$. As {c}, we get $a = {rat(R_[0])}$ and $b = {rat(R_[1])}$."),
             ("Урт нь $1$ гэдгээс $a^2 + b^2 = 1$.", "The length is $1$, so $a^2 + b^2 = 1$."),
             [f"Eq({S(R_[0])}**2 + {S(R_[1])}**2, 1)", f"Eq({S(R_[1])}, {S(m)}*{S(R_[0])})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Хөдөлгөөн, салхи, хүч", "Motion, wind and force"),
         ("Чиглэлийг нэгж вектороор, хэмжээг тоогоор илэрхийлнэ.", "A unit vector gives the direction, a number gives the size."),
         ("Хурд, хүч, шилжилтийг вектороор бичиж, хариуг нэгжтэй нь тайлбарлана.", "Write velocities, forces and displacements as vectors and read the result with its unit."),
         ("$\\vec{d}$ векторын чиглэлд $v$ хурдтай хөдөлж буй биеийн хурдны вектор $v \\cdot \\frac{\\vec{d}}{|\\vec{d}|}$. Зөвхөн чиглэл заасан вектор өөрөө хурд биш.", "A body moving with speed $v$ in the direction of $\\vec{d}$ has the velocity vector $v \\cdot \\frac{\\vec{d}}{|\\vec{d}|}$. A vector that only shows a direction is not a velocity."))


@G.kind("figure", 1, [((2, 6), (5, 2), 20), ((7, 1), (3, 4), 50), ((6, 6), (1, 1), 10)])
def _(a, b, u):
    d = (b[0] - a[0], b[1] - a[1])
    f = (d[0] * u, d[1] * u)
    r = (-f[0], -f[1])
    e = f"\\vec{{F}} = {vc(f'{d[0]} \\cdot {u}', f'{d[1]} \\cdot {u}')} = {vc(*f)}"
    return P(f"Зурагт хайрцагт үйлчлэх хүчийг $A$-аас $B$ хүртэлх вектороор дүрсэлжээ. Нэг нүдний тал ${u}$ Н хүчийг илэрхийлнэ. $x$ тэнхлэг баруун тийш, $y$ тэнхлэг дээш чиглэнэ. Энэ хүчтэй ижил хэмжээтэй, эсрэг чиглэлтэй хүчний векторын координатыг ньютоноор бичээрэй.",
             f"In the figure the force on a box is drawn as the vector from $A$ to $B$. The side of one square stands for ${u}$ N. The $x$-axis points to the right and the $y$-axis up. A second force has the same size and the opposite direction. Write the components of its vector in newtons.", V(*r),
             [(V(*f), "opposite", ("Энэ бол зурагт өгсөн хүч өөрөө. Эсрэг векторыг асуусан.", "That is the force in the figure itself. The question asks for the opposite one.")), (V(-d[0], -d[1]), "scale", (f"Нүдийг тоолсон боловч нэг нүд ${u}$ Н гэдгийг тооцоогүй байна.", f"The squares were counted, but one square stands for ${u}$ N.")), (V(r[0], -r[1]), "sign"), (V(r[1], r[0]), "swapped")],
             (f"Зургаас ${e}$. Эсрэг хүч нь ${vc(*r)}$ Н.", f"From the figure ${e}$. The opposite force is ${vc(*r)}$ N."),
             ("Эхлээд зурсан хүчний координатыг ньютоноор олоорой.", "First find the components of the drawn force in newtons."),
             [f"Eq({r[i]} + ({d[i]})*{u}, 0)" for i in (0, 1)],
             fig=plane(x=(0, 8), y=(0, 7), bare=True, points=[(*a, "A"), (*b, "B")], paths=arrow(a, b)))


@G.kind("modelling", 2, [((2, 3), (14, -2), 30), ((-1, 4), (7, 10), 20), ((5, -2), (-4, 10), 15)])
def _(a, b, mn_):
    d = (b[0] - a[0], b[1] - a[1])
    k = 60 // mn_
    r = (d[0] * k, d[1] * k)
    assert 10 < ln(*r) <= 70  # km/h, possible for a drone
    e = f"{k} \\cdot {vc(*d)} = {vc(*r)}"
    return P(f"Дрон $A{vc(*a)}$ цэгээс $B{vc(*b)}$ цэг хүртэл шулуунаар, тогтмол хурдтай ${mn_}$ минут нислээ. Координатын нэгж нь км. Дроны хурдны векторын координатыг км/ц-ээр бичээрэй.", f"A drone flew in a straight line at constant speed from $A{vc(*a)}$ to $B{vc(*b)}$ in ${mn_}$ minutes. The coordinates are in km. Write the components of its velocity vector in km/h.", V(*r),
             [(V(*d), "displacement", (f"Энэ бол ${mn_}$ минутын шилжилт. Нэг цагт хэд болохыг олоорой.", f"That is the displacement in ${mn_}$ minutes. Find it for one hour.")), (V(-r[0], -r[1]), "reversed"), (V(Q(d[0], mn_), Q(d[1], mn_)), "per-minute", ("Энэ бол нэг минутад ногдох шилжилт. Нэг цагийнхыг олоорой.", "That is the displacement in one minute. Find it for one hour.")), (V(r[1], r[0]), "swapped")],
             (f"${ov('AB')} = {vc(*d)}$ км. Нэг цагт ${k}$ удаа ${mn_}$ минут багтах тул хурд нь ${e}$ км/ц.", f"${ov('AB')} = {vc(*d)}$ km. One hour is ${k}$ times ${mn_}$ minutes, so the velocity is ${e}$ km/h."),
             ("Нэг цагт ийм хэдэн шилжилт хийх вэ?", "How many such displacements fit into one hour?"),
             [f"Eq({r[i]}*Rational({mn_},60), {d[i]})" for i in (0, 1)])


@G.kind("modelling", 2, [("NW", 10), ("SW", 8), ("NE", 6)])
def _(w, v):
    nm, s, to = {"NW": (("баруун хойд", "north-west"), (1, -1), ("зүүн өмнө", "south-east")), "SW": (("баруун өмнө", "south-west"), (1, 1), ("зүүн хойд", "north-east")), "NE": (("зүүн хойд", "north-east"), (-1, -1), ("баруун өмнө", "south-west"))}[w]
    c = sp.sqrt(2) / 2 * v
    r = (s[0] * c, s[1] * c)
    H = Q(v, 2)
    eq = f"a^2 + a^2 = {v*v}"
    return P(f"Салхи яг {nm[0]} зүгээс ${v}$ м/с хурдтай үлээж байна. $x$ тэнхлэг зүүн, $y$ тэнхлэг хойд зүг рүү чиглэнэ. Салхины хурдны векторын координатыг м/с-ээр, яг утгаар бичээрэй.", f"The wind blows from exactly the {nm[1]} at ${v}$ m/s. The $x$-axis points east and the $y$-axis north. Write the exact components of the velocity vector of the wind in m/s.", V(*r),
             [(V(-r[0], -r[1]), "from-not-to", (f"Энэ вектор {nm[0]} зүг рүү чиглэнэ. Харин салхи тэр зүгээс үлээж байна.", f"This vector points to the {nm[1]}. But the wind comes from there.")), (V(s[0] * v, s[1] * v), "not-split", ("Энэ векторын урт салхины хурдаас их. Уртыг нь бодож шалгаарай.", "This vector is longer than the speed of the wind. Work out its length.")), (V(s[0] * H, s[1] * H), "halved", ("Хурдыг талаар нь хуваажээ. Координатуудын квадратын нийлбэр хурдны квадраттай тэнцүү байх ёстой.", "The speed was split in half. The squares of the components must add up to the square of the speed.")), (V(r[0], -r[1]), "sign")],
             (f"Агаар {to[0]} зүг рүү хөдөлнө. Хоёр координатын хэмжээ тэнцүү, түүнийг $a$ гэвэл ${eq}$, $a = {ex(c)}$. Тэмдгийг нь тооцвол ${vc(*r)}$.", f"The air moves to the {to[1]}. The two components have equal size. Call it $a$: ${eq}$, $a = {ex(c)}$. With the signs we get ${vc(*r)}$."),
             ("Агаар хаашаа хөдөлж байгааг эхлээд зураарай.", "First draw which way the air moves."),
             [z(r[0]**2 + r[1]**2, v * v), z(r[0] * s[0], r[1] * s[1]), f"({s[0]})*({sp.sstr(r[0])}) > 0"])


@G.kind("figure", 2, [((-4, -3), (-1, 1), "y", 5), ((5, -4), (2, 0), "x", -4), ((-5, 5), (-2, 1), "x", 4)])
def _(a, b, ax, c):
    d = (b[0] - a[0], b[1] - a[1])
    i = "xy".index(ax)
    t = Q(c - a[i], d[i])
    assert t > 1 and t.is_Integer
    u = ln(*d)
    r = t * u
    e = (a[0] + t * d[0], a[1] + t * d[1])

    def km(v):
        return f"{n(v)} км", f"{n(v)} km"
    y0, y1 = min(-5, int(e[1]) - 1), max(6, int(e[1]) + 1)
    kw = dict(lines=[(0, c, "l")]) if ax == "y" else dict(verticals=[dict(x=c, label="l")])
    e1, e2 = f"{c} - {b_(a[i])} = {c - a[i]}", f"{t} \\cdot {u} = {r}"
    return P(f"Завь нуурын $A$ цэгээс зурагт үзүүлсэн ${ov('AB')}$ векторын чиглэлд шулуун явж, $l$ шулуунаар дүрсэлсэн эрэгт хүрэв. Координатын нэгж нь км. Завь хэдэн км явсан бэ?", f"A boat leaves the point $A$ of a lake, sails straight in the direction of the vector ${ov('AB')}$ in the figure and reaches the shore, shown as the line $l$. The coordinates are in km. How many km does the boat sail?", km(r),
             [(km(abs(c - a[i])), "shortest", ("Энэ бол эрэг хүртэлх хамгийн богино зай. Завь өөр чиглэлд явсан.", "That is the shortest distance to the shore. The boat went in another direction.")), (km(u), "one-step", (f"Энэ бол ${ov('AB')}$ векторын урт. Завь цааш явж эрэгт хүрнэ.", f"That is the length of ${ov('AB')}$. The boat goes on to the shore.")), (km(r - u), "one-less", ("Эрэгт хүрэх алхмын тоог дахин бодоорой. Замыг $A$ цэгээс тоолно.", "Work out the number of steps to the shore again. The way starts at $A$.")), (km(r + u), "arith")],
             (f"${ov('AB')} = {vc(*d)}$, урт нь ${u}$. $A$-аас эрэг хүртэл ${ax}$ координатын өөрчлөлт ${e1}$ тул векторыг ${t}$ удаа авна: ${e2}$ км.", f"${ov('AB')} = {vc(*d)}$ has length ${u}$. From $A$ to the shore the ${ax}$ coordinate changes by ${e1}$, so the vector is taken ${t}$ times: ${e2}$ km."),
             (f"$A$-аас эрэгт хүрэхийн тулд ${ov('AB')}$ векторыг хэдэн удаа давтах вэ?", f"How many times must ${ov('AB')}$ be repeated to get from $A$ to the shore?"),
             [f"Eq({a[i]} + {t}*({d[i]}), {c})", f"Eq({t}*sqrt(({d[0]})**2 + ({d[1]})**2), {r})"],
             fig=vectors((-6, 6), (y0, y1), [(a, b)], points=[(*a, "A"), (*b, "B")], **kw))


@G.kind("compare", 2, [((((3, 4), 10), ((6, -8), 25), ((-5, 12), 13)),), ((((-8, 6), 20), ((9, 12), 20), ((0, -7), 28)),), ((((5, -12), 26), ((-6, -8), 8), ((15, 8), 17)),)])
def _(L_):
    N_ = "ABC"
    t = {k: Q(ln(*v)) / s for k, (v, s) in zip(N_, L_)}
    assert len(set(t.values())) == 3

    def ch(o):
        return "$" + " < ".join(f"t_{k}" for k in o) + "$"
    o = sorted(N_, key=t.get)
    lens = {k: ln(*v) for k, (v, _) in zip(N_, L_)}
    spd = {k: s for k, (_, s) in zip(N_, L_)}
    pool = [(ch(o[::-1]), "reversed-order", ("Хугацаануудыг ихээс бага руу жагсаажээ.", "This order goes from the longest time to the shortest."))]
    byl, bys = sorted(N_, key=lens.get), sorted(N_, key=lambda k: -spd[k])
    if byl != o:
        pool.append((ch(byl), "by-length", ("Зөвхөн замын уртыг жишжээ. Хурдыг ч тооцоорой.", "Only the distances were compared. The speeds matter too.")))
    if len(set(spd.values())) == 3 and bys != o:
        pool.append((ch(bys), "by-speed", ("Зөвхөн хурдыг жишжээ. Замын уртыг ч тооцоорой.", "Only the speeds were compared. The distances matter too.")))
    pool += [(ch(p), "arith", ("Хугацаа бүрийг дахин бодоорой. Замыг хурдад хуваана.", "Work out each time again. Divide the distance by the speed.")) for p in permutations(N_) if list(p) != o]
    rows = [[f"${k}$", V(*v), f"${s}$"] for k, (v, s) in zip(N_, L_)]
    tt = ", ".join(f"$t_{k} = {ex(lens[k])} : {spd[k]} = {rat(t[k])}$" for k in N_)
    return P("Гурван дрон агуулахаас өөр өөр айл руу шулуунаар ниснэ. Хүснэгтэд шилжилтийн вектор ба хурдыг өгчээ. Нислэгийн хугацаа нь $t_A$, $t_B$, $t_C$. Гурван хугацааг багаас их рүү $<$ тэмдгээр холбож бичээрэй." + table(["Дрон", "Шилжилт, км", "Хурд, км/ц"], rows), "Three drones fly straight from a store to different homes. The table gives each displacement and speed. Their flight times are $t_A$, $t_B$, $t_C$. Write the three times from least to greatest, joined by $<$." + table(["Drone", "Displacement, km", "Speed, km/h"], rows), ch(o), pool,
             (f"Цагаар илэрхийлбэл {tt}.", f"In hours {tt}."), ("Эхлээд шилжилт бүрийн уртыг олоорой.", "First find the length of each displacement."),
             [f"{S(t[o[0]])} < {S(t[o[1]])}", f"{S(t[o[1]])} < {S(t[o[2]])}"])


@G.kind("multi-step", 3, [(15, (3, 4), (5, 12), 1, 13), (10, (4, 3), (8, 15), 0, 17), (17, (15, 8), (-3, 4), 1, 10)])
def _(v, p, q, i, r):
    a, b = Q(ln(*p)), Q(ln(*q))
    c, f = Q(v) * p[i] / a, Q(q[i]) / b
    assert c == r * f and c > 0 and max(v, r) <= 20
    same_ = ("Хоёр дрон үргэлж ижил өндөрт байна.", "The two drones are always at the same height.") if i else ("Хоёр дрон үргэлж нэг босоо шулуун дээр байна.", "The two drones are always on one vertical line.")
    w = (("босоо", "Хоёр дахь"), ("vertical", "second")) if i else (("хэвтээ", "Эхний"), ("horizontal", "first"))

    def u(x):
        return f"{n(x)} м/с", f"{n(x)} m/s"
    e1, e2 = f"{v} \\cdot {ex(Q(p[i]) / a)} = {ex(c)}", f"s \\cdot {ex(f)} = {ex(c)}"
    return P(f"Хоёр дрон нэг цэгээс зэрэг хөдөлж, тогтмол хурдтай шулуун ниснэ. Нэг нь ${vc(*p)}$ векторын чиглэлд ${v}$ м/с хурдтай, нөгөө нь ${vc(*q)}$ векторын чиглэлд ниснэ. $x$ тэнхлэг хэвтээ, $y$ тэнхлэг эгц дээш чиглэнэ. {same_[0]} Нөгөө дроны хурд хэдэн м/с вэ?",
             f"Two drones start together from one point and fly in straight lines at constant speeds. One flies in the direction of ${vc(*p)}$ at ${v}$ m/s, the other in the direction of ${vc(*q)}$. The $x$-axis is horizontal and the $y$-axis points straight up. {same_[1]} What is the speed of the other drone in m/s?", u(r),
             [(u(v), "same-speed", ("Чиглэл нь өөр тул ижил хурдтай дронууд энэ нөхцөлийг хангахгүй.", "The directions differ, so drones with equal speeds do not meet this condition.")),
              (u(c), "component-only", (f"Энэ бол хурдны {w[0][0]} координат. Бүтэн хурд үүнээс их.", f"That is only the {w[1][0]} component of the velocity. The whole speed is greater.")),
              (u(Q(v) * p[i] / q[i]), "not-unit", ("Чиглэлийн векторуудыг уртад нь хуваалгүй хэрэглэжээ.", "The direction vectors were used without dividing them by their lengths."))],
             (f"{w[0][1]} координатууд нь тэнцүү байна. Нэг дроных: ${e1}$ м/с. Нөгөө дроны хурдыг $s$ гэвэл ${e2}$, $s = {r}$ м/с.", f"The {w[1][1]} components of the velocities are equal. For the first drone it is ${e1}$ m/s. Let the speed of the other one be $s$: ${e2}$, so $s = {r}$ m/s."),
             ("Дрон бүрийн хурдыг нэгж векторын тусламжтай координатаар бичээрэй. Ямар координат нь тэнцүү байх ёстой вэ?", "Write each velocity with its components, using a unit vector. What component must be equal for both?"),
             [f"Eq(Rational({v * p[i]}, {a}), Rational({r * q[i]}, {b}))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Multi-step problems"),
         ("Чиглэл ба уртын нөхцөлийг тус тусад нь тэгшитгэл болгоно.", "Turn the condition on the direction and the one on the length into separate equations."),
         ("Чиглэл, урт, параллель байх нөхцөлийг нэг бодлогод хослуулна.", "Combine direction, length and the condition for parallel vectors in one problem."),
         ("$\\vec{d}$ вектортой параллель вектор бүрийг $t\\vec{d}$ гэж бичнэ. Дараа нь үлдсэн нөхцөлөөс $t$-г олно.", "Write every vector parallel to $\\vec{d}$ as $t\\vec{d}$. Then find $t$ from the condition that is left."))


@H.kind("reverse", 2, [((3, -1), 1, 4), ((-2, 5), 1, 9), ((1, 2), -1, -12)])
def _(d, e, s):
    t = Q(s, sum(d))
    assert t * e > 0 and t.is_Integer
    v = (t * d[0], t * d[1])
    r = ln(*v)
    w = ("ижил", "the same direction as") if e > 0 else ("эсрэг", "the opposite direction to")
    return P(f"$\\vec{{v}}$ вектор ${vc(*d)}$ вектортой {w[0]} чиглэлтэй. Хоёр координатынх нь нийлбэр ${s}$. $|\\vec{{v}}|$-г яг утгаар олоорой.", f"The vector $\\vec{{v}}$ has {w[1]} ${vc(*d)}$. The sum of its two components is ${s}$. Find the exact value of $|\\vec{{v}}|$.", n(r),
             [(n(abs(s)), "sum-is-length", ("Энэ бол координатуудын нийлбэрийн хэмжээ. Урт нь өөр.", "That is the size of the sum of the components. The length is different.")), (n(ln(*d)), "not-scaled", (f"Энэ бол ${vc(*d)}$ векторын урт.", f"That is the length of ${vc(*d)}$.")), (n(r**2), "square", ("Энэ бол уртын квадрат. Язгуур гаргах үлджээ.", "That is the square of the length. The root still has to be taken.")), (n(abs(s) * ln(*d)), "wrong-factor", (f"Үржүүлэгчийг олохдоо өгсөн нийлбэрийг ${vc(*d)}$ векторын координатуудын нийлбэрт хуваана.", f"To find the multiplier, divide the given sum by the sum of the components of ${vc(*d)}$."))],
             (f"$\\vec{{v}} = t \\cdot {vc(*d)}$ гэвэл ${sum(d)}t = {s}$, $t = {t}$. $\\vec{{v}} = {vc(*v)}$, $|\\vec{{v}}| = {ex(r)}$.", f"Let $\\vec{{v}} = t \\cdot {vc(*d)}$. Then ${sum(d)}t = {s}$ and $t = {t}$. $\\vec{{v}} = {vc(*v)}$, so $|\\vec{{v}}| = {ex(r)}$."),
             (f"$\\vec{{v}} = t \\cdot {vc(*d)}$ гэж бичээрэй.", f"Write $\\vec{{v}} = t \\cdot {vc(*d)}$."), [f"Eq({v[0]} + ({v[1]}), {s})", z(r**2, v[0]**2 + v[1]**2)])


@H.kind("figure", 2, [((-4, -1), (0, 1), (1, 2), (2, 5)), ((-5, 1), (-1, -2), (8, 6), (3, 1)), ((1, 0), (0, 3), (6, -2), (3, 2))])
def _(a, b, d, r):
    s, m = (b[0] - a[0], b[1] - a[1]), ln(*d)
    t = sp.nsimplify(ln(*s) / m)
    w = (t * d[0], t * d[1])
    D_ = (a[0] + w[0], a[1] + w[1])
    assert t > 0 and t != 1 and r == (b[0] + w[0], b[1] + w[1]) and s[0] * w[1] != s[1] * w[0]
    assert {ln(p[0] - q[0], p[1] - q[1]) for p, q in ((a, b), (b, r), (r, D_), (D_, a))} == {ln(*s)}
    AB, AD, BC = ov("AB"), ov("AD"), ov("BC")
    e = f"{vc(f'{b[0]} + {b_(w[0])}', f'{b[1]} + {b_(w[1])}')} = {vc(*r)}"
    return P(f"$ABCD$ ромбын $AB$ талыг зурагт өгчээ. ${AD}$ вектор ${vc(*d)}$ вектортой ижил чиглэлтэй. $C$ оройн координатыг олоорой.", f"The figure shows the side $AB$ of the rhombus $ABCD$. The vector ${AD}$ has the same direction as ${vc(*d)}$. Find the coordinates of $C$.", V(*r),
             [(V(b[0] + d[0], b[1] + d[1]), "length-ignored", (f"${vc(*d)}$ вектор зөвхөн чиглэлийг заана. Урт нь ромбын талтай тэнцүү биш.", f"The vector ${vc(*d)}$ gives only the direction. Its length is not the side of the rhombus.")),
              (V(*D_), "other-vertex", ("Энэ бол $D$ орой. $C$ оройг асуусан.", "That is the vertex $D$. The question asks for $C$.")),
              (V(b[0] - w[0], b[1] - w[1]), "opposite", (f"${BC}$ векторыг эсрэг чиглэлтэй авчээ.", f"The vector ${BC}$ was taken with the opposite direction."))],
             (f"${AB} = {vc(*s)}$, $|{AB}| = {ex(ln(*s))}$. ${AD} = t \\cdot {vc(*d)}$, $t > 0$ гэвэл урт нь ${ex(m)}t = {ex(ln(*s))}$ тул $t = {ex(t)}$, ${AD} = {vc(*w)}$. Ромбод ${BC} = {AD}$ тул $C$ цэг: ${e}$.", f"${AB} = {vc(*s)}$ and $|{AB}| = {ex(ln(*s))}$. Let ${AD} = t \\cdot {vc(*d)}$ with $t > 0$. Its length gives ${ex(m)}t = {ex(ln(*s))}$, so $t = {ex(t)}$ and ${AD} = {vc(*w)}$. In a rhombus ${BC} = {AD}$, so the point $C$ is ${e}$."),
             (f"Ромбын бүх тал тэнцүү. Эхлээд ${AD}$ векторын уртыг олоорой.", f"All sides of a rhombus are equal. First find the length of ${AD}$."),
             [z((r[0] - b[0])**2 + (r[1] - b[1])**2, s[0]**2 + s[1]**2), f"Eq(({r[0] - b[0]})*({d[1]}), ({r[1] - b[1]})*({d[0]}))"],
             fig=plane(x=(-6, 6), y=(-4, 6), points=[(*a, "A"), (*b, "B")], paths=[[a, b]]))


def quad(*p):
    """The corners in this order make a convex quadrilateral."""
    c = [(p[(i+1) % 4][0] - p[i][0]) * (p[(i+2) % 4][1] - p[(i+1) % 4][1]) - (p[(i+1) % 4][1] - p[i][1]) * (p[(i+2) % 4][0] - p[(i+1) % 4][0]) for i in range(4)]
    return all(x > 0 for x in c) or all(x < 0 for x in c)


@H.kind("figure", 2, [((-2, 2), (0, 3), (5, 1), 3), ((-4, -2), (2, -4), (3, 2), Q(1, 2)), ((4, 1), (3, -2), (-4, -5), 2)])
def _(a, b, c, k):
    u = (b[0] - a[0], b[1] - a[1])
    w = (int(k * u[0]), int(k * u[1]))
    d = (c[0] - w[0], c[1] - w[1])
    assert quad(a, b, c, d)
    ks, AB, DC, CD = rat(k), ov("AB"), ov("DC"), ov("CD")
    e = f"{vc(f'{c[0]} - {b_(w[0])}', f'{c[1]} - {b_(w[1])}')} = {vc(*d)}"
    return P(f"$ABCD$ трапецын $A$, $B$, $C$ оройг зурагт өгчээ. ${DC} = {ks} \\cdot {AB}$. $D$ оройн координатыг олоорой.", f"The figure shows the vertices $A$, $B$ and $C$ of the trapezoid $ABCD$. ${DC} = {ks} \\cdot {AB}$. Find the coordinates of $D$.", V(*d),
             [(V(c[0] + w[0], c[1] + w[1]), "wrong-way", (f"${CD} = {ks} \\cdot {AB}$ гэж авчээ. ${DC}$ ба ${CD}$ эсрэг чиглэлтэй.", f"This uses ${CD} = {ks} \\cdot {AB}$. But ${DC}$ and ${CD}$ have opposite directions.")), (V(c[0] - u[0], c[1] - u[1]), "parallelogram", (f"Энэ цэгийн хувьд ${DC} = {AB}$ буюу параллелограмм гарна.", f"With this point ${DC} = {AB}$, which gives a parallelogram.")), (V(*w), "vector-is-point", (f"Энэ бол ${DC}$ векторын координат.", f"Those are the components of ${DC}$.")), (V(d[1], d[0]), "swapped")],
             (f"${AB} = {vc(*u)}$, ${DC} = {vc(*w)}$. $D$ цэг: ${e}$.", f"${AB} = {vc(*u)}$, ${DC} = {vc(*w)}$. The point $D$: ${e}$."),
             (f"${DC}$ векторын төгсгөл нь $C$. Төгсгөлөөс эхлэл рүү хэрхэн буцах вэ?", f"The vector ${DC}$ ends at $C$. How do you get back from the end to the start?"),
             [f"Eq({c[i]} - ({d[i]}), {S(k)}*({u[i]}))" for i in (0, 1)],
             fig=plane(x=(-6, 6), y=(-6, 4), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[a, b], [b, c]]))


@H.kind("multi-step", 3, [((2, -1), 10, 8), ((1, 3), 12, 6), ((4, 6), 19, 10)])
def _(d, L_, k):
    g = math.gcd(*d)
    s = (d[0] // g, d[1] // g)
    assert k == sum(1 for x in range(-L_, L_ + 1) for y in range(-L_, L_ + 1) if (x, y) != (0, 0) and x * d[1] == y * d[0] and x * x + y * y < L_ * L_)
    q, m = s[0]**2 + s[1]**2, k // 2
    raw = 2 * max(t for t in range(20) if t * t * (d[0]**2 + d[1]**2) < L_**2)
    return P(f"${vc(*d)}$ вектортой параллель, хоёр координат нь бүхэл тоо, урт нь {W(L_, 'abl')} бага, тэг вектороос ялгаатай хэдэн вектор байх вэ?", f"How many nonzero vectors with integer components are parallel to ${vc(*d)}$ and have length less than ${L_}$?", n(k),
             [(n(m), "one-way", ("Эсрэг чиглэлтэй векторууд ч параллель.", "Vectors with the opposite direction are parallel too.")), (n(k + 1), "zero-counted", ("Тэг векторыг ч тоолсон эсэхээ шалгаарай.", "Check whether you counted the zero vector.")), (n(raw), "not-shortest", (f"Зөвхөн ${vc(*d)}$ векторыг бүхэл тоогоор үржүүлжээ. Энэ чиглэлд түүнээс богино нь ч бий.", f"Only whole multiples of ${vc(*d)}$ were taken. There are shorter vectors in this direction.")), (n(k + 2), "too-long", ("Хамгийн урт хоёр векторын уртыг шалгаарай.", "Check the length of the two longest vectors."))],
             (f"Ийм вектор бүр $t \\cdot {vc(*s)}$ хэлбэртэй, $t$ нь тэгээс ялгаатай бүхэл тоо. ${q}t^2 < {L_**2}$ тул $|t| \\le {m}$. Хоёр чиглэлд нийт ${k}$ вектор.", f"Each of them is $t \\cdot {vc(*s)}$, where $t$ is an integer other than zero. ${q}t^2 < {L_**2}$ gives $|t| \\le {m}$. In both directions together there are ${k}$ vectors."),
             ("Энэ чиглэлд бүхэл координаттай хамгийн богино векторыг эхлээд олоорой.", "First find the shortest vector with integer components in this direction."),
             [f"{q}*{m}**2 < {L_**2}", f"{q}*{m+1}**2 >= {L_**2}", f"Eq(2*{m}, {k})"])


@H.kind("figure", 3, [(4, "AC"), (6, "BE"), (2, "DF")])
def _(s, v):
    t3 = sp.sqrt(3)
    X = {"A": (0, 0), "B": (1, 0), "C": (Q(3, 2), t3 / 2), "D": (1, t3), "E": (0, t3), "F": (Q(-1, 2), t3 / 2)}
    r = tuple(sp.nsimplify(s * (X[v[1]][i] - X[v[0]][i])) for i in (0, 1))
    h = dif(HEX, *v)
    way = {"AC": "$A \\to B \\to C$", "BE": "$B \\to A \\to F \\to E$", "DF": "$D \\to E \\to F$"}[v]
    return P(f"Зурагт ${s}$ нэгж талтай $ABCDEF$ зөв зургаан өнцөгт өгчээ. $x$ тэнхлэг ${ov('AB')}$ вектортой ижил чиглэлтэй, $y$ тэнхлэг дээш чиглэнэ. ${ov(v)}$ векторын координатыг яг утгаар бичээрэй.", f"The figure shows the regular hexagon $ABCDEF$ with side ${s}$ units. The $x$-axis has the direction of ${ov('AB')}$ and the $y$-axis points up. Write the exact components of ${ov(v)}$.", V(*r),
             [(V(r[0], -r[1]), "sign"), (V(-r[0], -r[1]), "opposite"), (V(r[1], r[0]), "swapped"), (V(-r[0], r[1]), "sign")],
             (f"Ташуу тал $x$ тэнхлэгтэй $60^\\circ$ өнцөг үүсгэдэг тул хэвтээ чиглэлд ${ex(Q(s, 2))}$, босоо чиглэлд ${ex(t3 * s / 2)}$ нэгж явна. {way} замаар шилжилтүүдийг тоолбол ${vc(*r)}$.", f"A slanted side makes $60^\\circ$ with the $x$-axis, so it goes ${ex(Q(s, 2))}$ units across and ${ex(t3 * s / 2)}$ units up or down. Counting the moves along {way} gives ${vc(*r)}$."),
             ("Нэг ташуу тал хэвтээ ба босоо чиглэлд хэдэн нэгж явдгийг эхлээд олоорой.", "First find how far one slanted side goes across and how far up or down."),
             [f"Abs(N({sp.sstr(r[i])}) - ({s * h[i]})) < 10**(-9)" for i in (0, 1)],
             fig=geo_fig(*hexagon(False), show=list("ABCDEF"), height=190))


@H.kind("multi-step", 3, [(10, 8), (9, 7), (12, 10)])
def _(s, L_):
    r = Q(s * s - L_ * L_, 4)
    x = sp.Symbol("x")
    sol = sp.solve(x**2 + (s - x)**2 - L_**2, x)
    assert len(sol) == 2 and all(0 < c < s for c in sol) and r.is_Integer
    e1, e2 = f"{s*s} = {L_*L_} + 2xy", f"xy = {2*r}"
    return P(f"$(x,\\ y)$ векторын урт ${L_}$, $x > 0$, $y > 0$, $x + y = {s}$. Катетууд нь $x$ ба $y$ байх тэгш өнцөгт гурвалжны талбайг олоорой.", f"The vector $(x,\\ y)$ has length ${L_}$, and $x > 0$, $y > 0$, $x + y = {s}$. Find the area of the right triangle with legs $x$ and $y$.", n(r),
             [(n(2 * r), "half-forgotten", ("Энэ бол $xy$. Талбай нь түүний хагас.", "That is $xy$. The area is half of it.")), (n(4 * r), "doubled", ("Энэ бол $2xy$.", "That is $2xy$.")), (n(Q(s * L_, 2)), "wrong-legs", ("Нийлбэр ба урт нь энэ гурвалжны катет биш.", "The sum and the length are not the legs of this triangle."))],
             (f"$(x + y)^2 = x^2 + y^2 + 2xy$ тул ${e1}$, ${e2}$. Талбай нь $\\frac{{xy}}{{2}} = {r}$.", f"$(x + y)^2 = x^2 + y^2 + 2xy$, so ${e1}$ and ${e2}$. The area is $\\frac{{xy}}{{2}} = {r}$."),
             ("$x$, $y$-ийг тусад нь олох шаардлагагүй. $x + y$ нийлбэрийг квадрат зэрэгт дэвшүүлээрэй.", "You do not need $x$ and $y$ separately. Square the sum $x + y$."),
             [f"Eq(expand(({sp.sstr(sol[0])})*({s} - ({sp.sstr(sol[0])}))/2), {r})", f"Eq(expand(({sp.sstr(sol[0])})**2 + ({s} - ({sp.sstr(sol[0])}))**2), {L_**2})"])


def bounce(a, d, W_, H_, stop):
    """The points where a ball meets the edges of a W_ by H_ table, until stop(point)."""
    p, v, hits = [Q(c) for c in a], list(d), []
    while len(hits) < 200:
        t = min(Q((W_ if v[0] > 0 else 0) - p[0], v[0]), Q((H_ if v[1] > 0 else 0) - p[1], v[1]))
        p = [p[0] + t * v[0], p[1] + t * v[1]]
        hits.append(tuple(p))
        if stop(p):
            return hits
        if p[0] in (0, W_):
            v[0] = -v[0]
        if p[1] in (0, H_):
            v[1] = -v[1]
    raise AssertionError("never stops")


@H.kind("figure", 3, [((0, 4), (1, -2), 5, 7, "R"), ((0, 6), (2, -3), 6, 7, "R"), ((1, 0), (2, 1), 7, 5, "T")])
def _(a, d, W_, H_, end):
    m, r = bounce(a, d, W_, H_, (lambda p: p[0] == W_) if end == "R" else (lambda p: p[1] == H_))
    w = ("доод", "bottom", "баруун", "right") if end == "R" else ("баруун", "right", "дээд", "top")
    nv = (d[0], -d[1]) if end == "R" else (-d[0], d[1])
    no = (W_, a[1]) if end == "R" else (a[0], H_)
    b = (a[0] + d[0], a[1] + d[1])
    return P(f"Зурагт ширээг дээрээс нь харуулав. Бөмбөг $A$ цэгээс зурсан векторын чиглэлд шулуун өнхөрч, {w[0]} хашлагыг мөргөөд ойв. Ойхын өмнө чиглэлийг нь ${vc(*d)}$, ойсны дараа ${vc(*nv)}$ вектор заана. Бөмбөг дараа нь {w[2]} хашлагыг мөргөх цэгийн координатыг олоорой.",
             f"The figure shows a table from above. A ball rolls straight from the point $A$ in the direction of the drawn vector and bounces off the {w[1]} edge. Its direction is ${vc(*d)}$ before the bounce and ${vc(*nv)}$ after it. Find the coordinates of the point where the ball then hits the {w[3]} edge.", V(*r),
             [(V(*m), "first-hit", (f"Энэ бол {w[0]} хашлагыг мөргөсөн цэг.", f"That is the point where it hits the {w[1]} edge.")), (V(*no), "same-line", ("Бөмбөг тэнхлэгтэй параллель өнхрөөгүй. Байрлалыг нь вектороор олоорой.", "The ball does not roll parallel to an axis. Find its position with the vectors.")), (V(r[1], r[0]), "swapped"), (V(r[0] + (end != "R"), r[1] + (end == "R")), "arith")],
             (f"$A{vc(*a)}$ цэгээс {w[0]} хашлагад ${vc(*m)}$ цэгт хүрнэ. Эндээс ${vc(*nv)}$ чиглэлд явбал {w[2]} хашлагад ${vc(*r)}$ цэгт хүрнэ.", f"From $A{vc(*a)}$ the ball reaches the {w[1]} edge at ${vc(*m)}$. From there it goes in the direction ${vc(*nv)}$ and reaches the {w[3]} edge at ${vc(*r)}$."),
             (f"Эхлээд бөмбөг {w[0]} хашлагыг хаана мөргөхийг олоорой.", f"First find where the ball hits the {w[1]} edge."),
             [f"Eq(({m[0]} - ({a[0]}))*({d[1]}), ({m[1]} - ({a[1]}))*({d[0]}))", f"Eq(({r[0]} - {m[0]})*({nv[1]}), ({r[1]} - {m[1]})*({nv[0]}))"],
             fig=plane(x=(-1, 8), y=(-1, 8), points=[(*a, "A")], paths=arrow(a, b, .4) + [[(0, 0), (W_, 0), (W_, H_), (0, H_), (0, 0)]], blue=[2]))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Нөхцөл бүрийг вектороор бичээд, тоолж эсвэл тэгшитгэл бодож дуусгана.", "Write each condition with vectors, then finish by counting or by solving an equation."),
          ("Вектор, тэгш хэм, тооллын санааг нэгтгэж шийдвэрлэнэ.", "Bring together vectors, symmetry and counting."),
          ("Зураг зураарай. $\\vec{d}$ вектортой параллель векторыг $t\\vec{d}$ хэлбэрээр, уртыг квадратаар нь бичээрэй.", "Draw a picture. Write a vector parallel to $\\vec{d}$ as $t\\vec{d}$, and lengths with their squares."))


@X_.kind("figure", 4, [("hex", 18), ("oct", 32), ("grid", 24)])
def _(s, k):
    if s == "grid":
        p = {f"p{i}{j}": (i, j) for i in range(3) for j in range(3)}
        ob = [seg(f"p{i}0", f"p{i}2") for i in range(3)] + [seg(f"p0{j}", f"p2{j}") for j in range(3)]
        st = ("Зурагт дөрвөн ижил квадратын $9$ оройг цэгээр тэмдэглэжээ.", "The figure shows four equal squares, with their $9$ vertices marked by dots.")
    else:
        N_ = 6 if s == "hex" else 8
        p = {f"p{i}": (math.cos(2 * math.pi * (i + .5) / N_), math.sin(2 * math.pi * (i + .5) / N_)) for i in range(N_)}
        ob = [seg(f"p{i}", f"p{(i+1) % N_}") for i in range(N_)]
        st = (f"Зурагт зөв {'зургаан' if N_ == 6 else 'найман'} өнцөгтийн ${N_}$ оройг цэгээр тэмдэглэжээ.", f"The figure shows a regular {'hexagon' if N_ == 6 else 'octagon'} with its ${N_}$ vertices marked by dots.")
    N_ = len(p)
    ds = []
    for a, b in permutations(p, 2):
        if not any(same(dif(p, a, b), q) for q in ds):
            ds.append(dif(p, a, b))
    assert len(ds) == k
    al = N_ * (N_ - 1)
    if s == "grid":
        why = ("Квадратын талыг нэгж болгоё. Координат бүр $-2$, $-1$, $0$, $1$, $2$ гэсэн таван утга авч чадна. $5 \\cdot 5 = 25$ боломжоос тэг векторыг хасвал $24$.", "Take the side of a square as the unit. Each component can take the five values $-2$, $-1$, $0$, $1$, $2$. From the $5 \\cdot 5 = 25$ cases remove the zero vector: $24$.")
        hint = ("Векторыг хэвтээ ба босоо шилжилтээр нь бичээрэй. Координат бүр ямар утга авч чадах вэ?", "Write a vector by its horizontal and vertical move. What values can each component take?")
    else:
        m1, m2 = f"{N_} \\cdot {N_ - 1} = {al}", f"\\frac{{{al} - {N_}}}{{2}} + {N_} = {k}"
        why = (f"Нийт ${m1}$ сум бий. Төвийг дайрдаггүй сум бүрд төвийн нөгөө талд тэнцүү ганц сум олдоно. Төвийг дайрсан ${N_}$ сум ийм хосгүй. ${m2}$.", f"There are ${m1}$ arrows. Every arrow that does not pass through the centre has exactly one equal arrow on the other side of the centre. The ${N_}$ arrows through the centre have no such partner. ${m2}$.")
        hint = ("Нэг сум авч, түүнтэй тэнцүү нь хаана байгааг олоорой. Ямар сумнуудад ийм хос байхгүй вэ?", "Take one arrow and find where an equal one lies. What arrows have no such partner?")
    return P(f"{st[0]} Эхлэл ба төгсгөл нь эдгээр цэгийн ялгаатай хоёр байх бүх сумыг төсөөлөөрэй. Эдгээр сум хэдэн ялгаатай вектор өгөх вэ? Тэнцүү векторуудыг нэг гэж тоолно.", f"{st[1]} Imagine every arrow that goes from one of these points to a different one. How many different vectors do these arrows give? Equal vectors count as one.", n(k),
             [(n(al), "all-arrows", ("Энэ бол бүх сумны тоо. Тэнцүү векторуудыг давхар тоолжээ.", "That is the number of all arrows. Equal vectors were counted more than once.")), (n(al // 2), "segments", ("Энэ бол цэгүүдийг холбосон хэрчмийн тоо. Нэг хэрчим хоёр эсрэг вектор өгөх ба тэнцүү векторуудыг нэг гэж тоолно.", "That is the number of segments between the points. One segment gives two opposite vectors, and equal vectors count as one.")), (n(k // 2), "direction-lost", ("Эсрэг векторууд ялгаатай.", "Opposite vectors are different.")), *others(k)], why, hint,
             [f"Eq({len(ds)}, {k})"], fig=geo_fig(p, ob + [circle(q, .035, fill=True) for q in p], height=180))


@X_.kind("reverse", 4, [((3, -4), 10, "y", (2, 1), (-19, 21)), ((5, 12), 13, "x", (-1, 2), (-15, 19)), ((4, 3), 5, "y", (1, 3), (2, 4))])
def _(d, L_, ax, l, r):
    t = Q(L_) / Q(ln(*d))
    a, (m, c) = sp.Symbol("a"), l
    st = (sp.Integer(0), a) if ax == "y" else (a, sp.Integer(0))
    v = (t * d[0], t * d[1])
    ends = [(st[0] + e * v[0], st[1] + e * v[1]) for e in (1, -1)]
    one, two = [sp.solve(q[1] - m * q[0] - c, a)[0] for q in ends]
    assert tuple(sorted((one, two))) == r
    ls = {(2, 1): "2x + 1", (-1, 2): "2 - x", (1, 3): "x + 3"}[l]
    A_ = f"A({'0,\\ a' if ax == 'y' else 'a,\\ 0'})"
    B1, B2 = [f"B{vc(*[sp.latex(x) for x in q])}" for q in ends]
    return P(f"${ov('AB')}$ вектор ${vc(*d)}$ вектортой параллель, урт нь ${L_}$. ${A_}$ бөгөөд $B$ цэг $y = {ls}$ шулуун дээр оршино. $a$-гийн бүх утгыг олоорой.", f"The vector ${ov('AB')}$ is parallel to ${vc(*d)}$ and has length ${L_}$. Its start is ${A_}$, and $B$ lies on the line $y = {ls}$. Find all values of $a$.", f"$a = {r[0]},\\ {r[1]}$",
             [(f"$a = {one}$", "one-only", ("Параллель вектор эсрэг чиглэлтэй ч байж болно. Өөр нэг хариу бий.", "A parallel vector may also point the opposite way. There is one more answer.")), (f"$a = {two}$", "one-only", ("Параллель вектор ижил чиглэлтэй ч байж болно. Өөр нэг хариу бий.", "A parallel vector may also have the same direction. There is one more answer.")), (f"$a = {-r[1]},\\ {-r[0]}$", "sign", ("Гишүүн шилжүүлэхдээ тэмдэг алджээ.", "A sign was lost when moving the terms.")), (f"$a = {r[0] + 1},\\ {r[1] + 1}$", "check-back")],
             (f"${ov('AB')} = {vc(*v)}$ эсвэл ${ov('AB')} = {vc(-v[0], -v[1])}$. Эхний тохиолдолд ${B1}$ тул $a = {one}$. Хоёр дахь тохиолдолд ${B2}$ тул $a = {two}$.", f"${ov('AB')} = {vc(*v)}$ or ${ov('AB')} = {vc(-v[0], -v[1])}$. In the first case ${B1}$ and $a = {one}$. In the second case ${B2}$ and $a = {two}$."),
             (f"Өгсөн чиглэл ба уртаар ${ov('AB')}$ векторын бүх боломжийг эхлээд бичээрэй.", f"First use the direction and the length to write every possible vector ${ov('AB')}$."),
             [f"Eq({q[1].subs(a, w)}, {m}*({q[0].subs(a, w)}) + ({c}))" for q, w in zip(ends, (one, two))] + [z(v[0]**2 + v[1]**2, L_**2)])


@X_.kind("figure", 4, [((-4, -3), (4, 1), (1, 2), (-3, 0)), ((-5, 1), (4, -2), (2, 2), (-1, 3)), ((-4, 5), (0, -3), (1, 0), (-1, 4))])
def _(a, b, c, d):
    u = (b[0] - a[0], b[1] - a[1])
    t = sp.Symbol("t")
    D_ = (c[0] - t * u[0], c[1] - t * u[1])
    q = (c[0] - b[0])**2 + (c[1] - b[1])**2
    s = sp.solve(sp.expand((D_[0] - a[0])**2 + (D_[1] - a[1])**2 - q), t)
    assert len(s) == 2 and 1 in s
    k = next(x for x in s if x != 1)
    assert (D_[0].subs(t, k), D_[1].subs(t, k)) == d and quad(a, b, c, d)

    def lt(i):
        return f"{c[i]} - {u[i]}t" if u[i] > 0 else (f"{c[i]} + {-u[i]}t" if c[i] else f"{-u[i]}t")
    Dt, AB, DC = f"D{vc(lt(0), lt(1))}", ov("AB"), ov("DC")
    return P("$ABCD$ нь адил хажуут трапец: $AB \\parallel DC$, $AD = BC$, гэхдээ $ABCD$ параллелограмм биш. $A$, $B$, $C$ оройг зурагт өгчээ. $D$ оройн координатыг олоорой.", "$ABCD$ is an isosceles trapezoid: $AB \\parallel DC$ and $AD = BC$, but $ABCD$ is not a parallelogram. The figure shows the vertices $A$, $B$ and $C$. Find the coordinates of $D$.", V(*d),
             [(V(c[0] - u[0], c[1] - u[1]), "parallelogram", ("Энэ цэгийн хувьд $ABCD$ параллелограмм болно.", "With this point $ABCD$ is a parallelogram.")), (V(c[0] + k * u[0], c[1] + k * u[1]), "wrong-way", ("$D$ цэгийг $C$ цэгийн буруу талд авчээ.", "The point $D$ was taken on the wrong side of $C$.")), (V(d[0] + 1, d[1]), "check-back"), (V(d[1], d[0]), "swapped")],
             (f"${AB} = {vc(*u)}$. ${DC} = t \\cdot {AB}$ гэвэл ${Dt}$. $AD^2 = BC^2 = {q}$ тэгшитгэлээс $t = 1$ эсвэл $t = {ex(k)}$. $t = 1$ үед параллелограмм, $t = {ex(k)}$ үед $D{vc(*d)}$.", f"${AB} = {vc(*u)}$. Let ${DC} = t \\cdot {AB}$, so ${Dt}$. The equation $AD^2 = BC^2 = {q}$ gives $t = 1$ or $t = {ex(k)}$. For $t = 1$ it is a parallelogram, for $t = {ex(k)}$ we get $D{vc(*d)}$."),
             (f"${DC} = t \\cdot {AB}$ гэж бичээд $D$ цэгийг $t$-ээр илэрхийлээрэй.", f"Write ${DC} = t \\cdot {AB}$ and express the point $D$ in terms of $t$."),
             [f"Eq(({c[0]-d[0]})*({u[1]}), ({c[1]-d[1]})*({u[0]}))", f"Eq(({d[0]-a[0]})**2 + ({d[1]-a[1]})**2, {q})", f"Ne({c[1]-d[1]}, {u[1]})"],
             fig=plane(x=(-6, 6), y=(-4, 6), points=[(*a, "A"), (*b, "B"), (*c, "C")], paths=[[a, b], [b, c]]))


@X_.kind("multi-step", 5, [((2, 3), 4), ((4, 1), 3), ((3, 4), 6)])
def _(c, k):
    p, q = c
    L_ = [(a, b) for a in range(1, 200) for b in range(1, 200) if -a * q == b * (p - a)]
    assert len(L_) == k and all((a - p) * (b - q) == p * q for a, b in L_)
    ls = ", ".join(V(*x) for x in L_)
    e1, e2 = f"-{q if q > 1 else ''}a = b({p} - a)", f"(a - {p})(b - {q}) = {p*q}"
    return P(f"$a$, $b$ нь натурал тоо. $A(a,\\ 0)$, $B(0,\\ b)$, $C{vc(*c)}$ цэгүүд нэг шулуун дээр оршино. Ийм хэдэн $(a,\\ b)$ хос байх вэ?", f"Let $a$ and $b$ be natural numbers. The points $A(a,\\ 0)$, $B(0,\\ b)$ and $C{vc(*c)}$ lie on one line. How many such pairs $(a,\\ b)$ are there?", n(k),
             [(n(2 * k), "negative-factors", ("Сөрөг үржигдэхүүнүүдийг ч тоолжээ. Тэгвэл $a$, $b$ хоёул натурал тоо байж чадахгүй.", "Negative factors were counted too. Then $a$ and $b$ cannot both be natural numbers.")), *others(k, 1, 2)],
             (f"${ov('AB')} = (-a,\\ b)$, ${ov('AC')} = ({p} - a,\\ {q})$ параллель тул ${e1}$. Үүнийг хувиргавал ${e2}$. Хосууд: {ls}.", f"${ov('AB')} = (-a,\\ b)$ and ${ov('AC')} = ({p} - a,\\ {q})$ are parallel, so ${e1}$. This can be written as ${e2}$. The pairs: {ls}."),
             ("Параллель байх нөхцөлийг бичээд, хоёр хаалтын үржвэр тоотой тэнцүү байх хэлбэрт оруулаарай.", "Write the condition for parallel vectors and bring it to the form where a product of two brackets equals a number."),
             [f"Eq({len(L_)}, {k})", *[f"Eq(({a} - {p})*({b} - {q}), {p*q})" for a, b in L_]])


@X_.kind("figure", 5, [((8, 3), (4, 3)), ((6, 5), (2, 1)), ((6, 4), (1, 2))])
def _(sz, d):
    W_, H_ = sz
    m = next(i for i in range(1, 60) if (i * W_ * d[1]) % (H_ * d[0]) == 0)
    X, Y = m * W_, m * W_ * d[1] // d[0]
    r = ln(X, Y)
    hits = bounce((0, 0), d, W_, H_, lambda p: p[0] in (0, W_) and p[1] in (0, H_))  # walked edge by edge
    path = [(Q(0), Q(0)), *hits]
    assert sp.simplify(sum(ln(q[0] - p[0], q[1] - p[1]) for p, q in zip(path, path[1:])) - r) == 0
    first = ln(*hits[0])
    return P(f"Зурагт ширээг дээрээс нь харуулав. Бөмбөг $A$ булангаас ${vc(*d)}$ векторын чиглэлд шулуун өнхөрнө. Босоо хашлага мөргөхөд чиглэлийн векторын эхний координат, хэвтээ хашлага мөргөхөд хоёр дахь координат нь тэмдгээ солино. Бөмбөг анх удаа аль нэг буланд хүртлээ туулах замын уртыг яг утгаар олоорой.",
             f"The figure shows a table from above. A ball rolls straight from the corner $A$ in the direction of the vector ${vc(*d)}$. At a vertical edge the first component of its direction vector changes sign, at a horizontal edge the second one does. Find the exact length of its path until it reaches a corner for the first time.", n(r),
             [(n(first), "first-bounce", ("Энэ бол эхний хашлага хүртэлх зам. Бөмбөг цааш өнхөрнө.", "That is the way to the first edge only. The ball rolls on.")), (n(ln(W_, H_)), "diagonal", ("Энэ бол ширээний диагональ. Бөмбөг өөр чиглэлд өнхөрнө.", "That is the diagonal of the table. The ball rolls in another direction.")), (n(2 * r), "doubled", ("Бөмбөг буланд үүнээс өмнө хүрнэ.", "The ball reaches a corner before that.")), (n(X + Y), "added-lengths")],
             (f"Ширээг хашлагаар нь дахин дахин эргүүлж дэлгэвэл бөмбөгийн зам шулуун болно. Хэвтээ шилжилт нь ${W_}$ гэсэн тоонд, босоо шилжилт нь ${H_}$ гэсэн тоонд хуваагдах хамгийн богино вектор ${vc(X, Y)}$. Урт нь ${ex(r)}$.", f"Flip the table over its edges again and again, and the path of the ball becomes straight. The shortest vector in this direction whose horizontal move is divisible by ${W_}$ and whose vertical move is divisible by ${H_}$ is ${vc(X, Y)}$. Its length is ${ex(r)}$."),
             ("Хашлага мөргөх бүрд бөмбөгийн чиглэлийг өөрчлөхийн оронд ширээг хашлагаар нь эргүүлж зураарай. Зам ямар харагдах вэ?", "At every bounce, instead of changing the direction of the ball, flip the table over its edge. What does the path look like then?"),
             [f"Eq({X}*{d[1]}, {Y}*{d[0]})", f"Eq(Mod({X}, {W_}), 0)", f"Eq(Mod({Y}, {H_}), 0)", z(r**2, X**2 + Y**2)],
             fig=plane(x=(-1, 9), y=(-1, 7), points=[(0, 0, "A")], paths=[[(0, 0), (W_, 0), (W_, H_), (0, H_), (0, 0)]]))


PARTS = [A, B, C, D, E_, F_, G, H, X_]
