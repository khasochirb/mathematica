# -*- coding: utf-8 -*-
"""Trigonometry · Right-triangle trigonometry.

Skill: name the sides of a right triangle from the angle in use, write the one
ratio that joins the known and the wanted quantity, and find sides, angles,
heights and distances, also through two or three triangles in a row.
What goes wrong: opposite and adjacent swapped, multiplying where the unknown
is in the denominator, sin B taken as 1 - sin A, a ratio doubled when the angle
is doubled, sin^{-1} read as 1/sin, a depression measured from the wall, one
triangle left out of a chain.
Can do it: split a figure or a story into right triangles, carry a length from
one to the next, and recover every ratio from a single one.
No special triangles (next unit): every ratio is exact from a Pythagorean
triple or given as a decimal in the statement.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, P, Part, Q, ang, circle, dec, note, plane, seg, table
from bank_kit import geo_fig as kit_fig

UNIT, PREFIX = "right-triangle-trigonometry", "tri-rt"
TITLE = ("Тэгш өнцөгт гурвалжны тригонометр", "Right-Triangle Trigonometry")
BLURB = ("Синус, косинус, тангенсыг талуудаас бичиж, дутуу тал ба өнцгийг олно. Дээшээ ба доошоо харах өнцөг, налуу зам, сүүдэр, хоёр гурван гурвалжинтай бодлого.",
         "Write sine, cosine and tangent from the sides, and find missing sides and angles. Angles of elevation and depression, ramps, shadows, and problems with two or three triangles.")
MASTERY = {
    "skill": ("Мэдэгдэж байгаа ба олох хэмжээг холбох харьцааг бичиж, тэгш өнцөгт гурвалжны тал, өнцгийг олно.",
              "Write the ratio that joins the known and the wanted quantity, and find the sides and angles of a right triangle."),
    "mistakes": [
        ("Эсрэг орших катет ба налсан катетыг солих.", "Swapping the opposite and the adjacent leg."),
        ("Үл мэдэгдэгч хуваарьт байхад хуваахын оронд үржүүлэх.", "Multiplying when the unknown is in the denominator and a division is needed."),
        ("Нэг харьцаанаас нөгөөг олохдоо $\\cos A = 1 - \\sin A$ гэж бодох.", "Taking $\\cos A = 1 - \\sin A$ to pass from one ratio to another."),
        ("$\\sin^{-1} x$ тэмдэглэгээг $\\frac{1}{\\sin x}$ гэж ойлгох.", "Reading $\\sin^{-1} x$ as $\\frac{1}{\\sin x}$."),
        ("Доошоо харах өнцгийг хэвтээ шугамаас биш, босоо ханаас хэмжих.", "Measuring an angle of depression from the vertical wall, not from the horizontal."),
    ],
    "canDo": ("Зураг, өгүүлбэрийг тэгш өнцөгт гурвалжнуудад хувааж, нэгээс нөгөөд урт дамжуулан, нэг харьцаанаас бусад бүх харьцааг гаргаж бодно.",
              "Split a figure or a story into right triangles, carry a length from one to the next, and get every ratio from a single one."),
}
WHY.update({
    "swap-legs": ("Эсрэг орших катет ба налсан катетыг сольжээ. Өнцгөө тэмдэглээд талуудыг дахин нэрлээрэй.", "The opposite and the adjacent leg are swapped. Mark the angle and name the sides again."),
    "other-ratio": ("Өөр харьцаа хэрэглэжээ. Мэдэгдэж байгаа ба олох талыг өнцгөөс нь нэрлээрэй.", "Another ratio was used. Name the known and the wanted side from the angle."),
    "multiplied": ("Үл мэдэгдэгч хуваарьт байгаа тул үржүүлэх биш, хуваана.", "The unknown is in the denominator, so divide in place of multiplying."),
    "divided": ("Үл мэдэгдэгч хүртвэрт байгаа тул хуваах биш, үржүүлнэ.", "The unknown is in the numerator, so multiply in place of dividing."),
    "not-asked": ("Энэ нь завсрын утга. Бодлого өөр зүйл асуусан.", "That is a step on the way, not what the problem asks for."),
    "one-part": ("Энэ нь зөвхөн нэг хэсэг. Нөгөө хэсгийг нь бас тооцно.", "That is only one part. The other part counts as well."),
    "upside-down": ("Харьцааг урвуугаар бичжээ.", "The ratio is upside down."),
    "one-minus": ("Синус ба косинусын нийлбэр $1$ биш. Гурав дахь талыг Пифагорын теоремоор олоорой.", "Sine and cosine do not add up to $1$. Find the third side with the Pythagorean theorem."),
    "reciprocal": ("$-1$ нь энд урвуу функцийн тэмдэг, зэрэг биш.", "Here $-1$ marks the inverse function. It is not a power."),
    "other-angle": ("Энэ нь нөгөө хурц өнцөг. Хурц өнцгүүдийн нийлбэр $90^\\circ$.", "That is the other acute angle. The two acute angles add up to $90^\\circ$."),
    "line-true": ("Энэ мөр үнэн.", "This line is true."),
    "line-after": ("Энэ мөрийн алдаа түүнээс өмнөх мөрөөс үүссэн.", "The mistake here comes from a line above it."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
})
r2, r3 = sp.sqrt(2), sp.sqrt(3)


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
    """~ stands for the tangent (tg in Mongolian, tan in English), @ for its inverse."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\da-zA-Z}])~", r"\1\\,~", t)
    return tuple(t.replace("@", "\\text{arc%s}\\," % f).replace("~", "\\text{%s}\\," % f) for f in ("tg", "tan"))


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


T = lambda f: "~" if f == "tan" else f"\\{f} "  # the name of a ratio in front of a letter




# ---------------------------------------------------------------- A
A = Part("A", 1, ("Гурван харьцаа", "The three ratios"),
         ("Өнцгөө эхэлж тэмдэглээд, эсрэг орших катет, налсан катет, гипотенузыг түүнээс нь нэрлээрэй.", "Mark the angle first, then name the opposite leg, the adjacent leg and the hypotenuse from it."),
         ("Синус, косинус, тангенсыг талуудаас бичиж, талуудыг харьцаанаас нь сэргээх.", "Write sine, cosine and tangent from the sides, and rebuild the sides from a ratio."),
         ("Синус: эсрэг катет ба гипотенузын харьцаа. Косинус: налсан катет ба гипотенузын харьцаа. Тангенс: эсрэг катет ба налсан катетын харьцаа.", "Sine: opposite over hypotenuse. Cosine: adjacent over hypotenuse. Tangent: opposite over adjacent."))

RN = {"sin": ("синус", "sine"), "cos": ("косинус", "cosine"), "tan": ("тангенс", "tangent")}
RG = {"sin": "синусыг", "cos": "косинусыг", "tan": "тангенсыг"}


@A.kind("figure", 1, [("KLM", "KM", "KL", "sin", 34, 20), ("PQR", "QR", "PR", "tan", 28, 200), ("DEF", "EF", "DE", "cos", 40, -60)])
def _(nm, top, bot, f, al, w):
    X, Y, Z = nm
    fig = rtri(al, 10, (None,) * 3, w, nm)
    r = next(c for c in (X, Y) if (f == "cos") == (c in top))
    o = Y if r == X else X
    A_ = lambda c: f"$\\angle {c}$"
    wr = {"sin": (f"${top}$ катет $\\angle {o}$ өнцөгт налсан. Синуст эсрэг орших катет хэрэгтэй.", f"The leg ${top}$ is adjacent to $\\angle {o}$. Sine needs the opposite leg."),
          "cos": (f"${top}$ катет $\\angle {o}$ өнцгийн эсрэг оршино. Косинуст налсан катет хэрэгтэй.", f"The leg ${top}$ is opposite $\\angle {o}$. Cosine needs the adjacent leg."),
          "tan": (f"${top}$ катет $\\angle {o}$ өнцөгт налсан. Тангенсын хүртвэрт эсрэг орших катет бичнэ.", f"The leg ${top}$ is adjacent to $\\angle {o}$. The opposite leg goes on top in the tangent.")}[f]
    why = {"sin": (f"${top}$ катет $\\angle {r}$ өнцгийн эсрэг оршино, ${bot}$ нь гипотенуз. Иймд $\\sin {r} = \\frac{{{top}}}{{{bot}}}$.", f"The leg ${top}$ is opposite $\\angle {r}$ and ${bot}$ is the hypotenuse, so $\\sin {r} = \\frac{{{top}}}{{{bot}}}$."),
           "cos": (f"${top}$ катет $\\angle {r}$ өнцөгт налсан, ${bot}$ нь гипотенуз. Иймд $\\cos {r} = \\frac{{{top}}}{{{bot}}}$.", f"The leg ${top}$ is adjacent to $\\angle {r}$ and ${bot}$ is the hypotenuse, so $\\cos {r} = \\frac{{{top}}}{{{bot}}}$."),
           "tan": (f"${top}$ катет $\\angle {r}$ өнцгийн эсрэг, ${bot}$ катет түүнд налсан. Иймд $~{r} = \\frac{{{top}}}{{{bot}}}$.", f"The leg ${top}$ is opposite $\\angle {r}$ and the leg ${bot}$ is adjacent to it, so $~{r} = \\frac{{{top}}}{{{bot}}}$.")}[f]
    val = {X: al, Y: 90 - al}
    ln = {X + Y: 10, X + Z: 10 * math.cos(math.radians(al)), Y + Z: 10 * math.sin(math.radians(al))}
    assert abs(getattr(math, f)(math.radians(val[r])) - ln[top] / ln[bot]) < 1e-9
    G = {Y + Z: f"sin(pi*{al}/180)", X + Z: f"cos(pi*{al}/180)", X + Y: "1"}
    return PT(f"Зурагт $\\angle {Z} = 90^\\circ$. $\\frac{{{top}}}{{{bot}}}$ харьцаа нь аль хурц өнцгийн {RN[f][0]} болох вэ? Өнцгийг $\\angle$ тэмдэгтэй бичээрэй.", f"In the figure $\\angle {Z} = 90^\\circ$. The ratio $\\frac{{{top}}}{{{bot}}}$ is the {RN[f][1]} of one acute angle. Name that angle with the sign $\\angle$.",
              A_(r), [(A_(o), "swap-legs", wr), (A_(Z), "other-ratio", (f"$\\angle {Z}$ нь тэгш өнцөг. Энд хурц өнцгийг асуусан.", f"$\\angle {Z}$ is the right angle. The question is about an acute angle.")), (f"{A_(X)}, {A_(Y)}", "swap-legs", ("Энэ катет хоёр хурц өнцгийн зөвхөн нэгэнд нь налсан.", "This leg is adjacent to only one of the two acute angles.") if f == "cos" else ("Энэ катет хоёр хурц өнцгийн зөвхөн нэгийнх нь эсрэг оршино.", "This leg is opposite only one of the two acute angles."))],
              why, ("Хүртвэрт байгаа катет аль өнцгийн эсрэг, аль өнцөгт налсан бэ?", "For each acute angle, is the leg on top opposite or adjacent?"), [z(deg(f, val[r]), f"({G[top]})/({G[bot]})")], fig=fig)


@A.kind("figure", 1, [(15, 8, "sin", "ACD"), (12, 5, "tan", "CAD"), (24, 7, "cos", "ACB")])
def _(a, b, f, g):
    c = int(math.hypot(a, b))
    assert c * c == a * a + b * b
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b)}
    op, ad = {"ACD": (b, a), "CAD": (a, b), "ACB": (a, b)}[g]
    on, dn_ = {"ACD": ("AD", "CD"), "CAD": ("CD", "AD"), "ACB": ("AB", "BC")}[g]
    tri = {"ACD": "ACD", "CAD": "ACD", "ACB": "ABC"}[g]
    fig = geo_fig(pts, [seg("A", "B", a), seg("B", "C", b), seg("C", "D"), seg("D", "A"), seg("A", "C")], show="ABCD", height=150)
    v = {"sin": Q(op, c), "cos": Q(ad, c), "tan": Q(op, ad)}
    r = v[f]
    al = [v["sin"], v["cos"], v["tan"], 1 / v["tan"]]
    wr = [(n(x), "swap-legs" if f == "tan" and x == 1 / r else "other-ratio") for x in ([1 / r] if f == "tan" else []) + al if x != r]
    if f != "tan":
        wr = [(n(v["cos" if f == "sin" else "sin"]), "swap-legs"), (n(v["tan"]), "other-ratio", ("Энэ нь тангенс: катетуудын харьцаа. Гипотенуз ороогүй байна.", "That is the tangent, a ratio of the two legs. The hypotenuse is missing.")), (n(Q(op if f == "sin" else ad, a + b)), "arith", ("Диагоналийг талуудын нийлбэр гэж авчээ. Пифагорын теоремоор олно.", "The diagonal was taken as the sum of the sides. Use the Pythagorean theorem."))]
    ex = {"sin": f"\\sin \\angle {g} = \\frac{{{on}}}{{AC}}", "cos": f"\\cos \\angle {g} = \\frac{{{dn_}}}{{AC}}", "tan": f"~\\angle {g} = \\frac{{{on}}}{{{dn_}}}"}[f]
    pre = "" if f == "tan" else f"$AC = \\sqrt{{{a}^2 + {b}^2}} = {c}$. "
    rt = tri.replace("A", "", 1).replace("C", "", 1)
    return PT(f"$ABCD$ тэгш өнцөгт. Өгсөн уртуудаар ${T(f)}\\angle {g}$-г бутархайгаар бичээрэй.".replace("$-г", "$ утгыг"), f"$ABCD$ is a rectangle. Use the lengths in the figure to write ${T(f)}\\angle {g}$ as a fraction.",
              n(r), wr, (f"{pre}$AC{rt}$ гурвалжинд $\\angle {rt} = 90^\\circ$. ${ex} = {fr(r)}$.", f"{pre}In triangle $AC{rt}$, $\\angle {rt} = 90^\\circ$. ${ex} = {fr(r)}$."),
              ("Тэр өнцөг орсон тэгш өнцөгт гурвалжныг зургаас ялгаж аваарай. Тэгш өнцөгтийн эсрэг талууд тэнцүү.", "Pick out the right triangle that has this angle. Opposite sides of a rectangle are equal."),
              [z({"sin": f"{op}/sqrt({a}**2+{b}**2)", "cos": f"{ad}/sqrt({a}**2+{b}**2)", "tan": f"{op}/{ad}"}[f], S_(r))], fig=fig)


@A.kind("compare", 2, [((3, 4, 5), [(6, 8, 0), (0, 12, 15), (12, 0, 16), (9, 0, 15)], 3), ((5, 12, 13), [(15, 0, 36), (10, 24, 0), (0, 36, 39), (20, 0, 52)], 1), ((8, 15, 17), [(16, 30, 0), (40, 0, 85), (0, 45, 51), (24, 0, 45)], 4)])
def _(t, rows, bad):
    for i, (o, a, h) in enumerate(rows):
        o = o or math.sqrt(h * h - a * a)
        h = h or math.hypot(o, a)
        assert (abs(o / h - t[0] / t[2]) < 1e-9) == (i + 1 != bad)
    c = lambda x: f"${x}$" if x else ""
    body = [[f"{i+1}", *map(c, r)] for i, r in enumerate(rows)]
    o, _, h = rows[bad - 1]
    s = fr(t[0], t[2])
    fb = (f"Энэ гурвалжинд ч $\\sin\\theta = {s}$. Өөр хоёр мөрөнд бас ийм.", f"In this triangle too $\\sin\\theta = {s}$, as in two other rows.")
    return PT("Дөрвөн тэгш өнцөгт гурвалжны хоёр хоёр талыг $\\theta$ өнцгөөс нь нэрлэж хүснэгтэд бичжээ. Гурвынх нь $\\theta$ өнцөг тэнцүү. Өөр өнцөгтэй гурвалжны дугаарыг бичээрэй." + table(["Дугаар", "Эсрэг катет", "Налсан катет", "Гипотенуз"], body),
              "The table gives two sides of each of four right triangles, named from the angle $\\theta$. In three of them $\\theta$ is the same. Write the number of the triangle with a different angle." + table(["Number", "Opposite leg", "Adjacent leg", "Hypotenuse"], body),
              f"${bad}$", [(f"${i}$", "not-asked", fb) for i in range(1, 5) if i != bad],
              (f"${bad}$ дугаартай гурвалжинд $\\sin\\theta = \\frac{{{o}}}{{{h}}} = {fr(o, h)}$. Бусдад нь дутуу талыг Пифагорын теоремоор олоход $\\sin\\theta = {s}$.", f"In triangle ${bad}$, $\\sin\\theta = \\frac{{{o}}}{{{h}}} = {fr(o, h)}$. In the others, once the missing side is found with the Pythagorean theorem, $\\sin\\theta = {s}$."),
              ("Нэг ижил харьцааг, жишээ нь синусыг, дөрвөн мөрөнд олж жишээрэй.", "Find the same ratio, for example the sine, in all four rows and compare."), [f"Eq(Rational({o},{h}), {S_(Q(t[0], t[2]))}) == False", *[z(f"{(a and f'{h_}**2-{a}**2') if not o_ else o_*o_}", f"({S_(Q(t[0], t[2]))})**2*({h_*h_ if h_ else f'{o_}**2+{a}**2'})") for i, (o_, a, h_) in enumerate(rows) if i + 1 != bad]])


CLM = [([("\\sin", "0.97"), ("\\cos", "1.04"), ("~", "3.7"), ("~", "0.02")], 2), ([("~", "12"), ("\\sin", "0.05"), ("\\cos", "0.99"), ("\\sin", "\\frac{13}{12}")], 4), ([("\\cos", "\\frac{\\sqrt{5}}{2}"), ("\\sin", "\\frac{\\sqrt{5}}{3}"), ("~", "\\sqrt{5}"), ("\\cos", "0.01")], 1)]
CV = [("1.04", "26/25"), ("\\frac{13}{12}", "13/12"), ("\\frac{\\sqrt{5}}{2}", "sqrt(5)/2")]


@A.kind("recall", 2, [0, 1, 2])
def _(i):
    rows, bad = CLM[i]
    f, v = rows[bad - 1]
    body = [[str(k + 1), f"${a}{'' if a == '~' else ' '}\\theta = {b}$"] for k, (a, b) in enumerate(rows)]
    fbs = {"~": ("Тангенс нь хоёр катетын харьцаа тул ямар ч эерэг утга авч болно.", "The tangent is a ratio of two legs, so it can take any positive value."), "\\sin": ("Энэ синус $0$ ба $1$ хоёрын хооронд байгаа тул боломжтой.", "This sine lies between $0$ and $1$, so it is possible."), "\\cos": ("Энэ косинус $0$ ба $1$ хоёрын хооронд байгаа тул боломжтой.", "This cosine lies between $0$ and $1$, so it is possible.")}
    return PT("$\\theta$ нь хурц өнцөг. Хүснэгтийн тэнцэтгэлүүдийн нэг нь ямар ч гурвалжинд биелэхгүй. Түүний дугаарыг бичээрэй." + table(["Дугаар", "Тэнцэтгэл"], body), "The angle $\\theta$ is acute. One equality in the table cannot hold in any triangle. Write its number." + table(["Number", "Equality"], body),
              f"${bad}$", [(f"${k+1}$", "other-ratio", fbs[a]) for k, (a, _) in enumerate(rows) if k + 1 != bad],
              (f"Синус, косинусын хуваарьт гипотенуз байдаг. Катет гипотенузаас богино тул харьцаа $1$-ээс бага. Харин ${v} > 1$.", f"Sine and cosine have the hypotenuse in the denominator. A leg is shorter than the hypotenuse, so the ratio is less than $1$. But ${v} > 1$."),
              ("Гурван харьцааны аль нь $1$-ээс их байж болох вэ?", "Which of the three ratios can be greater than $1$?"), [f"{CV[i][1]} > 1"])


@A.kind("multi-step", 2, [(5, 12), (8, 15), (20, 21)])
def _(p, q):
    r = int(math.hypot(p, q))
    return PT(f"$\\theta$ нь хурц өнцөг, $~\\theta = \\frac{{{p}}}{{{q}}}$. $\\sin\\theta + \\cos\\theta$ нийлбэрийг бутархайгаар олоорой.", f"The angle $\\theta$ is acute and $~\\theta = \\frac{{{p}}}{{{q}}}$. Find the sum $\\sin\\theta + \\cos\\theta$ as a fraction.",
              n(Q(p + q, r)), [(n(1), "one-minus", ("Гипотенузыг катетуудын нийлбэр гэж авбал ийм гарна. Пифагорын теоремоор олно.", "This comes from taking the hypotenuse as the sum of the legs. Use the Pythagorean theorem.")), (n(Q(p * q, r * r)), "arith", ("Энэ нь синус ба косинусын үржвэр. Нийлбэрийг нь асуусан.", "That is the product of the sine and the cosine. The question asks for the sum.")), (n(Q(q - p, r)), "arith", ("Энэ нь косинус ба синусын ялгавар. Нийлбэрийг нь асуусан.", "That is the difference of the cosine and the sine. The question asks for the sum."))],
              (f"Эсрэг катет ${p}$, налсан катет ${q}$, гипотенуз $\\sqrt{{{p}^2 + {q}^2}} = {r}$ гурвалжин авъя. $\\frac{{{p}}}{{{r}}} + \\frac{{{q}}}{{{r}}} = \\frac{{{p+q}}}{{{r}}}$.", f"Take a triangle with opposite leg ${p}$, adjacent leg ${q}$ and hypotenuse $\\sqrt{{{p}^2 + {q}^2}} = {r}$. Then $\\frac{{{p}}}{{{r}}} + \\frac{{{q}}}{{{r}}} = \\frac{{{p+q}}}{{{r}}}$."),
              ("Тангенсаар нь гурвалжин зурж, гипотенузыг олоорой.", "Draw a triangle from the tangent and find its hypotenuse."), [z(f"sin(atan(Rational({p},{q})))+cos(atan(Rational({p},{q})))", S_(Q(p + q, r)))])


@A.kind("find-the-mistake", 3, [(5, 12, 3, ("Тэмүүлэн", "Temuulen")), (8, 15, 13, ("Солонго", "Solongo")), (7, 24, 21, ("Энхээ", "Enkhee"))])
def _(a, b, k, nm):
    c, e = int(math.hypot(a, b)), int(math.hypot(a + k, b + k))
    assert e * e == (a + k) ** 2 + (b + k) ** 2
    bad, r = Q(a + k, c + k), Q(a + k, e)
    return PT(f"Тэгш өнцөгт гурвалжны талууд ${a}$, ${b}$, ${c}$. Катет бүрийг ${k}$ нэгжээр уртасгаж шинэ тэгш өнцөгт гурвалжин зурав. {nm[0]} гипотенуз ч ${k}$ нэгжээр уртасна гэж бодоод, шинэ гурвалжны бага өнцгийн синусыг $\\frac{{{a+k}}}{{{c+k}}}$ гэж бичжээ. Зөв утгыг хураасан бутархайгаар олоорой.",
              f"A right triangle has sides ${a}$, ${b}$, ${c}$. Each leg is made ${k}$ units longer to draw a new right triangle. {nm[1]} thinks that the hypotenuse also grows by ${k}$ units and writes $\\frac{{{a+k}}}{{{c+k}}}$ for the sine of the smallest angle of the new triangle. Find the correct value as a simplified fraction.",
              n(r), [(n(bad), "arith", ("Энэ бол алдаатай хариу өөрөө, хураасан нь. Шинэ гипотенузыг катетуудаас нь олоорой.", "That is the wrong answer itself, simplified. Find the new hypotenuse from the new legs.")), (n(Q(a, c)), "not-asked", ("Энэ нь хуучин гурвалжны синус. Катетуудын харьцаа өөрчлөгдсөн тул өнцөг ч өөрчлөгдсөн.", "That is the sine in the old triangle. The ratio of the legs has changed, so the angle has changed too.")), (n(Q(b + k, e)), "swap-legs", ("Энэ нь том хурц өнцгийн синус. Бага өнцгийн эсрэг бага катет оршино.", "That is the sine of the larger acute angle. The shorter leg is opposite the smaller one."))],
              (f"Шинэ катетууд ${a+k}$ ба ${b+k}$, гипотенуз $\\sqrt{{{a+k}^2 + {b+k}^2}} = {e}$. Синус $\\frac{{{a+k}}}{{{e}}}" + (f" = {fr(r)}" if r.q != e else "") + "$.", f"The new legs are ${a+k}$ and ${b+k}$, and the hypotenuse is $\\sqrt{{{a+k}^2 + {b+k}^2}} = {e}$. The sine is $\\frac{{{a+k}}}{{{e}}}" + (f" = {fr(r)}" if r.q != e else "") + "$."),
              ("Шинэ гурвалжны гипотенузыг Пифагорын теоремоор олоорой.", "Find the hypotenuse of the new triangle with the Pythagorean theorem."), [z(f"{a+k}/sqrt(({a}+{k})**2+({b}+{k})**2)", S_(r)), f"({a}+{k})/({c}+{k}) > {S_(r)}" if bad > r else f"({a}+{k})/({c}+{k}) < {S_(r)}"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Харьцаагаа олж, илэрхийлэл бичих", "Finding the ratio and writing the expression"),
         ("Энэ хэсэгт тоо бодохгүй. Аль талыг аль харьцаагаар илэрхийлэхийг л бичнэ.", "No arithmetic in this part. Write only how one side is expressed through another."),
         ("Олох талыг мэдэгдэж байгаа тал ба өнцгийн харьцаагаар илэрхийлэх.", "Express the wanted side through the known side and a ratio of the angle."),
         ("Үл мэдэгдэгч хүртвэрт байвал үржүүлнэ, хуваарьт байвал хуваана.", "Multiply when the unknown is in the numerator, divide when it is in the denominator."))


@B.kind("recall", 1, [([("a", "o"), ("h", "o"), ("o", "h"), ("o", "a"), ("h", "a")], 0), ([("h", "a"), ("o", "a"), ("a", "h"), ("h", "o"), ("a", "o")], 0), ([("o", "h"), ("h", "a"), ("a", "o"), ("a", "h"), ("o", "a")], 0)])
def _(rows, _u):
    N = {"o": ("эсрэг катет", "opposite leg"), "a": ("налсан катет", "adjacent leg"), "h": ("гипотенуз", "hypotenuse")}
    sel = lambda s: [i + 1 for i, r in enumerate(rows) if set(r) == set(s)]
    lst = lambda q: "$" + ",\\ ".join(map(str, q)) + "$"
    t, s, c = sel("oa"), sel("oh"), sel("ah")
    assert len(t) == 2
    body = [[[str(i + 1), N[u][k], N[v][k]] for i, (u, v) in enumerate(rows)] for k in (0, 1)]
    return PT("Тэгш өнцөгт гурвалжны $\\theta$ хурц өнцөг ба нэг тал нь мэдэгдэж байна. Нөгөө талыг $\\theta$ өнцгийн тангенсээр шууд олох мөрүүдийн дугаарыг бичээрэй.".replace("тангенсээр", "тангенсаар") + table(["Дугаар", "Мэдэгдэж байгаа", "Олох"], body[0]), "An acute angle $\\theta$ and one side of a right triangle are known. Write the numbers of the rows where the other side is found directly with the tangent of $\\theta$." + table(["Number", "Known", "Wanted"], body[1]),
              lst(t), [(lst(s), "other-ratio", ("Эсрэг катет ба гипотенузыг тангенс биш, синус холбоно.", "The opposite leg and the hypotenuse are joined by the sine, not by the tangent.")), (lst(c), "other-ratio", ("Налсан катет ба гипотенузыг тангенс биш, косинус холбоно.", "The adjacent leg and the hypotenuse are joined by the cosine, not by the tangent.")), (lst(t[:1]), "one-part", ("Хоёр катетын аль нь ч мэдэгдэж байж болно. Ийм мөр өөр нэг бий.", "Either of the two legs can be the known one. There is one more such row.")), (lst(sorted(t + c)), "other-ratio", ("Гипотенуз орсон мөрийг тангенсаар шууд бодохгүй.", "A row with the hypotenuse is not solved directly with the tangent."))],
              (f"Тангенс хоёр катетыг холбоно. Гипотенуз ороогүй мөрүүд нь {lst(t)}.", f"The tangent joins the two legs. The rows without a hypotenuse are {lst(t)}."),
              ("Тангенсын харьцаанд ямар хоёр тал ордог вэ?", "What two sides are in the ratio of the tangent?"), None)


@B.kind("figure", 1, [("h", "m", 35, 20, "ABC"), ("a", "k", 40, 160, "PQR"), ("o", "c", 32, -40, "KLM")])
def _(kn, s, al, w, nm):
    X, Y, Z = nm
    lab = {"h": (s, None, None), "o": (None, s, None), "a": (None, None, s)}[kn]
    fig = rtri(al, 10, lab, w, nm, "α")
    S1, S2 = {"h": ((Y + Z, f"{s}\\sin\\alpha"), (X + Z, f"{s}\\cos\\alpha")), "a": ((X + Y, f"\\frac{{{s}}}{{\\cos\\alpha}}"), (Y + Z, f"{s}~\\alpha")), "o": ((X + Y, f"\\frac{{{s}}}{{\\sin\\alpha}}"), (X + Z, f"\\frac{{{s}}}{{~\\alpha}}"))}[kn]
    j = lambda a, b: f"${a} + {b}$"
    wr = {"h": [(j(f"\\frac{{{s}}}{{\\sin\\alpha}}", f"\\frac{{{s}}}{{\\cos\\alpha}}"), "divided"), (j(f"{s}\\sin\\alpha", f"{s}~\\alpha"), "other-ratio", (f"${s}$ нь гипотенуз. Налсан катетыг косинусаар олно.", f"${s}$ is the hypotenuse. The adjacent leg comes from the cosine.")), (f"${s}\\sin\\alpha$", "one-part")],
          "a": [(j(f"{s}\\cos\\alpha", f"{s}~\\alpha"), "multiplied", ("Гипотенуз хуваарьт байгаа тул $\\cos\\alpha$-д хуваана.", "The hypotenuse is in the denominator, so divide by $\\cos\\alpha$.")), (j(f"\\frac{{{s}}}{{\\sin\\alpha}}", f"{s}~\\alpha"), "swap-legs"), (f"${s}~\\alpha$", "one-part")],
          "o": [(j(f"{s}\\sin\\alpha", f"{s}~\\alpha"), "multiplied"), (j(f"\\frac{{{s}}}{{\\sin\\alpha}}", f"{s}~\\alpha"), "multiplied", ("Налсан катет тангенсын хуваарьт байгаа тул хуваана.", "The adjacent leg is in the denominator of the tangent, so divide.")), (f"$\\frac{{{s}}}{{\\sin\\alpha}}$", "one-part")]}[kn]
    known = {"h": X + Y, "o": Y + Z, "a": X + Z}[kn]
    v = {X + Y: 10, Y + Z: 10 * math.sin(math.radians(al)), X + Z: 10 * math.cos(math.radians(al))}
    kv = {"h": "10", "o": f"10*sin(pi*{al}/180)", "a": f"10*cos(pi*{al}/180)"}[kn]
    fx = {"h": f"({kv})*(sin(pi*{al}/180)+cos(pi*{al}/180))", "a": f"({kv})/cos(pi*{al}/180)+({kv})*tan(pi*{al}/180)", "o": f"({kv})/sin(pi*{al}/180)+({kv})/tan(pi*{al}/180)"}[kn]
    rest = {"h": f"10*sin(pi*{al}/180)+10*cos(pi*{al}/180)", "a": f"10+10*sin(pi*{al}/180)", "o": f"10+10*cos(pi*{al}/180)"}[kn]
    return PT(f"Зурагт $\\angle {Z} = 90^\\circ$, ${known} = {s}$. ${S1[0]} + {S2[0]}$ нийлбэрийг ${s}$ ба $\\alpha$-аар илэрхийлээрэй.", f"In the figure $\\angle {Z} = 90^\\circ$ and ${known} = {s}$. Write the sum ${S1[0]} + {S2[0]}$ in terms of ${s}$ and $\\alpha$.",
              j(S1[1], S2[1]), wr, (f"${S1[0]} = {S1[1]}$, ${S2[0]} = {S2[1]}$. Хоёрыг нэмнэ.", f"${S1[0]} = {S1[1]}$ and ${S2[0]} = {S2[1]}$. Add the two."),
              (f"Тал бүрийг ${s}$-тэй холбох харьцааг тус тусад нь бичээрэй.".replace(f"${s}$-тэй", f"${s}$ талтай"), f"For each side write the ratio that joins it with ${s}$."), [z(fx, rest)], fig=fig)


@B.kind("find-the-mistake", 2, [(3, 30, 15), (1, 38, 190), (4, 33, -30)])
def _(bad, al, w):
    al += 0 if al != 30 else 5
    fig = rtri(al, 10, ("c", "a", "b"), w, "ABC", "θ")
    good = {1: "a = c\\sin\\theta", 2: "b = c\\cos\\theta", 3: "a = b~\\theta", 4: "c = \\frac{b}{\\cos\\theta}"}
    wrong = {1: "a = \\frac{c}{\\sin\\theta}", 3: "a = \\frac{b}{~\\theta}", 4: "c = \\frac{b}{\\sin\\theta}"}
    rs = {k: wrong[k] if k == bad else good[k] for k in good}
    body = [[str(k), f"${v}$"] for k, v in rs.items()]
    fb = {1: ("Энэ мөр зөв: $\\sin\\theta = \\frac{a}{c}$ тул $a = c\\sin\\theta$.", "This row is right: $\\sin\\theta = \\frac{a}{c}$, so $a = c\\sin\\theta$."), 2: ("Энэ мөр зөв: $\\cos\\theta = \\frac{b}{c}$ тул $b = c\\cos\\theta$.", "This row is right: $\\cos\\theta = \\frac{b}{c}$, so $b = c\\cos\\theta$."),
          3: ("Энэ мөр зөв: $~\\theta = \\frac{a}{b}$ тул $a = b~\\theta$.", "This row is right: $~\\theta = \\frac{a}{b}$, so $a = b~\\theta$."), 4: ("Энэ мөр зөв: $\\cos\\theta = \\frac{b}{c}$ тул $c = \\frac{b}{\\cos\\theta}$.", "This row is right: $\\cos\\theta = \\frac{b}{c}$, so $c = \\frac{b}{\\cos\\theta}$.")}
    sn, cs = f"sin(pi*{al}/180)", f"cos(pi*{al}/180)"
    val = {1: (sn, f"1/{sn}"), 3: (sn, f"{cs}*{cs}/{sn}"), 4: ("1", f"{cs}/{sn}")}[bad]
    return PT("Зурагт $\\angle C = 90^\\circ$. Хүснэгтийн дөрвөн тэнцэтгэлийн нэг нь буруу. Түүний дугаарыг бичээрэй." + table(["Дугаар", "Тэнцэтгэл"], body), "In the figure $\\angle C = 90^\\circ$. One of the four equalities in the table is wrong. Write its number." + table(["Number", "Equality"], body),
              f"${bad}$", [(f"${k}$", "line-true", fb[k]) for k in good if k != bad],
              (f"${bad}$ дугаартай тэнцэтгэл буруу. Зөв нь ${good[bad]}$.", f"Equality number ${bad}$ is wrong. The correct one is ${good[bad]}$."),
              ("Гурван харьцааг $a$, $b$, $c$-ээр бичээд мөр бүртэй тулгаарай.", "Write the three ratios with $a$, $b$, $c$ and compare each row with them."), [f"Abs(N({val[0]}-({val[1]}))) > 0.1"], fig=fig)


@B.kind("reverse", 2, [(28, "AB", 14, "cos", "AC"), (35, "AC", 9, "sin", "CH"), (32, "BC", 20, "sin", "BH")])
def _(al, kn, v, f, ans):
    s, c = math.sin(math.radians(al)), math.cos(math.radians(al))
    k = v / {"AB": 1, "AC": c, "BC": s}[kn]
    pts = {"A": (0, 0), "B": (k, 0), "C": (k * c * c, k * c * s), "H": (k * c * c, 0)}
    ok(an(pts["C"], pts["A"], pts["B"]), 90), ok(an(pts["B"], pts["A"], pts["C"]), 90 - al)
    ln = {a + b: dist(pts[a], pts[b]) for a, b in ("AB", "AC", "BC", "CH", "AH", "BH")}
    ok(ln[ans], v * getattr(math, f)(math.radians(al))), ok(ln[kn], v)
    obj = [seg("A", "H"), seg("H", "B"), seg("B", "C", v if kn == "BC" else None), seg("A", "C", v if kn == "AC" else None), seg("C", "H"), ang("C", "A", "B", right=True), ang("H", "B", "C", right=True), ang("B", "C", "A", f"{90-al}°")]
    fig = geo_fig(pts, obj, show="ABCH", height=170)
    ex = f"{v}\\{f} {al}^\\circ"
    fb = {"AB": ("$AB$ нь гипотенуз. Түүнийг синус, косинусаар үржүүлэхэд богино хэрчим гарна.", "$AB$ is the hypotenuse. Multiplying by a sine or cosine gives a shorter segment."),
          "AC": ("$AC$ нь $ABC$ гурвалжинд $B$ өнцгийн эсрэг орших катет. Түүнийг $B$ өнцгөөр илэрхийлж шалгаарай.", "$AC$ is the leg opposite the angle $B$ in triangle $ABC$. Write it with the angle $B$ and check."), "BC": ("$BC$ нь $A$ өнцгийн эсрэг орших катет. $A$ өнцгийг олоод шалгаарай.", "$BC$ is the leg opposite the angle $A$. Find the angle $A$ and check."),
          "CH": ("$CH$-ийг хоёр жижиг гурвалжны аль нэгээр илэрхийлж шалгаарай.", "Check $CH$ by writing it from one of the two small triangles."), "AH": ("$AH$ нь $ACH$ гурвалжинд $A$ өнцөгт налсан катет. $AC$-гээр илэрхийлж шалгаарай.", "$AH$ is adjacent to the angle $A$ in triangle $ACH$. Write it through $AC$ and check."), "BH": ("$BH$ нь $BCH$ гурвалжинд $B$ өнцөгт налсан катет. $BC$-гээр илэрхийлж шалгаарай.", "$BH$ is adjacent to the angle $B$ in triangle $BCH$. Write it through $BC$ and check.")}
    wr = {"AC": ["BC", "CH", "AH"], "CH": ["AH", "BC", "BH"], "BH": ["CH", "AH", "AC"]}[ans]
    why = {"AC": (f"$ABC$ гурвалжинд $AC$ нь $A$ өнцөгт налсан катет: $AC = AB\\cos A = {ex}$.", f"In triangle $ABC$ the leg $AC$ is adjacent to the angle $A$: $AC = AB\\cos A = {ex}$."),
           "CH": (f"$ACH$ гурвалжинд $\\angle H = 90^\\circ$, $CH$ нь $A$ өнцгийн эсрэг оршино: $CH = AC\\sin A = {ex}$.", f"In triangle $ACH$, $\\angle H = 90^\\circ$ and $CH$ is opposite the angle $A$: $CH = AC\\sin A = {ex}$."),
           "BH": (f"$\\angle BCH = 90^\\circ - {90-al}^\\circ = {al}^\\circ$. $BCH$ гурвалжинд $BH$ нь энэ өнцгийн эсрэг оршино: $BH = {ex}$.", f"$\\angle BCH = 90^\\circ - {90-al}^\\circ = {al}^\\circ$. In triangle $BCH$ the leg $BH$ is opposite this angle: $BH = {ex}$.")}[ans]
    if ans != "BH":
        why = (f"$\\angle A = 90^\\circ - {90-al}^\\circ = {al}^\\circ$. " + why[0], f"$\\angle A = 90^\\circ - {90-al}^\\circ = {al}^\\circ$. " + why[1])
    ck = {"AC": f"{v}*cos(pi*{al}/180)", "CH": f"{v}/cos(pi*{al}/180)*cos(pi*{al}/180)*sin(pi*{al}/180)", "BH": f"{v}*cos(pi*{90-al}/180)"}[ans]
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $CH$ нь гипотенузад буулгасан өндөр, ${kn} = {v}$. ${ex}$ илэрхийлэл зургийн аль хэрчмийн урт вэ? Хэрчмийг хоёр үсгээр бичээрэй.".replace(f"{kn} = {v}$. $", f"{kn} = {v}$. $"), f"In triangle $ABC$, $\\angle C = 90^\\circ$, $CH$ is the altitude to the hypotenuse and ${kn} = {v}$. The expression ${ex}$ is the length of one segment in the figure. Write the two letters of that segment.",
              f"${ans}$", [(f"${x}$", "other-ratio", fb[x]) for x in wr], why, (f"Зурагт ${al}^\\circ$ өнцөг бичээгүй. Аль өнцөг ${al}^\\circ$ болохыг эхэлж олоорой.", f"The figure does not show an angle of ${al}^\\circ$. First find where it is."), [z(f"{v}*{f}(pi*{al}/180)", ck)], fig=fig)


@B.kind("recall", 2, [("sin", 20, 12, "AB"), ("cos", 35, 9, "AB"), ("tan", 24, 7, "AC")])
def _(f, a, v, k):
    g = {"sin": "cos", "cos": "sin", "tan": "tan"}[f]
    s = {"sin": "BC", "cos": "AC", "tan": "BC"}[f]
    e1 = f"{v}{T(f)}{a}^\\circ" if f != "tan" else f"{v}~{a}^\\circ"
    e2 = f"{v}\\{g} x" if f != "tan" else f"\\frac{{{v}}}{{~x}}"
    lhs = f"{v}*{f}(pi*{a}/180)"
    rhs = f"{v}*{g}(pi*{90-a}/180)" if f != "tan" else f"{v}/tan(pi*{90-a}/180)"
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $\\angle A = {a}^\\circ$, ${k} = {v}$. ${s}$ катетыг $A$ өнцгөөр илэрхийлбэл ${s} = {e1}$, $B$ өнцгөөр илэрхийлбэл ${s} = {e2}$ болно. $x$ хэдэн градус вэ?", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $\\angle A = {a}^\\circ$ and ${k} = {v}$. Written with the angle $A$, the leg ${s}$ is ${s} = {e1}$. Written with the angle $B$, it is ${s} = {e2}$. How many degrees is $x$?",
              d(90 - a), [(d(a), "other-angle", ("Энэ нь $A$ өнцөг. Хоёр дахь илэрхийлэлд $B$ өнцөг орно.", "That is the angle $A$. The second expression uses the angle $B$.")), (d(180 - a), "arith", ("Хурц өнцгүүдийн нийлбэр $180^\\circ$ биш, $90^\\circ$.", "The acute angles add up to $90^\\circ$, not $180^\\circ$.")), (d(90 + a), "arith", ("Нэмэхийн оронд хасна. Тэгш өнцөгт гурвалжинд мохоо өнцөг байхгүй.", "Subtract in place of adding. A right triangle has no obtuse angle."))],
              (f"$\\angle B = 90^\\circ - {a}^\\circ = {90-a}^\\circ$. $A$ ба $B$ өнцгийн хувьд эсрэг, налсан катет байраа солих тул ${e1} = {e2.replace('x', f'{90-a}^' + chr(92) + 'circ')}$.", f"$\\angle B = 90^\\circ - {a}^\\circ = {90-a}^\\circ$. Between $A$ and $B$ the opposite and the adjacent leg change places, so ${e1} = {e2.replace('x', f'{90-a}^' + chr(92) + 'circ')}$."),
              ("Гурвалжны хоёр хурц өнцгийн нийлбэр хэд вэ?", "What is the sum of the two acute angles?"), [z(lhs, rhs)])


@B.kind("multi-step", 3, [("AC", "m", 40, 55, "HB"), ("AC", "m", 50, 35, "BC"), ("AH", "k", 35, 62, "BC")])
def _(kn, s, al, be, ans):
    h = 6
    ta, tb_ = math.tan(math.radians(al)), math.tan(math.radians(be))
    pts = {"A": (0, 0), "B": (h / ta + h / tb_, 0), "C": (h / ta, h), "H": (h / ta, 0)}
    ok(an(pts["A"], pts["B"], pts["C"]), al), ok(an(pts["B"], pts["A"], pts["C"]), be)
    fig = geo_fig(pts, [seg("A", "H", s if kn == "AH" else None), seg("H", "B"), seg("A", "C", s if kn == "AC" else None), seg("B", "C"), seg("C", "H"), ang("H", "B", "C", right=True), ang("A", "B", "C", "α"), ang("B", "C", "A", "β")], show="ABCH", height=170)
    ch = f"{s}\\sin\\alpha" if kn == "AC" else f"{s}~\\alpha"
    fn = "~\\beta" if ans == "HB" else "\\sin\\beta"
    other = "\\sin\\beta" if ans == "HB" else "~\\beta"
    wch = f"{s}\\cos\\alpha" if kn == "AC" else f"\\frac{{{s}}}{{~\\alpha}}"
    num, da, db = (f"sin(pi*{al}/180)" if kn == "AC" else f"tan(pi*{al}/180)"), f"(pi*{al}/180)", f"(pi*{be}/180)"
    unit = f"6/sin{da}" if kn == "AC" else f"6/tan{da}"
    third_ = (f"$\\frac{{{s}\\cos\\alpha}}{{{fn}}}$", "swap-legs", ("$CH$ нь $\\alpha$ өнцгийн эсрэг орших катет, налсан нь биш.", "$CH$ is opposite the angle $\\alpha$, not adjacent to it.")) if kn == "AC" else (f"$\\frac{{{s}\\sin\\alpha}}{{{fn}}}$", "other-ratio", (f"${s}$ нь энд налсан катет, гипотенуз биш. $CH$-ийг тангенсаар олно.", f"Here ${s}$ is the adjacent leg, not the hypotenuse. $CH$ comes from the tangent."))
    return PT(f"Зурагт $CH \\perp AB$, ${kn} = {s}$. ${ans}$ хэрчмийг ${s}$, $\\alpha$, $\\beta$-аар илэрхийлээрэй.", f"In the figure $CH \\perp AB$ and ${kn} = {s}$. Write ${ans}$ in terms of ${s}$, $\\alpha$ and $\\beta$.",
              f"$\\frac{{{ch}}}{{{fn}}}$", [(f"${ch}{'' if fn[0] == '~' else ' '}{fn}$".replace("\\alpha~", "\\alpha\\,~"), "multiplied"), (f"$\\frac{{{ch}}}{{{other}}}$", "other-ratio", (f"$CH$ ба ${ans}$ хоёр $\\beta$ өнцгөөс харахад ямар талууд болохыг дахин нэрлээрэй.", f"Name $CH$ and ${ans}$ again as seen from the angle $\\beta$.")), third_, (f"${ch}$", "not-asked", ("Энэ нь $CH$. Нэг алхам үлдсэн.", "That is $CH$. One step is left."))],
              (f"$CH = {ch}$. $BCH$ гурвалжнаас ${ans} = \\frac{{CH}}{{{fn}}} = \\frac{{{ch}}}{{{fn}}}$.", f"$CH = {ch}$. From triangle $BCH$, ${ans} = \\frac{{CH}}{{{fn}}} = \\frac{{{ch}}}{{{fn}}}$."),
              ("$CH$ нь хоёр гурвалжны нийтлэг катет. Түүнээс эхлээрэй.", "$CH$ is a leg of both triangles. Start with it."), [z(f"({unit})*{num}/{'tan' if ans == 'HB' else 'sin'}{db}", f"6/{'tan' if ans == 'HB' else 'sin'}{db}")], fig=fig)


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дутуу талыг олох", "Finding missing sides"),
         ("Харьцааны өгсөн утгыг орлуулж, үржүүлэх үү, хуваах уу гэдгийг үл мэдэгдэгчийн байрнаас шийднэ.", "Put in the value given for the ratio. The place of the unknown tells you whether to multiply or divide."),
         ("Нэг тал ба нэг өнцгөөр бусад талыг олох.", "Find the other sides from one side and one angle."),
         ("Мэдэгдэж байгаа ба олох талын харьцааг бичээд тэгшитгэл шиг бодно.", "Write the ratio of the known and the wanted side, then solve it like an equation."))


@C.kind("figure", 1, [(28, "h", 50, "a", 25), (40, "o", 42, "a", -20), (24, "o", 8.2, "h", 150)])
def _(al, kn, v, un, w):
    v = Q(str(v))
    s, c, t = (tr(f, al, round(getattr(math, f)(math.radians(al)), 2)) for f in ("sin", "cos", "tan"))
    f = {"ha": "cos", "oa": "tan", "oh": "sin"}[kn + un]
    val = {"sin": s, "cos": c, "tan": t}
    r = v * val[f] if kn == "h" else v / val[f]
    pos = {"h": 0, "o": 1, "a": 2}
    lab = [None] * 3
    lab[pos[kn]], lab[pos[un]] = D(v), "x"
    fig = rtri(al, 10, lab, w, "ABC", f"{al}°")
    ex = f"\\cos {al}^\\circ = \\frac{{x}}{{{D(v)}}}" if f == "cos" else f"{T(f)}{al}^\\circ = \\frac{{{D(v)}}}{{x}}"
    got = f"{D(v)} \\cdot {D(val[f])}" if kn == "h" else f"{D(v)} : {D(val[f])}"
    if kn == "h":
        wr = [(m(v * s), "other-ratio", ("Энэ нь өнцгийн эсрэг орших катет. $x$ нь налсан катет.", "That is the leg opposite the angle. Here $x$ is the adjacent leg.")), (m(v * t), "other-ratio", ("Тангенс гипотенузтай холбоогүй. Мэдэгдэж байгаа тал нь энд гипотенуз.", "The tangent has nothing to do with the hypotenuse, and the known side here is the hypotenuse.")), (m(v), "divided", ("Катет гипотенузтай тэнцүү байж болохгүй.", "A leg cannot equal the hypotenuse."))]
    else:
        wr = [(m(v * val[f]), "multiplied"), (m(v * s if f == "tan" else v * t), "other-ratio"), (m(v * c), "other-ratio", ("Мэдэгдэж байгаа тал өнцгийн эсрэг оршиж байна. Косинуст эсрэг катет ордоггүй.", "The known side is opposite the angle. The opposite leg does not appear in the cosine."))]
    g = f"$\\sin {al}^\\circ \\approx {D(s)}$, $\\cos {al}^\\circ \\approx {D(c)}$, $~{al}^\\circ \\approx {D(t)}$"
    return PT(f"{g}. Эдгээрээс хэрэгтэйг нь ашиглаж, зураг дээрх $x$ талыг олоорой.", f"{g}. Use the value you need to find the side $x$ in the figure.",
              m(r), wr, (f"${ex}$, эндээс $x = {got} = {D(r)}$.", f"${ex}$, so $x = {got} = {D(r)}$."),
              ("$x$ ба мэдэгдэж байгаа талыг өгсөн өнцгөөс нь нэрлээрэй.", "Name $x$ and the known side as seen from the given angle."), [f"Eq({S_(v)}{'*' if kn == 'h' else '/'}{S_(val[f])}, {S_(r)})"], fig=fig)


@C.kind("multi-step", 1, [("sin", Q(7, 25), 21), ("cos", Q(24, 25), 48), ("tan", Q(12, 5), 36)])
def _(f, r, v):
    p, q = r.p, r.q
    if f == "sin":
        o, h = v, v / r
        a = sp.sqrt(h * h - o * o)
        kn, s1 = "BC", (f"$AB = {v} : {D(r)} = {h}$, $AC = \\sqrt{{{h}^2 - {o}^2}} = {a}$.",) * 2
    elif f == "cos":
        a, h = v, v / r
        o = sp.sqrt(h * h - a * a)
        kn, s1 = "AC", (f"$AB = {v} : {D(r)} = {h}$, $BC = \\sqrt{{{h}^2 - {a}^2}} = {o}$.",) * 2
    else:
        o, a = v, v / r
        h = sp.sqrt(o * o + a * a)
        kn, s1 = "BC", (f"$AC = {v} : {D(r)} = {a}$, $AB = \\sqrt{{{a}^2 + {o}^2}} = {h}$.",) * 2
    tot = o + a + h
    x = h if f != "tan" else a
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, ${T(f)}A = {D(r)}$, ${kn} = {v}$. Гурвалжны периметрийг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, ${T(f)}A = {D(r)}$ and ${kn} = {v}$. Find the perimeter of the triangle.",
              n(tot), [(n(x + v), "one-part", ("Гурав дахь тал дутуу байна. Пифагорын теоремоор олоорой.", "The third side is missing. Find it with the Pythagorean theorem.")), (n(x), "not-asked", ("Энэ нь зөвхөн нэг тал.", "That is only one side.")), (n(o * a / 2), "not-asked", ("Энэ нь талбай. Периметр нь талуудын нийлбэр.", "That is the area. The perimeter is the sum of the sides."))],
              (s1[0] + f" Периметр ${o} + {a} + {h} = {tot}$.", s1[1] + f" The perimeter is ${o} + {a} + {h} = {tot}$."),
              ("Эхлээд өгсөн харьцаанаас хоёр дахь талыг олоорой.", "First get a second side from the given ratio."), [z(f"{o}+{a}+{h}", tot), f"Eq({o}**2+{a}**2, {h}**2)", z({"sin": f"{o}/{h}", "cos": f"{a}/{h}", "tan": f"{o}/{a}"}[f], S_(r))])


@C.kind("figure", 2, [(8, 15, Q(3, 5)), (10, 25, Q(7, 25)), (12, 20, Q(4, 5))])
def _(t, l, c):
    x = l * c
    s = sp.sqrt(1 - c * c)
    h = l * s
    B_ = t + 2 * x
    pts = {"A": (0, 0), "D": (float(B_), 0), "B": (float(x), float(h)), "C": (float(x) + t, float(h))}
    ok(dist(pts["C"], pts["D"]), l)
    fig = geo_fig(pts, [seg("A", "D"), seg("A", "B", l), seg("B", "C", t), seg("C", "D")], show="ABCD", height=160)
    return PT(f"$ABCD$ адил хажуут трапецын суурь нь $BC$ ба $AD$, $AB = CD = {l}$, $BC = {t}$, $\\cos A = {D(c)}$. $AD$ сууриудын уртыг олоорой.".replace("$AD$ сууриудын уртыг", "$AD$ суурийн уртыг"), f"$ABCD$ is an isosceles trapezoid with bases $BC$ and $AD$, $AB = CD = {l}$, $BC = {t}$ and $\\cos A = {D(c)}$. Find the length of the base $AD$.",
              n(B_), [(n(t + x), "one-part", ("Өндрийг хоёр талд буулгана. Нэг талын хэсгийг нь л нэмжээ.", "There is an altitude on each side. Only one of the two pieces was added.")), (n(t + 2 * h), "swap-legs", ("Энэ нь өндрийг хоёр удаа нэмсэн хариу. $A$ өнцөгт налсан катет хэрэгтэй.", "That adds the height twice. The leg adjacent to the angle $A$ is needed.")), (n(2 * x), "one-part", ("Дунд хэсэг нь $BC$-тэй тэнцүү. Түүнийг нэмээгүй байна.", "The middle piece equals $BC$. It was not added."))],
              (f"$B$, $C$-ээс $AD$ руу өндөр буулгая. Захын хэсэг бүр ${l} \\cdot {D(c)} = {x}$. $AD = {x} + {t} + {x} = {B_}$.", f"Drop altitudes from $B$ and $C$ to $AD$. Each end piece is ${l} \\cdot {D(c)} = {x}$, so $AD = {x} + {t} + {x} = {B_}$."),
              ("$B$ ба $C$ оройгоос $AD$ суурь руу өндөр татаарай.", "Draw the altitudes from $B$ and $C$ to $AD$."), [f"Eq({t}+2*{l}*{S_(c)}, {B_})"], fig=fig)


@C.kind("multi-step", 3, [(Q(4, 5), "OA", 125, "OD"), (Q(3, 5), "OD", 27, "OA"), (Q(4, 5), "OA", 250, "CD")])
def _(c, kn, v, ans):
    s = sp.sqrt(1 - c * c)
    th = math.degrees(math.acos(float(c)))
    OA = v if kn == "OA" else v / c ** 3
    L_ = [OA * c ** i for i in range(4)]
    pts = {"O": (0, 0)} | {k: pol((0, 0), float(L_[i]) / float(OA) * 10, th * i) for i, k in enumerate("ABCD")}
    ok(an(pts["B"], pts["O"], pts["A"]), 90), ok(an(pts["C"], pts["O"], pts["B"]), 90)
    fig = geo_fig(pts, [seg("O", k) for k in "ABCD"] + [seg(a, b) for a, b in ("AB", "BC", "CD")] + [ang(q, "O", p, right=True) for p, q in ("AB", "BC", "CD")] + [ang("O", a, b, "θ" if a == "A" else None) for a, b in ("AB", "BC", "CD")], show="OABCD", height=200)
    OD, CD = L_[3], L_[2] * s
    st = (f"Зурагт $O$ оройтой гурван тэгш өнцөгт гурвалжны $\\theta$ өнцөг тэнцүү, $\\cos\\theta = {D(c)}$, ${kn} = {v}$. ${ans}$ хэрчмийн уртыг олоорой.", f"In the figure three right triangles share the vertex $O$ and have the same angle $\\theta$ there. $\\cos\\theta = {D(c)}$ and ${kn} = {v}$. Find the length of ${ans}$.")
    if ans == "OD":
        r, wr = OD, [(n(L_[2]), "not-asked", ("Энэ нь $OC$. Нэг гурвалжин үлдсэн.", "That is $OC$. One triangle is left.")), (n(3 * OA * c), "arith", ("Алхам бүрт $\\cos\\theta$-аар үржүүлнэ. Үржвэрийг $3$ дахин авахгүй.", "Each step multiplies by $\\cos\\theta$. The product is not taken $3$ times.")), (n(OA - 3 * (OA - L_[1])), "arith", ("Урт алхам бүрт ижил хэмжээгээр биш, ижил харьцаагаар багасна.", "The length shrinks by the same ratio at each step, not by the same amount."))]
        why = (f"$OB = OA\\cos\\theta$, $OC = OB\\cos\\theta$, $OD = OC\\cos\\theta$. Иймд $OD = {v} \\cdot {D(c)}^3 = {r}$.", f"$OB = OA\\cos\\theta$, $OC = OB\\cos\\theta$ and $OD = OC\\cos\\theta$. So $OD = {v} \\cdot {D(c)}^3 = {r}$.")
    elif ans == "OA":
        r, wr = OA, [(n(L_[1]), "not-asked", ("Энэ нь $OB$. Нэг гурвалжин үлдсэн.", "That is $OB$. One triangle is left.")), (m(v * c ** 3), "multiplied", ("$OD$ хамгийн богино нь. $OA$ руу буцахдаа $\\cos\\theta$-д хуваана.", "$OD$ is the shortest one. Going back to $OA$, divide by $\\cos\\theta$.")), (n(v / c), "not-asked", ("Энэ нь $OC$. Хоёр гурвалжин үлдсэн.", "That is $OC$. Two triangles are left."))]
        why = (f"$OD = OA \\cdot \\cos^3\\theta$. Иймд $OA = {v} : {D(c)}^3 = {v} : {D(c**3)} = {r}$.", f"$OD = OA \\cdot \\cos^3\\theta$. So $OA = {v} : {D(c)}^3 = {v} : {D(c**3)} = {r}$.")
    else:
        r, wr = CD, [(n(OD), "swap-legs", ("Энэ нь $OD$. $CD$ катет $\\theta$ өнцгийн эсрэг оршино.", "That is $OD$. The leg $CD$ is opposite the angle $\\theta$.")), (n(L_[1] * s), "not-asked", ("Энэ нь $BC$. Нэг гурвалжин дутуу явжээ.", "That is $BC$. One triangle was left out.")), (n(L_[2]), "not-asked", ("Энэ нь $OC$. Үүнээс $CD$-г олоорой.", "That is $OC$. Use it to find $CD$."))]
        why = (f"$OC = {v} \\cdot {D(c)}^2 = {L_[2]}$. $\\cos\\theta = {D(c)}$ бол $\\sin\\theta = {D(s)}$ тул $CD = {L_[2]} \\cdot {D(s)} = {r}$.", f"$OC = {v} \\cdot {D(c)}^2 = {L_[2]}$. When $\\cos\\theta = {D(c)}$, $\\sin\\theta = {D(s)}$, so $CD = {L_[2]} \\cdot {D(s)} = {r}$.")
    ck = {"OD": f"{v}*({S_(c)})**3", "OA": f"{v}/({S_(c)})**3", "CD": f"{v}*({S_(c)})**2*sqrt(1-({S_(c)})**2)"}[ans]
    return PT(*st, n(r), wr, why, ("Нэг гурвалжны катет дараагийн гурвалжны гипотенуз болж байна.", "A leg of one triangle is the hypotenuse of the next."), [z(ck, r)], fig=fig)


@C.kind("find-the-mistake", 3, [("sin", Q(3, 5), "m", "7.2", ("Билгүүн", "Bilguun")), ("cos", Q(4, 5), "m", "19.2", ("Анужин", "Anujin")), ("cos", Q(2, 5), "d", "50", ("Төгөлдөр", "Tuguldur"))])
def _(f, r, op, got, nm):
    g = Q(got)
    v = g / r if op == "m" else g * r
    good = v / r if op == "m" else v * r
    leg = ("эсрэг орших катет", "the leg opposite") if f == "sin" else ("налсан катет", "the leg adjacent to")
    if op == "m":
        st = (f"Тэгш өнцөгт гурвалжны $\\theta$ өнцгийн {leg[0]} мэдэгдэж байв, $\\{f}\\theta = {D(r)}$. Гипотенузыг олохдоо {nm[0]} катетыг ${D(r)}$-д хуваахын оронд үржүүлээд ${D(g)}$ гэсэн хариу гаргав. Гипотенузын зөв утгыг олоорой.", f"In a right triangle {leg[1]} the angle $\\theta$ was known, and $\\{f}\\theta = {D(r)}$. To find the hypotenuse, {nm[1]} multiplied the leg by ${D(r)}$ when a division was needed, and got ${D(g)}$. Find the correct hypotenuse.")
        wr = [(n(v), "not-asked", ("Энэ нь мэдэгдэж байсан катет. Одоо гипотенузыг зөв олоорой.", "That is the leg that was known. Now find the hypotenuse correctly.")), (m(g * r), "multiplied"), (m(g + v), "arith", ("Хоёр уртыг нэмэх шаардлагагүй. Эхлээд алдаатай үйлдлийг буцаана.", "There is no reason to add the two lengths. First undo the wrong step."))]
        why = (f"Катет ${D(g)} : {D(r)} = {D(v)}$. Гипотенуз ${D(v)} : {D(r)} = {D(good)}$.", f"The leg is ${D(g)} : {D(r)} = {D(v)}$. The hypotenuse is ${D(v)} : {D(r)} = {D(good)}$.")
    else:
        st = (f"Тэгш өнцөгт гурвалжны гипотенуз мэдэгдэж байв, $\\{f}\\theta = {D(r)}$. Налсан катетыг олохдоо {nm[0]} гипотенузыг ${D(r)}$-өөр үржүүлэхийн оронд хуваагаад ${D(g)}$ гэсэн хариу гаргав. Налсан катетын зөв утгыг олоорой.".replace(f"${D(r)}$-өөр", f"$\\{f}\\theta$ утгаар"), f"In a right triangle the hypotenuse was known, and $\\{f}\\theta = {D(r)}$. To find the adjacent leg, {nm[1]} divided the hypotenuse by the value of $\\{f}\\theta$ when a multiplication was needed, and got ${D(g)}$. Find the correct adjacent leg.")
        wr = [(n(v), "not-asked", ("Энэ нь мэдэгдэж байсан гипотенуз. Одоо катетыг зөв олоорой.", "That is the hypotenuse that was known. Now find the leg correctly.")), (m(g / r), "divided"), (m(g - v), "arith", ("Хоёр уртыг хасах шаардлагагүй. Эхлээд алдаатай үйлдлийг буцаана.", "There is no reason to subtract the two lengths. First undo the wrong step."))]
        why = (f"Гипотенуз ${D(g)} \\cdot {D(r)} = {D(v)}$. Налсан катет ${D(v)} \\cdot {D(r)} = {D(good)}$.", f"The hypotenuse is ${D(g)} \\cdot {D(r)} = {D(v)}$. The adjacent leg is ${D(v)} \\cdot {D(r)} = {D(good)}$.")
    return PT(*st, m(good), wr, why, ("Алдаатай үйлдлийг буцааж, анх мэдэгдэж байсан талыг олоорой.", "Undo the wrong step to find the side that was known."), [f"Eq({S_(g)}{'/' if op == 'm' else '*'}{S_(r)}**2, {S_(good)})"])


@C.kind("figure", 3, [(9, 50), (10, 20), (5, 30)])
def _(k, R_):
    a = 180 // k
    s, c = tr("sin", a, round(math.sin(math.radians(a)), 2)), tr("cos", a, round(math.cos(math.radians(a)), 2))
    side = 2 * R_ * s
    pts = {"O": (0, 0)} | {f"P{i}": pol((0, 0), 10, -90 - a + 2 * a * i) for i in range(k)}
    fig = geo_fig(pts, [circle("O", 10)] + [seg(f"P{i}", f"P{(i+1) % k}") for i in range(k)] + [seg("O", "P0"), seg("O", "P1", R_)], show=["O"], height=190)
    return PT(f"Радиус нь ${R_}$ см тойрогт зөв ${k}$ өнцөгт багтжээ. $\\sin {a}^\\circ \\approx {D(s)}$, $\\cos {a}^\\circ \\approx {D(c)}$ гэж аваад периметрийг нь сантиметрээр олоорой.", f"A regular polygon with ${k}$ sides is inscribed in a circle of radius ${R_}$ cm. Take $\\sin {a}^\\circ \\approx {D(s)}$ and $\\cos {a}^\\circ \\approx {D(c)}$ and find its perimeter in centimeters.",
              m(k * side), [(m(k * R_ * s), "one-part", ("Энэ нь талын хагасаар бодсон периметр. Өндөр талыг хоёр тэнцүү хуваана.", "This uses half of each side. The altitude cuts the side into two equal halves.")), (m(k * 2 * R_ * c), "other-ratio", ("Талын хагас нь төв дэх өнцгийн эсрэг оршино. Синус хэрэглэнэ.", "Half of the side is opposite the angle at the center, so use the sine.")), (m(side), "one-part", ("Энэ нь нэг талын урт.", "That is the length of one side."))],
              (f"Төв өнцөг $360^\\circ : {k} = {2*a}^\\circ$, өндөр түүнийг ${a}^\\circ$ болгон хоёр хуваана. Талын хагас ${R_} \\cdot {D(s)} = {D(R_*s)}$, тал ${D(side)}$, периметр ${k} \\cdot {D(side)} = {D(k*side)}$.", f"The angle at the center is $360^\\circ : {k} = {2*a}^\\circ$ and the altitude halves it into ${a}^\\circ$. Half a side is ${R_} \\cdot {D(s)} = {D(R_*s)}$, a side is ${D(side)}$, and the perimeter is ${k} \\cdot {D(side)} = {D(k*side)}$."),
              ("Төвөөс нэг тал руу өндөр буулгаарай.", "Draw the altitude from the center to one side."), [f"Eq({k}*2*{R_}*{S_(s)}, {S_(k*side)})", f"Eq(180/{k}, {a})"], fig=fig)


# ---------------------------------------------------------------- D
Dp = Part("D", 2, ("Нэг харьцаанаас бүгдийг", "Everything from one ratio"),
          ("Хурц өнцгийн нэг харьцаа гурвалжны хэлбэрийг бүрэн тогтооно. Гурвалжнаа зурж эхлээрэй.", "One ratio of an acute angle fixes the shape of the triangle. Start by drawing it."),
          ("Синус, косинус, тангенстай илэрхийллийн утгыг нэг харьцаанаас олох.", "Find the value of an expression in sine, cosine and tangent from a single ratio."),
          ("$A + B = 90^\\circ$ бол $\\sin A = \\cos B$, $~A \\cdot ~B = 1$. Мөн $\\frac{\\sin A}{\\cos A} = ~A$.".replace("~", "\\text{tg}\\,"), "If $A + B = 90^\\circ$, then $\\sin A = \\cos B$ and $~A \\cdot ~B = 1$. Also $\\frac{\\sin A}{\\cos A} = ~A$.".replace("~", "\\text{tan}\\,")))


def ls(p, q, x="\\alpha"):
    """p sin x + q cos x as printed."""
    co_ = lambda c, w: ("" if abs(c) == 1 else str(abs(c))) + w
    return f"{'-' if p < 0 else ''}{co_(p, f'{chr(92)}sin{x}')} {'-' if q < 0 else '+'} {co_(q, f'{chr(92)}cos{x}')}"


def lt(p, q, t):
    return f"{p} \\cdot {t} {'-' if q < 0 else '+'} {abs(q)}" if p != 1 else f"{t} {'-' if q < 0 else '+'} {abs(q)}"


@Dp.kind("direct", 1, [(Q(2, 3), "A", "B"), (Q(5, 2), "P", "Q"), (Q(1, 4), "K", "L")])
def _(t, X, Y):
    r = t + 1 / t
    return PT(f"$\\angle {X}$, $\\angle {Y}$ нь тэгш өнцөгт гурвалжны хурц өнцгүүд, $~{X} = {fr(t)}$. $~{X} + ~{Y}$ нийлбэрийг бутархайгаар олоорой.", f"$\\angle {X}$ and $\\angle {Y}$ are the acute angles of a right triangle and $~{X} = {fr(t)}$. Find the sum $~{X} + ~{Y}$ as a fraction.",
              n(r), [(n(2 * t), "other-angle", ("Хоёр хурц өнцгийг тэнцүү гэж үзжээ. Нөгөө өнцөгт катетууд байраа солино.", "The two acute angles were taken as equal. For the other angle the legs change places.")), (n(1 / t), "one-part", (f"Энэ нь зөвхөн $~{Y}$.", f"That is only $~{Y}$.")), (n(1), "arith", ("Хоёр тангенсын үржвэр $1$. Нийлбэрийг нь асуусан.", "The product of the two tangents is $1$. The question asks for the sum."))],
              (f"$~{Y} = \\frac{{1}}{{~{X}}} = {fr(1/t)}$. Нийлбэр ${fr(t)} + {fr(1/t)} = {fr(r)}$.", f"$~{Y} = \\frac{{1}}{{~{X}}} = {fr(1/t)}$. The sum is ${fr(t)} + {fr(1/t)} = {fr(r)}$."),
              ("Нөгөө хурц өнцгөөс харахад эсрэг ба налсан катет байраа солино.", "Seen from the other acute angle, the opposite and the adjacent leg change places."), [z(f"{S_(t)}+tan(pi/2-atan({S_(t)}))", S_(r))])


@Dp.kind("direct", 2, [(Q(3), (2, 1), (1, -1)), (Q(2), (3, -1), (1, 2)), (Q(1, 2), (4, 1), (-1, 3))])
def _(t, u, v):
    r = Q(u[0] * t + u[1], v[0] * t + v[1])
    num, den = ls(*u), (ls(*v) if v[0] > 0 else f"{v[1]}\\cos\\alpha - \\sin\\alpha")
    dt = lt(*v, fr(t)) if v[0] > 0 else f"{v[1]} - {fr(t)}"
    return PT(f"$\\alpha$ нь хурц өнцөг, $~\\alpha = {fr(t)}$. $\\frac{{{num}}}{{{den}}}$ илэрхийллийн утгыг бутархайгаар олоорой.", f"The angle $\\alpha$ is acute and $~\\alpha = {fr(t)}$. Find the value of $\\frac{{{num}}}{{{den}}}$ as a fraction.",
              n(r), [(n(1 / r), "upside-down", ("Хүртвэр, хуваарийг сольжээ.", "The numerator and the denominator are swapped.")), (n(Q(u[0] + u[1] * t, v[0] + v[1] * t)), "swap-legs", ("Синус, косинусын байрыг сольжээ. $\\cos\\alpha$-д хуваахад $~\\alpha$ нь синустай гишүүний оронд гарна.", "Sine and cosine were swapped. After dividing by $\\cos\\alpha$, the tangent stands where the sine was.")), *([(n(Q(sum(u), sum(v))), "one-part", ("Тангенсын өгсөн утгыг ашиглаагүй байна.", "The given value of the tangent was not used."))] if sum(v) else []), (n(Q(u[0], v[0])), "one-part", ("Косинустай гишүүд алга болдоггүй, тоо болж үлдэнэ.", "The terms with the cosine do not vanish. They leave numbers behind."))],
              (f"Хүртвэр, хуваарийг $\\cos\\alpha$-д хуваая: $\\frac{{{lt(*u, fr(t))}}}{{{dt}}} = {fr(r)}$.", f"Divide the numerator and the denominator by $\\cos\\alpha$: $\\frac{{{lt(*u, fr(t))}}}{{{dt}}} = {fr(r)}$."),
              ("$\\frac{\\sin\\alpha}{\\cos\\alpha}$ юутай тэнцүү вэ?", "What is $\\frac{\\sin\\alpha}{\\cos\\alpha}$ equal to?"), [z(f"({u[0]}*sin(atan({S_(t)}))+({u[1]})*cos(atan({S_(t)})))/(({v[0]})*sin(atan({S_(t)}))+({v[1]})*cos(atan({S_(t)})))", S_(r))])


@Dp.kind("compare", 2, [("1.2", "cst"), ("0.8", "sct"), ("0.5", "stc")])
def _(v, order):
    t = Q(v)
    p, q = t.p, t.q
    N = {"s": "\\sin\\alpha", "c": "\\cos\\alpha", "t": "~\\alpha"}
    h2 = p * p + q * q
    V = {"s": f"{p}/sqrt({h2})", "c": f"{q}/sqrt({h2})", "t": f"{p}/{q}"}
    A_ = {"s": p / math.sqrt(h2), "c": q / math.sqrt(h2), "t": p / q}
    ch = lambda o: "$" + " < ".join(N[i] for i in o) + "$"
    oth = [o for o in ("sct", "cst", "stc", "sct", "tsc", "cts") if o != order]
    fb = {"sct": ("Гурвалжин зурж, гурван харьцааг ойролцоогоор бодоод жишээрэй.", "Draw a triangle, estimate the three ratios and compare them."), "cst": (f"Тангенс $1$-ээс бага үед эсрэг катет нь богино катет тул $\\sin\\alpha < \\cos\\alpha$.", f"When the tangent is less than $1$, the opposite leg is the shorter one, so $\\sin\\alpha < \\cos\\alpha$."),
          "stc": ("Тангенс ба косинусыг ойролцоогоор бодож жишээрэй.", "Estimate the tangent and the cosine and compare them."), "tsc": ("Тангенсын хуваарь нь катет, синусынх нь гипотенуз тул $~\\alpha > \\sin\\alpha$.", "The tangent has a leg in the denominator and the sine has the hypotenuse, so $~\\alpha > \\sin\\alpha$."), "cts": ("Ижил хүртвэртэй тул хуваарь нь бага болох $~\\alpha$ нь $\\sin\\alpha$-аас их.", "With the same numerator, $~\\alpha$ has the smaller denominator and is greater than $\\sin\\alpha$.")}
    if order == "cst":
        fb["sct"] = fb["stc"] = ("Тангенс $1$-ээс их үед эсрэг катет нь урт катет тул $\\cos\\alpha < \\sin\\alpha$.", "When the tangent is greater than $1$, the opposite leg is the longer one, so $\\cos\\alpha < \\sin\\alpha$.")
    ap = {k: f"{x:.2f}" for k, x in A_.items()}
    return PT(f"$\\alpha$ нь хурц өнцөг, $~\\alpha = {v}$. $\\sin\\alpha$, $\\cos\\alpha$, $~\\alpha$ гурвыг өсөх дарааллаар $<$ тэмдгээр холбож бичээрэй.", f"The angle $\\alpha$ is acute and $~\\alpha = {v}$. Write $\\sin\\alpha$, $\\cos\\alpha$ and $~\\alpha$ in increasing order, joined by $<$ signs.",
              ch(order), [(ch(o), "arith", fb[o]) for o in oth],
              (f"Катетууд ${p}$ ба ${q}$ бол гипотенуз $\\sqrt{{{h2}}}$. $\\sin\\alpha = \\frac{{{p}}}{{\\sqrt{{{h2}}}}} \\approx {ap['s']}$, $\\cos\\alpha = \\frac{{{q}}}{{\\sqrt{{{h2}}}}} \\approx {ap['c']}$, $~\\alpha = {v}$.", f"With legs ${p}$ and ${q}$ the hypotenuse is $\\sqrt{{{h2}}}$. $\\sin\\alpha = \\frac{{{p}}}{{\\sqrt{{{h2}}}}} \\approx {ap['s']}$, $\\cos\\alpha = \\frac{{{q}}}{{\\sqrt{{{h2}}}}} \\approx {ap['c']}$ and $~\\alpha = {v}$."),
              (f"$~\\alpha = \\frac{{{p}}}{{{q}}}$ байх гурвалжин зураарай.", f"Draw a triangle with $~\\alpha = \\frac{{{p}}}{{{q}}}$."), [f"{V[order[0]]} < {V[order[1]]}", f"{V[order[1]]} < {V[order[2]]}"])


PR = [("~20^\\circ \\cdot ~40^\\circ \\cdot ~50^\\circ \\cdot ~70^\\circ", "tan(pi/9)*tan(2*pi/9)*tan(5*pi/18)*tan(7*pi/18)", 1, [(0, "arith", ("Дөрвөн тоо бүгд эерэг тул үржвэр $0$ биш.", "All four numbers are positive, so the product is not $0$.")), (2, "arith", ("$1$ гэсэн хоёр үржвэрийг нэмэхгүй, үржүүлнэ.", "The two products equal to $1$ are multiplied, not added.")), (4, "arith", ("Тангенс бүр $1$ биш. Нийлбэр нь $90^\\circ$ болох өнцгүүдийг хосолно.", "The tangents are not all equal to $1$. Pair the angles that add up to $90^\\circ$."))],
       ("$20^\\circ + 70^\\circ = 90^\\circ$, $40^\\circ + 50^\\circ = 90^\\circ$ тул $~20^\\circ \\cdot ~70^\\circ = 1$, $~40^\\circ \\cdot ~50^\\circ = 1$. Үржвэр $1 \\cdot 1 = 1$.", "$20^\\circ + 70^\\circ = 90^\\circ$ and $40^\\circ + 50^\\circ = 90^\\circ$, so $~20^\\circ \\cdot ~70^\\circ = 1$ and $~40^\\circ \\cdot ~50^\\circ = 1$. The product is $1 \\cdot 1 = 1$.")),
      ("6~15^\\circ \\cdot ~75^\\circ - \\frac{2\\sin 33^\\circ}{\\cos 57^\\circ}", "6*tan(pi/12)*tan(5*pi/12)-2*sin(33*pi/180)/cos(57*pi/180)", 4, [(6, "one-part", ("Хоёр дахь гишүүнийг хасаагүй байна.", "The second term was not subtracted.")), (8, "arith", ("Хоёр гишүүнийг нэмжээ. Дундах тэмдгийг хараарай.", "The two terms were added. Look at the sign between them.")), (3, "arith", ("$6$-г $2$-т хуваажээ. Хоёр дахь гишүүнийг хасна.", "$6$ was divided by $2$. The second term is subtracted."))],
       ("$~15^\\circ \\cdot ~75^\\circ = 1$. $33^\\circ + 57^\\circ = 90^\\circ$ тул $\\sin 33^\\circ = \\cos 57^\\circ$. Утга нь $6 - 2 = 4$.", "$~15^\\circ \\cdot ~75^\\circ = 1$. Because $33^\\circ + 57^\\circ = 90^\\circ$, $\\sin 33^\\circ = \\cos 57^\\circ$. The value is $6 - 2 = 4$.")),
      ("\\frac{5\\sin 25^\\circ - 2\\cos 65^\\circ}{\\sin 25^\\circ}", "(5*sin(25*pi/180)-2*cos(65*pi/180))/sin(25*pi/180)", 3, [(5, "one-part", ("Хүртвэрийн хоёр дахь гишүүнийг хасаагүй байна.", "The second term of the numerator was not subtracted.")), (7, "arith", ("Хүртвэрийн гишүүдийг нэмжээ. Дундах тэмдгийг хараарай.", "The terms of the numerator were added. Look at the sign between them.")), (Q(5, 2), "arith", ("Хүртвэрт хасах үйлдэл байгаа тул $5$-ыг $2$-т хуваахгүй.", "The numerator has a subtraction, so $5$ is not divided by $2$."))],
       ("$25^\\circ + 65^\\circ = 90^\\circ$ тул $\\cos 65^\\circ = \\sin 25^\\circ$. Хүртвэр $5\\sin 25^\\circ - 2\\sin 25^\\circ = 3\\sin 25^\\circ$, утга нь $3$.", "Because $25^\\circ + 65^\\circ = 90^\\circ$, $\\cos 65^\\circ = \\sin 25^\\circ$. The numerator is $5\\sin 25^\\circ - 2\\sin 25^\\circ = 3\\sin 25^\\circ$ and the value is $3$."))]


@Dp.kind("multi-step", 2, [0, 1, 2])
def _(i):
    e, s, r, wr, why = PR[i]
    return PT(f"${e}$ илэрхийллийн утгыг тооны машингүйгээр олоорой.", f"Find the value of ${e}$ without a calculator.",
              n(r), [(n(v), t, f) for v, t, f in wr], why, ("Нийлбэр нь $90^\\circ$ болох өнцгүүдийг хайгаарай.", "Look for angles that add up to $90^\\circ$."), [z(s, r)])


@Dp.kind("reverse", 3, [(5, 7, 8), (8, 7, 9), (20, 1, 9)])
def _(x, a, b):
    o = b * b - a * a
    neg = [s for s in sp.solve(sp.Symbol("x") ** 2 + (sp.Symbol("x") + a) ** 2 - (sp.Symbol("x") + b) ** 2) if s < 0][0]
    k = 2 * (b - a)
    f1, f2 = f"\\frac{{x}}{{x + {b}}}", f"\\frac{{x + {a}}}{{x + {b}}}"
    return PT(f"$\\theta$ хурц өнцгийн хувьд $\\sin\\theta = {f1}$, $\\cos\\theta = {f2}$. $x$-ийг олоорой.", f"For an acute angle $\\theta$, $\\sin\\theta = {f1}$ and $\\cos\\theta = {f2}$. Find $x$.",
              n(x), [(n(neg), "arith", ("Квадрат тэгшитгэлийн энэ язгуураар синус сөрөг гарна. Хурц өнцгийн синус эерэг.", "This root of the quadratic makes the sine negative. The sine of an acute angle is positive.")), (n(x + a), "not-asked", ("Энэ нь нөгөө катет.", "That is the other leg.")), (n(b - a), "one-minus", ("Хоёр харьцааны нийлбэрийг $1$ гэж авчээ. Катетуудын нийлбэр гипотенузтай тэнцүү биш.", "The two ratios were made to add up to $1$. The legs do not add up to the hypotenuse."))],
              (f"Катетууд $x$ ба $x + {a}$, гипотенуз $x + {b}$ гурвалжин авъя. $x^2 + (x + {a})^2 = (x + {b})^2$, эндээс $x^2 - {k} x - {o} = 0$. Эерэг язгуур нь $x = {x}$.", f"Take a triangle with legs $x$ and $x + {a}$ and hypotenuse $x + {b}$. Then $x^2 + (x + {a})^2 = (x + {b})^2$, which gives $x^2 - {k} x - {o} = 0$. The positive root is $x = {x}$."),
              ("Хүртвэр, хуваариудыг гурвалжны талууд гэж үзээд Пифагорын теорем бичээрэй.", "Read the numerators and the denominator as the sides of a triangle and use the Pythagorean theorem."), [f"Eq({x}**2+({x}+{a})**2, ({x}+{b})**2)", f"Eq({x}**2-{k}*{x}-{o}, 0)"])


ASN = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
CL = [("Хурц $\\alpha$ өнцгийн хувьд $\\sin\\alpha < ~\\alpha$.", "For an acute angle $\\alpha$, $\\sin\\alpha < ~\\alpha$.", 0,
       ("Хоёр харьцааны хүртвэр адил, эсрэг катет. Гипотенуз налсан катетаас урт тул синус нь үргэлж бага.", "Both ratios have the opposite leg on top. The hypotenuse is longer than the adjacent leg, so the sine is always smaller."), ("Хоёр харьцааны хуваарийг жишээрэй.", "Compare the denominators of the two ratios.")),
      ("Тэгш өнцөгт гурвалжны $\\angle A$, $\\angle B$ хурц өнцгүүдийн хувьд $\\sin A + \\sin B = 1$.", "For the acute angles $\\angle A$ and $\\angle B$ of a right triangle, $\\sin A + \\sin B = 1$.", 2,
       ("$a$, $b$ катет, $c$ гипотенуз бол нийлбэр нь $\\frac{a + b}{c}$. Гурвалжны тэнцэтгэл бишээр $a + b > c$ тул нийлбэр $1$-ээс үргэлж их.", "With legs $a$, $b$ and hypotenuse $c$ the sum is $\\frac{a + b}{c}$. By the triangle inequality $a + b > c$, so the sum is always greater than $1$."), ("Нийлбэрийг $a$, $b$, $c$ талаар бичээрэй.", "Write the sum with the sides $a$, $b$, $c$.")),
      ("Хурц $\\alpha$ өнцгийн хувьд $~\\alpha < \\cos\\alpha$.", "For an acute angle $\\alpha$, $~\\alpha < \\cos\\alpha$.", 1,
       ("Катетууд $5$ ба $12$ бол $\\frac{5}{12} < \\frac{12}{13}$ тул биелнэ. Өнцөг нь нөгөө хурц өнцөг бол $\\frac{12}{5} > \\frac{5}{13}$ тул биелэхгүй.", "With legs $5$ and $12$ it holds, because $\\frac{5}{12} < \\frac{12}{13}$. For the other acute angle it fails, because $\\frac{12}{5} > \\frac{5}{13}$."), ("$5$, $12$, $13$ талтай гурвалжны хоёр хурц өнцгөөр шалгаарай.", "Test it with both acute angles of the triangle with sides $5$, $12$, $13$."))]


@Dp.kind("explain", 3, [0, 1, 2])
def _(i):
    a, b, r, why, hint = CL[i]
    fb = {(0, 1): ("Хуваарь нь их бутархай бага байна. Энэ нь ямар ч хурц өнцөгт хамаарна.", "With equal numerators the larger denominator gives the smaller fraction, and this holds for every acute angle."), (0, 2): ("$3$, $4$, $5$ талтай гурвалжинд шалгаарай: $\\frac{3}{5} < \\frac{3}{4}$.", "Test the triangle with sides $3$, $4$, $5$: $\\frac{3}{5} < \\frac{3}{4}$."),
          (1, 0): ("$3$, $4$, $5$ талтай гурвалжинд шалгаарай: $\\frac{3}{5} + \\frac{4}{5} = \\frac{7}{5}$.", "Test the triangle with sides $3$, $4$, $5$: $\\frac{3}{5} + \\frac{4}{5} = \\frac{7}{5}$."), (1, 1): ("Нийлбэр $1$ болохын тулд катетуудын нийлбэр гипотенузтай тэнцэх ёстой. Ийм гурвалжин байхгүй.", "For the sum to be $1$, the legs would have to add up to the hypotenuse. There is no such triangle."),
          (2, 0): ("Маш эгц өнцөг авч үзээрэй. Тэнд тангенс $1$-ээс их.", "Try a very steep angle. There the tangent is greater than $1$."), (2, 2): ("Маш жижиг өнцөг авч үзээрэй. Тэнд тангенс $0$-д, косинус $1$-д ойрхон.", "Try a very small angle. There the tangent is close to $0$ and the cosine is close to $1$.")}
    return PT(f"«{a[:-1]}» гэсэн дүгнэлт хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"Is this claim always, sometimes or never true? “{b}” Write one of the three words.",
              ASN[r], [*((ASN[j], "wrong-reason", fb[i, j]) for j in range(3) if j != r), (("$45^\\circ$ үед л үнэн", "only for $45^\\circ$"), "wrong-reason", ("Нэг өнцгөөр дүгнэлт хийж болохгүй. Өөр өнцгүүд дээр шалгаарай.", "One angle is not enough to decide. Test other angles."))], why, hint, None)


# ---------------------------------------------------------------- E
Ep = Part("E", 2, ("Дутуу өнцгийг олох", "Finding missing angles"),
          ("Хоёр талаар харьцаа зохиож, өнцгийг хүснэгтээс эсвэл урвуу функцээр олно.", "Make a ratio from two sides, then read the angle from a table or use an inverse function."),
          ("Хоёр тал мэдэгдэж байхад хурц өнцгийг олох.", "Find an acute angle when two sides are known."),
          ("$\\sin\\theta = k$ бол $\\theta = \\sin^{-1} k$. Хүснэгтээс уншихдаа харьцаанд хамгийн ойр утгыг авна.", "If $\\sin\\theta = k$, then $\\theta = \\sin^{-1} k$. When you read a table, take the value closest to the ratio."))


def tab(f, degs, pl=2):
    """A row of a table of ratios."""
    v = [f"{getattr(math, f)(math.radians(a)):.{pl}f}" for a in degs]
    return table(["$\\theta$", *(d(a) for a in degs)], [[f"${T(f)}\\theta$", *(f"${x}$" for x in v)]]), dict(zip(degs, v))


def near(tb, x):
    s = sorted(tb, key=lambda a: abs(float(tb[a]) - float(x)))
    assert abs(float(tb[s[0]]) - float(x)) < abs(float(tb[s[1]]) - float(x)) - 1e-6
    return s[0]


def nr(tb, a, x):
    """The angle a is the closest in the table to the value x."""
    return [f"Abs({S_(tb[a])}-({x})) < Abs({S_(tb[b])}-({x}))" for b in tb if b != a]


@Ep.kind("figure", 1, [(5, 12, "sin", (21, 22, 23, 24, 25), 20), (8, 15, "cos", (26, 27, 28, 29, 30), 205), (7, 24, "sin", (14, 15, 16, 17, 18), -35)])
def _(o, a, f, degs, w):
    h = int(math.hypot(o, a))
    if f == "sin" and o == 7:
        o, a = 7, 24
    x = Q(o if f == "sin" else a, h)
    t, tb = tab(f, degs, 3)
    r = near(tb, x)
    assert round(math.degrees(math.atan2(o, a))) == r
    fig = rtri(math.degrees(math.atan2(o, a)), h, (None, o, a), w, "ABC", "θ")
    leg = near({k: v for k, v in tb.items()}, Q(o, a)) if f == "sin" else r + 1
    fb = (f"Катетуудын харьцаа ${fr(o, a)}$-ыг синус гэж уншжээ. Хуваарьт гипотенуз байх ёстой.".replace("$-ыг", "$ утгыг"), f"The ratio of the legs, ${fr(o, a)}$, was read as a sine. The denominator must be the hypotenuse.") if f == "sin" else (f"Хүснэгтийн энэ утга ${fr(x)}$ харьцаанаас илүү хол байна.", f"This value of the table is farther from ${fr(x)}$.")
    nb = (f"Хүснэгтийн энэ утга ${fr(x)}$ харьцаанаас илүү хол байна.", f"This value of the table is farther from ${fr(x)}$.")
    wr = [(d(90 - r), "other-angle"), (d(leg), "swap-legs" if f == "sin" else "arith", fb), (d(r - 1), "arith", nb), (d(r + 1), "arith", nb)]
    ap = f"{float(x):.3f}"
    return PT(f"Зурагт $\\angle C = 90^\\circ$. Хүснэгтэд зөвхөн {RN[f][0]} байна. Эхлээд $\\{f}\\theta$ утгыг олж, $\\theta$ өнцгийг бүхэл градус хүртэл тоймлоорой.{t}", f"In the figure $\\angle C = 90^\\circ$. The table gives only {RN[f][1]}s. First find $\\{f}\\theta$, then give $\\theta$ to the nearest degree.{t}",
              d(r), wr, (f"$AB = \\sqrt{{{o}^2 + {a}^2}} = {h}$. $\\{f}\\theta = {fr(x)} \\approx {ap}$. Хүснэгтэд хамгийн ойр нь ${tb[r]}$, иймд $\\theta \\approx {r}^\\circ$.", f"$AB = \\sqrt{{{o}^2 + {a}^2}} = {h}$. $\\{f}\\theta = {fr(x)} \\approx {ap}$. The closest value in the table is ${tb[r]}$, so $\\theta \\approx {r}^\\circ$."),
              (f"{RN[f][0].capitalize()} бичихэд гипотенуз хэрэгтэй.", f"You need the hypotenuse to write the {RN[f][1]}."), nr(tb, r, f"{o if f == 'sin' else a}/sqrt({o}**2+{a}**2)"), fig=fig)


@Ep.kind("find-the-mistake", 1, [("tan", 53, ("Гантулга", "Gantulga")), ("sin", 64, ("Мишээл", "Misheel")), ("cos", 28, ("Очир", "Ochir"))])
def _(f, g, nm):
    r = 90 - g
    good = {"tan": "\\frac{BC}{AC}", "sin": "\\frac{BC}{AB}", "cos": "\\frac{AC}{AB}"}[f]
    bad = {"tan": "\\frac{AC}{BC}", "sin": "\\frac{AC}{AB}", "cos": "\\frac{BC}{AB}"}[f]
    ck = {"tan": f"1/tan(pi*{r}/180)", "sin": f"cos(pi*{r}/180)", "cos": f"sin(pi*{r}/180)"}[f]
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$. {nm[0]} талуудыг зөв хэмжсэн боловч ${T(f)}A = {bad}$ гэж бичээд $\\angle A = {g}^\\circ$ гэсэн хариу гаргав. $A$ өнцөг үнэндээ хэдэн градус вэ?", f"In triangle $ABC$, $\\angle C = 90^\\circ$. {nm[1]} measured the sides correctly, but wrote ${T(f)}A = {bad}$ and got $\\angle A = {g}^\\circ$. How many degrees is the angle $A$ really?",
              d(r), [(d(g), "swap-legs"), (d(180 - g), "arith", ("Хурц өнцгүүдийн нийлбэр $180^\\circ$ биш, $90^\\circ$.", "The acute angles add up to $90^\\circ$, not $180^\\circ$.")), (d(100 - g), "arith", ("$90^\\circ$-аас хасахдаа алджээ.", "There is a slip in the subtraction from $90^\\circ$."))],
              (f"${bad}$ нь $B$ өнцгийн {RN[f][0]}. Иймд олсон ${g}^\\circ$ нь $B$ өнцөг, $\\angle A = 90^\\circ - {g}^\\circ = {r}^\\circ$. Зөв бичлэг нь ${T(f)}A = {good}$.", f"${bad}$ is the {RN[f][1]} of the angle $B$. So the ${g}^\\circ$ is the angle $B$, and $\\angle A = 90^\\circ - {g}^\\circ = {r}^\\circ$. The correct ratio is ${T(f)}A = {good}$."),
              (f"${bad}$ харьцаа аль өнцгийн {RN[f][0]} болох вэ?", f"The ratio ${bad}$ is the {RN[f][1]} of what angle?"), [z(deg(f, g), ck)])


@Ep.kind("recall", 2, [("sin", "cos", (3, 5)), ("tan", "sin", (5, 13)), ("cos", "tan", (8, 15))])
def _(out, inn, k):
    p, q = k
    if inn == "tan":
        o, a, h = p, q, int(math.hypot(p, q))
    elif inn == "sin":
        o, h = p, q
        a = int(math.sqrt(h * h - o * o))
    else:
        a, h = p, q
        o = int(math.sqrt(h * h - a * a))
    v = {"sin": Q(o, h), "cos": Q(a, h), "tan": Q(o, a)}
    r = v[out]
    iv = "@" if inn == "tan" else f"\\{inn}^{{-1}}"
    e = f"{T(out).strip()}\\left({iv}{fr(p, q)}\\right)"
    wr = [(n(Q(p, q)), "reciprocal", (f"Харьцаа өөрчлөгдөнө: дотор нь {RN[inn][0]}, гадна нь {RN[out][0]}.", f"The ratio changes: it is {RN[inn][1]} inside and {RN[out][1]} outside.")), (n(Q(q, p)), "reciprocal", ("Урвуу функц бол өнцөг, өгсөн тооны урвуу тоо биш.", "The inverse function gives an angle, not the reciprocal of the given number.")), (n(1 - Q(p, q)), "one-minus", ("Косинус нь $1$-ээс тангенсыг хассан тоо биш. Гипотенузыг Пифагорын теоремоор олоорой.", "The cosine is not $1$ minus the tangent. Find the hypotenuse with the Pythagorean theorem.")) if inn == "tan" else (n(1 - Q(p, q)), "one-minus"), (n(1 / r), "upside-down")]
    kn = {"tan": (f"$~\\theta = {fr(p, q)}$",) * 2, "sin": (f"$\\sin\\theta = {fr(p, q)}$",) * 2, "cos": (f"$\\cos\\theta = {fr(p, q)}$",) * 2}[inn]
    return PT(f"${e}$ утгыг бутархайгаар олоорой.", f"Find the value of ${e}$ as a fraction.",
              n(r), wr, (f"$\\theta = {iv}{fr(p, q)}$ гэе. Тэгвэл {kn[0]}. Талууд нь ${o}$, ${a}$, ${h}$ гурвалжнаас ${T(out)}\\theta = {fr(r)}$.", f"Let $\\theta = {iv}{fr(p, q)}$. Then {kn[1]}. From the triangle with sides ${o}$, ${a}$, ${h}$, ${T(out)}\\theta = {fr(r)}$."),
              (f"Хаалт доторх нь өнцөг. Түүний {RN[inn][0]} ${fr(p, q)}$ болох гурвалжин зураарай.", f"The bracket is an angle. Draw a triangle where its {RN[inn][1]} is ${fr(p, q)}$."), [z(f"{out}(a{inn}({S_(Q(p, q))}))", S_(r))])


@Ep.kind("figure", 2, [(14, 20, (27, 31, 35, 39)), (12, 20, (27, 31, 35, 39)), (18, 20, (35, 39, 42, 45))])
def _(p, q, degs):
    x = Q(p, q)
    t, tb = tab("tan", degs)
    h = near(tb, x)
    assert round(2 * math.degrees(math.atan(p / q))) == 2 * h
    pts = {"A": (-q / 2, 0), "C": (q / 2, 0), "B": (0, -p / 2), "D": (0, p / 2)}
    fig = geo_fig(pts, [*loop("A", "B", "C", "D"), seg("A", "C"), seg("B", "D")], show="ABCD", height=170)
    return PT(f"$ABCD$ ромбын диагональ $AC = {q}$, $BD = {p}$. Хүснэгт ашиглан $\\angle BAD$ өнцгийг бүхэл градус хүртэл тоймлон олоорой.{t}", f"The diagonals of rhombus $ABCD$ are $AC = {q}$ and $BD = {p}$. Use the table to find $\\angle BAD$ to the nearest degree.{t}",
              d(2 * h), [(d(h), "one-part", ("Энэ нь $\\angle BAC$. Диагональ $\\angle BAD$ өнцгийг хоёр тэнцүү хуваана.", "That is $\\angle BAC$. The diagonal cuts $\\angle BAD$ into two equal angles.")), (d(180 - 2 * h), "swap-legs", ("Энэ нь $\\angle ABC$. $\\angle BAD$ нь хурц өнцөг.", "That is $\\angle ABC$. The angle $\\angle BAD$ is the acute one.")), (d(90 - h), "other-angle", ("Энэ нь $\\angle ABD$.", "That is $\\angle ABD$."))],
              (f"Диагоналиуд $O$ цэгт перпендикуляр огтлолцож таллана: $AO = {q//2}$, $BO = {p//2}$. $~\\angle BAO = \\frac{{{p//2}}}{{{q//2}}} = {D(x)}$, $\\angle BAO \\approx {h}^\\circ$. $\\angle BAD \\approx 2 \\cdot {h}^\\circ = {2*h}^\\circ$.", f"The diagonals meet at $O$ at right angles and halve each other: $AO = {q//2}$, $BO = {p//2}$. $~\\angle BAO = \\frac{{{p//2}}}{{{q//2}}} = {D(x)}$, so $\\angle BAO \\approx {h}^\\circ$ and $\\angle BAD \\approx 2 \\cdot {h}^\\circ = {2*h}^\\circ$."),
              ("Диагоналиуд ромбыг дөрвөн тэнцүү тэгш өнцөгт гурвалжинд хуваана.", "The diagonals cut the rhombus into four equal right triangles."), nr(tb, h, f"{p}/{q}"), fig=fig)


@Ep.kind("modelling", 2, [(14, 18, 30, (27, 31, 35, 39)), (20, 15, 30, (22, 27, 31, 35)), (11, 21, 30, (31, 35, 39, 42))])
def _(k, u, v, degs):
    x = Q(u, v)
    t, tb = tab("tan", degs)
    r = near(tb, x)
    pts = {"A": (0, 0), "H": (k * v / 30, 0), "B": (k * v / 30, k * u / 30)}
    objs = [seg("A", "H"), seg("H", "B"), seg("A", "B", dashed=True)]
    for i in range(k):
        pts |= {f"u{i}": (i * v / 30, (i + 1) * u / 30), f"v{i}": ((i + 1) * v / 30, (i + 1) * u / 30)}
        objs += [seg(f"v{i-1}" if i else "A", f"u{i}"), seg(f"u{i}", f"v{i}")]
    fig = kit_fig(pts, objs, show=["A", "B"], height=170)
    y = Q(k * u, v)
    wr = [(d(a), "arith", ("Хүснэгтийн энэ тангенс гишгүүрийн өндөр ба өргөний харьцаанд хамгийн ойр нь биш.", "This tangent in the table is not the closest to the height of a step divided by its depth.")) for a in degs if a != r]
    return PT(f"Шат ${k}$ гишгүүртэй. Гишгүүр бүрийн өндөр ${u}$ см, өргөн ${v}$ см. Шатны доод $A$ цэгээс дээд $B$ цэг хүрэх шулуун хэвтээ шугамтай ямар өнцөг үүсгэх вэ? Хүснэгтийн хамгийн ойр градусыг бичээрэй.{t}", f"A staircase has ${k}$ steps. Each step is ${u}$ cm high and ${v}$ cm deep. What angle does the line from the bottom point $A$ to the top point $B$ make with the horizontal? Write the closest number of degrees in the table.{t}",
              d(r), wr, (f"$~\\theta = \\frac{{{k} \\cdot {u}}}{{{k} \\cdot {v}}} = \\frac{{{u}}}{{{v}}} = {D(x)}$. Гишгүүрийн тоо хураагдана. $\\theta \\approx {r}^\\circ$.", f"$~\\theta = \\frac{{{k} \\cdot {u}}}{{{k} \\cdot {v}}} = \\frac{{{u}}}{{{v}}} = {D(x)}$. The number of steps cancels. $\\theta \\approx {r}^\\circ$."),
              ("Бүх гишгүүрийн нийт өндөр ба нийт өргөний харьцааг бичээрэй.", "Write the ratio of the total height to the total depth of all the steps."), nr(tb, r, f"({k}*{u})/({k}*{v})"), fig=fig)


@Ep.kind("figure", 3, [(20, 12, 16, (11, 31, 35, 39)), (30, 12, 21, (17, 22, 31, 35)), (40, 28, 36, (11, 35, 39, 42))])
def _(D0, h1, h2, degs):
    t, tb = tab("tan", degs)
    a1, a2, a3 = near(tb, Q(h1, D0)), near(tb, Q(h2, D0)), near(tb, Q(h2 - h1, D0))
    assert round(math.degrees(math.atan(h2 / D0) - math.atan(h1 / D0))) == a2 - a1
    pts = {"A": (0, 0), "H": (D0, 0), "B": (D0, h1), "C": (D0, h2)}
    fig = geo_fig(pts, [seg("A", "H", D0), seg("H", "B", h1), seg("B", "C", h2 - h1), seg("A", "B"), seg("A", "C"), ang("H", "A", "C", right=True)], show="AHBC", height=170)
    return PT(f"Барилгын $BH$ хана ${h1}$ м өндөр, дээвэр дээр нь ${h2-h1}$ м өндөр $BC$ антенн босоо зогсоно. Газар дээрх $A$ цэг ханаас ${D0}$ м зайтай. Хүснэгт ашиглан антенн харагдах $\\angle BAC$ өнцгийг бүхэл градус хүртэл тоймлон олоорой.{t}", f"The wall $BH$ of a building is ${h1}$ m high, and an antenna $BC$ that is ${h2-h1}$ m high stands upright on its roof. The point $A$ on the ground is ${D0}$ m from the wall. Use the table to find, to the nearest degree, the angle $\\angle BAC$ at which the antenna is seen.{t}",
              d(a2 - a1), [(d(a3), "arith", (f"$\\frac{{{h2-h1}}}{{{D0}}}$ нь ийм өнцгийн тангенс биш: $ABC$ гурвалжинд тэгш өнцөг алга.", f"$\\frac{{{h2-h1}}}{{{D0}}}$ is not the tangent of this angle: triangle $ABC$ has no right angle.")), (d(a2), "not-asked", ("Энэ нь $\\angle HAC$. $\\angle HAB$-ийг хасна.", "That is $\\angle HAC$. Subtract $\\angle HAB$.")), (d(a1), "not-asked", ("Энэ нь $\\angle HAB$.", "That is $\\angle HAB$.")), (d(a1 + a2), "arith", ("Хоёр өнцгийг нэмэх биш, хасна.", "Subtract the two angles in place of adding them."))],
              (f"$~\\angle HAC = \\frac{{{h2}}}{{{D0}}} = {D(Q(h2, D0))}$, $\\angle HAC \\approx {a2}^\\circ$. $~\\angle HAB = \\frac{{{h1}}}{{{D0}}} = {D(Q(h1, D0))}$, $\\angle HAB \\approx {a1}^\\circ$. $\\angle BAC \\approx {a2}^\\circ - {a1}^\\circ = {a2-a1}^\\circ$.", f"$~\\angle HAC = \\frac{{{h2}}}{{{D0}}} = {D(Q(h2, D0))}$, so $\\angle HAC \\approx {a2}^\\circ$. $~\\angle HAB = \\frac{{{h1}}}{{{D0}}} = {D(Q(h1, D0))}$, so $\\angle HAB \\approx {a1}^\\circ$. Then $\\angle BAC \\approx {a2}^\\circ - {a1}^\\circ = {a2-a1}^\\circ$."),
              ("$HAC$ ба $HAB$ нь тэгш өнцөгт гурвалжин. Тэдний $A$ орой дээрх өнцгийг тус тусад нь олоорой.", "$HAC$ and $HAB$ are right triangles. Find the angle at $A$ in each of them."), nr(tb, a1, f"{h1}/{D0}") + nr(tb, a2, f"{h2}/{D0}"), fig=fig)


# ---------------------------------------------------------------- F
Fp = Part("F", 2, ("Дээшээ ба доошоо харах өнцөг", "Angles of elevation and depression"),
          ("Хэвтээ шугам татаад өнцгийг түүнээс хэмжээрэй. Дараа нь тэгш өнцөгт гурвалжныг ялгана.", "Draw the horizontal and measure the angle from it. Then pick out the right triangle."),
          ("Дээшээ ба доошоо харах өнцгийн бодлогыг тэгш өнцөгт гурвалжин болгож бодох.", "Turn a problem with angles of elevation and depression into right triangles and solve it."),
          ("Харах өнцөг $\\theta$, өндөр $h$, хэвтээ зай $d$ бол $\\text{tg}\\,\\theta = \\frac{h}{d}$. Дээрээс доошоо харах өнцөг нь доороос дээшээ харах өнцөгтэй тэнцүү.", "With angle of sight $\\theta$, height $h$ and horizontal distance $d$, $\\text{tan}\\,\\theta = \\frac{h}{d}$. The angle of depression from the top equals the angle of elevation from below."))


@Fp.kind("recall", 1, [(62, 5), (55, 6), (71, 4)])
def _(a, w):
    h = w / math.tan(math.radians(a))
    pts = {"T": (0, h), "H": (0, 0), "B": (w, 0)}
    ok(an(pts["T"], pts["H"], pts["B"]), a)
    fig = geo_fig(pts, [seg("H", "T"), seg("H", "B"), seg("T", "B"), ang("H", "T", "B", right=True), ang("T", "H", "B", f"{a}°")], show="THB", height=150)
    return PT(f"$TH$ босоо цамхгийн $T$ оройгоос тэгш газар дээрх $B$ машиныг харав. $TB$ шулуун цамхгийн ханатай ${a}^\\circ$ өнцөг үүсгэнэ. $T$ цэгээс $B$-г доошоо харах өнцөг хэдэн градус вэ?", f"From the top $T$ of the vertical tower $TH$ a car is seen at $B$ on level ground. The line $TB$ makes an angle of ${a}^\\circ$ with the wall of the tower. How many degrees is the angle of depression of $B$ from $T$?",
              d(90 - a), [(d(a), "other-angle", ("Доошоо харах өнцгийг хананаас биш, хэвтээ шугамаас хэмжинэ.", "An angle of depression is measured from the horizontal, not from the wall.")), (d(180 - a), "arith", ("Хана ба хэвтээ шугамын хоорондох өнцөг $180^\\circ$ биш, $90^\\circ$.", "The angle between the wall and the horizontal is $90^\\circ$, not $180^\\circ$.")), (d(90 + a), "arith", ("Энд нэмэх биш, хасна. Доошоо харах өнцөг $90^\\circ$-аас бага.", "Subtract here, do not add. An angle of depression is less than $90^\\circ$."))],
              (f"$T$ цэгийн хэвтээ шугам босоо ханатай $90^\\circ$ үүсгэнэ. $90^\\circ - {a}^\\circ = {90-a}^\\circ$.", f"The horizontal through $T$ makes $90^\\circ$ with the vertical wall. $90^\\circ - {a}^\\circ = {90-a}^\\circ$."),
              ("$T$ цэгээр хэвтээ шугам татаарай.", "Draw the horizontal line through $T$."), [f"Eq(90-{a}, {90-a})", z(f"atan(1/tan(pi*{a}/180))*180/pi", 90 - a)], fig=fig)


@Fp.kind("find-the-mistake", 2, [(48, Q(3, 4)), (30, Q(5, 12)), (60, Q(12, 5))])
def _(h, t):
    r, bad = h / t, h * t
    sg_ = sp.sqrt(h * h + r * r)
    w = float(r)
    pts = {"T": (0, h), "H": (0, 0), "B": (w, 0), "K": (max(w * 0.8, h * 0.8), h)}
    ok(math.tan(math.radians(an(pts["T"], pts["K"], pts["B"]))), t)
    fig = geo_fig(pts, [seg("H", "T", h), seg("H", "B"), seg("T", "B"), seg("T", "K", dashed=True), ang("H", "T", "B", right=True), ang("T", "K", "B", "β")], show="THB", height=170)
    return PT(f"${h}$ м өндөр $TH$ хадны оройгоос $B$ завийг доошоо харах өнцөг $\\beta$, $~\\beta = {fr(t)}$. Батаа $HB = {h} \\cdot {fr(t)} = {D(bad)}$ м гэж бодсон нь буруу. $HB$ зайны зөв утгыг метрээр олоорой.", f"From the top of the cliff $TH$, which is ${h}$ m high, the angle of depression of the boat $B$ is $\\beta$ with $~\\beta = {fr(t)}$. Bataa works out $HB = {h} \\cdot {fr(t)} = {D(bad)}$ m, which is wrong. Find the correct distance $HB$ in meters.",
              n(r), [(m(bad), "swap-legs", ("Энэ нь алдаатай хариу өөрөө. $\\beta$ нь хана ба $TB$-ийн хоорондох өнцөг биш.", "That is the wrong answer itself. $\\beta$ is not the angle between the wall and $TB$.")), (n(sg_), "not-asked", ("Энэ нь $TB$, харааны шулууны урт.", "That is $TB$, the length of the line of sight.")), (n(h), "arith", (f"$HB = {h}$ байхын тулд $~\\beta = 1$ байх ёстой.", f"For $HB = {h}$ the tangent of $\\beta$ would have to be $1$."))],
              (f"$\\angle HBT = \\beta$, учир нь хэвтээ шугам газартай параллель. $~\\beta = \\frac{{{h}}}{{HB}}$, $HB = {h} : {fr(t)} = {r}$ м.", f"$\\angle HBT = \\beta$, because the horizontal is parallel to the ground. $~\\beta = \\frac{{{h}}}{{HB}}$, so $HB = {h} : {fr(t)} = {r}$ m."),
              ("$\\beta$ өнцгийг $B$ цэг рүү шилжүүлээрэй.", "Carry the angle $\\beta$ over to the point $B$."), [f"Eq({h}/{S_(t)}, {r})"], fig=fig)


@Fp.kind("modelling", 2, [(1040, 260, 15), (780, 156, 12), (1300, 260, 20)])
def _(h, k, r):
    t = tr("tan", 3, 0.052, 3)
    assert Q(h - k) / t == r * 1000
    return PT(f"Буухаар ойртож яваа онгоц хэвтээ шугамтай $3^\\circ$ өнцөг үүсгэн шулуунаар доошилно. $~3^\\circ \\approx 0.052$. Өндөр нь ${h}$ м-ээс ${k}$ м болтол онгоц хэвтээ чиглэлд хэдэн километр явах вэ?".replace(f"${h}$ м-ээс ${k}$ м болтол", f"${h}$ м байснаа ${k}$ м болтол буурах хооронд"), f"A plane coming in to land descends along a straight line at $3^\\circ$ to the horizontal. $~3^\\circ \\approx 0.052$. How many kilometers does it travel horizontally while its height drops from ${h}$ m to ${k}$ m?",
              n(r), [(m(Q(h) / t / 1000), "not-asked", ("Энэ нь газар хүртэлх бүтэн зай. Өндрийн зөвхөн буурсан хэсгийг авна.", "That is the whole distance down to the ground. Use only the drop in height.")), (n(r * 1000), "arith", ("Энэ нь метрээр. Километрт шилжүүлээрэй.", "That is in meters. Change it to kilometers.")), (m(Q(h - k) * t), "multiplied", ("Хэвтээ зай тангенсын хуваарьт байгаа тул хуваана.", "The horizontal distance is in the denominator of the tangent, so divide."))],
              (f"Өндөр ${h} - {k} = {h-k}$ м буурна. ${h-k} : 0.052 = {r}000$ м, өөрөөр хэлбэл ${r}$ км.".replace(f"{r}000", f"{r}\\,000"), f"The height drops by ${h} - {k} = {h-k}$ m. ${h-k} : 0.052 = {r}\\,000$ m, which is ${r}$ km."),
              ("Гурвалжны босоо катет нь өндрийн бууралт.", "The vertical leg of the triangle is the drop in height."), [f"Eq(({h}-{k})/Rational(52,1000), {r}*1000)"])


@Fp.kind("reverse", 2, [("0.5", "0.3", 40), ("0.6", "0.3", 54), ("0.7", "0.2", 27)])
def _(t1, t2, H):
    a, b = Q(t1), Q(t2)
    r = H / (a + b)
    x = float(r)
    pts = {"A": (0, x * float(b)), "K": (x, x * float(b)), "T": (x, H), "F": (x, 0), "G": (0, 0)}
    ok(math.tan(math.radians(an(pts["A"], pts["K"], pts["T"]))), a), ok(math.tan(math.radians(an(pts["A"], pts["K"], pts["F"]))), b)
    fig = geo_fig(pts, [seg("G", "A"), seg("G", "F"), seg("F", "T"), seg("A", "K", dashed=True), seg("A", "T"), seg("A", "F"), ang("A", "K", "T", "α"), ang("A", "F", "K", "β"), ang("K", "A", "T", right=True)], show="ATF", height=190)
    return PT(f"$FT$ барилга ${H}$ м өндөр. Түүнийг эсрэг талын барилгын $A$ цонхноос харав. $T$ оройг дээшээ харах өнцөг $\\alpha$, $F$ суурийг доошоо харах өнцөг $\\beta$, $~\\alpha = {t1}$, $~\\beta = {t2}$. Хоёр барилгын хоорондох зайг метрээр олоорой.", f"The building $FT$, which is ${H}$ m high, is seen from the window $A$ of the building opposite. The angle of elevation of the top $T$ is $\\alpha$ and the angle of depression of the foot $F$ is $\\beta$, with $~\\alpha = {t1}$ and $~\\beta = {t2}$. Find the distance between the buildings in meters.",
              n(r), [(n(H / (a - b)), "arith", ("Хоёр өнцөг хэвтээ шугамын хоёр талд байгаа тул хэсгүүдийг хасахгүй, нэмнэ.", "The angles lie on both sides of the horizontal, so the two pieces are added, not subtracted.")), (m(H * (a + b)), "multiplied", ("Зайг $x$ гэвэл өндөр нь $x$-ийг тангенсаар үржүүлсэн үржвэр. Буцаахдаа хуваана.", "If the distance is $x$, the heights are $x$ times the tangents. Going back, divide.")), (n(H * a / (a + b)), "not-asked", ("Энэ нь $A$ цонхны түвшнээс дээших хэсгийн өндөр.", "That is the height of the part above the level of the window $A$."))],
              (f"Зайг $x$ гэе. Цонхны түвшнээс дээш ${D(a)}x$, доош ${D(b)}x$. ${D(a)}x + {D(b)}x = {H}$, $x = {H} : {D(a+b)} = {r}$ м.", f"Let the distance be $x$. The building rises ${D(a)}x$ above the level of the window and goes ${D(b)}x$ below it. ${D(a)}x + {D(b)}x = {H}$, so $x = {H} : {D(a+b)} = {r}$ m."),
              ("Барилгын өндрийг $A$ цэгийн хэвтээ шугамаар хоёр хэсэгт хуваагаарай.", "Cut the height of the building in two with the horizontal line through $A$."), [f"Eq({S_(a)}*{r}+{S_(b)}*{r}, {H})"], fig=fig)


@Fp.kind("figure", 3, [("0.8", "0.5", 9), ("0.75", "0.5", 10), ("0.5", "0.4", 4)])
def _(t1, t2, dd):
    a, b = Q(t1), Q(t2)
    h = dd / (1 / b - 1 / a)
    x1, x2 = h / a, h / b
    pts = {"H": (0, 0), "T": (0, float(h)), "B": (float(x1), 0), "C": (float(x2), 0)}
    fig = geo_fig(pts, [seg("H", "T"), seg("H", "B"), seg("B", "C", dd), seg("T", "B"), seg("T", "C"), ang("H", "T", "B", right=True)], show="HTBC", height=170)
    return PT(f"$TH$ босоо шонгийн сүүдэр өдөр $HB$, оройхон $HC$ байв. Энэ хооронд сүүдэр ${dd}$ м уртассан. Нарны туяа газартай үүсгэх өнцгийн тангенс өдөр ${t1}$, оройхон ${t2}$ байжээ. Шонгийн өндрийг метрээр олоорой.", f"The shadow of the upright pole $TH$ was $HB$ in the afternoon and $HC$ towards evening. In that time it became ${dd}$ m longer. The tangent of the angle between the sun's rays and the ground was ${t1}$ in the afternoon and ${t2}$ towards evening. Find the height of the pole in meters.",
              n(h), [(m(dd * b), "one-part", (f"${dd}$ м бол бүтэн сүүдэр биш, зөвхөн уртассан хэсэг нь.", f"${dd}$ m is not the whole shadow, only the part it grew by.")), (m(dd * (a - b)), "arith", ("Тангенсуудын ялгавраар үржүүлж болохгүй. Сүүдэр бүрийг өндрөөр илэрхийлээрэй.", "You cannot multiply by the difference of the tangents. Write each shadow in terms of the height.")), (m(x2), "not-asked", ("Энэ нь оройхны сүүдрийн урт.", "That is the length of the shadow towards evening."))],
              (f"Өндрийг $h$ гэе. $HC = \\frac{{h}}{{{D(b)}}}$, $HB = \\frac{{h}}{{{D(a)}}}$. $\\frac{{h}}{{{D(b)}}} - \\frac{{h}}{{{D(a)}}} = {dd}$, эндээс $h = {h}$ м.", f"Let the height be $h$. $HC = \\frac{{h}}{{{D(b)}}}$ and $HB = \\frac{{h}}{{{D(a)}}}$. From $\\frac{{h}}{{{D(b)}}} - \\frac{{h}}{{{D(a)}}} = {dd}$ we get $h = {h}$ m."),
              ("Хоёр сүүдрийг шонгийн өндрөөр илэрхийлээд ялгаврыг нь бичээрэй.", "Write both shadows in terms of the height of the pole and take their difference."), [f"Eq({h}/{S_(b)}-{h}/{S_(a)}, {dd})"], fig=fig)


@Fp.kind("figure", 3, [("0.5", "0.2", 210), ("0.8", "0.5", 130), ("0.4", "0.25", 195)])
def _(t1, t2, D0):
    a, b = Q(t1), Q(t2)
    h = D0 / (1 / a + 1 / b)
    x = float(h / a)
    pts = {"A": (0, 0), "B": (D0, 0), "T": (x, float(h)), "H": (x, 0)}
    fig = geo_fig(pts, [seg("A", "B"), seg("A", "T"), seg("B", "T"), ang("A", "B", "T", "α"), ang("B", "T", "A", "β")], show="ABT", height=150)
    return PT(f"$A$, $B$ хоёр ажиглагч тэгш газар дээр хоорондоо ${D0}$ м зайтай зогсоно. $T$ дрон тэдний хооронд, $AB$ хэрчмийн яг дээр нисэж байна. Дроныг дээшээ харах өнцөг $A$ цэгээс $\\alpha$, $B$ цэгээс $\\beta$, $~\\alpha = {t1}$, $~\\beta = {t2}$. Дрон хэдэн метр өндөрт байна вэ?", f"Two observers $A$ and $B$ stand ${D0}$ m apart on level ground. A drone $T$ flies between them, straight above the segment $AB$. Its angle of elevation is $\\alpha$ from $A$ and $\\beta$ from $B$, with $~\\alpha = {t1}$ and $~\\beta = {t2}$. How many meters above the ground is the drone?",
              n(h), [(m(D0 * (a + b)), "arith", ("Өндрүүдийг биш, хэвтээ хоёр хэсгийг нэмнэ.", "It is the two horizontal pieces that add up, not the heights.")), (n(D0 / (1 / b - 1 / a)), "arith", ("Дрон хоёр ажиглагчийн хооронд байгаа тул хэсгүүдийг хасахгүй, нэмнэ.", "The drone is between the observers, so the two pieces are added, not subtracted.")), (n(h / a), "not-asked", ("Энэ нь $A$ цэгээс дроны доорх цэг хүртэлх зай.", "That is the distance from $A$ to the point below the drone.")), (m(D0 * a), "one-part", ("$A$ ажиглагчаас дроны доорх цэг хүртэл бүтэн $AB$ зай биш.", "The distance from $A$ to the point below the drone is not the whole of $AB$."))],
              (f"Өндрийг $h$ гэе. $AB = \\frac{{h}}{{{D(a)}}} + \\frac{{h}}{{{D(b)}}} = {D(1/a)}h + {D(1/b)}h = {D(1/a+1/b)}h$. ${D(1/a+1/b)}h = {D0}$, $h = {h}$ м.", f"Let the height be $h$. $AB = \\frac{{h}}{{{D(a)}}} + \\frac{{h}}{{{D(b)}}} = {D(1/a)}h + {D(1/b)}h = {D(1/a+1/b)}h$. From ${D(1/a+1/b)}h = {D0}$ we get $h = {h}$ m."),
              ("Дронаас газар руу босоо шугам буулгаад хоёр хэвтээ хэсгийг $h$-ээр илэрхийлээрэй.", "Drop a vertical line from the drone and write the two horizontal pieces in terms of $h$."), [f"Eq({h}/{S_(a)}+{h}/{S_(b)}, {D0})"], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Хоёр, гурван гурвалжин", "Two and three triangles"),
         ("Нэг гурвалжнаас олсон урт дараагийн гурвалжинд өгөгдөл болно.", "A length found in one triangle becomes a given in the next."),
         ("Урт дамжуулах, нийтлэг катет, параллель шулуун ашиглан олон гурвалжинтай бодлого бодох.", "Solve problems with several triangles by carrying lengths, sharing a leg and using parallel lines."),
         ("Өнцөг бүрийг аль тэгш өнцөгт гурвалжинд байгаагаар нь ялгаж, нийтлэг хэрчмийг хайгаарай.", "Sort the angles by the right triangle they belong to and look for the segment the triangles share."))


@G.kind("multi-step", 2, [(130, Q(5, 13), 100, Q(3, 5)), (170, Q(8, 17), 50, Q(3, 5)), (65, Q(3, 5), 52, Q(5, 13))])
def _(l1, s1, l2, s2):
    v1, v2 = l1 * s1, l2 * s2
    h1, h2 = sp.sqrt(l1 ** 2 - v1 ** 2), sp.sqrt(l2 ** 2 - v2 ** 2)
    r = Q(v1 + v2, h1 + h2)
    pts = {"A": (0, 0), "B": (h1, v1), "C": (h1 + h2, v1 + v2), "H": (h1 + h2, 0), "K": (h1, 0), "M": (h1 + h2, v1)}
    pts = {k: (float(x), float(y)) for k, (x, y) in pts.items()}
    fig = geo_fig(pts, [seg("A", "B", l1), seg("B", "C", l2), seg("A", "H"), seg("H", "C", dashed=True), seg("B", "M", dashed=True), ang("H", "A", "C", right=True), ang("A", "H", "B", "α"), ang("B", "M", "C", "β")], show="ABC", height=160)
    return PT(f"Уулын жим $A$ цэгээс $B$ хүртэл ${l1}$ м, $B$ цэгээс $C$ хүртэл ${l2}$ м үргэлжлэнэ. Эхний хэсэг хэвтээ шугамтай $\\alpha$, хоёр дахь нь $\\beta$ өнцөг үүсгэнэ. $\\sin\\alpha = {fr(s1)}$, $\\sin\\beta = {fr(s2)}$. $A$ цэгээс $C$ цэгийг дээшээ харах өнцгийн тангенсыг бутархайгаар олоорой.", f"A mountain path runs ${l1}$ m from $A$ to $B$ and then ${l2}$ m from $B$ to $C$. The first part makes an angle $\\alpha$ with the horizontal and the second part an angle $\\beta$. $\\sin\\alpha = {fr(s1)}$ and $\\sin\\beta = {fr(s2)}$. Find the tangent of the angle of elevation of $C$ from $A$ as a fraction.",
              n(r), [(n(Q(v1 + v2, l1 + l2)), "arith", ("Нийт өндрийг замын уртад хуваажээ. Тангенсын хуваарьт хэвтээ зай орно.", "The total rise was divided by the length of the path. The tangent needs the horizontal distance.")), (n(Q(v1, h1) + Q(v2, h2)), "arith", ("Хоёр өнцгийн тангенсыг нэмж болохгүй. Өндөр, хэвтээ уртыг тус тусад нь нэмнэ.", "The two tangents cannot be added. Add the rises and the horizontal lengths separately.")), (n((Q(v1, h1) + Q(v2, h2)) / 2), "arith", ("Тангенсуудын дундаж биш. Хэсгүүдийн хэвтээ урт өөр өөр.", "It is not the mean of the tangents. The parts have different horizontal lengths."))],
              (f"Өндрийн өсөлт ${l1} \\cdot {fr(s1)} = {v1}$, ${l2} \\cdot {fr(s2)} = {v2}$. Хэвтээ урт $\\sqrt{{{l1}^2 - {v1}^2}} = {h1}$, $\\sqrt{{{l2}^2 - {v2}^2}} = {h2}$. Тангенс $\\frac{{{v1} + {v2}}}{{{h1} + {h2}}} = {fr(r)}$.", f"The rises are ${l1} \\cdot {fr(s1)} = {v1}$ and ${l2} \\cdot {fr(s2)} = {v2}$. The horizontal lengths are $\\sqrt{{{l1}^2 - {v1}^2}} = {h1}$ and $\\sqrt{{{l2}^2 - {v2}^2}} = {h2}$. The tangent is $\\frac{{{v1} + {v2}}}{{{h1} + {h2}}} = {fr(r)}$."),
              ("Хэсэг бүрийн босоо ба хэвтээ катетыг олоорой.", "Find the vertical and the horizontal leg of each part."), [z(f"({l1}*{S_(s1)}+{l2}*{S_(s2)})/({l1}*sqrt(1-{S_(s1)}**2)+{l2}*sqrt(1-{S_(s2)}**2))", S_(r))], fig=fig)


@G.kind("figure", 2, [(125, Q(3, 5)), (125, Q(4, 5)), (169, Q(5, 13))])
def _(c, s):
    co = sp.sqrt(1 - s * s)
    AC, BC = c * co, c * s
    CH = AC * s
    HK = CH * s
    f = float
    pts = {"A": (0, 0), "B": (c, 0), "C": (f(AC * co), f(CH)), "H": (f(AC * co), 0)}
    pts["K"] = foot(pts["H"], pts["B"], pts["C"])
    ok(dist(pts["H"], pts["K"]), HK)
    fig = geo_fig(pts, [seg("A", "H"), seg("H", "B"), seg("B", "C"), seg("C", "A"), seg("C", "H"), seg("H", "K"), ang("C", "A", "B", right=True), ang("H", "A", "C", right=True), ang("K", "H", "B", right=True)], show="ABCHK", height=180)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $AB = {c}$, $\\sin A = {fr(s)}$. $CH$ нь $AB$ талд, $HK$ нь $BC$ талд буулгасан перпендикуляр. $HK$-ийн уртыг {'' if HK.q == 1 else 'бутархайгаар '}олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $AB = {c}$ and $\\sin A = {fr(s)}$. $CH$ is perpendicular to $AB$ and $HK$ is perpendicular to $BC$. Find the length of $HK${'' if HK.q == 1 else ' as a fraction'}.",
              n(HK), [(n(CH), "not-asked", ("Энэ нь $CH$. Нэг гурвалжин үлдсэн.", "That is $CH$. One triangle is left.")), (n(BC * s), "not-asked", ("Энэ нь $BH$, учир нь $\\angle BCH = \\angle A$.", "That is $BH$, because $\\angle BCH = \\angle A$.")), (n(CH * co), "swap-legs", ("Энэ нь $CK$. $HK$ нь $\\angle HCK$ өнцгийн эсрэг оршино.", "That is $CK$. The leg $HK$ is opposite $\\angle HCK$."))],
              (f"$\\cos A = {fr(co)}$. $AC = {c} \\cdot {fr(co)} = {AC}$, $CH = {AC} \\cdot {fr(s)} = {CH}$. $\\angle HCK = 90^\\circ - \\angle B = \\angle A$ тул $HK = {CH} \\cdot {fr(s)} = {fr(HK)}$.", f"$\\cos A = {fr(co)}$. $AC = {c} \\cdot {fr(co)} = {AC}$ and $CH = {AC} \\cdot {fr(s)} = {CH}$. $\\angle HCK = 90^\\circ - \\angle B = \\angle A$, so $HK = {CH} \\cdot {fr(s)} = {fr(HK)}$."),
              ("$\\angle A$-тай тэнцүү өнцгийг $C$ орой дээр хайгаарай.", "Look at the vertex $C$ for an angle equal to $\\angle A$."), [z(f"{c}*sqrt(1-{S_(s)}**2)*{S_(s)}**2", S_(HK))], fig=fig)


@G.kind("figure", 3, [(10, 5, Q(3, 5)), (20, 15, Q(7, 25)), (26, 13, Q(5, 13))])
def _(a, b, s):
    c = sp.sqrt(1 - s * s)
    th = math.degrees(math.asin(float(s)))
    A_, B_ = (0, 0), pol((0, 0), a, th)
    D_ = pol((0, 0), b, th + 90)
    C_ = (B_[0] + D_[0], B_[1] + D_[1])
    r = a * s + b * c
    ok(C_[1], r)
    w = max(B_[0], C_[0]) + 0.1 * a
    pts = {"A": A_, "B": B_, "C": C_, "D": D_, "P": (D_[0] - 0.1 * a, 0), "Q": (w, 0), "H": (C_[0], 0)}
    fig = geo_fig(pts, [seg("P", "Q"), seg("A", "B", a), seg("B", "C", b), seg("C", "D"), seg("D", "A"), seg("C", "H", dashed=True), ang("H", "C", "P", right=True), ang("A", "Q", "B", "θ")], show="ABCDH", height=190)
    cd = float(C_[0])
    return PT(f"$ABCD$ тэгш өнцөгт хайрцгийг $A$ ирмэг дээр нь тулгаж хазайлгав. $AB = {a}$, $BC = {b}$, $AB$ тал газартай $\\theta$ өнцөг үүсгэнэ, $\\sin\\theta = {fr(s)}$. $C$ орой газраас ямар өндөрт байна вэ ($CH$)?".replace("$A$ ирмэг дээр нь", "$A$ булан дээр нь"), f"The rectangular box $ABCD$ is tilted on its corner $A$. $AB = {a}$, $BC = {b}$ and the side $AB$ makes an angle $\\theta$ with the ground, where $\\sin\\theta = {fr(s)}$. How high above the ground is the corner $C$ ($CH$)?",
              n(r), [(n(a * s), "one-part", ("Энэ нь $B$ оройн өндөр. $B$-ээс $C$ хүртэл өндөр нэмэгдэнэ.", "That is the height of the corner $B$. From $B$ to $C$ the height still grows.")), (n(b * c), "one-part", ("Энэ нь $B$ ба $C$ оройн өндрийн ялгавар. $B$-ийн өндрийг нэмнэ.", "That is how much higher $C$ is than $B$. Add the height of $B$.")), (n(a * c + b * s), "swap-legs", ("Синус, косинусыг сольжээ. $AB$ газартай $\\theta$, $BC$ босоо шугамтай $\\theta$ өнцөг үүсгэнэ.", "Sine and cosine are swapped. $AB$ makes the angle $\\theta$ with the ground and $BC$ makes it with the vertical."))],
              (f"$B$ оройн өндөр ${a} \\cdot {fr(s)} = {fr(a*s)}$. $BC \\perp AB$ тул $BC$ босоо шугамтай $\\theta$ өнцөг үүсгэнэ, өндөр ${b} \\cdot {fr(c)} = {fr(b*c)}$ нэмэгдэнэ. $CH = {fr(a*s)} + {fr(b*c)} = {fr(r)}$.", f"The height of $B$ is ${a} \\cdot {fr(s)} = {fr(a*s)}$. Since $BC \\perp AB$, $BC$ makes the angle $\\theta$ with the vertical, which adds ${b} \\cdot {fr(c)} = {fr(b*c)}$. $CH = {fr(a*s)} + {fr(b*c)} = {fr(r)}$."),
              ("Эхлээд $B$ оройн өндрийг, дараа нь $C$ хүртэлх нэмэлт өндрийг олоорой.", "Find the height of $B$ first, then the extra height up to $C$."), [z(f"{a}*{S_(s)}+{b}*sqrt(1-{S_(s)}**2)", S_(r))], fig=fig)


@G.kind("multi-step", 3, [(20, Q(3, 4)), (24, Q(5, 12)), (30, Q(8, 15))])
def _(l, t):
    s = t / sp.sqrt(1 + t * t)
    r_ = l * t
    PO = sp.sqrt(l * l + r_ * r_)
    r = 2 * l * s
    th = math.degrees(math.atan(float(t)))
    pts = {"P": (0, 0), "O": (float(PO), 0), "A": pol((0, 0), l, th), "B": pol((0, 0), l, -th)}
    ok(an(pts["A"], pts["P"], pts["O"]), 90)
    fig = geo_fig(pts, [circle("O", r_), seg("P", "A", l), seg("P", "B"), seg("P", "O"), seg("A", "B", color="accent"), seg("O", "A"), seg("O", "B")], show="PAOB", height=200)
    return PT(f"$P$ цэгээс $O$ төвтэй тойрогт $PA$, $PB$ шүргэгч татав. $PA = {l}$, $~\\angle APO = {fr(t)}$. $AB$ хөвчийн уртыг {'' if r.q == 1 else 'бутархайгаар '}олоорой.", f"$PA$ and $PB$ are the tangents from the point $P$ to a circle with center $O$. $PA = {l}$ and $~\\angle APO = {fr(t)}$. Find the length of the chord $AB${'' if r.q == 1 else ' as a fraction'}.",
              n(r), [(n(r / 2), "one-part", ("Энэ нь хөвчийн хагас. $PO$ хөвчийг таллана.", "That is half of the chord. $PO$ cuts the chord in half.")), (n(2 * r_), "other-ratio", ("Энэ нь диаметр. $AB$ хөвч төвийг дайрахгүй.", "That is the diameter. The chord $AB$ does not pass through the center.")), (n(r_), "not-asked", ("Энэ нь радиус $OA$.", "That is the radius $OA$."))],
              (f"$OA \\perp PA$ тул $OA = {l} \\cdot {fr(t)} = {r_}$, $PO = \\sqrt{{{l}^2 + {r_}^2}} = {PO}$, $\\sin\\angle APO = {fr(s)}$. $PO$ нь $AB$ хөвчид перпендикуляр бөгөөд түүнийг таллах тул $AB = 2 \\cdot {l} \\cdot {fr(s)} = {fr(r)}$.", f"$OA \\perp PA$, so $OA = {l} \\cdot {fr(t)} = {r_}$, $PO = \\sqrt{{{l}^2 + {r_}^2}} = {PO}$ and $\\sin\\angle APO = {fr(s)}$. $PO$ is perpendicular to the chord $AB$ and halves it, so $AB = 2 \\cdot {l} \\cdot {fr(s)} = {fr(r)}$."),
              ("$OA \\perp PA$ ба $AB \\perp PO$. Ижил өнцөгтэй хоёр гурвалжин хайгаарай.", "$OA \\perp PA$ and $AB \\perp PO$. Look for two right triangles with the same angle."), [z(f"2*{l}*sin(atan({S_(t)}))", S_(r))], fig=fig)


@G.kind("modelling", 3, [(52, Q(5, 13), Q(3, 4)), (50, Q(7, 25), Q(2, 3)), (85, Q(8, 17), Q(4, 5))])
def _(l, s, t):
    v = l * s
    h = sp.sqrt(l * l - v * v)
    r = h * t - v
    f = float
    pts = {"A": (0, 0), "B": (f(h), f(v)), "T": (f(h), f(h * t)), "H": (f(h), 0)}
    fig = geo_fig(pts, [seg("A", "H", dashed=True), seg("A", "B", l), seg("B", "T"), seg("A", "T"), ang("A", "H", "B", "α")], show="ABT", height=190)
    return PT(f"Энгэрийн доод $A$ цэгээс налуугаар дээш ${l}$ м зайд $B$ цэгт $BT$ мод босоо ургажээ. Энгэр хэвтээ шугамтай $\\alpha$ өнцөг үүсгэнэ, $\\sin\\alpha = {fr(s)}$. $A$ цэгээс модны $T$ оройг дээшээ харах өнцгийн тангенс ${fr(t)}$. Модны өндрийг метрээр олоорой.", f"A vertical tree $BT$ grows at $B$, ${l}$ m up a slope from its lowest point $A$. The slope makes an angle $\\alpha$ with the horizontal, where $\\sin\\alpha = {fr(s)}$. The tangent of the angle of elevation of the top $T$ from $A$ is ${fr(t)}$. Find the height of the tree in meters.",
              n(r), [(n(h * t), "not-asked", ("Энэ нь $T$ орой $A$ цэгээс хэдэн метр дээр байгаа нь. Модны ёроолын өндрийг хасна.", "That is how far $T$ is above the level of $A$. Subtract the height of the foot of the tree.")), (n(l * t - v), "arith", ("Налуугийн уртыг хэвтээ зай гэж авчээ. Хэвтээ катетыг олоорой.", "The length of the slope was used as the horizontal distance. Find the horizontal leg.")), (n(v), "not-asked", ("Энэ нь модны ёроол $A$ цэгээс хэдэн метр дээр байгаа нь.", "That is how far the foot of the tree is above the level of $A$."))],
              (f"$B$ цэг $A$-аас ${l} \\cdot {fr(s)} = {v}$ м өндөрт, хэвтээ зай $\\sqrt{{{l}^2 - {v}^2}} = {h}$ м. $T$ цэг ${h} \\cdot {fr(t)} = {h*t}$ м өндөрт. Мод ${h*t} - {v} = {r}$ м.", f"$B$ is ${l} \\cdot {fr(s)} = {v}$ m above $A$, and the horizontal distance is $\\sqrt{{{l}^2 - {v}^2}} = {h}$ m. $T$ is ${h} \\cdot {fr(t)} = {h*t}$ m above $A$. The tree is ${h*t} - {v} = {r}$ m high."),
              ("$TB$-г $A$ цэгийн хэвтээ шугам хүртэл доош үргэлжлүүлээрэй.", "Extend $TB$ down to the horizontal through $A$."), [z(f"{l}*sqrt(1-{S_(s)}**2)*{S_(t)}-{l}*{S_(s)}", r), f"{r} > 0"], fig=fig)


@G.kind("figure", 3, [(12, Q(4, 5), Q(3, 5)), (6, Q(2, 5), Q(3, 4)), (20, Q(1, 3), Q(4, 5))])
def _(h, t1, t2):
    b, dd = h / t1, h / t2
    c = sp.sqrt(b * b + dd * dd)
    r = Q(h, c)
    f = lambda x, y, z_=0: (float(x) + 0.42 * float(y), 0.34 * float(y) + float(z_))
    k = 1
    pts = {"A": f(0, 0), "B": f(b, 0), "D": f(0, dd), "C": f(b, dd), "T": f(0, 0, h)}
    fig = geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "T", h), seg("T", "B"), seg("T", "D"), seg("T", "C", dashed=True), seg("A", "C", dashed=True)], show="ABCDT", height=190)
    return PT(f"$ABCD$ тэгш өнцөгт талбайн $A$ буланд ${h}$ м өндөр $AT$ шон босоо зогсоно. $T$ оройг дээшээ харах өнцгийн тангенс $B$ булангаас ${fr(t1)}$, $D$ булангаас ${fr(t2)}$. $C$ булангаас харахад энэ тангенс хэд болох вэ? Бутархайгаар бичээрэй.", f"A vertical mast $AT$, ${h}$ m high, stands at the corner $A$ of a rectangular level field $ABCD$. The tangent of the angle of elevation of $T$ is ${fr(t1)}$ from the corner $B$ and ${fr(t2)}$ from the corner $D$. What is this tangent from the corner $C$? Write a fraction.",
              n(r), [(n(Q(h, b + dd)), "arith", ("$AC$ диагоналийг $AB + AD$ гэж авчээ. Пифагорын теоремоор олно.", "The diagonal $AC$ was taken as $AB + AD$. Use the Pythagorean theorem.")), (n(t1 + t2), "arith", ("Тангенсуудыг нэмж болохгүй. $C$ булан хамгийн хол тул тангенс нь хамгийн бага.", "The tangents cannot be added. $C$ is the farthest corner, so its tangent is the smallest.")), (n((t1 + t2) / 2), "arith", ("Тангенсуудын дундаж биш. Шонгоос $C$ булан хүртэлх зай $B$, $D$ хүртэлх зайнаас их.", "It is not the mean of the tangents. $C$ is farther from the mast than both $B$ and $D$."))],
              (f"$AB = {h} : {fr(t1)} = {b}$, $AD = {h} : {fr(t2)} = {dd}$. $AC = \\sqrt{{{b}^2 + {dd}^2}} = {c}$. Тангенс $\\frac{{{h}}}{{{c}}}{'' if r.q == c else ' = ' + fr(r)}$.", f"$AB = {h} : {fr(t1)} = {b}$ and $AD = {h} : {fr(t2)} = {dd}$. $AC = \\sqrt{{{b}^2 + {dd}^2}} = {c}$. The tangent is $\\frac{{{h}}}{{{c}}}{'' if r.q == c else ' = ' + fr(r)}$."),
              ("$TAB$, $TAD$, $TAC$ гурвалжин бүрд $A$ өнцөг тэгш.", "The angle at $A$ is right in each of the triangles $TAB$, $TAD$ and $TAC$."), [z(f"{h}/sqrt(({h}/{S_(t1)})**2+({h}/{S_(t2)})**2)", S_(r))], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Загвар, алдаа, шийдвэр", "Models, mistakes and decisions"),
         ("Нөхцөлийг өнцөг, харьцаагаар бичээд хариу бодит байдалд нийцэж байгааг шалгаарай.", "Write the condition with an angle or a ratio, and check that the answer makes sense in the story."),
         ("Бодит нөхцөлийг тригонометрийн загвар болгож, хэмжилтийн алдаа, хязгаарыг тооцох.", "Turn a real condition into a trigonometric model and allow for limits and errors of measurement."),
         ("Зургаа зурж, мэдэгдэх хэмжээг тавиад, дээд ба доод хязгаарыг тус тусад нь бодно.", "Draw the figure, mark what is known, and work out the upper and the lower limit separately."))


@H.kind("modelling", 1, [("0.5", 4), ("0.6", 6), ("0.4", 3)])
def _(h, x):
    h = Q(h)
    r = 12 * h - x
    fig = geo_fig({"A": (0, 0), "H": (x, 0), "B": (x, float(h))}, [seg("A", "H", f"{x} м"), seg("H", "B", f"{D(h)} м"), seg("A", "B")], height=80)
    en = geo_fig({"A": (0, 0), "H": (x, 0), "B": (x, float(h))}, [seg("A", "H", f"{x} m"), seg("H", "B", f"{D(h)} m"), seg("A", "B")], height=80)
    return PT(f"Тэргэнцрийн налуу замын хэвтээ шугамтай үүсгэх өнцгийн тангенс $\\frac{{1}}{{12}}$-ээс ихгүй байх ёстой. Зурагт үзүүлсэн зам энэ шаардлагыг хангахгүй. Өндрийг нь хэвээр үлдээж шаардлага хангахын тулд хэвтээ уртыг дор хаяж хэдэн метрээр уртасгах вэ?", f"For a wheelchair ramp the tangent of the angle with the horizontal must be at most $\\frac{{1}}{{12}}$. The ramp in the figure does not meet this rule. The height must stay the same. By at least how many meters must the horizontal length be increased to meet the rule?",
              m(r), [(m(12 * h), "not-asked", ("Энэ нь шаардагдах нийт хэвтээ урт. Байгаа уртыг хасна.", "That is the whole horizontal length needed. Subtract the length there is now.")), (m(x / h), "arith", ("Энэ нь одоогийн хэвтээ урт ба өндрийн харьцаа. Метрээр хэмжсэн урт биш.", "That is the ratio of the present horizontal length to the height, not a length in meters.")), (m(12 * h + x), "arith", ("Байгаа уртыг нэмэх биш, хасна.", "Subtract the present length in place of adding it."))],
              (f"Нийт хэвтээ урт $x$ бол $\\frac{{{D(h)}}}{{x}} \\le \\frac{{1}}{{12}}$, эндээс $x \\ge 12 \\cdot {D(h)} = {D(12*h)}$ м. ${D(12*h)} - {x} = {D(r)}$ м уртасгана.", f"If the whole horizontal length is $x$, then $\\frac{{{D(h)}}}{{x}} \\le \\frac{{1}}{{12}}$, so $x \\ge 12 \\cdot {D(h)} = {D(12*h)}$ m. The increase is ${D(12*h)} - {x} = {D(r)}$ m."),
              ("Тангенс яг $\\frac{1}{12}$ байх хэвтээ уртыг олоорой.", "Find the horizontal length for which the tangent is exactly $\\frac{1}{12}$."), [f"Eq({S_(h)}/({x}+{S_(r)}), Rational(1,12))"], fig=(fig, en))


@H.kind("modelling", 2, [(3, "0.6", Q(5, 12), "1.5"), ("3.3", "0.9", Q(7, 24), "1.4"), ("2.95", "0.7", Q(8, 15), "1.6")])
def _(R_, r0, t, w):
    R_, r0, w = Q(R_), Q(r0), Q(w)
    x = R_ - r0
    y = x * t
    l = sp.sqrt(x * x + y * y)
    f = float
    pts = {"A": (-f(R_), 0), "B": (f(R_), 0), "C": (f(R_), f(w)), "D": (-f(R_), f(w)), "E": (-f(r0), f(w + y)), "F": (f(r0), f(w + y)), "K": (0, f(w)), "M": (0, f(w + y))}
    fig = geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("A", "D"), seg("D", "E"), seg("E", "F"), seg("F", "C"), seg("D", "C", dashed=True), ang("D", "C", "E", "α")], show="CDEF", height=160)
    return PT(f"Гэрийн дугуй ханын радиус ${D(R_)}$ м, тооны радиус ${D(r0)}$ м. Зурагт гэрийн босоо огтлолыг үзүүлэв: $DE$ нь унь, $EF$ нь тооно. Унь хэвтээ шугамтай $\\alpha$ өнцөг үүсгэнэ, $~\\alpha = {fr(t)}$. Унины $DE$ хэсгийн уртыг метрээр олоорой.".replace("тооны радиус", "тоононы радиус"), f"The round wall of a ger has radius ${D(R_)}$ m and its roof ring has radius ${D(r0)}$ m. The figure shows a vertical section of the ger: $DE$ is a roof pole and $EF$ is the ring. The pole makes an angle $\\alpha$ with the horizontal, where $~\\alpha = {fr(t)}$. Find the length of $DE$ in meters.",
              m(l), [(m(y), "not-asked", ("Энэ нь тооно ханын дээд ирмэгээс хэдэн метр өндөрт байгаа нь.", "That is how far the ring is above the top of the wall.")), (m(x), "not-asked", ("Энэ нь унины хэвтээ проекц. Унь өөрөө түүнээс урт.", "That is the horizontal leg. The pole itself is longer.")), (n(R_ * l / x) if (R_ * l / x).q > 40 else m(R_ * l / x), "arith", ("Тоононы радиусыг хасаагүй байна. Унь гэрийн төвд хүрдэггүй.", "The radius of the ring was not subtracted. The pole does not reach the center of the ger."))],
              (f"Хэвтээ катет ${D(R_)} - {D(r0)} = {D(x)}$, босоо катет ${D(x)} \\cdot {fr(t)} = {D(y)}$. $DE = \\sqrt{{{D(x)}^2 + {D(y)}^2}} = {D(l)}$ м.", f"The horizontal leg is ${D(R_)} - {D(r0)} = {D(x)}$ and the vertical leg is ${D(x)} \\cdot {fr(t)} = {D(y)}$. $DE = \\sqrt{{{D(x)}^2 + {D(y)}^2}} = {D(l)}$ m."),
              ("Унины хэвтээ катет нь хоёр радиусын ялгавар.", "The horizontal leg under the pole is the difference of the two radii."), [z(f"({S_(R_)}-{S_(r0)})/cos(atan({S_(t)}))", S_(l))], fig=fig)


@H.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    g, rows, bad, fix, chk = LN[i]
    body = [[str(k + 1), f"${x}$"] for k, x in enumerate(rows)]
    fb = lambda k: ("line-true", WHY["line-true"]) if k + 1 < bad else ("line-after", WHY["line-after"])
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, {g[0]} Сурагч ингэж бодов. Анхны алдаатай мөрийн дугаарыг бичээрэй.{table(['Мөр', 'Бодолт'], body)}", f"In triangle $ABC$, $\\angle C = 90^\\circ$, {g[1]} A student wrote this solution. Write the number of the first wrong line.{table(['Line', 'Working'], body)}",
              f"${bad}$", [(f"${k+1}$", fb(k)[0], EXTRA.get((i, k + 1), fb(k)[1])) for k in range(4) if k + 1 != bad], fix,
              ("Мөр бүрийг өмнөх мөр нь зөв гэж үзээд шалгаарай.", "Check each line as if the one before it were right."), chk)


LN = [(("$BC = 15$, $\\sin A = \\frac{3}{5}$. $AC$-г олох ёстой.", "$BC = 15$ and $\\sin A = \\frac{3}{5}$. The task is to find $AC$."),
       ["\\sin A = \\frac{BC}{AB}", "AB = 15 : \\frac{3}{5} = 25", "\\cos A = 1 - \\frac{3}{5} = \\frac{2}{5}", "AC = 25 \\cdot \\frac{2}{5} = 10"], 3,
       ("$\\sin A + \\cos A$ нийлбэр $1$ биш. $AC = \\sqrt{25^2 - 15^2} = 20$, $\\cos A = \\frac{4}{5}$.", "$\\sin A + \\cos A$ is not $1$. $AC = \\sqrt{25^2 - 15^2} = 20$ and $\\cos A = \\frac{4}{5}$."), ["Eq(15/Rational(3,5), 25)", "Abs(sqrt(1-Rational(9,25))-Rational(2,5)) > 0"]),
      (("$AC = 24$, $\\cos A = \\frac{4}{5}$. $BC$-г олох ёстой.", "$AC = 24$ and $\\cos A = \\frac{4}{5}$. The task is to find $BC$."),
       ["\\cos A = \\frac{AC}{AB}", "AB = 24 \\cdot \\frac{4}{5} = 19.2", "\\sin A = \\frac{3}{5}", "BC = 19.2 \\cdot \\frac{3}{5} = 11.52"], 2,
       ("$AB$ хуваарьт байгаа тул $AB = 24 : \\frac{4}{5} = 30$. Гипотенуз катетаас богино байж болохгүй. $BC = 18$.", "$AB$ is in the denominator, so $AB = 24 : \\frac{4}{5} = 30$. The hypotenuse cannot be shorter than a leg. $BC = 18$."), ["Eq(24/Rational(4,5), 30)", "24*Rational(4,5) < 24"]),
      (("$BC = 36$, $~A = \\frac{12}{5}$. $AB$-г олох ёстой.", "$BC = 36$ and $~A = \\frac{12}{5}$. The task is to find $AB$."),
       ["~A = \\frac{AC}{BC}", "AC = 36 \\cdot \\frac{12}{5} = 86.4", "AB^2 = 36^2 + 86.4^2", "AB = 93.6"], 1,
       ("$A$ өнцгийн эсрэг $BC$ оршино: $~A = \\frac{BC}{AC}$. $AC = 36 : \\frac{12}{5} = 15$, $AB = 39$.", "$BC$ is opposite the angle $A$: $~A = \\frac{BC}{AC}$. So $AC = 36 : \\frac{12}{5} = 15$ and $AB = 39$."), ["Eq(sqrt(36**2+(36/Rational(12,5))**2), 39)", "Eq(36**2+Rational(864,10)**2, Rational(936,10)**2)"])]
EXTRA = {(1, 3): ("Энэ мөр өөрөө үнэн: $\\cos A = \\frac{4}{5}$ бол $\\sin A = \\frac{3}{5}$.", "This line is true in itself: if $\\cos A = \\frac{4}{5}$, then $\\sin A = \\frac{3}{5}$."),
         (2, 3): ("Пифагорын теоремыг зөв бичсэн. Харин $86.4$ гэсэн утга өмнөх алдаанаас үүссэн.", "The Pythagorean theorem is written correctly. But the value $86.4$ comes from an earlier mistake.")}


@H.kind("compare", 3, [(1000, Q(3, 5), Q(8, 17), "α"), (1020, Q(8, 17), Q(3, 5), "α"), (1560, Q(5, 13), Q(3, 5), "α")])
def _(l, s1, s2, _u):
    h = l * s1
    x1 = sp.sqrt(l * l - h * h)
    l2 = h / s2
    x2 = sp.sqrt(l2 * l2 - h * h)
    r = l + l2 - x1 - x2
    f = float
    pts = {"A": (0, 0), "B": (f(x1 + x2), 0), "C": (f(x1), f(h)), "H": (f(x1), 0)}
    fig = geo_fig(pts, [seg("A", "B", dashed=True), seg("A", "C", l), seg("C", "B"), ang("A", "B", "C", "α"), ang("B", "C", "A", "β")], show="ABC", height=160)
    return PT(f"Уул давсан явган зам $A$-аас $C$ давааг дайраад $B$-д хүрнэ. $AC = {l}$ м, $\\sin\\alpha = {fr(s1)}$, $\\sin\\beta = {fr(s2)}$. $AB$ хэвтээ шулуунаар хонгил ухвал $A$-аас $B$ хүрэх зам хэдэн метрээр богиносох вэ?", f"A footpath over a mountain goes from $A$ through the pass $C$ to $B$. $AC = {l}$ m, $\\sin\\alpha = {fr(s1)}$ and $\\sin\\beta = {fr(s2)}$. If a tunnel is dug along the horizontal line $AB$, by how many meters does the way from $A$ to $B$ become shorter?",
              n(r), [(n(x1 + x2), "not-asked", ("Энэ нь хонгилын урт. Давааны замаас хэдээр богино болохыг асуусан.", "That is the length of the tunnel. The question is how much shorter it is than the path.")), (n(l + l2), "not-asked", ("Энэ нь давааны замын урт. Үүнээс хонгилын уртыг хасна.", "That is the length of the path over the pass. Subtract the tunnel.")), (n(l - x1), "one-part", ("Зөвхөн $AC$ хэсгийн хэмнэлт. $CB$ хэсгийг бас тооцно.", "That is the saving on the part $AC$ only. The part $CB$ counts as well."))],
              (f"$CH$ өндөр ${l} \\cdot {fr(s1)} = {h}$. $AH = \\sqrt{{{l}^2 - {h}^2}} = {x1}$, $CB = {h} : {fr(s2)} = {l2}$, $HB = \\sqrt{{{l2}^2 - {h}^2}} = {x2}$. $({l} + {l2}) - ({x1} + {x2}) = {r}$ м.", f"The altitude $CH$ is ${l} \\cdot {fr(s1)} = {h}$. $AH = \\sqrt{{{l}^2 - {h}^2}} = {x1}$, $CB = {h} : {fr(s2)} = {l2}$ and $HB = \\sqrt{{{l2}^2 - {h}^2}} = {x2}$. $({l} + {l2}) - ({x1} + {x2}) = {r}$ m."),
              ("$C$-ээс $AB$ руу өндөр буулгаарай. Тэр нь хоёр гурвалжны нийтлэг катет.", "Drop the altitude from $C$ to $AB$. It is a leg of both triangles."), [z(f"{l}+{l}*{S_(s1)}/{S_(s2)}-{l}*sqrt(1-{S_(s1)}**2)-{l}*{S_(s1)}/{S_(s2)}*sqrt(1-{S_(s2)}**2)", r)], fig=fig)


@H.kind("modelling", 3, [(5,), (4,), (6,)])
def _(l):
    c70, c75, s70, s75 = tr("cos", 70, 0.34), tr("cos", 75, 0.26), tr("sin", 70, 0.94), tr("sin", 75, 0.97)
    lo, hi = l * c75, l * c70
    I = lambda a, b: f"${D(a)} \\le x \\le {D(b)}$"
    t = table(["$\\theta$", "$70^\\circ$", "$75^\\circ$"], [["$\\sin\\theta$", "$0.94$", "$0.97$"], ["$\\cos\\theta$", "$0.34$", "$0.26$"]])
    return PT(f"${l}$ м урт шатыг хананд налуулахад газартай $70^\\circ$-аас багагүй, $75^\\circ$-аас ихгүй өнцөг үүсгэвэл аюулгүй. Шатны ёроол ханаас $x$ м зайд байна. Хүснэгт ашиглан $x$-ийн боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.{t}", f"A ladder ${l}$ m long leaning on a wall is safe if it makes an angle of at least $70^\\circ$ and at most $75^\\circ$ with the ground. The foot of the ladder is $x$ m from the wall. Use the table to write the possible values of $x$ as a double inequality.{t}",
              I(lo, hi), [(I(l * s70, l * s75), "other-ratio", ("Энэ нь шат хананд хүрэх өндөр. Газрын зай $\\theta$ өнцөгт налсан катет.", "That is the height the ladder reaches. The distance on the ground is adjacent to $\\theta$.")), (f"$x \\le {D(hi)}$", "one-part", ("Ёроол нь хананд хэт ойр бол өнцөг $75^\\circ$-аас их болно. Доод хязгаар дутуу.", "If the foot is too close to the wall, the angle is greater than $75^\\circ$. The lower limit is missing.")), (f"$x \\ge {D(lo)}$", "one-part", ("Ёроол нь ханаас хэт хол бол өнцөг $70^\\circ$-аас бага болно. Дээд хязгаар дутуу.", "If the foot is too far from the wall, the angle is less than $70^\\circ$. The upper limit is missing."))],
              (f"$x = {l}\\cos\\theta$. $70^\\circ$ үед $x = {l} \\cdot 0.34 = {D(hi)}$, $75^\\circ$ үед $x = {l} \\cdot 0.26 = {D(lo)}$. Өнцөг ихсэхэд зай багасна: ${D(lo)} \\le x \\le {D(hi)}$.", f"$x = {l}\\cos\\theta$. At $70^\\circ$, $x = {l} \\cdot 0.34 = {D(hi)}$, and at $75^\\circ$, $x = {l} \\cdot 0.26 = {D(lo)}$. A larger angle gives a smaller distance: ${D(lo)} \\le x \\le {D(hi)}$."),
              ("Захын хоёр өнцөгт харгалзах зайг тус тусад нь олоорой.", "Find the distance for each of the two limiting angles."), [f"Eq({l}*{S_(c70)}, {S_(hi)})", f"Eq({l}*{S_(c75)}, {S_(lo)})"])


@H.kind("modelling", 3, [(200, 15, 0.25, 0.27, 0.29), (100, 40, 0.81, 0.84, 0.87), (300, 20, 0.34, 0.36, 0.38)])
def _(D0, a, lo, md, hi):
    lo, md, hi = tr("tan", a - 1, lo), tr("tan", a, md), tr("tan", a + 1, hi)
    r = D0 * (hi - lo)
    t = table(["$\\theta$", *(d(x) for x in (a - 1, a, a + 1))], [["$~\\theta$", m(lo), m(md), m(hi)]])
    return PT(f"Цамхгаас ${D0}$ м зайд газар дээр тавьсан багаж оройг дээшээ харах өнцгийг ${a}^\\circ$ гэж заав. Багажийн заалт жинхэнэ өнцгөөс ихдээ $1^\\circ$ зөрдөг. Цамхгийн боломжит хамгийн их ба хамгийн бага өндрийн ялгаврыг хүснэгт ашиглан метрээр олоорой.{t}", f"An instrument on the ground ${D0}$ m from a tower shows an angle of elevation of ${a}^\\circ$ for the top. Its reading differs from the true angle by at most $1^\\circ$. Use the table to find the difference, in meters, between the greatest and the least possible height of the tower.{t}",
              m(r), [(m(D0 * (hi - md)), "one-part", ("Алдаа хоёр тийшээ гарч болно. Зөвхөн дээд талыг нь тооцжээ.", "The error can go both ways. Only the upper side was counted.")), (m(D0 * md), "not-asked", ("Энэ нь багажийн заалтаар бодсон өндөр.", "That is the height worked out from the reading itself.")), (m(D0 * hi), "not-asked", ("Энэ нь боломжит хамгийн их өндөр.", "That is the greatest possible height."))],
              (f"Хамгийн их өндөр ${D0} \\cdot {D(hi)} = {D(D0*hi)}$, хамгийн бага нь ${D0} \\cdot {D(lo)} = {D(D0*lo)}$. Ялгавар ${D(D0*hi)} - {D(D0*lo)} = {D(r)}$ м.", f"The greatest height is ${D0} \\cdot {D(hi)} = {D(D0*hi)}$ and the least is ${D0} \\cdot {D(lo)} = {D(D0*lo)}$. The difference is ${D(D0*hi)} - {D(D0*lo)} = {D(r)}$ m."),
              (f"Жинхэнэ өнцөг ${a-1}^\\circ$-аас багагүй, ${a+1}^\\circ$-аас ихгүй.", f"The true angle is between ${a-1}^\\circ$ and ${a+1}^\\circ$."), [f"Eq({D0}*{S_(hi)}-{D0}*{S_(lo)}, {S_(r)})"])


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодлого бүр богино шийдтэй. Тохирох гурвалжин, нэмэлт хэрчим эсвэл тэгшитгэлийг олоорой.", "Each problem has a short solution. Look for the right triangle, an extra segment or an equation."),
         ("Харьцааны утга ба геометрийн санааг хослуулж бодох.", "Combine ratios with an idea from geometry."),
         ("Үл мэдэгдэх талыг үсгээр тэмдэглээд, ижил хэрчмийг хоёр аргаар илэрхийлээрэй.", "Name an unknown side with a letter and express the same segment in two ways."))


@Z.kind("multi-step", 4, [(3, 4, 5), (5, 12, 13), (8, 15, 17)])
def _(a, b, c):
    s = Q(a + b, c)
    p = Q(a * b, c * c)
    return PT(f"$\\angle A$, $\\angle B$ нь тэгш өнцөгт гурвалжны хурц өнцгүүд, $\\sin A + \\sin B = {fr(s)}$. $~A + ~B$ нийлбэрийг бутархайгаар олоорой.", f"$\\angle A$ and $\\angle B$ are the acute angles of a right triangle and $\\sin A + \\sin B = {fr(s)}$. Find $~A + ~B$ as a fraction.",
              n(1 / p), [(n(p), "not-asked", ("Энэ нь $\\sin A \\cdot \\sin B$ үржвэр. Нэг алхам үлдсэн.", "That is the product $\\sin A \\cdot \\sin B$. One step is left.")), (n(1 / (2 * p)), "arith", ("Квадрат зэрэгт дэвшүүлэхэд $2\\sin A \\cdot \\sin B$ гарна. $2$ гэсэн үржигдэхүүнийг орхижээ.", "Squaring gives $2\\sin A \\cdot \\sin B$. The factor $2$ was missed.")), (n(1 / s), "upside-down", ("Нийлбэрийн урвуу тоог авчээ. Тангенсуудын нийлбэр синусуудын үржвэрээс хамаарна.", "The reciprocal of the sum was taken. The sum of the tangents depends on the product of the sines."))],
              (f"Гипотенузыг $1$ гэвэл катетууд $a = \\sin A$, $b = \\sin B$, $a^2 + b^2 = 1$. $(a + b)^2 = 1 + 2ab = {fr(s*s)}$, $ab = {fr(p)}$. $~A + ~B = \\frac{{a}}{{b}} + \\frac{{b}}{{a}} = \\frac{{a^2 + b^2}}{{ab}} = \\frac{{1}}{{ab}} = {fr(1/p)}$.", f"Let the hypotenuse be $1$. The legs are $a = \\sin A$ and $b = \\sin B$, with $a^2 + b^2 = 1$. $(a + b)^2 = 1 + 2ab = {fr(s*s)}$, so $ab = {fr(p)}$. $~A + ~B = \\frac{{a}}{{b}} + \\frac{{b}}{{a}} = \\frac{{a^2 + b^2}}{{ab}} = \\frac{{1}}{{ab}} = {fr(1/p)}$."),
              ("Гипотенуз нь $1$ гурвалжин авч, нийлбэрийг квадрат зэрэгт дэвшүүлээрэй.", "Take a triangle with hypotenuse $1$ and square the sum."), [z(f"tan(asin({S_(Q(a, c))}))+tan(asin({S_(Q(b, c))}))", S_(1 / p)), f"Eq({S_(Q(a, c))}+{S_(Q(b, c))}, {S_(s)})"])


@Z.kind("figure", 4, [(3, 4, 5, 4), (5, 12, 13, 6), (8, 15, 17, 9)])
def _(a, b, c, r):
    k = Q(2 * r, a + b - c)
    A_, B_, H_ = a * k, b * k, c * k
    assert A_ + B_ - H_ == 2 * r
    pts = {"C": (0, 0), "A": (float(B_), 0), "B": (0, float(A_)), "O": (r, r), "K": (r, 0), "M": (0, r)}
    fig = geo_fig(pts, [*loop("A", "B", "C"), circle("O", r), seg("O", "K", r), ang("C", "A", "B", right=True)], show="ABCO", height=190)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $\\sin A = {fr(a, c)}$. $O$ төвтэй багтсан тойргийн радиус ${r}$. $AB$ гипотенузыг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$ and $\\sin A = {fr(a, c)}$. The circle inscribed in the triangle has center $O$ and radius ${r}$. Find the hypotenuse $AB$.",
              n(H_), [(n(H_ / 2), "arith", ("$AC + BC - AB$ нь радиустай биш, диаметртэй тэнцүү.", "$AC + BC - AB$ equals the diameter, not the radius.")), (n(c * r), "arith", (f"Талууд ${a}$, ${b}$, ${c}$ үед радиус нь $1$ гэж үзжээ. Тэр гурвалжны радиусыг шалгаарай.", f"This takes the radius as $1$ when the sides are ${a}$, ${b}$, ${c}$. Check the radius of that triangle.")) if n(c * r) != n(H_) else (n(A_ + B_), "not-asked", ("Энэ нь катетуудын нийлбэр.", "That is the sum of the legs.")), (n(B_), "not-asked", ("Энэ нь $AC$ катет.", "That is the leg $AC$.")), (n(A_), "not-asked", ("Энэ нь $BC$ катет.", "That is the leg $BC$."))],
              (f"Талуудыг ${a}k$, ${b}k$, ${c}k$ гэе. $C$ оройгоос шүргэлтийн цэг хүртэл ${r}$ тул гипотенуз $({a}k - {r}) + ({b}k - {r}) = {c}k$. Эндээс ${a+b-c}k = {2*r}$, $k = {k}$, $AB = {H_}$.", f"Let the sides be ${a}k$, ${b}k$, ${c}k$. The distance from $C$ to the points of contact is ${r}$, so the hypotenuse is $({a}k - {r}) + ({b}k - {r}) = {c}k$. Then ${a+b-c}k = {2*r}$, $k = {k}$ and $AB = {H_}$."),
              ("Нэг цэгээс татсан шүргэгчийн хэрчмүүд тэнцүү. Гипотенузыг хоёр хэсгээр нь бичээрэй.", "The tangent segments from one point are equal. Write the hypotenuse as two pieces."), [f"Eq({A_}+{B_}-{H_}, 2*{r})", f"Eq({A_}**2+{B_}**2, {H_}**2)", z(f"{A_}/{H_}", S_(Q(a, c)))], fig=fig)


@Z.kind("figure", 4, [(3, 4, 5), (4, 3, 5), (12, 5, 13)])
def _(h, x, l):
    r = Q(h, x + l)
    al = math.degrees(math.atan(float(r)))
    pts = {"A": (0, 0), "B": (l, 0), "H": (l + x, 0), "T": (l + x, h)}
    ok(an(pts["B"], pts["H"], pts["T"]), 2 * al)
    fig = geo_fig(pts, [seg("A", "B"), seg("B", "H"), seg("H", "T"), seg("A", "T"), seg("B", "T"), ang("H", "T", "A", right=True), ang("A", "B", "T", "α"), ang("B", "H", "T", "2α")], show="ABHT", height=180)
    return PT(f"$TH$ цамхаг руу дөхөж явахад оройг дээшээ харах өнцөг $A$ цэгт $\\alpha$, $B$ цэгт хоёр дахин их, $2\\alpha$ болжээ. $~2\\alpha = {fr(h, x)}$. $~\\alpha$-г бутархайгаар олоорой.".replace("$~\\alpha$-г", "$~\\alpha$ утгыг"), f"On the way towards the tower $TH$, the angle of elevation of its top is $\\alpha$ at $A$ and twice as large, $2\\alpha$, at $B$. $~2\\alpha = {fr(h, x)}$. Find $~\\alpha$ as a fraction.",
              n(r), [(n(Q(h, 2 * x)), "arith", ("Өнцөг хоёр дахин багасахад тангенс нь хоёр дахин багасдаггүй.", "Halving the angle does not halve the tangent.")), (n(Q(h, l)), "other-ratio", ("Энэ нь $2\\alpha$ өнцгийн синус.", "That is the sine of $2\\alpha$.")), (n(Q(x, x + l)), "arith", ("Хүртвэрт цамхгийн өндөр байх ёстой, $BH$ биш.", "The height of the tower goes on top, not $BH$."))],
              (f"$TH = {h}k$, $BH = {x}k$ гэвэл $BT = {l}k$. $\\angle ATB = 2\\alpha - \\alpha = \\alpha$ тул $ABT$ адил хажуут: $AB = BT = {l}k$. $~\\alpha = \\frac{{{h}k}}{{{l}k + {x}k}} = {fr(r)}$.", f"With $TH = {h}k$ and $BH = {x}k$ we have $BT = {l}k$. $\\angle ATB = 2\\alpha - \\alpha = \\alpha$, so triangle $ABT$ is isosceles: $AB = BT = {l}k$. $~\\alpha = \\frac{{{h}k}}{{{l}k + {x}k}} = {fr(r)}$."),
              ("$ABT$ гурвалжны $T$ орой дээрх өнцгийг олоорой.", "Find the angle at $T$ in triangle $ABT$."), [z(f"tan(atan(Rational({h},{x}))/2)", S_(r))], fig=fig)


@Z.kind("figure", 5, [(12, 5), (15, 8), (24, 7)])
def _(a, b):
    c = int(math.hypot(a, b))
    r = c - b
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, a), "D": (0, a), "E": (a, b), "F": (r, a)}
    ok(an(pts["A"], pts["D"], pts["F"]), an(pts["A"], pts["F"], pts["E"]))
    fig = geo_fig(pts, [seg("A", "B"), seg("B", "E"), seg("E", "C"), seg("C", "F"), seg("F", "D"), seg("D", "A"), seg("A", "E"), seg("A", "F"), ang("A", "F", "D"), ang("A", "E", "F")], show="ABCDEF", height=200)
    return PT(f"$ABCD$ квадратын тал ${a}$. $E$ цэг $BC$ тал дээр, $~\\angle BAE = {fr(b, a)}$. $\\angle DAE$ өнцгийн биссектрис $CD$ талыг $F$ цэгт огтолно. $DF$-ийн уртыг олоорой.", f"The side of the square $ABCD$ is ${a}$. The point $E$ is on the side $BC$ and $~\\angle BAE = {fr(b, a)}$. The bisector of $\\angle DAE$ meets the side $CD$ at $F$. Find the length of $DF$.",
              n(r), [(n(b), "arith", ("Энэ нь $BE$. $DF$ түүнтэй тэнцүү биш.", "That is $BE$. It is not equal to $DF$.")), (n(c), "not-asked", ("Энэ нь $AE$.", "That is $AE$.")), (n(a - b), "arith", ("Энэ нь $CE$. Биссектрис ийм хэрчим таслахгүй.", "That is $CE$. The bisector does not cut off such a segment."))],
              (f"$BE = {b}$, $AE = {c}$. $ADF$ гурвалжныг $A$ цэгийн эргэн тойронд $90^\\circ$ эргүүлж $AD$-г $AB$ дээр буулгая. $F$ нь $CB$-ийн үргэлжлэл дээрх $G$ цэгт очно, $BG = DF$. $\\angle DAF = \\angle FAE = \\varphi$ гэвэл $\\angle EAG = \\angle BAE + \\varphi = 90^\\circ - \\varphi$, $\\angle EGA = \\angle DFA = 90^\\circ - \\varphi$. Иймд $GE = AE$, $DF = {c} - {b} = {r}$.", f"$BE = {b}$ and $AE = {c}$. Rotate triangle $ADF$ by $90^\\circ$ about $A$ so that $AD$ lands on $AB$. Then $F$ goes to a point $G$ on the extension of $CB$, and $BG = DF$. If $\\angle DAF = \\angle FAE = \\varphi$, then $\\angle EAG = \\angle BAE + \\varphi = 90^\\circ - \\varphi$ and $\\angle EGA = \\angle DFA = 90^\\circ - \\varphi$. So $GE = AE$ and $DF = {c} - {b} = {r}$."),
              ("$ADF$ гурвалжныг $A$ цэгийн эргэн тойронд эргүүлж, $AD$ талыг $AB$ тал дээр буулгаад үзээрэй.", "Rotate triangle $ADF$ about $A$ so that the side $AD$ lands on $AB$."), [z(f"{a}*tan((pi/2-atan(Rational({b},{a})))/2)", r)], fig=fig)


@Z.kind("figure", 5, [(Q(1), "\\frac{\\sqrt{5} - 1}{2}", (sp.sqrt(5) - 1) / 2), (Q(5, 6), "\\frac{2}{3}", Q(2, 3)), (Q(8, 3), "\\frac{1}{3}", Q(1, 3))])
def _(k, tex, x):
    c2 = 1 - x * x
    cs = sp.sqrt(sp.simplify(c2))
    v = float(x)
    pts = {"A": (0, 0), "B": (10, 0), "H": (10 * (1 - v * v), 0), "C": (10 * (1 - v * v), 10 * v * math.sqrt(1 - v * v))}
    ok(an(pts["C"], pts["A"], pts["B"]), 90), ok(dist(pts["A"], pts["H"]), float(k) * dist(pts["B"], pts["C"]))
    fig = geo_fig(pts, [seg("A", "H"), seg("H", "B"), seg("B", "C"), seg("C", "A"), seg("C", "H"), ang("C", "A", "B", right=True), ang("H", "A", "C", right=True)], show="ABCH", height=170)
    kk = "" if k == 1 else fr(k)
    eq = f"AH = {kk}{' ' if kk else ''}BC"
    lin_ = Q(1) / (1 + k)
    neg = "-\\frac{\\sqrt{5} + 1}{2}" if k == 1 else fr(sp.Rational(-1) / x)
    wr = [(n(lin_), "arith", ("$\\cos^2 A$ нь $1 - \\sin A$ биш, $1 - \\sin^2 A$.", "$\\cos^2 A$ is $1 - \\sin^2 A$, not $1 - \\sin A$.")), (f"${neg}$", "arith", ("Энэ нь тэгшитгэлийн сөрөг язгуур. Хурц өнцгийн синус эерэг.", "That is the negative root of the equation. The sine of an acute angle is positive.")), (("$\\sqrt{\\frac{\\sqrt{5} - 1}{2}}$" if k == 1 else n(cs)), "not-asked", ("Энэ нь $\\cos A$.", "That is $\\cos A$."))]
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $CH$ нь гипотенузад буулгасан өндөр, ${eq}$. $\\sin A$-ийн яг утгыг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $CH$ is the altitude to the hypotenuse and ${eq}$. Find the exact value of $\\sin A$.",
              f"${tex}$", wr,
              (f"$AB = 1$, $x = \\sin A$ гэе. $BC = x$, $AC^2 = 1 - x^2$, $AH = AC\\cos A = 1 - x^2$. $1 - x^2 = {kk}{' ' if kk else ''}x$ тэгшитгэлийн эерэг язгуур $x = {tex}$.", f"Let $AB = 1$ and $x = \\sin A$. Then $BC = x$, $AC^2 = 1 - x^2$ and $AH = AC\\cos A = 1 - x^2$. The positive root of $1 - x^2 = {kk}{' ' if kk else ''}x$ is $x = {tex}$."),
              ("$AB = 1$ гэж аваад $AH$ ба $BC$-г $\\sin A$-аар илэрхийлээрэй.", "Take $AB = 1$ and write $AH$ and $BC$ in terms of $\\sin A$."), [z(f"1-({sp.sstr(x)})**2", f"{S_(k)}*({sp.sstr(x)})"), f"({sp.sstr(x)}) > 0"], fig=fig)


PARTS = [A, B, C, Dp, Ep, Fp, G, H, Z]
