# -*- coding: utf-8 -*-
"""Grade 7 · Geometry: scale, angles, triangles, circles, composite figures, prisms.

Skill: turn a drawing with measures on it into one correct calculation: a scale,
an angle equation, a triangle test, a circle formula, or a sum of simple parts.
What goes wrong: the scale factor used once on an area, vertical angles added to
180, the wrong pair of sides tested, diameter put in for the radius,
circumference and area swapped, the straight edge or a hidden face left out.
Can do it: read an unfamiliar figure, split it into known parts, and find a
length, area or volume in the units asked for.

Circle figures are many-sided paths on a square grid (one side for every 5
degrees), because neither drawing component has a circle object yet.
"""
from itertools import combinations
from math import cos, radians, sin, sqrt, tan

from bank_kit import WHY, P, Part, W, plane
from sympy import Rational as Q

UNIT, PREFIX = "geometry-scale-and-circles", "g7-ge"
TITLE = ("Геометр: масштаб, өнцөг ба тойрог", "Geometry: Scale, Angles & Circles")
BLURB = ("Масштабтай зураг, өнцгүүдийн хамаарал, гурвалжин байгуулах нөхцөл, тойргийн урт, дугуйн талбай, нийлмэл дүрс, призмийн эзэлхүүн ба гадаргуу.",
         "Scale drawings, angle relationships, possible triangles, circumference, area of a circle, composite figures, and the volume and surface of prisms.")
MASTERY = {
    "skill": ("Зураг дээрх хэмжээсийг уншиж, масштаб, өнцгийн хамаарал, тойргийн томьёо, эсвэл хэсэгчлэн хуваах аргаар тооцоолно.",
              "Read the measures on a drawing and calculate with a scale, an angle relationship, a circle formula or by splitting into parts."),
    "mistakes": [
        ("Талбайг бодохдоо масштабын коэффициентээр ганц удаа үржүүлэх.", "Using the scale factor only once for an area."),
        ("Босоо өнцгүүдийг тэнцүүлэхийн оронд нийлбэрийг нь $180^\\circ$ гэж авах.", "Adding vertical angles to $180^\\circ$ instead of setting them equal."),
        ("Гурвалжны хамгийн урт талыг бус, өөр талыг шалгах.", "Testing a side of the triangle that is not the longest."),
        ("Радиусын оронд диаметрийг орлуулах.", "Putting the diameter in place of the radius."),
        ("Тойргийн урт ба дугуйн талбайн томьёог солих.", "Swapping the formulas for circumference and area."),
        ("Нийлмэл дүрс ба призмийн нэг хэсгийг орхих.", "Leaving out one part of a composite figure or prism."),
    ],
    "canDo": ("Шинэ зургийг мэддэг дүрсүүдэд хувааж, урт, талбай эсвэл эзэлхүүнийг асуусан нэгжээр нь олно.",
              "Split an unfamiliar figure into known shapes and find a length, area or volume in the units asked for."),
}
WHY.update({
    "unit-conversion": ("Нэгж буруу шилжүүлжээ: $1$ м $= 100$ см, $1$ км $= 100\\,000$ см.", "The units are converted wrongly: $1$ m $= 100$ cm and $1$ km $= 100\\,000$ cm."),
    "scale-inverted": ("Үржүүлэх, хуваахыг сольжээ. Бодит урт нь зураг дээрхээсээ их.", "Multiplying and dividing are swapped. The real length is larger than the drawn one."),
    "scale-added": ("Масштабаар үржүүлнэ, нэмж хасахгүй.", "A scale multiplies. It does not add or subtract."),
    "area-scaled-once": ("Урт, өргөн хоёул өөрчлөгдөнө. Талбайд коэффициентийн квадратыг хэрэглэнэ.", "Both length and width change. An area uses the square of the factor."),
    "square-not-undone": ("Энэ нь талбайн харьцаа. Уртын харьцаа нь түүний квадрат язгуур.", "That is the ratio of the areas. The ratio of the lengths is its square root."),
    "part-missed": ("Нэг хэсгийг орхижээ.", "One part is left out."),
    "part-doubled": ("Нэг хэсгийг илүү тоолжээ.", "One part is counted too often."),
    "complement-supplement": ("$90^\\circ$ ба $180^\\circ$-ыг сольжээ.", "$90^\\circ$ and $180^\\circ$ are swapped."),
    "equal-not-sum": ("Эдгээр өнцөг тэнцүү биш, нийлбэрийг нь ашиглана.", "These angles are not equal. Use their sum."),
    "sum-not-equal": ("Босоо өнцгүүд тэнцүү, нийлбэр нь $180^\\circ$ байх албагүй.", "Vertical angles are equal. Their sum need not be $180^\\circ$."),
    "found-x-only": ("Энэ нь $x$. Өнцгийг олохын тулд орлуулах үлджээ.", "That is $x$. It still has to be substituted to find the angle."),
    "other-angle": ("Энэ нь өөр өнцгийн хэмжээ.", "That is the size of a different angle."),
    "arithmetic": ("Нэмэх, хасах үйлдлээ шалгаарай.", "Check the adding and subtracting."),
    "wrong-sides": ("Хамгийн богино хоёр талыг нэмж, хамгийн урттай нь жишнэ.", "Add the two shortest sides and compare with the longest."),
    "equality-allowed": ("Нийлбэр нь тэнцүү бол гурвалжин биш, хэрчим болно.", "If the sum is equal, the figure is a flat segment, not a triangle."),
    "diameter-for-radius": ("Радиус ба диаметрийг сольжээ: $d = 2r$.", "Radius and diameter are swapped: $d = 2r$."),
    "area-for-circumference": ("Урт ба талбайн томьёог сольжээ: урт $2\\pi r$, талбай $\\pi r^2$.", "The two formulas are swapped: length $2\\pi r$, area $\\pi r^2$."),
    "square-forgotten": ("Радиусыг квадрат зэрэгт дэвшүүлээгүй байна.", "The radius was not squared."),
    "straight-edge-missed": ("Хүрээний шулуун хэсгийг орхижээ.", "The straight part of the boundary is left out."),
    "whole-circle": ("Бүтэн тойргийг авчээ. Зөвхөн зурсан хэсгийг тооцно.", "The whole circle was taken. Count only the part that is drawn."),
    "added-not-subtracted": ("Хасах хэсгийг нэмжээ.", "The part to be removed was added."),
    "half-forgotten": ("Гурвалжны талбайд $\\frac{1}{2}$-ийг орхижээ.", "The $\\frac{1}{2}$ for the triangle is missing."),
    "volume-for-surface": ("Энэ нь эзэлхүүн. Гадаргуу гэдэг нь бүх талсын талбайн нийлбэр.", "That is the volume. The surface is the sum of the areas of all faces."),
    "faces-once": ("Талсууд хос хосоороо байгааг тооцоогүй байна.", "The faces come in equal pairs, but each was counted once."),
    "wrong-face": ("Огтлолын хавтгай өөр талстай параллель.", "The cut is parallel to a different face."),
    "wrong-reason": ("Энэ нь алдааны шалтгаан биш.", "That is not the mistake."),
    "wrong-idea": ("Нөхцөлөө дахин уншаад, зураг зурж шалгаарай.", "Read the condition again and check it with a sketch."),
})


# ------------------------------------------------------------- numbers
def num(v):
    """An exact decimal where there is one, else a fraction."""
    v = Q(str(v))
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    if q != 1:
        return ("-" if v < 0 else "") + "\\frac{%s}{%s}" % (abs(v.p), v.q)
    if v.q == 1:
        s = f"{abs(v.p):,}".replace(",", "\\,") if abs(v.p) >= 10000 else str(abs(v.p))
        return ("-" if v < 0 else "") + s
    return f"{float(v):.6f}".rstrip("0")


def n(v):
    return f"${num(v)}$"


def pi(v):
    v = Q(str(v))
    return "\\pi" if v == 1 else num(v) + "\\pi"


def np(v):
    return f"${pi(v)}$"


def tx(a, b=0):
    """ax + b for a figure label or a formula."""
    s = "x" if a == 1 else f"{a}x"
    return s if not b else f"{s} {'+' if b > 0 else '-'} {abs(b)}"


def lx(a, b=0):
    """The same expression as an angle label, set tight so that it fits its angle."""
    return f"({tx(a, b).replace(' ', '').replace('-', '\u2212')})°" if b else f"{tx(a)}°"


# ------------------------------------------------------------- figures
def r4(v):
    return round(float(v), 4)


def geo(pts, objs, show=(), height=180, size=9.0, weight=()):
    """pts {id: (x, y)} in the problem's own units, shrunk evenly to fit. Only `show` gets letters.
    weight: ids repeated so that side labels are pushed the other way (a side in a notch)."""
    xs, ys = [p[0] for p in pts.values()], [p[1] for p in pts.values()]
    k = size / max(max(xs) - min(xs), max(ys) - min(ys))
    points = [{"id": i, "x": r4(x * k), "y": r4(y * k)} for i, (x, y) in pts.items()]
    points += [{"id": f"w{j}", "x": r4(pts[i][0] * k), "y": r4(pts[i][1] * k)} for j, i in enumerate(weight)]
    return {"mode": "geo", "geo": {"points": points, "hidePoints": [p["id"] for p in points if p["id"] not in show], "height": height, "objects": objs}}


def seg(a, b, label=None, **kw):
    return {"kind": "segment", "from": a, "to": b, **({"label": str(label)} if label is not None else {}), **kw}


def ang(at, a, b, label=None):
    return {"kind": "angle", "at": at, "from": a, "to": b, **({"label": label} if label else {"right": True})}


def rays(dirs, angles, show=(), height=170):
    """Rays from O. dirs {id: degrees}; angles [(a, b, label or None for a right angle)]."""
    pts = {"O": (0, 0), **{i: (5 * cos(radians(d)), 5 * sin(radians(d))) for i, d in dirs.items()}}
    return geo(pts, [seg("O", i) for i in dirs] + [ang("O", *a) for a in angles], show=show, height=height, size=8)


def tri_angles(A, B, w=8):
    """Corners of a triangle with angles A and B at the ends of a base of length w."""
    x = w * tan(radians(B)) / (tan(radians(A)) + tan(radians(B))) if 90 not in (A, B) else (0 if A == 90 else w)
    y = x * tan(radians(A)) if A != 90 else w * tan(radians(B))
    return {"A": (0, 0), "B": (w, 0), "C": (x, y)}


def circ(cx, cy, r, a0=0, a1=360):
    """An arc as a path, one side for every 5 degrees."""
    k = max(1, round(abs(a1 - a0) / 5))
    return [(round(cx + r * cos(radians(a0 + (a1 - a0) * i / k)), 3), round(cy + r * sin(radians(a0 + (a1 - a0) * i / k)), 3)) for i in range(k + 1)]


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]


def grid(x, y, paths, points=()):
    """Squared paper: lengths are read by counting squares."""
    return plane(x=(0, x), y=(0, y), paths=paths, points=list(points), bare=True)


def solid(w, h, d, labels=("", "", ""), extra=None, front="box"):
    """A box (or a right-triangle prism) in the usual oblique view: front face true, depth at half length."""
    s = d * 0.5 * sqrt(0.5)
    if front == "box":
        pts = {"a": (0, 0), "b": (w, 0), "c": (w, h), "d": (0, h), "e": (s, s), "f": (w + s, s), "g": (w + s, h + s), "h": (s, h + s)}
        objs = [seg("a", "b", labels[0]), seg("b", "c"), seg("c", "d"), seg("d", "a", labels[1]), seg("b", "f", labels[2]), seg("f", "g"), seg("c", "g"), seg("g", "h"), seg("d", "h"),
                seg("a", "e", dashed=True), seg("e", "f", dashed=True), seg("e", "h", dashed=True)]
    else:
        pts = {"a": (0, 0), "b": (w, 0), "c": (0, h), "e": (s, s), "f": (w + s, s), "g": (s, h + s)}
        objs = [seg("a", "b", labels[0]), seg("b", "c"), seg("c", "a", labels[1]), seg("b", "f", labels[2]), seg("f", "g"), seg("c", "g"),
                seg("a", "e", dashed=True), seg("e", "f", dashed=True), seg("e", "g", dashed=True), ang("a", "b", "c")]
    if extra:
        cut = {"base": [(0, h / 2), (w, h / 2), (w + s, h / 2 + s), (s, h / 2 + s)], "front": [(s / 2, s / 2), (w + s / 2, s / 2), (w + s / 2, h + s / 2), (s / 2, h + s / 2)],
               "side": [(w / 2, 0), (w / 2 + s, s), (w / 2 + s, h + s), (w / 2, h)]}[extra]
        pts.update({f"p{i}": p for i, p in enumerate(cut)})
        objs += [seg(f"p{i}", f"p{(i + 1) % 4}", color="accent") for i in range(4)]
    return geo(pts, [{k: v for k, v in o.items() if not (k == "label" and v == "")} for o in objs], height=190)


EQUATE = ("Босоо өнцгүүдийг нэмэхгүй, хооронд нь тэнцүүлнэ.", "Do not add vertical angles. Set them equal.")
MULDIV = ("Үржүүлэх, хуваах үйлдлээ шалгаарай.", "Check your multiplication and division.")
CASE = ("Боломжит тохиолдол орхижээ. Бүгдийг нь дарааллаар нь шалгаарай.", "A possible case is left out. Test them all in order.")
ONE_ANGLE = ("Нэг өнцгийг хасаагүй байна.", "One angle was not subtracted.")
CELL = ("Торны нэг нүдний тал", "The side of one grid square")

# ---------------------------------------------------------------- A
A = Part("A", 1, ("Масштаб ба урт", "Scale and length"),
         ("Зураг дээрх уртаас бодит уртыг, бодит уртаас зураг дээрхийг олоорой.", "Go from the drawing to the real length and back."),
         ("Масштаб ашиглан урт олох, масштабыг өөрийг нь тодорхойлох.", "Find lengths from a scale, and find the scale itself."),
         ("$1:n$ масштабтай зурагт $1$ см нь бодит $n$ см. Эцэст нь нэгжээ шилжүүлнэ.", "At a scale of $1:n$, $1$ cm on the drawing is $n$ cm in reality. Convert the units at the end."))


@A.kind("direct", 1, [(7, 200), (12, 50), (9, 300)])
def _(a, k):
    v = Q(a * k, 100)
    return P(f"$1:{k}$ масштабтай план дээр байшингийн урт ${a}$ см. Бодит урт нь хэдэн метр вэ?", f"On a plan with scale $1:{k}$ a building is ${a}$ cm long. How many metres long is the real building?",
             n(v), [(n(a * k), "unit-conversion"), (n(v * 10), "unit-conversion"), (n(Q(k, a) if k % a == 0 else a + k), "scale-added" if k % a else "scale-inverted"), (n(v / 10), "unit-conversion")],
             (f"${a} \\cdot {k} = {num(a*k)}$ см, энэ нь ${num(v)}$ м.", f"${a} \\cdot {k} = {num(a*k)}$ cm, which is ${num(v)}$ m."),
             (f"План дээрх $1$ см бодит байдалд хэдэн сантиметр вэ?", "How many real centimetres does $1$ cm on the plan stand for?"), [f"Eq(Rational({a}*{k}, 100), Rational('{v}'))"])


@A.kind("reverse", 1, [(24, 400), (35, 500), (18, 200)])
def _(m, k):
    v = Q(m * 100, k)
    return P(f"Хашааны бодит урт ${m}$ м. $1:{k}$ масштабтай план дээр хашааг хэдэн сантиметр урт зурах вэ?", f"A yard is ${m}$ m long. How many centimetres long is it on a plan with scale $1:{k}$?",
             n(v), [(n(Q(m * k, 100)), "scale-inverted", ("Үржүүлэх биш, хуваана. План дээрх урт бодит уртаас бага.", "Divide, do not multiply. The length on the plan is smaller than the real one.")), (n(v * 10), "unit-conversion"), (n(v / 10), "unit-conversion"), (n(v + 1), "arithmetic")],
             (f"${m}$ м $= {num(m*100)}$ см. ${num(m*100)} \\div {k} = {num(v)}$ см.", f"${m}$ m $= {num(m*100)}$ cm. ${num(m*100)} \\div {k} = {num(v)}$ cm."),
             ("Эхлээд метрийг сантиметр болгоорой.", "Change the metres to centimetres first."), [f"Eq(Rational({m}*100, {k}), {v})"])


@A.kind("figure", 2, [([(1, 1), (1, 5), (7, 5)], 200), ([(1, 6), (4, 6), (4, 2), (8, 2)], 500), ([(2, 1), (7, 1), (7, 4), (5, 4)], 300)])
def _(path, u):
    c = sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(path, path[1:]))
    first = abs(path[0][0] - path[1][0]) + abs(path[0][1] - path[1][1])
    v = Q(c * u, 1000)
    return P(f"Газрын зураг дээр $A$ гэрээс $B$ сургууль хүрэх замыг тэмдэглэжээ. {CELL[0]} ${u}$ м. Зам хэдэн километр вэ?", f"The map shows the road from home $A$ to school $B$. {CELL[1]} is ${u}$ m. How many kilometres long is the road?",
             n(v), [(n(Q((c - first) * u, 1000)), "part-missed"), (n(v * 10), "unit-conversion"), (n(Q((c + 1) * u, 1000)), "arithmetic", ("Нүдний талыг дахин тоолоорой.", "Count the sides of the squares again.")), (n(c), "scale-added", ("Энэ нь нүдний тоо. Масштабаа хэрэглээгүй байна.", "That is the number of squares. The scale was not used."))],
             (f"Замын урт нүдний ${c}$ талтай тэнцүү: ${c} \\cdot {u} = {num(c*u)}$ м $= {num(v)}$ км.", f"The road is ${c}$ square sides long: ${c} \\cdot {u} = {num(c*u)}$ m $= {num(v)}$ km."),
             ("Замын шулуун хэсэг бүрийг тоолоод нэмээрэй.", "Count each straight part of the road and add."), ["Eq((%s)*%d, 1000*Rational('%s'))" % (" + ".join(f"Abs({q[0]-p[0]}) + Abs({q[1]-p[1]})" for p, q in zip(path, path[1:])), u, v)],
             fig=grid(9, 7, [path], [(*path[0], "A"), (*path[-1], "B")]))


@A.kind("reverse", 2, [(5, 20), (8, 12), (6, 45)])
def _(c, m):
    k = Q(m * 100, c)
    return P(f"Бодит ${m}$ м урт зайг зураг дээр ${c}$ см хэрчмээр дүрсэлжээ. Зургийн масштабыг $1:n$ хэлбэрээр бичээрэй.", f"A real distance of ${m}$ m is drawn as ${c}$ cm. Write the scale of the drawing in the form $1:n$.",
             f"$1:{num(k)}$", [(f"$1:{num(k/100)}$", "unit-conversion"), (f"$1:{num(m*100)}$", "part-missed", (f"Энэ нь ${c}$ см-д харгалзах бодит урт. $1$ см-д хэд вэ?", f"That is the real length for ${c}$ cm. How much is it for $1$ cm?")), (f"$1:{num(k/10)}$", "unit-conversion"), (f"$1:{num(m*c)}$", "scale-inverted")],
             (f"${m}$ м $= {num(m*100)}$ см. ${num(m*100)} \\div {c} = {num(k)}$, масштаб нь $1:{num(k)}$.", f"${m}$ m $= {num(m*100)}$ cm. ${num(m*100)} \\div {c} = {num(k)}$, so the scale is $1:{num(k)}$."),
             ("Хоёр уртыг нэг нэгжээр бичээрэй.", "Write both lengths in the same unit."), [f"Eq({c}*{k}, {m}*100)"])


@A.kind("figure", 2, [(8, 6, 3, 2, 150), (9, 7, 4, 3, 200), (10, 6, 6, 3, 50)])
def _(w, h, a, b, k):
    x = w - a
    v = Q(x * k, 100)
    pts = {"p": (0, 0), "q": (w, 0), "r": (w, b), "s": (a, b), "t": (a, h), "u": (0, h)}
    fig = geo(pts, [seg("p", "q", w), seg("q", "r", b), seg("r", "s", "x"), seg("s", "t"), seg("t", "u", a), seg("u", "p", h), *[ang(*t) for t in ("puq", "qpr", "tsu", "utp", "rqs", "srt")]], weight="pppqq")
    return P(f"Өрөөний план $1:{k}$ масштабтай, хэмжээсүүд нь сантиметрээр. $x$ талын бодит урт хэдэн метр вэ?", f"The plan of a room has scale $1:{k}$ and its measures are in centimetres. How many metres long is the real side $x$?",
             n(v), [(n(Q((w - b) * k, 100)), "other-angle", ("$x$-тэй параллель хоёр талыг ашиглана.", "Use the two sides that are parallel to $x$.")), (n(Q(w * k, 100)), "part-missed", (f"Энэ нь ${w}$ см талын бодит урт.", f"That is the real length of the ${w}$ cm side.")), (n(x), "unit-conversion", ("Энэ нь план дээрх урт. Масштабаа хэрэглээрэй.", "That is the length on the plan. Use the scale.")), (n(v * 10), "unit-conversion")],
             (f"План дээр $x = {w} - {a} = {x}$ см. Бодит урт нь ${x} \\cdot {k} = {num(x*k)}$ см $= {num(v)}$ м.", f"On the plan $x = {w} - {a} = {x}$ cm. The real length is ${x} \\cdot {k} = {num(x*k)}$ cm $= {num(v)}$ m."),
             ("$x$-тэй параллель хоёр талыг харьцуулаарай.", "Compare the two sides parallel to $x$."), [f"Eq(Rational(({w} - {a})*{k}, 100), Rational('{v}'))"], fig=fig)


@A.kind("recall", 3, [(6, 4, "0.6"), (9, 6, "2.4"), (10, 4, "1.2")])
def _(m, c, d):
    v = Q(m, c) * Q(d)
    return P(f"План дээр ${m}$ м урт ханыг ${c}$ см урт зуржээ. Тэр план дээр цонхны өргөн ${d}$ см. Цонхны бодит өргөн хэдэн метр вэ?", f"On a plan a wall ${m}$ m long is drawn ${c}$ cm long. On the same plan a window is ${d}$ cm wide. How many metres wide is the real window?",
             n(v), [(n(Q(d) * m), "part-missed", (f"${m}$ м нь $1$ см-д биш, ${c}$ см-д харгалзана.", f"${m}$ m belongs to ${c}$ cm, not to $1$ cm.")), (n(v * 10), "unit-conversion"), (n(m - c + Q(d)), "scale-added"), (n(v / 10), "unit-conversion")],
             (f"$1$ см нь ${m} \\div {c} = {num(Q(m,c))}$ м. Цонх ${d} \\cdot {num(Q(m,c))} = {num(v)}$ м.", f"$1$ cm stands for ${m} \\div {c} = {num(Q(m,c))}$ m. The window is ${d} \\cdot {num(Q(m,c))} = {num(v)}$ m."),
             ("План дээрх $1$ см хэдэн метр вэ?", "How many metres is $1$ cm on the plan?"), [f"Eq(Rational({m}, {c})*Rational('{d}'), Rational('{v}'))"])


@A.kind("modelling", 3, [(3, 75, 8, 80), (2, 60, 9, 90), (4, 50, 12, 60)])
def _(c, km, d, s):
    D = Q(km, c) * d
    t = D / s
    return P(f"Газрын зураг дээр ${c}$ см нь ${km}$ км зайг илэрхийлнэ. Хоёр сумын хоорондох зам зураг дээр ${d}$ см. Цагт ${s}$ км явдаг машин энэ замыг хэдэн цагт туулах вэ?", f"On a map ${c}$ cm stands for ${km}$ km. The road between two towns is ${d}$ cm long on the map. How many hours does the trip take a car travelling ${s}$ km an hour?",
             n(t), [(n(D), "part-missed", ("Энэ нь зай. Хурданд хуваах үлджээ.", "That is the distance. It still has to be divided by the speed.")), (n(Q(km * d, s)), "scale-inverted", (f"${km}$ км нь ${c}$ см-д харгалзана, $1$ см-д биш.", f"${km}$ km belongs to ${c}$ cm, not to $1$ cm.")), (n(t + 1), "arithmetic", MULDIV), (n(Q(D, 100)), "unit-conversion", ("Машины хурдыг ашиглаагүй байна.", "The speed of the car was not used."))],
             (f"$1$ см нь ${km} \\div {c} = {num(Q(km,c))}$ км. Зам ${d} \\cdot {num(Q(km,c))} = {num(D)}$ км. Хугацаа ${num(D)} \\div {s} = {num(t)}$ цаг.", f"$1$ cm is ${km} \\div {c} = {num(Q(km,c))}$ km. The road is ${d} \\cdot {num(Q(km,c))} = {num(D)}$ km. The time is ${num(D)} \\div {s} = {num(t)}$ hours."),
             ("Эхлээд замын бодит уртыг олоорой.", "Find the real length of the road first."), [f"Eq(Rational({km}, {c})*{d}/{s}, Rational('{t}'))"])


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Масштаб ба талбай", "Scale and area"),
         ("Урт $k$ дахин өөрчлөгдвөл талбай $k^2$ дахин өөрчлөгдөнө.", "When lengths change by a factor $k$, areas change by $k^2$."),
         ("Масштабын коэффициентийг олох, талбай ба шинэ масштабт хэрэглэх.", "Find a scale factor and use it on areas and on a new scale."),
         ("Урт олоход коэффициентийг нэг удаа, талбай олоход хоёр удаа хэрэглэнэ.", "Use the factor once for a length and twice for an area."))


@B.kind("figure", 1, [((2, 1), 3), ((6, 4), Q(1, 2)), ((4, 2), Q(3, 2))])
def _(p, k):
    a, b = p
    A_, B_ = int(a * k), int(b * k)
    x = 2 + a
    small = [(1, 1), (1 + a, 1), (1, 1 + b), (1, 1)]
    big_ = [(x, 1), (x + A_, 1), (x, 1 + B_), (x, 1)]
    return P("$P$ гурвалжныг $k$ масштабын коэффициентээр хувиргаж $Q$ гурвалжныг зуржээ. $k$-г олоорой.", "Triangle $P$ was redrawn as triangle $Q$ with scale factor $k$. Find $k$.",
             n(k), [(n(1 / Q(k)), "scale-inverted", ("$Q$ гурвалжны талыг $P$ гурвалжны талд хуваана, урвуугаар биш.", "Divide a side of $Q$ by the side of $P$, not the other way round.")), (n(Q(k) ** 2), "area-scaled-once", ("Энэ нь талбайн харьцаа.", "That is the ratio of the areas.")), (n(abs(A_ - a) if abs(A_ - a) != k else A_), "scale-added", ("Ялгавар биш, харьцааг олно.", "Find the ratio, not the difference.")), (n(A_), "part-missed")],
             (f"Хэвтээ талууд нь ${a}$ ба ${A_}$ нэгж. $k = {A_} \\div {a} = {num(k)}$. Босоо талаар шалгавал ${B_} \\div {b} = {num(k)}$.", f"The horizontal sides are ${a}$ and ${A_}$ units. $k = {A_} \\div {a} = {num(k)}$. The vertical sides agree: ${B_} \\div {b} = {num(k)}$."),
             ("Харгалзах хоёр талыг тороор хэмжээрэй.", "Measure two matching sides on the grid."), [f"Eq(Rational({A_}, {a}), Rational({B_}, {b}))", f"Eq(Rational({A_}, {a}), Rational('{k}'))"],
             fig=grid(max(x + A_ + 1, 8), max(b, B_) + 2, [small, big_], [(1, 1 + b, "P"), (x, 1 + B_, "Q")]))


@B.kind("direct", 1, [(12, 4, 0), (7, 5, 0), (54, 3, 1)])
def _(s, k, down):
    v = Q(s, k * k) if down else s * k * k
    once = Q(s, k) if down else s * k
    w = (f"${k}$ дахин багасгаж", f"divided by ${k}$") if down else (f"${k}$ дахин ихэсгэж", f"multiplied by ${k}$")
    op = "\\div" if down else "\\cdot"
    return P(f"Дүрсийн талбай ${s}$ см². Бүх уртыг нь {w[0]} дахин зурав. Шинэ дүрсийн талбай хэдэн см² вэ?", f"A figure has area ${s}$ cm². It is redrawn with every length {w[1]}. What is the new area in cm²?",
             n(v), [(n(once), "area-scaled-once"), (n(once * 2 if not down else Q(s, 2 * k)), "square-forgotten", (f"$k^2$ гэдэг нь ${k} \\cdot {k}$, ${k} \\cdot 2$ биш.", f"$k^2$ means ${k} \\cdot {k}$, not ${k} \\cdot 2$.")), (n(s + k * k if not down else s - k * k), "scale-added"), (n(s * k * k if down else Q(s, k)), "scale-inverted", ("Дүрс томорсон уу, жижгэрсэн үү?", "Did the figure get larger or smaller?"))],
             (f"Урт, өргөн хоёул ${k}$ дахин өөрчлөгдөнө: ${s} {op} {k}^2 = {s} {op} {k*k} = {num(v)}$ см².", f"Both directions change ${k}$ times: ${s} {op} {k}^2 = {s} {op} {k*k} = {num(v)}$ cm²."),
             ("Урт ба өргөн хоёул өөрчлөгдсөнийг анхаараарай.", "Both the length and the width have changed."), [f"Eq({s}*Rational({'1, ' + str(k) if down else str(k) + ', 1'})**2, Rational('{v}'))"])


@B.kind("figure", 2, [(4, 3, 200), (6, 2, 300), (5, 4, 150)])
def _(a, b, k):
    m = Q(k, 100)
    v = a * b * m * m
    fig = geo({"p": (0, 0), "q": (a, 0), "r": (a, b), "s": (0, b)}, [seg("p", "q", a), seg("q", "r", b), seg("r", "s"), seg("s", "p"), ang("p", "q", "s")], height=130, size=6)
    return P(f"$1:{k}$ масштабтай план дээрх тэгш өнцөгт танхимын хэмжээсийг сантиметрээр өгөв. Танхимын бодит талбай хэдэн м² вэ?", f"A rectangular hall is shown on a plan with scale $1:{k}$, measured in centimetres. What is the real area of the hall in m²?",
             n(v), [(n(a * b * m), "area-scaled-once"), (n(a * b), "part-missed", ("Энэ нь план дээрх талбай см²-ээр.", "That is the area on the plan in cm².")), (n(2 * (a + b) * m), "area-for-circumference", ("Энэ нь периметр.", "That is the perimeter.")), (n(a * b * k), "unit-conversion")],
             (f"$1$ см нь ${num(m)}$ м. Талууд ${num(a*m)}$ м ба ${num(b*m)}$ м, талбай ${num(a*m)} \\cdot {num(b*m)} = {num(v)}$ м².", f"$1$ cm is ${num(m)}$ m. The sides are ${num(a*m)}$ m and ${num(b*m)}$ m, so the area is ${num(a*m)} \\cdot {num(b*m)} = {num(v)}$ m²."),
             ("Талбайг бодохоос өмнө хоёр талыг метр болгоорой.", "Turn both sides into metres before finding the area."), [f"Eq(Rational({a}*{k},100)*Rational({b}*{k},100), Rational('{v}'))"], fig=fig)


@B.kind("reverse", 2, [(6, 54), (5, 80), (8, 200)])
def _(s, t):
    r = t // s
    k = int(round(r ** 0.5))
    return P(f"Зургийг томруулахад талбай нь ${s}$ см² байснаа ${t}$ см² болжээ. Зургийн талууд хэд дахин уртассан бэ?", f"When a picture was enlarged its area went from ${s}$ cm² to ${t}$ cm². How many times longer did its sides become?",
             n(k), [(n(r), "square-not-undone"), (n(Q(r, 2)), "square-not-undone", ("Хоёрт хуваах биш, квадрат язгуур гаргана.", "Take the square root, do not halve.")), (n(t - s), "scale-added", ("Энэ нь талбайн ялгавар. Талбай хэд дахин өссөнийг хуваах үйлдлээр олно.", "That is the difference of the areas. Divide to find how many times larger the area became.")), (n(k * k * k), "square-not-undone")],
             (f"Талбай ${t} \\div {s} = {r}$ дахин өссөн. ${k} \\cdot {k} = {r}$ тул талууд ${k}$ дахин уртассан.", f"The area became ${t} \\div {s} = {r}$ times larger. Since ${k} \\cdot {k} = {r}$, the sides became ${k}$ times longer."),
             ("Талбай хэд дахин өссөн бэ? Ямар тоог өөрөөр нь үржүүлэхэд тэр тоо гарах вэ?", "How many times did the area grow? Which number times itself gives that?"), [f"Eq({s}*{k}**2, {t})"])


@B.kind("multi-step", 2, [(12, 50, 200), (6, 100, 40), (8, 150, 400)])
def _(a, k, q):
    v = Q(a * k, q)
    return P(f"$1:{k}$ масштабтай зураг дээр хана ${a}$ см урт. Энэ ханыг $1:{q}$ масштабаар зурвал хэдэн см урт болох вэ?", f"On a drawing with scale $1:{k}$ a wall is ${a}$ cm long. How many cm long is the same wall on a drawing with scale $1:{q}$?",
             n(v), [(n(Q(a * q, k)), "scale-inverted", ("Масштабын тоо том болох тусам зураг жижгэрнэ.", "The larger the number in the scale, the smaller the drawing.")), (n(Q(a * k, 100)), "part-missed", ("Энэ нь бодит урт метрээр.", "That is the real length in metres.")), (n(v * 2), "arithmetic", MULDIV), (n(a), "scale-added", ("Бодит хана өөрчлөгдөхгүй, харин зураг дээрх урт нь өөрчлөгдөнө.", "The real wall stays the same, but its drawn length changes."))],
             (f"Бодит урт ${a} \\cdot {k} = {num(a*k)}$ см. Шинэ зураг дээр ${num(a*k)} \\div {q} = {num(v)}$ см.", f"The real length is ${a} \\cdot {k} = {num(a*k)}$ cm. On the new drawing it is ${num(a*k)} \\div {q} = {num(v)}$ cm."),
             ("Ханын бодит уртыг завсрын алхам болгон олоорой.", "Find the real length of the wall as a step on the way."), [f"Eq(Rational({a}*{k}, {q}), Rational('{v}'))"])


@B.kind("explain", 2, [(10, 15, 20, 25), (6, 9, 12, 15), (8, 12, 12, 16)])
def _(a, b, c, d):
    k, m = Q(c, a), Q(d, b)
    ks, ms = num(k), "\\frac{%s}{%s}" % (m.p, m.q)
    return P(f"${a} \\times {b}$ см зургийг ${c} \\times {d}$ см болгож томруулав. Зургийн хэлбэр гажсан уу? Яагаад?", f"A picture ${a} \\times {b}$ cm was enlarged to ${c} \\times {d}$ cm. Is the picture distorted? Why?",
             (f"Тийм. Талууд ${ks}$ ба ${ms}$ дахин уртассан.", f"Yes. The sides were multiplied by ${ks}$ and ${ms}$."),
             [((f"Үгүй. Хоёр тал ижил ${c-a}$ см-ээр уртассан.", f"No. Both sides grew by the same ${c-a}$ cm."), "scale-added", ("Ижил хэмжээгээр нэмэх нь хэлбэрийг хадгалахгүй. Ижил тоогоор үржүүлэх ёстой.", "Adding the same length does not keep the shape. Both sides must be multiplied by the same number.")),
              (("Үгүй. Хоёр тал хоёул уртассан.", "No. Both sides became longer."), "wrong-idea"), (("Тийм. Талбай нь өөрчлөгдсөн.", "Yes. The area has changed."), "wrong-idea", ("Томруулахад талбай заавал өөрчлөгдөнө. Харьцааг шалгаарай.", "An enlargement always changes the area. Check the ratios."))],
             (f"${c} \\div {a} = {ks}$, харин ${d} \\div {b} = {ms}$. Коэффициент өөр тул хэлбэр нь гажсан.", f"${c} \\div {a} = {ks}$ but ${d} \\div {b} = {ms}$. The factors differ, so the shape is distorted."),
             ("Харгалзах талуудын харьцааг олоорой.", "Find the ratios of matching sides."), [f"Ne(Rational({c},{a}), Rational({d},{b}))", f"Eq({c}-{a}, {d}-{b})"])


@B.kind("reverse", 3, [(600, 500), (720, 200), (900, 300)])
def _(s, k):
    m = k // 100
    v = Q(s, m * m)
    return P(f"Газрын бодит талбай ${s}$ м². $1:{k}$ масштабтай план дээр түүний талбай хэдэн см² байх вэ?", f"A piece of land has area ${s}$ m². What is its area in cm² on a plan with scale $1:{k}$?",
             n(v), [(n(Q(s, m)), "area-scaled-once"), (n(s * m * m), "scale-inverted"), (n(Q(s * 100, k)) if Q(s * 100, k) != Q(s, m) else n(Q(s, 2 * m)), "square-forgotten", ("Коэффициентийг хоёроор үржүүлэх биш, квадрат зэрэгт дэвшүүлнэ.", "Square the factor, do not double it.")), (n(v * 10), "unit-conversion")],
             (f"$1$ см нь ${m}$ м, $1$ см² нь ${m} \\cdot {m} = {m*m}$ м². ${s} \\div {m*m} = {num(v)}$ см².", f"$1$ cm is ${m}$ m and $1$ cm² is ${m} \\cdot {m} = {m*m}$ m². ${s} \\div {m*m} = {num(v)}$ cm²."),
             ("План дээрх $1$ см² хэдэн м² газрыг илэрхийлэх вэ?", "How many m² of land does $1$ cm² on the plan stand for?"), [f"Eq({v}*Rational({k},100)**2, {s})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Өнцгүүдийн хамаарал", "Angle relationships"),
         ("Өнцгүүд тэнцүү юү, эсвэл нийлбэр нь тодорхой юу гэдгийг эхэлж шийдээрэй.", "First decide: are the angles equal, or is their sum known?"),
         ("Гүйцээлт, дүүргэгч, босоо өнцгийн хамаарлаар тэгшитгэл зохиож бодох.", "Write and solve equations from complementary, supplementary and vertical angles."),
         ("Гүйцээлт хоёр өнцгийн нийлбэр $90^\\circ$, дүүргэгч хоёр өнцгийнх $180^\\circ$, босоо өнцгүүд тэнцүү.", "Complementary angles add to $90^\\circ$, supplementary angles to $180^\\circ$, vertical angles are equal."))


@C.kind("figure", 1, [(128,), (47,), (113,)])
def _(a):
    x = 180 - a
    return P("$AOB$ шулуун. $x$-ийг олоорой.", "$AOB$ is a straight line. Find $x$.",
             n(x), [(n(abs(90 - a)), "complement-supplement"), (n(a), "sum-not-equal", ("Эдгээр өнцөг тэнцүү биш, нийлээд дэлгэмэл өнцөг болно.", "These angles are not equal. Together they make a straight angle.")), (n(360 - a), "complement-supplement", ("Дэлгэмэл өнцөг $180^\\circ$, бүтэн эргэлт биш.", "A straight angle is $180^\\circ$, not a full turn.")), (n(x + 10), "arithmetic")],
             (f"Дэлгэмэл өнцөг $180^\\circ$: $x = 180 - {a} = {x}$.", f"A straight angle is $180^\\circ$: $x = 180 - {a} = {x}$."),
             ("Дэлгэмэл өнцөг хэдэн градус вэ?", "How many degrees is a straight angle?"), [f"Eq({a} + {x}, 180)"],
             fig=rays({"A": 180, "B": 0, "C": 180 - a}, [("A", "C", f"{a}°"), ("C", "B", "x°")], show="AOBC", height=140))


@C.kind("stripped-drill", 1, [("right", 2, 36), ("line", 3, 60), ("vertical", 4, 116)])
def _(mode, a, b):
    if mode == "vertical":
        ans, w1, w2, w3 = f"${a}x = {b}$", f"${a}x + {b} = 180$", f"${a}x + {b} = 90$", f"${a}x + {b} = 360$"
        eq = ("sum-not-equal", EQUATE)
        t = (("sum-not-equal",), eq, eq)
        fig = rays({"p": 0, "q": b, "r": 180, "s": 180 + b}, [("p", "q", f"{b}°"), ("r", "s", f"{a}x°")])
        why = (f"Хоёр шулуун огтлолцоход үүссэн босоо өнцгүүд тэнцүү: ${a}x = {b}$.", f"Two crossing lines make equal vertical angles: ${a}x = {b}$.")
        chk = [f"Eq({a}*{Q(b, a)}, {b})"]
    else:
        T = 90 if mode == "right" else 180
        ans, w1, w2, w3 = f"${a}x + {b} = {T}$", f"${a}x + {b} = {270 - T}$", f"${a}x = {b}$", f"${a}x - {b} = {T}$"
        t = (("complement-supplement",), ("equal-not-sum",), ("arithmetic",))
        fig = rays({"p": 0, "q": T - b, "r": T}, [("p", "q", f"{a}x°"), ("q", "r", f"{b}°")] + ([("p", "r", None)] if T == 90 else []))
        what = ("тэгш өнцөг", "a right angle") if T == 90 else ("дэлгэмэл өнцөг", "a straight angle")
        why = (f"Хоёр өнцөг нийлээд {what[0]} болно: ${a}x + {b} = {T}$.", f"The two angles together make {what[1]}: ${a}x + {b} = {T}$.")
        chk = [f"Eq({a}*Rational({T - b}, {a}) + {b}, {T})"]
    return P("$x$-ийг олох тэгшитгэлийг зургаас бичээрэй. Тэгшитгэлийг бодох хэрэггүй.", "Use the figure to write an equation for $x$. Do not solve it.", ans, [(w1, *t[0]), (w2, *t[1]), (w3, *t[2])],
             why, ("Энэ хоёр өнцөг тэнцүү юү, эсвэл нийлээд мэддэг өнцөг болж байна уу?", "Are the two angles equal, or do they make a known angle together?"), chk, fig=fig)


@C.kind("reverse", 2, [("c", 4), ("s", 5), ("c", 2)])
def _(mode, k):
    T = 90 if mode == "c" else 180
    s = Q(T, k + 1)
    v = k * s
    nm = ("Гүйцээлт", "complementary") if mode == "c" else ("Дүүргэгч", "supplementary")
    return P(f"{nm[0]} хоёр өнцгийн нэг нь нөгөөгөөсөө ${k}$ дахин их. Их өнцөг нь хэдэн градус вэ?", f"Two angles are {nm[1]} and one is ${k}$ times the other. How many degrees is the larger one?",
             n(v), [(n(Q((270 - T) * k, k + 1)), "complement-supplement"), (n(s), "other-angle", ("Энэ нь бага өнцөг.", "That is the smaller angle.")), (n(Q(T, k)), "part-missed", (f"Нийт ${k+1}$ тэнцүү хэсэг байна, ${k}$ биш.", f"There are ${k+1}$ equal parts in all, not ${k}$.")), (n(T - k), "scale-added")],
             (f"Бага өнцөг $x$ бол $x + {k}x = {T}$, $x = {num(s)}$. Их өнцөг ${k} \\cdot {num(s)} = {num(v)}$.", f"If the smaller angle is $x$, then $x + {k}x = {T}$ and $x = {num(s)}$. The larger is ${k} \\cdot {num(s)} = {num(v)}$."),
             ("Бага өнцгийг $x$ гэж тэмдэглээрэй.", "Call the smaller angle $x$."), [f"Eq({v} + Rational({v},{k}), {T})"])


@C.kind("figure", 2, [((2, 0), (4, 0), (1, 5)), ((2, 0), (3, 30), (1, 0)), ((1, -10), (2, 30), (1, 0))])
def _(p, q, r):
    s, c = p[0] + q[0] + r[0], p[1] + q[1] + r[1]
    x = Q(180 - c, s)
    v = [int(t[0] * x + t[1]) for t in (p, q, r)]
    lab = [lx(*t) for t in (p, q, r)]
    eq = f"{s}x {'+' if c > 0 else '-'} {abs(c)} = 180"
    return P("Гурван өнцөг нийлээд дэлгэмэл өнцөг үүсгэжээ. Хамгийн их өнцөг нь хэдэн градус вэ?", "Three angles together make a straight angle. How many degrees is the largest one?",
             n(max(v)), [(n(x), "found-x-only"), (n(sorted(v)[1]), "other-angle"), (n(Q(180, s) * max(t[0] for t in (p, q, r))), "part-missed", ("Сул гишүүнийг орхижээ.", "The constant term is left out.")), (n(max(v) + 10), "arithmetic"), (n(min(v)), "other-angle")],
             (f"${eq}$, эндээс $x = {num(x)}$. Өнцгүүд нь ${v[0]}^\\circ$, ${v[1]}^\\circ$, ${v[2]}^\\circ$, хамгийн их нь ${max(v)}^\\circ$.", f"${eq}$, so $x = {num(x)}$. The angles are ${v[0]}^\\circ$, ${v[1]}^\\circ$ and ${v[2]}^\\circ$, and the largest is ${max(v)}^\\circ$."),
             ("Гурван илэрхийллийг нэмээд $180$-тай тэнцүүлээрэй.", "Add the three expressions and set the sum equal to $180$."), [f"Eq({v[0]} + {v[1]} + {v[2]}, 180)", f"Eq({p[0]}*{x} + ({p[1]}), {v[0]})", f"Eq({q[0]}*{x} + ({q[1]}), {v[1]})", f"Eq({r[0]}*{x} + ({r[1]}), {v[2]})"],
             fig=rays({"a": 180, "b": 180 - v[0], "c": v[2], "d": 0}, [("a", "b", lab[0]), ("b", "c", lab[1]), ("c", "d", lab[2])], height=150))


@C.kind("figure", 2, [(15, (6, 10), (8, -20)), (12, (8, 20), (10, -4)), (25, (3, 35), (5, -15))])
def _(x, p, q):
    v = p[0] * x + p[1]
    s = Q(180 - p[1] - q[1], p[0] + q[0])
    return P("Хоёр шулуун огтлолцжээ. Тэмдэглэсэн өнцөг тус бүр хэдэн градус вэ?", "Two straight lines cross. How many degrees is each marked angle?",
             n(v), [(n(x), "found-x-only"), (n(p[0] * s + p[1]), "sum-not-equal"), (n(180 - v), "other-angle", ("Энэ нь хажуугийн өнцөг.", "That is the angle next to it.")), (n(v + p[0]), "arithmetic")],
             (f"Босоо өнцгүүд тэнцүү: ${tx(*p)} = {tx(*q)}$, эндээс $x = {x}$. Өнцөг нь ${p[0]} \\cdot {x} + {p[1]} = {v}$ градус.", f"Vertical angles are equal: ${tx(*p)} = {tx(*q)}$, so $x = {x}$. Each angle is ${p[0]} \\cdot {x} + {p[1]} = {v}$ degrees."),
             ("Эхлээд $x$-ийг олоод, дараа нь илэрхийлэлд орлуулаарай.", "Find $x$ first, then put it back into an expression."), [f"Eq({p[0]}*{x} + ({p[1]}), {q[0]}*{x} + ({q[1]}))", f"Eq({p[0]}*{x} + ({p[1]}), {v})"],
             fig=rays({"p": 90 - v / 2, "q": 90 + v / 2, "r": 270 - v / 2, "s": 270 + v / 2}, [("p", "q", lx(*p)), ("r", "s", lx(*q))]))


@C.kind("explain", 2, [("obtuse",), ("acute",), ("vertical",)])
def _(mode):
    if mode == "obtuse":
        q = ("Гүйцээлт хоёр өнцгийн нэг нь мохоо өнцөг байж болох уу? Шалтгааныг бичээрэй.", "Can one of two complementary angles be obtuse? Give a reason.")
        a = ("Үгүй. Мохоо өнцөг дангаараа $90^\\circ$-аас их.", "No. An obtuse angle alone is more than $90^\\circ$.")
        w = [(("Тийм. Нөгөө нь хурц өнцөг байна.", "Yes. The other one is acute."), "complement-supplement"), (("Тийм. Нийлбэр нь $180^\\circ$ байна.", "Yes. The sum is $180^\\circ$."), "complement-supplement"), (("Үгүй. Гүйцээлт өнцгүүд тэнцүү байна.", "No. Complementary angles are equal."), "equal-not-sum")]
        why = ("Гүйцээлт өнцгүүдийн нийлбэр яг $90^\\circ$. Нэг нь дангаараа $90^\\circ$-аас их бол нийлбэр нь ч $90^\\circ$-аас их болно.", "Complementary angles add to exactly $90^\\circ$. If one alone is more than $90^\\circ$, the sum is more than $90^\\circ$ too.")
        h, c = ("Гүйцээлт хоёр өнцгийн нийлбэр хэд вэ?", "What is the sum of two complementary angles?"), ["90 - 91 < 0"]
    elif mode == "acute":
        q = ("Дүүргэгч хоёр өнцөг хоёул хурц байж болох уу? Шалтгааныг бичээрэй.", "Can two supplementary angles both be acute? Give a reason.")
        a = ("Үгүй. Нийлбэр нь $180^\\circ$-аас бага болно.", "No. Their sum would be less than $180^\\circ$.")
        w = [(("Тийм. Жишээ нь $40^\\circ$ ба $50^\\circ$.", "Yes. For example, $40^\\circ$ and $50^\\circ$."), "complement-supplement"), (("Үгүй. Хоёул мохоо байх ёстой.", "No. Both must be obtuse."), "wrong-idea"), (("Тийм. Нэг нь нөгөөгөөсөө их байхад болно.", "Yes, if one is larger than the other."), "wrong-idea")]
        why = ("Хурц өнцөг бүр $90^\\circ$-аас бага тул хоёрын нийлбэр $180^\\circ$-т хүрэхгүй.", "Each acute angle is less than $90^\\circ$, so two of them never reach $180^\\circ$.")
        h, c = ("Хурц өнцөг хамгийн ихдээ хэдэн градуст ойртох вэ?", "How close to a right angle can an acute angle be?"), ["89 + 89 < 180"]
    else:
        q = ("Босоо хоёр өнцөг дүүргэгч байж болох уу? Хэрэв болох бол хэзээ вэ?", "Can two vertical angles be supplementary? If so, when?")
        a = ("Тийм. Тус бүр $90^\\circ$ байх үед.", "Yes. When each is $90^\\circ$.")
        w = [(("Үгүй. Босоо өнцгүүд тэнцүү байдаг.", "No. Vertical angles are equal."), "wrong-idea", ("Тэнцүү хоёр өнцгийн нийлбэр $180^\\circ$ байж болно.", "Two equal angles can add to $180^\\circ$.")), (("Тийм. Ямагт.", "Yes. Always."), "sum-not-equal"), (("Тийм. Тус бүр $45^\\circ$ байх үед.", "Yes. When each is $45^\\circ$."), "complement-supplement")]
        why = ("Босоо өнцгүүд тэнцүү: $x + x = 180$, $x = 90$. Хоёр шулуун перпендикуляр үед ийм байна.", "Vertical angles are equal: $x + x = 180$, so $x = 90$. This happens when the lines are perpendicular.")
        h, c = ("Хоёр өнцгийг $x$, $x$ гэж тэмдэглээрэй.", "Call the two angles $x$ and $x$."), ["Eq(90 + 90, 180)"]
    return P(*q, a, w, why, h, c)


@C.kind("multi-step", 3, [(76,), (124,), (50,)])
def _(t):
    v = 180 - t // 2
    return P(f"$AOB$ шулуун, $\\angle AOC = {t}^\\circ$. $OM$ цацраг $\\angle AOC$-г хоёр тэнцүү хэсэгт хуваана. $\\angle MOB$ хэдэн градус вэ?", f"$AOB$ is a straight line and $\\angle AOC = {t}^\\circ$. The ray $OM$ cuts $\\angle AOC$ into two equal parts. How many degrees is $\\angle MOB$?",
             n(v), [(n(180 - t), "other-angle", ("Энэ нь $\\angle COB$.", "That is $\\angle COB$.")), (n(t // 2), "other-angle", ("Энэ нь $\\angle AOM$.", "That is $\\angle AOM$.")), (n((180 - t) // 2), "other-angle", ("$OM$ нь $\\angle COB$-г биш, $\\angle AOC$-г хуваана.", "$OM$ divides $\\angle AOC$, not $\\angle COB$.")), (n(v - 10), "arithmetic")],
             (f"$\\angle AOM = {t} \\div 2 = {t//2}$ градус. $\\angle MOB = 180 - {t//2} = {v}$ градус.", f"$\\angle AOM = {t} \\div 2 = {t//2}$ degrees. $\\angle MOB = 180 - {t//2} = {v}$ degrees."),
             ("Эхлээд $\\angle AOM$-ийг олоорой.", "Find $\\angle AOM$ first."), [f"Eq(180 - Rational({t},2), {v})"],
             fig=rays({"A": 180, "B": 0, "C": 180 - t, "M": 180 - t / 2}, [], show="AOBCM", height=150))


@C.kind("multi-step", 3, [(35,), (52,), (28,)])
def _(t):
    v = 90 - t
    return P(f"$AB$ ба $CD$ шулуун $O$ цэгт огтлолцоно. $\\angle EOB = 90^\\circ$, $\\angle EOC = {t}^\\circ$. $\\angle BOD$ хэдэн градус вэ?", f"The lines $AB$ and $CD$ cross at $O$. $\\angle EOB = 90^\\circ$ and $\\angle EOC = {t}^\\circ$. How many degrees is $\\angle BOD$?",
             n(v), [(n(t), "other-angle", ("$\\angle EOC$ ба $\\angle BOD$ босоо өнцөг биш.", "$\\angle EOC$ and $\\angle BOD$ are not vertical angles.")), (n(180 - t), "complement-supplement"), (n(90 + t), "added-not-subtracted", ("Энэ нь $\\angle BOC$.", "That is $\\angle BOC$.")), (n(v + 10), "arithmetic")],
             (f"$\\angle AOE = 180 - 90 = 90$ градус тул $\\angle AOC = 90 - {t} = {v}$ градус. $\\angle BOD$ нь түүний босоо өнцөг, иймд мөн ${v}$ градус.", f"$\\angle AOE = 180 - 90 = 90$ degrees, so $\\angle AOC = 90 - {t} = {v}$ degrees. $\\angle BOD$ is vertical to it, so it is also ${v}$ degrees."),
             ("$\\angle BOD$ өнцгийн босоо өнцөг аль нь вэ?", "Which angle is vertical to $\\angle BOD$?"), [f"Eq(180 - 90 - {t}, {v})", f"Eq({v} + (90 + {t}), 180)"],
             fig=rays({"A": 180, "B": 0, "E": 90, "C": 90 + t, "D": 270 + t}, [("E", "B", None), ("E", "C", f"{t}°")], show="ABCDEO", height=200))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Ямар гурвалжин байж болох вэ?", "Which triangles are possible?"),
         ("Богино хоёр тал нийлээд хамгийн уртаасаа урт, өнцгүүдийн нийлбэр $180^\\circ$ байна.", "The two shorter sides together beat the longest, and the angles add to $180^\\circ$."),
         ("Гурвалжин байгуулж болохыг шалгах, дутуу тал ба өнцгийг олох.", "Decide whether a triangle can exist and find missing sides and angles."),
         ("Талуудыг өсөхөөр жагсааж, эхний хоёрын нийлбэрийг гурав дахьтай жишнэ.", "List the sides from shortest to longest and compare the first two together with the third."))


@D.kind("figure", 1, [(65, 48), (38, 90), (112, 25)])
def _(a, b):
    c = 180 - a - b
    p = tri_angles(a, b)
    return P("Гурвалжны хоёр өнцөг мэдэгдэж байна. $x$-ийг олоорой.", "Two angles of the triangle are known. Find $x$.",
             n(c), [(n(a + b), "part-missed", ("Энэ нь мэдэгдэж буй хоёр өнцгийн нийлбэр.", "That is the sum of the two known angles.")), (n(180 - a), "part-missed", ONE_ANGLE), (n(360 - a - b), "complement-supplement", ("Гурвалжны өнцгүүдийн нийлбэр $180^\\circ$, $360^\\circ$ биш.", "The angles of a triangle add to $180^\\circ$, not $360^\\circ$.")), (n(c + 10), "arithmetic")],
             (f"$x = 180 - {a} - {b} = {c}$.",) * 2, ("Гурвалжны гурван өнцгийн нийлбэр хэд вэ?", "What do the three angles of a triangle add to?"), [f"Eq({a} + {b} + {c}, 180)"],
             fig=geo(p, [seg("A", "B"), seg("B", "C"), seg("C", "A"), ang("A", "B", "C", f"{a}°"), ang("B", "A", "C", f"{b}°"), ang("C", "A", "B", "x°")]))


@D.kind("explain", 1, [(5, 8, 14), (7, 9, 15), (6, 11, 17)])
def _(a, b, c):
    s = a + b
    ok = s > c
    sign = ">" if ok else ("=" if s == c else "<")
    good = (f"{'Тийм' if ok else 'Үгүй'}. ${a} + {b} {sign} {c}$.", f"{'Yes' if ok else 'No'}. ${a} + {b} {sign} {c}$.")
    w = [((f"{'Үгүй' if ok else 'Тийм'}. ${c} + {b} > {a}$.", f"{'No' if ok else 'Yes'}. ${c} + {b} > {a}$."), "wrong-sides"), ((f"{'Үгүй' if ok else 'Тийм'}. ${c} + {a} > {b}$.", f"{'No' if ok else 'Yes'}. ${c} + {a} > {b}$."), "wrong-sides"),
         ((f"{'Үгүй' if ok else 'Тийм'}. ${a} + {b} {sign} {c}$.", f"{'No' if ok else 'Yes'}. ${a} + {b} {sign} {c}$."), "equality-allowed" if s == c else "wrong-idea")]
    tail = {">": ("Гурвалжин үүснэ.", "A triangle is possible."), "=": ("Богино хоёр тал урт тал дээр яг давхцаж, гурвалжин үүсэхгүй.", "The two short sides lie flat along the long one, so there is no triangle."), "<": ("Богино хоёр талын үзүүр хоорондоо хүрэхгүй.", "The two short sides cannot meet.")}[sign]
    return P(f"Талууд нь ${a}$ см, ${b}$ см, ${c}$ см гурвалжин байгуулж болох уу? Нэг тооцоогоор үндэслээрэй.", f"Can a triangle have sides ${a}$ cm, ${b}$ cm and ${c}$ cm? Support your answer with one calculation.",
             good, w, (f"Богино хоёр талын нийлбэр ${a} + {b} = {s}$, хамгийн урт тал ${c}$. {tail[0]}", f"The two shorter sides add to ${a} + {b} = {s}$ and the longest is ${c}$. {tail[1]}"),
             ("Аль хоёр талыг нэмж шалгах нь хангалттай вэ?", "Which two sides is it enough to add?"), [f"{a} + {b} {'>' if ok else '<='} {c}"])


@D.kind("multi-step", 2, [("apex", 40), ("base", 55), ("apex", 100)])
def _(mode, t):
    if mode == "apex":
        v, base = Q(180 - t, 2), (180 - t) / 2
        q = ("$AC = BC$ тул $\\angle A = \\angle B$. $x$-ийг олоорой.", "Since $AC = BC$, $\\angle A = \\angle B$. Find $x$.")
        w = [(n(180 - t), "part-missed", ("Энэ нь хоёр өнцгийн нийлбэр. Хоёрт хуваах үлджээ.", "That is the sum of two angles. It still has to be halved.")), (n(t), "wrong-idea", ("Тэнцүү өнцгүүд нь $A$ ба $B$.", "The equal angles are at $A$ and $B$.")), (n(Q(t, 2)), "other-angle", (f"Энэ нь ${t}^\\circ$-ын хагас. Эхлээд $180^\\circ$-аас ${t}^\\circ$-ыг хасаад, дараа нь хоёрт хуваана.", f"That is half of ${t}^\\circ$. First subtract ${t}^\\circ$ from $180^\\circ$, then halve.")), (n(v + 10), "arithmetic")]
        why = (f"$2x = 180 - {t} = {180-t}$, $x = {num(v)}$.",) * 2
        lab = (("A", "B", "C", "x°"), ("C", "A", "B", f"{t}°"))
        chk = f"Eq(2*Rational('{v}') + {t}, 180)"
    else:
        v, base = 180 - 2 * t, t
        q = ("$AC = BC$ тул $\\angle A = \\angle B$. $C$ оройн $x$-ийг олоорой.", "Since $AC = BC$, $\\angle A = \\angle B$. Find $x$ at the corner $C$.")
        w = [(n(180 - t), "part-missed", ("$B$ өнцгийг хасаагүй байна.", "The angle at $B$ was not subtracted.")), (n(t), "wrong-idea", ("Тэнцүү өнцгүүд нь $A$ ба $B$.", "The equal angles are at $A$ and $B$.")), (n(Q(180 - t, 2)), "other-angle", (f"${t}^\\circ$ нь суурийн өнцөг. $180^\\circ$-аас ${t}^\\circ$-ыг хоёр удаа хасна.", f"${t}^\\circ$ is a base angle. Subtract ${t}^\\circ$ twice from $180^\\circ$.")), (n(v + 10), "arithmetic")]
        why = (f"$x = 180 - 2 \\cdot {t} = {v}$.",) * 2
        lab = (("A", "B", "C", f"{t}°"), ("C", "A", "B", "x°"))
        chk = f"Eq({v} + 2*{t}, 180)"
    p = tri_angles(base, base)
    return P(*q, n(v), w, why, ("$A$ ба $B$ өнцөг хоёр тэнцүү гэдгийг ашиглаарай.", "Use the fact that the angles at $A$ and $B$ are equal."), [chk],
             fig=geo(p, [seg("A", "B"), seg("B", "C", ticks=1), seg("C", "A", ticks=1), *[ang(*l) for l in lab]], show="ABC"))


@D.kind("reverse", 2, [(6, 10), (4, 9), (7, 12)])
def _(a, b):
    lo, hi = b - a + 1, a + b - 1
    f = lambda x, y: (f"${x}$ ба ${y}$", f"${x}$ and ${y}$")
    return P(f"Гурвалжны хоёр тал ${a}$ см, ${b}$ см, гурав дахь талын урт сантиметрээр бүхэл тоо. Гурав дахь талын хамгийн бага, хамгийн их уртыг бичээрэй.", f"Two sides of a triangle are ${a}$ cm and ${b}$ cm. The third side is a whole number of centimetres. Write its smallest and largest possible length.",
             f(lo, hi), [(f(lo - 1, hi + 1), "equality-allowed"), (f(1, hi), "wrong-sides", ("Гурав дахь тал хамгийн богино байх тохиолдлыг мөн шалгана.", "Also check the case where the third side is a short one.")), (f(a, b), "wrong-idea"), (f(lo, hi + 1), "equality-allowed")],
             (f"Гурав дахь тал $c$ бол ${b} - {a} < c < {a} + {b}$, өөрөөр хэлбэл ${b-a} < c < {a+b}$. Хамгийн бага бүхэл утга ${lo}$, хамгийн их нь ${hi}$.",
              f"For the third side $c$, ${b} - {a} < c < {a} + {b}$, that is, ${b-a} < c < {a+b}$. The smallest whole value is ${lo}$ and the largest is ${hi}$."),
             ("Гурав дахь тал хамгийн урт нь байвал яах вэ? Хамгийн урт нь биш бол яах вэ?", "What if the third side is the longest? What if it is not?"), [f"{lo} + {a} > {b}", f"Not({lo - 1} + {a} > {b})", f"{a} + {b} > {hi}", f"Not({a} + {b} > {hi + 1})"])


@D.kind("figure", 3, [(130, 70), (115, 48), (142, 85)])
def _(e, a):
    v = e - a
    p = tri_angles(a, 180 - e)
    p["D"] = (12, 0)
    return P("$A$, $B$, $D$ цэгүүд нэг шулуун дээр оршино. $x$-ийг олоорой.", "The points $A$, $B$ and $D$ lie on one straight line. Find $x$.",
             n(v), [(n(180 - e), "other-angle", ("Энэ нь гурвалжны $B$ оройн өнцөг.", "That is the angle of the triangle at $B$.")), (n(180 - a), "part-missed", ONE_ANGLE), (n(v + 10), "arithmetic"), (n(abs(180 - e - a)), "wrong-idea", ("$180^\\circ$-аас гурвалжны хоёр өнцгийг хасна. Гадна талын өнцөг гурвалжных биш.", "Subtract two angles of the triangle from $180^\\circ$. The outside angle does not belong to the triangle."))],
             (f"$\\angle ABC = 180 - {e} = {180-e}$ градус. $x = 180 - {a} - {180-e} = {v}$.", f"$\\angle ABC = 180 - {e} = {180-e}$ degrees. $x = 180 - {a} - {180-e} = {v}$."),
             ("Эхлээд гурвалжны $B$ оройн өнцгийг олоорой.", "First find the angle of the triangle at $B$."), [f"Eq(180 - {a} - (180 - {e}), {v})"],
             fig=geo(p, [seg("A", "D"), seg("B", "C"), seg("C", "A"), ang("A", "B", "C", f"{a}°"), ang("B", "D", "C", f"{e}°"), ang("C", "A", "B", "x°")], show="ABCD"))


@D.kind("multi-step", 3, [(4, 9), (3, 7), (5, 11)])
def _(a, b):
    v = a + 2 * b
    return P(f"Адил хажуут гурвалжны хоёр тал нь ${a}$ см ба ${b}$ см. Периметр нь хэдэн см вэ?", f"An isosceles triangle has sides of ${a}$ cm and ${b}$ cm. What is its perimeter in cm?",
             n(v), [(n(2 * a + b), "wrong-sides", (f"${a} + {a} < {b}$ тул ийм гурвалжин үүсэхгүй.", f"${a} + {a} < {b}$, so there is no such triangle.")), (n(a + b), "part-missed", ("Гурав дахь талыг нэмээгүй байна.", "The third side was not added.")), (n(2 * (a + b)), "part-doubled")],
             (f"Гурав дахь тал ${a}$ бол ${a} + {a} < {b}$ болж гурвалжин үүсэхгүй. Иймд гурав дахь тал ${b}$, периметр ${a} + {b} + {b} = {v}$ см.", f"If the third side were ${a}$, then ${a} + {a} < {b}$ and there is no triangle. So it is ${b}$ and the perimeter is ${a} + {b} + {b} = {v}$ cm."),
             ("Гурав дахь тал хоёр утгын аль нэгтэй тэнцүү. Хоёуланг нь шалгаарай.", "The third side equals one of the two. Test both."), [f"{a} + {a} < {b}", f"{a} + {b} > {b}", f"Eq({a} + 2*{b}, {v})"])


@D.kind("explain", 3, [("aaa", 40, 60, 80), ("no", 50, 70, 80), ("sss", 5, 6, 7)])
def _(mode, a, b, c):
    many = ("Олон. Хэлбэр нь ижил, хэмжээ нь өөр байна.", "Many. They have one shape but different sizes.")
    none = ("Нэг ч үгүй. Өнцгийн нийлбэр $180^\\circ$ биш.", "None. The angles do not add to $180^\\circ$.")
    one = ("Яг нэг. Гурван тал нь гурвалжныг бүрэн тодорхойлно.", "Exactly one. Three sides fix the triangle.")
    side = ("Нэг ч үгүй. Богино хоёр тал хүрэлцэхгүй.", "None. The two short sides do not reach.")
    one2 = ("Яг нэг. Гурван өнцөг нь гурвалжныг бүрэн тодорхойлно.", "Exactly one. Three angles fix the triangle.")
    two = ("Яг хоёр. Нэг нь нөгөөгийнхөө толин тусгал.", "Exactly two. One is the mirror image of the other.")
    d = "" if mode == "sss" else "^\\circ"
    u = (" см", " cm") if mode == "sss" else ("", "")
    what = ("Талууд", "sides") if mode == "sss" else ("Өнцгүүд", "angles")
    ans, w = {"aaa": (many, [(one2, "wrong-idea"), (none, "arithmetic"), (side, "wrong-idea")]), "no": (none, [(one2, "arithmetic"), (many, "arithmetic"), (two, "wrong-idea")]), "sss": (one, [(many, "wrong-idea"), (side, "wrong-sides"), (none, "wrong-idea")])}[mode]
    why = {"aaa": (f"${a} + {b} + {c} = 180$ тул ийм гурвалжин бий. Түүнийг томруулж, багасгахад өнцөг нь өөрчлөгдөхгүй.", f"${a} + {b} + {c} = 180$, so such a triangle exists. Making it larger or smaller does not change its angles."),
           "no": (f"${a} + {b} + {c} = {a+b+c}$. Гурвалжны өнцгүүдийн нийлбэр $180^\\circ$ байх ёстой.", f"${a} + {b} + {c} = {a+b+c}$. The angles of a triangle must add to $180^\\circ$."),
           "sss": (f"${a} + {b} > {c}$ тул гурвалжин үүснэ. Ижил гурван талтай гурвалжнууд давхцана.", f"${a} + {b} > {c}$, so a triangle exists. Triangles with the same three sides fit on each other exactly.")}[mode]
    chk = {"aaa": f"Eq({a} + {b} + {c}, 180)", "no": f"Ne({a} + {b} + {c}, 180)", "sss": f"{a} + {b} > {c}"}[mode]
    nums = ", ".join(f"${v}{d}$" for v in (a, b, c))
    return P(f"{what[0]} нь {nums}{u[0]} байх хэдэн өөр гурвалжин байж болох вэ: нэг ч үгүй, яг нэг, эсвэл олон? Шалтгааныг бичээрэй.", f"How many different triangles have {what[1]} {nums}{u[1]}: none, exactly one, or many? Give a reason.",
             ans, w, why, ("Эхлээд гурван өнцгийн нийлбэрийг олоорой.", "First find the sum of the three angles.") if mode == "no" else ("Нэгийг зураад, өөрчилж болох зүйл үлдсэн эсэхийг бодоорой.", "Draw one, then ask whether anything can still change."), [chk])


@D.kind("open", 4, [((4, 7, 9, 12),), ((3, 5, 6, 10),), ((2, 6, 7, 8),)])
def _(rods):
    trios = list(combinations(rods, 3))
    good = [t for t in trios if t[0] + t[1] > t[2]]
    bad = [t for t in trios if t not in good]
    v = len(good)
    s = ", ".join(f"${r}$" for r in rods)
    l = lambda ts: ", ".join(f"$({a},\\ {b},\\ {c})$" for a, b, c in ts)
    return P(f"{s} см урттай дөрвөн саваа байна. Гурвыг нь сонгон үзүүрээр нь холбож гурвалжин хийнэ. Хэдэн өөр гурвалжин гарах вэ?", f"There are four sticks of lengths {s} cm. Three of them are joined at their ends to make a triangle. How many different triangles are possible?",
             n(v), [(n(4), "wrong-idea", ("Зарим гурван саваагаар гурвалжин үүсэхгүй.", "Not every three numbers with the right sum make a triangle.")), (n(v - 1), "part-missed", CASE), (n(v + 1), "wrong-sides"), (n(1), "part-missed", CASE), (n(0), "part-missed", CASE)],
             (f"Гурван савааг сонгох дөрвөн арга бий. Гурвалжин үүсгэх нь {l(good)}. Үүсгэхгүй нь {l(bad)}, учир нь богино хоёрын нийлбэр хамгийн уртаасаа их биш.", f"There are four ways to choose three sticks. These work: {l(good)}. These do not: {l(bad)}, because the two shorter ones do not beat the longest."),
             ("Савааг нэг нэгээр нь орхиж, үлдсэн гурвыг шалгаарай.", "Leave out one stick at a time and test the other three."), [f"{a} + {b} {'>' if (a, b, c) in good else '<='} {c}" for a, b, c in trios] + [f"Eq({' + '.join(str(int(t in good)) for t in trios)}, {v})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Тойргийн урт", "Circumference"),
         ("$C = \\pi d = 2\\pi r$. Хариуг бодлогод заасан хэлбэрээр бичээрэй.", "$C = \\pi d = 2\\pi r$. Write the answer in the form the problem asks for."),
         ("Тойргийн уртыг олох, уртаас нь радиус олох, хагас тойргийн хүрээг бодох.", "Find circumference, go back to the radius, and find boundaries with half circles."),
         ("Өгсөн хэмжээ радиус уу, диаметр үү гэдгийг эхэлж тодорхойлно.", "First decide whether the given length is a radius or a diameter."))


@E.kind("figure", 1, [(4, 4, 3), (5, 5, 4), (6, 6, 5)])
def _(x, y, r):
    return P(f"{CELL[0]} $1$ см. $O$ төвтэй тойргийн уртыг $\\pi$-ээр илэрхийлээрэй.", f"{CELL[1]} is $1$ cm. Give the circumference of the circle with centre $O$ in terms of $\\pi$.",
             (f"${pi(2*r)}$ см", f"${pi(2*r)}$ cm"), [((f"${pi(r)}$ см", f"${pi(r)}$ cm"), "diameter-for-radius"), ((f"${pi(r*r)}$ см", f"${pi(r*r)}$ cm"), "area-for-circumference"), ((f"${pi(4*r)}$ см", f"${pi(4*r)}$ cm"), "diameter-for-radius"), ((f"${2*r}$ см", f"${2*r}$ cm"), "part-missed", ("Энэ нь диаметр. $\\pi$-ээр үржүүлэх үлджээ.", "That is the diameter. It still has to be multiplied by $\\pi$."))],
             (f"Торноос $r = {r}$ см. $C = 2\\pi \\cdot {r} = {pi(2*r)}$ см.", f"From the grid, $r = {r}$ cm. $C = 2\\pi \\cdot {r} = {pi(2*r)}$ cm."),
             ("Төвөөс баруун тийш тойрог хүртэл нүд тоолоорой.", "Count squares from the centre to the right until you meet the circle."), [f"Eq(2*pi*({x + r} - {x}), {2*r}*pi)"],
             fig=grid(x + r + 1, y + r + 1, [circ(x, y, r)], [(x, y, "O")]))


@E.kind("direct", 1, [(35,), (56,), (84,)])
def _(d):
    v = Q(22, 7) * d
    return P(f"Дугуй тогооны диаметр ${d}$ см. $\\pi \\approx \\frac{{22}}{{7}}$ гэж аваад, амсрынх нь тойргийн уртыг сантиметрээр олоорой.", f"A round pot is ${d}$ cm in diameter. Taking $\\pi \\approx \\frac{{22}}{{7}}$, find the circumference of its rim in centimetres.",
             n(v), [(n(2 * v), "diameter-for-radius"), (n(v / 2), "diameter-for-radius"), (n(Q(22, 7) * Q(d, 2) ** 2), "area-for-circumference"), (n(v + 22), "arithmetic")],
             (f"$C = \\pi d \\approx \\frac{{22}}{{7}} \\cdot {d} = 22 \\cdot {d//7} = {num(v)}$ см.", f"$C = \\pi d \\approx \\frac{{22}}{{7}} \\cdot {d} = 22 \\cdot {d//7} = {num(v)}$ cm."),
             (f"Эхлээд ${W(d, 'acc')[1:]} $7$-д хуваавал тооцоо хялбар болно.", f"Divide ${d}$ by $7$ first to keep the numbers small."), [f"Eq(Rational(22,7)*{d}, {v})"])


@E.kind("reverse", 2, [("47.1", "7.5"), ("62.8", "10"), ("125.6", "20")])
def _(c, r):
    r = Q(r)
    return P(f"Модны ишийг тойруулан хэмжихэд ${c}$ см байв. Хөндлөн огтлол нь дугуй гэж үзвэл радиус нь хэдэн см вэ? $\\pi \\approx 3.14$ гэж аваарай.", f"The distance around a tree trunk is ${c}$ cm. If its cross-section is a circle, what is the radius in cm? Take $\\pi \\approx 3.14$.",
             n(r), [(n(2 * r), "diameter-for-radius", ("Энэ нь диаметр. Хоёрт хуваах үлджээ.", "That is the diameter. It still has to be halved.")), (n(r / 2), "diameter-for-radius"), (n(4 * r), "diameter-for-radius"), (n(r + 1), "arithmetic")],
             (f"$d = {c} \\div 3.14 = {num(2*r)}$ см, $r = {num(2*r)} \\div 2 = {num(r)}$ см.", f"$d = {c} \\div 3.14 = {num(2*r)}$ cm, $r = {num(2*r)} \\div 2 = {num(r)}$ cm."),
             ("Уртыг $\\pi$-д хуваахад юу гарах вэ?", "What do you get when you divide the circumference by $\\pi$?"), [f"Eq(2*Rational('3.14')*Rational('{r}'), Rational('{c}'))"])


@E.kind("modelling", 3, [(50, 314, 200), (60, 942, 500), (40, 628, 500)])
def _(d, m, t):
    return P(f"Унадаг дугуйн хүрдний диаметр ${d}$ см. Дугуй ${m}$ м явахад хүрд хэдэн удаа бүтэн эргэх вэ? $\\pi \\approx 3.14$ гэж аваарай.", f"A bicycle wheel is ${d}$ cm in diameter. How many full turns does it make in ${m}$ m? Take $\\pi \\approx 3.14$.",
             n(t), [(n(Q(t, 2)), "diameter-for-radius"), (n(2 * t), "diameter-for-radius"), (n(Q(t, 100)), "unit-conversion"), (n(Q(m * 100, d)), "part-missed", ("Нэг эргэлтэд диаметрийг биш, тойргийн уртыг туулна.", "One turn covers the circumference, not the diameter."))],
             (f"Нэг эргэлт $3.14 \\cdot {d} = {num(Q('3.14')*d)}$ см. ${m}$ м $= {num(m*100)}$ см. ${num(m*100)} \\div {num(Q('3.14')*d)} = {t}$ удаа.", f"One turn is $3.14 \\cdot {d} = {num(Q('3.14')*d)}$ cm. ${m}$ m $= {num(m*100)}$ cm. ${num(m*100)} \\div {num(Q('3.14')*d)} = {t}$ turns."),
             ("Хүрд нэг бүтэн эргэхэд дугуй хэр хол явах вэ?", "How far does the bicycle go in one full turn?"), [f"Eq(Rational('3.14')*{d}*{t}, {m}*100)"])


@E.kind("figure", 3, [(180, 3), (90, 4), (180, 5)])
def _(a, r):
    half = a == 180
    c = Q(r) if half else Q(r, 2)
    f = lambda p, s: (f"${pi(p)} + {s}$ см" if s else f"${pi(p)}$ см", f"${pi(p)} + {s}$ cm" if s else f"${pi(p)}$ cm")
    nm = ("Хагас", "half") if half else ("Дөрөвний нэг", "quarter")
    fig = grid(2 * r + 2, r + 2, [circ(1 + r, 1, r, 0, 180) + [(1 + 2 * r, 1)]]) if half else grid(r + 2, r + 2, [[(1, 1)] + circ(1, 1, r, 0, 90) + [(1, 1)]])
    return P(f"{nm[0]} дугуй хэлбэртэй хавтангийг зурагт үзүүлэв. {CELL[0]} $1$ см. Хавтангийн периметрийг $\\pi$-ээр илэрхийлээрэй.", f"The figure shows a tile shaped like a {nm[1]} circle. {CELL[1]} is $1$ cm. Give the perimeter of the tile in terms of $\\pi$.",
             f(c, 2 * r), [(f(c, 0), "straight-edge-missed"), (f(2 * r, 2 * r), "whole-circle"), (f(c, r), "straight-edge-missed", ("Шулуун хэсгийн уртыг дахин тоолоорой.", "Count the length of the straight part again.")), (f(Q(r * r) * (Q(1, 2) if half else Q(1, 4)), 0), "area-for-circumference")],
             (f"$r = {r}$ см. Муруй хэсэг $2\\pi \\cdot {r} \\div {2 if half else 4} = {pi(c)}$ см, шулуун хэсэг $2 \\cdot {r} = {2*r}$ см. Нийт ${pi(c)} + {2*r}$ см.", f"$r = {r}$ cm. The curved part is $2\\pi \\cdot {r} \\div {2 if half else 4} = {pi(c)}$ cm and the straight part is $2 \\cdot {r} = {2*r}$ cm. In all, ${pi(c)} + {2*r}$ cm."),
             ("Хүрээг хуруугаараа дагаж бүтэн тойроорой: муруй хэсэг, шулуун хэсэг.", "Trace the whole edge with a finger: a curved part and a straight part."), [f"Eq(2*pi*{r}*Rational({a},360) + 2*{r}, Rational('{c}')*pi + {2*r})"], fig=fig)


@E.kind("explain", 3, [(5, 2), (9, 3), (20, Q(1, 2))])
def _(r, e):
    v = 2 * Q(e)
    return P(f"Тойргийн радиус ${r}$ см. Радиусыг нь ${num(e)}$ см-ээр уртасгавал тойргийн урт хэдэн см-ээр нэмэгдэх вэ? Хариуг $\\pi$-ээр илэрхийлээрэй.", f"A circle has radius ${r}$ cm. If the radius is made ${num(e)}$ cm longer, by how many cm does the circumference grow? Give the answer in terms of $\\pi$.",
             np(v), [(np(2 * (r + Q(e))), "part-missed", ("Энэ нь шинэ тойргийн урт. Өөрчлөлтийг олно.", "That is the new circumference. The change is wanted.")), (np(e), "diameter-for-radius"), (n(e), "scale-added", ("Тойргийн урт радиустай ижил хэмжээгээр нэмэгдэхгүй.", "The circumference does not grow by the same amount as the radius.")), (np((r + Q(e)) ** 2 - r * r), "area-for-circumference")],
             (f"$2\\pi \\cdot {num(r+Q(e))} - 2\\pi \\cdot {r} = 2\\pi \\cdot {num(e)} = {pi(v)}$ см. Өөрчлөлт анхны радиусаас хамаарахгүй.", f"$2\\pi \\cdot {num(r+Q(e))} - 2\\pi \\cdot {r} = 2\\pi \\cdot {num(e)} = {pi(v)}$ cm. The change does not depend on the first radius."),
             ("Хуучин ба шинэ уртыг бичээд хасаарай.", "Write the old and the new circumference and subtract."), [f"Eq(2*pi*({r} + Rational('{e}')) - 2*pi*{r}, Rational('{v}')*pi)"])


@E.kind("compare", 4, [(4, 8, 10), (6, 4, 20), (2, 6, 50)])
def _(a, b, u):
    D_ = a + b
    v = Q(D_ * u, 2)
    k = max(a, b) // 2 + 1
    path1 = circ(D_ / 2, k, D_ / 2, 180, 0)
    path2 = circ(a / 2, k, a / 2, 180, 360) + circ(a + b / 2, k, b / 2, 180, 360)[1:]
    return P(f"$A$-аас $B$ хүрэх хоёр зам бий: дээд талынх нь нэг том хагас тойрог, доод талынх нь хоёр жижиг хагас тойрог. {CELL[0]} ${u}$ м. Аль зам урт вэ? Урт тус бүрийг $\\pi$-ээр илэрхийлээрэй.",
             f"Two paths lead from $A$ to $B$: the upper one is one large half circle, the lower one is two small half circles. {CELL[1]} is ${u}$ m. Which path is longer? Give each length in terms of $\\pi$.",
             (f"Тэнцүү, тус бүр ${pi(v)}$ м", f"Equal, each ${pi(v)}$ m"), [((f"Дээд зам, ${pi(v)}$ м ба ${pi(Q(max(a,b)*u,2))}$ м", f"The upper path, ${pi(v)}$ m and ${pi(Q(max(a,b)*u,2))}$ m"), "part-missed", ("Доод замд хоёр хагас тойрог бий.", "The lower path has two half circles.")),
                                                                 ((f"Доод зам, ${pi(v)}$ м ба ${pi(2*v)}$ м", f"The lower path, ${pi(v)}$ m and ${pi(2*v)}$ m"), "whole-circle"), ((f"Тэнцүү, тус бүр ${pi(2*v)}$ м", f"Equal, each ${pi(2*v)}$ m"), "whole-circle", ("Зам бүтэн тойрог биш, хагас тойрог.", "The path is half a circle, not a whole one."))],
             (f"Дээд: $\\pi \\cdot {D_*u} \\div 2 = {pi(v)}$ м. Доод: $\\pi \\cdot {a*u} \\div 2 + \\pi \\cdot {b*u} \\div 2 = {pi(v)}$ м. Жижиг диаметрүүдийн нийлбэр том диаметртэй тэнцүү тул замууд тэнцүү.", f"Upper: $\\pi \\cdot {D_*u} \\div 2 = {pi(v)}$ m. Lower: $\\pi \\cdot {a*u} \\div 2 + \\pi \\cdot {b*u} \\div 2 = {pi(v)}$ m. The small diameters add up to the large one, so the paths are equal."),
             ("Гурван диаметрийг тороос уншаарай.", "Read the three diameters from the grid."), [f"Eq(pi*{D_*u}/2, pi*{a*u}/2 + pi*{b*u}/2)", f"Eq(pi*{D_*u}/2, {v}*pi)"],
             fig=grid(D_ + 1, int(k + D_ / 2 + 1), [path1, path2], [(0, k, "A"), (D_, k, "B")]))


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Дугуйн талбай", "Area of a circle"),
          ("$A = \\pi r^2$. Радиусыг эхэлж квадрат зэрэгт дэвшүүлнэ.", "$A = \\pi r^2$. Square the radius first."),
          ("Дугуй, түүний хэсэг, цагирагийн талбайг олох, талбайгаас радиус олох.", "Find areas of circles, parts of circles and rings, and go back from area to radius."),
          ("Диаметр өгсөн бол эхлээд хоёрт хувааж радиус болгоно.", "If the diameter is given, halve it first to get the radius."))


@G_.kind("stripped-drill", 1, [("fence", 6), ("grass", 9), ("lace", 40)])
def _(mode, r):
    L = (f"Тойргийн урт, $2\\pi \\cdot {r}$", f"Circumference, $2\\pi \\cdot {r}$")
    S = (f"Дугуйн талбай, $\\pi \\cdot {r}^2$", f"Area, $\\pi \\cdot {r}^2$")
    L2 = (f"Дугуйн талбай, $2\\pi \\cdot {r}$", f"Area, $2\\pi \\cdot {r}$")
    S2 = (f"Тойргийн урт, $\\pi \\cdot {r}^2$", f"Circumference, $\\pi \\cdot {r}^2$")
    st = {"fence": (f"Радиус нь ${r}$ м дугуй цэцэрлэгийг тойруулж хашаа татна.", f"A fence goes around a circular garden of radius ${r}$ m."),
          "grass": (f"Радиус нь ${r}$ м дугуй талбайг бүхэлд нь зүлэгжүүлнэ.", f"A circular field of radius ${r}$ m is to be covered with grass."),
          "lace": (f"Радиус нь ${r}$ см дугуй ширээний бүтээлгийн захыг тойруулж тууз оёно.", f"Ribbon is sewn around the edge of a round tablecloth of radius ${r}$ cm.")}[mode]
    ln = mode != "grass"
    return P(st[0] + " Тойргийн урт, дугуйн талбай хоёрын аль нь хэрэгтэй вэ? Үржвэрийг нь бичээрэй, утгыг нь бодох хэрэггүй.", st[1] + " Is the circumference or the area needed? Write the product, but do not work it out.",
             L if ln else S, [(S if ln else L, "area-for-circumference", ("Энэ нь талбайн томьёо, гэхдээ энд ирмэгийг тойрсон урт хэрэгтэй.", "That is the area formula, but here the length around the edge is needed.") if ln else ("Энэ нь уртын томьёо, гэхдээ энд бүрхэх талбай хэрэгтэй.", "That is the length formula, but here the area to be covered is needed.")), (L2, "area-for-circumference"), (S2, "area-for-circumference")],
             (f"Ирмэгийг тойрсон урт хэрэгтэй: $2\\pi r = 2\\pi \\cdot {r}$.", f"The length around the edge is needed: $2\\pi r = 2\\pi \\cdot {r}$.") if ln else (f"Гадаргууг бүрхэх тул талбай хэрэгтэй: $\\pi r^2 = \\pi \\cdot {r}^2$.", f"The surface is covered, so the area is needed: $\\pi r^2 = \\pi \\cdot {r}^2$."),
             ("Ирмэгийг тойрох уу, дотор талыг дүүргэх үү?", "Does it go around the edge, or fill the inside?"), [f"Eq({2*r}, 2*{r})" if ln else f"Eq({r*r}, {r}**2)", f"Ne(2*pi*{r}, pi*{r}**2)"])


@G_.kind("figure", 1, [(1, 6), (1, 8), (2, 5)])
def _(x, d):
    r = Q(d, 2)
    y = int(r) + 1 if d % 2 == 0 else 3
    f = lambda v: (f"${pi(v)}$ см²", f"${pi(v)}$ cm²")
    return P(f"$AB$ нь дугуйн диаметр. {CELL[0]} $1$ см. Дугуйн талбайг $\\pi$-ээр илэрхийлээрэй.", f"$AB$ is a diameter of the circle. {CELL[1]} is $1$ cm. Give the area of the circle in terms of $\\pi$.",
             f(r * r), [(f(d * d), "diameter-for-radius"), (f(d), "area-for-circumference"), (f(2 * d), "area-for-circumference"), (f(r), "square-forgotten")],
             (f"$d = {d}$ см, $r = {num(r)}$ см. $A = \\pi \\cdot {num(r)}^2 = {pi(r*r)}$ см².", f"$d = {d}$ cm and $r = {num(r)}$ cm. $A = \\pi \\cdot {num(r)}^2 = {pi(r*r)}$ cm²."),
             ("$AB$ хэрчмийн хагас нь юу вэ?", "What is half of $AB$?"), [f"Eq(pi*Rational({x + d} - {x}, 2)**2, Rational('{r*r}')*pi)"],
             fig=grid(x + d + 1, y + int(r) + 1, [circ(x + d / 2, y, d / 2), [(x, y), (x + d, y)]], [(x, y, "A"), (x + d, y, "B")]))


@G_.kind("direct", 2, [(14,), (28,), (42,)])
def _(d):
    r = d // 2
    v = Q(22, 7) * r * r
    return P(f"Дугуй хивсний диаметр ${d}$ дм. $\\pi \\approx \\frac{{22}}{{7}}$ гэж аваад талбайг нь дм²-ээр олоорой.", f"A round carpet is ${d}$ dm in diameter. Taking $\\pi \\approx \\frac{{22}}{{7}}$, find its area in dm².",
             n(v), [(n(4 * v), "diameter-for-radius"), (n(Q(22, 7) * d), "area-for-circumference"), (n(2 * v), "arithmetic", ("Радиусыг квадрат зэрэгт дэвшүүлэх үйлдлээ шалгаарай.", "Check the squaring of the radius.")), (n(Q(22, 7) * r), "square-forgotten")],
             (f"$r = {d} \\div 2 = {r}$ дм. $A \\approx \\frac{{22}}{{7}} \\cdot {r} \\cdot {r} = {num(v)}$ дм².", f"$r = {d} \\div 2 = {r}$ dm. $A \\approx \\frac{{22}}{{7}} \\cdot {r} \\cdot {r} = {num(v)}$ dm²."),
             ("Томьёонд диаметр биш, радиус орно.", "The formula uses the radius, not the diameter."), [f"Eq(Rational(22,7)*Rational({d},2)**2, {v})"])


@G_.kind("reverse", 2, [(49,), (81,), (144,)])
def _(s):
    r = int(round(s ** 0.5))
    f = lambda v: (f"${pi(v)}$ м", f"${pi(v)}$ m")
    return P(f"Дугуй зүлгийн талбай ${s}\\pi$ м². Зүлгийг тойрсон замын уртыг $\\pi$-ээр илэрхийлээрэй.", f"A circular lawn has area ${s}\\pi$ m². Give the distance around it in terms of $\\pi$.",
             f(2 * r), [(f(r), "diameter-for-radius"), (f(s), "area-for-circumference"), (f(2 * s), "square-not-undone", ("Талбайгаас эхлээд радиусыг олно: $r^2$ биш, $r$ хэрэгтэй.", "Find the radius from the area first: $r$ is needed, not $r^2$.")), (f(Q(s, 2)), "square-not-undone", ("Хоёрт хуваах биш, квадрат язгуур гаргана.", "Take the square root, do not halve."))],
             (f"$\\pi r^2 = {s}\\pi$, $r^2 = {s}$, $r = {r}$ м. $C = 2\\pi \\cdot {r} = {pi(2*r)}$ м.", f"$\\pi r^2 = {s}\\pi$, $r^2 = {s}$, $r = {r}$ m. $C = 2\\pi \\cdot {r} = {pi(2*r)}$ m."),
             ("Эхлээд радиусыг олоорой.", "Find the radius first."), [f"Eq(pi*{r}**2, {s}*pi)", f"Eq(2*pi*{r}, {2*r}*pi)"])


@G_.kind("figure", 2, [(180, 4), (90, 6), (270, 4)])
def _(a, r):
    fr = Q(a, 360)
    v = fr * r * r
    f = lambda t: (f"${pi(t)}$ см²", f"${pi(t)}$ cm²")
    nm = {180: ("хагасыг", "one half", "\\frac{1}{2}"), 90: ("дөрөвний нэгийг", "one quarter", "\\frac{1}{4}"), 270: ("дөрөвний гурвыг", "three quarters", "\\frac{3}{4}")}[a]
    if a == 270:
        fig = grid(2 * r + 2, 2 * r + 2, [[(1 + r, 1 + r)] + circ(1 + r, 1 + r, r, 90, 360) + [(1 + r, 1 + r)]])
    elif a == 180:
        fig = grid(2 * r + 2, r + 2, [circ(1 + r, 1, r, 0, 180) + [(1 + 2 * r, 1)]])
    else:
        fig = grid(r + 2, r + 2, [[(1, 1)] + circ(1, 1, r, 0, 90) + [(1, 1)]])
    return P(f"Зурагт дугуйн {nm[0]} үзүүлэв. {CELL[0]} $1$ см. Энэ дүрсийн талбайг $\\pi$-ээр илэрхийлээрэй.", f"The figure is {nm[1]} of a circle. {CELL[1]} is $1$ cm. Give the area of the figure in terms of $\\pi$.",
             f(v), [(f(r * r), "whole-circle", ("Бүтэн дугуйг авчээ. Зөвхөн зурсан хэсгийг тооцно.", "The whole circle was taken. Count only the part that is drawn.")), (f(2 * r * fr), "area-for-circumference"), (f(4 * v), "diameter-for-radius"), (f(r), "square-forgotten"), (f(v + 1), "arithmetic")],
             (f"$r = {r}$ см. Бүтэн дугуй ${pi(r*r)}$ см². ${nm[2]} \\cdot {pi(r*r)} = {pi(v)}$ см².", f"$r = {r}$ cm. The whole circle is ${pi(r*r)}$ cm². ${nm[2]} \\cdot {pi(r*r)} = {pi(v)}$ cm²."),
             ("Эхлээд бүтэн дугуйн талбайг олоорой.", "Find the area of the whole circle first."), [f"Eq(Rational({a},360)*pi*{r}**2, {v}*pi)"], fig=fig)


@G_.kind("figure", 3, [(3, 5), (2, 4), (4, 5)])
def _(r, R_):
    v = R_ * R_ - r * r
    f = lambda t: (f"${pi(t)}$ м²", f"${pi(t)}$ m²")
    c = R_ + 1
    return P(f"Дугуй усан сангийн эргэн тойронд зам тавьжээ. Дотор тойрог нь усан сангийн, гадна тойрог нь замын хил. {CELL[0]} $1$ м. Замын талбайг $\\pi$-ээр илэрхийлээрэй.", f"A path runs around a circular pool. The inner circle is the edge of the pool and the outer circle is the edge of the path. {CELL[1]} is $1$ m. Give the area of the path in terms of $\\pi$.",
             f(v), [(f((R_ - r) ** 2), "square-forgotten", ("Радиусуудыг биш, талбайнуудыг хасна.", "Subtract the areas, not the radii.")), (f(R_ * R_), "part-missed", ("Усан сангийн талбайг хасаагүй байна.", "The area of the pool was not removed.")), (f(R_ * R_ + r * r), "added-not-subtracted"), (f(2 * (R_ - r)), "area-for-circumference")],
             (f"Гадна радиус ${R_}$ м, дотор радиус ${r}$ м. $\\pi \\cdot {R_}^2 - \\pi \\cdot {r}^2 = {pi(R_*R_)} - {pi(r*r)} = {pi(v)}$ м².", f"The outer radius is ${R_}$ m and the inner radius is ${r}$ m. $\\pi \\cdot {R_}^2 - \\pi \\cdot {r}^2 = {pi(R_*R_)} - {pi(r*r)} = {pi(v)}$ m²."),
             ("Том дугуйгаас жижиг дугуйг хасаарай.", "Take the small circle away from the large one."), [f"Eq(pi*{R_}**2 - pi*{r}**2, {v}*pi)"],
             fig=grid(2 * R_ + 2, 2 * R_ + 2, [circ(c, c, R_), circ(c, c, r)], [(c, c)]))


@G_.kind("compare", 3, [(40, 28, 2), (30, 20, 2), (50, 30, 3)])
def _(D_, d, k):
    a, b = Q(D_, 2) ** 2, k * Q(d, 2) ** 2
    v = abs(a - b)
    one = a > b
    kn = {2: ("хоёр", "two"), 3: ("гурван", "three")}[k]
    big_, small = ("Нэг том пицца", "One large pizza"), (f"{kn[0].capitalize()} жижиг пицца", f"{kn[1].capitalize()} small pizzas")
    g, o = (big_, small) if one else (small, big_)
    f = lambda t, x: (f"{t[0]}, ${pi(x)}$ см²", f"{t[1]}, ${pi(x)}$ cm²")
    return P(f"Диаметр нь ${D_}$ см нэг том пицца, диаметр нь ${d}$ см {kn[0]} жижиг пиццаны алиных нь нийт талбай их вэ? Зөрүүг $\\pi$-ээр илэрхийлээрэй.", f"Which has the larger total area, one large pizza ${D_}$ cm in diameter or {kn[1]} small pizzas each ${d}$ cm in diameter? Give the difference in terms of $\\pi$.",
             f(g, v), [(f(o, v), "wrong-idea", ("Аль талбай нь их болохыг дахин жишээрэй.", "Compare the two areas again.")), (f(small, abs(k * d - D_)), "area-for-circumference", ("Диаметрүүдийг биш, талбайнуудыг жишнэ.", "Compare the areas, not the diameters.")), (f(g, 4 * v), "diameter-for-radius")],
             (f"Том нь $\\pi \\cdot {num(Q(D_,2))}^2 = {pi(a)}$ см², жижгүүд нь ${k} \\cdot \\pi \\cdot {num(Q(d,2))}^2 = {pi(b)}$ см². Зөрүү ${pi(v)}$ см².", f"The large one is $\\pi \\cdot {num(Q(D_,2))}^2 = {pi(a)}$ cm² and the small ones are ${k} \\cdot \\pi \\cdot {num(Q(d,2))}^2 = {pi(b)}$ cm². The difference is ${pi(v)}$ cm²."),
             ("Радиус бүрийг олж, талбайнуудыг тусад нь бодоорой.", "Find each radius and work out the areas separately."), [f"Eq(Abs(pi*Rational({D_},2)**2 - {k}*pi*Rational({d},2)**2), {v}*pi)", f"pi*Rational({D_},2)**2 {'>' if one else '<'} {k}*pi*Rational({d},2)**2"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Нийлмэл дүрс ба призм", "Composite figures and prisms"),
         ("Дүрсийг мэддэг хэсгүүдэд хуваагаад нэмнэ, эсвэл илүүг нь хасна.", "Split the figure into parts you know and add them, or subtract what is missing."),
         ("Нийлмэл дүрсийн талбай, призмийн эзэлхүүн ба гадаргуу, биеийн огтлолыг олох.", "Find areas of composite figures, volume and surface of prisms, and cross-sections."),
         ("Эзэлхүүн нь суурийн талбайг өндрөөр үржүүлсэнтэй, гадаргуу нь бүх талсын талбайн нийлбэртэй тэнцүү.", "Volume is base area times height. Surface area is the sum of the areas of all faces."))


@G.kind("figure", 1, [(8, 5, 3), (6, 4, 4), (10, 6, 3)])
def _(w, h, t):
    v = w * h + Q(w * t, 2)
    pts = {"p": (0, 0), "q": (w, 0), "r": (w, h), "s": (w / 2, h + t), "t": (0, h), "m": (w / 2, h)}
    fig = geo(pts, [seg("p", "q", w), seg("q", "r", h), seg("r", "s"), seg("s", "t"), seg("t", "p"), seg("t", "r", dashed=True), seg("s", "m", t, dashed=True), ang("p", "q", "t"), ang("m", "r", "s")])
    return P("Байшингийн урд хана тэгш өнцөгт ба гурвалжнаас бүтнэ. Хэмжээс нь метрээр. Ханын талбай хэдэн м² вэ?", "The front wall of a house is a rectangle with a triangle on top. The measures are in metres. What is the area of the wall in m²?",
             n(v), [(n(w * h + w * t), "half-forgotten"), (n(w * h), "part-missed"), (n(w * (h + t) + Q(w * t, 2)), "part-doubled"), (n(w + h + t), "area-for-circumference", ("Уртуудыг нэмжээ. Талбайг олно.", "The lengths were added. The area is wanted."))],
             (f"Тэгш өнцөгт ${w} \\cdot {h} = {w*h}$, гурвалжин $\\frac{{1}}{{2}} \\cdot {w} \\cdot {t} = {num(Q(w*t,2))}$. Нийт ${num(v)}$ м².", f"The rectangle is ${w} \\cdot {h} = {w*h}$ and the triangle is $\\frac{{1}}{{2}} \\cdot {w} \\cdot {t} = {num(Q(w*t,2))}$. Together, ${num(v)}$ m²."),
             ("Гурвалжны суурь тэгш өнцөгтийн өргөнтэй тэнцүү.", "The base of the triangle is as long as the rectangle is wide."), [f"Eq({w}*{h} + Rational({w}*{t}, 2), {v})"], fig=fig)


@G.kind("figure", 2, [(8, 6, 2, 5, 4), (10, 7, 3, 5, 4), (6, 6, 3, 4, 4)])
def _(w, h, r, cx, cy):
    f = lambda a, c: (f"${a} - {pi(c)}$ см²", f"${a} - {pi(c)}$ cm²")
    return P(f"Тэгш өнцөгт цааснаас дугуй хэсгийг хайчилж авчээ. {CELL[0]} $1$ см. Үлдсэн цаасны талбайг $\\pi$-ээр илэрхийлээрэй.", f"A circle is cut out of a rectangular sheet of paper. {CELL[1]} is $1$ cm. Give the area of the remaining paper in terms of $\\pi$.",
             f(w * h, r * r), [((f"${w*h} + {pi(r*r)}$ см²", f"${w*h} + {pi(r*r)}$ cm²"), "added-not-subtracted"), (f(w * h, 2 * r), "area-for-circumference") if r != 2 else (f(w * h, r), "square-forgotten"), (f(w * h, 4 * r * r), "diameter-for-radius"), (f(2 * (w + h), r * r), "area-for-circumference", ("Тэгш өнцөгтийн периметр биш, талбай хэрэгтэй.", "The area of the rectangle is needed, not its perimeter."))],
             (f"Тэгш өнцөгт ${w} \\cdot {h} = {w*h}$ см², дугуй $\\pi \\cdot {r}^2 = {pi(r*r)}$ см². Үлдсэн нь ${w*h} - {pi(r*r)}$ см².", f"The rectangle is ${w} \\cdot {h} = {w*h}$ cm² and the circle is $\\pi \\cdot {r}^2 = {pi(r*r)}$ cm². What remains is ${w*h} - {pi(r*r)}$ cm²."),
             ("Нийт талбайгаас нүхний талбайг хасаарай.", "Take the area of the hole from the whole area."), [f"Eq({w}*{h} - pi*{r}**2, {w*h} - {r*r}*pi)"],
             fig=grid(w + 2, h + 2, [box(1, 1, w + 1, h + 1), circ(cx, cy, r)], [(cx, cy)]))


@G.kind("figure", 2, [(4, 2, 10), (5, 3, 10), (6, 2, 20)])
def _(w, r, u):
    a, c = w * 2 * r * u * u, r * r * u * u
    f = lambda x, y: (f"${num(x)} + {pi(y)}$ м²", f"${num(x)} + {pi(y)}$ m²")
    path = [(1 + r, 1), (1 + r + w, 1)] + circ(1 + r + w, 1 + r, r, -90, 90)[1:] + [(1 + r, 1 + 2 * r)] + circ(1 + r, 1 + r, r, 90, 270)[1:]
    return P(f"Цэнгэлдэхийн талбай нь тэгш өнцөгт ба хоёр хагас дугуйгаас бүтнэ. {CELL[0]} ${u}$ м. Нийт талбайг $\\pi$-ээр илэрхийлээрэй.", f"A sports ground is a rectangle with a half circle at each end. {CELL[1]} is ${u}$ m. Give the total area in terms of $\\pi$.",
             f(a, c), [(f(a, Q(c, 2)), "part-missed", ("Хагас дугуй хоёр байна.", "There are two half circles.")), (f(a, 4 * c), "diameter-for-radius"), (f(a, 2 * c), "whole-circle", ("Хоёр хагас нийлээд нэг бүтэн дугуй болно.", "The two halves make one whole circle.")), (f(Q(a, 2), c), "arithmetic", ("Тэгш өнцөгтийн өндөр радиус биш, диаметртэй тэнцүү.", "The height of the rectangle is the diameter, not the radius."))],
             (f"Тэгш өнцөгт ${w*u} \\cdot {2*r*u} = {num(a)}$ м². Хоёр хагас дугуй нийлээд радиус нь ${r*u}$ м бүтэн дугуй: $\\pi \\cdot {r*u}^2 = {pi(c)}$ м². Нийт ${num(a)} + {pi(c)}$ м².", f"The rectangle is ${w*u} \\cdot {2*r*u} = {num(a)}$ m². The two half circles make one circle of radius ${r*u}$ m: $\\pi \\cdot {r*u}^2 = {pi(c)}$ m². In all, ${num(a)} + {pi(c)}$ m²."),
             ("Хоёр хагас дугуйг нийлүүлбэл ямар дүрс болох вэ?", "What do the two half circles make together?"), [f"Eq({w*u}*{2*r*u} + 2*pi*{r*u}**2/2, {a} + {c}*pi)"], fig=grid(w + 2 * r + 2, 2 * r + 2, [path]))


@G.kind("direct", 1, [(6, 5, 4), (8, 3, 4), (10, 2, 5)])
def _(w, h, d):
    v = 2 * (w * h + w * d + h * d)
    return P("Хайрцгийн гадаргуугийн талбайг олоорой. Хэмжээс нь сантиметрээр, хариу нь см²-ээр байна.", "Find the surface area of the box. The measures are in centimetres and the answer is in cm².",
             n(v), [(n(v // 2), "faces-once"), (n(w * h * d), "volume-for-surface"), (n(v - w * d), "part-missed", ("Нэг талсыг орхижээ. Хайрцаг зургаан талстай.", "One face is left out. A box has six faces.")), (n(4 * (w + h + d)), "area-for-circumference", ("Энэ нь бүх ирмэгийн уртын нийлбэр.", "That is the total length of the edges."))],
             (f"$2 \\cdot ({w} \\cdot {h} + {w} \\cdot {d} + {h} \\cdot {d}) = 2 \\cdot {v//2} = {v}$ см².", f"$2 \\cdot ({w} \\cdot {h} + {w} \\cdot {d} + {h} \\cdot {d}) = 2 \\cdot {v//2} = {v}$ cm²."),
             ("Зургаан талс гурван хос болно.", "The six faces come in three pairs."), [f"Eq(2*({w}*{h} + {w}*{d} + {h}*{d}), {v})"], fig=solid(w, h, d, (w, h, d)))


@G.kind("reverse", 2, [(5, 6, 12), (4, 9, 7), (8, 6, 15)])
def _(a, b, L):
    B_ = a * b // 2
    V = B_ * L
    return P(f"Гурвалжин суурьтай шулуун призмийн эзэлхүүн ${V}$ см³. Суурийн катетууд нь ${a}$ см ба ${b}$ см. Призмийн өндөр $x$ хэдэн см вэ?", f"A right prism with a triangular base has volume ${V}$ cm³. The legs of the base are ${a}$ cm and ${b}$ cm. How many cm is the height $x$ of the prism?",
             n(L), [(n(Q(L, 2)), "half-forgotten"), (n(2 * L), "arithmetic", ("Хоёр дахин их гарчээ. $\\frac{1}{2}$-ийг нэг л удаа хэрэглэнэ.", "This is twice the answer. Use $\\frac{1}{2}$ only once.")), (n(Q(V, a + b)) if (V % (a + b) == 0) else n(L + 1), "scale-added" if V % (a + b) == 0 else "arithmetic", ("Суурийн талбайд хуваана, катетуудын нийлбэрт биш.", "Divide by the base area, not by the sum of the legs.") if V % (a + b) == 0 else ("Хуваах үйлдлээ шалгаарай.", "Check the division.")), (n(B_), "part-missed", ("Энэ нь суурийн талбай.", "That is the area of the base."))],
             (f"Суурийн талбай $\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {B_}$ см². $x = {V} \\div {B_} = {L}$ см.", f"The base area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {B_}$ cm². $x = {V} \\div {B_} = {L}$ cm."),
             ("Призмийн суурь нь тэгш өнцөгт гурвалжин. Талбайг нь эхэлж олоорой.", "The base is a right triangle. Find its area first."), [f"Eq(Rational({a}*{b},2)*{L}, {V})"], fig=solid(b, a, L, (b, a, "x"), front="tri"))


@G.kind("figure", 3, [(3, 4, 5, 6), (6, 8, 10, 5), (5, 12, 13, 4)])
def _(a, b, c, L):
    v = a * b + (a + b + c) * L
    pts = {"p": (0, 0), "q": (a, 0), "r": (a + b, 0), "s": (a + b + c, 0), "t": (a + b + c, L), "u": (a + b, L), "v": (a, L), "w": (0, L), "y": (a, L + a), "z": (a, -a)}
    fig = geo(pts, [seg("p", "q", a), seg("q", "r"), seg("r", "s", c), seg("s", "t", L), seg("t", "u"), seg("u", "v", b), seg("v", "w"), seg("w", "p"), seg("q", "v", dashed=True), seg("r", "u", dashed=True), seg("v", "y"), seg("y", "u"), seg("q", "z"), seg("z", "r"), ang("v", "u", "y"), ang("q", "r", "z"), ang("p", "q", "w")], height=220, size=10)
    return P("Гурвалжин призмийн дэлгээсийг зурагт үзүүлэв. Хэмжээс нь сантиметрээр. Призмийн гадаргуугийн талбай хэдэн см² вэ?", "The figure shows the net of a triangular prism, measured in centimetres. What is the surface area of the prism in cm²?",
             n(v), [(n((a + b + c) * L), "part-missed", ("Хоёр гурвалжинг орхижээ.", "The two triangles are left out.")), (n(v - a * b // 2), "part-missed", ("Гурвалжин хоёр байна.", "There are two triangles.")), (n(v + a * b), "half-forgotten"), (n(a * b // 2 * L), "volume-for-surface")],
             (f"Гурван тэгш өнцөгт: $({a} + {b} + {c}) \\cdot {L} = {(a+b+c)*L}$. Хоёр гурвалжин: $2 \\cdot \\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {a*b}$. Нийт ${v}$ см².", f"Three rectangles: $({a} + {b} + {c}) \\cdot {L} = {(a+b+c)*L}$. Two triangles: $2 \\cdot \\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {a*b}$. In all, ${v}$ cm²."),
             ("Дэлгээсийг эвхэхэд гурвалжны богино катет аль ирмэгтэй нийлэх вэ?", "When the net is folded, which edge does the short leg of the triangle meet?"), [f"Eq(({a} + {b} + {c})*{L} + 2*Rational({a}*{b},2), {v})", f"Eq({a}**2 + {b}**2, {c}**2)"], fig=fig)


@G.kind("recall", 2, [("pyr",), ("apex",), ("prism",)])
def _(mode):
    sq, big_, tri, rect = ("Квадрат, тал нь суурийн талын хагастай тэнцүү", "A square with sides half as long as those of the base"), ("Суурьтай тэнцүү квадрат", "An equal square"), ("Гурвалжин", "A triangle"), ("Тэгш өнцөгт", "A rectangle")
    eqt, smt = ("Суурьтай тэнцүү гурвалжин", "A triangle equal to the base"), ("Сууриас жижиг гурвалжин", "A triangle smaller than the base")
    if mode == "pyr":
        q = ("Квадрат суурьтай пирамидыг өндрийнх нь дундуур суурьтай параллель хавтгайгаар огтлов. Огтлолын хэлбэр, хэмжээ суурьтай харьцуулахад ямар байх вэ?", "A pyramid with a square base is cut at half its height by a plane parallel to the base. How do the shape and size of the section compare with the base?")
        return P(*q, sq, [(big_, "wrong-face", ("Пирамид дээшлэх тусам нарийсна.", "A pyramid gets narrower towards the top.")), (tri, "wrong-face"), (rect, "wrong-idea", ("Огтлол суурийнхаа хэлбэрийг хадгална.", "The section keeps the shape of the base."))],
                 ("Суурьтай параллель огтлол суурийн хэлбэрийг хадгална. Өндрийн дундуур огтолсон тул огтлолын тал суурийн талын хагастай тэнцүү.", "A section parallel to the base has the shape of the base. The cut is at half the height, so each side of the section is half a side of the base."), ("Пирамид дээшлэх тусам яаж өөрчлөгдөх вэ?", "What happens to a pyramid as you go up?"), None)
    if mode == "apex":
        q = ("Квадрат суурьтай пирамидыг оройг нь дайрсан, суурьт перпендикуляр хавтгайгаар огтлов. Ямар дүрс гарах вэ?", "A pyramid with a square base is cut by a plane through its top point, perpendicular to the base. What shape is the section?")
        return P(*q, tri, [(("Квадрат", "A square"), "wrong-face", ("Суурьтай параллель огтлол квадрат болно. Энэ хавтгай суурьт перпендикуляр.", "A section parallel to the base is a square. This plane is perpendicular to the base.")), (rect, "wrong-face", ("Хавтгай оройг дайрдаг тул огтлолын хоёр тал орой дээр нийлнэ.", "The plane passes through the top, so two sides of the section meet there.")), (("Трапец", "A trapezoid"), "wrong-idea", ("Хавтгай оройг дайрахад дээд талын хоёр ирмэг нэг цэгт уулзана.", "The plane passes through the top, so two sides of the section meet in one point."))],
                 ("Хавтгай оройг дайрч, суурийг нэг хэрчмээр огтолно. Орой ба хэрчмийн хоёр төгсгөл гурвалжин үүсгэнэ.", "The plane contains the top point and meets the base in a segment. The top and the two ends of the segment make a triangle."), ("Огтлол хэдэн оройтой байх вэ?", "How many corners does the section have?"), None)
    q = ("Гурвалжин суурьтай шулуун призмийг суурьтай нь параллель хавтгайгаар огтлов. Огтлолын хэлбэр, хэмжээ суурьтай харьцуулахад ямар байх вэ?", "A right prism with a triangular base is cut by a plane parallel to the base. How do the shape and size of the section compare with the base?")
    return P(*q, eqt, [(smt, "wrong-face", ("Призм пирамид шиг нарийсдаггүй.", "A prism does not narrow like a pyramid.")), (rect, "wrong-face"), (("Квадрат", "A square"), "wrong-idea")],
             ("Призм дээшлэхдээ нарийсдаггүй тул суурьтай параллель огтлол суурьтайгаа тэнцүү.", "A prism is the same at every height, so a section parallel to the base is equal to the base."), ("Призмийг нимгэн зүсмэгүүдэд хуваавал зүсмэгүүд ялгаатай юу?", "If a prism is cut into thin slices, do the slices differ?"), None)


@G.kind("figure", 3, [(8, 5, 6, "base"), (9, 4, 7, "side"), (7, 6, 5, "front")])
def _(w, h, d, mode):
    x, y = {"base": (w, d), "side": (d, h), "front": (w, h)}[mode]
    o = [t for t in ((w, d), (d, h), (w, h)) if t != (x, y)]
    return P("Тэгш өнцөгт хайрцгийг нэг талстай нь параллель хавтгайгаар огтолжээ. Огтлолыг өнгөөр тэмдэглэв, хэмжээс нь сантиметрээр. Огтлолын талбай хэдэн см² вэ?", "A rectangular box is cut by a plane parallel to one of its faces. The section is drawn in colour and the measures are in centimetres. What is the area of the section in cm²?",
             n(x * y), [(n(o[0][0] * o[0][1]), "wrong-face"), (n(o[1][0] * o[1][1]), "wrong-face"), (n(2 * (x + y)), "area-for-circumference", ("Энэ нь огтлолын периметр.", "That is the perimeter of the section.")), (n(w * h * d), "volume-for-surface", ("Энэ нь хайрцгийн эзэлхүүн.", "That is the volume of the box."))],
             (f"Огтлол нь ${x}$ см ба ${y}$ см талтай тэгш өнцөгт: ${x} \\cdot {y} = {x*y}$ см².", f"The section is a rectangle with sides ${x}$ cm and ${y}$ cm: ${x} \\cdot {y} = {x*y}$ cm²."),
             ("Огтлол аль талстай тэнцүү вэ?", "Which face is the section equal to?"), [f"Eq(Rational({w}*{h}*{d}, {w*h*d//(x*y)}), {x*y})", f"Eq({x}*{y}, {x*y})"], fig=solid(w, h, d, (w, h, d), extra=mode))


@G.kind("modelling", 3, [(50, 40, 30, 5), (60, 30, 40, 10), (80, 50, 45, 5)])
def _(a, b, h, g):
    V = a * b * (h - g)
    v = Q(V, 1000)
    return P(f"Аквариумын урт ${a}$ см, өргөн ${b}$ см, өндөр ${h}$ см. Усыг дээд ирмэгээс нь ${g}$ см доогуур хийжээ. Аквариумд хэдэн литр ус байна вэ? ($1$ л $= 1000$ см³)", f"An aquarium is ${a}$ cm long, ${b}$ cm wide and ${h}$ cm high. The water comes up to ${g}$ cm below the top edge. How many litres of water are in it? ($1$ L $= 1000$ cm³)",
             n(v), [(n(Q(a * b * h, 1000)), "part-missed", ("Дээд талын хоосон зайг хасаагүй байна.", "The empty space at the top was not removed.")), (n(Q(a * b * g, 1000)), "other-angle", ("Энэ нь хоосон хэсгийн эзэлхүүн.", "That is the volume of the empty part.")), (n(v * 10), "unit-conversion", ("$1$ л нь $1000$ см³.", "$1$ L is $1000$ cm³.")), (n(V), "unit-conversion", ("Литр болгож шилжүүлээгүй байна.", "The result was not changed to litres."))],
             (f"Усны өндөр ${h} - {g} = {h-g}$ см. Эзэлхүүн ${a} \\cdot {b} \\cdot {h-g} = {num(V)}$ см³ $= {num(v)}$ л.", f"The water is ${h} - {g} = {h-g}$ cm deep. The volume is ${a} \\cdot {b} \\cdot {h-g} = {num(V)}$ cm³ $= {num(v)}$ L."),
             ("Усны өндөр нь аквариумын өндрөөс бага.", "The water is not as high as the aquarium."), [f"Eq(Rational({a}*{b}*({h}-{g}), 1000), {v})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олоорой", "Find the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Алдааг нэрлээд, зөв хариуг бичээрэй.", "Each solution has one mistake. Name it and give the right answer."),
         ("Бусдын бодолтоос алдаа олж засах.", "Find and correct the mistake in someone's solution."),
         ("Алхам бүрийг өөрөө бодож, эхний зөрүүг олно.", "Work each step yourself and find the first difference."))


def fix(bad, u=("", "")):
    """Wrong options for a mistake to be named: another reason, or another value."""
    return [((f"{b[0]} Зөв нь ${x}${u[0]}.", f"{b[1]} The answer is ${x}${u[1]}."), "wrong-reason", *say) for b, x, *say in bad]


def right(why, x, u=("", "")):
    return (f"{why[0]} Зөв нь ${x}${u[0]}.", f"{why[1]} The answer is ${x}${u[1]}.")


CM2, M2, CM, M_ = (" см²", " cm²"), (" м²", " m²"), (" см", " cm"), (" м", " m")


@H.kind("find-the-mistake", 1, [(6, 500), (4, 250), (15, 200)])
def _(a, k):
    v, w = Q(a * k, 100), Q(a * k, 10)
    g = ("$1$ м нь $10$ см биш, $100$ см.", "$1$ m is $100$ cm, not $10$ cm.")
    return P(f"$1:{k}$ масштабтай план дээр гудамжны урт ${a}$ см. Билгүүн «${a} \\cdot {k} = {num(a*k)}$ см, өөрөөр хэлбэл ${num(w)}$ м» гэж бодов. Алдааг засаарай.", f"On a plan with scale $1:{k}$ a lane is ${a}$ cm long. Bilguun wrote “${a} \\cdot {k} = {num(a*k)}$ cm, that is, ${num(w)}$ m”. Correct the mistake.",
             right(g, num(v), M_), fix([(("Үржүүлэх биш, хуваах ёстой байсан.", "He should have divided, not multiplied."), num(Q(k, a))), (("Масштабыг квадрат зэрэгт дэвшүүлэх ёстой.", "The scale should have been squared."), num(a * v)), (g, num(w / 100), (f"Шалтгаан нь зөв, харин хуваахдаа алджээ: ${num(a*k)} \\div 100 = {num(v)}$.", f"The reason is right but the division is wrong: ${num(a*k)} \\div 100 = {num(v)}$."))], M_),
             (f"${a} \\cdot {k} = {num(a*k)}$ см нь зөв. ${num(a*k)} \\div 100 = {num(v)}$ м.", f"${a} \\cdot {k} = {num(a*k)}$ cm is right. ${num(a*k)} \\div 100 = {num(v)}$ m."),
             ("Үржвэр зөв үү? Нэгж шилжүүлсэн нь зөв үү?", "Is the product right? Is the change of units right?"), [f"Eq(Rational({a}*{k}, 100), Rational('{v}'))", f"Ne(Rational({a}*{k}, 100), {w})"])


@H.kind("find-the-mistake", 1, [(3, 5, 9), (4, 6, 11), (2, 7, 10)])
def _(a, b, c):
    ans = (f"Богино хоёрыг шалгаагүй: ${a} + {b} < {c}$. Болохгүй.", f"The two shortest were not tested: ${a} + {b} < {c}$. It is impossible.")
    return P(f"Номин «${b} + {c} > {a}$ тул талууд нь ${a}$ см, ${b}$ см, ${c}$ см гурвалжин байж болно» гэв. Алдаа нь юу вэ?", f"Nomin says “${b} + {c} > {a}$, so a triangle with sides ${a}$ cm, ${b}$ cm and ${c}$ cm is possible”. What is the mistake?",
             ans, [((f"Талуудыг үржүүлэх ёстой: ${a} \\cdot {b} > {c}$. Болно.", f"The sides should be multiplied: ${a} \\cdot {b} > {c}$. It is possible."), "wrong-reason"),
                   ((f"Алдаагүй: ${a} + {c} > {b}$. Болно.", f"There is no mistake: ${a} + {c} > {b}$. It is possible."), "wrong-sides"), ((f"Гурван талыг нэмэх ёстой: ${a} + {b} + {c} = {a+b+c}$. Болно.", f"All three should be added: ${a} + {b} + {c} = {a+b+c}$. It is possible."), "wrong-reason")],
             (f"Хамгийн урт талыг богино хоёрын нийлбэртэй жишнэ: ${a} + {b} = {a+b}$, ${a+b} < {c}$. Ийм гурвалжин байхгүй.", f"Compare the longest side with the two shortest together: ${a} + {b} = {a+b}$ and ${a+b} < {c}$. There is no such triangle."),
             ("Хамгийн урт талыг шалгасан уу?", "Was the longest side tested?"), [f"{a} + {b} < {c}", f"{b} + {c} > {a}"])


@H.kind("find-the-mistake", 2, [(3, 1, 80), (5, 3, 44), (4, 1, 105)])
def _(a, b, c):
    x = Q(c, a - b)
    w = Q(180 - c, a + b)
    v = a * x
    g = ("Босоо өнцгүүд тэнцүү.", "Vertical angles are equal.")
    L, R_ = tx(a), tx(b, c)
    return P(f"Энэ зургаар Тэмүүлэн ${L} + {R_} = 180$ гэж бичээд $x = {num(w)}$ гэж олов. Алдааг засаж, $x$-ийг олоорой.", f"From this figure Temuulen wrote ${L} + {R_} = 180$ and found $x = {num(w)}$. Correct the mistake and find $x$.",
             (f"{g[0]} $x = {num(x)}$.", f"{g[1]} $x = {num(x)}$."), [((f"Нийлбэр нь $90^\\circ$ байх ёстой. $x = {num(Q(90-c, a+b))}$.", f"The sum should be $90^\\circ$. $x = {num(Q(90-c, a+b))}$."), "complement-supplement"), ((f"Нийлбэр нь $360^\\circ$ байх ёстой. $x = {num(Q(360-c, a+b))}$.", f"The sum should be $360^\\circ$. $x = {num(Q(360-c, a+b))}$."), "sum-not-equal", EQUATE),
                                                              ((f"{g[0]} $x = {num(Q(c, a+b))}$.", f"{g[1]} $x = {num(Q(c, a+b))}$."), "arithmetic", ("$x$-тэй гишүүнийг нөгөө талд гаргахдаа тэмдгийг нь өөрчилнө.", "The term with $x$ changes sign when it moves to the other side."))],
             (f"Эдгээр нь босоо өнцөг: ${L} = {R_}$, ${tx(a-b)} = {c}$, $x = {num(x)}$. Хоёр өнцөг хоёул ${num(v)}^\\circ$.", f"These are vertical angles: ${L} = {R_}$, ${tx(a-b)} = {c}$, $x = {num(x)}$. Both angles are ${num(v)}^\\circ$."),
             ("Энэ хоёр өнцөг хажуу хажуугаараа байна уу, эсрэг талд байна уу?", "Are the two angles side by side or opposite each other?"), [f"Eq({a}*{x}, {b}*{x} + {c})", f"Eq({a}*Rational('{w}') + {b}*Rational('{w}') + {c}, 180)", f"Ne({x}, Rational('{w}'))"],
             fig=rays({"p": 90 - float(v) / 2, "q": 90 + float(v) / 2, "r": 270 - float(v) / 2, "s": 270 + float(v) / 2}, [("p", "q", lx(a)), ("r", "s", lx(b, c))]))


@H.kind("find-the-mistake", 1, [(12,), (18,), (10,)])
def _(d):
    r = d // 2
    g = (f"${d}$ нь диаметр, радиус нь ${r}$.", f"${d}$ is the diameter and the radius is ${r}$.")
    return P(f"Анужин диаметр нь ${d}$ см дугуйн талбайг $\\pi \\cdot {d}^2 = {pi(d*d)}$ см² гэж олов. Алдааг засаарай.", f"Anujin found the area of a circle ${d}$ cm in diameter as $\\pi \\cdot {d}^2 = {pi(d*d)}$ cm². Correct the mistake.",
             right(g, pi(r * r), CM2), fix([(("$2\\pi r$ томьёог хэрэглэх ёстой.", "The formula $2\\pi r$ should be used."), pi(d)), (("Диаметрийг хоёр дахин авах ёстой.", "The diameter should be doubled."), pi(4 * d * d)), (("Талбайг хоёрт хуваахаа мартсан.", "The area should have been halved."), pi(Q(d * d, 2)))], CM2),
             (f"$r = {d} \\div 2 = {r}$ см. $A = \\pi \\cdot {r}^2 = {pi(r*r)}$ см².", f"$r = {d} \\div 2 = {r}$ cm. $A = \\pi \\cdot {r}^2 = {pi(r*r)}$ cm²."),
             (f"Томьёоны $r$-ийн оронд юу орлуулсан бэ?", "What was put in place of $r$?"), [f"Eq(pi*Rational({d},2)**2, {r*r}*pi)", f"Ne({r*r}, {d*d})"])


@H.kind("find-the-mistake", 2, [(15, 200), (8, 300), (6, 500)])
def _(s, k):
    m = k // 100
    v = s * m * m
    g = (f"$1$ см² нь ${m*m}$ м²-ийг илэрхийлнэ.", f"$1$ cm² stands for ${m*m}$ m².")
    return P(f"$1:{k}$ масштабтай план дээр тариалангийн талбай ${s}$ см². Сараа «$1$ см нь ${m}$ м тул бодит талбай ${s} \\cdot {m} = {s*m}$ м²» гэв. Алдааг засаарай.", f"On a plan with scale $1:{k}$ a vegetable plot has area ${s}$ cm². Saraa says “$1$ cm is ${m}$ m, so the real area is ${s} \\cdot {m} = {s*m}$ m²”. Correct the mistake.",
             right(g, num(v), M2), fix([((f"$1$ см нь ${k}$ м-ийг илэрхийлнэ.", f"$1$ cm stands for ${k}$ m."), num(s * k)), (("Үржүүлэх биш, хуваана.", "Divide, do not multiply."), num(Q(s, m))), ((f"$1$ см² нь ${m*m+m}$ м²-ийг илэрхийлнэ.", f"$1$ cm² stands for ${m*m+m}$ m²."), num(s * (m * m + m)))], M2),
             (f"Урт, өргөн хоёул өөрчлөгдөнө: $1$ см² нь ${m} \\cdot {m} = {m*m}$ м². ${s} \\cdot {m*m} = {num(v)}$ м².", f"Both length and width change: $1$ cm² is ${m} \\cdot {m} = {m*m}$ m². ${s} \\cdot {m*m} = {num(v)}$ m²."),
             (f"Тал нь $1$ см квадрат бодит байдалд ямар хэмжээтэй вэ?", "How large is a square of side $1$ cm in reality?"), [f"Eq({s}*Rational({k},100)**2, {v})", f"Ne({s}*{m}, {v})"])


@H.kind("find-the-mistake", 2, [(3,), (4,), (6,)])
def _(r):
    g = ("Диаметрийг нэмээгүй.", "The diameter was not added.")
    a = f"{pi(r)} + {2*r}"
    return P(f"Марал радиус нь ${r}$ см хагас дугуйн периметрийг $2\\pi \\cdot {r} \\div 2 = {pi(r)}$ см гэж олов. Алдааг засаарай.", f"Maral found the perimeter of a half circle of radius ${r}$ cm as $2\\pi \\cdot {r} \\div 2 = {pi(r)}$ cm. Correct the mistake.",
             right(g, a, CM), fix([(("Хоёрт хуваах хэрэггүй байсан.", "It should not have been halved."), pi(2 * r)), (("Радиусыг квадрат зэрэгт дэвшүүлээгүй.", "The radius was not squared."), pi(Q(r * r, 2))), (("Радиусыг нэмээгүй.", "The radius was not added."), f"{pi(r)} + {r}")], CM),
             (f"${pi(r)}$ см нь зөвхөн муруй хэсэг. Шулуун тал нь диаметр, $2 \\cdot {r} = {2*r}$ см. Периметр ${a}$ см.", f"${pi(r)}$ cm is only the curved part. The straight side is the diameter, $2 \\cdot {r} = {2*r}$ cm. The perimeter is ${a}$ cm."),
             ("Хагас дугуйг зураад хүрээг нь бүтэн тойроорой.", "Sketch a half circle and go all the way around it."), [f"Eq(2*pi*{r}/2 + 2*{r}, {r}*pi + {2*r})"])


@H.kind("find-the-mistake", 2, [(6, 4, 10), (8, 5, 9), (4, 3, 12)])
def _(a, b, L):
    v = a * b * L // 2
    g = ("Суурь нь гурвалжин, талбайг хоёрт хуваана.", "The base is a triangle, so its area must be halved.")
    return P(f"Бат энэ призмийн эзэлхүүнийг ${a} \\cdot {b} \\cdot {L} = {2*v}$ см³ гэж олов (хэмжээс нь сантиметрээр). Алдааг засаарай.", f"Bat found the volume of this prism as ${a} \\cdot {b} \\cdot {L} = {2*v}$ cm³ (the measures are in centimetres). Correct the mistake.",
             right(g, v, (" см³", " cm³")), fix([(("Хэмжээсүүдийг нэмэх ёстой байсан.", "The measures should have been added."), a + b + L), (("Пирамид тул гуравт хуваана.", "It is a pyramid, so divide by three."), num(Q(2 * v, 3))), (("Суурь хоёр тул хоёроор үржүүлнэ.", "There are two bases, so multiply by two."), 4 * v)], (" см³", " cm³")),
             (f"Суурийн талбай $\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {a*b//2}$ см². Эзэлхүүн ${a*b//2} \\cdot {L} = {v}$ см³.", f"The base area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {a*b//2}$ cm². The volume is ${a*b//2} \\cdot {L} = {v}$ cm³."),
             ("Призмийн суурь ямар дүрс вэ?", "What shape is the base of the prism?"), [f"Eq(Rational({a}*{b},2)*{L}, {v})"], fig=solid(a, b, L, (a, b, L), front="tri"))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэг бодлогод хэд хэдэн санаа хэрэглэнэ.", "Each problem uses several ideas together."),
         ("Танил бус бодлогыг хэсэгчлэн бодох.", "Take an unfamiliar problem apart."),
         ("Зураг зурж, мэдэхгүй хэмжээг үсгээр тэмдэглэнэ.", "Make a sketch and name the unknown."))


@X.kind("multi-step", 4, [(4,), (6,), (10,)])
def _(k):
    a = Q(90 * k - 180, k - 1)
    return P(f"Нэг өнцгийн дүүргэгч өнцөг нь гүйцээлт өнцгөөс нь ${k}$ дахин их. Уг өнцөг хэдэн градус вэ?", f"The supplement of an angle is ${k}$ times its complement. How many degrees is the angle?",
             n(a), [(n(90 - a), "other-angle", ("Энэ нь гүйцээлт өнцөг.", "That is the complement.")), (n(180 - a), "other-angle", ("Энэ нь дүүргэгч өнцөг.", "That is the supplement.")), (n(Q(180, k + 1)), "wrong-idea"), (n(Q(90, k + 1)), "wrong-idea")],
             (f"Өнцөг $x$ бол $180 - x = {k} \\cdot (90 - x)$. Эндээс ${tx(k-1)} = {90*k-180}$, $x = {num(a)}$.", f"If the angle is $x$, then $180 - x = {k} \\cdot (90 - x)$. So ${tx(k-1)} = {90*k-180}$ and $x = {num(a)}$."),
             ("Гүйцээлтийг $90 - x$, дүүргэгчийг $180 - x$ гэж бичээрэй.", "Write the complement as $90 - x$ and the supplement as $180 - x$."), [f"Eq(180 - {a}, {k}*(90 - {a}))"])


@X.kind("figure", 4, [(2,), (3,), (4,)])
def _(r):
    s = 4 * r * r
    a, b = 1, 1 + 2 * r
    f = lambda x, c: (f"${x} - {pi(c)}$ см²", f"${x} - {pi(c)}$ cm²")
    m = 1 + r
    paths = [box(a, a, b, b), circ(a, a, r, 0, 90), circ(b, a, r, 90, 180), circ(b, b, r, 180, 270), circ(a, b, r, 270, 360)]
    return P(f"Квадратын өнцөг бүрээс дөрөвний нэг дугуй тайрчээ. {CELL[0]} $1$ см. Голд үлдсэн дүрсийн талбайг $\\pi$-ээр илэрхийлээрэй.", f"A quarter circle is cut off at each of the four corners of a square. {CELL[1]} is $1$ cm. Give the area of the shape left in the middle in terms of $\\pi$.",
             f(s, r * r), [(f(s, Q(r * r, 4)), "part-missed", ("Дөрвөн өнцгийг бүгдийг нь хасна.", "All four corners are removed.")), (f(s, 4 * r * r), "whole-circle", ("Өнцөг бүрд бүтэн биш, дөрөвний нэг дугуй байна.", "Each corner has a quarter of a circle, not a whole one.")), ((f"${s} + {pi(r*r)}$ см²", f"${s} + {pi(r*r)}$ cm²"), "added-not-subtracted"), (f(s, 2 * r), "area-for-circumference")],
             (f"Квадратын тал ${2*r}$ см, талбай ${s}$ см². Дөрвөн хэсэг нийлээд радиус нь ${r}$ см бүтэн дугуй, ${pi(r*r)}$ см². Үлдсэн нь ${s} - {pi(r*r)}$ см².", f"The square has side ${2*r}$ cm and area ${s}$ cm². The four pieces make one circle of radius ${r}$ cm, ${pi(r*r)}$ cm². What is left is ${s} - {pi(r*r)}$ cm²."),
             ("Тайрсан дөрвөн хэсгийг нийлүүлбэл ямар дүрс гарах вэ?", "What do the four pieces make when put together?"), [f"Eq((2*{r})**2 - 4*pi*{r}**2/4, {s} - {r*r}*pi)"], fig=grid(2 * r + 2, 2 * r + 2, paths))


@X.kind("multi-step", 5, [(44,), (88,), (132,)])
def _(L):
    r, s = L * 7 // 44, L // 4
    c, q = 22 * r * r // 7, s * s
    f = lambda t, v: (f"{t[0]}, ${v}$ см²-ээр", f"{t[1]}, by ${v}$ cm²")
    ci, sq = ("Тойргийнх", "The circle"), ("Квадратынх", "The square")
    return P(f"${L}$ см урт хоёр ижил утасны нэгээр нь тойрог, нөгөөгөөр нь квадрат хийв. Алиных нь хүрээлсэн талбай их, хэдэн см²-ээр их вэ? $\\pi \\approx \\frac{{22}}{{7}}$ гэж аваарай.", f"Two equal wires, each ${L}$ cm long, are bent into a circle and a square. Which encloses the larger area, and by how many cm²? Take $\\pi \\approx \\frac{{22}}{{7}}$.",
             f(ci, c - q), [(f(sq, c - q), "wrong-idea", ("Хоёр талбайгаа дахин жишээрэй.", "Compare the two areas again.")), (f(ci, 4 * c - q), "diameter-for-radius"), (f(ci, c), "part-missed", ("Энэ нь дугуйн талбай. Квадратынхыг хасах үлджээ.", "That is the area of the circle. The square still has to be subtracted.")), ],
             (f"Тойрог: $2 \\cdot \\frac{{22}}{{7}} \\cdot r = {L}$, $r = {r}$ см, талбай $\\frac{{22}}{{7}} \\cdot {r}^2 = {c}$ см². Квадрат: тал ${L} \\div 4 = {s}$ см, талбай ${q}$ см². Зөрүү ${c} - {q} = {c-q}$ см².", f"Circle: $2 \\cdot \\frac{{22}}{{7}} \\cdot r = {L}$, $r = {r}$ cm, area $\\frac{{22}}{{7}} \\cdot {r}^2 = {c}$ cm². Square: side ${L} \\div 4 = {s}$ cm, area ${q}$ cm². The difference is ${c} - {q} = {c-q}$ cm²."),
             ("Утасны урт нь тойргийн урт, мөн квадратын периметр болно.", "The length of the wire is the circumference and also the perimeter of the square."), [f"Eq(2*Rational(22,7)*{r}, {L})", f"Eq(Rational(22,7)*{r}**2 - Rational({L},4)**2, {c - q})"])


@X.kind("open", 5, [(12,), (11,), (15,)])
def _(p):
    allt = [(a, b, p - a - b) for a in range(1, p) for b in range(a, p) if p - a - b >= b]
    good = [t for t in allt if t[0] + t[1] > t[2]]
    v = len(good)
    l = ", ".join(f"$({a},\\ {b},\\ {c})$" for a, b, c in good)
    chk = "Eq(%s, %d)" % (" + ".join(f"Piecewise((1, {a + b} > {c}), (0, True))" for a, b, c in allt), v)
    return P(f"Талуудын урт нь сантиметрээр бүхэл тоо, периметр нь ${p}$ см байх хэдэн өөр гурвалжин бий вэ?", f"How many different triangles have a perimeter of ${p}$ cm and sides that are whole numbers of centimetres?",
             n(v), [(n(len(allt)), "wrong-sides", ("Нийлбэр нь тохирох гурван тоо бүр гурвалжин үүсгэхгүй.", "Not every three numbers with the right sum make a triangle.")), (n(v - 1), "part-missed", CASE), (n(v + 1), "equality-allowed"), (n(v + 2), "equality-allowed")],
             (f"Хамгийн урт тал периметрийн хагасаас бага байна. Боломжит талууд: {l}. Нийт ${v}$.", f"The longest side is less than half the perimeter. The possible sides are {l}. That makes ${v}$."),
             ("Хамгийн урт тал хамгийн ихдээ хэд байж болох вэ?", "How long can the longest side be?"), [chk])


PARTS = [A, B, C, D, E, G_, G, H, X]
