# -*- coding: utf-8 -*-
"""Solid geometry · Spheres.

Skill: turn a sphere problem into a flat one: find the right triangle made by
the centre, the section and the radius, use S = 4 pi R^2 and V = 4/3 pi R^3
both ways, and place a ball in or around another solid by asking what it
touches.
What goes wrong: r^2 = R^2 + d^2, a depth taken for the distance from the
centre, the flat face of a hemisphere forgotten, volumes scaled like lengths,
the face diagonal or the edge used where the space diagonal is the diameter,
the second position of a parallel section missed.
Can do it: draw the section through the centre that shows the whole solid,
and find from it the ball in a cone, a pyramid, a frustum or a corner.

Every drawing is made from its own lengths; most are the section through the
centre. Used from earlier units: Pythagoras, 30-45-60 triangles, similar
triangles, incircles, prisms, pyramids, cylinders, cones and frustums.
"""
from math import cos, isclose, radians, sin, sqrt, tan

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, ang, arc, circle, dec, geo_fig, note, poly3_fig, polygon, prism3, pyramid3, rat, seg

UNIT, PREFIX = "spheres", "sol-sp"
TITLE = ("Бөмбөрцөг", "Spheres")
BLURB = ("Бөмбөрцгийн огтлол, шүргэгч хавтгай, гадаргуугийн талбай ба эзэлхүүн, куб, призм, цилиндр, конус, пирамидад багтсан ба тэдгээрийг багтаасан бөмбөрцөг, шүргэлцсэн бөмбөгүүд.",
         "Sections and tangent planes of a sphere, its surface area and volume, balls in and around cubes, prisms, cylinders, cones and pyramids, and balls that touch one another.")
MASTERY = {
    "skill": ("Бөмбөрцгийн бодлогыг төвийг дайрсан огтлол руу шилжүүлж, радиус, төвөөс хавтгай хүртэлх зай, огтлолын радиусын холбоогоор бодно.",
              "Turn a sphere problem into its section through the centre, and solve it with the radius, the distance from the centre and the radius of the section."),
    "mistakes": [
        ("Огтлолын радиусыг $r^2 = R^2 + d^2$ гэж олох.", "Finding the radius of a section from $r^2 = R^2 + d^2$."),
        ("Гадаргуугаас хэмжсэн гүнийг төвөөс хэмжсэн зай гэж авах.", "Taking a depth measured from the surface for the distance from the centre."),
        ("Хагас бөмбөрцгийн хавтгай дугуйг мартах.", "Forgetting the flat disc of a hemisphere."),
        ("Радиус өөрчлөгдөхөд эзэлхүүнийг мөн тэр хэмжээгээр өөрчлөгдөнө гэж бодох.", "Thinking the volume changes by the same factor as the radius."),
        ("Багтаасан бөмбөрцөгт огторгуйн диагоналийн оронд ирмэг эсвэл талсын диагоналийг авах.", "Using an edge or a face diagonal in place of the space diagonal for a circumscribed sphere."),
    ],
    "canDo": ("Хавтгай огтлолыг өөрөө сонгож зураад конус, пирамид, кубын булан дахь бөмбөгийн радиусыг олж, усны түвшин, хайлуулах, будах бодлогыг загварчилна.",
              "Pick and draw the right plane section, find the radius of a ball in a cone, a pyramid or the corner of a cube, and model problems about water levels, melting and painting."),
}
WHY.update({
    "student": ("Энэ нь алдаатай бодолтын хариу.", "That is the result of the faulty solution."),
    "added": ("Квадратуудыг хасахын оронд нэмжээ. Бөмбөрцгийн радиус нь тэгш өнцөгт гурвалжны гипотенуз.", "The squares were added instead of subtracted. The radius of the sphere is the hypotenuse of the right triangle."),
    "wrong-word": ("Хэд хэдэн өөр байрлал зурж шалгаарай.", "Draw several different positions and test it."),
    "no-root": ("Квадрат язгуур аваагүй байна.", "The square root was not taken."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
PI = ("Хариуг $\\pi$-ээр илэрхийлээрэй.", "Give the answer in terms of $\\pi$.")
ROOT = ("Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", "Give the answer in simplest radical form.")
CAP = ("$R$ радиустай бөмбөрцгөөс хавтгайгаар таслагдсан $h$ өндөртэй сегментийн эзэлхүүн $V = \\pi h^2\\left(R - \\frac{h}{3}\\right)$.", "A cap of height $h$ cut off a sphere of radius $R$ by a plane has volume $V = \\pi h^2\\left(R - \\frac{h}{3}\\right)$.")


# --- numbers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pi_(v):
    """32/3 -> \\frac{32\\pi}{3}, without the dollars."""
    v = Q(v)
    top = "\\pi" if v.p == 1 else f"{v.p}\\pi"
    return top if v.q == 1 else F(top, v.q)


def p_(v):
    return f"${pi_(v)}$"


UNITS = {"cm": "см", "m": "м", "cm²": "см²", "m²": "м²", "cm³": "см³", "L": "л"}


def un(v, u):
    """A key with its unit in both languages."""
    return (f"{v} {UNITS[u]}", f"{v} {u}")


def sr(k, m):
    """k times the square root of m, simplified, without the dollars."""
    k, m = Q(k), Q(m)
    k, m = k / m.q, m.p * m.q
    for i in range(60, 1, -1):
        while m % (i * i) == 0:
            k, m = k * i, m // (i * i)
    if m == 1:
        return rat(k)
    top = f"\\sqrt{{{m}}}" if k.p == 1 else f"{k.p}\\sqrt{{{m}}}"
    return top if k.q == 1 else F(top, k.q)


def s_(k, m):
    return f"${sr(k, m)}$"


def same(a, b):
    assert isclose(float(a), float(b), abs_tol=1e-6), (float(a), float(b))


def isq(x):
    r = sp.sqrt(x)
    assert r.is_rational, x
    return Q(r)


# --- drawings ---------------------------------------------------------------
def fig(pts, objs, labs=(), show="", h=180, size=40):
    """A flat drawing scaled to one size. labs: (a, b, text, side[, t]): the text beside a-b, on its left (1) or right (-1)."""
    pts = {k: (float(x), float(y)) for k, (x, y) in pts.items()}
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    for o in objs:
        if o["kind"] in ("circle", "arc"):
            a, b = (0, 360) if o["kind"] == "circle" else (o["start"], o["end"])
            for i in range(61):
                t = radians(a + (b - a) * i / 60)
                xs.append(pts[o["at"]][0] + o["r"] * cos(t))
                ys.append(pts[o["at"]][1] + o.get("ry", o["r"]) * sin(t))
    w, t = max(xs) - min(xs), max(ys) - min(ys)
    k = size / max(w, t)
    px = 1 / min(320 / (w * k + 2.4), h / (t * k + 2.4))
    pts = {q: (x * k, y * k) for q, (x, y) in pts.items()}
    objs = [{**o, **{r: o[r] * k for r in ("r", "ry") if r in o}} for o in objs]
    for i, (a, b, text, side, *at) in enumerate(labs):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        t = at[0] if at else 0.5
        d = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        nx, ny = -(y2 - y1) / d * side, (x2 - x1) / d * side
        off = (7 + abs(nx) * (3.4 * len(str(text)) + 1) + abs(ny) * 5) * px
        pts[f"l{i}_"] = (x1 + (x2 - x1) * t + nx * off, y1 + (y2 - y1) * t + ny * off)
        objs.append(note(f"l{i}_", str(text)))
    return geo_fig(pts, objs, show=show, height=h)


TILT = (0.38, 0.925)  # a level circle seen from a little above: its flattening, and how heights shorten


def ring(at, r, **kw):
    return [arc(at, r, 180, 360, ry=TILT[0] * r, **kw), arc(at, r, 0, 180, ry=TILT[0] * r, dashed=True, **kw)]


def up(R, z, phi=0, r=0):
    """The point at height z over the centre, r away from the axis in direction phi, on the page."""
    assert r * r + z * z <= R * R + 1e-6
    return (r * cos(radians(phi)), z * TILT[1] + r * TILT[0] * sin(radians(phi)))


def rect(a, b, c, d, **kw):
    return [seg(a, b, **kw), seg(b, c, **kw), seg(c, d, **kw), seg(d, a, **kw)]


def big3(pts, faces, labels, k, **kw):
    """poly3_fig with every length times k, so small solids are not drowned in the margin."""
    return poly3_fig({i: tuple(float(v) * k for v in p) for i, p in pts.items()}, faces, labels=labels, **kw)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Бөмбөрцөг ба хавтгай", "A sphere and a plane"),
         ("Төвөөс хавтгай хүртэлх зайг эхэлж олоорой.", "Find the distance from the centre to the plane first."),
         ("Бөмбөрцөг, цэг, хавтгай хоорондын зайг олж, огтлолын хэмжээг тодорхойлох.", "Find distances between a sphere, a point and a plane, and the size of a section."),
         ("Радиус $R$, төвөөс хавтгай хүртэлх зай $d$, огтлолын радиус $r$ бол $r^2 = R^2 - d^2$. Шүргэгч хавтгайд $d = R$ бөгөөд шүргэлтийн цэгт татсан радиус хавтгайд перпендикуляр.",
          "With radius $R$, distance $d$ from the centre to the plane and radius $r$ of the section, $r^2 = R^2 - d^2$. For a tangent plane $d = R$, and the radius to the point of contact is perpendicular to the plane."))


@A.kind("compare", 1, [(12, [5, 6, 7, 9, 11]), (16, [1, 4, 7, 8, 15]), (20, [2, 6, 10, 12, 16, 21])])
def _(D, ds):
    R = Q(D, 2)
    k = sum(2 * d < D for d in ds)
    li = ", ".join(f"${d}$" for d in ds)
    yes = ", ".join(f"${d}$" for d in ds if 2 * d < D)
    return P(f"Бөмбөрцгийн диаметр ${D}$. Төвөөс нь {li} зайд тус бүр нэг хавтгай байрлана. Эдгээрээс хэд нь бөмбөрцгийг тойргоор огтлох вэ?", f"The diameter of a sphere is ${D}$. Planes lie at distances {li} from its centre, one at each distance. How many of them cut the sphere in a circle?",
             n(k), [(n(sum(2 * d <= D for d in ds)), "tangent-counted", (f"${rat(R)}$ зайд байгаа хавтгай зөвхөн нэг цэгт хүрнэ. Тэр нь шүргэгч хавтгай.", f"The plane at distance ${rat(R)}$ meets the sphere in one point only. It is a tangent plane.")),
                    (n(sum(d < D for d in ds)), "diameter", ("Зайг радиустай биш, диаметртэй жишжээ.", "The distances were compared with the diameter, not the radius.")),
                    (n(sum(2 * d >= D for d in ds)), "other-part", ("Энэ нь тойргоор огтлохгүй хавтгайн тоо.", "That is the number of planes that do not cut a circle."))],
             (f"$R = {D} : 2 = {rat(R)}$. Төвөөс хавтгай хүртэлх зай $d$ бол тойргоор огтлох нөхцөл нь $d < R$. Үүнийг хангах зай: {yes}.", f"$R = {D} : 2 = {rat(R)}$. A plane at distance $d$ from the centre cuts a circle when $d < R$. The distances that satisfy this: {yes}."),
             ("Зай бүрийг радиустай жишээрэй. Тэнцүү байвал юу болох вэ?", "Compare each distance with the radius. What happens when they are equal?"),
             ["Eq(" + "+".join(f"Max(sign(Rational({D},2)-{d}), 0)" for d in ds) + f", {k})"])


@A.kind("figure", 1, [(4, 18, 1), (3, 13, 0), (2, 12, 1)])
def _(p, q, out):
    R, d = (Q(q - p, 2), Q(p + q, 2)) if out else (Q(p + q, 2), Q(q - p, 2))
    assert (d > R) == bool(out)
    pts = {"O": (0, 0), "P": (-d, 0), "N": (-R, 0), "M": (R, 0)}
    if out:
        why = (f"Хоёр зайн ялгавар нь диаметр: ${q} - {p} = {q-p}$, $R = {rat(R)}$. $OP = {p} + {rat(R)} = {rat(d)}$.", f"The difference of the two distances is the diameter: ${q} - {p} = {q-p}$, so $R = {rat(R)}$. $OP = {p} + {rat(R)} = {rat(d)}$.")
    else:
        why = (f"Хоёр зайн нийлбэр нь диаметр: ${p} + {q} = {p+q}$, $R = {rat(R)}$. $OP = {rat(R)} - {p} = {rat(d)}$.", f"The sum of the two distances is the diameter: ${p} + {q} = {p+q}$, so $R = {rat(R)}$. $OP = {rat(R)} - {p} = {rat(d)}$.")
    return P(f"$P$ цэг $O$ төвтэй бөмбөрцгийн {'гадна' if out else 'дотор'} оршино. $P$ цэгээс бөмбөрцгийн гадаргуу хүртэлх хамгийн богино зай ${p}$, хамгийн урт зай ${q}$. $OP$ хэрчмийн уртыг олоорой.", f"The point $P$ is {'outside' if out else 'inside'} a sphere with centre $O$. The shortest distance from $P$ to the surface of the sphere is ${p}$ and the longest is ${q}$. Find the length of $OP$.",
             n(d), [(n(R), "halfway", ("Энэ нь бөмбөрцгийн радиус.", "That is the radius of the sphere.")), (n(q - p if out else p + q), "diameter", ("Энэ нь бөмбөрцгийн диаметр.", "That is the diameter of the sphere.")), (n(p + q if out else q - p), "not-halved", ("Хоёрт хуваагаагүй байна.", "It was not divided by two."))],
             why, ("Хамгийн ойр ба хамгийн хол цэг $PO$ шулуун дээр оршино.", "The nearest and the farthest points lie on the line $PO$."),
             [f"Eq({S(R)}+{S(d)}, {q})", f"Eq(Abs({S(R)}-{S(d)}), {p})"],
             fig=fig(pts, [circle("O", R), seg("P" if out else "N", "M", dashed=True)], show="OP", h=150))


@A.kind("figure", 1, [(8, 15, 17), (5, 12, 13), (9, 12, 15)])
def _(R, t, e):
    same(R * R + t * t, e * e)
    pts = {"O": (0, 0), "A": (0, -R), "B": (t, -R), "L": (-0.6 * R, -R)}
    return P(f"Хавтгай $O$ төвтэй, ${R}$ радиустай бөмбөрцгийг $A$ цэгт шүргэнэ. $B$ нь шүргэгч хавтгайн цэг бөгөөд $AB = {t}$. Зурагт $OAB$ хавтгайгаар огтолсон огтлолыг үзүүлэв. $B$ цэгээс бөмбөрцөг хүртэлх хамгийн богино зайг олоорой.", f"A plane touches a sphere with centre $O$ and radius ${R}$ at the point $A$. $B$ is a point of the tangent plane and $AB = {t}$. The figure shows the section by the plane $OAB$. Find the shortest distance from $B$ to the sphere.",
             n(e - R), [(n(e), "halfway", ("Энэ нь төв хүртэлх $OB$ зай. Радиусыг хасаарай.", "That is the distance $OB$ to the centre. Take away the radius.")), (n(e + R), "farthest", ("Энэ нь хамгийн хол цэг хүртэлх зай.", "That is the distance to the farthest point.")), (n(t - R), "no-triangle", ("$AB$ хэрчмийн уртаас радиусыг шууд хасжээ. Богино зай $BO$ шулууны дагуу хэмжигдэнэ.", "The radius was taken straight from $AB$. The shortest distance is measured along $BO$."))],
             (f"$OA$ радиус шүргэгч хавтгайд перпендикуляр тул $OB = \\sqrt{{{R}^2 + {t}^2}} = {e}$. Хамгийн ойр цэг $OB$ хэрчим дээр байна: ${e} - {R} = {e-R}$.", f"The radius $OA$ is perpendicular to the tangent plane, so $OB = \\sqrt{{{R}^2 + {t}^2}} = {e}$. The nearest point lies on the segment $OB$: ${e} - {R} = {e-R}$."),
             ("$OA$ радиус ба шүргэгч хавтгайн хоорондох өнцөг хэд вэ?", "What is the angle between the radius $OA$ and the tangent plane?"), [f"Eq(sqrt({R}**2+{t}**2)-{R}, {e-R})"],
             fig=fig(pts, [circle("O", R), seg("L", "B"), seg("O", "A"), seg("O", "B", dashed=True)], [("O", "A", R, -1), ("A", "B", t, -1)], show="OAB", h=180))


@A.kind("find-the-mistake", 2, [(10, 2, 6, ("Энхжин", "Enkhjin")), (13, 1, 5, ("Билгүүн", "Bilguun")), (17, 2, 8, ("Мишээл", "Misheel"))])
def _(R, h, r, who):
    same(R * R - (R - h) ** 2, r * r)
    pts = {"O": (0, 0), "A": (-R, 0), "B": (R, 0), "K": (h - R, 0), "C": (h - R, r), "D": (h - R, -r)}
    return P(f"$AB$ нь ${R}$ радиустай бөмбөрцгийн диаметр. Түүнд перпендикуляр хавтгай $AB$ диаметрийг $A$ цэгээс ${h}$ зайд огтолно. {who[0]} огтлолын радиусыг $\\sqrt{{{R}^2 - {h}^2}}$ гэж бичив. Алдааг засаж, зөв радиусыг олоорой.", f"$AB$ is a diameter of a sphere with radius ${R}$. A plane perpendicular to it meets $AB$ at distance ${h}$ from $A$. {who[1]} wrote the radius of the section as $\\sqrt{{{R}^2 - {h}^2}}$. Correct the mistake and find the correct radius.",
             n(r), [(s_(1, R * R - h * h), "student", (f"${h}$ нь $A$ цэгээс хэмжсэн зай. Томьёонд төвөөс хэмжсэн зай орно.", f"${h}$ is measured from the end $A$. The formula needs the distance from the centre.")), (n(R - h), "halfway", ("Энэ нь төвөөс хавтгай хүртэлх зай.", "That is the distance from the centre to the plane.")), (s_(1, R * R + (R - h) ** 2), "added")],
             (f"Төвөөс хавтгай хүртэлх зай $d = {R} - {h} = {R-h}$. $r = \\sqrt{{{R}^2 - {R-h}^2}} = {r}$.", f"The distance from the centre to the plane is $d = {R} - {h} = {R-h}$. $r = \\sqrt{{{R}^2 - {R-h}^2}} = {r}$."),
             ("$r^2 = R^2 - d^2$ томьёоны $d$ зайг аль цэгээс хэмждэг вэ?", "From which point is the distance $d$ in $r^2 = R^2 - d^2$ measured?"), [f"Eq(sqrt({R}**2-({R}-{h})**2), {r})"],
             fig=fig(pts, [circle("O", R), seg("A", "B", dashed=True), seg("C", "D", color="accent")], show="ABO", h=180))


@A.kind("figure", 2, [(4, 9), (2, 8), (5, 20)])
def _(p, q):
    R, d, r2 = Q(p + q, 2), Q(q - p, 2), p * q
    r = sqrt(r2)
    same(R * R - d * d, r2)
    pts = {"O": (0, 0), "A": (0, R), "B": (0, -R), "K": (0, d), "C": (-r, d), "D": (r, d)}
    return P(f"Бөмбөрцгийн $AB$ диаметрт перпендикуляр хавтгай түүнийг ${p}$ ба ${q}$ урттай хоёр хэсэгт хуваана. Огтлолын талбайг олоорой. {PI[0]}", f"A plane perpendicular to the diameter $AB$ of a sphere divides it into parts of length ${p}$ and ${q}$. Find the area of the section. {PI[1]}",
             p_(r2), [(p_(R * R), "great-circle", ("Энэ нь их тойргоор хүрээлэгдсэн дугуйн талбай. Хавтгай төвийг дайрахгүй.", "That is the area inside a great circle. The plane does not go through the centre.")), (p_(d * d), "halfway", ("Төвөөс хавтгай хүртэлх зайг огтлолын радиус болгожээ.", "The distance from the centre to the plane was used as the radius of the section.")), (p_(R * R + d * d), "added")],
             (f"$R = ({p} + {q}) : 2 = {rat(R)}$, төвөөс хавтгай хүртэлх зай $d = {rat(R)} - {p} = {rat(d)}$. Огтлолын радиусын квадрат $r^2 = R^2 - d^2 = {r2}$. Талбай ${pi_(r2)}$. Энд $r^2 = {p} \\cdot {q}$ байгааг анзаараарай.", f"$R = ({p} + {q}) : 2 = {rat(R)}$ and the distance from the centre to the plane is $d = {rat(R)} - {p} = {rat(d)}$. The square of the section's radius is $r^2 = R^2 - d^2 = {r2}$. The area is ${pi_(r2)}$. Notice that $r^2 = {p} \\cdot {q}$."),
             ("Диаметрийн хоёр хэсгээс радиус ба төвийн байрлалыг олоорой.", "From the two parts of the diameter find the radius and where the centre is."), [f"Eq(({S(R)})**2-({S(d)})**2, {r2})", f"Eq({S(R)}-{S(d)}, {p})"],
             fig=fig(pts, [circle("O", R), seg("A", "B", dashed=True), seg("C", "D", color="accent")], [("A", "K", p, 1), ("K", "B", q, 1)], show="AB", h=190))


CLAIMS = [
    ("Бөмбөрцгийн гадаргуугийн хоёр цэгийг дайрсан их тойрог яг нэг байна", "Exactly one great circle passes through two given points of a sphere", 1,
     "Хоёр цэг нэг диаметрийн үзүүрүүд бол тэдгээрийг дайрсан их тойрог төгсгөлгүй олон. Бусад үед хоёр цэг ба төв нэг хавтгай тодорхойлох тул их тойрог яг нэг.",
     "If the two points are the ends of a diameter, infinitely many great circles pass through them. Otherwise the two points and the centre fix one plane, so there is exactly one great circle.",
     "Хоёр цэг нэг диаметрийн үзүүрүүд байх тохиолдлыг бодоорой.", "Think of two points at the ends of a diameter."),
    ("Нэг бөмбөрцгийн тэнцүү талбайтай хоёр огтлол төвөөс ижил зайд байна", "Two sections of the same sphere with equal areas are at the same distance from its centre", 0,
     "Талбай тэнцүү бол огтлолын радиус $r$ тэнцүү. $d = \\sqrt{R^2 - r^2}$ тул төвөөс хэмжсэн зай нь бас тэнцүү.",
     "Equal areas mean equal $r$. Since $d = \\sqrt{R^2 - r^2}$, the distances from the centre are equal as well.",
     "Төвөөс огтлол хүртэлх зайг бөмбөрцгийн радиус $R$, огтлолын радиус $r$ хоёроор илэрхийлээрэй.", "Write the distance from the centre to the section with the radius $R$ of the sphere and the radius $r$ of the section."),
    ("Бөмбөрцгийн доторх цэгийг дайрсан хавтгай бөмбөрцгийг шүргэнэ", "A plane through a point inside a sphere is tangent to the sphere", 2,
     "Доторх цэгээс төв хүртэлх зай $R$ радиусаас бага. Тэр цэгийг дайрсан хавтгай төвөөс цэгээс холгүй байх тул $d < R$, хавтгай тойргоор огтолно.",
     "A point inside is less than $R$ from the centre. A plane through it is no farther from the centre than that point, so $d < R$ and the plane cuts a circle.",
     "Шүргэгч хавтгай төвөөс ямар зайд байдаг вэ?", "How far from the centre is a tangent plane?"),
]


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    m, e, k, wm, we, hm, he = CLAIMS[i]
    return P(f"«{m}.» Энэ дүгнэлт хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгсийн нэгээр хариулаарай.", f"“{e}.” When is this true? Answer with always, sometimes or never.",
             WORDS[k], [(w, "wrong-word") for j, w in enumerate(WORDS) if j != k] + [(("мэдэх боломжгүй", "impossible to tell"), "wrong-word", ("Бөмбөрцгийн тодорхойлолтоос шууд гаргаж болно.", "It follows directly from the definition of a sphere."))],
             (wm, we), (hm, he), None)


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Хоёр огтлол, огтлол дээрх дүрс", "Two sections, and figures on a section"),
         ("Төвийг дайрсан огтлолыг зурж, тэгш өнцөгт гурвалжин бүрийг олоорой.", "Draw the section through the centre and find each right triangle."),
         ("Хоёр огтлолын холбоог олж, орой нь бөмбөрцөг дээр байгаа болон талууд нь бөмбөрцгийг шүргэсэн гурвалжны бодлогыг бодох.", "Work with two sections at once, and with triangles whose corners lie on the sphere or whose sides touch it."),
         ("Хавтгай бүрд $r^2 + d^2 = R^2$ гэж тусад нь бичнэ. Гурвалжны оройнууд бөмбөрцөг дээр байвал огтлол нь гурвалжныг багтаасан тойрог, талууд нь шүргэвэл гурвалжинд багтсан тойрог болно.",
          "With $R$ the radius of the sphere, $r$ that of a section and $d$ its distance from the centre, write $r^2 + d^2 = R^2$ for each plane separately. If the corners of a triangle lie on the sphere, the section is the circle around the triangle; if its sides touch the sphere, it is the circle inside the triangle."))


@B.kind("multi-step", 2, [(25, 24, 20), (13, 12, 5), (10, 8, 6)])
def _(R, r1, r2):
    d1, d2 = isq(R * R - r1 * r1), isq(R * R - r2 * r2)
    a, b = d2 - d1, d1 + d2
    return P(f"${R}$ радиустай бөмбөрцгийг параллель хоёр хавтгайгаар огтлоход ${r1}$ ба ${r2}$ радиустай тойргууд гарав. Хоёр хавтгайн хоорондох зай ямар байж болох вэ? Боломжит хоёр утгыг бичээрэй.", f"Two parallel planes cut a sphere of radius ${R}$ in circles of radius ${r1}$ and ${r2}$. How far apart can the planes be? Write both possible values.",
             f"${rat(a)},\\ {rat(b)}$", [(n(a), "one-of-two", ("Хавтгайнууд төвийн хоёр талд байх тохиолдлыг орхижээ.", "The case with the planes on opposite sides of the centre is missing.")), (n(b), "one-of-two", ("Хавтгайнууд төвийн нэг талд байх тохиолдлыг орхижээ.", "The case with the planes on the same side of the centre is missing.")), (f"${rat(d1)},\\ {rat(d2)}$", "halfway", ("Эдгээр нь төвөөс хавтгай тус бүр хүртэлх зай.", "Those are the distances from the centre to each plane."))],
             (f"Төвөөс хавтгайнууд хүртэлх зай: $d_1 = \\sqrt{{{R}^2 - {r1}^2}} = {rat(d1)}$, $d_2 = \\sqrt{{{R}^2 - {r2}^2}} = {rat(d2)}$. Төвийн нэг талд бол ${rat(d2)} - {rat(d1)} = {rat(a)}$, хоёр талд бол ${rat(d2)} + {rat(d1)} = {rat(b)}$.", f"The distances from the centre to the planes: $d_1 = \\sqrt{{{R}^2 - {r1}^2}} = {rat(d1)}$, $d_2 = \\sqrt{{{R}^2 - {r2}^2}} = {rat(d2)}$. On the same side of the centre: ${rat(d2)} - {rat(d1)} = {rat(a)}$. On opposite sides: ${rat(d2)} + {rat(d1)} = {rat(b)}$."),
             ("Төв хоёр хавтгайн хооронд байх албагүй.", "The centre does not have to lie between the planes."), [f"Eq(sqrt({R}**2-{r2}**2)-sqrt({R}**2-{r1}**2), {S(a)})", f"Eq(sqrt({R}**2-{r2}**2)+sqrt({R}**2-{r1}**2), {S(b)})"])


@B.kind("reverse", 2, [(40, 24, 2, 3), (65, 32, 3, 4), (32, 11, 3, 2)])
def _(s1, s2, k, x):
    R = isq(s1 + x * x)
    same(s2 + (x + k) ** 2, R * R)
    a, b = sqrt(s1), sqrt(s2)
    pts = {"O": (0, 0), "A": (-a, x), "B": (a, x), "C": (-b, x + k), "D": (b, x + k), "m": (0.45 * b, x), "n": (0.45 * b, x + k)}
    return P(f"Бөмбөрцгийн төвийн нэг талд орших параллель хоёр огтлолын талбай ${s1}\\pi$ ба ${s2}\\pi$, хоорондох зай ${k}$. Бөмбөрцгийн радиусыг олоорой.", f"Two parallel sections of a sphere lie on the same side of its centre. Their areas are ${s1}\\pi$ and ${s2}\\pi$, and they are ${k}$ apart. Find the radius of the sphere.",
             n(R), [(n(x), "halfway", ("Энэ нь төвөөс ойрын хавтгай хүртэлх зай.", "That is the distance from the centre to the nearer plane.")), (n(x + k), "halfway", ("Энэ нь төвөөс холын хавтгай хүртэлх зай.", "That is the distance from the centre to the farther plane.")), (n(R * R), "no-root")],
             (f"Төвөөс ойрын хавтгай хүртэлх зайг $x$ гэе. $R^2 = {s1} + x^2 = {s2} + (x + {k})^2$. Эндээс ${2*k}x = {s1 - s2 - k*k}$, $x = {x}$, $R^2 = {rat(R*R)}$, $R = {rat(R)}$.", f"Let $x$ be the distance from the centre to the nearer plane. $R^2 = {s1} + x^2 = {s2} + (x + {k})^2$. This gives ${2*k}x = {s1 - s2 - k*k}$, $x = {x}$, $R^2 = {rat(R*R)}$, $R = {rat(R)}$."),
             ("Радиусын квадратыг хоёр огтлолоор хоёр янзаар бичээрэй.", "Write the square of the radius in two ways, once for each section."), [f"Eq({s1}+{x}**2, {s2}+({x}+{k})**2)", f"Eq(sqrt({s1}+{x}**2), {S(R)})"],
             fig=fig(pts, [circle("O", R), seg("A", "B", color="accent"), seg("C", "D", color="accent"), seg("m", "n")], [("m", "n", k, -1)], show="O", h=180))


@B.kind("figure", 3, [(7, 2, 3, 6), (14, 4, 6, 12), (11, 2, 6, 9)])
def _(R, a, b, c):
    same(R * R - a * a - b * b, c * c)
    x, y = sqrt(R * R - a * a), sqrt(R * R - b * b)
    pts = {"O": (0, 0), "A": (a, 0), "B": (0, b), "C": (a, x), "D": (a, -x), "E": (-y, b), "F": (y, b)}
    return P(f"Перпендикуляр хоёр хавтгай ${R}$ радиустай бөмбөрцгийг огтолно. Бөмбөрцгийн $O$ төвөөс эдгээр хавтгай хүртэлх зай ${a}$ ба ${b}$. Зурагт хавтгайнуудын огтлолцлын шулууны дагуу харсан байдлыг үзүүлэв. Энэ шулууны бөмбөрцөг доторх хэсгийн уртыг олоорой.", f"Two perpendicular planes cut a sphere of radius ${R}$. They are ${a}$ and ${b}$ from its centre $O$. The figure shows the view along the line where the planes meet. Find the length of the part of this line inside the sphere.",
             n(2 * c), [(n(c), "halfway", ("Энэ нь хөвчийн хагас.", "That is half of the chord.")), (s_(2, R * R - b * b), "one-plane", (f"Зөвхөн ${b}$ зайд орших хавтгайг тооцжээ. Шулуун төвөөс түүнээс хол байна.", f"Only the plane at distance ${b}$ was used. The line is farther from the centre than that.")), (s_(2, R * R - (a + b) ** 2), "sum-of-distances", ("Хоёр зайг шууд нэмжээ. Тэдгээр нь тэгш өнцөгтийн талууд, шулуун хүртэлх зай нь диагональ.", "The two distances were simply added. They are the sides of a rectangle, and the distance to the line is its diagonal."))],
             (f"Хавтгайнууд перпендикуляр тул төвөөс шулуун хүртэлх зайн квадрат ${a}^2 + {b}^2 = {a*a+b*b}$. Хөвчийн хагас $\\sqrt{{{R}^2 - {a*a+b*b}}} = {c}$, хөвч $2 \\cdot {c} = {2*c}$.", f"The planes are perpendicular, so the square of the distance from the centre to the line is ${a}^2 + {b}^2 = {a*a+b*b}$. Half the chord is $\\sqrt{{{R}^2 - {a*a+b*b}}} = {c}$ and the chord is $2 \\cdot {c} = {2*c}$."),
             ("Төвөөс энэ шулуун хүртэлх зайг эхэлж олоорой. Зурагт шулуун цэг болж харагдана.", "Find the distance from the centre to this line first. In the figure the line looks like a point."), [f"Eq(2*sqrt({R}**2-{a}**2-{b}**2), {2*c})"],
             fig=fig(pts, [circle("O", R), seg("C", "D"), seg("E", "F"), seg("O", "A", dashed=True), seg("O", "B", dashed=True)], [("O", "A", a, -1), ("O", "B", b, 1)], show="O", h=200))


@B.kind("figure", 2, [(6, 8, 10, 13), (18, 24, 30, 17), (24, 32, 40, 25)])
def _(a, b, c, R):
    same(a * a + b * b, c * c)
    rho = c // 2
    d = isq(R * R - rho * rho)
    z = float(d)
    turn = 230 + 2 * float(sp.deg(sp.asin(Q(a, c))))  # the arc AC, so that AC = a and BC = b
    pts = {"O": (0, 0), "A": up(R, z, 230, rho), "B": up(R, z, 50, rho), "C": up(R, z, turn, rho), "K": up(R, z)}
    return P(f"$ABC$ гурвалжны талууд ${a}$, ${b}$, ${c}$ бөгөөд гурван орой нь ${R}$ радиустай бөмбөрцөг дээр оршино. Бөмбөрцгийн $O$ төвөөс гурвалжны хавтгай хүртэлх зайг олоорой.", f"The sides of the triangle $ABC$ are ${a}$, ${b}$ and ${c}$, and its three corners lie on a sphere of radius ${R}$. Find the distance from the centre $O$ of the sphere to the plane of the triangle.",
             n(d), [(n(rho), "halfway", ("Энэ нь гурвалжныг багтаасан тойргийн радиус.", "That is the radius of the circle around the triangle.")), (n(R - rho), "straight", ("Радиусуудыг шууд хасжээ. Тэдгээр нь тэгш өнцөгт гурвалжны гипотенуз ба катет.", "The radii were simply subtracted. They are the hypotenuse and a leg of a right triangle.")), (s_(1, R * R + rho * rho), "added")],
             (f"${a}^2 + {b}^2 = {c}^2$ тул гурвалжин тэгш өнцөгт. Түүнийг багтаасан тойргийн радиус ${c} : 2 = {rho}$. Энэ тойрог нь бөмбөрцгийн огтлол тул $d = \\sqrt{{{R}^2 - {rho}^2}} = {rat(d)}$.", f"${a}^2 + {b}^2 = {c}^2$, so the triangle is right-angled. The circle around it has radius ${c} : 2 = {rho}$. This circle is a section of the sphere, so $d = \\sqrt{{{R}^2 - {rho}^2}} = {rat(d)}$."),
             ("Гурвалжны хавтгай бөмбөрцгийг ямар тойргоор огтлох вэ? Гурвалжны төрлийг шалгаарай.", "In which circle does the plane of the triangle cut the sphere? Check what kind of triangle it is."), [f"Eq(sqrt({R}**2-(sqrt({a}**2+{b}**2)/2)**2), {S(d)})"],
             fig=fig(pts, [circle("O", R), *ring("K", rho), *[seg(p, q, color="accent") for p, q in ("AB", "BC", "CA")]], show="OABC", h=200))


@B.kind("figure", 3, [(13, 14, 15, 5), (20, 21, 29, 10), (10, 10, 12, 5)])
def _(a, b, c, R):
    s = Q(a + b + c, 2)
    area = isq(s * (s - a) * (s - b) * (s - c))
    r = area / s
    d = isq(R * R - r * r)
    pts = {"A": (0, 0), "B": (c, 0), "C": (Q(b * b + c * c - a * a, 2 * c), 2 * area / c), "K": (s - a, r)}
    return P(f"${R}$ радиустай бөмбөрцөг ${a}$, ${b}$, ${c}$ талтай гурвалжны гурван талыг шүргэнэ. Зурагт гурвалжны хавтгай дахь огтлолыг үзүүлэв. Бөмбөрцгийн төвөөс гурвалжны хавтгай хүртэлх зайг олоорой.", f"A sphere of radius ${R}$ touches all three sides of a triangle with sides ${a}$, ${b}$ and ${c}$. The figure shows the section in the plane of the triangle. Find the distance from the centre of the sphere to the plane of the triangle.",
             n(d), [(n(r), "halfway", ("Энэ нь гурвалжинд багтсан тойргийн радиус.", "That is the radius of the circle inside the triangle.")), (n(R - r), "straight", ("Радиусуудыг шууд хасжээ. Пифагорын теорем хэрэглэнэ.", "The radii were simply subtracted. The Pythagorean theorem is needed.")), (s_(1, R * R + r * r), "added")],
             (f"Хагас периметр ${rat(s)}$, Героны томьёогоор талбай ${rat(area)}$. Багтсан тойргийн радиус $r = {rat(area)} : {rat(s)} = {rat(r)}$. $d = \\sqrt{{{R}^2 - {rat(r)}^2}} = {rat(d)}$.", f"Half the perimeter is ${rat(s)}$ and by Heron's formula the area is ${rat(area)}$. The circle inside has radius $r = {rat(area)} : {rat(s)} = {rat(r)}$. $d = \\sqrt{{{R}^2 - {rat(r)}^2}} = {rat(d)}$."),
             ("Гурвалжинд багтсан тойргийн радиус нь талбайг хагас периметрт хуваасантай тэнцүү.", "The radius of the circle inside a triangle is its area divided by half its perimeter."), [f"Eq(sqrt({R}**2 - ({s}*({s}-{a})*({s}-{b})*({s}-{c}))/{s}**2), {S(d)})"],
             fig=fig(pts, [*[seg(p, q) for p, q in ("AB", "BC", "CA")], circle("K", r, color="accent")], [("A", "B", c, -1), ("B", "C", a, -1), ("C", "A", b, -1)], h=170))


@B.kind("figure", 2, [(13, 20, 21, 12), (10, 17, 21, 8), (25, 17, 28, 15)])
def _(R1, R2, D, r):
    x = Q(R1 * R1 - R2 * R2 + D * D, 2 * D)
    same(R1 * R1 - x * x, r * r)
    pts = {"O": (0, 0), "Q": (D, 0), "A": (x, r), "B": (x, -r)}
    return P(f"Радиус нь ${R1}$ ба ${R2}$, төвүүдийнх нь хоорондох зай ${D}$ байх хоёр бөмбөрцөг тойргоор огтлолцоно. Зурагт төвүүдийг дайрсан огтлолыг үзүүлэв. Энэ тойргийн радиусыг олоорой.", f"Two spheres with radii ${R1}$ and ${R2}$, whose centres are ${D}$ apart, meet in a circle. The figure shows a section through both centres. Find the radius of that circle.",
             n(r), [(n(2 * r), "diameter", ("Энэ нь тойргийн диаметр.", "That is the diameter of the circle.")), (n(x), "halfway", ("Энэ нь нэг төвөөс тойргийн хавтгай хүртэлх зай.", "That is the distance from one centre to the plane of the circle.")), (n(D - x), "halfway", ("Энэ нь нэг төвөөс тойргийн хавтгай хүртэлх зай.", "That is the distance from one centre to the plane of the circle."))],
             (f"${R1}$ радиустай бөмбөрцгийн төвөөс тойргийн хавтгай хүртэлх зайг $x$ гэе. ${R1}^2 - x^2 = {R2}^2 - ({D} - x)^2$, эндээс $x = {rat(x)}$. $r = \\sqrt{{{R1}^2 - {rat(x)}^2}} = {r}$.", f"Let $x$ be the distance from the centre of the sphere of radius ${R1}$ to the plane of the circle. ${R1}^2 - x^2 = {R2}^2 - ({D} - x)^2$, which gives $x = {rat(x)}$. $r = \\sqrt{{{R1}^2 - {rat(x)}^2}} = {r}$."),
             (f"Хоёр төв ба тойргийн нэг цэг ${R1}$, ${R2}$, ${D}$ талтай гурвалжин үүсгэнэ.", f"The two centres and a point of the circle make a triangle with sides ${R1}$, ${R2}$, ${D}$."), [f"Eq({R1}**2-{S(x)}**2, {R2}**2-({D}-{S(x)})**2)", f"Eq(sqrt({R1}**2-{S(x)}**2), {r})"],
             fig=fig(pts, [circle("O", R1), circle("Q", R2), seg("O", "Q", dashed=True), seg("O", "A"), seg("Q", "A"), seg("A", "B", color="accent")], [("O", "A", R1, 1, 0.35 if D == 21 else 0.5), ("A", "Q", R2, 1, 0.55), ("O", "Q", D, -1, 0.22 if x > D / 2 else 0.75)], h=190))


@B.kind("figure", 3, [(4, 5, 3), (6, 10, 8), (15, 25, 20)])
def _(R, e, t):
    same(R * R + t * t, e * e)
    r, k = Q(R * t, e), Q(R * R, e)
    pts = {"O": (0, 0), "P": (e, 0), "A": (k, r), "B": (k, -r)}
    top = F(f"{R} \\cdot {t}", e)
    return P(f"$P$ цэг ${R}$ радиустай бөмбөрцгийн $O$ төвөөс ${e}$ зайд оршино. $P$ цэгээс бөмбөрцөгт татсан бүх шүргэгч шулууны шүргэлтийн цэгүүд тойрог үүсгэнэ. Зурагт $OP$ шулууныг дайрсан огтлолыг үзүүлэв. Энэ тойргийн радиусыг олоорой.", f"The point $P$ is ${e}$ from the centre $O$ of a sphere of radius ${R}$. The points where all the tangent lines from $P$ touch the sphere form a circle. The figure shows a section through the line $OP$. Find the radius of this circle.",
             n(r), [(n(t), "slant", ("Энэ нь шүргэгчийн $PA$ хэрчмийн урт.", "That is the length $PA$ of a tangent.")), (n(k), "halfway", ("Энэ нь төвөөс тойргийн хавтгай хүртэлх зай.", "That is the distance from the centre to the plane of the circle.")), (n(2 * r), "diameter", ("Энэ нь тойргийн $AB$ диаметр.", "That is the diameter $AB$ of the circle.")), (n(R), "great-circle", ("Шүргэлтийн тойрог их тойрог биш, түүнээс бага.", "The circle of contact is not a great circle. It is smaller."))],
             (f"$OA \\perp PA$ тул $PA = \\sqrt{{{e}^2 - {R}^2}} = {t}$. Тойргийн радиус нь $OAP$ тэгш өнцөгт гурвалжны $OP$ гипотенузад буусан өндөр: ${top} = {rat(r)}$.", f"$OA \\perp PA$, so $PA = \\sqrt{{{e}^2 - {R}^2}} = {t}$. The radius of the circle is the height of the right triangle $OAP$ onto its hypotenuse $OP$: ${top} = {rat(r)}$."),
             ("$OAP$ тэгш өнцөгт гурвалжны талбайг хоёр янзаар бичээрэй.", "Write the area of the right triangle $OAP$ in two ways."), [f"Eq({R}*sqrt({e}**2-{R}**2)/{e}, {S(r)})"],
             fig=fig(pts, [circle("O", R), seg("O", "P", dashed=True), seg("O", "A"), seg("A", "P"), seg("B", "P"), seg("A", "B", color="accent")], show="OPAB", h=180))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Гадаргуугийн талбай", "Surface area"),
         ("Муруй хэсэг ба хавтгай хэсгийг тусад нь тооцоорой.", "Count the curved part and the flat parts separately."),
         ("Бөмбөрцөг, түүний хэсгүүдийн гадаргуугийн талбайг олж, урвуу бодлогод хэрэглэх.", "Find the surface area of a sphere and of its parts, and use it backwards."),
         ("$R$ радиустай бөмбөрцгийн гадаргуу $S = 4\\pi R^2$. Төвийг дайрсан зүсэлтэд гарах дугуй бүр $\\pi R^2$ талбайтай. Битүү хагас бөмбөрцгийн гадаргуу $3\\pi R^2$.", "A sphere of radius $R$ has surface $S = 4\\pi R^2$. Each disc opened by a cut through the centre has area $\\pi R^2$. A closed hemisphere has surface $3\\pi R^2$."))


@C.kind("figure", 1, [(16, 3), (20, 4), (40, 3)])
def _(s, d):
    R2 = s + d * d
    R, r = sqrt(R2), sqrt(s)
    pts = {"O": (0, 0), "K": up(R, d), "E": up(R, d, 0, r)}
    return P(f"Бөмбөрцгийг төвөөс нь ${d}$ см зайд орших хавтгайгаар огтлоход огтлолын талбай ${s}\\pi$ см² гарав. Бөмбөрцгийн гадаргуугийн талбайг олоорой. {PI[0]}", f"A plane ${d}$ cm from the centre of a sphere cuts it in a section of area ${s}\\pi$ cm². Find the surface area of the sphere. {PI[1]}",
             un(p_(4 * R2), "cm²"), [(un(p_(4 * s), "cm²"), "section-as-great", ("Огтлолыг их тойрог гэж үзжээ. Хавтгай төвийг дайрахгүй.", "The section was taken for a great circle. The plane does not go through the centre.")), (un(p_(4 * (s - d * d)), "cm²"), "subtracted", ("$R^2$ нь огтлолын радиусын квадрат ба зайн квадратын нийлбэр. Ялгавар биш.", "$R^2$ is the sum of the squares of the section's radius and the distance, not their difference.")), (un(p_(R2), "cm²"), "disc", ("Энэ нь их тойргоор хүрээлэгдсэн дугуйн талбай. Гадаргуу түүнээс дөрөв дахин их.", "That is the area inside a great circle. The surface is four times as large."))],
             (f"Огтлолын радиусын квадрат $r^2 = {s}$. $R^2 = {s} + {d}^2 = {R2}$. $S = 4\\pi \\cdot {R2} = {4*R2}\\pi$ см².", f"The square of the section's radius is $r^2 = {s}$. $R^2 = {s} + {d}^2 = {R2}$. $S = 4\\pi \\cdot {R2} = {4*R2}\\pi$ cm²."),
             ("Гадаргуугийн томьёонд радиусын зөвхөн квадрат нь ордог.", "The formula for the surface needs only the square of the radius."), [f"Eq(4*pi*({s}+{d}**2), {4*R2}*pi)"],
             fig=fig(pts, [circle("O", R), *ring("K", r, color="accent"), seg("O", "K", dashed=True), seg("K", "E", dashed=True), seg("O", "E", dashed=True)], [("O", "K", d, 1, 0.75)], show="O", h=180))


@C.kind("figure", 2, [(12, 4), (10, 8), (15, 6)])
def _(R, k):
    curved = Q(4 * R * R, k)
    t = curved + R * R
    th = 360 / k
    pts = {"O": (0, 0), **{f"p{i}": (R * cos(radians(i * th)), R * sin(radians(i * th))) for i in range(k)}}
    return P(f"${R}$ см радиустай бөмбөрцөг хэлбэртэй тарвасыг нэг диаметрийг нь дайруулан зүсэж, тэнцүү ${k}$ зүсэм болгов. Зурагт дээрээс нь харсан байдлыг үзүүлэв. Нэг зүсмийн бүтэн гадаргуугийн талбайг олоорой. {PI[0]}", f"A watermelon in the shape of a ball of radius ${R}$ cm is cut along planes through one diameter into ${k}$ equal slices. The figure shows it from above. Find the whole surface area of one slice. {PI[1]}",
             un(p_(t), "cm²"), [(un(p_(curved), "cm²"), "rind-only", ("Энэ нь зөвхөн хальсны талбай. Зүссэн хоёр хавтгай талыг нэмээрэй.", "That is only the rind. Add the two flat sides.")), (un(p_(curved + 2 * R * R), "cm²"), "whole-discs", ("Зүссэн тал бүр бүтэн дугуй биш, хагас дугуй.", "Each flat side is a half disc, not a whole one.")), (un(p_(curved + Q(R * R, 2)), "cm²"), "one-side", ("Зүссэн хоёр талын зөвхөн нэгийг нь нэмжээ.", "Only one of the two flat sides was added."))],
             (f"Хальс $4\\pi \\cdot {R}^2 : {k} = {pi_(curved)}$. Хоёр хавтгай тал нь тус бүр хагас дугуй, нийлээд нэг бүтэн дугуй: $\\pi \\cdot {R}^2 = {R*R}\\pi$. Нийт ${pi_(t)}$ см².", f"The rind is $4\\pi \\cdot {R}^2 : {k} = {pi_(curved)}$. Each flat side is a half disc, and the two together make one whole disc: $\\pi \\cdot {R}^2 = {R*R}\\pi$. In all ${pi_(t)}$ cm²."),
             ("Нэг зүсэм хэдэн хавтгай талтай, тэдгээр нь ямар дүрс вэ?", "How many flat sides does a slice have, and what shape are they?"), [f"Eq(4*pi*{R}**2/{k} + 2*(pi*{R}**2/2), {S(t)}*pi)"],
             fig=fig(pts, [circle("O", R), arc("O", R, 0, th, sector=True, fill=True), *[seg("O", f"p{i}") for i in range(k)]], h=150))


@C.kind("reverse", 2, [Q(5, 2), Q(3), Q(7, 2)])
def _(v):
    k = 2 * (v - 1)
    return P(f"Модон бөмбөгийг хэд хэдэн удаа, тухай бүр төвийг нь дайрсан өөр хавтгайгаар хөрөөдөв. Гарсан бүх хэсгийн гадаргуугийн нийлбэр анхны бөмбөгийн гадаргуугаас ${dec(v)}$ дахин их болов. Хэдэн удаа хөрөөдсөн бэ?", f"A wooden ball was sawn several times, each time along a different plane through its centre. The surfaces of all the pieces together are now ${dec(v)}$ times the surface of the ball at the start. How many cuts were made?",
             n(k), [(n(2 * k), "one-disc", ("Нэг зүсэлт хоёр дугуй тал нээнэ. Нэгийг нь л тооцжээ.", "One cut opens two disc faces. Only one was counted.")), (n(2 * v), "start-forgotten", ("Анхны гадаргууг хасаагүй байна.", "The surface at the start was not taken away.")), (n(k - 1), "one-off", (f"${rat(k-1)}$ зүсэлтэд гадаргуу зөвхөн ${dec(1 + (k-1)/2)}$ дахин их болно.", f"With ${rat(k-1)}$ cuts the surface is only ${dec(1 + (k-1)/2)}$ times as large."))],
             (f"$R$ радиустай бөмбөгийн зүсэлт бүр $2\\pi R^2$ талбай нэмнэ, энэ нь $4\\pi R^2$ гадаргуугийн хагас. $k$ зүсэлтийн дараа гадаргуу $1 + \\frac{{k}}{{2}}$ дахин их: $1 + \\frac{{k}}{{2}} = {dec(v)}$, $k = {rat(k)}$.", f"In a ball of radius $R$ each cut adds an area of $2\\pi R^2$, half of the surface $4\\pi R^2$. After $k$ cuts the surface is $1 + \\frac{{k}}{{2}}$ times as large: $1 + \\frac{{k}}{{2}} = {dec(v)}$, $k = {rat(k)}$."),
             ("Нэг зүсэлтээр хэдэн шинэ дугуй гарах вэ? Тэдгээрийг бөмбөгийн гадаргуутай жишээрэй.", "How many new discs does one cut make? Compare them with the surface of the ball."), [f"Eq((4 + 2*{S(k)})/4, {S(v)})"])


@C.kind("figure", 2, [(10, 9), (8, 7), (6, 5)])
def _(R, r):
    t = 3 * R * R + r * r
    pts = {"O": (0, 0), "A": (-R, 0), "B": (-r, 0), "C": (r, 0), "D": (R, 0)}
    return P(f"Шавар аяга хөндий хагас бөмбөрцөг хэлбэртэй. Гадна радиус нь ${R}$ см, дотор радиус нь ${r}$ см. Зурагт тэгш хэмийн тэнхлэгийг нь дайрсан огтлолыг үзүүлэв. Аяганы дотор, гадна тал ба амсрыг бүхэлд нь будна. Будах талбайг олоорой. {PI[0]}", f"A clay bowl has the shape of a hollow hemisphere. Its outer radius is ${R}$ cm and its inner radius is ${r}$ cm. The figure shows a section through its axis. The inside, the outside and the rim are all painted. Find the area to be painted. {PI[1]}",
             un(p_(t), "cm²"), [(un(p_(2 * R * R + 2 * r * r), "cm²"), "rim", ("Амсрын хавтгай цагиргийг орхижээ.", "The flat ring of the rim is missing.")), (un(p_(3 * R * R + 3 * r * r), "cm²"), "closed", ("Хоёр бүтэн дугуй нэмжээ. Амсар нь зөвхөн цагираг.", "Two whole discs were added. The rim is only a ring.")), (un(p_(2 * R * R + 2 * r * r + (R - r) ** 2), "cm²"), "ring-area", ("Цагиргийн талбайг олохдоо радиусуудын ялгаврыг квадрат зэрэгт дэвшүүлжээ. Хоёр дугуйн талбайн ялгаврыг авна.", "For the ring the difference of the radii was squared. Take the difference of the areas of two discs."))],
             (f"Гадна тал $2\\pi \\cdot {R}^2 = {2*R*R}\\pi$, дотор тал $2\\pi \\cdot {r}^2 = {2*r*r}\\pi$, амсар $\\pi({R}^2 - {r}^2) = {R*R-r*r}\\pi$. Нийт ${t}\\pi$ см².", f"The outside is $2\\pi \\cdot {R}^2 = {2*R*R}\\pi$, the inside $2\\pi \\cdot {r}^2 = {2*r*r}\\pi$, the rim $\\pi({R}^2 - {r}^2) = {R*R-r*r}\\pi$. In all ${t}\\pi$ cm²."),
             ("Гадаргууг гурван хэсэгт хуваагаарай. Амсар ямар дүрс вэ?", "Split the surface into three parts. What shape is the rim?"), [f"Eq(2*pi*{R}**2+2*pi*{r}**2+pi*({R}**2-{r}**2), {t}*pi)"],
             fig=fig(pts, [arc("O", R, 180, 360), arc("O", r, 180, 360), seg("A", "B"), seg("C", "D")], h=140))


@C.kind("modelling", 2, [(Q(7, 2), 14), (Q(21, 2), 126), (14, 224)])
def _(R, L):
    R = Q(R)
    one = Q(44, 7) * R * R
    assert one * 2 / 11 == L
    return P(f"Хагас бөмбөрцөг хэлбэртэй бөмбөгөр дээврийн радиус ${dec(R)}$ м. Дотор талыг нь хоёр үе будна. $1$ л будаг нэг үеэр $11$ м² талбай бүрдэг. Хэдэн литр будаг орох вэ? $\\pi \\approx \\frac{{22}}{{7}}$ гэж аваарай.", f"A dome in the shape of a hemisphere has radius ${dec(R)}$ m. Its inside is painted with two coats. $1$ L of paint covers $11$ m² with one coat. How many litres of paint are needed? Take $\\pi \\approx \\frac{{22}}{{7}}$.",
             un(n(L), "L"), [(un(n(Q(L, 2)), "L"), "one-coat", ("Зөвхөн нэг үеийг тооцжээ.", "Only one coat was counted.")), (un(n(2 * L), "L"), "full-ball", ("Бүтэн бөмбөрцгийн гадаргууг авчээ. Дээвэр нь түүний хагас.", "The surface of a whole sphere was used. The dome is half of it.")), (un(n(Q(3 * L, 2)), "L"), "floor", ("Шалны дугуйг бас будахаар тооцжээ.", "The disc of the floor was painted as well."))],
             (f"Дотор талын талбай $2\\pi R^2 = 2 \\cdot \\frac{{22}}{{7}} \\cdot {dec(R)}^2 = {rat(one)}$ м². Хоёр үед ${rat(2*one)}$ м². Будаг ${rat(2*one)} : 11 = {L}$ л.", f"The area of the inside is $2\\pi R^2 = 2 \\cdot \\frac{{22}}{{7}} \\cdot {dec(R)}^2 = {rat(one)}$ m². Two coats cover ${rat(2*one)}$ m². The paint needed is ${rat(2*one)} : 11 = {L}$ L."),
             ("Зөвхөн дээврийг будна. Бөмбөрцгийн гадаргуугийн ямар хэсэг нь дээвэр вэ?", "Only the dome is painted. Which part of a sphere's surface is it?"), [f"Eq(2*2*Rational(22,7)*{S(R)}**2/11, {L})"])


@C.kind("figure", 3, [12, 18, 24])
def _(D):
    R, h = Q(D, 2), Q(D, 3)
    m = 2 * R * h
    x = sqrt(R * R - h * h / 4)
    pts = {"O": (0, 0), "A": (-x, h / 2), "B": (x, h / 2), "C": (-x, -h / 2), "E": (x, -h / 2)}
    flat2 = 2 * (R * R - h * h / 4)
    return P(f"$R$ радиустай бөмбөрцгийн параллель хоёр хавтгайн хоорондох муруй гадаргуугийн талбай $S = 2\\pi R h$, энд $h$ нь хавтгайнуудын хоорондох зай. ${D}$ диаметртэй бөмбөгийг параллель хоёр хавтгайгаар ижил зузаантай гурван хэсэгт хуваав. Дундах хэсгийн муруй гадаргуугийн талбайг олоорой. {PI[0]}", f"On a sphere of radius $R$ the curved surface between two parallel planes has area $S = 2\\pi R h$, where $h$ is the distance between the planes. A ball with diameter ${D}$ is cut by two parallel planes into three parts of equal thickness. Find the area of the curved surface of the middle part. {PI[1]}",
             p_(m), [(p_(2 * m), "diameter", ("Томьёонд радиусын оронд диаметрийг орлуулжээ.", "The diameter was put in the formula in place of the radius.")), (p_(m + flat2), "flat-added", ("Хоёр хавтгай дугуйг бас нэмжээ. Зөвхөн муруй хэсгийг асуусан.", "The two flat discs were added as well. Only the curved part is asked for.")), (p_(4 * R * R), "whole", ("Энэ нь бүтэн бөмбөгийн гадаргуу.", "That is the surface of the whole ball."))],
             (f"$R = {rat(R)}$, $h = {D} : 3 = {rat(h)}$. $S = 2\\pi \\cdot {rat(R)} \\cdot {rat(h)} = {pi_(m)}$. Энэ нь бүтэн гадаргуугийн яг гуравны нэг, өөрөөр хэлбэл гурван хэсгийн муруй гадаргуу тэнцүү.", f"$R = {rat(R)}$, $h = {D} : 3 = {rat(h)}$. $S = 2\\pi \\cdot {rat(R)} \\cdot {rat(h)} = {pi_(m)}$. This is exactly a third of the whole surface, so the three parts have equal curved surfaces."),
             ("Дундах хэсгийн зузаан нь диаметрийн гуравны нэг.", "The thickness of the middle part is a third of the diameter."), [f"Eq(2*pi*Rational({D},2)*Rational({D},3), {S(m)}*pi)"],
             fig=fig(pts, [circle("O", R), seg("A", "B", color="accent"), seg("C", "E", color="accent")], h=160))


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Эзэлхүүн", "Volume"),
          ("Юу өөрчлөгдөхгүй үлдэж байгааг эхэлж олоорой.", "Find first what stays the same."),
          ("Хайлуулах, усанд дүрэх, хэмжээг өөрчлөх бодлогод бөмбөрцгийн эзэлхүүнийг хэрэглэх.", "Use the volume of a sphere in problems on melting, dipping in water and changing size."),
          ("$R$ радиустай бөмбөрцгийн эзэлхүүн $V = \\frac{4}{3}\\pi R^3$. Хайлуулахад эзэлхүүн хадгалагдана. Усанд бүтэн живсэн биет өөрийн эзэлхүүнтэй тэнцүү ус түрнэ.", "A sphere of radius $R$ has volume $V = \\frac{4}{3}\\pi R^3$. Melting keeps the volume. A body fully under water pushes aside its own volume of water."))


@D_.kind("reverse", 1, [(6, 3, 4, 5), (9, 1, 8, 6), (12, 8, 10, 6)])
def _(R, a, b, c):
    assert R ** 3 == a ** 3 + b ** 3 + c ** 3
    m = min(a, b)
    return P(f"${R}$ см радиустай төмөр бөмбөгийг хайлуулж гурван бөмбөг цутгав. Хоёрынх нь радиус ${a}$ см ба ${b}$ см. Гурав дахь бөмбөгийн радиусыг олоорой.", f"An iron ball of radius ${R}$ cm is melted and cast into three balls. Two of them have radii ${a}$ cm and ${b}$ cm. Find the radius of the third ball.",
             un(n(c), "cm"), [(un(n(c ** 3), "cm"), "no-cube-root", ("Куб язгуур аваагүй байна.", "The cube root was not taken.")), (un(f"$\\sqrt[3]{{{R**3 - m**3}}}$", "cm"), "one-ball", ("Хоёр бөмбөгийн зөвхөн нэгийг нь хасжээ.", "Only one of the two balls was taken away.")), (un(n(Q(4 * c, 3)), "cm"), "coefficient", ("$\\frac{4}{3}\\pi$ нь бүх гишүүнд байгаа тул хураагдана. Үлдэх ёсгүй.", "The factor $\\frac{4}{3}\\pi$ is in every term and cancels. It should not stay."))],
             (f"Эзэлхүүн хадгалагдах бөгөөд $\\frac{{4}}{{3}}\\pi$ хураагдана: ${R}^3 = {a}^3 + {b}^3 + x^3$. $x^3 = {R**3} - {a**3} - {b**3} = {c**3}$, $x = {c}$ см.", f"The volume is kept and $\\frac{{4}}{{3}}\\pi$ cancels: ${R}^3 = {a}^3 + {b}^3 + x^3$. $x^3 = {R**3} - {a**3} - {b**3} = {c**3}$, $x = {c}$ cm."),
             ("Эзэлхүүний тэнцэтгэл бичээд ижил үржүүлэгчийг хураагаарай.", "Write that the volumes are equal and cancel the common factor."), [f"Eq({R}**3, {a}**3+{b}**3+{c}**3)"])


@D_.kind("modelling", 2, [(3, 2), (6, 4), (3, 4)])
def _(r, d):
    rho = Q(d, 20)  # cm
    vol = Q(4 * r ** 3, 3)
    m = vol / rho ** 2 / 100
    return P(f"${r}$ см радиустай зэс бөмбөгийг хайлуулж, дугуй огтлолтой, ${d}$ мм диаметртэй утас татав. Хэдэн метр утас гарах вэ?", f"A copper ball of radius ${r}$ cm is melted and drawn into a round wire ${d}$ mm in diameter. How many metres of wire does it make?",
             un(n(m), "m"), [(un(n(m / 4), "m"), "diameter", ("Утасны диаметрийг радиус болгожээ.", "The diameter of the wire was used as its radius.")), (un(n(100 * m), "m"), "units", ("Энэ нь сантиметрээр гарсан урт. Метрт шилжүүлээрэй.", "That is the length in centimetres. Change it to metres.")), (un(n(m * 3 / 4), "m"), "no-four-thirds", ("Бөмбөгийн эзэлхүүний $\\frac{4}{3}$ үржүүлэгчийг мартжээ.", "The factor $\\frac{4}{3}$ in the volume of the ball was forgotten."))],
             (f"Бөмбөгийн эзэлхүүн $\\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {pi_(vol)}$ см³. Утас нь ${dec(rho)}$ см радиустай цилиндр. Уртыг нь $x$ см гэвэл $\\pi \\cdot {dec(rho)}^2 \\cdot x = {pi_(vol)}$, $x = {rat(vol)} : {dec(rho**2)} = {rat(100*m)}$ см, өөрөөр хэлбэл ${rat(m)}$ м.", f"The volume of the ball is $\\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {pi_(vol)}$ cm³. The wire is a cylinder of radius ${dec(rho)}$ cm. If it is $x$ cm long, $\\pi \\cdot {dec(rho)}^2 \\cdot x = {pi_(vol)}$, $x = {rat(vol)} : {dec(rho**2)} = {rat(100*m)}$ cm, which is ${rat(m)}$ m."),
             ("Утас бол урт цилиндр. Бүх хэмжээг см болгоорой.", "The wire is a long cylinder. Put every length in cm."), [f"Eq(Rational(4,3)*{r}**3/({S(rho)})**2/100, {S(m)})"])


@D_.kind("find-the-mistake", 2, [(50, ("Сарнай", "Sarnai")), (20, ("Тэмүүлэн", "Temuulen")), (100, ("Ананд", "Anand"))])
def _(p, who):
    k = 1 + Q(p, 100)
    up3, up2 = (k ** 3 - 1) * 100, (k ** 2 - 1) * 100
    pc = lambda v: f"${dec(v)}\\%$"
    last = (pc(up2), "surface", ("Энэ нь гадаргуугийн өсөлт.", "That is the growth of the surface."))
    return P(f"Бөмбөрцөг хэлбэртэй бөмбөлгийг үлээхэд радиус нь ${p}\\%$ өсөв. {who[0]} «Эзэлхүүн нь $3 \\cdot {p}\\% = {3*p}\\%$ өснө» гэв. Энэ буруу. Эзэлхүүн хэдэн хувиар өсөхийг олоорой.", f"A round balloon is blown up until its radius grows by ${p}\\%$. {who[1]} says, “The volume grows by $3 \\cdot {p}\\% = {3*p}\\%$.” This is wrong. By what percent does the volume grow?",
             pc(up3), [(pc(3 * p), "student", ("Хувиудыг нэмж болохгүй. Радиусын харьцааг куб зэрэгт дэвшүүлнэ.", "The percents cannot be added. The ratio of the radii is cubed.")), (pc(up3 + 100), "whole", ("Энэ нь шинэ эзэлхүүн анхныхын хэдэн хувь болохыг заана. Өсөлтийг асуусан.", "That is the new volume as a percent of the old one. The growth is asked for.")), last, (pc(p), "linear", ("Энэ нь радиусын өсөлт.", "That is the growth of the radius."))],
             (f"Радиус ${dec(k)}$ дахин өссөн тул эзэлхүүн ${dec(k)}^3 = {dec(k**3)}$ дахин өснө. Өсөлт нь ${dec(k**3)} - 1 = {dec(k**3-1)}$, өөрөөр хэлбэл ${dec(up3)}\\%$.", f"The radius is ${dec(k)}$ times as long, so the volume is ${dec(k)}^3 = {dec(k**3)}$ times as large. It grows by ${dec(k**3)} - 1 = {dec(k**3-1)}$, which is ${dec(up3)}\\%$."),
             ("Шинэ радиус анхныхаасаа хэд дахин их вэ?", "How many times the old radius is the new one?"), [f"Eq((({S(k)})**3-1)*100, {S(up3)})"])


@D_.kind("figure", 2, [(6, 3), (8, 6), (4, 3)])
def _(R, r):
    fall = Q(4 * r ** 3, 3 * R * R)
    x = 2 * r - fall
    assert r <= R and x > 0
    H = 2.6 * r
    pts = {"A": (-R, 0), "B": (R, 0), "C": (R, H), "D": (-R, H), "L": (-R, 2 * r), "M": (R, 2 * r), "I": (0, r), "E": (r, r)}
    return P(f"${R}$ см радиустай цилиндр савны ёроолд ${r}$ см радиустай төмөр бөмбөг байна. Зурагт үзүүлснээр ус яг бөмбөгийн дээд цэгт хүрсэн. Бөмбөгийг авбал усны гүн хэдэн см болох вэ?", f"An iron ball of radius ${r}$ cm lies on the bottom of a cylindrical pot of radius ${R}$ cm. As the figure shows, the water reaches exactly to the top of the ball. How many cm deep is the water after the ball is taken out?",
             un(n(x), "cm"), [(un(n(2 * r), "cm"), "unchanged", ("Энэ нь бөмбөгтэй үеийн гүн. Бөмбөг авахад усны түвшин буурна.", "That is the depth with the ball inside. The level drops when the ball is taken out.")), (un(n(fall), "cm"), "halfway", ("Энэ нь усны түвшин буурах хэмжээ.", "That is how far the level drops.")), (un(n(2 * r - fall / 2), "cm"), "half-ball", ("Хагас бөмбөгийн эзэлхүүнийг хасжээ.", "The volume of only half the ball was taken away."))],
             (f"Бөмбөгтэй үеийн гүн $2 \\cdot {r} = {2*r}$ см. Бөмбөгийн эзэлхүүн $\\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {pi_(Q(4*r**3, 3))}$, савны суурь $\\pi \\cdot {R}^2 = {R*R}\\pi$. Түвшин ${rat(Q(4*r**3, 3))} : {R*R} = {rat(fall)}$ см буурна. ${2*r} - {rat(fall)} = {rat(x)}$ см.", f"With the ball inside the depth is $2 \\cdot {r} = {2*r}$ cm. The volume of the ball is $\\frac{{4}}{{3}}\\pi \\cdot {r}^3 = {pi_(Q(4*r**3, 3))}$ and the base of the pot is $\\pi \\cdot {R}^2 = {R*R}\\pi$. The level drops by ${rat(Q(4*r**3, 3))} : {R*R} = {rat(fall)}$ cm. ${2*r} - {rat(fall)} = {rat(x)}$ cm."),
             ("Усны эзэлхүүн нь бөмбөгийн дээд цэг хүртэлх цилиндрийн эзэлхүүнээс бөмбөгийн эзэлхүүнийг хассантай тэнцүү.", "The volume of the water is that of the cylinder up to the top of the ball, minus that of the ball."), [f"Eq((pi*{R}**2*{2*r} - Rational(4,3)*pi*{r}**3)/(pi*{R}**2), {S(x)})"],
             fig=fig(pts, [polygon("A", "B", "M", "L", fill=True), seg("D", "A"), seg("A", "B"), seg("B", "C"), circle("I", r, fill="paper"), circle("I", r), seg("I", "E", dashed=True)], [("I", "E", r, 1)], h=170))


@D_.kind("multi-step", 3, [(2, 3, 1), (1, 3, 2), (3, 4, 1)])
def _(a, b, k):
    tot, large, small = 4 * (a * a + b * b) * k * k, 4 * b * b * k * k, 4 * a * a * k * k
    return P(f"Хоёр бөмбөрцгийн эзэлхүүний харьцаа ${a**3} : {b**3}$, гадаргуугийн талбайн нийлбэр ${tot}\\pi$. Том бөмбөрцгийн гадаргуугийн талбайг олоорой. {PI[0]}", f"The volumes of two spheres are in the ratio ${a**3} : {b**3}$, and their surface areas add up to ${tot}\\pi$. Find the surface area of the larger sphere. {PI[1]}",
             p_(large), [(p_(Q(tot * b ** 3, a ** 3 + b ** 3)), "volume-ratio", ("Гадаргууг эзэлхүүний харьцаагаар хуваажээ.", "The surfaces were shared in the ratio of the volumes.")), (p_(Q(tot * b, a + b)), "length-ratio", ("Гадаргууг радиусын харьцаагаар хуваажээ. Харьцааг квадрат зэрэгт дэвшүүлээрэй.", "The surfaces were shared in the ratio of the radii. That ratio has to be squared.")), (p_(small), "other-part", ("Энэ нь жижиг бөмбөрцгийн гадаргуу.", "That is the surface of the smaller sphere."))],
             (f"Радиусын харьцаа ${a} : {b}$, гадаргуугийн харьцаа ${a*a} : {b*b}$. Нэг хэсэгт ${tot}\\pi : {a*a+b*b} = {4*k*k}\\pi$ ногдоно. Том нь ${b*b} \\cdot {4*k*k}\\pi = {large}\\pi$.", f"The radii are in the ratio ${a} : {b}$ and the surfaces in the ratio ${a*a} : {b*b}$. One part is ${tot}\\pi : {a*a+b*b} = {4*k*k}\\pi$. The larger one is ${b*b} \\cdot {4*k*k}\\pi = {large}\\pi$."),
             ("Эзэлхүүний харьцаанаас радиусын харьцаа руу, тэндээс гадаргуугийн харьцаа руу шилжээрэй.", "Go from the ratio of volumes to the ratio of radii, and from there to the ratio of surfaces."), [f"Eq({tot}*Rational({b}**2, {a}**2+{b}**2), {large})", f"Eq(cbrt(Rational({a**3},{b**3})), Rational({a},{b}))"])


@D_.kind("figure", 3, [(6, 3), (12, 8), (20, 15)])
def _(R, m):
    t = isq(m + 1)
    y = R / t
    pts = {"O": (0, 0), "V": (2.3 * R, 0), "C": (1.3 * R, R), "D": (3.3 * R, R), "L": (-1.15 * R, y), "M": (3.6 * R, y), "a": (-1.15 * R, 0), "b": (3.6 * R, 0), "c": (3.5 * R, 0), "d": (3.5 * R, y)}
    return P(f"Хагас бөмбөрцөг ба оройгоороо доош харсан конус ширээн дээр зэрэгцэн байна. Хоёулангийнх нь радиус ${R}$, өндөр ${R}$. Зурагт тэнхлэг огтлолыг нь үзүүлэв. Ширээнээс $y$ өндөрт орших хэвтээ хавтгайгаар огтлоход хагас бөмбөрцгийн огтлолын талбай конусынхаас ${m}$ дахин их гарав. $y$ өндрийг олоорой.", f"A hemisphere and a cone with its tip pointing down stand side by side on a table. Both have radius ${R}$ and height ${R}$. The figure shows their axial sections. A horizontal plane at height $y$ above the table cuts both, and the section of the hemisphere has ${m}$ times the area of the section of the cone. Find the height $y$.",
             n(y), [(n(Q(R, m)), "no-square", ("Талбайн харьцааг уртын харьцаа гэж авчээ.", "The ratio of areas was used as a ratio of lengths.")), (n(Q(R, m + 1)), "no-root", (f"$y^2 = \\frac{{{R}^2}}{{{m+1}}}$. Хуваарийн язгуурыг аваагүй байна.", f"$y^2 = \\frac{{{R}^2}}{{{m+1}}}$. The root of the denominator was not taken.")), (s_(R, Q(1, m)), "hemisphere-full", (f"Хагас бөмбөрцгийн огтлолыг $\\pi \\cdot {R}^2$ гэж авчээ. $y$ өндөрт тэр нь $\\pi({R}^2 - y^2)$.", f"The section of the hemisphere was taken as $\\pi \\cdot {R}^2$. At height $y$ it is $\\pi({R}^2 - y^2)$."))],
             (f"$y$ өндөрт хагас бөмбөрцгийн огтлол $\\pi({R}^2 - y^2)$, конусын огтлол $\\pi y^2$. ${R*R} - y^2 = {m}y^2$, $y^2 = {rat(y*y)}$, $y = {rat(y)}$.", f"At height $y$ the section of the hemisphere is $\\pi({R}^2 - y^2)$ and that of the cone is $\\pi y^2$. ${R*R} - y^2 = {m}y^2$, $y^2 = {rat(y*y)}$, $y = {rat(y)}$."),
             ("Конусын өндөр радиустайгаа тэнцүү тул $y$ өндөрт огтлолынх нь радиус $y$ байна.", "The cone is as tall as its radius, so at height $y$ its section has radius $y$."), [f"Eq({R}**2-{S(y)}**2, {m}*{S(y)}**2)"],
             fig=fig(pts, [seg("a", "b"), arc("O", R, 0, 180), seg("V", "C"), seg("V", "D"), seg("C", "D"), seg("L", "M", dashed=True, color="accent"), seg("c", "d")], [("c", "d", "y", -1)], h=130))


@D_.kind("figure", 3, [(6, 9), (10, 5), (9, 12)])
def _(R, h):
    v, full = Q(h * h) * (R - Q(h, 3)), Q(4 * R ** 3, 3)
    f = v / full
    d = h - R
    pts = {"O": (0, 0), "A": (-1.7 * R, d), "B": (1.7 * R, d), "a": (-1.7 * R, -1.25 * R), "b": (1.7 * R, -1.25 * R), "K": (0, d), "L": (0, -R)}
    cut = f"\\left({R} - {rat(Q(h, 3))}\\right)" if h % 3 == 0 else f"\\left({R} - {F(h, 3)}\\right)"
    return P(f"${R}$ см радиустай бөмбөг усанд хөвнө. Түүний доод цэг усны гадаргуугаас ${h}$ см доор байна. Бөмбөгийн эзэлхүүний ямар хэсэг усанд живсэн бэ? {CAP[0]} Хариуг бутархайгаар бичээрэй.", f"A ball of radius ${R}$ cm floats in water. Its lowest point is ${h}$ cm below the surface of the water. What fraction of the ball's volume is under water? {CAP[1]} Write the answer as a fraction.",
             n(f), [(n(Q(h, 2 * R)), "linear", ("Гүн ба диаметрийн харьцааг авчээ. Бөмбөгийн огтлол өндрөөс хамаарч өөрчлөгдөнө.", "The depth was divided by the diameter. The sections of a ball change with height.")), (n(1 - f), "other-part", ("Энэ нь усан дээр гарсан хэсэг.", "That is the part above the water.")), (n(Q(h, 2 * R) ** 3), "cube", ("Сегмент бүтэн бөмбөгтэй төстэй биш тул уртын харьцааг куб зэрэгт дэвшүүлж болохгүй.", "The cap is not similar to the whole ball, so the ratio of lengths cannot be cubed."))],
             (f"Живсэн хэсэг $\\pi \\cdot {h}^2 \\cdot {cut} = {pi_(v)}$. Бүтэн бөмбөг $\\frac{{4}}{{3}}\\pi \\cdot {R}^3 = {pi_(full)}$. Харьцаа нь ${rat(f)}$.", f"The part under water is $\\pi \\cdot {h}^2 \\cdot {cut} = {pi_(v)}$. The whole ball is $\\frac{{4}}{{3}}\\pi \\cdot {R}^3 = {pi_(full)}$. The ratio is ${rat(f)}$."),
             (f"Живсэн хэсэг нь ${h}$ см өндөртэй сегмент.", f"The part under water is a cap ${h}$ cm high."), [f"Eq({h}**2*({R}-Rational({h},3))/(Rational(4,3)*{R}**3), {S(f)})", f"Eq(integrate({R}**2-(x-{R})**2, (x, 0, {h})), {S(v)})"],
             fig=fig(pts, [polygon("a", "b", "B", "A", fill=True), seg("A", "B"), circle("O", R), seg("K", "L", dashed=True)], [("K", "L", h, -1)], h=170))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Куб, призм ба бөмбөрцөг", "Cubes, prisms and spheres"),
         ("Бөмбөрцөг талс, ирмэг, оройн алинд нь хүрч байгааг тогтоогоорой.", "Decide whether the sphere touches faces, edges or corners."),
         ("Куб, призмд багтсан ба тэдгээрийг багтаасан бөмбөрцгийн радиусыг олох.", "Find the radius of a sphere in or around a cube or a prism."),
         ("Талсыг шүргэвэл төвөөс талс хүртэлх зай $R$. Оройг дайрвал төвөөс орой хүртэлх зай $R$. $a$ ирмэгтэй кубын огторгуйн диагональ $a\\sqrt{3}$.", "Let $R$ be the radius. If the sphere touches a face, the distance from the centre to the face is $R$. If it passes through a corner, the distance to the corner is $R$. A cube with edge $a$ has space diagonal $a\\sqrt{3}$."))


@E.kind("figure", 1, [((3, 2, 1), 4), ((4, 3, 1), 6), ((2, 2, 2), 3)])
def _(g, d):
    a, b, c = g
    V, N = a * b * c * d ** 3, a * b * c
    pts = {"A": (0, 0), "B": (a * d, 0), "C": (a * d, b * d), "D": (0, b * d), **{f"c{i}{j}": ((i + .5) * d, (j + .5) * d) for i in range(a) for j in range(b)}}
    layer = (("нэг үеэр", "one layer"), ("хоёр үеэр", "two layers"))[c - 1]
    return P(f"Ижил ${N}$ бөмбөгийг тэгш өнцөгт хайрцагт {layer[0]} савлажээ. Зурагт дээрээс нь харсан байдлыг үзүүлэв. Хөрш бөмбөгүүд бие биедээ, захынх нь хананд хүрнэ. Дээд, доод талдаа бөмбөгүүд таг ба ёроолд хүрнэ. Хайрцгийн эзэлхүүн ${V}$ см³. Бөмбөгүүдийн нийт эзэлхүүнийг олоорой. {PI[0]}", f"${N}$ equal balls are packed in a rectangular box in {layer[1]}. The figure shows them from above. Neighbouring balls touch, the outer ones touch the walls, and the balls reach the bottom and the lid. The volume of the box is ${V}$ cm³. Find the total volume of the balls. {PI[1]}",
             un(p_(Q(V, 6)), "cm³"), [(un(p_(Q(V, 4)), "cm³"), "flat-ratio", ("Энэ нь квадратад багтсан дугуйн харьцаа. Бөмбөг ба кубын харьцаа өөр.", "That is the ratio of a disc in a square. A ball in a cube has another ratio.")), (un(p_(Q(V, 6 * N)), "cm³"), "one-ball", ("Энэ нь нэг бөмбөгийн эзэлхүүн.", "That is the volume of one ball.")), (un(p_(Q(4 * V, 3)), "cm³"), "diameter", ("Радиусын оронд диаметрийг авчээ. Бөмбөгүүд хайрцгаас их эзэлхүүнтэй байж чадахгүй.", "The diameter was used as the radius. The balls cannot take more room than the box."))],
             (f"Бөмбөг бүр нэг кубд багтана. Кубын эзэлхүүн ${V} : {N} = {d**3}$ см³, ирмэг ${d}$ см, радиус ${rat(Q(d, 2))}$ см. Нэг бөмбөг ${pi_(Q(d**3, 6))}$ см³, нийт ${N} \\cdot {pi_(Q(d**3, 6))} = {pi_(Q(V, 6))}$ см³. Энэ нь хайрцгийн яг $\\frac{{\\pi}}{{6}}$ хэсэг.", f"Each ball sits in a cube of its own. The volume of that cube is ${V} : {N} = {d**3}$ cm³, its edge is ${d}$ cm and the radius ${rat(Q(d, 2))}$ cm. One ball is ${pi_(Q(d**3, 6))}$ cm³, all of them ${N} \\cdot {pi_(Q(d**3, 6))} = {pi_(Q(V, 6))}$ cm³. This is exactly $\\frac{{\\pi}}{{6}}$ of the box."),
             (f"Хайрцгийг тэнцүү ${N}$ куб болгон хуваагаарай.", f"Split the box into ${N}$ equal cubes."), [f"Eq({N}*Rational(4,3)*pi*Rational({d},2)**3, {S(Q(V, 6))}*pi)", f"Eq({N}*{d}**3, {V})"],
             fig=fig(pts, [*rect("A", "B", "C", "D"), *[circle(f"c{i}{j}", Q(d, 2)) for i in range(a) for j in range(b)]], h=150))


@E.kind("find-the-mistake", 2, [(2, ("Билгүүн", "Bilguun")), (4, ("Номин", "Nomin")), (5, ("Хулан", "Khulan"))])
def _(k, who):
    a = 2 * k
    return P(f"Куб ${sr(k, 3)}$ радиустай бөмбөрцөгт багтжээ. {who[0]} кубын ирмэгийг $a$, бөмбөрцгийн радиусыг $R$ гээд $a\\sqrt{{2}} = 2R$ тэнцэтгэлээс $a = {sr(k, 6)}$ гэж олов. Алдааг засаж, кубын зөв ирмэгийг олоорой.", f"A cube is inscribed in a sphere of radius ${sr(k, 3)}$. {who[1]} called the edge of the cube $a$ and the radius of the sphere $R$, wrote $a\\sqrt{{2}} = 2R$ and found $a = {sr(k, 6)}$. Correct the mistake and find the correct edge of the cube.",
             n(a), [(s_(k, 6), "student", ("$a\\sqrt{2}$ нь талсын диагональ. Тэр төвийг дайрахгүй тул диаметр биш.", "$a\\sqrt{2}$ is the diagonal of a face. It does not go through the centre, so it is not a diameter.")), (s_(2 * k, 3), "other-ball", ("Ирмэгийг диаметртэй тэнцүүлжээ. Энэ нь бөмбөрцөг кубд багтсан үеийн тэнцэтгэл.", "The edge was set equal to the diameter. That holds for a sphere inside the cube.")), (n(k), "diameter", ("Огторгуйн диагоналийг радиустай тэнцүүлжээ. Тэр нь диаметр.", "The space diagonal was set equal to the radius. It is the diameter."))],
             (f"Кубын эсрэг хоёр оройг холбосон огторгуйн диагональ нь диаметр: $a\\sqrt{{3}} = 2R = {sr(2*k, 3)}$. $a = {a}$.", f"The space diagonal, which joins two opposite corners of the cube, is a diameter: $a\\sqrt{{3}} = 2R = {sr(2*k, 3)}$. $a = {a}$."),
             ("Кубын аль диагональ бөмбөрцгийн төвийг дайрах вэ?", "Which diagonal of the cube goes through the centre of the sphere?"), [f"Eq({a}*sqrt(3), 2*{k}*sqrt(3))"])


@E.kind("figure", 2, [4, 6, 10])
def _(a):
    m = Q(a, 2)
    pts = {"O": (0, 0), "A": (-m, -m), "B": (m, -m), "C": (m, m), "D": (-m, m)}
    return P(f"Бөмбөрцөг ${a}$ ирмэгтэй кубын бүх $12$ ирмэгийг шүргэнэ. Зурагт төвийг дайрсан, нэг талстай параллель огтлолыг үзүүлэв. Бөмбөрцгийн гадаргуугийн талбайг олоорой. {PI[0]}", f"A sphere touches all $12$ edges of a cube with edge ${a}$. The figure shows the section through the centre parallel to one face. Find the surface area of the sphere. {PI[1]}",
             p_(2 * a * a), [(p_(a * a), "other-ball", ("Энэ нь талсуудыг шүргэсэн, кубд багтсан бөмбөрцгийн гадаргуу.", "That is the surface of the sphere inside the cube, which touches the faces.")), (p_(3 * a * a), "other-ball", ("Энэ нь кубын оройнуудыг дайрсан бөмбөрцгийн гадаргуу.", "That is the surface of the sphere through the corners of the cube.")), (p_(8 * a * a), "diameter", ("Талсын диагоналийг радиус болгожээ. Тэр нь диаметр.", "The diagonal of a face was used as the radius. It is the diameter."))],
             (f"Бөмбөрцөг ирмэгийг дундаж цэгт нь шүргэнэ. Эсрэг хоёр ирмэгийн хоорондох зай нь талсын диагональтай тэнцүү. $R$ радиусын хувьд $2R = {sr(a, 2)}$, $R^2 = {rat(Q(a*a, 2))}$. $S = 4\\pi R^2 = {2*a*a}\\pi$.", f"The sphere touches each edge at its midpoint. Two opposite edges are as far apart as the diagonal of a face. For the radius $R$, $2R = {sr(a, 2)}$ and $R^2 = {rat(Q(a*a, 2))}$. $S = 4\\pi R^2 = {2*a*a}\\pi$."),
             ("Энэ огтлолд босоо дөрвөн ирмэг квадратын дөрвөн орой болж харагдана.", "In this section the four upright edges look like the four corners of the square."), [f"Eq(4*pi*(sqrt(2*Rational({a},2)**2))**2, {2*a*a}*pi)"],
             fig=fig(pts, [*rect("A", "B", "C", "D"), circle("O", a / sqrt(2), color="accent")], [("A", "B", a, 1)], h=170))


@E.kind("multi-step", 2, [54, 96, 150])
def _(s):
    a = isq(Q(s, 6))
    return P(f"Гадаргуугийн талбай нь ${s}$ байх кубд бөмбөрцөг багтсан, тэр бөмбөрцөгт жижиг куб багтжээ. Жижиг кубын гадаргуугийн талбайг олоорой.", f"A sphere is inscribed in a cube with surface area ${s}$, and a smaller cube is inscribed in that sphere. Find the surface area of the smaller cube.",
             n(Q(s, 3)), [(n(Q(s, 2)), "flat-ratio", ("Хавтгай дээрх квадрат, тойрог, квадратын харьцааг хэрэглэжээ. Кубын хувьд огторгуйн диагональ диаметр болно.", "That is the ratio for a square, a circle and a square in a plane. For the cube the space diagonal is the diameter.")), (n(Q(s, 9)), "squared-twice", ("Ирмэгийн харьцааны квадрат нь $\\frac{1}{3}$. Дахин квадрат зэрэгт дэвшүүлжээ.", "The square of the ratio of the edges is $\\frac{1}{3}$. It was squared once more.")), (s_(Q(s, 3), 3), "length-ratio", ("Ирмэгийн харьцааг гадаргууд шууд хэрэглэжээ. Түүнийг квадрат зэрэгт дэвшүүлнэ.", "The ratio of the edges was used for the surfaces. It has to be squared."))],
             (f"Том кубын ирмэгийг $a$, жижгийнхийг $b$ гэе. Бөмбөрцгийн диаметр $a$. Жижиг кубын огторгуйн диагональ $b\\sqrt{{3}} = a$ тул $b^2 = \\frac{{a^2}}{{3}}$. Гадаргуу $6b^2 = \\frac{{6a^2}}{{3}} = {s} : 3 = {rat(Q(s, 3))}$.", f"Let the edge of the large cube be $a$ and of the small one $b$. The sphere has diameter $a$. The space diagonal of the small cube is $b\\sqrt{{3}} = a$, so $b^2 = \\frac{{a^2}}{{3}}$. Its surface is $6b^2 = \\frac{{6a^2}}{{3}} = {s} : 3 = {rat(Q(s, 3))}$."),
             ("Бөмбөрцгийн диаметр нь нэг кубын ирмэг, нөгөө кубын огторгуйн диагональ.", "The diameter of the sphere is the edge of one cube and the space diagonal of the other."), [f"Eq(6*({S(a)}/sqrt(3))**2, Rational({s},3))"])


@E.kind("figure", 3, [(3, 2), (12, 2), (15, 22)])
def _(a, h):
    R2 = Q(a * a, 3) + Q(h * h, 4)
    R = isq(R2)
    p3, f3 = prism3(3, a, h)
    p3["K"] = (0, 0, h / 2)
    k = 24 / max(a, h)
    for v in "Ab":
        same(sum((x - y) ** 2 for x, y in zip(p3["K"], p3[v])), R2)
    f = big3(p3, f3, {("A", "B"): a, ("A", "a"): h}, k, letters={"K": "O"}, extra=[seg("O", "o", dashed=True), seg("K", "A", dashed=True, color="accent")], height=190)
    return P(f"Зөв гурвалжин призмийн суурийн тал ${a}$, өндөр ${h}$. Призмийн зургаан оройг дайрсан бөмбөрцгийн $O$ төв нь хоёр суурийн төвийг холбосон хэрчмийн дундаж цэг. Бөмбөрцгийн радиусыг олоорой.", f"A regular triangular prism has base side ${a}$ and height ${h}$. The centre $O$ of the sphere through its six corners is the midpoint of the segment that joins the centres of the bases. Find the radius of the sphere.",
             n(R), [(s_(1, Q(a * a, 3) + h * h), "whole-height", ("Өндрийн хагасыг биш, бүтэн өндрийг авчээ.", "The whole height was used instead of half of it.")), (s_(1, Q(a * a, 4) + Q(h * h, 4)), "half-side", ("Суурийн төвөөс орой хүртэлх зайн оронд талын хагасыг авчээ.", "Half a side was used in place of the distance from the centre of the base to a corner.")), (s_(1, Q(a * a, 3)), "base-only", ("Энэ нь зөвхөн суурийг багтаасан тойргийн радиус.", "That is only the radius of the circle around the base."))],
             (f"Суурийг багтаасан тойргийн радиус $\\frac{{{a}}}{{\\sqrt{{3}}}}$, өндрийн хагас ${rat(Q(h, 2))}$. $R$ радиусын хувьд $R^2 = \\frac{{{a}^2}}{{3}} + {rat(Q(h, 2))}^2 = {rat(R2)}$, $R = {rat(R)}$.", f"The circle around the base has radius $\\frac{{{a}}}{{\\sqrt{{3}}}}$ and half the height is ${rat(Q(h, 2))}$. For the radius $R$, $R^2 = \\frac{{{a}^2}}{{3}} + {rat(Q(h, 2))}^2 = {rat(R2)}$, so $R = {rat(R)}$."),
             ("Бөмбөрцгийн төв, суурийн төв, суурийн нэг орой тэгш өнцөгт гурвалжин үүсгэнэ.", "The centre of the sphere, the centre of the base and one corner of the base make a right triangle."), [f"Eq(sqrt(({a}/sqrt(3))**2+Rational({h},2)**2), {S(R)})"], fig=f)


@E.kind("figure", 3, [4, 6, 10])
def _(a):
    w = a / sqrt(2)
    R = sqrt(a * a + w * w)
    same(R, a * sqrt(6) / 2)
    pts = {"O": (0, 0), "L": (-R, 0), "M": (R, 0), "A": (-w, 0), "B": (w, 0), "C": (w, a), "D": (-w, a)}
    return P(f"${a}$ ирмэгтэй кубын доод талс хагас бөмбөрцгийн хавтгай дугуй дээр, дээд дөрвөн орой нь муруй гадаргуу дээр байна. Зурагт кубын эсрэг хоёр босоо ирмэгийг дайрсан огтлолыг үзүүлэв. Хагас бөмбөрцгийн радиусыг олоорой. {ROOT[0]}", f"The bottom face of a cube with edge ${a}$ lies on the flat disc of a hemisphere, and its four upper corners lie on the curved surface. The figure shows the section through two opposite upright edges of the cube. Find the radius of the hemisphere. {ROOT[1]}",
             s_(Q(a, 2), 6), [(s_(Q(a, 2), 5), "half-side", ("Суурийн төвөөс талын дундаж цэг хүртэлх зайг авчээ. Орой хүртэлх зай нь диагоналийн хагас.", "The distance from the centre of the base to the middle of a side was used. The corner is half a diagonal away.")), (s_(Q(a, 2), 3), "other-ball", ("Энэ нь кубыг багтаасан бүтэн бөмбөрцгийн радиус.", "That is the radius of a whole sphere around the cube.")), (s_(a, 3), "whole-diagonal", ("Суурийн диагоналийн хагасыг биш, бүтнийг нь авчээ.", "The whole diagonal of the base was used instead of half of it."))],
             (f"Суурийн диагоналийн хагас ${sr(Q(a, 2), 2)}$, өндөр ${a}$. $R$ радиусын хувьд $R^2 = {rat(Q(a*a, 2))} + {a*a} = {rat(Q(3*a*a, 2))}$, $R = {sr(Q(a, 2), 6)}$.", f"Half the diagonal of the base is ${sr(Q(a, 2), 2)}$ and the height is ${a}$. For the radius $R$, $R^2 = {rat(Q(a*a, 2))} + {a*a} = {rat(Q(3*a*a, 2))}$, so $R = {sr(Q(a, 2), 6)}$."),
             ("Хагас бөмбөрцгийн төв нь кубын доод талсын төвтэй давхцана.", "The centre of the hemisphere is also the centre of the bottom face of the cube."), [f"Eq(simplify(sqrt({a}**2+(Rational({a},2)*sqrt(2))**2) - Rational({a},2)*sqrt(6)), 0)"],
             fig=fig(pts, [arc("O", R, 0, 180), seg("L", "M"), *[seg(p, q, color="accent") for p, q in ("BC", "CD", "DA")]], [("A", "D", a, -1)], show="O", h=150))


# ---------------------------------------------------------------- F
F_ = Part("F", 3, ("Цилиндр, конус ба бөмбөрцөг", "Cylinders, cones and spheres"),
          ("Тэнхлэг огтлолыг зурж, хавтгай дүрсийн бодлого болгоорой.", "Draw the axial section and turn it into a flat problem."),
          ("Цилиндр, конус, огтлогдсон конуст багтсан ба тэдгээрийг багтаасан бөмбөрцгийг тэнхлэг огтлолоор бодох.", "Solve problems on spheres in and around cylinders, cones and frustums with the axial section."),
          ("Тэнхлэг огтлолд бөмбөрцөг их тойрог, цилиндр тэгш өнцөгт, конус адил хажуут гурвалжин болж харагдана.", "In the axial section the sphere is a great circle, the cylinder a rectangle and the cone an isosceles triangle."))


@F_.kind("find-the-mistake", 1, [(10, 6, 8, ("Ануужин", "Anujin")), (13, 5, 12, ("Тэнгис", "Tengis")), (17, 8, 15, ("Марал", "Maral"))])
def _(R, r, k, who):
    same(R * R - r * r, k * k)
    pts = {"O": (0, 0), "A": (-r, -k), "B": (r, -k), "C": (r, k), "D": (-r, k), "K": (0, k)}
    return P(f"${R}$ радиустай бөмбөрцөгт ${r}$ радиустай цилиндр багтжээ. {who[0]} цилиндрийн өндрийг $h = \\sqrt{{{R}^2 - {r}^2}} = {k}$ гэж олов. Алдааг засаж, зөв өндрийг олоорой.", f"A cylinder of radius ${r}$ is inscribed in a sphere of radius ${R}$. {who[1]} found its height as $h = \\sqrt{{{R}^2 - {r}^2}} = {k}$. Correct the mistake and find the correct height.",
             n(2 * k), [(n(k), "student", ("Энэ нь төвөөс нэг суурь хүртэлх зай, өөрөөр хэлбэл өндрийн хагас.", "That is the distance from the centre to one base, which is half the height.")), (n(2 * R), "diameter-as-height", ("Цилиндрийн өндөр диаметртэй тэнцэхгүй. Диаметр нь тэнхлэг огтлолын диагональ.", "The height is not the diameter. The diameter is the diagonal of the axial section.")), (s_(2, R * R + r * r), "added")],
             (f"$\\sqrt{{{R}^2 - {r}^2}} = {k}$ нь бөмбөрцгийн төвөөс суурь хүртэлх зай. Төв нь өндрийн дунд байна: $h = 2 \\cdot {k} = {2*k}$.", f"$\\sqrt{{{R}^2 - {r}^2}} = {k}$ is the distance from the centre of the sphere to a base. The centre is at the middle of the height: $h = 2 \\cdot {k} = {2*k}$."),
             (f"Гипотенуз нь ${R}$, нэг катет нь ${r}$ байх гурвалжны нөгөө катет цилиндрийн ямар хэсэг вэ?", f"In the right triangle with hypotenuse ${R}$ and one leg ${r}$, what part of the cylinder is the other leg?"), [f"Eq((2*{r})**2+{2*k}**2, (2*{R})**2)"],
             fig=fig(pts, [circle("O", R), *rect("A", "B", "C", "D"), seg("O", "C", dashed=True), seg("O", "K", dashed=True)], [("O", "C", R, -1, 0.35), ("K", "C", r, -1, 0.4)], show="O", h=190))


@F_.kind("figure", 2, [100, 64, 36])
def _(s):
    R2 = Q(s, 4)
    m = sqrt(R2 / 2)
    pts = {"O": (0, 0), "A": (-m, -m), "B": (m, -m), "C": (m, m), "D": (-m, m)}
    return P(f"Гадаргуугийн талбай нь ${s}\\pi$ байх бөмбөрцөгт тэнхлэг огтлол нь квадрат байх цилиндр багтжээ. Цилиндрийн хажуу гадаргуугийн талбайг олоорой. {PI[0]}", f"A cylinder whose axial section is a square is inscribed in a sphere with surface area ${s}\\pi$. Find the area of the curved surface of the cylinder. {PI[1]}",
             p_(Q(s, 2)), [(p_(s), "other-ball", ("Хажуу гадаргууг бөмбөрцгийн гадаргуутай тэнцүүлжээ. Энэ нь бөмбөрцөг цилиндрт багтсан үед л үнэн. Энд цилиндр бөмбөрцөгт багтсан.", "The curved surface was set equal to the surface of the sphere. That is true only when the sphere is inside the cylinder. Here the cylinder is inside the sphere.")), (p_(Q(3 * s, 4)), "bases-added", ("Хоёр суурийг бас нэмжээ. Зөвхөн хажуу гадаргууг асуусан.", "The two bases were added as well. Only the curved surface is asked for.")), (p_(Q(s, 4)), "half", ("Тойргийн уртын $2\\pi r$ томьёоны $2$ гэсэн үржүүлэгчийг орхижээ.", "The factor $2$ in the circumference $2\\pi r$ was left out."))],
             (f"$4\\pi R^2 = {s}\\pi$, $R^2 = {rat(R2)}$. Цилиндрийн радиус $r$ бол квадратын тал $2r$, диагональ $2R$: $(2r)^2 + (2r)^2 = 4R^2$, $r^2 = \\frac{{R^2}}{{2}}$. Хажуу гадаргуу $2\\pi r \\cdot 2r = 4\\pi r^2 = 2\\pi R^2 = {pi_(Q(s, 2))}$.", f"$4\\pi R^2 = {s}\\pi$, $R^2 = {rat(R2)}$. If the cylinder has radius $r$, the side of the square is $2r$ and its diagonal is $2R$: $(2r)^2 + (2r)^2 = 4R^2$, $r^2 = \\frac{{R^2}}{{2}}$. The curved surface is $2\\pi r \\cdot 2r = 4\\pi r^2 = 2\\pi R^2 = {pi_(Q(s, 2))}$."),
             ("Хажуу гадаргууг цилиндрийн радиусын квадратаар бичиж болно. Радиусыг өөрийг нь олох шаардлагагүй.", "The curved surface can be written with the square of the cylinder's radius. There is no need to find the radius itself."), [f"Eq(2*pi*sqrt({S(R2)}/2)*2*sqrt({S(R2)}/2), {S(Q(s, 2))}*pi)"],
             fig=fig(pts, [circle("O", sqrt(R2)), *rect("A", "B", "C", "D")], h=160))


@F_.kind("figure", 2, [(4, 8, 5), (12, 18, 13), (6, 2, 10)])
def _(r, h, R):
    same(Q(r * r + h * h, 2 * h), R)
    pts = {"O": (0, h - R), "T": (0, h), "A": (-r, 0), "B": (r, 0), "K": (0, 0)}
    return P(f"Суурийн радиус нь ${r}$, өндөр нь ${h}$ байх конусын орой ба суурийн тойрог бөмбөрцөг дээр оршино. Зурагт тэнхлэг огтлолыг үзүүлэв. Бөмбөрцгийн радиусыг олоорой.", f"A cone has base radius ${r}$ and height ${h}$. Its tip and the circle of its base lie on a sphere. The figure shows the axial section. Find the radius of the sphere.",
             n(R), [(s_(1, Q(r * r) + Q(h * h, 4)), "middle", ("Бөмбөрцгийн төвийг конусын өндрийн дунд авчээ. Тэр цэг орой ба суурийн тойргоос тэнцүү зайд биш.", "The centre was placed at the middle of the cone's height. That point is not equally far from the tip and the circle of the base.")), (n(Q(h, 2)), "height-as-diameter", ("Конусын өндрийг диаметр болгожээ.", "The height of the cone was used as a diameter.")), (n(2 * R), "diameter", ("Энэ нь диаметр.", "That is the diameter."))],
             (f"Бөмбөрцгийн радиус $R$ бол төвөөс суурь хүртэлх зай $|{h} - R|$. Иймд $R^2 = {r}^2 + ({h} - R)^2$. Хаалт нээвэл ${2*h}R = {r*r} + {h*h} = {r*r+h*h}$, $R = {R}$.", f"If the sphere has radius $R$, its centre is $|{h} - R|$ from the base. So $R^2 = {r}^2 + ({h} - R)^2$. Opening the brackets gives ${2*h}R = {r*r} + {h*h} = {r*r+h*h}$, $R = {R}$."),
             ("Төвөөс конусын суурь хүртэлх зайг үл мэдэгдэх радиусаар илэрхийлээрэй.", "Write the distance from the centre to the base of the cone with the unknown radius."), [f"Eq({R}**2, {r}**2+({h}-{R})**2)"],
             fig=fig(pts, [circle("O", R), seg("A", "B"), seg("A", "T"), seg("B", "T"), seg("T", "K", dashed=True)], [("T", "K", h, 1, 0.55 if h > r else 0.6), ("K", "B", r, -1)], h=190))


@F_.kind("figure", 3, [(6, 8, 10), (8, 6, 10), (15, 20, 25)])
def _(p, h, l):
    same(p * p + h * h, l * l)
    x, ball = Q(p * (l - p), l), Q(p * h, l + p)
    y = Q(h * p, l)  # height of the contact circle
    same(x * x + (y - ball) ** 2, ball ** 2)
    pts = {"I": (0, ball), "T": (0, h), "A": (-p, 0), "B": (p, 0), "K": (0, 0), "C": (x, y), "D": (-x, y)}
    return P(f"Суурийн радиус нь ${p}$, өндөр нь ${h}$ байх конуст бөмбөрцөг багтжээ. Бөмбөрцөг конусын хажуу гадаргууг тойргоор шүргэнэ. Зурагт тэнхлэг огтлолыг үзүүлэв. Шүргэлтийн тойргийн радиусыг олоорой.", f"A sphere is inscribed in a cone with base radius ${p}$ and height ${h}$. It touches the curved surface of the cone along a circle. The figure shows the axial section. Find the radius of this circle of contact.",
             n(x), [(n(ball), "other-ball", ("Энэ нь бөмбөрцгийн радиус. Шүргэлтийн тойрог түүнээс бага.", "That is the radius of the sphere. The circle of contact is smaller.")), (n(l - p), "slant", ("Энэ нь конусын оройгоос шүргэлтийн цэг хүртэл байгуулагчийн дагуу хэмжсэн зай.", "That is the distance from the tip of the cone to a point of contact, along the slant height.")), (n(Q(p * p, l)), "other-part", ("Байгуулагчийн нөгөө хэсгийг хэрэглэжээ. Орой талын хэсгийг авна.", "The other part of the slant height was used. Take the part at the tip."))],
             (f"Байгуулагч $\\sqrt{{{p}^2 + {h}^2}} = {l}$. Нэг цэгээс татсан шүргэгчид тэнцүү тул байгуулагчийн суурь талын хэсэг ${p}$, орой талын хэсэг ${l} - {p} = {l-p}$. Радиусыг $x$ гэвэл төстэй гурвалжнаас $\\frac{{x}}{{{p}}} = \\frac{{{l-p}}}{{{l}}}$, $x = {rat(x)}$.", f"The slant height is $\\sqrt{{{p}^2 + {h}^2}} = {l}$. Tangents from one point are equal, so the part of the slant height at the base is ${p}$ and the part at the tip is ${l} - {p} = {l-p}$. Let the radius be $x$. By similar triangles $\\frac{{x}}{{{p}}} = \\frac{{{l-p}}}{{{l}}}$, $x = {rat(x)}$."),
             ("Суурийн тойрог дээрх цэгээс бөмбөрцөгт татсан хоёр шүргэгчийг жишээрэй.", "Compare the two tangents to the sphere from a point on the circle of the base."), [f"Eq({p}*({l}-{p})/Integer({l}), {S(x)})", f"Eq({S(ball)}*{h}/{l}, {S(x)})"],
             fig=fig(pts, [seg("A", "B"), seg("A", "T"), seg("B", "T"), circle("I", ball), seg("D", "C", color="accent")], [("K", "B", p, -1)], h=190))


@F_.kind("modelling", 2, [(5, 4, 12), (10, 6, 20), (13, 12, 9)])
def _(R, r, H):
    k = isq(R * R - r * r)
    assert R - k < H
    x = H + k + R
    pts = {"O": (0, H + k), "A": (-r, 0), "B": (r, 0), "C": (r, H), "D": (-r, H), "L": (-1.3 * R, 0), "M": (1.3 * R, 0)}
    return P(f"${R}$ см радиустай бөмбөг цилиндр савны амсар дээр тогтжээ. Савны радиус ${r}$ см, өндөр ${H}$ см. Ширээнээс бөмбөгийн хамгийн дээд цэг хүртэл хэдэн см вэ? Савны зузааныг тооцохгүй.", f"A ball of radius ${R}$ cm rests on the rim of a cylindrical jar. The radius of the jar is ${r}$ cm and its height is ${H}$ cm. How many cm is the highest point of the ball above the table? Ignore the thickness of the jar.",
             un(n(x), "cm"), [(un(n(H + 2 * R), "cm"), "sits-on-top", ("Бөмбөгийн доод хэсэг савны дотор орохыг тооцоогүй байна.", "The lowest part of the ball dips into the jar. That was not taken into account.")), (un(n(H + R), "cm"), "centre-at-rim", ("Бөмбөгийн төвийг амсрын түвшинд байгаа гэж үзжээ.", "This puts the centre of the ball at the level of the rim.")), (un(n(H + k), "cm"), "halfway", ("Энэ нь бөмбөгийн төв хүртэлх өндөр.", "That is the height of the centre of the ball."))],
             (f"Амсар бөмбөгт ${r}$ см радиустай тойргоор хүрнэ. Төвөөс амсрын хавтгай хүртэл $\\sqrt{{{R}^2 - {r}^2}} = {rat(k)}$. Өндөр ${H} + {rat(k)} + {R} = {rat(x)}$ см.", f"The rim touches the ball along a circle of radius ${r}$ cm. The centre is $\\sqrt{{{R}^2 - {r}^2}} = {rat(k)}$ above the plane of the rim. The height is ${H} + {rat(k)} + {R} = {rat(x)}$ cm."),
             ("Савны амсрын хавтгай бөмбөгийг төвөөс нь ямар зайд огтлох вэ?", "How far from the centre does the plane of the rim cut the ball?"), [f"Eq({H}+sqrt({R}**2-{r}**2)+{R}, {S(x)})"],
             fig=fig(pts, [seg("L", "M"), seg("D", "A"), seg("B", "C"), circle("O", R)], [("B", "C", H, -1, 0.4)], show="O", h=200))


@F_.kind("figure", 3, [(4, 9, 6), (2, 8, 4), (1, 9, 3)])
def _(a, b, r):
    same(a * b, r * r)
    same(sqrt((b - a) ** 2 + 4 * r * r), a + b)
    pts = {"I": (0, r), "A": (-b, 0), "B": (b, 0), "C": (a, 2 * r), "D": (-a, 2 * r), "K": (0, 0), "L": (0, 2 * r)}
    return P(f"Огтлогдсон конусын суурийн радиусууд ${a}$ ба ${b}$. Түүнд багтсан бөмбөрцөг хоёр суурь ба хажуу гадаргууг шүргэнэ. Зурагт тэнхлэг огтлолыг үзүүлэв. Бөмбөрцгийн радиусыг олоорой.", f"The bases of a frustum of a cone have radii ${a}$ and ${b}$. A sphere inside it touches both bases and the curved surface. The figure shows the axial section. Find the radius of the sphere.",
             n(r), [(n(2 * r), "diameter", ("Энэ нь огтлогдсон конусын өндөр, өөрөөр хэлбэл бөмбөрцгийн диаметр.", "That is the height of the frustum, which is the diameter of the sphere.")), (n(Q(a + b, 2)), "mean", ("Радиусуудын дунджийг авчээ. Байгуулагчийг шүргэгчдийн уртаар бичээрэй.", "The mean of the radii was used. Write the slant height with the lengths of tangents.")), (n(b - a), "difference", ("Энэ нь радиусуудын ялгавар.", "That is the difference of the radii."))],
             (f"Нэг цэгээс татсан шүргэгчид тэнцүү тул байгуулагч $\\ell = {a} + {b} = {a+b}$. Өндөр $\\sqrt{{{a+b}^2 - ({b} - {a})^2}} = {2*r}$. Энэ нь диаметр тул $r = {r}$.", f"Tangents from one point are equal, so the slant height is $\\ell = {a} + {b} = {a+b}$. The height is $\\sqrt{{{a+b}^2 - ({b} - {a})^2}} = {2*r}$. This is the diameter, so $r = {r}$."),
             ("Огтлолын оройнуудаас тойрогт татсан шүргэгчийн уртуудыг тэмдэглээрэй.", "Mark the lengths of the tangents to the circle from the corners of the section."), [f"Eq(sqrt(({a}+{b})**2-({b}-{a})**2)/2, {r})"],
             fig=fig(pts, [*rect("A", "B", "C", "D"), circle("I", r, color="accent"), seg("K", "L", dashed=True)], [("K", "B", b, -1), ("L", "C", a, 1)], h=160))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Пирамид ба бөмбөрцөг", "Pyramids and spheres"),
         ("Төв нь юунаас тэнцүү зайд байх ёстойг бодоорой: талсаас уу, оройгоос уу?", "Ask what the centre is equally far from: the faces or the corners?"),
         ("Пирамидад багтсан ба пирамидыг багтаасан бөмбөрцгийн радиусыг олох.", "Find the radius of the sphere in or around a pyramid."),
         ("Багтсан бөмбөрцгийн радиус $r$ бол пирамидын эзэлхүүн $V = \\frac{1}{3}S r$, энд $S$ нь бүтэн гадаргуу. Зөв пирамидын багтсан ба багтаасан бөмбөрцгийн төв өндрийн шулуун дээр оршино.",
          "If the inscribed sphere has radius $r$, the volume of the pyramid is $V = \\frac{1}{3}S r$, where $S$ is its total surface. In a regular pyramid the centres of both spheres lie on the line of the height."))
NAMES = {3: ("гурвалжин", "triangular"), 4: ("дөрвөн өнцөгт", "quadrilateral"), 6: ("зургаан өнцөгт", "hexagonal")}


def pyr(k, side, h, labels, letters, extra=()):
    """A regular pyramid drawn at one size. letters: the kit's ids; its top S is shown as T, as in the lessons."""
    p, f = pyramid3(k, side, h)
    z = 24 / max(float(side), float(h))
    return big3(p, f, labels, z, letters={i: "T" if i == "S" else i for i in letters}, extra=extra, height=200)


@G.kind("reverse", 2, [(6, 5, 4), (10, 13, 12), (16, 10, 6)])
def _(a, m, h):
    same(Q(a * a, 4) + h * h, m * m)
    V, s = Q(a * a * h, 3), a * a + 2 * a * m
    r = 3 * V / s
    same(r, Q(a, 2) * h / (m + Q(a, 2)))
    return P(f"Зөв дөрвөн өнцөгт пирамидын суурийн тал ${a}$, хажуу талсын өндөр $TM = {m}$. Пирамидад багтсан бөмбөрцгийн радиусыг олоорой.", f"A regular quadrilateral pyramid has base side ${a}$ and slant height $TM = {m}$. Find the radius of the sphere inscribed in it.",
             n(r), [(n(V / s), "no-third", ("$V = \\frac{1}{3}Sr$ томьёоны $\\frac{1}{3}$ үржүүлэгчийг мартжээ.", "The $\\frac{1}{3}$ in $V = \\frac{1}{3}Sr$ was forgotten.")), (n(Q(a, 2)), "base-circle", ("Энэ нь сууринд багтсан тойргийн радиус. Бөмбөрцөг суурийн талуудад хүрдэггүй.", "That is the radius of the circle inside the base. The sphere does not reach the sides of the base.")), (n(Q(h, 2)), "half-height", ("Бөмбөрцөг пирамидын оройд хүрэхгүй тул диаметр нь өндрөөс бага.", "The sphere does not reach the top, so its diameter is less than the height.")), (n(3 * V / (2 * a * m)), "base-missed", ("Суурийн талбайг гадаргууд оруулаагүй байна.", "The base was left out of the surface."))],
             (f"Өндөр $h = \\sqrt{{{m}^2 - {a//2}^2}} = {h}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {h} = {rat(V)}$. Бүтэн гадаргуу $S = {a}^2 + 4 \\cdot \\frac{{1}}{{2}} \\cdot {a} \\cdot {m} = {s}$. $r = \\frac{{3V}}{{S}} = {rat(r)}$.", f"The height is $h = \\sqrt{{{m}^2 - {a//2}^2}} = {h}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {h} = {rat(V)}$. The total surface is $S = {a}^2 + 4 \\cdot \\frac{{1}}{{2}} \\cdot {a} \\cdot {m} = {s}$. $r = \\frac{{3V}}{{S}} = {rat(r)}$."),
             ("Бөмбөрцгийн төвийг бүх оройтой холбоорой. Пирамид ижил өндөртэй таван жижиг пирамид болж хуваагдана.", "Join the centre of the sphere to all the corners. The pyramid splits into five small pyramids of equal height."), [f"Eq({a}**2*{h}/Integer({s}), {S(r)})", f"Eq(sqrt({m}**2-Rational({a},2)**2), {h})"],
             fig=pyr(4, a, h, {("A", "B"): a}, "SM", extra=[seg("S", "M", color="accent"), ang("M", "S", "B", right=True)]))


@G.kind("figure", 3, [(4, 6), (3, 12), (6, 6)])
def _(k, a):
    om2 = {4: Q(a * a, 4), 3: Q(a * a, 12), 6: Q(3 * a * a, 4)}[k]  # square of the inradius of the base
    same(sqrt(om2), a / 2 / tan(radians(180 / k)))
    r2 = om2 / 3
    h = sqrt(3 * om2)
    nm = NAMES[k]
    return P(f"Зөв {nm[0]} пирамидын суурийн тал ${a}$. $TO$ нь өндөр, $M$ нь $AB$ талын дундаж цэг, $\\angle TMO = 60^\\circ$. Пирамидад багтсан бөмбөрцгийн радиусыг олоорой. Хариуд язгуур гарвал хураангуйлаарай.", f"A regular {nm[1]} pyramid has base side ${a}$. $TO$ is the height, $M$ is the midpoint of the side $AB$ and $\\angle TMO = 60^\\circ$. Find the radius of the sphere inscribed in the pyramid. If the answer has a root, simplify it.",
             s_(1, r2), [(s_(1, 3 * om2), "halfway", ("Энэ нь пирамидын өндөр.", "That is the height of the pyramid.")), (s_(1, om2), "base-circle", ("Энэ нь $OM$ хэрчмийн урт.", "That is the length of $OM$.")), (s_(1, Q(3, 4) * om2), "half-height", ("Энэ нь өндрийн хагас. Бөмбөрцөг пирамидын оройд хүрэхгүй.", "That is half the height. The sphere does not reach the top of the pyramid."))],
             (f"$OM = {sr(1, om2)}$. Бөмбөрцгийн төв суурь ба хажуу талсаас тэнцүү зайд байх тул $\\angle TMO$ өнцгийн биссектрис дээр оршино. $r = OM \\cdot \\text{{tg}}\\,30^\\circ = {sr(1, om2)} \\cdot \\frac{{\\sqrt{{3}}}}{{3}} = {sr(1, r2)}$.", f"$OM = {sr(1, om2)}$. The centre of the sphere is equally far from the base and the side face, so it lies on the bisector of $\\angle TMO$. $r = OM \\cdot \\text{{tan}}\\,30^\\circ = {sr(1, om2)} \\cdot \\frac{{\\sqrt{{3}}}}{{3}} = {sr(1, r2)}$."),
             ("$TMO$ хавтгайд бөмбөрцгийн төв $60^\\circ$ өнцгийн биссектрис дээр байна.", "In the plane $TMO$ the centre of the sphere lies on the bisector of the $60^\\circ$ angle."), [f"Eq(simplify(Rational({a},2)/tan(pi/{k})*tan(pi/6) - sqrt({S(r2)})), 0)"],
             fig=pyr(k, a, h, {}, "SOMAB", extra=[seg("S", "O", dashed=True), seg("O", "M", dashed=True), seg("S", "M", color="accent")]))


@G.kind("multi-step", 3, [(3, 6, 4), (4, 10, 8), (6, 12, 9)])
def _(k, b, h):
    R = Q(b * b, 2 * h)
    rho2 = b * b - h * h
    side = 2 * sqrt(rho2) * sin(radians(180 / k))
    same(rho2 + (h - R) ** 2, R * R)
    nm = NAMES[k]
    return P(f"Зөв {nm[0]} пирамидын хажуу ирмэг ${b}$, өндөр ${h}$. Пирамидын бүх оройг дайрсан бөмбөрцгийн радиусыг олоорой.", f"A regular {nm[1]} pyramid has side edge ${b}$ and height ${h}$. Find the radius of the sphere through all its corners.",
             n(R), [(n(2 * R), "diameter", ("Энэ нь бөмбөрцгийн диаметр.", "That is the diameter of the sphere.")), (n(Q(b, 2)), "edge-as-diameter", ("Хажуу ирмэгийг диаметр болгожээ. Тэр нь төвийг дайрахгүй хөвч.", "The side edge was used as a diameter. It is a chord that misses the centre.")), (n(Q(h, 2)), "height-as-diameter", ("Пирамидын өндрийг диаметр болгожээ. Өндөр нь диаметрийн зөвхөн нэг хэсэг.", "The height of the pyramid was used as a diameter. It is only a part of the diameter."))],
             (f"Суурийг багтаасан тойргийн радиусын квадрат ${b}^2 - {h}^2 = {rho2}$. $R$ радиусын хувьд $R^2 = {rho2} + ({h} - R)^2$, эндээс ${2*h}R = {rho2} + {h*h} = {b*b}$, $R = {rat(R)}$. Суурийн талын тоо нөлөөлөхгүй.", f"The square of the radius of the circle around the base is ${b}^2 - {h}^2 = {rho2}$. For the radius $R$, $R^2 = {rho2} + ({h} - R)^2$, which gives ${2*h}R = {rho2} + {h*h} = {b*b}$, $R = {rat(R)}$. The number of sides of the base does not matter."),
             ("Өндөр ба нэг хажуу ирмэгийг дайрсан хавтгайд бөмбөрцөг их тойргоор огтлогдоно.", "The plane through the height and one side edge cuts the sphere in a great circle."), [f"Eq(({b}**2-{h}**2)+({h}-{S(R)})**2, {S(R)}**2)"],
             fig=pyr(k, side, h, {**({("S", "O"): h} if k < 6 else {}), ("S", "C"): b}, "", extra=[seg("S", "O", dashed=True)]))


RH = lambda d: (f"${d}^\\circ$ өнцөгтэй ромбо", f"a rhombus with an angle of ${d}^\\circ$", 0)
PG = lambda d: (f"${d}^\\circ$ өнцөгтэй параллелограмм", f"a parallelogram with an angle of ${d}^\\circ$", 0)
RE, IT = ("тэгш өнцөгт", "a rectangle", 1), ("адил хажуут трапец", "an isosceles trapezoid", 1)


@G.kind("compare", 2, [((RE, RH(60), IT, ("тэгш өнцөгт гурвалжин", "a right triangle", 1), PG(50)),), ((("квадрат", "a square", 1), RH(70), ("яг хоёр тэгш өнцөгтэй трапец", "a trapezoid with exactly two right angles", 0), ("мохоо өнцөгт гурвалжин", "an obtuse triangle", 1), PG(40)),),
                       ((("зөв зургаан өнцөгт", "a regular hexagon", 1), RE, RH(80), IT, ("хурц өнцөгт гурвалжин", "an acute triangle", 1)),)])
def _(L):
    k = sum(x[2] for x in L)
    yes = [", ".join(x[i] for x in L if x[2]) for i in (0, 1)]
    return P(f"Таван пирамидын суурь дараах дүрсүүд: {', '.join(x[0] for x in L)}. Эдгээрээс хэдэн пирамидын бүх оройг дайрсан бөмбөрцөг байх вэ?", f"The bases of five pyramids are: {', '.join(x[1] for x in L)}. For how many of these pyramids is there a sphere through all the corners?",
             n(k), [(n(5), "every-pyramid", ("Суурийн хавтгай бөмбөрцгийг тойргоор огтолно. Тойрогт багтахгүй дөрвөн өнцөгт бий.", "The plane of the base cuts the sphere in a circle, and some quadrilaterals do not fit in a circle.")), (n(k + 1), "one-too-many", ("Тойрогт багтахгүй нэг суурийг илүү тоолжээ. Эсрэг өнцгүүдийн нийлбэрийг шалгаарай.", "One base that does not fit in a circle was counted. Check the sums of opposite angles.")), (n(k - 1), "one-missed", ("Нэг суурийг орхижээ. Гурвалжин бүрийг багтаасан тойрог байдгийг санаарай.", "One base was missed. Remember that every triangle has a circle around it.")), (n(5 - k), "other-part", ("Энэ нь бөмбөрцөг байхгүй пирамидын тоо.", "That is the number of pyramids without such a sphere."))],
             (f"Ийм бөмбөрцөг байх нөхцөл нь суурь тойрогт багтах явдал. Дөрвөн өнцөгт тойрогт багтахын тулд эсрэг өнцгүүдийн нийлбэр $180^\\circ$ байна. Нөхцөлийг хангах суурь: {yes[0]}.", f"Such a sphere exists exactly when the base fits in a circle. For a quadrilateral this means that opposite angles add up to $180^\\circ$. The bases that satisfy this: {yes[1]}."),
             ("Суурийн хавтгай бөмбөрцгийг ямар дүрсээр огтлох вэ?", "In what shape does the plane of the base cut the sphere?"), [f"Eq({'+'.join(str(x[2]) for x in L)}, {k})"])


@G.kind("figure", 3, [(2, 3, 6), (1, 4, 8), (2, 6, 9)])
def _(a, b, c):
    s2 = a * a + b * b + c * c
    same(sqrt(s2), int(sqrt(s2)))
    pts = {"T": (0, 0, 0), "A": (c, 0, 0), "B": (0, 0, b), "C": (0, -a, 0)}
    f = big3(pts, ["TAB", "TBC", "TCA", "ABC"], None, 26 / c, letters="TABC", height=180)
    return P(f"Зурагт үзүүлсэн $TABC$ пирамидын $TA$, $TB$, $TC$ ирмэгүүд хос хосоороо перпендикуляр бөгөөд $TA = {c}$, $TB = {b}$, $TC = {a}$. Пирамидын дөрвөн оройг дайрсан бөмбөрцгийн гадаргуугийн талбайг олоорой. {PI[0]}", f"In the pyramid $TABC$ shown in the figure, the edges $TA$, $TB$ and $TC$ are perpendicular to each other, and $TA = {c}$, $TB = {b}$, $TC = {a}$. Find the surface area of the sphere through its four corners. {PI[1]}",
             p_(s2), [(p_(4 * s2), "diameter", ("Диаметрийг радиус болгожээ.", "The diameter was used as the radius.")), (p_(b * b + c * c), "one-face", ("Энэ бөмбөрцгийн диаметр $AB$. Тэр бөмбөрцөг $C$ оройг дайрахгүй.", "The diameter of that sphere is $AB$. It does not pass through $C$.")), (p_(a * a + b * b), "one-face", ("Энэ бөмбөрцгийн диаметр $BC$. Тэр бөмбөрцөг $A$ оройг дайрахгүй.", "The diameter of that sphere is $BC$. It does not pass through $A$."))],
             (f"Пирамидыг ирмэгүүд нь ${a}$, ${b}$, ${c}$ байх тэгш өнцөгт параллелепипед болгон гүйцээе. Түүний бүх орой $R$ радиустай нэг бөмбөрцөг дээр байх тул $(2R)^2 = {a}^2 + {b}^2 + {c}^2 = {s2}$. $S = \\pi(2R)^2 = {s2}\\pi$.", f"Complete the pyramid to a rectangular prism with edges ${a}$, ${b}$, ${c}$. All its corners lie on one sphere of radius $R$, so $(2R)^2 = {a}^2 + {b}^2 + {c}^2 = {s2}$. $S = \\pi(2R)^2 = {s2}\\pi$."),
             ("Гурван перпендикуляр ирмэгийг өөр биетийн нэг оройгоос гарсан ирмэгүүд гэж үзээрэй.", "Take the three perpendicular edges as the edges at one corner of another solid."), [f"Eq(4*pi*(sqrt({a}**2+{b}**2+{c}**2)/2)**2, {s2}*pi)"], fig=f)


CUBE = {"A": (0, 0, 0), "B": (1, 0, 0), "C": (1, 1, 0), "D": (0, 1, 0), "a": (0, 0, 1), "b": (1, 0, 1), "c": (1, 1, 1), "d": (0, 1, 1)}
CF = ["ABCD", "abcd", "ABba", "BCcb", "CDdc", "DAad"]


@G.kind("figure", 3, [4, 2, 6])
def _(a):
    t = Q(3 * a * a, 2)
    f = big3(CUBE, CF, None, 24, letters={"A": "A", "C": "C", "b": "B₁", "d": "D₁"},
             extra=[seg("A", "b", color="accent"), seg("b", "d", color="accent"), seg("A", "C", color="accent", dashed=True), seg("A", "d", color="accent", dashed=True), seg("C", "b", color="accent"), seg("C", "d", color="accent", dashed=True)], height=190)
    return P(f"Зурагт үзүүлснээр кубын дөрвөн оройг холбоход зургаан ирмэг нь тэнцүү $AB_1CD_1$ пирамид гарна. $AC = {a}$ бол энэ пирамидын дөрвөн оройг дайрсан бөмбөрцгийн гадаргуугийн талбайг олоорой. {PI[0]}", f"Joining four corners of a cube as in the figure gives the pyramid $AB_1CD_1$ with six equal edges. $AC = {a}$. Find the surface area of the sphere through the four corners of this pyramid. {PI[1]}",
             p_(t), [(p_(3 * a * a), "wrong-edge", (f"${a}$ нь кубын ирмэг биш, талсынх нь диагональ.", f"${a}$ is not the edge of the cube but the diagonal of its face.")), (p_(Q(a * a, 2)), "other-ball", ("Энэ нь кубд багтсан бөмбөрцгийн гадаргуу.", "That is the surface of the sphere inside the cube.")), (p_(a * a), "face-diagonal", ("Талсын диагоналийг диаметр болгожээ. Диаметр нь кубын огторгуйн диагональ.", "The face diagonal was used as the diameter. The diameter is the space diagonal of the cube."))],
             (f"Кубын ирмэг $x$ бол $x\\sqrt{{2}} = {a}$, $x^2 = {rat(Q(a*a, 2))}$. Кубын бүх оройг дайрсан, $R$ радиустай бөмбөрцөг пирамидын дөрвөн оройг бас дайрна: $(2R)^2 = 3x^2 = {rat(t)}$. $S = \\pi(2R)^2 = {pi_(t)}$.", f"If the edge of the cube is $x$, then $x\\sqrt{{2}} = {a}$ and $x^2 = {rat(Q(a*a, 2))}$. The sphere of radius $R$ through all the corners of the cube also passes through the four corners of the pyramid: $(2R)^2 = 3x^2 = {rat(t)}$. $S = \\pi(2R)^2 = {pi_(t)}$."),
             ("Кубын бүх оройг дайрсан бөмбөрцгийг бодоорой.", "Think of the sphere through all the corners of the cube."), [f"Eq(simplify(4*pi*({a}*sqrt(6)/4)**2 - {S(t)}*pi), 0)"], fig=f)


@G.kind("figure", 3, [4, 6, 10])
def _(x):
    e = sr(x, 2)
    a = x * sqrt(2)
    return P(f"Гурвалжин пирамидын зургаан ирмэг бүгд ${e}$. Бөмбөрцөг эдгээр ирмэгийг бүгдийг нь шүргэнэ. Бөмбөрцгийн радиусыг олоорой.", f"All six edges of a triangular pyramid are ${e}$. A sphere touches every one of them. Find the radius of the sphere.",
             n(Q(x, 2)), [(s_(Q(x, 2), 3), "other-ball", ("Энэ нь дөрвөн оройг дайрсан бөмбөрцгийн радиус.", "That is the radius of the sphere through the four corners.")), (s_(Q(x, 6), 3), "other-ball", ("Энэ нь дөрвөн талсыг шүргэсэн бөмбөрцгийн радиус.", "That is the radius of the sphere that touches the four faces.")), (n(x), "diameter", ("Энэ нь эсрэг хоёр ирмэгийн хоорондох зай буюу диаметр.", "That is the distance between two opposite edges, the diameter."))],
             (f"Пирамидыг кубд байрлуулбал зургаан ирмэг нь кубын зургаан талсын диагональ болно. Кубын ирмэг ${e} : \\sqrt{{2}} = {x}$. Кубд багтсан бөмбөрцөг талс бүрийг төвд нь шүргэх тул эдгээр диагоналийг бас шүргэнэ: $r = {x} : 2 = {rat(Q(x, 2))}$.", f"Placed in a cube, the pyramid has its six edges as diagonals of the six faces. The edge of the cube is ${e} : \\sqrt{{2}} = {x}$. The sphere inside the cube touches each face at its centre, so it touches these diagonals too: $r = {x} : 2 = {rat(Q(x, 2))}$."),
             ("Ийм пирамидын ирмэгүүд нэг кубын талсуудын диагональ болно.", "The edges of such a pyramid are diagonals of the faces of one cube."), [f"Eq(simplify(({x}*sqrt(2))*sqrt(2)/4 - Rational({x},2)), 0)"],
             fig=pyr(3, a, a * sqrt(2 / 3), {("A", "B"): f"{x}√2"}, ""))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Шүргэлцсэн бөмбөгүүд, холимог бодлого", "Touching balls and mixed problems"),
         ("Төвүүдийг холбоорой. Шүргэлцсэн хоёр бөмбөгийн төвийн хоорондох зай радиусуудынх нь нийлбэртэй тэнцүү.", "Join the centres. The centres of two touching balls are the sum of their radii apart."),
         ("Хэд хэдэн бөмбөг, бөмбөрцгийн хэсэг, бусад биет оролцсон бодлогыг шат дараатай бодох.", "Solve step by step problems with several balls, parts of a sphere and other solids."),
         ("Төвүүдийн хоорондох хэрчмийг гипотенуз болгосон тэгш өнцөгт гурвалжин хайна. Катетууд нь төвүүдийн хэвтээ ба босоо зай.", "Look for a right triangle with the segment between the centres as hypotenuse. Its legs are the horizontal and the vertical distance of the centres."))


@H.kind("figure", 2, [(9, 4), (8, 2), (16, 9)])
def _(R, r):
    x = isq(4 * R * r)
    pts = {"O": (0, R), "Q": (x, r), "A": (0, 0), "B": (x, 0), "L": (-R, 0), "M": (x + 1.6 * r, 0)}
    return P(f"Ширээн дээр ${R}$ ба ${r}$ радиустай хоёр бөмбөг шүргэлцэн байна. Тэдгээр ширээнд $A$ ба $B$ цэгт хүрнэ. $AB$ хэрчмийн уртыг олоорой.", f"Two balls with radii ${R}$ and ${r}$ lie on a table and touch each other. They touch the table at $A$ and $B$. Find the length of $AB$.",
             n(x), [(n(R + r), "slant", ("Энэ нь төвүүдийн хоорондох зай. Радиусууд өөр тул тэр хэрчим хэвтээ биш.", "That is the distance between the centres. The radii differ, so this segment is not level.")), (s_(1, (R + r) ** 2 + (R - r) ** 2), "added", ("Квадратуудыг нэмжээ. Төвүүдийн хоорондох хэрчим нь гипотенуз.", "The squares were added. The segment between the centres is the hypotenuse.")), (n(R - r), "difference", ("Энэ нь төвүүдийн өндрийн ялгавар.", "That is the difference in height of the centres."))],
             (f"Төвүүдийн хоорондох зай ${R} + {r} = {R+r}$, өндрийн ялгавар ${R} - {r} = {R-r}$. $AB = \\sqrt{{{R+r}^2 - {R-r}^2}} = {rat(x)}$.", f"The centres are ${R} + {r} = {R+r}$ apart and differ in height by ${R} - {r} = {R-r}$. $AB = \\sqrt{{{R+r}^2 - {R-r}^2}} = {rat(x)}$."),
             ("Жижиг бөмбөгийн төвөөс ширээтэй параллель шулуун татаарай.", "Draw a line parallel to the table through the centre of the smaller ball."), [f"Eq(sqrt(({R}+{r})**2-({R}-{r})**2), {S(x)})"],
             fig=fig(pts, [circle("O", R), circle("Q", r), seg("L", "M"), seg("O", "Q", dashed=True), seg("O", "A", dashed=True), seg("Q", "B", dashed=True)], show="AB", h=170))


@H.kind("figure", 3, [(5, 9), (10, 16), (13, 18)])
def _(r, R):
    w = 2 * R - 2 * r
    assert r < R < 2 * r
    v = isq(4 * r * r - w * w)
    x = 2 * r + v
    pts = {"A": (-R, 0), "B": (R, 0), "C": (R, 1.12 * x), "D": (-R, 1.12 * x), "O": (r - R, r), "Q": (R - r, r + v)}
    return P(f"${R}$ см радиустай цилиндр саванд ${r}$ см радиустай ижил хоёр бөмбөг хийв. Зурагт үзүүлснээр доод бөмбөг ёроол ба хананд, дээд бөмбөг доод бөмбөг ба эсрэг хананд хүрнэ. Савны ёроолоос дээд бөмбөгийн хамгийн дээд цэг хүртэл хэдэн см вэ?", f"Two equal balls of radius ${r}$ cm are put into a cylindrical pot of radius ${R}$ cm. As the figure shows, the lower ball touches the bottom and the wall, and the upper one touches the lower ball and the opposite wall. How many cm above the bottom is the highest point of the upper ball?",
             un(n(x), "cm"), [(un(n(4 * r), "cm"), "straight-stack", ("Бөмбөгүүдийг босоо давхарлан тавьсан гэж үзжээ.", "This stacks the balls straight above each other.")), (un(n(v), "cm"), "halfway", ("Энэ нь төвүүдийн өндрийн ялгавар.", "That is the difference in height of the centres.")), (un(n(r + v), "cm"), "halfway", ("Энэ нь дээд бөмбөгийн төв хүртэлх өндөр.", "That is the height of the centre of the upper ball."))],
             (f"Төвүүдийн хэвтээ зай $2 \\cdot {R} - 2 \\cdot {r} = {w}$, хоорондох зай $2 \\cdot {r} = {2*r}$. Босоо зай $\\sqrt{{{2*r}^2 - {w}^2}} = {rat(v)}$. Өндөр ${r} + {rat(v)} + {r} = {rat(x)}$ см.", f"The horizontal distance of the centres is $2 \\cdot {R} - 2 \\cdot {r} = {w}$ and they are $2 \\cdot {r} = {2*r}$ apart. The vertical distance is $\\sqrt{{{2*r}^2 - {w}^2}} = {rat(v)}$. The height is ${r} + {rat(v)} + {r} = {rat(x)}$ cm."),
             ("Хоёр төвийн хэвтээ зайг савны диаметрээс олоорой.", "Find the horizontal distance of the centres from the diameter of the pot."), [f"Eq(2*{r}+sqrt((2*{r})**2-(2*{R}-2*{r})**2), {S(x)})"],
             fig=fig(pts, [seg("D", "A"), seg("A", "B"), seg("B", "C"), circle("O", r), circle("Q", r), seg("O", "Q", dashed=True)], h=190))


@H.kind("figure", 3, [(3, 6), (4, 6), (3, 12)])
def _(k, r):
    d2 = Q(4 * r * r, 3) if k == 3 else Q(2 * r * r)  # square of the distance from the middle to a point of contact
    x = d2 / (4 * r)
    q = r / sin(radians(180 / k))
    same(q * q, d2)
    t0 = 90 if k == 3 else 45
    pts = {"O": (0, 0), **{f"c{i}": (q * cos(radians(t0 + 360 * i / k)), q * sin(radians(t0 + 360 * i / k))) for i in range(k)}}
    flat3 = f"${sr(Q(2 * r, 3), 3)} - {r}$" if k == 3 else f"${sr(r, 2)} - {r}$"
    ground = (("зөв гурвалжны", "an equilateral triangle"), ("квадратын", "a square"))[k - 3]
    word = (("гурван", "Three", "Хос бүр нь шүргэлцэнэ", "Every two of them touch"), ("дөрвөн", "Four", "Төвүүд нь квадратын орой болж, хөрш бөмбөгүүд шүргэлцэнэ", "Their centres are the corners of a square, and neighbours touch"))[k - 3]
    return P(f"Ширээн дээр ${r}$ см радиустай {word[0]} бөмбөг байна. {word[2]}. Тэдгээрийн дунд, мөн ширээн дээр жижиг бөмбөг байрлаж, том бөмбөг бүрийг шүргэнэ. Зурагт том бөмбөгүүдийг дээрээс нь харсан байдлыг үзүүлэв. Жижиг бөмбөгийн радиусыг олоорой.", f"{word[1]} balls of radius ${r}$ cm lie on a table. {word[3]}. A small ball also lies on the table in the middle and touches each large ball. The figure shows the large balls from above. Find the radius of the small ball.",
             un(n(x), "cm"), [(un(flat3, "cm"), "flat", ("Бүх төвийг нэг хавтгайд байгаа мэт бодожээ. Жижиг бөмбөгийн төв доор байдаг.", "This treats all the centres as lying in one plane. The centre of the small ball is lower.")), (un(s_(1, d2), "cm"), "halfway", ("Энэ нь том ба жижиг бөмбөгийн ширээнд хүрсэн цэгүүдийн хоорондох зай.", "That is the distance between the points where a large ball and the small ball touch the table.")), (un(n(Q(r, 4)), "cm"), "wrong-distance", ("Ширээнд хүрсэн цэгүүдийн хоорондох зайг том бөмбөгийн радиустай тэнцүү гэж авчээ.", "The distance between the points on the table was taken equal to the radius of a large ball."))],
             (f"Том бөмбөгүүдийн ширээнд хүрсэн цэгүүд ${2*r}$ талтай {ground[0]} орой болно. Түүний төвөөс орой хүртэлх зай ${sr(1, d2)}$, квадрат нь ${rat(d2)}$. Жижиг радиусыг $x$ гэвэл Пифагорын теоремоор $({r} + x)^2 = {rat(d2)} + ({r} - x)^2$. Эндээс ${4*r}x = {rat(d2)}$, $x = {rat(x)}$ см.", f"The points where the large balls touch the table are the corners of {ground[1]} of side ${2*r}$. From its centre to a corner it is ${sr(1, d2)}$, and the square of this is ${rat(d2)}$. Let the small radius be $x$. By the Pythagorean theorem $({r} + x)^2 = {rat(d2)} + ({r} - x)^2$. This gives ${4*r}x = {rat(d2)}$, so $x = {rat(x)}$ cm."),
             ("Нэг том, нэг жижиг бөмбөгийн төвийг дайрсан босоо огтлолыг зураарай.", "Draw the upright section through the centres of one large ball and the small one."), [f"Eq(simplify(({r}/sin(pi/{k}))**2 + ({r}-{S(x)})**2 - ({r}+{S(x)})**2), 0)"],
             fig=fig(pts, [*[circle(f"c{i}", r) for i in range(k)], *[seg(f"c{i}", f"c{(i + 1) % k}", dashed=True) for i in range(k)]], h=170))


@H.kind("modelling", 3, [(4, 2, 5), (12, 8, 13), (8, 4, 10)])
def _(a, h, R):
    same(a * a + (R - h) ** 2, R * R)
    s = 2 * R * h
    t = float(sp.deg(sp.asin(Q(R - h, R))))
    pts = {"O": (0, h - R), "A": (-a, 0), "B": (a, 0), "K": (0, 0), "L": (0, h)}
    objs = [arc("O", R, t, 180 - t), seg("A", "B"), seg("K", "L", dashed=True)]
    f = fig(pts, objs, [("K", "L", h, -1), ("A", "K", a, -1)], h=130)
    return P(f"Бөмбөрцгийн сегмент хэлбэртэй бөмбөгөр дээвэр ${a}$ м радиустай дугуй шалыг бүрхэнэ. Дээврийн хамгийн өндөр цэг шалнаас ${h}$ м өндөрт байна. $R$ радиустай бөмбөрцгөөс хавтгайгаар таслагдсан $h$ өндөртэй сегментийн муруй гадаргуугийн талбай $2\\pi R h$ байдаг. Дээврийн талбайг олоорой. {PI[0]}", f"A dome in the shape of a spherical cap covers a round floor of radius ${a}$ m. Its highest point is ${h}$ m above the floor. A cap of height $h$ cut off a sphere of radius $R$ by a plane has curved surface area $2\\pi R h$. Find the area of the dome. {PI[1]}",
             un(p_(s), "m²"), [(un(p_(2 * a * a), "m²"), "hemisphere", ("Дээврийг хагас бөмбөрцөг гэж үзжээ. Хагас бөмбөрцгийн өндөр радиустайгаа тэнцүү байдаг.", "The dome was taken for a hemisphere. A hemisphere is as high as its radius.")), (un(p_(2 * a * h), "m²"), "floor-radius", ("Томьёонд шалны радиусыг орлуулжээ. Эхлээд бөмбөрцгийн радиусыг олно.", "The radius of the floor was put in the formula. Find the radius of the sphere first.")), (un(p_(s + a * a), "m²"), "floor-added", ("Шалны дугуйг бас нэмжээ.", "The floor was added as well."))],
             (f"$R^2 = {a}^2 + (R - {h})^2$, ${2*h}R = {a*a + h*h}$, $R = {R}$. Дээвэр $2\\pi \\cdot {R} \\cdot {h} = {s}\\pi$ м².", f"$R^2 = {a}^2 + (R - {h})^2$, ${2*h}R = {a*a + h*h}$, $R = {R}$. The dome is $2\\pi \\cdot {R} \\cdot {h} = {s}\\pi$ m²."),
             ("Томьёоны $R$ нь шалны радиус биш, бөмбөрцгийн радиус. Бөмбөрцгийн төвөөс шал хүртэлх зайг түүгээр илэрхийлээрэй.", "The $R$ in the formula is the radius of the sphere, not of the floor. Use it to write the distance from the centre of the sphere to the floor."), [f"Eq({R}**2, {a}**2+({R}-{h})**2)", f"Eq(2*pi*{R}*{h}, {s}*pi)"], fig=cut_centre(f))


def cut_centre(f):
    """The dome is drawn on an arc whose centre lies far below: put the same arc in as a chain of short segments."""
    g = f["geo"]
    P_ = {p["id"]: p for p in g["points"]}
    o = next(o for o in g["objects"] if o["kind"] == "arc")
    c, m = P_["O"], 40
    ids = []
    for i in range(m + 1):
        t = radians(o["start"] + (o["end"] - o["start"]) * i / m)
        ids.append(f"w{i}")
        g["points"].append({"id": f"w{i}", "x": round(c["x"] + o["r"] * cos(t), 4), "y": round(c["y"] + o["r"] * sin(t), 4)})
    g["objects"] = [*[seg(p, q) for p, q in zip(ids, ids[1:])], *[x for x in g["objects"] if x is not o]]
    g["points"] = [p for p in g["points"] if p["id"] != "O"]
    g["hidePoints"] = [i for i in g["hidePoints"] if i != "O"] + ids
    return f


@H.kind("figure", 3, [4, 8, 12])
def _(a):
    R = Q(3 * a, 4)
    w = a / sqrt(2)
    same(w * w + float(a - R) ** 2, R * R)
    pts = {"O": (0, a - R), "A": (-w, 0), "B": (w, 0), "C": (w, a), "D": (-w, a)}
    return P(f"Бөмбөрцөг ${a}$ ирмэгтэй кубын доод талсын дөрвөн оройг дайрч, дээд талсыг шүргэнэ. Зурагт кубын эсрэг хоёр босоо ирмэгийг дайрсан огтлолыг үзүүлэв. Бөмбөрцгийн радиусыг олоорой.", f"A sphere passes through the four corners of the bottom face of a cube with edge ${a}$ and touches the top face. The figure shows the section through two opposite upright edges of the cube. Find the radius of the sphere.",
             n(R), [(n(Q(a, 2)), "other-ball", ("Энэ нь кубд багтсан бөмбөрцгийн радиус. Тэр бөмбөрцөг оройнуудыг дайрахгүй.", "That is the radius of the sphere inside the cube. That sphere does not pass through the corners.")), (s_(Q(a, 2), 3), "other-ball", ("Энэ нь найман оройг дайрсан бөмбөрцгийн радиус. Тэр бөмбөрцөг дээд талсыг шүргэхгүй, огтолно.", "That is the radius of the sphere through all eight corners. That sphere cuts the top face, it does not touch it.")), (n(Q(5 * a, 8)), "half-side", ("Суурийн төвөөс орой хүртэлх зайн оронд талын хагасыг авчээ.", "Half a side was used in place of the distance from the centre of the base to a corner."))],
             (f"Радиус $R$ бол төв нь дээд талсаас $R$, доод талсаас ${a} - R$ зайд байна. Суурийн диагоналийн хагасын квадрат ${rat(Q(a*a, 2))}$. $R^2 = {rat(Q(a*a, 2))} + ({a} - R)^2$, ${2*a}R = {rat(Q(3*a*a, 2))}$, $R = {rat(R)}$.", f"If the radius is $R$, the centre is $R$ from the top face and ${a} - R$ from the bottom face. The square of half the diagonal of the base is ${rat(Q(a*a, 2))}$. $R^2 = {rat(Q(a*a, 2))} + ({a} - R)^2$, ${2*a}R = {rat(Q(3*a*a, 2))}$, $R = {rat(R)}$."),
             ("Төвөөс дээд, доод талс хүртэлх зайг үл мэдэгдэх радиусаар илэрхийлээрэй.", "Write the distances from the centre to the top and the bottom face with the unknown radius."), [f"Eq({S(R)}**2, Rational({a}**2,2)+({a}-{S(R)})**2)"],
             fig=fig(pts, [*rect("A", "B", "C", "D"), circle("O", R, color="accent")], h=170))


@H.kind("figure", 3, [(6, 8, 10), (8, 6, 10), (5, 12, 13)])
def _(p, h, l):
    r = Q(p * h, l + p)
    k = (h - 2 * r) / h
    x = r * k
    same((r - x) / (r + x), Q(p, l))
    pts = {"I": (0, r), "J": (0, 2 * r + x), "T": (0, h), "A": (-p, 0), "B": (p, 0)}
    return P(f"Суурийн радиус нь ${p}$, өндөр нь ${h}$ байх конуст том бөмбөг багтжээ. Түүний дээр жижиг бөмбөг байрлаж, том бөмбөг ба конусын хажуу гадаргууг шүргэнэ. Зурагт тэнхлэг огтлолыг үзүүлэв. Жижиг бөмбөгийн радиусыг олоорой.", f"A large ball is inscribed in a cone with base radius ${p}$ and height ${h}$. A small ball sits above it and touches the large ball and the curved surface of the cone. The figure shows the axial section. Find the radius of the small ball.",
             n(x), [(n(r), "halfway", ("Энэ нь том бөмбөгийн радиус.", "That is the radius of the large ball.")), (n((h - 2 * r) / 2), "gap-halved", ("Том бөмбөгийн дээрх зайг хоёр хуваажээ. Жижиг бөмбөг конусын оройд хүрэхгүй.", "The gap above the large ball was halved. The small ball does not reach the tip of the cone.")), (n(h - 2 * r), "gap", ("Энэ нь том бөмбөгөөс конусын орой хүртэлх зай.", "That is the distance from the large ball to the tip of the cone."))],
             (f"Байгуулагч ${l}$, том бөмбөгийн радиус $\\frac{{{p} \\cdot {h}}}{{{l} + {p}}} = {rat(r)}$. Том бөмбөгийг дээрээс нь шүргэсэн хэвтээ хавтгай ${h} - 2 \\cdot {rat(r)} = {rat(h-2*r)}$ өндөртэй төстэй конус тайрна. Өндрүүдийн харьцаа ${rat(k)}$ тул $x = {rat(r)} \\cdot {rat(k)} = {rat(x)}$.", f"The slant height is ${l}$ and the large ball has radius $\\frac{{{p} \\cdot {h}}}{{{l} + {p}}} = {rat(r)}$. The level plane touching the top of the large ball cuts off a similar cone of height ${h} - 2 \\cdot {rat(r)} = {rat(h-2*r)}$. The ratio of the heights is ${rat(k)}$, so the small radius is $x = {rat(r)} \\cdot {rat(k)} = {rat(x)}$."),
             ("Хоёр бөмбөгийн хооронд хэвтээ хавтгай татаарай. Түүний дээрх хэсэг нь бүтэн конустай төстэй.", "Put a level plane between the two balls. The part above it is similar to the whole cone."), [f"Eq(({S(r)}-{S(x)})/({S(r)}+{S(x)}), Rational({p},{l}))", f"Eq({S(r)}*({l}+{p}), {p}*{h})"],
             fig=fig(pts, [seg("A", "B"), seg("A", "T"), seg("B", "T"), circle("I", r), circle("J", x, color="accent")], h=200))


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Зураг дээр шаардлагатай гурвалжныг өөрөө олоорой.", "Find the triangle you need in the drawing yourself."),
         ("Бөмбөрцгийн хэсгүүд ба кубын булан дахь бөмбөгийн хүнд бодлогыг бодох.", "Solve hard problems on parts of a sphere and on balls in the corner of a cube."),
         ("Кубын бодлогод эсрэг хоёр босоо ирмэгийг дайрсан огтлол, бөмбөрцгийн хэсгийн бодлогод төвийг дайрсан огтлол тусална.", "For a cube use the section through two opposite upright edges, for a part of a sphere the section through its centre."))


@Z.kind("figure", 4, [6, 12, 18])
def _(R):
    h = Q(R, 2)
    v, half = Q(h * h) * (R - h / 3), Q(2 * R ** 3, 3)
    assert v / half == Q(5, 16)
    c, s = cos(radians(30)), sin(radians(30))
    # the rim is turned by 30 degrees; its lower end is on the right, level with the water
    pts = {"O": (0, 0), "A": (-R * c, R * s), "B": (R * c, -R * s), "C": (-R * c, -R * s), "T": (1.4 * R, -R), "U": (-1.4 * R, -R)}
    return P(f"${R}$ см радиустай хагас бөмбөрцөг аяга амсар хүртлээ усаар дүүрэн байв. Зурагт үзүүлснээр амсрын хавтгай нь хэвтээ хавтгайтай $30^\\circ$ өнцөг үүсгэтэл аягыг хазайлгахад зарим ус асгарав. Аяганд хэдэн см³ ус үлдсэн бэ? {CAP[0]} {PI[0]}", f"A bowl in the shape of a hemisphere of radius ${R}$ cm was full of water to the rim. As the figure shows, it was tilted until the plane of its rim made an angle of $30^\\circ$ with the horizontal, and some water ran out. How many cm³ of water are left in the bowl? {CAP[1]} {PI[1]}",
             un(p_(v), "cm³"), [(un(p_(half - v), "cm³"), "other-part", ("Энэ нь асгарсан усны эзэлхүүн.", "That is the volume of the water that ran out.")), (un(p_(half / 2), "cm³"), "linear", ("Усны гүн хагас болсон ч эзэлхүүн хагас болохгүй. Доод давхаргууд нарийн.", "The depth is halved, but not the volume. The lower layers are narrower.")), (un(p_(half * Q(2, 3)), "cm³"), "angle-ratio", ("Эзэлхүүнийг өнцгийн харьцаагаар хуваажээ. Эзэлхүүн өнцөгтэй пропорционал биш.", "The volume was shared in the ratio of the angles. It is not proportional to the angle."))],
             (f"Усны түвшин амсрын хамгийн доод цэгт байна. Бөмбөрцгийн төв түүнээс ${R} \\cdot \\sin 30^\\circ = {rat(h)}$ см дээр тул үлдсэн ус ${R} - {rat(h)} = {rat(h)}$ см өндөртэй сегмент. $V = \\pi \\cdot {rat(h)}^2 \\cdot ({R} - {rat(h/3)}) = {pi_(v)}$ см³.", f"The water is level with the lowest point of the rim. The centre of the sphere is ${R} \\cdot \\sin 30^\\circ = {rat(h)}$ cm above it, so the water left is a cap of height ${R} - {rat(h)} = {rat(h)}$ cm. $V = \\pi \\cdot {rat(h)}^2 \\cdot ({R} - {rat(h/3)}) = {pi_(v)}$ cm³."),
             ("Хазайсан аяганд усны гадаргуу хэвтээ хэвээр. Бөмбөрцгийн төвөөс усны гадаргуу хүртэлх зайг олоорой.", "The surface of the water stays level in the tilted bowl. Find how far the centre of the sphere is above it."), [f"Eq(({R}*(1-sin(pi/6)))**2*({R}-{R}*(1-sin(pi/6))/3), {S(v)})", f"Eq(integrate({R}**2-x**2, (x, Rational({R},2), {R})), {S(v)})"],
             fig=fig(pts, [arc("O", R, 210, 330, fill=True), arc("O", R, 150, 330), seg("A", "B"), seg("C", "B", color="accent"), seg("U", "T"), ang("B", "A", "C", "30°")], h=170))


@Z.kind("figure", 5, [6, 12, 18])
def _(L):
    v = Q(L ** 3, 6)
    x = L // 2
    R = x * 1.35
    r = sqrt(R * R - x * x)
    t = float(sp.deg(sp.asin(x / R)))
    side = {(s, i): (s * R * cos(radians(t * i / 20)), R * sin(radians(t * i / 20))) for s in (1, -1) for i in range(-20, 21)}
    pts = {"O": (0, 0), "B": (r, -x), "C": (r, x), **{f"{'l' if s < 0 else 'r'}{i + 20}w": q for (s, i), q in side.items()}}
    wood = [polygon(*[f"{c}{i}w" for i in range(41)], fill=True) for c in "lr"]
    return P(f"Модон бөмбөгийг төвийг нь дайруулан нэвт өрөмдөж, цилиндр нүх гаргав. Нүхний урт ${L}$ см. Зурагт тэнхлэг огтлолыг үзүүлэв, будсан хэсэг нь үлдсэн мод. Бөмбөг ба нүхний радиусыг өгөөгүй ч үлдсэн модны эзэлхүүнийг олж болно. Түүнийг олоорой. {CAP[0]} {PI[0]}", f"A cylindrical hole is drilled right through the centre of a wooden ball. The hole is ${L}$ cm long. The figure shows the axial section; the shaded part is the wood that is left. The radii of the ball and of the hole are not given, but the volume of the wood left can still be found. Find it. {CAP[1]} {PI[1]}",
             un(p_(v), "cm³"), [(un(p_(8 * v), "cm³"), "diameter", ("Нүхний уртыг радиус болгожээ. Уртын хагасыг авна.", "The length of the hole was used as a radius. Half of it is needed.")), (un(p_(Q(L ** 3, 4)), "cm³"), "cylinder", ("Энэ нь өндөр ба диаметр нь нүхний урттай тэнцүү цилиндрийн эзэлхүүн.", "That is the volume of a cylinder whose height and diameter equal the length of the hole.")), (un(p_(v / 2), "cm³"), "half", ("Энэ нь үлдсэн модны зөвхөн хагас, төвөөс нэг талд байгаа хэсэг.", "That is only half of the wood left, the part on one side of the centre."))],
             (f"Нүхний хагас урт $x = {x}$, бөмбөгийн радиус $R$ гэе. Нүхний радиусын квадрат $R^2 - x^2$. Хассан хэсэг нь $2\\pi x(R^2 - x^2)$ эзэлхүүнтэй цилиндр ба $R - x$ өндөртэй хоёр сегмент. Эдгээрийг $\\frac{{4}}{{3}}\\pi R^3$ эзэлхүүнээс хасахад $R$ бүхий гишүүд хураагдаж $\\frac{{4}}{{3}}\\pi x^3$ үлдэнэ. $\\frac{{4}}{{3}}\\pi \\cdot {x}^3 = {pi_(v)}$ см³.", f"Let half the hole be $x = {x}$ and the radius of the ball $R$. The square of the radius of the hole is $R^2 - x^2$. What is removed is a cylinder of volume $2\\pi x(R^2 - x^2)$ and two caps of height $R - x$. Taken from $\\frac{{4}}{{3}}\\pi R^3$, this leaves $\\frac{{4}}{{3}}\\pi x^3$: every term with $R$ cancels. $\\frac{{4}}{{3}}\\pi \\cdot {x}^3 = {pi_(v)}$ cm³."),
             ("Бөмбөгөөс цилиндр ба хоёр сегментийг хасаарай. Нүхний радиусыг бөмбөгийн $R$ радиусаар илэрхийлээрэй.", "Take a cylinder and two caps from the ball. Write the radius of the hole with the radius $R$ of the ball."), [f"Eq(simplify(Rational(4,3)*R**3 - {L}*(R**2-Rational({L},2)**2) - 2*(R-Rational({L},2))**2*(R-(R-Rational({L},2))/3)), {S(v)})"],
             fig=fig(pts, [*wood, arc("O", R, t, 180 - t, dashed=True), arc("O", R, 180 + t, 360 - t, dashed=True)], [("B", "C", L, 1)], h=190))


def diag_section(a, circles):
    """The section of a cube through two opposite upright edges, with circles (x, y, r) in it."""
    w = a * sqrt(2)
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, a), "D": (0, a), **{f"o{i}": (x, y) for i, (x, y, r) in enumerate(circles)}}
    return fig(pts, [*rect("A", "B", "C", "D"), *[circle(f"o{i}", r, color="accent") for i, (x, y, r) in enumerate(circles)]], h=180)


NODEN = ("Хариуг хуваарьгүй, хураангуй язгуур хэлбэрээр бичээрэй.", "Give the answer in simplest radical form with no denominator.")


@Z.kind("figure", 5, [2, 4, 12])
def _(a):
    R = Q(a, 2)
    x = float(R) * (2 - sqrt(3))
    same(sqrt(3) * (float(R) - x), float(R) + x)  # the centres lie on the space diagonal, R + x apart
    key = f"{a} - {sr(R, 3)}"
    return P(f"${a}$ ирмэгтэй кубд том бөмбөг багтжээ. Кубын нэг буланд жижиг бөмбөг байрлаж, том бөмбөг ба тэр булангийн гурван талсыг шүргэнэ. Зурагт кубын эсрэг хоёр босоо ирмэгийг дайрсан огтлолыг үзүүлэв. Жижиг бөмбөгийн радиусыг олоорой. {NODEN[0]}", f"A large ball is inscribed in a cube with edge ${a}$. A small ball sits in one corner of the cube and touches the large ball and the three faces at that corner. The figure shows the section through two opposite upright edges of the cube. Find the radius of the small ball. {NODEN[1]}",
             f"${key}$", [(f"${sr(R, 3)} - {rat(R)}$", "corner-gap", ("Энэ нь кубын оройгоос том бөмбөг хүртэлх зай. Жижиг бөмбөг оройд хүрэхгүй.", "That is the distance from the corner of the cube to the large ball. The small ball does not reach the corner.")),
                          (f"${F(sr(R, 3) + ' - ' + rat(R), 2) if R.p % 2 else sr(R / 2, 3) + ' - ' + rat(R / 2)}$", "gap-halved", ("Оройгоос том бөмбөг хүртэлх зайг хоёр хуваажээ. Жижиг бөмбөг ба оройн хооронд зай үлддэг.", "The gap from the corner to the large ball was halved. There is still room between the small ball and the corner.")),
                          (f"${rat(3*R)} - {sr(2*R, 2)}$", "flat", ("Энэ нь квадратын буланд байгаа жижиг тойргийн радиус. Кубын огторгуйн диагональд $\\sqrt{3}$ орно.", "That is the radius of a small circle in the corner of a square. The space diagonal of a cube has $\\sqrt{3}$."))],
             (f"Том радиус $R = {rat(R)}$, жижгийг $x$ гэе. Кубын оройгоос төвүүд хүртэлх зай $R\\sqrt{{3}}$ ба $x\\sqrt{{3}}$, төвүүдийн хоорондох зай $R + x$. $R\\sqrt{{3}} = x\\sqrt{{3}} + x + R$, эндээс $x = R \\cdot \\frac{{\\sqrt{{3}} - 1}}{{\\sqrt{{3}} + 1}} = R(2 - \\sqrt{{3}}) = {key}$.", f"The large radius is $R = {rat(R)}$; call the small one $x$. The centres are $R\\sqrt{{3}}$ and $x\\sqrt{{3}}$ from the corner and $R + x$ apart. $R\\sqrt{{3}} = x\\sqrt{{3}} + x + R$, which gives $x = R \\cdot \\frac{{\\sqrt{{3}} - 1}}{{\\sqrt{{3}} + 1}} = R(2 - \\sqrt{{3}}) = {key}$."),
             ("Хоёр төв ба кубын орой нэг огторгуйн диагональ дээр байна.", "The two centres and the corner lie on one space diagonal."), [f"Eq(simplify(sqrt(3)*({S(R)}-({a}-{S(R)}*sqrt(3))) - ({S(R)}+{a}-{S(R)}*sqrt(3))), 0)"],
             fig=diag_section(a, [(a / sqrt(2), a / 2, a / 2), (x * sqrt(2), x, x)]))


@Z.kind("figure", 5, [2, 4, 6])
def _(a):
    x = a * (3 - sqrt(3)) / 2
    same(sqrt(3) * (a - x), x)
    k = Q(a, 2)
    key = f"{rat(3*k)} - {sr(k, 3)}"
    den = "\\sqrt{3} + 1"
    return P(f"Бөмбөрцөг ${a}$ ирмэгтэй кубын нэг оройд нийлсэн гурван талсыг шүргэж, кубын эсрэг талын оройг дайрна. Зурагт энэ хоёр оройг дайрсан, эсрэг хоёр босоо ирмэгийг агуулсан огтлолыг үзүүлэв. Бөмбөрцгийн радиусыг олоорой. {NODEN[0]}", f"A sphere touches the three faces that meet at one corner of a cube with edge ${a}$, and it passes through the opposite corner of the cube. The figure shows the section through these two corners that contains two opposite upright edges. Find the radius of the sphere. {NODEN[1]}",
             f"${key}$", [(s_(k, 3), "other-ball", ("Энэ нь найман оройг дайрсан бөмбөрцгийн радиус. Тэр бөмбөрцөг талсуудыг шүргэхгүй.", "That is the radius of the sphere through all eight corners. That sphere does not touch the faces.")), (n(k), "other-ball", ("Энэ нь кубд багтсан бөмбөрцгийн радиус. Тэр бөмбөрцөг оройг дайрахгүй.", "That is the radius of the sphere inside the cube. That sphere does not pass through a corner.")), (f"${rat(2*a)} - {sr(a, 2)}$", "flat", ("Энэ нь квадратын хоёр талыг шүргэж, эсрэг оройг дайрсан тойргийн радиус. Кубын огторгуйн диагональд $\\sqrt{3}$ орно.", "That is the radius of a circle that touches two sides of a square and passes through the opposite corner. The space diagonal of a cube has $\\sqrt{3}$."))],
             (f"Радиус $r$ бол төв нь гурван талсаас $r$ зайд тул огторгуйн диагональ дээр оршино. Эхний оройгоос төв хүртэл $r\\sqrt{{3}}$, төвөөс эсрэг орой хүртэл $r$. $r\\sqrt{{3}} + r = {sr(a, 3)}$, $r = {F(sr(a, 3), den)} = {key}$.", f"If the radius is $r$, the centre is $r$ from three faces, so it lies on the space diagonal. It is $r\\sqrt{{3}}$ from the first corner and $r$ from the opposite one. $r\\sqrt{{3}} + r = {sr(a, 3)}$, $r = {F(sr(a, 3), den)} = {key}$."),
             ("Бөмбөрцгийн төв огторгуйн диагоналийг хоёр хэсэгт хуваана. Хэсэг бүрийг радиусаар илэрхийлээрэй.", "The centre of the sphere splits the space diagonal into two parts. Write each with the radius."), [f"Eq(simplify(sqrt(3)*({a}-(3-sqrt(3))*{S(k)}) - (3-sqrt(3))*{S(k)}), 0)"],
             fig=diag_section(a, [(x * sqrt(2), x, x)]))


PARTS = [A, B, C, D_, E, F_, G, H, Z]
