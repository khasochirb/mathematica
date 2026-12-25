# -*- coding: utf-8 -*-
"""Geometry · Quadrilaterals and polygons.

Skill: find angles of any polygon from its angle sum or its exterior angles,
and use, prove and compare the properties of parallelograms, rectangles,
rhombi, squares, trapezoids and kites.
What goes wrong: n triangles in place of n - 2, interior and exterior mixed up,
next-door angles of a parallelogram taken as equal, a trapezoid with equal legs
taken for a parallelogram, both diagonals of a kite "bisected", a rhombus given
equal diagonals, the midsegment averaged the wrong way round.
Can do it: draw the one extra line that turns a quadrilateral into triangles
or a parallelogram, and finish a problem that needs three or four facts.
"""
import math

from bank_kit import WHY, P, Part, Q, ang, big, circle, dec, lin, note, seg, table, W
from bank_kit import geo_fig as kit_fig

UNIT, PREFIX = "quadrilaterals-and-polygons", "geo-qp"
TITLE = ("Дөрвөн өнцөгт ба олон өнцөгт", "Quadrilaterals & Polygons")
BLURB = ("Олон өнцөгтийн дотоод ба гадаад өнцөг, зөв олон өнцөгт, параллелограмм ба түүний шинж, тэгш өнцөгт, ромб, квадрат, трапец, цаасан шувуу.",
         "Interior and exterior angles of polygons, regular polygons, parallelograms and how to prove them, rectangles, rhombi, squares, trapezoids and kites.")
MASTERY = {
    "skill": ("Олон өнцөгтийн өнцгийг нийлбэрээр нь олж, дөрвөн өнцөгтийн төрөл бүрийн чанарыг ашиглан тал, өнцгийг тооцоолно.",
              "Find angles of polygons from their sums, and use the properties of each kind of quadrilateral to find sides and angles."),
    "mistakes": [
        ("Дотоод өнцгийн нийлбэрийг олохдоо $n - 2$-ын оронд $n$-ээр үржүүлэх.", "Multiplying by $n$ in place of $n - 2$ for the interior angle sum."),
        ("Зөв олон өнцөгтийн дотоод ба гадаад өнцгийг солих.", "Mixing up the interior and exterior angles of a regular polygon."),
        ("Параллелограммын өрөөл өнцгүүдийг тэнцүү гэж үзэх.", "Taking neighbouring angles of a parallelogram as equal."),
        ("Нэг хос тал нь параллель, нөгөө хос нь тэнцүү дөрвөн өнцөгтийг параллелограмм гэж үзэх.", "Calling a quadrilateral a parallelogram when one pair of sides is parallel and the other pair is equal."),
        ("Цаасан шувууны хоёр диагональ хоёулаа хагаслагдана гэж үзэх.", "Thinking that both diagonals of a kite are cut in half."),
    ],
    "canDo": ("Нэмэлт нэг хэрчим татаж дүрсийг гурвалжин, параллелограммд хуваагаад хэд хэдэн чанарыг дараалан хэрэглэж бодно.",
              "Draw one extra segment to split a figure into triangles and a parallelogram, then use several properties one after another."),
}
WHY.update({
    "times-n": ("Талын тоогоор үржүүлжээ. Нэг оройноос $n - 2$ гурвалжин гарна.", "That multiplies by the number of sides. One vertex gives $n - 2$ triangles."),
    "not-asked": ("Энэ нь завсрын утга. Бодлого өөр зүйл асуусан.", "That is a step on the way, not what the problem asks for."),
    "sides-not-angle": ("Энэ нь талын тоо. Бодлого өнцгийг асуусан.", "That is the number of sides. The problem asks for an angle."),
    "none-found": ("Ийм утга бий. Эсрэг орших талуудыг хос хосоор нь тэнцүүлээрэй.", "There is such a value. Set the opposite sides equal, pair by pair."),
    "alpha": ("Энэ бол өгсөн өнцөг өөрөө. Асуусан өнцөг түүнтэй тэнцүү биш.", "That is the given angle itself. The angle asked for is not equal to it."),
})


# --- helpers ----------------------------------------------------------------
def nm(v):
    v = Q(v)
    return big(v) if v.q == 1 else dec(v)


def n(v):
    return f"${nm(v)}$"


def d(v):
    return f"${nm(v)}^\\circ$"


def dg(v):
    return f"{nm(v)}°"


def pol(o, r, a):
    """The point r away from o in the direction of a degrees."""
    return (o[0] + r * math.cos(math.radians(a)), o[1] + r * math.sin(math.radians(a)))


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def mid(p, q, t=0.5):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def an(p, a, b):
    """The angle a-p-b in degrees, from the drawn points."""
    u, v = (a[0] - p[0], a[1] - p[1]), (b[0] - p[0], b[1] - p[1])
    return math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))))


def cross(p, q, r, s):
    """Where the lines pq and rs meet."""
    a, b, c, e = q[0] - p[0], r[0] - s[0], q[1] - p[1], r[1] - s[1]
    D = a * e - b * c
    t = ((r[0] - p[0]) * e - b * (r[1] - p[1])) / D
    return (p[0] + t * a, p[1] + t * c)


def ok(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (a, b)


def hits(box, u, v):
    """Does the segment uv pass through the box (x, y, half width, half height)?"""
    x, y, w, h = box
    lo, hi = 0.0, 1.0
    for p0, dp, c, k in ((u[0], v[0] - u[0], x, w), (u[1], v[1] - u[1], y, h)):
        if abs(dp) < 1e-9:
            if abs(p0 - c) >= k:
                return False
            continue
        t1, t2 = sorted(((c - k - p0) / dp, (c + k - p0) / dp))
        lo, hi = max(lo, t1), min(hi, t2)
    return lo < hi


def geo_fig(pts, objects, show=(), height=170):
    """The kit's figure, with every angle and side label moved to a place where it touches no line, arc, letter or other label."""
    extra, out = {}, []
    for _ in range(4):  # a label near the edge changes the scale a little, so settle it
        allp = list(pts.values()) + list(extra.values())
        k = min(320 / (max(q[0] for q in allp) - min(q[0] for q in allp) + 2.4), height / (max(q[1] for q in allp) - min(q[1] for q in allp) + 2.4))
        X = {i: (q[0] * k, q[1] * k) for i, q in pts.items()}
        lines = [(X[o["from"]], X[o["to"]]) for o in objects if o["kind"] == "segment"]
        boxes, letter, solid, rad = [], {}, list(lines), {}
        for i in show:  # a letter sits in the widest gap between the lines at its point
            dirs = sorted({round(math.degrees(math.atan2(e[1] - X[i][1], e[0] - X[i][0])) % 360, 3) for l in lines if abs(dist(l[0], X[i]) + dist(X[i], l[1]) - dist(*l)) < 0.05 for e in l if dist(e, X[i]) > 2})
            gaps = [((dirs[(j + 1) % len(dirs)] - g) % 360 or 360, g) for j, g in enumerate(dirs)]
            w = max(gaps, key=lambda t: t[0] + (1 if math.sin(math.radians(t[1] + t[0] / 2)) > 0 else 0)) if gaps else (0, 45)
            c = pol(X[i], 14, w[1] + w[0] / 2)
            boxes.append((c[0], c[1], 6, 8))
            letter[i] = w[1] + w[0] / 2
        boxes += [(*X[o["at"]], len(o["label"]) * 3.3 + 1, 7) for o in objects if o["kind"] == "text"]
        for o in objects:  # arcs count as short lines
            if o["kind"] == "angle" and not o.get("right"):
                c, a1 = X[o["at"]], math.degrees(math.atan2(X[o["from"]][1] - X[o["at"]][1], X[o["from"]][0] - X[o["at"]][0]))
                dd = (math.degrees(math.atan2(X[o["to"]][1] - c[1], X[o["to"]][0] - c[0])) - a1 + 180) % 360 - 180
                wide = o["at"] in letter and abs((letter[o["at"]] - a1 - dd / 2 + 180) % 360 - 180) < abs(dd) / 2  # the letter is inside the arc
                rad[id(o)] = 22 if wide else 17
                arc_ = [pol(c, rad[id(o)], a1 + dd * j / 8) for j in range(9)]
                lines += list(zip(arc_, arc_[1:]))
        extra, out = {}, []
        ends = {o["at"] for o in objects if o["kind"] == "angle" and o.get("label")}

        def put(o, cands, color):
            half = len(o["label"]) * 3.3 + 1
            for _, c in sorted(cands, key=lambda t: t[0]):
                b = (c[0], c[1], half + 1.5, 7.5)
                if not any(hits(b, *l) for l in lines) and not any(abs(b[0] - q[0]) < b[2] + q[2] and abs(b[1] - q[1]) < b[3] + q[3] for q in boxes):
                    boxes.append(b)
                    i = f"t{len(extra)}"
                    extra[i] = (c[0] / k, c[1] / k)
                    return note(i, o["label"], **({"color": color} if color else {}))
            raise AssertionError(("no room for a label", o))

        for o in objects:
            if o["kind"] == "angle" and o.get("label") and o["label"] != "90°":
                c, half = X[o["at"]], len(o["label"]) * 3.3
                a1 = math.degrees(math.atan2(X[o["from"]][1] - c[1], X[o["from"]][0] - c[0]))
                dd = (math.degrees(math.atan2(X[o["to"]][1] - c[1], X[o["to"]][0] - c[0])) - a1 + 180) % 360 - 180
                cands, R = [], rad[id(o)]
                for t in (0.5, 0.42, 0.58, 0.34, 0.66, 0.25, 0.75):
                    for r in range(R + 7, 110, 2):
                        q = pol(c, r, a1 + dd * t)
                        if all(abs((math.degrees(math.atan2(q[1] + sy * 7 - c[1], q[0] + sx * half - c[0])) - a1 - dd / 2 + 180) % 360 - 180) < abs(dd) / 2 for sx in (-1, 1) for sy in (-1, 1)):
                            cands.append((r + 60 * abs(t - 0.5), q))
                # if there is no room inside, just outside, beside the arc
                cands += [(200 + r, pol(c, r, a1 + dd / 2 + sg_ * (abs(dd) / 2 + v))) for sg_ in (1, -1) for v in (30, 45, 60, 20) for r in range(18, 46, 2)]
                # nearest to its own corner, and no line between the label and that corner
                cands = [(z, q) for z, q in cands if all(dist(q, X[i]) > dist(q, c) for i in ends if i != o["at"])
                         and (z >= 200 or not any(hits((*mid(c, q, v), 0.4, 0.4), *l) for l in solid for v in (0.3, 0.45, 0.6, 0.75, 0.9)))]
                out += [{q: v for q, v in o.items() if q != "label"} | {"radius": round(rad[id(o)] / k, 4)}, put(o, cands, "accent")]
            elif o["kind"] == "angle" and not o.get("right"):
                out.append(o | {"radius": round(rad[id(o)] / k, 4)})
            else:
                out.append(o)
        mx, my = (sum(q[j] for q in X.values()) / len(X) for j in (0, 1))
        for j, o in enumerate(out):
            if o["kind"] == "segment" and o.get("label"):
                a, b = X[o["from"]], X[o["to"]]
                L, cands = dist(a, b), []
                nx, ny = (a[1] - b[1]) / L, (b[0] - a[0]) / L
                for t in (0.5, 0.42, 0.58, 0.34, 0.66, 0.26, 0.74):
                    m_ = mid(a, b, t)
                    for sg_ in (1, -1):
                        far = (nx * (m_[0] - mx) + ny * (m_[1] - my)) * sg_ > 0
                        for r in range(12, 40, 1):
                            cands.append((r + 40 * abs(t - 0.5) + (0 if far else 6), (m_[0] + sg_ * nx * r, m_[1] + sg_ * ny * r)))
                out[j] = {q: v for q, v in o.items() if q != "label"}
                out.append(put(o, cands, o.get("color")))
    return kit_fig({**pts, **extra}, out, show=show, height=height)


def polyg(angles, sides):
    """A convex polygon with these interior angles; the first n - 2 sides are given, the last two close it."""
    k = len(angles)
    ok(sum(angles), 180 * (k - 2))
    pts, w = [(0.0, 0.0)], 0
    for i in range(k - 2):
        pts.append(pol(pts[-1], sides[i], w))
        w += 180 - angles[i + 1]
    pts.append(cross(pts[-1], pol(pts[-1], 1, w), (0, 0), pol((0, 0), 1, angles[0])))
    for i in range(k):
        ok(an(pts[i], pts[i - 1], pts[(i + 1) % k]), angles[i])
    return pts


def reg(k, s=1.0, start=(0.0, 0.0), w=0.0):
    """A regular polygon anticlockwise from `start`, first side in the direction w."""
    pts = [start]
    for i in range(k - 1):
        pts.append(pol(pts[-1], s, w + 360 / k * i))
    return pts


def loop(names, **kw):
    return [seg(a, b, **kw) for a, b in zip(names, names[1:] + names[:1])]


def pgram(ab, ad, a, up=False):
    """A parallelogram. up=False: AB is the base. up=True: AD is the base and B stands above A."""
    A = (0.0, 0.0)
    if up:
        B, D = pol(A, ab, a), (float(ad), 0.0)
    else:
        B, D = (float(ab), 0.0), pol(A, ad, a)
    C = (B[0] + D[0], B[1] + D[1])
    ok(an(A, B, D), a)
    return {"A": A, "B": B, "C": C, "D": D}


LET = ("A", "B", "C", "D")
NAME = {3: ("адил талт гурвалжин", "an equilateral triangle"), 4: ("квадрат", "a square"), 5: ("зөв таван өнцөгт", "a regular pentagon"), 6: ("зөв зургаан өнцөгт", "a regular hexagon"),
        8: ("зөв найман өнцөгт", "a regular octagon"), 9: ("зөв есөн өнцөгт", "a regular nonagon"), 10: ("зөв арван өнцөгт", "a regular decagon"), 12: ("зөв арван хоёр өнцөгт", "a regular twelve-sided polygon")}
inn = lambda k: Q((k - 2) * 180, k)  # interior angle of a regular k-gon


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Дотоод өнцгийн нийлбэр", "The interior angle sum"),
         ("Олон өнцөгтийг гурвалжнуудад хувааж, өнцгийн нийлбэрийг эхэлж олоорой.", "Cut the polygon into triangles and find its angle sum first."),
         ("Дотоод өнцгийн нийлбэрийг ашиглан үл мэдэгдэх өнцөг, талын тоог олох.", "Use the interior angle sum to find a missing angle or the number of sides."),
         ("$n$ өнцөгтийн дотоод өнцгүүд нийлээд $(n - 2) \\cdot 180^\\circ$.", "The interior angles of an $n$-sided polygon add up to $(n - 2) \\cdot 180^\\circ$."))


@A.kind("figure", 1, [([110, 95, "x", 120, 100], (3, 2.2, 2.4)), ([130, 110, 125, "x", 140, 105], (3, 2.4, 2, 2.2)), ([90, "x + 20", 110, "x", 120], (3.4, 2.2, 2.2))])
def _(a, sides):
    k, known = len(a), sum(v for v in a if not isinstance(v, str))
    c, extra = sum(isinstance(v, str) for v in a), 20 if "x + 20" in a else 0
    s = (k - 2) * 180
    x = Q(s - known - extra, c)
    val = [x if v == "x" else x + 20 if v == "x + 20" else v for v in a]
    pts = polyg([float(v) for v in val], sides)
    N = [f"p{i}" for i in range(k)]
    lab = [f"({v})°" if v == "x + 20" else "x°" if v == "x" else dg(v) for v in a]
    fig = geo_fig(dict(zip(N, pts)), loop(N) + [ang(N[i], N[i - 1], N[(i + 1) % k], lab[i]) for i in range(k)], height=190)
    who = {5: ("Таван өнцөгтийн", "a pentagon"), 6: ("Зургаан өнцөгтийн", "a hexagon")}[k]
    un = ("x" if c == 1 else "2x + 20")
    return P(f"{who[0]} дотоод өнцгүүдийг зурагт тэмдэглэжээ. $x$-ийг олоорой.", f"The figure shows the interior angles of {who[1]}. Find $x$.",
             n(x), [(n(Q(180 * k - known - extra, c)), "times-n"), (n(180 - x), "exterior-for-interior", (f"${nm(180-x)}^\\circ$ нь $x^\\circ$ өнцгийн хажуугийн гадаад өнцөг.", f"${nm(180-x)}^\\circ$ is the exterior angle next to $x^\\circ$.")),
                    (n(Q(180 * (k - 1) - known - extra, c)), "off-by-one-triangle", (f"Нэг оройноос ${k-1}$ биш, ${k-2}$ гурвалжин гарна.", f"One vertex gives ${k-2}$ triangles, not ${k-1}$."))],
             (f"Дотоод өнцгийн нийлбэр ${k-2} \\cdot 180^\\circ = {big(s)}^\\circ$. Өгсөн өнцгүүдийн нийлбэр ${known}^\\circ$ тул ${un} = {big(s)} - {known} = {s-known}$" + (f", $x = {nm(x)}$." if c > 1 else "."),
              f"The interior angles add up to ${k-2} \\cdot 180^\\circ = {big(s)}^\\circ$. The given ones add up to ${known}^\\circ$, so ${un} = {big(s)} - {known} = {s-known}$" + (f" and $x = {nm(x)}$." if c > 1 else ".")),
             ("Нэг оройноос диагоналиуд татвал хэдэн гурвалжин гарах вэ?", "How many triangles do the diagonals from one vertex make?"), [f"Eq({known} + {c}*Rational({x.p},{x.q}) + {extra}, ({k}-2)*180)"], fig=fig)


@A.kind("reverse", 1, [(9, 0), (12, 1), (6, 0)])
def _(k, rev):
    s = (k + 1) * 180
    if rev:
        return P(f"Олон өнцөгтийн дотоод өнцгийн нийлбэр ${big(s)}^\\circ$. Нэг оройноос нь хэдэн диагональ татаж болох вэ?", f"The interior angles of a polygon add up to ${big(s)}^\\circ$. How many diagonals can be drawn from one vertex?",
                 n(k), [(n(k + 1), "triangles-for-diagonals", ("Энэ нь гурвалжны тоо. Диагональ нэгээр цөөн.", "That is the number of triangles. There is one diagonal fewer.")), (n(k + 3), "sides-for-diagonals", ("Энэ нь талын тоо. Оройг өөртэй нь болон хоёр хөрш оройтой нь диагоналиар холбохгүй.", "That is the number of sides. No diagonal goes from a vertex to itself or to its two neighbours.")), (n(k + 2), "forgot-neighbours", ("Хоёр хөрш орой руу татсан хэрчим нь диагональ биш, тал.", "The segments to the two neighbouring vertices are sides, not diagonals."))],
                 (f"$n - 2 = {big(s)} \\div 180 = {k+1}$, $n = {k+3}$. Оройг өөртэй нь болон хоёр хөрш оройтой нь диагоналиар холбохгүй: ${k+3} - 3 = {k}$.", f"$n - 2 = {big(s)} \\div 180 = {k+1}$, so $n = {k+3}$. No diagonal goes to the vertex itself or to its two neighbours: ${k+3} - 3 = {k}$."),
                 ("Эхлээд талын тоог олоорой.", "Find the number of sides first."), [f"Eq((({k}+3)-2)*180, {s})"])
    return P(f"Олон өнцөгтийн нэг оройноос ${k}$ диагональ татаж болдог. Дотоод өнцгийн нийлбэр нь хэдэн градус вэ?", f"Exactly ${k}$ diagonals can be drawn from one vertex of a polygon. Find the sum of its interior angles, in degrees.",
             d(s), [(d(k * 180), "triangles-for-diagonals", ("Гурвалжны тоо диагоналийн тооноос нэгээр их.", "There is one more triangle than there are diagonals.")), (d((k + 3) * 180), "times-n"), (d((k - 2) * 180), "diagonals-for-sides", (f"${k}$ нь диагоналийн тоо, талын тоо биш.", f"${k}$ is the number of diagonals, not the number of sides."))],
             (f"${k}$ диагональ олон өнцөгтийг ${k+1}$ гурвалжинд хуваана. ${k+1} \\cdot 180^\\circ = {big(s)}^\\circ$.", f"The ${k}$ diagonals cut the polygon into ${k+1}$ triangles. ${k+1} \\cdot 180^\\circ = {big(s)}^\\circ$."),
             ("Нэг, хоёр диагональ татаад гурвалжнуудыг тоолоорой.", "Draw one diagonal, then two, and count the triangles."), [f"Eq((({k}+3)-2)*180, {s})"])


@A.kind("modelling", 1, [(100, 0), (128, 1), (116, 0)])
def _(v, rev):
    apex = 540 - 180 - 2 * v if rev else v
    e = Q(360 - apex, 2)
    h = 3 / math.tan(math.radians(apex / 2))
    pts = {"a": (0, 0), "b": (6, 0), "c": (6, 3), "t": (3, 3 + h), "e": (0, 3)}
    ok(an(pts["t"], pts["c"], pts["e"]), apex), ok(an(pts["c"], pts["b"], pts["t"]), e)
    N = list(pts)
    f = geo_fig(pts, loop(N) + [ang("a", "b", "e", right=True), ang("b", "a", "c", right=True)] + ([ang("t", "e", "c", "x°"), ang("c", "b", "t", dg(v)), ang("e", "a", "t", dg(v))] if rev else [ang("t", "e", "c", dg(v)), ang("c", "b", "t", "x°"), ang("e", "a", "t", "x°")]), height=180)
    st = (f"Агуулахын урд хана таван өнцөгт хэлбэртэй. Доод хоёр өнцөг нь тэгш, хана дээвэртэй нийлэх хоёр өнцөг нь {'тус бүр ' + d(v) if rev else 'тэнцүү, дээврийн оройн өнцөг ' + d(v)}. Зурагт тэмдэглэсэн $x$-ийг олоорой.",
          f"The front wall of a storehouse is a pentagon. The two bottom angles are right angles, the two angles where the wall meets the roof are {'each ' + d(v) if rev else 'equal, and the angle at the top of the roof is ' + d(v)}. Find $x$, marked in the figure.")
    if rev:
        return P(*st, n(apex), [(n(360 - v), "one-of-two", (f"{d(v)} өнцөг хоёр бий. Нэгийг нь л хасжээ.", f"There are two angles of {d(v)}. Only one was subtracted.")), (n(180 - v), "exterior-for-interior", (f"Энэ нь {d(v)} өнцгийн гадаад өнцөг.", f"That is the exterior angle next to {d(v)}.")), (n(450 - 2 * v), "one-right-angle", ("Тэгш өнцөг хоёр бий. Нэгийг нь л хасжээ.", "There are two right angles. Only one was subtracted."))],
                 (f"Таван өнцөгтийн өнцгүүд нийлээд $540^\\circ$. $x = 540 - 2 \\cdot 90 - 2 \\cdot {v} = {apex}$.", f"The angles of a pentagon add up to $540^\\circ$. $x = 540 - 2 \\cdot 90 - 2 \\cdot {v} = {apex}$."),
                 ("Таван өнцөгтийн дотоод өнцгийн нийлбэрээс эхлээрэй.", "Start with the interior angle sum of a pentagon."), [f"Eq({apex}+2*90+2*{v}, 3*180)"], fig=f)
    return P(*st, n(e), [(n(360 - v), "not-halved", ("Энэ нь тэнцүү хоёр өнцгийн нийлбэр.", "That is the two equal angles together.")), (n(Q(180 - v, 2)), "roof-only", ("Энэ нь зөвхөн дээврийн гурвалжны өнцөг. Ханын хэсэг бас бий.", "That is only the angle of the roof triangle. The part in the wall is missing.")), (n(Q(450 - v, 2)), "one-right-angle", ("Тэгш өнцөг хоёр бий. Нэгийг нь л хасжээ.", "There are two right angles. Only one was subtracted."))],
             (f"Таван өнцөгтийн өнцгүүд нийлээд $540^\\circ$. $2x = 540 - 2 \\cdot 90 - {v} = {360-v}$, $x = {nm(e)}$.", f"The angles of a pentagon add up to $540^\\circ$. $2x = 540 - 2 \\cdot 90 - {v} = {360-v}$, so $x = {nm(e)}$."),
             ("Таван өнцөгтийн дотоод өнцгийн нийлбэрээс эхлээрэй.", "Start with the interior angle sum of a pentagon."), [f"Eq(2*Rational({e.p},{e.q})+2*90+{v}, 3*180)"], fig=f)


@A.kind("figure", 2, [("in", 7), ("in", 9), ("side", 6)])
def _(where, k):
    side = where == "side"
    sides = k + 1 if side else k
    s = (sides - 2) * 180
    at, o_ = (180, "P") if side else (360, "O")
    r = reg(sides, 2.0)
    r = [(x * 1.25, y * (0.9 if i % 2 else 1.0)) for i, (x, y) in enumerate(r)]  # not a regular one
    c = mid(r[0], r[1], 0.4) if side else (sum(x for x, _ in r) / sides + 0.35, sum(y for _, y in r) / sides - 0.3)
    N = [f"p{i}" for i in range(sides)]
    f = geo_fig({**dict(zip(N, r)), o_: c}, loop(N) + [seg(o_, q, color="accent") for q in (N[2:] if side else N)], show=(o_,), height=180)
    pl = ("Олон өнцөгтийн нэг тал дээр $P$ цэг авч", "Point $P$ on one side of a polygon") if side else ("Олон өнцөгтийн дотор $O$ цэг авч", "Point $O$ inside a polygon")
    return P(f"{pl[0]}, оройнуудтай нь холбоход ${k}$ гурвалжин үүсжээ. Олон өнцөгтийн дотоод өнцгийн нийлбэр хэдэн градус вэ?", f"{pl[1]} is joined to its vertices, which makes ${k}$ triangles. Find the sum of the interior angles of the polygon, in degrees.",
             d(s), [(d(180 * k), "angles-at-point", (f"${o_}$ цэг дээрх өнцгүүд олон өнцөгтийн өнцөгт орохгүй. Тэдгээрийг хасна.", f"The angles at ${o_}$ are not angles of the polygon. Take them away.")),
                    (d(180 * k - (540 - at)), "wrong-turn", ("Тал дээрх цэгийн өнцгүүд нийлээд $180^\\circ$ болно, $360^\\circ$ биш.", "The angles at a point on a side add up to $180^\\circ$, not $360^\\circ$.") if side else ("Дотор цэгийг тойрсон өнцгүүд нийлээд $360^\\circ$ болно, $180^\\circ$ биш.", "The angles around an inside point add up to $360^\\circ$, not $180^\\circ$.")),
                    (d(180 * (k + 2)), "wrong-count", ("Гурвалжны тоог талын тоо болгохдоо $2$ нэмжээ. Энэ зурагт нэг оройноос татсан диагональ байхгүй. Зургийн талуудыг тоолоорой.", "That added $2$ to the triangles to get the sides. These are not diagonals from one vertex. Count the sides in the figure."))],
             (f"Гурвалжнуудын бүх өнцөг ${k} \\cdot 180^\\circ = {big(180*k)}^\\circ$. Үүнээс ${o_}$ цэг дээрх ${at}^\\circ$-ыг хасна: ${big(180*k)}^\\circ - {at}^\\circ = {big(s)}^\\circ$.", f"All the angles of the triangles add up to ${k} \\cdot 180^\\circ = {big(180*k)}^\\circ$. Take away the ${at}^\\circ$ at ${o_}$: ${big(180*k)}^\\circ - {at}^\\circ = {big(s)}^\\circ$."),
             (f"Гурвалжнуудын аль өнцгүүд нь олон өнцөгтийн өнцөгт ордоггүй вэ?", "Which angles of the triangles are not part of the angles of the polygon?"), [f"Eq({k}*180-{at}, ({sides}-2)*180)"], fig=f)


@A.kind("figure", 2, [(70, 120, 0), (85, 140, 0), (118, 137, 1)])
def _(a, b, rev):
    c, x, y = (a + b - 180, a, b) if rev else (a, b, 180 + a - b)
    # triangle ECF is cut off the corner C
    C, r = (0.0, 0.0), 3.0
    E = pol(C, r, 180)
    F_ = pol(C, r * math.sin(math.radians(180 - x)) / math.sin(math.radians(180 - y)), 180 + c)
    B, D = pol(C, 7.2, 180), pol(C, 6.2, 180 + c)
    A_ = (B[0] + 0.7, D[1] + 0.9)
    pts = {"A": A_, "B": B, "C": C, "D": D, "E": E, "F": F_}
    ok(an(E, B, F_), x), ok(an(F_, D, E), y), ok(an(C, B, D), c)
    f = geo_fig(pts, [seg("A", "B"), seg("B", "E"), seg("E", "F"), seg("F", "D"), seg("D", "A"), seg("E", "C", dashed=True), seg("C", "F", dashed=True),
                      ang("E", "B", "F", dg(x)), ang("F", "D", "E", "x°" if not rev else dg(y)), ang("C", "E", "F", "x°" if rev else dg(c))], show=("A", "B", "C", "D", "E", "F"), height=190)
    cut = ("Дөрвөн өнцөгт цааснаас $C$ оройтой буланг $EF$ шулуунаар хайчилжээ.", "The corner $C$ of a paper quadrilateral is cut off along the line $EF$.")
    if rev:
        return P(f"{cut[0]} $\\angle BEF = {x}^\\circ$, $\\angle EFD = {y}^\\circ$. $C$ булан хэдэн градус байсан бэ?", f"{cut[1]} $\\angle BEF = {x}^\\circ$ and $\\angle EFD = {y}^\\circ$. How many degrees was the angle at $C$?",
                 d(c), [(d(360 - x - y), "two-not-third", ("Энэ нь $CEF$ гурвалжны $E$ ба $F$ өнцгийн нийлбэр.", "That is the sum of the angles at $E$ and $F$ in triangle $CEF$.")), (d(180 - x), "not-asked", ("Энэ нь $CEF$ гурвалжны $E$ өнцөг.", "That is the angle at $E$ in triangle $CEF$.")), (d(180 - y), "not-asked", ("Энэ нь $CEF$ гурвалжны $F$ өнцөг.", "That is the angle at $F$ in triangle $CEF$."))],
                 (f"$CEF$ гурвалжны $E$ өнцөг $180 - {x} = {180-x}$, $F$ өнцөг $180 - {y} = {180-y}$ градус. Иймд $\\angle C = 180 - {180-x} - {180-y} = {c}$ градус.", f"In triangle $CEF$ the angle at $E$ is $180 - {x} = {180-x}$ and the angle at $F$ is $180 - {y} = {180-y}$ degrees. So $\\angle C = 180 - {180-x} - {180-y} = {c}$ degrees."),
                 ("Хайчилж авсан гурвалжны өнцгүүдийг олоорой.", "Find the angles of the triangle that was cut off."), [f"Eq((180-{x})+(180-{y})+{c}, 180)"], fig=f)
    return P(f"{cut[0]} $\\angle C = {c}^\\circ$, $\\angle BEF = {x}^\\circ$ бол $\\angle EFD$ хэдэн градус вэ?", f"{cut[1]} $\\angle C = {c}^\\circ$ and $\\angle BEF = {x}^\\circ$. Find $\\angle EFD$, in degrees.",
             d(y), [(d(180 - y), "exterior-for-interior", ("Энэ нь хайчилж авсан гурвалжны $F$ өнцөг. $\\angle EFD$ түүнтэй нийлээд $180^\\circ$ болно.", "That is the angle at $F$ in the triangle cut off. $\\angle EFD$ makes $180^\\circ$ with it.")), (d(360 - c - x), "quad-sum", ("$C$, $E$, $F$ дээрх эдгээр өнцөг нэг дөрвөн өнцөгтийн өнцөг биш.", "These angles at $C$, $E$ and $F$ are not angles of one quadrilateral.")), (d(180 - c), "ignored-angle", (f"$\\angle BEF = {x}^\\circ$ гэснийг ашиглаагүй байна.", f"The fact $\\angle BEF = {x}^\\circ$ was not used."))],
             (f"$\\angle CEF = 180 - {x} = {180-x}$ градус. $\\angle CFE = 180 - {c} - {180-x} = {180-y}$ градус. Иймд $\\angle EFD = 180 - {180-y} = {y}$ градус.", f"$\\angle CEF = 180 - {x} = {180-x}$ degrees. $\\angle CFE = 180 - {c} - {180-x} = {180-y}$ degrees. So $\\angle EFD = 180 - {180-y} = {y}$ degrees."),
             ("Хайчилж авсан гурвалжны өнцгүүдийг олоорой.", "Find the angles of the triangle that was cut off."), [f"Eq({c}+(180-{x})+(180-{y}), 180)"], fig=f)


@A.kind("figure", 2, [(50, 30, 35, 0), (60, 40, 130, 1), (44, 25, 41, 0)])
def _(a, b, v, rev):
    e = v - a - b if rev else v
    x = a + b + e
    # AC splits the angle at A so that BC and DC meet inside
    A_ = (0.0, 0.0)
    B, D = pol(A_, 6, 270 - a / 2), None
    C = cross(B, pol(B, 1, 90 - a / 2 - b), A_, (0.15, -1))
    D = cross(A_, pol(A_, 1, 270 + a / 2), C, pol(C, 1, 90 + a / 2 + e + 180))
    ok(an(A_, B, D), a), ok(an(B, A_, C), b), ok(an(D, A_, C), e), ok(an(C, B, D), x)
    f = geo_fig(dict(zip(LET, (A_, B, C, D))), loop(list(LET)) + [ang("A", "B", "D", dg(a)), ang("B", "A", "C", dg(b)), ang("D", "A", "C", "x°" if rev else dg(e)), ang("C", "B", "D", dg(x) if rev else "x°")], show=LET, height=190)
    why = (f"$C$ орой дээрх дотоод өнцөг ${'360 - x' if not rev else f'360 - {x} = {360-x}'}$ градус. " + (f"${a} + {b} + {e} + (360 - x) = 360$ тул $x = {x}$." if not rev else f"${a} + {b} + x + {360-x} = 360$ тул $x = {e}$."),
           f"The interior angle at $C$ is ${'360 - x' if not rev else f'360 - {x} = {360-x}'}$ degrees. " + (f"${a} + {b} + {e} + (360 - x) = 360$, so $x = {x}$." if not rev else f"${a} + {b} + x + {360-x} = 360$, so $x = {e}$."))
    h = ("Хотгор дөрвөн өнцөгтийн дотоод өнцгүүд ч нийлээд $360^\\circ$ болно.", "The interior angles of a concave quadrilateral also add up to $360^\\circ$.")
    st = ("Зурагт $ABCD$ хотгор дөрвөн өнцөгтийг үзүүлэв. $x$-ийг олоорой.", "The figure shows the concave quadrilateral $ABCD$. Find $x$.")
    if rev:
        return P(*st, n(e), [(n(360 - x - a - b), "outside-angle", (f"${x}^\\circ$ нь дөрвөн өнцөгтийн гадна талын өнцөг. Дотоод нь ${360-x}^\\circ$.", f"The ${x}^\\circ$ angle is outside the quadrilateral. The one inside is ${360-x}^\\circ$.")), (n(x - a), "ignored-angle", ("$B$ өнцгийг хасаагүй байна.", "The angle at $B$ was not subtracted.")), (n(180 - a - b), "triangle-sum", ("$A$, $B$, $D$ дээрх өнцгүүд нэг гурвалжны гурван өнцөг биш.", "The angles at $A$, $B$ and $D$ are not the three angles of one triangle."))],
                 why, h, [f"Eq({a}+{b}+{e}+(360-{x}), 360)"], fig=f)
    return P(*st, n(x), [(n(360 - x), "outside-angle", ("Энэ нь $C$ орой дээрх дотоод өнцөг. $x$ бол гадна талынх нь.", "That is the interior angle at $C$. The angle $x$ is the one outside.")), (n(180 - x), "triangle-sum", ("$A$, $B$, $D$ дээрх өнцгүүдийг $180^\\circ$-аас хасжээ. Дөрвөн өнцөгтийн нийлбэр $360^\\circ$.", "That subtracts the angles at $A$, $B$ and $D$ from $180^\\circ$. A quadrilateral has $360^\\circ$.")), (n(a + b), "ignored-angle", ("$D$ өнцгийг ашиглаагүй байна.", "The angle at $D$ was not used."))],
             why, h, [f"Eq({a}+{b}+{e}+(360-{x}), 360)"], fig=f)


# ---------------------------------------------------------------- B
B_ = Part("B", 1, ("Гадаад өнцөг ба зөв олон өнцөгт", "Exterior angles and regular polygons"),
          ("Зөв олон өнцөгтийг ихэвчлэн гадаад өнцгөөр нь бодоход амар.", "A regular polygon is usually easiest to solve through its exterior angle."),
          ("Зөв олон өнцөгтийн өнцөг, талын тоо, диагоналийн үүсгэх өнцгийг олох.", "Find the angles of a regular polygon, its number of sides and the angles made by its diagonals."),
          ("Гадаад өнцгүүд нийлээд $360^\\circ$, дотоод ба гадаад өнцөг нийлээд $180^\\circ$.", "The exterior angles add up to $360^\\circ$; an interior and an exterior angle add up to $180^\\circ$."))


@B_.kind("reverse", 1, [((25, 24, 22), 24, 0), ((130, 150, 155), 150, 1), ((158, 163, 162), 162, 1)])
def _(vs, a, rev):
    e = 180 - a if rev else a
    bad = [v for v in vs if v != a]
    assert 360 % e == 0 and all(360 % (180 - v if rev else v) for v in bad)
    w = ("дотоод", "interior") if rev else ("гадаад", "exterior")
    L = ("$" + "^\\circ$, $".join(map(str, vs)) + "^\\circ$")
    ex = lambda v: 180 - v if rev else v
    return P(f"{L} гэсэн гурван өнцгийн зөвхөн нэг нь зөв олон өнцөгтийн {w[0]} өнцөг байж чадна. Тэр өнцгийг бичээрэй.", f"Only one of the angles {L} can be an {w[1]} angle of a regular polygon. Write that angle.",
             d(a), [(d(v), "not-whole-sides", (f"$360 \\div {ex(v)}$ нь бүхэл тоо биш тул ийм зөв олон өнцөгт байхгүй.", f"$360 \\div {ex(v)}$ is not a whole number, so there is no such regular polygon.")) for v in bad] + [(d(360 // e), "sides-not-angle")],
             (f"{'Дотоод өнцөг ' + d(a) + ' бол гадаад өнцөг ' + d(e) + '. ' if rev else ''}$360 \\div {e} = {360//e}$ бүхэл тоо, ${360//e}$ талтай. Нөгөө хоёрт бүхэл тоо гарахгүй.", f"{'If the interior angle is ' + d(a) + ', the exterior angle is ' + d(e) + '. ' if rev else ''}$360 \\div {e} = {360//e}$ is a whole number: ${360//e}$ sides. The other two do not give a whole number."),
             ("Талын тоо бүхэл байх ёстой. Гадаад өнцөг бүрээр $360$-ыг хуваагаарай.", "The number of sides must be whole. Divide $360$ by each exterior angle."), [f"Eq(Mod(360, {e}), 0)"] + [f"Ne(Mod(360, {ex(v)}), 0)" for v in bad])


@B_.kind("modelling", 1, [(5, 24, 0), (4, 30, 0), (5, 90, 1)])
def _(s, t, rev):
    turn = 360 * s // t if rev else t
    k = 360 // turn
    p = [(0.0, 0.0)]
    for i in range(4):
        p.append(pol(p[-1], 3, turn * i))
    N = ["A"] + [f"p{i}" for i in range(1, 5)]
    pts = dict(zip(N, p))
    pts["q"] = pol(p[1], 2, 0)
    ok(an(p[1], pts["q"], p[2]), turn)
    f = tuple(geo_fig(pts, [seg(N[i], N[i + 1], f"{s} {u}" if i < 1 else None) for i in range(4)] + [seg("p1", "q", dashed=True), ang("p1", "q", "p2", "x°" if rev else dg(t))], show=("A",), height=140) for u in ("м", "m"))
    if rev:
        return P(f"Робот ${s}$ м шулуун яваад зүүн тийш $x$ градус эргэдэг. Үүнийг давтсаар нийт ${t}$ м яваад $A$ цэгт анх удаа буцаж ирэв. Замд нь зөв олон өнцөгт үүссэн бол $x$ хэд вэ?", f"A robot goes ${s}$ m straight, then turns left by $x$ degrees. It repeats this and is back at $A$ for the first time after ${t}$ m in all. Its path is a regular polygon. Find $x$.",
                 n(turn), [(n(k), "sides-not-angle"), (n(180 - turn), "interior-for-exterior", ("Энэ нь дотоод өнцөг. Робот гадаад өнцгөөр эргэнэ.", "That is the interior angle. The robot turns through the exterior angle.")), (n(Q(180, k)), "half-turn", ("Робот нэг тойрохдоо $180^\\circ$ биш, $360^\\circ$ эргэнэ.", "In one trip round the robot turns $360^\\circ$, not $180^\\circ$."))],
                 (f"Талын тоо ${t} \\div {s} = {k}$. Эргэлтүүд нийлээд $360^\\circ$ тул $x = 360 \\div {k} = {turn}$.", f"The path has ${t} \\div {s} = {k}$ sides. The turns add up to $360^\\circ$, so $x = 360 \\div {k} = {turn}$."),
                 ("Робот хэдэн удаа эргэсэн бэ?", "How many turns does the robot make?"), [f"Eq(Rational({t},{s})*{turn}, 360)"], fig=f)
    return P(f"Робот ${s}$ м шулуун яваад зүүн тийш ${t}^\\circ$ эргэдэг. Үүнийг давтсаар $A$ цэгт анх удаа буцаж ирэв. Робот нийт хэдэн метр явсан бэ?", f"A robot goes ${s}$ m straight, then turns left by ${t}^\\circ$. It repeats this until it is back at $A$ for the first time. How many meters does it travel in all?",
             (f"${k*s}$ м", f"${k*s}$ m"), [((f"${k}$ м", f"${k}$ m"), "not-asked", ("Энэ нь талын тоо. Тал бүрийн уртаар үржүүлээрэй.", "That is the number of sides. Multiply by the length of each side.")), ((f"${nm(Q(180*s, t))}$ м", f"${nm(Q(180*s, t))}$ m"), "half-turn", ("Робот нэг тойрохдоо $180^\\circ$ биш, $360^\\circ$ эргэнэ.", "In one trip round the robot turns $360^\\circ$, not $180^\\circ$.")), ((f"${s*t}$ м", f"${s*t}$ m"), "multiplied-angle", ("Уртыг эргэлтийн градусаар үржүүлж болохгүй. Эхлээд талын тоог олно.", "The length cannot be multiplied by the degrees of a turn. Find the number of sides first."))],
             (f"Эргэлтүүд нийлээд $360^\\circ$ тул $360 \\div {t} = {k}$ тал. ${k} \\cdot {s} = {k*s}$ м.", f"The turns add up to $360^\\circ$, so there are $360 \\div {t} = {k}$ sides. ${k} \\cdot {s} = {k*s}$ m."),
             ("Робот нэг бүтэн тойроход нийт хэдэн градус эргэх вэ?", "How many degrees does the robot turn in one full trip round?"), [f"Eq(Rational({k*s},{s})*{t}, 360)"], fig=f)


@B_.kind("reverse", 2, [(0, 30), (1, 40), (2, 24)])
def _(m, e):
    i, k = 180 - e, 360 // e
    st = [(f"гадаад өнцгөөсөө ${i//e}$ дахин их", f"${i//e}$ times as large as its exterior angle", f"{i//e}e + e = 180"), (f"гадаад өнцгөөсөө ${i-e}^\\circ$-аар их", f"${i-e}^\\circ$ larger than its exterior angle", f"(e + {i-e}) + e = 180"), ("", "", "13e + 2e = 180 \\cdot 2")][m]
    if m == 2:
        s = ("Зөв олон өнцөгтийн дотоод ба гадаад өнцгийн харьцаа $13 : 2$. Талын тоог олоорой.", "The interior and exterior angles of a regular polygon are in the ratio $13 : 2$. Find the number of sides.")
        w = (f"$180^\\circ$-ыг $13 + 2 = 15$ хэсэгт хуваавал нэг хэсэг $12^\\circ$. Гадаад өнцөг $2 \\cdot 12 = {e}$ градус, $360 \\div {e} = {k}$ тал.", f"Split $180^\\circ$ into $13 + 2 = 15$ parts of $12^\\circ$. The exterior angle is $2 \\cdot 12 = {e}$ degrees, so there are $360 \\div {e} = {k}$ sides.")
    else:
        s = (f"Зөв олон өнцөгтийн дотоод өнцөг {st[0]}. Талын тоог олоорой.", f"The interior angle of a regular polygon is {st[1]}. Find the number of sides.")
        w = (f"Гадаад өнцгийг $e$ гэвэл ${st[2]}$, $e = {e}$. Иймд $360 \\div {e} = {k}$ тал.", f"Let the exterior angle be $e$. Then ${st[2]}$, so $e = {e}$ and there are $360 \\div {e} = {k}$ sides.")
    c = [f"Eq((({k}-2)*180)/{k}, {i//e}*Rational(360,{k}))", f"Eq(Rational(({k}-2)*180,{k}), Rational(360,{k})+{i-e})", f"Eq(Rational(({k}-2)*180,{k})*2, Rational(360,{k})*13)"][m]
    return P(*s, n(k), [(n(e), "angle-not-sides", ("Энэ нь гадаад өнцгийн хэмжээ. Бодлого талын тоог асуусан.", "That is the size of the exterior angle. The problem asks for the number of sides.")), (n(i), "angle-not-sides", ("Энэ нь дотоод өнцгийн хэмжээ. Бодлого талын тоог асуусан.", "That is the size of the interior angle. The problem asks for the number of sides.")), (n(Q(180, e)), "half-turn", ("Гадаад өнцгүүдийн нийлбэр $180^\\circ$ биш, $360^\\circ$.", "The exterior angles add up to $360^\\circ$, not $180^\\circ$."))],
             w, ("Дотоод ба гадаад өнцөг нийлээд $180^\\circ$ болно.", "The interior and exterior angles add up to $180^\\circ$."), [c])


@B_.kind("figure", 2, [(5, 6), (4, 5), (6, 8)])
def _(p, q):
    x = 360 - inn(p) - inn(q)
    # AB is vertical, one polygon on each side
    L = reg(p, 2.0, (0.0, 0.0), 90)   # goes up, then left
    R = [(-a, b) for a, b in reg(q, 2.0, (0.0, 0.0), 90)]
    pts = {"A": (0, 0), "B": (0, 2), **{f"l{i}": L[i] for i in range(2, p)}, **{f"r{i}": R[i] for i in range(2, q)}}
    ln, rn = ["A", "B"] + [f"l{i}" for i in range(2, p)], ["A", "B"] + [f"r{i}" for i in range(2, q)]
    ok(an((0, 0), L[-1], R[-1]), x)
    f = geo_fig(pts, loop(ln) + loop(rn)[1:] + [ang("A", ln[-1], rn[-1], "x°")], show=("A", "B"), height=190)
    a, b = inn(p), inn(q)
    return P(f"{NAME[p][0].capitalize()} ба {NAME[q][0]} $AB$ нийтлэг талтай. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"{NAME[p][1].capitalize()} and {NAME[q][1]} share the side $AB$. Find $x$, marked in the figure.",
             n(x), [(n(360 - x), "inside-not-outside", ("Энэ нь $A$ дээрх хоёр дотоод өнцгийн нийлбэр. $x$ бол үлдсэн хэсэг.", "That is the sum of the two interior angles at $A$. The angle $x$ is what is left.")), (n(180 - x), "straight-not-round", ("$A$ цэгийг тойрсон өнцгүүд нийлээд $360^\\circ$ болно, $180^\\circ$ биш.", "The angles around $A$ add up to $360^\\circ$, not $180^\\circ$.")), (n(b), "ignored-angle", ("Энэ нь нэг олон өнцөгтийн дотоод өнцөг.", "That is the interior angle of one of the polygons."))],
             (f"$A$ дээрх дотоод өнцгүүд ${nm(a)}^\\circ$ ба ${nm(b)}^\\circ$. $x = 360 - {nm(a)} - {nm(b)} = {nm(x)}$.", f"The interior angles at $A$ are ${nm(a)}^\\circ$ and ${nm(b)}^\\circ$. $x = 360 - {nm(a)} - {nm(b)} = {nm(x)}$."),
             ("Олон өнцөгт тус бүрийн $A$ дээрх дотоод өнцгийг олоорой.", "Find the interior angle of each polygon at $A$."), [f"Eq(Rational(({p}-2)*180,{p})+Rational(({q}-2)*180,{q})+{nm(x)}, 360)"], fig=f)


@B_.kind("modelling", 2, [(4, 6, 12), (3, 10, 15), (4, 5, 20)])
def _(p, q, k):
    a, b, g = inn(p), inn(q), inn(k)
    assert a + b + g == 360
    L = reg(p, 2.0, (0.0, 0.0), 90)
    R = [(-u, v) for u, v in reg(q, 2.0, (0.0, 0.0), 90)]
    pts = {"P": (0, 0), "b": (0, 2), **{f"l{i}": L[i] for i in range(2, p)}, **{f"r{i}": R[i] for i in range(2, q)}}
    ln, rn = ["P", "b"] + [f"l{i}" for i in range(2, p)], ["P", "b"] + [f"r{i}" for i in range(2, q)]
    u = [(L[-1][j] + R[-1][j]) / 2 for j in (0, 1)]
    pts["g"] = tuple(c / math.hypot(*u) * 1.5 for c in u)
    f = geo_fig(pts, loop(ln) + loop(rn)[1:] + [note("g", "?")], show=("P",), height=190)
    two = (f"{NAME[p][0]} ба {NAME[q][0]}", f"{NAME[p][1]} and {NAME[q][1]}")
    return P(f"Шалны $P$ цэгт талууд нь тэнцүү урттай гурван хавтан завсаргүй нийлнэ. Хоёр нь {two[0]}. Гурав дахь нь хэдэн талтай зөв олон өнцөгт вэ?", f"Three floor tiles with sides of the same length meet at the point $P$ with no gap. Two of them are {two[1]}. The third is also a regular polygon. How many sides does it have?",
             n(k), [(n(g), "angle-not-sides", ("Энэ нь гурав дахь хавтангийн дотоод өнцөг. Бодлого талын тоог асуусан.", "That is the interior angle of the third tile. The problem asks for its number of sides.")), (n(180 - g), "angle-not-sides", ("Энэ нь гурав дахь хавтангийн гадаад өнцөг. $360$-ыг түүнд хуваана.", "That is the exterior angle of the third tile. Divide $360$ by it.")), (n(k - 2), "triangles-for-sides", ("Энэ нь $n - 2$, гурвалжны тоо. Талын тоо $2$-оор их.", "That is $n - 2$, the number of triangles. There are $2$ more sides.")), (n(a + b), "angle-not-sides", ("Энэ нь эхний хоёр хавтангийн өнцгийн нийлбэр.", "That is the sum of the angles of the first two tiles."))],
             (f"Гурав дахь дотоод өнцөг $360 - {nm(a)} - {nm(b)} = {nm(g)}$ градус. Гадаад өнцөг $180 - {nm(g)} = {nm(180-g)}$ градус тул $360 \\div {nm(180-g)} = {k}$ тал.", f"The third interior angle is $360 - {nm(a)} - {nm(b)} = {nm(g)}$ degrees. The exterior angle is $180 - {nm(g)} = {nm(180-g)}$ degrees, so there are $360 \\div {nm(180-g)} = {k}$ sides."),
             ("$P$ цэгийг тойрсон гурван өнцөг нийлээд хэдэн градус вэ?", "How many degrees do the three angles around $P$ make together?"), [f"Eq(Rational(({p}-2)*180,{p})+Rational(({q}-2)*180,{q})+Rational(({k}-2)*180,{k}), 360)"], fig=f)


@B_.kind("figure", 2, [(5,), (9,), (10,)])
def _(k):
    i = inn(k)
    b = (180 - i) / 2
    x = i - b
    p = reg(k, 2.0)
    N = ["A", "B", "C", "D"] + [f"p{j}" for j in range(4, k)]
    pts = dict(zip(N, p))
    ok(an(pts["C"], pts["A"], pts["D"]), x)
    f = geo_fig(pts, loop(N) + [seg("A", "C", color="accent"), ang("C", "A", "D", "x°")], show=LET, height=190)
    g = {5: "таван", 9: "есөн", 10: "арван"}[k]
    return P(f"Зурагт зөв {g} өнцөгтийг үзүүлэв. $A$, $B$, $C$, $D$ нь дараалсан оройнууд. $x$-ийг олоорой.", f"The figure shows {NAME[k][1]}. $A$, $B$, $C$ and $D$ are vertices in order. Find $x$.",
             n(x), [(n(b), "not-asked", ("Энэ нь $\\angle ACB$. $x$ бол $C$ өнцгийн үлдсэн хэсэг.", "That is $\\angle ACB$. The angle $x$ is the rest of the angle at $C$.")), (n(i), "whole-angle", ("Энэ нь $C$ өнцөг бүхэлдээ. $AC$ диагональ түүнийг хуваасан.", "That is the whole angle at $C$. The diagonal $AC$ divides it.")), (n(i / 2), "bisected", ("$AC$ диагональ $C$ өнцгийг хагаслахгүй.", "The diagonal $AC$ does not halve the angle at $C$."))],
             (f"Дотоод өнцөг ${nm(i)}^\\circ$. $AB = BC$ тул $\\angle ACB = (180 - {nm(i)}) \\div 2 = {nm(b)}$ градус. $x = {nm(i)} - {nm(b)} = {nm(x)}$.", f"Each interior angle is ${nm(i)}^\\circ$. $AB = BC$, so $\\angle ACB = (180 - {nm(i)}) \\div 2 = {nm(b)}$ degrees. $x = {nm(i)} - {nm(b)} = {nm(x)}$."),
             ("$ABC$ гурвалжин ямар гурвалжин вэ?", "What kind of triangle is $ABC$?"), [f"Eq(Rational(({k}-2)*180,{k}) - (180-Rational(({k}-2)*180,{k}))/2, {nm(x)})"], fig=f)


@B_.kind("figure", 2, [(5,), (9,), (12,)])
def _(k):
    e = Q(360, k)
    x = 180 - 2 * e
    p = reg(k, 2.0, w=-float(e))   # BC at the bottom, so that P lies below it
    N = ["A", "B", "C", "D"] + [f"p{j}" for j in range(4, k)]
    pts = dict(zip(N, p))
    pts["P"] = cross(pts["A"], pts["B"], pts["D"], pts["C"])
    ok(an(pts["P"], pts["A"], pts["D"]), x)
    f = geo_fig(pts, loop(N) + [seg("B", "P", dashed=True), seg("C", "P", dashed=True)], show=LET + ("P",), height=210)
    g = {5: "таван", 9: "есөн", 12: "арван хоёр"}[k]
    return P(f"Зөв {g} өнцөгтийн дараалсан оройнууд нь $A$, $B$, $C$, $D$. $AB$ ба $DC$ талуудыг үргэлжлүүлэхэд $P$ цэгт огтлолцжээ. $\\angle BPC$ хэдэн градус вэ?", f"$A$, $B$, $C$ and $D$ are vertices in order of {NAME[k][1]}. The sides $AB$ and $DC$ are extended and meet at $P$. Find $\\angle BPC$, in degrees.",
             d(x), [(d(e), "not-asked", ("Энэ нь гадаад өнцөг, $PBC$ гурвалжны суурийн өнцөг.", "That is the exterior angle, a base angle of triangle $PBC$.")), (d(180 - e), "interior-for-exterior", ("Энэ нь олон өнцөгтийн дотоод өнцөг.", "That is the interior angle of the polygon.")), (d(2 * e), "two-not-third", ("Энэ нь $PBC$ гурвалжны $B$ ба $C$ өнцгийн нийлбэр. $180$-аас хасаарай.", "That is the sum of the angles at $B$ and $C$ in triangle $PBC$. Subtract it from $180$."))],
             (f"$\\angle PBC = \\angle PCB = 360 \\div {k} = {nm(e)}$ градус. $\\angle BPC = 180 - 2 \\cdot {nm(e)} = {nm(x)}$ градус.", f"$\\angle PBC = \\angle PCB = 360 \\div {k} = {nm(e)}$ degrees. $\\angle BPC = 180 - 2 \\cdot {nm(e)} = {nm(x)}$ degrees."),
             ("$PBC$ гурвалжны $B$ ба $C$ өнцөг олон өнцөгтийн ямар өнцөг вэ?", "What kind of angles of the polygon are the angles at $B$ and $C$ of triangle $PBC$?"), [f"Eq(180-2*Rational(360,{k}), {nm(x)})"], fig=f)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Параллелограммын чанарууд", "Properties of parallelograms"),
         ("Эсрэг орших тал ба өнцөг тэнцүү, өрөөл (зэргэлдээ) өнцгүүд нийлээд $180^\\circ$, диагоналиуд харилцан хуваана (огтлолцлын цэгээрээ таллан хуваагдана).", "Opposite sides and angles are equal, neighbouring angles add up to $180^\\circ$, and the diagonals bisect each other."),
         ("Параллелограммын тал, өнцөг, диагоналийг чанараар нь олох.", "Find sides, angles and diagonals of a parallelogram from its properties."),
         ("Өнцөг тэнцүү юү, эсвэл нийлээд $180^\\circ$ болох уу гэдгийг эхэлж шийднэ.", "First decide: are the angles equal, or do they add up to $180^\\circ$?"))


@C.kind("figure", 1, [(35, 50, 0), (42, 61, 0), (28, 110, 1)])
def _(a, b, rev):
    c = 180 - a - b
    acb = c if rev else b
    B_ang = b if rev else c
    # triangle ABC: AB is the base
    AB = 6.0
    BC = AB * math.sin(math.radians(a)) / math.sin(math.radians(acb))
    g = pgram(AB, BC, 180 - B_ang)
    ok(an(g["A"], g["B"], g["C"]), a), ok(an(g["C"], g["A"], g["B"]), acb)
    f = geo_fig(g, loop(list(LET)) + [seg("A", "C"), ang("A", "B", "C", dg(a))] + ([ang("D", "A", "C", dg(b)), ang("A", "C", "D", "x°")] if rev else [ang("C", "A", "B", dg(b)), ang("D", "A", "C", "x°")]), show=LET, height=170)
    if rev:
        return P(f"$ABCD$ параллелограммын $AC$ диагоналийг татжээ. $\\angle BAC = {a}^\\circ$, $\\angle D = {b}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"The diagonal $AC$ of parallelogram $ABCD$ is drawn. $\\angle BAC = {a}^\\circ$ and $\\angle D = {b}^\\circ$. Find $x$, marked in the figure.",
                 n(c), [(n(180 - b), "whole-angle", ("Энэ нь $\\angle BAD$ бүхэлдээ. Түүнээс $\\angle BAC$-г хасна.", "That is the whole of $\\angle BAD$. Subtract $\\angle BAC$ from it.")), (n(b - a), "neighbours-equal", ("$\\angle A$ ба $\\angle D$ тэнцүү биш, нийлээд $180^\\circ$ болно.", "$\\angle A$ and $\\angle D$ are not equal. They add up to $180^\\circ$.")), (n(a), "bisected", ("Диагональ параллелограммын өнцгийг ерөнхийдөө хагаслахгүй.", "A diagonal does not in general halve an angle of a parallelogram."))],
                 (f"$\\angle A + \\angle D = 180^\\circ$ тул $\\angle A = 180 - {b} = {180-b}$ градус. $x = {180-b} - {a} = {c}$.", f"$\\angle A + \\angle D = 180^\\circ$, so $\\angle A = 180 - {b} = {180-b}$ degrees. $x = {180-b} - {a} = {c}$."),
                 ("Эхлээд $\\angle BAD$-г бүхэлд нь олоорой.", "Find the whole of $\\angle BAD$ first."), [f"Eq({a}+{c}+{b}, 180)"], fig=f)
    return P(f"$ABCD$ параллелограммын $AC$ диагоналийг татжээ. $\\angle BAC = {a}^\\circ$, $\\angle ACB = {b}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"The diagonal $AC$ of parallelogram $ABCD$ is drawn. $\\angle BAC = {a}^\\circ$ and $\\angle ACB = {b}^\\circ$. Find $x$, marked in the figure.",
             n(c), [(n(a + b), "neighbours-equal", ("Энэ нь $\\angle BAD$. $D$ өнцөг түүнтэй нийлээд $180^\\circ$ болно.", "That is $\\angle BAD$. The angle at $D$ makes $180^\\circ$ with it.")), (n(180 - a), "ignored-angle", (f"${b}^\\circ$ өнцгийг ашиглаагүй байна.", f"The angle of ${b}^\\circ$ was not used.")), (n(180 - b), "ignored-angle", (f"${a}^\\circ$ өнцгийг ашиглаагүй байна.", f"The angle of ${a}^\\circ$ was not used."))],
             (f"$ABC$ гурвалжинд $\\angle B = 180 - {a} - {b} = {c}$ градус. Эсрэг орших өнцгүүд тэнцүү тул $x = {c}$.", f"In triangle $ABC$, $\\angle B = 180 - {a} - {b} = {c}$ degrees. Opposite angles are equal, so $x = {c}$."),
             ("$D$ өнцөгтэй тэнцүү өнцгийг $ABC$ гурвалжнаас олоорой.", "Find an angle in triangle $ABC$ that equals the angle at $D$."), [f"Eq({a}+{b}+{c}, 180)"], fig=f)


@C.kind("stripped-drill", 1, [("next", (3, 10), (2, 20)), ("opp", (5, -15), (3, 25)), ("alt", (4, -6), (2, 18))])
def _(m, p, q):
    u, v = lin(*p), lin(*q)
    x = Q(180 - p[1] - q[1], p[0] + q[0]) if m == "next" else Q(q[1] - p[1], p[0] - q[0])
    a = p[0] * x + p[1]
    if m == "alt":
        AB, DC = 6.0, None
        g = pgram(6, 6 * math.sin(math.radians(float(a))) / math.sin(math.radians(75 - float(a) + 1)), 76)
        ok(an(g["A"], g["B"], g["C"]), a)
    else:
        g = pgram(6, 3.6, float(a))
    at = {"next": ("A", "B"), "opp": ("A", "C"), "alt": ("A", "C")}[m]
    ends = {"next": (("B", "D"), ("A", "C")), "opp": (("B", "D"), ("B", "D")), "alt": (("B", "C"), ("D", "A"))}[m]
    f = geo_fig(g, loop(list(LET)) + ([seg("A", "C")] if m == "alt" else []) + [ang(at[0], *ends[0], f"({u})°"), ang(at[1], *ends[1], f"({v})°")], show=LET, height=170)
    eq = f"${u} = {v}$"
    su = f"$({u}) + ({v}) = 180$"
    ans, bad = (su, eq) if m == "next" else (eq, su)
    r = {"next": ("Тэмдэглэсэн хоёр өнцөг нэг талын хоёр үзүүрт байгаа өрөөл өнцөг. Өрөөл өнцгүүд нийлээд $180^\\circ$ болно.", "The two marked angles lie along one side. Neighbouring angles add up to $180^\\circ$."),
         "opp": ("Тэмдэглэсэн хоёр өнцөг эсрэг орших өнцөг тул тэнцүү.", "The two marked angles are opposite angles, so they are equal."),
         "alt": ("$AB$ ба $DC$ параллель. Тэмдэглэсэн хоёр өнцөг $AC$ огтлогчийн дотоод солбисон өнцөг тул тэнцүү.", "$AB$ and $DC$ are parallel. The marked angles are alternate interior angles on $AC$, so they are equal.")}[m]
    return P("$ABCD$ параллелограммын хоёр өнцгийг тэмдэглэжээ. $x$-ийг олох тэгшитгэлийг бичээрэй. Бодох хэрэггүй.", "Two angles are marked in parallelogram $ABCD$. Write an equation for $x$. Do not solve it.",
             ans, [(bad, "equal-or-180", r), (f"$({u}) + ({v}) = 360$", "whole-turn", ("$360^\\circ$ нь дөрвөн өнцгийн нийлбэр. Энд хоёр өнцөг байна.", "$360^\\circ$ is the sum of all four angles. Here there are two.")), (f"$({u}) + ({v}) = 90$", "right-angle", ("Зурагт тэгш өнцөг өгөөгүй.", "No right angle is given in the figure."))],
             (f"{r[0]} Иймд {ans}.", f"{r[1]} So {ans}."),
             ("Хоёр өнцөг эсрэг орших, өрөөл, эсвэл солбисон өнцгийн аль нь вэ?", "Are the two angles opposite, neighbouring or alternate?"), [f"Eq({p[0]}*Rational({x.p},{x.q})+({p[1]}), {'180-' if m == 'next' else ''}({q[0]}*Rational({x.p},{x.q})+({q[1]})))"], fig=f)


@C.kind("multi-step", 2, [(36, 4, 0), (50, 5, 0), (44, 6, 1)])
def _(p, k, short):
    a, b = Q(p, 4) + Q(k, 2), Q(p, 4) - Q(k, 2)
    g = pgram(float(a), float(b), 65)
    g["O"] = mid(g["A"], g["C"])
    f = geo_fig(g, loop(list(LET)) + [seg("A", "C"), seg("B", "D")], show=LET + ("O",), height=170)
    r, o, nmr = (b, a, "BC") if short else (a, b, "AB")
    return P(f"$ABCD$ параллелограммын периметр ${p}$, диагоналиуд нь $O$ цэгт огтлолцоно. $AOB$ гурвалжны периметр $BOC$ гурвалжныхаас {W(k, 'ins')} их. ${nmr}$ талыг олоорой.", f"Parallelogram $ABCD$ has perimeter ${p}$ and its diagonals meet at $O$. The perimeter of triangle $AOB$ is ${k}$ more than the perimeter of triangle $BOC$. Find ${nmr}$.",
             n(r), [(n(o), "other-one", ("Энэ нь зэргэлдээ талын урт. $AB$ нь $BC$-ээс урт.", "That is the length of the neighbouring side. $AB$ is longer than $BC$.")), (n(Q(p, 2)), "not-asked", ("Энэ нь зэргэлдээ хоёр талын нийлбэр.", "That is two neighbouring sides together.")), (n(Q(p, 2) - k), "not-halved", ("Нийлбэрээс ялгаврыг хасахад богино талыг хоёр дахин авсан урт гарна. $2$-т хуваана.", "The sum minus the difference is twice the shorter side. Divide by $2$."))],
             (f"$AO = OC$, $BO$ нийтлэг тул периметрүүдийн ялгавар $AB - BC = {k}$. Мөн $AB + BC = {p//2}$. Эндээс $AB = {nm(a)}$, $BC = {nm(b)}$.", f"$AO = OC$ and $BO$ is common, so the difference of the perimeters is $AB - BC = {k}$. Also $AB + BC = {p//2}$. So $AB = {nm(a)}$ and $BC = {nm(b)}$."),
             ("Хоёр гурвалжны периметрт аль хэрчмүүд нь тэнцүү байна вэ?", "Which segments are equal in the two perimeters?"), [f"Eq(2*({a}+{b}), {p})", f"Eq({a}-{b}, {k})"], fig=f)


@C.kind("multi-step", 2, [(6, 4, 0), (7, 5, 1), (8, 3, 2)])
def _(ab, ec, m):
    bc, p = ab + ec, 2 * (2 * ab + ec)
    g = pgram(ab, bc, 64, up=True)
    g["E"] = (g["B"][0] + ab, g["B"][1])
    ok(an(g["A"], g["B"], g["E"]), 32), ok(an(g["A"], g["D"], g["E"]), 32)
    f = geo_fig(g, loop(list(LET)) + [seg("A", "E", color="accent"), ang("A", "B", "E", arcs=1), ang("A", "E", "D", arcs=1)], show=LET + ("E",), height=170)
    give = [(f"$BE = {ab}$, $EC = {ec}$", f"$BE = {ab}$ and $EC = {ec}$"), (f"$AB = {ab}$, $EC = {ec}$", f"$AB = {ab}$ and $EC = {ec}$"), (f"$EC = {ec}$, $ABCD$-ийн периметр ${p}$", f"$EC = {ec}$ and the perimeter of $ABCD$ is ${p}$")][m]
    ask = [("Параллелограммын периметрийг олоорой.", "Find the perimeter of the parallelogram."), ("$AD$ талыг олоорой.", "Find $AD$."), ("$AB$ талыг олоорой.", "Find $AB$.")][m]
    ans = [p, bc, ab][m]
    key = ("$\\angle BAE = \\angle EAD = \\angle BEA$ тул $AB = BE$.", "$\\angle BAE = \\angle EAD = \\angle BEA$, so $AB = BE$.")
    why = [(f"$AB = {ab}$, $BC = {ab} + {ec} = {bc}$, периметр $2 \\cdot ({ab} + {bc}) = {p}$.", f"$AB = {ab}$, $BC = {ab} + {ec} = {bc}$, and the perimeter is $2 \\cdot ({ab} + {bc}) = {p}$."), (f"$BE = {ab}$, $AD = BC = {ab} + {ec} = {bc}$.", f"$BE = {ab}$ and $AD = BC = {ab} + {ec} = {bc}$."),
           (f"$AB = y$ гэвэл $BC = y + {ec}$. $2 \\cdot (y + y + {ec}) = {p}$, $y = {ab}$.", f"Let $AB = y$. Then $BC = y + {ec}$ and $2 \\cdot (y + y + {ec}) = {p}$, so $y = {ab}$.")][m]
    wr = [[(n(2 * (ab + ec)), "partial-side", ("$BC$ тал $BE$ ба $EC$ хоёроос бүтнэ.", "The side $BC$ is made of $BE$ and $EC$.")), (n(ab + bc), "half-perimeter", ("Энэ нь хагас периметр.", "That is half of the perimeter.")), (n(2 * (ec + bc)), "wrong-equal", ("$AB$ нь $EC$-тэй биш, $BE$-тэй тэнцүү.", "$AB$ equals $BE$, not $EC$."))],
          [(n(ab), "partial-side", ("Энэ нь $BE$ хэсэг. $EC$-г нэмнэ.", "That is only $BE$. Add $EC$.")), (n(2 * ec), "wrong-equal", ("$E$ нь $BC$ талын дундаж цэг биш.", "$E$ is not the midpoint of $BC$.")), (n(2 * ab), "wrong-equal", ("$EC$ нь $BE$-тэй тэнцүү биш.", "$EC$ is not equal to $BE$."))],
          [(n(bc), "other-one", ("Энэ нь $BC$ талын урт.", "That is the length of $BC$.")), (n(p // 2), "half-perimeter", ("Энэ нь зэргэлдээ хоёр талын нийлбэр.", "That is two neighbouring sides together.")), (n(Q(p, 2) - ec), "not-halved", ("Энэ нь $AB$ ба $BE$ хоёрын нийлбэр. $2$-т хуваана.", "That is $AB$ and $BE$ together. Divide by $2$."))]][m]
    return P(f"$ABCD$ параллелограммын $A$ өнцгийн биссектрис $BC$ талыг $E$ цэгт огтолно. {give[0]}. {ask[0]}", f"The bisector of the angle at $A$ of parallelogram $ABCD$ meets the side $BC$ at $E$. {give[1]}. {ask[1]}",
             n(ans), wr, (f"{key[0]} {why[0]}", f"{key[1]} {why[1]}"), ("$\\angle BEA$ аль өнцөгтэй тэнцүү вэ? $BC \\parallel AD$ гэдгийг ашиглаарай.", "What does $\\angle BEA$ equal? Use $BC \\parallel AD$."), [f"Eq(2*({ab}+({ab}+{ec})), {p})", f"Eq({ab}+{ec}, {bc})"], fig=f)


@C.kind("figure", 2, [((1, 2, 14), (3, -1, 7), (4, 5)), ((2, 1, 13), (1, -1, 2), (5, 3)), ((1, 1, 9), (3, -2, 7), (5, 4))])
def _(e1, e2, s):
    def ex(e, sep=" "):
        a, b = e[0], e[1]
        t = "x" if a == 1 else f"{a}x"
        return f"{t} {'+' if b > 0 else '−'} {'' if abs(b) == 1 else abs(b)}y"
    tx = lambda e: ex(e).replace("−", "-")
    x, y = s
    assert e1[0] * x + e1[1] * y == e1[2] and e2[0] * x + e2[1] * y == e2[2]
    k = 5.5 / e1[2]
    o = (0.0, 0.0)
    q = max(e2[2] * k, 2.1)  # b: 2 to 13 would close the figure up; then it says "not to scale"
    pts = {"O": o, "A": pol(o, 5.5, 200), "C": pol(o, 5.5, 20), "B": pol(o, q, 292), "D": pol(o, q, 112)}
    f = geo_fig(pts, loop(list(LET)) + [seg("A", "O", ex(e1)), seg("O", "C", str(e1[2])), seg("B", "O", ex(e2)), seg("O", "D", str(e2[2]))], show=LET + ("O",), height=210)
    pr = lambda a, b: f"$({nm(a)},\\ {nm(b)})$"
    ns = ("", "") if q == e2[2] * k else (" Зураг масштабгүй.", " The figure is not to scale.")
    return P(f"$ABCD$ параллелограммын диагоналиуд $O$ цэгт огтлолцоно. $AO = {tx(e1)}$, $OC = {e1[2]}$, $BO = {tx(e2)}$, $OD = {e2[2]}$. $(x, y)$ хосыг олоорой.{ns[0]}", f"The diagonals of parallelogram $ABCD$ meet at $O$. $AO = {tx(e1)}$, $OC = {e1[2]}$, $BO = {tx(e2)}$, $OD = {e2[2]}$. Find the pair $(x, y)$.{ns[1]}",
             pr(x, y), [(pr(y, x), "swapped", ("$x$ ба $y$-ийн байрыг сольжээ.", "The values of $x$ and $y$ are swapped.")), (pr(2 * x, 2 * y), "whole-diagonal", ("Хагасыг бүтэн диагональтай тэнцүүлжээ. $AO$ нь $OC$-тэй тэнцүү.", "That sets a half equal to a whole diagonal. $AO$ equals $OC$.")), (pr(Q(x, 2), Q(y, 2)), "halved-again", ("Өгсөн тоонууд диагоналийн хагас. Дахин $2$-т хуваахгүй.", "The given numbers are already halves of the diagonals. Do not halve them again."))],
             (f"Диагоналиуд харилцан хуваана: ${tx(e1)} = {e1[2]}$, ${tx(e2)} = {e2[2]}$. Системийг бодвол $x = {x}$, $y = {y}$.", f"The diagonals bisect each other: ${tx(e1)} = {e1[2]}$ and ${tx(e2)} = {e2[2]}$. The system gives $x = {x}$, $y = {y}$."),
             ("$AO$ ба $OC$, $BO$ ба $OD$ хосуудын тухай юу мэдэх вэ?", "What do you know about $AO$ and $OC$, and about $BO$ and $OD$?"), [f"Eq({e1[0]}*{x}+({e1[1]})*{y}, {e1[2]})", f"Eq({e2[0]}*{x}+({e2[1]})*{y}, {e2[2]})"], fig=f)


@C.kind("figure", 3, [(55, 0), (48, 0), (64, 1)])
def _(a, rev):
    g = pgram(5, 5.6, a, up=True)
    E = (g["B"][0], 0.0)
    A_, B, Cc, D = (g[k] for k in LET)
    t = 5.6 * math.cos(math.radians(a))  # CF along CD
    F_ = mid(Cc, D, t / 5)
    assert 0 < t < 5 and 0 < E[0] < 5.6
    ok(an(F_, B, D), 90), ok(an(B, E, F_), a), ok(an(E, B, D), 90)
    f = geo_fig({**g, "E": E, "F": F_}, loop(list(LET)) + [seg("B", "E", color="accent"), seg("B", "F", color="accent"), ang("E", "B", "D", right=True), ang("F", "B", "D", right=True), ang("B", "E", "F", "x°" if rev else dg(a))] + ([ang("A", "B", "E", dg(a))] if rev else []), show=LET + ("E", "F"), height=190)
    ob = 180 - a
    base = ("$ABCD$ параллелограммын мохоо өнцгийн $B$ оройноос $AD$, $DC$ талууд руу $BE$, $BF$ өндрүүдийг татжээ.", "$BE$ and $BF$ are the heights of parallelogram $ABCD$ from the obtuse vertex $B$ to the sides $AD$ and $DC$.")
    if rev:
        return P(f"{base[0]} $\\angle A = {a}^\\circ$ бол зурагт тэмдэглэсэн $x$ хэд вэ?", f"{base[1]} $\\angle A = {a}^\\circ$. Find $x$, marked in the figure.",
                 n(a), [(n(ob), "whole-angle", ("Энэ нь $\\angle ABC$ бүхэлдээ.", "That is the whole of $\\angle ABC$.")), (n(90 - a), "not-asked", ("Энэ нь $\\angle ABE$.", "That is $\\angle ABE$.")), (n(180 - 2 * a), "not-asked", ("Энэ нь $\\angle ABE$ ба $\\angle FBC$ хоёрын нийлбэр.", "That is $\\angle ABE$ and $\\angle FBC$ together."))],
                 (f"$\\angle D = 180 - {a} = {ob}$ градус. $BEDF$ дөрвөн өнцөгтөд $x = 360 - 90 - 90 - {ob} = {a}$.", f"$\\angle D = 180 - {a} = {ob}$ degrees. In quadrilateral $BEDF$, $x = 360 - 90 - 90 - {ob} = {a}$."),
                 ("$BEDF$ дөрвөн өнцөгтийн өнцгүүдийг бичээрэй.", "Write down the angles of quadrilateral $BEDF$."), [f"Eq(90+90+(180-{a})+{a}, 360)"], fig=f)
    return P(f"{base[0]} $\\angle EBF = {a}^\\circ$ бол $\\angle ABC$ хэдэн градус вэ?", f"{base[1]} $\\angle EBF = {a}^\\circ$. Find $\\angle ABC$, in degrees.",
             d(ob), [(d(a), "neighbours-equal", ("Энэ нь параллелограммын хурц өнцөг. $\\angle ABC$ мохоо.", "That is the acute angle of the parallelogram. $\\angle ABC$ is obtuse.")), (d(90 + a), "ignored-angle", ("$\\angle ABF$ тэгш өнцөг ч гэсэн $\\angle EBF$ түүн дотор орсон. Хоёуланг нэмж болохгүй.", "$\\angle ABF$ is a right angle, but $\\angle EBF$ is already inside it. Do not add the two.")), (d(90 - a), "not-asked", ("Энэ нь $\\angle ABE$, $\\angle ABC$-ийн нэг хэсэг.", "That is $\\angle ABE$, only a part of $\\angle ABC$."))],
             (f"$BEDF$ дөрвөн өнцөгтөд $\\angle D = 360 - 90 - 90 - {a} = {ob}$ градус. Эсрэг орших өнцгүүд тэнцүү тул $\\angle ABC = {ob}$ градус.", f"In quadrilateral $BEDF$, $\\angle D = 360 - 90 - 90 - {a} = {ob}$ degrees. Opposite angles are equal, so $\\angle ABC = {ob}$ degrees."),
             ("$BEDF$ дөрвөн өнцөгтийн өнцгүүдийг бичээрэй.", "Write down the angles of quadrilateral $BEDF$."), [f"Eq(90+90+{a}+{ob}, 360)"], fig=f)


@C.kind("multi-step", 3, [(10, 8, 0), (13, 10, 0), (17, 16, 1)])
def _(s, b, rev):
    h = math.sqrt(s * s - b * b / 4)
    A_, B, Cc = (b / 2, h), (0.0, 0.0), (float(b), 0.0)
    t = 0.36
    D = mid(B, Cc, t)
    E, F_ = mid(B, A_, t), mid(A_, Cc, t)
    ok(dist(A_, E) + dist(E, D), s)
    f = geo_fig({"A": A_, "B": B, "C": Cc, "D": D, "E": E, "F": F_}, [seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("D", "E", color="accent"), seg("D", "F", color="accent")], show=LET + ("E", "F"), height=190)
    base = lambda t_: (f"$ABC$ гурвалжинд $AB = AC{t_[0]}$, $BC = {b}$. $BC$ талын $D$ цэгээс $DE \\parallel AC$, $DF \\parallel AB$ татжээ.", f"In triangle $ABC$, $AB = AC{t_[0]}$ and $BC = {b}$. From the point $D$ on $BC$, $DE \\parallel AC$ and $DF \\parallel AB$ are drawn.")
    key = ("$\\angle EDB = \\angle C = \\angle B$ тул $ED = EB$. Иймд $AE + ED = AE + EB = AB$.", "$\\angle EDB = \\angle C = \\angle B$, so $ED = EB$. Then $AE + ED = AE + EB = AB$.")
    h_ = ("$EBD$ гурвалжин ямар гурвалжин вэ?", "What kind of triangle is $EBD$?")
    if rev:
        a = base(("",))
        return P(f"{a[0]} $AEDF$-ийн периметр ${2*s}$ бол $AB$ талыг олоорой.", f"{a[1]} The perimeter of $AEDF$ is ${2*s}$. Find $AB$.",
                 n(s), [(n(Q(s, 2)), "not-a-rhombus", ("$AEDF$ параллелограмм боловч заавал ромб биш, талыг нь $4$-т хувааж олохгүй.", "$AEDF$ is a parallelogram but not always a rhombus, so its side is not found by dividing by $4$.")), (n(2 * s), "not-halved", ("Энэ нь периметр өөрөө. $AE + ED$ түүний хагас.", "That is the perimeter itself. $AE + ED$ is half of it.")), (n(Q(2 * s - b, 2)), "wrong-perimeter", ("$BC$ тал $AEDF$-ийн периметрт орохгүй.", "The side $BC$ is not part of the perimeter of $AEDF$."))],
                 (f"{key[0]} $AEDF$ параллелограмм тул $AB = {2*s} \\div 2 = {s}$.", f"{key[1]} $AEDF$ is a parallelogram, so $AB = {2*s} \\div 2 = {s}$."), h_, [f"Eq(2*{s}, {2*s})", f"{b} < 2*{s}"], fig=f)
    a = base((f" = {s}",))
    return P(f"{a[0]} $AEDF$ дөрвөн өнцөгтийн периметрийг олоорой.", f"{a[1]} Find the perimeter of quadrilateral $AEDF$.",
             n(2 * s), [(n(s), "half-perimeter", ("Энэ нь зөвхөн $AE + ED$. Нөгөө хоёр талыг нэмнэ.", "That is only $AE + ED$. Add the other two sides.")), (n(2 * s + b), "wrong-perimeter", ("Энэ нь $ABC$ гурвалжны периметр.", "That is the perimeter of triangle $ABC$.")), (n(s + b), "wrong-perimeter", ("$BC$ тал $AEDF$-ийн периметрт орохгүй.", "The side $BC$ is not part of the perimeter of $AEDF$."))],
             (f"{key[0]} $AEDF$ параллелограмм тул периметр $2 \\cdot {s} = {2*s}$.", f"{key[1]} $AEDF$ is a parallelogram, so its perimeter is $2 \\cdot {s} = {2*s}$."), h_, [f"Eq(2*(Rational(36,100)*{s}+Rational(64,100)*{s}), {2*s})"], fig=f)


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Параллелограмм гэж батлах", "Proving a parallelogram"),
          ("Таван шинжийн аль нэг нь биелбэл хангалттай. Нөхцөл бүрийг параллелограмм биш дүрсээр сорьж үзээрэй.", "Any one of the five tests is enough. Try each condition on a shape that is not a parallelogram."),
          ("Дөрвөн өнцөгт заавал параллелограмм болох нөхцөлийг таньж, баталгааны алхмыг шалгах.", "Tell which conditions force a parallelogram, and check the steps of a proof."),
          ("Хоёр хос тал параллель, хоёр хос тал тэнцүү, хоёр хос өнцөг тэнцүү, диагоналиуд харилцан хуваах, эсвэл нэг хос тал параллель бөгөөд тэнцүү.", "Two pairs of sides parallel, two pairs of sides equal, two pairs of angles equal, diagonals that bisect each other, or one pair of sides both parallel and equal."))

TRAP = ["Eq((1-0)**2+2**2, (6-5)**2+(0-2)**2)", "Ne(6-0, 5-1)"]            # A(0,0) B(6,0) C(5,2) D(1,2): AB || DC, AD = BC, AC = BD
KITE = ["Eq(3**2+1**2, 1**2+3**2)", "Ne(3**2+1**2, 3**2+5**2)"]              # diagonals meet at right angles at O, AO = 1, BO = OD = 3, OC = 5


@D_.kind("compare", 2, [(0,), (1,), (2,)])
def _(i):
    rows, ans, w, chk = [
        (["$AB = DC$, $AD = BC$", "$AB \\parallel DC$, $AD = BC$", "$AO = OC$, $BO = OD$", "$AC = BD$"], "1,\\ 3",
         [("1,\\ 2,\\ 3", "mixed-pair", ("$2$-р мөр: адил хажуут трапец ч энэ нөхцөлийг хангана.", "Row $2$: an isosceles trapezoid fits this condition too.")), ("1,\\ 3,\\ 4", "equal-diagonals", ("$4$-р мөр: адил хажуут трапецын диагоналиуд ч тэнцүү.", "Row $4$: an isosceles trapezoid also has equal diagonals.")), ("1", "missed-one", ("Диагоналиудын тухай мөрүүдийг дахин хараарай.", "Look again at the rows about the diagonals."))], TRAP),
        (["$AB \\parallel DC$, $AB = DC$", "$\\angle A = \\angle C$", "$AB = AD$, $CB = CD$", "$\\angle A = \\angle C$, $\\angle B = \\angle D$"], "1,\\ 4",
         [("1,\\ 2,\\ 4", "one-angle-pair", ("$2$-р мөр: цаасан шувууны нэг хос эсрэг орших өнцөг ч тэнцүү.", "Row $2$: a kite also has one pair of equal opposite angles.")), ("1,\\ 3,\\ 4", "adjacent-sides", ("$3$-р мөр: зэргэлдээ талууд тэнцүү бол цаасан шувуу ч байж болно.", "Row $3$: with equal neighbouring sides it can be a kite.")), ("4", "missed-one", ("Нэг хос тал параллель бөгөөд тэнцүү байвал хангалттай.", "One pair of sides that is both parallel and equal is enough."))], KITE),
        (["$AC \\perp BD$", "$AB \\parallel DC$, $\\angle A = \\angle C$", "$\\angle A = \\angle B = 90^\\circ$", "$AB \\parallel DC$, $AD \\parallel BC$"], "2,\\ 4",
         [("4", "missed-one", ("$2$-р мөр: $\\angle A + \\angle D = 180^\\circ$ тул $\\angle C + \\angle D = 180^\\circ$, эндээс $AD \\parallel BC$.", "Row $2$: $\\angle A + \\angle D = 180^\\circ$, so $\\angle C + \\angle D = 180^\\circ$ and $AD \\parallel BC$.")), ("2,\\ 3,\\ 4", "right-trapezoid", ("$3$-р мөр: хоёр тэгш өнцөгтэй трапец бий.", "Row $3$: there is a trapezoid with two right angles.")), ("1,\\ 2,\\ 4", "perpendicular-diagonals", ("$1$-р мөр: цаасан шувууны диагоналиуд ч перпендикуляр.", "Row $1$: the diagonals of a kite are perpendicular too."))], KITE)][i]
    t = lambda h: table(["№", h], [[f"${j+1}$", r] for j, r in enumerate(rows)])
    return P(f"$ABCD$ гүдгэр дөрвөн өнцөгтийн диагоналиуд $O$ цэгт огтлолцоно. Хүснэгтийн зарим мөрийн нөхцөл дангаараа $ABCD$-г заавал параллелограмм болгоно. Тэр бүх мөрийн дугаарыг бичээрэй.{t('Нөхцөл')}",
             f"The diagonals of a convex quadrilateral $ABCD$ meet at $O$. Some rows of the table give a condition that by itself forces $ABCD$ to be a parallelogram. Write the numbers of all those rows.{t('Condition')}",
             f"${ans}$", [(f"${a}$", b, c) for a, b, c in w],
             [("$1$-р мөр: хоёр хос тал тэнцүү. $3$-р мөр: диагоналиуд харилцан хуваана. $2$, $4$-р мөрийн нөхцөлийг адил хажуут трапец ч хангана.", "Row $1$: two pairs of equal sides. Row $3$: the diagonals bisect each other. An isosceles trapezoid also fits rows $2$ and $4$."),
              ("$1$-р мөр: нэг хос тал параллель бөгөөд тэнцүү. $4$-р мөр: хоёр хос эсрэг орших өнцөг тэнцүү. $2$, $3$-р мөрийн нөхцөлийг цаасан шувуу ч хангана.", "Row $1$: one pair of sides is parallel and equal. Row $4$: two pairs of equal opposite angles. A kite also fits rows $2$ and $3$."),
              ("$4$-р мөр: тодорхойлолт. $2$-р мөр: $\\angle A + \\angle D = 180^\\circ$, $\\angle A = \\angle C$ тул $\\angle C + \\angle D = 180^\\circ$, $AD \\parallel BC$. $1$-р мөрөнд цаасан шувуу, $3$-р мөрөнд хоёр тэгш өнцөгтэй трапец эсрэг жишээ болно.", "Row $4$ is the definition. Row $2$: $\\angle A + \\angle D = 180^\\circ$ and $\\angle A = \\angle C$, so $\\angle C + \\angle D = 180^\\circ$ and $AD \\parallel BC$. A kite is a counterexample for row $1$, and a trapezoid with two right angles for row $3$.")][i],
             ("Мөр бүрт адил хажуут трапец эсвэл цаасан шувуу тохирох эсэхийг шалгаарай.", "For each row, test whether an isosceles trapezoid or a kite fits too."), chk)


@D_.kind("open", 2, [(0,), (1,), (2,)])
def _(i):
    g = pgram(6, 3.8, 68)
    g["O"] = mid(g["A"], g["C"])
    if i == 0:
        o = [seg("A", "B", arrows=1), seg("B", "C"), seg("D", "C", arrows=1), seg("D", "A")]
        st = ("$ABCD$ дөрвөн өнцөгтийн $AB \\parallel DC$. Хоёр тал нь тэнцүү гэсэн нэг нөхцөл нэмбэл $ABCD$ заавал параллелограмм болно. Тэр нөхцөлийг тэнцэтгэлээр бичээрэй.", "In quadrilateral $ABCD$, $AB \\parallel DC$. One more fact, that two of its sides are equal, forces $ABCD$ to be a parallelogram. Write that fact as an equation.")
        a, w, c = "$AB = DC$", [("$AD = BC$", "mixed-pair", ("Адил хажуут трапецад ч $AB \\parallel DC$, $AD = BC$ биелнэ.", "An isosceles trapezoid also has $AB \\parallel DC$ and $AD = BC$.")), ("$AB = AD$", "adjacent-sides", ("Зэргэлдээ хоёр тал нь тэнцүү трапец бий.", "There is a trapezoid with two equal neighbouring sides.")), ("$DC = BC$", "adjacent-sides", ("Зэргэлдээ хоёр тал нь тэнцүү трапец бий.", "There is a trapezoid with two equal neighbouring sides."))], TRAP
        y = ("Нэг хос тал параллель бөгөөд тэнцүү бол параллелограмм. Параллель хос нь $AB$ ба $DC$ тул $AB = DC$ хэрэгтэй.", "One pair of sides that is both parallel and equal is enough. The parallel pair is $AB$ and $DC$, so $AB = DC$ is needed.")
        h = ("Параллель ба тэнцүү байх нь нэг л хост хамаарах ёстой.", "Parallel and equal must be said about the same pair.")
        f = geo_fig(g, o, show=LET, height=160)
    elif i == 1:
        st = ("$ABCD$ дөрвөн өнцөгтийн диагоналиуд $O$ цэгт огтлолцоно, $AO = OC$. Диагоналиудын хоёр хэсэг тэнцүү гэсэн нэг нөхцөл нэмбэл $ABCD$ заавал параллелограмм болно. Тэр нөхцөлийг тэнцэтгэлээр бичээрэй.", "The diagonals of quadrilateral $ABCD$ meet at $O$, and $AO = OC$. One more fact, that two parts of the diagonals are equal, forces $ABCD$ to be a parallelogram. Write that fact as an equation.")
        a, w, c = "$BO = OD$", [("$AO = BO$", "wrong-halves", ("Энэ нь хоёр өөр диагоналийн хэсэг. $BD$ хагаслагдах эсэх тодорхойгүй хэвээр.", "These are parts of two different diagonals. It is still open whether $BD$ is halved.")), ("$OC = OD$", "wrong-halves", ("Энэ нь хоёр өөр диагоналийн хэсэг. $BD$ хагаслагдах эсэх тодорхойгүй хэвээр.", "These are parts of two different diagonals. It is still open whether $BD$ is halved.")), ("$AC = BD$", "equal-diagonals", ("Диагоналиуд тэнцүү байх нь $BD$ хагаслагдана гэсэн үг биш.", "Equal diagonals do not mean that $BD$ is halved."))], KITE
        y = ("Диагоналиуд харилцан хуваавал параллелограмм болно. $AC$ хагаслагдсан, одоо $BD$ хэрэгтэй: $BO = OD$.", "Diagonals that bisect each other force a parallelogram. $AC$ is already halved, so $BD$ is needed: $BO = OD$.")
        h = ("Нэг диагональ хагаслагдсан. Нөгөө нь яах ёстой вэ?", "One diagonal is halved. What must happen to the other?")
        f = geo_fig(g, loop(list(LET)) + [seg("A", "O", ticks=1), seg("O", "C", ticks=1), seg("B", "D")], show=LET + ("O",), height=160)
    else:
        st = ("$ABCD$ гүдгэр дөрвөн өнцөгтийн $\\angle A = \\angle C$. Хоёр өнцөг нь тэнцүү гэсэн нэг нөхцөл нэмбэл $ABCD$ заавал параллелограмм болно. Тэр нөхцөлийг тэнцэтгэлээр бичээрэй.", "In the convex quadrilateral $ABCD$, $\\angle A = \\angle C$. One more fact, that two of its angles are equal, forces $ABCD$ to be a parallelogram. Write that fact as an equation.")
        a, w, c = "$\\angle B = \\angle D$", [("$\\angle A = \\angle B$", "wrong-pair", ("$80^\\circ$, $80^\\circ$, $80^\\circ$, $120^\\circ$ өнцөгтэй дөрвөн өнцөгт энэ нөхцөлийг хангана, гэхдээ параллелограмм биш.", "A quadrilateral with angles $80^\\circ$, $80^\\circ$, $80^\\circ$, $120^\\circ$ fits this, but it is not a parallelogram.")), ("$\\angle C = \\angle D$", "wrong-pair", ("$80^\\circ$, $120^\\circ$, $80^\\circ$, $80^\\circ$ өнцөгтэй дөрвөн өнцөгт энэ нөхцөлийг хангана, гэхдээ параллелограмм биш.", "A quadrilateral with angles $80^\\circ$, $120^\\circ$, $80^\\circ$, $80^\\circ$ fits this, but it is not a parallelogram.")), ("$\\angle B = \\angle C$", "wrong-pair", ("Өрөөл өнцөг тэнцүү байх нь хангалтгүй. Эсрэг орших хоёр дахь хос хэрэгтэй.", "Equal neighbouring angles are not enough. The second pair of opposite angles is needed."))], ["Eq(80+80+80+120, 360)", "Ne(80, 120)"]
        y = ("Эсрэг орших өнцгийн хоёр хос хоёулаа тэнцүү бол параллелограмм. Нөгөө хос нь $\\angle B$ ба $\\angle D$.", "Two pairs of equal opposite angles force a parallelogram. The other pair is $\\angle B$ and $\\angle D$.")
        h = ("$A$ ба $C$ эсрэг орших өнцөг. Нөгөө хос нь юу вэ?", "$A$ and $C$ are opposite angles. What is the other pair?")
        f = geo_fig(g, loop(list(LET)) + [ang("A", "B", "D", arcs=1), ang("C", "B", "D", arcs=1)], show=LET, height=160)
    return P(*st, a, w, y, h, c, fig=f)


@D_.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    g = pgram(6, 3.8, 62)
    g["O"] = mid(g["A"], g["C"])
    T = [("ТӨТ", "SAS"), ("ТТТ", "SSS"), ("ӨТӨ", "ASA")]
    st = [("$AO = OC$, $BO = OD$ гэж өгөгдсөн. Босоо өнцгүүд тэнцүүг ашиглан $AOB$ ба $COD$ гурвалжин тэнцүү гэж батлав.", "it is given that $AO = OC$ and $BO = OD$. Vertical angles are equal, and this proves that triangles $AOB$ and $COD$ are congruent."),
          ("$AB = DC$, $AD = BC$ гэж өгөгдсөн. $AC$ диагоналийг татаад $ABC$ ба $CDA$ гурвалжин тэнцүү гэж батлав.", "it is given that $AB = DC$ and $AD = BC$. The diagonal $AC$ is drawn, and triangles $ABC$ and $CDA$ are proved congruent."),
          ("$AB \\parallel DC$, $AD \\parallel BC$ гэж өгөгдсөн. $AC$ диагональ дээрх хоёр хос дотоод солбисон өнцгийг ашиглан $ABC$ ба $CDA$ гурвалжин тэнцүү гэж батлав.", "it is given that $AB \\parallel DC$ and $AD \\parallel BC$. The diagonal $AC$ makes two pairs of alternate interior angles, and with them triangles $ABC$ and $CDA$ are proved congruent.")][i]
    o = [loop(list(LET)) + [seg("A", "O", ticks=1), seg("O", "C", ticks=1), seg("B", "O", ticks=2), seg("O", "D", ticks=2)],
         [seg("A", "B", ticks=1), seg("D", "C", ticks=1), seg("B", "C", ticks=2), seg("A", "D", ticks=2), seg("A", "C")],
         [seg("A", "B", arrows=1), seg("D", "C", arrows=1), seg("B", "C", arrows=2), seg("A", "D", arrows=2), seg("A", "C")]][i]
    y = [("Хоёр хос тал тэнцүү, тэдгээрийн хоорондох босоо өнцгүүд тэнцүү: ТӨТ.", "Two pairs of sides are equal, and so are the vertical angles between them: SAS."),
         ("$AB = DC$, $BC = AD$, $AC$ нийтлэг тал: гурван хос тал тэнцүү, ТТТ.", "$AB = DC$, $BC = AD$ and $AC$ is common: three pairs of equal sides, SSS."),
         ("$\\angle BAC = \\angle DCA$, $\\angle BCA = \\angle DAC$, хоорондох $AC$ тал нийтлэг: ӨТӨ.", "$\\angle BAC = \\angle DCA$, $\\angle BCA = \\angle DAC$, and the side $AC$ between them is common: ASA.")][i]
    use = [("Энд хоёр хос тал ба хоорондох өнцөг мэдэгдэнэ.", "Here two pairs of sides and the angle between them are known."), ("Энд тал л мэдэгдэнэ, өнцөг өгөөгүй.", "Here only sides are known, no angles."), ("Энд хоёр хос өнцөг ба хоорондох тал мэдэгдэнэ.", "Here two pairs of angles and the side between them are known.")][i]
    return P(f"$ABCD$ дөрвөн өнцөгтөд {st[0]} Гурвалжин тэнцүү байх ямар шинжийг хэрэглэсэн бэ? ТТТ, ТӨТ, ӨТӨ гурвын нэгийг бичээрэй.", f"In quadrilateral $ABCD$ {st[1]} Name the congruence test that was used. Write SSS, SAS or ASA.",
             T[i], [(t, "wrong-test", use) for t in T if t != T[i]] + [(("ӨӨӨ", "AAA"), "wrong-test", ("Гурван өнцөг тэнцүү байх нь гурвалжнуудыг тэнцүү болгохгүй.", "Three equal angles do not make triangles congruent."))],
             y, ("Тэнцүү тал, тэнцүү өнцгүүдийг гурвалжин бүр дээр тэмдэглээрэй.", "Mark the equal sides and equal angles in each triangle."), None, fig=geo_fig(g, o, show=LET + (("O",) if i == 0 else ()), height=170))


@D_.kind("find-the-mistake", 3, [(0,), (1,), (2,)])
def _(i):
    rows, ans, given, y, w, chk = [
        ([("$\\angle BAC = \\angle DCA$, дотоод солбисон өнцөг", "$\\angle BAC = \\angle DCA$, alternate interior angles"), ("$AC$ нийтлэг тал", "$AC$ is a common side"), ("$AD = BC$, өгсөн", "$AD = BC$, given"), ("$ABC$ ба $CDA$ гурвалжин тэнцүү, ТӨТ", "triangles $ABC$ and $CDA$ are congruent, SAS"), ("$AB = DC$, $ABCD$ параллелограмм", "$AB = DC$, $ABCD$ is a parallelogram")], 4,
         ("$ABCD$ дөрвөн өнцөгтөд $AB \\parallel DC$, $AD = BC$.", "In quadrilateral $ABCD$, $AB \\parallel DC$ and $AD = BC$."),
         ("ТӨТ шинжид өнцөг нь тэнцүү хоёр талын хооронд байна. $ABC$ гурвалжинд $AC$ ба $BC$ талын хоорондох өнцөг $\\angle ACB$, харин мэдэгдэж байгаа нь $\\angle BAC$. Адил хажуут трапец эсрэг жишээ болно.", "SAS needs the angle between the two equal sides. In triangle $ABC$ the angle between $AC$ and $BC$ is $\\angle ACB$, but the known angle is $\\angle BAC$. An isosceles trapezoid is a counterexample."),
         [("$1$", "true-step", ("$AB \\parallel DC$ тул энэ алхам зөв.", "This step is right, because $AB \\parallel DC$.")), ("$3$", "true-step", ("Үүнийг өгсөн.", "This is given.")), ("$5$", "not-first", ("Дүгнэлт буруу ч алдаа түүнээс өмнө гарсан.", "The conclusion is wrong, but the mistake was made earlier."))], TRAP),
        ([("$AO = OC$, $AC \\perp BD$, өгсөн", "$AO = OC$, $AC \\perp BD$, given"), ("$AOB$ ба $COB$ гурвалжин тэнцүү, ТӨТ", "triangles $AOB$ and $COB$ are congruent, SAS"), ("$AB = BC$, үүнтэй адилаар $AD = DC$", "$AB = BC$, and in the same way $AD = DC$"), ("$AO = OC$ тул $BO = OD$", "$AO = OC$, so $BO = OD$"), ("$ABCD$ параллелограмм", "$ABCD$ is a parallelogram")], 4,
         ("$ABCD$ дөрвөн өнцөгтийн диагоналиуд $O$ цэгт перпендикуляр огтлолцоно, $AO = OC$.", "The diagonals of quadrilateral $ABCD$ are perpendicular and meet at $O$, and $AO = OC$."),
         ("$AC$ хагаслагдсанаас $BD$ хагаслагдана гэж гарахгүй. Цаасан шувуу эсрэг жишээ болно.", "From $AC$ being halved it does not follow that $BD$ is halved. A kite is a counterexample."),
         [("$2$", "true-step", ("$AO = OC$, $OB$ нийтлэг, хоорондох өнцөг тэгш тул зөв.", "$AO = OC$, $OB$ is common and the angles between are right angles, so this is true.")), ("$3$", "true-step", ("Тэнцүү гурвалжны харгалзах талууд тул зөв.", "These are matching sides of congruent triangles, so this is true.")), ("$5$", "not-first", ("Дүгнэлт буруу ч алдаа түүнээс өмнө гарсан.", "The conclusion is wrong, but the mistake was made earlier."))], KITE),
        ([("$AB \\parallel DC$ тул $\\angle A + \\angle D = 180^\\circ$", "$AB \\parallel DC$, so $\\angle A + \\angle D = 180^\\circ$"), ("$AD \\parallel BC$ тул $\\angle A = \\angle B$", "$AD \\parallel BC$, so $\\angle A = \\angle B$"), ("$\\angle B = \\angle D$, эсрэг орших өнцөг", "$\\angle B = \\angle D$, opposite angles"), ("$\\angle A = \\angle D = 90^\\circ$", "$\\angle A = \\angle D = 90^\\circ$"), ("$ABCD$ тэгш өнцөгт", "$ABCD$ is a rectangle")], 2,
         ("$ABCD$ дурын параллелограмм.", "$ABCD$ is any parallelogram."),
         ("$AD \\parallel BC$ бол $\\angle A$ ба $\\angle B$ нэг талын дотоод өнцөг: тэнцүү биш, нийлээд $180^\\circ$ болно.", "With $AD \\parallel BC$, $\\angle A$ and $\\angle B$ are same-side interior angles: they are not equal, they add up to $180^\\circ$."),
         [("$1$", "true-step", ("Нэг талын дотоод өнцгүүд нийлээд $180^\\circ$ болох тул зөв.", "Same-side interior angles add up to $180^\\circ$, so this is true.")), ("$3$", "true-step", ("Параллелограммын эсрэг орших өнцгүүд тэнцүү тул зөв.", "Opposite angles of a parallelogram are equal, so this is true.")), ("$4$", "not-first", ("Энэ нь өмнөх буруу алхмаас гарсан. Эхний алдаа түүнээс өмнө байна.", "This follows from an earlier wrong step. The first mistake comes before it."))], ["Eq(70+110, 180)", "Ne(70, 180-70)"])][i]
    t = lambda k: table(["№", ("Алхам", "Step")[k]], [[f"${j+1}$", r[k]] for j, r in enumerate(rows)])
    return P(f"{given[0]} Сурагч дараах баталгааг бичжээ. Анхны буруу алхмын дугаарыг бичээрэй.{t(0)}", f"{given[1]} A student wrote the proof below. Write the number of the first wrong step.{t(1)}",
             n(ans), w, y, ("Алхам бүр өмнөх мөрүүдээс үнэхээр гарч байна уу гэж асуугаарай.", "Ask at each step whether it really follows from the lines before it."), chk)


@D_.kind("figure", 2, [(((0, 2, 3), (0, 4, -7)), ((0, 1, 6), (0, 3, -4)), 5), (((0, 3, -2), (0, 1, 6)), ((0, 2, 1), (0, 5, -12)), None), (((1, 0, 0), (0, 5, -6)), ((0, 1, 4), (0, 3, -2)), 3)])
def _(p, q, r):
    T = lambda e: "x^2" if e[0] else lin(e[1], e[2])
    V = lambda e, x: e[0] * x * x + e[1] * x + e[2]
    L = lambda e: "x²" if e[0] else lin(e[1], e[2]).replace("-", "−")
    x1 = {5: 5, None: 4, 3: 3}[r]
    ok(V(p[0], x1), V(p[1], x1))
    AB, AD, BC = V(p[0], x1), V(q[0], x1), V(q[1], x1)
    g = pgram(6, 3.6, 66)
    f = geo_fig(g, [seg("A", "B", L(p[0])), seg("B", "C", L(q[1])), seg("C", "D", L(p[1])), seg("D", "A", L(q[0]))], show=LET, height=180)
    none = ("байхгүй", "none")
    X = lambda v: f"$x = {nm(v)}$"
    st = ("$ABCD$ дөрвөн өнцөгтийн талуудыг $x$-ээр илэрхийлжээ. Зураг масштабгүй. $x$-ийн ямар утганд $ABCD$ параллелограмм болох вэ? Ийм утга байхгүй бол «байхгүй» гэж бичээрэй.", "The sides of quadrilateral $ABCD$ are given in terms of $x$. The figure is not to scale. For what value of $x$ is $ABCD$ a parallelogram? If there is no such value, write “none”.")
    h = ("Хоёр хос эсрэг орших тал нэг ижил $x$-д тэнцүү болох ёстой.", "Both pairs of opposite sides must be equal for the same $x$.")
    e1, e2 = f"{T(p[0])} = {T(p[1])}", f"{T(q[0])} = {T(q[1])}"
    if r is None:
        x2 = Q(q[1][2] - q[0][2], q[0][1] - q[1][1])
        return P(*st, none, [(X(4), "one-pair-only", (f"$x = 4$ үед $AB = DC = {AB}$, гэхдээ $AD = {AD}$, $BC = {BC}$.", f"At $x = 4$, $AB = DC = {AB}$, but $AD = {AD}$ and $BC = {BC}$.")), (f"$x = \\frac{{{x2.p}}}{{{x2.q}}}$", "one-pair-only", ("Энэ утганд зөвхөн $AD$ ба $BC$ тэнцүү болно.", "At this value only $AD$ and $BC$ are equal.")), (X(3), "adjacent-sides", ("Энэ нь зэргэлдээ $AB$, $AD$ талыг тэнцүүлсэн утга. Эсрэг орших талуудыг тэнцүүлнэ.", "This makes the neighbouring sides $AB$ and $AD$ equal. It is opposite sides that must be equal."))],
                 (f"${e1}$ тэгшитгэлээс $x = 4$. Энэ үед $AD = {AD}$, $BC = {BC}$, тэнцүү биш. Хоёр хос зэрэг тэнцэхгүй тул ийм $x$ байхгүй.", f"${e1}$ gives $x = 4$. Then $AD = {AD}$ and $BC = {BC}$, which are not equal. The two pairs are never equal together, so there is no such $x$."), h, [f"Eq({V(p[0], 4)}, {V(p[1], 4)})", f"Ne({AD}, {BC})"], fig=f)
    if r == 3:
        w = [(X(2), "one-pair-only", ("$x = 2$ үед $AB = DC = 4$, гэхдээ $AD = 6$, $BC = 4$.", "At $x = 2$, $AB = DC = 4$, but $AD = 6$ and $BC = 4$.")), ("$x = 2,\\ x = 3$", "one-pair-only", ("Хоёр шийдийг нөгөө хос тал дээр шалгаарай. Нэг нь тохирохгүй.", "Test both solutions on the other pair of sides. One of them does not work.")), (none, "none-found")]
        y = (f"${e1}$ буюу $x^2 - 5x + 6 = 0$ тул $x = 2$ эсвэл $x = 3$. ${e2}$ тэгшитгэлээс $x = 3$. Хоёуланд нь тохирох нь $x = 3$.", f"${e1}$ is $x^2 - 5x + 6 = 0$, so $x = 2$ or $x = 3$. ${e2}$ gives $x = 3$. The value that fits both is $x = 3$.")
    else:
        w = [(X(3), "adjacent-sides", ("Энэ нь зэргэлдээ $AB$, $AD$ талыг тэнцүүлсэн утга. Эсрэг орших талуудыг тэнцүүлнэ.", "This makes the neighbouring sides $AB$ and $AD$ equal. It is opposite sides that must be equal.")), (X(AB), "side-not-x", ("Энэ нь $AB$ талын урт. Бодлого $x$-ийг асуусан.", "That is the length of $AB$. The problem asks for $x$.")), (none, "none-found")]
        y = (f"${e1}$ тэгшитгэлээс $x = {r}$. ${e2}$ тэгшитгэлээс бас $x = {r}$. Талууд нь ${AB}$, ${AD}$, ${AB}$, ${BC}$.", f"${e1}$ gives $x = {r}$, and ${e2}$ gives $x = {r}$ too. The sides are ${AB}$, ${AD}$, ${AB}$ and ${BC}$.")
    return P(*st, X(r), w, y, h, [f"Eq({V(p[0], r)}, {V(p[1], r)})", f"Eq({AD}, {BC})"], fig=f)


@D_.kind("multi-step", 3, [(70, 35, 0), (64, 50, 0), (72, 110, 1)])
def _(dd, v, rev):
    aec = v if rev else dd + v
    daf = v - dd if rev else v
    afd = 180 - aec
    AB, AD = 7.0, 3.6
    g = pgram(AB, AD, 180 - dd)
    A_, D = g["A"], g["D"]
    df = AD * math.sin(math.radians(daf)) / math.sin(math.radians(afd))
    assert 0.6 < df < AB - 0.6
    g["F"] = (D[0] + df, D[1])
    g["E"] = (AB - df, 0.0)
    ok(an(A_, D, g["F"]), daf), ok(an(g["E"], A_, g["C"]), aec)
    f = geo_fig(g, loop(list(LET)) + [seg("A", "F", color="accent"), seg("E", "C", color="accent"), ang("D", "A", "C", dg(dd))] + ([ang("E", "A", "C", dg(v)), ang("A", "D", "F", "x°")] if rev else [ang("A", "D", "F", dg(v)), ang("E", "A", "C", "x°")]), show=LET + ("E", "F"), height=180)
    base = ("$ABCD$ параллелограммын $AB$, $DC$ тал дээр $AE = CF$ байхаар $E$, $F$ цэг авчээ.", "Points $E$ and $F$ are taken on the sides $AB$ and $DC$ of parallelogram $ABCD$ so that $AE = CF$.")
    pg = ("$AE \\parallel FC$, $AE = FC$ тул $AECF$ параллелограмм.", "$AE \\parallel FC$ and $AE = FC$, so $AECF$ is a parallelogram.")
    if rev:
        return P(f"{base[0]} $\\angle D = {dd}^\\circ$, $\\angle AEC = {v}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"{base[1]} $\\angle D = {dd}^\\circ$ and $\\angle AEC = {v}^\\circ$. Find $x$, marked in the figure.",
                 n(daf), [(n(afd), "not-asked", ("Энэ нь $\\angle AFD$.", "That is $\\angle AFD$.")), (n(180 - dd), "whole-angle", ("Энэ нь $\\angle DAB$ бүхэлдээ.", "That is the whole of $\\angle DAB$.")), (n(dd), "wrong-equal", ("$x$ нь $\\angle D$-тэй тэнцүү биш. $AF = FD$ гэж өгөөгүй.", "The angle $x$ does not equal $\\angle D$. It is not given that $AF = FD$."))],
                 (f"{pg[0]} $\\angle AFC = {v}^\\circ$, $\\angle AFD = 180 - {v} = {afd}$ градус. $x = 180 - {dd} - {afd} = {daf}$.", f"{pg[1]} $\\angle AFC = {v}^\\circ$ and $\\angle AFD = 180 - {v} = {afd}$ degrees. $x = 180 - {dd} - {afd} = {daf}$."),
                 ("$AECF$ ямар дөрвөн өнцөгт вэ?", "What kind of quadrilateral is $AECF$?"), [f"Eq({dd}+{daf}+(180-{v}), 180)"], fig=f)
    return P(f"{base[0]} $\\angle D = {dd}^\\circ$, $\\angle DAF = {v}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"{base[1]} $\\angle D = {dd}^\\circ$ and $\\angle DAF = {v}^\\circ$. Find $x$, marked in the figure.",
             n(aec), [(n(afd), "not-asked", ("$\\angle AFD$, $\\angle FAE$ хоёр тус бүрдээ ийм хэмжээтэй. $x$ түүнтэй нийлээд $180^\\circ$ болно.", "That is the size of $\\angle AFD$ and also of $\\angle FAE$. The angle $x$ makes $180^\\circ$ with it.")), (n(180 - dd), "wrong-equal", ("Энэ нь $\\angle DAB$. $E$ өнцөг түүнтэй тэнцүү биш.", "That is $\\angle DAB$. The angle at $E$ is not equal to it.")), (n(180 - v), "ignored-angle", (f"$\\angle D = {dd}^\\circ$ гэснийг ашиглаагүй байна.", f"The fact $\\angle D = {dd}^\\circ$ was not used."))],
             (f"{pg[0]} $\\angle AFD = 180 - {dd} - {v} = {afd}$ градус, $\\angle AFC = 180 - {afd} = {aec}$ градус. Эсрэг орших өнцгүүд тэнцүү тул $x = {aec}$.", f"{pg[1]} $\\angle AFD = 180 - {dd} - {v} = {afd}$ degrees and $\\angle AFC = 180 - {afd} = {aec}$ degrees. Opposite angles are equal, so $x = {aec}$."),
             ("$AECF$ ямар дөрвөн өнцөгт вэ?", "What kind of quadrilateral is $AECF$?"), [f"Eq({dd}+{v}+(180-{aec}), 180)"], fig=f)


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Тэгш өнцөгт, ромб, квадрат", "Rectangles, rhombi and squares"),
          ("Диагоналиуд ямар гурвалжин үүсгэж байгааг хараарай.", "Look at the triangles that the diagonals make."),
          ("Тэгш өнцөгт ба ромбын диагоналийн чанараар тал, өнцгийг олох.", "Find sides and angles from the properties of the diagonals of a rectangle and a rhombus."),
          ("Тэгш өнцөгтийн диагоналиуд тэнцүү. Ромбын диагоналиуд перпендикуляр бөгөөд өнцгийг хагаслана.", "The diagonals of a rectangle are equal. The diagonals of a rhombus are perpendicular and halve its angles."))


@E_.kind("figure", 1, [(0, 124), (1, 50), (2, 33)])
def _(m, v):
    oab = [Q(180 - v, 2), Q(v, 2), Q(v)][m]  # angle between AC and AB
    w_ = 6.0
    g = {"A": (0, 0), "B": (w_, 0), "C": (w_, w_ * math.tan(math.radians(float(oab)))), "D": (0, w_ * math.tan(math.radians(float(oab))))}
    g["O"] = mid(g["A"], g["C"])
    aob, aod, oad = 180 - 2 * oab, 2 * oab, 90 - oab
    ok(an(g["O"], g["A"], g["B"]), aob)
    given = [("O", "A", "B"), ("O", "A", "D"), ("A", "B", "O")][m]
    ask = [("A", "O", "D"), ("A", "B", "O"), ("O", "A", "D")][m]
    f = geo_fig(g, loop(list(LET)) + [seg("A", "C"), seg("B", "D"), ang(*given, dg(v)), ang(*ask, "x°")], show=LET + ("O",), height=170)
    gt = ["\\angle AOB", "\\angle AOD", "\\angle CAB"][m]
    x = [oad, oab, aod][m]
    names = {oab: "\\angle CAB", oad: "\\angle CAD", aob: "\\angle AOB", aod: "\\angle AOD"}
    wr = [[oab, aod, Q(v)], [oad, Q(v), aob], [aob, Q(v), oad]][m]
    y = [(f"$OA = OB$ тул $\\angle OAB = (180 - {v}) \\div 2 = {nm(oab)}$ градус. $x = 90 - {nm(oab)} = {nm(x)}$.", f"$OA = OB$, so $\\angle OAB = (180 - {v}) \\div 2 = {nm(oab)}$ degrees. $x = 90 - {nm(oab)} = {nm(x)}$."),
         (f"$\\angle AOB = 180 - {v} = {nm(aob)}$ градус, $OA = OB$. $x = (180 - {nm(aob)}) \\div 2 = {nm(x)}$.", f"$\\angle AOB = 180 - {v} = {nm(aob)}$ degrees and $OA = OB$. $x = (180 - {nm(aob)}) \\div 2 = {nm(x)}$."),
         (f"$OA = OB$ тул $\\angle OBA = {v}^\\circ$. $x$ нь $AOB$ гурвалжны гадаад өнцөг: $x = {v} + {v} = {nm(x)}$.", f"$OA = OB$, so $\\angle OBA = {v}^\\circ$. The angle $x$ is an exterior angle of triangle $AOB$: $x = {v} + {v} = {nm(x)}$.")][m]
    return P(f"$ABCD$ тэгш өнцөгтийн диагоналиуд $O$ цэгт огтлолцоно. ${gt} = {v}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"The diagonals of rectangle $ABCD$ meet at $O$. ${gt} = {v}^\\circ$. Find $x$, marked in the figure.",
             n(x), [(n(u), "not-asked", (f"Энэ нь ${names[u]}$.", f"That is ${names[u]}$.")) for u in wr], y,
             ("Тэгш өнцөгтийн диагоналийн хагасууд бүгд тэнцүү. $AOB$ ямар гурвалжин вэ?", "All the halves of the diagonals of a rectangle are equal. What kind of triangle is $AOB$?"), [f"Eq({nm(oab)}+{nm(oad)}, 90)", f"Eq({nm(aob)}+2*{nm(oab)}, 180)"], fig=f)


@E_.kind("multi-step", 2, [(0, 7), (1, 9), (2, 13)])
def _(m, s):
    g = pgram(5, 5, 60)
    f = geo_fig(g, loop(list(LET)) + [seg("B", "D"), ang("A", "B", "D", "60°") if m != 1 else ang("B", "A", "C", "120°")] + ([] if m != 2 else []), show=LET, height=180)
    key = ("$AB = AD$, $\\angle A = 60^\\circ$ тул $ABD$ адил талт гурвалжин, $BD = AB$.", "$AB = AD$ and $\\angle A = 60^\\circ$, so triangle $ABD$ is equilateral and $BD = AB$.")
    if m == 0:
        return P(f"$ABCD$ ромбын $\\angle A = 60^\\circ$, $BD$ диагональ ${s}$ см. Ромбын периметр хэдэн см вэ?", f"In rhombus $ABCD$, $\\angle A = 60^\\circ$ and the diagonal $BD$ is ${s}$ cm long. Find the perimeter of the rhombus, in centimeters.",
                 (f"${4*s}$ см", f"${4*s}$ cm"), [((f"${3*s}$ см", f"${3*s}$ cm"), "wrong-perimeter", ("Энэ нь $ABD$ гурвалжны периметр.", "That is the perimeter of triangle $ABD$.")), ((f"${2*s}$ см", f"${2*s}$ cm"), "half-perimeter", ("Ромб дөрвөн тэнцүү талтай. Энд хоёрыг нь л авчээ.", "A rhombus has four equal sides. Only two were counted.")), ((f"${s}$ см", f"${s}$ cm"), "not-asked", ("Энэ нь нэг талын урт.", "That is the length of one side."))],
                 (f"{key[0]} Периметр $4 \\cdot {s} = {4*s}$ см.", f"{key[1]} The perimeter is $4 \\cdot {s} = {4*s}$ cm."), ("$ABD$ гурвалжны өнцгүүдийг олоорой.", "Find the angles of triangle $ABD$."), ["Eq((180-60)/2, 60)", f"Eq(4*{s}, {4*s})"], fig=f)
    if m == 1:
        return P(f"$ABCD$ ромбын $\\angle ABC = 120^\\circ$, периметр ${4*s}$ см. $BD$ диагональ хэдэн см вэ?", f"In rhombus $ABCD$, $\\angle ABC = 120^\\circ$ and the perimeter is ${4*s}$ cm. Find the diagonal $BD$, in centimeters.",
                 (f"${s}$ см", f"${s}$ cm"), [((f"${nm(Q(4*s, 3))}$ см", f"${nm(Q(4*s, 3))}$ cm"), "wrong-perimeter", ("Периметрийг $3$-т хуваажээ. Ромб дөрвөн тэнцүү талтай.", "The perimeter was divided by $3$. A rhombus has four equal sides.")), ((f"${2*s}$ см", f"${2*s}$ cm"), "half-perimeter", ("Энэ нь хоёр талын нийлбэр.", "That is two sides together.")), ((f"${nm(Q(s, 2))}$ см", f"${nm(Q(s, 2))}$ cm"), "half-diagonal", ("Энэ нь диагоналийн хагас.", "That is half of the diagonal."))],
                 (f"$\\angle A = 180 - 120 = 60$ градус. {key[0]} $BD = {4*s} \\div 4 = {s}$ см.", f"$\\angle A = 180 - 120 = 60$ degrees. {key[1]} $BD = {4*s} \\div 4 = {s}$ cm."), ("$\\angle A$-г олоод $ABD$ гурвалжныг хараарай.", "Find $\\angle A$ and look at triangle $ABD$."), ["Eq(180-120, 60)", f"Eq(Rational({4*s},4), {s})"], fig=f)
    return P("$ABCD$ ромбын $\\angle A = 60^\\circ$, $AB = 2x - 3$, $BD = x + 5$. Ромбын периметрийг олоорой.", "In rhombus $ABCD$, $\\angle A = 60^\\circ$, $AB = 2x - 3$ and $BD = x + 5$. Find the perimeter of the rhombus.",
             n(52), [(n(13), "not-asked", ("Энэ нь нэг талын урт.", "That is the length of one side.")), (n(39), "wrong-perimeter", ("Энэ нь $ABD$ гурвалжны периметр.", "That is the perimeter of triangle $ABD$.")), (n(8), "not-asked", ("Энэ нь $x$-ийн утга.", "That is the value of $x$."))],
             (f"{key[0]} $2x - 3 = x + 5$, $x = 8$, $AB = 13$. Периметр $4 \\cdot 13 = 52$.", f"{key[1]} $2x - 3 = x + 5$, so $x = 8$ and $AB = 13$. The perimeter is $4 \\cdot 13 = 52$."), ("$ABD$ гурвалжны өнцгүүдийг олоорой.", "Find the angles of triangle $ABD$."), ["Eq(2*8-3, 8+5)", "Eq(4*(2*8-3), 52)"], fig=f)


@E_.kind("figure", 2, [((2, 5), (3, 10), "A"), ((1, 12), (2, -6), "B"), ((1, 0), (1, 24), "A")])
def _(p, q, ask):
    x = Q(90 - p[1] - q[1], p[0] + q[0])
    a, b = p[0] * x + p[1], q[0] * x + q[1]
    h, w_ = 5 * math.sin(math.radians(float(a))), 5 * math.cos(math.radians(float(a)))
    g = {"A": (-w_, 0), "B": (0, -h), "C": (w_, 0), "D": (0, h), "O": (0, 0)}
    ok(an(g["A"], g["B"], g["O"]), a), ok(an(g["B"], g["A"], g["O"]), b)
    L = lambda e: f"({lin(*e).replace('-', '−')})°" if e[1] else "x°"
    f = geo_fig(g, loop(list(LET)) + [seg("A", "C"), seg("B", "D"), ang("A", "B", "O", L(p)), ang("B", "A", "O", L(q))], show=LET + ("O",), height=290)
    r, o, half, nr, no = (2 * a, 2 * b, a, "\\angle BAD", "\\angle ABC") if ask == "A" else (2 * b, 2 * a, b, "\\angle ABC", "\\angle BAD")
    P1, P2 = (f"({lin(*p)})" if p[1] else "x"), f"({lin(*q)})"
    return P(f"$ABCD$ ромбын диагоналиуд $O$ цэгт огтлолцоно. Зурагт тэмдэглэсэн өнцгүүдийг ашиглан ${nr}$ хэдэн градус болохыг олоорой.", f"The diagonals of rhombus $ABCD$ meet at $O$. Use the angles marked in the figure to find ${nr}$, in degrees.",
             d(r), [(d(half), "not-doubled", ("Диагональ ромбын өнцгийг хагасалдаг. Энэ нь хагас нь.", "A diagonal halves the angle of a rhombus. That is only half of it.")), (d(o), "other-one", (f"Энэ нь ${no}$.", f"That is ${no}$.")), (d(x), "not-asked", ("Энэ нь $x$-ийн утга.", "That is the value of $x$.")), (d(90 - half), "not-asked", ("Энэ нь $\\angle ABO$, нөгөө өнцгийн хагас.", "That is $\\angle ABO$, half of the other angle."))],
             (f"Диагоналиуд перпендикуляр тул ${P1} + {P2} = 90$, $x = {nm(x)}$. ${nr} = 2 \\cdot {nm(half)} = {nm(r)}$ градус.", f"The diagonals are perpendicular, so ${P1} + {P2} = 90$ and $x = {nm(x)}$. ${nr} = 2 \\cdot {nm(half)} = {nm(r)}$ degrees."),
             ("$\\angle AOB$ хэдэн градус вэ?", "How many degrees is $\\angle AOB$?"), [f"Eq(({p[0]}*{nm(x)}+{p[1]})+({q[0]}*{nm(x)}+({q[1]})), 90)", f"Eq(2*{nm(half)}, {nm(r)})"], fig=f)


@E_.kind("multi-step", 2, [(0, (2, 1), (6, -4)), (0, (1, 4), (3, -1)), (1, 28, None)])
def _(m, p, q):
    al = 28 if m else 35
    g = {"C": (0, 0), "A": (6 * math.cos(math.radians(al)), 0), "B": (0, 6 * math.sin(math.radians(al)))}
    g["D"] = (g["A"][0], g["B"][1])
    g["M"] = mid(g["A"], g["B"])
    ok(dist(g["C"], g["M"]), 3), ok(an(g["A"], g["C"], g["B"]), al)
    f = geo_fig(g, [seg("C", "A"), seg("A", "B"), seg("B", "C"), seg("C", "M", color="accent"), seg("A", "D", dashed=True), seg("D", "B", dashed=True), ang("C", "A", "B", right=True)] + ([ang("A", "C", "B", "28°"), ang("M", "C", "B", "x°")] if m else []), show=("A", "B", "C", "D", "M"), height=180)
    base = ("$ABC$ гурвалжны $C$ өнцөг тэгш, $M$ нь $AB$ талын дундаж цэг. Гурвалжныг $ACBD$ тэгш өнцөгт болгон гүйцээжээ.", "Triangle $ABC$ has a right angle at $C$, and $M$ is the midpoint of $AB$. The triangle is completed to the rectangle $ACBD$.")
    if m:
        return P(f"{base[0]} $\\angle A = {al}^\\circ$ бол зурагт тэмдэглэсэн $x$ хэд вэ?", f"{base[1]} $\\angle A = {al}^\\circ$. Find $x$, marked in the figure.",
                 n(2 * al), [(n(90 - al), "not-asked", ("$\\angle B$, $\\angle MCB$ хоёр тус бүрдээ ийм хэмжээтэй.", "That is the size of $\\angle B$ and also of $\\angle MCB$.")), (n(180 - 2 * al), "not-asked", ("Энэ нь $\\angle AMC$. $x$ түүнтэй нийлээд $180^\\circ$ болно.", "That is $\\angle AMC$. The angle $x$ makes $180^\\circ$ with it.")), (n(al), "alpha")],
                 (f"Тэгш өнцөгтийн диагоналийн хагасууд тэнцүү: $CM = AM$, $\\angle ACM = {al}^\\circ$. $x$ нь $AMC$ гурвалжны гадаад өнцөг: $x = {al} + {al} = {2*al}$.", f"The halves of the diagonals of a rectangle are equal: $CM = AM$ and $\\angle ACM = {al}^\\circ$. The angle $x$ is an exterior angle of triangle $AMC$: $x = {al} + {al} = {2*al}$."),
                 ("$CM$ нь тэгш өнцөгтийн нөгөө диагоналийн хагас.", "$CM$ is half of the other diagonal of the rectangle."), [f"Eq(180-(180-2*{al}), {2*al})"], fig=f)
    x = Q(q[1] - 2 * p[1], 2 * p[0] - q[0])
    cm = p[0] * x + p[1]
    return P(f"{base[0]} $CM = {lin(*p)}$, $AB = {lin(*q)}$. $AB$-ийн уртыг олоорой.", f"{base[1]} $CM = {lin(*p)}$ and $AB = {lin(*q)}$. Find the length of $AB$.",
             n(2 * cm), [(n(cm), "half-diagonal", ("Энэ нь $CM$. $AB$ хоёр дахин урт.", "That is $CM$. $AB$ is twice as long.")), (n(x), "not-asked", ("Энэ нь $x$-ийн утга.", "That is the value of $x$.")), (n(4 * cm), "doubled-twice", ("Хоёр дахин авах үйлдлийг давтжээ. $AB = 2 \\cdot CM$.", "The doubling was done twice. $AB = 2 \\cdot CM$."))],
             (f"Тэгш өнцөгтийн диагоналиуд тэнцүү тул $CM$ нь $AB$-ийн хагас. $2({lin(*p)}) = {lin(*q)}$, $x = {nm(x)}$, $AB = {nm(2*cm)}$.", f"The diagonals of a rectangle are equal, so $CM$ is half of $AB$. $2({lin(*p)}) = {lin(*q)}$, so $x = {nm(x)}$ and $AB = {nm(2*cm)}$."),
             ("$CM$ нь тэгш өнцөгтийн нөгөө диагоналийн хагас.", "$CM$ is half of the other diagonal of the rectangle."), [f"Eq(2*({p[0]}*{x}+{p[1]}), {q[0]}*{x}+({q[1]}))", f"Eq({q[0]}*{x}+({q[1]}), {2*cm})"], fig=f)


@E_.kind("modelling", 2, [(35, 0), (28, 0), (130, 1)])
def _(v, rev):
    t = Q(180 - v, 2) if rev else Q(v)   # the smaller angle of the cut triangle, at P
    big_ = 180 - 2 * t
    r = 4.2
    g = {"O": (0, 0), "P": (r * math.cos(math.radians(float(t))), 0), "Q": (0, r * math.sin(math.radians(float(t)))), "a": (6, 0), "b": (6, 4), "c": (0, 4)}
    ok(an(g["P"], g["O"], g["Q"]), t)
    f = geo_fig(g, [seg("O", "a"), seg("a", "b"), seg("b", "c"), seg("c", "O"), seg("P", "Q", dashed=True, color="accent"), ang("O", "P", "Q", right=True), ang("P", "O", "Q", "x°" if rev else dg(v))], show=("O", "P", "Q"), height=170)
    base = ("Цаасыг дундуур нь хоёр удаа перпендикуляраар нугалжээ. $O$ нь нугаларсан булан. $PQ$ шулуунаар хайчлаад $O$-той хэсгийг дэлгэв.", "A sheet of paper is folded in half twice, with perpendicular folds. $O$ is the folded corner. The paper is cut along $PQ$ and the piece with $O$ is unfolded.")
    if rev:
        return P(f"{base[0]} Дэлгэсэн дүрсийн том өнцөг ${v}^\\circ$ байхын тулд $\\angle OPQ$ буюу $x$ хэд байх вэ? Энд $x < 45$.", f"{base[1]} The larger angle of the unfolded shape must be ${v}^\\circ$. Find $x$, the size of $\\angle OPQ$ in degrees, if $x < 45$.",
                 n(t), [(n(90 - t), "other-one", ("Энэ нь $\\angle OQP$, том өнцгийн хагас.", "That is $\\angle OQP$, half of the larger angle.")), (n(2 * t), "not-halved", ("Энэ нь ромбын жижиг өнцөг. $x$ түүний хагас.", "That is the smaller angle of the rhombus. The angle $x$ is half of it.")), (n(v - 90), "subtracted-right-angle", ("Том өнцгөөс $90$-ийг хасахгүй, түүнийг хагаслана.", "Do not subtract $90$ from the larger angle. Halve it."))],
                 (f"Дэлгэсэн дүрс нь ромб, нугалаасууд нь диагоналиуд. $\\angle OQP = {v} \\div 2 = {nm(90-t)}$ градус, $x = 90 - {nm(90-t)} = {nm(t)}$.", f"The unfolded shape is a rhombus and the folds are its diagonals. $\\angle OQP = {v} \\div 2 = {nm(90-t)}$ degrees, so $x = 90 - {nm(90-t)} = {nm(t)}$."),
                 ("Дэлгэсэн дүрсийн дөрвөн тал бүгд $PQ$-тэй тэнцүү.", "All four sides of the unfolded shape are equal to $PQ$."), [f"Eq(2*(90-{nm(t)}), {v})"], fig=f)
    return P(f"{base[0]} $\\angle OPQ = {v}^\\circ$ бол дэлгэсэн дүрсийн хамгийн том өнцөг хэдэн градус вэ?", f"{base[1]} $\\angle OPQ = {v}^\\circ$. Find the largest angle of the unfolded shape, in degrees.",
             d(big_), [(d(2 * v), "other-one", ("Энэ нь ромбын жижиг өнцөг.", "That is the smaller angle of the rhombus.")), (d(90 - v), "not-doubled", ("Энэ нь $\\angle OQP$. Дэлгэхэд хоёр дахин ихэснэ.", "That is $\\angle OQP$. It doubles when the paper is unfolded.")), (d(180 - v), "not-doubled", (f"${v}^\\circ$ өнцөг дэлгэхэд хоёр дахин ихэсдэг.", f"The ${v}^\\circ$ angle doubles when the paper is unfolded."))],
             (f"Дэлгэсэн дүрс нь ромб, нугалаасууд нь диагоналиуд. $\\angle OQP = 90 - {v} = {90-v}$ градус, том өнцөг $2 \\cdot {90-v} = {nm(big_)}$ градус.", f"The unfolded shape is a rhombus and the folds are its diagonals. $\\angle OQP = 90 - {v} = {90-v}$ degrees, so the largest angle is $2 \\cdot {90-v} = {nm(big_)}$ degrees."),
             ("Дэлгэсэн дүрсийн дөрвөн тал бүгд $PQ$-тэй тэнцүү.", "All four sides of the unfolded shape are equal to $PQ$."), [f"Eq(2*{v}+{nm(big_)}, 180)"], fig=f)


@E_.kind("modelling", 3, [("ABCD", 90, 120, 152, 148), ("KLMN", 60, 80, 98, 102), ("PQRS", 120, 160, 203, 197)])
def _(L, a, b, p, q):
    assert abs(p * p + q * q - 2 * (a * a + b * b)) < 20  # such a frame exists
    ob, ac = ((L[1], L[3]), (L[0], L[2])) if p > q else ((L[0], L[2]), (L[1], L[3]))
    lo = L[0] + L[2] if p > q else L[1] + L[3]
    side = math.isqrt(a * a + b * b)
    pr = lambda t: f"${t[0]},\\ {t[1]}$"
    s1, s2, s3, s4 = L[0] + L[1], L[1] + L[2], L[2] + L[3], L[3] + L[0]
    return P(f"Мужаан ${L}$ дөрвөн өнцөгт хүрээ хийв: ${s1} = {s3} = {b}$ см, ${s2} = {s4} = {a}$ см. Диагоналийг нь хэмжихэд ${L[0]+L[2]} = {p}$ см, ${L[1]+L[3]} = {q}$ см гарчээ. Хүрээний мохоо өнцөгтэй хоёр оройг бичээрэй.", f"A carpenter makes a frame ${L}$ with ${s1} = {s3} = {b}$ cm and ${s2} = {s4} = {a}$ cm. The diagonals measure ${L[0]+L[2]} = {p}$ cm and ${L[1]+L[3]} = {q}$ cm. Write the two vertices where the angles of the frame are obtuse.",
             pr(ob), [(pr(ac), "opposite-longer", (f"Урт диагональ хурц өнцгийн оройнуудыг холбоно, мохоо өнцгийн эсрэг оршино.", "The longer diagonal joins the acute corners and lies opposite the obtuse ones.")), (pr((L[0], L[1])), "neighbours-equal", ("Параллелограммын өрөөл өнцгүүд зэрэг мохоо байж болохгүй, нийлээд $180^\\circ$ болно.", "Neighbouring angles of a parallelogram cannot both be obtuse. They add up to $180^\\circ$.")), (("бүх өнцөг нь тэгш", "all angles are right angles"), "equal-diagonals", ("Тэгш өнцөгтийн диагоналиуд тэнцүү байдаг. Энд тэнцүү биш.", "The diagonals of a rectangle are equal. Here they are not."))],
             (f"Эсрэг орших талууд тэнцүү тул хүрээ нь параллелограмм. Хоёр тал нь ${a}$, ${b}$ см гурвалжнуудад урт диагональ ${lo}$ том өнцгийн эсрэг оршино. Тэр өнцөг ${ob[0]}$ ба ${ob[1]}$ оройд байна.", f"Opposite sides are equal, so the frame is a parallelogram. In the triangles with sides ${a}$ and ${b}$ cm, the longer diagonal ${lo}$ lies opposite the larger angle. That angle is at ${ob[0]}$ and ${ob[1]}$."),
             ("Гурвалжны урт талын эсрэг ямар өнцөг оршдог вэ?", "In a triangle, which angle lies opposite the longer side?"), [f"{max(p, q)}**2 > {a}**2+{b}**2", f"{min(p, q)}**2 < {a}**2+{b}**2"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Трапец ба цаасан шувуу", "Trapezoids and kites"),
          ("Трапецыг нэмэлт шулуунаар параллелограмм ба гурвалжинд хувааж болно.", "One extra line can split a trapezoid into a parallelogram and a triangle."),
          ("Трапецын дундаж шугам, өнцөг, цаасан шувууны тэгш хэмийг ашиглан бодох.", "Solve problems with the midsegment and angles of a trapezoid and the symmetry of a kite."),
          ("Дундаж шугам нь суурьтай параллель бөгөөд сууриудын нийлбэрийн хагастай тэнцүү.", "The midsegment is parallel to the bases and is half of their sum."))


def trap(bc, ad, a, dd):
    """A trapezoid with base AD at the bottom, BC on top, angles a at A and dd at D."""
    h = (ad - bc) / (1 / math.tan(math.radians(a)) + 1 / math.tan(math.radians(dd)))
    B = (h / math.tan(math.radians(a)), h)
    g = {"A": (0.0, 0.0), "B": B, "C": (B[0] + bc, h), "D": (float(ad), 0.0)}
    ok(an(g["A"], g["B"], g["D"]), a), ok(an(g["D"], g["A"], g["C"]), dd)
    return g


@F_.kind("figure", 1, [((0, 1, 0), (0, 2, 3), (1, 5), 7), ((0, 1, 2), (0, 4, -1), (2, 3), 5), ((0, 1, 0), (1, 0, 0), (0, 10), 4)])
def _(b1, b2, m, x):
    V = lambda e: e[0] * x * x + e[1] * x + e[2]
    T = lambda e: "x^2" if e[0] else lin(e[1], e[2])
    s, l_, mm = V(b1), V(b2), m[0] * x + m[1]
    ok(Q(s + l_, 2), mm)
    k = 7 / l_
    g = trap(s * k, 7, 68, 57)
    g["M"], g["N"] = mid(g["A"], g["B"]), mid(g["C"], g["D"])
    L = lambda t: t.replace("-", "−").replace("^2", "²")
    f = geo_fig(g, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("B", "C", L(T(b1))), seg("C", "N", ticks=2), seg("N", "D", ticks=2), seg("A", "D", L(T(b2))), seg("M", "N", L(lin(*m)), color="accent")], show=LET + ("M", "N"), height=190)
    if x == 4:
        y = ("$\\frac{x + x^2}{2} = 10$, $x^2 + x - 20 = 0$, $(x - 4)(x + 5) = 0$. Урт эерэг тул $x = 4$, $AD = 4^2 = 16$.", "$\\frac{x + x^2}{2} = 10$, so $x^2 + x - 20 = 0$ and $(x - 4)(x + 5) = 0$. A length is positive, so $x = 4$ and $AD = 4^2 = 16$.")
    else:
        y = (f"$({T(b1)}) + ({T(b2)}) = 2({lin(*m)})$, $x = {x}$. $AD = {l_}$.".replace("(x) +", "x +"), f"$({T(b1)}) + ({T(b2)}) = 2({lin(*m)})$, so $x = {x}$ and $AD = {l_}$.".replace("(x) +", "x +"))
    return P("$ABCD$ трапецын суурь нь $BC$ ба $AD$, дундаж шугам нь $MN$. Зурагт өгсөн уртуудыг ашиглан $AD$ суурийг олоорой.", "Trapezoid $ABCD$ has bases $BC$ and $AD$ and midsegment $MN$. Use the lengths in the figure to find $AD$.",
             n(l_), [(n(x), "not-asked", ("Энэ нь $x$-ийн утга.", "That is the value of $x$.")), (n(mm), "not-asked", ("Энэ нь дундаж шугамын урт.", "That is the length of the midsegment.")), (n(s), "other-one", ("Энэ нь богино суурь $BC$.", "That is the shorter base $BC$.")), (n(l_ + s), "not-halved", ("Энэ нь сууриудын нийлбэр.", "That is the sum of the bases."))],
             y, ("Сууриудын нийлбэр дундаж шугамаас хоёр дахин их.", "The sum of the bases is twice the midsegment."), [f"Eq({s}+{l_}, 2*{mm})"], fig=f)


@F_.kind("modelling", 2, [(60, 40, 5, 0), (54, 36, 7, 0), (52, 45, 5, 1)])
def _(a, b, k, rev):
    top = 2 * b - a if rev else b
    st_ = Q(a - top, k - 1)
    L = [a - st_ * i for i in range(k)]
    H = 1.15 * a / 10
    pts, o = {}, []
    for i, l_ in enumerate(L):
        y, w_ = H * i / (k - 1) * 1.0, float(l_) / 20
        pts[f"l{i}"], pts[f"r{i}"] = (-w_, y), (w_, y)
    f = []
    for u in ("см", "cm"):
        o = [seg("l0", f"l{k-1}"), seg("r0", f"r{k-1}")] + [seg(f"l{i}", f"r{i}", (f"{L[i]} {u}" if i == 0 or (i == k - 1 and not rev) else f"{L[i]} {u}" if rev and i == k // 2 else f"x {u}" if rev and i == k - 1 else None)) for i in range(k)]
        f.append(geo_fig(pts, o, height=230))
    m = Q(a + top, 2)
    cm = lambda v: (f"${nm(v)}$ см", f"${nm(v)}$ cm")
    if rev:
        return P(f"Шатны ${k}$ гишгүүр параллель, хоорондын зай нь тэнцүү, хажуугийн хоёр мод нь шулуун. Хамгийн доод гишгүүр ${a}$ см, дундах нь ${b}$ см. Хамгийн дээд гишгүүр хэдэн см вэ?", f"The ${k}$ steps of a ladder are parallel and equally spaced, and its two side rails are straight. The bottom step is ${a}$ cm long and the middle one is ${b}$ cm. How long is the top step, in centimeters?",
                 cm(top), [(cm(Q(a + b, 2)), "averaged-wrong", ("Дундах гишгүүр өөрөө дундаж шугам. Дээд суурийг олох ёстой.", "The middle step is itself the midsegment. It is the top base that is asked for.")), (cm(2 * a - b), "wrong-direction", ("Шат дээшээ нарийсна. Урт нэмэгдэх биш, хасагдана.", "The ladder gets narrower towards the top, so the length goes down, not up.")), (cm(a - b), "not-asked", ("Энэ нь доод ба дунд гишгүүрийн ялгавар.", "That is the difference between the bottom and the middle step."))],
                 (f"Дунд гишгүүр нь трапецын дундаж шугам: ${a} + x = 2 \\cdot {b}$, $x = {top}$ см.", f"The middle step is the midsegment of a trapezoid: ${a} + x = 2 \\cdot {b}$, so $x = {top}$ cm."), ("Дунд гишгүүр нь ямар трапецын дундаж шугам вэ?", "The middle step is the midsegment of which trapezoid?"), [f"Eq(Rational({a}+{top},2), {b})"], fig=tuple(f))
    return P(f"Шатны ${k}$ гишгүүр параллель, хоорондын зай нь тэнцүү, хажуугийн хоёр мод нь шулуун. Хамгийн доод гишгүүр ${a}$ см, дээд нь ${b}$ см. Бүх гишгүүр нийлээд хэдэн см вэ?", f"The ${k}$ steps of a ladder are parallel and equally spaced, and its two side rails are straight. The bottom step is ${a}$ cm long and the top one is ${b}$ cm. How long are all the steps together, in centimeters?",
             cm(k * m), [(cm(a + b), "missed-steps", ("Зөвхөн доод, дээд хоёр гишгүүрийг нэмжээ.", "Only the bottom and the top step were added.")), (cm(m), "not-asked", ("Энэ нь дундах ганц гишгүүр.", "That is the middle step alone.")), (cm((k - 1) * m), "gaps-not-steps", (f"Завсрын тоогоор үржүүлжээ. Гишгүүр ${k}$ ширхэг.", f"That multiplies by the number of gaps. There are ${k}$ steps."))],
             (f"Дунд гишгүүр нь дундаж шугам: $\\frac{{{a} + {b}}}{{2}} = {nm(m)}$ см. Түүнээс тэнцүү зайтай хоёр гишгүүр бүр нийлээд $2 \\cdot {nm(m)}$ см болно. Нийт ${k} \\cdot {nm(m)} = {nm(k*m)}$ см.", f"The middle step is the midsegment: $\\frac{{{a} + {b}}}{{2}} = {nm(m)}$ cm. Any two steps at the same distance from it make $2 \\cdot {nm(m)}$ cm together. In all, ${k} \\cdot {nm(m)} = {nm(k*m)}$ cm."),
             ("Дунд гишгүүр нь дундаж шугам. Доод ба дээд гишгүүрийн нийлбэрийг түүнтэй харьцуулаарай.", "The middle step is the midsegment. Compare it with the sum of the bottom and top steps."), [f"Eq({'+'.join(str(v) for v in L)}, {k*m})"], fig=tuple(f))


@F_.kind("figure", 2, [(60, 60, 5, 9, "P"), (50, 65, 8, 14, "AB"), (70, 40, 6, 15, "CD")])
def _(a, dd, bc, ad, ask):
    g = trap(bc, ad, a, dd)
    e = ad - bc
    leg = dist(g["A"], g["B"]) if ask != "CD" else dist(g["C"], g["D"])
    ok(leg, e)
    f = geo_fig(g, [seg("A", "B"), seg("B", "C", str(bc)), seg("C", "D"), seg("A", "D", str(ad)), ang("A", "B", "D", dg(a)), ang("D", "A", "C", dg(dd))], show=LET, height=180)
    T = lambda leg_: bc + ad + 2 * leg_ if ask == "P" else leg_
    third = 180 - a - dd
    q = [("Периметрийг олоорой.", "Find its perimeter."), ("$AB$ хажуу талыг олоорой.", "Find the leg $AB$."), ("$CD$ хажуу талыг олоорой.", "Find the leg $CD$.")][["P", "AB", "CD"].index(ask)]
    split = (f"$C$-ээс $AB$-тэй параллель $CE$ татъя, $E$ нь $AD$ дээр. $ABCE$ параллелограмм: $AE = {bc}$, $ED = {ad} - {bc} = {e}$, $CE = AB$.", f"Draw $CE$ parallel to $AB$, with $E$ on $AD$. $ABCE$ is a parallelogram: $AE = {bc}$, $ED = {ad} - {bc} = {e}$ and $CE = AB$.")
    end = {"P": (f"$ECD$ гурвалжны өнцөг бүр $60^\\circ$ тул $AB = CD = {e}$. Периметр ${bc} + {ad} + 2 \\cdot {e} = {T(e)}$.", f"Every angle of triangle $ECD$ is $60^\\circ$, so $AB = CD = {e}$. The perimeter is ${bc} + {ad} + 2 \\cdot {e} = {T(e)}$."),
           "AB": (f"$ECD$ гурвалжны өнцгүүд ${a}^\\circ$, ${dd}^\\circ$, ${third}^\\circ$ тул $CE = ED$, $AB = {e}$.", f"The angles of triangle $ECD$ are ${a}^\\circ$, ${dd}^\\circ$ and ${third}^\\circ$, so $CE = ED$ and $AB = {e}$."),
           "CD": (f"$ECD$ гурвалжны өнцгүүд ${a}^\\circ$, ${dd}^\\circ$, ${third}^\\circ$ тул $CD = ED = {e}$.", f"The angles of triangle $ECD$ are ${a}^\\circ$, ${dd}^\\circ$ and ${third}^\\circ$, so $CD = ED = {e}$.")}[ask]
    return P(f"$ABCD$ трапецын суурь $BC = {bc}$, $AD = {ad}$, $\\angle A = {a}^\\circ$, $\\angle D = {dd}^\\circ$. {q[0]}", f"Trapezoid $ABCD$ has bases $BC = {bc}$ and $AD = {ad}$, with $\\angle A = {a}^\\circ$ and $\\angle D = {dd}^\\circ$. {q[1]}",
             n(T(e)), [(n(T(Q(bc + ad, 2))), "midsegment-for-leg", ("Хажуу талыг дундаж шугамтай тэнцүү гэж авчээ.", "The leg was taken to equal the midsegment.")), (n(T(Q(e, 2))), "half-difference", ("Хажуу талыг сууриудын ялгаврын хагас гэж авчээ. $C$-ээс $AB$-тэй параллель шулуун татаарай.", "The leg was taken as half of the difference of the bases. Draw a line through $C$ parallel to $AB$.")), (n(T(bc)), "wrong-equal", ("Хажуу талыг $BC$ суурьтай тэнцүү гэж авчээ. Үүнийг өгөөгүй.", "The leg was taken to equal the base $BC$. That is not given."))],
             (f"{split[0]} {end[0]}", f"{split[1]} {end[1]}"), ("$C$-ээс $AB$-тэй параллель шулуун татаарай.", "Draw a line through $C$ parallel to $AB$."), [f"Eq({third}, {a if ask != 'AB' else dd})", f"Eq({ad}-{bc}, {e})"], fig=f)


@F_.kind("figure", 2, [(35, 50, 0), (32, 46, 0), (115, 80, 1)])
def _(p, q, rev):
    a, c = (Q(q, 2), Q(360 - 2 * p - q, 2)) if rev else (Q(p), Q(q, 2))   # half angles at A and C
    b = 180 - a - c
    ta, tc = math.tan(math.radians(float(a))), math.tan(math.radians(float(c)))
    g = {"A": (0, 2.4 / ta), "B": (-2.4, 0), "C": (0, -2.4 / tc), "D": (2.4, 0)}
    ok(an(g["B"], g["A"], g["C"]), b)
    o = [seg("A", "B", ticks=1), seg("A", "D", ticks=1), seg("C", "B", ticks=2), seg("C", "D", ticks=2)]
    o += [ang("B", "A", "C", dg(p)), ang("A", "B", "D", dg(q)), ang("C", "B", "D", "x°")] if rev else [seg("A", "C"), ang("A", "B", "C", dg(p)), ang("C", "B", "D", dg(q)), ang("B", "A", "C", "x°")]
    f = geo_fig(g, o, show=LET, height=230)
    if rev:
        x = 2 * c
        return P(f"$ABCD$ цаасан шувууны $AB = AD$, $CB = CD$. $\\angle ABC = {p}^\\circ$, $\\angle BAD = {q}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"In kite $ABCD$, $AB = AD$ and $CB = CD$. $\\angle ABC = {p}^\\circ$ and $\\angle BAD = {q}^\\circ$. Find $x$, marked in the figure.",
                 n(x), [(n(360 - p - q), "one-of-two", ("$\\angle D$ нь бас $\\angle B$-тэй тэнцүү. Түүнийг хасаагүй байна.", "$\\angle D$ equals $\\angle B$ too. It was not subtracted.")), (n(c), "not-doubled", ("Энэ нь $\\angle BCA$, $x$-ийн хагас.", "That is $\\angle BCA$, half of $x$.")), (n(180 - p), "neighbours-180", ("$AB$ ба $DC$ параллель биш тул өрөөл өнцгүүд нийлээд $180^\\circ$ болохгүй.", "$AB$ and $DC$ are not parallel, so neighbouring angles do not add up to $180^\\circ$."))],
                 (f"$AB = AD$, $CB = CD$, $AC$ нийтлэг тул $ABC$, $ADC$ гурвалжин тэнцүү (ТТТ), $\\angle D = \\angle B = {p}^\\circ$. $x = 360 - 2 \\cdot {p} - {q} = {nm(x)}$.", f"$AB = AD$, $CB = CD$ and $AC$ is common, so triangles $ABC$ and $ADC$ are congruent (SSS) and $\\angle D = \\angle B = {p}^\\circ$. $x = 360 - 2 \\cdot {p} - {q} = {nm(x)}$."),
                 ("$B$ ба $D$ өнцөг ямар байх вэ?", "What can you say about the angles at $B$ and $D$?"), [f"Eq(2*{p}+{q}+{nm(x)}, 360)"], fig=f)
    return P(f"$ABCD$ цаасан шувууны $AB = AD$, $CB = CD$. $\\angle BAC = {p}^\\circ$, $\\angle BCD = {q}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"In kite $ABCD$, $AB = AD$ and $CB = CD$. $\\angle BAC = {p}^\\circ$ and $\\angle BCD = {q}^\\circ$. Find $x$, marked in the figure.",
             n(b), [(n(180 - p - q), "not-halved", (f"$ABC$ гурвалжинд ${q}^\\circ$-ын зөвхөн хагас нь орно.", f"Only half of the ${q}^\\circ$ angle is inside triangle $ABC$.")), (n(Q(360 - p - q, 2)), "not-doubled", (f"${p}^\\circ$ нь $\\angle BAD$-ийн хагас. Дөрвөн өнцөгтийн нийлбэрт бүтнээр нь авна.", f"${p}^\\circ$ is half of $\\angle BAD$. The sum for the quadrilateral needs the whole angle.")), (n(180 - p), "ignored-angle", (f"${q}^\\circ$ өнцгийг ашиглаагүй байна.", f"The angle of ${q}^\\circ$ was not used."))],
             (f"$ABC$, $ADC$ гурвалжин тэнцүү (ТТТ) тул $AC$ диагональ $C$ өнцгийг хагаслана: $\\angle BCA = {nm(c)}^\\circ$. $x = 180 - {p} - {nm(c)} = {nm(b)}$.", f"Triangles $ABC$ and $ADC$ are congruent (SSS), so the diagonal $AC$ halves the angle at $C$: $\\angle BCA = {nm(c)}^\\circ$. $x = 180 - {p} - {nm(c)} = {nm(b)}$."),
             ("$AC$ диагональ цаасан шувууг ямар хоёр гурвалжинд хуваах вэ?", "Into what kind of two triangles does the diagonal $AC$ cut the kite?"), [f"Eq({p}+Rational({q},2)+{nm(b)}, 180)"], fig=f)


@F_.kind("figure", 3, [(110, 40, 0), (96, 28, 0), (100, 112, 1)])
def _(t, v, rev):
    oad = Q(180 - t, 2)
    bac = 180 - v - oad if rev else Q(v)
    bad = oad + bac
    # O at the origin, A and D symmetric
    A_ = pol((0, 0), 4, 180 + float(oad))
    D = (-A_[0], A_[1])
    abo = 180 - (180 - t) - bac
    ob = 4 * math.sin(math.radians(float(bac))) / math.sin(math.radians(float(abo)))
    assert ob < 4
    g = {"A": A_, "B": pol((0, 0), ob, 180 - float(oad)), "C": pol((0, 0), ob, float(oad)), "D": D, "O": (0, 0)}
    ok(an(g["A"], g["B"], g["D"]), bad), ok(an(g["O"], g["A"], g["D"]), t), ok(an(g["B"], g["A"], g["C"]), 180 - bad)
    f = geo_fig(g, [seg("A", "B", ticks=1), seg("B", "C"), seg("C", "D", ticks=1), seg("D", "A"), seg("A", "C"), seg("B", "D"), ang("O", "A", "D", dg(t))] + ([ang("B", "A", "C", dg(v)), ang("A", "B", "O", "x°")] if rev else [ang("A", "B", "O", dg(v)), ang("B", "A", "C", "x°")]), show=LET + ("O",), height=200)
    base = ("$ABCD$ адил хажуут трапецын суурь нь $BC$ ба $AD$, диагоналиуд нь $O$ цэгт огтлолцоно.", "Isosceles trapezoid $ABCD$ has bases $BC$ and $AD$, and its diagonals meet at $O$.")
    h = ("Адил хажуут трапецад $OA = OD$.", "In an isosceles trapezoid, $OA = OD$.")
    if rev:
        return P(f"{base[0]} $\\angle AOD = {t}^\\circ$, $\\angle ABC = {v}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"{base[1]} $\\angle AOD = {t}^\\circ$ and $\\angle ABC = {v}^\\circ$. Find $x$, marked in the figure.",
                 n(bac), [(n(oad), "not-asked", ("Энэ нь $\\angle OAD$.", "That is $\\angle OAD$.")), (n(bad), "whole-angle", ("Энэ нь $\\angle BAD$ бүхэлдээ.", "That is the whole of $\\angle BAD$.")), (n(v - oad), "neighbours-equal", ("$\\angle BAD$ нь $\\angle ABC$-тэй тэнцүү биш, нийлээд $180^\\circ$ болно.", "$\\angle BAD$ is not equal to $\\angle ABC$. Together they make $180^\\circ$."))],
                 (f"$\\angle BAD = 180 - {v} = {nm(bad)}$ градус. $OA = OD$ тул $\\angle OAD = (180 - {t}) \\div 2 = {nm(oad)}$ градус. $x = {nm(bad)} - {nm(oad)} = {nm(bac)}$.", f"$\\angle BAD = 180 - {v} = {nm(bad)}$ degrees. $OA = OD$, so $\\angle OAD = (180 - {t}) \\div 2 = {nm(oad)}$ degrees. $x = {nm(bad)} - {nm(oad)} = {nm(bac)}$."),
                 h, [f"Eq({t}+2*{nm(oad)}, 180)", f"Eq({nm(bac)}+{nm(oad)}+{v}, 180)"], fig=f)
    return P(f"{base[0]} $\\angle AOD = {t}^\\circ$, $\\angle BAC = {v}^\\circ$. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"{base[1]} $\\angle AOD = {t}^\\circ$ and $\\angle BAC = {v}^\\circ$. Find $x$, marked in the figure.",
             n(180 - bad), [(n(bad), "neighbours-equal", ("Энэ нь $\\angle BAD$. $\\angle ABC$ түүнтэй нийлээд $180^\\circ$ болно.", "That is $\\angle BAD$. $\\angle ABC$ makes $180^\\circ$ with it.")), (n(180 - v), "ignored-angle", ("$\\angle BAC$ нь $\\angle BAD$-ийн зөвхөн нэг хэсэг. $\\angle OAD$-г нэмнэ.", "$\\angle BAC$ is only a part of $\\angle BAD$. Add $\\angle OAD$.")), (n(180 - t), "not-asked", ("Энэ нь $\\angle AOB$.", "That is $\\angle AOB$."))],
             (f"$OA = OD$ тул $\\angle OAD = (180 - {t}) \\div 2 = {nm(oad)}$ градус. $\\angle BAD = {v} + {nm(oad)} = {nm(bad)}$ градус. $x = 180 - {nm(bad)} = {nm(180-bad)}$.", f"$OA = OD$, so $\\angle OAD = (180 - {t}) \\div 2 = {nm(oad)}$ degrees. $\\angle BAD = {v} + {nm(oad)} = {nm(bad)}$ degrees. $x = 180 - {nm(bad)} = {nm(180-bad)}$."),
             h, [f"Eq({t}+2*{nm(oad)}, 180)", f"Eq({v}+{nm(oad)}+{nm(180-bad)}, 180)"], fig=f)


@F_.kind("figure", 3, [(0, 8, 14), (1, 6, 16), (2, 10, 18)])
def _(m, s, l_):
    k = 7 / l_
    g = trap(s * k, 7, 70, 55)
    g["M"], g["N"] = mid(g["A"], g["B"]), mid(g["C"], g["D"])
    g["K"] = mid(g["A"], g["C"])
    ok(dist(g["M"], g["K"]) * 2, s * k), ok(dist(g["K"], g["N"]) * 2, 7)
    p, q, w_ = Q(s, 2), Q(l_, 2), Q(s + l_, 2)
    f = geo_fig(g, [seg("A", "M", ticks=1), seg("M", "B", ticks=1), seg("B", "C"), seg("C", "N", ticks=2), seg("N", "D", ticks=2), seg("A", "D"), seg("A", "C"), seg("M", "K", color="accent"), seg("K", "N", color="accent")], show=LET + ("M", "N", "K"), height=190)
    base = ("$ABCD$ трапецын суурь нь $BC$ ба $AD$. $MN$ дундаж шугам $AC$ диагоналийг $K$ цэгт огтолно.", "Trapezoid $ABCD$ has bases $BC$ and $AD$. The midsegment $MN$ meets the diagonal $AC$ at $K$.")
    key = ("$MK$, $KN$ нь $ABC$, $ACD$ гурвалжны дундаж шугам: $BC = 2MK$, $AD = 2KN$.", "$MK$ and $KN$ are midsegments of triangles $ABC$ and $ACD$: $BC = 2MK$ and $AD = 2KN$.")
    h = ("$MK$ ямар гурвалжны дундаж шугам вэ?", "$MK$ is the midsegment of which triangle?")
    half = ("Гурвалжны дундаж шугам суурийн хагастай тэнцүү. Хагасалсан эсвэл хоёр дахин авсан эсэхээ шалгаарай.", "The midsegment of a triangle is half of its base. Check whether to halve or to double.")
    if m == 0:
        return P(f"{base[0]} $MK = {p}$, $KN = {q}$. $AD$ суурийг олоорой.", f"{base[1]} $MK = {p}$ and $KN = {q}$. Find the base $AD$.", n(l_), [(n(s), "other-one", ("Энэ нь $BC$ суурь.", "That is the base $BC$.")), (n(p + q), "not-asked", ("Энэ нь $MN$ дундаж шугам.", "That is the midsegment $MN$.")), (n(2 * (p + q)), "not-asked", ("Энэ нь хоёр суурийн нийлбэр.", "That is the sum of the two bases."))],
                 (f"{key[0]} $AD = 2 \\cdot {q} = {l_}$.", f"{key[1]} $AD = 2 \\cdot {q} = {l_}$."), h, [f"Eq(2*{q}, {l_})", f"Eq(Rational({s}+{l_},2), {p}+{q})"], fig=f)
    if m == 1:
        return P(f"{base[0]} $BC = {s}$, $MN = {w_}$. $KN$-ийн уртыг олоорой.", f"{base[1]} $BC = {s}$ and $MN = {w_}$. Find the length of $KN$.", n(q), [(n(p), "other-one", ("Энэ нь $MK$ хэсэг.", "That is the part $MK$.")), (n(w_ - s), "not-halved", ("$MK$ нь $BC$-ийн хагас, $BC$ өөрөө биш.", "$MK$ is half of $BC$, not $BC$ itself.")), (n(Q(w_, 2)), "bisected", ("$K$ цэг $MN$ хэрчмийг хагаслахгүй.", "The point $K$ does not halve $MN$."))],
                 (f"{key[0]} $MK = {s} \\div 2 = {p}$, $KN = {w_} - {p} = {q}$.", f"{key[1]} $MK = {s} \\div 2 = {p}$ and $KN = {w_} - {p} = {q}$."), h, [f"Eq({w_}-Rational({s},2), {q})", f"Eq(2*{w_}-{s}, 2*{q})"], fig=f)
    return P(f"{base[0]} $MN = {w_}$, $KN$ нь $MK$-аас ${q-p}$-өөр урт. $BC$ суурийг олоорой.", f"{base[1]} $MN = {w_}$, and $KN$ is ${q-p}$ longer than $MK$. Find the base $BC$.", n(s), [(n(p), "not-doubled", ("Энэ нь $MK$. $BC$ хоёр дахин урт.", "That is $MK$. $BC$ is twice as long.")), (n(l_), "other-one", ("Энэ нь $AD$ суурь.", "That is the base $AD$.")), (n(q), "not-asked", ("Энэ нь $KN$ хэсэг.", "That is the part $KN$."))],
             (f"$MK = y$ гэвэл $y + (y + {q-p}) = {w_}$, $y = {p}$. {key[0]} $BC = 2 \\cdot {p} = {s}$.", f"Let $MK = y$. Then $y + (y + {q-p}) = {w_}$, so $y = {p}$. {key[1]} $BC = 2 \\cdot {p} = {s}$."), h, [f"Eq({p}+({p}+{q-p}), {w_})", f"Eq(2*{p}, {s})"], fig=f)


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Дөрвөн өнцөгтийн төрлүүд ба алдаа", "The family of quadrilaterals and mistakes"),
         ("Дүгнэлт бүрийг өөр өөр дөрвөн өнцөгт дээр шалгаж үзээрэй.", "Test every claim on different quadrilaterals."),
         ("Дөрвөн өнцөгтийг чанараар нь нэрлэж, дүгнэлт үнэн эсэхийг шийдэж, алдааг засах.", "Name a quadrilateral from its properties, decide whether a claim holds, and correct a mistake."),
         ("Квадрат нь ромб ба тэгш өнцөгт хоёулаа, тэр хоёр нь параллелограмм. Трапец яг нэг хос параллель талтай.", "A square is both a rhombus and a rectangle, and both of these are parallelograms. A trapezoid has exactly one pair of parallel sides."))

ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]


@G.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    c = [("Диагоналиуд нь тэнцүү параллелограмм тэгш өнцөгт байна.", "A parallelogram with equal diagonals is a rectangle."), ("Диагоналиуд нь перпендикуляр дөрвөн өнцөгт ромб байна.", "A quadrilateral with perpendicular diagonals is a rhombus."), ("Трапецын диагоналиуд харилцан хуваана, өөрөөр хэлбэл огтлолцлын цэг нь хоёр диагоналийн дундаж цэг болно.", "The diagonals of a trapezoid bisect each other: the point where they meet is the midpoint of both.")][i]
    y = [("$AC = BD$ бол $ABD$, $BAC$ гурвалжин тэнцүү (ТТТ), $\\angle A = \\angle B$. Нийлээд $180^\\circ$ тул тус бүр $90^\\circ$. Дүгнэлт үргэлж үнэн.", "If $AC = BD$, triangles $ABD$ and $BAC$ are congruent (SSS), so $\\angle A = \\angle B$. They add up to $180^\\circ$, so each is $90^\\circ$. The claim is always true."),
         ("Ромбын диагоналиуд перпендикуляр, гэхдээ цаасан шувууных ч бас перпендикуляр. Дүгнэлт заримдаа үнэн.", "The diagonals of a rhombus are perpendicular, but so are the diagonals of a kite. The claim is sometimes true."),
         ("Диагоналиуд харилцан хуваавал параллелограмм болно. Трапец яг нэг хос параллель талтай тул параллелограмм биш. Дүгнэлт хэзээ ч үнэн биш.", "Diagonals that bisect each other force a parallelogram. A trapezoid has exactly one pair of parallel sides, so it is not one. The claim is never true.")][i]
    fb = [{1: ("Тэнцүү диагональтай, гэхдээ тэгш өнцөгт биш параллелограмм зурж үзээрэй. Ийм дүрс гарахгүй.", "Try to draw a parallelogram that has equal diagonals but is not a rectangle. It cannot be done."), 2: ("Тэгш өнцөгт өөрөө тэнцүү диагональтай параллелограмм.", "A rectangle is itself a parallelogram with equal diagonals.")},
          {0: ("Цаасан шувууны диагоналиуд ч перпендикуляр.", "The diagonals of a kite are perpendicular too."), 2: ("Ромбын диагоналиуд перпендикуляр.", "The diagonals of a rhombus are perpendicular.")},
          {0: ("Нэг трапец зураад диагоналийн хэсгүүдийг хэмжээрэй.", "Draw a trapezoid and measure the parts of its diagonals."), 1: ("Диагоналиуд нь харилцан хуваадаг дөрвөн өнцөгт бүр параллелограмм.", "Every quadrilateral whose diagonals bisect each other is a parallelogram.")}][i]
    return P(f"«{c[0]}» Энэ дүгнэлт хэр олон тохиолдолд үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гурвын нэгийг бичээрэй.", f"“{c[1]}” How often is this claim true? Write “always”, “sometimes” or “never”.",
             ASN[i], [(ASN[j], "wrong-scope", fb[j]) for j in fb] + [(("тодорхойгүй", "it cannot be decided"), "wrong-scope", ("Зураг зурж, дөрвөн өнцөгтийн чанарыг ашиглан шийдэж болно.", "A drawing and the properties of quadrilaterals decide it."))],
             y, ("Дүгнэлт биелдэг нэг дүрс, биелдэггүй нэг дүрс хайгаарай.", "Look for one shape where the claim holds and one where it fails."), None)


@G.kind("figure", 2, [(0, 5, 5, 3, 3, 90), (1, 4, 4, 4, 4, 60), (2, 2, 6, 3, 3, 90)])
def _(i, a, c, b, e, t):
    g = {"O": (0, 0), "A": (-a, 0), "C": (c, 0), "B": pol((0, 0), b, 180 + t), "D": pol((0, 0), e, t)}
    N = [("ромб", "rhombus"), ("тэгш өнцөгт", "rectangle"), ("цаасан шувуу", "kite"), ("квадрат", "square")]
    ok(an(g["O"], g["A"], g["B"]), t)
    f = geo_fig(g, [seg("A", "O", str(a)), seg("O", "C", str(c)), seg("B", "O", str(b)), seg("O", "D", str(e)), ang("O", "A", "B", **({"right": True} if t == 90 else {"label": f"{t}°"}))], show=LET + ("O",), height=200)
    fb = [{1: ("Тэгш өнцөгтийн диагоналиуд тэнцүү байдаг. Энд $10$ ба $6$.", "The diagonals of a rectangle are equal. Here they are $10$ and $6$."), 3: ("Квадратын диагоналиуд тэнцүү байдаг. Энд $10$ ба $6$.", "The diagonals of a square are equal. Here they are $10$ and $6$."), 2: ("Хоёр диагональ хоёулаа хагаслагдсан, дөрвөн тал бүгд тэнцүү гарна. Илүү нарийн нэр бий.", "Both diagonals are halved, and all four sides come out equal. There is a more exact name.")},
          {0: ("Ромбын диагоналиуд перпендикуляр байдаг. Энд $60^\\circ$.", "The diagonals of a rhombus are perpendicular. Here the angle is $60^\\circ$."), 3: ("Квадратын диагоналиуд перпендикуляр байдаг. Энд $60^\\circ$.", "The diagonals of a square are perpendicular. Here the angle is $60^\\circ$."), 2: ("Цаасан шувууны диагоналиуд перпендикуляр байдаг. Энд $60^\\circ$.", "The diagonals of a kite are perpendicular. Here the angle is $60^\\circ$.")},
          {0: ("Ромбын хоёр диагональ хоёулаа хагаслагддаг. Энд $AO = 2$, $OC = 6$.", "Both diagonals of a rhombus are halved. Here $AO = 2$ and $OC = 6$."), 1: ("Тэгш өнцөгтийн диагоналиуд хагаслагддаг. Энд $AO = 2$, $OC = 6$.", "The diagonals of a rectangle are halved. Here $AO = 2$ and $OC = 6$."), 3: ("Квадратын диагоналиуд хагаслагддаг. Энд $AO = 2$, $OC = 6$.", "The diagonals of a square are halved. Here $AO = 2$ and $OC = 6$.")}][i]
    y = [("Диагоналиуд харилцан хуваасан тул параллелограмм, перпендикуляр тул ромб. $10 \\ne 6$ тул квадрат биш.", "The diagonals bisect each other, so it is a parallelogram; they are perpendicular, so it is a rhombus. $10 \\ne 6$, so it is not a square."),
         ("Диагоналиуд харилцан хуваасан тул параллелограмм, хоёулаа $8$ тул тэгш өнцөгт. Перпендикуляр биш тул квадрат биш.", "The diagonals bisect each other, so it is a parallelogram; both are $8$ long, so it is a rectangle. They are not perpendicular, so it is not a square."),
         ("$AC$ нь $BD$-ийн дундаж цэгийг перпендикуляраар дайрна, $AB = AD$, $CB = CD$. $BD$ нь $AC$-г хагаслахгүй. Энэ бол цаасан шувуу.", "$AC$ passes through the midpoint of $BD$ at a right angle, so $AB = AD$ and $CB = CD$. $BD$ does not halve $AC$. This is a kite.")][i]
    chk = [[f"Eq({a}, {c})", f"Eq({b}, {e})", f"Ne({a}+{c}, {b}+{e})"], [f"Eq({a}+{c}, {b}+{e})", f"Eq({a}, {c})", f"Ne({t}, 90)"], [f"Eq({a}**2+{b}**2, {a}**2+{e}**2)", f"Ne({a}, {c})"]][i]
    return P("Зурагт $ABCD$ дөрвөн өнцөгтийн зөвхөн диагоналиудыг зурж, хэсгүүдийн уртыг бичжээ. $ABCD$ ямар дөрвөн өнцөгт вэ? Квадрат, тэгш өнцөгт, ромб, цаасан шувуу гэсэн нэрнээс хамгийн нарийн тохирохыг нь бичээрэй.", "The figure shows only the diagonals of quadrilateral $ABCD$, with the lengths of their parts. Name $ABCD$ as exactly as possible. Use one of the names square, rectangle, rhombus, kite.",
             N[i], [(N[j], "wrong-name", fb[j]) for j in fb], y, ("Диагоналиуд хагаслагдсан уу, тэнцүү юү, перпендикуляр уу?", "Are the diagonals halved, are they equal, are they perpendicular?"), chk, fig=f)


@G.kind("modelling", 2, [(0, 25, 12, 9, 4), (1, 30, 17, 12, 5), (2, 28, 15, 14, 6)])
def _(m, t, r, h, s):
    u = r + h - s
    o = t - u
    f = tuple(geo_fig({"a": (-1.5, 0), "b": (1.5, 0), "p": (-5.6, -3.2), "q": (5.6, -3.2), "r": (5.6, 3.9), "s": (-5.6, 3.9), "t": (-2.6, 3.2), "u": (2.6, 3.2), "v": (0, 0)},
                      [seg("p", "q"), seg("q", "r"), seg("r", "s"), seg("s", "p"), circle("a", 2.6), circle("b", 2.6), note("t", l[0]), note("u", l[1])], height=170) for l in (("тэгш өнцөгт", "ромб"), ("rectangles", "rhombi")))
    base = (f"Хайрцагт параллелограмм хэлбэртэй ${t}$ хавтан байна.", f"A box holds ${t}$ tiles, all of them parallelograms.")
    h_ = ("Квадрат нь тэгш өнцөгт ба ромб хоёуланд нь тоологдоно.", "A square is counted both among the rectangles and among the rhombi.")
    if m == 0:
        return P(f"{base[0]} Тэдгээрийн ${r}$ нь тэгш өнцөгт, ${h}$ нь ромб, ${s}$ нь квадрат. Квадратууд тэгш өнцөгт ба ромбын тоонд орсон. Хэдэн хавтан тэгш өнцөгт ч, ромб ч биш вэ?", f"{base[1]} Of these, ${r}$ are rectangles, ${h}$ are rhombi and ${s}$ are squares. The squares are counted among the rectangles and among the rhombi. How many tiles are neither rectangles nor rhombi?",
                 n(o), [(n(t - r - h), "double-count", ("Квадратуудыг хоёр удаа хасжээ.", "The squares were subtracted twice.")), (n(u), "not-asked", ("Энэ нь тэгш өнцөгт эсвэл ромб хавтангийн тоо.", "That is the number of tiles that are rectangles or rhombi.")), (n(t - r - h - s), "double-count", ("Квадратууд тэгш өнцөгт ба ромбын тоонд аль хэдийн орсон. Дахин хасахгүй.", "The squares are already among the rectangles and the rhombi. Do not subtract them again."))],
                 (f"Тэгш өнцөгт эсвэл ромб нь ${r} + {h} - {s} = {u}$. Үлдсэн нь ${t} - {u} = {o}$.", f"Rectangles or rhombi: ${r} + {h} - {s} = {u}$. The rest: ${t} - {u} = {o}$."), h_, [f"Eq({r}+{h}-{s}+{o}, {t})"], fig=f)
    if m == 1:
        return P(f"{base[0]} ${r}$ нь тэгш өнцөгт, ${h}$ нь ромб, ${o}$ нь аль нь ч биш. Квадратууд тэгш өнцөгт ба ромбын тоонд орсон. Хэдэн хавтан квадрат вэ?", f"{base[1]} There are ${r}$ rectangles, ${h}$ rhombi and ${o}$ tiles that are neither. The squares are counted among the rectangles and among the rhombi. How many tiles are squares?",
                 n(s), [(n(t - r - h), "double-count", ("Аль нь ч биш хавтангуудыг тооцоогүй байна.", "The tiles that are neither were left out.")), (n(u), "not-asked", ("Энэ нь тэгш өнцөгт эсвэл ромб хавтангийн тоо.", "That is the number of tiles that are rectangles or rhombi.")), (n(r - h), "subtracted", ("Ялгавар нь квадратын тоог өгөхгүй.", "The difference does not give the number of squares.")), (n(r + h), "double-count", ("Энэ нийлбэрт квадратууд хоёр удаа орсон.", "This sum counts the squares twice."))],
                 (f"Тэгш өнцөгт эсвэл ромб нь ${t} - {o} = {u}$. ${r} + {h} = {r+h}$ нийлбэрт квадратууд хоёр удаа орсон: ${r+h} - {u} = {s}$.", f"Rectangles or rhombi: ${t} - {o} = {u}$. The sum ${r} + {h} = {r+h}$ counts the squares twice: ${r+h} - {u} = {s}$."), h_, [f"Eq({r}+{h}-{s}+{o}, {t})"], fig=f)
    return P(f"{base[0]} ${r}$ нь тэгш өнцөгт, ${s}$ нь квадрат, ${o}$ нь тэгш өнцөгт ч, ромб ч биш. Квадратууд тэгш өнцөгт ба ромбын тоонд ордог. Хэдэн хавтан ромб вэ?", f"{base[1]} There are ${r}$ rectangles, ${s}$ squares and ${o}$ tiles that are neither rectangles nor rhombi. The squares are counted among the rectangles and among the rhombi. How many tiles are rhombi?",
             n(h), [(n(u - r), "missed-squares", ("Квадрат бол бас ромб. Тэднийг нэмнэ.", "A square is a rhombus too. Add the squares.")), (n(t - r), "neither-left-in", ("Энэ нь тэгш өнцөгт биш бүх хавтан. Аль нь ч биш хавтангууд бас орсон.", "That is every tile that is not a rectangle. It includes the ones that are neither.")), (n(u), "not-asked", ("Энэ нь тэгш өнцөгт эсвэл ромб хавтангийн тоо.", "That is the number of tiles that are rectangles or rhombi."))],
             (f"Тэгш өнцөгт эсвэл ромб нь ${t} - {o} = {u}$. Квадрат биш ромб ${u} - {r} = {u-r}$. Бүх ромб ${u-r} + {s} = {h}$.", f"Rectangles or rhombi: ${t} - {o} = {u}$. Rhombi that are not squares: ${u} - {r} = {u-r}$. All rhombi: ${u-r} + {s} = {h}$."), h_, [f"Eq({r}+{h}-{s}+{o}, {t})"], fig=f)


@G.kind("open", 3, [((5, 6, 8), 3), ((5, 5, 3), 2), ((4, 4, 4), 1)])
def _(s, k):
    a, b, c = s   # c is the base
    x = Q(a * a - b * b + c * c, 2 * c)
    T = (float(x), math.sqrt(a * a - float(x) ** 2))
    g = {"a": (0, 0), "b": (c, 0), "c": T, "a2": (c + 2, 0), "b2": (2 * c + 2, 0), "c2": (c + 2 + T[0], T[1])}
    f = geo_fig(g, [seg("a", "b", str(c)), seg("b", "c", str(b)), seg("c", "a", str(a)), seg("a2", "b2", str(c)), seg("b2", "c2", str(b)), seg("c2", "a2", str(a))], height=140)
    assert len(set(s)) == k
    w = {3: [(n(1), "missed-cases", ("Гурван талын аль нэгээр нь нийлүүлж болно. Бүгдийг туршаарай.", "The triangles can be joined along any of the three sides. Try them all.")), (n(2), "missed-cases", ("Нэг тохиолдол дутуу. Гурван тал бүрийг туршаарай.", "One case is missing. Try each of the three sides.")), (n(6), "double-count", ("Нэг талаар нийлүүлэхэд нэг л параллелограмм гарна. Нөгөө байрлалд зэргэлдээ талууд нь тэнцүү дөрвөн өнцөгт гарна, тэр нь параллелограмм биш.", "Each side gives only one parallelogram. The other way round gives a quadrilateral with equal neighbouring sides, which is not a parallelogram."))],
         2: [(n(1), "missed-cases", ("Суурь ба хажуу талаар нийлүүлэхэд өөр өөр параллелограмм гарна.", "Joining along the base and along a leg gives different parallelograms.")), (n(3), "double-count", ("Тэнцүү хоёр талын алинаар нь ч нийлүүлсэн ижил параллелограмм гарна.", "Both equal sides give the same parallelogram.")), (n(4), "double-count", ("Ижил дүрсийг давхар тоолжээ.", "The same shape was counted more than once."))],
         1: [(n(3), "double-count", ("Гурван тал тэнцүү тул аль ч талаар нь нийлүүлсэн ижил ромб гарна.", "All three sides are equal, so every side gives the same rhombus.")), (n(2), "double-count", ("Талууд бүгд тэнцүү тул өөр параллелограмм гарахгүй.", "All the sides are equal, so no second parallelogram appears.")), (n(0), "rhombus-excluded", ("Ромб бол бас параллелограмм.", "A rhombus is a parallelogram too."))]}[k]
    y = {3: ("$5$, $6$, $8$ талаар нийлүүлэхэд зэргэлдээ талууд нь $6$ ба $8$, $5$ ба $8$, $5$ ба $6$ гурван өөр параллелограмм гарна.", "Joining along the side $5$, $6$ or $8$ gives parallelograms with neighbouring sides $6$ and $8$, $5$ and $8$, $5$ and $6$: three different ones."),
         2: ("$3$ талаар нийлүүлэхэд талууд нь $5$ ба $5$ ромб, $5$ талаар нийлүүлэхэд зэргэлдээ талууд нь $5$ ба $3$ параллелограмм гарна.", "Joining along the side $3$ gives a rhombus with side $5$. Joining along a side $5$ gives a parallelogram with neighbouring sides $5$ and $3$."),
         1: ("Аль ч талаар нийлүүлсэн талууд нь $4$ ромб гарна. Ромб бол параллелограмм.", "Along any side the result is a rhombus with side $4$. A rhombus is a parallelogram.")}[k]
    return P(f"Талууд нь ${a}$ см, ${b}$ см, ${c}$ см хоёр ижил гурвалжин хавтан байна. Тэнцүү талаар нь бүтнээр нь нийлүүлж хэдэн өөр параллелограмм гаргаж болох вэ?", f"There are two identical triangular tiles with sides ${a}$ cm, ${b}$ cm and ${c}$ cm. They are joined along a whole equal side. How many different parallelograms can be made?",
             n(k), w, y, ("Нэг хавтанг эргүүлж, тал бүрээр нь ээлжлэн нийлүүлээрэй.", "Turn one tile round and join along each side in turn."), [f"Eq(Rational({len(set(s))}), {k})", f"{a}+{b} > {c}"], fig=f)


@G.kind("find-the-mistake", 2, [(65, "C"), (72, "C"), (58, "B")])
def _(a, ask):
    g = trap(4, 7.4, a, a)
    g = {"A": g["A"], "B": g["D"], "C": g["C"], "D": g["B"]}
    ok(dist(g["A"], g["D"]), dist(g["B"], g["C"]))
    f = geo_fig(g, [seg("A", "B", arrows=1), seg("B", "C", ticks=1), seg("D", "C", arrows=1), seg("A", "D", ticks=1), ang("A", "B", "D", dg(a))], show=LET, height=170)
    r, said = (180 - a, a) if ask == "C" else (a, 180 - a)
    nxt = (f"$\\angle C = \\angle A = {a}^\\circ$", ) if ask == "C" else (f"$\\angle B = 180^\\circ - {a}^\\circ = {180-a}^\\circ$",)
    y = (f"Нэг хос тал параллель, нөгөө хос нь тэнцүү тул энэ нь адил хажуут трапец. $\\angle B = \\angle A = {a}^\\circ$, $\\angle C = 180 - {a} = {180-a}$ градус.", f"One pair of sides is parallel and the other pair is equal, so this is an isosceles trapezoid. $\\angle B = \\angle A = {a}^\\circ$ and $\\angle C = 180 - {a} = {180-a}$ degrees.")
    return P(f"$ABCD$ дөрвөн өнцөгтөд $AB \\parallel DC$, $AD = BC$, $AB \\ne DC$, $\\angle A = {a}^\\circ$. Тэмүүлэн «$ABCD$ параллелограмм тул {nxt[0]}» гэв. $\\angle {ask}$ үнэндээ хэдэн градус вэ?", f"In quadrilateral $ABCD$, $AB \\parallel DC$, $AD = BC$, $AB \\ne DC$ and $\\angle A = {a}^\\circ$. Temuulen says: “$ABCD$ is a parallelogram, so {nxt[0]}.” Find the correct size of $\\angle {ask}$, in degrees.",
             d(r), [(d(said), "trapezoid-as-parallelogram", ("Тэмүүлэнгийн алдааг давтжээ. $AB$ ба $DC$ тэнцүү биш тул параллелограмм биш.", "That repeats Temuulen's mistake. $AB$ and $DC$ are not equal, so this is not a parallelogram.")), (d(2 * r), "two-angles", (f"Энэ нь нэг суурь дээрх тэнцүү хоёр өнцгийн нийлбэр.", "That is the two equal angles on one base together.")), (d(90), "right-angle", ("Тэгш өнцөг өгөөгүй.", "No right angle is given."))],
             y, ("Энэ дөрвөн өнцөгт үнэндээ ямар дүрс вэ?", "What shape is this quadrilateral really?"), [f"Eq(2*{a}+2*(180-{a}), 360)", f"Eq({r}, {'180-' if ask == 'C' else ''}{a})"], fig=f)


@G.kind("find-the-mistake", 2, [(3, 8, 4), (5, 9, 6), (6, 11, 7)])
def _(a, c, b):
    g = {"O": (0, 0), "A": (0, a), "C": (0, -c), "B": (-b, 0), "D": (b, 0)}
    f = geo_fig(g, [seg("A", "B", ticks=1), seg("A", "D", ticks=1), seg("C", "B", ticks=2), seg("C", "D", ticks=2), seg("A", "O", str(a)), seg("O", "C", str(c)), seg("B", "O", str(b)), seg("O", "D")], show=LET + ("O",), height=230)
    r = a + c + 2 * b
    return P(f"$ABCD$ цаасан шувууны $AB = AD$, $CB = CD$, диагоналиуд нь $O$ цэгт огтлолцоно. Анужин диагоналиудын нийлбэрийг $2 \\cdot {a} + 2 \\cdot {b} = {2*a+2*b}$ гэж олжээ. Алдааг засаж, зөв нийлбэрийг олоорой.", f"In kite $ABCD$, $AB = AD$, $CB = CD$, and the diagonals meet at $O$. Anujin finds the sum of the diagonals as $2 \\cdot {a} + 2 \\cdot {b} = {2*a+2*b}$. Correct her mistake and find the sum.",
             n(r), [(n(2 * a + 2 * b), "both-bisected", ("Анужингийн алдааг давтжээ. $AO$ ба $OC$ тэнцүү биш.", "That repeats Anujin's mistake. $AO$ and $OC$ are not equal.")), (n(a + b + c), "missed-part", ("$OD$ хэсгийг нэмээгүй байна.", "The part $OD$ was not added.")), (n(2 * c + 2 * b), "both-bisected", ("$OC$-г хоёр дахин авчээ. $AC$ диагональ $O$ цэгээр хагаслагдахгүй.", "$OC$ was doubled. The point $O$ does not halve the diagonal $AC$."))],
             (f"Цаасан шувууны зөвхөн $BD$ диагональ хагаслагдана. $AC = {a} + {c} = {a+c}$, $BD = 2 \\cdot {b} = {2*b}$. Нийлбэр ${a+c} + {2*b} = {r}$.", f"In a kite only the diagonal $BD$ is halved. $AC = {a} + {c} = {a+c}$ and $BD = 2 \\cdot {b} = {2*b}$. The sum is ${a+c} + {2*b} = {r}$."),
             ("$A$ ба $C$ цэгээс $B$, $D$ хүртэлх зай тэнцүү. Аль диагональ хагаслагдах вэ?", "$A$ and $C$ are each equally far from $B$ and $D$. Which diagonal is halved?"), [f"Eq({a}+{c}+2*{b}, {r})", f"Ne({a}, {c})"], fig=f)


@G.kind("find-the-mistake", 3, [(6, 18, "low"), (5, 14, "low"), (9, 21, "up")])
def _(s, l_, ask):
    k = 7 / l_
    g = trap(s * k, 7, 66, 60)
    u, w_ = s + Q(l_ - s, 3), s + Q(2 * (l_ - s), 3)
    for t, p, q in ((1 / 3, "E", "F"), (2 / 3, "G", "H")):
        g[p], g[q] = mid(g["B"], g["A"], t), mid(g["C"], g["D"], t)
    ok(dist(g["E"], g["F"]), float(u) * k), ok(dist(g["G"], g["H"]), float(w_) * k)
    low = ask == "low"
    f = geo_fig(g, [seg("A", "G", ticks=1), seg("G", "E", ticks=1), seg("E", "B", ticks=1), seg("B", "C", str(s)), seg("C", "D"), seg("A", "D", str(l_)), seg("E", "F", None if low else "x", color="accent"), seg("G", "H", "x" if low else None, color="accent")], show=LET + ("E", "F", "G", "H"), height=210)
    r, o, m = (w_, u, Q(s + l_, 2)) if low else (u, w_, Q(s + l_, 2))
    seg_, oth = ("GH", "EF") if low else ("EF", "GH")
    return P(f"$ABCD$ трапецын $AB$ хажуу талыг гурван тэнцүү хэсэгт хувааж, $BC$ суурьтай параллель $EF$, $GH$ хэрчмийг татжээ. Билгүүн $x = \\frac{{{s} + {l_}}}{{2}} = {nm(m)}$ гэж олов. Алдааг засаж, $x$-ийг олоорой.", f"The leg $AB$ of trapezoid $ABCD$ is divided into three equal parts, and $EF$ and $GH$ are drawn parallel to the base $BC$. Bilguun finds $x = \\frac{{{s} + {l_}}}{{2}} = {nm(m)}$. Correct his mistake and find $x$.",
             n(r), [(n(m), "midsegment-misused", ("Билгүүний алдааг давтжээ. Энэ нь $AB$ талын дундаж цэгийг дайрсан дундаж шугамын урт.", "That repeats Bilguun's mistake. It is the length of the midsegment, which passes through the midpoint of $AB$.")), (n(o), "other-one", (f"Энэ нь ${oth}$ хэрчмийн урт.", f"That is the length of ${oth}$.")), (n(Q(m + (l_ if low else s), 2)), "midsegment-misused", ("Дундаж шугам ба суурийн дунджийг авчээ. Хэрчим $AB$ талыг дөрвөн биш, гурван тэнцүү хэсэгт хуваасан.", "That averages the midsegment and a base. The leg $AB$ is divided into three equal parts, not four."))],
             (f"$EF$ нь $GBCH$ трапецын, $GH$ нь $AEFD$ трапецын дундаж шугам: $2EF = {s} + GH$, $2GH = EF + {l_}$. Эндээс $EF = {nm(u)}$, $GH = {nm(w_)}$, $x = {nm(r)}$.", f"$EF$ is the midsegment of trapezoid $GBCH$, and $GH$ is the midsegment of trapezoid $AEFD$: $2EF = {s} + GH$ and $2GH = EF + {l_}$. So $EF = {nm(u)}$, $GH = {nm(w_)}$ and $x = {nm(r)}$."),
             ("$EF$ ямар жижиг трапецын дундаж шугам вэ? $GH$ хэрчмийг бас ингэж хараарай.", "$EF$ is the midsegment of which smaller trapezoid? Look at $GH$ in the same way."), [f"Eq(2*{nm(u)}, {s}+{nm(w_)})", f"Eq(2*{nm(w_)}, {nm(u)}+{l_})"], fig=f)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("Өгсөн бүхнийг зураг дээр тэмдэглээд, тэнцүү хажуут гурвалжнуудыг хайгаарай.", "Mark everything that is given on the figure and look for isosceles triangles."),
         ("Дөрвөн өнцөгтийн чанарыг гурвалжны теоремуудтай хослуулж бодох.", "Combine the properties of quadrilaterals with theorems about triangles."),
         ("Параллель шулуун тэнцүү өнцөг, тэнцүү өнцөг тэнцүү тал өгнө.", "Parallel lines give equal angles, and equal angles give equal sides."))


@H.kind("figure", 2, [(80,), (40,), (60,)])
def _(a):
    s = 5.0
    h = math.radians(a / 2)
    g = {"A": (0, 0), "B": (s * math.cos(h), -s * math.sin(h)), "C": (2 * s * math.cos(h), 0), "D": (s * math.cos(h), s * math.sin(h)), "E": (s, 0)}
    abe = Q(180 - Q(a, 2), 2)
    x = 180 - a - abe
    ok(an(g["B"], g["E"], g["C"]), x)
    f = geo_fig(g, loop(list(LET)) + [seg("A", "C"), seg("B", "E", color="accent"), ang("B", "E", "C", "x°")], show=LET + ("E",), height=190)
    return P(f"$ABCD$ ромбын $\\angle BAD = {a}^\\circ$. $AC$ диагональ дээр $AE = AB$ байхаар $E$ цэг авчээ. Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"In rhombus $ABCD$, $\\angle BAD = {a}^\\circ$. The point $E$ on the diagonal $AC$ is such that $AE = AB$. Find $x$, marked in the figure.",
             n(x), [(n(abe), "not-asked", ("Энэ нь $\\angle ABE$.", "That is $\\angle ABE$.")), (n(Q(180 - a, 2)), "bisected", ("$BE$ нь $B$ өнцгийг хагаслахгүй.", "$BE$ does not halve the angle at $B$.")), (n(Q(a, 2)), "not-asked", ("$\\angle BAE$, $\\angle BCE$ хоёр тус бүрдээ ийм хэмжээтэй.", "That is the size of $\\angle BAE$ and also of $\\angle BCE$."))],
             (f"$\\angle BAE = {a//2}^\\circ$, $AB = AE$ тул $\\angle ABE = (180 - {a//2}) \\div 2 = {nm(abe)}$ градус. $\\angle ABC = 180 - {a} = {180-a}$ градус. $x = {180-a} - {nm(abe)} = {nm(x)}$.", f"$\\angle BAE = {a//2}^\\circ$ and $AB = AE$, so $\\angle ABE = (180 - {a//2}) \\div 2 = {nm(abe)}$ degrees. $\\angle ABC = 180 - {a} = {180-a}$ degrees. $x = {180-a} - {nm(abe)} = {nm(x)}$."),
             ("$ABE$ гурвалжны өнцгүүдийг олоод, $\\angle ABC$-тэй харьцуулаарай.", "Find the angles of triangle $ABE$ and compare with $\\angle ABC$."), [f"Eq((180-{a}) - (180-Rational({a},2))/2, {nm(x)})"], fig=f)


@H.kind("multi-step", 3, [(7, 11, 0), (8, 12, 1), (4, 14, 0)])
def _(ab, bc, rev):
    g = pgram(ab, bc, 70, up=True)
    y = g["B"][1]
    g["E"], g["F"] = (g["B"][0] + ab, y), (g["C"][0] - ab, y)
    ef = abs(bc - 2 * ab)
    ok(an(g["A"], g["E"], g["D"]), 35), ok(an(g["D"], g["F"], g["A"]), 55)
    f = geo_fig(g, loop(list(LET)) + [seg("A", "E", color="accent"), seg("D", "F", color="accent"), ang("A", "B", "E", arcs=1), ang("A", "E", "D", arcs=1), ang("D", "A", "F", arcs=2), ang("D", "F", "C", arcs=2)], show=LET + ("E", "F"), height=190)
    key = ("$BC \\parallel AD$ тул $\\angle BEA = \\angle EAD = \\angle BAE$, $BE = AB$. Үүнтэй адилаар $CF = CD = AB$.", "$BC \\parallel AD$, so $\\angle BEA = \\angle EAD = \\angle BAE$ and $BE = AB$. In the same way $CF = CD = AB$.")
    base = ("$ABCD$ параллелограммын $A$ ба $D$ өнцгийн биссектрисүүд $BC$ талыг $E$, $F$ цэгт огтолно.", "The bisectors of the angles at $A$ and $D$ of parallelogram $ABCD$ meet the side $BC$ at $E$ and $F$.")
    h = ("$BE$ ба $CF$ хэрчмийг $AB$ талаар илэрхийлээрэй.", "Express $BE$ and $CF$ through the side $AB$.")
    if rev:
        return P(f"{base[0]} Зурагт үзүүлснээр $BE$ ба $CF$ давхцсан хэсэг $EF = {ef}$, $BC = {bc}$. $AB$ талыг олоорой.", f"{base[1]} As the figure shows, $BE$ and $CF$ overlap in $EF = {ef}$, and $BC = {bc}$. Find $AB$.",
                 n(ab), [(n(Q(bc - ef, 2)), "overlap-subtracted", ("$BE$ ба $CF$ давхцсан тул нийлбэр нь $BC$-ээс урт. $EF$-ийг хасах биш, нэмнэ.", "$BE$ and $CF$ overlap, so together they are longer than $BC$. Add $EF$, do not subtract it.")), (n(Q(bc, 2)), "ignored-overlap", ("$EF$ хэсгийг тооцоогүй байна.", "The part $EF$ was left out.")), (n(bc + ef), "not-halved", ("Энэ нь $BE + CF$, хоёр тал.", "That is $BE + CF$, two sides."))],
                 (f"{key[0]} $BE + CF = BC + EF$ тул $2 \\cdot AB = {bc} + {ef} = {bc+ef}$, $AB = {ab}$.", f"{key[1]} $BE + CF = BC + EF$, so $2 \\cdot AB = {bc} + {ef} = {bc+ef}$ and $AB = {ab}$."), h, [f"Eq(2*{ab}-{bc}, {ef})"], fig=f)
    ln = f"2 \\cdot {ab} - {bc}" if 2 * ab > bc else f"{bc} - 2 \\cdot {ab}"
    return P(f"{base[0]} $AB = {ab}$, $BC = {bc}$. $EF$-ийн уртыг олоорой.", f"{base[1]} $AB = {ab}$ and $BC = {bc}$. Find the length of $EF$.",
             n(ef), [(n(bc - ab), "not-asked", ("Энэ нь $BF$. $BC$-ээс зөвхөн $CF$-ийг хасжээ.", "That is $BF$. Only $CF$ was subtracted from $BC$.")), (n(2 * ab), "not-asked", ("Энэ нь $BE + CF$.", "That is $BE + CF$.")), (n(ab), "wrong-equal", ("Энэ нь $BE$ ба $CF$-ийн урт. $EF$ өөр.", "That is the length of $BE$ and of $CF$. $EF$ is different."))],
             (f"{key[0]} $EF = {ln} = {ef}$.", f"{key[1]} $EF = {ln} = {ef}$."), h, [f"Eq(Abs({bc}-2*{ab}), {ef})"], fig=f)


@H.kind("multi-step", 2, [(0, 10, 14), (1, 13, 17), (2, 18, 18)])
def _(m, ac, bd):
    k = 7 / max(ac, bd)
    # diagonals of the right lengths, crossing off centre
    A_ = (0.0, 0.0)
    Cc = pol(A_, ac * k, 12)
    X = mid(A_, Cc, 0.42)
    B, D = pol(X, bd * k * 0.45, 285), pol(X, bd * k * 0.55, 105)
    g = {"A": A_, "B": B, "C": Cc, "D": D}
    for q, (u, v) in zip("KLMN", (("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"))):
        g[q] = mid(g[u], g[v])
    per = sum(dist(g[u], g[v]) for u, v in ("KL", "LM", "MN", "NK"))
    ok(per, (ac + bd) * k)
    f = geo_fig(g, loop(list(LET)) + loop(list("KLMN"), color="accent") + [seg("A", "C", dashed=True), seg("B", "D", dashed=True)], show=LET + tuple("KLMN"), height=210)
    base = ("$ABCD$ дөрвөн өнцөгтийн талуудын дундаж цэг $K$, $L$, $M$, $N$-ийг дараалан холбожээ.", "$K$, $L$, $M$ and $N$ are the midpoints of the sides of quadrilateral $ABCD$, joined in order.")
    key = ("Гурвалжны дундаж шугамаар $KL = MN = \\frac{AC}{2}$, $LM = NK = \\frac{BD}{2}$. $KLMN$-ийн периметр $AC + BD$.", "As midsegments of triangles, $KL = MN = \\frac{AC}{2}$ and $LM = NK = \\frac{BD}{2}$. The perimeter of $KLMN$ is $AC + BD$.")
    h = ("$KL$ нь $ABC$ гурвалжны дундаж шугам.", "$KL$ is a midsegment of triangle $ABC$.")
    if m == 0:
        return P(f"{base[0]} $AC = {ac}$, $BD = {bd}$. $KLMN$-ийн периметрийг олоорой.", f"{base[1]} $AC = {ac}$ and $BD = {bd}$. Find the perimeter of $KLMN$.",
                 n(ac + bd), [(n(2 * (ac + bd)), "not-halved", ("$KLMN$-ийн тал бүр диагоналийн хагастай тэнцүү, бүтэн диагональтай биш.", "Each side of $KLMN$ is half of a diagonal, not a whole one.")), (n(Q(ac + bd, 2)), "half-perimeter", ("Энэ нь зэргэлдээ хоёр талын нийлбэр.", "That is two neighbouring sides together.")), (n(ac + Q(bd, 2)), "partly-halved", ("Энд зөвхөн гурван тал орсон.", "That counts only three of the sides."))],
                 (f"{key[0]} ${ac} + {bd} = {ac+bd}$.", f"{key[1]} ${ac} + {bd} = {ac+bd}$."), h, [f"Eq(2*Rational({ac},2)+2*Rational({bd},2), {ac+bd})"], fig=f)
    if m == 1:
        p = ac + bd
        return P(f"{base[0]} $KLMN$-ийн периметр ${p}$, $AC = {ac}$. $BD$-ийн уртыг олоорой.", f"{base[1]} The perimeter of $KLMN$ is ${p}$ and $AC = {ac}$. Find the length of $BD$.",
                 n(bd), [(n(p - 2 * ac), "not-halved", ("$KL$ ба $MN$-ийг $AC$-тэй тэнцүү гэж авчээ. Тэд $AC$-ийн хагас.", "$KL$ and $MN$ were taken as equal to $AC$. Each is half of $AC$.")), (n(Q(bd, 2)), "not-doubled", ("Энэ нь $LM$ талын урт. $BD$ хоёр дахин урт.", "That is the length of the side $LM$. $BD$ is twice as long.")), (n(2 * bd), "doubled-twice", ("Хоёр дахин илүү гарчээ. $LM + NK = BD$.", "That is twice too much. $LM + NK = BD$."))],
                 (f"{key[0]} $BD = {p} - {ac} = {bd}$.", f"{key[1]} $BD = {p} - {ac} = {bd}$."), h, [f"Eq(2*Rational({ac},2)+2*Rational({bd},2), {p})"], fig=f)
    p = 2 * ac
    return P(f"{base[0]} $KLMN$ нь ${p}$ периметртэй ромб болжээ. $AC$-ийн уртыг олоорой.", f"{base[1]} $KLMN$ turns out to be a rhombus with perimeter ${p}$. Find the length of $AC$.",
             n(ac), [(n(Q(p, 4)), "not-doubled", ("Энэ нь ромбын тал. $AC$ хоёр дахин урт.", "That is the side of the rhombus. $AC$ is twice as long.")), (n(p), "not-halved", ("Периметр $AC + BD$-тэй тэнцүү. $AC$ түүний хагас.", "The perimeter equals $AC + BD$. $AC$ is half of it.")), (n(Q(p, 3)), "wrong-perimeter", ("Ромб дөрвөн тэнцүү талтай.", "A rhombus has four equal sides."))],
             (f"$KL = {p} \\div 4 = {nm(Q(p, 4))}$. $KL$ нь $ABC$ гурвалжны дундаж шугам тул $AC = 2 \\cdot {nm(Q(p, 4))} = {ac}$.", f"$KL = {p} \\div 4 = {nm(Q(p, 4))}$. $KL$ is a midsegment of triangle $ABC$, so $AC = 2 \\cdot {nm(Q(p, 4))} = {ac}$."), h, [f"Eq(2*Rational({p},4), {ac})"], fig=f)


@H.kind("figure", 3, [(0, 32), (1, 27), (2, 35)])
def _(m, t):
    w_ = 8.0
    r = math.radians(t)
    h = w_ * math.tan(r)
    g = {"B": (0, 0), "C": (w_, 0), "D": (w_, h), "A": (0, h), "C'": (w_ * math.cos(2 * r), w_ * math.sin(2 * r))}
    g["E"] = cross(g["B"], g["C'"], g["A"], g["D"])
    ok(an(g["E"], g["A"], g["B"]), 2 * t), ok(dist(g["C'"], g["D"]), h)
    vals = {"aeb": 2 * t, "abe": 90 - 2 * t, "dbc": t}
    an_ = {"aeb": ("E", "A", "B"), "abe": ("B", "A", "E"), "dbc": ("B", "D", "C")}
    giv, ask = [("dbc", "aeb"), ("dbc", "abe"), ("aeb", "dbc")][m]
    ga = f"{vals[giv]}°"
    f = geo_fig(g, loop(["A", "B", "C", "D"]) + [seg("B", "D"), seg("B", "C'", color="accent"), seg("C'", "D", color="accent"), ang(*an_[giv], ga), ang(*an_[ask], "x°")], show=("A", "B", "C", "D", "E", "C'"), height=230)
    nn = {"aeb": "\\angle AEB", "abe": "\\angle ABE", "dbc": "\\angle DBC"}
    x = vals[ask]
    wr = [[(t, "\\angle EBD"), (180 - 2 * t, "\\angle BED"), (90 - t, "\\angle ABD")], [(90 - t, "\\angle ABD"), (2 * t, "\\angle AEB"), (t, "\\angle EBD")], [(2 * t, "\\angle AEB"), (90 - 2 * t, "\\angle ABE"), (90 - t, "\\angle ABD")]][m]
    y = [(f"Нугалахад $\\angle EBD = \\angle DBC = {t}^\\circ$, $\\angle EBC = {2*t}^\\circ$. $AD \\parallel BC$ тул $x = {2*t}$.", f"Folding keeps the angle: $\\angle EBD = \\angle DBC = {t}^\\circ$, so $\\angle EBC = {2*t}^\\circ$. $AD \\parallel BC$, so $x = {2*t}$."),
         (f"Нугалахад $\\angle EBD = \\angle DBC = {t}^\\circ$, $\\angle EBC = {2*t}^\\circ$. $x = 90 - {2*t} = {90-2*t}$.", f"Folding keeps the angle: $\\angle EBD = \\angle DBC = {t}^\\circ$, so $\\angle EBC = {2*t}^\\circ$. $x = 90 - {2*t} = {90-2*t}$."),
         (f"$AD \\parallel BC$ тул $\\angle EBC = {2*t}^\\circ$. Нугалахад $\\angle EBD = \\angle DBC$ тул $x = {2*t} \\div 2 = {t}$.", f"$AD \\parallel BC$, so $\\angle EBC = {2*t}^\\circ$. Folding gives $\\angle EBD = \\angle DBC$, so $x = {2*t} \\div 2 = {t}$.")][m]
    return P(f"$ABCD$ тэгш өнцөгт цаасыг $BD$ диагоналиар нугалахад $C$ орой $C'$ цэгт очив. $BC'$ нь $AD$ талыг $E$ цэгт огтолно. ${nn[giv]} = {vals[giv]}^\\circ$ бол зурагт тэмдэглэсэн $x$ хэд вэ?", f"A rectangular sheet $ABCD$ is folded along the diagonal $BD$, and the corner $C$ lands on $C'$. $BC'$ meets the side $AD$ at $E$. ${nn[giv]} = {vals[giv]}^\\circ$. Find $x$, marked in the figure.",
             n(x), [(n(v), "not-asked", (f"Энэ нь ${k}$.", f"That is ${k}$.")) for v, k in wr], y, ("Нугалахад $\\angle DBC$ аль өнцөгтэй давхцах вэ?", "Which angle does $\\angle DBC$ fold onto?"), [f"Eq({vals['abe']}+2*{t}, 90)", f"Eq({x}, {['2*%d' % t, '90-2*%d' % t, 'Rational(%d,2)' % (2*t)][m]})"], fig=f)


@H.kind("figure", 3, [(5, 3), (6, 4), (10, 4)])
def _(k, q):
    s = 3.0
    p = reg(k, s)
    r = reg(q, s)
    N = ["A", "B"] + [f"p{i}" for i in range(2, k - 1)] + ["P"]
    g = dict(zip(N, p))
    M = ["A", "B"] + [f"q{i}" for i in range(2, q - 1)] + ["Q"]
    g |= dict(zip(M, r))
    paq = inn(k) - inn(q)
    x = (180 - paq) / 2
    ok(an(g["P"], g["A"], g["Q"]), x)
    f = geo_fig(g, loop(N) + loop(M, color="accent")[1:] + [seg("P", "Q"), ang("P", "A", "Q", "x°")], show=("A", "B", "P", "Q"), height=210)
    shape = ("адил талт гурвалжин $ABQ$", "the equilateral triangle $ABQ$") if q == 3 else ("$AB$ талтай квадрат", "a square with side $AB$")
    gen = {5: ("Зөв таван өнцөгтийн", "a regular pentagon"), 6: ("Зөв зургаан өнцөгтийн", "a regular hexagon"), 10: ("Зөв арван өнцөгтийн", "a regular decagon")}[k]
    qn = ("", "") if q == 3 else (" $Q$ нь квадратын $A$-тай зэргэлдээ орой.", " $Q$ is the vertex of the square next to $A$.")
    return P(f"{gen[0]} дотор {shape[0]} байгуулжээ. $P$ нь олон өнцөгтийн $A$-тай зэргэлдээ орой.{qn[0]} Зурагт тэмдэглэсэн $x$-ийг олоорой.", f"Inside {gen[1]}, {shape[1]} is drawn. $P$ is the vertex of the polygon next to $A$.{qn[1]} Find $x$, marked in the figure.",
             n(x), [(n(paq), "not-asked", ("Энэ нь $\\angle PAQ$.", "That is $\\angle PAQ$.")), (n(180 - paq), "not-halved", ("Энэ нь $APQ$ гурвалжны суурийн хоёр өнцгийн нийлбэр.", "That is the two base angles of triangle $APQ$ together.")), (n(inn(k) / 2), "bisected", ("$PQ$ хэрчим $P$ өнцгийг хагаслахгүй.", "The segment $PQ$ does not halve the angle at $P$."))],
             (f"$\\angle PAB = {nm(inn(k))}^\\circ$, $\\angle QAB = {nm(inn(q))}^\\circ$ тул $\\angle PAQ = {nm(paq)}^\\circ$. $AP = AB = AQ$ тул $x = (180 - {nm(paq)}) \\div 2 = {nm(x)}$.", f"$\\angle PAB = {nm(inn(k))}^\\circ$ and $\\angle QAB = {nm(inn(q))}^\\circ$, so $\\angle PAQ = {nm(paq)}^\\circ$. $AP = AB = AQ$, so $x = (180 - {nm(paq)}) \\div 2 = {nm(x)}$."),
             ("$AP$ ба $AQ$ хэрчмийг $AB$-тэй харьцуулаарай.", "Compare $AP$ and $AQ$ with $AB$."), [f"Eq((180-(Rational(({k}-2)*180,{k})-Rational(({q}-2)*180,{q})))/2, {nm(x)})"], fig=f)


@H.kind("modelling", 3, [(20, 35, 60, 0), (36, 18, 14, 1), (24, 38, 58, 2)])
def _(a, b, c, m):
    # distances of A, B, C from the road; D closes the parallelogram
    if m == 1:
        a, b, c = 36, 18, 14
    dd = a + c - b
    o = Q(a + c, 2)
    k = 0.09
    X = {"A": 1.2, "B": 5.6, "C": 8.2, "D": 3.8} if m != 1 else {"A": 2.4, "B": 0.8, "C": 5.4, "D": 7.0}
    H_ = {"A": a, "B": b, "C": c, "D": dd}
    ok(X["A"] + X["C"], X["B"] + X["D"])
    g = {q: (X[q], H_[q] * k) for q in LET}
    foot = {f"{q.lower()}0": (X[q], 0) for q in LET}
    g |= foot | {"l": (0, 0), "r": (9.4 if m != 1 else 7.8, 0)}
    show = LET
    if m == 2:
        g |= {"O": mid(g["A"], g["C"]), "o0": (mid(g["A"], g["C"])[0], 0)}
        show = LET + ("O",)
    lab = {"A": str(a), "B": str(b), "C": str(c), "D": "x"} if m != 2 else {"A": str(a), "C": str(c)}
    objs = loop(list(LET)) + [seg("l", "r")] + [seg(q, f"{q.lower()}0", t, dashed=True) for q, t in lab.items()]
    if m == 2:
        objs += [seg("A", "C"), seg("B", "D"), seg("O", "o0", "x", dashed=True)]
    f = geo_fig(g, objs, show=show, height=230)
    mt = lambda v: (f"${nm(v)}$ м", f"${nm(v)}$ m")
    key = (f"Диагоналиуд $O$ цэгт харилцан хуваана. $O$-оос замд хүрэх зай нь трапецын дундаж шугам: $\\frac{{{a} + {c}}}{{2}} = {nm(o)}$ м.", f"The diagonals halve each other at $O$. The distance from $O$ to the road is the midsegment of a trapezoid: $\\frac{{{a} + {c}}}{{2}} = {nm(o)}$ m.")
    h = ("Параллелограммын төвөөс замд хүрэх зайг хоёр диагоналиар нь олж болно.", "The distance from the center of the parallelogram to the road can be found from either diagonal.")
    if m == 2:
        return P(f"Параллелограмм хэлбэртэй $ABCD$ талбайн $A$, $C$ булан шулуун замаас харгалзан ${a}$ м, ${c}$ м зайтай. Диагоналиуд нь огтлолцох $O$ цэг дээр шон босгов. Шон замаас хэдэн метр зайтай вэ?", f"The corners $A$ and $C$ of a field $ABCD$ in the shape of a parallelogram are ${a}$ m and ${c}$ m from a straight road. A post stands at $O$, where the diagonals meet. How many meters is the post from the road?",
                 mt(o), [(mt(Q(c - a, 2)), "half-difference", ("Ялгаврын хагасыг биш, нийлбэрийн хагасыг авна. Хоёр булан замын нэг талд байна.", "Take half of the sum, not half of the difference. Both corners are on the same side of the road.")), (mt(c - a), "not-asked", ("Энэ нь хоёр зайн ялгавар.", "That is the difference of the two distances.")), (mt(a + c), "not-halved", ("Нийлбэрийг $2$-т хуваагаагүй байна.", "The sum was not divided by $2$."))],
                 key, ("$O$ нь $AC$ диагоналийн дундаж цэг. $A$, $C$-ээс зам руу татсан перпендикулярууд параллель.", "$O$ is the midpoint of $AC$. The perpendiculars from $A$ and $C$ to the road are parallel."), [f"Eq(2*{nm(o)}, {a}+{c})"], fig=f)
    return P(f"Параллелограмм хэлбэртэй $ABCD$ талбай шулуун замын нэг талд бий. $A$, $B$, $C$ булан замаас харгалзан ${a}$ м, ${b}$ м, ${c}$ м зайтай. $D$ булан замаас хэдэн метр зайтай вэ?", f"A field $ABCD$ in the shape of a parallelogram lies on one side of a straight road. The corners $A$, $B$ and $C$ are ${a}$ m, ${b}$ m and ${c}$ m from the road. How many meters is the corner $D$ from the road?",
             mt(dd), [(mt(abs(b + c - a)) if m == 0 else mt(a + b - c), "wrong-diagonal", ("Эсрэг орших булангуудыг буруу хослуулжээ. $A$ нь $C$-тэй, $B$ нь $D$-тэй хосолно.", "The opposite corners are paired wrongly. $A$ goes with $C$, and $B$ with $D$.")), (mt(o), "not-asked", ("Энэ нь диагоналиудын огтлолцлын цэгээс замд хүрэх зай.", "That is the distance from the point where the diagonals meet.")), (mt(a + c), "ignored-given", (f"$B$ буланд харгалзах ${b}$ м зайг ашиглаагүй байна.", f"The distance ${b}$ m of the corner $B$ was not used."))],
             (f"{key[0].replace('$O$ цэгт', 'нэг $O$ цэгт')} $BD$ диагоналиар мөн адил: $\\frac{{{b} + x}}{{2}} = {nm(o)}$, $x = {dd}$ м.", f"{key[1]} The same holds for $BD$: $\\frac{{{b} + x}}{{2}} = {nm(o)}$, so $x = {dd}$ m."), h, [f"Eq({a}+{c}, {b}+{dd})"], fig=f)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэмэлт байгуулалт эсвэл шинэ санаа хэрэгтэй.", "You will need an extra construction or a new idea."),
         ("Олон өнцөгт ба дөрвөн өнцөгтийн чанаруудыг шинэ нөхцөлд хэрэглэх.", "Use the properties of polygons and quadrilaterals in a new setting."),
         ("Дундаж цэг харагдвал дундаж шугам, тэгш өнцөг харагдвал тэгш өнцөгт хайгаарай.", "When you see midpoints, look for midsegments; when you see a right angle, look for a rectangle."))


@Z.kind("reverse", 3, [(2000, 0), (1300, 0), (1200, 1)])
def _(s, twice):
    t = s // 180 if twice else s // 180 + 1
    x = s - 180 * t if twice else 180 * t - s
    k = t + 2
    assert 0 < x < 180
    if twice:
        return P(f"Анар гүдгэр олон өнцөгтийн дотоод өнцгүүдийг нэмэхдээ нэгийг нь хоёр удаа нэмээд ${big(s)}^\\circ$ гаргажээ. Олон өнцөгт хэдэн талтай вэ?", f"Anar added the interior angles of a convex polygon but added one of them twice, and got ${big(s)}^\\circ$. How many sides does the polygon have?",
                 n(k), [(n(k + 1), "rounded-up", ("Зөв нийлбэр $1200$-наас бага байх ёстой, учир нь нэг өнцөг илүү орсон.", "The correct sum must be less than $1200$, because one angle was added too often.")), (n(t), "triangles-for-sides", ("Энэ нь $n - 2$, гурвалжны тоо.", "That is $n - 2$, the number of triangles.")), (n(t + 1), "forgot-two", ("$n - 2$-оос $n$-ийг олохдоо $2$ нэмнэ.", "Add $2$ to go from $n - 2$ to $n$."))],
                 (f"Зөв нийлбэр $180$-д хуваагдана, илүү орсон өнцөг $180^\\circ$-аас бага. ${big(s)} = {t} \\cdot 180 + {x}$ тул $n - 2 = {t}$, $n = {k}$. Илүү өнцөг ${x}^\\circ$.", f"The correct sum is a multiple of $180$, and the extra angle is less than $180^\\circ$. ${big(s)} = {t} \\cdot 180 + {x}$, so $n - 2 = {t}$ and $n = {k}$. The extra angle is ${x}^\\circ$."),
                 (f"Зөв нийлбэр $180$-гийн ямар үржвэр байж болох вэ?", "Which multiple of $180$ can the correct sum be?"), [f"Eq(({k}-2)*180+{x}, {s})", f"{x} < 180"])
    return P(f"Анар гүдгэр олон өнцөгтийн дотоод өнцгүүдийг нэмэхдээ нэгийг нь орхиод ${big(s)}^\\circ$ гаргажээ. Олон өнцөгт хэдэн талтай вэ?", f"Anar added the interior angles of a convex polygon but left one of them out, and got ${big(s)}^\\circ$. How many sides does the polygon have?",
             n(k), [(n(k - 1), "rounded-down", (f"Энэ олон өнцөгтийн нийлбэр ${big((k-3)*180)}^\\circ$, Анарын гаргасан тооноос бага.", f"That polygon has the sum ${big((k-3)*180)}^\\circ$, which is less than what Anar got.")), (n(t), "triangles-for-sides", ("Энэ нь $n - 2$, гурвалжны тоо.", "That is $n - 2$, the number of triangles.")), (n(k + 1), "angle-too-big", ("Тэгвэл орхисон өнцөг $180^\\circ$-аас их болно. Гүдгэр олон өнцөгтөд ийм өнцөг байхгүй.", "Then the angle left out would be more than $180^\\circ$. A convex polygon has no such angle."))],
             (f"Зөв нийлбэр $180$-д хуваагдана, орхисон өнцөг $180^\\circ$-аас бага. {W(s, "abl")} их хамгийн ойрын үржвэр ${t} \\cdot 180 = {big(t*180)}$. $n - 2 = {t}$, $n = {k}$. Орхисон өнцөг ${x}^\\circ$.", f"The correct sum is a multiple of $180$, and the angle left out is less than $180^\\circ$. The next multiple above ${big(s)}$ is ${t} \\cdot 180 = {big(t*180)}$. So $n - 2 = {t}$ and $n = {k}$. The angle left out is ${x}^\\circ$."),
             ("Зөв нийлбэр $180$-гийн ямар үржвэр байж болох вэ?", "Which multiple of $180$ can the correct sum be?"), [f"Eq(({k}-2)*180-{x}, {s})", f"{x} < 180"])


@Z.kind("open", 3, [(90,), (120,), (108,)])
def _(v):
    e = 180 - v
    k = 360 // e
    assert k * e == 360
    r = k - 1
    w = ("хурц", "acute") if v == 90 else (f"${v}^\\circ$-аас бага", f"less than ${v}^\\circ$")
    return P(f"Гүдгэр олон өнцөгтийн дотоод өнцгүүдээс хамгийн олондоо хэд нь {w[0]} байж болох вэ? Талын тоо дурын.", f"At most how many interior angles of a convex polygon can be {w[1]}? The polygon may have any number of sides.",
             n(r), [(n(k), "boundary", (f"Ийм ${k}$ өнцөгт харгалзах гадаад өнцгүүд нийлээд $360^\\circ$-аас их болно.", f"The exterior angles next to ${k}$ such angles would add up to more than $360^\\circ$.")), (n(r - 1), "too-few", ("Үүнээс олон байж болно. Зөв олон өнцөгтүүдийн дотоод өнцгийг шалгаарай.", "More are possible. Check the interior angles of regular polygons.")), (("хязгааргүй олон", "as many as you like"), "no-limit", ("Гадаад өнцгүүдийн нийлбэр үргэлж $360^\\circ$ тул том гадаад өнцөг цөөн байна.", "The exterior angles always add up to $360^\\circ$, so only a few of them can be large."))],
             (f"Тийм дотоод өнцгийн гадаад өнцөг ${e}^\\circ$-аас их. Гадаад өнцгүүд нийлээд $360^\\circ$, ${k} \\cdot {e} = 360$ тул ${k}$ ширхэг багтахгүй. ${r}$ ширхэг байж болно: {'адил талт гурвалжин' if v == 90 else 'зөв таван өнцөгт' if v == 120 else 'квадрат'}.", f"The exterior angle next to such an angle is more than ${e}^\\circ$. All exterior angles make $360^\\circ$, and ${k} \\cdot {e} = 360$, so ${k}$ of them do not fit. ${r}$ is possible: {'an equilateral triangle' if v == 90 else 'a regular pentagon' if v == 120 else 'a square'}."),
             ("Дотоод биш, гадаад өнцгүүдийг хараарай.", "Look at the exterior angles instead."), [f"{r}*{e} < 360", f"{k}*{e} >= 360", f"Rational(({max(r, 3)}-2)*180, {max(r, 3)}) < {v}"])


@Z.kind("figure", 3, [(25, 65), (30, 74), (22, 72)])
def _(a, b):
    s, L = 5.0, 8.0
    B, D = (0.0, 0.0), (L, 0.0)
    g = {"B": B, "D": D, "A": pol(D, s, 180 - a), "C": pol(B, s, -b)}
    g["M"], g["N"], g["P"] = mid(g["A"], g["B"]), mid(g["C"], g["D"]), mid(B, D)
    x = Q(b - a, 2)
    ok(an(g["M"], g["P"], g["N"]), x), ok(an(g["P"], g["M"], g["N"]), 180 - b + a)
    f = geo_fig(g, [seg("A", "B"), seg("B", "C", ticks=1), seg("C", "D"), seg("D", "A", ticks=1), seg("B", "D"), seg("M", "P", color="accent"), seg("P", "N", color="accent"), seg("M", "N", color="accent"), ang("D", "A", "B", dg(a)), ang("B", "C", "D", dg(b))], show=LET + ("M", "N", "P"), height=270)
    return P(f"$ABCD$ дөрвөн өнцөгтөд $AD = BC$, $\\angle ADB = {a}^\\circ$, $\\angle DBC = {b}^\\circ$. $M$, $N$, $P$ нь $AB$, $CD$, $BD$ хэрчмийн дундаж цэг. $\\angle PMN$ хэдэн градус вэ?", f"In quadrilateral $ABCD$, $AD = BC$, $\\angle ADB = {a}^\\circ$ and $\\angle DBC = {b}^\\circ$. $M$, $N$ and $P$ are the midpoints of $AB$, $CD$ and $BD$. Find $\\angle PMN$, in degrees.",
             d(x), [(d(b - a), "not-halved", ("Энэ нь $MPN$ гурвалжны суурийн хоёр өнцгийн нийлбэр.", "That is the two base angles of triangle $MPN$ together.")), (d(180 - b + a), "not-asked", ("Энэ нь $\\angle MPN$.", "That is $\\angle MPN$.")), (d(Q(a + b, 2)), "added", ("Энэ нь хоёр өнцгийн нийлбэрийн хагас. $MPN$ гурвалжны суурийн өнцөг ялгаврын хагастай тэнцүү.", "That is half of the sum of the two angles. The base angles of triangle $MPN$ are half of the difference."))],
             (f"$MP \\parallel AD$, $PN \\parallel BC$, хоёулаа тэнцүү талуудын хагас тул $MP = PN$. $\\angle MPB = {a}^\\circ$, $\\angle BPN = 180 - {b} = {180-b}$ градус, $\\angle MPN = {a} + {180-b} = {180-b+a}$ градус. $\\angle PMN = (180 - {180-b+a}) \\div 2 = {nm(x)}$ градус.", f"$MP \\parallel AD$ and $PN \\parallel BC$, and both are half of equal sides, so $MP = PN$. $\\angle MPB = {a}^\\circ$ and $\\angle BPN = 180 - {b} = {180-b}$ degrees, so $\\angle MPN = {a} + {180-b} = {180-b+a}$ degrees. $\\angle PMN = (180 - {180-b+a}) \\div 2 = {nm(x)}$ degrees."),
             ("$MP$ ба $PN$ ямар гурвалжнуудын дундаж шугам вэ?", "$MP$ and $PN$ are midsegments of which triangles?"), [f"Eq((180-({a}+180-{b}))/2, {nm(x)})"], fig=f)


@Z.kind("figure", 3, [(8, 20, 50, 0), (10, 26, 58, 0), (9, 23, 38, 1)])
def _(bc, ad, a, rev):
    k = 9 / ad
    g = trap(bc * k, 9, a, 90 - a)
    g["M"], g["N"] = mid(g["B"], g["C"]), mid(g["A"], g["D"])
    r = Q(ad - bc, 2)
    ok(dist(g["M"], g["N"]), float(r) * k)
    f = geo_fig(g, loop(list(LET)) + [seg("M", "N", color="accent"), ang("A", "B", "D", dg(a)), ang("D", "A", "C", dg(90 - a))], show=LET + ("M", "N"), height=190)
    base = f"$\\angle A = {a}^\\circ$, $\\angle D = {90-a}^\\circ$"
    key = (f"$M$-ээс $AB$, $CD$-тэй параллель $ME$, $MF$ татъя. $AE = BM$, $FD = MC$ тул $EF = AD - BC$, $N$ нь $EF$-ийн дундаж цэг. $\\angle EMF = 180 - {a} - {90-a} = 90$ градус. Тэгш өнцөгт гурвалжны тэгш өнцгийн оройноос гипотенузын дундаж цэгт хүрэх хэрчим гипотенузын хагас: $MN = \\frac{{AD - BC}}{{2}}$.",
           f"Draw $ME$ and $MF$ through $M$, parallel to $AB$ and $CD$. $AE = BM$ and $FD = MC$, so $EF = AD - BC$ and $N$ is the midpoint of $EF$. $\\angle EMF = 180 - {a} - {90-a} = 90$ degrees. The segment from the right angle to the midpoint of the hypotenuse is half of the hypotenuse: $MN = \\frac{{AD - BC}}{{2}}$.")
    h = ("$M$ цэгээс хоёр хажуу талтай параллель шулуун татаж, үүссэн гурвалжныг судлаарай.", "Draw lines through $M$ parallel to both legs and study the triangle they make.")
    if rev:
        return P(f"$ABCD$ трапецын суурь нь $BC$ ба $AD$, {base}. $M$, $N$ нь $BC$, $AD$ суурийн дундаж цэг. $MN = {r}$, $BC = {bc}$ бол $AD$-г олоорой.", f"Trapezoid $ABCD$ has bases $BC$ and $AD$, with $\\angle A = {a}^\\circ$ and $\\angle D = {90-a}^\\circ$. $M$ and $N$ are the midpoints of $BC$ and $AD$. $MN = {r}$ and $BC = {bc}$. Find $AD$.",
                 n(ad), [(n(bc + r), "not-doubled", ("$AD - BC$ ялгавар $MN$-ээс хоёр дахин их.", "The difference $AD - BC$ is twice $MN$.")), (n(2 * r), "not-asked", ("Энэ нь $AD - BC$. $BC$-г нэмнэ.", "That is $AD - BC$. Add $BC$.")), (n(2 * (bc + r)), "sum-doubled", ("$BC$-г хоёр дахин авах хэрэггүй.", "$BC$ is not to be doubled."))],
                 (f"{key[0]} Эндээс $AD = {bc} + 2 \\cdot {r} = {ad}$.", f"{key[1]} So $AD = {bc} + 2 \\cdot {r} = {ad}$."), h, [f"Eq(Rational({ad}-{bc},2), {r})", f"Eq({a}+{90-a}, 90)"], fig=f)
    return P(f"$ABCD$ трапецын суурь $BC = {bc}$, $AD = {ad}$, {base}. $M$, $N$ нь $BC$, $AD$ суурийн дундаж цэг. $MN$-ийн уртыг олоорой.", f"Trapezoid $ABCD$ has bases $BC = {bc}$ and $AD = {ad}$, with $\\angle A = {a}^\\circ$ and $\\angle D = {90-a}^\\circ$. $M$ and $N$ are the midpoints of $BC$ and $AD$. Find the length of $MN$.",
             n(r), [(n(ad - bc), "not-halved", ("Энэ нь үүссэн гурвалжны гипотенуз. $MN$ түүний хагас.", "That is the hypotenuse of the triangle. $MN$ is half of it.")), (n(Q(ad + bc, 2)), "midsegment-misused", ("Энэ нь хажуу талуудын дундаж цэгийг холбосон дундаж шугам. $MN$ сууриудын дундаж цэгийг холбоно.", "That is the midsegment, which joins the midpoints of the legs. $MN$ joins the midpoints of the bases.")), (n(Q(bc, 2)), "wrong-equal", ("Энэ нь $BM$. $MN$ түүнтэй тэнцүү биш.", "That is $BM$. $MN$ is not equal to it."))],
             (f"{key[0]} $MN = \\frac{{{ad} - {bc}}}{{2}} = {r}$.", f"{key[1]} $MN = \\frac{{{ad} - {bc}}}{{2}} = {r}$."), h, [f"Eq(Rational({ad}-{bc},2), {r})", f"Eq({a}+{90-a}, 90)"], fig=f)


PARTS = [A, B_, C, D_, E_, F_, G, H, Z]
