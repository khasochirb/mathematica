# -*- coding: utf-8 -*-
"""Grade 6 · Area, volume and surface area.

Skill: find the area of a rectangle, parallelogram, triangle, trapezoid or a
figure made of them, the volume of a box and the area of its surface, and read
lengths from coordinates.
What goes wrong: the slanted side is used as the height, the half is forgotten
for a triangle or trapezoid, a corner is counted twice in an L shape, signs are
dropped when two coordinates are subtracted, three faces are counted instead of
six, volume and surface are swapped, metres and centimetres are mixed.
Can do it: chooses the lengths that matter in a new drawing, works backwards
from an area or volume, and solves a story with the right unit.
"""
from itertools import product
from math import sqrt

from bank_kit import F, P, Part, W, WHY, big, plane, pt, rat, table
from sympy import Rational as Q

UNIT, PREFIX = "geometry-area-volume", "g6-ge"
TITLE = ("Геометр: талбай ба эзэлхүүн", "Geometry: Area and Volume")
BLURB = ("Параллелограмм, гурвалжин, трапец, нийлмэл дүрсийн талбай, координатын хавтгай дээрх олон өнцөгт, хайрцгийн эзэлхүүн, дэлгээс ба гадаргуугийн талбай.",
         "Area of parallelograms, triangles, trapezoids and composite figures, polygons on the coordinate plane, volume of boxes, nets and surface area.")
MASTERY = {
    "skill": ("Зургаас хэрэгтэй уртыг сонгож, талбай, эзэлхүүн, гадаргуугийн талбайг зөв нэгжээр олно.",
              "Pick the lengths that matter from a drawing and find an area, a volume or a surface area in the right unit."),
    "mistakes": [
        ("Параллелограмм, гурвалжны налуу талыг өндөр гэж авах.", "Using the slanted side of a parallelogram or triangle as its height."),
        ("Гурвалжин, трапецын талбайг олохдоо хоёрт хуваахаа мартах.", "Forgetting to halve for a triangle or a trapezoid."),
        ("Нийлмэл дүрсийн нэг хэсгийг хоёр удаа тоолох.", "Counting one part of a composite figure twice."),
        ("Тэнхлэгийн хоёр талд орших цэгийн зайг олохдоо тэмдгийг орхих.", "Dropping the sign when two points lie on different sides of an axis."),
        ("Хайрцгийн зургаан талсын гуравыг нь л тоолох.", "Counting only three of the six faces of a box."),
        ("Метр, сантиметрийг хольж үржүүлэх.", "Multiplying metres by centimetres."),
    ],
    "canDo": ("Танил бус дүрсийг мэддэг хэсгүүдэд хуваах, талбай эсвэл эзэлхүүнээс үл мэдэгдэх уртыг олох, хэд хэдэн алхамтай өгүүлбэртэй бодлогыг бодож чадна.",
              "Split an unfamiliar figure into known parts, find a missing length from an area or a volume, and solve a story with several steps."),
}
WHY.update({
    "slant-for-height": ("Налуу тал нь өндөр биш. Өндөр нь сууринд перпендикуляр.", "The slanted side is not the height. The height is perpendicular to the base."),
    "half-forgotten": ("Хоёрт хуваахаа мартжээ.", "The answer was not halved."),
    "halved-wrongly": ("Энд хоёрт хуваах шаардлагагүй.", "There is no need to halve here."),
    "perimeter-for-area": ("Уртуудыг нэмжээ. Талбайг олохдоо үржүүлнэ.", "The lengths were added. An area comes from multiplying."),
    "part-missed": ("Нэг хэсгийг орхижээ.", "One part was left out."),
    "part-doubled": ("Нэг хэсгийг хоёр удаа тоолжээ.", "One part was counted twice."),
    "wrong-length": ("Өөр уртыг ашигласан байна. Зургийг дахин хараарай.", "A different length was used. Look at the drawing again."),
    "added-not-subtracted": ("Хасах хэсгийг нэмжээ.", "The part to take away was added."),
    "one-step-short": ("Бодолт дуусаагүй байна. Асуултыг дахин уншаарай.", "The solution stops too early. Read the question again."),
    "sign-dropped": ("Сөрөг тэмдгийг орхижээ. Тоон шулуун дээр хоёр цэгийн хоорондох нүдийг тоолоорой.", "The minus sign was dropped. Count the units between the two points."),
    "swapped-coordinates": ("$x$ ба $y$ координатыг сольжээ.", "The $x$ and $y$ coordinates were swapped."),
    "wrong-direction": ("Буруу зүг рүү тоолжээ.", "Counted in the wrong direction."),
    "two-of-three": ("Хоёр хэмжээсийг л үржүүлжээ. Эзэлхүүнд гурван хэмжээс хэрэгтэй.", "Only two of the three measures were multiplied. A volume needs all three."),
    "volume-for-surface": ("Энэ нь эзэлхүүн. Гадаргуу нь талсуудын талбайн нийлбэр.", "That is the volume. The surface is the sum of the areas of the faces."),
    "faces-once": ("Талс бүр эсрэг талдаа ижил хостой. Гуравыг нь л тоолжээ.", "Every face has an equal face opposite. Only three were counted."),
    "unit-mixed": ("Нэгжүүд өөр байна. Эхлээд нэг нэгжид шилжүүлнэ.", "The units differ. Change them to the same unit first."),
    "other-one": ("Энэ нь өөр дүрсийн утга.", "That belongs to a different figure."),
    "wrong-operation": ("Үйлдлээ буруу сонгожээ.", "The wrong operation was used."),
    "arith": ("Тооцоонд алдаа гарсан байна.", "There is a slip in the calculation."),
    "wrong-idea": ("Нөхцөлийг дахин уншаад, зураг зурж шалгаарай.", "Read the condition again and check it with a sketch."),
})


# ------------------------------------------------------------- numbers
def num(v):
    """An exact decimal where there is one, else a fraction."""
    v = Q(str(v))
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return rat(v) if q != 1 else big(v) if v.q == 1 else f"{float(v):.6f}".rstrip("0")


def n(v):
    return f"${num(v)}$"


def ws(*items):
    """Wrong options that are numbers: (value, tag[, why]). Impossible ones (zero or less) are dropped."""
    return [(n(i[0]), *i[1:]) for i in items if Q(str(i[0])) > 0]


def eq(a, v):
    v = Q(str(v))
    return f"Eq({a}, Rational({v.p},{v.q}))"


def both(a, b):
    return (f"${a}$ ба ${b}$", f"${a}$ and ${b}$")


def pick(i, *sts):
    return sts[i]


# ------------------------------------------------------------- figures
def r4(v):
    return round(float(v), 4)


def geo(pts, objs, show=(), height=170, size=9.0, weight=()):
    """pts {id: (x, y)} in the problem's own units, shrunk evenly. weight: ids repeated so that labels move to the other side."""
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    points = [{"id": i, "x": r4(x * k), "y": r4(y * k)} for i, (x, y) in pts.items()]
    points += [{"id": f"w{j}", "x": r4(pts[i][0] * k), "y": r4(pts[i][1] * k)} for j, i in enumerate(weight)]
    return {"mode": "geo", "geo": {"points": points, "hidePoints": [p["id"] for p in points if p["id"] not in show], "height": height, "objects": objs}}


def seg(a, b, label=None, **kw):
    return {"kind": "segment", "from": a, "to": b, **({"label": str(label)} if label is not None else {}), **kw}


def right(at, a, b):
    return {"kind": "angle", "at": at, "from": a, "to": b, "right": True}


def ring(*ids, labels=None, **kw):
    """The sides of a polygon; labels {first id of a side: label}."""
    return [seg(a, b, (labels or {}).get(a), **kw) for a, b in zip(ids, ids[1:] + ids[:1])]


def fig_par(b, h, s, slant=None):
    pts = {"a": (0, 0), "b": (b, 0), "c": (b + s, h), "d": (s, h), "f": (s, 0)}
    return geo(pts, ring("a", "b", "c", "d", labels={"a": num(b), "b": slant}) + [seg("d", "f", num(h), dashed=True), right("f", "d", "b")], weight="ccc")


def fig_tri(b, h, f, left=None, rgt=None):
    pts = {"a": (0, 0), "b": (b, 0), "c": (f, h), "f": (f, 0)}
    return geo(pts, ring("a", "b", "c", labels={"a": num(b), "b": rgt, "c": left}) + [seg("c", "f", num(h), dashed=True), right("f", "c", "b")])


def fig_obt(b, h, e, slant=None):
    """The foot of the height lies e beyond the base."""
    pts = {"a": (0, 0), "b": (b, 0), "c": (b + e, h), "f": (b + e, 0)}
    return geo(pts, ring("a", "b", "c", labels={"a": num(b), "b": slant}) + [seg("b", "f", dashed=True), seg("c", "f", num(h), dashed=True), right("f", "c", "b")], weight="aa")


def fig_L(w, h, a, b, labels):
    """An L: w wide, h high, the upright a wide, the foot b high. labels by side: w b x y a h."""
    pts = {"p": (0, 0), "q": (w, 0), "r": (w, b), "s": (a, b), "t": (a, h), "u": (0, h)}
    side = dict(zip("pqrstu", "wbxyah"))
    objs = ring("p", "q", "r", "s", "t", "u", labels={i: labels.get(side[i]) for i in side})
    return geo(pts, objs + [right(*t) for t in ("puq", "qpr", "tsu", "utp", "rqs", "srt")], weight="ppppppqq")


def paper(paths, x, y, points=()):
    return plane(x=(0, x), y=(0, y), paths=paths, points=list(points), bare=True)


def close(*p):
    return [*p, p[0]]


def solid(w, h, d, labels=("", "", ""), top=True):
    s = d * 0.5 * sqrt(0.5)
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "e": (s, s), "f": (w + s, s), "g": (w + s, h + s), "h": (s, h + s)}
    objs = ring("a", "b", "c", "d", labels={"a": labels[0] or None, "d": labels[1] or None})
    objs += [seg("b", "f", labels[2] or None), seg("f", "g"), seg("c", "g"), seg("g", "h"), seg("d", "h"), seg("a", "e", dashed=True), seg("e", "f", dashed=True), seg("e", "h", dashed=True)]
    return geo(pts, objs)


def cubes(w, h, d):
    """A block built from unit cubes: only the three visible faces are ruled."""
    s = 0.42
    pts, objs = {}, []

    def line(p, q):
        i = len(objs)
        pts[f"a{i}"], pts[f"b{i}"] = p, q
        objs.append(seg(f"a{i}", f"b{i}"))
    for i in range(w + 1):
        line((i, 0), (i, h)), line((i, h), (i + d * s, h + d * s))
    for j in range(h + 1):
        line((0, j), (w, j)), line((w, j), (w + d * s, j + d * s))
    for k in range(1, d + 1):
        line((k * s, h + k * s), (w + k * s, h + k * s)), line((w + k * s, k * s), (w + k * s, h + k * s))
    return geo(pts, objs, size=7)


CM = ("Хэмжээс нь сантиметрээр.", "The measures are in centimetres.")
ME = ("Хэмжээс нь метрээр.", "The measures are in metres.")
CELL = ("Торны нэг нүдний тал $1$ см.", "The side of one grid square is $1$ cm.")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Тэгш өнцөгт ба параллелограмм", "Rectangles and parallelograms"),
         ("Өндөр нь сууринд перпендикуляр байна. Налуу талыг өндөр гэж бүү аваарай.", "The height is perpendicular to the base. Do not take the slanted side for the height."),
         ("Тэгш өнцөгт ба параллелограммын талбай, тал, өндрийг олох.", "Find the area, a side or a height of a rectangle or a parallelogram."),
         ("Тэгш өнцөгтийн талбай нь урт ба өргөний үржвэр, параллелограммынх нь суурь ба өндрийн үржвэр.", "The area of a rectangle is length times width. The area of a parallelogram is base times height."))


@A.kind("figure", 1, [(5, 3, 2), (4, 6, 3), (7, 4, 1)])
def _(b, h, s):
    return P(f"Параллелограммын талбай хэдэн см² вэ? {CELL[0]}", f"What is the area of the parallelogram in cm²? {CELL[1]}", n(b * h),
             ws(((b + s) * h, "part-doubled", ("Хоёр талын илүү гурвалжныг оруулж тоолжээ.", "The extra triangles at the two ends were counted too.")), (Q(b * h, 2), "halved-wrongly"), (2 * (b + h), "perimeter-for-area"), (b * h + b, "arith")),
             (f"Суурь ${b}$ см, өндөр ${h}$ см: ${b} \\cdot {h} = {b*h}$ см².", f"The base is ${b}$ cm and the height is ${h}$ cm: ${b} \\cdot {h} = {b*h}$ cm²."),
             ("Нэг талын гурвалжныг таслаад нөгөө талд нь тавибал ямар дүрс болох вэ?", "Cut the triangle off one end and move it to the other. What shape appears?"),
             [eq(f"{b+s}*{h} - 2*Rational({s}*{h},2)", b * h)], fig=paper([close((1, 1), (1 + b, 1), (1 + b + s, 1 + h), (1 + s, 1 + h))], b + s + 2, h + 2))


@A.kind("direct", 1, [(Q(3, 4), Q(2, 5)), (Q(2, 3), Q(3, 8)), (Q(5, 6), Q(9, 10))])
def _(a, b):
    v = a * b
    return P(f"Тэгш өнцөгт талбайн урт ${rat(max(a, b))}$ км, өргөн ${rat(min(a, b))}$ км. Талбайг нь км²-ээр, хураасан бутархайгаар бичээрэй.", f"A rectangular field is ${rat(max(a, b))}$ km long and ${rat(min(a, b))}$ km wide. Write its area in km² as a fraction in simplest form.", f"${rat(v)}$",
             [(f"${rat(a + b)}$", "perimeter-for-area"), (f"${rat(2 * (a + b))}$", "perimeter-for-area", ("Энэ нь периметр.", "That is the perimeter.")), (f"${rat(Q(a.p * b.p, a.q + b.q))}$", "wrong-operation", ("Хуваариудыг нэмэхгүй, үржүүлнэ.", "Multiply the denominators, do not add them.")), (f"${rat(v / 2)}$", "halved-wrongly")],
             (f"${rat(a)} \\cdot {rat(b)} = {F(a.p * b.p, a.q * b.q)} = {rat(v)}$ км².", f"${rat(a)} \\cdot {rat(b)} = {F(a.p * b.p, a.q * b.q)} = {rat(v)}$ km²."),
             ("Талууд нь бутархай байсан ч урт ба өргөнийг үржүүлнэ.", "Multiply length by width even when they are fractions."), [f"Eq(Rational({a.p},{a.q})*Rational({b.p},{b.q}), Rational({v.p},{v.q}))"])


@A.kind("figure", 2, [(9, 4, 5), (14, 8, 10), (15, 12, 13)])
def _(b, h, s):
    k = round(sqrt(s * s - h * h))
    return P(f"Параллелограммын талбай хэдэн см² вэ? {CM[0]}", f"What is the area of the parallelogram in cm²? {CM[1]}", n(b * h),
             ws((b * s, "slant-for-height"), (2 * (b + s), "perimeter-for-area", ("Энэ нь периметр.", "That is the perimeter.")), (Q(b * h, 2), "halved-wrongly"), (h * s, "wrong-length")),
             (f"Суурийг өндрөөр үржүүлнэ: ${b} \\cdot {h} = {b*h}$ см². Налуу тал ${s}$ см хэрэггүй.", f"Multiply the base by the height: ${b} \\cdot {h} = {b*h}$ cm². The slanted side, ${s}$ cm, is not needed."),
             ("Аль хэрчим сууринд перпендикуляр байна вэ?", "Which segment is perpendicular to the base?"), [eq(f"{b}*{h}", b * h), f"Eq({k}**2 + {h}**2, {s}**2)"], fig=fig_par(b, h, k, s))


@A.kind("reverse", 2, [(63, 7, 0), (48, 12, 1), (90, 6, 2)])
def _(A_, a, i):
    b = A_ // a
    st = pick(i, (f"Тэгш өнцөгт хашааны талбай ${A_}$ м², нэг тал нь ${a}$ м. Хашааг тойруулан татсан төмөр тор хэдэн метр урт вэ?", f"A rectangular yard has an area of ${A_}$ m² and one side is ${a}$ m. How many metres of fence go all the way round it?"),
              (f"Тэгш өнцөгт хивсний талбай ${A_}$ м², урт нь ${a}$ м. Хивсний захыг тойруулж эмжихэд хэдэн метр эмжээр хэрэгтэй вэ?", f"A rectangular carpet has an area of ${A_}$ m² and is ${a}$ m long. How many metres of trim go all the way round it?"),
              (f"Тэгш өнцөгт спорт заал ${A_}$ м² талбайтай, ${a}$ м өргөн. Бат заалын ханыг дагаж нэг бүтэн тойров. Тэр хэдэн метр алхсан бэ?", f"A rectangular sports hall has an area of ${A_}$ m² and is ${a}$ m wide. Bat walked once round it along the walls. How many metres did he walk?"))
    return P(*st, n(2 * (a + b)), ws((b, "one-step-short", ("Энэ нь нөгөө тал. Одоо тойрсон уртыг олно.", "That is the other side. Now find the distance round.")), (a + b, "one-step-short", ("Дөрвөн талын хоёрыг нь л нэмжээ.", "Only two of the four sides were added.")), (A_ + a, "wrong-operation"), (4 * a, "wrong-idea", ("Энэ талбай квадрат биш.", "This is not a square."))),
             (f"Нөгөө тал: ${A_} \\div {a} = {b}$ м. Периметр: $2 \\cdot ({a} + {b}) = {2*(a+b)}$ м.", f"The other side is ${A_} \\div {a} = {b}$ m. The perimeter is $2 \\cdot ({a} + {b}) = {2*(a+b)}$ m."),
             ("Эхлээд нөгөө талыг олоорой.", "Find the other side first."), [f"Eq({a}*{b}, {A_})", eq(f"2*({a} + Rational({A_},{a}))", 2 * (a + b))])


@A.kind("compare", 2, [(12, 9, 15, 8), (20, 14, 18, 15), (16, 11, 14, 13)])
def _(a, b, c, d):
    x, y = a * b, c * d
    v = abs(x - y)
    return P(f"Доржийн тэгш өнцөгт талбай ${a}$ м урт, ${b}$ м өргөн. Сүрэнгийн параллелограмм хэлбэртэй талбайн суурь ${c}$ м, өндөр ${d}$ м. Хоёр талбайн зөрүү хэдэн м² вэ?", f"Dorj has a rectangular plot ${a}$ m long and ${b}$ m wide. Suren's plot is a parallelogram with base ${c}$ m and height ${d}$ m. By how many m² do the two areas differ?", n(v),
             ws((abs(2 * (a + b) - 2 * (c + d)), "perimeter-for-area"), (abs(x - Q(y, 2)), "halved-wrongly"), (x + y, "added-not-subtracted", ("Зөрүүг олохдоо хасна.", "A difference comes from subtracting.")), (v + 2, "arith"), (v * 2, "arith")),
             (f"${a} \\cdot {b} = {x}$, ${c} \\cdot {d} = {y}$. ${max(x, y)} - {min(x, y)} = {v}$ м².", f"${a} \\cdot {b} = {x}$ and ${c} \\cdot {d} = {y}$. ${max(x, y)} - {min(x, y)} = {v}$ m²."),
             ("Талбай тус бүрийг эхлээд олоорой.", "Find each area first."), [eq(f"Abs({a}*{b} - {c}*{d})", v)])


@A.kind("multi-step", 3, [(8, 5, 3), (12, 10, 8), (20, 13, 12)])
def _(b, s, h):
    k = round(sqrt(s * s - h * h))
    v = b * (s - h)
    pts = {"a": (0, 0), "b": (b, 0), "c": (b + k, h), "d": (k, h), "p": (0, s), "q": (b, s), "f": (k, 0)}
    fig = geo(pts, ring("a", "b", "c", "d", labels={"a": b, "b": s}) + [seg("a", "p", s, dashed=True), seg("p", "q", dashed=True), seg("q", "b", dashed=True), seg("d", "f", h, color="accent"), right("f", "d", "b")])
    return P(f"${b}$ см ба ${s}$ см талтай тэгш өнцөгт модон хүрээг хажуу тийш түлхэж, өндөр нь ${h}$ см параллелограмм болгов. Хүрээн доторх талбай хэдэн см²-ээр багассан бэ?", f"A rectangular wooden frame with sides ${b}$ cm and ${s}$ cm is pushed sideways into a parallelogram of height ${h}$ cm. By how many cm² does the area inside get smaller?", n(v),
             ws((b * h, "one-step-short", ("Энэ нь шинэ талбай. Хэр багассаныг асуусан.", "That is the new area. The question asks how much smaller it is.")), (b * s, "one-step-short", ("Энэ нь анхны талбай.", "That is the first area.")), (s - h, "one-step-short", ("Энэ нь өндрийн зөрүү.", "That is the difference of the heights.")), (Q(v, 2), "halved-wrongly")),
             (f"Анх ${b} \\cdot {s} = {b*s}$, одоо ${b} \\cdot {h} = {b*h}$. ${b*s} - {b*h} = {v}$ см².", f"At first ${b} \\cdot {s} = {b*s}$, now ${b} \\cdot {h} = {b*h}$. ${b*s} - {b*h} = {v}$ cm²."),
             ("Талуудын урт хэвээр, харин өндөр багассан.", "The sides keep their lengths, but the height gets smaller."), [eq(f"{b}*{s} - {b}*{h}", v)], fig=fig)


@A.kind("figure", 3, [(12, 6, 8, 9), (15, 8, 10, 12), (20, 12, 15, 16)])
def _(a, h, b, k):
    sh = sqrt(b * b - h * h)
    t = a * sh / b  # distance from A of the foot on AD
    pts = {"a": (0, 0), "b": (a, 0), "c": (a + sh, h), "d": (sh, h), "f": (sh, 0), "g": (sh * t / b, h * t / b)}
    objs = ring("a", "b", "c", "d", labels={"a": a, "b": b}) + [seg("d", "f", h, dashed=True), right("f", "d", "b"), seg("b", "g", "x", dashed=True, color="accent"), right("g", "b", "a")]
    return P(f"Параллелограммын хоёр сууринд буусан хоёр өндрийг зуржээ. $x$ хэдэн сантиметр вэ? {CM[0]}", f"Two heights of the parallelogram are drawn, one to each base. How many centimetres is $x$? {CM[1]}", n(k),
             ws((h, "wrong-idea", ("Хоёр суурь өөр урттай тул өндрүүд нь ч өөр.", "The two bases have different lengths, so the heights differ too.")), (a * h, "one-step-short", ("Энэ нь талбай.", "That is the area.")), (Q(b * h, a), "wrong-length", ("Өндөр бүрийг өөрийнх нь суурьтай хослуулна.", "Pair each height with its own base.")), (h + a - b, "wrong-operation"), (k + 1, "arith")),
             (f"Талбай ${a} \\cdot {h} = {a*h}$ см². ${b} \\cdot x = {a*h}$ тул $x = {a*h} \\div {b} = {k}$ см.", f"The area is ${a} \\cdot {h} = {a*h}$ cm². ${b} \\cdot x = {a*h}$, so $x = {a*h} \\div {b} = {k}$ cm."),
             ("Аль ч суурийг авсан талбай нь адилхан.", "The area is the same whichever base you use."), [f"Eq({a}*{h}, {b}*{k})"], fig=geo(pts, objs, height=190))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гурвалжин", "Triangles"),
         ("Гурвалжны талбай нь ижил суурь, өндөртэй параллелограммын талбайн хагас.", "A triangle is half of a parallelogram with the same base and height."),
         ("Гурвалжны талбай, суурь, өндрийг олох.", "Find the area, the base or the height of a triangle."),
         ("Нэг талыг суурь болгож сонгоод, яг тэр тал дээр буусан өндрөөр үржүүлж, хоёрт хуваана.", "Choose a side as the base, multiply by the height drawn to that same side and halve."))


@B.kind("figure", 1, [(6, 4, 2), (4, 5, 3), (7, 4, 6)])
def _(b, h, f):
    v = Q(b * h, 2)
    return P(f"Гурвалжны талбай хэдэн см² вэ? {CELL[0]}", f"What is the area of the triangle in cm²? {CELL[1]}", n(v),
             ws((b * h, "half-forgotten"), (b + h, "perimeter-for-area"), (v + 1, "arith"), (v - 2, "arith")),
             (f"Суурь ${b}$ см, өндөр ${h}$ см: ${b} \\cdot {h} \\div 2 = {num(v)}$ см².", f"The base is ${b}$ cm and the height is ${h}$ cm: ${b} \\cdot {h} \\div 2 = {num(v)}$ cm²."),
             ("Суурь ба өндрийг нүдээр тоолоорой.", "Count the squares along the base and up to the top."), [eq(f"Rational({f}*{h},2) + Rational(({b}-{f})*{h},2)", v)],
             fig=paper([close((1, 1), (1 + b, 1), (1 + f, 1 + h))], b + 2, h + 2))


@B.kind("figure", 2, [(6, 4, 3, 5), (5, 8, 6, 10), (9, 12, 5, 13)])
def _(b, h, e, s):
    v = Q(b * h, 2)
    return P(f"Гурвалжны өндөр гурвалжны гадна буусан байна. Талбай нь хэдэн см² вэ? {CM[0]}", f"The height of this triangle falls outside it. What is its area in cm²? {CM[1]}", n(v),
             ws((b * h, "half-forgotten"), (Q(b * s, 2), "slant-for-height"), (Q((b + e) * h, 2), "part-doubled", ("Тасархай шугамтай гурвалжныг оруулж тоолжээ.", "The dashed triangle was counted too.")), (b + h + s, "perimeter-for-area")),
             (f"Суурь ${b}$ см, өндөр ${h}$ см: ${b} \\cdot {h} \\div 2 = {num(v)}$ см².", f"The base is ${b}$ cm and the height is ${h}$ cm: ${b} \\cdot {h} \\div 2 = {num(v)}$ cm²."),
             ("Өндөр гадна буусан ч томьёо өөрчлөгдөхгүй.", "The formula stays the same when the height falls outside."), [eq(f"Rational({b+e}*{h},2) - Rational({e}*{h},2)", v)], fig=fig_obt(b, h, e, s))


@B.kind("reverse", 2, [(12, 4, 0), (30, 12, 1), (54, 9, 2)])
def _(A_, b, i):
    v = Q(2 * A_, b)
    st = pick(i, (f"Завины гурвалжин далбаа ${A_}$ м² даавуугаар хийгджээ. Далбааны суурь ${b}$ м бол өндөр нь хэдэн метр вэ?", f"The triangular sail of a boat is made of ${A_}$ m² of cloth. Its base is ${b}$ m. How many metres high is it?"),
              (f"Гурвалжин цэцгийн мандлын талбай ${A_}$ м², өндөр нь ${b}$ м. Суурь нь хэдэн метр вэ?", f"A triangular flower bed has an area of ${A_}$ m² and a height of ${b}$ m. How many metres long is its base?"),
              (f"Гурвалжин туг ${A_}$ дм² талбайтай, суурь нь ${b}$ дм. Өндөр нь хэдэн дециметр вэ?", f"A triangular flag has an area of ${A_}$ dm² and a base of ${b}$ dm. How many decimetres high is it?"))
    return P(*st, n(v), ws((Q(A_, b), "half-forgotten", ("Эхлээд талбайг хоёр дахин ихэсгэнэ.", "Double the area first.")), (2 * A_, "one-step-short", ("Энэ нь параллелограммын талбай. Одоо хуваана.", "That is the area of the parallelogram. Now divide.")), (Q(A_ * b, 2), "wrong-operation"), (A_ - b, "wrong-operation"), (v + 2, "arith")),
             (f"Хоёр ийм гурвалжин нийлээд ${2*A_}$ талбайтай параллелограмм болно. ${2*A_} \\div {b} = {num(v)}$.", f"Two such triangles make a parallelogram of area ${2*A_}$. ${2*A_} \\div {b} = {num(v)}$."),
             ("Хоёр ижил гурвалжнаар параллелограмм хийвэл талбай нь хэд болох вэ?", "Two equal triangles make a parallelogram. What is its area?"), [eq(f"Rational({b}*{v},2)", A_)])


@B.kind("multi-step", 2, [(21, 7), (18, 9), (40, 16)])
def _(T, b):
    v = Q(2 * T, b)
    return P(f"Параллелограммыг диагоналиар нь хоёр гурвалжинд хуваав. Нэг гурвалжны талбай ${T}$ см², параллелограммын суурь ${b}$ см. Параллелограммын өндөр хэдэн сантиметр вэ?", f"A diagonal cuts a parallelogram into two triangles. One triangle has an area of ${T}$ cm² and the base of the parallelogram is ${b}$ cm. How many centimetres is its height?", n(v),
             ws((Q(T, b), "half-forgotten", ("Параллелограмм хоёр гурвалжнаас бүтнэ.", "The parallelogram is made of two triangles.")), (2 * T, "one-step-short", ("Энэ нь параллелограммын талбай.", "That is the area of the parallelogram.")), (2 * v, "arith"), (2 * T - b, "wrong-operation")),
             (f"Параллелограммын талбай $2 \\cdot {T} = {2*T}$ см². Өндөр: ${2*T} \\div {b} = {num(v)}$ см.", f"The parallelogram has area $2 \\cdot {T} = {2*T}$ cm². Its height is ${2*T} \\div {b} = {num(v)}$ cm."),
             ("Диагоналийн хоёр талын гурвалжин тэнцүү.", "The two triangles are equal."), [eq(f"{b}*{v}", 2 * T)])


@B.kind("compare", 2, [((4, 3, 1), (3, 4, 0), (5, 2, 2)), ((4, 3, 3), (2, 5, 1), (3, 4, 1)), ((5, 2, 1), (2, 4, 2), (4, 2, 0))])
def _(*t):
    ar = [Q(b * h, 2) for b, h, f in t]
    k = next(i for i in range(3) if ar.count(ar[i]) == 1)
    x, paths, pts = 1, [], []
    for (b, h, f), L in zip(t, "KLM"):
        paths.append(close((x, 1), (x + b, 1), (x + f, 1 + h)))
        pts.append((x + f, 1 + h, L))
        x += b + 1
    s = ", ".join(f"${L}$: ${num(v)}$" for L, v in zip("KLM", ar))
    rest = [L for i, L in enumerate("KLM") if i != k]
    return P("Оройг нь $K$, $L$, $M$ үсгээр тэмдэглэсэн гурван гурвалжны хоёр нь ижил талбайтай. Өөр талбайтай гурвалжны үсгийг бичээрэй.", "Three triangles have their tops marked $K$, $L$ and $M$. Two of them have equal areas. Write the letter of the one with a different area.", f"${'KLM'[k]}$",
             [(f"${rest[0]}$", "other-one", ("Суурийг өндрөөр нь үржүүлж шалгаарай.", "Check it: multiply the base by the height.")), (f"${rest[1]}$", "other-one", ("Суурийг өндрөөр нь үржүүлж шалгаарай.", "Check it: multiply the base by the height.")), (("бүгд тэнцүү", "all are equal"), "arith")],
             (f"Талбайнууд нь {s} нүд.", f"The areas in grid squares are {s}."), ("Гурвалжин бүрийн суурь, өндрийг тоолоорой.", "Count the base and the height of each triangle."),
             [f"Eq(Rational({t[i][0]}*{t[i][1]},2), Rational({t[j][0]}*{t[j][1]},2))" for i, j in [[z for z in range(3) if z != k]]] + [f"Ne({t[k][0]}*{t[k][1]}, {t[k-1][0]}*{t[k-1][1]})"], fig=paper(paths, x, max(h for b, h, f in t) + 2, pts))


@B.kind("find-the-mistake", 2, [(14, 12, 5, 13, 15), (6, 4, 3, 5, 5), (21, 8, 6, 10, 17)])
def _(b, h, f, l, r):
    v, w = Q(b * h, 2), Q(b * l, 2)
    return P(f"Наран энэ гурвалжны талбайг ${b} \\cdot {l} \\div 2 = {num(w)}$ гэж олжээ. Алдааг засаж, зөв талбайг см²-ээр бичээрэй. {CM[0]}", f"Naran found the area of this triangle as ${b} \\cdot {l} \\div 2 = {num(w)}$. Correct the mistake and write the right area in cm². {CM[1]}", n(v),
             ws((Q(b * r, 2) if r != l else Q(l * r, 2), "slant-for-height"), (b * h, "half-forgotten"), (Q(h * l, 2), "wrong-length"), (b + l + r, "perimeter-for-area")),
             (f"${l}$ см нь хажуу тал, өндөр биш. Өндөр ${h}$ см: ${b} \\cdot {h} \\div 2 = {num(v)}$ см².", f"${l}$ cm is a side, not the height. The height is ${h}$ cm: ${b} \\cdot {h} \\div 2 = {num(v)}$ cm²."),
             (f"${b}$ см суурьтай аль хэрчим перпендикуляр байна вэ?", f"Which segment is perpendicular to the ${b}$ cm base?"), [eq(f"Rational({f}*{h},2) + Rational({b-f}*{h},2)", v), f"Eq({f}**2 + {h}**2, {l}**2)", f"Eq({b-f}**2 + {h}**2, {r}**2)"], fig=fig_tri(b, h, f, l, r))


@B.kind("multi-step", 3, [(6, 8, 10), (15, 20, 25), (9, 12, 15)])
def _(a, b, c):
    v = Q(a * b, c)
    x = Q(a * a, c)
    pts = {"a": (0, 0), "b": (c, 0), "c": (x, v), "f": (x, 0)}
    fig = geo(pts, ring("a", "b", "c", labels={"a": c, "b": b, "c": a}) + [seg("c", "f", "x", dashed=True), right("f", "c", "b"), right("c", "a", "b")])
    return P(f"Тэгш өнцөгт гурвалжны $x$ өндрийг олоорой. {CM[0]}", f"Find the height $x$ of the right triangle. {CM[1]}", n(v),
             ws((Q(a * b, 2 * c), "half-forgotten", ("Талбайгаас өндрийг олохдоо эхлээд хоёроор үржүүлнэ.", "To get a height from an area, double the area first.")), (Q(a * b, 2), "one-step-short", ("Энэ нь талбай.", "That is the area.")), (Q(a + b, 2), "wrong-operation"), (a, "wrong-length", ("Энэ нь тал, $x$ биш.", "That is a side, not $x$."))),
             (f"Талбай ${a} \\cdot {b} \\div 2 = {num(Q(a*b, 2))}$ см². Мөн ${c} \\cdot x \\div 2 = {num(Q(a*b, 2))}$ тул $x = {a*b} \\div {c} = {num(v)}$ см.", f"The area is ${a} \\cdot {b} \\div 2 = {num(Q(a*b, 2))}$ cm². Also ${c} \\cdot x \\div 2 = {num(Q(a*b, 2))}$, so $x = {a*b} \\div {c} = {num(v)}$ cm."),
             ("Тэгш өнцгийн хоёр талын нэг нь суурь, нөгөө нь өндөр болно. Талбайг хоёр аргаар бичээрэй.", "The two sides at the right angle are a base and a height. Write the area in two ways."), [f"Eq({a}**2 + {b}**2, {c}**2)", eq(f"Rational({a}*{b},{c})", v)], fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: зөвхөн нэг алхам", "Drill: one step only"),
         ("Бодлогыг бүтнээр нь бодохгүй. Зөвхөн асуусан алхмыг хийнэ.", "Do not solve the whole problem. Do only the step that is asked for."),
         ("Хэрэгтэй урт, нэгж, тоолох хэсгийг зөв таних.", "Recognise the lengths, the unit and the parts that are needed."),
         ("Зургийг уншаад юу мэдэгдэж, юу дутуу байгааг эхлээд хэлнэ.", "Read the drawing and first say what is known and what is missing."))


@C.kind("stripped-drill", 1, [("par", 11, 8, 6, 10), ("tri", 28, 15, 8, 17), ("obt", 4, 12, 5, 13)])
def _(m, b, h, k, s):
    name = {"par": ("параллелограммын", "parallelogram"), "tri": ("гурвалжны", "triangle"), "obt": ("гурвалжны", "triangle")}[m]
    fig = fig_par(b, h, k, s) if m == "par" else fig_tri(b, h, k, s, 25) if m == "tri" else fig_obt(b, h, k, s)
    third = 25 if m == "tri" else None
    return P(f"Энэ {name[0]} талбайг олоход хэрэгтэй хоёр уртыг бичээрэй. Талбайг бодох шаардлагагүй.", f"Write the two lengths needed for the area of this {name[1]}. Do not work out the area.", both(b, h),
             [(both(b, s), "slant-for-height"), (both(h, s), "wrong-length"), (both(b, third), "slant-for-height") if third else (both(b, h + s), "slant-for-height", (f"Зурагт ${h+s}$ гэсэн урт байхгүй. Налуу тал ба өндрийг нэмэх шаардлагагүй.", f"There is no length ${h+s}$ in the drawing. Do not add the slanted side and the height."))],
             (f"Суурь ${b}$, түүнд перпендикуляр өндөр ${h}$.", f"The base is ${b}$ and the height perpendicular to it is ${h}$."), ("Тэгш өнцгийн тэмдгийг хайгаарай.", "Look for the right angle mark."),
             [f"Eq({k}**2 + {h}**2, {s}**2)", f"{h} < {s}"], fig=fig)


@C.kind("stripped-drill", 1, [(11, 8, 4, 3, "x"), (13, 10, 6, 4, "y"), (15, 9, 6, 3, "x")])
def _(w, h, a, b, m):
    v = w - a if m == "x" else h - b
    lab = {"w": w, "b": b, "a": a, "h": h, m: "x"}
    big_, small = (w, a) if m == "x" else (h, b)
    o = (h, b) if m == "x" else (w, a)
    return P("$x$ талын уртыг олоорой. Талбайг бодох шаардлагагүй.", "Find the length of the side $x$. Do not work out the area.", n(v),
             ws((o[0] - o[1], "wrong-length", ("$x$-тэй параллель талуудыг ашиглана.", "Use the sides that are parallel to $x$.")), (big_ + small, "added-not-subtracted", ("Урт талаас богиныг нь хасна.", "Take the short side from the long one.")), (big_, "wrong-length"), (big_ - o[1], "wrong-length", ("$x$-тэй параллель талуудыг ашиглана.", "Use the sides that are parallel to $x$."))),
             (f"$x$-тэй параллель талууд ${big_}$ ба ${small}$: $x = {big_} - {small} = {v}$.", f"The sides parallel to $x$ are ${big_}$ and ${small}$: $x = {big_} - {small} = {v}$."),
             ("$x$-тэй параллель хоёр талыг олоорой.", "Find the two sides parallel to $x$."), [eq(f"{big_} - {small}", v)], fig=fig_L(w, h, a, b, lab))


@C.kind("stripped-drill", 1, [(9, 5, 3, 5), (4, 10, 8, 10), (11, 6, 12, 13)])
def _(p, q, h, s):
    pts = {"a": (0, 0), "b": (h, 0), "c": (h, q), "d": (0, p)}
    fig = geo(pts, ring("a", "b", "c", "d", labels={"a": h, "b": q, "c": s, "d": p}) + [right("a", "b", "d"), right("b", "a", "c")])
    return P("Трапецын хоёр параллель талын нийлбэрийг бичээрэй. Талбайг бодох шаардлагагүй.", "Write the sum of the two parallel sides of the trapezoid. Do not work out the area.", n(p + q),
             ws((h + s, "wrong-length", ("Эдгээр тал параллель биш.", "Those sides are not parallel.")), (p + h, "wrong-length", ("Эдгээр тал параллель биш.", "Those sides are not parallel.")), (p + q + h + s, "perimeter-for-area", ("Дөрвөн талыг бүгдийг нэмжээ.", "All four sides were added.")), (q + s, "wrong-length", ("Эдгээр тал параллель биш.", "Those sides are not parallel."))),
             (f"${p}$ ба ${q}$ талууд нэг хэрчимд перпендикуляр тул параллель. ${p} + {q} = {p+q}$.", f"The sides ${p}$ and ${q}$ are both perpendicular to the same side, so they are parallel. ${p} + {q} = {p+q}$."),
             ("Параллель талууд заавал хэвтээ байх албагүй.", "Parallel sides need not be horizontal."), [eq(f"{p} + {q}", p + q), f"Eq({h}**2 + ({p}-{q})**2, {s}**2)"], fig=fig)


@C.kind("recall", 1, [(0,), (1,), (2,)])
def _(i):
    st = pick(i, ("Цэцгийн мандлыг тойруулж төмөр тор нэг эгнээ татна. Хэр урт тор хэрэгтэйг м, м², м³ нэгжийн алинаар нь илэрхийлэх вэ?", "Wire fence is put once round a flower bed. Is the length of fence needed given in m, m² or m³?"),
              ("Өрөөний шалыг бүхэлд нь хивсээр бүрнэ. Хивсний хэмжээг м, м², м³ нэгжийн алинаар нь илэрхийлэх вэ?", "A carpet covers the whole floor of a room. Is its size given in m, m² or m³?"),
              ("Нүхийг шороогоор дүүргэнэ. Шорооны хэмжээг м, м², м³ нэгжийн алинаар нь илэрхийлэх вэ?", "A hole is filled with soil. Is the amount of soil given in m, m² or m³?"))
    u = [("м", "m"), ("м²", "m²"), ("м³", "m³")]
    y = [("Энэ нь уртын нэгж.", "That is a unit of length."), ("Энэ нь талбайн нэгж.", "That is a unit of area."), ("Энэ нь эзэлхүүний нэгж.", "That is a unit of volume.")]
    why = pick(i, ("Торны урт нь шугамын дагуух хэмжээ. Урт м-ээр гарна.", "A fence is a length along a line, so it is in m."), ("Хивс гадаргууг бүрнэ. Энэ бол талбай, м²-ээр гарна.", "A carpet covers a surface. That is an area, so it is in m²."), ("Шороо нүхний дотор талын зайг дүүргэнэ. Энэ бол эзэлхүүн, м³-ээр гарна.", "Soil fills the space inside the hole. That is a volume, so it is in m³."))
    return P(*st, u[i], [(u[j], "wrong-idea", y[j]) for j in range(3) if j != i] + [(("м⁴", "m⁴"), "wrong-idea", ("Ийм нэгж хэрэглэдэггүй.", "There is no such unit here."))], why, ("Урт уу, бүрэх гадаргуу юу, дүүргэх зай юу?", "Is it a length, a surface to cover or a space to fill?"), None)


@C.kind("stripped-drill", 1, [(5, 4, 6), (8, 5, 3), (7, 6, 2)])
def _(w, h, d):
    return P("Хайрцгийн ёроолд $1$ см ирмэгтэй шоог нэг үе өрж бүрэн дүүргэнэ. Нэг үед хэдэн шоо орох вэ? Хэмжээс нь сантиметрээр.", "Cubes with an edge of $1$ cm are laid in one full layer on the bottom of the box. How many cubes are in the layer? The measures are in centimetres.", n(w * d),
             ws((w * h, "wrong-length", ("Энэ нь урд талсын талбай.", "That is the area of the front face.")), (h * d, "wrong-length", ("Энэ нь хажуу талсын талбай.", "That is the area of a side face.")), (w * h * d, "one-step-short", ("Энэ нь бүх үеийн шоо. Нэг үеийг асуусан.", "Those are the cubes of all the layers. Only one layer is asked for.")), (2 * (w + d), "perimeter-for-area")),
             (f"Ёроол нь ${w}$ см ба ${d}$ см талтай: ${w} \\cdot {d} = {w*d}$ шоо.", f"The bottom is ${w}$ cm by ${d}$ cm: ${w} \\cdot {d} = {w*d}$ cubes."), ("Ёроолын хоёр талыг олоорой.", "Find the two sides of the bottom."),
             [eq(f"Rational({w*h*d},{h})", w * d)], fig=solid(w, h, d, (w, h, d)))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Трапец ба нийлмэл дүрс", "Trapezoids and composite figures"),
         ("Дүрсийг мэддэг хэсгүүдэд хувааж нэмнэ, эсвэл том дүрсээс илүүг нь хасна.", "Split the figure into parts you know and add, or take the extra away from a bigger shape."),
         ("Трапец болон хэд хэдэн хэсгээс бүтсэн дүрсийн талбайг олох.", "Find the area of a trapezoid and of figures made of several parts."),
         ("Трапецын талбай нь параллель талуудын нийлбэрийн хагасыг өндрөөр үржүүлсэнтэй тэнцүү.", "The area of a trapezoid is half the sum of the parallel sides, times the height."))


@D.kind("figure", 1, [(12, 6, 4, 5), (16, 6, 12, 13), (20, 8, 8, 10)])
def _(a, b, h, s):
    v = Q((a + b) * h, 2)
    k = Q(a - b, 2)
    pts = {"a": (0, 0), "b": (a, 0), "c": (a - k, h), "d": (k, h), "f": (k, 0)}
    fig = geo(pts, ring("a", "b", "c", "d", labels={"a": a, "b": s, "c": b}) + [seg("d", "f", h, dashed=True), right("f", "d", "b")], weight="bc")
    return P(f"Трапецын талбай хэдэн см² вэ? {CM[0]}", f"What is the area of the trapezoid in cm²? {CM[1]}", n(v),
             ws(((a + b) * h, "half-forgotten"), (a * h, "part-doubled", ("Энэ нь трапецыг багтаасан тэгш өнцөгтийн талбай.", "That is the area of the rectangle around the trapezoid.")), (Q((a + b) * s, 2), "slant-for-height"), (b * h, "part-missed", ("Энэ нь зөвхөн дунд хэсгийн талбай.", "That is only the middle part."))),
             (f"$({a} + {b}) \\div 2 = {(a+b)//2}$, ${(a+b)//2} \\cdot {h} = {num(v)}$ см².", f"$({a} + {b}) \\div 2 = {(a+b)//2}$ and ${(a+b)//2} \\cdot {h} = {num(v)}$ cm²."),
             ("Параллель хоёр тал ба тэдгээрийн хоорондох өндрийг олоорой.", "Find the two parallel sides and the height between them."), [eq(f"{b}*{h} + 2*Rational({k.p}*{h},{2*k.q})", v)], fig=fig)


@D.kind("figure", 2, [(10, 7, 4, 3), (12, 8, 6, 5), (9, 6, 3, 4)])
def _(w, h, a, d):
    v = w * h - a * d
    l = Q(w - a, 2)
    pts = {"p": (0, 0), "q": (w, 0), "r": (w, h), "s": (l + a, h), "t": (l + a, h - d), "u": (l, h - d), "v": (l, h), "x": (0, h)}
    fig = geo(pts, ring("p", "q", "r", "s", "t", "u", "v", "x", labels={"p": w, "x": h, "t": a, "s": d}) + [right(*t) for t in ("pqx", "qpr", "tsu", "utv")], weight="ppppqqqq")
    return P(f"Дээд талдаа тэгш өнцөгт ховилтой хавтангийн талбай хэдэн см² вэ? {CM[0]}", f"A board has a rectangular notch at the top. What is its area in cm²? {CM[1]}", n(v),
             ws((w * h, "one-step-short", ("Ховилын талбайг хасаагүй байна.", "The notch was not taken away.")), (w * h + a * d, "added-not-subtracted"), (w * (h - d), "part-missed", ("Ховилын хоёр талын багана дутуу.", "The two arms beside the notch are missing.")), (2 * (w + h) + 2 * d, "perimeter-for-area")),
             (f"Бүтэн тэгш өнцөгт ${w} \\cdot {h} = {w*h}$, ховил ${a} \\cdot {d} = {a*d}$. ${w*h} - {a*d} = {v}$ см².", f"The whole rectangle is ${w} \\cdot {h} = {w*h}$ and the notch is ${a} \\cdot {d} = {a*d}$. ${w*h} - {a*d} = {v}$ cm²."),
             ("Ховилыг дүүргэвэл ямар дүрс болох вэ?", "What shape do you get if the notch is filled in?"), [eq(f"{w}*{h-d} + ({w}-{a})*{d}", v)], fig=fig)


@D.kind("figure", 2, [(10, 8, 6, 4), (12, 7, 8, 3), (9, 6, 4, 3)])
def _(w, h, b, t):
    v = w * h - Q(b * t, 2)
    x, y = Q(w - b, 2), Q(h - t, 2)
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "p": (x, y), "q": (x + b, y), "r": (x + Q(b, 2), y + t), "m": (x + Q(b, 2), y)}
    objs = [{"kind": "polygon", "points": list("abcd"), "fill": True}, {"kind": "polygon", "points": list("pqr"), "fill": "paper"}, seg("a", "b", w), seg("d", "a", h), seg("p", "q", b), seg("r", "m", t, dashed=True), right("m", "r", "q")]
    return P(f"Тэгш өнцөгт цаасан дотроос гурвалжин хайчилж авчээ. Будсан хэсгийн талбай хэдэн см² вэ? {CM[0]}", f"A triangle is cut out of a rectangular sheet of paper. What is the area of the shaded part in cm²? {CM[1]}", n(v),
             ws((w * h - b * t, "half-forgotten", ("Гурвалжны талбайг хоёрт хуваагаагүй байна.", "The area of the triangle was not halved.")), (w * h + Q(b * t, 2), "added-not-subtracted"), (Q(b * t, 2), "one-step-short", ("Энэ нь хайчилсан гурвалжны талбай.", "That is the area of the triangle.")), (w * h, "one-step-short", ("Хайчилсан хэсгийг хасаагүй байна.", "The hole was not taken away."))),
             (f"${w} \\cdot {h} = {w*h}$, ${b} \\cdot {t} \\div 2 = {num(Q(b*t, 2))}$. ${w*h} - {num(Q(b*t, 2))} = {num(v)}$ см².", f"${w} \\cdot {h} = {w*h}$ and ${b} \\cdot {t} \\div 2 = {num(Q(b*t, 2))}$. ${w*h} - {num(Q(b*t, 2))} = {num(v)}$ cm²."),
             ("Цаасны бүтэн талбайгаас нүхний талбайг хасаарай.", "Take the area of the hole from the whole sheet."), [eq(f"{w}*{h} - Rational({b}*{t},2)", v)], fig=geo(pts, objs))


@D.kind("reverse", 3, [(45, 6, 9), (52, 5, 8), (70, 11, 9)])
def _(A_, a, b):
    v = Q(2 * A_, a + b)
    return P(f"Трапецын талбай ${A_}$ см², параллель талууд нь ${a}$ см ба ${b}$ см. Өндөр нь хэдэн сантиметр вэ?", f"A trapezoid has an area of ${A_}$ cm² and parallel sides of ${a}$ cm and ${b}$ cm. How many centimetres is its height?", n(v),
             ws((Q(A_, a + b), "half-forgotten", ("Талбайг эхлээд хоёр дахин ихэсгэнэ.", "Double the area first.")), (A_ - a - b, "wrong-operation"), (Q(a + b, 2), "one-step-short", ("Энэ нь параллель талуудын дундаж.", "That is the average of the parallel sides.")), (2 * v, "arith")),
             (f"Хоёр ийм трапец ${2*A_}$ см² талбайтай параллелограмм болно, суурь нь ${a} + {b} = {a+b}$ см. ${2*A_} \\div {a+b} = {num(v)}$ см.", f"Two such trapezoids make a parallelogram of area ${2*A_}$ cm² with base ${a} + {b} = {a+b}$ cm. ${2*A_} \\div {a+b} = {num(v)}$ cm."),
             ("Хоёр ижил трапецыг нийлүүлбэл ямар параллелограмм болох вэ?", "What parallelogram do two equal trapezoids make?"), [eq(f"Rational(({a}+{b})*{v},2)", A_)])


@D.kind("figure", 2, [(4, 2, 4, 3), (5, 2, 6, 3), (3, 4, 8, 4)])
def _(l, t, b, h):
    v = l * t + Q(b * h, 2)
    y = 1 + b // 2
    p = close((1, y - t // 2), (1 + l, y - t // 2), (1 + l, 1), (1 + l + h, y), (1 + l, 1 + b), (1 + l, y + t // 2), (1, y + t // 2))
    return P(f"Замын тэмдгийн сумны талбай хэдэн см² вэ? {CELL[0]}", f"What is the area of the arrow on this road sign in cm²? {CELL[1]}", n(v),
             ws((l * t + b * h, "half-forgotten"), (l * t, "part-missed"), (Q(b * h, 2), "part-missed"), ((l + h) * b, "part-doubled", ("Энэ нь сумыг багтаасан тэгш өнцөгтийн талбай.", "That is the area of the rectangle around the arrow."))),
             (f"Тэгш өнцөгт ${l} \\cdot {t} = {l*t}$, гурвалжин ${b} \\cdot {h} \\div 2 = {num(Q(b*h, 2))}$. Нийт ${num(v)}$ см².", f"The rectangle is ${l} \\cdot {t} = {l*t}$ and the triangle is ${b} \\cdot {h} \\div 2 = {num(Q(b*h, 2))}$. Together ${num(v)}$ cm²."),
             ("Сумыг тэгш өнцөгт ба гурвалжинд хуваагаарай.", "Split the arrow into a rectangle and a triangle."), [eq(f"{l}*{t} + Rational({b}*{h},2)", v)], fig=paper([p], l + h + 2, b + 2))


@D.kind("find-the-mistake", 2, [(9, 7, 4, 2), (12, 10, 5, 3), (8, 7, 3, 4)])
def _(w, h, a, b):
    bad, v = w * b + a * h, w * b + a * (h - b)
    return P(f"Сараа энэ дүрсийн талбайг ${w} \\cdot {b} + {a} \\cdot {h} = {bad}$ гэж олжээ. Алдааг засаж, зөв талбайг см²-ээр бичээрэй. {CM[0]}", f"Saraa found the area of this figure as ${w} \\cdot {b} + {a} \\cdot {h} = {bad}$. Correct the mistake and write the right area in cm². {CM[1]}", n(v),
             ws((w * h, "part-doubled", ("Энэ нь дүрсийг багтаасан тэгш өнцөгтийн талбай.", "That is the area of the rectangle around the figure.")), (w * b, "part-missed"), (bad + a * b, "added-not-subtracted", ("Давхцсан хэсгийг хасна, нэмэхгүй.", "Take the overlap away, do not add it.")), (2 * (w + h), "perimeter-for-area")),
             (f"${a} \\cdot {b} = {a*b}$ см² булан хоёр удаа тоологджээ. ${bad} - {a*b} = {v}$ см².", f"The ${a} \\cdot {b} = {a*b}$ cm² corner was counted twice. ${bad} - {a*b} = {v}$ cm²."),
             ("Хоёр тэгш өнцөгт хаана давхцаж байна вэ?", "Where do the two rectangles overlap?"), [eq(f"{w}*{h} - ({w}-{a})*({h}-{b})", v)], fig=fig_L(w, h, a, b, {"w": w, "h": h, "a": a, "b": b}))


@D.kind("modelling", 3, [(10, 6, 2), (9, 5, 2), (12, 7, 3)])
def _(a, b, c):
    v = (a + 2 * c) * (b + 2 * c) - a * b
    pts = {"a": (0, 0), "b": (a + 2 * c, 0), "c": (a + 2 * c, b + 2 * c), "d": (0, b + 2 * c), "p": (c, c), "q": (c + a, c), "r": (c + a, c + b), "s": (c, c + b), "m": (c + a, c + Q(b, 2)), "k": (a + 2 * c, c + Q(b, 2))}
    objs = [{"kind": "polygon", "points": list("abcd"), "fill": True}, {"kind": "polygon", "points": list("pqrs"), "fill": "paper"}, seg("r", "s", a), seg("s", "p", b), seg("m", "k", c)]
    fig = geo(pts, objs, weight="aabbcccccc")
    return P(f"${a}$ м урт, ${b}$ м өргөн цэцэрлэгийг тойруулж ${c}$ м өргөн зам тавьжээ. Замын талбай хэдэн м² вэ?", f"A path ${c}$ m wide goes all the way round a garden ${a}$ m long and ${b}$ m wide. What is the area of the path in m²?", n(v),
             ws(((a + c) * (b + c) - a * b, "part-missed", ("Зам хоёр талдаа байгаа тул өргөнийг хоёр удаа нэмнэ.", "The path is on both sides, so its width is added twice.")), (2 * (a + b) * c, "part-missed", ("Замын дөрвөн булан дутуу.", "The four corners of the path are missing.")), ((a + 2 * c) * (b + 2 * c), "one-step-short", ("Цэцэрлэгийн талбайг хасаагүй байна.", "The garden was not taken away.")), (a * b, "other-one", ("Энэ нь цэцэрлэгийн талбай.", "That is the area of the garden."))),
             (f"Замтай нийт талбай ${a+2*c} \\cdot {b+2*c} = {(a+2*c)*(b+2*c)}$, цэцэрлэг ${a} \\cdot {b} = {a*b}$. Зам ${(a+2*c)*(b+2*c)} - {a*b} = {v}$ м².", f"With the path it is ${a+2*c} \\cdot {b+2*c} = {(a+2*c)*(b+2*c)}$ and the garden is ${a} \\cdot {b} = {a*b}$. The path is ${(a+2*c)*(b+2*c)} - {a*b} = {v}$ m²."),
             ("Замтай хамт авсан том тэгш өнцөгтийн талууд хэд вэ?", "How long are the sides of the big rectangle, path included?"), [eq(f"2*{a}*{c} + 2*{b}*{c} + 4*{c}**2", v)], fig=fig)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Координатын хавтгай дээрх дүрс", "Figures on the coordinate plane"),
         ("Хэвтээ хэрчмийн уртыг x координатаар, босоо хэрчмийнхийг y координатаар олно.", "Use the x coordinates for a horizontal segment and the y coordinates for a vertical one."),
         ("Оройн координатаар талын урт, периметр, талбайг олох.", "Find side lengths, perimeters and areas from the coordinates of the corners."),
         ("Их координатаас багыг нь хасна. Цэгүүд тэнхлэгийн хоёр талд байвал тэг хүртэлх хоёр зайг нэмнэ.", "Take the smaller coordinate from the larger. If the points are on two sides of an axis, add their distances from zero."))


@E.kind("direct", 1, [((-3, 4), (5, 4)), ((2, -6), (2, 3)), ((-8, -1), (-2, -1))])
def _(p, q):
    i = 0 if p[1] == q[1] else 1
    a, b = p[i], q[i]
    v = b - a
    return P(f"$A{pt(*p)}$ ба $B{pt(*q)}$ цэгийн хоорондох зайг олоорой.", f"Find the distance between $A{pt(*p)}$ and $B{pt(*q)}$.", n(v),
             ws((abs(abs(a) - abs(b)) if a * b < 0 else abs(a) + abs(b), "sign-dropped"), (v + 1, "arith", ("Цэгүүдийг биш, хоорондох алхмыг тоолно.", "Count the steps between the points, not the points.")), (v - 1, "arith"), (abs(p[0]) + abs(p[1]), "wrong-length")),
             (f"${b} - ({a}) = {v}$." if a < 0 else f"${b} - {a} = {v}$.",) * 2, ("Аль координат нь адилхан байна вэ? Нөгөө координатыг нь ашиглаарай.", "Which coordinate is the same? Use the other one."), [eq(f"Abs({b} - ({a}))", v)])


@E.kind("figure", 1, [((-2, 3), (4, 3), (4, -1), "r"), ((-3, -2), (1, -2), (3, 2), "p"), ((-5, 2), (-2, 2), (-2, -3), "r")])
def _(a, b, c, m):
    d = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    nm = ("тэгш өнцөгтийн", "rectangle") if m == "r" else ("параллелограммын", "parallelogram")
    o = lambda x, y: f"${pt(x, y)}$"
    return P(f"$A$, $B$, $C$ нь $ABCD$ {nm[0]} гурван орой. $D$ оройн координатыг бичээрэй.", f"$A$, $B$ and $C$ are three corners of the {nm[1]} $ABCD$. Write the coordinates of $D$.", o(*d),
             [(o(d[1], d[0]), "swapped-coordinates"), (o(-d[0], d[1]), "sign-dropped", ("$x$ координатын тэмдгийг шалгаарай.", "Check the sign of the $x$ coordinate.")), (o(d[0], -d[1]), "sign-dropped", ("$y$ координатын тэмдгийг шалгаарай.", "Check the sign of the $y$ coordinate.")), (o(b[0] + c[0] - a[0], b[1] + c[1] - a[1]), "wrong-idea", ("Оройнуудыг $A$, $B$, $C$, $D$ дарааллаар холбоорой.", "Join the corners in the order $A$, $B$, $C$, $D$."))],
             (f"$B$ цэгээс $A$ цэгт хүрэх алхмыг $C$ цэгээс давтвал $D{pt(*d)}$ гарна.", f"Repeat from $C$ the step that goes from $B$ to $A$. This gives $D{pt(*d)}$."), ("$D$ нь $A$ ба $C$ хоёртой холбогдоно.", "$D$ is joined to $A$ and to $C$."),
             [f"Eq({d[0]} - ({c[0]}), {a[0]} - ({b[0]}))", f"Eq({d[1]} - ({c[1]}), {a[1]} - ({b[1]}))"], fig=plane(x=(-5, 5), y=(-4, 4), points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@E.kind("figure", 2, [((-3, -2), (5, -2), (-3, 4), 8 * (4 - 2) // 2), ((4, 3), (4, -4), (-2, -4), (4 - 2) * 7 // 2), ((-4, 3), (3, 3), (3, -1), 7 * (3 - 1) // 2)])
def _(a, b, c, bad):  # bad: the area when one minus sign is dropped
    dx, dy = max(p[0] for p in (a, b, c)) - min(p[0] for p in (a, b, c)), max(p[1] for p in (a, b, c)) - min(p[1] for p in (a, b, c))
    v = Q(dx * dy, 2)
    return P("Гурвалжны талбайг нэгж квадратаар олоорой.", "Find the area of the triangle in square units.", n(v),
             ws((dx * dy, "half-forgotten"), (dx + dy, "perimeter-for-area"), (bad, "sign-dropped"), (v + 2, "arith")),
             (f"Перпендикуляр хоёр тал нь ${dx}$ ба ${dy}$ нэгж: ${dx} \\cdot {dy} \\div 2 = {num(v)}$.", f"The two perpendicular sides are ${dx}$ and ${dy}$ units: ${dx} \\cdot {dy} \\div 2 = {num(v)}$."), ("Хэвтээ ба босоо талын уртыг тоолоорой.", "Count the lengths of the horizontal and the vertical side."),
             [eq(f"Rational(Abs(({b[0]}-({a[0]}))*({c[1]}-({a[1]})) - ({c[0]}-({a[0]}))*({b[1]}-({a[1]}))), 2)", v)], fig=plane(x=(-5, 6), y=(-5, 5), paths=[close(a, b, c)]))


@E.kind("figure", 2, [([(-4, -3), (4, -3), (4, 0), (1, 0), (1, 3), (-4, 3)],), ([(-3, -4), (3, -4), (3, 4), (0, 4), (0, -1), (-3, -1)],), ([(-5, -2), (3, -2), (3, 3), (-1, 3), (-1, 1), (-5, 1)],)])
def _(ps):
    sides = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(ps, ps[1:] + ps[:1])]
    v = sum(sides)
    ar = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ps, ps[1:] + ps[:1]))) // 2
    return P("Дүрсийн периметр хэдэн нэгж вэ?", "What is the perimeter of the figure in units?", n(v),
             ws((ar, "perimeter-for-area", ("Энэ нь талбай. Периметр нь талуудын нийлбэр.", "That is the area. The perimeter is the sum of the sides.")), (v - sides[2], "part-missed", ("Нэг талыг орхижээ. Дүрс зургаан талтай.", "One side was left out. The figure has six sides.")), (v - sides[2] - sides[3], "part-missed", ("Дотогш орсон хоёр талыг орхижээ.", "The two sides of the inner corner were left out.")), (v + 2, "arith")),
             (f"${' + '.join(map(str, sides))} = {v}$.",) * 2, ("Нэг оройгоос эхэлж, талуудыг дараалан тоолоорой.", "Start at one corner and go round, side by side."), [eq(" + ".join(f"Abs({a[0]}-({b[0]})) + Abs({a[1]}-({b[1]}))" for a, b in zip(ps, ps[1:] + ps[:1])), v)], fig=plane(x=(-6, 5), y=(-5, 5), paths=[close(*ps)]))


@E.kind("reverse", 3, [((-2, 1), (4, 1), 30), ((-5, -3), (3, -3), 40), ((1, -4), (8, -4), 63)])
def _(a, b, A_):
    w = b[0] - a[0]
    h = A_ // w
    v = a[1] + h
    return P(f"$ABCD$ тэгш өнцөгтийн $A{pt(*a)}$, $B{pt(*b)}$ оройг өгчээ. Талбай нь ${A_}$ нэгж квадрат, $C$ орой $B$ оройноос дээш байрлана. $C$ оройн координатыг бичээрэй.", f"Two corners of the rectangle $ABCD$ are $A{pt(*a)}$ and $B{pt(*b)}$. Its area is ${A_}$ square units and $C$ is directly above $B$. Write the coordinates of $C$.", f"${pt(b[0], v)}$",
             [(f"${pt(b[0], h)}$", "one-step-short", (f"Өндрийг тэгээс биш, $B$ цэгээс тоолно.", "Count the height from $B$, not from zero.")), (f"${pt(b[0], a[1] - h)}$", "wrong-direction"), (f"${pt(v, b[0])}$", "swapped-coordinates"), (f"${pt(a[0], v)}$", "other-one", ("Энэ нь $D$ орой.", "That is the corner $D$."))],
             (f"$AB = {w}$, өндөр ${A_} \\div {w} = {h}$. ${a[1]} + {h} = {v}$ тул $C{pt(b[0], v)}$.", f"$AB = {w}$ and the height is ${A_} \\div {w} = {h}$. ${a[1]} + {h} = {v}$, so $C{pt(b[0], v)}$."),
             ("Эхлээд $AB$ талын уртыг олоорой.", "Find the length of $AB$ first."), [eq(f"({b[0]} - ({a[0]}))*({v} - ({a[1]}))", A_)])


@E.kind("open", 2, [((2, -3), 7, 1), ((-4, 1), 6, 0), ((3, -2), 5, 1)])
def _(a, L, i):
    f = lambda k: pt(a[0] + k * (1 - i), a[1] + k * i)
    way = (("хэвтээ", "horizontal"), ("босоо", "vertical"))[i]
    sw = lambda k: pt(a[0] + k * i, a[1] + k * (1 - i))
    return P(f"$AB$ хэрчим {way[0]}, урт нь ${L}$ нэгж, $A{pt(*a)}$. $B$ цэг байж болох хоёр байрлалыг координатаар нь бичээрэй.", f"The segment $AB$ is {way[1]}, its length is ${L}$ units and one end is $A{pt(*a)}$. Write both possible positions of $B$.", both(f(L), f(-L)),
             [(both(sw(L), sw(-L)), "swapped-coordinates", (f"Хэрчим {way[0]} байх ёстой.", f"The segment has to be {way[1]}.")), (both(f(L), f(L + 1)), "wrong-direction", ("Нөгөө цэг нь $A$ цэгийн эсрэг талд байна.", "The other point is on the other side of $A$.")), (both(f(L - 1), f(1 - L)), "arith", ("$A$ цэгийг өөрийг нь тоолохгүй.", "Do not count the point $A$ itself.")), (both(pt(L * (1 - i) + (a[0] if i else 0), L * i + (a[1] if not i else 0)), pt(-L * (1 - i) + (a[0] if i else 0), -L * i + (a[1] if not i else 0))), "wrong-idea", ("Тэгээс биш, $A$ цэгээс тоолно.", "Count from $A$, not from zero."))],
             (f"$A$ цэгээс хоёр зүг рүү ${L}$ нэгж тоолбол ${f(L)}$ ба ${f(-L)}$ гарна.", f"Count ${L}$ units from $A$ in both directions: ${f(L)}$ and ${f(-L)}$."), ("$A$ цэгээс хоёр зүг рүү явж болно.", "From $A$ you can go in two directions."),
             [eq(f"Abs(({a[i]} + {L}) - ({a[i]}))", L), eq(f"Abs(({a[i]} - {L}) - ({a[i]}))", L)])


@E.kind("figure", 3, [((1, 1), (6, 2), (3, 5), ((5, 1), (3, 3), (4, 2))), ((1, 4), (5, 1), (6, 6), ((5, 2), (3, 4), (1, 5))), ((1, 1), (7, 3), (2, 5), ((6, 2), (5, 2), (4, 1)))])
def _(a, b, c, legs):
    ps = (a, b, c)
    w, h = max(p[0] for p in ps) - 1, max(p[1] for p in ps) - 1
    v = Q(abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])), 2)
    out = [Q(x * y, 2) for x, y in legs]
    assert w * h - sum(out) == v
    s = " - ".join(num(x) for x in out)
    return P(f"Гурвалжны талбай хэдэн см² вэ? {CELL[0]} Гурвалжныг тэгш өнцөгтөд багтаавал хялбар.", f"What is the area of the triangle in cm²? {CELL[1]} It helps to put the triangle in a rectangle.", n(v),
             ws((w * h, "one-step-short", ("Энэ нь гадуур нь зурсан тэгш өнцөгт.", "That is the rectangle around the triangle.")), (Q(w * h, 2), "wrong-idea", ("Энэ гурвалжин тэгш өнцөгтийн хагас биш.", "This triangle is not half of the rectangle.")), (sum(out), "one-step-short", ("Энэ нь гадна үлдсэн гурван гурвалжны талбай.", "That is the area of the three triangles left over.")), (v + out[0], "part-missed", ("Нэг булангийн гурвалжныг хасаагүй байна.", "One corner triangle was not taken away."))),
             (f"Тэгш өнцөгт ${w} \\cdot {h} = {w*h}$ см². Гурван булангийн гурвалжныг хасна: ${w*h} - {s} = {num(v)}$ см².", f"The rectangle is ${w} \\cdot {h} = {w*h}$ cm². Take away the three corner triangles: ${w*h} - {s} = {num(v)}$ cm²."),
             ("Гадна үлдэх гурван гурвалжин бүгд тэгш өнцөгт гурвалжин.", "The three triangles left outside are all right triangles."), [eq(f"Rational(Abs(({b[0]}-{a[0]})*({c[1]}-{a[1]}) - ({c[0]}-{a[0]})*({b[1]}-{a[1]})), 2)", v), eq(f"{w}*{h} - " + " - ".join(f"Rational({x*y},2)" for x, y in legs), v)],
             fig=paper([close(a, b, c)], w + 2, h + 2))


# ---------------------------------------------------------------- F
FF = Part("F", 2, ("Эзэлхүүн", "Volume"),
          ("Эзэлхүүн нь суурийн талбайг өндрөөр үржүүлсэнтэй тэнцүү.", "Volume is the area of the base times the height."),
          ("Тэгш өнцөгт хайрцгийн эзэлхүүн, үл мэдэгдэх ирмэгийг олох.", "Find the volume of a rectangular box or a missing edge."),
          ("Нэг үед хэдэн шоо, хэдэн үе байгааг бодно. Урт, өргөн, өндрийг үржүүлнэ.", "Think how many cubes are in a layer and how many layers there are. Multiply length, width and height."))


@FF.kind("figure", 1, [(4, 3, 2), (5, 2, 3), (3, 4, 3)])
def _(w, h, d):
    v = w * h * d
    return P("Ижил шоонуудыг завсаргүй өрж энэ биеийг хийжээ. Нийт хэдэн шоо хэрэглэсэн бэ?", "This solid block is built from equal cubes with no gaps. How many cubes are in it?", n(v),
             ws((v - (w - 1) * (h - 1) * (d - 1), "part-missed", ("Зөвхөн харагдаж буй шоог тоолжээ. Дотор нь ч шоо бий.", "Only the cubes that can be seen were counted. There are more inside.")), (w * h, "two-of-three"), (w * h + w * d + h * d, "part-doubled", ("Харагдах квадратуудыг тоолжээ, шоог биш.", "The visible squares were counted, not the cubes.")), (w + h + d, "wrong-operation")),
             (f"Нэг үед ${w} \\cdot {d} = {w*d}$ шоо, ийм ${h}$ үе: ${w*d} \\cdot {h} = {v}$.", f"One layer has ${w} \\cdot {d} = {w*d}$ cubes and there are ${h}$ layers: ${w*d} \\cdot {h} = {v}$."), ("Доод үед хэдэн шоо байна вэ?", "How many cubes are in the bottom layer?"),
             [eq(f"{w}*{h}*{d}", v)], fig=cubes(w, h, d))


@FF.kind("figure", 2, [(Q(5, 2), Q(3, 2), 2), (Q(1, 2), Q(3, 2), 4), (Q(5, 3), Q(6, 5), 4)])
def _(w, h, d):
    v = w * h * d
    f = lambda x: rat(x)
    lab = lambda x: str(x)
    return P("Хайрцгийн эзэлхүүн хэдэн м³ вэ? Хэмжээс нь метрээр.", "What is the volume of the box in m³? The measures are in metres.", n(v),
             ws((w * d, "two-of-three"), (w * h, "two-of-three"), (w + h + d, "wrong-operation", ("Хэмжээсүүдийг нэмэхгүй, үржүүлнэ.", "Multiply the measures, do not add them.")), (Q(round(w + Q(1, 10))) * Q(round(h + Q(1, 10))) * d, "arith", ("Бутархай ирмэгийг бүхэл болгож тоймлохгүй.", "Do not round a fractional edge to a whole number.")), (v * 2, "arith")),
             (f"${f(w)} \\cdot {f(d)} \\cdot {f(h)} = {f(w*d)} \\cdot {f(h)} = {num(v)}$ м³.", f"${f(w)} \\cdot {f(d)} \\cdot {f(h)} = {f(w*d)} \\cdot {f(h)} = {num(v)}$ m³."),
             ("Эхлээд хялбар хосыг үржүүлээрэй.", "Multiply an easy pair first."), [eq(f"Rational({w.p},{w.q})*Rational({h.p},{h.q})*{d}", v)], fig=solid(float(w), float(h), float(d), (lab(w), lab(h), lab(d))))


@FF.kind("reverse", 2, [(24, 40, 30), (30, 50, 20), (36, 60, 40)])
def _(L, a, b):
    v = Q(L * 1000, a * b)
    return P(f"${a}$ см урт, ${b}$ см өргөн ёроолтой аквариумд ${L}$ л ус хийв. Ус ёроолоосоо хэдэн сантиметр өндөрт хүрэх вэ? ($1$ л $= 1000$ см³)", f"${L}$ L of water is poured into an aquarium whose bottom is ${a}$ cm long and ${b}$ cm wide. How many centimetres deep is the water? ($1$ L $= 1000$ cm³)", n(v),
             ws((Q(L * 1000, a), "one-step-short", ("Өргөнд нь бас хуваах үлджээ.", "It still has to be divided by the width.")), (Q(L * 1000, 2 * (a + b)) if Q(L * 1000, 2 * (a + b)).q == 1 else Q(L * 1000, a * b) + 5, "arith"), (v * 10, "unit-mixed"), (v / 10, "unit-mixed"), (Q(v, 2), "halved-wrongly")),
             (f"${L}$ л $= {big(L*1000)}$ см³, ёроолын талбай ${a} \\cdot {b} = {a*b}$ см². ${big(L*1000)} \\div {a*b} = {num(v)}$ см.", f"${L}$ L $= {big(L*1000)}$ cm³ and the bottom is ${a} \\cdot {b} = {a*b}$ cm². ${big(L*1000)} \\div {a*b} = {num(v)}$ cm."),
             ("Усны эзэлхүүнийг см³-ээр бичээрэй.", "Write the volume of the water in cm³."), [eq(f"Rational({a}*{b}*{v},1000)", L)])


@FF.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    v, chk = pick(i, (6, "2*3*1"), (8, "2*2*2"), (2, "Rational(1,2)*4*1"))
    st = pick(i, ("Хайрцгийн уртыг $2$ дахин, өргөнийг $3$ дахин ихэсгэж, өндрийг хэвээр үлдээв. Эзэлхүүн нь хэд дахин ихсэх вэ?", "The length of a box is made $2$ times as big and the width $3$ times as big. The height stays the same. How many times as big is the volume?"),
              ("Кубын ирмэг бүрийг $2$ дахин ихэсгэв. Эзэлхүүн нь хэд дахин ихсэх вэ?", "Every edge of a cube is made $2$ times as long. How many times as big is the volume?"),
              ("Хайрцгийн уртыг $2$ дахин багасгаж, өндрийг $4$ дахин ихэсгэв. Өргөн нь хэвээр. Эзэлхүүн нь хэд дахин ихсэх вэ?", "The length of a box is divided by $2$ and the height is made $4$ times as big. The width stays the same. How many times as big is the volume?"))
    why = pick(i, ("Жишээ нь $1 \\cdot 1 \\cdot 1 = 1$ байсан бол одоо $2 \\cdot 3 \\cdot 1 = 6$.", "For example, $1 \\cdot 1 \\cdot 1 = 1$ becomes $2 \\cdot 3 \\cdot 1 = 6$."), ("Жишээ нь $1 \\cdot 1 \\cdot 1 = 1$ байсан бол одоо $2 \\cdot 2 \\cdot 2 = 8$.", "For example, $1 \\cdot 1 \\cdot 1 = 1$ becomes $2 \\cdot 2 \\cdot 2 = 8$."), ("Жишээ нь $2 \\cdot 1 \\cdot 1 = 2$ байсан бол одоо $1 \\cdot 1 \\cdot 4 = 4$. $4 \\div 2 = 2$.", "For example, $2 \\cdot 1 \\cdot 1 = 2$ becomes $1 \\cdot 1 \\cdot 4 = 4$. $4 \\div 2 = 2$."))
    w = pick(i, [(5, "wrong-operation", ("Нэмэхгүй, үржүүлнэ.", "Multiply, do not add.")), (3, "part-missed"), (2, "part-missed"), (12, "arith")], [(2, "part-missed", ("Гурван хэмжээс бүгд ихэссэн.", "All three measures grow.")), (4, "two-of-three"), (6, "wrong-operation", ("Нэмэхгүй, үржүүлнэ.", "Multiply, do not add."))], [(4, "part-missed", ("Урт нь багассаныг тооцоогүй байна.", "The shorter length was left out.")), (8, "wrong-operation", ("Урт нь багассан тул хуваана.", "The length gets smaller, so divide.")), (6, "wrong-operation"), (3, "arith")])
    return P(*st, n(v), ws(*w), why, ("Хялбар хэмжээстэй хайрцаг дээр туршиж үзээрэй.", "Try it on a box with easy measures."), [eq(chk, v)])


@FF.kind("modelling", 2, [(60, 40, 30, 10), (24, 18, 12, 6), (50, 40, 20, 5)])
def _(a, b, c, e):
    k = (a // e, b // e, c // e)
    v = k[0] * k[1] * k[2]
    return P(f"${a}$ см, ${b}$ см, ${c}$ см хэмжээтэй хайрцагт ${e}$ см ирмэгтэй ижил шоонуудыг завсаргүй өрнө. Хайрцаг дүүрэхэд хэдэн шоо хэрэгтэй вэ?", f"A box is ${a}$ cm by ${b}$ cm by ${c}$ cm. Equal cubes with an edge of ${e}$ cm are packed into it with no gaps. How many cubes fill the box?", n(v),
             ws((Q(a * b * c, e), "part-missed", ("Нэг шооны эзэлхүүн нь ирмэгийн урт биш.", "The volume of a cube is not the length of its edge.")), (k[0] * k[1], "two-of-three", ("Энэ нь зөвхөн нэг үе.", "That is only one layer.")), (sum(k), "wrong-operation"), (Q(a * b * c, e * e), "part-missed", ("Нэг шоо гурван хэмжээстэй.", "A cube has three measures."))),
             (f"Уртаар ${k[0]}$, өргөнөөр ${k[1]}$, өндрөөр ${k[2]}$ шоо: ${k[0]} \\cdot {k[1]} \\cdot {k[2]} = {v}$.", f"${k[0]}$ cubes along the length, ${k[1]}$ along the width and ${k[2]}$ up: ${k[0]} \\cdot {k[1]} \\cdot {k[2]} = {v}$."),
             ("Ирмэг бүрийн дагуу хэдэн шоо багтах вэ?", "How many cubes fit along each edge?"), [eq(f"Rational({a}*{b}*{c}, {e}**3)", v)])


@FF.kind("reverse", 2, [((5, 4, 3), (6, 8, 2)), ((7, 2, 5), (4, 9, 3)), ((10, 3, 4), (5, 6, 7))])
def _(p, q):
    x, y = p[0] * p[1] * p[2], q[1]
    V = q[0] * q[1] * q[2]
    t = lambda h: table(h, [[f"${p[0]}$", f"${p[1]}$", f"${p[2]}$", "$x$"], [f"${q[0]}$", "$y$", f"${q[2]}$", f"${V}$"]])
    o = lambda a, b: f"$x = {num(a)},\\ y = {num(b)}$"
    return P("Хоёр хайрцгийн хэмжээсийг см-ээр, эзэлхүүнийг см³-ээр өгчээ. $x$ ба $y$-ийг олоорой." + t(["Урт", "Өргөн", "Өндөр", "Эзэлхүүн"]), "The table gives the measures of two boxes in cm and their volumes in cm³. Find $x$ and $y$." + t(["Length", "Width", "Height", "Volume"]), o(x, y),
             [(o(p[0] * p[1], y), "two-of-three"), (o(x, Q(V, q[0])), "one-step-short", ("Хоёр ирмэгийн үржвэрт хуваана.", "Divide by the product of the two edges.")), (o(sum(p), y), "wrong-operation"), (o(x, V - q[0] - q[2]), "wrong-operation")],
             (f"$x = {p[0]} \\cdot {p[1]} \\cdot {p[2]} = {x}$. $y = {V} \\div ({q[0]} \\cdot {q[2]}) = {V} \\div {q[0]*q[2]} = {y}$.",) * 2, ("Хоёр дахь мөрөнд мэдэгдэж буй хоёр ирмэгийг үржүүлээрэй.", "In the second row multiply the two known edges."), [eq(f"{p[0]}*{p[1]}*{p[2]}", x), f"Eq({q[0]}*{y}*{q[2]}, {V})"])


@FF.kind("figure", 3, [(8, 6, 3, 2, 5), (10, 7, 4, 3, 4), (6, 5, 2, 2, 10)])
def _(w, h, a, b, d):
    f = w * b + a * (h - b)
    v = f * d
    s = d * 0.35
    pts = {"p": (0, 0), "q": (w, 0), "r": (w, b), "s": (a, b), "t": (a, h), "u": (0, h), "Q": (w + s, s), "R": (w + s, b + s), "S": (a + s, b + s), "T": (a + s, h + s), "U": (s, h + s)}
    objs = ring("p", "q", "r", "s", "t", "u", labels={"p": w, "u": h}) + [seg("q", "Q", d), seg("Q", "R", b), seg("R", "r"), seg("R", "S"), seg("S", "s"), seg("S", "T"), seg("T", "t"), seg("T", "U", a), seg("U", "u")]
    return P(f"Шатны хэлбэртэй энэ биеийн эзэлхүүн хэдэн дм³ вэ? Хэмжээс нь дециметрээр.", f"What is the volume of this step-shaped solid in dm³? The measures are in decimetres.", n(v),
             ws((w * h * d, "part-doubled", ("Байхгүй хэсгийг оруулж тоолжээ.", "The missing part was counted too.")), (f, "one-step-short", ("Энэ нь урд талсын талбай. Гүнээр нь үржүүлнэ.", "That is the area of the front. Multiply it by the depth.")), ((w * b + a * h) * d, "part-doubled"), (w * b * d, "part-missed")),
             (f"Доод хэсэг ${w} \\cdot {b} \\cdot {d} = {w*b*d}$, дээд хэсэг ${a} \\cdot {h-b} \\cdot {d} = {a*(h-b)*d}$. Нийт ${v}$ дм³.", f"The lower box is ${w} \\cdot {b} \\cdot {d} = {w*b*d}$ and the upper one is ${a} \\cdot {h-b} \\cdot {d} = {a*(h-b)*d}$. Together ${v}$ dm³."),
             ("Биеийг хоёр хайрцагт хуваагаарай. Дээд хайрцгийн өндөр хэд вэ?", "Split the solid into two boxes. How high is the upper one?"), [eq(f"{w}*{h}*{d} - ({w}-{a})*({h}-{b})*{d}", v)], fig=geo(pts, objs, height=190))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Дэлгээс ба гадаргуугийн талбай", "Nets and surface area"),
         ("Гадаргуугийн талбай нь бүх талсын талбайн нийлбэр. Хайрцаг зургаан талстай.", "The surface area is the sum of the areas of all the faces. A box has six."),
         ("Дэлгээсээр болон хэмжээсээр гадаргуугийн талбайг олох.", "Find a surface area from a net or from the measures."),
         ("Талсуудыг хосоор нь жагсааж, гурван өөр талбайг олж, нийлбэрийг хоёроор үржүүлнэ.", "List the faces in pairs, find the three different areas, add them and double."))


@G.kind("figure", 1, [(6, 4, 3), (5, 3, 2), (8, 5, 4)])
def _(w, h, d):
    v = 2 * (w * h + w * d + h * d)
    xs = [0, d, d + w, 2 * d + w, 2 * d + 2 * w]
    pts = {**{f"a{i}": (x, 0) for i, x in enumerate(xs)}, **{f"b{i}": (x, h) for i, x in enumerate(xs)}, "t1": (d, h + d), "t2": (d + w, h + d), "u1": (d, -d), "u2": (d + w, -d)}
    objs = [seg("a0", "a1"), seg("a1", "a2"), seg("a2", "a3"), seg("a3", "a4"), seg("b0", "b1", d), seg("b1", "b2"), seg("b2", "b3"), seg("b3", "b4", w), seg("b0", "a0", h)] + [seg(f"a{i}", f"b{i}") for i in range(1, 5)]
    objs += [seg("b1", "t1"), seg("t1", "t2"), seg("t2", "b2"), seg("a1", "u1"), seg("u1", "u2"), seg("u2", "a2")]
    return P(f"Хайрцгийн дэлгээсийг зуржээ. Хайрцгийн гадаргуугийн талбай хэдэн см² вэ? {CM[0]}", f"This is the net of a box. What is the surface area of the box in cm²? {CM[1]}", n(v),
             ws((v // 2, "faces-once"), (v - 2 * w * d, "part-missed", ("Дээд, доод хоёр талсыг орхижээ.", "The top and the bottom were left out.")), (w * h * d, "volume-for-surface"), (v - w * h, "part-missed", ("Нэг талсыг орхижээ.", "One face was left out."))),
             (f"$2 \\cdot ({w} \\cdot {h} + {w} \\cdot {d} + {h} \\cdot {d}) = 2 \\cdot {v//2} = {v}$ см².", f"$2 \\cdot ({w} \\cdot {h} + {w} \\cdot {d} + {h} \\cdot {d}) = 2 \\cdot {v//2} = {v}$ cm²."),
             ("Дэлгээс дээрх зургаан тэгш өнцөгтийг хосоор нь олоорой.", "Find the six rectangles of the net in pairs."), [eq(f"2*({w}+{d})*{h} + 2*{w}*{d}", v)], fig=geo(pts, objs, height=190))


def opposite(cells, k):
    """The cell that ends up opposite cell k when a net of unit squares is folded into a cube."""
    nb = {}
    start = (cells[0], ((1, 0, 0), (0, 1, 0), (0, 0, 1)))  # directions of right, up, outward normal
    todo, neg = [start], lambda v: tuple(-x for x in v)
    while todo:
        c, (r, u, m) = todo.pop()
        if c in nb:
            continue
        nb[c] = m
        x, y = c
        for q, fr in (((x + 1, y), (neg(m), u, r)), ((x - 1, y), (m, u, neg(r))), ((x, y + 1), (r, neg(m), u)), ((x, y - 1), (r, m, neg(u)))):
            if q in cells:
                todo.append((q, fr))
    assert len(set(nb.values())) == 6, "not a net of a cube"
    return next(i for i, c in enumerate(cells) if nb[c] == neg(nb[cells[k]]))


@G.kind("figure", 2, [([(0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (1, 0)], 0), ([(0, 2), (1, 2), (1, 1), (2, 1), (3, 1), (3, 0)], 2), ([(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)], 1)])
def _(cells, k):
    o = opposite(cells, k)
    L = "ABCDEF"
    pts, objs = {}, []
    for i, (x, y) in enumerate(cells):
        pts.update({f"p{i}": (x, y), f"q{i}": (x + 1, y), f"r{i}": (x + 1, y + 1), f"s{i}": (x, y + 1), L[i]: (x + 0.45, y + 0.4)})
        objs.append({"kind": "polygon", "points": [f"{c}{i}" for c in "pqrs"]})
    near = [i for i, c in enumerate(cells) if abs(c[0] - cells[k][0]) + abs(c[1] - cells[k][1]) == 1]
    rest = [i for i in range(6) if i not in (o, k) and i not in near]
    wr = [(i, ("Энэ талс зэргэлдээ байрлана.", "That face is right beside it.")) for i in near] + [(i, ("Эвхэхэд энэ талс нэг ирмэгээр нийлнэ.", "When folded, that face meets it along an edge.")) for i in rest]
    return P(f"Энэ дэлгээсийг эвхэж куб хийнэ. ${L[k]}$ талсын яг эсрэг талд аль талс байрлах вэ?", f"This net is folded into a cube. Which face ends up opposite face ${L[k]}$?", f"${L[o]}$",
             [(f"${L[i]}$", "wrong-idea", y) for i, y in wr],
             (f"Эвхэхэд ${L[k]}$ талстай ирмэгээр нийлдэггүй цорын ганц талс нь ${L[o]}$.", f"When the net is folded, ${L[o]}$ is the only face that does not share an edge with ${L[k]}$."), (f"Эхлээд ${L[k]}$ талстай ирмэгээр нийлэх дөрвөн талсыг олоорой.", f"First find the four faces that share an edge with ${L[k]}$."),
             [f"Eq({k + 1} + {o + 1}, {k + o + 2})", f"Ne({k}, {o})", f"Eq({sum(1 for i in range(6) if i not in (k, o))}, 4)"], fig=geo(pts, objs, show=L, size=7))


@G.kind("reverse", 2, [(96, 4), (150, 5), (54, 3)])
def _(s, e):
    return P(f"Кубын гадаргуугийн талбай ${s}$ см². Кубын эзэлхүүн хэдэн см³ вэ?", f"The surface area of a cube is ${s}$ cm². What is its volume in cm³?", n(e ** 3),
             ws((e, "one-step-short", ("Энэ нь ирмэгийн урт.", "That is the length of an edge.")), (e * e, "one-step-short", ("Энэ нь нэг талсын талбай.", "That is the area of one face.")), (Q(s, 4), "arith", ("Куб дөрөв биш, зургаан талстай.", "A cube has six faces, not four.")), (s, "volume-for-surface", ("Гадаргуу ба эзэлхүүн өөр зүйл.", "Surface and volume are different things.")), (3 * e, "wrong-operation")),
             (f"Нэг талс: ${s} \\div 6 = {e*e}$ см². ${e} \\cdot {e} = {e*e}$ тул ирмэг ${e}$ см. Эзэлхүүн: ${e} \\cdot {e} \\cdot {e} = {e**3}$ см³.", f"One face is ${s} \\div 6 = {e*e}$ cm². ${e} \\cdot {e} = {e*e}$, so the edge is ${e}$ cm. The volume is ${e} \\cdot {e} \\cdot {e} = {e**3}$ cm³."),
             ("Эхлээд нэг талсын талбайг олоорой.", "Find the area of one face first."), [f"Eq(6*{e}**2, {s})", eq(f"{e}**3", e ** 3)])


@G.kind("figure", 2, [(10, 6, 8), (12, 5, 10), (20, 10, 15)])
def _(w, h, d):
    v = w * d + 2 * w * h + 2 * h * d
    return P(f"Таггүй хайрцгийн гадна талыг бүхэлд нь өнгөт цаасаар бүрнэ. Хэдэн см² цаас хэрэгтэй вэ? {CM[0]}", f"The outside of a box with no lid is covered with coloured paper. How many cm² of paper are needed? {CM[1]}", n(v),
             ws((v + w * d, "part-doubled", ("Энэ хайрцаг таггүй, таван талстай.", "This box has no lid, so it has five faces.")), (v - w * d, "part-missed", ("Ёроолыг орхижээ.", "The bottom was left out.")), (w * h * d, "volume-for-surface"), (w * d + w * h + h * d, "faces-once")),
             (f"Ёроол ${w} \\cdot {d} = {w*d}$. Дөрвөн хана $2 \\cdot {w} \\cdot {h} + 2 \\cdot {d} \\cdot {h} = {v-w*d}$. Нийт ${v}$ см².", f"The bottom is ${w} \\cdot {d} = {w*d}$. The four walls are $2 \\cdot {w} \\cdot {h} + 2 \\cdot {d} \\cdot {h} = {v-w*d}$. Together ${v}$ cm²."),
             ("Хэдэн талсыг бүрэх вэ?", "How many faces are covered?"), [eq(f"2*({w}*{h} + {w}*{d} + {h}*{d}) - {w}*{d}", v)], fig=solid(w, h, d, (w, h, d)))


@G.kind("figure", 3, [(3, 2), (2, 5), (4, 3)])
def _(k, e):
    v = (4 * k + 2) * e * e
    return P(f"${e}$ см ирмэгтэй ${k}$ кубыг нэг эгнээ болгон наажээ. Гарсан биеийн гадаргуугийн талбай хэдэн см² вэ?", f"${k}$ cubes with an edge of ${e}$ cm are glued together in a row. What is the surface area of the new solid in cm²?", n(v),
             ws((6 * k * e * e, "part-doubled", ("Наасан талсууд гадна харагдахгүй.", "The glued faces are no longer on the outside.")), (4 * k * e * e, "part-missed", ("Хоёр үзүүрийн талсыг орхижээ.", "The faces at the two ends were left out.")), (k * e ** 3, "volume-for-surface"), (4 * k + 2, "one-step-short", ("Энэ нь квадратын тоо. Нэг квадратын талбайгаар үржүүлнэ.", "That is the number of squares. Multiply by the area of one.")), ((6 * k - k + 1) * e * e, "part-doubled", ("Наасан газар бүрд хоёр талс алга болно.", "Two faces disappear at every joint."))),
             (f"Гадна талд ${4*k+2}$ квадрат үлдэнэ. Нэг нь ${e} \\cdot {e} = {e*e}$ см²: ${4*k+2} \\cdot {e*e} = {v}$ см².", f"${4*k+2}$ squares are left on the outside. Each is ${e} \\cdot {e} = {e*e}$ cm²: ${4*k+2} \\cdot {e*e} = {v}$ cm²."),
             ("Наасан газар бүрд хэдэн талс далд орох вэ?", "How many faces disappear at each joint?"), [eq(f"(6*{k} - 2*({k}-1))*{e}**2", v)], fig=cubes(k, 1, 1))


@G.kind("modelling", 3, [(20, 10, 30, 60, 50), (15, 10, 20, 50, 40), (25, 20, 10, 50, 50)])
def _(a, b, c, p, q):
    s = 2 * (a * b + a * c + b * c)
    v = p * q - s
    return P(f"Анужин ${a}$ см, ${b}$ см, ${c}$ см хэмжээтэй бэлгийн хайрцгийг бүх талаас нь цаасаар бүрэв. Цаас нь ${p}$ см урт, ${q}$ см өргөн. Цаасны хэсгүүд давхцаагүй бол хэдэн см² цаас илүү гарах вэ?", f"Anujin covers a gift box of ${a}$ cm by ${b}$ cm by ${c}$ cm on every side. Her sheet of paper is ${p}$ cm long and ${q}$ cm wide. If no paper overlaps, how many cm² are left over?", n(v),
             ws((s, "one-step-short", ("Энэ нь хэрэглэсэн цаас.", "That is the paper that was used.")), (p * q - s // 2, "faces-once"), (p * q - 2 * (a * b + a * c), "part-missed", ("Хоёр талсыг орхижээ.", "Two faces were left out.")), (p * q, "one-step-short", ("Энэ нь бүх цаас.", "That is the whole sheet."))),
             (f"Хайрцаг: $2 \\cdot ({a} \\cdot {b} + {a} \\cdot {c} + {b} \\cdot {c}) = {s}$ см². Цаас: ${p} \\cdot {q} = {p*q}$ см². ${p*q} - {s} = {v}$ см².", f"The box needs $2 \\cdot ({a} \\cdot {b} + {a} \\cdot {c} + {b} \\cdot {c}) = {s}$ cm². The sheet is ${p} \\cdot {q} = {p*q}$ cm². ${p*q} - {s} = {v}$ cm²."),
             ("Хайрцгийн гадаргууг эхлээд олоорой.", "Find the surface of the box first."), [eq(f"{p}*{q} - 2*({a}*{b} + {a}*{c} + {b}*{c})", v)])


@G.kind("compare", 3, [((2, 3, 4), (1, 4, 6)), ((3, 3, 4), (2, 2, 9)), ((3, 4, 5), (1, 6, 10))])
def _(p, q):
    s = lambda t: 2 * (t[0] * t[1] + t[0] * t[2] + t[1] * t[2])
    V = p[0] * p[1] * p[2]
    v = s(q) - s(p)
    f = lambda t: f"$2 \\cdot ({t[0]} \\cdot {t[1]} + {t[0]} \\cdot {t[2]} + {t[1]} \\cdot {t[2]}) = {s(t)}$"
    d = lambda t: f"${t[0]}$ см, ${t[1]}$ см, ${t[2]}$ см"
    e = lambda t: f"${t[0]}$ cm by ${t[1]}$ cm by ${t[2]}$ cm"
    return P(f"Нэг хайрцаг {d(p)}, нөгөө нь {d(q)} хэмжээтэй. Хоёулаа ${V}$ см³ эзэлхүүнтэй. Гадаргуугийн талбай нь хэдэн см²-ээр ялгаатай вэ?", f"One box is {e(p)} and another is {e(q)}. Both have a volume of ${V}$ cm³. By how many cm² do their surface areas differ?", n(v),
             ws((Q(v, 2), "faces-once"), (s(p), "one-step-short", ("Энэ нь зөвхөн нэг хайрцгийнх.", "That is for one box only.")), (s(q), "one-step-short", ("Энэ нь зөвхөн нэг хайрцгийнх.", "That is for one box only.")), (s(p) + s(q), "added-not-subtracted", ("Ялгааг олохдоо хасна.", "A difference comes from subtracting."))),
             (f"{f(p)} ба {f(q)}. ${s(q)} - {s(p)} = {v}$ см².", f"{f(p)} and {f(q)}. ${s(q)} - {s(p)} = {v}$ cm²."), ("Хайрцаг тус бүрийн зургаан талсыг тооцоорой.", "Work out all six faces of each box."),
             [f"Eq({q[0]}*{q[1]}*{q[2]}, {V})", f"Eq({p[0]}*{p[1]}*{p[2]}, {V})", eq(" - ".join(f"2*({t[0]}*{t[1]} + {t[0]}*{t[2]} + {t[1]}*{t[2]})" for t in (q, p)), v)])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Өгүүлбэртэй ба холимог бодлого", "Stories and mixed problems"),
         ("Урт, талбай, эзэлхүүний аль нь хэрэгтэйг эхлээд шийднэ. Нэгжээ шалгаарай.", "First decide whether you need a length, an area or a volume. Check the units."),
         ("Хэд хэдэн алхамтай бодлогод зөв хэмжигдэхүүнийг сонгож бодох.", "Choose the right quantity in problems with several steps."),
         ("Зураг зурж, өгсөн тоонуудаа тэмдэглэнэ. Бүх уртыг нэг нэгжид оруулна.", "Make a sketch and mark the given numbers. Put all lengths in the same unit."))


@H.kind("modelling", 2, [(6, 3, 2, 1, 8), (7, 3, 3, 1, 6), (8, 3, 4, 1, 4)])
def _(w, h, a, b, r):
    s = w * h - a * b
    v = Q(s, r)
    x, y = Q(w - a, 2), Q(h - b, 2)
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "p": (x, y), "q": (x + a, y), "r": (x + a, y + b), "s": (x, y + b)}
    fig = geo(pts, [{"kind": "polygon", "points": list("abcd"), "fill": True}, {"kind": "polygon", "points": list("pqrs"), "fill": "paper"}, seg("a", "b", w), seg("d", "a", h), seg("p", "q", a), seg("s", "p", b)])
    return P(f"Ханыг цонхноос бусад хэсэгт нь будна. $1$ л будаг ${r}$ м² талбайд хүрнэ. Хэдэн литр будаг хэрэгтэй вэ? {ME[0]}", f"A wall is painted, but not its window. $1$ L of paint covers ${r}$ m². How many litres of paint are needed? {ME[1]}", n(v),
             ws((s, "one-step-short", ("Энэ нь будах талбай. Одоо литрийг олно.", "That is the area to paint. Now find the litres.")), (Q(w * h, r), "part-missed", ("Цонхны талбайг хасаагүй байна.", "The window was not taken away.")), (Q(w * h + a * b, r), "added-not-subtracted"), (v + 1, "arith"), (s * r, "wrong-operation")),
             (f"Будах талбай ${w} \\cdot {h} - {a} \\cdot {b} = {s}$ м². ${s} \\div {r} = {num(v)}$ л.", f"The area to paint is ${w} \\cdot {h} - {a} \\cdot {b} = {s}$ m². ${s} \\div {r} = {num(v)}$ L."),
             ("Эхлээд будах талбайг олоорой.", "Find the area to paint first."), [eq(f"Rational({w}*{h} - {a}*{b}, {r})", v)], fig=fig)


@H.kind("modelling", 2, [(3, 4, 50), (2, 3, 20), (5, 4, 25)])
def _(a, b, t):
    x, y = a * 100 // t, b * 100 // t
    v = x * y
    return P(f"${a}$ м өргөн, ${b}$ м урт угаалгын өрөөний шалыг ${t}$ см талтай квадрат хавтангаар бүрнэ. Хэдэн хавтан хэрэгтэй вэ?" if a < b else f"${b}$ м өргөн, ${a}$ м урт гал тогооны шалыг ${t}$ см талтай квадрат хавтангаар бүрнэ. Хэдэн хавтан хэрэгтэй вэ?", f"A bathroom floor ${a}$ m wide and ${b}$ m long is covered with square tiles of side ${t}$ cm. How many tiles are needed?" if a < b else f"A kitchen floor ${b}$ m wide and ${a}$ m long is covered with square tiles of side ${t}$ cm. How many tiles are needed?", n(v),
             ws((x + y, "wrong-operation", ("Мөр ба баганын тоог үржүүлнэ.", "Multiply the number of rows by the number of columns.")), (Q(a * b * 100, t), "unit-mixed"), (2 * (x + y), "perimeter-for-area"), (a * b, "unit-mixed", ("Энэ нь шалны талбай м²-ээр.", "That is the area of the floor in m²."))),
             (f"${a}$ м $= {a*100}$ см, ${b}$ м $= {b*100}$ см. ${a*100} \\div {t} = {x}$, ${b*100} \\div {t} = {y}$. ${x} \\cdot {y} = {v}$ хавтан.", f"${a}$ m $= {a*100}$ cm and ${b}$ m $= {b*100}$ cm. ${a*100} \\div {t} = {x}$, ${b*100} \\div {t} = {y}$. ${x} \\cdot {y} = {v}$ tiles."),
             ("Тал бүрийн дагуу хэдэн хавтан багтах вэ?", "How many tiles fit along each side?"), [eq(f"Rational({a}*100*{b}*100, {t}**2)", v)])


@H.kind("find-the-mistake", 2, [(3, 2, 50), (4, 2, 25), (5, 3, 40)])
def _(a, b, c):
    v = Q(a * b * c, 100)
    return P(f"Элсний хайрцаг ${a}$ м урт, ${b}$ м өргөн, ${c}$ см гүн. Тэмүүлэн эзэлхүүнийг ${a} \\cdot {b} \\cdot {c} = {a*b*c}$ м³ гэж бодов. Алдааг засаж, зөв эзэлхүүнийг м³-ээр бичээрэй.", f"A sandbox is ${a}$ m long, ${b}$ m wide and ${c}$ cm deep. Temuulen worked out its volume as ${a} \\cdot {b} \\cdot {c} = {a*b*c}$ m³. Correct the mistake and write the right volume in m³.", n(v),
             ws((v * 10, "unit-mixed", (f"${c}$ см-ийг метр болгохдоо $100$-д хуваана.", f"To change ${c}$ cm to metres, divide by $100$.")), (a * b, "two-of-three"), (v / 10, "unit-mixed", (f"${c}$ см-ийг метр болгохдоо $100$-д хуваана.", f"To change ${c}$ cm to metres, divide by $100$.")), (a + b + Q(c, 100), "wrong-operation")),
             (f"Гүн нь сантиметрээр байсан: ${c}$ см $= {num(Q(c, 100))}$ м. ${a} \\cdot {b} \\cdot {num(Q(c, 100))} = {num(v)}$ м³.", f"The depth was in centimetres: ${c}$ cm $= {num(Q(c, 100))}$ m. ${a} \\cdot {b} \\cdot {num(Q(c, 100))} = {num(v)}$ m³."),
             ("Гурван хэмжээс бүгд нэг нэгжээр байна уу?", "Are all three measures in the same unit?"), [eq(f"{a}*{b}*Rational({c},100)", v)])


@H.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    st = pick(i, ("Ирмэг нь $6$ см кубын гадаргуу $216$ см², эзэлхүүн $216$ см³. Дөлгөөн «Гадаргуу нь эзэлхүүнтэйгээ тэнцүү» гэв. Тэр зөв үү? Шалтгааныг бичээрэй.", "A cube with an edge of $6$ cm has a surface of $216$ cm² and a volume of $216$ cm³. Dulguun says, “Its surface equals its volume.” Is he right? Give the reason."),
              ("Тал нь $4$ см квадратын периметр $16$ см, талбай $16$ см². Мишээл «Периметр нь талбайтайгаа тэнцүү» гэв. Тэр зөв үү? Шалтгааныг бичээрэй.", "A square with a side of $4$ cm has a perimeter of $16$ cm and an area of $16$ cm². Misheel says, “Its perimeter equals its area.” Is she right? Give the reason."),
              ("$6$ м ба $3$ м талтай өрөөний периметр $18$ м, талбай $18$ м². Билгүүн «Тоо нь адилхан тул периметр, талбай хоёр адилхан» гэв. Тэр зөв үү? Шалтгааныг бичээрэй.", "A room of $6$ m by $3$ m has a perimeter of $18$ m and an area of $18$ m². Bilguun says, “The perimeter and the area are the same, because the numbers are equal.” Is he right? Give the reason."))
    why = pick(i, ("Гадаргуу нь бүрэх талбай, эзэлхүүн нь дүүргэх зай. см² ба см³-ийг жишиж болохгүй.", "A surface is something to cover and a volume is a space to fill. cm² and cm³ cannot be compared."), ("Периметр нь урт, талбай нь бүрэх гадаргуу. см ба см²-ийг жишиж болохгүй.", "A perimeter is a length and an area is a surface to cover. cm and cm² cannot be compared."), ("Периметр нь урт, талбай нь бүрэх гадаргуу. м ба м²-ийг жишиж болохгүй.", "A perimeter is a length and an area is a surface to cover. m and m² cannot be compared."))
    return P(*st, ("Үгүй, нэгж нь өөр", "No, the units are different"), [(("Тийм, тоо нь адилхан", "Yes, the numbers are equal"), "wrong-idea", ("Тоо нь адилхан ч юуг хэмжиж байгаа нь өөр.", "The numbers match, but they measure different things.")), (("Тийм, үргэлж тэнцүү байдаг", "Yes, they are always equal"), "wrong-idea", ("Өөр хэмжээтэй дүрс дээр шалгаарай.", "Try another size.")), (("Тийм, нэгж хамаагүй", "Yes, units do not matter"), "wrong-idea", ("Нэгж нь юуг хэмжсэнийг хэлдэг.", "The unit tells what was measured."))],
             why, ("Хоёр тооны ард байгаа нэгжийг хараарай.", "Look at the units after the two numbers."), None)


@H.kind("compare", 3, [((20, 30, 24), (25, 20, 25), (30, 30, 27)), ((25, 40, 35), (20, 35, 21), (30, 20, 24)), ((40, 20, 36), (25, 24, 30), (35, 20, 28))])
def _(*t):
    u = [Q(p * 1000000, a * b) for a, b, p in t]
    k = u.index(min(u))
    v = u[k]
    tb = lambda h: table(h, [[f"${L}$", f"${a}$", f"${b}$", f"${p}$"] for L, (a, b, p) in zip("KLM", t)])
    s = lambda j, x: f"${'KLM'[j]}$: ${big(t[j][2]*1000000)} \\div {t[j][0]*t[j][1]} = {big(u[j])}$ {x}"
    return P("Гурван газар зарагдаж байна. Метр квадратын үнэ нь хамгийн бага газрын $1$ м² хэдэн төгрөг вэ?" + tb(["Газар", "Урт, м", "Өргөн, м", "Үнэ, сая ₮"]), "Three plots of land are for sale. How many tugriks does $1$ m² cost on the plot with the lowest price per square metre?" + tb(["Plot", "Length, m", "Width, m", "Price, million ₮"]), n(v),
             ws(*[(u[j], "other-one", ("Өөр газрын $1$ м² үүнээс хямд.", "$1$ m² of another plot is cheaper.")) for j in range(3) if j != k], (v / 10, "arith", ("Тэгийн тоог шалгаарай.", "Check the number of zeros.")), (v * 10, "arith", ("Тэгийн тоог шалгаарай.", "Check the number of zeros."))),
             ("; ".join(s(j, "₮") for j in range(3)) + ".",) * 2, ("Газар бүрийн талбайг олж, үнийг талбайд нь хуваагаарай.", "Find the area of each plot and divide the price by it."),
             [eq(f"Min({', '.join(f'Rational({p*1000000},{a*b})' for a, b, p in t)})", v)])


@H.kind("open", 3, [(20, 0), (26, 1), (34, 2)])
def _(p, i):
    s = p // 2
    a = s // 2
    b = s - a
    v = a * b
    st = pick(i, (f"Сандаг ${p}$ м тороор тахианы тэгш өнцөгт хашаа хийнэ. Талууд нь метрээр бүхэл тоо. Хашааны талбай хамгийн ихдээ хэдэн м² байх вэ?", f"Sandag uses ${p}$ m of wire fence for a rectangular hen yard. The sides are whole numbers of metres. What is the largest possible area in m²?"),
              (f"Периметр нь ${p}$ см, талууд нь сантиметрээр бүхэл тоо байх тэгш өнцөгтүүдийн хамгийн том талбай хэдэн см² вэ?", f"Rectangles with a perimeter of ${p}$ cm have sides that are whole numbers of centimetres. What is the largest possible area in cm²?"),
              (f"${p}$ дм урт туузаар тэгш өнцөгт хүрээ хийнэ. Талууд нь дециметрээр бүхэл тоо. Хүрээн доторх талбай хамгийн ихдээ хэдэн дм² байх вэ?", f"A strip ${p}$ dm long is bent into a rectangular frame. The sides are whole numbers of decimetres. What is the largest possible area inside it in dm²?"))
    return P(*st, n(v), ws(((a - 1) * (b + 1), "wrong-idea", ("Үүнээс том талбай гаргаж болно. Талуудыг илүү ойр болгоорой.", "A larger area is possible. Make the sides closer in length.")), (s - 1, "wrong-idea", ("Урт нарийн тэгш өнцөгт бага талбайтай.", "A long thin rectangle has a small area.")), ((p // 2) ** 2, "wrong-idea", ("Периметр нь хэтэрч байна.", "The perimeter would be too large.")), ((a - 2) * (b + 2), "wrong-idea", ("Үүнээс том талбай гаргаж болно. Талуудыг илүү ойр болгоорой.", "A larger area is possible. Make the sides closer in length."))),
             (f"Урт ба өргөний нийлбэр ${s}$. Талууд хоорондоо хамгийн ойр үед талбай хамгийн том: ${a} \\cdot {b} = {v}$.", f"Length and width add up to ${s}$. The area is largest when they are as close as possible: ${a} \\cdot {b} = {v}$."),
             (f"Нийлбэр нь ${s}$ байх хоёр тоо олж, үржвэрүүдийг нь жишээрэй.", f"Find pairs of numbers that add up to ${s}$ and compare their products."), [eq(f"Max({', '.join(f'{j}*{s-j}' for j in range(1, s))})", v)])


@H.kind("modelling", 3, [(30, 20, 2), (25, 20, 3), (40, 30, Q(3, 2))])
def _(a, b, r):
    r = Q(r)
    v = a * b * r
    return P(f"Ёроол нь ${a}$ см ба ${b}$ см талтай, хагас дүүрэн аквариумд чулуу хийхэд чулуу бүрэн живж, усны түвшин ${num(r)}$ см-ээр дээшлэв. Чулууны эзэлхүүн хэдэн см³ вэ?", f"An aquarium with a bottom of ${a}$ cm by ${b}$ cm is half full. A stone is put in, it is completely under water and the water rises by ${num(r)}$ cm. What is the volume of the stone in cm³?", n(v),
             ws((a * b, "two-of-three", ("Энэ нь ёроолын талбай.", "That is the area of the bottom.")), (Q(v, 2), "wrong-idea", ("Аквариум хагас дүүрэн байсан нь хариунд нөлөөлөхгүй.", "It does not matter that the aquarium was half full.")), (2 * (a + b) * r, "perimeter-for-area", ("Уртуудыг нэмжээ. Эзэлхүүнийг олохдоо гурван хэмжээсийг үржүүлнэ.", "The lengths were added. A volume comes from multiplying the three measures.")), (v * 2, "arith"), (v + 100, "arith")),
             (f"Дээшилсэн усны хэсэг чулуутай ижил эзэлхүүнтэй: ${a} \\cdot {b} \\cdot {num(r)} = {num(v)}$ см³.", f"The layer of raised water has the same volume as the stone: ${a} \\cdot {b} \\cdot {num(r)} = {num(v)}$ cm³."),
             ("Дээшилсэн ус ямар хэмжээтэй хайрцаг үүсгэх вэ?", "What are the measures of the box made by the raised water?"), [eq(f"{a}*{b}*Rational({r.p},{r.q})", v)])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Яарах хэрэггүй. Зураг зурж, хэсэгчлэн бодоорой.", "Take your time. Make a sketch and work part by part."),
         ("Талбай, эзэлхүүний санааг шинэ нөхцөлд хэрэглэх.", "Use ideas about area and volume in new situations."),
         ("Хялбар тохиолдлоос эхэлж, зүй тогтлыг нь хайна.", "Start with a simple case and look for a pattern."))


@X.kind("figure", 4, [(3,), (4,), (5,)])
def _(k):
    v = 12 * (k - 2)
    chk = sum(1 for p in product(range(k), repeat=3) if sum(c in (0, k - 1) for c in p) == 2)
    assert chk == v
    return P(f"Том кубыг бүх талаас нь будаад, зурагт үзүүлснээр ${k**3}$ ижил жижиг куб болгон хөрөөдөв. Яг хоёр талс нь будагтай хэдэн жижиг куб байх вэ?", f"A large cube is painted on all sides and then sawn into ${k**3}$ equal small cubes as shown. How many small cubes have exactly two painted faces?", n(v),
             ws((12 * k, "part-doubled", ("Булангийн кубууд гурван талсаараа будагтай.", "The corner cubes have three painted faces.")), (8, "other-one", ("Эдгээр нь гурван талс нь будагтай булангийн кубууд.", "Those are the corner cubes with three painted faces.")), (6 * (k - 2) ** 2, "other-one", ("Эдгээр нь нэг талс нь будагтай кубууд.", "Those are the cubes with one painted face.")), (v + 8, "part-doubled", ("Булангийн кубыг хасна.", "Leave the corner cubes out.")), (12 * (k - 1), "part-doubled")),
             (f"Ийм куб ирмэгийн дагуу байрлана, гэхдээ буланд байхгүй. Нэг ирмэг дээр ${k} - 2 = {k-2}$, нийт $12$ ирмэг: $12 \\cdot {k-2} = {v}$.", f"These cubes lie along the edges but not at the corners. There are ${k} - 2 = {k-2}$ on each of the $12$ edges: $12 \\cdot {k-2} = {v}$."),
             ("Том кубын хаана байсан жижиг куб яг хоёр талсаараа будагдах вэ?", "Where in the large cube does a small cube get exactly two painted faces?"), [eq(f"{k}**3 - ({k}-2)**3 - 6*({k}-2)**2 - 8", v)], fig=cubes(k, k, k))


@X.kind("reverse", 4, [(3, 4, 5), (2, 3, 5), (2, 4, 6)])
def _(a, b, c):
    x, y, z = a * b, a * c, b * c
    return P(f"Хайрцгийн ирмэгүүд сантиметрээр бүхэл тоо. Гурван өөр талсынх нь талбай ${x}$ см², ${y}$ см², ${z}$ см². Хайрцгийн эзэлхүүн хэдэн см³ вэ?", f"The edges of a box are whole numbers of centimetres. Three different faces have areas ${x}$ cm², ${y}$ cm² and ${z}$ cm². What is the volume of the box in cm³?", n(a * b * c),
             ws((x + y + z, "wrong-operation", ("Энэ нь гурван талсын талбайн нийлбэр.", "That is the sum of the three areas.")), (2 * (x + y + z), "volume-for-surface", ("Энэ нь гадаргуугийн талбай.", "That is the surface area.")), (a + b + c, "wrong-operation"), (x * y, "wrong-operation", ("Нэг ирмэгийг хоёр удаа үржүүлжээ.", "One edge was multiplied in twice."))),
             (f"${a} \\cdot {b} = {x}$, ${a} \\cdot {c} = {y}$, ${b} \\cdot {c} = {z}$ тул ирмэгүүд ${a}$, ${b}$, ${c}$ см. ${a} \\cdot {b} \\cdot {c} = {a*b*c}$ см³.", f"${a} \\cdot {b} = {x}$, ${a} \\cdot {c} = {y}$ and ${b} \\cdot {c} = {z}$, so the edges are ${a}$, ${b}$ and ${c}$ cm. ${a} \\cdot {b} \\cdot {c} = {a*b*c}$ cm³."),
             (f"${x}$ ба ${y}$ талбайтай талсууд нэг ерөнхий ирмэгтэй.", f"The faces with areas ${x}$ and ${y}$ share an edge."), [f"Eq(({a}*{b}*{c})**2, {x}*{y}*{z})"])


@X.kind("figure", 4, [(20, 14, 3), (16, 12, 2), (18, 15, 4)])
def _(w, h, c):
    a, b = w - 2 * c, h - 2 * c
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h)}
    objs = ring("a", "b", "c", "d", labels={"a": w, "d": h})
    for i, (x, y, sx, sy) in enumerate(((0, 0, 1, 1), (w, 0, -1, 1), (w, h, -1, -1), (0, h, 1, -1))):
        pts.update({f"p{i}": (x + sx * c, y), f"q{i}": (x + sx * c, y + sy * c), f"r{i}": (x, y + sy * c)})
        objs += [seg(f"p{i}", f"q{i}", dashed=True), seg(f"q{i}", f"r{i}", dashed=True)]
    objs.append(seg("b", "r1", c))
    return P(f"Тэгш өнцөгт цаасны дөрвөн булангаас ${c}$ см талтай квадрат хайчилж аваад, үлдсэнийг эвхэж таггүй хайрцаг хийв. Хайрцгийн эзэлхүүн хэдэн см³ вэ? {CM[0]}", f"A square of side ${c}$ cm is cut from each corner of a rectangular sheet and the rest is folded into a box with no lid. What is the volume of the box in cm³? {CM[1]}", n(a * b * c),
             ws((w * h * c, "wrong-length", ("Хайрцгийн ёроол цааснаас жижиг.", "The bottom of the box is smaller than the sheet.")), ((w - c) * (h - c) * c, "part-missed", ("Квадратыг хоёр талаас нь хайчилсан.", "A square was cut off at both ends.")), (w * h - 4 * c * c, "volume-for-surface", ("Энэ нь үлдсэн цаасны талбай.", "That is the area of the paper that is left.")), (a * b, "two-of-three")),
             (f"Ёроол: ${w} - 2 \\cdot {c} = {a}$, ${h} - 2 \\cdot {c} = {b}$ см. Өндөр ${c}$ см. ${a} \\cdot {b} \\cdot {c} = {a*b*c}$ см³.", f"The bottom is ${w} - 2 \\cdot {c} = {a}$ by ${h} - 2 \\cdot {c} = {b}$ cm and the height is ${c}$ cm. ${a} \\cdot {b} \\cdot {c} = {a*b*c}$ cm³."),
             ("Эвхсэний дараа хайрцгийн өндөр хэд байх вэ?", "How high is the box after folding?"), [eq(f"({w}-2*{c})*({h}-2*{c})*{c}", a * b * c)], fig=geo(pts, objs))


@X.kind("figure", 5, [(10, 6, 4, 2), (12, 8, 5, 3), (14, 10, 6, 4)])
def _(w, h, x, y):
    lo, rg, up, lf = Q(w * y, 2), Q(h * (w - x), 2), Q(w * (h - y), 2), Q(h * x, 2)
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "P": (x, y)}
    fig = geo(pts, ring("A", "B", "C", "D") + [seg("P", i) for i in "ABCD"], show="ABCDP")
    return P(f"$ABCD$ тэгш өнцөгт дотор $P$ цэг авч, оройнуудтай нь холбов. $ABP$, $BCP$, $CDP$ гурвалжны талбай ${num(lo)}$, ${num(rg)}$, ${num(up)}$ см². $DAP$ гурвалжны талбай хэдэн см² вэ?", f"A point $P$ inside the rectangle $ABCD$ is joined to the corners. The triangles $ABP$, $BCP$ and $CDP$ have areas ${num(lo)}$, ${num(rg)}$ and ${num(up)}$ cm². What is the area of the triangle $DAP$ in cm²?", n(lf),
             ws((lo, "wrong-idea", ("Зэргэлдээ гурвалжнууд тэнцүү байх албагүй.", "Triangles next to each other need not be equal.")), (rg, "wrong-idea", ("$P$ цэг яг голд байгаагүй.", "$P$ is not in the middle.")), (abs(up - lo), "wrong-idea"), (lo + rg - up if lo + rg - up != lf else lf + 2, "wrong-idea", ("Эсрэг талын хос гурвалжнуудыг нэмнэ.", "Add the triangles in opposite pairs.")), (lf + 4, "arith")),
             (f"$ABP$ ба $CDP$ гурвалжны өндрүүд нийлээд тэгш өнцөгтийн өндөр болно. Иймд хоёулаа нийлээд тэгш өнцөгтийн хагас: ${num(lo)} + {num(up)} = {num(lo+up)}$. Нөгөө хос ч мөн хагас: ${num(lo+up)} - {num(rg)} = {num(lf)}$ см².", f"The heights of $ABP$ and $CDP$ add up to the height of the rectangle, so together they are half of it: ${num(lo)} + {num(up)} = {num(lo+up)}$. The other pair is the other half: ${num(lo+up)} - {num(rg)} = {num(lf)}$ cm²."),
             ("Эсрэг талын хоёр гурвалжны талбай нийлээд тэгш өнцөгтийн талбайн ямар хэсэг болох вэ?", "What fraction of the rectangle do two opposite triangles make?"), [eq(f"{lo} + {up} - {rg}", lf), eq(f"Rational({h}*{x},2)", lf)], fig=fig)


PARTS = [A, B, C, D, E, FF, G, H, X]
