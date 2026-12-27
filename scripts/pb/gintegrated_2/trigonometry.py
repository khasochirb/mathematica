# -*- coding: utf-8 -*-
"""Integrated Math 2 · Right-triangle trigonometry.

Skill: read sine, cosine and tangent as numbers that belong to an angle, get
exact values from the two special triangles, change a ratio into the ratio of
the complement, find an angle from a ratio, and find the right triangle inside
a line, a graph, a map or a story.
What goes wrong: opposite and adjacent swapped, a grade per cent or a length
along the slope read as if it were the other, a ratio doubled with its angle,
sin^{-1} taken as 1/sin, an azimuth measured from the east, a number rounded
too early.
Can do it: turn a condition about angles into an equation, an inequality or a
quadratic, solve it, and throw away the root that no right triangle allows.
Exact values are asked for; every other sine, cosine or tangent is given.
"""
import math
import re

import sympy as sp
from sympy import Integer, sqrt

from bank_kit import WHY, P, Part, Q, W, ang, arc, circle, curve, dec, note, plane, polygon, pt, seg, table
from bank_kit import geo_fig as kit_fig

UNIT, PREFIX = "right-triangle-trigonometry", "im2-rt"
TITLE = ("Тэгш өнцөгт гурвалжны тригонометр", "Right-Triangle Trigonometry")
BLURB = ("Төстэй байдлын ачаар тодорхой утгатай болдог синус, косинус, тангенс харьцаа, онцгой тэгш өнцөгт гурвалжин, гүйцээлт өнцөг, өнцгийг харьцаанаас нь олох, амьдрал дээрх тэгш өнцөгт гурвалжин.",
         "Sine, cosine and tangent as ratios made well-defined by similarity, the special triangles, complementary angles, finding an angle from a ratio, and right triangles in context.")
MASTERY = {
    "skill": ("Харьцааг өнцгөөр нь таньж, онцгой гурвалжин ба гүйцээлт өнцгөөр яг утгыг олж, шулуун, график, газрын зураг, өгүүлбэр доторх тэгш өнцөгт гурвалжныг бодно.",
              "Know a ratio by its angle, find exact values from special triangles and complements, and solve the right triangle hidden in a line, a graph, a map or a story."),
    "mistakes": [
        ("Өнцгөө солиход эсрэг орших ба налсан катетын байр солигдохыг мартах.", "Forgetting that opposite and adjacent change places when the angle changes."),
        ("Налуугийн дагуух зай ба хэвтээ зайг андуурах.", "Mixing up the distance along a slope and the horizontal distance."),
        ("Өнцгийг хоёр дахин авахад харьцаа нь ч хоёр дахин болно гэж бодох.", "Thinking that a ratio doubles when the angle doubles."),
        ("$\\sin^{-1}$ тэмдэглэгээг $1$-ийг синуст хуваасан тоо гэж унших.", "Reading $\\sin^{-1}$ as $1$ divided by the sine."),
        ("Азимутыг хойд зүгээс биш, зүүн зүгээс хэмжих.", "Measuring an azimuth from the east instead of from the north."),
        ("Харьцааг эрт тоймлоод том тоогоор үржүүлэх.", "Rounding a ratio early and then multiplying by a large number."),
    ],
    "canDo": ("Өнцгийн тухай нөхцөлийг тэгшитгэл, тэнцэтгэл биш эсвэл квадрат тэгшитгэл болгож бодоод, тэгш өнцөгт гурвалжинд тохирохгүй шийдийг хасна.",
              "Turn a condition about angles into an equation, an inequality or a quadratic, solve it, and drop the root that no right triangle allows."),
}
WHY.update({
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "swap-legs": ("Эсрэг орших ба налсан катетыг сольжээ.", "The opposite and the adjacent legs are swapped."),
})


# --- helpers ----------------------------------------------------------------
def _parts(v):
    v = sp.expand(sp.radsimp(sp.sympify(v)))
    out = []
    for t in sp.Add.make_args(v):
        c, r = t.as_coeff_Mul()
        out.append((c, r))
    neg = lambda t: bool(t[0] < 0)
    return sorted(out, key=lambda t: (neg(t), bool(t[1] != 1)))  # a positive term first, whole numbers before roots


def _fmt(v, tex):
    s = ""
    for c, r in _parts(v):
        root = "" if r == 1 else (sp.latex(r) if tex else "√" + str(r ** 2))
        p, q = abs(c.p), c.q
        top = (f"{p}" if p != 1 or not root else "") + root
        t = top if q == 1 else (f"\\frac{{{top}}}{{{q}}}" if tex else f"{top}/{q}")
        s += (("-" if c < 0 else "") if not s else (" - " if c < 0 else " + ")) + t
    return s


def L(v):
    """An exact number a + b sqrt(c) as a textbook prints it."""
    return _fmt(v, True)


def tx(v):
    """The same inside a figure."""
    return _fmt(v, False)


def n(v):
    return f"${L(v)}$"


def d(v):
    return f"${L(v)}^\\circ$"


def z(a, b):
    """A check that two exact expressions agree."""
    return f"Abs(N(({a}) - ({b}))) < 10**(-9)"


def S_(v):
    v = Q(str(v))
    return f"Rational({v.p},{v.q})"


def deg(f, a):
    return f"{f}(pi*{a}/180)"


def bi(t):
    """~ stands for the tangent: tg in Mongolian, tan in English (inside \\text, so that the kit can compare the two)."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\da-zA-Z}])~", r"\1\\,~", t)
    t = re.sub(r"~(\^2|\^\{-1\}) ?", r"\\text{§}\1\\,", t).replace("~", "\\text{§}\\,")
    return tuple(t.replace("§", f) for f in ("tg", "tan"))


def PT(mn, en, ans, wrong, why, hint, check, fig=None):
    """P with ~ for the tangent in every text."""
    w2 = [(bi(w[0]), w[1], bi(w[2] if len(w) > 2 else WHY[w[1]])) for w in wrong]
    return P(bi(mn)[0], bi(en)[1], bi(ans), w2, bi(why), bi(hint), check, fig=fig)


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


def ok(a, b):
    assert abs(float(a) - float(b)) < 1e-6, (a, b)


def foot(p, a, b):
    """The foot of the perpendicular from p to the line ab."""
    ux, uy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * ux + (p[1] - a[1]) * uy) / (ux * ux + uy * uy)
    return mid(a, b, t)


def third(p, q, a, b, up=True):
    """The point a from p and b from q, above (or below) the line pq."""
    c = dist(p, q)
    x = (a * a - b * b + c * c) / (2 * c)
    y = math.sqrt(a * a - x * x) * (1 if up else -1)
    ux, uy = (q[0] - p[0]) / c, (q[1] - p[1]) / c
    return (p[0] + x * ux - y * uy, p[1] + x * uy + y * ux)


def turn(pts, w):
    c, s = math.cos(math.radians(w)), math.sin(math.radians(w))
    return {i: (x * c - y * s, x * s + y * c) for i, (x, y) in pts.items()}


def loop(*names, lab=()):
    lab = list(lab) + [None] * len(names)
    return [seg(a, b, lab[i]) for i, (a, b) in enumerate(zip(names, names[1:] + names[:1]))]


def rtri(alpha, hyp, lab, w=0, names="ABC", mark=None, height=170):
    """A right triangle with the angle alpha at A and the right angle at C, turned by w.
    lab: labels of AB (hypotenuse), BC (opposite), CA (adjacent). mark: the label of angle A."""
    A_, B_, C_ = names
    b, a = hyp * math.cos(math.radians(alpha)), hyp * math.sin(math.radians(alpha))
    pts = turn({A_: (0, 0), B_: (b, a), C_: (b, 0)}, w)
    ok(an(pts[A_], pts[B_], pts[C_]), alpha), ok(an(pts[C_], pts[A_], pts[B_]), 90)
    objs = loop(A_, B_, C_, lab=lab) + [ang(C_, A_, B_, right=True)]
    if mark:
        objs.append(ang(A_, B_, C_, mark))
    return geo_fig(pts, objs, show=names, height=height)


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
    g = 10 / max(max(q[j] for q in pts.values()) - min(q[j] for q in pts.values()) for j in (0, 1))  # one size for all, so the square corners are too
    pts = {i: (float(q[0]) * g, float(q[1]) * g) for i, q in pts.items()}
    objects = [o | {"r": o["r"] * g} if "r" in o else o for o in objects]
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
def D(v):
    """A decimal as printed: 0.88, 44."""
    return dec(Q(str(v)) if isinstance(v, float) else Q(v))


def m(v):
    return f"${D(v)}$"


def tr(f, a, v, places=2):
    """A given value must be the true one, rounded."""
    assert abs(getattr(math, f)(math.radians(a)) - float(v)) <= 0.5 * 10 ** -places + 1e-9, (f, a, v)
    return Q(str(v))


def fr(p, q=None):
    return L(Q(p, q) if q else Q(p))



def F_(p, q):
    """A fraction as it is, not simplified."""
    return f"\\frac{{{p}}}{{{q}}}"


def u(v, mn, en):
    """A number with its unit in both languages."""
    v = v if isinstance(v, str) else L(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def two(f):
    return f(0), f(1)


def dg(v):
    return f"${dec(Q(v))}^\\circ$"


SD = lambda f, a: {"sin": sp.sin, "cos": sp.cos, "tan": sp.tan}[f](sp.pi * a / 180)  # exact value at a degrees
ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
NO = ("Дугаар", "Number")


def rows(head, items):
    """A table with numbered rows: head is a (mn, en) pair of the second column's name."""
    return tuple(table([NO[k], head[k]], [[f"${i + 1}$", c[k] if isinstance(c, tuple) else c] for i, c in enumerate(items)]) for k in (0, 1))


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Харьцаа зөвхөн өнцгөөс хамаарна", "The ratio depends only on the angle"),
         ("Хурц өнцөг нь тэнцүү тэгш өнцөгт гурвалжнууд төстэй. Тиймээс нэг гурвалжнаас олсон харьцаа бүгдэд нь хүчинтэй.", "Right triangles with an equal acute angle are similar. A ratio found in one of them holds in all."),
         ("Синус, косинус, тангенсыг өнцгийн өөрийнх нь тоо гэж ойлгож, нэг гурвалжнаас нөгөөд шилжүүлэх.", "Treat sine, cosine and tangent as numbers of the angle and carry them from one triangle to another."),
         ("$\\sin\\theta$ нь эсрэг орших катетыг гипотенузад, $\\cos\\theta$ нь налсан катетыг гипотенузад, $~\\theta$ нь эсрэг орших катетыг налсан катетад хуваасан тоо.".replace("~", "\\text{tg}\\,"),
          "$\\sin\\theta$ is opposite over hypotenuse, $\\cos\\theta$ is adjacent over hypotenuse and $~\\theta$ is opposite over adjacent.".replace("~", "\\text{tan}\\,")))


@A.kind("figure", 1, [(8, 6, 10, 35, "sin"), (5, 12, 13, 39, "cos"), (6, 8, 10, 45, "sin")])
def _(x, y, r, c, f):
    assert x * x + y * y == r * r
    s, k = Q(y, r), Q(x, r)
    v, o = (s, k) if f == "sin" else (k, s)
    nm = ("эсрэг орших", "opposite") if f == "sin" else ("налсан", "adjacent to")
    on = (y, x) if f == "sin" else (x, y)
    ax = ("y", "x") if f == "sin" else ("x", "y")
    q = [(round(r * math.cos(math.pi / 2 * i / 60), 4), round(r * math.sin(math.pi / 2 * i / 60), 4)) for i in range(61)]
    ask = ("$\\theta$ өнцгийн эсрэг орших катетыг", "the leg opposite the angle $\\theta$") if f == "sin" else ("$\\theta$ өнцөгт налсан катетыг", "the leg adjacent to the angle $\\theta$")
    return PT(f"Зурагт $O$ төвтэй, ${r}$ радиустай тойргийн дөрөвний нэгийг зурж, $OP$ радиусыг татав. $\\angle POK = \\theta$. Нөгөө нэг тэгш өнцөгт гурвалжны гипотенуз ${c}$, нэг хурц өнцөг нь мөн $\\theta$. Энэ гурвалжны {ask[0]} олоорой.",
              f"The figure shows a quarter of a circle with centre $O$ and radius ${r}$, and its radius $OP$. $\\angle POK = \\theta$. Another right triangle has hypotenuse ${c}$ and one acute angle is also $\\theta$. Find {ask[1]} in this triangle.",
              f"${L(v * c)}$", [(f"${L(o * c)}$", "swap-legs"), (f"${on[0]}$", "halfway", ("Энэ нь зурган дээрх урт. Нөгөө гурвалжны гипотенуз өөр.", "That is a length in the figure. The other triangle has a different hypotenuse.")), (f"${L(Q(on[0], on[1]) * c)}$", "other-ratio", ("Хоёр катетыг хооронд нь хуваажээ. Энд гипотенуз өгсөн.", "This divides one leg by the other. Here the hypotenuse is given.")), (f"${c - r + on[0]}$", "add-not-multiply", ("Гипотенузын зөрүүг катетад нэмжээ. Төстэй гурвалжинд талууд үржигдэж өөрчлөгдөнө.", "The difference of the hypotenuses was added to the leg. In similar triangles the sides are multiplied."))],
              (f"$P({x},\\ {y})$ тул $\\{f}\\theta = {F_(on[0], r)}$. Харьцаа өнцгөөс л хамаарах тул катет нь ${c} \\cdot {F_(on[0], r)} = {L(v * c)}$.", f"$P({x},\\ {y})$, so $\\{f}\\theta = {F_(on[0], r)}$. The ratio depends only on the angle, so the leg is ${c} \\cdot {F_(on[0], r)} = {L(v * c)}$."),
              ("$P$ цэгийн координатыг унших юм бол $\\theta$ өнцгийн харьцаанууд гарна.", "The coordinates of $P$ give the ratios of the angle $\\theta$."),
              [f"Eq({c}*{on[0]}/sqrt({x}**2+{y}**2), {L(v * c)})"],
              fig=plane(x=(0, r + 1), y=(0, r + 1), paths=[q, [(0, 0), (x, y)]], blue=[1], points=[(0, 0, "O"), (r, 0, "K"), (x, y, "P")]))


HM = [([("\\frac{P}{c}", 1, 1), ("\\frac{S}{c}", 2, 1), ("\\frac{S}{c^2}", 2, 2), ("\\frac{h}{c}", 1, 1)], 2, "5, 12, 13"),
      ([("\\frac{a + b}{c}", 1, 1), ("\\frac{h}{a}", 1, 1), ("\\frac{ab}{c}", 2, 1), ("\\frac{ab}{c^2}", 2, 2)], 3, "3, 4, 5"),
      ([("\\frac{S}{P}", 2, 1), ("\\frac{S}{h^2}", 2, 2), ("\\frac{P}{h}", 1, 1), ("\\frac{P^2}{S}", 2, 2)], 1, "8, 15, 17")]


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    R_, bad, t = HM[i]
    a, b, c = map(int, t.split(", "))
    def val(e, k):
        x = dict(a=k * a, b=k * b, c=k * c, P=k * (a + b + c), S=Q(k * k * a * b, 2), h=Q(k * a * b, c))
        n_, d_ = re.match(r"\\frac\{(.*)\}\{(.*)\}$", e).groups()
        f = lambda s: sp.sympify(s.replace("ab", "a*b").replace("^", "**"), locals=x)
        return f(n_) / f(d_)
    for j, (e, p, q) in enumerate(R_):
        assert (val(e, 1) == val(e, 2)) == (j + 1 != bad)
    e = R_[bad - 1][0]
    T = rows(("Харьцаа", "Ratio"), [f"${r[0]}$" for r in R_])
    fb = lambda r: (f"Гурвалжныг $2$ дахин томруулахад $" + r[0] + f"$-ийн хүртвэр, хуваарь хоёулаа ${2 ** r[1]}$ дахин өсөх тул харьцаа өөрчлөгдөхгүй.", f"When the triangle is made $2$ times as large, the top and the bottom of $" + r[0] + f"$ both grow ${2 ** r[1]}$ times, so the ratio stays the same.")
    return PT(f"Тэгш өнцөгт гурвалжны катетууд $a$, $b$, гипотенуз $c$, периметр $P$, талбай $S$, гипотенузад буусан өндөр $h$, нэг хурц өнцөг $\\theta$. Хүснэгтийн гурван харьцаа зөвхөн $\\theta$-аас хамаарна. Нэг нь гурвалжны хэмжээнээс бас хамаарна. Түүний дугаарыг бичээрэй.{T[0]}",
              f"A right triangle has legs $a$, $b$, hypotenuse $c$, perimeter $P$, area $S$, altitude $h$ to the hypotenuse and an acute angle $\\theta$. Three of the ratios in the table depend only on $\\theta$. One also depends on the size of the triangle. Write its number.{T[1]}",
              f"${bad}$", [(f"${j + 1}$", "not-asked", fb(r)) for j, r in enumerate(R_) if j + 1 != bad],
              (f"Гурвалжныг $2$ дахин томруулахад урт бүр $2$ дахин, талбай ба хоёр уртын үржвэр $4$ дахин өснө. Иймд ${e}$ $2$ дахин өснө, бусад нь хэвээр үлдэнэ.", f"When the triangle is made $2$ times as large, every length grows $2$ times, and an area or a product of two lengths grows $4$ times. So ${e}$ grows $2$ times and the others stay the same."),
              ("Өнцгийг хэвээр үлдээж, бүх талыг $2$ дахин томруулаад харьцаа бүрийг шалгаарай.", "Keep the angle, make every side $2$ times as long and test each ratio."),
              [f"Eq(({sp.sstr(val(e, 2))})/({sp.sstr(val(e, 1))}), 2)"])


@A.kind("multi-step", 2, [(3, 4, 5, 100, "sin"), (5, 12, 13, 150, "cos"), (8, 15, 17, 300, "sin")])
def _(o, a, h, N, f):
    p = o + a + h
    k = (N - 1) // p
    assert k == sum(1 for c in range(1, N) for x in range(1, c) if Q(x, c) == Q(o, h) and sp.sqrt(c * c - x * x).is_integer and x + c + sp.sqrt(c * c - x * x) < N)
    g = f"\\{f} A = {F_(o, h)}"
    return PT(f"Тэгш өнцөгт гурвалжны бүх талын урт натурал тоо, периметр нь {W(N, 'abl')} бага, нэг хурц өнцөг нь ${g}$ байна. Ийм ялгаатай гурвалжин хэд байх вэ?",
              f"All sides of a right triangle are natural numbers, its perimeter is less than ${N}$, and one acute angle has ${g}$. How many different triangles like this are there?",
              f"${k}$", [(f"${k + 1}$", "bound", (f"Сүүлийн гурвалжны периметр ${p} \\cdot {k + 1} = {p * (k + 1)}$ болж, {W(N, 'abl')} бага биш болно.", f"The last triangle would have perimeter ${p} \\cdot {k + 1} = {p * (k + 1)}$, which is not less than ${N}$.")), (f"${(N - 1) // h}$", "halfway", ("Зөвхөн гипотенузыг хязгаартай жишжээ. Гурван талыг бүгдийг нэмэх ёстой.", "Only the hypotenuse was compared with the bound. All three sides must be added.")), (f"${k - 1}$", "bound", (f"Нэг гурвалжин дутуу. Периметр нь ${p} \\cdot {k} = {p * k}$ байх гурвалжин бас тохирно.", f"One triangle is missing. The one with perimeter ${p} \\cdot {k} = {p * k}$ fits too.")), ("$1$", "arith", ("Харьцаа нь хэвээр байх олон төстэй гурвалжин бий.", "Many similar triangles have the same ratio."))],
              (f"Харьцаа өнцгөөс л хамаарах тул гурвалжин бүр ${o}$, ${a}$, ${h}$ талтай гурвалжинтай төстэй: талууд нь ${o}k$, ${a}k$, ${h}k$, энд $k$ натурал тоо. ${p}k < {N}$ буюу $k \\le {k}$. Иймд нийт ${k}$ гурвалжин.", f"The ratio depends only on the angle, so every triangle is similar to the one with sides ${o}$, ${a}$, ${h}$: its sides are ${o}k$, ${a}k$, ${h}k$ with a natural number $k$. ${p}k < {N}$ means $k \\le {k}$. So there are ${k}$ triangles."),
              ("Энэ харьцаатай хамгийн жижиг гурвалжны гурван талыг эхэлж олоорой.", "First find the three sides of the smallest triangle with this ratio."),
              [f"{p}*{k} < {N}", f"{p}*{k + 1} >= {N}", f"Eq({o}**2+{a}**2, {h}**2)"])


@A.kind("figure", 2, [("tan", "<", "0.15", 7), ("sin", "<", "0.1", 10), ("cos", ">", "0.9", 3)])
def _(f, s, v, k):
    F1 = {"tan": lambda t: 1 / t, "sin": lambda t: 1 / math.hypot(1, t), "cos": lambda t: t / math.hypot(1, t)}[f]
    ok_ = lambda t: F1(t) < float(v) if s == "<" else F1(t) > float(v)
    assert ok_(k) and not any(ok_(t) for t in range(1, k))
    pts, ob = {"A": (0, 0)}, []
    for i in range(6):
        pts |= {f"p{i}": (i, 0), f"q{i}": (i, 1)}
        ob.append(seg(f"p{i}", f"q{i}"))
    ob += [seg("p0", "p5"), seg("q0", "q5")] + [seg("A", f"q{i}", color="accent") for i in range(1, 6)]
    for i in range(1, 6):
        pts[f"m{i}"] = (i - 0.5, -0.32)
        ob.append(note(f"m{i}", i))
    N = {"tan": "~\\theta_n = \\frac{1}{n}", "sin": "\\sin\\theta_n = \\frac{1}{\\sqrt{n^2 + 1}}", "cos": "\\cos\\theta_n = \\frac{n}{\\sqrt{n^2 + 1}}"}[f]
    why = {"tan": (f"${N}$. $\\frac{{1}}{{n}} < 0.15$ байхын тулд $0.15n > 1$. $0.15 \\cdot 6 = 0.9$, $0.15 \\cdot 7 = 1.05$ тул $n = 7$.", f"${N}$. For $\\frac{{1}}{{n}} < 0.15$ we need $0.15n > 1$. $0.15 \\cdot 6 = 0.9$ and $0.15 \\cdot 7 = 1.05$, so $n = 7$."),
           "sin": (f"Гипотенуз нь $\\sqrt{{n^2 + 1}}$ тул ${N}$. Энэ нь $0.1$-ээс бага байхын тулд $n^2 + 1 > 100$. $9^2 + 1 = 82$, $10^2 + 1 = 101$ тул $n = 10$.", f"The hypotenuse is $\\sqrt{{n^2 + 1}}$, so ${N}$. For this to be less than $0.1$ we need $n^2 + 1 > 100$. $9^2 + 1 = 82$ and $10^2 + 1 = 101$, so $n = 10$."),
           "cos": (f"Гипотенуз нь $\\sqrt{{n^2 + 1}}$ тул ${N}$. Квадратуудыг нь жишье: $n = 2$ үед $\\frac{{4}}{{5}} < 0.81$, $n = 3$ үед $\\frac{{9}}{{10}} > 0.81$. Иймд $n = 3$.", f"The hypotenuse is $\\sqrt{{n^2 + 1}}$, so ${N}$. Compare the squares: for $n = 2$, $\\frac{{4}}{{5}} < 0.81$, and for $n = 3$, $\\frac{{9}}{{10}} > 0.81$. So $n = 3$.")}[f]
    wr = {"tan": [("$6$", "bound", ("$\\frac{1}{6}$ нь $0.15$-аас их.", "$\\frac{1}{6}$ is greater than $0.15$.")), ("$8$", "bound", ("$8$ тохирно, гэхдээ түүнээс бага бас нэг тоо тохирно.", "$8$ works, but a smaller number works too.")), ("$15$", "arith", ("$0.15$ нь $\\frac{1}{15}$ биш.", "$0.15$ is not $\\frac{1}{15}$."))],
          "sin": [("$11$", "other-ratio", ("Энэ нь $\\frac{1}{n} < 0.1$ гэж бодсон хариу. $\\frac{1}{n}$ бол тангенс, синус биш.", "That solves $\\frac{1}{n} < 0.1$. But $\\frac{1}{n}$ is the tangent, not the sine.")), ("$9$", "bound", ("$n = 9$ үед гипотенуз $\\sqrt{82}$ буюу $10$-аас бага тул синус $0.1$-ээс их.", "For $n = 9$ the hypotenuse is $\\sqrt{82}$, less than $10$, so the sine is greater than $0.1$.")), ("$100$", "halfway", ("Энэ нь $n^2 + 1$-ийн хязгаар. $n$-ийг олоорой.", "That is the bound for $n^2 + 1$. Find $n$."))],
          "cos": [("$2$", "bound", ("$n = 2$ үед косинусын квадрат $\\frac{4}{5}$, энэ нь $0.81$-ээс бага.", "For $n = 2$ the square of the cosine is $\\frac{4}{5}$, less than $0.81$.")), ("$10$", "arith", ("Энэ нь $\\frac{n}{n + 1} > 0.9$-ийн хариу. Гипотенуз нь $n + 1$ биш, $\\sqrt{n^2 + 1}$.", "That solves $\\frac{n}{n + 1} > 0.9$. The hypotenuse is $\\sqrt{n^2 + 1}$, not $n + 1$.")), ("$1$", "swap-legs", ("$n = 1$ үед косинус $\\frac{\\sqrt{2}}{2}$, энэ нь $0.9$-өөс бага.", "For $n = 1$ the cosine is $\\frac{\\sqrt{2}}{2}$, less than $0.9$."))]}[f]
    c = f"{'~' if f == 'tan' else chr(92) + f}\\theta_n {s} {v}"
    return PT(f"$1$ талтай квадратуудыг нэг эгнээнд залгаж, зурагт үзүүлснээр дугаарлав. Эгнээг баруун тийш хязгааргүй үргэлжлүүлнэ. $n$ дугаартай квадратын баруун дээд оройг $A$-тай холбосон хэрчим доод шулуунтай $\\theta_n$ өнцөг үүсгэнэ. ${c}$ байх хамгийн бага $n$-ийг олоорой.",
              f"Squares with side $1$ are joined in a row and numbered as in the figure. The row goes on to the right without end. The segment from $A$ to the top right corner of square number $n$ makes the angle $\\theta_n$ with the bottom line. Find the least $n$ for which ${c}$.",
              f"${k}$", wr, why, ("$\\theta_n$ өнцөгтэй тэгш өнцөгт гурвалжны катетууд $1$ ба $n$.", "The right triangle with the angle $\\theta_n$ has legs $1$ and $n$."),
              {"tan": ["Rational(1,7) < Rational(15,100)", "Rational(1,6) > Rational(15,100)"], "sin": ["1/sqrt(101) < Rational(1,10)", "1/sqrt(82) > Rational(1,10)"], "cos": ["3/sqrt(10) > Rational(9,10)", "2/sqrt(5) < Rational(9,10)"]}[f],
              fig=geo_fig(pts, ob, show=("A",), height=110))


@A.kind("figure", 2, [("sin", 7, 24, 25, 25, (.18, .3, .55, .8, 1)), ("tan", 3, 4, 5, 20, (.25, .4, .7, 1)), ("cos", 5, 12, 13, 26, (.2, .35, .5, .85, 1))])
def _(f, o, a, h, c, cut):
    # sin: o/h;  tan: o/a;  cos: here the angle is opposite the long leg
    up, ac = (o, a) if f != "cos" else (a, o)
    v = {"sin": F_(up, h), "tan": F_(up, ac), "cos": F_(ac, h)}[f]
    al = math.degrees(math.atan2(up, ac))
    X, Y = c * Q(ac, h), c * Q(up, h)
    pts, ob, last = {"A": (0, 0), "B": (X, Y)}, [seg("A", "B", dashed=True)], "A"
    for i, t in enumerate(cut):
        s = 0 if i == 0 else cut[i - 1]
        pts[f"r{i}"] = (float(X) * t, float(Y) * s)
        ob.append(seg(last, f"r{i}", color="accent"))
        nx = f"s{i}" if t < 1 else "B"
        if t < 1:
            pts[nx] = (float(X) * t, float(Y) * t)
        ob.append(seg(f"r{i}", nx, color="accent"))
        last = nx
    ans = X + Y
    g = f"{'~' if f == 'tan' else chr(92) + f + ' '}\\alpha = {v}"
    r_ = ("катет", "leg")
    return PT(f"$AB = {c}$ хэрчим хэвтээ чиглэлтэй $\\alpha$ өнцөг үүсгэнэ, ${g}$. $A$-аас $B$ хүртэл хэвтээ ба босоо хэрчмүүдээс тогтсон шаталсан шугам татав. Гишгүүрүүд нь ижил хэмжээтэй биш (зураг). Шаталсан шугамын нийт уртыг олоорой.",
              f"The segment $AB = {c}$ makes an angle $\\alpha$ with the horizontal, ${g}$. A stepped line of horizontal and vertical pieces goes from $A$ to $B$. The steps are not equal (see the figure). Find the total length of the stepped line.",
              f"${L(ans)}$", [(f"${c}$", "shape-ignored", ("Шаталсан шугам $AB$ хэрчмээс урт байх ёстой.", "The stepped line must be longer than the segment $AB$.")), (f"${L(X)}$", "halfway", ("Энэ нь зөвхөн хэвтээ хэсгүүдийн нийлбэр.", "That is only the sum of the horizontal pieces.")), (f"${L(Y)}$", "halfway", ("Энэ нь зөвхөн босоо хэсгүүдийн нийлбэр.", "That is only the sum of the vertical pieces.")), (f"${2 * c}$", "arith", ("Тооцоо $AB$-г хоёр дахин авчээ. Хэвтээ ба босоо хэсгийг тус тусад нь нэмээрэй.", "This takes $AB$ twice. Add the horizontal and the vertical pieces separately."))],
              (f"Хэвтээ хэсгүүдийн нийлбэр $AB\\cos\\alpha = {c} \\cdot {F_(ac, h)} = {L(X)}$, босоо хэсгүүдийнх $AB\\sin\\alpha = {c} \\cdot {F_(up, h)} = {L(Y)}$. Гишгүүрийн тооноос үл хамааран нийт урт ${L(X)} + {L(Y)} = {L(ans)}$.", f"The horizontal pieces add up to $AB\\cos\\alpha = {c} \\cdot {F_(ac, h)} = {L(X)}$ and the vertical ones to $AB\\sin\\alpha = {c} \\cdot {F_(up, h)} = {L(Y)}$. However many steps there are, the total is ${L(X)} + {L(Y)} = {L(ans)}$."),
              ("Бүх хэвтээ хэсгийг нэг шулуун дээр буулгаад үзээрэй.", "Slide all the horizontal pieces down onto one line."),
              [z({"sin": f"{c}*({up}/{h}+sqrt(1-({up}/{h})**2))", "tan": f"{c}*(cos(atan({up}/{ac}))+sin(atan({up}/{ac})))", "cos": f"{c}*({ac}/{h}+sqrt(1-({ac}/{h})**2))"}[f].replace(f"{up}/{h}", f"Rational({up},{h})").replace(f"{ac}/{h}", f"Rational({ac},{h})").replace(f"{up}/{ac}", f"Rational({up},{ac})"), S_(ans))],
              fig=geo_fig(pts, ob, show=("A", "B"), height=170 if f != "cos" else 220))


@A.kind("multi-step", 3, [((0, 50, 150), 1300, 7, 24, 25), ((20, 70, 145), 1412, 3, 4, 5), ((26, 91, 169), 1350, 5, 12, 13)])
def _(s, h0, o, a, h):
    hs = [h0 + Q(o, h) * (t - s[0]) for t in s]
    assert all(v.q == 1 for v in hs)
    H = [(("Кабелийн дагуу явсан зай, м", "Distance along the cable, m"), s), (("Далайн түвшнөөс дээших өндөр, м", "Height above sea level, m"), hs)]
    T = tuple(table([H[0][0][k], *[f"${t}$" for t in s]], [[H[1][0][k], *[f"${t}$" for t in hs]]]) for k in (0, 1))
    ds, dh = s[1] - s[0], hs[1] - hs[0]
    return PT(f"Дүүжин замын кабель шулуун татагдсан. Бүхээг явах үед хийсэн хэмжилтийг хүснэгтэд бичжээ.{T[0]}Кабелийн хэвтээ чиглэлтэй үүсгэх өнцгийн тангенсыг бутархайгаар бичээрэй.",
              f"The cable of a cable car is a straight line. The table shows measurements made during a ride.{T[1]}Write the tangent of the angle between the cable and the horizontal as a fraction.",
              f"${F_(o, a)}$", [(f"${F_(o, h)}$", "other-ratio", ("Энэ нь синус. Хүснэгтийн зай кабелийн дагуух буюу гипотенуз.", "That is the sine. The distance in the table runs along the cable, so it is the hypotenuse.")), (f"${F_(a, h)}$", "other-ratio", ("Энэ нь косинус. Өндрийг хэвтээ зайд хуваах ёстой.", "That is the cosine. The height must be divided by the horizontal distance.")), (f"${F_(a, o)}$", "swap-legs", ("Урвуу нь гарчээ. Өндрийн өөрчлөлтийг хэвтээ зайд хуваана.", "This is upside down. Divide the change in height by the horizontal distance."))],
              (f"Кабелийн дагуу ${ds}$ м явахад ${dh}$ м өгсөнө: $\\sin\\theta = {F_(dh, ds)} = {F_(o, h)}$. Гипотенуз ${h}$, эсрэг орших катет ${o}$ бол налсан катет $\\sqrt{{{h}^2 - {o}^2}} = {a}$. Иймд $~\\theta = {F_(o, a)}$.", f"Along ${ds}$ m of cable the height grows by ${dh}$ m: $\\sin\\theta = {F_(dh, ds)} = {F_(o, h)}$. With hypotenuse ${h}$ and opposite leg ${o}$, the adjacent leg is $\\sqrt{{{h}^2 - {o}^2}} = {a}$. So $~\\theta = {F_(o, a)}$."),
              ("Кабелийн дагуух зай тэгш өнцөгт гурвалжны аль тал болох вэ?", "Which side of the right triangle is the distance along the cable?"),
              [z(f"tan(asin(Rational({hs[2] - hs[0]},{s[2] - s[0]})))", f"Rational({o},{a})")])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Тангенс ба налалт", "Tangent and slope"),
         ("Шулууны хэвтээ чиглэлтэй үүсгэх өнцгийн тангенс нь налалттай тэнцүү. Замын налууг хэвтээ зайн хувиар хэмждэг.", "The tangent of the angle a line makes with the horizontal is its slope. The grade of a road is a per cent of the horizontal distance."),
         ("Координат, график, замын налуунаас өнцгийн тангенсыг олж, эсрэгээр нь ашиглах.", "Get the tangent of an angle from coordinates, graphs and road grades, and use it backwards."),
         ("Шулуун $x$ тэнхлэгтэй хурц $\\theta$ өнцөг үүсгэвэл налалт нь $~\\theta$ (өсдөг бол) эсвэл $-~\\theta$ (буурдаг бол).".replace("-~", "-\\text{tg}\\,").replace("~", "\\text{tg}\\,"),
          "A line that makes the acute angle $\\theta$ with the $x$-axis has slope $~\\theta$ if it rises and $-~\\theta$ if it falls.".replace("~", "\\text{tan}\\,")))


@B.kind("figure", 2, [((0, 40), (2, 140), (0, 3), (0, 160)), ((1, 20), (4, 140), (0, 5), (0, 160)), ((0, 160), (4, 80), (0, 5), (0, 180))])
def _(p, q, x, y):
    dx, dy = q[0] - p[0], abs(q[1] - p[1])
    v = Q(dy, 1000 * dx)
    fig = two(lambda k: plane(x=x, y=y, yStep=20, data=True, paths=[[p, q]], points=[p, q], xLabel=("зай, км", "distance, km")[k], yLabel=("өндөр, м", "height, m")[k]))
    vis = Q(dy, 20 * dx)
    return PT("Зурагт шулуун замын хэсгийг хажуугаас нь харуулав. Хэвтээ зайг километрээр, өндрийг метрээр хэмжжээ. Энэ замын хэвтээ чиглэлтэй үүсгэх бодит өнцгийн тангенсыг аравтын бутархайгаар бичээрэй.",
              "The graph shows a straight part of a road from the side. The horizontal distance is in kilometres and the height is in metres. Write the tangent of the real angle between this road and the horizontal as a decimal.",
              m(v), [(m(Q(dy, dx)), "units", ("Метрийг километрт хуваажээ. Хоёр уртыг ижил нэгжид шилжүүлээрэй.", "This divides metres by kilometres. Change both lengths to the same unit.")), (m(vis), "scale", ("Нүд тоолжээ. Хоёр тэнхлэгийн нэг нүд өөр урттай.", "This counts squares. One square is a different length on the two axes.")), (m(v * 10), "units", ("$1$ км нь $1000$ м.", "$1$ km is $1000$ m.")), (m(Q(dy, 1000)), "halfway", ("Энэ нь километрт шилжүүлсэн өндөр. Хэвтээ зайд хуваагаарай.", "That is the height in kilometres. Divide it by the horizontal distance."))],
              (f"Өндрийн өөрчлөлт ${dy}$ м, хэвтээ зай ${dx}$ км буюу ${dx * 1000}$ м. $~\\theta = \\frac{{{dy}}}{{{dx * 1000}}} = {dec(v)}$.", f"The height changes by ${dy}$ m over ${dx}$ km, that is ${dx * 1000}$ m. $~\\theta = \\frac{{{dy}}}{{{dx * 1000}}} = {dec(v)}$."),
              ("Зурагт зам эгц харагдавч хоёр тэнхлэгийн нэгж өөр байна.", "The road looks steep, but the units of the two axes are different."),
              [f"Eq(Rational({dy},{dx}*1000), {S_(v)})"], fig=fig)


@B.kind("multi-step", 2, [(2, 5, 45), (sqrt(3), 4, 60), (3 * sqrt(3), 1, 30)])
def _(x, y, a):
    t = SD("tan", a)
    lo, hi = sp.expand(y - t * x), sp.expand(y + t * x)
    s = L(t)
    co = "" if t == 1 else s
    pr = lambda p, q: f"${L(p)},\\ {L(q)}$"
    return PT(f"$P({L(x)},\\ {y})$ цэгийг дайрч, $x$ тэнхлэгтэй ${a}^\\circ$ хурц өнцөг үүсгэдэг шулуун хоёр бий. Тэдгээр $y$ тэнхлэгийг огтлох цэгүүдийн $y$ координатыг багаас нь эхлэн таслалаар зааглаж бичээрэй.",
              f"Two lines pass through $P({L(x)},\\ {y})$ and make an acute angle of ${a}^\\circ$ with the $x$-axis. Write the $y$-coordinates of the points where they cross the $y$-axis, the smaller one first, separated by a comma.",
              pr(lo, hi), [(f"${L(lo)}$", "one-lost", ("Энэ нь зөвхөн өсдөг шулуун. Буурдаг шулуун ч ижил хурц өнцөг үүсгэнэ.", "That is only the rising line. A falling line makes the same acute angle too.")), (f"${L(hi)}$", "one-lost", ("Энэ нь зөвхөн буурдаг шулуун. Өсдөг шулуун ч ижил хурц өнцөг үүсгэнэ.", "That is only the falling line. A rising line makes the same acute angle too.")), (pr(-t * x, t * x), "start-ignored", ("$P$ цэгийн $y$ координатыг оруулаагүй байна.", "The $y$-coordinate of $P$ is left out."))],
              (f"$~{a}^\\circ = {s}$ тул налалт нь ${s}$ эсвэл $-{s}$. $P$-ээс $y$ тэнхлэг хүртэл $x$-ийн өөрчлөлт ${L(x)}$ байх тул $y$ нь ${L(t * x)}$ нэгжээр багасна эсвэл ихэснэ: ${y} - {L(t * x)} = {L(lo)}$, ${y} + {L(t * x)} = {L(hi)}$.", f"$~{a}^\\circ = {s}$, so the slope is ${s}$ or $-{s}$. Up to the $y$-axis $x$ changes by ${L(x)}$, so $y$ drops or grows by ${L(t * x)}$: ${y} - {L(t * x)} = {L(lo)}$ and ${y} + {L(t * x)} = {L(hi)}$."),
              ("Нэг шулуун өсөж, нөгөө нь буурна. Налалтууд нь эсрэг тэмдэгтэй.", "One line rises and the other falls. Their slopes have opposite signs."),
              [z(f"({y}) - tan(pi*{a}/180)*({sp.sstr(x)})", sp.sstr(lo)), z(f"({y}) + tan(pi*{a}/180)*({sp.sstr(x)})", sp.sstr(hi))])


@B.kind("modelling", 2, [(2, 5, 8, 6), (3, 4, 9, 6), (1, 3, 7, 6)])
def _(d, p, q, r):
    x = Q(d * (r - p), q - r)
    km = lambda v: u(v, "км", "km")
    return PT(f"Замын хэвтээ чиглэлтэй үүсгэх өнцгийн тангенсыг хувиар илэрхийлснийг налуу гэнэ. Уул өөд гарах замын эхний хэсэг хэвтээ чиглэлд ${d}$ км, налуу нь ${p}\\%$. Дараагийн хэсэг нь ${q}\\%$ налуутай. Замын хоёр үзүүрийг холбосон шулууны налуу яг ${r}\\%$ байхын тулд хоёр дахь хэсэг хэвтээ чиглэлд хэдэн километр байх вэ?",
              f"The grade of a road is the tangent of its angle with the horizontal, written as a per cent. The first part of a road up a hill covers ${d}$ km horizontally with a grade of ${p}\\%$. The next part has a grade of ${q}\\%$. How many kilometres must the second part cover horizontally so that the straight line joining the two ends of the road has a grade of exactly ${r}\\%$?",
              km(x), [(km(d), "mean-of-rates", (f"Хоёр хэсэг тэнцүү бол дундаж налуу $\\frac{{{p} + {q}}}{{2}}$ хувь болно. Энэ нь {W(r, 'dat')} тэнцүү биш.", f"With equal parts the grade is $\\frac{{{p} + {q}}}{{2}}$ per cent, and that is not ${r}$.")) if x != d else (km(5 * d), "arith"), (km(Q(d * (q - r), r - p)), "swap-parts", ("Харьцаа урвуу гарчээ. Өндрүүдийг нэмж тэгшитгэл зохиогоорой.", "The ratio is upside down. Add the heights and write an equation.")), (km(d + x), "halfway", ("Энэ нь замын бүтэн хэвтээ урт. Зөвхөн хоёр дахь хэсгийг асуусан.", "That is the horizontal length of the whole road. Only the second part is asked for.")), (km(Q(d * p, q)), "same-height", ("Энэ нь хоёр хэсэг ижил өндөрт гарна гэж үзсэн хариу.", "That answer makes the two parts rise by the same height."))],
              (f"Хоёр дахь хэсэг хэвтээ чиглэлд $x$ км гэе. Өгссөн өндрүүдээр: $0.0{p} \\cdot {d} + 0.0{q}x = 0.0{r}({d} + x)$. Хоёр талыг $100$-аар үржүүлбэл ${p * d} + {q}x = {r * d} + {r}x$, эндээс $x = {L(x)}$.", f"Let the second part cover $x$ km horizontally. The heights give $0.0{p} \\cdot {d} + 0.0{q}x = 0.0{r}({d} + x)$. Multiplying both sides by $100$ gives ${p * d} + {q}x = {r * d} + {r}x$, so $x = {L(x)}$."),
              ("Хэсэг бүрийн өгссөн өндөр нь хэвтээ зай ба тангенсын үржвэр.", "The rise of each part is its horizontal distance times the tangent."),
              [f"Eq(Rational({d * p} + {q}*{x}, {d} + {x}), {r})"])


# the angle of the line, what is done to every point, the new slope over the old one
ST = [(30, 3, ("$y$ координатыг $3$-аар үржүүлж, $x$ координатыг хэвээр үлдээв", "The $y$-coordinate of every point of the line is multiplied by $3$ and the $x$-coordinate stays the same"), "3", 90,
       ("Өнцгийг $3$-аар үржүүлжээ. $3$ дахин өсөх нь өнцөг биш, налалт.", "This multiplies the angle by $3$. It is the slope that becomes $3$ times as large, not the angle.")),
      (60, Q(1, 3), ("$y$ координатыг $3$-т хувааж, $x$ координатыг хэвээр үлдээв", "The $y$-coordinate of every point of the line is divided by $3$ and the $x$-coordinate stays the same"), "\\frac{1}{3}", 20,
       ("Өнцгийг $3$-т хуваажээ. $3$ дахин багасах нь өнцөг биш, налалт.", "This divides the angle by $3$. It is the slope that becomes $3$ times as small, not the angle.")),
      (45, sqrt(3), ("$x$ координатыг $\\sqrt{3}$-т хувааж, $y$ координатыг хэвээр үлдээв", "The $x$-coordinate of every point of the line is divided by $\\sqrt{3}$ and the $y$-coordinate stays the same"), "\\sqrt{3}", 30,
       ("Шулууныг намсна гэж үзжээ. Хэвтээ зай багасахад налалт ихэснэ.", "This makes the line less steep. When the horizontal distance gets smaller, the slope gets larger."))]


@B.kind("figure", 3, [0, 1, 2])
def _(i):
    a, k, (mn, en), ks, bad, why = ST[i]
    t0 = SD("tan", a)
    t1 = sp.radsimp(t0 * k)
    new = {sp.sqrt(3): 60, sqrt(3) / 3: 30}[t1]
    ok(math.degrees(math.atan(float(t0) * float(k))), new)
    up = 5 * min(1.0, 1.1 / float(t0))
    rise = up * float(t0)
    pts = {"A": (0, 0), "x0": (-3, 0), "x1": (6, 0), "l0": (-0.3 * up, -0.3 * rise), "l1": (up, rise), "y0": (-1.8, -0.35 * rise), "y1": (-1.8, 1.05 * rise), "tx": (6.4, 0), "ty": (-1.8, 1.05 * rise + 0.5)}
    ok(an(pts["A"], pts["x1"], pts["l1"]), a)
    fig = geo_fig(pts, [seg("x0", "x1"), seg("y0", "y1"), seg("l0", "l1", color="blue"), note("tx", "x"), note("ty", "y"), ang("A", "x1", "l1", f"{a}°")], show=("A",), height=190)
    return PT(f"Зураг дээрх цэнхэр шулуун $x$ тэнхлэгийг $A$ цэгт ${a}^\\circ$ өнцгөөр огтолно. Шулууны цэг бүрийн {mn}. Гарсан шинэ шулуун $x$ тэнхлэгтэй хэдэн градусын хурц өнцөг үүсгэх вэ?",
              f"The blue line in the figure crosses the $x$-axis at $A$ at an angle of ${a}^\\circ$. {en}. How many degrees is the acute angle that the new line makes with the $x$-axis?",
              dg(new), [(dg(bad), "angle-scaled", why), (dg(a), "no-change", ("Энэ нь анхны өнцөг. Координат өөрчлөгдөхөд налалт бас өөрчлөгдөнө.", "That is the first angle. When the coordinates change, the slope changes too."))]
              + [(dg(15), "angle-scaled", ("Өнцгийг хуваажээ. Өөрчлөгдөх нь эхлээд налалт, түүнээс шинэ өнцгийг олно.", "This divides the angle. Find the new slope first and get the new angle from it.")) if i == 2 else (dg(45), "arith", ("$45^\\circ$ өнцөгтэй шулууны налалт $1$. Шинэ шулууны налалтыг бодоорой.", "A line at $45^\\circ$ has slope $1$. Work out the slope of the new line."))],
              (f"Анхны налалт $~{a}^\\circ = {L(t0)}$. " + ("Хэвтээ өөрчлөлт бүр $\\sqrt{3}$ дахин багасах тул налалт $\\sqrt{3}$ дахин ихэснэ" if i == 2 else f"Босоо өөрчлөлт бүр $3$ дахин {'ихэсч' if i == 0 else 'багасаж'}, хэвтээ нь хэвээр үлдэнэ") + f": ${L(t0)} \\cdot {ks} = {L(t1)}$. $~{new}^\\circ = {L(t1)}$ тул шинэ өнцөг ${new}^\\circ$.",
               f"The first slope is $~{a}^\\circ = {L(t0)}$. " + ("Every horizontal change becomes $\\sqrt{3}$ times as small, so the slope becomes $\\sqrt{3}$ times as large" if i == 2 else f"Every vertical change becomes $3$ times as {'large' if i == 0 else 'small'} and the horizontal change stays the same") + f": ${L(t0)} \\cdot {ks} = {L(t1)}$. Since $~{new}^\\circ = {L(t1)}$, the new angle is ${new}^\\circ$."),
              ("Эхлээд анхны шулууны налалтыг олоорой. Дараа нь налалт хэрхэн өөрчлөгдөхийг бодоорой.", "Find the slope of the first line. Then think about how the slope changes."),
              [z(f"tan(pi*{a}/180)*({sp.sstr(sp.sympify(k))})", f"tan(pi*{new}/180)")], fig=fig)


@B.kind("compare", 2, [(10, 1000, "0.0995", 4), (20, 500, "0.196", 3), (25, 800, "0.2425", 4)])
def _(p, d, s, pl):
    tr("sin", math.degrees(math.atan(p / 100)), s, pl)
    big_, true = Q(p * d, 100), Q(s) * d
    mm = lambda v: u(dec(v), "м", "m")
    return PT(f"Налуу нь ${p}\\%$ гэдэг нь хэвтээ чиглэлтэй үүсгэх $\\theta$ өнцөг нь $~\\theta = {dec(Q(p, 100))}$ гэсэн үг. Машин ийм замаар ${d}$ м явав. Дорж ${d} \\cdot {dec(Q(p, 100))} = {dec(big_)}$ м өгссөн гэж бодов. $\\sin\\theta \\approx {s}$. Доржийн хариу зөв өндрөөс хэдэн метрээр их вэ? Өгсөн утгыг ашиглаж, аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.",
              f"A grade of ${p}\\%$ means that the angle $\\theta$ with the horizontal has $~\\theta = {dec(Q(p, 100))}$. A car drives ${d}$ m along such a road. Dorj says that it climbed ${d} \\cdot {dec(Q(p, 100))} = {dec(big_)}$ m. $\\sin\\theta \\approx {s}$. By how many metres is Dorj's answer greater than the correct height? Use the given value and write a decimal or a whole number.",
              mm(big_ - true), [(mm(true), "halfway", ("Энэ нь зөв өндөр. Доржийн хариутай зөрүүг нь олоорой.", "That is the correct height. Find how much Dorj's answer differs from it.")), (mm(big_), "halfway", ("Энэ нь Доржийн буруу хариу.", "That is Dorj's wrong answer.")), (mm(0), "other-ratio", ("Замын дагуу явсан зай бол гипотенуз. Тангенст хэвтээ зай хэрэгтэй.", "The distance along the road is the hypotenuse. The tangent needs the horizontal distance."))],
              (f"${d}$ м нь гипотенуз тул өгссөн өндөр ${d}\\sin\\theta \\approx {d} \\cdot {s} = {dec(true)}$ м. Зөрүү нь ${dec(big_)} - {dec(true)} = {dec(big_ - true)}$ м.", f"The ${d}$ m is the hypotenuse, so the climb is ${d}\\sin\\theta \\approx {d} \\cdot {s} = {dec(true)}$ m. The difference is ${dec(big_)} - {dec(true)} = {dec(big_ - true)}$ m."),
              ("Машины явсан зай тэгш өнцөгт гурвалжны аль тал вэ?", "Which side of the right triangle did the car drive along?"),
              [f"Eq({d}*Rational({p},100) - {d}*{S_(s)}, {S_(big_ - true)})", f"Abs(N(sin(atan(Rational({p},100)))) - {S_(s)}) < Rational(6, 10000)"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Онцгой өнцгийн яг утга", "Exact values of the special angles"),
         ("$30^\\circ$, $45^\\circ$, $60^\\circ$ өнцгийн яг утгыг ашиглаарай. Хариуг яг утгаар нь, хуваарьт язгуургүй бичнэ.", "Use the exact values for $30^\\circ$, $45^\\circ$ and $60^\\circ$. Give exact answers with no root in a denominator."),
         ("Онцгой гурвалжны яг утгыг язгуур, зэрэг, тэгшитгэл, эргүүлэлттэй хамт хэрэглэх.", "Use the exact values of the special triangles together with roots, powers, equations and rotations."),
         ("Онцгой гурвалжны талуудын харьцаа: $1 : 1 : \\sqrt{2}$ ($45^\\circ$), $1 : \\sqrt{3} : 2$ ($30^\\circ$ ба $60^\\circ$).", "The sides of the special triangles are in the ratios $1 : 1 : \\sqrt{2}$ ($45^\\circ$) and $1 : \\sqrt{3} : 2$ ($30^\\circ$ and $60^\\circ$)."))

RI = [(["\\sin 45^\\circ \\cdot \\cos 45^\\circ", "~30^\\circ \\cdot ~60^\\circ", "\\sin 60^\\circ \\cdot ~30^\\circ", "\\sin 60^\\circ \\cdot \\cos 45^\\circ"], ["sin(pi/4)*cos(pi/4)", "tan(pi/6)*tan(pi/3)", "sin(pi/3)*tan(pi/6)", "sin(pi/3)*cos(pi/4)"], 4, False),
      (["~60^\\circ \\cdot \\sin 60^\\circ", "\\sin 30^\\circ + \\cos 60^\\circ", "\\sin 60^\\circ + ~60^\\circ", "\\sin^2 45^\\circ"], ["tan(pi/3)*sin(pi/3)", "sin(pi/6)+cos(pi/3)", "sin(pi/3)+tan(pi/3)", "sin(pi/4)**2"], 3, False),
      (["\\frac{\\sin 60^\\circ}{~30^\\circ}", "\\cos 30^\\circ + \\cos 60^\\circ", "~60^\\circ - ~30^\\circ", "\\frac{\\sin 45^\\circ}{\\cos 60^\\circ}"], ["sin(pi/3)/tan(pi/6)", "cos(pi/6)+cos(pi/3)", "tan(pi/3)-tan(pi/6)", "sin(pi/4)/cos(pi/3)"], 1, True)]


@C.kind("explain", 1, [0, 1, 2])
def _(i):
    ex, sy, k, rational = RI[i]
    v = [sp.nsimplify(sp.radsimp(sp.simplify(sp.sympify(s)))) for s in sy]
    assert [t.is_rational for t in v].count(rational) == 1 and v[k - 1].is_rational is rational
    T = rows(("Илэрхийлэл", "Expression"), [f"${e}$" for e in ex])
    nm = ("рационал", "rational") if rational else ("иррационал", "irrational")
    ot = ("иррационал", "irrational") if rational else ("рационал", "rational")
    return PT(f"Хүснэгтийн илэрхийллүүдээс нэгнийх нь утга л {nm[0]} тоо. Түүний дугаарыг бичээрэй.{T[0]}",
              f"Only one expression in the table has {'a rational' if rational else 'an irrational'} value. Write its number.{T[1]}",
              f"${k}$", [(f"${j + 1}$", "not-asked", (f"Энэ илэрхийллийн утга ${L(t)}$, {ot[0]} тоо.", f"The value of this expression is ${L(t)}$, {'an irrational' if rational else 'a rational'} number.")) for j, t in enumerate(v) if j + 1 != k],
              ("Утгууд дарааллаараа " + ", ".join(f"${L(t)}$" for t in v) + f". Зөвхөн ${k}$ дугаартай нь {nm[0]}.", "In order, the values are " + ", ".join(f"${L(t)}$" for t in v) + f". Only number ${k}$ is {nm[1]}."),
              ("Үржвэрт хоёр язгуур хураагдаж болно, нийлбэрт хураагдахгүй байж болно. Бүгдийг бодоорой.", "Two roots may cancel in a product and may stay in a sum. Work out every value."),
              [f"Eq(simplify(({sy[k - 1]}) - ({sp.sstr(v[k - 1])})), 0)"])


@C.kind("figure", 2, [(60, 20, 34), (30, 50, 28), (60, 35, 60)])
def _(a, d, k):
    t = SD("tan", a)
    h2 = sp.nsimplify((d * t) ** 2)
    assert k * k < h2 < (k + 1) ** 2
    H = float(d * t)
    pts = {"A": (0, 0), "R": (1.45 * d, 1.45 * H), "F": (2 * d, 0), "p": (d, 0), "q": (1.7 * d, 0), "r": (1.7 * d, .8 * H), "s": (d, .8 * H)}
    fig = two(lambda i: geo_fig(pts, [seg("A", "R"), seg("A", "p", ("%d см", "%d cm")[i] % d), seg("p", "F"), polygon("p", "q", "r", "s", fill=True), seg("p", "s"), seg("s", "r"), seg("r", "q"), ang("A", "p", "R", f"{a}°")], show=("A",), height=230))
    cm = lambda v: u(v, "см", "cm")
    sq_ = f"{d}^2 \\cdot 3" if a == 60 else F_(f"{d}^2", 3)
    return PT(f"Дээврийн өрөөний налуу тааз шалтай $A$ цэгт ${a}^\\circ$ өнцөг үүсгэн нийлнэ. Тэгш өнцөгт хайрцгийг $A$-аас ${d}$ см зайд тавина. Хайрцгийн өндөр нь бүхэл тооны сантиметр бол хамгийн ихдээ хэд байх вэ? Тооны машин бүү ашиглаарай. Зураг дээрх хайрцгийн өндөр зөвхөн жишээ.",
              f"The sloping ceiling of an attic meets the floor at $A$ at an angle of ${a}^\\circ$. A rectangular box is placed ${d}$ cm from $A$. The height of the box is a whole number of centimetres. What is the greatest height it can have? Do not use a calculator. The height of the box in the figure is only an example.",
              cm(k), [(cm(k + 1), "rounding", (f"Дээш тоймлосон байна. ${k + 1}^2 = {(k + 1) ** 2}$ нь зөвшөөрөх өндрийн квадратаас их тул хайрцаг таазанд тулна.", f"That is rounded up. ${k + 1}^2 = {(k + 1) ** 2}$ is more than the square of the space, so the box hits the ceiling.")), (cm(int(d / float(t))), "swap-legs", ("Тангенсыг урвуугаар нь авчээ. Өндөр нь өнцгийн эсрэг орших катет.", "The tangent was turned upside down. The height is the leg opposite the angle.")), (cm(int(d * float(SD("sin", a)))), "other-ratio", ("Синус ашиглажээ. Өгсөн зай бол гипотенуз биш, налсан катет.", "This uses the sine. The given distance is the adjacent leg, not the hypotenuse.")), (cm(d), "arith", ("$45^\\circ$ өнцгийн хариу байна.", "That is the answer for an angle of $45^\\circ$."))],
              (f"$A$-аас ${d}$ см зайд таазны өндөр $h = {d} \\cdot ~{a}^\\circ = {L(d * t)}$ см, $h^2 = {sq_} {'=' if h2.q == 1 else chr(92) + 'approx'} {h2 if h2.q == 1 else round(float(h2))}$. ${k}^2 = {k * k}$, ${k + 1}^2 = {(k + 1) ** 2}$ тул хамгийн их бүхэл өндөр ${k}$ см.", f"At ${d}$ cm from $A$ the ceiling is $h = {d} \\cdot ~{a}^\\circ = {L(d * t)}$ cm high and $h^2 = {sq_} {'=' if h2.q == 1 else chr(92) + 'approx'} {h2 if h2.q == 1 else round(float(h2))}$. ${k}^2 = {k * k}$ and ${k + 1}^2 = {(k + 1) ** 2}$, so the greatest whole height is ${k}$ cm."),
              ("Хайрцгийн $A$ талын дээд ирмэг таазанд хамгийн ойр. Язгуурыг квадратаар нь жишээрэй.", "The top edge on the side of $A$ is nearest to the ceiling. Compare the root by its square."),
              [f"{k} < {d}*tan(pi*{a}/180)", f"{k + 1} > {d}*tan(pi*{a}/180)"], fig=fig)


@C.kind("modelling", 2, [(12, 6, 60), (10, 5 * sqrt(2), 45), (8, 4 * sqrt(3), 30)])
def _(r, h, a):
    assert sp.simplify(r * SD("cos", a) - h) == 0
    t, h = Q(a, 6), sp.sympify(h)
    mn_ = lambda v: u(dec(Q(v)), "минут", "minute" if v == 1 else "minutes")
    wr = [(mn_(a), "halfway", ("Энэ нь зүүний эргэсэн градус. Минутын зүү нэг минутад $6^\\circ$ эргэнэ.", "That is the turn of the hand in degrees. The minute hand turns $6^\\circ$ in a minute."))]
    if a != 45:
        wr.append((mn_(Q(90 - a, 6)), "swap-legs", ("Өнцгийг хэвтээ чиглэлээс хэмжжээ. Зүү босоо байрлалаас эхэлж эргэнэ.", "The angle was measured from the horizontal. The hand starts from the vertical position.")))
    wr += [(mn_(Q(a, 30)), "units", ("$30^\\circ$ тутамд нэг минут гэж тооцжээ. $30^\\circ$ бол $5$ минут.", "This counts one minute for every $30^\\circ$. But $30^\\circ$ is $5$ minutes.")), (mn_(15), "arith", ("$15$ минут өнгөрөхөд зүүний үзүүр төвтэй нэг өндөрт байна.", "After $15$ minutes the tip is at the same height as the centre."))]
    return PT(f"Ханын цагийн минутын зүү ${r}$ см урт. Яг $12{{:}}00$ цагт зүүний үзүүр цагийн төвөөс ${r}$ см дээр байна. Хэдэн минутын дараа үзүүр нь анх удаа төвөөс ${L(h)}$ см дээр байх вэ?",
              f"The minute hand of a wall clock is ${r}$ cm long. At exactly $12{{:}}00$ its tip is ${r}$ cm above the centre of the clock. After how many minutes is the tip for the first time ${L(h)}$ cm above the centre?",
              mn_(t), wr,
              (f"Зүү босоо байрлалаас $\\theta$ өнцгөөр эргэхэд үзүүр нь төвөөс ${r}\\cos\\theta$ см дээр байна. $\\cos\\theta = {L(h / r)}$ тул $\\theta = {a}^\\circ$. Зүү минут тутам $360^\\circ : 60 = 6^\\circ$ эргэх тул ${a} : 6 = {dec(t)}$ минут.", f"When the hand has turned through $\\theta$ from the vertical, its tip is ${r}\\cos\\theta$ cm above the centre. $\\cos\\theta = {L(h / r)}$, so $\\theta = {a}^\\circ$. The hand turns $360^\\circ : 60 = 6^\\circ$ every minute, so it takes ${a} : 6 = {dec(t)}$ minutes."),
              ("Зүү, босоо шулуун хоёр тэгш өнцөгт гурвалжин үүсгэнэ. Гипотенуз нь зүү.", "The hand and the vertical line make a right triangle. The hand is the hypotenuse."),
              [z(f"{r}*cos(pi*{a}/180)", sp.sstr(h)), f"Eq({S_(t)}*6, {a})"])


PW = [("16^{\\sin 30^\\circ} \\cdot 27^{~^2 30^\\circ}", 12, "16^{\\frac{1}{2}} \\cdot 27^{\\frac{1}{3}} = 4 \\cdot 3 = 12", "\\sin 30^\\circ = \\frac{1}{2}$, $~^2 30^\\circ = \\frac{1}{3}", "16**sin(pi/6)*27**(tan(pi/6)**2)",
       [("72", "exp-as-factor", ("Суурийг илтгэгчээр үржүүлжээ. $16^{\\frac{1}{2}}$ бол $16$-ийн язгуур.", "The base was multiplied by the exponent. $16^{\\frac{1}{2}}$ is the square root of $16$.")), ("7", "arith", ("Хоёр зэргийг нэмжээ. Энд үржүүлэх тэмдэг байна.", "The two powers were added. There is a multiplication sign.")), ("36", "exp-as-factor", ("$27^{\\frac{1}{3}}$-ийг $27 : 3$ гэж бодсон байна. Энэ нь куб язгуур.", "This takes $27^{\\frac{1}{3}}$ as $27 : 3$. It is a cube root."))]),
      ("81^{\\cos^2 60^\\circ} \\cdot 8^{~^2 30^\\circ}", 6, "81^{\\frac{1}{4}} \\cdot 8^{\\frac{1}{3}} = 3 \\cdot 2 = 6", "\\cos^2 60^\\circ = \\frac{1}{4}$, $~^2 30^\\circ = \\frac{1}{3}", "81**(cos(pi/3)**2)*8**(tan(pi/6)**2)",
       [("54", "exp-as-factor", ("Суурийг илтгэгчээр үржүүлжээ. $81^{\\frac{1}{4}}$ бол $81$-ийн дөрөвдүгээр зэргийн язгуур.", "The base was multiplied by the exponent. $81^{\\frac{1}{4}}$ is the fourth root of $81$.")), ("5", "arith", ("Хоёр зэргийг нэмжээ. Энд үржүүлэх тэмдэг байна.", "The two powers were added. There is a multiplication sign.")), ("18", "square-lost", ("$\\cos 60^\\circ$-ын квадратыг орхиж, $81^{\\frac{1}{2}} = 9$ гэж авчээ.", "The square of $\\cos 60^\\circ$ was left out, which gives $81^{\\frac{1}{2}} = 9$."))]),
      ("25^{\\cos 60^\\circ} + 16^{\\cos^2 30^\\circ}", 13, "25^{\\frac{1}{2}} + 16^{\\frac{3}{4}} = 5 + 8 = 13", "\\cos 60^\\circ = \\frac{1}{2}$, $\\cos^2 30^\\circ = \\frac{3}{4}", "25**cos(pi/3)+16**(cos(pi/6)**2)",
       [("24.5", "exp-as-factor", ("Суурийг илтгэгчээр үржүүлжээ. $25^{\\frac{1}{2}}$ бол $25$-ын язгуур.", "The base was multiplied by the exponent. $25^{\\frac{1}{2}}$ is the square root of $25$.")), ("40", "arith", ("Хоёр зэргийг үржүүлжээ. Энд нэмэх тэмдэг байна.", "The two powers were multiplied. There is a plus sign.")), ("7", "numerator-lost", ("$16^{\\frac{1}{4}} = 2$ гэж бодоод, куб зэрэгт дэвшүүлэхээ мартжээ.", "This uses $16^{\\frac{1}{4}} = 2$ and forgets to cube it."))])]


@C.kind("recall", 2, [0, 1, 2])
def _(i):
    e, v, w, x, c, wr = PW[i]
    return PT(f"${e}$ илэрхийллийн утгыг олоорой.", f"Find the value of ${e}$.", f"${v}$", [(f"${a}$", b, d_) for a, b, d_ in wr],
              (f"${x}$. Иймд ${w}$.", f"${x}$. So ${w}$."),
              ("Илтгэгч бүрийг эхэлж тоогоор бичээрэй. Бутархай илтгэгч нь язгуур.", "First write each exponent as a number. A fractional exponent is a root."), [z(c, v)])


@C.kind("figure", 2, [(3, 4, 30), (2, 3, 60), (4, 5, 45)])
def _(a, b, al):
    s = SD("sin", al)
    S = sp.radsimp(a * b / s)
    A_, si, co = math.radians(al), math.sin(math.radians(al)), math.cos(math.radians(al))
    # the first strip lies between y = 0 and y = a; the second runs at the angle al and is b wide
    at = lambda x0, y: (x0 + y * co / si, y)
    w = b / si
    lo, hi = -0.55 * a, 1.55 * a
    L0, R0 = min(at(0, lo)[0], 0) - 1.8, max(at(w, hi)[0], w) + 1.8
    pts = {"a0": (L0, 0), "a1": (R0, 0), "b0": (L0, a), "b1": (R0, a), "c0": at(0, lo), "c1": at(0, hi), "d0": at(w, lo), "d1": at(w, hi),
           "p": (0, 0), "q": (w, 0), "r": at(w, a), "s": at(0, a), "u": (L0 + .5, 0), "v": (L0 + .5, a)}
    m0 = at(0, 1.35 * a)
    pts["g"], pts["h"] = m0, (m0[0] + b * si, m0[1] - b * co)
    ok(dist(pts["g"], pts["h"]), b), ok(an(pts["p"], pts["q"], pts["s"]), al)
    fig = geo_fig(pts, [polygon("p", "q", "r", "s", fill=True), seg("a0", "a1"), seg("b0", "b1"), seg("c0", "c1", color="blue"), seg("d0", "d1", color="blue"),
                        seg("u", "v", a, dashed=True), seg("g", "h", b, dashed=True), ang("p", "q", "s", f"{al}°")], height=190)
    cm = lambda v: u(v, "см²", "cm²")
    return PT(f"${a}$ см ба ${b}$ см өргөнтэй хоёр цаасан туузыг ${al}^\\circ$ өнцгөөр огтлолцуулан тавив. Тасархай хэрчмүүд нь туузуудын өргөн. Давхарласан хэсгийн (будсан) талбайг олоорой.",
              f"Two strips of paper, ${a}$ cm and ${b}$ cm wide, lie across each other at an angle of ${al}^\\circ$. The dashed segments are the widths of the strips. Find the area of the overlap (shaded).",
              cm(S), [(cm(a * b), "right-angle-taken", ("Туузууд тэгш өнцгөөр огтлолцсон үеийн талбай байна.", "That would be the area if the strips crossed at a right angle.")), (cm(sp.radsimp(a * b * s)), "multiply-not-divide", ("Синусаар үржүүлжээ. Параллелограммын тал нь туузны өргөнөөс урт тул хуваах ёстой.", "This multiplies by the sine. The side of the parallelogram is longer than the width of the strip, so you must divide.")), (cm(sp.radsimp(a * b / s ** 2)), "side-as-height", ("Параллелограммын хоёр талыг үржүүлжээ. Талыг түүнд буусан өндрөөр үржүүлнэ.", "This multiplies the two sides of the parallelogram. Multiply a side by the height onto it."))],
              (f"Давхарласан хэсэг параллелограмм. Хэвтээ туузын дагуух тал нь нөгөө туузын өргөнөөр тодорхойлогдоно: ${b} : \\sin {al}^\\circ = {L(sp.radsimp(b / s))}$ см. Энэ талд буусан өндөр ${a}$ см. Талбай ${a} \\cdot {L(sp.radsimp(b / s))} = {L(S)}$ см².", f"The overlap is a parallelogram. Its side along the horizontal strip comes from the width of the other strip: ${b} : \\sin {al}^\\circ = {L(sp.radsimp(b / s))}$ cm. The height onto this side is ${a}$ cm. The area is ${a} \\cdot {L(sp.radsimp(b / s))} = {L(S)}$ cm²."),
              ("Давхарласан хэсгийн нэг тал нь гипотенуз, туузын өргөн нь катет болох тэгш өнцөгт гурвалжныг олоорой.", "Find a right triangle in which a side of the overlap is the hypotenuse and the width of a strip is a leg."),
              [z(f"{a}*{b}/sin(pi*{al}/180)", sp.sstr(S))], fig=fig)


TR = [("x^2 - (1 + \\sqrt{3})x$ $+ \\sqrt{3} = 0", "(x - 1)(x - \\sqrt{3}) = 0", (45, 60), "x**2-(1+sqrt(3))*x+sqrt(3)"),
      ("3x^2 - 4\\sqrt{3}x + 3 = 0", "(3x - \\sqrt{3})(x - \\sqrt{3}) = 0", (30, 60), "3*x**2-4*sqrt(3)*x+3"),
      ("3x^2 - (3 + \\sqrt{3})x$ $+ \\sqrt{3} = 0", "(x - 1)(3x - \\sqrt{3}) = 0", (30, 45), "3*x**2-(3+sqrt(3))*x+sqrt(3)")]


@C.kind("multi-step", 3, [0, 1, 2])
def _(i):
    e, fac, (a, b), s = TR[i]
    r = [L(SD("tan", v)) for v in (a, b)]
    return PT(f"$\\alpha$ ба $\\beta$ хурц өнцөг. ${e}$ тэгшитгэлийн хоёр шийд нь $~\\alpha$ ба $~\\beta$. $\\alpha + \\beta$ хэдэн градус вэ?",
              f"$\\alpha$ and $\\beta$ are acute angles. The two solutions of the equation ${e}$ are $~\\alpha$ and $~\\beta$. How many degrees is $\\alpha + \\beta$?",
              dg(a + b), [(dg(a), "halfway", ("Энэ нь нэг өнцөг. Хоёр өнцгийн нийлбэрийг олоорой.", "That is one of the angles. Find the sum of the two.")), (dg(b), "halfway", ("Энэ нь нэг өнцөг. Хоёр өнцгийн нийлбэрийг олоорой.", "That is one of the angles. Find the sum of the two.")), (dg(b - a), "arith", ("Энэ нь хоёр өнцгийн ялгавар.", "That is the difference of the two angles.")), *([(dg(45), "arith", ("Энэ нь хоёр өнцгийн дундаж. Нийлбэрийг олоорой.", "That is the mean of the two angles. Find the sum."))] if a + b == 90 else []), (dg(180 - a - b), "arith", ("Энэ нь гурвалжны гурав дахь өнцөг байх байсан.", "That would be the third angle of a triangle."))],
              (f"Үржигдэхүүн болгон задалбал ${fac}$. Шийдүүд нь ${r[0]}$ ба ${r[1]}$. $~{a}^\\circ = {r[0]}$, $~{b}^\\circ = {r[1]}$ тул нийлбэр ${a}^\\circ + {b}^\\circ = {a + b}^\\circ$.", f"Factoring gives ${fac}$. The solutions are ${r[0]}$ and ${r[1]}$. $~{a}^\\circ = {r[0]}$ and $~{b}^\\circ = {r[1]}$, so the sum is ${a}^\\circ + {b}^\\circ = {a + b}^\\circ$."),
              ("Онцгой өнцгийн тангенсууд энэ тэгшитгэлийг хангаж байна уу?", "Do the tangents of the special angles satisfy this equation?"),
              [z(re.sub(r"\bx\b", f"tan(pi*{v}/180)", s), 0) for v in (a, b)])


@C.kind("multi-step", 3, [((sqrt(3), 1), 2, 30, 30), ((3 * sqrt(3), 3), 6, 30, 15), ((2 * sqrt(2), 2 * sqrt(2)), 4, 45, -15)])
def _(p, r, a, t):
    b = a + t
    q = (r * SD("cos", b), r * SD("sin", b))
    P_ = lambda v: "$(" + L(v[0]) + ",\\ " + L(v[1]) + ")$"
    ccw = t > 0
    back = {30: (2, Integer(0)), 15: None, -15: None}[t]
    wr = [(P_((q[0] / r, q[1] / r)), "radius-lost", (f"Энэ цэг $O$-оос $1$ нэгж зайд байна. Эргүүлэхэд $OP = {r}$ зай хэвээр үлдэнэ.", f"This point is at distance $1$ from $O$. A rotation keeps the distance $OP = {r}$."))]
    wr += [(P_((q[1], q[0])), "swap-legs", ("Синус, косинусыг сольжээ. $x$ координат нь өнцөгт налсан катет.", "Sine and cosine are swapped. The $x$-coordinate is the leg adjacent to the angle.")), (P_((-p[1], p[0])), "arith", ("Энэ нь $90^\\circ$ эргүүлсэн цэг.", "That is the point turned through $90^\\circ$.")), (P_((p[0], -p[1])), "arith", ("Энэ нь $x$ тэнхлэгийн хувьд тэгш хэмтэй цэг.", "That is the reflection in the $x$-axis."))]
    wr = [w for w in wr if w[0] != P_(p)]
    return PT(f"$P({L(p[0])},\\ {L(p[1])})$ цэгийг координатын эх $O$-г тойруулан цагийн зүүний {'эсрэг' if ccw else 'дагуу'} ${abs(t)}^\\circ$ эргүүлэв. Шинэ цэгийн координатыг яг утгаар нь бичээрэй.",
              f"The point $P({L(p[0])},\\ {L(p[1])})$ is rotated {'counterclockwise' if ccw else 'clockwise'} about the origin $O$ through ${abs(t)}^\\circ$. Write the exact coordinates of the new point.",
              P_(q), wr,
              (f"$OP = {r}$. $OP$ нь $x$ тэнхлэгтэй ${a}^\\circ$ өнцөг үүсгэнэ, учир нь $~{a}^\\circ = {L(SD('tan', a))}$. Эргүүлсний дараа өнцөг ${b}^\\circ$ болно. $x = {r}\\cos {b}^\\circ = {L(q[0])}$, $y = {r}\\sin {b}^\\circ = {L(q[1])}$.", f"$OP = {r}$. $OP$ makes an angle of ${a}^\\circ$ with the $x$-axis, because $~{a}^\\circ = {L(SD('tan', a))}$. After the rotation the angle is ${b}^\\circ$. $x = {r}\\cos {b}^\\circ = {L(q[0])}$ and $y = {r}\\sin {b}^\\circ = {L(q[1])}$."),
              ("Эхлээд $OP$-ийн урт ба $x$ тэнхлэгтэй үүсгэх өнцгийг олоорой.", "First find the length of $OP$ and its angle with the $x$-axis."),
              [z(f"({sp.sstr(p[0])})*cos(pi*{t}/180)-({sp.sstr(p[1])})*sin(pi*{t}/180)", sp.sstr(q[0])), z(f"({sp.sstr(p[0])})*sin(pi*{t}/180)+({sp.sstr(p[1])})*cos(pi*{t}/180)", sp.sstr(q[1]))])


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Гүйцээлт өнцөг", "Complementary angles"),
          ("Тэгш өнцөгт гурвалжны хоёр хурц өнцгийн нийлбэр $90^\\circ$. Нэгнийх нь эсрэг орших катет нөгөөд нь налсан катет болно.", "The two acute angles of a right triangle add up to $90^\\circ$. The leg opposite one of them is adjacent to the other."),
          ("Синусыг гүйцээлт өнцгийн косинус болгож, нуугдсан тэгш өнцгийг таних.", "Turn a sine into the cosine of the complement and notice a hidden right angle."),
          ("$\\sin\\theta = \\cos(90^\\circ - \\theta)$, $~\\theta \\cdot ~(90^\\circ - \\theta) = 1$.".replace("~", "\\text{tg}\\,"), "$\\sin\\theta = \\cos(90^\\circ - \\theta)$, $~\\theta \\cdot ~(90^\\circ - \\theta) = 1$.".replace("~", "\\text{tan}\\,")))

_e = lambda mn, en: (mn, en)
TF = [([("\\sin 25^\\circ = \\cos 65^\\circ", "sin(25*d)-cos(65*d)", _e("$25^\\circ + 65^\\circ = 90^\\circ$ тул энэ үнэн.", "$25^\\circ + 65^\\circ = 90^\\circ$, so this is true.")),
        ("~40^\\circ \\cdot ~50^\\circ = 1", "tan(40*d)*tan(50*d)-1", _e("Гүйцээлт өнцгүүдийн тангенс урвуу тоонууд тул энэ үнэн.", "The tangents of complementary angles are reciprocals, so this is true.")),
        ("\\sin^2 35^\\circ + \\sin^2 55^\\circ = 1", "sin(35*d)**2+sin(55*d)**2-1", _e("$\\sin 55^\\circ = \\cos 35^\\circ$ тул энэ нь Пифагорын теорем, үнэн.", "$\\sin 55^\\circ = \\cos 35^\\circ$, so this is the Pythagorean theorem and it is true.")),
        ("\\sin 20^\\circ + \\cos 70^\\circ = 1", "sin(20*d)+cos(70*d)-1", None)], 4, False,
       ("$\\cos 70^\\circ = \\sin 20^\\circ$ тул зүүн тал $2\\sin 20^\\circ$. $\\sin 20^\\circ < \\sin 30^\\circ = \\frac{1}{2}$ тул нийлбэр $1$-ээс бага. Бусад гурав нь гүйцээлт өнцгийн дүрмээр үнэн.", "$\\cos 70^\\circ = \\sin 20^\\circ$, so the left side is $2\\sin 20^\\circ$. Since $\\sin 20^\\circ < \\sin 30^\\circ = \\frac{1}{2}$, it is less than $1$. The other three are true by the rules for complementary angles.")),
      ([("\\cos 18^\\circ = \\sin 72^\\circ", "cos(18*d)-sin(72*d)", _e("$18^\\circ + 72^\\circ = 90^\\circ$ тул энэ үнэн.", "$18^\\circ + 72^\\circ = 90^\\circ$, so this is true.")),
        ("~25^\\circ = \\frac{1}{~65^\\circ}", "tan(25*d)-1/tan(65*d)", _e("Гүйцээлт өнцгүүдийн тангенс урвуу тоонууд тул энэ үнэн.", "The tangents of complementary angles are reciprocals, so this is true.")),
        ("~20^\\circ + ~70^\\circ = 1", "tan(20*d)+tan(70*d)-1", None),
        ("\\cos^2 15^\\circ + \\cos^2 75^\\circ = 1", "cos(15*d)**2+cos(75*d)**2-1", _e("$\\cos 75^\\circ = \\sin 15^\\circ$ тул энэ нь Пифагорын теорем, үнэн.", "$\\cos 75^\\circ = \\sin 15^\\circ$, so this is the Pythagorean theorem and it is true."))], 3, False,
       ("$70^\\circ > 45^\\circ$ тул $~70^\\circ > ~45^\\circ = 1$. Тиймээс $~20^\\circ + ~70^\\circ$ нийлбэр $1$-ээс их. Харин үржвэр нь $1$. Бусад гурав нь үнэн.", "$70^\\circ > 45^\\circ$, so $~70^\\circ > ~45^\\circ = 1$ and the sum $~20^\\circ + ~70^\\circ$ is greater than $1$. It is the product that equals $1$. The other three are true.")),
      ([("\\sin 40^\\circ = \\cos 40^\\circ", "sin(40*d)-cos(40*d)", _e("Синус ба косинус зөвхөн $45^\\circ$ үед тэнцүү.", "Sine and cosine of the same acute angle are equal only at $45^\\circ$.")),
        ("\\sin^2 20^\\circ + \\cos^2 70^\\circ = 1", "sin(20*d)**2+cos(70*d)**2-1", _e("$\\cos 70^\\circ = \\sin 20^\\circ$ тул зүүн тал $2\\sin^2 20^\\circ$, $1$-ээс бага.", "$\\cos 70^\\circ = \\sin 20^\\circ$, so the left side is $2\\sin^2 20^\\circ$, less than $1$.")),
        ("~35^\\circ = \\frac{1}{~55^\\circ}", "tan(35*d)-1/tan(55*d)", None),
        ("\\sin 15^\\circ + \\sin 75^\\circ = 1", "sin(15*d)+sin(75*d)-1", _e("$\\sin 75^\\circ = \\cos 15^\\circ$. Хоёр катетын нийлбэр гипотенузаас их тул нийлбэр $1$-ээс их.", "$\\sin 75^\\circ = \\cos 15^\\circ$. Two legs together are longer than the hypotenuse, so the sum is greater than $1$."))], 3, True,
       ("$35^\\circ + 55^\\circ = 90^\\circ$ тул нэгнийх нь эсрэг орших катет нөгөөгийнхөө налсан катет: $~35^\\circ \\cdot ~55^\\circ = 1$. Бусад гурав нь худал.", "$35^\\circ + 55^\\circ = 90^\\circ$, so the leg opposite one angle is adjacent to the other: $~35^\\circ \\cdot ~55^\\circ = 1$. The other three are false."))]


@D_.kind("recall", 1, [0, 1, 2])
def _(i):
    R_, k, true_, why = TF[i]
    val = [abs(float(sp.sympify(r[1], locals={"d": sp.pi / 180}).evalf())) for r in R_]
    assert [v < 1e-9 for v in val] == [(j + 1 == k) == true_ for j in range(4)]
    T = rows(("Тэнцэтгэл", "Equality"), [f"${r[0]}$" for r in R_])
    a = ("Хүснэгтийн нэг тэнцэтгэл л {}. Түүний дугаарыг бичээрэй. Тооны машин бүү ашиглаарай.".format("үнэн" if true_ else "худал"), "Only one equality in the table is {}. Write its number. Do not use a calculator.".format("true" if true_ else "false"))
    e = R_[k - 1][1].replace("*d", "*pi/180")
    return PT(a[0] + T[0], a[1] + T[1], f"${k}$", [(f"${j + 1}$", "not-asked", r[2]) for j, r in enumerate(R_) if r[2]], why,
              ("Нэг өнцгийн харьцааг гүйцээлт өнцгийнх нь харьцаагаар солиод үзээрэй.", "Replace a ratio of one angle by the ratio of its complement."),
              [f"Abs(N({e})) {'<' if true_ else '>'} {'10**(-9)' if true_ else 'Rational(1,10)'}"])


@D_.kind("figure", 2, [(34, 28, "left"), (20, 55, "right"), (50, 20, "left")])
def _(d_, x, side):
    left = side == "left"
    assert x == ((90 - d_) // 2 if left else (90 + d_) // 2)
    fs, fc = (lambda t: math.sin(math.radians(t))), (lambda t: math.cos(math.radians(t)))
    assert abs(fs(x) - fc(90 - x)) < 1e-9
    a, b = curve(fs, (0, 90), (0, 1)), curve(fc, (0, 90), (0, 1))
    y = 90 - x
    return PT(f"Зурагт $0 \\le x \\le 90$ үеийн $y = \\sin x^\\circ$ (улбар шар) ба $y = \\cos x^\\circ$ (цэнхэр) функцийн график байна. Хэвтээ шулуун синусын графикийг $A$, косинусын графикийг $B$ цэгт огтолно. $A$ цэг $B$-ээс {'зүүн' if left else 'баруун'} талд, $AB = {d_}$ нэгж. $A$ цэгийн $x$ координатыг олоорой.",
              f"The figure shows the graphs of $y = \\sin x^\\circ$ (orange) and $y = \\cos x^\\circ$ (blue) for $0 \\le x \\le 90$. A horizontal line meets the sine graph at $A$ and the cosine graph at $B$. $A$ is to the {side} of $B$ and $AB = {d_}$ units. Find the $x$-coordinate of $A$.",
              f"${x}$", [(f"${y}$", "swap-legs", ("Энэ нь $B$ цэгийн $x$ координат.", "That is the $x$-coordinate of $B$.")), (f"${90 - d_}$", "halfway", ("$90$-ээс зайг хасаад зогсжээ. Хоёр координатын нийлбэр $90$.", "This only subtracts the distance from $90$. The two coordinates add up to $90$.")), (f"${Q(d_, 2)}$", "arith", ("Зайн хагасыг тэгээс тоолжээ. Хоёр цэг $45$-аас ижил зайд байна.", "Half of the distance was counted from zero. The two points are equally far from $45$.")), ("$45$", "arith", ("$x = 45$ үед хоёр график огтлолцох тул $AB = 0$ болно.", "At $x = 45$ the two graphs cross, so $AB$ would be $0$."))],
              (f"Өндөр нь тэнцүү тул $\\sin a^\\circ = \\cos b^\\circ$, иймд $a + b = 90$. {'$b - a' if left else '$a - b'} = {d_}$. Хоёр тэгшитгэлээс $a = {x}$, $b = {y}$.", f"The heights are equal, so $\\sin a^\\circ = \\cos b^\\circ$ and $a + b = 90$. Also {'$b - a' if left else '$a - b'} = {d_}$. The two equations give $a = {x}$, $b = {y}$."),
              ("$A(a,\\ y)$, $B(b,\\ y)$ гэвэл $\\sin a^\\circ = \\cos b^\\circ$. $a$ ба $b$ ямар холбоотой вэ?", "Call the points $A(a,\\ y)$ and $B(b,\\ y)$. Then $\\sin a^\\circ = \\cos b^\\circ$. How are $a$ and $b$ related?"),
              [z(f"sin(pi*{x}/180)", f"cos(pi*{y}/180)"), f"Eq(Abs({y}-{x}), {d_})"],
              fig=plane(x=(0, 90), y=(0, 1), xStep=10, yStep=0.2, data=True, paths=a + b, blue=list(range(len(a), len(a) + len(b)))))


HR = [("BC = 10$, $AC = 24", "$AB$ талыг", "$AB$", 26, "$AB = \\sqrt{10^2 + 24^2} = 26$", "sqrt(10**2+24**2)", [(34, "legs-added", ("Хоёр катетыг нэмжээ. Гипотенуз тэдний нийлбэрээс богино.", "The two legs were added. The hypotenuse is shorter than their sum.")), (676, "root-lost", ("Энэ нь $AB^2$. Язгуур гаргаарай.", "That is $AB^2$. Take the square root.")), (14, "arith", ("Хоёр талыг хасжээ. Пифагорын теоремыг хэрэглээрэй.", "The sides were subtracted. Use the Pythagorean theorem."))]),
      ("AB = 17$, $BC = 8", "$AC$ талыг", "$AC$", 15, "$AC = \\sqrt{17^2 - 8^2} = 15$", "sqrt(17**2-8**2)", [(9, "arith", ("Хоёр талыг хасжээ. Квадратуудыг нь хасна.", "The sides were subtracted. Subtract their squares.")), (225, "root-lost", ("Энэ нь $AC^2$. Язгуур гаргаарай.", "That is $AC^2$. Take the square root.")), (25, "legs-added", ("Хоёр талыг нэмжээ.", "The two sides were added."))]),
      ("AB = 25$, $AC = 7", "гурвалжны талбайг", "the area of the triangle", 84, "$BC = \\sqrt{25^2 - 7^2} = 24$, талбай $\\frac{7 \\cdot 24}{2} = 84$|$BC = \\sqrt{25^2 - 7^2} = 24$ and the area is $\\frac{7 \\cdot 24}{2} = 84$", "7*sqrt(25**2-7**2)/2", [(168, "half-lost", ("Хоёр катетын үржвэрийг $2$-т хуваах ёстой.", "The product of the legs must be divided by $2$.")), (24, "halfway", ("Энэ нь $BC$ тал. Талбайг олоорой.", "That is the side $BC$. Find the area.")), (Q(175, 2), "arith", ("$AB$ бол гипотенуз. Талбайд хоёр катет хэрэгтэй.", "$AB$ is the hypotenuse. The area needs the two legs."))])]


@D_.kind("multi-step", 2, [0, 1, 2])
def _(i):
    g, am, ae, v, w, c, wr = HR[i]
    wm, we = w.split("|") if "|" in w else (w, w)
    return PT(f"$ABC$ гурвалжны $A$ ба $B$ хурц өнцөг бөгөөд $\\sin A = \\cos B$. ${g}$. {am[0].upper() + am[1:] if am[0] != '$' else am} олоорой.",
              f"In triangle $ABC$ the angles $A$ and $B$ are acute and $\\sin A = \\cos B$. ${g}$. Find {ae}.",
              f"${v}$", [(f"${L(a)}$", b, d_) for a, b, d_ in wr],
              (f"$\\cos B = \\sin(90^\\circ - B)$ тул $A = 90^\\circ - B$, өөрөөр хэлбэл $A + B = 90^\\circ$, $C = 90^\\circ$. Гипотенуз нь $AB$. {wm}.", f"$\\cos B = \\sin(90^\\circ - B)$, so $A = 90^\\circ - B$, that is, $A + B = 90^\\circ$ and $C = 90^\\circ$. The hypotenuse is $AB$. {we}."),
              ("Өгсөн тэнцэтгэлээс $A$ ба $B$ өнцгийн нийлбэрийг олоорой.", "Use the given equality to find the sum of the angles $A$ and $B$."), [f"Eq({c}, {v})"])


@D_.kind("figure", 2, [(3, 4), (1, 2), (1, 3)])
def _(a, b):
    c2 = a * a + b * b
    r = Q(a * b, c2)
    al = math.degrees(math.atan2(a, b))
    c = sqrt(c2)
    fig = rtri(al, float(c), (None, a, b), 0, "ABC")
    val = SD
    return PT("Зурагт $\\angle C = 90^\\circ$. $\\sin A$, $\\cos A$, $~A$, $\\sin B$, $\\cos B$, $~B$ гэсэн зургаан тооны үржвэрийг бутархайгаар бичээрэй.",
              "In the figure $\\angle C = 90^\\circ$. Write the product of the six numbers $\\sin A$, $\\cos A$, $~A$, $\\sin B$, $\\cos B$, $~B$ as a fraction.",
              f"${L(r ** 2)}$", [(f"${L(r)}$", "square-lost", ("$\\sin A \\cdot \\cos A$ үржвэр хоёр удаа орно.", "The product $\\sin A \\cdot \\cos A$ comes in twice.")), ("$1$", "partial-cancel", ("Зөвхөн тангенсуудын үржвэр $1$. Синус, косинусууд үлдэнэ.", "Only the product of the tangents is $1$. The sines and cosines are left.")), (f"${L(Q(a * b, c2) * 2)}$", "arith", ("Хоёр ижил үржвэрийг нэмжээ. Үржүүлэх ёстой.", "The two equal products were added. They must be multiplied.")), (f"${L(Q(a, b))}$", "arith", ("Энэ нь зөвхөн $~A$. Зургаан тоог бүгдийг үржүүлээрэй.", "That is only $~A$. Multiply all six numbers."))],
              (f"$~A \\cdot ~B = 1$, $\\sin B = \\cos A$, $\\cos B = \\sin A$. Үржвэр нь $(\\sin A \\cdot \\cos A)^2$. $AB^2 = {a}^2 + {b}^2 = {c2}$ тул $\\sin A \\cdot \\cos A = \\frac{{{a} \\cdot {b}}}{{{c2}}} = {L(r)}$, квадрат нь ${L(r ** 2)}$.", f"$~A \\cdot ~B = 1$, $\\sin B = \\cos A$ and $\\cos B = \\sin A$. So the product is $(\\sin A \\cdot \\cos A)^2$. $AB^2 = {a}^2 + {b}^2 = {c2}$ gives $\\sin A \\cdot \\cos A = \\frac{{{a} \\cdot {b}}}{{{c2}}} = {L(r)}$, and its square is ${L(r ** 2)}$."),
              ("Тооцоолохоосоо өмнө тэнцүү тоонууд ба урвуу тоонуудыг хослоорой.", "Before you calculate, pair the equal numbers and the reciprocals."),
              [z(f"sin(t)*cos(t)*tan(t)*cos(t)*sin(t)/tan(t)".replace("(t)", f"(atan(Rational({a},{b})))"), S_(r ** 2))], fig=fig)


@D_.kind("figure", 3, [(13, 6, Q(2, 3)), (25, 12, Q(3, 4)), (10, 3, Q(1, 3))])
def _(c, h, t):
    assert t + 1 / t == Q(c, h)
    A0, H0 = (0, 0), float(h / t)
    pts = {"A": A0, "B": (c, 0), "H": (H0, 0), "C": (H0, h)}
    ok(an(pts["C"], pts["A"], pts["B"]), 90)
    fig = geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("C", "H", h, dashed=True), ang("C", "A", "B", right=True), ang("H", "C", "A", right=True)], show="ABCH", height=170)
    n_ = lambda v: f"${L(v)}$"
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $CH$ нь гипотенузад буусан өндөр. $AB = {c}$, $CH = {h}$. $~A + ~B$ нийлбэрийг бутархайгаар бичээрэй.",
              f"In triangle $ABC$, $\\angle C = 90^\\circ$ and $CH$ is the altitude to the hypotenuse. $AB = {c}$ and $CH = {h}$. Write the sum $~A + ~B$ as a fraction.",
              n_(Q(c, h)), [(n_(Q(h, c)), "swap-legs", ("Бутархай урвуугаараа гарчээ.", "The fraction is upside down.")), ("$1$", "sum-product", ("Хоёр тангенсын үржвэр $1$, нийлбэр нь биш.", "The product of the two tangents is $1$, not the sum.")), (n_(Q(4 * h, c)), "midpoint-taken", ("$H$-г $AB$-гийн дундаж цэг гэж үзжээ. Зурагт тийм биш.", "This takes $H$ as the midpoint of $AB$. In the figure it is not.")), (n_(Q(2 * h, c)), "arith", ("Хоёр тангенсын хуваарь $AH$ ба $HB$, бүтэн $AB$ биш.", "The denominators of the two tangents are $AH$ and $HB$, not the whole of $AB$."))],
              (f"$\\angle A + \\angle B = 90^\\circ$ тул $\\angle ACH = \\angle B$, $\\angle BCH = \\angle A$. $CAH$ гурвалжнаас $~B = \\frac{{AH}}{{CH}}$, $CBH$ гурвалжнаас $~A = \\frac{{HB}}{{CH}}$. Нийлбэр нь $\\frac{{AH + HB}}{{CH}} = \\frac{{AB}}{{CH}} = {L(Q(c, h))}$.", f"$\\angle A + \\angle B = 90^\\circ$, so $\\angle ACH = \\angle B$ and $\\angle BCH = \\angle A$. In triangle $CAH$, $~B = \\frac{{AH}}{{CH}}$, and in triangle $CBH$, $~A = \\frac{{HB}}{{CH}}$. The sum is $\\frac{{AH + HB}}{{CH}} = \\frac{{AB}}{{CH}} = {L(Q(c, h))}$."),
              ("$\\angle ACH$ ба $\\angle BCH$ өнцгийг $A$, $B$ өнцөгтэй жишээрэй. Хоёр бутархайг ижил хуваарьтай болгоно.", "Compare $\\angle ACH$ and $\\angle BCH$ with the angles $A$ and $B$. That gives two fractions with the same denominator."),
              [f"Eq({S_(t)} + 1/{S_(t)}, Rational({c},{h}))"], fig=fig)


@D_.kind("multi-step", 3, [("10 - 2x", -2, 10, (-8,), 10), ("20 + 3x", 3, 20, (7,), -10), ("18 - x", -1, 18, (-8, 9), None)])
def _(e, b, c, good, bad):
    X_ = sp.symbols("x")
    sol = sorted(sp.solve(X_ ** 2 + b * X_ + c - 90, X_))
    acute = [s for s in sol if 0 < s * s < 90 and 0 < c + b * s < 90]
    assert tuple(acute) == good and (bad is None or bad in sol)
    f = f"x^2 {'-' if b < 0 else '+'} {'' if abs(b) == 1 else abs(b)}x - {90 - c} = 0"
    a = "$" + ",\\ ".join(map(str, good)) + "$"
    chk = lambda s: (f"$x = {s}$ үед өнцгүүд ${s * s}^\\circ$ ба ${c + b * s}^\\circ$", f"for $x = {s}$ the angles are ${s * s}^\\circ$ and ${c + b * s}^\\circ$")
    if bad is not None:
        wr = [("$" + ",\\ ".join(map(str, sol)) + "$", "root-not-checked", (f"$x = {bad}$ үед $x^2 = {bad * bad}$ болж, хурц өнцөг гарахгүй.", f"For $x = {bad}$ we get $x^2 = {bad * bad}$, which is not an acute angle.")), (f"${bad}$", "root-not-checked", (f"$x = {bad}$ үед $x^2 = {bad * bad}$ болж, хурц өнцөг гарахгүй.", f"For $x = {bad}$ we get $x^2 = {bad * bad}$, which is not an acute angle.")), (f"${-good[0]}$", "sign", ("Шийдийн тэмдгийг дахин шалгаарай.", "Check the sign of the solution again."))]
        end = (f"{chk(good[0])[0]}: хоёулаа хурц. $x = {bad}$ үед ${bad * bad}^\\circ$ гарах тул тохирохгүй. Иймд $x = {good[0]}$.", f"F{chk(good[0])[1][1:]}, both acute. For $x = {bad}$ one angle would be ${bad * bad}^\\circ$, so it does not fit. So $x = {good[0]}$.")
    else:
        wr = [(f"${good[1]}$", "root-lost", (f"Сөрөг шийд ч тохирно: {chk(good[0])[0]}.", f"The negative solution fits too: {chk(good[0])[1]}.")), (f"${good[0]}$", "root-lost", (f"Нөгөө шийд ч тохирно: {chk(good[1])[0]}.", f"The other solution fits too: {chk(good[1])[1]}.")), (f"${-good[1]},\\ {-good[0]}$", "sign", ("Шийдүүдийн тэмдгийг дахин шалгаарай.", "Check the signs of the solutions again."))]
        end = (f"{chk(good[0])[0]}, {chk(good[1])[0]}. Бүгд хурц тул хоёр шийд хоёулаа тохирно.", f"F{chk(good[0])[1][1:]}, and {chk(good[1])[1]}. All are acute, so both solutions fit.")
    return PT(f"$\\sin(x^2)^\\circ = \\cos({e})^\\circ$, хоёр өнцөг хоёулаа хурц. $x$-ийн боломжит бүх утгыг олоорой. Хэд хэдэн утга гарвал багаас нь эхлэн таслалаар зааглана.",
              f"$\\sin(x^2)^\\circ = \\cos({e})^\\circ$ and both angles are acute. Find all possible values of $x$. If there are several, write them from the smallest, separated by commas.",
              a, wr, (f"Өнцгүүдийн нийлбэр $90^\\circ$: $x^2 + ({e}) = 90$ буюу ${f}$. Шийдүүд нь ${sol[0]}$ ба ${sol[1]}$. " + end[0], f"The angles add up to $90^\\circ$: $x^2 + ({e}) = 90$, that is, ${f}$. The solutions are ${sol[0]}$ and ${sol[1]}$. " + end[1]),
              ("Нэг өнцгийн синус нөгөөгийн косинустай тэнцүү бол өнцгүүдийн нийлбэр хэд вэ? Шийд бүрийг шалгаарай.", "If the sine of one acute angle equals the cosine of another, what is their sum? Check every solution."),
              [f"Eq(({s})**2 + ({c}) + ({b})*({s}), 90)" for s in good] + ([f"({bad})**2 > 90"] if bad is not None else []))


@D_.kind("multi-step", 3, [(10, 20, 30, 40, 50, 60, 70, 80), (15, 30, 45, 60, 75), (10, 20, 30, 40, 50, 60)])
def _(*v):
    pr = [(a, b) for i, a in enumerate(v) for b in v[i + 1:]]
    good = [p for p in pr if sum(p) < 90]
    assert all((math.sin(math.radians(a)) < math.cos(math.radians(b)) - 1e-9) == (a + b < 90) for a, b in pr)
    eq = [p for p in pr if sum(p) == 90]
    k, m_ = len(good), len(pr)
    by = [(a, [b for x, b in good if x == a]) for a in v if any(x == a for x, _y in good)]
    cnt = " + ".join(str(len(b)) for a, b in by)
    ls = ", ".join(f"${a}$" for a in v)
    return PT(f"{ls} гэсэн тоонуудыг нэг нэгээр нь карт дээр бичжээ. Хоёр карт авахад гарсан $x$, $y$ тоо $\\sin x^\\circ < \\cos y^\\circ$ нөхцөлийг хангаж байв. Ийм хоёр картыг хэдэн янзаар авч болох вэ? Картын дарааллыг тооцохгүй.",
              f"The numbers {ls} are written on cards, one on each. Two cards are taken, and their numbers $x$ and $y$ satisfy $\\sin x^\\circ < \\cos y^\\circ$. In how many ways can two such cards be taken? The order of the cards does not matter.",
              f"${k}$", [(f"${k + len(eq)}$", "bound", ("Нийлбэр нь $90$ байх хосыг оруулжээ. Тэдгээрт $\\sin x^\\circ = \\cos y^\\circ$.", "This includes the pairs with sum $90$. For them $\\sin x^\\circ = \\cos y^\\circ$.")), (f"${2 * k}$", "order-counted", ("Хос бүрийг хоёр удаа тоолжээ.", "Every pair is counted twice.")), (f"${m_}$", "all-pairs", ("Энэ нь бүх хосын тоо. Нөхцөлийг хангахыг нь тоолоорой.", "That is the number of all pairs. Count the ones that satisfy the condition.")), (f"${len(eq)}$", "equal-only", ("Энэ нь зөвхөн нийлбэр нь $90$ байх хосын тоо.", "That counts only the pairs with sum $90$."))],
              (f"$\\cos y^\\circ = \\sin(90 - y)^\\circ$. Хурц өнцөг ихсэхэд синус өсдөг тул $x < 90 - y$ буюу $x + y < 90$. Бага тоогоор нь тоолбол ${cnt} = {k}$ хос.", f"$\\cos y^\\circ = \\sin(90 - y)^\\circ$. The sine grows with an acute angle, so $x < 90 - y$, that is, $x + y < 90$. Counting by the smaller number gives ${cnt} = {k}$ pairs."),
              ("Косинусыг синус болгож бичээд өнцгүүдийг жишээрэй.", "Write the cosine as a sine and compare the angles."),
              [f"Eq({cnt}, {k})", f"sin(pi*{good[-1][0]}/180) < cos(pi*{good[-1][1]}/180)"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Харьцаанаас өнцгийг олох", "From a ratio to the angle"),
          ("$\\sin^{-1}$, $\\cos^{-1}$, $~^{-1}$ нь харьцаанаас хурц өнцгийг буцааж өгнө. Онцгой утгыг цээжээр таньж, бусдыг нь өгсөн хүснэгтээс олно.".replace("~", "\\text{tg}"), "$\\sin^{-1}$, $\\cos^{-1}$ and $~^{-1}$ give the acute angle back from its ratio. Recognise the special values. Find others from the values given.".replace("~", "\\text{tan}")),
          ("Харьцаа, налалт, нөхцөлөөс өнцгийг олж, өнцгийн боломжит завсрыг тогтоох.", "Find an angle from a ratio, a slope or a condition, and the interval in which an angle can lie."),
          ("Хурц өнцөг ихсэхэд синус ба тангенс өсөж, косинус буурна.", "As an acute angle grows, its sine and tangent grow and its cosine falls."))


@E_.kind("find-the-mistake", 1, [("\\sin", "\\frac{1}{2}", "1 : \\frac{1}{2} = 2", "$2$", 30, (60, 45)), ("~", "\\sqrt{3}", "1 : \\sqrt{3} = \\frac{\\sqrt{3}}{3}", "$\\frac{\\sqrt{3}}{3}$", 60, (30, 45)), ("\\cos", "\\frac{\\sqrt{2}}{2}", "1 : \\frac{\\sqrt{2}}{2} = \\sqrt{2}", "$\\sqrt{2}$", 45, (30, 60))])
def _(f, v, w, bad, a, oth):
    e = f"{f}^{{-1}}" + ("(" + v + ")" if "frac" not in v else "\\left(" + v + "\\right)")
    g = {"\\sin": "sin", "\\cos": "cos", "~": "tan"}[f]
    return PT(f"Оюу ${e}$-г ${w}$ гэж бодсон нь буруу. ${e}$ хэдэн градус вэ?".replace("$-г $", "$ утгыг $"),
              f"Oyu works out ${e}$ as ${w}$, which is wrong. How many degrees is ${e}$?",
              dg(a), [(dg(x), "other-ratio", (f"${f + (' ' if f != '~' else '')}{x}^\\circ = {L(SD(g, x))}$, энэ нь ${v}$ биш.", f"${f + (' ' if f != '~' else '')}{x}^\\circ = {L(SD(g, x))}$, which is not ${v}$.")) for x in oth] + [(bad, "inverse-as-reciprocal", ("Оюугийн алдааг давтжээ. Энд $-1$ нь зэргийн илтгэгч биш, урвуу функцийг тэмдэглэнэ.", "That repeats Oyu's mistake. Here $-1$ is not an exponent. It marks the inverse function."))],
              (f"$-1$ нь илтгэгч биш. ${e}$ гэдэг нь {'синус' if g == 'sin' else 'косинус' if g == 'cos' else 'тангенс'} нь ${v}$ байх хурц өнцөг. ${f + (' ' if f != '~' else '')}{a}^\\circ = {v}$ тул хариу ${a}^\\circ$.", f"The $-1$ is not an exponent. ${e}$ is the acute angle whose {'sine' if g == 'sin' else 'cosine' if g == 'cos' else 'tangent'} is ${v}$. Since ${f + (' ' if f != '~' else '')}{a}^\\circ = {v}$, the answer is ${a}^\\circ$."),
              ("Хариу нь тоо биш, өнцөг байх ёстой.", "The answer must be an angle, not a ratio."),
              [z(f"{g}(pi*{a}/180)", {"\\frac{1}{2}": "Rational(1,2)", "\\sqrt{3}": "sqrt(3)", "\\frac{\\sqrt{2}}{2}": "sqrt(2)/2"}[v])])


@E_.kind("multi-step", 2, [("\\sqrt{3}x", "-x + 4", 60, 45, 75, True), ("x + 2", "-\\frac{\\sqrt{3}}{3}x + 5", 45, 30, 105, True), ("\\frac{\\sqrt{3}}{3}x + 1", "\\sqrt{3}x - 3", 30, 60, 30, False)])
def _(e1, e2, a, b, r, both):
    assert r == (180 - a - b if both else b - a)
    t = lambda x: L(SD("tan", x))
    wr = [(dg(x), "halfway", ("Энэ нь нэг шулуун $x$ тэнхлэгтэй үүсгэх хурц өнцөг.", "That is the acute angle between one of the lines and the $x$-axis.")) for x in (a, b) if x != r]
    wr += [(dg(a + b), "arith", ("Хоёр өнцгийг нэмээд зогсжээ. Гурвалжны өнцгийн нийлбэр $180^\\circ$.", "This stops after adding the two angles. The angles of a triangle add up to $180^\\circ$.") if both else ("Хоёр шулуун хоёулаа өсдөг. Хоорондох өнцөг нь нийлбэр биш, ялгавар.", "Both lines rise. The angle between them is a difference, not a sum."))] + ([] if both else [(dg(180 - b), "arith", ("Энэ нь гурвалжны $x$ тэнхлэг дээрх мохоо өнцөг.", "That is the obtuse angle of the triangle on the $x$-axis."))])
    if both:
        w = (f"Налалтууд нь $~{a}^\\circ = {t(a)}$, $-~{b}^\\circ = -{t(b)}$. Нэг шулуун өсөж, нөгөө нь буурах тул гурвалжны $x$ тэнхлэг дээрх өнцгүүд ${a}^\\circ$ ба ${b}^\\circ$. Гурав дахь өнцөг $180^\\circ - {a}^\\circ - {b}^\\circ = {r}^\\circ$.", f"The slopes are $~{a}^\\circ = {t(a)}$ and $-~{b}^\\circ = -{t(b)}$. One line rises and the other falls, so the angles of the triangle on the $x$-axis are ${a}^\\circ$ and ${b}^\\circ$. The third angle is $180^\\circ - {a}^\\circ - {b}^\\circ = {r}^\\circ$.")
    else:
        w = (f"Налалтууд нь $~{a}^\\circ = {t(a)}$, $~{b}^\\circ = {t(b)}$. Хоёр шулуун өсөх тул гурвалжны $x$ тэнхлэг дээрх өнцгүүд ${a}^\\circ$ ба $180^\\circ - {b}^\\circ = {180 - b}^\\circ$. Гурав дахь өнцөг $180^\\circ - {a}^\\circ - {180 - b}^\\circ = {r}^\\circ$.", f"The slopes are $~{a}^\\circ = {t(a)}$ and $~{b}^\\circ = {t(b)}$. Both lines rise, so the angles of the triangle on the $x$-axis are ${a}^\\circ$ and $180^\\circ - {b}^\\circ = {180 - b}^\\circ$. The third angle is $180^\\circ - {a}^\\circ - {180 - b}^\\circ = {r}^\\circ$.")
    s1, s2 = f"tan(pi*{a}/180)", f"tan(pi*{b}/180)*({-1 if both else 1})"
    # the vectors from the crossing point down to the x-axis
    return PT(f"$y = {e1}$, $y = {e2}$ шулуунууд ба $x$ тэнхлэг гурвалжин үүсгэнэ. Хоёр шулууны огтлолцлын цэг дээрх гурвалжны өнцөг хэдэн градус вэ?",
              f"The lines $y = {e1}$ and $y = {e2}$ and the $x$-axis form a triangle. How many degrees is the angle of the triangle at the point where the two lines meet?",
              dg(r), wr, w, ("Шулуун бүрийн налалт ямар өнцгийн тангенс вэ? Бүдүүвч зураг зураарай.", "Of what angle is each slope the tangent? Make a sketch."),
              [z(f"acos((1+({s1})*({s2}))/sqrt((1+({s1})**2)*(1+({s2})**2)))*180/pi" if not both else f"180-acos((1+({s1})*({s2}))/sqrt((1+({s1})**2)*(1+({s2})**2)))*180/pi", r)])


@E_.kind("figure", 2, [(3, 2, 3, 30), (4, Q(3, 2), 3 * sqrt(2), 45), (2, 2, 2 * sqrt(3), 60)])
def _(n_, l, H, a):
    H = sp.sympify(H)
    assert sp.simplify(n_ * l * SD("sin", a) - H) == 0
    ex, c = 38, 3.0
    wd, h = c * math.cos(math.radians(ex)), c * math.sin(math.radians(ex))
    pts, ob = {}, []
    for i in range(n_ + 1):
        pts |= {f"l{i}": (0, i * h), f"r{i}": (wd, i * h)}
    for i in range(n_):
        ob += [seg(f"l{i}", f"r{i + 1}", color="accent"), seg(f"r{i}", f"l{i + 1}", color="accent")]
    pts |= {"g0": (-1, 0), "g1": (wd + 2.2, 0), "q0": (-.6, n_ * h), "d0": (wd + 1.6, 0), "d1": (wd + 1.6, n_ * h), "e1": (wd + 1.9, n_ * h)}
    ob += [seg("g0", "g1"), seg("q0", "e1"), ang("l0", "r0", "r1", "θ")]
    fig = two(lambda k: geo_fig(pts, ob + [seg("d0", "d1", tx(H) + (" м", " m")[k], dashed=True)], height=290))
    s = H / (n_ * l)
    fb = lambda x: (f"$\\sin {x}^\\circ = {L(SD('sin', x))}$. Харин өгсөн уртуудаас $\\sin\\theta = {L(sp.radsimp(s))}$ гарна.", f"$\\sin {x}^\\circ = {L(SD('sin', x))}$, but the given lengths give $\\sin\\theta = {L(sp.radsimp(s))}$.")
    wr = [(dg(x), "other-ratio", fb(x)) for x in (30, 45, 60) if x != a] + [(dg(90), "arith", ("$90^\\circ$ бол гар босоо байх байсан.", "At $90^\\circ$ the arms would be vertical."))]
    ll = dec(Q(l))
    return PT(f"Хайчин өргөгчийн гар бүр ${ll}$ м урт, хэвтээ чиглэлтэй ижил $\\theta$ өнцөг үүсгэнэ. Зурагт түүнийг хажуугаас нь харуулав: огтлолцсон гарууд ${n_}$ давхар байна. Тавцан газраас ${L(H)}$ м өндөрт байхад $\\theta$ хэдэн градус вэ? Зураг масштабгүй.",
              f"Every arm of a scissor lift is ${ll}$ m long, and all of them make the same angle $\\theta$ with the horizontal. The figure shows it from the side: there are ${n_}$ levels of crossed arms. How many degrees is $\\theta$ when the platform is ${L(H)}$ m above the ground? Not to scale.",
              dg(a), wr, (f"Нэг давхар ${ll}\\sin\\theta$ м өндөр. ${n_} \\cdot {ll}\\sin\\theta = {L(H)}$ тул $\\sin\\theta = {L(sp.radsimp(s))}$, $\\theta = {a}^\\circ$.", f"One level is ${ll}\\sin\\theta$ m high. ${n_} \\cdot {ll}\\sin\\theta = {L(H)}$ gives $\\sin\\theta = {L(sp.radsimp(s))}$, so $\\theta = {a}^\\circ$."),
              ("Нэг гарын хоёр үзүүрийн өндрийн зөрүү хэд вэ?", "By how much do the heights of the two ends of one arm differ?"),
              [z(f"{n_}*{S_(l)}*sin(pi*{a}/180)", sp.sstr(H))], fig=fig)


GR = {"a": "\\alpha", "b": "\\beta", "g": "\\gamma"}


@E_.kind("compare", 3, [(Q(2, 3), "bag"), (Q(4, 5), "gba"), (Q(3, 4), "bga")])
def _(v, good):
    q = {"a": v ** 2 / (1 - v ** 2), "b": v ** 2, "g": (1 - v ** 2) / v ** 2}  # squares of the tangents
    assert good == "".join(sorted("abg", key=lambda c: q[c]))
    ch = lambda s: "$" + " < ".join(GR[c] for c in s) + "$"
    f = lambda c: f"{L(q[c])}"
    wr = [(ch("bag"), "arith"), (ch("abg"), "same-number-same-angle"), (ch("gba"), "arith"), (ch("bga"), "arith"), (ch(good[::-1]), "arith")]
    fb = ("Гурван өнцгийн тангенсын квадратыг бодож жишээрэй.", "Work out the squares of the three tangents and compare them.")
    return PT(f"$\\alpha$, $\\beta$, $\\gamma$ хурц өнцөг бөгөөд $\\sin\\alpha = ~\\beta = \\cos\\gamma = {rat_(v)}$. Гурван өнцгийг $<$ тэмдгээр холбож, багаас нь их рүү нь бичээрэй. Тооны машин бүү ашиглаарай.",
              f"The angles $\\alpha$, $\\beta$, $\\gamma$ are acute and $\\sin\\alpha = ~\\beta = \\cos\\gamma = {rat_(v)}$. Write the three angles from the smallest to the largest, joined with $<$. Do not use a calculator.",
              ch(good), [(w[0], w[1], fb) for w in wr if w[0] != ch(good)][:3],
              (f"Катетуудыг Пифагорын теоремоор олоход $~^2\\alpha = {f('a')}$, $~^2\\beta = {f('b')}$, $~^2\\gamma = {f('g')}$. Тангенс их бол хурц өнцөг нь их тул {ch(good)}.", f"Finding the legs with the Pythagorean theorem gives $~^2\\alpha = {f('a')}$, $~^2\\beta = {f('b')}$, $~^2\\gamma = {f('g')}$. A larger tangent means a larger acute angle, so {ch(good)}."),
              ("Гурвууланг нь нэг ижил харьцаагаар, жишээ нь тангенсаар илэрхийлээрэй.", "Express all three with the same ratio, for example the tangent."),
              [f"{e1} < {e2}" for e1, e2 in zip([{'a': f"asin({S_(v)})", 'b': f"atan({S_(v)})", 'g': f"acos({S_(v)})"}[c] for c in good], [{'a': f"asin({S_(v)})", 'b': f"atan({S_(v)})", 'g': f"acos({S_(v)})"}[c] for c in good][1:])])


@E_.kind("compare", 3, [(52, 5, 84), (38, 5, 82), (33, 2, 86)])
def _(o, a, k):
    t = Q(o, a)
    v = [Q(str(round(math.tan(math.radians(x)), 3))) for x in (k, k + .5, k + 1)]
    assert v[1] < t < v[2] and t - v[0] < v[2] - t  # the nearest value misleads
    T = tuple(table(["$\\theta$", f"${k}^\\circ$", f"${k}.5^\\circ$", f"${k + 1}^\\circ$"], [[f"$~\\theta$", *[f"${float(x):.3f}$" for x in v]]]) for _k in (0, 1))
    return PT(f"Тэгш өнцөгт гурвалжны $\\theta$ өнцгийн эсрэг орших катет ${o}$, налсан катет ${a}$. $\\theta$ өнцгийг бүхэл градус хүртэл тоймлоорой.{T[0]}",
              f"In a right triangle the leg opposite the angle $\\theta$ is ${o}$ and the adjacent leg is ${a}$. Find $\\theta$ to the nearest degree.{T[1]}",
              dg(k + 1), [(dg(k), "nearest-value", (f"${dec(t)}$ нь ${k + 1}^\\circ$-ын тангенсаас илүү ${k}^\\circ$-ынхтай ойр ч өнцөг нь ${k}.5^\\circ$-аас их. Тангенс жигд өсдөггүй.", f"${dec(t)}$ is closer to the tangent of ${k}^\\circ$ than to that of ${k + 1}^\\circ$, but the angle is greater than ${k}.5^\\circ$. The tangent does not grow evenly.")), (dg(t), "halfway", ("Энэ нь тангенсын утга, өнцөг биш.", "That is the value of the tangent, not the angle.")), (dg(90 - k - 1), "swap-legs", ("Энэ нь нөгөө хурц өнцөг.", "That is the other acute angle."))],
              (f"$~\\theta = \\frac{{{o}}}{{{a}}} = {dec(t)}$. ${float(v[1]):.3f} < {dec(t)} < {float(v[2]):.3f}$ тул $\\theta$ нь ${k}.5^\\circ$ ба ${k + 1}^\\circ$-ын хооронд. Иймд $\\theta \\approx {k + 1}^\\circ$.", f"$~\\theta = \\frac{{{o}}}{{{a}}} = {dec(t)}$. ${float(v[1]):.3f} < {dec(t)} < {float(v[2]):.3f}$, so $\\theta$ is between ${k}.5^\\circ$ and ${k + 1}^\\circ$. So $\\theta \\approx {k + 1}^\\circ$."),
              ("Тоймлохдоо хоёр бүхэл градусын яг дундах өнцгийн утгатай жишнэ.", "To round, compare with the value at the angle halfway between the two whole degrees."),
              [f"tan(pi*{2 * k + 1}/360) < Rational({o},{a})", f"tan(pi*{k + 1}/180) > Rational({o},{a})"])


SH = [(("баганаас урт, гэхдээ баганын өндрийг $\\sqrt{3}$-аар үржүүлснээс богино", "longer than the pole but shorter than $\\sqrt{3}$ times the pole"), 30, 45, (1, sqrt(3))),
      (("баганаас богино, гэхдээ баганын $\\frac{\\sqrt{3}}{3}$ хэсгээс урт", "shorter than the pole but longer than $\\frac{\\sqrt{3}}{3}$ of the pole"), 45, 60, (sqrt(3) / 3, 1)),
      (("баганын $\\frac{\\sqrt{3}}{3}$ хэсгээс урт, баганын өндрийг $\\sqrt{3}$-аар үржүүлснээс богино", "longer than $\\frac{\\sqrt{3}}{3}$ of the pole and shorter than $\\sqrt{3}$ times the pole"), 30, 60, (sqrt(3) / 3, sqrt(3)))]


@E_.kind("figure", 3, [0, 1, 2])
def _(i):
    (mn, en), lo, hi, (s0, s1) = SH[i]
    s0, s1 = sp.sympify(s0), sp.sympify(s1)
    iv = lambda a, b: f"${a}^\\circ < \\theta < {b}^\\circ$"
    bx = 2.3 if i == 1 else 3.9
    assert lo < math.degrees(math.atan(3 / bx)) < hi
    pts = {"H": (0, 0), "T": (0, 3), "B": (bx, 0), "g0": (-1, 0), "g1": (bx + 1.1, 0), "s": (-bx / 3, 4)}  # the drawn angle is one of the possible ones
    fig = geo_fig(pts, [seg("g0", "g1"), seg("H", "T"), seg("s", "B", dashed=True), ang("H", "T", "B", right=True), ang("B", "T", "H", "θ")], show="HTB", height=160)
    t = lambda s: L(sp.radsimp(1 / s))
    return PT(f"Тэгш газар дээр босоо $TH$ багана байна. Нарны туяа газартай $\\theta$ өнцөг үүсгэнэ. Баганын $HB$ сүүдэр {mn}. $\\theta$-ийн боломжит утгыг ${{a}}^\\circ < \\theta < {{b}}^\\circ$ хэлбэрээр бичээрэй. Зураг масштабгүй.".replace("{a}", "a").replace("{b}", "b"),
              f"A vertical pole $TH$ stands on level ground. The sun's rays make an angle $\\theta$ with the ground. The shadow $HB$ of the pole is {en}. Write the possible values of $\\theta$ in the form $a^\\circ < \\theta < b^\\circ$. Not to scale.",
              iv(lo, hi), [(iv(90 - hi, 90 - lo), "swap-legs", ("Өнцгийг босоо чиглэлээс тоолжээ. $\\theta$-г газраас хэмжинэ.", "The angle is counted from the vertical. $\\theta$ is measured from the ground.")), *[(iv(a, b), "arith", (f"$\\theta = {x}^\\circ$ байхад сүүдрийн урт нь баганын өндрийг ${L(sp.radsimp(1 / SD('tan', x)))}$ тоогоор үржүүлсэнтэй тэнцүү. Нөхцөлтэй тулгаарай.", f"At $\\theta = {x}^\\circ$ the shadow is ${L(sp.radsimp(1 / SD('tan', x)))}$ times the pole. Compare that with the condition.")) for a, b, x in ((30, 60, 60 if lo == 30 else 30), (30, 45, 60), (45, 60, 30), (60, 90, 60)) if (a, b) not in ((lo, hi), (90 - hi, 90 - lo))]],
              (f"$HB = \\frac{{TH}}{{~\\theta}}$. Нөхцөлөөс ${L(1 / s1) if s1 == 1 else t(s1)} < ~\\theta < {t(s0)}$. Тангенс өнцөгтэй хамт өсөх тул {iv(lo, hi)}.", f"$HB = \\frac{{TH}}{{~\\theta}}$. The condition gives ${L(1 / s1) if s1 == 1 else t(s1)} < ~\\theta < {t(s0)}$. The tangent grows with the angle, so {iv(lo, hi)}."),
              ("Сүүдэр урт байх тусам нарны өнцөг бага. Хоёр захын тохиолдлыг олоорой.", "The longer the shadow, the smaller the angle. Find the two limiting cases."),
              [z(f"1/tan(pi*{lo}/180)", sp.sstr(s1)), z(f"1/tan(pi*{hi}/180)", sp.sstr(s0))], fig=fig)


CR = [(20, 10, "10", 30, 12, 53, "0.602", "0.588"), (30, 15 * sqrt(3), "15\\sqrt{3}", 60, 9, 72, "0.309", "0.292"), (24, 12 * sqrt(2), "12\\sqrt{2}", 45, "8.4", 69, "0.358", "0.342")]


@E_.kind("figure", 3, [0, 1, 2])
def _(i):
    l, h, ht, a, d_, k, c1, c2 = CR[i]
    tr("cos", k, c1, 3), tr("cos", k + 1, c2, 3)
    lim = Q(str(d_)) / l
    assert Q(c1) > lim > Q(c2) and sp.simplify(l * SD("sin", a) - h) == 0
    ans = k - a
    assert ans == sum(1 for t in range(1, 90) if l * math.sin(math.radians(t)) > float(h) + 1e-9 and l * math.cos(math.radians(t)) >= float(Q(str(d_))))
    P1 = pol((0, 0), l, 40)
    pts = {"O": (0, 0), "P": P1, "H": (P1[0], 0), "g0": (-2, 0), "g1": (P1[0] + 3, 0)}
    fig = two(lambda q: geo_fig(pts, [seg("g0", "g1"), seg("O", "P", (f"{l} м", f"{l} m")[q]), seg("P", "H", dashed=True), ang("O", "H", "P", "θ"), ang("H", "O", "P", right=True)], show="OP", height=170))
    return PT(f"Краны $OP$ сум ${l}$ м урт, газартай $\\theta$ өнцөг үүсгэнэ. Үзүүр $P$ нь газраас ${ht}$ м-ээс өндөрт, $O$-оос хэвтээ чиглэлд дор хаяж ${d_}$ м зайд байх ёстой. Градусаар бүхэл тоо байх хэдэн $\\theta$ өнцөг тохирох вэ? $\\cos {k}^\\circ \\approx {c1}$, $\\cos {k + 1}^\\circ \\approx {c2}$. Зураг масштабгүй.",
              f"The boom $OP$ of a crane is ${l}$ m long and makes an angle $\\theta$ with the ground. Its tip $P$ must be more than ${ht}$ m above the ground and at least ${d_}$ m from $O$ horizontally. How many whole numbers of degrees are possible for $\\theta$? $\\cos {k}^\\circ \\approx {c1}$, $\\cos {k + 1}^\\circ \\approx {c2}$. Not to scale.",
              f"${ans}$", [(f"${ans + 1}$", "bound", (f"Нэг өнцөг илүү тоолсон байна. ${a}^\\circ$ үед үзүүр яг ${ht}$ м өндөрт, ${k + 1}^\\circ$ үед $O$-д хэт ойрхон байна.", f"One angle too many. At ${a}^\\circ$ the tip is exactly ${ht}$ m high, and at ${k + 1}^\\circ$ it is too close to $O$.")), (f"${k}$", "one-condition", ("Өндрийн нөхцөлийг тооцоогүй байна.", "The condition on the height was left out.")), (f"${90 - a - 1}$", "one-condition", ("Хэвтээ зайн нөхцөлийг тооцоогүй байна.", "The condition on the horizontal distance was left out."))],
              (f"Өндөр: ${l}\\sin\\theta > {ht}$ тул $\\sin\\theta > {L(SD('sin', a))}$, $\\theta > {a}^\\circ$. Зай: ${l}\\cos\\theta \\ge {d_}$ тул $\\cos\\theta \\ge {dec(lim)}$. Хүснэгтгүйгээр өгсөн хоёр утгаас $\\theta \\le {k}^\\circ$. ${a + 1}^\\circ$-аас ${k}^\\circ$ хүртэл ${k} - {a} = {ans}$ өнцөг.".replace("Хүснэгтгүйгээр өгсөн", "Өгсөн"), f"Height: ${l}\\sin\\theta > {ht}$, so $\\sin\\theta > {L(SD('sin', a))}$ and $\\theta > {a}^\\circ$. Distance: ${l}\\cos\\theta \\ge {d_}$, so $\\cos\\theta \\ge {dec(lim)}$. The two given values show $\\theta \\le {k}^\\circ$. From ${a + 1}^\\circ$ to ${k}^\\circ$ there are ${k} - {a} = {ans}$ angles."),
              ("Нэг нөхцөл өнцгийг доороос, нөгөө нь дээрээс нь хязгаарлана.", "One condition bounds the angle from below, the other from above."),
              [f"{l}*sin(pi*{a + 1}/180) > {sp.sstr(h)}", f"{l}*cos(pi*{k}/180) >= {S_(d_)}", f"{l}*cos(pi*{k + 1}/180) < {S_(d_)}", f"Eq({k}-{a}, {ans})"], fig=fig)


# ---------------------------------------------------------------- F
F__ = Part("F", 2, ("Гурвалжнаас тэгшитгэл рүү", "From a triangle to an equation"),
           ("Өнцгийн харьцаа талуудыг нэг үл мэдэгдэгчээр илэрхийлэх боломж өгнө. Дараа нь тэгшитгэл зохионо.", "The ratio of an angle lets you write all sides with one unknown. Then write an equation."),
           ("Тангенс, синусыг ашиглан периметр, талбай, параболын тухай тэгшитгэл зохиож бодох.", "Use a tangent or a sine to set up and solve equations about perimeter, area and parabolas."),
           ("$~\\theta = \\frac{p}{q}$ бол катетуудыг $pk$ ба $qk$ гэж тэмдэглэнэ, энд $k > 0$.".replace("~", "\\text{tg}\\,"), "If $~\\theta = \\frac{p}{q}$, call the legs $pk$ and $qk$ with $k > 0$.".replace("~", "\\text{tan}\\,")))


@F__.kind("multi-step", 1, [(5, 12, 13, 68), (3, 4, 5, 56), (8, 15, 17, 92)])
def _(p, q, r, N):
    k = Q(N, 2 * (p + q))
    assert k.q == 1 and p * p + q * q == r * r
    return PT(f"Тэгш өнцөгтийн периметр ${N}$, диагональ нь урт талтай $\\theta$ өнцөг үүсгэнэ, $~\\theta = \\frac{{{p}}}{{{q}}}$. Диагоналийн уртыг олоорой.",
              f"A rectangle has perimeter ${N}$. Its diagonal makes an angle $\\theta$ with the longer side, and $~\\theta = \\frac{{{p}}}{{{q}}}$. Find the length of the diagonal.",
              f"${r * k}$", [(f"${2 * r * k}$", "half-lost", ("Периметрт тал бүр хоёр удаа орохыг тооцоогүй байна.", "Each side comes twice in the perimeter. That was left out.")), (f"${N // 2}$", "halfway", ("Энэ нь хоёр талын нийлбэр. Диагональ түүнээс богино.", "That is the sum of the two sides. The diagonal is shorter.")), (f"${q * k}$", "halfway", ("Энэ нь урт тал. Диагоналийг олоорой.", "That is the longer side. Find the diagonal.")), (f"${r}$", "scale-lost", (f"Энэ нь талууд нь ${p}$ ба ${q}$ байх тэгш өнцөгтийн диагональ.", f"That is the diagonal of the rectangle with sides ${p}$ and ${q}$."))],
              (f"Талууд нь ${p}k$ ба ${q}k$ гэе. $2({p}k + {q}k) = {N}$ тул $k = {k}$. Талууд ${p * k}$ ба ${q * k}$, диагональ $\\sqrt{{{p * k}^2 + {q * k}^2}} = {r * k}$.", f"Let the sides be ${p}k$ and ${q}k$. $2({p}k + {q}k) = {N}$ gives $k = {k}$. The sides are ${p * k}$ and ${q * k}$, and the diagonal is $\\sqrt{{{p * k}^2 + {q * k}^2}} = {r * k}$."),
              ("Диагональ, хоёр тал тэгш өнцөгт гурвалжин үүсгэнэ. Талуудыг $k$-аар илэрхийлээрэй.", "The diagonal and two sides form a right triangle. Write the sides with $k$."),
              [f"Eq(2*({p * k}+{q * k}), {N})", f"Eq({p * k}**2+{q * k}**2, {r * k}**2)", f"Eq(Rational({p * k},{q * k}), Rational({p},{q}))"])


@F__.kind("figure", 2, [(2, 3, 63), (5, 8, 63), (1, 2, 64)])
def _(p, q, N):
    k = Q(N, 2 * p + q)
    h, d_ = p * k, q * k
    pts, ob, n_ = {}, [], 4
    for i in range(n_):
        pts |= {f"u{i}": (i * q, i * p), f"v{i}": (i * q, (i + 1) * p)}
    pts["e"] = (n_ * q, n_ * p)
    pts["g"] = (n_ * q, 0)
    for i in range(n_):
        ob += [seg(f"u{i}", f"v{i}", "h" if i == 2 else None), seg(f"v{i}", f"u{i + 1}" if i < n_ - 1 else "e", "d" if i == 2 else None)]
    ob += [seg("u0", "g"), seg("u0", "e", dashed=True), ang("u0", "g", "e", "θ")]
    pr = lambda a, b: f"$({dec(a) if Q(a).q in (1, 2, 5, 10) else L(a)},\\ {dec(b) if Q(b).q in (1, 2, 5, 10) else L(b)})$"
    return PT(f"Шатны гишгүүр ${'h'}$ см өндөр, $d$ см өргөн (зураг). Шат эвтэйхэн байхын тулд $2h + d = {N}$ байхаар төлөвлөжээ. Шатны налалтын өнцөг $\\theta$-д $~\\theta = \\frac{{{p}}}{{{q}}}$. $(h,\\ d)$ хосыг олоорой.",
              f"Each step of a staircase is $h$ cm high and $d$ cm deep (see the figure). To make the stairs comfortable, they are planned with $2h + d = {N}$. The staircase rises at the angle $\\theta$ with $~\\theta = \\frac{{{p}}}{{{q}}}$. Find the pair $(h,\\ d)$.",
              pr(h, d_), [(pr(d_, h), "swap-order", ("Хосын дараалал солигджээ. Эхний тоо нь өндөр.", "The order is swapped. The first number is the height.")), (pr(Q(N * p, p + q), Q(N * q, p + q)), "coefficient-lost", ("$h + d$-г нийлбэр гэж авчээ. Нөхцөлд $h$ хоёр удаа орно.", "This takes $h + d$ as the sum. In the condition $h$ comes twice.")), (pr(h, N - h), "coefficient-lost", ("$d$-г олохдоо $h$-г нэг л удаа хасжээ. $2h$-г хасна.", "To find $d$, only $h$ was subtracted. Subtract $2h$.")), (pr(p, q), "scale-lost", ("Энэ нь зөвхөн харьцаа. $2h + d$-г шалгаарай.", "That is only the ratio. Check $2h + d$."))],
              (f"$\\frac{{h}}{{d}} = \\frac{{{p}}}{{{q}}}$ тул $h = {p if p > 1 else ''}k$, $d = {q}k$. ${2 * p}k + {q}k = {N}$, $k = {dec(k)}$. Иймд $h = {dec(h)}$, $d = {dec(d_)}$.", f"$\\frac{{h}}{{d}} = \\frac{{{p}}}{{{q}}}$, so $h = {p if p > 1 else ''}k$ and $d = {q}k$. ${2 * p}k + {q}k = {N}$ gives $k = {dec(k)}$. So $h = {dec(h)}$ and $d = {dec(d_)}$."),
              ("Налалтын өнцгийн тангенсыг нэг гишгүүрээс $h$, $d$-ээр бичээрэй.", "Write the tangent of the angle with $h$ and $d$ of one step."),
              [f"Eq(2*{S_(h)}+{S_(d_)}, {N})", f"Eq({S_(h)}/{S_(d_)}, Rational({p},{q}))"], fig=geo_fig(pts, ob, height=180))


@F__.kind("figure", 3, [(4, Q(1), 21, 3), (2, Q(1, 2), 24, 3), (3, Q(2), 20, 4)])
def _(b, t, S, h):
    w = h / t
    assert h * (b + w) == S
    X_ = sp.symbols("x")
    r = [x for x in sp.solve(X_ * (b + X_ / t) - S, X_) if x < 0][0]
    w_, w = w, float(w)
    pts = {"A": (-w, h), "B": (0, 0), "C": (b, 0), "D": (b + w, h), "l": (-w - 1.6, h), "m": (b + w + 1.6, h), "f": (0, h)}
    fig = two(lambda k: geo_fig(pts, [polygon("A", "B", "C", "D", fill=True), seg("l", "A"), seg("D", "m"), seg("A", "D", dashed=True), seg("A", "B"), seg("B", "C", (f"{b} дм", f"{b} dm")[k]), seg("C", "D"), seg("B", "f", "h", dashed=True), ang("f", "B", "D", right=True), ang("A", "f", "B", "α")], height=140))
    w = w_
    dm = lambda v: u(v, "дм", "dm")
    ts = L(t)
    wd = "h" if t == 1 else (f"{L(1 / t)}h" if (1 / t).q == 1 else f"\\frac{{h}}{{{t}}}")
    eq = {1: f"h^2 + {b}h - {S} = 0", Q(1, 2): "h^2 + h - 12 = 0", 2: "h^2 + 6h - 40 = 0"}[t]
    assert sp.simplify(sp.sympify(eq.split(" = ")[0].replace("^", "**").replace("4h", "4*h").replace("6h", "6*h"), locals={"h": Integer(h)})) == 0
    return PT(f"Усны сувгийн хөндлөн огтлол нь адил хажуут трапец. Ёроол нь ${b}$ дм өргөн, хоёр хана нь хэвтээ чиглэлтэй $\\alpha$ өнцөг үүсгэнэ, $~\\alpha = {ts}$. Огтлолын талбай ${S}$ дм². Сувгийн $h$ гүнийг олоорой.",
              f"The cross-section of a water ditch is an isosceles trapezoid. Its bottom is ${b}$ dm wide, and both walls make an angle $\\alpha$ with the horizontal, where $~\\alpha = {ts}$. The area of the cross-section is ${S}$ dm². Find the depth $h$ of the ditch.",
              dm(h), [(dm(-r), "sign", ("Сөрөг шийдийн тэмдгийг орхижээ. Эерэг шийдийг авна.", "The minus sign of the negative solution was dropped. Take the positive solution.")), (dm(Q(S, b)), "shape-ignored", ("Огтлолыг тэгш өнцөгт гэж үзжээ. Хоёр талын гурвалжныг нэмээрэй.", "This takes the cross-section as a rectangle. Add the two triangles.")), (dm(b + 2 * w), "halfway", ("Энэ нь сувгийн дээд талын өргөн.", "That is the width of the ditch at the top.")), (dm(w), "halfway", ("Энэ нь хажуугийн гурвалжны хэвтээ катет.", "That is the horizontal leg of a side triangle."))],
              (f"Хажуугийн гурвалжны хэвтээ катет $\\frac{{h}}{{~\\alpha}} = {wd}$. Хоёр гурвалжин нийлээд нэг тэгш өнцөгт болох тул талбай $h({b} + {wd}) = {S}$ буюу ${eq}$. Шийдүүд нь ${h}$ ба ${L(r)}$. Гүн эерэг тул $h = {h}$ дм.", f"The horizontal leg of a side triangle is $\\frac{{h}}{{~\\alpha}} = {wd}$. The two triangles together make one rectangle, so the area is $h({b} + {wd}) = {S}$, that is, ${eq}$. The solutions are ${h}$ and ${L(r)}$. The depth is positive, so $h = {h}$ dm."),
              ("Трапецыг тэгш өнцөгт ба хоёр тэнцүү гурвалжинд хуваагаарай.", "Cut the trapezoid into a rectangle and two equal triangles."),
              [f"Eq({h}*({b}+{h}/{S_(t)}), {S})"], fig=fig)


@F__.kind("figure", 3, [(Q(1), 60, (-4, 4), (0, 8)), (Q(1, 3), 45, (-6, 6), (0, 9)), (Q(1, 3), 60, (-6, 6), (0, 10))])
def _(k, a, x, y):
    t = SD("tan", a)
    X, Y = sp.radsimp(t / k), sp.radsimp(t * t / k)
    r = sp.radsimp(X / SD("cos", a))
    e = "x^2" if k == 1 else f"{L(k)}x^2"
    lk = lambda v: L(v)
    n_ = lambda v: f"${L(v)}$"
    div = f"x^2 = {'' if t == 1 else L(t)}x" if k == 1 else f"{L(k)}x^2 = {'' if t == 1 else L(t)}x"
    return PT(f"Зурагт $y = {e}$ параболыг зурав. Координатын эх $O$-оос гарч, $x$ тэнхлэгийн эерэг чиглэлтэй ${a}^\\circ$ өнцөг үүсгэх цацраг энэ параболыг $O$-оос өөр $P$ цэгт огтолно. $OP$ хэрчмийн уртыг яг утгаар нь бичээрэй.",
              f"The figure shows the parabola $y = {e}$. A ray from the origin $O$ makes an angle of ${a}^\\circ$ with the positive $x$-axis and meets the parabola at a point $P$ other than $O$. Write the exact length of the segment $OP$.",
              n_(r), [(n_(X), "halfway", ("Энэ нь $P$ цэгийн $x$ координат. $OP$ бол гипотенуз.", "That is the $x$-coordinate of $P$. But $OP$ is the hypotenuse.")), (n_(Y), "halfway", ("Энэ нь $P$ цэгийн $y$ координат. $OP$ бол гипотенуз.", "That is the $y$-coordinate of $P$. But $OP$ is the hypotenuse.")) if X != Y else (n_(2 * X), "arith", ("Хоёр катетыг нэмжээ.", "The two legs were added.")), (n_(r ** 2), "root-lost", ("Энэ нь $OP^2$. Язгуур гаргаарай.", "That is $OP^2$. Take the square root.")), (n_(X + Y), "legs-added", ("Хоёр катетыг нэмжээ. Гипотенуз тэдний нийлбэрээс богино.", "The two legs were added. The hypotenuse is shorter than their sum."))],
              (f"Цацрагийн налалт $~{a}^\\circ = {L(t)}$ тул тэгшитгэл нь $y = {'' if t == 1 else L(t)}x$. ${div}$, $x \\ne 0$ тул $x = {L(X)}$. $OP = \\frac{{x}}{{\\cos {a}^\\circ}} = {L(X)} : {L(SD('cos', a))} = {L(r)}$.", f"The ray has slope $~{a}^\\circ = {L(t)}$, so its equation is $y = {'' if t == 1 else L(t)}x$. ${div}$ and $x \\ne 0$ give $x = {L(X)}$. $OP = \\frac{{x}}{{\\cos {a}^\\circ}} = {L(X)} : {L(SD('cos', a))} = {L(r)}$."),
              ("Цацрагийн налалт нь өнцгийн тангенс. Цацрагийн тэгшитгэлийг бичээрэй.", "The slope of the ray is the tangent of its angle. Write the equation of the ray."),
              [z(f"{S_(k)}*({sp.sstr(X)})**2", f"tan(pi*{a}/180)*({sp.sstr(X)})"), z(f"sqrt(({sp.sstr(X)})**2+({S_(k)}*({sp.sstr(X)})**2)**2)", sp.sstr(r))],
              fig=plane(x=x, y=y, paths=curve(lambda v: float(k) * v * v, x, y), points=[(0, 0, "O")]))


AP = [("нэг хурц өнцөг нь $30^\\circ$", "one acute angle is $30^\\circ$", "богино катетыг", "the shorter leg", 1, sqrt(3), 2, "a$, $a\\sqrt{3}$, $2a", "\\frac{a^2\\sqrt{3}}{2} = 3a + a\\sqrt{3}", "a = \\frac{2(3 + \\sqrt{3})}{\\sqrt{3}} = 2 + 2\\sqrt{3}"),
      ("нэг хурц өнцөг нь $45^\\circ$", "one acute angle is $45^\\circ$", "катетыг", "a leg", 1, Integer(1), sqrt(2), "a$, $a$, $a\\sqrt{2}", "\\frac{a^2}{2} = 2a + a\\sqrt{2}", "a = 2(2 + \\sqrt{2}) = 4 + 2\\sqrt{2}"),
      ("нэг хурц өнцөг нь $\\sin\\alpha = \\frac{3}{5}$ нөхцөлийг хангана", "one acute angle $\\alpha$ has $\\sin\\alpha = \\frac{3}{5}$", "богино катетыг", "the shorter leg", 1, Q(4, 3), Q(5, 3), "", "", "")]


@F__.kind("multi-step", 3, [0, 1, 2])
def _(i):
    mn, en, am, ae, a, b, c, sd, eq, so = AP[i]
    x = sp.radsimp(2 * (a + b + c) / (a * b))
    n_ = lambda v: f"${L(sp.radsimp(sp.expand(v)))}$"
    if i == 2:
        w = ("Талууд нь $3k$, $4k$, $5k$ гэе. $\\frac{3k \\cdot 4k}{2} = 3k + 4k + 5k$ буюу $6k^2 = 12k$. $k > 0$ тул $k = 2$. Богино катет $3k = 6$.", "Let the sides be $3k$, $4k$, $5k$. $\\frac{3k \\cdot 4k}{2} = 3k + 4k + 5k$, that is, $6k^2 = 12k$. Since $k > 0$, $k = 2$. The shorter leg is $3k = 6$.")
    else:
        w = (f"Талууд нь ${sd}$. Нөхцөлөөс ${eq}$. $a > 0$ тул хоёр талыг $a$-д хуваана: ${so}$.", f"The sides are ${sd}$. The condition gives ${eq}$. Since $a > 0$, divide both sides by $a$: ${so}$.")
    wr = [(n_(x / 2), "half-lost", ("Талбайн томьёоны $\\frac{1}{2}$-ийг орхижээ.", "The $\\frac{1}{2}$ in the area formula was left out.")), (n_(x * c), "halfway", ("Энэ нь гипотенуз.", "That is the hypotenuse.")), (n_(x * b), "halfway", ("Энэ нь урт катет.", "That is the longer leg.")) if b != 1 else ("$4$", "side-lost", ("Периметрт гипотенузыг нэмээгүй байна.", "The hypotenuse was not added to the perimeter."))]
    return PT(f"Тэгш өнцөгт гурвалжны {mn}. Талуудыг сантиметрээр хэмжихэд талбай (см²) ба периметр (см) ижил тоогоор илэрхийлэгдэв. Гурвалжны {am} {'' if i == 2 else 'яг утгаар нь '}олоорой.".replace("гурвалжны нэг хурц өнцөг нь $\\sin", "гурвалжны нэг хурц $\\alpha$ өнцөг нь $\\sin"),
              f"In a right triangle {en}. The sides are measured in centimetres. The area in cm² and the perimeter in cm are the same number. Find {'' if i == 2 else 'the exact length of '}{ae} of the triangle.",
              u(x, "см", "cm"), [(tuple(t + s for t, s in zip((v[0], v[0]), (" см", " cm"))), *v[1:]) for v in wr], w,
              ("Гурван талыг нэг үсгээр илэрхийлж, талбай ба периметрийг тэнцүүлээрэй.", "Write all three sides with one letter and set the area equal to the perimeter."),
              [z(f"({sp.sstr(x)})**2*({sp.sstr(b)})/2", f"({sp.sstr(x)})*(1+({sp.sstr(b)})+({sp.sstr(c)}))")])


@F__.kind("figure", 3, [(3, 12, 13, 4), (3, 8, 10, 4), (2, 12, 11, 3)])
def _(p, q, w, x):
    y = w - x
    assert x * y == p * q and x < y and [v for v in range(1, w) if v * (w - v) == p * q] == [x, y]
    pts = {"A": (0, 0), "B": (w, 0), "C": (0, p), "D": (w, q), "M": (x, 0)}
    ok(an(pts["M"], pts["C"], pts["D"]), 90)
    fig = two(lambda i: geo_fig(pts, [seg("A", "M"), seg("M", "B"), seg("A", "C", ("%d м", "%d m")[i] % p), seg("B", "D", ("%d м", "%d m")[i] % q), seg("C", "M", dashed=True), seg("M", "D", dashed=True), ang("A", "C", "M", right=True), ang("B", "D", "M", right=True), ang("M", "C", "D", right=True)], show="ABCDM", height=230))
    bo = lambda a, b: (f"${a}$ м, ${b}$ м", f"${a}$ m, ${b}$ m")
    e = Q(w * p, p + q)
    mm = lambda v: u(v, "м", "m")
    return PT(f"Тэгш газарт ${p}$ м өндөр $AC$ багана, ${q}$ м өндөр $BD$ багана босоо зогсоно. $AB = {w}$ м. Баганын оройнуудаас $AB$ хэрчмийн $M$ цэг рүү хоёр утас татахад $\\angle CMD = 90^\\circ$ болов. Ийм $M$ цэг хоёр бий (зурагт нэгийг нь харуулав). $AM$ зайн боломжит хоёр утгыг багаас нь эхлэн таслалаар зааглаж бичээрэй.",
              f"Two vertical posts stand on level ground: $AC$ is ${p}$ m high and $BD$ is ${q}$ m high. $AB = {w}$ m. Two wires run from the tops of the posts to a point $M$ of the segment $AB$, and $\\angle CMD = 90^\\circ$. There are two such points $M$ (the figure shows one of them). Write the two possible values of the distance $AM$, the smaller one first, separated by a comma.",
              bo(x, y), [(mm(x), "one-lost", ("Квадрат тэгшитгэлийн нөгөө шийд ч $0$ ба $AB$-ийн хооронд байна.", "The other solution of the quadratic equation is also between $0$ and $AB$.")), (mm(y), "one-lost", ("Квадрат тэгшитгэлийн нөгөө шийд ч $0$ ба $AB$-ийн хооронд байна.", "The other solution of the quadratic equation is also between $0$ and $AB$.")), (mm(e), "same-angle", ("Энд хоёр утас газартай тэнцүү өнцөг үүсгэнэ. Харин бодлогод энэ хоёр өнцгийн нийлбэр $90^\\circ$.", "Here the two wires make equal angles with the ground. In the problem these two angles add up to $90^\\circ$."))],
              (f"$AM = x$ гэе. $\\angle AMC + \\angle BMD = 90^\\circ$ тул нэг өнцгийн тангенс нь нөгөөгийнхөө урвуу: $\\frac{{{p}}}{{x}} = \\frac{{{w} - x}}{{{q}}}$. Эндээс $x({w} - x) = {p * q}$, $x^2 - {w}x + {p * q} = 0$, $(x - {x})(x - {y}) = 0$. $x = {x}$ эсвэл $x = {y}$, хоёулаа ${w}$-аас бага тул тохирно.".replace(f"${w}$-аас", W(w, "abl")),
               f"Let $AM = x$. $\\angle AMC + \\angle BMD = 90^\\circ$, so the tangent of one angle is the reciprocal of the other: $\\frac{{{p}}}{{x}} = \\frac{{{w} - x}}{{{q}}}$. This gives $x({w} - x) = {p * q}$, $x^2 - {w}x + {p * q} = 0$ and $(x - {x})(x - {y}) = 0$. So $x = {x}$ or $x = {y}$. Both are less than ${w}$, so both are possible."),
              ("$\\angle AMC$ ба $\\angle BMD$ өнцгийн нийлбэр хэд вэ? Тэдгээрийн тангенсыг $x = AM$ зайгаар илэрхийлээрэй.", "What do $\\angle AMC$ and $\\angle BMD$ add up to? Write their tangents with the distance $x = AM$."),
              [f"Eq({x}*({w}-{x}), {p * q})", f"Eq({y}*({w}-{y}), {p * q})", f"Eq(({x}**2+{p}**2)+(({w}-{x})**2+{q}**2), {w}**2+({q}-{p})**2)", f"Eq(({y}**2+{p}**2)+(({w}-{y})**2+{q}**2), {w}**2+({q}-{p})**2)"], fig=fig)


def rat_(v):
    return L(Q(v))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Газрын зураг, зам, барилга", "Maps, roads and buildings"),
         ("Тэгш өнцөгт гурвалжнаа зурж, өнцгийг аль чиглэлээс хэмжсэнийг шалгаарай.", "Sketch the right triangle and check from which direction the angle is measured."),
         ("Газрын зураг, азимут, хурд, сүүдрийн бодлогод тэгш өнцөгт гурвалжныг олж бодох.", "Find and solve the right triangle in problems about maps, azimuths, speeds and shadows."),
         ("Дээшээ ба доошоо харах өнцгийг хэвтээ шугамаас, азимутыг хойд зүгээс цагийн зүүний дагуу хэмжинэ.", "Angles of elevation and depression are measured from the horizontal, an azimuth from the north, clockwise."))


@G.kind("figure", 1, [(1500, 20, 4, 5, 10000), (1420, 10, 5, 4, 25000), (1650, 20, 3, Q(5, 2), 20000)])
def _(h0, st, n_, cm_, sc):
    rise, hor = st * (n_ - 1), Q(cm_) * sc / 100
    g = Q(rise * 100, hor)
    pts, ob = {}, []
    xs = [3 * i + (0.5 if i % 2 and 0 < i < n_ - 1 else 0) for i in range(n_)]
    for i, x in enumerate(xs):
        for j in range(13):
            y = -3 + j * 0.5
            pts[f"c{i}_{j}"] = (x + 0.07 * y * y, y)
        ob += [seg(f"c{i}_{j}", f"c{i}_{j + 1}", color="blue") for j in range(12)]
        pts[f"n{i}"] = (x + 0.07 * 9, -3.6)
        ob.append(note(f"n{i}", h0 + i * st))
    pts |= {"A": (xs[0], 0), "B": (xs[-1], 0)}
    ob.append(seg("A", "B", dashed=True))
    pc = lambda v: f"${L(v)}\\%$" if Q(v).q != 1 else f"${v}\\%$"
    pd = lambda v: f"${dec(v)}\\%$"
    return PT(f"Газрын зураг дээр ижил өндөртэй цэгүүдийг цэнхэр шугамаар холбож, өндрийг нь метрээр бичжээ. Зургийн масштаб $1 : {sc // 1000}\\,000$, $AB$ хэрчим газрын зураг дээр ${dec(Q(cm_))}$ см урт. $A$-аас $B$ хүртэлх дундаж налуу, өөрөөр хэлбэл $AB$ шулууны хэвтээ чиглэлтэй үүсгэх өнцгийн тангенсыг хувиар илэрхийлээрэй.",
              f"On a map the blue lines join points of equal height. The heights are written in metres. The scale of the map is $1 : {sc // 1000}\\,000$, and the segment $AB$ is ${dec(Q(cm_))}$ cm long on the map. Find the average grade from $A$ to $B$, that is, the tangent of the angle that the straight line $AB$ makes with the horizontal, as a per cent.",
              pd(g), [(pd(Q(st * n_ * 100, hor)), "count-lines", ("Шугамын тоог авчээ. Өгсөлт нь шугам хоорондын зайн тоогоор тодорхойлогдоно.", "This counts the lines. The rise comes from the number of gaps between them.")), (pd(g / 10), "units", ("Нэгж шилжүүлэхдээ алджээ. $100$ см нь $1$ м.", "The change of units went wrong. $100$ cm is $1$ m.")), (pd(Q(st * 100, hor)), "arith", ("Зөвхөн хоёр зэргэлдээ шугамын өндрийн зөрүүг авчээ.", "This takes only the difference of two neighbouring lines.")), (pd(rise), "halfway", ("Энэ нь өндрийн зөрүү метрээр. Хэвтээ зайд хуваагаарай.", "That is the rise in metres. Divide it by the horizontal distance."))],
              (f"Өндрийн зөрүү ${h0 + rise} - {h0} = {rise}$ м. Хэвтээ зай ${dec(Q(cm_))} \\cdot {sc // 1000}\\,000$ см, өөрөөр хэлбэл ${hor}$ м. $\\frac{{{rise}}}{{{hor}}} = {dec(Q(rise, hor))}$, энэ нь ${L(g)}\\%$.", f"The rise is ${h0 + rise} - {h0} = {rise}$ m. The horizontal distance is ${dec(Q(cm_))} \\cdot {sc // 1000}\\,000$ cm, that is, ${hor}$ m. $\\frac{{{rise}}}{{{hor}}} = {dec(Q(rise, hor))}$, which is ${L(g)}\\%$."),
              ("Газрын зураг дээрх зай бол хэвтээ зай. $A$ ба $B$-гийн өндрийг зургаас уншина.", "The distance on a map is a horizontal distance. Read the heights of $A$ and $B$ in the figure."),
              [f"Eq(Rational({rise}*100, {S_(Q(cm_))}*{sc}/100), {S_(g)})"], fig=geo_fig(pts, ob, show="AB", height=190))


AZ = [("баруун зүгт $5$ км, урд зүгт $5\\sqrt{3}$ км", "$5$ km to the west and $5\\sqrt{3}$ km to the south", -5, -5 * sqrt(3), 210, "$180^\\circ + 30^\\circ = 210^\\circ$", 30, "урд", "south", "баруун", "west", "\\frac{5}{5\\sqrt{3}} = \\frac{\\sqrt{3}}{3}"),
      ("зүүн зүгт $6\\sqrt{3}$ км, урд зүгт $6$ км", "$6\\sqrt{3}$ km to the east and $6$ km to the south", 6 * sqrt(3), -6, 120, "$180^\\circ - 60^\\circ = 120^\\circ$", 60, "урд", "south", "зүүн", "east", "\\frac{6\\sqrt{3}}{6} = \\sqrt{3}"),
      ("баруун зүгт $4$ км, хойд зүгт $4$ км", "$4$ km to the west and $4$ km to the north", -4, Integer(4), 315, "$360^\\circ - 45^\\circ = 315^\\circ$", 45, "хойд", "north", "баруун", "west", "\\frac{4}{4} = 1")]


@G.kind("multi-step", 2, [0, 1, 2])
def _(i):
    mn, en, x, y, az, w, a, v, ve, h, he, fr_ = AZ[i]
    ok(math.degrees(math.atan2(float(x), float(y))) % 360, az)
    a3 = lambda t: f"${t % 360:03d}^\\circ$"
    wr = [(a3(a), "quadrant", (f"Энэ нь зөвхөн {v} зүгээс хэмжсэн хурц өнцөг. Азимутыг хойд зүгээс тоолно.", f"That is only the acute angle measured from the {ve}. An azimuth is counted from the north."))]
    if a != 45:
        wr.append((a3({210: 240, 120: 150}[az]), "swap-legs", ("Тангенсын хоёр катетыг сольжээ. Хурц өнцгийг хойд, урд чиглэлийн шугамаас хэмжээрэй.", "The two legs in the tangent are swapped. Measure the acute angle from the line that runs north and south.")))
    wr += [(a3(az + 180), "opposite-direction", ("Энэ нь эсрэг чиглэл буюу $B$-ээс $A$ руу чиглэсэн азимут.", "That is the opposite direction, the azimuth from $B$ to $A$.")), (a3(360 - az), "clockwise", ("Цагийн зүүний эсрэг тоолжээ.", "This counts counterclockwise."))]
    if az == 315:
        wr = [(a3(45), "quadrant", ("Энэ нь зөвхөн хурц өнцгийн хэмжээ. $045^\\circ$ азимут зүүн хойш заана.", "That is only the size of the acute angle. The azimuth $045^\\circ$ points to the north-east.")), (a3(225), "quadrant", ("$225^\\circ$ азимут баруун урагш заана.", "The azimuth $225^\\circ$ points to the south-west.")), (a3(135), "opposite-direction", ("Энэ нь эсрэг чиглэл буюу $B$-ээс $A$ руу чиглэсэн азимут.", "That is the opposite direction, the azimuth from $B$ to $A$."))]
    return PT(f"Азимут нь хойд зүгээс цагийн зүүний дагуу хэмжсэн өнцөг бөгөөд гурван цифрээр бичнэ. $B$ сум $A$ сумаас {mn} зайд байна. $A$-аас $B$ руу шууд явах азимутыг олоорой.",
              f"An azimuth is an angle measured clockwise from north and written with three digits. Village $B$ lies {en} of village $A$. Find the azimuth of the straight way from $A$ to $B$.",
              a3(az), wr,
              (f"$AB$ ба {v} зүгийн хоорондох хурц өнцөг $\\theta$-д {h} зүгийн зай эсрэг орших катет, {v} зүгийнх налсан катет: $~\\theta = {fr_}$, $\\theta = {a}^\\circ$. Цагийн зүүний дагуу хойд зүгээс тоолбол {w}.", f"Let $\\theta$ be the acute angle between $AB$ and the direction {ve}. The distance {he} is the opposite leg and the distance {ve} is the adjacent leg: $~\\theta = {fr_}$, so $\\theta = {a}^\\circ$. Clockwise from north this is {w}."),
              ("Хойд, урд чиглэлийн шугам ба $AB$-гийн хоорондох хурц өнцгийг эхэлж олоорой.", "First find the acute angle between $AB$ and the line that runs north and south."),
              [z(f"tan(pi*{a}/180)", f"Abs({sp.sstr(x)})/Abs({sp.sstr(y)})")])


@G.kind("find-the-mistake", 2, [(20, 37, "0.60", "0.80", 0), (50, 25, "0.42", "0.91", 1), (30, 53, "0.80", "0.60", 0)])
def _(d_, a, s, c, east):
    tr("sin", a, s), tr("cos", a, c)
    good, bad = (Q(s), Q(c)) if east else (Q(c), Q(s))
    fg, fb = ("sin", "cos") if east else ("cos", "sin")
    zg = ("зүүн", "east") if east else ("хойд", "north")
    N = pol((0, 0), 0.75 * d_, 90)
    B_ = pol((0, 0), d_, 90 - a)
    pts = {"A": (0, 0), "N": N, "B": B_}
    fig = two(lambda k: geo_fig({"A": (0, 0), "n": N, "B": B_, "nn": (0, N[1] + .11 * d_)}, [seg("A", "n", arrows=1), seg("A", "B", (f"{d_} км", f"{d_} km")[k]), ang("A", "n", "B", f"{a}°"), note("nn", ("Хойд", "North")[k])], show="AB", height=190))
    km = lambda v: u(dec(Q(v)), "км", "km")
    return PT(f"Машин $A$-аас $0{a}^\\circ$ азимутаар ${d_}$ км явж $B$-д хүрэв (азимутыг хойд зүгээс цагийн зүүний дагуу хэмжинэ). Бат «{zg[0]} зүг рүү ${d_}\\{fb} {a}^\\circ$ км явжээ» гэсэн нь буруу. $\\sin {a}^\\circ \\approx {s}$, $\\cos {a}^\\circ \\approx {c}$. Машин {zg[0]} зүг рүү үнэндээ хэдэн километр явсан бэ? Өгсөн утгыг ашиглаарай.",
              f"A car drives ${d_}$ km from $A$ to $B$ on the azimuth $0{a}^\\circ$ (an azimuth is measured clockwise from north). Bat says that it went ${d_}\\{fb} {a}^\\circ$ km to the {zg[1]}, which is wrong. $\\sin {a}^\\circ \\approx {s}$, $\\cos {a}^\\circ \\approx {c}$. How many kilometres to the {zg[1]} did it really go? Use the given values.",
              km(d_ * good), [(km(d_ * bad), "swap-legs", ("Энэ нь Батын хариу. Өнцгийг хойд зүгээс хэмждэгийг анхаараарай.", "That is Bat's answer. Remember that the angle is measured from the north.")), (km(d_), "arith", ("Энэ нь бүх зам буюу гипотенуз.", "That is the whole way, the hypotenuse.")), (km(d_ * Q(s) + d_ * Q(c)), "legs-added", ("Хоёр катетыг нэмжээ. Нэг чиглэлийнхийг л асуусан.", "The two legs were added. Only one direction is asked for."))],
              (f"Хойд зүгийн шугам өнцөгт налсан, зүүн зүгийнх өнцгийн эсрэг орших катет. {zg[0].capitalize()} зүг рүү ${d_}\\{fg} {a}^\\circ \\approx {d_} \\cdot {dec(good) if good != Q(1, 1) else 1} = {dec(d_ * good)}$ км.", f"The way north is the leg adjacent to the angle and the way east is the leg opposite it. To the {zg[1]} it is ${d_}\\{fg} {a}^\\circ \\approx {d_} \\cdot {dec(good)} = {dec(d_ * good)}$ km."),
              ("$B$-ээс хойд зүгийн шугамд перпендикуляр буулгаарай.", "Drop a perpendicular from $B$ to the line that points north."),
              [f"Eq({d_}*{S_(s if east else c)}, {S_(d_ * good)})", f"Abs(N({fg}(pi*{a}/180)) - {S_(good)}) < Rational(6,1000)"], fig=fig)


@G.kind("compare", 2, [("0.8", "0.2", "2.5", "0.6"), ("1", "0.25", "1.6", "0.4"), ("0.8", "0.3", "1.6", "0.6")])
def _(v1, s2, v2, H):
    a, b, h = Q(v1) / 2, Q(s2) * Q(v2), Q(H)
    t1, t2 = h / a * 60, h / b * 60
    df = abs(t1 - t2)
    assert t1.q == t2.q == 1 and t1 != t2
    mi = lambda v: u(dec(Q(v)), "минут", "minutes")
    f1, f2 = h / Q(v1) * 60, h / Q(v2) * 60
    hm = int(h * 1000)
    return PT(f"Уулын нэг бэлээс нэг оргил руу хоёр шулуун зам гарна. $P$ зам хэвтээ чиглэлтэй $30^\\circ$ өнцөг үүсгэнэ, түүгээр нэг цагт ${v1}$ км явна. $Q$ зам $\\beta$ өнцөг үүсгэнэ, $\\sin\\beta = {s2}$, түүгээр нэг цагт ${v2}$ км явна. Оргил бэлээсээ ${hm}$ м өндөр. Нэг замаар нөгөөгөөс нь хэдэн минутаар түрүүлж хүрэх вэ?",
              f"Two straight trails go from the foot of a mountain to the same peak. Trail $P$ makes an angle of $30^\\circ$ with the horizontal, and a hiker walks along it at ${v1}$ km per hour. Trail $Q$ makes an angle $\\beta$ with $\\sin\\beta = {s2}$, and a hiker walks along it at ${v2}$ km per hour. The peak is ${hm}$ m above the foot. By how many minutes is one trail quicker than the other?",
              mi(df), [(mi(abs(f1 - f2)), "slope-ignored", ("Өндрийг замын хурдад шууд хуваажээ. Зам өндрөөсөө урт.", "This divides the height by the walking speed. The trail is longer than the height.")), (mi(t1), "halfway", ("Энэ нь $P$ замаар явах хугацаа.", "That is the time on trail $P$.")), (mi(t2), "halfway", ("Энэ нь $Q$ замаар явах хугацаа.", "That is the time on trail $Q$."))],
              (f"Нэг цагт $P$ замаар ${v1} \\cdot \\sin 30^\\circ = {dec(a)}$ км, $Q$ замаар ${v2} \\cdot {s2} = {dec(b)}$ км өндөрсөнө. ${dec(h)}$ км өндөрт $P$-ээр $\\frac{{{dec(h)}}}{{{dec(a)}}} \\cdot 60 = {t1}$ минут, $Q$-гээр $\\frac{{{dec(h)}}}{{{dec(b)}}} \\cdot 60 = {t2}$ минут. Зөрүү ${df}$ минут.", f"In one hour a hiker gains ${v1} \\cdot \\sin 30^\\circ = {dec(a)}$ km of height on $P$ and ${v2} \\cdot {s2} = {dec(b)}$ km on $Q$. For ${dec(h)}$ km this takes $\\frac{{{dec(h)}}}{{{dec(a)}}} \\cdot 60 = {t1}$ minutes on $P$ and $\\frac{{{dec(h)}}}{{{dec(b)}}} \\cdot 60 = {t2}$ minutes on $Q$. The difference is ${df}$ minutes."),
              ("Нэг цагт хэдэн километр өндөрсөхийг зам тус бүрд олоорой.", "For each trail find how much height is gained in one hour."),
              [f"Eq(Abs(60*{S_(h)}/({S_(v1)}*sin(pi/6)) - 60*{S_(h)}/({S_(v2)}*{S_(s2)})), {df})"])


@G.kind("figure", 3, [(20, 8, 50, 12, 5), (25, 10, 60, 14, 6), (18, 9, 46, 16, 8)])
def _(d1, h1, d2, n_, ans):
    t = Q(h1, d1)
    hid = t * d2
    first = next(k for k in range(1, n_ + 1) if 3 * (k - 1) >= hid)
    assert n_ - first + 1 == ans
    part = hid % 3 != 0
    H2 = 3 * n_
    pts = {"A": (0, 0), "a": (d1, 0), "b": (d1, h1), "c": (d1 + 8, h1), "d": (d1 + 8, 0), "e": (d2, 0), "f": (d2, H2), "g": (d2 + 10, H2), "h": (d2 + 10, 0), "s": (d2, float(hid)),
           "x0": (0, -.14 * H2), "x1": (d1, -.14 * H2), "y0": (0, -.42 * H2), "y1": (d2, -.42 * H2), "z": (d2 + 12, 0)}
    fl = []
    for i in range(1, n_):
        pts |= {f"i{i}": (d2, 3 * i), f"j{i}": (d2 + 10, 3 * i)}
        fl.append(seg(f"i{i}", f"j{i}", color="#c5cad3"))
    fig = two(lambda k: geo_fig(pts, [polygon("a", "b", "c", "d", fill=True), *fl, seg("A", "z"), seg("a", "b", (f"{h1} м", f"{h1} m")[k]), seg("b", "c"), seg("c", "d"), seg("e", "f"), seg("f", "g"), seg("g", "h"), seg("A", "b", dashed=True),
                                      seg("x0", "x1", (f"{d1} м", f"{d1} m")[k], dashed=True), seg("y0", "y1", (f"{d2} м", f"{d2} m")[k], dashed=True)], show="A", height=230))
    wr = [(f"${ans + 1}$", "partly-hidden", (f"Газраас {W(first - 1, 'gen').replace('$-', '$ дугаар ') if False else f'${first - 1}$ дугаар'} давхар хүртэл бүтэн юм уу хэсэгчлэн далдлагдана. Зөвхөн бүтэн харагдах давхрыг тоолоорой.", f"Every floor up to number ${first - 1}$ is hidden completely or in part. Count only the floors that can be seen completely.")),
          (f"${first - 1}$", "halfway", ("Энэ нь бүтэн харагдахгүй давхрын тоо.", "That is the number of floors that cannot be seen completely.")), (f"${n_ - math.ceil(Q(h1, 3))}$", "sight-line-flat", ("Харцын шугамыг хэвтээ гэж үзжээ. Энэ шугам холдох тусам дээшилнэ.", "This takes the line of sight as horizontal. It rises with the distance.")), (f"${n_}$", "arith", ("Урд талын барилга доод давхруудыг халхална.", "The front building hides the lower floors."))]
    return PT(f"Газрын $A$ цэгээс урд талын барилгын дээгүүр ард талын барилгыг харна. Барилгууд $A$-аас ${d1}$ м ба ${d2}$ м зайд, урд талынх нь ${h1}$ м өндөр (зураг). Ард талын барилга ${n_}$ давхар, давхар бүр $3$ м өндөр. $A$-аас хэдэн давхар нь бүтэн харагдах вэ?",
              f"From the point $A$ on the ground a building is seen over the top of another building in front of it. The buildings are ${d1}$ m and ${d2}$ m from $A$, and the front one is ${h1}$ m high (see the figure). The back building has ${n_}$ floors, each $3$ m high. How many of its floors can be seen completely from $A$?",
              f"${ans}$", wr,
              (f"Харцын шугамын өнцгийн тангенс $\\frac{{{h1}}}{{{d1}}} = {dec(t)}$. Ард талын барилга дээр энэ шугам ${d2} \\cdot {dec(t)} = {dec(hid)}$ м өндөрт тусна. ${dec(hid)} : 3$ {'нь бүхэл биш тул' if part else 'нь бүхэл тоо тул'} доод ${first - 1}$ давхар бүтэн харагдахгүй. Үлдсэн ${n_} - {first - 1} = {ans}$ давхар бүтэн харагдана.", f"The tangent of the angle of the line of sight is $\\frac{{{h1}}}{{{d1}}} = {dec(t)}$. It reaches the back building at a height of ${d2} \\cdot {dec(t)} = {dec(hid)}$ m. Since ${dec(hid)} : 3$ {'is not a whole number,' if part else 'is a whole number,'} the lowest ${first - 1}$ floors cannot be seen completely. The other ${n_} - {first - 1} = {ans}$ floors can."),
              ("Урд барилгын оройг дайрсан харцын шугам ард барилгад ямар өндөрт тусах вэ?", "At what height does the line of sight over the front building reach the back one?"),
              [f"3*({n_}-{ans}) >= {S_(hid)}", f"3*({n_}-{ans}-1) < {S_(hid)}", f"Eq(Rational({h1},{d1})*{d2}, {S_(hid)})"], fig=fig)


@G.kind("figure", 3, [(30, 30), (45, 30), (60, 45)])
def _(a, b):
    l = 2
    base, h = l * SD("cos", a), l * SD("sin", a)
    sh = sp.radsimp(h / SD("tan", b))
    D__ = sp.radsimp(base + sh)
    x, y, w = float(base), float(h), float(D__)
    pts = {"A": (0, 0), "T": (x, y), "B": (w, 0), "U": (w + x, y), "g0": (-.4, 0), "g1": (w + x + .4, 0), "f": (x, 0)}
    fig = two(lambda k: geo_fig(pts, [seg("g0", "g1"), seg("A", "T", ("2 м", "2 m")[k], color="blue"), seg("B", "U", color="blue"), seg("T", "B", dashed=True), ang("A", "g1", "T", f"{a}°"), ang("B", "T", "A", f"{b}°")], show="AB", height=150))
    mm = lambda v: u(sp.radsimp(v), "м", "m")
    return PT(f"Нарны хавтангуудыг эгнүүлэн тавив. Хавтан бүр $2$ м урт, газартай ${a}^\\circ$ өнцөг үүсгэнэ. Зурагт хажуугаас нь харуулав: хавтанг цэнхрээр, нарны туяаг тасархай зураасаар зурсан. Нар газартай ${b}^\\circ$ өнцөг үүсгэх үед урд эгнээний сүүдэр дараагийн эгнээний доод ирмэгт яг хүрч байна. $AB$ зайг яг утгаар нь бичээрэй.",
              f"Solar panels stand in rows. Each panel is $2$ m long and makes an angle of ${a}^\\circ$ with the ground. The figure shows them from the side: the panels are blue and a ray of the sun is dashed. When the sun is at an angle of ${b}^\\circ$ to the ground, the shadow of the front row just reaches the lower edge of the next row. Write the exact distance $AB$.",
              mm(D__), [(mm(sh), "part-lost", ("Энэ нь зөвхөн хавтангийн дээд ирмэгээс $B$ хүртэлх хэвтээ зай.", "That is only the horizontal distance from the top edge of the panel to $B$.")), (mm(base), "part-lost", ("Энэ нь зөвхөн хавтангийн доорх хэвтээ зай.", "That is only the horizontal distance under the panel.")), (mm(2 + sh), "hypotenuse-as-leg", ("Хавтангийн уртыг хэвтээ зай болгон авчээ. Хавтан бол гипотенуз.", "This takes the length of the panel as a horizontal distance. The panel is the hypotenuse.")), (mm(base + h), "other-ratio", ("Хавтангийн өндрийг сүүдрийн урт гэж авчээ.", "This takes the height of the panel for the length of the shadow."))],
              (f"Хавтангийн дээд ирмэг $2\\sin {a}^\\circ = {L(h)}$ м өндөрт, $A$-аас хэвтээ чиглэлд $2\\cos {a}^\\circ = {L(base)}$ м зайд байна. Тэндээс $B$ хүртэл ${L(h)} : ~{b}^\\circ = {L(sh)}$ м. $AB = {L(base)} + {L(sh)}{'' if L(D__) == L(base) + ' + ' + L(sh) else ' = ' + L(D__)}$ м.", f"The top edge of the panel is $2\\sin {a}^\\circ = {L(h)}$ m high and $2\\cos {a}^\\circ = {L(base)}$ m from $A$ horizontally. From there to $B$ it is ${L(h)} : ~{b}^\\circ = {L(sh)}$ m. $AB = {L(base)} + {L(sh)}{'' if L(D__) == L(base) + ' + ' + L(sh) else ' = ' + L(D__)}$ m."),
              ("Хавтангийн дээд ирмэгээс газарт перпендикуляр буулгаад хоёр тэгш өнцөгт гурвалжин гаргаарай.", "Drop a perpendicular from the top edge of the panel to the ground. It makes two right triangles."),
              [z(f"2*cos(pi*{a}/180)+2*sin(pi*{a}/180)/tan(pi*{b}/180)", sp.sstr(D__))], fig=fig)


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Шалгах, үндэслэх", "Checking and reasoning"),
          ("Хариу бодохоос гадна томьёо, өгөгдөл, дүгнэлт зөв эсэхийг шалгаарай.", "Here you check formulas, data and conclusions as well as finding answers."),
          ("Нэгж, захын тохиолдол, жишээ ашиглан тригонометрийн томьёо, дүгнэлтийг шалгах.", "Test trigonometric formulas and claims with units, limiting cases and examples."),
          ("Синус, косинус, тангенс нь нэгжгүй тоо. Хурц өнцөгт $0 < \\sin\\theta < 1$, $0 < \\cos\\theta < 1$, харин тангенс ямар ч эерэг утга авна.", "Sine, cosine and tangent are numbers with no unit. For an acute angle $0 < \\sin\\theta < 1$ and $0 < \\cos\\theta < 1$, while the tangent can be any positive number."))

UN = [(("$S$ талбайг", "the area $S$"), ["S = \\frac{c^2 \\sin A \\cos A}{2}", "S = \\frac{a^2}{2~A}", "S = \\frac{c \\sin A \\cos A}{2}", "S = \\frac{b^2 ~A}{2}"], 3, ("Баруун тал нь урт (см) гарна, харин талбай см²-ээр хэмжигдэнэ.", "The right side is a length in cm, but an area is measured in cm²."),
       ["c**2*s*k/2", "a**2/(2*t)", "c*s*k/2", "b**2*t/2"], "a*b/2"),
      (("$P$ периметрийг", "the perimeter $P$"), ["P = c(1 + \\sin A + \\cos A)", "P = a + b + ab", "P = b\\left(1 + ~A + \\frac{1}{\\cos A}\\right)", "P = a + b + \\sqrt{a^2 + b^2}"], 2, ("$a + b$ нь см, $ab$ нь см² тул эдгээрийг нэмж болохгүй.", "$a + b$ is in cm and $ab$ is in cm², and these cannot be added."),
       ["c*(1+s+k)", "a+b+a*b", "b*(1+t+1/k)", "a+b+sqrt(a**2+b**2)"], "a+b+c"),
      (("гипотенузад буусан $h$ өндрийг", "the altitude $h$ to the hypotenuse"), ["h = b\\sin A", "h = \\frac{ab}{c}", "h = c \\sin A \\cos A", "h = ab \\sin A"], 4, ("Баруун тал нь см² гарна, харин өндөр см-ээр хэмжигдэнэ.", "The right side is in cm², but a height is measured in cm."),
       ["b*s", "a*b/c", "c*s*k", "a*b*s"], "a*b/c")]


@H_.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    (am, ae), fs, k, why, py, true = UN[i]
    val = dict(a=Integer(6), b=Integer(8), c=Integer(10), s=Q(3, 5), k=Q(4, 5), t=Q(3, 4))
    e = lambda q: sp.sympify(q, locals=val)
    assert [e(q) == e(true) for q in py] == [j + 1 != k for j in range(4)]
    T = rows(("Томьёо", "Formula"), [f"${f}$" for f in fs])
    fb = ("Энэ томьёоны хоёр талын нэгж ижил. $a = 6$, $b = 8$, $c = 10$ үед ч зөв утга өгнө.", "Both sides of this formula have the same unit. For $a = 6$, $b = 8$, $c = 10$ it also gives the correct value.")
    sub = {k_: str(v) if k_ in "abc" else S_(v) for k_, v in val.items()}
    expr = re.sub(r"\b[abcskt]\b", lambda m_: f"({sub[m_[0]]})", py[k - 1])
    texpr = re.sub(r"\b[abcskt]\b", lambda m_: f"({sub[m_[0]]})", true)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $BC = a$, $AC = b$, $AB = c$, уртыг сантиметрээр хэмжсэн. Хүснэгтэд {am} илэрхийлсэн томьёонууд байна. Нэг нь буруу. Үүнийг нэгжээр нь шууд мэдэж болно. Буруу томьёоны дугаарыг бичээрэй.{T[0]}",
              f"In triangle $ABC$, $\\angle C = 90^\\circ$, $BC = a$, $AC = b$, $AB = c$, and lengths are in centimetres. The table has formulas for {ae}. One of them is wrong, and the units alone show it. Write the number of the wrong formula.{T[1]}",
              f"${k}$", [(f"${j + 1}$", "not-asked", fb) for j in range(4) if j + 1 != k], why,
              ("Синус, косинус, тангенс нэгжгүй. Баруун талд хэдэн урт үржигдсэнийг тоолоорой.", "Sine, cosine and tangent have no unit. Count how many lengths are multiplied on the right side."),
              [f"Ne({expr}, {texpr})"])


@H_.kind("explain", 2, [0, 1, 2])
def _(i):
    s, k, why, ck, w = [
        (("Тэгш өнцөгт гурвалжны $\\sin A$ рационал тоо бол $\\cos A$ ч рационал тоо байна.", "If $\\sin A$ is a rational number in a right triangle, then $\\cos A$ is rational too."), 1,
         ("$\\sin A = \\frac{3}{5}$ бол $\\cos A = \\frac{4}{5}$, рационал. $\\sin A = \\frac{1}{2}$ бол $\\cos A = \\frac{\\sqrt{3}}{2}$, иррационал. Иймд заримдаа үнэн.", "If $\\sin A = \\frac{3}{5}$, then $\\cos A = \\frac{4}{5}$ is rational. If $\\sin A = \\frac{1}{2}$, then $\\cos A = \\frac{\\sqrt{3}}{2}$ is irrational. So it is sometimes true."),
         ["Eq(sqrt(1-Rational(3,5)**2), Rational(4,5))", "Eq(sqrt(1-Rational(1,2)**2), sqrt(3)/2)"], ("$\\sin A = \\frac{3}{5}$ ба $\\sin A = \\frac{1}{2}$ үед шалгаарай.", "Try $\\sin A = \\frac{3}{5}$ and $\\sin A = \\frac{1}{2}$.")),
        (("Тэгш өнцөгт гурвалжны гурван тал бүгд бүхэл тоо бол түүний нэг хурц өнцөг нь $60^\\circ$ байна.", "If all three sides of a right triangle are whole numbers, then one of its acute angles is $60^\\circ$."), 2,
         ("Талууд бүхэл бол тангенс нь хоёр бүхэл тооны харьцаа, рационал тоо. Гэтэл $~60^\\circ = \\sqrt{3}$ иррационал. Иймд хэзээ ч үгүй.", "With whole sides the tangent is a quotient of whole numbers, so it is rational. But $~60^\\circ = \\sqrt{3}$ is irrational. So it is never true."),
         ["Eq(tan(pi/3), sqrt(3))"], ("$~60^\\circ$ ямар тоо вэ? Бүхэл талуудын харьцаа ийм байж чадах уу?", "What kind of number is $~60^\\circ$? Can a quotient of whole sides be equal to it?")),
        (("Тэгш өнцөгт гурвалжны $~A > 1$ бол $BC$ тал $AC$ талаас урт байна ($\\angle C = 90^\\circ$).", "If $~A > 1$ in a right triangle with $\\angle C = 90^\\circ$, then the side $BC$ is longer than the side $AC$."), 0,
         ("$~A = \\frac{BC}{AC}$. Энэ нь $1$-ээс их гэдэг нь $BC > AC$ гэсэнтэй адил. Иймд үргэлж үнэн.", "$~A = \\frac{BC}{AC}$. This is greater than $1$ exactly when $BC > AC$. So it is always true."),
         ["Rational(4,3) > 1"], ("$~A$-г хоёр катетаар бичээд үзээрэй.", "Write $~A$ with the two legs."))][i]
    return PT(f"«{s[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгсийн нэгээр хариулаарай.",
              f"“{s[1]}” How often is this true? Answer with one of the words always, sometimes, never.",
              ASN[k], [(ASN[j], "example", w) for j in range(3) if j != k] + [(("мэдэх боломжгүй", "cannot be known"), "example", ("Тодорхой жишээ эсвэл тодорхойлолтоор шийдэж болно.", "An example or a definition decides it."))],
              why, ("Нэг хоёр тодорхой гурвалжин дээр шалгаад, дараа нь ерөнхий шалтгааныг хайгаарай.", "Test it on one or two triangles, then look for a general reason."), ck)


@H_.kind("compare", 1, [(250, 20, "0.364", "0.4"), (300, 17, "0.306", "0.3"), (400, 8, "0.141", "0.1")])
def _(d_, a, t, r):
    tr("tan", a, t, 3)
    assert Q(r) == Q(str(round(float(t), 1)))
    x, y = d_ * Q(t), d_ * Q(r)
    mm = lambda v: u(dec(v), "м", "m")
    return PT(f"Хадны суурийн цэгээс ${d_}$ м зайд байгаа ажиглагч оройг нь ${a}^\\circ$ дээшээ харах өнцгөөр харна. $~{a}^\\circ \\approx {t}$. Билгүүн бодохынхоо өмнө энэ утгыг ${r}$ болгож тоймлов. Түүний олсон өндөр өгсөн утгаар бодсон өндрөөс хэдэн метрээр зөрөх вэ?",
              f"An observer is ${d_}$ m from the foot of a cliff and sees its top at an angle of elevation of ${a}^\\circ$. $~{a}^\\circ \\approx {t}$. Bilguun rounds this value to ${r}$ before he multiplies. By how many metres does his height differ from the height found with the given value?",
              mm(abs(x - y)), [(mm(y), "halfway", ("Энэ нь Билгүүний олсон өндөр. Зөрүүг олоорой.", "That is Bilguun's height. Find the difference.")), (mm(x), "halfway", ("Энэ нь өгсөн утгаар бодсон өндөр. Зөрүүг олоорой.", "That is the height found with the given value. Find the difference.")), (mm(abs(Q(t) - Q(r))), "scale-lost", ("Энэ нь зөвхөн тангенсын зөрүү. Энэ алдаа зайгаар үржигдэнэ.", "That is only the difference of the tangents. The distance multiplies this error."))],
              (f"${d_} \\cdot {t} = {dec(x)}$ м, ${d_} \\cdot {r} = {dec(y)}$ м. Зөрүү ${dec(abs(x - y))}$ м. Тоймлолтыг хамгийн сүүлд хийх хэрэгтэй.", f"${d_} \\cdot {t} = {dec(x)}$ m and ${d_} \\cdot {r} = {dec(y)}$ m. They differ by ${dec(abs(x - y))}$ m. Round only at the very end."),
              ("Өндрийг хоёр утгаар тус тусад нь олоорой.", "Find the height with each of the two values."), [f"Eq({d_}*Abs({S_(t)}-{S_(r)}), {S_(abs(x - y))})"])


@H_.kind("find-the-mistake", 3, [(0, 3), (0, 9), (1, 6)])
def _(typ, h):
    r3 = sqrt(3)
    lo, hi, mid_ = (h / r3, h * r3, Integer(h)) if typ == 0 else (h / r3, h * r3, Integer(h))
    mean = sp.radsimp((lo + hi) / 2)
    df = sp.expand(mean - mid_)
    mm = lambda v: u(sp.radsimp(sp.expand(v)), "м", "m")
    if typ == 0:
        st = (f"Босоо багана ${h}$ м өндөр. Нарны туяа газартай $30^\\circ$ үүсгэхэд сүүдэр нь ${L(hi)}$ м, $60^\\circ$ үүсгэхэд ${L(sp.radsimp(lo))}$ м. $45^\\circ$ бол $30^\\circ$ ба $60^\\circ$-ын яг дунд тул Номин $45^\\circ$ үеийн сүүдрийг эдгээр хоёр уртын дундаж гэж бодов. Түүний хариу бодит сүүдрээс хэдэн метрээр урт вэ? Яг утгаар нь бичээрэй.",
              f"A vertical pole is ${h}$ m high. Its shadow is ${L(hi)}$ m long when the sun's rays make an angle of $30^\\circ$ with the ground, and ${L(sp.radsimp(lo))}$ m when they make $60^\\circ$. Since $45^\\circ$ is halfway between $30^\\circ$ and $60^\\circ$, Nomin takes the mean of these two lengths as the shadow at $45^\\circ$. By how many metres is her answer longer than the real shadow? Give the exact value.")
        nm = ("сүүдэр", "shadow")
    else:
        st = (f"Багануудыг ${h}$ м зайнаас харна. Оройг нь $30^\\circ$ дээшээ харах өнцгөөр харвал багана ${L(sp.radsimp(lo))}$ м, $60^\\circ$ өнцгөөр харвал ${L(hi)}$ м өндөр. Номин $45^\\circ$ өнцгөөр харагдах баганын өндрийг эдгээр хоёр өндрийн дундаж гэж бодов. Түүний хариу бодит өндрөөс хэдэн метрээр их вэ? Яг утгаар нь бичээрэй. Ажиглагчийн нүдний өндрийг тооцохгүй.",
              f"Poles are looked at from a distance of ${h}$ m. If the angle of elevation of the top is $30^\\circ$, the pole is ${L(sp.radsimp(lo))}$ m high, and if it is $60^\\circ$, the pole is ${L(hi)}$ m high. Nomin takes the mean of these two heights as the height of a pole seen at $45^\\circ$. By how many metres is her answer greater than the real height? Give the exact value. Ignore the height of the observer's eyes.")
        nm = ("өндөр", "height")
    return PT(st[0], st[1], mm(df), [(mm(mean), "halfway", ("Энэ нь Номингийн хариу. Бодит утгыг хасаарай.", "That is Nomin's answer. Subtract the real value.")), (mm(mid_), "halfway", ("Энэ нь бодит утга. Номингийн хариутай жишээрэй.", "That is the real value. Compare it with Nomin's answer.")), (mm(0), "linear-taken", ("Тангенс өнцөгт пропорционал өөрчлөгддөггүй тул дундаж нь бодит утгатай тэнцэхгүй.", "The tangent does not change in proportion to the angle, so the mean is not the real value."))],
              (f"Дундаж нь $\\frac{{{L(hi)} + {L(sp.radsimp(lo))}}}{{2}} = {L(mean)}$ м. $~45^\\circ = 1$ тул бодит {nm[0]} ${h}$ м. Зөрүү ${L(df)}$ м.".replace("$\\frac{" + L(hi) + " + " + L(sp.radsimp(lo)), "$\\frac{" + L(hi) + " + " + L(sp.radsimp(lo))), f"The mean is $\\frac{{{L(hi)} + {L(sp.radsimp(lo))}}}{{2}} = {L(mean)}$ m. $~45^\\circ = 1$, so the real {nm[1]} is ${h}$ m. The difference is ${L(df)}$ m."),
              ("$45^\\circ$ өнцгийн тангенсыг ашиглаж бодит утгыг олоорой.", "Use the tangent of $45^\\circ$ to find the real value."), [z(f"({h}*sqrt(3)+{h}/sqrt(3))/2-{h}/tan(pi/4)", sp.sstr(df))])


SU = [([("Хоёр хурц өнцөг", "Both acute angles"), ("Гипотенуз ба $\\sin A$", "The hypotenuse and $\\sin A$"), ("$BC$ катет ба $~A$", "The leg $BC$ and $~A$"), ("Хоёр катет", "Both legs")], 1, ("Өнцгүүд нь тэнцүү, хэмжээ нь өөр гурвалжин хязгааргүй олон. Бусад мөрөнд дор хаяж нэг урт мэдэгдэж байгаа тул талуудыг нэг утгатай олно.", "There are infinitely many triangles with these angles and different sizes. The other rows give at least one length, so all sides can be found in one way."), "Eq(Rational(3,5), Rational(6,10))"),
      ([("Катетуудын нийлбэр ба $~A$", "The sum of the legs and $~A$"), ("Периметр ба $\\angle A$", "The perimeter and $\\angle A$"), ("$\\sin A$ ба $\\cos A$", "$\\sin A$ and $\\cos A$"), ("Гипотенузад буусан өндөр ба $\\angle A$", "The altitude to the hypotenuse and $\\angle A$")], 3, ("$\\sin A$, $\\cos A$ хоёр зөвхөн $A$ өнцгийг тодорхойлно, хэмжээг биш. Бусад мөрөнд нэг урт байгаа тул масштаб нь тогтоно.", "$\\sin A$ and $\\cos A$ fix only the angle $A$, not the size. Every other row has a length, which fixes the scale."), "Eq(Rational(4,5), Rational(8,10))"),
      ([("Талбай ба $~A$", "The area and $~A$"), ("$~A$ ба $~B$", "$~A$ and $~B$"), ("Гипотенуз ба катетуудын харьцаа", "The hypotenuse and the ratio of the legs"), ("Периметр ба $\\sin A$", "The perimeter and $\\sin A$")], 2, ("$~B = \\frac{1}{~A}$ тул хоёр дахь тоо шинэ зүйл хэлэхгүй. Зөвхөн өнцөг мэдэгдэнэ. Бусад мөрөнд урт эсвэл талбай байгаа тул хэмжээ нь тогтоно.", "$~B = \\frac{1}{~A}$, so the second number says nothing new. Only the angles are known. The other rows give a length or an area, which fixes the size."), "Eq(Rational(3,4)*Rational(4,3), 1)")]


@H_.kind("explain", 2, [0, 1, 2])
def _(i):
    R_, k, why, ck = SU[i]
    T = rows(("Мэдэгдэж байгаа зүйл", "What is known"), R_)
    fb = ("Энэ мөр гурвалжны хэлбэр ба хэмжээг хоёуланг нь тогтооно.", "This row fixes both the shape and the size of the triangle.")
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$. Хүснэгтийн гурван мөрийн өгөгдлөөс талуудыг нэг утгатай олж болно. Нэг мөрийнхөөс болохгүй. Түүний дугаарыг бичээрэй.{T[0]}",
              f"In triangle $ABC$, $\\angle C = 90^\\circ$. The data in three rows of the table fix the lengths of all the sides. The data in one row do not. Write its number.{T[1]}",
              f"${k}$", [(f"${j + 1}$", "not-asked", fb) for j in range(4) if j + 1 != k], why,
              ("Гурвалжныг хоёр дахин томруулахад мөрийн аль тоо өөрчлөгдөх вэ?", "If the triangle is made twice as large, do the numbers in the row change?"), [ck])


@H_.kind("reverse", 2, [("sin", "2a - 3", 7, 2, -3, 3), ("cos", "3a - 4", 14, 3, -4, 4), ("tan", "12 - 2a", 5, -2, 12, 5)])
def _(f, e, m_, p, q, k):
    good = [a for a in range(1, 60) if 0 < p * a + q and (f == "tan" or p * a + q < m_)]
    assert len(good) == k
    gl = ", ".join(f"${v}$" for v in good)
    nm = "~" if f == "tan" else f"\\{f}"
    if f != "tan":
        inc = [a for a in range(1, 60) if 0 <= p * a + q <= m_]
        w = (f"Хурц өнцөгт $0 < \\{f}\\theta < 1$ тул $0 < {e} < {m_}$, эндээс ${L(Q(-q, p))} < a < {L(Q(m_ - q, p))}$. Ийм натурал тоонууд нь {gl}. Тэдгээрийн тоо ${k}$.", f"For an acute angle $0 < \\{f}\\theta < 1$, so $0 < {e} < {m_}$, that is, ${L(Q(-q, p))} < a < {L(Q(m_ - q, p))}$. The natural numbers here are {gl}. That makes ${k}$ values.")
        wr = [(f"${k + 1}$", "bound", ("Нэг утга илүү тоолсон байна. Харьцаа $0$ ба $1$-ийн хооронд, захын утгыг авахгүй.", "One value too many. The ratio lies between $0$ and $1$ and cannot equal either.")), (f"${k - 1}$", "bound", ("Нэг утга дутуу байна. Давхар тэнцэтгэл бишийг бодоод, доторх бүх натурал тоог тоолоорой.", "One value is missing. Solve the double inequality and count all the natural numbers in it.")), (f"${m_ - 1}$", "bound", (f"Энэ нь хүртвэр байж болох бүх тооны тоо. Гэвч хүртвэр бүр ${e}$ хэлбэрийн байх ёстой.", f"This counts all possible numerators. But the numerator must have the form ${e}$."))]
        ex = [f"Eq(len([a for a in range(1,60)]), 59)"]
    else:
        w = (f"Хурц өнцгийн тангенс ямар ч эерэг тоо байж болно, $1$-ээс их ч байна. Иймд зөвхөн ${e} > 0$ буюу $a < 6$ хэрэгтэй. Ийм натурал тоонууд нь {gl}. Тэдгээрийн тоо ${k}$.", f"The tangent of an acute angle can be any positive number, also greater than $1$. So we need only ${e} > 0$, that is, $a < 6$. The natural numbers here are {gl}. That makes ${k}$ values.")
        wr = [("$2$", "tangent-bounded", ("Тангенсыг $1$-ээс бага байх ёстой гэж үзжээ. Энэ нь синус, косинуст л хамаарна.", "This makes the tangent less than $1$. Only sine and cosine have that bound.")), ("$6$", "bound", ("$a = 6$ үед тангенс $0$ болж, хурц өнцөг гарахгүй.", "For $a = 6$ the tangent is $0$, which gives no acute angle.")), ("$3$", "tangent-bounded", ("Зөвхөн $4$, $5$, $6$ тоог тоолжээ. $a = 6$ үед тангенс $0$ болно, харин $a < 4$ үед тангенс $1$-ээс их ч өнцөг бий.", "This counts only $4$, $5$, $6$. For $a = 6$ the tangent is $0$. For $a < 4$ the tangent is greater than $1$, but the angle still exists."))]
    ck = [f"0 < {p}*{a}+({q})" for a in (good[0], good[-1])] + ([f"{p}*{a}+({q}) < {m_}" for a in (good[0], good[-1])] + [f"{p}*{good[-1] + 1}+({q}) >= {m_}", f"{p}*{good[0] - 1}+({q}) <= 0"] if f != "tan" else [f"{p}*{good[-1] + 1}+({q}) <= 0"]) + [f"Eq({good[-1]}-{good[0]}+1, {k})"]
    return PT(f"$\\theta$ хурц өнцөг бөгөөд ${nm}\\theta = \\frac{{{e}}}{{{m_}}}$, энд $a$ натурал тоо. $a$-ийн хэдэн утгад ийм өнцөг оршин байх вэ?",
              f"$\\theta$ is an acute angle and ${nm}\\theta = \\frac{{{e}}}{{{m_}}}$, where $a$ is a natural number. For how many values of $a$ does such an angle exist?",
              f"${k}$", wr, w, ("Хурц өнцгийн энэ харьцаа ямар утга авч болох вэ? Тэнцэтгэл биш зохиогоорой.", "What values can this ratio take for an acute angle? Write an inequality."), ck)


RF = [(8, Q(3, 4), ["\\frac{8}{2} = 4", "h = 8 \\cdot \\frac{3}{4} = 6", "r^2 = 4^2 + 6^2 = 52", "r = 2\\sqrt{13}"], 2,
       ("Өндрийг бүтэн өргөнөөр бодсон. Хагас өргөнийг авна: $h = 4 \\cdot \\frac{3}{4} = 3$, $r = 5$.", "The height was found with the whole width. Take half of it: $h = 4 \\cdot \\frac{3}{4} = 3$ and $r = 5$."), "Eq(4*Rational(3,4), 3)"),
      (24, Q(5, 12), ["\\frac{24}{2} = 12", "\\cos\\alpha = \\frac{12}{13}", "r = 12 \\cdot \\frac{12}{13}", "r = \\frac{144}{13}"], 3,
       ("$\\cos\\alpha = \\frac{12}{r}$ тул косинуст хуваах ёстой: $r = 12 : \\frac{12}{13} = 13$. Үржүүлсэн хариу катетаасаа ч богино гарч байна.", "$\\cos\\alpha = \\frac{12}{r}$, so you must divide by the cosine: $r = 12 : \\frac{12}{13} = 13$. The product is even shorter than the leg."), "Eq(12/cos(atan(Rational(5,12))), 13)"),
      (16, Q(3, 4), ["\\frac{16}{2} = 8", "h = 8 \\cdot \\frac{3}{4} = 6", "r^2 = 8^2 + 6^2", "r = 8 + 6 = 14"], 4,
       ("Квадратуудын нийлбэрийн язгуур нь талуудын нийлбэр биш: $r = \\sqrt{64 + 36} = 10$.", "The root of a sum of squares is not the sum of the sides: $r = \\sqrt{64 + 36} = 10$."), "Eq(sqrt(8**2+6**2), 10)")]


@H_.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    w, t, ls, k, why, ck = RF[i]
    H = float(t) * w / 2
    pts = {"A": (0, 0), "B": (w, 0), "C": (w / 2, H), "M": (w / 2, 0)}
    fig = two(lambda q: geo_fig(pts, [seg("A", "B", (f"{w} м", f"{w} m")[q]), seg("B", "C", "r"), seg("C", "A"), ang("A", "B", "C", "α")], show="ABC", height=150))
    T = rows(("Бодолт", "Working"), [f"${s}$" for s in ls])
    order = {j + 1: (("Энэ мөр зөв.", "This line is correct.") if j + 1 < k else ("Энэ мөр өмнөх алдаанаас үүдэн буруу гарсан. Алдаа түүнээс өмнө байна.", "This line is wrong only because of an earlier one. The first mistake comes before it.")) for j in range(4)}
    return PT(f"Хоёр талдаа ижил налуутай дээврийн өргөн $AB = {w}$ м, $~\\alpha = {L(t)}$. Дээврийн $h$ өндөр ба налуу талын $r = AC = BC$ уртыг олох бодолтыг сурагч ингэж бичжээ. Анхны буруу мөрийн дугаарыг бичээрэй.{T[0]}",
              f"A roof with two equal sloping sides is $AB = {w}$ m wide and $~\\alpha = {L(t)}$. A student wrote this solution for the height $h$ of the roof and the length $r = AC = BC$ of its sloping side. Write the number of the first wrong line.{T[1]}",
              f"${k}$", [(f"${j}$", "not-asked", v) for j, v in order.items() if j != k], (f"${k}$ дугаар мөр буруу. " + why[0], f"Line ${k}$ is wrong. " + why[1]),
              ("Дээврийн оройгоос өндөр буулгаж, мөр бүрийг тэгш өнцөгт гурвалжинтай тулгаарай.", "Drop the height from the top of the roof and check every line against the right triangle."), [ck], fig=fig)


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодлого бүр богино шийдтэй. Тохирох гурвалжинг олж, нөхцөлийг нэг тэгшитгэл болгоорой.", "Each problem has a short solution. Find the right triangle and turn the condition into one equation."),
         ("Тригонометрийн харьцааг тойрог, дараалал, квадрат тэгшитгэлтэй хослуулах.", "Combine the ratios with circles, sequences and quadratic equations."),
         ("Нэг өнцгийн тангенсыг $t$ гэвэл гүйцээлт өнцгийнх нь $\\frac{1}{t}$.", "If the tangent of an angle is $t$, the tangent of its complement is $\\frac{1}{t}$."))


@X.kind("multi-step", 4, [(12, Integer(18), 30), (8, 8 * sqrt(2), 45), (10, 25 * sqrt(3) / 2, 60)])
def _(c, S, ph):
    a = Q(ph, 2)
    h, m_ = sp.radsimp(2 * S / c), Q(c, 2)
    assert sp.simplify(m_ * SD("sin", ph) - h) == 0
    wr = [(dg(ph), "halfway", ("Энэ нь медиан ба гипотенузын хоорондох өнцөг. Гурвалжны өнцөг үүний хагас.", "That is the angle between the median and the hypotenuse. The angle of the triangle is half of it.")), (dg(90 - a), "other-angle", ("Энэ нь их хурц өнцөг.", "That is the larger acute angle.")), (dg(90 - ph) if ph != 45 else dg(30), "arith", ("Гипотенузын дундаж цэгийг $C$-тэй холбоод өнцгүүдийг дахин олоорой.", "Join $C$ to the midpoint of the hypotenuse and find the angles again.")), (dg(45), "arith", (f"$45^\\circ$ үед өндөр нь гипотенузын хагастай тэнцэж, талбай ${L(Q(c * c, 4))}$ болно.", f"At $45^\\circ$ the altitude is half of the hypotenuse and the area is ${L(Q(c * c, 4))}$."))]
    if ph == 60:
        wr[1:3] = [(dg(15), "arith", ("Энэ нь бага хурц өнцгийн хагас. Медиан ба гипотенузын хоорондох өнцгийг нэг л удаа хагаслана.", "That is half of the smaller acute angle. Halve the angle between the median and the hypotenuse only once."))]
    return PT(f"Тэгш өнцөгт гурвалжны гипотенуз $AB = {c}$, талбай ${L(S)}$. Түүний бага хурц өнцөг хэдэн градус вэ?",
              f"A right triangle has hypotenuse $AB = {c}$ and area ${L(S)}$. How many degrees is its smaller acute angle?",
              dg(a), wr,
              (f"Өндөр нь $CH = {L(2 * S)} : {c} = {L(h)}$. $M$ нь $AB$-гийн дундаж цэг бол $CM = MA = MB = {L(m_)}$. $CMH$ гурвалжинд $\\sin\\angle CMH = {L(sp.radsimp(h / m_))}$ тул $\\angle CMH = {ph}^\\circ$. Энэ нь адил хажуут гурвалжны гадна өнцөг, бага хурц өнцгөөс $2$ дахин их. Хариу ${dec(a)}^\\circ$.", f"The altitude is $CH = {L(2 * S)} : {c} = {L(h)}$. If $M$ is the midpoint of $AB$, then $CM = MA = MB = {L(m_)}$. In triangle $CMH$, $\\sin\\angle CMH = {L(sp.radsimp(h / m_))}$, so $\\angle CMH = {ph}^\\circ$. This is an exterior angle of an isosceles triangle, $2$ times the smaller acute angle. The answer is ${dec(a)}^\\circ$."),
              ("Гипотенузад буусан өндөр ба медианыг татаарай. Медиан нь гипотенузын хагастай тэнцүү.", "Draw the altitude and the median to the hypotenuse. The median is half of the hypotenuse."),
              [z(f"{c}**2*sin(pi*{S_(a)}/180)*cos(pi*{S_(a)}/180)/2", sp.sstr(S))])


@X.kind("reverse", 4, [(3, 87, Q(15, 2)), (5, 85, Q(17, 2)), (2, 88, Q(22))])
def _(a, b, s):
    n_ = int(2 * s)
    st = Q(b - a, n_ - 1)
    assert abs(sum(math.sin(math.radians(a + float(st) * i)) ** 2 for i in range(n_)) - float(s)) < 1e-9
    return PT(f"Хэд хэдэн хурц өнцөг арифметик прогресс үүсгэнэ. Эхнийх нь ${a}^\\circ$, сүүлийнх нь ${b}^\\circ$. Эдгээр өнцгийн синусын квадратуудын нийлбэр ${dec(s)}$. Нийт хэдэн өнцөг байгаа вэ?",
              f"Several acute angles form an arithmetic sequence. The first is ${a}^\\circ$ and the last is ${b}^\\circ$. The sum of the squares of the sines of these angles is ${dec(s)}$. How many angles are there?",
              f"${n_}$", [(f"${L(s)}$" if s.q == 1 else f"${n_ // 2}$", "halfway", ("Энэ нь хосын тоо. Хос бүрд хоёр өнцөг байна.", "That is the number of pairs. Each pair has two angles.")), (f"${n_ + 1}$", "arith", ("Хоёр захын өнцгийн нийлбэр $90^\\circ$ тул хос бүрийн квадратуудын нийлбэр яг $1$. Дахин тоолоорой.", "The two end angles add up to $90^\\circ$, so each pair gives exactly $1$. Count again.")), (f"${n_ - 1}$", "arith", ("Энэ нь алхмын тоо. Өнцөг нь алхмаасаа нэгээр олон.", "That is the number of steps. There is one more angle than steps."))],
              (f"${a}^\\circ + {b}^\\circ = 90^\\circ$ тул захаасаа ижил зайд байгаа хоёр өнцгийн нийлбэр үргэлж $90^\\circ$, $\\sin^2 x + \\sin^2(90^\\circ - x) = \\sin^2 x + \\cos^2 x = 1$. Нийлбэрийг хоёр удаа бичиж, урвуу дарааллаар нь хослуулбал өнцөг бүрд $1$ ногдоно. Өнцгийн тоо $2 \\cdot {dec(s)} = {n_}$.", f"${a}^\\circ + {b}^\\circ = 90^\\circ$, so two angles equally far from the ends always add up to $90^\\circ$ and $\\sin^2 x + \\sin^2(90^\\circ - x) = \\sin^2 x + \\cos^2 x = 1$. Write the sum twice, the second time in reverse order, and pair the terms: each angle gives $1$. The number of angles is $2 \\cdot {dec(s)} = {n_}$."),
              ("Эхний ба сүүлийн өнцгийн синусын квадратуудыг нэмээд үзээрэй.", "Add the squares of the sines of the first and the last angle."),
              [f"Abs(N(Sum(sin(pi*({a}+{S_(st)}*k)/180)**2, (k, 0, {n_ - 1})).doit()) - {S_(s)}) < 10**(-9)".replace("(k, 0", "(Symbol('k'), 0").replace("*k)/180", "*Symbol('k'))/180")])


@X.kind("figure", 5, [(6, 21, Q(1, 2)), (12, 37, Q(3, 4)), (3, 13, Q(1, 3))])
def _(s, c, t):
    assert s / t + s + s * t == c
    x = c / (1 + t * t)
    x0, x1 = s / t, s / t + s
    pts = {"A": (0, 0), "B": (c, 0), "C": (x, x * t), "p": (x0, 0), "q": (x1, 0), "r": (x1, s), "w": (x0, s)}
    ok(an(pts["C"], pts["A"], pts["B"]), 90)
    fig = geo_fig(pts, [polygon("p", "q", "r", "w", fill=True), seg("A", "B"), seg("B", "C"), seg("C", "A"), seg("p", "w"), seg("w", "r", s), seg("r", "q"), ang("C", "A", "B", right=True)], show="ABC", height=180)
    d_ = Q(c - s, s)
    n_ = lambda v: f"${L(v)}$"
    p, q = t.p, t.q
    fac = f"({p}t - {q})({q}t - {p}) = 0".replace("(1t", "(t")
    lhs = f"{p * q}t^2 - {p * p + q * q}t + {p * q} = 0"
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, гипотенуз $AB = {c}$, $AC > BC$. ${s}$ талтай квадратын нэг тал $AB$ дээр, бусад хоёр орой нь катетууд дээр байна. $~A$ утгыг бутархайгаар бичээрэй.",
              f"In triangle $ABC$, $\\angle C = 90^\\circ$, the hypotenuse is $AB = {c}$ and $AC > BC$. A square with side ${s}$ has one side on $AB$ and its other two vertices on the legs. Write $~A$ as a fraction.",
              n_(t), [(n_(1 / t), "root-choice", ("Энэ шийд $~B$-д тохирно. $AC > BC$ тул $~A < 1$.", "This root belongs to $~B$. Since $AC > BC$, $~A < 1$.")), (n_(Q(s, c)), "arith", ("Квадратын талыг гипотенузад хуваажээ. $A$ өнцөгтэй жижиг гурвалжныг хараарай.", "This divides the side of the square by the hypotenuse. Look at the small triangle with angle $A$.")), (n_(Q(2 * s, c - s)), "halves-taken", ("Квадратын хоёр талд үлдсэн хэсгийг тэнцүү гэж үзжээ.", "This takes the two pieces beside the square as equal."))],
              (f"$~A = t$ гэе. Квадратын хоёр талын гурвалжнаас $AB$ дээр үлдэх хэсгүүд $\\frac{{{s}}}{{t}}$ ба ${s}t$, учир нь $~B = \\frac{{1}}{{t}}$. $\\frac{{{s}}}{{t}} + {s} + {s}t = {c}$ тул $t + \\frac{{1}}{{t}} = {L(d_)}$ буюу ${lhs}$. ${fac}$. $AC > BC$ тул $t < 1$, $t = {L(t)}$.", f"Let $~A = t$. The triangles beside the square leave the pieces $\\frac{{{s}}}{{t}}$ and ${s}t$ of $AB$, because $~B = \\frac{{1}}{{t}}$. $\\frac{{{s}}}{{t}} + {s} + {s}t = {c}$ gives $t + \\frac{{1}}{{t}} = {L(d_)}$, that is, ${lhs}$. ${fac}$. Since $AC > BC$, $t < 1$ and $t = {L(t)}$."),
              ("$AB$ гурван хэсэгт хуваагдана. Захын хоёрыг квадратын тал ба $~A$-аар илэрхийлээрэй.", "$AB$ is cut into three pieces. Write the two outer ones with the side of the square and $~A$."),
              [f"Eq({s}/{S_(t)} + {s} + {s}*{S_(t)}, {c})", f"{S_(t)} < 1"], fig=fig)


@X.kind("figure", 5, [(25, 49, 3, 4), (169, 289, 5, 12), (5, 9, 1, 2)])
def _(i_, o_, p, q):
    assert Q(p * p + q * q, (p + q) ** 2) == Q(i_, o_)
    w = p + q
    pts = {"a": (0, 0), "b": (w, 0), "c": (w, w), "d": (0, w), "e": (q, 0), "f": (w, q), "g": (w - q, w), "h": (0, w - q)}
    ok(dist(pts["e"], pts["f"]), math.hypot(p, q)), ok(an(pts["e"], pts["h"], pts["f"]), 90)
    fig = geo_fig(pts, [polygon("e", "f", "g", "h", fill=True), seg("a", "b"), seg("b", "c"), seg("c", "d"), seg("d", "a"), seg("e", "f"), seg("f", "g"), seg("g", "h"), seg("h", "e"), ang("e", "a", "h", "θ")], height=190)
    n_ = lambda v: f"${L(v)}$"
    r = Q(p, q)
    s2 = Q(o_, i_) - 1
    fac = f"({p}t - {q})({q}t - {p}) = 0".replace("(1t", "(t")
    lhs = f"{p * q}t^2 - {p * p + q * q}t + {p * q} = 0"
    return PT(f"Том квадратын тал бүр дээр нэг оройтой жижиг квадратыг багтаан зурав (будсан). Жижиг, том квадратын талбайн харьцаа ${i_} : {o_}$. $\\theta$ нь буланд үүссэн гурвалжны бага хурц өнцөг. $~\\theta$ утгыг бутархайгаар бичээрэй.",
              f"A smaller square (shaded) is drawn inside a large square, with one vertex on each side of it. The areas of the small and the large square are in the ratio ${i_} : {o_}$. $\\theta$ is the smaller acute angle of a corner triangle. Write $~\\theta$ as a fraction.",
              n_(r), [(n_(1 / r), "root-choice", ("Энэ нь их хурц өнцгийн тангенс.", "That is the tangent of the larger acute angle.")), (n_(Q(p, 1) / sp.sqrt(p * p + q * q)), "other-ratio", ("Энэ нь $\\sin\\theta$.", "That is $\\sin\\theta$.")), (n_(Q(i_, o_)), "area-as-tangent", ("Энэ нь талбайн харьцаа. Катетуудын харьцааг олох ёстой.", "That is the ratio of the areas. Find the ratio of the legs.")), (n_(sp.sqrt(Q(i_, o_))), "halfway", ("Энэ нь квадратуудын талын харьцаа.", "That is the ratio of the sides of the squares."))],
              (f"Буланд үүссэн гурвалжны катетууд $x < y$ гэе. Том квадратын тал $x + y$, жижгийнх нь гипотенуз: ${o_}(x^2 + y^2) = {i_}(x + y)^2$. $t = \\frac{{x}}{{y}}$ гэж тэмдэглэн хялбарчилбал ${lhs}$, ${fac}$. $t < 1$ тул $~\\theta = {L(r)}$.", f"Let the legs of a corner triangle be $x < y$. The side of the large square is $x + y$ and the side of the small one is the hypotenuse: ${o_}(x^2 + y^2) = {i_}(x + y)^2$. With $t = \\frac{{x}}{{y}}$ this simplifies to ${lhs}$, ${fac}$. Since $t < 1$, $~\\theta = {L(r)}$."),
              ("Дөрвөн булангийн гурвалжин тэнцүү. Хоёр квадратын талыг катетуудаар нь илэрхийлээрэй.", "The four corner triangles are congruent. Write the sides of both squares with their legs."),
              [f"Eq(Rational({p}**2+{q}**2, ({p}+{q})**2), Rational({i_},{o_}))", f"{p} < {q}"], fig=fig)


PARTS = [A, B, C, D_, E_, F__, G, H_, X]
