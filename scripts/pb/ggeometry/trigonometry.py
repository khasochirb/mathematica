# -*- coding: utf-8 -*-
"""Geometry · Right triangles and trigonometry.

Skill: find sides and angles of any triangle: Pythagoras and its converse, the
two special right triangles, sine, cosine and tangent, angles of elevation and
depression, the sine theorem, the cosine theorem and S = (1/2)ab sin C.
What goes wrong: adding squares for a leg, testing the wrong side as c, sides
taken proportional to angles, sqrt 2 and sqrt 3 mixed up, opposite and adjacent
swapped, multiplying where the unknown is in the denominator, a lost minus sign
with an obtuse angle, the second angle with the same sine forgotten.
Can do it: draw the one extra line that makes a right triangle, or pick the
right theorem at once, and finish a problem that needs three or four steps.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, P, Part, Q, ang, circle, dec, note, plane, seg, table
from bank_kit import geo_fig as kit_fig

UNIT, PREFIX = "right-triangles-and-trig", "geo-rt"
TITLE = ("Тэгш өнцөгт гурвалжин ба тригонометр", "Right Triangles & Trigonometry")
BLURB = ("Пифагорын теорем ба түүний урвуу, онцгой тэгш өнцөгт гурвалжин, синус, косинус, тангенс, дээшээ ба доошоо харах өнцөг, синусын ба косинусын теорем.",
         "The Pythagorean theorem and its converse, special right triangles, sine, cosine and tangent, angles of elevation and depression, and the sine and cosine theorems.")
MASTERY = {
    "skill": ("Пифагорын теорем, тригонометрийн харьцаа, синусын ба косинусын теоремоор гурвалжны тал, өнцөг, талбайг олно.",
              "Find sides, angles and areas of triangles with the Pythagorean theorem, trigonometric ratios, and the sine and cosine theorems."),
    "mistakes": [
        ("Катет олохдоо квадратуудыг хасахын оронд нэмэх.", "Adding the squares, in place of subtracting them, to find a leg."),
        ("Урвуу теоремоор шалгахдаа хамгийн урт биш талыг $c$ гэж авах.", "Taking a side that is not the longest as $c$ in the converse."),
        ("$30^\\circ$, $60^\\circ$, $90^\\circ$ өнцөгтэй гурвалжны талуудыг $1 : 2 : 3$ гэж үзэх.", "Taking the sides of a triangle with angles $30^\\circ$, $60^\\circ$, $90^\\circ$ as $1 : 2 : 3$."),
        ("Эсрэг орших катет ба налсан катетыг солих.", "Swapping the opposite and the adjacent leg."),
        ("Мохоо өнцгийн косинусын хасах тэмдгийг орхих.", "Losing the minus sign in the cosine of an obtuse angle."),
    ],
    "canDo": ("Нэмэлт нэг хэрчим татаж тэгш өнцөгт гурвалжин гаргах, эсвэл тохирох теоремыг шууд олж хэрэглэн олон алхамт бодлогыг бодно.",
              "Draw one extra segment to make a right triangle, or pick the right theorem at once, and solve problems with several steps."),
}
WHY.update({
    "added": ("Квадратуудыг нэмэх, хасахаа сольжээ. Аль тал нь гипотенуз болохыг хараарай.", "The squares were added where they should be subtracted, or the other way round. See which side is the hypotenuse."),
    "not-asked": ("Энэ нь завсрын утга. Бодлого өөр зүйл асуусан.", "That is a step on the way, not what the problem asks for."),
    "no-root": ("Квадрат язгуур аваагүй байна.", "The square root was not taken."),
    "forgot-half": ("Гурвалжны талбайд хагас үржигдэхүүн бий.", "The area of a triangle has a factor of one half."),
    "special": ("Онцгой гурвалжны харьцааг сольжээ. $45^\\circ$ үед $1 : 1 : \\sqrt{2}$, $30^\\circ$ ба $60^\\circ$ үед $1 : \\sqrt{3} : 2$.", "The special triangles are mixed up. For $45^\\circ$ the sides are $1 : 1 : \\sqrt{2}$, for $30^\\circ$ and $60^\\circ$ they are $1 : \\sqrt{3} : 2$."),
    "other-function": ("Өөр харьцаа хэрэглэжээ. Талууд өнцгийн эсрэг оршиж байна уу, налсан байна уу гэдгийг дахин хараарай.", "Another ratio was used. Look again at which side is opposite the angle and which is adjacent."),
    "multiplied": ("Үл мэдэгдэгч хуваарьт байгаа тул үржүүлэх биш, хуваана.", "The unknown is in the denominator, so divide in place of multiplying."),
    "decimal": ("Аравтын бутархайд хуваахдаа таслалын байрыг алджээ.", "The decimal point moved the wrong way in the division."),
    "one-part": ("Энэ нь зөвхөн нэг хэсэг. Нөгөө хэсгийг нь бас тооцно.", "That is only one part. The other part counts as well."),
    "one-of-two": ("Ийм өнцөг хоёр бий. Нэгийг нь орхижээ.", "There are two such angles. One is missing."),
    "test-it": ("Тодорхой тоотой гурвалжин авч шалгаарай.", "Test it on triangles with real numbers."),
    "sign": ("Мохоо өнцгийн косинус сөрөг. Тэмдгийг нь алджээ.", "The cosine of an obtuse angle is negative. The sign was lost."),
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
    """~ stands for the tangent: tg in Mongolian, tan in English."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\d}])~", r"\1\\,~", t)
    return tuple(t.replace("~", "\\text{%s}\\," % f) for f in ("tg", "tan"))


def PT(mn, en, ans, wrong, why, hint, check, fig=None):
    """P with ~ for the tangent in every text."""
    w2 = [(bi(w[0]), w[1], bi(w[2] if len(w) > 2 else WHY[w[1]])) for w in wrong]
    return P(bi(mn)[0], bi(en)[1], bi(ans), w2, bi(why), bi(hint), check, fig=fig)


SIN = {30: Q(1, 2), 45: r2 / 2, 60: r3 / 2, 120: r3 / 2, 135: r2 / 2, 150: Q(1, 2)}
COS = {30: r3 / 2, 45: r2 / 2, 60: Q(1, 2), 120: -Q(1, 2), 135: -r2 / 2, 150: -r3 / 2}
TAN = {a: SIN[a] / COS[a] for a in SIN}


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


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Пифагорын теорем", "The Pythagorean theorem"),
         ("Тэгш өнцгийн эсрэг орших тал гипотенуз. Эхлээд түүнийг олоорой.", "The side opposite the right angle is the hypotenuse. Find it first."),
         ("Тэгш өнцөгт гурвалжны хоёр талаар гурав дахийг нь олох.", "Find the third side of a right triangle from the other two."),
         ("$a^2 + b^2 = c^2$, $c$ нь гипотенуз.", "$a^2 + b^2 = c^2$, where $c$ is the hypotenuse."))


@A.kind("figure", 1, [(2, 3, 6), (1, 4, 8), (4, 4, 7)])
def _(a, b, c):
    m = int(math.sqrt(a * a + b * b + c * c))
    e = math.hypot(a, b)
    O, A_, B_ = (0, 0), (a, 0), (a, b)
    C_ = (a - b * c / e, b + a * c / e)
    ok(an(B_, O, C_), 90), ok(dist(O, C_), m)
    fig = geo_fig({"O": O, "A": A_, "B": B_, "C": C_}, [seg("O", "A", str(a)), seg("A", "B", str(b)), seg("B", "C", str(c)), seg("O", "B"), seg("O", "C"), ang("A", "O", "B", right=True), ang("B", "O", "C", right=True)], show="OABC", height=200)
    q = a * a + b * b
    return PT("Зурагт $\\angle OAB = \\angle OBC = 90^\\circ$. Өгсөн уртуудаар $OC$-г олоорой.", "In the figure $\\angle OAB = \\angle OBC = 90^\\circ$. Use the lengths given there to find $OC$.",
              n(m), [(n(a + b + c), "added", ("Уртуудыг шууд нэмжээ. Квадратуудыг нь нэмнэ.", "The lengths themselves were added. Add their squares.")), (n(m * m), "no-root"), (n(sp.sqrt(q)), "not-asked", ("Энэ нь $OB$. Нэг алхам үлдсэн.", "That is $OB$. One step is left.")), (n(sp.sqrt(b * b + c * c)), "one-part")],
              (f"$OB^2 = {a}^2 + {b}^2 = {q}$. $OC^2 = OB^2 + {c}^2 = {q} + {c*c} = {m*m}$, $OC = {m}$.", f"$OB^2 = {a}^2 + {b}^2 = {q}$. Then $OC^2 = OB^2 + {c}^2 = {q} + {c*c} = {m*m}$, so $OC = {m}$."),
              ("$OB$-г олох шаардлагагүй, $OB^2$ хангалттай.", "You do not need $OB$ itself, only $OB^2$."), [f"Eq(sqrt({a}**2+{b}**2+{c}**2), {m})"], fig=fig)


@A.kind("reverse", 1, [(8, 17), (6, 10), (12, 13)])
def _(a, c):
    b = int(math.sqrt(c * c - a * a))
    pts = {"C": (0, 0), "A": (b, 0), "B": (0, a), "p": (-a, 0), "q": (-a, a), "r": (0, -b), "s": (b, -b), "u": (b + a, b), "v": (a, a + b), "m": (-a / 2, a / 2), "k": ((a + b) / 2, (a + b) / 2)}
    fig = kit_fig(pts, [*loop("C", "p", "q", "B"), *loop("C", "r", "s", "A"), *loop("A", "u", "v", "B"), ang("C", "A", "B", right=True), note("m", a * a), note("k", c * c)], height=200)
    return PT(f"Тэгш өнцөгт гурвалжны гурван тал дээр квадрат байгуулжээ. Зурагт үзүүлснээр хоёр квадратын талбай ${a*a}$ ба ${c*c}$. Гурвалжны периметрийг олоорой.", f"A square is built on each side of a right triangle. Two of the squares have areas ${a*a}$ and ${c*c}$, as in the figure. Find the perimeter of the triangle.",
              n(a + b + c), [(n(a + c + c - a), "added", (f"Гурав дахь талыг ${c} - {a}$ гэж олжээ. Талбайнуудыг хасаж, язгуур авна.", f"The third side was taken as ${c} - {a}$. Subtract the areas, then take the root.")), (n(a + c + b * b), "no-root", (f"${b*b}$ нь гурав дахь квадратын талбай, тал нь биш.", f"${b*b}$ is the area of the third square, not its side.")), (n(a + c), "one-part", ("Гурав дахь тал дутуу байна.", "The third side is missing."))],
              (f"Талууд $\\sqrt{{{a*a}}} = {a}$, $\\sqrt{{{c*c}}} = {c}$. Гурав дахь квадратын талбай ${c*c} - {a*a} = {b*b}$, тал нь ${b}$. Периметр ${a} + {b} + {c} = {a+b+c}$.", f"The sides are $\\sqrt{{{a*a}}} = {a}$ and $\\sqrt{{{c*c}}} = {c}$. The third square has area ${c*c} - {a*a} = {b*b}$ and side ${b}$. The perimeter is ${a} + {b} + {c} = {a+b+c}$."),
              ("Гипотенуз дээрх квадратын талбай нөгөө хоёрын талбайн нийлбэртэй тэнцүү.", "The area of the square on the hypotenuse is the sum of the other two areas."), [f"Eq({a}**2+{b}**2, {c}**2)", f"Eq(sqrt({a*a})+sqrt({c*c})+sqrt({c*c}-{a*a}), {a+b+c})"], fig=fig)


@A.kind("find-the-mistake", 1, [(8, 15), (5, 12), (20, 21)])
def _(a, b):
    c = int(math.sqrt(a * a + b * b))
    return PT(f"Тэгш өнцөгт гурвалжны катетууд ${a}$ ба ${b}$. Бат гипотенузыг $\\sqrt{{{a}^2 + {b}^2}} = {a} + {b} = {a+b}$ гэж бодов. Түүний хариу зөв хариунаас хэдээр их вэ?", f"The legs of a right triangle are ${a}$ and ${b}$. Bat writes $\\sqrt{{{a}^2 + {b}^2}} = {a} + {b} = {a+b}$ for the hypotenuse. By how much is his answer greater than the correct one?",
              n(a + b - c), [(n(c), "not-asked", ("Энэ нь зөв гипотенуз. Ялгаврыг олоорой.", "That is the correct hypotenuse. Find the difference.")), (n(0), "added", ("Нийлбэрийн язгуур нь язгууруудын нийлбэртэй тэнцүү биш.", "The root of a sum is not the sum of the roots.")), (n(b - a), "added", ("Катетуудыг хасжээ. Гипотенузыг зөв олоод Батын хариунаас хасна.", "The legs were subtracted. Find the hypotenuse correctly and subtract it from Bat's answer."))],
              (f"$\\sqrt{{{a*a} + {b*b}}} = \\sqrt{{{c*c}}} = {c}$. ${a+b} - {c} = {a+b-c}$.",) * 2, ("Эхлээд квадратуудыг нэмээд, дараа нь язгуур аваарай.", "Add the squares first, then take the root."), [f"Eq({a}+{b}-sqrt({a}**2+{b}**2), {a+b-c})"])


@A.kind("modelling", 2, [(1, 5), (2, 6), (1, 3)])
def _(e, b):
    h = Q(b * b - e * e, 2 * e)
    fig = geo_fig({"C": (0, 0), "A": (b, 0), "B": (0, float(h))}, [*loop("C", "A", "B", lab=(str(b),)), ang("C", "A", "B", right=True)], height=190)
    ok(dist((b, 0), (0, float(h))), h + e)
    return PT(f"Тугны шонгийн оройд уясан олсыг доош унжуулахад газарт хүрээд ${e}$ м илүү гардаг. Олсыг чангалахад үзүүр нь шонгийн ёроолоос ${b}$ м зайд газарт хүрэв. Шон хэдэн метр өндөр вэ?", f"A rope is tied to the top of a flagpole. When it hangs straight down, ${e}$ m of it lies on the ground. Pulled tight, its end touches the ground ${b}$ m from the foot of the pole. How tall is the pole, in meters?",
              n(h), [(n(h + e), "not-asked", ("Энэ нь олсны урт.", "That is the length of the rope.")), (n(Q(b * b, 2 * e)), "arith", (f"$(h + {e})^2$-ыг задлахад тогтмол тоо ${e*e}$ бас гарна.", f"Expanding $(h + {e})^2$ also gives the constant ${e*e}$.")), (n(b * b - e * e), "arith", (f"$(h + {e})^2$-ыг задлахад дундах гишүүн ${2*e}h$ гарна. $h$-ийн коэффициентэд хуваагаагүй байна.", f"Expanding $(h + {e})^2$ gives the middle term ${2*e}h$. The division by the coefficient of $h$ is missing."))],
              (f"Шонгийн өндөр $h$, олсны урт $h + {e}$. $h^2 + {b}^2 = (h + {e})^2$, ${b*b} = {2*e}h + {e*e}$, $h = {h}$.", f"Let the pole be $h$ tall, so the rope is $h + {e}$ long. $h^2 + {b}^2 = (h + {e})^2$, ${b*b} = {2*e}h + {e*e}$, $h = {h}$."),
              ("Шонг $h$ гэвэл олсны уртыг $h$-аар илэрхийлээрэй.", "Call the pole $h$ and write the rope in terms of $h$."), [f"Eq({h}**2+{b}**2, ({h}+{e})**2)"], fig=fig)


@A.kind("multi-step", 2, [(8, 10), (12, 13), (12, 15)])
def _(h, m):
    k = int(math.sqrt(m * m - h * h))
    ans = sp.sqrt(h * h + 4 * k * k)
    fig = geo_fig({"C": (0, 0), "B": (2 * k, 0), "A": (0, h), "M": (k, 0)}, [seg("A", "C", str(h)), seg("C", "M", ticks=1), seg("M", "B", ticks=1), seg("A", "B"), seg("A", "M", str(m)), ang("C", "A", "M", right=True)], show="ABCM", height=180)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $M$ нь $BC$-ийн дундаж цэг, $AC = {h}$, $AM = {m}$. $AB$-г хураангуй язгуур хэлбэрээр олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $M$ is the midpoint of $BC$, $AC = {h}$ and $AM = {m}$. Find $AB$ in simplest radical form.",
              n(ans), [(n(2 * m), "added", ("$AB$ нь $AM$-ээс хоёр дахин урт биш. Зөвхөн $BC$ нь $MC$-ээс хоёр дахин урт.", "$AB$ is not twice $AM$. Only $BC$ is twice $MC$.")), (n(sp.sqrt(h * h + m * m)), "added", ("$AM$ нь $ABC$ гурвалжны катет биш.", "$AM$ is not a leg of triangle $ABC$.")), (n(2 * k), "not-asked", ("Энэ нь $BC$.", "That is $BC$.")), (n(ans ** 2), "no-root")],
              (f"$MC = \\sqrt{{{m*m} - {h*h}}} = {k}$, $BC = {2*k}$. $AB = \\sqrt{{{h*h} + {4*k*k}}} = {L(ans)}$.",) * 2, ("Эхлээд $AMC$ гурвалжнаас $MC$-г олоорой.", "First find $MC$ from triangle $AMC$."), [f"Eq({h}**2+{k}**2, {m}**2)", z(f"sqrt({h}**2+{2*k}**2)", ans)], fig=fig)


@A.kind("multi-step", 3, [(13, 10), (25, 30), (17, 16)])
def _(s, c):
    h = int(math.sqrt(s * s - c * c // 4))
    ans = Q(c * h, s)
    A_, B_, C_ = (0, 0), (c / 2, h), (c, 0)
    H = foot(A_, B_, C_)
    ok(dist(A_, H), ans)
    fig = geo_fig({"A": A_, "B": B_, "C": C_, "H": H}, [seg("A", "B", ticks=1), seg("B", "H"), seg("B", "C", ticks=1), seg("A", "C", str(c)), seg("A", "H"), ang("H", "A", "C", right=True)], show="ABCH", height=190)
    return PT(f"$ABC$ гурвалжинд $AB = BC = {s}$, $AC = {c}$. $AH$ нь $BC$ талд буулгасан өндөр. $AH$-ийн яг утгыг олоорой.", f"In triangle $ABC$, $AB = BC = {s}$ and $AC = {c}$. $AH$ is the altitude to side $BC$. Find the exact length of $AH$.",
              n(ans), [(n(h), "not-asked", ("Энэ нь $B$ оройгоос $AC$ талд буулгасан өндөр.", "That is the altitude from $B$ to side $AC$.")), (n(ans / 2), "forgot-half", ("Талбайн томьёоны хагас үржигдэхүүн тэнцэтгэлийн хоёр талд хоёуланд нь байгаа.", "The factor of one half stands on both sides of the equation for the area.")), (n(Q(s * h, c)), "arith", (f"Пропорцыг урвуугаар нь авчээ. Талбайг ${s}$ урттай талд хуваана.", f"The ratio is upside down. Divide by the side of length ${s}$."))],
              (f"$AC$ талд буулгасан өндөр $\\sqrt{{{s}^2 - {c//2}^2}} = {h}$. Талбайг хоёр аргаар бичвэл $\\frac{{1}}{{2}} \\cdot {c} \\cdot {h} = \\frac{{1}}{{2}} \\cdot {s} \\cdot AH$, $AH = {L(ans)}$.", f"The altitude to $AC$ is $\\sqrt{{{s}^2 - {c//2}^2}} = {h}$. Write the area in two ways: $\\frac{{1}}{{2}} \\cdot {c} \\cdot {h} = \\frac{{1}}{{2}} \\cdot {s} \\cdot AH$, so $AH = {L(ans)}$."),
              ("Эхлээд $B$ оройгоос өндөр буулгаад гурвалжны талбайг олоорой.", "First draw the altitude from $B$ and find the area of the triangle."), [f"Eq(Rational({ans.p},{ans.q})*{s}, {c}*sqrt({s}**2-Rational({c},2)**2))"], fig=fig)


# ---------------------------------------------------------------- B
B_ = Part("B", 1, ("Урвуу теорем ба гурвалжны төрөл", "The converse and types of triangles"),
          ("Хамгийн урт талын квадратыг нөгөө хоёр талын квадратын нийлбэртэй жишээрэй.", "Compare the square of the longest side with the sum of the squares of the other two."),
          ("Гурван талаар нь гурвалжин тэгш, хурц, мохоо өнцөгт эсэхийг тогтоох.", "Decide from the three sides whether a triangle is right, acute or obtuse."),
          ("$a^2 + b^2$ нь $c^2$-аас их бол хурц, тэнцүү бол тэгш, бага бол мохоо өнцөгт. $c$ нь хамгийн урт тал.", "Acute when $a^2 + b^2$ is greater than $c^2$, right when equal, obtuse when less. Here $c$ is the longest side."))


@B_.kind("direct", 1, [([(5, 6, 8), (8, 10, 13), (9, 40, 41), (7, 8, 11)],), ([(12, 16, 20), (6, 7, 9), (10, 11, 15), (9, 10, 14)],), ([(8, 9, 12), (6, 10, 12), (7, 9, 11), (20, 21, 29)],)])
def _(rows):
    diff = [a * a + b * b - c * c for a, b, c in rows]
    assert diff.count(0) == 1
    r = diff.index(0)
    t = lambda h: table([h, "$a$", "$b$", "$c$"], [[str(i + 1), *(f"${v}$" for v in q)] for i, q in enumerate(rows)])
    a, b, c = rows[r]
    w = lambda q: f"${q[0]}^2 + {q[1]}^2 = {q[0]**2+q[1]**2}$, ${q[2]}^2 = {q[2]**2}$."
    return PT(f"Хүснэгтэд дөрвөн гурвалжны талуудыг өгчээ. Тэгш өнцөгт гурвалжны дугаарыг бичээрэй.{t('Дугаар')}", f"The table gives the sides of four triangles. Write the number of the right triangle.{t('Number')}",
              n(r + 1), [(n(i + 1), "arith", (w(q) + " Тэнцүү биш.", w(q) + " These are not equal.")) for i, q in enumerate(rows) if i != r],
              (f"${a}^2 + {b}^2 = {a*a} + {b*b} = {c*c} = {c}^2$. Бусад мөрөнд тэнцэхгүй.", f"${a}^2 + {b}^2 = {a*a} + {b*b} = {c*c} = {c}^2$. In the other rows the two sides are not equal."),
              ("Мөр бүрд $a^2 + b^2$ ба $c^2$-ыг жишээрэй.", "Compare $a^2 + b^2$ with $c^2$ in every row."), [f"Eq({a}**2+{b}**2, {c}**2)", f"Eq({sum(v == 0 for v in diff)}, 1)"])


TY = {1: ("хурц", "acute"), 0: ("тэгш", "right"), -1: ("мохоо", "obtuse")}


@B_.kind("figure", 2, [((1, 1), (7, 2), (3, 5)), ((2, 1), (8, 3), (1, 4)), ((3, 1), (8, 2), (2, 5))])
def _(p, q, r):
    D2 = lambda u, v: (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2
    s = sorted([D2(p, q), D2(q, r), D2(p, r)])
    k = s[0] + s[1] - s[2]
    t = (k > 0) - (k < 0)
    fig = plane(x=(0, 9), y=(0, 6), bare=True, paths=[[p, q, r, p]], points=[(*p, "P"), (*q, "Q"), (*r, "R")])
    sum_ = f"= {s[2]}" if t == 0 else f"= {s[0]+s[1]} {'>' if t > 0 else '<'} {s[2]}"
    return PT("$PQR$ гурвалжны оройнууд торны огтлолцол дээр байна. Гурвалжин хурц, тэгш, мохоо өнцөгтийн аль нь вэ? Хурц, тэгш, мохоо гэсэн үгийн нэгийг бичээрэй.", "The vertices of triangle $PQR$ are on grid points. Is the triangle acute, right or obtuse? Write one word.",
              TY[t], [(TY[i], "arith", (f"Талуудын квадрат ${s[0]}$, ${s[1]}$, ${s[2]}$. ${s[0]+s[1]}$ ба ${s[2]}$ хоёрыг жишээрэй.", f"The squares of the sides are ${s[0]}$, ${s[1]}$ and ${s[2]}$. Compare ${s[0]+s[1]}$ with ${s[2]}$.")) for i in (1, 0, -1) if i != t] + [(("тодорхойлох боломжгүй", "cannot be decided"), "arith", ("Талуудын квадратыг торноос олж болно.", "The squares of the sides can be found from the grid."))],
              (f"Торноор талуудын квадрат ${s[0]}$, ${s[1]}$, ${s[2]}$. ${s[0]} + {s[1]} {sum_}$ тул {TY[t][0]} өнцөгт.", f"From the grid the squares of the sides are ${s[0]}$, ${s[1]}$ and ${s[2]}$. ${s[0]} + {s[1]} {sum_}$, so the triangle is {TY[t][1]}."),
              ("Тал бүрийн квадратыг хэвтээ ба босоо нүдний тоогоор олоорой.", "Find the square of each side from the number of squares across and up."), [f"{s[0]}+{s[1]} {'>' if t > 0 else '<' if t < 0 else '>='} {s[2]}"], fig=fig)


@B_.kind("find-the-mistake", 2, [(4, 9, 8, -1), (5, 8, 6, -1), (9, 41, 40, 0)])
def _(a, c, b, t):
    assert (a * a + b * b - c * c > 0) - (a * a + b * b - c * c < 0) == t
    return PT(f"Гурвалжны талууд ${a}$, ${c}$, ${b}$. Оюун «${a}^2 + {c}^2 = {a*a+c*c}$, ${b}^2 = {b*b}$, ${a*a+c*c} > {b*b}$ тул хурц өнцөгт» гэж бичив. Гурвалжин үнэндээ хурц, тэгш, мохоо өнцөгтийн аль нь вэ? Хурц, тэгш, мохоо гэсэн үгийн нэгийг бичээрэй.",
              f"A triangle has sides ${a}$, ${c}$ and ${b}$. Oyun writes: “${a}^2 + {c}^2 = {a*a+c*c}$ and ${b}^2 = {b*b}$. ${a*a+c*c} > {b*b}$, so it is acute.” Is the triangle really acute, right or obtuse? Write one word.",
              TY[t], [(TY[1], "arith", (f"Оюун хамгийн урт биш талыг $c$ гэж авсан. Хамгийн урт нь ${c}$.", f"Oyun took a side that is not the longest as $c$. The longest side is ${c}$.")), (TY[-1 if t == 0 else 0], "arith", (f"${a*a} + {b*b} = {a*a+b*b}$ ба ${c*c}$ хоёрыг жишээрэй.", f"Compare ${a*a} + {b*b} = {a*a+b*b}$ with ${c*c}$.")), (("ийм гурвалжин байхгүй", "no such triangle"), "test-it", ("Богино хоёр талын нийлбэр хамгийн урт талаас их тул гурвалжин байна.", "The two shorter sides add up to more than the longest, so the triangle exists."))],
              (f"Хамгийн урт тал ${c}$. ${a}^2 + {b}^2 = {a*a+b*b}$, ${c}^2 = {c*c}$. " + ("Тэнцүү тул тэгш өнцөгт." if t == 0 else f"${a*a+b*b} < {c*c}$ тул мохоо өнцөгт."), f"The longest side is ${c}$. ${a}^2 + {b}^2 = {a*a+b*b}$ and ${c}^2 = {c*c}$. " + ("They are equal, so the triangle is right." if t == 0 else f"${a*a+b*b} < {c*c}$, so the triangle is obtuse.")),
              ("Аль талын квадратыг нөгөө хоёрынх нь нийлбэртэй жиших ёстой вэ?", "The square of which side should be compared with the sum of the other two?"), [f"{a}**2+{b}**2 {'<' if t else '>='} {c}**2", f"{a}+{b} > {c}"])


@B_.kind("modelling", 2, [(80, 150, 173), (60, 80, 104), (70, 240, 252)])
def _(a, b, D):
    c = int(math.hypot(a, b))
    A_, B0 = (0, 0), (b, 0)
    C_ = third(A_, B0, D, a)
    D_ = (C_[0] - b, C_[1])
    ok(dist(B0, C_), a), ok(dist(A_, C_), D)
    fig = geo_fig({"A": A_, "B": B0, "C": C_, "D": D_}, [*loop("A", "B", "C", "D", lab=(str(b), str(a))), seg("A", "C", str(D), dashed=True)], show="ABCD", height=170)
    return PT(f"Хашааны хаалганы рамын $AB = CD = {b}$ см, $BC = AD = {a}$ см. $AC$ диагоналийг хэмжихэд ${D}$ см гарав. Булангууд нь тэгш өнцөг болохын тулд $AC$-г хэдэн см-ээр багасгах вэ?", f"A gate frame has $AB = CD = {b}$ cm and $BC = AD = {a}$ cm. The diagonal $AC$ measures ${D}$ cm. By how many centimeters must $AC$ be made shorter so that the corners become right angles?",
              n(D - c), [(n(c), "not-asked", ("Энэ нь байх ёстой диагональ. Хэдээр багасгахыг олоорой.", "That is the length the diagonal should have. Find by how much it must change.")), (n(a + b - D), "added", ("Диагональ хоёр талын нийлбэртэй тэнцүү биш. Квадратуудыг нь нэмээрэй.", "The diagonal is not the sum of the two sides. Add the squares.")), (n(D * D - c * c), "no-root", ("Энэ нь квадратуудын ялгавар. Уртуудыг хасна.", "That is the difference of the squares. Subtract the lengths."))],
              (f"Тэгш өнцөгтэй рамын диагональ $\\sqrt{{{b}^2 + {a}^2}} = \\sqrt{{{c*c}}} = {c}$ см. ${D} - {c} = {D-c}$ см.", f"With right angles the diagonal is $\\sqrt{{{b}^2 + {a}^2}} = \\sqrt{{{c*c}}} = {c}$ cm. ${D} - {c} = {D-c}$ cm."),
              ("Тэгш өнцөгт рамын диагональ хэд байх ёстойг олоорой.", "Find what the diagonal of a rectangular frame should be."), [f"Eq({D}-sqrt({a}**2+{b}**2), {D-c})"], fig=fig)


@B_.kind("multi-step", 2, [(3, 4, 12, 13), (6, 8, 24, 26), (9, 12, 8, 17)])
def _(a, b, c, e):
    ac = int(math.hypot(a, b))
    S = Q(a * b, 2) + Q(ac * c, 2)
    C_, A_ = (0, 0), (0, ac)
    B0, D_ = third(C_, A_, b, a), (c, 0)
    ok(an(B0, A_, C_), 90), ok(dist(A_, D_), e)
    fig = geo_fig(turn({"A": A_, "B": B0, "C": C_, "D": D_}, 0), [*loop("A", "B", "C", "D", lab=(str(a), str(b), str(c), str(e))), ang("B", "A", "C", right=True)], show="ABCD", height=190)
    return PT("$ABCD$ дөрвөн өнцөгтийн $\\angle B = 90^\\circ$, талуудыг зурагт өгчээ. Талбайг олоорой.", "In quadrilateral $ABCD$, $\\angle B = 90^\\circ$ and the sides are given in the figure. Find its area.",
              n(S), [(n(Q(a * b, 2)), "one-part", ("Энэ нь зөвхөн $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$ only.")), (n(2 * S), "forgot-half"), (n(Q(a * b, 2) + Q(c * e, 2)), "arith", (f"$ACD$ гурвалжны хамгийн урт тал ${e}$ нь гипотенуз. Талбайд хоёр катетыг үржүүлнэ.", f"In triangle $ACD$ the longest side ${e}$ is the hypotenuse. The area uses the two legs."))],
              (f"$AC = \\sqrt{{{a*a} + {b*b}}} = {ac}$. ${ac}^2 + {c}^2 = {e*e} = {e}^2$ тул $\\angle ACD = 90^\\circ$. Талбай ${L(Q(a*b,2))} + \\frac{{1}}{{2}} \\cdot {ac} \\cdot {c} = {L(S)}$.", f"$AC = \\sqrt{{{a*a} + {b*b}}} = {ac}$. Since ${ac}^2 + {c}^2 = {e*e} = {e}^2$, $\\angle ACD = 90^\\circ$. The area is ${L(Q(a*b,2))} + \\frac{{1}}{{2}} \\cdot {ac} \\cdot {c} = {L(S)}$."),
              ("$AC$-г татаад $ACD$ гурвалжныг урвуу теоремоор шалгаарай.", "Draw $AC$ and test triangle $ACD$ with the converse."), [f"Eq({ac}**2+{c}**2, {e}**2)", f"Eq({a}*{b}/2+{ac}*{c}/2, {S})"], fig=fig)


@B_.kind("reverse", 3, [(12,), (14,), (16,)])
def _(k):
    m = k * k // 4
    head = lambda x, y, w: table([x, y, w], [["$4$", "$3$", "$5$"], ["$6$", "$8$", "$10$"], ["$8$", "$15$", "$17$"], ["$10$", "$24$", "$26$"]])
    return PT(f"Хүснэгтийн мөр бүр тэгш өнцөгт гурвалжны талууд. Гипотенуз нь хоёр дахь катетаас үргэлж $2$-оор урт. Хүснэгтийг цааш үргэлжлүүлэхэд нэгдүгээр катет нь ${k}$ байх мөрийн гипотенузыг олоорой.{head('Нэгдүгээр катет', 'Хоёр дахь катет', 'Гипотенуз')}", f"Each row of the table gives the sides of a right triangle. The hypotenuse is always $2$ longer than the second leg. The table is continued. Find the hypotenuse of the row whose first leg is ${k}$.{head('First leg', 'Second leg', 'Hypotenuse')}",
              n(m + 1), [(n(m - 1), "not-asked", ("Энэ нь хоёр дахь катет.", "That is the second leg.")), (n(m), "arith", (f"Энэ нь $\\frac{{{k*k}}}{{4}}$. $(x + 2)^2$-ыг задлахад $4x$-ээс гадна $4$ гарна.", f"That is $\\frac{{{k*k}}}{{4}}$. Expanding $(x + 2)^2$ gives $4$ as well as $4x$.")), (n(k + 2), "arith", ("Гипотенуз нэгдүгээр катетаас биш, хоёр дахь катетаас $2$-оор урт.", "The hypotenuse is $2$ longer than the second leg, not the first."))],
              (f"Хоёр дахь катетыг $x$ гэвэл ${k}^2 + x^2 = (x + 2)^2$. ${k*k} = 4x + 4$, $x = {m-1}$, гипотенуз ${m+1}$.", f"Let the second leg be $x$. Then ${k}^2 + x^2 = (x + 2)^2$, ${k*k} = 4x + 4$, $x = {m-1}$, and the hypotenuse is ${m+1}$."),
              ("Хоёр дахь катетыг $x$ гэвэл гипотенуз $x + 2$.", "Call the second leg $x$. Then the hypotenuse is $x + 2$."), [f"Eq({k}**2+{m-1}**2, {m+1}**2)"])


@B_.kind("multi-step", 3, [(5, 9), (6, 8), (4, 7)])
def _(a, b):
    good = [v for v in range(b - a + 1, a + b) if v * v < a * a + b * b and v * v + a * a > b * b]
    up = [v for v in range(b - a + 1, a + b) if v * v < a * a + b * b]
    k, lst = len(good), ",\\ ".join(map(str, good))
    return PT(f"Хурц өнцөгт гурвалжны хоёр тал ${a}$ ба ${b}$, гурав дахь тал нь бүхэл тоо $n$. $n$ хэдэн утга авч болох вэ?", f"Two sides of an acute triangle are ${a}$ and ${b}$, and the third side is a whole number $n$. How many values can $n$ take?",
              n(k), [(n(len(up)), "one-part", (f"Зөвхөн $n$ талын эсрэг орших өнцгийг шалгажээ. ${b}$ урттай талын эсрэг орших өнцөг ч хурц байх ёстой.", f"Only the angle opposite $n$ was tested. The angle opposite the side ${b}$ must be acute as well.")), (n(2 * a - 1), "test-it", ("Энэ нь гурвалжин үүсэх бүх тохиолдол. Хурц өнцөгт эсэхийг бас шалгана.", "That counts every triangle that exists. Test also that it is acute.")), (n(k + 1), "arith", ("Захын нэг тоог илүү тоолжээ. Квадратыг нь шалгаарай.", "One end value too many was counted. Check its square.")), (n(k - 1), "arith", ("Нэг утгыг орхижээ.", "One value was left out."))],
              (f"$n^2 < {a*a} + {b*b} = {a*a+b*b}$ ба $n^2 + {a*a} > {b*b}$, өөрөөр хэлбэл $n^2 > {b*b-a*a}$. $n = {lst}$. Нийт ${k}$ утга.", f"We need $n^2 < {a*a} + {b*b} = {a*a+b*b}$ and $n^2 + {a*a} > {b*b}$, that is $n^2 > {b*b-a*a}$. So $n = {lst}$, which is ${k}$ values."),
              ("Хамгийн урт тал $n$ байх, эсвэл өгсөн том тал байх хоёр тохиолдлыг авч үзээрэй.", "Either $n$ or the longer given side can be the longest. Look at both cases."), [f"Eq({k}, {sum(1 for v in range(1, 40) if v*v < a*a+b*b and v*v+a*a > b*b and v < a+b and v > b-a)})", f"{good[0]}**2+{a}**2 > {b}**2", f"{good[-1]}**2 < {a}**2+{b}**2", f"{good[0]-1}**2+{a}**2 <= {b}**2", f"{good[-1]+1}**2 >= {a}**2+{b}**2"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Онцгой тэгш өнцөгт гурвалжин", "Special right triangles"),
         ("Өнцгийг хараад талуудыг нэг талаар нь илэрхийлээрэй. Хариуг яг утгаар нь бичнэ.", "Look at the angles and write all sides in terms of one of them. Give exact answers."),
         ("$45^\\circ$, $30^\\circ$, $60^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжны нэг талаар бусдыг нь олох.", "Find the sides of right triangles with angles of $45^\\circ$, $30^\\circ$ and $60^\\circ$ from one side."),
         ("$45^\\circ$: $x : x : x\\sqrt{2}$. $30^\\circ$ ба $60^\\circ$: $x : x\\sqrt{3} : 2x$.", "$45^\\circ$: $x : x : x\\sqrt{2}$. $30^\\circ$ and $60^\\circ$: $x : x\\sqrt{3} : 2x$."))


@C.kind("figure", 1, [(12, 0), (10, 90), (18, 180)])
def _(c, w):
    pts = turn({"A": (0, 0), "B": (c, 0), "C": (c / 2, c / 2)}, w)
    fig = geo_fig(pts, [seg("A", "B", str(c)), seg("B", "C", ticks=1), seg("C", "A", ticks=1), ang("C", "A", "B", right=True)], show="ABC")
    return PT("Зурагт $\\angle C = 90^\\circ$, $AC = BC$. $AC$-г хураангуй язгуур хэлбэрээр олоорой.", "In the figure $\\angle C = 90^\\circ$ and $AC = BC$. Find $AC$ in simplest radical form.",
              n(c * r2 / 2), [(n(c * r2), "special", ("Катет гипотенузаас урт гарчээ. $\\sqrt{2}$-оор үржүүлэх биш, $\\sqrt{2}$-т хуваана.", "That leg is longer than the hypotenuse. Divide by $\\sqrt{2}$ in place of multiplying.")), (n(Q(c, 2)), "special"), (n(c * r3 / 2), "special")],
              (f"$AC = x$ гэвэл $x\\sqrt{{2}} = {c}$, $x = \\frac{{{c}}}{{\\sqrt{{2}}}} = {L(c*r2/2)}$.", f"Let $AC = x$. Then $x\\sqrt{{2}} = {c}$, so $x = \\frac{{{c}}}{{\\sqrt{{2}}}} = {L(c*r2/2)}$."),
              ("Гипотенуз катетаас $\\sqrt{2}$ дахин урт.", "The hypotenuse is $\\sqrt{2}$ times as long as a leg."), [z(f"2*({c*r2/2})**2", c * c)], fig=fig)


@C.kind("figure", 1, [(9, 0), (12, 150), (15, 270)])
def _(b, w):
    c = 2 * b / r3
    fig = rtri(30, float(c), (None, None, str(b)), w, mark="30°")
    return PT("Зурагт $\\angle C = 90^\\circ$, $\\angle A = 30^\\circ$. $AB$-г хураангуй язгуур хэлбэрээр олоорой.", "In the figure $\\angle C = 90^\\circ$ and $\\angle A = 30^\\circ$. Find $AB$ in simplest radical form.",
              n(c), [(n(c / 2), "not-asked", ("Энэ нь богино катет $BC$. Гипотенуз хоёр дахин урт.", "That is the shorter leg $BC$. The hypotenuse is twice as long.")), (n(2 * b), "special", ("Гипотенуз богино катетаас хоёр дахин урт. Өгсөн тал нь урт катет.", "The hypotenuse is twice the shorter leg. The given side is the longer leg.")), (n(b * r3), "special", ("Өгсөн тал аль хэдийн $x\\sqrt{3}$. Дахин $\\sqrt{3}$-аар үржүүлэхгүй.", "The given side is already $x\\sqrt{3}$. Do not multiply by $\\sqrt{3}$ again."))],
              (f"Богино катет $BC = x$ гэвэл $x\\sqrt{{3}} = {b}$, $x = {L(c/2)}$. $AB = 2x = {L(c)}$.", f"Let the shorter leg be $BC = x$. Then $x\\sqrt{{3}} = {b}$, $x = {L(c/2)}$ and $AB = 2x = {L(c)}$."),
              ("$30^\\circ$ өнцгийн эсрэг орших талыг $x$ гэж тэмдэглээрэй.", "Call the side opposite the $30^\\circ$ angle $x$."), [z(f"({c})*cos(pi/6)", b)], fig=fig)


@C.kind("find-the-mistake", 2, [(5,), (4,), (7,)])
def _(s):
    p = s * (3 + r3)
    return PT(f"Гурвалжны өнцгүүд $30^\\circ$, $60^\\circ$, $90^\\circ$, хамгийн богино тал ${s}$. Болд өнцгүүд $1 : 2 : 3$ харьцаатай тул талууд нь ${s}$, ${2*s}$, ${3*s}$ гэжээ. Зөв периметрийн яг утгыг олоорой.", f"The angles of a triangle are $30^\\circ$, $60^\\circ$ and $90^\\circ$ and its shortest side is ${s}$. Bold says that the angles are in the ratio $1 : 2 : 3$, so the sides are ${s}$, ${2*s}$ and ${3*s}$. Find the exact value of the correct perimeter.",
              n(p), [(n(6 * s), "special", (f"Талууд өнцгүүдтэй пропорциональ биш. ${s} + {2*s} = {3*s}$ тул ийм гурвалжин ч байхгүй.", f"Sides are not proportional to angles. Besides, ${s} + {2*s} = {3*s}$, so there is no such triangle.")), (n(s * (2 + r2)), "special"), (n(s * (1 + r3)), "one-part", ("Гипотенуз дутуу байна.", "The hypotenuse is missing."))],
              (f"Талууд ${s}$, ${L(s*r3)}$, ${2*s}$. Периметр ${s} + {L(s*r3)} + {2*s} = {L(p)}$.", f"The sides are ${s}$, ${L(s*r3)}$ and ${2*s}$. The perimeter is ${s} + {L(s*r3)} + {2*s} = {L(p)}$."),
              ("Энэ гурвалжин адил талт гурвалжны хагас.", "This triangle is half of an equilateral triangle."), [z(f"{s}+2*{s}+2*{s}*sin(pi/3)", p)])


@C.kind("multi-step", 2, [(24,), (18,), (30,)])
def _(D):
    a = D / r3
    s = float(a)
    N = [f"p{i}" for i in range(6)]
    P0 = {N[i]: pol((0, 0), s, 60 * i) for i in range(6)}
    P0 |= {"u": mid(P0["p1"], P0["p2"]), "v": mid(P0["p4"], P0["p5"])}
    ok(dist(P0["u"], P0["v"]), D)
    fig = geo_fig(P0, [*loop(*N), seg("u", "v", str(D), dashed=True), ang("v", "u", "p5", right=True)], height=180)
    return PT(f"Зөв зургаан өнцөгтийн параллель хоёр талын хоорондох зай ${D}$. Талыг нь хураангуй язгуур хэлбэрээр олоорой.", f"The distance between two parallel sides of a regular hexagon is ${D}$. Find the length of its side in simplest radical form.",
              n(a), [(n(Q(D, 2)), "special", ("Талаас хоёр дахин урт нь эсрэг оройнуудыг холбосон диагональ, талуудын хоорондох зай биш.", "Twice the side is the diagonal joining opposite vertices, not the distance between the sides.")), (n(D * r3), "special", ("Тал нь өгсөн зайнаас урт гарчээ. $\\sqrt{3}$-т хуваана.", "That side is longer than the given distance. Divide by $\\sqrt{3}$.")), (n(a / 2), "not-asked", ("Энэ нь тал биш, талын хагас.", "That is half of the side."))],
              (f"Төвийг оройнуудтай холбоход зургаан адил талт гурвалжин гарна. Нэгийнх нь өндөр $\\frac{{a\\sqrt{{3}}}}{{2}} = {L(Q(D,2))}$, $a = {L(a)}$.", f"Joining the centre to the vertices gives six equilateral triangles. The height of one is $\\frac{{a\\sqrt{{3}}}}{{2}} = {L(Q(D,2))}$, so $a = {L(a)}$."),
              ("Төвийг оройнуудтай холбоорой. Ямар гурвалжнууд гарах вэ?", "Join the centre to the vertices. What kind of triangles appear?"), [z(f"2*({a})*sin(pi/3)", D)], fig=fig)


@C.kind("modelling", 2, [(4,), (6,), (8,)])
def _(l):
    w = Q(l, 2) + l * r2 / 2
    O = (l / 2, 0)
    P1, P2 = pol(O, l, 120), pol(O, l, 45)
    ok(P1[0], 0), ok(P2[0], w)
    top = l * 0.98
    fig = geo_fig({"a": (0, 0), "b": (0, top), "c": (float(w), 0), "e": (float(w), top), "O": O, "p": P1, "q": P2}, [seg("b", "a"), seg("a", "O"), seg("O", "c"), seg("c", "e"), seg("O", "p", str(l), color="accent"), seg("O", "q", str(l), color="accent"), ang("O", "a", "p", "60°"), ang("O", "c", "q", "45°")], height=190)
    return PT(f"Хоёр хашааны хоорондох гудамжинд ${l}$ м урт шат тавьжээ. Шатыг зүүн хашаанд түшүүлэхэд газартай $60^\\circ$, доод үзүүрийг нь хөдөлгөлгүй баруун хашаанд түшүүлэхэд $45^\\circ$ өнцөг үүсгэнэ. Гудамж хэдэн метр өргөн вэ? Хариуг $a + b\\sqrt{{2}}$ хэлбэрээр бичээрэй.", f"A ladder ${l}$ m long stands in a lane between two fences. Leaning on the left fence it makes an angle of $60^\\circ$ with the ground. With its foot in the same place it leans on the right fence at $45^\\circ$. How wide is the lane, in meters? Write the answer in the form $a + b\\sqrt{{2}}$.",
              n(w), [(n(l * r3 / 2 + l * r2 / 2), "special", ("$60^\\circ$ өнцөгт налсан катет гипотенузын хагас. Өндрийг нь авчээ.", "The side adjacent to $60^\\circ$ is half of the hypotenuse. The height was used instead.")), (n(l), "special", ("$45^\\circ$ өнцөгтэй гурвалжны катет гипотенузын хагас биш.", "In the triangle with $45^\\circ$ a leg is not half of the hypotenuse.")), (n(Q(l, 2) + l * r2), "special", ("$\\sqrt{2}$-оор үржүүлэх биш, $\\sqrt{2}$-т хуваана.", "Divide by $\\sqrt{2}$ in place of multiplying."))],
              (f"Зүүн хэсэг $\\frac{{{l}}}{{2}} = {l//2}$, баруун хэсэг $\\frac{{{l}}}{{\\sqrt{{2}}}} = {L(l*r2/2)}$. Өргөн ${L(w)}$ м.", f"The left part is $\\frac{{{l}}}{{2}} = {l//2}$ and the right part is $\\frac{{{l}}}{{\\sqrt{{2}}}} = {L(l*r2/2)}$. The lane is ${L(w)}$ m wide."),
              ("Шатны доод үзүүрээс хоёр хашаа хүртэлх зайг тус тусад нь олоорой.", "Find the distances from the foot of the ladder to the two fences separately."), [z(f"{l}*cos(pi/3)+{l}*cos(pi/4)", w)], fig=fig)


@C.kind("multi-step", 3, [(8,), (12,), (4,)])
def _(c):
    S = Q(c * c, 4) + c * c * r3 / 8
    P0 = {"A": (0, 0), "C": (c, 0), "B": (c / 2, c / 2), "D": pol((0, 0), c * math.cos(math.radians(30)), -30)}
    ok(an(P0["D"], P0["A"], P0["C"]), 90), ok(an(P0["B"], P0["A"], P0["C"]), 90)
    fig = geo_fig(P0, [seg("A", "B", ticks=1), seg("B", "C", ticks=1), seg("C", "D"), seg("D", "A"), seg("A", "C", str(c)), ang("B", "A", "C", right=True), ang("D", "A", "C", right=True), ang("A", "C", "D", "30°")], show="ABCD", height=200)
    return PT(f"$ABC$ ба $ACD$ тэгш өнцөгт гурвалжнууд $AC = {c}$ гипотенузаараа нийлжээ. $AB = BC$, $\\angle CAD = 30^\\circ$. $ABCD$-ийн талбайг $a + b\\sqrt{{3}}$ хэлбэрээр бичээрэй.", f"Right triangles $ABC$ and $ACD$ are joined along their common hypotenuse $AC = {c}$. $AB = BC$ and $\\angle CAD = 30^\\circ$. Write the area of $ABCD$ in the form $a + b\\sqrt{{3}}$.",
              n(S), [(n(2 * S), "forgot-half"), (n(Q(c * c, 2)), "special", ("Хоёр гурвалжин тэнцүү биш. Нэг нь $45^\\circ$, нөгөө нь $30^\\circ$ өнцөгтэй.", "The two triangles are not congruent. One has angles of $45^\\circ$, the other an angle of $30^\\circ$.")), (n(c * c * r3 / 8), "one-part"), (n(Q(c * c, 4) + c * c * r3 / 4), "forgot-half", ("$ACD$ гурвалжны талбайд хагасаар үржүүлээгүй байна.", "The area of triangle $ACD$ was not multiplied by one half."))],
              (f"$AB = BC = {L(c*r2/2)}$, талбай ${L(Q(c*c,4))}$. $CD = {c//2}$, $AD = {L(c*r3/2)}$, талбай ${L(c*c*r3/8)}$. Нийт ${L(S)}$.", f"$AB = BC = {L(c*r2/2)}$, area ${L(Q(c*c,4))}$. $CD = {c//2}$ and $AD = {L(c*r3/2)}$, area ${L(c*c*r3/8)}$. In all ${L(S)}$."),
              ("Гурвалжин бүрийн хоёр катетыг гипотенузаар нь олоорой.", "Find the two legs of each triangle from the hypotenuse."), [z(f"({c}*cos(pi/4))**2/2 + {c}*cos(pi/6)*{c}*sin(pi/6)/2", S)], fig=fig)


# ---------------------------------------------------------------- D
D_ = Part("D", 2, ("Тригонометрийн харьцаа", "Trigonometric ratios"),
          bi("Өнцөгт хамаарах гурван талыг эхэлж нэрлээрэй: эсрэг орших катет, налсан катет, гипотенуз.")[:1] + ("Name the three sides for the angle first: opposite, adjacent, hypotenuse.",),
          ("Хурц өнцгийн синус, косинус, тангенсийг талуудын харьцаагаар илэрхийлэх.", "Write the sine, cosine and tangent of an acute angle as ratios of sides."),
          (bi("$\\sin A = \\frac{a}{c}$, $\\cos A = \\frac{b}{c}$, $~A = \\frac{a}{b}$. $a$ нь эсрэг орших катет, $b$ нь налсан катет, $c$ нь гипотенуз.")[0], bi("$\\sin A = \\frac{a}{c}$, $\\cos A = \\frac{b}{c}$, $~A = \\frac{a}{b}$. Here $a$ is opposite, $b$ is adjacent and $c$ is the hypotenuse.")[1]))


@D_.kind("figure", 1, [("\\sin", "K", 200), ("~", "L", 120), ("\\cos", "K", 40)])
def _(f, v, w):
    fig = rtri(35, 6, ("r", "p", "q"), w, names="KLM")
    side = {"K": ("p", "q"), "L": ("q", "p")}[v]
    o, a = side
    fr = lambda x, y: f"$\\frac{{{x}}}{{{y}}}$"
    val = {"\\sin": (o, "r"), "\\cos": (a, "r"), "~": (o, a)}
    t = f"{f}{'' if f == '~' else ' '}{v}"
    allr = [(o, "r"), (a, "r"), (o, a), (a, o)]
    return PT(f"$KLM$ гурвалжинд $\\angle M = 90^\\circ$. ${t}$-г талуудын $p$, $q$, $r$ уртаар илэрхийлээрэй.", f"In triangle $KLM$, $\\angle M = 90^\\circ$. Write ${t}$ in terms of the side lengths $p$, $q$, $r$.",
              fr(*val[f]), [(fr(*q), "other-function", (f"${v}$ өнцгийн эсрэг орших катет ${o}$, налсан катет ${a}$, гипотенуз $r$.", f"For angle ${v}$ the opposite leg is ${o}$, the adjacent leg is ${a}$ and the hypotenuse is $r$.")) for q in allr if q != val[f]],
              (f"${v}$ өнцгийн эсрэг орших катет ${o}$, налсан катет ${a}$, гипотенуз $r$. ${t} = {fr(*val[f])[1:-1]}$.", f"For angle ${v}$ the opposite leg is ${o}$, the adjacent leg is ${a}$ and the hypotenuse is $r$. So ${t} = {fr(*val[f])[1:-1]}$."),
              ("Тэгш өнцгийн эсрэг орших талыг, дараа нь өгсөн өнцгийн эсрэг орших талыг олоорой.", "Find the side opposite the right angle, then the side opposite the given angle."),
              [z(f"{ {'~': 'tan', chr(92)+'sin': 'sin', chr(92)+'cos': 'cos'}[f] }({'atan(Rational(3,4))' if v == 'K' else 'atan(Rational(4,3))'})", {"p": 3, "q": 4, "r": 5}[val[f][0]] / sp.Integer({"p": 3, "q": 4, "r": 5}[val[f][1]]))], fig=fig)


FN = {"s": ("синус", "sine"), "c": ("косинус", "cosine"), "t": ("тангенс", "tangent")}


@D_.kind("stripped-drill", 1, [(35, ("9", None, "x"), "c", 0), (52, (None, "7", "x"), "t", 90), (28, ("x", "4", None), "s", 180)])
def _(a, lab, f, w):
    fig = rtri(a, 6, lab, w, mark=f"{a}°")
    who = {"c": (("гипотенуз", "налсан катет"), ("the hypotenuse", "the adjacent leg")), "t": (("эсрэг орших катет", "налсан катет"), ("the opposite leg", "the adjacent leg")), "s": (("эсрэг орших катет", "гипотенуз"), ("the opposite leg", "the hypotenuse"))}[f]
    return PT(f"Зургийн ${a}^\\circ$ өнцгийн синус, косинус, тангенсийн алиар нь $x$-ийг шууд олох вэ? Нэг үгээр бичээрэй. Бодох шаардлагагүй.", f"In the figure, which ratio of the ${a}^\\circ$ angle gives $x$ in one step: sine, cosine or tangent? Write one word. Do not calculate.",
              FN[f], [(FN[g], "other-function", (f"Өгсөн тал нь {who[0][0]}, олох тал нь {who[0][1]}. {FN[g][0].capitalize()} энэ хоёрыг холбохгүй." if f != "s" else f"Өгсөн тал нь {who[0][0]}, олох тал нь {who[0][1]}. {FN[g][0].capitalize()} энэ хоёрыг холбохгүй.", f"The given side is {who[1][0]} and the unknown one is {who[1][1]}. The {FN[g][1]} does not link these two.")) for g in "sct" if g != f] + [(("Пифагорын теорем", "Pythagorean theorem"), "other-function", ("Энэ теоремд хоёр тал мэдэх хэрэгтэй. Энд ганц тал мэдэгдэж байна.", "That theorem needs two known sides. Here only one is known."))],
              (f"Өгсөн тал нь {who[0][0]}, олох тал нь {who[0][1]}. Энэ хоёрыг {FN[f][0]} холбоно.", f"The given side is {who[1][0]} and the unknown one is {who[1][1]}. The {FN[f][1]} links these two."),
              ("Мэдэгдэж байгаа тал ба $x$ нь өнцгийн хувьд ямар талууд вэ?", "What are the known side and $x$ called for this angle?"), {"c": [z(f"9*cos(pi*{a}/180)/9", f"cos(pi*{a}/180)")], "t": [z(f"7/(7/tan(pi*{a}/180))", f"tan(pi*{a}/180)")], "s": [z(f"4/(4/sin(pi*{a}/180))", f"sin(pi*{a}/180)")]}[f], fig=fig)


@D_.kind("figure", 2, [("~A = \\frac{CH}{AH} = \\frac{x}{CH}", "HB", ("AH", "BC", "AC"), "CHB"), ("\\cos A = \\frac{AH}{AC} = \\frac{x}{BC}", "CH", ("HB", "AB", "AC"), "CHB"), ("\\sin A = \\frac{CH}{AC} = \\frac{x}{AB}", "BC", ("AC", "CH", "HB"), "ABC")])
def _(eq, ans, wr, tri):
    P0 = {"A": (0, 0), "B": (25, 0), "C": (16, 12), "H": (16, 0)}
    ok(an(P0["C"], P0["A"], P0["B"]), 90)
    ln = {"CH": 12, "AH": 16, "HB": 9, "AC": 20, "BC": 15, "AB": 25}
    fig = geo_fig(P0, [seg("A", "H"), seg("H", "B"), seg("B", "C"), seg("C", "A"), seg("C", "H"), ang("C", "A", "B", right=True), ang("H", "C", "B", right=True)], show="ABCH", height=170)
    k = {"~": "tan", "\\s": "sin", "\\c": "cos"}[eq[:2] if eq[0] == "\\" else "~"]
    same = ("$\\angle HCB = 90^\\circ - \\angle B = \\angle A$ тул $CHB$ гурвалжинд ", "$\\angle HCB = 90^\\circ - \\angle B = \\angle A$, so in triangle $CHB$ ") if tri == "CHB" else ("$ABC$ гурвалжинд $A$ өнцгийн ", "In triangle $ABC$, for angle $A$, ")
    say = {"HB": ("$C$ өнцгийн эсрэг орших катет нь $HB$, налсан катет нь $CH$.", "the leg opposite angle $C$ is $HB$ and the adjacent leg is $CH$."), "CH": ("$C$ өнцөгт налсан катет нь $CH$, гипотенуз нь $BC$.", "the leg adjacent to angle $C$ is $CH$ and the hypotenuse is $BC$."), "BC": ("эсрэг орших катет нь $BC$, гипотенуз нь $AB$.", "the opposite leg is $BC$ and the hypotenuse is $AB$.")}[ans]
    den = eq.split("{")[-1][:-1]
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $CH$ нь гипотенузад буулгасан өндөр. ${eq}$ тэнцэтгэлийн $x$ ямар хэрчмийн урт вэ? Хэрчмийн нэрийг бичээрэй.", f"In triangle $ABC$, $\\angle C = 90^\\circ$ and $CH$ is the altitude to the hypotenuse. In the equality ${eq}$, $x$ is the length of a segment. Write the name of that segment.",
              f"${ans}$", [(f"${q}$", "other-function", (f"$\\frac{{{q}}}{{{den}}}$ нь өөр утгатай. $A$ өнцөгтэй тэнцүү өнцөг бүхий гурвалжныг олоод талуудыг нь нэрлээрэй.", f"$\\frac{{{q}}}{{{den}}}$ has another value. Find the triangle with an angle equal to $A$ and name its sides.")) for q in wr],
              (same[0] + say[0], same[1] + say[1]), ("Зурагт төстэй гурван тэгш өнцөгт гурвалжин бий. $A$ өнцөгтэй тэнцүү өнцгийг олоорой.", "There are three similar right triangles in the figure. Look for an angle equal to $A$."),
              [z(f"{k}(atan(Rational(3,4)))", Q(ln[ans], ln[den])), *(f"Ne(Rational({ln[q]},{ln[den]}), Rational({ln[ans]},{ln[den]}))" for q in wr)], fig=fig)


@D_.kind("figure", 2, [(4, 3, 9), (12, 5, 10), (8, 15, 45)])
def _(ae, de, bc):
    ad = int(math.hypot(ae, de))
    ab, ac = Q(bc * ad, de), Q(bc * ae, de)
    al = math.degrees(math.atan2(de, ae))
    P0 = {"A": (0, 0), "E": (ae, 0), "B": (float(ab), 0), "D": (ae, de), "C": pol((0, 0), float(ac), al)}
    assert ad < ac and ae < ab
    ok(an(P0["C"], P0["A"], P0["B"]), 90), ok(dist(P0["C"], P0["B"]), bc)
    fig = geo_fig(P0, [seg("A", "E", str(ae)), seg("E", "B"), seg("B", "C", str(bc)), seg("C", "D"), seg("D", "A"), seg("D", "E", str(de)), ang("C", "A", "B", right=True), ang("E", "B", "D", right=True)], show="ABCDE", height=190)
    return PT("Зурагт $\\angle C = 90^\\circ$, $DE \\perp AB$. Өгсөн уртуудаар $AB$-г олоорой.", "In the figure $\\angle C = 90^\\circ$ and $DE \\perp AB$. Use the lengths given there to find $AB$.",
              n(ab), [(n(ac), "not-asked", ("Энэ нь $AC$ катет.", "That is the leg $AC$.")), (n(Q(bc * ad, ae)), "other-function", ("$BC$ нь $A$ өнцгийн эсрэг оршино. Косинус биш, синус хэрэглэнэ.", "$BC$ is opposite angle $A$. Use the sine, not the cosine.")), (n(ad), "not-asked", ("Энэ нь $AD$, жижиг гурвалжны гипотенуз.", "That is $AD$, the hypotenuse of the small triangle.")), (n(bc + ae), "arith")],
              (f"$AD = \\sqrt{{{ae*ae} + {de*de}}} = {ad}$, $\\sin A = \\frac{{{de}}}{{{ad}}}$. $ABC$ гурвалжинд $\\frac{{{bc}}}{{AB}} = \\frac{{{de}}}{{{ad}}}$, $AB = {ab}$.", f"$AD = \\sqrt{{{ae*ae} + {de*de}}} = {ad}$ and $\\sin A = \\frac{{{de}}}{{{ad}}}$. In triangle $ABC$, $\\frac{{{bc}}}{{AB}} = \\frac{{{de}}}{{{ad}}}$, so $AB = {ab}$."),
              ("$A$ өнцгийн синус хоёр гурвалжинд ижил утгатай.", "The sine of angle $A$ is the same in both triangles."), [f"Eq(Rational({de},{ad}), Rational({bc},{ab}))"], fig=fig)


@D_.kind("reverse", 2, [(2, 10), (3, 20), (2, 15)])
def _(k, c):
    b = c / sp.sqrt(k * k + 1)
    e = Q(c * c, k * k + 1)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $AB = {c}$, $\\sin A = {k}\\cos A$. Богино катетыг хураангуй язгуур хэлбэрээр олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $AB = {c}$ and $\\sin A = {k}\\cos A$. Find the shorter leg in simplest radical form.",
              n(b), [(n(k * b), "not-asked", ("Энэ нь урт катет.", "That is the longer leg.")), (n(Q(c, k + 1)), "added", ("Катетуудын нийлбэрийг гипотенузтай тэнцүүлжээ. Квадратуудыг нь нэмнэ.", "The legs were made to add up to the hypotenuse. Add their squares.")), (n(e), "no-root")],
              (f"$\\frac{{BC}}{{AB}} = {k} \\cdot \\frac{{AC}}{{AB}}$ тул $BC = {k}AC$. $AC = x$ гэвэл $x^2 + {k*k}x^2 = {c*c}$, $x^2 = {e}$, $x = {L(b)}$.", f"$\\frac{{BC}}{{AB}} = {k} \\cdot \\frac{{AC}}{{AB}}$ gives $BC = {k}AC$. Let $AC = x$. Then $x^2 + {k*k}x^2 = {c*c}$, $x^2 = {e}$, $x = {L(b)}$."),
              ("$\\sin A$, $\\cos A$-г талуудын харьцаагаар бичээрэй.", "Write $\\sin A$ and $\\cos A$ as ratios of sides."), [z(f"({b})**2*(1+{k}**2)", c * c)])


@D_.kind("compare", 3, [(("\\sin 25^\\circ", "\\cos 25^\\circ", "~50^\\circ"), 0), (("\\cos 50^\\circ", "\\sin 50^\\circ", "~45^\\circ"), 1), (("\\cos 70^\\circ", "\\sin 70^\\circ", "~70^\\circ"), 2)])
def _(t, i):
    a, b, c = t
    num = lambda s: (lambda f, v: getattr(math, f)(math.radians(v)))({"~": "tan", "\\sin": "sin", "\\cos": "cos"}["~" if s[0] == "~" else s[:4]], int(re.search(r"\d+", s)[0]))
    assert num(a) < num(b) < num(c)
    ch = lambda *q: "$" + " < ".join(q) + "$"
    say = [(f"$25^\\circ < 45^\\circ$ тул эсрэг орших катет налсан катетаас богино: ${a} < {b}$. Хоёулаа $1$-ээс бага, харин ${c} > ~45^\\circ = 1$.", f"$25^\\circ < 45^\\circ$, so the opposite leg is shorter than the adjacent one: ${a} < {b}$. Both are less than $1$, but ${c} > ~45^\\circ = 1$."),
           (f"$50^\\circ > 45^\\circ$ тул эсрэг орших катет налсан катетаас урт: ${a} < {b}$. Хоёулаа $1$-ээс бага, харин ${c} = 1$.", f"$50^\\circ > 45^\\circ$, so the opposite leg is longer than the adjacent one: ${a} < {b}$. Both are less than $1$, but ${c} = 1$."),
           (f"$70^\\circ > 45^\\circ$ тул эсрэг орших катет налсан катетаас урт: ${a} < {b}$. Хоёулаа $1$-ээс бага, харин ${c} > ~45^\\circ = 1$.", f"$70^\\circ > 45^\\circ$, so the opposite leg is longer than the adjacent one: ${a} < {b}$. Both are less than $1$, but ${c} > ~45^\\circ = 1$.")][i]
    s3 = [(c, a, b), (b, a, c), (b, c, a)][i]
    bad1 = ("Өнцгийг $45^\\circ$-тай жишээд аль катет урт болохыг хараарай.", "Compare the angle with $45^\\circ$ and see which leg is longer.")
    bad2 = ("Синус, косинус $1$-ээс бага. Тангенсийг $1$-тэй жишээрэй.", "A sine or cosine is less than $1$. Compare the tangent with $1$.")
    return PT(f"${s3[0]}$, ${s3[1]}$, ${s3[2]}$ тоонуудыг тооны машингүйгээр жишиж, өсөх дарааллаар $<$ тэмдгээр холбож бичээрэй.", f"Compare ${s3[0]}$, ${s3[1]}$ and ${s3[2]}$ without a calculator. Write them in increasing order, joined by $<$ signs.",
              ch(a, b, c), [(ch(b, a, c), "arith", bad1), (ch(a, c, b), "arith", bad2), (ch(c, a, b), "arith", bad2)], say,
              ("Гипотенуз нь $1$ байх тэгш өнцөгт гурвалжин төсөөлөөрэй.", "Imagine a right triangle with hypotenuse $1$."), [f"N({num(b)}-({num(a)})) > 0", f"N({num(c)}-({num(b)})) > 0"])


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Харьцаагаар тал ба өнцөг олох", "Finding sides and angles with ratios"),
          ("Мэдэгдэж байгаа ба олох талыг холбох харьцааг бичээд тэгшитгэл шиг бодоорой.", "Write the ratio that links the known and the unknown side, then solve it like an equation."),
          ("Нэг тал ба хурц өнцгөөр бусад талыг, хоёр талаар өнцгийг олох.", "Find the other sides from one side and an acute angle, and an angle from two sides."),
          ("Үл мэдэгдэх тал хүртвэрт байвал үржүүлж, хуваарьт байвал хуваана.", "Multiply when the unknown side is in the numerator, divide when it is in the denominator."))


@E_.kind("figure", 1, [(30, 14, "c", 0), (60, 6, "t", 150), (45, 10, "s", 240)])
def _(a, k, f, w):
    v = {"s": SIN, "c": COS, "t": TAN}[f][a] * k
    hyp = float(k) if f != "t" else k / math.cos(math.radians(a))
    lab = {"c": (str(k), None, "x"), "t": (None, "x", str(k)), "s": (str(k), "x", None)}[f]
    fig = rtri(a, hyp, lab, w, mark=f"{a}°")
    name = {"s": "\\sin ", "c": "\\cos ", "t": "~"}[f]
    who = {"s": ("эсрэг орших катет, мэдэгдэж байгаа нь гипотенуз", "the opposite leg and the known side is the hypotenuse"), "c": ("налсан катет, мэдэгдэж байгаа нь гипотенуз", "the adjacent leg and the known side is the hypotenuse"), "t": ("эсрэг орших катет, мэдэгдэж байгаа нь налсан катет", "the opposite leg and the known side is the adjacent leg")}[f]
    wrong = [SIN[a] * k, COS[a] * k, TAN[a] * k, k / SIN[a], k / COS[a], k / TAN[a]]
    return PT("Зурагт $\\angle C = 90^\\circ$. $x$-ийн яг утгыг олоорой.", "In the figure $\\angle C = 90^\\circ$. Find the exact value of $x$.",
              n(v), [(n(q), "other-function") for q in wrong if sp.simplify(q - v) != 0] + [(n(q), "special") for q in (k * r3 / 2, sp.Rational(k, 2)) if sp.simplify(q - v) != 0],
              (f"$x$ нь {who[0]}: $\\frac{{x}}{{{k}}} = {name}{a}^\\circ$. $x = {k} \\cdot {L(v/k)} = {L(v)}$.", f"$x$ is {who[1]}: $\\frac{{x}}{{{k}}} = {name}{a}^\\circ$. So $x = {k} \\cdot {L(v/k)} = {L(v)}$."),
              ("$x$ нь өгсөн өнцгийн эсрэг орших катет уу, налсан катет уу?", "Is $x$ opposite the given angle or adjacent to it?"), [z(f"{k}*" + deg({"s": "sin", "c": "cos", "t": "tan"}[f], a), v)], fig=fig)


@E_.kind("figure", 2, [("t", 40, "0.84", 21, 90), ("s", 37, "0.6", 12, 0), ("c", 41, "0.75", 18, 200)])
def _(f, a, val, k, w):
    v = Q(val)
    x = k / v
    assert abs(getattr(math, {"s": "sin", "c": "cos", "t": "tan"}[f])(math.radians(a)) - float(v)) < 0.006
    lab = {"t": (None, str(k), "x"), "s": ("x", str(k), None), "c": ("x", None, str(k))}[f]
    hyp = {"t": k / math.sin(math.radians(a)), "s": k / math.sin(math.radians(a)), "c": k / math.cos(math.radians(a))}[f]
    fig = rtri(a, hyp, lab, w, mark=f"{a}°")
    name = {"s": "\\sin ", "c": "\\cos ", "t": "~"}[f]
    return PT(f"${name}{a}^\\circ \\approx {val}$ гэж аваад зургийн $x$-ийг олоорой.", f"Take ${name}{a}^\\circ \\approx {val}$ and find $x$ in the figure.",
              n(x), [(f"${dec(k*v)}$", "multiplied"), (n(x * 10), "decimal"), (f"${dec(x/10)}$", "decimal"), (n(x - k), "arith")],
              (f"${name}{a}^\\circ = \\frac{{{k}}}{{x}}$ тул $x = \\frac{{{k}}}{{{val}}} = {x}$.", f"${name}{a}^\\circ = \\frac{{{k}}}{{x}}$, so $x = \\frac{{{k}}}{{{val}}} = {x}$."),
              ("Харьцааг бичихэд $x$ хуваарьт гарна.", "When you write the ratio, $x$ stands in the denominator."), [f"Eq({k}/{S_(v)}, {x})"], fig=fig)


@E_.kind("reverse", 2, [(30, "BC", 5, "AC", 5 * r3, "t", 0), (45, "AC", 6 * r2, "AB", 12, "c", 130), (60, "BC", 4 * r3, "AC", 4, "t", 270)])
def _(a, s1, v1, s2, v2, f, w):
    k = sp.radsimp(v1 / v2)
    ok({"t": TAN, "c": COS}[f][a], k)
    lab = tuple(tx({s1: v1, s2: v2}[q]) if q in (s1, s2) else None for q in ("AB", "BC", "AC"))
    hyp = float(v2) if s2 == "AB" else float(v2) / math.cos(math.radians(a))
    fig = rtri(a, hyp, lab, w)
    name = {"c": "\\cos ", "t": "~"}[f]
    return PT("Зурагт $\\angle C = 90^\\circ$. $\\angle A$-г градусаар олоорой.", "In the figure $\\angle C = 90^\\circ$. Find $\\angle A$ in degrees.",
              d(a), [(d(90 - a), "other-function", ("Энэ нь $\\angle B$. Харьцааг $A$ өнцгийн хувьд бичээрэй.", "That is $\\angle B$. Write the ratio for angle $A$.")) if a != 45 else (d(30), "special"), (d({30: 45, 45: 60, 60: 45}[a]), "special"), (d({30: 15, 45: 90, 60: 90}[a]), "arith", (f"${name}A$-гийн утга ${L(k)}$. Ийм утгатай онцгой өнцгийг олоорой.", f"${name}A$ equals ${L(k)}$. Find the special angle with that value."))],
              (f"${name}A = \\frac{{{s1}}}{{{s2}}} = {L(k)}$ тул $\\angle A = {a}^\\circ$.", f"${name}A = \\frac{{{s1}}}{{{s2}}} = {L(k)}$, so $\\angle A = {a}^\\circ$."),
              ("Өгсөн хоёр талыг $A$ өнцгийн хувьд нэрлээд харьцааг нь бичээрэй.", "Name the two given sides for angle $A$ and write their ratio."), [z(deg({"c": "cos", "t": "tan"}[f], a), k)], fig=fig)


@E_.kind("find-the-mistake", 2, [(20, 35, "0.57", "0.82"), (10, 50, "0.77", "0.64"), (50, 20, "0.34", "0.94")])
def _(c, a, s, co):
    x, y = Q(s) * c, Q(co) * c
    assert abs(math.sin(math.radians(a)) - float(s)) < 0.006 and abs(math.cos(math.radians(a)) - float(co)) < 0.006
    N = lambda v: f"${dec(v)}$"
    fig = rtri(a, c, (str(c), None, None), 0, mark=f"{a}°")
    return PT(f"$\\sin {a}^\\circ \\approx {s}$, $\\cos {a}^\\circ \\approx {co}$. Номин зургаас $BC = {c}\\cos {a}^\\circ \\approx {dec(y)}$ гэж олов. Түүний алдааг засаж, $BC$-г аравтын бутархай эсвэл бүхэл тоогоор бичээрэй.", f"$\\sin {a}^\\circ \\approx {s}$ and $\\cos {a}^\\circ \\approx {co}$. From the figure Nomin gets $BC = {c}\\cos {a}^\\circ \\approx {dec(y)}$. Correct her mistake and write $BC$ as a decimal or a whole number.",
              N(x), [(N(y), "other-function", (f"Энэ нь $AC$. $BC$ нь ${a}^\\circ$ өнцгийн эсрэг оршино.", f"That is $AC$. $BC$ is opposite the ${a}^\\circ$ angle.")), (N(c - y), "added", ("Катетуудын нийлбэр гипотенузтай тэнцүү биш.", "The legs do not add up to the hypotenuse.")), (N(x / 10), "decimal", ("Үржүүлэхдээ таслалын байрыг алджээ.", "The decimal point is in the wrong place after multiplying.")), (N(x / 2), "arith")],
              (f"$BC$ нь ${a}^\\circ$ өнцгийн эсрэг орших катет, $AB$ нь гипотенуз. $BC = {c}\\sin {a}^\\circ \\approx {c} \\cdot {s} = {dec(x)}$.", f"$BC$ is opposite the ${a}^\\circ$ angle and $AB$ is the hypotenuse. $BC = {c}\\sin {a}^\\circ \\approx {c} \\cdot {s} = {dec(x)}$."),
              (f"$BC$ нь ${a}^\\circ$ өнцгийн хувьд ямар катет вэ?", f"Which leg is $BC$ for the ${a}^\\circ$ angle?"), [f"Eq({c}*{S_(s)}, {S_(x)})"], fig=fig)


@E_.kind("multi-step", 2, [(74, 20, "0.6"), (80, 25, "0.64"), (50, 50, "0.42")])
def _(a, l, s):
    x = 2 * l * Q(s)
    half = a // 2
    assert abs(math.sin(math.radians(half)) - float(s)) < 0.006
    P0 = {"B": pol((0, 0), l, 270 - half), "A": (0, 0), "C": pol((0, 0), l, 270 + half)}
    fig = geo_fig(P0, [seg("A", "B", str(l)), seg("A", "C", str(l)), seg("B", "C"), ang("A", "B", "C", f"{a}°")], show="ABC", height=180)
    return PT(f"$ABC$ гурвалжинд $AB = AC = {l}$, $\\angle A = {a}^\\circ$. $\\sin {half}^\\circ \\approx {s}$ гэж аваад $BC$ суурийг олоорой.", f"In triangle $ABC$, $AB = AC = {l}$ and $\\angle A = {a}^\\circ$. Take $\\sin {half}^\\circ \\approx {s}$ and find the base $BC$.",
              n(x), [(n(x / 2), "not-asked", ("Энэ нь суурийн хагас.", "That is half of the base.")), (n(2 * l), "added", ("Энэ нь хоёр хажуу талын нийлбэр. Суурь түүнээс богино.", "That is the sum of the two equal sides. The base is shorter.")), (n(x * 2), "arith", ("Суурийг хоёр дахин илүү авчээ. Өндөр суурийг хоёр хэсэг болгоно, дөрөв биш.", "The base came out twice too long. The altitude cuts it into two parts, not four.")), (n(l), "special", ("Суурь хажуу талтай зөвхөн оройн өнцөг $60^\\circ$ үед тэнцүү.", "The base equals the other sides only when the angle at the top is $60^\\circ$."))],
              (f"$AH$ өндөр оройн өнцөг ба суурийг таллан хуваана. $BH = {l}\\sin {half}^\\circ \\approx {L(x/2)}$, $BC = 2BH = {L(x)}$.", f"The altitude $AH$ cuts the angle at the top and the base in half. $BH = {l}\\sin {half}^\\circ \\approx {L(x/2)}$, so $BC = 2BH = {L(x)}$."),
              ("$A$ оройгоос өндөр буулгаарай.", "Draw the altitude from $A$."), [f"Eq(2*{l}*{S_(s)}, {x})"], fig=fig)


@E_.kind("multi-step", 2, [(12, 8, 150), (10, 6, 120), (9, 8, 135)])
def _(b, s, a):
    ac = 180 - a
    h = s * SIN[a]
    S = b * h
    P0 = {"A": (0, 0), "D": (b, 0), "B": pol((0, 0), s, a)}
    P0["C"] = (P0["B"][0] + b, P0["B"][1])
    fig = geo_fig(P0, [seg("A", "B", str(s)), seg("B", "C"), seg("C", "D"), seg("A", "D", str(b)), ang("A", "B", "D", f"{a}°")], show="ABCD", height=160)
    return PT(f"$ABCD$ параллелограммд $AD = {b}$, $AB = {s}$, $\\angle A = {a}^\\circ$. Талбайн яг утгыг олоорой.", f"In parallelogram $ABCD$, $AD = {b}$, $AB = {s}$ and $\\angle A = {a}^\\circ$. Find its exact area.",
              n(S), [(n(b * s), "other-function", ("Хоёр талыг шууд үржүүлжээ. Өндөр нь хажуу талаас богино.", "The two sides were multiplied. The height is shorter than the slanted side.")), (n(S / 2), "forgot-half", ("Параллелограммын талбайд хагас үржигдэхүүн байхгүй.", "The area of a parallelogram has no factor of one half.")), (n(b * s * COS[ac]), "other-function", ("Синусын оронд косинус авчээ. Өндөр нь өнцгийн эсрэг оршино.", "The cosine was used in place of the sine. The height is opposite the angle.")), (n(h), "not-asked", ("Энэ нь өндөр. Түүнийг сууриар үржүүлнэ.", "That is the height. Multiply it by the base."))],
              (f"$A$-гийн хажуугийн өнцөг $180^\\circ - {a}^\\circ = {ac}^\\circ$. $AD$ шулуун руу буулгасан өндөр ${s}\\sin {ac}^\\circ = {L(h)}$. Талбай ${b} \\cdot {L(h)} = {L(S)}$.", f"The angle next to $A$ is $180^\\circ - {a}^\\circ = {ac}^\\circ$. The height to line $AD$ is ${s}\\sin {ac}^\\circ = {L(h)}$. The area is ${b} \\cdot {L(h)} = {L(S)}$."),
              ("$DA$-г $A$-аас цааш үргэлжлүүлж, $B$-ээс өндөр буулгаарай.", "Extend $DA$ beyond $A$ and draw the height from $B$."), [z(f"{b}*{s}*" + deg("sin", a), S)], fig=fig)


@E_.kind("multi-step", 3, [(5, 60, 45), (4, 60, 30), (6, 45, 45)])
def _(b, p, q):
    ac = b / COS[p]
    ad = sp.radsimp(ac / COS[q])
    P0 = {"A": (0, 0), "B": (b, 0), "C": pol((0, 0), float(ac), p), "D": pol((0, 0), float(ad), p + q)}
    ok(an(P0["B"], P0["A"], P0["C"]), 90), ok(an(P0["C"], P0["A"], P0["D"]), 90)
    fig = geo_fig(P0, [seg("A", "B", str(b)), seg("B", "C"), seg("A", "C"), seg("C", "D"), seg("D", "A"), ang("B", "A", "C", right=True), ang("C", "A", "D", right=True), ang("A", "B", "C", f"{p}°"), ang("A", "C", "D", f"{q}°")], show="ABCD", height=200)
    return PT("Зурагт $\\angle ABC = \\angle ACD = 90^\\circ$. $AD$-ийн яг утгыг олоорой.", "In the figure $\\angle ABC = \\angle ACD = 90^\\circ$. Find the exact length of $AD$.",
              n(ad), [(n(ac), "not-asked", ("Энэ нь $AC$. Нэг алхам үлдсэн.", "That is $AC$. One step is left.")), (n(ac * COS[q]), "multiplied", ("$AD$ нь хоёр дахь гурвалжны гипотенуз. $AC$-г косинуст хуваана.", "$AD$ is the hypotenuse of the second triangle. Divide $AC$ by the cosine.")), (n(b * COS[p] / COS[q]), "multiplied", ("$AC$ нь эхний гурвалжны гипотенуз. $AB$-г косинуст хуваана.", "$AC$ is the hypotenuse of the first triangle. Divide $AB$ by the cosine.")), (n(2 * ac), "special"), (n(ac * r3), "special")],
              (f"$AC = \\frac{{{b}}}{{\\cos {p}^\\circ}} = {L(ac)}$. $AD = \\frac{{AC}}{{\\cos {q}^\\circ}} = {L(ad)}$.",) * 2, ("Хоёр гурвалжны нийтлэг тал $AC$-г эхэлж олоорой.", "Find $AC$ first. Both triangles share it."), [z(f"({ad})*" + deg("cos", p) + "*" + deg("cos", q), b)], fig=fig)


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Дээшээ ба доошоо харах өнцөг", "Angles of elevation and depression"),
          ("Хэвтээ шугамыг зураад өнцгийг түүнээс хэмжээрэй. Дараа нь тэгш өнцөгт гурвалжныг олно.", "Draw the horizontal line and measure the angle from it. Then find the right triangle."),
          ("Өндөр, зай, налуугийн бодлогыг тэгш өнцөгт гурвалжнаар загварчлан бодох.", "Model heights, distances and slopes with right triangles."),
          bi(("Дээшээ ба доошоо харах өнцгийг хэвтээ шугамаас хэмжинэ. $~\\alpha = \\frac{\\text{өндөр}}{\\text{зай}}$.", "Elevation and depression are measured from the horizontal. $~\\alpha = \\frac{\\text{height}}{\\text{distance}}$.")))


@F_.kind("reverse", 1, [(30,), (45,), (60,)])
def _(a):
    st = {30: ("Босоо шонгийн сүүдэр шонгоосоо $\\sqrt{3}$ дахин урт байна.", "The shadow of a vertical pole is $\\sqrt{3}$ times as long as the pole."), 45: ("Тэгш газар дээрх босоо шонгийн сүүдрийн урт шонгийн өндөртэй тэнцүү байна.", "On level ground the shadow of a vertical pole is as long as the pole is tall."), 60: ("Босоо шон сүүдрээсээ $\\sqrt{3}$ дахин урт байна.", "A vertical pole is $\\sqrt{3}$ times as long as its shadow.")}[a]
    t = TAN[a]
    why = {30: "\\frac{h}{h\\sqrt{3}} = \\frac{1}{\\sqrt{3}}", 45: "\\frac{h}{h} = 1", 60: "\\frac{s\\sqrt{3}}{s} = \\sqrt{3}"}[a]
    let = {30: ("Шонгийн өндөр $h$ бол сүүдэр $h\\sqrt{3}$.", "If the pole is $h$ tall, the shadow is $h\\sqrt{3}$."), 45: ("Шон ба сүүдэр хоёул $h$.", "The pole and the shadow both measure $h$."), 60: ("Сүүдэр $s$ бол шон $s\\sqrt{3}$.", "If the shadow is $s$, the pole is $s\\sqrt{3}$.")}[a]
    return PT(f"{st[0]} Нарны туяа хэвтээ газартай хэдэн градусын өнцөг үүсгэх вэ?", f"{st[1]} What angle do the sun's rays make with the horizontal ground, in degrees?",
              d(a), [(d(90 - a), "other-function", ("Энэ нь туяа босоо шонтой үүсгэх өнцөг.", "That is the angle between the rays and the vertical pole.")) if a != 45 else (d(30), "special"), (d(60 if a == 45 else 45), "special"), (d(90), "arith", ("$90^\\circ$ үед сүүдэр байхгүй.", "At $90^\\circ$ there is no shadow."))],
              (f"{let[0]} $~\\alpha = {why}$ тул $\\alpha = {a}^\\circ$.", f"{let[1]} $~\\alpha = {why}$, so $\\alpha = {a}^\\circ$."),
              ("Шон ба сүүдэр катет болох тэгш өнцөгт гурвалжин зураарай.", "Draw the right triangle whose legs are the pole and the shadow."), [z(deg("tan", a), t)])


@F_.kind("modelling", 2, [(500, 60), (400, 35), (300, 47)])
def _(l, h):
    T = {4: "0.070", 5: "0.087", 6: "0.105", 7: "0.122", 8: "0.139", 9: "0.156"}
    for k, v in T.items():
        assert abs(math.sin(math.radians(k)) - float(v)) < 0.0006
    s = Q(h, l)
    a = min(T, key=lambda k: abs(float(T[k]) - float(s)))
    ok(round(math.degrees(math.asin(h / l))), a)
    head = lambda x: table([x, *(f"${k}^\\circ$" for k in T)], [["$\\sin \\alpha$", *(f"${v}$" for v in T.values())]])
    val = f"= {dec(s)}" if s.q in (5, 25, 80, 40) else f"\\approx {round(float(s), 3)}"
    others = sorted((k for k in T if k != a), key=lambda k: abs(k - a))
    return PT(f"Уулын зам тогтмол налуутай. Замаар ${l}$ м явахад ${h}$ м өгсөнө. Замын хэвтээтэй үүсгэх $\\alpha$ өнцгийг хүснэгтээр бүхэл градус хүртэл олоорой.{head('$\\alpha$')}", f"A mountain road has a constant slope. Going ${l}$ m along the road takes you ${h}$ m higher. Use the table to find the angle $\\alpha$ between the road and the horizontal, to the nearest degree.{head('$\\alpha$')}",
              d(a), [(d(others[0]), "arith", (f"$\\sin {others[0]}^\\circ \\approx {T[others[0]]}$. Замын харьцаанд ойр боловч хамгийн ойр нь биш.", f"$\\sin {others[0]}^\\circ \\approx {T[others[0]]}$. That is close to the ratio for the road, but not the closest.")), (d(others[1]), "arith", (f"$\\sin {others[1]}^\\circ \\approx {T[others[1]]}$. Өндрийг замын уртад хуваасан тоотой дахин жишээрэй.", f"$\\sin {others[1]}^\\circ \\approx {T[others[1]]}$. Compare it again with the height divided by the length of the road.")), (d(others[-1]), "arith", (f"$\\sin {others[-1]}^\\circ \\approx {T[others[-1]]}$. Өндрийг замын уртад хуваагаарай.", f"$\\sin {others[-1]}^\\circ \\approx {T[others[-1]]}$. Divide the height by the length of the road."))],
              (f"Зам нь гипотенуз: $\\sin \\alpha = \\frac{{{h}}}{{{l}}} {val}$. Хүснэгтэд хамгийн ойр нь ${T[a]}$, $\\alpha \\approx {a}^\\circ$.", f"The road is the hypotenuse: $\\sin \\alpha = \\frac{{{h}}}{{{l}}} {val}$. The closest value in the table is ${T[a]}$, so $\\alpha \\approx {a}^\\circ$."),
              ("Замын урт нь гипотенуз, катет биш.", "The length of the road is the hypotenuse, not a leg."), [f"Abs({T[a]}-Rational({h},{l})) < Abs({T[others[0]]}-Rational({h},{l}))", f"Abs({T[a]}-Rational({h},{l})) < Abs({T[others[1]]}-Rational({h},{l}))"])


@F_.kind("modelling", 2, [(45, 60, 30), (30, 45, 30), (60, 60, 45)])
def _(h, p, q):
    a, b = sp.radsimp(h / TAN[p]), sp.radsimp(h / TAN[q])
    x = b - a
    P0 = {"H": (0, 0), "T": (0, h), "A": (float(a), 0), "B": (float(b), 0), "g": (float(b), h)}
    ok(an(P0["T"], P0["g"], P0["A"]), p), ok(an(P0["T"], P0["g"], P0["B"]), q)
    fig = geo_fig(P0, [seg("T", "H", str(h)), seg("H", "A"), seg("A", "B", "x"), seg("T", "A"), seg("T", "B"), seg("T", "g", dashed=True), ang("H", "A", "T", right=True)], show="HTAB", height=170)
    return PT(f"${h}$ м өндөр $TH$ цамхагийн $T$ оройгоос нэг чигт зогссон хоёр машиныг харахад доошоо харах өнцөг нь $A$ машиных ${p}^\\circ$, $B$ машиных ${q}^\\circ$ байв. Хоёр машины хоорондох зайн яг утгыг метрээр олоорой.", f"From the top $T$ of a tower $TH$ that is ${h}$ m tall, two cars are seen in the same direction. The angle of depression is ${p}^\\circ$ for car $A$ and ${q}^\\circ$ for car $B$. Find the exact distance between the cars, in meters.",
              n(x), [(n(b), "one-part", ("Энэ нь цамхагаас холын машин хүртэлх зай.", "That is the distance from the tower to the farther car.")), (n(a), "one-part", ("Энэ нь цамхагаас ойрын машин хүртэлх зай.", "That is the distance from the tower to the nearer car.")), (n(a + b), "added", ("Машинууд нэг талд байгаа тул зайнуудыг хасна.", "The cars are on the same side, so subtract the distances.")), (n(h * TAN[p] + h * TAN[q]), "other-function")],
              (f"Машинаас орой руу дээшээ харах өнцөг нь ${p}^\\circ$, ${q}^\\circ$. $HA = \\frac{{{h}}}{{~{p}^\\circ}} = {L(a)}$, $HB = \\frac{{{h}}}{{~{q}^\\circ}} = {L(b)}$. Зай ${L(x)}$ м.", f"The angles of elevation from the cars are ${p}^\\circ$ and ${q}^\\circ$. $HA = \\frac{{{h}}}{{~{p}^\\circ}} = {L(a)}$ and $HB = \\frac{{{h}}}{{~{q}^\\circ}} = {L(b)}$. The distance is ${L(x)}$ m."),
              ("$A$, $B$ цэгээс $T$ рүү дээшээ харах өнцгүүд хэд вэ?", "What are the angles of elevation of $T$ from $A$ and $B$?"), [z(f"{h}/" + deg("tan", q) + f"-{h}/" + deg("tan", p), x)], fig=fig)


@F_.kind("modelling", 2, [(30, 45, 30), (24, 30, 45), (18, 60, 45)])
def _(w, u, v):
    a, b = w * TAN[u], w * TAN[v]
    x = a + b
    P0 = {"e": (0, 0), "A": (0, float(b)), "K": (w, float(b)), "F": (w, 0), "T": (w, float(x))}
    ok(an(P0["A"], P0["K"], P0["T"]), u), ok(an(P0["A"], P0["K"], P0["F"]), v)
    fig = geo_fig(P0, [seg("e", "A"), seg("e", "F", str(w)), seg("F", "K"), seg("K", "T"), seg("A", "K", dashed=True), seg("A", "T"), seg("A", "F"), ang("A", "K", "T", f"{u}°"), ang("A", "K", "F", f"{v}°"), ang("K", "A", "T", right=True)], show="ATF", height=200)
    return PT(f"Хоёр байшингийн хоорондох зай ${w}$ м. Нэгнийх нь дээврийн $A$ цэгээс нөгөөгийнх нь $T$ оройг ${u}^\\circ$ өнцгөөр дээшээ, $F$ суурийг ${v}^\\circ$ өнцгөөр доошоо харна. $TF$ өндрийн яг утгыг метрээр олоорой.", f"Two buildings stand ${w}$ m apart. From a point $A$ on the roof of one, the angle of elevation of the top $T$ of the other is ${u}^\\circ$ and the angle of depression of its foot $F$ is ${v}^\\circ$. Find the exact height $TF$, in meters.",
              n(x), [(n(a), "one-part", ("Энэ нь зөвхөн $A$ цэгийн түвшнээс дээш орших хэсэг.", "That is only the part above the level of $A$.")), (n(b), "one-part", ("Энэ нь зөвхөн $A$ цэгийн түвшнээс доош орших хэсэг.", "That is only the part below the level of $A$.")), (n(sp.radsimp(w / TAN[u] + w / TAN[v])), "other-function", ("Тангенсийг урвуугаар нь авчээ. Өндөр нь өнцгийн эсрэг оршино.", "The tangent was used upside down. The height is opposite the angle.")), (n(2 * w), "special")],
              (f"$A$ цэгийн хэвтээ шугамаас дээш ${w} \\cdot ~{u}^\\circ = {L(a)}$ м, доош ${w} \\cdot ~{v}^\\circ = {L(b)}$ м. $TF = {L(x)}$ м.", f"Above the horizontal through $A$ there are ${w} \\cdot ~{u}^\\circ = {L(a)}$ m, below it ${w} \\cdot ~{v}^\\circ = {L(b)}$ m. $TF = {L(x)}$ m."),
              ("$A$ цэгийг дайрсан хэвтээ шугам $TF$-ийг хоёр хэсэгт хуваана.", "The horizontal line through $A$ cuts $TF$ into two parts."), [z(f"{w}*" + deg("tan", u) + f"+{w}*" + deg("tan", v), x)], fig=fig)


@F_.kind("modelling", 3, [(20, 60), (15, 30), (10, 45)])
def _(l, a):
    x = 2 * l - 2 * l * COS[a]
    A_, D0 = (0, 0), (2 * l, 0)
    B0, C0 = pol(A_, l, a), pol(D0, l, 180 - a)
    ok(dist(B0, C0), x)
    fig = geo_fig({"A": A_, "D": D0, "B": B0, "C": C0}, [seg("A", "B", str(l), color="accent"), seg("D", "C", str(l), color="accent"), seg("A", "D", dashed=True), seg("B", "C", "x", dashed=True), ang("A", "B", "D", f"{a}°"), ang("D", "A", "C", f"{a}°")], show="ABCD", height=150)
    return PT(f"Гүүр голоороо салж, ${l}$ м урт хоёр тэнцүү хэсэг нь дээш өргөгддөг. Хэсэг бүр хэвтээгээс ${a}^\\circ$ өргөгдөхөд $B$, $C$ үзүүрүүдийн хоорондох зай хэдэн метр болох вэ? Яг утгыг бичээрэй.", f"A bridge opens in the middle, and its two equal halves, each ${l}$ m long, are raised. When each half makes an angle of ${a}^\\circ$ with the horizontal, how far apart are the tips $B$ and $C$, in meters? Give the exact value.",
              n(x), [(n(2 * l * COS[a]), "not-asked", ("Энэ нь хоёр хэсгийн хэвтээ шугам дээр эзлэх уртын нийлбэр. Гүүрний бүтэн уртаас хасна.", "That is how much of the horizontal the two halves cover. Subtract it from the whole length.")) if a != 60 else (n(2 * l), "not-asked", ("Энэ нь гүүрний бүтэн урт.", "That is the whole length of the bridge.")), (n(x / 2), "one-part", ("Энэ нь зөвхөн нэг хэсгийн үүсгэсэн завсар.", "That is the gap made by one half only.")), (n(2 * l - 2 * l * SIN[a]), "other-function") if a != 45 else (n(2 * l - l * r3), "special"), (n(2 * l * SIN[a]), "other-function", ("Синус нь үзүүрийн өндрийг өгнө. Хэвтээ уртыг косинусаар олно.", "The sine gives the height of a tip. The cosine gives the horizontal length."))],
              (f"Хэсэг бүр хэвтээ чиглэлд ${l}\\cos {a}^\\circ = {L(l*COS[a])}$ м эзэлнэ. $BC = {2*l} - 2 \\cdot {L(l*COS[a])} = {L(x)}$ м.", f"Each half covers ${l}\\cos {a}^\\circ = {L(l*COS[a])}$ m of the horizontal. $BC = {2*l} - 2 \\cdot {L(l*COS[a])} = {L(x)}$ m."),
              ("$B$, $C$-ээс $AD$ рүү перпендикуляр буулгаарай.", "Drop perpendiculars from $B$ and $C$ to $AD$."), [z(f"2*{l}-2*{l}*" + deg("cos", a), x)], fig=fig)


@F_.kind("modelling", 3, [(40, 30, 60), (20, 30, 45), (30, 45, 60)])
def _(w, p, q):
    h = sp.radsimp(w / (1 / TAN[p] - 1 / TAN[q]))
    P0 = {"A": (0, 0), "B": (w, 0), "F": (w + float(h / TAN[q]), 0), "T": (w + float(h / TAN[q]), float(h))}
    ok(an(P0["A"], P0["F"], P0["T"]), p), ok(an(P0["B"], P0["F"], P0["T"]), q)
    fig = geo_fig(P0, [seg("A", "B", str(w)), seg("B", "F"), seg("F", "T"), seg("A", "T"), seg("B", "T"), ang("A", "B", "T", f"{p}°"), ang("B", "F", "T", f"{q}°"), ang("F", "B", "T", right=True)], show="ABFT", height=180)
    return PT(f"$A$ цэгээс антенны $T$ оройг ${p}^\\circ$ өнцгөөр дээшээ харна. Антенн руу ${w}$ м ойртоход энэ өнцөг ${q}^\\circ$ болов. Антенны өндрийн яг утгыг метрээр олоорой.", f"From $A$ the angle of elevation of the top $T$ of an antenna is ${p}^\\circ$. After walking ${w}$ m towards it, the angle is ${q}^\\circ$. Find the exact height of the antenna, in meters.",
              n(h), [(n(w * TAN[p]), "one-part", (f"${w}$ м нь $A$ цэгээс антенн хүртэлх бүтэн зай биш.", f"${w}$ m is not the whole distance from $A$ to the antenna.")), (n(w * TAN[q]), "one-part", (f"${w}$ м нь $B$ цэгээс антенн хүртэлх зай биш.", f"${w}$ m is not the distance from $B$ to the antenna.")), (n(h / TAN[q]), "not-asked", ("Энэ нь $BF$ зай.", "That is the distance $BF$.")), (n(Q(w, 2)), "special")],
              (f"$TF = h$ гэвэл $AF = \\frac{{h}}{{~{p}^\\circ}}$, $BF = \\frac{{h}}{{~{q}^\\circ}}$. $AF - BF = {w}$ тул $h\\left({L(1/TAN[p])} - {L(sp.radsimp(1/TAN[q]))}\\right) = {w}$, $h = {L(h)}$.", f"Let $TF = h$. Then $AF = \\frac{{h}}{{~{p}^\\circ}}$ and $BF = \\frac{{h}}{{~{q}^\\circ}}$. Since $AF - BF = {w}$, $h\\left({L(1/TAN[p])} - {L(sp.radsimp(1/TAN[q]))}\\right) = {w}$ and $h = {L(h)}$."),
              ("Өндрийг $h$ гээд $AF$, $BF$-ийг $h$-аар илэрхийлээрэй.", "Call the height $h$ and write $AF$ and $BF$ in terms of $h$."), [z(f"({h})/" + deg("tan", p) + f"-({h})/" + deg("tan", q), w)], fig=fig)


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Синусын ба косинусын теорем", "The sine and cosine theorems"),
         ("Тал ба эсрэг өнцгийн бүтэн хос байвал синусын, хоёр тал ба хоорондох өнцөг эсвэл гурван тал байвал косинусын теорем.", "With a side and its opposite angle use the sine theorem. With two sides and the angle between them, or three sides, use the cosine theorem."),
         ("Дурын гурвалжны тал, өнцөг, талбайг хоёр теоремоор олох.", "Find sides, angles and areas of any triangle with the two theorems."),
         ("$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$, $c^2 = a^2 + b^2 - 2ab\\cos C$, $S = \\frac{1}{2}ab\\sin C$. $R$ нь багтаасан тойргийн радиус.", "$\\frac{a}{\\sin A} = \\frac{b}{\\sin B} = \\frac{c}{\\sin C} = 2R$, $c^2 = a^2 + b^2 - 2ab\\cos C$, $S = \\frac{1}{2}ab\\sin C$. Here $R$ is the radius of the circumscribed circle."))
THM = {"s": ("синус", "sine"), "c": ("косинус", "cosine"), "p": ("Пифагор", "Pythagoras")}


@G.kind("stripped-drill", 1, [(0,), (1,), (2,)])
def _(i):
    if i == 0:
        A0, B0 = (0, 0), (9, 0)
        C0 = pol(A0, 7, 50)
        P0, lab = {"A": A0, "B": B0, "C": C0}, ("9", "x", "7")
        objs, f = [ang("A", "B", "C", "50°")], "c"
        why = ("Хоёр тал ба тэдгээрийн хоорондох өнцөг мэдэгдэж байна. Бүтэн хос алга.", "Two sides and the angle between them are known. No side has its opposite angle.")
        chk = "81+49-126*cos(pi*50/180) > 0"
    elif i == 1:
        a, b = 8, 8 * math.sin(math.radians(70)) / math.sin(math.radians(50))
        P0 = {"A": (0, 0), "C": (b, 0), "B": third((0, 0), (b, 0), 8 * math.sin(math.radians(60)) / math.sin(math.radians(50)), a)}
        ok(an(P0["A"], P0["B"], P0["C"]), 50), ok(an(P0["B"], P0["A"], P0["C"]), 70)
        lab = (None, "8", "x")
        objs, f = [ang("A", "B", "C", "50°"), ang("B", "A", "C", "70°")], "s"
        why = ("$BC = 8$ тал ба түүний эсрэг орших $50^\\circ$ өнцөг бүтэн хос болно.", "The side $BC = 8$ and the opposite angle of $50^\\circ$ make a complete pair.")
        chk = "8*sin(pi*70/180)/sin(pi*50/180) > 8"
    else:
        P0 = {"A": (0, 0), "B": (8, 0), "C": third((0, 0), (8, 0), 7, 6)}
        lab = ("8", "6", "7")
        objs, f = [ang("A", "B", "C", "x")], "c"
        why = ("Гурван тал мэдэгдэж, өнцөг мэдэгдэхгүй байна.", "Three sides are known and no angle is known.")
        chk = "Eq(Rational(64+49-36,2*7*8), Rational(77,112))"
    fig = geo_fig(P0, loop("A", "B", "C", lab=lab) + objs, show="ABC", height=180)
    o = "s" if f == "c" else "c"
    return PT("Зургийн $x$-ийг Пифагорын, синусын, косинусын теоремын алиар нь шууд олох вэ? Пифагор, синус, косинус гэсэн үгийн нэгийг бичээрэй. Бодох шаардлагагүй.", "Which theorem finds $x$ in the figure in one step: the Pythagorean, the sine or the cosine theorem? Write one word: Pythagoras, sine or cosine. Do not calculate.",
              THM[f], [(THM[o], "other-function", ("Синусын теоремд тал ба эсрэг өнцгийн бүтэн хос хэрэгтэй. Энд ийм хос алга.", "The sine theorem needs a side together with its opposite angle. There is no such pair here.") if f == "c" else ("Косинусын теоремд хоёр тал ба хоорондох өнцөг, эсвэл гурван тал хэрэгтэй. Энд ганц тал мэдэгдэж байна.", "The cosine theorem needs two sides and the angle between them, or three sides. Here only one side is known.")), (THM["p"], "test-it", ("Энэ гурвалжинд тэгш өнцөг байхгүй.", "There is no right angle in this triangle.")), (("аль нь ч болохгүй", "none of them"), "arith", ("Гурвалжин бүрэн тодорхойлогдсон тул нэг нь заавал тохирно.", "The triangle is fully determined, so one of them must work."))],
              why, ("Аль нэг тал эсрэг өнцөгтэйгөө хамт мэдэгдэж байна уу?", "Is any side known together with its opposite angle?"), [chk], fig=fig)


@G.kind("direct", 2, [(3, 5, 120), (8, 15, 60), (5, 16, 120)])
def _(a, b, g):
    c = int(math.sqrt(a * a + b * b - 2 * a * b * float(COS[g])) + 1e-9)
    ob = g > 90
    P0 = {"C": (0, 0), "A": (b, 0), "B": pol((0, 0), a, g)}
    ok(dist(P0["A"], P0["B"]), c)
    fig = geo_fig(P0, loop("C", "A", "B", lab=(str(b), None, str(a))) + [ang("C", "A", "B", f"{g}°")], show="ABC", height=160)
    w1 = sp.sqrt(a * a + b * b + (-a * b if ob else a * b))
    ds = ("Мохоо", "obtuse") if ob else ("Хурц", "acute")
    return PT(f"$ABC$ гурвалжинд $BC = {a}$, $AC = {b}$, $\\angle C = {g}^\\circ$. $AB$-г олоорой.", f"In triangle $ABC$, $BC = {a}$, $AC = {b}$ and $\\angle C = {g}^\\circ$. Find $AB$.",
              n(c), [(n(w1), "sign", (f"$\\cos {g}^\\circ = {L(COS[g])}$ гэдгийг орлуулаад тэмдгийг дахин шалгаарай.", f"Put in $\\cos {g}^\\circ = {L(COS[g])}$ and check the sign again.")), (n(sp.sqrt(a * a + b * b)), "added", ("$C$ өнцөг $90^\\circ$ биш тул косинустай гишүүн хэрэгтэй.", "Angle $C$ is not $90^\\circ$, so the term with the cosine is needed.")), (n(c * c), "no-root")],
              (f"$AB^2 = {a}^2 + {b}^2 - 2 \\cdot {a} \\cdot {b}\\cos {g}^\\circ = {a*a+b*b} {'+' if ob else '-'} {a*b} = {c*c}$, $AB = {c}$.",) * 2, (f"$\\cos {g}^\\circ$ эерэг үү, сөрөг үү?", f"Is $\\cos {g}^\\circ$ positive or negative?"), [f"Eq({a}**2+{b}**2-2*{a}*{b}*cos(pi*{g}/180), {c}**2)"], fig=fig)


@G.kind("multi-step", 2, [(105, 30, 10), (75, 60, 6), (15, 30, 8)])
def _(al, be, c):
    ga = 180 - al - be
    b = sp.radsimp(c * SIN[be] / SIN[ga])
    P0 = {"A": (0, 0), "B": (c, 0), "C": pol((0, 0), float(b), al)}
    ok(an(P0["B"], P0["A"], P0["C"]), be)
    fig = geo_fig(P0, loop("A", "B", "C", lab=(str(c),)) + [ang("A", "B", "C", f"{al}°"), ang("B", "A", "C", f"{be}°")], show="ABC", height=180)
    return PT("Зурагт өгсөн тоогоор $AC$-ийн яг утгыг олоорой.", "Use the numbers in the figure to find the exact length of $AC$.",
              n(b), [(n(sp.radsimp(c * SIN[ga] / SIN[be])), "other-function", ("Пропорц урвуу байна. Тал бүр өөрийн эсрэг өнцгийн синустай хамт орно.", "The proportion is upside down. Each side goes with the sine of its own opposite angle.")), (n(c * SIN[be]), "one-part", (f"$AB$-г түүний эсрэг орших өнцгийн синуст хуваагаагүй байна.", f"$AB$ was not divided by the sine of its opposite angle.")), (n(c * SIN[ga]), "one-part", ("Пропорцод $B$ өнцгийн синус орох ёстой.", "The sine of angle $B$ must be in the proportion.")), (n(c), "test-it", ("$B$, $C$ өнцөг тэнцүү биш тул эсрэг талууд нь тэнцүү биш.", "Angles $B$ and $C$ are not equal, so their opposite sides are not equal."))],
              (f"$\\angle C = 180^\\circ - {al}^\\circ - {be}^\\circ = {ga}^\\circ$. " + (f"$\\sin {ga}^\\circ = \\sin {180-ga}^\\circ$. " if ga > 90 else "") + f"$\\frac{{AC}}{{\\sin {be}^\\circ}} = \\frac{{{c}}}{{\\sin {ga}^\\circ}}$, $AC = {L(b)}$.",) * 2, ("$AB$-ийн эсрэг орших өнцгийг эхэлж олоорой.", "First find the angle opposite $AB$."), [z(f"{c}*" + deg("sin", be) + "/" + deg("sin", ga), b)], fig=fig)


@G.kind("reverse", 2, [(7, 3, 5, 120), (7, 5, 8, 60), (sp.sqrt(10), 4, 3 * r2, 45)])
def _(opp, u, v, g):
    opp, u, v = map(sp.sympify, (opp, u, v))
    cs = sp.simplify((u ** 2 + v ** 2 - opp ** 2) / (2 * u * v))
    ok(cs, COS[g])
    P0 = {"A": (0, 0), "B": (float(v), 0), "C": pol((0, 0), float(u), g)}
    ok(dist(P0["B"], P0["C"]), opp)
    fig = geo_fig(P0, loop("A", "B", "C", lab=(tx(v), tx(opp), tx(u))), show="ABC", height=170)
    o = [q for q in (120, 60, 45, 135, 90, 30) if q != g]
    o = [180 - g] + [q for q in o if q != 180 - g]
    return PT("Зургийн $\\angle A$ хэдэн градус вэ?", "How many degrees is $\\angle A$ in the figure?",
              d(g), [(d(o[0]), "sign", (f"$\\cos A = {L(cs)}$. Тэмдгийг нь дахин шалгаарай.", f"$\\cos A = {L(cs)}$. Check its sign again.")), (d(90), "test-it", ("Талуудын квадрат Пифагорын теоремыг хангахгүй.", "The squares of the sides do not fit the Pythagorean theorem.")), (d(30), "special", (f"$\\cos A = {L(cs)}$. Ийм косинустай өнцгийг олоорой.", f"$\\cos A = {L(cs)}$. Find the angle with that cosine."))],
              (f"$\\cos A = \\frac{{{L(u**2)} + {L(v**2)} - {L(opp**2)}}}{{2 \\cdot {L(u)} \\cdot {L(v)}}} = {L(cs)}$ тул $\\angle A = {g}^\\circ$.", f"$\\cos A = \\frac{{{L(u**2)} + {L(v**2)} - {L(opp**2)}}}{{2 \\cdot {L(u)} \\cdot {L(v)}}} = {L(cs)}$, so $\\angle A = {g}^\\circ$."),
              ("$A$ өнцгийн эсрэг орших тал аль нь вэ? Түүний квадратыг хасна.", "Which side is opposite angle $A$? Its square is the one to subtract."), [z(f"({u**2}+{v**2}-{opp**2})/(2*({u})*({v}))", COS[g])], fig=fig)


@G.kind("reverse", 2, [(6, 10, 15, 150), (8, 10, 20 * r3, 120), (6, 8 * r2, 24, 135)])
def _(a, b, S, g):
    s = sp.radsimp(sp.sympify(2 * S) / (a * b))
    ok(s, SIN[g])
    return PT(f"Гурвалжны хоёр тал ${L(a)}$ ба ${L(b)}$, талбай ${L(S)}$. Энэ хоёр талын хоорондох өнцөг мохоо. Өнцгийг градусаар олоорой.", f"Two sides of a triangle are ${L(a)}$ and ${L(b)}$, and its area is ${L(S)}$. The angle between these sides is obtuse. Find this angle in degrees.",
              d(g), [(d(180 - g), "one-of-two", ("Энэ өнцөг ижил синустай боловч хурц.", "That angle has the same sine, but it is acute.")), (d({150: 120, 120: 150, 135: 120}[g]), "special", (f"$\\sin C = {L(s)}$. Ийм синустай мохоо өнцгийг олоорой.", f"$\\sin C = {L(s)}$. Find the obtuse angle with that sine.")), (d(90), "test-it", ("$90^\\circ$ нь мохоо өнцөг биш.", "$90^\\circ$ is not an obtuse angle."))],
              (f"$\\frac{{1}}{{2}} \\cdot {L(a)} \\cdot {L(b)}\\sin C = {L(S)}$, $\\sin C = {L(s)}$. $C$ нь ${180-g}^\\circ$ эсвэл ${g}^\\circ$. Мохоо нь ${g}^\\circ$.", f"$\\frac{{1}}{{2}} \\cdot {L(a)} \\cdot {L(b)}\\sin C = {L(S)}$, so $\\sin C = {L(s)}$ and $C$ is ${180-g}^\\circ$ or ${g}^\\circ$. The obtuse one is ${g}^\\circ$."),
              ("$S = \\frac{1}{2}ab\\sin C$ томьёоноос синусыг олоорой.", "Find the sine from $S = \\frac{1}{2}ab\\sin C$."), [z(f"({a})*({b})*" + deg("sin", g) + "/2", S)])


@G.kind("figure", 3, [(10, sp.Integer(10), 30), (8, 8 * r2, 45), (6, 6 * r3, 60)])
def _(R, a, g):
    ok(a / (2 * R), SIN[g])
    P0 = {"O": (0, 0), "A": pol((0, 0), R, 270 - g), "B": pol((0, 0), R, 270 + g)}
    ok(dist(P0["A"], P0["B"]), a)
    P0 |= {"u": (0, R), "v": (0, -R), "l": (-R, 0), "r": (R, 0), "t": (0, P0["A"][1] + 0.13 * R)}
    fig = geo_fig(P0, [circle("O", R), seg("A", "B"), note("t", tx(a)), seg("O", "B", f"R = {R}", dashed=True)], show="OAB", height=190)
    two = lambda x, y: f"${x}^\\circ,\\ {y}^\\circ$"
    return PT(f"$ABC$ гурвалжныг багтаасан тойргийн радиус $R = {R}$, $AB = {L(a)}$. $C$ орой тойрог дээр хаана ч байж болно. $\\angle C$ хэдэн градус байж болох вэ? Боломжит хоёр утгыг бичээрэй.", f"The circle circumscribed about triangle $ABC$ has radius $R = {R}$, and $AB = {L(a)}$. The vertex $C$ can be anywhere on the circle. How many degrees can $\\angle C$ be? Write both possible values.",
              two(g, 180 - g), [(d(g), "one-of-two"), (d(180 - g), "one-of-two"), (two(90 - g, 90 + g) if g != 45 else two(30, 150), "special", (f"Синусын теоремоор $\\sin C = {L(SIN[g])}$. Ийм синустай өнцгүүдийг олоорой.", f"By the sine theorem $\\sin C = {L(SIN[g])}$. Find the angles with that sine.")), (two(g, 90 - g) if g != 45 else two(45, 90), "arith", (f"$\\sin (180^\\circ - \\alpha) = \\sin \\alpha$. $90^\\circ$-аас биш, $180^\\circ$-аас хасна.", f"$\\sin (180^\\circ - \\alpha) = \\sin \\alpha$. Subtract from $180^\\circ$, not from $90^\\circ$."))],
              (f"$\\frac{{AB}}{{\\sin C}} = 2R$ тул $\\sin C = \\frac{{{L(a)}}}{{{2*R}}} = {L(SIN[g])}$. $C$ нь ${g}^\\circ$ эсвэл $180^\\circ - {g}^\\circ = {180-g}^\\circ$.", f"$\\frac{{AB}}{{\\sin C}} = 2R$, so $\\sin C = \\frac{{{L(a)}}}{{{2*R}}} = {L(SIN[g])}$. $C$ is ${g}^\\circ$ or $180^\\circ - {g}^\\circ = {180-g}^\\circ$."),
              ("Тал ба түүний эсрэг өнцгийн синусын харьцаа $2R$-тэй тэнцүү.", "The ratio of a side to the sine of its opposite angle is $2R$."), [z(f"2*{R}*" + deg("sin", g), a), z(f"2*{R}*" + deg("sin", 180 - g), a)], fig=fig)


@G.kind("multi-step", 3, [(8, 7, 9), (10, 9, 13), (14, 14, 8)])
def _(a, b, c):
    m2 = Q(2 * b * b + 2 * c * c - a * a, 4)
    m = int(math.sqrt(m2))
    assert m * m == m2
    cb = Q(c * c + a * a - b * b, 2 * a * c)
    P0 = {"B": (0, 0), "C": (a, 0), "A": third((0, 0), (a, 0), c, b), "M": (a / 2, 0)}
    ok(dist(P0["A"], P0["M"]), m)
    fig = geo_fig(P0, [seg("A", "B", str(c)), seg("A", "C", str(b)), seg("B", "M", ticks=1), seg("M", "C", ticks=1), seg("A", "M")], show="ABCM", height=180)
    k = a * c * cb
    return PT(f"$ABC$ гурвалжинд $AB = {c}$, $AC = {b}$, $BC = {a}$. $AM$ медианы уртыг олоорой.", f"In triangle $ABC$, $AB = {c}$, $AC = {b}$ and $BC = {a}$. Find the length of the median $AM$.",
              n(m), [(n(Q(b + c, 2)), "added", ("Медиан нь хоёр талын дундаж биш.", "The median is not the average of the two sides.")), (n(m2), "no-root"), (n(sp.sqrt(c * c - Q(a * a, 4))), "test-it", ("$\\angle AMB$ нь $90^\\circ$ биш тул Пифагорын теорем тохирохгүй.", "$\\angle AMB$ is not $90^\\circ$, so the Pythagorean theorem does not apply."))],
              (f"$ABC$ гурвалжнаас $\\cos B = \\frac{{{c*c} + {a*a} - {b*b}}}{{2 \\cdot {c} \\cdot {a}}} = {L(cb)}$. $ABM$ гурвалжнаас $AM^2 = {c}^2 + {a//2}^2 - 2 \\cdot {c} \\cdot {a//2} \\cdot {L(cb)} = {m2}$, $AM = {m}$.", f"From triangle $ABC$, $\\cos B = \\frac{{{c*c} + {a*a} - {b*b}}}{{2 \\cdot {c} \\cdot {a}}} = {L(cb)}$. From triangle $ABM$, $AM^2 = {c}^2 + {a//2}^2 - 2 \\cdot {c} \\cdot {a//2} \\cdot {L(cb)} = {m2}$, so $AM = {m}$."),
              ("$B$ өнцөг хоёр гурвалжинд хоёуланд нь бий. Косинусыг нь олоорой.", "Angle $B$ belongs to two triangles. Find its cosine."), [f"Eq({c}**2+Rational({a},2)**2-2*{c}*Rational({a},2)*Rational({cb.p},{cb.q}), {m}**2)"], fig=fig)


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхамт бодлого", "Problems with several steps"),
         ("Мэдэгдэж байгааг зураг дээр тэмдэглээд, нийтлэг тал эсвэл нэмэлт өндрийг хайгаарай.", "Mark what you know on the figure and look for a shared side or an extra altitude."),
         ("Пифагорын теорем, харьцаа, синусын ба косинусын теоремыг хослуулан хэрэглэх.", "Combine the Pythagorean theorem, ratios, and the sine and cosine theorems."),
         ("Нэг талыг хоёр аргаар илэрхийлж тэгшитгэл зохионо.", "Write one side in two ways to get an equation."))
ASN = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


@H.kind("explain", 2, [(0, "s"), (1, "a"), (2, "n")])
def _(i, r):
    cl = [("Гурвалжны $a$, $b$, $c$ талын хувьд $a^2 + b^2 > c^2$ бол гурвалжин хурц өнцөгт.", "If the sides $a$, $b$, $c$ of a triangle satisfy $a^2 + b^2 > c^2$, the triangle is acute."),
          ("Тэгш өнцөгт гурвалжны хурц өнцөг $A$ бол $~A > \\sin A$.", "If $A$ is an acute angle of a right triangle, then $~A > \\sin A$."),
          ("Гурван талынх нь урт сондгой натурал тоо байх гурвалжин тэгш өнцөгт.", "A triangle whose three sides are odd natural numbers is a right triangle.")][i]
    why = [("$c$ нь хамгийн урт тал биш байж болно. $5$, $6$, $7$ талтай гурвалжин хурц өнцөгт. $a = 3$, $b = 9$, $c = 7$ үед $9 + 81 > 49$ боловч $9 + 49 < 81$ тул мохоо өнцөгт.", "The side $c$ need not be the longest. The triangle $5$, $6$, $7$ is acute. For $a = 3$, $b = 9$, $c = 7$ we have $9 + 81 > 49$, but $9 + 49 < 81$, so that triangle is obtuse."),
           ("Хоёр харьцааны хүртвэр ижил, эсрэг орших катет. Тангенсийн хуваарь катет, синусын хуваарь гипотенуз. Катет богино тул тангенс нь их.", "Both ratios have the opposite leg on top. The tangent is divided by a leg and the sine by the hypotenuse. The leg is shorter, so the tangent is greater."),
           ("Сондгой хоёр тооны квадратын нийлбэр тэгш, гурав дахийн квадрат сондгой. Тэнцүү байж чадахгүй.", "The squares of two odd numbers add up to an even number, but the third square is odd. They cannot be equal.")][i]
    ck = [["5**2+6**2 > 7**2", "3**2+9**2 > 7**2", "3**2+7**2 < 9**2", "3+7 > 9"], ["N(tan(pi/180)-sin(pi/180)) > 0", "N(tan(pi/4)-sin(pi/4)) > 0", "N(tan(pi*89/180)-sin(pi*89/180)) > 0"], ["Eq(expand((2*x+1)**2+(2*y+1)**2-2*(2*x**2+2*x+2*y**2+2*y+1)), 0)", "Eq(expand((2*z+1)**2-2*(2*z**2+2*z)), 1)"]][i]
    fb = [("$a$, $b$, $c$ үсгийн аль нь хамгийн урт тал болохыг хэлээгүй байна.", "The claim does not say which of $a$, $b$, $c$ is the longest side."), ("Хоёр харьцааны хуваарийг жишээрэй.", "Compare the denominators of the two ratios."), ("Сондгой тоонуудын квадрат сондгой. Нийлбэр нь ямар тоо вэ?", "The squares of odd numbers are odd. What is their sum?")][i]
    return PT(f"«{cl[0]}» Энэ өгүүлбэр үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурвын аль үед нь үнэн бэ? Тэр үгийг бичээрэй.", f"“{cl[1]}” Is this statement true always, sometimes or never? Write that word.",
              ASN[r], [(ASN[q], "test-it", fb) for q in "asn" if q != r] + [(("тодорхойлох боломжгүй", "cannot be decided"), "test-it", fb)], why,
              [("Аль тал хамгийн урт болохыг өгүүлбэрт хэлсэн үү?", "Does the statement say which side is the longest?"), ("Хоёр харьцааг талуудаар нь бичээд жишээрэй.", "Write both ratios with the sides and compare them."), ("Тэгш, сондгойг нь авч үзээрэй.", "Think about even and odd numbers.")][i], ck)


@H.kind("multi-step", 3, [(6, 8), (15, 20), (5, 12)])
def _(b, a):
    c = int(math.hypot(a, b))
    ah = Q(b * b, c)
    x = Q(c, 2) - ah
    A0, B0 = (0, 0), (c, 0)
    C0 = third(A0, B0, b, a)
    fig = geo_fig({"A": A0, "B": B0, "C": C0, "H": (float(ah), 0), "M": (c / 2, 0)}, [seg("A", "H"), seg("H", "M"), seg("M", "B"), seg("B", "C", str(a)), seg("C", "A", str(b)), seg("C", "H"), seg("C", "M"), ang("C", "A", "B", right=True), ang("H", "C", "B", right=True)], show="ABCHM", height=180)
    ok(foot(C0, A0, B0)[0], ah)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $AC = {b}$, $BC = {a}$. $CH$ нь өндөр, $CM$ нь медиан. $HM$-ийн яг утгыг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $AC = {b}$ and $BC = {a}$. $CH$ is an altitude and $CM$ is a median. Find the exact length of $HM$.",
              n(x), [(n(ah), "not-asked", ("Энэ нь $AH$.", "That is $AH$.")), (n(Q(c, 2)), "not-asked", ("Энэ нь $AM$.", "That is $AM$.")), (n(Q(a * b, c)), "not-asked", ("Энэ нь $CH$ өндөр.", "That is the altitude $CH$.")), (n(Q(a - b, 2)), "added", ("$HM$ нь катетуудын ялгаврын хагас биш.", "$HM$ is not half of the difference of the legs."))],
              (f"$AB = {c}$, $\\cos A = \\frac{{{b}}}{{{c}}}$. $AH = {b}\\cos A = {L(ah)}$, $AM = {L(Q(c,2))}$. $HM = {L(Q(c,2))} - {L(ah)} = {L(x)}$.", f"$AB = {c}$ and $\\cos A = \\frac{{{b}}}{{{c}}}$. $AH = {b}\\cos A = {L(ah)}$ and $AM = {L(Q(c,2))}$. $HM = {L(Q(c,2))} - {L(ah)} = {L(x)}$."),
              ("$AH$-ийг $A$ өнцгийн косинусаар олоорой.", "Find $AH$ with the cosine of angle $A$."), [f"Eq(Rational({c},2)-Rational({b*b},{c}), Rational({x.p},{x.q}))", f"Eq({a}**2+{b}**2, {c}**2)"], fig=fig)


@H.kind("multi-step", 3, [(9, 12), (6, 8), (5, 12)])
def _(b, a):
    c = int(math.hypot(a, b))
    x = Q(a * b, b + c)
    P0 = {"C": (0, 0), "A": (0, b), "B": (a, 0), "D": (float(x), 0)}
    ok(an(P0["A"], P0["C"], P0["D"]), an(P0["A"], P0["D"], P0["B"]))
    fig = geo_fig(P0, [seg("A", "C", str(b)), seg("C", "D"), seg("D", "B"), seg("A", "B"), seg("A", "D"), ang("C", "A", "B", right=True), ang("A", "C", "D", arcs=2), ang("A", "D", "B", arcs=2)], show="ABCD", height=180)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $AC = {b}$, $BC = {a}$. $AD$ биссектрис $BC$ талыг $D$ цэгт огтолно. $CD$-ийн яг утгыг олоорой.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $AC = {b}$ and $BC = {a}$. The bisector $AD$ meets side $BC$ at $D$. Find the exact length of $CD$.",
              n(x), [(n(Q(a, 2)), "test-it", ("Биссектрис эсрэг талыг биш, өнцгийг таллан хуваана.", "The bisector cuts the angle in half, not the opposite side.")), (n(a - x), "not-asked", ("Энэ нь $DB$.", "That is $DB$.")), (n(Q(a * b, a + c)), "arith", ("Биссектрис $A$ оройгоос гарсан. $AC$ ба $AB$ талыг хэрэглэнэ.", "The bisector starts at $A$, so the sides $AC$ and $AB$ are used.")), (n(Q(a * b, c)), "arith")],
              (f"$AB = {c}$. $D$-ээс $AB$ хүртэлх зай $CD = x$-тэй тэнцүү. Талбайгаар $\\frac{{{b}x}}{{2}} + \\frac{{{c}x}}{{2}} = \\frac{{{a} \\cdot {b}}}{{2}}$, ${b+c}x = {a*b}$, $x = {L(x)}$.", f"$AB = {c}$. The distance from $D$ to $AB$ equals $CD = x$. By areas $\\frac{{{b}x}}{{2}} + \\frac{{{c}x}}{{2}} = \\frac{{{a} \\cdot {b}}}{{2}}$, ${b+c}x = {a*b}$, $x = {L(x)}$."),
              ("$D$ цэг $A$ өнцгийн хоёр талаас ижил зайд оршино.", "The point $D$ is equally far from the two sides of angle $A$."), [f"Eq(Rational({x.p},{x.q})*({b}+{c}), {a}*{b})", f"Eq({a}**2+{b}**2, {c}**2)"], fig=fig)


@H.kind("multi-step", 3, [(8, 4), (12, 6), (18, 6)])
def _(a, b):
    x = Q(a * a - b * b, 2 * a)
    P0 = {"C": (0, 0), "B": (a, 0), "A": (0, b), "E": (float(x), 0), "D": (a / 2, b / 2)}
    ok(dist(P0["A"], P0["E"]), a - x), ok(an(P0["D"], P0["E"], P0["A"]), 90)
    fig = geo_fig(P0, [seg("A", "C", str(b)), seg("C", "E"), seg("E", "B"), seg("B", "D"), seg("D", "A"), seg("D", "E", dashed=True), ang("C", "A", "B", right=True)], show="ABCDE", height=170)
    return PT(f"$ABC$ цаасан гурвалжинд $\\angle C = 90^\\circ$, $AC = {b}$, $BC = {a}$. $A$ орой $B$ дээр давхцахаар цаасыг $DE$ шулуунаар нугалав. $CE$-г олоорой.", f"A paper triangle $ABC$ has $\\angle C = 90^\\circ$, $AC = {b}$ and $BC = {a}$. It is folded along $DE$ so that $A$ lands on $B$. Find $CE$.",
              n(x), [(n(a - x), "not-asked", ("Энэ нь $BE$.", "That is $BE$.")), (n(Q(a, 2)), "test-it", ("$E$ нь $BC$-ийн дундаж цэг биш. $D$ нь $AB$-ийн дундаж цэг.", "$E$ is not the midpoint of $BC$. $D$ is the midpoint of $AB$.")), (n(a - b), "added", ("$BE$ нь $AC$-тэй биш, $AE$-тэй тэнцүү.", "$BE$ equals $AE$, not $AC$.")), (n(Q(a * a - b * b, a)), "arith", (f"$({a} - x)^2$-ыг задлахад дундах гишүүн ${2*a}x$ гарна.", f"Expanding $({a} - x)^2$ gives the middle term ${2*a}x$."))],
              (f"$CE = x$ гэвэл $AE = BE = {a} - x$. $x^2 + {b}^2 = ({a} - x)^2$, ${2*a}x = {a*a-b*b}$, $x = {L(x)}$.", f"Let $CE = x$. Then $AE = BE = {a} - x$. So $x^2 + {b}^2 = ({a} - x)^2$, ${2*a}x = {a*a-b*b}$ and $x = {L(x)}$."),
              ("Нугалахад $AE$, $BE$ хэрчим давхцана.", "The fold puts $AE$ exactly on $BE$."), [f"Eq(Rational({x.p},{x.q})**2+{b}**2, ({a}-Rational({x.p},{x.q}))**2)"], fig=fig)


@H.kind("multi-step", 3, [(13, 20, 4, 25), (17, 10, 5, 26), (15, 20, 5, 30)])
def _(p, q, s, t):
    A0, D0 = (0, 0), (t, 0)
    T = third((0, 0), (t - s, 0), p, q)
    h = Q(round(T[1]))
    ok(T[1], h)
    P0 = {"A": A0, "D": D0, "B": T, "C": (T[0] + s, T[1])}
    S = Q(s + t, 2) * h
    k = t - s
    e = Q(round(T[0]))
    fig = geo_fig(P0, loop("A", "B", "C", "D", lab=(str(p), str(s), str(q), str(t))), show="ABCD", height=160)
    return PT("$ABCD$ трапецын суурь нь $BC$, $AD$. Дөрвөн талын уртыг зурагт өгчээ. Талбайг олоорой.", "Trapezoid $ABCD$ has bases $BC$ and $AD$. The lengths of all four sides are in the figure. Find its area.",
              n(S), [(n(Q(s + t, 2) * p), "test-it", ("$AB$ нь суурьтай перпендикуляр биш тул өндөр болохгүй.", "$AB$ is not perpendicular to the bases, so it is not the height.")), (n(k * h / 2), "one-part", ("Энэ нь зөвхөн $ABE$ гурвалжны талбай, үүнд $BE \\parallel CD$. Параллелограммыг нь нэмнэ.", "That is only the area of triangle $ABE$, where $BE \\parallel CD$. Add the parallelogram.")), (n((s + t) * h), "forgot-half", ("Суурийн нийлбэрийг хагаслаагүй байна.", "The sum of the bases was not halved."))],
              (f"$B$-ээс $CD$-тэй параллель $BE$ татвал $ABE$ гурвалжны талууд ${p}$, ${q}$, ${t} - {s} = {k}$. $\\cos A = \\frac{{{p*p} + {k*k} - {q*q}}}{{2 \\cdot {p} \\cdot {k}}} = {L(Q(p*p+k*k-q*q, 2*p*k))}$, өндөр ${h}$. Талбай $\\frac{{{s} + {t}}}{{2}} \\cdot {h} = {L(S)}$.", f"Draw $BE$ parallel to $CD$. Triangle $ABE$ has sides ${p}$, ${q}$ and ${t} - {s} = {k}$. $\\cos A = \\frac{{{p*p} + {k*k} - {q*q}}}{{2 \\cdot {p} \\cdot {k}}} = {L(Q(p*p+k*k-q*q, 2*p*k))}$, so the height is ${h}$. The area is $\\frac{{{s} + {t}}}{{2}} \\cdot {h} = {L(S)}$."),
              ("$B$ оройгоос $CD$-тэй параллель хэрчим татаж гурвалжин гаргаарай.", "Draw a segment from $B$ parallel to $CD$ to make a triangle."), [f"Eq({e}**2+{h}**2, {p}**2)", f"Eq(({k}-{e})**2+{h}**2, {q}**2)", f"Eq(Rational({s+t},2)*{h}, {S})"], fig=fig)


@H.kind("multi-step", 3, [(5, 8, 3), (8, 15, 7), (5, 21, 5)])
def _(a, b, e):
    ac = int(math.sqrt(a * a + b * b - a * b) + 1e-9)
    x = int((-e + math.sqrt(e * e + 4 * (ac * ac - e * e))) / 2 + 1e-9)
    A0, C0 = (0, 0), (ac, 0)
    P0 = {"A": A0, "C": C0, "B": third(A0, C0, a, b, up=False), "D": third(A0, C0, e, x)}
    ok(an(P0["B"], A0, C0), 60), ok(an(P0["D"], A0, C0), 120)
    fig = geo_fig(P0, [seg("A", "B", str(a)), seg("B", "C", str(b)), seg("C", "D"), seg("D", "A", str(e)), seg("A", "C"), ang("B", "A", "C", "60°"), ang("D", "A", "C", "120°")], show="ABCD", height=210)
    return PT("Зурагт өгсөн тоогоор $CD$-г олоорой.", "Use the numbers in the figure to find $CD$.",
              n(x), [(n(x + e), "sign", ("$\\cos 120^\\circ = -\\frac{1}{2}$. Тэмдгийг нь алджээ.", "$\\cos 120^\\circ = -\\frac{1}{2}$. The sign was lost.")), (n(ac), "not-asked", ("Энэ нь $AC$ диагональ.", "That is the diagonal $AC$.")), (n(ac - e), "added", ("$AD$, $CD$ нь $AC$-г нийлүүлж бүтээхгүй. $D$ цэг $AC$ дээр оршихгүй.", "$AD$ and $CD$ do not add up to $AC$. The point $D$ is not on $AC$.")), (n(sp.sqrt(ac * ac - e * e)), "test-it", ("$\\angle D$ нь $90^\\circ$ биш.", "$\\angle D$ is not $90^\\circ$."))],
              (f"$AC^2 = {a*a} + {b*b} - {a*b} = {ac*ac}$. $CD = x$ гэвэл ${ac*ac} = {e*e} + x^2 + {e}x$, $x^2 + {e}x - {ac*ac-e*e} = 0$. Эерэг шийд нь $x = {x}$.", f"$AC^2 = {a*a} + {b*b} - {a*b} = {ac*ac}$. Let $CD = x$. Then ${ac*ac} = {e*e} + x^2 + {e}x$, that is $x^2 + {e}x - {ac*ac-e*e} = 0$. The positive solution is $x = {x}$."),
              ("$AC^2$-ыг хоёр гурвалжнаас тус тусад нь илэрхийлээрэй.", "Write $AC^2$ from each of the two triangles."), [f"Eq({a}**2+{b}**2-2*{a}*{b}*cos(pi/3), {ac}**2)", f"Eq({e}**2+{x}**2-2*{e}*{x}*cos(2*pi/3), {ac}**2)"], fig=fig)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Бодлого бүр богино шийдтэй. Нэмэлт хэрчим эсвэл тохирох гурвалжныг олоорой.", "Every problem has a short solution. Look for the extra segment or the right triangle."),
         ("Гурвалжны теоремуудыг шинэ нөхцөлд хэрэглэх.", "Use the theorems about triangles in unfamiliar problems."),
         ("Зураг дээр тэгш өнцөгт гурвалжин нэмж байгуулаарай.", "Add a right triangle to the figure."))


@Z.kind("multi-step", 3, [(3, 4, 5, 2), (6, 7, 9, 4), (7, 9, 8, 5)])
def _(a, b, c, y):
    x = sp.sqrt(a * a + c * c - b * b)
    px = math.sqrt(a * a - y * y)
    w = px + math.sqrt(b * b - y * y)
    h = y + math.sqrt(c * c - b * b + y * y)
    P0 = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "P": (px, y)}
    ok(dist(P0["P"], P0["C"]), c), ok(dist(P0["P"], P0["D"]), x)
    fig = geo_fig(P0, loop("A", "B", "C", "D") + [seg("P", "A", str(a)), seg("P", "B", str(b)), seg("P", "C", str(c)), seg("P", "D")], show="ABCDP", height=200)
    return PT(f"$P$ цэг $ABCD$ тэгш өнцөгтийн дотор оршино. $PA = {a}$, $PB = {b}$, $PC = {c}$. $PD$-ийн яг утгыг олоорой.", f"The point $P$ lies inside rectangle $ABCD$. $PA = {a}$, $PB = {b}$ and $PC = {c}$. Find the exact length of $PD$.",
              n(x), [(n(a + c - b), "added", ("Уртууд биш, квадратууд нь ийм холбоотой.", "It is the squares that are related like this, not the lengths.")), (n(sp.sqrt(b * b + c * c - a * a)), "arith", ("Эсрэг оройнуудыг буруу хослуулжээ. $A$-гийн эсрэг орой нь $C$.", "The opposite corners are paired wrongly. The corner opposite $A$ is $C$.")), (n(x * x), "no-root"), (n(b), "test-it", ("$PD = PB$ гэж өгөөгүй.", "Nothing says that $PD = PB$."))],
              (f"$P$-ээс талууд руу перпендикуляр буулгаж Пифагорын теорем хэрэглэвэл $PA^2 + PC^2 = PB^2 + PD^2$. ${a*a} + {c*c} = {b*b} + PD^2$, $PD^2 = {x**2}$, $PD = {L(x)}$.", f"Drop perpendiculars from $P$ to the sides and use the Pythagorean theorem: $PA^2 + PC^2 = PB^2 + PD^2$. So ${a*a} + {c*c} = {b*b} + PD^2$, $PD^2 = {x**2}$, $PD = {L(x)}$."),
              ("$P$ цэгээс дөрвөн талд перпендикуляр буулгаад $PA^2$, $PC^2$-ыг нэмээрэй.", "Drop perpendiculars from $P$ to the four sides and add $PA^2$ and $PC^2$."), [z(f"({x})**2+{b}**2", a * a + c * c)], fig=fig)


@Z.kind("reverse", 3, [(30, 0), (45, 0), (30, 1)])
def _(be, top):
    cb, ab = 1 / TAN[be], 1 / SIN[be]
    cd = sp.radsimp(cb + ab)
    v = cd if top else sp.radsimp(1 / cd)
    P0 = {"C": (0, 0), "A": (0, 1), "B": (float(cb), 0), "D": (float(cd), 0)}
    ok(an(P0["D"], P0["C"], P0["A"]), be / 2)
    P0 = {k: (4 * x, 4 * y) for k, (x, y) in P0.items()}
    fig = geo_fig(P0, [seg("A", "C", "1"), seg("C", "B"), seg("B", "D", ticks=1), seg("A", "B", ticks=1), seg("A", "D"), ang("C", "A", "B", right=True), ang("B", "C", "A", f"{be}°")], show="ABCD", height=150)
    ha = Q(be, 2)
    H_ = dec(ha)
    big_ = dec(90 - ha)
    q, qa = ("~\\angle CAD", big_) if top else ("~\\angle D", H_)
    return PT(f"$ABC$ гурвалжинд $\\angle C = 90^\\circ$, $\\angle ABC = {be}^\\circ$, $AC = 1$. $CB$-г $B$-ээс цааш $BD = AB$ байхаар үргэлжлүүлжээ. ${q}$-ийн яг утгыг олж, хуваарьт язгуургүй хэлбэрээр бичээрэй.", f"In triangle $ABC$, $\\angle C = 90^\\circ$, $\\angle ABC = {be}^\\circ$ and $AC = 1$. $CB$ is extended beyond $B$ so that $BD = AB$. Find the exact value of ${q}$ and write it without a root in the denominator.",
              n(v), [(n(sp.radsimp(1 / v)), "other-function", ("Тангенсийг урвуугаар нь авчээ. Эсрэг орших катетыг налсан катетад хуваана.", "The tangent is upside down. Divide the opposite leg by the adjacent leg.")), (n(1 / TAN[be]), "not-asked", ("Энэ нь $\\angle CAB$-ийн тангенс.", "That is the tangent of $\\angle CAB$.")) if top else (n(TAN[be] / 2), "special", ("Өнцөг хоёр дахин бага бол тангенс нь яг хоёр дахин бага болдоггүй.", "Half the angle does not have half the tangent.")), (n(TAN[be]), "not-asked", ("Энэ нь $\\angle ABC$-ийн тангенс.", "That is the tangent of $\\angle ABC$.")), (n(cd + 1), "arith")],
              (f"$CB = {L(cb)}$, $AB = {L(ab)}$, $CD = {L(cd)}$. " + (f"$~\\angle CAD = \\frac{{CD}}{{AC}} = {L(v)}$." if top else f"$~\\angle D = \\frac{{AC}}{{CD}} = \\frac{{1}}{{{L(cd)}}} = {L(v)}$. $ABD$ адил хажуут тул энэ нь $~{H_}^\\circ$-ийн утга."), f"$CB = {L(cb)}$, $AB = {L(ab)}$ and $CD = {L(cd)}$. " + (f"$~\\angle CAD = \\frac{{CD}}{{AC}} = {L(v)}$." if top else f"$~\\angle D = \\frac{{AC}}{{CD}} = \\frac{{1}}{{{L(cd)}}} = {L(v)}$. Triangle $ABD$ is isosceles, so this is the value of $~{H_}^\\circ$.")),
              ("$ACD$ тэгш өнцөгт гурвалжны хоёр катетыг олоорой.", "Find both legs of the right triangle $ACD$."), [z(f"tan(pi*{S_(Q(qa))}/180)", v)], fig=fig)


@Z.kind("figure", 3, [((4, 2), (6, -2), (6, 0), 45), ((-4, 2), (6, 2), (0, 3), 135), ((5, 3), (8, -2), (8, 0), 45)])
def _(a, b, k, g):
    ok(an((0, 0), a, b), g)
    ok(an((0, 0), a, k) + an((0, 0), k, b), g)
    xs, ys = zip((0, 0), a, b, k)
    fig = plane(x=(min(xs) - 1, max(xs) + 1), y=(min(ys) - 1, max(ys) + 1), bare=True, paths=[[(0, 0), a], [(0, 0), b], [(0, 0), k]], points=[(0, 0, "O"), (*a, "A"), (*b, "B"), (*k, "K")])
    D2 = lambda u, v: (u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2
    p, q, r = D2((0, 0), a), D2((0, 0), b), D2(a, b)
    if g == 45:
        assert p == r and p + r == q
        why = (f"$OA^2 = {p}$, $AB^2 = {r}$, $OB^2 = {q}$. ${p} + {r} = {q}$ тул $\\angle OAB = 90^\\circ$, бас $OA = AB$. $\\alpha + \\beta = \\angle AOB = 45^\\circ$.", f"$OA^2 = {p}$, $AB^2 = {r}$ and $OB^2 = {q}$. Since ${p} + {r} = {q}$, $\\angle OAB = 90^\\circ$, and $OA = AB$. So $\\alpha + \\beta = \\angle AOB = 45^\\circ$.")
    else:
        rt_ = sp.sqrt(p * q)
        why = (f"$OA^2 = {p}$, $OB^2 = {q}$, $AB^2 = {r}$. $\\cos \\angle AOB = \\frac{{{p} + {q} - {r}}}{{2\\sqrt{{{p} \\cdot {q}}}}} = -\\frac{{\\sqrt{{2}}}}{{2}}$. $\\cos 45^\\circ = \\frac{{\\sqrt{{2}}}}{{2}}$, харин энд косинус сөрөг тул өнцөг мохоо: $\\alpha + \\beta = 180^\\circ - 45^\\circ = 135^\\circ$.", f"$OA^2 = {p}$, $OB^2 = {q}$ and $AB^2 = {r}$. $\\cos \\angle AOB = \\frac{{{p} + {q} - {r}}}{{2\\sqrt{{{p} \\cdot {q}}}}} = -\\frac{{\\sqrt{{2}}}}{{2}}$. $\\cos 45^\\circ = \\frac{{\\sqrt{{2}}}}{{2}}$, but here the cosine is negative, so the angle is obtuse: $\\alpha + \\beta = 180^\\circ - 45^\\circ = 135^\\circ$.")
    fb = ("Энэ нь ойролцоо таамаг. $OAB$ гурвалжны талуудын квадратыг торноос олоорой.", "That is a guess by eye. Find the squares of the sides of triangle $OAB$ from the grid.")
    return PT("Тор дээр $\\alpha = \\angle AOK$, $\\beta = \\angle KOB$. $\\alpha + \\beta$ нийлбэр яг хэдэн градус вэ?", "On the grid $\\alpha = \\angle AOK$ and $\\beta = \\angle KOB$. Exactly how many degrees is $\\alpha + \\beta$?",
              d(g), [(d(q_), "test-it", fb) for q_ in ((60, 50, 30) if g == 45 else (120, 150, 140))], why,
              ("$AB$-г татаж $OAB$ гурвалжныг судлаарай.", "Draw $AB$ and study triangle $OAB$."), [z(f"({p}+{q}-{r})/(2*sqrt({p}*{q}))", COS[g] if g != 45 else r2 / 2)], fig=fig)


@Z.kind("multi-step", 3, [(7, 20), (13, 36), (19, 45)])
def _(a, p):
    s = p - a
    m = Q(s * s - a * a, 3)
    S = m * r3 / 4
    dd = s * s - 4 * m
    assert m.q == 1 and dd > 0
    return PT(f"Гурвалжны нэг өнцөг $60^\\circ$, түүний эсрэг орших тал ${a}$, периметр ${p}$. Талбайн яг утгыг олоорой.", f"One angle of a triangle is $60^\\circ$, the side opposite it is ${a}$ and the perimeter is ${p}$. Find the exact area.",
              n(S), [(n(2 * S), "forgot-half"), (n(m), "not-asked", ("Энэ нь нөгөө хоёр талын үржвэр.", "That is the product of the other two sides.")), (n(m / 4), "other-function", ("Талбайд $\\cos 60^\\circ$ биш, $\\sin 60^\\circ$ орно.", "The area uses $\\sin 60^\\circ$, not $\\cos 60^\\circ$.")), (n(Q(a * s, 2)), "arith")],
              (f"Нөгөө хоёр тал $b$, $c$ бол $b + c = {s}$. ${a}^2 = b^2 + c^2 - bc = (b + c)^2 - 3bc$, $3bc = {s*s} - {a*a}$, $bc = {m}$. $S = \\frac{{1}}{{2}} \\cdot {m} \\cdot \\frac{{\\sqrt{{3}}}}{{2}} = {L(S)}$.", f"Let the other sides be $b$ and $c$, so $b + c = {s}$. ${a}^2 = b^2 + c^2 - bc = (b + c)^2 - 3bc$, so $3bc = {s*s} - {a*a}$ and $bc = {m}$. $S = \\frac{{1}}{{2}} \\cdot {m} \\cdot \\frac{{\\sqrt{{3}}}}{{2}} = {L(S)}$."),
              ("$b$, $c$-г тус тусад нь олох албагүй. $b + c$, $bc$ хоёр хангалттай.", "You do not need $b$ and $c$ themselves. $b + c$ and $bc$ are enough."), [f"Eq({s}**2-3*{m}, {a}**2)", z(f"{m}*sin(pi/3)/2", S)])


@Z.kind("multi-step", 3, [(4, 5), (9, 7), (16, 9)])
def _(b, c):
    a = int(math.sqrt(b * (b + c)))
    P0 = {"B": (0, 0), "C": (a, 0), "A": third((0, 0), (a, 0), c, b)}
    be = an(P0["B"], P0["A"], P0["C"])
    ok(an(P0["A"], P0["B"], P0["C"]), 2 * be)
    fig = geo_fig(P0, [seg("A", "B", str(c)), seg("A", "C", str(b)), seg("B", "C", "x"), ang("A", "B", "C", "2β"), ang("B", "A", "C", "β")], show="ABC", height=180)
    return PT(f"$ABC$ гурвалжинд $\\angle A = 2\\angle B$, $AC = {b}$, $AB = {c}$. $BC$-г олоорой.", f"In triangle $ABC$, $\\angle A = 2\\angle B$, $AC = {b}$ and $AB = {c}$. Find $BC$.",
              n(a), [(n(2 * b), "test-it", ("Өнцөг хоёр дахин их бол эсрэг тал нь хоёр дахин урт болдоггүй.", "Twice the angle does not mean twice the opposite side.")), (n(sp.sqrt(b * b + c * c)), "test-it", ("$A$ өнцөг $90^\\circ$ гэж өгөөгүй.", "Nothing says that angle $A$ is $90^\\circ$.")), (n(a * a), "no-root"), (n(sp.sqrt(c * (b + c))), "arith", ("Төстэй гурвалжны талуудыг буруу харгалзуулжээ.", "The sides of the similar triangles are matched wrongly."))],
              (f"$AD$ биссектрис татвал $\\angle BAD = \\angle B$ тул $AD = BD$. $ABC$, $DAC$ гурвалжин төстэй: $DC = \\frac{{{b}^2}}{{BC}}$, $AD = \\frac{{{b} \\cdot {c}}}{{BC}}$. $BC = BD + DC$ тул $BC^2 = {b} \\cdot {c} + {b}^2 = {a*a}$, $BC = {a}$.", f"Draw the bisector $AD$. $\\angle BAD = \\angle B$, so $AD = BD$. Triangles $ABC$ and $DAC$ are similar: $DC = \\frac{{{b}^2}}{{BC}}$ and $AD = \\frac{{{b} \\cdot {c}}}{{BC}}$. Since $BC = BD + DC$, $BC^2 = {b} \\cdot {c} + {b}^2 = {a*a}$ and $BC = {a}$."),
              ("$A$ өнцгийн биссектрисийг татаад төстэй гурвалжин хайгаарай.", "Draw the bisector of angle $A$ and look for similar triangles."), [f"Eq({a}**2, {b}*({b}+{c}))", z(f"cos(2*acos(Rational({a*a+c*c-b*b},{2*a*c})))", Q(b * b + c * c - a * a, 2 * b * c))], fig=fig)


PARTS = [A, B_, C, D_, E_, F_, G, H, Z]
