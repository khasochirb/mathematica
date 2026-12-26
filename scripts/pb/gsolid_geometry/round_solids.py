# -*- coding: utf-8 -*-
"""Solid Geometry · Cylinders and cones.

Skill: turn a round solid into a flat drawing (an axial section, a section
parallel to the axis, a net) and read its lengths, areas and volumes there.
What goes wrong: a lid too many, the area of the base taken for its
circumference, half a chord used as the whole, the height taken for the
generator, the radius of the sector taken for the radius of the base, the two
radii of a frustum averaged.
Can do it: find the area of a section that misses the axis, unroll a surface
for a shortest path, run a frustum or a cone backwards from its volume, and
tell what a turned flat shape becomes.

Every figure is drawn from its own lengths; the lengths are asserted.
"""
from math import acos, asin, atan, cos, degrees, isclose, pi, radians, sin, sqrt

from bank_kit import WHY, F, P, Part, Q, S, W, ang, arc, big, circle, dec, geo_fig, note, polygon, rat, seg

UNIT, PREFIX = "cylinders-and-cones", "sol-cc"
TITLE = ("Цилиндр ба конус", "Cylinders & Cones")
BLURB = ("Цилиндр, конус, огтлогдсон конусын огтлол, дэлгээс, гадаргуу ба эзэлхүүн, эргэлтийн бие, гадаргуу дээрх хамгийн богино зам.",
         "Sections, nets, surface areas and volumes of cylinders, cones and truncated cones, solids of revolution, and shortest paths on a curved surface.")
MASTERY = {
    "skill": ("Цилиндр, конус, огтлогдсон конусыг огтлол ба дэлгээсээр нь хавтгай дүрс болгож, урт, гадаргуу, эзэлхүүнийг нь олно.",
              "Turn a cylinder, a cone or a truncated cone into a flat figure by a section or a net, and find its lengths, surface and volume."),
    "mistakes": [
        ("Дэлгээсийн уртад суурийн тойргийн уртын оронд дугуйн талбайг авах.", "Taking the area of the base for its circumference as the length of the net."),
        ("Хөвчийн хагасыг бүтэн хөвч гэж авах.", "Taking half of a chord for the whole chord."),
        ("Конусын хажуу гадаргууд байгуулагчийн оронд өндрийг авах.", "Using the height in place of the generator in the curved surface of a cone."),
        ("Секторын радиусыг конусын суурийн радиус гэж авах.", "Taking the radius of the sector for the base radius of the cone."),
        ("Огтлогдсон конусын хоёр радиусыг дундажлаад цилиндр шиг бодох.", "Averaging the two radii of a truncated cone and treating it as a cylinder."),
    ],
    "canDo": ("Тэнхлэгийг дайраагүй огтлолын талбайг олж, гадаргууг дэлгэж хамгийн богино замыг бодож, эзэлхүүнээс нь хэмжээсийг буцааж олж, хавтгай дүрс эргэхэд гарах биетийг танина.",
              "Find the area of a section that misses the axis, unroll a surface for a shortest path, find a length back from a volume, and tell which solid a turned flat shape makes."),
}
WHY.update({
    "no-third": ("Конусын эзэлхүүний $\\frac{1}{3}$-ийг мартжээ.", "The $\\frac{1}{3}$ in the volume of a cone was forgotten."),
    "diameter": ("Радиус ба диаметрийг сольжээ.", "The radius and the diameter were mixed up."),
    "lids": ("Суурийн тоог буруу авчээ. Аль суурь нь байгааг дахин тоолоорой.", "The number of bases is wrong. Count again which ones are really there."),
    "side-only": ("Энэ нь зөвхөн хажуу гадаргуу.", "That is only the curved surface."),
    "volume": ("Энэ нь эзэлхүүнийг бодож гарсан тоо. Гадаргуугийн талбайг асуусан.", "That number comes from the volume. The question asks for an area."),
    "not-squared": ("Радиусыг квадрат зэрэгт дэвшүүлээгүй байна.", "The radius was not squared."),
    "no-root": ("Энэ нь квадрат нь. Язгуур аваагүй байна.", "That is the square. The square root was not taken."),
    "half-chord": ("Энд хөвчийн хагасыг бүтэн хөвч гэж авчээ.", "Half of the chord was taken for the whole chord."),
    "axial": ("Энэ нь тэнхлэг огтлолын талбай.", "That is the area of the axial section."),
    "distance-as-chord": ("Тэнхлэг хүртэлх зайг хөвчийн хагас гэж авчээ.", "The distance to the axis was taken for half of the chord."),
    "height-as-slant": ("Байгуулагч хэрэгтэй газар өндрийг авчээ.", "The height was used where the generator is needed."),
    "slant-as-height": ("Өндөр хэрэгтэй газар байгуулагчийг авчээ.", "The generator was used where the height is needed."),
    "generator": ("Энэ нь байгуулагч.", "That is the generator."),
    "no-pythagoras": ("Уртуудыг шууд хасжээ. Тэгш өнцөгт гурвалжинд Пифагорын теорем хэрэглэнэ.", "The lengths were simply subtracted. Use the Pythagorean theorem in the right triangle."),
    "halfway": ("Энэ нь завсрын үр дүн. Бодолтоо үргэлжлүүлээрэй.", "That is a step on the way. Go on from there."),
    "student": ("Энэ нь алдаатай бодолтын хариу.", "That is the result of the faulty solution."),
    "inverted": ("Харьцааг урвуугаар нь авчээ.", "The ratio was used upside down."),
    "doubled": ("Хоёр дахин их гарчээ. Илүү үржүүлсэн $2$-ыг олоорой.", "That is twice the right value. Look for an extra factor $2$."),
    "halved": ("Хоёр дахин бага гарчээ. Дутуу $2$-ыг олоорой.", "That is half of the right value. Look for a missing factor $2$."),
    "no-half": ("Гурвалжны талбайн $\\frac{1}{2}$-ийг мартжээ.", "The $\\frac{1}{2}$ in the area of a triangle was forgotten."),
    "wrong-word": ("Өөр өөр хэмжээтэй хэд хэдэн биет дээр шалгаарай.", "Test it on several solids of different sizes."),
    "no-mixed": ("Томьёоны $Rr$ гишүүнийг орхижээ.", "The term $Rr$ of the formula was left out."),
    "full-turn": ("Шоргоолж хагас тойрог явна. Энд бүтэн тойргийг авчээ.", "The ant goes half way around. The whole circle was used here."),
})
PI = ("Хариуг $\\pi$-ээр илэрхийлээрэй.", "Give the answer in terms of $\\pi$.")
ROOT = ("Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", "Give the answer in simplest radical form.")
PIROOT = ("Хариуг $\\pi$-ээр, хураангуй язгуур хэлбэрээр бичээрэй.", "Give the answer in terms of $\\pi$, in simplest radical form.")
WORD3 = ("Хариуг «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгээр бичээрэй.", "Answer with one of the words always, sometimes, never.")
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
PIC = "\\pi"


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pi_(v):
    v = Q(v)
    top = PIC if v.p == 1 else f"{v.p}\\pi"
    return top if v.q == 1 else F(top, v.q)


def p_(v):
    return f"${pi_(v)}$"


def sr(k, m, tail=""):
    """k times the root of the whole number m, simplified, as printed."""
    k = Q(k)
    for i in range(40, 1, -1):
        if m % (i * i) == 0:
            k, m = k * i, m // (i * i)
    if m == 1:
        return pi_(k) if tail else rat(k)
    top = ("" if k.p == 1 else str(k.p)) + f"\\sqrt{{{m}}}" + tail
    return top if k.q == 1 else F(top, k.q)


def s_(k, m, tail=""):
    return f"${sr(k, m, tail)}$"


def tight(v):
    """A decimal when it ends, otherwise a fraction."""
    v = Q(v)
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return dec(v) if q == 1 else rat(v)


def add(*t):
    """Sentences with the empty ones left out."""
    return " ".join(x for x in t if x)


def same(a, b):
    assert isclose(float(a), float(b), abs_tol=1e-6), (float(a), float(b))


def pyth(a, b, c):
    assert Q(a) ** 2 + Q(b) ** 2 == Q(c) ** 2, (a, b, c)


K = 0.22  # how flat a level circle looks


def rim(r, deg, z=0.0):
    """The point of a level circle at `deg` (0 on the right, -90 in front)."""
    return (r * cos(radians(deg)), z + K * r * sin(radians(deg)))


def ring(at, r, low=False, k=K, **kw):
    """A level circle; low=True: the back half is hidden."""
    r = float(r)
    return [arc(at, r, 180, 360, ry=k * r, **kw), arc(at, r, 0, 180, ry=k * r, dashed=True, **kw)] if low else [circle(at, r, ry=k * r, **kw)]


def draw(pts, objs, labs=(), show=(), height=185):
    """labs: (p, q, text, side[, part]) a text beside p-q, at its middle or at `part` of the way; side=1 left of the way p to q, -1 right of it.
    show: ids to letter, or {id: letter} ("" for a bare dot)."""
    P2 = {k: (float(a), float(b)) for k, (a, b) in pts.items()}
    xs, ys = [p[0] for p in P2.values()], [p[1] for p in P2.values()]
    for o in objs:
        if o["kind"] in ("circle", "arc"):
            (x, y), r = P2[o["at"]], o["r"]
            xs += [x - r, x + r]
            ys += [y - o.get("ry", r), y + o.get("ry", r)]
    px = max((max(xs) - min(xs)) / 250, (max(ys) - min(ys)) / (height - 30))  # about one pixel
    more = []
    for i, (a, b, text, side, *part) in enumerate(labs):
        w = part[0] if part else .5
        (x1, y1), (x2, y2) = P2[a], P2[b]
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        nx, ny = -(y2 - y1) / d, (x2 - x1) / d
        far = (8 + 3.2 * len(str(text)) * abs(nx) + 3 * abs(ny)) * px * side
        P2[f"t{i}_"] = (x1 + w * (x2 - x1) + nx * far, y1 + w * (y2 - y1) + ny * far)
        more.append(note(f"t{i}_", text))
    f = geo_fig(P2, [*objs, *more], show=list(show), height=height)
    if isinstance(show, dict):
        for p in f["geo"]["points"]:
            if p["id"] in show:
                p["label"] = show[p["id"]]
    return f


def shade(*pts):
    """A shaded section. Its outline is dashed, as inside the solid; the edges in view are drawn over it as plain segments."""
    return polygon(*pts, fill=True, dashed=True)


def cyl(r, h, pts=None, extra=(), labs=(), show=(), height=185):
    """O, T the centres; A, B bottom left and right; D, C above them."""
    r, h = float(r), float(h)
    p = {"O": (0, 0), "T": (0, h), "A": (-r, 0), "B": (r, 0), "C": (r, h), "D": (-r, h), "U": (0, h + K * r), "V": (r, h + K * r), **(pts or {})}
    return draw(p, [*ring("O", r, True), *ring("T", r), seg("A", "D"), seg("B", "C"), *extra], labs, show, height)


def con(r, h, pts=None, extra=(), labs=(), show=(), height=190, top=0, k=K, touch=False):
    """A cone with tip S, or with top=r2 a truncated one: T the upper centre, D and C the ends of the upper diameter.
    touch=True: the sides touch the base circle, so every point of the surface lies between them; otherwise they end at the diameter."""
    r, h, t = float(r), float(h), float(top)
    p = {"O": (0, 0), "A": (-r, 0), "B": (r, 0), **({"T": (0, h), "C": (t, h), "D": (-t, h), "U": (0, h + k * t), "V": (t, h + k * t)} if t else {"S": (0, h)}), **(pts or {})}
    side = [seg("A", "D"), seg("B", "C"), *ring("T", t, k=k)] if t else [seg("A", "S"), seg("B", "S")]
    base = ring("O", r, True, k)
    if touch:
        a = degrees(asin(k * r / h))
        p |= {"A": rim(r, 180 - a), "B": rim(r, a)}
        base = [arc("O", r, 180 - a, 360 + a, ry=k * r), arc("O", r, a, 180 - a, ry=k * r, dashed=True)]
    return draw(p, [*base, *side, *extra], labs, show, height)


def hid(deg):
    """Dashed when the point of the circle at `deg` is at the back."""
    return {"dashed": True} if 0 < deg % 360 < 180 else {}


def front(p, q, deg):
    """The edge p-q when it is in view; at the back the dashed outline of the section shows it."""
    return [] if hid(deg) else [seg(p, q)]


def chord(r, half, mid):
    """The ends of a chord of the base circle, its middle, and the two directions; `mid` points from the centre to the middle."""
    b = degrees(acos(sqrt(r * r - half * half) / r))
    p, q = rim(r, mid - b), rim(r, mid + b)
    return p, q, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), mid - b, mid + b


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Цилиндрийн гадаргуу ба дэлгээс", "Surface and net of a cylinder"),
         ("Хэдэн суурь тооцохыг эхэлж тогтоогоорой.", "Decide first how many bases are to be counted."),
         ("Цилиндрийн хажуу ба бүтэн гадаргууг дэлгээсээр нь олох.", "Find the curved and the total surface of a cylinder from its net."),
         ("Хажуу гадаргуу $2\\pi rh$ нь урт нь $2\\pi r$, өргөн нь $h$ тэгш өнцөгт. Суурь бүр $\\pi r^2$ нэмнэ. Энд $r$ нь радиус, $h$ нь өндөр.", "The curved surface $2\\pi rh$ is a rectangle $2\\pi r$ long and $h$ wide. Each base adds $\\pi r^2$. Here $r$ is the radius and $h$ the height."))


@A.kind("figure", 1, [(3, 8), (4, 10), (5, 6)])
def _(r, h):
    t = 2 * r * h + r * r
    fig = lambda u: cyl(r, h, extra=[seg("T", "C")], labs=[("B", "C", f"{h} {u}", -1), ("U", "V", f"{r} {u}", 1)], show={"T": ""})
    return P(f"Зурагт таггүй цилиндр аяга өгөв. Гадна талыг нь ёроолтой нь хамт будна. Хэдэн см² талбай будах вэ? {PI[0]}", f"The figure shows a cup in the shape of a cylinder with no lid. Its outside is painted, with the bottom. How many cm² are painted? {PI[1]}",
             p_(t), [(p_(2 * r * h + 2 * r * r), "lids"), (p_(2 * r * h), "side-only"), (p_(r * r * h), "volume")],
             (f"Хажуу гадаргуу $2\\pi \\cdot {r} \\cdot {h} = {2*r*h}\\pi$. Нэг ёроол $\\pi \\cdot {r}^2 = {r*r}\\pi$. Нийт ${t}\\pi$ см².", f"The curved surface is $2\\pi \\cdot {r} \\cdot {h} = {2*r*h}\\pi$. The bottom is $\\pi \\cdot {r}^2 = {r*r}\\pi$. In all ${t}\\pi$ cm²."),
             ("Аяганд хэдэн суурь байна вэ?", "How many bases does the cup have?"), [f"Eq(2*pi*{r}*{h} + pi*{r}**2, {t}*pi)"], fig=(fig("см"), fig("cm")))


@A.kind("compare", 2, [(3, 1, 1), (4, 2, 1), (5, 1, 2)])
def _(r, c, m):
    t = (2 * c + m) * r * r
    return P(f"Радиус нь ${r}$, өндөр нь хоорондоо тэнцүү цилиндр биетүүд байна: битүү лааз ${c}$, таггүй аяга ${m}$, хоёр тал нь онгорхой хоолой ${c+m}$. Лааз, аяганы гадна гадаргуугийн нийлбэр хоолойн гадна гадаргуугийн нийлбэрээс хэдээр их вэ? {PI[0]}",
             f"Some cylinders all have radius ${r}$ and equal heights. The number of closed cans is ${c}$, of cups with no lid ${m}$, and of pipes open at both ends ${c+m}$. By how much is the outer surface of the cans and cups together greater than that of the pipes? {PI[1]}",
             p_(t), [(p_((c + m) * r * r), "lids"), (p_((2 * c + 2 * m) * r * r), "lids"), (p_((2 * c + m) * r), "not-squared")],
             (f"Хоёр талд ижил ${c+m}$ хажуу гадаргуу байгаа тул хасагдана. Үлдэх дугуй суурийн тоо $2 \\cdot {c} + {m} = {2*c+m}$. ${2*c+m} \\cdot \\pi \\cdot {r}^2 = {t}\\pi$.", f"Both sides have the same ${c+m}$ curved surfaces, which cancel. The number of round bases left is $2 \\cdot {c} + {m} = {2*c+m}$. ${2*c+m} \\cdot \\pi \\cdot {r}^2 = {t}\\pi$."),
             ("Өндөр хэрэггүй. Хоёр талд ижил байгаа гадаргууг хасаад юу үлдэхийг хараарай.", "The height is not needed. Cancel the surfaces that both sides share and see what is left."), [f"Eq(expand({c}*(2*pi*{r}*h+2*pi*{r}**2) + {m}*(2*pi*{r}*h+pi*{r}**2) - {c+m}*2*pi*{r}*h), {t}*pi)"])


@A.kind("figure", 2, [(5, 2), (4, Q(3, 2)), (10, 3)])
def _(r, ov):
    L = Q(628, 100) * r + ov
    c = L - ov
    v, b = float(L), float(L - ov)
    fig = lambda u: draw({"A": (0, 0), "B": (v, 0), "C": (v, .36 * v), "D": (0, .36 * v), "E": (b, 0), "G": (b, .36 * v)},
                         [polygon("E", "B", "C", "G", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("E", "G", dashed=True)],
                         [("A", "B", f"{dec(L)} {u}", -1), ("G", "C", f"{dec(ov)} {u}", 1)], height=140)
    return P(f"Лаазны шошгыг хуулж дэлгэхэд ${dec(L)}$ см урт тэгш өнцөгт болов. Лааз дээр байхад нь шошгоны хоёр зах ${dec(ov)}$ см давхцаж наалдсан байжээ. Лаазны суурийн радиус хэдэн см вэ? $\\pi \\approx 3.14$ гэж аваарай.",
             f"The label of a can is peeled off and laid flat. It is a rectangle ${dec(L)}$ cm long. On the can its two ends overlapped by ${dec(ov)}$ cm. What is the base radius of the can in cm? Take $\\pi \\approx 3.14$.",
             n(r), [(n(2 * r), "diameter"), (f"${round(float(L/Q(628,100)), 1)}$", "overlap", ("Давхцсан хэсгийг хасаагүй байна.", "The overlap was not taken away.")), (f"${dec(c)}$", "halfway", ("Энэ нь суурийн тойргийн урт.", "That is the circumference of the base."))],
             (f"Суурийн тойргийн урт ${dec(L)} - {dec(ov)} = {dec(c)}$ см. $r = {dec(c)} : (2 \\cdot 3.14) = {r}$ см.", f"The circumference of the base is ${dec(L)} - {dec(ov)} = {dec(c)}$ cm. $r = {dec(c)} : (2 \\cdot 3.14) = {r}$ cm."),
             ("Лаазыг яг нэг тойрох урт хэд вэ?", "How long is exactly one turn around the can?"), [f"Eq({S(L)} - {S(ov)}, 2*Rational(314,100)*{r})"], fig=(fig("см"), fig("cm")))


@A.kind("find-the-mistake", 2, [(4, 6), (3, 5), (5, 4)])
def _(r, h):
    t, w = 2 * r * h + 2 * r * r, r * r * h + 2 * r * r
    return P(f"Битүү цилиндрийн радиус ${r}$, өндөр ${h}$. Тэнүүн: «Дэлгээсийн тэгш өнцөгтийн урт нь $\\pi \\cdot {r}^2 = {r*r}\\pi$, өргөн нь ${h}$. Хоёр суурийг нэмбэл ${r*r}\\pi \\cdot {h} + 2 \\cdot {r*r}\\pi = {w}\\pi$» гэв. Алдааг засаж, бүтэн гадаргуугийн талбайг олоорой. {PI[0]}",
             f"A closed cylinder has radius ${r}$ and height ${h}$. Tenuun says, “The rectangle of the net is $\\pi \\cdot {r}^2 = {r*r}\\pi$ long and ${h}$ wide. With the two bases that makes ${r*r}\\pi \\cdot {h} + 2 \\cdot {r*r}\\pi = {w}\\pi$.” Correct the mistake and find the total surface area. {PI[1]}",
             p_(t), [(p_(w), "student"), (p_(2 * r * h), "side-only"), (p_(2 * r * h + r * r), "lids")],
             (f"Тэгш өнцөгтийн урт нь суурийн талбай биш, тойргийн урт: $2\\pi \\cdot {r} = {2*r}\\pi$. ${2*r}\\pi \\cdot {h} + 2 \\cdot {r*r}\\pi = {t}\\pi$.", f"The length of the rectangle is the circumference of the base, not its area: $2\\pi \\cdot {r} = {2*r}\\pi$. ${2*r}\\pi \\cdot {h} + 2 \\cdot {r*r}\\pi = {t}\\pi$."),
             ("Дэлгээсийн тэгш өнцөгт суурийн захыг тойрно. Тэр захын урт хэд вэ?", "The rectangle of the net goes around the edge of the base. How long is that edge?"), [f"Eq(2*pi*{r}*{h}+2*pi*{r}**2, {t}*pi)"])


@A.kind("figure", 3, [(4, 3), (5, 4), (3, 5)])
def _(k, r):
    D_ = 2 * (k - 1) * r * r
    pts = {f"c{i}": (0, 3 * r * i / k) for i in range(1, k)}
    cuts = [o for i in range(1, k) for o in ring(f"c{i}", r, True, color="accent")]
    return P(f"Цилиндр гуалинг сууриудтай нь параллель хөрөөдөж ${k}$ ижил хэсэг болгов. Бүх хэсгийн бүтэн гадаргуугийн нийлбэр нь гуалингийн бүтэн гадаргуугаас их, ялгавар нь ${D_}\\pi$ дм². Гуалингийн радиус хэдэн дм вэ?", f"A log in the shape of a cylinder is sawn parallel to its bases into ${k}$ equal pieces. The total surface of all the pieces together is greater than that of the log, and the difference is ${D_}\\pi$ dm². What is the radius of the log in dm?",
             n(r), [(s_(1, 2 * r * r), "one-face", ("Зүсэлт бүрд хоёр шинэ дугуй гарна. Нэгийг нь л тооцжээ.", "Each cut makes two new discs. Only one was counted.")), (n(2 * r), "diameter"), (n(r * r), "no-root")],
             (f"${k}$ хэсэг болгоход ${k-1}$ зүсэлт хийнэ. Зүсэлт бүр хоёр дугуй нэмнэ: ${2*(k-1)}\\pi r^2 = {D_}\\pi$. $r^2 = {r*r}$, $r = {r}$ дм.", f"${k}$ pieces need ${k-1}$ cuts. Each cut adds two discs: ${2*(k-1)}\\pi r^2 = {D_}\\pi$. $r^2 = {r*r}$, $r = {r}$ dm."),
             ("Хэдэн зүсэлт хийсэн бэ? Нэг зүсэлт ямар шинэ гадаргуу үүсгэх вэ?", "How many cuts were made? What new surface does one cut make?"), [f"Eq(2*({k}-1)*pi*{r}**2, {D_}*pi)"], fig=cyl(r, 3 * r, pts, cuts))


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    st = [("Цилиндрийн хажуу гадаргуу хоёр суурийнхаа талбайн нийлбэрээс их байна.", "The curved surface of a cylinder is greater than the sum of the areas of its two bases."),
          ("Цилиндрийн радиусыг хоёр дахин багасгаж, өндрийг нь хоёр дахин ихэсгэхэд хажуу гадаргуу өөрчлөгдөхгүй.", "When the radius of a cylinder is halved and its height is doubled, the curved surface stays the same."),
          ("Цилиндрийн хажуу гадаргуу тэнхлэг огтлолынхоо талбайгаас бага байна.", "The curved surface of a cylinder is less than the area of its axial section.")][i]
    k = [1, 0, 2][i]
    why = [("$2\\pi rh > 2\\pi r^2$ нь $h > r$ үед л үнэн. Өндөр нь радиусаасаа бага бол худал.", "$2\\pi rh > 2\\pi r^2$ holds only when $h > r$. It is false when the height is less than the radius."),
           ("$2\\pi \\cdot \\frac{r}{2} \\cdot 2h = 2\\pi rh$. Ямар ч $r$, $h$-д тэнцүү.", "$2\\pi \\cdot \\frac{r}{2} \\cdot 2h = 2\\pi rh$. This holds for every $r$ and $h$."),
           ("Хажуу гадаргуу $2\\pi rh$, тэнхлэг огтлол $2rh$. $\\pi > 1$ тул эхнийх нь дандаа их.", "The curved surface is $2\\pi rh$ and the axial section is $2rh$. Since $\\pi > 1$, the first is always larger.")][i]
    ch = [["2*pi*1*5 > 2*pi*1**2", "2*pi*5*1 < 2*pi*5**2"], ["Eq(2*pi*(r/2)*(2*h), 2*pi*r*h)"], ["Eq(2*pi*r*h/(2*r*h), pi)", "pi > 1"]][i]
    return P(f"«{st[0]}» Энэ хэзээ үнэн бэ? {WORD3[0]}", f"“{st[1]}” When is this true? {WORD3[1]}", WORDS[k], [(w, "wrong-word") for j, w in enumerate(WORDS) if j != k] + [(("мэдэх боломжгүй", "cannot be known"), "wrong-word")], why,
             ("Хоёр талбайг $r$, $h$-ээр бичиж харьцуулаарай.", "Write both areas with $r$ and $h$ and compare them."), ch)


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Цилиндрийн огтлол", "Sections of a cylinder"),
         ("Огтлолын өргөн нь суурийн тойргийн хөвч байна. Суурийг дээрээс нь харж зураарай.", "The width of the section is a chord of the base. Draw the base from above."),
         ("Цилиндрийн тэнхлэг огтлол ба тэнхлэгтэй параллель огтлолыг бодох.", "Work with the axial section of a cylinder and with sections parallel to its axis."),
         ("Тэнхлэгээс $d$ зайд орших огтлолын хагас өргөн $\\sqrt{r^2 - d^2}$, энд $r$ нь суурийн радиус.", "At distance $d$ from the axis, half the width of the section is $\\sqrt{r^2 - d^2}$, where $r$ is the base radius."))


@B.kind("figure", 1, [(13, 5, 12), (25, 7, 24), (17, 8, 15)])
def _(e, h, w):
    pyth(h, w, e)
    r = Q(w, 2)
    return P(f"Зурагт цилиндрийн тэнхлэг огтлолыг будсан. Огтлолын диагональ ${e}$, цилиндрийн өндөр ${h}$. Суурийн радиусыг олоорой.", f"The axial section of a cylinder is shaded in the figure. Its diagonal is ${e}$ and the height of the cylinder is ${h}$. Find the base radius.",
             n(r), [(n(w), "diameter"), (n(Q(e, 2)), "half-diagonal", ("Энэ нь диагоналийн хагас.", "That is half of the diagonal.")), (n(e - h), "no-pythagoras")],
             (f"Огтлолын өргөн $\\sqrt{{{e}^2 - {h}^2}} = {w}$. Энэ нь диаметр тул $r = {rat(r)}$.", f"The section is $\\sqrt{{{e}^2 - {h}^2}} = {w}$ wide. That is a diameter, so $r = {rat(r)}$."),
             ("Тэнхлэг огтлолын өргөн суурийн ямар хэрчим вэ?", "What segment of the base is the width of the axial section?"), [f"Eq(sqrt({e}**2-{h}**2)/2, {S(r)})"],
             fig=cyl(w / 2, h, extra=[shade("A", "B", "C", "D"), seg("D", "C"), seg("A", "C", dashed=True, color="accent")], labs=[("A", "C", e, 1, .3), ("B", "C", h, -1)]))


def par_fig(r, half, h, d, mid=-40, label=True):
    """A cylinder with a shaded section parallel to the axis, at distance d from it."""
    p, q, m, a, b = chord(r, half, mid)
    pts = {"P": p, "Q": q, "p": (p[0], p[1] + h), "q": (q[0], q[1] + h), "M": m}
    return cyl(r, h, pts, [shade("P", "Q", "q", "p"), seg("p", "q"), *front("P", "p", a), *front("Q", "q", b),
                           seg("O", "M", dashed=True, color="accent"), ang("M", "O", "Q", right=True)], [("O", "M", d, 1)] if label else [], ["O"])


@B.kind("figure", 1, [(5, 3, 7), (10, 6, 5), (13, 12, 6)])
def _(r, d, h):
    c = int(sqrt(r * r - d * d))
    pyth(c, d, r)
    v = 2 * c * h
    return P(f"Цилиндрийн радиус ${r}$, өндөр ${h}$. Зурагт тэнхлэгтэй нь параллель, тэнхлэгээс ${d}$ зайтай хавтгайгаар огтолсныг үзүүлэв. Огтлолын талбайг олоорой.", f"A cylinder has radius ${r}$ and height ${h}$. The figure shows its section by a plane parallel to the axis at distance ${d}$ from it. Find the area of the section.",
             n(v), [(n(c * h), "half-chord"), (n(2 * r * h), "axial"), (n(2 * d * h), "distance-as-chord")],
             (f"Хөвчийн хагас $\\sqrt{{{r}^2 - {d}^2}} = {c}$, хөвч ${2*c}$. Талбай ${2*c} \\cdot {h} = {v}$.", f"Half of the chord is $\\sqrt{{{r}^2 - {d}^2}} = {c}$ and the chord is ${2*c}$. The area is ${2*c} \\cdot {h} = {v}$."),
             ("Суурийн төвөөс хөвчид перпендикуляр буулгаарай. Хөвч хоёр тэнцүү хэсэгт хуваагдана.", "Drop a perpendicular from the centre of the base to the chord. It cuts the chord in half."), [f"Eq(2*sqrt({r}**2-{d}**2)*{h}, {v})"], fig=par_fig(r, c, h, d))


@B.kind("reverse", 2, [(3, 4, 5), (5, 12, 13), (8, 6, 10)])
def _(d, c, r):
    pyth(d, c, r)
    h = 2 * c
    v = 2 * r * h
    return P(f"Цилиндрийг тэнхлэгээс нь ${d}$ зайд тэнхлэгтэй нь параллель хавтгайгаар огтлоход ${h*h}$ талбайтай квадрат гарав. Цилиндрийн хажуу гадаргуугийн талбайг олоорой. {PI[0]}", f"A plane parallel to the axis of a cylinder, at distance ${d}$ from it, cuts the cylinder in a square of area ${h*h}$. Find the curved surface area of the cylinder. {PI[1]}",
             p_(v), [(p_(2 * c * h), "half-chord", ("Хөвчийн хагасыг радиус гэж авчээ.", "Half of the chord was taken for the radius.")), (p_(2 * d * h), "distance-as-chord", ("Тэнхлэг хүртэлх зайг радиус гэж авчээ.", "The distance to the axis was taken for the radius.")), (p_(r * h), "halved")],
             (f"Квадратын тал ${h}$ тул өндөр ${h}$, хөвчийн хагас ${c}$. $r = \\sqrt{{{d}^2 + {c}^2}} = {r}$. $2\\pi \\cdot {r} \\cdot {h} = {v}\\pi$.", f"The side of the square is ${h}$, so the height is ${h}$ and half of the chord is ${c}$. $r = \\sqrt{{{d}^2 + {c}^2}} = {r}$. $2\\pi \\cdot {r} \\cdot {h} = {v}\\pi$."),
             ("Квадратын тал нэгэн зэрэг хоёр уртыг өгнө: өндөр ба хөвч.", "The side of the square gives two lengths at once: the height and the chord."), [f"Eq(2*pi*sqrt({d}**2+(sqrt({h*h})/2)**2)*sqrt({h*h}), {v}*pi)"], fig=par_fig(r, c, h, d, label=False))


@B.kind("figure", 2, [(6, 60, 5), (4, 120, 5), (4, 90, 6)])
def _(r, th, h):
    m = {60: 1, 120: 3, 90: 2}[th]
    same(r * sqrt(m), 2 * r * sin(radians(th / 2)))
    v = r * h
    e = lambda s: (r * cos(radians(-90 + s * th / 2)), r * sin(radians(-90 + s * th / 2)))
    fig = draw({"O": (0, 0), "P": e(-1), "Q": e(1)}, [circle("O", r), seg("P", "Q", color="accent"), seg("O", "P", dashed=True), seg("O", "Q", dashed=True), ang("O", "P", "Q", f"{th}°", right=False)], [("P", "O", r, 1)], ["O"], 180)
    return P(add(f"Цилиндрийн өндөр ${h}$. Тэнхлэгтэй нь параллель хавтгай суурийн тойргоос ${th}^\\circ$ нум тайрна. Зурагт суурийг дээрээс нь харуулав, радиус нь ${r}$. Огтлолын талбайг олоорой.", ROOT[0] if m > 1 else ""),
             add(f"The height of a cylinder is ${h}$. A plane parallel to its axis cuts off an arc of ${th}^\\circ$ from the circle of the base. The figure shows the base from above; its radius is ${r}$. Find the area of the section.", ROOT[1] if m > 1 else ""),
             s_(v, m), [(n(2 * v), "axial"), (s_(Q(v, 2), m), "half-chord"), (p_(Q(2 * r * th * h, 360)), "arc-as-chord", ("Нумын уртыг хөвчийн урт гэж авчээ.", "The length of the arc was taken for the length of the chord."))],
             (f"Хөвч ${sr(r, m)}$ урттай. Талбай ${sr(r, m)} \\cdot {h} = {sr(v, m)}$.", f"The chord is ${sr(r, m)}$ long. The area is ${sr(r, m)} \\cdot {h} = {sr(v, m)}$."),
             (f"Хоёр радиус ба хөвч ${th}^\\circ$ өнцөгтэй адил хажуут гурвалжин үүсгэнэ.", f"Two radii and the chord make an isosceles triangle with an angle of ${th}^\\circ$."), [f"Eq(2*{r}*sin(pi*{th}/360)*{h}, {v}*sqrt({m}))"], fig=fig)


@B.kind("compare", 3, [(3, 5, 40), (1, 2, 20), (12, 13, 26)])
def _(p, q, A0):
    m, base, k = q * q - p * p, Q(A0, q), Q(p, q)
    fr = sr(Q(1, q), m)
    return P(add(f"Цилиндрийн тэнхлэг огтлолын талбай ${A0}$. Тэнхлэгтэй параллель өөр нэг хавтгай тэнхлэгээс суурийн радиусын ${F(p, q)}$ хэсэгтэй тэнцүү зайд оршино. Энэ хавтгайгаар огтолсон огтлолын талбайг олоорой.", ROOT[0] if q == 2 else ""),
             add(f"The axial section of a cylinder has area ${A0}$. Another plane is parallel to the axis, and its distance from the axis is ${F(p, q)}$ of the base radius. Find the area of the section by this plane.", ROOT[1] if q == 2 else ""),
             s_(base, m), [(n(A0 * (1 - k)), "linear", ("Огтлолын өргөн зайнаас шугаман хамаарахгүй. Пифагорын теоремоор олно.", "The width of the section does not shrink in proportion to the distance. Find it with the Pythagorean theorem.")), (f"${tight(A0 * (1 - k * k))}$", "no-root", ("Язгуур аваагүй байна.", "The square root was not taken.")), (n(A0), "axial", ("Энэ нь тэнхлэг огтлолын талбай. Тэнхлэгээс холдох тусам огтлол нарийсна.", "That is the axial section. Farther from the axis the section is narrower."))],
             (f"$r$ нь радиус бол хөвч $2\\sqrt{{r^2 - \\left({F(p, q)}r\\right)^2}} = 2r \\cdot {fr}$. Өндөр ижил тул талбай ${A0} \\cdot {fr} = {sr(base, m)}$.", f"If $r$ is the radius, the chord is $2\\sqrt{{r^2 - \\left({F(p, q)}r\\right)^2}} = 2r \\cdot {fr}$. The height is the same, so the area is ${A0} \\cdot {fr} = {sr(base, m)}$."),
             ("Хоёр огтлол ижил өндөртэй. Зөвхөн өргөнийг нь харьцуулаарай.", "The two sections have the same height. Compare only their widths."), [f"Eq({A0}*sqrt(1-Rational({p},{q})**2), {S(base)}*sqrt({m}))"])


@B.kind("figure", 3, [(10, 5, 13, 12, 8), (5, 8, 10, 6, 4), (13, 24, 26, 10, 12)])
def _(r, h, e, w, d):
    pyth(h, w, e)
    pyth(Q(w, 2), d, r)
    p, q, m, a, b = chord(r, w / 2, -90)
    A3, B3 = (w / 2, d, h), (-w / 2, d, 0)  # both on the circles, and the line stays d from the axis x = y = 0
    same(A3[0] ** 2 + A3[1] ** 2, r * r), same(sqrt(sum((x - y) ** 2 for x, y in zip(A3, B3))), e)
    return P(f"Цилиндрийн радиус ${r}$, өндөр ${h}$. $A$ цэг дээд суурийн, $B$ цэг доод суурийн тойрог дээр байх ба $AB = {e}$. $AB$ хэрчмээс цилиндрийн тэнхлэг хүртэлх зайг олоорой.", f"A cylinder has radius ${r}$ and height ${h}$. The point $A$ is on the circle of the upper base and $B$ on the circle of the lower base, with $AB = {e}$. Find the distance between the segment $AB$ and the axis of the cylinder.",
             n(d), [(n(Q(w, 2)), "distance-as-chord", ("Энэ нь хөвчийн хагас. Төвөөс хөвч хүртэлх зай хэрэгтэй.", "That is half of the chord. The distance from the centre to the chord is needed.")), (n(r), "radius", ("Радиус нь $A$ ба $B$ цэгээс тэнхлэг хүртэлх зай. Хэрчмийн дунд хэсэг тэнхлэгт илүү ойр.", "The radius is the distance from $A$ and from $B$ to the axis. The middle of the segment is closer.")), (n(r - Q(w, 2)), "no-pythagoras")],
             (f"$A$-г доод суурьт проекцловол хөвчийн урт $\\sqrt{{{e}^2 - {h}^2}} = {w}$. Тэнхлэг энэ хөвчийг дайрсан босоо хавтгайтай параллель, зай нь $\\sqrt{{{r}^2 - {w//2}^2}} = {d}$.", f"Project $A$ onto the lower base: the chord is $\\sqrt{{{e}^2 - {h}^2}} = {w}$ long. The axis is parallel to the upright plane through this chord, at distance $\\sqrt{{{r}^2 - {w//2}^2}} = {d}$."),
             ("$AB$-г агуулсан, тэнхлэгтэй параллель хавтгай татаарай.", "Draw the plane through $AB$ that is parallel to the axis."), [f"Eq(sqrt({r}**2-({e}**2-{h}**2)/4), {d})"],
             fig=cyl(r, h, {"q": (p[0], p[1] + h), "Q": q}, [seg("O", "T", dashed=True), seg("q", "Q", dashed=True, color="accent")], show={"q": "A", "Q": "B"}))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Цилиндрийн эзэлхүүн", "Volume of cylinders"),
         ("Радиус квадрат зэрэгт орно. Нэгжээ эхлээд тэнцүүлээрэй.", "The radius is squared. Make the units agree first."),
         ("Цилиндр, налуу цилиндр, хоолой, ташуу зүсэгдсэн цилиндрийн эзэлхүүнтэй ажиллах.", "Work with volumes of upright, oblique, hollow and slantwise cut cylinders."),
         ("$V = \\pi r^2 h$, энд $r$ нь радиус, $h$ нь сууриудын хоорондын зай. $1$ литр $= 1000$ см³.", "$V = \\pi r^2 h$, where $r$ is the radius and $h$ the distance between the bases. $1$ litre $= 1000$ cm³."))


@C.kind("reverse", 1, [(20, Q(157, 100), 5), (10, Q(628, 1000), 8), (40, Q(5024, 1000), 4)])
def _(D_, V, h):
    r = D_ // 2
    a, cm3 = Q(314, 100) * r * r, V * 1000
    assert a * h == cm3
    return P(f"Дотор диаметр нь ${D_}$ см цилиндр тогоонд ${dec(V)}$ литр ус хийв. Усны гүн хэдэн см болох вэ? $\\pi \\approx 3.14$ гэж аваарай.", f"A pot is a cylinder with an inside diameter of ${D_}$ cm. ${dec(V)}$ litres of water are poured into it. How many cm deep is the water? Take $\\pi \\approx 3.14$.",
             n(h), [(f"${dec(Q(h, 4))}$", "diameter"), (f"${dec(Q(h, 10))}$", "units", ("$1$ литр нь $100$ биш, $1000$ см³.", "$1$ litre is $1000$ cm³, not $100$.")), (f"${dec(Q(h) * Q(314, 100))}$", "no-pi", ("Суурийн талбайд $\\pi$-г мартжээ.", "The $\\pi$ in the area of the base was forgotten."))],
             (f"${dec(V)}$ литр $= {rat(cm3)}$ см³. Суурийн талбай $3.14 \\cdot {r}^2 = {dec(a)}$ см². ${rat(cm3)} : {dec(a)} = {h}$ см.", f"${dec(V)}$ litres $= {rat(cm3)}$ cm³. The area of the base is $3.14 \\cdot {r}^2 = {dec(a)}$ cm². ${rat(cm3)} : {dec(a)} = {h}$ cm."),
             ("Литрийг см³ болгоод суурийн талбайд хуваагаарай.", "Turn the litres into cm³ and divide by the area of the base."), [f"Eq({S(V)}*1000/(Rational(314,100)*Rational({D_},2)**2), {h})"])


@C.kind("compare", 2, [(2, 3, 40), (3, 5, 27), (1, 4, 12)])
def _(p, q, v):
    w = Q(v * q, p)
    k = rat(Q(q, p))
    return P(f"Хоёр цилиндрийн хажуу гадаргуу тэнцүү, суурийн радиусуудын харьцаа ${p} : {q}$. Радиус багатай цилиндрийн эзэлхүүн ${v}$ бол нөгөөгийнх нь эзэлхүүнийг олоорой.", f"Two cylinders have equal curved surfaces, and their base radii are in the ratio ${p} : {q}$. The cylinder with the smaller radius has volume ${v}$. Find the volume of the other one.",
             n(w), [(n(Q(v * q * q, p * p)), "ratio-squared", ("Радиусын харьцааг квадрат зэрэгт дэвшүүлсэн ч өндрүүд нь өөр болохыг тооцоогүй байна.", "The ratio of the radii was squared, but the heights are different too.")), (n(Q(v * p, q)), "inverted"), (n(v), "equal", ("Хажуу гадаргуу тэнцүү байснаар эзэлхүүн тэнцүү болохгүй.", "Equal curved surfaces do not make equal volumes."))],
             (f"$S = 2\\pi rh$ нь хажуу гадаргуу бол $V = \\pi r^2 h = \\frac{{S \\cdot r}}{{2}}$. $S$ ижил тул эзэлхүүн радиустай пропорционал: ${v} \\cdot {k} = {rat(w)}$.", f"With the curved surface $S = 2\\pi rh$, $V = \\pi r^2 h = \\frac{{S \\cdot r}}{{2}}$. As $S$ is the same, the volume is proportional to the radius: ${v} \\cdot {k} = {rat(w)}$."),
             ("Эзэлхүүнийг хажуу гадаргуу ба радиусаар илэрхийлээрэй.", "Write the volume with the curved surface and the radius."), [f"Eq(simplify(({q}*k)**2*(1/({q}*k)) / (({p}*k)**2*(1/({p}*k))) * {v}), {S(w)})"])


@C.kind("multi-step", 2, [(3, 4), (5, 6), (6, 5)])
def _(r, h):
    a, b, v = 2 * r * r, 4 * r * h, r * r * h
    return P(f"Цилиндрийг суурьтай нь параллель хавтгайгаар хоёр хэсэг болгоход хэсгүүдийн бүтэн гадаргуугийн нийлбэр анхныхаас ${a}\\pi$-ээр их болно. Харин тэнхлэгийг нь дайрсан хавтгайгаар хоёр хэсэг болгоход анхныхаас {W(b, 'ins')} их болно. Цилиндрийн эзэлхүүнийг олоорой. {PI[0]}",
             f"When a cylinder is cut in two by a plane parallel to its base, the total surface of the two parts is ${a}\\pi$ more than that of the cylinder. When it is cut in two by a plane through its axis, it is ${b}$ more. Find the volume of the cylinder. {PI[1]}",
             p_(v), [(p_(2 * v), "one-face", ("Тэнхлэгээр зүсэхэд нэг биш, хоёр тэгш өнцөгт нэмэгдэнэ.", "A cut through the axis adds two rectangles, not one.")), (p_(2 * r * h), "side-only"), (p_(4 * v), "diameter")],
             (f"Эхний зүсэлт хоёр дугуй нэмнэ: $2\\pi r^2 = {a}\\pi$, $r = {r}$. Хоёр дахь нь хоёр тэгш өнцөгт нэмнэ: $2 \\cdot 2rh = {b}$, $h = {h}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {v}\\pi$.", f"The first cut adds two discs: $2\\pi r^2 = {a}\\pi$, $r = {r}$. The second adds two rectangles: $2 \\cdot 2rh = {b}$, $h = {h}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {v}\\pi$."),
             ("Зүсэлт бүр хоёр ижил шинэ гадаргуу үүсгэнэ. Тэдгээр нь ямар дүрстэй вэ?", "Each cut makes two equal new faces. What shape are they?"), [f"Eq(pi*Rational({a},2)*({b}/(4*sqrt(Rational({a},2)))), {v}*pi)"])


@C.kind("figure", 2, [(3, 10, 60), (5, 8, 30), (4, 12, 45)])
def _(r, e, th):
    k, m = Q(e, 2), {60: 3, 30: 1, 45: 2}[th]
    x, z = e * cos(radians(th)), e * sin(radians(th))
    same(z, k * sqrt(m))
    v = r * r * k
    t = -degrees(atan(K * x / z))  # where the slanting sides touch the circles
    g = rim(r, t)
    fig = draw({"O": (0, 0), "T": (x, z), "A": (-r, 0), "B": (r, 0), "G": g, "g": (g[0] + x, g[1] + z), "H": (-g[0], -g[1]), "h": (x - g[0], z - g[1]), "E": (g[0] + max(x, r), g[1])},
               [arc("O", r, 180 + t, 360 + t, ry=K * r), arc("O", r, t, 180 + t, ry=K * r, dashed=True), *ring("T", r), seg("H", "h"), seg("G", "g"), seg("G", "E", dashed=True), ang("G", "E", "g", f"{th}°", right=False)], [("H", "h", e, 1)])
    return P(f"Зурагт налуу цилиндр өгөв. Суурийн радиус ${r}$, байгуулагч ${e}$ бөгөөд суурийн хавтгайтай ${th}^\\circ$ өнцөг үүсгэнэ. Эзэлхүүнийг олоорой. {PIROOT[0] if m > 1 else PI[0]}", f"The figure shows an oblique cylinder. Its base radius is ${r}$. Its generator is ${e}$ long and makes an angle of ${th}^\\circ$ with the plane of the base. Find the volume. {PIROOT[1] if m > 1 else PI[1]}",
             s_(v, m, PIC), [(p_(r * r * e), "slant-as-height", ("Байгуулагч налуу. Эзэлхүүнд сууринд перпендикуляр өндөр орно.", "The generator leans. The volume needs the height perpendicular to the base.")), (s_(v / 3, m, PIC), "extra-third", ("$\\frac{1}{3}$ нь зөвхөн шовх оройтой биетэд хэрэгтэй.", "The $\\frac{1}{3}$ belongs only to solids that end in a point.")), (s_(2 * r * k, m, PIC), "not-squared", ("Энэ нь $2\\pi rh$. Эзэлхүүнд радиус квадрат зэрэгт орно.", "That is $2\\pi rh$. In the volume the radius is squared."))],
             (f"Өндөр ${e} \\cdot \\sin {th}^\\circ = {sr(k, m)}$. $V = \\pi \\cdot {r}^2 \\cdot {sr(k, m)} = {sr(v, m, PIC)}$.", f"The height is ${e} \\cdot \\sin {th}^\\circ = {sr(k, m)}$. $V = \\pi \\cdot {r}^2 \\cdot {sr(k, m)} = {sr(v, m, PIC)}$."),
             ("Дээд суурийн цэгээс доод суурийн хавтгайд перпендикуляр буулгаарай.", "Drop a perpendicular from the upper base to the plane of the lower base."), [f"Eq(pi*{r}**2*{e}*sin(pi*{th}/180), {S(v)}*sqrt({m})*pi)"], fig=fig)


@C.kind("modelling", 3, [(4, 100, 60, 100, 15), (2, 200, 40, 90, 12), (10, 150, 150, 200, 20)])
def _(D_, sp, R, H, t):
    r = D_ // 2
    q, V = r * r * sp, R * R * H
    assert Q(V, q * 60) == t
    m = lambda x: dec(Q(x, 100))
    return P(f"Дотор диаметр нь ${D_}$ см хоолойгоор ус дүүрэн урсаж байна. Ус секундэд ${m(sp)}$ м явна. Радиус нь ${m(R)}$ м, өндөр нь ${m(H)}$ м хоосон цилиндр савыг хэдэн минутад дүүргэх вэ?", f"Water fills a pipe with an inside diameter of ${D_}$ cm and moves along it at ${m(sp)}$ m per second. In how many minutes does it fill an empty cylindrical tank with radius ${m(R)}$ m and height ${m(H)}$ m?",
             n(t), [(n(Q(t, 4)), "diameter", ("Хоолойн радиусын оронд диаметрийг нь авчээ.", "The diameter of the pipe was used in place of its radius.")), (n(t * 60), "units", ("Энэ нь секундээр. Минутаар асуусан.", "That is in seconds. The question asks for minutes.")), (n(4 * t), "diameter", ("Савны радиусын оронд диаметрийг нь авчээ.", "The diameter of the tank was used in place of its radius."))],
             (f"Секундэд $\\pi \\cdot {r}^2 \\cdot {sp} = {q}\\pi$ см³ ус орно. Савны эзэлхүүн $\\pi \\cdot {R}^2 \\cdot {H} = {big(V)}\\pi$ см³. ${big(V)}\\pi : {q}\\pi = {t*60}$ секунд буюу ${t}$ минут.", f"Each second $\\pi \\cdot {r}^2 \\cdot {sp} = {q}\\pi$ cm³ of water flows in. The tank holds $\\pi \\cdot {R}^2 \\cdot {H} = {big(V)}\\pi$ cm³. ${big(V)}\\pi : {q}\\pi = {t*60}$ seconds, that is ${t}$ minutes."),
             ("Нэг секундэд хоолойноос гарах ус ямар урттай цилиндр болох вэ?", "How long is the cylinder of water that leaves the pipe in one second?"), [f"Eq(pi*{R}**2*{H}/(pi*Rational({D_},2)**2*{sp})/60, {t})"])


@C.kind("figure", 3, [(6, 2, Q(1, 2)), (5, 3, Q(1, 5)), (10, 4, Q(2, 5))])
def _(R, r, t):
    a = R * R - r * r
    cm = Q(a) * 10 / t
    v = cm / 100
    pd = lambda x: f"${dec(x)}\\pi$"
    fig = lambda u: draw({"O": (0, 0), "a": (R * cos(.9), R * sin(.9)), "b": (-r, 0), "n": (-r * .12, -r * .42), "o": (R * .62 + R * .22, R * .78 + R * .08)},
                         [circle("O", R, fill=True), circle("O", r, fill="paper"), seg("O", "a"), seg("O", "b"), note("n", f"{r} {u}"), note("o", f"{R} {u}")], [], {"O": ""}, 200)
    return P(f"${dec(t)}$ мм зузаан даавууг цилиндр голыг тойруулан нягт ороожээ. Зурагт ороомгийг төгсгөл талаас нь харуулав: гаднах радиус ${R}$ см, голын радиус ${r}$ см. Ороомогт хэдэн метр даавуу байгаа вэ? {PI[0]}", f"Cloth ${dec(t)}$ mm thick is wound tightly on a core. The figure shows the roll from the end: the outer radius is ${R}$ cm and the radius of the core is ${r}$ cm. How many metres of cloth are on the roll? {PI[1]}",
             pd(v), [(pd(Q(R * R * 10) / t / 100), "core", ("Голын хэсгийг хасаагүй байна.", "The core was not taken away.")), (pd(Q((R - r) ** 2 * 10) / t / 100), "difference-squared", ("$R^2 - r^2$ нь $(R - r)^2$-тай тэнцүү биш.", "$R^2 - r^2$ is not $(R - r)^2$.")), (pd(v / 10), "units", ("Миллиметрийг сантиметрт шилжүүлээгүй байна.", "The millimetres were not changed to centimetres."))],
             (f"Даавууны захын талбай ороосон ч, дэлгэсэн ч ижил: $\\pi({R}^2 - {r}^2) = {a}\\pi$ см². Зузаан нь ${dec(t/10)}$ см. Урт нь ${a}\\pi : {dec(t/10)} = {rat(cm)}\\pi$ см буюу ${dec(v)}\\pi$ м.", f"The area of the edge of the cloth is the same rolled or flat: $\\pi({R}^2 - {r}^2) = {a}\\pi$ cm². The thickness is ${dec(t/10)}$ cm. The length is ${a}\\pi : {dec(t/10)} = {rat(cm)}\\pi$ cm, that is ${dec(v)}\\pi$ m."),
             ("Дэлгэсэн даавууг захаас нь харвал маш нарийн тэгш өнцөгт харагдана.", "Seen from the edge, the cloth laid flat is a very thin rectangle."), [f"Eq(pi*({R}**2-{r}**2)/({S(t)}/10)/100, {S(v)}*pi)"], fig=(fig("см"), fig("cm")))


@C.kind("figure", 3, [(3, 5, 9), (2, 4, 10), (5, 3, 7)])
def _(r, a, b):
    m = Q(a + b, 2)
    v = r * r * m
    top = lambda i: rim(r, 9 * i, float(m) + (b - a) / 2 * cos(radians(9 * i)))
    pts = {f"e{i}": top(i) for i in range(40)}
    fig = draw({"O": (0, 0), "A": (-r, 0), "B": (r, 0), **pts}, [*ring("O", r, True), polygon(*pts, fill=True), seg("A", "e20"), seg("B", "e0"), *[seg(f"e{i}", f"e{(i+1) % 40}") for i in range(40)]], [("A", "e20", a, 1), ("B", "e0", b, -1)], height=200)
    return P(f"Цилиндрийг ташуу хавтгайгаар зүсэж дээд хэсгийг нь авав. Үлдсэн биетийн хамгийн богино байгуулагч ${a}$, хамгийн урт байгуулагч ${b}$, суурийн радиус ${r}$. Эзэлхүүнийг олоорой. {PI[0]}", f"A cylinder is cut by a slanting plane and its upper part is taken away. In the solid that is left the shortest generator is ${a}$, the longest is ${b}$ and the base radius is ${r}$. Find its volume. {PI[1]}",
             p_(v), [(p_(r * r * b), "outer", ("Энд ташуу зүсэлтийн дээрх хоосон хэсгийг бас тооцжээ.", "That also counts the empty part above the slanting cut.")), (p_(r * r * a), "inner", ("Энэ нь зөвхөн богино байгуулагч хүртэлх цилиндр.", "That is only the cylinder up to the shortest generator.")), (p_(r * m), "not-squared")],
             (f"Ийм хоёр биетийг нийлүүлбэл ${a} + {b} = {a+b}$ өндөртэй цилиндр болно. $V = \\frac{{1}}{{2}}\\pi \\cdot {r}^2 \\cdot {a+b} = {pi_(v)}$.", f"Two such solids put together make a cylinder of height ${a} + {b} = {a+b}$. $V = \\frac{{1}}{{2}}\\pi \\cdot {r}^2 \\cdot {a+b} = {pi_(v)}$."),
             ("Ижил хоёр дахь биетийг дээр нь эргүүлж тавибал юу болох вэ?", "What do you get if you put a second equal solid upside down on top?"), [f"Eq(pi*{r}**2*({a}+{b})/2, {S(v)}*pi)"], fig=fig)


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Конус ба түүний огтлол", "The cone and its sections"),
         ("Байгуулагч (налуу өндөр), өндөр, радиус гурвыг ялгаарай.", "Tell apart the generator (slant height), the height and the radius."),
         ("Конусын тэнхлэг огтлол, оройг дайрсан огтлолыг тэгш өнцөгт гурвалжнаар бодох.", "Solve axial sections of a cone and sections through its tip with right triangles."),
         ("$\\ell^2 = r^2 + h^2$, энд $\\ell$ нь байгуулагч, $r$ нь суурийн радиус, $h$ нь өндөр.", "$\\ell^2 = r^2 + h^2$, where $\\ell$ is the generator, $r$ the base radius and $h$ the height."))


@D.kind("figure", 1, [(36, 10, 13, 12), (64, 14, 25, 24), (54, 24, 15, 9)])
def _(p, d, l, h):
    r = d // 2
    pyth(r, h, l)
    assert d + 2 * l == p
    return P(f"Зурагт конусын тэнхлэг огтлолыг будсан. Огтлолын периметр ${p}$, суурийн диаметр ${d}$. Конусын өндрийг олоорой.", f"The axial section of a cone is shaded in the figure. The perimeter of the section is ${p}$ and the diameter of the base is ${d}$. Find the height of the cone.",
             n(h), [(n(l), "generator"), (n(p - d), "halfway", ("Энэ нь хоёр байгуулагчийн нийлбэр.", "That is the two generators together.")), (n(l - r), "no-pythagoras")],
             (f"Байгуулагч $({p} - {d}) : 2 = {l}$, радиус ${r}$. $h = \\sqrt{{{l}^2 - {r}^2}} = {h}$.", f"The generator is $({p} - {d}) : 2 = {l}$ and the radius is ${r}$. $h = \\sqrt{{{l}^2 - {r}^2}} = {h}$."),
             ("Тэнхлэг огтлол нь адил хажуут гурвалжин. Хажуу талыг нь олоорой.", "The axial section is an isosceles triangle. Find its equal sides."), [f"Eq(sqrt((({p}-{d})/2)**2-({d}/2)**2), {h})"],
             fig=con(r, h, extra=[shade("A", "B", "S")]))


@D.kind("explain", 1, [0, 1, 2])
def _(i):
    st = [("Конусын тэнхлэг огтлол нь адил хажуут гурвалжин байна.", "The axial section of a cone is an isosceles triangle."), ("Конусын тэнхлэг огтлол нь тэгш өнцөгт гурвалжин байна.", "The axial section of a cone is a right triangle."), ("Конусын өндөр нь байгуулагчтайгаа тэнцүү байна.", "The height of a cone is equal to its generator.")][i]
    why = [("Огтлолын хоёр тал нь байгуулагч. Конусын бүх байгуулагч тэнцүү.", "Two sides of the section are generators, and all generators of a cone are equal."),
           ("Өндөр нь радиустай тэнцүү үед л оройн өнцөг $90^\\circ$ болно.", "The angle at the tip is $90^\\circ$ only when the height equals the radius."),
           ("Байгуулагч нь гипотенуз, өндөр нь катет: $\\ell^2 = r^2 + h^2 > h^2$.", "The generator is a hypotenuse and the height is a leg: $\\ell^2 = r^2 + h^2 > h^2$.")][i]
    ch = [["Eq(sqrt((-r)**2+h**2), sqrt(r**2+h**2))"], ["Eq(2*(3**2+3**2), 6**2)", "Ne(2*(3**2+4**2), 6**2)"], ["sqrt(1**2+100**2) > 100"]][i]
    w_ = ("Нам өргөн ба өндөр нарийн конус зурж шалгаарай.", "Draw a low wide cone and a tall narrow one and test it.")
    return P(f"«{st[0]}» Энэ хэзээ үнэн бэ? {WORD3[0]}", f"“{st[1]}” When is this true? {WORD3[1]}", WORDS[i], [(w, "wrong-word", w_) for j, w in enumerate(WORDS) if j != i] + [(("мэдэх боломжгүй", "cannot be known"), "wrong-word", w_)], why,
             ("Конусын өндөр, радиус, байгуулагч тэгш өнцөгт гурвалжин үүсгэнэ.", "The height, the radius and the generator of a cone make a right triangle."), ch)


@D.kind("figure", 2, [(10, 15, 2, 3), (12, 9, 1, 2), (8, 20, 3, 1)])
def _(r, h, p, q):
    x, z = Q(r * p, p + q), Q(h * q, p + q)
    pr = lambda a, b: f"$({rat(a)},\\ {rat(b)})$"
    return P(f"Конусын суурийн радиус $OA = {r}$, өндөр $SO = {h}$. $SA$ байгуулагч дээр $K$ цэгийг $SK : KA = {p} : {q}$ байхаар авав. $K$ цэг $SO$ тэнхлэгээс $a$ зайд, суурийн хавтгайгаас $b$ зайд оршино. $(a,\\ b)$ хосыг олоорой.", f"A cone has base radius $OA = {r}$ and height $SO = {h}$. The point $K$ on the generator $SA$ satisfies $SK : KA = {p} : {q}$. $K$ is at distance $a$ from the axis $SO$ and at distance $b$ from the plane of the base. Find the pair $(a,\\ b)$.",
             pr(x, z), [(pr(x, h - z), "from-tip", ("Хоёр дахь тоог суурийн хавтгайгаас биш, оройгоос хэмжжээ.", "The second number is measured from the tip, not from the base.")), (pr(r - x, z), "other-side", ("$a$ нь тэнхлэгээс биш, конусын захаас хэмжигджээ.", "$a$ was measured from the edge of the cone, not from the axis.")), (pr(r - x, h - z), "inverted")],
             (f"Төстэй гурвалжнаас $a = {r} \\cdot {F(p, p+q)} = {rat(x)}$, $b = {h} \\cdot {F(q, p+q)} = {rat(z)}$.", f"By similar triangles $a = {r} \\cdot {F(p, p+q)} = {rat(x)}$ and $b = {h} \\cdot {F(q, p+q)} = {rat(z)}$."),
             ("$K$-г дайруулж $OA$-тай параллель шулуун татаарай.", "Draw the line through $K$ parallel to $OA$."), [f"Eq({r}*Rational({p},{p+q}), {S(x)})", f"Eq({h}-{h}*Rational({p},{p+q}), {S(z)})"],
             fig=con(r, h, {"K": (float(x), float(z))}, [seg("O", "S", dashed=True), seg("O", "B", dashed=True)], show={"S": "S", "O": "O", "B": "A", "K": "K"}))


@D.kind("multi-step", 2, [36, 16, 25])
def _(a):
    r = int(sqrt(a))
    return P(f"Конусын тэнхлэг огтлол нь ${a}$ талбайтай тэгш өнцөгт гурвалжин. Конусын хажуу гадаргуугийн талбайг олоорой. {PIROOT[0]}", f"The axial section of a cone is a right triangle of area ${a}$. Find the curved surface area of the cone. {PIROOT[1]}",
             s_(a, 2, PIC), [(p_(a), "height-as-slant"), (s_(2 * a, 2, PIC), "diameter"), (s_(Q(a, 2), 2, PIC), "halved")],
             (f"Оройн өнцөг $90^\\circ$ тул өндөр радиустай тэнцүү. Огтлолын талбай $\\frac{{1}}{{2}} \\cdot 2r \\cdot r = r^2 = {a}$, $r = {r}$. Байгуулагч ${sr(r, 2)}$. Хажуу гадаргуу $\\pi \\cdot {r} \\cdot {sr(r, 2)} = {sr(a, 2, PIC)}$.", f"The angle at the tip is $90^\\circ$, so the height equals the radius. The section has area $\\frac{{1}}{{2}} \\cdot 2r \\cdot r = r^2 = {a}$, $r = {r}$. The generator is ${sr(r, 2)}$. The curved surface is $\\pi \\cdot {r} \\cdot {sr(r, 2)} = {sr(a, 2, PIC)}$."),
             ("Тэнхлэг огтлол нь адил хажуут. Тэгш өнцөг нь аль оройд байх вэ?", "The axial section is isosceles. At which corner is its right angle?"), [f"Eq(pi*sqrt({a})*sqrt(2*{a}), {a}*sqrt(2)*pi)"],
             fig=con(r, r, extra=[shade("A", "B", "S"), ang("S", "A", "B", right=True)], height=165))


def tip_fig(r, c, h, labs, mid=-35):
    """A cone with a shaded section through the tip; the chord is lettered A, B."""
    p, q, m, a, b = chord(r, c, mid)
    return con(r, h, {"P": p, "Q": q, "M": m}, [shade("P", "Q", "S"), *front("S", "P", a), *front("S", "Q", b), seg("S", "O", dashed=True), seg("O", "M", dashed=True, color="accent"), ang("M", "O", "P", right=True)],
               labs, {"S": "S", "O": "O", "P": "A", "Q": "B"}, 210, touch=True)


@D.kind("figure", 3, [(10, 6, 8, 15, 17), (13, 5, 12, 9, 15), (17, 15, 8, 6, 10)])
def _(r, c, d, h, m):
    pyth(c, d, r), pyth(d, h, m)
    v = c * m
    return P(f"Конусын суурийн радиус ${r}$, өндөр ${h}$. $S$ оройг дайрсан хавтгай суурийг $AB$ хөвчөөр огтолно. Суурийн $O$ төвөөс $AB$ хүртэлх зай ${d}$. $SAB$ огтлолын талбайг олоорой.", f"A cone has base radius ${r}$ and height ${h}$. A plane through the tip $S$ meets the base in the chord $AB$. The distance from the centre $O$ of the base to $AB$ is ${d}$. Find the area of the section $SAB$.",
             n(v), [(n(c * h), "height-as-slant", ("Огтлол налуу байгаа тул түүний өндөр конусын өндөртэй тэнцүү биш.", "The section leans, so its own height is not the height of the cone.")), (n(2 * v), "no-half"), (n(r * h), "axial")],
             (f"$M$ нь $AB$-ийн дундаж цэг бол $AM = \\sqrt{{{r}^2 - {d}^2}} = {c}$, $SM = \\sqrt{{{h}^2 + {d}^2}} = {m}$. Талбай $\\frac{{1}}{{2}} \\cdot {2*c} \\cdot {m} = {v}$.", f"Let $M$ be the midpoint of $AB$. $AM = \\sqrt{{{r}^2 - {d}^2}} = {c}$ and $SM = \\sqrt{{{h}^2 + {d}^2}} = {m}$. The area is $\\frac{{1}}{{2}} \\cdot {2*c} \\cdot {m} = {v}$."),
             ("$AB$-ийн дундаж цэгийг $O$ ба $S$-тэй холбоорой. Хоёр тэгш өнцөгт гурвалжин гарна.", "Join the midpoint of $AB$ to $O$ and to $S$. Two right triangles appear."), [f"Eq(sqrt({r}**2-{d}**2)*sqrt({h}**2+{d}**2), {v})"], fig=tip_fig(r, c, h, []))


@D.kind("figure", 3, [(6, 10, 6, 8, 10), (12, 15, 12, 9, 15), (4, 5, 4, 3, 5)])
def _(h, r, c, d, m):
    pyth(c, d, r), pyth(d, h, m)
    v = Q(h * d, m)
    hd = F(f"{h} \\cdot {d}", m)
    return P(f"Конусын өндөр $SO = {h}$, суурийн радиус ${r}$. Суурийн $AB$ хөвч ${2*c}$ урттай. Суурийн $O$ төвөөс $SAB$ хавтгай хүртэлх зайг олоорой.", f"A cone has height $SO = {h}$ and base radius ${r}$. The chord $AB$ of the base is ${2*c}$ long. Find the distance from the centre $O$ of the base to the plane $SAB$.",
             f"${dec(v)}$", [(n(d), "wrong-distance", ("Энэ нь $AB$ шулуун хүртэлх зай. Хавтгай дээр илүү ойр цэг бий.", "That is the distance to the line $AB$. The plane has a point that is closer.")), (n(m), "halfway", ("Энэ нь $S$-ээс $AB$ хүртэлх зай.", "That is the distance from $S$ to $AB$.")), (n(Q(h * d, 2)), "area", ("Энэ нь $SOM$ гурвалжны талбай, энд $M$ нь $AB$-ийн дундаж цэг.", "That is the area of triangle $SOM$, where $M$ is the midpoint of $AB$."))],
             (f"$M$ нь $AB$-ийн дундаж цэг бол $OM = \\sqrt{{{r}^2 - {c}^2}} = {d}$, $SM = \\sqrt{{{h}^2 + {d}^2}} = {m}$. Зай нь $SOM$ тэгш өнцөгт гурвалжны гипотенузад буусан өндөр: ${hd} = {dec(v)}$.", f"Let $M$ be the midpoint of $AB$. $OM = \\sqrt{{{r}^2 - {c}^2}} = {d}$ and $SM = \\sqrt{{{h}^2 + {d}^2}} = {m}$. The distance is the height onto the hypotenuse of the right triangle $SOM$: ${hd} = {dec(v)}$."),
             ("$AB$-ийн дундаж цэгийг $M$ гээд $SOM$ гурвалжинд ажиллаарай.", "Let $M$ be the midpoint of $AB$ and work in the triangle $SOM$."), [f"Eq({h}*sqrt({r}**2-{c}**2)/sqrt({h}**2+{r}**2-{c}**2), {S(v)})"], fig=tip_fig(r, c, h, []))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Конусын гадаргуу ба дэлгээс", "Surface and net of a cone"),
          ("Секторын радиус байгуулагч болно, нум нь суурийн тойрог болно.", "The radius of the sector becomes the generator, and its arc becomes the circle of the base."),
          ("Конусын гадаргууг бодож, сектор ба конусын хооронд хоёр тийш шилжих.", "Find the surface of a cone and pass between the cone and its sector both ways."),
          ("Хажуу гадаргуу $\\pi r\\ell$, секторын төв өнцөг $\\frac{r}{\\ell} \\cdot 360^\\circ$. $r$ нь суурийн радиус, $\\ell$ нь байгуулагч.", "The curved surface is $\\pi r\\ell$ and the central angle of the sector is $\\frac{r}{\\ell} \\cdot 360^\\circ$. Here $r$ is the base radius and $\\ell$ the generator."))


@E_.kind("reverse", 1, [(60, 96, 6, 10, 8), (65, 90, 5, 13, 12), (136, 200, 8, 17, 15)])
def _(a, t, r, l, h):
    pyth(r, h, l)
    assert r * l == a and a + r * r == t
    return P(f"Конусын хажуу гадаргуу ${a}\\pi$, бүтэн гадаргуу ${t}\\pi$. Конусын өндрийг олоорой.", f"The curved surface of a cone is ${a}\\pi$ and its total surface is ${t}\\pi$. Find the height of the cone.",
             n(h), [(n(l), "generator"), (n(r), "halfway", ("Энэ нь суурийн радиус.", "That is the base radius.")), (n(l - r), "no-pythagoras")],
             (f"Суурь ${t}\\pi - {a}\\pi = {t-a}\\pi$, $r = {r}$. $\\pi \\cdot {r} \\cdot \\ell = {a}\\pi$, $\\ell = {l}$. $h = \\sqrt{{{l}^2 - {r}^2}} = {h}$.", f"The base is ${t}\\pi - {a}\\pi = {t-a}\\pi$, so $r = {r}$. $\\pi \\cdot {r} \\cdot \\ell = {a}\\pi$, $\\ell = {l}$. $h = \\sqrt{{{l}^2 - {r}^2}} = {h}$."),
             ("Хоёр гадаргуугийн ялгавар юуны талбай вэ?", "What is the difference between the two surfaces?"), [f"Eq(sqrt(({a}/sqrt({t}-{a}))**2-({t}-{a})), {h})"])


@E_.kind("figure", 2, [4, 8, 12])
def _(R):
    r, v = R // 2, Q(R * R, 4)
    same(r * sqrt(R * R - r * r), float(v) * sqrt(3))
    fig = draw({"S": (0, 0), "A": (-R, 0), "B": (R, 0)}, [arc("S", R, 0, 180), seg("A", "B")], [("S", "B", R, -1)], ["S", "A", "B"], 150)
    ar = F(f"{R}^2 \\cdot \\sqrt{{3}}", 4)
    return P(f"Зурагт радиус нь ${R}$ хагас дугуй цаас өгөв. $SA$ ба $SB$ радиусыг нь нийлүүлж наагаад конусын хажуу гадаргуу хийжээ. Конусын тэнхлэг огтлолын талбайг олоорой. {ROOT[0]}", f"The figure shows a half disc of paper with radius ${R}$. The radii $SA$ and $SB$ are glued together to make the curved surface of a cone. Find the area of the axial section of the cone. {ROOT[1]}",
             s_(v, 3), [(n(r * R), "slant-as-height"), (s_(2 * v, 3), "no-half"), (p_(Q(R * R, 2)), "side-only", ("Энэ нь цаасны талбай буюу конусын хажуу гадаргуу.", "That is the area of the paper, the curved surface of the cone."))],
             (f"Хагас тойргийн урт ${R}\\pi$ нь суурийн тойрог болно: $2\\pi r = {R}\\pi$, $r = {r}$. Диаметр ${R}$, байгуулагч ${R}$ тул огтлол нь тэгш талт гурвалжин: ${ar} = {sr(v, 3)}$.", f"The half circle is ${R}\\pi$ long and becomes the circle of the base: $2\\pi r = {R}\\pi$, $r = {r}$. The diameter is ${R}$ and the generator is ${R}$, so the section is an equilateral triangle: ${ar} = {sr(v, 3)}$."),
             ("Конусын диаметр ба байгуулагчийг харьцуулаарай.", "Compare the diameter of the cone with its generator."), [f"Eq(Rational({R},2)*sqrt({R}**2-Rational({R},2)**2), {S(v)}*sqrt(3))"], fig=fig)


@E_.kind("compare", 2, [(2, 3), (1, 4), (3, 5)])
def _(p, q):
    v = Q(360 * p, q)
    dg = lambda x: f"${tight(x)}^\\circ$"
    return P(f"Конусын суурийн талбай ба хажуу гадаргуугийн талбайн харьцаа ${p} : {q}$. Хажуу гадаргууг дэлгэхэд гарах секторын төв өнцөг хэдэн градус вэ?", f"The area of the base of a cone and the area of its curved surface are in the ratio ${p} : {q}$. How many degrees is the central angle of the sector that the curved surface unrolls into?",
             dg(v), [(dg(Q(360 * p, p + q)), "part-whole", ("Суурийг бүтэн гадаргуутай харьцуулжээ. Хажуу гадаргуутай нь харьцуулна.", "The base was compared with the total surface. Compare it with the curved surface.")), (dg(v / 2), "halved"), (dg(Q(p * p, q * q) * 360), "squared", ("Талбайн харьцаа нь шууд $\\frac{r}{\\ell}$. Квадрат зэрэгт дэвшүүлэх шаардлагагүй.", "The ratio of the areas is already $\\frac{r}{\\ell}$. It need not be squared."))],
             (f"$\\frac{{\\pi r^2}}{{\\pi r\\ell}} = \\frac{{r}}{{\\ell}} = {F(p, q)}$. Төв өнцөг ${F(p, q)} \\cdot 360^\\circ = {rat(v)}^\\circ$.", f"$\\frac{{\\pi r^2}}{{\\pi r\\ell}} = \\frac{{r}}{{\\ell}} = {F(p, q)}$. The central angle is ${F(p, q)} \\cdot 360^\\circ = {rat(v)}^\\circ$."),
             ("Хоёр талбайн харьцааг $r$, $\\ell$-ээр бичиж хураагаарай.", "Write the ratio of the two areas with $r$ and $\\ell$ and cancel."), [f"Eq(Rational({p},{q})*360, {S(v)})"])


@E_.kind("find-the-mistake", 2, [(12, 120, 4), (10, 216, 6), (8, 90, 2)])
def _(L, th, r):
    assert L * th == 360 * r
    t, w = r * L + r * r, r * L + L * L
    e = lambda s: (L * cos(radians(90 + s * th / 2)), L * sin(radians(90 + s * th / 2)))
    fig = draw({"S": (0, 0), "A": e(-1), "B": e(1), "w": (0, L * .3)}, [arc("S", L, 90 - th / 2, 90 + th / 2), arc("S", L * .17, 90 - th / 2, 90 + th / 2, color="accent"), seg("S", "A"), seg("S", "B"), note("w", f"{th}°")], [("S", "A", L, -1)], height=170)
    return P(f"Зурагт конусын хажуу гадаргуугийн дэлгээс өгөв. Ануужин бүтэн гадаргууг $\\pi \\cdot {L}^2 \\cdot {F(th, 360)} + \\pi \\cdot {L}^2 = {w}\\pi$ гэж бодов. Алдааг засаж, бүтэн гадаргуугийн талбайг олоорой. {PI[0]}", f"The figure shows the net of the curved surface of a cone. Anuujin found the total surface as $\\pi \\cdot {L}^2 \\cdot {F(th, 360)} + \\pi \\cdot {L}^2 = {w}\\pi$. Correct the mistake and find the total surface area. {PI[1]}",
             p_(t), [(p_(w), "student"), (p_(r * L), "side-only"), (p_(r * r + 2 * r * L), "doubled", ("Хажуу гадаргууг хоёр дахин авчээ.", "The curved surface was counted twice."))],
             (f"${L}$ нь байгуулагч, суурийн радиус биш. $\\frac{{r}}{{{L}}} = {F(th, 360)}$, $r = {r}$. Хажуу гадаргуу ${r*L}\\pi$, суурь ${r*r}\\pi$, нийт ${t}\\pi$.", f"${L}$ is the generator, not the base radius. $\\frac{{r}}{{{L}}} = {F(th, 360)}$, $r = {r}$. The curved surface is ${r*L}\\pi$ and the base is ${r*r}\\pi$, in all ${t}\\pi$."),
             ("Суурийн радиусыг секторын нумын уртаас олоорой.", "Find the base radius from the arc of the sector."), [f"Eq(pi*{L}**2*Rational({th},360) + pi*({L}*Rational({th},360))**2, {t}*pi)"], fig=fig)


@E_.kind("figure", 3, [(15, 6, 9, 12), (13, 8, 5, 12), (10, 4, 6, 8)])
def _(R, a, b, h):
    pyth(b, h, R)
    assert a + b == R
    th = radians(360 * a / R)
    fig = draw({"S": (0, 0), "A": (R, 0), "B": (R * cos(th), R * sin(th))}, [circle("S", R), seg("S", "A"), seg("S", "B")], [("S", "A", R, -1)], {"S": ""}, 185)
    return P(f"Радиус нь ${R}$ дугуй цаасыг зурагт үзүүлснээр хоёр радиусаар нь хайчилж хоёр сектор болгоод, сектор бүрээр нэг конусын хажуу гадаргуу хийв. Нэг конусын суурийн радиус ${a}$. Нөгөө конусын өндрийг олоорой.", f"A disc of paper with radius ${R}$ is cut along two radii, as in the figure, into two sectors. Each sector is made into the curved surface of a cone. One cone has base radius ${a}$. Find the height of the other cone.",
             n(h), [(n(b), "halfway", ("Энэ нь нөгөө конусын суурийн радиус.", "That is the base radius of the other cone.")), (s_(1, R * R - a * a), "same-cone", ("Энэ нь эхний конусын өндөр. Нөгөөг нь асуусан.", "That is the height of the first cone. The question asks for the other one.")), (n(R), "slant-as-height", ("Дугуйн радиус нь байгуулагч болно, өндөр биш.", "The radius of the disc becomes the generator, not the height."))],
             (f"Хоёр нум нийлээд бүтэн тойрог: $2\\pi \\cdot {a} + 2\\pi r = 2\\pi \\cdot {R}$, $r = {b}$. Байгуулагч ${R}$ тул $h = \\sqrt{{{R}^2 - {b}^2}} = {h}$.", f"The two arcs make the whole circle: $2\\pi \\cdot {a} + 2\\pi r = 2\\pi \\cdot {R}$, $r = {b}$. The generator is ${R}$, so $h = \\sqrt{{{R}^2 - {b}^2}} = {h}$."),
             ("Хоёр нумын уртын нийлбэр хэд вэ? Нум бүр конусын юу болох вэ?", "What do the two arcs add up to? What does each arc become on its cone?"), [f"Eq(sqrt({R}**2-({R}-{a})**2), {h})"], fig=fig)


@E_.kind("reverse", 3, [(12, 3), (15, 5), (20, 4)])
def _(l, k):
    r = Q(l, k)
    return P(f"Конусыг ширээн дээр хажуугаар нь хэвтүүлэхэд $SA$ байгуулагч ширээнд хүрч байв. $S$ оройг хөдөлгөлгүйгээр конусыг гулсуулалгүй өнхрүүлж, анхны байранд нь эргүүлэн авчрав. Эхний байрлалыг тооцохгүйгээр $SA$ ширээнд нийт ${k}$ удаа хүрсэн бөгөөд сүүлчийнх нь яг анхны байранд ирэх үед байв. $SA = {l}$ бол суурийн радиусыг олоорой.",
             f"A cone lies on its side on a table, touching it along the generator $SA$. The tip $S$ stays in place and the cone rolls without slipping until it is back in its first position. Not counting the start, $SA$ touches the table ${k}$ times in all, the last time just as the cone reaches its first position. $SA = {l}$. Find the base radius.",
             n(r), [(n(Q(l, k - 1)), "count", (f"Нэг хүрэлтээс дараагийнх хүртэл суурийн тойрог нэг удаа бүтэн дэлгэгдэнэ. Ийм ${k-1}$ биш, ${k}$ дэлгэлт болсон.", f"From one touch to the next the circle of the base unrolls once. This happened ${k}$ times, not ${k-1}$.")), (n(Q(l, 2 * k)), "halved"), (n(Q(l, k + 1)), "count", ("Эхний байрлалыг нэмж тоолжээ.", "The start was counted as an extra touch."))],
             (f"Суурийн зах ширээн дээр ${l}$ радиустай тойрог дагаж өнхрөх ба түүний урт $2\\pi \\cdot {l} = {2*l}\\pi$. Энэ нь суурийн тойргийг ${k}$ удаа дэлгэсэн урт: ${k} \\cdot 2\\pi r = {2*l}\\pi$, $r = {rat(r)}$.", f"The edge of the base rolls along a circle of radius ${l}$ on the table, of length $2\\pi \\cdot {l} = {2*l}\\pi$. That is the circle of the base unrolled ${k}$ times: ${k} \\cdot 2\\pi r = {2*l}\\pi$, $r = {rat(r)}$."),
             ("Суурийн зах ширээн дээр ямар шугам дагаж өнхрөх вэ?", "Along what line on the table does the edge of the base roll?"), [f"Eq({k}*2*pi*{S(r)}, 2*pi*{l})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Конусын эзэлхүүн", "Volume of a cone"),
          ("Усыг савнаас саванд юүлэхэд эзэлхүүн нь хэвээр үлдэнэ.", "Water poured from one vessel into another keeps its volume."),
          ("Конусын эзэлхүүнийг олох, эзэлхүүнээс хэмжээсийг буцааж олох.", "Find the volume of a cone, and find its lengths back from the volume."),
          ("$V = \\frac{1}{3}\\pi r^2 h$, энд $r$ нь суурийн радиус, $h$ нь өндөр.", "$V = \\frac{1}{3}\\pi r^2 h$, where $r$ is the base radius and $h$ the height."))


@F_.kind("compare", 1, [2, Q(5, 3), 4])
def _(k):
    k = Q(k)
    v = 3 * k
    return P(f"Конус хэлбэртэй аяга ба цилиндр савны радиус тэнцүү. Савны өндөр аяганы өндрөөс ${rat(k)}$ дахин их. Хоосон савыг дүүргэхийн тулд усаар дүүрэн аягыг хэдэн удаа юүлэх вэ?", f"A cup in the shape of a cone and a cylindrical vessel have equal radii. The vessel is ${rat(k)}$ times as high as the cup. How many full cups of water fill the empty vessel?",
             n(v), [(n(k), "no-third"), (n(k / 3), "inverted", ("$3$-аар үржүүлэхийн оронд хуваажээ.", "This divides by $3$ instead of multiplying.")), (n(k + 3), "added", ("$3$-ыг нэмжээ. $3$-аар үржүүлэх ёстой.", "The $3$ was added. It should multiply."))],
             (f"Ижил радиус, ижил өндөртэй цилиндрт $3$ конус багтана. Савны өндөр ${rat(k)}$ дахин их тул $3 \\cdot {rat(k)} = {rat(v)}$ удаа.", f"A cylinder with the same radius and height holds $3$ cones. The vessel is ${rat(k)}$ times as high, so $3 \\cdot {rat(k)} = {rat(v)}$ cups."),
             ("Савны өндөр аяганыхтай тэнцүү байсан бол хэдэн аяга орох байсан бэ?", "How many cups would go in if the vessel were only as high as the cup?"), [f"Eq((pi*r**2*{S(k)}*h)/(pi*r**2*h/3), {S(v)})"])


@F_.kind("reverse", 2, [(3, 9), (6, 72), (9, 243)])
def _(r, v):
    return P(f"Конусын байгуулагч суурийн хавтгайтай $45^\\circ$ өнцөг үүсгэнэ. Конусын эзэлхүүн ${v}\\pi$ бол байгуулагчийг олоорой. {ROOT[0]}", f"The generator of a cone makes an angle of $45^\\circ$ with the plane of the base. The volume of the cone is ${v}\\pi$. Find the generator. {ROOT[1]}",
             s_(r, 2), [(n(r), "halfway", ("Энэ нь радиус ба өндөр.", "That is the radius and the height.")), (n(2 * r), "wrong-triangle", ("$30^\\circ$, $60^\\circ$ өнцөгтэй гурвалжны харьцааг хэрэглэжээ.", "The ratio of a triangle with angles $30^\\circ$ and $60^\\circ$ was used.")), (s_(r, 3), "wrong-triangle", ("$45^\\circ$ өнцөгтэй гурвалжинд $\\sqrt{3}$ биш, $\\sqrt{2}$ гарна.", "A triangle with an angle of $45^\\circ$ gives $\\sqrt{2}$, not $\\sqrt{3}$."))],
             (f"$45^\\circ$ тул өндөр $h = r$. $\\frac{{1}}{{3}}\\pi r^3 = {v}\\pi$, $r^3 = {3*v}$, $r = {r}$. Байгуулагч ${sr(r, 2)}$.", f"The angle is $45^\\circ$, so the height is $h = r$. $\\frac{{1}}{{3}}\\pi r^3 = {v}\\pi$, $r^3 = {3*v}$, $r = {r}$. The generator is ${sr(r, 2)}$."),
             ("$45^\\circ$ өнцөг өндөр ба радиусын тухай юу хэлэх вэ?", "What does the angle of $45^\\circ$ say about the height and the radius?"), [f"Eq(pi*{r}**3/3, {v}*pi)", f"Eq(sqrt({r}**2+{r}**2), {r}*sqrt(2))"],
             fig=con(r, r, {"n": (.5 * r, .3 * r)}, [seg("O", "S", dashed=True), seg("O", "B", dashed=True), ang("B", "S", "O", right=False), note("n", "45°")], height=165))


@F_.kind("reverse", 2, [(5, 60, 6), (6, 50, 5), (3, 16, 4)])
def _(d, dv, r):
    assert Q(r * r * d, 3) == dv
    return P(f"Конусын суурийг хэвээр үлдээж өндрийг {W(d, 'ins')} нэмэхэд эзэлхүүн нь ${dv}\\pi$-ээр нэмэгдэв. Суурийн радиусыг олоорой.", f"The base of a cone stays the same and its height is increased by ${d}$. The volume grows by ${dv}\\pi$. Find the base radius.",
             n(r), [(n(r * r), "no-root"), (s_(Q(r, 3), 3), "no-third"), (n(2 * r), "diameter")],
             (f"$h$ нь анхны өндөр бол $\\frac{{1}}{{3}}\\pi r^2(h + {d}) - \\frac{{1}}{{3}}\\pi r^2 h = \\frac{{1}}{{3}}\\pi r^2 \\cdot {d} = {dv}\\pi$. $r^2 = {r*r}$, $r = {r}$. Анхны өндөр хэрэггүй.", f"Let $h$ be the original height. $\\frac{{1}}{{3}}\\pi r^2(h + {d}) - \\frac{{1}}{{3}}\\pi r^2 h = \\frac{{1}}{{3}}\\pi r^2 \\cdot {d} = {dv}\\pi$. $r^2 = {r*r}$, $r = {r}$. The original height is not needed."),
             ("Анхны өндрийг $h$ гээд хоёр эзэлхүүний ялгаврыг бичээрэй.", "Call the original height $h$ and write the difference of the two volumes."), [f"Eq(expand(pi*{r}**2*(h+{d})/3-pi*{r}**2*h/3), {dv}*pi)"])


@F_.kind("figure", 2, [(8, Q(3, 2), 8, 6), (10, Q(3, 4), 9, 5), (12, 1, 12, 6)])
def _(R, up, h, r):
    v = R * R * Q(up)
    assert v == Q(r * r * h, 3) and r < R
    fig = cyl(R, 1.5 * h, {"L": (0, 1.18 * h), "s": (0, h), "a": (-r, 0), "b": (r, 0)}, [*ring("L", R, True, color="accent"), *ring("O", r, True), seg("a", "s"), seg("b", "s"), seg("O", "s", dashed=True)], height=200)
    return P(f"Суурийн радиус нь ${R}$ см цилиндр саванд ус байв. ${h}$ см өндөр конус чулууг тавихад чулуу усанд бүтэн живж, усны түвшин ${dec(up)}$ см дээшлэв. Чулууны суурийн радиус хэдэн см вэ?", f"A cylindrical vessel with base radius ${R}$ cm holds water. A cone of stone, ${h}$ cm high, is put in. It is fully under water, and the water level rises by ${dec(up)}$ cm. What is the base radius of the stone in cm?",
             n(r), [(s_(Q(r, 3), 3), "no-third"), (n(r * r), "no-root"), (n(2 * r), "diameter")],
             (f"Дээшилсэн усны давхаргын эзэлхүүн $\\pi \\cdot {R}^2 \\cdot {dec(up)} = {rat(v)}\\pi$ см³ нь чулууны эзэлхүүн. $\\frac{{1}}{{3}}\\pi r^2 \\cdot {h} = {rat(v)}\\pi$, $r^2 = {r*r}$, $r = {r}$ см.", f"The layer by which the water rose has volume $\\pi \\cdot {R}^2 \\cdot {dec(up)} = {rat(v)}\\pi$ cm³, the volume of the stone. $\\frac{{1}}{{3}}\\pi r^2 \\cdot {h} = {rat(v)}\\pi$, $r^2 = {r*r}$, $r = {r}$ cm."),
             ("Дээшилсэн усны давхарга ямар биет вэ? Эзэлхүүн нь чулууныхтай тэнцүү.", "What solid is the layer by which the water rose? Its volume is that of the stone."), [f"Eq(pi*{R}**2*{S(up)}, pi*{r}**2*{h}/3)"], fig=fig)


@F_.kind("figure", 3, [(3, 12, 12, 6, 3), (4, 9, 9, 6, 4), (9, 4, 8, 12, 9)])
def _(r, h, R, H, x):
    v, full, k = Q(r * r * h, 3), Q(R * R * H, 3), Q(R, H)
    rx = k * x
    assert rx * rx * x / 3 == v and x < H
    kx, sq = (f"{rat(k)}x", f"({rat(k)}x)^2") if k.q == 1 else (f"{rat(k)}x", f"\\left({rat(k)}x\\right)^2")
    fig = draw({"S": (0, 0), "T": (0, H), "A": (-R, H), "B": (R, H), "W": (0, x)}, [*ring("T", R), seg("S", "A"), seg("S", "B"), seg("S", "W", dashed=True), *ring("W", rx, True, color="accent")], [("S", "W", "x", 1, .4)], height=170)
    return P(f"Хоёр сав нь орой нь доош харсан конус. Нэгдүгээр савны амсрын радиус ${r}$ см, гүн ${h}$ см, усаар дүүрэн. Хоёрдугаар савны амсрын радиус ${R}$ см, гүн ${H}$ см, хоосон. Нэгдүгээр савны бүх усыг хоёрдугаарт юүлэв. Зурагт хоёрдугаар савыг үзүүлэв. Усны $x$ гүн хэдэн см вэ?", f"Two vessels are cones with their points down. The first has rim radius ${r}$ cm and depth ${h}$ cm and is full of water. The second has rim radius ${R}$ cm and depth ${H}$ cm and is empty. All the water is poured from the first into the second, which is shown in the figure. What is the depth $x$ of the water in cm?",
             n(x), [(n(v / (R * R)), "cylinder", ("Хоёрдугаар савыг цилиндр гэж бодсон үеийн гүн. Конуст усны радиус гүнээс хамаарна.", "That would be the depth in a cylinder. In a cone the radius of the water changes with the depth.")), (n(v / full * H), "linear", ("Гүн нь эзэлхүүнтэй пропорционал биш.", "The depth is not proportional to the volume.")), (n(x ** 3), "no-cube-root", ("Энэ нь $x^3$. Куб язгуур аваагүй байна.", "That is $x^3$. The cube root was not taken."))],
             (f"Ус $\\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {rat(v)}\\pi$ см³. Төстэй гурвалжнаас хоёрдугаар саван дахь усны гадаргуугийн радиус ${kx}$. $\\frac{{1}}{{3}}\\pi \\cdot {sq} \\cdot x = {rat(v)}\\pi$, $x^3 = {x**3}$, $x = {x}$ см.", f"There are $\\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {rat(v)}\\pi$ cm³ of water. By similar triangles the water surface in the second vessel has radius ${kx}$. $\\frac{{1}}{{3}}\\pi \\cdot {sq} \\cdot x = {rat(v)}\\pi$, $x^3 = {x**3}$, $x = {x}$ cm."),
             ("Төстэй гурвалжнаар усны гадаргуугийн радиусыг $x$-ээр илэрхийлээрэй.", "Use similar triangles to write the radius of the water surface with $x$."), [f"Eq((Rational({R},{H})*{x})**2*{x}/3, Rational({r*r*h},3))"], fig=fig)


@F_.kind("figure", 3, [(60, Q(24, 5), 6, 8, 10), (15, Q(12, 5), 3, 4, 5), (65, Q(60, 13), 5, 12, 13)])
def _(s, d, r, h, l):
    pyth(r, h, l)
    assert r * l == s and Q(r * h, l) == d
    v, ds = Q(s) * d / 3, tight(d)
    foot = (r * h * h / l / l, h * r * r / l / l)
    same(sqrt(foot[0] ** 2 + foot[1] ** 2), d)
    return P(f"Конусын хажуу гадаргуу ${s}\\pi$, суурийн $O$ төвөөс байгуулагч хүртэлх зай ${ds}$. Конусын эзэлхүүнийг олоорой. {PI[0]}", f"The curved surface of a cone is ${s}\\pi$, and the distance from the centre $O$ of the base to a generator is ${ds}$. Find the volume of the cone. {PI[1]}",
             p_(v), [(p_(3 * v), "no-third"), (p_(v * Q(3, 2)), "wrong-factor", ("$\\frac{1}{3}$-ийн оронд $\\frac{1}{2}$-ээр үржүүлжээ.", "This multiplies by $\\frac{1}{2}$ instead of $\\frac{1}{3}$.")), (n(v), "no-pi", ("$\\pi$-г орхижээ.", "The $\\pi$ was left out."))],
             (f"$r$ нь радиус, $h$ нь өндөр, $\\ell$ нь байгуулагч, $d$ нь $O$-оос байгуулагч хүртэлх зай бол гурвалжны талбайгаас $rh = \\ell d$. $V = \\frac{{1}}{{3}}\\pi r \\cdot rh = \\frac{{1}}{{3}} \\cdot \\pi r\\ell \\cdot d = \\frac{{1}}{{3}} \\cdot {s}\\pi \\cdot {ds} = {pi_(v)}$.", f"Let $r$ be the radius, $h$ the height, $\\ell$ the generator and $d$ the distance from $O$ to a generator. The area of the triangle gives $rh = \\ell d$. $V = \\frac{{1}}{{3}}\\pi r \\cdot rh = \\frac{{1}}{{3}} \\cdot \\pi r\\ell \\cdot d = \\frac{{1}}{{3}} \\cdot {s}\\pi \\cdot {ds} = {pi_(v)}$."),
             ("Өндөр, радиус, байгуулагчийн гурвалжны талбайг хоёр янзаар бичээрэй.", "Write the area of the triangle of height, radius and generator in two ways."), [f"Eq(pi*{r}**2*{h}/3, {S(v)}*pi)", f"Eq({s}*{S(d)}/3, {S(v)})"],
             fig=con(r, h, {"H": foot}, [seg("O", "S", dashed=True), seg("O", "B", dashed=True), seg("O", "H", dashed=True, color="accent"), ang("H", "O", "S", right=True)], show=["O"]))


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Огтлогдсон конус", "The truncated cone"),
          ("Тэнхлэг огтлол нь адил хажуут трапец. Эхлээд түүнийг зураарай.", "The axial section is an isosceles trapezoid. Draw it first."),
          ("Огтлогдсон конусын байгуулагч, гадаргуу, эзэлхүүн, дэлгээстэй ажиллах.", "Work with the generator, surface, volume and net of a truncated cone."),
          ("$V = \\frac{\\pi h}{3}(R^2 + Rr + r^2)$, хажуу гадаргуу $\\pi(R + r)\\ell$, $\\ell^2 = h^2 + (R - r)^2$. $R$, $r$ нь сууриудын радиус, $h$ нь өндөр, $\\ell$ нь байгуулагч.", "$V = \\frac{\\pi h}{3}(R^2 + Rr + r^2)$, the curved surface is $\\pi(R + r)\\ell$ and $\\ell^2 = h^2 + (R - r)^2$. $R$ and $r$ are the radii of the bases, $h$ is the height and $\\ell$ the generator."))


def fru(R, r, h, labs=(), extra=(), pts=None, show=(), sec=False, height=180):
    ex = [shade("A", "B", "C", "D"), seg("D", "C")] if sec else []
    return con(R, h, pts, [*ex, *extra], labs, show, height, top=r)


RADII = [seg("O", "B", dashed=True), seg("T", "C")]


@G_.kind("figure", 1, [(8, 3, 13, 12), (9, 3, 10, 8), (10, 2, 17, 15)])
def _(R, r, l, h):
    pyth(R - r, h, l)
    v = (R + r) * h
    half = F(f"{2*R} + {2*r}", 2)
    return P(f"Огтлогдсон конусын сууриудын радиус ${R}$ ба ${r}$, байгуулагч ${l}$. Зурагт будсан тэнхлэг огтлолын талбайг олоорой.", f"The bases of a truncated cone have radii ${R}$ and ${r}$, and its generator is ${l}$. Find the area of the axial section, shaded in the figure.",
             n(v), [(n((R + r) * l), "slant-as-height"), (n(Q(v, 2)), "halved", ("Трапецын сууриуд нь радиус биш, диаметр.", "The parallel sides of the trapezoid are diameters, not radii.")), (p_((R + r) * l), "side-only")],
             (f"$h$ нь өндөр бол $h = \\sqrt{{{l}^2 - ({R} - {r})^2}} = {h}$. Трапецын сууриуд ${2*R}$ ба ${2*r}$. Талбай ${half} \\cdot {h} = {v}$.", f"The height is $h = \\sqrt{{{l}^2 - ({R} - {r})^2}} = {h}$. The parallel sides of the trapezoid are ${2*R}$ and ${2*r}$. The area is ${half} \\cdot {h} = {v}$."),
             ("Дээд диаметрийн үзүүрээс доод суурьт перпендикуляр буулгаарай.", "Drop a perpendicular from an end of the upper diameter to the lower base."), [f"Eq(({R}+{r})*sqrt({l}**2-({R}-{r})**2), {v})"],
             fig=fru(R, r, h, [("B", "C", l, -1)], sec=True))


@G_.kind("figure", 2, [(6, 2, 8, 4), (9, 6, 5, 10), (10, 4, 9, 6)])
def _(R, r, h, x):
    assert Q(h * r, R - r) == x
    return P(f"Конусын дээд хэсгийг суурьтай нь параллель хавтгайгаар тайрч авахад сууриудын радиус нь ${R}$ ба ${r}$, өндөр нь ${h}$ байх огтлогдсон конус үлджээ. Тайрч авсан жижиг конусын өндрийг олоорой.", f"The top of a cone is cut off by a plane parallel to the base. A truncated cone with base radii ${R}$ and ${r}$ and height ${h}$ is left. Find the height of the small cone that was cut off.",
             n(x), [(n(h + x), "whole", ("Энэ нь анхны бүтэн конусын өндөр.", "That is the height of the whole original cone.")), (n(Q(h * r, R)), "part-whole", (f"${h}$ нь бүтэн конусын өндөр биш, үлдсэн хэсгийнх.", f"${h}$ is the height of the part that is left, not of the whole cone.")), (n(Q(h * (R - r), R)), "part-whole", ("Төстэй гурвалжнуудын харгалзах талыг буруу харьцуулжээ.", "The matching sides of the similar triangles were not compared correctly."))],
             (f"$x$ нь жижиг конусын өндөр бол төстэй гурвалжнаас ${F('x', f'x + {h}')} = {F(r, R)}$. ${R}x = {r}x + {r*h}$, $x = {x}$.", f"Let $x$ be the height of the small cone. By similar triangles ${F('x', f'x + {h}')} = {F(r, R)}$. ${R}x = {r}x + {r*h}$, $x = {x}$."),
             ("Бүтэн конусыг сэргээж зураад төстэй хоёр гурвалжныг харьцуулаарай.", "Draw the whole cone again and compare two similar triangles."), [f"Eq(Rational({x},{x}+{h}), Rational({r},{R}))"],
             fig=fru(R, r, h, [("O", "T", h, 1, .5 + K * (R - r) / (2 * h))], [seg("D", "S", dashed=True), seg("C", "S", dashed=True), seg("O", "T", dashed=True)], {"S": (0, h + x)}, height=205))


@G_.kind("find-the-mistake", 2, [(5, 1, 3), (7, 1, 4), (8, 2, 3)])
def _(R, r, h):
    s = R * R + R * r + r * r
    v, m = Q(h * s, 3), (R + r) // 2
    w, hp = m * m * h, F(f"{h}\\pi", 3)
    return P(f"Огтлогдсон конусын сууриудын радиус ${R}$ ба ${r}$, өндөр ${h}$. Билгүүн: «Дундаж радиус ${m}$ тул $V = \\pi \\cdot {m}^2 \\cdot {h} = {w}\\pi$» гэв. Алдааг засаж, эзэлхүүнийг олоорой. {PI[0]}", f"The bases of a truncated cone have radii ${R}$ and ${r}$, and its height is ${h}$. Bilguun says, “The mean radius is ${m}$, so $V = \\pi \\cdot {m}^2 \\cdot {h} = {w}\\pi$.” Correct the mistake and find the volume. {PI[1]}",
             p_(v), [(p_(w), "student"), (p_(Q(h * (R * R + r * r), 3)), "no-mixed"), (p_(3 * v), "no-third", ("$\\frac{1}{3}$ үржүүлэгчийг мартжээ.", "The factor $\\frac{1}{3}$ was forgotten."))],
             (f"Радиус квадрат зэрэгт орох тул хоёр радиусыг дундажлаж болохгүй. $V = {hp}({R}^2 + {R} \\cdot {r} + {r}^2) = {hp} \\cdot {s} = {pi_(v)}$.", f"The radius is squared, so the two radii cannot be averaged. $V = {hp}({R}^2 + {R} \\cdot {r} + {r}^2) = {hp} \\cdot {s} = {pi_(v)}$."),
             ("Огтлогдсон конусын эзэлхүүний томьёонд гурван гишүүн бий.", "The volume formula of a truncated cone has three terms."), [f"Eq(pi*{h}*({R}**2+{R}*{r}+{r}**2)/3, {S(v)}*pi)", f"Eq(pi*{R}**2*Rational({h*R},{R-r})/3 - pi*{r}**2*Rational({h*r},{R-r})/3, {S(v)}*pi)"])


@G_.kind("reverse", 2, [(2, 4, 6, 56), (3, 6, 4, 84), (1, 5, 3, 31)])
def _(r, R, h, v):
    assert Q(h * (R * R + R * r + r * r), 3) == v
    k = 3 * v // h
    rR = f"{'' if r == 1 else r}R"
    hp = f"{'' if h == 3 else h // 3 if h % 3 == 0 else ''}\\pi" if h % 3 == 0 else F(f"{h}\\pi", 3)
    return P(f"Огтлогдсон конусын дээд суурийн радиус ${r}$, өндөр ${h}$, эзэлхүүн ${v}\\pi$. Доод суурийн радиусыг олоорой.", f"The upper base of a truncated cone has radius ${r}$. Its height is ${h}$ and its volume is ${v}\\pi$. Find the radius of the lower base.",
             n(R), [(n(R + r), "sign", ("Квадрат тэгшитгэлийн сөрөг шийдийн тэмдгийг хаяжээ.", "That is the negative solution of the quadratic equation with its sign dropped.")), (s_(1, k - r * r), "no-mixed"), (n(k - r * r), "halfway", (f"Энэ нь $R^2 + {rR}$ илэрхийллийн утга, $R$ биш.", f"That is the value of $R^2 + {rR}$, not of $R$."))],
             (f"$R$ нь доод суурийн радиус бол ${hp}(R^2 + {rR} + {r*r}) = {v}\\pi$, $R^2 + {rR} - {k-r*r} = 0$. Шийд нь ${R}$ ба ${-R-r}$. Радиус эерэг тул $R = {R}$.", f"Let $R$ be the lower radius. ${hp}(R^2 + {rR} + {r*r}) = {v}\\pi$, $R^2 + {rR} - {k-r*r} = 0$. The solutions are ${R}$ and ${-R-r}$. A radius is positive, so $R = {R}$."),
             ("Эзэлхүүний томьёонд орлуулаад гарсан квадрат тэгшитгэлийг бодоорой.", "Put the numbers into the volume formula and solve the quadratic equation."), [f"Eq(pi*{h}*({R}**2+{R}*{r}+{r}**2)/3, {v}*pi)", f"Eq(expand((x-{R})*(x+{R+r})), x**2+{r}*x-{k-r*r})"],
             fig=fru(R, r, h, [("O", "T", h, 1, .5 + K * (R - r) / (2 * h)), ("U", "V", r, 1)], [seg("O", "T", dashed=True), seg("T", "C")]))


@G_.kind("figure", 3, [(5, 3, 8, 90), (7, 4, 9, 120), (9, 4, 10, 180)])
def _(R, r, l, th):
    assert Q(360 * (R - r), l) == th
    L = Q(l * R, R - r)
    return P(f"Огтлогдсон конусын сууриудын радиус ${R}$ ба ${r}$, байгуулагч ${l}$. Хажуу гадаргууг нь дэлгэхэд нэг төвтэй хоёр нум, хоёр хэрчмээр хүрээлэгдсэн дүрс гарна. Нумуудын төв өнцөг хэдэн градус вэ?", f"The bases of a truncated cone have radii ${R}$ and ${r}$, and its generator is ${l}$. Its curved surface unrolls into a shape bounded by two arcs with the same centre and by two segments. How many degrees is the central angle of the arcs?",
             f"${th}^\\circ$", [(f"${rat(Q(360*R, l))}^\\circ$", "whole", (f"${l}$ нь бүтэн конусын байгуулагч биш, түүний хэсэг.", f"${l}$ is only a part of the generator of the whole cone.")), (f"${rat(Q(360*r, l))}^\\circ$", "whole", (f"Тайрагдсан жижиг конусын байгуулагч ${l}$ биш.", f"The generator of the small cone that is missing is not ${l}$.")), (f"${rat(Q(th, 2))}^\\circ$", "halved")],
             (f"$L$ нь бүтэн конусын байгуулагч бол ${F(f'L - {l}', 'L')} = {F(r, R)}$, $L = {rat(L)}$. Их нумын урт $2\\pi \\cdot {R}$ тул төв өнцөг $360^\\circ \\cdot {R} : {rat(L)} = {th}^\\circ$.", f"Let $L$ be the generator of the whole cone. ${F(f'L - {l}', 'L')} = {F(r, R)}$, $L = {rat(L)}$. The longer arc is $2\\pi \\cdot {R}$, so the central angle is $360^\\circ \\cdot {R} : {rat(L)} = {th}^\\circ$."),
             ("Тайрагдсан оройг нөхөж бүтэн конус болгоод дэлгээрэй.", "Put the missing tip back and unroll the whole cone."), [f"Eq(360*{R}/{S(L)}, {th})", f"Eq(({S(L)}-{l})/{S(L)}, Rational({r},{R}))"],
             fig=fru(R, r, sqrt(l * l - (R - r) ** 2), [("B", "C", l, -1), ("O", "B", R, .85, .3), ("U", "V", r, 1)], RADII, show={"T": "", "O": ""}))


@G_.kind("figure", 3, [(7, 1, 8, 10), (17, 7, 24, 26), (23, 7, 30, 34)])
def _(R, r, h, l):
    pyth(R - r, h, l)
    assert h == R + r
    v = (R + r) * l
    return P(f"Огтлогдсон конусын сууриудын радиус ${R}$ ба ${r}$. Тэнхлэг огтлолынх нь диагоналиуд хоорондоо перпендикуляр. Хажуу гадаргуугийн талбайг олоорой. {PI[0]}", f"The bases of a truncated cone have radii ${R}$ and ${r}$. The diagonals of its axial section are perpendicular to each other. Find the curved surface area. {PI[1]}",
             p_(v), [(p_((R + r) * h), "height-as-slant"), (p_(2 * v), "doubled"), (p_((R - r) * l), "difference", ("Радиусуудыг хасжээ. Хажуу гадаргууд нийлбэр нь орно.", "The radii were subtracted. The curved surface needs their sum."))],
             (f"Диагоналиуд суурьтай $45^\\circ$ өнцөг үүсгэнэ. Тэдгээрийн огтлолцлын цэгээс доод суурь хүртэл ${R}$, дээд суурь хүртэл ${r}$ зайтай тул өндөр ${R} + {r} = {h}$. $\\ell = \\sqrt{{{h}^2 + ({R} - {r})^2}} = {l}$. $\\pi({R} + {r}) \\cdot {l} = {v}\\pi$.", f"The diagonals make angles of $45^\\circ$ with the parallel sides. Their common point is ${R}$ above the lower side and ${r}$ below the upper one, so the height is ${R} + {r} = {h}$. $\\ell = \\sqrt{{{h}^2 + ({R} - {r})^2}} = {l}$. $\\pi({R} + {r}) \\cdot {l} = {v}\\pi$."),
             ("Диагоналиудын огтлолцлын цэгээс хоёр суурь хүртэлх зайг олж нэмээрэй.", "Find the distances from the common point of the diagonals to the two parallel sides and add them."), [f"Eq(({R}+{r})*({R}+{r}) - {h}*{h}, 0)", f"Eq(({R}+{r})*sqrt(({R}+{r})**2+({R}-{r})**2), {v})"],
             fig=fru(R, r, h, [], [seg("A", "C", dashed=True), seg("B", "D", dashed=True), ang("X", "A", "B", right=True)], {"X": (0, R)}, sec=True, height=205))


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Эргэлтийн бие ба хамгийн богино зам", "Solids of revolution and shortest paths"),
          ("Биет дээрх замыг олохын тулд гадаргууг эхлээд дэлгээрэй.", "To find a path on a solid, unroll its surface first."),
          ("Хавтгай дүрс эргэхэд гарах биетийн эзэлхүүн, муруй гадаргуу дээрх хамгийн богино замыг олох.", "Find volumes of solids made by turning flat shapes, and shortest paths on a curved surface."),
          ("Тэнхлэгт перпендикуляр хэрчим дугуй зурна. Дэлгээс дээр хамгийн богино зам шулуун хэрчим болно.", "A segment perpendicular to the axis sweeps out a disc. On the net the shortest path is a straight segment."))


@H_.kind("figure", 1, [(3, 5, 2), (4, 3, 1), (2, 6, 3)])
def _(w, h, d):
    v = ((w + d) ** 2 - d * d) * h
    fig = draw({"A": (d, 0), "B": (d + w, 0), "C": (d + w, h), "D": (d, h), "N": (0, h / 2), "M": (d, h / 2), "u": (0, -.6), "v": (0, h + .6)},
               [polygon("A", "B", "C", "D", fill=True), *[seg(a, b) for a, b in ("AB", "BC", "CD", "DA")], seg("u", "v", dashed=True, color="accent"), seg("N", "M", dashed=True)], [("A", "B", w, -1), ("B", "C", h, -1), ("N", "M", d, 1)], height=180)
    return P(f"${w} \\times {h}$ хэмжээтэй тэгш өнцөгтийг ${h}$ урттай талтай нь параллель, түүнээс ${d}$ зайд орших шулууныг тойруулан нэг бүтэн эргүүлэв. Зурагт тэгш өнцөгт ба эргэх тэнхлэгийг үзүүлэв. Гарсан биетийн эзэлхүүнийг олоорой. {PI[0]}", f"A ${w} \\times {h}$ rectangle is turned a full circle about a line that is parallel to its side of length ${h}$ and lies at distance ${d}$ from it. The figure shows the rectangle and the axis. Find the volume of the solid. {PI[1]}",
             p_(v), [(p_((w + d) ** 2 * h), "hole", ("Голын хоосон цилиндрийг хасаагүй байна.", "The empty cylinder in the middle was not taken away.")), (p_(w * w * h), "difference-squared", ("Тэгш өнцөгтийн талыг радиус гэж авчээ. Биет голдоо хоосон.", "The side of the rectangle was taken for a radius. The solid is hollow in the middle.")), (p_(d * d * h), "other-part", ("Энэ нь голын хоосон хэсэг.", "That is the empty part in the middle."))],
             (f"Биет нь хоолой: гаднах радиус ${d} + {w} = {d+w}$, дотоод радиус ${d}$, өндөр ${h}$. $\\pi({d+w}^2 - {d}^2) \\cdot {h} = {v}\\pi$.", f"The solid is a pipe: outer radius ${d} + {w} = {d+w}$, inner radius ${d}$, height ${h}$. $\\pi({d+w}^2 - {d}^2) \\cdot {h} = {v}\\pi$."),
             ("Тэнхлэгт хамгийн ойр ба хамгийн хол тал ямар цилиндр зурах вэ?", "Which cylinders do the nearest side and the farthest side sweep out?"), [f"Eq(pi*({w}+{d})**2*{h}-pi*{d}**2*{h}, {v}*pi)"], fig=fig)


@H_.kind("figure", 2, [(4, 7, 3), (5, 11, 6), (3, 6, 4)])
def _(a, b, p):
    v, co = p * p * a + Q(p * p * (b - a), 3), Q(p * p * (b - a), 3)
    fig = draw({"A": (0, 0), "B": (b, 0), "C": (a, p), "D": (0, p), "s": (-.9, 0), "t": (b + .9, 0)}, [polygon("A", "B", "C", "D", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("s", "A", dashed=True, color="accent"), seg("B", "t", dashed=True, color="accent"), ang("A", "B", "D", right=True)],
               [("A", "B", b, -1), ("D", "C", a, 1), ("A", "D", p, 1)], height=150)
    return P(f"Зурагт ${a}$ ба ${b}$ суурьтай, ${p}$ өндөртэй тэгш өнцөгт трапец өгөв. Трапецыг урт суурийг нь агуулсан шулууныг тойруулан нэг бүтэн эргүүлэв. Гарсан биетийн эзэлхүүнийг олоорой. {PI[0]}", f"The figure shows a right trapezoid with parallel sides ${a}$ and ${b}$ and height ${p}$. It is turned a full circle about the line that contains its longer parallel side. Find the volume of the solid. {PI[1]}",
             p_(v), [(p_(p * p * b), "no-third"), (p_(p * p * a), "part", ("Энэ нь зөвхөн цилиндр хэсэг.", "That is only the cylinder.")), (p_(co), "part", ("Энэ нь зөвхөн конус хэсэг.", "That is only the cone."))],
             (f"Цилиндр: $\\pi \\cdot {p}^2 \\cdot {a} = {p*p*a}\\pi$. Конусын өндөр ${b} - {a} = {b-a}$: $\\frac{{1}}{{3}}\\pi \\cdot {p}^2 \\cdot {b-a} = {pi_(co)}$. Нийт ${pi_(v)}$.", f"Cylinder: $\\pi \\cdot {p}^2 \\cdot {a} = {p*p*a}\\pi$. The cone has height ${b} - {a} = {b-a}$: $\\frac{{1}}{{3}}\\pi \\cdot {p}^2 \\cdot {b-a} = {pi_(co)}$. In all ${pi_(v)}$."),
             ("Трапецыг тэгш өнцөгт ба гурвалжинд хуваагаарай.", "Split the trapezoid into a rectangle and a triangle."), [f"Eq(pi*{p}**2*{a}+pi*{p}**2*({b}-{a})/3, {S(v)}*pi)"], fig=fig)


@H_.kind("figure", 2, [(24, 5, 13), (32, 12, 20), (30, 8, 17)])
def _(c, h, d):
    pyth(c // 2, h, d)
    r = c / 2 / pi
    pts = {f"w{i}": rim(r, 180 + 9 * i, h * i / 20) for i in range(21)}  # the way over the front, lifted evenly
    fig = cyl(r, h, pts, [seg(f"w{i}", f"w{i+1}", color="accent") for i in range(20)], [], {"A": "A", "C": "B"})
    return P(f"Цилиндрийн суурийн тойргийн урт ${c}$ см, өндөр ${h}$ см. Зурагт $A$ цэг доод суурийн тойрог дээр, $B$ цэг дээд суурийн тойрог дээр, тэнхлэгийн эсрэг талд байна. Шоргоолж хажуу гадаргуугаар $A$-аас $B$ хүртэл явна. Хамгийн богино зам хэдэн см вэ?", f"The circumference of the base of a cylinder is ${c}$ cm and its height is ${h}$ cm. In the figure the point $A$ is on the lower circle and $B$ on the upper circle, on opposite sides of the axis. An ant walks on the curved surface from $A$ to $B$. How many cm long is its shortest path?",
             n(d), [(n(c // 2 + h), "sum-of-legs", ("Энэ нь суурийг тойроод дараа нь босоо авирсан зам. Дэлгээс дээр шулуунаар явбал богино.", "That goes around the base and then straight up. A straight line on the net is shorter.")), (s_(1, c * c + h * h), "full-turn"), (n(c // 2), "halfway", ("Энэ нь зөвхөн хөндлөн явсан зам.", "That is only the way around, without the climb."))],
             (f"Хажуу гадаргууг дэлгэхэд $A$ ба $B$ хооронд хөндлөн ${c} : 2 = {c//2}$ см, босоо ${h}$ см байна. $\\sqrt{{{c//2}^2 + {h}^2}} = {d}$ см.", f"On the net $A$ and $B$ are ${c} : 2 = {c//2}$ cm apart sideways and ${h}$ cm apart in height. $\\sqrt{{{c//2}^2 + {h}^2}} = {d}$ cm."),
             ("Дэлгэсэн тэгш өнцөгт дээр хоёр цэгийг тэмдэглээрэй.", "Mark the two points on the unrolled rectangle."), [f"Eq(sqrt(({c}/2)**2+{h}**2), {d})"], fig=fig)


@H_.kind("figure", 2, [(3, 40, 160, 200), (4, 45, 240, 300), (4, 60, 100, 260)])
def _(k, c, h, d):
    pyth(k * c, h, d)
    r = max(c / 2 / pi, h / 7)  # a thin pole would hide the ribbon; the statement says the figure is not to scale
    N, deg = 24 * k, lambda i: 180 + 15 * i
    pts = {f"w{i}": rim(r, deg(i), h * i / N) for i in range(N + 1)}
    ex = [seg(f"w{i}", f"w{i+1}", color="accent", **hid(deg(i + .5))) for i in range(N)]
    return P(f"Тойргийн урт нь ${c}$ см, өндөр нь ${h}$ см цилиндр баганыг тууз доод захаас нь дээд зах хүртэл яг ${k}$ удаа жигд ороожээ. Тууз баганын нэг ижил босоо шулуун дээр эхэлж, төгссөн. Туузны урт хэдэн см вэ? Зураг масштабгүй.", f"A ribbon goes evenly around a cylindrical pole exactly ${k}$ times, from its bottom edge to its top edge. The circumference of the pole is ${c}$ cm and its height is ${h}$ cm. The ribbon starts and ends on the same vertical line of the pole. How many cm long is the ribbon? The figure is not to scale.",
             n(d), [(s_(1, c * c + h * h), "one-turn", ("Нэг л удаа ороосон гэж бодсон байна.", "This is for only one turn.")), (n(k * c + h), "sum-of-legs", ("Ороолтын урт ба өндрийг шууд нэмжээ. Дэлгээс дээр тууз гипотенуз болно.", "The turns and the height were simply added. On the net the ribbon is a hypotenuse.")), (n(k * c), "halfway", ("Энэ нь зөвхөн тойрсон урт. Дээш өгссөнийг тооцоогүй.", "That is only the way around. The climb was left out."))],
             (f"${k}$ ороолтыг дараалуулан дэлгэхэд катетууд нь ${k} \\cdot {c} = {k*c}$ см ба ${h}$ см тэгш өнцөгт гурвалжин гарна. $\\sqrt{{{k*c}^2 + {h}^2}} = {d}$ см.", f"Unroll all ${k}$ turns one after another: a right triangle with legs ${k} \\cdot {c} = {k*c}$ cm and ${h}$ cm. $\\sqrt{{{k*c}^2 + {h}^2}} = {d}$ cm."),
             ("Баганыг хавтгай шалан дээр өнхрүүлбэл тууз ямар шугам үлдээх вэ?", "What line does the ribbon leave if the pole is rolled along a flat floor?"), [f"Eq(sqrt(({k}*{c})**2+{h}**2), {d})"], fig=cyl(r, h, pts, ex, height=215))


@H_.kind("figure", 3, [(12, 5, 11, 13, 20), (8, 6, 9, 10, 17), (15, 8, 12, 17, 25)])
def _(p, e, c, a, b):
    pyth(p, e, a), pyth(p, e + c, b)
    v = Q(p * p * c, 3)
    fig = draw({"A": (0, 0), "B": (c, 0), "C": (-e, p), "s": (-e - 1.5, 0), "t": (c + 2, 0)}, [polygon("A", "B", "C", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("s", "A", dashed=True, color="accent"), seg("B", "t", dashed=True, color="accent")],
               [("A", "B", c, -1), ("A", "C", a, 1), ("B", "C", b, -1)], ["A", "B", "C"], 170)
    return P(f"$ABC$ гурвалжны талууд $AB = {c}$, $AC = {a}$, $BC = {b}$. Гурвалжныг $AB$ шулууныг тойруулан нэг бүтэн эргүүлэв. Гарсан биетийн эзэлхүүнийг олоорой. {PI[0]}", f"The sides of triangle $ABC$ are $AB = {c}$, $AC = {a}$ and $BC = {b}$. The triangle is turned a full circle about the line $AB$. Find the volume of the solid. {PI[1]}",
             p_(v), [(p_(Q(p * p * (c + e), 3)), "hole", ("Энэ нь бүтэн том конус. Дотор нь ухагдсан жижиг конусыг хасаагүй байна.", "That is the whole large cone. The small cone hollowed out of it was not taken away.")), (p_(Q(p * p * (c + 2 * e), 3)), "added", ("Жижиг конусыг хасахын оронд нэмжээ.", "The small cone was added instead of taken away.")), (p_(3 * v), "no-third")],
             (f"$C$-ээс $AB$ шулуунд буусан $CH$ перпендикулярын суурь $H$ нь $AB$ хэрчмийн гадна оршино. $AH = x$ бол ${a}^2 - x^2 = {b}^2 - (x + {c})^2$, $x = {e}$, $CH = {p}$. Том конусаас жижгийг хасвал $\\frac{{1}}{{3}}\\pi \\cdot {p}^2 \\cdot {c+e} - \\frac{{1}}{{3}}\\pi \\cdot {p}^2 \\cdot {e} = {pi_(v)}$.", f"The foot $H$ of the perpendicular $CH$ from $C$ to the line $AB$ lies outside the segment $AB$. With $AH = x$: ${a}^2 - x^2 = {b}^2 - (x + {c})^2$, $x = {e}$, $CH = {p}$. The large cone minus the small one is $\\frac{{1}}{{3}}\\pi \\cdot {p}^2 \\cdot {c+e} - \\frac{{1}}{{3}}\\pi \\cdot {p}^2 \\cdot {e} = {pi_(v)}$."),
             ("$C$-ээс $AB$ шулуунд перпендикуляр буулгаарай. Биет нь хоёр конусын ялгавар болно.", "Drop the perpendicular from $C$ to the line $AB$. The solid is the difference of two cones."), [f"Eq({a}**2-{e}**2, {b}**2-({e}+{c})**2)", f"Eq(pi*({a}**2-{e}**2)*({c}+{e})/3-pi*({a}**2-{e}**2)*{e}/3, {S(v)}*pi)"], fig=fig)


@H_.kind("figure", 3, [(4, 8, 6, 10), (6, 12, 5, 13), (10, 20, 15, 25)])
def _(r, l, m, d):
    pyth(l, m, d)
    assert 2 * r == l
    h, k = sqrt(l * l - r * r), m / l
    return P(f"Конусын суурийн радиус ${r}$, байгуулагч ${l}$. $AB$ нь суурийн диаметр. $M$ цэг $SB$ байгуулагч дээр, $SM = {m}$. Хажуу гадаргуугаар $A$-аас $M$ хүртэлх хамгийн богино замын уртыг олоорой.", f"A cone has base radius ${r}$ and generator ${l}$. $AB$ is a diameter of the base. The point $M$ is on the generator $SB$ with $SM = {m}$. Find the length of the shortest path from $A$ to $M$ on the curved surface.",
             n(d), [(s_(1, l * l + m * m - l * m), "straight-through", ("Энэ нь конусын дотуур явсан шулуун хэрчим.", "That is the straight segment through the inside of the cone.")), (n(l + m), "over-the-tip", ("Энэ нь оройг дайрсан зам.", "That is the way over the tip.")), (n(l), "generator")],
             (f"Дэлгэхэд ${l}$ радиустай, ${F(r, l)} \\cdot 360^\\circ = 180^\\circ$ өнцөгтэй сектор гарна. $B$ нь нумын дунд байх тул $\\angle ASM = 90^\\circ$. $AM = \\sqrt{{{l}^2 + {m}^2}} = {d}$.", f"The net is a sector of radius ${l}$ with angle ${F(r, l)} \\cdot 360^\\circ = 180^\\circ$. $B$ is in the middle of the arc, so $\\angle ASM = 90^\\circ$. $AM = \\sqrt{{{l}^2 + {m}^2}} = {d}$."),
             ("Хажуу гадаргууг $SA$-аар зүсэж дэлгээд $\\angle ASB$-г олоорой.", "Cut the curved surface along $SA$, unroll it and find $\\angle ASB$."), [f"Eq(sqrt({l}**2+{m}**2-2*{l}*{m}*cos(pi*{r}/{l})), {d})"],
             fig=con(r, h, {"M": (r * k, h * (1 - k))}, [seg("A", "B", dashed=True)], [], ["S", "A", "B", "M"], 200))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Энд нэмэлт байгуулалт эсвэл шинэ өнцгөөс харах хэрэгтэй.", "These need an extra line or a new way of looking."),
          ("Огтлол, дэлгээс, эзэлхүүнийг хослуулсан хүнд бодлого бодох.", "Solve hard problems that join sections, nets and volumes."),
          ("Биетийг хавтгай дүрс болгож болох эсэхийг эхлээд бодоорой.", "Ask first how the solid can be turned into a flat figure."))


@X_.kind("multi-step", 3, [(60, 80, 100), (50, 120, 130), (80, 150, 170)])
def _(a, b, c):
    pyth(a, b, c)
    r, h, g = c / 2, .75 * c, -100
    p1, q1 = g - 2 * degrees(asin(a / c)), g + 2 * degrees(asin(b / c))  # the central angles of the two chords
    same(q1 - p1, 180)
    pts = {}
    for k, d in zip("GPQ", (g, p1, q1)):
        x, y = rim(r, d)
        pts |= {k: (x, y), k.lower(): (x, y + h)}
    fig = cyl(r, h, pts, [shade("G", "P", "p", "g"), shade("G", "Q", "q", "g"), seg("g", "p"), seg("g", "q"), seg("G", "g"), *front("P", "p", p1), *front("Q", "q", q1), ang("g", "p", "q", right=True)], height=200)
    return P(f"Цилиндрийн нэг байгуулагчийг дайруулан хоорондоо перпендикуляр хоёр хавтгай татав. Тэдгээрээр огтолсон хоёр тэгш өнцөгт огтлолын талбай ${a}$ ба ${b}$. Цилиндрийн тэнхлэг огтлолын талбайг олоорой.", f"Two planes, perpendicular to each other, are drawn through one generator of a cylinder. They cut the cylinder in two rectangles of area ${a}$ and ${b}$. Find the area of the axial section of the cylinder.",
             n(c), [(n(a + b), "sum", ("Хөвчүүд нэг шулуун дээр биш тул талбайг нэмж болохгүй.", "The chords are not on one line, so the areas cannot be added.")), (n(Q(a + b, 2)), "mean", ("Энэ нь дундаж. Хөвчүүдийн хооронд Пифагорын теорем үйлчилнэ.", "That is the mean. The chords are linked by the Pythagorean theorem.")), (n(b - a), "difference", ("Талбайнуудыг хасах үндэслэл алга. Суурь дахь гурвалжныг хараарай.", "There is no reason to subtract the areas. Look at the triangle in the base."))],
             (f"$h$ нь өндөр бол хөвчүүд ${F(a, 'h')}$ ба ${F(b, 'h')}$, хоорондоо перпендикуляр. Тойрогт багтсан тэгш өнцөг диаметрт тулна: $2r = \\sqrt{{{F(f'{a}^2', 'h^2')} + {F(f'{b}^2', 'h^2')}}} = {F(c, 'h')}$. Тэнхлэг огтлол $2r \\cdot h = {c}$.", f"Let $h$ be the height. The chords are ${F(a, 'h')}$ and ${F(b, 'h')}$ and are perpendicular. A right angle inscribed in a circle stands on a diameter: $2r = \\sqrt{{{F(f'{a}^2', 'h^2')} + {F(f'{b}^2', 'h^2')}}} = {F(c, 'h')}$. The axial section is $2r \\cdot h = {c}$."),
             ("Суурийг дээрээс нь зураад хоёр хөвчийн хоорондох өнцөг юунд тулж байгааг хараарай.", "Draw the base from above and see what the angle between the two chords stands on."), [f"Eq(sqrt({a}**2+{b}**2), {c})"], fig=fig)


@X_.kind("multi-step", 3, [(6, 120), (8, 135), (10, 120)])
def _(l, th):
    v = Q(l * l, 2)
    ax = s_(Q(l * l, 4), 3) if th == 120 else s_(Q(l * l, 4), 2)
    r, h = l * sin(radians(th / 2)), l * cos(radians(th / 2))
    return P(f"Конусын байгуулагч ${l}$, тэнхлэг огтлолынх нь оройн өнцөг ${th}^\\circ$. Конусыг оройг нь дайрсан хавтгайгаар огтлоход гарах гурвалжны талбайн хамгийн их утгыг олоорой.", f"The generator of a cone is ${l}$, and the angle at the tip of its axial section is ${th}^\\circ$. Planes through the tip cut the cone in triangles. Find the greatest area of such a triangle.",
             n(v), [(ax, "axial", ("Энэ нь тэнхлэг огтлолын талбай. Оройн өнцөг мохоо үед илүү их талбайтай огтлол бий.", "That is the area of the axial section. When the angle at the tip is obtuse, another section is larger.")), (n(l * l), "no-half"), (p_(v), "no-pi", ("Огтлол нь гурвалжин. Түүний талбайд $\\pi$ орохгүй.", "The section is a triangle. Its area has no $\\pi$."))],
             (f"Огтлолын хоёр тал байгуулагч. Хоорондох өнцөг нь $\\alpha$ бол талбай $\\frac{{1}}{{2}} \\cdot {l}^2 \\cdot \\sin \\alpha$. $\\alpha$ нь $0^\\circ$-аас их, ${th}^\\circ$-аас хэтрэхгүй дурын утга авах тул $90^\\circ$ байж болно. Тэгвэл $\\sin \\alpha = 1$, талбай ${rat(v)}$.", f"Two sides of a section are generators. With the angle $\\alpha$ between them the area is $\\frac{{1}}{{2}} \\cdot {l}^2 \\cdot \\sin \\alpha$. $\\alpha$ takes every value greater than $0^\\circ$ and not above ${th}^\\circ$, so it can be $90^\\circ$. Then $\\sin \\alpha = 1$ and the area is ${rat(v)}$."),
             ("Огтлолын талбайг хоёр байгуулагчийн хоорондох өнцгөөр илэрхийлээрэй.", "Write the area of a section with the angle between its two generators."), [f"Eq({l}**2*sin(pi/2)/2, {S(v)})", f"{th} > 90"],
             fig=con(r, h, extra=[seg("A", "B", dashed=True), ang("S", "A", "B", f"{th}°", right=False)], height=150, k=.12))


@X_.kind("reverse", 3, [(6, 3, 4, 5), (12, 4, 6, 10), (15, 10, 12, 13)])
def _(R, r, h, l):
    pyth(R - r, h, l)
    assert l * (R + r) == R * R + r * r
    return P(f"Огтлогдсон конусын сууриудын радиус ${R}$ ба ${r}$. Хажуу гадаргуугийн талбай нь хоёр суурийн талбайн нийлбэртэй тэнцүү. Огтлогдсон конусын өндрийг олоорой.", f"The bases of a truncated cone have radii ${R}$ and ${r}$. Its curved surface is equal to the sum of the areas of its two bases. Find the height of the truncated cone.",
             n(h), [(n(l), "generator"), (n(Q(h, 2)), "halved"), (n(R - r), "wrong-leg", ("Энэ нь радиусуудын ялгавар, тэгш өнцөгт гурвалжны нөгөө катет.", "That is the difference of the radii, the other leg of the right triangle."))],
             (f"$\\ell$ нь байгуулагч бол $\\pi({R} + {r})\\ell = \\pi \\cdot {R}^2 + \\pi \\cdot {r}^2$, ${R+r}\\ell = {R*R+r*r}$, $\\ell = {l}$. Өндөр $\\sqrt{{{l}^2 - ({R} - {r})^2}} = {h}$.", f"With the generator $\\ell$: $\\pi({R} + {r})\\ell = \\pi \\cdot {R}^2 + \\pi \\cdot {r}^2$, ${R+r}\\ell = {R*R+r*r}$, $\\ell = {l}$. The height is $\\sqrt{{{l}^2 - ({R} - {r})^2}} = {h}$."),
             ("Талбайнуудын тэнцлээс байгуулагчийг эхэлж олоорой.", "Find the generator first, from the equality of the areas."), [f"Eq(sqrt((Rational({R*R+r*r},{R+r}))**2-({R}-{r})**2), {h})"],
             fig=fru(R, r, h, [("O", "B", R, .85, .3), ("U", "V", r, 1)], RADII, show={"T": "", "O": ""}))


@X_.kind("figure", 3, [(24, 4, 5, 15), (16, 2, 4, 10), (30, 3, 5, 17)])
def _(c, a, b, d):
    pyth(c // 2, a + b, d)
    r, h = c / 2 / pi, 1.4 * (a + b)
    fig = lambda u: cyl(r, h, {"P": (-r, h - a), "Q": (r, h - b)}, [], [("P", "D", f"{a} {u}", 1), ("Q", "C", f"{b} {u}", -1)], {"P": "A", "Q": "B"}, 200)
    return P(f"Цилиндр шилэн аяганы тойргийн урт ${c}$ см. Гадна хананд, амсраас ${a}$ см доор $A$ цэгт шоргоолж байна. Дотор хананд, амсраас ${b}$ см доор, тэнхлэгийн яг эсрэг талын $B$ цэгт зөгийн балны дусал байна. Шоргоолж амсрыг давж $B$ цэгт хүрнэ. Хамгийн богино зам хэдэн см вэ? Шилний зузааныг тооцохгүй.", f"The circumference of a cylindrical glass is ${c}$ cm. An ant is at the point $A$ on the outside wall, ${a}$ cm below the rim. A drop of honey is at the point $B$ on the inside wall, ${b}$ cm below the rim, exactly on the opposite side of the axis. The ant walks over the rim to $B$. How many cm long is its shortest path? Ignore the thickness of the glass.",
             n(d), [(s_(1, (c // 2) ** 2 + (b - a) ** 2), "no-reflection", ("Ингэвэл шоргоолж амсрыг давахгүй, ханыг нэвт гарна.", "That path does not go over the rim. It goes through the wall.")), (n(c // 2 + a + b), "sum-of-legs", ("Энэ нь босоо ба хөндлөн хэсгээр явсан зам. Ташуу явбал богино.", "That goes straight up, around and straight down. A slanting way is shorter.")), (s_(1, c * c + (a + b) ** 2), "full-turn")],
             (f"Ханыг дэлгээд дотор талыг амсраар нь дээш эргүүлбэл $B$ амсраас ${b}$ см дээр гарна. Хөндлөн ${c} : 2 = {c//2}$ см, босоо ${a} + {b} = {a+b}$ см. $\\sqrt{{{c//2}^2 + {a+b}^2}} = {d}$ см.", f"Unroll the wall and flip the inside up over the rim: $B$ is then ${b}$ cm above the rim. Sideways ${c} : 2 = {c//2}$ cm, upright ${a} + {b} = {a+b}$ cm. $\\sqrt{{{c//2}^2 + {a+b}^2}} = {d}$ cm."),
             ("Дотор ханын дэлгээсийг амсрын шугамын хувьд тэгш хэмээр хувиргаарай.", "Reflect the net of the inside wall in the line of the rim."), [f"Eq(sqrt(({c}/2)**2+({a}+{b})**2), {d})"], fig=(fig("см"), fig("cm")))


@X_.kind("figure", 3, [(3, 10), (5, 14), (2, 9)])
def _(r, h):
    assert 2 * r < h
    v = r * r * (h - r)
    k = sqrt(.5)
    at = lambda x, y: ((x + y) * k, (y - x) * k)  # the glass leans 45 degrees to the right
    pts = {"A": at(0, 0), "B": at(2 * r, 0), "C": at(2 * r, h), "D": at(0, h), "W": at(0, h - 2 * r)}
    same(pts["W"][1], pts["C"][1])
    y0 = pts["B"][1]
    pts |= {"g": (pts["A"][0] - 1, y0), "k": (pts["C"][0] + 1, y0)}
    fig = draw(pts, [polygon("A", "B", "C", "W", fill=True), seg("A", "B"), seg("B", "C"), seg("A", "D"), seg("W", "C", color="accent"), seg("g", "k"), ang("B", "k", "C", "45°", right=False)], height=190)
    return P(f"Суурийн радиус нь ${r}$ см, өндөр нь ${h}$ см цилиндр аяга усаар дүүрэн байв. Тэнхлэг нь хэвтээ хавтгайтай $45^\\circ$ өнцөг үүсгэтэл аягыг аажмаар хазайлгав. Зурагт тэнхлэгийг дайрсан огтлолыг үзүүлэв. Аяганд хэдэн см³ ус үлдсэн бэ? {PI[0]}", f"A cylindrical glass with base radius ${r}$ cm and height ${h}$ cm was full of water. It is slowly tilted until its axis makes an angle of $45^\\circ$ with the horizontal plane. The figure shows a section through the axis. How many cm³ of water are left in the glass? {PI[1]}",
             p_(v), [(p_(r ** 3), "other-part", ("Энэ нь асгарсан ус.", "That is the water that ran out.")), (p_(r * r * h), "full", ("Энэ нь дүүрэн аяганы ус.", "That is the water in the full glass.")), (p_(r * r * (h - 2 * r)), "doubled", ("Асгарсан ус бүтэн цилиндр биш, түүний хагас.", "The water that ran out is half of a cylinder, not a whole one."))],
             (f"Усны гадаргуу хэвтээ тул аяганы ханатай $45^\\circ$ өнцөг үүсгэнэ. Нэг талд ус амсарт хүрч, эсрэг талд нь амсраас $2 \\cdot {r} = {2*r}$ см доор байна. Асгарсан нь ${2*r}$ см өндөр цилиндрийн хагас: $\\frac{{1}}{{2}}\\pi \\cdot {r}^2 \\cdot {2*r} = {r**3}\\pi$. Үлдсэн нь ${r*r*h}\\pi - {r**3}\\pi = {v}\\pi$ см³.", f"The water surface is level, so it meets the wall at $45^\\circ$. On one side the water reaches the rim, and on the other it is $2 \\cdot {r} = {2*r}$ cm below the rim. Half of a cylinder ${2*r}$ cm high has run out: $\\frac{{1}}{{2}}\\pi \\cdot {r}^2 \\cdot {2*r} = {r**3}\\pi$. What is left is ${r*r*h}\\pi - {r**3}\\pi = {v}\\pi$ cm³."),
             ("Аяганы хоосон хэсэг ямар цилиндрийн хагас вэ?", "The empty part of the glass is half of which cylinder?"), [f"Eq(pi*{r}**2*{h}-pi*{r}**2*2*{r}*tan(pi/4)/2, {v}*pi)"], fig=fig)


@X_.kind("figure", 3, [3, 6, 9])
def _(l):
    v = Q(2 * l ** 3, 27)
    r, h = l * sqrt(2 / 3), l / sqrt(3)
    same(r * r * h / 3, float(v) * sqrt(3)), same(r * sqrt(3), l * sqrt(2))
    pts = dict(zip("PQR", (rim(r, d) for d in (-150, -30, 90))))
    q = F(sr(l, 2), "\\sqrt{3}")
    return P(f"Конусын $SA$, $SB$, $SC$ гурван байгуулагч хос хосоороо перпендикуляр. Байгуулагчийн урт ${l}$ бол конусын эзэлхүүнийг олоорой. {PIROOT[0]}", f"Three generators $SA$, $SB$ and $SC$ of a cone are perpendicular to each other in pairs. Each generator is ${l}$ long. Find the volume of the cone. {PIROOT[1]}",
             s_(v, 3, PIC), [(s_(3 * v, 3, PIC), "no-third"), (n(Q(l ** 3, 6)), "pyramid", ("Энэ нь $SABC$ пирамидын эзэлхүүн.", "That is the volume of the pyramid $SABC$.")), (s_(Q(l ** 3, 12), 2, PIC), "diameter", ("$AB$-г суурийн диаметр гэж авчээ. $AB$ нь суурьт багтсан гурвалжны тал.", "$AB$ was taken for a diameter of the base. It is a side of the triangle inscribed in the base."))],
             (f"$AB = BC = CA = {sr(l, 2)}$. Суурийн тойрог $ABC$ тэгш талт гурвалжныг багтаана: $r = {q} = {sr(Q(l, 3), 6)}$. Өндөр $h = \\sqrt{{{l}^2 - r^2}} = {sr(Q(l, 3), 3)}$. $V = \\frac{{1}}{{3}}\\pi r^2 h = {sr(v, 3, PIC)}$.", f"$AB = BC = CA = {sr(l, 2)}$. The circle of the base goes through the corners of the equilateral triangle $ABC$: $r = {q} = {sr(Q(l, 3), 6)}$. The height is $h = \\sqrt{{{l}^2 - r^2}} = {sr(Q(l, 3), 3)}$. $V = \\frac{{1}}{{3}}\\pi r^2 h = {sr(v, 3, PIC)}$."),
             ("$ABC$ ямар гурвалжин вэ? Суурийн тойрог түүнтэй ямар холбоотой вэ?", "What kind of triangle is $ABC$? How is the circle of the base related to it?"), [f"Eq(simplify(pi*(({l}*sqrt(2))/sqrt(3))**2*sqrt({l}**2-(({l}*sqrt(2))/sqrt(3))**2)/3), {S(v)}*sqrt(3)*pi)"],
             fig=con(r, h, pts, [seg("S", "P"), seg("S", "Q"), seg("S", "R", dashed=True), seg("P", "Q", dashed=True), seg("Q", "R", dashed=True), seg("R", "P", dashed=True)], show={"S": "S", "P": "A", "Q": "B", "R": "C"}, height=190, touch=True))


PARTS = [A, B, C, D, E_, F_, G_, H_, X_]
