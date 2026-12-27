# -*- coding: utf-8 -*-
"""Integrated Math 2 · Similarity and dilations.

Skill: carry out and recognise a dilation from its centre and scale factor,
find a similar pair by the angle-angle test, turn it into one proportion, and
move between lengths, areas and volumes with k, k^2 and k^3.
What goes wrong: coordinates multiplied when the centre is not the origin, a
part of a side set against a whole side, letters written in an order that pairs
the wrong sides, a leg paired with the far piece of the hypotenuse, k used for
an area or a volume, an answer that cannot be true in life left standing.
Can do it: find the similar triangles hidden in a figure, a graph or a story,
write the equation they give (often a quadratic or a system), solve it and
decide which roots make sense.

Every figure is computed from the given measures and is to scale unless its
statement says otherwise. Nothing here needs trigonometry or circle theorems.
"""
from math import cos, hypot, isqrt, radians, sin, sqrt

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, ang, big, curve, dec, geo_fig, lin, note, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "similarity-and-dilations", "im2-sd"
TITLE = ("Төстэй байдал ба гомотет", "Similarity & Dilations")
BLURB = ("Гомотет ба масштабын коэффициент, ӨӨ шинж, талыг хуваах теорем, дундаж шугам, гипотенуз руу буулгасан өндөр, масштаб, шууд бус хэмжилт, талбай ба эзлэхүүний харьцаа.",
         "Dilations and scale factors, the AA criterion, the side-splitter theorem, midsegments, the altitude to the hypotenuse, scale, indirect measurement, area and volume scale.")
MASTERY = {
    "skill": ("Гомотетыг төв ба коэффициентээр нь хийж, ӨӨ шинжээр төстэй гурвалжин олж, урт, талбай, эзлэхүүнийг пропорцоор тооцно.",
              "Carry out a dilation from its centre and scale factor, find similar triangles by AA, and work out lengths, areas and volumes by proportion."),
    "mistakes": [
        ("Төв нь координатын эх биш байхад координатыг шууд үржүүлэх.", "Multiplying the coordinates when the centre is not the origin."),
        ("Пропорцод талын хэсгийг бүтэн талтай хольж бичих.", "Mixing a piece of a side with a whole side in a proportion."),
        ("Төстэйн бичлэгт үсгийн дарааллыг буруу бичиж, харгалзахгүй талуудыг хослуулах.", "Writing the letters in the wrong order and pairing sides that do not correspond."),
        ("Катетыг гипотенузын нөгөө хэсэгтэй хослуулах.", "Pairing a leg with the far piece of the hypotenuse."),
        ("Талбай ба эзлэхүүнийг $k$ дахин л өөрчлөх.", "Scaling an area or a volume only by $k$."),
    ],
    "canDo": ("Зураг, график, өгүүлбэрт нуугдсан төстэй гурвалжнуудыг өөрөө олж, тэдгээрээс гарах тэгшитгэл эсвэл системийг бодож, хариу бодит утгатай эсэхийг шийднэ.",
              "Find the similar triangles hidden in a figure, a graph or a story, solve the equation or system they give, and decide whether the answer makes sense."),
}
WHY.update({
    "inverted": ("Харьцааг урвуугаар нь авчээ. $k$ нь дүрсийг эх дүрсэд хуваасан тоо.", "The ratio is upside down. $k$ is the image divided by the original."),
    "part-whole": ("Талын хэсгийг бүтэн талтай хольжээ.", "A piece of a side was mixed with a whole side."),
    "added": ("Төстэй дүрсийн уртууд ижил тоогоор үржигдэнэ, ижил тоо нэмэгдэхгүй.", "Lengths of similar figures are multiplied by one number. The same number is not added."),
    "one-of-two": ("Хоёр боломжийн нэгийг орхижээ.", "One of the two possibilities is missing."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "area-once": ("Талбай $k$ биш, $k^2$ дахин өөрчлөгдөнө.", "An area changes $k^2$ times, not $k$ times."),
    "rounded-down": ("Доош нь бүхэлчилжээ. Энэ тоо нөхцөлийг арай хангахгүй.", "This was rounded down. It falls just short of the condition."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "far-piece": ("Катетыг гипотенузын нөгөө хэсэгтэй хослуулжээ. Катеттай залгаа хэсгийг авна.", "The leg was paired with the far piece of the hypotenuse. Use the piece next to that leg."),
    "extra-root": ("Энэ нь тэгшитгэлийн шийд боловч урт сөрөг болно.", "That solves the equation, but it makes a length negative."),
    "missed": ("Нөхцөлийг хангах нэгийг орхижээ. Бүгдийг нь шалгаарай.", "One that fits was left out. Test every one."),
    "too-many": ("Нөхцөлийг хангахгүй нэгийг оруулжээ.", "One that does not fit was included."),
    "opposite": ("Яг эсрэгийг нь бичжээ. Эдгээр нь нөхцөлийг хангахгүй.", "This is the opposite list. These do not fit."),
    "example": ("Өөр хэмжээтэй хэд хэдэн жишээ авч шалгаарай.", "Try several examples of different sizes."),
})
THREE = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    return f"${dec(v)}$"


def u(v, mn, en, f=None):
    """A value with its unit, a decimal when it ends."""
    v = Q(v)
    if f is None:
        try:
            s = dec(v)
        except AssertionError:
            s = rat(v)
    else:
        s = f(v)
    if v.q == 1 and v >= 10000:
        s = big(v)
    return (f"${s}$ {mn}", f"${s}$ {en}")


def bi(t):
    return (t, t)


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def pr(p):
    return f"${pt(*p)}$"


def Y(m, b):
    return f"$y = {lin(m, b)}$"


def fp(p, l=None):
    return (float(p[0]), float(p[1]), *([l] if l else []))


def tri(AB, AC, BC):
    """A above, B at the origin, C on the right, from the three sides."""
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


def foot(p, a, b):
    """The foot of the perpendicular from p to the line ab."""
    t = ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / dist(a, b) ** 2
    return on(a, b, t)


def right_tri(p, q):
    """A right triangle with the hypotenuse AB = p + q below and the altitude foot H at distance p from A."""
    p, q = float(p), float(q)
    T = {"A": (0.0, 0.0), "B": (p + q, 0.0), "H": (p, 0.0), "C": (p, sqrt(p * q))}
    near(dist(T["A"], T["C"]) ** 2 + dist(T["B"], T["C"]) ** 2, (p + q) ** 2)
    return T


def area(ps):
    return abs(sum(Q(a[0]) * b[1] - Q(b[0]) * a[1] for a, b in zip(ps, ps[1:] + ps[:1]))) / 2


def close(ps):
    return [fp(p) for p in [*ps, ps[0]]]


def alt_fig(p, q, height=150, show="ABCH", extra=(), more=None, **lab):
    """The right triangle with its altitude; lab: AC=, BC=, AH=, HB=, CH= labels."""
    T = right_tri(p, q) | (more or {})
    g = lambda k: lab.get(k)
    o = [seg("A", "C", g("AC")), seg("C", "B", g("BC")), seg("A", "H", g("AH")), seg("H", "B", g("HB")), seg("H", "C", g("CH")),
         ang("C", "A", "B", right=True), ang("H", "C", "B", right=True), *extra]
    return geo_fig(T, o, show=show, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Гомотет: төв ба коэффициент", "Dilations: centre and scale factor"),
         ("$k > 0$ бол гомотет нь цэгийг төвөөс гарсан цацраг дагуу зөөж, төв хүртэлх зайг $k$ дахин өөрчилнө. $k < 0$ бол дүрс нь төвийн нөгөө талд гарч, зай $|k|$ дахин өөрчлөгдөнө.", "If $k > 0$, a dilation moves a point along the ray from the centre and multiplies its distance from the centre by $k$. If $k < 0$, the image is on the other side of the centre and the distance is multiplied by $|k|$."),
         ("Дүрсийн байрлал, гомотетын төв, масштабын коэффициентийн нэгийг нөгөөгөөр нь олох.", "Find the image, the centre or the scale factor of a dilation from the others."),
         ("Төв $C$ бол $CP' = k \\cdot CP$. Координатаар: $P$-ээс $C$-г хасаж, $k$-гаар үржүүлээд, $C$-г буцааж нэмнэ. $P'$ нь $P$-ийн дүрс.", "With centre $C$ we have $CP' = k \\cdot CP$. In coordinates: subtract $C$ from $P$, multiply by $k$, then add $C$ back. $P'$ is the image of $P$."))


@A.kind("figure", 1, [((-4, -3), (-1, -1), dict(K=(2, 1), L=(1, 2), M=(5, 3), N=(-7, -5), T=(4, 1))),
                      ((5, 4), (1, 2), dict(K=(3, 3), L=(-1, 1), M=(-3, 3), N=(7, 5), T=(-5, -1))),
                      ((-2, 5), (0, 1), dict(K=(3, -5), L=(-1, 3), M=(2, -2), N=(-3, 7), T=(5, -4)))])
def _(C, a, pts):
    vx, vy = a[0] - C[0], a[1] - C[1]
    good, k = [], {}
    for c, (x, y) in pts.items():
        dx, dy = x - C[0], y - C[1]
        if dx * vy == dy * vx and Q(dx, vx) > 0:
            good.append(c)
            k[c] = Q(dx, vx)
    assert "N" not in good and len(good) >= 2
    bad = [c for c in pts if c not in good and c != "N"]
    alls = lambda s: ls([c for c in pts if c in s])
    return P("Зурагт гомотетын төв $P$ ба $A$ цэгийг үзүүлэв. Масштабын коэффициент $k > 0$ нь мэдэгдэхгүй. $K$, $L$, $M$, $N$, $T$ цэгийн дотроос $A$-гийн дүрс байж болох бүх цэгийн үсгийг бичээрэй.",
             "The figure shows the centre $P$ of a dilation and a point $A$. The scale factor $k > 0$ is not known. Write the letters of all the points among $K$, $L$, $M$, $N$, $T$ that can be the image of $A$.",
             alls(good), [(alls(good + ["N"]), "too-many", ("$N$ цэг төвийн нөгөө талд байна. Тэнд хүрэхийн тулд $k$ сөрөг байх ёстой.", "$N$ is on the other side of the centre. That would need a negative $k$.")),
                          (alls(good + bad[:1]), "too-many", (f"${bad[0]}$ цэг $PA$ цацраг дээр оршихгүй. Торын нүдээр шалгаарай.", f"${bad[0]}$ is not on the ray $PA$. Check it with the squares of the grid.")),
                          (alls(good[1:]), "missed"), (alls(bad), "opposite")],
             ("Дүрс нь $P$-ээс $A$-г дайрсан цацраг дээр байна. " + ", ".join(f"${c}$: $k = {rat(k[c])}$" for c in good) + ". Бусад цэг энэ цацраг дээр оршихгүй.",
              "The image lies on the ray from $P$ through $A$. " + ", ".join(f"${c}$: $k = {rat(k[c])}$" for c in good) + ". The other points are not on this ray."),
             ("$P$-ээс $A$ хүрэх хэвтээ ба босоо алхмыг тоолж, цэг бүрийнхтэй жишээрэй.", "Count the steps across and up from $P$ to $A$ and compare them with those of each point."),
             [*[f"Eq({(pts[c][0]-C[0])*vy}, {(pts[c][1]-C[1])*vx})" for c in good], *[f"Ne({(pts[c][0]-C[0])*vy}, {(pts[c][1]-C[1])*vx})" for c in bad], f"{(pts['N'][0]-C[0])*vx} < 0"],
             fig=plane(x=(-8, 8), y=(-8, 8), points=[(*C, "P"), (*a, "A"), *[(*v, c) for c, v in pts.items()]]))


@A.kind("reverse", 2, [(12, 3), (10, 4), (8, 6)])
def _(r, m):
    a, b = Q(r - m, r), Q(r + m, r)
    s = lambda x, y: f"${rat(x)},\\ {rat(y)}$"
    return P(f"$O$ төвтэй гомотет $A$ цэгийг $A'$ цэгт буулгана. $OA = {r}$ см, $AA' = {m}$ см. Масштабын коэффициентийн боломжит хоёр утгыг бичээрэй.",
             f"A dilation with centre $O$ takes the point $A$ to $A'$. $OA = {r}$ cm and $AA' = {m}$ cm. Write the two possible values of the scale factor.",
             s(a, b), [(n(b), "one-of-two", ("$A'$ цэг $O$ ба $A$-гийн хооронд ч байж болно.", "$A'$ can also lie between $O$ and $A$.")),
                       (n(a), "one-of-two", ("$A'$ цэг $A$-гийн цаана ч байж болно.", "$A'$ can also lie beyond $A$.")),
                       (n(Q(m, r)), "halfway", ("Энэ нь $AA'$ ба $OA$-гийн харьцаа. Коэффициентэд $OA'$ хэрэгтэй.", "That is the ratio of $AA'$ to $OA$. The scale factor needs $OA'$.")),
                       (s(1 / b, 1 / a), "inverted")],
             (f"$A'$ нь $O$, $A$ хоёрын хооронд бол $OA' = {r} - {m} = {r-m}$, $k = {F(r-m, r)}" + (f" = {rat(a)}" if a.q != r else "") + f"$. $A'$ нь $A$-гийн цаана бол $OA' = {r} + {m} = {r+m}$, $k = {F(r+m, r)}" + (f" = {rat(b)}" if b.q != r else "") + "$.",
              f"If $A'$ is between $O$ and $A$, $OA' = {r} - {m} = {r-m}$ and $k = {F(r-m, r)}" + (f" = {rat(a)}" if a.q != r else "") + f"$. If $A'$ is beyond $A$, $OA' = {r} + {m} = {r+m}$ and $k = {F(r+m, r)}" + (f" = {rat(b)}" if b.q != r else "") + "$."),
             ("$O$-оос гарсан цацраг дээр $A$-гаас ийм зайд хэдэн цэг байх вэ?", "How many points of the ray from $O$ are this far from $A$?"),
             [f"Eq(Abs({S(a)}*{r} - {r}), {m})", f"Eq(Abs({S(b)}*{r} - {r}), {m})", f"{r} > {m}"])


@A.kind("figure", 2, [((1, 1), (3, 2), -1, 8), ((-4, 3), (-2, 2), 1, -2), ((6, -2), (2, 0), 2, 1)])
def _(C, a, m, b):
    vx, vy = a[0] - C[0], a[1] - C[1]
    k = Q(m * C[0] + b - C[1], 1) / (vy - m * vx)
    img = (C[0] + k * vx, C[1] + k * vy)
    assert k > 0 and img[1] == m * img[0] + b and all(v.q == 1 for v in map(Q, img))
    o = Q(img[0], a[0])
    return P("Зурагт $P$ төвтэй гомотет $A$ цэгийг $l$ шулуун дээр буулгана. Масштабын коэффициентийг олоорой.",
             "In the figure a dilation with centre $P$ takes the point $A$ to a point of the line $l$. Find the scale factor.",
             n(k), [(n(1 / k), "inverted"), (n(k - 1), "halfway", ("$AA'$-г $PA$-д хуваажээ. Дүрс хүртэлх зайг төвөөс нь хэмжинэ.", "This divides $AA'$ by $PA$. The distance to the image is measured from the centre.")),
                    (n(k + 1), "arith", ("$A$-гаас цааш $k$ ширхэг ижил алхам хийжээ. Зайг $P$-ээс тоолно.", "The equal steps were counted on from $A$. Count the distance from $P$.")), (n(o), "wrong-centre", ("Координатуудыг шууд хуваажээ. Төв нь координатын эх биш.", "The coordinates were simply divided. The centre is not the origin."))],
             (f"$PA$ цацраг $l$ шулууныг ${pt(*img)}$ цэгт огтолно. $P$-ээс хэвтээ чиглэлд $A$ хүртэл ${abs(vx)}$, дүрс хүртэл ${rat(abs(k*vx))}$ нэгж тул $k = {F(rat(abs(k*vx)), abs(vx))} = {rat(k)}$.",
              f"The ray $PA$ meets the line $l$ at ${pt(*img)}$. Measured across from $P$, it is ${abs(vx)}$ units to $A$ and ${rat(abs(k*vx))}$ units to the image, so $k = {F(rat(abs(k*vx)), abs(vx))} = {rat(k)}$."),
             ("$P$-ээс $A$-г дайруулан цацраг үргэлжлүүлж, хаана шулуунд хүрэхийг хараарай.", "Extend the ray from $P$ through $A$ and see where it reaches the line."),
             [f"Eq({C[1]}+({S(k)})*({vy}), ({m})*({C[0]}+({S(k)})*({vx}))+({b}))"],
             fig=plane(x=(-8, 8), y=(-8, 8), lines=[(m, b, "l")], points=[(*C, "P"), (*a, "A")]))


RULES = [([("3x", "3y", 1), ("2x", "3y", 0), ("x + 4", "y + 4", 0), ("2x - 1", "2y + 5", 1), ("\\frac{x}{2}", "\\frac{y}{2}", 1)],),
         ([("x + 3", "2y", 0), ("4x + 1", "4y", 1), ("x", "3y", 0), ("x - 5", "y + 2", 0), ("-2x", "-2y", 1)],),
         ([("\\frac{x}{2} + 2", "\\frac{y}{2} - 1", 1), ("2x", "y + 2", 0), ("3x - 6", "3y - 6", 1), ("x - 6", "y - 6", 0), ("4x", "4y + 3", 1)],)]


@A.kind("compare", 2, RULES)
def _(R):
    x, y = sp.symbols("x y")
    good = []
    for i, (p, q, g) in enumerate(R, 1):
        f = lambda t: sp.sympify(t.replace("\\frac{x}{2}", "x/2").replace("\\frac{y}{2}", "y/2").replace("2x", "2*x").replace("3x", "3*x").replace("4x", "4*x").replace("2y", "2*y").replace("3y", "3*y").replace("4y", "4*y"))
        kx, ky = f(p).coeff(x), f(q).coeff(y)
        assert (kx == ky and kx != 1) == bool(g), (p, q)
        if g:
            good.append(i)
    pure = [i for i in good if "+" not in "".join(R[i-1][:2]) and " - " not in "".join(R[i-1][:2])]
    shift = [i for i, r in enumerate(R, 1) if not r[2] and r[0][0] == "x" and r[1][0] == "y"]
    unequal = [i for i, r in enumerate(R, 1) if not r[2] and i not in shift]
    assert len(shift) == 1 and unequal
    T = table(["№", "$(x,\\ y)$"], [[f"${i}$", f"$({p},\\ {q})$"] for i, (p, q, g) in enumerate(R, 1)])
    Te = T.replace("№", "No.")
    return P(f"Хүснэгтийн дүрэм бүр $(x,\\ y)$ цэгийг бичсэн цэгт буулгана.{T}Ямар нэг төвтэй гомотет болох бүх дүрмийн дугаарыг бичээрэй.",
             f"Each rule in the table takes the point $(x,\\ y)$ to the point written there.{Te}Write the numbers of all the rules that are dilations with some centre.",
             ls(good), [(ls(pure if pure else good[:1]), "missed", ("Тоо нэмсэн дүрмийг орхижээ. Нэмсэн тоо зөвхөн төвийг өөр газар аваачна.", "A rule with an added number was left out. The added number only puts the centre somewhere else.")),
                        (ls(sorted(good + shift[:1])), "too-many", (f"${shift[0]}$ дугаартай дүрэм зөвхөн параллель зөөнө. Уртыг өөрчлөхгүй, хөдлөхгүй цэг байхгүй.", f"Rule ${shift[0]}$ is only a translation. It keeps all lengths, and no point stays in place.")),
                        (ls(sorted(good + unequal[:1])), "too-many", (f"${unequal[0]}$ дугаартай дүрэм хоёр чиглэлд өөр өөр тоогоор үржүүлнэ. Дүрс сунана.", f"Rule ${unequal[0]}$ multiplies by different numbers in the two directions. The figure is stretched.")),
                        (ls([i for i in range(1, 6) if i not in good]), "opposite")],
             ("Гомотетод $x$ ба $y$ хоёулаа $1$-ээс ялгаатай нэг ижил тоогоор үржигдэнэ. Нэмсэн тоо төвийн байрлалыг л өөрчилнө. Ийм дүрмүүд: " + ls(good) + ".",
              "In a dilation $x$ and $y$ are both multiplied by the same number, different from $1$. An added number only changes where the centre is. Such rules: " + ls(good) + "."),
             ("Дүрэм бүрд $x$ ба $y$ хэдээр үржигдэж байгааг жишээрэй.", "Compare what $x$ and $y$ are multiplied by in each rule."),
             [f"Eq({sum(r[2] for r in R)}, {len(good)})"])


@A.kind("figure", 2, [((4, 2), Q(-1, 2), (-6, 4)), ((2, 1), Q(-2), (-1, 3)), ((-1, 2), Q(-3), (2, 1))])
def _(a, k, b):
    a1, b1 = tuple(k * v for v in a), tuple(k * v for v in b)
    return P("Зурагт координатын эх дээр төвтэй гомотет $A$ цэгийг $A'$ цэгт буулгажээ. Энэ гомотет $B$ цэгийг ямар цэгт буулгах вэ? Координатыг бичээрэй.",
             "In the figure a dilation with centre at the origin takes $A$ to $A'$. To what point does it take $B$? Write the coordinates.",
             pr(b1), [(pr(tuple(-v for v in b1)), "sign-lost", ("$A'$ цэг төвийн эсрэг талд байгааг анзаараагүй. Коэффициент сөрөг.", "$A'$ is on the other side of the centre, so the scale factor is negative.")),
                      (pr(tuple(v / k for v in b)), "inverted"), (pr((b[0] + a1[0] - a[0], b[1] + a1[1] - a[1])), "added", ("$A$-г $A'$ болгосон шилжилтийг $B$-д нэмжээ. Гомотетод төвөөс холыг илүү их зөөнө.", "The move from $A$ to $A'$ was added to $B$. A dilation moves points farther from the centre by more."))],
             (f"$A{pt(*a)}$, $A'{pt(*a1)}$ тул $k = {rat(k)}$. Иймд $B{pt(*b)}$ цэг ${pt(*b1)}$ цэгт бууна.", f"$A{pt(*a)}$ and $A'{pt(*a1)}$, so $k = {rat(k)}$. So $B{pt(*b)}$ goes to ${pt(*b1)}$."),
             ("$A'$ цэг төвийн аль талд байгааг анхаараарай.", "Notice on which side of the centre $A'$ lies."),
             [f"Eq({S(a1[i])}*{b[i]}, {S(b1[i])}*({a[i]}))" for i in (0, 1)], fig=plane(x=(-8, 8), y=(-8, 8), points=[fp(a, "A"), fp(a1, "A'"), fp(b, "B")]))


@A.kind("figure", 3, [([(-2, 1), (3, -1), (1, 2)], (-8, 8), (-5, 5)), ([(-4, 1), (1, 3), (2, -1)], (-7, 7), (-6, 6)), ([(-1, 2), (2, 4), (5, -1)], (-4, 8), (-6, 6))])
def _(T, X, Y_):
    lim = lambda v, r: Q(r[1], v) if v > 0 else Q(r[0], v)
    kx, ky = min(lim(p[0], X) for p in T), min(lim(p[1], Y_) for p in T)
    k = min(kx, ky)
    c = next(p for p in T if k in (lim(p[0], X), lim(p[1], Y_)))
    # second way: the image fits for k, not for anything larger
    fits = lambda t: all(X[0] <= t * x <= X[1] and Y_[0] <= t * y <= Y_[1] for x, y in T)
    assert fits(k) and not fits(k + Q(1, 1000)) and kx != ky
    w = Q(X[1] - X[0], max(p[0] for p in T) - min(p[0] for p in T))
    frame = [(X[0], Y_[0]), (X[1], Y_[0]), (X[1], Y_[1]), (X[0], Y_[1])]
    return P("Зурагт компьютерийн дэлгэцийг цэнхэр тэгш өнцөгтөөр, түүн дээрх дүрсийг улбар шар гурвалжнаар үзүүлэв. Гурвалжныг координатын эх дээр төвтэй гомотетоор томруулна. Гурвалжин дэлгэцээс гарахгүй байх хамгийн их масштабын коэффициентийг олоорой.",
             "In the figure the blue rectangle is a computer screen and the orange triangle is a picture on it. The triangle is enlarged by a dilation with centre at the origin. Find the greatest scale factor for which the triangle does not go outside the screen.",
             n(k), [(n(max(kx, ky)), "one-direction", ("Зөвхөн нэг чиглэлийг шалгажээ. Нөгөө чиглэлд гурвалжин дэлгэцээс гарна.", "Only one direction was checked. In the other direction the triangle leaves the screen.")),
                    (n(w), "sizes-only", ("Дэлгэцийн өргөнийг гурвалжны өргөнд хуваажээ. Төв нь байрандаа үлдэх тул орой бүрийг тус тусад нь шалгана.", "The width of the screen was divided by the width of the triangle. The centre stays in place, so test each vertex.")),
                    (n(1 / k), "inverted"), (n(k + 1), "arith")],
             (f"Орой бүрийн координат $k$ дахин өөрчлөгдөнө. Хэвтээ чиглэлд $k \\le {rat(kx)}$, босоо чиглэлд $k \\le {rat(ky)}$. Хоёуланг нь хангах хамгийн их утга $k = {rat(k)}$. Тэр үед ${pt(*c)}$ орой дэлгэцийн ирмэгт хүрнэ.",
              f"Every coordinate of a vertex is multiplied by $k$. Across the screen we need $k \\le {rat(kx)}$, and up and down $k \\le {rat(ky)}$. The greatest value that satisfies both is $k = {rat(k)}$. Then the vertex ${pt(*c)}$ reaches the edge of the screen."),
             ("Орой бүрийн дүрс дэлгэцийн ирмэгт хэзээ хүрэхийг тооцоорой.", "Work out when the image of each vertex reaches the edge of the screen."),
             [f"Eq(Min({', '.join(S(lim(p[0], X)) for p in T)}, {', '.join(S(lim(p[1], Y_)) for p in T)}), {S(k)})"],
             fig=plane(x=(-8, 8), y=(-8, 8), paths=[close(T), close(frame)], blue=[1]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гомотет юуг өөрчилдөг вэ", "What a dilation changes"),
         ("Урт ба периметр $k$, талбай $k^2$ дахин өөрчлөгдөнө. Өнцөг хэвээр, шулуун өөртэйгөө параллель шулуунд бууна.", "Lengths and perimeters change $k$ times and areas $k^2$ times. Angles stay the same, and a line goes to a parallel line."),
         ("Гомотетын үр дүнг урт, талбай, шулуун, график дээр тооцох.", "Work out the effect of a dilation on lengths, areas, lines and graphs."),
         ("Дараалан хийсэн гомотетуудын коэффициент үржигдэнэ. Төвөөс татсан цацраг бүр дээр зай ижил $k$ дахин өөрчлөгдөнө.", "The scale factors of dilations done one after another are multiplied. On every ray from the centre the distance changes the same $k$ times."))


@B.kind("modelling", 1, [(2, 5, 600), (6, 2, 200), (4, 5, 500)])
def _(p, q, M):
    k = Q(q, p)
    v = lambda t: u(t, "м", "m")
    return P(f"Утасны дэлгэц дээр газрын зураг нээв. Зургийн хоёр цэг дээр хоёр хуруугаа тавихад хуруу хоорондын зай ${p}$ см байв. Хуруугаа тэр хоёр цэгээс салгалгүй {'дэлгэхэд' if k > 1 else 'ойртуулахад'} зай нь ${q}$ см болов. Анх дэлгэцийн $1$ см нь бодитоор ${M}$ м-ийг илэрхийлж байсан. Одоо дэлгэцийн $1$ см бодитоор хэдэн метрийг илэрхийлэх вэ?",
             f"A map is open on a phone. Two fingers are placed on two points of the map, ${p}$ cm apart. The fingers stay on those two points and are {'spread' if k > 1 else 'brought together'} until they are ${q}$ cm apart. At first $1$ cm on the screen stood for ${M}$ m. How many metres does $1$ cm on the screen stand for now?",
             v(M / k), [(v(M * k), "inverted", (f"Метрийг $k$-гаар үржүүлжээ. Зураг {'томрох' if k > 1 else 'жижгэрэх'} тусам $1$ см нь {'богино' if k > 1 else 'урт'} зайг илэрхийлнэ.", f"The metres were multiplied by $k$. When the map gets {'larger' if k > 1 else 'smaller'}, $1$ cm stands for a {'shorter' if k > 1 else 'longer'} distance.")),
                        (v(M), "unchanged", ("Зураг өөрчлөгдсөн ч бодит зай өөрчлөгдөөгүй. Тиймээс $1$ см-т харгалзах зай өөрчлөгдөнө.", "The map changed but the real distance did not. So the distance for $1$ cm changes.")),
                        (v(M / k ** 2), "arith", ("$k^2$ авчээ. Урт $k$ дахин өөрчлөгдөнө, $k^2$ нь талбайд хамаатай.", "This uses $k^2$. Lengths change $k$ times, and $k^2$ is for areas."))],
             (f"Хоёр цэгийн бодит зай ${p} \\cdot {M} = {p*M}$ м, энэ нь өөрчлөгдөхгүй. Одоо түүнд ${q}$ см харгалзах тул $1$ см нь ${p*M} : {q} = {rat(M/k)}$ м. Зураг $k = {rat(k)}$ коэффициенттэй гомотетоор өөрчлөгдсөн.",
              f"The real distance between the two points is ${p} \\cdot {M} = {p*M}$ m, and it does not change. Now ${q}$ cm stand for it, so $1$ cm stands for ${p*M} : {q} = {rat(M/k)}$ m. The map was dilated with scale factor $k = {rat(k)}$."),
             ("Хуруун доорх хоёр цэгийн бодит зайг олоорой.", "Find the real distance between the two points under the fingers."),
             [f"Eq({p}*{M}, {q}*{S(M/k)})"])


@B.kind("figure", 2, [((-6, 1), -1, (-2, 1), (0, 1)), ((5, -4), 1, (5, 0), (5, -2)), ((2, 3), 2, (-1, 3), (-5, 3))])
def _(C, m, p, q):
    vert = p[0] == C[0]
    a, b = (abs(p[1] - C[1]), abs(q[1] - C[1])) if vert else (abs(p[0] - C[0]), abs(q[0] - C[0]))
    k = Q(b, a)
    b1, b2 = p[1] - m * p[0], q[1] - m * q[0]
    # any point of l goes to a point of l'
    for x in (-3, 0, 4):
        y = m * x + b1
        X, Y1 = C[0] + k * (x - C[0]), C[1] + k * (y - C[1])
        assert Y1 == m * X + b2
    way = ("босоо", "vertical") if vert else ("хэвтээ", "horizontal")
    return P("Зурагт $P$ төвтэй гомотет $l$ шулууныг $l'$ шулуунд буулгажээ. $P$ цэгийг ашиглан масштабын коэффициентийг олоорой.",
             "In the figure a dilation with centre $P$ takes the line $l$ to the line $l'$. Use the point $P$ to find the scale factor.",
             n(k), [(n(1 / k), "inverted"), (n(Q(abs(a - b), a)), "halfway", ("Хоёр шулууны хоорондох зайг хуваажээ. Хоёр зайг хоёуланг нь $P$-ээс хэмжинэ.", "The gap between the lines was used. Both distances are measured from $P$.")),
                    (n(Q(b2, b1)), "wrong-centre", ("Шулуунуудын $y$ тэнхлэгийг огтолсон цэгийг харьцуулжээ. Төв нь координатын эх биш, $P$.", "The points on the $y$-axis were compared. The centre is $P$, not the origin.")), (n(Q(abs(a - b), b)), "halfway", ("Хоёр шулууны хоорондох зайг $l'$ хүртэлх зайд хуваажээ. $l'$ ба $l$ хүртэлх зайг $P$-ээс хэмжиж харьцуулна.", "The gap between the lines was divided by the distance to $l'$. Compare the distances from $P$ to $l'$ and to $l$."))],
             (f"$P$-г дайрсан {way[0]} шулуун $l$-ийг ${pt(*p)}$, $l'$-ийг ${pt(*q)}$ цэгт огтолно. $P$ хүртэлх зай нь ${a}$ ба ${b}$. Нэг цацраг дээр байгаа тул $k = {F(b, a)}" + (f" = {rat(k)}" if k.q != a else "") + "$.",
              f"The {way[1]} line through $P$ meets $l$ at ${pt(*p)}$ and $l'$ at ${pt(*q)}$. Their distances from $P$ are ${a}$ and ${b}$. They are on one ray, so $k = {F(b, a)}" + (f" = {rat(k)}" if k.q != a else "") + "$."),
             ("$P$-ээс хоёр шулууныг огтлох аль ч цацраг тохирно. Торын шугам дагуу явбал амар.", "Any ray from $P$ that crosses both lines will do. A ray along a grid line is the easiest."),
             [f"Eq({S(k)}*{a}, {b})"], fig=plane(x=(-8, 8), y=(-8, 8), lines=[(m, b1, "l"), (m, b2, "l'")], points=[(*C, "P")]))


@B.kind("multi-step", 3, [(Q(1), Q(3)), (Q(2), Q(4)), (Q(1, 2), Q(1, 4))])
def _(a, k):
    f = lambda c: "$y = " + ("" if c == 1 else rat(c)) + "x^2$"
    c = a / k
    x = sp.Rational(3)
    assert k * a * (x / k) ** 2 == c * x ** 2
    X, Y1 = k, k * a
    return P(f"{f(a)} параболыг координатын эх дээр төвтэй, ${rat(k)}$ коэффициенттэй гомотетоор хувиргав. Гарсан параболын тэгшитгэлийг $y = cx^2$ хэлбэрээр бичээрэй, энд $c$ нь тоо.",
             f"The parabola {f(a)} is dilated from the origin with scale factor ${rat(k)}$. Write the equation of the new parabola in the form $y = cx^2$, where $c$ is a number.",
             f(c), [(f(a * k), "inverted", ("$y$ утгыг л $k$-гаар үржүүлжээ. Гомотетод $x$ бас $k$ дахин өөрчлөгдөнө.", "Only $y$ was multiplied by $k$. In a dilation $x$ changes $k$ times too.")),
                    (f(a / k ** 2), "arith", ("Зөвхөн $x$-ийг өөрчилжээ. $y$ координат бас $k$-гаар үржигдэнэ.", "Only $x$ was changed. The $y$-coordinate is multiplied by $k$ as well.")),
                    (f(a), "unchanged", ("Парабол өөр дээрээ буухгүй. Нэг цэгийн дүрсийг шалгаж үзээрэй.", "The parabola does not land on itself. Test the image of one point.")), (f(a * k ** 2), "arith", ("$k$-гийн квадратаар үржүүлжээ. Нэг цэгийн дүрсээр шалгаарай.", "This multiplies by the square of $k$. Test it with the image of one point."))],
             (f"$(1,\\ {rat(a)})$ цэг ${pt(X, Y1)}$ цэгт бууна. $y = cx^2$-д орлуулбал ${rat(Y1)} = c \\cdot {rat(X**2)}$, $c = {rat(c)}$. Иймд {f(c)}.",
              f"The point $(1,\\ {rat(a)})$ goes to ${pt(X, Y1)}$. Put it into $y = cx^2$: ${rat(Y1)} = c \\cdot {rat(X**2)}$, $c = {rat(c)}$. So {f(c)}."),
             ("Параболын нэг цэг аваад дүрсийг нь олоорой.", "Take one point of the parabola and find its image."),
             [f"Eq({S(k)}*{S(a)}*1**2, {S(c)}*({S(k)})**2)", f"Eq({S(k)}*{S(a)}*2**2, {S(c)}*(2*{S(k)})**2)"])


@B.kind("compare", 2, [((2, -1), 3, [("y = x - 3", 1), ("y = 2x", 0), ("x = 2", 1), ("y = -1", 1), ("y = -x - 1", 0)]),
                       ((-1, 3), Q(1, 2), [("y = 3x", 0), ("y = -3x", 1), ("y = x + 4", 1), ("x = 3", 0), ("y = 3", 1)]),
                       ((0, 4), 2, [("y = 2x + 4", 1), ("y = 4x", 0), ("x = 4", 0), ("x = 0", 1), ("y = -x + 4", 1)])])
def _(C, k, L):
    x, y = sp.symbols("x y")
    ok = []
    for i, (t, g) in enumerate(L, 1):
        l, r = t.split(" = ")
        r = sp.sympify(r.replace("2x", "2*x").replace("3x", "3*x").replace("4x", "4*x"))
        v = sp.simplify((sp.Symbol(l) - r).subs({x: C[0], y: C[1]})) == 0
        assert v == bool(g), t
        if v:
            ok.append(i)
    no = [i for i in range(1, 6) if i not in ok]
    T = table(["№", "шулуун"], [[f"${i}$", f"${t}$"] for i, (t, g) in enumerate(L, 1)])
    return P(f"Гомотетын төв нь $P{pt(*C)}$, коэффициент нь ${rat(k)}$. Хүснэгтэд таван шулуун байна.{T}Энэ гомотетоор өөр дээрээ буух бүх шулууны дугаарыг бичээрэй.",
             f"A dilation has centre $P{pt(*C)}$ and scale factor ${rat(k)}$. The table gives five lines.{T.replace('№', 'No.').replace('шулуун', 'line')}Write the numbers of all the lines that this dilation takes onto themselves.",
             ls(ok), [(ls(ok[1:]), "missed", ("Төвийг дайрсан нэг шулууныг орхижээ. $P$-ийн координатыг бүх тэгшитгэлд орлуулаарай.", "One line through the centre was left out. Put the coordinates of $P$ into every equation.")),
                      (ls(sorted(ok + no[:1])), "too-many", (f"${no[0]}$ дугаартай шулуун $P$-г дайрахгүй тул түүнтэй параллель өөр шулуунд бууна.", f"Line ${no[0]}$ does not pass through $P$, so it goes to another line parallel to it.")), (ls(no), "opposite")],
             (f"Төвийг дайрсан шулууны цэг бүр тэр шулуун дээрээ үлдэнэ. Бусад шулуун параллель шулуунд бууна. $P{pt(*C)}$ цэгийг тэгшитгэл бүрд орлуулахад {ls(ok)} дугаартай нь биелнэ.",
              f"Every point of a line through the centre stays on that line. Other lines go to a parallel line. Putting $P{pt(*C)}$ into each equation, it holds for {ls(ok)}."),
             ("Цэг төвөөс гарсан цацраг дагуу л шилжинэ. Ямар шулууны цэгүүд шулуунаасаа гарахгүй вэ?", "A point moves only along the ray from the centre. For what lines do the points never leave the line?"),
             [f"Eq({sum(g for _t, g in L)}, {len(ok)})", *[f"{'Eq' if g else 'Ne'}({t.split(' = ')[0].replace('x', f'({C[0]})').replace('y', f'({C[1]})')}, {t.split(' = ')[1].replace('2x', '2*x').replace('3x', '3*x').replace('4x', '4*x').replace('x', f'({C[0]})')})" for t, g in L]])


@B.kind("reverse", 3, [(Q(1), Q(2)), (Q(2), Q(3)), (Q(1, 2), Q(3, 2))])
def _(g, k):
    m = k * (k + g)
    N = m * m
    assert N.q == 1 and m.q == 1 and k > 1
    X = sp.Symbol("k")
    r = sp.solve(X * (X + g) - m, X)
    assert [t for t in r if t > 0] == [k]
    gt = rat(g)
    return P(f"Дүрсийг $k$ коэффициенттэй гомотетоор томруулав. Гарсан дүрсийг $k + {gt}$ коэффициенттэй гомотетоор дахин томруулахад талбай нь анхныхаас ${N}$ дахин их болов. $k$-г олоорой.",
             f"A figure was enlarged by a dilation with scale factor $k$. The image was enlarged again by a dilation with scale factor $k + {gt}$, and its area became ${N}$ times the area of the first figure. Find $k$.",
             n(k), [(n(k + g), "halfway", ("Энэ нь хоёр дахь гомотетын коэффициент.", "That is the scale factor of the second dilation.")),
                    (n(m), "halfway", ("Энэ нь хоёр коэффициентийн үржвэр.", "That is the product of the two scale factors.")),
                    (n((m - g) / 2), "added-factors", ("Хоёр коэффициентийг нэмжээ. Дараалсан гомотетын коэффициент үржигдэнэ.", "The two scale factors were added. The factors of dilations done one after another are multiplied."))],
             (f"Талбай ${N}$ дахин ихэссэн тул урт $\\sqrt{{{N}}} = {m}$ дахин ихэссэн. Коэффициентүүд үржигдэх тул $k\\left(k + {gt}\\right) = {m}$. Эндээс $k = {rat(k)}$ эсвэл $k = {rat(-k-g)}$. Томруулсан тул $k > 1$, иймд $k = {rat(k)}$.",
              f"The area became ${N}$ times as large, so lengths became $\\sqrt{{{N}}} = {m}$ times as long. The factors are multiplied: $k\\left(k + {gt}\\right) = {m}$. This gives $k = {rat(k)}$ or $k = {rat(-k-g)}$. The figure was enlarged, so $k > 1$ and $k = {rat(k)}$."),
             ("Хоёр гомотетын дараа урт хэд дахин өөрчлөгдсөнийг талбайгаас олоорой.", "Use the area to find how many times longer the lengths are after both dilations."),
             [f"Eq(({S(k)}*({S(k)}+{S(g)}))**2, {N})"])


TILES = [([(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)], 400), ([(0, 0), (1, 0), (0, 1)], 200), ([(0, 1), (1, 1), (2, 1), (1, 0)], 500)]


@B.kind("figure", 2, TILES)
def _(cells, N):
    c = len(cells)
    k = next(t for t in range(1, 99) if c * t * t > N)
    assert c * (k - 1) ** 2 <= N < c * k * k
    sq = lambda x, y, s, ox: [(ox + s * x, 1 + s * y), (ox + s * x + s, 1 + s * y), (ox + s * x + s, 1 + s * y + s), (ox + s * x, 1 + s * y + s)]
    regs = [fig for fig in [sq(x, y, 1, 1) for x, y in cells] + [sq(x, y, 2, 6) for x, y in cells]]
    tiles = [sq(x, y, 1, 1) for x, y in cells] + [sq(2 * x + i, 2 * y + j, 1, 6) for x, y in cells for i in (0, 1) for j in (0, 1)]
    lin_ = N // c + 1
    return P(f"Зурагт ижил квадрат хавтангаар угсарсан $1$ ба $2$ дугаартай дүрсийг үзүүлэв. $n$ дугаартай дүрс нь $1$ дугаартай дүрсийг $n$ коэффициенттэй гомотетоор томруулж, мөн тийм хавтангаар бүрсэн дүрс. ${N}$-аас олон хавтан орох хамгийн бага дугаарыг олоорой.",
             f"The figure shows shapes number $1$ and $2$, made of equal square tiles. Shape number $n$ is shape number $1$ enlarged by a dilation with scale factor $n$ and covered with the same tiles. Find the least number of a shape that takes more than ${N}$ tiles.",
             f"${k}$", [(f"${k-1}$", "rounded-down", ("Энэ дугаартай дүрсэд хавтан арай цөөн орно.", "This shape does not take enough tiles yet.")), (f"${lin_}$", "area-once", ("Хавтангийн тоо $n$ дахин өсдөг гэж үзжээ. Талбай $n^2$ дахин өснө.", "The number of tiles was taken to grow $n$ times. The area grows $n^2$ times.")), (f"${isqrt(N)}$", "arith", (f"$1$ дугаартай дүрсэд ${c}$ хавтан орохыг тооцоогүй.", f"This ignores that shape number $1$ has ${c}$ tiles."))],
             (f"$1$ дугаартай дүрсэд ${c}$ хавтан орсон тул $n$ дугаартайд нь ${c}n^2$ хавтан орно. ${c} \\cdot {k-1}^2 = {c*(k-1)**2}$, ${c} \\cdot {k}^2 = {c*k*k}$. Иймд $n = {k}$.",
              f"Shape number $1$ has ${c}$ tiles, so shape number $n$ has ${c}n^2$. ${c} \\cdot {k-1}^2 = {c*(k-1)**2}$ and ${c} \\cdot {k}^2 = {c*k*k}$. So $n = {k}$."),
             ("Хавтангийн тоо бол талбай.", "The number of tiles is an area."),
             [f"{c}*{k}**2 > {N}", f"{c}*{k-1}**2 <= {N}"], fig=plane(x=(0, 13), y=(0, 8), bare=True, regions=[[fp(p) for p in r] for r in regs], paths=[close(r) for r in tiles]))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Төстэй гурвалжин ба ӨӨ шинж", "Similar triangles and the AA criterion"),
         ("Хоёр хос өнцөг тэнцүү бол гурвалжнууд төстэй. Төстэйн бичлэгт үсгийн дараалал харгалзааг заана.", "Two pairs of equal angles make triangles similar. In a similarity statement the order of the letters gives the correspondence."),
         ("Төстэй гурвалжнуудыг таньж, харгалзааг зөв бичих.", "Recognise similar triangles and write the correspondence correctly."),
         ("Гурав дахь өнцгийг $180^\\circ$-аас олно. Тэгш өнцөгт гурвалжинд хоёр катетын харьцаа тэнцүү бол гурвалжнууд төстэй.", "Find the third angle from $180^\\circ$. Right triangles whose legs are in the same ratio are similar."))


# right angle vertex, first leg, second leg
GRID = [(((-7, 4), (2, 0), (0, 3)), [((0, 1), (4, 0), (0, 6)), ((-7, -2), (3, 0), (0, 4)), ((-2, -7), (2, 2), (-3, 3)), ((3, -7), (4, 0), (0, 5))]),
        (((-7, 5), (1, 0), (0, 2)), [((-3, 3), (2, 0), (0, 3)), ((2, 3), (2, 0), (0, 4)), ((3, -6), (3, 1), (-1, 3)), ((-5, -5), (2, 1), (-2, 4))]),
        (((-7, 4), (1, 0), (0, 3)), [((-3, 1), (2, 0), (0, 6)), ((3, 2), (2, 0), (0, 4)), ((2, -6), (3, 0), (0, 5)), ((-3, -7), (1, 1), (-3, 3))])]


@C.kind("figure", 2, GRID)
def _(base, L):
    ln = lambda v: v[0] ** 2 + v[1] ** 2
    for _o, a, b in [base, *L]:
        assert a[0] * b[0] + a[1] * b[1] == 0
    r = Q(ln(base[1]), ln(base[2]))
    good = [i for i, t in enumerate(L, 1) if Q(ln(t[1]), ln(t[2])) in (r, 1 / r)]
    assert len(good) == 2
    g1, g2 = good  # g1 straight, g2 tilted
    assert L[g2-1][1][1] != 0 and L[g1-1][1][1] == 0
    ad = next(i for i, t in enumerate(L, 1) if (t[1][0], t[2][1]) == (base[1][0] + 1, base[2][1] + 1) and t[1][1] == 0)  # the same number added to both legs
    ot = next(i for i in range(1, 5) if i not in (g1, g2, ad))
    bad = sorted((ad, ot))
    corner = lambda t: [t[0], (t[0][0] + t[1][0], t[0][1] + t[1][1]), (t[0][0] + t[2][0], t[0][1] + t[2][1])]
    mid = lambda t: (t[0][0] + (t[1][0] + t[2][0]) / 3, t[0][1] + (t[1][1] + t[2][1]) / 3)
    pts, objs = {}, []
    for x in range(-8, 9):
        pts |= {f"v{x}": (x, -8), f"w{x}": (x, 8), f"h{x}": (-8, x), f"g{x}": (8, x)}
        objs += [seg(f"v{x}", f"w{x}", color="#c5cad3"), seg(f"h{x}", f"g{x}", color="#c5cad3")]
    for i, t in enumerate([base, *L]):
        for j, p in enumerate(corner(t)):
            pts[f"t{i}{j}"] = p
        pts[f"m{i}"] = mid(t)
        objs += [polygon(f"t{i}0", f"t{i}1", f"t{i}2", **({"fill": True} if i == 0 else {}))]
        o = t[0]
        s = lambda v: (v[0] / sqrt(ln(v)), v[1] / sqrt(ln(v)))
        if i:
            objs.append(note(f"m{i}", i))
    lg = lambda t: tuple("\\sqrt{%d}" % ln(v) if isqrt(ln(v)) ** 2 != ln(v) else str(isqrt(ln(v))) for v in t[1:])
    a3 = L[g2-1]
    t3 = lg(a3)
    rr = sp.sqrt(ln(a3[1])) / sp.sqrt(ln(a3[2]))
    return P("Зурагт таван тэгш өнцөгт гурвалжныг торон цаасан дээр зурав. Будсан гурвалжинтай төстэй бүх гурвалжны дугаарыг бичээрэй.",
             "The figure shows five right triangles on squared paper. Write the numbers of all the triangles that are similar to the shaded one.",
             ls(good), [(ls([g1]), "missed", ("Ташуу байрласан гурвалжныг орхижээ. Катетуудынх нь уртыг олж, харьцаагаар нь шалгаарай.", "The tilted triangle was left out. Find the lengths of its legs and test their ratio.")),
                        (ls(sorted(good + [ad])), "added", (f"${ad}$ дугаартай гурвалжны катет бүр ижил тоогоор урт байгаа ч харьцаа нь өөр.", f"In triangle ${ad}$ both legs are longer by the same number, but their ratio is different.")),
                        (ls(sorted(good + [ot])), "too-many", (f"${ot}$ дугаартай гурвалжны катетуудын харьцаа өөр.", f"The legs of triangle ${ot}$ are in a different ratio.")), (ls(bad), "opposite")],
             (f"Будсан гурвалжны катетуудын харьцаа ${lg(base)[0]} : {lg(base)[1]}$. ${g1}$ дугаартайнх ${lg(L[g1-1])[0]} : {lg(L[g1-1])[1]}$, ${g2}$ дугаартайнх ${t3[0]} : {t3[1]} = {lg(base)[0]} : {lg(base)[1]}$ тул хоёулаа ийм харьцаатай. ${bad[0]}$ ба ${bad[1]}$ дугаартайнх ${lg(L[bad[0]-1])[0]} : {lg(L[bad[0]-1])[1]}$ ба ${lg(L[bad[1]-1])[0]} : {lg(L[bad[1]-1])[1]}$.",
              f"The legs of the shaded triangle are in the ratio ${lg(base)[0]} : {lg(base)[1]}$. For triangle ${g1}$ it is ${lg(L[g1-1])[0]} : {lg(L[g1-1])[1]}$ and for triangle ${g2}$ it is ${t3[0]} : {t3[1]} = {lg(base)[0]} : {lg(base)[1]}$, so both have the same ratio. For triangles ${bad[0]}$ and ${bad[1]}$ it is ${lg(L[bad[0]-1])[0]} : {lg(L[bad[0]-1])[1]}$ and ${lg(L[bad[1]-1])[0]} : {lg(L[bad[1]-1])[1]}$."),
             ("Гурвалжин бүрийн хоёр катетын харьцааг олоорой. Ташуу катетын уртыг Пифагорын теоремоор олно.", "Find the ratio of the two legs of each triangle. The length of a slanted leg comes from the Pythagorean theorem."),
             [f"Eq(Rational({ln(L[i-1][1])}, {ln(L[i-1][2])}), Rational({ln(base[1])}, {ln(base[2])}))" for i in good] + [f"Ne(Rational({ln(L[i-1][1])}, {ln(L[i-1][2])}), Rational({ln(base[1])}, {ln(base[2])}))" for i in bad],
             fig=geo_fig(pts, objs, height=290))


CLAIM = [("Нэг гурвалжныг хоёр өөр төвөөс ижил $2$ коэффициенттэй гомотетоор тус тусад нь хувиргав. Гарсан хоёр гурвалжин тэнцүү.", "One triangle is dilated from two different centres, each time with the scale factor $2$. The two images are congruent.", "a",
          "Хоёр дүрсийн тал бүр анхныхаас $2$ дахин урт тул харгалзах талууд нь тэнцүү. Төв зөвхөн байрлалыг өөрчилнө.", "Every side of both images is $2$ times as long as in the original, so matching sides are equal. The centre changes only the position."),
         ("Төстэй хоёр гурвалжны нэг нэг тал нь $5$ см. Тэгвэл эдгээр гурвалжин тэнцүү.", "Two similar triangles each have a side of $5$ cm. Then the triangles are congruent.", "s",
          "$5$ см талууд харгалзвал тэнцүү. Харгалзахгүй бол тэнцүү биш байж болно: $4$, $5$, $6$ ба $5$, $6.25$, $7.5$.", "If the $5$ cm sides correspond, the triangles are congruent. If not, they may differ: $4$, $5$, $6$ and $5$, $6.25$, $7.5$."),
         ("Төстэй хоёр гурвалжны нэгнийх нь периметр нөгөөгөөс $2$ дахин их, харин талбай нь нөгөөгөөс бага.", "Of two similar triangles, one has a perimeter $2$ times as great as the other, but a smaller area.", "n",
          "Периметр $2$ дахин их бол $k = 2$ тул талбай нь $4$ дахин их, хэзээ ч бага байхгүй.", "A perimeter $2$ times as great means $k = 2$, so the area is $4$ times as great and can never be smaller.")]


@C.kind("explain", 2, CLAIM)
def _(mn, en, a, wm, we):
    hint = {"a": ("Дүрсийн талууд анхныхаас хэд дахин урт болсныг бодоорой.", "Think how many times as long the sides became."), "s": ("$5$ см талууд заавал харгалзах уу?", "Must the $5$ cm sides correspond?"), "n": ("Периметрээс $k$-г олж, талбайд хэрэглээрэй.", "Find $k$ from the perimeters and use it for the areas.")}[a]
    feed = {"a": ("Жишээ зурж шалгаарай. Төвийг солиход дүрсийн хэмжээ өөрчлөгдөх үү?", "Draw an example. Does the size of the image change with the centre?"),
            "s": ("Нэг жишээ хангалтгүй. $5$ см талууд харгалзах, харгалзахгүй хоёр тохиолдлыг хоёуланг нь үзээрэй.", "One example is not enough. Look at both cases: the $5$ cm sides correspond, or they do not."),
            "n": ("Периметр ба талбай хоёулаа нэг $k$-гаас хамаарна.", "The perimeter and the area both depend on the same $k$.")}[a]
    chk = {"a": ["Eq(2*3/(2*3), 1)"], "s": ["Eq(Rational(5,4)*5, Rational(25,4))", "Eq(Rational(5,4)*6, Rational(15,2))"], "n": ["2**2 > 1"]}[a]
    others = [(THREE[k], "example", feed) for k in "asn" if k != a]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.",
             f"“{en}” How often is this true? Answer with one of these three: always, sometimes, never.",
             THREE[a], [*others, (("зөвхөн тэгш өнцөгт гурвалжинд", "only for right triangles"), "example", ("Өнцгийн хэмжээ энд нөлөөгүй.", "The size of the angles does not matter here."))], (wm, we), hint, chk)


@C.kind("multi-step", 2, [(70, 50, (2, 1, 0), (1, 1, 10)), (80, 65, (2, 2, 0), (2, -1, 0)), (40, 30, (1, 1, 0), (3, 1, 0))])
def _(D, F_, e1, e2):
    x, y = sp.symbols("x y")
    ex = lambda e: e[0] * x + e[1] * y + e[2]
    tx = lambda e: "(" + ("" if e[0] == 1 else str(e[0])) + "x " + ("+ " if e[1] > 0 else "- ") + ("" if abs(e[1]) == 1 else str(abs(e[1]))) + "y" + (f" + {e[2]}" if e[2] else "") + ")^\\circ"
    t0 = lambda e: tx(e)[1:-7]
    E_ = 180 - D - F_
    sol = sp.solve([ex(e1) - D, ex(e2) - E_], [x, y])
    bad = sp.solve([ex(e1) - D, ex(e2) - F_], [x, y])
    ans = (sol[x], sol[y])
    assert all(v > 0 for v in ans)
    return P(f"$\\triangle ABC \\sim \\triangle DEF$. $\\angle A = {tx(e1)}$, $\\angle B = {tx(e2)}$, $\\angle D = {D}^\\circ$, $\\angle F = {F_}^\\circ$. $(x,\\ y)$ хосыг олоорой.",
             f"$\\triangle ABC \\sim \\triangle DEF$. $\\angle A = {tx(e1)}$, $\\angle B = {tx(e2)}$, $\\angle D = {D}^\\circ$ and $\\angle F = {F_}^\\circ$. Find the pair $(x,\\ y)$.",
             pr(ans), [(pr((bad[x], bad[y])), "mismatch", ("$\\angle B$-г $\\angle F$-тэй тэнцүүлжээ. Үсгийн дарааллаар $B$ нь $E$-тэй харгалзана.", "$\\angle B$ was set equal to $\\angle F$. By the order of the letters $B$ corresponds to $E$.")),
                       (pr((ans[1], ans[0])), "swapped", ("$x$ ба $y$-ийн байрыг сольжээ.", "$x$ and $y$ are swapped.")), (pr((D, E_)), "halfway", ("Эдгээр нь $\\angle D$ ба $\\angle E$-ийн хэмжээ.", "Those are the sizes of $\\angle D$ and $\\angle E$."))],
             (f"$\\angle E = 180^\\circ - {D}^\\circ - {F_}^\\circ = {E_}^\\circ$. $A$ нь $D$-тэй, $B$ нь $E$-тэй харгалзах тул ${t0(e1)} = {D}$, ${t0(e2)} = {E_}$. Эндээс $x = {ans[0]}$, $y = {ans[1]}$.",
              f"$\\angle E = 180^\\circ - {D}^\\circ - {F_}^\\circ = {E_}^\\circ$. $A$ corresponds to $D$ and $B$ to $E$, so ${t0(e1)} = {D}$ and ${t0(e2)} = {E_}$. This gives $x = {ans[0]}$, $y = {ans[1]}$."),
             ("$\\angle B$ ямар өнцөгтэй тэнцүү вэ? Тэр өнцгийг эхлээд олоорой.", "What angle is $\\angle B$ equal to? Find that angle first."),
             [f"Eq({e1[0]}*{ans[0]}+({e1[1]})*{ans[1]}+{e1[2]}, {D})", f"Eq({e2[0]}*{ans[0]}+({e2[1]})*{ans[1]}+{e2[2]}, 180-{D}-{F_})"])


@C.kind("compare", 2, [([(50, 60), (60, 70), (40, 60), (70, 50), (80, 50)],), ([(30, 90), (45, 90), (60, 90), (60, 60), (30, 120)],), ([(100, 40), (100, 30), (40, 40), (50, 30), (30, 100)],)])
def _(L):
    full = [tuple(sorted((a, b, 180 - a - b))) for a, b in L]
    g = len(set(full))
    raw = len({tuple(sorted(p)) for p in L})
    T = table(["Гурвалжин", *[f"${i}$" for i in range(1, 6)]], [["Хоёр өнцөг", *[f"${a}^\\circ,\\ {b}^\\circ$" for a, b in L]]])
    show = lambda a: f"${a[0]}^\\circ,\\ {a[1]}^\\circ,\\ {a[2]}^\\circ$"
    grp = lambda a: ls([i for i, f in enumerate(full, 1) if f == a])
    uniq = list(dict.fromkeys(full))
    return P(f"Хүснэгтэд таван гурвалжны хоёр хоёр өнцгийг өгчээ.{T}Эдгээр гурвалжныг бүлэглэв. Нэг бүлэгт байгаа гурвалжнууд хоорондоо төстэй, өөр бүлгийнхтэй төстэй биш. Хэдэн бүлэг гарах вэ?",
             f"The table gives two angles of each of five triangles.{T.replace('Гурвалжин', 'Triangle').replace('Хоёр өнцөг', 'Two angles')}The triangles are sorted into groups. Triangles in the same group are similar, and triangles in different groups are not. How many groups are there?",
             f"${g}$", [(f"${v}$", "missed", w) for v, w in [(5, ("Гурав дахь өнцгийг олоогүй байна. Зарим гурвалжин төстэй.", "The third angles were not found. Some of the triangles are similar.")), (g + 1, ("Төстэй хоёр гурвалжныг өөр бүлэгт хийжээ. Гурван өнцгийг нь дахин жишээрэй.", "Two similar triangles were put in different groups. Compare all three angles again.")), (g - 1, ("Төстэй биш гурвалжнуудыг нэг бүлэгт хийжээ. Гурван өнцгийг нь дахин жишээрэй.", "Triangles that are not similar were put in one group. Compare all three angles again.")), (g - 2, ("Гурвалжин бүрийн гурван өнцгийг бичиж, дахин бүлэглээрэй.", "Write all three angles of every triangle and sort again."))] if v != g],
             ("Гурвалжин бүрийн гурав дахь өнцгийг олбол: " + "; ".join(f"{show(a)}: {grp(a)} дугаартай" for a in uniq) + f". Нийт ${g}$ бүлэг.",
              "With the third angle found: " + "; ".join(f"{show(a)}: No. {grp(a)}" for a in uniq) + f". That makes ${g}$ groups."),
             ("Гурвалжин бүрийн гурав дахь өнцгийг олоорой.", "Find the third angle of every triangle."),
             [f"Eq(len(FiniteSet({', '.join(str(a[0]*10**6 + a[1]*1000 + a[2]) for a in full)})), {g})"])


@C.kind("explain", 3, [("cross",), ("anti",), ("para",)])
def _(kind):
    # KA * KD = KB * KC in every drawing
    d1, d2 = (cos(radians(62)), sin(radians(62))), (1.0, 0.0)
    if kind == "cross":
        e = (cos(radians(35)), sin(radians(35)))
        f = (-cos(radians(-35)), sin(radians(35)))
        L = dict(A=4, D=3, B=6, C=2)
        pos = {"K": (0, 0), "A": (e[0] * 4, e[1] * 4), "D": (-e[0] * 3, -e[1] * 3), "B": (f[0] * 6, f[1] * 6), "C": (-f[0] * 2, -f[1] * 2)}
        t, r, order = "KAC", "KBD", ["KDB", "BKD", "KCD"]
        objs = [seg("A", "D"), seg("B", "C")]
        say = ("$AD$ ба $BC$ хэрчим $K$ цэгт огтлолцоно", "The segments $AD$ and $BC$ meet at $K$")
        pairs = (("KA", "KC"), ("KB", "KD"))
    elif kind == "anti":
        L = dict(A=4, D=9, B=6, C=6)
        L = dict(A=3, D=8, B=4, C=6)
        pos = {"K": (0, 0), "A": (d1[0] * 3, d1[1] * 3), "D": (d1[0] * 8, d1[1] * 8), "B": (4, 0), "C": (6, 0)}
        t, r, order = "KAB", "KCD", ["KDC", "CKD", "KBD"]
        objs = [seg("K", "D"), seg("K", "C")]
        say = ("$K$ өнцгийн нэг тал дээр $A$, $D$, нөгөө тал дээр $B$, $C$ цэг оршино", "The points $A$, $D$ lie on one side of the angle $K$ and $B$, $C$ on the other")
        pairs = (("KA", "KB"), ("KC", "KD"))
    else:
        L = dict(A=4, B=8, C=3, D=6)
        pos = {"K": (0, 0), "A": (d1[0] * 4, d1[1] * 4), "B": (d1[0] * 8, d1[1] * 8), "C": (3, 0), "D": (6, 0)}
        t, r, order = "KAC", "KBD", ["KDB", "BKD", "KCB"]
        objs = [seg("K", "B"), seg("K", "D")]
        say = ("$K$ өнцгийн нэг тал дээр $A$, $B$, нөгөө тал дээр $C$, $D$ цэг оршино", "The points $A$, $B$ lie on one side of the angle $K$ and $C$, $D$ on the other")
        pairs = (("KA", "KC"), ("KB", "KD"))
    assert L["A"] * L["D"] == L["B"] * L["C"]
    near(dist(pos["K"], pos["A"]) * dist(pos["K"], pos["D"]), dist(pos["K"], pos["B"]) * dist(pos["K"], pos["C"]))
    s = lambda a: f"$\\triangle {a}$"
    (a1, a2), (b1, b2) = pairs
    bad = ("Үсгийн дараалал буруу. Ийм дарааллаар бичвэл өөр тэнцэтгэл гарна.", "The order of the letters is wrong. This order gives a different equation.")
    return P(f"Зурагт {say[0]}. $KA \\cdot KD = KB \\cdot KC$ гэж батлах хэрэгтэй. Үүний тулд $\\triangle {t}$ ямар гурвалжинтай төстэйг харуулахад хангалттай вэ? Тэр гурвалжныг харгалзах оройн дарааллаар нь бичээрэй.",
             f"In the figure {say[1][0].lower() + say[1][1:] if not say[1].startswith('$') else say[1]}. We have to prove that $KA \\cdot KD = KB \\cdot KC$. To what triangle is it enough to show that $\\triangle {t}$ is similar? Write its letters in the order of the corresponding vertices.",
             s(r), [(s(order[0]), "mismatch", bad), (s(order[1]), "mismatch", bad), (s(order[2]), "mismatch", ("Энэ гурвалжинд хэрэгтэй хоёр хэрчим хамт ороогүй байна.", "This triangle does not contain both of the segments we need."))],
             (f"Тэнцэтгэлийг $\\frac{{{a1}}}{{{b1}}} = \\frac{{{a2}}}{{{b2}}}$ гэж бичнэ. Хүртвэрт $\\triangle {t}$-ийн талууд, хуваарьт $\\triangle {r}$-ийн харгалзах талууд байна. Иймд $\\triangle {t} \\sim \\triangle {r}$.",
              f"Write the equation as $\\frac{{{a1}}}{{{b1}}} = \\frac{{{a2}}}{{{b2}}}$. On top are sides of $\\triangle {t}$ and below are the corresponding sides of $\\triangle {r}$. So $\\triangle {t} \\sim \\triangle {r}$."),
             (f"Үржвэрийг пропорц болгож, $\\triangle {t}$-ийн хоёр талыг хүртвэрт гаргаарай.", f"Turn the product into a proportion with two sides of $\\triangle {t}$ on top."),
             [f"Eq({L['A']}*{L['D']}, {L['B']}*{L['C']})", f"Eq(Rational({L[a1[1]]}, {L[b1[1]]}), Rational({L[a2[1]]}, {L[b2[1]]}))"], fig=geo_fig(pos, objs, show="KABCD", height=170))


@C.kind("reverse", 3, [("ACB", "A", 40, "B", 70), ("BCA", None, None, "A", 60), ("CBA", "B", 100, "A", 40)])
def _(o, g, v, ask, a):
    s0 = "ABC"
    x = {c: None for c in s0}
    eq = [f"\\angle {p} = \\angle {q}" for p, q in zip(s0, o) if p != q]
    if g:
        assert 2 * a + v == 180
        why = (f"Харгалзах өнцгүүд тэнцүү тул ${eq[0]}$. Иймд $2 \\cdot \\angle {ask} = 180^\\circ - {v}^\\circ$, $\\angle {ask} = {a}^\\circ$.", f"Corresponding angles are equal, so ${eq[0]}$. So $2 \\cdot \\angle {ask} = 180^\\circ - {v}^\\circ$ and $\\angle {ask} = {a}^\\circ$.")
        gm, ge = f" $\\angle {g} = {v}^\\circ$.", f" $\\angle {g} = {v}^\\circ$."
        wr = [(f"${180 - v}$", "halfway", ("Энэ нь тэнцүү хоёр өнцгийн нийлбэр.", "That is the sum of the two equal angles.")), (f"${v}$", "mismatch", ("Энэ нь өгөгдсөн өнцөг. Үсгийн дарааллаас ямар хоёр өнцөг тэнцүүг олоорой.", "That is the given angle. See from the order of the letters what two angles are equal.")), ("$60$", "arith", ("Гурван өнцөг бүгд тэнцүү гэж үзжээ. Энд хоёр нь л тэнцүү.", "All three angles were taken as equal. Here only two of them are."))]
        ck = [f"Eq(2*{a}+{v}, 180)"]
    else:
        why = (f"Харгалзах өнцгүүд тэнцүү: ${eq[0]}$, ${eq[1]}$, ${eq[2]}$. Гурвуулаа тэнцүү тул $180^\\circ : 3 = 60^\\circ$.", f"Corresponding angles are equal: ${eq[0]}$, ${eq[1]}$, ${eq[2]}$. All three are equal, so $180^\\circ : 3 = 60^\\circ$.")
        gm, ge = "", ""
        wr = [("$90$", "arith", ("Тэгш өнцөг гэсэн өгөгдөл байхгүй. Үсгийн дарааллаар өнцгүүдийг харгалзуулаарай.", "Nothing says that there is a right angle. Match the angles by the order of the letters.")), ("$45$", "arith", ("Зөвхөн хоёр өнцөг тэнцүү биш. Бүх харгалзааг бичээрэй.", "It is not only two angles that are equal. Write all the pairs.")), ("$180$", "halfway", ("Энэ нь гурван өнцгийн нийлбэр.", "That is the sum of the three angles."))]
        ck = [f"Eq(3*{a}, 180)"]
    return P(f"$ABC$ гурвалжин оройн дарааллыг нь сольсон өөртэйгөө төстэй: $\\triangle ABC \\sim \\triangle {o}$.{gm} $\\angle {ask}$ хэдэн градус вэ?",
             f"Triangle $ABC$ is similar to itself with its vertices in another order: $\\triangle ABC \\sim \\triangle {o}$.{ge} How many degrees is $\\angle {ask}$?",
             f"${a}$", wr, why, ("Нэг байранд бичсэн үсгүүдийн өнцөг тэнцүү.", "Letters in the same place stand for equal angles."), ck)


@C.kind("figure", 3, [(4, 9), (5, 20), (8, 18)])
def _(a, c):
    b = isqrt(a * c)
    assert b * b == a * c
    t = radians(36)
    T = {"D": (0, 0), "C": (c, 0), "B": (b * cos(t), b * sin(t)), "A": (b * cos(t) - a, b * sin(t))}
    near(dist(T["A"], T["D"]) / dist(T["B"], T["C"]), a / b)
    assert T["A"][0] > 0.5
    return P(f"Зурагт $ABCD$ трапецын суурь $AB = {a}$, $DC = {c}$ ба $\\angle DAB = \\angle DBC$. $BD$ диагоналийн уртыг олоорой.",
             f"In the figure the bases of trapezoid $ABCD$ are $AB = {a}$ and $DC = {c}$, and $\\angle DAB = \\angle DBC$. Find the length of the diagonal $BD$.",
             f"${b}$", [(d(Q(a + c, 2)), "average", ("Хоёр суурийн дунджийг авчээ. Диагональ бол трапецын дундаж шугам биш.", "This is the mean of the bases. The diagonal is not a midline.")), (f"${a*c}$", "root-forgotten", ("Энэ нь $BD^2$. Язгуур авна.", "That is $BD^2$. Take the root.")), (f"${c-a}$", "arith", ("Сууриудыг хасжээ. Төстэй хоёр гурвалжны талуудын харьцааг бичээрэй.", "The bases were subtracted. Write the ratios of the sides of the two similar triangles."))],
             (f"$AB \\parallel DC$ тул $\\angle ABD = \\angle BDC$. ӨӨ шинжээр $\\triangle ABD \\sim \\triangle BDC$. Иймд $\\frac{{AB}}{{BD}} = \\frac{{BD}}{{DC}}$, $BD^2 = {a} \\cdot {c} = {a*c}$, $BD = {b}$.",
              f"$AB \\parallel DC$, so $\\angle ABD = \\angle BDC$. By AA $\\triangle ABD \\sim \\triangle BDC$. So $\\frac{{AB}}{{BD}} = \\frac{{BD}}{{DC}}$, $BD^2 = {a} \\cdot {c} = {a*c}$ and $BD = {b}$."),
             ("Диагональ трапецыг хоёр гурвалжинд хуваана. Параллель суурь тэнцүү өнцгийн хоёр дахь хосыг өгнө.", "The diagonal cuts the trapezoid into two triangles. The parallel bases give the second pair of equal angles."),
             [f"Eq({b}**2, {a}*{c})"], fig=geo_fig(T, [seg("A", "B", a), seg("B", "C"), seg("D", "C", c), seg("D", "A"), seg("B", "D"), ang("A", "D", "B", arcs=1), ang("B", "D", "C", arcs=1)], show="ABCD", height=160))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Талыг хуваах теорем ба дундаж шугам", "The side-splitter theorem and midsegments"),
         ("Талтай параллель шулуун төстэй гурвалжин таслана. Хэсгийг хэсэгтэй, эсвэл хэсгийг бүтэн талтай тогтмол жишнэ.", "A line parallel to a side cuts off a similar triangle. Compare piece with piece, or piece with whole, but do not mix them."),
         ("Параллель шулуунаас пропорц, пропорцоос параллель шулуун гаргах.", "Get proportions from a parallel line and a parallel line from proportions."),
         ("$DE \\parallel BC$ бол $\\frac{AD}{DB} = \\frac{AE}{EC}$ ба $\\frac{AD}{AB} = \\frac{AE}{AC} = \\frac{DE}{BC}$, $D$ нь $AB$, $E$ нь $AC$ тал дээр. Урвуу нь ч үнэн.", "If $DE \\parallel BC$, with $D$ on $AB$ and $E$ on $AC$, then $\\frac{AD}{DB} = \\frac{AE}{EC}$ and $\\frac{AD}{AB} = \\frac{AE}{AC} = \\frac{DE}{BC}$. The converse is also true."))


@D.kind("compare", 2, [([(4, 6, 6, 15), (4, 8, 5, 10), (3, 6, 4, 12), (5, 5, 6, 13)],), ([(6, 9, 4, 6), (6, 3, 8, 12), (5, 4, 10, 17), (2, 3, 6, 15)],), ([(8, 4, 10, 15), (3, 4, 6, 8), (7, 7, 5, 10), (9, 6, 6, 10)],)])
def _(R):
    ok = [i for i, (a, b, e, c) in enumerate(R, 1) if a * (c - e) == b * e]
    trap = [i for i, (a, b, e, c) in enumerate(R, 1) if a * c == b * e]
    assert len(ok) in (2, 3) and trap and not set(ok) & set(trap)
    no = [i for i in range(1, 5) if i not in ok]
    T = table(["№", "$AD$", "$DB$", "$AE$", "$AC$"], [[f"${i}$", *[f"${v}$" for v in r]] for i, r in enumerate(R, 1)])
    w = R[ok[0] - 1]
    fg = tri(9, 10, 8)
    fg |= {"D": on(fg["A"], fg["B"], .5), "E": on(fg["A"], fg["C"], .62)}
    return P(f"$D$ нь $ABC$ гурвалжны $AB$ тал, $E$ нь $AC$ тал дээр оршино. Хүснэгтийн мөр бүр ийм нэг гурвалжны хэмжээ.{T}$DE \\parallel BC$ байх бүх мөрийн дугаарыг бичээрэй.",
             f"$D$ lies on side $AB$ and $E$ on side $AC$ of triangle $ABC$. Each row of the table gives the measures of one such triangle.{T.replace('№', 'No.')}Write the numbers of all the rows in which $DE \\parallel BC$.",
             ls(ok), [(ls(trap), "part-whole", ("$\\frac{AD}{DB}$-г $\\frac{AE}{AC}$-тэй жишжээ. Нэг нь хэсгийг хэсэгт, нөгөө нь хэсгийг бүхэлд харьцуулна.", "$\\frac{AD}{DB}$ was compared with $\\frac{AE}{AC}$. One is piece to piece, the other piece to whole.")),
                      (ls(sorted(ok + trap[:1])), "part-whole", (f"${trap[0]}$ дугаартай мөрд $AC$ бол бүтэн тал. $EC$-г олоод дахин шалгаарай.", f"In row ${trap[0]}$ remember that $AC$ is the whole side. Find $EC$ and check again.")), (ls(ok[1:]), "missed"), (ls(no), "opposite")],
             (f"$EC = AC - AE$-г олоод $\\frac{{AD}}{{DB}}$ ба $\\frac{{AE}}{{EC}}$-г жишнэ. Жишээлбэл ${ok[0]}$ дугаартай мөрд $EC = {w[3]} - {w[2]} = {w[3]-w[2]}$ ба ${F(w[0], w[1])} = {F(w[2], w[3]-w[2])}$. Ийнхүү тэнцэх мөрүүд: {ls(ok)}.",
              f"Find $EC = AC - AE$ and compare $\\frac{{AD}}{{DB}}$ with $\\frac{{AE}}{{EC}}$. For example, in row ${ok[0]}$ we have $EC = {w[3]} - {w[2]} = {w[3]-w[2]}$ and ${F(w[0], w[1])} = {F(w[2], w[3]-w[2])}$. The ratios are equal in rows {ls(ok)}."),
             ("$AC$ бол бүтэн тал. $EC$-г олоорой.", "$AC$ is the whole side. Find $EC$."),
             [f"{'Eq' if i in ok else 'Ne'}(Rational({r[0]},{r[1]}), Rational({r[2]},{r[3]-r[2]}))" for i, r in enumerate(R, 1)])


@D.kind("figure", 3, [(10, 8, 5), (15, 7, 6), (12, 9, 4)])
def _(L, g, shown):
    k = (10 * L) // g
    assert k * g < 10 * L < (k + 1) * g and shown < k
    # drawn with `shown` equal parts, to scale in cm
    h = g / 10 * shown
    w = sqrt(L * L - h * h)
    pts, objs = {"u": (1, 0), "v": (1 + w, h)}, []
    for i in range(-1, shown + 2):
        pts |= {f"a{i}": (0, i * g / 10), f"b{i}": (w + 2, i * g / 10)}
        objs.append(seg(f"a{i}", f"b{i}", color="#9aa3b2"))
    objs.append(seg("u", "v", color="accent"))
    for i in range(shown + 1):
        pts[f"q{i}"] = on(pts["u"], pts["v"], Q(i, shown))
        near(pts[f"q{i}"][1], i * g / 10)
    f = geo_fig(pts, objs, show=[f"q{i}" for i in range(shown + 1)], height=180)
    for p in f["geo"]["points"]:
        if p["id"].startswith("q"):
            p["label"] = " "
    return P(f"Зурагт ${L}$ см урт саваанаас ${shown}$ тэнцүү хэсэг тэмдэглэхийн тулд түүнийг шугамтай цаасан дээр тавьжээ. Зэргэлдээ шугамын хоорондох зай ${g}$ мм, савааны хоёр үзүүр яг шугам дээр байрлана. Ийм аргаар савааг хамгийн ихдээ хэдэн тэнцүү хэсэгт хувааж болох вэ? Цаас хангалттай том.",
             f"In the figure a stick ${L}$ cm long is laid on lined paper to mark ${shown}$ equal parts on it. Neighbouring lines are ${g}$ mm apart, and both ends of the stick lie exactly on lines. Into at most how many equal parts can the stick be divided in this way? The paper is large enough.",
             f"${k}$", [(f"${k+1}$", "rounded-up", (f"${k+1}$ завсарт савааны урт хүрэхгүй. Дээш нь бүхэлчилж болохгүй.", f"The stick is too short for ${k+1}$ gaps. The number may not be rounded up.")), (f"${L*g}$", "arith", ("Үржүүлжээ. Савааны уртад хэдэн завсар багтахыг олоорой.", "The numbers were multiplied. Find how many gaps fit into the length of the stick.")), (f"${shown}$", "halfway", ("Энэ нь зурагт үзүүлсэн тоо. Савааг эгцлэх тусам олон шугам огтолно.", "That is the number in the figure. The steeper the stick lies, the more lines it crosses."))],
             (f"Параллель шугамууд савааг тэнцүү хэсэгт хуваана. $n$ хэсэгт хуваахад захын хоёр шугамын хоорондох зай ${g}n$ мм. Энэ нь савааны уртаас ихгүй: ${g}n \\le {10*L}$. ${g} \\cdot {k} = {g*k}$, ${g} \\cdot {k+1} = {g*(k+1)}$ тул $n = {k}$.",
              f"The parallel lines cut the stick into equal parts. For $n$ parts the two outer lines are ${g}n$ mm apart, which cannot be more than the length of the stick: ${g}n \\le {10*L}$. Since ${g} \\cdot {k} = {g*k}$ and ${g} \\cdot {k+1} = {g*(k+1)}$, $n = {k}$."),
             ("Савааг шугамуудад бараг перпендикуляр тавивал хэдэн завсар огтлох вэ?", "How many gaps does the stick cross when it lies almost perpendicular to the lines?"),
             [f"{g}*{k} <= {10*L}", f"{g}*{k+1} > {10*L}"], fig=f)


@D.kind("figure", 2, [((-2, 6), (-3, 1), (1, 3)), ((4, 5), (-1, 3), (3, -1)), ((-5, 3), (-2, 0), (0, 4))])
def _(a, m, k):
    b, c = tuple(2 * x - y for x, y in zip(m, a)), tuple(2 * x - y for x, y in zip(k, a))
    s = Q(k[1] - m[1], k[0] - m[0])
    b0, b1 = b[1] - s * b[0], m[1] - s * m[0]
    assert c[1] == s * c[0] + b0 and all(abs(v) <= 8 for v in b + c)
    return P("Зурагт $ABC$ гурвалжны $A$ орой ба $MN$ дундаж шугамыг үзүүлэв. $M$ нь $AB$-ийн, $N$ нь $AC$-ийн дундаж цэг. $BC$ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             "The figure shows the vertex $A$ and the midsegment $MN$ of triangle $ABC$. $M$ is the midpoint of $AB$ and $N$ is the midpoint of $AC$. Write the equation of the line $BC$ in the form $y = mx + b$.",
             Y(s, b0), [(Y(s, b1), "halfway", ("Энэ нь $MN$ шулууны тэгшитгэл.", "That is the equation of the line $MN$.")), (Y(s, a[1] - s * a[0]), "arith", ("Энэ шулуун $A$ оройг дайрна. $BC$ нь $MN$-ийн нөгөө талд байна.", "This line passes through $A$. $BC$ is on the other side of $MN$.")), (Y(-s, b[1] + s * b[0]), "slope-sign", ("Налалтын тэмдэг буруу. $BC$ нь $MN$-тэй параллель.", "The slope has the wrong sign. $BC$ is parallel to $MN$.")), (Y(2 * s, b0), "arith", ("Налалтыг хоёр дахин авчээ. Параллель шулууны налалт ижил.", "The slope was doubled. Parallel lines have the same slope."))],
             (f"$B$ нь $A$-гаас $M$-ийг дайрч мөн тийм хол: $B{pt(*b)}$, $C{pt(*c)}$. $BC \\parallel MN$ тул $m = {rat(s)}$. $B$-г орлуулбал $b = {rat(b[1])} - {br_(s)} \\cdot {br_(b[0])} = {rat(b0)}$.",
              f"$B$ is as far beyond $M$ as $M$ is from $A$: $B{pt(*b)}$, $C{pt(*c)}$. $BC \\parallel MN$, so $m = {rat(s)}$. Using $B$, $b = {rat(b[1])} - {br_(s)} \\cdot {br_(b[0])} = {rat(b0)}$."),
             ("$BC$ нь $MN$-ийг $A$ төвөөс $2$ коэффициенттэй гомотетоор хувиргахад гарна.", "$BC$ is the image of $MN$ under the dilation with centre $A$ and scale factor $2$."),
             [f"Eq({S(s)}*({b[0]})+({S(b0)}), {b[1]})", f"Eq({S(s)}*({c[0]})+({S(b0)}), {c[1]})"],
             fig=plane(x=(-8, 8), y=(-8, 8), paths=[[fp(m), fp(k)]], points=[(*a, "A"), (*m, "M"), (*k, "N")]))


def br_(v):
    s = rat(v)
    return f"({s})" if s.startswith("-") and "frac" not in s else (f"\\left({s}\\right)" if s.startswith("-") else s)


@D.kind("multi-step", 3, [(10, 10, 12), (12, 8, 10), (16, 8, 12)])
def _(AB, AC, BC):
    p = AB + AC + BC
    t = Q(p, 2 * (AB + AC))
    ad = t * AB
    assert t < 1 and t * p == (1 - t) * (AB + AC) + t * BC + BC and (1 - t) * AB != ad
    T = tri(AB, AC, BC)
    T |= {"D": on(T["A"], T["B"], t), "E": on(T["A"], T["C"], t)}
    return P(f"$ABC$ гурвалжны $AB = {AB}$, $AC = {AC}$, $BC = {BC}$. Зурагт $DE \\parallel BC$ ба $ADE$ гурвалжин, $DBCE$ трапецын периметр тэнцүү. $AD$-ийн уртыг олоорой.",
             f"In triangle $ABC$, $AB = {AB}$, $AC = {AC}$ and $BC = {BC}$. In the figure $DE \\parallel BC$, and triangle $ADE$ and trapezoid $DBCE$ have equal perimeters. Find the length of $AD$.",
             d(ad), [(d(Q(AB, 2)), "guess-half", ("$AB$-г хагаслахад $DE$ нь дундаж шугам болно. Хоёр периметрийг тооцож үзвэл тэнцэхгүй.", "Halving $AB$ makes $DE$ a midsegment. Work out both perimeters: they are not equal.")), (d(AB - ad), "halfway", ("Энэ нь $DB$-ийн урт.", "That is the length of $DB$.")), (d(t * BC), "halfway", ("Энэ нь $DE$-ийн урт.", "That is the length of $DE$.")), (d(t * AC), "halfway", ("Энэ нь $AE$-ийн урт.", "That is the length of $AE$."))],
             (f"$\\frac{{AD}}{{AB}} = t$ гэвэл $\\triangle ADE$-ийн периметр ${p}t$. Трапецынх ${AB+AC}(1 - t) + {BC} + {BC}t$. Тэнцүүлбэл ${2*(AB+AC)}t = {p}$, $t = {rat(t)}$. $AD = {rat(t)} \\cdot {AB} = {dec(ad)}$.",
              f"Let $\\frac{{AD}}{{AB}} = t$. The perimeter of $\\triangle ADE$ is ${p}t$, and that of the trapezoid is ${AB+AC}(1 - t) + {BC} + {BC}t$. Setting them equal gives ${2*(AB+AC)}t = {p}$, $t = {rat(t)}$. $AD = {rat(t)} \\cdot {AB} = {dec(ad)}$."),
             ("$DE$ хоёр периметрт хоёуланд нь орно. Бүх уртыг $\\frac{AD}{AB}$ харьцаагаар илэрхийлээрэй.", "$DE$ belongs to both perimeters. Express every length with the ratio $\\frac{AD}{AB}$."),
             [f"Eq({S(t)}*{p}, (1-{S(t)})*{AB+AC} + {BC} + {S(t)}*{BC})", f"Eq({S(t)}*{AB}, {S(ad)})"],
             fig=geo_fig(T, [seg("A", "B"), seg("A", "C"), seg("B", "C", BC), seg("D", "E")], show="ABCDE", height=170))


@D.kind("figure", 2, [(Q(3, 2), 14, (0, 9)), (Q(2, 3), 15, (0, 6)), (Q(5, 4), 12, (0, 10))])
def _(r, ab, y):
    bc = r * ab
    x0 = r.q if r.q > 2 else 4
    fig = plane(x=(0, 8), y=y, data=True, paths=[[(0, 0), (8, float(8 * r))] if 8 * r <= y[1] else [(0, 0), (float(y[1] / r), float(y[1]))]], xLabel="AD", yLabel="DE")
    y0 = r * x0
    return P(f"$ABC$ гурвалжинд $AB = {ab}$ см. $D$ цэг $AB$ тал дээр, $E$ цэг $AC$ тал дээр оршиж, $DE \\parallel BC$ хэвээр шилжинэ. Зурагт $DE$ нь $AD$-ээс хэрхэн хамаарах графикийн эхний хэсгийг үзүүлэв. Хоёр хэмжээ сантиметрээр өгөгдсөн. $BC$ хэдэн см вэ?",
             f"In triangle $ABC$, $AB = {ab}$ cm. $D$ moves on $AB$ and $E$ on $AC$ so that $DE \\parallel BC$ all the time. The first part of the graph shows how $DE$ depends on $AD$, both in centimetres. How many cm is $BC$?",
             n(bc), [(n(Q(ab) / r), "inverted", ("Тэнхлэгүүдийг сольж уншжээ. Хэвтээ тэнхлэг дээр $AD$ байна.", "The axes were read the wrong way round. $AD$ is on the horizontal axis.")), (n(ab + y0 - x0), "added", ("$DE$ ба $AD$-ийн зөрүү тогтмол гэж үзжээ. Тогтмол нь харьцаа.", "The difference between $DE$ and $AD$ was taken as constant. It is the ratio that is constant.")), (n(y[1]), "halfway", ("Энэ бол босоо тэнхлэгийн хамгийн их утга. График $AB$ хүртэл үргэлжилнэ.", "That is only the top of the vertical axis. The graph goes on as far as $AB$."))],
             (f"$\\triangle ADE \\sim \\triangle ABC$ тул $\\frac{{DE}}{{AD}}$ тогтмол. Графикаас $AD = {x0}$ үед $DE = {rat(y0)}$, харьцаа нь ${rat(r)}$. $D$ нь $B$-д хүрэхэд $BC = {rat(r)} \\cdot {ab} = {rat(bc)}$ см.",
              f"$\\triangle ADE \\sim \\triangle ABC$, so $\\frac{{DE}}{{AD}}$ is constant. On the graph $DE = {rat(y0)}$ when $AD = {x0}$, so the ratio is ${rat(r)}$. When $D$ reaches $B$, $BC = {rat(r)} \\cdot {ab} = {rat(bc)}$ cm."),
             ("$D$ цэг $B$-д хүрэхэд $DE$ ямар хэрчимтэй давхцах вэ?", "What segment does $DE$ become when $D$ reaches $B$?"),
             [f"Eq(Rational({y0}, {x0})*{ab}, {S(bc)})"], fig=fig)


@D.kind("modelling", 3, [(12, 18, 2, 3), (20, 30, 1, 1), (24, 12, 4, 1)])
def _(AB, AC, p, q):
    t = 1 / (Q(p, AB) + Q(q, AC))
    assert t < Q(AB, p) and t < Q(AC, q) and Q(p * t, AB) == Q(AC - q * t, AC)
    eq = Q(AC, p + q)
    T = tri(AB, AC, max(AB, AC) * .8)
    s = t * Q(1, 2)
    T |= {"D": on(T["A"], T["B"], Q(p * s, AB)), "E": on(T["C"], T["A"], Q(q * s, AC))}
    sec = lambda v: u(v, "с", "s", rat)
    return P(f"$ABC$ гурвалжинд $AB = {AB}$ см, $AC = {AC}$ см. $D$ цэг $A$-гаас $B$ рүү ${p}$ см/с, $E$ цэг $C$-ээс $A$ руу ${q}$ см/с хурдтай зэрэг хөдлөв. Зурагт тэдний нэг агшны байрлалыг үзүүлэв. Хөдөлсөн үеэс хойш хэдэн секундийн дараа $DE \\parallel BC$ болох вэ?",
             f"In triangle $ABC$, $AB = {AB}$ cm and $AC = {AC}$ cm. At the same moment $D$ sets off from $A$ towards $B$ at ${p}$ cm/s and $E$ sets off from $C$ towards $A$ at ${q}$ cm/s. The figure shows them at one moment. How many seconds after the start is $DE \\parallel BC$?",
             sec(t), [(sec(eq), "arith", ("$AD = AE$ байх агшныг олжээ. Урт биш, харьцаа тэнцүү байх ёстой.", "This finds when $AD = AE$. The ratios must be equal, not the lengths.")), (sec(Q(AB, 2 * p) if Q(AB, 2 * p) != t else Q(AB, p)), "halfway", ("Зөвхөн $D$ цэгийн замыг тооцжээ. $E$ цэг тэр үед өөр харьцаатай байна.", "Only the path of $D$ was used. At that moment the ratio for $E$ is different.") if Q(AB, 2 * p) != t else ("Энэ үед $D$ цэг $B$-д хүрчихсэн байна.", "At that moment $D$ has already reached $B$.")), (sec(Q(AC, q)), "halfway", ("Энэ үед $E$ цэг $A$-д хүрчихсэн байна.", "At that moment $E$ has already reached $A$.")),
                       (sec(Q(AB, p)), "halfway", ("Энэ үед $D$ цэг $B$-д хүрчихсэн байна.", "At that moment $D$ has already reached $B$.")),
                       (sec(t / 2), "arith", ("Энэ үеийн $\\frac{AD}{AB}$ ба $\\frac{AE}{AC}$-г тооцоорой. Тэд тэнцүү биш.", "Work out $\\frac{AD}{AB}$ and $\\frac{AE}{AC}$ at this moment. They are not equal."))],
             (f"$t$ секундийн дараа $AD = {'' if p == 1 else p}t$, $AE = {AC} - {'' if q == 1 else q}t$. $\\frac{{{'' if p == 1 else p}t}}{{{AB}}} = \\frac{{{AC} - {'' if q == 1 else q}t}}{{{AC}}}$ байх ёстой. Эндээс $t = {rat(t)}$ с. Урвуу теоремоор тэр үед $DE \\parallel BC$.",
              f"After $t$ seconds $AD = {'' if p == 1 else p}t$ and $AE = {AC} - {'' if q == 1 else q}t$. We need $\\frac{{{'' if p == 1 else p}t}}{{{AB}}} = \\frac{{{AC} - {'' if q == 1 else q}t}}{{{AC}}}$. This gives $t = {rat(t)}$ s. By the converse theorem $DE \\parallel BC$ then."),
             ("$E$ цэг $C$-ээс эхэлсэн. $AE$-г $t$-ээр илэрхийлээрэй.", "$E$ starts from $C$. Express $AE$ in terms of $t$."),
             [f"Eq({p}*{S(t)}/{AB}, ({AC}-{q}*{S(t)})/{AC})"], fig=geo_fig(T, [seg("A", "B"), seg("A", "C"), seg("B", "C"), seg("D", "E", dashed=True)], show="ABCDE", height=175))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Гипотенуз руу буулгасан өндөр", "The altitude to the hypotenuse"),
         ("Гипотенуз руу буулгасан өндөр гурвалжныг өөртэй нь төстэй хоёр гурвалжинд хуваана.", "The altitude to the hypotenuse cuts a right triangle into two triangles similar to it."),
         ("Геометр дунджийн хамаарлаар өндөр, катет, гипотенузын хэсгийг олох.", "Use the geometric mean relations to find the altitude, a leg or a piece of the hypotenuse."),
         ("$CH$ нь $AB$ гипотенуз руу буулгасан өндөр бол $CH^2 = AH \\cdot HB$, $AC^2 = AH \\cdot AB$, $BC^2 = HB \\cdot AB$.", "If $CH$ is the altitude to the hypotenuse $AB$, then $CH^2 = AH \\cdot HB$, $AC^2 = AH \\cdot AB$ and $BC^2 = HB \\cdot AB$."))
RT = ("$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $CH$ нь гипотенуз руу буулгасан өндөр.", "In triangle $ABC$, $\\angle C = 90^\\circ$ and $CH$ is the altitude to the hypotenuse.")


@E.kind("figure", 1, [(4, 6), (5, 10), (8, 12)])
def _(p, b):
    c = Q(b * b, p)
    q = c - p
    assert c.q == 1
    return P(f"{RT[0]} Зурагт $AH = {p}$, $AC = {b}$. $HB$-ийн уртыг олоорой.", f"{RT[1]} In the figure $AH = {p}$ and $AC = {b}$. Find the length of $HB$.",
             n(q), [(n(c), "halfway", ("Энэ нь бүх гипотенуз $AB$.", "That is the whole hypotenuse $AB$.")), (n(b - p), "arith", ("$AC$-ээс $AH$-ийг хасжээ. Эдгээр нь нэг шулуун дээрх хэрчим биш.", "$AH$ was subtracted from $AC$. They are not parts of one line.")), (n(Q(b * p, 1)), "arith", ("Үржүүлжээ. $AC^2 = AH \\cdot AB$ гэдгээс $AB$-г олоорой.", "The lengths were multiplied. Find $AB$ from $AC^2 = AH \\cdot AB$.")), (n(Q(p * p, b)), "inverted", ("Харьцааг урвуугаар нь бичжээ. $AC$ нь $AH$ ба $AB$-гийн геометр дундаж.", "The ratio is upside down. $AC$ is the geometric mean of $AH$ and $AB$."))],
             (f"$\\triangle AHC \\sim \\triangle ACB$ тул $AC^2 = AH \\cdot AB$: ${b*b} = {p} \\cdot AB$, $AB = {c}$. $HB = {c} - {p} = {q}$.", f"$\\triangle AHC \\sim \\triangle ACB$, so $AC^2 = AH \\cdot AB$: ${b*b} = {p} \\cdot AB$, $AB = {c}$. $HB = {c} - {p} = {q}$."),
             ("Эхлээд бүх гипотенузыг олоорой.", "Find the whole hypotenuse first."), [f"Eq({b}**2, {p}*({p}+{q}))"], fig=alt_fig(p, q, AC=b, AH=p))


@E.kind("reverse", 2, [(25, 12), (26, 12), (29, 10)])
def _(c, h):
    r = isqrt(c * c - 4 * h * h)
    assert r * r == c * c - 4 * h * h
    p, q = Q(c - r, 2), Q(c + r, 2)
    return P(f"{RT[0]} Зурагт $AB = {c}$, $CH = {h}$ ба $AH < HB$. $AH$-ийн уртыг олоорой.", f"{RT[1]} In the figure $AB = {c}$, $CH = {h}$ and $AH < HB$. Find the length of $AH$.",
             n(p), [(n(q), "other-root", ("Энэ нь $HB$-ийн урт. $AH$ нь богино хэсэг.", "That is the length of $HB$. $AH$ is the shorter piece.")), (n(c - h), "arith", ("Гипотенузаас өндрийг хасжээ.", "The altitude was subtracted from the hypotenuse.")), (n(Q(h * h, c)), "part-whole", ("$CH^2 = AH \\cdot AB$ гэж бичжээ. Өндөр нь хоёр хэсгийн геометр дундаж.", "This uses $CH^2 = AH \\cdot AB$. The altitude is the geometric mean of the two pieces.")), (n(Q(c, 2)), "guess-half", ("$H$ цэг гипотенузын дундаж цэг биш.", "$H$ is not the midpoint of the hypotenuse."))],
             (f"$AH = x$ гэвэл $HB = {c} - x$. $x({c} - x) = {h*h}$, $x^2 - {c}x + {h*h} = 0$. $(x - {p})(x - {q}) = 0$. $AH < HB$ тул $AH = {p}$.", f"Let $AH = x$, so $HB = {c} - x$. $x({c} - x) = {h*h}$, $x^2 - {c}x + {h*h} = 0$. $(x - {p})(x - {q}) = 0$. As $AH < HB$, $AH = {p}$."),
             ("$AH = x$ гээд $HB$-г $x$-ээр илэрхийлээрэй.", "Let $AH = x$ and express $HB$ in terms of $x$."), [f"Eq({p}*{q}, {h}**2)", f"Eq({p}+{q}, {c})"], fig=alt_fig(p, q, extra=[note("n", h)], more={"n": (float(p) + c * 0.055, h * 0.45)}))


@E.kind("compare", 3, [(20,), (18,), (25,)])
def _(c):
    m = Q(c, 2)
    return P(f"Тэгш өнцөгт гурвалжны гипотенузын урт ${c}$ см, катетуудын урт мэдэгдэхгүй. Гипотенуз руу буулгасан өндөр хамгийн ихдээ хэдэн см байж болох вэ?",
             f"The hypotenuse of a right triangle is ${c}$ cm long. The lengths of the legs are not known. What is the greatest possible length, in cm, of the altitude to the hypotenuse?",
             d(m), [(d(m * m), "root-forgotten", ("Энэ нь өндрийн квадратын хамгийн их утга.", "That is the greatest value of the square of the altitude.")), (d(Q(c, 4)), "arith", ("Гипотенузын дөрөвний нэгийг авчээ. Хоёр хэсгийн үржвэр хэзээ хамгийн их болохыг олоорой.", "This is a quarter of the hypotenuse. Find when the product of the two pieces is greatest.")), (f"${c}$", "arith", ("Өндөр гипотенузтай тэнцүү байж чадахгүй. Катет бүр гипотенузаас богино, өндөр катетаас богино.", "The altitude cannot equal the hypotenuse. Each leg is shorter than that, and the altitude is shorter than a leg."))],
             (f"Гипотенузын нэг хэсэг $x$ бол $h^2 = x({c} - x)$. Энэ парабол $x = 0$ ба $x = {c}$ үед тэгтэй тэнцэх тул хамгийн их утгаа $x = {dec(m)}$ үед авна. $h^2 = {dec(m)}^2$, $h = {dec(m)}$ см.",
              f"If one piece of the hypotenuse is $x$, then $h^2 = x({c} - x)$. This parabola is zero at $x = 0$ and $x = {c}$, so its greatest value is at $x = {dec(m)}$. $h^2 = {dec(m)}^2$, $h = {dec(m)}$ cm."),
             ("Өндрийн квадратыг гипотенузын нэг хэсгээр илэрхийлээрэй. Ямар график гарах вэ?", "Express the square of the altitude with one piece of the hypotenuse. What graph do you get?"),
             [f"Eq({S(m)}*({c}-{S(m)}), {S(m*m)})", f"({S(m)}-1)*({c}-{S(m)}+1) < {S(m*m)}", f"({S(m)}+1)*({c}-{S(m)}-1) < {S(m*m)}"])


@E.kind("find-the-mistake", 2, [(25, 9), (50, 32), (169, 25)])
def _(c, p):
    q = c - p
    a, w, h = isqrt(p * c), isqrt(q * c), isqrt(p * q)
    assert a * a == p * c and w * w == q * c and h * h == p * q
    return P(f"{RT[0]} $AB = {c}$, $AH = {p}$. Билгүүн $AC^2 = {q} \\cdot {c}$ гэж бичээд $AC = {w}$ гэсэн буруу хариу гаргав. $AC$-ийн зөв уртыг олоорой.",
             f"{RT[1]} $AB = {c}$ and $AH = {p}$. Bilguun wrote $AC^2 = {q} \\cdot {c}$ and got the wrong answer $AC = {w}$. Find the correct length of $AC$.",
             f"${a}$", [(f"${h}$", "halfway", ("Энэ нь $CH$ өндрийн урт.", "That is the length of the altitude $CH$.")), (f"${w}$", "far-piece"), (f"${p*c}$", "root-forgotten", ("Энэ нь $AC^2$. Язгуур авна.", "That is $AC^2$. Take the root.")), (n(Q(c + p, 2)), "average", ("Арифметик дундаж авчээ. Энд геометр дундаж хэрэгтэй.", "That is the ordinary mean. The geometric mean is needed here."))],
             (f"$AC$ катеттай залгаа хэсэг нь $HB$ биш, $AH$. $AC^2 = AH \\cdot AB = {p} \\cdot {c} = {p*c}$, $AC = {a}$.", f"The piece next to the leg $AC$ is $AH$, not $HB$. $AC^2 = AH \\cdot AB = {p} \\cdot {c} = {p*c}$, $AC = {a}$."),
             ("Билгүүн гипотенузын аль хэсгийг авсныг хараарай.", "See what piece of the hypotenuse Bilguun used."), [f"Eq({a}**2, {p}*{c})", f"Eq({w}**2, ({c}-{p})*{c})"])


@E.kind("multi-step", 2, [(2, 3, 26), (1, 2, 15), (3, 1, 20)])
def _(a, b, c):
    p = Q(c * a * a, a * a + b * b)
    q = c - p
    assert p.q == 1
    return P(f"{RT[0]} $AC : BC = {a} : {b}$, $AB = {c}$. $AH$-ийн уртыг олоорой.", f"{RT[1]} $AC : BC = {a} : {b}$ and $AB = {c}$. Find the length of $AH$.",
             n(p), [(n(Q(c * a, a + b)), "area-once", ("Гипотенузыг катетуудын харьцаагаар хуваажээ. Хэсгүүд нь катетын квадратуудын харьцаатай.", "The hypotenuse was divided in the ratio of the legs. Its pieces are in the ratio of their squares.")), (n(q), "far-piece", ("Энэ нь $HB$-ийн урт.", "That is the length of $HB$.")), (n(Q(c * a, b) if a < b else Q(c, a)), "arith", ("Харьцааны хоёр тоог шууд хуваажээ. Хэсгүүдийн нийлбэр $AB$ болохыг ашиглаарай.", "The two numbers of the ratio were simply divided. Use that the pieces add up to $AB$."))],
             (f"$AC^2 = AH \\cdot AB$, $BC^2 = HB \\cdot AB$ тул $AH : HB = AC^2 : BC^2 = {a*a} : {b*b}$. $AH = \\frac{{{a*a}}}{{{a*a+b*b}}} \\cdot {c} = {p}$.", f"$AC^2 = AH \\cdot AB$ and $BC^2 = HB \\cdot AB$, so $AH : HB = AC^2 : BC^2 = {a*a} : {b*b}$. $AH = \\frac{{{a*a}}}{{{a*a+b*b}}} \\cdot {c} = {p}$."),
             ("Хоёр катетын квадратыг гипотенузын хэсгээр илэрхийлж, хуваагаарай.", "Express the squares of both legs with the pieces of the hypotenuse and divide."), [f"Eq({p}*{b*b}, ({c}-{p})*{a*a})"])


@E.kind("figure", 3, [(125, 100), (27, 18), (64, 48)])
def _(a, b):
    r = Q(b, a)
    c3, c4 = b * r, b * r * r
    # cos B = r: AH, HB from CH
    hb = a * float(r) / sqrt(1 - float(r) ** 2)
    ah = a * a / hb
    T = right_tri(ah, hb)
    T["K"] = foot(T["H"], T["C"], T["B"])
    T["L"] = foot(T["K"], T["A"], T["B"])
    T["M"] = foot(T["L"], T["C"], T["B"])
    near(dist(T["C"], T["H"]), a), near(dist(T["H"], T["K"]), b), near(dist(T["K"], T["L"]), c3), near(dist(T["L"], T["M"]), c4)
    fig = geo_fig(T, [seg("A", "C"), seg("C", "B"), seg("A", "B"), seg("C", "H"), seg("H", "K"), seg("K", "L"), seg("L", "M")], show="ABCHKLM", height=210)
    return P(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$. $CH$ өндрийг, дараа нь $HK \\perp BC$, $KL \\perp AB$, $LM \\perp BC$ хэрчмийг дараалан татав. $CH = {a}$, $HK = {b}$. $LM$-ийн уртыг олоорой.",
             f"In triangle $ABC$, $\\angle C = 90^\\circ$. The altitude $CH$ is drawn, then $HK \\perp BC$, $KL \\perp AB$ and $LM \\perp BC$ one after another. $CH = {a}$ and $HK = {b}$. Find the length of $LM$.",
             n(c4), [(n(a - 3 * (a - b)), "added", ("Алхам бүрд ижил тоо хасжээ. Хэрчмүүд ижил тоогоор үржигдэж богиносно.", "The same number was subtracted each time. The segments are multiplied by the same number.")), (n(c3), "halfway", ("Энэ нь $KL$-ийн урт.", "That is the length of $KL$.")), (n(c4 * r), "arith", ("Нэг удаа илүү үржүүлжээ.", "This multiplies one time too many."))],
             (f"$\\angle HCK$, $\\angle KHL$, $\\angle LKM$ бүгд $90^\\circ - \\angle B$ тул тэгш өнцөгт $CKH$, $HLK$, $KML$ гурвалжнууд төстэй. Иймд хэрчим бүр өмнөхөөсөө ${F(b, a)} = {rat(r)}$ дахин өөрчлөгдөнө. $KL = {b} \\cdot {rat(r)} = {rat(c3)}$, $LM = {rat(c3)} \\cdot {rat(r)} = {rat(c4)}$.",
              f"The angles $\\angle HCK$, $\\angle KHL$ and $\\angle LKM$ all equal $90^\\circ - \\angle B$, so the right triangles $CKH$, $HLK$ and $KML$ are similar. So each segment is ${F(b, a)} = {rat(r)}$ of the one before. $KL = {b} \\cdot {rat(r)} = {rat(c3)}$, $LM = {rat(c3)} \\cdot {rat(r)} = {rat(c4)}$."),
             ("Дараалсан хэрчмүүдийн харьцаа яагаад ижил вэ? Тэгш өнцөгт гурвалжнуудын хурц өнцгийг жишээрэй.", "Why do neighbouring segments have the same ratio? Compare the acute angles of the right triangles."),
             [f"Eq({a}*Rational({b},{a})**3, {S(c4)})"], fig=fig)


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Масштаб ба шууд бус хэмжилт", "Scale and indirect measurement"),
          ("Хүрч болохгүй гурвалжинтай төстэй, хэмжиж болох гурвалжин олно. Нэгжийг ижил болгоорой.", "Find a triangle you can measure that is similar to the one you cannot reach. Use the same units."),
          ("Масштаб, харааны шугамыг ашиглаж бодит хэмжээг олж, шийдвэр гаргах.", "Use a scale or a line of sight to find a real size and make a decision."),
          ("$1 : n$ масштабтай зураг дээрх $1$ см нь бодитоор $n$ см. Харгалзах уртуудыг нэрлээд пропорц бичнэ.", "On a drawing with scale $1 : n$, $1$ cm stands for $n$ cm. Name the corresponding lengths, then write the proportion."))


@FF.kind("modelling", 2, [(90, 60, 25, 18), (130, 110, 30, 20), (230, 90, 40, 30)])
def _(a, b, w, h):
    n1, n2 = Q(100 * a, w), Q(100 * b, h)
    need = max(n1, n2)
    N = -(-need // 100) * 100
    fit = lambda t: Q(100 * a, t) <= w and Q(100 * b, t) <= h
    turn = lambda t: Q(100 * b, t) <= w and Q(100 * a, t) <= h
    assert fit(N) and not fit(N - 100) and not turn(N - 100) and need % 100 != 0
    s = lambda t: f"$1 : {big(t)}$"
    return P(f"Урт нь ${a}$ м, өргөн нь ${b}$ м тэгш өнцөгт хашааны бүтэн зургийг ${w} \\times {h}$ см цаасан дээр зурна. Масштаб $1 : n$, энд $n$ нь $100$-д хуваагдах тоо. Зураг цаасанд багтах хамгийн том масштабыг $1 : n$ хэлбэрээр бичээрэй.",
             f"A plan of a whole rectangular yard, ${a}$ m long and ${b}$ m wide, will be drawn on a sheet of ${w} \\times {h}$ cm. The scale is $1 : n$, where $n$ is a multiple of $100$. Write the largest scale for which the plan fits on the sheet, in the form $1 : n$.",
             s(N), [(s(N - 100), "rounded-down", ("Энэ масштабтай зураг цаасанд багтахгүй. Хоёр талыг хоёуланг нь шалгаарай.", "With this scale the plan does not fit on the sheet. Check both sides.")), (s(N + 100), "arith", ("Багтах боловч үүнээс том масштаб бий. $n$ бага байх тусам зураг том.", "It fits, but there is a larger scale. The smaller $n$ is, the larger the plan.")), (s(N * 10), "units", ("Метрийг сантиметрт буруу шилжүүлжээ. $1$ м нь $100$ см.", "Metres were changed to centimetres wrongly. $1$ m is $100$ cm."))],
             (f"Урт талд ${F(big(100*a), 'n')} \\le {w}$, богино талд ${F(big(100*b), 'n')} \\le {h}$ байна. Хоёуланг нь $n = {N}$ хангана, $n = {N-100}$ хангахгүй. Масштаб {s(N)}.",
              f"For the long side ${F(big(100*a), 'n')} \\le {w}$ and for the short side ${F(big(100*b), 'n')} \\le {h}$. $n = {N}$ satisfies both, $n = {N-100}$ does not. The scale is {s(N)}."),
             ("Урт, өргөн хоёр хоёулаа цаасандаа багтах ёстой. $n$ бага байх тусам зураг том гарна.", "Both the length and the width must fit. A smaller $n$ gives a larger plan."),
             [f"And({100*a} <= {N}*{w}, {100*b} <= {N}*{h})", f"Or({100*a} > {N-100}*{w}, {100*b} > {N-100}*{h})"])


ROOM = [(50, 60, [(1, 1), (8, 1), (8, 6), (5, 6), (5, 4), (1, 4)], (1, 1), (8, 1)), (40, 55, [(1, 1), (6, 1), (6, 3), (9, 3), (9, 6), (1, 6)], (9, 6), (1, 6)), (30, 40, [(1, 0), (4, 0), (4, 2), (10, 2), (10, 6), (1, 6)], (1, 6), (10, 6))]


@FF.kind("figure", 2, ROOM)
def _(sc, w, poly, a, b):
    L = abs(a[0] - b[0])
    real = L * sc
    k = real // w
    assert real % w
    fig = plane(x=(0, 11), y=(0, 7), bare=True, paths=[close(poly)], points=[(*a, "A"), (*b, "B")])
    return P(f"Зурагт өрөөний $1 : {sc}$ масштабтай зургийг үзүүлэв. Нэг нүдний тал $1$ см. $AB$ ханыг дагуулан ${w}$ см өргөн шүүгээнүүдийг эгнүүлэн тавина. Хамгийн олондоо хэдэн шүүгээ багтах вэ?",
             f"The figure is a plan of a room with scale $1 : {sc}$. The side of one square is $1$ cm. Cabinets ${w}$ cm wide will stand in a row along the wall $AB$. At most how many cabinets fit?",
             f"${k}$", [(f"${k+1}$", "rounded-up", ("Сүүлчийн шүүгээ багтахгүй. Доош нь бүхэлчилнэ.", "The last cabinet does not fit. Round down.")), (f"${L}$", "halfway", ("Энэ нь зураг дээрх ханын урт сантиметрээр.", "That is the length of the wall on the plan in centimetres.")), (f"${k-1}$", "arith", ("Дахиад нэг шүүгээ багтана.", "One more cabinet fits."))],
             (f"$AB$ зураг дээр ${L}$ см тул бодитоор ${L} \\cdot {sc} = {real}$ см. ${w} \\cdot {k} = {w*k}$, ${w} \\cdot {k+1} = {w*(k+1)}$. ${w*k} \\le {real} < {w*(k+1)}$ тул ${k}$ шүүгээ багтана.",
              f"$AB$ is ${L}$ cm on the plan, so it is really ${L} \\cdot {sc} = {real}$ cm. ${w} \\cdot {k} = {w*k}$ and ${w} \\cdot {k+1} = {w*(k+1)}$. As ${w*k} \\le {real} < {w*(k+1)}$, ${k}$ cabinets fit."),
             ("Ханын бодит уртыг сантиметрээр олоорой.", "Find the real length of the wall in centimetres."), [f"{w}*{k} <= {L}*{sc}", f"{w}*{k+1} > {L}*{sc}"], fig=fig)


@FF.kind("compare", 2, [(48, 25000), (36, 50000), (57, 10000)])
def _(m, sc):
    e = Q(sc, 2000)
    real = Q(m * sc, 1000)
    v = lambda t: u(t, "м", "m")
    return P(f"Бат $1 : {big(sc)}$ масштабтай газрын зураг дээр шулуун замын уртыг хамгийн ойрын бүхэл миллиметр хүртэл хэмжээд ${m}$ мм гэж бичив. Үүгээр тооцсон бодит урт замын жинхэнэ уртаас хамгийн ихдээ хэдэн метрээр зөрж болох вэ?",
             f"On a map with scale $1 : {big(sc)}$ Bat measured a straight road to the nearest whole millimetre and wrote ${m}$ mm. By at most how many metres can the real length worked out from this differ from the true length of the road?",
             v(e), [(v(2 * e), "arith", ("$1$ мм-ийн алдааг авчээ. Хамгийн ойрын миллиметр хүртэл хэмжихэд алдаа $0.5$ мм-ээс хэтрэхгүй.", "This uses an error of $1$ mm. When measuring to the nearest millimetre the error is at most $0.5$ mm.")), (v(real), "halfway", ("Энэ нь замын тооцсон урт.", "That is the length of the road worked out from the map.")), (v(e * 10), "units", ("Миллиметрийг метрт буруу шилжүүлжээ. $1$ м нь $1000$ мм.", "Millimetres were changed to metres wrongly. $1$ m is $1000$ mm."))],
             (f"Хэмжилтийн алдаа хамгийн ихдээ $0.5$ мм. Бодитоор $0.5 \\cdot {big(sc)} = {big(sc//2)}$ мм буюу ${dec(e)}$ м. Энэ нь замын уртаас хамаарахгүй.", f"The error of the measurement is at most $0.5$ mm. In reality this is $0.5 \\cdot {big(sc)} = {big(sc//2)}$ mm, which is ${dec(e)}$ m. It does not depend on the length of the road."),
             ("Хамгийн ойрын миллиметр хүртэл хэмжихэд зураг дээр хэдэн миллиметрээр алдаж болох вэ?", "How many millimetres can the error on the map be when the length is rounded to the nearest one?"), [f"Eq(Rational(1,2)*{sc}/1000, {S(e)})"])


@FF.kind("modelling", 3, [(12, 15, 60, 40), (10, 12, 50, 30), (8, 10, 50, 25)])
def _(a, b, arm, s):
    x = Q(b * s, b - a)
    h = Q(a) * x / arm
    assert x.q == 1 and h.q == 1 and h == Q(b) * (x - s) / arm
    f = lambda k: geo_fig({"E": (0, 0), "p": (4, -.55), "q": (4, 1.0), "r": (15, -.55 * 15 / 4), "t": (15, 3.75), "l1": (3.1, 1.55), "l2": (16.6, .85), "ey": (-1.0, 0)},
                          [seg("E", "r"), seg("E", "t"), seg("p", "q", color="accent"), seg("r", "t"), note("l1", ("саваа", "stick")[k]), note("l2", ("цамхаг", "tower")[k]), note("ey", ("нүд", "eye")[k])], height=150)
    v = lambda t: u(t, "м", "m")
    return P(f"Номин гартаа савааг нүднээсээ ${arm}$ см зайд босоо барьж цамхаг руу харав. Савааны ${a}$ см хэсэг цамхгийг яг халхаллаа. Цамхаг руу ${s}$ м ойртоод ижил аргаар барихад ${b}$ см хэсэг нь яг халхлав. Цамхгийн өндөр хэдэн метр вэ? Зураг масштабгүй.",
             f"Nomin held a stick upright ${arm}$ cm from her eye and looked at a tower. ${a}$ cm of the stick just covered the tower. She walked ${s}$ m towards the tower and held the stick in the same way, and now ${b}$ cm of it just covered the tower. How many metres tall is the tower? Not to scale.",
             v(h), [(v(Q(a * s, arm)), "arith", (f"${s}$ м-ийг цамхаг хүртэлх зай гэж авчээ. Энэ нь зөвхөн алхсан зай.", f"${s}$ m was taken as the distance to the tower. It is only the distance walked.")), (v(x), "halfway", ("Энэ нь эхний байрлалаас цамхаг хүртэлх зай.", "That is the distance from the first place to the tower.")), (v(Q(b) * x / arm), "mismatch", ("Хоёр дахь хэмжээг эхний зайтай хослуулжээ.", "The second reading was paired with the first distance."))],
             (f"Цамхаг хүртэлх эхний зай $x$ м, өндөр $h$ м гэе. $\\frac{{h}}{{x}} = \\frac{{{a}}}{{{arm}}}$, $\\frac{{h}}{{x - {s}}} = \\frac{{{b}}}{{{arm}}}$. Эндээс ${a}x = {b}(x - {s})$, $x = {x}$. $h = \\frac{{{a}}}{{{arm}}} \\cdot {x} = {h}$ м.",
              f"Let the first distance to the tower be $x$ m and its height $h$ m. $\\frac{{h}}{{x}} = \\frac{{{a}}}{{{arm}}}$ and $\\frac{{h}}{{x - {s}}} = \\frac{{{b}}}{{{arm}}}$. So ${a}x = {b}(x - {s})$, $x = {x}$. $h = \\frac{{{a}}}{{{arm}}} \\cdot {x} = {h}$ m."),
             ("Хоёр үл мэдэгдэгч бий: өндөр ба эхний зай. Хоёр байрлал хоёр тэгшитгэл өгнө.", "There are two unknowns: the height and the first distance. The two places give two equations."),
             [f"Eq({S(h)}*{arm}, {a}*{x})", f"Eq({S(h)}*{arm}, {b}*({x}-{s}))"], fig=(f(0), f(1)))


@FF.kind("modelling", 2, [(20, 8, Q(8, 5), "хүн", "A person"), (15, 6, Q(5), "мод", "A tree"), (24, 10, Q(15), "барилга", "A building")])
def _(dp, sc, H, mn, en):
    x = H * dp / sc
    v = lambda t: u(t, "м", "m")
    fig = lambda k: geo_fig({"a": (0, -1), "b": (4, -1), "c": (4, 1), "d": (0, 1), "h": (0, 0), "p": (4, .8), "q": (4, -.8), "s": (-9, -1.8), "t": (-9, 1.8), "l1": (2, -1.5), "l2": (-9 - (1.6 + .25 * k), 0), "l3": (-1.0, .95), "l4": (5.5, 0)},
                            [seg("a", "b"), seg("b", "c", color="accent"), seg("c", "d"), seg("d", "h"), seg("h", "a"), seg("s", "t"), seg("s", "p"), seg("t", "q"), note("l1", f"{dp} " + ("см", "cm")[k]), note("l2", ("биет", "object")[k]), note("l3", ("нүх", "hole")[k]), note("l4", ("дэлгэц", "screen")[k])], height=130)
    return P(f"Зурагт хайрцгаар хийсэн камерыг хажуугаас нь үзүүлэв. Гэрэл урд талын жижиг нүхээр орж, нүхнээс ${dp}$ см зайд байх ${sc}$ см өндөр дэлгэц дээр урвуу дүрс үүсгэнэ. Дэлгэц дээр ${dec(H)}$ м өндөр {mn} бүтнээрээ багтахын тулд нүхнээс хамгийн багадаа хэдэн метр зайд байх ёстой вэ? Дэлгэцийн дунд, нүх, биетийн дунд нэг хэвтээ шулуун дээр байна. Зураг масштабгүй.",
             f"The figure shows a camera made from a box, seen from the side. Light enters through a small hole in the front and makes an upside-down image on a screen ${sc}$ cm high that is ${dp}$ cm behind the hole. {en} ${dec(H)}$ m tall must fit on the screen completely. What is the least possible distance to the hole in metres? The middle of the screen, the hole and the middle of the object are on one horizontal line. Not to scale.",
             v(x), [(v(H * sc / dp), "inverted", ("Харьцааг урвуугаар нь авчээ. Дүрс биетээс жижиг бол биет дэлгэцээс хол байна.", "The ratio is upside down. If the image is smaller than the object, the object is farther away than the screen.")), (v(x * 2), "mismatch", ("Биетийн бүтэн өндрийг дэлгэцийн хагас өндөртэй хослуулжээ.", "The whole height of the object was paired with half of the height of the screen.")), (v(x / 2), "mismatch", ("Биетийн хагас өндрийг дэлгэцийн бүтэн өндөртэй хослуулжээ.", "Half of the height of the object was paired with the whole height of the screen."))],
             (f"Нүхэнд оройтой хоёр гурвалжин төстэй. Биет хүртэлх зай $x$ м бол $\\frac{{x}}{{{dp}}} = \\frac{{{dec(H)}}}{{{sc}}}$. $x = \\frac{{{dec(H)} \\cdot {dp}}}{{{sc}}} = {dec(x)}$ м. Үүнээс ойртвол дүрс дэлгэцээс хэтэрнэ.",
              f"The two triangles with a vertex at the hole are similar. If the object is $x$ m away, $\\frac{{x}}{{{dp}}} = \\frac{{{dec(H)}}}{{{sc}}}$. $x = \\frac{{{dec(H)} \\cdot {dp}}}{{{sc}}} = {dec(x)}$ m. Any nearer, and the image is larger than the screen."),
             ("Дүрс яг дэлгэцийн өндөртэй тэнцүү байх тохиолдлыг аваарай.", "Take the case when the image is exactly as high as the screen."), [f"Eq({S(x)}*{sc}, {S(H)}*{dp})"], fig=(fig(0), fig(1)))


@FF.kind("modelling", 3, [(Q(8, 5), Q(3, 5), Q(3, 2), Q(26, 5)), (Q(3, 2), Q(3, 5), Q(6, 5), Q(5)), (Q(17, 10), Q(4, 5), Q(2), Q(6))])
def _(e, a, D, T):
    h = e * D / a
    w = T - h
    assert 0 < w < h
    v = lambda t: u(t, "м", "m")
    e_, a_, D_, T_, h_ = map(float, (e, a, D, T, h))
    near((e_ + h_) / (a_ + D_), e_ / a_)
    fig = lambda k: geo_fig({"E": (-a_, e_), "e0": (-a_, 0), "g0": (-a_ - 1.1, 0), "N": (0, 0), "n1": (0, -T_), "F": (D_, 0), "f1": (D_, -T_), "g1": (D_ + .9, 0), "w0": (0, -h_), "W": (D_, -h_),
                             "m1": (-.68, -.4), "m2": (D_ / 2, .35), "m3": (D_ / 2, (-T_ - h_) / 2), "m4": (D_ + .75, -T_ / 2), "m5": (-a_ - .65, e_ / 2)},
                            [polygon("w0", "W", "f1", "n1", fill=True), seg("g0", "N"), seg("N", "n1"), seg("n1", "f1"), seg("f1", "F"), seg("F", "g1"), seg("e0", "E", color="accent"), seg("E", "W", dashed=True),
                             note("m1", f"{dec(a)} " + ("м", "m")[k]), note("m2", f"{dec(D)} " + ("м", "m")[k]), note("m3", ("ус", "water")[k]), note("m4", f"{dec(T)} " + ("м", "m")[k]), note("m5", f"{dec(e)} " + ("м", "m")[k])], height=250)
    return P(f"Зурагт худгийг босоо зүсэлтээр үзүүлэв. Худгийн ам газартай нэг түвшинд, амны голч ${dec(D)}$ м, амнаас ёроол хүртэл ${dec(T)}$ м. Хүний нүд газраас ${dec(e)}$ м өндөрт байна. Тэр худгийн ирмэгээс ${dec(a)}$ м зайд зогсоход ойрын ирмэгийн дээгүүр усны гадаргын зөвхөн хамгийн холын цэг харагдана. Худаг дахь ус хэдэн метр гүн вэ?",
             f"The figure shows a well cut by a vertical plane. The top of the well is level with the ground. The well is ${dec(D)}$ m across and ${dec(T)}$ m deep from the top to the bottom. A person's eye is ${dec(e)}$ m above the ground. Standing ${dec(a)}$ m from the edge, the person sees over the near edge only the farthest point of the water surface. How many metres deep is the water?",
             v(w), [(v(h), "halfway", ("Энэ нь худгийн амнаас усны гадарга хүртэлх зай.", "That is the distance from the top of the well down to the water.")),
                    (v(T - e * a / D), "inverted", ("Харгалзах талуудыг буруу хослуулжээ. Нүдний өндөрт усны гадарга хүртэлх зай, ирмэг хүртэлх зайд худгийн голч харгалзана.", "The sides were paired wrongly. The height of the eye corresponds to the distance down to the water, and the distance to the edge corresponds to the width of the well.")),
                    (v(h + e), "part-whole", ("Энэ нь нүднээс усны гадарга хүртэлх босоо зай.", "That is the vertical distance from the eye to the water."))],
             (f"Харааны шулуун ойрын ирмэгийн хоёр талд төстэй хоёр тэгш өнцөгт гурвалжин үүсгэнэ. Амнаас усны гадарга хүртэл $h$ м бол $\\frac{{h}}{{{dec(e)}}} = \\frac{{{dec(D)}}}{{{dec(a)}}}$, $h = {dec(h)}$. Усны гүн ${dec(T)} - {dec(h)} = {dec(w)}$ м.",
              f"The line of sight makes two similar right triangles, one on each side of the near edge. If the water surface is $h$ m below the top, $\\frac{{h}}{{{dec(e)}}} = \\frac{{{dec(D)}}}{{{dec(a)}}}$, $h = {dec(h)}$. The water is ${dec(T)} - {dec(h)} = {dec(w)}$ m deep."),
             ("Эхлээд худгийн амнаас усны гадарга хүртэлх зайг олоорой.", "First find how far the water surface is below the top of the well."),
             [f"Eq(({S(e)}+{S(T)}-{S(w)})/({S(a)}+{S(D)}), {S(e)}/{S(a)})"], fig=(fig(0), fig(1)))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Талбай ба эзлэхүүний харьцаа", "Area and volume scale"),
         ("Урт $k$ дахин өөрчлөгдвөл талбай $k^2$, эзлэхүүн ба масс $k^3$ дахин өөрчлөгдөнө.", "When lengths change $k$ times, areas change $k^2$ times, and volumes and masses $k^3$ times."),
         ("Төстэй дүрс, биетийн талбай, эзлэхүүний харьцаанаас урт, уртаас талбай, эзлэхүүн олох.", "Go from lengths to areas and volumes of similar figures and back."),
         ("Талбайн харьцаанаас уртын харьцааг олохдоо квадрат язгуур авна. Масс нь ижил материалтай биетүүдийн эзлэхүүн шиг өөрчлөгдөнө.", "To get the ratio of lengths from the ratio of areas, take the square root. For solids of the same material the mass changes like the volume."))


@G.kind("figure", 3, [([(1, 1), (5, 1), (5, 2), (3, 4), (1, 3)], 5000), ([(1, 1), (5, 1), (6, 3), (6, 4), (1, 4)], 2000), ([(1, 1), (5, 1), (5, 3), (3, 4), (1, 3)], 20000)])
def _(poly, sc):
    A_ = area(poly)
    ha = A_ * Q(sc, 100) ** 2 / 10000
    per = Q(sc, 100) ** 2
    s = lambda t: f"$1 : {big(t)}$"
    return P(f"Зурагт газрын зураг дээрх нуурыг үзүүлэв. Нэг нүдний тал $1$ см. Нуурын бодит талбай ${dec(ha)}$ га. $1$ га $= 10\\,000$ м². Газрын зургийн масштабыг $1 : n$ хэлбэрээр бичээрэй.",
             f"The figure shows a lake on a map. The side of one square is $1$ cm. The real area of the lake is ${dec(ha)}$ ha, and $1$ ha $= 10\\,000$ m². Write the scale of the map in the form $1 : n$.",
             s(sc), [(s(per), "root-forgotten", ("Энэ нь зургийн $1$ см²-т харгалзах квадрат метрийн тоо.", "That is the number of square metres for $1$ cm² of the map.")), (s(sc // 100), "units", ("Энэ нь $1$ см-т харгалзах метр. Сантиметрт шилжүүлээрэй.", "That is the number of metres for $1$ cm. Change it to centimetres.")), (s(per * 100), "area-once", ("Талбайн харьцаанаас язгуур аваагүй байна.", "The square root of the ratio of areas was not taken."))],
             (f"Зураг дээр нуурын талбай ${dec(A_)}$ см². $1$ см² нь ${big(ha*10000)} : {dec(A_)} = {big(per)}$ м². Иймд $1$ см нь $\\sqrt{{{big(per)}}} = {sc//100}$ м $= {big(sc)}$ см. Масштаб {s(sc)}.",
              f"On the map the area of the lake is ${dec(A_)}$ cm². $1$ cm² is ${big(ha*10000)} : {dec(A_)} = {big(per)}$ m². So $1$ cm is $\\sqrt{{{big(per)}}} = {sc//100}$ m $= {big(sc)}$ cm. The scale is {s(sc)}."),
             ("Зураг дээрх талбайг нүдээр тоолж, $1$ см²-т хэдэн м² харгалзахыг олоорой.", "Count the area on the map and find how many m² belong to $1$ cm²."),
             [f"Eq({S(A_)}*({sc}/Integer(100))**2, {S(ha)}*10000)"], fig=plane(x=(0, 8), y=(0, 6), bare=True, regions=[[fp(p) for p in poly]], paths=[close(poly)]))


@G.kind("compare", 2, [("Том хөшөө нь жижгээсээ $3$ дахин өндөр.", "The large one is $3$ times as tall as the small one.", 3, "h"), ("Том хөшөөний суурийн талбай жижгийнхээс $4$ дахин их.", "The base of the large one has $4$ times the area of the base of the small one.", 2, "a"), ("Том хөшөө нь жижгээсээ $125$ дахин хүнд.", "The large one is $125$ times as heavy as the small one.", 5, "m")])
def _(mn, en, k, g):
    lead = {"h": ("$k = 3$.", "$k = 3$."), "a": ("Талбай $k^2 = 4$ дахин их тул $k = 2$.", "The area is $k^2 = 4$ times as large, so $k = 2$."), "m": ("Масс $k^3 = 125$ дахин их тул $k = 5$.", "The mass is $k^3 = 125$ times as large, so $k = 5$.")}[g]
    return P(f"Ижил чулуугаар хийсэн хоёр хөшөө төстэй. {mn} Хөшөөний газарт үзүүлэх даралт нь жинг суурийн талбайд хуваасантай тэнцүү. Том хөшөөний даралт жижгийнхээс хэд дахин их вэ?",
             f"Two statues made of the same stone are similar. {en} The pressure of a statue on the ground is its weight divided by the area of its base. How many times as great is the pressure under the large statue?",
             f"${k}$", [(f"${k**2}$", "area-once", ("Энэ нь суурийн талбайн харьцаа.", "That is the ratio of the areas of the bases.")), (f"${k**3}$", "halfway", ("Энэ нь жингийн харьцаа. Суурийн талбай ч бас өөрчлөгдөнө.", "That is the ratio of the weights. The area of the base changes too.")), ("$1$", "arith", ("Жин ба талбай ижил тоогоор өсдөггүй тул даралт тэнцүү үлдэхгүй.", "The weight and the area do not grow by the same factor, so the pressure does not stay the same."))],
             (f"{lead[0]} Жин эзлэхүүн шиг ${k}^3 = {k**3}$ дахин, суурийн талбай ${k}^2 = {k**2}$ дахин их. Даралт ${F(k**3, k**2)} = {k}$ дахин их.", f"{lead[1]} The weight grows like the volume, ${k}^3 = {k**3}$ times, and the area of the base ${k}^2 = {k**2}$ times. The pressure is ${F(k**3, k**2)} = {k}$ times as great."),
             ("Жин эзлэхүүнтэй хамт, суурь талбайтай хамт өөрчлөгдөнө.", "The weight changes with the volume and the base with the area."), [f"Eq(Rational({k}**3, {k}**2), {k})"])


@G.kind("figure", 2, [("hyp", 18, 32, 3, 4), ("leg", 45, 20, 2.0, 5 ** .5), ("len", 6, 27, 3, 4)])
def _(g, p, q, a, b):
    # isosceles similar triangles drawn outwards on the three sides
    C_, A_, B_ = (0.0, 0.0), (0.0, float(a)), (float(b), 0.0)
    def apex(P1, P2):
        mx, my, dx, dy = (P1[0] + P2[0]) / 2, (P1[1] + P2[1]) / 2, P2[0] - P1[0], P2[1] - P1[1]
        return (mx + dy * .62, my - dx * .62)
    T = {"A": A_, "B": B_, "C": C_, "X": apex(A_, C_), "Y": apex(C_, B_), "Z": apex(B_, A_)}
    assert T["X"][0] < 0 and T["Y"][1] < 0 and T["Z"][0] + T["Z"][1] > 1
    for i, (s, t) in {"X": ("A", "C"), "Y": ("C", "B"), "Z": ("A", "B")}.items():
        T["c" + i] = tuple((T[i][j] * 1.1 + T[s][j] + T[t][j]) / 3.1 for j in (0, 1))
    if g == "hyp":
        ans, lab = p + q, {"cX": p, "cY": q, "cZ": "?"}
        st = ("Катетууд дээрх гурвалжнуудын талбай зурагт бичигдсэн. Гипотенуз дээрх гурвалжны талбайг олоорой.", "The areas of the triangles on the legs are written in the figure. Find the area of the triangle on the hypotenuse.")
        wr = [(n(Q(p + q, 2)), "average", ("Дундаж авчээ. Гипотенуз катет бүрээс урт тул талбай нь хамгийн их байна.", "This is the mean. The hypotenuse is longer than each leg, so its area is the greatest.")), (n(q - p), "arith", ("Талбайг хасжээ. Гипотенуз дээрх нь хамгийн том.", "The areas were subtracted. The one on the hypotenuse is the largest.")), (n(isqrt(p * q)), "arith", ("Геометр дундаж авчээ. Тэр хамаарал өндөрт хамаатай.", "This is the geometric mean. That relation is about the altitude."))]
        why = (f"Катет $a$, $b$, гипотенуз $c$ бол төстэй гурвалжнуудын талбай $ta^2$, $tb^2$, $tc^2$. $a^2 + b^2 = c^2$ тул гипотенуз дээрх талбай ${p} + {q} = {ans}$.", f"If the legs are $a$, $b$ and the hypotenuse is $c$, the areas of the similar triangles are $ta^2$, $tb^2$, $tc^2$. As $a^2 + b^2 = c^2$, the area on the hypotenuse is ${p} + {q} = {ans}$.")
        ck = [f"Eq({p}+{q}, {ans})", f"Eq(Rational({p},{q}), Rational({a},{b})**2)"]
    elif g == "leg":
        ans, lab = p - q, {"cX": q, "cZ": p, "cY": "?"}
        st = ("Гипотенуз ба нэг катет дээрх гурвалжны талбай зурагт бичигдсэн. Нөгөө катет дээрх гурвалжны талбайг олоорой.", "The areas of the triangles on the hypotenuse and on one leg are written in the figure. Find the area of the triangle on the other leg.")
        wr = [(n(p + q), "arith", ("Талбайг нэмжээ. Гипотенуз дээрх талбай нь өөрөө нийлбэр.", "The areas were added. The area on the hypotenuse is itself the sum.")), (n(isqrt(p * q)), "arith", ("Геометр дундаж авчээ. Тэр хамаарал өндөрт хамаатай.", "This is the geometric mean. That relation is about the altitude.")), (n(q), "arith", ("Катетууд тэнцүү биш.", "The legs are not equal."))]
        why = (f"Катет $a$, $b$, гипотенуз $c$ бол төстэй гурвалжнуудын талбай $ta^2$, $tb^2$, $tc^2$. $a^2 + b^2 = c^2$ тул үлдсэн талбай ${p} - {q} = {ans}$.", f"If the legs are $a$, $b$ and the hypotenuse is $c$, the areas of the similar triangles are $ta^2$, $tb^2$, $tc^2$. As $a^2 + b^2 = c^2$, the missing area is ${p} - {q} = {ans}$.")
        ck = [f"Eq({ans}+{q}, {p})"]
        near(q / ans, (a / b) ** 2)
    else:
        c = 10
        ans, lab = Q(q * c * c, p * p), {"cX": q, "cZ": "?"}
        st = ("Катетуудын урт $6$ ба $8$. $6$ урттай катет дээрх гурвалжны талбай $27$. Гипотенуз дээрх гурвалжны талбайг олоорой.", "The legs are $6$ and $8$. The triangle on the leg of length $6$ has area $27$. Find the area of the triangle on the hypotenuse.")
        wr = [(n(Q(q * c, p)), "area-once"), (n(Q(q * 64, 36)), "halfway", ("Энэ нь $8$ урттай катет дээрх гурвалжны талбай.", "That is the area of the triangle on the leg of length $8$.")), (n(q + 64), "arith", ("Урт ба талбайг хольж нэмжээ.", "A length and an area were mixed in one sum."))]
        why = (f"Гипотенуз $\\sqrt{{6^2 + 8^2}} = 10$. Талуудын харьцаа $\\frac{{10}}{{6}} = \\frac{{5}}{{3}}$ тул талбай $27 \\cdot \\left(\\frac{{5}}{{3}}\\right)^2 = {ans}$.", f"The hypotenuse is $\\sqrt{{6^2 + 8^2}} = 10$. The ratio of the sides is $\\frac{{10}}{{6}} = \\frac{{5}}{{3}}$, so the area is $27 \\cdot \\left(\\frac{{5}}{{3}}\\right)^2 = {ans}$.")
        ck = [f"Eq(27*Rational(10,6)**2, {ans})", "Eq(6**2+8**2, 10**2)"]
    fig = geo_fig(T, [polygon("A", "B", "C"), *[polygon(s, t, i, fill=True) for i, (s, t) in {"X": ("A", "C"), "Y": ("C", "B"), "Z": ("A", "B")}.items()], ang("C", "A", "B", right=True), *[note(k, v) for k, v in lab.items()]], height=200)
    return P(f"Зурагт тэгш өнцөгт гурвалжны гурван тал дээр гадагш нь төстэй гурвалжин байгуулжээ. Гурвалжны тал бүр түүн дээрх гурвалжны суурь болно. {st[0]}",
             f"In the figure similar triangles are built outwards on the three sides of a right triangle. Each side is the base of the triangle built on it. {st[1]}",
             n(ans), wr, why, ("Төстэй гурвалжны талбай суурийн квадраттай пропорционал.", "The area of similar triangles is proportional to the square of the base."), ck, fig=fig)


FRACT = [(3, [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 729, 3), (2, [(0, 0), (1, 0), (0, 1)], 256, 4), (3, [(x, y) for x in range(3) for y in range(3) if (x, y) != (1, 1)], 729, 3)]


@G.kind("figure", 3, FRACT)
def _(m, keep, A0, steps):
    c = len(keep)
    ans = Q(A0 * c ** steps, (m * m) ** steps)
    assert ans.q == 1
    pts, objs = {}, []

    def sq(i, x, y, s, fill):
        pts.update({f"{i}0": (x, y), f"{i}1": (x + s, y), f"{i}2": (x + s, y + s), f"{i}3": (x, y + s)})
        objs.append(polygon(*[f"{i}{j}" for j in range(4)], **({"fill": True} if fill else {})))
    W0 = 9.0 if m == 3 else 8.0
    for col, st in enumerate((0, 1, 2)):
        ox = col * (W0 + 2.5)
        cells = [(0.0, 0.0, W0)]
        for _k in range(st):
            cells = [(x + a * s / m, y + b * s / m, s / m) for x, y, s in cells for a, b in keep]
        if st:
            sq(f"f{col}", ox, 0, W0, False)
        for i, (x, y, s) in enumerate(cells):
            sq(f"s{col}_{i}_", ox + x, y, s, True)
        pts[f"t{col}"] = (ox + W0 / 2, -1.5)
        objs.append(note(f"t{col}", st))
    near(sum(s * s for _x, _y, s in cells) / W0 ** 2, c * c / m ** 4)
    return P(f"Зурагт $0$, $1$, $2$ дугаар алхмын дараах дүрсийг үзүүлэв. Алхам бүрд будсан квадрат бүрийг ${m}$ дахин жижигрүүлсэн ${c}$ квадратаар $1$ дугаар алхамтай ижил байрлалаар солино. Эхний квадратын талбай ${A0}$ см². ${steps}$ дугаар алхмын дараа будсан хэсгийн талбай хэдэн см² байх вэ?",
             f"The figure shows the shape after steps $0$, $1$ and $2$. In each step every shaded square is replaced by ${c}$ squares with sides ${m}$ times shorter, placed as in step $1$. The first square has area ${A0}$ cm². What is the shaded area in cm² after step ${steps}$?",
             n(ans), [(n(Q(A0 * c ** (steps - 1), (m * m) ** (steps - 1))), "halfway", ("Энэ нь өмнөх алхмын дараах талбай.", "That is the area after the step before.")), (n(Q(A0, (m * m) ** steps)), "one-square", ("Энэ нь зөвхөн нэг жижиг квадратын талбай.", "That is the area of only one small square.")), (n(Q(A0 * c, m * m)), "halfway", ("Энэ нь $1$ дугаар алхмын дараах талбай.", "That is the area after step $1$.")), (n(A0 - steps * (A0 - Q(A0 * c, m * m)) if A0 - steps * (A0 - Q(A0 * c, m * m)) > 0 else A0), "added", ("Алхам бүрд ижил талбай хассан мэт бодсон. Хасах хэсэг улам жижгэрнэ.", "This takes away the same area in every step. The part taken away gets smaller."))],
             (f"Жижиг квадратын тал ${m}$ дахин богино тул талбай нь ${m*m}$ дахин бага. Ийм ${c}$ квадрат үлдэх тул алхам бүрд талбай $\\frac{{{c}}}{{{m*m}}}$ дахин өөрчлөгдөнө. ${A0} \\cdot \\left(\\frac{{{c}}}{{{m*m}}}\\right)^{steps} = {ans}$ см².",
              f"A small square has a side ${m}$ times shorter, so its area is ${m*m}$ times smaller. There are ${c}$ of them, so in each step the area is multiplied by $\\frac{{{c}}}{{{m*m}}}$. ${A0} \\cdot \\left(\\frac{{{c}}}{{{m*m}}}\\right)^{steps} = {ans}$ cm²."),
             ("Нэг алхамд будсан талбайн ямар хэсэг нь үлдэж байна вэ?", "What fraction of the shaded area is left after one step?"), [f"Eq({A0}*Rational({c},{m*m})**{steps}, {ans})"], fig=geo_fig(pts, objs, height=150))


@G.kind("modelling", 3, [(2700, 5, "Гантиг", "marble"), (1500, 2, "Хүрэл", "bronze"), (800, 3, "Чулуун", "stone")])
def _(M, m, mn, en):
    r = Q(M, m)
    k = next(t for t in range(1, 99) if t ** 3 >= r)
    k2 = next(t for t in range(1, 99) if t ** 2 >= r)
    s = lambda t: f"${t}$"
    return P(f"{mn} хөшөө ${M}$ кг жинтэй. Ижил материалаар түүнтэй төстэй, $n$ дахин намхан хуулбар хийнэ, $n$ нь натурал тоо. Хуулбар ${m}$ кг-аас хүнд байж болохгүй. $n$ хамгийн багадаа хэд вэ?",
             f"A {en} statue has a mass of ${M}$ kg. A similar copy, $n$ times shorter, will be made of the same material, where $n$ is a natural number. The copy may not be heavier than ${m}$ kg. What is the least value of $n$?",
             s(k), [(s(k - 1), "rounded-down", ("Энэ хуулбар арай хүнд гарна.", "This copy is still a little too heavy.")), (s(k2), "area-once", ("Масс $n^2$ дахин багасна гэж үзжээ. Масс эзлэхүүн шиг $n^3$ дахин багасна.", "The mass was divided by $n^2$. The mass gets $n^3$ times smaller, like the volume.")), (s(-(-r // 1)), "arith", ("Масс $n$ дахин багасна гэж үзжээ. Гурван хэмжээс бүгд багасна.", "The mass was divided by $n$. All three dimensions get smaller."))],
             (f"Хуулбарын масс $\\frac{{{M}}}{{n^3}} \\le {m}$ тул $n^3 \\ge {rat(r)}$. ${k-1}^3 = {(k-1)**3}$, ${k}^3 = {k**3}$. Иймд $n = {k}$.", f"The mass of the copy is $\\frac{{{M}}}{{n^3}} \\le {m}$, so $n^3 \\ge {rat(r)}$. ${k-1}^3 = {(k-1)**3}$ and ${k}^3 = {k**3}$. So $n = {k}$."),
             ("Өндөр $n$ дахин багасахад эзлэхүүн хэд дахин багасах вэ?", "How many times smaller does the volume get when the height gets $n$ times smaller?"), [f"Rational({M}, {k}**3) <= {m}", f"Rational({M}, {k-1}**3) > {m}"])


@G.kind("find-the-mistake", 3, [(2, 3, 4), (1, 2, 2), (3, 1, 3)])
def _(a, b, bad):
    c = a + b
    r = lambda x, y: f"{x} : {y}"
    s2 = r(a, b) if bad == 2 else r(a, c)
    a2, c2 = (a, b) if bad == 2 else (a, c)
    s3 = r(a2, c2) if bad == 3 else r(a2 ** 2, c2 ** 2)
    a3, c3 = (a2, c2) if bad == 3 else (a2 ** 2, c2 ** 2)
    s4 = r(a3, c3) if bad == 4 else r(a3, c3 - a3)
    lines = ["\\triangle ADE \\sim \\triangle ABC", f"AD : AB = {s2}", f"S_1 : S_2 = {s3}", f"S_1 : (S_2 - S_1) = {s4}"]
    T = table(["Мөр", "Бичсэн нь"], [[f"${i}$", f"${t}$"] for i, t in enumerate(lines, 1)])
    fix = {2: (f"$2$ дугаар мөрд хэсгийг бүтэн талтай жиших ёстой: $AD : AB = {a} : {c}$.", f"Line $2$ must compare the piece with the whole side: $AD : AB = {a} : {c}$."),
           3: (f"$3$ дугаар мөрд талуудын харьцааны квадрат байх ёстой: $S_1 : S_2 = {a*a} : {c*c}$.", f"Line $3$ needs the square of the ratio of the sides: $S_1 : S_2 = {a*a} : {c*c}$."),
           4: (f"$S_2 - S_1$ бол трапецын талбай. $4$ дүгээр мөрд $S_1 : (S_2 - S_1) = {a*a} : {c*c - a*a}$ байх ёстой.", f"$S_2 - S_1$ is the area of the trapezoid. Line $4$ should be $S_1 : (S_2 - S_1) = {a*a} : {c*c - a*a}$.")}[bad]
    note_ = {1: ("Энэ мөр үнэн. $DE \\parallel BC$ тул ӨӨ шинжээр төстэй.", "This line is true. $DE \\parallel BC$, so the triangles are similar by AA."), 2: ("Энэ мөр үнэн. $AB = AD + DB$ гэдгээс гарна.", "This line is true. It follows from $AB = AD + DB$."), 3: (("Энэ мөр өмнөх мөрөөс зөв гарсан. Алдаа түүнээс өмнө эсвэл хойно бий.", "This line follows correctly from the one before. The mistake is before it or after it.")), 4: ("Энэ мөр өмнөхөөсөө зөв гарсан. Алдаа түүнээс өмнө гарсан.", "This line follows correctly from the one before. The mistake was made earlier.")}
    fg = tri(9, 10, 9)
    fg |= {"D": on(fg["A"], fg["B"], Q(a, c)), "E": on(fg["A"], fg["C"], Q(a, c))}
    return P(f"Зурагт $DE \\parallel BC$, $AD : DB = {a} : {b}$. $S_1$ нь $ADE$, $S_2$ нь $ABC$ гурвалжны талбай. Сурагчийн бичсэн дөрвөн мөрийг хүснэгтэд үзүүлэв.{T}Алдаа анх гарсан мөрийн дугаарыг бичээрэй.",
             f"In the figure $DE \\parallel BC$ and $AD : DB = {a} : {b}$. $S_1$ is the area of triangle $ADE$ and $S_2$ is the area of triangle $ABC$. The table shows four lines written by a student.{T.replace('Мөр', 'Line').replace('Бичсэн нь', 'Working')}Write the number of the line where the first mistake was made.",
             f"${bad}$", [(f"${i}$", "wrong-line", note_[i]) for i in (4, 3, 2, 1) if i != bad], fix, ("Мөр бүрийг зөвхөн түүний өмнөх мөртэй нь тулгаж шалгаарай.", "Check each line only against the one before it."),
             [f"Eq(Rational({a},{c}), Rational({a}, {a}+{b}))", f"Ne(Rational({ {2: a, 3: a, 4: a*a}[bad] }, { {2: b, 3: c, 4: c*c}[bad] }), Rational({ {2: a, 3: a*a, 4: a*a}[bad] }, { {2: c, 3: c*c, 4: c*c - a*a}[bad] }))"],
             fig=geo_fig(fg, [seg("A", "B"), seg("A", "C"), seg("B", "C"), seg("D", "E")], show="ABCDE", height=150))


@G.kind("reverse", 2, [(2, 50, 98), (4, 27, 75), (6, 32, 72)])
def _(dl, s1, s2):
    k = sp.sqrt(Q(s2, s1))
    assert k.is_Rational
    x = Q(dl) / (k - 1)
    lin_ = Q(dl * s1, s2 - s1)
    return P(f"Төстэй хоёр олон өнцөгтийн талбай ${s1}$ см² ба ${s2}$ см². Харгалзах хоёр тал нь $x$ см ба $x + {dl}$ см. $x$-ийг олоорой.", f"Two similar polygons have areas ${s1}$ cm² and ${s2}$ cm². Two corresponding sides are $x$ cm and $x + {dl}$ cm. Find $x$.",
             n(x), [(n(lin_), "area-once", ("Талуудын харьцааг талбайн харьцаатай тэнцүүлжээ. Квадрат язгуур авах ёстой.", "The ratio of the sides was set equal to the ratio of the areas. The square root is needed.")), (n(x + dl), "halfway", ("Энэ нь том олон өнцөгтийн тал.", "That is the side of the larger polygon.")), (n(k.p), "halfway", ("Энэ нь хураангуй харьцааны нэг тоо.", "That is only a number from the reduced ratio.")), (n(Q(dl) / k), "mismatch", (f"${dl}$-ыг том тал гэж авчээ. Энэ нь талуудын зөрүү.", f"${dl}$ was taken as the larger side. It is the difference of the sides."))],
             (f"$\\left(\\frac{{x + {dl}}}{{x}}\\right)^2 = {F(s2, s1)} = {rat(k*k)}$ тул $\\frac{{x + {dl}}}{{x}} = {rat(k)}$. ${k.q}(x + {dl}) = {k.p}x$, $x = {rat(x)}$.", f"$\\left(\\frac{{x + {dl}}}{{x}}\\right)^2 = {F(s2, s1)} = {rat(k*k)}$, so $\\frac{{x + {dl}}}{{x}} = {rat(k)}$. ${k.q}(x + {dl}) = {k.p}x$, $x = {rat(x)}$."),
             ("Талбайн харьцааг хураангуйлж, квадрат язгуур аваарай.", "Reduce the ratio of the areas and take the square root."), [f"Eq((({S(x)}+{dl})/{S(x)})**2, Rational({s2},{s1}))"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Төстэй байдалд нуугдсан тэгшитгэл", "Equations hidden in similarity"),
         ("Үл мэдэгдэгчийг $x$ гээд төстэй гурвалжны пропорц бичнэ. Гарсан шийд урт байж чадах эсэхийг шалгаарай.", "Call the unknown $x$ and write the proportion of the similar triangles. Check that each solution can be a length."),
         ("Төстэй байдлаас квадрат тэгшитгэл, функц, шулууны тэгшитгэл гаргаж бодох.", "Get a quadratic equation, a function or the equation of a line from similarity and work with it."),
         ("Төстэй хосыг ол, пропорц бич, хөндлөн үржүүл, тэгшитгэлийг бод, шийдийг зураг дээр шалга.", "Find the similar pair, write the proportion, cross-multiply, solve, and test the solution in the figure."))


@H.kind("multi-step", 2, [(4, 3, 1, 6), (2, 2, 1, 4), (5, 4, 4, 10)])
def _(p, e, q, x):
    X = sp.Symbol("x")
    r = sorted(sp.solve(X * (X - q) - e * (X + p), X))
    assert r[1] == x and r[0] < 0
    B_, C0 = -(q + e), -e * p
    AB, AC = 2 * x + p, e + x - q
    T = tri(AB, AC, max(AB, AC) * .8)
    T |= {"D": on(T["A"], T["B"], Q(x, AB)), "E": on(T["A"], T["C"], Q(e, AC))}
    near((T["D"][1] - T["E"][1]), 0)
    return P(f"Зурагт $DE \\parallel BC$, $AD = x$, $DB = x + {p}$, $AE = {e}$, $EC = x - {q}$. $x$-ийг олоорой.", f"In the figure $DE \\parallel BC$, $AD = x$, $DB = x + {p}$, $AE = {e}$ and $EC = x - {q}$. Find $x$.",
             f"${x}$", [(f"${r[0]}$", "extra-root"), (f"${-r[0]}$", "arith", ("Үржигдэхүүн болгон задлахдаа тэмдгийг сольжээ. Орлуулж шалгаарай.", "The signs in the factors were changed. Substitute to check.")), (f"${x+p}$", "halfway", ("Энэ нь $DB$-ийн урт.", "That is the length of $DB$.")), (f"${2*x+p}$", "halfway", ("Энэ нь $AB$-ийн урт.", "That is the length of $AB$."))],
             (f"$\\frac{{x}}{{x + {p}}} = \\frac{{{e}}}{{x - {q}}}$. $x(x - {q}) = {e}(x + {p})$, $x^2 - {-B_}x - {-C0} = 0$, $(x - {x})(x + {-r[0]}) = 0$. Урт эерэг тул $x = {x}$.", f"$\\frac{{x}}{{x + {p}}} = \\frac{{{e}}}{{x - {q}}}$. $x(x - {q}) = {e}(x + {p})$, $x^2 - {-B_}x - {-C0} = 0$, $(x - {x})(x + {-r[0]}) = 0$. A length is positive, so $x = {x}$."),
             ("Хэсгийг хэсэгтэй нь жишиж пропорц бичээрэй.", "Write a proportion that compares piece with piece."), [f"Eq(Rational({x}, {x}+{p}), Rational({e}, {x}-{q}))"],
             fig=geo_fig(T, [seg("A", "D", "x"), seg("D", "B", f"x + {p}"), seg("A", "E", e), seg("E", "C", f"x − {q}"), seg("B", "C"), seg("D", "E")], show="ABCDE", height=185))


@H.kind("multi-step", 3, [(12, 12, 5), (6, 10, 4), (8, 12, 4)])
def _(a, b, x0):
    y0 = x0 * (b - x0) / a
    assert Q(b * b, 4 * a) <= a
    T = {"B": (0, 0), "C": (b, 0), "D": (b, a), "A": (0, a), "E": (x0, 0), "F": (b, y0)}
    near((T["A"][0] - x0) * (b - x0) + a * y0, 0)
    f = lambda t, s=a: f"$\\frac{{{t}}}{{{s}}}$"
    sq = a == b
    nm = (f"$ABCD$ квадратын тал ${a}$", f"$ABCD$ is a square with side ${a}$") if sq else (f"$ABCD$ тэгш өнцөгтийн талууд $AB = {a}$, $BC = {b}$", f"$ABCD$ is a rectangle with $AB = {a}$ and $BC = {b}$")
    return P(f"Зурагт {nm[0]}. $E$ цэг $BC$ тал дээр, $F$ цэг $CD$ тал дээр оршиж, $\\angle AEF = 90^\\circ$. $BE = x$ бол $CF$-ийн уртыг $x$-ээр илэрхийлж бичээрэй.", f"In the figure {nm[1]}. $E$ is on side $BC$, $F$ is on side $CD$ and $\\angle AEF = 90^\\circ$. If $BE = x$, write the length of $CF$ in terms of $x$.",
             f(f"x({b} - x)"), [(f(f"{a}({b} - x)", "x"), "inverted", ("Катетуудыг буруу хослуулжээ. $AB$-д $EC$, $BE$-д $CF$ харгалзана.", "The legs were paired wrongly. $AB$ corresponds to $EC$ and $BE$ to $CF$.")), (f"${b} - x$", "halfway", ("Энэ нь $EC$-ийн урт.", "That is the length of $EC$.")), (f(f"{a}x", f"{b} - x"), "inverted", ("Харьцааг урвуугаар нь авчээ. $E$ цэг $C$-д ойртоход $CF$ хэрхэн өөрчлөгдөх ёстойг шалгаарай.", "The ratio is upside down. Check what must happen to $CF$ when $E$ comes close to $C$.")), (f(f"x({b} + x)"), "arith", ("$EC$ нь зөрүү, нийлбэр биш.", "$EC$ is a difference, not a sum."))],
             (f"$\\angle BAE = 90^\\circ - \\angle AEB = \\angle CEF$ тул ӨӨ шинжээр $\\triangle ABE \\sim \\triangle ECF$. $\\frac{{CF}}{{BE}} = \\frac{{EC}}{{AB}}$, $CF = \\frac{{x({b} - x)}}{{{a}}}$.", f"$\\angle BAE = 90^\\circ - \\angle AEB = \\angle CEF$, so by AA $\\triangle ABE \\sim \\triangle ECF$. $\\frac{{CF}}{{BE}} = \\frac{{EC}}{{AB}}$, $CF = \\frac{{x({b} - x)}}{{{a}}}$."),
             ("$E$ цэг дээр гурван өнцөг нийлж $180^\\circ$ болно. Тэгш өнцөгт хоёр гурвалжны хурц өнцгийг жишээрэй.", "Three angles at $E$ add up to $180^\\circ$. Compare the acute angles of the two right triangles."),
             [f"Eq(simplify(x*({b}-x)/{a}*{a} - x*({b}-x)), 0)", f"Eq({x0}*({b}-{x0})/Integer({a})*{a} - {x0}*({b}-{x0}), 0)", f"Eq(({a}**2+{x0}**2) + (({b}-{x0})**2+({x0}*({b}-{x0})/Integer({a}))**2), {b}**2+({a}-{x0}*({b}-{x0})/Integer({a}))**2)"],
             fig=geo_fig(T, [polygon("A", "B", "C", "D"), seg("A", "E"), seg("E", "F"), seg("B", "E", "x"), ang("E", "A", "F", right=True)], show="ABCDEF", height=180))


@H.kind("reverse", 3, [(20, 32, 12), (12, 45, 20), (30, 50, 16)])
def _(bc, S0, S1):
    r = Q(S1, 2 * S0)
    t = (1 - sp.sqrt(1 - 4 * r)) / 2
    assert t.is_Rational
    x1, x2 = t * bc, (1 - t) * bc
    assert 2 * t * (1 - t) * S0 == S1
    T = tri(bc * .8, bc * .9, bc)
    T |= {"D": on(T["B"], T["C"], t), "E": on(T["B"], T["A"], t), "F": on(T["C"], T["A"], 1 - t)}
    two = f"${rat(x1)},\\ {rat(x2)}$"
    z = sp.Symbol("x")
    return P(f"Зурагт $D$ цэг $BC$ тал дээр оршино. $DE \\parallel AC$, $DF \\parallel AB$ татаж $AEDF$ параллелограмм үүсгэв. $BC = {bc}$, $ABC$ гурвалжны талбай ${S0}$, параллелограммын талбай ${S1}$. $BD$-ийн боломжит хоёр уртыг бичээрэй.",
             f"In the figure $D$ is on side $BC$. $DE \\parallel AC$ and $DF \\parallel AB$ are drawn to make the parallelogram $AEDF$. $BC = {bc}$, triangle $ABC$ has area ${S0}$ and the parallelogram has area ${S1}$. Write the two possible lengths of $BD$.",
             two, [(n(x1), "one-of-two", ("$D$ цэг $C$-д ойр ч байж болно.", "$D$ can also be nearer to $C$.")), (n(x2), "one-of-two", ("$D$ цэг $B$-д ойр ч байж болно.", "$D$ can also be nearer to $B$.")), (n(Q(bc, 2)), "guess-half", ("Дундаж цэгт параллелограммын талбай гурвалжны хагас болно. Энд түүнээс бага байна.", "At the midpoint the parallelogram has half the area of the triangle. Here it has less."))],
             (f"$\\frac{{BD}}{{BC}} = t$ гэе. $EBD$, $FDC$ гурвалжин $ABC$-тэй төстэй, талбай нь ${S0}t^2$, ${S0}(1 - t)^2$. ${S0} - {S0}t^2 - {S0}(1 - t)^2 = {S1}$, эндээс $t(1 - t) = {rat(r)}$, $t = {rat(t)}$ эсвэл $t = {rat(1-t)}$. $BD = {rat(x1)}$ эсвэл $BD = {rat(x2)}$.",
              f"Let $\\frac{{BD}}{{BC}} = t$. Triangles $EBD$ and $FDC$ are similar to $ABC$, with areas ${S0}t^2$ and ${S0}(1 - t)^2$. ${S0} - {S0}t^2 - {S0}(1 - t)^2 = {S1}$, so $t(1 - t) = {rat(r)}$, $t = {rat(t)}$ or $t = {rat(1-t)}$. $BD = {rat(x1)}$ or $BD = {rat(x2)}$."),
             ("Параллелограммын гадна үлдсэн хоёр гурвалжин $ABC$-тэй төстэй.", "The two triangles left outside the parallelogram are similar to $ABC$."),
             [f"Eq({S0} - {S0}*({S(x)}/{bc})**2 - {S0}*(1-{S(x)}/{bc})**2, {S1})" for x in (x1, x2)],
             fig=geo_fig(T, [polygon("A", "E", "D", "F", fill=True), seg("A", "B"), seg("A", "C"), seg("B", "C"), seg("D", "E"), seg("D", "F")], show="ABCDEF", height=180))


@H.kind("figure", 3, [(Q(1), Q(1, 3), 1.25), (Q(2), Q(1, 2), 1.7), (Q(1), Q(2, 5), 1.4)])
def _(a, b, m):
    k = a / b
    f = lambda c: "$y = " + ("" if c == 1 else rat(c)) + "x^2$"
    p, q = (m / float(a), m * m / float(a)), (m / float(b), m * m / float(b))
    near(dist((0, 0), q) / dist((0, 0), p), k)
    X, Y1 = (-4, 5), (-1, 8)
    assert q[0] < 5 and q[1] < 8
    A1, A2 = curve(lambda t: float(a) * t * t, X, Y1), curve(lambda t: float(b) * t * t, X, Y1)
    return P(f"Зурагт {f(a)} (улбар шар) ба {f(b)} (цэнхэр) параболыг үзүүлэв. $O$ нь координатын эх. $O$-г дайрсан шулуун улбар шар параболыг $P$, цэнхэр параболыг $T$ цэгт дахин огтолно. Шулууны налалт мэдэгдэхгүй. $\\frac{{OT}}{{OP}}$ харьцааг олоорой.",
             f"The figure shows the parabolas {f(a)} (orange) and {f(b)} (blue). $O$ is the origin. A line through $O$ meets the orange parabola again at $P$ and the blue one again at $T$. The slope of the line is not known. Find the ratio $\\frac{{OT}}{{OP}}$.",
             n(k), [(n(1 / k), "inverted", ("Харьцааг урвуугаар нь авчээ. $T$ цэг $P$-ээс хол байна.", "The ratio is upside down. $T$ is farther away than $P$.")), (n(k * k), "arith", ("Квадрат зэрэгт дэвшүүлжээ. Хоёр цэгийн $x$ координатыг шулууны налалтаар илэрхийлж шалгаарай.", "This was squared. Check it by expressing the $x$-coordinates of both points with the slope.")), (n(k - 1), "halfway", ("Энэ нь $\\frac{PT}{OP}$ харьцаа.", "That is the ratio $\\frac{PT}{OP}$."))],
             (f"Шулуун $y = mx$ бол $P$ цэгт {'$x = m$' if a == 1 else f'${lin(a, 0)} = m$, $x = {F(chr(109), rat(a))}$'}. $T$ цэгт ${rat(b)}x = m$, $x = {rat(1/b) if b != 1 else ''}m$. $O$, $P$, $T$ нэг шулуун дээр байгаа тул $\\frac{{OT}}{{OP}}$ нь $x$ координатуудын харьцаа ${rat(k)}$. Налалтаас хамаарахгүй.",
              f"Let the line be $y = mx$. At $P$ we have {'$x = m$' if a == 1 else f'${lin(a, 0)} = m$, $x = {F(chr(109), rat(a))}$'}. At $T$ we have ${rat(b)}x = m$, $x = {rat(1/b) if b != 1 else ''}m$. $O$, $P$, $T$ are on one line, so $\\frac{{OT}}{{OP}}$ is the ratio of the $x$-coordinates, ${rat(k)}$. It does not depend on the slope."),
             ("Шулууныг $y = mx$ гээд хоёр огтлолцлын $x$ координатыг олоорой.", "Call the line $y = mx$ and find the $x$-coordinates of the two points."),
             [f"Eq((3/{S(b)})/(3/{S(a)}), {S(k)})", f"Eq({S(a)}*(3/{S(a)})**2, 3*3/{S(a)})", f"Eq({S(b)}*(3/{S(b)})**2, 3*3/{S(b)})"],
             fig=plane(x=X, y=Y1, paths=A1 + A2 + [[(-1 / m, -1), (min(5, 8 / m), min(5 * m, 8))]], blue=list(range(len(A1), len(A1) + len(A2))), points=[(0, 0, "O"), (*p, "P"), (*q, "T")], ))


@H.kind("multi-step", 3, [(14, 36), (11, 25), (20, 49)])
def _(s, p):
    h = isqrt(p)
    assert h * h == p and s * s > 4 * p and isqrt(s * s - 4 * p) ** 2 != s * s - 4 * p
    return P(f"{RT[0]} $AH$ ба $HB$-ийн урт нь $x^2 - {s}x + {p} = 0$ тэгшитгэлийн хоёр шийд. $CH$-ийн уртыг олоорой.", f"{RT[1]} The lengths $AH$ and $HB$ are the two solutions of $x^2 - {s}x + {p} = 0$. Find the length of $CH$.",
             f"${h}$", [(f"${p}$", "root-forgotten", ("Энэ нь хоёр хэсгийн үржвэр буюу $CH^2$.", "That is the product of the pieces, which is $CH^2$.")), (n(Q(s, 2)), "average", ("Энэ нь хоёр хэсгийн арифметик дундаж. Өндөр нь геометр дундаж.", "That is the ordinary mean of the pieces. The altitude is their geometric mean.")), (f"${s}$", "halfway", ("Энэ нь хоёр хэсгийн нийлбэр буюу $AB$.", "That is the sum of the pieces, which is $AB$."))],
             (f"Шийдүүд $p$, $q$ бол $(x - p)(x - q) = x^2 - (p + q)x + pq$. Иймд $AH \\cdot HB = pq = {p}$. $CH^2 = {p}$, $CH = {h}$. Шийдийг тус бүрд нь олох шаардлагагүй.", f"If the solutions are $p$ and $q$, then $(x - p)(x - q) = x^2 - (p + q)x + pq$. So $AH \\cdot HB = pq = {p}$. $CH^2 = {p}$, $CH = {h}$. There is no need to find the two solutions."),
             ("Өндрийн квадрат хоёр хэсгийн юутай тэнцүү вэ? Түүнийг тэгшитгэлээс шууд харж болно.", "What is the square of the altitude in terms of the pieces? You can see it in the equation at once."),
             [f"Eq(simplify((({s}+sqrt({s*s-4*p}))/2)*(({s}-sqrt({s*s-4*p}))/2)), {h}**2)"])


@H.kind("figure", 3, [(8, 6, Q(1, 2)), (6, 4, Q(3, 2)), (4, 8, Q(3, 4))])
def _(a, b, k):
    A0 = Q(a * b, 2)
    A1 = A0 * k * k
    m = Q(-b, a)
    b1 = b * k
    assert A1.q == 1 and Q(b1 * b1) / (2 * -m) == A1
    return P(f"Зурагт үзүүлсэн шулуунтай параллель хоёр дахь шулуун татав. Хоёр дахь шулуун координатын тэнхлэгүүдтэй нийлж нэгдүгээр мөчид ${A1}$ нэгж квадрат талбайтай гурвалжин үүсгэнэ. Хоёр дахь шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"A second line is drawn parallel to the line in the figure. Together with the axes it makes a triangle of area ${A1}$ square units in the first quadrant. Write the equation of the second line in the form $y = mx + b$.",
             Y(m, b1), [(Y(m, b * k * k), "area-once", ("Тэнхлэг дээрх хэрчмийг талбайн харьцаагаар өөрчилжээ. Талбайн харьцаанаас язгуур авна.", "The intercept was changed by the ratio of the areas. Take the root of that ratio.")), (Y(m, b), "halfway", ("Энэ нь анхны шулуун.", "That is the first line.")), (Y(m, b / k), "inverted", ("Харьцааг урвуугаар нь авчээ. Шинэ гурвалжин анхныхаас том уу, жижиг үү?", "The ratio is upside down. Is the new triangle larger or smaller than the first?")), (Y(1 / m, b1), "slope", ("Налалтыг урвуулжээ. Параллель шулууны налалт ижил.", "The slope was turned over. Parallel lines have the same slope."))],
             (f"Зурагт байгаа гурвалжны талбай $\\frac{{{a} \\cdot {b}}}{{2}} = {A0}$. Гурвалжнууд төстэй, талбайн харьцаа ${F(A1, A0)} = {rat(k*k)}$ тул талуудын харьцаа ${rat(k)}$. Шинэ шулуун $y$ тэнхлэгийг ${b} \\cdot {rat(k)} = {rat(b1)}$ өндөрт огтолно. Налалт $m = {rat(m)}$ хэвээр: {Y(m, b1)}.",
              f"The triangle in the figure has area $\\frac{{{a} \\cdot {b}}}{{2}} = {A0}$. The triangles are similar and their areas have the ratio ${F(A1, A0)} = {rat(k*k)}$, so the ratio of the sides is ${rat(k)}$. The new line meets the $y$-axis at ${b} \\cdot {rat(k)} = {rat(b1)}$. The slope stays $m = {rat(m)}$: {Y(m, b1)}."),
             ("Хоёр гурвалжны талбайн харьцааг олж, түүнээс талуудын харьцааг гаргаарай.", "Find the ratio of the two areas and from it the ratio of the sides."),
             [f"Eq({S(b1)}*({S(b1)}/{S(-m)})/2, {A1})"], fig=plane(x=(-1, 9), y=(-1, 9), lines=[(m, b)]))


@H.kind("modelling", 3, [(Q(3, 2), 6, 1, Q(3, 2), 2), (Q(3, 2), 8, 2, Q(1), 4), (Q(8, 5), 10, 3, Q(6, 5), 5)])
def _(h, w, s, dr, x):
    c = h * w
    X = sp.Symbol("x")
    r = sorted(sp.solve(c * s - dr * X * (X + s), X))
    assert r[1] == x and x + s < w and c / x - c / (x + s) == dr
    v = lambda t: u(t, "м", "m")
    k0 = Q(c * s) / dr
    fig = lambda k: geo_fig({"L": (0, 0), "W": (float(w), 0), "U": (float(w), float(c / x) + .5), "p": (float(x), 0), "q": (float(x), float(h)), "S": (float(w), float(c / x)), "l1": (0, -.09 * float(w)), "l2": (float(x), -.09 * float(w)), "l3": (float(w), -.09 * float(w))},
                            [seg("L", "W"), seg("W", "U"), seg("p", "q", color="accent"), seg("L", "S", dashed=True), note("l1", ("гэрэл", "lamp")[k]), note("l2", ("хүн", "person")[k]), note("l3", ("хана", "wall")[k])], height=190)
    return P(f"Зурагт газар дээрх гэрлээс ${w}$ м зайд босоо хана байна. Тэдний хооронд ${dec(h)}$ м өндөр хүн зогсоход сүүдэр нь ханан дээр тусна. Хүн гэрлээс холдож, хана руу ${s}$ м алхахад сүүдрийн өндөр ${dec(dr)}$ м-ээр багасав. Анх хүн гэрлээс хэдэн метр зайд зогсож байсан бэ?",
             f"In the figure a vertical wall is ${w}$ m from a lamp on the ground. A person ${dec(h)}$ m tall stands between them, and the shadow falls on the wall. The person walks ${s}$ m away from the lamp, towards the wall, and the height of the shadow drops by ${dec(dr)}$ m. How many metres from the lamp was the person at first?",
             v(x), [(v(x + s), "halfway", ("Энэ нь алхсаны дараах зай.", "That is the distance after the walk.")), (v(w - x), "halfway", ("Энэ нь анхны байрлалаас хана хүртэлх зай.", "That is the distance from the first place to the wall.")), (v(c / x), "halfway", ("Энэ нь сүүдрийн анхны өндөр.", "That is the first height of the shadow.")), (v(c / dr), "arith", ("Сүүдрийн бууралтыг сүүдрийн өндөр гэж авчээ.", "The drop of the shadow was taken for its height."))],
             (f"Гэрлээс $x$ м зайд сүүдрийн өндөр $\\frac{{{dec(h)} \\cdot {w}}}{{x}} = \\frac{{{dec(c)}}}{{x}}$. $\\frac{{{dec(c)}}}{{x}} - \\frac{{{dec(c)}}}{{x + {s}}} = {dec(dr)}$, эндээс $x(x + {s}) = {rat(k0)}$. Эерэг шийд нь $x = {x}$. Шалгавал ${dec(c/x)} - {dec(c/(x+s))} = {dec(dr)}$.",
              f"At $x$ m from the lamp the shadow is $\\frac{{{dec(h)} \\cdot {w}}}{{x}} = \\frac{{{dec(c)}}}{{x}}$ m high. $\\frac{{{dec(c)}}}{{x}} - \\frac{{{dec(c)}}}{{x + {s}}} = {dec(dr)}$, so $x(x + {s}) = {rat(k0)}$. The positive solution is $x = {x}$. Check: ${dec(c/x)} - {dec(c/(x+s))} = {dec(dr)}$."),
             ("Гэрлээс $x$ м зайд зогсоход сүүдэр хэдэн метр өндөр болохыг төстэй гурвалжнаар илэрхийлээрэй.", "Use similar triangles to express the height of the shadow when the person is $x$ m from the lamp."),
             [f"Eq({S(c)}/{x} - {S(c)}/({x}+{s}), {S(dr)})"], fig=(fig(0), fig(1)))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Төстэй хосыг өөрөө олж, нэг харьцаагаар бүхнийг илэрхийлээрэй.", "Find the similar pair yourself and express everything with one ratio."),
          ("Төстэй байдлыг квадрат тэгшитгэл, язгуур, координаттай хослуулж шинэ бодлого бодох.", "Join similarity with quadratic equations, roots and coordinates to solve a new problem."),
          ("Уртын харьцааг $k$ гээд талбайд $k^2$-ийг ашигла. Томьёогоор гарсан хоёр шийдийг хоёуланг нь шалга.", "Call the ratio of lengths $k$ and use $k^2$ for areas. Test both solutions that a formula gives."))


@X_.kind("multi-step", 4, [(2, 1, 5), (1, 2, 6), (3, 1, 7)])
def _(a, b, A0):
    N = Q(A0, b)
    r = N * N - 2 * N * a
    assert N.q == 1 and r.q == 1 and isqrt(int(r)) ** 2 != r
    for t in (N - sp.sqrt(r), N + sp.sqrt(r)):
        assert t > a
        # a second way: the line through P and (t, 0) meets the y-axis at b*t/(t - a)
        assert sp.simplify(t * (b * t / (t - a)) / 2 - A0) == 0
    c = lambda t: "" if t == 1 else str(t)
    return P(f"$P{pt(a, b)}$ цэгийг дайрсан шулуун $x$ тэнхлэгийг $A(t,\\ 0)$ цэгт, $y$ тэнхлэгийн эерэг хэсгийг $B$ цэгт огтолно. $t > {a}$, $O$ нь координатын эх. $OAB$ гурвалжны талбай ${A0}$ нэгж квадрат. $t$-ийн боломжит бүх яг утгыг бичээрэй.",
             f"A line through $P{pt(a, b)}$ meets the $x$-axis at $A(t,\\ 0)$ and the positive part of the $y$-axis at $B$. Here $t > {a}$ and $O$ is the origin. The area of triangle $OAB$ is ${A0}$ square units. Write all the possible exact values of $t$.",
             f"${N} - \\sqrt{{{r}}}$, ${N} + \\sqrt{{{r}}}$",
             [(f"${N} + \\sqrt{{{r}}}$", "one-of-two", (f"Нэг шийдийг орхижээ. ${N} - \\sqrt{{{r}}}$ бас {W(a, 'abl')} их үү?", f"One solution is missing. Is ${N} - \\sqrt{{{r}}}$ greater than ${a}$ as well?")),
              (f"${N} - \\sqrt{{{r}}}$", "one-of-two", ("Нэг шийдийг орхижээ. Томьёоны хоёр тэмдгийг хоёуланг нь шалгаарай.", "One solution is missing. Test both signs in the formula.")),
              (f"${2*N} - 2\\sqrt{{{r}}}$, ${2*N} + 2\\sqrt{{{r}}}$", "arith", ("Томьёоны хуваарь $2$-ыг орхижээ.", "The denominator $2$ of the formula was left out."))],
             (f"$P$-ээс $x$ тэнхлэгт перпендикуляр буулгахад ${b}$ ба $t - {a}$ катеттай гурвалжин гарна. Энэ нь $OAB$-тэй төстэй: $\\frac{{OB}}{{{b}}} = \\frac{{t}}{{t - {a}}}$. Талбай $\\frac{{1}}{{2}} \\cdot t \\cdot \\frac{{{c(b)}t}}{{t - {a}}} = {A0}$, эндээс $t^2 - {2*N}t + {2*N*a} = 0$, $t = {N} \\pm \\sqrt{{{r}}}$. Хоёулаа {W(a, 'abl')} их тул тохирно.",
              f"The perpendicular from $P$ to the $x$-axis makes a triangle with legs ${b}$ and $t - {a}$. It is similar to $OAB$: $\\frac{{OB}}{{{b}}} = \\frac{{t}}{{t - {a}}}$. The area is $\\frac{{1}}{{2}} \\cdot t \\cdot \\frac{{{c(b)}t}}{{t - {a}}} = {A0}$, so $t^2 - {2*N}t + {2*N*a} = 0$ and $t = {N} \\pm \\sqrt{{{r}}}$. Both are greater than ${a}$, so both fit."),
             ("$P$-ээс $x$ тэнхлэгт перпендикуляр буулгаад төстэй гурвалжин олоорой. $OB$-г $t$-ээр илэрхийлээрэй.", "Drop a perpendicular from $P$ to the $x$-axis and find similar triangles. Express $OB$ with $t$."),
             [f"Eq(expand(({N}{z}sqrt({r}))**2 - {2*N}*({N}{z}sqrt({r})) + {2*N*a}), 0)" for z in "+-"])


@X_.kind("figure", 4, [((-2, 3), 2, (4, 0), 4), ((4, 3), 2, (-4, -1), 6), ((3, -2), 2, (0, 4), 4)])
def _(c1, s1, c2, s2):
    k = Q(s2, s1)
    # P + t(c1 - P) = c2 for t = k and t = -k
    cen = lambda t: tuple((Q(b) - t * a) / (1 - t) for a, b in zip(c1, c2))
    p, q = cen(k), cen(-k)
    box = lambda c, s: [(Q(c[0]) - Q(s, 2), Q(c[1]) - Q(s, 2)), (Q(c[0]) + Q(s, 2), Q(c[1]) - Q(s, 2)), (Q(c[0]) + Q(s, 2), Q(c[1]) + Q(s, 2)), (Q(c[0]) - Q(s, 2), Q(c[1]) + Q(s, 2))]
    for C_, t in ((p, k), (q, -k)):
        assert {tuple(C_[i] + t * (v[i] - C_[i]) for i in (0, 1)) for v in box(c1, s1)} == set(box(c2, s2))
        assert all(v.q == 1 and abs(v) <= 8 for v in C_)
    two = lambda a, b: f"${pt(*a)}$, ${pt(*b)}$"
    midp = tuple((Q(a) + b) / 2 for a, b in zip(c1, c2))
    return P("Зурагт цэнхэр ба улбар шар хоёр квадрат байна. Жижиг улбар шар квадратыг том цэнхэр квадратад буулгадаг хоёр гомотет бий. Хоёулангийнх нь төвийн координатыг бичээрэй.",
             "The figure shows a blue square and an orange square. There are two dilations that take the small orange square to the large blue one. Write the coordinates of the centres of both.",
             two(p, q), [(f"${pt(*p)}$", "one-of-two", ("Нэг төвийг орхижээ. Коэффициент сөрөг ч байж болно.", "One centre is missing. The scale factor can also be negative.")), (f"${pt(*q)}$", "one-of-two", ("Нэг төвийг орхижээ. Коэффициент эерэг тохиолдлыг бас үзээрэй.", "One centre is missing. Look at a positive scale factor too.")), (two(c1, c2), "arith", ("Эдгээр нь квадратуудын төв. Гомотетын төв нь өөр цэг.", "Those are the centres of the squares. The centre of a dilation is another point.")), (f"${pt(*midp)}$", "arith", ("Дундаж цэг нь зөвхөн тэнцүү квадратад тохирно.", "The midpoint works only for equal squares."))],
             (f"Квадратуудын тал ${s1}$ ба ${s2}$ тул $k = {k}$ эсвэл $k = -{k}$. Харгалзах оройнуудыг холбосон шулуунууд гомотетын төвд огтлолцоно. $k = {k}$ үед ижил байрлалтай оройнуудыг холбоход ${pt(*p)}$, $k = -{k}$ үед эсрэг байрлалтай оройнуудыг холбоход ${pt(*q)}$ гарна.",
              f"The sides of the squares are ${s1}$ and ${s2}$, so $k = {k}$ or $k = -{k}$. The lines through corresponding vertices meet at the centre. For $k = {k}$ join vertices in the same position: they meet at ${pt(*p)}$. For $k = -{k}$ join vertices in opposite positions: they meet at ${pt(*q)}$."),
             ("Жижиг квадратын зүүн доод орой том квадратын аль оройд буух боломжтой вэ? Хоёр тохиолдол бий.", "To what vertex of the large square can the lower left vertex of the small one go? There are two cases."),
             [f"Eq({S(C_[i])} + ({S(t)})*({c1[i]} - ({S(C_[i])})), {c2[i]})" for C_, t in ((p, k), (q, -k)) for i in (0, 1)],
             fig=plane(x=(-8, 8), y=(-8, 8), paths=[close(box(c1, s1)), close(box(c2, s2))], blue=[1]))


@X_.kind("figure", 4, [(4, 9), (5, 20), (8, 18)])
def _(a, c):
    b = isqrt(a * c)
    assert b * b == a * c and Q(b - a, a) == Q(c - b, b)
    pts, objs, x = {}, [], 0
    for i, s in enumerate((a, b, c)):
        pts |= {f"p{i}": (x, 0), f"q{i}": (x + s, 0), f"r{i}": (x + s, s), f"s{i}": (x, s), f"m{i}": (x + s / 2, s / 2)}
        objs += [polygon(f"p{i}", f"q{i}", f"r{i}", f"s{i}"), note(f"m{i}", (a, "?", c)[i])]
        x += s
    g = (b - a) / a
    pts |= {"z": (-a * .5, a - g * a * .5), "w": (a + b + c * .3, c + g * c * .3)}
    near(pts["s2"][1], a + g * (a + b))
    objs.append(seg("z", "w", dashed=True))
    return P(f"Зурагт гурван квадрат нэг шулуун дээр хоорондоо шүргэлцэн зогсож, зүүн дээд оройнууд нь тасархай шулуун дээр оршино. Захын хоёр квадратын тал ${a}$ см ба ${c}$ см. Дунд квадратын тал хэдэн см вэ?",
             f"In the figure three squares stand side by side on one line, touching each other, and their upper left vertices lie on the dashed line. The outer squares have sides ${a}$ cm and ${c}$ cm. How many cm is the side of the middle square?",
             f"${b}$", [(d(Q(a + c, 2)), "average", ("Арифметик дундаж авчээ. Гишгүүрийн өргөн нь адил биш, квадратын талтай тэнцүү.", "This is the ordinary mean. The steps are not equally wide: each is as wide as its square.")), (f"${a*c}$", "root-forgotten", ("Энэ нь дунд квадратын талын квадрат. Язгуур авна.", "That is the square of the side. Take the root.")), (f"${c-a}$", "arith", ("Захын талуудыг хасжээ. Тасархай шулуун доорх хоёр гурвалжныг жишээрэй.", "The outer sides were subtracted. Compare the two triangles under the dashed line."))],
             (f"Дунд квадратын тал $x$ см гэе. Тасархай шулуун доорх хоёр тэгш өнцөгт гурвалжны хэвтээ катет ${a}$ ба $x$, босоо катет $x - {a}$ ба ${c} - x$. Төстэй тул $\\frac{{x - {a}}}{{{a}}} = \\frac{{{c} - x}}{{x}}$. $x^2 = {a} \\cdot {c} = {a*c}$, $x = {b}$.",
              f"Let the side of the middle square be $x$ cm. The two right triangles under the dashed line have horizontal legs ${a}$ and $x$ and vertical legs $x - {a}$ and ${c} - x$. They are similar, so $\\frac{{x - {a}}}{{{a}}} = \\frac{{{c} - x}}{{x}}$. $x^2 = {a} \\cdot {c} = {a*c}$, $x = {b}$."),
             ("Зэргэлдээ хоёр квадратын дээд оройг холбосон хэрчмийг гипотенуз болгож тэгш өнцөгт гурвалжин зураарай.", "Draw right triangles whose hypotenuses join the upper left vertices of neighbouring squares."),
             [f"Eq(Rational({b}-{a}, {a}), Rational({c}-{b}, {b}))"], fig=geo_fig(pts, objs, height=180))


@X_.kind("multi-step", 5, [("S", 10), ("BC", 4), ("P", 20)])
def _(g, v):
    r2 = sp.sqrt(2)
    if g == "S":
        ans = v * (r2 - 1)
        st = (f"$AB + AC = {v}$ см. $BC$ хэдэн см вэ?", f"$AB + AC = {v}$ cm. How many cm is $BC$?")
        a, w = f"${v}\\sqrt{{2}} - {v}$", [(f"${v//2}\\sqrt{{2}}$", "halfway", ("Энэ нь $AD + AE$ буюу периметрийн хагас.", "That is $AD + AE$, half of the perimeter.")), (f"${v}\\sqrt{{2}}$", "halfway", ("Энэ нь $ABC$ гурвалжны периметр.", "That is the perimeter of triangle $ABC$.")), (f"${v//2}$", "area-once", ("$AD$-г $AB$-ийн хагас гэж үзжээ. Талбай хагасрахад тал $\\sqrt{2}$ дахин багасна.", "$AD$ was taken as half of $AB$. When the area is halved, the side gets $\\sqrt{2}$ times shorter."))]
        s, b = sp.Integer(v), ans
        end = f"$BC = {v}\\sqrt{{2}} - {v}$"
    elif g == "BC":
        s, b = sp.expand(sp.radsimp(v / (r2 - 1))), sp.Integer(v)
        st = (f"$BC = {v}$ см. $AB + AC$ нийлбэр хэдэн см вэ?", f"$BC = {v}$ cm. How many cm is the sum $AB + AC$?")
        a, w = f"${v}\\sqrt{{2}} + {v}$", [(f"${v}\\sqrt{{2}} - {v}$", "arith", ("Хуваарийг язгуураас чөлөөлөхдөө тэмдгийг сольсон. Энэ нийлбэр $BC$-ээс бага гарч байна.", "A sign was changed when the denominator was rationalised. This sum is smaller than $BC$.")), (f"${v}\\sqrt{{2}}$", "arith", ("$BC$-г $\\sqrt{2}$-оор үржүүлжээ. Периметрийн нөхцөлийг ашиглаарай.", "$BC$ was multiplied by $\\sqrt{2}$. Use the condition on the perimeter.")), (f"${2*v}$", "area-once", ("$AD$-г $AB$-ийн хагас гэж үзжээ. Талбай хагасрахад тал $\\sqrt{2}$ дахин багасна.", "$AD$ was taken as half of $AB$. When the area is halved, the side gets $\\sqrt{2}$ times shorter."))]
        end = f"$AB + AC = {F(v, 'sqrt').replace('{sqrt}', chr(123) + chr(92) + 'sqrt{2} - 1' + chr(125))} = {v}\\sqrt{{2}} + {v}$"
    else:
        s, b = v / r2, v - v / r2
        st = (f"$ABC$ гурвалжны периметр ${v}$ см. $BC$ хэдэн см вэ?", f"The perimeter of triangle $ABC$ is ${v}$ cm. How many cm is $BC$?")
        a, w = f"${v} - {v//2}\\sqrt{{2}}$", [(f"${v//2}\\sqrt{{2}}$", "halfway", ("Энэ нь $AB + AC$.", "That is $AB + AC$.")), (f"${v//2}$", "halfway", ("Энэ нь $AD + AE$ буюу периметрийн хагас.", "That is $AD + AE$, half of the perimeter.")), (f"${v}\\sqrt{{2}} - {v}$", "arith", ("Периметрийг $AB + AC$ гэж авчээ.", "The perimeter was taken for $AB + AC$."))]
        end = f"$AB + AC = \\frac{{{v}}}{{\\sqrt{{2}}}} = {v//2}\\sqrt{{2}}$, $BC = {v} - {v//2}\\sqrt{{2}}$"
    near(s / r2, (s + b) / 2)
    f_ = float(s)
    T = tri(f_ * .52, f_ * .48, float(b))
    T |= {"D": on(T["A"], T["B"], 1 / sqrt(2)), "E": on(T["A"], T["C"], 1 / sqrt(2))}
    return P(f"Зурагт $DE \\parallel BC$. $DE$ шулуун $ABC$ гурвалжны талбайг ч, периметрийг ч хоёр тэнцүү хэсэгт хуваана: $AD + AE = DB + BC + CE$. {st[0]} Яг утгыг язгуураар бичээрэй.",
             f"In the figure $DE \\parallel BC$. The line $DE$ divides both the area and the perimeter of triangle $ABC$ into two equal parts: $AD + AE = DB + BC + CE$. {st[1]} Write the exact value with a square root.",
             a, w, (f"Талбайн харьцаа $\\frac{{1}}{{2}}$ тул $\\frac{{AD}}{{AB}} = \\frac{{AE}}{{AC}} = \\frac{{1}}{{\\sqrt{{2}}}}$. $AB + AC = s$ бол $AD + AE = \\frac{{s}}{{\\sqrt{{2}}}}$. Энэ нь периметрийн хагас: $\\frac{{s}}{{\\sqrt{{2}}}} = \\frac{{s + BC}}{{2}}$. Эндээс $s\\sqrt{{2}} = s + BC$. Иймд {end}.",
                    f"The ratio of the areas is $\\frac{{1}}{{2}}$, so $\\frac{{AD}}{{AB}} = \\frac{{AE}}{{AC}} = \\frac{{1}}{{\\sqrt{{2}}}}$. If $AB + AC = s$, then $AD + AE = \\frac{{s}}{{\\sqrt{{2}}}}$. This is half of the perimeter: $\\frac{{s}}{{\\sqrt{{2}}}} = \\frac{{s + BC}}{{2}}$, so $s\\sqrt{{2}} = s + BC$. So {end}."),
             ("Талбайгаас $\\frac{AD}{AB}$ харьцааг олоод, $AD + AE$-г $AB + AC$-ээр илэрхийлээрэй.", "Find the ratio $\\frac{AD}{AB}$ from the areas, then express $AD + AE$ with $AB + AC$."),
             [f"Eq(simplify(({s})/sqrt(2) - (({s})+({b}))/2), 0)"], fig=geo_fig(T, [seg("A", "B"), seg("A", "C"), seg("B", "C"), seg("D", "E")], show="ABCDE", height=160))


PARTS = [A, B, C, D, E, FF, G, H, X_]
