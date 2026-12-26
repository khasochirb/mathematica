# -*- coding: utf-8 -*-
"""Solid Geometry · Lines and planes in space.

Skill: say how lines and planes lie to each other, and turn a question about a
distance or an angle in space into one right triangle in one plane.
What goes wrong: lines that do not meet are called parallel, a drawing is
trusted, one right angle is taken for a perpendicular to the plane, a slanted
segment is taken for the distance, the angle of a line with a plane is measured
to a line that is not its projection, a dihedral angle is measured with rays
that are not perpendicular to the edge.
Can do it: finds the foot, the projection or the common perpendicular in a cube,
a prism, a pyramid or a folded sheet, says why it is the right one, and
calculates with it.
"""
from itertools import combinations

import sympy as sp

from bank_kit import F, P, Part, Q, S, ang, flat, geo_fig, note, poly3_fig, polygon, prism3, pyramid3, rat, seg, table

UNIT, PREFIX = "lines-and-planes-in-space", "sol-lp"
TITLE = ("Огторгуй дахь шулуун ба хавтгай", "Lines & Planes in Space")
BLURB = ("Хавтгайнууд хэрхэн огтлолцох, солбисон шулуун, хавтгайд перпендикуляр, гурван перпендикулярын теорем, цэгээс хавтгай хүртэлх зай, шулуун ба хавтгайн хоорондох өнцөг, хоёр талст өнцөг.",
         "How planes meet, skew lines, perpendiculars to a plane, the theorem of three perpendiculars, distances to a plane, the angle between a line and a plane, and dihedral angles.")
MASTERY = {
    "skill": ("Огторгуй дахь зай, өнцгийг олохын тулд перпендикуляр ба проекцыг байгуулж, нэг хавтгай дахь тэгш өнцөгт гурвалжинд шилжүүлнэ.",
              "To find a distance or an angle in space, draw the perpendicular and the projection and pass to a right triangle in one plane."),
    "mistakes": [
        ("Огтлолцохгүй хоёр шулууныг шууд параллель гэж үзэх.", "Calling two lines parallel just because they do not meet."),
        ("Зураг дээр огтлолцож харагдсан шулуунуудыг огторгуйд ч огтлолцоно гэж үзэх.", "Believing that lines meet in space because they cross in the drawing."),
        ("Хавтгайн нэг шулуунд перпендикуляр бол хавтгайд перпендикуляр гэж дүгнэх.", "Taking a line for perpendicular to a plane after checking only one line of the plane."),
        ("Налуу хэрчмийн уртыг хавтгай хүртэлх зай гэж авах.", "Taking the length of a slanted segment for the distance to the plane."),
        ("Шулуун ба хавтгайн өнцгийг проекц биш шулуунтай хэмжих.", "Measuring the angle of a line with a plane to a line that is not its projection."),
        ("Хоёр талст өнцгийг ирмэгт перпендикуляр биш цацрагаар хэмжих.", "Measuring a dihedral angle with rays that are not perpendicular to the edge."),
    ],
    "canDo": ("Куб, призм, пирамид эсвэл нугалсан хуудсан дээр хэрэгтэй перпендикуляр, проекцыг олж, яагаад тэр болохыг тайлбарлаад зай, өнцгийг бодно.",
              "In a cube, a prism, a pyramid or a folded sheet, find the perpendicular or projection that is needed, say why it is the right one, and calculate the distance or angle."),
}


# ------------------------------------------------------------- numbers
def tx(v):
    """An exact number whose square is rational: 6, \\frac{12}{5}, 3\\sqrt{2}, \\frac{\\sqrt{3}}{3}."""
    v = sp.sympify(v)
    q = sp.Rational(sp.nsimplify(sp.simplify(v ** 2)))
    if q == 0:
        return "0"
    m, a = q.p * q.q, 1
    d = 2
    while d * d <= m:
        while m % (d * d) == 0:
            m, a = m // (d * d), a * d
        d += 1
    c = Q(a, q.q)
    if m == 1:
        return rat(c)
    top = ("" if c.p == 1 else str(c.p)) + f"\\sqrt{{{m}}}"
    return top if c.q == 1 else F(top, c.q)


def n(v):
    return f"${tx(v)}$"


def w(v, mn, en, tag="wrong-length"):
    """A wrong answer with its own sentence; a number is printed as an exact one."""
    return (v if isinstance(v, (str, tuple)) else n(v), tag, (mn, en))


def deg(v):
    return f"${v}^\\circ$"


rt = sp.sqrt
rad = lambda d: sp.pi * d / 180
sn, cs, tn = (lambda f: (lambda d: f(rad(d))))(sp.sin), (lambda f: (lambda d: f(rad(d))))(sp.cos), (lambda f: (lambda d: f(rad(d))))(sp.tan)


# ------------------------------------------- exact space geometry, to prove the keys
def vec(p, q):
    return sp.Matrix(q) - sp.Matrix(p)


def dist(p, q):
    return vec(p, q).norm()


def d_line(p, a, b):
    return vec(a, p).cross(vec(a, b)).norm() / vec(a, b).norm()


def d_plane(p, a, b, c):
    m = vec(a, b).cross(vec(a, c))
    return abs(vec(a, p).dot(m)) / m.norm()


def d_skew(a, b, c, d):
    m = vec(a, b).cross(vec(c, d))
    return abs(vec(a, c).dot(m)) / m.norm()


def cos_lines(a, b, c, d):
    u, v = vec(a, b), vec(c, d)
    return abs(u.dot(v)) / (u.norm() * v.norm())


def sin_plane(a, b, p, q, r):
    u, m = vec(a, b), vec(p, q).cross(vec(p, r))
    return abs(u.dot(m)) / (u.norm() * m.norm())


def cos_planes(f, g):
    u, v = (vec(x[0], x[1]).cross(vec(x[0], x[2])) for x in (f, g))
    return abs(u.dot(v)) / (u.norm() * v.norm())


def same(x, y):
    assert sp.simplify(sp.sympify(x) - y) == 0, (x, y)


def coplanar(a, b, c, d):
    return sp.simplify(vec(a, b).cross(vec(a, c)).dot(vec(a, d))) == 0


def relation(a, b, c, d):
    """How the LINES ab and cd lie: parallel, meet or skew."""
    if vec(a, b).cross(vec(c, d)).norm() == 0:
        return "parallel"
    return "meet" if coplanar(a, b, c, d) else "skew"


# ------------------------------------------------------------- figures
SUB = {**{k: k for k in "ABCDEFKLMNOPSH"}, **{k.lower(): k + "₁" for k in "ABCDEF"}}
BF = ["ABCD", "abcd", "ABba", "BCcb", "CDdc", "DAad"]


def box(x=4, y=4, z=4):
    """A … D below, a … d (A₁ … D₁) above; A in front on the left, B in front on the right, C behind B."""
    return dict(A=(0, 0, 0), B=(x, 0, 0), C=(x, y, 0), D=(0, y, 0), a=(0, 0, z), b=(x, 0, z), c=(x, y, z), d=(0, y, z))


def solid(pts, faces, lines=(), show=None, labels=None, extra=(), height=200):
    """poly3_fig with inner lines that are dashed by themselves unless they lie on a face in sight.
    lines: "ac" or (p, q, {options}); show: the lettered points (all corners when None)."""
    fp = {k: [float(t) for t in p] for k, p in pts.items()}
    corners = [k for k in pts if any(k in f for f in faces)]
    mid = [sum(fp[k][i] for k in corners) / len(corners) for i in range(3)]
    sight = []
    for f in faces:
        a, b, c = (fp[k] for k in tuple(f)[:3])
        u, v = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
        m = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
        s = sum(m[i] * (a[i] - mid[i]) for i in range(3))
        if (m[0] * 0.42 - m[1] + m[2] * 0.34) * s > 1e-9:
            sight.append((m, a))
    on = lambda k, m, a: abs(sum(m[i] * (fp[k][i] - a[i]) for i in range(3))) < 1e-6
    objs = []
    for ln in lines:
        p, q, kw = ln[0], ln[1], dict(ln[2]) if len(ln) > 2 and isinstance(ln[2], dict) else {}
        if not any(on(p, m, a) and on(q, m, a) for m, a in sight):
            kw.setdefault("dashed", True)
        objs.append(seg(p, q, **kw))
    show = corners if show is None else show
    f = poly3_fig(fp, faces, labels=labels, letters={k: SUB.get(k, k) for k in show}, extra=[*extra, *objs], height=height)
    # a shaded plane inside the solid has a dashed outline; a hidden edge under it is drawn once
    rim = {frozenset(e) for o in extra if o["kind"] == "polygon" for e in zip(o["points"], o["points"][1:] + o["points"][:1])}
    f["geo"]["objects"] = [o for o in f["geo"]["objects"] if not (o["kind"] == "segment" and o.get("dashed") and frozenset((o["from"], o["to"])) in rim)]
    return f


def shade(*names):
    return polygon(*names, fill=True, dashed=True)


ACC = {"color": "accent"}


def acc(*names):
    return [(a, b, ACC) for a, b in names]


def space(pts, objs, show, labels=None, height=190, sheet=None, name="α"):
    """A drawing in space without a solid. sheet=(x0, x1, y0, y1): the piece of the plane z = 0, with its name near its right end.
    labels: {(p, q, side): text}, side 1 = left of the way from p to q on the page, -1 = right."""
    page = {k: flat(p) for k, p in pts.items()}
    head = []
    if sheet:
        x0, x1, y0, y1 = sheet
        c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        page.update({f"s{i}_": flat((*q, 0)) for i, q in enumerate(c)})
        head = [polygon("s0_", "s1_", "s2_", "s3_")]
        page["n_"] = flat((x1 - 0.05 * (x1 - x0), y0 + 0.42 * (y1 - y0), 0))
        head.append(note("n_", name))
    xs, ys = zip(*page.values())
    px = max((max(xs) - min(xs)) / 250, (max(ys) - min(ys)) / (height - 30))
    notes = []
    for i, ((p, q, side), t) in enumerate((labels or {}).items()):
        (x1, y1), (x2, y2) = page[p], page[q]
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        nx, ny = -(y2 - y1) / d * side, (x2 - x1) / d * side
        far = (8 + 3.4 * len(str(t)) * abs(nx) + 3 * abs(ny)) * px
        page[f"l{i}_"] = ((x1 + x2) / 2 + nx * far, (y1 + y2) / 2 + ny * far)
        notes.append(note(f"l{i}_", t))
    f = geo_fig(page, [*head, *objs, *notes], show=list(show), height=height)
    for p in f["geo"]["points"]:
        if p["id"] in show:
            p["label"] = SUB.get(p["id"], p["id"])
    return f


CUBE = "$ABCDA_1B_1C_1D_1$"
ROOT = ("Хариуд язгуур гарвал хураангуйлж бичээрэй.", "If the answer has a root, write it in simplest form.")


def L3(s):
    """'aC' -> A_1C, for maths."""
    return "".join(k if k.isupper() else k.upper() + "_1" for k in s)


def numbered(rows, mn, en):
    """A numbered table in both languages; a row is maths, or a (mn, en) pair."""
    return [table(h, [[f"${i + 1}$", r[j] if isinstance(r, tuple) else r] for i, r in enumerate(rows)]) for j, h in enumerate((["№", mn], ["no.", en]))]


def lst(xs):
    return ", ".join(f"${x}$" for x in xs)


ASN = {"A": ("үргэлж", "always"), "S": ("заримдаа", "sometimes"), "N": ("хэзээ ч үгүй", "never")}


def claim(mn, en, right, no, why, hint, fig=None):
    """How often is it true: always, sometimes, never. no: feedback for the two others and for a guess, in the order A, S, N."""
    rest = [k for k in "ASN" if k != right]
    return P(f"Энэ өгүүлбэр хэр олон тохиолдолд үнэн бэ? «{mn}» Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурван хариултын нэгийг бичээрэй.",
             f"How often is this statement true? “{en}” Write always, sometimes or never.",
             ASN[right], [w(ASN[k], *no[i], tag="always-sometimes-never") for i, k in enumerate(rest)] + [w(("мэдэх боломжгүй", "cannot be known"), "Боломжит байрлалуудыг нэг бүрчлэн үзэхэд хариулт тодорхой болно.", "Go through the possible positions one by one and the answer becomes clear.", tag="always-sometimes-never")],
             why, hint, None, fig=fig)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хавтгайнууд хэрхэн огтлолцох вэ", "Planes and how they meet"),
         ("Хавтгай ба шулуун зурагт харагдаж байгаагаас цааш төгсгөлгүй үргэлжилнэ гэдгийг санаарай.", "Remember that a plane and a line go on without end, beyond what the figure shows."),
         ("Хавтгайг юу тодорхойлдог, шулуун ба хавтгай хэрхэн байрлахыг мэдэж тоолох, байгуулах.", "Know what fixes a plane and how lines and planes can lie, and use it to count and construct."),
         ("Нэг шулуун дээр оршихгүй гурван цэг нэг хавтгай тодорхойлно. Шулуун хавтгайд оршино, эсвэл түүнтэй параллель, эсвэл яг нэг цэгээр огтлолцоно. Огтлолцсон хоёр хавтгай нэг шулуунаар огтлолцоно.",
          "Three points that are not on one line fix one plane. A line lies in a plane, is parallel to it, or meets it in exactly one point. Two planes that meet do so in a line."))


@A.kind("figure", 1, [("AB",), ("AC",), ("Ac",)])
def _(t):
    p, q = t
    v = sum(1 for f in BF if p not in f and q not in f)
    both = sum(1 for f in BF if p in f and q in f)
    a, b = f"${L3(p)}$", f"${L3(q)}$"
    return P(f"Зурагт {CUBE} куб (шоо) өгөв. Кубын зургаан талсын хэд нь {a}, {b} хоёр оройн алийг нь ч агуулахгүй вэ?", f"The figure shows the cube {CUBE}. How many of its six faces contain neither of the vertices {a} and {b}?",
             n(v), [w(6 - v, "Энэ нь хоёр оройн ядаж нэгийг агуулсан талсын тоо. Үлдсэнийг нь олоорой.", "That counts the faces that contain at least one of the two vertices. Find how many are left."),
                    w(3, "Зөвхөн нэг оройг тооцжээ. Хоёр оройг зэрэг шалгаарай.", "Only one vertex was looked at. Check both vertices."),
                    w(0, "Хоёр оройд хүрсэн талсыг хоёр удаа хасжээ.", "A face that contains both vertices was taken away twice."),
                    w(1, "Талс бүрийг дахин шалгаарай. Эсрэг талс бүр хоёр оройн нэгийг агуулж байна.", "Check every face again. Each face of an opposite pair contains one of the two vertices.")],
             (f"Орой бүр $3$ талсад оршино. {a} ба {b} хоёуланг агуулсан талс ${both}$ байна. Ядаж нэгийг агуулсан талс $3 + 3 - {both} = {6-v}$ тул $6 - {6-v} = {v}$.", f"Every vertex lies on $3$ faces. The number of faces that contain both {a} and {b} is ${both}$. So $3 + 3 - {both} = {6-v}$ faces contain at least one, and $6 - {6-v} = {v}$."),
             ("Орой бүрд хэдэн талс нийлдэг вэ? Хоёуланг нь агуулсан талс бий юү?", "How many faces meet at a vertex? Is there a face that contains both?"), [f"Eq(6 - (3 + 3 - {both}), {v})"], fig=solid(box(), BF))


@A.kind("figure", 2, [("KL", 2), ("AC", 4), ("Ac", 6)])
def _(t, v):
    pts = {**box(), "K": (0, 0, 2), "L": (4, 0, 2)}
    p, q = (pts[k] for k in t)
    kinds = []
    for f in BF:
        u = [coplanar(*(pts[k] for k in f[:3]), x) for x in (p, q)]
        par = sp.simplify(vec(p, q).dot(vec(pts[f[0]], pts[f[1]]).cross(vec(pts[f[0]], pts[f[2]])))) == 0
        kinds.append("in" if all(u) else "par" if par else "one")
    assert kinds.count("one") == v
    line = f"${L3(t)}$"
    giv = ("$K$ ба $L$ нь $AA_1$, $BB_1$ ирмэгийн дундаж цэг. ", "$K$ and $L$ are the midpoints of the edges $AA_1$ and $BB_1$. ") if t == "KL" else ("", "")
    why = {"KL": ("$KL$ шулуун $ABB_1A_1$ хавтгайд оршино. $AB$ шулуунтай параллель тул дээд, доод, ар талсын хавтгайтай параллель. Зүүн талсын хавтгайг $K$ цэгт, баруун талсынхыг $L$ цэгт огтолно. Нийт $2$ хавтгай.", "The line $KL$ lies in the plane $ABB_1A_1$. It is parallel to $AB$, so it is parallel to the planes of the top, bottom and back faces. It meets the plane of the left face at $K$ and of the right face at $L$. That makes $2$ planes."),
           "AC": ("$AC$ шулуун $ABCD$ хавтгайд оршино, $A_1B_1C_1D_1$ хавтгайтай параллель. Үлдсэн $4$ хавтгайн хоёрыг нь $A$ цэгт, хоёрыг нь $C$ цэгт огтолно.", "The line $AC$ lies in the plane $ABCD$ and is parallel to the plane $A_1B_1C_1D_1$. Of the other $4$ planes it meets two at $A$ and two at $C$."),
           "Ac": ("$AC_1$ шулуун аль ч талсад оршихгүй, алинтай нь ч параллель биш. $A$ цэгт гурван хавтгай, $C_1$ цэгт гурван хавтгайг огтолно: $3 + 3 = 6$.", "The line $AC_1$ lies in no face and is parallel to none. It meets three planes at $A$ and three at $C_1$: $3 + 3 = 6$.")}[t]
    wr = {"KL": [w(3, "Энэ нь $KL$ шулуунтай параллель хавтгайн тоо.", "That is the number of planes parallel to the line $KL$."), w(1, "Энэ нь $KL$ шулууныг бүхэлд нь агуулсан хавтгайн тоо.", "That is the number of planes that contain the whole line $KL$."), w(0, "$K$ ба $L$ цэгээр ямар талсууд дайрч байна вэ?", "What faces pass through $K$ and $L$?")],
          "AC": [w(2, "Шулуун хавтгайг хоёр цэгт огтолж байгаа ч цэг бүрээр хоёр хавтгай дайрна.", "The line meets the planes at two points, but two of them pass through each point."), w(5, "$ABCD$ ба $A_1B_1C_1D_1$ хавтгай хоёулаа хасагдана.", "Both the planes $ABCD$ and $A_1B_1C_1D_1$ drop out."), w(6, "$AC$ шулууныг агуулсан хавтгай, түүнтэй параллель хавтгай бас бий.", "One plane contains the line $AC$ and one is parallel to it.")],
          "Ac": [w(2, "$A$ ба $C_1$ цэг бүрээр гурван хавтгай дайрна.", "Three planes pass through each of the points $A$ and $C_1$."), w(3, "Зөвхөн нэг төгсгөлийн цэг дээр тоолжээ.", "Only one of the two end points was counted."), w(4, "$AC_1$ шулуунтай параллель талс байна уу? Талс бүрийг шалгаарай.", "Is any face parallel to the line $AC_1$? Check every face.")]}[t]
    return P(f"Зурагт {CUBE} куб өгөв. {giv[0]}Кубын талсуудыг хавтгай болгон үргэлжлүүлэв. {line} шулуун энэ зургаан хавтгайн хэдтэй нь яг нэг цэгээр огтлолцох вэ?", f"The figure shows the cube {CUBE}. {giv[1]}The faces of the cube are extended to planes. How many of these six planes does the line {line} meet in exactly one point?",
             n(v), wr, why, ("Хавтгай бүрийн хувьд гурван боломжийн аль нь болохыг тогтоогоорой: шулуун түүнд оршино, параллель, эсвэл огтолно.", "For each plane, decide among three cases: the line lies in it, is parallel to it, or meets it."),
             [f"Eq(6 - {kinds.count('in')} - {kinds.count('par')}, {v})"], fig=solid({k: x for k, x in pts.items() if t == "KL" or k not in "KL"}, BF, acc(t), show=[k for k in pts if t == "KL" or k not in "KL"]))


@A.kind("figure", 2, [(4,), (5,), (6,)])
def _(k):
    spots = [(1.6, 0.8), (6.6, 0.7), (7.2, 3.2), (2.6, 3.6), (4.2, 1.9), (4.4, 4.2)]
    spots = spots[:k]
    for t in combinations(spots, 3):
        assert (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) != (t[1][1] - t[0][1]) * (t[2][0] - t[0][0])
    names = "ABCDEF"[:k]
    pts = {**{c: (x, y, 0) for c, (x, y) in zip(names, spots)}, "P": (4.4, 2.4, 3.4)}
    v = k * (k - 1) // 2 + 1
    return P(f"Зурагт $\\alpha$ хавтгай дээр ${k}$ цэг байна. Тэдгээрийн дурын гурав нь нэг шулуун дээр оршихгүй. $P$ цэг $\\alpha$ хавтгайн гадна оршино. Зургийн цэгүүдээс ядаж гурвыг нь дайрсан хэдэн өөр хавтгай байх вэ?", f"The figure shows ${k}$ points in the plane $\\alpha$. No three of them are on one line. The point $P$ is outside the plane $\\alpha$. How many different planes pass through at least three of all these points?",
             n(v), [w(v - 1, "$P$ цэгийг дайрсан хавтгайнуудыг зөв тоолжээ. $\\alpha$ хавтгай өөрөө үлджээ.", "The planes through $P$ are counted rightly. The plane $\\alpha$ itself is missing.", tag="miscount"),
                    w(sp.binomial(k + 1, 3), "$\\alpha$ хавтгай дээрх гурван цэг бүр шинэ хавтгай өгөхгүй. Тэд бүгд нэг $\\alpha$ хавтгайг өгнө.", "Three points in $\\alpha$ do not give a new plane each time. They all give the one plane $\\alpha$.", tag="miscount"),
                    w(k + 1, "$P$ ба $\\alpha$ дээрх нэг цэг хавтгай тодорхойлохгүй. Дахиад нэг цэг хэрэгтэй.", "$P$ and one point of $\\alpha$ do not fix a plane. One more point is needed.", tag="miscount")],
             (f"$P$ цэгийг дайрсан хавтгайг $\\alpha$ дээрх хоёр цэг тодорхойлно: $\\frac{{{k} \\cdot {k-1}}}{{2}} = {v-1}$. Үүн дээр $\\alpha$ хавтгайг нэмнэ: ${v-1} + 1 = {v}$.", f"A plane through $P$ is fixed by two of the points in $\\alpha$: $\\frac{{{k} \\cdot {k-1}}}{{2}} = {v-1}$. Add the plane $\\alpha$ itself: ${v-1} + 1 = {v}$."),
             ("$P$ цэгийг дайрсан ба дайраагүй хавтгайг тусад нь тоолоорой.", "Count the planes that pass through $P$ and those that do not separately."), [f"Eq(binomial({k}, 2) + 1, {v})"],
             fig=space(pts, [], [*names, "P"], sheet=(0, 9, 0, 5)))


@A.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    if i == 1:
        pts, faces = prism3(3, 4, 4)
        fig = solid(pts, faces, show="ABCabc")
        q = ("$ABCA_1B_1C_1$ гурвалжин призмийн $ABB_1A_1$, $BCC_1B_1$, $CAA_1C_1$ гурван хажуу талсыг", "The three side faces $ABB_1A_1$, $BCC_1B_1$ and $CAA_1C_1$ of the triangular prism $ABCA_1B_1C_1$")
        v = 7
        why = ("Гурван хавтгай $AA_1$, $BB_1$, $CC_1$ гурван параллель шулуунаар огтлолцоно. Дээрээс нь харвал гурвалжны гурван талыг үргэлжлүүлсэнтэй адил: дотор $1$, талуудын цаана $3$, оройнуудын цаана $3$ хэсэг. $1 + 3 + 3 = 7$.", "The three planes meet in the three parallel lines $AA_1$, $BB_1$ and $CC_1$. Seen from above it is like extending the three sides of a triangle: $1$ part inside, $3$ beyond the sides and $3$ beyond the vertices. $1 + 3 + 3 = 7$.")
        wr = [w(8, "Гурав дахь хавтгай эхний хоёрын үүсгэсэн дөрвөн хэсгийн бүгдийг огтлохгүй.", "The third plane does not cut all four parts made by the first two.", tag="miscount"), w(4, "Оройнуудын цаад талын гурван хэсгийг орхижээ.", "The three parts beyond the vertices are missing.", tag="miscount"), w(6, "Призмийн дотор талын хэсгийг орхижээ.", "The part inside the prism is missing.", tag="miscount")]
        chk = ["Eq(1 + 3 + 3, 7)"]
    else:
        fig = solid(box(), BF)
        if i == 0:
            q = (f"{CUBE} кубын $A$ оройд нийлсэн $ABCD$, $ABB_1A_1$, $ADD_1A_1$ гурван талсыг", f"The three faces $ABCD$, $ABB_1A_1$ and $ADD_1A_1$ that meet at the vertex $A$ of the cube {CUBE}")
            v = 8
            why = ("Эхний хавтгай огторгуйг $2$ хэсэгт хуваана. Хоёр дахь нь хоёуланг нь огтолж $4$ болгоно. Гурав дахь нь дөрвүүлэнг нь огтолж $8$ болгоно.", "The first plane cuts space into $2$ parts. The second cuts both of them, which makes $4$. The third cuts all four, which makes $8$.")
            wr = [w(6, "Хавтгай нэмэхэд хэсгийн тоо $2$-оор нэмэгдэх албагүй. Огтлогдсон хэсэг бүр хоёр болно.", "A new plane need not add only $2$ parts. Every part that it cuts becomes two.", tag="miscount"), w(4, "Энэ нь хоёр хавтгайн үүсгэх хэсгийн тоо.", "That is the number of parts made by two planes.", tag="miscount"), w(7, "$A$ оройн эргэн тойрны бүх хэсгийг дахин тоолоорой. Нэг нь дутуу байна.", "Count all the parts around the vertex $A$ again. One is missing.", tag="miscount")]
            chk = ["Eq(2**3, 8)"]
        else:
            q = (f"{CUBE} кубын $ABCD$, $A_1B_1C_1D_1$, $ABB_1A_1$ гурван талсыг", f"The three faces $ABCD$, $A_1B_1C_1D_1$ and $ABB_1A_1$ of the cube {CUBE}")
            v = 6
            why = ("$ABCD$ ба $A_1B_1C_1D_1$ хавтгай параллель тул огторгуйг $3$ давхарга болгоно. $ABB_1A_1$ хавтгай давхарга бүрийг хоёр хуваана: $3 \\cdot 2 = 6$.", "The planes $ABCD$ and $A_1B_1C_1D_1$ are parallel, so they cut space into $3$ layers. The plane $ABB_1A_1$ cuts each layer in two: $3 \\cdot 2 = 6$.")
            wr = [w(8, "Параллель хоёр хавтгай огторгуйг $4$ биш, $3$ хэсэгт хуваана.", "Two parallel planes cut space into $3$ parts, not $4$.", tag="miscount"), w(4, "$ABB_1A_1$ хавтгай нэг биш, бүх гурван давхаргыг огтолно.", "The plane $ABB_1A_1$ cuts all three layers, not just one.", tag="miscount"), w(3, "Энэ нь зөвхөн параллель хоёр хавтгайн үүсгэх хэсгийн тоо.", "That counts only the parts made by the two parallel planes.", tag="miscount")]
            chk = ["Eq(3*2, 6)"]
    return P(f"Зурагт үзүүлсэн {q[0]} хавтгай болгон үргэлжлүүлэв. Энэ гурван хавтгай огторгуйг хэдэн хэсэгт хуваах вэ?", f"{q[1]} in the figure are extended to planes. Into how many parts do these three planes divide space?",
             n(v), wr, why, ("Хавтгайг нэг нэгээр нь нэмээд, шинэ хавтгай хэдэн хэсгийг огтлохыг тоолоорой.", "Add the planes one at a time and count how many parts the new plane cuts."), chk, fig=fig)


@A.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return claim(*[
        ("Огторгуйн өөр өөр дөрвөн цэг нэг хавтгайд оршино.", "Four different points of space lie in one plane.", "S",
         [("Гурвалжин суурьтай пирамидын дөрвөн оройг авч үзээрэй.", "Think of the four vertices of a triangular pyramid."), ("Кубын нэг талсын дөрвөн оройг авч үзээрэй.", "Think of the four vertices of one face of a cube.")],
         ("Кубын нэг талсын дөрвөн орой нэг хавтгайд оршино. Гурвалжин суурьтай пирамидын дөрвөн орой нэг хавтгайд оршихгүй.", "The four vertices of one face of a cube lie in one plane. The four vertices of a triangular pyramid do not."), ("Дөрвөн хөлтэй сандал яагаад заримдаа ганхдаг вэ?", "Why does a chair with four legs sometimes wobble?")),
        ("Огторгуйн өөр өөр гурван цэг нэг хавтгайд оршино.", "Three different points of space lie in one plane.", "A",
         [("Гурван цэг нэг шулуун дээр байсан ч тэр шулууныг агуулсан хавтгай олдоно.", "Even if the three points are on one line, some plane contains that line."), ("Гурвалжны гурван оройг дайрсан хавтгай байдаг.", "There is a plane through the three vertices of a triangle.")],
         ("Нэг шулуун дээр оршихгүй гурван цэгийг дайрсан яг нэг хавтгай бий. Нэг шулуун дээр орших гурван цэгийг дайрсан хавтгай төгсгөлгүй олон.", "Through three points that are not on one line there is exactly one plane. Through three points on one line there are infinitely many."), ("Гурван цэг нэг шулуун дээр байх тохиолдлыг бас үзээрэй.", "Look at the case with all three points on one line too.")),
        ("Ялгаатай хоёр хавтгай яг нэг нийтлэг цэгтэй байна.", "Two different planes have exactly one point in common.", "N",
         [("Нэг нийтлэг цэгтэй бол тэр цэгийг дайрсан бүтэн шулуун нийтлэг болно.", "If they share one point, they share a whole line through that point."), ("Хоёр талс нэг оройгоор л нийлсэн байж болно. Гэвч тэдгээрийг агуулсан хавтгай төгсгөлгүй үргэлжилнэ.", "Two faces may touch only at a vertex. But the planes that contain them go on without end.")],
         ("Ялгаатай хоёр хавтгай параллель, эсвэл нэг шулуунаар огтлолцоно. Иймээс нийтлэг цэг нь огт байхгүй, эсвэл төгсгөлгүй олон.", "Two different planes are parallel or meet in a line. So they have no common point or infinitely many."), ("Өрөөний хоёр хана юугаар огтлолцдог вэ?", "In what do two walls of a room meet?")),
    ][i])


@A.kind("multi-step", 3, [(6, 4, 1), (6, 5, 2), (9, 5, 2)])
def _(e, p, q):
    v = Q(e * q, p - q)
    assert e > p > q and v.q == 1
    same(d_line((e + v, 0, 0), (0, 0, p), (e, 0, q)), 0)
    pts = {**box(e, e, e), "K": (0, 0, p), "L": (e, 0, q)}
    return P(f"Зурагт ${e}$ ирмэгтэй {CUBE} куб өгөв. $K$ цэг $AA_1$ ирмэг дээр, $L$ цэг $BB_1$ ирмэг дээр оршино. $AK = {p}$, $BL = {q}$. $KL$ шулуун $ABCD$ хавтгайг $X$ цэгт огтолно. $BX$ хэрчмийн уртыг олоорой.", f"The figure shows the cube {CUBE} with edge ${e}$. The point $K$ is on the edge $AA_1$ and the point $L$ is on the edge $BB_1$, with $AK = {p}$ and $BL = {q}$. The line $KL$ pierces the plane $ABCD$ at the point $X$. Find the length of $BX$.",
             n(v), [w(e + v, "Энэ нь $AX$. Түүнээс $AB$-г хасна.", "That is $AX$. Take $AB$ away from it."),
                    w(Q(e * q, p), "$\\frac{BL}{AK}$ харьцаа $\\frac{BX}{AB}$ биш, $\\frac{BX}{AX}$ харьцаатай тэнцүү.", "The ratio $\\frac{BL}{AK}$ equals $\\frac{BX}{AX}$, not $\\frac{BX}{AB}$."),
                    w(p - q, "Энэ нь $K$ ба $L$ цэгийн өндрийн ялгавар.", "That is the difference of the heights of $K$ and $L$.")],
             (f"$KL$ шулуун $ABB_1A_1$ хавтгайд орших тул $X$ цэг $AB$ шулуун дээр байна. $XBL$ ба $XAK$ гурвалжин төсөөтэй: $\\frac{{BX}}{{BX + {e}}} = \\frac{{{q}}}{{{p}}}$. Эндээс ${p} \\cdot BX = {q} \\cdot BX + {e*q}$, $BX = {v}$.", f"The line $KL$ lies in the plane $ABB_1A_1$, so $X$ is on the line $AB$. The triangles $XBL$ and $XAK$ are similar: $\\frac{{BX}}{{BX + {e}}} = \\frac{{{q}}}{{{p}}}$. So ${p} \\cdot BX = {q} \\cdot BX + {e*q}$ and $BX = {v}$."),
             ("$KL$ ба $ABCD$ хавтгайн огтлолцох цэг аль талсын хавтгайд, аль шулуун дээр байх вэ?", "In the plane of what face, and on what line, does the point $X$ lie?"), [f"Eq(Rational({v}, {v}+{e}), Rational({q},{p}))"],
             fig=solid(pts, BF, acc("KL"), show="ABCDabcdKL", labels={("A", "B"): e}))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Параллель ба солбисон шулуун", "Parallel and skew lines"),
         ("Зургаар биш, хоёр шулуун нэг хавтгайд орших эсэхээр нь шийдээрэй.", "Decide by asking if two lines lie in one plane, not by how the drawing looks."),
         ("Огторгуй дахь шулуунуудын байршлыг таньж, параллель шулуун ба хавтгайгаас урт олох.", "Recognise how lines lie in space and find lengths from parallel lines and planes."),
         ("Огтлолцохгүй хоёр шулуун нэг хавтгайд оршвол параллель, оршихгүй бол солбисон. Хавтгайтай параллель шулууныг агуулсан хавтгай анхны хавтгайг огтолбол огтлолын шулуун нь мөн тэр шулуунтай параллель.",
          "Two lines that do not meet are parallel if they lie in one plane and skew if they do not. If a line is parallel to a plane, any plane through the line cuts that plane in a line parallel to it."))


@B.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    if i == 1:
        pts, faces = pyramid3(4, 5, 5)
        keep, base, line = "ABCDS", ("квадрат суурьтай $SABCD$ пирамид", "a pyramid $SABCD$ with a square base"), "SA"
        exact = dict(A=(0, 0, 0), B=(2, 0, 0), C=(2, 2, 0), D=(0, 2, 0), S=(1, 1, 3))
        wr = [w(4, "$AB$, $AD$ шулуун $SA$ шулууныг $A$ цэгт огтолно.", "The lines $AB$ and $AD$ meet the line $SA$ at $A$."), w(7, "$SA$ шулуунтай огтлолцдог шулуунуудыг хасаагүй байна.", "The lines that meet the line $SA$ were not taken away."), w(3, "$SB$, $SC$, $SD$ нь $SA$ шулуунтай $S$ цэгт огтлолцоно.", "$SB$, $SC$ and $SD$ meet the line $SA$ at $S$.")]
        why = ("$SB$, $SC$, $SD$ нь $SA$ шулууныг $S$ цэгт, $AB$, $AD$ нь $A$ цэгт огтолно. Параллель шулуун байхгүй. Үлдсэн $BC$, $CD$ хоёр солбисон: $7 - 5 = 2$.", "$SB$, $SC$ and $SD$ meet the line $SA$ at $S$, and $AB$ and $AD$ meet it at $A$. None is parallel to it. The remaining $BC$ and $CD$ are skew to it: $7 - 5 = 2$.")
    else:
        k = 3 if i == 0 else 6
        pts, faces = prism3(k, 4 if k == 3 else 3, 4)
        keep, line = "ABC" + "abc" if k == 3 else "ABCDEFabcdef", "AB"
        r3 = rt(3)
        flat_ = [(0, 0), (2, 0), (1, r3)] if k == 3 else [(0, 0), (2, 0), (3, r3), (2, 2 * r3), (0, 2 * r3), (-1, r3)]
        exact = {**{c: (*p, 0) for c, p in zip("ABCDEF", flat_)}, **{c: (*p, 3) for c, p in zip("abcdef", flat_)}}
        if k == 3:
            base = ("$ABCA_1B_1C_1$ гурвалжин призм", "a triangular prism $ABCA_1B_1C_1$")
            wr = [w(4, "$A_1B_1$ шулуун $AB$ шулуунтай огтлолцохгүй ч параллель. Солбисон биш.", "The line $A_1B_1$ does not meet $AB$, but it is parallel to it, not skew."), w(2, "Дээд суурийн хоёр ирмэгээс гадна нэг хажуу ирмэг бий.", "Besides two edges of the top base there is a side edge too."), w(8, "$AB$ шулуунтай огтлолцдог ба параллель шулуунуудыг хасаагүй байна.", "The lines that meet $AB$ or are parallel to it were not taken away.")]
            why = ("$A_1B_1$ параллель. $AC$, $BC$, $AA_1$, $BB_1$ нь $AB$ шулууныг огтолно. Үлдсэн $A_1C_1$, $B_1C_1$, $CC_1$ гурав солбисон: $8 - 1 - 4 = 3$.", "$A_1B_1$ is parallel. $AC$, $BC$, $AA_1$ and $BB_1$ meet the line $AB$. The remaining $A_1C_1$, $B_1C_1$ and $CC_1$ are skew: $8 - 1 - 4 = 3$.")
        else:
            base = ("зөв зургаан өнцөгт суурьтай $ABCDEFA_1B_1C_1D_1E_1F_1$ призм", "a prism $ABCDEFA_1B_1C_1D_1E_1F_1$ whose base is a regular hexagon")
            wr = [w(10, "$CD$ ба $EF$ шулуун $AB$ шулуунтай нэг хавтгайд оршино. Үргэлжлүүлбэл огтлолцоно.", "The lines $CD$ and $EF$ lie in one plane with $AB$. When extended, they meet it."), w(4, "Зөвхөн хажуу ирмэгүүдийг тоолжээ. Дээд суурьт бас бий.", "Only the side edges were counted. There are some in the top base too."), w(11, "$DE$, $A_1B_1$, $D_1E_1$ нь $AB$ шулуунтай параллель. Тэднийг хасаарай.", "$DE$, $A_1B_1$ and $D_1E_1$ are parallel to $AB$. Leave them out.")]
            why = ("Доод суурийн ирмэгүүд $AB$ шулуунтай нэг хавтгайд орших тул солбисон биш. Дээд суурьт $A_1B_1$, $D_1E_1$ параллель, үлдсэн $4$ нь солбисон. Хажуу ирмэгээс $CC_1$, $DD_1$, $EE_1$, $FF_1$ солбисон: $4 + 4 = 8$.", "The edges of the bottom base lie in one plane with $AB$, so none is skew to it. In the top base $A_1B_1$ and $D_1E_1$ are parallel and the other $4$ are skew. Of the side edges $CC_1$, $DD_1$, $EE_1$ and $FF_1$ are skew: $4 + 4 = 8$.")
    edges = {tuple(sorted((p, q))) for f in faces for p, q in zip(f, [*f[1:], f[0]])}
    rel = [relation(exact[line[0]], exact[line[1]], exact[p], exact[q]) for p, q in edges if {p, q} != set(line)]
    v = rel.count("skew")
    return P(f"Зурагт {base[0]} өгөв. Бүх ирмэгийг нь шулуун болгон үргэлжлүүлэв. Эдгээрээс хэд нь ${line}$ шулуунтай солбисон вэ?", f"The figure shows {base[1]}. All its edges are extended to lines. How many of these lines are skew to the line ${line}$?",
             n(v), wr, why, (f"${line}$ шулуунтай нэг хавтгайд орших шулуунуудыг эхлээд хасаарай.", f"First leave out the lines that lie in one plane with ${line}$."), [f"Eq({len(edges)} - 1 - {rel.count('parallel')} - {rel.count('meet')}, {v})"],
             fig=solid({k: x for k, x in pts.items() if k in keep}, faces, show=keep, height=200))


@B.kind("reverse", 3, [(0,), (1,), (2,)])
def _(i):
    if i < 2:
        pts, faces, want = box(), BF, "skew" if i == 0 else "parallel"
    else:
        want = "skew"
        faces, pts = ["ABC", "abc", "ABba", "BCcb", "CAac"], dict(A=(0, 0, 0), B=(4, 0, 0), C=(1, 3, 0), a=(0, 0, 4), b=(4, 0, 4), c=(1, 3, 4))
    edges = sorted({tuple(sorted((p, q))) for f in faces for p, q in zip(f, [*f[1:], f[0]])})
    v = sum(relation(*(pts[k] for k in e + g)) == want for e, g in combinations(edges, 2))
    name = (f"{CUBE} кубын", f"the cube {CUBE}") if i < 2 else ("$ABCA_1B_1C_1$ гурвалжин призмийн", "the triangular prism $ABCA_1B_1C_1$")
    wd = ("солбисон", "skew") if want == "skew" else ("параллель", "parallel")
    if i == 0:
        why, wr, chk = ("Ирмэг бүр $4$ ирмэгтэй солбисон. $12 \\cdot 4 = 48$ гэж тоолоход хос бүр хоёр удаа орох тул $48 \\div 2 = 24$.", "Every edge is skew to $4$ others. In $12 \\cdot 4 = 48$ each pair is counted twice, so there are $48 \\div 2 = 24$."), [w(48, "Хос бүрийг хоёр удаа тоолжээ.", "Every pair was counted twice."), w(4, "Энэ нь нэг ирмэгтэй солбисон ирмэгийн тоо.", "That is the number of edges skew to one edge."), w(66, "Энэ нь бүх хосын тоо. Параллель ба огтлолцох хосууд үүнд орсон.", "That is the number of all pairs, with the parallel and the meeting ones.")], ["Eq(Rational(12*4, 2), 24)"]
    elif i == 1:
        why, wr, chk = ("Ирмэг бүр $3$ ирмэгтэй параллель. $12 \\cdot 3 = 36$ гэж тоолоход хос бүр хоёр удаа орох тул $36 \\div 2 = 18$.", "Every edge is parallel to $3$ others. In $12 \\cdot 3 = 36$ each pair is counted twice, so there are $36 \\div 2 = 18$."), [w(36, "Хос бүрийг хоёр удаа тоолжээ.", "Every pair was counted twice."), w(3, "Энэ нь нэг ирмэгтэй параллель ирмэгийн тоо.", "That is the number of edges parallel to one edge."), w(12, "Энэ нь ирмэгийн тоо. Нэг чиглэлийн дөрвөн ирмэгээс хэдэн хос гарах вэ?", "That is the number of edges. How many pairs do the four edges of one direction give?")], ["Eq(3*binomial(4, 2), 18)"]
    else:
        why, wr, chk = ("Суурийн $6$ ирмэг бүр $3$, хажуугийн $3$ ирмэг бүр $2$ ирмэгтэй солбисон. $6 \\cdot 3 + 3 \\cdot 2 = 24$ гэж тоолоход хос бүр хоёр удаа орох тул $24 \\div 2 = 12$.", "Each of the $6$ base edges is skew to $3$ others, and each of the $3$ side edges to $2$. In $6 \\cdot 3 + 3 \\cdot 2 = 24$ each pair is counted twice, so there are $24 \\div 2 = 12$."), [w(24, "Хос бүрийг хоёр удаа тоолжээ.", "Every pair was counted twice."), w(6, "Хажуу ирмэгтэй солбисон хосуудыг орхижээ.", "The pairs with a side edge are missing."), w(36, "Энэ нь бүх хосын тоо. Параллель ба огтлолцох хосууд үүнд орсон.", "That is the number of all pairs, with the parallel and the meeting ones.")], ["Eq(Rational(6*3 + 3*2, 2), 12)"]
    assert v == [24, 18, 12][i]
    fig = solid(box(), BF) if i < 2 else (lambda pf: solid({k: x for k, x in pf[0].items() if k in "ABCabc"}, pf[1], show="ABCabc"))(prism3(3, 4, 4))
    return P(f"Зурагт үзүүлсэн {name[0]} бүх ирмэгээс хэдэн {wd[0]} ирмэгийн хос гаргаж болох вэ? Хосын дотор дараалал хамаагүй.", f"How many pairs of {wd[1]} edges can be formed from all the edges of {name[1]} in the figure? The order inside a pair does not matter.",
             n(v), [(*x[:1], "miscount", x[2]) for x in wr], why, (f"Эхлээд нэг ирмэгтэй {wd[0]} ирмэгийг тоолоорой.", f"First count the edges {wd[1]} to one edge."), chk, fig=fig)


@B.kind("figure", 2, [(4, 2, 9), (3, 5, 24), (6, 4, 20)])
def _(s, k, c):
    v = Q(c * s, s + k)
    pts, faces = pyramid3(3, 5, 5.5)
    t = s / (s + k)
    cut = lambda q: tuple(pts["S"][i] + t * (pts[q][i] - pts["S"][i]) for i in range(3))
    pts = {**{q: pts[q] for q in "ABCS"}, "K": cut("A"), "L": cut("B")}
    return P(f"Зурагт $SABC$ пирамид өгөв. $K$ цэг $SA$ ирмэг дээр, $L$ цэг $SB$ ирмэг дээр оршино. $KL$ шулуун $ABC$ хавтгайтай параллель. $SK = {s}$, $KA = {k}$, $AB = {c}$ бол $KL$ хэрчмийн уртыг олоорой.", f"The figure shows the pyramid $SABC$. The point $K$ is on the edge $SA$ and the point $L$ is on the edge $SB$. The line $KL$ is parallel to the plane $ABC$. $SK = {s}$, $KA = {k}$ and $AB = {c}$. Find the length of $KL$.",
             n(v), [w(Q(c * s, k), "$SK$-г $KA$-д биш, бүтэн $SA$ ирмэгт харьцуулна.", "Compare $SK$ with the whole edge $SA$, not with $KA$."), w(Q(c * k, s + k), "Харьцаанд $SK$-ийн оронд $KA$-г авчээ.", "$KA$ was used in the ratio in place of $SK$."), w(Q(c, 2), "$K$ нь $SA$ ирмэгийн дундаж цэг биш.", "$K$ is not the midpoint of the edge $SA$.")],
             (f"$SAB$ хавтгай $KL$ шулууныг агуулж, $ABC$ хавтгайг $AB$ шулуунаар огтолно. Иймээс $KL \\parallel AB$ ба $SKL$, $SAB$ гурвалжин төсөөтэй: $KL = {c} \\cdot \\frac{{{s}}}{{{s+k}}} = {v}$.", f"The plane $SAB$ contains $KL$ and cuts the plane $ABC$ in the line $AB$. So $KL \\parallel AB$, and the triangles $SKL$ and $SAB$ are similar: $KL = {c} \\cdot \\frac{{{s}}}{{{s+k}}} = {v}$."),
             ("$KL$ ба $AB$ шулуун нэг хавтгайд оршино. Тэд огтлолцож болох уу?", "The lines $KL$ and $AB$ lie in one plane. Can they meet?"), [f"Eq(Rational({c}*{s}, {s+k}), {v})"], fig=solid(pts, faces, acc("KL"), show="ABCSKL", labels={("A", "B"): c}))


@B.kind("figure", 2, [(4, 6, 15), (3, 5, 24), (6, 8, 21)])
def _(p, q, t):
    v = Q(t * p, p + q)
    H = 5.4
    z = H * q / (p + q)
    pts = dict(A=(2.0, 1.5, H), C=(3.4, 1.5, 0), a=(7.2, 1.5, H), c=(5.4, 1.5, 0))
    m = lambda u, x: tuple(u[i] + (x[i] - u[i]) * p / (p + q) for i in range(3))
    pts |= {"B": m(pts["A"], pts["C"]), "b": m(pts["a"], pts["c"])}
    assert abs(pts["B"][2] - z) < 1e-9
    objs = []
    for j, h in enumerate((H, z, 0)):
        for i, (x, y) in enumerate([(0, 0), (9.8, 0), (9.8, 3), (0, 3)]):
            pts[f"r{j}{i}"] = (x, y, h)
        objs.append(polygon(*(f"r{j}{i}" for i in range(4))))
        pts[f"g{j}"] = (9.3, 1.3, h)
        objs.append(note(f"g{j}", "αβγ"[j]))
    objs += [seg("A", "C", color="accent"), seg("a", "c", color="accent")]
    return P(f"Зурагт $\\alpha$, $\\beta$, $\\gamma$ гурван параллель хавтгай өгөв. Нэг шулуун тэднийг $A$, $B$, $C$ цэгт, нөгөө шулуун $A_1$, $B_1$, $C_1$ цэгт огтолжээ. $AB = {p}$, $BC = {q}$, $A_1C_1 = {t}$ бол $A_1B_1$ хэрчмийн уртыг олоорой.", f"The figure shows three parallel planes $\\alpha$, $\\beta$ and $\\gamma$. One line meets them at $A$, $B$ and $C$, and another line meets them at $A_1$, $B_1$ and $C_1$. $AB = {p}$, $BC = {q}$ and $A_1C_1 = {t}$. Find the length of $A_1B_1$.",
             n(v), [w(Q(t * q, p + q), "Энэ нь $B_1C_1$ хэрчмийн урт.", "That is the length of $B_1C_1$."), w(Q(t * p, q), "$A_1C_1$ нь $AC$ хэрчимд харгалзана, $BC$ хэрчимд биш.", "$A_1C_1$ matches $AC$, not $BC$."), w(Q(t, 2), "$AB$ ба $BC$ тэнцүү биш тул $B_1$ нь дундаж цэг биш.", "$AB$ and $BC$ are not equal, so $B_1$ is not the midpoint.")],
             (f"Параллель хавтгайнууд хоёр шулуунаас пропорционал хэрчим таслана: $\\frac{{A_1B_1}}{{A_1C_1}} = \\frac{{AB}}{{AC}} = \\frac{{{p}}}{{{p+q}}}$. $A_1B_1 = {t} \\cdot \\frac{{{p}}}{{{p+q}}} = {v}$.", f"Parallel planes cut two lines in proportional segments: $\\frac{{A_1B_1}}{{A_1C_1}} = \\frac{{AB}}{{AC}} = \\frac{{{p}}}{{{p+q}}}$. $A_1B_1 = {t} \\cdot \\frac{{{p}}}{{{p+q}}} = {v}$."),
             ("$A$ цэгээс $A_1C_1$ шулуунтай параллель шулуун татаад Фалесын теоремыг хэрэглээрэй.", "Draw a line through $A$ parallel to $A_1C_1$ and use Thales' theorem."), [f"Eq(Rational({t}*{p}, {p+q}), {v})"],
             fig=space(pts, objs, "ABCabc", labels={("A", "B", -1): p, ("B", "C", -1): q}, height=230))


@B.kind("reverse", 3, [(24, 10), (30, 12), (35, 16)])
def _(per, ac):
    v = per - ac
    pts = dict(A=(0, 0, 0), B=(6, -0.6, 0), C=(6.4, 4.5, 0), D=(2.4, 2, 5.5))
    mid = lambda p, q: tuple((pts[p][i] + pts[q][i]) / 2 for i in range(3))
    pts |= {"K": mid("A", "B"), "L": mid("B", "C"), "M": mid("C", "D"), "N": mid("D", "A")}
    return P(f"Зурагт $ABCD$ гурвалжин пирамид өгөв. $K$, $L$, $M$, $N$ нь $AB$, $BC$, $CD$, $DA$ ирмэгийн дундаж цэгүүд. $KLMN$ дөрвөн өнцөгтийн периметр ${per}$, $AC = {ac}$. $BD$ ирмэгийн уртыг олоорой.", f"The figure shows the triangular pyramid $ABCD$. $K$, $L$, $M$ and $N$ are the midpoints of the edges $AB$, $BC$, $CD$ and $DA$. The perimeter of the quadrilateral $KLMN$ is ${per}$, and $AC = {ac}$. Find the length of the edge $BD$.",
             n(v), [w(Q(v, 2), "Энэ нь $KN$ талын урт. $KN$ нь $BD$ ирмэгийн хагас.", "That is the side $KN$, which is half of the edge $BD$."), w(per - 2 * ac, "$KL$ ба $MN$ тал тус бүр $AC$ ирмэгийн хагастай тэнцүү, бүтэн $AC$ биш.", "Each of the sides $KL$ and $MN$ is half of $AC$, not the whole of $AC$."), w(per - Q(ac, 2), "$AC$ ирмэгийн хагастай тэнцүү тал хоёр байгаа.", "There are two sides that are each half of $AC$.")],
             (f"$KL$ ба $MN$ нь $ABC$, $ACD$ гурвалжны дундаж шугам: тус бүр $\\frac{{AC}}{{2}}$. $KN$ ба $LM$ тус бүр $\\frac{{BD}}{{2}}$. Периметр нь $AC + BD = {per}$ тул $BD = {per} - {ac} = {v}$.", f"$KL$ and $MN$ are midlines of the triangles $ABC$ and $ACD$, so each is $\\frac{{AC}}{{2}}$. $KN$ and $LM$ are each $\\frac{{BD}}{{2}}$. The perimeter is $AC + BD = {per}$, so $BD = {per} - {ac} = {v}$."),
             ("$KL$ хэрчим $ABC$ гурвалжны ямар шугам вэ?", "What line of the triangle $ABC$ is the segment $KL$?"), [f"Eq(2*Rational({ac}, 2) + 2*Rational({v}, 2), {per})"],
             fig=solid(pts, ["ABC", "ABD", "BCD", "ACD"], acc("KL", "LM", "MN", "NK"), show="ABCDKLMN", height=220))


@B.kind("explain", 2, [(("Ab", "aB"), ("AC", "bd"), ("Ac", "Bd"), ("aC", "BD")), (("BD", "ac"), ("Bd", "bD"), ("Bc", "bC"), ("Ac", "Bb")), (("aC", "Ac"), ("Ab", "Dc"), ("Ac", "bd"), ("Cd", "cD"))])
def _(*prs):
    pts = box()
    ok = [i + 1 for i, (p, q) in enumerate(prs) if relation(*(pts[k] for k in p + q)) == "meet"]
    assert len(ok) == 2
    bad = [i for i in range(1, 5) if i not in ok]
    T = numbered([f"${L3(p)}$, ${L3(q)}$" for p, q in prs], "хос", "pair")
    x = ("Энд огтлолцохгүй хос орсон байна. Параллель эсвэл солбисон хосуудыг хасаарай.", "This contains a pair that does not cross. Leave out the parallel pairs and the skew pairs.")
    return P(f"Зурагт {CUBE} куб өгөв. Хүснэгтэд хэрчмийн дөрвөн хос бичжээ. Огторгуйд үнэхээр огтлолцдог бүх хосын дугаарыг бичээрэй.{T[0]}", f"The figure shows the cube {CUBE}. The table lists four pairs of segments. Write the numbers of all the pairs that really cross in space.{T[1]}",
             lst(ok), [w(lst([1, 2, 3, 4]), *x, tag="trusts-drawing"), w(f"${ok[0]}$", "Өөр нэг хос бас огтлолцоно.", "One more pair crosses too.", tag="trusts-drawing"), w(lst(sorted([ok[0], bad[0]])), *x, tag="trusts-drawing")],
             (f"Огтлолцох хосын дөрвөн орой нэг хавтгайд оршино, тэр хавтгайд хоёр хэрчим нь тэгш өнцөгтийн диагональ болно. ${ok[0]}$ ба ${ok[1]}$ дугаартай хос ийм. Бусад хосын хэрчмүүд параллель эсвэл солбисон.", f"In a pair that crosses, the four ends lie in one plane and the segments are the diagonals of a rectangle. Pairs ${ok[0]}$ and ${ok[1]}$ are like that. In the other pairs the segments are parallel or skew."),
             ("Хос бүрийн дөрвөн төгсгөлийн цэгийг дайрсан нэг хавтгай байгаа эсэхийг шалгаарай.", "For each pair, check if one plane passes through all four end points."), [f"Eq(Matrix({[list(vec(pts[prs[i-1][0][0]], pts[k])) for k in (prs[i-1][0][1], *prs[i-1][1])]}).det(), 0)" for i in ok],
             fig=solid(pts, BF))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Хавтгайд перпендикуляр ба зай", "Perpendiculars and distances to a plane"),
         ("Цэгээс хавтгай хүртэлх зай нь перпендикулярын урт. Эхлээд перпендикулярын суурь хаана буухыг олоорой.", "The distance from a point to a plane is the length of the perpendicular. First find where its foot lands."),
         ("Перпендикуляр, налуу хэрчим, проекц гурваар зайг олох.", "Find distances from a perpendicular, a slanted segment and its projection."),
         ("Хавтгайн огтлолцох хоёр шулуунд перпендикуляр шулуун хавтгайдаа перпендикуляр. $PF$ перпендикуляр, $PA$ налуу хэрчим, $FA$ проекц нь $PA^2 = PF^2 + FA^2$ байх тэгш өнцөгт гурвалжин үүсгэнэ. Налуу хэрчмүүд тэнцүү бол проекц нь ч тэнцүү.",
          "A line perpendicular to two meeting lines of a plane is perpendicular to the plane. The perpendicular $PF$, a slanted segment $PA$ and its projection $FA$ make a right triangle with $PA^2 = PF^2 + FA^2$. Equal slanted segments have equal projections."))


def plane_rows(i):
    """(text, two directions) for each condition; the pair fixes the plane when the directions are not parallel."""
    return [
        [(("гурвалжны хоёр талд", "two sides of a triangle"), [(1, 0), (1, 2)]), (("трапецын хоёр сууринд", "the two bases of a trapezoid"), [(3, 0), (1, 0)]), (("тойргийн ялгаатай хоёр диаметрт", "two different diameters of a circle"), [(1, 0), (1, 3)]), (("параллелограммын эсрэг хоёр талд", "two opposite sides of a parallelogram"), [(2, 1), (-2, -1)])],
        [(("тэгш өнцөгтийн эсрэг хоёр талд", "two opposite sides of a rectangle"), [(4, 0), (-4, 0)]), (("квадратын хоёр диагональд", "the two diagonals of a square"), [(1, 1), (1, -1)]), (("ромбын зэргэлдээ хоёр талд", "two neighbouring sides of a rhombus"), [(5, 0), (3, 4)]), (("трапецын хоёр сууринд", "the two bases of a trapezoid"), [(5, 0), (2, 0)])],
        [(("трапецын хоёр хажуу талд", "the two legs of a trapezoid"), [(1, 3), (-1, 3)]), (("квадратын эсрэг хоёр талд", "two opposite sides of a square"), [(0, 1), (0, -1)]), (("зөв зургаан өнцөгтийн эсрэг хоёр талд", "two opposite sides of a regular hexagon"), [(2, 0), (-2, 0)]), (("квадратын тал ба диагональд", "a side and a diagonal of a square"), [(1, 0), (1, 1)])],
    ][i]


@C.kind("recall", 2, [(0,), (1,), (2,)])
def _(i):
    rows = plane_rows(i)
    det = lambda d: d[0][0] * d[1][1] - d[0][1] * d[1][0]
    ok = [j + 1 for j, (_, d) in enumerate(rows) if det(d)]
    assert len(ok) == 2
    bad = [j for j in range(1, 5) if j not in ok]
    T = numbered([r[0] for r in rows], "$\\ell$ шулуун перпендикуляр", "$\\ell$ is perpendicular to")
    x = ("Параллель хоёр шулуун нэг л чиглэл өгнө. $\\ell$ шулуун хажуу тийш хазайж болно.", "Two parallel lines give only one direction. The line $\\ell$ can still lean over.")
    return P(f"Хүснэгтийн мөр бүрт $\\alpha$ хавтгайд орших дүрсийн хоёр шулууныг нэрлэжээ. $\\ell$ шулуун тэдгээрт перпендикуляр. Зөвхөн энэ нөхцөлөөс $\\ell \\perp \\alpha$ гэж дүгнэж болох бүх дугаарыг бичээрэй.{T[0]}", f"Each entry of the table names two lines of a shape that lies in the plane $\\alpha$. The line $\\ell$ is perpendicular to both. Write the numbers of all the entries that are enough by themselves to conclude $\\ell \\perp \\alpha$.{T[1]}",
             lst(ok), [w(lst(bad), "Эдгээр мөрөнд хоёр шулуун нь параллель байна.", "These are exactly the entries with two parallel lines.", tag="one-direction"), w(lst([1, 2, 3, 4]), *x, tag="one-direction"), w(f"${ok[0]}$", "Өөр нэг тохиолдолд ч хоёр шулуун огтлолцоно.", "In one more entry the two lines meet too.", tag="one-direction")],
             (f"Хоёр шулуун огтлолцож байвал хангалттай. ${ok[0]}$ ба ${ok[1]}$ дугаарт хоёр шулуун огтлолцоно. Үлдсэн хоёрт нь шулуунууд параллель тул хангалтгүй.", f"It is enough when the two lines meet. In entries ${ok[0]}$ and ${ok[1]}$ they do. In the other two the lines are parallel, and that is not enough."),
             ("Хоёр шулуун огтлолцох уу, эсвэл параллель уу?", "Do the two lines meet, or are they parallel?"), [f"{'Ne' if j + 1 in ok else 'Eq'}(Matrix({[list(v) for v in d]}).det(), 0)" for j, (_, d) in enumerate(rows)])


@C.kind("figure", 1, [(3, 9, 8, 10), (2, 7, 12, 13), (4, 12, 15, 17)])
def _(a, b, c, v):
    same(dist((0, 0, a), (c, 0, b)), v)
    k = 6 / c
    pts = dict(A=(1.5, 2.3, a * k), B=(7.5, 2.3, b * k), a=(1.5, 2.3, 0), b=(7.5, 2.3, 0))
    objs = [seg("A", "a", dashed=True), seg("B", "b", dashed=True), seg("a", "b"), seg("A", "B", color="accent"), ang("a", "A", "b", right=True), ang("b", "B", "a", right=True)]
    return P(f"Зурагт $A$ ба $B$ цэг $\\alpha$ хавтгайн нэг талд, хавтгайгаас ${a}$ ба ${b}$ зайд оршино. $A_1$ ба $B_1$ нь эдгээр цэгээс хавтгайд татсан перпендикулярын суурь. $A_1B_1 = {c}$ бол $AB$ хэрчмийн уртыг олоорой.", f"In the figure the points $A$ and $B$ are on the same side of the plane $\\alpha$, at distances ${a}$ and ${b}$ from it. $A_1$ and $B_1$ are the feet of the perpendiculars from these points to the plane. $A_1B_1 = {c}$. Find the length of $AB$.",
             n(v), [w(rt((a + b) ** 2 + c * c), "Хоёр зайг нэмжээ. Цэгүүд хавтгайн нэг талд байгаа тул хасна.", "The two distances were added. The points are on the same side, so subtract."), w(c + b - a, "Катетуудыг шууд нэмжээ. Гипотенузыг Пифагорын теоремоор олно.", "The legs were just added. Use the Pythagorean theorem for the hypotenuse."), w(rt(c * c - (b - a) ** 2), "$AB$ бол гипотенуз. Квадратуудыг хасах биш, нэмнэ.", "$AB$ is the hypotenuse. The squares are added, not subtracted.")],
             (f"$AA_1$ ба $BB_1$ хоёулаа $\\alpha$ хавтгайд перпендикуляр тул параллель, нэг хавтгайд оршино. $A$ цэгээс $BB_1$ руу перпендикуляр татвал катетууд нь ${c}$ ба ${b} - {a} = {b-a}$. $AB = \\sqrt{{{c}^2 + {b-a}^2}} = {v}$.", f"$AA_1$ and $BB_1$ are both perpendicular to $\\alpha$, so they are parallel and lie in one plane. The perpendicular from $A$ to $BB_1$ gives a right triangle with legs ${c}$ and ${b} - {a} = {b-a}$. $AB = \\sqrt{{{c}^2 + {b-a}^2}} = {v}$."),
             ("$ABB_1A_1$ ямар дүрс вэ? $A$ цэгээс $BB_1$ руу перпендикуляр татаарай.", "What shape is $ABB_1A_1$? Draw the perpendicular from $A$ to $BB_1$."), [f"Eq(sqrt({c}**2 + ({b}-{a})**2), {v})"],
             fig=space(pts, objs, "ABab", sheet=(0, 9.4, 0, 6.5), height=210))


@C.kind("reverse", 2, [(6, 10), (5, 11), (4, 18)])
def _(a, b):
    lo, hi = Q(b - a, 2), Q(a + b, 2)
    return P(f"$AB$ хэрчмийн төгсгөлүүд $\\alpha$ хавтгайгаас ${a}$ ба ${b}$ зайд оршино. $AB$ хэрчмийн дундаж цэг $\\alpha$ хавтгайгаас ямар зайд байж болох вэ? Боломжит бүх утгыг бичээрэй.", f"The ends of the segment $AB$ are at distances ${a}$ and ${b}$ from the plane $\\alpha$. How far from the plane $\\alpha$ can the midpoint of $AB$ be? Write all possible values.",
             f"{n(lo)}, {n(hi)}", [w(n(hi), "$A$ ба $B$ хавтгайн хоёр талд байх тохиолдол бас бий.", "$A$ and $B$ may also be on opposite sides of the plane.", tag="one-case"), w(n(lo), "$A$ ба $B$ хавтгайн нэг талд байх тохиолдол бас бий.", "$A$ and $B$ may also be on the same side of the plane.", tag="one-case"), w(f"${b-a}$, ${a+b}$", "Дундаж цэгийн зайг олохдоо хагаслах ёстой.", "For the midpoint, the result has to be halved.", tag="one-case")],
             (f"Нэг талд байвал дундаж цэгийн зай нь трапецын дундаж шугам: $\\frac{{{a} + {b}}}{{2}} = {hi}$. Хоёр талд байвал $\\frac{{{b} - {a}}}{{2}} = {lo}$.", f"On the same side the distance is the midline of a trapezoid: $\\frac{{{a} + {b}}}{{2}} = {hi}$. On opposite sides it is $\\frac{{{b} - {a}}}{{2}} = {lo}$."),
             ("$AB$ хэрчим $\\alpha$ хавтгайг огтолж болох уу?", "Can the segment $AB$ cross the plane $\\alpha$?"), [f"Eq(Rational({a}+{b}, 2), {hi})", f"Eq(abs(Rational({a}-{b}, 2)), {lo})"])


@C.kind("figure", 3, [(6, 8, 13), (18, 24, 25), (12, 16, 26)])
def _(p, q, d):
    c = int(rt(p * p + q * q))
    R_ = Q(c, 2)
    v = rt(d * d - R_ ** 2)
    assert v.is_integer
    foot = (Q(p, 2), Q(q, 2), v)
    for x in ((p, 0, 0), (0, q, 0), (0, 0, 0)):
        same(dist(foot, x), d)
    k = 6 / q
    pts = dict(C=(0, 0, 0), B=(q * k, 0, 0), A=(0, p * k, 0))
    pts["P"] = (q * k / 2, p * k / 2, float(v) * k if float(v) * k < 7 else 7)
    return P(f"Зурагт $PABC$ пирамид өгөв. $\\angle ACB = 90^\\circ$, $AC = {p}$, $BC = {q}$. $PA = PB = PC = {d}$ бол $P$ цэгээс $ABC$ хавтгай хүртэлх зайг олоорой. Зураг масштабгүй.", f"The figure shows the pyramid $PABC$. $\\angle ACB = 90^\\circ$, $AC = {p}$ and $BC = {q}$. $PA = PB = PC = {d}$. Find the distance from the point $P$ to the plane $ABC$. The figure is not to scale.",
             n(v), [w(R_, "Энэ нь перпендикулярын сууриас гурвалжны орой хүртэлх зай.", "That is the distance from the foot of the perpendicular to a vertex of the triangle."), w(d, "Энэ нь налуу хэрчмийн урт. Хавтгай хүртэлх зай түүнээс богино.", "That is the length of a slanted segment. The distance to the plane is shorter."), w(d - R_, "Пифагорын теоремоор квадратуудыг нь хасна, уртуудыг нь биш.", "The Pythagorean theorem subtracts the squares, not the lengths.")],
             (f"$PA = PB = PC$ тул проекцууд нь тэнцүү: перпендикулярын суурь $A$, $B$, $C$ гурваас ижил зайтай. Тэгш өнцөгт гурвалжинд энэ нь гипотенузын дундаж цэг. $AB = \\sqrt{{{p}^2 + {q}^2}} = {c}$, хагас нь ${rat(R_)}$. Зай $\\sqrt{{{d}^2 - {rat(R_)}^2}} = {tx(v)}$.", f"$PA = PB = PC$, so the projections are equal: the foot of the perpendicular is equally far from $A$, $B$ and $C$. In a right triangle that is the midpoint of the hypotenuse. $AB = \\sqrt{{{p}^2 + {q}^2}} = {c}$, and half of it is ${rat(R_)}$. The distance is $\\sqrt{{{d}^2 - {rat(R_)}^2}} = {tx(v)}$."),
             ("Тэнцүү налуу хэрчмүүдийн проекц тэнцүү. Тэгш өнцөгт гурвалжны гурван оройгоос ижил зайтай цэг хаана байдаг вэ?", "Equal slanted segments have equal projections. What point of a right triangle is equally far from its three vertices?"), [f"Eq(sqrt({d}**2 - ({S(R_)})**2), {tx(v)})", f"Eq(sqrt({p}**2 + {q}**2), {c})"],
             fig=solid(pts, ["ABC", "PAC", "PCB", "PAB"], show="ABCP", labels={("C", "B"): q}, extra=[ang("C", "A", "B", right=True)]))


@C.kind("multi-step", 3, [(10, 17, 9), (13, 20, 11), (25, 26, 3)])
def _(p, q, d):
    x = Q(q * q - p * p - d * d, 2 * d)
    v = rt(p * p - x * x)
    assert v.is_integer and x.q == 1
    same(rt(v ** 2 + (x + d) ** 2), q)
    pts = dict(P=(3.6, 1.7, 4.2), F=(3.6, 1.7, 0), A=(1.3, 1.0, 0), B=(8.0, 1.3, 0))
    return P(f"$P$ цэгээс $\\alpha$ хавтгайд ${p}$ ба ${q}$ урттай $PA$, $PB$ налуу хэрчим татав. Тэдгээрийн проекцын уртын ялгавар ${d}$. $P$ цэгээс $\\alpha$ хавтгай хүртэлх зайг олоорой. Зураг масштабгүй.", f"Two slanted segments $PA$ and $PB$ of lengths ${p}$ and ${q}$ are drawn from the point $P$ to the plane $\\alpha$. The lengths of their projections differ by ${d}$. Find the distance from the point $P$ to the plane $\\alpha$. The figure is not to scale.",
             n(v), [w(x, "Энэ нь $PA$ хэрчмийн проекцын урт.", "That is the length of the projection of $PA$."), w(x + d, "Энэ нь $PB$ хэрчмийн проекцын урт.", "That is the length of the projection of $PB$."), w(rt(p * p - d * d), f"${d}$ нь проекцуудын ялгавар болохоос $PA$-ийн проекц биш.", f"${d}$ is the difference of the projections, not the projection of $PA$.")],
             (f"$PA$ хэрчмийн проекцыг $x$ гэвэл $PB$ хэрчмийнх $x + {d}$. Перпендикуляр нэг ижил тул ${p}^2 - x^2 = {q}^2 - (x + {d})^2$. Эндээс ${2*d}x = {q*q - p*p - d*d}$, $x = {x}$. Зай $\\sqrt{{{p}^2 - {x}^2}} = {v}$.", f"Let the projection of $PA$ be $x$, so the projection of $PB$ is $x + {d}$. The perpendicular is the same, so ${p}^2 - x^2 = {q}^2 - (x + {d})^2$. Then ${2*d}x = {q*q - p*p - d*d}$ and $x = {x}$. The distance is $\\sqrt{{{p}^2 - {x}^2}} = {v}$."),
             ("Нэг перпендикулярыг хоёр тэгш өнцөгт гурвалжнаас илэрхийлж тэнцүүлээрэй.", "Express the one perpendicular from two right triangles and set the results equal."), [f"Eq({p}**2 - {x}**2, {q}**2 - ({x}+{d})**2)", f"Eq({v}**2 + {x}**2, {p}**2)"],
             fig=space(pts, [seg("P", "F", dashed=True), seg("P", "A"), seg("P", "B"), seg("F", "A", dashed=True), seg("F", "B", dashed=True), ang("F", "P", "B", right=True)], "PFAB", labels={("P", "A", -1): p, ("P", "B", 1): q}, sheet=(0, 10.2, 0, 3.6)))


@C.kind("figure", 3, [(3, 4, 6), (12, 5, 9), (15, 8, 10)])
def _(a, b, c):
    d = int(rt(a * a + b * b))
    v = Q(a * b, d)
    pts = box(a, b, c)
    same(d_plane(pts["A"], pts["B"], pts["D"], pts["d"]), v)
    return P(f"Зурагт {CUBE} тэгш өнцөгт параллелепипед өгөв. $AB = {a}$, $AD = {b}$, $AA_1 = {c}$. $A$ оройгоос $BDD_1B_1$ хавтгай хүртэлх зайг олоорой.", f"The figure shows the rectangular box {CUBE}. $AB = {a}$, $AD = {b}$ and $AA_1 = {c}$. Find the distance from the vertex $A$ to the plane $BDD_1B_1$.",
             n(v), [w(Q(d, 2), "Энэ нь $A$ цэгээс $BD$ диагоналийн дундаж цэг хүртэлх зай. Тэр хэрчим $BD$-д перпендикуляр биш.", "That is the distance from $A$ to the midpoint of the diagonal $BD$. That segment is not perpendicular to $BD$."), w(a, "$AB$ ирмэг $BDD_1B_1$ хавтгайд перпендикуляр биш.", "The edge $AB$ is not perpendicular to the plane $BDD_1B_1$."), w(a * b, "Талбайг $BD$-д хуваах үлджээ.", "The area still has to be divided by $BD$.")],
             (f"$BDD_1B_1$ хавтгай сууринд перпендикуляр. Иймээс $A$ цэгээс $BD$ шулуунд татсан перпендикуляр $AH$ энэ хавтгайд мөн перпендикуляр. $BD = \\sqrt{{{a}^2 + {b}^2}} = {d}$, $AH = \\frac{{{a} \\cdot {b}}}{{{d}}} = {rat(v)}$. $AA_1$ хэрэггүй.", f"The plane $BDD_1B_1$ is perpendicular to the base. So the perpendicular $AH$ from $A$ to the line $BD$ is perpendicular to this plane too. $BD = \\sqrt{{{a}^2 + {b}^2}} = {d}$ and $AH = \\frac{{{a} \\cdot {b}}}{{{d}}} = {rat(v)}$. $AA_1$ is not needed."),
             ("Перпендикулярын суурь $BD$ шулуун дээр буух уу? Яагаад?", "Does the foot of the perpendicular land on the line $BD$? Why?"), [f"Eq(Rational({a}*{b}, {d}), {S(v)})", f"Eq(sqrt({a}**2 + {b}**2), {d})"],
             fig=solid(pts, BF, ["bd"], extra=[shade("B", "D", "d", "b")], labels={("A", "B"): a}))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Гурван перпендикулярын теорем", "The theorem of three perpendiculars"),
         ("Эхлээд налуу шулууны проекцыг хавтгай дээр олоорой. Хавтгайн шулуун проекцод нь перпендикуляр эсэхийг шалгаарай.", "First find the projection of the slanted line on the plane. Then check if the line of the plane is perpendicular to the projection."),
         ("Цэгээс шулуун хүртэлх зайг огторгуйд хоёр тэгш өнцөгт гурвалжнаар олох.", "Find the distance from a point to a line in space with two right triangles."),
         ("Гурван перпендикулярын теорем: $PF \\perp \\alpha$, $H$ цэг $\\alpha$ хавтгайн $a$ шулуун дээр оршиг. $FH \\perp a$ бол $PH \\perp a$, мөн эсрэгээрээ $PH \\perp a$ бол $FH \\perp a$.",
          "The theorem of three perpendiculars: let $PF \\perp \\alpha$ and let $H$ be a point of a line $a$ in $\\alpha$. If $FH \\perp a$, then $PH \\perp a$. The other way round, if $PH \\perp a$, then $FH \\perp a$."))


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    r3 = rt(3)
    ex, base, v = [
        (dict(A=(0, 0, 0), B=(4, 0, 0), C=(4, 4, 0), D=(0, 4, 0), S=(0, 0, 5)), ("$SABCD$ пирамидын суурь квадрат", "The base of the pyramid $SABCD$ is a square"), 4),
        (dict(A=(0, 0, 0), B=(4, 0, 0), C=(4, 3, 0), S=(0, 0, 5)), ("$SABC$ пирамидын суурь нь $\\angle ABC = 90^\\circ$ байх гурвалжин", "The base of the pyramid $SABC$ is a triangle with $\\angle ABC = 90^\\circ$"), 3),
        (dict(A=(0, 0, 0), B=(4, 0, 0), C=(2, 2 * r3, 0), S=(0, 0, 5)), ("$SABC$ пирамидын суурь зөв гурвалжин", "The base of the pyramid $SABC$ is an equilateral triangle"), 2)][i]
    ring = [k for k in ex if k != "S"]
    faces = [(p, q, "S") for p, q in zip(ring, ring[1:] + ring[:1])]
    right = sum(any(sp.simplify(vec(ex[f[j]], ex[f[j - 1]]).dot(vec(ex[f[j]], ex[f[j - 2]]))) == 0 for j in range(3)) for f in faces)
    assert right == v
    why = [("$SA \\perp AB$, $SA \\perp AD$ тул $SAB$, $SAD$ тэгш өнцөгт. $AB \\perp BC$ бөгөөд $AB$ нь $SB$-ийн проекц тул $SB \\perp BC$. Үүнтэй адил $SD \\perp CD$. Дөрвүүлээ тэгш өнцөгт гурвалжин.", "$SA \\perp AB$ and $SA \\perp AD$, so $SAB$ and $SAD$ are right triangles. $AB \\perp BC$ and $AB$ is the projection of $SB$, so $SB \\perp BC$. In the same way $SD \\perp CD$. All four are right triangles."),
           ("$SA \\perp AB$, $SA \\perp AC$ тул $SAB$, $SAC$ тэгш өнцөгт. $AB \\perp BC$ бөгөөд $AB$ нь $SB$-ийн проекц тул $SB \\perp BC$. Гурвуулаа тэгш өнцөгт гурвалжин.", "$SA \\perp AB$ and $SA \\perp AC$, so $SAB$ and $SAC$ are right triangles. $AB \\perp BC$ and $AB$ is the projection of $SB$, so $SB \\perp BC$. All three are right triangles."),
           ("$SA \\perp AB$, $SA \\perp AC$ тул $SAB$, $SAC$ тэгш өнцөгт. $SB = SC$ бөгөөд $BC < SB$ тул $SBC$ хурц өнцөгт гурвалжин. Хоёр нь тэгш өнцөгт.", "$SA \\perp AB$ and $SA \\perp AC$, so $SAB$ and $SAC$ are right triangles. $SB = SC$ and $BC < SB$, so the triangle $SBC$ is acute. Two are right triangles.")][i]
    more = ("$SA$ ирмэгийг агуулаагүй талсуудыг гурван перпендикулярын теоремоор шалгаарай.", "Check the faces without the edge $SA$ with the theorem of three perpendiculars.")
    wr = [[w(2, *more), w(3, "$SBC$ ба $SCD$ талс ижил үндэслэлтэй. Нэг нь тэгш өнцөгт бол нөгөө нь мөн адил.", "The same reason works for the faces $SBC$ and $SCD$. If one is a right triangle, so is the other."), w(0, "$SA$ нь суурийн шулуун бүрт перпендикуляр.", "$SA$ is perpendicular to every line of the base.")],
          [w(2, *more), w(1, "$SA$ нь $AB$ ба $AC$ хоёуланд нь перпендикуляр.", "$SA$ is perpendicular to both $AB$ and $AC$."), w(0, "$SA$ нь суурийн шулуун бүрт перпендикуляр.", "$SA$ is perpendicular to every line of the base.")],
          [w(3, "$SBC$ талсад $S$-ээс татсан перпендикуляр $BC$-ийн дундаж цэгт буудаг.", "In the face $SBC$ the perpendicular from $S$ lands at the midpoint of $BC$."), w(1, "$SA$ нь $AB$ ба $AC$ хоёуланд нь перпендикуляр.", "$SA$ is perpendicular to both $AB$ and $AC$."), w(0, "$SA$ нь суурийн шулуун бүрт перпендикуляр.", "$SA$ is perpendicular to every line of the base.")]][i]
    return P(f"Зурагт үзүүлсэн {base[0]}. $SA$ ирмэг суурийн хавтгайд перпендикуляр{', $SA = AB$' if i == 2 else ''}. Хажуу талсуудаас хэд нь тэгш өнцөгт гурвалжин вэ?", f"{base[1]}, as in the figure. The edge $SA$ is perpendicular to the plane of the base{', and $SA = AB$' if i == 2 else ''}. How many of the side faces are right triangles?",
             n(v), [(x[0], "three-perpendiculars", x[2]) for x in wr], why, ("$SB$ налуу хэрчмийн суурь дээрх проекц аль хэрчим вэ?", "What segment is the projection of $SB$ on the base?"),
             [["Eq((5**2 + 4**2) + 4**2, 5**2 + 32)"], ["Eq((5**2 + 4**2) + 3**2, 5**2 + 5**2)"], ["Ne(4**2 + 4**2 + 4**2, 4**2 + 4**2)", "Gt(32, 16)"]][i],
             fig=solid({**ex, "S": (0, 0, 4 if i == 2 else 5)}, ["".join(ring), *("".join(f) for f in faces)], show=ex, extra=[ang("A", "S", "B", right=True)], height=210))


@D.kind("figure", 2, [(15, 20, 5), (30, 40, 7), (45, 60, 15)])
def _(a, b, h):
    c = int(rt(a * a + b * b))
    alt = Q(a * b, c)
    v = rt(h * h + alt ** 2)
    assert v.is_integer and alt.q == 1
    same(d_line((0, 0, h), (0, a, 0), (b, 0, 0)), v)
    k = 6.4 / b
    t = Q(b * b, c * c)
    foot = (float(b * (1 - t)) * k, float(a * t) * k, 0)
    pts = dict(C=(0, 0, 0), B=(b * k, 0, 0), A=(0, a * k, 0), P=(0, 0, 4.2), H=foot)
    assert abs(sum((pts["H"][i] - pts["C"][i]) * (pts["B"][i] - pts["A"][i]) for i in range(3))) < 1e-6
    return P(f"$ABC$ гурвалжинд $\\angle ACB = 90^\\circ$, $AC = {a}$, $BC = {b}$. $PC$ хэрчим $ABC$ хавтгайд перпендикуляр, $PC = {h}$. $P$ цэгээс $AB$ шулуун хүртэлх зайг олоорой. Зураг масштабгүй.", f"In the triangle $ABC$, $\\angle ACB = 90^\\circ$, $AC = {a}$ and $BC = {b}$. The segment $PC$ is perpendicular to the plane $ABC$, and $PC = {h}$. Find the distance from the point $P$ to the line $AB$. The figure is not to scale.",
             n(v), [w(alt, "Энэ нь $C$ цэгээс $AB$ шулуун хүртэлх зай.", "That is the distance from $C$ to the line $AB$.", tag="three-perpendiculars"), w(rt(h * h + a * a), "Энэ нь $PA$ хэрчмийн урт. $PA$ нь $AB$ шулуунд перпендикуляр биш.", "That is the length of $PA$, which is not perpendicular to $AB$.", tag="three-perpendiculars"), w(rt(h * h + b * b), "Энэ нь $PB$ хэрчмийн урт. $PB$ нь $AB$ шулуунд перпендикуляр биш.", "That is the length of $PB$, which is not perpendicular to $AB$.", tag="three-perpendiculars")],
             (f"$CH \\perp AB$ татъя. $AB = {c}$, $CH = \\frac{{{a} \\cdot {b}}}{{{c}}} = {alt}$. Гурван перпендикулярын теоремоор $PH \\perp AB$. $PH = \\sqrt{{{h}^2 + {alt}^2}} = {v}$.", f"Draw $CH \\perp AB$. $AB = {c}$ and $CH = \\frac{{{a} \\cdot {b}}}{{{c}}} = {alt}$. By the theorem of three perpendiculars $PH \\perp AB$. $PH = \\sqrt{{{h}^2 + {alt}^2}} = {v}$."),
             ("$C$ цэгээс $AB$ шулуунд перпендикуляр буулгаж, суурийг нь $P$ цэгтэй холбоорой.", "Draw the perpendicular from $C$ to $AB$ and join its foot to $P$."), [f"Eq(Rational({a}*{b}, {c}), {alt})", f"Eq(sqrt({h}**2 + {alt}**2), {v})"],
             fig=solid({k_: x for k_, x in pts.items() if k_ != "H"}, ["ABC", "PAC", "PCB", "PAB"], show="ABCP", extra=[ang("C", "A", "B", right=True)], labels={("C", "B"): b}))


@D.kind("figure", 3, [(13, 14, 15, 5), (9, 12, 15, 5), (15, 20, 25, 13)])
def _(a, b, c, d):
    s = Q(a + b + c, 2)
    area = rt(s * (s - a) * (s - b) * (s - c))
    r = area / s
    v = rt(d * d - r * r)
    assert r.is_integer and v.is_integer
    # AB = c along the front, C behind; touch points of the inscribed circle
    x = Q(b * b + c * c - a * a, 2 * c)
    y = 2 * area / c
    I = (s - a, r)
    same(d_line((*I, v), (0, 0, 0), (c, 0, 0)), d)
    same(d_line((*I, v), (0, 0, 0), (x, y, 0)), d)
    same(d_line((*I, v), (c, 0, 0), (x, y, 0)), d)
    k = 7 / c
    top = 3.6
    pt = lambda p, z=0: (float(p[0]) * k, float(p[1]) * k, z)
    pts = dict(A=pt((0, 0)), B=pt((c, 0)), C=pt((x, y)), P=pt(I, top))
    along = lambda p, q, t, L: (p[0] + (q[0] - p[0]) * Q(t, L), p[1] + (q[1] - p[1]) * Q(t, L))
    pts |= {"K": pt((s - a, 0)), "L": pt(along((c, 0), (x, y), s - b, a)), "M": pt(along((0, 0), (x, y), s - a, b))}
    co, si = float(cs(35)), -float(sn(35))
    pts = {q: (x_ * co - y_ * si, x_ * si + y_ * co, z) for q, (x_, y_, z) in pts.items()}
    objs = [seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("P", "K"), seg("P", "L"), seg("P", "M"), ang("K", "P", "B", right=True), ang("L", "P", "C", right=True), ang("M", "P", "A", right=True)]
    return P(f"Гурвалжны талууд ${a}$, ${b}$, ${c}$. $P$ цэг гурвалжны тал бүрээс ${d}$ зайд оршино, түүний проекц гурвалжны дотор байна. $P$ цэгээс гурвалжны хавтгай хүртэлх зайг олоорой. Зурагт $P$-ээс талуудад татсан перпендикуляруудыг үзүүлэв, масштабгүй.", f"The sides of a triangle are ${a}$, ${b}$ and ${c}$. The point $P$ is at distance ${d}$ from each side of the triangle, and its projection is inside the triangle. Find the distance from $P$ to the plane of the triangle. The figure shows the perpendiculars from $P$ to the sides and is not to scale.",
             n(v), [w(r, "Энэ нь гурвалжинд багтсан тойргийн радиус.", "That is the radius of the circle inscribed in the triangle."), w(d, "Энэ нь тал хүртэлх зай. Хавтгай хүртэлх зай түүнээс бага.", "That is the distance to a side. The distance to the plane is smaller."), w(d - r, "Квадратуудыг нь хасаж язгуур гаргана, уртуудыг нь хасахгүй.", "Subtract the squares and take the root. The lengths themselves are not subtracted.")],
             (f"Гурван перпендикулярын теоремоор проекц нь гурван талаас ижил зайтай, өөрөөр хэлбэл багтсан тойргийн төв. Хагас периметр ${s}$, талбай ${area}$ тул радиус $\\frac{{{area}}}{{{s}}} = {r}$. Зай $\\sqrt{{{d}^2 - {r}^2}} = {v}$.", f"By the theorem of three perpendiculars the projection is equally far from the three sides, so it is the centre of the inscribed circle. Half the perimeter is ${s}$ and the area is ${area}$, so the radius is $\\frac{{{area}}}{{{s}}} = {r}$. The distance is $\\sqrt{{{d}^2 - {r}^2}} = {v}$."),
             ("$P$-ийн проекц гурван талаас ижил зайтай. Гурвалжинд ийм цэгийг юу гэдэг вэ? Радиус нь талбайг хагас периметрт хуваасантай тэнцүү.", "The projection of $P$ is equally far from the three sides. What is that point of a triangle called? Its radius is the area divided by half the perimeter."), [f"Eq(sqrt({s}*({s}-{a})*({s}-{b})*({s}-{c})), {area})", f"Eq({d}**2 - Rational({area},{s})**2, {v}**2)"],
             fig=space(pts, objs, "PABC", height=200))


@D.kind("reverse", 3, [(9, 15, 17), (8, 10, 26), (12, 20, 25)])
def _(h, pb, pc):
    a, b = rt(pb ** 2 - h ** 2), rt(pc ** 2 - pb ** 2)
    assert a.is_integer and b.is_integer
    same(dist((0, 0, h), (a, b, 0)), pc)
    v = a * b
    k = 6 / max(a, b)
    pts = dict(A=(0, 0, 0), B=(float(a * k), 0, 0), C=(float(a * k), float(b * k), 0), D=(0, float(b * k), 0), P=(0, 0, 4.4))
    return P(f"$ABCD$ тэгш өнцөгт, $PA$ хэрчим түүний хавтгайд перпендикуляр. $PA = {h}$, $PB = {pb}$, $PC = {pc}$. $ABCD$ тэгш өнцөгтийн талбайг олоорой. Зураг масштабгүй.", f"$ABCD$ is a rectangle, and the segment $PA$ is perpendicular to its plane. $PA = {h}$, $PB = {pb}$ and $PC = {pc}$. Find the area of the rectangle $ABCD$. The figure is not to scale.",
             n(v), [w(v / 2, "Энэ нь $ABC$ гурвалжны талбай.", "That is the area of the triangle $ABC$."), w(2 * (a + b), "Энэ нь тэгш өнцөгтийн периметр.", "That is the perimeter of the rectangle."), w(a * rt(pc ** 2 - h ** 2), "$\\sqrt{PC^2 - PA^2}$ нь $BC$ тал биш, $AC$ диагональ.", "$\\sqrt{PC^2 - PA^2}$ is the diagonal $AC$, not the side $BC$.")],
             (f"$PAB$ гурвалжнаас $AB = \\sqrt{{{pb}^2 - {h}^2}} = {a}$. $AB \\perp BC$ тул гурван перпендикулярын теоремоор $PB \\perp BC$. $BC = \\sqrt{{{pc}^2 - {pb}^2}} = {b}$. Талбай ${a} \\cdot {b} = {v}$.", f"From the triangle $PAB$, $AB = \\sqrt{{{pb}^2 - {h}^2}} = {a}$. $AB \\perp BC$, so by the theorem of three perpendiculars $PB \\perp BC$. $BC = \\sqrt{{{pc}^2 - {pb}^2}} = {b}$. The area is ${a} \\cdot {b} = {v}$."),
             ("$PBC$ гурвалжны $B$ өнцөг хэдэн градус вэ?", "How many degrees is the angle $B$ of the triangle $PBC$?"), [f"Eq(sqrt({pb}**2-{h}**2)*sqrt({pc}**2-{pb}**2), {v})"],
             fig=solid(pts, ["ABCD", "ABP", "BCP", "CDP", "DAP"], show="ABCDP", extra=[ang("A", "P", "B", right=True)]))


@D.kind("modelling", 2, [(6, 8, 24), (4, 3, 12), (8, 9, 12)])
def _(h, d, t):
    v = rt(h * h + d * d + t * t)
    assert v.is_integer
    pts = dict(L=(2.2, 3.6, 4.0), F=(2.2, 3.6, 0), H=(2.2, 0.9, 0), K=(8.4, 0.9, 0), r=(0.4, 0.9, 0), q=(9.6, 0.9, 0))
    objs = [seg("L", "F"), seg("F", "H", dashed=True), seg("r", "q"), seg("L", "K", color="accent"), ang("H", "F", "K", right=True)]
    return P(f"Тэгш газар ${h}$ м өндөр гэрлийн шон босоо зогсоно. Шонгийн $F$ суурь шулуун замын ирмэгээс ${d}$ м зайд байна. Замын ирмэгийн $H$ цэг $F$-д хамгийн ойр. $H$ цэгээс замын ирмэг дагуу ${t}$ м яваад $K$ цэгт ирэв. Шонгийн $L$ оройгоос $K$ цэг хүртэл хэдэн метр вэ? Зураг масштабгүй.", f"A lamp post ${h}$ m high stands upright on level ground. Its foot $F$ is ${d}$ m from the edge of a straight road. The point $H$ of the edge is nearest to $F$. Walking ${t}$ m along the road from $H$ brings you to $K$. How many metres is it from the top $L$ of the post to $K$? The figure is not to scale.",
             (f"{n(v)} м", f"{n(v)} m"), [w((f"${h+d+t}$ м", f"${h+d+t}$ m"), "Гурван хэмжээг шууд нэмжээ. Тэгш өнцөгт гурвалжнуудыг хэрэглээрэй.", "The three lengths were just added. Use the right triangles."), w((f"{n(rt(d*d+t*t))} м", f"{n(rt(d*d+t*t))} m"), "Энэ нь газар дээрх $FK$ зай.", "That is the distance $FK$ on the ground."), w((f"{n(rt(h*h+d*d))} м", f"{n(rt(h*h+d*d))} m"), "Энэ нь $LH$ зай, $LK$ биш.", "That is the distance $LH$, not $LK$.")],
             (f"$FH$ нь замын ирмэгт перпендикуляр: $FK^2 = {d}^2 + {t}^2 = {d*d+t*t}$. $LF$ газарт перпендикуляр: $LK^2 = {h}^2 + {d*d+t*t} = {v**2}$. $LK = {v}$ м.", f"$FH$ is perpendicular to the edge of the road: $FK^2 = {d}^2 + {t}^2 = {d*d+t*t}$. $LF$ is perpendicular to the ground: $LK^2 = {h}^2 + {d*d+t*t} = {v**2}$. $LK = {v}$ m."),
             ("Эхлээд газар дээрх $FHK$ гурвалжныг үзээрэй.", "Look first at the triangle $FHK$ on the ground."), [f"Eq(sqrt({h}**2 + {d}**2 + {t}**2), {v})"], fig=space(pts, objs, "LFHK", labels={("L", "F", -1): h, ("F", "H", -1): d, ("H", "K", -1): t}))


@D.kind("figure", 3, [(2,), (4,), (6,)])
def _(e):
    pts = box(e, e, e)
    v = d_line(pts["c"], pts["B"], pts["D"])
    same(v, e * rt(6) / 2)
    return P(f"Зурагт ${e}$ ирмэгтэй {CUBE} куб өгөв. $C_1$ оройгоос $BD$ шулуун хүртэлх зайг хураангуй язгуур хэлбэрээр бичээрэй.", f"The figure shows the cube {CUBE} with edge ${e}$. Give the distance from the vertex $C_1$ to the line $BD$ in simplest radical form.",
             n(v), [w(e * rt(2), "Энэ нь $C_1B$ хэрчмийн урт. $C_1B$ нь $BD$ шулуунд перпендикуляр биш.", "That is the length of $C_1B$, which is not perpendicular to the line $BD$.", tag="three-perpendiculars"), w(e * rt(2) / 2, "Энэ нь $C$ цэгээс $BD$ шулуун хүртэлх зай.", "That is the distance from $C$ to the line $BD$.", tag="three-perpendiculars"), w(e * rt(3), "Энэ нь $C_1A$ диагоналийн урт.", "That is the length of the diagonal $C_1A$.", tag="three-perpendiculars")],
             (f"$AC$ ба $BD$ нь $O$ цэгт огтлолцог. $CO \\perp BD$ тул $C_1O \\perp BD$. $CO = {tx(e*rt(2)/2)}$, $C_1O^2 = {e}^2 + {Q(e*e,2)} = {Q(3*e*e,2)}$, $C_1O = {tx(v)}$.", f"Let $AC$ and $BD$ meet at $O$. $CO \\perp BD$, so $C_1O \\perp BD$. $CO = {tx(e*rt(2)/2)}$, $C_1O^2 = {e}^2 + {Q(e*e,2)} = {Q(3*e*e,2)}$ and $C_1O = {tx(v)}$."),
             ("$CC_1$ суурьт перпендикуляр. $C$ цэгээс $BD$ руу татсан перпендикуляр хаана буух вэ?", "$CC_1$ is perpendicular to the base. Where does the perpendicular from $C$ to $BD$ land?"), [f"Eq({v}, sqrt({e}**2 + (sqrt(2)*{e}/2)**2))"],
             fig=solid(pts, BF, acc("BD")))


@D.kind("multi-step", 3, [(5, 7), (13, 17), (25, 31)])
def _(d, e):
    v = rt(2 * d * d - e * e)
    t2 = e * e - d * d
    assert v.is_integer
    t = rt(t2)
    same(d_line((t, t, v), (0, 0, 0), (1, 0, 0)), d)
    same(dist((t, t, v), (0, 0, 0)), e)
    pts = dict(O=(0, 0, 0), A=(6, 0, 0), B=(0, 7.5, 0), P=(3.4, 3.4, 3.4), F=(3.4, 3.4, 0), H=(3.4, 0, 0), K=(0, 3.4, 0))
    # turned by 20 degrees so that OB does not run into OP on the page
    co, si = float(cs(20)), float(sn(20))
    pts = {q: (x * co - y * si, x * si + y * co, z) for q, (x, y, z) in pts.items()}
    objs = [seg("O", "A"), seg("O", "B"), seg("P", "O"), seg("P", "H"), seg("P", "K"), ang("O", "A", "B", right=True), ang("H", "P", "A", right=True), ang("K", "P", "B", right=True)]
    return P(f"$\\angle AOB = 90^\\circ$. $P$ цэг энэ өнцгийн хавтгайн гадна оршино. $P$ цэгээс $OA$ ба $OB$ шулуун хүртэлх зай тус бүр ${d}$, $OP = {e}$. $P$ цэгээс $AOB$ хавтгай хүртэлх зайг олоорой. Зурагт $P$ цэгээс $OA$ ба $OB$ шулуунд татсан перпендикулярын суурийг $H$, $K$ гэж тэмдэглэв. Зураг масштабгүй.", f"$\\angle AOB = 90^\\circ$. The point $P$ is outside the plane of this angle. The distance from $P$ to each of the lines $OA$ and $OB$ is ${d}$, and $OP = {e}$. Find the distance from $P$ to the plane $AOB$. In the figure $H$ and $K$ are the feet of the perpendiculars from $P$ to the lines $OA$ and $OB$. The figure is not to scale.",
             n(v), [w(t, "Энэ нь $OH$ хэрчмийн урт.", "That is the length of $OH$."), w(d, "Энэ нь шулуун хүртэлх зай. Хавтгай хүртэлх зай түүнээс бага.", "That is the distance to a line. The distance to the plane is smaller."), w(e - d, "Квадратуудыг нь хасна, уртуудыг нь биш.", "Subtract the squares, not the lengths.")],
             (f"$F$ нь $P$-ийн проекц. Гурван перпендикулярын теоремоор $FH \\perp OA$, $FK \\perp OB$. $PH = PK$ тул $FH = FK$, иймээс $OHFK$ квадрат. $OH^2 = {e}^2 - {d}^2 = {t2}$ тул $FH^2 = {t2}$. $PF^2 = {d}^2 - {t2} = {v**2}$, $PF = {v}$.", f"Let $F$ be the projection of $P$. By the theorem of three perpendiculars $FH \\perp OA$ and $FK \\perp OB$. $PH = PK$ gives $FH = FK$, so $OHFK$ is a square. $OH^2 = {e}^2 - {d}^2 = {t2}$, so $FH^2 = {t2}$. $PF^2 = {d}^2 - {t2} = {v**2}$ and $PF = {v}$."),
             ("$P$-ийн проекцыг $F$ гэе. $OHFK$ ямар дөрвөн өнцөгт вэ?", "Let $F$ be the projection of $P$. What kind of quadrilateral is $OHFK$?"), [f"Eq({d}**2 - ({e}**2 - {d}**2), {v}**2)"], fig=space(pts, objs, "OABPHK", height=190))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Шулуун ба хавтгайн хоорондох өнцөг", "The angle between a line and a plane"),
          ("Өнцгийг шулуун ба түүний проекцын хооронд хэмжинэ. Эхлээд проекцыг олоорой.", "The angle is measured between the line and its projection. Find the projection first."),
          ("Проекцыг байгуулж, шулуун ба хавтгайн хоорондох өнцгийг тэгш өнцөгт гурвалжнаас олох.", "Draw the projection and find the angle between a line and a plane from a right triangle."),
          ("$PF \\perp \\alpha$ бол $FA$ нь $PA$-ийн проекц, $\\theta = \\angle PAF$ нь $PA$ ба $\\alpha$ хавтгайн хоорондох өнцөг: $\\sin\\theta = \\frac{PF}{PA}$, $\\cos\\theta = \\frac{FA}{PA}$.",
           "If $PF \\perp \\alpha$, then $FA$ is the projection of $PA$, and $\\theta = \\angle PAF$ is the angle between $PA$ and the plane $\\alpha$: $\\sin\\theta = \\frac{PF}{PA}$ and $\\cos\\theta = \\frac{FA}{PA}$."))


@E_.kind("stripped-drill", 1, [(2, 3, 4, 0), (5, 7, 12, 1), (15, 8, 6, 2)])
def _(a, b, c, i):
    u, x, y, name, foot, far = [(rt(b * b + c * c), b, c, "BCC_1B_1", "B", "BC_1"), (rt(a * a + c * c), a, c, "ABB_1A_1", "B_1", "AB_1"), (rt(a * a + b * b), a, b, "ABCD", "C", "AC")][i]
    rest = [rt(p * p + q * q) for p, q in combinations((a, b, c), 2)]
    rest = [r for r in rest if sp.simplify(r - u) != 0]
    diag = rt(a * a + b * b + c * c)
    end = [("$A$ цэгээс энэ хавтгайд татсан перпендикуляр $AB$ тул проекц нь $BC_1$", "The perpendicular from $A$ to this plane is $AB$, so the projection is $BC_1$"), ("$C_1$ цэгээс энэ хавтгайд татсан перпендикуляр $C_1B_1$ тул проекц нь $AB_1$", "The perpendicular from $C_1$ to this plane is $C_1B_1$, so the projection is $AB_1$"), ("$C_1$ цэгээс энэ хавтгайд татсан перпендикуляр $C_1C$ тул проекц нь $AC$", "The perpendicular from $C_1$ to this plane is $C_1C$, so the projection is $AC$")][i]
    other = ("Энэ нь $AC_1$-ийн өөр талс дээрх проекцын урт. Асуусан хавтгайд перпендикуляр ирмэгийг олоорой.", "That is the projection of $AC_1$ on another face. Find the edge perpendicular to the plane in the question.")
    return P(f"Зурагт {CUBE} тэгш өнцөгт параллелепипед өгөв. $AB = {a}$, $BC = {b}$, $AA_1 = {c}$. $AC_1$ хэрчмийн ${name}$ хавтгай дээрх проекцын уртыг олоорой.", f"The figure shows the rectangular box {CUBE}. $AB = {a}$, $BC = {b}$ and $AA_1 = {c}$. Find the length of the projection of the segment $AC_1$ on the plane ${name}$.",
             n(u), [w(rest[0], *other, tag="not-projection"), w(rest[1], *other, tag="not-projection"), w(diag, "Энэ нь $AC_1$ хэрчмийн өөрийнх нь урт.", "That is the length of the segment $AC_1$ itself.", tag="not-projection")],
             (f"{end[0]}. ${far} = \\sqrt{{{x}^2 + {y}^2}} = {u}$.", f"{end[1]}. ${far} = \\sqrt{{{x}^2 + {y}^2}} = {u}$."),
             ("Хэрчмийн аль төгсгөл энэ хавтгайд оршиж байна вэ? Нөгөө төгсгөлөөс нь перпендикуляр буулгаарай.", "What end of the segment lies in this plane? Draw the perpendicular from the other end."), [f"Eq(sqrt({x}**2 + {y}**2), {u})"],
             fig=solid(box(a, b, c), BF, acc("Ac"), labels={("A", "B"): a}))


@E_.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    ln, pl, v = [("Ab", "ABCD", 45), ("aB", "BDdb", 30), ("AC", "BDdb", 90)][i]
    pts = box()
    same(sin_plane(pts[ln[0]], pts[ln[1]], *(pts[k] for k in pl[:3])), sn(v))
    L, N = L3(ln), L3(pl)
    why = [("$BB_1 \\perp (ABCD)$ тул $AB_1$-ийн проекц нь $AB$. $\\angle B_1AB$ нь квадратын тал ба диагоналийн хоорондох өнцөг, $45^\\circ$.", "$BB_1 \\perp (ABCD)$, so the projection of $AB_1$ is $AB$. $\\angle B_1AB$ is the angle between a side and a diagonal of a square, $45^\\circ$."),
           ("$A_1$ цэгээс $B_1D_1$ руу $A_1O$ перпендикуляр буулгавал энэ нь $BDD_1B_1$ хавтгайд перпендикуляр. Кубын ирмэгийг $a$ гэвэл $A_1O = \\frac{a\\sqrt{2}}{2}$, $A_1B = a\\sqrt{2}$. Өнцгийн синус нь $\\frac{1}{2}$, өнцөг нь $30^\\circ$.", "The perpendicular $A_1O$ from $A_1$ to $B_1D_1$ is perpendicular to the plane $BDD_1B_1$. If the edge is $a$, then $A_1O = \\frac{a\\sqrt{2}}{2}$ and $A_1B = a\\sqrt{2}$. The sine is $\\frac{1}{2}$, so the angle is $30^\\circ$."),
           ("$AC \\perp BD$ (квадратын диагональ), $AC \\perp BB_1$. $BD$ ба $BB_1$ огтлолцох тул $AC$ нь хавтгайд перпендикуляр, өнцөг $90^\\circ$.", "$AC \\perp BD$ (diagonals of a square) and $AC \\perp BB_1$. $BD$ and $BB_1$ meet, so $AC$ is perpendicular to the plane and the angle is $90^\\circ$.")][i]
    wr = [[w(deg(90), "$AB_1$ шулуун суурьт перпендикуляр биш. Перпендикуляр нь $BB_1$.", "The line $AB_1$ is not perpendicular to the base. $BB_1$ is.", tag="not-projection"), w(deg(60), "Энэ нь $AB_1$ ба $AC$-ийн хоорондох өнцөг. $AC$ нь $AB_1$-ийн проекц биш.", "That is the angle between $AB_1$ and $AC$, and $AC$ is not the projection of $AB_1$.", tag="not-projection"), w(deg(30), "$ABB_1$ гурвалжны катетууд тэнцүү.", "The legs of the triangle $ABB_1$ are equal.", tag="not-projection")],
          [w(deg(45), "Энэ нь $A_1B$ ба $BB_1$-ийн хоорондох өнцөг. $BB_1$ нь $A_1B$-ийн проекц биш.", "That is the angle between $A_1B$ and $BB_1$, and $BB_1$ is not the projection of $A_1B$.", tag="not-projection"), w(deg(60), "Энэ нь $A_1B$ ба $BD$-ийн хоорондох өнцөг. $BD$ нь $A_1B$-ийн проекц биш.", "That is the angle between $A_1B$ and $BD$, and $BD$ is not the projection of $A_1B$.", tag="not-projection"), w(deg(90), "Хавтгайд перпендикуляр нь $A_1C_1$ шулуун, $A_1B$ биш.", "The line perpendicular to the plane is $A_1C_1$, not $A_1B$.", tag="not-projection")],
          [w(deg(45), "Энэ нь $AC$ ба $AB$-ийн хоорондох өнцөг.", "That is the angle between $AC$ and $AB$.", tag="not-projection"), w(deg(60), "$AC$ нь хавтгайн $BD$ ба $BB_1$ шулуунтай ямар өнцөг үүсгэх вэ?", "What angles does $AC$ make with the lines $BD$ and $BB_1$ of the plane?", tag="not-projection"), w(deg(0), "$0^\\circ$ бол шулуун хавтгайтай параллель эсвэл түүнд оршино гэсэн үг. $AC$ нь хавтгайг огтолж байна.", "$0^\\circ$ would mean that the line is parallel to the plane or lies in it. $AC$ cuts the plane.", tag="not-projection")]][i]
    return P(f"Зурагт {CUBE} куб өгөв. ${L}$ шулуун ба ${N}$ хавтгайн хоорондох өнцөг хэдэн градус вэ?", f"The figure shows the cube {CUBE}. How many degrees is the angle between the line ${L}$ and the plane ${N}$?",
             deg(v), wr, why, ("Шулууны нэг цэгээс хавтгайд перпендикуляр буулгаад проекцыг нь олоорой.", "Drop a perpendicular to the plane from a point of the line and find the projection."), [[f"Eq(tan(pi/4), 1)"], ["Eq(sin(pi/6), (sqrt(2)/2)/sqrt(2))"], ["Eq(1*(-1) + 1*1 + 0*0, 0)", "Eq(1*0 + 1*0 + 0*1, 0)"]][i],
             fig=solid(pts, BF, [*acc(ln), *(["bd"] if i else [])], extra=[shade(*pl)]))


@E_.kind("reverse", 3, [(8, 30, 45), (10, 30, 30), (12, 45, 30)])
def _(d, p, q):
    h, b = d * sn(p), d * sn(q)
    v = rt(sp.simplify(d * d - h ** 2 - b ** 2))
    pts = box(v, b, h)
    same(sin_plane(pts["A"], pts["c"], pts["A"], pts["B"], pts["C"]), sn(p))
    same(sin_plane(pts["A"], pts["c"], pts["A"], pts["B"], pts["b"]), sn(q))
    return P(f"{CUBE} тэгш өнцөгт параллелепипедийн $AC_1$ диагональ ${d}$ урттай. Тэр $ABCD$ хавтгайтай ${p}^\\circ$, $ABB_1A_1$ хавтгайтай ${q}^\\circ$ өнцөг үүсгэнэ. $AB$ ирмэгийн уртыг олоорой. {ROOT[0]} Зураг масштабгүй.", f"The diagonal $AC_1$ of the rectangular box {CUBE} is ${d}$ long. It makes an angle of ${p}^\\circ$ with the plane $ABCD$ and ${q}^\\circ$ with the plane $ABB_1A_1$. Find the length of the edge $AB$. {ROOT[1]} The figure is not to scale.",
             n(v), [w(h, "Энэ нь $AA_1$ ирмэгийн урт.", "That is the length of the edge $AA_1$.", tag="not-projection"), w(b, "Энэ нь $BC$ ирмэгийн урт.", "That is the length of the edge $BC$.", tag="not-projection"), w(d * cs(p) * cs(q), "Хоёр косинусыг үржүүлжээ. Хоёр дахь өнцгийг $AC$-ээс биш, $AC_1$-ээс хэмжсэн.", "Two cosines were multiplied. But the second angle is measured from $AC_1$, not from $AC$.", tag="not-projection"), w(d * cs(p), "Энэ нь $AC$ диагоналийн урт.", "That is the length of the diagonal $AC$.", tag="not-projection"), w(d * cs(q), "Энэ нь $AB_1$ диагоналийн урт.", "That is the length of the diagonal $AB_1$.", tag="not-projection")],
             (f"$C_1C \\perp (ABCD)$ тул $AA_1 = CC_1 = {d}\\sin {p}^\\circ = {tx(h)}$. $C_1B_1 \\perp (ABB_1A_1)$ тул $BC = {d}\\sin {q}^\\circ = {tx(b)}$. $AB^2 = {d*d} - {tx(h**2)} - {tx(b**2)} = {tx(v**2)}$, $AB = {tx(v)}$.", f"$C_1C \\perp (ABCD)$, so $AA_1 = CC_1 = {d}\\sin {p}^\\circ = {tx(h)}$. $C_1B_1 \\perp (ABB_1A_1)$, so $BC = {d}\\sin {q}^\\circ = {tx(b)}$. $AB^2 = {d*d} - {tx(h**2)} - {tx(b**2)} = {tx(v**2)}$ and $AB = {tx(v)}$."),
             ("Өнцөг бүрийн синус нэг ирмэгийг өгнө. $AC_1^2 = AB^2 + BC^2 + AA_1^2$.", "The sine of each angle gives one edge. $AC_1^2 = AB^2 + BC^2 + AA_1^2$."), [f"Eq({d}**2, ({d}*sin(pi*{p}/180))**2 + ({d}*sin(pi*{q}/180))**2 + ({v})**2)"],
             fig=solid(box(5, 4, 5.6), BF, acc("Ac")))


@E_.kind("figure", 2, [(12, 30, 60), (10, 45, 30), (8, 60, 30)])
def _(d, p, q):
    h = d * sn(p)
    v = h / sn(q)
    k = 3.8 / float(h)
    fa, fb = float(h / tn(p)) * k, float(h / tn(q)) * k
    pts = dict(F=(0, 1.8, 0), P=(0, 1.8, 3.8), A=(-fa, 1.8, 0), B=(fb, 1.8, 0))
    objs = [seg("P", "F", dashed=True), seg("P", "A"), seg("P", "B"), seg("A", "B", dashed=True), ang("F", "P", "A" if p < q else "B", right=True), ang("A", "P", "F", f"{p}°"), ang("B", "P", "F", f"{q}°")]
    return P(f"Зурагт $P$ цэгээс $\\alpha$ хавтгайд татсан $PA$ ба $PB$ налуу хэрчим хавтгайтай харгалзан ${p}^\\circ$ ба ${q}^\\circ$ өнцөг үүсгэнэ. $PA = {d}$ бол $PB$ хэрчмийн уртыг хураангуй язгуур хэлбэрээр бичээрэй.", f"In the figure the slanted segments $PA$ and $PB$ from the point $P$ make angles of ${p}^\\circ$ and ${q}^\\circ$, in this order, with the plane $\\alpha$. $PA = {d}$. Give the length of $PB$ in simplest radical form.",
             n(v), [w(h, "Энэ нь $P$ цэгээс хавтгай хүртэлх зай.", "That is the distance from $P$ to the plane."), w(d * sn(q), f"$PA$-г ${q}^\\circ$ өнцгийн синусаар үржүүлжээ. Энэ өнцөг $PB$-д хамаарна.", f"$PA$ was multiplied by the sine of ${q}^\\circ$, but that angle belongs to $PB$."), w(h / cs(q), "Синусын оронд косинус хэрэглэжээ. Перпендикуляр нь өнцгийн эсрэг катет.", "The cosine was used in place of the sine. The perpendicular is the leg opposite the angle.")],
             (f"$PF \\perp \\alpha$ татъя. Энэ нь хоёр гурвалжны нийтлэг катет: $PF = {d}\\sin {p}^\\circ = {tx(h)}$. $PB = PF \\div \\sin {q}^\\circ = {tx(v)}$.", f"Draw $PF \\perp \\alpha$. It is a common leg of the two triangles: $PF = {d}\\sin {p}^\\circ = {tx(h)}$. $PB = PF \\div \\sin {q}^\\circ = {tx(v)}$."),
             ("Хоёр гурвалжинд ямар урт нийтлэг вэ?", "What length do the two triangles share?"), [f"Eq({d}*sin(pi*{p}/180)/sin(pi*{q}/180), {v})"],
             fig=space(pts, objs, "PAB", sheet=(-fa - 1.8, fb + 1.8, 0, 6.6), height=210))


@E_.kind("multi-step", 3, [(6, 45, 120), (4, 30, 60), (6, 60, 90)])
def _(h, t, f):
    r = h / tn(t)
    v = rt(sp.simplify(2 * r * r * (1 - cs(f))))
    same(dist((r, 0, 0), (r * cs(f), r * sn(f), 0)), v)
    s = h / sn(t)
    k = 3.8 / h if t > 30 else 3.0 / h
    R_ = float(r) * k
    import math
    a0 = {120: -80, 60: -65, 90: -75}[f]
    at = lambda g: (R_ * math.cos(math.radians(g)), R_ * math.sin(math.radians(g)), 0)
    pts = dict(F=(0, 0, 0), P=(0, 0, h * k), A=at(a0 - f / 2 - 10), B=at(a0 + f / 2 - 10))
    m = R_ + 0.7
    objs = [seg("P", "F", dashed=True), seg("P", "A"), seg("P", "B"), seg("F", "A", dashed=True), seg("F", "B", dashed=True), seg("A", "B", color="accent")]
    return P(f"$PF$ хэрчим $\\alpha$ хавтгайд перпендикуляр, $F$ нь $\\alpha$ дээр оршино, $PF = {h}$. $PA$ ба $PB$ налуу хэрчим тус бүр $\\alpha$ хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. $\\angle AFB = {f}^\\circ$ бол $AB$ хэрчмийн уртыг хураангуй язгуур хэлбэрээр бичээрэй.", f"The segment $PF$ is perpendicular to the plane $\\alpha$, $F$ lies in $\\alpha$, and $PF = {h}$. Each of the slanted segments $PA$ and $PB$ makes an angle of ${t}^\\circ$ with $\\alpha$. $\\angle AFB = {f}^\\circ$. Give the length of $AB$ in simplest radical form.",
             n(v), [w(r, "Энэ нь $FA$ проекцын урт.", "That is the length of the projection $FA$."), w(rt(sp.simplify(2 * s * s * (1 - cs(f)))), f"${f}^\\circ$ нь $PA$, $PB$-ийн биш, $FA$, $FB$ проекцуудын хоорондох өнцөг.", f"${f}^\\circ$ is the angle between the projections $FA$ and $FB$, not between $PA$ and $PB$."), w(2 * r, "$A$, $F$, $B$ цэгүүд нэг шулуун дээр оршихгүй.", "The points $A$, $F$ and $B$ are not on one line."), w(h, "Энэ нь перпендикулярын урт.", "That is the length of the perpendicular.")],
             (f"$FA = FB = {h} \\div \\text{{tg}}\\,{t}^\\circ = {tx(r)}$. $AFB$ гурвалжинд косинусын теорем хэрэглэвэл $AB^2 = 2 \\cdot {tx(r**2)} \\cdot (1 - \\cos {f}^\\circ) = {tx(v**2)}$. $AB = {tx(v)}$.", f"$FA = FB = {h} \\div \\text{{tan}}\\,{t}^\\circ = {tx(r)}$. The law of cosines in the triangle $AFB$ gives $AB^2 = 2 \\cdot {tx(r**2)} \\cdot (1 - \\cos {f}^\\circ) = {tx(v**2)}$. $AB = {tx(v)}$."),
             ("Эхлээд $FA$ ба $FB$ проекцын уртыг олоод, дараа нь хавтгайд орших $AFB$ гурвалжныг бодоорой.", "First find the projections $FA$ and $FB$, then solve the triangle $AFB$ in the plane."), [f"Eq(2*({h}/tan(pi*{t}/180))**2*(1-cos(pi*{f}/180)), ({v})**2)"],
             fig=space(pts, objs, "PFAB", sheet=(-m, m, -m, 0.55 * m), height=200))


@E_.kind("modelling", 2, [(6,), (9,), (Q(15, 2),)])
def _(h):
    from bank_kit import dec
    L = 2 * h
    v = L * 2
    H = dec(h)
    wr = lambda t: (f"{t} секунд", f"{t} seconds")
    pts = dict(A=(0, 1.2, 0), B=(5.2, 1.2, 3.0), F=(5.2, 1.2, 0))
    pts["B"] = (5.2, 1.2, 5.2 / 3 ** .5)
    return P(f"Эскалатор шалны хавтгайтай $30^\\circ$ өнцөг үүсгэж, хүнийг ${H}$ м өндөрт гаргана. Гишгүүр нь эскалаторын дагуу секундэд $0.5$ м шилжинэ. Эскалатор дээр хөдлөлгүй зогссон хүн дээд захад хэдэн секундэд хүрэх вэ?", f"An escalator makes an angle of $30^\\circ$ with the plane of the floor and lifts people ${H}$ m. Its steps move $0.5$ m per second along the escalator. How many seconds does it take a person who stands still on it to reach the top?",
             wr(n(v)), [w(wr(n(h * 2)), "Өндрийг хурданд хуваажээ. Хүн босоо биш, эскалаторын дагуу шилжинэ.", "The height was divided by the speed. The person moves along the escalator, not straight up."), w(wr(f"${dec(L/2)}$"), "Уртыг хурдаар үржүүлжээ. Хугацааг олохдоо хуваана.", "The length was multiplied by the speed. Divide to find a time."), w(wr(n(h / cs(30) * 2)), "Синусын оронд косинус хэрэглэжээ. Өндөр нь $30^\\circ$ өнцгийн эсрэг катет.", "The cosine was used in place of the sine. The height is the leg opposite the $30^\\circ$ angle.")],
             (f"Эскалаторын урт ${H} \\div \\sin 30^\\circ = {tx(L)}$ м. Хугацаа ${tx(L)} \\div 0.5 = {tx(v)}$ секунд.", f"The escalator is ${H} \\div \\sin 30^\\circ = {tx(L)}$ m long. The time is ${tx(L)} \\div 0.5 = {tx(v)}$ seconds."),
             ("Эхлээд эскалаторын уртыг олоорой.", "First find the length of the escalator."), [f"Eq({S(h)}/sin(pi/6)/Rational(1,2), {v})"],
             fig=space(pts, [seg("A", "B", color="accent"), seg("A", "F"), seg("F", "B", dashed=True), ang("F", "A", "B", right=True), ang("A", "F", "B", "30°")], "", height=170))


@E_.kind("explain", 3, [(40,), (65,), (72,)])
def _(t):
    v = 90 - t + 1
    return P(f"$\\ell$ шулуун $\\alpha$ хавтгайг $A$ цэгт огтолж, хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. $\\alpha$ хавтгайд орших, $A$ цэгийг дайрсан шулуун бүрийн $\\ell$ шулуунтай үүсгэх өнцгийг хэмжив ($0^\\circ$-аас $90^\\circ$ хүртэл). Энд хэдэн өөр бүхэл градустай өнцөг гарах вэ?", f"The line $\\ell$ meets the plane $\\alpha$ at $A$ and makes an angle of ${t}^\\circ$ with the plane. For every line in $\\alpha$ through $A$, the angle that it makes with $\\ell$ is measured (from $0^\\circ$ to $90^\\circ$). How many different whole numbers of degrees appear?",
             n(v), [w(v - 1, "Хоёр захын утга хоёулаа гарна. Нэгийг нь орхижээ.", "Both end values appear. One of them was missed.", tag="miscount"), w(t + 1, f"Хавтгайн шулуунуудтай үүсгэх өнцөг ${t}^\\circ$-аас бага байж чадахгүй. Проекцтой үүсгэх өнцөг нь хамгийн бага.", f"The angle with a line of the plane cannot be less than ${t}^\\circ$. The angle with the projection is the smallest one.", tag="miscount"), w(91, "$0^\\circ$ зэрэг бага өнцөг гарахгүй. Хамгийн бага өнцөг аль шулуунтай үүсэх вэ?", "Small angles such as $0^\\circ$ do not appear. With what line is the angle smallest?", tag="miscount")],
             (f"Хамгийн бага өнцөг проекцтой үүсэх ${t}^\\circ$. Проекцод перпендикуляр шулуунтай $90^\\circ$ өнцөг үүсгэнэ. Шулууныг эргүүлэхэд өнцөг ${t}^\\circ$-аас $90^\\circ$ хүртэл тасралтгүй өөрчлөгдөх тул $90 - {t} + 1 = {v}$ утга гарна.", f"The smallest angle, ${t}^\\circ$, is the one with the projection. With the line perpendicular to the projection the angle is $90^\\circ$. As the line turns, the angle takes every value from ${t}^\\circ$ to $90^\\circ$, so $90 - {t} + 1 = {v}$ whole numbers appear."),
             ("Аль шулуунтай хамгийн бага, аль шулуунтай хамгийн том өнцөг үүсэх вэ?", "With what line is the angle smallest, and with what line is it largest?"), [f"Eq(90 - {t} + 1, {v})"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Солбисон шулуун ба хавтгайнуудын өнцөг", "Angles between skew lines and between planes"),
          ("Хоёр хавтгайн өнцгийг ирмэгт нь перпендикуляр хоёр цацрагаар хэмжинэ.", "Measure the angle between two planes with two rays perpendicular to their edge."),
          ("Солбисон шулуунуудын өнцөг ба хоёр талст өнцгийг хавтгай өнцөг болгож бодох.", "Turn the angle between skew lines or a dihedral angle into a plane angle and calculate."),
          ("Солбисон хоёр шулууны өнцгийг олохдоо нэгийг нь параллель зөөж нөгөөтэй нь огтлолцуулна. Хоёр талст өнцөг нь ирмэгийн нэг цэгээс хоёр хагас хавтгайд татсан, ирмэгт перпендикуляр хоёр цацрагийн хоорондох өнцөг.",
           "To find the angle between two skew lines, move one of them parallel to itself until it meets the other. A dihedral angle is the angle between two rays from one point of the edge, one in each half-plane, both perpendicular to the edge."))


@F_.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    p, q, v = [("Aa", "Bc", 45), ("AC", "bd", 90), ("Ab", "Bc", 60)][i]
    pts = box()
    assert relation(*(pts[k] for k in p + q)) == "skew"
    same(cos_lines(*(pts[k] for k in p + q)), cs(v))
    why = [("$AA_1 \\parallel BB_1$ тул $\\angle B_1BC_1$ өнцгийг олно. Энэ нь квадратын тал ба диагоналийн хоорондох өнцөг, $45^\\circ$.", "$AA_1 \\parallel BB_1$, so find $\\angle B_1BC_1$. It is the angle between a side and a diagonal of a square, $45^\\circ$."),
           ("$B_1D_1 \\parallel BD$ тул $AC$ ба $BD$-ийн хоорондох өнцгийг олно. Квадратын диагональ перпендикуляр, $90^\\circ$.", "$B_1D_1 \\parallel BD$, so find the angle between $AC$ and $BD$. The diagonals of a square are perpendicular, $90^\\circ$."),
           ("$BC_1 \\parallel AD_1$ тул $\\angle B_1AD_1$ өнцгийг олно. $AB_1$, $AD_1$, $B_1D_1$ гурвуулаа талсын диагональ тул $AB_1D_1$ зөв гурвалжин, өнцөг $60^\\circ$.", "$BC_1 \\parallel AD_1$, so find $\\angle B_1AD_1$. $AB_1$, $AD_1$ and $B_1D_1$ are all face diagonals, so the triangle $AB_1D_1$ is equilateral and the angle is $60^\\circ$.")][i]
    wr = [[w(deg(90), "$AA_1$ нь $BC$ ирмэгт перпендикуляр, харин $BC_1$-д биш.", "$AA_1$ is perpendicular to the edge $BC$, but not to $BC_1$."), w(deg(0), "$0^\\circ$ бол шулуунууд параллель гэсэн үг.", "$0^\\circ$ would mean that the lines are parallel."), w(deg(60), "$BB_1C_1$ гурвалжны катетууд тэнцүү.", "The legs of the triangle $BB_1C_1$ are equal.")],
          [w(deg(0), "$B_1D_1$ нь $AC$-тэй биш, $BD$-тэй параллель.", "$B_1D_1$ is parallel to $BD$, not to $AC$."), w(deg(45), "Энэ нь $AC$ ба кубын ирмэгийн хоорондох өнцөг.", "That is the angle between $AC$ and an edge of the cube."), w(deg(60), "$B_1D_1$-ийг доод суурь руу параллель зөөгөөрэй. Ямар дүрсийн диагональ болох вэ?", "Move $B_1D_1$ down to the bottom base. It becomes a diagonal of what shape?")],
          [w(deg(45), "Энэ нь талсын диагональ ба ирмэгийн хоорондох өнцөг.", "That is the angle between a face diagonal and an edge."), w(deg(90), "Талсууд нь перпендикуляр боловч диагоналиуд нь перпендикуляр биш.", "The faces are perpendicular, but these diagonals are not."), w(deg(30), "$AB_1D_1$ гурвалжны талуудыг хооронд нь жишээрэй.", "Compare the sides of the triangle $AB_1D_1$.")]][i]
    return P(f"Зурагт {CUBE} куб өгөв. ${L3(p)}$ ба ${L3(q)}$ солбисон шулуунуудын хоорондох өнцөг хэдэн градус вэ?", f"The figure shows the cube {CUBE}. How many degrees is the angle between the skew lines ${L3(p)}$ and ${L3(q)}$?",
             deg(v), [(x[0], "skew-angle", x[2]) for x in wr], why, ("Нэг шулууныг нь параллель зөөж, нөгөөтэй нь нийтлэг цэгтэй болгоорой.", "Move one line parallel to itself until it shares a point with the other."), [f"Eq(cos(pi*{v}/180), {cos_lines(*(pts[k] for k in p + q))})"], fig=solid(pts, BF, acc(p, q)))


@F_.kind("figure", 3, [(0,), (1,), (2,)])
def _(i):
    f, g, v = [("ABCD", "ABcd", 45), ("ABcd", "abCD", 90), ("ABcd", "AbcD", 60)][i]
    pts = box()
    same(cos_planes([pts[k] for k in f], [pts[k] for k in g]), cs(v))
    why = [("Хавтгайнууд $AB$ шулуунаар огтлолцоно. $BC \\perp AB$, $BC_1 \\perp AB$ тул өнцөг нь $\\angle CBC_1 = 45^\\circ$.", "The planes meet in the line $AB$. $BC \\perp AB$ and $BC_1 \\perp AB$, so the angle is $\\angle CBC_1 = 45^\\circ$."),
           ("Хоёр хавтгай хоёулаа $AB$ чиглэлтэй параллель тул $BCC_1B_1$ хавтгайд перпендикуляр. Тэр талсыг $BC_1$ ба $B_1C$ диагоналиар огтолно. Квадратын диагональ перпендикуляр, $90^\\circ$.", "Both planes are parallel to the direction $AB$, so both are perpendicular to the plane $BCC_1B_1$. They cut that face in its diagonals $BC_1$ and $B_1C$. The diagonals of a square are perpendicular, $90^\\circ$."),
           ("Хавтгайнууд $AC_1$ диагоналиар огтлолцоно. Нэг хавтгайд $B_1C$, нөгөөд нь $A_1B$ перпендикуляр. Хоёр хавтгайн өнцөг эдгээр перпендикулярын хоорондох өнцөгтэй тэнцүү. $A_1B \\parallel D_1C$, $B_1CD_1$ зөв гурвалжин тул $60^\\circ$.", "The planes meet in the diagonal $AC_1$. $B_1C$ is perpendicular to one plane and $A_1B$ to the other. The angle between the planes equals the angle between these perpendiculars. $A_1B \\parallel D_1C$ and the triangle $B_1CD_1$ is equilateral, so it is $60^\\circ$.")][i]
    wr = [[w(deg(90), "$ABCD$ хавтгайд перпендикуляр нь $ABB_1A_1$ талс. $ABC_1D_1$ хавтгай налуу.", "The face $ABB_1A_1$ is perpendicular to $ABCD$. The plane $ABC_1D_1$ leans."), w(deg(60), "$BCC_1$ гурвалжны катетууд тэнцүү.", "The legs of the triangle $BCC_1$ are equal."), w(deg(30), "Ирмэг нь $AB$. Түүнд перпендикуляр $BC$ ба $BC_1$ цацрагийг авч үзээрэй.", "The edge is $AB$. Look at the rays $BC$ and $BC_1$ perpendicular to it.")],
          [w(deg(45), "Энэ нь хавтгай бүрийн суурьтай үүсгэх өнцөг.", "That is the angle of each plane with the base."), w(deg(60), "Хоёр хавтгай $BCC_1B_1$ талсыг ямар хоёр шулуунаар огтлох вэ?", "In what two lines do the planes cut the face $BCC_1B_1$?"), w(deg(0), "Эдгээр хавтгай кубын төвийг хоёулаа дайрна. Тэд параллель биш.", "Both planes pass through the centre of the cube, so they are not parallel.")],
          [w(deg(90), "Хоёр хавтгайн перпендикуляр болох $B_1C$ ба $A_1B$-ийн хоорондох өнцгийг шалгаарай.", "Check the angle between $B_1C$ and $A_1B$, the perpendiculars to the two planes."), w(deg(45), "Энэ нь хавтгай бүрийн кубын талстай үүсгэх өнцөг.", "That is the angle of each plane with a face of the cube."), w(deg(30), "$B_1CD_1$ гурвалжны талууд тэнцүү. Өнцөг нь хэд вэ?", "The sides of the triangle $B_1CD_1$ are equal. How large are its angles?")]][i]
    return P(f"Зурагт {CUBE} куб өгөв. ${L3(f)}$ ба ${L3(g)}$ хавтгайн хоорондох өнцөг хэдэн градус вэ? Хурц эсвэл тэгш өнцгийг бичээрэй.", f"The figure shows the cube {CUBE}. How many degrees is the angle between the planes ${L3(f)}$ and ${L3(g)}$? Give the acute or right angle.",
             deg(v), [(x[0], "dihedral-not-perpendicular", x[2]) for x in wr], why, [("Хоёр хавтгайн огтлолцлын шулууныг олоод, түүнд перпендикуляр хоёр цацраг татаарай.", "Find the line in which the planes meet and draw two rays perpendicular to it."), ("Хоёр хавтгайн огтлолцлын шулуунд перпендикуляр талсыг олоорой.", "Find a face that is perpendicular to the line in which the planes meet."), ("Хавтгай бүрт перпендикуляр шулууныг талсын диагоналиудаас хайгаарай.", "Look among the face diagonals for a line perpendicular to each plane.")][i],
             [f"Eq(cos(pi*{v}/180), {cos_planes([pts[k] for k in f], [pts[k] for k in g])})"], fig=solid(pts, BF, [(p, q) for h in (f, g) for p, q in zip(h, h[1:] + h[:1]) if vec(pts[p], pts[q]).norm() > 4], extra=[shade(*f), shade(*g)]))


@F_.kind("figure", 2, [(10, 30), (12, 45), (8, 60)])
def _(d, t):
    import math
    v = d * sn(t)
    T = math.radians(t)
    # edge along y (depth); half-plane beta level, alpha rising at t
    L, D_ = 6.2, 4.2
    up = lambda s, y: (-s * math.cos(T), y, s * math.sin(T))
    pts = dict(e0=(0, 0, 0), e1=(0, D_, 0), b0=(-L, 0, 0), b1=(-L, D_, 0), a0=up(L, 0), a1=up(L, D_), M=(0, 1.6, 0), P=up(4.4, 1.6), K=(-4.4 * math.cos(T), 1.6, 0))
    pts["na"], pts["nb"] = up(L - 0.5, D_ - 0.8), (-L + 0.5, 0.8, 0)
    objs = [polygon("e0", "b0", "b1", "e1"), polygon("e0", "a0", "a1", "e1"), note("na", "α"), note("nb", "β"), seg("P", "M", color="accent"), seg("P", "K", dashed=True), seg("M", "K", dashed=True), ang("K", "P", "M", right=True)]
    return P(f"Зурагт $\\alpha$ ба $\\beta$ хагас хавтгайн үүсгэсэн хоёр талст өнцөг ${t}^\\circ$. $P$ цэг $\\alpha$ дээр оршино. Түүнээс ирмэг хүртэлх зай $PM = {d}$. $P$ цэгээс $\\beta$ хавтгай хүртэлх $PK$ зайг олоорой. {ROOT[0]}", f"In the figure the half-planes $\\alpha$ and $\\beta$ form a dihedral angle of ${t}^\\circ$. The point $P$ lies in $\\alpha$, and its distance to the edge is $PM = {d}$. Find the distance $PK$ from the point $P$ to the plane $\\beta$. {ROOT[1]}",
             n(v), [w(d * cs(t), "Энэ нь $MK$ хэрчмийн урт.", "That is the length of $MK$."), w(d * tn(t), "Синусын оронд тангенс хэрэглэжээ. $PM$ бол гипотенуз.", "The tangent was used in place of the sine. $PM$ is the hypotenuse."), w(d / sn(t), "Синуст хуваажээ. $PK$ нь $PM$-ээс богино.", "This was divided by the sine. $PK$ is shorter than $PM$."), w(d, "Ирмэг хүртэлх зай ба хавтгай хүртэлх зай өөр.", "The distance to the edge is not the distance to the plane."), w(Q(d, 2), f"$\\sin {t}^\\circ$ нь $\\frac{{1}}{{2}}$ биш.", f"$\\sin {t}^\\circ$ is not $\\frac{{1}}{{2}}$.")],
             (f"$PK \\perp \\beta$, $PM$ ирмэгт перпендикуляр тул гурван перпендикулярын теоремоор $KM$ мөн ирмэгт перпендикуляр. Иймээс $\\angle PMK = {t}^\\circ$, $PK = {d}\\sin {t}^\\circ = {tx(v)}$.", f"$PK \\perp \\beta$ and $PM$ is perpendicular to the edge, so by the theorem of three perpendiculars $KM$ is perpendicular to the edge too. So $\\angle PMK = {t}^\\circ$ and $PK = {d}\\sin {t}^\\circ = {tx(v)}$."),
             ("$PMK$ гурвалжны аль өнцөг хоёр талст өнцөгтэй тэнцүү вэ?", "What angle of the triangle $PMK$ equals the dihedral angle?"), [f"Eq({d}*sin(pi*{t}/180), {v})"], fig=space(pts, objs, "PMK", height=200))


@F_.kind("figure", 3, [(24, 60), (10, 45), (12, 30)])
def _(s, t):
    import math
    v = s * cs(t)
    T = math.radians(t)
    h = 4.6
    pts = dict(A=(1.2, 1.0, 0), B=(7.4, 1.0, 0), H=(4.0, 1.0, 0), C=(4.0, 1.0 + h * math.cos(T), h * math.sin(T)), c=(4.0, 1.0 + h * math.cos(T), 0))
    objs = [polygon("A", "B", "c", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("A", "c", dashed=True), seg("B", "c", dashed=True), seg("C", "c", dashed=True)]
    return P(f"Зурагт $ABC$ гурвалжны $AB$ тал $\\alpha$ хавтгайд оршино. Гурвалжны хавтгай $\\alpha$ хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. $C_1$ нь $C$ оройн $\\alpha$ хавтгай дээрх проекц. $ABC$ гурвалжны талбай ${s}$ бол $ABC_1$ гурвалжны талбайг олоорой. {ROOT[0]}", f"In the figure the side $AB$ of the triangle $ABC$ lies in the plane $\\alpha$. The plane of the triangle makes an angle of ${t}^\\circ$ with $\\alpha$. $C_1$ is the projection of the vertex $C$ on $\\alpha$. The area of the triangle $ABC$ is ${s}$. Find the area of the triangle $ABC_1$. {ROOT[1]}",
             n(v), [w(s / cs(t), "Косинуст хуваажээ. Проекцын талбай анхныхаасаа бага байна.", "This was divided by the cosine. The projection has the smaller area.", tag="wrong-area"), w(s * cs(t) ** 2, "Косинусаар хоёр удаа үржүүлжээ. Зөвхөн өндөр богиносно, $AB$ суурь хэвээр.", "This was multiplied by the cosine twice. Only the height gets shorter. The base $AB$ stays.", tag="wrong-area"), w(s * sn(t), "Косинусын оронд синус хэрэглэжээ. Өндрийн проекц нь өнцгийн хажуугийн катет.", "The sine was used in place of the cosine. The projection of the height is the leg next to the angle.", tag="wrong-area"), w(s, "$C$ оройг хавтгайд буулгахад гурвалжны өндөр богиносно.", "When $C$ is dropped to the plane, the height of the triangle gets shorter.", tag="wrong-area")],
             (f"$CH \\perp AB$ татвал $C_1H \\perp AB$ ба $\\angle CHC_1 = {t}^\\circ$. Хоёр гурвалжин ижил $AB$ суурьтай, өндөр нь $C_1H = CH \\cdot \\cos {t}^\\circ$. Талбай ${s}\\cos {t}^\\circ = {tx(v)}$.", f"Draw $CH \\perp AB$. Then $C_1H \\perp AB$ and $\\angle CHC_1 = {t}^\\circ$. The two triangles share the base $AB$, and $C_1H = CH \\cdot \\cos {t}^\\circ$. The area is ${s}\\cos {t}^\\circ = {tx(v)}$."),
             ("Хоёр гурвалжин ижил суурьтай. Өндрүүдийн харьцаа хэд вэ?", "The two triangles have the same base. What is the ratio of their heights?"), [f"Eq({s}*cos(pi*{t}/180), {v})"], fig=space({k: x for k, x in pts.items() if k != "H"}, objs, "ABCc", sheet=(0, 8.8, 0, 6.2), height=210))


@F_.kind("figure", 3, [(120, 5, 8), (60, 7, 8), (60, 5, 16)])
def _(t, a, b):
    import math
    v = rt(a * a + b * b + 2 * a * b * cs(t))
    assert v.is_integer
    R_ = v / sn(t)  # OP, the diameter of the circle through O, K, P, L
    x, y = math.asin(float(a / R_)), math.asin(float(b / R_))
    assert abs(x + y - math.radians(t)) < 1e-9, "the feet must lie on the half-planes"
    k = 6.5 / float(R_)
    r = float(R_) * k
    # drawn in the plane perpendicular to the edge: K on the lower ray
    pts = dict(O=(0, 0), P=(r * math.cos(x), r * math.sin(x)), K=(r * math.cos(x), 0))
    ol = r * math.cos(y)
    T = math.radians(t)
    pts |= {"L": (ol * math.cos(T), ol * math.sin(T)), "p_": (max(r * math.cos(x) + 1.2, 5), 0)}
    m = max(ol + 1.2, 4)
    pts |= {"q_": (m * math.cos(T), m * math.sin(T))}
    pts["t1"] = ((pts["P"][0] + pts["K"][0]) / 2 + 0.35, (pts["P"][1]) / 2)
    pts["t3"] = (1.9, 0.45)
    pl = (pts["P"], pts["L"])
    dx, dy = pl[1][0] - pl[0][0], pl[1][1] - pl[0][1]
    dd = (dx * dx + dy * dy) ** .5
    pts["t2"] = ((pl[0][0] + pl[1][0]) / 2 + dy / dd * 0.4, (pl[0][1] + pl[1][1]) / 2 - dx / dd * 0.4)
    objs = [seg("O", "p_"), seg("O", "q_"), seg("P", "K"), seg("P", "L"), ang("K", "P", "O", right=True), ang("L", "P", "O", right=True), ang("O", "K", "L", None if t == 120 else f"{t}°"), *([note("t3", f"{t}°")] if t == 120 else []), note("t1", a), note("t2", b)]
    fig = geo_fig(pts, objs, show="OPKL", height=200)
    w1 = 180 - t
    return P(f"$P$ цэг ${t}^\\circ$ хоёр талст өнцгийн дотор оршино. $P$ цэгээс талс бүрт татсан перпендикуляр $PK = {a}$, $PL = {b}$. $KL$ хэрчмийн уртыг олоорой. Зурагт ирмэгт перпендикуляр $PKL$ хавтгайг үзүүлэв, $O$ нь ирмэг дээр байна.", f"The point $P$ is inside a dihedral angle of ${t}^\\circ$. The perpendiculars from $P$ to the two faces are $PK = {a}$ and $PL = {b}$. Find the length of $KL$. The figure shows the plane $PKL$, which is perpendicular to the edge, and $O$ is on the edge.",
             n(v), [w(rt(a * a + b * b - 2 * a * b * cs(t)), f"$\\angle KPL$ нь ${t}^\\circ$ биш. $OKPL$ дөрвөн өнцөгтийн өнцгүүдийн нийлбэрийг хэрэглээрэй.", f"$\\angle KPL$ is not ${t}^\\circ$. Use the sum of the angles of the quadrilateral $OKPL$."), w(rt(a * a + b * b), "$\\angle KPL$ тэгш өнцөг биш тул Пифагорын теорем тохирохгүй.", "$\\angle KPL$ is not a right angle, so the Pythagorean theorem does not fit."), w(a + b, "$K$, $P$, $L$ нэг шулуун дээр оршихгүй.", "$K$, $P$ and $L$ are not on one line.")],
             (f"$OKPL$ дөрвөн өнцөгтийн $K$, $L$ өнцөг тэгш, $\\angle O = {t}^\\circ$ тул $\\angle KPL = {w1}^\\circ$. Косинусын теоремоор $KL^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b} \\cdot \\cos {w1}^\\circ = {v**2}$, $KL = {v}$.", f"In the quadrilateral $OKPL$ the angles $K$ and $L$ are right and $\\angle O = {t}^\\circ$, so $\\angle KPL = {w1}^\\circ$. By the law of cosines $KL^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b} \\cdot \\cos {w1}^\\circ = {v**2}$ and $KL = {v}$."),
             ("Эхлээд $\\angle KPL$ хэдэн градус болохыг олоорой.", "First find how many degrees $\\angle KPL$ is."), [f"Eq({a}**2 + {b}**2 - 2*{a}*{b}*cos(pi*{w1}/180), {v}**2)"], fig=fig)


@F_.kind("figure", 3, [(6, 90), (4, 120), (10, 60)])
def _(a, t):
    import math
    o = a * rt(2) / 2
    v = rt(sp.simplify(2 * o * o * (1 - cs(t))))
    B0, D0 = (o * cs(0), 0, 0), (o * cs(t), 0, o * sn(t))
    same(dist(B0, D0), v)
    same(dist(B0, (0, o, 0)), a)
    k = 5
    # the crease AC runs along x; triangle ABC stands towards us and lies flat, D is lifted
    T = math.radians(t)
    pts = dict(A=(-k, 0, 0), C=(k, 0, 0), B=(0, -k, 0), D=(0, -k * math.cos(T), k * math.sin(T)), O=(0, 0, 0))
    objs = [polygon("A", "B", "C"), polygon("A", "D", "C", fill=True), seg("A", "C"), seg("B", "D", color="accent", dashed=True), seg("O", "B", dashed=True), seg("O", "D", dashed=True)]
    return P(f"${a}$ талтай $ABCD$ квадрат цаасыг $AC$ диагоналиар нь нугалж, $ABC$ ба $ACD$ хагас хавтгайн хооронд ${t}^\\circ$ хоёр талст өнцөг үүсгэв. Зурагт $O$ нь $AC$-ийн дундаж цэг. $B$ ба $D$ оройн хоорондох зайг олоорой. {ROOT[0]}", f"A square sheet of paper $ABCD$ with side ${a}$ is folded along the diagonal $AC$ so that the half-planes $ABC$ and $ACD$ form a dihedral angle of ${t}^\\circ$. In the figure $O$ is the midpoint of $AC$. Find the distance between the vertices $B$ and $D$. {ROOT[1]}",
             n(v), [w(a * rt(2), "Энэ нь нугалахаас өмнөх $BD$ диагональ.", "That is the diagonal $BD$ before folding."), w(a, "Энэ нь квадратын тал. $B$ ба $D$ зэргэлдээ орой биш.", "That is the side of the square. $B$ and $D$ are not neighbouring vertices."), w(o, "Энэ нь $OB$ хэрчмийн урт.", "That is the length of $OB$."), w(Q(a, 2), "$OB$ нь талын биш, диагоналийн хагас.", "$OB$ is half of the diagonal, not half of the side.")],
             (f"$OB \\perp AC$, $OD \\perp AC$ тул $\\angle BOD = {t}^\\circ$. $OB = OD = {tx(o)}$. Косинусын теоремоор $BD^2 = 2 \\cdot {tx(o**2)} \\cdot (1 - \\cos {t}^\\circ) = {tx(v**2)}$, $BD = {tx(v)}$.", f"$OB \\perp AC$ and $OD \\perp AC$, so $\\angle BOD = {t}^\\circ$. $OB = OD = {tx(o)}$. By the law of cosines $BD^2 = 2 \\cdot {tx(o**2)} \\cdot (1 - \\cos {t}^\\circ) = {tx(v**2)}$ and $BD = {tx(v)}$."),
             ("Квадратын диагоналиуд перпендикуляр. $\\angle BOD$ хэдэн градус вэ?", "The diagonals of a square are perpendicular. How many degrees is $\\angle BOD$?"), [f"Eq(2*(sqrt(2)*{a}/2)**2*(1-cos(pi*{t}/180)), ({v})**2)"], fig=space(pts, objs, "ABCDO", height=190))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and correct the mistake"),
         ("Проекц, перпендикуляр зөв олдсон эсэхийг эхлээд шалгаарай.", "Check first whether the right projection or perpendicular was used."),
         ("Огторгуй дахь зай, өнцгийн бодолтын алдааг олж, зөв хариуг гаргах.", "Find the mistake in work on distances and angles in space and give the right answer."),
         ("Алхам бүрт хоёр зүйлийг асууна: энэ хэрчим үнэхээр перпендикуляр мөн үү, энэ шулуун үнэхээр проекц мөн үү.", "At each step ask two things: is this segment really perpendicular, and is this line really the projection?"))


@G.kind("find-the-mistake", 2, [(3, 4, 5), (8, 6, 5), (12, 5, 26)])
def _(a, b, c):
    d = rt(a * a + b * b)
    v = c / d
    same(sin_plane((0, 0, 0), (a, b, c), (0, 0, 0), (1, 0, 0), (0, 1, 0)), v / rt(1 + v * v))
    t = Q(c, a)
    return P(f"Зурагт {CUBE} тэгш өнцөгт параллелепипед өгөв. $AB = {a}$, $BC = {b}$, $AA_1 = {c}$. Билгүүн $AC_1$ шулуун ба $ABCD$ хавтгайн хоорондох өнцгийн тангенсыг $\\frac{{CC_1}}{{AB}} = {rat(t)}$ гэж олжээ. Алдааг нь засаж, зөв тангенсыг олоорой.", f"The figure shows the rectangular box {CUBE}. $AB = {a}$, $BC = {b}$ and $AA_1 = {c}$. Bilguun found the tangent of the angle between the line $AC_1$ and the plane $ABCD$ as $\\frac{{CC_1}}{{AB}} = {rat(t)}$. Correct his mistake and find the correct tangent.",
             n(v), [w(t, "Энэ нь Билгүүний алдаатай хариу. $AB$ нь $AC_1$-ийн проекц биш.", "That is Bilguun's wrong answer. $AB$ is not the projection of $AC_1$.", tag="not-projection"), w(Q(c, b), "$BC$ ч бас $AC_1$-ийн проекц биш.", "$BC$ is not the projection of $AC_1$ either.", tag="not-projection"), w(v / rt(1 + v * v), "Энэ нь өнцгийн синус.", "That is the sine of the angle.", tag="not-projection")],
             (f"$C_1C \\perp (ABCD)$ тул $AC_1$-ийн проекц нь $AC$. $AC = \\sqrt{{{a}^2 + {b}^2}} = {d}$. Тангенс $\\frac{{CC_1}}{{AC}} = \\frac{{{c}}}{{{d}}}{'' if sp.gcd(c, d) == 1 else ' = ' + tx(v)}$.", f"$C_1C \\perp (ABCD)$, so the projection of $AC_1$ is $AC$. $AC = \\sqrt{{{a}^2 + {b}^2}} = {d}$. The tangent is $\\frac{{CC_1}}{{AC}} = \\frac{{{c}}}{{{d}}}{'' if sp.gcd(c, d) == 1 else ' = ' + tx(v)}$."),
             ("$C_1$ цэгээс $ABCD$ хавтгайд татсан перпендикуляр хаана буух вэ?", "Where does the perpendicular from $C_1$ to the plane $ABCD$ land?"), [f"Eq({c}/sqrt({a}**2 + {b}**2), {S(v)})"], fig=solid(box(a, b, c), BF, acc("Ac"), height=210))


@G.kind("find-the-mistake", 2, [(4,), (6,), (10,)])
def _(e):
    pts = box(e, e, e)
    v = d_skew(pts["A"], pts["a"], pts["B"], pts["D"])
    same(v, e * rt(2) / 2)
    return P(f"Зурагт ${e}$ ирмэгтэй {CUBE} куб өгөв. Туяа «$AA_1$ ба $BD$ солбисон шулууны хоорондох зай $AB = {e}$» гэжээ. Алдааг нь засаж, энэ хоёр шулууны хоорондох хамгийн богино зайг хураангуй язгуур хэлбэрээр бичээрэй.", f"The figure shows the cube {CUBE} with edge ${e}$. Tuya says, “The distance between the skew lines $AA_1$ and $BD$ is $AB = {e}$.” Correct her mistake and give the shortest distance between these two lines in simplest radical form.",
             n(v), [w(e, "Энэ нь Туяагийн алдаатай хариу. $AB$ нь $BD$ шулуунд перпендикуляр биш.", "That is Tuya's wrong answer. $AB$ is not perpendicular to the line $BD$.", tag="not-common-perpendicular"), w(e * rt(2), "Энэ нь $BD$ диагоналийн урт.", "That is the length of the diagonal $BD$.", tag="not-common-perpendicular"), w(Q(e, 2), "$A$-аас $BD$ хүртэлх зай талын биш, диагоналийн хагастай тэнцүү.", "The distance from $A$ to $BD$ is half of the diagonal, not half of the side.", tag="not-common-perpendicular")],
             (f"$AC$ ба $BD$ нь $O$ цэгт огтлолцог. $AO \\perp BD$, мөн $AA_1$ суурьт перпендикуляр тул $AO \\perp AA_1$. Иймээс $AO$ нь хоёр шулууны нийтлэг перпендикуляр: $AO = \\frac{{AC}}{{2}} = {tx(v)}$.", f"Let $AC$ and $BD$ meet at $O$. $AO \\perp BD$, and $AA_1$ is perpendicular to the base, so $AO \\perp AA_1$. So $AO$ is the common perpendicular of the two lines: $AO = \\frac{{AC}}{{2}} = {tx(v)}$."),
             ("Хамгийн богино хэрчим хоёр шулуунд зэрэг перпендикуляр байх ёстой.", "The shortest segment has to be perpendicular to both lines."), [f"Eq(sqrt({e}**2 + {e}**2)/2, {v})"], fig=solid(pts, BF, acc("Aa", "BD")))


@G.kind("find-the-mistake", 3, [(0,), (1,), (2,)])
def _(i):
    giv, rows, bad, why, chk, fig, hint = [
        ((f"{CUBE} тэгш өнцөгт параллелепипедэд $AB = 6$, $BC = 8$. «$AC_1 \\perp BD$» гэж баталсан бодолт", f"In the rectangular box {CUBE}, $AB = 6$ and $BC = 8$. The table is a proof that $AC_1 \\perp BD$"),
         ["$CC_1 \\perp (ABCD)$", ("$AC_1$-ийн проекц нь $AC$", "the projection of $AC_1$ is $AC$"), ("$ABCD$ тэгш өнцөгт тул $AC \\perp BD$", "$ABCD$ is a rectangle, so $AC \\perp BD$"), ("иймээс $AC_1 \\perp BD$", "so $AC_1 \\perp BD$")], 3,
         ("Эхний хоёр мөр зөв. Тэгш өнцөгтийн диагональ зөвхөн квадрат үед перпендикуляр, энд $AB \\neq BC$. Алдаа $3$-р мөрөнд байна.", "The first two lines are right. The diagonals of a rectangle are perpendicular only in a square, and here $AB \\neq BC$. The mistake is in line $3$."), ["Ne(-6*6 + 8*8, 0)"], solid(box(6, 8, 3.2), BF, acc("Ac", "BD")), ("Тэгш өнцөгт болгоны диагональ перпендикуляр байдаг уу?", "Are the diagonals of every rectangle perpendicular?")),
        (("$SA \\perp (ABC)$, $\\angle ACB = 90^\\circ$, $SA = 3$, $AC = 4$. $S$ цэгээс $BC$ шулуун хүртэлх зайг олсон бодолт", "$SA \\perp (ABC)$, $\\angle ACB = 90^\\circ$, $SA = 3$ and $AC = 4$. The table finds the distance from $S$ to the line $BC$"),
         [("$SC$-ийн проекц нь $AC$", "the projection of $SC$ is $AC$"), ("$AC \\perp BC$ тул $SC \\perp BC$", "$AC \\perp BC$, so $SC \\perp BC$"), ("зай нь $SC$", "the distance is $SC$"), "$SC = \\sqrt{3^2 + 4^2} = 3 + 4 = 7$"], 4,
         ("Эхний гурван мөр гурван перпендикулярын теоремоор зөв. $\\sqrt{3^2 + 4^2} = \\sqrt{25} = 5$, $7$ биш. Алдаа $4$-р мөрөнд байна.", "The first three lines are right by the theorem of three perpendiculars. $\\sqrt{3^2 + 4^2} = \\sqrt{25} = 5$, not $7$. The mistake is in line $4$."), ["Eq(sqrt(3**2 + 4**2), 5)"],
         solid(dict(A=(0, 0, 0), C=(4, 0, 0), B=(4, 4.4, 0), S=(0, 0, 3)), ["ACB", "SAC", "SCB", "SAB"], show="ABCS", labels={("A", "C"): 4, ("S", "A"): 3}, extra=[ang("A", "S", "C", right=True), ang("C", "A", "B", right=True)]), ("Мөр бүрийг дараалан шалгаж, тооцоог нь бас давтаж бодоорой.", "Check the lines in order, and redo the calculation too.")),
        ((f"{CUBE} кубд $AB_1$ шулуун ба $BCC_1B_1$ хавтгайн хоорондох өнцгийг олсон бодолт", f"The table finds the angle between the line $AB_1$ and the plane $BCC_1B_1$ in the cube {CUBE}"),
         ["$AB \\perp (BCC_1B_1)$", ("$AB_1$-ийн проекц нь $CB_1$", "the projection of $AB_1$ is $CB_1$"), ("өнцөг нь $\\angle AB_1C$", "the angle is $\\angle AB_1C$"), ("$AB_1C$ зөв гурвалжин тул $60^\\circ$", "$AB_1C$ is equilateral, so $60^\\circ$")], 2,
         ("$1$-р мөр зөв. $A$ цэгээс татсан перпендикуляр $B$ цэгт буух тул проекц нь $CB_1$ биш, $BB_1$. Алдаа $2$-р мөрөнд байна. Зөв өнцөг $\\angle AB_1B = 45^\\circ$.", "Line $1$ is right. The perpendicular from $A$ lands at $B$, so the projection is $BB_1$, not $CB_1$. The mistake is in line $2$. The correct angle is $\\angle AB_1B = 45^\\circ$."), ["Eq(tan(pi/4), Rational(4, 4))"], solid(box(), BF, acc("Ab")), ("$A$ цэгээс татсан перпендикулярын суурь аль цэг вэ?", "What point is the foot of the perpendicular from $A$?"))][i]
    T = numbered(rows, "бодолт", "work")
    fb = lambda k: ("Энэ мөр зөв. Алдаа түүнээс хойш гарсан.", "This line is right. The mistake comes after it.") if k < bad else ("Энэ мөр өмнөх мөрөөсөө гарч ирсэн. Алдаа түүнээс өмнө гарсан.", "This line follows from the ones above. The mistake was made earlier.")
    return P(f"{giv[0]} хүснэгтэд байна. Алдаа анх гарсан мөрийн дугаарыг бичээрэй.{T[0]}", f"{giv[1]}. Write the number of the line where the mistake is first made.{T[1]}",
             n(bad), [w(k, *fb(k), tag="wrong-step") for k in (1, 2, 3, 4) if k != bad], why, hint, chk, fig=fig)


@G.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    k = [4, 3, 6][i]
    v = 180 - 360 // k
    if i == 0:
        fig, name = solid(box(), BF, acc("Ba", "Bc", "ac"), extra=()), (f"{CUBE} кубд", f"In the cube {CUBE}")
    else:
        pts, faces = prism3(k, 4 if k == 3 else 3, 4)
        keep = "ABCabc" if k == 3 else "ABCDEFabcdef"
        fig = solid({q: x for q, x in pts.items() if q in keep}, faces, acc("Ba", "Bc", "ac"), show=keep)
        name = [None, ("Суурь нь зөв гурвалжин $ABCA_1B_1C_1$ шулуун призмд", "In the right prism $ABCA_1B_1C_1$ whose base is an equilateral triangle,"), ("Суурь нь зөв зургаан өнцөгт $ABCDEFA_1B_1C_1D_1E_1F_1$ шулуун призмд", "In the right prism $ABCDEFA_1B_1C_1D_1E_1F_1$ whose base is a regular hexagon,")][i]
    en = name[1] if name[1].endswith(",") else name[1] + ","
    why = ("$BA_1$ ба $BC_1$ цацраг $BB_1$ ирмэгт перпендикуляр биш. $BA \\perp BB_1$, $BC \\perp BB_1$ тул хоёр талст өнцөг нь суурийн өнцөг", "The rays $BA_1$ and $BC_1$ are not perpendicular to the edge $BB_1$. $BA \\perp BB_1$ and $BC \\perp BB_1$, so the dihedral angle is the angle of the base")
    wr = {0: [w(deg(60), "Энэ нь $\\angle A_1BC_1$, Анугийн хэмжсэн буруу өнцөг.", "That is $\\angle A_1BC_1$, the wrong angle that Anu measured."), w(deg(45), "Энэ нь $BA_1$ ба $BB_1$-ийн хоорондох өнцөг.", "That is the angle between $BA_1$ and $BB_1$."), w(deg(120), "Суурь нь квадрат. Түүний өнцөг хэд вэ?", "The base is a square. How large are its angles?")],
          1: [w(deg(90), "Кубд ийм байдаг. Энд суурь нь зөв гурвалжин.", "That is so in a cube. Here the base is an equilateral triangle."), w(deg(120), "Энэ нь суурийн гадаад өнцөг.", "That is the exterior angle of the base."), w(deg(30), "Энэ нь суурийн өнцгийн хагас.", "That is half of the angle of the base.")],
          2: [w(deg(60), "Энэ нь суурийн гадаад өнцөг. Дотоод өнцгийг олоорой.", "That is the exterior angle of the base. Find the interior angle."), w(deg(90), "Кубд ийм байдаг. Энд суурь нь зөв зургаан өнцөгт.", "That is so in a cube. Here the base is a regular hexagon."), w(deg(108), "Энэ нь зөв таван өнцөгтийн өнцөг.", "That is the angle of a regular pentagon.")]}[i]
    return P(f"{name[0]} $ABB_1A_1$ ба $BCC_1B_1$ талсын үүсгэсэн хоёр талст өнцгийг олохын тулд Ану зурагт үзүүлсэн $\\angle A_1BC_1$ өнцгийг хэмжжээ. Алдааг нь засаж, хоёр талст өнцөг хэдэн градус болохыг бичээрэй.", f"{en} Anu measured the angle $\\angle A_1BC_1$ in the figure to find the dihedral angle between the faces $ABB_1A_1$ and $BCC_1B_1$. Correct her mistake and write how many degrees the dihedral angle is.",
             deg(v), [(x[0], "dihedral-not-perpendicular", x[2]) for x in wr], (f"{why[0]}: $\\angle ABC = {v}^\\circ$.", f"{why[1]}: $\\angle ABC = {v}^\\circ$."), ("$B$ цэгээс $BB_1$ ирмэгт перпендикуляр ямар цацрагууд гарах вэ?", "What rays from $B$ are perpendicular to the edge $BB_1$?"), [f"Eq(180 - Rational(360, {k}), {v})"], fig=fig)


@G.kind("find-the-mistake", 2, [(2, 3, 4), (3, 5, 12), (4, 6, 8)])
def _(a, b, c):
    pts = box(a, b, c)
    v = d_line(pts["a"], pts["C"], pts["D"])
    g = rt(a * a + b * b + c * c)
    same(v, rt(b * b + c * c))
    same(dist(pts["a"], pts["C"]), g)
    return P(f"Зурагт {CUBE} тэгш өнцөгт параллелепипед өгөв. $AB = {a}$, $BC = {b}$, $AA_1 = {c}$. Тэмүүлэн $A_1$ оройгоос $CD$ шулуун хүртэлх зайг $A_1C = {tx(g)}$ гэж олжээ. Алдааг нь засаж, зөв зайг олоорой.", f"The figure shows the rectangular box {CUBE}. $AB = {a}$, $BC = {b}$ and $AA_1 = {c}$. Temuulen found the distance from the vertex $A_1$ to the line $CD$ as $A_1C = {tx(g)}$. Correct his mistake and find the correct distance.",
             n(v), [w(g, "Энэ нь Тэмүүлэнгийн алдаатай хариу. $A_1C$ нь $CD$ шулуунд перпендикуляр биш.", "That is Temuulen's wrong answer. $A_1C$ is not perpendicular to the line $CD$.", tag="three-perpendiculars"), w(c, "Энэ нь $A_1$ цэгээс $ABCD$ хавтгай хүртэлх зай.", "That is the distance from $A_1$ to the plane $ABCD$.", tag="three-perpendiculars"), w(b, "Энэ нь $A$ цэгээс $CD$ шулуун хүртэлх зай.", "That is the distance from $A$ to the line $CD$.", tag="three-perpendiculars")],
             (f"$AD \\perp CD$ бөгөөд $AD$ нь $A_1D$-ийн проекц тул $A_1D \\perp CD$. Зай $A_1D = \\sqrt{{{b}^2 + {c}^2}} = {tx(v)}$.", f"$AD \\perp CD$ and $AD$ is the projection of $A_1D$, so $A_1D \\perp CD$. The distance is $A_1D = \\sqrt{{{b}^2 + {c}^2}} = {tx(v)}$."),
             ("$A$ цэгээс $CD$ шулуунд татсан перпендикуляр хаана буух вэ?", "Where does the perpendicular from $A$ to the line $CD$ land?"), [f"Eq(sqrt({b}**2 + {c}**2), {v})"], fig=solid(pts, BF, acc("aC", "CD"), height=210))


@G.kind("explain", 3, [(0,), (1,), (2,)])
def _(i):
    return claim(*[
        ("Нэг хавтгайд перпендикуляр хоёр өөр хавтгай хоорондоо параллель байна.", "Two different planes perpendicular to the same plane are parallel to each other.", "S",
         [("Кубын зэргэлдээ хоёр хажуу талс суурьт перпендикуляр. Тэд хоорондоо параллель уу?", "Two neighbouring side faces of a cube are perpendicular to the base. Are they parallel to each other?"), ("Кубын эсрэг хоёр хажуу талс суурьт перпендикуляр бөгөөд параллель.", "Two opposite side faces of a cube are perpendicular to the base, and they are parallel.")],
         ("Кубын хажуу талс бүр суурьт перпендикуляр. Эсрэг хоёр нь параллель, зэргэлдээ хоёр нь огтлолцоно.", "Every side face of a cube is perpendicular to the base. Two opposite ones are parallel, and two neighbouring ones meet."), ("Өрөөний хана бүр шаланд перпендикуляр. Хоёр ханыг өөр өөрөөр авч үзээрэй.", "Every wall of a room is perpendicular to the floor. Take two walls in different ways.")),
        ("Нэг хавтгайд перпендикуляр хоёр өөр шулуун хоорондоо параллель байна.", "Two different lines perpendicular to the same plane are parallel to each other.", "A",
         [("Хоёр шулуун хоёулаа хавтгайн шулуун бүрт перпендикуляр. Ийм шулуунууд өөр чиглэлтэй байж чадахгүй.", "Both lines are perpendicular to every line of the plane. Such lines cannot have different directions."), ("Кубын $AA_1$ ба $BB_1$ ирмэг $ABCD$ хавтгайд перпендикуляр бөгөөд параллель.", "The edges $AA_1$ and $BB_1$ of a cube are perpendicular to the plane $ABCD$, and they are parallel.")],
         ("Хавтгайд перпендикуляр чиглэл ганц байдаг. Иймээс хоёр шулуун ижил чиглэлтэй, ялгаатай тул параллель.", "There is only one direction perpendicular to a plane. So the two lines have the same direction, and since they are different, they are parallel."), ("Тэгш газар босоо зогссон хоёр шонг төсөөлөөрэй.", "Think of two upright posts on level ground.")),
        ("Нэг шулуунд перпендикуляр хоёр өөр хавтгай огтлолцоно.", "Two different planes perpendicular to the same line meet.", "N",
         [("Кубын $AA_1$ ирмэгт дээд ба доод талс хоёулаа перпендикуляр. Тэд огтлолцох уу?", "The top and the bottom of a cube are both perpendicular to the edge $AA_1$. Do they meet?"), ("Огтлолцвол нийтлэг цэгээс өгсөн шулуунд хоёр өөр перпендикуляр татаж болох байлаа. Энэ нь боломжгүй.", "If they met, there would be two different perpendiculars from a common point to the given line. That is impossible.")],
         ("Нэг шулуунд перпендикуляр хавтгайнууд параллель. Кубын дээд ба доод талс ийм.", "Planes perpendicular to the same line are parallel, like the top and the bottom of a cube."), ("Нэг босоо шонд углуулсан хэвтээ дугуй тавиуруудыг төсөөлөөрэй.", "Think of level round shelves threaded on one upright post.")),
    ][i])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("Огторгуйн бодлогыг хавтгай дахь тэгш өнцөгт гурвалжнууд болгон задлаарай.", "Break the problem in space into right triangles that lie in planes."),
         ("Зай, проекц, хоёр талст өнцгийг нэг бодлогод хослуулах.", "Combine distances, projections and dihedral angles in one problem."),
         ("Хэрэгтэй перпендикулярыг олж, яагаад перпендикуляр болохыг тайлбарлаад, дараа нь хавтгай гурвалжнуудыг дарааллаар нь бодно.", "Find the perpendicular that is needed, say why it is one, and then solve the plane triangles in order."))


@H.kind("multi-step", 2, [(6, 8, 5, 0), (5, 7, 9, 1), (4, 9, 7, 2)])
def _(a, b, c, i):
    pts = box(a, b, c)
    pts["K"] = (0, 0, sp.Rational(c, 3))
    p, q, v = [("AC", "bd", c), ("BK", "Cc", b), ("aB", "cD", b)][i]
    same(d_skew(*(pts[k] for k in p + q)), v)
    assert relation(*(pts[k] for k in p + q)) == "skew"
    dims = {"AB": a, "BC": b, "AA_1": c}
    good = {c: "AA_1", b: "BC"}[v]
    face = [("$ABCD$ ба $A_1B_1C_1D_1$", "$ABCD$ and $A_1B_1C_1D_1$"), ("$ABB_1A_1$ ба $CDD_1C_1$", "$ABB_1A_1$ and $CDD_1C_1$"), ("$ABB_1A_1$ ба $CDD_1C_1$", "$ABB_1A_1$ and $CDD_1C_1$")][i]
    extra = ("$K$ цэг $AA_1$ ирмэг дээр оршино. ", "The point $K$ is on the edge $AA_1$. ") if i == 1 else ("", "")
    wr = [w(x, f"Энэ нь ${k}$ ирмэг. Хоёр шулууныг агуулсан параллель талсуудад энэ ирмэг перпендикуляр биш.", f"That is the edge ${k}$, which is not perpendicular to the parallel faces that contain the two lines.", tag="not-common-perpendicular") for k, x in dims.items() if k != good]
    wr.append(w(rt(a * a + b * b + c * c), "Энэ нь параллелепипедийн диагональ.", "That is the diagonal of the box.", tag="not-common-perpendicular"))
    return P(f"Зурагт {CUBE} тэгш өнцөгт параллелепипед өгөв. $AB = {a}$, $BC = {b}$, $AA_1 = {c}$. {extra[0]}${L3(p)}$ ба ${L3(q)}$ солбисон шулууны хоорондох зайг олоорой.", f"The figure shows the rectangular box {CUBE}. $AB = {a}$, $BC = {b}$ and $AA_1 = {c}$. {extra[1]}Find the distance between the skew lines ${L3(p)}$ and ${L3(q)}$.",
             n(v), wr, (f"Хоёр шулуун {face[0]} параллель хавтгайд оршино. Солбисон шулуунуудын зай эдгээр хавтгайн хоорондох зайтай тэнцүү: ${good} = {v}$.", f"The two lines lie in the parallel planes {face[1]}. The distance between the skew lines equals the distance between these planes: ${good} = {v}$."),
             ("Хоёр шулуун параллель хоёр талсад оршиж байна уу?", "Do the two lines lie in two parallel faces?"), [f"Eq(abs(Matrix({[list(vec(pts[p[0]], pts[q[0]])), list(vec(pts[p[0]], pts[p[1]])), list(vec(pts[q[0]], pts[q[1]]))]}).det())/Matrix({[list(vec(pts[p[0]], pts[p[1]]).cross(vec(pts[q[0]], pts[q[1]])))]}).norm(), {v})"],
             fig=solid({k: x for k, x in pts.items() if i == 1 or k != "K"}, BF, acc(p, q), show="ABCDabcd" + ("K" if i == 1 else ""), height=210))


@H.kind("figure", 3, [(7, 4, 6), (9, 8, 8), (11, 12, 4)])
def _(p, a, b):
    v = rt(p * p - Q(a, 2) ** 2 - Q(b, 2) ** 2)
    assert v.is_integer
    ex = dict(A=(-Q(a, 2), 0, 0), B=(Q(a, 2), 0, 0), C=(0, -Q(b, 2), v), D=(0, Q(b, 2), v))
    for x in "AB":
        for y in "CD":
            same(dist(ex[x], ex[y]), p)
    same(d_skew(ex["A"], ex["B"], ex["C"], ex["D"]), v)
    ck = rt(p * p - Q(a, 2) ** 2)
    # drawn with AB as the front edge of the base ABC and D on top
    k = 6.0 / p
    hh = float(rt(p * p - Q(a, 2) ** 2)) * k
    A_, B_ = (-a * k / 2, 0, 0), (a * k / 2, 0, 0)
    c_ = (0, hh, 0)
    # D at distance hh from K in the plane x = 0 and b*k from C
    cosk = 1 - (b * k) ** 2 / (2 * hh * hh)
    import math
    sk = math.sqrt(1 - cosk * cosk)
    pts = dict(A=A_, B=B_, C=c_, D=(0, hh * cosk, hh * sk), K=(0, 0, 0))
    pts["L"] = tuple((pts["C"][j] + pts["D"][j]) / 2 for j in range(3))
    turn = math.radians(-38)
    pts = {q: (x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn), z) for q, (x, y, z) in pts.items()}
    return P(f"$ABCD$ гурвалжин пирамидын $AB = {a}$, $CD = {b}$, бусад дөрвөн ирмэг тус бүр ${p}$. $K$ ба $L$ нь $AB$, $CD$ ирмэгийн дундаж цэг. $KL$ хэрчмийн уртыг олоорой.", f"In the triangular pyramid $ABCD$, $AB = {a}$, $CD = {b}$, and each of the other four edges is ${p}$. $K$ and $L$ are the midpoints of the edges $AB$ and $CD$. Find the length of $KL$.",
             n(v), [w(ck, "Энэ нь $CK$ хэрчмийн урт. $CKL$ гурвалжныг бодох үлджээ.", "That is the length of $CK$. The triangle $CKL$ is still to be solved."), w(p, "Энэ нь пирамидын ирмэг.", "That is an edge of the pyramid."), w(p - Q(a, 2), "Уртуудыг нь биш, квадратуудыг нь хасна.", "Subtract the squares, not the lengths."), w(rt(p * p - Q(b, 2) ** 2), "Энэ нь $AL$ хэрчмийн урт.", "That is the length of $AL$.")],
             (f"$CA = CB$ тул $CK \\perp AB$, $CK^2 = {p}^2 - {rat(Q(a,2))}^2 = {ck**2}$. $DK = CK$ тул $CKD$ адил хажуут, $KL \\perp CD$. $KL^2 = {ck**2} - {rat(Q(b,2))}^2 = {v**2}$, $KL = {v}$.", f"$CA = CB$, so $CK \\perp AB$ and $CK^2 = {p}^2 - {rat(Q(a,2))}^2 = {ck**2}$. $DK = CK$, so the triangle $CKD$ is isosceles and $KL \\perp CD$. $KL^2 = {ck**2} - {rat(Q(b,2))}^2 = {v**2}$ and $KL = {v}$."),
             ("$CK$ ба $DK$ хэрчмийг татаарай. $CKD$ ямар гурвалжин вэ?", "Draw the segments $CK$ and $DK$. What kind of triangle is $CKD$?"), [f"Eq({p}**2 - Rational({a},2)**2 - Rational({b},2)**2, {v}**2)"],
             fig=solid(pts, ["ABC", "ABD", "BCD", "ACD"], acc("KL"), show="ABCDKL", height=220))


@H.kind("multi-step", 3, [(15, 20), (30, 40), (9, 12)])
def _(a, h):
    s = rt(a * a + h * h)
    v = Q(a * h, s)
    pts = dict(A=(0, 0, 0), B=(a, 0, 0), C=(a, a, 0), D=(0, a, 0), S=(0, 0, h))
    same(d_plane(pts["A"], pts["S"], pts["B"], pts["C"]), v)
    pts = {q: tuple(Q(t * 9, a) for t in x) for q, x in pts.items()}
    return P(f"$SABCD$ пирамидын суурь нь ${a}$ талтай квадрат. $SA$ ирмэг суурьт перпендикуляр, $SA = {h}$. $A$ оройгоос $SBC$ хавтгай хүртэлх зайг олоорой.", f"The base of the pyramid $SABCD$ is a square with side ${a}$. The edge $SA$ is perpendicular to the base, and $SA = {h}$. Find the distance from the vertex $A$ to the plane $SBC$.",
             n(v), [w(a, "$AB$ нь $BC$-д перпендикуляр боловч $SB$-д перпендикуляр биш.", "$AB$ is perpendicular to $BC$ but not to $SB$."), w(s / 2, "Энэ нь $A$ цэгээс $SB$-ийн дундаж цэг хүртэлх зай. Тэр хэрчим $SB$-д перпендикуляр биш.", "That is the distance from $A$ to the midpoint of $SB$. That segment is not perpendicular to $SB$."), w(s, "Энэ нь $SB$ ирмэгийн урт.", "That is the length of the edge $SB$.")],
             (f"$SB = \\sqrt{{{a}^2 + {h}^2}} = {s}$. $SAB$ гурвалжинд $AH \\perp SB$ татъя. $BC \\perp AB$, $BC \\perp SA$ тул $BC \\perp (SAB)$, иймээс $BC \\perp AH$. $AH$ нь $SB$ ба $BC$-д перпендикуляр тул $SBC$ хавтгайд перпендикуляр. $AH = \\frac{{{a} \\cdot {h}}}{{{s}}} = {rat(v)}$.", f"$SB = \\sqrt{{{a}^2 + {h}^2}} = {s}$. Draw $AH \\perp SB$ in the triangle $SAB$. $BC \\perp AB$ and $BC \\perp SA$, so $BC \\perp (SAB)$ and $BC \\perp AH$. $AH$ is perpendicular to both $SB$ and $BC$, so it is perpendicular to the plane $SBC$. $AH = \\frac{{{a} \\cdot {h}}}{{{s}}} = {rat(v)}$."),
             ("$BC$ шулуун $SAB$ хавтгайд перпендикуляр. Перпендикулярын суурь аль ирмэг дээр буух вэ?", "The line $BC$ is perpendicular to the plane $SAB$. On what edge does the foot of the perpendicular land?"), [f"Eq({a}*{h}/sqrt({a}**2+{h}**2), {S(v)})"],
             fig=solid(pts, ["ABCD", "ABS", "BCS", "CDS", "DAS"], show="ABCDS", extra=[ang("A", "S", "B", right=True)], labels={("A", "B"): a, ("A", "S"): h}, height=210))


@H.kind("modelling", 3, [(200, 30, 30), (100, 45, 30), (80, 30, 60)])
def _(L, b, g):
    import math
    v = L * sn(g) * sn(b)
    # exact: contour along x, the slope rises towards y
    up = (L * cs(g), L * sn(g) * cs(b), L * sn(g) * sn(b))
    same(dist((0, 0, 0), up), L)
    same(sin_plane((0, 0, 0), up, (0, 0, 0), (1, 0, 0), (0, 1, 0)), v / L)
    T, G_ = math.radians(b), math.radians(g)
    at = lambda x, s: (x, s * math.cos(T), s * math.sin(T))
    q = 6.0
    ln = 5.6
    pts = dict(e0=(0, 0, 0), e1=(7.6, 0, 0), u0=at(0, q), u1=at(7.6, q), d0=(0, q * math.cos(T), 0), d1=(7.6, q * math.cos(T), 0), A=(1.4, 0, 0), B=at(1.4 + ln * math.cos(G_), ln * math.sin(G_)))
    objs = [polygon("e0", "e1", "u1", "u0"), seg("e0", "d0", dashed=True), seg("d0", "d1", dashed=True), seg("d1", "e1"), seg("u1", "d1"), seg("u0", "d0", dashed=True), seg("A", "B", color="accent"), ang("A", "e1", "B", f"{g}°"), ang("e1", "u1", "d1", f"{b}°")]
    un = lambda t: (f"{n(t)} м", f"{n(t)} m")
    return P(f"Уулын тэгш налуу энгэр хэвтээ хавтгайтай ${b}^\\circ$ өнцөг үүсгэнэ. Шулуун жим энгэрийн доод хэвтээ ирмэгтэй ${g}^\\circ$ өнцөг үүсгэн өгсөнө. Энэ жимээр ${L}$ м явахад хэдэн метр өндөрт гарах вэ? {ROOT[0]}", f"The flat slope of a mountain makes an angle of ${b}^\\circ$ with the horizontal plane. A straight path climbs the slope at an angle of ${g}^\\circ$ to its horizontal bottom edge. How many metres higher are you after walking ${L}$ m along the path? {ROOT[1]}",
             un(v), [w(un(L * sn(b)), "Жим энгэрийн хамгийн эгц чиглэлээр явахгүй байна.", "The path does not go in the steepest direction of the slope."), w(un(L * sn(g)), "Энэ нь энгэрийн дагуу доод ирмэгээс холдсон зай. Өндөр нь үүнээс бага.", "That is the distance from the bottom edge measured along the slope. The height is less."), w(un(L * cs(g) * sn(b)), f"${g}^\\circ$ өнцгийн синусын оронд косинусыг авчээ.", f"The cosine of ${g}^\\circ$ was used in place of its sine."), w(un(L), "Энэ нь жимийн урт.", "That is the length of the path.")],
             (f"Жимийн төгсгөлөөс доод ирмэг хүртэл энгэрийн дагуух зай ${L}\\sin {g}^\\circ = {tx(L*sn(g))}$ м. Энэ перпендикуляр хэвтээ хавтгайтай ${b}^\\circ$ өнцөг үүсгэх тул өндөр ${tx(L*sn(g))} \\cdot \\sin {b}^\\circ = {tx(v)}$ м.", f"Along the slope, the end of the path is ${L}\\sin {g}^\\circ = {tx(L*sn(g))}$ m from the bottom edge. This perpendicular makes ${b}^\\circ$ with the horizontal plane, so the height is ${tx(L*sn(g))} \\cdot \\sin {b}^\\circ = {tx(v)}$ m."),
             ("Эхлээд жимийн төгсгөлөөс энгэрийн доод ирмэг хүртэлх зайг олоорой.", "First find the distance from the end of the path to the bottom edge of the slope."), [f"Eq({L}*sin(pi*{g}/180)*sin(pi*{b}/180), {v})"], fig=space(pts, objs, "", height=200))


@H.kind("reverse", 3, [(6, 30), (4, 45), (10, 30)])
def _(a, t):
    am = a * rt(3) / 2
    ab = am / sn(t)
    v = rt(sp.simplify(ab ** 2 - a * a))
    ex = dict(A=(0, 0, 0), B=(a, 0, 0), C=(Q(a, 2), am, 0), b=(a, 0, v))
    same(sin_plane(ex["A"], ex["b"], ex["B"], ex["C"], ex["b"]), sn(t))
    k = 4 / a
    pts, faces = prism3(3, 4, min(float(v) * k, 5.4))
    pts = {q: x for q, x in pts.items() if q in "ABCabc"}
    return P(f"$ABCA_1B_1C_1$ шулуун призмийн суурь нь ${a}$ талтай зөв гурвалжин. $AB_1$ шулуун $BCC_1B_1$ хавтгайтай ${t}^\\circ$ өнцөг үүсгэнэ. $AA_1$ ирмэгийн уртыг хураангуй язгуур хэлбэрээр бичээрэй.", f"The base of the right prism $ABCA_1B_1C_1$ is an equilateral triangle with side ${a}$. The line $AB_1$ makes an angle of ${t}^\\circ$ with the plane $BCC_1B_1$. Give the length of the edge $AA_1$ in simplest radical form.",
             n(v), [w(a / tn(t), f"${t}^\\circ$ өнцгийг $AB_1$ ба $BB_1$-ийн хооронд авчээ. $BB_1$ нь $AB_1$-ийн проекц биш.", f"The angle of ${t}^\\circ$ was placed between $AB_1$ and $BB_1$, but $BB_1$ is not the projection of $AB_1$.", tag="not-projection"), w(am / tn(t), "Энэ нь $AB_1$-ийн хавтгай дээрх проекцын урт.", "That is the length of the projection of $AB_1$ on the plane.", tag="not-projection"), w(am, "Энэ нь $A$ цэгээс $BCC_1B_1$ хавтгай хүртэлх зай.", "That is the distance from $A$ to the plane $BCC_1B_1$.", tag="not-projection"), w(ab, "Энэ нь $AB_1$ хэрчмийн урт.", "That is the length of $AB_1$.", tag="not-projection")],
             (f"$M$ нь $BC$-ийн дундаж цэг байг. $AM \\perp BC$, $AM \\perp BB_1$ тул $AM \\perp (BCC_1B_1)$, $\\angle AB_1M = {t}^\\circ$. $AM = {tx(am)}$, $AB_1 = AM \\div \\sin {t}^\\circ = {tx(ab)}$. $BB_1^2 = {tx(ab**2)} - {a}^2 = {tx(v**2)}$, $AA_1 = BB_1 = {tx(v)}$.", f"Let $M$ be the midpoint of $BC$. $AM \\perp BC$ and $AM \\perp BB_1$, so $AM \\perp (BCC_1B_1)$ and $\\angle AB_1M = {t}^\\circ$. $AM = {tx(am)}$ and $AB_1 = AM \\div \\sin {t}^\\circ = {tx(ab)}$. $BB_1^2 = {tx(ab**2)} - {a}^2 = {tx(v**2)}$ and $AA_1 = BB_1 = {tx(v)}$."),
             ("$A$ цэгээс $BCC_1B_1$ хавтгайд татсан перпендикуляр $BC$ ирмэгийн аль цэгт буух вэ?", "At what point of the edge $BC$ does the perpendicular from $A$ to the plane $BCC_1B_1$ land?"), [f"Eq((sqrt(3)*{a}/2)/sqrt({a}**2 + ({v})**2), sin(pi*{t}/180))"],
             fig=solid(pts, faces, acc("Ab"), show="ABCabc", labels={("A", "B"): a}, height=210))


@H.kind("multi-step", 3, [(60, 6, 8, 12), (120, 3, 5, 24), (90, 8, 9, 12)])
def _(t, a, b, c):
    import math
    s2 = a * a + b * b - 2 * a * b * cs(t)
    v = rt(s2 + c * c)
    assert v.is_integer
    same(dist((0, a, 0), (c, b * cs(t), b * sn(t))), v)
    T = math.radians(t)
    # beta level towards the viewer, alpha raised from it by t; the edge along x
    lie = lambda x, s: (x, -s, 0)
    ris = lambda x, s: (x, -s * math.cos(T), s * math.sin(T))
    pts = dict(e0=(0, 0, 0), e1=(8, 0, 0), l0=lie(0, 5.6), l1=lie(8, 5.6), r0=ris(0, 3.8), r1=ris(8, 3.8), A=(1.7, 0, 0), B=(6.2, 0, 0), C=lie(1.7, 4.4), D=ris(6.2, 2.3))
    objs = [polygon("e0", "l0", "l1", "e1"), polygon("e0", "r0", "r1", "e1"), seg("A", "C"), seg("B", "D"), seg("C", "D", color="accent"), ang("A", "C", "B", right=True), ang("B", "D", "A", right=True)]
    return P(f"Хоёр талст өнцөг ${t}^\\circ$. Ирмэг дээр $AB = {c}$ байх $A$, $B$ цэг авав. Нэг талсад $AC = {a}$, нөгөө талсад $BD = {b}$ хэрчмийг ирмэгт перпендикуляр татав. $CD$ хэрчмийн уртыг олоорой. Зураг масштабгүй.", f"A dihedral angle is ${t}^\\circ$. The points $A$ and $B$ are on its edge, with $AB = {c}$. The segments $AC = {a}$ in one face and $BD = {b}$ in the other are drawn perpendicular to the edge. Find the length of $CD$. The figure is not to scale.",
             n(v), [w(rt(s2), "$AB$-г тооцоогүй байна. $C$ ба $D$ ирмэгийн дагуу ч зайтай.", "$AB$ was left out. $C$ and $D$ are also apart along the edge."), w(a + b + c, "Энэ нь $CABD$ тахир шугамын урт. $CD$ үүнээс богино.", "That is the length of the broken path $CABD$. $CD$ is shorter."), w(rt(a * a + b * b + c * c), f"$AC$ ба $BD$-ийн чиглэл ${t}^\\circ$ өнцөг үүсгэнэ. Тэгш өнцөг гэж үзжээ.", f"The directions of $AC$ and $BD$ make an angle of ${t}^\\circ$. It was taken as a right angle."), w(rt(c * c + a * a + b * b + 2 * a * b * cs(t)), "Косинусын теоремд сүүлийн гишүүний тэмдгийг сольжээ.", "The sign of the last term in the law of cosines was changed."), w(rt(c * c + a * a), "Энэ нь $BC$ хэрчмийн урт.", "That is the length of $BC$.")],
             (f"$A$ цэгээс $BD$-тэй параллель, тэнцүү $AE$ татъя. $\\angle CAE = {t}^\\circ$, $CE^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b} \\cdot \\cos {t}^\\circ = {s2}$. $ED \\parallel AB$, $AB \\perp (CAE)$ тул $\\angle CED = 90^\\circ$. $CD^2 = {s2} + {c}^2 = {v**2}$, $CD = {v}$.", f"Draw $AE$ parallel and equal to $BD$. $\\angle CAE = {t}^\\circ$ and $CE^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b} \\cdot \\cos {t}^\\circ = {s2}$. $ED \\parallel AB$ and $AB \\perp (CAE)$, so $\\angle CED = 90^\\circ$. $CD^2 = {s2} + {c}^2 = {v**2}$ and $CD = {v}$."),
             ("$BD$ хэрчмийг ирмэгийн дагуу параллель зөөж, $B$ цэгийг $A$ дээр авчраарай.", "Slide the segment $BD$ along the edge until $B$ comes to $A$."), [f"Eq({c}**2 + {a}**2 + {b}**2 - 2*{a}*{b}*cos(pi*{t}/180), {v}**2)"], fig=space(pts, objs, "ABCD", height=210))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Энд нэмэлт байгуулалт эсвэл шинэ өнцгөөс харах хэрэгтэй.", "These need an extra construction or a new way of looking."),
         ("Огторгуйн шинэ бодлогыг мэддэг теоремуудад шилжүүлэх.", "Turn an unfamiliar problem in space into theorems you know."),
         ("Проекц, тэгш хэм, параллель хавтгайн аль нь бодлогыг хялбарчлахыг эхлээд хайгаарай.", "Look first for a projection, a symmetry or a pair of parallel planes that makes the problem simpler."))


@X.kind("multi-step", 4, [(2, 6, 9), (3, 7, 11), (5, 2, 10)])
def _(a, b, c):
    v = rt(a * a + c * c - b * b)
    assert v.is_integer
    # such a rectangle and point exist: look for one with whole sides
    ok = False
    for x in range(1, 16):
        for y in range(1, 16):
            px, py = Q(x * x + a * a - b * b, 2 * x), Q(y * y + a * a - int(v) ** 2, 2 * y)
            ok |= a * a - px ** 2 - py ** 2 > 0
    assert ok
    pts = dict(A=(0, 0, 0), B=(6, 0, 0), C=(6, 4.5, 0), D=(0, 4.5, 0), P=(2.0, 1.6, 4.2))
    return P(f"$ABCD$ тэгш өнцөгт, $P$ цэг түүний хавтгайн гадна оршино. $PA = {a}$, $PB = {b}$, $PC = {c}$ бол $PD$ хэрчмийн уртыг олоорой. Зураг масштабгүй.", f"$ABCD$ is a rectangle, and the point $P$ is outside its plane. $PA = {a}$, $PB = {b}$ and $PC = {c}$. Find the length of $PD$. The figure is not to scale.",
             n(v), [w(a + c - b, "Уртуудын биш, квадратуудын нийлбэр тэнцүү байна.", "It is the sums of the squares that are equal, not the sums of the lengths."), w(rt(b * b + c * c - a * a) if b * b + c * c != a * a else 1, "Зэргэлдээ оройнуудыг хослуулжээ. $A$ ба $C$ нь эсрэг орой.", "Neighbouring vertices were paired. $A$ and $C$ are the opposite ones."), w(rt(a * a + c * c), "$PB$-г тооцоогүй байна.", "$PB$ was left out.")],
             (f"$F$ нь $P$-ийн проекц байг. $F$-ээс тэгш өнцөгтийн талууд хүртэлх зайгаар бичвэл $FA^2 + FC^2 = FB^2 + FD^2$. Хоёр талд нь $2PF^2$ нэмбэл $PA^2 + PC^2 = PB^2 + PD^2$. $PD^2 = {a}^2 + {c}^2 - {b}^2 = {v**2}$, $PD = {v}$.", f"Let $F$ be the projection of $P$. In terms of the distances from $F$ to the lines of the sides, $FA^2 + FC^2 = FB^2 + FD^2$. Adding $2PF^2$ to both sides gives $PA^2 + PC^2 = PB^2 + PD^2$. $PD^2 = {a}^2 + {c}^2 - {b}^2 = {v**2}$ and $PD = {v}$."),
             ("Эхлээд хавтгай дахь $F$ цэгийн хувьд $FA^2 + FC^2$ ба $FB^2 + FD^2$-ийг жишээрэй.", "First compare $FA^2 + FC^2$ and $FB^2 + FD^2$ for a point $F$ in the plane."), [f"Eq({a}**2 + {c}**2, {b}**2 + {v}**2)"], fig=solid(pts, ["ABCD", "ABP", "BCP", "CDP", "DAP"], show="ABCDP"))


@X.kind("figure", 5, [("Ac",), ("AC",), ("AB",)])
def _(t):
    pts = box()
    segs = [s for s in combinations(pts, 2) if set(s) != set(t)]
    v = sum(vec(pts[t[0]], pts[t[1]]).dot(vec(pts[p], pts[q])) == 0 for p, q in segs)
    assert v == {"Ac": 6, "AC": 8, "AB": 12}[t]
    why = {"Ac": ("Ирмэг ба кубын бусад диагональ $AC_1$-д перпендикуляр биш. Талсын диагоналиас $BD$, $A_1B$, $A_1D$ гурав ба $B_1D_1$, $B_1C$, $CD_1$ гурав перпендикуляр: $3 + 3 = 6$.", "No edge and no other diagonal through the centre is perpendicular to $AC_1$. Of the face diagonals $BD$, $A_1B$, $A_1D$ and $B_1D_1$, $B_1C$, $CD_1$ are: $3 + 3 = 6$."),
           "AC": ("Босоо $4$ ирмэг, $BD$ ба $B_1D_1$ диагональ $AC$-д перпендикуляр. $AC \\perp (BDD_1B_1)$ тул энэ хавтгайн $BD_1$, $B_1D$ диагональ ч перпендикуляр: $4 + 2 + 2 = 8$.", "The $4$ vertical edges and the diagonals $BD$ and $B_1D_1$ are perpendicular to $AC$. $AC \\perp (BDD_1B_1)$, so the diagonals $BD_1$ and $B_1D$ of this plane are too: $4 + 2 + 2 = 8$."),
           "AB": ("$AB$ нь $ADD_1A_1$ ба $BCC_1B_1$ хавтгайд перпендикуляр. Талс бүрт $4$ ирмэг, $2$ диагональ бий: $2 \\cdot (4 + 2) = 12$. Бусад хэрчим $AB$-д перпендикуляр биш.", "$AB$ is perpendicular to the planes $ADD_1A_1$ and $BCC_1B_1$. Each of these faces has $4$ edges and $2$ diagonals: $2 \\cdot (4 + 2) = 12$. No other segment is perpendicular to $AB$.")}[t]
    wr = {"Ac": [w(3, "$BDA_1$ гурвалжны талуудыг тоолжээ. Түүнтэй параллель нэг гурвалжин бас бий.", "The sides of the triangle $BDA_1$ were counted. There is another triangle parallel to it."), w(0, "Ирмэгүүд перпендикуляр биш. Талсын диагоналиудыг шалгаарай.", "No edge is perpendicular to it. Check the face diagonals."), w(12, "Талсын $12$ диагоналийн зөвхөн зарим нь перпендикуляр.", "Only some of the $12$ face diagonals are perpendicular.")],
          "AC": [w(6, "$BD_1$ ба $B_1D$ диагоналийг орхижээ.", "The diagonals $BD_1$ and $B_1D$ are missing."), w(4, "Зөвхөн босоо ирмэгүүдийг тоолжээ.", "Only the vertical edges were counted."), w(2, "$BD$, $B_1D_1$-ээс гадна босоо хэрчмүүд бас бий.", "Besides $BD$ and $B_1D_1$ there are vertical segments too.")],
          "AB": [w(8, "Зөвхөн ирмэгүүдийг тоолжээ. $AB$-д перпендикуляр хавтгайд орших диагоналиуд ч тоологдоно.", "Only the edges were counted. The diagonals that lie in planes perpendicular to $AB$ count too."), w(4, "Зөвхөн $AB$-тэй огтлолцох ирмэгүүдийг тоолжээ. Солбисон хэрчим ч перпендикуляр байж болно.", "Only the edges that meet $AB$ were counted. Skew segments can be perpendicular too."), w(6, "Нэг талсын хэрчмүүдийг тоолжээ. $AB$-д перпендикуляр талс хоёр байна.", "The segments of one face were counted. Two faces are perpendicular to $AB$.")]}[t]
    L = f"${L3(t)}$"
    return P(f"Зурагт {CUBE} куб өгөв. Кубын хоёр оройг холбосон бүх $28$ хэрчмийн хэд нь {L} хэрчимд перпендикуляр вэ? Солбисон хэрчмүүдийг ч тооцно.", f"The figure shows the cube {CUBE}. How many of all the $28$ segments that join two vertices of the cube are perpendicular to the segment {L}? Count skew segments too.",
             n(v), [(x[0], "miscount", x[2]) for x in wr], why, (f"{L} хэрчимд перпендикуляр хавтгайнуудыг олоорой. Тэдгээрт орших хэрчим бүр перпендикуляр.", f"Find planes perpendicular to {L}. Every segment that lies in them is perpendicular to it."), [f"Eq({'3 + 3' if t == 'Ac' else '4 + 2 + 2' if t == 'AC' else '2*(4 + 2)'}, {v})", "Eq(binomial(8, 2), 28)"], fig=solid(pts, BF, acc(t)))


@X.kind("multi-step", 5, [(3,), (6,), (9,)])
def _(e):
    pts = box(e, e, e)
    v = d_skew(pts["a"], pts["B"], pts["b"], pts["C"])
    same(v, e * rt(3) / 3)
    return P(f"Зурагт ${e}$ ирмэгтэй {CUBE} куб өгөв. $A_1B$ ба $B_1C$ солбисон шулууны хоорондох зайг хураангуй язгуур хэлбэрээр бичээрэй.", f"The figure shows the cube {CUBE} with edge ${e}$. Give the distance between the skew lines $A_1B$ and $B_1C$ in simplest radical form.",
             n(v), [w(e * rt(2) / 2, "Энэ нь хоёр талсын төвийн хоорондох зай. Тэр хэрчим хоёр шулуунд перпендикуляр биш.", "That is the distance between the centres of the two faces. That segment is not perpendicular to the lines.", tag="not-common-perpendicular"), w(e, "$BB_1$ ирмэг хоёр шулууныг холбодог ч тэдэнд перпендикуляр биш.", "The edge $BB_1$ joins the two lines, but it is not perpendicular to them.", tag="not-common-perpendicular"), w(e * rt(3), "Энэ нь бүтэн $AC_1$ диагональ. Параллель хоёр хавтгай түүнийг хэд хуваах вэ?", "That is the whole diagonal $AC_1$. Into how many parts do the two parallel planes cut it?", tag="not-common-perpendicular")],
             (f"$A_1BD$ ба $CB_1D_1$ хавтгай параллель бөгөөд хоёр шулууныг агуулна. $AC_1$ диагональ хоёуланд нь перпендикуляр, тэднээр гурван тэнцүү хэсэгт хуваагдана. $AC_1 = {tx(e*rt(3))}$, зай $\\frac{{AC_1}}{{3}} = {tx(v)}$.", f"The planes $A_1BD$ and $CB_1D_1$ are parallel, and each contains one of the lines. The diagonal $AC_1$ is perpendicular to both, and they cut it into three equal parts. $AC_1 = {tx(e*rt(3))}$, so the distance is $\\frac{{AC_1}}{{3}} = {tx(v)}$."),
             ("Нэг шулууныг агуулсан, нөгөөтэй нь параллель хавтгайг кубын гурван оройгоор татаарай.", "Through three vertices of the cube, draw a plane that contains one line and is parallel to the other."), [f"Eq(sqrt(3)*{e}/3, {v})", f"Eq(abs(Matrix([[0,0,{e}],[{e},0,-{e}],[0,{e},-{e}]]).det())/Matrix([[{e}**2, {e}**2, {e}**2]]).norm(), {v})"], fig=solid(pts, BF, acc("aB", "bC")))


@X.kind("multi-step", 4, [(2, 7, 12), (3, 5, 15), (2, 3, 12)])
def _(a, b, d):
    v = rt((a + b) ** 2 + d * d)
    assert v.is_integer
    x = Q(d * a, a + b)
    same(rt(a * a + x * x) + rt(b * b + (d - x) ** 2), v)
    k = 7 / d
    pts = dict(P=(1.2, 2.2, a * k), Q=(8.2, 2.2, b * k), a=(1.2, 2.2, 0), b=(8.2, 2.2, 0), M=(3.3, 1.3, 0))
    f = space(pts, [seg("P", "a", dashed=True), seg("Q", "b", dashed=True), seg("a", "b", dashed=True), seg("P", "M", color="accent"), seg("M", "Q", color="accent"), ang("a", "P", "b", right=True), ang("b", "Q", "a", right=True)], "PQM", sheet=(0, 10, 0, 5.05), height=210)
    return P(f"$P$ ба $Q$ цэг $\\alpha$ хавтгайн нэг талд, хавтгайгаас ${a}$ ба ${b}$ зайд оршино. Тэдгээрийн проекцын хоорондох зай ${d}$. $M$ цэг $\\alpha$ хавтгай дээр чөлөөтэй шилжинэ. $PM + MQ$ нийлбэрийн хамгийн бага утгыг олоорой.", f"The points $P$ and $Q$ are on the same side of the plane $\\alpha$, at distances ${a}$ and ${b}$ from it. Their projections are ${d}$ apart. The point $M$ moves freely in the plane $\\alpha$. Find the least value of the sum $PM + MQ$.",
             n(v), [w(rt((b - a) ** 2 + d * d), "Энэ нь $PQ$ шулуун зай. $M$ цэг $\\alpha$ хавтгай дээр байх ёстой.", "That is the straight distance $PQ$. But $M$ has to be in the plane $\\alpha$."), w(a + b + d, "Хоёр перпендикуляр ба проекцын зайгаар явжээ. Үүнээс богино зам бий.", "That goes along the two perpendiculars and the projection. There is a shorter way."), w(d, "Энэ нь проекцуудын хоорондох зай.", "That is the distance between the projections.")],
             (f"$P$-г $\\alpha$ хавтгайн хувьд тэгш хэмээр хувиргаж $P_1$ цэг авбал $PM = P_1M$. $P_1M + MQ$ нь $M$ цэг $P_1Q$ шулуун дээр байхад хамгийн бага. $P_1Q = \\sqrt{{({a} + {b})^2 + {d}^2}} = {v}$.", f"Reflect $P$ in the plane $\\alpha$ to the point $P_1$, so that $PM = P_1M$. The sum $P_1M + MQ$ is least when $M$ lies on the line $P_1Q$. $P_1Q = \\sqrt{{({a} + {b})^2 + {d}^2}} = {v}$."),
             ("$P$ цэгийг $\\alpha$ хавтгайн нөгөө талд тэгш хэмтэй гаргаж тавиад үзээрэй.", "Put the mirror image of $P$ on the other side of the plane $\\alpha$."), [f"Eq(({a}+{b})**2 + {d}**2, {v}**2)"], fig=f)


@X.kind("multi-step", 5, [(60, 90), (60, 60), (45, 60)])
def _(p, b):
    import math
    v = sp.simplify(cs(p) / cs(Q(b, 2)))
    B_, C_ = (1, 0, 0), (cs(b), sn(b), 0)
    h2 = sp.simplify(1 - v ** 2)
    assert h2 > 0
    A_ = (v * cs(Q(b, 2)), v * sn(Q(b, 2)), rt(h2))
    same(vec((0, 0, 0), A_).dot(sp.Matrix(B_)), cs(p))
    same(vec((0, 0, 0), A_).dot(sp.Matrix(C_)), cs(p))
    k = 6
    rot = math.radians(-b / 2 + 18)
    tr = lambda u: (k * (float(u[0]) * math.cos(rot) - float(u[1]) * math.sin(rot)), k * (float(u[0]) * math.sin(rot) + float(u[1]) * math.cos(rot)), k * float(u[2]))
    pts = dict(O=(0, 0, 0), A=tr(A_), B=tr(B_), C=tr(C_))
    objs = [seg("O", "A"), seg("O", "B"), seg("O", "C"), ang("O", "B", "C", f"{b}°", **({"right": False} if b == 90 else {}))]
    return P(f"Огторгуйд $O$ цэгээс $OA$, $OB$, $OC$ гурван цацраг гарчээ. $\\angle AOB = \\angle AOC = {p}^\\circ$, $\\angle BOC = {b}^\\circ$. $OA$ цацраг ба $BOC$ хавтгайн хоорондох өнцгийн косинусыг олоорой. Хуваарьт язгуур үлдээхгүй бичээрэй.", f"Three rays $OA$, $OB$ and $OC$ start at the point $O$ in space. $\\angle AOB = \\angle AOC = {p}^\\circ$ and $\\angle BOC = {b}^\\circ$. Find the cosine of the angle between the ray $OA$ and the plane $BOC$. Leave no root in the denominator.",
             n(v), [w(cs(p), f"Энэ нь $\\cos {p}^\\circ$. $OB$ нь $OA$-ийн проекц биш.", f"That is $\\cos {p}^\\circ$, but $OB$ is not the projection of $OA$.", tag="not-projection"), w(cs(p) * cs(Q(b, 2)), "Хоёр косинусыг үржүүлжээ. Хуваах ёстой.", "The two cosines were multiplied. They have to be divided.", tag="not-projection"), w(cs(Q(b, 2)), f"Энэ нь $\\angle BOC$-ийн хагасын косинус.", f"That is the cosine of half of $\\angle BOC$.", tag="not-projection"), w(1, "Косинус нь $1$ бол $OA$ цацраг $BOC$ хавтгайд оршино гэсэн үг.", "A cosine of $1$ would mean that $OA$ lies in the plane $BOC$.", tag="not-projection")],
             (f"$OA = 1$ гэж авъя. $A$-ийн проекц $F$, $F$-ээс $OB$-д татсан перпендикулярын суурь $H$ байг. $AH \\perp OB$ тул $OH = \\cos {p}^\\circ$. Өнцгүүд тэнцүү тул $OF$ нь $\\angle BOC$-ийн биссектрис, $OF = OH \\div \\cos {rat(Q(b,2))}^\\circ$. Косинус нь $OF = {tx(cs(p))} \\div {tx(cs(Q(b,2)))} = {tx(v)}$.", f"Let $OA = 1$. Let $F$ be the projection of $A$ and $H$ the foot of the perpendicular from $F$ to $OB$. $AH \\perp OB$, so $OH = \\cos {p}^\\circ$. The angles are equal, so $OF$ bisects $\\angle BOC$ and $OF = OH \\div \\cos {rat(Q(b,2))}^\\circ$. The cosine is $OF = {tx(cs(p))} \\div {tx(cs(Q(b,2)))} = {tx(v)}$."),
             ("$OA$-ийн проекц $\\angle BOC$-ийг хэрхэн хуваах вэ? Гурван перпендикулярын теоремыг хэрэглээрэй.", "How does the projection of $OA$ divide $\\angle BOC$? Use the theorem of three perpendiculars."), [f"Eq(cos(pi*{p}/180)/cos(pi*{b}/360), {v})"], fig=space(pts, objs, "OABC", height=190))


PARTS = [A, B, C, D, E_, F_, G, H, X]
