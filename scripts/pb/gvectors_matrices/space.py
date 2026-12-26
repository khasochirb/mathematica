# -*- coding: utf-8 -*-
"""Vectors and matrices · Vectors in space.

Skill: give a point or an arrow in space three components, carry over length,
arithmetic and the dot product, read the normal vector of a plane from its
equation, and use it to decide how planes, lines and points lie.
What goes wrong: a coordinate read off a slanted picture; the third component
left out of a length or a dot product; plane habits kept in space (two vectors
perpendicular to a third taken for parallel); the constant d read as part of
the normal; parallel planes tested with a dot product of 0.
Can do it: go between a box, its coordinates and vectors, turn "on the plane",
"parallel", "perpendicular", "nearest" into equations with the normal vector,
and measure a solid without drawing it to scale.
"""
import itertools
import math

import sympy as sp

from bank_kit import WHY, P, Part, Q, br, flat, geo_fig, note, plane, polygon, poly3_fig, rat, seg, table
from vector_kit import ex, garrow, ov, space, vc

UNIT, PREFIX = "vectors-in-space", "vec-sp"
TITLE = ("Огторгуй дахь вектор", "Vectors in Space")
BLURB = ("Огторгуйн координат, векторын үйлдэл, урт ба скаляр үржвэр, параллелепипед ба пирамидыг вектороор хэмжих, хавтгайн тэгшитгэл ба нормал вектор.",
         "Coordinates in space, arithmetic, length and dot product, measuring boxes and pyramids with vectors, plane equations and normal vectors.")
MASTERY = {
    "skill": ("Огторгуйн цэг, векторыг гурван координатаар бичиж, урт, өнцгийг олж, хавтгайн байрлалыг нормал вектороор нь тогтооно.",
              "Write points and vectors of space with three components, find lengths and angles, and settle how planes lie with their normal vectors."),
    "mistakes": [
        ("Урт эсвэл скаляр үржвэрт гурав дахь координатыг орхих.", "Leaving the third component out of a length or a dot product."),
        ("Налуу зургаас уртыг нүдээр баримжаалах.", "Judging lengths by eye from a slanted picture."),
        ("Гурав дахь векторт перпендикуляр хоёр векторыг заавал параллель гэж үзэх.", "Taking two vectors perpendicular to a third one for parallel."),
        ("Хавтгайн тэгшитгэлийн $d$ тоог нормал векторт оруулах.", "Putting the constant $d$ of a plane's equation into its normal vector."),
        ("Хавтгайнууд параллель эсэхийг тэг скаляр үржвэрээр шалгах.", "Testing planes for being parallel with a dot product of zero."),
    ],
    "canDo": ("Биетийг координатын системд байрлуулж, параллель, перпендикуляр, хамгийн ойр гэсэн нөхцөлийг нормал вектор ашиглан тэгшитгэл болгож бодно.",
              "Place a solid in a coordinate system and turn conditions such as parallel, perpendicular or nearest into equations with a normal vector."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "sign": ("Нэг тэмдэг буруу байна. Координат бүрийг тусад нь шалгаарай.", "One sign is wrong. Check each component separately."),
    "opposite": ("Бүх тэмдэг эсрэгээрээ байна. Төгсгөлөөс эхлэлийг хасна.", "Every sign is reversed. Take the start away from the end."),
    "signs": ("Коэффициентүүдийн тэмдэг буруу байна. Нэг бүрчлэн шалгаарай.", "The signs of the coefficients are wrong. Check them one by one."),
    "swapped": ("Тоонууд буруу байранд бичигджээ. $x$, $y$, $z$ дарааллыг шалгаарай.", "The numbers are in the wrong places. Check the order $x$, $y$, $z$."),
    "no-root": ("Энэ бол уртын квадрат. Язгуур гаргах үлджээ.", "That is the square of the length. The root still has to be taken."),
    "count": ("Тоолохдоо зарим тохиолдлыг алгасжээ, эсвэл илүү тоолжээ. Тохиолдол бүрийг жагсаагаарай.", "Some cases were missed or counted too often. List them all."),
    "missing": ("Өөр нэг хариу бас бий.", "There is one more answer."),
    "check-sub": ("Хариугаа бодлогын нөхцөлд орлуулж шалгаарай. Нөхцөл биелэхгүй байна.", "Put the answer back into the problem. The condition does not hold."),
    "d-in-normal": ("Нормал векторт зөвхөн $x$, $y$, $z$-ийн коэффициент орно. Тогтмол тоо орохгүй.", "Only the coefficients of $x$, $y$ and $z$ go into the normal vector, never the constant."),
    "path": ("Энэ замаар явбал өөр цэгт хүрнэ. Зураг дээр алхам алхмаар дагаарай.", "That path ends at a different point. Follow it step by step in the figure."),
    "other-face": ("Энэ бол өөр талсын хавтгай. Энэ талсын бүх цэгт аль координат нь өөрчлөгдөхгүй вэ?", "That is the plane of another face. Which coordinate stays the same at every point of this face?"),
    "supplement": ("Косинусын тэмдгийг дахин хараарай: өнцөг нь хурц уу, мохоо юу?", "Look at the sign of the cosine again: is the angle acute or obtuse?"),
    "example": ("Нэг хоёр тодорхой вектор аваад шалгаарай.", "Try one or two particular vectors."),
})
U, V_, N_ = "\\vec{u}", "\\vec{v}", "\\vec{n}"
VA, VB, VC = "\\vec{a}", "\\vec{b}", "\\vec{c}"
SUB = {"a": "A₁", "b": "B₁", "c": "C₁", "d": "D₁"}


# --- helpers ----------------------------------------------------------------
def nm(s):
    """A corner of the box as maths: 'c' is C_1."""
    return s.upper() + "_1" if s.islower() else s


def ar(s):
    return ov(nm(s[0]) + nm(s[1]))


def pn(n, p):
    """A named point: A(1,\\ 2,\\ 3)."""
    return nm(n) + vc(*p)


def add(*vs):
    return tuple(sum(t) for t in zip(*vs))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(k, v):
    return tuple(k * x for x in v)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def nr(v):
    return sp.sqrt(sp.nsimplify(dot(v, v)))


def m(v):
    return f"${ex(v)}$"


def lc(cs, names):
    """A linear combination written the usual way: lc((2, -1, 0), 'xyz') is 2x - y."""
    out = ""
    for c, x in zip(cs, names):
        c = Q(c)
        if c == 0:
            continue
        k = "" if abs(c) == 1 else rat(abs(c))
        out += (("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")) + k + x
    return out


def pl(n, d):
    """The equation of a plane, terms with coefficient 0 left out."""
    return f"{lc(n, 'xyz')} = {ex(d)}"


def dots(u, v):
    """The products of a dot product written out."""
    return " + ".join(f"{br(a)} \\cdot {br(b)}" if i == 0 and a >= 0 else f"{br(a)} \\cdot {br(b)}" for i, (a, b) in enumerate(zip(u, v)))


def sq(v):
    return " + ".join(f"{br(a)}^2" for a in v)


def dc(u, v, r):
    """A sympy check that u . v is r."""
    return "Eq(" + "+".join(f"({sp.sstr(sp.nsimplify(a))})*({sp.sstr(sp.nsimplify(b))})" for a, b in zip(u, v)) + f", {sp.sstr(sp.nsimplify(r))})"


def rows(a, b, r, op="+"):
    """Checks a op b == r, component by component."""
    return [f"Eq(({x}){op}({y}), {z})" for x, y, z in zip(*(map(lambda t: sp.sstr(sp.nsimplify(t)), v) for v in (a, b, r)))]


def corners(a, b, c, o=(0, 0, 0)):
    base = {"A": (0, 0, 0), "B": (a, 0, 0), "C": (a, b, 0), "D": (0, b, 0)}
    p = {**base, **{k.lower(): (x, y, c) for k, (x, y, z) in base.items()}}
    return {k: add(o, v) for k, v in p.items()}


FACES = ("ABCD", "abcd", "ABba", "BCcb", "CDdc", "DAad")


def heads(p3, a, b, size, label=None, **kw):
    """An arrow for poly3_fig: the head's points are added to p3 as points of the page."""
    pg = {k: flat(v) for k, v in p3.items()}
    (x, y), (p, q) = pg[a], pg[b]
    t = math.atan2(q - y, p - x)
    out = [seg(a, b, label, **kw)]
    for i, s in enumerate((1, -1)):
        k = f"h{a}{b}{i}_"
        p3[k] = (p - size * math.cos(t + s * .45), 0, q - size * math.sin(t + s * .45))
        out.append(seg(k, b, **{t_: w for t_, w in kw.items() if t_ == "color"}))
    return out


def bx(a, b, c, letters="ABCDabcd", more=None, extra=(), arrows=(), labels=None, p3=None, height=190):
    """The box ABCDA1B1C1D1 (AB to the right, AD away from us, AA1 up); arrows = [(from, to, label or None)]."""
    p3 = dict(p3 or corners(a, b, c))
    p3.update(more or {})
    size = .055 * max(abs(t) for p in p3.values() for t in p)
    ob = []
    for s, t, l in arrows:
        ob += heads(p3, s, t, size, l, color="accent")
    return poly3_fig(p3, FACES, labels=labels, letters={k: SUB.get(k, k) for k in letters}, extra=[*ob, *extra], height=height)


def triad(p3, at, size):
    """Three small arrows that show the directions of the axes, for poly3_fig and cubes()."""
    out = []
    p3["t0"] = at
    for i, n in enumerate("xyz"):
        e = [0, 0, 0]
        e[i] = size * (1.35 if n == "y" else 1)
        p3[f"t{n}"] = add(at, tuple(e))
        out += heads(p3, "t0", f"t{n}", size * .2, color="var(--fg-3)")
        e[i] *= 1.25
        p3[f"t{n}n"] = add(at, tuple(e))
        out.append(note(f"t{n}n", n))
    return out


OB = {"A": (1, 0, 0), "B": (1, 1, 0), "C": (0, 1, 0), "D": (0, 0, 1), "E": (1, 0, 1), "F": (1, 1, 1), "G": (0, 1, 1)}


def obox(a, b, c, fill=None, more=None, extra=None, letters=None, height=220):
    """The box with one corner at the origin and edges on the axes: A, C, D on the axes, B below F."""
    pts = {k: (a * x, b * y, c * z) for k, (x, y, z) in OB.items()}
    pts.update(more or {})

    def objs(p):
        o = [polygon(*fill, fill=True, color="accent")] if fill else []
        o += [seg(*e) for e in ("AB", "AE", "BF", "DE", "EF", "FG", "GD")] + [seg(*e, dashed=True) for e in ("BC", "CG")]
        return o + (extra(p) if extra else [])
    return space(pts, (a + 1.4, b + 1.6, c + 1.2), objects=objs, ticks=False, letters=letters or [*"ABCDEFG", "O"], height=height)


def opts_(a, b, c):
    return {"O": (0, 0, 0), **{k: (a * x, b * y, c * z) for k, (x, y, z) in OB.items()}}


def cubes(h, marks=None, height=210):
    """A solid of unit cubes: h[y][x] = how many cubes stand on the square x (to the right), y (0 in front).
    Only faces in sight are drawn, back to front. marks: {letter: corner}."""
    ny, nx = len(h), len(h[0])
    at = lambda x, y: h[y][x] if 0 <= x < nx and 0 <= y < ny else 0
    p3, obs = {}, []

    def face(*cs):
        ids = []
        for c in cs:
            k = "p%d_%d_%d" % c
            p3[k] = c
            ids.append(k)
        obs.append(polygon(*ids, fill="paper", color="var(--fg-1)"))
    for y in reversed(range(ny)):
        for x in range(nx):
            for z in range(at(x, y)):
                if at(x, y - 1) <= z:
                    face((x, y, z), (x + 1, y, z), (x + 1, y, z + 1), (x, y, z + 1))
                if at(x + 1, y) <= z:
                    face((x + 1, y, z), (x + 1, y + 1, z), (x + 1, y + 1, z + 1), (x + 1, y, z + 1))
                if at(x, y) == z + 1:
                    face((x, y, z + 1), (x + 1, y, z + 1), (x + 1, y + 1, z + 1), (x, y + 1, z + 1))
    for k, c in (marks or {}).items():
        assert "p%d_%d_%d" % c in p3, (k, "is not a visible corner")
        p3[k] = c
    obs += triad(p3, (-1.9, 0, 0), 1.05)
    return geo_fig({k: flat(v) for k, v in p3.items()}, obs, show=list(marks or {}), height=height)


def views(A, B, n):
    """Two squared views of the points A and B: from above (x, y) and from the front (x, z)."""
    out = []
    for lang in (0, 1):
        pts, obs, names = {}, [], {}
        for g, (dx, up, j) in enumerate(((0, "y", 1), (n + 2.6, "z", 2))):
            for i in range(n + 1):
                pts[f"v{g}{i}a"], pts[f"v{g}{i}b"] = (dx + i, 0), (dx + i, n)
                pts[f"w{g}{i}a"], pts[f"w{g}{i}b"] = (dx, i), (dx + n, i)
                c = "var(--fg-1)" if i == 0 else "var(--border)"
                obs += [seg(f"v{g}{i}a", f"v{g}{i}b", color=c), seg(f"w{g}{i}a", f"w{g}{i}b", color=c)]
                pts[f"nx{g}{i}"], pts[f"ny{g}{i}"] = (dx + i, -.55), (dx - .5, i)
                obs.append(note(f"nx{g}{i}", str(i)))
                if i:
                    obs.append(note(f"ny{g}{i}", str(i)))
            pts[f"lx{g}"], pts[f"ly{g}"] = (dx + n + .6, 0), (dx, n + .6)
            obs += [note(f"lx{g}", "x"), note(f"ly{g}", up)]
            pts[f"ti{g}"] = (dx + n / 2 + .4, n + 1.4)
            obs.append(note(f"ti{g}", (("Дээрээс", "From above"), ("Урдаас", "From the front"))[g][lang]))
            for k, p in (("A", A), ("B", B)):
                pts[f"{k}{g}"] = (dx + p[0], p[j])
                names[f"{k}{g}"] = k
        f = geo_fig(pts, obs, show=list(names), height=230)
        for p in f["geo"]["points"]:
            if p["id"] in names:
                p["label"] = names[p["id"]]
        out.append(f)
    return tuple(out)


ASN = {"always": ("үргэлж", "always"), "sometimes": ("заримдаа", "sometimes"), "never": ("хэзээ ч үгүй", "never")}


def asn(stm, sten, a, wh, hint, fb, check):
    """How often is it true? The three words are named in the statement."""
    return P(f"«{stm}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн үгсийн нэгээр хариулаарай.",
             f"“{sten}” How often is this statement true? Answer with one of the words always, sometimes, never.", ASN[a],
             [(ASN[k], "example", fb) for k in ASN if k != a] + [(("тодорхойлох боломжгүй", "impossible to decide"), "example", fb)], wh, hint, check)


# === A: three coordinates =================================================
A = Part("A", 1, ("Огторгуйд гурван координат", "Three coordinates in space"),
         ("$x$ баруун тийш, $y$ биднээс цааш, $z$ дээш заана.", "$x$ points to the right, $y$ away from us and $z$ up."),
         ("Огторгуйн цэгийн координатыг уншиж, координатын хавтгай ба тэнхлэгтэй холбоно.", "Read the coordinates of points in space and relate them to the coordinate planes and axes."),
         ("$P(x,\\ y,\\ z)$ цэг $Oxy$ хавтгайгаас $|z|$ зайд, $z$ тэнхлэгээс $\\sqrt{x^2 + y^2}$ зайд оршино. Бусад хавтгай, тэнхлэгт мөн ижил. $\\overrightarrow{AB}$-ийн координат нь $B$ цэгийн координатаас $A$ цэгийнхийг хассантай тэнцүү.",
          "The point $P(x,\\ y,\\ z)$ is at distance $|z|$ from the plane $Oxy$ and $\\sqrt{x^2 + y^2}$ from the $z$-axis, and likewise for the other planes and axes. The components of $\\overrightarrow{AB}$ are the coordinates of $B$ minus those of $A$."))


@A.kind("figure", 1, [((1, 2, 1), (5, 4, 4), "d"), ((2, -1, 0), (5, 3, 6), "B"), ((-3, 1, 2), (1, 6, 5), "b")])
def _(p, q, x):
    p3 = corners(*sub(q, p))
    big = max(sub(q, p))
    c = corners(*sub(q, p), o=p)
    r = c[x]
    assert c["c"] == q
    tr = triad(p3, (-.62 * big, 0, 0), .32 * big)
    oth = [c[k] for k in ("a", "D", "b", "d", "B", "C") if k != x]
    f = ("Энэ бол өөр оройн координат. Аль чиглэлд шилжсэнийг зургаас дахин хараарай.", "Those are the coordinates of another vertex. Look again at the directions in the figure.")
    # moves from A: which coordinates come from C1
    ch = [n for n, i, j in zip("xyz", r, p) if i != j]
    kp = [n for n, i, j in zip("xyz", r, p) if i == j]
    j = lambda L: ", ".join(f"${t}$" for t in L)
    return P(f"Зурагт $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед ба координатын тэнхлэгүүдийн чиглэлийг өгөв. Ирмэгүүд нь тэнхлэгүүдтэй параллель. ${pn('A', p)}$, ${pn('c', q)}$ бол ${nm(x)}$ оройн координатыг олоорой.",
             f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$ and the directions of the coordinate axes. Its edges are parallel to the axes. ${pn('A', p)}$ and ${pn('c', q)}$. Find the coordinates of the vertex ${nm(x)}$.", f"${vc(*r)}$",
             [(f"${vc(*o)}$", "other-vertex", f) for o in oth],
             (f"$A$-аас ${nm(x)}$ хүрэхэд зөвхөн {j(ch)} өөрчлөгдөнө. Үүнийг $C_1$-ээс, бусдыг ({j(kp)}) $A$-аас авна. ${nm(x)}{vc(*r)}$.", f"Going from $A$ to ${nm(x)}$, you move only along {j(ch)}. Take this from $C_1$ and the rest ({j(kp)}) from $A$. ${nm(x)}{vc(*r)}$."),
             ("Ирмэгийн дагуу алхахад зөвхөн нэг координат өөрчлөгдөнө.", "Walking along an edge changes only one coordinate."),
             [f"Eq(({r[i]}-({p[i]}))*({r[i]}-({q[i]})), 0)" for i in range(3)],
             fig=poly3_fig(p3, FACES, letters={k: SUB.get(k, k) for k in "ABCDabcd"}, extra=tr, height=190))


@A.kind("figure", 1, [((1, 4, 2), (4, 1, 5)), ((5, 2, 1), (2, 5, 3)), ((1, 1, 5), (3, 4, 1))])
def _(a, b):
    v = sub(b, a)
    return P(f"Огторгуйн $A$, $B$ цэгийг зурагт хоёр талаас харуулав: зүүн талд нь дээрээс ($x$, $y$), баруун талд нь урдаас ($x$, $z$). ${ov('AB')}$ векторыг координатаар бичээрэй.",
             f"The figure shows the points $A$ and $B$ of space in two views: from above on the left ($x$, $y$) and from the front on the right ($x$, $z$). Write the vector ${ov('AB')}$ with its components.", f"${vc(*v)}$",
             [(f"${vc(*mul(-1, v))}$", "opposite"), (f"${vc(v[0], v[2], v[1])}$", "views-swapped", ("$y$-ийг дээрээс харсан, $z$-ийг урдаас харсан зургаас уншина. Энд сольжээ.", "$y$ is read from the view from above and $z$ from the front view. Here they are swapped.")),
              (f"${vc(*b)}$", "end-only", ("Энэ бол зөвхөн $B$ цэгийн координат.", "Those are the coordinates of $B$ only.")), (f"${vc(*add(a, b))}$", "added", ("Координатуудыг хасахын оронд нэмжээ.", "The coordinates were added instead of subtracted."))],
             (f"${pn('A', a)}$, ${pn('B', b)}$. ${ov('AB')} = {vc(*v)}$.", f"${pn('A', a)}$, ${pn('B', b)}$. ${ov('AB')} = {vc(*v)}$."),
             ("Нэг цэгийн $x$ хоёр зурагт ижил байна. Үүгээр уншилтаа шалгаарай.", "A point has the same $x$ in both views. Use this to check your reading."), rows(b, a, v, "-"), fig=views(a, b, 6))


@A.kind("figure", 1, [([[1, 1, 3], [2, 2, 3]], (0, 0, 1), (3, 2, 3)), ([[2, 1, 1], [3, 2, 1]], (3, 0, 1), (0, 2, 3)), ([[1, 1], [2, 1], [3, 1]], (2, 0, 0), (0, 3, 3))])
def _(h, k, l):
    v = sub(l, k)
    f = ("Кубуудыг дахин тоолоорой: баруун тийш, цааш, дээш хэдэн ирмэг явсан бэ?", "Count the cubes again: how many edges to the right, away from us and up?")
    return P(f"Зурагт $1$ ирмэгтэй кубуудаас эвлүүлсэн биет ба тэнхлэгүүдийн чиглэлийг өгөв. ${ov('KL')}$ векторыг координатаар бичээрэй.", f"The figure shows a solid built from cubes with edge $1$, and the directions of the axes. Write the vector ${ov('KL')}$ with its components.", f"${vc(*v)}$",
             [(f"${vc(*mul(-1, v))}$", "opposite"), (f"${vc(v[0], 0, v[2])}$", "depth-lost", ("Биднээс цааш чиглэлийн шилжилтийг тооцоогүй байна.", "The move away from us was left out.")), (f"${vc(v[0], v[2], v[1])}$", "swapped"), (f"${vc(v[0], v[1] - 1, v[2])}$", "miscount", f), (f"${vc(v[0], v[1], v[2] + 1)}$", "miscount", f)],
             (f"$x$ тэнхлэгийн дагуу ${v[0]}$, $y$ тэнхлэгийн дагуу ${v[1]}$, $z$ тэнхлэгийн дагуу ${v[2]}$ нэгж шилжинэ. ${ov('KL')} = {vc(*v)}$.", f"The move is ${v[0]}$ along the $x$-axis, ${v[1]}$ along the $y$-axis and ${v[2]}$ along the $z$-axis. ${ov('KL')} = {vc(*v)}$."),
             ("$K$-ээс $L$ хүртэл кубын ирмэгүүдийн дагуу алхаарай.", "Walk from $K$ to $L$ along edges of the cubes."), rows(l, k, v, "-"), fig=cubes(h, {"K": k, "L": l}))


@A.kind("reverse", 2, [("y", 6, 8), ("x", 5, -12), ("z", -8, 15)])
def _(ax, p, q):
    i = "xyz".index(ax)
    c = [p, q]
    c.insert(i, "t")
    r = int(math.hypot(p, q))
    assert r * r == p * p + q * q
    return P(f"$t$ тоо өөрчлөгдөхөд $P{vc(*c)}$ цэг хөдөлнө. $P$ цэгээс ${ax}$ тэнхлэг хүртэлх зайг олоорой.", f"The point $P{vc(*c)}$ moves as the number $t$ changes. Find the distance from $P$ to the ${ax}$-axis.", f"${r}$",
             [(f"$\\sqrt{{t^2 + {r*r}}}$", "to-origin", ("Энэ бол координатын эх хүртэлх зай. Тэнхлэг дээрх хамгийн ойр цэгийг аваарай.", "That is the distance to the origin. Take the nearest point of the axis.")), (f"${abs(p)+abs(q)}$", "added-lengths", ("Перпендикуляр хоёр шилжилтийг шууд нэмэхгүй, Пифагорын теорем хэрэглэнэ.", "Two perpendicular moves are not simply added. Use the Pythagorean theorem.")), (f"${r*r}$", "no-root"), ("$|t|$", "to-plane", ("Энэ бол хавтгай хүртэлх зай.", "That is a distance to a plane."))],
             (f"Тэнхлэгийн хамгийн ойр цэг нь $P$-тэй ижил ${ax}$ координаттай. Зай нь $\\sqrt{{{sq((p, q))}}} = {r}$, $t$-ээс хамаарахгүй.", f"The nearest point of the axis has the same ${ax}$-coordinate as $P$. The distance is $\\sqrt{{{sq((p, q))}}} = {r}$, whatever $t$ is."),
             ("Тэнхлэгийн аль цэг $P$-д хамгийн ойр вэ?", "Which point of the axis is nearest to $P$?"), [f"Eq(sqrt(({p})**2+({q})**2), {r})"])


@A.kind("figure", 1, [(3, 4, 5, 8), (0, 2, 7, 4), (0, 6, 0, 2)])
def _(x, y, z, n):
    assert len({(s * x, t * y, u * z) for s in (1, -1) for t in (1, -1) for u in (1, -1)}) == n
    body = [["$Oyz$", f"${x}$"], ["$Oxz$", f"${y}$"], ["$Oxy$", f"${z}$"]]
    k = sum(1 for v in (x, y, z) if v)
    return P("Огторгуйн цэгээс координатын гурван хавтгай хүртэлх зайг хүснэгтэд өгөв." + table(["Хавтгай", "Зай"], body) + "Ийм хэдэн цэг байх вэ?",
             "The table gives the distances from a point of space to the three coordinate planes." + table(["Plane", "Distance"], body) + "How many such points are there?", f"${n}$",
             [(f"${j}$", "count", ("Зай нь координатын абсолют утга. Координат бүр хэдэн тэмдэгтэй байж болох вэ?", "A distance is the absolute value of a coordinate. How many signs can each coordinate have?")) for j in (1, 8, 6, 3, 4, 2) if j != n],
             (f"$|x| = {x}$, $|y| = {y}$, $|z| = {z}$. Тэгээс ялгаатай координат бүр хоёр тэмдэгтэй байж болох тул $2^{k} = {n}$ цэг.", f"$|x| = {x}$, $|y| = {y}$, $|z| = {z}$. Each coordinate that is not zero can have two signs, so there are $2^{k} = {n}$ points."),
             ("$Oyz$ хавтгай хүртэлх зай нь $x$ координатын абсолют утга.", "The distance to $Oyz$ is the absolute value of the $x$-coordinate."), [f"Eq(2**{k}, {n})", f"Eq(sign({x})+sign({y})+sign({z}), {k})"])


@A.kind("compare", 2, [((3, -2, 5), "y"), ((-4, 1, 6), "z"), ((7, 2, -3), "x")])
def _(p, ax):
    i = "xyz".index(ax)
    q = tuple(c if j == i else -c for j, c in enumerate(p))
    f = ("Энэ тэнхлэгийн хувьд тэгш хэмтэй цэгийн координатыг бичиж үзээд $Q$-тэй жишээрэй.", "Write the point symmetric to $P$ about this axis and compare it with $Q$.")
    return P(f"${pn('P', p)}$ ба ${pn('Q', q)}$ цэгүүд координатын нэг тэнхлэгийн хувьд тэгш хэмтэй. Тэр тэнхлэгийн үсгийг бичээрэй.", f"The points ${pn('P', p)}$ and ${pn('Q', q)}$ are symmetric to each other about one of the coordinate axes. Write the letter of that axis.", f"${ax}$",
             [(f"${t}$", "wrong-axis", f) for t in "xyz" if t != ax] + [("$O$", "origin", ("Координатын эхийн хувьд тэгш хэмтэй бол гурван координат бүгд тэмдгээ солих ёстой.", "For symmetry about the origin all three coordinates would change sign."))],
             (f"$PQ$ хэрчмийн дундаж цэг ${vc(*[(a + b) // 2 for a, b in zip(p, q)])}$ нь ${ax}$ тэнхлэг дээр, ${ov('PQ')} = {vc(*sub(q, p))}$ нь энэ тэнхлэгт перпендикуляр.", f"The midpoint ${vc(*[(a + b) // 2 for a, b in zip(p, q)])}$ of $PQ$ is on the ${ax}$-axis, and ${ov('PQ')} = {vc(*sub(q, p))}$ is perpendicular to it."),
             ("$PQ$ хэрчмийн дундаж цэг хаана байна вэ?", "Where is the midpoint of $PQ$?"), [f"Eq(({p[j]})+({q[j]}), {2*p[i] if j == i else 0})" for j in range(3)])


# === B: arrows in solids ==================================================
B = Part("B", 1, ("Биет доторх векторууд", "Arrows in solids"),
         ("Аливаа замыг өгсөн векторуудаар алхам алхмаар угсарна.", "Build every path step by step out of known arrows."),
         ("Параллелепипед ба пирамид дахь векторыг гурван векторын тусламжтай илэрхийлнэ.", "Express the vectors of a box or a pyramid with the help of three vectors."),
         ("Параллелепипедийн параллель ирмэгүүд нь тэнцүү векторууд тул дурын векторыг ${a}$, ${b}$, ${c}$ гурван вектороор илэрхийлж болно. Координаттай бол $x$, $y$, $z$ координатыг тус тусад нь нэмж, хасна.".replace("{a}", VA).replace("{b}", VB).replace("{c}", VC),
          "Parallel edges of a box are equal vectors, so every vector is a combination of the three edge vectors ${a}$, ${b}$, ${c}$. With components, add and subtract the $x$-, $y$- and $z$-components separately.".replace("{a}", VA).replace("{b}", VB).replace("{c}", VC)))
ABC3 = (VA, VB, VC)
ABCM, ABCE = f"${VA} = {ov('AB')}$, ${VB} = {ov('AD')}$, ${VC} = {ov('AA_1')}$", f"${VA} = {ov('AB')}$, ${VB} = {ov('AD')}$ and ${VC} = {ov('AA_1')}$"
UNITARR = [("A", "B", "a"), ("A", "D", "b"), ("A", "a", "c")]
UC = corners(1, 1, 1)


@B.kind("figure", 1, [("D", "b", None), ("A", "K", ("b", "c")), ("K", "C", ("A", "a"))])
def _(s, e, mid):
    c = dict(UC)
    big = corners(5, 4, 4)
    more = {}
    mn = en = ""
    if mid:
        c["K"] = tuple(Q(x + y, 2) for x, y in zip(c[mid[0]], c[mid[1]]))
        more["K"] = tuple((x + y) / 2 for x, y in zip(big[mid[0]], big[mid[1]]))
        mn, en = (f" $K$ нь ${nm(mid[0])}{nm(mid[1])}$ ирмэгийн дундаж цэг.", f" $K$ is the midpoint of the edge ${nm(mid[0])}{nm(mid[1])}$.")
    r = sub(c[e], c[s])
    t = lambda v: f"${lc(v, ABC3)}$"
    w = [mul(-1, r), (r[0], -r[1], r[2]), (r[0], r[1], -r[2])] + ([tuple(sp.sign(x) for x in r)] if mid else []) + [(r[1], r[0], r[2])]
    steps = t(r)[1:-1]
    return P(f"Зурагт $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед ба {ABCM} векторуудыг өгөв.{mn} ${ar(s+e)}$ векторыг ${VA}$, ${VB}$, ${VC}$-ээр илэрхийлээрэй.",
             f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$ and the vectors {ABCE}.{en} Write ${ar(s+e)}$ in terms of ${VA}$, ${VB}$ and ${VC}$.", t(r),
             [(t(x), "path") if i else (t(x), "opposite-way", (f"Энэ бол эсрэг чиглэлтэй ${ar(e+s)}$ вектор.", f"That is ${ar(e+s)}$, the vector in the opposite direction.")) for i, x in enumerate(w)],
             (f"${nm(s)}$ цэгээс ${nm(e)}$ цэг хүртэл ирмэгүүдийн дагуу явна: ${ar(s+e)} = {steps}$.", f"Walk from ${nm(s)}$ to ${nm(e)}$ along edges: ${ar(s+e)} = {steps}$."),
             ("Сумны эсрэг явбал векторыг хасна.", "Going against an arrow subtracts the vector."), rows(c[e], c[s], r, "-"), fig=bx(5, 4, 4, more=more, letters=[*"ABCDabcd", *more], arrows=UNITARR))


@B.kind("figure", 2, [((1, 0, 1), 2), ((1, 1, -1), 1), ((0, -1, 0), 4)])
def _(v, n):
    c = corners(5, 3, 4)
    w = add(mul(v[0], (5, 0, 0)), mul(v[1], (0, 3, 0)), mul(v[2], (0, 0, 4)))
    good = [(p, q) for p, q in itertools.permutations(c, 2) if sub(c[q], c[p]) == w]
    assert len(good) == n
    li = ", ".join(f"${ar(p+q)}$" for p, q in good)
    return P(f"Зурагт $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед ба {ABCM} векторуудыг өгөв. Эхлэл ба төгсгөл нь параллелепипедийн орой болдог векторуудаас хэд нь ${lc(v, ABC3)}$ вектортой тэнцүү вэ?",
             f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$ and the vectors {ABCE}. Of all the vectors that start and end at vertices of the box, how many are equal to ${lc(v, ABC3)}$?", f"${n}$",
             [(f"${j}$", "count") for j in (2, 4, 1, 8) if j != n], (f"Тэнцүү векторууд: {li}. Тоо нь ${n}$.", f"Equal vectors: {li}. The number is ${n}$."),
             ("Энэ шилжилтийг орой бүрээс эхлүүлж үзээрэй. Төгсгөл нь орой дээр буух уу?", "Start this move at every vertex. Does it end at a vertex?"), [f"Eq({len(good)}, {2 ** sum(1 for x in v if x == 0)})"], fig=bx(5, 3, 4, arrows=UNITARR))


@B.kind("figure", 1, [("A", ("AB", "bc", "Dd"), "c"), ("C", ("ba", "Bb", "DA"), "a"), ("b", ("AD", "dD", "CD"), "D")])
def _(s, path, x):
    p = UC[s]
    at = [s]
    for t in path:
        p = add(p, sub(UC[t[1]], UC[t[0]]))
        at.append(next(k for k, v in UC.items() if v == p))
    assert at[-1] == x and len(set(at)) == 4
    su = " + ".join(ar(t) for t in path)
    walk = " \\to ".join(nm(k) for k in at)
    return P(f"Зурагт $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед өгөв. ${su} = {ov(nm(s) + 'X')}$ бол $X$ ямар орой вэ? Үсгээр нь нэрлээрэй.", f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$, and ${su} = {ov(nm(s) + 'X')}$. What vertex is $X$? Give its name.", f"${nm(x)}$",
             [(f"${nm(k)}$", "path") for k in [at[2], at[1], *[j for j in "DbCaBcA" if j not in at]]],
             (f"Вектор бүрийг өмнөх алхмын төгсгөл дээр шилжүүлбэл ${walk}$. $X$ нь ${nm(x)}$.", f"Move each vector to the end of the step before it: ${walk}$. $X$ is ${nm(x)}$."),
             ("Параллель ирмэгүүд тэнцүү вектор болдог. Зогсож буй оройгоосоо гарах тэнцүү векторыг хайгаарай.", "Parallel edges are equal vectors, so look for an equal arrow at the place where you stand."), [f"Eq({UC[s][i]}+sum([{','.join(str(UC[t[1]][i]-UC[t[0]][i]) for t in path)}]), {UC[x][i]})".replace("sum([", "Add(").replace("])", ")") for i in range(3)], fig=bx(5, 3, 4))


@B.kind("reverse", 2, [((1, 2, 0), (4, 1, 0), (1, 3, 1), (0, 1, 4)), ((-2, 1, 3), (5, 0, 1), (2, 4, -1), (1, 1, 5)), ((3, -1, 2), (3, 2, 0), (-1, 4, 2), (2, 1, 6))])
def _(a, u, v, w):
    assert sp.Matrix([u, v, w]).det() != 0
    b, d, a1, c1 = add(a, u), add(a, v), add(a, w), add(a, u, v, w)
    s = add(b, d, a1)
    r = sub(s, c1)
    assert r == mul(2, a)
    p3 = {}
    U_, V2, W2 = (5, 0, 0), (1.2, 4, 0), (1.1, .6, 3.6)
    for k, t in {"A": (0, 0, 0), "B": U_, "C": add(U_, V2), "D": V2}.items():
        p3[k], p3[k.lower()] = t, add(t, W2)
    return P(f"Зургийн $ABCDA_1B_1C_1D_1$ параллелепипедийн бүх талс параллелограмм. ${pn('B', b)}$, ${pn('D', d)}$, ${pn('a', a1)}$, ${pn('c', c1)}$ бол $A$ оройн координатыг олоорой. Зураг масштабгүй.",
             f"All faces of the parallelepiped $ABCDA_1B_1C_1D_1$ in the figure are parallelograms. ${pn('B', b)}$, ${pn('D', d)}$, ${pn('a', a1)}$ and ${pn('c', c1)}$. Find the coordinates of the vertex $A$. The figure is not to scale.", f"${vc(*a)}$",
             [(f"${vc(*r)}$", "not-halved", ("Энэ бол $A$ цэгийн координатыг $2$ дахин авсан утга. Хоёрт хуваах үлджээ.", "That is twice the coordinates of $A$. The division by two is missing.")), (f"${vc(*s)}$", "sum-only", ("Энэ бол гурван оройн координатын нийлбэр. $C_1$-ийг ашиглаагүй байна.", "That is the sum of the three vertices. $C_1$ has not been used.")), (f"${vc(*sub(add(b, d), a1))}$", "wrong-face", ("$A$ ба $A_1$ нь $B$, $D$-тэй нэг параллелограммын эсрэг оройнууд биш.", "$A$ and $A_1$ are not opposite vertices of a parallelogram with $B$ and $D$.")), (f"${vc(*mul(-1, a))}$", "sign")],
             (f"${ov('AB')} + {ov('AD')} + {ov('AA_1')} = {ov('AC_1')}$. Координатаар $B + D + A_1 - 3A = C_1 - A$ тул $2A = B + D + A_1 - C_1 = {vc(*r)}$. $A{vc(*a)}$.", f"${ov('AB')} + {ov('AD')} + {ov('AA_1')} = {ov('AC_1')}$. In coordinates $B + D + A_1 - 3A = C_1 - A$, so $2A = B + D + A_1 - C_1 = {vc(*r)}$ and $A{vc(*a)}$."),
             (f"${ov('AC_1')}$ векторыг $A$-аас гарсан гурван ирмэгийн вектороор бичээрэй.", f"Write ${ov('AC_1')}$ with the three edge vectors that start at $A$."), [f"Eq({b[i]}+({d[i]})+({a1[i]})-({c1[i]}), 2*({a[i]}))" for i in range(3)], fig=bx(0, 0, 0, p3=p3))


@B.kind("figure", 2, [((4, 1, 3), (2, 5, -1)), ((-3, 2, 6), (5, 4, 0)), ((1, -4, 5), (3, 0, -7))])
def _(p, q):
    r = tuple(Q(x + y, 2) for x, y in zip(p, q))
    d = tuple(Q(x - y, 2) for x, y in zip(p, q))
    # a second way: a tetrahedron with these edges
    A0, B0 = (0, 0, 0), (2, 6, 4)
    C0, D0 = add(A0, p), add(B0, q)
    assert tuple(Q(x + y, 2) - Q(s + t, 2) for x, y, s, t in zip(C0, D0, A0, B0)) == r
    p3 = {"A": (0, 0, 0), "B": (5, 0, 0), "C": (3.2, 5, 0), "D": (2, 1.6, 4.5)}
    p3["K"], p3["L"] = (2.5, 0, 0), (2.6, 3.3, 2.25)
    ob = heads(p3, "K", "L", .26, color="accent")
    fig = poly3_fig(p3, ("ABC", "ABD", "BCD", "ACD"), letters="ABCDKL", extra=ob)
    return P(f"Зурагт $ABCD$ гурвалжин пирамид өгөв. $K$ нь $AB$, $L$ нь $CD$ ирмэгийн дундаж цэг. ${ov('AC')} = {vc(*p)}$, ${ov('BD')} = {vc(*q)}$ бол ${ov('KL')}$ векторыг координатаар бичээрэй. Зураг масштабгүй.",
             f"The figure shows the triangular pyramid $ABCD$. $K$ is the midpoint of the edge $AB$ and $L$ of the edge $CD$. ${ov('AC')} = {vc(*p)}$ and ${ov('BD')} = {vc(*q)}$. Write ${ov('KL')}$ with its components. The figure is not to scale.", f"${vc(*r)}$",
             [(f"${vc(*mul(2, r))}$", "not-halved", ("Энэ бол $2{k}$. Хоёрт хуваах үлджээ.".replace("{k}", ov("KL")), "That is $2{k}$. The division by two is missing.".replace("{k}", ov("KL")))), (f"${vc(*d)}$", "subtracted", ("Хоёр векторыг нэмэх ёстой байхад хасжээ.", "The two vectors were subtracted instead of added.")), (f"${vc(*mul(-1, r))}$", "opposite")],
             (f"${ov('KL')} = {ov('KA')} + {ov('AC')} + {ov('CL')}$ ба ${ov('KL')} = {ov('KB')} + {ov('BD')} + {ov('DL')}$. Нэмэхэд дундаж цэгээс гарсан эсрэг векторууд хураагдана: $2{ov('KL')} = {ov('AC')} + {ov('BD')} = {vc(*mul(2, r))}$. ${ov('KL')} = {vc(*r)}$.",
              f"${ov('KL')} = {ov('KA')} + {ov('AC')} + {ov('CL')}$ and ${ov('KL')} = {ov('KB')} + {ov('BD')} + {ov('DL')}$. Added together, the opposite vectors at the midpoints cancel: $2{ov('KL')} = {ov('AC')} + {ov('BD')} = {vc(*mul(2, r))}$, so ${ov('KL')} = {vc(*r)}$."),
             ("$K$-ээс $L$ хүрэх хоёр өөр замыг бичээд нэмээрэй.", "Write two different paths from $K$ to $L$ and add them."), rows(p, q, mul(2, r)), fig=fig)


@B.kind("multi-step", 2, [((1, 1, 1), (0, 1, 1), (0, 0, 1), (2, 3, -1)), ((1, 0, 0), (1, 2, 0), (1, 1, 3), (-1, 2, 3)), ((2, 1, 1), (0, 1, 4), (0, 0, -1), (3, -2, 4))])
def _(a, b, c, k):
    v = add(mul(k[0], a), mul(k[1], b), mul(k[2], c))
    assert sp.Matrix([a, b, c]).T.LUsolve(sp.Matrix(v)) == sp.Matrix(k)
    eq = [f"{lc((a[i], b[i], c[i]), 'pqr')} = {v[i]}" for i in range(3)]
    order = (0, 1, 2) if b[0] == 0 else (2, 1, 0)
    sol = [f"{'pqr'[i]} = {k[i]}" for i in order]
    return P(f"${VA} = {vc(*a)}$, ${VB} = {vc(*b)}$, ${VC} = {vc(*c)}$. ${vc(*v)} = p{VA} + q{VB} + r{VC}$ байх $(p,\\ q,\\ r)$ гурвалыг олоорой.", f"${VA} = {vc(*a)}$, ${VB} = {vc(*b)}$ and ${VC} = {vc(*c)}$. Find the triple $(p,\\ q,\\ r)$ for which ${vc(*v)} = p{VA} + q{VB} + r{VC}$.", f"${vc(*k)}$",
             [(f"${vc(*reversed(k))}$", "swapped2", ("$p$, $q$, $r$-ийн дараалал эсрэгээрээ байна.", "The order of $p$, $q$, $r$ is reversed.")), (f"${vc(k[0], k[1], -k[2])}$", "check-sub"), (f"${vc(-k[0], k[1], k[2])}$", "check-sub"), (f"${vc(*v)}$", "vector", ("Энэ бол өгсөн векторын координат. Үржүүлэгчдийг олох хэрэгтэй.", "Those are the components of the given vector. The multipliers are wanted."))],
             (f"Координатаар: ${eq[order[0]]}$, ${eq[order[1]]}$, ${eq[order[2]]}$. Дарааллаар нь бодвол ${sol[0]}$, ${sol[1]}$, ${sol[2]}$.", f"By components: ${eq[order[0]]}$, ${eq[order[1]]}$, ${eq[order[2]]}$. In this order they give ${sol[0]}$, ${sol[1]}$, ${sol[2]}$."),
             ("Ганц үл мэдэгдэгчтэй координатаас эхлээрэй.", "Start with the component that has only one unknown."), [f"Eq({k[0]}*({a[i]})+({k[1]})*({b[i]})+({k[2]})*({c[i]}), {v[i]})" for i in range(3)])


# === C: length and distance ===============================================
C = Part("C", 2, ("Урт, зай ба диагональ", "Length, distance and the box diagonal"),
         ("Гурван координатыг бүгдийг нь квадрат зэрэг дэвшүүлээд нэмнэ.", "All three components are squared and added."),
         ("Огторгуй дахь уртыг олж, уртын нөхцөлөөс дүгнэлт гаргана.", "Find lengths in space and draw conclusions from them."),
         ("$|(x,\\ y,\\ z)| = \\sqrt{x^2 + y^2 + z^2}$. $a \\times b \\times c$ тэгш өнцөгт параллелепипедийн диагональ $\\sqrt{a^2 + b^2 + c^2}$, $a$ ирмэгтэй кубын талсын диагональ $a\\sqrt{2}$, кубын диагональ $a\\sqrt{3}$.",
          "$|(x,\\ y,\\ z)| = \\sqrt{x^2 + y^2 + z^2}$. An $a \\times b \\times c$ box has the space diagonal $\\sqrt{a^2 + b^2 + c^2}$. In a cube with edge $a$ the face diagonal is $a\\sqrt{2}$ and the space diagonal $a\\sqrt{3}$."))


@C.kind("figure", 1, [((6, 2, 3), ("агуулахын", "storeroom")), ((12, 4, 3), ("ангийн", "classroom")), ((12, 9, 8), ("спорт заалны", "sports hall"))])
def _(d, room):
    D = int(nr(d))
    s = sum(d)
    f2 = math.isqrt(d[0] ** 2 + d[1] ** 2)
    lab = {("A", "B"): f"{d[0]}", ("B", "C"): f"{d[1]}", ("C", "c"): f"{d[2]}"}
    lm, le = ({k: v + t for k, v in lab.items()} for t in (" м", " m"))
    fig = tuple(bx(*[float(x) for x in d], letters="Ac", labels=L) for L in (lm, le))
    return P(f"Тэгш өнцөгт параллелепипед хэлбэртэй {room[0]} хэмжээг зурагт өгөв. Сүлжээний кабелийг $A$ булангаас $C_1$ булан хүртэл гурван ирмэгийн дагуу татжээ. Агаараар шулуун татсан бол хэдэн метр кабель хэмнэх байсан бэ?",
             f"The figure gives the measures of a {room[1]} in the shape of a rectangular box. A network cable runs from the corner $A$ to the corner $C_1$ along three edges. How many metres of cable would be saved if it ran straight through the air?", (f"${s - D}$ м", f"${s - D}$ m"),
             [((f"${D}$ м", f"${D}$ m"), "not-difference", ("Энэ бол шулуун кабелийн урт. Хэмнэлтийг олоорой.", "That is the length of the straight cable. The saving is wanted.")), ((f"${s}$ м", f"${s}$ m"), "sum-only", ("Энэ бол ирмэгүүдийн дагуух кабелийн урт.", "That is the cable along the edges.")), ((f"$\\sqrt{{{d[0]**2+d[1]**2}}}$ м" if f2 * f2 != d[0] ** 2 + d[1] ** 2 else f"${f2}$ м", f"$\\sqrt{{{d[0]**2+d[1]**2}}}$ m" if f2 * f2 != d[0] ** 2 + d[1] ** 2 else f"${f2}$ m"), "face-diagonal", ("Энэ бол шалны диагональ. Өндрийг тооцоогүй байна.", "That is the diagonal of the floor. The height was left out."))],
             (f"Ирмэгүүдийн дагуу ${d[0]} + {d[1]} + {d[2]} = {s}$ м, шулуунаар $\\sqrt{{{sq(d)}}} = {D}$ м. Хэмнэлт ${s} - {D} = {s-D}$ м.", f"Along the edges it is ${d[0]} + {d[1]} + {d[2]} = {s}$ m and straight it is $\\sqrt{{{sq(d)}}} = {D}$ m. The saving is ${s} - {D} = {s-D}$ m."),
             ("Шулуун кабель параллелепипедийн диагональ болно.", "The straight cable is the space diagonal of the box."), [f"Eq({s}-sqrt({d[0]}**2+{d[1]}**2+{d[2]}**2), {s-D})"], fig=fig)


@C.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return [
        lambda: asn("Огторгуйн векторын урт түүний координат бүрийн абсолют утгаас багагүй.", "The length of a vector in space is at least as large as the absolute value of each of its components.", "always",
                    ("$x^2 + y^2 + z^2 \\ge x^2$ тул $|(x,\\ y,\\ z)| \\ge |x|$. $y$ ба $z$-ийн хувьд ч ижил.", "$x^2 + y^2 + z^2 \\ge x^2$, so $|(x,\\ y,\\ z)| \\ge |x|$. The same holds for $y$ and $z$."), ("Уртын квадратыг $x^2$-тай жишээрэй.", "Compare the square of the length with $x^2$."),
                    ("Нийлбэрт орсон квадратууд сөрөг байж чадах уу?", "Can the squares in the sum be negative?"), ["sqrt(4+4+1) >= 2", "sqrt(0+0+25) >= 5", "sqrt(9+16+144) >= 12"]),
        lambda: asn("Огторгуйн векторын координат бүрийг $1$-ээр нэмэгдүүлбэл урт нь ихэснэ.", "If each component of a vector in space is increased by $1$, the vector becomes longer.", "sometimes",
                    ("$(1,\\ 1,\\ 1)$ вектор $(2,\\ 2,\\ 2)$ болж уртасна. Харин $(-3,\\ -3,\\ -3)$ вектор $(-2,\\ -2,\\ -2)$ болж богиносно.", "$(1,\\ 1,\\ 1)$ becomes $(2,\\ 2,\\ 2)$, which is longer. But $(-3,\\ -3,\\ -3)$ becomes $(-2,\\ -2,\\ -2)$, which is shorter."), ("Сөрөг координаттай вектор дээр туршаарай.", "Try a vector with negative components."),
                    ("Эерэг ба сөрөг координаттай векторыг тус тусад нь шалгаарай.", "Test a vector with positive components and one with negative components."), ["sqrt(2**2*3) > sqrt(1**2*3)", "sqrt((-2)**2*3) < sqrt((-3)**2*3)"]),
        lambda: asn("Огторгуйн векторын гурван координат бүгд сондгой бүхэл тоо бол урт нь бүхэл тоо байна.", "If all three components of a vector in space are odd integers, its length is an integer.", "never",
                    ("Сондгой тооны квадратыг $4$-т хуваахад $1$ үлдэнэ. Гурвын нийлбэрээс $3$ үлдэх боловч бүхэл тооны квадратаас $0$ эсвэл $1$ үлддэг.", "The square of an odd number leaves the remainder $1$ when divided by $4$. The sum of three leaves $3$, but the square of an integer leaves $0$ or $1$."), ("Уртын квадратыг $4$-т хуваахад ямар үлдэгдэл гарах вэ?", "What remainder does the square of the length leave when divided by $4$?"),
                    ("Сондгой тоонуудаар хэд хэдэн жишээ бодоод язгуурыг нь хараарай.", "Work out several examples with odd numbers and look at the roots."), ["Eq((1+1+1) % 4, 3)", "Eq((3**2+5**2+7**2) % 4, 3)", "Eq(5**2 % 4, 1)", "Eq(6**2 % 4, 0)"]),
    ][i]()


@C.kind("multi-step", 2, [(2, 12), (6, 24), (9, 30)])
def _(s, n):
    r = range(-3, 4)
    vs = [v for v in itertools.product(r, repeat=3) if dot(v, v) == s]
    assert len(vs) == n
    L = ex(sp.sqrt(s))
    how = {6: ("$6 = 4 + 1 + 1$. $\\pm 2$-ыг байрлуулах $3$ арга, тэмдгийн $2^3 = 8$ хувилбар: $3 \\cdot 8 = 24$.", "$6 = 4 + 1 + 1$. There are $3$ places for $\\pm 2$ and $2^3 = 8$ choices of signs: $3 \\cdot 8 = 24$."),
           9: ("$9 = 9 + 0 + 0$ үед $3 \\cdot 2 = 6$, $9 = 4 + 4 + 1$ үед $3 \\cdot 2^3 = 24$ вектор. Нийт $6 + 24 = 30$.", "$9 = 9 + 0 + 0$ gives $3 \\cdot 2 = 6$ vectors and $9 = 4 + 4 + 1$ gives $3 \\cdot 2^3 = 24$. Together $6 + 24 = 30$."),
           2: ("$2 = 1 + 1 + 0$. Тэгийг байрлуулах $3$ арга, тэмдгийн $2^2 = 4$ хувилбар: $3 \\cdot 4 = 12$.", "$2 = 1 + 1 + 0$. There are $3$ places for the zero and $2^2 = 4$ choices of signs: $3 \\cdot 4 = 12$.")}[s]
    chk = {6: "3*2**3", 9: "3*2+3*2**3", 2: "3*2**2"}[s]
    return P(f"Гурван координат нь бүгд бүхэл тоо бөгөөд урт нь ${L}$ байх хэдэн вектор огторгуйд байх вэ?", f"How many vectors in space have three integer components and length ${L}$?", f"${n}$",
             [(f"${j}$", "count", ("Квадратуудын нийлбэр болгон задлаад, байрлал ба тэмдэг бүрийг тоолоорой.", "Split the square of the length into three squares, then count every order and every sign.")) for j in {6: (3, 8, 12), 9: (24, 6, 8), 2: (3, 6, 4)}[s]],
             how, ("Уртын квадратыг гурван бүхэл тооны квадратын нийлбэр болгоорой.", "Write the square of the length as a sum of three squares of integers."), [f"Eq({chk}, {n})"])


@C.kind("reverse", 2, [((1, 0, 2), (1, 2, 2), (2, 1, -2), (2, -2, 1), "e", 3), ((1, 2, 3), (4, 0, 0), (0, 4, 0), (0, 0, 4), "f", 4), ((0, 1, -2), (2, 3, 6), (3, -6, 2), (6, 2, -3), "g", 7)])
def _(a, u, v, w, t, e):
    b = {"e": add(a, u), "f": add(a, u, v), "g": add(a, u)}[t]
    c = {"e": add(a, u, v, w), "f": add(a, u, w), "g": add(a, v)}[t]
    d2 = [dot(sub(p, q), sub(p, q)) for p, q in ((b, a), (c, b), (c, a))]
    assert dot(u, v) == dot(v, w) == dot(u, w) == 0 and dot(u, u) == dot(v, v) == dot(w, w) == e * e
    assert sorted(x // (e * e) for x in d2) in ([1, 1, 2], [1, 2, 3], [2, 2, 2])
    why = {"e": (f"Кубын ирмэг, талсын диагональ, кубын диагоналийн квадратын харьцаа $1 : 2 : 3$ тул ирмэг нь ${e}$.", f"The squares of the edge, the face diagonal and the space diagonal are in the ratio $1 : 2 : 3$, so the edge is ${e}$."),
           "f": (f"Кубын гурван орой адил талт гурвалжин үүсгэвэл талууд нь талсын диагональ. $a\\sqrt{{2}} = \\sqrt{{{d2[0]}}}$, $a = {e}$.", f"When three vertices of a cube make an equilateral triangle, its sides are face diagonals. $a\\sqrt{{2}} = \\sqrt{{{d2[0]}}}$, so $a = {e}$."),
           "g": (f"Квадратуудын харьцаа $1 : 2 : 1$ тул тэнцүү хоёр нь ирмэг, нөгөө нь талсын диагональ. Ирмэг нь ${e}$.", f"The squares are in the ratio $1 : 2 : 1$, so the two equal ones are edges and the other is a face diagonal. The edge is ${e}$.")}[t]
    return P(f"${pn('A', a)}$, ${pn('B', b)}$, ${pn('C', c)}$ цэгүүд нэг кубын гурван орой. Кубын ирмэгийн уртыг олоорой.", f"The points ${pn('A', a)}$, ${pn('B', b)}$ and ${pn('C', c)}$ are three vertices of one cube. Find the length of its edge.", f"${e}$",
             [(f"${ex(sp.sqrt(2)*e)}$", "face-diagonal", ("Энэ бол талсын диагональ.", "That is a face diagonal.")), (f"${ex(sp.sqrt(3)*e)}$", "space-diagonal", ("Энэ бол кубын диагоналийн урт.", "That is the length of a space diagonal.")), (f"${e*e}$", "no-root"), (f"${2*e}$", "check-sub")],
             (f"$AB^2 = {d2[0]}$, $BC^2 = {d2[1]}$, $AC^2 = {d2[2]}$. {why[0]}", f"$AB^2 = {d2[0]}$, $BC^2 = {d2[1]}$, $AC^2 = {d2[2]}$. {why[1]}"),
             ("Кубын хоёр оройн хоорондох зай ирмэг, талсын диагональ, кубын диагоналийн нэг нь байна.", "The distance between two vertices of a cube is an edge, a face diagonal or a space diagonal."),
             [f"Eq({'+'.join(f'({x}-({y}))**2' for x, y in zip(p, q))}, {k})" for (p, q), k in zip(((b, a), (c, b), (c, a)), d2)] + [f"Eq(Min({d2[0]},{d2[1]},{d2[2]})/{2 if t == 'f' else 1}, {e}**2)"])


@C.kind("modelling", 2, [((120, 160, 20), 3000, 30), ((90, 120, 10), 1200, 18), ((-60, 80, 5), 700, 14)])
def _(v, up, km):
    g = math.isqrt(v[0] ** 2 + v[1] ** 2)
    t = up // v[2]
    assert g * t == km * 1000 and g * g == v[0] ** 2 + v[1] ** 2
    wrong = [km * 10, Q(g * up, 1000), Q((abs(v[0]) + abs(v[1])) * t, 1000), Q(up, 1000)]
    return P(f"Онгоц ${V_} = {vc(*v)}$ м/с тогтмол хурдтай өндөр авна ($x$ зүүн, $y$ хойд, $z$ дээш чиглэл). ${up}$ м өндөр авах хугацаанд онгоц хэвтээ чиглэлд хэдэн километр шилжих вэ?",
             f"An aircraft climbs with constant velocity ${V_} = {vc(*v)}$ m/s ($x$ points east, $y$ north and $z$ up). How many kilometres does it move horizontally while it gains ${up}$ m of height?", (f"${km}$ км", f"${km}$ km"),
             [((f"${float(wrong[2]):g}$ км", f"${float(wrong[2]):g}$ km"), "added-lengths", ("Зүүн, хойд чиглэлийн хурдыг шууд нэмжээ. Хэвтээ хурд нь $\\sqrt{x^2 + y^2}$.", "The east and north components were simply added. The horizontal speed is $\\sqrt{x^2 + y^2}$.")), ((f"${float(wrong[3]):g}$ км", f"${float(wrong[3]):g}$ km"), "height", ("Энэ бол авсан өндөр.", "That is the height gained.")), ((f"${wrong[0]}$ км", f"${wrong[0]}$ km"), "units", ("Метрийг километр болгохдоо $1000$-д хуваана.", "Divide by $1000$ to turn metres into kilometres."))],
             (f"Хугацаа ${up} \\div {v[2]} = {t}$ с. Хэвтээ хурд $\\sqrt{{{sq(v[:2])}}} = {g}$ м/с. Зай ${g} \\cdot {t} = {g*t}$ м, өөрөөр хэлбэл ${km}$ км.", f"The time is ${up} \\div {v[2]} = {t}$ s. The horizontal speed is $\\sqrt{{{sq(v[:2])}}} = {g}$ m/s. The distance is ${g} \\cdot {t} = {g*t}$ m, that is ${km}$ km."),
             ("Гурав дахь координатаас хугацааг, эхний хоёроос хэвтээ хурдыг олоорой.", "Get the time from the third component and the horizontal speed from the first two."), [f"Eq(sqrt(({v[0]})**2+({v[1]})**2)*{up}/{v[2]}, {km*1000})"])


@C.kind("figure", 2, [((4, 6, 2),), ((6, 2, 8),), ((2, 4, 6),)])
def _(d):
    c = tuple(x // 2 for x in d)
    P3 = {"A": (d[0], 0, 0), "B": (0, d[1], 0), "C": (0, 0, d[2])}
    assert len({dot(sub(c, p), sub(c, p)) for p in [*P3.values(), (0, 0, 0)]}) == 1
    third = tuple(Q(x, 3) for x in d)
    return P(f"Бөмбөрцөг $O$ координатын эх болон зургийн $A$, $B$, $C$ цэгийг дайрна. $OA = {d[0]}$, $OB = {d[1]}$, $OC = {d[2]}$. Бөмбөрцгийн төвийн координатыг олоорой.", f"A sphere passes through the origin $O$ and the points $A$, $B$ and $C$ in the figure. $OA = {d[0]}$, $OB = {d[1]}$ and $OC = {d[2]}$. Find the coordinates of its centre.", f"${vc(*c)}$",
             [(f"${vc(*third)}$", "centroid", ("Энэ бол $ABC$ гурвалжны медиануудын огтлолцлын цэг. Дөрвөн цэгээс ижил зайд оршихгүй.", "That is the point where the medians of the triangle $ABC$ meet. It is not equally far from the four points.")), (f"${vc(*d)}$", "full", ("Энэ цэг $O$-оос хэт хол. Хагасыг нь аваарай.", "This point is too far from $O$. Take half of it.")), (f"${vc(*[Q(x, 4) for x in d])}$", "quarter", ("Энэ цэг дөрвөн цэгээс ижил зайд оршихгүй.", "This point is not equally far from the four points."))],
             (f"$O$ ба $A$-аас ижил зайд орших цэгийн $x$ координат $OA$-ийн хагас, өөрөөр хэлбэл ${c[0]}$. $B$ ба $C$-ээс мөн адил $y = {c[1]}$, $z = {c[2]}$. Төв нь ${vc(*c)}$.", f"A point equally far from $O$ and $A$ has an $x$-coordinate equal to half of $OA$, that is ${c[0]}$. In the same way $B$ and $C$ give $y = {c[1]}$ and $z = {c[2]}$. The centre is ${vc(*c)}$."),
             ("$O$ ба $A$-аас ижил зайд орших цэгүүдийн $x$ координат ямар байх вэ?", "What is the $x$-coordinate of a point equally far from $O$ and $A$?"), [f"Eq({sum(x*x for x in c)}, {'+'.join(f'({a}-{b})**2' for a, b in zip(c, p))})" for p in P3.values()],
             fig=space(P3, (d[0] + 1.5, d[1] + 1.5, d[2] + 1.2), ticks=False, height=200))


# === D: the dot product in space ==========================================
D = Part("D", 2, ("Огторгуй дахь скаляр үржвэр ба өнцөг", "The dot product and angles in space"),
         ("Огторгуйн өнцгийг нүдээр баримжаалахгүй, скаляр үржвэрээр олно.", "An angle in space is found with the dot product, not by eye."),
         ("Гурван гишүүнтэй скаляр үржвэрээр огторгуйн өнцөг, перпендикуляр векторыг олно.", "Use the dot product with three terms for angles and perpendicular vectors in space."),
         ("${u} \\cdot {v} = x_1x_2 + y_1y_2 + z_1z_2$ ба $\\cos\\theta = \\frac{{u} \\cdot {v}}{|{u}| \\cdot |{v}|}$. Перпендикуляр векторуудын скаляр үржвэр $0$. Биет доторх векторыг ирмэгүүдийн дагуух координатаар бичвэл хялбар.".replace("{u}", U).replace("{v}", V_),
          "${u} \\cdot {v} = x_1x_2 + y_1y_2 + z_1z_2$ and $\\cos\\theta = \\frac{{u} \\cdot {v}}{|{u}| \\cdot |{v}|}$. Perpendicular vectors have dot product $0$. Inside a solid it helps to write vectors with components along the edges.".replace("{u}", U).replace("{v}", V_)))


@D.kind("figure", 1, [(3, "Ab", "Ad"), (2, "Ac", "Bd"), (4, "Ca", "AB")])
def _(e, p, q):
    c = corners(e, e, e)
    u, v = sub(c[p[1]], c[p[0]]), sub(c[q[1]], c[q[0]])
    r = dot(u, v)
    lens = nr(u) * nr(v)
    arr = [(p[0], p[1], None), (q[0], q[1], None)]
    return P(f"Зурагт ирмэг нь ${e}$ урттай $ABCDA_1B_1C_1D_1$ куб өгөв. ${ar(p)} \\cdot {ar(q)}$ скаляр үржвэрийг олоорой.", f"The figure shows the cube $ABCDA_1B_1C_1D_1$ with edge ${e}$. Find the dot product ${ar(p)} \\cdot {ar(q)}$.", f"${r}$",
             [(f"${-r}$", "sign2", ("Тэмдгийг шалгаарай. Ирмэгийн дагуу чиглэл бүр ижил үү, эсрэг үү?", "Check the sign. Are the directions along each edge the same or opposite?")), (m(lens), "lengths-only", ("Энэ бол зөвхөн уртуудын үржвэр. Өнцгийн косинусыг тооцоогүй байна.", "That is only the product of the lengths. The cosine of the angle was left out.")), ("$0$", "looks-right", ("Зурагт перпендикуляр мэт харагдаж болох ч гурван үржвэрийн нийлбэр $0$ биш.", "They may look perpendicular in the picture, but the sum of the three products is not $0$.")), (f"${3*r}$", "arith")],
             (f"$A$-г координатын эх болгож, тэнхлэгүүдийг $AB$, $AD$, $AA_1$-ийн дагуу авъя. ${ar(p)} = {vc(*u)}$, ${ar(q)} = {vc(*v)}$. ${dots(u, v)} = {r}$.", f"Put the origin at $A$ with the axes along $AB$, $AD$ and $AA_1$. ${ar(p)} = {vc(*u)}$, ${ar(q)} = {vc(*v)}$. ${dots(u, v)} = {r}$."),
             ("Кубыг координатын эх дээр байрлуулаарай.", "Place the cube at the origin."), [dc(u, v, r)], fig=bx(5, 5, 5, arrows=arr))


@D.kind("reverse", 2, [((2, 3, 4), "C"), ((3, 2, 4), "d"), ((4, 2, 3), "b")])
def _(d, x):
    c = corners(*d)
    val = {k: dot(c[k], c["c"]) for k in c}
    assert len(set(val.values())) == 8
    s = [f"{n}^2" for n, on in zip(d, c[x]) if on]
    return P(f"Зурагт $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед өгөв. $AB = {d[0]}$, $AD = {d[1]}$, $AA_1 = {d[2]}$. ${ov('AX')} \\cdot {ov('AC_1')} = {val[x]}$ байх $X$ оройг үсгээр нь нэрлээрэй.", f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$ with $AB = {d[0]}$, $AD = {d[1]}$ and $AA_1 = {d[2]}$. Name the vertex $X$ for which ${ov('AX')} \\cdot {ov('AC_1')} = {val[x]}$.", f"${nm(x)}$",
             [(f"${nm(k)}$", "other-vertex", ("Энэ оройд ирмэгүүдийн квадратын нийлбэр өөр тоо гарна.", "For this vertex the squares of the edges add up to a different number.")) for k in "bdCac" if k != x],
             (f"${ov('AC_1')} = {vc(*c['c'])}$. $X$ хүрэх ирмэг бүр уртынхаа квадратыг нэмнэ. ${val[x]} = {' + '.join(s)}$ тул ${ov('AX')} = {vc(*c[x])}$, $X$ нь ${nm(x)}$.", f"${ov('AC_1')} = {vc(*c['c'])}$. Every edge used on the way to $X$ adds the square of its length. ${val[x]} = {' + '.join(s)}$, so ${ov('AX')} = {vc(*c[x])}$ and $X$ is ${nm(x)}$."),
             (f"${ov('AX')}$ векторын координат бүр $0$ эсвэл ирмэгийн урт байна.", f"Each component of ${ov('AX')}$ is $0$ or the length of an edge."), [dc(c[x], c["c"], val[x])], fig=bx(*[float(t) for t in d], labels={("A", "B"): d[0], ("B", "C"): d[1], ("C", "c"): d[2]}))


@D.kind("figure", 2, [((2, 2, 2), "AB"), ((2, 2, 4), "AC"), ((4, 2, 4), "AB")])
def _(d, s):
    c = corners(*d)
    o = tuple(Q(x, 2) for x in d)
    u, v = sub(c[s[0]], o), sub(c[s[1]], o)
    k = Q(dot(u, v), dot(u, u))
    assert dot(u, u) == dot(v, v)
    lab = {("A", "B"): d[0], ("B", "C"): d[1], ("C", "c"): d[2]}
    neg = -k if k != 0 else Q(1, 2)
    return P(f"Зурагт $AB = {d[0]}$, $BC = {d[1]}$, $CC_1 = {d[2]}$ хэмжээтэй $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед өгөв. $O$ нь түүний төв. $\\cos\\angle {s[0]}O{s[1]}$-г олоорой.", f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$ with $AB = {d[0]}$, $BC = {d[1]}$ and $CC_1 = {d[2]}$. $O$ is its centre. Find $\\cos\\angle {s[0]}O{s[1]}$.", m(k),
             [(m(neg), "supplement"), (m(Q(dot(u, v), 1)), "no-lengths", ("Энэ бол скаляр үржвэр. Уртуудын үржвэрт хуваах үлджээ.", "That is the dot product. It still has to be divided by the lengths.")), ("$0$", "looks-right", ("Зургаас харж тэгш өнцөг гэж дүгнэж болохгүй. Скаляр үржвэрийг бодоорой.", "The picture does not make it a right angle. Work out the dot product.")), (m(Q(dot(u, u), 3 * dot(u, u)) + (0 if k != Q(1, 3) else Q(1, 3))), "arith"), (m(k / 2), "arith")],
             (f"$A$-г координатын эхэнд авбал $O{vc(*o)}$. ${ov('O' + s[0])} = {vc(*u)}$, ${ov('O' + s[1])} = {vc(*v)}$. Скаляр үржвэр ${ex(dot(u, v))}$, хоёр уртын үржвэр ${ex(dot(u, u))}$ тул $\\cos\\angle {s[0]}O{s[1]} = {ex(k)}$.", f"With $A$ at the origin, $O{vc(*o)}$. ${ov('O' + s[0])} = {vc(*u)}$, ${ov('O' + s[1])} = {vc(*v)}$. The dot product is ${ex(dot(u, v))}$ and the product of the lengths is ${ex(dot(u, u))}$, so $\\cos\\angle {s[0]}O{s[1]} = {ex(k)}$."),
             ("Параллелепипедийн төв диагоналийн дундаж цэг. $O$-оос гарсан хоёр векторыг бичээрэй.", "The centre of the box is the midpoint of a space diagonal. Write the two vectors that start at $O$."), [dc(u, v, dot(u, v)), dc(u, u, dot(u, u)), f"Eq(Rational({dot(u, v)},{dot(u, u)}), {k})"],
             fig=bx(*[float(t) for t in d], more={"O": tuple(float(t) for t in o)}, letters="ABCDabcdO", labels=lab, extra=[seg("O", s[0], color="accent"), seg("O", s[1], color="accent")]))


@D.kind("reverse", 2, [((60, "x"), (45, "y"), "z", 60, 1), ((45, "x"), (60, "z"), "y", 120, -1), ((60, "y"), (60, "z"), "x", 45, 1)])
def _(p, q, ax, r, s):
    f = lambda t: sp.cos(sp.rad(t))
    c = lambda t: ex(f(t) ** 2)
    assert sp.simplify(f(p[0]) ** 2 + f(q[0]) ** 2 + f(r) ** 2 - 1) == 0
    kind = ("хурц", "acute") if s > 0 else ("мохоо", "obtuse")
    val = ex(f(r))
    return P(f"Вектор ${p[1]}$ тэнхлэгийн эерэг чиглэлтэй ${p[0]}^\\circ$, ${q[1]}$ тэнхлэгийн эерэг чиглэлтэй ${q[0]}^\\circ$, ${ax}$ тэнхлэгийн эерэг чиглэлтэй {kind[0]} өнцөг үүсгэнэ. Сүүлчийн өнцөг хэдэн градус вэ?",
             f"A vector makes an angle of ${p[0]}^\\circ$ with the positive ${p[1]}$-axis, ${q[0]}^\\circ$ with the positive ${q[1]}$-axis and an {kind[1]} angle with the positive ${ax}$-axis. How many degrees is this last angle?", f"${r}^\\circ$",
             [(f"${180-r}^\\circ$", "supplement2", (f"Бодлогод энэ өнцөг {kind[0]} гэж өгсөн.", f"The problem says that this angle is {kind[1]}.")), (f"${abs(180 - p[0] - q[0])}^\\circ$", "angle-sum", ("Эдгээр өнцгийн нийлбэр $180^\\circ$ байх албагүй. Косинусуудын квадратыг нэмээрэй.", "These angles need not add up to $180^\\circ$. Add the squares of the cosines.")), ("$30^\\circ$", "too-many", ("$\\cos^2 30^\\circ = \\frac{3}{4}$. Энэ өнцгөөр гурван косинусын квадратын нийлбэр $1$-ээс хэтэрнэ.", "$\\cos^2 30^\\circ = \\frac{3}{4}$. With this angle the squares of the three cosines add up to more than $1$.")), ("$90^\\circ$", "arith")],
             (f"Нэгж векторын координатууд нь энэ гурван өнцгийн косинус тул квадратуудын нийлбэр $1$. Үлдсэн косинусын квадрат $1 - {c(p[0])} - {c(q[0])} = {c(r)}$, өнцөг {kind[0]} тул косинус ${val}$, өнцөг ${r}^\\circ$.", f"The components of the unit vector are the cosines of the three angles, so their squares add up to $1$. The square of the last cosine is $1 - {c(p[0])} - {c(q[0])} = {c(r)}$. The angle is {kind[1]}, so the cosine is ${val}$ and the angle ${r}^\\circ$."),
             ("Ижил чиглэлтэй нэгж векторын координатууд юу вэ?", "What are the components of the unit vector in the same direction?"), [f"Eq(cos({p[0]}*pi/180)**2+cos({q[0]}*pi/180)**2+cos({r}*pi/180)**2, 1)", f"cos({r}*pi/180)*{s} > 0"])


W_ = "\\vec{w}"


@D.kind("explain", 2, [(0,), (1,), (2,)])
def _(i):
    return [
        lambda: asn(f"Огторгуйн тэг биш векторуудын хувьд ${U} \\perp {V_}$ ба ${V_} \\perp {W_}$ бол ${U} \\parallel {W_}$.", f"For nonzero vectors in space, if ${U} \\perp {V_}$ and ${V_} \\perp {W_}$, then ${U} \\parallel {W_}$.", "sometimes",
                    (f"${V_} = (0,\\ 0,\\ 1)$ гэвэл ${U} = (1,\\ 0,\\ 0)$, ${W_} = (2,\\ 0,\\ 0)$ үед биелнэ. ${W_} = (0,\\ 1,\\ 0)$ үед биелэхгүй.", f"With ${V_} = (0,\\ 0,\\ 1)$ it holds for ${U} = (1,\\ 0,\\ 0)$ and ${W_} = (2,\\ 0,\\ 0)$, but not for ${W_} = (0,\\ 1,\\ 0)$."), ("Тасалгааны буланд нийлсэн гурван ирмэгийг төсөөлөөрэй.", "Think of the three edges that meet in the corner of a room."),
                    ("Нэг босоо векторт перпендикуляр хэвтээ векторуудыг хараарай.", "Look at horizontal vectors, which are all perpendicular to one vertical vector."), [dc((1, 0, 0), (0, 0, 1), 0), dc((0, 1, 0), (0, 0, 1), 0), "Ne(1*1, 0*0)"]),
        lambda: asn("Огторгуйн тэг биш дөрвөн векторын дурын хоёр нь хоорондоо перпендикуляр байна.", "Any two of four nonzero vectors in space are perpendicular to each other.", "never",
                    ("Эхний гурав нь хос бүрээрээ перпендикуляр бол тэдгээрийг тэнхлэгүүдийн дагуу байрлуулж болно. Дөрөв дэх нь гурвууланд нь перпендикуляр бол гурван координат нь бүгд $0$ болно.", "If the first three are perpendicular in pairs, they can be placed along the axes. A fourth one perpendicular to all three would have all three components equal to $0$."), ("Гурван тэнхлэгт зэрэг перпендикуляр вектор хайгаарай.", "Look for a vector perpendicular to all three axes."),
                    ("Гурвыг нь тэнхлэгүүдийн дагуу аваад дөрөв дэх векторын координатыг бичээрэй.", "Take three of them along the axes and write the components of the fourth."), ["Eq(solve([Symbol('x'), Symbol('y'), Symbol('z')], [Symbol('x'), Symbol('y'), Symbol('z')])[Symbol('x')], 0)"]),
        lambda: asn(f"${U} \\cdot {V_} = 0$ ба ${U} \\cdot {W_} = 0$ бол ${U} \\cdot (2{V_} - 3{W_}) = 0$.", f"If ${U} \\cdot {V_} = 0$ and ${U} \\cdot {W_} = 0$, then ${U} \\cdot (2{V_} - 3{W_}) = 0$.", "always",
                    (f"Хаалт нээвэл $2({U} \\cdot {V_}) - 3({U} \\cdot {W_}) = 2 \\cdot 0 - 3 \\cdot 0 = 0$.", f"Opening the brackets gives $2({U} \\cdot {V_}) - 3({U} \\cdot {W_}) = 2 \\cdot 0 - 3 \\cdot 0 = 0$."), ("Скаляр үржвэрт хаалт нээж болно.", "Brackets can be opened in a dot product."),
                    ("Хаалтыг нээгээд өгсөн хоёр тэнцлийг орлуулаарай.", "Open the brackets and use the two given equalities."), ["Eq(expand(Symbol('a')*(2*Symbol('b')-3*Symbol('c'))-2*Symbol('a')*Symbol('b')+3*Symbol('a')*Symbol('c')), 0)", "Eq(2*0-3*0, 0)"]),
    ][i]()


@D.kind("multi-step", 2, [((1, 0, -2), (0, 1, 3), (2, -3)), ((1, 1, -3), (1, -1, 1), (1, 2)), ((2, 1, 1), (1, -1, 5), (-2, 3))])
def _(u, v, k):
    n = (*k, 1)
    assert dot(u, n) == dot(v, n) == 0 and sp.Matrix([u[:2], v[:2]]).det() != 0
    e = lambda t: f"{lc((*t[:2],), 'pq')} {'-' if t[2] < 0 else '+'} {abs(t[2])} = 0"
    return P(f"$(p,\\ q,\\ 1)$ вектор ${U} = {vc(*u)}$ ба ${V_} = {vc(*v)}$ вектор хоёуланд нь перпендикуляр. $(p,\\ q)$ хосыг олоорой.", f"The vector $(p,\\ q,\\ 1)$ is perpendicular to both ${U} = {vc(*u)}$ and ${V_} = {vc(*v)}$. Find the pair $(p,\\ q)$.", f"${vc(*k)}$",
             [(f"${vc(-k[0], -k[1])}$", "constant-sign", ("Гурав дахь координатын үржвэрийг нөгөө талд шилжүүлэхэд тэмдэг нь солигдоно.", "The product of the third components changes its sign when it moves to the other side.")), (f"${vc(k[1], k[0])}$", "swapped2", ("$p$ ба $q$-ийн байрыг сольжээ.", "$p$ and $q$ are swapped.")), (f"${vc(k[0], -k[1])}$", "check-sub"), ("$(0,\\ 0)$", "check-sub")],
             (f"Скаляр үржвэрүүд $0$: ${e(u)}$, ${e(v)}$. Эндээс $p = {k[0]}$, $q = {k[1]}$.", f"Both dot products are $0$: ${e(u)}$ and ${e(v)}$. So $p = {k[0]}$, $q = {k[1]}$."),
             ("Перпендикуляр хос бүрээс нэг тэгшитгэл гарна.", "Each perpendicular pair gives one equation."), [dc(u, n, 0), dc(v, n, 0)])


# === E: the equation of a plane ===========================================
E = Part("E", 2, ("Хавтгайн тэгшитгэл ба нормал вектор", "The equation and the normal of a plane"),
         ("$x$, $y$, $z$-ийн коэффициентууд хавтгайд перпендикуляр чиглэлийг өгнө.", "The coefficients of $x$, $y$ and $z$ give the direction perpendicular to the plane."),
         ("Хавтгайн тэгшитгэлээс нормал векторыг уншиж, тэгшитгэлийг зурагтай холбоно.", "Read the normal vector from the equation of a plane and link the equation with the picture."),
         ("$ax + by + cz = d$ хавтгайн нормал вектор ${n} = (a,\\ b,\\ c)$. Цэгийн координатыг орлуулахад тэнцэл биелж байвал цэг хавтгайд оршино. $d$-г өөрчлөхөд хавтгай параллелиар шилжинэ. Тэгшитгэлд ороогүй хувьсагчийн тэнхлэгтэй хавтгай параллель (эсвэл түүнийг агуулна).".replace("{n}", N_),
          "The plane $ax + by + cz = d$ has the normal vector ${n} = (a,\\ b,\\ c)$. A point is on the plane when its coordinates satisfy the equation. Changing $d$ moves the plane parallel to itself. A plane is parallel to the axis of a letter that is missing from its equation (or contains that axis).".replace("{n}", N_)))


@E.kind("compare", 1, [((2, -1, 3, 4), [("3z + 2x - y = 7", (2, -1, 3), 7), ("4x - 2y + 6z = 5", (4, -2, 6), 5), ("2x + y + 3z = 4", (2, 1, 3), 4), ("y = 2x + 3z", (2, -1, 3), 0)]),
                       ((1, 2, -2, 6), [("x + 2y + 2z = 1", (1, 2, 2), 1), ("2z = x + 2y", (1, 2, -2), 0), ("2x + 2y - 2z = 6", (2, 2, -2), 6), ("2z - x - 2y = 3", (-1, -2, 2), 3)]),
                       ((3, 1, -4, 2), [("3x - 4z + y = 9", (3, 1, -4), 9), ("3x - 4y + z = 2", (3, -4, 1), 2), ("6x + 2y - 8z = 1", (6, 2, -8), 1), ("4z = 3x - y", (3, -1, -4), 0)])])
def _(p, L):
    n, d = p[:3], p[3]
    par = lambda a, b: all(a[i] * b[j] == a[j] * b[i] for i in range(3) for j in range(3))
    good = [i + 1 for i, (_, q, c) in enumerate(L) if par(q, n)]
    assert all(sp.Matrix([[*n, d], [*q, c]]).rank() == 2 for _, q, c in L)
    x, y, z = sp.symbols("x y z")
    for t, q, c in L:  # the printed equation really has this normal
        l, r = (sp.sympify(__import__("re").sub(r"(\d)([xyz])", r"\1*\2", s)) for s in t.split("="))
        g = sp.expand(l - r)
        assert par([g.coeff(s) for s in (x, y, z)], q)
    body = [[f"${i+1}$", f"${t}$"] for i, (t, _, _) in enumerate(L)]
    j = lambda s: ", ".join(f"${k}$" for k in s)
    f = ("Гишүүдийг $x$, $y$, $z$ дарааллаар нэг талд цуглуулаад нормалыг дахин уншаарай.", "Collect the terms on one side in the order $x$, $y$, $z$ and read the normal again.")
    alt = [s for s in ([1, 2, 3, 4], [good[0], good[1]] if len(good) > 2 else [good[0]], [i for i in range(1, 5) if i not in good], [i for i, (_, q, c) in enumerate(L, 1) if q[0] == n[0]]) if s != good]
    alt += [[1, 3], [2, 3], [3, 4]]
    ns = ", ".join(f"${i+1}$: ${vc(*q)}$" for i, (_, q, _) in enumerate(L))
    return P(f"Хүснэгтэд дөрвөн хавтгайн тэгшитгэл өгөв. ${pl(n, d)}$ хавтгайтай параллель бүх хавтгайн дугаарыг бичээрэй." + table(["№", "Тэгшитгэл"], body), f"The table gives the equations of four planes. Write the numbers of all the planes that are parallel to the plane ${pl(n, d)}$." + table(["No.", "Equation"], body), j(good),
             [(j(s), "reading-normal", f) for s in alt if s and s != good], (f"Нормалууд нь {ns}. ${vc(*n)}$-ийн тоон үржвэр нь {j(good)} дугаартайд байна.", f"The normals are {ns}. The multiples of ${vc(*n)}$ belong to numbers {j(good)}."),
             ("Тэгшитгэл бүрийг $ax + by + cz = d$ хэлбэрт оруулаарай.", "Bring every equation to the form $ax + by + cz = d$."), [f"Eq(({q[0]})*({n[i]}), ({q[i]})*({n[0]}))" for k in good for q in [L[k - 1][1]] for i in (1, 2)])


@E.kind("figure", 1, [((4, 3, 2), "ABFE", 0), ((5, 2, 3), "BCGF", 1), ((3, 4, 5), "DEFG", 2)])
def _(d, face, i):
    c = opts_(*d)
    assert all(c[k][i] == d[i] for k in face)
    n, o1, o2 = "xyz"[i], "xyz"[(i + 1) % 3], "xyz"[(i + 2) % 3]
    return P(f"Зурагт $OA = {d[0]}$, $OC = {d[1]}$, $OD = {d[2]}$ хэмжээтэй тэгш өнцөгт параллелепипед өгөв. ${face}$ талс орших хавтгайн тэгшитгэлийг бичээрэй.", f"The figure shows a rectangular box with $OA = {d[0]}$, $OC = {d[1]}$ and $OD = {d[2]}$. Write the equation of the plane that contains the face ${face}$.", f"${n} = {d[i]}$",
             [(f"${o1} = {d[(i+1)%3]}$", "other-face"), (f"${n} = 0$", "opposite-face", ("Энэ бол эсрэг талсын хавтгай.", "That is the plane of the opposite face.")), (f"${o1} + {o2} = {d[(i+1)%3] + d[(i+2)%3]}$", "all-letters", ("Талсын бүх оройг орлуулж шалгаарай. Зарим нь энэ тэгшитгэлийг хангахгүй.", "Test all the vertices of the face. Some of them do not satisfy this equation.")), (f"${o2} = {d[(i+2)%3]}$", "other-face")],
             (f"Талсын бүх цэгийн ${n}$ координат ${d[i]}$, нөгөө хоёр координат нь чөлөөтэй. Хавтгай ${n} = {d[i]}$.", f"Every point of the face has ${n} = {d[i]}$, while the other two coordinates are free. The plane is ${n} = {d[i]}$."),
             ("Талсын дөрвөн оройн координатыг бичээд юу нь ижил байгааг хараарай.", "Write the coordinates of the four vertices of the face and see what they share."), [f"Eq({c[k][i]}, {d[i]})" for k in face], fig=obox(*d))


@E.kind("figure", 2, [((4, 3, 2), "ACGE", (3, 4, 0), 12), ((6, 4, 2), "ABGD", (1, 0, 3), 6), ((4, 3, 6), "CDEB", (0, 2, 1), 6)])
def _(d, sec, n, k):
    c = opts_(*d)
    assert all(dot(n, c[t]) == k for t in sec)
    i = n.index(0)
    ax = "xyz"[i]
    first = next(j for j in range(3) if n[j])
    names = ["a", "b", "c"]
    form = lc([n[j] if j == first else 1 for j in range(3)], [("" if j == first else names[j]) + "xyz"[j] for j in range(3)]) + " = d"
    miss = [names[j] for j in range(3) if j != first] + ["d"]
    val = tuple(n[j] for j in range(3) if j != first) + (k,)
    pos = [j for j in range(3) if j != first].index(i)
    bad1 = list(val)
    bad1[pos] = 1
    bad2 = list(val)
    bad2[pos], bad2[1 - pos] = bad2[1 - pos], bad2[pos]
    bad3 = (*val[:2], 0)
    ps = ", ".join(f"${t}{vc(*c[t])}$" for t in sec)
    return P(f"Зурагт $OA = {d[0]}$, $OC = {d[1]}$, $OD = {d[2]}$ хэмжээтэй тэгш өнцөгт параллелепипедийн ${sec}$ огтлолыг будав. Огтлолын хавтгайн тэгшитгэл ${form}$. $({',\\ '.join(miss)})$ гурвалыг олоорой.",
             f"The figure shows a rectangular box with $OA = {d[0]}$, $OC = {d[1]}$ and $OD = {d[2]}$ and its shaded section ${sec}$. The plane of the section has the equation ${form}$. Find the triple $({',\\ '.join(miss)})$.", f"${vc(*val)}$",
             [(f"${vc(*bad1)}$", "extra-term", (f"Хавтгай ${ax}$ тэнхлэгтэй параллель. ${ax}$-ийн коэффициент ямар байх ёстой вэ?", f"The plane is parallel to the ${ax}$-axis. What must the coefficient of ${ax}$ be?")), (f"${vc(*bad2)}$", "swapped2", ("Коэффициентүүдийн байр солигджээ. Огтлолын оройг орлуулж шалгаарай.", "The coefficients are in each other's places. Test a vertex of the section.")), (f"${vc(*bad3)}$", "through-origin", ("$d = 0$ бол хавтгай координатын эхийг дайрна. Огтлол $O$-г дайрахгүй.", "With $d = 0$ the plane would pass through the origin, and the section does not."))],
             (f"{ps}. Огтлол ${ax}$ тэнхлэгтэй параллель хэрчим агуулах тул ${ax}$-ийн коэффициент $0$. Оройнуудыг орлуулбал ${pl(n, k)}$.", f"{ps}. The section contains a segment parallel to the ${ax}$-axis, so the coefficient of ${ax}$ is $0$. The vertices then give ${pl(n, k)}$."),
             ("Огтлолын ямар тал координатын тэнхлэгтэй параллель вэ?", "What side of the section is parallel to a coordinate axis?"), [dc(n, c[t], k) for t in sec], fig=obox(*d, fill=sec))


@E.kind("compare", 2, [((2, -1, 2), 6, [(4, 0, 0), (1, 5, 3), (0, -7, 1), (2, 1, 0)]), ((1, 3, -2), -4, [(0, 1, 2), (-2, 0, 3), (-9, 1, 0), (1, 1, 5)]), ((3, 2, 1), 12, [(3, 0, 2), (1, 1, 8), (2, 2, 3), (5, -3, 1)])])
def _(n, d, ps):
    v = [dot(n, p) for p in ps]
    assert d not in v
    same = [k for k, t in zip("ABCD", v) if (t < d) == (0 < d)]
    oth = [k for k in "ABCD" if k not in same]
    assert 1 <= len(same) <= 3
    j = lambda s: ", ".join(f"${k}$" for k in s)
    body = [[f"${k}$", f"${vc(*p)}$"] for k, p in zip("ABCD", ps)]
    vals = ", ".join(f"${k}$: ${t}$" for k, t in zip("ABCD", v))
    f = ("Цэг бүрийг орлуулаад гарсан тоог баруун талын тоотой жишээрэй.", "Substitute each point and compare the result with the number on the right-hand side.")
    alt = [oth, list("ABCD"), same[:1] if len(same) > 1 else [same[0], oth[0]], [*same, oth[0]]]
    sg_ = "<" if 0 < d else ">"
    return P(f"${pl(n, d)}$ хавтгай огторгуйг хоёр хэсэгт хуваана. Хүснэгтийн цэгүүдээс координатын эхтэй нэг талд орших бүх цэгийн үсгийг бичээрэй." + table(["Цэг", "Координат"], body), f"The plane ${pl(n, d)}$ divides space into two parts. Write the letters of all the points in the table that lie on the same side as the origin." + table(["Point", "Coordinates"], body), j(same),
             [(j(sorted(set(s))), "sides", f) for s in alt], (f"Зүүн талд координатын эхийг орлуулбал $0 {sg_} {d}$. Цэгүүдийг орлуулбал {vals}. ${lc(n, 'xyz')} {sg_} {d}$ байх нь {j(same)}.", f"At the origin the left-hand side gives $0 {sg_} {d}$. The points give {vals}. ${lc(n, 'xyz')} {sg_} {d}$ holds for {j(same)}."),
             ("Хавтгайн нэг талд зүүн талын утга $d$-ээс бага, нөгөө талд их байна.", "On one side of the plane the left-hand side is less than $d$ and on the other side it is greater."), [dc(n, p, t) for p, t in zip(ps, v)] + [f"{dot(n, p)} {'<' if (t < d) else '>'} {d}" for p, t in zip(ps, v)])


@E.kind("reverse", 2, [((1, 2, 3), 48, 12), ((1, 1, 4), 9, 6), ((3, 2, 6), 27, 18)])
def _(n, v, d):
    i = [Q(d, k) for k in n]
    assert Q(1, 6) * i[0] * i[1] * i[2] == v
    P3 = {"A": (i[0], 0, 0), "B": (0, i[1], 0), "C": (0, 0, i[2])}
    P3 = {k: tuple(float(x) for x in p) for k, p in P3.items()}
    big = max(float(x) for x in i)
    den = n[0] * n[1] * n[2]
    it = ", ".join(f"$O{k} = {'d' if c == 1 else f'\\frac{{d}}{{{c}}}'}$" for k, c in zip("ABC", n))
    return P(f"${lc(n, 'xyz')} = d$ хавтгай ($d > 0$) координатын тэнхлэгүүдийг зурагт үзүүлснээр $A$, $B$, $C$ цэгт огтолно. $OABC$ пирамидын эзэлхүүн ${v}$ бол $d$-г олоорой.", f"The plane ${lc(n, 'xyz')} = d$ with $d > 0$ meets the coordinate axes at $A$, $B$ and $C$ as in the figure. The pyramid $OABC$ has volume ${v}$. Find $d$.", f"${d}$",
             [(m(i[2]), "one-segment", ("Энэ бол $OC$ хэрчмийн урт.", "That is the length of the segment $OC$.")), (f"${6*v}$", "product", ("Энэ бол $OA \\cdot OB \\cdot OC$ үржвэр. Түүнийг $d$-ээр илэрхийлэх үлджээ.", "That is the product $OA \\cdot OB \\cdot OC$. It still has to be written in terms of $d$.")), (f"${v}$", "volume-is-d", ("Энэ бол эзэлхүүн.", "That is the volume.")), (f"${d//2}$", "arith")],
             (f"{it}. $V = \\frac{{1}}{{6}} \\cdot OA \\cdot OB \\cdot OC = \\frac{{d^3}}{{{6*den}}} = {v}$. $d^3 = {6*den*v}$, $d = {d}$.", f"{it}. $V = \\frac{{1}}{{6}} \\cdot OA \\cdot OB \\cdot OC = \\frac{{d^3}}{{{6*den}}} = {v}$, so $d^3 = {6*den*v}$ and $d = {d}$."),
             ("$A$ цэгт $y = z = 0$. $OA$-г $d$-ээр илэрхийлээрэй.", "At $A$, $y = z = 0$. Write $OA$ in terms of $d$."), [f"Eq(Rational(1,6)*Rational({d},{n[0]})*Rational({d},{n[1]})*Rational({d},{n[2]}), {v})"],
             fig=space(P3, tuple(float(x) + .16 * big for x in i), ticks=False, objects=lambda p: [polygon("A", "B", "C", fill=True, color="accent")], height=210))


@E.kind("modelling", 2, [((2, 3, 6), 1, (4, 1, 5), 14), ((4, -1, -8), -1, (10, 6, 20), 9), ((2, 6, 9), 1, (5, 3, 8), 22)])
def _(n, s, f, L):
    ln = int(nr(n))
    k = L // ln
    up = mul(s * k, n)
    assert up[2] > 0
    t = add(f, up)
    d = dot(n, f)
    assert dot(sub(t, f), sub(t, f)) == L * L
    down = sub(f, up)
    return P(f"Дээврийн гадарга ${pl(n, d)}$ хавтгайд оршино ($z$ дээш чиглэл, координат нь дециметрээр). ${pn('F', f)}$ цэгт ${L}$ дм урт антенныг дээвэрт перпендикуляраар, дээш нь бэхлэв. Антенны оройн координатыг олоорой.", f"The surface of a roof lies in the plane ${pl(n, d)}$, where $z$ points up and the coordinates are in decimetres. At the point ${pn('F', f)}$ an antenna ${L}$ dm long is fixed perpendicular to the roof, pointing upwards. Find the coordinates of its top.", f"${vc(*t)}$",
             [(f"${vc(*down)}$", "downwards", ("Энэ цэг дээврийн доод талд байна. Нормалын дээш чиглэлтэйг нь аваарай.", "This point is below the roof. Take the normal that points up.")), (f"${vc(f[0], f[1], f[2] + L)}$", "vertical", ("Антенн босоо биш, дээврийн хавтгайд перпендикуляр.", "The antenna is not vertical but perpendicular to the plane of the roof.")), (f"${vc(*up)}$", "vector-only", ("Энэ бол антенны вектор. Түүнийг $F$ цэгийн координат дээр нэмнэ.", "That is the vector of the antenna. Add it to the coordinates of $F$.")), (f"${vc(*add(f, mul(s * L, n)))}$", "not-unit", ("Нормалыг антенны уртаар үржүүлэхээс өмнө өөрийнх нь уртад хуваах ёстой.", "The normal must be divided by its own length before it is multiplied by the length of the antenna."))],
             (f"Нормал ${vc(*n)}$, урт нь ${ln}$. ${L}$ дм урттай, дээш чиглэсэн вектор ${vc(*up)}$. Орой нь ${vc(*t)}$.", f"The normal is ${vc(*n)}$ with length ${ln}$. The vector of length ${L}$ dm that points up is ${vc(*up)}$. The top is ${vc(*t)}$."),
             ("Антенн хавтгайн нормалтай параллель. Нормалыг хэд дахин сунгах вэ?", "The antenna is parallel to the normal of the plane. How many times must the normal be stretched?"), [f"Eq(sqrt({'+'.join(f'({x})**2' for x in up)}), {L})", f"{up[2]} > 0"] + rows(f, up, t))


@E.kind("find-the-mistake", 2, [((2, -3), 5), ((-1, 4), -2), ((5, 2), 3)])
def _(k, c):
    n = (-k[0], -k[1], 1)
    e = f"z = {lc(k, 'xy')} {'-' if c < 0 else '+'} {abs(c)}"
    return P(f"Анужин ${e}$ хавтгайн нормал векторыг ${vc(*k, c)}$ гэж буруу бичжээ. Энэ хавтгайн гурав дахь координат нь $1$ байх нормал векторыг бичээрэй.", f"Anujin wrote ${vc(*k, c)}$ as a normal vector of the plane ${e}$, which is wrong. Write the normal vector of this plane whose third component is $1$.", f"${vc(*n)}$",
             [(f"${vc(*k, 1)}$", "not-moved", ("Бүх гишүүнийг нэг талд цуглуулаагүй байна. $x$, $y$-ийн коэффициентийн тэмдэг солигдоно.", "The terms were not collected on one side. The signs of the coefficients of $x$ and $y$ change.")), (f"${vc(*k, c)}$", "d-in-normal"), (f"${vc(*k, -1)}$", "third-not-one", ("Энэ вектор нормал мөн боловч гурав дахь координат нь $-1$ байна.", "This vector is a normal, but its third component is $-1$.")), (f"${vc(-k[0], k[1], 1)}$", "sign")],
             (f"${pl(n, c)}$ хэлбэрт оруулна. Тогтмол ${c}$ нормалд орохгүй. ${N_} = {vc(*n)}$.", f"Bring the equation to the form ${pl(n, c)}$. The constant ${c}$ is not part of the normal. ${N_} = {vc(*n)}$."),
             ("$x$, $y$, $z$-ийг тэгшитгэлийн нэг талд цуглуулаарай.", "Collect $x$, $y$ and $z$ on one side of the equation."), [f"Eq(expand(Symbol('z')-({k[0]}*Symbol('x')+({k[1]})*Symbol('y')+({c}))-(({n[0]})*Symbol('x')+({n[1]})*Symbol('y')+Symbol('z')-({c}))), 0)"])


# === F: planes and lines ==================================================
F_ = Part("F", 2, ("Хавтгай, шулуун ба нормал", "Planes, lines and normals"),
          ("Байрлалын тухай нөхцөлийг нормал векторын нөхцөл болгоно.", "Turn every condition about position into one about the normal vector."),
          ("Параллель, давхцсан, өгсөн цэгүүдийг дайрсан хавтгайг нормал вектороор нь олно.", "Use normal vectors for planes that are parallel, coincide or pass through given points."),
          ("Хавтгайнууд параллель бол нормалууд нь параллель. $AB$ шулуун хавтгайтай параллель бол ${ab} \\cdot {n} = 0$, хавтгайд перпендикуляр бол ${ab} \\parallel {n}$.".replace("{ab}", ov("AB")).replace("{n}", N_),
           "Parallel planes have parallel normals. If the line $AB$ is parallel to a plane, then ${ab} \\cdot {n} = 0$. If it is perpendicular to the plane, then ${ab} \\parallel {n}$.".replace("{ab}", ov("AB")).replace("{n}", N_)))


@F_.kind("reverse", 2, [("px + 6y - 4z = q", (3, 9, -6), 12, (None, 6, -4), (2, 8)), ("2x + py - 6z = 10", (-1, 2, 3), None, (2, None, -6), (-4, -5)), ("4x - 2y + pz = 6", (6, -3, 9), None, (4, -2, None), (6, 9))])
def _(first, n, d, u, ans):
    p, q = ans
    a = tuple(p if t is None else t for t in u)
    da = q if d == 12 else {(-1, 2, 3): 10, (6, -3, 9): 6}[n]
    db = d if d == 12 else q
    assert sp.Matrix([[*a, da], [*n, db]]).rank() == 1
    i = next(j for j in range(3) if u[j] is not None)
    k = Q(a[i], n[i])
    second = f"{lc(n, 'xyz')} = {d if d else 'q'}"
    if d:
        w1, st = Q(d), f"q = {ex(k)} \\cdot {d} = {q}"
    else:
        w1, st = Q(da), f"{da} = {ex(k)}q"
    j = u.index(None)
    return P(f"${first}$ ба ${second}$ тэгшитгэл нэг л хавтгайг дүрсэлнэ. $(p,\\ q)$ хосыг олоорой.", f"The equations ${first}$ and ${second}$ describe one and the same plane. Find the pair $(p,\\ q)$.", f"${vc(p, q)}$",
             [(f"${vc(p, w1)}$", "constant-kept", ("Тогтмол тоо ч мөн ижил харьцаагаар өөрчлөгдөнө. Эс бөгөөс хавтгайнууд зөвхөн параллель болно.", "The constant must change by the same factor, or else the planes are only parallel.")), (f"${vc(q, p)}$", "swapped2", ("$p$ ба $q$-ийн байрыг сольжээ.", "$p$ and $q$ are swapped.")), (f"${vc(-p, q)}$", "check-sub"), (f"${vc(n[j], w1)}$", "copied", ("Хоёр тэгшитгэлийн харьцааг олоогүй байна.", "The factor between the two equations was not found."))],
             (f"Коэффициентүүдийн харьцаа ${ex(a[i])} \\div {br(n[i])} = {ex(k)}$. $p = {ex(k)} \\cdot {br(n[j])} = {p}$, ${st}$. $(p,\\ q) = {vc(p, q)}$.", f"The coefficients are in the ratio ${ex(a[i])} \\div {br(n[i])} = {ex(k)}$. $p = {ex(k)} \\cdot {br(n[j])} = {p}$ and ${st}$. $(p,\\ q) = {vc(p, q)}$."),
             ("Нэг тэгшитгэлийг ямар тоогоор үржүүлбэл нөгөө нь гарах вэ?", "What number turns one equation into the other?"), [f"Eq(({a[t]})*({n[i]}), ({n[t]})*({a[i]}))" for t in range(3)] + [f"Eq(({da})*({n[i]}), ({db})*({a[i]}))"])


@F_.kind("reverse", 2, [((2, -1, 3), 8, (1, 2, 0), (4, "k", 1), 11), ((1, 2, -2), 4, (3, 0, 1), ("k", 4, 2), -3), ((3, 0, 2), 1, (0, 1, 5), (2, 7, "k"), 2)])
def _(n, d, a, b, k):
    j = b.index("k")
    B_ = tuple(k if t == "k" else t for t in b)
    ab = sub(B_, a)
    assert dot(ab, n) == 0 and dot(a, n) != d
    ks = "k" if a[j] == 0 else f"k {'-' if a[j] > 0 else '+'} {abs(a[j])}"
    av = tuple(ks if t == j else ab[t] for t in range(3))
    terms = " + ".join(f"{br(n[t])} \\cdot " + ((f"({ks})" if a[j] else "k") if t == j else br(ab[t])) for t in range(3))
    # the wrong condition: B on the plane
    on = Q(d - sum(n[t] * B_[t] for t in range(3) if t != j), n[j])
    return P(f"$A{vc(*a)}$, $B{vc(*b)}$ цэгийг дайрсан шулуун ${pl(n, d)}$ хавтгайтай параллель. $k$-г олоорой.", f"The line through $A{vc(*a)}$ and $B{vc(*b)}$ is parallel to the plane ${pl(n, d)}$. Find $k$.", f"${k}$",
             [(m(on), "on-plane", ("Энэ үед $B$ цэг хавтгай дээр оршино. Харин $A$ цэг хавтгайн гадна байгаа тул шулуун хавтгайг огтолно.", "Then $B$ is on the plane, but $A$ is not, so the line cuts the plane.")), (m(k - a[j]) if a[j] else m(-k), "component-only", ("Энэ $k$-г орлуулахад скаляр үржвэр $0$ гарахгүй.", "With this $k$ the dot product is not $0$.")), (m(2 * a[j] - k), "sign2", ("Тэмдгийг шалгаарай. Скаляр үржвэр $0$ гарахгүй байна.", "Check the sign. The dot product does not come out as $0$.")), (m(k + 1), "arith")],
             (f"${ov('AB')} = {vc(*av)}$ нормалд перпендикуляр: ${terms} = 0$. $k = {k}$.", f"${ov('AB')} = {vc(*av)}$ is perpendicular to the normal: ${terms} = 0$. $k = {k}$."),
             (f"${ov('AB')}$ вектор хавтгайн нормалтай ямар өнцөг үүсгэх вэ?", f"What angle does ${ov('AB')}$ make with the normal of the plane?"), [dc(ab, n, 0), f"Ne({dot(a, n)}, {d})"])


@F_.kind("figure", 2, [((4, 3, 2), "OEG", (3, 4, -6)), ((2, 3, 6), "OEB", (3, -2, -1)), ((6, 4, 3), "OBG", (2, -3, 4))])
def _(d, tri, n):
    c = opts_(*d)
    assert all(dot(n, c[t]) == 0 for t in tri)
    s = sp.symbols("p q")
    X = [t for t in tri if t != "O"]
    eq = [n[0] * c[t][0] + s[0] * c[t][1] + s[1] * c[t][2] for t in X]
    r = sp.solve(eq, s)
    assert (r[s[0]], r[s[1]]) == n[1:]
    lt = lambda t: f"{n[0]*c[t][0]}" + "".join(f" + {c[t][i]}{x}" for i, x in ((1, "p"), (2, "q")) if c[t][i]) if n[0] * c[t][0] else lc(c[t][1:], "pq")
    return P(f"Зурагт $OA = {d[0]}$, $OC = {d[1]}$, $OD = {d[2]}$ хэмжээтэй тэгш өнцөгт параллелепипед өгөв. $O$, ${X[0]}$, ${X[1]}$ оройг дайрсан хавтгайн тэгшитгэл ${n[0]}x + py + qz = 0$. $(p,\\ q)$ хосыг олоорой.",
             f"The figure shows a rectangular box with $OA = {d[0]}$, $OC = {d[1]}$ and $OD = {d[2]}$. The plane through the vertices $O$, ${X[0]}$ and ${X[1]}$ has the equation ${n[0]}x + py + qz = 0$. Find the pair $(p,\\ q)$.", f"${vc(*n[1:])}$",
             [(f"${vc(-n[1], -n[2])}$", "signs"), (f"${vc(n[2], n[1])}$", "swapped2", ("$p$ ба $q$-ийн байрыг сольжээ.", "$p$ and $q$ are swapped.")), (f"${vc(abs(n[1]), abs(n[2]))}$", "check-sub"), (f"${vc(n[1], -n[2])}$", "check-sub")],
             (f"${X[0]}{vc(*c[X[0]])}$, ${X[1]}{vc(*c[X[1]])}$ цэгийг орлуулбал ${lt(X[0])} = 0$, ${lt(X[1])} = 0$. $(p,\\ q) = {vc(*n[1:])}$.", f"Substituting ${X[0]}{vc(*c[X[0]])}$ and ${X[1]}{vc(*c[X[1]])}$ gives ${lt(X[0])} = 0$ and ${lt(X[1])} = 0$. $(p,\\ q) = {vc(*n[1:])}$."),
             ("Оройнуудын координат тэгшитгэлийг хангана.", "The coordinates of the vertices satisfy the equation."), [dc(n, c[t], 0) for t in tri], fig=obox(*d, fill=tri))


@F_.kind("figure", 3, [((0, 0), (6, 0), (0, 4), (4, 2), (2, Q(1, 2), Q(1, 2))), ((2, 1), (8, 1), (2, 5), (6, 3), (6, Q(-1, 2), Q(-1, 4))), ((1, 6), (5, 6), (1, 2), (3, 0), (4, Q(-1, 2), Q(1, 4)))])
def _(a, b, c, p, k):
    h = lambda t: k[0] + k[1] * (t[0] - a[0]) + k[2] * (t[1] - a[1])
    H = [h(t) for t in (a, b, c)]
    r = h(p)
    assert all(x > 1 for x in (*H, r)) and all(x.is_integer or x.q in (1, 2, 4) for x in map(Q, H))
    f = lambda x: f"{float(x):g}"
    body = [[f"${n}$", f"${f(x)}$"] for n, x in zip("ABC", H)]
    n1 = [f"${n}$" for n in "ABC"]
    dx, dy = b[0] - a[0], c[1] - a[1]
    avg = sum(H) / 3
    wr = [(avg, "average", ("Гурван шонгийн дундаж өндөр $P$ цэг дээрх өндөр биш.", "The mean height of the three poles is not the height above $P$.")), (h((p[0], a[1])), "one-direction", ("Зөвхөн $x$ чиглэлийн өөрчлөлтийг тооцжээ.", "Only the change in the $x$-direction was counted.")), (h((a[0], p[1])), "one-direction2", ("Зөвхөн $y$ чиглэлийн өөрчлөлтийг тооцжээ.", "Only the change in the $y$-direction was counted.")), (2 * k[0] - r, "reversed", ("Өндрийн өөрчлөлтийг эсрэгээр авсан байна.", "The changes in height were taken in the opposite direction."))]
    um, ue = " м", " m"
    return P("Зурагт талбайн төлөвлөгөөг метрээр өгөв. Хавтгай хэлбэртэй саравчийг $A$, $B$, $C$ цэгт босгосон гурван шон тулна. Шонгуудын өндрийг хүснэгтэд өгөв." + table(["Шон", "Өндөр (м)"], body) + "$P$ цэгийн яг дээр саравч газраас хэдэн метр өндөрт байх вэ? Газар тэгш.",
             "The figure is the plan of a yard, in metres. A flat canopy rests on three upright poles at $A$, $B$ and $C$. The table gives the heights of the poles." + table(["Pole", "Height (m)"], body) + "How many metres above the ground is the canopy exactly over the point $P$? The ground is level.", (f"${f(r)}${um}", f"${f(r)}${ue}"),
             [((f"${f(Q(round(float(w[0]), 2)).limit_denominator(100))}${um}", f"${f(Q(round(float(w[0]), 2)).limit_denominator(100))}${ue}"), *w[1:]) for w in wr],
             (f"$A$-аас $B$ хүртэл $x$ нь ${dx}$-аар өөрчлөгдөхөд өндөр ${f(H[1]-H[0])}$-аар, $C$ хүртэл $y$ нь ${dy}$-аар өөрчлөгдөхөд ${f(H[2]-H[0])}$-аар өөрчлөгдөнө. $1$ м тутамд ${f(k[1])}$ ба ${f(k[2])}$. ".replace(f"${dx}$-аар", f"${dx}$ нэгжээр").replace(f"${dy}$-аар", f"${dy}$ нэгжээр").replace("$-аар", "$ метрээр")
              + f"$P$ дээр ${f(H[0])} + {br(k[1], f)} \\cdot {br(p[0]-a[0])} + {br(k[2], f)} \\cdot {br(p[1]-a[1])} = {f(r)}$ м.",
              f"From $A$ to $B$ $x$ changes by ${dx}$ and the height by ${f(H[1]-H[0])}$ m. From $A$ to $C$ $y$ changes by ${dy}$ and the height by ${f(H[2]-H[0])}$ m. That is ${f(k[1])}$ and ${f(k[2])}$ for every $1$ m. Over $P$ it is ${f(H[0])} + {br(k[1], f)} \\cdot {br(p[0]-a[0])} + {br(k[2], f)} \\cdot {br(p[1]-a[1])} = {f(r)}$ m."),
             ("Хавтгайн өндөр $x$ чиглэлд жигд, $y$ чиглэлд бас жигд өөрчлөгдөнө. $z = px + qy + r$ гэж бичиж болно.", "The height of a plane changes evenly in the $x$-direction and evenly in the $y$-direction. It can be written as $z = px + qy + r$."),
             [f"Eq(Rational({Q(H[0]).p},{Q(H[0]).q})+Rational({k[1].p},{k[1].q})*({p[0]-a[0]})+Rational({k[2].p},{k[2].q})*({p[1]-a[1]}), Rational({Q(r).p},{Q(r).q}))"],
             fig=plane(x=(0, 9), y=(0, 7), points=[(*a, "A"), (*b, "B"), (*c, "C"), (*p, "P")]))


@F_.kind("reverse", 3, [((1, 0, 2), (1, 2, -1)), ((0, 3, -1), (2, -1, 3)), ((2, 1, 1), (1, -3, 2))])
def _(a, n):
    b = add(a, mul(2, n))
    M = add(a, n)
    d = dot(n, M)
    x = sp.symbols("x y z")
    e = sp.expand(sum((s - t) ** 2 for s, t in zip(x, b)) - sum((s - t) ** 2 for s, t in zip(x, a)))
    assert sp.expand(e + 4 * (dot(n, x) - d)) == 0
    form = f"{lc((n[0],), 'x')} + by + cz = d"
    return P(f"${pn('A', a)}$ ба ${pn('B', b)}$ цэгээс ижил зайд орших огторгуйн бүх цэг нэг хавтгай үүсгэнэ. Тэр хавтгайн тэгшитгэлийг ${form}$ хэлбэрээр бичээрэй.", f"All the points of space that are equally far from ${pn('A', a)}$ and ${pn('B', b)}$ form a plane. Write its equation in the form ${form}$.", f"${pl(n, d)}$",
             [(f"${pl(n, dot(n, a))}$", "through-a", ("Энэ хавтгай $A$ цэгийг дайрна. $AB$-ийн дундаж цэгийг дайрах ёстой.", "This plane passes through $A$. It has to pass through the midpoint of $AB$.")), (f"${pl(n, dot(n, b))}$", "through-b", ("Энэ хавтгай $B$ цэгийг дайрна. $AB$-ийн дундаж цэгийг дайрах ёстой.", "This plane passes through $B$. It has to pass through the midpoint of $AB$.")), (f"${pl(n, 0 if d else 1)}$", "constant", ("Нормал нь зөв, баруун талын тоо буруу. Дундаж цэгийг орлуулаарай.", "The normal is right but the number on the right is not. Substitute the midpoint.")), (f"${pl((n[0], -n[1], -n[2]), d)}$", "signs")],
             (f"Хавтгай $AB$-д перпендикуляр: ${ov('AB')} = {vc(*mul(2, n))}$ тул ${N_} = {vc(*n)}$. Дундаж цэг ${vc(*M)}$-ийг орлуулбал ${pl(n, d)}$.".replace(f"${vc(*M)}$-ийг", f"${vc(*M)}$ цэгийг").replace("Дундаж цэг $", "$AB$-ийн дунд орших $"), f"The plane is perpendicular to $AB$: ${ov('AB')} = {vc(*mul(2, n))}$, so ${N_} = {vc(*n)}$. Substituting the midpoint ${vc(*M)}$ gives ${pl(n, d)}$."),
             ("Энэ хавтгай $AB$ хэрчмийг хаагуур нь, ямар өнцгөөр огтлох вэ?", "Where, and at what angle, does this plane cut the segment $AB$?"), [dc(n, M, d)] + [f"Eq({'+'.join(f'(({s})-({t}))**2' for s, t in zip(M, a))}, {'+'.join(f'(({s})-({t}))**2' for s, t in zip(M, b))})"])


@F_.kind("reverse", 1, [((2, -3, -6), ("Oxy", "Oxz")), ((-4, 1, -5), ("Oxy", "Oyz")), ((-3, -2, -7), ("Oxy", "Oxz", "Oyz"))])
def _(v, mir):
    ch = {"Oxy": 2, "Oxz": 1, "Oyz": 0}
    r = list(v)
    st = [vc(*v)]
    for k in mir:
        r[ch[k]] = -r[ch[k]]
        st.append(vc(*r))
    first = tuple(-x if i == 2 else x for i, x in enumerate(v))
    keep = tuple(-x if i not in [ch[k] for k in mir] else x for i, x in enumerate(v))
    if keep == v:
        keep = tuple(abs(x) for x in v)
    ms, me = (", ".join(f"${k}$" for k in mir[:-1]) + f" {a} ${mir[-1]}$" for a in ("ба", "and"))
    ax = {0: "x", 1: "y", 2: "z"}
    w = [(first, "one-mirror", ("Зөвхөн эхний толины ойлтыг тооцжээ.", "Only the reflection in the first mirror was counted.")), (keep, "wrong-components", ("Толин дээр оршихгүй тэнхлэгийн координат тэмдгээ солино.", "The component that changes sign is the one along the axis that does not lie in the mirror.")), (v, "no-change", ("Энэ бол анхны чиглэл.", "That is the direction before the reflections.")), (tuple(-x for x in first), "wrong-components", ("Толин дээр оршихгүй тэнхлэгийн координат тэмдгээ солино.", "The component that changes sign is the one along the axis that does not lie in the mirror."))]
    return P(f"Хавтгай толинууд {ms} координатын хавтгайд байрлана. ${vc(*v)}$ чиглэлтэй гэрлийн туяа толь бүрээс дарааллаар нь нэг удаа ойв. Сүүлчийн ойлтын дараах чиглэлийн векторыг бичээрэй. Урт нь өөрчлөгдөхгүй гэж үзээрэй.",
             f"Flat mirrors lie in the coordinate planes {me}. A ray of light with direction ${vc(*v)}$ is reflected once from each of them, in this order. Write its direction vector after the last reflection, keeping the length of the vector the same.", f"${vc(*r)}$",
             [(f"${vc(*x)}$", *t) for x, *t in w if tuple(x) != tuple(r)], (f"$Oxy$ толинд ойход зөвхөн $z$, $Oxz$ толинд $y$, $Oyz$ толинд $x$ координат тэмдгээ солино: ${' \\to '.join(st)}$.", f"The mirror $Oxy$ changes only the sign of $z$, $Oxz$ that of $y$ and $Oyz$ that of $x$: ${' \\to '.join(st)}$."),
             ("Шалнаас үсэрсэн бөмбөгний хурдны ямар координат тэмдгээ солих вэ?", "When a ball bounces off the floor, what component of its velocity changes sign?"), [f"Eq({'+'.join(f'({t})**2' for t in v)}, {'+'.join(f'({t})**2' for t in r)})"] + [f"Eq(({v[i]})*{-1 if i in [ch[k] for k in mir] else 1}, {r[i]})" for i in range(3)])


# === G: nearest points, distances and angles ==============================
G = Part("G", 3, ("Хамгийн ойр цэг, зай ба өнцөг", "Nearest points, distances and angles"),
         ("Хавтгай руу хамгийн дөт зам нормалын дагуу явна.", "The shortest way to a plane runs along its normal."),
         ("Нормалын дагуу явж хавтгай хүртэлх зай, хамгийн ойр цэг, хавтгай хоорондын өнцгийг олно.", "Move along the normal to find distances to planes, nearest points and angles between planes."),
         ("$P$ цэгээс хавтгайд хүрэх хамгийн ойр цэг нь $P$-ээс $t{n}$ шилжсэн цэг. $t$-г хавтгайн тэгшитгэлд орлуулж олно, зай нь $|t| \\cdot |{n}|$. Хоёр хавтгайн хоорондох өнцөг нормалуудынх нь хоорондох өнцөгтэй тэнцүү, эсвэл түүнийг $180^\\circ$ хүртэл гүйцээнэ. $90^\\circ$-аас ихгүйг нь авна.".replace("{n}", N_),
          "The point of a plane nearest to $P$ is reached from $P$ by a move $t{n}$. Find $t$ from the equation of the plane. The distance is $|t| \\cdot |{n}|$. The angle between two planes is the angle between their normals or its supplement to $180^\\circ$, whichever is at most $90^\\circ$.".replace("{n}", N_)))


@G.kind("reverse", 2, [((2, -1, 2),), ((1, 3, -2),), ((3, -4, 1),)])
def _(h):
    d = dot(h, h)
    form = f"{lc((h[0],), 'x')} + by + cz = d"
    ln = nr(h)
    return P(f"Хавтгайн координатын эхэд хамгийн ойр цэг нь $H{vc(*h)}$. Хавтгайн тэгшитгэлийг ${form}$ хэлбэрээр бичээрэй.", f"The point of a plane nearest to the origin is $H{vc(*h)}$. Write the equation of the plane in the form ${form}$.", f"${pl(h, d)}$",
             [(f"${pl(h, 0)}$", "through-origin", ("Энэ хавтгай координатын эхийг дайрна, $H$ цэгийг дайрахгүй.", "This plane passes through the origin and not through $H$.")), (f"${pl(h, ln)}$", "length", ("Баруун талд $|{oh}|$ биш, $H$ цэгийг орлуулахад гарах тоо байна.".replace("{oh}", ov("OH")), "The number on the right is not $|{oh}|$ but what you get by substituting $H$.".replace("{oh}", ov("OH")))), (f"${pl(h, sum(h))}$", "sum", ("Баруун талын тоог $H$ цэгийг тэгшитгэлд орлуулж олоорой.", "Find the number on the right by substituting $H$ into the equation.")), (f"${pl((h[0], -h[1], -h[2]), d)}$", "signs")],
             (f"Хамгийн дөт хэрчим хавтгайд перпендикуляр тул ${N_} = {ov('OH')} = {vc(*h)}$. $H$-г орлуулбал $d = {dots(h, h)} = {d}$. Хавтгай ${pl(h, d)}$.", f"The shortest segment is perpendicular to the plane, so ${N_} = {ov('OH')} = {vc(*h)}$. Substituting $H$ gives $d = {dots(h, h)} = {d}$. The plane is ${pl(h, d)}$."),
             ("$OH$ хэрчим хавтгайтай ямар өнцөг үүсгэх вэ?", "What angle does the segment $OH$ make with the plane?"), [dc(h, h, d)])


@G.kind("multi-step", 3, [((1, 2, 2), 18), ((2, 3, 6), 49), ((1, 1, 4), 36)])
def _(n, d):
    n2 = dot(n, n)
    t = d // n2
    r = Q(d * d, n2)
    assert r == dot(mul(t, n), mul(t, n))
    i = [Q(d, x) for x in n]
    return P(f"$x$, $y$, $z$ бодит тоонуудын хувьд ${pl(n, d)}$. $x^2 + y^2 + z^2$ илэрхийллийн хамгийн бага утгыг олоорой.", f"The real numbers $x$, $y$ and $z$ satisfy ${pl(n, d)}$. Find the least value of $x^2 + y^2 + z^2$.", f"${r}$",
             [(m(sp.sqrt(r)) if sp.sqrt(r) != r else m(r * 2), "length-only", ("Энэ бол зай. Бодлогод зайн квадратыг асуусан.", "That is the distance. The question asks for its square.")), (m(min(i) ** 2), "on-axis", ("Энэ бол тэнхлэг дээрх цэгийн утга. Хавтгайд үүнээс ойр цэг бий.", "That is the value at a point on an axis. The plane has a nearer point.")), (m(3 * Q(d, sum(n)) ** 2), "all-equal", ("$x = y = z$ гэж үзжээ. Энэ нь хамгийн ойр цэг биш.", "This takes $x = y = z$, which is not the nearest point.")), (m(d), "constant", ("Энэ бол хавтгайн тэгшитгэлийн баруун талын тоо.", "That is the number on the right of the equation."))],
             (f"$x^2 + y^2 + z^2$ нь координатын эхээс хавтгайн цэг хүртэлх зайн квадрат. Хамгийн ойр цэг ${'t' + vc(*n)}$ хэлбэртэй: ${n2}t = {d}$, $t = {t}$. Цэг ${vc(*mul(t, n))}$, утга нь ${r}$.", f"$x^2 + y^2 + z^2$ is the square of the distance from the origin to a point of the plane. The nearest point has the form ${'t' + vc(*n)}$: ${n2}t = {d}$, $t = {t}$. It is ${vc(*mul(t, n))}$, and the value is ${r}$."),
             ("$x^2 + y^2 + z^2$ геометрийн ямар утгатай вэ?", "What does $x^2 + y^2 + z^2$ measure?"), [dc(n, mul(t, n), d), dc(mul(t, n), mul(t, n), r), f"Eq(Rational({d}**2, {n2}), {r})"])


@G.kind("modelling", 3, [((1, 2, 9), (1, 1, -3), 2, (1, 1, 4)), ((0, 5, 8), (2, -1, -2), 3, (-1, 2, 5)), ((6, 1, 10), (-1, 2, -2), 4, (2, 1, 6))])
def _(p, l, t, n):
    s = add(p, mul(t, l))
    d = dot(n, s)
    assert dot(n, p) > d and dot(n, l) < 0 and l[2] < 0
    t0 = Q(-p[2], l[2])
    g = tuple(Q(a) + t0 * b for a, b in zip(p, l))
    k = dot(n, l)
    return P(f"Уулын энгэрийг ${pl(n, d)}$ хавтгай гэж үзнэ ($z$ дээш чиглэл). ${pn('P', p)}$ цэгт дрон байна. Нарны туяа ${vc(*l)}$ вектортой параллель, доош тусна. Дроны энгэр дээрх сүүдрийн цэгийн координатыг олоорой.", f"A hillside is taken as the plane ${pl(n, d)}$, where $z$ points up. A drone is at the point ${pn('P', p)}$. The sun's rays go down, parallel to the vector ${vc(*l)}$. Find the coordinates of the drone's shadow on the hillside.", f"${vc(*s)}$",
             [(f"${vc(*g)}$", "level-ground", ("Энэ бол $z = 0$ хавтгай дээрх сүүдэр. Энгэр налуу байна.", "That is the shadow on the plane $z = 0$, but the hillside slopes.")), (f"${vc(*add(p, l))}$", "one-step", ("Нэг л алхам явжээ. Энэ цэг энгэрийн тэгшитгэлийг хангахгүй.", "That is only one step along the ray. The point does not satisfy the equation of the hillside.")), (f"${vc(*sub(p, mul(t, l)))}$", "wrong-way", ("Туяаны эсрэг явжээ.", "This goes against the ray.")), (f"${vc(*mul(t, l))}$", "vector-only", ("Энэ бол дроноос сүүдэр хүртэлх вектор. $P$ цэгийн координат дээр нэмээрэй.", "That is the vector from the drone to its shadow. Add it to the coordinates of $P$."))],
             (f"Туяаны дагуу $t$ алхам явбал $P + t{vc(*l)}$. Хавтгайд орлуулбал ${dot(n, p)} {'-' if k < 0 else '+'} {abs(k)}t = {d}$, $t = {t}$. Сүүдэр ${vc(*s)}$.", f"After $t$ steps along the ray you are at $P + t{vc(*l)}$. Substituting into the plane gives ${dot(n, p)} {'-' if k < 0 else '+'} {abs(k)}t = {d}$, so $t = {t}$. The shadow is ${vc(*s)}$."),
             ("Дроноос туяаны дагуу хэдэн алхам яваад энгэрт хүрэх вэ?", "How many steps along the ray lead from the drone to the hillside?"), [dc(n, s, d)] + rows(p, mul(t, l), s))


@G.kind("compare", 3, [((2, -1, 2), 4, [(3, 0, 2), (1, 4, 0), (0, 1, 6), (5, 2, 1)]), ((1, 2, -2), 5, [(-6, 1, 2), (4, 3, 1), (0, 0, 1), (9, 1, -1)]), ((3, 1, 1), 7, [(1, 2, 9), (4, 1, 3), (2, 0, 8), (-2, 1, 2)])])
def _(n, d, ps):
    v = [dot(n, p) - d for p in ps]
    best = max(range(4), key=lambda i: abs(v[i]))
    assert sorted(map(abs, v))[-1] > sorted(map(abs, v))[-2]
    body = [[f"${i+1}$", f"${vc(*p)}$"] for i, p in enumerate(ps)]
    li = ", ".join(f"${i+1}$: ${abs(t)}$" for i, t in enumerate(v))
    f = ("Энэ цэгээс хавтгай хүртэлх зай хамгийн их биш. Зүүн талын утга ба $d$-ийн ялгаврын абсолют утгыг жишээрэй.", "This point is not the farthest from the plane. Compare the absolute values of the left-hand side minus $d$.")
    return P(f"$A$, $B$, $C$ нь ${pl(n, d)}$ хавтгайн нэг шулуун дээр оршихгүй гурван цэг. $D$ оройг хүснэгтийн дөрвөн цэгт ээлжлэн байрлуулав. $ABCD$ пирамидын эзэлхүүн хамгийн их байх цэгийн дугаарыг бичээрэй." + table(["№", "$D$"], body), f"$A$, $B$ and $C$ are three points of the plane ${pl(n, d)}$ that are not on one line. The vertex $D$ is placed at each of the four points in the table in turn. Write the number of the point that gives the pyramid $ABCD$ the greatest volume." + table(["No.", "$D$"], body), f"${best+1}$",
             [(f"${i+1}$", "not-farthest", f) for i in range(4) if i != best], (f"Суурь нь өөрчлөгдөхгүй тул эзэлхүүн $D$-ээс хавтгай хүртэлх зайгаас хамаарна. Энэ зай $|{lc(n, 'xyz')} {'-' if d > 0 else '+'} {abs(d)}|$ утгатай шууд пропорционал. Утгууд нь {li}. Хамгийн их нь ${best+1}$ дугаартай цэгт.", f"The base does not change, so the volume depends on the distance from $D$ to the plane. That distance is proportional to $|{lc(n, 'xyz')} {'-' if d > 0 else '+'} {abs(d)}|$. The values are {li}. The greatest belongs to number ${best+1}$."),
             ("Дөрвөн пирамид нэг суурьтай. Эзэлхүүн юунаас хамаарах вэ?", "The four pyramids share one base. What does the volume depend on?"), [dc(n, p, t + d) for p, t in zip(ps, v)] + [f"{abs(v[best])} > {abs(t)}" for i, t in enumerate(v) if i != best])


@G.kind("find-the-mistake", 2, [((1, -1, 0), 3, (0, 1, 1), 1, 120, 60), ((1, -1, 0), 2, (0, 1, 0), 5, 135, 45), ((1, 1, 0), 4, (-2, -1, 1), 3, 150, 30)])
def _(n, d, u, e, w, r):
    c = Q(dot(n, u)) / (nr(n) * nr(u))
    assert sp.simplify(c - sp.cos(sp.rad(w))) == 0 and w + r == 180
    return P(f"Тэмүүлэн ${pl(n, d)}$ ба ${pl(u, e)}$ хавтгайн нормалуудаар $\\cos\\theta = {ex(sp.radsimp(c))}$ гэж зөв олоод, хавтгай хоорондын өнцгийг ${w}^\\circ$ гэж бичжээ. Хавтгай хоорондын өнцгийг $90^\\circ$-аас ихгүй байхаар авдгийг мартсан байна. Зөв өнцөг хэдэн градус вэ?",
             f"From the normals of the planes ${pl(n, d)}$ and ${pl(u, e)}$ Temuulen correctly found $\\cos\\theta = {ex(sp.radsimp(c))}$ and wrote ${w}^\\circ$ as the angle between the planes. He forgot that the angle between two planes is taken to be at most $90^\\circ$. How many degrees is the correct angle?", f"${r}^\\circ$",
             [(f"${w}^\\circ$", "same-mistake", ("Энэ бол Тэмүүлэнгийн олсон, нормалууд хоорондын өнцөг.", "That is Temuulen's angle, the one between the normals.")), *([(f"${w-90}^\\circ$", "line-plane", ("$90^\\circ$-ыг хасах биш, $180^\\circ$ хүртэл гүйцээх өнцгийг авна.", "Do not subtract $90^\\circ$. Take the angle that completes it to $180^\\circ$."))] if w - 90 != r else [("$30^\\circ$", "cos-value", ("$\\cos 30^\\circ = \\frac{\\sqrt{3}}{2}$ тул энэ өнцөг тохирохгүй.", "$\\cos 30^\\circ = \\frac{\\sqrt{3}}{2}$, so this angle does not fit."))]), ("$90^\\circ$", "not-right", ("Скаляр үржвэр $0$ биш тул хавтгайнууд перпендикуляр биш.", "The dot product is not $0$, so the planes are not perpendicular.")), (f"${360-w}^\\circ$", "arith")],
             (f"Нэг нормалын чиглэлийг эсрэгээр солиход хавтгай хэвээр үлдэж, өнцөг $180^\\circ - {w}^\\circ = {r}^\\circ$ болно.", f"Reversing one normal leaves its plane the same, and the angle becomes $180^\\circ - {w}^\\circ = {r}^\\circ$."),
             ("Нормалын чиглэлийг эсрэгээр авбал өнцөг яаж өөрчлөгдөх вэ?", "What happens to the angle when one normal is reversed?"), [dc(n, u, dot(n, u)), f"Eq(cos({r}*pi/180), ({abs(dot(n, u))})/(sqrt({dot(n, n)})*sqrt({dot(u, u)})))"])


@G.kind("multi-step", 3, [((1, 2, -1), 5, (2, 1, 2), 14, 3), ((1, 1, 1), 13, (2, 3, 6), 46, 12), ((3, 1, 0), 10, (1, -2, 2), -17, 8)])
def _(c, R, n, d, r):
    ln = int(nr(n))
    t = Q(d - dot(n, c), dot(n, n))
    h = abs(t) * ln
    assert h == abs(Q(d - dot(n, c), ln)) and h * h + r * r == R * R
    f = add(c, mul(t, n))
    assert dot(n, f) == d
    return P(f"Төв нь ${pn('C', c)}$, радиус нь ${R}$ бөмбөрцгийг ${pl(n, d)}$ хавтгай тойргоор огтолно. Энэ тойргийн радиусыг олоорой.", f"The sphere with centre ${pn('C', c)}$ and radius ${R}$ is cut by the plane ${pl(n, d)}$ in a circle. Find the radius of this circle.", f"${r}$",
             [(m(h), "distance", ("Энэ бол төвөөс хавтгай хүртэлх зай.", "That is the distance from the centre to the plane.")), (f"${ex(R - h)}$", "subtracted", ("Уртуудыг шууд хасахгүй, Пифагорын теорем хэрэглэнэ.", "The lengths are not simply subtracted. Use the Pythagorean theorem.")), (f"${r*r}$", "no-root"), (m(sp.sqrt(R * R + h * h)), "plus", ("Бөмбөрцгийн радиус нь гипотенуз.", "The radius of the sphere is the hypotenuse."))],
             (f"Төвөөс $t{vc(*n)}$ шилжинэ: ${dot(n, c)} + {dot(n, n)}t = {d}$, $t = {ex(t)}$. Зай нь ${ex(abs(t))} \\cdot {ln} = {ex(h)}$. Радиус $\\sqrt{{{R}^2 - {ex(h)}^2}} = {r}$.", f"Move $t{vc(*n)}$ from the centre: ${dot(n, c)} + {dot(n, n)}t = {d}$, $t = {ex(t)}$. The distance is ${ex(abs(t))} \\cdot {ln} = {ex(h)}$. The radius is $\\sqrt{{{R}^2 - {ex(h)}^2}} = {r}$."),
             ("Төвөөс хавтгайд перпендикуляр буулгаад тэгш өнцөгт гурвалжин хараарай.", "Drop the perpendicular from the centre to the plane and look for a right triangle."), [f"Eq({R}**2, Rational({h.p},{h.q})**2+{r}**2)", f"Eq(Abs({dot(n, c)}-({d}))/{ln}, Rational({h.p},{h.q}))"])


# === H: solids with vectors ===============================================
H = Part("H", 3, ("Биетийг вектороор хэмжих", "Measuring solids with vectors"),
         ("Биетийг тохиромжтой байрлуулах нь тооцооны хагасыг хэмнэнэ.", "Placing the solid well saves half of the work."),
         ("Параллелепипед, пирамид, хавтгайн холимог бодлогыг векторын аргаар бодно.", "Solve mixed problems about boxes, pyramids and planes with vectors."),
         ("Нэг оройг координатын эхэд авч, ирмэгүүдийг тэнхлэгийн дагуу байрлуулна. Ирмэгүүд перпендикуляр биш бол нэг оройгоос гарсан гурван векторын урт ба скаляр үржвэрүүдээр бодно.",
          "Put one vertex at the origin and the edges along the axes. When the edges are not perpendicular, work with the lengths and the dot products of three vectors from one vertex."))


@H.kind("reverse", 3, [((3, 2, 5), (1, 4)), ((5, 3, 10), (1, 9)), ((4, 6, 13), (4, 9))])
def _(d, r):
    a, b, h = d
    c = corners(*d)
    for t in r:
        k = (a, b, t)
        assert dot(sub(c["A"], k), sub(c["b"], k)) == 0
    assert r[0] + r[1] == h and r[0] * r[1] == b * b
    lab = {("A", "B"): a, ("B", "C"): b, ("D", "d"): h}
    big = (4, 3, 6)
    P3 = corners(*big)
    ans = f"${r[0]}$, ${r[1]}$"
    return P(f"Зурагт $AB = {a}$, $BC = {b}$, $CC_1 = {h}$ хэмжээтэй $ABCDA_1B_1C_1D_1$ тэгш өнцөгт параллелепипед өгөв. $CC_1$ ирмэг дээрх $K$ цэгийн хувьд $\\angle AKB_1 = 90^\\circ$. $CK$ хэрчмийн уртын боломжит бүх утгыг олоорой. Зураг масштабгүй.", f"The figure shows the rectangular box $ABCDA_1B_1C_1D_1$ with $AB = {a}$, $BC = {b}$ and $CC_1 = {h}$. The point $K$ on the edge $CC_1$ satisfies $\\angle AKB_1 = 90^\\circ$. Find all possible lengths of $CK$. The figure is not to scale.", ans,
             [(f"${r[0]}$", "missing"), (f"${ex(Q(h, 2))}$", "middle", ("$K$ дундаж цэг гэж хаана ч хэлээгүй. Скаляр үржвэрийг $0$-тэй тэнцүүлээрэй.", "Nothing says that $K$ is the midpoint. Set the dot product equal to $0$.")), (f"${ex(Q(b * b, h))}$", "linear", ("Квадрат гишүүнийг орхижээ. Скаляр үржвэрийг дахин бичээрэй.", "The square term was lost. Write the dot product again."))],
             (f"$CK = t$ гэвэл ${ov('KA')} = ({-a},\\ {-b},\\ -t)$, ${ov('KB_1')} = (0,\\ {-b},\\ {h} - t)$. ${b*b} - t({h} - t) = 0$, $t^2 - {h}t + {b*b} = 0$. $t = {r[0]}$ эсвэл $t = {r[1]}$.", f"Let $CK = t$. Then ${ov('KA')} = ({-a},\\ {-b},\\ -t)$ and ${ov('KB_1')} = (0,\\ {-b},\\ {h} - t)$. ${b*b} - t({h} - t) = 0$, that is $t^2 - {h}t + {b*b} = 0$. $t = {r[0]}$ or $t = {r[1]}$."),
             ("$CK = t$ гэж аваад $K$ цэгээс гарсан хоёр векторыг бичээрэй.", "Let $CK = t$ and write the two vectors that start at $K$."), [f"Eq({b}**2-{t}*({h}-{t}), 0)" for t in r],
             fig=bx(*big, more={"K": (4, 3, 3.9)}, letters="ABCDabcdK", labels=lab, extra=[seg("A", "K", color="accent"), seg("K", "b", color="accent")]))


@H.kind("reverse", 3, [(2, 20, Q(1, 3)), (4, 72, Q(1, 4)), (2, 6, Q(-1, 4))])
def _(e, d2, k):
    assert 3 * e * e + 6 * e * e * k == d2 and k > Q(-1, 2)
    # the solid itself, from its three vectors
    c = float(k)
    s = math.sqrt(1 - c * c)
    y = (c - c * c) / s
    z = math.sqrt(1 - c * c - y * y)
    u, v, w = (1, 0, 0), (c, s, 0), (c, y, z)
    g = add(u, v, w)
    assert abs(dot(g, g) * e * e - d2) < 1e-9
    P3 = {}
    for n, t in {"A": (0, 0, 0), "B": u, "C": add(u, v), "D": v}.items():
        P3[n], P3[n.lower()] = mul(5, t), mul(5, add(t, w))
    D_ = ex(sp.sqrt(d2))
    return P(f"Зургийн $ABCDA_1B_1C_1D_1$ параллелепипедийн бүх ирмэг ${e}$ урттай, $\\angle BAD = \\angle BAA_1 = \\angle DAA_1 = \\theta$. $AC_1 = {D_}$ бол $\\cos\\theta$-г олоорой.", f"All edges of the parallelepiped $ABCDA_1B_1C_1D_1$ in the figure are ${e}$ long, and $\\angle BAD = \\angle BAA_1 = \\angle DAA_1 = \\theta$. $AC_1 = {D_}$. Find $\\cos\\theta$.", m(k),
             [(m(2 * k), "half-products", ("Нийлбэрийн квадратад скаляр үржвэр бүр хоёр удаа орно.", "Each dot product appears twice in the square of the sum.")), (m(-k), "supplement"), (m(Q(d2, 3 * e * e)), "no-products", ("Скаляр үржвэрүүдийг орхижээ.", "The dot products were left out.")), (m(3 * k), "one-product", ("Скаляр үржвэрүүдийн хос гурав байна, нэг биш.", "There are three pairs of dot products, not one."))],
             (f"$A$-аас гарсан гурван ирмэгийн векторыг ${VA}$, ${VB}$, ${VC}$ гэвэл ${ov('AC_1')} = {VA} + {VB} + {VC}$. $AC_1^2 = 3 \\cdot {e}^2 + 2 \\cdot 3 \\cdot {e}^2\\cos\\theta$. ${3*e*e} + {6*e*e}\\cos\\theta = {d2}$, $\\cos\\theta = {ex(k)}$.", f"Let ${VA}$, ${VB}$, ${VC}$ be the three edge vectors that start at $A$. Then ${ov('AC_1')} = {VA} + {VB} + {VC}$. $AC_1^2 = 3 \\cdot {e}^2 + 2 \\cdot 3 \\cdot {e}^2\\cos\\theta$. ${3*e*e} + {6*e*e}\\cos\\theta = {d2}$, so $\\cos\\theta = {ex(k)}$."),
             (f"$AC_1$-ийн квадратыг ${ov('AC_1')} \\cdot {ov('AC_1')}$ гэж бичээд хаалт нээгээрэй.", f"Write the square of $AC_1$ as ${ov('AC_1')} \\cdot {ov('AC_1')}$ and open the brackets."), [f"Eq(3*{e}**2+6*{e}**2*Rational({k.p},{k.q}), {d2})"], fig=bx(0, 0, 0, p3=P3, extra=[seg("A", "c", dashed=True, color="accent")]))


@H.kind("figure", 3, [("AM", "DK", ("BC", "AB"), Q(1, 6)), ("AM", "DM", ("BC", "BC"), Q(1, 3)), ("CK", "AD", ("AB", None), sp.sqrt(3) / 6)])
def _(p, q, mids, r):
    # b, c, d = the edges from A, length 2, dot products 2
    ed = {"A": (0, 0, 0), "B": (1, 0, 0), "C": (0, 1, 0), "D": (0, 0, 1)}
    ed["K"], ed["M"] = (Q(1, 2), 0, 0), (Q(1, 2), Q(1, 2), 0)
    Gm = sp.Matrix([[4, 2, 2], [2, 4, 2], [2, 2, 4]])
    f = lambda u, v: (sp.Matrix([u]) * Gm * sp.Matrix(v))[0]
    u, v = sub(ed[p[1]], ed[p[0]]), sub(ed[q[1]], ed[q[0]])
    k = f(u, v)
    lu, lv = sp.sqrt(f(u, u)), sp.sqrt(f(v, v))
    assert sp.simplify(abs(k) / (lu * lv) - r) == 0
    s3 = math.sqrt(3)
    R = {"A": (0, 0, 0), "B": (2, 0, 0), "C": (1, s3, 0), "D": (1, s3 / 3, math.sqrt(8 / 3))}
    R["K"], R["M"] = (1, 0, 0), (1.5, s3 / 2, 0)
    uu, vv = sub(R[p[1]], R[p[0]]), sub(R[q[1]], R[q[0]])
    assert abs(abs(dot(uu, vv)) / math.sqrt(dot(uu, uu) * dot(vv, vv)) - float(r)) < 1e-9
    use = [x for x in "KM" if x in p + q]
    md = {"K": "AB", "M": "BC"}
    mm = " ".join(f"${x}$ нь ${md[x]}$ ирмэгийн дундаж цэг." for x in use)
    me = " ".join(f"${x}$ is the midpoint of the edge ${md[x]}$." for x in use)
    e3 = lambda t: lc(t, ABC3)
    co, si = math.cos(math.radians(38)), math.sin(math.radians(38))
    P3 = {x: tuple(float(4 * t) for t in (R[x][0] * co + R[x][1] * si, R[x][1] * co - R[x][0] * si, R[x][2])) for x in [*"ABCD", *use]}
    col = [seg(*p, color="accent"), seg(*q, color="accent")]
    return P(f"Зургийн $ABCD$ пирамидын бүх ирмэг $2$ урттай. {mm} ${p}$ ба ${q}$ шулууны хоорондох хурц өнцгийн косинусыг олоорой. Хариунд язгуур гарвал хуваарьт бүү үлдээгээрэй.", f"All edges of the pyramid $ABCD$ in the figure are $2$ long. {me} Find the cosine of the acute angle between the lines ${p}$ and ${q}$. If a root appears, do not leave it in the denominator.", m(r),
             [(m(abs(k)), "no-lengths", ("Энэ бол скаляр үржвэрийн абсолют утга. Уртуудын үржвэрт хуваах үлджээ.", "That is the absolute value of the dot product. It still has to be divided by the lengths.")), ("$0$", "looks-right", ("Зураг перпендикуляр мэт харагдаж болно. Скаляр үржвэрийг бодож шалгаарай.", "They may look perpendicular in the picture. Work out the dot product.")), (m(abs(k) / 4), "edge-lengths", ("Медианы урт $2$ биш, $\\sqrt{3}$ байна.", "A median is not $2$ but $\\sqrt{3}$ long.")), (m(2 * r), "arith")],
             (f"${VA} = {ov('AB')}$, ${VB} = {ov('AC')}$, ${VC} = {ov('AD')}$ гэвэл дурын хоёрынх нь скаляр үржвэр $2 \\cdot 2 \\cdot \\cos 60^\\circ = 2$. ${ov(p)} = {e3(u)}$, ${ov(q)} = {e3(v)}$. Тэдгээрийн скаляр үржвэр ${ex(k)}$, уртууд ${ex(lu)}$ ба ${ex(lv)}$. Косинус ${ex(r)}$.", f"Let ${VA} = {ov('AB')}$, ${VB} = {ov('AC')}$, ${VC} = {ov('AD')}$. The dot product of any two of them is $2 \\cdot 2 \\cdot \\cos 60^\\circ = 2$. ${ov(p)} = {e3(u)}$, ${ov(q)} = {e3(v)}$. Their dot product is ${ex(k)}$ and their lengths are ${ex(lu)}$ and ${ex(lv)}$. The cosine is ${ex(r)}$."),
             ("Хоёр векторыг $A$ оройгоос гарсан гурван ирмэгээр илэрхийлээрэй.", "Write both vectors with the three edges that start at $A$."), [f"Eq(Abs({ex(k) if Q(k).q == 1 else f'Rational({Q(k).p},{Q(k).q})'})/({sp.sstr(lu)}*{sp.sstr(lv)}), {sp.sstr(r)})"], fig=poly3_fig(P3, ("ABC", "ABD", "BCD", "ACD"), letters=[*"ABCD", *use], extra=col))


@H.kind("figure", 3, [(2, (1, 1, 1), 3), (3, (1, 1, 1), 4), (3, (1, 1, 2), 5)])
def _(n, k, d):
    pts = [p for p in itertools.product(range(n + 1), repeat=3) if dot(k, p) == d]
    lay = [sum(1 for p in pts if p[2] == z) for z in range(n + 1)]
    r = len(pts)
    ls = ", ".join(f"$z = {z}$: ${c}$" for z, c in enumerate(lay))
    tri = (d + 1) * (d + 2) // 2
    return P(f"Зурагт ирмэг нь ${n}$ урттай кубыг $1$ ирмэгтэй кубууд болгон хуваажээ. Том кубын нэг орой координатын эхэд, гурван ирмэг нь тэнхлэгүүдийн эерэг хагас дээр оршино. Дотоод цэгүүдийг оролцуулаад жижиг кубуудын бүх оройгоос хэд нь ${pl(k, d)}$ хавтгайд орших вэ?", f"The figure shows a cube with edge ${n}$ divided into cubes with edge $1$. One vertex of the large cube is at the origin and three of its edges lie on the positive halves of the axes. How many of all the vertices of the small cubes, those inside included, lie on the plane ${pl(k, d)}$?", f"${r}$",
             [(f"${tri}$", "outside", ("Кубын гадна гарсан цэгүүдийг бас тоолжээ, эсвэл коэффициентийг анзаараагүй байна.", "This also counts points outside the cube, or misses a coefficient.")), (f"${r - lay[1]}$", "layer-lost", ("Нэг давхаргыг алгасжээ.", "One layer was skipped.")), (f"${r + 1}$", "count"), (f"${r - 1}$", "count")],
             (f"Давхарга бүрээр тоолъё. {ls}. Нийт ${r}$.", f"Count layer by layer. {ls}. Altogether ${r}$."), ("$z$-ийн утга бүрд $x$, $y$-ийн боломжит хосуудыг тоолоорой.", "For every value of $z$ count the possible pairs of $x$ and $y$."), [f"Eq({'+'.join(map(str, lay))}, {r})"] + [dc(k, p, d) for p in pts], fig=cubes([[n] * n for _ in range(n)]))


@H.kind("figure", 3, [((4, 3, 2), (2, -1, 3)), ((5, 3, 2), (1, 2, -4)), ((2, 4, 3), (-3, 1, 2))])
def _(d, n):
    c = opts_(*d)
    v = {k: dot(n, p) for k, p in c.items()}
    hi, lo = max(v.values()), min(v.values())
    H1, L1 = (next(k for k in v if v[k] == t) for t in (hi, lo))
    r = hi - lo + 1
    return P(f"Зурагт $OA = {d[0]}$, $OC = {d[1]}$, $OD = {d[2]}$ хэмжээтэй тэгш өнцөгт параллелепипед өгөв. ${lc(n, 'xyz')} = d$ хавтгай параллелепипедтэй ядаж нэг ерөнхий цэгтэй байх бүхэл $d$ тоо хэд байх вэ?", f"The figure shows a rectangular box with $OA = {d[0]}$, $OC = {d[1]}$ and $OD = {d[2]}$. For how many integers $d$ does the plane ${lc(n, 'xyz')} = d$ have at least one point in common with the box?", f"${r}$",
             [(f"${r-1}$", "fence-post", ("Захын хоёр утгыг хоёуланг нь тоолоорой.", "Count both of the end values.")), (f"${v['F'] + 1}$" if v["F"] > 0 else f"${hi+1}$", "far-corner", ("Зүүн талын хамгийн их, хамгийн бага утга заавал $O$ ба $F$ оройд гарахгүй. Коэффициентийн тэмдгийг хараарай.", "The greatest and the least value of the left-hand side need not be at $O$ and $F$. Look at the signs of the coefficients.")), (f"${hi+1}$", "negatives-lost", ("$d$ сөрөг байж болно.", "$d$ may be negative.")), (f"${r+1}$", "count")],
             (f"Параллелепипед дээр ${lc(n, 'xyz')}$ илэрхийлэл хамгийн их утга ${hi}$-ийг ${H1}$ оройд, хамгийн бага утга ${lo}$-ийг ${L1}$ оройд авна. Завсрын бүх утга бас гарна. Бүхэл тоо ${hi} - {br(lo)} + 1 = {r}$ ширхэг.".replace(f"утга ${hi}$-ийг", f"утга болох ${hi}$ тоог").replace(f"утга ${lo}$-ийг", f"утга болох ${lo}$ тоог"), f"On the box the expression ${lc(n, 'xyz')}$ has its greatest value ${hi}$ at the vertex ${H1}$ and its least value ${lo}$ at the vertex ${L1}$, and it takes every value between them. That makes ${hi} - {br(lo)} + 1 = {r}$ integers."),
             ("Зүүн талын илэрхийлэл параллелепипедийн аль оройд хамгийн их, аль оройд хамгийн бага вэ?", "At what vertices of the box is the left-hand side greatest and least?"), [dc(n, c[H1], hi), dc(n, c[L1], lo), f"Eq({hi}-({lo})+1, {r})"] + [f"{t} <= {hi}" for t in v.values()], fig=obox(*d))


# === Challenge ============================================================
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Тооцоолохоосоо өмнө санаагаа олоорой. Бодлого бүр богино бодолттой.", "Look for the idea before you calculate. Each problem has a short solution."),
         ("Огторгуйн векторын санаануудыг хослуулж, шинэ нөхцөлд хэрэглэнэ.", "Combine the ideas about vectors in space in situations that are new."),
         ("Тэгш хэм, тэнхлэгүүд дээрх проекц (сүүдэр), уртын квадрат, нормал вектор дөрвийн аль нь энд ажиллахыг бодоорой.", "Ask what helps here: symmetry, shadows along the axes, squares of lengths or a normal vector."))


@X.kind("multi-step", 3, [((2, 3, 6), 7), ((4, 4, 7), 9), ((6, 6, 7), 11)])
def _(s, r):
    assert dot(s, s) == r * r
    # a triangle with exactly these shadows: twice its area vector is 2s
    a, b, c = s
    k = sp.sqrt(Q(2 * b * c, a)), sp.sqrt(Q(2 * a * c, b)), sp.sqrt(Q(2 * a * b, c))  # on the axes: areas k2k3/2, k1k3/2, k1k2/2
    assert [sp.simplify(x) for x in (k[1] * k[2] / 2, k[0] * k[2] / 2, k[0] * k[1] / 2)] == [a, b, c]
    side = [k[0] ** 2 + k[1] ** 2, k[1] ** 2 + k[2] ** 2, k[2] ** 2 + k[0] ** 2]
    assert sp.simplify((2 * (side[0] * side[1] + side[1] * side[2] + side[2] * side[0]) - sum(x * x for x in side)) / 16 - r * r) == 0
    return P(f"Огторгуйд хавтгай гурвалжин хавтан байна. Түүнийг $Oyz$, $Oxz$, $Oxy$ хавтгай тус бүрд перпендикуляр гэрлээр гэрэлтүүлэхэд тэр хавтгай дээр харгалзан ${a}$, ${b}$, ${c}$ талбайтай сүүдэр буув. Хавтангийн талбайг олоорой.", f"A flat triangular plate is somewhere in space. When it is lit perpendicular to each of the planes $Oyz$, $Oxz$ and $Oxy$, its shadows on those planes have areas ${a}$, ${b}$ and ${c}$, in this order. Find the area of the plate.", f"${r}$",
             [(f"${sum(s)}$", "sum", ("Сүүдрийн талбайнуудыг шууд нэмж болохгүй. Хавтгай бүртэй үүсгэх өнцгийг тооцоорой.", "The areas of the shadows are not simply added. Think of the angle with each plane.")), (f"${r*r}$", "no-root2", ("Энэ бол талбайн квадрат.", "That is the square of the area.")), (f"${max(s)}$", "largest", ("Налуу хавтан сүүдрээсээ том талбайтай.", "A tilted plate is larger than its shadow.")), (m(Q(sum(s), 2)), "arith")],
             (f"Хавтангийн талбай $S$, нэгж нормал $(p,\\ q,\\ r)$ байг. $Oyz$ дээрх сүүдрийн талбай $S|p|$, нөгөө хоёр нь $S|q|$, $S|r|$. $p^2 + q^2 + r^2 = 1$ тул $S^2 = {a}^2 + {b}^2 + {c}^2 = {r*r}$, $S = {r}$.", f"Let the plate have area $S$ and unit normal $(p,\\ q,\\ r)$. Its shadow on $Oyz$ has area $S|p|$ and the other two are $S|q|$ and $S|r|$. Since $p^2 + q^2 + r^2 = 1$, $S^2 = {a}^2 + {b}^2 + {c}^2 = {r*r}$ and $S = {r}$."),
             ("Сүүдрийн талбай нь хавтангийн талбайг хоёр хавтгайн хоорондох өнцгийн косинусаар үржүүлсэнтэй тэнцүү.", "The area of a shadow is the area of the plate times the cosine of the angle between the two planes."), [f"Eq(sqrt({a}**2+{b}**2+{c}**2), {r})"])


@X.kind("reverse", 3, [(0,), (1,), (2,)])
def _(i):
    n, s, r, mn, en = [(8, 56, 7, "Кубын бүх орой", "all the vertices of a cube"), (12, 36, 3, "Суурь нь зөв зургаан өнцөгт байх шулуун призмийн бүх орой", "all the vertices of a right prism whose base is a regular hexagon"), (6, 15, Q(5, 2), "Кубын бүх талсын төв", "the centres of all the faces of a cube")][i]
    assert Q(s, n) == r
    pm = ("цэг бүрийг", "each of these points")
    return P(f"{mn} руу $P$ цэгээс вектор татав. Эдгээр ${n}$ векторын нийлбэрийн урт ${s}$. $P$ цэг биетийн төвөөс ямар зайд байгаа вэ?".replace("орой руу", "оройд").replace("төв руу", "төвд"), f"Vectors are drawn from a point $P$ to {en}. The sum of these ${n}$ vectors has length ${s}$. How far is $P$ from the centre of the solid?", m(r),
             [(f"${s}$", "not-divided", ("Энэ бол нийлбэрийн урт. Нийлбэрт $P$-ээс төв хүртэлх вектор хэдэн удаа орох вэ?", "That is the length of the sum. How many times does the vector from $P$ to the centre appear in it?")), (m(Q(2 * s, n)), "pairs", ("Хос бүрийн нийлбэрт төв хүртэлх вектор хоёр удаа орно.", "In the sum of each pair the vector to the centre appears twice.")), ("$0$", "zero", ("Нийлбэр нь төвөөс гарсан векторуудынх бол тэг. Энд векторууд $P$-ээс гарна.", "The sum is zero for vectors from the centre. Here they start at $P$.")), (f"${s-n}$", "arith")],
             (f"Төвийг $O$ гэе. Цэгүүд $O$-ийн хувьд хос хосоор тэгш хэмтэй тул $O$-оос гарсан векторуудын нийлбэр тэг. Иймд $P$-ээс гарсан векторуудын нийлбэр ${n}{ov('PO')}$, $PO = {s} \\div {n} = {ex(r)}$.", f"Call the centre $O$. The points are symmetric in pairs about $O$, so the vectors from $O$ add up to zero. The vectors from $P$ then add up to ${n}{ov('PO')}$, and $PO = {s} \\div {n} = {ex(r)}$."),
             (f"Вектор бүрийг төвөөр дамжуулж хоёр алхам болгоорой.", "Split every vector into two steps through the centre."), [f"Eq({n}*Rational({Q(r).p},{Q(r).q}), {s})"])


@X.kind("multi-step", 3, [((3, 4, 1), (8, -6, 9), 17), ((1, 2, -1), (4, -2, 5), 9), ((3, 3, 4), (-1, 1, 6), 6)])
def _(a, b, r):
    r1, r2 = sp.sqrt(a[0] ** 2 + a[1] ** 2), sp.sqrt(b[0] ** 2 + b[1] ** 2)
    dz = abs(a[2] - b[2])
    assert sp.simplify((r1 + r2) ** 2 + dz ** 2 - r * r) == 0
    f = lambda t: math.sqrt(float(r1) ** 2 + (a[2] - t) ** 2) + math.sqrt(float(r2) ** 2 + (b[2] - t) ** 2)
    lo = min(f(min(a[2], b[2]) + dz * i / 4000) for i in range(4001))
    assert lo >= r - 1e-9 and lo < r + 1e-3
    o = tuple(0 if i < 2 else x for i, x in enumerate(a))
    return P(f"${pn('A', a)}$, ${pn('B', b)}$ цэг өгөгдөв. $P$ цэг $z$ тэнхлэгийн дагуу хөдөлнө. $AP + PB$ нийлбэрийн хамгийн бага утгыг олоорой.", f"The points ${pn('A', a)}$ and ${pn('B', b)}$ are given. The point $P$ moves along the $z$-axis. Find the least value of the sum $AP + PB$.", f"${r}$",
             [(m(nr(sub(b, a))), "straight", ("Энэ бол $AB$ хэрчмийн урт. $AB$ хэрчим $z$ тэнхлэгийг огтлохгүй.", "That is the length of $AB$, but the segment $AB$ does not meet the $z$-axis.")), (f"${ex(nr(a))} + {ex(nr(b))}$", "origin", ("Энэ бол $P$ координатын эхэд байх үеийн утга. Илүү сайн байрлал бий.", "That is the value when $P$ is at the origin. There is a better position.")), (m(r1 + r2 + dz), "added", ("Замуудыг шууд нэмжээ. $B$ цэгийг эргүүлээд шулуун татаарай.", "The moves were simply added. Turn $B$ about the axis and draw a straight line.")), (f"${r*r}$", "no-root")],
             (f"$A$, $B$ цэгээс тэнхлэг хүртэлх зай ${ex(r1)}$ ба ${ex(r2)}$. $B$ цэгийг тэнхлэгийг тойруулан $A$-тай нэг хавтгайд, тэнхлэгийн нөгөө талд оруулбал $PB$ өөрчлөгдөхгүй. Хамгийн бага нийлбэр нь шулуун хэрчим: $\\sqrt{{({ex(r1)} + {ex(r2)})^2 + {dz}^2}} = {r}$.", f"$A$ and $B$ are at distances ${ex(r1)}$ and ${ex(r2)}$ from the axis. Turn $B$ about the axis into the plane that holds $A$ and the axis, on the other side of the axis. $PB$ does not change. The least sum is a straight segment: $\\sqrt{{({ex(r1)} + {ex(r2)})^2 + {dz}^2}} = {r}$."),
             ("$B$ цэгийг $z$ тэнхлэгийг тойруулан эргүүлэхэд $PB$ урт өөрчлөгдөх үү?", "Does $PB$ change when $B$ is turned about the $z$-axis?"), [f"Eq(expand((sqrt({a[0]**2+a[1]**2})+sqrt({b[0]**2+b[1]**2}))**2)+{dz}**2, {r}**2)"])


@X.kind("reverse", 3, [((4, 5), 3, sp.sqrt(41)), ((3, 5), 4, sp.sqrt(34)), ((1, 3), 2 * sp.sqrt(2), sp.sqrt(10))])
def _(e, r1, r2):
    a, b = e
    c = sp.symbols("c", positive=True)
    sols = set()
    for s in itertools.product((1, -1), repeat=2):
        sols |= set(sp.solve(a * a + s[0] * b * b + s[1] * c * c, c))
    assert sols == {r1, r2} and abs(b * b - a * a) == r1 ** 2
    return P(f"Тэгш өнцөгт параллелепипедийн нэг оройгоос гарсан хоёр ирмэг ${a}$ ба ${b}$ урттай. Параллелепипедийн диагоналиуд дунд перпендикуляр хос бий. Тэр оройгоос гарсан гурав дахь ирмэгийн уртын боломжит бүх утгыг олоорой.", f"Two edges of a rectangular box that meet at one vertex are ${a}$ and ${b}$ long. Two of the space diagonals of the box are perpendicular to each other. Find all possible lengths of the third edge at that vertex.", f"{m(r1)}, {m(r2)}",
             [(m(r2), "missing"), (m(r1), "missing"), (f"{m(sp.sqrt(a*b))}, {m(r2)}", "one-wrong", (f"{m(r2)} зөв, харин {m(sp.sqrt(a*b))} утгад ямар ч хоёр диагоналийн скаляр үржвэр $0$ болохгүй.", f"{m(r2)} is right, but with {m(sp.sqrt(a*b))} no two diagonals have dot product $0$.")), (m(sp.Integer(a + b)), "sum", ("Уртуудын биш, квадратуудын нөхцөл гарна.", "The condition is about the squares of the lengths, not the lengths."))],
             (f"Гурав дахь ирмэгийг $c$ гэвэл диагоналиуд $(\\pm {a},\\ \\pm {b},\\ \\pm c)$. Хоёр диагоналийн скаляр үржвэр ${a}^2$, ${b}^2$, $c^2$ тоонуудын тэмдэгтэй нийлбэр тул аль нэг квадрат нөгөө хоёрын нийлбэртэй тэнцүү. $c^2 = {b}^2 - {a}^2 = {b*b-a*a}$ эсвэл $c^2 = {a}^2 + {b}^2 = {a*a+b*b}$. $c = {ex(r1)}$ эсвэл $c = {ex(r2)}$.", f"Call the third edge $c$. The space diagonals are $(\\pm {a},\\ \\pm {b},\\ \\pm c)$. The dot product of two of them adds ${a}^2$, ${b}^2$ and $c^2$ with signs, so one of these squares equals the sum of the other two. $c^2 = {b}^2 - {a}^2 = {b*b-a*a}$ or $c^2 = {a}^2 + {b}^2 = {a*a+b*b}$. $c = {ex(r1)}$ or $c = {ex(r2)}$."),
             ("Диагоналиудыг тэмдгээрээ ялгаатай координатаар бичээд скаляр үржвэрийг $0$-тэй тэнцүүлээрэй.", "Write the diagonals with components that differ only in sign and set the dot product equal to $0$."), [f"Eq({a}**2+({sp.sstr(r1)})**2, {b}**2)", f"Eq({a}**2+{b}**2, ({sp.sstr(r2)})**2)"])


@X.kind("modelling", 3, [((2, 3, 6), (1, 2, 2), 18), ((3, 2, 4), (2, 3, 6), 0), ((5, 4, 2), (2, 2, 1), 0)])
def _(d, l, _r):
    a, b, c = d
    ln = int(nr(l))
    fc = (b * c, a * c, a * b)
    r = Q(dot(fc, l), ln)
    # a second way: the convex hull of the projected corners
    L = [float(x) / ln for x in l]
    e1 = (L[1], -L[0], 0)
    q = math.hypot(*e1)
    e1 = tuple(x / q for x in e1)
    e2 = (L[1] * e1[2] - L[2] * e1[1], L[2] * e1[0] - L[0] * e1[2], L[0] * e1[1] - L[1] * e1[0])
    pt = sorted({(round(dot(p, e1), 9), round(dot(p, e2), 9)) for p in corners(*d).values()})
    half = lambda ps: [h for h in [__import__("functools").reduce(lambda s, p: (s[:next((i for i in range(1, len(s)) if (s[i][0] - s[i - 1][0]) * (p[1] - s[i - 1][1]) - (s[i][1] - s[i - 1][1]) * (p[0] - s[i - 1][0]) <= 1e-9), len(s))] if len(s) > 1 else s) + [p], ps, [])]][0]
    hull = half(pt)[:-1] + half(pt[::-1])[:-1]
    ar_ = abs(sum(p[0] * q_[1] - q_[0] * p[1] for p, q_ in zip(hull, hull[1:] + hull[:1]))) / 2
    assert abs(ar_ - float(r)) < 1e-6, (d, l, ar_, r)
    return P(f"$x$, $y$, $z$ тэнхлэгтэй параллель ирмэгүүд нь харгалзан ${a}$, ${b}$, ${c}$ урттай тэгш өнцөгт параллелепипедийг ${vc(*l)}$ чиглэлтэй параллель гэрлээр гэрэлтүүлэв. Дэлгэц гэрлийн туяанд перпендикуляр. Дэлгэц дээрх сүүдрийн талбайг олоорой.", f"The edges of a rectangular box parallel to the $x$-, $y$- and $z$-axes are ${a}$, ${b}$ and ${c}$ long. Parallel light with direction ${vc(*l)}$ shines on it. The screen is perpendicular to the rays. Find the area of the shadow on the screen.", m(r),
             [(f"${sum(fc)}$", "no-cosine", ("Гурван талсын талбайг шууд нэмжээ. Талс бүр туяанд налуу байна.", "The areas of three faces were simply added, but each face is tilted to the rays.")), (f"${dot(fc, l)}$", "not-divided", ("Чиглэлийн векторыг нэгж вектор болгоогүй байна.", "The direction vector was not turned into a unit vector.")), (m(2 * r), "both-sides", ("Сүүдрийг гэрэлтсэн гурван талс л үүсгэнэ.", "Only the three lit faces make the shadow.")), (m(Q(dot((a * b, a * c, b * c), l), ln)) if dot((a * b, a * c, b * c), l) != dot(fc, l) else f"${max(fc)}$", "wrong-faces", ("Талс бүрийг өөрийнх нь нормалын дагуух координаттай хослуулаарай.", "Pair every face with the component along its own normal."))],
             (f"Гэрэл гурван талсад тусна. Тэдгээрийн талбай ${b} \\cdot {c} = {fc[0]}$, ${a} \\cdot {c} = {fc[1]}$, ${a} \\cdot {b} = {fc[2]}$, нормалууд нь тэнхлэгүүдтэй параллель. Туяа ба нормалуудын хоорондох өнцгийн косинус ${ex(Q(l[0], ln))}$, ${ex(Q(l[1], ln))}$, ${ex(Q(l[2], ln))}$. Сүүдрүүд давхцахгүй тул талбай $\\frac{{{fc[0]} \\cdot {l[0]} + {fc[1]} \\cdot {l[1]} + {fc[2]} \\cdot {l[2]}}}{{{ln}}} = {ex(r)}$.", f"The light falls on three faces. Their areas are ${b} \\cdot {c} = {fc[0]}$, ${a} \\cdot {c} = {fc[1]}$, ${a} \\cdot {b} = {fc[2]}$, and their normals run along the axes. The cosines of the angles between the rays and the normals are ${ex(Q(l[0], ln))}$, ${ex(Q(l[1], ln))}$, ${ex(Q(l[2], ln))}$. The shadows of the faces do not overlap, so the area is $\\frac{{{fc[0]} \\cdot {l[0]} + {fc[1]} \\cdot {l[1]} + {fc[2]} \\cdot {l[2]}}}{{{ln}}} = {ex(r)}$."),
             ("Гэрэлтсэн талс бүр тусдаа сүүдэртэй. Талбай нь өнцгийн косинусаар багасна.", "Each lit face has its own shadow, reduced by the cosine of an angle."), [f"Eq(Rational({fc[0]}*{l[0]}+{fc[1]}*{l[1]}+{fc[2]}*{l[2]}, {ln}), Rational({r.p},{r.q}))"])


def _tetra(ab, cd, ac, ad, bc, bd):
    """The four corners of a tetrahedron with these edges, or None if there is none."""
    x = (ab * ab + ac * ac - bc * bc) / (2 * ab)
    y2 = ac * ac - x * x
    if y2 <= 1e-6:
        return None
    y = math.sqrt(y2)
    u = (ab * ab + ad * ad - bd * bd) / (2 * ab)
    v = (ac * ac + ad * ad - cd * cd - 2 * u * x) / (2 * y)
    w2 = ad * ad - u * u - v * v
    return None if w2 <= 1e-6 else {"A": (0, 0, 0), "B": (ab, 0, 0), "C": (x, y, 0), "D": (u, v, math.sqrt(w2))}


@X.kind("figure", 3, [((7, 6), 9, 2), ((8, 9), 12, 1), ((11, 7), 13, 1)])
def _(s, ad, r):
    ac, bd = s
    assert ac * ac + bd * bd == ad * ad + r * r
    assert any(_tetra(i / 2, j / 2, ac, ad, r, bd) for i in range(2, 40) for j in range(2, 40)), "no such pyramid"
    t = next(t for i in range(2, 40) for j in range(2, 40) for t in [_tetra(i / 2, j / 2, ac, ad, r, bd)] if t)
    assert abs(dot(sub(t["B"], t["A"]), sub(t["D"], t["C"]))) < 1e-6
    p3 = {"A": (0, 0, 0), "B": (5, 0, 0), "C": (4.6, 6.4, 0), "D": (1.6, 1.6, 5.6)}
    fig = poly3_fig(p3, ("ABC", "ABD", "BCD", "ACD"), letters="ABCD", labels={("A", "C"): ac, ("B", "D"): bd, ("A", "D"): ad})
    sm = ac * ac + bd * bd
    return P(f"Зурагт $ABCD$ гурвалжин пирамид өгөв. $AC = {ac}$, $BD = {bd}$, $AD = {ad}$. $AB$ ба $CD$ ирмэг хоорондоо перпендикуляр бол $BC$ ирмэгийн уртыг олоорой. Зураг масштабгүй.", f"The figure shows the triangular pyramid $ABCD$ with $AC = {ac}$, $BD = {bd}$ and $AD = {ad}$. The edges $AB$ and $CD$ are perpendicular to each other. Find the length of the edge $BC$. The figure is not to scale.", f"${r}$",
             [(f"${ac + bd - ad}$" if ac + bd - ad != r else f"${ac+bd}$", "lengths", ("Уртуудын биш, квадратуудын нийлбэр тэнцүү байна.", "It is the sums of the squares that are equal, not the sums of the lengths.")), (m(sp.sqrt(ad * ad + abs(ac * ac - bd * bd))), "wrong-pairs", ("Квадратуудыг буруу хосолжээ. Эсрэг ирмэгүүдийг хослуулаарай.", "The squares were paired wrongly. Pair opposite edges.")), (m(sp.sqrt(sm)), "one-edge", ("$AD^2$-ийг хасаагүй байна.", "$AD^2$ was not subtracted.")), (f"${r+1}$", "arith")],
             (f"${VA} = {ov('AB')}$, ${VB} = {ov('AC')}$, ${VC} = {ov('AD')}$ гэе. $AC^2 + BD^2 - AD^2 - BC^2$-ийг задалбал $2{VA} \\cdot ({VB} - {VC}) = 0$, учир нь $AB \\perp CD$. Иймд $BC^2 = {ac}^2 + {bd}^2 - {ad}^2 = {r*r}$, $BC = {r}$.".replace("-ийг задалбал", " илэрхийлэлд хаалт нээвэл"), f"Let ${VA} = {ov('AB')}$, ${VB} = {ov('AC')}$, ${VC} = {ov('AD')}$. Opening the brackets in $AC^2 + BD^2 - AD^2 - BC^2$ gives $2{VA} \\cdot ({VB} - {VC}) = 0$, because $AB \\perp CD$. So $BC^2 = {ac}^2 + {bd}^2 - {ad}^2 = {r*r}$ and $BC = {r}$."),
             (f"$BD$ ба $BC$-ийн квадратыг $A$ оройгоос гарсан векторуудаар бичээрэй.", "Write the squares of $BD$ and $BC$ with vectors that start at $A$."), [f"Eq({ac}**2+{bd}**2-{ad}**2, {r}**2)", "Eq(expand((Symbol('d')-Symbol('a'))**2-(Symbol('c')-Symbol('a'))**2+Symbol('c')**2-Symbol('d')**2-2*Symbol('a')*(Symbol('c')-Symbol('d'))), 0)"], fig=fig)


PARTS = [A, B, C, D, E, F_, G, H, X]
