# -*- coding: utf-8 -*-
"""Geometry · Relationships in triangles.

Skill: use the perpendicular bisectors, angle bisectors, medians, altitudes
and midsegments of a triangle, the four centres they make, the radii of the
incircle and the circumcircle, and the order of sides and angles.
What goes wrong: the four segments from a vertex mixed up, equal distance from
the corners taken for equal distance from the sides, the centroid halving a
median, the whole perimeter in A = rs, c/2 used without a right angle, the
largest angle paired with a side next to it, the third side allowed to reach
the sum.
Can do it: draws the missing segment or centre into a figure and chains two or
three of these facts to a length, an angle, an area or a range.
"""
import math

from bank_kit import WHY, F, P, Part, Q, W, ang, circle, geo_fig, note, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "relationships-in-triangles", "geo-rl"
TITLE = ("Гурвалжин доторх хамаарлууд", "Relationships in Triangles")
BLURB = ("Перпендикуляр биссектрис, өнцгийн биссектрис, медиан, өндөр, дундаж шугам, багтсан ба багтаасан тойргийн радиус, нэг гурвалжин доторх тэнцэтгэл биш.",
         "Perpendicular bisectors, angle bisectors, medians, altitudes, midsegments, the radii of the incircle and circumcircle, and inequalities inside one triangle.")
MASTERY = {
    "skill": ("Гурвалжны биссектрис, медиан, өндөр, дундаж шугам, тэдгээрийн огтлолцлын цэгийн чанарыг ашиглаж урт, өнцөг, талбай, боломжит мужийг олно.",
              "Use the bisectors, medians, altitudes and midsegments of a triangle, and the points where they meet, to find lengths, angles, areas and ranges."),
    "mistakes": [
        ("Медиан, өндөр, биссектрис гурвыг хооронд нь андуурах.", "Mixing up the median, the altitude and the angle bisector."),
        ("Оройгоос тэнцүү зайтай төвийг талаас тэнцүү зайтай төвтэй андуурах.", "Taking the centre equally far from the corners for the one equally far from the sides."),
        ("Хүндийн төв медианыг хагасална гэж бодох.", "Thinking the centroid cuts a median in half."),
        ("$A = rs$ томьёонд бүтэн периметрийг орлуулах.", "Putting the whole perimeter into $A = rs$."),
        ("Хамгийн том өнцгийг залгаа талтай нь холбох.", "Pairing the largest angle with a side next to it."),
        ("Гурав дахь талыг нийлбэр эсвэл ялгавартай тэнцүү байж болно гэж үзэх.", "Letting the third side equal the sum or the difference."),
    ],
    "canDo": ("Зурагт дутуу байгаа хэрчим эсвэл төвийг нэмж зураад, хоёр гурван чанарыг дараалуулан хэрэглэж хариуг олно.",
              "Add the missing segment or centre to a figure and chain two or three of these facts to the answer."),
}
WHY.update({
    "half-missed": ("Талбайн томьёоны $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ of the area formula was forgotten."),
})
NO = ("Тодорхойлох боломжгүй", "Cannot be determined")


# ---------------------------------------------------------------- helpers
def n(v):
    return f"${rat(v)}$"


def d(v):
    """An exact decimal for a length on a figure or in a story."""
    v = Q(str(v))
    s = f"{float(v):.4f}".rstrip("0").rstrip(".")
    assert Q(s) == v, v
    return s


def nd(v):
    return f"${d(v)}$"


def deg(v):
    return f"{v}°"


def rad(t):
    return math.radians(float(t))


def sss(a, b, c):
    """The triangle with BC = a, CA = b, AB = c: B at the origin, C at (a, 0), A above."""
    a, b, c = map(float, (a, b, c))
    assert a < b + c and b < a + c and c < a + b
    x = (a * a + c * c - b * b) / (2 * a)
    return {"A": (x, math.sqrt(c * c - x * x)), "B": (0.0, 0.0), "C": (a, 0.0)}


def by_angles(B, C, a=10):
    A_ = 180 - B - C
    assert A_ > 0
    c = a * math.sin(rad(C)) / math.sin(rad(A_))
    return {"A": (c * math.cos(rad(B)), c * math.sin(rad(B))), "B": (0.0, 0.0), "C": (float(a), 0.0)}


def along(p, q, t):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def mid(p, q):
    return along(p, q, 0.5)


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def foot(p, a, b):
    return along(a, b, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / dist(a, b) ** 2)


def meet(p, q, r, s):
    """Where the lines pq and rs cross."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p, q, r, s
    k = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return ((a * (x3 - x4) - (x1 - x2) * b) / k, (a * (y3 - y4) - (y1 - y2) * b) / k)


def incentre(T):
    a, b, c = dist(T["B"], T["C"]), dist(T["A"], T["C"]), dist(T["A"], T["B"])
    return tuple((a * T["A"][i] + b * T["B"][i] + c * T["C"][i]) / (a + b + c) for i in (0, 1))


def centroid(T):
    return tuple((T["A"][i] + T["B"][i] + T["C"][i]) / 3 for i in (0, 1))


def circum(T):
    """BC (or AB) may lie any way: the two perpendicular bisectors are crossed."""
    turn = lambda p, q: (mid(p, q), (mid(p, q)[0] - (q[1] - p[1]), mid(p, q)[1] + (q[0] - p[0])))
    return meet(*turn(T["A"], T["B"]), *turn(T["B"], T["C"]))


def angle(at, p, q):
    v, w = (p[0] - at[0], p[1] - at[1]), (q[0] - at[0], q[1] - at[1])
    return math.degrees(math.acos(max(-1, min(1, (v[0] * w[0] + v[1] * w[1]) / math.hypot(*v) / math.hypot(*w)))))


def near(x, y):
    """The drawing satisfies what the statement says."""
    assert abs(float(x) - float(y)) < 1e-6, (x, y)


def fig(pts, objs, show=None, height=190, wide=10):
    """geo_fig with everything scaled to about ten units, so letters keep one distance from the drawing.
    Points whose name ends in _ carry no letter."""
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    for o in objs:
        if o["kind"] == "circle":
            (cx, cy), r, ry = pts[o["at"]], o["r"], o.get("ry", o["r"])
            xs += [cx - r, cx + r]
            ys += [cy - ry, cy + ry]
    k = wide / max(max(xs) - min(xs), 1.5 * (max(ys) - min(ys)))
    objs = [{**o, **{z: round(o[z] * k, 4) for z in ("r", "ry") if z in o}} if o["kind"] == "circle" else o for o in objs]
    return geo_fig({i: (x * k, y * k) for i, (x, y) in pts.items()}, objs, show=[i for i in pts if not i.endswith("_")] if show is None else show, height=height)


def tri(ab=None, bc=None, ca=None):
    return [seg("A", "B", ab), seg("B", "C", bc), seg("C", "A", ca)]


def right(at, a, b):
    return ang(at, a, b, right=True)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Перпендикуляр биссектрис ба багтаасан тойргийн төв", "Perpendicular bisectors and the circumcentre"),
         ("Перпендикуляр биссектрис дээрх цэгийг хэрчмийн хоёр төгсгөлтэй холбоод тэнцүү уртыг тэмдэглээрэй.", "Join a point of the perpendicular bisector to both ends of the segment and mark the equal lengths."),
         ("Хэрчмийн хоёр төгсгөлөөс, гурвалжны гурван оройгоос тэнцүү зайтай цэгийн чанарыг хэрэглэх.", "Use points equally far from the two ends of a segment or from the three corners of a triangle."),
         ("$P$ цэг $AB$-ийн перпендикуляр биссектрис дээр байвал $PA = PB$, $PA = PB$ бол $P$ цэг тэр шулуун дээр байна.", "If $P$ is on the perpendicular bisector of $AB$ then $PA = PB$, and if $PA = PB$ then $P$ is on that line."))


@A.kind("figure", 1, [(34, 10, 6), (46, 9, 6), (50, 17, 7)])
def _(p, a, h):
    b = p // 2 - a
    pts = {"A": (-h, 0), "B": (h, 0), "P": (0, math.sqrt(a * a - h * h)), "Q": (0, -math.sqrt(b * b - h * h)), "m_": (0, 0)}
    return P(f"$P$ ба $Q$ цэг $AB$ хэрчмийн перпендикуляр биссектрис дээр оршино. $PAQB$ дөрвөн өнцөгтийн периметр ${p}$, $PA = {a}$ бол $QB$-г олоорой.",
             f"The points $P$ and $Q$ lie on the perpendicular bisector of the segment $AB$. The quadrilateral $PAQB$ has perimeter ${p}$ and $PA = {a}$. Find $QB$.",
             n(b),
             [(n(p - a), "one-side-only", ("Зөвхөн нэг талыг хассан байна. $PB$ нь бас $PA$-тай тэнцүү.", "Only one side was taken away. $PB$ is equal to $PA$ too.")),
              (n(p - 2 * a), "not-halved", ("Энэ бол $QA + QB$. Хоёр тал тэнцүү тул хагасална.", "That is $QA + QB$. The two are equal, so halve it.")),
              (n(a), "all-equal", ("$P$ ба $Q$ нь $A$-аас өөр өөр зайд байж болно.", "$P$ and $Q$ may be at different distances from $A$.")),
              (n(p // 2), "between", ("Энэ бол $PA + QB$. $PA$-г хасах хэрэгтэй.", "That is $PA + QB$. $PA$ still has to be taken away."))],
             (f"$PA = PB$, $QA = QB$. Тиймээс $2(PA + QB) = {p}$, $PA + QB = {p // 2}$, $QB = {p // 2} - {a} = {b}$.",
              f"$PA = PB$ and $QA = QB$. So $2(PA + QB) = {p}$, $PA + QB = {p // 2}$ and $QB = {p // 2} - {a} = {b}$."),
             ("Аль талууд хоорондоо тэнцүү вэ?", "Which sides are equal to each other?"),
             [f"Eq(2*{a} + 2*{b}, {p})"],
             fig(pts, [seg("A", "m_", ticks=1), seg("m_", "B", ticks=1), seg("P", "Q", dashed=True), seg("P", "A", str(a)), seg("P", "B"), seg("Q", "A"), seg("Q", "B"), right("m_", "P", "B")], height=220))


@A.kind("figure", 1, [("per", 10, 6, 9), ("ac", 16, 9, 12), ("bc", 18, 13, 14)])
def _(ask, ac, bc, ab):
    x = (ab * ab + ac * ac - bc * bc) / (2 * ab)
    m, p = ab / 2, ac + bc
    assert 0 < m / x < 1  # the bisector meets AC, not BC
    T = {"A": (0.0, 0.0), "B": (float(ab), 0.0), "C": (x, math.sqrt(ac * ac - x * x))}
    T["D"] = along(T["A"], T["C"], m / x)
    near(dist(T["D"], T["A"]), dist(T["D"], T["B"]))
    T |= {"m_": (m, 0), "u_": (m, -1.2), "v_": (m, T["D"][1] + 1.6)}
    pre = ("$ABC$ гурвалжны $AB$ талын перпендикуляр биссектрис $AC$ талыг $D$ цэгт огтолно. ", "In triangle $ABC$ the perpendicular bisector of side $AB$ meets side $AC$ at $D$. ")
    if ask == "per":
        st = (pre[0] + f"$AC = {ac}$, $BC = {bc}$ бол $BCD$ гурвалжны периметрийг олоорой.", pre[1] + f"$AC = {ac}$ and $BC = {bc}$. Find the perimeter of triangle $BCD$.")
        ans, lab = p, (str(bc), None)
        w = [(n(ac), "one-side-only", ("Энэ бол зөвхөн $BD + DC$. $BC$ талыг нэмээрэй.", "That is only $BD + DC$. Add the side $BC$.")),
             (n(ac - bc), "subtracted", ("Периметрт бүх талыг нэмнэ.", "A perimeter adds all the sides.")),
             (n(2 * ac + bc), "counted-twice", ("$BD$, $DC$ нийлээд $AC$-тэй нэг л удаа тэнцэнэ.", "$BD$ and $DC$ together make $AC$ only once."))]
        why = (f"$D$ нь биссектрис дээр тул $BD = AD$. Тэгвэл $BD + DC = AD + DC = AC = {ac}$. Периметр нь ${ac} + {bc} = {p}$.",
               f"$D$ is on the bisector, so $BD = AD$. Then $BD + DC = AD + DC = AC = {ac}$. The perimeter is ${ac} + {bc} = {p}$.")
    else:
        known, kn, ans, un = (bc, "BC", ac, "AC") if ask == "ac" else (ac, "AC", bc, "BC")
        st = (pre[0] + f"$BCD$ гурвалжны периметр ${p}$, ${kn} = {known}$ бол ${un}$ талыг олоорой.", pre[1] + f"Triangle $BCD$ has perimeter ${p}$ and ${kn} = {known}$. Find side ${un}$.")
        lab = (str(bc), None) if ask == "ac" else (None, None)
        w = [(n(p + known), "added", ("Мэдэгдэж байгаа талыг периметрээс хасна, нэмэхгүй.", "The known side is taken from the perimeter, not added.")),
             (n(Q(ans, 2)), "halved", ("Хагаслах шаардлагагүй: $BD + DC$ бүтэн $AC$-тэй тэнцүү.", "No halving is needed: $BD + DC$ equals the whole of $AC$.")),
             (n(p), "one-side-only", ("Энэ бол периметр өөрөө.", "That is the perimeter itself."))]
        why = (f"$BD = AD$ тул $BD + DC = AC$. Тэгвэл периметр нь $AC + BC = {p}$. Эндээс ${un} = {p} - {known} = {ans}$.",
               f"$BD = AD$, so $BD + DC = AC$. The perimeter is then $AC + BC = {p}$. Hence ${un} = {p} - {known} = {ans}$.")
    return P(*st, n(ans), w, why, ("$BD$-г өөр аль хэрчмээр сольж болох вэ?", "Which other segment can stand in for $BD$?"), [f"Eq({ac} + {bc}, {p})"],
             fig(T, [seg("A", "m_", ticks=1), seg("m_", "B", ticks=1), seg("B", "C", lab[0]), seg("C", "A"), seg("B", "D"), seg("u_", "v_", dashed=True, color="accent"), right("m_", "v_", "B")], height=210))


@A.kind("modelling", 1, [(5,), (6,), (7,)])
def _(L):
    pts = {"O": (0, 0), "u_": (0, 8), "v_": (7, 0), "A": (0, 6.8), "B": (3.4, 0)}
    pts["M"] = mid(pts["A"], pts["B"])
    near(dist(pts["O"], pts["M"]), dist(pts["A"], pts["B"]) / 2)
    return P(f"${L}$ м урт $AB$ шатыг босоо хананд налуулжээ. Муур шатны яг дунд, $M$ цэгт сууж байна. Хана шалтай $O$ цэгт тэгш өнцөг үүсгэж уулзана. Муур $O$ цэгээс хэдэн метр зайтай вэ?",
             f"A ladder $AB$ that is ${L}$ m long leans against an upright wall. A cat sits exactly at the middle of the ladder, at $M$. The wall meets the floor at $O$ at a right angle. How many metres is the cat from $O$?",
             nd(Q(L, 2)),
             [(n(L), "not-halved", ("Энэ бол шатны бүтэн урт.", "That is the whole length of the ladder.")),
              (n(Q(L, 3)), "third", ("Гуравны нэг нь хүндийн төвд хамаарна. Энд хэрчмийн дундаж цэг байна.", "A third belongs to the centroid. Here the point is a midpoint.")),
              (NO, "not-enough", ("Шат хэр налуу байснаас хамаарахгүй: гипотенузын дундаж цэг гурван оройгоос тэнцүү зайд байна.", "It does not depend on the slope: the midpoint of the hypotenuse is equally far from all three corners."))],
             (f"Шат нь $OAB$ тэгш өнцөгт гурвалжны гипотенуз. Гипотенузын дундаж цэг нь багтаасан тойргийн төв тул $MO = MA = MB = {L} \\div 2 = {d(Q(L, 2))}$ м.",
              f"The ladder is the hypotenuse of the right triangle $OAB$. The midpoint of a hypotenuse is the circumcentre, so $MO = MA = MB = {L} \\div 2 = {d(Q(L, 2))}$ m."),
             ("Тэгш өнцөгт гурвалжны багтаасан тойргийн төв хаана байдаг вэ?", "Where is the circumcentre of a right triangle?"),
             [f"Eq(2*Rational('{d(Q(L, 2))}'), {L})"],
             fig(pts, [seg("O", "u_"), seg("O", "v_"), seg("A", "B", color="accent"), seg("O", "M", dashed=True), right("O", "A", "B")]))


@A.kind("figure", 2, [(64, 100, 0), (50, 84, 0), (50, 110, 1)])
def _(c, e, same):
    x, y = 90 - Q(c, 2), 90 - Q(e, 2)
    ans = x - y if same else x + y
    pts = {"A": (-4, 0), "B": (4, 0), "C": (0, 4 * math.tan(rad(x))), "D": (0, (4 if same else -4) * math.tan(rad(y))), "M": (0, 0)}
    near(angle(pts["A"], pts["C"], pts["D"]), ans)
    near(angle(pts["C"], pts["A"], pts["B"]), c)
    near(angle(pts["D"], pts["A"], pts["B"]), e)
    how = ("$D$ цэг $ABC$ гурвалжны дотор байгаа тул хасна", "$D$ is inside triangle $ABC$, so subtract") if same else ("$C$ ба $D$ цэг $AB$-ийн хоёр талд байгаа тул нэмнэ", "$C$ and $D$ are on opposite sides of $AB$, so add")
    calc = f"${rat(x)} {'-' if same else '+'} {rat(y)} = {rat(ans)}^\\circ$"
    return P(f"Зурагт $CA = CB$, $DA = DB$, $\\angle ACB = {c}^\\circ$, $\\angle ADB = {e}^\\circ$. $CD$ шулуун $AB$-г $M$ цэгт огтолно. $\\angle CAD$ хэдэн градус вэ?",
             f"In the figure $CA = CB$, $DA = DB$, $\\angle ACB = {c}^\\circ$ and $\\angle ADB = {e}^\\circ$. The line $CD$ meets $AB$ at $M$. How many degrees is $\\angle CAD$?",
             n(ans),
             [(n(x), "between", ("Энэ бол $\\angle CAM$. $AD$ хүртэлх өнцгийг асуусан.", "That is $\\angle CAM$. The question asks for the angle up to $AD$.")),
              (n(y), "between", ("Энэ бол $\\angle DAM$. $\\angle CAM$-г бас ашиглаарай.", "That is $\\angle DAM$. $\\angle CAM$ is needed too.")),
              (n(Q(c + e, 2)), "wrong-angle", ("Энэ бол $C$ ба $D$ дээрх хагас өнцгүүдийн нийлбэр. $A$ дээрх өнцөг хэрэгтэй.", "That adds the half angles at $C$ and $D$. The angle at $A$ is needed.")),
              (n(180 - c), "wrong-angle", ("Энэ бол $\\angle CAB$ ба $\\angle CBA$ хоёрын нийлбэр.", "That is the sum of $\\angle CAB$ and $\\angle CBA$."))],
             (f"$C$, $D$ хоёул $A$, $B$ цэгээс тэнцүү зайд тул $CD$ нь $AB$-ийн перпендикуляр биссектрис. $\\angle CAM = 90 - {rat(Q(c, 2))} = {rat(x)}^\\circ$, $\\angle DAM = 90 - {rat(Q(e, 2))} = {rat(y)}^\\circ$. {how[0]}: {calc}.",
              f"$C$ and $D$ are both equally far from $A$ and $B$, so $CD$ is the perpendicular bisector of $AB$. $\\angle CAM = 90 - {rat(Q(c, 2))} = {rat(x)}^\\circ$ and $\\angle DAM = 90 - {rat(Q(e, 2))} = {rat(y)}^\\circ$. {how[1]}: {calc}."),
             ("$CD$ шулуун $AB$ хэрчмийг ямар өнцгөөр огтлох вэ?", "At what angle does the line $CD$ cross $AB$?"),
             [f"Eq((90 - Rational({c},2)) {'-' if same else '+'} (90 - Rational({e},2)), {ans})"],
             fig(pts, [seg("A", "B"), seg("C", "A", ticks=1), seg("C", "B", ticks=1), seg("D", "A", ticks=2), seg("D", "B", ticks=2), seg("C", "M" if same else "D", dashed=True)], height=230))


@A.kind("figure", 2, [((1, 2), (7, 2), (5, 6), (4, 3)), ((-5, -2), (5, -2), (1, 4), (0, -1)), ((-4, 0), (2, 0), (-2, 2), (-1, -1))])
def _(a, b, c, o):
    assert len({(p[0] - o[0]) ** 2 + (p[1] - o[1]) ** 2 for p in (a, b, c)}) == 1
    assert a[1] == b[1] and c[0] - a[0] == c[1] - a[1]
    k = (Q(a[0] + c[0], 2), Q(a[1] + c[1], 2))
    cen = (Q(a[0] + b[0] + c[0], 3), Q(a[1] + b[1] + c[1], 3))
    sq = lambda p: f"({p[0]}-({o[0]}))**2 + ({p[1]}-({o[1]}))**2"
    return P("Зурагт $ABC$ гурвалжныг өгөв. Түүнийг багтаасан тойргийн төвийн координатыг бичээрэй.", "The figure shows triangle $ABC$. Write the coordinates of its circumcentre.",
             f"${pt(*o)}$",
             [(f"${pt(*cen)}$", "wrong-centre", ("Энэ бол хүндийн төв. Гурван оройгоос тэнцүү зайд байх цэг хэрэгтэй.", "That is the centroid. The point has to be equally far from the three corners.")),
              (f"${pt(o[0], a[1])}$", "one-bisector", ("Энэ бол $AB$-ийн дундаж цэг. $C$ хүртэлх зай нь $A$ хүртэлхтэй тэнцүү биш.", "That is the midpoint of $AB$. It is not as far from $C$ as from $A$.")),
              (f"${pt(*k)}$", "one-bisector", ("Энэ бол $AC$-ийн дундаж цэг. Хоёр перпендикуляр биссектрисийн огтлолцлыг олоорой.", "That is the midpoint of $AC$. Find where two perpendicular bisectors cross."))],
             (f"$AB$-ийн перпендикуляр биссектрис нь $x = {o[0]}$ босоо шулуун. $AC$ нь нүднүүдийн диагоналиар явах тул түүний перпендикуляр биссектрис ${pt(*k)}$ дундаж цэгээр нөгөө диагоналийн дагуу явна. Хоёр шулуун ${pt(*o)}$ цэгт огтлолцоно.",
              f"The perpendicular bisector of $AB$ is the vertical line $x = {o[0]}$. $AC$ runs along the diagonals of the squares, so its perpendicular bisector passes through the midpoint ${pt(*k)}$ along the other diagonals. The two lines meet at ${pt(*o)}$."),
             ("$AB$ ба $AC$ хоёрын перпендикуляр биссектрисийг зураарай.", "Draw the perpendicular bisectors of $AB$ and $AC$."),
             [f"Eq({sq(a)}, {sq(b)})", f"Eq({sq(a)}, {sq(c)})"],
             plane(x=(min(a[0], 0) - 1, max(b[0], 0) + 1), y=(min(a[1], o[1], 0) - 2, c[1] + 1), paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@A.kind("figure", 3, [(25, 35), (18, 40), (22, 47)])
def _(p, q):
    r = 90 - p - q
    T = by_angles(p + q, q + r)
    O = circum(T)
    near(angle(T["A"], O, T["B"]), p)
    near(angle(T["B"], O, T["C"]), q)
    near(angle(T["C"], O, T["A"]), r)
    return P(f"$O$ нь $ABC$ гурвалжны багтаасан тойргийн төв бөгөөд гурвалжны дотор оршино. $\\angle OAB = {p}^\\circ$, $\\angle OBC = {q}^\\circ$ бол $\\angle OCA$ хэдэн градус вэ?",
             f"$O$ is the circumcentre of triangle $ABC$ and lies inside the triangle. $\\angle OAB = {p}^\\circ$ and $\\angle OBC = {q}^\\circ$. How many degrees is $\\angle OCA$?",
             n(r),
             [(n(180 - 2 * p - 2 * q), "not-halved", ("Энэ нь $\\angle OCA$ ба $\\angle OAC$ хоёрын нийлбэр. Тэд тэнцүү.", "That is $\\angle OCA$ and $\\angle OAC$ together. They are equal.")),
              (n(180 - p - q), "each-angle-twice", ("Тэнцүү өнцөг бүр гурвалжны өнцгүүдэд хоёр удаа орно.", "Each of the equal angles appears twice in the angles of the triangle.")),
              (n(q + r), "between", ("Энэ бол бүтэн $\\angle ACB$.", "That is the whole of $\\angle ACB$.")),
              (n(q), "wrong-angle", ("Энэ бол $\\angle OCB$. $CA$ талтай үүсгэх өнцгийг олоорой.", "That is $\\angle OCB$. Find the angle with side $CA$."))],
             (f"$OA = OB = OC$ тул гурван адил хажуут гурвалжин үүснэ: $\\angle OBA = {p}^\\circ$, $\\angle OCB = {q}^\\circ$, $\\angle OAC = \\angle OCA$. Бүх өнцгийн нийлбэр $2 \\cdot {p} + 2 \\cdot {q} + 2 \\cdot \\angle OCA = 180^\\circ$. Эндээс $\\angle OCA = 90 - {p} - {q} = {r}^\\circ$.",
              f"$OA = OB = OC$, so there are three isosceles triangles: $\\angle OBA = {p}^\\circ$, $\\angle OCB = {q}^\\circ$ and $\\angle OAC = \\angle OCA$. All the angles add up to $2 \\cdot {p} + 2 \\cdot {q} + 2 \\cdot \\angle OCA = 180^\\circ$. Hence $\\angle OCA = 90 - {p} - {q} = {r}^\\circ$."),
             ("$OA$, $OB$, $OC$ хоорондоо ямар хамааралтай вэ? Адил хажуут гурвалжнуудыг олоорой.", "How are $OA$, $OB$ and $OC$ related? Find the isosceles triangles."),
             [f"Eq(2*{p} + 2*{q} + 2*{r}, 180)"],
             fig({**T, "O": O}, [*tri(), seg("O", "A"), seg("O", "B"), seg("O", "C"), ang("A", "O", "B", deg(p)), ang("B", "O", "C", deg(q))], height=240))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Өнцгийн биссектрис ба багтсан тойргийн төв", "Angle bisectors and the incentre"),
         ("Цэгээс шулуун хүртэлх зай нь перпендикуляр хэрчмийн урт гэдгийг санаарай.", "Remember that the distance from a point to a line is the length of the perpendicular segment."),
         ("Өнцгийн хоёр талаас, гурвалжны гурван талаас тэнцүү зайтай цэгийн чанарыг хэрэглэх.", "Use points equally far from the two sides of an angle or from the three sides of a triangle."),
         ("Биссектрис дээрх цэгээс өнцгийн хоёр тал хүртэлх перпендикуляр зай тэнцүү.", "The perpendicular distances from a point of the bisector to the two sides of the angle are equal."))


@B.kind("recall", 1, [(5, 7), (6, 9), (4, 9)])
def _(p, q):
    t = 28
    x = p / math.tan(rad(t))
    f_ = x + math.sqrt(q * q - p * p)
    turn = lambda r: (r * math.cos(rad(2 * t)), r * math.sin(rad(2 * t)))
    pts = {"A": (0, 0), "D": (x, 0), "P": (x, p), "E": turn(f_), "C": (f_ * 1.15, 0), "B": turn(f_ * 1.2)}
    near(dist(pts["P"], pts["E"]), q)
    near(dist(pts["P"], foot(pts["P"], pts["A"], pts["B"])), p)
    return P(f"$P$ цэг $\\angle BAC$-ийн биссектрис дээр оршино. $PD \\perp AC$, $PD = {p}$. $E$ цэг $AB$ дээр, $PE = {q}$ бөгөөд $PE$ нь $AB$-д перпендикуляр биш. $P$ цэгээс $AB$ шулуун хүртэлх зайг олоорой.",
             f"$P$ lies on the bisector of $\\angle BAC$. $PD \\perp AC$ and $PD = {p}$. $E$ is on $AB$ and $PE = {q}$, but $PE$ is not perpendicular to $AB$. Find the distance from $P$ to the line $AB$.",
             n(p),
             [(n(q), "slanted-distance", ("$PE$ налуу хэрчим. Шулуун хүртэлх зайг перпендикуляраар хэмжинэ.", "$PE$ is slanted. The distance to a line is measured along the perpendicular.")),
              (n(Q(p + q, 2)), "average", ("Дундаж авах үндэслэлгүй. Биссектрис дээрх цэгийн чанарыг хэрэглээрэй.", "There is no reason to take the average. Use the property of a point on the bisector.")),
              (n(q - p), "subtracted", ("Хасах үндэслэлгүй. $P$ цэг хоёр талаас тэнцүү зайд байна.", "There is no reason to subtract. $P$ is equally far from both sides."))],
             (f"Биссектрис дээрх цэгээс өнцгийн хоёр тал хүртэлх перпендикуляр зай тэнцүү. $AC$ хүртэлх зай $PD = {p}$ тул $AB$ хүртэлх зай мөн ${p}$.",
              f"A point of the bisector is equally far from the two sides, measured along perpendiculars. The distance to $AC$ is $PD = {p}$, so the distance to $AB$ is also ${p}$."),
             ("$PD$, $PE$ хоёрын аль нь перпендикуляр вэ?", "Which of $PD$ and $PE$ is a perpendicular?"),
             [f"{p} < {q}"],
             fig(pts, [seg("A", "C"), seg("A", "B"), seg("A", "P", dashed=True), seg("P", "D", str(p)), seg("P", "E", str(q)), right("D", "P", "C"), ang("A", "D", "P", arcs=1), ang("A", "P", "E", arcs=1)], height=220))


@B.kind("figure", 1, [(13, 8), (16, 10), (21, 13)])
def _(bc, bd):
    cd = bc - bd
    T = {"A": (0, bc * cd / math.sqrt(bd * bd - cd * cd)), "B": (bc, 0), "C": (0, 0), "D": (cd, 0)}
    near(dist(T["D"], foot(T["D"], T["A"], T["B"])), cd)
    return P(f"$ABC$ гурвалжны $\\angle C = 90^\\circ$, $AD$ нь $\\angle A$-ийн биссектрис, $BC = {bc}$, $BD = {bd}$. $D$ цэгээс $AB$ шулуун хүртэлх зайг олоорой.",
             f"In triangle $ABC$, $\\angle C = 90^\\circ$, $AD$ bisects $\\angle A$, $BC = {bc}$ and $BD = {bd}$. Find the distance from $D$ to the line $AB$.",
             n(cd),
             [(n(bd), "slanted-distance", ("$BD$ нь $AB$-д перпендикуляр биш.", "$BD$ is not perpendicular to $AB$.")),
              (n(Q(bc, 2)), "bisector-as-median", ("$D$ нь $BC$-ийн дундаж цэг биш. $AD$ нь медиан биш, биссектрис.", "$D$ is not the midpoint of $BC$. $AD$ is a bisector, not a median.")),
              (n(Q(bd, 2)), "halved", ("Хагаслах үндэслэл алга. $D$-ээс $AC$ хүртэлх зайг олоорой.", "There is nothing to halve. Find the distance from $D$ to $AC$."))],
             (f"$DC = {bc} - {bd} = {cd}$. $DC \\perp AC$ тул энэ нь $D$-ээс $AC$ хүртэлх зай. $D$ биссектрис дээр байгаа тул $AB$ хүртэлх зай мөн ${cd}$.",
              f"$DC = {bc} - {bd} = {cd}$. $DC \\perp AC$, so this is the distance from $D$ to $AC$. $D$ is on the bisector, so its distance to $AB$ is also ${cd}$."),
             ("$D$ цэгээс $\\angle A$-ийн нөгөө тал хүртэлх зай аль хэрчим вэ?", "Which segment is the distance from $D$ to the other side of $\\angle A$?"),
             [f"Eq({bc} - {bd}, {cd})"],
             fig(T, [*tri(), seg("A", "D"), right("C", "A", "B"), ang("A", "C", "D", arcs=1), ang("A", "D", "B", arcs=1)], height=210))


def _bis(cd, ab):
    """The triangle with a right angle at C and AB = ab whose bisector from A cuts off CD = cd."""
    f_ = lambda t: ab * math.cos(t) * math.tan(t / 2) - cd
    lo, hi = 0.01, 0.9
    assert f_(lo) < 0 < f_(hi)
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f_(m) < 0 else (lo, m)
    return {"A": (0, ab * math.cos(lo)), "B": (ab * math.sin(lo), 0), "C": (0, 0), "D": (cd, 0)}


@B.kind("multi-step", 2, [("s", 4, 15), ("cd", 3, 12), ("s", 5, 18)])
def _(ask, cd, ab):
    T = _bis(cd, ab)
    near(dist(T["A"], T["B"]), ab)
    near(dist(T["D"], foot(T["D"], T["A"], T["B"])), cd)
    s = Q(cd * ab, 2)
    pre = ("$ABC$ гурвалжны $\\angle C = 90^\\circ$, $AD$ нь $\\angle A$-ийн биссектрис. ", "In triangle $ABC$, $\\angle C = 90^\\circ$ and $AD$ bisects $\\angle A$. ")
    if ask == "s":
        st = (pre[0] + f"$CD = {cd}$, $AB = {ab}$ бол $ABD$ гурвалжны талбайг олоорой.", pre[1] + f"$CD = {cd}$ and $AB = {ab}$. Find the area of triangle $ABD$.")
        ans, w = s, [(n(cd * ab), "half-missed"), (n(cd + ab), "added", ("Талбайг нэмж олдоггүй. Суурь, өндөр хоёрыг үржүүлж хагасална.", "An area is not found by adding. Multiply base and height and halve.")),
                     (n(s / 2), "halved", ("Нэг удаа илүү хагаслажээ.", "It was halved once too often."))]
        why = (f"$D$-ээс $AB$ хүртэлх зай $DC = {cd}$-тэй тэнцүү. Энэ нь $AB$ суурь руу татсан өндөр. Талбай нь $\\frac{{1}}{{2}} \\cdot {ab} \\cdot {cd} = {rat(s)}$.".replace(f"$DC = {cd}$-тэй", "$DC$-тэй"),
               f"The distance from $D$ to $AB$ equals $DC$. It is the height to the base $AB$. The area is $\\frac{{1}}{{2}} \\cdot {ab} \\cdot {cd} = {rat(s)}$.")
    else:
        st = (pre[0] + f"$AB = {ab}$, $ABD$ гурвалжны талбай ${rat(s)}$ бол $CD$-г олоорой.", pre[1] + f"$AB = {ab}$ and triangle $ABD$ has area ${rat(s)}$. Find $CD$.")
        ans, w = cd, [(n(s / ab), "half-missed"),
                      (n(2 * s), "between", ("Энэ бол $AB \\cdot CD$. $AB$-д хуваах үлдлээ.", "That is $AB \\cdot CD$. It still has to be divided by $AB$.")),
                      (n(Q(ab, 2)), "halved", ("Энэ бол $AB$-ийн хагас. Талбайг ашиглаагүй байна.", "That is half of $AB$. The area was not used."))]
        why = (f"$D$-ээс $AB$ рүү татсан өндрийг $h$ гэвэл $\\frac{{1}}{{2}} \\cdot {ab} \\cdot h = {rat(s)}$, $h = {cd}$. $D$ биссектрис дээр тул $CD = h = {cd}$.",
               f"Let $h$ be the height from $D$ to $AB$. Then $\\frac{{1}}{{2}} \\cdot {ab} \\cdot h = {rat(s)}$, so $h = {cd}$. $D$ is on the bisector, so $CD = h = {cd}$.")
    return P(*st, n(ans), w, why, ("$AB$-г суурь гэж үзвэл өндөр нь $D$ цэгээс гарна.", "Take $AB$ as the base. The height then starts at $D$."),
             [f"Eq(Rational({cd}*{ab},2), {s})"],
             fig(T, [seg("A", "B", str(ab)), seg("C", "D", str(cd) if ask == "s" else None), seg("D", "B"), seg("C", "A"), seg("A", "D"), right("C", "A", "B"), ang("A", "C", "D", arcs=1), ang("A", "D", "B", arcs=1)], height=230))


@B.kind("figure", 2, [(130,), (110,), (144,)])
def _(t):
    x = Q(180 - t, 2)
    L = 4 / math.tan(rad(x))
    turn = lambda r: (r * math.cos(rad(2 * x)), r * math.sin(rad(2 * x)))
    pts = {"B": (0, 0), "E": (L, 0), "P": (L, 4.0), "D": turn(L), "C": (L * 1.35, 0), "A": turn(L * 1.35)}
    near(dist(pts["P"], pts["D"]), 4)
    k = max(pts["C"][0], 1.5 * pts["A"][1]) / 10
    pts["n_"] = (L + 1.75 * k * math.cos(rad((450 + x) / 2)), 4 + 1.75 * k * math.sin(rad((450 + x) / 2)))
    near(angle(pts["P"], pts["D"], pts["E"]), t)
    return P(f"Зурагт $PD \\perp AB$, $PE \\perp BC$, $PD = PE$, $\\angle DPE = {t}^\\circ$. $\\angle ABP$ хэдэн градус вэ?",
             f"In the figure $PD \\perp AB$, $PE \\perp BC$, $PD = PE$ and $\\angle DPE = {t}^\\circ$. How many degrees is $\\angle ABP$?",
             n(x),
             [(n(2 * x), "not-halved", ("Энэ бол бүтэн $\\angle ABC$. $BP$ түүнийг хагасална.", "That is the whole of $\\angle ABC$. $BP$ cuts it in half.")),
              (n(Q(t, 2)), "wrong-angle", ("Энэ бол $\\angle BPD$. $B$ дээрх өнцөг хэрэгтэй.", "That is $\\angle BPD$. The angle at $B$ is needed.")),
              (n(t - 90), "subtracted", ("$\\angle DPE$-ээс тэгш өнцгийг хасахад $\\angle ABP$ гарахгүй. $BDP$ гурвалжныг ашиглаарай.", "Taking a right angle from $\\angle DPE$ does not give $\\angle ABP$. Use triangle $BDP$."))],
             (f"$P$ цэг өнцгийн хоёр талаас тэнцүү зайд тул $BP$ нь биссектрис. $BDP$, $BEP$ тэгш өнцөгт гурвалжнууд тэнцүү: $\\angle BPD = {t} \\div 2 = {rat(Q(t, 2))}^\\circ$. $\\angle ABP = 90 - {rat(Q(t, 2))} = {rat(x)}^\\circ$.",
              f"$P$ is equally far from both sides of the angle, so $BP$ is the bisector. The right triangles $BDP$ and $BEP$ are congruent: $\\angle BPD = {t} \\div 2 = {rat(Q(t, 2))}^\\circ$. $\\angle ABP = 90 - {rat(Q(t, 2))} = {rat(x)}^\\circ$."),
             ("$PD = PE$ гэдгээс $BP$ шулууны тухай юу мэдэх вэ?", "What does $PD = PE$ tell you about the line $BP$?"),
             [f"Eq(90 - Rational({t},2), {x})"],
             fig(pts, [seg("B", "A"), seg("B", "C"), seg("B", "P", dashed=True), seg("P", "D", ticks=1), seg("P", "E", ticks=1), right("D", "P", "A"), right("E", "P", "C"), ang("P", "D", "E"), note("n_", deg(t))], height=220))


@B.kind("figure", 2, [("amn", 9, 12, 11), ("abc", 12, 14, 14), ("back", 10, 13, 15)])
def _(ask, c, b, a):
    T = sss(a, b, c)
    I = incentre(T)
    t = 1 - I[1] / T["A"][1]
    T |= {"I": I, "M": along(T["A"], T["B"], t), "N": along(T["A"], T["C"], t)}
    s = b + c
    near(dist(T["A"], T["M"]) + dist(T["A"], T["N"]) + dist(T["M"], T["N"]), s)
    pre = ("$I$ нь $ABC$ гурвалжны багтсан тойргийн төв. $I$ цэгийг дайрсан, $BC$-тэй параллель шулуун $AB$, $AC$ талыг $M$, $N$ цэгт огтолно. ",
           "$I$ is the incentre of triangle $ABC$. The line through $I$ parallel to $BC$ meets $AB$ and $AC$ at $M$ and $N$. ")
    why = ("$MN \\parallel BC$ ба $BI$ биссектрис тул $\\angle MIB = \\angle IBC = \\angle MBI$, иймээс $MI = MB$. Үүнтэй адил $NI = NC$. $AMN$-ийн периметр нь $AM + MB + AN + NC = AB + AC$. ",
           "$MN \\parallel BC$ and $BI$ is a bisector, so $\\angle MIB = \\angle IBC = \\angle MBI$ and $MI = MB$. In the same way $NI = NC$. The perimeter of $AMN$ is $AM + MB + AN + NC = AB + AC$. ")
    if ask == "amn":
        st = (pre[0] + f"$AB = {c}$, $AC = {b}$ бол $AMN$ гурвалжны периметрийг олоорой.", pre[1] + f"$AB = {c}$ and $AC = {b}$. Find the perimeter of triangle $AMN$.")
        ans, end, lab = s, f"${c} + {b} = {s}$.", (str(c), None, str(b))
        w = [(n(Q(s, 2)), "midsegment-assumed", ("$M$, $N$ нь талуудын дундаж цэг биш.", "$M$ and $N$ are not the midpoints of the sides.")),
             (n(Q(2 * s, 3)), "wrong-centre", ("$2 : 1$ харьцаа хүндийн төвд хамаарна. Энд багтсан тойргийн төв байна.", "The ratio $2 : 1$ belongs to the centroid. This is the incentre.")),
             (NO, "not-enough", ("$BC$ мэдэгдэхгүй ч болно: $MN = MB + NC$.", "$BC$ is not needed: $MN = MB + NC$."))]
    elif ask == "abc":
        st = (pre[0] + f"$AMN$ гурвалжны периметр ${s}$, $BC = {a}$ бол $ABC$ гурвалжны периметрийг олоорой.", pre[1] + f"Triangle $AMN$ has perimeter ${s}$ and $BC = {a}$. Find the perimeter of triangle $ABC$.")
        ans, end, lab = s + a, f"${s} + {a} = {s + a}$.", (None, str(a), None)
        w = [(n(2 * s), "midsegment-assumed", ("$MN$ дундаж шугам биш тул периметр хоёр дахин болохгүй.", "$MN$ is not a midsegment, so the perimeter does not double.")),
             (n(s), "one-side-only", ("Энэ бол $AB + AC$. $BC$ талыг нэмээрэй.", "That is $AB + AC$. Add the side $BC$.")),
             (n(s + 2 * a), "counted-twice", ("$BC$-г хоёр удаа нэмжээ.", "$BC$ was added twice."))]
    else:
        st = (pre[0] + f"$ABC$ гурвалжны периметр ${s + a}$, $BC = {a}$ бол $AMN$ гурвалжны периметрийг олоорой.", pre[1] + f"Triangle $ABC$ has perimeter ${s + a}$ and $BC = {a}$. Find the perimeter of triangle $AMN$.")
        ans, end, lab = s, f"${s + a} - {a} = {s}$.", (None, str(a), None)
        w = [(n(Q(s + a, 2)), "midsegment-assumed", ("$MN$ дундаж шугам биш тул периметр хагас болохгүй.", "$MN$ is not a midsegment, so the perimeter is not halved.")),
             (n(s + 2 * a), "added", ("$BC$-г хасах ёстой байтал нэмжээ.", "$BC$ was added where it should be taken away.")),
             (n(s - a), "counted-twice", ("$BC$-г хоёр удаа хасжээ.", "$BC$ was taken away twice."))]
    return P(*st, n(ans), w, (why[0] + end, why[1] + end),
             ("$MI$ хэрчмийг $MB$-тэй, $NI$-г $NC$-тэй харьцуулаарай.", "Compare $MI$ with $MB$, and $NI$ with $NC$."), [f"Eq({c} + {b}{f' + {a}' if ask == 'abc' else ''}, {ans})"],
             fig(T, [*tri(*lab), seg("M", "N", color="accent"), seg("B", "I", dashed=True), seg("C", "I", dashed=True)], height=230))


@B.kind("reverse", 3, [(50, 74), (40, 60), (70, 80)])
def _(a, c):
    b = 180 - a - c
    T = by_angles(b, c)
    T["I"] = incentre(T)
    x, y = 90 + Q(c, 2), 90 + Q(a, 2)
    near(angle(T["I"], T["A"], T["B"]), x)
    near(angle(T["I"], T["B"], T["C"]), y)
    z = 360 - x - y
    h, g = 180 - z, 2 * (180 - z)
    return P(f"$I$ нь $ABC$ гурвалжны багтсан тойргийн төв. $\\angle AIB = {rat(x)}^\\circ$, $\\angle BIC = {rat(y)}^\\circ$ бол $\\angle ABC$ хэдэн градус вэ?",
             f"$I$ is the incentre of triangle $ABC$. $\\angle AIB = {rat(x)}^\\circ$ and $\\angle BIC = {rat(y)}^\\circ$. How many degrees is $\\angle ABC$?",
             n(b),
             [(n(z), "between", ("Энэ бол $\\angle AIC$. Түүнээс $B$ оройн өнцөг рүү шилжээрэй.", "That is $\\angle AIC$. Go on from it to the angle at $B$.")),
              (n(h), "between", ("Энэ бол $\\angle A$, $\\angle C$ хоёрын хагасуудын нийлбэр. Хоёр дахин авч $180^\\circ$-аас хасна.", "That is the sum of the halves of $\\angle A$ and $\\angle C$. Double it and take it from $180^\\circ$.")),
              (n(g), "wrong-angle", ("Энэ бол $\\angle A + \\angle C$.", "That is $\\angle A + \\angle C$."))],
             (f"$\\angle AIC = 360 - {rat(x)} - {rat(y)} = {rat(z)}^\\circ$. $AIC$ гурвалжинд $\\angle IAC + \\angle ICA = 180 - {rat(z)} = {rat(h)}^\\circ$. $AI$, $CI$ биссектрис тул $\\angle A + \\angle C = {rat(g)}^\\circ$, $\\angle ABC = 180 - {rat(g)} = {b}^\\circ$.",
              f"$\\angle AIC = 360 - {rat(x)} - {rat(y)} = {rat(z)}^\\circ$. In triangle $AIC$, $\\angle IAC + \\angle ICA = 180 - {rat(z)} = {rat(h)}^\\circ$. $AI$ and $CI$ are bisectors, so $\\angle A + \\angle C = {rat(g)}^\\circ$ and $\\angle ABC = 180 - {rat(g)} = {b}^\\circ$."),
             ("Эхлээд $\\angle AIC$-г олоод $AIC$ гурвалжныг ажиглаарай.", "Find $\\angle AIC$ first and look at triangle $AIC$."),
             [f"Eq(180 - 2*(180 - (360 - {x} - {y})), {b})"],
             fig(T, [*tri(), seg("A", "I"), seg("B", "I"), seg("C", "I"), ang("I", "A", "B", deg(x)), ang("I", "B", "C", deg(y))], height=250))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Медиан ба хүндийн төв", "Medians and the centroid"),
         ("Медиан талыг хагасална, хүндийн төв медианыг $2 : 1$ харьцаагаар хуваана.", "A median cuts a side in half, and the centroid cuts a median in the ratio $2 : 1$."),
         ("Медиан, хүндийн төвийг ашиглаж урт, периметр, талбай, координат олох.", "Use medians and the centroid to find lengths, perimeters, areas and coordinates."),
         ("$AM$ медиан дээр $AG = \\frac{2}{3}AM$, $GM = \\frac{1}{3}AM$. Гурван медиан гурвалжныг тэнцүү талбайтай зургаан хэсэгт хуваана.", "On the median $AM$, $AG = \\frac{2}{3}AM$ and $GM = \\frac{1}{3}AM$. The three medians cut the triangle into six parts of equal area."))


@C.kind("figure", 1, [("d", 13, 9, 12), ("ac", 17, 12, 15), ("p", 14, 12, 14)])
def _(ask, ab, ac, bc):
    T = sss(bc, ac, ab)
    T["M"] = mid(T["B"], T["C"])
    k = ab - ac
    pre = ("$AM$ нь $ABC$ гурвалжны медиан. ", "$AM$ is a median of triangle $ABC$. ")
    lab = (str(ab), str(ac) if ask == "d" else None)
    big_ = ("$ABM$-ийн периметр нь их тул $AB$ нь $AC$-ээс урт.", "$ABM$ has the larger perimeter, so $AB$ is longer than $AC$.")
    if ask == "d":
        st = (pre[0] + f"$AB = {ab}$, $AC = {ac}$ бол $ABM$ гурвалжны периметр $ACM$ гурвалжныхаас хэдээр их вэ?", pre[1] + f"$AB = {ab}$ and $AC = {ac}$. By how much is the perimeter of triangle $ABM$ greater than that of triangle $ACM$?")
        ans, end = k, f"${ab} - {ac} = {k}$."
        w = [(n(ab + ac), "added", ("Зөрүүг асуусан тул хасна.", "The question asks for a difference, so subtract.")),
             (n(Q(k, 2)), "halved", ("Хагаслах шаардлагагүй: $BM$, $CM$ хоёр хасахад хураагдана.", "Nothing needs halving: $BM$ and $CM$ cancel when you subtract.")),
             (n(0), "median-as-congruent", ("Медиан талбайг хагасалдаг ч периметрийг хагасалдаггүй.", "A median halves the area, not the perimeter."))]
        chk = f"Eq({ab} - {ac}, {k})"
    elif ask == "ac":
        st = (pre[0] + f"$ABM$ гурвалжны периметр $ACM$ гурвалжныхаас {W(k, 'ins')} их, $AB = {ab}$ бол $AC$-г олоорой.", pre[1] + f"The perimeter of triangle $ABM$ is ${k}$ greater than that of triangle $ACM$, and $AB = {ab}$. Find $AC$.")
        ans, end = ac, f"$AC = {ab} - {k} = {ac}$."
        w = [(n(ab + k), "wrong-way", big_),
             (n(ab), "median-as-congruent", ("$AB = AC$ байсан бол периметрүүд тэнцүү байх байв.", "If $AB = AC$, the perimeters would be equal.")),
             (n(ab - 2 * k), "counted-twice", ("Зөрүүг хоёр удаа хасжээ.", "The difference was taken away twice."))]
        chk = f"Eq({ab} - {k}, {ac})"
    else:
        am = 11
        near(dist(T["A"], T["M"]), am)
        p1, p2 = ab + bc // 2 + am, ac + bc // 2 + am
        st = (pre[0] + f"$ABM$, $ACM$ гурвалжны периметр харгалзан ${p1}$ ба ${p2}$, $AB = {ab}$ бол $AC$-г олоорой.", pre[1] + f"Triangles $ABM$ and $ACM$ have perimeters ${p1}$ and ${p2}$, and $AB = {ab}$. Find $AC$.")
        ans, end = ac, f"${p1} - {p2} = {k}$, $AC = {ab} - {k} = {ac}$."
        w = [(n(k), "between", ("Энэ бол периметрүүдийн зөрүү.", "That is the difference of the perimeters.")),
             (n(ab + k), "wrong-way", big_),
             (n(ab), "median-as-congruent", ("$AB = AC$ байсан бол периметрүүд тэнцүү байх байв.", "If $AB = AC$, the perimeters would be equal."))]
        chk = f"Eq({ab} - ({p1} - {p2}), {ac})"
    return P(*st, n(ans), w, ("Хоёр гурвалжин $AM$ талыг хуваалцах ба $BM = CM$. Периметрүүдийн зөрүү нь $AB - AC$. " + end, "The two triangles share $AM$, and $BM = CM$. The difference of the perimeters is $AB - AC$. " + end),
             ("Хоёр периметрийг бичээд ижил хэсгүүдийг нь олоорой.", "Write out both perimeters and look for the parts that are the same."), [chk],
             fig(T, [seg("A", "B", lab[0]), seg("A", "C", lab[1]), seg("B", "M", ticks=1), seg("M", "C", ticks=1), seg("A", "M")]))


@C.kind("figure", 2, [(15, 12, 13), (18, 21, 16), (24, 15, 20)])
def _(p, q, a):
    gb, gc = 2 * p // 3, 2 * q // 3
    s = sss(a, gc, gb)  # the triangle GBC
    G = s["A"]
    T = {"B": s["B"], "C": s["C"], "A": (3 * G[0] - a, 3 * G[1]), "G": G}
    T["N"], T["K"] = mid(T["A"], T["C"]), mid(T["A"], T["B"])
    near(dist(T["B"], T["N"]), p)
    near(dist(T["C"], T["K"]), q)
    v = gb + gc + a
    return P(f"$ABC$ гурвалжны $BN$, $CK$ медианууд $G$ цэгт огтлолцоно. $BN = {p}$, $CK = {q}$, $BC = {a}$ бол $GBC$ гурвалжны периметрийг олоорой.",
             f"The medians $BN$ and $CK$ of triangle $ABC$ meet at $G$. $BN = {p}$, $CK = {q}$ and $BC = {a}$. Find the perimeter of triangle $GBC$.",
             n(v),
             [(n(p + q + a), "whole-median", ("Медианыг бүтнээр нь авчээ. $G$ хүртэлх хэсэг хэрэгтэй.", "The whole medians were used. Only the parts up to $G$ are needed.")),
              (n(Q(p + q, 2) + a), "centroid-halves", ("Хүндийн төв медианыг хагасалдаггүй, $2 : 1$ харьцаагаар хуваана.", "The centroid does not halve a median. It cuts it in the ratio $2 : 1$.")),
              (n(Q(p + q, 3) + a), "ratio-reversed", ("Оройн талын хэсэг нь медианы $\\frac{2}{3}$ байдаг.", "The part next to the vertex is $\\frac{2}{3}$ of the median."))],
             (f"$GB = \\frac{{2}}{{3}} \\cdot {p} = {gb}$, $GC = \\frac{{2}}{{3}} \\cdot {q} = {gc}$. Периметр нь ${gb} + {gc} + {a} = {v}$.",
              f"$GB = \\frac{{2}}{{3}} \\cdot {p} = {gb}$ and $GC = \\frac{{2}}{{3}} \\cdot {q} = {gc}$. The perimeter is ${gb} + {gc} + {a} = {v}$."),
             ("$G$ цэг медиан бүрийг ямар харьцаагаар хуваах вэ?", "In what ratio does $G$ cut each median?"),
             [f"Eq(Rational(2*{p},3) + Rational(2*{q},3) + {a}, {v})"],
             fig(T, [seg("B", "C", str(a)), seg("A", "K", ticks=1), seg("K", "B", ticks=1), seg("A", "N", ticks=2), seg("N", "C", ticks=2), seg("B", "N"), seg("C", "K")], height=230))


@C.kind("figure", 2, [("GMC", 48, 1), ("GMCN", 54, 2), ("ABG", 39, 2)])
def _(shape, s, k):
    T = by_angles(58, 50)
    T |= {"M": mid(T["B"], T["C"]), "N": mid(T["A"], T["C"]), "K": mid(T["A"], T["B"]), "G": centroid(T)}
    v = Q(s * k, 6)
    parts = ("нэг", "one of these parts") if k == 1 else ("хоёр", "two of these parts")
    ratio = Q(k, 6)
    return P(f"$AM$, $BN$, $CK$ медианууд $G$ цэгт огтлолцоно. $ABC$ гурвалжны талбай ${s}$ бол зурагт будсан хэсгийн талбайг олоорой.",
             f"The medians $AM$, $BN$ and $CK$ meet at $G$. Triangle $ABC$ has area ${s}$. Find the area of the region shaded in the figure.",
             n(v),
             [(n(Q(s, 4)), "counted-parts", ("Медианууд гурвалжныг дөрөв биш, зургаан хэсэгт хуваана.", "The medians cut the triangle into six parts, not four.")),
              (n(Q(s * (3 - k), 6)), "counted-parts", ("Будсан хэсэгт хэдэн жижиг гурвалжин байгааг дахин тоолоорой.", "Count again how many small triangles are shaded.")),
              (n(Q(s, 2)), "one-median", ("Нэг медиан талбайг хагасална. Будсан хэсэг түүнээс бага.", "One median halves the area. The shaded part is smaller than that."))],
             (f"Медиан бүр талбайг хагасалдаг тул гурван медиан гурвалжныг тэнцүү талбайтай $6$ гурвалжинд хуваана. Нэг нь ${s} \\div 6 = {rat(Q(s, 6))}$. Будсан хэсэг эдгээрийн {parts[0]} нь буюу бүтэн талбайн ${rat(ratio)}$. Талбай нь ${rat(v)}$.",
              f"Each median halves the area, so the three medians cut the triangle into $6$ triangles of equal area. One of them is ${s} \\div 6 = {rat(Q(s, 6))}$. The shaded region is {parts[1]}, that is, ${rat(ratio)}$ of the whole. Its area is ${rat(v)}$."),
             ("$G$ цэгийн эргэн тойрон дахь жижиг гурвалжнууд ямар талбайтай вэ?", "How do the areas of the small triangles around $G$ compare?"),
             [f"Eq(Rational({s}*{k},6), {v})"],
             fig(T, [polygon(*shape, fill=True), *tri(), seg("A", "M"), seg("B", "N"), seg("C", "K")], height=230))


@C.kind("reverse", 2, [(14, 7, 35), (18, 9, 52), (22, 11, 27)])
def _(ab, cm, a):
    k = ab * math.cos(rad(a))
    pts = {"A": (0, 0), "B": (ab, 0), "M": (ab / 2, 0), "C": (k * math.cos(rad(a)), k * math.sin(rad(a)))}
    near(dist(pts["C"], pts["M"]), cm)
    return P(f"$CM$ нь $ABC$ гурвалжны медиан. $AB = {ab}$, $CM = {cm}$, $\\angle A = {a}^\\circ$ бол $\\angle B$ хэдэн градус вэ?",
             f"$CM$ is a median of triangle $ABC$. $AB = {ab}$, $CM = {cm}$ and $\\angle A = {a}^\\circ$. How many degrees is $\\angle B$?",
             n(90 - a),
             [(n(a), "wrong-angle", ("$MA = MC$ тул $\\angle A$-тай тэнцүү нь $\\angle ACM$, харин $\\angle B$ биш.", "Since $MA = MC$, the angle equal to $\\angle A$ is $\\angle ACM$, not $\\angle B$.")),
              (n(180 - 2 * a), "between", ("Энэ бол $\\angle AMC$.", "That is $\\angle AMC$.")),
              (n(2 * a), "between", ("Энэ бол $\\angle BMC$, $AMC$ гурвалжны гадаад өнцөг.", "That is $\\angle BMC$, an exterior angle of triangle $AMC$."))],
             (f"$MA = MB = {ab} \\div 2 = {cm} = CM$. Тиймээс $\\angle ACM = \\angle A$, $\\angle BCM = \\angle B$. Гурвалжны гурван өнцгийн нийлбэрээс $2\\angle A + 2\\angle B = 180^\\circ$, $\\angle B = 90 - {a} = {90 - a}^\\circ$.",
              f"$MA = MB = {ab} \\div 2 = {cm} = CM$. So $\\angle ACM = \\angle A$ and $\\angle BCM = \\angle B$. The angle sum of the triangle gives $2\\angle A + 2\\angle B = 180^\\circ$, so $\\angle B = 90 - {a} = {90 - a}^\\circ$."),
             ("$MA$, $MB$, $MC$ гурвын уртыг харьцуулаарай.", "Compare the lengths $MA$, $MB$ and $MC$."),
             [f"Eq(Rational({ab},2), {cm})", f"Eq(2*{a} + 2*{90 - a}, 180)"],
             fig(pts, [seg("A", "M"), seg("M", "B"), seg("B", "C"), seg("C", "A"), seg("C", "M", str(cm)), ang("A", "M", "C", deg(a))], height=210))


@C.kind("figure", 3, [((1, 1), (5, 3), (4, 4)), ((-4, 1), (0, -5), (0, -1)), ((2, 6), (6, 4), (3, 3))])
def _(a, b, g):
    k = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    c = (3 * g[0] - a[0] - b[0], 3 * g[1] - a[1] - b[1])
    return P("Зурагт $ABC$ гурвалжны $AB$ тал ба $G$ хүндийн төвийг тэмдэглэв. $C$ оройн координатыг бичээрэй.",
             "The figure shows side $AB$ of triangle $ABC$ and its centroid $G$. Write the coordinates of the vertex $C$.",
             f"${pt(*c)}$",
             [(f"${pt(2 * g[0] - k[0], 2 * g[1] - k[1])}$", "centroid-halves", ("$G$-ээс $C$ хүртэлх хэсэг дундаж цэг хүртэлхээс хоёр дахин урт.", "The part from $G$ to $C$ is twice as long as the part to the midpoint.")),
              (f"${pt(*k)}$", "between", ("Энэ бол $AB$ талын дундаж цэг.", "That is the midpoint of side $AB$.")),
              (f"${pt(3 * k[0] - 2 * g[0], 3 * k[1] - 2 * g[1])}$", "wrong-way", ("$AB$-ийн нөгөө тал руу явжээ. Дундаж цэгээс $G$ рүү чиглэнэ.", "That goes to the other side of $AB$. Go from the midpoint towards $G$."))],
             (f"$AB$-ийн дундаж цэг $K{pt(*k)}$. $GC = 2 \\cdot KG$ тул $K$-ээс $G{pt(*g)}$ хүртэлх шилжилтийг $G$-ээс цааш хоёр удаа давтана. $C{pt(*c)}$.",
              f"The midpoint of $AB$ is $K{pt(*k)}$. Since $GC = 2 \\cdot KG$, repeat the step from $K$ to $G{pt(*g)}$ twice more beyond $G$. $C{pt(*c)}$."),
             ("$AB$ талын дундаж цэгийг тэмдэглээд, түүнээс $G$ хүртэл хэдэн нүд шилжсэнийг тоолоорой.", "Mark the midpoint of $AB$ and count the squares from it to $G$."),
             [f"Eq(Rational({a[i]} + ({b[i]}) + ({c[i]}), 3), {g[i]})" for i in (0, 1)],
             plane(x=(-5, 7), y=(-6, 9), paths=[[a, b]], points=[(*a, "A"), (*b, "B"), (*g, "G")]))


@C.kind("multi-step", 3, [(24, 18), (12, 9), (15, 18)])
def _(p, q):
    ag, bg = Q(2 * p, 3), Q(2 * q, 3)
    # G at the origin, the medians at right angles, then turned so that AB lies flat with G above it
    raw = {"A": (-float(ag), 0.0), "B": (0.0, -float(bg)), "C": (float(ag), float(bg)), "G": (0.0, 0.0)}
    t = -math.atan2(raw["B"][1] - raw["A"][1], raw["B"][0] - raw["A"][0])
    T = {k: (z[0] * math.cos(t) - z[1] * math.sin(t), z[0] * math.sin(t) + z[1] * math.cos(t)) for k, z in raw.items()}
    T["M"], T["N"] = mid(T["B"], T["C"]), mid(T["A"], T["C"])
    near(dist(T["A"], T["M"]), p)
    near(dist(T["B"], T["N"]), q)
    near(angle(T["G"], T["A"], T["B"]), 90)
    s = ag * bg / 2
    return P(f"$ABC$ гурвалжны $AM$, $BN$ медианууд $G$ цэгт тэгш өнцгөөр огтлолцоно. $AM = {p}$, $BN = {q}$ бол $ABC$ гурвалжны талбайг олоорой.",
             f"The medians $AM$ and $BN$ of triangle $ABC$ meet at $G$ at a right angle. $AM = {p}$ and $BN = {q}$. Find the area of triangle $ABC$.",
             n(3 * s),
             [(n(s), "between", ("Энэ бол зөвхөн $ABG$ гурвалжны талбай. Бүтэн гурвалжин гурав дахин том.", "That is only triangle $ABG$. The whole triangle is three times as large.")),
              (n(Q(p * q, 2)), "median-as-height", ("$AM$, $BN$ хоёр нэг гурвалжны суурь, өндөр биш.", "$AM$ and $BN$ are not a base and a height of one triangle.")),
              (n(6 * s), "half-missed"),
              (n(2 * s), "counted-parts", ("$ABG$ нь бүтэн талбайн хагас биш, гуравны нэг.", "$ABG$ is a third of the whole area, not a half."))],
             (f"$AG = \\frac{{2}}{{3}} \\cdot {p} = {rat(ag)}$, $BG = \\frac{{2}}{{3}} \\cdot {q} = {rat(bg)}$. $ABG$ тэгш өнцөгт гурвалжны талбай $\\frac{{1}}{{2}} \\cdot {rat(ag)} \\cdot {rat(bg)} = {rat(s)}$. Энэ нь $ABC$-ийн талбайн $\\frac{{1}}{{3}}$ тул хариу $3 \\cdot {rat(s)} = {rat(3 * s)}$.",
              f"$AG = \\frac{{2}}{{3}} \\cdot {p} = {rat(ag)}$ and $BG = \\frac{{2}}{{3}} \\cdot {q} = {rat(bg)}$. The right triangle $ABG$ has area $\\frac{{1}}{{2}} \\cdot {rat(ag)} \\cdot {rat(bg)} = {rat(s)}$. That is $\\frac{{1}}{{3}}$ of the area of $ABC$, so the answer is $3 \\cdot {rat(s)} = {rat(3 * s)}$."),
             ("Эхлээд $ABG$ гурвалжны талбайг олоорой.", "Find the area of triangle $ABG$ first."),
             [f"Eq(3*Rational(2*{p},3)*Rational(2*{q},3)/2, {3 * s})"],
             fig(T, [*tri(), seg("A", "M"), seg("B", "N"), right("G", "A", "B")], height=230))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Өндөр ба өндрүүдийн огтлолцол", "Altitudes and where they meet"),
         ("Өндөр нь оройгоос эсрэг талыг агуулсан шулуунд буулгасан перпендикуляр. Гурвалжны гадна гарч болно.", "An altitude is the perpendicular from a vertex to the line of the opposite side. It can fall outside the triangle."),
         ("Өндрийг таних, талбай ба өнцөгтэй холбох, өндрүүдийн огтлолцлын цэгийг олох.", "Recognise altitudes, link them to area and angles, and find where they meet."),
         ("Нэг гурвалжны талбайг аль ч тал, түүнд буусан өндрөөр бичиж болно: $\\frac{1}{2} \\cdot BC \\cdot AD = \\frac{1}{2} \\cdot AC \\cdot BE$.", "The area of a triangle can be written with any side and the altitude to it: $\\frac{1}{2} \\cdot BC \\cdot AD = \\frac{1}{2} \\cdot AC \\cdot BE$."))


@D.kind("figure", 1, [((1, 1), (5, 1), (8, 6), 1), ((1, 1), (1, 3), (8, 7), 0), ((4, 7), (7, 7), (2, 1), 1)])
def _(b, c, a, j):
    i = 1 - j
    h, base = abs(a[j] - b[j]), abs(c[i] - b[i])
    off = min(abs(a[i] - b[i]), abs(a[i] - c[i]))
    assert b[j] == c[j] and not min(b[i], c[i]) <= a[i] <= max(b[i], c[i])
    ln = ("Энэ зай $BC$ шулууны дагуу хэмжигджээ. $BC$-д перпендикуляр зай хэрэгтэй.", "That is measured along the line $BC$. The distance perpendicular to $BC$ is needed.")
    return P("Торны нэг нүдний тал $1$ см. $ABC$ гурвалжны $A$ оройгоос татсан өндөр хэдэн см вэ?", "Each square of the grid is $1$ cm wide. How many cm long is the altitude of triangle $ABC$ from vertex $A$?",
             n(h),
             [(n(base), "wrong-segment", ("Энэ бол $BC$ талын урт.", "That is the length of side $BC$.")),
              (n(off), "wrong-segment", ln), (n(off + base), "wrong-segment", ln)],
             (f"$BC$ талыг шулуун болгон үргэлжлүүлээд $A$-аас перпендикуляр буулгана. Перпендикулярын суурь гурвалжны гадна гарна. Нүдийг тоолбол өндөр ${h}$ см.",
              f"Extend $BC$ to a line and drop the perpendicular from $A$. Its foot falls outside the triangle. Counting squares, the altitude is ${h}$ cm."),
             ("$BC$ талыг хоёр тийш нь үргэлжлүүлж зураарай.", "Extend side $BC$ in both directions."),
             [f"Eq(Abs({a[j]} - {b[j]}), {h})"],
             plane(x=(0, 9), y=(0, 9), bare=True, paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@D.kind("figure", 1, [(15, 12, 8), (20, 15, 12), (10, 8, 6)])
def _(a, b, h):
    cosC = math.sqrt(1 - (h / b) ** 2)
    T = {"B": (0.0, 0.0), "C": (float(a), 0.0), "A": (a - b * cosC, float(h))}
    T["D"], T["E"] = (T["A"][0], 0.0), foot(T["B"], T["A"], T["C"])
    v = Q(a * h, b)
    near(dist(T["B"], T["E"]), v)
    assert 0 < T["D"][0] < a and a * cosC < b  # both feet on the sides
    return P(f"$AD$, $BE$ нь $ABC$ гурвалжны өндөр. $BC = {a}$, $AC = {b}$, $AD = {h}$ бол $BE$-г олоорой.",
             f"$AD$ and $BE$ are altitudes of triangle $ABC$. $BC = {a}$, $AC = {b}$ and $AD = {h}$. Find $BE$.",
             nd(v),
             [(nd(Q(b * h, a)), "wrong-pair", ("Өндөр бүрийг өөрийнх нь буусан талаар үржүүлнэ: $AD$-г $BC$-ээр, $BE$-г $AC$-ээр.", "Multiply each altitude by the side it falls on: $AD$ by $BC$ and $BE$ by $AC$.")),
              (n(h), "all-equal", ("Талууд өөр урттай тул өндрүүд ч өөр.", "The sides have different lengths, so the altitudes differ too.")),
              (nd(Q(a * h, 2)), "between", ("Энэ бол гурвалжны талбай.", "That is the area of the triangle.")),
              (nd(Q(a * h, 2 * b)), "one-half-only", ("$\\frac{1}{2}$-ийг зөвхөн нэг талд нь хэрэглэжээ.", "The $\\frac{1}{2}$ was used on one side only."))],
             (f"Талбайг хоёр янзаар бичвэл $\\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = \\frac{{1}}{{2}} \\cdot {b} \\cdot BE$. Эндээс $BE = {a * h} \\div {b} = {d(v)}$.",
              f"Write the area in two ways: $\\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = \\frac{{1}}{{2}} \\cdot {b} \\cdot BE$. Hence $BE = {a * h} \\div {b} = {d(v)}$."),
             ("Нэг гурвалжны талбайг хоёр өөр сууриар бичээрэй.", "Write the area of the triangle with two different bases."),
             [f"Eq({a}*{h}, {b}*Rational({v.p},{v.q}))"],
             fig(T, [*tri(), seg("A", "D", str(h)), seg("B", "E"), right("D", "A", "C"), right("E", "B", "C")], height=220))


@D.kind("figure", 2, [("h", 64, 62), ("h", 52, 70), ("a", 75, 58)])
def _(ask, a, b):
    T = by_angles(b, 180 - a - b)
    T["E"], T["F"] = foot(T["B"], T["A"], T["C"]), foot(T["C"], T["A"], T["B"])
    T["H"] = meet(T["B"], T["E"], T["C"], T["F"])
    near(angle(T["H"], T["B"], T["C"]), 180 - a)
    assert max(a, b, 180 - a - b) < 90
    g, u, gv, ans = ("\\angle A", "\\angle BHC", a, 180 - a) if ask == "h" else ("\\angle BHC", "\\angle A", 180 - a, a)
    mark = ang("A", "F", "E", deg(a)) if ask == "h" else ang("H", "B", "C", deg(180 - a))
    end = f"$180 - {gv} = {ans}$."
    return P(f"$ABC$ хурц өнцөгт гурвалжны $BE$, $CF$ өндрүүд $H$ цэгт огтлолцоно. ${g} = {gv}^\\circ$ бол ${u}$ хэдэн градус вэ?",
             f"The altitudes $BE$ and $CF$ of the acute triangle $ABC$ meet at $H$. ${g} = {gv}^\\circ$. How many degrees is ${u}$?",
             n(ans),
             [(n(gv), "all-equal", ("$\\angle A$ ба $\\angle BHC$ тэнцүү биш.", "$\\angle A$ and $\\angle BHC$ are not equal.")),
              (n(90 - a), "between", ("Энэ бол $\\angle ABE$. Дахиад нэг алхам үлдсэн.", "That is $\\angle ABE$. One more step is left.")),
              (n(90 + Q(a, 2)) if ask == "h" else n(2 * (gv - 90)), "wrong-centre", ("$\\angle BHC = 90^\\circ + \\frac{1}{2}\\angle A$ гэсэн дүрэм биссектрисүүдэд хамаарна. Энд өндрүүд байна.", "The rule $\\angle BHC = 90^\\circ + \\frac{1}{2}\\angle A$ belongs to angle bisectors. These are altitudes."))],
             ("$ABE$ тэгш өнцөгт гурвалжинд $\\angle ABE = 90^\\circ - \\angle A$. $BHF$ тэгш өнцөгт гурвалжинд $\\angle BHF = 90^\\circ - \\angle ABE = \\angle A$. $C$, $H$, $F$ нэг шулуун дээр тул $\\angle A$, $\\angle BHC$ нийлээд $180^\\circ$ болно. " + end,
              "In the right triangle $ABE$, $\\angle ABE = 90^\\circ - \\angle A$. In the right triangle $BHF$, $\\angle BHF = 90^\\circ - \\angle ABE = \\angle A$. $C$, $H$ and $F$ are on one line, so $\\angle A$ and $\\angle BHC$ add up to $180^\\circ$. " + end),
             ("$ABE$, $BHF$ хоёр тэгш өнцөгт гурвалжныг дараалан ашиглаарай.", "Use the right triangles $ABE$ and $BHF$ one after the other."),
             [f"Eq(180 - {gv}, {ans})"],
             fig(T, [*tri(), seg("B", "E"), seg("C", "F"), right("E", "B", "C"), right("F", "C", "B"), mark], height=250))


@D.kind("figure", 2, [((0, 0), (6, 0), (2, 4), (2, 2)), ((-4, -2), (3, -2), (1, 3), (1, 0)), ((0, 0), (4, 0), (-2, 6), (-2, -2))])
def _(a, b, c, h):
    dot = lambda p, q, r, s: (q[0] - p[0]) * (s[0] - r[0]) + (q[1] - p[1]) * (s[1] - r[1])
    assert dot(a, h, b, c) == dot(b, h, a, c) == dot(c, h, a, b) == 0
    O = circum({"A": a, "B": b, "C": c})
    o = tuple(Q(round(z * 2), 2) for z in O)
    near(o[0], O[0]), near(o[1], O[1])
    g = (Q(a[0] + b[0] + c[0], 3), Q(a[1] + b[1] + c[1], 3))
    xs, ys = [a[0], b[0], c[0], h[0], 0], [a[1], b[1], c[1], h[1], 0]
    v, side = ("A", "BC") if c[0] - b[0] == b[1] - c[1] else ("B", "AC")
    return P("Зурагт $ABC$ гурвалжныг өгөв. Өндрүүдийг агуулсан шулуунуудын огтлолцлын цэгийн координатыг бичээрэй.", "The figure shows triangle $ABC$. Write the coordinates of the point where the lines of its altitudes meet.",
             f"${pt(*h)}$",
             [(f"${pt(*g)}$", "wrong-centre", ("Энэ бол медиануудын огтлолцол.", "That is where the medians meet.")),
              (f"${pt(*o)}$", "wrong-centre", ("Энэ бол перпендикуляр биссектрисүүдийн огтлолцол. Өндөр оройгоос эхэлнэ.", "That is where the perpendicular bisectors meet. An altitude starts at a vertex.")),
              (f"${pt(c[0], a[1])}$", "between", ("Энэ бол зөвхөн $C$-ээс татсан өндрийн суурь.", "That is only the foot of the altitude from $C$."))],
             (f"$AB$ хэвтээ тул $C$-ээс татсан өндөр $x = {c[0]}$ босоо шулуун дээр байна. ${side}$ нүднүүдийн диагоналиар явах тул ${v}$-ээс татсан өндөр нөгөө диагоналийн дагуу явна. Тэд ${pt(*h)}$ цэгт огтлолцоно.".replace("$A$-ээс", "$A$-аас"),
              f"$AB$ is horizontal, so the altitude from $C$ lies on the vertical line $x = {c[0]}$. ${side}$ runs along the diagonals of the squares, so the altitude from ${v}$ runs along the other diagonals. They meet at ${pt(*h)}$."),
             (f"$C$ ба ${v}$ оройгоос татсан өндрүүдийг нүдээр зураарай.", f"Draw the altitudes from $C$ and ${v}$ using the squares."),
             [f"Eq(({h[0]}-({a[0]}))*({c[0]}-({b[0]})) + ({h[1]}-({a[1]}))*({c[1]}-({b[1]})), 0)", f"Eq(({h[0]}-({b[0]}))*({c[0]}-({a[0]})) + ({h[1]}-({b[1]}))*({c[1]}-({a[1]})), 0)"],
             plane(x=(min(xs) - 1, max(xs) + 1), y=(min(ys) - 2, max(ys) + 1), paths=[[a, b, c, a]], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@D.kind("explain", 2, [("HBC", "A", 54, 66), ("HAC", "B", 52, 68), ("HAB", "C", 66, 58)])
def _(t, v, b, c):
    T = by_angles(b, c)
    T |= {"D": foot(T["A"], T["B"], T["C"]), "E": foot(T["B"], T["A"], T["C"]), "F": foot(T["C"], T["A"], T["B"])}
    T["H"] = meet(T["A"], T["D"], T["B"], T["E"])
    x, y = t[1], t[2]
    ft = {"A": "D", "B": "E", "C": "F"}[v]
    abl = lambda z: f"${z}$-{'аас' if z == 'A' else 'ээс'}"
    return P(f"$ABC$ хурц өнцөгт гурвалжны $AD$, $BE$, $CF$ өндрүүд $H$ цэгт огтлолцоно. ${t}$ гурвалжны өндрүүдийг агуулсан шулуунууд аль цэгт огтлолцох вэ?",
             f"The altitudes $AD$, $BE$ and $CF$ of the acute triangle $ABC$ meet at $H$. At what point do the lines of the altitudes of triangle ${t}$ meet?",
             f"${v}$",
             [("$H$", "same-point", (f"$H$ нь $ABC$-ийн өндрүүдийн огтлолцол. ${t}$ бол өөр гурвалжин.", f"$H$ belongs to triangle $ABC$. Triangle ${t}$ is another triangle.")),
              (f"${ft}$", "between", (f"${ft}$ бол зөвхөн $H$-ээс татсан өндрийн суурь.", f"${ft}$ is only the foot of the altitude from $H$.")),
              (f"${x}$", "right-vertex", (f"Өндрүүд оройд огтлолцох нь тэгш өнцөгт гурвалжинд л болно. ${t}$ тийм биш.", f"Altitudes meet at a vertex only in a right triangle. Triangle ${t}$ is not one."))],
             (f"{abl(x)} ${y}H$ шулуунд татсан перпендикуляр ${x}{v}$ тал дээр, {abl(y)} ${x}H$ шулуунд татсан перпендикуляр ${y}{v}$ тал дээр байрлана. Энэ хоёр тал ${v}$ цэгт огтлолцоно.",
              f"The perpendicular from ${x}$ to the line ${y}H$ lies along side ${x}{v}$, and the perpendicular from ${y}$ to the line ${x}H$ lies along side ${y}{v}$. These two sides meet at ${v}$."),
             (f"${y}H$ шулуун $ABC$ гурвалжны аль талд перпендикуляр вэ?", f"To which side of triangle $ABC$ is the line ${y}H$ perpendicular?"),
             ["Eq((5 - 14)*5 + 12*Rational(45,12), 0)", "Eq(5*(5 - 14) + 12*Rational(45,12), 0)"],  # A(5, 12), B(0, 0), C(14, 0), H(5, 45/12): BH is perpendicular to AC, CH to AB
             fig(T, [*tri(), seg("A", "D"), seg("B", "E"), seg("C", "F"), right("D", "A", "C"), right("E", "B", "C"), right("F", "C", "B")], height=250))


@D.kind("reverse", 3, [(6, 4, 25), (8, 6, 28), (9, 12, 35)])
def _(ha, hb, s):
    a = Q(s * hb, ha + hb)
    b = s - a
    assert a.q == 1 and a * ha == b * hb and ha <= b and hb <= a  # sin C = ha/b is at most 1
    v = a * ha / 2
    return P(f"$ABC$ гурвалжны $BC$ талд буусан өндөр ${ha}$, $AC$ талд буусан өндөр ${hb}$. $BC + AC = {s}$ бол гурвалжны талбайг олоорой.",
             f"In triangle $ABC$ the altitude to side $BC$ is ${ha}$ and the altitude to side $AC$ is ${hb}$. $BC + AC = {s}$. Find the area of the triangle.",
             n(v),
             [(n(2 * v), "half-missed"),
              (n(a), "between", ("Энэ бол $BC$ талын урт. Талбайг асуусан.", "That is the length of $BC$. The question asks for the area.")),
              (n(b), "between", ("Энэ бол $AC$ талын урт. Талбайг асуусан.", "That is the length of $AC$. The question asks for the area."))],
             (f"$BC = a$ гэвэл $AC = {s} - a$. Талбайг хоёр янзаар бичвэл ${ha}a = {hb}({s} - a)$, ${ha + hb}a = {hb * s}$, $a = {rat(a)}$. Талбай нь $\\frac{{1}}{{2}} \\cdot {rat(a)} \\cdot {ha} = {rat(v)}$.",
              f"Let $BC = a$, so $AC = {s} - a$. Writing the area in two ways gives ${ha}a = {hb}({s} - a)$, ${ha + hb}a = {hb * s}$, $a = {rat(a)}$. The area is $\\frac{{1}}{{2}} \\cdot {rat(a)} \\cdot {ha} = {rat(v)}$."),
             ("Талбайг хоёр өндрөөр нь бичээд тэнцүүлээрэй.", "Write the area with each altitude and set the two equal."),
             [f"Eq({a}*{ha}, {b}*{hb})", f"Eq({a} + {b}, {s})", f"Eq(Rational({a}*{ha},2), {v})"])


@D.kind("figure", 3, [(70, 40), (74, 38), (46, 74)])
def _(b, c):
    T = by_angles(b, c)
    a = 180 - b - c
    ab, ac = dist(T["A"], T["B"]), dist(T["A"], T["C"])
    T["D"], T["L"] = foot(T["A"], T["B"], T["C"]), along(T["B"], T["C"], ab / (ab + ac))
    ans, h = Q(abs(b - c), 2), Q(a, 2)
    near(angle(T["A"], T["D"], T["L"]), ans)
    near(angle(T["A"], T["B"], T["L"]), h)
    v, q = ("B", b) if b > c else ("C", c)
    return P(f"$ABC$ гурвалжны $AD$ нь өндөр, $AL$ нь биссектрис. $\\angle B = {b}^\\circ$, $\\angle C = {c}^\\circ$ бол $\\angle DAL$ хэдэн градус вэ?",
             f"In triangle $ABC$, $AD$ is an altitude and $AL$ is an angle bisector. $\\angle B = {b}^\\circ$ and $\\angle C = {c}^\\circ$. How many degrees is $\\angle DAL$?",
             n(ans),
             [(n(h), "between", (f"Энэ бол $\\angle {v}AL$. Түүнээс $\\angle {v}AD$-г хасна.", f"That is $\\angle {v}AL$. Take $\\angle {v}AD$ away from it.")),
              (n(90 - q), "between", (f"Энэ бол $\\angle {v}AD$. $\\angle {v}AL$-ийг бас олоорой.", f"That is $\\angle {v}AD$. Find $\\angle {v}AL$ as well.")),
              (n(abs(b - c)), "not-halved", ("Хоёр дахин их гарчээ. Биссектрис $\\angle A$-г хагасална.", "This is twice too much. The bisector halves $\\angle A$.")),
              (n(0), "same-line", ("Өндөр, биссектрис хоёр зөвхөн $AB = AC$ үед давхцана.", "The altitude and the bisector coincide only when $AB = AC$."))],
             (f"$\\angle A = 180 - {b} - {c} = {a}^\\circ$, $\\angle {v}AL = {rat(h)}^\\circ$. $A{v}D$ тэгш өнцөгт гурвалжинд $\\angle {v}AD = 90 - {q} = {90 - q}^\\circ$. $\\angle DAL = {rat(h)} - {90 - q} = {rat(ans)}^\\circ$.",
              f"$\\angle A = 180 - {b} - {c} = {a}^\\circ$ and $\\angle {v}AL = {rat(h)}^\\circ$. In the right triangle $A{v}D$, $\\angle {v}AD = 90 - {q} = {90 - q}^\\circ$. $\\angle DAL = {rat(h)} - {90 - q} = {rat(ans)}^\\circ$."),
             (f"$\\angle {v}AL$ ба $\\angle {v}AD$-г тус тусад нь олоорой.", f"Find $\\angle {v}AL$ and $\\angle {v}AD$ separately."),
             [f"Eq(Rational(180 - {b} - {c}, 2) - (90 - {q}), {ans})"],
             fig(T, [*tri(), seg("A", "D"), seg("A", "L", dashed=True), right("D", "A", "L"), ang("B", "A", "C", deg(b)), ang("C", "A", "B", deg(c))], height=250))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Дундаж шугам", "Midsegments"),
          ("Хоёр талын дундаж цэгийг холбосон хэрчмийг хайгаарай.", "Look for a segment that joins the midpoints of two sides."),
          ("Дундаж шугамын урт ба параллель чанарыг урт, өнцөг, периметрт хэрэглэх.", "Use the length and the direction of a midsegment for lengths, angles and perimeters."),
          ("$M$, $N$ нь $AB$, $AC$-ийн дундаж цэг бол $MN \\parallel BC$, $MN = \\frac{1}{2}BC$.", "If $M$ and $N$ are the midpoints of $AB$ and $AC$, then $MN \\parallel BC$ and $MN = \\frac{1}{2}BC$."))


@E_.kind("modelling", 1, [(46,), (38,), (55,)])
def _(m):
    pts = {"A": (0, 0), "B": (10, 0), "C": (4.2, -7.5), "o_": (5, 0.3)}
    pts["M"], pts["N"] = mid(pts["A"], pts["C"]), mid(pts["B"], pts["C"])
    return P(f"Нуурын хоёр эрэг дээр ургасан $A$, $B$ модны хоорондох зайг шууд хэмжих боломжгүй. $C$ цэгээс $A$, $B$ хүртэлх шулуун замуудын яг дунд $M$, $N$ гадас зоож хэмжихэд $MN = {m}$ м байв. $AB$ хэдэн метр вэ?",
             f"The distance between the trees $A$ and $B$ on opposite shores of a lake cannot be measured directly. Pegs $M$ and $N$ are placed exactly halfway along the straight paths from $C$ to $A$ and $B$, and $MN = {m}$ m. How many metres is $AB$?",
             n(2 * m),
             [(nd(Q(m, 2)), "ratio-reversed", ("Дундаж шугам нь богино нь. $AB$ түүнээс урт.", "The midsegment is the shorter one. $AB$ is longer.")),
              (n(m), "all-equal", ("$MN$ нь $AB$-тэй параллель боловч тэнцүү биш.", "$MN$ is parallel to $AB$ but not equal to it.")),
              (n(3 * m), "wrong-centre", ("Гурав дахин гэдэг нь медиан, хүндийн төвд хамаарна.", "Three times belongs to a median and the centroid."))],
             (f"$MN$ нь $ABC$ гурвалжны дундаж шугам тул $AB = 2 \\cdot MN = 2 \\cdot {m} = {2 * m}$ м.", f"$MN$ is a midsegment of triangle $ABC$, so $AB = 2 \\cdot MN = 2 \\cdot {m} = {2 * m}$ m."),
             ("$MN$ хэрчмийг $ABC$ гурвалжинд юу гэж нэрлэдэг вэ?", "What is the segment $MN$ called in triangle $ABC$?"),
             [f"Eq(Rational({2 * m},2), {m})"],
             fig(pts, [circle("o_", 4.4, ry=1.5, fill=True), seg("A", "M", ticks=1), seg("M", "C", ticks=1), seg("B", "N", ticks=2), seg("N", "C", ticks=2), seg("M", "N"), seg("A", "B", dashed=True)], height=220))


@E_.kind("figure", 1, [(62, 50), (71, 43), (54, 80)])
def _(m, a):
    c = 180 - m - a
    T = by_angles(m, c)
    T["M"], T["N"] = mid(T["A"], T["B"]), mid(T["A"], T["C"])
    near(angle(T["M"], T["A"], T["N"]), m)
    return P(f"$M$, $N$ нь $ABC$ гурвалжны $AB$, $AC$ талын дундаж цэгүүд. $\\angle AMN = {m}^\\circ$, $\\angle A = {a}^\\circ$ бол $\\angle C$ хэдэн градус вэ?",
             f"$M$ and $N$ are the midpoints of sides $AB$ and $AC$ of triangle $ABC$. $\\angle AMN = {m}^\\circ$ and $\\angle A = {a}^\\circ$. How many degrees is $\\angle C$?",
             n(c),
             [(n(m), "wrong-angle", ("$\\angle AMN$ нь $\\angle C$-тэй биш, $\\angle B$-тэй харгалзана.", "$\\angle AMN$ corresponds to $\\angle B$, not to $\\angle C$.")),
              (n(180 - c), "wrong-angle", ("Энэ бол $\\angle MNC$. $\\angle C$-тэй нийлээд $180^\\circ$ болно.", "That is $\\angle MNC$. Together with $\\angle C$ it makes $180^\\circ$.")),
              (n(180 - m), "wrong-angle", ("Энэ бол $\\angle BMN$. $\\angle A$-г бас ашиглаарай.", "That is $\\angle BMN$. Use $\\angle A$ as well."))],
             (f"$MN$ дундаж шугам тул $MN \\parallel BC$. Харгалзах өнцгүүд тэнцүү: $\\angle B = \\angle AMN = {m}^\\circ$. $\\angle C = 180 - {a} - {m} = {c}^\\circ$.",
              f"$MN$ is a midsegment, so $MN \\parallel BC$. Corresponding angles are equal: $\\angle B = \\angle AMN = {m}^\\circ$. $\\angle C = 180 - {a} - {m} = {c}^\\circ$."),
             ("$MN$, $BC$ хоёр шулуун ямар байрлалтай вэ?", "How do the lines $MN$ and $BC$ lie?"),
             [f"Eq(180 - {a} - {m}, {c})"],
             fig(T, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("A", "N", ticks=2), seg("N", "C", ticks=2), seg("B", "C"), seg("M", "N"), ang("M", "A", "N", deg(m)), ang("A", "B", "C", deg(a))], height=250))


@E_.kind("figure", 2, [(18, 4, 15, 16), (22, 3, 18, 14), (16, 5, 13, 15)])
def _(a, mk, b, c):
    T = sss(a, b, c)
    T["M"], T["N"], T["D"] = mid(T["A"], T["B"]), mid(T["A"], T["C"]), (2.0 * mk, 0.0)
    T["K"] = meet(T["A"], T["D"], T["M"], T["N"])
    near(dist(T["M"], T["K"]), mk)
    dc = a - 2 * mk
    return P(f"$M$, $N$ нь $AB$, $AC$ талын дундаж цэгүүд, $D$ цэг $BC$ тал дээр оршино. $AD$ хэрчим $MN$-ийг $K$ цэгт огтолно. $BC = {a}$, $MK = {mk}$ бол $DC$-г олоорой.",
             f"$M$ and $N$ are the midpoints of $AB$ and $AC$, and $D$ is a point on side $BC$. The segment $AD$ meets $MN$ at $K$. $BC = {a}$ and $MK = {mk}$. Find $DC$.",
             n(dc),
             [(n(2 * mk), "between", ("Энэ бол $BD$. $BC$-ээс хасах үлдлээ.", "That is $BD$. It still has to be taken from $BC$.")),
              (n(Q(a, 2) - mk), "not-doubled", ("Энэ бол $KN$. $DC$ түүнээс хоёр дахин урт.", "That is $KN$. $DC$ is twice as long.")),
              (n(a - mk), "not-doubled", ("$MK$-г $BC$-ээс шууд хасаж болохгүй. Эхлээд $BD$-г олоорой.", "$MK$ cannot be taken straight from $BC$. Find $BD$ first."))],
             (f"$ABC$ гурвалжинд $MN = {a} \\div 2 = {a // 2}$, $MN \\parallel BC$. $MN$ нь $A$-аас $BC$ хүрэх хэрчим бүрийг хагасалдаг тул $K$ нь $AD$-ийн дундаж цэг, $MK$ нь $ABD$ гурвалжны дундаж шугам: $BD = 2 \\cdot {mk} = {2 * mk}$. $DC = {a} - {2 * mk} = {dc}$.",
              f"In triangle $ABC$, $MN = {a} \\div 2 = {a // 2}$ and $MN \\parallel BC$. $MN$ halves every segment from $A$ to $BC$, so $K$ is the midpoint of $AD$ and $MK$ is a midsegment of triangle $ABD$: $BD = 2 \\cdot {mk} = {2 * mk}$. $DC = {a} - {2 * mk} = {dc}$."),
             ("$MK$ хэрчим $ABD$ гурвалжны хувьд юу болохыг бодоорой.", "Think about what $MK$ is for triangle $ABD$."),
             [f"Eq({a} - 2*{mk}, {dc})", f"Eq(2*(Rational({a},2) - {mk}), {dc})"],
             fig(T, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("A", "N", ticks=2), seg("N", "C", ticks=2), seg("B", "C"), seg("M", "N"), seg("A", "D")], height=230))


@E_.kind("multi-step", 2, [("abc", 26, 11, 12), ("abc", 34, 15, 16), ("bc", 27, 17, 13)])
def _(ask, p, a, c):
    T = sss(a, p - c, c)
    T["M"], T["K"], T["N"] = mid(T["A"], T["B"]), mid(T["B"], T["C"]), mid(T["A"], T["C"])
    near(sum(dist(T[x], T[y]) for x, y in ("AM", "MK", "KN", "NA")), p)
    pre = ("$M$, $K$, $N$ нь $ABC$ гурвалжны $AB$, $BC$, $AC$ талын дундаж цэгүүд. ", "$M$, $K$ and $N$ are the midpoints of sides $AB$, $BC$ and $AC$ of triangle $ABC$. ")
    if ask == "abc":
        st = (pre[0] + f"$AMKN$ дөрвөн өнцөгтийн периметр ${p}$, $BC = {a}$ бол $ABC$ гурвалжны периметрийг олоорой.", pre[1] + f"The quadrilateral $AMKN$ has perimeter ${p}$ and $BC = {a}$. Find the perimeter of triangle $ABC$.")
        ans, end = p + a, f"${p} + {a} = {p + a}$."
        w = [(n(2 * p + a), "ratio-reversed", ("$AMKN$-ийн периметр $AB + AC$-ийн хагас биш, бүтэн нийлбэр.", "The perimeter of $AMKN$ is the whole of $AB + AC$, not half of it.")),
             (n(p), "one-side-only", ("Энэ бол $AB + AC$. $BC$-г нэмээрэй.", "That is $AB + AC$. Add $BC$.")),
             (n(2 * p), "ratio-reversed", ("$AMKN$ дундаж шугамын гурвалжин биш тул хоёр дахин авахгүй.", "$AMKN$ is not the midsegment triangle, so the perimeter does not double."))]
    else:
        st = (pre[0] + f"$ABC$ гурвалжны периметр ${p + a}$, $AMKN$ дөрвөн өнцөгтийн периметр ${p}$ бол $BC$ талыг олоорой.", pre[1] + f"Triangle $ABC$ has perimeter ${p + a}$ and the quadrilateral $AMKN$ has perimeter ${p}$. Find side $BC$.")
        ans, end = a, f"$BC = {p + a} - {p} = {a}$."
        w = [(n(Q(a, 2)), "halved", ("Энэ бол $MN$ дундаж шугамын урт.", "That is the length of the midsegment $MN$.")),
             (n(2 * a), "ratio-reversed", ("Зөрүүг хоёр дахин авах шаардлагагүй.", "The difference does not have to be doubled.")),
             (n(Q(p, 2)), "between", ("Энэ бол $AM + MK$.", "That is $AM + MK$."))]
    return P(*st, n(ans), w,
             (f"$MK = \\frac{{1}}{{2}}AC = AN$, $KN = \\frac{{1}}{{2}}AB = AM$. $AMKN$-ийн периметр нь $2AM + 2AN = AB + AC = {p}$. {end}",
              f"$MK = \\frac{{1}}{{2}}AC = AN$ and $KN = \\frac{{1}}{{2}}AB = AM$. The perimeter of $AMKN$ is $2AM + 2AN = AB + AC = {p}$. {end}"),
             ("$MK$, $KN$ хоёр аль талуудтай параллель вэ?", "To which sides are $MK$ and $KN$ parallel?"), [f"Eq({p} + {a}, {p + a})"],
             fig(T, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("A", "N", ticks=2), seg("N", "C", ticks=2), seg("B", "K", ticks=3), seg("K", "C", ticks=3), seg("M", "K", color="accent"), seg("K", "N", color="accent")], height=230))


@E_.kind("find-the-mistake", 2, [(5, 7, 10, 8), (4, 9, 14, 10), (9, 5, 12, 8)])
def _(an, nc, a, c):
    T = sss(a, an + nc, c)
    T["M"], T["N"] = mid(T["A"], T["B"]), along(T["A"], T["C"], an / (an + nc))
    v, half = Q(abs(nc - an), 2), Q(an + nc, 2)
    return P(f"Зурагт $AM = MB$, $AN = {an}$, $NC = {nc}$, $BC = {a}$. Тэмүүлэн «$MN$ дундаж шугам тул $MN = {a} \\div 2 = {a // 2}$» гэж алдаатай дүгнэв. Түүний үндэслэл зөв болохын тулд $N$ цэгийг $AC$ талын дагуу хэдэн нэгж шилжүүлэх ёстой вэ?",
             f"In the figure $AM = MB$, $AN = {an}$, $NC = {nc}$ and $BC = {a}$. Temuulen wrongly concluded: “$MN$ is a midsegment, so $MN = {a} \\div 2 = {a // 2}$”. How many units must the point $N$ be moved along $AC$ to make this reasoning correct?",
             nd(v),
             [(n(2 * v), "not-halved", ("$N$-ийг ингэж шилжүүлбэл $AN$ ба $NC$ байраа солино. Зөрүүг хагаслаарай.", "Moving $N$ this far only swaps $AN$ and $NC$. Halve the difference.")),
              (nd(half), "between", ("Энэ бол $AC$-ийн хагас. $N$ одоо хаана байгааг тооцоорой.", "That is half of $AC$. Take into account where $N$ is now.")),
              (n(0), "midsegment-assumed", ("$AN \\ne NC$ тул $N$ дундаж цэг биш.", "$AN \\ne NC$, so $N$ is not a midpoint."))],
             (f"$N$ нь $AC$-ийн дундаж цэг биш. $AC = {an} + {nc} = {an + nc}$ тул дундаж цэг нь $A$-аас ${d(half)}$ нэгж зайтай. $AN = {an}$ учир $N$-ийг ${d(v)}$ нэгж шилжүүлбэл $AN = NC$ болно.",
              f"$N$ is not the midpoint of $AC$. $AC = {an} + {nc} = {an + nc}$, so the midpoint is ${d(half)}$ units from $A$. As $AN = {an}$, moving $N$ by ${d(v)}$ unit{'' if v == 1 else 's'} makes $AN = NC$."),
             ("Дундаж шугам хоёр талын ямар цэгүүдийг холбодог вэ?", "Which points of two sides does a midsegment join?"),
             [f"Eq(Abs(Rational({an} + {nc}, 2) - {an}), Rational({v.p},{v.q}))"],
             fig(T, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("A", "N", str(an)), seg("N", "C", str(nc)), seg("B", "C", str(a)), seg("M", "N", color="accent")], height=220))


@E_.kind("figure", 3, [("p", 12, 15, .4, .35, 75), ("p", 9, 16, .45, .4, 100), ("d", 13, 17, .35, .45, 80)])
def _(ask, p, q, s, t, w_):
    u = (math.cos(rad(w_)), math.sin(rad(w_)))
    T = {"A": (-p * s, 0.0), "C": (p * (1 - s), 0.0), "B": (-q * t * u[0], -q * t * u[1]), "D": (q * (1 - t) * u[0], q * (1 - t) * u[1])}
    near(dist(T["B"], T["D"]), q)
    T |= {"K": mid(T["A"], T["B"]), "L": mid(T["B"], T["C"]), "M": mid(T["C"], T["D"]), "N": mid(T["D"], T["A"])}
    near(sum(dist(T[x], T[y]) for x, y in ("KL", "LM", "MN", "NK")), p + q)
    pre = ("$K$, $L$, $M$, $N$ нь $ABCD$ дөрвөн өнцөгтийн талуудын дундаж цэгүүд. ", "$K$, $L$, $M$ and $N$ are the midpoints of the sides of the quadrilateral $ABCD$. ")
    if ask == "p":
        st = (pre[0] + f"$AC = {p}$, $BD = {q}$ бол $KLMN$ дөрвөн өнцөгтийн периметрийг олоорой.", pre[1] + f"$AC = {p}$ and $BD = {q}$. Find the perimeter of the quadrilateral $KLMN$.")
        ans, end = p + q, f"${p} + {q} = {p + q}$."
        w = [(n(Q(p + q, 2)), "half-missed", ("Энэ бол зөвхөн $KL + LM$. Нөгөө хоёр тал ч ийм урттай.", "That is only $KL + LM$. The other two sides are just as long.")),
             (n(2 * (p + q)), "ratio-reversed", ("Тал бүр диагональтай тэнцүү биш, диагоналийн хагас.", "Each side is half a diagonal, not a whole one.")),
             (n(p * q), "multiplied", ("Уртуудыг үржүүлэхгүй, нэмнэ.", "Lengths are added here, not multiplied."))]
    else:
        st = (pre[0] + f"$KLMN$ дөрвөн өнцөгтийн периметр ${p + q}$, $AC = {p}$ бол $BD$-г олоорой.", pre[1] + f"The quadrilateral $KLMN$ has perimeter ${p + q}$ and $AC = {p}$. Find $BD$.")
        ans, end = q, f"$BD = {p + q} - {p} = {q}$."
        w = [(n(Q(q, 2)), "not-doubled", ("Энэ бол $LM$. $BD$ түүнээс хоёр дахин урт.", "That is $LM$. $BD$ is twice as long.")),
             (n(p + q - Q(p, 2)), "one-side-only", ("$KL$, $MN$ хоёул $AC$-ийн хагас. Хоёуланг нь хасна.", "$KL$ and $MN$ are both half of $AC$. Take both away.")),
             (n(2 * q), "ratio-reversed", ("Илүү нэг удаа хоёр дахин авчээ.", "It was doubled once too often."))]
    return P(*st, n(ans), w,
             (f"$AC$ диагональ татвал $KL$, $MN$ нь $ABC$, $ACD$ гурвалжнуудын дундаж шугам: $KL = MN = \\frac{{1}}{{2}}AC$. Үүнтэй адил $LM = NK = \\frac{{1}}{{2}}BD$. $KLMN$-ийн периметр нь $AC + BD$. {end}",
              f"Draw the diagonal $AC$: $KL$ and $MN$ are midsegments of triangles $ABC$ and $ACD$, so $KL = MN = \\frac{{1}}{{2}}AC$. In the same way $LM = NK = \\frac{{1}}{{2}}BD$. The perimeter of $KLMN$ is $AC + BD$. {end}"),
             ("Диагональ дөрвөн өнцөгтийг хоёр гурвалжинд хуваана.", "A diagonal cuts the quadrilateral into two triangles."),
             [f"Eq(2*Rational({p},2) + 2*Rational({q},2), {p + q})"],
             fig(T, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "C", dashed=True), seg("B", "D", dashed=True), *[seg(x, y, color="accent") for x, y in ("KL", "LM", "MN", "NK")]], height=250))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Нэг гурвалжин доторх тэнцэтгэл биш", "Inequalities in one triangle"),
          ("Тал бүрийг эсрэг орших өнцөгтэй нь хослуулаарай.", "Pair every side with the angle opposite to it."),
          ("Тал ба өнцгийг эрэмбэлэх, боломжит урт, периметр, өнцгийн мужийг олох.", "Order sides and angles, and find the possible range of a length, a perimeter or an angle."),
          ("Том өнцгийн эсрэг урт тал. Талууд $a$, $b$, $x$ бол $|a - b| < x < a + b$.", "The longer side is opposite the larger angle. For sides $a$, $b$ and $x$, $|a - b| < x < a + b$."))


@F_.kind("figure", 1, [("A", 52, "B", 71), ("A", 48, "C", 75), ("B", 95, "C", 38)])
def _(u, a, v, b):
    r = ({"A", "B", "C"} - {u, v}).pop()
    G_ = {u: a, v: b, r: 180 - a - b}
    op = {"A": "BC", "B": "AC", "C": "AB"}
    o = sorted(G_, key=G_.get)
    ch = lambda z: "$" + " < ".join(op[k] for k in z) + "$"
    inc = " < ".join(f"{G_[k]}^\\circ" for k in o)
    return P(f"$ABC$ гурвалжны $\\angle {u} = {a}^\\circ$, $\\angle {v} = {b}^\\circ$. Гурван талыг богиноос нь урт руу нь $<$ тэмдгээр холбож бичээрэй.",
             f"In triangle $ABC$, $\\angle {u} = {a}^\\circ$ and $\\angle {v} = {b}^\\circ$. Write the three sides in order from shortest to longest, joined by the sign $<$.",
             ch(o),
             [(ch(o[::-1]), "wrong-way", ("Дараалал эсрэгээрээ байна. Том өнцгийн эсрэг урт тал байрлана.", "The order is reversed. The longer side is opposite the larger angle.")),
              (ch([o[1], o[0], o[2]]), "wrong-angle", ("Хоёр богино талын байрыг сольжээ. Гурав дахь өнцгийг шалгаарай.", "The two shorter sides are swapped. Check the third angle.")),
              (ch([o[0], o[2], o[1]]), "wrong-angle", ("Хоёр урт талын байрыг сольжээ. Гурав дахь өнцгийг шалгаарай.", "The two longer sides are swapped. Check the third angle."))],
             (f"$\\angle {r} = 180 - {a} - {b} = {G_[r]}^\\circ$. Өнцгүүд өсөх дарааллаар: ${inc}$. Эсрэг талууд нь мөн энэ дарааллаар: {ch(o)}.",
              f"$\\angle {r} = 180 - {a} - {b} = {G_[r]}^\\circ$. The angles in increasing order are ${inc}$. The opposite sides follow the same order: {ch(o)}."),
             ("Гурав дахь өнцгийг олоод өнцөг бүрийн эсрэг талыг бичээрэй.", "Find the third angle and write down the side opposite each angle."),
             [f"Eq({a} + {b} + {G_[r]}, 180)", f"{G_[o[0]]} < {G_[o[1]]}", f"{G_[o[1]]} < {G_[o[2]]}"],
             fig(by_angles(G_["B"], G_["C"]), [*tri(), *[ang(k, *[z for z in "ABC" if z != k], deg(G_[k])) for k in (u, v)]], height=220))


@F_.kind("reverse", 2, [(7, 11), (5, 12), (8, 8)])
def _(a, b):
    s, lo, hi = a + b, 2 * max(a, b), 2 * (a + b)
    third = (f"${s} < P < {hi}$", "difference-forgotten", ("Доод хязгаарт гурав дахь талыг тэг гэж үзжээ. Тэр тал нөгөө хоёрын ялгавраас их.", "The lower end takes the third side as zero. It must be larger than the difference of the other two."))
    return P(f"Гурвалжны хоёр талын урт ${a}$ ба ${b}$. Периметр $P$ ямар утга авч болох вэ? Хариуг давхар тэнцэтгэл бишээр бичээрэй.",
             f"Two sides of a triangle have lengths ${a}$ and ${b}$. What values can the perimeter $P$ take? Write a double inequality.",
             f"${lo} < P < {hi}$",
             [(f"${b - a} < P < {s}$", "between", ("Энэ бол гурав дахь талын муж. Мэдэгдэж байгаа хоёр талыг нэмээрэй.", "That is the range of the third side. Add the two known sides.")),
              *([third] if a != b else []),
              (f"${lo} \\le P \\le {hi}$", "equality-allowed", ("Хязгаарын утгад гурвалжин хавтгайрч хэрчим болно.", "At the end values the triangle collapses into a segment.")),
              (f"$P < {hi}$", "one-side-only", ("Доод хязгаар бас бий.", "There is a lower end too."))],
             (f"Гурав дахь талыг $x$ гэвэл ${b - a} < x < {s}$. $P = x + {s}$ тул хоёр хязгаарт {W(s, 'acc')} нэмнэ: ${lo} < P < {hi}$.",
              f"Let $x$ be the third side: ${b - a} < x < {s}$. Since $P = x + {s}$, add ${s}$ to both ends: ${lo} < P < {hi}$."),
             ("Эхлээд гурав дахь талын мужийг олоорой.", "Find the range of the third side first."),
             [f"Eq(Abs({a} - {b}) + {a} + {b}, {lo})", f"Eq(2*({a} + {b}), {hi})"])


@F_.kind("compare", 2, [("in",), ("out",), ("ext",)])
def _(k):
    h, w, x_ = 7.0, 3.6, 1.2 if k == "in" else 7.6
    T = {"A": (0, h), "B": (-w, 0), "C": (w, 0), "D": (x_, 0)}
    objs = [seg("A", "B", ticks=1), seg("A", "C", ticks=1), seg("B", "C" if k == "in" else "D"), seg("A", "D")]
    where = ("$D$ цэг $BC$ тал дээр, түүний төгсгөлүүдээс өөр газар оршино", "$D$ is a point on side $BC$, not at its ends") if k == "in" else ("$D$ цэг $BC$ талын $C$-ээс цаашх үргэлжлэл дээр оршино", "$D$ lies on side $BC$ extended beyond $C$")
    x, y = {"in": ("AD", "AC"), "out": ("AC", "AD"), "ext": ("CD", "AD")}[k]
    p, q = sorted((x, y))
    assert dist(T[x[0]], T[x[1]]) < dist(T[y[0]], T[y[1]])
    if k == "in":
        why = ("$\\angle ADC$ нь $ABD$ гурвалжны гадаад өнцөг тул $\\angle ADC > \\angle B = \\angle C$. $ADC$ гурвалжинд $\\angle ADC$-ийн эсрэг $AC$, $\\angle C$-ийн эсрэг $AD$ тал байна. Иймд $AD < AC$.",
               "$\\angle ADC$ is an exterior angle of triangle $ABD$, so $\\angle ADC > \\angle B = \\angle C$. In triangle $ADC$, $AC$ is opposite $\\angle ADC$ and $AD$ is opposite $\\angle C$. So $AD < AC$.")
    else:
        why = (f"Адил хажуут гурвалжны суурийн $\\angle ACB$ хурц тул $\\angle ACD$ мохоо. $ACD$ гурвалжинд мохоо өнцгийн эсрэг $AD$ тал хамгийн урт нь. Иймд ${x} < {y}$.",
               f"The base angle $\\angle ACB$ of an isosceles triangle is acute, so $\\angle ACD$ is obtuse. In triangle $ACD$ the side $AD$ opposite the obtuse angle is the longest. So ${x} < {y}$.")
    sq = {"AD": f"(49 + Rational({round(x_ * 10)},10)**2)", "AC": "(49 + Rational(36,10)**2)", "CD": f"Rational({round((x_ - w) * 10)},10)**2"}
    return P(f"$ABC$ гурвалжны $AB = AC$, {where[0]}. ${p}$, ${q}$ хэрчмүүдийн аль нь урт вэ? Хариуг тэнцэтгэл бишээр бичээрэй.", f"In triangle $ABC$, $AB = AC$, and {where[1]}. Which is longer, ${p}$ or ${q}$? Write the answer as an inequality.",
             f"${x} < {y}$",
             [(f"${y} < {x}$", "wrong-way", ("Эсрэгээр байна. Аль тал нь том өнцгийн эсрэг байгааг хараарай.", "It is the other way round. See which side is opposite the larger angle.")),
              (f"${x} = {y}$", "all-equal", ("Энэ хоёр талын эсрэг өнцгүүд тэнцүү биш.", "The angles opposite these two sides are not equal.")),
              (("Харьцуулах боломжгүй", "Cannot be compared"), "not-enough", ("$ACD$ гурвалжны өнцгүүдийг харьцуулахад хангалттай.", "Comparing the angles of triangle $ACD$ is enough."))],
             why, ("Хоёр хэрчим хоёул $ACD$ гурвалжны тал. Тэдний эсрэг өнцгүүдийг харьцуулаарай.", "Both segments are sides of triangle $ACD$. Compare the angles opposite to them."), [f"{sq[x]} < {sq[y]}"],
             fig(T, objs, height=220))


@F_.kind("modelling", 2, [(12, 30, 10), (9, 25, 7), (15, 14, 8)])
def _(a, b, c):
    hi = a + b + c
    lo = max(0, 2 * max(a, b, c) - hi)
    far = (f"Шулуун явбал хамгийн хол очно: ${a} + {b} + {c} = {hi}$ м. ", f"The robot ends farthest when it goes straight on: ${a} + {b} + {c} = {hi}$ m. ")
    if lo:
        tail = (f"Хоёр удаа буцаж эргэвэл хамгийн ойр зогсоно. Дунд хэсэг нь бусад хоёрын нийлбэрээс урт тул зай ${b} - {a} - {c} = {lo}$ м.", f"It ends nearest when it turns back both times. The middle part is longer than the other two together, so the distance is ${b} - {a} - {c} = {lo}$ m.")
        w = [(f"${pt(b - a, hi)}$", "one-difference", ("Зөвхөн эхний хоёр хэсгийг тооцжээ. Сүүлийн хэсгээр эхлэл рүүгээ бүр ойртож болно.", "Only the first two parts were used. The last part can bring the robot even nearer.")),
             (f"${pt(0, hi)}$", "always-closes", ("Дунд хэсэг бусад хоёрын нийлбэрээс урт тул робот эхлэл дээрээ буцаж ирж чадахгүй.", "The middle part is longer than the other two together, so the robot cannot get back to its start."))]
    else:
        tail = (f"${a} < {b} + {c}$ тул гурван хэсгээр гурвалжин битүүрч болно. Тэгвэл робот эхэлсэн цэгтээ ирэх тул хамгийн бага зай ${lo}$ м.", f"As ${a} < {b} + {c}$, the three parts can close up into a triangle. The robot is then back at its start, so the smallest distance is ${lo}$ m.")
        w = [(f"${pt(b + c - a, hi)}$", "one-difference", ("Гурван хэсэг нэг шулуун дээр байх албагүй. Гурвалжин битүүрч чадах эсэхийг шалгаарай.", "The three parts need not lie on one line. Check whether they can close up into a triangle.")),
             (f"${pt(a - b, hi)}$", "one-difference", ("Зөвхөн эхний хоёр хэсгийг тооцжээ. Сүүлийн хэсгээр эхлэл рүүгээ бүр ойртож болно.", "Only the first two parts were used. The last part can bring the robot even nearer."))]
    return P(f"Робот ${a}$ м яваад эргэж, ${b}$ м яваад дахин эргэж, ${c}$ м яваад зогсов. Эргэх бүрдээ ямар ч өнцгөөр эргэж болно, шулуун үргэлжлүүлж ч болно. Эхэлсэн цэгээс зогссон цэг хүртэлх зайн хамгийн бага ба хамгийн их утгыг (метрээр) энэ дарааллаар $(a,\\ b)$ хос болгон бичээрэй.",
             f"A robot goes ${a}$ m, turns, goes ${b}$ m, turns again, goes ${c}$ m and stops. Each turn can be through any angle, and it may also go straight on. Write the smallest and the largest possible distance (in metres) from its start to its end, in this order, as a pair $(a,\\ b)$.",
             f"${pt(lo, hi)}$",
             [*w, (f"${pt(lo, hi - c)}$", "one-side-only", ("Хамгийн их зайд гурван хэсэг бүгд орно.", "All three parts count in the largest distance.")),
              (f"${pt(hi, lo)}$", "coordinates-swapped", ("Хамгийн бага зайг эхэнд нь бичнэ.", "The smallest distance goes first."))],
             (far[0] + tail[0], far[1] + tail[1]), ("Хамгийн урт хэсгийг бусад хоёрын нийлбэртэй харьцуулаарай.", "Compare the longest part with the other two together."),
             [f"Eq(Max(0, 2*Max({a},{b},{c}) - ({a}+{b}+{c})), {lo})", f"Eq({a}+{b}+{c}, {hi})"])


@F_.kind("figure", 3, [("max", (65, 55, 60), (58, 63, 59)), ("min", (50, 62, 68), (64, 61, 55)), ("max", (57, 65, 58), (66, 52, 62))])
def _(ask, s, t):
    """s = the angles A, ABD, ADB; t = the angles C, CBD, BDC."""
    ab = 6 * math.sin(rad(s[2])) / math.sin(rad(s[0]))
    cb = 6 * math.sin(rad(t[2])) / math.sin(rad(t[0]))
    T = {"B": (0.0, 0.0), "D": (0.0, 6.0), "A": (-ab * math.sin(rad(s[1])), ab * math.cos(rad(s[1]))), "C": (cb * math.sin(rad(t[1])), cb * math.cos(rad(t[1])))}
    near(angle(T["D"], T["A"], T["B"]), s[2]), near(angle(T["D"], T["C"], T["B"]), t[2])
    L = {"AB": ab, "BC": cb, "BD": 6.0, "AD": dist(T["A"], T["D"]), "CD": dist(T["C"], T["D"])}
    pick, up = (max, True) if ask == "max" else (min, False)
    ans = pick(L, key=L.get)
    one, two = {"BD": s[0], "AD": s[1], "AB": s[2]}, {"BD": t[0], "CD": t[1], "BC": t[2]}
    first, sec = ((one, "ABD"), (two, "BCD")) if pick(one, key=one.get) == "BD" else ((two, "BCD"), (one, "ABD"))
    assert pick(first[0], key=first[0].get) == "BD" and pick(sec[0], key=sec[0].get) == ans != "BD"
    side, wide = (("хамгийн урт", "longest"), ("хамгийн том", "largest")) if up else (("хамгийн богино", "shortest"), ("хамгийн бага", "smallest"))
    r1, sg_ = [k for k in first[0] if k != "BD"], "<" if up else ">"
    w = [("$BD$", "one-triangle", (f"$BD$ нь ${first[1]}$ гурвалжинд {side[0]} боловч ${sec[1]}$ гурвалжинд тийм биш.", f"$BD$ is the {side[1]} side of triangle ${first[1]}$ but not of triangle ${sec[1]}$."))]
    w += [(f"${k}$", "adjacent-side", (f"${k}$ нь ${first[1]}$ гурвалжны {side[0]} тал ч биш. Эсрэг орших өнцгийг нь шалгаарай.", f"${k}$ is not even the {side[1]} side of triangle ${first[1]}$. Check the angle opposite to it.")) for k in r1]
    return P(f"Зурагт өгсөн өнцгүүдийг ашиглаж $AB$, $BC$, $CD$, $AD$, $BD$ хэрчмүүдийн {side[0]}ыг олж бичээрэй.".replace("богиноыг", "богиныг"),
             f"Use the angles given in the figure to find the {side[1]} of the segments $AB$, $BC$, $CD$, $AD$ and $BD$.",
             f"${ans}$", w,
             (f"Гурав дахь өнцгүүд: $\\angle ADB = {s[2]}^\\circ$, $\\angle BDC = {t[2]}^\\circ$. ${first[1]}$ гурвалжинд $BD$-ийн эсрэг {wide[0]} өнцөг байгаа тул ${r1[0]} {sg_} BD$, ${r1[1]} {sg_} BD$. ${sec[1]}$ гурвалжинд ${ans}$-ийн эсрэг {wide[0]} өнцөг байна. $BD {sg_} {ans}$ тул хариу ${ans}$.",
              f"The third angles are $\\angle ADB = {s[2]}^\\circ$ and $\\angle BDC = {t[2]}^\\circ$. In triangle ${first[1]}$ the {wide[1]} angle is opposite $BD$, so ${r1[0]} {sg_} BD$ and ${r1[1]} {sg_} BD$. In triangle ${sec[1]}$ the {wide[1]} angle is opposite ${ans}$. As $BD {sg_} {ans}$, the answer is ${ans}$."),
             (f"Гурвалжин тус бүрийн {side[0]} талыг олоорой. $BD$ хоёуланд нь орно.", f"Find the {side[1]} side of each triangle. $BD$ belongs to both."),
             [f"Eq({s[0]}+{s[1]}+{s[2]}, 180)", f"Eq({t[0]}+{t[1]}+{t[2]}, 180)", f"Eq({'Max' if up else 'Min'}{sec[0]['BD'], *[v for k, v in sec[0].items() if k != 'BD']}, {sec[0][ans]})", f"Eq({'Max' if up else 'Min'}{tuple(first[0].values())}, {first[0]['BD']})"],
             fig(T, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("B", "D"), ang("A", "B", "D", deg(s[0])), ang("B", "A", "D", deg(s[1])), ang("C", "B", "D", deg(t[0])), ang("B", "C", "D", deg(t[1]))], height=270))


@F_.kind("reverse", 3, [(50,), (40,), (70,)])
def _(b):
    hi, half = 180 - b, Q(180 - b, 2)
    lo, weak = max(b, half), min(b, half)
    other = "C" if b > half else "B"
    miss = "B" if b > half else "C"
    assert weak != 60 and lo != 60 and other
    return P(f"$ABC$ гурвалжны $\\angle B = {b}^\\circ$ бөгөөд $BC$ нь $AB$, $AC$ хоёроос урт. $\\angle A = x^\\circ$ бол $x$ ямар утга авч болох вэ? Хариуг давхар тэнцэтгэл бишээр бичээрэй.",
             f"In triangle $ABC$, $\\angle B = {b}^\\circ$, and $BC$ is longer than both $AB$ and $AC$. Let $\\angle A = x^\\circ$. What values can $x$ take? Write a double inequality.",
             f"${rat(lo)} < x < {hi}$",
             [(f"${rat(weak)} < x < {hi}$", "one-condition", (f"$\\angle A$-г $\\angle {miss}$-тэй бас харьцуулах хэрэгтэй.", f"$\\angle A$ must be compared with $\\angle {miss}$ as well.")),
              (f"$60 < x < {hi}$", "sixty-only", ("Хамгийн том өнцөг $60^\\circ$-аас их нь үнэн ч өгсөн $\\angle B$-г ашиглаагүй байна.", "The largest angle is above $60^\\circ$, but the given $\\angle B$ was not used.")),
              (f"$0 < x < {hi}$", "one-side-only", ("$\\angle A$ хамгийн том өнцөг байх ёстой.", "$\\angle A$ has to be the largest angle."))],
             (f"$BC$ хамгийн урт тал тул $\\angle A$ хамгийн том өнцөг. $\\angle C = {hi}^\\circ - x^\\circ$ эерэг тул $x < {hi}$. $x > {b}$ ба $x > {hi} - x$, сүүлийнхээс $x > {rat(half)}$. Хоёр нөхцөл зэрэг биелэхэд $x > {rat(lo)}$ байна.",
              f"$BC$ is the longest side, so $\\angle A$ is the largest angle. $\\angle C = {hi}^\\circ - x^\\circ$ is positive, so $x < {hi}$. Also $x > {b}$ and $x > {hi} - x$, and the last one gives $x > {rat(half)}$. Both hold when $x > {rat(lo)}$."),
             ("$\\angle A$ нь $\\angle B$-ээс ч, $\\angle C$-ээс ч том байх ёстой.", "$\\angle A$ must be larger than $\\angle B$ and larger than $\\angle C$."),
             [f"Eq(Max({b}, Rational(180 - {b}, 2)), {lo})", f"Eq(180 - {b}, {hi})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Багтсан, багтаасан тойргийн радиус", "Radii of the incircle and the circumcircle"),
         ("$r$ нь багтсан, $R$ нь багтаасан тойргийн радиус, $s$ нь хагас периметр.", "$r$ is the radius of the incircle, $R$ that of the circumcircle, and $s$ is half the perimeter."),
         ("Талбай, хагас периметр, талуудаар $r$ ба $R$-ийг олох, эсрэгээр ашиглах.", "Find $r$ and $R$ from the area, half the perimeter and the sides, and use them backwards."),
         ("$A = rs$, $R = \\frac{abc}{4A}$. Гипотенуз нь $c$ тэгш өнцөгт гурвалжинд $r = \\frac{a + b - c}{2}$, $R = \\frac{c}{2}$.", "$A = rs$ and $R = \\frac{abc}{4A}$. In a right triangle with hypotenuse $c$, $r = \\frac{a + b - c}{2}$ and $R = \\frac{c}{2}$."))


@G.kind("find-the-mistake", 1, [(9, 12, 15, 54), (17, 25, 28, 210), (9, 10, 17, 36)])
def _(a, b, c, s):
    p = a + b + c
    near(math.sqrt(p / 2 * (p / 2 - a) * (p / 2 - b) * (p / 2 - c)), s)
    r, w0 = Q(2 * s, p), Q(s, p)
    return P(f"Гурвалжны талууд ${a}$, ${b}$, ${c}$, талбай нь ${s}$. Солонго багтсан тойргийн радиусыг $r = {s} \\div {p} = {d(w0)}$ гэж олов. Алдааг засаж зөв радиусыг бичээрэй.",
             f"A triangle has sides ${a}$, ${b}$ and ${c}$ and area ${s}$. Solongo found the radius of its incircle as $r = {s} \\div {p} = {d(w0)}$. Correct the mistake and write the right radius.",
             n(r),
             [(nd(w0 / 2), "wrong-way", ("Радиусыг бус, хуваагчийг хагаслана. Хуваагч багасахад ногдвор ихэснэ.", "Halve the divisor, not the radius. A smaller divisor gives a larger quotient.")),
              (nd(w0), "full-perimeter", ("Энэ бол Солонгын хариу. Тэр бүтэн периметрт хуваажээ.", "That is Solongo's answer. She divided by the whole perimeter.")),
              (n(4 * w0), "doubled-twice", ("Хэт их гарчээ. $s$ нь периметрийн дөрөвний нэг биш, хагас.", "That is too much. $s$ is half the perimeter, not a quarter of it."))],
             (f"Солонго бүтэн периметрт хуваажээ. $s = {p} \\div 2 = {rat(Q(p, 2))}$ тул $r = {s} \\div {rat(Q(p, 2))} = {rat(r)}$.", f"Solongo divided by the whole perimeter. $s = {p} \\div 2 = {rat(Q(p, 2))}$, so $r = {s} \\div {rat(Q(p, 2))} = {rat(r)}$."),
             ("$A = rs$ томьёонд $s$ юуг тэмдэглэдэг вэ?", "What does $s$ stand for in $A = rs$?"),
             [f"Eq({s}, {r}*Rational({a}+{b}+{c},2))"])


def _area(a, b, c, h):
    T = sss(a, b, c)
    near(T["A"][1], h)
    T["H"] = (T["A"][0], 0.0)
    return T


@G.kind("figure", 1, [(14, 15, 13, 12), (21, 17, 10, 8), (8, 5, 5, 3)])
def _(a, b, c, h):
    T = _area(a, b, c, h)
    A_, s = Q(a * h, 2), Q(a + b + c, 2)
    r = A_ / s
    calc = f"$r = {F(rat(A_), rat(s))} = {rat(r)}$" if r.q == 1 else f"$r = {rat(A_)} \\div {rat(s)} = {rat(r)}$"
    return P(f"$ABC$ гурвалжны $AB = {c}$, $BC = {a}$, $AC = {b}$, өндөр нь $AH = {h}$. Багтсан тойргийн радиусыг олоорой.",
             f"In triangle $ABC$, $AB = {c}$, $BC = {a}$, $AC = {b}$ and the altitude is $AH = {h}$. Find the radius of the incircle.",
             n(r),
             [(n(r / 2), "full-perimeter", ("Бүтэн периметрт хуваажээ. $s$ нь хагас периметр.", "The whole perimeter was used. $s$ is half the perimeter.")),
              (n(2 * r), "half-missed"),
              (n(Q(h, 2)), "incircle-touches-top", ("Багтсан тойрог $A$ оройд хүрдэггүй тул диаметр нь өндөртэй тэнцүү биш.", "The incircle does not reach the vertex $A$, so its diameter is not the altitude."))],
             (f"$A = \\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = {rat(A_)}$, $s = ({c} + {a} + {b}) \\div 2 = {rat(s)}$. {calc}.", f"$A = \\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = {rat(A_)}$ and $s = ({c} + {a} + {b}) \\div 2 = {rat(s)}$. {calc}."),
             ("Талбай, хагас периметр хоёрыг эхэлж олоорой.", "Find the area and half the perimeter first."),
             [f"Eq(Rational({a}*{h},2), Rational({r.p},{r.q})*Rational({a}+{b}+{c},2))"],
             fig(T, [*tri(str(c), None, str(b)), seg("A", "H", str(h), dashed=True), right("H", "A", "C")], height=200))


@G.kind("figure", 2, [(12, "R"), (5, "h"), (14, "hr")])
def _(v, k):
    h = {"R": Q(v), "h": Q(3 * v), "hr": Q(3 * v, 2)}[k]
    r, R_ = h / 3, 2 * h / 3
    a = float(h) * 2 / math.sqrt(3)
    T = {"A": (0, float(h)), "B": (-a / 2, 0), "C": (a / 2, 0), "O": (0, float(r)), "h_": (0, 0)}
    near(dist(T["O"], T["B"]), R_)
    pre = ("$O$ нь $ABC$ адил талт гурвалжны багтсан ба багтаасан хоёр тойргийн төв. ", "$O$ is the centre of both the incircle and the circumcircle of the equilateral triangle $ABC$. ")
    if k == "R":
        st, ans = (pre[0] + f"Гурвалжны өндөр ${v}$ бол багтаасан тойргийн радиусыг олоорой.", pre[1] + f"The altitude of the triangle is ${v}$. Find the radius of the circumcircle."), R_
        end, chk = f"$R = \\frac{{2}}{{3}} \\cdot {v} = {rat(ans)}$.", f"Rational(2*{v},3)"
        w = [(n(r), "ratio-reversed", ("Энэ бол багтсан тойргийн радиус.", "That is the radius of the incircle.")),
             (n(Q(v, 2)), "centroid-halves", ("$O$ цэг өндрийг хагаслахгүй, $2 : 1$ харьцаагаар хуваана.", "$O$ does not halve the altitude. It cuts it in the ratio $2 : 1$.")),
             (n(v), "whole-median", ("Энэ бол бүтэн өндөр. $R$ нь $A$-аас $O$ хүртэлх хэсэг.", "That is the whole altitude. $R$ is only the part from $A$ to $O$."))]
    elif k == "h":
        st, ans = (pre[0] + f"Багтсан тойргийн радиус ${v}$ бол гурвалжны өндрийг олоорой.", pre[1] + f"The radius of the incircle is ${v}$. Find the altitude of the triangle."), h
        end, chk = f"$r = {v}$, $R = {2 * v}$, өндөр нь ${v} + {2 * v} = {rat(ans)}$.", f"{v} + 2*{v}"
        w = [(n(2 * v), "between", ("Энэ бол багтаасан тойргийн радиус. $r$-ийг нэмэх үлдлээ.", "That is the radius of the circumcircle. $r$ still has to be added.")),
             (n(4 * v), "ratio-reversed", ("Энэ бол багтаасан тойргийн диаметр. Өндөр түүнээс богино.", "That is the diameter of the circumcircle. The altitude is shorter.")),
             (n(Q(3 * v, 2)), "ratio-reversed", ("Өгсөн радиусыг $R$ гэж үзжээ. Энэ бол $r$.", "The given radius was taken for $R$. It is $r$."))]
    else:
        st, ans = (pre[0] + f"Багтаасан тойргийн радиус ${v}$ бол гурвалжны өндрийг олоорой.", pre[1] + f"The radius of the circumcircle is ${v}$. Find the altitude of the triangle."), h
        end, chk = f"$R = {v}$, $r = {rat(r)}$, өндөр нь ${v} + {rat(r)} = {rat(ans)}$.", f"{v} + Rational({v},2)"
        w = [(n(2 * v), "whole-median", ("Энэ бол багтаасан тойргийн диаметр. Өндөр түүнээс богино.", "That is the diameter of the circumcircle. The altitude is shorter.")),
             (n(3 * v), "ratio-reversed", ("Өгсөн радиусыг $r$ гэж үзжээ. Энэ бол $R$.", "The given radius was taken for $r$. It is $R$.")),
             (n(v), "one-side-only", ("$O$-оос $BC$ хүртэлх хэсгийг нэмээгүй байна.", "The part from $O$ down to $BC$ is missing."))]
    return P(*st, n(ans), w, ("Адил талт гурвалжинд өндөр нь медиан болдог тул $O$ нь хүндийн төв бөгөөд өндрийг $R : r = 2 : 1$ харьцаагаар хуваана. " + end,
                              "In an equilateral triangle an altitude is also a median, so $O$ is the centroid and cuts the altitude in the ratio $R : r = 2 : 1$. " + end.replace("өндөр нь", "and the altitude is")),
             ("$O$ цэг өндрийг ямар хэсгүүдэд хуваах вэ?", "Into what parts does $O$ cut the altitude?"),
             [f"Eq({chk}, {ans})"],
             fig(T, [circle("O", r), circle("O", R_), *tri(), seg("A", "h_", dashed=True)], height=240))


@G.kind("reverse", 2, [(17, 3, 15, 8), (13, 2, 12, 5), (25, 3, 24, 7)])
def _(c, r, x, y):
    T = {"c_": (0, 0), "b_": (x, 0), "a_": (0, y), "i_": (r, r)}
    near(dist(T["i_"], foot(T["i_"], T["a_"], T["b_"])), r)
    near(math.hypot(x, y), c)
    p, s = 2 * c + 2 * r, c + 2 * r
    return P(f"Тэгш өнцөгт гурвалжны гипотенуз ${c}$, багтсан тойргийн радиус ${r}$. Гурвалжны периметрийг олоорой.",
             f"A right triangle has hypotenuse ${c}$ and its incircle has radius ${r}$. Find the perimeter of the triangle.",
             n(p),
             [(n(s), "between", ("Энэ бол хоёр катетын нийлбэр. Гипотенузыг нэмээрэй.", "That is the sum of the two legs. Add the hypotenuse.")),
              (n(2 * c + r), "not-doubled", (f"Катетуудын нийлбэр гипотенузаас $r$-ээр биш, $2r$-ээр их.", f"The legs together exceed the hypotenuse by $2r$, not by $r$.")),
              (n(2 * c - 2 * r), "wrong-way", ("Катетуудын нийлбэр гипотенузаас урт байх ёстой.", "The legs together must be longer than the hypotenuse."))],
             (f"Катетууд $a$, $b$ бол $r = \\frac{{a + b - {c}}}{{2}} = {r}$. Эндээс $a + b = {c} + 2 \\cdot {r} = {s}$. Периметр нь ${s} + {c} = {p}$.",
              f"With legs $a$ and $b$, $r = \\frac{{a + b - {c}}}{{2}} = {r}$. Hence $a + b = {c} + 2 \\cdot {r} = {s}$. The perimeter is ${s} + {c} = {p}$."),
             ("Катет бүрийг олох хэрэггүй, нийлбэр нь хангалттай.", "The legs are not needed one by one. Their sum is enough."),
             [f"Eq({x}+{y}+{c}, {p})", f"Eq(Rational({x}+{y}-{c},2), {r})", f"Eq({x}**2+{y}**2, {c}**2)"],
             fig(T, [seg("a_", "b_", str(c)), seg("b_", "c_"), seg("c_", "a_"), circle("i_", r), right("c_", "a_", "b_")]))


@G.kind("figure", 3, [(6, 5, 5, 4), (18, 15, 15, 12), (21, 20, 13, 12)])
def _(a, b, c, h):
    T = _area(a, b, c, h)
    A_ = Q(a * h, 2)
    R_ = Q(a * b * c) / (4 * A_)
    T["o_"] = circum(T)
    near(dist(T["o_"], T["A"]), R_)
    calc = f"$R = \\frac{{abc}}{{4A}} = \\frac{{{a} \\cdot {b} \\cdot {c}}}{{4 \\cdot {rat(A_)}}} = {rat(R_)}$"
    return P(f"$ABC$ гурвалжны $AB = {c}$, $BC = {a}$, $AC = {b}$, өндөр нь $AH = {h}$. Багтаасан тойргийн радиусыг бутархай тоогоор бичээрэй.",
             f"In triangle $ABC$, $AB = {c}$, $BC = {a}$, $AC = {b}$ and the altitude is $AH = {h}$. Write the radius of the circumcircle as a fraction.",
             n(R_),
             [(n(Q(max(a, b, c), 2)), "right-triangle-rule", ("$R$ нь хамгийн урт талын хагас болох нь зөвхөн тэгш өнцөгт гурвалжинд үнэн.", "$R$ is half the longest side only in a right triangle.")),
              (n(2 * R_), "between", ("Энэ бол диаметр. $2A$-д биш, $4A$-д хуваана.", "That is the diameter. Divide by $4A$, not by $2A$.")),
              (n(A_ / Q(a + b + c, 2)), "wrong-centre", ("Энэ бол багтсан тойргийн радиус.", "That is the radius of the incircle."))],
             (f"$A = \\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = {rat(A_)}$. {calc}.", f"$A = \\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = {rat(A_)}$. {calc}."),
             ("Эхлээд өндрөөр талбайг олоод $R = \\frac{abc}{4A}$-г хэрэглээрэй.", "Find the area from the altitude, then use $R = \\frac{abc}{4A}$."),
             [f"Eq(Rational({a}*{b}*{c}, 2*{a}*{h}), Rational({R_.p},{R_.q}))"],
             fig(T, [circle("o_", R_), *tri(), seg("A", "H", dashed=True), right("H", "A", "C")], height=240))


@G.kind("figure", 3, [(6, 4, 9), (6, 3, 12), (2, 1, 4)])
def _(r, p, q):
    assert p * q == r * r  # the slanted side touches the circle
    T = {"A": (0.0, 0.0), "B": (float(r + q), 0.0), "C": (float(r + p), 2.0 * r), "D": (0.0, 2.0 * r), "O": (float(r), float(r))}
    near(dist(T["O"], foot(T["O"], T["B"], T["C"])), r)
    ab, bc, cd, da = r + q, p + q, r + p, 2 * r
    s = ab + cd
    return P(f"$O$ төвтэй, ${r}$ радиустай тойрог $ABCD$ дөрвөн өнцөгтөд багтсан, өөрөөр хэлбэл дөрвөн талыг бүгдийг нь шүргэнэ. $AB = {ab}$, $BC = {bc}$, $CD = {cd}$ бол $ABCD$-ийн талбайг олоорой.",
             f"The circle with centre $O$ and radius ${r}$ is inscribed in the quadrilateral $ABCD$, that is, it touches all four sides. $AB = {ab}$, $BC = {bc}$ and $CD = {cd}$. Find the area of $ABCD$.",
             n(r * s),
             [(n(2 * r * s), "full-perimeter", ("Бүтэн периметрээр үржүүлжээ. $A = rs$-д хагас периметр орно.", "The whole perimeter was used. $A = rs$ takes half the perimeter.")),
              (n(Q(r * (ab + bc + cd), 2)), "one-side-only", ("$DA$ талыг орхижээ. Эсрэг талуудын нийлбэр тэнцүү гэдгээс түүнийг олно.", "Side $DA$ was left out. Find it from the equal sums of opposite sides.")),
              (n(s), "between", ("Энэ бол хагас периметр. $r$-ээр үржүүлэх үлдлээ.", "That is half the perimeter. It still has to be multiplied by $r$."))],
             (f"Тойрог багтсан дөрвөн өнцөгтөд $AB + CD = BC + DA$. Тиймээс хагас периметр $s = AB + CD = {ab} + {cd} = {s}$. $A = rs = {r} \\cdot {s} = {r * s}$.",
              f"In a quadrilateral with an incircle $AB + CD = BC + DA$. So half the perimeter is $s = AB + CD = {ab} + {cd} = {s}$. $A = rs = {r} \\cdot {s} = {r * s}$."),
             ("Багтсан тойрогтой дөрвөн өнцөгтийн эсрэг талуудын нийлбэрүүдийг харьцуулаарай.", "Compare the sums of opposite sides of a quadrilateral with an incircle."),
             [f"Eq({ab}+{cd}, {bc}+{da})", f"Eq({r}*({ab}+{cd}), {r * s})", f"Eq(Rational(({ab}+{cd})*{da},2), {r * s})"],
             fig(T, [seg("A", "B", str(ab)), seg("B", "C", str(bc)), seg("C", "D", str(cd)), seg("D", "A"), circle("O", r)], height=220))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Төвүүдийг ялгах ба холимог бодлого", "Telling the centres apart and mixed problems"),
         ("Аль хэрчим, аль төв болохыг тогтоогоод дараа нь чанарыг нь хэрэглээрэй.", "Decide what segment or centre it is, then use its property."),
         ("Дөрвөн төвийг ялгаж, хэд хэдэн чанарыг нэг бодлогод хослуулах.", "Tell the four centres apart and combine several properties in one problem."),
         ("Оройноос тэнцүү зай: перпендикуляр биссектрис. Талаас тэнцүү зай: өнцгийн биссектрис. $2 : 1$ харьцаа: медиан.", "Equal distance from corners: perpendicular bisectors. Equal distance from sides: angle bisectors. The ratio $2 : 1$: medians."))

CENTRES = {"O": ("багтаасан тойргийн төв", "circumcentre"), "I": ("багтсан тойргийн төв", "incentre"), "G": ("хүндийн төв", "centroid"), "H": ("өндрийн огтлолцлын цэг", "orthocentre")}


@H.kind("recall", 1, [("O",), ("I",), ("G",)])
def _(k):
    st = {"O": ("Гурван айл гурвалжны гурван орой дээр буужээ. Гурвуулангаас нь тэнцүү зайд худаг гаргана.", "Three families camp at the three corners of a triangle. A well is to be dug equally far from all three."),
          "I": ("Гурвалжин талбай гурван талаараа шулуун замтай. Талбай дотор гурван замаас тэнцүү зайд гэрлийн шон босгоно.", "A triangular field has a straight road along each side. A lamp post is to stand in the field, equally far from the three roads."),
          "G": ("Зузаан цааснаас хайчилсан гурвалжныг харандааны үзүүр дээр тэнцвэржүүлж хэвтээ тогтооно.", "A triangle cut from card is to balance flat on the tip of a pencil.")}[k]
    ask = (" Гурвалжны ямар цэгийг авах вэ? Хариуг «багтаасан тойргийн төв», «багтсан тойргийн төв», «хүндийн төв», «өндрийн огтлолцлын цэг» гэсэн дөрвөн нэрийн нэгээр бичээрэй.",
           " What point of the triangle is needed? Answer with one of the four names: circumcentre, incentre, centroid, orthocentre.")
    tell = {"O": ("Энэ цэг гурван оройгоос тэнцүү зайд байдаг.", "That point is equally far from the three corners."), "I": ("Энэ цэг гурван талаас тэнцүү зайд байдаг.", "That point is equally far from the three sides."),
            "G": ("Энэ цэг гурвалжны тэнцвэрийн цэг.", "That is the balance point of the triangle."), "H": ("Энэ цэг өндрүүдийн огтлолцол. Тэнцүү зай, тэнцвэрт холбоогүй.", "That is where the altitudes meet. It has to do with neither equal distances nor balance.")}
    why = {"O": ("Гурван оройгоос тэнцүү зайтай цэг нь перпендикуляр биссектрисүүдийн огтлолцол, өөрөөр хэлбэл багтаасан тойргийн төв.", "The point equally far from three corners is where the perpendicular bisectors meet, the circumcentre."),
           "I": ("Зам бүр гурвалжны тал. Гурван талаас тэнцүү зайтай цэг нь өнцгийн биссектрисүүдийн огтлолцол, өөрөөр хэлбэл багтсан тойргийн төв.", "Each road is a side. The point equally far from the three sides is where the angle bisectors meet, the incentre."),
           "G": ("Гурвалжны тэнцвэрийн цэг нь медиануудын огтлолцол, өөрөөр хэлбэл хүндийн төв.", "The balance point of a triangle is where the medians meet, the centroid.")}[k]
    hint = ("Тэнцвэрийн цэг ямар хэрчмүүдийн огтлолцол вэ?", "What segments meet at the balance point?") if k == "G" else ("Зайг орой хүртэл үү, тал хүртэл үү хэмжиж байна?", "Is the distance measured to corners or to sides?")
    return P(st[0] + ask[0], st[1] + ask[1], CENTRES[k], [(CENTRES[c], "wrong-centre", tell[c]) for c in "OIGH" if c != k], why, hint, None)


@H.kind("explain", 2, [("H",), ("I",), ("G",)])
def _(k):
    st = {"H": ("Гурвалжны өндрүүдийг агуулсан шулуунуудын огтлолцлын цэг гурвалжны гадна байна.", "The point where the lines of the altitudes of a triangle meet is outside the triangle."),
          "I": ("Гурвалжны өнцгийн биссектрисүүдийн огтлолцлын цэг гурвалжны дотор байна.", "The point where the angle bisectors of a triangle meet is inside the triangle."),
          "G": ("Гурвалжны хүндийн төв түүний аль нэг тал дээр байна.", "The centroid of a triangle lies on one of its sides.")}[k]
    words = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}
    good = {"H": "s", "I": "a", "G": "n"}[k]
    why = {"H": ("Мохоо өнцөгт гурвалжинд гадна, хурц өнцөгт гурвалжинд дотор, тэгш өнцөгт гурвалжинд орой дээр нь байна.", "It is outside in an obtuse triangle, inside in an acute one, and at a vertex in a right one."),
           "I": ("Өнцгийн биссектрис бүр гурвалжны дотуур явдаг тул огтлолцлын цэг нь ямагт дотор байна.", "Every angle bisector runs inside the triangle, so the point where they meet is always inside."),
           "G": ("Хүндийн төв медианыг $2 : 1$ харьцаагаар хуваадаг тул талд хүрэхгүй, гурвалжны дотор байна.", "The centroid cuts each median in the ratio $2 : 1$, so it never reaches a side and is inside the triangle.")}[k]
    fb = {"H": ("Хурц өнцөгт ба мохоо өнцөгт хоёр гурвалжин зурж харьцуулаарай.", "Draw an acute and an obtuse triangle and compare."),
          "I": ("Мохоо өнцөгт гурвалжин зурж биссектрисүүд хаагуур явахыг хараарай.", "Draw an obtuse triangle and see where the bisectors run."),
          "G": ("Хүндийн төв медианы төгсгөлд байрлахгүй: тэнд хүрэхэд медианы $\\frac{1}{3}$ үлддэг.", "The centroid is never at the end of a median: $\\frac{1}{3}$ of the median is still left.")}[k]
    return P(f"«{st[0]}» Энэ өгүүлбэр хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"“{st[1]}” When is this statement true? Write one of the words: always, sometimes, never.",
             words[good], [(words[z], "example", fb) for z in words if z != good] + [(NO, "not-enough", fb)], why, ("Хурц, тэгш, мохоо өнцөгт гурвалжинд тус тусад нь шалгаарай.", "Test it on an acute, a right and an obtuse triangle."), None)


@H.kind("find-the-mistake", 2, [("O", 4), ("alt", 2), ("med", 3)])
def _(k, bad):
    given = {"O": ("$ABC$ гурвалжны $AB \\ne AC$. $O$ нь $AB$ ба $BC$ талын перпендикуляр биссектрисүүдийн огтлолцол.", "In triangle $ABC$, $AB \\ne AC$, and $O$ is where the perpendicular bisectors of $AB$ and $BC$ meet."),
             "alt": ("$ABC$ гурвалжны $AB \\ne AC$, $AD$ нь өндөр.", "In triangle $ABC$, $AB \\ne AC$, and $AD$ is an altitude."),
             "med": ("$AM$ нь $ABC$ гурвалжны медиан, $G$ нь хүндийн төв.", "$AM$ is a median of triangle $ABC$ and $G$ is its centroid.")}[k]
    rows = {"O": ["$OA = OB$", "$OB = OC$", "$OA = OC$", "$\\angle OAB = \\angle OAC$"],
            "alt": ["$\\angle ADB = 90^\\circ$", "$BD = DC$", "$\\triangle ABD \\cong \\triangle ACD$", "$\\angle B = \\angle C$"],
            "med": ["$BM = MC$", "$AG = 2 \\cdot GM$", "$AM = 2 \\cdot AG$", "$AM = 4 \\cdot GM$"]}[k]
    why = {"O": ("$1$, $2$ дугаар мөр перпендикуляр биссектрисийн теоремоос, $3$ дугаар мөр тэдгээрээс гарна. $4$ дүгээр мөр $O$ нь $\\angle A$-ийн биссектрис дээр байна гэсэн үг. $AB \\ne AC$ үед энэ үнэн биш.", "Lines $1$ and $2$ follow from the perpendicular bisector theorem, and line $3$ from them. Line $4$ says that $O$ is on the bisector of $\\angle A$, which is not so when $AB \\ne AC$."),
           "alt": ("$1$ дүгээр мөр өндрийн тодорхойлолт. $2$ дугаар мөр медианы чанар: $AB \\ne AC$ үед өндөр талыг хагаслахгүй. Дараагийн мөрүүд энэ алдаанаас гарчээ.", "Line $1$ is the definition of an altitude. Line $2$ is a property of a median: when $AB \\ne AC$ the altitude does not halve the side. The later lines come from this mistake."),
           "med": ("$1$, $2$ дугаар мөр үнэн. $AG = \\frac{2}{3}AM$ тул $AM = \\frac{3}{2}AG$ байна. $3$ дугаар мөр буруу, $4$ дүгээр мөр түүнээс гарчээ.", "Lines $1$ and $2$ are true. $AG = \\frac{2}{3}AM$, so $AM = \\frac{3}{2}AG$. Line $3$ is wrong, and line $4$ comes from it.")}[k]
    late = ("Үүнээс өмнө алдаатай мөр бий.", "There is a wrong line before this one.")
    ok = {"O": {1: ("$O$ нь $AB$-ийн перпендикуляр биссектрис дээр байгаа тул энэ мөр үнэн.", "$O$ is on the perpendicular bisector of $AB$, so this line is true."),
                2: ("$O$ нь $BC$-ийн перпендикуляр биссектрис дээр байгаа тул энэ мөр үнэн.", "$O$ is on the perpendicular bisector of $BC$, so this line is true."),
                3: ("Энэ мөр өмнөх хоёр мөрөөс гарна, үнэн.", "This line follows from the two before it and is true.")},
          "alt": {1: ("Өндөр талд перпендикуляр тул энэ мөр үнэн.", "An altitude is perpendicular to the side, so this line is true."), 3: late, 4: late},
          "med": {1: ("Медиан дундаж цэгт хүрдэг тул энэ мөр үнэн.", "A median reaches the midpoint, so this line is true."), 2: ("Хүндийн төвийн чанараар энэ мөр үнэн.", "This line is true by the property of the centroid."), 4: late}}[k]
    tb = [table([("Мөр", "Line")[i], ("Бичсэн зүйл", "Written")[i]], [[f"${j + 1}$", row] for j, row in enumerate(rows)]) for i in (0, 1)]
    return P(given[0] + " Батбаяр эндээс дараах мөрүүдийг дарааллаар бичжээ." + tb[0] + "Анхны буруу мөрийн дугаарыг бичээрэй.", given[1] + " From this Batbayar wrote the following lines in order." + tb[1] + "Write the number of the first wrong line.",
             n(bad), [(n(j), "true-line" if j < bad else "later-line", ok[j]) for j in ok], why,
             ("Мөр бүрийн ард ямар теорем эсвэл тодорхойлолт байгааг хэлээрэй.", "Name the theorem or definition behind each line."), None)


@H.kind("figure", 2, [(12, 14, 8, "med"), (14, 15, 9, "bis"), (13, 9, 15, "alt")])
def _(a, b, c, ask):
    T = sss(a, b, c)
    val = {"alt": Q(a * a + c * c - b * b, 2 * a), "bis": Q(a * c, b + c), "med": Q(a, 2)}
    near(T["A"][0], val["alt"])
    order = sorted(val, key=val.get)
    nm = dict(zip(order, "PQR"))
    T |= {nm[k]: (float(val[k]), 0.0) for k in order}
    near(angle(T["A"], T["B"], T[nm["bis"]]), angle(T["A"], T["C"], T[nm["bis"]]))
    words = {"alt": ("Өндөр", "altitude"), "bis": ("Биссектрис", "angle bisector"), "med": ("Медиан", "median")}
    fb = {"alt": (f"$A{nm['alt']}$ хэрчим $BC$-д перпендикуляр, тиймээс өндөр.", f"The segment $A{nm['alt']}$ is perpendicular to $BC$, so it is the altitude."), "bis": (f"$A{nm['bis']}$ хэрчим $BC$-г ч хагаслахгүй, $BC$-д перпендикуляр ч биш, тиймээс биссектрис.", f"The segment $A{nm['bis']}$ neither halves $BC$ nor is perpendicular to it, so it is the bisector."),
          "med": ("Энэ цэг $BC$-г хагасална, тиймээс медианы суурь.", "This point halves $BC$, so it is the foot of the median.")}
    al, bi, me = nm["alt"], nm["bis"], nm["med"]
    S_ = lambda v: f"Rational({v.p},{v.q})"
    return P(f"$ABC$ гурвалжны $A$ оройгоос татсан өндөр, биссектрис, медиан $BC$ талыг $P$, $Q$, $R$ цэгт огтолно, гэхдээ заавал энэ дарааллаар биш. Зургийг ажиглаарай. {words[ask][0]} нь аль цэгийг дайрах вэ?",
             f"The altitude, the angle bisector and the median from vertex $A$ of triangle $ABC$ meet side $BC$ at the points $P$, $Q$ and $R$, but not necessarily in this order. Look at the figure. At what point does the {words[ask][1]} meet that side?",
             f"${nm[ask]}$",
             [(f"${nm[k]}$", "wrong-segment", fb[k]) for k in words if k != ask] + [(NO, "not-enough", ("Перпендикуляр болон дундаж цэгийг зургаас таньж болно.", "The perpendicular and the midpoint can be recognised in the figure."))],
             (f"$A{al}$ нь $BC$-д перпендикуляр тул өндөр. $B{me} = {me}C$ тул $A{me}$ нь медиан. Үлдсэн $A{bi}$ нь биссектрис, тэр өндөр, медиан хоёрын хооронд байна.",
              f"$A{al}$ is perpendicular to $BC$, so it is the altitude. $B{me} = {me}C$, so $A{me}$ is the median. The remaining $A{bi}$ is the bisector, and it lies between the altitude and the median."),
             ("Аль хэрчим $BC$-д перпендикуляр, аль цэг $BC$-г хагасалж байна вэ?", "What segment is perpendicular to $BC$, and what point halves $BC$?"),
             [f"{S_(val[order[0]])} < {S_(val[order[1]])}", f"{S_(val[order[1]])} < {S_(val[order[2]])}", f"Eq({S_(val['med'])}, Rational({a},2))"],
             fig(T, [*tri(), seg("A", "P"), seg("A", "Q"), seg("A", "R")], height=230))


@H.kind("figure", 3, [(28,), (64,), (35,)])
def _(a):
    k = 12 * math.cos(rad(a))
    T = {"A": (0, 0), "B": (12, 0), "M": (6, 0), "H": (k * math.cos(rad(a)), 0)}
    T["C"] = (T["H"][0], k * math.sin(rad(a)))
    ans, hi, lo = abs(90 - 2 * a), max(a, 90 - a), min(a, 90 - a)
    near(angle(T["C"], T["H"], T["M"]), ans)
    near(angle(T["C"], T["A"], T["B"]), 90)
    return P(f"$ABC$ гурвалжны $\\angle C = 90^\\circ$, $\\angle A = {a}^\\circ$, $CM$ нь медиан, $CH$ нь өндөр. $\\angle HCM$ хэдэн градус вэ?",
             f"In triangle $ABC$, $\\angle C = 90^\\circ$, $\\angle A = {a}^\\circ$, $CM$ is a median and $CH$ is an altitude. How many degrees is $\\angle HCM$?",
             n(ans),
             [(n(a), "between", ("Энэ бол $\\angle ACM$.", "That is $\\angle ACM$.")),
              (n(90 - a), "between", ("Энэ бол $\\angle ACH$.", "That is $\\angle ACH$.")),
              (n(2 * lo), "wrong-angle", ("Энэ бол $\\angle HMC$. $C$ дээрх өнцөг хэрэгтэй.", "That is $\\angle HMC$. The angle at $C$ is needed.")),
              (n(0), "same-line", ("$AC \\ne BC$ тул медиан, өндөр хоёр давхцахгүй.", "$AC \\ne BC$, so the median and the altitude do not coincide."))],
             (f"$M$ нь гипотенузын дундаж цэг тул $MA = MC$, $\\angle ACM = {a}^\\circ$. $ACH$ тэгш өнцөгт гурвалжинд $\\angle ACH = 90 - {a} = {90 - a}^\\circ$. $\\angle HCM = {hi} - {lo} = {ans}^\\circ$.",
              f"$M$ is the midpoint of the hypotenuse, so $MA = MC$ and $\\angle ACM = {a}^\\circ$. In the right triangle $ACH$, $\\angle ACH = 90 - {a} = {90 - a}^\\circ$. $\\angle HCM = {hi} - {lo} = {ans}^\\circ$."),
             ("$\\angle ACM$ ба $\\angle ACH$-г олоод харьцуулаарай.", "Find $\\angle ACM$ and $\\angle ACH$ and compare them."),
             [f"Eq(Abs((90 - {a}) - {a}), {ans})"],
             fig(T, [*tri(), seg("C", "M"), seg("C", "H", dashed=True), right("C", "A", "B"), right("H", "C", "A" if a < 45 else "B"), ang("A", "B", "C", deg(a))], height=220))


@H.kind("multi-step", 3, [(10, 12, 8), (15, 24, 9), (13, 10, 12)])
def _(b, a, h):
    T = _area(a, b, b, h)
    A_, s = Q(a * h, 2), Q(a + 2 * b, 2)
    r, g = A_ / s, Q(h, 3)
    near(incentre(T)[1], r), near(centroid(T)[1], g)
    v = abs(r - g)
    T["D"] = T.pop("H")
    id_ = f"$ID = r = {rat(A_)} \\div {rat(s)} = {rat(r)}$"
    gd = f"$GD = \\frac{{1}}{{3}} \\cdot {h} = {rat(g)}$"
    ig = f"$IG = {rat(max(r, g))} - {rat(min(r, g))} = {rat(v)}$"
    return P(f"$ABC$ гурвалжны $AB = AC = {b}$, $BC = {a}$, өндөр нь $AD = {h}$. Багтсан тойргийн төв $I$ ба хүндийн төв $G$ хоёр $AD$ дээр оршино (зурагт тэмдэглээгүй). $IG$ хэрчмийн уртыг олоорой.",
             f"In triangle $ABC$, $AB = AC = {b}$, $BC = {a}$ and the altitude is $AD = {h}$. The incentre $I$ and the centroid $G$ both lie on $AD$ (they are not marked in the figure). Find the length of $IG$.",
             n(v),
             [(n(r), "between", ("Энэ бол $ID$, багтсан тойргийн радиус.", "That is $ID$, the radius of the incircle.")),
              (n(g), "between", ("Энэ бол $GD$. $ID$-г бас олоорой.", "That is $GD$. Find $ID$ as well.")),
              (n(r + g), "added", ("$I$, $G$ хоёул $D$-ийн нэг талд байгаа тул хасна.", "$I$ and $G$ are on the same side of $D$, so subtract.")),
              (n(0), "same-line", ("Хоёр төв зөвхөн адил талт гурвалжинд давхцана.", "The two centres coincide only in an equilateral triangle."))],
             (f"Талбай $A = \\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = {rat(A_)}$, хагас периметр $s = {rat(s)}$. {id_}. $AD$ нь медиан тул {gd}. {ig}.",
              f"The area is $A = \\frac{{1}}{{2}} \\cdot {a} \\cdot {h} = {rat(A_)}$ and half the perimeter is $s = {rat(s)}$. {id_}. $AD$ is also a median, so {gd}. {ig}."),
             ("Төв бүрийн $BC$ хүртэлх зайг олоорой.", "Find the distance of each centre from $BC$."),
             [f"Eq(Abs(Rational({a}*{h}, {a}+2*{b}) - Rational({h},3)), Rational({v.p},{v.q}))"],
             fig(T, [seg("A", "B", str(b)), seg("A", "C", str(b)), seg("B", "D"), seg("D", "C"), seg("A", "D", str(h)), right("D", "A", "C")]))


@H.kind("figure", 3, [(14, 15), (16, 18), (18, 21)])
def _(ab, m):
    T = {"A": (0.0, 0.0), "B": (float(ab), 0.0), "F": (ab / 2, 0.0), "C": (ab / 2 + m * math.cos(rad(70)), m * math.sin(rad(70)))}
    T["G"] = centroid(T)
    T |= {"M": mid(T["B"], T["C"]), "N": mid(T["A"], T["C"]), "K": mid(T["A"], T["G"]), "L": mid(T["B"], T["G"])}
    cg = Q(2 * m, 3)
    v = ab + cg
    near(sum(dist(T[x], T[y]) for x, y in ("KL", "LM", "MN", "NK")), v)
    return P(f"$ABC$ гурвалжны $AM$, $BN$, $CF$ медианууд $G$ цэгт огтлолцоно. $K$, $L$ нь $AG$, $BG$-ийн дундаж цэгүүд. $AB = {ab}$, $CF = {m}$ бол $KLMN$ дөрвөн өнцөгтийн периметрийг олоорой.",
             f"The medians $AM$, $BN$ and $CF$ of triangle $ABC$ meet at $G$. $K$ and $L$ are the midpoints of $AG$ and $BG$. $AB = {ab}$ and $CF = {m}$. Find the perimeter of the quadrilateral $KLMN$.",
             n(v),
             [(n(ab + m), "whole-median", ("$LM$, $KN$ нь $CF$-ийн биш, $CG$-ийн хагас.", "$LM$ and $KN$ are half of $CG$, not half of $CF$.")),
              (n(v / 2), "one-side-only", ("Энэ бол зөвхөн $KL + LM$.", "That is only $KL + LM$.")),
              (n(ab + Q(m, 3)), "ratio-reversed", ("$CG$ нь медианы $\\frac{2}{3}$ байдаг.", "$CG$ is $\\frac{2}{3}$ of the median."))],
             (f"$KL$ нь $ABG$-ийн, $MN$ нь $ABC$-ийн дундаж шугам: $KL = MN = {ab} \\div 2 = {ab // 2}$. $LM$ нь $BCG$-ийн, $KN$ нь $ACG$-ийн дундаж шугам: $LM = KN = \\frac{{1}}{{2}}CG$. $CG = \\frac{{2}}{{3}} \\cdot {m} = {rat(cg)}$. Периметр нь ${ab} + {rat(cg)} = {rat(v)}$.",
              f"$KL$ is a midsegment of $ABG$ and $MN$ of $ABC$: $KL = MN = {ab} \\div 2 = {ab // 2}$. $LM$ is a midsegment of $BCG$ and $KN$ of $ACG$: $LM = KN = \\frac{{1}}{{2}}CG$. $CG = \\frac{{2}}{{3}} \\cdot {m} = {rat(cg)}$. The perimeter is ${ab} + {rat(cg)} = {rat(v)}$."),
             ("Тал бүр аль гурвалжны дундаж шугам болохыг олоорой.", "Find the triangle in which each side is a midsegment."),
             [f"Eq(2*Rational({ab},2) + 2*Rational(1,2)*Rational(2*{m},3), {v})"],
             fig(T, [*tri(), seg("A", "M"), seg("B", "N"), seg("C", "F"), *[seg(x, y, color="accent") for x, y in ("KL", "LM", "MN", "NK")]], height=290))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Туслах хэрчим нэмж зурах эсвэл талбайг хоёр янзаар бичих санаа хэрэг болно.", "It helps to draw an extra segment or to write one area in two ways."),
         ("Гурвалжны хэд хэдэн чанарыг шинэ нөхцөлд хослуулах.", "Combine several properties of a triangle in an unfamiliar setting."),
         ("Медианыг хоёр дахин уртасгах, талбайг хэсгүүдийн нийлбэрээр бичих, тэнцүү гурвалжин олох.", "Double a median, write an area as a sum of parts, find congruent triangles."))


@X.kind("figure", 3, [("h", 3, 4, 5), ("x", 4, 6, 5), ("h", 4, 7, 6)])
def _(ask, p, q, r):
    h = p + q + r
    a = 2 * h / math.sqrt(3)
    T = {"A": (a / 2, float(h)), "B": (0.0, 0.0), "C": (a, 0.0), "P": ((2 * p + r) / math.sqrt(3), float(r))}
    T["e_"], T["f_"], T["d_"] = foot(T["P"], T["A"], T["B"]), foot(T["P"], T["A"], T["C"]), (T["P"][0], 0.0)
    near(dist(T["P"], T["e_"]), p), near(dist(T["P"], T["f_"]), q)
    pre = ("$P$ цэг $ABC$ адил талт гурвалжны дотор оршино. ", "$P$ is a point inside the equilateral triangle $ABC$. ")
    if ask == "h":
        st = (pre[0] + f"$P$-ээс $AB$, $AC$, $BC$ тал хүртэлх зай харгалзан ${p}$, ${q}$, ${r}$ бол гурвалжны өндрийг олоорой.", pre[1] + f"The distances from $P$ to the sides $AB$, $AC$ and $BC$ are ${p}$, ${q}$ and ${r}$ in this order. Find the altitude of the triangle.")
        ans, end = h, f"${p} + {q} + {r} = {h}$."
        w = [(n(3 * max(p, q, r)), "wrong-centre", ("$P$ нь багтсан тойргийн төв биш. Гурван зай өөр өөр.", "$P$ is not the incentre. The three distances differ.")),
             (n(p + q), "one-side-only", ("$BC$ хүртэлх зайг орхижээ.", "The distance to $BC$ was left out.")),
             (n(2 * h), "ratio-reversed", ("Илүү нэг удаа хоёр дахин авчээ.", "It was doubled once too often."))]
    else:
        st = (pre[0] + f"Гурвалжны өндөр ${h}$, $P$-ээс $AB$, $AC$ тал хүртэлх зай харгалзан ${p}$, ${q}$ бол $BC$ хүртэлх зайг олоорой.", pre[1] + f"The altitude of the triangle is ${h}$, and the distances from $P$ to $AB$ and $AC$ are ${p}$ and ${q}$ in this order. Find its distance from $BC$.")
        ans, end = r, f"${h} - {p} - {q} = {r}$."
        w = [(n(p + q), "between", ("Энэ бол өгсөн хоёр зайн нийлбэр. Өндрөөс хасах үлдлээ.", "That is the sum of the two given distances. Take it from the altitude.")),
             (n(h - p), "one-side-only", ("$AC$ хүртэлх зайг хасаагүй байна.", "The distance to $AC$ was not taken away.")),
             (n(h - q), "one-side-only", ("$AB$ хүртэлх зайг хасаагүй байна.", "The distance to $AB$ was not taken away."))]
    return P(*st, n(ans), w,
             ("Талыг $a$, өндрийг $h$, $P$-ээс талууд хүртэлх зайг $x$, $y$, $z$ гэе. $PAB$, $PAC$, $PBC$ гурвалжны талбайн нийлбэр бүтэн талбай болно: $\\frac{1}{2}ax + \\frac{1}{2}ay + \\frac{1}{2}az = \\frac{1}{2}ah$. Эндээс $x + y + z = h$. " + end,
              "Let $a$ be the side, $h$ the altitude, and $x$, $y$, $z$ the distances from $P$ to the sides. The areas of $PAB$, $PAC$ and $PBC$ make up the whole area: $\\frac{1}{2}ax + \\frac{1}{2}ay + \\frac{1}{2}az = \\frac{1}{2}ah$. Hence $x + y + z = h$. " + end),
             ("$P$-г гурван оройтой холбоод талбайг бичээрэй.", "Join $P$ to the three corners and write the area."),
             [f"Eq({p}+{q}+{r}, {h})"],
             fig(T, [*tri(), seg("P", "e_", str(p)), seg("P", "f_", str(q)), seg("P", "d_", str(r) if ask == "h" else None), right("e_", "P", "B" if p == 3 else "A"), right("f_", "P", "A"), right("d_", "P", "C")], height=240))


@X.kind("reverse", 3, [(5, 9, 8), (7, 11, 10), (8, 14, 12)])
def _(c, b, a):
    T = sss(a, b, c)
    T["M"] = mid(T["B"], T["C"])
    lo, hi = Q(b - c, 2), Q(b + c, 2)
    assert lo < dist(T["A"], T["M"]) < hi
    return P(f"$ABC$ гурвалжны $AB = {c}$, $AC = {b}$, $BC$-ийн урт мэдэгдэхгүй. $AM$ медианы урт $m$ ямар утга авч болох вэ? Хариуг давхар тэнцэтгэл бишээр бичээрэй.",
             f"In triangle $ABC$, $AB = {c}$, $AC = {b}$ and the length of $BC$ is unknown. What values can the length $m$ of the median $AM$ take? Write a double inequality.",
             f"${rat(lo)} < m < {rat(hi)}$",
             [(f"${b - c} < m < {b + c}$", "not-halved", ("Энэ нь $BC$ талын, мөн $2m$-ийн муж. Хагаслах хэрэгтэй.", "That is the range of $BC$, and also of $2m$. It has to be halved.")),
              (f"$0 < m < {rat(hi)}$", "difference-forgotten", ("Доод хязгаар бас бий. Гурвалжны тэнцэтгэл бишийн ялгаврыг ашиглаарай.", "There is a lower end too. Use the difference in the triangle inequality.")),
              (f"${c} < m < {b}$", "between-sides", ("Медиан хоёр талын аль алинаас нь богино ч байж болно.", "A median can be shorter than both of the sides."))],
             (f"$AM$-ийг $M$-ээс цааш $D$ цэг хүртэл, $MD = AM$ байхаар уртасгана. $ABM$, $DCM$ гурвалжин хоёр тал, хоорондох өнцгөөрөө тэнцүү тул $CD = AB = {c}$. $ACD$ гурвалжинд ${b} - {c} < AD < {b} + {c}$, $AD = 2m$. Эндээс ${rat(lo)} < m < {rat(hi)}$.",
              f"Extend $AM$ beyond $M$ to $D$ with $MD = AM$. Triangles $ABM$ and $DCM$ are congruent by two sides and the angle between them, so $CD = AB = {c}$. In triangle $ACD$, ${b} - {c} < AD < {b} + {c}$ and $AD = 2m$. Hence ${rat(lo)} < m < {rat(hi)}$."),
             ("Медианыг $M$-ээс цааш өөрийнх нь уртаар үргэлжлүүлээрэй.", "Extend the median beyond $M$ by its own length."),
             [f"Eq(Rational({b}-{c},2), {lo})", f"Eq(Rational({c}+{b},2), {hi})"],
             fig(T, [seg("A", "B", str(c)), seg("A", "C", str(b)), seg("B", "M", ticks=1), seg("M", "C", ticks=1), seg("A", "M", "m")]))


@X.kind("figure", 3, [(48, 60), (62, 50), (76, 44)])
def _(a, b):
    y, h = Q(a + b, 2), Q(a, 2)  # half the exterior angle at C
    T = by_angles(b, 180 - a - b, a=7)
    T["D"] = (11.5, 0.0)
    T["E"] = meet(T["B"], (math.cos(rad(b / 2)), math.sin(rad(b / 2))), T["C"], (7 + math.cos(rad(y)), math.sin(rad(y))))
    near(angle(T["E"], T["B"], T["C"]), h)
    near(angle(T["C"], T["A"], T["E"]), angle(T["C"], T["E"], T["D"]))
    return P(f"$ABC$ гурвалжны $\\angle A = {a}^\\circ$. $D$ цэг $BC$-ийн $C$-ээс цаашх үргэлжлэл дээр оршино. $\\angle ABC$ ба $\\angle ACD$-ийн биссектрисүүд $E$ цэгт огтлолцоно. $\\angle BEC$ хэдэн градус вэ?",
             f"In triangle $ABC$, $\\angle A = {a}^\\circ$. $D$ lies on $BC$ extended beyond $C$. The bisectors of $\\angle ABC$ and $\\angle ACD$ meet at $E$. How many degrees is $\\angle BEC$?",
             n(h),
             [(n(a), "not-halved", ("Хагас өнцгүүдийн зөрүү $\\angle A$-ийн хагастай тэнцэнэ.", "The difference of the half angles is half of $\\angle A$.")),
              (n(90 + h), "wrong-centre", ("Энэ нь хоёр дотоод өнцгийн биссектрисийн хоорондох өнцөг. Энд нэг нь гадаад өнцгийнх.", "That is the angle between the bisectors of two interior angles. Here one belongs to an exterior angle.")),
              (n(90 - h), "wrong-centre", ("Энэ нь хоёр гадаад өнцгийн биссектрисийн хоорондох өнцөг. $B$ дээр дотоод өнцөг байна.", "That is the angle between the bisectors of two exterior angles. At $B$ the angle is interior."))],
             (f"$\\angle ABC = 2x$, $\\angle ACD = 2y$ гэе. $\\angle ACD$ нь $ABC$-ийн гадаад өнцөг: $2y = {a} + 2x$, $y - x = {rat(h)}$. $\\angle ECD = y$ нь $EBC$-ийн гадаад өнцөг: $y = x + \\angle BEC$. Иймд $\\angle BEC = y - x = {rat(h)}^\\circ$.",
              f"Let $\\angle ABC = 2x$ and $\\angle ACD = 2y$. $\\angle ACD$ is an exterior angle of $ABC$: $2y = {a} + 2x$, so $y - x = {rat(h)}$. $\\angle ECD = y$ is an exterior angle of $EBC$: $y = x + \\angle BEC$. So $\\angle BEC = y - x = {rat(h)}^\\circ$."),
             ("$ABC$ ба $EBC$ гурвалжинд гадаад өнцгийн теоремыг тус тус бичээрэй.", "Write the exterior angle theorem for triangle $ABC$ and for triangle $EBC$."),
             [f"Eq(Rational({a} + {b},2) - Rational({b},2), {h})"],
             fig(T, [seg("A", "B"), seg("A", "C"), seg("B", "D"), seg("B", "E", dashed=True), seg("C", "E", dashed=True), ang("B", "D", "E", arcs=1), ang("B", "E", "A", arcs=1), ang("C", "A", "E", arcs=2), ang("C", "E", "D", arcs=2)], height=240))


@X.kind("figure", 3, [(13, 15, 14), (11, 17, 16), (10, 19, 15)])
def _(c, b, a):
    T = sss(a, b, c)
    I = incentre(T)
    v = Q(b - c, 2)
    T |= {"i_": I, "D": (I[0], 0.0), "M": (a / 2, 0.0)}
    near(a / 2 - I[0], v)
    return P(f"$ABC$ гурвалжинд багтсан тойрог $BC$ талыг $D$ цэгт шүргэнэ. $M$ нь $BC$-ийн дундаж цэг, $AB = {c}$, $AC = {b}$. $BC$-ийн урт өгөгдөөгүй ч $DM$-ийг олж болно. $DM$ хэд вэ?",
             f"The incircle of triangle $ABC$ touches side $BC$ at $D$. $M$ is the midpoint of $BC$, $AB = {c}$ and $AC = {b}$. The length of $BC$ is not given, but $DM$ can still be found. What is $DM$?",
             nd(v),
             [(n(b - c), "not-halved", ("Энэ бол $DC - DB$. $D$-ээс дундаж цэг хүртэлх зай түүний хагас.", "That is $DC - DB$. The distance from $D$ to the midpoint is half of it.")),
              (n(0), "same-line", ("Шүргэх цэг зөвхөн $AB = AC$ үед дундаж цэгтэй давхцана.", "The point of contact is the midpoint only when $AB = AC$.")),
              (n(Q(b + c, 2)), "added", ("Талуудыг нэмэхгүй. $DC$ ба $DB$-ийн зөрүүг ашиглаарай.", "The sides are not added. Use the difference of $DC$ and $DB$."))],
             (f"Багтсан тойргийн төвөөс талуудад татсан перпендикуляруудаар тэнцүү тэгш өнцөгт гурвалжнууд үүсэх тул орой бүрээс шүргэх цэгүүд хүртэлх хоёр хэрчим тэнцүү. $AC - AB$ зөрүүнд $A$ талын тэнцүү хэсгүүд хураагдаж $DC - DB = {b} - {c} = {b - c}$ үлдэнэ. $DC = MC + DM$, $DB = MB - DM$ тул $2DM = {b - c}$, $DM = {d(v)}$.",
              f"The perpendiculars from the incentre to the sides make pairs of congruent right triangles, so the two segments from each vertex to the points of contact are equal. In $AC - AB$ the equal parts at $A$ cancel and $DC - DB = {b} - {c} = {b - c}$ is left. As $DC = MC + DM$ and $DB = MB - DM$, $2DM = {b - c}$ and $DM = {d(v)}$."),
             ("Орой бүрээс хоёр шүргэх цэг хүртэлх хэрчмүүдийг харьцуулаарай.", "Compare the two segments from each vertex to the points of contact."),
             [f"Eq(Rational({b}-{c},2), Rational({v.p},{v.q}))", f"Eq(Rational({a},2) - Rational({a}+{c}-{b},2), Rational({v.p},{v.q}))"],
             fig(T, [seg("A", "B", str(c)), seg("A", "C", str(b)), seg("B", "C"), circle("i_", I[1])], height=230))


@X.kind("reverse", 3, [(15, 12, 10), (20, 20, 15), (35, 21, 15)])
def _(x, y, z):
    L = math.lcm(x, y, z)
    p, q, s = L // x, L // y, L // z
    assert p + q > s and p + s > q and q + s > p  # the triangle exists
    r = Q(L, p + q + s)
    f3 = f"\\frac{{1}}{{{x}}} + \\frac{{1}}{{{y}}} + \\frac{{1}}{{{z}}}"
    return P(f"Гурвалжны гурван өндөр ${x}$, ${y}$, ${z}$. Багтсан тойргийн радиусыг олоорой.",
             f"The three altitudes of a triangle are ${x}$, ${y}$ and ${z}$. Find the radius of its incircle.",
             n(r),
             [(n(Q(x + y + z, 3)), "average", ("Радиус өндрүүдийн дундаж биш. Талбайг өндрөөр ба радиусаар бичээрэй.", "The radius is not the average of the altitudes. Write the area with the altitudes and with the radius.")),
              (n(r / 2), "full-perimeter", ("$A = rs$-д $s$ нь хагас периметр гэдгийг шалгаарай.", "Check that $s$ in $A = rs$ is half the perimeter.")),
              (n(1 / r), "reciprocal", ("Энэ бол $\\frac{1}{r}$. Урвуу тоог нь авна.", "That is $\\frac{1}{r}$. Take its reciprocal."))],
             (f"Талбай $A$ бол талууд нь $\\frac{{2A}}{{{x}}}$, $\\frac{{2A}}{{{y}}}$, $\\frac{{2A}}{{{z}}}$. Хагас периметр $s = A\\left({f3}\\right)$. Үүнийг $A = rs$-д орлуулж $A$-г хураавал $\\frac{{1}}{{r}} = {f3} = {rat(1 / r)}$. Эндээс $r = {rat(r)}$.",
              f"If the area is $A$, the sides are $\\frac{{2A}}{{{x}}}$, $\\frac{{2A}}{{{y}}}$ and $\\frac{{2A}}{{{z}}}$. Half the perimeter is $s = A\\left({f3}\\right)$. Put it into $A = rs$ and cancel $A$: $\\frac{{1}}{{r}} = {f3} = {rat(1 / r)}$. Hence $r = {rat(r)}$."),
             ("Тал бүрийг талбай $A$ ба өндрөөр илэрхийлээрэй.", "Express each side by the area $A$ and its altitude."),
             [f"Eq(1/(Rational(1,{x}) + Rational(1,{y}) + Rational(1,{z})), {r})"])


@X.kind("figure", 3, [(65,), (72,), (58,)])
def _(a):
    b = 135 - a
    T = by_angles(b, 45)
    T |= {"D": foot(T["A"], T["B"], T["C"]), "F": foot(T["C"], T["A"], T["B"])}
    T["H"] = meet(T["A"], T["D"], T["C"], T["F"])
    near(dist(T["C"], T["H"]), dist(T["A"], T["B"]))
    assert max(a, b) < 90
    iso = ("$ABC$ адил хажуут гэж өгөөгүй. $CH = AB$ нөхцөлийг ашиглаарай.", "Nothing says that $ABC$ is isosceles. Use the condition $CH = AB$.")
    return P(f"$ABC$ хурц өнцөгт гурвалжны $AD$, $CF$ өндрүүд $H$ цэгт огтлолцоно. $CH = AB$, $\\angle BAC = {a}^\\circ$ бол $\\angle ABC$ хэдэн градус вэ?",
             f"The altitudes $AD$ and $CF$ of the acute triangle $ABC$ meet at $H$. $CH = AB$ and $\\angle BAC = {a}^\\circ$. How many degrees is $\\angle ABC$?",
             n(b),
             [(n(45), "between", ("Энэ бол $\\angle ACB$. Гурвалжны өнцгийн нийлбэрийг ашиглаарай.", "That is $\\angle ACB$. Use the angle sum of the triangle.")),
              (n(90 - a), "between", ("Энэ бол $\\angle ACF$.", "That is $\\angle ACF$.")),
              (n(180 - 2 * a), "isosceles-assumed", iso), (n(a), "isosceles-assumed", iso)],
             (f"$\\angle DCH = 90^\\circ - \\angle B = \\angle DAB$. $CDH$, $ADB$ тэгш өнцөгт гурвалжны гипотенузууд $CH = AB$ тул гурвалжнууд тэнцүү, $CD = AD$. $ADC$ нь адил хажуут тэгш өнцөгт гурвалжин: $\\angle C = 45^\\circ$. $\\angle ABC = 180 - {a} - 45 = {b}^\\circ$.",
              f"$\\angle DCH = 90^\\circ - \\angle B = \\angle DAB$. The right triangles $CDH$ and $ADB$ have equal hypotenuses $CH = AB$, so they are congruent and $CD = AD$. $ADC$ is an isosceles right triangle: $\\angle C = 45^\\circ$. $\\angle ABC = 180 - {a} - 45 = {b}^\\circ$."),
             ("$CDH$ ба $ADB$ гурвалжнуудыг харьцуулаарай.", "Compare triangles $CDH$ and $ADB$."),
             [f"Eq(180 - {a} - 45, {b})"],
             fig(T, [*tri(), seg("A", "D"), seg("C", "F"), right("D", "A", "C"), right("F", "C", "B")], height=250))


PARTS = [A, B, C, D, E_, F_, G, H, X]
