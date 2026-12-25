# -*- coding: utf-8 -*-
"""Geometry · Foundations: points, lines, planes, segments and angles.

Skill: read a figure of points, lines and rays, decide how its lengths or
angles are related (part and whole, equal halves, equal or adding to 90 or 180
degrees), and turn that relation into one correct calculation.
What goes wrong: ray AB taken for ray BA, a reading taken for a length, lengths
added when the point is not between, one of two positions forgotten, equal
vertical angles added to 180, 90 and 180 swapped, a half taken for the whole.
Can do it: put an unfamiliar figure together from words, find every possible
position, and reach a length or an angle through several relations.

Only facts of this unit are used: no angle sum of a triangle, no parallel lines.
"""
from itertools import combinations, product
from math import ceil, cos, floor, radians, sin

from bank_kit import WHY, P, Part, Q, S, ang, arc, box_fig, circle, geo_fig, nline, note, prism_fig, pyramid_fig, rat, seg, table

UNIT, PREFIX = "foundations", "geo-fo"
TITLE = ("Үндэс: цэг, шулуун, өнцөг", "Foundations: Points, Lines & Angles")
BLURB = ("Цэг, шулуун, цацраг, хавтгай, тоон шулуун дээрх урт ба дундаж цэг, хэрчим ба өнцөг нэмэх, өнцгийн хосууд, биссектрис.",
         "Points, lines, rays and planes, lengths and midpoints on a number line, adding segments and angles, angle pairs, and bisectors.")
MASTERY = {
    "skill": ("Зураг дээрх хэрчим, өнцгүүдийн хамаарлыг таньж (хэсэг ба бүтэн, тэнцүү хагас, нийлбэр нь $90^\\circ$ эсвэл $180^\\circ$), урт ба өнцгийг олно.",
              "Recognise how the segments and angles of a figure are related (part and whole, equal halves, a sum of $90^\\circ$ or $180^\\circ$) and find lengths and angles."),
    "mistakes": [
        ("Шугам дээрх нэг уншилтыг урт гэж авах.", "Taking one reading on a ruler for the length."),
        ("Цэг хооронд нь ороогүй байхад хэрчмүүдийг нэмэх.", "Adding segments when the point is not between the other two."),
        ("Хоёр боломжит байрлалын нэгийг орхих.", "Leaving out one of two possible positions."),
        ("Босоо өнцгүүдийн нийлбэрийг $180^\\circ$ гэж авах.", "Making vertical angles add up to $180^\\circ$."),
        ("Гүйцээлт ба дүүргэгч өнцгийг солих.", "Swapping complementary and supplementary angles."),
        ("Биссектрисийн үүсгэсэн хагасыг бүтэн өнцөг гэж авах.", "Taking the half made by a bisector for the whole angle."),
    ],
    "canDo": ("Өгүүлбэрээр өгсөн дүрсийг өөрөө зурж, боломжтой бүх байрлалыг олж, хэд хэдэн хамаарлыг дараалан ашиглаж урт, өнцгийг олно.",
              "Draw a figure from its description, find every possible position, and use several relations in a row to find a length or an angle."),
}
WHY.update({
    "part-for-whole": ("Энэ нь зөвхөн нэг хэсэг. Бүтнийг асуусан.", "That is only one part. The whole is asked for."),
    "one-of-two": ("Өөр байрлал бас боломжтой. Нэг хариуг орхижээ.", "Another position is possible too. One answer is missing."),
    "wrong-relation": ("Эдгээр хэмжээ өөрөөр холбогдоно. Зургийг дахин хараарай.", "These measures are related in another way. Look at the figure again."),
    "ninety-for-180": ("$90^\\circ$ ба $180^\\circ$-ыг сольжээ.", "$90^\\circ$ and $180^\\circ$ are swapped."),
    "stopped-early": ("Энэ нь завсрын үр дүн. Асуусан хэмжээг олох үлджээ.", "That is a step on the way, not what the question asks for."),
    "miscount": ("Нэг бүрчлэн дахин тоолоорой.", "Count again, one at a time."),
    "wrong-idea": ("Нөхцөлийг дахин уншиж, зураг зурж шалгаарай.", "Read the condition again and test it with a sketch."),
    "arith": ("Тооцоондоо алдсан байна. Алхам бүрийг шалгаарай.", "There is a slip in the arithmetic. Check each step."),
})


# --- helpers ------------------------------------------------------------------
def num(v):
    v = Q(v)
    return f"{float(v):g}" if v.q in (2, 5, 10) else rat(v)


def n(v):
    return f"${num(v)}$"


def w(v, tag, mn, en):
    return (v if isinstance(v, (tuple, str)) else n(v), tag, (mn, en))


def br(v):
    """A number after a sign: brackets only when it is negative."""
    return f"({num(v)})" if v < 0 else num(v)


def two(a, b):
    """Two values, the smaller first."""
    a, b = sorted((Q(a), Q(b)))
    return f"${num(a)}$, ${num(b)}$"


def pair(a, b):
    return f"$({num(a)},\\ {num(b)})$"


def tx(a, b=0, x="x"):
    t = x if a == 1 else f"{a}{x}"
    return t if not b else f"{t} {'+' if b > 0 else '-'} {abs(b)}"


def lab(a, b=0):
    """The same expression as a label in a figure."""
    return tx(a, b).replace("-", "\u2212")


def pol(r, d):
    return (r * cos(radians(float(d))), r * sin(radians(float(d))))


def star(rays=None, lines=(), angs=(), r=4.4, height=190):
    """Rays from O at the given degrees, and lines through O as (letter, opposite letter, degrees of the first).
    angs: (from, to, label or None[, options])."""
    rays = rays or {}
    pts = {"O": (0, 0), **{i: pol(r, d) for i, d in rays.items()}}
    objs = []
    for a, b, d in lines:
        pts[a], pts[b] = pol(r, d), pol(r, d + 180)
        objs.append({"kind": "line", "from": a, "to": b})
    objs += [{"kind": "ray", "from": "O", "to": i} for i in rays]
    objs += [ang("O", a, b, t[0], **(t[1] if len(t) > 1 else {})) for a, b, *t in angs]
    return geo_fig(pts, objs, show=pts, height=height)


def cross(u, labels, tilt=0, height=170):
    """Two crossing lines, u degrees between them. labels {1..4}: 1 is the angle of u degrees, the rest go anticlockwise.
    Expressions are long, so angles 1 and 3 then open sideways and the text sits well inside."""
    long = any("x" in t for t in labels.values())
    if long:
        tilt = -u / 2
    pts = {"o": (0, 0), "a": pol(4.6, tilt), "b": pol(4.6, tilt + u), "c": pol(4.6, tilt + 180), "d": pol(4.6, tilt + u + 180)}
    q = {1: ("a", "b"), 2: ("b", "c"), 3: ("c", "d"), 4: ("d", "a")}
    objs = [seg("a", "c"), seg("b", "d")] + [ang("o", *q[k], None if long else t) for k, t in labels.items()]
    if long:
        for k, t in labels.items():
            pts[f"t{k}"] = {1: (2.4, 0), 2: (0, 1.75), 3: (-2.4, 0), 4: (0, -1.75)}[k]
            objs.append(note(f"t{k}", t, color="accent"))
    return geo_fig(pts, objs, height=height)


def axis(pts):
    """The number line from -8 to 8. A lettered point replaces its tick, so its letter goes above the line, clear of the numbers."""
    fig = nline(-8, 8, 1, pts)
    fig["geo"]["objects"] = [o for o in fig["geo"]["objects"] if o.get("from") not in {f"a{v + 8}" for _, v in pts}]
    return fig


ASN = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}


def claim(mn, en, right, no, why, hint):
    """no: feedback for the two other words, then for a fourth reply."""
    rest = [k for k in "ASN" if k != right]
    return P(f"Дараах өгүүлбэр хэр олон тохиолдолд үнэн бэ? «{mn}» Хариуг «үргэлж», «заримдаа» эсвэл «хэзээ ч үгүй» гэж бичээрэй.", f"How often is this statement true? “{en}” Write always, sometimes or never.",
             ASN[right], [(ASN[k], "wrong-idea", no[i]) for i, k in enumerate(rest)] + [(("зөвхөн нэг тохиолдолд", "in exactly one case"), "wrong-idea", no[2])], why, hint, None)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Цэг, шулуун, цацраг, хавтгай", "Points, lines, rays and planes"),
         ("Зургийг анхааралтай уншаарай. Нэг шулуун, нэг цацрагийг хоёр удаа бүү тоолоорой.", "Read the figure carefully. Do not count the same line or ray twice."),
         ("Цэг, шулуун, цацраг, хавтгайг таньж нэрлэх, тоолох.", "Recognise, name and count points, lines, rays and planes."),
         ("Хоёр цэг нэг шулууныг, нэг шулуун дээр оршдоггүй гурван цэг нэг хавтгайг тодорхойлно.", "Two points fix one line. Three points that are not on one line fix one plane."))

A1 = [
    (dict(A=(0, 0), B=(1.5, 3.2), C=(4, 1), D=(5.5, -2.2), E=(8, 2)), "ACE", "BC"),
    (dict(K=(0, 3), L=(2, 0), M=(3, 2.25), N=(8, 1), P=(6, 4)), "KMN", "MP"),
    (dict(P=(0, 0), Q=(3, 3), R=(6.5, -1), S=(4, 1), T=(8, 2)), "PST", "QS"),
]


@A.kind("figure", 1, [(0,), (1,), (2,)])
def _(i):
    pts, tri, other = A1[i]
    col = lambda t: abs((pts[t[1]][0] - pts[t[0]][0]) * (pts[t[2]][1] - pts[t[0]][1]) - (pts[t[2]][0] - pts[t[0]][0]) * (pts[t[1]][1] - pts[t[0]][1]))
    T = ["".join(c) for c in combinations(sorted(pts), 3)]
    assert [t for t in T if col(t) < 1e-9] == [tri] and all(col(t) > 2 for t in T if t != tri)
    name = lambda t: ", ".join(f"${c}$" for c in t)
    bad = [t for t in T if t != tri and set(other) <= set(t)][:2] + [t for t in T if t != tri and not set(other) <= set(t)][:2]
    a, b, c = (pts[k] for k in tri)
    s = lambda v: S(Q(str(v)))
    return P("Зурагт хоёр шулуун, таван цэг байна. Коллинеар гурван цэгийг таслалаар зааглан бичээрэй.", "The figure shows two lines and five points. Write the three collinear points, separated by commas.",
             name(tri), [w(name(t), "wrong-idea", "Коллинеар цэгүүд бүгд нэг шулуун дээр оршино. Эдгээр нь тийм биш.", "Collinear points all lie on one line. These do not.") for t in bad],
             (f"${tri[0]}$, ${tri[1]}$, ${tri[2]}$ гурвуулаа нэг шулуун дээр байна. Нөгөө шулуун дээр зөвхөн ${other[0]}$ ба ${other[1]}$ бий.", f"${tri[0]}$, ${tri[1]}$ and ${tri[2]}$ are all on one line. The other line has only ${other[0]}$ and ${other[1]}$ on it."),
             ("Шулуун бүр дээр хэдэн цэг байгааг тоолоорой.", "Count the points on each line."),
             [f"Eq(({s(b[0])}-{s(a[0])})*({s(c[1])}-{s(a[1])}), ({s(c[0])}-{s(a[0])})*({s(b[1])}-{s(a[1])}))"],
             fig=geo_fig(pts, [{"kind": "line", "from": tri[0], "to": tri[2]}, {"kind": "line", "from": other[0], "to": other[1]}], show=pts, height=170))


@A.kind("figure", 2, [(-2, 3, 0), (4, -1, 1), (-3, 2, 2)])
def _(a, b, mode):
    R = range(-8, 9)
    ray = lambda s, t: {x for x in R if (x - s) * (t - s) >= 0}
    segm = {x for x in R if min(a, b) <= x <= max(a, b)}
    sets = [ray(b, a) - segm, ray(a, b) - segm, ray(a, b) & ray(b, a)]
    v = len(sets[mode])
    q = [("$BA$ цацраг дээр байгаа боловч $AB$ хэрчим дээр байхгүй", "lie on the ray $BA$ but not on the segment $AB$"),
         ("$AB$ цацраг дээр байгаа боловч $AB$ хэрчим дээр байхгүй", "lie on the ray $AB$ but not on the segment $AB$"),
         ("$AB$ ба $BA$ цацраг дээр зэрэг орших", "lie on both rays $AB$ and $BA$")][mode]
    lst = ", ".join(f"${x}$" for x in sorted(sets[mode]))
    wr = [[(len(sets[1]), "wrong-idea", "Энэ нь $AB$ цацрагийн тоо. $BA$ цацраг $B$ цэгээс эхэлж $A$ цэгийг дайрна.", "That is for the ray $AB$. The ray $BA$ starts at $B$ and passes through $A$."), (len(ray(b, a)), "wrong-idea", "Хэрчим дээрх цэгүүдийг хасаагүй байна.", "The points of the segment were not taken out."), (v + 1, "miscount", "$A$ цэг хэрчим дээр байгаа тул тоолохгүй.", "The point $A$ is on the segment, so it does not count.")],
          [(len(sets[0]), "wrong-idea", "Энэ нь $BA$ цацрагийн тоо. $AB$ цацраг $A$ цэгээс эхэлж $B$ цэгийг дайрна.", "That is for the ray $BA$. The ray $AB$ starts at $A$ and passes through $B$."), (len(ray(a, b)), "wrong-idea", "Хэрчим дээрх цэгүүдийг хасаагүй байна.", "The points of the segment were not taken out."), (v + 1, "miscount", "$B$ цэг хэрчим дээр байгаа тул тоолохгүй.", "The point $B$ is on the segment, so it does not count.")],
          [(v - 2, "miscount", "$A$ ба $B$ цэг өөрсдөө хоёр цацраг дээр хоёуланд нь байна.", "The points $A$ and $B$ themselves are on both rays."), (17, "wrong-idea", "Энэ нь зурсан бүх бүхэл тоо. Хоёр цацрагийн давхцах хэсгийг олоорой.", "That is every integer drawn. Find the part where the two rays overlap."), (v - 1, "miscount", "Энэ нь $AB$ хэрчмийн урт. Цэгийн тоо нэгээр илүү.", "That is the length of the segment $AB$. There is one more point than that.")]][mode]
    chk = [f"Eq({a} - (-8), {v})", f"Eq({b} - (-8), {v})", f"Eq({b} - ({a}) + 1, {v})"][mode]
    return P(f"Тоон шулууны $-8$-аас $8$ хүртэлх хэсгийг зуржээ. Зурсан хэсэгт {q[0]} хэдэн бүхэл тоо байна вэ?", f"The number line is drawn from $-8$ to $8$. How many integers in the drawn part {q[1]}?",
             n(v), [w(*x) for x in wr], (f"Эдгээр нь {lst}. Нийт ${v}$ тоо.", f"They are {lst}. That makes ${v}$ numbers."),
             ("Цацрагийн эхний үсэг нь эхлэх цэг, хоёр дахь үсэг нь чиглэлийг заана.", "The first letter of a ray is where it starts, the second shows the direction."), [chk], fig=axis([("A", a), ("B", b)]))


@A.kind("figure", 2, [(4,), (5,), (6,)])
def _(k):
    L = "ABCDEF"[:k]
    v = 2 * (k - 1)
    names = ", ".join(f"${c}$" for c in L)
    fig = geo_fig({c: (2 * i, 0) for i, c in enumerate(L)}, [{"kind": "line", "from": L[0], "to": L[-1]}], show=L, height=90)
    return P(f"Шулуун дээр {names} цэг дараалан оршино. Эдгээр цэгийн аль нэгээс эхэлж, өөр нэгийг нь дайрсан хэдэн өөр цацраг байгаа вэ?", f"The points {names} lie on a line in this order. How many different rays start at one of them and pass through another?",
             n(v), [w(k * (k - 1), "miscount", "Нэг цэгээс нэг тийш гарсан цацрагийг хэд хэдэн удаа тоолжээ. $AB$ ба $AC$ нь нэг цацраг.", "A ray from one point in one direction was counted several times. $AB$ and $AC$ are the same ray."), w(2 * k, "miscount", "Хоёр захын цэгээс зөвхөн нэг тийш нь өөр цэг бий.", "The two end points have other points on one side only."), w(k - 1, "miscount", "Цацраг хоёр тийш гарна. Зөвхөн нэг чиглэлийг тоолжээ.", "Rays go both ways. Only one direction was counted.")],
             (f"$A$ ба ${L[-1]}$ тус бүрээс нэг, дундах ${k-2}$ цэг тус бүрээс хоёр цацраг гарна: $1 + 1 + {k-2} \\cdot 2 = {v}$.", f"There is one ray from $A$, one from ${L[-1]}$, and two from each of the ${k-2}$ points in between: $1 + 1 + {k-2} \\cdot 2 = {v}$."),
             ("Цэг бүрээс хэдэн өөр чиглэлд цацраг гарч байна вэ?", "From each point, in how many different directions can a ray go?"), [f"Eq(1 + 1 + 2*({k}-2), {v})"], fig=fig)


BOX = dict(A=(0, 0, 0), B=(1, 0, 0), C=(1, 1, 0), D=(0, 1, 0), E=(0, 0, 1), F=(1, 0, 1), G=(1, 1, 1), H=(0, 1, 1))


@A.kind("figure", 2, [("ABCD", "BCGF", ["AB", "CD", "FG"]), ("ABGH", "BCGF", ["AB", "CF", "BC"]), ("ACGE", "EFGH", ["AC", "FH", "EF"])])
def _(p, q, bad):
    c = "".join(sorted(set(p) & set(q)))
    flat = lambda t: f"Matrix([{', '.join(str([BOX[k][j] - BOX[t[0]][j] for j in range(3)]) for k in t[1:])}]).det()"
    assert len(c) == 2
    out = lambda t: [k for k in t if not (k in p and k in q)][0]
    return P(f"Зурагт тэгш өнцөгт хайрцаг байна. ${p}$ ба ${q}$ хавтгай ямар шулуунаар огтлолцох вэ? Шулууныг хоёр цэгээр нь нэрлээрэй.", f"The figure shows a rectangular box. In what line do the planes ${p}$ and ${q}$ meet? Name the line by two points.",
             f"${c}$", [w(f"${t}$", "wrong-idea", f"${out(t)}$ цэг хоёр хавтгайд зэрэг оршихгүй.", f"The point ${out(t)}$ does not lie in both planes.") for t in bad],
             (f"${c[0]}$ ба ${c[1]}$ цэг хоёр хавтгайд зэрэг оршино. Иймд хавтгайнууд ${c}$ шулуунаар огтлолцоно.", f"The points ${c[0]}$ and ${c[1]}$ lie in both planes, so the planes meet in the line ${c}$."),
             ("Хоёр хавтгайд зэрэг орших хоёр цэгийг олоорой.", "Find two points that lie in both planes."), [f"Eq({flat(p)}, 0)", f"Eq({flat(q)}, 0)"],
             fig=box_fig(5, 4, 3, letters="ABFEDCGH", height=190))


@A.kind("figure", 3, [(5, 3, [(1.2, 3), (6, 2.4)]), (6, 4, [(2, 3.4), (7.4, 2.2)]), (7, 5, [(1, 2.6), (5, -2.4)])])
def _(m, k, off):
    names = "ABCDEFG"
    pts = dict(zip(names, [(8 * i / (k - 1), 0) for i in range(k)] + off))
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
    flat = [t for t in combinations(pts, 3) if abs(cr(*(pts[i] for i in t))) < .8]
    assert len(pts) == m and len(flat) == k * (k - 1) * (k - 2) // 6
    al, on = m * (m - 1) // 2, k * (k - 1) // 2
    v = al - on + 1
    return P(f"Зурагт ${m}$ цэг байна. Үүний ${k}$ нь нэг шулуун дээр оршино. Өөр ямар ч гурван цэг нэг шулуун дээр оршихгүй. Эдгээр цэгийн дор хаяж хоёрыг дайрсан хэдэн өөр шулуун байгаа вэ?", f"The figure has ${m}$ points. Of these ${k}$ are on one line, and no other three are on one line. How many different lines pass through at least two of the points?",
             n(v), [w(al, "miscount", f"Энэ нь цэгүүдийн хосын тоо. Нэг шулуун дээрх ${k}$ цэгийн бүх хос нэг л шулуун өгнө.", f"That is the number of pairs. All the pairs among the ${k}$ points on one line give the same line."), w(al - on, "miscount", f"${k}$ цэгийг дайрсан шулууныг өөрийг нь тоолоогүй байна.", f"The line through the ${k}$ points itself was not counted."), w(2 * k, "miscount", f"Шулуунаас гадуурх хоёр цэгийг холбосон шулуун ба ${k}$ цэгийн шулууныг орхижээ.", f"The line joining the two points off the line, and the line of ${k}$ points, are missing.")],
             (f"${m}$ цэгээс ${al}$ хос гарна. Нэг шулуун дээрх ${k}$ цэгийн ${on}$ хос бүгд нэг шулуун өгнө: ${al} - {on} + 1 = {v}$.", f"The ${m}$ points make ${al}$ pairs. The ${on}$ pairs among the ${k}$ points on one line all give one line: ${al} - {on} + 1 = {v}$."),
             ("Нэг шулуун дээр байгаа цэгүүдийн хосууд хэдэн өөр шулуун өгөх вэ?", "How many different lines come from the pairs of points on one line?"), [f"Eq(binomial({m}, 2) - binomial({k}, 2) + 1, {v})"],
             fig=geo_fig(pts, [{"kind": "line", "from": "A", "to": names[k - 1]}], show=pts, height=170))


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return claim(*[
        ("Өгсөн гурван цэгийг гурвууланг нь дайрсан шулуун байна.", "There is a line that passes through all three of three given points.", "S",
         [("Нэг шулуун дээр оршдоггүй гурван цэг зурж үзээрэй.", "Try three points that are not on one line."), ("Нэг шулуун дээр гурван цэг тэмдэглэж болно.", "Three points can be marked on one line."), ("Ийм гурван цэгийг хязгааргүй олон янзаар авч болно.", "Such points can be chosen in endlessly many ways.")],
         ("Гурван цэг коллинеар бол ийм шулуун байна, коллинеар биш бол байхгүй.", "If the three points are collinear there is such a line. If they are not, there is none."), ("Гурван цэгийг хоёр өөр янзаар байрлуулж үзээрэй.", "Place three points in two different ways.")),
        ("Хоёр өөр шулуун яг хоёр цэгээр огтлолцоно.", "Two different lines meet in exactly two points.", "N",
         [("Хоёр цэгийг дайрсан шулуун ганц байдаг.", "There is only one line through two points."), ("Нэг ч жишээ олдохгүй. Хоёр цэгийг дайрсан шулуун ганц.", "There is not a single example. Only one line passes through two points."), ("Нэг ч тохиолдол байхгүй. Хоёр ерөнхий цэгтэй бол шулуунууд давхцана.", "There is no such case. With two common points the lines would coincide.")],
         ("Хоёр цэгийг дайрсан шулуун ганц. Иймд хоёр ерөнхий цэгтэй шулуунууд өөр байж чадахгүй.", "Only one line passes through two points, so lines with two common points cannot be different."), ("Хоёр цэгийг дайрсан хэдэн шулуун байдаг вэ?", "How many lines pass through two points?")),
        ("$A$, $B$ хоёр өөр цэг хавтгайд оршиж байвал $AB$ шулуун бүхэлдээ тэр хавтгайд оршино.", "If two different points $A$ and $B$ lie in a plane, the whole line $AB$ lies in that plane.", "A",
         [("Шулуун шугамыг ширээн дээр тавиад, хоёр цэгээр нь хүргэж үзээрэй. Завсар гарахгүй.", "Lay a straight ruler on a table so that two of its points touch. No gap appears."), ("Ханан дээр хоёр цэг тэмдэглээд, шулуун шугамаар холбож үзээрэй.", "Mark two points on a wall and join them with a straight ruler."), ("Цэгүүдийг хаана ч авсан мөн адил.", "The same happens wherever the two points are taken.")],
         ("Хавтгай муруйдаггүй. Хоёр цэгийг нь дайрсан шулуун хавтгайгаас гарахгүй.", "A plane is flat. A line through two of its points cannot leave it."), ("Ширээний гадаргуу дээр хоёр цэг тэмдэглээд шулуун татаж төсөөлөөрэй.", "Imagine two points on a table top and the line drawn through them.")),
    ][i])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тоон шулуун дээрх урт", "Lengths on a number line"),
         ("Урт нь хоёр уншилтын ялгавар. Цэг хоёр өөр байрлалтай байж болохыг анхаараарай.", "A length is the difference of two readings. Remember that a point may have two possible positions."),
         ("Координатаас урт, дундаж цэг олох, уртаас координат олох.", "Go from coordinates to lengths and midpoints, and back."),
         ("$AB = |a - b|$, дундаж цэгийн координат $\\frac{a + b}{2}$.", "$AB = |a - b|$, and the midpoint has coordinate $\\frac{a + b}{2}$."))


@B.kind("figure", 1, [("2", "9.5", "3.5", "8"), ("1.5", "7", "4", "10.5"), ("3", "11.5", "1", "7")])
def _(a, b, c, d):
    a, b, c, d = map(Q, (a, b, c, d))
    ab, cd = b - a, d - c
    lo, hi = (("CD", cd), ("AB", ab)) if ab > cd else (("AB", ab), ("CD", cd))
    v = hi[1] - lo[1]
    pts, objs = {"l": (-.4, 0), "r": (12.4, 0)}, [seg("l", "r")]
    for i in range(25):
        x = Q(i, 2)
        pts[f"t{i}"], pts[f"u{i}"] = (x, 0), (x, -.45 if i % 2 == 0 else -.25)
        objs.append(seg(f"t{i}", f"u{i}"))
        if i % 2 == 0:
            pts[f"n{i}"] = (x, -.95)
            objs.append(note(f"n{i}", i // 2))
    pts |= {"A": (a, 2.6), "B": (b, 2.6), "C": (c, 1.2), "D": (d, 1.2), "a0": (a, 0), "b0": (b, 0), "c0": (c, 0), "d0": (d, 0)}
    objs += [seg(k, k.lower() + "0", dashed=True, color="blue") for k in "ABCD"] + [seg("A", "B", color="accent"), seg("C", "D", color="accent")]
    return P(f"Зурагт шугамын нэг хуваарь $0.5$ см. ${hi[0]}$ хэрчим ${lo[0]}$ хэрчмээс хэдэн см урт вэ?", f"In the figure the marks of the ruler are $0.5$ cm apart. How many cm longer is the segment ${hi[0]}$ than the segment ${lo[0]}$?",
             n(v), [w(abs(b - d), "wrong-relation", "Баруун үзүүрүүдийн уншилтыг жишжээ. Зүүн үзүүрүүд нэг тоон дээр эхлээгүй байна.", "The readings at the right ends were compared. The left ends do not start at the same mark."), w(hi[1], "stopped-early", f"Энэ нь ${hi[0]}$ хэрчмийн урт.", f"That is the length of ${hi[0]}$."), w(lo[1], "stopped-early", f"Энэ нь ${lo[0]}$ хэрчмийн урт.", f"That is the length of ${lo[0]}$."), w(abs(a - c), "wrong-relation", "Зүүн үзүүрүүдийн уншилтыг жишжээ.", "The readings at the left ends were compared.")],
             (f"$AB = {num(b)} - {num(a)} = {num(ab)}$ см, $CD = {num(d)} - {num(c)} = {num(cd)}$ см. Ялгавар нь ${num(hi[1])} - {num(lo[1])} = {num(v)}$ см.", f"$AB = {num(b)} - {num(a)} = {num(ab)}$ cm and $CD = {num(d)} - {num(c)} = {num(cd)}$ cm. The difference is ${num(hi[1])} - {num(lo[1])} = {num(v)}$ cm."),
             ("Хэрчим бүрийн хоёр үзүүрийн уншилтыг хасаарай.", "Subtract the two readings of each segment."), [f"Eq(Abs(({S(b)}-{S(a)}) - ({S(d)}-{S(c)})), {S(v)})"], fig=geo_fig(pts, objs, show="ABCD", height=170))


@B.kind("multi-step", 2, [(3, 11, 20), (5, 12, 16), (2, 15, 24)])
def _(a, b, c):
    L = b - a
    v = c - L
    return P(f"Саваа шугамын дагуу хэвтэнэ. Савааны $A$ үзүүр ${a}$, $B$ үзүүр ${b}$ гэсэн тоон дээр байв. Савааг хөдөлгөлгүй, шугамыг тоо нь эсрэг тийш өсөхөөр эргүүлж тавихад $A$ үзүүр ${c}$ дээр таарлаа. Одоо $B$ үзүүр ямар тоон дээр байна вэ?", f"A stick lies along a ruler, with its end $A$ at ${a}$ and its end $B$ at ${b}$. The stick stays still, and the ruler is turned round so that its numbers run the other way. Now $A$ is at ${c}$. At what number is $B$?",
             n(v), [w(c + L, "wrong-idea", "Шугамыг эргүүлсэн тул $A$ үзүүрээс $B$ үзүүр рүү явахад тоо буурна.", "The ruler was turned round, so the numbers get smaller from $A$ to $B$."), w(L, "stopped-early", "Энэ нь савааны урт.", "That is the length of the stick."), w(c - b, "wrong-relation", "Савааны уртыг хасах ёстой, өмнөх уншилтыг биш.", "Subtract the length of the stick, not the old reading.")],
             (f"Савааны урт ${b} - {a} = {L}$. Тоо буурах тул ${c} - {L} = {v}$.", f"The stick is ${b} - {a} = {L}$ long. The numbers now get smaller, so ${c} - {L} = {v}$."),
             ("Савааны урт өөрчлөгдөхгүй. Түүнийг эхлээд олоорой.", "The length of the stick does not change. Find it first."), [f"Eq({c} - Abs({b} - {a}), {v})"])


@B.kind("reverse", 2, [(3, 8), (-2, 10), (1, 7)])
def _(a, d):
    h = Q(d, 2)
    return P(f"Тоон шулуун дээр $A$ цэгийн координат ${a}$, $AB = {d}$. $M$ нь $AB$ хэрчмийн дундаж цэг. $M$ цэгийн боломжит бүх координатыг олоорой.", f"On a number line $A$ has coordinate ${a}$ and $AB = {d}$. $M$ is the midpoint of the segment $AB$. Find all possible coordinates of $M$.",
             two(a - h, a + h), [w(two(a - d, a + d), "stopped-early", "Эдгээр нь $B$ цэгийн координатууд. $M$ нь $A$ ба $B$ цэгийн яг дунд байна.", "Those are the coordinates of $B$. $M$ is halfway between $A$ and $B$."), w(n(a + h), "one-of-two", "$B$ цэг $A$ цэгийн зүүн талд бас байж болно.", "$B$ can also be to the left of $A$."), w(n(a - h), "one-of-two", "$B$ цэг $A$ цэгийн баруун талд бас байж болно.", "$B$ can also be to the right of $A$.")],
             (f"$AM = {d} \\div 2 = {num(h)}$. $M$ цэг $A$ цэгийн аль ч талд байж болно: ${a} - {num(h)} = {num(a-h)}$ эсвэл ${a} + {num(h)} = {num(a+h)}$.", f"$AM = {d} \\div 2 = {num(h)}$. $M$ can be on either side of $A$: ${a} - {num(h)} = {num(a-h)}$ or ${a} + {num(h)} = {num(a+h)}$."),
             ("$M$ цэг $A$ цэгээс ямар зайд, аль талд нь байж болох вэ?", "How far from $A$ is $M$, and on which side can it be?"), [f"Eq(Abs({S(t)} - ({a}))*2, {d})" for t in (a - h, a + h)])


@B.kind("reverse", 2, [("-5", "-2"), ("6", "2.5"), ("10", "7.5")])
def _(a, m):
    a, m = Q(a), Q(m)
    s = m - a
    b, M = a + 4 * s, a + 2 * s
    return P(f"$M$ нь $AB$ хэрчмийн, $N$ нь $AM$ хэрчмийн дундаж цэг. Тоон шулуун дээр $A$ цэгийн координат ${num(a)}$, $N$ цэгийнх ${num(m)}$ бол $B$ цэгийн координатыг олоорой.", f"$M$ is the midpoint of the segment $AB$, and $N$ is the midpoint of the segment $AM$. On a number line $A$ is at ${num(a)}$ and $N$ is at ${num(m)}$. Find the coordinate of $B$.",
             n(b), [w(M, "stopped-early", "Энэ нь $M$ цэгийн координат.", "That is the coordinate of $M$."), w(a + 3 * s, "arith", "$AB$ нь $AN$ хэрчмээс $3$ дахин биш, $4$ дахин урт.", "$AB$ is $4$ times as long as $AN$, not $3$ times."), w(a - 4 * s, "wrong-relation", "$B$ ба $N$ цэг $A$ цэгийн нэг талд оршино.", "$B$ lies on the same side of $A$ as $N$.")],
             (f"$N$ нь $AM$ хэрчмийн дундаж цэг тул $M$ цэгийн координат $2 \\cdot {br(m)} - {br(a)} = {num(M)}$. Мөн адил $B$ цэгийнх $2 \\cdot {br(M)} - {br(a)} = {num(b)}$.", f"$N$ is the midpoint of $AM$, so $M$ is at $2 \\cdot {br(m)} - {br(a)} = {num(M)}$. In the same way $B$ is at $2 \\cdot {br(M)} - {br(a)} = {num(b)}$."),
             ("Эхлээд $M$ цэгийн координатыг олоорой.", "Find the coordinate of $M$ first."), [f"Eq((({S(a)}) + ({S(a)} + {S(b)})/2)/2, {S(m)})"])


@B.kind("figure", 2, [(-7, -1, 2, 8), (-6, -3, 1, 7), (-8, -2, -1, 4)])
def _(a, b, c, d):
    m, k = Q(a + b, 2), Q(c + d, 2)
    v = k - m
    return P("Тоон шулуун дээр $A$, $B$, $C$, $D$ цэгийг тэмдэглэжээ. $AB$ ба $CD$ хэрчмийн дундаж цэгүүдийн хоорондох зайг олоорой.", "The points $A$, $B$, $C$ and $D$ are marked on the number line. Find the distance between the midpoints of the segments $AB$ and $CD$.",
             n(v), [w(c - b, "wrong-relation", "Энэ нь $BC$ хэрчмийн урт.", "That is the length of $BC$."), w(d - a, "part-for-whole", "Энэ нь $AD$ хэрчмийн урт.", "That is the length of $AD$."), w(abs(k + m), "arith", "Дундаж цэгүүдийн координатыг нэмэхгүй, хасна.", "Subtract the coordinates of the midpoints, do not add them.")],
             (f"$AB$ хэрчмийн дундаж цэг ${num(m)}$, $CD$ хэрчмийнх ${num(k)}$ дээр байна. Зай нь ${num(k)} - {br(m)} = {num(v)}$.", f"The midpoint of $AB$ is at ${num(m)}$ and that of $CD$ is at ${num(k)}$. The distance is ${num(k)} - {br(m)} = {num(v)}$."),
             ("Дундаж цэг бүрийн координатыг олоорой.", "Find the coordinate of each midpoint."), [f"Eq(Abs(Rational({c}+({d}), 2) - Rational({a}+({b}), 2)), {S(v)})"], fig=axis([("A", a), ("B", b), ("C", c), ("D", d)]))


@B.kind("reverse", 3, [(-3, 6, 2), (4, -4, 3), (-5, 10, 4)])
def _(a, b, k):
    i, o = a + Q(k * (b - a), k + 1), a + Q(k * (b - a), k - 1)
    assert abs(i - a) == k * abs(i - b) and abs(o - a) == k * abs(o - b)
    L = abs(b - a)
    return P(f"Тоон шулуун дээр $A$ цэгийн координат ${a}$, $B$ цэгийн координат ${b}$. $PA = {k} \\cdot PB$ байх $P$ цэгийн боломжит бүх координатыг олоорой.", f"On a number line $A$ is at ${a}$ and $B$ is at ${b}$. Find all possible coordinates of a point $P$ with $PA = {k} \\cdot PB$.",
             two(i, o), [w(n(i), "one-of-two", "$P$ цэг $AB$ хэрчмийн гадна бас байж болно.", "$P$ can also lie outside the segment $AB$."), w(n(o), "one-of-two", "$P$ цэг $A$ ба $B$ цэгийн хооронд бас байж болно.", "$P$ can also lie between $A$ and $B$."), w(two(a + Q(b - a, k + 1), a - Q(b - a, k - 1)), "wrong-relation", "$A$ ба $B$ цэгийг сольжээ. $P$ нь $B$ цэгт ойр байх ёстой.", "$A$ and $B$ are swapped. $P$ has to be closer to $B$.")],
             (f"$AB = {L}$. $P$ цэг $A$, $B$ хоёрын хооронд байвал ${k} \\cdot PB + PB = {L}$, $PB = {num(Q(L, k+1))}$, координат нь ${num(i)}$. $P$ цэг $B$ цэгийн цаана байвал ${k} \\cdot PB - PB = {L}$, $PB = {num(Q(L, k-1))}$, координат нь ${num(o)}$.", f"$AB = {L}$. If $P$ is between $A$ and $B$, then ${k} \\cdot PB + PB = {L}$, $PB = {num(Q(L, k+1))}$ and the coordinate is ${num(i)}$. If $P$ is beyond $B$, then ${k} \\cdot PB - PB = {L}$, $PB = {num(Q(L, k-1))}$ and the coordinate is ${num(o)}$."),
             ("$P$ цэг $AB$ хэрчим дээр байх, гадна нь байх хоёр тохиолдлыг тус тусад нь авч үзээрэй.", "Look at two cases: $P$ on the segment $AB$ and $P$ outside it."), [f"Eq(Abs({S(t)}-({a})), {k}*Abs({S(t)}-({b})))" for t in (i, o)])


# ---------------------------------------------------------------- C
def row(L, xs, objs=None, height=100):
    """Lettered points on one segment, drawn to scale."""
    return geo_fig({c: (Q(x) * 10 / Q(xs[-1]), 0) for c, x in zip(L, xs)}, objs or [seg(L[0], L[-1])], show=L, height=height)


C = Part("C", 2, ("Хэрчим нэмэх", "Adding segments"),
         ("Эхлээд цэгүүдийн дарааллыг тогтоогоорой. Дараа нь хэсгүүдийг нэмж, эсвэл бүтнээс хасаарай.", "First settle the order of the points. Then add the parts or subtract from the whole."),
         ("Цэгүүдийн байрлалыг тогтоож, хэрчмийн уртыг хэсэг ба бүтнээр нь олох.", "Settle the positions of points and find lengths from parts and wholes."),
         ("$B$ цэг $A$ ба $C$ цэгийн хооронд байвал $AB + BC = AC$.", "If $B$ is between $A$ and $C$, then $AB + BC = AC$."))


@C.kind("stripped-drill", 1, [(5, 12, 7), (8, 6, 14), (14, 5, 9)])
def _(ab, bc, ac):
    d = {"A": (bc, ab, ac, "BC", "AB", "AC"), "B": (ac, ab, bc, "AC", "AB", "BC"), "C": (ab, ac, bc, "AB", "AC", "BC")}
    mid = [k for k, t in d.items() if t[0] == t[1] + t[2]][0]
    g, p, q, G_ = d[mid][:4]
    bad = [w(f"${k}$", "wrong-relation", f"Тэгвэл ${d[k][3]} = {d[k][4]} + {d[k][5]}$ байх ёстой. Тоонууд нь тохирохгүй.", f"Then ${d[k][3]} = {d[k][4]} + {d[k][5]}$ would have to hold. The numbers do not fit.") for k in "ABC" if k != mid]
    return P(f"$A$, $B$, $C$ цэг нэг шулуун дээр оршино. $AB = {ab}$, $BC = {bc}$, $AC = {ac}$. Нөгөө хоёрынхоо хооронд орших цэгийн үсгийг бичээрэй.", f"The points $A$, $B$ and $C$ lie on one line, with $AB = {ab}$, $BC = {bc}$ and $AC = {ac}$. Write the letter of the point that lies between the other two.",
             f"${mid}$", bad + [w(("ийм цэг байхгүй", "there is no such point"), "wrong-relation", "Нэг шулуун дээрх өөр гурван цэгийн нэг нь заавал нөгөө хоёрын хооронд оршино.", "One of three different points on a line always lies between the other two.")],
             (f"Хамгийн урт хэрчим нь ${G_}$: ${g} = {p} + {q}$. Иймд ${mid}$ цэг хооронд нь оршино.", f"The longest segment is ${G_}$: ${g} = {p} + {q}$. So ${mid}$ lies between the other two."),
             ("Хамгийн урт хэрчмийг олоорой. Түүний үзүүрүүд нь захын хоёр цэг.", "Find the longest segment. Its ends are the two outer points."), [f"Eq({p} + {q}, {g})"])


@C.kind("figure", 1, [(9, 11, 14), (10, 13, 16), (12, 9, 17)])
def _(ac, bd, ad):
    v = ac + bd - ad
    ab, cd = ad - bd, ad - ac
    return P(f"Зурагт $A$, $B$, $C$, $D$ цэг нэг хэрчим дээр байна. $AC = {ac}$, $BD = {bd}$, $AD = {ad}$ бол $BC$ хэд вэ?", f"In the figure the points $A$, $B$, $C$ and $D$ lie on one segment. $AC = {ac}$, $BD = {bd}$ and $AD = {ad}$. Find $BC$.",
             n(v), [w(cd, "wrong-relation", "Энэ нь $CD$ хэрчмийн урт.", "That is the length of $CD$."), w(ab, "wrong-relation", "Энэ нь $AB$ хэрчмийн урт.", "That is the length of $AB$."), w(ac + bd, "part-for-whole", "Энэ нийлбэрт $BC$ хоёр удаа орсон. $AD$ хэрчмийн уртыг хасах үлджээ.", "This sum contains $BC$ twice. $AD$ still has to be subtracted.")],
             (f"$AC + BD$ нийлбэрт $BC$ хоёр удаа, бусад хэсэг нэг удаа орно: $BC = {ac} + {bd} - {ad} = {v}$.", f"In the sum $AC + BD$ the part $BC$ is counted twice and the rest once: $BC = {ac} + {bd} - {ad} = {v}$."),
             ("$AC$ ба $BD$ хэрчим ямар хэсэгт давхцаж байна вэ?", "In what part do the segments $AC$ and $BD$ overlap?"), [f"Eq({ad} - ({ad}-{bd}) - ({ad}-{ac}), {v})"], fig=row("ABCD", [0, ab, ac, ad]))


@C.kind("figure", 2, [((3, -4), (1, 8), 5), ((5, -9), (2, 6), 7), ((4, 1), (6, -9), 8)])
def _(p, q, e):
    x = Q(q[1] - p[1], p[0] - q[0])
    s = p[0] * x + p[1]
    v = 2 * s + e
    fig = row("ABCD", [0, s, s + e, v], [seg("A", "B", lab(*p)), seg("B", "C", str(e)), seg("C", "D", lab(*q))], height=110)
    return P("Зурагт $A$, $B$, $C$, $D$ цэг нэг хэрчим дээр оршино, $AC = BD$. $AD$ хэрчмийн уртыг олоорой.", "In the figure the points $A$, $B$, $C$ and $D$ lie on one segment, and $AC = BD$. Find the length of $AD$.",
             n(v), [w(x, "stopped-early", "Энэ нь $x$. Уртыг олохын тулд орлуулах үлджээ.", "That is $x$. It still has to be put in to find the length."), w(s + e, "part-for-whole", "Энэ нь $AC$ хэрчмийн урт.", "That is the length of $AC$."), w(2 * s, "part-for-whole", "$BC$ хэсгийг нэмээгүй байна.", "The part $BC$ was not added."), w(2 * (s + e), "wrong-relation", "$AC$ ба $BD$ хоёрыг нэмэхэд $BC$ хоёр удаа орно.", "Adding $AC$ and $BD$ counts $BC$ twice.")],
             (f"$AC = BD$ тэнцэтгэлийн хоёр талаас ерөнхий хэсэг $BC$-г хасахад $AB = CD$: ${tx(*p)} = {tx(*q)}$, $x = {num(x)}$. $AB = CD = {num(s)}$ тул $AD = {num(s)} + {e} + {num(s)} = {num(v)}$.", f"Taking the common part $BC$ away from both sides of $AC = BD$ leaves $AB = CD$: ${tx(*p)} = {tx(*q)}$, $x = {num(x)}$. $AB = CD = {num(s)}$, so $AD = {num(s)} + {e} + {num(s)} = {num(v)}$."),
             ("$AC$ ба $BD$ хоёрт ерөнхий хэсэг бий. Түүнийг хасвал юу үлдэх вэ?", "$AC$ and $BD$ have a part in common. What is left when it is taken away?"), [f"Eq((({p[0]}*x+({p[1]})) + {e} + ({q[0]}*x+({q[1]}))).subs(x, solve({p[0]}*x+({p[1]})-({q[0]}*x+({q[1]})), x)[0]), {S(v)})"], fig=fig)


@C.kind("multi-step", 2, [(10, 4), (12, 7), (9, 16)])
def _(a, b):
    big_, sm = Q(max(a, b), 2), Q(min(a, b), 2)
    hi, lo = big_ + sm, big_ - sm
    return P(f"$A$, $B$, $C$ цэг нэг шулуун дээр оршино. $AB = {a}$, $BC = {b}$. $M$ нь $AB$ хэрчмийн, $N$ нь $BC$ хэрчмийн дундаж цэг. $MN$ хэд байж болох вэ? Боломжит бүх утгыг бичээрэй.", f"The points $A$, $B$ and $C$ lie on one line, with $AB = {a}$ and $BC = {b}$. $M$ is the midpoint of $AB$ and $N$ is the midpoint of $BC$. Find all possible values of $MN$.",
             two(lo, hi), [w(n(hi), "one-of-two", "$A$ ба $C$ цэг $B$ цэгийн нэг талд бас байж болно.", "$A$ and $C$ can also be on the same side of $B$."), w(two(2 * lo, 2 * hi), "stopped-early", "Эдгээр нь $AC$ хэрчмийн боломжит уртууд.", "Those are the possible lengths of $AC$."), w(n(lo), "one-of-two", "$B$ цэг $A$ ба $C$ цэгийн хооронд бас байж болно.", "$B$ can also lie between $A$ and $C$.")],
             (f"$BM = {num(Q(a,2))}$, $BN = {num(Q(b,2))}$. $M$, $N$ хоёр $B$ цэгийн өөр өөр талд байвал $MN = {num(Q(a,2))} + {num(Q(b,2))} = {num(hi)}$. Нэг талд нь байвал $MN = {num(big_)} - {num(sm)} = {num(lo)}$.", f"$BM = {num(Q(a,2))}$ and $BN = {num(Q(b,2))}$. If $M$ and $N$ are on opposite sides of $B$, $MN = {num(Q(a,2))} + {num(Q(b,2))} = {num(hi)}$. If they are on the same side, $MN = {num(big_)} - {num(sm)} = {num(lo)}$."),
             ("$C$ цэгийн байж болох хоёр байрлалыг зураарай.", "Draw the two possible positions of $C$."), [f"Eq(Rational({a}, 2) + Rational({b}, 2), {S(hi)})", f"Eq(Abs(Rational({a}, 2) - Rational({b}, 2)), {S(lo)})"])


@C.kind("figure", 2, [(20, 6), (36, 10), (50, 14)])
def _(L, c):
    v, h = Q(L + c, 2), Q(L - c, 2)
    pts = {"A": (0, 0), "B": (10, 0), "C": (Q(L - c, L) * 10, 0), "p": (0, 1.3), "q": (10, 1.3)}
    return P(f"Зурагт $AB = {L}$ см урт цаасан тууз байна. Туузыг $A$ үзүүр нь $C$ цэгтэй давхцахаар нугалжээ. $CB = {c}$ см бол нугалаасаас $B$ үзүүр хүртэл хэдэн см вэ?", f"The figure shows a paper strip of length $AB = {L}$ cm. It is folded so that the end $A$ lands on the point $C$, where $CB = {c}$ cm. How many cm is it from the fold to the end $B$?",
             n(v), [w(h, "wrong-relation", "Энэ нь нугалаас ба $A$ үзүүрийн хоорондох зай.", "That is the distance from the fold to $A$."), w(L - c, "stopped-early", "Энэ нь $AC$ хэсгийн урт. Нугалаас түүний дундаж цэгээр өнгөрнө.", "That is $AC$. The fold passes through its midpoint."), w(Q(L, 2), "wrong-idea", "Нугалаас $AB$ хэрчмийн биш, $AC$ хэрчмийн дундаж цэгээр өнгөрнө.", "The fold is at the midpoint of $AC$, not of $AB$.")],
             (f"$AC = {L} - {c} = {L-c}$ см. Нугалаас $AC$ хэрчмийн дундаж цэгээр өнгөрөх тул $C$ цэгээс ${num(h)}$ см зайд байна. $B$ үзүүр хүртэл ${num(h)} + {c} = {num(v)}$ см.", f"$AC = {L} - {c} = {L-c}$ cm. The fold passes through the midpoint of $AC$, so it is ${num(h)}$ cm from $C$. To $B$ it is ${num(h)} + {c} = {num(v)}$ cm."),
             ("$A$ ба $C$ давхцаж байвал нугалаас хоёроос нь ижил зайд байна.", "If $A$ lands on $C$, the fold is equally far from both."), [f"Eq(Rational({L}-{c}, 2) + {c}, {S(v)})"],
             fig=geo_fig(pts, [seg("A", "B"), seg("B", "q"), seg("q", "p"), seg("p", "A")], show="ABC", height=110))


@C.kind("figure", 3, [(2, 3, 4, 18), (3, 1, 5, 20), (4, 5, 2, 24)])
def _(a, b, c, m):
    parts = Q(a + c, 2) + b
    k = m / parts
    v = (a + b + c) * k
    kk = lambda t: "k" if t == 1 else num(t) + "k"
    ex = f"{kk(Q(a, 2))} + {kk(b)} + {kk(Q(c, 2))} = {kk(parts)}"
    return P(f"Зурагт $B$, $C$ цэг $AD$ хэрчим дээр оршино. $AB : BC : CD = {a} : {b} : {c}$. $M$ нь $AB$ хэрчмийн, $N$ нь $CD$ хэрчмийн дундаж цэг, $MN = {m}$ см. $AD$ хэдэн см вэ?", f"In the figure $B$ and $C$ lie on the segment $AD$, and $AB : BC : CD = {a} : {b} : {c}$. $M$ is the midpoint of $AB$, $N$ is the midpoint of $CD$, and $MN = {m}$ cm. How many cm is $AD$?",
             n(v), [w(k, "stopped-early", "Энэ нь харьцааны нэг хэсгийн урт.", "That is the length of one part of the ratio."), w(b * k, "part-for-whole", "Энэ нь зөвхөн $BC$ хэрчмийн урт.", "That is only the length of $BC$."), w(2 * m, "wrong-idea", "$MN$ нь $AD$ хэрчмийн хагас биш. Харьцааг ашиглаарай.", "$MN$ is not half of $AD$. Use the ratio."), w(m + (a + c) * k, "arith", "$MN$ дотор $AB$ ба $CD$ хэрчмийн хагас нь орсон. Зөвхөн нөгөө хагасыг нь нэмнэ.", "$MN$ already contains half of $AB$ and half of $CD$. Add only the other halves.")],
             (f"Харьцааны нэг хэсгийг $k$ см гэе. $MN = {ex}$. ${kk(parts)} = {m}$, $k = {num(k)}$. $AD = {a+b+c}k = {num(v)}$ см.", f"Let one part of the ratio be $k$ cm. Then $MN = {ex}$. ${kk(parts)} = {m}$, $k = {num(k)}$. $AD = {a+b+c}k = {num(v)}$ cm."),
             ("Харьцааны нэг хэсгийг $k$ гэж тэмдэглээд $MN$ хэрчмийг $k$-гээр илэрхийлээрэй.", "Call one part of the ratio $k$ and write $MN$ in terms of $k$."), [f"Eq({a+b+c}*solve(Rational({a},2)*x + {b}*x + Rational({c},2)*x - {m}, x)[0], {S(v)})"], fig=row("AMBCND", [0, Q(a, 2), a, a + b, a + b + Q(c, 2), a + b + c]))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Өнцөг хэмжих, нэмэх", "Measuring and adding angles"),
         ("Өнцөг бүрийн орой ба хоёр талыг олоорой. Дараа нь нэмэх үү, хасах уу гэдгээ шийдээрэй.", "Find the vertex and the two sides of each angle. Then decide whether to add or subtract."),
         ("Өнцгийг унших, нэмэх, ангилах, боломжит байрлалуудыг олох.", "Read, add and classify angles, and find every possible position."),
         ("$OB$ цацраг $\\angle AOC$ дотор оршвол $\\angle AOB + \\angle BOC = \\angle AOC$.", "If the ray $OB$ lies inside $\\angle AOC$, then $\\angle AOB + \\angle BOC = \\angle AOC$."))


@D.kind("figure", 1, [(27, 38), (46, 31), (19, 54)])
def _(p, q):
    T = p + q
    pts = {"B": (0, 0), "F": pol(3, 0), "C": pol(6, 0), "D": pol(5, q), "E": pol(2.8, T), "A": pol(5.6, T)}
    return P(f"Зурагт $E$ цэг $BA$ цацраг дээр, $F$ цэг $BC$ цацраг дээр оршино. $\\angle ABD = {p}^\\circ$, $\\angle EBF = {T}^\\circ$ бол $\\angle DBC$ хэдэн градус вэ?", f"In the figure $E$ lies on the ray $BA$ and $F$ lies on the ray $BC$. $\\angle ABD = {p}^\\circ$ and $\\angle EBF = {T}^\\circ$. How many degrees is $\\angle DBC$?",
             n(q), [w(T, "part-for-whole", "$\\angle EBF$ ба $\\angle ABC$ нь нэг өнцөг. $\\angle DBC$ бол түүний нэг хэсэг.", "$\\angle EBF$ and $\\angle ABC$ are the same angle. $\\angle DBC$ is a part of it."), w(T + p, "wrong-relation", "$\\angle ABD$ нь $\\angle EBF$ дотор байгаа тул нэмэхгүй, хасна.", "$\\angle ABD$ is inside $\\angle EBF$, so subtract, do not add."), w(p, "wrong-idea", "$BD$ биссектрис гэж өгөөгүй. Хоёр хэсэг тэнцүү биш.", "$BD$ is not said to be a bisector. The two parts are not equal.")],
             (f"Цацраг дээр өөр цэг авахад өнцөг өөрчлөгдөхгүй: $\\angle ABC = \\angle EBF = {T}^\\circ$. $\\angle DBC = {T}^\\circ - {p}^\\circ = {q}^\\circ$.", f"Taking another point on a ray does not change the angle: $\\angle ABC = \\angle EBF = {T}^\\circ$. $\\angle DBC = {T}^\\circ - {p}^\\circ = {q}^\\circ$."),
             ("$BE$ ба $BA$ нь өөр цацраг уу, нэг цацраг уу?", "Are $BE$ and $BA$ different rays, or the same one?"), [f"Eq({T} - {p}, {q})"], fig=geo_fig(pts, [{"kind": "ray", "from": "B", "to": k} for k in "CDA"], show=pts, height=180))


@D.kind("figure", 2, [(20, 70, 130), (10, 50, 140), (40, 110, 160)])
def _(a, b, c):
    p, q = b - a, c - b
    v = abs(p - q)
    big_ = ("BOC", "AOB") if q > p else ("AOB", "BOC")
    pts, objs = {"O": (0, 0), "l": (-4, 0), "r": (4, 0)}, [seg("l", "r"), arc("O", 4, 0, 180)]
    for t in range(0, 181, 10):
        pts[f"s{t}"], pts[f"t{t}"] = pol(4, t), pol(3.55 if t % 30 == 0 else 3.75, t)
        objs.append(seg(f"s{t}", f"t{t}"))
        if t % 30 == 0:
            pts[f"n{t}"] = pol(4.55, t)
            objs.append(note(f"n{t}", t))
    for k, t in zip("ABC", (a, b, c)):
        assert t % 30
        pts[k] = pol(5, t)
        objs.append(seg("O", k, color="accent"))
    return P(f"Зурагт транспортирын нэг хуваарь $10^\\circ$. $\\angle {big_[0]}$ нь $\\angle {big_[1]}$ өнцгөөс хэдэн градусаар их вэ?", f"In the figure the marks of the protractor are $10^\\circ$ apart. By how many degrees is $\\angle {big_[0]}$ larger than $\\angle {big_[1]}$?",
             n(v), [w(max(p, q), "stopped-early", f"Энэ нь $\\angle {big_[0]}$ өнцгийн хэмжээ.", f"That is the size of $\\angle {big_[0]}$."), w(min(p, q), "stopped-early", f"Энэ нь $\\angle {big_[1]}$ өнцгийн хэмжээ.", f"That is the size of $\\angle {big_[1]}$."), w(c - a, "wrong-relation", "Энэ нь $\\angle AOC$, хоёр өнцгийн нийлбэр.", "That is $\\angle AOC$, the sum of the two angles.")],
             (f"$\\angle AOB = {b}^\\circ - {a}^\\circ = {p}^\\circ$, $\\angle BOC = {c}^\\circ - {b}^\\circ = {q}^\\circ$. Ялгавар нь ${v}^\\circ$.", f"$\\angle AOB = {b}^\\circ - {a}^\\circ = {p}^\\circ$ and $\\angle BOC = {c}^\\circ - {b}^\\circ = {q}^\\circ$. The difference is ${v}^\\circ$."),
             ("Өнцөг бүрийн хоёр талын уншилтыг хасаарай.", "Subtract the readings on the two sides of each angle."), [f"Eq(Abs(({c}-{b}) - ({b}-{a})), {v})"], fig=geo_fig(pts, objs, show="OABC", height=190))


@D.kind("figure", 2, [(35, 40, 30), (60, 35, 50), (25, 30, 20)])
def _(a, b, c):
    al = [a, b, c, a + b, b + c, a + b + c]
    v = sum(t < 90 for t in al)
    assert 90 not in al
    fig = star({"A": 0, "B": a, "C": a + b, "D": a + b + c}, angs=[("A", "B", f"{a}°"), ("B", "C", f"{b}°"), ("C", "D", f"{c}°")])
    return P("Зурагт $OA$, $OB$, $OC$, $OD$ цацраг байна. Эдгээр цацрагийн хоёроор үүсэх хурц өнцөг нийт хэд вэ?", "The figure shows the rays $OA$, $OB$, $OC$ and $OD$. How many acute angles in all are formed by two of these rays?",
             n(v), [w(3, "miscount", "Зөвхөн зэргэлдээ цацрагийн өнцгийг тоолжээ. $\\angle AOC$, $\\angle BOD$, $\\angle AOD$ өнцгийг бас шалгаарай.", "Only the angles between neighbouring rays were counted. Test $\\angle AOC$, $\\angle BOD$ and $\\angle AOD$ too."), w(6, "miscount", "Энэ нь бүх өнцгийн тоо. $90^\\circ$-аас бага эсэхийг нь шалгаарай.", "That is the number of all the angles. Test which are less than $90^\\circ$."), w(4, "miscount", "Энэ нь цацрагийн тоо. Өнцгийг хос цацрагаар тоолно.", "That is the number of rays. Angles are counted by pairs of rays."), w(5, "miscount", "Нэг өнцгийн төрлийг буруу тогтоожээ. Зургаан өнцгийн хэмжээг бүгдийг нь бичээрэй.", "The type of one angle is wrong. Write down the sizes of all six angles.")],
             (f"$\\angle AOB = {a}^\\circ$, $\\angle BOC = {b}^\\circ$, $\\angle COD = {c}^\\circ$, $\\angle AOC = {a+b}^\\circ$, $\\angle BOD = {b+c}^\\circ$, $\\angle AOD = {a+b+c}^\\circ$. Эдгээрээс $90^\\circ$-аас бага нь ${v}$.", f"$\\angle AOB = {a}^\\circ$, $\\angle BOC = {b}^\\circ$, $\\angle COD = {c}^\\circ$, $\\angle AOC = {a+b}^\\circ$, $\\angle BOD = {b+c}^\\circ$, $\\angle AOD = {a+b+c}^\\circ$. Of these ${v}$ are less than $90^\\circ$."),
             ("Дөрвөн цацрагаас хоёрыг авах бүх аргыг жагсаагаарай.", "List every way to take two of the four rays."), ["Eq(%s, %d)" % (" + ".join(f"Piecewise((1, {t} < 90), (0, True))" for t in al), v)], fig=fig)


@D.kind("figure", 2, [(128,), (152,), (141,)])
def _(t):
    v = 180 - t
    fig = star({"A": 0, "B": t - 90, "C": 90, "D": t}, angs=[("A", "C", None, {"right": True}), ("B", "D", None, {"right": True, "color": "blue"})])
    return P(f"Зурагт $\\angle AOC$ ба $\\angle BOD$ тэгш өнцөг, $\\angle AOD = {t}^\\circ$. $\\angle BOC$ хэдэн градус вэ?", f"In the figure $\\angle AOC$ and $\\angle BOD$ are right angles and $\\angle AOD = {t}^\\circ$. How many degrees is $\\angle BOC$?",
             n(v), [w(t - 90, "stopped-early", "Энэ нь $\\angle AOB$ ба $\\angle COD$ өнцгийн хэмжээ.", "That is the size of $\\angle AOB$ and of $\\angle COD$."), w(Q(t, 2), "wrong-relation", "$\\angle BOC$ нь $\\angle AOD$ өнцгийн хагас биш.", "$\\angle BOC$ is not half of $\\angle AOD$."), w(90, "wrong-idea", "$\\angle BOC$ нь тэгш өнцгийн зөвхөн нэг хэсэг.", "$\\angle BOC$ is only a part of a right angle.")],
             (f"$\\angle COD = {t}^\\circ - 90^\\circ = {t-90}^\\circ$. $\\angle BOC = 90^\\circ - {t-90}^\\circ = {v}^\\circ$.", f"$\\angle COD = {t}^\\circ - 90^\\circ = {t-90}^\\circ$. $\\angle BOC = 90^\\circ - {t-90}^\\circ = {v}^\\circ$."),
             ("Эхлээд $\\angle COD$ өнцгийг олоорой.", "Find $\\angle COD$ first."), [f"Eq(90 + 90 - {t}, {v})"], fig=fig)


@D.kind("reverse", 2, [(3, 6), (4, -10), (5, 20)])
def _(a, b):
    lo, hi = Q(90 - b, a), Q(180 - b, a)
    u, v = floor(lo) + 1, ceil(hi) - 1
    e = tx(a, b)
    f = lambda t: a * t + b
    return P(f"$({e})^\\circ$ нь мохоо өнцгийн хэмжээ. $x$-ийн авч болох хамгийн бага ба хамгийн их бүхэл утгыг олж, $(\\text{{бага}},\\ \\text{{их}})$ хосоор бичээрэй.", f"$({e})^\\circ$ is the measure of an obtuse angle. Find the smallest and the largest whole value that $x$ can take, and write them as a pair $(\\text{{smallest}},\\ \\text{{largest}})$.",
             pair(u, v), [w(pair(u - 1, v + 1), "wrong-idea", "Захын утгуудаа шалгаарай. Мохоо өнцөг $90^\\circ$-аас их, $180^\\circ$-аас бага байна.", "Check the end values. An obtuse angle is more than $90^\\circ$ and less than $180^\\circ$."), w(pair(floor(Q(-b, a)) + 1, ceil(lo) - 1), "ninety-for-180", "Энэ нь хурц өнцгийн нөхцөл.", "That is the condition for an acute angle."), w(pair(91, 179), "stopped-early", "Энэ нь өнцгийн хэмжээ. $x$-ийн утгыг олох үлджээ.", "Those are sizes of the angle. The values of $x$ are asked for.")],
             (f"$90 < {e} < 180$ тул ${num(lo)} < x < {num(hi)}$. Хамгийн бага бүхэл утга ${u}$, хамгийн их нь ${v}$.", f"$90 < {e} < 180$, so ${num(lo)} < x < {num(hi)}$. The smallest whole value is ${u}$ and the largest is ${v}$."),
             ("Мохоо өнцөг ямар хоёр хэмжээний хооронд байдаг вэ?", "Between what two sizes does an obtuse angle lie?"), [f"And({f(u)} > 90, {f(u-1)} <= 90, {f(v)} < 180, {f(v+1)} >= 180)", f"Eq(({a}*x+({b})).subs(x, {u}), {f(u)})"])


@D.kind("figure", 2, [(4, 30), (8, 20), (2, 40)])
def _(h, m):
    H_, M = Q(30 * h) + Q(m, 2), 6 * m
    v = min(abs(H_ - M), 360 - abs(H_ - M))
    pts, objs = {"o": (0, 0)}, [circle("o", 4)]
    for i in range(1, 13):
        pts[f"n{i}"] = pol(3.35, 90 - 30 * i)
        pts[f"s{i}"], pts[f"t{i}"] = pol(4, 90 - 30 * i), pol(3.78, 90 - 30 * i)
        objs += [note(f"n{i}", i), seg(f"s{i}", f"t{i}")]
    pts["h"], pts["m"] = pol(1.6, 90 - H_), pol(2.75, 90 - M)
    objs += [seg("o", "h", color="accent"), seg("o", "m", color="accent")]
    return P(f"Цаг ${h}{{:}}{m}$ болж байна. Цагийн ба минутын зүүний хоорондох, $180^\\circ$-аас бага өнцөг хэдэн градус вэ?", f"The time is ${h}{{:}}{m}$. How many degrees is the angle, less than $180^\\circ$, between the hour hand and the minute hand?",
             n(v), [w(abs(30 * h - M), "wrong-idea", f"Цагийн зүү ${h}$ дээр зогсохгүй. ${m}$ минутад бас урагшилсан.", f"The hour hand is not still at ${h}$. It has moved on during the ${m}$ minutes."), w(360 - v, "wrong-idea", "$180^\\circ$-аас бага өнцгийг асуусан.", "The angle less than $180^\\circ$ is asked for."), w(v - 30, "miscount", "Хоёр зүүний хоорондох хуваарийг дахин тоолоорой. Нэг цагийн хуваарь $30^\\circ$.", "Count the divisions between the hands again. One hour division is $30^\\circ$.")],
             (f"$12$ гэсэн тооноос цагийн зүү $30^\\circ \\cdot {h} + 0.5^\\circ \\cdot {m} = {num(H_)}^\\circ$, минутын зүү $6^\\circ \\cdot {m} = {M}^\\circ$ эргэсэн. Хоорондох өнцөг нь ${num(max(H_,M))}^\\circ - {num(min(H_,M))}^\\circ = {num(v)}^\\circ$.", f"From the number $12$ the hour hand has turned $30^\\circ \\cdot {h} + 0.5^\\circ \\cdot {m} = {num(H_)}^\\circ$ and the minute hand $6^\\circ \\cdot {m} = {M}^\\circ$. The angle between them is ${num(max(H_,M))}^\\circ - {num(min(H_,M))}^\\circ = {num(v)}^\\circ$."),
             ("Цагийн зүү нэг цагт $30^\\circ$ эргэдэг. Нэг минутад хэдэн градус эргэх вэ?", "The hour hand turns $30^\\circ$ in an hour. How many degrees is that in a minute?"), [f"Eq(Abs(30*({h} + Rational({m}, 60)) - 6*{m}), {S(v)})"], fig=geo_fig(pts, objs, height=190))


@D.kind("multi-step", 3, [(70, 25), (130, 70), (110, 48)])
def _(p, q):
    over = p + q > 180
    s, d = (360 - p - q if over else p + q), p - q
    return P(f"$\\angle AOB = {p}^\\circ$, $\\angle BOC = {q}^\\circ$, гурван цацраг нэг хавтгайд оршино. $\\angle AOC$ хэдэн градус байж болох вэ? Өнцгийг $180^\\circ$-аас ихгүйгээр хэмжиж, боломжит бүх утгыг бичээрэй.", f"$\\angle AOB = {p}^\\circ$, $\\angle BOC = {q}^\\circ$, and the three rays lie in one plane. How many degrees can $\\angle AOC$ be? Measure angles up to $180^\\circ$ and give all possible values.",
             two(d, s), [w(n(s), "one-of-two", "$OC$ цацраг $\\angle AOB$ дотор бас байж болно.", "The ray $OC$ can also lie inside $\\angle AOB$."), w(n(d), "one-of-two", "$OA$ ба $OC$ нь $OB$ цацрагийн хоёр өөр талд бас байж болно.", "$OA$ and $OC$ can also be on different sides of $OB$."), w(two(p, q), "wrong-idea", "Эдгээр нь өгсөн хоёр өнцөг.", "Those are the two given angles.")],
             (f"$OC$ цацраг $\\angle AOB$ дотор байвал ${p}^\\circ - {q}^\\circ = {d}^\\circ$. Гадна нь байвал ${p}^\\circ + {q}^\\circ = {p+q}^\\circ$" + (f". Энэ нь $180^\\circ$-аас их тул $\\angle AOC = 360^\\circ - {p+q}^\\circ = {s}^\\circ$." if over else "."), f"If $OC$ is inside $\\angle AOB$, it is ${p}^\\circ - {q}^\\circ = {d}^\\circ$. If it is outside, ${p}^\\circ + {q}^\\circ = {p+q}^\\circ$" + (f". That is more than $180^\\circ$, so $\\angle AOC = 360^\\circ - {p+q}^\\circ = {s}^\\circ$." if over else ".")),
             ("$OC$ цацрагийн хоёр байрлалыг зураарай.", "Draw the two positions of the ray $OC$."), [f"Eq({p} - {q}, {d})", f"Eq(Min({p}+{q}, 360-{p}-{q}), {s})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Өнцгийн хосууд", "Angle pairs"),
         ("Хоёр өнцөг тэнцүү юү, эсвэл нийлбэр нь $90^\\circ$ юм уу $180^\\circ$ юу гэдгийг эхлээд тогтоогоорой.", "First decide whether the two angles are equal or add up to $90^\\circ$ or $180^\\circ$."),
         ("Босоо, хамар, гүйцээлт, дүүргэгч өнцгийг таньж ашиглах.", "Recognise and use vertical angles, linear pairs, complements and supplements."),
         ("Босоо өнцгүүд тэнцүү. Хамар өнцгүүдийн нийлбэр $180^\\circ$. Гүйцээлт өнцгүүдийнх $90^\\circ$.", "Vertical angles are equal. A linear pair makes $180^\\circ$. Complementary angles make $90^\\circ$."))


@E.kind("direct", 1, [(130,), (118,), (154,)])
def _(s):
    v = s - 90
    return P(f"Нэг өнцгийн дүүргэгч өнцөг ${s}^\\circ$. Уг өнцгийн гүйцээлт өнцөг хэдэн градус вэ?", f"The supplement of an angle is ${s}^\\circ$. How many degrees is the complement of the same angle?",
             n(v), [w(180 - s, "stopped-early", "Энэ нь өнцөг өөрөө.", "That is the angle itself."), w(270 - s, "wrong-relation", f"${s}^\\circ$ ба гүйцээлт өнцөг хоёр өөр хосынх. Эхлээд өнцгийг өөрийг нь олоорой.", f"The ${s}^\\circ$ and the complement belong to different pairs. Find the angle itself first."), w(s, "ninety-for-180", "Дүүргэгч ба гүйцээлт өнцөг тэнцүү биш.", "The supplement and the complement are not equal.")],
             (f"Өнцөг нь $180^\\circ - {s}^\\circ = {180-s}^\\circ$, гүйцээлт нь $90^\\circ - {180-s}^\\circ = {v}^\\circ$. Хурц өнцгийн дүүргэгч нь гүйцээлтээсээ үргэлж $90^\\circ$-аар их.", f"The angle is $180^\\circ - {s}^\\circ = {180-s}^\\circ$ and its complement is $90^\\circ - {180-s}^\\circ = {v}^\\circ$. The supplement of an acute angle is always $90^\\circ$ more than its complement."),
             ("Эхлээд өнцгийг өөрийг нь олоорой.", "Find the angle itself first."), [f"Eq(90 - (180 - {s}), {v})"])


@E.kind("figure", 1, [(245,), (292,), (214,)])
def _(s):
    o = 360 - s
    v = 180 - o
    return P(f"Зурагт хоёр шулуун огтлолцож, үүссэн дөрвөн өнцгийг дугаарлажээ. $\\angle 1 + \\angle 2 + \\angle 3 = {s}^\\circ$ бол $\\angle 1$ хэдэн градус вэ?", f"In the figure two lines cross, and the four angles are numbered. $\\angle 1 + \\angle 2 + \\angle 3 = {s}^\\circ$. How many degrees is $\\angle 1$?",
             n(v), [w(o, "stopped-early", "Энэ нь $\\angle 4$ ба түүнтэй босоо $\\angle 2$.", "That is $\\angle 4$, and $\\angle 2$, which is vertical to it."), w(Q(o, 2), "arith", f"$360^\\circ - {s}^\\circ$ бол нэг өнцөг, хоёр өнцгийн нийлбэр биш.", f"$360^\\circ - {s}^\\circ$ is one angle, not the sum of two."), w(Q(s, 2), "wrong-relation", "Гурван өнцгийн нийлбэрийг хоёрт хуваахад аль ч өнцөг гарахгүй.", "Halving the sum of three angles does not give any of the angles.")],
             (f"Дөрвөн өнцгийн нийлбэр $360^\\circ$ тул $\\angle 4 = 360^\\circ - {s}^\\circ = {o}^\\circ$. $\\angle 1$ түүнтэй хамар өнцөг: $180^\\circ - {o}^\\circ = {v}^\\circ$.", f"The four angles make $360^\\circ$, so $\\angle 4 = 360^\\circ - {s}^\\circ = {o}^\\circ$. $\\angle 1$ forms a linear pair with it: $180^\\circ - {o}^\\circ = {v}^\\circ$."),
             ("Дөрвөн өнцгийн нийлбэр хэд вэ?", "What is the sum of all four angles?"), [f"Eq({v} + (180-{v}) + {v}, {s})"], fig=cross(v, {1: "1", 2: "2", 3: "3", 4: "4"}, tilt=-12 if v < 90 else 8))


@E.kind("multi-step", 2, [(0,), (1,), (2,)])
def _(i):
    q, ans, wr, why, ck = [
        (("Хурц өнцгийн хэмжээ $x$ градус. Гүйцээлт өнцгийнх нь дүүргэгч өнцөг хэдэн градус вэ?", "An acute angle measures $x$ degrees. How many degrees is the supplement of its complement?"), "x + 90",
         [("90 - x", "stopped-early", "Энэ нь зөвхөн гүйцээлт өнцөг.", "That is only the complement."), ("270 - x", "arith", "Гүйцээлт өнцгийг $180$ дээр нэмжээ. Хасах ёстой.", "The complement was added to $180$. It has to be subtracted."), ("180 - x", "wrong-relation", "Энэ нь өнцгийн өөрийнх нь дүүргэгч.", "That is the supplement of the angle itself.")],
         "180 - (90 - x) = 180 - 90 + x = x + 90", "Eq(expand(180 - (90 - x)), x + 90)"),
        (("Мохоо өнцгийн хэмжээ $x$ градус. Дүүргэгч өнцгийнх нь гүйцээлт өнцөг хэдэн градус вэ?", "An obtuse angle measures $x$ degrees. How many degrees is the complement of its supplement?"), "x - 90",
         [("180 - x", "stopped-early", "Энэ нь зөвхөн дүүргэгч өнцөг.", "That is only the supplement."), ("-x - 90", "arith", "Хаалтны өмнөх хасах тэмдэг хоёр гишүүнийг хоёуланг нь өөрчилнө.", "The minus sign in front of the bracket changes both terms."), ("90 - x", "wrong-relation", "Мохоо өнцөгт гүйцээлт өнцөг байхгүй. Дүүргэгчийнх нь гүйцээлтийг олоорой.", "An obtuse angle has no complement. Take the complement of its supplement.")],
         "90 - (180 - x) = 90 - 180 + x = x - 90", "Eq(expand(90 - (180 - x)), x - 90)"),
        (("Хурц өнцгийн хэмжээ $x$ градус. Гүйцээлт ба дүүргэгч өнцгийнх нь нийлбэр хэдэн градус вэ?", "An acute angle measures $x$ degrees. How many degrees do its complement and its supplement make together?"), "270 - 2x",
         [("270 - x", "arith", "$x$-ийг хоёр удаа хасна.", "$x$ is subtracted twice."), ("270", "wrong-relation", "Өнцгийг өөрийг нь хоёр хосоос хасаагүй байна.", "The angle itself was not taken away from the two pairs."), ("90", "wrong-relation", "Энэ нь дүүргэгч ба гүйцээлтийн ялгавар.", "That is the difference of the supplement and the complement.")],
         "(90 - x) + (180 - x) = 270 - 2x", "Eq(expand((90 - x) + (180 - x)), 270 - 2*x)")][i]
    return P(f"{q[0]} Хариуг $x$-ээр илэрхийлж, хялбарчлаарай.", f"{q[1]} Write the answer in terms of $x$ and simplify it.",
             f"${ans}$", [w(f"${a}$", t, m, e) for a, t, m, e in wr], (f"${why}$.",) * 2, ("Өнцөг бүрийг $x$-ээр илэрхийлж, хаалтад бичээрэй.", "Write each angle in terms of $x$ and keep it in a bracket."), [ck])


@E.kind("figure", 2, [(2, 120), (4, 108), (5, 105)])
def _(k, v):
    e = Q(90, k + 1)
    a = k * e
    assert 180 - a == v
    fig = star({"E": 90}, lines=[("A", "B", 180), ("C", "D", 180 - float(a))], angs=[("E", "B", None, {"right": True})])
    [p.update(y=2.2) for p in fig["geo"]["points"] if p["id"] == "E"]  # keeps the letters C and E apart
    return P(f"Зурагт $AB$ ба $CD$ шулуун $O$ цэгт огтлолцсон, $\\angle EOB = 90^\\circ$. $\\angle AOC$ нь $\\angle EOC$ өнцгөөс ${k}$ дахин их. $\\angle AOD$ хэдэн градус вэ?", f"In the figure the lines $AB$ and $CD$ cross at $O$, and $\\angle EOB = 90^\\circ$. $\\angle AOC$ is ${k}$ times as large as $\\angle EOC$. How many degrees is $\\angle AOD$?",
             n(v), [w(a, "stopped-early", "Энэ нь $\\angle AOC$. $\\angle AOD$ нь түүний хамар өнцөг.", "That is $\\angle AOC$. $\\angle AOD$ forms a linear pair with it."), w(e, "stopped-early", "Энэ нь $\\angle EOC$.", "That is $\\angle EOC$."), w(180 - e, "wrong-relation", "$180^\\circ$-аас $\\angle EOC$ өнцгийг биш, $\\angle AOC$ өнцгийг хасна.", "Take $\\angle AOC$ from $180^\\circ$, not $\\angle EOC$.")],
             (f"$\\angle AOE = 90^\\circ$. $\\angle EOC = y$ гэвэл ${k}y + y = 90^\\circ$, $y = {num(e)}^\\circ$. $\\angle AOC = {num(a)}^\\circ$, $\\angle AOD = 180^\\circ - {num(a)}^\\circ = {v}^\\circ$.", f"$\\angle AOE = 90^\\circ$. Let $\\angle EOC = y$. Then ${k}y + y = 90^\\circ$ and $y = {num(e)}^\\circ$. $\\angle AOC = {num(a)}^\\circ$ and $\\angle AOD = 180^\\circ - {num(a)}^\\circ = {v}^\\circ$."),
             ("$\\angle AOC$ ба $\\angle EOC$ нийлээд хэдэн градус болох вэ?", "How many degrees do $\\angle AOC$ and $\\angle EOC$ make together?"), [f"Eq(180 - {k}*Rational(90, {k}+1), {v})"], fig=fig)


@E.kind("modelling", 2, [(110, 10), (84, 13), (60, 15)])
def _(t, d):
    a = Q(180 - t, 2)
    v = t + 2 * d
    pts = {"l": (-5, 0), "r": (5, 0), "o": (0, 0), "p": pol(4.6, 180 - a), "p2": pol(2.4, 180 - a), "q": pol(3.8, a)}
    fig = geo_fig(pts, [seg("l", "r"), {"kind": "ray", "from": "p", "to": "p2"}, seg("p2", "o"), {"kind": "ray", "from": "o", "to": "q"}, ang("o", "l", "p", arcs=2), ang("o", "q", "r", arcs=2), ang("o", "p", "q", f"{t}°")], height=170)
    return P(f"Гэрлийн тусах ба ойх туяа толитой тэнцүү өнцөг үүсгэнэ. Зурагт энэ хоёр туяаны хоорондох өнцөг ${t}^\\circ$. Толь ба тусах туяаны хоорондох өнцгийг ${d}^\\circ$-аар багасгавал хоёр туяаны хоорондох өнцөг хэдэн градус болох вэ?", f"A light ray leaves a mirror at the same angle to the mirror at which it arrives. In the figure the two rays make an angle of ${t}^\\circ$. If the angle between the mirror and the arriving ray is made ${d}^\\circ$ smaller, how many degrees will the angle between the two rays be?",
             n(v), [w(t + d, "arith", "Толь ба ойсон туяаны хоорондох өнцөг бас багасна.", "The angle between the mirror and the leaving ray gets smaller too."), w(t - 2 * d, "wrong-idea", "Толитой үүсгэх өнцгүүд багасахад туяануудын хоорондох өнцөг томорно.", "When the angles at the mirror get smaller, the angle between the rays gets larger."), w(a - d, "stopped-early", "Энэ нь туяа ба толины хоорондох шинэ өнцөг.", "That is the new angle between a ray and the mirror.")],
             (f"Туяа толитой $(180^\\circ - {t}^\\circ) \\div 2 = {num(a)}^\\circ$ өнцөг үүсгэнэ. Шинэ өнцөг ${num(a)}^\\circ - {d}^\\circ = {num(a-d)}^\\circ$. Туяануудын хооронд $180^\\circ - 2 \\cdot {num(a-d)}^\\circ = {num(v)}^\\circ$.", f"Each ray makes $(180^\\circ - {t}^\\circ) \\div 2 = {num(a)}^\\circ$ with the mirror. The new angle is ${num(a)}^\\circ - {d}^\\circ = {num(a-d)}^\\circ$. Between the rays there are $180^\\circ - 2 \\cdot {num(a-d)}^\\circ = {num(v)}^\\circ$."),
             ("Толины шулуун дээр гурван өнцөг байна. Тэдгээрийн нийлбэр хэд вэ?", "There are three angles along the straight mirror. What is their sum?"), [f"Eq(180 - 2*(Rational(180-{t}, 2) - {d}), {v})"], fig=fig)


@E.kind("figure", 3, [(20, 40, (3, 0), (1, 1), (0, 3)), (25, 15, (3, 0), (0, 5), (3, 2)), (30, 12, (4, 0), (2, 5), (0, 5))])
def _(x, y, p, q, r):
    val = lambda t: t[0] * x + t[1] * y
    assert val(p) == val(q) == 180 - val(r)
    ex = lambda t: " + ".join(s for s in ((tx(t[0]) if t[0] else ""), (tx(t[1], 0, "y") if t[1] else "")) if s)
    L = lambda t: f"({ex(t).replace(' ', '')})°" if t[0] and t[1] else ex(t) + "°"
    sm = lambda t: f"{t[0]}*x+{t[1]}*y"
    sy = f"solve([{sm(p)}-({sm(q)}), {sm(p)}+{sm(r)}-180], [x, y])"
    return P("Зурагт хоёр шулуун огтлолцжээ. $x$ ба $y$-ийг олж, хариуг $(x,\\ y)$ хосоор бичээрэй.", "The figure shows two crossing lines. Find $x$ and $y$, and write the answer as a pair $(x,\\ y)$.",
             pair(x, y), [w(pair(y, x), "wrong-idea", "$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are in the wrong places."), w(pair(val(p), val(r)), "stopped-early", "Эдгээр нь зураг дээрх өнцгүүдийн хэмжээ.", "Those are the sizes of the angles in the figure."), w(pair(Q(x, 2), Q(y, 2)), "ninety-for-180", "Хамар өнцгүүдийн нийлбэрийг $90^\\circ$ гэж авчээ.", "The linear pair was taken to make $90^\\circ$.")],
             (f"Босоо өнцгүүд тэнцүү: ${ex(p)} = {ex(q)}$. Хамар өнцгүүдээс ${ex(p)} + {ex(r)} = 180$. Системийг бодоход $x = {x}$, $y = {y}$.", f"Vertical angles are equal: ${ex(p)} = {ex(q)}$. The linear pair gives ${ex(p)} + {ex(r)} = 180$. Solving the system gives $x = {x}$ and $y = {y}$."),
             ("Хоёр тэгшитгэл бичээрэй: нэг нь босоо өнцгөөс, нөгөө нь хамар өнцгөөс.", "Write two equations: one from the vertical angles and one from a linear pair."), [f"Eq({sy}[x], {x})", f"Eq({sy}[y], {y})"],
             fig=cross(val(p), {1: L(p), 3: L(q), 2: L(r)}, height=190))


@E.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return claim(*[
        ("Хоёр босоо өнцөг гүйцээлт өнцөг байна.", "Two vertical angles are complementary.", "S",
         [("Шулуунууд $60^\\circ$ өнцгөөр огтлолцвол нийлбэр нь $120^\\circ$ болно.", "If the lines cross at $60^\\circ$, the sum is $120^\\circ$."), ("Шулуунууд $45^\\circ$ өнцгөөр огтлолцсон тохиолдлыг шалгаарай.", "Test lines that cross at $45^\\circ$."), ("Өнцөг нь $45^\\circ$ байх ёстой боловч ингэж огтлолцсон шулуунууд олон. Өгсөн гурван үгийн нэгээр хариулаарай.", "The angle has to be $45^\\circ$, but many pairs of lines cross like that. Answer with one of the three given words.")],
         ("Босоо өнцгүүд тэнцүү. Хоёулаа $45^\\circ$ үед нийлбэр нь $90^\\circ$ болно, бусад үед болохгүй.", "Vertical angles are equal. Their sum is $90^\\circ$ when both are $45^\\circ$, and not otherwise."), ("Босоо өнцгүүд тэнцүү. Нийлбэр нь $90^\\circ$ байж болох уу?", "Vertical angles are equal. Can their sum be $90^\\circ$?")),
        ("Хамар хоёр өнцөг хоёулаа хурц байна.", "Both angles of a linear pair are acute.", "N",
         [("Хоёр хурц өнцгийн нийлбэр $180^\\circ$-аас бага.", "Two acute angles add up to less than $180^\\circ$."), ("Нэг ч жишээ олдохгүй. Хоёр хурц өнцгийн нийлбэр $180^\\circ$ хүрэхгүй.", "There is no example. Two acute angles never reach $180^\\circ$."), ("Нэг ч тохиолдол байхгүй. Нийлбэрийг нь бодож үзээрэй.", "There is no such case. Think about the sum.")],
         ("Хурц өнцөг бүр $90^\\circ$-аас бага тул нийлбэр нь $180^\\circ$-аас бага. Хамар өнцгүүдийн нийлбэр яг $180^\\circ$.", "Each acute angle is less than $90^\\circ$, so the sum is less than $180^\\circ$. A linear pair makes exactly $180^\\circ$."), ("Хамар хоёр өнцгийн нийлбэр хэд вэ? Хоёр хурц өнцөг тийм нийлбэртэй байж чадах уу?", "What is the sum of a linear pair? Can two acute angles have that sum?")),
        ("Гүйцээлт хоёр өнцгийн дүүргэгч өнцгүүд хоёулаа мохоо байна.", "If two angles are complementary, both of their supplements are obtuse.", "A",
         [("Гүйцээлт хоёр өнцөг хоёулаа хурц. Хурц өнцгийн дүүргэгч ямар өнцөг вэ?", "Both complementary angles are acute. What kind of angle is the supplement of an acute angle?"), ("$30^\\circ$ ба $60^\\circ$ өнцгийг шалгаарай. Дүүргэгч нь $150^\\circ$ ба $120^\\circ$.", "Test $30^\\circ$ and $60^\\circ$. The supplements are $150^\\circ$ and $120^\\circ$."), ("Өөр хос өнцгөөр бас шалгаарай, жишээ нь $20^\\circ$ ба $70^\\circ$.", "Test other pairs too, such as $20^\\circ$ and $70^\\circ$.")],
         ("Гүйцээлт хоёр өнцөг хоёулаа $90^\\circ$-аас бага. Иймд дүүргэгч тус бүр $180^\\circ - 90^\\circ = 90^\\circ$-аас их, $180^\\circ$-аас бага.", "Both angles are less than $90^\\circ$, so each supplement is more than $180^\\circ - 90^\\circ = 90^\\circ$ and less than $180^\\circ$."), ("Гүйцээлт хоёр өнцөг ямар төрлийн өнцөг вэ?", "What kind of angles are two complementary angles?")),
    ][i])


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Биссектрис ба дундаж цэг", "Bisectors and midpoints"),
          ("Аль өнцгийг эсвэл аль хэрчмийг тэнцүү хоёр хуваасныг эхлээд нэрлээрэй.", "First name the angle or the segment that is cut into two equal parts."),
          ("Биссектрисийн үүсгэсэн тэнцүү хагасуудыг өөр хамаарлуудтай хослуулах.", "Combine the equal halves made by a bisector with other relations."),
          ("Биссектрис бүтнийг хагаслана. Хагас өгөгдсөн бол $2$-оор үржүүлнэ.", "A bisector halves the whole. If a half is given, double it."))


@Fp.kind("figure", 1, [(18,), (21,), (34,)])
def _(a):
    v = 3 * a
    return P(f"Зурагт $OB$ нь $\\angle AOC$ өнцгийн, $OC$ нь $\\angle AOD$ өнцгийн биссектрис. $\\angle AOB = {a}^\\circ$ бол $\\angle BOD$ хэдэн градус вэ?", f"In the figure $OB$ bisects $\\angle AOC$, and $OC$ bisects $\\angle AOD$. $\\angle AOB = {a}^\\circ$. How many degrees is $\\angle BOD$?",
             n(v), [w(4 * a, "part-for-whole", "Энэ нь $\\angle AOD$. $\\angle AOB$ өнцгийг хасах үлджээ.", "That is $\\angle AOD$. $\\angle AOB$ still has to be taken away."), w(2 * a, "stopped-early", "Энэ нь $\\angle AOC$ ба $\\angle COD$ өнцгийн хэмжээ.", "That is the size of $\\angle AOC$ and of $\\angle COD$."), w(a, "wrong-idea", "$\\angle BOC$ ийм хэмжээтэй. $\\angle COD$ өнцгийг нэмээрэй.", "That is $\\angle BOC$. Add $\\angle COD$.")],
             (f"$\\angle BOC = {a}^\\circ$, $\\angle AOC = {2*a}^\\circ$ тул $\\angle COD = {2*a}^\\circ$. $\\angle BOD = {a}^\\circ + {2*a}^\\circ = {v}^\\circ$.", f"$\\angle BOC = {a}^\\circ$ and $\\angle AOC = {2*a}^\\circ$, so $\\angle COD = {2*a}^\\circ$. $\\angle BOD = {a}^\\circ + {2*a}^\\circ = {v}^\\circ$."),
             ("Эхлээд $\\angle AOC$, дараа нь $\\angle COD$ өнцгийг олоорой.", "Find $\\angle AOC$ first, then $\\angle COD$."), [f"Eq(2*(2*{a}) - {a}, {v})"], fig=star({"A": 0, "B": a, "C": 2 * a, "D": 4 * a}))


@Fp.kind("figure", 2, [(35,), (28,), (52,)])
def _(a):
    v = 90 - a
    fig = star({"C": 180 - 2 * a, "M": 180 - a, "N": 90 - a}, lines=[("A", "B", 180)], angs=[("A", "M", f"{a}°")])
    return P(f"Зурагт $AOB$ шулуун. $OM$ нь $\\angle AOC$ өнцгийн, $ON$ нь $\\angle COB$ өнцгийн биссектрис. $\\angle AOM = {a}^\\circ$ бол $\\angle NOB$ хэдэн градус вэ?", f"In the figure $AOB$ is a straight line. $OM$ bisects $\\angle AOC$, and $ON$ bisects $\\angle COB$. $\\angle AOM = {a}^\\circ$. How many degrees is $\\angle NOB$?",
             n(v), [w(180 - 2 * a, "stopped-early", "Энэ нь $\\angle COB$. $ON$ түүнийг хагаслана.", "That is $\\angle COB$. $ON$ halves it."), w(Q(180 - a, 2), "arith", "$\\angle AOM$ бол $\\angle AOC$ өнцгийн зөвхөн хагас.", "$\\angle AOM$ is only half of $\\angle AOC$."), w(a, "wrong-idea", "Хоёр биссектрис өөр өөр өнцгийг хагасална. Хагасууд нь тэнцүү байх албагүй.", "The two bisectors halve different angles, so their halves need not be equal.")],
             (f"$\\angle AOC = 2 \\cdot {a}^\\circ = {2*a}^\\circ$, $\\angle COB = 180^\\circ - {2*a}^\\circ = {180-2*a}^\\circ$, $\\angle NOB = {180-2*a}^\\circ \\div 2 = {v}^\\circ$.", f"$\\angle AOC = 2 \\cdot {a}^\\circ = {2*a}^\\circ$, $\\angle COB = 180^\\circ - {2*a}^\\circ = {180-2*a}^\\circ$ and $\\angle NOB = {180-2*a}^\\circ \\div 2 = {v}^\\circ$."),
             ("$\\angle AOC$ өнцгийг, дараа нь түүний хамар өнцгийг олоорой.", "Find $\\angle AOC$, then the angle that forms a linear pair with it."), [f"Eq(Rational(180 - 2*{a}, 2), {v})"], fig=fig)


@Fp.kind("figure", 2, [((3, -5), (1, 7), (2, -1)), ((5, -8), (2, 10), (1, 9)), ((4, -3), (3, 2), (2, 3))])
def _(p, q, r):
    x = Q(q[1] - p[1], p[0] - q[0])
    s, c = p[0] * x + p[1], r[0] * x + r[1]
    v = 2 * c
    k = 5 / float(max(s, c))
    pts = {"O": (0, 0), "A": pol(s * k, 180), "B": pol(s * k, 0), "C": pol(c * k, 125), "D": pol(c * k, 305)}
    fig = geo_fig(pts, [seg("A", "O", lab(*p)), seg("O", "B", lab(*q)), seg("C", "O", lab(*r)), seg("O", "D")], show="ABCDO", height=190)
    return P("Зурагт $AB$ ба $CD$ хэрчим $O$ цэгт огтлолцож, бие биеэ тэнцүү хоёр хуваажээ. $CD$ хэрчмийн уртыг олоорой.", "In the figure the segments $AB$ and $CD$ cross at $O$ and bisect each other. Find the length of $CD$.",
             n(v), [w(c, "part-for-whole", "Энэ нь зөвхөн $CO$, $CD$ хэрчмийн хагас.", "That is only $CO$, half of $CD$."), w(2 * s, "wrong-relation", "Энэ нь $AB$ хэрчмийн урт.", "That is the length of $AB$."), w(x, "stopped-early", "Энэ нь $x$. $CO$ хэрчмийг олохын тулд орлуулаарай.", "That is $x$. Put it in to find $CO$."), w(s + c, "wrong-relation", "$AO$ ба $CO$ хоёр өөр хэрчмийн хагас.", "$AO$ and $CO$ are halves of different segments.")],
             (f"$AO = OB$: ${tx(*p)} = {tx(*q)}$, $x = {num(x)}$. $CO = {tx(*r)} = {num(c)}$, $CD = 2 \\cdot {num(c)} = {num(v)}$.", f"$AO = OB$: ${tx(*p)} = {tx(*q)}$, $x = {num(x)}$. $CO = {tx(*r)} = {num(c)}$ and $CD = 2 \\cdot {num(c)} = {num(v)}$."),
             ("$O$ нь хоёр хэрчмийн дундаж цэг. Өгсөн илэрхийллүүдийн аль хоёр нь тэнцүү вэ?", "$O$ is the midpoint of both segments. Which two of the given expressions are equal?"), [f"Eq(2*({r[0]}*x+({r[1]})).subs(x, solve({p[0]}*x+({p[1]})-({q[0]}*x+({q[1]})), x)[0]), {S(v)})"], fig=fig)


@Fp.kind("figure", 2, [(50,), (38,), (74,)])
def _(t):
    v = Q(180 - t, 2)
    pts = {"P": (0, 0), "A": (-4.2, 0), "B": (4.6, 0), "A'": pol(4.2, t), "Q": pol(4.4, t + v)}
    fig = geo_fig(pts, [seg("A", "P", dashed=True), seg("P", "B"), seg("P", "Q"), seg("P", "A'"), ang("P", "B", "A'", f"{t}°")], show=pts, height=180)
    return P(f"Зурагт цаасны $AB$ ирмэг дээр $P$ цэг авч, цаасыг $PQ$ шулуунаар нугалжээ. Ингэхэд $PA$ ирмэг $PA'$ байрлалд очсон. $\\angle A'PB = {t}^\\circ$ бол $\\angle APQ$ хэдэн градус вэ?", f"In the figure $P$ is a point on the edge $AB$ of a sheet of paper. The paper is folded along $PQ$, and the edge $PA$ moves to $PA'$. $\\angle A'PB = {t}^\\circ$. How many degrees is $\\angle APQ$?",
             n(v), [w(180 - t, "part-for-whole", "Энэ нь $\\angle APA'$. Нугалаас түүнийг тэнцүү хоёр хуваана.", "That is $\\angle APA'$. The fold cuts it into two equal parts."), w(t, "wrong-idea", "Нугалахад давхцах өнцгүүд нь $\\angle APQ$ ба $\\angle QPA'$.", "The angles that fall on each other in the fold are $\\angle APQ$ and $\\angle QPA'$."), w(Q(t, 2), "wrong-relation", "Нугалаас $\\angle A'PB$ өнцгийг биш, $\\angle APA'$ өнцгийг хагаслана.", "The fold does not halve $\\angle A'PB$. It halves $\\angle APA'$.")],
             (f"$\\angle APA' = 180^\\circ - {t}^\\circ = {180-t}^\\circ$. Нугалахад $\\angle APQ$ ба $\\angle QPA'$ давхцах тул тэнцүү: ${180-t}^\\circ \\div 2 = {num(v)}^\\circ$.", f"$\\angle APA' = 180^\\circ - {t}^\\circ = {180-t}^\\circ$. In the fold $\\angle APQ$ falls on $\\angle QPA'$, so they are equal: ${180-t}^\\circ \\div 2 = {num(v)}^\\circ$."),
             ("Нугалаас бол биссектрис. Ямар өнцгийн биссектрис вэ?", "The fold is a bisector. What angle does it bisect?"), [f"Eq(2*{S(v)} + {t}, 180)"], fig=fig)


@Fp.kind("figure", 3, [(116,), (94,), (128,)])
def _(t):
    h = Q(180 - t, 2)
    v = t + h
    # OA points left; OC is above the line AB, OD below it
    fig = star({"M": 180 - h}, lines=[("A", "B", 180), ("C", "D", t)], angs=[("A", "D", f"{t}°")])
    return P(f"Зурагт $AB$ ба $CD$ шулуун $O$ цэгт огтлолцсон, $OM$ нь $\\angle AOC$ өнцгийн биссектрис. $\\angle AOD = {t}^\\circ$ бол $\\angle MOD$ хэдэн градус вэ?", f"In the figure the lines $AB$ and $CD$ cross at $O$, and $OM$ bisects $\\angle AOC$. $\\angle AOD = {t}^\\circ$. How many degrees is $\\angle MOD$?",
             n(v), [w(h, "stopped-early", "Энэ нь $\\angle MOA$. $\\angle AOD$ өнцгийг нэмэх үлджээ.", "That is $\\angle MOA$. $\\angle AOD$ still has to be added."), w(180 - t, "stopped-early", "Энэ нь $\\angle AOC$.", "That is $\\angle AOC$."), w(t + Q(t, 2), "wrong-relation", "$OM$ нь $\\angle AOD$ өнцгийг биш, $\\angle AOC$ өнцгийг хагаслана.", "$OM$ halves $\\angle AOC$, not $\\angle AOD$.")],
             (f"$\\angle AOC = 180^\\circ - {t}^\\circ = {180-t}^\\circ$, $\\angle MOA = {num(h)}^\\circ$. $\\angle MOD = {num(h)}^\\circ + {t}^\\circ = {num(v)}^\\circ$.", f"$\\angle AOC = 180^\\circ - {t}^\\circ = {180-t}^\\circ$ and $\\angle MOA = {num(h)}^\\circ$. $\\angle MOD = {num(h)}^\\circ + {t}^\\circ = {num(v)}^\\circ$."),
             ("$\\angle MOD$ нь $\\angle MOA$ ба $\\angle AOD$ өнцгөөс бүтнэ.", "$\\angle MOD$ is made of $\\angle MOA$ and $\\angle AOD$."), [f"Eq(Rational(180 - {t}, 2) + {t}, {S(v)})"], fig=fig)


@Fp.kind("figure", 3, [(46, 124), (70, 170), (58, 90)])
def _(s, T):
    v = Q(s, 2)
    fig = star({"A": 0, "C": s, "B": T, "M": Q(T, 2), "N": s + Q(T - s, 2)}, angs=[("A", "C", f"{s}°")])
    return P(f"Зурагт $OC$ цацраг $\\angle AOB$ дотор оршино. $OM$ нь $\\angle AOB$ өнцгийн, $ON$ нь $\\angle COB$ өнцгийн биссектрис. $\\angle AOC = {s}^\\circ$ бол $\\angle MON$ хэдэн градус вэ?", f"In the figure the ray $OC$ lies inside $\\angle AOB$. $OM$ bisects $\\angle AOB$, and $ON$ bisects $\\angle COB$. $\\angle AOC = {s}^\\circ$. How many degrees is $\\angle MON$?",
             n(v), [w(s, "part-for-whole", "$\\angle AOC$ нь $\\angle AOB$ ба $\\angle COB$ хоёрын ялгавар. Энд хагасуудынх нь ялгавар хэрэгтэй.", "$\\angle AOC$ is the difference of $\\angle AOB$ and $\\angle COB$. Here the difference of their halves is needed."), w(2 * s, "arith", "Хоёр дахин авах биш, хагаслана.", "Halve it, do not double it."), w(Q(s, 4), "arith", "Нэг л удаа хагаслана.", "Halve it only once.")],
             (f"$\\angle MON = \\frac{{1}}{{2}}\\angle AOB - \\frac{{1}}{{2}}\\angle COB = \\frac{{1}}{{2}}\\angle AOC = {num(v)}^\\circ$. $\\angle AOB$ хэд байх нь хамаагүй.", f"$\\angle MON = \\frac{{1}}{{2}}\\angle AOB - \\frac{{1}}{{2}}\\angle COB = \\frac{{1}}{{2}}\\angle AOC = {num(v)}^\\circ$. The size of $\\angle AOB$ does not matter."),
             ("$\\angle COB = y$ гэж тэмдэглээд $\\angle MOB$ ба $\\angle NOB$ өнцгийг $y$-ээр илэрхийлээрэй.", "Let $\\angle COB = y$ and write $\\angle MOB$ and $\\angle NOB$ in terms of $y$."), [f"Eq(expand((x + {s})/2 - x/2), {S(v)})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and correct the mistake"),
         ("Бодолтыг мөр мөрөөр нь шалгаж, алдааг олоод зөв хариуг бичээрэй.", "Check the work line by line, find the mistake and write what is correct."),
         ("Урт ба өнцгийн бодолтын алдааг олж засах.", "Find and correct mistakes in work on lengths and angles."),
         ("Өгөгдсөн зүйлийг зөвхөн зурагт харагдаж байгаагаас ялгаарай.", "Separate what is given from what only looks true in the figure."))


@G.kind("find-the-mistake", 1, [(-8, 3), (-12, -5), (-4, 9)])
def _(a, b):
    got = {(-8, 3): ("8 - 3", 5), (-12, -5): ("12 + 5", 17), (-4, 9): ("9 - 4", 5)}[(a, b)]
    v = abs(a - b)
    side = b > 0
    return P(f"Тоон шулуун дээр $A$ цэгийн координат ${a}$, $B$ цэгийнх ${b}$. Номин $AB = {got[0]} = {got[1]}$ гэж бодов. Алдааг засаж, $AB$ хэрчмийн уртыг олоорой.", f"On a number line $A$ is at ${a}$ and $B$ is at ${b}$. Nomin wrote $AB = {got[0]} = {got[1]}$. Correct the mistake and find the length of $AB$.",
             n(v), [w(got[1], "arith", "Энэ нь Номингийн буруу хариу. Координатуудын тэмдгийг анхаараарай.", "That is Nomin's wrong answer. Mind the signs of the coordinates."), w(-v, "wrong-idea", "Урт сөрөг байж болохгүй.", "A length cannot be negative."), w(Q(v, 2), "wrong-relation", "Энэ нь $AB$ хэрчмийн хагас.", "That is half of $AB$.")],
             (f"$AB = |{a} - {br(b)}| = {v}$. " + ("$A$, $B$ хоёр тэгийн хоёр талд байгаа тул тэгээс хүртэлх зайг нь нэмнэ." if side else "$A$, $B$ хоёр тэгийн нэг талд байгаа тул тэгээс хүртэлх зайг нь хасна."), f"$AB = |{a} - {br(b)}| = {v}$. " + ("$A$ and $B$ are on opposite sides of zero, so their distances from zero are added." if side else "$A$ and $B$ are on the same side of zero, so their distances from zero are subtracted.")),
             ("$A$, $B$ хоёр тэгийн нэг талд байна уу, хоёр талд нь байна уу?", "Are $A$ and $B$ on the same side of zero or on opposite sides?"), [f"Eq(Abs({a} - ({b})), {v})"])


@G.kind("find-the-mistake", 1, [(65,), (48,), (137,)])
def _(r):
    v = 180 - r
    mn, en = (("мохоо", "хурц"), ("obtuse", "acute")) if v > 90 else (("хурц", "мохоо"), ("acute", "obtuse"))
    return P(f"Туяа зургийн $\\angle AOB$ өнцгийг транспортироор хэмжжээ. Өнцгийн нэг тал яг $0^\\circ$ дээр байсан боловч нөгөө талыг нь хоёр эгнээ тооны буруугаас нь уншиж, ${r}^\\circ$ гэж бичжээ. Өнцгийн зөв хэмжээ хэдэн градус вэ?", f"Tuya measured $\\angle AOB$ in the figure with a protractor. One side was exactly at $0^\\circ$, but for the other side she read the wrong one of the two rows of numbers and wrote ${r}^\\circ$. How many degrees is the angle really?",
             n(v), [w(r, "wrong-idea", f"Зурагт өнцөг {mn[0]} байна. ${r}^\\circ$ бол {mn[1]} өнцөг.", f"The angle in the figure is {en[0]}, but ${r}^\\circ$ is {en[1]}."), w(abs(90 - r), "ninety-for-180", "Нэг хуваарь дээрх хоёр тооны нийлбэр $90^\\circ$ биш, $180^\\circ$.", "The two numbers at one mark add up to $180^\\circ$, not $90^\\circ$."), w(360 - r, "wrong-idea", "Транспортир дээр $180^\\circ$ хүртэл л тоо бий.", "A protractor only goes up to $180^\\circ$.")],
             (f"Нэг хуваарь дээрх хоёр эгнээний тоо нийлээд $180^\\circ$ болно: $180^\\circ - {r}^\\circ = {v}^\\circ$. Зургийн өнцөг {mn[0]} тул тохирч байна.", f"The two numbers at one mark make $180^\\circ$ together: $180^\\circ - {r}^\\circ = {v}^\\circ$. The angle in the figure is {en[0]}, so this fits."),
             ("Зургийн өнцөг хурц уу, мохоо юу?", "Is the angle in the figure acute or obtuse?"), [f"Eq(180 - {r}, {v})"], fig=star({"A": 0, "B": v}))


@G.kind("find-the-mistake", 2, [((48, 132, 48, 134), 134), ((67, 113, 76, 113), 76), ((125, 65, 125, 55), 65)])
def _(m, bad):
    u = m[0]
    v = (u, 180 - u)[m.index(bad) % 2]
    good = 180 - v
    return P("Хоёр шулуун огтлолцжээ. Анар дөрвөн өнцгийг хэмжиж зурагт бичсэн боловч нэгийг нь буруу хэмжсэн байна. Буруу хэмжсэн өнцгийн зөв хэмжээ хэдэн градус вэ?", "Two straight lines cross. Anar measured the four angles and wrote them on the figure, but one of them is wrong. How many degrees is the wrongly measured angle really?",
             n(v), [w(bad, "wrong-idea", "Энэ бол буруу хэмжсэн утга өөрөө.", "That is the wrong measurement itself."), w(good, "wrong-relation", f"${good}^\\circ$ хоёр удаа гарсан бөгөөд босоо өнцгүүд тэнцүү. Алдаа нөгөө хоёрын нэгэнд нь байна.", f"${good}^\\circ$ appears twice, and vertical angles are equal. The mistake is in one of the other two."), w(180 - bad, "wrong-relation", "Буруу хэмжсэн утгыг биш, зөв хэмжсэн хамар өнцгийг $180^\\circ$-аас хасна.", "Take the correctly measured neighbour from $180^\\circ$, not the wrong value.")],
             (f"${good}^\\circ$ хоёр удаа гарсан тул зөв. Хамар өнцөг нь $180^\\circ - {good}^\\circ = {v}^\\circ$. Иймд ${bad}^\\circ$ буруу, ${v}^\\circ$ байх ёстой.", f"${good}^\\circ$ appears twice, so it is right. The neighbouring angles are $180^\\circ - {good}^\\circ = {v}^\\circ$. So ${bad}^\\circ$ is wrong and should be ${v}^\\circ$."),
             ("Босоо өнцгүүд тэнцүү, хамар өнцгүүдийн нийлбэр $180^\\circ$. Энэ хоёр дүрмээр дөрвөн тоог шалгаарай.", "Vertical angles are equal and a linear pair makes $180^\\circ$. Test the four numbers with these two rules."), [f"Eq(180 - {good}, {v})", f"Eq({m.count(good)}, 2)"], fig=cross(u, {k + 1: f"{t}°" for k, t in enumerate(m)}, tilt=-10))


@G.kind("find-the-mistake", 2, [(125,), (100,), (140,)])
def _(a):
    v = 360 - 2 * a
    return P(f"$OA$, $OB$, $OC$ нь нэг хавтгайд орших гурван өөр цацраг, $\\angle AOB = \\angle BOC = {a}^\\circ$. Тэмүүлэн «$\\angle AOC = {2*a}^\\circ$» гэв. Өнцгийг $180^\\circ$-аас ихгүйгээр хэмждэг бол $\\angle AOC$ үнэндээ хэдэн градус вэ?", f"$OA$, $OB$ and $OC$ are three different rays in one plane, with $\\angle AOB = \\angle BOC = {a}^\\circ$. Temuulen says “$\\angle AOC = {2*a}^\\circ$”. If angles are measured up to $180^\\circ$, how many degrees is $\\angle AOC$ really?",
             n(v), [w(2 * a, "wrong-idea", "Энэ нь $180^\\circ$-аас их. Нөгөө талаар нь хэмжээрэй.", "That is more than $180^\\circ$. Measure it the other way round."), w(180 - a, "wrong-relation", "Энэ нь зөвхөн нэг өнцгийн дүүргэгч.", "That is the supplement of just one of the angles."), w(2 * a - 180, "arith", f"${2*a}^\\circ$ нь $180^\\circ$-аас хэдээр их болохыг олжээ. Бүтэн эргэлт буюу $360^\\circ$-аас хасах ёстой.", f"That is how much ${2*a}^\\circ$ is over $180^\\circ$. Subtract it from a full turn of $360^\\circ$ instead.")],
             (f"Гурван өнцөг $O$ цэгийг бүтэн тойрно: $\\angle AOC = 360^\\circ - 2 \\cdot {a}^\\circ = {v}^\\circ$.", f"The three angles go all the way round $O$: $\\angle AOC = 360^\\circ - 2 \\cdot {a}^\\circ = {v}^\\circ$."),
             ("Гурван цацрагийг зурж, $OA$ цацрагаас $OC$ хүртэлх богино замыг хараарай.", "Draw the three rays and look at the shorter way from $OA$ to $OC$."), [f"Eq(360 - {a} - {a}, {v})", f"Lt({v}, 180)"])


@G.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    u, l1, l2, rows, bad, why, chk = [
        (70, "3x+10", "5x\u221230", ["(3x + 10) + (5x - 30) = 180", "8x - 20 = 180", "x = 25", "3x + 10 = 85"], 1,
         ("Тэмдэглэсэн өнцгүүд босоо тул тэнцүү: $3x + 10 = 5x - 30$, $x = 20$, өнцөг нь $70^\\circ$. Алдаа $1$-р мөрөнд байна.", "The marked angles are vertical, so they are equal: $3x + 10 = 5x - 30$, $x = 20$ and the angle is $70^\\circ$. The mistake is in line $1$."), ["Eq(solve(3*x+10-(5*x-30), x)[0], 20)", "Ne(3*25+10, 5*25-30)"]),
        (80, "2x+30", "5x\u221245", ["2x + 30 = 5x - 45", "3x = 15", "x = 5", "2x + 30 = 40"], 2,
         ("$1$-р мөр зөв. Гэвч $30 + 45 = 75$ тул $3x = 75$, $x = 25$, өнцөг нь $80^\\circ$. Алдаа $2$-р мөрөнд байна.", "Line $1$ is right. But $30 + 45 = 75$, so $3x = 75$, $x = 25$ and the angle is $80^\\circ$. The mistake is in line $2$."), ["Eq(solve(2*x+30-(5*x-45), x)[0], 25)", "Ne(30+45, 15)"]),
        (55, "4x\u22125", "2x+25", ["4x - 5 = 2x + 25", "2x = 30", "x = 15", "4x - 5 = 65"], 4,
         ("Эхний гурван мөр зөв. $x = 15$ үед $4 \\cdot 15 - 5 = 55$, $65$ биш. Алдаа $4$-р мөрөнд байна.", "The first three lines are right. For $x = 15$, $4 \\cdot 15 - 5 = 55$, not $65$. The mistake is in line $4$."), ["Eq(solve(4*x-5-(2*x+25), x)[0], 15)", "Eq(4*15-5, 55)"])][i]
    t = lambda h: table(h, [[f"${k+1}$", f"${r}$"] for k, r in enumerate(rows)])
    fol = ("Энэ мөр өмнөх мөрөөсөө зөв гарсан.", "This line follows correctly from the one before it.")
    fb = {1: ("Тэмдэглэсэн өнцгүүд босоо. Тэнцүүлсэн нь зөв.", "The marked angles are vertical. Setting them equal is right."), 2: fol, 3: fol, 4: ("Энэ мөрийн орлуулалт өмнөх мөртэйгөө таарч байна. Алдаа түүнээс өмнө гарсан.", "The substitution here agrees with the line above. The mistake was made earlier.")}
    return P(f"Зурагт хоёр шулуун огтлолцжээ. Тэмдэглэсэн өнцгийг олсон бодолтод нэг алдаа бий. Алдаа анх гарсан мөрийн дугаарыг бичээрэй.{t(['мөр', 'бодолт'])}", f"The figure shows two crossing lines. The table shows how a marked angle was found, with one mistake in the work. Write the number of the line where the mistake is made.{t(['line', 'work'])}",
             n(bad), [w(k, "wrong-idea", *fb[k]) for k in (1, 2, 3, 4) if k != bad], why, ("Эхлээд тэмдэглэсэн хоёр өнцгийн хамаарлыг нэрлээрэй. Дараа нь мөр бүрийг шалгаарай.", "First name the relation between the two marked angles. Then check each line."), chk,
             fig=cross(u, {1: f"({l1})°", 3: f"({l2})°"}, height=190))


@G.kind("open", 3, [(0,), (1,), (2,)])
def _(i):
    mn, en, v, wr, why, ck, h = [
        ("Хурц өнцөг дээр $35^\\circ$ нэмэхэд үргэлж хурц өнцөг гарна.", "Adding $35^\\circ$ to an acute angle always gives an acute angle.", 55,
         [(56, "wrong-idea", "$56^\\circ$ бас няцаана, гэхдээ түүнээс бага нь бий.", "$56^\\circ$ disproves it too, but there is a smaller angle."), (54, "wrong-idea", "$54^\\circ + 35^\\circ = 89^\\circ$ нь хурц хэвээр.", "$54^\\circ + 35^\\circ = 89^\\circ$ is still acute."), (145, "ninety-for-180", "$145^\\circ$ бол хурц өнцөг биш. Нийлбэр нь $90^\\circ$ хүрэх хурц өнцгийг олоорой.", "$145^\\circ$ is not an acute angle. Look for an acute angle whose sum reaches $90^\\circ$.")],
         ("$55^\\circ + 35^\\circ = 90^\\circ$ нь тэгш өнцөг, хурц биш. Түүнээс бага өнцгийн хувьд нийлбэр $90^\\circ$ хүрэхгүй.", "$55^\\circ + 35^\\circ = 90^\\circ$ is a right angle, not an acute one. For smaller angles the sum stays below $90^\\circ$."), ["Eq(55 + 35, 90)", "Lt(54 + 35, 90)"], ("Нийлбэр нь хурц биш болж эхлэх хэмжээ хэд вэ?", "At what size does the sum stop being acute?")),
        ("Хурц өнцгийг $3$ дахин ихэсгэхэд үргэлж $180^\\circ$-аас бага өнцөг гарна.", "Multiplying an acute angle by $3$ always gives an angle less than $180^\\circ$.", 60,
         [(61, "wrong-idea", "$61^\\circ$ бас няцаана, гэхдээ түүнээс бага нь бий.", "$61^\\circ$ disproves it too, but there is a smaller angle."), (59, "wrong-idea", "$3 \\cdot 59^\\circ = 177^\\circ$ нь $180^\\circ$-аас бага.", "$3 \\cdot 59^\\circ = 177^\\circ$ is less than $180^\\circ$."), (30, "ninety-for-180", "$3 \\cdot 30^\\circ = 90^\\circ$ нь $180^\\circ$-аас бага.", "$3 \\cdot 30^\\circ = 90^\\circ$ is less than $180^\\circ$.")],
         ("$3 \\cdot 60^\\circ = 180^\\circ$ нь $180^\\circ$-аас бага биш. Түүнээс бага өнцгийн хувьд өгүүлбэр үнэн.", "$3 \\cdot 60^\\circ = 180^\\circ$ is not less than $180^\\circ$. For smaller angles the claim holds."), ["Eq(3*60, 180)", "Lt(3*59, 180)"], ("Ямар хурц өнцгийг $3$ дахин ихэсгэхэд яг $180^\\circ$ болох вэ?", "What acute angle becomes exactly $180^\\circ$ when it is tripled?")),
        ("Мохоо өнцгийн хагас дээр $10^\\circ$ нэмэхэд үргэлж хурц өнцөг гарна.", "Half of an obtuse angle plus $10^\\circ$ is always an acute angle.", 160,
         [(80, "stopped-early", "$80^\\circ$ бол мохоо өнцгийн хагас. Мохоо өнцөг өөрөө хэд вэ?", "$80^\\circ$ is the half. How large is the obtuse angle itself?"), (161, "wrong-idea", "$161^\\circ$ бас няцаана, гэхдээ түүнээс бага нь бий.", "$161^\\circ$ disproves it too, but there is a smaller angle."), (170, "arith", "$170^\\circ$ бас няцаана, гэхдээ түүнээс бага нь бий.", "$170^\\circ$ disproves it too, but there is a smaller angle.")],
         ("$160^\\circ \\div 2 + 10^\\circ = 90^\\circ$ нь хурц биш. Түүнээс бага мохоо өнцгийн хувьд нийлбэр $90^\\circ$ хүрэхгүй.", "$160^\\circ \\div 2 + 10^\\circ = 90^\\circ$ is not acute. For smaller obtuse angles the sum stays under $90^\\circ$."), ["Eq(160/2 + 10, 90)", "Lt(Rational(159, 2) + 10, 90)"], ("Нийлбэр нь яг $90^\\circ$ болох мохоо өнцгийг олоорой.", "Find the obtuse angle for which the sum is exactly $90^\\circ$."))][i]
    return P(f"«{mn}» Энэ өгүүлбэр худал. Үүнийг няцаах, бүхэл градустай хамгийн бага өнцөг хэдэн градус вэ?", f"“{en}” This claim is false. How many degrees is the smallest angle, measured in whole degrees, that disproves it?",
             n(v), [w(*t) for t in wr], why, h, ck)


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    same = lambda t: (t, t)
    if i == 0:
        fig = geo_fig({"A": (-4.5, 0), "M": (0, 0), "B": (4.5, 0), "C": pol(4.1, 86)}, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("M", "C")], show="AMBC", height=170)
        q = [("$M$ нь $AB$ хэрчмийн дундаж цэг.", "$M$ is the midpoint of the segment $AB$."), same("$\\angle AMC = 90^\\circ$"), same("$\\angle AMC + \\angle CMB = 180^\\circ$"), same("$CM = AM$")]
        good, bad, giv = "13", ["12", "123", "1"], ("Зурагт $A$, $M$, $B$ цэг нэг шулуун дээр оршино.", "In the figure $A$, $M$ and $B$ lie on one line.")
        why = ("Зураасаар $AM = MB$ гэж тэмдэглэсэн тул $1$ зөв. $AMB$ шулуун тул $3$ зөв. $\\angle AMC$ тэгш өнцөг эсвэл $CM = AM$ гэсэн тэмдэг байхгүй.", "The ticks say $AM = MB$, so $1$ holds. $AMB$ is a straight line, so $3$ holds. There is no mark that $\\angle AMC$ is a right angle or that $CM = AM$.")
        look = ("$\\angle AMC$ тэгш өнцөг шиг харагдаж байгаа ч тэмдэглээгүй байна.", "$\\angle AMC$ looks like a right angle, but it is not marked.")
        fb = [look, look, ("$\\angle AMC$ ба $\\angle CMB$ хамар өнцөг. Нийлбэр нь хэд вэ?", "$\\angle AMC$ and $\\angle CMB$ are a linear pair. What is their sum?")]
    elif i == 1:
        fig = geo_fig({"A": (-4, 0), "B": (4, 0), "C": (0, 3), "D": (0, -3), "O": (0, 0)}, [seg("A", "B"), seg("C", "D"), ang("O", "C", "B", right=True)], show="ABCDO", height=190)
        q = [("$O$ нь $AB$ хэрчмийн дундаж цэг.", "$O$ is the midpoint of the segment $AB$."), same("$\\angle AOD = 90^\\circ$"), same("$\\angle AOC = \\angle DOB$"), same("$OC = OD$")]
        good, bad, giv = "23", ["123", "3", "2"], ("Зурагт $AB$ ба $CD$ хэрчим $O$ цэгт огтлолцоно.", "In the figure the segments $AB$ and $CD$ cross at $O$.")
        why = ("$\\angle COB = 90^\\circ$ гэж тэмдэглэсэн. $\\angle AOD$ түүнтэй босоо тул $2$ зөв. $\\angle AOC$ ба $\\angle DOB$ босоо тул $3$ зөв. Тэнцүү хэрчмийн тэмдэг байхгүй.", "$\\angle COB = 90^\\circ$ is marked. $\\angle AOD$ is vertical to it, so $2$ holds. $\\angle AOC$ and $\\angle DOB$ are vertical angles, so $3$ holds. No segments are marked equal.")
        fb = [("$OA$ ба $OB$ тэнцүү харагдаж байгаа ч тэмдэглээгүй байна.", "$OA$ and $OB$ look equal, but they are not marked."), ("$\\angle AOD$ нь $\\angle COB$ өнцөгтэй босоо.", "$\\angle AOD$ is vertical to $\\angle COB$."), ("$\\angle AOC$ ба $\\angle DOB$ босоо өнцөг.", "$\\angle AOC$ and $\\angle DOB$ are vertical angles.")]
    else:
        fig = star({"A": 0, "B": 43, "C": 86}, angs=[("A", "B", None, {"arcs": 2}), ("B", "C", None, {"arcs": 2})])
        q = [("$OB$ нь $\\angle AOC$ өнцгийн биссектрис.", "$OB$ bisects $\\angle AOC$."), same("$\\angle AOC = 90^\\circ$"), same("$\\angle AOB = 45^\\circ$"), same("$\\angle AOC = 2 \\cdot \\angle BOC$")]
        good, bad, giv = "14", ["1", "123", "1234"], ("Зурагт $OB$ цацраг $\\angle AOC$ дотор оршино.", "In the figure the ray $OB$ lies inside $\\angle AOC$.")
        why = ("Нумаар $\\angle AOB = \\angle BOC$ гэж тэмдэглэсэн тул $1$, $4$ зөв. Өнцгийн хэмжээ өгөөгүй тул $2$, $3$ мөрдөн гарахгүй.", "The arcs say $\\angle AOB = \\angle BOC$, so $1$ and $4$ hold. No size is given, so $2$ and $3$ do not follow.")
        size = ("Өнцгийн хэмжээ өгөөгүй. Тэгш өнцгийн тэмдэг ч байхгүй.", "No size is given, and there is no right-angle mark.")
        fb = [("$\\angle AOC$ нь $\\angle BOC$ өнцгөөс хэд дахин их вэ?", "How many times as large as $\\angle BOC$ is $\\angle AOC$?"), size, size]
    L = lambda s: ", ".join(f"${c}$" for c in s)
    T = [table(h, [[f"${k+1}$", t[j]] for k, t in enumerate(q)]) for j, h in enumerate((["№", "дүгнэлт"], ["no.", "claim"]))]
    return P(f"{giv[0]} Зургийн тэмдэглэгээнээс заавал мөрдөн гарах бүх дүгнэлтийн дугаарыг бичээрэй. Зөвхөн харагдаж байгаагаар нь бүү дүгнээрэй.{T[0]}", f"{giv[1]} Write the numbers of all the claims that must follow from the marks. Do not judge by looks alone.{T[1]}",
             L(good), [w(L(b), "wrong-idea", *f) for b, f in zip(bad, fb)], why, ("Дүгнэлт бүрийг ямар тэмдэг эсвэл ямар дүрэм баталж байна вэ?", "For each claim, what mark or what rule supports it?"), None, fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("Юуг эхлээд олохоо төлөвлөөд, хариугаа нөхцөлтэй нь тулгаж шалгаарай.", "Plan what to find first, and check your answer against the conditions."),
         ("Хэд хэдэн хамаарал, тэгшитгэл, бодит нөхцөлийг нэг бодлогод хослуулах.", "Combine several relations, an equation and a real situation in one problem."),
         ("Үл мэдэгдэгчийг тэмдэглэж, хамаарлыг тэгшитгэлээр бичээд, асуусан хэмжээг олно.", "Name the unknown, write the relation as an equation, then find what is asked."))


@H.kind("figure", 2, [(17,), (23,), (31,)])
def _(c):
    boc, aob = 90 - c, 2 * c
    v = boc - c
    fig = star({"B": 180 - aob, "C": 180 - aob - boc, "D": 90 - aob}, lines=[("A", "E", 180)], angs=[("B", "D", None, {"right": True, "color": "blue"}), ("C", "D", f"{c}°")])
    return P(f"Зурагт $AOE$ шулуун, $\\angle BOD = 90^\\circ$, $OC$ нь $\\angle BOE$ өнцгийн биссектрис. $\\angle COD = {c}^\\circ$ бол $\\angle DOE$ хэдэн градус вэ?", f"In the figure $AOE$ is a straight line, $\\angle BOD = 90^\\circ$, and $OC$ bisects $\\angle BOE$. $\\angle COD = {c}^\\circ$. How many degrees is $\\angle DOE$?",
             n(v), [w(boc, "stopped-early", "Энэ нь $\\angle BOC$ ба $\\angle COE$ өнцгийн хэмжээ.", "That is the size of $\\angle BOC$ and of $\\angle COE$."), w(c, "wrong-relation", "$OD$ нь $\\angle COE$ өнцгийн биссектрис биш.", "$OD$ does not bisect $\\angle COE$."), w(aob, "wrong-relation", "Энэ нь $\\angle AOB$ өнцгийн хэмжээ.", "That is the size of $\\angle AOB$.")],
             (f"$\\angle BOC = 90^\\circ - {c}^\\circ = {boc}^\\circ$. $OC$ биссектрис тул $\\angle COE = {boc}^\\circ$. $\\angle DOE = {boc}^\\circ - {c}^\\circ = {v}^\\circ$.", f"$\\angle BOC = 90^\\circ - {c}^\\circ = {boc}^\\circ$. $OC$ is a bisector, so $\\angle COE = {boc}^\\circ$. $\\angle DOE = {boc}^\\circ - {c}^\\circ = {v}^\\circ$."),
             ("$\\angle BOC$ өнцгийг олоод, биссектрисийг ашиглаарай.", "Find $\\angle BOC$ and then use the bisector."), [f"Eq((90 - {c}) - {c}, {v})"], fig=fig)


@H.kind("modelling", 2, [(18, 1, 8), (12, 2, 11), (20, 3, 17)])
def _(m, a, b):
    st = Q(360, m)
    k = b - a
    over = k * st > 180
    v = 360 - k * st if over else k * st
    pts, objs = {"o": (0, 0)}, [circle("o", 4)]
    for i in range(1, m + 1):
        pts[f"c{i}"] = pol(4, 90 - (i - 1) * float(st))
        objs.append(seg("o", f"c{i}"))
        if i <= 3:
            pts[f"n{i}"] = pol(4.6, 90 - (i - 1) * float(st))
            objs.append(note(f"n{i}", i))
    wr = [w(k * st, "wrong-idea", "Энэ нь $180^\\circ$-аас их. Нөгөө талаар нь хэмжээрэй.", "That is more than $180^\\circ$. Measure the other way round.") if over else w((k + 1) * st, "miscount", "Бүхээгийг биш, хоорондох завсрыг тоолно.", "Count the gaps, not the cabins."),
          w(v - st, "miscount", "Нэг завсрыг орхижээ.", "One gap is left out."), w(st, "stopped-early", "Энэ нь зэргэлдээ хоёр бүхээгийн хоорондох өнцөг.", "That is the angle between two neighbouring cabins.")]
    return P(f"Паркийн аварга эргэх дугуй ${m}$ бүхээгтэй. Бүхээгүүд төвөөс ижил зайд, хоорондоо жигд байрлах бөгөөд зурагт үзүүлснээр дарааллаар нь дугаарласан. Төвөөс ${a}$ ба ${b}$ дугаартай бүхээг рүү татсан хоёр цацрагийн хоорондох өнцөг хэдэн градус вэ? Өнцгийг $180^\\circ$-аас ихгүйгээр хэмжээрэй.", f"A Ferris wheel in a park has ${m}$ cabins. They are equally spaced around the centre and numbered in order, as the figure shows. How many degrees is the angle between the rays from the centre to cabins ${a}$ and ${b}$? Measure the angle up to $180^\\circ$.",
             n(v), wr,
             (f"Зэргэлдээ хоёр бүхээгийн хоорондох өнцөг $360^\\circ \\div {m} = {num(st)}^\\circ$. Хооронд нь ${k}$ завсар бий: ${k} \\cdot {num(st)}^\\circ = {num(k*st)}^\\circ$." + (f" Энэ нь $180^\\circ$-аас их тул $360^\\circ - {num(k*st)}^\\circ = {num(v)}^\\circ$." if over else ""), f"The angle between two neighbours is $360^\\circ \\div {m} = {num(st)}^\\circ$. There are ${k}$ gaps: ${k} \\cdot {num(st)}^\\circ = {num(k*st)}^\\circ$." + (f" That is more than $180^\\circ$, so $360^\\circ - {num(k*st)}^\\circ = {num(v)}^\\circ$." if over else "")),
             ("Зэргэлдээ хоёр бүхээгийн хоорондох өнцгийг эхлээд олоорой.", "Find the angle between two neighbouring cabins first."), [f"Eq(Min(({b}-{a})*Rational(360, {m}), 360 - ({b}-{a})*Rational(360, {m})), {S(v)})"], fig=geo_fig(pts, objs, height=190))


@H.kind("modelling", 2, [(120, 300, 70, 50), (40, 360, 90, 70), (210, 480, 85, 50)])
def _(a, b, u, z):
    t = Q(b - a, u + z)
    half = Q(b - a, 2)
    v = abs(u * t - half)
    return P(f"Шулуун замын ${a}$ км дээр $A$ суурин, ${b}$ км дээр $B$ суурин байна. $A$ сууринаас ${u}$ км/ц, $B$ сууринаас ${z}$ км/ц хурдтай хоёр машин зэрэг гарч, бие бие рүүгээ явжээ. Тэд $AB$ замын дундаж цэгээс хэдэн км зайд уулзах вэ?", f"On a straight road town $A$ is at kilometre ${a}$ and town $B$ at kilometre ${b}$. Two cars leave at the same time and drive towards each other, one from $A$ at ${u}$ km/h and one from $B$ at ${z}$ km/h. How many km from the midpoint of the road $AB$ do they meet?",
             n(v), [w(a + u * t, "stopped-early", "Энэ нь уулзах газрын километрийн тэмдэг.", "That is the kilometre mark where they meet."), w(u * t, "stopped-early", "Энэ нь $A$ сууринаас уулзах газар хүртэлх зай.", "That is the distance from $A$ to the meeting point."), w(2 * v, "arith", "Энэ нь хоёр машины явсан замын ялгавар. Дундаж цэг хүртэлх зай нь түүний хагас.", "That is how much farther one car went than the other. The distance to the midpoint is half of it.")],
             (f"$AB = {b-a}$ км. Уулзах хүртэл ${b-a} \\div ({u} + {z}) = {num(t)}$ цаг өнгөрнө. Уулзах газар $A$ сууринаас ${u} \\cdot {num(t)} = {num(u*t)}$ км, дундаж цэг ${num(half)}$ км зайд байна. ${num(u*t)} - {num(half)} = {num(v)}$ км.", f"$AB = {b-a}$ km. They meet after ${b-a} \\div ({u} + {z}) = {num(t)}$ hours. The meeting point is ${u} \\cdot {num(t)} = {num(u*t)}$ km from $A$, and the midpoint is ${num(half)}$ km from $A$. ${num(u*t)} - {num(half)} = {num(v)}$ km."),
             ("Уулзах хүртэл хэдэн цаг өнгөрөх вэ?", "How many hours pass before they meet?"), [f"Eq(Abs({a} + {u}*Rational({b}-{a}, {u}+{z}) - Rational({a}+{b}, 2)), {S(v)})"])


@H.kind("figure", 3, [(5, 50, 10), (8, 0, 10), (3, 40, 8)])
def _(b, c, r):
    if c:
        o = b - r  # the other root
        a1, a2 = r * r, o * o
        assert a1 == b * r + c and a2 == b * o + c and 0 < a1 < 180 and 0 < a2 < 180
        ans = two(o, r)
        why = (f"Босоо өнцгүүд тэнцүү: $x^2 = {b}x + {c}$, $(x - {r})(x + {-o}) = 0$, $x = {r}$ эсвэл $x = {o}$. Өнцөг нь ${a1}^\\circ$ эсвэл ${a2}^\\circ$ болох тул хоёулаа боломжтой.", f"Vertical angles are equal: $x^2 = {b}x + {c}$, $(x - {r})(x + {-o}) = 0$, $x = {r}$ or $x = {o}$. The angle is ${a1}^\\circ$ or ${a2}^\\circ$, so both are possible.")
        wr = [w(n(r), "one-of-two", f"$x = {o}$ үед өнцөг ${a2}^\\circ$ буюу эерэг байна. $x$ өөрөө сөрөг байж болно.", f"For $x = {o}$ the angle is ${a2}^\\circ$, which is positive. $x$ itself may be negative."), w(two(a1, a2), "stopped-early", "Эдгээр нь өнцгийн хэмжээ. $x$-ийн утгыг асуусан.", "Those are the sizes of the angle. The question asks for $x$."), w(two(-r, -o), "arith", "Язгууруудын тэмдгийг сольжээ.", "The signs of the roots are swapped.")]
        ck = [f"Eq(({t})**2, {b}*({t}) + {c})" for t in (r, o)] + [f"Eq(solveset(x**2 - {b}*x - {c}, x), FiniteSet({r}, {o}))"]
        fig = cross(75, {1: "(x²)°", 3: f"({b}x+{c})°"}, height=190)
    else:
        o = -(b + r)
        assert r * r + b * r == 180
        ans = n(r)
        why = (f"Хамар өнцгүүд: $x^2 + {b}x = 180$, $(x - {r})(x + {-o}) = 0$. $x = {o}$ үед $x^2 = {o*o}$ нь $180$-аас их тул тохирохгүй. Иймд $x = {r}$.", f"The linear pair gives $x^2 + {b}x = 180$, $(x - {r})(x + {-o}) = 0$. For $x = {o}$ we get $x^2 = {o*o}$, more than $180$, so it does not fit. So $x = {r}$.")
        wr = [w(two(o, r), "wrong-idea", f"$x = {o}$ үед нэг өнцөг ${o*o}^\\circ$, нөгөө нь сөрөг болно.", f"For $x = {o}$ one angle would be ${o*o}^\\circ$ and the other negative."), w(n(b), "wrong-relation", "Эдгээр өнцөг тэнцүү биш, нийлээд $180^\\circ$ болно.", "These angles are not equal. They make $180^\\circ$ together."), w(n(r * r), "stopped-early", "Энэ нь нэг өнцгийн хэмжээ. $x$-ийн утгыг асуусан.", "That is the size of one angle. The question asks for $x$.")]
        ck = [f"Eq(solveset(x**2 + {b}*x - 180, x), FiniteSet({r}, {o}))", f"Gt(({o})**2, 180)"]
        fig = cross(75, {1: "(x²)°", 2: f"({b}x)°"}, height=190)
    return P("Зурагт хоёр шулуун огтлолцжээ. Зураг масштабгүй. $x$-ийн боломжит бүх утгыг олоорой.", "The figure shows two crossing lines. It is not to scale. Find all possible values of $x$.",
             ans, wr, why, ("Тэгшитгэлийг бодсоны дараа $x$-ийн утга бүрийг орлуулж, өнцөг бүр $0^\\circ$ ба $180^\\circ$-ын хооронд байгааг шалгаарай.", "After solving, put each value of $x$ back and check that every angle is between $0^\\circ$ and $180^\\circ$."), ck, fig=fig)


@H.kind("figure", 3, [((-7, -4, -2, 3, 8), 2200), ((-8, -6, 1, 2, 5), 2100), ((-5, -1, 3, 4, 8), 1800)])
def _(h, v):
    tot = lambda p: sum(abs(Q(p) - t) for t in h) * 100
    med, mr = h[2], Q(h[0] + h[4], 2)
    assert list(h) == sorted(h) and tot(med) == v and all(tot(Q(k, 4)) > v for k in range(-32, 33) if Q(k, 4) != med)
    ends = [abs(t - med) for t in h]
    return P("Шулуун гудамжны дагуух таван айлыг тоон шулуун дээр $A$, $B$, $C$, $D$, $E$ цэгээр тэмдэглэв. Нэгж хэрчим $100$ м. Таван айлаас автобусны буудал хүртэлх зайн нийлбэр хамгийн бага байхаар буудлыг гудамжинд байрлуулжээ. Тэр нийлбэр хэдэн метр вэ?", "Five homes along a straight street are marked on the number line as $A$, $B$, $C$, $D$ and $E$. One unit is $100$ m. A bus stop is placed on the street so that the sum of the distances from the five homes to it is as small as possible. How many metres is that sum?",
             n(v), [w(tot(mr), "wrong-idea", f"Буудлыг хамгийн захын хоёр айлын яг дунд, ${num(mr)}$ дээр тавьжээ. Нийлбэрийг улам багасгаж болно.", f"This puts the stop halfway between the two outer homes, at ${num(mr)}$. The sum can be made smaller."), w(tot(h[1]), "wrong-idea", "Буудлыг $B$ дээр тавьжээ. Түүнийг зүүн, баруун тийш хөдөлгөж үзээрэй.", "This puts the stop at $B$. Try moving it left and right."), w((h[4] - h[0]) * 100, "part-for-whole", "Энэ нь зөвхөн $A$ ба $E$ айлаас буудал хүртэлх зайн нийлбэр.", "That is the sum for $A$ and $E$ only.")],
             (f"$A$, $E$ хоёрын зайн нийлбэр буудал тэдний хооронд байхад хамгийн бага. $B$, $D$ хоёр ч мөн адил. $C$ айлын зай буудал $C$ дээр байхад $0$ болно. Иймд буудал $C$ дээр байна: ${ends[0]} + {ends[1]} + {ends[2]} + {ends[3]} + {ends[4]} = {sum(ends)}$ нэгж буюу ${v}$ м.", f"The distances from $A$ and $E$ have the smallest sum when the stop is between them, and the same holds for $B$ and $D$. The distance from $C$ is $0$ when the stop is at $C$. So the stop is at $C$: ${ends[0]} + {ends[1]} + {ends[2]} + {ends[3]} + {ends[4]} = {sum(ends)}$ units, which is ${v}$ m."),
             ("Эхлээд зөвхөн $A$ ба $E$ айлыг авч үзээрэй. Буудал хаана байхад тэдний зайн нийлбэр хамгийн бага вэ?", "Look at homes $A$ and $E$ alone first. Where must the stop be for the sum of their distances to be smallest?"),
             ["Eq(100*(%s), %d)" % (" + ".join(f"Abs({med} - ({t}))" for t in h), v), *["Lt(%d, 100*(%s))" % (v, " + ".join(f"Abs({q} - ({t}))" for t in h)) for q in (h[1], h[3])]], fig=axis(list(zip("ABCDE", h))))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг зурж, бүх тохиолдлыг цэгцтэй шалгаарай.", "Draw a sketch and go through all the cases in order."),
         ("Цэг, өнцөг, хавтгайн мэдлэгээ шинэ нөхцөлд хэрэглэх.", "Use what you know about points, angles and planes in a new situation."),
         ("Юу өөрчлөгдөж, юу хэвээр үлдэхийг олоорой.", "Find what changes and what stays the same."))


@Z.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    V, fig, sh, v, why, wr = [
        (dict(A=(0, 0, 0), B=(4, 0, 0), C=(2, 3, 0), S=(2, 1, 5)), geo_fig({"A": (0, 0), "B": (5.4, 0), "C": (3.4, 1.6), "S": (2.3, 5)}, [seg("A", "B"), seg("A", "S"), seg("B", "S"), seg("A", "C", dashed=True), seg("B", "C", dashed=True), seg("S", "C", dashed=True)], show="ABCS", height=170), ("гурвалжин пирамид", "triangular pyramid"), 4,
         ("$4$ оройгоос гурвыг авах $4$ арга бий. Дөрвөн орой нэг хавтгайд оршихгүй тул эдгээр нь бүгд өөр хавтгай өгнө.", "There are $4$ ways to take three of the $4$ vertices. The four vertices are not in one plane, so each way gives a different plane."),
         [w(3, "miscount", "Нэг хавтгайг мартжээ. Суурийн хавтгайг бас тоолоорой.", "One plane was forgotten. Count the plane of the base too."), w(6, "wrong-idea", "Энэ нь ирмэгийн тоо. Хавтгайд гурван цэг хэрэгтэй.", "That is the number of edges. A plane needs three points."), w(1, "wrong-idea", "Дөрвөн орой бүгд нэг хавтгайд оршихгүй.", "The four vertices do not all lie in one plane.")]),
        (dict(A=(0, 0, 0), B=(2, 0, 0), C=(2, 2, 0), D=(0, 2, 0), S=(1, 1, 3)), pyramid_fig(4, 5, 5, letters="ABCDS"), ("квадрат суурьтай пирамид", "pyramid with a square base"), 7,
         ("$5$ оройгоос гурвыг авах $10$ арга бий. Суурийн дөрвөн оройгоос авсан $4$ гурвал бүгд нэг хавтгай өгнө: $10 - 4 + 1 = 7$.", "There are $10$ ways to take three of the $5$ vertices. The $4$ triples taken from the base all give one plane: $10 - 4 + 1 = 7$."),
         [w(5, "miscount", "Зөвхөн талсуудыг тоолжээ. $S$ ба суурийн диагоналыг дайрсан хавтгай бас бий.", "Only the faces were counted. There are also planes through $S$ and a diagonal of the base."), w(10, "miscount", "Суурийн дөрвөн орой нэг хавтгайд оршино. Түүнийг хэд хэдэн удаа тоолжээ.", "The four vertices of the base are in one plane, which was counted several times."), w(6, "miscount", "Нэг хавтгайг орхижээ. Суурь болон хоёр диагоналыг шалгаарай.", "One plane is missing. Check the base and both diagonals.")]),
        (dict(A=(0, 0, 0), B=(4, 0, 0), C=(1, 3, 0), D=(0, 0, 5), E=(4, 0, 5), F=(1, 3, 5)), prism_fig([(0, 0), (5, 0), (2.6, 4.2)], 6, letters="ABCDEF", height=190), ("гурвалжин суурьтай шулуун призм", "right prism with a triangular base"), 11,
         ("$6$ оройгоос гурвыг авах $20$ арга бий. Тэгш өнцөгт гурван талсын тус бүрийн $4$ гурвал нэг хавтгай өгнө: $20 - 3 \\cdot 4 + 3 = 11$.", "There are $20$ ways to take three of the $6$ vertices. In each of the three rectangular faces the $4$ triples give one plane: $20 - 3 \\cdot 4 + 3 = 11$."),
         [w(5, "miscount", "Зөвхөн талсуудыг тоолжээ. Талс биш хавтгайнууд бас бий.", "Only the faces were counted. There are planes that are not faces too."), w(20, "miscount", "Тэгш өнцөгт талс бүрийн хавтгайг дөрвөн удаа тоолжээ.", "The plane of each rectangular face was counted four times."), w(8, "miscount", "Тэгш өнцөгт гурван талсын хавтгайг мартжээ.", "The planes of the three rectangular faces were forgotten.")])][i]
    planes = set()
    for t in combinations(V, 3):
        a, b, c = (V[k] for k in t)
        g, z = [b[j] - a[j] for j in range(3)], [c[j] - a[j] for j in range(3)]
        N = (g[1] * z[2] - g[2] * z[1], g[2] * z[0] - g[0] * z[2], g[0] * z[1] - g[1] * z[0])
        planes.add(frozenset(k for k, p in V.items() if sum(N[j] * (p[j] - a[j]) for j in range(3)) == 0))
    quad = sum(len(p) == 4 for p in planes)
    assert len(planes) == v
    return P(f"Зурагт {sh[0]} байна. Түүний дор хаяж гурван оройг дайрсан хэдэн өөр хавтгай байгаа вэ?", f"The figure shows a {sh[1]}. How many different planes pass through at least three of its vertices?",
             n(v), wr, why, ("Гурван орой бүр нэг хавтгай өгнө. Аль гурвалууд ижил хавтгай өгөх вэ?", "Every three vertices give a plane. Which triples give the same plane?"), [f"Eq(binomial({len(V)}, 3) - {quad}*4 + {quad}, {v})"], fig=fig)


@Z.kind("reverse", 3, [(10, 8), (8, 9), (24, 5)])
def _(d, v):
    assert d * v * (v + 1) == 720
    s = 360 // d
    return P(f"$O$ цэгээс хэд хэдэн цацраг гаргажээ. Зэргэлдээ цацрагуудын хоорондох өнцөг тойргийн дагуу дараалан ${d}^\\circ$, ${2*d}^\\circ$, ${3*d}^\\circ$, $\\ldots$ гэж өсөөд, нийлээд яг бүтэн эргэлт болжээ. Нийт хэдэн цацраг байгаа вэ?", f"Several rays start at $O$. Going round, the angles between neighbouring rays are ${d}^\\circ$, ${2*d}^\\circ$, ${3*d}^\\circ$, $\\ldots$, and together they fill exactly one full turn. How many rays are there?",
             n(v), [w(v + 1, "miscount", "Сүүлийн өнцөг эхний цацраг дээр буцаж ирнэ. Цацраг ба өнцгийн тоо тэнцүү.", "The last angle comes back to the first ray. There are as many rays as angles."), w(s, "wrong-idea", "Өнцгүүд тэнцүү биш, дараагийнх нь бүр том болно.", "The angles are not equal. Each one is larger than the one before."), w(d * v, "stopped-early", "Энэ нь хамгийн том өнцгийн хэмжээ.", "That is the size of the largest angle.")],
             (f"Өнцгийн тоог $n$ гэвэл ${d}(1 + 2 + \\ldots + n) = 360$, $1 + 2 + \\ldots + n = {s}$. $n = {v}$ үед ${v} \\cdot {v+1} \\div 2 = {s}$. Бүтэн тойрсон тул цацраг ч ${v}$ байна.", f"Let there be $n$ angles. Then ${d}(1 + 2 + \\ldots + n) = 360$ and $1 + 2 + \\ldots + n = {s}$. For $n = {v}$, ${v} \\cdot {v+1} \\div 2 = {s}$. They go all the way round, so there are ${v}$ rays too."),
             ("Өнцөг бүр эхний өнцгөөс хэд дахин их вэ? Нийлбэрийг эхний өнцгөөр илэрхийлж үзээрэй.", "How many times as large as the first angle is each of the others? Write the sum in terms of the first angle."), [f"Eq(Sum({d}*k, (k, 1, {v})).doit(), 360)"])


@Z.kind("figure", 3, [(120, 50), (100, 38), (140, 58)])
def _(T, k):
    h = Q(T, 2)
    v = 2 * k - h
    m, nn = v / 2, v + (T - v) / Q(2)
    assert m + (nn - m) / 2 == k and 0 < v < k
    fig = star({"A": 0, "M": m, "B": v, "K": k, "N": nn, "C": T}, r=5, height=220)
    return P(f"Зурагт $OB$ цацраг $\\angle AOC$ дотор оршино, $\\angle AOC = {T}^\\circ$. $OM$ нь $\\angle AOB$ өнцгийн, $ON$ нь $\\angle BOC$ өнцгийн, $OK$ нь $\\angle MON$ өнцгийн биссектрис. $\\angle AOK = {k}^\\circ$ бол $\\angle AOB$ хэдэн градус вэ?", f"In the figure the ray $OB$ lies inside $\\angle AOC$, and $\\angle AOC = {T}^\\circ$. $OM$ bisects $\\angle AOB$, $ON$ bisects $\\angle BOC$, and $OK$ bisects $\\angle MON$. $\\angle AOK = {k}^\\circ$. How many degrees is $\\angle AOB$?",
             n(v), [w(m, "part-for-whole", "Энэ нь $\\angle AOM$, $\\angle AOB$ өнцгийн хагас.", "That is $\\angle AOM$, half of $\\angle AOB$."), w(h, "stopped-early", "Энэ нь $\\angle MON$.", "That is $\\angle MON$."), w(T - v, "wrong-relation", "Энэ нь $\\angle BOC$.", "That is $\\angle BOC$.")],
             (f"$\\angle MON = \\frac{{1}}{{2}}\\angle AOB + \\frac{{1}}{{2}}\\angle BOC = \\frac{{1}}{{2}}\\angle AOC = {num(h)}^\\circ$ тул $\\angle MOK = {num(h/2)}^\\circ$. $\\angle AOM = {k}^\\circ - {num(h/2)}^\\circ = {num(m)}^\\circ$, $\\angle AOB = 2 \\cdot {num(m)}^\\circ = {num(v)}^\\circ$.", f"$\\angle MON = \\frac{{1}}{{2}}\\angle AOB + \\frac{{1}}{{2}}\\angle BOC = \\frac{{1}}{{2}}\\angle AOC = {num(h)}^\\circ$, so $\\angle MOK = {num(h/2)}^\\circ$. $\\angle AOM = {k}^\\circ - {num(h/2)}^\\circ = {num(m)}^\\circ$ and $\\angle AOB = 2 \\cdot {num(m)}^\\circ = {num(v)}^\\circ$."),
             ("$\\angle MON$ өнцгийн хэмжээ $OB$ цацрагийн байрлалаас хамаарах уу?", "Does the size of $\\angle MON$ depend on where $OB$ is?"), [f"Eq(solve(x/2 + Rational({T}, 4) - {k}, x)[0], {S(v)})"], fig=fig)


@Z.kind("multi-step", 3, [(3, 5, 9, 7), (2, 6, 5, 9), (4, 7, 12, 1)])
def _(a, b, c, d):
    acs = {abs(a * s + b * t) for s, t, u in product((1, -1), repeat=3) if abs(a * s + b * t + c * u) == d}
    assert len(acs) == 1
    v = acs.pop()
    e, f = abs(a - b), a + b
    alt = e if v == f else f
    one = lambda k: (f"$AD$ нь ${k} + {c} = {k+c}$ эсвэл $|{k} - {c}| = {abs(k-c)}$", f"$AD$ is ${k} + {c} = {k+c}$ or $|{k} - {c}| = {abs(k-c)}$")
    return P(f"$A$, $B$, $C$, $D$ цэг нэг шулуун дээр оршино, гэхдээ дараалал нь мэдэгдэхгүй. $AB = {a}$, $BC = {b}$, $CD = {c}$, $AD = {d}$ бол $AC$ хэд вэ?", f"The points $A$, $B$, $C$ and $D$ lie on one line, but their order is not known. $AB = {a}$, $BC = {b}$, $CD = {c}$ and $AD = {d}$. Find $AC$.",
             n(v), [w(alt, "wrong-idea", f"$AC$ ийм байвал $AD = {d}$ гарахгүй. Нөгөө байрлалыг шалгаарай.", f"With this $AC$ the length $AD = {d}$ is impossible. Test the other position."), w(c + d, "wrong-relation", f"$AC$ нь $AB = {a}$ ба $BC = {b}$ хоёрт бас тохирох ёстой.", f"$AC$ must also fit $AB = {a}$ and $BC = {b}$."), w(Q(a + b + c + d, 2), "wrong-relation", "Энэ нь дөрвөн уртын нийлбэрийн хагас, $AC$ биш.", "That is half the sum of the four lengths, not $AC$.")],
             (f"$AC$ нь ${max(a,b)} - {min(a,b)} = {e}$ эсвэл ${a} + {b} = {f}$. $AC = {e}$ бол {one(e)[0]}. $AC = {f}$ бол {one(f)[0]}. $AD = {d}$ нь зөвхөн $AC = {v}$ үед гарна.", f"$AC$ is ${max(a,b)} - {min(a,b)} = {e}$ or ${a} + {b} = {f}$. If $AC = {e}$, then {one(e)[1]}. If $AC = {f}$, then {one(f)[1]}. $AD = {d}$ happens only when $AC = {v}$."),
             ("$AB$ ба $BC$ уртаас $AC$ хоёр утгатай байж болно. Утга бүрт $AD$ хэд байж болохыг шалгаарай.", "From $AB$ and $BC$ there are two possible values of $AC$. For each one, see what $AD$ can be."), [f"Or(Eq({v} + {c}, {d}), Eq(Abs({v} - {c}), {d}))", f"And(Ne({alt} + {c}, {d}), Ne(Abs({alt} - {c}), {d}))"])


@Z.kind("modelling", 3, [(0,), (1,), (2,)])
def _(i):
    h, total, part, mn, en, tm, te = [
        (3, 180, 90, "$3{:}00$ цагт цагийн ба минутын зүү тэгш өнцөг үүсгэнэ. Үүнээс хойш хамгийн түрүүнд хэдэн минутын дараа тэд дахин тэгш өнцөг үүсгэх вэ?", "At $3{:}00$ the hour hand and the minute hand make a right angle. How many minutes later do they first make a right angle again?", "Минутын зүү эхлээд $90^\\circ$ хоцорч байснаа $90^\\circ$ түрүүлэх ёстой", "The minute hand is first $90^\\circ$ behind and has to get $90^\\circ$ ahead"),
        (4, 120, 60, "$4{:}00$ цагаас хойш хамгийн түрүүнд хэдэн минутын дараа цагийн ба минутын зүү давхцах вэ?", "How many minutes after $4{:}00$ do the hour hand and the minute hand first point in the same direction?", "Минутын зүү $120^\\circ$ хоцорч байснаа гүйцэх ёстой", "The minute hand has to make up the $120^\\circ$ it is behind"),
        (2, 240, 180, "$2{:}00$ цагаас хойш хамгийн түрүүнд хэдэн минутын дараа цагийн ба минутын зүү дэлгэсэн өнцөг үүсгэх вэ?", "How many minutes after $2{:}00$ do the hour hand and the minute hand first make a straight angle?", "Минутын зүү $60^\\circ$ хоцорч байснаа $180^\\circ$ түрүүлэх ёстой", "The minute hand has to make up the $60^\\circ$ it is behind and get $180^\\circ$ ahead")][i]
    v = Q(total) / Q(11, 2)
    fr = lambda q: f"${rat(q)}$"
    return P(f"{mn} Хариуг энгийн бутархайгаар бичээрэй.", f"{en} Write the answer as a fraction.",
             fr(v), [w(fr(Q(total, 6)), "wrong-idea", "Цагийн зүү ч бас хөдөлнө. Түүнийг хөдөлгөөнгүй гэж үзжээ.", "The hour hand moves too. It was treated as if it stood still."), w(fr(Q(total) / Q(13, 2)), "arith", "Хоёр зүү нэг чиглэлд эргэнэ. Хурдуудыг нэмэхгүй, хасна.", "Both hands turn the same way. Subtract their speeds, do not add them."), w(fr(Q(part) / Q(11, 2)), "wrong-relation", "Минутын зүү цагийн зүүнээс хэдэн градус илүү эргэх ёстойг дахин бодоорой.", "Work out again how many degrees more than the hour hand the minute hand has to turn.")],
             (f"Нэг минутад минутын зүү $6^\\circ$, цагийн зүү $0.5^\\circ$ эргэнэ. Иймд минутын зүү минут тутам $5.5^\\circ$ илүү эргэнэ. {tm}: ${total} \\div 5.5 = {rat(v)}$ минут.", f"In a minute the minute hand turns $6^\\circ$ and the hour hand $0.5^\\circ$, so the minute hand gains $5.5^\\circ$ every minute. {te}: ${total} \\div 5.5 = {rat(v)}$ minutes."),
             ("Минут бүрт минутын зүү цагийн зүүнээс хэдэн градус илүү эргэх вэ?", "How many degrees more than the hour hand does the minute hand turn in one minute?"), [f"Eq(solve(6*x - (30*{h} + x/2) - ({total} - 30*{h}), x)[0], {S(v)})"])


PARTS = [A, B, C, D, E, Fp, G, H, Z]
