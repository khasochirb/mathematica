# -*- coding: utf-8 -*-
"""Solid geometry · Prisms and the cube.

Skill: name and count the parts of a prism, find its true height when it
leans, find the two diagonals of a cube and the diagonal of a box, and use
nets, surface area and volume in both directions.
What goes wrong: the lateral edge of an oblique prism taken for its height, the
two bases forgotten or counted once, sqrt(2) and sqrt(3) mixed up, the three
edges of a box added instead of their squares, 2B carried into the volume.
Can do it: find the right triangle inside a prism, unfold it for a shortest
path, compare two prisms without knowing a length, and solve an exam problem
where the angle, the diagonal and the volume come one after another.

Every solid stands on exact space coordinates; lengths in the checks are
distances between those points. Used from unit 1: the angle between a line and
a plane, skew lines.
"""
from math import cos, isclose, radians, sin, sqrt

from bank_kit import WHY, F, P, Part, Q, S, W, ang, big, box_fig, circle, flat, geo_fig, note, poly3_fig, polygon, prism3, rat, seg

UNIT, PREFIX = "prisms-and-the-cube", "sol-pr"
TITLE = ("Призм ба куб", "Prisms & the Cube")
BLURB = ("Шулуун ба налуу призм, элементийн тоо ба Эйлерийн томьёо, куб ба хайрцгийн диагональ, дэлгээс, гадаргуугийн талбай, эзэлхүүн, гадаргуу дээрх хамгийн богино зам.",
         "Right and oblique prisms, counting and Euler's formula, the diagonals of a cube and a box, nets, surface area, volume, and shortest paths on a surface.")
MASTERY = {
    "skill": ("Призмийн өндөр, диагональ, гадаргуугийн талбай, эзэлхүүнийг дотор нь байгаа тэгш өнцөгт гурвалжнаар олно.",
              "Find the height, the diagonals, the surface area and the volume of a prism from the right triangles inside it."),
    "mistakes": [
        ("Налуу призмийн хажуу ирмэгийг өндөр гэж авах.", "Taking the lateral edge of an oblique prism for its height."),
        ("Гадаргууд хоёр суурийг мартах эсвэл нэгийг нь л нэмэх.", "Forgetting the two bases in the surface, or adding only one."),
        ("Кубын талсын ба огторгуйн диагоналийг солих.", "Mixing up the face diagonal and the space diagonal of a cube."),
        ("Хайрцгийн диагоналийг гурван ирмэгийн нийлбэр гэж бодох.", "Taking the diagonal of a box for the sum of its three edges."),
        ("Эзэлхүүнд суурийн талбайг хоёр дахин авах.", "Doubling the base area in a volume."),
    ],
    "canDo": ("Налуу призмийн жинхэнэ өндрийг олж, дэлгээсээр хамгийн богино замыг бодож, өнцөг, диагональ, эзэлхүүн дараалан ордог бодлогыг бодно.",
              "Find the true height of an oblique prism, get a shortest path from a net, and solve problems where an angle, a diagonal and a volume follow one another."),
}
WHY.update({
    "no-half": ("Гурвалжны талбайд $\\frac{1}{2}$ үржүүлэгч бий. Түүнийг орхижээ.", "The area of a triangle has a factor $\\frac{1}{2}$. It was left out."),
    "one-base": ("Хоёр суурийн зөвхөн нэгийг нь нэмжээ.", "Only one of the two bases was added."),
    "side-only": ("Энэ нь зөвхөн хажуу гадаргуугийн талбай.", "That is only the area of the lateral faces."),
    "edge-as-height": ("Хажуу ирмэгийг өндөр гэж авчээ. Өндөр нь сууриудын хоорондох перпендикуляр зай.", "The lateral edge was used as the height. The height is the perpendicular distance between the bases."),
    "volume": ("Энэ нь эзэлхүүн. Гадаргуугийн талбайг асуусан.", "That is the volume. The question asks for the surface area."),
    "area": ("Энэ нь гадаргуугийн талбай. Эзэлхүүнийг асуусан.", "That is the surface area. The question asks for the volume."),
    "student": ("Энэ нь алдаатай бодолтын хариу.", "That is the result of the faulty solution."),
    "example": ("Хэд хэдэн өөр призм төсөөлж шалгаарай.", "Test it on several different prisms."),
    "face-diagonal": ("Энэ нь талсын диагональ. Хоёр чиглэлийг л тооцжээ.", "That is a face diagonal. It uses only two of the three directions."),
    "space-diagonal": ("Энэ нь огторгуйн диагональ.", "That is the space diagonal."),
    "no-root": ("Квадрат язгуур аваагүй байна.", "The square root was not taken."),
    "sum-edges": ("Уртуудыг шууд нэмжээ. Диагональд уртуудын квадрат нэмэгдэнэ.", "The lengths were added. For a diagonal their squares are added."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
GON = {3: ("гурвалжин", "triangle"), 4: ("дөрвөн өнцөгт", "quadrilateral"), 5: ("таван өнцөгт", "pentagon"), 6: ("зургаан өнцөгт", "hexagon"), 7: ("долоон өнцөгт", "heptagon"), 8: ("найман өнцөгт", "octagon")}
RAD = ("Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", "Give the answer in simplest radical form.")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en=None):
    """A number with its unit in both languages."""
    t = v if isinstance(v, str) else big(v) if Q(v).q == 1 else f"{float(v):g}"
    return (f"${t}$ {mn}", f"${t}$ {en or {'см': 'cm', 'см²': 'cm²', 'см³': 'cm³', 'м': 'm', 'м³': 'm³', 'л': 'L'}[mn]}")


def sr(k, m):
    """k times the square root of m, simplified, as printed."""
    k, m = Q(k), int(m)
    for i in range(2, 60):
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


def D(p, q):
    """The distance between two space points as a sympy string."""
    return "sqrt(" + "+".join(f"(({a})-({b}))**2" for a, b in zip(p, q)) + ")"


UP = {c.lower(): f"{c}₁" for c in "ABCDEF"}


def L(ids):
    """Letters for a figure: small ids are the upper corners."""
    return {c: UP.get(c, c) for c in ids}


def box3(a, b, c):
    """A box: A, B, C, D below (A in front on the left), a, b, c, d above them."""
    base = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b)}
    pts = {**{k: (x, y, 0) for k, (x, y) in base.items()}, **{k.lower(): (x, y, c) for k, (x, y) in base.items()}}
    return pts, ["ABCD", "abcd", "ABba", "BCcb", "CDdc", "DAad"]


def slid(base, v):
    """A prism from its base corners [(x, y), ...] and the slide v = (x, y, z)."""
    ids = "ABCDEF"[:len(base)]
    pts = {k: (x, y, 0) for k, (x, y) in zip(ids, base)}
    pts |= {k.lower(): (x + v[0], y + v[1], v[2]) for k, (x, y) in zip(ids, base)}
    m = len(ids)
    return pts, [ids, ids.lower(), *(ids[i] + ids[(i + 1) % m] + ids[(i + 1) % m].lower() + ids[i].lower() for i in range(m))]


def beside(f, g, gap):
    """Two drawings side by side, the second one to the right."""
    f, g = f["geo"], g["geo"]
    dx = max(p["x"] for p in f["points"]) + gap - min(p["x"] for p in g["points"])
    r = lambda i: "z" + i
    pts = f["points"] + [{**p, "id": r(p["id"]), "x": round(p["x"] + dx, 4), **({"label": p.get("label", "")})} for p in g["points"]]
    objs = f["objects"] + [{k: r(v) if k in ("from", "to", "at") else [r(i) for i in v] if k == "points" else v for k, v in o.items()} for o in g["objects"]]
    return {"mode": "geo", "geo": {"points": pts, "objects": objs, "hidePoints": f["hidePoints"] + [r(i) for i in g["hidePoints"]], "height": max(f["height"], g["height"])}}


def dim(i, p, q, label, off):
    """A measuring line from p to q moved off by the vector `off`, with short ends and its label beyond it."""
    (x, y), (z, w), (ox, oy) = p, q, off
    ln = (ox * ox + oy * oy) ** .5
    e = 0.3
    pts = {f"{i}p": (x + ox, y + oy), f"{i}q": (z + ox, w + oy), f"{i}l": ((x + z) / 2 + ox * 2, (y + w) / 2 + oy * 2)}
    objs = [seg(f"{i}p", f"{i}q", color="accent"), note(f"{i}l", label)]
    for j, (a, b) in enumerate(((x, y), (z, w))):
        pts |= {f"{i}{j}a": (a + ox * (1 - e), b + oy * (1 - e)), f"{i}{j}b": (a + ox * (1 + e), b + oy * (1 + e))}
        objs.append(seg(f"{i}{j}a", f"{i}{j}b", color="accent"))
    assert ln > 0
    return pts, objs


def grid_box(a, b, c, holes=0, height=190):
    """A box built of unit cubes, or with holes = s a square s by s shaded in the middle of the three faces in sight."""
    pts, faces = box3(a, b, c)
    ex = []

    def ln(i, p, q):
        pts[i + "p"], pts[i + "q"] = p, q
        ex.append(seg(i + "p", i + "q"))
    if holes:
        lo, hi = (a - holes) / 2, (a + holes) / 2
        for k, f in enumerate((lambda s, t: (s, 0, t), lambda s, t: (a, s, t), lambda s, t: (s, t, a))):
            q = [(lo, lo), (hi, lo), (hi, hi), (lo, hi)]
            for j, (s, t) in enumerate(q):
                pts[f"h{k}{j}"] = f(s, t)
            ex.append(polygon(*(f"h{k}{j}" for j in range(4)), fill=True))
    for x in range(1, a):
        ln(f"x{x}", (x, 0, 0), (x, 0, c)), ln(f"X{x}", (x, 0, c), (x, b, c))
    for y in range(1, b):
        ln(f"y{y}", (a, y, 0), (a, y, c)), ln(f"Y{y}", (0, y, c), (a, y, c))
    for z in range(1, c):
        ln(f"z{z}", (0, 0, z), (a, 0, z)), ln(f"Z{z}", (a, 0, z), (a, b, z))
    f = poly3_fig(pts, faces, extra=ex, height=height)
    f["geo"]["objects"] = [o for o in f["geo"]["objects"] if not o.get("dashed")]  # solid wood: no hidden edges
    return f


def cube_fig3(a, letters="ABCDabcd", labels=None, extra=(), more=None, height=190):
    pts, faces = box3(a, a, a)
    return poly3_fig({**pts, **(more or {})}, faces, letters=L(letters), labels=labels, extra=extra, height=height)


def cut_corner(k):
    """A prism with k base sides and its front upper corner cut off."""
    if k == 4:
        pts, faces = box3(4, 4, 4)
    else:
        pts, faces = prism3(k, {3: 5, 6: 3}[k], 4.5)
        pts = {q: v for q, v in pts.items() if q not in "OMom"}
    hi = [q for q in pts if q.islower()]
    at = lambda q: tuple(x + 0.36 * (y - x) for x, y in zip(pts["b"], pts[q]))
    pts |= {"p": at("a"), "q": at("c"), "r": at("B")}
    out = []
    for f in faces:
        if "b" not in f:
            out.append(tuple(f))
            continue
        i = f.index("b")
        near = lambda c: {"a": "p", "c": "q", "B": "r"}[c]
        out.append((*f[:i], near(f[i - 1]), near(f[(i + 1) % len(f)]), *f[i + 1:]))
    del pts["b"]
    assert len(hi) == k
    return poly3_fig(pts, [*out, ("p", "q", "r")], extra=[polygon("p", "q", "r", fill=True)], height=180)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Призмийн бүтэц ба элементийн тоо", "The parts of a prism"),
         ("Суурийн талын тоог $n$ гэж тэмдэглээд бусдыг нь $n$-ээр илэрхийлээрэй.", "Call the number of sides of the base $n$ and write everything else in terms of $n$."),
         ("Призмийн орой, ирмэг, талсыг тоолж, шулуун ба налуу призмийг ялгах.", "Count the vertices, edges and faces of a prism, and tell a right prism from an oblique one."),
         ("Суурь нь $n$ өнцөгт призм $2n$ орой, $3n$ ирмэг, $n + 2$ талстай.", "A prism on an $n$-sided base has $2n$ vertices, $3n$ edges and $n + 2$ faces."))


@A.kind("figure", 1, [(5, 3, 5), (3, 5, 5), (6, 3, 5)])
def _(k, a, h):
    pts, faces = prism3(k, a, h)
    g = GON[k]
    return P(f"Зурагт {g[0]} суурьтай шулуун призм өгөв. $AA_1$ хажуу ирмэгт перпендикуляр хэдэн ирмэг байгаа вэ? Солбисон ирмэгүүдийг бас тооцоорой.",
             f"The figure shows a right prism whose base is a {g[1]}. How many edges are perpendicular to the lateral edge $AA_1$? Count skew edges as well.",
             n(2 * k), [(n(4), "example", ("Энэ нь $A$ ба $A_1$ оройгоос гарсан ирмэгүүд. Солбисон ирмэгүүдийг орхижээ.", "Those are only the edges from $A$ and $A_1$. The skew ones are missing.")), (n(k), "one-base", ("Нэг суурийн ирмэгүүдийг л тооложээ.", "Only the edges of one base were counted.")), (n(3 * k - 1), "example", ("Бусад хажуу ирмэг $AA_1$-тэй параллель, перпендикуляр биш.", "The other lateral edges are parallel to $AA_1$, not perpendicular to it.")), (n(k - 1), "example", ("Энэ нь $AA_1$-тэй параллель ирмэгийн тоо.", "That is the number of edges parallel to $AA_1$."))],
             (f"$AA_1$ суурийн хавтгайд перпендикуляр тул сууриудын бүх ирмэгт перпендикуляр: ${k} + {k} = {2*k}$. Бусад хажуу ирмэг $AA_1$-тэй параллель.", f"$AA_1$ is perpendicular to the planes of the bases, so it is perpendicular to every edge of both bases: ${k} + {k} = {2*k}$. The other lateral edges are parallel to $AA_1$."),
             ("Хавтгайд перпендикуляр шулуун тэр хавтгайн бүх шулуунд перпендикуляр.", "A line perpendicular to a plane is perpendicular to every line in it."), [f"Eq({len({frozenset((f[i], f[i-1])) for f in faces for i in range(len(f)) if pts[f[i]][2] == pts[f[i-1]][2]})}, {2*k})"],
             fig=poly3_fig(pts, faces, letters=L("Aa"), extra=[seg("A", "a", color="accent")], height=190))


@A.kind("find-the-mistake", 1, [10, 9, 14])
def _(f):
    k = f - 2
    return P(f"Призм ${f}$ талстай. Бат «Суурь нь ${f}$ өнцөгт, тэгэхээр $3 \\cdot {f} = {3*f}$ ирмэгтэй» гэж бодов. Алдааг засаж, ирмэгийн тоог олоорой.",
             f"A prism has ${f}$ faces. Bat says, “The base has ${f}$ sides, so there are $3 \\cdot {f} = {3*f}$ edges.” Correct the mistake and find the number of edges.",
             n(3 * k), [(n(3 * f), "student"), (n(3 * (f - 1)), "one-base", ("Нэг суурийг л хассан байна. Призм хоёр суурьтай.", "Only one base was taken away. A prism has two.")), (n(2 * k), "example", ("Энэ нь оройн тоо.", "That is the number of vertices.")), (n(k), "example", ("Энэ нь суурийн талын тоо.", "That is the number of sides of the base."))],
             (f"${f}$ талсын хоёр нь суурь тул хажуу талс ${f} - 2 = {k}$. Суурь нь ${k}$ талтай, ирмэг $3 \\cdot {k} = {3*k}$.", f"Two of the ${f}$ faces are bases, so there are ${f} - 2 = {k}$ lateral faces. The base has ${k}$ sides and there are $3 \\cdot {k} = {3*k}$ edges."),
             ("Хажуу талсын тоо суурийн талын тоотой тэнцүү.", "The number of lateral faces equals the number of sides of the base."), [f"Eq(3*solve(n+2-{f}, n)[0], {3*k})"])


@A.kind("reverse", 2, [6, 9, 11])
def _(k):
    t = 6 * k + 2
    return P(f"Призмийн орой, ирмэг, талсын тоог нэмэхэд ${t}$ гарчээ. Суурь нь хэдэн талтай вэ?", f"The numbers of vertices, edges and faces of a prism add up to ${t}$. How many sides does the base have?",
             n(k), [(n(2 * k), "example", ("Энэ нь оройн тоо.", "That is the number of vertices.")), (n(k + 2), "example", ("Энэ нь талсын тоо.", "That is the number of faces.")), (n(3 * k), "example", ("Энэ нь ирмэгийн тоо.", "That is the number of edges."))],
             (f"$2n + 3n + (n + 2) = 6n + 2 = {t}$, $6n = {t-2}$, $n = {k}$.",) * 2,
             ("Гурван тоог суурийн талын тоо $n$-ээр илэрхийлээд нэмээрэй.", "Write all three numbers in terms of $n$, the number of sides of the base, and add."), [f"Eq(2*{k}+3*{k}+({k}+2), {t})"])


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, hint = [
        ("Призмийн нэг хажуу талс нь тэгш өнцөгт бол призм шулуун байна.", "If one lateral face of a prism is a rectangle, then the prism is a right prism.", 1,
         ("Энэ талсын дагуу налсан призмийн нэг талс тэгш өнцөгт хэвээр байж болно. Шулуун призмд бүх хажуу талс тэгш өнцөгт. Иймд заримдаа үнэн.", "A prism can lean so that one lateral face is still a rectangle. In a right prism every lateral face is a rectangle. So it is sometimes true."),
         ("Хайрцгийг нэг хажуу талсынх нь дагуу налуулаад талс бүрийг хараарай.", "Tilt a box along one of its lateral faces and look at each face.")),
        ("Призмийн зэргэлдээ хоёр хажуу талс нь тэгш өнцөгт бол призм шулуун байна.", "If two neighbouring lateral faces of a prism are rectangles, then the prism is a right prism.", 0,
         ("Хоёр талсын ерөнхий хажуу ирмэг суурийн огтлолцсон хоёр ирмэгт перпендикуляр. Иймд суурийн хавтгайд перпендикуляр, призм үргэлж шулуун.", "The edge the two faces share is perpendicular to two base edges that meet. So it is perpendicular to the plane of the base, and the prism is always a right prism."),
         ("Хоёр талсын ерөнхий ирмэг суурийн ямар хоёр ирмэгт перпендикуляр вэ?", "To which two edges of the base is the shared edge perpendicular?")),
        ("Налуу призмийн өндөр хажуу ирмэгтэй нь тэнцүү.", "In an oblique prism the height equals a lateral edge.", 2,
         ("Налуу призмийн хажуу ирмэг нь налуу хэрчим, өндөр нь перпендикуляр. Перпендикуляр нь налуугаасаа богино тул хэзээ ч тэнцэхгүй.", "The lateral edge of an oblique prism is a slanted segment and the height is a perpendicular. A perpendicular is shorter than a slanted segment, so they are never equal."),
         ("Нэг цэгээс хавтгай хүртэлх перпендикуляр ба налуу хэрчмийн аль нь богино вэ?", "Which is shorter, the perpendicular from a point to a plane or a slanted segment?"))][i]
    return P(f"«{mn}» Энэ дүгнэлт хэзээ үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн үгийн нэгээр хариулаарай.", f"“{en}” When is this true? Answer with always, sometimes or never.",
             WORDS[k], [*((w, "example") for j, w in enumerate(WORDS) if j != k), (("зөвхөн суурь нь гурвалжин үед", "only when the base is a triangle"), "example", ("Суурийн талын тоо энд нөлөөгүй.", "The number of sides of the base does not matter here."))],
             why, hint, None)


@A.kind("multi-step", 3, [(("$12$ таван өнцөгт, $20$ зургаан өнцөгт", "$12$ pentagons and $20$ hexagons"), (12, 5, 20, 6)), (("$8$ гурвалжин, $6$ дөрвөн өнцөгт", "$8$ triangles and $6$ quadrilaterals"), (8, 3, 6, 4)), (("$8$ гурвалжин, $18$ дөрвөн өнцөгт", "$8$ triangles and $18$ quadrilaterals"), (8, 3, 18, 4))])
def _(t, d):
    a, p, b, q = d
    f, e = a + b, (a * p + b * q) // 2
    v = e - f + 2
    return P(f"Гүдгэр олон талст {t[0]} талстай, өөр талсгүй. Эйлерийн $V - E + F = 2$ томьёогоор оройн тоо $V$-г олоорой. $E$ нь ирмэгийн, $F$ нь талсын тоо.",
             f"A convex polyhedron has {t[1]} as faces and no others. Use Euler's formula $V - E + F = 2$ to find the number of vertices $V$. Here $E$ is the number of edges and $F$ the number of faces.",
             n(v), [(n(2 * e - f + 2), "example", ("Ирмэг бүрийг хоёр талсын аль алинд нь тооцжээ. Нэг ирмэг хоёр талсад хамаарна.", "Every edge was counted twice. One edge belongs to two faces.")), (n(e), "example", ("Энэ нь ирмэгийн тоо.", "That is the number of edges.")), (n(e + 2 - f - 4), "example", ("$2$-ыг нэмэхийн оронд хасжээ.", "The $2$ was subtracted instead of added.")), (n(f), "example", ("Энэ нь талсын тоо.", "That is the number of faces."))],
             (f"$F = {a} + {b} = {f}$. Талсуудын бүх талыг тоолбол ирмэг бүр хоёр удаа орно: $E = {F(f'{a} \\cdot {p} + {b} \\cdot {q}', 2)} = {e}$. $V = 2 + {e} - {f} = {v}$.", f"$F = {a} + {b} = {f}$. Counting the sides of all the faces counts every edge twice: $E = {F(f'{a} \\cdot {p} + {b} \\cdot {q}', 2)} = {e}$. $V = 2 + {e} - {f} = {v}$."),
             ("Нэг ирмэг дээр хэдэн талс нийлдэг вэ?", "How many faces meet at one edge?"), [f"Eq({v} - Rational({a*p+b*q}, 2) + {f}, 2)"])


@A.kind("figure", 3, [4, 3, 6])
def _(k):
    g = GON[k]
    name = ("Кубын", "a cube") if k == 4 else (f"Суурь нь {g[0]} призмийн", f"a prism whose base is a {g[1]}")
    return P(f"{name[0]} нэг оройг зурагт үзүүлснээр хавтгайгаар таслав. Бүх оройг ингэж тасална. Огтлолууд хоорондоо хүрэлцэхгүй. Үлдсэн биет хэдэн ирмэгтэй вэ?",
             f"One corner of {name[1]} is cut off by a plane, as in the figure. Every corner is cut off in this way, and the cuts do not touch each other. How many edges does the solid that is left have?",
             n(9 * k), [(n(3 * k + 3), "example", ("Зөвхөн нэг оройг тасалсан үеийн тоо.", "That is the number after only one cut.")), (n(6 * k), "example", ("Зөвхөн шинэ гурвалжнуудын талыг тооложээ. Анхны ирмэг бүрийн дунд хэсэг үлдсэн.", "Only the sides of the new triangles were counted. The middle part of every old edge is still there.")), (n(3 * k), "example", ("Энэ нь таслахаас өмнөх ирмэгийн тоо.", "That is the number of edges before the cuts.")), (n(5 * k), "example", ("Орой бүр дээр нэг биш, гурван шинэ ирмэг гарна.", "Each corner gives three new edges, not one."))],
             (f"Анх $3 \\cdot {k} = {3*k}$ ирмэг, $2 \\cdot {k} = {2*k}$ оройтой. Огтлол бүр гурвалжин буюу $3$ шинэ ирмэг нэмнэ. ${3*k} + 3 \\cdot {2*k} = {9*k}$.", f"At first there are $3 \\cdot {k} = {3*k}$ edges and $2 \\cdot {k} = {2*k}$ corners. Every cut is a triangle and adds $3$ new edges. ${3*k} + 3 \\cdot {2*k} = {9*k}$."),
             ("Анхны ирмэгүүд богиносох боловч алга болохгүй.", "The old edges get shorter, but none of them disappears."), [f"Eq(2*(2*{k})*3 / 2 + 3*{k}, {9*k})", f"Eq(3*(2*{k}) - {9*k} + ({k}+2+2*{k}), 2)"], fig=cut_corner(k))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Налуу призм ба жинхэнэ өндөр", "Oblique prisms and the true height"),
         ("Дээд оройгоос суурийн хавтгайд перпендикуляр буулгаад тэгш өнцөгт гурвалжинг олоорой.", "Drop a perpendicular from an upper vertex to the plane of the base and find the right triangle."),
         ("Налуу призмийн өндөр, хажуу гадаргуу, эзэлхүүнийг олох.", "Find the height, the lateral surface and the volume of an oblique prism."),
         ("Хажуу ирмэг $l$ суурийн хавтгайтай $\\theta$ өнцөг үүсгэвэл өндөр нь $h = l \\sin\\theta$, эзэлхүүн нь $V = B \\cdot h$. $B$ нь суурийн талбай.", "If a lateral edge $l$ makes the angle $\\theta$ with the plane of the base, the height is $h = l \\sin\\theta$ and the volume is $V = B \\cdot h$, where $B$ is the area of the base."))
TRIG = {30: ("\\frac{1}{2}", "\\frac{\\sqrt{3}}{2}", Q(1, 4), Q(3, 4)), 45: ("\\frac{\\sqrt{2}}{2}", "\\frac{\\sqrt{2}}{2}", Q(1, 2), Q(1, 2)), 60: ("\\frac{\\sqrt{3}}{2}", "\\frac{1}{2}", Q(3, 4), Q(1, 4))}


def rs(k, sq):
    """k * sqrt(sq) for a rational sq, printed."""
    sq = Q(sq)
    return sr(Q(k) / sq.q, sq.p * sq.q)


@B.kind("figure", 1, [(10, 30), (8, 45), (12, 60)])
def _(l, t):
    si, co, s2, c2 = TRIG[t]
    x, h = l * sin(radians(t)), l * cos(radians(t))
    pts, faces = slid([(0, 0), (9, 0), (3, 6)], (x * cos(.35), x * sin(.35), h))
    pts["H"] = (x * cos(.35), x * sin(.35), 0)
    same(sum((p - q) ** 2 for p, q in zip(pts["A"], pts["a"])) ** .5, l)
    wrong = [(f"${rs(l, s2)}$", "example", ("Синусыг авчээ. Өгсөн өнцөг өндөртэй үүсгэсэн өнцөг тул өндөр нь түүний хувьд налсан катет.", "The sine was used. The angle is given with the height, so the height is the leg next to it.")), (n(l), "edge-as-height"), (n(Q(l, 2)), "example", ("Өндөр нь хажуу ирмэгийн хагас гэж үзжээ. Энэ өнцгийн косинус $\\frac{1}{2}$ биш.", "The height was taken as half of the edge. The cosine of this angle is not $\\frac{1}{2}$.")), (f"${rs(2*l, c2)}$", "example", ("Косинусын хуваарийг мартжээ.", "The denominator of the cosine was forgotten.")), (f"${rs(l, 3)}$", "example", ("Тангенсыг авчээ. $AA_1$ нь гипотенуз.", "The tangent was used. $AA_1$ is the hypotenuse."))]
    if t == 45:
        wrong = [wrong[1], wrong[2], wrong[3]]
    if t == 60:
        wrong = [wrong[0], wrong[1], wrong[4]]
    return P(f"Зурагт налуу призм, түүний $A_1H$ өндрийг үзүүлэв. $AA_1 = {l}$ бөгөөд $AA_1$ ирмэг $A_1H$ өндөртэй ${t}^\\circ$ өнцөг үүсгэнэ. $A_1H$ өндрийг олоорой.",
             f"The figure shows an oblique prism and its height $A_1H$. $AA_1 = {l}$, and the edge $AA_1$ makes an angle of ${t}^\\circ$ with the height $A_1H$. Find the height $A_1H$.",
             f"${rs(l, c2)}$", wrong,
             (f"$AHA_1$ гурвалжны $H$ өнцөг тэгш. $A_1H = AA_1 \\cdot \\cos {t}^\\circ = {l} \\cdot {co} = {rs(l, c2)}$.", f"Triangle $AHA_1$ has a right angle at $H$. $A_1H = AA_1 \\cdot \\cos {t}^\\circ = {l} \\cdot {co} = {rs(l, c2)}$."),
             ("Өгсөн өнцөг $A_1$ орой дээр байна. Түүний налсан катет аль нь вэ?", "The given angle is at $A_1$. Which leg is next to it?"), [f"Eq({l}*cos({t}*pi/180), {l}*sqrt({S(c2)}))"],
             fig=poly3_fig(pts, faces, letters=L("ABCabcH"), extra=[seg("a", "H", dashed=True, color="accent"), seg("A", "H", dashed=True), ang("H", "a", "A", right=True), ang("a", "A", "H", f"{t}°" if t < 60 else "")], height=210))


@B.kind("modelling", 1, [(8, 6, 10), (12, 5, 13), (12, 9, 15)])
def _(h, d, l):
    assert h * h + d * d == l * l
    w, b = 21, 15
    f = beside(poly3_fig(*slid([(0, 0), (w, 0), (w, b), (0, b)], (0, 0, h)), labels={("A", "a"): str(h) + "\u00a0"}), poly3_fig(*slid([(0, 0), (w, 0), (w, b), (0, b)], (d, 0, h))), 6)
    return P(f"Ширээн дээр ижил цаасны овоолго босоо байна. Өндөр нь ${h}$ см. Хажуу тийш нь жигд түлхэхэд зурагт үзүүлснээр дээд хуудас нь ${d}$ см гулсжээ. Овоолгын хажуу ирмэг хэдэн см-ээр уртассан бэ?",
             f"A pile of equal sheets of paper stands upright on a table. It is ${h}$ cm high. It is pushed evenly to one side, as in the figure, so that the top sheet slides ${d}$ cm. By how many centimetres did the lateral edge of the pile get longer?",
             u(l - h, "см"), [(u(l, "см"), "halfway", ("Энэ нь шинэ ирмэгийн урт. Хэдэн см-ээр уртассаныг асуусан.", "That is the new length of the edge. The question asks how much longer it is.")), (u(d, "см"), "example", ("Энэ нь гулссан зай.", "That is how far the top sheet slid.")), (u(0, "см"), "example", ("Овоолгын өндөр хэвээр ч хажуу ирмэг нь одоо налуу хэрчим.", "The height of the pile stays, but the lateral edge is now a slanted segment.")), (u(l + d - h, "см"), "example", ("Гулссан зайг давхар нэмжээ.", "The slide was added once more."))],
             (f"Өндөр ${h}$ хэвээр. Шинэ ирмэг $\\sqrt{{{h}^2 + {d}^2}} = {l}$ см. ${l} - {h} = {l-h}$ см.", f"The height is still ${h}$. The new edge is $\\sqrt{{{h}^2 + {d}^2}} = {l}$ cm. ${l} - {h} = {l-h}$ cm."),
             ("Хуудасны тоо өөрчлөгдөөгүй тул өндөр нь өөрчлөгдөхгүй.", "The number of sheets is the same, so the height does not change."), [f"Eq({D((0, 0, 0), (d, 0, h))} - {h}, {l-h})"], fig=f)


@B.kind("reverse", 2, [(24, 10, 120, 1, 30), (18, 10, 90, 3, 60), (15, 8, 60, 2, 45)])
def _(b, l, v, m, t):
    h, wr = Q(v, b), {30: "\\frac{1}{2}", 60: "\\frac{\\sqrt{3}}{2}", 45: "\\frac{\\sqrt{2}}{2}"}[t]
    gen = (f"Энэ өнцгийн синус ${wr}$ биш.", f"The sine of this angle is not ${wr}$.")
    opts = [(f"${x}^\\circ$", "example", ("Косинусыг авчээ. Өндөр нь өнцгийн эсрэг катет.", "The cosine was used. The height is the leg opposite the angle.") if x + t == 90 else gen) for x in (30, 60, 45) if x != t]
    return P(f"Налуу призмийн суурийн талбай ${b}$ см², хажуу ирмэг ${l}$ см, эзэлхүүн ${sr(v, m)}$ см³. Хажуу ирмэг суурийн хавтгайтай хэдэн градусын өнцөг үүсгэх вэ?",
             f"An oblique prism has base area ${b}$ cm², lateral edge ${l}$ cm and volume ${sr(v, m)}$ cm³. How many degrees is the angle between a lateral edge and the plane of the base?",
             f"${t}^\\circ$", [*opts, ("$90^\\circ$", "edge-as-height", (f"Тэгвэл эзэлхүүн нь ${b} \\cdot {l} = {b*l}$ см³ болно.", f"Then the volume would be ${b} \\cdot {l} = {b*l}$ cm³."))],
             (f"$h = {sr(v, m)} : {b} = {sr(h, m)}$ см. $\\sin\\theta = \\frac{{h}}{{l}} = {F(sr(h, m), l)} = {wr}$ тул $\\theta = {t}^\\circ$.", f"$h = {sr(v, m)} : {b} = {sr(h, m)}$ cm. $\\sin\\theta = \\frac{{h}}{{l}} = {F(sr(h, m), l)} = {wr}$, so $\\theta = {t}^\\circ$."),
             ("Эхлээд эзэлхүүнээс жинхэнэ өндрийг олоорой.", "Find the true height from the volume first."), [f"Eq({b}*{l}*sin({t}*pi/180), {v}*sqrt({m}))"])


@B.kind("compare", 2, [("0.8", 80, "0.6", 60), ("0.6", 60, "0.8", 80), ("0.96", 96, "0.28", 28)])
def _(s, p, c, q):
    assert p * p + q * q == 10000
    f = lambda v: f"${v}\\%$"
    return P(f"Шулуун призмийг налуулав. Суурь нь ч, хажуу ирмэгийн урт нь ч өөрчлөгдөөгүй. Одоо хажуу ирмэг суурийн хавтгайтай $\\theta$ өнцөг үүсгэнэ, $\\sin\\theta = {s}$. Призмийн эзэлхүүн хэдэн хувиар багассан бэ?",
             f"A right prism is tilted without changing its base or the length of its lateral edges. Now a lateral edge makes an angle $\\theta$ with the plane of the base, and $\\sin\\theta = {s}$. By what percent has the volume decreased?",
             f(100 - p), [(f(p), "example", ("Энэ нь үлдсэн эзэлхүүний хувь. Хэдэн хувиар багассаныг асуусан.", "That is the percent that is left. The question asks for the decrease.")), (f(0), "edge-as-height", ("Эзэлхүүн хэвээр байхын тулд өндөр нь хэвээр байх ёстой. Энд хажуу ирмэгийн урт хэвээр, өндөр нь багассан.", "The volume stays the same only if the height does. Here the lateral edge keeps its length and the height gets smaller.")), (f(100 - q), "example", ("Синусын оронд косинусыг авчээ.", "The cosine was used in place of the sine.")), (f(p // 2), "example", ("Үлдсэн эзэлхүүний хагас. Ийм харьцаа энд гарахгүй.", "That is half of the volume that is left. No such ratio appears here."))],
             (f"Шулуун байхад өндөр нь $l$, одоо $l \\sin\\theta = {s}l$. Суурь хэвээр тул эзэлхүүн анхныхаа ${p}\\%$ болжээ. $100\\% - {p}\\% = {100-p}\\%$.", f"The height was $l$ and now it is $l \\sin\\theta = {s}l$. The base is the same, so the volume is ${p}\\%$ of the old one. $100\\% - {p}\\% = {100-p}\\%$."),
             ("Суурь хэвээр бол эзэлхүүний харьцаа өндрийн харьцаатай тэнцүү.", "With the same base, the volumes are in the ratio of the heights."), [f"Eq(100 - 100*{S(Q(p, 100))}, {100-p})"])


@B.kind("find-the-mistake", 3, [(4, 5, 8, 30), (10, 6, 4, 30), (4, 5, 6, 60)])
def _(a, b, l, t):
    si, co, s2, c2 = TRIG[t]
    per = 2 * (a + b)
    rect, k = b * l, sr(1, s2 * 4)
    par2 = Q(a * l, 2)  # times sqrt(4 s2)
    tot = lambda r, p: f"${rat(r + p)}$" if t == 30 else f"${rat(r)} + {sr(p, 3)}$"
    pts, faces = slid([(0, 0), (b, 0), (b, a), (0, a)], (0, l * cos(radians(t)), l * sin(radians(t))))
    return P(f"Зурагт тэгш өнцөгт суурьтай налуу призм өгөв. $AB = {b}$, $AD = {a}$, $AA_1 = {l}$, $\\angle A_1AD = {t}^\\circ$, $AA_1 \\perp AB$. Номин хажуу гадаргуугийн талбайг ${per} \\cdot {l} = {per*l}$ гэж бодов. Алдааг засаж, зөв талбайг олоорой." + (" Хариуг $m + k\\sqrt{3}$ хэлбэрээр бичээрэй. Энд $m$, $k$ нь бүхэл тоо." if t == 60 else ""),
             f"The figure shows an oblique prism with a rectangular base. $AB = {b}$, $AD = {a}$, $AA_1 = {l}$, $\\angle A_1AD = {t}^\\circ$ and $AA_1 \\perp AB$. Nomin found the area of the lateral surface as ${per} \\cdot {l} = {per*l}$. Correct the mistake and find the right area." + (" Write it in the form $m + k\\sqrt{3}$, where $m$ and $k$ are integers." if t == 60 else ""),
             tot(2 * rect, 2 * par2), [(n(per * l), "student"), (tot(rect, par2), "one-base", ("Хажуу талс дөрөв байна. Зөвхөн хоёрыг нь тооцжээ.", "There are four lateral faces. Only two were counted.")), (n(Q(per * l, 2)) if t == 30 else s_(Q(per * l, 2), 3), "example", ("Периметрийг өндрөөр үржүүлжээ. $AB$-г агуулсан талс тэгш өнцөгт тул түүний талбай багасахгүй.", "The perimeter was multiplied by the height. The faces that contain $AB$ are rectangles, and their area does not get smaller.")), (tot(2 * rect + 2 * a * b, 2 * par2), "example", ("Сууриудыг бас нэмжээ. Зөвхөн хажуу гадаргууг асуусан.", "The bases were added too. The question asks only for the lateral surface."))],
             (f"$ABB_1A_1$ нь тэгш өнцөгт: ${b} \\cdot {l} = {rect}$. $ADD_1A_1$ нь параллелограмм: ${a} \\cdot {l} \\cdot \\sin {t}^\\circ = {sr(par2, s2*4)}$. Нийт $2 \\cdot {rect} + 2 \\cdot {sr(par2, s2*4)} = {tot(2*rect, 2*par2).strip('$')}$.", f"$ABB_1A_1$ is a rectangle: ${b} \\cdot {l} = {rect}$. $ADD_1A_1$ is a parallelogram: ${a} \\cdot {l} \\cdot \\sin {t}^\\circ = {sr(par2, s2*4)}$. In all $2 \\cdot {rect} + 2 \\cdot {sr(par2, s2*4)} = {tot(2*rect, 2*par2).strip('$')}$."),
             ("Талс бүрийн талбайг тусад нь олоорой. Аль талс нь тэгш өнцөгт вэ?", "Find the area of each face separately. Which faces are rectangles?"), [f"Eq(2*{b}*{l} + 2*{a}*{l}*sin({t}*pi/180), {2*rect} + {S(2*par2)}*sqrt({S(s2*4)}))"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcd"), height=190))


PSI = -0.35  # turns the base so that no two edges fall on each other


@B.kind("multi-step", 3, [(6, 60), (4, 30), (2, 45)])
def _(a, t):
    # A1 stands above M, the middle of BC
    am2 = Q(3 * a * a, 4)
    h2 = am2 * {60: 3, 30: Q(1, 3), 45: 1}[t]
    vv = Q(3, 16) * a ** 4 * h2  # the volume squared
    k = {60: Q(3, 8), 30: Q(1, 8), 45: Q(3, 8)}[t] * a ** 3
    m = {60: 3, 30: 3, 45: 1}[t]
    assert k * k * m == vv, (k, m, vv)
    H = float(h2) ** .5
    ht = sqrt(3) / 2 * a
    A_, B_, C_ = (0, 0), (ht * cos(PSI) + a / 2 * sin(PSI), ht * sin(PSI) - a / 2 * cos(PSI)), (ht * cos(PSI) - a / 2 * sin(PSI), ht * sin(PSI) + a / 2 * cos(PSI))
    M = tuple((p + q) / 2 for p, q in zip(B_, C_))
    pts, faces = slid([A_, B_, C_], (*M, H))
    pts["M"] = (*M, 0)
    same((B_[0] - C_[0]) ** 2 + (B_[1] - C_[1]) ** 2, a * a), same(B_[0] ** 2 + B_[1] ** 2, a * a)
    hs = rs(1, h2)
    tn = {60: "\\sqrt{3}", 30: "\\frac{\\sqrt{3}}{3}", 45: "1"}[t]
    base = sr(Q(a * a, 4), 3)
    # the lateral edge in place of the height: AA1 = AM / cos t
    l2 = am2 + h2
    ew = f"${rs(Q(a*a, 4), 3*l2)}$"
    return P(f"Налуу призмийн суурь $ABC$ нь ${a}$ талтай адил талт гурвалжин. $A_1$ оройгоос суурьт буулгасан перпендикуляр $BC$ талын дундаж $M$ цэгт бууна. $AA_1$ ирмэг суурийн хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. Призмийн эзэлхүүнийг олоорой." + (f" {RAD[0]}" if m > 1 else ""),
             f"The base $ABC$ of an oblique prism is an equilateral triangle with side ${a}$. The perpendicular from the vertex $A_1$ to the base meets it at $M$, the midpoint of $BC$. The edge $AA_1$ makes an angle of ${t}^\\circ$ with the plane of the base. Find the volume of the prism." + (f" {RAD[1]}" if m > 1 else ""),
             s_(k, m), [(ew, "edge-as-height"), (s_(k / 3, m), "example", ("$\\frac{1}{3}$-ээр үржүүлжээ. Энэ нь пирамид биш, призм.", "It was multiplied by $\\frac{1}{3}$. This is a prism, not a pyramid.")), (s_(2 * k, m), "no-half"), *([(s_(3 * k, m), "example", ("Тангенсыг урвуугаар нь авчээ. $h = AM \\cdot \\text{tg}\\,30^\\circ$.", "The tangent was used upside down. $h = AM \\cdot \\text{tan}\\,30^\\circ$."))] if t == 30 else [])],
             (f"$AM = {sr(Q(a, 2), 3)}$ тул $h = A_1M = AM \\cdot \\text{{tg}}\\,{t}^\\circ = {sr(Q(a, 2), 3)} \\cdot {tn} = {hs}$. Суурийн талбай ${F(f'{a}^2 \\sqrt{{3}}', 4)} = {base}$. $V = {base} \\cdot {hs} = {sr(k, m)}$.", f"$AM = {sr(Q(a, 2), 3)}$, so $h = A_1M = AM \\cdot \\text{{tan}}\\,{t}^\\circ = {sr(Q(a, 2), 3)} \\cdot {tn} = {hs}$. The base area is ${F(f'{a}^2 \\sqrt{{3}}', 4)} = {base}$. $V = {base} \\cdot {hs} = {sr(k, m)}$."),
             ("$AM$ нь $AA_1$-ийн суурь дээрх проекц. $AMA_1$ гурвалжныг хараарай.", "$AM$ is the projection of $AA_1$ on the base. Look at triangle $AMA_1$."), [f"Eq(sqrt(3)/4*{a}**2 * sqrt({a}**2-Rational({a},2)**2)*tan({t}*pi/180), {S(k)}*sqrt({m}))"],
             fig=poly3_fig(pts, faces, letters=L("ABCabcM"), extra=[seg("a", "M", dashed=True, color="accent"), seg("A", "M", dashed=True, color="accent"), ang("M", "a", "A", right=True), ang("A", "M", "a", f"{t}°")], height=220))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Кубын хоёр диагональ", "The two diagonals of a cube"),
         ("Хэрчим талс дээр хэвтэж байна уу, кубын дотуур явж байна уу гэдгийг эхэлж хараарай.", "See first whether the segment lies on a face or runs through the inside."),
         ("Кубын талсын ба огторгуйн диагоналийг ирмэгээр нь, ирмэгийг диагоналиар нь олох.", "Find the diagonals of a cube from its edge, and the edge from a diagonal."),
         ("$a$ ирмэгтэй кубын талсын диагональ $a\\sqrt{2}$, огторгуйн диагональ $a\\sqrt{3}$.", "A cube with edge $a$ has face diagonals $a\\sqrt{2}$ and space diagonals $a\\sqrt{3}$."))


@C.kind("figure", 1, [(5, "eq2"), (4, "eq3"), (3, "gt")])
def _(a, w):
    pts, _f = box3(a, a, a)
    ps = list(pts.values())
    d2 = [sum((x - y) ** 2 for x, y in zip(p, q)) for i, p in enumerate(ps) for q in ps[:i]]
    q = {"eq2": 2, "eq3": 3, "gt": 0}[w]
    k = sum(1 for d in d2 if (d == q * a * a if q else d > a * a))
    cond = (f"яг ${sr(a, q)}$ урттай", f"have length exactly ${sr(a, q)}$") if q else (f"{W(a, 'abl')} урт", f"are longer than ${a}$")
    wrong = {"eq2": [(n(6), "example", ("Талс бүр дээр нэг биш, хоёр диагональ бий.", "Each face has two diagonals, not one.")), (n(4), "example", ("Энэ нь огторгуйн диагоналийн тоо.", "That is the number of space diagonals.")), (n(24), "example", ("Хэрчим бүрийг хоёр төгсгөлөөс нь тоолжээ.", "Each segment was counted from both of its ends."))],
             "eq3": [(n(12), "example", ("Энэ нь талсын диагоналийн тоо.", "That is the number of face diagonals.")), (n(8), "example", ("Хэрчим бүрийг хоёр төгсгөлөөс нь тоолжээ.", "Each segment was counted from both of its ends.")), (n(6), "example", ("Талс бүрд нэг гэж тоолжээ. Энэ хэрчим талс дээр хэвтэхгүй.", "One was counted for each face. These segments do not lie on the faces."))],
             "gt": [(n(12), "example", ("Зөвхөн талсын диагоналийг тоолжээ.", "Only the face diagonals were counted.")), (n(4), "example", ("Зөвхөн огторгуйн диагоналийг тоолжээ.", "Only the space diagonals were counted.")), (n(28), "example", ("Ирмэгүүдийг бас оруулжээ. Ирмэг өгсөн тооноос их биш, тэнцүү.", "The edges were counted too. An edge is equal to the given number, not longer."))]}[w]
    why = {"eq2": (f"${sr(a, 2)} = {a} \\cdot \\sqrt{{2}}$ нь талсын диагональ. $6$ талс тус бүр $2$ диагональтай: $6 \\cdot 2 = 12$.", f"${sr(a, 2)} = {a} \\cdot \\sqrt{{2}}$ is a face diagonal. Each of the $6$ faces has $2$ of them: $6 \\cdot 2 = 12$."),
           "eq3": (f"${sr(a, 3)} = {a} \\cdot \\sqrt{{3}}$ нь огторгуйн диагональ. $8$ орой эсрэг оройтойгоо хосолно: $8 : 2 = 4$.", f"${sr(a, 3)} = {a} \\cdot \\sqrt{{3}}$ is a space diagonal. The $8$ vertices pair up with their opposites: $8 : 2 = 4$."),
           "gt": ("Ирмэгээс урт хэрчим бол $12$ талсын диагональ ба $4$ огторгуйн диагональ. $12 + 4 = 16$.", "The segments longer than an edge are the $12$ face diagonals and the $4$ space diagonals. $12 + 4 = 16$.")}[w]
    return P(f"Кубын ирмэг ${a}$. Кубын хоёр оройг холбосон бүх хэрчмийн хэд нь {cond[0]} вэ?",
             f"A cube has edge ${a}$. Of all the segments that join two vertices of the cube, how many {cond[1]}?",
             n(k), wrong, why, ("Хоёр оройн хоорондох хэрчим ирмэг, талсын диагональ, огторгуйн диагональ гурвын нэг нь байна.", "A segment between two vertices is an edge, a face diagonal or a space diagonal."), [f"Eq({k}, {d2.count(q*a*a) if q else len(d2) - d2.count(a*a)})", f"Eq({len(d2)}, 8*7/2)"],
             fig=cube_fig3(a, letters="", labels={("A", "B"): str(a)}))


@C.kind("figure", 1, [6, 4, 10])
def _(a):
    k = Q(a * a, 2)
    return P(f"Зурагт ${a}$ ирмэгтэй куб өгөв. $ABC_1$ гурвалжны талбайг олоорой. {RAD[0]}", f"The figure shows a cube with edge ${a}$. Find the area of triangle $ABC_1$. {RAD[1]}",
             s_(k, 2), [(s_(k, 3), "space-diagonal", ("Катетын оронд $AC_1$ гипотенузыг авчээ.", "The hypotenuse $AC_1$ was used in place of a leg.")), (s_(2 * k, 2), "no-half"), (n(k), "example", ("$BC_1$-ийг ирмэгтэй тэнцүү гэж үзжээ. Энэ нь талсын диагональ.", "$BC_1$ was taken equal to an edge. It is a face diagonal."))],
             (f"$AB$ ирмэг $BCC_1B_1$ талст перпендикуляр тул $AB \\perp BC_1$. $BC_1 = {sr(a, 2)}$. Талбай $\\frac{{1}}{{2}} \\cdot {a} \\cdot {sr(a, 2)} = {sr(k, 2)}$.", f"The edge $AB$ is perpendicular to the face $BCC_1B_1$, so $AB \\perp BC_1$. $BC_1 = {sr(a, 2)}$. The area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {sr(a, 2)} = {sr(k, 2)}$."),
             ("Энэ гурвалжны аль өнцөг нь тэгш вэ?", "Which angle of this triangle is a right angle?"), [f"Eq({D((0, 0, 0), (a, 0, 0))}*{D((a, 0, 0), (a, a, a))}/2, {S(k)}*sqrt(2))", f"Eq({D((0, 0, 0), (a, a, a))}**2, {D((0, 0, 0), (a, 0, 0))}**2+{D((a, 0, 0), (a, a, a))}**2)"],
             fig=cube_fig3(a, extra=[seg("A", "c", dashed=True, color="accent"), seg("B", "c", color="accent"), seg("A", "B", color="accent")]))


@C.kind("reverse", 2, [3, 4, 5])
def _(a):
    return P(f"Зурагт үзүүлсэн кубын талсын гурван диагоналиас тогтох $AB_1C$ гурвалжны периметр ${sr(3*a, 2)}$. Кубын эзэлхүүнийг олоорой.", f"Three face diagonals of the cube in the figure form the triangle $AB_1C$. Its perimeter is ${sr(3*a, 2)}$. Find the volume of the cube.",
             n(a ** 3), [(s_(2 * a ** 3, 2), "face-diagonal", ("Гурвалжны талыг кубын ирмэг гэж авчээ. Тэр нь талсын диагональ.", "The side of the triangle was used as the edge of the cube. It is a face diagonal.")), (n(6 * a * a), "area"), (n(a * a), "example", ("Энэ нь нэг талсын талбай.", "That is the area of one face."))],
             (f"Гурван тал тэнцүү тул тал нь ${sr(3*a, 2)} : 3 = {sr(a, 2)}$. Энэ нь $a\\sqrt{{2}}$ тул ирмэг $a = {a}$. $V = {a}^3 = {a**3}$.", f"The three sides are equal, so each is ${sr(3*a, 2)} : 3 = {sr(a, 2)}$. That is $a\\sqrt{{2}}$, so the edge is $a = {a}$. $V = {a}^3 = {a**3}$."),
             ("Гурвалжны гурван тал хоорондоо ямар байна вэ?", "How do the three sides of the triangle compare?"), [f"Eq({D((0, 0, 0), (a, 0, a))}+{D((a, 0, a), (a, a, 0))}+{D((a, a, 0), (0, 0, 0))}, {3*a}*sqrt(2))", f"Eq({a}**3, {a**3})"],
             fig=cube_fig3(a, extra=[seg("A", "b", color="accent"), seg("b", "C", color="accent"), seg("A", "C", color="accent", dashed=True)]))


@C.kind("figure", 2, [4, 6, 10])
def _(a):
    return P(f"Зурагт ${a}$ ирмэгтэй куб өгөв. $K$ цэг $CC_1$ ирмэгийн дундаж. $AK$ хэрчмийн уртыг олоорой.", f"The figure shows a cube with edge ${a}$. $K$ is the midpoint of the edge $CC_1$. Find the length of $AK$.",
             n(Q(3 * a, 2)), [(s_(Q(a, 2), 5), "example", ("Суурийн $AC$ диагоналийн оронд ирмэгийг авчээ.", "An edge was used in place of the diagonal $AC$ of the base.")), (s_(a, 3), "space-diagonal", ("Энэ нь $AC_1$. $K$ нь ирмэгийн дунд байна.", "That is $AC_1$. The point $K$ is in the middle of the edge.")), (n(Q(9 * a * a, 4)), "no-root"), (s_(a, 2), "face-diagonal", ("Энэ нь зөвхөн $AC$.", "That is only $AC$."))],
             (f"$AC = {sr(a, 2)}$, $CK = {a//2}$. $ACK$ гурвалжны $C$ өнцөг тэгш: $AK = \\sqrt{{{2*a*a} + {a*a//4}}} = \\sqrt{{{9*a*a//4}}} = {3*a//2}$.", f"$AC = {sr(a, 2)}$ and $CK = {a//2}$. Triangle $ACK$ has a right angle at $C$: $AK = \\sqrt{{{2*a*a} + {a*a//4}}} = \\sqrt{{{9*a*a//4}}} = {3*a//2}$."),
             ("Эхлээд суурийн $AC$ диагоналийг олоорой.", "Find the diagonal $AC$ of the base first."), [f"Eq({D((0, 0, 0), (a, a, Q(a, 2)))}, {S(Q(3*a, 2))})"],
             fig=cube_fig3(a, more={"K": (a, a, a / 2)}, letters="ABCDabcdK", extra=[seg("A", "K", dashed=True, color="accent"), seg("A", "C", dashed=True)]))


@C.kind("modelling", 2, [6, 5, 8])
def _(a):
    k = int(sqrt(3 * a * a))
    f = int(sqrt(2 * a * a))
    return P(f"Ирмэг нь ${a}$ см куб хайрцагт маш нарийн шулуун саваа хийж таглана. Савааны урт см-ээр бүхэл тоо. Хайрцагт багтах хамгийн урт саваа хэдэн см вэ?", f"A very thin straight stick is put into a cube-shaped box with edge ${a}$ cm and the lid is closed. The length of the stick is a whole number of centimetres. How many centimetres long is the longest stick that fits?",
             u(k, "см"), [(u(f, "см"), "face-diagonal", ("Савааг ёроол дээр нь хэвтүүлжээ. Нэг оройгоос эсрэг орой руу нь хөндий дундуур тавибал илүү урт саваа багтана.", "The stick was laid on the bottom. From one corner to the opposite one through the inside a longer stick fits.")), (u(k + 1, "см"), "example", (f"${(k+1)**2} > {3*a*a}$ тул ийм урт саваа багтахгүй.", f"${(k+1)**2} > {3*a*a}$, so a stick that long does not fit.")), (u(a, "см"), "example", ("Энэ нь зөвхөн ирмэгийн урт.", "That is only the length of an edge.")), (u(3 * a, "см"), "sum-edges")],
             (f"Хамгийн урт шулуун нь огторгуйн диагональ: $\\sqrt{{3 \\cdot {a}^2}} = \\sqrt{{{3*a*a}}}$. ${k}^2 = {k*k} < {3*a*a} < {(k+1)**2} = {k+1}^2$ тул саваа ${k}$ см.", f"The longest straight line is the space diagonal: $\\sqrt{{3 \\cdot {a}^2}} = \\sqrt{{{3*a*a}}}$. ${k}^2 = {k*k} < {3*a*a} < {(k+1)**2} = {k+1}^2$, so the stick is ${k}$ cm."),
             ("Огторгуйн диагоналийн квадратыг олоод бүхэл тоонуудын квадраттай жишээрэй.", "Find the square of the space diagonal and compare it with the squares of whole numbers."), [f"{k}**2 <= 3*{a}**2", f"{k+1}**2 > 3*{a}**2"])


@C.kind("reverse", 2, [7, 5, 9])
def _(a):
    q = a * a
    return P(f"Кубын огторгуйн диагоналийн квадрат талсын диагоналийн квадратаас {W(q, 'ins')} их. Кубын бүтэн гадаргуугийн талбайг олоорой.", f"The square of the space diagonal of a cube is ${q}$ more than the square of its face diagonal. Find the total surface area of the cube.",
             n(6 * q), [(n(q), "example", ("Энэ нь нэг талсын талбай.", "That is the area of one face.")), (n(4 * q), "side-only"), (n(a ** 3), "volume"), (n(3 * q), "example", ("Энэ нь огторгуйн диагоналийн квадрат.", "That is the square of the space diagonal."))],
             (f"$3a^2 - 2a^2 = a^2 = {q}$. Нэг талсын талбай $a^2$ тул $S = 6a^2 = 6 \\cdot {q} = {6*q}$.", f"$3a^2 - 2a^2 = a^2 = {q}$. One face has area $a^2$, so $S = 6a^2 = 6 \\cdot {q} = {6*q}$."),
             ("Хоёр квадратыг ирмэг $a$-гаар илэрхийлээд хасаарай.", "Write both squares in terms of the edge $a$ and subtract."), [f"Eq(6*({D((0, 0, 0), (a, a, a))}**2 - {D((0, 0, 0), (a, a, 0))}**2), {6*q})"])


@C.kind("compare", 3, [("огторгуйн", "space", "S", 3), ("талсын", "face", "V", 2), ("огторгуйн", "space", "V", 3)])
def _(mn, en, w, r):
    key = n(r) if w == "S" else s_(r, r)
    x = ("бүтэн гадаргуугийн талбай", "total surface area") if w == "S" else ("эзэлхүүн", "volume")
    wrong = [(s_(1, r), "example", ("Энэ нь ирмэгийн харьцаа.", "That is the ratio of the edges.")), (s_(r, r) if w == "S" else n(r), "example", ("Энэ нь эзэлхүүний харьцаа.", "That is the ratio of the volumes.") if w == "S" else ("Энэ нь гадаргуугийн талбайн харьцаа.", "That is the ratio of the surface areas.")), (n(r * r) if w == "S" else n(r ** 3), "no-root")]
    if w == "S":
        wrong.append((n(6 * r), "example", ("Талсын тоогоор дахин үржүүлжээ. Хоёр куб хоёулаа $6$ талстай.", "It was multiplied by the number of faces again. Both cubes have $6$ faces.")))
    return P(f"Том кубын ирмэг нь жижиг кубын {mn} диагональтай тэнцүү. Том кубын {x[0]} жижиг кубынхаас хэд дахин их вэ?" + ("" if w == "S" else f" {RAD[0]}"), f"The edge of a large cube is equal to the {en} diagonal of a small cube. How many times the {x[1]} of the small cube is the {x[1]} of the large one?" + ("" if w == "S" else f" {RAD[1]}"),
             key, wrong,
             (f"Жижиг кубын ирмэг $a$ бол томынх $a\\sqrt{{{r}}}$. " + (f"Гадаргуугийн харьцаа $\\frac{{6 \\cdot {r}a^2}}{{6a^2}} = {r}$." if w == "S" else f"Эзэлхүүний харьцаа $\\frac{{(a\\sqrt{{{r}}})^3}}{{a^3}} = {sr(r, r)}$."), f"If the small edge is $a$, the large one is $a\\sqrt{{{r}}}$. " + (f"The ratio of the surfaces is $\\frac{{6 \\cdot {r}a^2}}{{6a^2}} = {r}$." if w == "S" else f"The ratio of the volumes is $\\frac{{(a\\sqrt{{{r}}})^3}}{{a^3}} = {sr(r, r)}$.")),
             ("Жижиг кубын ирмэгийг $a$ гэж тэмдэглээд томынхыг илэрхийлээрэй.", "Call the small edge $a$ and write the large one."), [f"Eq((a*sqrt({r}))**{2 if w == 'S' else 3}/a**{2 if w == 'S' else 3}, {r if w == 'S' else f'{r}*sqrt({r})'})"])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Хайрцгийн диагональ", "The diagonal of a box"),
          ("Хайрцаг гэдэг нь тэгш өнцөгт параллелепипед. Огторгуйн диагоналийн квадрат гурван ирмэгийн квадратын нийлбэртэй тэнцүү.", "A box is a rectangular prism. The square of its space diagonal is the sum of the squares of its three edges."),
          ("Хайрцгийн ирмэг, талсын диагональ, огторгуйн диагоналийг нэгээс нь нөгөөг нь олох.", "Pass between the edges, the face diagonals and the space diagonal of a box."),
          ("$d^2 = a^2 + b^2 + c^2$. Энд $a$, $b$, $c$ нь нэг оройгоос гарсан ирмэгүүд, $d$ нь огторгуйн диагональ.", "$d^2 = a^2 + b^2 + c^2$, where $a$, $b$, $c$ are the edges at one vertex and $d$ is the space diagonal."))


@D_.kind("find-the-mistake", 1, [(2, 6, 9, 11), (6, 6, 7, 11), (8, 9, 12, 17)])
def _(a, b, c, d):
    assert a * a + b * b + c * c == d * d
    q = f"\\sqrt{{{a}^2 + {b}^2 + {c}^2}}"
    return P(f"Наран ${a} \\times {b} \\times {c}$ хайрцгийн огторгуйн диагоналийг ${q} = {a} + {b} + {c} = {a+b+c}$ гэж бодов. Алдааг засаж, диагоналийг олоорой.", f"Naran found the space diagonal of {'an' if a == 8 else 'a'} ${a} \\times {b} \\times {c}$ box as ${q} = {a} + {b} + {c} = {a+b+c}$. Correct the mistake and find the diagonal.",
             n(d), [(n(a + b + c), "student"), (n(d * d), "no-root"), (s_(1, a * a + b * b), "face-diagonal")],
             (f"Нийлбэрийн язгуур нь язгууруудын нийлбэр биш. ${q} = \\sqrt{{{a*a} + {b*b} + {c*c}}} = \\sqrt{{{d*d}}} = {d}$.", f"The root of a sum is not the sum of the roots. ${q} = \\sqrt{{{a*a} + {b*b} + {c*c}}} = \\sqrt{{{d*d}}} = {d}$."),
             ("Эхлээд язгуур доорх нийлбэрийг олоорой.", "Work out the sum under the root first."), [f"Eq({D((0, 0, 0), (a, b, c))}, {d})"])


@D_.kind("reverse", 2, [(5, 1, 12), (8, 2, 15), (9, 3, 12)])
def _(f, k, h):
    assert f * f + h * h == (h + k) ** 2
    pts, faces = box3(4, 3, 7)
    return P(f"Хайрцгийн суурийн диагональ $AC = {f}$. $AC_1$ огторгуйн диагональ өндрөөсөө {W(k, 'ins')} урт. Хайрцгийн өндрийг олоорой. Зураг масштабгүй.", f"The diagonal of the base of a box is $AC = {f}$. The space diagonal $AC_1$ is ${k}$ longer than the height. Find the height of the box. The figure is not to scale.",
             n(h), [(n(h + k), "space-diagonal"), (n(Q(f * f, 2 * k)), "example", (f"$(h + {k})^2$-ийг задлахдаа ${k}^2$ гишүүнийг мартжээ.", f"The term ${k}^2$ was lost in expanding $(h + {k})^2$.")), (n(f * f - k * k), "example", (f"$h$-ийн өмнөх $2 \\cdot {k}$ коэффициентод хуваагаагүй байна.", f"The coefficient $2 \\cdot {k}$ of $h$ was not divided out.")), (n(f + k), "sum-edges")],
             (f"$ACC_1$ гурвалжнаас $h^2 + {f}^2 = (h + {k})^2 = h^2 + {2*k}h + {k*k}$. ${2*k}h = {f*f - k*k}$, $h = {h}$.", f"From triangle $ACC_1$, $h^2 + {f}^2 = (h + {k})^2 = h^2 + {2*k}h + {k*k}$. So ${2*k}h = {f*f - k*k}$ and $h = {h}$."),
             (f"Өндрийг $h$ гэвэл огторгуйн диагональ $h + {k}$ болно.", f"If the height is $h$, the space diagonal is $h + {k}$."), [f"Eq(sqrt({h}**2+{f}**2) - {h}, {k})"],
             fig=poly3_fig(pts, faces, letters=L("ACac"), extra=[seg("A", "C", dashed=True), seg("A", "c", dashed=True, color="accent"), ang("C", "A", "c", right=True)], height=200))


@D_.kind("reverse", 2, [(1, 2, 2, 3, 12), (2, 3, 6, 7, 14), (1, 4, 8, 9, 18)])
def _(p, q, r, m, d):
    k = d // m
    v = p * q * r
    return P(f"Хайрцгийн нэг оройгоос гарсан ирмэгүүдийн харьцаа ${p} : {q} : {r}$, огторгуйн диагональ нь ${d}$. Эзэлхүүнийг олоорой.", f"The edges at one vertex of a box are in the ratio ${p} : {q} : {r}$ and its space diagonal is ${d}$. Find the volume.",
             n(v * k ** 3), [(n(v * k), "example", (f"Харьцааны тоонуудын үржвэрийг {W(k, 'ins')} нэг л удаа үржүүлжээ. Гурван ирмэг гурвуулаа ${k}$ дахин урт.", f"The product of the ratio numbers was multiplied by ${k}$ only once. All three edges are ${k}$ times as long.")), (n(v * k * k), "example", ("Гурван ирмэгийн зөвхөн хоёрыг нь томруулжээ.", "Only two of the three edges were scaled.")), (n(v), "example", ("Харьцааны тоонуудыг шууд ирмэгийн урт гэж авчээ.", "The numbers of the ratio were used as the lengths."))],
             (f"Ирмэгүүд ${'' if p == 1 else p}x$, ${q}x$, ${r}x$. Диагональ $\\sqrt{{{p*p}x^2 + {q*q}x^2 + {r*r}x^2}} = {m}x = {d}$, $x = {k}$. $V = {p*k} \\cdot {q*k} \\cdot {r*k} = {v*k**3}$.", f"The edges are ${'' if p == 1 else p}x$, ${q}x$, ${r}x$. The diagonal is $\\sqrt{{{p*p}x^2 + {q*q}x^2 + {r*r}x^2}} = {m}x = {d}$, so $x = {k}$. $V = {p*k} \\cdot {q*k} \\cdot {r*k} = {v*k**3}$."),
             ("Ирмэгүүдийг нэг хувьсагч $x$-ээр илэрхийлээрэй.", "Write the edges with one variable $x$."), [f"Eq({D((0, 0, 0), (p*k, q*k, r*k))}, {d})", f"Eq({p*k}*{q*k}*{r*k}, {v*k**3})"])


@D_.kind("modelling", 2, [(240, 70, 150, 250), (240, 100, 120, 260), (210, 72, 100, 222)])
def _(h, d, w, t):
    assert h * h + d * d == t * t
    return P("Шүүгээг шалан дээр ар талаар нь хэвтүүлж угсраад, ар талын доод ирмэгийг нь тойруулан эргүүлж босгоно. Зурагт боссон шүүгээний хэмжээг см-ээр өгөв. Босгох үед таазанд тулахгүйн тулд тааз хамгийн багадаа хэдэн см өндөр байх вэ?",
             "A wardrobe is put together lying on its back on the floor and is then turned about its bottom back edge until it stands. The figure gives the measures of the standing wardrobe in centimetres. What is the least height of the ceiling, in centimetres, for the wardrobe to be raised without hitting it?",
             u(t, "см"), [(u(h, "см"), "example", ("Энэ нь боссон шүүгээний өндөр. Босгож байх үед булан нь илүү өндөрт хүрнэ.", "That is the height of the standing wardrobe. While it is turning, its corner goes higher.")), (u(sr(1, t * t + w * w), "см"), "space-diagonal", ("Огторгуйн диагоналийг авчээ. Шүүгээ нэг ирмэгээ тойрон эргэх тул өргөн нь нөлөөлөхгүй.", "The space diagonal was used. The wardrobe turns about an edge, so its width does not matter.")), (u(h + d, "см"), "sum-edges")],
             (f"Эргэх үед хажуу талсын диагональ босоо болох агшин бий. $\\sqrt{{{h}^2 + {d}^2}} = \\sqrt{{{t*t}}} = {t}$ см.", f"At one moment of the turn the diagonal of its side is upright. $\\sqrt{{{h}^2 + {d}^2}} = \\sqrt{{{t*t}}} = {t}$ cm."),
             ("Шүүгээг хажуу талаас нь хараарай. Аль урт нь эргэх үед босоо болох вэ?", "Look at the wardrobe from the side. Which length becomes upright as it turns?"), [f"Eq({D((0, 0, 0), (0, d, h))}, {t})"],
             fig=box_fig(w, d, h, (w, d, h), height=210))


@D_.kind("figure", 3, [(3, 4, 45), (6, 8, 60), (12, 5, 45)])
def _(a, b, t):
    e = int(sqrt(a * a + b * b))
    assert e * e == a * a + b * b
    m = 3 if t == 60 else 1
    c = e * sqrt(m)
    pts, faces = box3(a, b, c)
    return P(f"Зурагт хайрцаг өгөв. $AB = {a}$, $BC = {b}$. $AC_1$ диагональ суурийн хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. Эзэлхүүнийг олоорой." + (f" {RAD[0]}" if m > 1 else ""), f"The figure shows a box with $AB = {a}$ and $BC = {b}$. The diagonal $AC_1$ makes an angle of ${t}^\\circ$ with the plane of the base. Find the volume." + (f" {RAD[1]}" if m > 1 else ""),
             s_(a * b * e, m), [(s_(a * b * a, m), "example", ("Өнцгийг $AB$ ирмэгээс хэмжжээ. $AC_1$-ийн суурь дээрх проекц нь $AC$.", "The angle was measured from the edge $AB$. The projection of $AC_1$ on the base is $AC$.")), (n(a * b * e) if m == 3 else s_(a * b * e, 2), "space-diagonal", ("$AC$-г өндөр болгож авчээ. Өндөр нь $AC \\cdot \\text{tg}\\,60^\\circ$.", "$AC$ was used as the height. The height is $AC \\cdot \\text{tan}\\,60^\\circ$.") if m == 3 else ("Өндрийн оронд $AC_1$ диагоналийг авчээ.", "The diagonal $AC_1$ was used in place of the height.")), (s_(Q(a * b * e, 3), m), "example", ("$\\frac{1}{3}$-ээр үржүүлжээ. Хайрцгийн эзэлхүүнд $\\frac{1}{3}$ байхгүй.", "It was multiplied by $\\frac{1}{3}$. There is no $\\frac{1}{3}$ in the volume of a box."))],
             (f"$AC = \\sqrt{{{a}^2 + {b}^2}} = {e}$. $\\angle C_1AC = {t}^\\circ$ тул $CC_1 = {e} \\cdot \\text{{tg}}\\,{t}^\\circ = {sr(e, m)}$. $V = {a} \\cdot {b} \\cdot {sr(e, m)} = {sr(a*b*e, m)}$.", f"$AC = \\sqrt{{{a}^2 + {b}^2}} = {e}$. $\\angle C_1AC = {t}^\\circ$, so $CC_1 = {e} \\cdot \\text{{tan}}\\,{t}^\\circ = {sr(e, m)}$. $V = {a} \\cdot {b} \\cdot {sr(e, m)} = {sr(a*b*e, m)}$."),
             ("Шулуун ба хавтгайн хоорондох өнцөг нь шулуун ба түүний проекцын хоорондох өнцөг.", "The angle between a line and a plane is the angle between the line and its projection."), [f"Eq({a}*{b}*sqrt({a}**2+{b}**2)*tan({t}*pi/180), {a*b*e}*sqrt({m}))"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcd"), extra=[seg("A", "C", dashed=True), seg("A", "c", dashed=True, color="accent")], height=210))


@D_.kind("multi-step", 3, [(2, 3, 6), (3, 2, 1), (4, 5, 6)])
def _(a, b, c):
    sq = [a * a + b * b, a * a + c * c, b * b + c * c]
    t = sum(sq)
    d2 = t // 2
    pts, faces = box3(a, b, c)
    x, y, z = [sr(1, v) for v in sq]
    return P(f"Зурагт хайрцгийн нэг оройгоос гарсан талсуудын диагоналийг үзүүлэв. $AC = {x}$, $AB_1 = {y}$, $AD_1 = {z}$. $AC_1$ огторгуйн диагоналийг олоорой.", f"The figure shows the face diagonals from one vertex of a box. $AC = {x}$, $AB_1 = {y}$ and $AD_1 = {z}$. Find the space diagonal $AC_1$.",
             s_(1, d2), [(s_(1, t), "example", ("Гурван квадратын нийлбэрт ирмэг бүр хоёр удаа орсон. Хагаслаагүй байна.", "In the sum of the three squares every edge is counted twice. It was not halved.")), (n(d2), "no-root"), (s_(1, max(sq)), "face-diagonal", ("Энэ нь хамгийн урт талсын диагональ. Огторгуйн диагональ түүнээс урт.", "That is the longest face diagonal. The space diagonal is longer."))],
             (f"$AC^2 + AB_1^2 + AD_1^2 = 2(a^2 + b^2 + c^2)$. Энд $a$, $b$, $c$ нь ирмэгүүд. Нийлбэр нь ${t}$ тул $AC_1^2 = {t} : 2 = {d2}$, $AC_1 = {sr(1, d2)}$.", f"$AC^2 + AB_1^2 + AD_1^2 = 2(a^2 + b^2 + c^2)$, where $a$, $b$, $c$ are the edges. The sum is ${t}$, so $AC_1^2 = {t} : 2 = {d2}$ and $AC_1 = {sr(1, d2)}$."),
             ("Гурван квадратыг ирмэгүүдээр илэрхийлээд нэмээрэй. Ирмэгүүдийг нэг бүрчлэн олох шаардлагагүй.", "Write the three squares in terms of the edges and add them. There is no need to find each edge."), [f"Eq(sqrt(Rational({'+'.join(map(str, sq))}, 2)), {D((0, 0, 0), (a, b, c))})"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcd"), extra=[seg("A", "C", dashed=True, color="accent"), seg("A", "b", color="accent"), seg("A", "d", dashed=True, color="accent")], height=210))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Дэлгээс ба гадаргуугийн талбай", "Nets and surface area"),
         ("Призмийг хавтгай дээр дэлгэж, аль талс хэдэн удаа орохыг тоолоорой.", "Unfold the prism and count how many times each face appears."),
         ("Дэлгээсээс хэмжээ унших, хажуу ба бүтэн гадаргуугийн талбайг олох.", "Read lengths from a net and find the lateral surface and the total surface."),
         ("Шулуун призмийн хажуу гадаргуу $S = P \\cdot h$, бүтэн гадаргуу $S = P \\cdot h + 2B$. $P$ нь суурийн периметр, $B$ нь суурийн талбай.", "The lateral surface of a right prism is $S = P \\cdot h$ and the total surface is $S = P \\cdot h + 2B$. $P$ is the perimeter of the base and $B$ its area."))


@E.kind("figure", 1, [8, 12, 20])
def _(s):
    a = s // 4
    pts = {"A": (0, 0), "B": (s, 0), "C": (s, s), "D": (0, s), **{f"p{i}": (i * a, 0) for i in (1, 2, 3)}, **{f"q{i}": (i * a, s) for i in (1, 2, 3)}}
    return P(f"Квадрат суурьтай шулуун призмийн хажуу гадаргууг дэлгэхэд зурагт үзүүлсэн ${s}$ талтай квадрат гарчээ. Призмийн эзэлхүүнийг олоорой.", f"The lateral surface of a right prism with a square base unfolds into the square with side ${s}$ in the figure. Find the volume of the prism.",
             n(a * a * s), [(n(s ** 3), "example", (f"Суурийн талыг ${s}$ гэж авчээ. ${s}$ нь суурийн периметр.", f"The side of the base was taken as ${s}$. But ${s}$ is the perimeter of the base.")), (n(a * s), "example", ("Энэ нь нэг хажуу талсын талбай.", "That is the area of one lateral face.")), (n(s * s + 2 * a * a), "area")],
             (f"Дэлгээсийн урт нь суурийн периметр: $4a = {s}$, $a = {a}$. Өндөр нь ${s}$. $V = {a}^2 \\cdot {s} = {a*a*s}$.", f"The length of the net is the perimeter of the base: $4a = {s}$, $a = {a}$. The height is ${s}$. $V = {a}^2 \\cdot {s} = {a*a*s}$."),
             ("Квадратын нэг тал суурийн периметр, нөгөө тал нь өндөр.", "One side of the square is the perimeter of the base and the other is the height."), [f"Eq((Rational({s},4))**2*{s}, {a*a*s})"],
             fig=geo_fig(pts, [seg("A", "B", s), seg("B", "C", s), seg("C", "D"), seg("D", "A"), *(seg(f"p{i}", f"q{i}", dashed=True) for i in (1, 2, 3))], height=170))


@E.kind("find-the-mistake", 1, [(5, 12, 13, 10), (8, 15, 17, 5), (9, 12, 15, 8)])
def _(a, b, c, h):
    assert a * a + b * b == c * c
    st = a * b + a * h + b * h
    pts, faces = slid([(0, 0), (b, 0), (0, a)], (0, 0, h))
    return P(f"Зурагт суурь нь ${a}$ ба ${b}$ катеттай тэгш өнцөгт гурвалжин, өндөр нь ${h}$ байх шулуун призм өгөв. Отгоо бүтэн гадаргуугийн талбайг $2 \\cdot {F(f'{a} \\cdot {b}', 2)} + {a} \\cdot {h} + {b} \\cdot {h} = {st}$ гэж бодов. Алдааг засаж, зөв талбайг олоорой.",
             f"The figure shows a right prism of height ${h}$ whose base is a right triangle with legs ${a}$ and ${b}$. Otgoo found the total surface area as $2 \\cdot {F(f'{a} \\cdot {b}', 2)} + {a} \\cdot {h} + {b} \\cdot {h} = {st}$. Correct the mistake and find the right area.",
             n(st + c * h), [(n(st), "student"), (n(Q(a * b, 2) + (a + b + c) * h), "one-base"), (n((a + b + c) * h), "side-only"), (n(Q(a * b, 2) * h), "volume")],
             (f"Гурав дахь хажуу талс орхигджээ. Гипотенуз $\\sqrt{{{a}^2 + {b}^2}} = {c}$, талсын талбай ${c} \\cdot {h} = {c*h}$. ${st} + {c*h} = {st + c*h}$.", f"The third lateral face was left out. The hypotenuse is $\\sqrt{{{a}^2 + {b}^2}} = {c}$ and that face has area ${c} \\cdot {h} = {c*h}$. ${st} + {c*h} = {st + c*h}$."),
             ("Гурвалжин призм хэдэн талстай вэ? Бодолтод хэд нь байна вэ?", "How many faces does a triangular prism have? How many are in the working?"), [f"Eq({a}*{b} + ({a}+{b}+sqrt({a}**2+{b}**2))*{h}, {st + c*h})"],
             fig=poly3_fig(pts, faces, labels={("A", "B"): str(b), ("A", "C", -1): str(a), ("B", "b"): str(h)}, extra=[ang("A", "B", "C", right=True)], height=190))


def hexnet(a, h):
    w = 6 * a
    ht = a * sqrt(3)
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), **{f"p{i}": (i * a, 0) for i in range(1, 6)}, **{f"q{i}": (i * a, h) for i in range(1, 6)}}
    hexa = lambda x0, y0, s: [(x0, y0), (x0 + a, y0), (x0 + 1.5 * a, y0 + s * ht / 2), (x0 + a, y0 + s * ht), (x0, y0 + s * ht), (x0 - a / 2, y0 + s * ht / 2)]
    objs = [seg("B", "C", h), seg("D", "A"), *(seg(f"p{i}", f"q{i}", dashed=True) for i in range(1, 6))]
    for a_, b_ in (("A", "p2"), ("p3", "B"), ("D", "q2"), ("q3", "C")):
        objs.append(seg(a_, b_))
    objs += [seg("p2", "p3", dashed=True), seg("q2", "q3", dashed=True)]
    for m, (y0, s) in enumerate(((h, 1), (0, -1))):
        for i, p in enumerate(hexa(2 * a, y0, s)):
            pts[f"h{m}{i}"] = p
        objs += [seg(f"h{m}{i}", f"h{m}{(i+1) % 6}") for i in range(1, 6)]
    dp, do = dim("w", (0, -ht), (w, -ht), str(w), (0, -0.05 * w))
    return geo_fig({**pts, **dp}, objs + do, height=230)


@E.kind("figure", 2, [(4, 5), (2, 7), (6, 4)])
def _(a, h):
    side, b2 = 6 * a * h, 3 * a * a
    T = lambda r, k: f"${r} + {sr(k, 3)}$"
    return P(f"Зурагт суурь нь зөв зургаан өнцөгт байх шулуун призмийн дэлгээс өгөв. Призмийн бүтэн гадаргуугийн талбайг $m + k\\sqrt{{3}}$ хэлбэрээр бичээрэй. Энд $m$, $k$ нь бүхэл тоо.", f"The figure shows the net of a right prism whose base is a regular hexagon. Write the total surface area of the prism in the form $m + k\\sqrt{{3}}$, where $m$ and $k$ are integers.",
             T(side, b2), [(T(side, Q(b2, 2)), "one-base"), (T(side, Q(b2, 6)), "example", ("Суурь бүр зургаан гурвалжнаас тогтоно. Нэг нэгийг нь л авчээ.", "Each base is made of six triangles. Only one of them was used.")), (T(side, 2 * b2), "no-half"), (n(side), "side-only")],
             (f"Тэгш өнцөгтийн урт ${6*a}$ нь суурийн периметр тул суурийн тал ${6*a} : 6 = {a}$. Хажуу гадаргуу ${6*a} \\cdot {h} = {side}$. Суурь бүр $6 \\cdot {F(f'{a}^2 \\sqrt{{3}}', 4)} = {sr(Q(b2, 2), 3)}$. Нийт ${side} + 2 \\cdot {sr(Q(b2, 2), 3)} = {side} + {sr(b2, 3)}$.", f"The length ${6*a}$ of the rectangle is the perimeter of the base, so the side of the base is ${6*a} : 6 = {a}$. The lateral surface is ${6*a} \\cdot {h} = {side}$. Each base is $6 \\cdot {F(f'{a}^2 \\sqrt{{3}}', 4)} = {sr(Q(b2, 2), 3)}$. In all ${side} + 2 \\cdot {sr(Q(b2, 2), 3)} = {side} + {sr(b2, 3)}$."),
             ("Зургаан өнцөгтийг адил талт зургаан гурвалжинд хуваагаарай.", "Split the hexagon into six equilateral triangles."), [f"Eq({6*a}*{h} + 2*6*Rational(1,2)*Rational({6*a},6)**2*sin(pi/3), {side}+{b2}*sqrt(3))"], fig=hexnet(a, h))


@E.kind("figure", 2, [(6, 4, 5), (8, 3, 6), (5, 2, 9)])
def _(a, b, h):
    w, t = 2 * (a + b), h + 2 * b
    v = a * b * h
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "p1": (a, 0), "p2": (a + b, 0), "p3": (2 * a + b, 0), "q1": (a, h), "q2": (a + b, h), "q3": (2 * a + b, h),
           "e": (0, -b), "f": (a, -b), "g": (a, h + b), "k": (0, h + b)}
    objs = [seg("p1", "B"), seg("A", "p1", dashed=True), seg("B", "C", h), seg("C", "q1"), seg("q1", "D", dashed=True), seg("D", "A"), *(seg(f"p{i}", f"q{i}", dashed=True) for i in (1, 2, 3)), seg("A", "e"), seg("e", "f"), seg("f", "p1"), seg("D", "k"), seg("k", "g"), seg("g", "q1")]
    o = 0.045 * w
    p1, o1 = dim("u", (0, -b), (w, -b), str(w), (0, -o))
    p2, o2 = dim("v", (0, -b), (0, h + b), str(t), (-o, 0))
    return P(f"Зурагт битүү хайрцгийн дэлгээс өгөв. Дэлгээсийн нийт урт ${w}$, нийт өргөн ${t}$, дундах туузын өргөн ${h}$. Хайрцгийн эзэлхүүнийг олоорой.", f"The figure shows the net of a closed box. The whole net is ${w}$ long and ${t}$ wide, and the strip in the middle is ${h}$ wide. Find the volume of the box.",
             n(v), [(n((w // 2 - 2 * b) * 2 * b * h), "example", (f"${t} - {h}$ ялгаврыг $2$-т хуваагаагүй байна. Дээд, доод талд ижил хоёр хэсэг бий.", f"The difference ${t} - {h}$ was not halved. There are two equal parts, one above and one below.")), (n((w - b) * b * h), "example", ("Дундах тууз хайрцгийг бүтэн тойрно. Урт нь суурийн периметр, хагас нь биш.", "The strip goes all the way round the box. Its length is the whole perimeter of the base, not half of it.")), (n(w * h + 2 * a * b), "area"), (n(a * b * t), "example", ("Дэлгээсийн нийт өргөнийг хайрцгийн өндөр гэж авчээ.", "The full width of the net was used as the height of the box."))],
             (f"Дээд, доод хэсгийн өргөн $\\frac{{{t} - {h}}}{{2}} = {b}$. Туузын урт нь суурийн периметр: $2(a + {b}) = {w}$, $a = {a}$. $V = {a} \\cdot {b} \\cdot {h} = {v}$.", f"The parts above and below are $\\frac{{{t} - {h}}}{{2}} = {b}$ wide. The strip is as long as the perimeter of the base: $2(a + {b}) = {w}$, $a = {a}$. $V = {a} \\cdot {b} \\cdot {h} = {v}$."),
             ("Дундах тууз хайрцгийн хажуугийн дөрвөн талсаас тогтоно.", "The strip in the middle is made of the four lateral faces."), [f"Eq((Rational({w},2)-Rational({t}-{h},2))*Rational({t}-{h},2)*{h}, {v})"],
             fig=geo_fig({**pts, **p1, **p2}, objs + o1 + o2, height=220))


@E.kind("compare", 2, [(5, 4, 3), (7, 4, 2), (10, 5, 4)])
def _(a, b, c):
    s1 = 2 * (a * b + b * c + c * a)
    v = 2 * s1 - 2 * a * b
    return P(f"Зурагт хэмжээг нь см-ээр өгсөн ижил хоёр хайрцгийг бүтэн талсаар нь нийлүүлж, хамтад нь нэг боодол болгож боох гэж байна. Хамгийн багадаа хэдэн см² цаас хэрэгтэй вэ? Цаасны давхцлыг тооцохгүй.", "Two equal boxes, with the measures in centimetres shown in the figure, are put together along a whole face and wrapped as one parcel. What is the least number of cm² of paper needed? Ignore any overlap of the paper.",
             u(v, "см²"), [(u(2 * s1 - 2 * b * c, "см²"), "example", ("Хамгийн жижиг талсаар нь нийлүүлжээ. Ингэвэл бага талбай далд орно.", "The boxes were joined along the smallest face. That hides the least area.")), (u(2 * s1, "см²"), "example", ("Энэ нь хоёр хайрцгийг тус тусад нь боох цаас.", "That is the paper for wrapping the two boxes separately.")), (u(2 * s1 - a * b, "см²"), "one-base", ("Нийлсэн газарт хоёр хайрцгийн нэг нэг талс, нийт хоёр талс далд орно.", "Where they touch, one face of each box is hidden, two faces in all."))],
             (f"Нэг хайрцгийн гадаргуу $2({a*b} + {b*c} + {a*c}) = {s1}$ см². Хамгийн том талсаар нь нийлүүлбэл ${a} \\cdot {b} = {a*b}$ см² талбайтай хоёр талс далд орно: $2 \\cdot {s1} - 2 \\cdot {a*b} = {v}$ см².", f"One box has surface $2({a*b} + {b*c} + {a*c}) = {s1}$ cm². Joined along the largest face, two faces of ${a} \\cdot {b} = {a*b}$ cm² are hidden: $2 \\cdot {s1} - 2 \\cdot {a*b} = {v}$ cm²."),
             ("Аль талсыг далд оруулбал хамгийн их талбай хэмнэх вэ?", "Hiding which face saves the most area?"), [f"Eq(Min({', '.join(str(2*(p*q+q*r+r*p)) for p, q, r in [(2*a, b, c), (a, 2*b, c), (a, b, 2*c)])}), {v})"],
             fig=box_fig(a, b, c, (a, b, c), height=150))


@E.kind("multi-step", 2, [(4, 1200, 90, 20, 10), (3, 600, 80, 15, 10), (5, 1600, 100, 20, 10)])
def _(k, ds, ln, p, q):
    b = Q(ds, 2 * (k - 1))
    assert b == p * q
    v = b * ln
    f = box_fig(ln, p, q, (ln, None, None), height=120)
    g = f["geo"]
    more, ob = [], []
    for i in range(1, k):
        x = ln * i / k
        for j, z in enumerate(((x, 0, 0), (x, 0, q), (x, p, q))):
            fx, fy = flat(z)
            more.append({"id": f"c{i}{j}", "x": round(fx, 4), "y": round(fy, 4)})
        ob += [seg(f"c{i}0", f"c{i}1", color="accent"), seg(f"c{i}1", f"c{i}2", color="accent")]
    g["points"] += more
    g["hidePoints"] += [m["id"] for m in more]
    g["objects"] += ob
    return P(f"Урт нь ${ln}$ см, тэгш өнцөгт параллелепипед хэлбэртэй дүнзийг зурагт үзүүлснээр хөндлөн хөрөөдөж ${k}$ ижил хэсэгт хуваав. Нийт гадаргуугийн талбай ${big(ds)}$ см²-аар нэмэгдсэн. Дүнзний эзэлхүүнийг олоорой.", f"A wooden beam has the shape of a box and is ${ln}$ cm long. It is sawn across into ${k}$ equal pieces, as in the figure. The total surface area grows by ${big(ds)}$ cm². Find the volume of the beam.",
             u(v, "см³"), [(u(2 * v, "см³"), "one-base", ("Хөрөөдөх бүрд нэг биш, хоёр шинэ талс гарна.", "Every cut makes two new faces, not one.")), (u(Q(ds, 2 * k) * ln, "см³"), "example", (f"Хэсгийн тоогоор хуваажээ. ${k}$ хэсэг гаргахад ${k-1}$ удаа хөрөөднө.", f"The number of pieces was used. ${k}$ pieces need ${k-1}$ cuts.")), (u(ds * ln, "см³"), "example", ("Нэмэгдсэн бүх талбайг нэг хөндлөн огтлолын талбай гэж авчээ.", "The whole increase was used as the area of one cross-section."))],
             (f"${k-1}$ удаа хөрөөдөхөд $2 \\cdot {k-1} = {2*(k-1)}$ шинэ талс гарна. Нэгийнх нь талбай ${big(ds)} : {2*(k-1)} = {rat(b)}$ см². $V = {rat(b)} \\cdot {ln} = {big(v)}$ см³.", f"${k-1}$ cuts make $2 \\cdot {k-1} = {2*(k-1)}$ new faces. Each has area ${big(ds)} : {2*(k-1)} = {rat(b)}$ cm². $V = {rat(b)} \\cdot {ln} = {big(v)}$ cm³."),
             ("Хэдэн удаа хөрөөдсөн бэ? Нэг хөрөөдөлтөөс хэдэн шинэ талс гарах вэ?", "How many cuts were made? How many new faces does one cut give?"), [f"Eq(Rational({ds}, 2*({k}-1))*{ln}, {v})"], fig=f)


@E.kind("reverse", 3, [(25, 2, "2a^2 = \\frac{1}{4} \\cdot 4ah"), (10, 5, "2a^2 = \\frac{1}{10} \\cdot 4ah"), (20, Q(5, 2), "2a^2 = \\frac{1}{5} \\cdot 4ah")])
def _(p, k, eq):
    red = {25: "2a = h", 10: "5a = h", 20: "5a = 2h"}[p]
    return P(f"Квадрат суурьтай шулуун призмийн хоёр суурийн нийт талбай хажуу гадаргуугийн талбайн ${p}\\%$-тай тэнцүү. Призмийн өндөр суурийн талаасаа хэд дахин их вэ?",
             f"The two bases of a right prism with a square base have a total area equal to ${p}\\%$ of the area of its lateral surface. How many times the side of the base is the height of the prism?",
             n(k), [(n(2 * k), "one-base", ("Хажуу гадаргууг $2ah$ гэж авчээ. Дөрвөн хажуу талс $4ah$ болно.", "The lateral surface was taken as $2ah$. Four lateral faces give $4ah$.")), (n(Q(k) / 2), "one-base", ("Хоёр суурийн оронд нэгийг нь авчээ.", "One base was used instead of two.")), (n(1 / Q(k)), "example", ("Харьцаа урвуугаараа байна. Энэ нь суурийн тал өндрөөс хэд дахин ихийг заана.", "The ratio is upside down. That compares the side of the base with the height."))],
             (f"Суурийн тал $a$, өндөр $h$ бол ${eq}$. Эндээс ${red}$, $\\frac{{h}}{{a}} = {rat(k)}$.", f"With side $a$ and height $h$, ${eq}$. So ${red}$ and $\\frac{{h}}{{a}} = {rat(k)}$."),
             ("Хоёр талбайг суурийн тал $a$, өндөр $h$-аар илэрхийлээрэй.", "Write both areas with the side $a$ of the base and the height $h$."), [f"Eq(solve(2*a**2 - Rational({p},100)*4*a*h, h)[0]/a, {S(k)})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Призмийн эзэлхүүн", "The volume of a prism"),
          ("Аль талсыг суурь гэж үзвэл хялбар болохыг бодоорой.", "Think which face is best taken as the base."),
          ("Суурийн талбай ба өндрийг шууд өгөөгүй үед эзэлхүүнийг олох.", "Find a volume when the base area and the height are not given directly."),
          ("$V = B \\cdot h$. $B$ нь суурийн талбай, $h$ нь сууриудын хоорондох зай.", "$V = B \\cdot h$, where $B$ is the area of the base and $h$ the distance between the bases."))


@G_.kind("find-the-mistake", 1, [(10, 13, 12, 6), (16, 10, 6, 5), (24, 13, 5, 10)])
def _(a, c, m, h):
    assert (a // 2) ** 2 + m * m == c * c
    st, v = Q(a * c, 2) * h, Q(a * m, 2) * h
    return P(f"Шулуун призмийн суурь нь тал нь ${a}$, ${c}$, ${c}$ байх адил хажуут гурвалжин, өндөр нь ${h}$. Дорж $V = \\frac{{1}}{{2}} \\cdot {a} \\cdot {c} \\cdot {h} = {st}$ гэж бодов. Алдааг засаж, зөв эзэлхүүнийг олоорой.", f"The base of a right prism is an isosceles triangle with sides ${a}$, ${c}$, ${c}$, and the height of the prism is ${h}$. Dorj wrote $V = \\frac{{1}}{{2}} \\cdot {a} \\cdot {c} \\cdot {h} = {st}$. Correct the mistake and find the right volume.",
             n(v), [(n(st), "student"), (n(2 * v), "no-half"), (n(a * m + (a + 2 * c) * h), "area")],
             (f"Гурвалжны хажуу талыг өндөр нь гэж авчээ. Суурийн гурвалжны өндөр $\\sqrt{{{c}^2 - {a//2}^2}} = {m}$. $V = \\frac{{1}}{{2}} \\cdot {a} \\cdot {m} \\cdot {h} = {v}$.", f"A side of the triangle was used as its height. The height of the base triangle is $\\sqrt{{{c}^2 - {a//2}^2}} = {m}$. $V = \\frac{{1}}{{2}} \\cdot {a} \\cdot {m} \\cdot {h} = {v}$."),
             ("Адил хажуут гурвалжны өндөр суурийг нь таллан хуваана.", "The height of an isosceles triangle halves its base."), [f"Eq(Rational(1,2)*{a}*sqrt({c}**2-Rational({a},2)**2)*{h}, {S(v)})"])


@G_.kind("modelling", 2, [(4, 10, 5, 50), (3, 19, 10, 100), (5, 21, 10, 40)])
def _(t, b, c, ln):
    x = (b - t) // 2
    h = int(sqrt(c * c - x * x))
    assert h * h + x * x == c * c
    B_ = Q((t + b) * h, 2)
    v = B_ * ln
    pts = {"A": (0, 0), "B": (b, 0), "C": (b - x, h), "D": (x, h)}
    return P(f"Зурагт шороон далангийн хөндлөн огтлол болох адил хажуут трапецыг м-ээр өгөв. Далан ${ln}$ м урт. Даланг барихад хэдэн м³ шороо орсон бэ?", f"The figure shows the cross-section of an earth dam, an isosceles trapezoid, with the measures in metres. The dam is ${ln}$ m long. How many m³ of earth are in it?",
             u(v, "м³"), [(u(Q((t + b) * c, 2) * ln, "м³"), "edge-as-height", ("Трапецын хажуу талыг өндөр нь гэж авчээ.", "The slanted side of the trapezoid was used as its height.")), (u(2 * v, "м³"), "no-half", ("Трапецын талбайд сууриудын нийлбэрийн хагасыг авна.", "The area of a trapezoid uses half the sum of the parallel sides.")), (u(b * h * ln, "м³"), "example", ("Огтлолыг доод суурьтай нь тэнцүү өргөнтэй тэгш өнцөгт гэж үзжээ.", "The cross-section was taken as a rectangle as wide as the lower side."))],
             (f"Нэг талдаа ${F(f'{b} - {t}', 2)} = {x}$ м илүү тул трапецын өндөр $\\sqrt{{{c}^2 - {x}^2}} = {h}$ м. Огтлолын талбай ${F(f'{t} + {b}', 2)} \\cdot {h} = {rat(B_)}$ м². $V = {rat(B_)} \\cdot {ln} = {big(v)}$ м³.", f"On each side the lower edge sticks out by ${F(f'{b} - {t}', 2)} = {x}$ m, so the height of the trapezoid is $\\sqrt{{{c}^2 - {x}^2}} = {h}$ m. The cross-section is ${F(f'{t} + {b}', 2)} \\cdot {h} = {rat(B_)}$ m². $V = {rat(B_)} \\cdot {ln} = {big(v)}$ m³."),
             ("Далан бол хэвтээ байгаа призм. Суурь нь трапец.", "The dam is a prism lying on its side. Its base is the trapezoid."), [f"Eq(Rational({t}+{b},2)*sqrt({c}**2-Rational({b}-{t},2)**2)*{ln}, {S(v)})"],
             fig=geo_fig(pts, [seg("A", "B", b), seg("B", "C", c), seg("C", "D", t), seg("D", "A", c)], height=130))


@G_.kind("modelling", 2, [(12, 8, 10, "2", "1.2"), (15, 10, 6, "2", "1.5"), (20, 9, 5, "2", "1")])
def _(a, b, r, p, q):
    vol = Q(a * b * r, 1000)
    base = Q(p) * Q(q)
    x = vol / base * 100
    f = lambda v: f"{float(v):g}"
    return P(f"Хавтгай дээвэр ${a}$ м урт, ${b}$ м өргөн. Дээвэр дээр ${r}$ мм зузаан үе болох бороо орж, бүх ус нь ${p} \\times {q}$ м суурьтай хоосон саванд цугларчээ. Саван дахь усны гүн хэдэн см болсон бэ?", f"A flat roof is ${a}$ m long and ${b}$ m wide. Rain falls that would cover it with a layer of water ${r}$ mm deep, and all of it runs into an empty tank with a base of ${p} \\times {q}$ m. How many centimetres deep is the water in the tank?",
             u(x, "см"), [(u(x * 10, "см"), "example", ("Миллиметрийг метр рүү шилжүүлэхдээ алджээ. $1$ м $= 1000$ мм.", "There is a slip in changing millimetres to metres. $1$ m $= 1000$ mm.")), (u(vol * 100, "см"), "example", ("Усны эзэлхүүнийг савны суурийн талбайд хуваагаагүй байна.", "The volume of the water was not divided by the base area of the tank.")), (u(Q(r, 10), "см"), "example", ("Энэ нь дээвэр дээрх үеийн зузаан. Савны суурь дээврээс хамаагүй бага.", "That is the depth of the layer on the roof. The base of the tank is much smaller than the roof."))],
             (f"Усны эзэлхүүн ${a} \\cdot {b} \\cdot {f(Q(r, 1000))} = {f(vol)}$ м³. Савны суурь ${p} \\cdot {q} = {f(base)}$ м². Гүн ${f(vol)} : {f(base)} = {f(x/100)}$ м, өөрөөр хэлбэл ${f(x)}$ см.", f"The volume of the water is ${a} \\cdot {b} \\cdot {f(Q(r, 1000))} = {f(vol)}$ m³. The base of the tank is ${p} \\cdot {q} = {f(base)}$ m². The depth is ${f(vol)} : {f(base)} = {f(x/100)}$ m, that is ${f(x)}$ cm."),
             ("Дээвэр дээрх ус нь маш намхан призм. Бүх уртыг метрээр бичээрэй.", "The water on the roof is a very low prism. Write every length in metres."), [f"Eq({a}*{b}*Rational({r},1000)/({S(p)}*{S(q)})*100, {S(x)})"])


@G_.kind("figure", 2, [(5, 6, 8), (7, 6, 5), (6, 6, 9)])
def _(w, h, d):
    s = w * h
    v = Q(s * d, 2)
    x = w * 0.62
    pts, faces = slid([(0, 0), (w, 0), (x, d)], (0, 0, h))
    pts["H"] = (x, 0, 0)
    return P(f"Зурагт гурвалжин суурьтай шулуун призм өгөв. $ABB_1A_1$ талсын талбай ${s}$, $CC_1$ ирмэгээс энэ талсын хавтгай хүртэлх зай ${d}$. Призмийн эзэлхүүнийг олоорой.", f"The figure shows a right prism with a triangular base. The face $ABB_1A_1$ has area ${s}$, and the distance from the edge $CC_1$ to the plane of this face is ${d}$. Find the volume of the prism.",
             n(v), [(n(s * d), "example", ("Энэ нь параллелепипедийн эзэлхүүн. Гурвалжин призм түүний хагас.", "That is the volume of a parallelepiped. The triangular prism is half of it.")), (n(Q(s * d, 3)), "example", ("$\\frac{1}{3}$ нь пирамидад хамаарна.", "The $\\frac{1}{3}$ belongs to pyramids.")), (n(Q(s, 2)), "example", ("Талсын талбайг хагаслаад зогсжээ. Зайгаар бас үржүүлнэ.", "The area of the face was halved and the work stopped there. The distance has to be multiplied in as well."))],
             (f"$CH$ нь суурийн гурвалжны өндөр, $CH = {d}$. $V = \\frac{{1}}{{2}} \\cdot AB \\cdot CH \\cdot AA_1 = \\frac{{1}}{{2}} \\cdot (AB \\cdot AA_1) \\cdot CH = \\frac{{1}}{{2}} \\cdot {s} \\cdot {d} = {rat(v)}$.", f"$CH$ is the height of the base triangle and $CH = {d}$. $V = \\frac{{1}}{{2}} \\cdot AB \\cdot CH \\cdot AA_1 = \\frac{{1}}{{2}} \\cdot (AB \\cdot AA_1) \\cdot CH = \\frac{{1}}{{2}} \\cdot {s} \\cdot {d} = {rat(v)}$."),
             ("Суурийн $AB$ талд буулгасан $CH$ өндөр ямар урттай вэ? $AB \\cdot AA_1$ юуг илэрхийлэх вэ?", "How long is $CH$, the height of the base to $AB$? What does $AB \\cdot AA_1$ give?"), [f"Eq(Rational(1,2)*{w}*{d}*{h}, {S(v)})", f"Eq({w}*{h}, {s})"],
             fig=poly3_fig(pts, faces, letters=L("ABCabcH"), extra=[seg("C", "H", dashed=True, color="accent"), ang("H", "C", "B", right=True)], height=200))


@G_.kind("figure", 3, [(3, 10, 8), (2, 5, 3), (4, 17, 15)])
def _(a, d, h):
    assert 4 * a * a + h * h == d * d
    k = Q(3 * a * a * h, 2)
    pts, faces = prism3(6, a, h if a != 4 else 15)
    same(sum((p - q) ** 2 for p, q in zip(pts["A"], pts["d"])) ** .5, d)
    return P(f"Зурагт суурь нь зөв зургаан өнцөгт байх шулуун призм өгөв. $AB = {a}$, $AD_1 = {d}$. Призмийн эзэлхүүнийг олоорой. {RAD[0]}", f"The figure shows a right prism whose base is a regular hexagon. $AB = {a}$ and $AD_1 = {d}$. Find the volume of the prism. {RAD[1]}",
             s_(k, 3), [(s_(k / h * d, 3), "edge-as-height", ("$AD_1$ диагоналийг өндөр болгожээ.", "The diagonal $AD_1$ was used as the height.")), (s_(k / 6, 3), "example", ("Суурийн зургаан гурвалжны зөвхөн нэгийг нь тооцжээ.", "Only one of the six triangles of the base was counted.")), (s_(2 * k, 3), "no-half")],
             (f"Зөв зургаан өнцөгтийн $AD$ диагональ талаасаа $2$ дахин урт: $AD = {2*a}$. $DD_1 = \\sqrt{{{d}^2 - {2*a}^2}} = {h}$. Суурийн талбай $6 \\cdot {F(f'{a}^2 \\sqrt{{3}}', 4)} = {sr(k/h, 3)}$. $V = {sr(k/h, 3)} \\cdot {h} = {sr(k, 3)}$.", f"The diagonal $AD$ of a regular hexagon is $2$ times its side: $AD = {2*a}$. $DD_1 = \\sqrt{{{d}^2 - {2*a}^2}} = {h}$. The base area is $6 \\cdot {F(f'{a}^2 \\sqrt{{3}}', 4)} = {sr(k/h, 3)}$. $V = {sr(k/h, 3)} \\cdot {h} = {sr(k, 3)}$."),
             ("$ADD_1$ тэгш өнцөгт гурвалжныг хараарай. $AD$ хэд вэ?", "Look at the right triangle $ADD_1$. How long is $AD$?"), [f"Eq(6*Rational(1,2)*{a}**2*sin(pi/3)*sqrt({d}**2-(2*{a})**2), {S(k)}*sqrt(3))"],
             fig=poly3_fig(pts, faces, letters=L("ABDad"), extra=[seg("A", "d", dashed=True, color="accent"), seg("A", "D", dashed=True)], height=220))


@G_.kind("compare", 3, [(12, 10), (24, 5), (6, 8)])
def _(p, h):
    t, x = Q(p, 3), Q(p, 6)
    v3, v6 = t * t / 4 * h, 6 * x * x / 4 * h
    lines = {"A": (0, 0), "B": (p, 0), "C": (p, h), "D": (0, h), **{f"p{i}": (p * i / 6, 0) for i in range(1, 6)}, **{f"q{i}": (p * i / 6, h) for i in range(1, 6)}}
    return P(f"${p} \\times {h}$ хэмжээтэй ижил хоёр хуудас цаасыг нугалж, призмийн хажуу гадаргуу болгов. Нэг призмийн суурь нь адил талт гурвалжин, нөгөөгийнх нь зөв зургаан өнцөгт. Зурагт хоёр дахь хуудасны нугалах шугамыг үзүүлэв. Хоёр призмийн өндөр ${h}$. Эзэлхүүнүүд нь хэдээр ялгаатай вэ? {RAD[0]}",
             f"Two equal sheets of paper, each ${p} \\times {h}$, are folded into the lateral surfaces of two right prisms. The base of one prism is an equilateral triangle and the base of the other is a regular hexagon. The figure shows the fold lines of the second sheet. Both prisms are ${h}$ high. By how much do their volumes differ? {RAD[1]}",
             s_(v6 - v3, 3), [(n(0), "example", ("Хажуу гадаргуу тэнцүү ч суурийн талбай тэнцүү биш.", "The lateral surfaces are equal, but the areas of the bases are not.")), (s_(v6, 3), "example", ("Энэ нь зургаан өнцөгт суурьтай призмийн эзэлхүүн.", "That is the volume of the prism on the hexagon.")), (s_(v3, 3), "example", ("Энэ нь гурвалжин суурьтай призмийн эзэлхүүн.", "That is the volume of the prism on the triangle.")), (s_((v6 - v3) / h, 3), "example", ("Энэ нь суурийн талбайн ялгавар. Өндрөөр үржүүлээгүй байна.", "That is the difference of the base areas. It was not multiplied by the height."))],
             (f"Периметр нь ${p}$ тул гурвалжны тал ${rat(t)}$, зургаан өнцөгтийн тал ${rat(x)}$. Суурийн талбай ${sr(t*t/4, 3)}$ ба ${sr(6*x*x/4, 3)}$. Эзэлхүүн ${sr(v3, 3)}$ ба ${sr(v6, 3)}$. Ялгавар нь ${sr(v6 - v3, 3)}$.", f"Both perimeters are ${p}$, so the triangle has side ${rat(t)}$ and the hexagon has side ${rat(x)}$. The base areas are ${sr(t*t/4, 3)}$ and ${sr(6*x*x/4, 3)}$. The volumes are ${sr(v3, 3)}$ and ${sr(v6, 3)}$. The difference is ${sr(v6 - v3, 3)}$."),
             ("Хуудасны урт хоёр суурийн аль алиных нь периметр болно.", "The length of the sheet is the perimeter of both bases."), [f"Eq({h}*(6*Rational(1,2)*{S(x)}**2 - Rational(1,2)*{S(t)}**2)*sin(pi/3), {S(v6-v3)}*sqrt(3))"],
             fig=geo_fig(lines, [seg("A", "B", p), seg("B", "C", h), seg("C", "D"), seg("D", "A"), *(seg(f"p{i}", f"q{i}", dashed=True) for i in range(1, 6))], height=150))


# ---------------------------------------------------------------- G
H_ = Part("G", 2, ("Будсан куб, ус ба харьцаа", "Painted cubes, water and ratios"),
          ("Юу өөрчлөгдөж, юу хэвээр үлдэхийг эхэлж хэлээрэй.", "Say first what changes and what stays the same."),
          ("Хуваах, нийлүүлэх, хазайлгах үед талбай ба эзэлхүүн яаж өөрчлөгдөхийг олох.", "Find how areas and volumes change when a prism is cut, tilted or filled."),
          ("Огт будагдаагүй жижиг кубүүд дотор талд нь тал бүрээсээ нэг давхраар багассан биет үүсгэнэ. Усны эзэлхүүнийг суурийн талбай ба гүнээр бодно.", "The small cubes with no paint form a smaller block inside, one layer in from every side. The volume of water is base area times depth."))


@H_.kind("figure", 1, [(5, 4, 3), (6, 4, 4), (5, 5, 4)])
def _(a, b, c):
    t, i = a * b * c, (a - 2) * (b - 2) * (c - 2)
    return P(f"Зурагт үзүүлсэн ${a} \\times {b} \\times {c}$ хэмжээтэй, тэгш өнцөгт параллелепипед хэлбэртэй модыг бүх талаас нь будаад, ирмэг нь $1$ байх жижиг кубүүд болгон хөрөөдөв. Дор хаяж нэг талс нь будагдсан жижиг куб хэд вэ?", f"The solid wooden block in the figure is ${a} \\times {b} \\times {c}$. It is painted on every side and then sawn into small cubes with edge $1$. How many small cubes have at least one painted face?",
             n(t - i), [(n(2 * (a * b + b * c + c * a)), "area", ("Энэ нь будсан талбай. Ирмэг, орой дээрх кубүүд хэд хэдэн удаа тоологджээ.", "That is the painted area. The cubes at the edges and corners are counted more than once.")), (n(i), "example", ("Энэ нь огт будагдаагүй кубын тоо.", "That is the number of cubes with no paint.")), (n(t - (a - 1) * (b - 1) * (c - 1)), "example", ("Дотор талын хэсгийг олохдоо зөвхөн нэг захаас нь давхар хасжээ. Хоёр захаас нь хасна.", "For the inner block one layer was taken off at only one end. Both ends lose a layer."))],
             (f"Нийт ${a} \\cdot {b} \\cdot {c} = {t}$ куб. Будагдаагүй нь дотор талынх: ${a-2} \\cdot {b-2} \\cdot {c-2} = {i}$. ${t} - {i} = {t-i}$.", f"There are ${a} \\cdot {b} \\cdot {c} = {t}$ cubes. The ones with no paint are inside: ${a-2} \\cdot {b-2} \\cdot {c-2} = {i}$. ${t} - {i} = {t-i}$."),
             ("Огт будагдаагүй кубүүдийг тоолох нь хялбар.", "It is easier to count the cubes with no paint."), [f"Eq({sum(1 for x in range(a) for y in range(b) for z in range(c) if x in (0, a-1) or y in (0, b-1) or z in (0, c-1))}, {t-i})"],
             fig=grid_box(a, b, c))


@H_.kind("reverse", 2, [(27, 5), (64, 6), (125, 7)])
def _(k, m):
    i = m - 2
    return P(f"Модон кубыг бүх талаас нь будаад ижил жижиг кубүүд болгон хөрөөдөв. Огт будагдаагүй ${k}$ жижиг куб гарчээ. Яг нэг талс нь будагдсан жижиг куб хэд вэ?", f"A wooden cube is painted on every side and sawn into equal small cubes. There are ${k}$ small cubes with no paint. How many small cubes have exactly one painted face?",
             n(6 * i * i), [(n(12 * i), "example", ("Энэ нь яг хоёр талс нь будагдсан кубын тоо.", "That is the number of cubes with exactly two painted faces.")), (n(6 * m * m), "example", ("Талс дээрх бүх кубыг тоолжээ. Ирмэг дээрх кубүүд илүү олон талстай будагдсан.", "All the cubes on the faces were counted. Those on the edges have more than one painted face.")), (n(i * i), "example", ("Зөвхөн нэг талсыг тооцжээ.", "Only one face of the large cube was counted."))],
             (f"Дотор талын куб нэг ирмэг дээрээ $\\sqrt[3]{{{k}}} = {i}$ жижиг кубтэй. Том талс бүрийн дунд ${i} \\cdot {i} = {i*i}$ куб яг нэг талсаараа будагдсан. $6 \\cdot {i*i} = {6*i*i}$.", f"The inner cube has $\\sqrt[3]{{{k}}} = {i}$ small cubes along an edge. In the middle of each large face ${i} \\cdot {i} = {i*i}$ cubes have exactly one painted face. $6 \\cdot {i*i} = {6*i*i}$."),
             ("Огт будагдаагүй кубүүд нь дотор талд жижиг куб үүсгэнэ.", "The cubes with no paint form a cube inside."), [f"Eq({sum(1 for x in range(m) for y in range(m) for z in range(m) if sum(v in (0, m-1) for v in (x, y, z)) == 1)}, {6*i*i})", f"Eq(({m}-2)**3, {k})"])


@H_.kind("multi-step", 2, [3, 4, 5])
def _(k):
    c = 3 * (k - 1)
    return P(f"Модон кубыг талсуудтай нь параллель хавтгайнуудаар хөрөөдөв. Гарсан хэсгүүдийг байрнаас нь хөдөлгөхгүй. Тиймээс хөрөөдөлт бүр кубыг бүхэлд нь нэвт огтолно. Бүх хэсгийн гадаргуугийн талбайн нийлбэр кубынхаас ${k}$ дахин их болсон бол хэдэн удаа хөрөөдсөн бэ?", f"A wooden cube is sawn along planes parallel to its faces. The pieces are kept in place, and each cut goes right through the whole cube. The surface areas of all the pieces add up to ${k}$ times the surface area of the cube. How many cuts were made?",
             n(c), [(n(k - 1), "example", ("Нэг хөрөөдөлт гадаргууг бүтэн нэг дахин нэмдэггүй. Хоёр талсын талбайгаар л нэмнэ.", "One cut does not add a whole surface. It adds only the area of two faces.")), (n(6 * (k - 1)), "one-base", ("Хөрөөдөх бүрд нэг биш, хоёр шинэ гадаргуу гарна.", "Each cut makes two new surfaces, not one.")), (n(3 * k), "example", ("Анхны гадаргууг бас шинэ гэж тооцжээ.", "The original surface was counted as new too."))],
             (f"Кубын ирмэг $a$ бол гадаргуу $6a^2$, нэг хөрөөдөлт $2a^2$ нэмнэ. Нэмэгдсэн нь $6a^2 \\cdot {k} - 6a^2 = {6*(k-1)}a^2$. ${6*(k-1)}a^2 : 2a^2 = {c}$.", f"With edge $a$ the surface is $6a^2$, and one cut adds $2a^2$. The increase is $6a^2 \\cdot {k} - 6a^2 = {6*(k-1)}a^2$. ${6*(k-1)}a^2 : 2a^2 = {c}$."),
             ("Нэг хөрөөдөлт гадаргууг хэдэн талсын талбайгаар нэмэх вэ?", "By the area of how many faces does one cut increase the surface?"), [f"Eq(6*a**2 + {c}*2*a**2, {k}*6*a**2)"])


@H_.kind("compare", 2, [(2, 3), (3, 5), (1, 4)])
def _(p, q):
    r = lambda a, b: f"${a} : {b}$"
    return P(f"Квадрат суурьтай хоёр шулуун призмийн хажуу гадаргуугийн талбай тэнцүү. Сууриудын талын харьцаа ${p} : {q}$. Эхний призмийн эзэлхүүнийг хоёр дахийнхад харьцуулсан харьцааг хамгийн хялбар хэлбэрээр бичээрэй.", f"Two right prisms with square bases have lateral surfaces of equal area. The sides of their bases are in the ratio ${p} : {q}$. Write the ratio of the volume of the first prism to the volume of the second in simplest form.",
             r(p, q), [(r(p * p, q * q), "example", ("Энэ нь суурийн талбайн харьцаа. Призмүүдийн өндөр тэнцүү биш.", "That is the ratio of the base areas. The heights are not equal.")), (r(1, 1), "example", ("Хажуу гадаргуу тэнцүү байх нь эзэлхүүн тэнцүү гэсэн үг биш.", "Equal lateral surfaces do not mean equal volumes.")), (r(p ** 3, q ** 3), "example", ("Өндрүүд нь суурийн талтай ижил харьцаатай биш. Хажуу гадаргуу тэнцүү тул урвуу харьцаатай.", "The heights are not in the same ratio as the sides. The lateral surfaces are equal, so the heights are in the inverse ratio."))],
             (f"$S = 4ah$, $V = a^2h = \\frac{{a}}{{4}} \\cdot 4ah = \\frac{{a}}{{4}} \\cdot S$. $S$ тэнцүү тул эзэлхүүний харьцаа суурийн талын харьцаатай ижил: ${p} : {q}$.", f"$S = 4ah$ and $V = a^2h = \\frac{{a}}{{4}} \\cdot 4ah = \\frac{{a}}{{4}} \\cdot S$. As $S$ is the same, the volumes are in the ratio of the sides of the bases: ${p} : {q}$."),
             ("Эзэлхүүнийг хажуу гадаргуугийн талбай ба суурийн талаар илэрхийлээрэй.", "Write the volume with the area of the lateral surface and the side of the base."), [f"Eq(({p}**2*Rational(1,4*{p}))/({q}**2*Rational(1,4*{q})), Rational({p},{q}))"])


@H_.kind("figure", 2, [(30, 20, 20, 10, 10), (40, 30, 20, 15, 12), (50, 40, 20, 20, 12)])
def _(a, b, c, d, h):
    big_, sm = a * b, c * d
    x = Q(big_ * h, big_ - sm)
    assert x.q == 1
    T = int(x) + 10
    tank = {"p": (0, 0, h), "q": (a, 0, h), "r": (a, b, h), "s": (0, b, h)}
    pts, faces = box3(a, b, T)
    left = poly3_fig({**pts, **tank}, faces, labels={("A", "B"): str(a), ("B", "C"): str(b)}, extra=[seg("p", "q", color="accent"), seg("q", "r", color="accent"), seg("r", "s", color="accent", dashed=True), seg("s", "p", color="accent", dashed=True)], height=190)
    right = poly3_fig(*box3(c, d, T), labels={("A", "B"): str(c), ("B", "C"): str(d)}, height=190)
    return P(f"Савны ёроол ${a} \\times {b}$ см, усны гүн ${h}$ см. Саванд ${c} \\times {d}$ см суурьтай, савтай ижил өндөр төмөр призмийг босоогоор нь тавив. Ус асгараагүй. Зурагт сав, призм хоёрыг тусад нь үзүүлэв. Усны гүн хэдэн см болсон бэ?", f"The bottom of a tank is ${a} \\times {b}$ cm and the water in it is ${h}$ cm deep. An iron prism with a base of ${c} \\times {d}$ cm, as tall as the tank, is stood upright on the bottom. No water spills. The figure shows the tank and the prism separately. How many centimetres deep is the water now?",
             u(x, "см"), [(u(h, "см"), "example", ("Ус эзэлхүүнээ хадгална, харин түүний эзлэх суурь багассан.", "The water keeps its volume, but the base left for it is smaller.")), (u(Q(big_ * h, sm), "см"), "example", ("Усны эзэлхүүнийг призмийн суурьт хуваажээ. Ус призмийн гадна талд байна.", "The volume of the water was divided by the base of the prism. The water is outside the prism.")), (u(2 * h, "см"), "example", ("Усны эзлэх суурь хоёр дахин багасаагүй.", "The base left for the water is not halved."))],
             (f"Усны эзэлхүүн ${a} \\cdot {b} \\cdot {h} = {big(big_*h)}$ см³. Усны эзлэх суурь ${big(big_)} - {sm} = {big(big_-sm)}$ см². Гүн ${big(big_*h)} : {big(big_-sm)} = {x}$ см.", f"The volume of the water is ${a} \\cdot {b} \\cdot {h} = {big(big_*h)}$ cm³. The base left for it is ${big(big_)} - {sm} = {big(big_-sm)}$ cm². The depth is ${big(big_*h)} : {big(big_-sm)} = {x}$ cm."),
             ("Призмийг тавьсны дараа ус ямар талбай дээр тогтох вэ?", "On what area does the water stand after the prism is put in?"), [f"Eq(Rational({a}*{b}*{h}, {a}*{b}-{c}*{d}), {x})", f"{x} < {T}"], fig=beside(left, right, 0.35 * a))


@H_.kind("figure", 3, [(40, 30, 20), (20, 30, 20), (30, 40, 10)])
def _(l, h, w):
    # tilted 45 degrees about the edge at x = 0: the surface goes from the rim (0, h) down along z = h - x
    tri = l >= h
    ar = Q(h * h, 2) if tri else Q(l * h) - Q(l * l, 2)
    num = sum(min(h, max(0, h - (i + .5) * l / 4000)) for i in range(4000)) * l / 4000
    assert abs(num - float(ar)) < .01
    v, full = ar * w / 1000, Q(l * h * w, 1000)
    r = sqrt(.5)
    f = lambda x, z: ((x - z) * r, (x + z) * r)
    pts = {"O": f(0, 0), "B": f(l, 0), "C": f(l, h), "D": f(0, h), "K": f(h, 0) if tri else f(l, h - l)}
    same(pts["K"][1], pts["D"][1])
    e = 0.12 * l
    pts["ln"] = (0.78 * l * r + 0.09 * max(l, h), 0.78 * l * r - 0.05 * max(l, h))
    pts |= {"g1": (pts["D"][0] - e, 0), "g2": (pts["B"][0] + e, 0)}
    water = ["O", "K", "D"] if tri else ["O", "B", "K", "D"]
    return P(f"Дээд талгүй хайрцаг ${l}$ см урт, ${w}$ см өргөн, ${h}$ см өндөр бөгөөд дүүрэн устай байв. Хайрцгийг ${w}$ см урттай доод ирмэгээр нь тулган $45^\\circ$ хазайлгахад зарим ус нь асгарчээ. Зурагт хажуу талаас нь харуулав. Хайрцагт хэдэн литр ус үлдсэн бэ? $1$ л $= 1000$ см³.",
             f"A box with no lid is ${l}$ cm long, ${w}$ cm wide and ${h}$ cm high, and it was full of water. It is tilted by $45^\\circ$ about its bottom edge of length ${w}$ cm, and some water runs out. The figure shows it from the side. How many litres of water are left in the box? $1$ L $= 1000$ cm³.",
             u(v, "л"), [(u(full - v, "л"), "example", ("Энэ нь асгарсан ус.", "That is the water that ran out.")), (u(full, "л"), "example", ("Энэ нь дүүрэн үеийн ус.", "That is the water in the full box.")), (u(full / 2, "л"), "example", ("Усны гадаргуу хажуугийн талсын диагоналиар явахгүй.", "The surface of the water does not run along the diagonal of the side.")), (u(2 * v, "л"), "no-half")],
             (f"Усны гадаргуу хэвтээ тул талуудтай $45^\\circ$ өнцөг үүсгэнэ. " + (f"Ус нь катет нь ${h}$, ${h}$ байх адил хажуут тэгш өнцөгт гурвалжин суурьтай призм: ${F(f'{h} \\cdot {h}', 2)} \\cdot {w} = {big(ar*w)}$ см³, " if tri else f"Асгарсан хэсэг нь катет нь ${l}$, ${l}$ байх гурвалжин суурьтай призм. Ус: $({l} \\cdot {h} - {F(f'{l} \\cdot {l}', 2)}) \\cdot {w} = {big(ar*w)}$ см³, ") + f"өөрөөр хэлбэл ${float(v):g}$ л.",
              f"The surface of the water is level, so it makes $45^\\circ$ with the sides. " + (f"The water is a prism whose base is an isosceles right triangle with legs ${h}$ and ${h}$: ${F(f'{h} \\cdot {h}', 2)} \\cdot {w} = {big(ar*w)}$ cm³, " if tri else f"The empty part is a prism whose base is a right triangle with legs ${l}$ and ${l}$. The water: $({l} \\cdot {h} - {F(f'{l} \\cdot {l}', 2)}) \\cdot {w} = {big(ar*w)}$ cm³, ") + f"that is ${float(v):g}$ L."),
             ("Усны гадаргуу үргэлж хэвтээ. Зурагт гарсан дүрсийн талбайг олоорой.", "The surface of the water is always level. Find the area of the shape in the figure."), [f"Eq(integrate(Max(0, {h}-x), (x, 0, {min(l, h)}))*Rational({w},1000), {S(v)})"],
             fig=geo_fig(pts, [polygon(*water, fill=True), seg("O", "B"), note("ln", l), seg("B", "C"), seg("O", "D", h), seg("D", "K", color="accent"), seg("g1", "g2"), ang("O", "g2", "B", "45°")], height=190))


# ---------------------------------------------------------------- H
I_ = Part("H", 3, ("Зай, өнцөг, хамгийн богино зам", "Distances, angles and shortest paths"),
          ("Хавтгайд дэлгэх эсвэл тэгш өнцөгт гурвалжин олох хоёрын нэгээс эхлээрэй.", "Begin by unfolding the surface or by finding a right triangle."),
          ("Призм доторх зай ба өнцөг, гадаргуу дээрх замыг хэд хэдэн алхмаар бодох.", "Work out distances and angles in a prism, and paths on its surface, in several steps."),
          ("Гадаргуу дээрх хамгийн богино зам дэлгээс дээр шулуун хэрчим болно.", "On the net the shortest path on a surface is a straight segment."))


@I_.kind("figure", 1, [(3, 1, 5, 13), (4, 1, 12, 20), (2, 3, 10, 26)])
def _(a, k, h, d):
    p = 4 * a * k
    assert p * p + h * h == d * d
    pts, faces = box3(a, a, h)
    c = [(0, 0), (a, 0), (a, a), (0, a)]
    ex = []
    for i in range(4 * k + 1):
        pts[f"t{i}"] = (*c[i % 4], h * i / (4 * k))
    for i in range(4 * k):
        ex.append(seg(f"t{i}", f"t{i+1}", color="accent", **({} if i % 4 < 2 else {"dashed": True})))
    tms = (f"яг ${k}$ удаа ороогоод", f"${k}$ full {'turn' if k == 1 else 'turns'}")
    return P(f"Суурь нь ${a}$ талтай квадрат, өндөр нь ${h}$ шулуун призмийн хажуу гадаргууг утас $A$ оройгоос эхлэн {tms[0]} $A_1$ оройд хүрнэ. Утасны хамгийн бага уртыг олоорой.", f"The base of a right prism is a square with side ${a}$ and its height is ${h}$. A thread goes round the lateral surface from $A$, makes {tms[1]}, and ends at $A_1$. Find the least possible length of the thread.",
             n(d), [(n(p + h), "sum-edges"), (n(h), "example", ("Энэ нь $AA_1$ ирмэг. Утас призмийг тойрох ёстой.", "That is the edge $AA_1$. The thread has to go round the prism.")), (s_(1, a * a + h * h), "example", ("Зөвхөн нэг талсыг тооцжээ.", "Only one lateral face was used.")), (n(p), "example", ("Утас дээш бас өгсөнө. Өндрийг тооцоогүй байна.", "The thread also climbs. The height was left out."))],
             (f"Хажуу гадаргууг дэлгэвэл утас тэгш өнцөгт гурвалжны гипотенуз болно. Нэг катет нь " + (f"суурийн периметр $4 \\cdot {a} = {p}$" if k == 1 else f"${k}$ удаа авсан периметр ${k} \\cdot 4 \\cdot {a} = {p}$") + f", нөгөө нь ${h}$. $\\sqrt{{{p}^2 + {h}^2}} = {d}$.", f"On the unfolded lateral surface the thread is the hypotenuse of a right triangle. One leg is " + (f"the perimeter of the base, $4 \\cdot {a} = {p}$" if k == 1 else f"${k}$ times the perimeter, ${k} \\cdot 4 \\cdot {a} = {p}$") + f", and the other is ${h}$. $\\sqrt{{{p}^2 + {h}^2}} = {d}$."),
             ("Хажуу гадаргууг дэлгэхэд ямар тэгш өнцөгт гарах вэ?", "What rectangle does the lateral surface unfold into?"), [f"Eq(sqrt(({k}*4*{a})**2+{h}**2), {d})"],
             fig=poly3_fig(pts, faces, letters=L("Aa"), labels={("B", "C"): str(a), ("C", "c"): str(h)}, extra=ex, height=230))


@I_.kind("figure", 2, [(4, 5, 13), (3, 12, 15), (5, 8, 17)])
def _(a, h, d):
    assert 9 * a * a + h * h == d * d
    pts, faces = prism3(6, a, h)
    return P(f"Зурагт суурь нь зөв зургаан өнцөгт байх шулуун призм өгөв. Суурийн тал ${a}$, өндөр ${h}$. Шоргоолж зөвхөн хажуу талсуудаар явж $A$ оройгоос $D_1$ оройд хүрнэ. Хамгийн богино замын уртыг олоорой.", f"The figure shows a right prism whose base is a regular hexagon. The side of the base is ${a}$ and the height is ${h}$. An ant walks from $A$ to $D_1$ on the lateral faces only. Find the length of its shortest path.",
             n(d), [(s_(1, 4 * a * a + h * h), "example", (f"Энэ нь призмийн дотуур явах $AD_1$ хэрчим.", "That is the segment $AD_1$ through the inside of the prism.")), (n(3 * a + h), "sum-edges"), (s_(1, 4 * a * a * 9 + h * h), "example", ("Бүтэн периметрийг авчээ. $A$-аас $D$ хүртэл хагас тойрно.", "The whole perimeter was used. From $A$ to $D$ is half way round."))],
             (f"$A$-аас $D$ хүртэл гурван хажуу талс бий. Тэднийг дэлгэвэл ${3*a} \\times {h}$ тэгш өнцөгт гарна. Хамгийн богино зам түүний диагональ: $\\sqrt{{{3*a}^2 + {h}^2}} = {d}$.", f"There are three lateral faces from $A$ to $D$. They unfold into a ${3*a} \\times {h}$ rectangle. The shortest path is its diagonal: $\\sqrt{{{3*a}^2 + {h}^2}} = {d}$."),
             ("Шоргоолж хэдэн хажуу талс дамжих вэ? Тэднийг нэг хавтгайд дэлгээрэй.", "How many lateral faces does the ant cross? Unfold them into one plane."), [f"Eq(sqrt((3*{a})**2+{h}**2), {d})"],
             fig=poly3_fig(pts, faces, letters=L("Ad"), labels={("A", "B"): str(a), ("C", "c"): str(h)}, height=210))


@I_.kind("figure", 2, [(4, 7, 13, 4, 9), (3, 6, 9, 2, 7), (2, 6, 10, 3, 7)])
def _(a, b, h, x, d):
    e = a * a + b * b
    assert e + x * x == d * d and x + d == h
    pts, faces = box3(a, b, h)
    pts["P"] = (a, b, x)
    return P(f"Зурагт хайрцаг өгөв. $AB = {a}$, $BC = {b}$, $CC_1 = {h}$. $P$ цэг $CC_1$ ирмэг дээр, $A$ ба $C_1$ оройгоос ижил зайд оршино. $CP$ хэрчмийн уртыг олоорой.", f"The figure shows a box with $AB = {a}$, $BC = {b}$ and $CC_1 = {h}$. The point $P$ is on the edge $CC_1$, at equal distances from the vertices $A$ and $C_1$. Find the length of $CP$.",
             n(x), [(n(d), "example", ("Энэ нь $PA$ ба $PC_1$ зай.", "That is the distance $PA$, equal to $PC_1$.")), (n(Q(h, 2)), "example", ("$P$-г $CC_1$ ирмэгийн дундаж гэж үзжээ. Тэгвэл $PA$ нь $PC_1$-ээс урт болно.", "$P$ was taken as the midpoint of $CC_1$. Then $PA$ would be longer than $PC_1$.")), (n(Q(h * h - b * b, 2 * h)), "example", ("$AC$ диагоналийн оронд $BC$ ирмэгийг авчээ. Тэр нь $B$ оройгоос ижил зайд байх цэг.", "The edge $BC$ was used in place of the diagonal $AC$. That gives the point as far from $B$ as from $C_1$."))],
             (f"$CP = x$ гэвэл $PC_1 = {h} - x$. $ACP$ гурвалжны $C$ өнцөг тэгш, $AC^2 = {a}^2 + {b}^2 = {e}$ тул $PA^2 = {e} + x^2$. $PA = PC_1$ тул ${e} + x^2 = ({h} - x)^2$. Эндээс ${2*h}x = {h*h - e}$, $x = {x}$.", f"Let $CP = x$, so $PC_1 = {h} - x$. Triangle $ACP$ has a right angle at $C$ and $AC^2 = {a}^2 + {b}^2 = {e}$, so $PA^2 = {e} + x^2$. As $PA = PC_1$, ${e} + x^2 = ({h} - x)^2$. So ${2*h}x = {h*h - e}$ and $x = {x}$."),
             ("$CP = x$ гэж тэмдэглээд $PA$ ба $PC_1$-ийг $x$-ээр илэрхийлээрэй.", "Call $CP = x$ and write $PA$ and $PC_1$ in terms of $x$."), [f"Eq({D((0, 0, 0), (a, b, x))}, {D((a, b, x), (a, b, h))})", f"Eq(solve({a}**2+{b}**2+n**2-({h}-n)**2, n)[0], {x})"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcdP"), extra=[seg("A", "P", dashed=True, color="accent"), seg("P", "c", color="accent"), seg("A", "C", dashed=True)], height=230))


@I_.kind("figure", 3, [(15, 12, 16, 12), (40, 18, 24, 24), (21, 16, 12, Q(420, 29))])
def _(a, b, c, x):
    p, d = int(sqrt(b * b + c * c)), int(sqrt(a * a + b * b + c * c))
    assert p * p == b * b + c * c and d * d == a * a + p * p and Q(a * p, d) == x
    pts, faces = box3(a, b, c)
    t = a * a / d / d
    pts["H"] = (a * t, b * t, c * t)
    same(sum((u_ - v_) ** 2 for u_, v_ in zip(pts["H"], pts["B"])) ** .5, x)
    return P(f"Зурагт хайрцаг өгөв. $AB = {a}$, $BC = {b}$, $CC_1 = {c}$. $BH$ нь $B$ оройгоос $AC_1$ диагональд буулгасан перпендикуляр. $BH$-ийн уртыг олоорой.", f"The figure shows a box with $AB = {a}$, $BC = {b}$ and $CC_1 = {c}$. $BH$ is the perpendicular from the vertex $B$ to the diagonal $AC_1$. Find the length of $BH$.",
             n(x), [(n(Q(d, 2)), "example", ("$H$ нь $AC_1$-ийн дундаж биш. Энэ нь $B$-ээс дундаж цэг хүртэлх зай.", "$H$ is not the midpoint of $AC_1$. That is the distance from $B$ to the midpoint.")), (n(p), "example", ("Энэ нь $BC_1$ катет.", "That is the leg $BC_1$.")), (n(Q(a * b, int(sqrt(a * a + b * b)))) if int(sqrt(a * a + b * b)) ** 2 == a * a + b * b else n(Q(a * p, 2)), "example", ("Энэ нь $ABC_1$ гурвалжны талбай.", "That is the area of triangle $ABC_1$.")), (n(Q(a * p, 2)), "example", ("Энэ нь $ABC_1$ гурвалжны талбай.", "That is the area of triangle $ABC_1$."))],
             (f"$AB$ ирмэг $BCC_1B_1$ талст перпендикуляр тул $\\angle ABC_1 = 90^\\circ$. $BC_1 = \\sqrt{{{b}^2 + {c}^2}} = {p}$, $AC_1 = \\sqrt{{{a}^2 + {p}^2}} = {d}$. $BH = \\frac{{{a} \\cdot {p}}}{{{d}}} = {rat(x)}$.", f"The edge $AB$ is perpendicular to the face $BCC_1B_1$, so $\\angle ABC_1 = 90^\\circ$. $BC_1 = \\sqrt{{{b}^2 + {c}^2}} = {p}$ and $AC_1 = \\sqrt{{{a}^2 + {p}^2}} = {d}$. $BH = \\frac{{{a} \\cdot {p}}}{{{d}}} = {rat(x)}$."),
             ("$ABC_1$ гурвалжны талбайг хоёр аргаар бичээрэй.", "Write the area of triangle $ABC_1$ in two ways."), [f"Eq(Matrix([{a},{b},{c}]).cross(Matrix([{a},0,0])).norm()/sqrt({a}**2+{b}**2+{c}**2), {S(x)})"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcdH"), extra=[seg("A", "c", dashed=True, color="accent"), seg("B", "H", dashed=True, color="accent"), seg("B", "c"), ang("H", "B", "c", right=True)], height=210))


@I_.kind("figure", 3, [(3, 4, 5, 10, 60), (9, 12, 15, 10, 540), (8, 15, 17, 12, 720)])
def _(p, q, r, l, v):
    assert p * p + q * q == r * r
    # lateral edges along w (tilted); the cross-section perpendicular to them is the p, q, r triangle
    t = .38
    w = (sin(t), 0, cos(t))
    e1, e2 = (cos(t), 0, -sin(t)), (0, 1, 0)
    base = []
    for s, o in ((0, 0), (q, 0), (0, p)):
        at = [s * e1[i] + o * e2[i] for i in range(3)]
        k = -at[2] / w[2]
        base.append(tuple(at[i] + k * w[i] for i in range(2)))
    pts, faces = slid(base, tuple(l * c for c in w))
    for x, y, g in (("A", "B", q), ("A", "C", p), ("B", "C", r)):  # distance between parallel edges
        dv = [m - n_ for m, n_ in zip(pts[x], pts[y])]
        pr = sum(m * n_ for m, n_ in zip(dv, w))
        same(sum(m * m for m in dv) - pr * pr, g * g)
    return P(f"Зурагт гурвалжин суурьтай налуу призм өгөв. Хажуу ирмэг нь ${l}$. Хажуу ирмэгүүдийг агуулсан гурван параллель шулууны хоорондох зай ${p}$, ${q}$, ${r}$. Призмийн эзэлхүүнийг олоорой.", f"The figure shows an oblique prism with a triangular base. Its lateral edge is ${l}$. The distances between the three parallel lines that contain the lateral edges are ${p}$, ${q}$ and ${r}$. Find the volume of the prism.",
             n(v), [(n((p + q + r) * l), "area", ("Энэ нь хажуу гадаргуугийн талбай. Эзэлхүүнийг асуусан.", "That is the area of the lateral surface. The question asks for the volume.")), (n(Q(q * r * l, 2)), "example", ("Гипотенузыг катет болгож авчээ.", "The hypotenuse was used as a leg.")), (n(2 * v), "no-half"), (n(Q(v, 3)), "example", ("$\\frac{1}{3}$ нь пирамидад хамаарна.", "The $\\frac{1}{3}$ belongs to pyramids."))],
             (f"Хажуу ирмэгт перпендикуляр хавтгайгаар призмийг хувааж, нэг хэсгийг нөгөө үзүүрт нь шилжүүлбэл өндөр нь ${l}$ шулуун призм болно. Суурийнх нь талууд ${p}$, ${q}$, ${r}$. ${p}^2 + {q}^2 = {r}^2$ тул талбай нь ${F(f'{p} \\cdot {q}', 2)} = {p*q//2}$. $V = {p*q//2} \\cdot {l} = {v}$.", f"Cut the prism by a plane perpendicular to the lateral edges and move one part to the other end. This gives a right prism with height ${l}$ and base sides ${p}$, ${q}$, ${r}$. As ${p}^2 + {q}^2 = {r}^2$, the base has area ${F(f'{p} \\cdot {q}', 2)} = {p*q//2}$. $V = {p*q//2} \\cdot {l} = {v}$."),
             ("Призмийг хажуу ирмэгт нь перпендикуляр зүсвэл огтлол нь ямар гурвалжин гарах вэ?", "What triangle do you get if you cut the prism perpendicular to its lateral edges?"), [f"Eq(Rational({p}*{q},2)*{l}, {v})", f"Abs({abs((base[1][0]-base[0][0])*(base[2][1]-base[0][1])-(base[2][0]-base[0][0])*(base[1][1]-base[0][1]))/2*l*cos(t)} - {v}) < 0.000001"],
             fig=poly3_fig(pts, faces, letters=L("ABCabc"), labels={("B", "b"): str(l)}, height=210))


@I_.kind("multi-step", 3, [(24, 32, 6, 8, 4), (30, 40, 6, 8, 5), (10, 24, 5, 12, 2)])
def _(s, t, p, q, h):
    m = int(sqrt(s * s + t * t))
    assert p * h == s and q * h == t and m * m == s * s + t * t
    pts, faces = slid([(-q / 2, 0), (0, -p / 2), (q / 2, 0), (0, p / 2)], (0, 0, h))
    return P(f"Зурагт ромбо суурьтай шулуун призм өгөв. $AA_1C_1C$ ба $BB_1D_1D$ тэгш өнцөгтийн талбай ${t}$ ба ${s}$. Призмийн хажуу гадаргуугийн талбайг олоорой.", f"The figure shows a right prism whose base is a rhombus. The rectangles $AA_1C_1C$ and $BB_1D_1D$ have areas ${t}$ and ${s}$. Find the area of the lateral surface of the prism.",
             n(2 * m), [(n(m), "example", ("Ромбын тал диагоналиудын хагасаар бодогдоно. Дөрвөн талсыг нэмэхэд энэ тоо хоёр дахин ихэснэ.", "The side of the rhombus comes from half the diagonals. Adding the four faces gives twice this number.")), (n(4 * m), "example", ("Диагоналиудыг хагаслаагүй байна.", "The diagonals were not halved.")), (n(2 * (s + t)), "sum-edges", ("Хоёр талбайг шууд нэмжээ. Ромбын талыг Пифагорын теоремоор олно.", "The two areas were simply added. The side of the rhombus comes from the Pythagorean theorem."))],
             (f"Ромбын диагоналиуд $m$, $k$, өндөр $h$ бол $mh = {t}$, $kh = {s}$. Ромбын тал $\\frac{{1}}{{2}}\\sqrt{{m^2 + k^2}}$. $S = 4 \\cdot \\frac{{1}}{{2}}\\sqrt{{m^2 + k^2}} \\cdot h = 2\\sqrt{{{t}^2 + {s}^2}} = {2*m}$.", f"Let the diagonals of the rhombus be $m$ and $k$ and the height $h$. Then $mh = {t}$ and $kh = {s}$. The side of the rhombus is $\\frac{{1}}{{2}}\\sqrt{{m^2 + k^2}}$. $S = 4 \\cdot \\frac{{1}}{{2}}\\sqrt{{m^2 + k^2}} \\cdot h = 2\\sqrt{{{t}^2 + {s}^2}} = {2*m}$."),
             ("Өндрийг мэдэхгүй ч болно. Хажуу гадаргууг ромбын диагональ ба өндрөөр илэрхийлээрэй.", "The height is not needed. Write the lateral surface with the diagonals of the rhombus and the height."), [f"Eq(4*sqrt((x/2)**2+(y/2)**2)*z, {2*m}).subs({{x: {p}, y: {q}, z: {h}}})", f"Eq(4*sqrt((Rational({s},7)/2)**2+(Rational({t},7)/2)**2)*7, {2*m})"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcd"), extra=[seg("A", "C", dashed=True, color="accent"), seg("B", "D", dashed=True, color="accent"), seg("a", "c", color="accent"), seg("b", "d", color="accent")], height=200))


@I_.kind("figure", 3, [2, 4, 6])
def _(a):
    k = Q(a ** 3, 8)
    pts, faces = prism3(3, a, a / sqrt(2), turn=-150)
    pts = {q: v for q, v in pts.items() if q not in "OMom"}
    same(sum((q - p) * (s - r) for p, q, r, s in zip(pts["A"], pts["b"], pts["B"], pts["c"])), 0)
    return P(f"Зурагт суурь нь ${a}$ талтай адил талт гурвалжин байх шулуун призм өгөв. Хажуу талсуудын $AB_1$ ба $BC_1$ диагональ солбисон бөгөөд хоорондоо перпендикуляр. Призмийн эзэлхүүнийг олоорой. {RAD[0]}", f"The figure shows a right prism whose base is an equilateral triangle with side ${a}$. The diagonals $AB_1$ and $BC_1$ of its lateral faces are skew and perpendicular to each other. Find the volume of the prism. {RAD[1]}",
             s_(k, 6), [(s_(Q(a ** 3, 4), 3), "example", ("Хажуу талсыг квадрат гэж үзжээ. Тэгвэл хоёр диагоналийн хоорондох өнцөг $90^\\circ$ биш.", "The lateral faces were taken as squares. Then the angle between the two diagonals is not $90^\\circ$.")), (s_(2 * k, 6), "no-half"), (s_(k / 3, 6), "example", ("$\\frac{1}{3}$ нь пирамидад хамаарна.", "The $\\frac{1}{3}$ belongs to pyramids."))],
             (f"Өндөр $h$ байг. Ижил призмийг дээр нь тавьж, $C_1$-ээс дээш $h$ зайд $C_2$ цэг авбал $B_1C_2 \\parallel BC_1$, $\\angle AB_1C_2 = 90^\\circ$. $AB_1^2 = B_1C_2^2 = {a*a} + h^2$, $AC_2^2 = {a*a} + (2h)^2$. Пифагорын теоремоор $2({a*a} + h^2) = {a*a} + 4h^2$, $h^2 = {a*a//2}$, $h = {sr(a//2, 2)}$. $V = {F(f'{a}^2 \\sqrt{{3}}', 4)} \\cdot {sr(a//2, 2)} = {sr(k, 6)}$.", f"Let the height be $h$. Put an equal prism on top and take the point $C_2$ at distance $h$ above $C_1$. Then $B_1C_2 \\parallel BC_1$ and $\\angle AB_1C_2 = 90^\\circ$. $AB_1^2 = B_1C_2^2 = {a*a} + h^2$ and $AC_2^2 = {a*a} + (2h)^2$. By the Pythagorean theorem $2({a*a} + h^2) = {a*a} + 4h^2$, so $h^2 = {a*a//2}$ and $h = {sr(a//2, 2)}$. $V = {F(f'{a}^2 \\sqrt{{3}}', 4)} \\cdot {sr(a//2, 2)} = {sr(k, 6)}$."),
             ("Призмийн дээр ижил призм тавиад, $BC_1$-тэй параллель диагоналийг $B_1$ оройгоос татаарай.", "Put an equal prism on top and draw from $B_1$ the diagonal parallel to $BC_1$."), [f"Eq(Matrix([{a},0,{a}/sqrt(2)]).dot(Matrix([-Rational({a},2),{a}*sqrt(3)/2,{a}/sqrt(2)])), 0)", f"Eq(sqrt(3)/4*{a}**2*{a}/sqrt(2), {S(k)}*sqrt(6))"],
             fig=poly3_fig(pts, faces, letters=L("ABCabc"), extra=[seg("A", "b", color="accent"), seg("B", "c", dashed=True, color="accent")], height=190))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Хэд хэдэн санааг нийлүүлэх бодлогууд.", "Problems that join several ideas."),
          ("Призм ба кубын шинж чанарыг нийлүүлж хүнд бодлого бодох.", "Combine what you know about prisms and cubes in hard problems."),
          ("Мэдэгдэхгүй уртаа үсгээр тэмдэглээд хоёр өөр аргаар илэрхийлээрэй.", "Name an unknown length with a letter and express something in two ways."))


@X_.kind("reverse", 2, [1, 2, 3])
def _(k):
    m = 3 * k + 3
    cond = ("ирмэгийн тоотой нь тэнцүү", "equal to the number of its edges") if k == 1 else (f"ирмэгийн тооноос нь ${k}$ дахин их", f"${k}$ times the number of its edges")
    return P(f"Призмийн огторгуйн диагональ гэдэг нь нэг талсад оршдоггүй хоёр оройг холбосон хэрчим. Гүдгэр олон өнцөгт суурьтай призмийн огторгуйн диагоналийн тоо {cond[0]}. Суурь нь хэдэн талтай вэ?", f"A space diagonal of a prism joins two vertices that do not lie on one face. A prism has a convex polygon as base, and the number of its space diagonals is {cond[1]}. How many sides does the base have?",
             n(m), [(n(3 * k), "example", ("Дээд суурийн орой бүртэй холбож болохгүй. Тэдгээрийн гурав нь энэ оройтой нэг талсад оршино.", "A vertex cannot be joined to every vertex of the other base. Three of them share a face with it.")), (n(6 * k + 3), "example", ("Тоог хоёр дахин багасгажээ. Диагональ бүр доод суурийн яг нэг оройгоос гардаг тул давхардахгүй.", "The number was halved. Each diagonal starts at exactly one vertex of the lower base, so nothing is counted twice.")), (n(m + 2), "example", ("Энэ нь талсын тоо.", "That is the number of faces.")), (n(2 * m), "example", ("Энэ нь оройн тоо.", "That is the number of vertices."))],
             (f"Доод суурийн орой дээд суурийн $n - 3$ оройтой огторгуйн диагоналиар холбогдоно. Нийт $n(n - 3)$ диагональ, $3n$ ирмэг. " + ("$n(n - 3) = 3n$" if k == 1 else f"$n(n - 3) = {k} \\cdot 3n$") + f", $n - 3 = {3*k}$, $n = {m}$.", f"Each vertex of the lower base is joined by space diagonals to $n - 3$ vertices of the upper one. There are $n(n - 3)$ diagonals and $3n$ edges. " + ("$n(n - 3) = 3n$" if k == 1 else f"$n(n - 3) = {k} \\cdot 3n$") + f", $n - 3 = {3*k}$, $n = {m}$."),
             ("$A$ оройг дээд суурийн аль оройнуудтай холбоход хэрчим талс дээр хэвтэх вэ?", "Joined to which vertices of the upper base does $A$ give a segment that lies on a face?"), [f"Eq({sum(1 for i in range(m) for j in range(m) if (i-j) % m not in (0, 1, m-1))}, {k}*3*{m})"])


@X_.kind("multi-step", 3, [(120, 2, 5, 12, 13), (90, 3, 8, 15, 17), (168, 5, 15, 20, 25)])
def _(s, r, a, b, c):
    v = Q(s * r, 2)
    # the drawing: a right triangle a, b, c with its incircle; the length r is the given one
    q = (a + b - c) / 2
    assert r == q
    pts = {"A": (0, 0), "B": (b, 0), "C": (0, a), "O": (q, q), "T": (q, 0)}
    return P(f"Шулуун призмийн суурь нь гурвалжин. Энэ гурвалжинд багтсан тойргийн радиус ${r}$, призмийн хажуу гадаргуугийн талбай ${s}$. Зурагт суурийг үзүүлэв. Призмийн эзэлхүүнийг олоорой.", f"The base of a right prism is a triangle. The circle inscribed in this triangle has radius ${r}$, and the area of the lateral surface of the prism is ${s}$. The figure shows the base. Find the volume of the prism.",
             n(v), [(n(s * r), "no-half", ("Суурийн талбай $\\frac{1}{2}Pr$ байна. $\\frac{1}{2}$ үржүүлэгчийг мартжээ.", "The area of the base is $\\frac{1}{2}Pr$. The factor $\\frac{1}{2}$ was forgotten.")), (n(Q(s * r, 3)), "example", ("$\\frac{1}{3}$ нь пирамидад хамаарна.", "The $\\frac{1}{3}$ belongs to pyramids.")), (n(Q(s, 2)), "example", ("Радиусаар үржүүлээгүй байна.", "It was not multiplied by the radius."))],
             (f"Суурийн периметр $P$, өндөр $h$ бол суурийн талбай $\\frac{{1}}{{2}}Pr$, хажуу гадаргуу $Ph = {s}$. $V = \\frac{{1}}{{2}}Pr \\cdot h = \\frac{{1}}{{2}}r \\cdot Ph = \\frac{{1}}{{2}} \\cdot {r} \\cdot {s} = {rat(v)}$.", f"With perimeter $P$ and height $h$, the base has area $\\frac{{1}}{{2}}Pr$ and the lateral surface is $Ph = {s}$. $V = \\frac{{1}}{{2}}Pr \\cdot h = \\frac{{1}}{{2}}r \\cdot Ph = \\frac{{1}}{{2}} \\cdot {r} \\cdot {s} = {rat(v)}$."),
             ("Гурвалжны талбайг периметр ба багтсан тойргийн радиусаар илэрхийлээрэй. Талуудыг нь олох шаардлагагүй.", "Write the area of the triangle with its perimeter and the radius of the inscribed circle. The sides are not needed."), [f"Eq(Rational({a}*{b},2)*Rational({s},{a}+{b}+{c}), {S(v)})", f"Eq(Rational(1,2)*{s}*{r}, {S(v)})"],
             fig=geo_fig({**pts, "t": (q + 0.06 * b, q / 2)}, [seg("A", "B"), seg("B", "C"), seg("C", "A"), circle("O", q), seg("O", "T", dashed=True), note("t", r)], show=("O",), height=170))


@X_.kind("figure", 3, [(3, 1), (5, 1), (6, 2)])
def _(m, s):
    v = m ** 3 - 3 * m * s * s + 2 * s ** 3
    lo, hi = (m - s) // 2, (m + s) // 2
    mid = lambda t: lo <= t < hi
    cnt = sum(1 for x in range(m) for y in range(m) for z in range(m) if mid(x) + mid(y) + mid(z) < 2)
    assert cnt == v and (m - s) % 2 == 0
    return P(f"${m}$ ирмэгтэй кубын гурван чиглэлд, эсрэг талсуудын голыг холбосон квадрат огтлолтой гурван нүх нэвт гаргав. Нүхний огтлолын тал ${s}$. Нүхнүүд кубын төвд огтлолцоно. Үлдсэн биетийн эзэлхүүнийг олоорой.", f"Three square holes are cut straight through a cube with edge ${m}$, one in each direction, from the middle of a face to the middle of the opposite face. The side of each square is ${s}$. The holes meet at the centre of the cube. Find the volume of the solid that is left.",
             n(v), [(n(m ** 3 - 3 * m * s * s), "example", ("Гурван нүхний огтлолцсон хэсгийг гурван удаа хасжээ.", "The part where the three holes meet was taken away three times.")), (n(m ** 3 - 3 * m * s * s + s ** 3), "example", ("Огтлолцсон хэсгийг гурван удаа хассан. Нэг биш, хоёр удаа буцааж нэмнэ.", "The common part was taken away three times. It must be added back twice, not once.")), (n(m ** 3 - m * s * s), "example", ("Зөвхөн нэг нүхийг хасжээ.", "Only one hole was taken away.")), (n(m ** 3 - s ** 3), "example", ("Зөвхөн төвийн кубыг хасжээ.", "Only the cube in the centre was taken away."))],
             (f"Нэг нүх ${m} \\cdot {s}^2 = {m*s*s}$. Гурвуулаа төвийн ${s}^3 = {s**3}$ эзэлхүүнтэй кубыг дундаа агуулна. Нүхнүүдийн нийт эзэлхүүн $3 \\cdot {m*s*s} - 2 \\cdot {s**3} = {3*m*s*s - 2*s**3}$. Үлдсэн нь ${m**3} - {3*m*s*s - 2*s**3} = {v}$.", f"One hole is ${m} \\cdot {s}^2 = {m*s*s}$. All three share the cube in the centre, whose volume is ${s}^3 = {s**3}$. Together the holes take $3 \\cdot {m*s*s} - 2 \\cdot {s**3} = {3*m*s*s - 2*s**3}$. What is left is ${m**3} - {3*m*s*s - 2*s**3} = {v}$."),
             ("Төвийн куб хэдэн нүхэнд хамаарах вэ?", "How many of the holes does the cube in the centre belong to?"), [f"Eq({m}**3 - (3*{m}*{s}**2 - 2*{s}**3), {cnt})"], fig=grid_box(m, m, m, holes=s, height=200))


@X_.kind("figure", 3, [(3, 2, "\\frac{4}{5}", Q(4, 5)), (2, 3, "\\frac{9}{10}", Q(9, 10)), (3, 4, "\\frac{16}{17}", Q(16, 17))])
def _(a, k, ct, cv):
    h = k * a
    v = a * a * h
    assert Q(h * h, a * a + h * h) == cv
    pts, faces = box3(a, a, h)
    return P(f"Зурагт квадрат суурьтай шулуун призм өгөв. $AB = {a}$, $\\cos\\angle B_1AD_1 = {ct}$. Призмийн эзэлхүүнийг олоорой.", f"The figure shows a right prism with a square base. $AB = {a}$ and $\\cos\\angle B_1AD_1 = {ct}$. Find the volume of the prism.",
             n(v), [(n(a ** 3), "example", ("Призмийг куб гэж үзжээ. Кубын хувьд $\\angle B_1AD_1 = 60^\\circ$, косинус нь $\\frac{1}{2}$.", "The prism was taken for a cube. In a cube $\\angle B_1AD_1 = 60^\\circ$, with cosine $\\frac{1}{2}$.")), (s_(a ** 3, k * k + 1), "edge-as-height", ("Өндрийн оронд $AB_1$ диагоналийг авчээ.", "The diagonal $AB_1$ was used in place of the height.")), (n(v * h), "no-root", ("$h$-ийн оронд $h^2$-ыг үржүүлжээ.", "$h^2$ was used in place of $h$.")), (n(Q(v, 3)), "example", ("$\\frac{1}{3}$ нь пирамидад хамаарна.", "The $\\frac{1}{3}$ belongs to pyramids."))],
             (f"$AB_1 = AD_1 = x$ гэвэл $x^2 = {a*a} + h^2$. $B_1D_1^2 = {2*a*a}$. Косинусын теоремоор ${2*a*a} = 2x^2 - 2x^2 \\cdot {ct}$, $x^2 = {a*a + h*h}$. $h^2 = {a*a + h*h} - {a*a} = {h*h}$, $h = {h}$. $V = {a*a} \\cdot {h} = {v}$.", f"Let $AB_1 = AD_1 = x$, so $x^2 = {a*a} + h^2$. $B_1D_1^2 = {2*a*a}$. By the cosine rule ${2*a*a} = 2x^2 - 2x^2 \\cdot {ct}$, so $x^2 = {a*a + h*h}$. $h^2 = {a*a + h*h} - {a*a} = {h*h}$ and $h = {h}$. $V = {a*a} \\cdot {h} = {v}$."),
             ("$AB_1D_1$ адил хажуут гурвалжинд косинусын теорем хэрэглээрэй.", "Use the cosine rule in the isosceles triangle $AB_1D_1$."), [f"Eq(Matrix([{a},0,{h}]).dot(Matrix([0,{a},{h}]))/(Matrix([{a},0,{h}]).norm()*Matrix([0,{a},{h}]).norm()), {S(cv)})", f"Eq({a}**2*{h}, {v})"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcd"), extra=[seg("A", "b", color="accent"), seg("A", "d", dashed=True, color="accent"), seg("b", "d", color="accent")], height=230))


@X_.kind("figure", 3, [2, 4, 6])
def _(a):
    k = Q(a ** 3, 2)
    B_, D1 = (a, 0), (a / 2, a * sqrt(3) / 2)
    up = (a / 2, a * sqrt(3) / 6, a * sqrt(2 / 3))
    pts, faces = slid([(0, 0), B_, (B_[0] + D1[0], D1[1]), D1], up)
    pts["O"] = (a / 2, a * sqrt(3) / 6, 0)
    for v_ in ("B", "D", "a"):
        same(sum(t * t for t in pts[v_]), a * a)
    same(sum((p - q) ** 2 for p, q in zip(pts["a"], pts["B"])), a * a), same(sum((p - q) ** 2 for p, q in zip(pts["a"], pts["D"])), a * a)
    return P(f"Зурагт бүх ирмэг нь ${a}$ байх параллелепипед өгөв. $\\angle BAD = \\angle BAA_1 = \\angle DAA_1 = 60^\\circ$. Эзэлхүүнийг олоорой. {RAD[0]}", f"The figure shows a parallelepiped whose edges are all ${a}$. $\\angle BAD = \\angle BAA_1 = \\angle DAA_1 = 60^\\circ$. Find its volume. {RAD[1]}",
             s_(k, 2), [(s_(k, 3), "edge-as-height"), (s_(k / 2, 2), "example", ("Ромбын оронд $ABD$ гурвалжны талбайг авчээ.", "The area of triangle $ABD$ was used instead of the rhombus.")), (n(Q(3, 4) * a ** 3), "example", ("Өндрийг $AA_1 \\sin 60^\\circ$ гэж авчээ. Гэвч $60^\\circ$ нь $AA_1$ ба суурийн хавтгайн хоорондох өнцөг биш.", "The height was taken as $AA_1 \\sin 60^\\circ$. But $60^\\circ$ is not the angle between $AA_1$ and the plane of the base."))],
             (f"$A$, $B$, $D$ цэгүүд $A_1$-ээс ${a}$ зайд оршино. Иймд $A_1$-ээс буулгасан перпендикуляр ${a}$ талтай $ABD$ гурвалжны төв $O$-д бууна. $AO = {sr(Q(a, 3), 3)}$, $h^2 = {a*a} - {rat(Q(a*a, 3))} = {rat(Q(2*a*a, 3))}$, $h = {sr(Q(a, 3), 6)}$. Ромбын талбай ${sr(Q(a*a, 2), 3)}$. $V = {sr(Q(a*a, 2), 3)} \\cdot {sr(Q(a, 3), 6)} = {sr(k, 2)}$.", f"The points $A$, $B$, $D$ are all ${a}$ away from $A_1$. So the perpendicular from $A_1$ falls on the centre $O$ of triangle $ABD$, which has side ${a}$. $AO = {sr(Q(a, 3), 3)}$, $h^2 = {a*a} - {rat(Q(a*a, 3))} = {rat(Q(2*a*a, 3))}$, $h = {sr(Q(a, 3), 6)}$. The rhombus has area ${sr(Q(a*a, 2), 3)}$. $V = {sr(Q(a*a, 2), 3)} \\cdot {sr(Q(a, 3), 6)} = {sr(k, 2)}$."),
             ("$A_1B$ ба $A_1D$ хэрчмийн уртыг олоорой. $A_1$-ийн яг доор ямар цэг байх вэ?", "Find the lengths of $A_1B$ and $A_1D$. What point is right under $A_1$?"), [f"Eq(sqrt(Matrix([[1,Rational(1,2),Rational(1,2)],[Rational(1,2),1,Rational(1,2)],[Rational(1,2),Rational(1,2),1]]).det())*{a}**3, {S(k)}*sqrt(2))"],
             fig=poly3_fig(pts, faces, letters=L("ABCDabcd"), height=190))


PARTS = [A, B, C, D_, E, G_, H_, I_, X_]
