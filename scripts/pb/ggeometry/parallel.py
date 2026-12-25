# -*- coding: utf-8 -*-
"""Geometry · Parallel and perpendicular lines.

Skill: name the angle pairs a transversal makes, use k || m to pass from one
angle to any other, use an angle pair to prove k || m, draw a helping parallel
through a bend, and use lines perpendicular to one line.
What goes wrong: same-side interior angles set equal, a name taken for a size
(alternate interior angles of lines that are not parallel), the theorem and its
converse swapped, the wrong transversal, x given in place of the angle, an
obtuse angle carried through a bend without its supplement.
Can do it: find an angle at a point between two parallel lines through several
bends, decide which facts really force two lines to be parallel, order and
repair a short proof, and model a bearing, a mirror, a fold or a sunbeam.

Angles of a triangle are the next unit, so no kind relies on their sum.
"""
from math import atan2, cos, degrees, radians, sin, tan

from bank_kit import P, Part, Q, S, ang, arc, box_fig, geo_fig, note, rat, seg, table
from mn_numerals import suffix

UNIT, PREFIX = "parallel-and-perpendicular", "geo-pl"
TITLE = ("Параллель ба перпендикуляр шулуун", "Parallel & Perpendicular Lines")
BLURB = ("Огтлогч шулууны үүсгэх өнцгийн хосууд, параллель шулууны өнцгийг олох, шулуунууд параллель эсэхийг тогтоох, туслах параллель шулуун, перпендикуляр шулуун ба баталгаа.",
         "Angle pairs at a transversal, angles between parallel lines, deciding when lines are parallel, a helping parallel line, perpendicular lines, and proof.")
MASTERY = {
    "skill": ("Огтлогч шулууны үүсгэх өнцгийн хосыг таньж, параллель шулууны чанараар өнцөг олж, урвуу теоремоор шулуунууд параллель гэдгийг тогтооно.",
              "Recognise the angle pairs at a transversal, find angles from parallel lines, and use the converse theorems to show that lines are parallel."),
    "mistakes": [
        ("Нэг талын дотоод өнцгүүдийг тэнцүү гэж авах.", "Taking same-side interior angles to be equal."),
        ("Шулуунууд параллель эсэхийг шалгалгүй солбисон өнцгүүдийг тэнцүүлэх.", "Setting alternate angles equal without knowing that the lines are parallel."),
        ("Теорем ба түүний урвууг солих.", "Swapping a theorem and its converse."),
        ("Өнцөг асуухад $x$-ийг хариулах.", "Answering with $x$ when the angle is asked for."),
        ("Хугарлын цэгт мохоо өнцгийг шууд нэмэх.", "Adding an obtuse angle at a bend as it stands."),
    ],
    "canDo": ("Туслах параллель шулуун татаж хугарсан шугамын өнцгийг олж, аль нөхцөл шулуунуудыг параллель болгохыг ялгаж, богино баталгааг засаж, дарааллыг нь тогтооно.",
              "Draw a helping parallel line to find angles of a broken line, tell which facts force lines to be parallel, and repair and order a short proof."),
}


# ------------------------------------------------------------- numbers and words
def dg(v):
    return f"${rat(v)}^\\circ$"


def n(v):
    return f"${rat(v)}$"


def an(k, case=None):
    r"""$\angle 3$ with the ending of the number."""
    return f"$\\angle {k}$" + (f"-{suffix(k, case)}" if case else "")


def ex(a, b=0, v="x"):
    t = v if a == 1 else f"{a}{v}"
    return t if not b else f"{t} {'+' if b > 0 else '-'} {abs(b)}"


def lb(a, b=0):
    """An expression as an angle label in a figure."""
    t = ex(a, b).replace(" ", "").replace("-", "−")
    return f"({t})°" if b else f"{t}°"


def two(a, b, c=0):
    """ax + by + c."""
    t = ex(a) + (" + " if b > 0 else " - ") + ex(abs(b), 0, "y") if b else ex(a)
    return t + (f" + {c}" if c > 0 else f" - {-c}" if c < 0 else "")


def lb2(t):
    return "(" + two(*t).replace(" ", "").replace("-", "−") + ")°"


def pair(a, b):
    return (f"${a}$ ба ${b}$", f"${a}$ and ${b}$")


def fs(letters):
    """The letters of a name as a sympy set of numbers (a = 1, b = 2, ...)."""
    return "FiniteSet(" + ", ".join(str(ord(c) - 96) for c in sorted(set(letters.lower()))) + ")"


REL = {"corr": ("харгалзах", "corresponding"), "ai": ("дотоод солбисон", "alternate interior"), "ae": ("гадаад солбисон", "alternate exterior"),
       "si": ("нэг талын дотоод", "same-side interior"), "se": ("нэг талын гадаад", "same-side exterior"), "v": ("босоо", "vertical")}


def rel(a, b):
    """The pair ∠a, ∠b in the usual numbering: 1 2 / 3 4 on top and 5 6 / 7 8 below."""
    if (a > 4) == (b > 4):
        return "v" if a + b in (5, 13) else "l"
    a, b = sorted((a, b))
    if b - a == 4:
        return "corr"
    inner = (a in (3, 4)) + (b in (5, 6))
    if inner == 1:
        return "n"
    same = a % 2 == b % 2
    return ("si" if same else "ai") if inner == 2 else ("se" if same else "ae")


def cls(k):
    """Angles of one class are equal when the lines are parallel."""
    return k in (1, 4, 5, 8)


# ------------------------------------------------------------- figures
def pol(p, r, d):
    return (p[0] + r * cos(radians(d)), p[1] + r * sin(radians(d)))


def way(p, q):
    return degrees(atan2(q[1] - p[1], q[0] - p[0]))


def size(p, a, b):
    d = abs(way(p, a) - way(p, b)) % 360
    return min(d, 360 - d)


def cot(d):
    return cos(radians(d)) / sin(radians(d))


def meet(p, d, q, e):
    """The point where the line through p at d degrees meets the line through q at e degrees."""
    a, b, c, f = cos(radians(d)), sin(radians(d)), cos(radians(e)), sin(radians(e))
    t = ((q[0] - p[0]) * f - (q[1] - p[1]) * c) / (a * f - b * c)
    return (p[0] + t * a, p[1] + t * b)


class Fg:
    """Points and objects of one drawing; every marked angle is compared with its given size."""

    def __init__(self, height=190):
        self.p, self.o, self.s, self.h, self.k, self.l = {}, [], [], height, 0, []

    def pt(self, xy, name=None):
        self.k += 1
        i = name or f"_{self.k}"
        self.p[i] = (float(xy[0]), float(xy[1]))
        if name:
            self.s.append(name)
        return i

    def seg(self, a, b, label=None, **kw):
        self.o.append(seg(a, b, label, **kw))

    def text(self, xy, t):
        self.o.append(note(self.pt(xy), t))

    def ang(self, at, a, b, label=None, value=None, side=None, **kw):
        """An angle mark; its label is set in out(), clear of every line. side: a direction for a label beside the angle."""
        if value is not None:
            got = size(self.p[at], self.p[a], self.p[b])
            assert abs(got - float(value)) < 0.05, ("drawn angle", label, got, value)
        d = way(self.p[at], self.p[a])
        turn = (way(self.p[at], self.p[b]) - d + 180) % 360 - 180
        if label and label != "90°" and abs(abs(turn) - 90) < .5:  # an unlabelled 90° mark would be drawn as a right angle
            self.o.append(arc(at, .8, *sorted((d, d + turn)), color="accent"))
        else:
            self.o.append(ang(at, a, b, None, **kw))
        if label:
            self.l.append((at, a, b, label, side))

    def num(self, v, d1, d2, t):
        """The text t inside the angle at v between the directions d1 and d2."""
        h = ((d2 - d1 + 180) % 360 - 180) / 2
        self.text(pol(v, max(.95, .62 / sin(radians(abs(h)))), d1 + h), t)

    def line(self, a, b, name=None, arrows=0, **kw):
        """A line from a to b (points), its letter past b, the parallel marks near b."""
        i, j = self.pt(a), self.pt(b)
        if arrows:
            m = self.pt((a[0] + (b[0] - a[0]) * .74, a[1] + (b[1] - a[1]) * .74))
            self.seg(i, m, **kw)
            self.seg(m, j, arrows=arrows, **kw)
        else:
            self.seg(i, j, **kw)
        if name:
            self.text(pol(b, .55, way(a, b)), name)
        return i, j

    def labels(self):
        """Put every angle label inside its angle, near the arc, clear of lines, letters and other labels."""
        xs, ys = zip(*self.p.values())
        z = min(320 / (max(xs) - min(xs) + 2.4), self.h / (max(ys) - min(ys) + 2.4))  # pixels per unit, as drawn on the site
        r = min(.8 * z, 22)
        px = {k: (x * z, y * z) for k, (x, y) in self.p.items()}
        lines = [(px[o["from"]], px[o["to"]]) for o in self.o if o["kind"] == "segment"]
        boxes = [(*px[o["at"]], len(o["label"]) * 3.6, 7) for o in self.o if o["kind"] == "text"] + [(*px[k], 9, 9) for k in self.s]

        def clear(x, y, w):
            if any(abs(x - u) < w + a + 2 and abs(y - v) < 7 + b + 1 for u, v, a, b in boxes):
                return False
            for (x1, y1), (x2, y2) in lines:
                m = max(2, int(((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5 / 2))
                if any(abs(x1 + (x2 - x1) * i / m - x) < w + 2 and abs(y1 + (y2 - y1) * i / m - y) < 8 for i in range(m + 1)):
                    return False
            return True
        for at, a, b, label, side in sorted(self.l, key=lambda q: size(self.p[q[0]], self.p[q[1]], self.p[q[2]])):
            v, w = px[at], len(label) * 3.3
            d1 = way(v, px[a])
            turn = (way(v, px[b]) - d1 + 180) % 360 - 180
            best = None
            for t in ([None] if side is not None else [k / 20 for k in range(3, 18)]):
                d = side if t is None else d1 + turn * t
                for q in range(int(r) + 9, 105, 2):
                    x, y = pol(v, q, d)
                    # the nearest point of the text box must stay outside the arc
                    if max(abs(x - v[0]) - w, 0) ** 2 + max(abs(y - v[1]) - 6, 0) ** 2 > (r + 2) ** 2 and clear(x, y, w):
                        cost = q + (0 if t is None else 14 * abs(t - .5))
                        best = min(best or (cost, x, y), (cost, x, y))
                        break
            assert best, ("no room for the label", label)
            boxes.append((best[1], best[2], w, 7))
            self.o.append(note(self.pt((best[1] / z, best[2] / z)), label, color="accent"))

    def out(self):
        self.labels()
        self.l = []
        return geo_fig(self.p, self.o, show=self.s, height=self.h)


QUAD = ("ul", "ur", "ll", "lr")
STD = {(i, q): str(4 * i + j + 1) for i in (0, 1) for j, q in enumerate(QUAD)}
WHERE = {k: (int(k > 4), QUAD[(k - 1) % 4]) for k in range(1, 9)}


def trans(dirs, td, nums=None, marks=(), names="km", t="t", gap=3.6, side=3.6, par=0, rot=0, height=200):
    """Lines at `dirs` degrees, top to bottom, cut by a line at td degrees. nums {(i, quadrant): text};
    marks (i, quadrant, label, size). Every size is checked against the drawing."""
    f = Fg(height)
    step = gap / sin(radians(td))
    V = [pol((0, 0), -i * step, td) for i in range(len(dirs))]
    lo, hi = min(v[0] for v in V) - side, max(v[0] for v in V) + side

    def turn(q):
        return pol((0, 0), (q[0] ** 2 + q[1] ** 2) ** .5, way((0, 0), q) + rot) if rot else q
    ext = 1.9 / sin(radians(td))
    b_, a_ = f.line(turn(pol(V[-1], -ext, td)), turn(pol(V[0], ext, td)), t)
    ends = []
    for v, d, name in zip(V, dirs, names):
        ends.append(f.line(*(turn((x, v[1] + (x - v[0]) * tan(radians(d)))) for x in (lo, hi)), name, arrows=par))
    vs = [f.pt(turn(v)) for v in V]

    def arm(i, q):
        return (a_ if q[0] == "u" else b_, ends[i][q[1] == "r"])
    for (i, q), s in (nums or {}).items():
        v = f.p[vs[i]]
        f.num(v, *(way(v, f.p[e]) for e in arm(i, q)), s)
    for i, q, label, v in marks:
        f.ang(vs[i], *arm(i, q), label, v)
    return f.out()


NOTPAR = trans([7, -5], 64, STD)  # two lines that are not parallel


def eight(v2=62):
    """The usual eight angles at two parallel lines; ∠2 has v2 degrees."""
    return trans([0, 0], v2, STD, par=1)


def mark2(td, p, q, u, w):
    """Two marked expressions: u = (a, b, size) at the upper line, w at the lower one."""
    return trans([0, 0], td, marks=[(0, p, lb(*u[:2]), u[2]), (1, q, lb(*w[:2]), w[2])], par=1, side=4.2, gap=4.2, height=215)


def bend(da, db, h1=2.5, h2=2.5, reach=2.0, height=190):
    """k on top through A, m below through B, and the broken line A, V, B between them.
    da, db: directions of the rays from A to V and from B to V. Returns (figure, ends of k and m)."""
    A_, V = (0, h1 + h2), (-h1 * cot(da), h2)
    B_ = (V[0] - h2 * cot(db), 0)
    f = Fg(height)
    xs = [q[0] for q in (A_, V, B_)]
    lo, hi = min(xs) - reach, max(xs) + reach
    kl, kr = f.line((lo, A_[1]), (hi, A_[1]), "k", arrows=1)
    ml, mr = f.line((lo, 0), (hi, 0), "m", arrows=1)
    f.pt(A_, "A"), f.pt(V, "V"), f.pt(B_, "B")
    f.seg("A", "V"), f.seg("V", "B")
    return f, dict(kl=kl, kr=kr, ml=ml, mr=mr)


ARITH = ("Тооцоогоо шалгаарай.", "Check your calculation.")
NO_RIGHT = ("Энд тэгш өнцөг өгөгдөөгүй.", "No right angle is given here.")
SUPPL = ("Энэ нь олох өнцгийн дүүргэгч.", "That is the supplement of the angle you need.")
SWAP = ("$x$, $y$-ийн байрыг сольжээ.", "The values of $x$ and $y$ are swapped.")

# ================================================================= A
A = Part("A", 1, ("Өнцгийн хосыг таних", "Naming the angle pairs"),
         ("Өнцгийн хосыг зөвхөн байрлалаар нь таниарай. Шулуунууд параллель байх албагүй.", "Recognise a pair by its position only. The lines need not be parallel."),
         ("Огтлогч шулууны үүсгэх өнцгийн хосыг байрлалаар нь нэрлэх.", "Name the angle pairs at a transversal by position."),
         ("Эхлээд огтлогч шулууныг олоод, өнцөг хоёр шулууны хооронд уу, гадна уу, огтлогчийн нэг талд уу, хоёр талд уу гэдгийг харна.",
          "First find the transversal, then see whether each angle is between the two lines or outside, and on which side of the transversal."))


def relwhy(a, b):
    r = rel(a, b)
    if r == "n":
        return (f"{an(a)}, {an(b)} хоёрын нэг нь дотоод, нөгөө нь гадаад өнцөг. Ийм хос тусгай нэргүй.", f"One of {an(a)} and {an(b)} is interior and the other is exterior. This pair has no special name.")
    if r == "l":
        return (f"{an(a)} ба {an(b)} нь хамар өнцгүүд.", f"{an(a)} and {an(b)} form a linear pair.")
    return (f"{an(a)} ба {an(b)} нь {REL[r][0]} өнцгүүд.", f"{an(a)} and {an(b)} are {REL[r][1]} angles.")


@A.kind("figure", 1, [(2, "corr"), (6, "ai"), (1, "ae")])
def _(a, r):
    ans = next(b for b in range(1, 9) if b != a and rel(a, b) == r)
    order = {"ai": 0, "ae": 1, "corr": 2, "si": 3, "v": 4}
    others = sorted((b for b in range(1, 9) if b not in (a, ans)), key=lambda b: (order.get(rel(a, b), 5), b))
    why = {"corr": (f"{an(ans)} нь нөгөө огтлолцол дээр {an(a, 'com')} ижил буланд байна.", f"{an(ans)} is in the same corner as {an(a)} at the other crossing."),
           "ai": (f"{an(a)} ба {an(ans)} хоёулаа $k$, $m$ шулууны хооронд, $t$ шулууны хоёр талд байна.", f"{an(a)} and {an(ans)} both lie between $k$ and $m$, on opposite sides of $t$."),
           "ae": (f"{an(a)} ба {an(ans)} хоёулаа $k$, $m$ шулууны гадна, $t$ шулууны хоёр талд байна.", f"{an(a)} and {an(ans)} both lie outside $k$ and $m$, on opposite sides of $t$.")}[r]
    return P(f"Зурагт $t$ шулуун $k$, $m$ шулууныг огтолжээ. {an(a, 'com')} {REL[r][0]} хос болох өнцгийн дугаарыг бичээрэй.",
             f"In the figure, line $t$ cuts lines $k$ and $m$. Write the number of the angle that forms a pair of {REL[r][1]} angles with {an(a)}.",
             n(ans), [(n(b), f"pair-{rel(a, b)}", relwhy(a, b)) for b in others], why,
             (f"$m$ шулууны огтлолцол дээр {an(a, 'com')} ижил байрлалтай буланг хайгаарай: дээр үү, доор уу, зүүн үү, баруун уу?", f"At the crossing on $m$, look for the corner in the same position as {an(a)}: above or below, left or right?") if r == "corr" else
             (f"{an(a)} $k$, $m$ шулууны хооронд байна уу, гадна байна уу? Хариу мөн тийм байх ба $t$ шулууны нөгөө талд байна.", f"Is {an(a)} between lines $k$ and $m$, or outside them? The answer is placed the same way, on the other side of $t$."),
             [f"Eq({a} + 4, {ans})" if r == "corr" else f"Eq({a} + {ans}, 9)"], fig=NOTPAR)


@A.kind("recall", 1, [((0, "lr"), (1, "ur"), "si", 97, 74), ((0, "ul"), (1, "ul"), "corr", 80, 112), ((0, "ur"), (1, "ll"), "ae", 100, 66)])
def _(p, q, r, rot, td):
    a, b = (next(k for k, w in WHERE.items() if w == s) for s in (p, q))
    assert rel(a, b) == r
    why = {"si": ("Хоёр өнцөг $a$, $b$ шулууны хооронд, $c$ шулууны нэг талд байна.", "Both angles lie between $a$ and $b$, on the same side of $c$."),
           "corr": ("Хоёр өнцөг хоёр огтлолцол дээр ижил буланд байна.", "The two angles are in the same corner at the two crossings."),
           "ae": ("Хоёр өнцөг $a$, $b$ шулууны гадна, $c$ шулууны хоёр талд байна.", "Both angles lie outside $a$ and $b$, on opposite sides of $c$.")}[r]
    bad = {"corr": ("Харгалзах өнцгүүд хоёр огтлолцол дээр ижил буланд байдаг.", "Corresponding angles are in the same corner at both crossings."),
           "si": ("Нэг талын дотоод өнцгүүд хоёулаа хоёр шулууны хооронд байдаг.", "Same-side interior angles are both between the two lines."),
           "v": ("Босоо өнцгүүд нэг оройтой.", "Vertical angles share one vertex."),
           "ai": ("Дотоод солбисон өнцгүүд хоёр шулууны хооронд, огтлогчийн хоёр талд байдаг.", "Alternate interior angles are between the two lines, on opposite sides of the transversal.")}
    opts = ["corr", "si", "v"] if r == "ae" else [x for x in ("ai", "corr", "si", "v") if x != r]
    return P(f"Зурагт $c$ шулуун $a$, $b$ шулууныг огтолжээ. {an(1)} ба {an(2)} ямар хос өнцөг вэ? «харгалзах», «дотоод солбисон», «гадаад солбисон», «нэг талын дотоод» гэсэн нэрсийн нэгийг бичээрэй.",
             f"In the figure, line $c$ cuts lines $a$ and $b$. What kind of pair are {an(1)} and {an(2)}? Answer with one of the names “corresponding”, “alternate interior”, “alternate exterior”, “same-side interior”.",
             REL[r], [(REL[x], f"pair-{x}", bad[x]) for x in opts], why,
             ("$c$ нь огтлогч шулуун. Хоёр өнцөг түүний нэг талд байна уу?", "Line $c$ is the transversal. Are both angles on one side of it?"),
             [f"Eq({a} + 4, {b})" if r == "corr" else f"Eq({b} - {a}, 2)" if r == "si" else f"Eq({a} + {b}, 9)"],
             fig=trans([5, -4], td, {p: "1", q: "2"}, names="ab", t="c", rot=rot))


@A.kind("figure", 2, [("b", "a", "c"), ("a", "b", "c"), ("c", "a", "b")])
def _(t, u, w):
    D, O = {"a": 12, "b": 72, "c": 145}, {"a": (0, 0), "b": (-1.6, 0), "c": (3.4, 0)}
    f = Fg(215)
    X_ = {frozenset(s): meet(O[s[0]], D[s[0]], O[s[1]], D[s[1]]) for s in ("ab", "bc", "ac")}
    for L in "abc":
        v = sorted((q for s, q in X_.items() if L in s), key=lambda q: q[0] * cos(radians(D[L])) + q[1] * sin(radians(D[L])))
        f.line(pol(v[0], -2.2, D[L]), pol(v[1], 2.2, D[L]), L)
    far = X_[frozenset((u, w))]
    v1, v2 = X_[frozenset((t, u))], X_[frozenset((t, w))]
    f.num(v1, way(v1, v2), way(v1, far), "1")        # inside the triangle
    f.num(v2, way(v2, v1), way(v2, far) + 180, "2")  # on the other side of t
    return P(f"Зурагт гурван шулуун хос хосоороо огтлолцжээ. {an(1)}, {an(2)} хосын хувьд огтлогч нь болох шулууны үсгийг бичээрэй.",
             f"In the figure, three lines cross in pairs. Write the letter of the line that is the transversal for the pair {an(1)}, {an(2)}.",
             f"${t}$", [(f"${u}$", "wrong-transversal", (f"${u}$ шулуун {an(2, 'gen')} оройг дайрахгүй.", f"Line ${u}$ does not pass through the vertex of {an(2)}.")),
                        (f"${w}$", "wrong-transversal", (f"${w}$ шулуун {an(1, 'gen')} оройг дайрахгүй.", f"Line ${w}$ does not pass through the vertex of {an(1)}.")),
                        (("ийм шулуун байхгүй", "there is no such line"), "wrong-transversal", ("Хоёр өнцгийн оройг хоёуланг нь дайрсан шулуун зурагт бий.", "The figure does have a line through both vertices."))],
             (f"{an(1, 'gen')} орой ${t}$, ${u}$ шулууны, {an(2, 'gen')} орой ${t}$, ${w}$ шулууны огтлолцол. Хоёуланг нь дайрах шулуун нь ${t}$.",
              f"The vertex of {an(1)} is where ${t}$ and ${u}$ cross, and the vertex of {an(2)} is where ${t}$ and ${w}$ cross. The line through both is ${t}$."),
             ("Огтлогч шулуун хоёр өнцгийн оройг хоёуланг нь дайрна.", "The transversal passes through the vertices of both angles."),
             [f"Eq(Intersection({fs(t + u)}, {fs(t + w)}), {fs(t)})"], fig=f.out())


@A.kind("figure", 2, [(0, (3, 8, 5, 1, 6, 2, 7, 4)), (1, (5, 2, 7, 4, 1, 8, 3, 6)), (2, (7, 4, 1, 6, 3, 5, 8, 2))])
def _(mode, perm):
    at = {perm[j]: WHERE[j + 1] for j in range(8)}
    num = {v: k for k, v in at.items()}
    inner = {k for k, (i, q) in at.items() if (i, q[0]) in ((0, "l"), (1, "u"))}
    left = {k for k, (i, q) in at.items() if q[1] == "l"}
    onk = {k for k, (i, q) in at.items() if i == 0}
    al = set(range(1, 9))
    if mode == 0:
        c = [al - inner, al - onk, left]
        st = ("Миний өнцөг гадаад өнцөг. Орой нь $m$ шулуун дээр. $t$ шулууны зүүн талд байна.", "My angle is an exterior angle. Its vertex is on line $m$. It lies to the left of $t$.")
        hint = ("$m$ шулуун дээр оройтой, гадна талд байгаа хоёр өнцгийг эхлээд олоорой.", "First find the two exterior angles with their vertex on $m$.")
        near = [((1, "lr"), "side"), ((1, "ul"), "io"), ((0, "ul"), "line")]
    elif mode == 1:
        g = num[(0, "ul")]
        c = [inner, onk, al - {g, num[(0, "lr")]}]
        st = (f"Миний өнцөг дотоод өнцөг бөгөөд {an(g, 'com')} нэг оройтой. Гэхдээ {an(g, 'com')} босоо өнцөг биш.", f"My angle is an interior angle with the same vertex as {an(g)}. But it is not vertical to {an(g)}.")
        hint = (f"{an(g, 'com')} нэг оройтой хоёр дотоод өнцөг бий.", f"There are two interior angles with the same vertex as {an(g)}.")
        near = [((0, "lr"), "vert"), ((0, "ur"), "io"), ((1, "ul"), "line")]
    else:
        g = num[(1, "lr")]
        c = [al - inner, onk, al - left]
        st = (f"Миний өнцөг ба {an(g)} өөр өөр оройтой гадаад өнцгүүд. Хоёулаа $t$ шулууны нэг талд байна.", f"My angle and {an(g)} are exterior angles at different vertices. Both lie on the same side of $t$.")
        hint = (f"{an(g)} $t$ шулууны аль талд байна вэ?", f"On which side of $t$ is {an(g)}?")
        near = [((0, "ul"), "side"), ((0, "lr"), "io"), ((1, "ur"), "io")]
    ans = set.intersection(*c)
    assert len(ans) == 1
    ans = ans.pop()
    W_ = {"side": ("Энэ өнцөг $t$ шулууны нөгөө талд байна.", "This angle is on the other side of $t$."), "io": ("Дотоод ба гадаад өнцгийг сольжээ.", "Interior and exterior are mixed up."),
          "line": ("Энэ өнцгийн орой өөр шулуун дээр байна.", "The vertex of this angle is on the other line."), "vert": ("Энэ нь яг тэр босоо өнцөг. Түүнийг хассан байсан.", "That is exactly the vertical angle that was ruled out.")}
    f3 = ", ".join("FiniteSet(" + ", ".join(map(str, sorted(s))) + ")" for s in c)
    return P(f"Зурагт $t$ шулуун $k$, $m$ шулууныг огтолжээ. Анар нэг өнцөг бодоод: «{st[0]}» гэв. Тэр өнцгийн дугаарыг бичээрэй.",
             f"In the figure, line $t$ cuts lines $k$ and $m$. Anar thinks of one angle and says: “{st[1]}” Write the number of that angle.",
             n(ans), [(n(num[s]), f"clue-{w}", W_[w]) for s, w in near],
             (f"Бүх нөхцөлийг зэрэг хангах ганц өнцөг нь {an(ans)}.", f"The only angle that fits every clue is {an(ans)}."), hint, [f"Eq(Intersection({f3}), FiniteSet({ans}))"],
             fig=trans([-6, 5], 112, {w: str(k) for k, w in at.items()}))


@A.kind("figure", 2, [("AC", "AB", "CD", "BAC", "ACD", ("ACB", "CAD", "ABC")), ("AC", "AD", "BC", "CAD", "ACB", ("ACD", "BAC", "ADC")), ("BD", "AB", "CD", "ABD", "BDC", ("ADB", "CBD", "BCD"))])
def _(d, s1, s2, g, ans, bad):
    f = Fg(190)
    for k, v in {"A": (0, 0), "B": (6.4, -.5), "C": (5.2, 3.9), "D": (.9, 3.3)}.items():
        f.pt(v, k)
    for u, v in ("AB", "BC", "CD", "DA", d):
        f.seg(u, v)
    return P(f"Зурагт ${d}$ нь ${s1}$, ${s2}$ шулуунуудын огтлогч. $\\angle {g}$-тэй дотоод солбисон хос болох өнцгийг гурван үсгээр нэрлээрэй. Оройг дунд нь бичнэ.",
             f"In the figure, ${d}$ is a transversal of lines ${s1}$ and ${s2}$. Name with three letters the angle that forms an alternate interior pair with $\\angle {g}$. Write the vertex in the middle.",
             f"${ans}$", [(f"${bad[0]}$", "wrong-transversal", (f"Энэ өнцгийн тал ${s2}$ шулуун дээр байхгүй. Нөгөө хоёр талын солбисон хосод хамаарна.", f"This angle has no side on line ${s2}$. It belongs to the other pair of sides.")),
                          (f"${bad[1]}$", "same-vertex", (f"Энэ нь $\\angle {g}$-тэй нэг оройтой. Нөгөө шулуун дээрх өнцгийг хайна.", f"It has the same vertex as $\\angle {g}$. Look at the other line.")),
                          (f"${bad[2]}$", "diagonal-missed", (f"Энэ өнцгийн аль ч тал ${d}$ огтлогч дээр биш.", f"Neither side of this angle runs along the transversal ${d}$."))],
             (f"${d}$ огтлогч ба ${s2}$ шулууны үүсгэх, хоёр шулууны хооронд, огтлогчийн нөгөө талд орших өнцөг нь $\\angle {ans}$.",
              f"The angle that ${d}$ makes with line ${s2}$, between the two lines and on the other side of the transversal, is $\\angle {ans}$."),
             (f"Бусад талыг далдлаад зөвхөн ${s1}$, ${s2}$ шулуун ба ${d}$ огтлогчийг хараарай.", f"Cover the other sides and look only at lines ${s1}$, ${s2}$ and the transversal ${d}$."),
             [f"Eq(Union({fs(d)}, {fs(s2)}), {fs(ans)})"], fig=f.out())


@A.kind("find-the-mistake", 2, [(((3, 6, "ai"), (2, 6, "corr"), (4, 6, "ai"), (1, 8, "ae")), 3), (((1, 5, "corr"), (2, 8, "ae"), (4, 5, "ai"), (3, 5, "si")), 2), (((2, 7, "ae"), (4, 6, "si"), (3, 7, "corr"), (5, 4, "ae")), 4)])
def _(rows, bad):
    assert [i + 1 for i, (a, b, r) in enumerate(rows) if rel(a, b) != r] == [bad]
    a, b, r = rows[bad - 1]

    def tb(k):
        return table(("№" if k == 0 else "No.", ("Хос", "Pair")[k], ("Нэр", "Name")[k]), [(str(i + 1), f"$\\angle {x}$, $\\angle {y}$", REL[z][k]) for i, (x, y, z) in enumerate(rows)])
    wrong = [(n(i + 1), "row-is-right", (f"Энэ мөр зөв: {an(x)} ба {an(y)} нь {REL[z][0]} өнцгүүд.", f"That row is right: {an(x)} and {an(y)} are {REL[z][1]} angles.")) for i, (x, y, z) in enumerate(rows) if i + 1 != bad]
    tr = REL[rel(a, b)]
    return P(f"Зурагт $t$ шулуун $k$, $m$ шулууныг огтолжээ. Хүснэгтийн нэг мөрөнд хосын нэрийг буруу бичсэн. Тэр мөрийн дугаарыг бичээрэй.{tb(0)}",
             f"In the figure, line $t$ cuts lines $k$ and $m$. One row of the table gives a pair the wrong name. Write the number of that row.{tb(1)}",
             n(bad), wrong, (f"{an(a)} ба {an(b)} нь {REL[r][0]} биш, {tr[0]} өнцгүүд.", f"{an(a)} and {an(b)} are {tr[1]} angles, not {REL[r][1]} angles."),
             ("Мөр бүрд асуугаарай: хооронд уу, гадна уу, огтлогчийн нэг талд уу, хоёр талд уу?", "For each row ask: between or outside, same side or opposite sides?"),
             [f"Ne({a} + {b}, 9)" if rel(a, b) != "ai" else f"Eq(Abs({a} - {b}), 1)"], fig=NOTPAR)


ASN = ("Энэ өгүүлбэр хэзээ үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", "When is this statement true? Answer with one of the words “always”, “sometimes”, “never”.")
AS = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


def asn(r, why, extra):
    """Wrong options of an always / sometimes / never question."""
    return [(AS[k], f"not-{AS[k][1]}", why[k]) for k in "asn" if k != r] + [extra]


@A.kind("explain", 2, [("s", "Дотоод солбисон хоёр өнцөг тэнцүү байна.", "Two alternate interior angles are equal."),
                       ("a", "Харгалзах хоёр өнцгийн нэг нь дотоод, нөгөө нь гадаад өнцөг байна.", "One of two corresponding angles is interior and the other is exterior."),
                       ("n", "Гадаад солбисон хоёр өнцөг огтлогч шулууны нэг талд байна.", "Two alternate exterior angles lie on the same side of the transversal.")])
def _(r, mn, en):
    why = {"s": ("Нэр нь зөвхөн байрлалыг заана. Хоёр шулуун параллель бол өнцгүүд тэнцүү, параллель биш бол тэнцүү биш.", "The name tells only the position. The angles are equal when the two lines are parallel, and different when they are not."),
           "a": ("Харгалзах өнцгүүд хоёр огтлолцол дээр ижил буланд байдаг. Тэр булан нэг огтлолцол дээр хоёр шулууны гадна, нөгөө дээр нь хооронд нь таарна.", "Corresponding angles are in the same corner at both crossings. That corner is outside the two lines at one crossing and between them at the other."),
           "n": ("Солбисон гэдэг нэр нь огтлогчийн хоёр талд байдаг гэсэн үг.", "The word alternate means that they lie on opposite sides of the transversal.")}[r]
    fb = {"s": {"a": ("Параллель биш хоёр шулуун зураад шалгаарай.", "Try two lines that are not parallel."), "n": ("Параллель хоёр шулуун зураад шалгаарай.", "Try two parallel lines.")},
          "a": {"s": ("Дөрвөн харгалзах хосыг бүгдийг нь шалгаарай.", "Check all four corresponding pairs."), "n": ("Нэг харгалзах хосыг зураад, хоёр шулууны хооронд аль нь байгааг хараарай.", "Draw one corresponding pair and see which angle is between the lines.")},
          "n": {"s": ("Гадаад солбисон хос хоёрхон бий. Хоёуланг нь шалгаарай.", "There are only two alternate exterior pairs. Check both."), "a": ("Огтлогчийн нэг талд байгаа гадаад хос өөр нэртэй.", "An exterior pair on one side of the transversal has another name.")}}[r]
    chk = {"s": "Ne(180 - 60, 180 - 65)", "a": "Eq(Intersection(FiniteSet(1+4, 2+4, 3+4, 4+4), FiniteSet(5, 6)), FiniteSet(1+4, 2+4))", "n": "Ne(Mod(1, 2), Mod(8, 2))"}[r]
    ext = (("зөвхөн огтлогч перпендикуляр үед", "only when the transversal is perpendicular"), "perpendicular-only", ("Огтлогч налуу байх үед ч шалгаж үзээрэй.", "Check a slanted transversal too."))
    return P(f"Огтлогч шулуун хоёр шулууныг огтолжээ. «{mn}» {ASN[0]}", f"A transversal cuts two lines. “{en}” {ASN[1]}", AS[r], asn(r, fb, ext), why,
             ("Параллель ба параллель биш хоёр тохиолдлыг зураарай.", "Draw both cases: parallel lines and lines that are not parallel."), [chk])


# ================================================================= B
B = Part("B", 1, ("Параллель шулууны өнцгүүд", "Angles at parallel lines"),
         ("Шулуунууд параллель. Нэг өнцгөөс бусдыг нь олоорой.", "The lines are parallel. Get from one angle to the others."),
         ("Параллель шулууны нэг өнцгөөс бусад өнцгийг олох.", "Find the other angles at parallel lines from one of them."),
         ("Параллель шулууныг огтлоход өнцгүүд хоёрхон утга авна: $a$ ба $180^\\circ - a$. Харгалзах ба солбисон өнцгүүд тэнцүү, нэг талын дотоод өнцгүүд нийлээд $180^\\circ$.",
          "At parallel lines the angles take only two values, $a$ and $180^\\circ - a$. Corresponding and alternate angles are equal, and same-side interior angles add up to $180^\\circ$."))


@B.kind("figure", 1, [(62, "ul", "lr", "ae"), (74, "lr", "ur", "si"), (47, "ur", "lr", None)])
def _(td, p, q, r):
    g, v = (td if s in ("ur", "ll") else 180 - td for s in (p, q))
    if r == "ae":
        why = (f"Тэмдэглэсэн хоёр өнцөг гадаад солбисон өнцөг. $k \\parallel m$ тул тэнцүү: $x = {v}$.", f"The two marked angles are alternate exterior angles. Since $k \\parallel m$, they are equal: $x = {v}$.")
        flip = ("Хоёр өнцөг хоёулаа мохоо байна. Нийлбэр нь $180^\\circ$ биш.", "Both angles are obtuse, so they do not add up to $180^\\circ$.")
    else:
        a = ("Тэмдэглэсэн хоёр өнцөг нэг талын дотоод өнцөг", "The two marked angles are same-side interior angles") if r else (f"$x^\\circ$ өнцгийн хамар өнцөг нь ${g}^\\circ$ өнцөгтэй харгалзана", f"The angle that forms a linear pair with $x^\\circ$ corresponds to the ${g}^\\circ$ angle")
        why = (f"{a[0]}. $k \\parallel m$ тул $x = 180 - {g} = {v}$.", f"{a[1]}. Since $k \\parallel m$, $x = 180 - {g} = {v}$.")
        flip = ("Нэг хурц, нэг мохоо өнцөг тэнцүү байж чадахгүй.", "An acute angle and an obtuse angle cannot be equal.")
    return P("Зурагт $k \\parallel m$. $x$-ийг олоорой.", "In the figure, $k \\parallel m$. Find $x$.", n(v),
             [(n(180 - v), "equal-or-supplement", flip), (n(abs(g - 90)), "right-angle-used", NO_RIGHT), (n(360 - g), "full-turn", ("Тэмдэглэсэн хоёр өнцөг бүтэн эргэлт үүсгэхгүй.", "The two marked angles do not make a full turn."))],
             why, ("$x^\\circ$ өнцөг хурц уу, мохоо юу?", "Is the $x^\\circ$ angle acute or obtuse?"), [f"Eq({g}, {v})" if r == "ae" else f"Eq({g} + {v}, 180)"],
             fig=trans([0, 0], td, marks=[(0, p, f"{g}°", g), (1, q, "x°", v)], par=1))


@B.kind("reverse", 1, [(38,), (26,), (52,)])
def _(d):
    v = Q(180 - d, 2)
    return P(f"Параллель хоёр шулууныг нэг шулуунаар огтлоход үүссэн өнцгүүдийн нэг нь нөгөөгөөсөө ${d}^\\circ$ их. Бага өнцөг нь хэдэн градус вэ?",
             f"One of the angles that a line makes with two parallel lines is ${d}^\\circ$ larger than another. How many degrees is the smaller angle?",
             dg(v), [(dg(v + d), "other-angle", ("Энэ нь их өнцөг.", "That is the larger angle.")), (dg(180 - d), "stopped-early", ("Зөрүүг хассаны дараа хоёр тэнцүү өнцөг үлдэнэ. Хоёрт хуваагаагүй байна.", "After taking away the difference, two equal angles are left. It still has to be halved.")), (dg(90 - d), "ninety-or-180", ("Өнцгүүдийн нийлбэр $90^\\circ$ биш, $180^\\circ$.", "The angles add up to $180^\\circ$, not $90^\\circ$."))],
             (f"Ийм хоёр өнцөг тэнцүү биш бол нийлээд $180^\\circ$. Бага өнцгийг $x$ гэвэл $x + (x + {d}) = 180$, эндээс $x = {rat(v)}$.", f"Two such angles that are not equal add up to $180^\\circ$. With $x$ for the smaller one, $x + (x + {d}) = 180$, so $x = {rat(v)}$."),
             ("Параллель шулууны хоёр өнцөг тэнцүү биш бол нийлбэр нь хэд вэ?", "If two angles at parallel lines are not equal, what is their sum?"), [f"Eq({v} + ({v} + {d}), 180)"])


def zigzag(th, k):
    f = Fg(185 if k == 3 else 225)
    q, names = (0, 0), "ABCDEF"
    f.pt(q, "A")
    for i in range(k + 1):
        q = pol(q, 2.7 if i % 2 else 4.6, 180 - th if i % 2 else 0)
        f.pt(q, names[i + 1])
        f.seg(names[i], names[i + 1], arrows=1 + i % 2)
    for i in range(1, k + 1):
        assert abs(size(f.p[names[i]], f.p[names[i - 1]], f.p[names[i + 1]]) - th) < 1e-6
    return f.out()


@B.kind("figure", 2, [(3, 165), (4, 248), (3, 126)])
def _(k, s):
    v = Q(s, k)
    tail = "" if k == 3 else ", $CD \\parallel EF$"
    sm = " + ".join(f"\\angle {c}" for c in "BCDE"[:k])
    more = ("", "") if k == 3 else (" $CD \\parallel EF$ тул $\\angle D = \\angle E$.", " $CD \\parallel EF$ gives $\\angle D = \\angle E$.")
    return P(f"Зурагт $AB \\parallel CD$, $BC \\parallel DE${tail}. ${sm} = {s}^\\circ$ бол $\\angle C$ хэдэн градус вэ?", f"In the figure, $AB \\parallel CD$, $BC \\parallel DE${tail}. If ${sm} = {s}^\\circ$, how many degrees is $\\angle C$?",
             dg(v), [(dg(180 - v), "equal-or-supplement", ("$\\angle B$ ба $\\angle C$ нэг талын дотоод биш, дотоод солбисон өнцөг.", "$\\angle B$ and $\\angle C$ are alternate interior angles, not same-side interior angles.")), (dg(Q(s, 2)), "count-wrong", ("Нийлбэрт хэдэн өнцөг орсныг тоолоорой.", "Count how many angles are in the sum.")), (dg(abs(180 - s)), "sum-is-180", ("Энэ нийлбэрийг $180^\\circ$-тай жиших шалтгаан алга.", "There is no reason to compare this sum with $180^\\circ$."))],
             (f"$AB \\parallel CD$ тул $\\angle B = \\angle C$, $BC \\parallel DE$ тул $\\angle C = \\angle D$ (дотоод солбисон өнцгүүд).{more[0]} Өнцгүүд бүгд тэнцүү: ${s} \\div {k} = {rat(v)}$.",
              f"$AB \\parallel CD$ gives $\\angle B = \\angle C$, and $BC \\parallel DE$ gives $\\angle C = \\angle D$ (alternate interior angles).{more[1]} All these angles are equal: ${s} \\div {k} = {rat(v)}$."),
             ("$AB \\parallel CD$ үед $BC$ нь огтлогч. $\\angle B$ ба $\\angle C$ ямар хос вэ?", "For $AB \\parallel CD$ the transversal is $BC$. What pair are $\\angle B$ and $\\angle C$?"), [f"Eq({k}*{S(v)}, {s})"], fig=zigzag(float(v), k))


def grid(a, b, th):
    """a level parallels crossed by b slanted ones; the angle th marked at the top left crossing."""
    td = min(th, 180 - th)
    f = Fg(205)

    def cross(i, j):
        return (j * 3.6 - i * 2.6 * cot(td), -i * 2.6)
    lo, hi = cross(a - 1, 0)[0] - 1.9, cross(0, b - 1)[0] + 1.9
    for i in range(a):
        f.line((lo, -i * 2.6), (hi, -i * 2.6), arrows=1)
    for j in range(b):
        f.line(pol(cross(0, j), 1.6, td), pol(cross(a - 1, j), -1.6, td), arrows=2)
    v, r, u = f.pt((0, 0)), f.pt((hi if th < 90 else lo, 0)), f.pt(pol((0, 0), 1.6, td))
    f.ang(v, r, u, f"{th}°", th)
    return f.out()


@B.kind("figure", 2, [(2, 2, 72), (3, 2, 65), (3, 3, 110)])
def _(a, b, t):
    v = 2 * a * b - 1
    return P(f"Зурагт хоорондоо параллель ${a}$ шулуун хоорондоо параллель өөр ${b}$ шулуунтай огтлолцжээ. Нэг өнцөг нь ${t}^\\circ$. Огтлолцлын цэгүүд дээрх бусад өнцгүүдээс хэд нь мөн ${t}^\\circ$ вэ?",
             f"In the figure, ${a}$ parallel lines cross ${b}$ other parallel lines. One angle is ${t}^\\circ$. How many of the other angles at the crossing points are also ${t}^\\circ$?",
             n(v), [(n(v + 1), "counted-itself", ("Өгсөн өнцгийг бас тоолжээ. Бусад өнцгийг асуусан.", "The given angle was counted too. The question is about the others.")), (n(4 * a * b), "all-angles", ("Энэ нь бүх өнцгийн тоо. Тэн хагас нь өөр хэмжээтэй.", "That is the number of all angles. Half of them have the other size.")), (n(a * b), "one-per-point", ("Огтлолцол бүрт ийм өнцөг хоёр бий: босоо өнцгүүд тэнцүү.", "There are two such angles at every crossing, because vertical angles are equal."))],
             (f"Огтлолцлын цэг ${a} \\cdot {b} = {a*b}$. Цэг бүрт ${t}^\\circ$ өнцөг хоёр бий, нийт ${2*a*b}$. Өгсөн нэгийг хасвал ${2*a*b} - 1 = {v}$.", f"There are ${a} \\cdot {b} = {a*b}$ crossings, each with two angles of ${t}^\\circ$, so ${2*a*b}$ in all. Without the given one, ${2*a*b} - 1 = {v}$."),
             ("Нэг огтлолцол дээр ийм өнцөг хэд байна вэ?", "How many such angles are there at one crossing?"), [f"Eq({a}*{b}*2 - 1, {v})"], fig=grid(a, b, t))


@B.kind("reverse", 2, [((2, 3, 6), 156, 5), ((1, 4, 6), 252, 8), ((1, 2, 5), 297, 7)])
def _(ks, s, q):
    c = [cls(k) for k in ks]
    if len(set(c)) == 1:
        v, g = Q(s, 3), ks[0]
        first = (f"Гурван өнцөг бүгд тэнцүү: ${s} \\div 3 = {rat(v)}$.", f"All three angles are equal: ${s} \\div 3 = {rat(v)}$.")
        chk, w2 = f"Eq(3*{S(v)}, {s})", (dg(Q(s, 2)), "count-wrong", ("Нийлбэрт хоёр биш, гурван тэнцүү өнцөг бий.", "There are three equal angles in the sum, not two."))
    else:  # two of them make 180, the third is what is left
        i, j = next((i, j) for i in range(3) for j in range(i + 1, 3) if c[i] != c[j])
        g, v = ks[3 - i - j], Q(s - 180)
        first = (f"{an(ks[i])} ба {an(ks[j])} нийлээд $180^\\circ$. Иймд $\\angle {g} = {s}^\\circ - 180^\\circ = {rat(v)}^\\circ$.", f"{an(ks[i])} and {an(ks[j])} add up to $180^\\circ$. So $\\angle {g} = {s}^\\circ - 180^\\circ = {rat(v)}^\\circ$.")
        chk, w2 = f"Eq(180 + {S(v)}, {s})", (dg(Q(s, 3)), "all-equal", ("Гурван өнцөг бүгд тэнцүү биш.", "The three angles are not all equal."))
    same = cls(g) == cls(q)
    ans = v if same else 180 - v
    end = (f" {an(q)} нь үүнтэй тэнцүү.", f" {an(q)} equals this.") if same else (f" {an(q)} нь үүнтэй тэнцүү биш, нийлээд $180^\\circ$ болно: $180 - {rat(v)} = {rat(ans)}$.", f" {an(q)} is not equal to this but makes $180^\\circ$ with it: $180 - {rat(v)} = {rat(ans)}$.")
    v2 = v if cls(g) == cls(2) else 180 - v
    sm = " + ".join(f"\\angle {k}" for k in ks)
    return P(f"Зурагт $k \\parallel m$. ${sm} = {s}^\\circ$ бол {an(q)} хэдэн градус вэ?", f"In the figure, $k \\parallel m$. If ${sm} = {s}^\\circ$, how many degrees is {an(q)}?",
             dg(ans), [(dg(180 - ans), "equal-or-supplement", (f"Энэ нь {an(q, 'com')} хамар өнцөг болох өнцгийн хэмжээ.", f"That is the size of an angle that forms a linear pair with {an(q)}.")), w2, (dg(360 - s), "full-turn", ("Эдгээр нь нэг цэгийг тойрсон бүх өнцөг биш.", "These are not all the angles around one point.")), (dg(90), "right-angle-used", NO_RIGHT)],
             (first[0] + end[0], first[1] + end[1]), ("Нийлбэрт тэнцүү өнцгүүд бий юу? Нийлээд $180^\\circ$ болох хоёр өнцөг бий юу?", "Does the sum contain equal angles? Does it contain two angles that add up to $180^\\circ$?"),
             [chk, f"Eq({S(ans)}, {S(v)})" if same else f"Eq({S(ans)} + {S(v)}, 180)"], fig=eight(float(v2)))


@B.kind("modelling", 2, [(65,), (130,), (40,)])
def _(b):
    figs = []
    for N in ("Х", "N"):
        f = Fg(205)
        Bp = pol((0, 0), 4.6, 90 - b)
        f.pt((0, 0), "A"), f.pt(Bp, "B")
        for z in ("A", "B"):
            u = f.pt((f.p[z][0], f.p[z][1] + 3))
            f.seg(z, u, arrows=1), f.text((f.p[z][0], f.p[z][1] + 3.5), N)
            if z == "A":
                na = u
        f.seg("A", "B")
        f.ang("A", na, "B", f"{b}°", b)
        figs.append(f.out())
    v = b + 180
    return P(f"Азимут гэдэг нь хойд зүгээс цагийн зүүний дагуу хэмжсэн өнцөг. Зурагт $A$ цэгээс $B$ цэг рүү явах замын азимут ${b}^\\circ$. $B$ цэгээс $A$ цэг рүү буцах замын азимут хэдэн градус вэ?",
             f"A bearing is an angle measured clockwise from north. In the figure, the bearing from point $A$ to point $B$ is ${b}^\\circ$. What is the bearing, in degrees, of the way back from $B$ to $A$?",
             dg(v), [(dg(180 - b), "stopped-early", ("Энэ нь $B$ цэг дээрх нэг талын дотоод өнцөг. Түүнийг цагийн зүүний эсрэг хэмжсэн байна.", "That is the same-side interior angle at $B$. It is measured anticlockwise.")), (dg(b), "same-direction", ("Энэ азимутаар явбал $A$ цэгээс улам холдоно.", "That bearing leads farther away from $A$.")), (dg(360 - b), "full-turn", (f"$B$ цэг дээр ${b}^\\circ$ биш, $180^\\circ - {b}^\\circ$ өнцөг үүснэ.", f"The angle at $B$ is $180^\\circ - {b}^\\circ$, not ${b}^\\circ$."))],
             (f"Хойд зүгийн шугамууд параллель тул $B$ цэг дээрх нэг талын дотоод өнцөг $180^\\circ - {b}^\\circ = {180-b}^\\circ$. Цагийн зүүний дагуу хэмжвэл $360^\\circ - {180-b}^\\circ = {v}^\\circ$.",
              f"The north lines are parallel, so the same-side interior angle at $B$ is $180^\\circ - {b}^\\circ = {180-b}^\\circ$. Measured clockwise it is $360^\\circ - {180-b}^\\circ = {v}^\\circ$."),
             ("$A$, $B$ цэгийн хойд зүгийн шугамууд параллель. $B$ цэг дээрх нэг талын дотоод өнцгийг эхлээд олоорой.", "The north lines at $A$ and $B$ are parallel. First find the same-side interior angle at $B$."), [f"Eq(360 - (180 - {b}), {v})"], fig=tuple(figs))


@B.kind("compare", 3, [(2,), (3,), (5,)])
def _(k):
    v = 180 // (k + 1)
    return P(f"Параллель хоёр шулууныг нэг шулуунаар огтолжээ. Нэг талын дотоод хоёр өнцгийн нэг нь $x^\\circ$, нөгөө нь түүнээс ${k}$ дахинаас ч илүү их. $x$ ямар утга авч болох вэ? Хариугаа давхар тэнцэтгэл бишээр бичээрэй.",
             f"A line crosses two parallel lines. One of two same-side interior angles is $x^\\circ$ and the other is more than ${k}$ times as large. What values can $x$ take? Write a double inequality.",
             f"$0 < x < {v}$", [(f"$x > {v}$", "sign-not-flipped", (f"$x$ их байх тусам нөгөө өнцөг багасна. $x = {v + 1}$ гэж шалгаарай.", f"The larger $x$ is, the smaller the other angle. Test $x = {v + 1}$.")), (f"$0 < x \\le {v}$", "end-included", (f"$x = {v}$ үед нөгөө нь яг ${k}$ дахин их болно.", f"When $x = {v}$, the other angle is exactly ${k}$ times as large.")), (f"$0 < x < {180 // k}$", "part-missed", ("Нийлбэрт $x$ өөрөө бас орно.", "The angle $x$ itself is also part of the sum."))],
             (f"Нөгөө өнцөг $180 - x$. Нөхцөлөөр $180 - x > {k}x$, эндээс $x < {v}$. Өнцөг эерэг тул $x > 0$.", f"The other angle is $180 - x$. The condition is $180 - x > {k}x$, so $x < {v}$. An angle is positive, so $x > 0$."),
             ("Нөгөө өнцгийг $x$-ээр илэрхийлээрэй.", "Write the other angle in terms of $x$."), [f"Eq(solve(180 - x - {k}*x, x)[0], {v})"])


# ================================================================= C
C = Part("C", 1, ("Тэгшитгэл зохиож өнцөг олох", "Equations for angles"),
         ("Хоёр өнцөг тэнцүү юү, нийлбэр нь $180^\\circ$ уу гэдгийг эхлээд шийдээрэй.", "First decide whether the two angles are equal or add up to $180^\\circ$."),
         ("Өнцгүүдийн хамаарлаар тэгшитгэл зохиож бодох.", "Set up and solve an equation from an angle pair."),
         ("Хосоо нэрлээд, тэнцүү бол илэрхийллүүдийг тэнцүүлж, дүүргэгч бол нийлбэрийг $180$-тай тэнцүүлнэ. Асуусан нь $x$ үү, өнцөг үү гэдгийг дахин уншина.",
          "Name the pair. If the angles are equal, set the expressions equal; if they are supplementary, set the sum equal to $180$. Read again whether $x$ or an angle is asked for."))


@C.kind("stripped-drill", 1, [((3, 10), (5, -30), 20, 70, "ur", "ll", 0), ((3, 5), (2, 15), 32, 101, "ll", "ul", 1), ((4, 8), (2, 22), 25, 72, "ul", "ur", 2)])
def _(u, w, x, td, p, q, mode):
    U, V = u[0] * x + u[1], w[0] * x + w[1]
    eq, sm = f"{ex(*u)} = {ex(*w)}", f"({ex(*u)}) + ({ex(*w)}) = 180"
    why = [("Тэмдэглэсэн өнцгүүд гадаад солбисон өнцөг тул тэнцүү.", "The marked angles are alternate exterior angles, so they are equal."),
           ("Тэмдэглэсэн өнцгүүд нэг талын дотоод өнцөг тул нийлбэр нь $180^\\circ$.", "The marked angles are same-side interior angles, so they add up to $180^\\circ$."),
           ("Доод өнцгийн хамар өнцөг нь дээд өнцөгтэй харгалзаж, тэнцүү. Иймд тэмдэглэсэн хоёр өнцгийн нийлбэр $180^\\circ$.", "The angle that forms a linear pair with the lower one corresponds to the upper one and equals it. So the two marked angles add up to $180^\\circ$.")][mode]
    good, bad = (eq, sm) if mode == 0 else (sm, eq)
    return P("Зурагт $k \\parallel m$. Тэмдэглэсэн хоёр илэрхийллийг ашиглан $x$-ийг олох тэгшитгэл бичээрэй. Бодох шаардлагагүй.", "In the figure, $k \\parallel m$. Use the two marked expressions to write an equation for finding $x$. Do not solve it.",
             f"${good}$", [(f"${bad}$", "equal-or-supplement", ("Тэмдэглэсэн хоёр өнцөг хоёулаа хурц байна.", "Both marked angles are acute.") if mode == 0 else ("Тэмдэглэсэн өнцгийн нэг нь хурц, нөгөө нь мохоо байна.", "One marked angle is acute and the other is obtuse.")),
                           (f"$({ex(*u)}) + ({ex(*w)}) = 90$", "ninety-or-180", NO_RIGHT), (f"$({ex(*u)}) + ({ex(*w)}) = 360$", "full-turn", ("Хоёр өнцөг бүтэн эргэлт үүсгэхгүй.", "The two angles do not make a full turn."))],
             why, ("Тэмдэглэсэн өнцгүүд хурц уу, мохоо юу?", "Are the marked angles acute or obtuse?"), [f"Eq({U}, {V})" if mode == 0 else f"Eq({U} + {V}, 180)"], fig=mark2(td, p, q, (*u, U), (*w, V)))


@C.kind("figure", 2, [((2, 30), (3, -25), 35), ((4, 6), (1, 24), 30), ((5, -20), (2, 11), 27)])
def _(u, w, x):
    U, V = u[0] * x + u[1], w[0] * x + w[1]
    lo, hi = sorted((U, V))
    return P("Зурагт $k \\parallel m$. Тэмдэглэсэн хоёр өнцгийн бага нь хэдэн градус вэ?", "In the figure, $k \\parallel m$. How many degrees is the smaller of the two marked angles?",
             dg(lo), [(dg(hi), "other-angle", ("Энэ нь их өнцөг.", "That is the larger angle.")), (dg(x), "x-not-angle", ("Энэ нь $x$-ийн утга. Өнцгийг олохын тулд орлуулна.", "That is the value of $x$. Substitute it to get the angle.")), (dg(90), "equal-or-supplement", ("Хоёр өнцөг тэнцүү биш.", "The two angles are not equal."))],
             (f"Дээд өнцгийн хамар өнцөг ба доод өнцөг харгалзах байрлалтай тул тэнцүү. Иймд тэмдэглэсэн хоёр өнцгийн нийлбэр $180^\\circ$: $({ex(*u)}) + ({ex(*w)}) = 180$, $x = {x}$. Өнцгүүд нь ${U}^\\circ$ ба ${V}^\\circ$.",
              f"The angle that forms a linear pair with the upper one corresponds to the lower one, so they are equal. That is why the two marked angles add up to $180^\\circ$: $({ex(*u)}) + ({ex(*w)}) = 180$ and $x = {x}$. The angles are ${U}^\\circ$ and ${V}^\\circ$."),
             ("Доод өнцгийг харгалзах өнцгөөр нь дээд огтлолцол руу зөөгөөрэй.", "Move the lower angle to the upper crossing by corresponding angles."), [f"Eq(Min({u[0]}*{x} + ({u[1]}), {w[0]}*{x} + ({w[1]})), {lo})", f"Eq({U} + {V}, 180)"],
             fig=mark2(U, "ur", "lr", (*u, U), (*w, V)))


@C.kind("multi-step", 3, [((1, 2), (3, -1), (3, 1), 30, 20), ((2, 1), (3, -1), (5, 3), 20, 10), ((1, 1), (4, -1), (2, 3), 20, 30)])
def _(a, b, c, x, y):
    va, vb, vc = (t[0] * x + t[1] * y for t in (a, b, c))
    if va != vb or vb + vc != 180:
        raise AssertionError((va, vb, vc))

    def py(t):
        return f"({t[0]}*{x} + ({t[1]})*{y})"
    return P("Зурагт $k \\parallel m$. $x$, $y$-ийг олж, $(x,\\ y)$ хэлбэрээр бичээрэй.", "In the figure, $k \\parallel m$. Find $x$ and $y$ and write them as $(x,\\ y)$.",
             f"$({x},\\ {y})$", [(f"$({y},\\ {x})$", "swapped", SWAP), (f"$({va},\\ {vc})$", "x-not-angle", ("Энэ нь өнцгүүдийн хэмжээ.", "Those are the sizes of the angles.")), (f"$({x + 5},\\ {y - 5})$", "arith", ("Олсон тоогоо хоёр тэгшитгэлд хоёуланд нь орлуулж шалгаарай.", "Put your numbers into both equations to check."))],
             (f"Харгалзах өнцгүүд тэнцүү: ${two(*a)} = {two(*b)}$. Хамар өнцгүүд нийлээд $180^\\circ$: $({two(*b)}) + ({two(*c)}) = 180$. Системийг бодвол $x = {x}$, $y = {y}$.",
              f"Corresponding angles are equal: ${two(*a)} = {two(*b)}$. A linear pair adds up to $180^\\circ$: $({two(*b)}) + ({two(*c)}) = 180$. Solving the system gives $x = {x}$ and $y = {y}$."),
             ("Гурван өнцгөөс хоёр тэгшитгэл гарна: нэг нь тэнцүү хосоос, нөгөө нь хамар өнцгөөс.", "The three angles give two equations: one from an equal pair and one from a linear pair."),
             [f"Eq({py(a)}, {py(b)})", f"Eq({py(b)} + {py(c)}, 180)", f"Ne({a[0]-b[0]}*({b[1]+c[1]}) - ({a[1]-b[1]})*({b[0]+c[0]}), 0)"],
             fig=trans([0, 0], va, marks=[(0, "ur", lb2(a), va), (1, "ur", lb2(b), vb), (1, "lr", lb2(c), vc)], par=1, side=4.4, gap=4.2, height=215))


@C.kind("reverse", 3, [("corr", (10, -16), (2, 8)), ("ai", (5, 24), (-3, 8)), ("si", (8, 0), (-18, 10))])
def _(r, w, xs):
    e, (a, b) = ex(*w), xs
    fac = f"(x {'+' if a < 0 else '-'} {abs(a)})(x - {b}) = 0"
    if r == "si":
        ans = f"${b}$"
        wr = [(f"${a}$", "impossible-root", (f"$x = {a}$ үед ${e}$ сөрөг болж, өнцөг болохгүй.", f"At $x = {a}$ the angle ${e}$ would be negative.")), (pair(a, b), "impossible-root", (f"$x = {a}$ үед ${e}$ сөрөг тоо гарна.", f"At $x = {a}$ the value of ${e}$ is negative.")), ("$8$", "equal-or-supplement", ("Нэг талын дотоод өнцгүүдийг тэнцүүлсэн байна.", "The same-side interior angles were set equal."))]
        why = (f"Нэг талын дотоод өнцгүүд нийлээд $180^\\circ$: $x^2 + {e} = 180$, өөрөөр хэлбэл ${fac}$. $x = {a}$ үед ${e} < 0$ тул болохгүй. $x = {b}$ үед өнцгүүд ${b*b}^\\circ$ ба ${w[0]*b}^\\circ$.",
               f"Same-side interior angles add up to $180^\\circ$: $x^2 + {e} = 180$, that is ${fac}$. At $x = {a}$ we get ${e} < 0$, which is impossible. At $x = {b}$ the angles are ${b*b}^\\circ$ and ${w[0]*b}^\\circ$.")
        chk = [f"Eq({b}**2 + {w[0]}*{b}, 180)", f"Eq(({a})**2 + {w[0]}*({a}), 180)", f"Lt({w[0]}*({a}), 0)"]
    else:
        ans = pair(a, b)
        wr = [(f"${b}$", "one-of-two", (f"$x = {a}$ үед өнцөг ${a*a}^\\circ$. Энэ бас болно.", f"At $x = {a}$ the angle is ${a*a}^\\circ$. That is possible too.")), (f"${a}$", "one-of-two", (f"$x = {b}$ үед өнцөг ${b*b}^\\circ$. Энэ бас болно.", f"At $x = {b}$ the angle is ${b*b}^\\circ$. That is possible too.")), (pair(-b, -a), "sign", ("Үржигдэхүүн бүрийг тэгтэй тэнцүүлэхдээ тэмдгийг алджээ.", "The signs were lost when setting each factor equal to zero."))]
        why = (f"{REL[r][0].capitalize()} өнцгүүд тэнцүү: $x^2 = {e}$, өөрөөр хэлбэл ${fac}$. $x = {a}$ үед өнцөг бүр ${a*a}^\\circ$, $x = {b}$ үед ${b*b}^\\circ$. Хоёулаа $0^\\circ$ ба $180^\\circ$-ын хооронд тул болно.",
               f"{REL[r][1].capitalize()} angles are equal: $x^2 = {e}$, that is ${fac}$. Each angle is ${a*a}^\\circ$ at $x = {a}$ and ${b*b}^\\circ$ at $x = {b}$. Both are between $0^\\circ$ and $180^\\circ$, so both are possible.")
        chk = [f"Eq(({t})**2, {w[0]}*({t}) + ({w[1]}))" for t in xs]
    return P(f"Параллель хоёр шулууныг нэг шулуунаар огтлоход үүссэн {REL[r][0]} хоёр өнцөг $(x^2)^\\circ$ ба $({e})^\\circ$. $x$-ийн боломжит бүх утгыг олоорой.",
             f"A line crosses two parallel lines. Two {REL[r][1]} angles are $(x^2)^\\circ$ and $({e})^\\circ$. Find all possible values of $x$.",
             ans, wr, why, ("Квадрат тэгшитгэлийн шийд бүрийг өнцгийн илэрхийлэлд орлуулж шалгаарай.", "Put each root of the quadratic equation back into the angles."), chk)


@C.kind("reverse", 2, [("corr", 12, (3, 25), 13), ("si", 15, (3, 15), 15), ("ae", -8, (3, 20), 14)])
def _(r, p, w, x):
    V = w[0] * x + w[1]
    T = 180 - V if r == "si" else V
    a = Q(T - p, x)
    assert a.q == 1
    pm = f"{'+' if p > 0 else '-'} {abs(p)}"
    w3 = (n(Q(V - p, x)), "equal-or-supplement", ("Нэг талын дотоод өнцгүүдийг тэнцүүлсэн байна.", "The same-side interior angles were set equal.")) if r == "si" else (n(Q(180 - V - p, x)), "equal-or-supplement", ("Энэ хос өнцгийн нийлбэрийг $180^\\circ$ гэж авчээ. Тэд тэнцүү.", "This pair was taken to add up to $180^\\circ$. The angles are equal."))
    rl = (f"Нэг талын дотоод өнцөг тул эхнийх нь $180 - {V} = {T}$ градус.", f"The angles are same-side interior, so the first one is $180 - {V} = {T}$ degrees.") if r == "si" else ("Энэ хос өнцөг тэнцүү.", "The two angles of this pair are equal.")
    return P(f"$m \\parallel n$ шулуунуудыг нэг шулуунаар огтолжээ. {REL[r][0].capitalize()} хоёр өнцөг $(ax {pm})^\\circ$ ба $({ex(*w)})^\\circ$, $x = {x}$ бол $a$ тоог олоорой.",
             f"A line crosses $m \\parallel n$. Two {REL[r][1]} angles are $(ax {pm})^\\circ$ and $({ex(*w)})^\\circ$, and $x = {x}$. Find the number $a$.",
             n(a), [w3, (n(T), "x-not-angle", ("Энэ нь эхний өнцгийн хэмжээ. $a$-г олох үлдлээ.", "That is the size of the first angle. The number $a$ still has to be found.")), (n(a * x), "stopped-early", ("Энэ нь $ax$-ийн утга. $x$-д хуваах үлдлээ.", "That is the value of $ax$. It still has to be divided by $x$."))],
             (f"Хоёр дахь өнцөг ${w[0]} \\cdot {x} + {w[1]} = {V}$ градус. {rl[0]} ${x}a {pm} = {T}$, эндээс $a = {rat(a)}$.",
              f"The second angle is ${w[0]} \\cdot {x} + {w[1]} = {V}$ degrees. {rl[1]} ${x}a {pm} = {T}$ gives $a = {rat(a)}$."),
             ("$x$-ийн утгыг эхлээд хоёр дахь өнцөгт орлуулаарай.", "Put the value of $x$ into the second angle first."), [f"Eq({a}*{x} + ({p}), {T})", f"Eq({T} + {V}, 180)" if r == "si" else f"Eq({w[0]}*{x} + {w[1]}, {T})"])


@C.kind("open", 3, [((3, 10), (2, 40)), ((4, -20), (2, 50)), ((5, -15), (3, 19))])
def _(u, w):
    e, s = Q(w[1] - u[1], u[0] - w[0]), Q(180 - u[1] - w[1], u[0] + w[0])

    def vv(t, x):
        return rat(t[0] * x + t[1])
    eq, sm = f"{ex(*u)} = {ex(*w)}", f"({ex(*u)}) + ({ex(*w)}) = 180"
    return P(f"Параллель хоёр шулууныг нэг шулуунаар огтлоход үүссэн найман өнцгийн хоёр нь $({ex(*u)})^\\circ$ ба $({ex(*w)})^\\circ$. Чухам аль хоёр нь болох нь мэдэгдэхгүй. $x$-ийн боломжит бүх утгыг бичээрэй.",
             f"Two of the eight angles that a line makes with two parallel lines are $({ex(*u)})^\\circ$ and $({ex(*w)})^\\circ$. It is not known which two. Write all possible values of $x$.",
             pair(*map(rat, sorted((e, s)))), [(n(e), "one-of-two", ("Хоёр өнцөг тэнцүү биш байж ч болно. Тэгвэл нийлбэр нь $180^\\circ$.", "The two angles may also be different. Then they add up to $180^\\circ$.")), (n(s), "one-of-two", ("Хоёр өнцөг тэнцүү байж ч болно.", "The two angles may also be equal.")), (n(e + s), "added", ("Хоёр тохиолдлын хариуг нэмэхгүй, тус тусад нь бичнэ.", "Do not add the two cases. Give both values."))],
             (f"Тэнцүү бол ${eq}$, $x = {rat(e)}$, хоёулаа ${vv(u, e)}^\\circ$. Тэнцүү биш бол ${sm}$, $x = {rat(s)}$, өнцгүүд нь ${vv(u, s)}^\\circ$ ба ${vv(w, s)}^\\circ$.",
              f"If they are equal, ${eq}$ and $x = {rat(e)}$, both ${vv(u, e)}^\\circ$. If not, ${sm}$ and $x = {rat(s)}$, with angles ${vv(u, s)}^\\circ$ and ${vv(w, s)}^\\circ$."),
             ("Найман өнцөг хэдэн өөр хэмжээтэй байдаг вэ?", "How many different sizes do the eight angles have?"), [f"Eq({u[0]}*{S(e)} + ({u[1]}), {w[0]}*{S(e)} + ({w[1]}))", f"Eq({u[0]+w[0]}*{S(s)} + ({u[1]+w[1]}), 180)"])


# ================================================================= D
D = Part("D", 2, ("Шулуунууд параллель эсэх", "Are the lines parallel?"),
         ("Өнцгүүдээс шулуунууд параллель эсэхийг тогтоогоорой.", "Decide from the angles whether lines are parallel."),
         ("Урвуу теоремоор шулуунууд параллель эсэхийг тогтоох.", "Use the converse theorems to decide whether lines are parallel."),
         ("Харгалзах эсвэл солбисон хоёр өнцөг тэнцүү, эсвэл нэг талын дотоод хоёр өнцгийн нийлбэр $180^\\circ$ бол шулуунууд параллель. Нэг оройтой хоёр өнцөг юу ч батлахгүй.",
          "Lines are parallel if a corresponding or alternate pair is equal, or a same-side interior pair adds up to $180^\\circ$. Two angles at one vertex prove nothing."))


@D.kind("recall", 1, [(3, 6, 1, 4), (4, 5, 0, 3), (2, 6, 1, 2)])
def _(a, b, conv, ans):
    RS = [("Харгалзах өнцгийн постулат", "Corresponding Angles Postulate"), ("Харгалзах өнцгийн постулатын урвуу", "Converse of the Corresponding Angles Postulate"),
          ("Дотоод солбисон өнцгийн теорем", "Alternate Interior Angles Theorem"), ("Дотоод солбисон өнцгийн теоремын урвуу", "Converse of the Alternate Interior Angles Theorem")]

    def tb(k):
        return table(("№" if k == 0 else "No.", ("Үндэслэл", "Reason")[k]), [(str(i + 1), t[k]) for i, t in enumerate(RS)])
    eq, pr = f"$\\angle {a} = \\angle {b}$", "$k \\parallel m$"
    g, c = (eq, pr) if conv else (pr, eq)
    twin = ans - 1 if conv else ans + 1
    r = REL[rel(a, b)]
    return P(f"Зурагт {g} гэдэг нь мэдэгдэж байна. Эндээс {c} гэж дүгнэхэд ашиглах үндэслэлийн дугаарыг бичээрэй.{tb(0)}", f"For the figure it is known that {g}. We conclude that {c}. Write the number of the reason that allows this step.{tb(1)}",
             n(ans), [(n(twin), "converse-swapped", ("Теорем ба түүний урвууг сольжээ. Юу мэдэгдэж, юуг дүгнэж байгааг хараарай.", "A statement and its converse are swapped. Look at what is known and what is concluded.")), *[(n(i), "wrong-pair", (f"{an(a)} ба {an(b)} нь {r[0]} өнцөг.", f"{an(a)} and {an(b)} are {r[1]} angles.")) for i in (1, 2, 3, 4) if i not in (ans, twin)]],
             (f"{an(a)} ба {an(b)} нь {r[0]} өнцөг. " + ("Өнцөг тэнцүү гэдгээс параллель гэж дүгнэж байгаа тул урвуу нь хэрэгтэй." if conv else "Параллель гэдгээс өнцөг тэнцүү гэж дүгнэж байгаа тул теорем өөрөө хэрэгтэй."),
              f"{an(a)} and {an(b)} are {r[1]} angles. " + ("We go from equal angles to parallel lines, so the converse is needed." if conv else "We go from parallel lines to equal angles, so the theorem itself is needed.")),
             ("Параллель гэдэг нь мэдэгдэж байгаа зүйл үү, дүгнэлт үү?", "Is “parallel” what is known, or what is concluded?"), [f"Eq({2 if rel(a, b) == 'ai' else 0} + {conv} + 1, {ans})"], fig=trans([0, 0], 62, STD))


@D.kind("figure", 1, [((68, "ur"), (71, "ll"), (112, "lr"), (110, "ul"), "ac"), ((107, "ul"), (75, "ur"), (102, "lr"), (75, "ll"), "bd"), ((61, "ll"), (118, "ul"), (59, "ur"), (121, "lr"), "cd")])
def _(a, b, c, d, ans):
    rows = dict(zip("abcd", (a, b, c, d)))
    ur = {k: (v if q in ("ur", "ll") else 180 - v) for k, (v, q) in rows.items()}
    assert [x + y for i, x in enumerate("abcd") for y in "abcd"[i + 1:] if ur[x] == ur[y]] == [ans]
    td, (x, y) = 66, ans
    lst = ", ".join(f"${k}$: ${ur[k]}^\\circ$" for k in "abcd")
    return P("Зурагт $t$ шулуун $a$, $b$, $c$, $d$ шулууныг огтолжээ. Энэ дөрвөөс хоёр нь параллель. Тэр хоёрын үсгийг бичээрэй.", "In the figure, line $t$ cuts lines $a$, $b$, $c$ and $d$. Two of these four lines are parallel. Write the letters of those two.",
             pair(x, y), [(pair(*p), "not-parallel", (f"Баруун дээд буланд эдгээр шулуун ${ur[p[0]]}^\\circ$ ба ${ur[p[1]]}^\\circ$ өнцөг үүсгэнэ. Харгалзах өнцгүүд тэнцүү биш.", f"In the upper right corner these lines make ${ur[p[0]]}^\\circ$ and ${ur[p[1]]}^\\circ$. The corresponding angles are not equal.")) for p in ("bd", "ad", "ab", "cd", "ac") if p != ans],
             (f"Өнцгүүдийг баруун дээд булан руу шилжүүлье. {lst}. ${x}$, ${y}$ шулууны харгалзах өнцгүүд тэнцүү тул ${x} \\parallel {y}$.", f"Move every angle to the upper right corner. {lst}. Lines ${x}$ and ${y}$ have equal corresponding angles, so ${x} \\parallel {y}$."),
             ("Дөрвөн шулуун дээр ижил буланд байх өнцгийг олоод жишээрэй.", "Find the angle in the same corner at all four lines and compare."), [f"Eq({ur[x]}, {ur[y]})", f"Eq(Union(FiniteSet({', '.join(str(v) for v in ur.values())})), FiniteSet({', '.join(str(v) for v in sorted(set(ur.values())))}))"],
             fig=trans([td - ur[k] for k in "abcd"], td, marks=[(i, rows[k][1], f"{rows[k][0]}°", rows[k][0]) for i, k in enumerate("abcd")], names="abcd", gap=2.7, height=290))


@D.kind("figure", 2, [("ABCD", 0), ("ABCD", 1), ("PQRS", 2)])
def _(L, mode):
    a, b, c, d = L
    if mode == 0:    # AB || CD, diagonal AC
        pts = {a: (0, 0), b: (6.6, 0), c: (4.8, 3.6), d: (1.2, 3.6)}
        diag, e1, e2, ans, no = a + c, b + a + c, a + c + d, (a + b, c + d), (a + d, b + c)
    elif mode == 1:  # AD || BC, diagonal AC
        pts = {a: (0, 0), d: (6.8, 0), b: (1.9, 3.6), c: (5.0, 3.6)}
        diag, e1, e2, ans, no = a + c, c + a + d, a + c + b, (a + d, b + c), (a + b, c + d)
    else:            # PS || QR, diagonal QS
        pts = {b: (0, 0), c: (6.0, 0), a: (1.6, 3.7), d: (4.4, 3.7)}
        diag, e1, e2, ans, no = b + d, a + d + b, d + b + c, (a + d, b + c), (a + b, c + d)
    f = Fg(185)
    for k, v in pts.items():
        f.pt(v, k)
    for u, v in (a + b, b + c, c + d, d + a, diag):
        f.seg(u, v)
    v0 = size(pts[e1[1]], pts[e1[0]], pts[e1[2]])
    for e in (e1, e2):
        f.ang(e[1], e[0], e[2], None, v0, arcs=2)
    corner = ("Энэ хоёр тал нэг орой дээр огтлолцоно.", "These two sides meet at a corner.")
    return P(f"Зурагт $\\angle {e1} = \\angle {e2}$. Эндээс ${L}$ дөрвөн өнцөгтийн аль хоёр тал параллель болох нь гарах вэ? Хоёр талыг нэрлээрэй.", f"In the figure, $\\angle {e1} = \\angle {e2}$. It follows that two sides of quadrilateral ${L}$ are parallel. Name them.",
             pair(*ans), [(pair(*no), "wrong-transversal", (f"Тэмдэглэсэн өнцгүүдийн тал нь ${no[0]}$, ${no[1]}$ биш.", f"The sides of the marked angles are not ${no[0]}$ and ${no[1]}$.")), (pair(ans[0], no[1]), "sides-that-meet", corner), (pair(ans[1], no[0]), "sides-that-meet", corner)],
             (f"${diag}$-г огтлогч гэж үзвэл тэмдэглэсэн өнцгүүдийн нөгөө тал нь ${ans[0]}$ ба ${ans[1]}$. Дотоод солбисон өнцгүүд тэнцүү тул ${ans[0]} \\parallel {ans[1]}$. Нөгөө хоёр талын тухай юу ч гарахгүй.",
              f"Take ${diag}$ as the transversal. The other sides of the marked angles are ${ans[0]}$ and ${ans[1]}$. Alternate interior angles are equal, so ${ans[0]} \\parallel {ans[1]}$. Nothing follows about the other two sides."),
             (f"Хоёр өнцгийн нийтлэг тал ${diag}$. Өнцөг бүрийн нөгөө тал аль нь вэ?", f"Both angles have a side on ${diag}$. What is the other side of each?"),
             [f"Eq(Intersection({fs(e1)}, {fs(e2)}), {fs(diag)})", f"Eq(Union({fs(ans[0])}, {fs(diag)}), {fs(e1)})" if set(ans[0]) <= set(e1) else f"Eq(Union({fs(ans[1])}, {fs(diag)}), {fs(e1)})"], fig=f.out())


@D.kind("compare", 2, [((("e", 3, 6), ("e", 1, 4), ("s", 4, 6), ("e", 3, 5), ("e", 2, 7)), 3), ((("s", 1, 2), ("e", 4, 5), ("e", 5, 8), ("e", 4, 6), ("e", 2, 8)), 1), ((("e", 1, 5), ("s", 3, 5), ("e", 1, 8), ("e", 6, 7), ("s", 1, 6)), 4)])
def _(cs, cnt):
    split = [(a > 4) != (b > 4) for _, a, b in cs]
    ok = [d and ((cls(a) == cls(b)) == (t == "e")) for d, (t, a, b) in zip(split, cs)]
    assert sum(ok) == cnt

    def tb(k):
        return table(("№" if k == 0 else "No.", ("Нөхцөл", "Condition")[k]), [(str(i + 1), f"$\\angle {a} = \\angle {b}$" if t == "e" else f"$\\angle {a} + \\angle {b} = 180^\\circ$") for i, (t, a, b) in enumerate(cs)])

    def ls(xs):
        return ", ".join(f"${i + 1}$" for i, x in enumerate(xs) if x)
    vert = [not d for d in split]
    eqn = [d and not o for d, o in zip(split, ok)]
    m2 = (f" Дугаар {ls(eqn)}: ийм байрлалтай хосын нийлбэр $180^\\circ$ байх ёстой, тэнцүү байх нь хангалтгүй.", f" Number {ls(eqn)}: a pair in this position has to add up to $180^\\circ$; being equal is not enough.") if any(eqn) else ("", "")
    return P(f"Зурагт $t$ шулуун $k$, $m$ шулууныг огтолжээ. Хүснэгтийн нөхцөлүүдийн хэд нь дангаараа $k \\parallel m$ гэдгийг батлах вэ?{tb(0)}", f"In the figure, line $t$ cuts lines $k$ and $m$. How many of the conditions in the table prove on their own that $k \\parallel m$?{tb(1)}",
             n(cnt), [(n(cnt + sum(vert)), "same-vertex", ("Нэг оройтой хоёр өнцгийн хамаарал параллель биш шулуунуудад ч үнэн.", "A relation between two angles at one vertex holds for lines that are not parallel, too.")), *([(n(5), "all-prove", ("Нөхцөл бүрийг параллель биш хоёр шулуун дээр шалгаарай.", "Test every condition on two lines that are not parallel."))] if cnt + sum(vert) != 5 else []), (n(cnt - 1), "one-missed", ("Батлах нөхцөлийн нэгийг орхижээ.", "One condition that does prove it was missed.")), (n(0), "all-prove", ("Урвуу теоремуудыг санаарай.", "Remember the converse theorems."))],
             (f"Батлах нь: дугаар {ls(ok)}. Дугаар {ls(vert)}: нэг оройтой өнцгүүд тул үргэлж үнэн, юу ч батлахгүй.{m2[0]} Нийт ${cnt}$.", f"These prove it: number {ls(ok)}. Number {ls(vert)}: the angles share a vertex, so the condition is always true and proves nothing.{m2[1]} Altogether ${cnt}$."),
             ("Хоёр өнцөг хоёр өөр огтлолцол дээр байна уу? $k \\parallel m$ үед тэд тэнцүү байх уу, нийлээд $180^\\circ$ болох уу?", "Are the two angles at two different crossings? If $k \\parallel m$, would they be equal or add up to $180^\\circ$?"),
             [f"Eq({' + '.join(str(int(o)) for o in ok)}, {cnt})"], fig=NOTPAR)


@D.kind("multi-step", 2, [((3, 10), (5, -26), 18, 59), ((4, -8), (2, 30), 19, 61), ((2, 35), (6, -17), 13, 69)])
def _(u, w, x, nn):
    v = u[0] * x + u[1]
    assert v == w[0] * x + w[1]
    d = abs(v - nn)
    return P("Зурагт $k \\parallel m$, $t$ нь огтлогч шулуун. $n$ шулууныг $t$-тэй огтлолцсон цэгийг нь тойруулан хамгийн багадаа хэдэн градус эргүүлбэл $k$-тай параллель болох вэ?",
             "In the figure, $k \\parallel m$ and $t$ is a transversal. By at least how many degrees must line $n$ be turned about the point where it meets $t$ to become parallel to $k$?",
             dg(d), [(dg(v), "stopped-early", ("Энэ нь $k$ ба $t$ шулууны хоорондох өнцөг.", "That is the angle between $k$ and $t$.")), (dg(x), "x-not-angle", ("Энэ нь $x$-ийн утга.", "That is the value of $x$.")), (dg(180 - v - nn), "equal-or-supplement", ("$n$ дээрх өнцөг $k$ дээрхтэй харгалзаж байна. Тэднийг хооронд нь жишнэ.", "The angle at $n$ corresponds to the one at $k$. Compare the two."))],
             (f"$k \\parallel m$ тул харгалзах өнцгүүд тэнцүү: ${ex(*u)} = {ex(*w)}$, $x = {x}$, өнцөг нь ${v}^\\circ$. $n$ шулуун $t$-тэй ${nn}^\\circ$ үүсгэж байгаа тул ${max(v, nn)} - {min(v, nn)} = {d}$ градус эргүүлнэ.",
              f"$k \\parallel m$ makes the corresponding angles equal: ${ex(*u)} = {ex(*w)}$, so $x = {x}$ and the angle is ${v}^\\circ$. Line $n$ makes ${nn}^\\circ$ with $t$, so it is turned by ${max(v, nn)} - {min(v, nn)} = {d}$ degrees."),
             ("$k \\parallel m$ нөхцөлөөс эхлээд $x$-ийг олоорой.", "First find $x$ from the condition $k \\parallel m$."), [f"Eq(solve({u[0]}*x + ({u[1]}) - ({w[0]}*x + ({w[1]})), x)[0], {x})", f"Eq(Abs({v} - {nn}), {d})"],
             fig=trans([0, 0, v - nn], v, marks=[(0, "ur", lb(*u), v), (1, "ur", lb(*w), v), (2, "ur", f"{nn}°", nn)], names="kmn", gap=3.4, side=4.2, height=270))


@D.kind("multi-step", 2, [(62, 105, "lr", 75), (70, 118, "ul", 118), (57, 64, "ll", 64)])
def _(p, g, q1, x):
    """a, b cut by p; b, c cut by q. At a: p° (upper right); at b: 180 - p (upper left) and, with q, g° at q1; at c: x° (upper right or left)."""
    q2 = "ul" if q1 == "ul" else "ur"
    td = g if q1 == "ll" else 180 - g
    f = Fg(235)
    h = 3.2
    P1, P2 = (0, 0), (-h * cot(p), -h)
    Q1 = (max(0, P2[0]) + 4.8, -h)
    Q2 = (Q1[0] - h * cot(td), -2 * h)
    lo, hi = min(P2[0], 0) - 2.6, max(Q1[0], Q2[0]) + 3.2
    ln = [f.line((lo, y), (hi, y), s) for y, s in zip((0, -h, -2 * h), "abc")]
    t0, t1 = f.line(pol(P2, -1.3, p), pol(P1, 1.5, p), "p")
    s0, s1 = f.line(pol(Q2, -1.5, td), pol(Q1, 1.4, td), "q")
    v = [f.pt(z) for z in (P1, P2, Q1, Q2)]
    f.ang(v[0], ln[0][1], t1, f"{p}°", p)
    f.ang(v[1], ln[1][0], t1, f"{180-p}°", 180 - p)
    f.ang(v[2], ln[1][q1[1] == "r"], s1 if q1[0] == "u" else s0, f"{g}°", g)
    f.ang(v[3], ln[2][q2[1] == "r"], s1, "x°", x)
    kind = {"lr": ("нэг талын дотоод өнцгүүд нийлээд $180^\\circ$", "same-side interior angles to add up to $180^\\circ$"), "ul": ("харгалзах өнцгүүд тэнцүү", "corresponding angles to be equal"), "ll": ("дотоод солбисон өнцгүүд тэнцүү", "alternate interior angles to be equal")}[q1]
    return P("Зурагт $p$ шулуун $a$, $b$ шулууныг, $q$ шулуун $b$, $c$ шулууныг огтолжээ. $x$ ямар утгатай байхад $a \\parallel c$ болох вэ?", "In the figure, line $p$ cuts $a$ and $b$, and line $q$ cuts $b$ and $c$. For what value of $x$ is $a \\parallel c$?",
             n(x), [(n(180 - x), "equal-or-supplement", ("$b$, $c$ шулуун дээрх тэмдэглэсэн хосыг дахин нэрлээрэй.", "Name the marked pair at lines $b$ and $c$ once more.")), (n(p), "wrong-transversal", ("Энэ өнцөг $p$ огтлогчийнх. $x$ нь $q$ огтлогч дээр байна.", "That angle belongs to the transversal $p$. The angle $x$ is at $q$.")), (n(180 - p), "wrong-transversal", ("Энэ өнцөг $p$ огтлогчийнх.", "That angle belongs to the transversal $p$."))],
             (f"$b$ шулуун дээр ${180-p}^\\circ$ өнцгийн хамар өнцөг $180^\\circ - {180-p}^\\circ = {p}^\\circ$ бөгөөд $a$ дээрх ${p}^\\circ$ өнцөгтэй харгалзана. Иймд $a \\parallel b$. $b \\parallel c$ байхад л $a \\parallel c$ болно. Үүнд {kind[0]} байх ёстой: $x = {x}$.",
              f"On $b$, the angle next to ${180-p}^\\circ$ is $180^\\circ - {180-p}^\\circ = {p}^\\circ$, and it corresponds to the ${p}^\\circ$ angle on $a$. So $a \\parallel b$. Then $a \\parallel c$ exactly when $b \\parallel c$. This needs {kind[1]}: $x = {x}$."),
             ("Эхлээд $a \\parallel b$ эсэхийг шалгаарай. Дараа нь $b \\parallel c$ байх нөхцөлийг бичээрэй.", "First check whether $a \\parallel b$. Then write the condition for $b \\parallel c$."), [f"Eq({p} + {180-p}, 180)", f"Eq({x} + {g}, 180)" if q1 == "lr" else f"Eq({x}, {g})"], fig=f.out())


@D.kind("figure", 3, [(94, 91), (88, 85), (96, 88)])
def _(a, b):
    """Interior angles on the right of t: a° at k, b° at m."""
    s = a + b
    v, right = min(s, 360 - s), s < 180
    side = ("баруун", "right") if right else ("зүүн", "left")
    more = ("", "") if right else (f" Зүүн талд $(180 - {a}) + (180 - {b}) = {v}$ градус.", f" On the left it is $(180 - {a}) + (180 - {b}) = {v}$ degrees.")
    return P("Зурагт $t$ шулуун $k$, $m$ шулууныг огтолжээ. Эдгээр шулуун параллель биш тул үргэлжлүүлбэл $t$-ийн нэг талд огтлолцоно. Яг тэр талд байгаа дотоод хоёр өнцгийн нийлбэр хэдэн градус вэ?",
             "In the figure, line $t$ cuts lines $k$ and $m$. These lines are not parallel, so they meet on one side of $t$ when extended. How many degrees is the sum of the two interior angles on that side?",
             dg(v), [(dg(360 - v), "wrong-side", ("Нийлбэр нь $180^\\circ$-аас их талд шулуунууд бие биеэсээ холдоно.", "On the side where the sum is more than $180^\\circ$ the lines move apart.")), (dg(180), "assumed-parallel", ("Нийлбэр яг $180^\\circ$ бол шулуунууд параллель болно.", "If the sum were exactly $180^\\circ$, the lines would be parallel.")), (dg(180 - v), "difference", ("Энэ нь $180^\\circ$-аас зөрсөн хэмжээ.", "That is only the difference from $180^\\circ$."))],
             (f"Баруун талд ${a} + {b} = {s}$ градус.{more[0]} Шулуунууд нийлбэр нь $180^\\circ$-аас бага талдаа ойртож, огтлолцоно. Энэ нь {side[0]} тал: ${v}^\\circ$.", f"On the right the sum is ${a} + {b} = {s}$ degrees.{more[1]} The lines come together on the side where the sum is less than $180^\\circ$. That is the {side[1]} side: ${v}^\\circ$."),
             ("Нийлбэр яг $180^\\circ$ бол параллель. Нийлбэр үүнээс бага бол шулуунууд бие биедээ ойртох уу, холдох уу?", "At exactly $180^\\circ$ the lines are parallel. If the sum is smaller, do they come closer together or move apart?"), [f"Eq(Min({a} + {b}, 360 - {a} - {b}), {v})"],
             fig=trans([a - 90, 90 - b], 90, marks=[(0, "lr", f"{a}°", a), (1, "ur", f"{b}°", b)], side=4.4, gap=3.4))


# ================================================================= E
E = Part("E", 2, ("Хугарсан шугам ба туслах параллель", "Broken lines and a helping parallel"),
         ("Хугарлын цэгээр параллель шулуун татаж бодоорой.", "Draw a parallel line through the bend."),
         ("Параллель шулууны хоорондох хугарсан шугамын өнцгийг олох.", "Find the angles of a broken line between parallel lines."),
         ("Хугарлын цэг бүрээр өгсөн шулуунуудтай параллель туслах шулуун татна. Хугарлын өнцөг хоёр хэсэгт хуваагдаж, хэсэг бүр нь солбисон эсвэл нэг талын дотоод өнцгөөр олдоно.",
          "Through each bend draw a helping line parallel to the given ones. It splits the angle at the bend into two parts, and each part comes from an alternate or a same-side interior pair."))


@E.kind("stripped-drill", 1, [(130, 35), (142, 48), (125, 40)])
def _(o, b):
    a = 180 - o
    f, e = bend(-a, b, h1=2.8, h2=2.8, height=210)
    V = f.p["V"]
    i, j = f.line((f.p[e["kl"]][0], V[1]), (V[0] + 1.6, V[1]), "n", dashed=True)
    f.ang("A", e["kl"], "V", f"{o}°", o), f.ang("B", e["mr"], "V", f"{b}°", b)
    f.ang("V", i, "A", "x°", a), f.ang("V", i, "B", "y°", b)
    return P("Зурагт $k \\parallel m$, хугарлын $V$ цэгээр тэдгээртэй параллель $n$ шулуун татжээ. $x$, $y$-ийг олж, $(x,\\ y)$ хэлбэрээр бичээрэй.", "In the figure, $k \\parallel m$, and line $n$ through the bend $V$ is parallel to both. Find $x$ and $y$ and write them as $(x,\\ y)$.",
             f"$({a},\\ {b})$", [(f"$({o},\\ {b})$", "same-side-equal", (f"${o}^\\circ$ ба $x^\\circ$ нэг талын дотоод өнцөг тул тэнцүү биш.", f"The angles ${o}^\\circ$ and $x^\\circ$ are same-side interior angles, so they are not equal.")), (f"$({b},\\ {a})$", "swapped", SWAP), (f"$({a},\\ {180-b})$", "equal-or-supplement", (f"${b}^\\circ$ ба $y^\\circ$ дотоод солбисон өнцөг тул тэнцүү.", f"The angles ${b}^\\circ$ and $y^\\circ$ are alternate interior angles, so they are equal."))],
             (f"$k \\parallel n$ үед нэг талын дотоод өнцгөөр $x = 180 - {o} = {a}$. $n \\parallel m$ үед дотоод солбисон өнцгөөр $y = {b}$.", f"For $k \\parallel n$, same-side interior angles give $x = 180 - {o} = {a}$. For $n \\parallel m$, alternate interior angles give $y = {b}$."),
             ("$AV$ нь $k$, $n$ шулууны, $BV$ нь $n$, $m$ шулууны огтлогч.", "$AV$ is a transversal of $k$ and $n$, and $BV$ is a transversal of $n$ and $m$."), [f"Eq({o} + {a}, 180)"], fig=f.out())


@E.kind("reverse", 2, [((2, 0), (3, 5), 100, 19), ((3, -10), (2, 25), 105, 18), ((4, 2), (1, 13), 95, 16)])
def _(u, w, t, x):
    U, V_ = u[0] * x + u[1], w[0] * x + w[1]
    assert U + V_ == t
    f, e = bend(-U, V_, h1=3, h2=3, reach=2.4, height=215)
    f.ang("A", e["kr"], "V", lb(*u), U), f.ang("B", e["mr"], "V", lb(*w), V_), f.ang("V", "A", "B", f"{t}°", t)
    return P("Зурагт $k \\parallel m$. $x$-ийг олоорой.", "In the figure, $k \\parallel m$. Find $x$.",
             n(x), [(n(Q(180 - u[1] - w[1] - t, u[0] + w[0])), "sum-is-180", ("Энэ гурван өнцгийн нийлбэр $180^\\circ$ биш. Туслах параллель шулуун татаарай.", "These three angles do not add up to $180^\\circ$. Draw a helping parallel line.")), (n(Q(360 - t - u[1] - w[1], u[0] + w[0])), "wrong-angle", ("$A$, $B$ дээрх өнцгүүдийн нийлбэр нь $V$ дээрх тэмдэглэсэн өнцөг болохоос түүний гадна талын өнцөг биш.", "The angles at $A$ and $B$ add up to the marked angle at $V$, not to the angle on its other side.")), (n(U), "x-not-angle", ("Энэ нь $A$ дээрх өнцгийн хэмжээ.", "That is the size of the angle at $A$.")), (n(V_), "x-not-angle", ("Энэ нь $B$ дээрх өнцгийн хэмжээ.", "That is the size of the angle at $B$."))],
             (f"$V$ цэгээр $k$-тай параллель шулуун татвал тэмдэглэсэн өнцөг нь $A$, $B$ дээрх өнцгүүдтэй тэнцүү хоёр хэсэгт хуваагдана: $({ex(*u)}) + ({ex(*w)}) = {t}$. Эндээс $x = {x}$.", f"A line through $V$ parallel to $k$ splits the marked angle into two parts equal to the angles at $A$ and $B$: $({ex(*u)}) + ({ex(*w)}) = {t}$. So $x = {x}$."),
             ("$V$ цэгээр $k$ шулуунтай параллель шулуун татаарай.", "Draw a line through $V$ parallel to $k$."), [f"Eq(solve({u[0]}*x + ({u[1]}) + {w[0]}*x + ({w[1]}) - {t}, x)[0], {x})"], fig=f.out())


@E.kind("figure", 2, [(140, 125), (150, 118), (128, 145)])
def _(a, b):
    v = 360 - a - b
    f, e = bend(-a, b, reach=2.6, h1=2.8, h2=2.8, height=205)
    f.ang("A", e["kr"], "V", f"{a}°", a), f.ang("B", e["mr"], "V", f"{b}°", b), f.ang("V", "A", "B", "x°", v)
    return P("Зурагт $k \\parallel m$. $x$-ийг олоорой.", "In the figure, $k \\parallel m$. Find $x$.",
             n(v), [(n(a + b - 180), "supplement-once", ("Хоёр мохоо өнцгийн нийлбэрээс $180$-ыг хасжээ. Өнцөг тус бүрийн дүүргэгчийг олоод нэмнэ.", "Here $180$ was subtracted from the sum of the two obtuse angles. Find the supplement of each angle and add them.")), (n(abs(a - b)), "subtracted", ("Хоёр хэсгийг хасахгүй, нэмнэ.", "The two parts are added, not subtracted.")), (n(180 - a), "part-missed", ("Энэ нь $x^\\circ$ өнцгийн зөвхөн дээд хэсэг.", "That is only the upper part of the angle $x^\\circ$."))],
             (f"$V$ цэгээр $k$, $m$-тэй параллель шулуун татна. Нэг талын дотоод өнцгөөр хоёр хэсэг нь $180 - {a} = {180-a}$ ба $180 - {b} = {180-b}$. Иймд $x = {180-a} + {180-b} = {v}$.", f"Draw a line through $V$ parallel to $k$ and $m$. By same-side interior angles the two parts are $180 - {a} = {180-a}$ and $180 - {b} = {180-b}$. So $x = {180-a} + {180-b} = {v}$."),
             ("Туслах шулуун $x^\\circ$ өнцгийг хоёр хэсэгт хуваана. Хэсэг бүр мохоо өнцөгтэй ямар хос үүсгэх вэ?", "The helping line splits the angle $x^\\circ$ into two parts. What pair does each part form with an obtuse angle?"), [f"Eq((180 - {a}) + (180 - {b}), {v})"], fig=f.out())


@E.kind("figure", 2, [(40, 75), (28, 63), (35, 110)])
def _(a, b):
    v = b - a
    V, yk = (0, 5.6), 2.9
    A_, B_ = (-(V[1] - yk) * cot(a), yk), (-V[1] * cot(b), 0)
    f = Fg(220)
    lo, hi = min(A_[0], B_[0]) - 1.8, max(V[0], B_[0]) + 2.8
    k0, k1 = f.line((lo, yk), (hi, yk), "k", arrows=1)
    m0, m1 = f.line((lo, 0), (hi, 0), "m", arrows=1)
    f.pt(A_, "A"), f.pt(B_, "B"), f.pt(V, "V")
    f.seg("A", "V"), f.seg("B", "V")
    f.ang("A", k1, "V", f"{a}°", a), f.ang("B", m1, "V", f"{b}°", b), f.ang("V", "A", "B", "x°", v)
    return P("Зурагт $k \\parallel m$, $V$ цэг хоёр шулууны хооронд биш, $k$-ийн дээд талд байна. $x$-ийг олоорой.", "In the figure, $k \\parallel m$. The point $V$ is not between the lines but above $k$. Find $x$.",
             n(v), [(n(a + b), "sum-not-difference", ("$V$ хоёр шулууны хооронд биш тул энд нэмэхгүй.", "$V$ is not between the lines, so the angles are not added here.")), (n(180 - a - b) if a + b < 180 else n(180 - b), "sum-is-180", ("Тэмдэглэсэн гурван өнцгийн нийлбэр $180^\\circ$ биш.", "The three marked angles do not add up to $180^\\circ$.") if a + b < 180 else ("$A$ дээрх өнцгийг ашиглаагүй байна.", "The angle at $A$ was not used.")), (n(180 - v), "supplement", SUPPL), (n(a), "assumed-equal", ("$x$ нь $A$ дээрх өнцөгтэй тэнцүү байх шалтгаан алга.", "There is no reason for $x$ to equal the angle at $A$."))],
             (f"$V$ цэгээр $k$, $m$-тэй параллель шулуун татаж, зүүн талын хэсгийг нь авъя. Дотоод солбисон өнцгөөр энэ хэсэг $VA$-тай ${a}^\\circ$, $VB$-тэй ${b}^\\circ$ өнцөг үүсгэнэ. $x$ нь тэдгээрийн зөрүү: $x = {b} - {a} = {v}$.",
              f"Draw a line through $V$ parallel to $k$ and $m$ and take its left half. By alternate interior angles it makes ${a}^\\circ$ with $VA$ and ${b}^\\circ$ with $VB$. The angle $x$ is their difference: $x = {b} - {a} = {v}$."),
             ("Туслах параллель шулууныг $V$ цэгээр татаад, түүний $VA$, $VB$-тэй үүсгэх өнцгийг тус тусад нь олоорой.", "Draw the helping parallel through $V$ and find the angles it makes with $VA$ and $VB$ separately."), [f"Eq({b} - {a}, {v})"], fig=f.out())


@E.kind("multi-step", 3, [(1, 90, 70), (2, 60, 66), (3, 120, 72)])
def _(mode, v, al):
    part = {1: Q(1, 2), 2: Q(1, 3), 3: Q(2, 3)}[mode]  # the share of the angle next to the parallel line
    hh = 5.6
    A_, B_ = (0, hh), (hh * cot(al), 0)
    a, b = float(part * al), float(part * (180 - al))
    V = meet(A_, -a, B_, b)
    f = Fg(220)
    lo, hi = min(A_[0], B_[0]) - 1.6, max(V[0], B_[0] + 2.8) + 2.2
    f.line((lo, hh), (hi, hh), arrows=1), f.line((lo, 0), (hi, 0), arrows=1)
    f.pt(A_, "A"), f.pt(B_, "B"), f.pt(V, "V"), f.pt((2.8, hh), "C"), f.pt((B_[0] + 2.8, 0), "D")
    f.seg("A", "B"), f.seg("A", "V"), f.seg("B", "V")
    assert abs(size(V, A_, B_) - v) < 1e-6
    if mode == 1:
        for at, x, y, k in (("A", "C", "V", 1), ("A", "V", "B", 1), ("B", "D", "V", 2), ("B", "V", "A", 2)):
            f.ang(at, x, y, None, a if k == 1 else b, arcs=k)
    c = {1: ("\\angle CAV = \\angle VAB", "\\angle DBV = \\angle VBA"), 2: ("\\angle VAB = 2 \\cdot \\angle CAV", "\\angle VBA = 2 \\cdot \\angle DBV"), 3: ("\\angle CAV = 2 \\cdot \\angle VAB", "\\angle DBV = 2 \\cdot \\angle VBA")}[mode]
    fr = {1: "\\frac{1}{2}", 2: "\\frac{1}{3}", 3: "\\frac{2}{3}"}[mode]
    w = (dg(180 - v), "wrong-part", ("$\\angle VAB$ ба $\\angle VBA$ биш, $\\angle CAV$ ба $\\angle DBV$ хоёрын нийлбэр хэрэгтэй.", "What is needed is the sum of $\\angle CAV$ and $\\angle DBV$, not of $\\angle VAB$ and $\\angle VBA$.")) if mode > 1 else (dg(45), "assumed-equal", ("$\\angle AVB$ хоёр хэсгээс бүрдэнэ. Нийлбэрийг нь аваарай.", "$\\angle AVB$ has two parts. Take their sum."))
    return P(f"Зурагт $AC \\parallel BD$, ${c[0]}$, ${c[1]}$. $\\angle AVB$ хэдэн градус вэ?", f"In the figure, $AC \\parallel BD$, ${c[0]}$ and ${c[1]}$. How many degrees is $\\angle AVB$?",
             dg(v), [w, (dg(180), "stopped-early", ("Энэ нь $\\angle CAB$ ба $\\angle DBA$ хоёрын нийлбэр.", "That is the sum of $\\angle CAB$ and $\\angle DBA$.")), (("тодорхойлох боломжгүй", "it cannot be found"), "not-enough", ("Өнцөг тус бүр нь мэдэгдэхгүй ч нийлбэр нь мэдэгдэнэ.", "The separate angles are unknown, but their sum is known."))],
             (f"Нэг талын дотоод өнцөг тул $\\angle CAB + \\angle DBA = 180^\\circ$. $V$ цэгээр параллель шулуун татвал $\\angle AVB = \\angle CAV + \\angle DBV = {fr} \\cdot 180^\\circ = {v}^\\circ$.", f"By same-side interior angles $\\angle CAB + \\angle DBA = 180^\\circ$. With a parallel line through $V$, $\\angle AVB = \\angle CAV + \\angle DBV = {fr} \\cdot 180^\\circ = {v}^\\circ$."),
             ("$\\angle CAB + \\angle DBA$ хэд вэ? $\\angle AVB$-г $\\angle CAV$, $\\angle DBV$-ээр илэрхийлээрэй.", "What is $\\angle CAB + \\angle DBA$? Write $\\angle AVB$ in terms of $\\angle CAV$ and $\\angle DBV$."), [f"Eq({S(part)}*180, {v})"], fig=f.out())


@E.kind("figure", 3, [(40, 75, 65, 30, 3), (35, 80, 73, 28, 2), (48, 90, 72, 30, 0)])
def _(a, u, w, b, miss):
    """k through A, bends C (right) and D (left), m through B. Angles at A, C, D, B; the one at `miss` is x."""
    p = u - a
    assert p > 0 and w - p == b
    A_, h = (0, 7.2), 2.4
    C_ = pol(A_, h / sin(radians(a)), -a)
    D_ = pol(C_, h / sin(radians(p)), 180 + p)
    B_ = pol(D_, h / sin(radians(b)), -b)
    f = Fg(240)
    xs = [q[0] for q in (A_, C_, D_, B_)]
    lo, hi = min(xs) - 1.8, max(xs) + 1.8
    k0, k1 = f.line((lo, A_[1]), (hi, A_[1]), "k", arrows=1)
    m0, m1 = f.line((lo, 0), (hi, 0), "m", arrows=1)
    for s, q in zip("ACDB", (A_, C_, D_, B_)):
        f.pt(q, s)
    assert abs(B_[1]) < 1e-6
    f.seg("A", "C"), f.seg("C", "D"), f.seg("D", "B")
    val = [a, u, w, b]
    for (at, i, j), v, k in zip((("A", k1, "C"), ("C", "A", "D"), ("D", "C", "B"), ("B", m0, "D")), val, range(4)):
        f.ang(at, i, j, "x°" if k == miss else f"{v}°", v)
    x = val[miss]
    if miss == 3:
        s1 = (f"$C$ дээрх өнцөг ${a}^\\circ$ ба ${u} - {a} = {p}$ градус гэж хуваагдана. $D$ дээрх өнцөг ${p}^\\circ$ ба $x^\\circ$ гэж хуваагдана: $x = {w} - {p} = {x}$.", f"The angle at $C$ splits into ${a}^\\circ$ and ${u} - {a} = {p}$ degrees. The angle at $D$ splits into ${p}^\\circ$ and $x^\\circ$: $x = {w} - {p} = {x}$.")
    elif miss == 2:
        s1 = (f"$C$ дээрх өнцөг ${a}^\\circ$ ба ${u} - {a} = {p}$ градус гэж хуваагдана. $D$ дээрх өнцөг ${p}^\\circ$ ба ${b}^\\circ$ хэсгээс бүрдэнэ: $x = {p} + {b} = {x}$.", f"The angle at $C$ splits into ${a}^\\circ$ and ${u} - {a} = {p}$ degrees. The angle at $D$ is made of ${p}^\\circ$ and ${b}^\\circ$: $x = {p} + {b} = {x}$.")
    else:
        s1 = (f"$D$ дээрх өнцөг ${b}^\\circ$ ба ${w} - {b} = {p}$ градус гэж хуваагдана. $C$ дээрх өнцөг $x^\\circ$ ба ${p}^\\circ$ хэсгээс бүрдэнэ: $x = {u} - {p} = {x}$.", f"The angle at $D$ splits into ${b}^\\circ$ and ${w} - {b} = {p}$ degrees. The angle at $C$ is made of $x^\\circ$ and ${p}^\\circ$: $x = {u} - {p} = {x}$.")
    known = sum(val) - x
    return P("Зурагт $k \\parallel m$. $x$-ийг олоорой.", "In the figure, $k \\parallel m$. Find $x$.",
             n(x), [(n(p), "stopped-early", ("Энэ нь $CD$ хэрчим ба туслах шулууны хоорондох өнцөг.", "That is the angle between $CD$ and a helping line.")), (n(abs(360 - known)), "full-turn", ("Энэ дөрвөн өнцгийн нийлбэр $360^\\circ$ биш.", "These four angles do not add up to $360^\\circ$.")), (n(180 - x), "supplement", SUPPL)],
             ("$C$, $D$ цэгээр $k$-тай параллель шулуун татна. Дотоод солбисон өнцгүүд тэнцүү. " + s1[0], "Draw lines through $C$ and $D$ parallel to $k$. Alternate interior angles are equal. " + s1[1]),
             ("Хоёр хугарлын цэг байгаа тул туслах параллель шулуун ч хоёр байна.", "There are two bends, so draw two helping parallel lines."), [f"Eq({a} + {w}, {u} + {b})"], fig=f.out())


@E.kind("reverse", 3, [(0,), (1,), (2,)])
def _(mode):
    da, db, sa, sb, a, b = [(-132, 122, "kr", "mr", 132, 122), (-50, 38, "kl", "mr", 130, 38), (-42, 57, "kr", "ml", 42, 123)][mode]
    f, e = bend(da, db, reach=2.6, h1=2.8, h2=2.8, height=205)
    f.ang("A", e[sa], "V", "a°", a), f.ang("B", e[sb], "V", "b°", b), f.ang("V", "A", "B", None, None, arcs=2)
    ans, w = [("360 - a - b", [("a + b - 180", 1), ("a + b", 2), ("180 - a - b", 0)]), ("180 - a + b", [("a + b", 2), ("180 - a - b", 0), ("360 - a - b", 1)]), ("180 + a - b", [("a + b", 2), ("180 - a - b", 0), ("b - a", 1)])][mode]
    parts = [("$180 - a$ ба $180 - b$ (нэг талын дотоод өнцөг)", "$180 - a$ and $180 - b$ (same-side interior angles)"),
             ("$180 - a$ (нэг талын дотоод өнцөг) ба $b$ (дотоод солбисон өнцөг)", "$180 - a$ (same-side interior angles) and $b$ (alternate interior angles)"),
             ("$a$ (дотоод солбисон өнцөг) ба $180 - b$ (нэг талын дотоод өнцөг)", "$a$ (alternate interior angles) and $180 - b$ (same-side interior angles)")][mode]
    fb = [("$a$, $b$ ба $\\angle AVB$-ийн нийлбэр $180^\\circ$ биш.", "$a$, $b$ and $\\angle AVB$ do not add up to $180^\\circ$."), ("Туслах шулуун татаад хоёр хэсгийг тус тусад нь бичээрэй.", "Draw the helping line and write each of the two parts."), ("Мохоо өнцөг бүрийн оронд дүүргэгчийг нь авна.", "For every obtuse angle its supplement has to be used.")]
    size_ = {0: 360 - a - b, 1: 180 - a + b, 2: 180 + a - b}[mode]
    assert abs(size(f.p["V"], f.p["A"], f.p["B"]) - size_) < 1e-6
    return P("Зурагт $k \\parallel m$. $\\angle AVB$ хэдэн градус болохыг $a$, $b$-ээр илэрхийлж бичээрэй.", "In the figure, $k \\parallel m$. Write the size of $\\angle AVB$ in degrees in terms of $a$ and $b$.",
             f"${ans}$", [(f"${t}$", ("sum-is-180", "part-missed", "supplement-forgotten")[g], fb[g]) for t, g in w],
             (f"$V$ цэгээр татсан параллель шулуун $\\angle AVB$-г хоёр хэсэгт хуваана: {parts[0]}. Нийлбэр нь ${ans}$.", f"A parallel line through $V$ splits $\\angle AVB$ into two parts: {parts[1]}. The sum is ${ans}$."),
             ("$V$ цэгээр $k$-тай параллель шулуун татаарай.", "Draw a line through $V$ parallel to $k$."), [["Eq((180 - a) + (180 - b), 360 - a - b)", "Eq((180 - a) + b, 180 - a + b)", "Eq(a + (180 - b), 180 + a - b)"][mode]], fig=f.out())


# ================================================================= F
F = Part("F", 2, ("Перпендикуляр шулуун", "Perpendicular lines"),
         ("Тэгш өнцөг ба параллель шулууныг хамт ашиглаарай.", "Use right angles together with parallel lines."),
         ("Перпендикуляр ба параллель шулууны холбоог ашиглах.", "Use the link between perpendicular and parallel lines."),
         ("Хавтгайд нэг шулуунд перпендикуляр хоёр шулуун параллель. Параллель хоёр шулууны нэгэнд перпендикуляр шулуун нөгөөд нь ч перпендикуляр.",
          "In a plane, two lines perpendicular to the same line are parallel. A line perpendicular to one of two parallel lines is perpendicular to the other as well."))


@F.kind("figure", 1, [(37, 0), (24, 1), (58, 2)])
def _(g, mode):
    """t is perpendicular to k at P; s through P meets m at R."""
    tilt = g if mode < 2 else 90 - g  # the angle between t and s
    h = 4.6
    R_ = (h * tan(radians(tilt)), 0)
    f = Fg(210)
    lo, hi = -2.8, R_[0] + 2.8
    k0, k1 = f.line((lo, h), (hi, h), "k", arrows=1)
    m0, m1 = f.line((lo, 0), (hi, 0), "m", arrows=1)
    t0, t1 = f.line((0, -1.4), (0, h + 1.5), "t")
    s0, s1 = f.line(pol((0, h), 1.7, 90 + tilt), pol(R_, 1.5, tilt - 90), "s")
    p, r = f.pt((0, h)), f.pt(R_)
    f.ang(p, k0, t0, None, 90, right=True)
    if mode < 2:
        f.ang(p, t0, r, f"{g}°", g)
        v = 90 - g if mode == 0 else 90 + g
        f.ang(r, m0 if mode == 0 else m1, p, "x°", v)
        part = (("хурц", "acute"), "-", ("$k$-ийн баруун хэсэг", "the right part of $k$")) if mode == 0 else (("мохоо", "obtuse"), "+", ("$k$-ийн зүүн хэсэг", "the left part of $k$"))
        why = (f"$t \\perp k$ тул $s$ нь {part[2][0]}тэй $90 {part[1]} {g} = {v}$ градус үүсгэнэ. $k \\parallel m$ үед дотоод солбисон өнцгүүд тэнцүү: $x = {v}$.", f"$t \\perp k$, so $s$ makes $90 {part[1]} {g} = {v}$ degrees with {part[2][1]}. With $k \\parallel m$, alternate interior angles are equal: $x = {v}$.")
        wr = [(g, "assumed-equal", ("$x^\\circ$ өнцөг $t$ биш, $m$ шулуунтай үүссэн.", "The angle $x^\\circ$ is made with $m$, not with $t$.")), (180 - v, "supplement", ("Энэ нь $x^\\circ$ өнцгийн хамар өнцөг.", "That is the angle that forms a linear pair with $x^\\circ$.")), (90, "right-angle-used", ("$s$ шулуун $m$-д перпендикуляр биш.", "Line $s$ is not perpendicular to $m$."))]
        chk = f"Eq(90 {part[1]} {g}, {v})"
    else:
        v = 90 - g
        f.ang(r, m0, p, f"{g}°", g), f.ang(p, t0, r, "x°", v)
        why = (f"$k \\parallel m$ тул $s$ ба $k$ шулууны хоорондох хурц өнцөг мөн ${g}^\\circ$. $t \\perp k$ тул $x = 90 - {g} = {v}$.", f"$k \\parallel m$, so the acute angle between $s$ and $k$ is also ${g}^\\circ$. Since $t \\perp k$, $x = 90 - {g} = {v}$.")
        wr = [(g, "assumed-equal", ("$x^\\circ$ өнцөг $k$ биш, $t$ шулуунтай үүссэн.", "The angle $x^\\circ$ is made with $t$, not with $k$.")), (180 - g, "ninety-or-180", ("Энд тэгш өнцөг хуваагдсан тул $180^\\circ$ биш, $90^\\circ$-аас хасна.", "Here a right angle is split, so subtract from $90^\\circ$, not from $180^\\circ$.")), (90 + g, "added", ("Тэгш өнцгийн хэсэг $90^\\circ$-аас их байж чадахгүй.", "A part of a right angle cannot be more than $90^\\circ$."))]
        chk = f"Eq({g} + {v}, 90)"
    return P("Зурагт $k \\parallel m$, $t \\perp k$. $x$-ийг олоорой.", "In the figure, $k \\parallel m$ and $t \\perp k$. Find $x$.",
             n(v), [(n(q), t, w) for q, t, w in wr], why, ("$s$ ба $k$ шулууны хоорондох өнцгийг завсрын алхам болгоорой.", "Use the angle between $s$ and $k$ as a step on the way."), [chk], fig=f.out())


@F.kind("recall", 2, [("tptt",), ("ptpt",), ("tttptp",)])
def _(c):
    L, k = "abcdefg", c.count("t")
    sign = {"t": "\\perp", "p": "\\parallel"}
    st = ", ".join(f"${L[i]} {sign[s]} {L[i+1]}$" for i, s in enumerate(c))
    last, per = L[len(c)], k % 2 == 1
    W2 = (("параллель", "parallel"), ("перпендикуляр", "perpendicular"))
    return P(f"Нэг хавтгай дээр ялгаатай шулуунууд байна: {st}. $a$ ба ${last}$ шулуун ямар байрлалтай вэ? «параллель» эсвэл «перпендикуляр» гэж бичээрэй.", f"Different lines lie in one plane: {st}. How do lines $a$ and ${last}$ lie? Answer “parallel” or “perpendicular”.",
             W2[per], [(W2[not per], "parity", ("Перпендикуляр холбоосыг дахин тоолоорой.", "Count the perpendicular links again.")), (("тодорхойлох боломжгүй", "impossible to tell"), "not-enough", ("Нэг хавтгай дээр дараагийн шулуун бүрийн чиглэл тодорхой байна.", "In one plane the direction of each next line is fixed.")), (("огтлолцох боловч тэгш өнцгөөр биш", "crossing, but not at a right angle"), "other-angle", ("Алхам бүрт чиглэл хэвээр үлдэх эсвэл $90^\\circ$ эргэнэ.", "At each step the direction stays the same or turns by $90^\\circ$."))],
             (f"Параллель шулуун чиглэлийг хэвээр үлдээж, перпендикуляр шулуун $90^\\circ$ эргүүлнэ. Перпендикуляр холбоос ${k}$ удаа гарсан, энэ нь {'сондгой' if per else 'тэгш'} тоо. Иймд $a {sign['t' if per else 'p']} {last}$.", f"A parallel line keeps the direction, and a perpendicular one turns it by $90^\\circ$. There are ${k}$ perpendicular links, which is an {'odd' if per else 'even'} number. So $a {sign['t' if per else 'p']} {last}$."),
             ("Нэг шулуунд перпендикуляр хоёр шулуун хоорондоо ямар байдаг вэ?", "How do two lines perpendicular to the same line lie?"), [f"Eq(Mod({k}, 2), {int(per)})"])


@F.kind("reverse", 2, [((3, 2), (6, -2), 20, 15), ((2, 4), (4, -1), 25, 10), ((3, 3), (6, 1), 12, 18)])
def _(u, w, x, y):
    assert u[0] * x + u[1] * y == 90 == w[0] * x + w[1] * y
    f, r = Fg(210), 25
    a0, a1 = f.line(pol((0, 0), -4.4, r), pol((0, 0), 4.4, r), "m")
    b0, b1 = f.line(pol((0, 0), -3.2, r + 90), pol((0, 0), 3.4, r + 90), "n")
    o = f.pt((0, 0))
    f.ang(o, a1, b1, lb2(u), 90), f.ang(o, b0, a0, lb2(w), 90)
    return P("Зурагт $m$, $n$ шулуун огтлолцжээ. $x$, $y$ ямар утгатай байхад $m \\perp n$ болох вэ? $(x,\\ y)$ хэлбэрээр бичээрэй.",
             "In the figure, lines $m$ and $n$ cross. For what values of $x$ and $y$ is $m \\perp n$? Write them as $(x,\\ y)$.",
             f"$({x},\\ {y})$", [(f"$({y},\\ {x})$", "swapped", SWAP), (f"$({2*x},\\ {2*y})$", "ninety-or-180", ("Өнцөг тус бүрийг $180^\\circ$ гэж авчээ. Перпендикуляр шулууны өнцөг $90^\\circ$.", "Each angle was taken to be $180^\\circ$. Perpendicular lines make angles of $90^\\circ$.")), ("$(90,\\ 90)$", "x-not-angle", ("Энэ нь өнцгүүдийн хэмжээ.", "Those are the sizes of the angles."))],
             (f"$m \\perp n$ бол дөрвөн өнцөг бүгд $90^\\circ$: ${two(*u)} = 90$ ба ${two(*w)} = 90$. Системийг бодвол $x = {x}$, $y = {y}$.", f"If $m \\perp n$, all four angles are $90^\\circ$: ${two(*u)} = 90$ and ${two(*w)} = 90$. Solving the system gives $x = {x}$ and $y = {y}$."),
             ("Перпендикуляр хоёр шулууны өнцөг бүр хэдэн градус вэ?", "How many degrees is each angle of two perpendicular lines?"), [f"Eq({u[0]}*{x} + ({u[1]})*{y}, 90)", f"Eq({w[0]}*{x} + ({w[1]})*{y}, 90)", f"Ne({u[0]}*({w[1]}) - ({u[1]})*{w[0]}, 0)"], fig=f.out())


@F.kind("modelling", 2, [(35, 0), (28, 0), (40, 1)])
def _(a, rev):
    h = 3.8
    dx = h * cot(a)
    f = Fg(200)
    lo, hi = 0, 2 * dx + dx * .9
    k0, k1 = f.line((lo, h), (hi, h))
    m0, m1 = f.line((lo, 0), (hi, 0))
    f.pt((dx, 0), "A"), f.pt((2 * dx, h), "B")
    s, e = f.pt((dx * .15, h * .85)), f.pt((2.8 * dx, h * .2))
    f.seg(s, "A", arrows=1), f.seg("A", "B", arrows=1), f.seg("B", e, arrows=1)
    g = 180 - 2 * a
    head = ("Гэрлийн туяа параллель хоёр толины хооронд ойж байна. Туяа толинд ямар өнцгөөр тусна, тийм өнцгөөр ойдог.", "A beam of light bounces between two parallel mirrors. It leaves a mirror at the same angle to the mirror as it arrives.")
    if rev:
        f.ang("A", s, "B", f"{g}°", g), f.ang("B", k1, e, "x°", a)
        st = (f"Зурагт $A$ цэг дээр тусах ба ойсон туяаны хоорондох өнцөг ${g}^\\circ$. $x$-ийг олоорой.", f"In the figure, the angle at $A$ between the arriving and the leaving beam is ${g}^\\circ$. Find $x$.")
        v = a
        wr = [(180 - g, "stopped-early", ("Энэ нь $A$ дээрх хоёр тэнцүү өнцгийн нийлбэр. Хоёрт хуваана.", "That is the sum of two equal angles at $A$. It has to be halved.")), (Q(g, 2), "wrong-angle", ("$x^\\circ$ нь туяа ба толины хоорондох өнцөг.", "The angle $x^\\circ$ is between the beam and the mirror.")), (g, "assumed-equal", ("$x^\\circ$ нь хоёр туяаны хоорондох өнцөг биш.", "The angle $x^\\circ$ is not between two beams."))]
        why = (f"$A$ дээр туяа ба толины хоорондох хоёр өнцөг тэнцүү: $(180 - {g}) \\div 2 = {a}$ градус. Толинууд параллель тул дотоод солбисон өнцгөөр туяа $B$ дээр мөн ${a}^\\circ$ өнцгөөр тусаж, ойно: $x = {a}$.", f"At $A$ the two angles between the beam and the mirror are equal: $(180 - {g}) \\div 2 = {a}$ degrees. The mirrors are parallel, so by alternate interior angles the beam arrives at $B$ and leaves it at ${a}^\\circ$ too: $x = {a}$.")
        hint = ("$A$ цэг дээрх гурван өнцөг дэлгэсэн өнцөг үүсгэнэ.", "The three angles at $A$ make a straight angle.")
    else:
        f.ang("A", m0, s, f"{a}°", a), f.ang("B", "A", e, "x°", g)
        st = (f"Зурагт туяа $A$ цэг дээр толинд ${a}^\\circ$ өнцгөөр тусжээ. $x$-ийг олоорой.", f"In the figure, the beam arrives at $A$ at an angle of ${a}^\\circ$ to the mirror. Find $x$.")
        v = g
        wr = [(2 * a, "wrong-angle", ("Энэ нь $B$ дээр туяа ба толины хоорондох хоёр өнцгийн нийлбэр.", "That is the sum of the two angles between the beam and the mirror at $B$.")), (180 - a, "part-missed", ("$B$ дээр туяа ба толины хоорондох өнцөг хоёр бий. Нэгийг нь л хасжээ.", "At $B$ there are two angles between the beam and the mirror. Only one was taken away.")), (a, "assumed-equal", ("$x^\\circ$ нь туяа ба толины биш, хоёр туяаны хоорондох өнцөг.", "The angle $x^\\circ$ is between two beams, not between a beam and the mirror."))]
        why = (f"Туяа $A$ дээрээс ${a}^\\circ$ өнцгөөр ойно. Толинууд параллель тул дотоод солбисон өнцгөөр $B$ дээр мөн ${a}^\\circ$ өнцгөөр тусаж, ойно. $x = 180 - 2 \\cdot {a} = {g}$.", f"The beam leaves $A$ at ${a}^\\circ$. The mirrors are parallel, so by alternate interior angles it arrives at $B$ and leaves it at ${a}^\\circ$ too. $x = 180 - 2 \\cdot {a} = {g}$.")
        hint = ("$B$ цэг дээрх гурван өнцөг дэлгэсэн өнцөг үүсгэнэ.", "The three angles at $B$ make a straight angle.")
    return P(f"{head[0]} {st[0]}", f"{head[1]} {st[1]}", n(v), [(n(q), t, w) for q, t, w in wr], why, hint, [f"Eq(180 - 2*{a}, {g})"], fig=f.out())


@F.kind("explain", 2, [("n", "Хавтгай дээр нэг шулуунд перпендикуляр, ялгаатай хоёр шулуун огтлолцоно.", "In a plane, two different lines perpendicular to the same line cross each other."),
                       ("a", "Хавтгай дээр параллель хоёр шулууны нэгэнд перпендикуляр шулуун нөгөөд нь бас перпендикуляр байна.", "In a plane, a line perpendicular to one of two parallel lines is perpendicular to the other as well."),
                       ("s", "Огторгуйд нэг шулуунд перпендикуляр хоёр шулуун параллель байна.", "In space, two lines perpendicular to the same line are parallel.")])
def _(r, mn, en):
    why = {"n": ("Нэг талын дотоод өнцгүүдийн нийлбэр $90^\\circ + 90^\\circ = 180^\\circ$ тул тэд параллель, огтлолцохгүй.", "Same-side interior angles add up to $90^\\circ + 90^\\circ = 180^\\circ$, so the lines are parallel and never cross."),
           "a": ("Харгалзах өнцгүүд тэнцүү тул $90^\\circ$ өнцөг нөгөө шулуун дээр ч үүснэ.", "Corresponding angles are equal, so the $90^\\circ$ angle appears at the other line too."),
           "s": ("Өрөөний нэг хананы хоёр босоо ирмэг шалны ирмэгт перпендикуляр бөгөөд хоорондоо параллель. Харин нэг булангаас гарах гурван ирмэг хос хосоороо перпендикуляр бөгөөд огтлолцдог.", "Two vertical edges of one wall are perpendicular to a floor edge and are parallel. But three edges from one corner of a room are perpendicular in pairs, and they cross.")}[r]
    fb = {"n": {"a": ("Нэг шулуунд хоёр өөр цэгээр перпендикуляр татаад үзээрэй.", "Draw two perpendiculars to one line through two different points."), "s": ("Нэг талын дотоод өнцгүүдийн нийлбэр үргэлж хэд гарахыг бодоорой.", "Think what the same-side interior angles always add up to.")},
          "a": {"s": ("Харгалзах өнцгийн постулат бүх параллель шулуунд үйлчилнэ.", "The Corresponding Angles Postulate holds for all parallel lines."), "n": ("Тэгш өнцөгт хуудасны ирмэгүүдийг хараарай.", "Look at the edges of a rectangular sheet of paper.")},
          "s": {"a": ("Өрөөний нэг булангаас гарах гурван ирмэгийг хараарай.", "Look at the three edges that start from one corner of a room."), "n": ("Нэг хананы хоёр босоо ирмэгийг хараарай.", "Look at the two vertical edges of one wall.")}}[r]
    ext = {"n": (("зөвхөн параллель биш үед", "only when they are not parallel"), "crossing-only", ("Хавтгай дээр нэг шулуунд перпендикуляр хоёр шулуун параллель биш байж чадахгүй.", "In a plane, two lines perpendicular to the same line cannot fail to be parallel.")),
           "a": (("зөвхөн тэгш өнцөгт дотор", "only inside a rectangle"), "special-case", ("Тэгш өнцөгт байгаа эсэх нь хамаагүй. Харгалзах өнцгийг хараарай.", "It does not matter whether there is a rectangle. Look at corresponding angles.")),
           "s": (("зөвхөн шоо дотор", "only inside a cube"), "special-case", ("Шооны нэг оройгоос гарах ирмэгүүдийг хараарай.", "Look at the edges that start from one corner of a cube."))}[r]
    chk = {"n": "Eq(90 + 90, 180)", "a": "Eq(180 - 90, 90)", "s": "Eq(Matrix([1, 0, 0]).dot(Matrix([0, 1, 0])) + Matrix([1, 0, 0]).dot(Matrix([0, 0, 1])) + Matrix([0, 1, 0]).dot(Matrix([0, 0, 1])), 0)"}[r]
    return P(f"«{mn}» {ASN[0]}", f"“{en}” {ASN[1]}", AS[r], asn(r, fb, ext), why, ("Хэд хэдэн өөр зураг зурж үзээрэй.", "Try several different drawings."), [chk])


@F.kind("recall", 2, [("AB", "BC", "B", "BF", ("CG", "AE", "CD")), ("CD", "AD", "D", "DH", ("AE", "CG", "AB")), ("BF", "BC", "B", "AB", ("CD", "EF", "CG"))])
def _(e, g, v, ans, bad):
    fig = box_fig(4.4, 3.6, 2.8, letters="ABFEDCGH", height=185)
    return P(f"Зурагт тэгш өнцөгт параллелепипед байна. ${g}$ ирмэг ${e}$ ирмэгт перпендикуляр. ${v}$ оройгоос гарсан, мөн ${e}$ ирмэгт перпендикуляр өөр нэг ирмэгийг нэрлээрэй.",
             f"The figure shows a rectangular box. Edge ${g}$ is perpendicular to edge ${e}$. Name the other edge from the vertex ${v}$ that is also perpendicular to edge ${e}$.",
             f"${ans}$", [(f"${q}$", "wrong-edge", (f"Энэ ирмэг ${v}$ оройгоос гараагүй.", f"This edge does not start at the vertex ${v}$.")) for q in bad],
             (f"${v}$ оройгоос хос хосоороо перпендикуляр гурван ирмэг гарна: ${e}$, ${g}$, ${ans}$. ${g}$ ба ${ans}$ хоёулаа ${e}$ ирмэгт перпендикуляр боловч ${v}$ цэгт огтлолцдог.", f"Three edges start at ${v}$, and they are perpendicular in pairs: ${e}$, ${g}$, ${ans}$. Both ${g}$ and ${ans}$ are perpendicular to edge ${e}$, but they cross at ${v}$."),
             (f"${v}$ оройгоос хэдэн ирмэг гарч байна вэ?", f"How many edges start at the vertex ${v}$?"), [f"Eq(Intersection({fs(ans)}, {fs(g)}, {fs(e)}), {fs(v)})"], fig=fig)


@F.kind("modelling", 3, [(28, 0), (25, 1), (16, 2)])
def _(a, mode):
    """A ramp at a°, a vertical post at P; mode 0 adds the perpendicular to the ramp at P."""
    f = Fg(210)
    T_ = 8.4 * tan(radians(a))
    G0, G1, T = f.pt((0, 0)), f.pt((8.4, 0)), f.pt((8.4, T_))
    f.seg(G0, G1), f.seg(G0, T)
    f.pt((4.6, 4.6 * tan(radians(a))), "P")
    u = f.pt((4.6, f.p["P"][1] + 3.6))
    f.seg("P", u)
    f.ang(G0, G1, T, f"{a}°", a)
    if mode == 0:
        q = f.pt(pol(f.p["P"], 3.7, 90 + a))
        f.seg("P", q, dashed=True), f.ang("P", q, G0, None, 90, right=True), f.ang("P", u, q, "x°", a)
        extra = (" Тасархай шугам налуу замд перпендикуляр.", " The dashed line is perpendicular to the ramp.")
        v, chk = a, f"Eq(90 - (90 - {a}), {a})"
        why = (f"$P$ цэгээр газартай параллель шулуун татна. Харгалзах өнцгөөр налуу зам түүнтэй мөн ${a}^\\circ$ үүсгэнэ. Шон энэ шулуунд перпендикуляр тул шон ба замын дээш өгсөх хэсгийн хоорондох өнцөг $90 - {a} = {90-a}$ градус. Тасархай шугам замтай $90^\\circ$ үүсгэх тул $x = 90 - {90-a} = {a}$.",
               f"Draw a line through $P$ parallel to the ground. By corresponding angles the ramp makes ${a}^\\circ$ with it too. The post is perpendicular to this line, so the angle between the post and the uphill part of the ramp is $90 - {a} = {90-a}$ degrees. The dashed line makes $90^\\circ$ with the ramp, so $x = 90 - {90-a} = {a}$.")
        wr = [(90 - a, "stopped-early", ("Энэ нь шон ба замын хоорондох хурц өнцөг.", "That is the acute angle between the post and the ramp.")), (2 * a, "doubled", ("Налуугийн өнцгийг хоёр удаа авчээ.", "The angle of the ramp was used twice.")), (90, "right-angle-used", ("Шон ба тасархай шугам бие биедээ перпендикуляр биш.", "The post and the dashed line are not perpendicular to each other."))]
    else:
        up = mode == 1
        extra = ("", "")
        v, chk = (90 - a, f"Eq({90-a} + {a}, 90)") if up else (90 + a, f"Eq(90 + {a}, {90+a})")
        f.ang("P", u, T if up else G0, "x°", v)
        side, sg_ = (("өгсөх", "uphill"), "-") if up else (("уруудах", "downhill"), "+")
        why = (f"$P$ цэгээр газартай параллель шулуун татна. Шон түүнд перпендикуляр, налуу зам түүнтэй ${a}^\\circ$ үүсгэнэ. Замын {side[0]} талд $x = 90 {sg_} {a} = {v}$.", f"Draw a line through $P$ parallel to the ground. The post is perpendicular to it, and the ramp makes ${a}^\\circ$ with it. On the {side[1]} side, $x = 90 {sg_} {a} = {v}$.")
        wr = [(180 - v, "supplement", ("Энэ нь шонгийн нөгөө талын өнцөг.", "That is the angle on the other side of the post.")), (90, "right-angle-used", ("Шон газарт перпендикуляр болохоос налуу замд биш.", "The post is perpendicular to the ground, not to the ramp.")), (a, "assumed-equal", ("Энэ нь зам ба газрын хоорондох өнцөг.", "That is the angle between the ramp and the ground."))]
    return P(f"Газартай ${a}^\\circ$ өнцөг үүсгэсэн налуу зам дээр, $P$ цэгт, газарт перпендикуляр шон босгожээ.{extra[0]} Зураг дээрх $x$-ийг олоорой.", f"A ramp makes an angle of ${a}^\\circ$ with the ground. A post perpendicular to the ground stands on the ramp at $P$.{extra[1]} Find $x$ in the figure.",
             n(v), [(n(q), t, w) for q, t, w in wr], why, ("$P$ цэгээр газартай параллель шулуун татаарай.", "Draw a line through $P$ parallel to the ground."), [chk], fig=f.out())


# ================================================================= G
G = Part("G", 3, ("Алдаа олох ба баталгаа", "Mistakes and proof"),
         ("Алхам бүрийн үндэслэлийг шалгаарай.", "Check the reason for every step."),
         ("Баталгааны алхам, үндэслэлийг шалгаж, нөхөх.", "Check and complete the steps and reasons of a proof."),
         ("Алхам бүр өгөгдсөн зүйл, өмнөх алхам эсвэл мэддэг теоремд тулгуурлана. Параллель гэдгээс өнцөг рүү теорем, өнцгөөс параллель руу урвуу теорем хөтөлнө.",
          "Every step rests on something given, an earlier step or a known theorem. A theorem leads from parallel lines to angles, and its converse from angles to parallel lines."))


@G.kind("find-the-mistake", 2, [((4, -7), (2, 37), "ae", 25, 22, "Билгүүн", "Bilguun"), ((3, 12), (5, -24), "se", 18, 24, "Номин", "Nomin"), ((6, -9), (3, 36), "corr", 17, 15, "Тэмүүлэн", "Temuulen")])
def _(u, w, r, x0, x, mn, en):
    U, V_ = u[0] * x + u[1], w[0] * x + w[1]
    eq, sm = f"{ex(*u)} = {ex(*w)}", f"({ex(*u)}) + ({ex(*w)}) = 180"
    sup = r == "se"
    assert (U + V_ == 180) if sup else U == V_
    bad, good = (eq, sm) if sup else (sm, eq)
    p, q, td = {"ae": ("ur", "ll", U), "se": ("ur", "lr", U), "corr": ("ul", "ul", 180 - U)}[r]
    rl = ("нийлээд $180^\\circ$", "add up to $180^\\circ$") if sup else ("тэнцүү", "are equal")
    op = "+" if sup else "-"
    t = "- 180" if sup else ""
    return P(f"Зурагт $k \\parallel m$. {mn} ${bad}$ гэж бичээд $x = {x0}$ гэж олжээ. Алдааг нь засаж, $x$-ийн зөв утгыг бичээрэй.", f"In the figure, $k \\parallel m$. {en} wrote ${bad}$ and got $x = {x0}$. Correct the mistake and write the right value of $x$.",
             n(x), [(n(x0), "equal-or-supplement", ("Энэ нь алдаатай тэгшитгэлийн шийд.", "That is the solution of the wrong equation.")), (n(U), "x-not-angle", ("Энэ нь өнцгийн хэмжээ. $x$-ийг асуусан.", "That is the size of an angle. The question asks for $x$.")), (n(x + 4), "arith", ("Олсон $x$-ээ хоёр өнцөгт орлуулж шалгаарай.", "Put your $x$ into both angles to check."))],
             (f"Энэ нь {REL[r][0]} хос. Параллель шулууны ийм өнцгүүд {rl[0]}: ${good}$, эндээс $x = {x}$.", f"This is a pair of {REL[r][1]} angles. At parallel lines they {rl[1]}: ${good}$, so $x = {x}$."),
             ("Тэмдэглэсэн өнцгүүд ямар хос вэ? Ийм хос тэнцүү байдаг уу, нийлээд $180^\\circ$ болдог уу?", "What pair are the marked angles? Are the angles of such a pair equal, or do they add up to $180^\\circ$?"),
             [f"Eq(solve({u[0]}*x + ({u[1]}) {op} ({w[0]}*x + ({w[1]})) {t}, x)[0], {x})", f"Eq(solve({u[0]}*x + ({u[1]}) {'-' if sup else '+'} ({w[0]}*x + ({w[1]})) {'' if sup else '- 180'}, x)[0], {x0})"], fig=mark2(td, p, q, (*u, U), (*w, V_)))


@G.kind("explain", 2, [(0,), (1,), (2,)])
def _(mode):
    RL = [("Харгалзах өнцгийн постулат", "Corresponding Angles Postulate"), ("Босоо өнцгүүд тэнцүү", "Vertical angles are equal"), ("Хамар өнцгүүдийн нийлбэр $180^\\circ$", "A linear pair adds up to $180^\\circ$"), ("Орлуулга", "Substitution")]

    def lst(k):
        return "; ".join(f"${i + 1}$: {r[k]}" for i, r in enumerate(RL))
    goal, rows, ans, (a, b), why = [
        ("\\angle 3 = \\angle 6", [("\\angle 3 = \\angle 2", 2), ("\\angle 2 = \\angle 6", 1), ("\\angle 3 = \\angle 6", 4)], 1, (2, 6), (f"{an(2)} ба {an(6)} хоёр огтлолцол дээр ижил буланд байгаа тул харгалзах өнцөг.", f"{an(2)} and {an(6)} are in the same corner at the two crossings, so they are corresponding angles.")),
        ("\\angle 1 = \\angle 8", [("\\angle 1 = \\angle 5", 1), ("\\angle 5 = \\angle 8", 2), ("\\angle 1 = \\angle 8", 4)], 2, (5, 8), (f"{an(5)} ба {an(8)} нэг оройтой, эсрэг талдаа байрлах тул босоо өнцөг.", f"{an(5)} and {an(8)} share a vertex and lie opposite each other, so they are vertical angles.")),
        ("\\angle 4 + \\angle 6 = 180^\\circ", [("\\angle 2 + \\angle 4 = 180^\\circ", 3), ("\\angle 2 = \\angle 6", 1), ("\\angle 4 + \\angle 6 = 180^\\circ", 4)], 3, (2, 4), (f"{an(2)} ба {an(4)} нэг оройтой, хамтдаа дэлгэсэн өнцөг үүсгэнэ.", f"{an(2)} and {an(4)} share a vertex and together make a straight angle."))][mode]

    def tb(k):
        return table((("Алхам", "Step")[k], ("Үндэслэл", "Reason")[k]), [("$k \\parallel m$", ("Өгөгдсөн", "Given")[k])] + [(f"${s}$", "?" if r == ans else RL[r - 1][k]) for s, r in rows])
    fb = {1: ("Харгалзах өнцгүүд хоёр өөр оройтой байдаг. Энд орой нь нэг.", "Corresponding angles are at two different vertices. Here there is one vertex."),
          2: ("Энэ хоёр өнцөг хоёр өөр огтлолцол дээр байна.", "These two angles are at two different crossings.") if mode == 0 else ("Босоо өнцгүүд тэнцүү байдаг. Энд нийлбэрийн тухай ярьж байна.", "Vertical angles are equal. This step is about a sum."),
          3: ("Энэ алхам нийлбэрийн тухай биш.", "This step is not about a sum."), 4: ("Орлуулга хийхэд өмнө нь батласан хоёр тэнцэл хэрэгтэй.", "Substitution needs two relations that were shown before.")}
    return P(f"Зурагт $k \\parallel m$. ${goal}$ гэдгийг хүснэгтэд баталжээ. Асуултын тэмдгийн оронд орох үндэслэлийн дугаарыг бичээрэй. Үндэслэлүүд: {lst(0)}.{tb(0)}", f"In the figure, $k \\parallel m$. The table proves that ${goal}$. Write the number of the reason that belongs in place of the question mark. Reasons: {lst(1)}.{tb(1)}",
             n(ans), [(n(i), "wrong-reason", fb[i]) for i in (1, 2, 3, 4) if i != ans], why, ("Асуултын тэмдэгтэй алхмын хоёр өнцөг нэг оройтой юу?", "Do the two angles in the step with the question mark share a vertex?"), [f"Eq({b} - {a}, 4)" if mode == 0 else f"Eq({a} + {b}, 13)" if mode == 1 else f"Eq({b} - {a}, 2)"], fig=eight())


@G.kind("find-the-mistake", 2, [
    (((1, 64, None), (5, 64, "corr"), (6, 64, "l"), (3, 64, "ai")), 3, 116),
    (((2, 118, None), (3, 118, "v"), (5, 118, "si"), (8, 118, "v")), 3, 118),
    (((7, 55, None), (3, 55, "corr"), (6, 55, "ai"), (4, 55, "si")), 4, 55)])
def _(rows, bad, v2):
    R_ = {None: ("Өгөгдсөн", "Given"), "corr": ("Харгалзах өнцөг", "Corresponding angles"), "l": ("Хамар өнцөг", "Linear pair"), "ai": ("Дотоод солбисон өнцөг", "Alternate interior angles"), "v": ("Босоо өнцөг", "Vertical angles"), "si": ("Нэг талын дотоод өнцөг", "Same-side interior angles")}

    def tb(k):
        return table(("№" if k == 0 else "No.", ("Дүгнэлт", "Statement")[k], ("Үндэслэл", "Reason")[k]), [(str(i + 1), f"$\\angle {a} = {v}^\\circ$", R_[r][k]) for i, (a, v, r) in enumerate(rows)])
    true = {k: (180 - v2 if cls(k) else v2) for k in range(1, 9)}
    assert next(i + 1 for i, (a, v, r) in enumerate(rows) if true[a] != v) == bad
    assert all(rel(rows[i - 1][0], rows[i][0]) == rows[i][2] for i in range(1, 4)), rows
    a, v, r = rows[bad - 1]
    pv, right = rows[bad - 2][0], 180 - v
    wr = []
    for i, (_a, _v, z) in enumerate(rows, 1):
        if i != bad:
            wr.append((n(i), "row-is-right", ("Энэ нь өгөгдсөн зүйл.", "That is what was given.")) if z is None else (n(i), "row-is-right", ("Энэ мөрийн дүгнэлт зөв.", "The statement in that row is correct.")) if i < bad else (n(i), "later-row", ("Энэ мөрөөс өмнө аль хэдийн алдаа гарсан байна.", "There is already a mistake before this row.")))
    return P(f"Зурагт $k \\parallel m$. Сувд өнцгүүдийг дараах байдлаар олжээ. Мөр бүр өмнөх мөрөө ашиглана. Анхны алдаатай мөрийн дугаарыг бичээрэй.{tb(0)}", f"In the figure, $k \\parallel m$. Suvd found the angles as follows. Each row uses the row before it. Write the number of the first row with a mistake.{tb(1)}",
             n(bad), wr, (f"{an(pv)} ба {an(a)} хоёрын хосыг зөв нэрлэсэн боловч ийм өнцгүүд тэнцүү биш, нийлээд $180^\\circ$. $\\angle {a} = 180^\\circ - {v}^\\circ = {right}^\\circ$ байх ёстой.", f"The pair {an(pv)}, {an(a)} is named correctly, but such angles are not equal. They add up to $180^\\circ$, so $\\angle {a} = 180^\\circ - {v}^\\circ = {right}^\\circ$."),
             ("Мөр бүрд: нэрлэсэн хос өнцөг тэнцүү байдаг уу, нийлээд $180^\\circ$ болдог уу?", "For each row: are angles of the named pair equal, or do they add up to $180^\\circ$?"), [f"Eq({v} + {right}, 180)", f"Ne({v}, {right})"], fig=eight(v2))


@G.kind("explain", 3, [(65, 0, (3, 1, 4, 2)), (72, 1, (2, 4, 1, 3)), (58, 2, (4, 2, 3, 1))])
def _(g, mode, place):
    """place[i] = the printed number of the i-th step of the right order."""
    corr = mode == 1
    q1, q3 = ("ur", "ll", "ll")[mode], "ur" if corr else "ul"
    g3 = g if corr else 180 - g
    steps = [("$k \\parallel m$ тул $\\angle 1 = \\angle 2$.", "$k \\parallel m$, so $\\angle 1 = \\angle 2$."),
             (f"$\\angle 1 = {g}^\\circ$ тул $\\angle 2 = {g}^\\circ$.", f"$\\angle 1 = {g}^\\circ$, so $\\angle 2 = {g}^\\circ$."),
             tuple(f"$\\angle 2 = {g}^\\circ$, $\\angle 3 = {g3}^\\circ${j} $\\angle 2 {'=' if corr else '+'} \\angle 3{'' if corr else ' = 180^' + chr(92) + 'circ'}$." for j in (" тул", ", so")),
             ("Харгалзах өнцгүүд тэнцүү тул $p \\parallel q$.", "The corresponding angles are equal, so $p \\parallel q$.") if corr else ("Нэг талын дотоод өнцгүүд нийлээд $180^\\circ$ тул $p \\parallel q$.", "The same-side interior angles add up to $180^\\circ$, so $p \\parallel q$.")]

    def tb(k):
        return table(("№" if k == 0 else "No.", ("Алхам", "Step")[k]), [(str(i), steps[place.index(i)][k]) for i in (1, 2, 3, 4)])

    def perm(*ix):
        return "$" + "".join(str(place[i]) for i in ix) + "$"
    ans = perm(0, 1, 2, 3)
    f = Fg(210)
    h = 3.8
    top = [(0, h), (4.6, h)]
    bot = [(x - h * cot(g), 0) for x, _ in top]
    lo, hi = bot[0][0] - 2.2, top[1][0] + 2.4
    f.line((lo, h), (hi, h), "k"), f.line((lo, 0), (hi, 0), "m")
    for b, t, s in zip(bot, top, "pq"):
        f.line(pol(b, -1.6, g), pol(t, 1.6, g), s)
    ends = {"ur": (0, g), "ul": (g, 180), "ll": (180, 180 + g), "lr": (180 + g, 360)}
    f.num(top[0], *ends[q1], "1"), f.num(bot[0], *ends["ur"], "2"), f.num(bot[1], *ends[q3], "3")
    pr = REL["corr"] if q1 == "ur" else REL["ai"]
    return P(f"Зурагт $k \\parallel m$, $\\angle 1 = {g}^\\circ$, $\\angle 3 = {g3}^\\circ$. $p \\parallel q$ гэсэн баталгааны алхмууд холилджээ. Алхмуудын дугаарыг зөв дарааллаар нь залгаж, дөрвөн оронтой тоо болгон бичээрэй.{tb(0)}",
             f"In the figure, $k \\parallel m$, $\\angle 1 = {g}^\\circ$ and $\\angle 3 = {g3}^\\circ$. The steps of a proof that $p \\parallel q$ are mixed up. Write the step numbers in the right order as one four-digit number.{tb(1)}",
             ans, [(perm(1, 0, 2, 3), "order", ("$\\angle 2$-ын хэмжээг хэлэхээс өмнө $\\angle 1 = \\angle 2$ гэдэг хэрэгтэй.", "The equality $\\angle 1 = \\angle 2$ is needed before the size of $\\angle 2$ can be stated.")), (perm(0, 2, 1, 3), "order", ("$\\angle 2$ ба $\\angle 3$-ыг холбохоос өмнө $\\angle 2$-ын хэмжээ хэрэгтэй.", "The size of $\\angle 2$ is needed before $\\angle 2$ and $\\angle 3$ can be linked.")), (perm(3, 0, 1, 2), "order", ("$p \\parallel q$ нь дүгнэлт тул хамгийн сүүлд бичнэ.", "$p \\parallel q$ is the conclusion, so it comes last."))],
             (f"$\\angle 1$, $\\angle 2$ нь {pr[0]} өнцөг тул тэнцүү, эндээс $\\angle 2 = {g}^\\circ$. Үүнийг $\\angle 3 = {g3}^\\circ$ гэдэгтэй холбоод $p \\parallel q$ гэж дүгнэнэ. Дараалал: {ans}.", f"$\\angle 1$ and $\\angle 2$ are {pr[1]} angles, so they are equal and $\\angle 2 = {g}^\\circ$. Together with $\\angle 3 = {g3}^\\circ$ this gives $p \\parallel q$. The order is {ans}."),
             ("Алхам бүр өмнөхөө ашиглана. Өгөгдсөн зүйлээс шууд гарах алхам аль нь вэ?", "Each step uses the one before it. Look for the step that follows directly from what is given."),
             [f"Eq({g} - {g3}, 0)" if corr else f"Eq({g} + {g3}, 180)", f"Eq({place[0]}*1000 + {place[1]}*100 + {place[2]}*10 + {place[3]}, {ans.strip('$')})"], fig=f.out())


ST = {1: (True, "Хоёр шулуун параллель бол харгалзах өнцгүүд тэнцүү.", "If two lines are parallel, corresponding angles are equal."),
      2: (False, "Хоёр өнцөг босоо өнцөг бол тэнцүү.", "If two angles are vertical, they are equal."),
      3: (False, "Хоёр өнцөг хамар өнцөг бол нийлбэр нь $180^\\circ$.", "If two angles form a linear pair, their sum is $180^\\circ$."),
      4: (True, "Нэг талын дотоод өнцгүүдийн нийлбэр $180^\\circ$ бол шулуунууд параллель.", "If same-side interior angles add up to $180^\\circ$, the lines are parallel."),
      5: (True, "Огтлолцсон хоёр шулуун перпендикуляр бол дөрвөн тэгш өнцөг үүсгэнэ.", "If two crossing lines are perpendicular, they form four right angles."),
      6: (False, "$k \\perp t$ ба $m \\perp t$ бол $k \\parallel m$.", "If $k \\perp t$ and $m \\perp t$, then $k \\parallel m$.")}
CV = {2: ("тэнцүү хоёр өнцөг босоо байх албагүй", "two equal angles need not be vertical"), 3: ("нийлээд $180^\\circ$ болох хоёр өнцөг хамар байх албагүй", "two angles that add up to $180^\\circ$ need not form a linear pair"), 6: ("параллель хоёр шулууныг $t$ налуу огтолж болно", "$t$ may cross two parallel lines at a slant")}


@G.kind("compare", 3, [((1, 2, 4, 3),), ((2, 5, 3, 6),), ((4, 6, 1, 5),)])
def _(ks):
    tr = [f"${i}$" for i, k in enumerate(ks, 1) if ST[k][0]]
    c = len(tr)

    def tb(j):
        return table(("№" if j == 0 else "No.", ("Өгүүлбэр", "Statement")[j]), [(str(i), ST[k][j + 1]) for i, k in enumerate(ks, 1)])
    no = [". ".join((f"Дугаар ${i}$: " if j == 0 else f"Number ${i}$: ") + CV[k][j] for i, k in enumerate(ks, 1) if not ST[k][0]) for j in (0, 1)]
    wr = {1: (2, 4, 0), 2: (1, 3, 4), 3: (2, 4, 1)}[c]
    fb = {4: ("converse-assumed", ("Үнэн өгүүлбэрийн урвуу худал байж болно.", "The converse of a true statement can be false.")), 0: ("converse-denied", ("Параллель шулууны теоремуудын урвууг санаарай.", "Remember the converses of the theorems about parallel lines."))}
    more = ("miscounted", ("Урвуу өгүүлбэр бүрд эсрэг жишээ хайгаарай.", "Look for a counterexample to each converse."))
    less = ("miscounted", ("Урвуу нь үнэн өгүүлбэрийн заримыг орхижээ.", "Some statements with a true converse were missed."))
    return P(f"Нэг хавтгай дээрх шулуунуудын тухай доорх өгүүлбэрүүд бүгд үнэн. Тэдгээрийн хэдийнх нь урвуу өгүүлбэр мөн үнэн бэ?{tb(0)}", f"All the statements below, about lines in one plane, are true. For how many of them is the converse also true?{tb(1)}",
             n(c), [(n(k), *(fb.get(k) or (more if k > c else less))) for k in wr],
             (f"Урвуу нь үнэн: дугаар {', '.join(tr)}. Бусдынх нь урвуу худал. {no[0]}. Хариу ${c}$.", f"The converse is true for number {', '.join(tr)}. For the rest it is false. {no[1]}. The answer is ${c}$."),
             ("«бол» гэсэн үгийн өмнөх ба дараах хэсгийн байрыг сольж уншаарай.", "Swap the “if” part and the part after it."), [f"Eq({' + '.join(str(int(ST[k][0])) for k in ks)}, {c})"])


# ================================================================= H
H = Part("H", 3, ("Загварчлал ба олон алхамт бодлого", "Models and longer problems"),
         ("Параллель шулуунуудаа олоод, өнцгийг алхам алхмаар зөөгөөрэй.", "Find the parallel lines and move the angle step by step."),
         ("Параллель шулуунтай бодит ба олон алхамт бодлого бодох.", "Solve real and multi-step problems with parallel lines."),
         ("Параллель шулуунуудыг нэрлэж, огтлогчийг олно. Өнцгийг нэг шулуунаас нөгөө рүү зөөж, биссектрис, тэгш өнцөг, дэлгэсэн өнцгийг ашиглана.",
          "Name the parallel lines and find the transversal. Move angles from one line to the other and use bisectors, right angles and straight angles."))


@H.kind("figure", 2, [(124, 0), (110, 0), (33, 1)])
def _(g, rev):
    c, h = (180 - 2 * g, Q(g)) if rev else (g, Q(180 - g, 2))
    y = 4.4
    A_ = pol((0, 0), y / sin(radians(c)), c)
    E_ = (A_[0] + y * cot(float(h)), 0)
    f = Fg(200)
    for s, z in zip("ACEBD", (A_, (0, 0), E_, (E_[0], y), (E_[0] + 2.2, 0))):
        f.pt(z, s)
    f.seg("A", "B", arrows=1), f.seg("C", "E"), f.seg("E", "D", arrows=1), f.seg("A", "C"), f.seg("A", "E")
    f.ang("A", "B", "E", None, h), f.ang("A", "E", "C", None, h)
    if rev:
        f.ang("E", "A", "C", f"{g}°", g)
        ask, ans, giv = "ACD", c, f"\\angle AEC = {g}^\\circ"
        why = (f"$\\angle BAE = \\angle AEC = {g}^\\circ$ (дотоод солбисон). $AE$ биссектрис тул $\\angle BAC = 2 \\cdot {g} = {2*g}$ градус. Нэг талын дотоод өнцгөөр $\\angle ACD = 180 - {2*g} = {c}$ градус.", f"$\\angle BAE = \\angle AEC = {g}^\\circ$ (alternate interior). $AE$ is a bisector, so $\\angle BAC = 2 \\cdot {g} = {2*g}$ degrees. By same-side interior angles $\\angle ACD = 180 - {2*g} = {c}$ degrees.")
        wr = [(2 * g, "stopped-early", ("Энэ нь $\\angle BAC$.", "That is $\\angle BAC$.")), (180 - g, "bisector-forgotten", ("Биссектрисийг ашиглаагүй байна.", "The bisector was not used.")), (g, "assumed-equal", ("Энэ нь $\\angle CAE$-ийн хэмжээ.", "That is the size of $\\angle CAE$."))]
        hint = ("$\\angle BAE$-ийг эхлээд олоорой.", "Find $\\angle BAE$ first.")
    else:
        f.ang("C", "A", "D", f"{c}°", c)
        ask, ans, giv = "AEC", h, f"\\angle ACD = {c}^\\circ"
        why = (f"$AB \\parallel CD$ тул $\\angle BAC = 180 - {c} = {180-c}$ градус. Биссектрис түүнийг хагаслана: $\\angle BAE = {rat(h)}^\\circ$. $\\angle AEC$ ба $\\angle BAE$ дотоод солбисон өнцөг тул $\\angle AEC = {rat(h)}^\\circ$.", f"$AB \\parallel CD$, so $\\angle BAC = 180 - {c} = {180-c}$ degrees. The bisector halves it: $\\angle BAE = {rat(h)}^\\circ$. $\\angle AEC$ and $\\angle BAE$ are alternate interior angles, so $\\angle AEC = {rat(h)}^\\circ$.")
        wr = [(180 - c, "bisector-forgotten", ("Энэ нь бүтэн $\\angle BAC$. Биссектрисийг ашиглаагүй байна.", "That is the whole of $\\angle BAC$. The bisector was not used.")), (Q(c, 2), "wrong-angle-halved", ("Биссектрис $\\angle ACD$-г биш, $\\angle BAC$-г хагаслана.", "The bisector halves $\\angle BAC$, not $\\angle ACD$.")), (180 - h, "supplement", ("Энэ нь $\\angle AED$.", "That is $\\angle AED$."))]
        hint = ("$\\angle BAC$ ба $\\angle ACD$ ямар хос вэ?", "What pair are $\\angle BAC$ and $\\angle ACD$?")
    return P(f"Зурагт $AB \\parallel CD$, $AE$ нь $\\angle BAC$-ийн биссектрис, $E$ цэг $CD$ дээр байна. ${giv}$ бол $\\angle {ask}$ хэдэн градус вэ?", f"In the figure, $AB \\parallel CD$, $AE$ is the bisector of $\\angle BAC$, and $E$ lies on $CD$. If ${giv}$, how many degrees is $\\angle {ask}$?",
             dg(ans), [(dg(q), t, w) for q, t, w in wr], why, hint, [f"Eq((180 - {c})/2, {S(h)})"], fig=f.out())


@H.kind("figure", 2, [(28, 0), (34, 0), (25, 1)])
def _(a, rev):
    w = 7.6
    h = w * tan(radians(a))
    f = Fg(215)
    for s, q in zip("ABCDEF", ((0, h), (0, 0), (w, 0), (w, h), (h * cot(2 * a), h), pol((0, 0), w, 2 * a))):
        f.pt(q, s)
    assert abs(size(f.p["F"], f.p["B"], f.p["D"]) - 90) < 1e-6  # the corner C stays a right angle
    for u, v in ("AB", "AD", "BD", "BF", "FD"):
        f.seg(u, v)
    f.seg("B", "C", dashed=True), f.seg("C", "D", dashed=True)
    big, small = f"\\angle AEB = {2*a}^\\circ", f"\\angle DBC = {a}^\\circ"
    if rev:
        f.ang("E", "A", "B", f"{2*a}°", 2 * a), f.ang("B", "C", "D", "x°", a)
        given, ask, ans = big, "DBC", a
        why = (f"$AD \\parallel BC$ тул $\\angle EBC = \\angle AEB = {2*a}^\\circ$ (дотоод солбисон). Нугалсан тул $\\angle EBD = \\angle DBC$. Иймд $\\angle DBC = {2*a} \\div 2 = {a}$ градус.", f"$AD \\parallel BC$ gives $\\angle EBC = \\angle AEB = {2*a}^\\circ$ (alternate interior). Folding makes $\\angle EBD = \\angle DBC$. So $\\angle DBC = {2*a} \\div 2 = {a}$ degrees.")
        wr = [(2 * a, "fold-forgotten", ("Энэ нь $\\angle EBC$. Нугалаас түүнийг хагаслана.", "That is $\\angle EBC$. The fold halves it.")), (90 - 2 * a, "other-angle", ("Энэ нь $\\angle ABE$.", "That is $\\angle ABE$.")), (90 - a, "other-angle", ("Энэ нь $\\angle ABD$.", "That is $\\angle ABD$."))]
    else:
        f.ang("B", "C", "D", f"{a}°", a), f.ang("E", "A", "B", "x°", 2 * a)
        given, ask, ans = small, "AEB", 2 * a
        why = (f"Нугалсан тул $\\angle DBF = \\angle DBC = {a}^\\circ$, эндээс $\\angle EBC = {2*a}^\\circ$. $AD \\parallel BC$ тул дотоод солбисон өнцөг $\\angle AEB = {2*a}^\\circ$.", f"Folding gives $\\angle DBF = \\angle DBC = {a}^\\circ$, so $\\angle EBC = {2*a}^\\circ$. Since $AD \\parallel BC$, the alternate interior angle $\\angle AEB = {2*a}^\\circ$.")
        wr = [(a, "fold-forgotten", ("$B$ дээр энэ өнцөг нугалаасын хоёр талд, хоёр удаа гарна.", "At $B$ this angle appears twice, on both sides of the fold.")), (90 - 2 * a, "other-angle", ("Энэ нь $\\angle ABE$.", "That is $\\angle ABE$.")), (180 - 2 * a, "supplement", ("Энэ нь $\\angle DEB$.", "That is $\\angle DEB$."))]
    return P(f"Тэгш өнцөгт $ABCD$ цаасыг $BD$ диагоналиар нь нугалахад $C$ орой $F$ цэгт очиж, $BF$ нь $AD$ талыг $E$ цэгт огтолжээ (зураг). ${given}$ бол $\\angle {ask}$ хэдэн градус вэ?", f"A rectangular sheet $ABCD$ is folded along the diagonal $BD$. Corner $C$ lands at $F$, and $BF$ crosses side $AD$ at $E$ (see the figure). If ${given}$, how many degrees is $\\angle {ask}$?",
             dg(ans), [(dg(q), t, g) for q, t, g in wr], why, ("Нугалаасын хоёр талд тэнцүү өнцөг үүснэ. Мөн $AD \\parallel BC$.", "The angles on both sides of the fold are equal. Also $AD \\parallel BC$."), [f"Eq({2*a}/2, {a})" if rev else f"Eq({a} + {a}, {2*a})"], fig=f.out())


@H.kind("modelling", 2, [((("R", 70),), 1), ((("R", 40), ("L", 75)), 0), ((("L", 55), ("R", 120)), 1)])
def _(ts, opp):
    head = sum(d if s == "R" else -d for s, d in ts)
    v = (180 * opp - head) % 360
    assert 0 < v < 180
    w = {"R": ("баруун", "right"), "L": ("зүүн", "left")}
    mn = ", дараа нь ".join(f"{w[s][0]} тийш ${d}^\\circ$" for s, d in ts)
    en = ", then ".join(f"${d}^\\circ$ to the {w[s][1]}" for s, d in ts)
    net, ns = abs(head), "R" if head > 0 else "L"
    goal = ("яг эсрэг зүг рүү", "in exactly the opposite direction to the start") if opp else ("мөн анхны зүг рүүгээ", "in the same direction as at the start")
    last = (f"Эсрэг чиглэл болоход нийт $180^\\circ$ эргэх тул $180^\\circ - {net}^\\circ = {v}^\\circ$ дутуу байна.", f"The opposite direction is a turn of $180^\\circ$, so $180^\\circ - {net}^\\circ = {v}^\\circ$ is missing.") if opp else (f"Анхны чиглэлдээ орохын тулд баруун тийш ${v}^\\circ$ эргэнэ.", f"To get back to the first direction it turns ${v}^\\circ$ to the right.")
    tot = sum(d for _, d in ts)
    wr = [(net, "stopped-early", ("Энэ хэмжээгээр эргэвэл робот яг эсрэг чиглэлд орохгүй.", "With this turn the robot does not end up in the opposite direction."))] if opp else [(180 - v, "opposite-assumed", ("Чиглэл эсрэг биш, анхныхтай ижил байх ёстой.", "The direction has to be the same as at the start, not opposite."))]
    if len(ts) > 1:
        wr.append((tot if tot != v else 180, "turns-added", ("Баруун, зүүн эргэлтийг нэмэхгүй, хасна.", "A right turn and a left turn are subtracted, not added.")))
        wr.append((180 - ts[-1][1] if opp else ts[-1][1], "last-turn-only", ("Зөвхөн сүүлийн эргэлтийг авчээ.", "Only the last turn was used.")))
    else:
        wr.append((360 - tot, "wrong-way", ("Энэ эргэлт роботыг анхны чиглэлд нь буцаана.", "This turn brings the robot back to its first direction.")))
        wr.append((90, "right-angle-used", ("Эхний эргэлт $90^\\circ$ биш байсан.", "The first turn was not $90^\\circ$.")))
    return P(f"Тоос сорогч робот шулуун явж байгаад {mn} эргэв. Эхний замтайгаа параллель, {goal[0]} явахын тулд робот одоо баруун тийш хэдэн градус эргэх вэ? Хариу $180^\\circ$-аас бага.",
             f"A robot vacuum cleaner drives straight and then turns {en}. By how many degrees must it now turn to the right to drive parallel to the first part of its path, {goal[1]}? The answer is less than $180^\\circ$.",
             dg(v), [(dg(q), t, g) for q, t, g in wr], (f"Робот анхны чиглэлээсээ нийт {w[ns][0]} тийш ${net}^\\circ$ эргэсэн байна. {last[0]}", f"Altogether the robot has turned ${net}^\\circ$ to the {w[ns][1]} from its first direction. {last[1]}"),
             ("Эргэлтийн цэг бүр дээр анхны чиглэлтэй параллель шугам татаж үзээрэй.", "At each turning point draw a line parallel to the first direction."), [f"Eq(Mod({head} + {v}, 360), {180 * opp})"])


@H.kind("modelling", 3, [(50, 110), (35, 100), (70, 190)])
def _(p, q):
    v, rest = p + 180 - q, 180 - p
    A_ = (0, 0)
    B_ = pol(A_, 4.8, 90 - p)
    figs = []
    for N in ("Х", "N"):
        f = Fg(225)
        for s, z in zip("ABC", (A_, B_, pol(B_, 4.2, 90 - q))):
            f.pt(z, s)
        nn = {}
        for s in "AB":
            z = f.p[s]
            nn[s] = f.pt((z[0], z[1] + 3))
            f.seg(s, nn[s], arrows=1), f.text((z[0], z[1] + 3.5), N)
        f.seg("A", "B"), f.seg("B", "C")
        f.ang("A", nn["A"], "B", f"{p}°", p)
        if q < 180:
            f.ang("B", nn["B"], "C", f"{q}°", q)
        assert abs(size(B_, A_, f.p["C"]) - v) < 1e-6
        figs.append(f.out())
    if q < 180:
        w = (f"$B$ цэгийг тойрсон гурван өнцгийн нийлбэр $360^\\circ$: $\\angle ABC = 360 - {rest} - {q} = {v}$ градус.", f"The three angles around $B$ add up to $360^\\circ$: $\\angle ABC = 360 - {rest} - {q} = {v}$ degrees.")
        wr = [(q - p, "bearings-subtracted", ("Азимутын зөрүү нь $B$ дээр хэдэн градус эргэснийг заана. $\\angle ABC$ нь $BA$, $BC$ хоёрын хоорондох өнцөг.", "The difference of the bearings is the turn at $B$. $\\angle ABC$ is between $BA$ and $BC$."))]
    else:
        w = (f"$BC$ нь хойд зүгээс цагийн зүүний эсрэг $360 - {q} = {360-q}$ градус тул $\\angle ABC = {360-q} - {rest} = {v}$ градус.", f"Measured anticlockwise from north, $BC$ is at $360 - {q} = {360-q}$ degrees, so $\\angle ABC = {360-q} - {rest} = {v}$ degrees.")
        wr = [(q - p, "bearings-subtracted", ("Азимутын зөрүү нь $B$ дээр хэдэн градус эргэснийг заана. $\\angle ABC$ нь $BA$, $BC$ хоёрын хоорондох өнцөг.", "The difference of the bearings is the turn at $B$. $\\angle ABC$ is between $BA$ and $BC$."))]
    wr += [(rest, "stopped-early", ("Энэ нь $B$ дээр хойд зүг ба $BA$-ийн хоорондох өнцөг.", "That is the angle at $B$ between north and $BA$.")), (90, "right-angle-used", NO_RIGHT)]
    return P(f"Азимут гэдэг нь хойд зүгээс цагийн зүүний дагуу хэмжсэн өнцөг. Аялагч $A$ цэгээс ${p}^\\circ$ азимутаар явж $B$ цэгт, тэндээсээ ${q}^\\circ$ азимутаар явж $C$ цэгт хүрчээ (зураг). $\\angle ABC$ хэдэн градус вэ?",
             f"A bearing is an angle measured clockwise from north. A hiker walks from $A$ on a bearing of ${p}^\\circ$ to $B$, and from there on a bearing of ${q}^\\circ$ to $C$ (see the figure). How many degrees is $\\angle ABC$?",
             dg(v), [(dg(x), t, g) for x, t, g in wr], (f"Хойд зүгийн шугамууд параллель тул $B$ дээр хойд зүг ба $BA$-ийн хоорондох өнцөг $180 - {p} = {rest}$ градус (нэг талын дотоод). " + w[0], f"The north lines are parallel, so at $B$ the angle between north and $BA$ is $180 - {p} = {rest}$ degrees (same-side interior). " + w[1]),
             ("Эхлээд $B$ цэг дээр хойд зүг ба $BA$-ийн хоорондох өнцгийг олоорой.", "First find the angle at $B$ between north and $BA$."), [f"Eq({p} + 180 - {q}, {v})"], fig=tuple(figs))


@H.kind("figure", 3, [((2, 10), (3, -5), (1, 25), 25), ((3, 0), (2, 15), (4, -15), 20), ((1, 30), (5, -34), (3, 4), 20)])
def _(a, b, c, x):
    va, vb, vc = (t[0] * x + t[1] for t in (a, b, c))
    assert va + vb + vc == 180
    h = 5.0
    f = Fg(220)
    A_, B_ = (-h * cot(va), 0), (h * cot(vb), 0)
    lo, hi = A_[0] - 1.8, B_[0] + 2.2
    f.line((lo, h), (hi, h), "k", arrows=1), f.line((lo, 0), (hi, 0), "m", arrows=1)
    for s, z in zip("ABC", (A_, B_, (0, h))):
        f.pt(z, s)
    f.seg("A", "C"), f.seg("B", "C")
    f.ang("A", "B", "C", lb(*a), va), f.ang("B", "A", "C", lb(*b), vb), f.ang("C", "A", "B", lb(*c), vc)
    tot = (a[0] + b[0] + c[0], a[1] + b[1] + c[1])
    return P("Зурагт $k \\parallel m$, $C$ цэг $k$ дээр, $A$, $B$ цэг $m$ дээр байна. $x$-ийг олоорой.", "In the figure, $k \\parallel m$, $C$ is on $k$, and $A$ and $B$ are on $m$. Find $x$.",
             n(x), [(n(Q(360 - tot[1], tot[0])), "full-turn", ("$C$ дээр $k$-ийн доод талд бүтэн эргэлт биш, дэлгэсэн өнцөг байна.", "Below $k$ at $C$ there is a straight angle, not a full turn.")), (n(vc), "x-not-angle", ("Энэ нь $\\angle ACB$-ийн хэмжээ.", "That is the size of $\\angle ACB$.")), (n(va), "x-not-angle", ("Энэ нь $A$ дээрх өнцгийн хэмжээ.", "That is the size of the angle at $A$."))],
             (f"$A$, $B$ дээрх өнцгүүдийг дотоод солбисон өнцгөөр $C$ цэг рүү зөөнө. $C$ дээр $k$-ийн доор гурван өнцөг дэлгэсэн өнцөг үүсгэнэ: $({ex(*a)}) + ({ex(*c)}) + ({ex(*b)}) = 180$. Эндээс ${ex(*tot)} = 180$, $x = {x}$.",
              f"By alternate interior angles, move the angles at $A$ and $B$ to $C$. Below $k$ the three angles at $C$ make a straight angle: $({ex(*a)}) + ({ex(*c)}) + ({ex(*b)}) = 180$. So ${ex(*tot)} = 180$ and $x = {x}$."),
             ("$A$ дээрх өнцөгтэй тэнцүү өнцгийг $C$ цэг дээр олоорой.", "Find the angle at $C$ that equals the angle at $A$."), [f"Eq(solve({tot[0]}*x + ({tot[1]}) - 180, x)[0], {x})"], fig=f.out())


@H.kind("modelling", 3, [(0, Q("7.2"), 5000), (1, Q("4.5"), 500), (2, Q("2.7"), 40000)])
def _(mode, a, d):
    ds, th, R_ = str(float(a)), 24, 5.0
    f = Fg(235)
    f.pt((0, 0), "O"), f.pt((0, R_), "S"), f.pt(pol((0, 0), R_, 90 - th), "A")
    f.o.append({"kind": "arc", "at": "O", "r": R_, "start": 90 - th - 26, "end": 114})
    tS, tA = f.pt((0, R_ + 1.7)), f.pt(pol((0, 0), R_ + 1.9, 90 - th))
    f.seg("O", "S", dashed=True), f.seg("O", "A", dashed=True), f.seg("S", tS), f.seg("A", tA)
    x, y = f.p[tA]
    f.seg(f.pt((0, R_ + 3.4)), tS, arrows=1)
    r3 = f.pt((x, y - 1.55))
    f.seg(f.pt((x, R_ + 3.4)), tA, arrows=1), f.seg(tA, r3)
    f.ang(tA, "A", r3, f"{ds}°", th, side=-35)

    def sep(z):
        z = int(z)
        return f"{z:,}".replace(",", "\\,") if z >= 10000 else str(z)
    n_ = 360 / a
    assert n_.q == 1 or mode == 2
    ns = (" (Зураг масштабгүй.)", " (Not to scale.)")
    post = (f"$S$ цэгт нар яг орой дээр байх үед $A$ цэг дээрх босоо шон нарны туяатай ${ds}^\\circ$ өнцөг үүсгэнэ. Нарны туяаг параллель гэж үзнэ.", f"When the Sun is exactly overhead at $S$, a vertical post at $A$ makes an angle of ${ds}^\\circ$ with the Sun’s rays. The rays are taken to be parallel.")
    half = ("half-turn", ("Бүтэн эргэлт $180^\\circ$ биш, $360^\\circ$.", "A full turn is $360^\\circ$, not $180^\\circ$."))
    par_ = (f"Туяанууд параллель тул $\\angle SOA$ нь $A$ дээрх шон ба туяаны хоорондох өнцөгтэй тэнцүү (дотоод солбисон): ${ds}^\\circ$.", f"The rays are parallel, so $\\angle SOA$ equals the angle between the post and the ray (alternate interior): ${ds}^\\circ$.")
    if mode < 2:
        v = int(n_ * d)
        u = ("стади", "stadia") if mode == 0 else ("км", "km")
        intro = ("Эртний Грекийн эрдэмтэн Эратосфен Дэлхийн тойргийн уртыг ингэж тооцжээ.", "This is how the ancient Greek scholar Eratosthenes worked out the distance around the Earth.") if mode == 0 else ("Дэлхийн нэг меридиан дээрх $S$, $A$ хоёр цэгийг авч үзье.", "Take two points $S$ and $A$ on one meridian of the Earth.")
        st = tuple(f"{intro[k]} {post[k]} " + (f"$S$, $A$ хоёрын хоорондох зай нумын дагуу ${d}$ {u[0]} бол тойргийн бүтэн урт хэдэн {u[0]} вэ?", f"The distance from $S$ to $A$ along the arc is ${d}$ {u[1]}. How many {u[1]} is it all the way around?")[k] + ns[k] for k in (0, 1))
        ans = f"${sep(v)}$"
        wr = [(f"${sep(v // 2)}$", *half), (f"${sep(d * 360)}$", "angle-unused", (f"Энэ зай $1^\\circ$ биш, ${ds}^\\circ$ өнцөгт харгалзана.", f"This distance belongs to an angle of ${ds}^\\circ$, not $1^\\circ$.")), (f"${sep(n_)}$", "stopped-early", ("Энэ нь ийм нум тойрогт хэдэн удаа багтахыг заана.", "That is how many such arcs fit into the circle."))]
        why = (f"{par_[0]} Ийм нум бүтэн тойрогт $360 \\div {ds} = {rat(n_)}$ удаа багтана. Урт нь ${rat(n_)} \\cdot {d} = {sep(v)}$ {u[0]}.", f"{par_[1]} Such an arc fits $360 \\div {ds} = {rat(n_)}$ times into the circle. The length is ${rat(n_)} \\cdot {d} = {sep(v)}$ {u[1]}.")
        chk = f"Eq(360/{S(a)}*{d}, {v})"
    else:
        v = int(d / n_)
        st = tuple((f"Дэлхийн меридианы бүтэн тойргийн уртыг ${sep(d)}$ км гэж авъя. ", f"Take the distance around the Earth along a meridian circle to be ${sep(d)}$ km. ")[k] + post[k] + (" $A$, $S$ нэг меридиан дээр байна. Тэдний хоорондох зай нумын дагуу хэдэн км вэ?", " $A$ and $S$ are on the same meridian. How many km apart are they along the arc?")[k] + ns[k] for k in (0, 1))
        ans = n(v)
        wr = [(n(2 * v), *half), (n(10 * v), "decimal-place", ("Аравтын бутархайн цэгийн байрыг алджээ.", "The decimal point is in the wrong place.")), (f"${sep(d // 360)}$", "angle-unused", (f"Энэ нь ойролцоогоор $1^\\circ$ өнцөгт харгалзах зай. Энд ${ds}^\\circ$ байна.", f"That is roughly the distance for $1^\\circ$. Here the angle is ${ds}^\\circ$."))]
        why = (f"{par_[0]} Зай нь ${sep(d)} \\cdot {ds} \\div 360 = {v}$ км.", f"{par_[1]} The distance is ${sep(d)} \\cdot {ds} \\div 360 = {v}$ km.")
        chk = f"Eq({d}*{S(a)}/360, {v})"
    return P(*st, ans, wr, why, ("$O$ нь Дэлхийн төв. Туяанууд параллель, $OA$ нь огтлогч. $\\angle SOA$ хэд вэ?", "$O$ is the centre of the Earth. The rays are parallel and $OA$ is a transversal. What is $\\angle SOA$?"), [chk], fig=f.out())


# ================================================================= Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Илүү гүн бодох бодлогууд.", "Problems that need a longer look."),
         ("Параллель шулууны санааг шинэ нөхцөлд хэрэглэх.", "Use the ideas of parallel lines in a new setting."),
         ("Жижиг тохиолдлоос эхэлж, туслах параллель шулуун татаж, ерөнхий дүрмийг олоорой.", "Start with a small case, draw helping parallels and find the general rule."))


@X.kind("multi-step", 4, [(0, 104, 62), (1, 108, 57), (2, 100, 118)])
def _(mode, e, a):
    """AB || CD with B and D on the right; E bulges to the right (0, 1) or to the left (2)."""
    c = e - a if mode < 2 else 360 - e - a
    part = Q(1, 3) if mode == 1 else Q(1, 2)
    y, h1 = 6.0, 2.9
    A_ = (0, y)
    E_ = pol(A_, h1 / sin(radians(a)), -a)
    C_ = (E_[0] - (y - h1) * cot(c), 0)
    F0 = meet(A_, -float(part) * a, C_, float(part) * c)
    ans = Q(e) * part if mode < 2 else Q(360 - e, 2)
    assert abs(size(F0, A_, C_) - float(ans)) < 1e-6 and abs(size(E_, A_, C_) - e) < 1e-6
    f = Fg(240)
    hi = max(F0[0], E_[0], 4.2) + (.9 if mode != 1 else 0)
    for s, z in zip("ACEFBD", (A_, C_, E_, F0, (hi, y), (hi, 0))):
        f.pt(z, s)
    f.seg("A", "B", arrows=1), f.seg("C", "D", arrows=1), f.seg("A", "E"), f.seg("C", "E"), f.seg("A", "F"), f.seg("C", "F")
    f.ang("E", "A", "C", f"{e}°", e)
    cond = ("$\\angle BAE = 3 \\cdot \\angle BAF$, $\\angle DCE = 3 \\cdot \\angle DCF$", "$\\angle BAE = 3 \\cdot \\angle BAF$ and $\\angle DCE = 3 \\cdot \\angle DCF$") if mode == 1 else ("$AF$ нь $\\angle BAE$-ийн, $CF$ нь $\\angle DCE$-ийн биссектрис", "$AF$ bisects $\\angle BAE$ and $CF$ bisects $\\angle DCE$")
    sm = "\\angle BAE + \\angle DCE"
    s1 = (f"${sm} = {e}^\\circ$", f"${sm} = {e}^\\circ$") if mode < 2 else (f"нэг талын дотоод өнцгөөр ${sm} = 360^\\circ - {e}^\\circ = {360-e}^\\circ$", f"same-side interior angles give ${sm} = 360^\\circ - {e}^\\circ = {360-e}^\\circ$")
    wr = [(180 - ans, "supplement", SUPPL), (e, "assumed-equal", ("$F$ дээрх өнцөг $E$ дээрхтэй тэнцүү биш.", "The angle at $F$ is not equal to the angle at $E$.")), (Q(180 - e, 2) if mode == 0 else Q(e, 2), "wrong-sum" if mode != 1 else "half-not-third", ("$\\angle BAF$ нь $\\angle BAE$-ийн тал биш, гуравны нэг.", "$\\angle BAF$ is one third of $\\angle BAE$, not half.") if mode == 1 else (f"${sm}$ нийлбэрийг туслах шулуунаар дахин олоорой.", f"Find the sum ${sm}$ again with a helping line."))]
    if mode == 2:
        wr[2] = (360 - e, "stopped-early", (f"Энэ нь ${sm}$ нийлбэр. Биссектрисүүдийг ашиглаагүй байна.", f"That is the sum ${sm}$. The bisectors were not used."))
    return P(f"Зурагт $AB \\parallel CD$, $\\angle AEC = {e}^\\circ$. {cond[0]} бол $\\angle AFC$ хэдэн градус вэ?", f"In the figure, $AB \\parallel CD$ and $\\angle AEC = {e}^\\circ$. If {cond[1]}, how many degrees is $\\angle AFC$?",
             dg(ans), [(dg(q), t, g) for q, t, g in wr],
             (f"$E$ цэгээр параллель шулуун татвал {s1[0]}. $F$ цэгээр параллель шулуун татвал $\\angle AFC = \\angle BAF + \\angle DCF$. Энэ нь эхний нийлбэрийн {'гуравны нэг' if mode == 1 else 'тал'}: ${rat(ans)}^\\circ$.", f"With a parallel line through $E$, {s1[1]}. With a parallel line through $F$, $\\angle AFC = \\angle BAF + \\angle DCF$. This is {'one third' if mode == 1 else 'half'} of the first sum: ${rat(ans)}^\\circ$."),
             ("$E$, $F$ цэг бүрээр $AB$-тэй параллель шулуун татаарай.", "Draw a line parallel to $AB$ through each of $E$ and $F$."), [f"Eq({e if mode < 2 else 360 - e}*{S(part)}, {S(ans)})"], fig=f.out())


@X.kind("multi-step", 4, [(1260, 6), (900, 4), (1620, 8)])
def _(s, k):
    assert (k + 1) * 180 == s
    f = Fg(240)
    q = [(0, 0)]
    for d, L in zip((205, 245, 288, 330), (2.8, 2.6, 2.6, 3.1)):
        q.append(pol(q[-1], L, d))
    hi = max(z[0] for z in q) + 3.6
    e0 = f.line(q[0], (hi, 0), "k", arrows=1)[1]
    e1 = f.line(q[-1], (hi, q[-1][1]), "m", arrows=1)[1]
    for z, i in zip(q, "APQRB"):
        f.pt(z, i)
    ch = [e0, *"APQRB", e1]
    for u, v in zip(ch[1:], ch[2:-1]):
        f.seg(u, v)
    for i in range(1, 6):
        f.ang(ch[i], ch[i - 1], ch[i + 1])
    assert abs(sum(size(f.p[ch[i]], f.p[ch[i - 1]], f.p[ch[i + 1]]) for i in range(1, 6)) - 720) < 1e-6
    return P(f"$k \\parallel m$ цацрагуудын эхлэх цэг $A$, $B$-г хугарсан шугамаар холбожээ. Зурагт $P$, $Q$, $R$ гэсэн $3$ хугарлын цэгтэй тохиолдлыг үзүүлэв. Үүнтэй адил нэг тал руугаа гүдгэр өөр нэг хугарсан шугамын $A$, $B$ ба бүх хугарлын цэг дээр ийм өнцгүүдийг тэмдэглэхэд нийлбэр нь ${s}^\\circ$ гарчээ. Тэр шугам хэдэн хугарлын цэгтэй вэ?",
             f"The starting points $A$ and $B$ of the rays $k \\parallel m$ are joined by a broken line. The figure shows a case with $3$ bends, $P$, $Q$ and $R$. Another broken line of the same kind, also bulging to one side, has its angles marked in the same way at $A$, at $B$ and at every bend. They add up to ${s}^\\circ$. How many bends does it have?",
             n(k), [(n(k + 1), "off-by-one", (f"${s} \\div 180$ нь хугарлын цэгийн тооноос нэгээр их.", f"${s} \\div 180$ is one more than the number of bends.")), (n(k + 3), "ends-counted", ("$A$, $B$ хугарлын цэгт тооцогдохгүй. Нийлбэрийг $180$-д хуваасны дараа юу хийхээ бодоорой.", "$A$ and $B$ are not bends. Think what to do after dividing the sum by $180$.")), (n(k - 1), "off-by-one", ("Нэг хугарлын цэгтэй тохиолдлоор шалгаарай: нийлбэр нь $360^\\circ$.", "Check with one bend: the sum is $360^\\circ$."))],
             (f"Хугарлын цэг бүрээр $k$-тай параллель цацраг татна. Зэргэлдээ хоёр параллель бүрийн хооронд нэг талын дотоод өнцгүүд нийлээд $180^\\circ$. $n$ хугарлын цэгтэй бол ийм хос $n + 1$ байна: $(n + 1) \\cdot 180 = {s}$, $n = {k}$.",
              f"Through each bend draw a ray parallel to $k$. Between every two neighbouring parallels the same-side interior angles add up to $180^\\circ$. With $n$ bends there are $n + 1$ such pairs: $(n + 1) \\cdot 180 = {s}$, so $n = {k}$."),
             ("Нэг хугарлын цэгтэй үед нийлбэр хэд вэ? Хоёр цэгтэй үед?", "What is the sum with one bend? With two?"), [f"Eq(solve((x + 1)*180 - {s}, x)[0], {k})"], fig=f.out())


@X.kind("multi-step", 4, [(3, 50), (4, 60), (5, 72)])
def _(p, N):
    v = sum(((i - 1) // p) % 2 == 0 for i in range(2, N + 1))
    full, r = divmod(N, 2 * p)
    rest = min(r, p)
    return P(f"Нэг хавтгай дээр ялгаатай $a_1, a_2, \\ldots, a_{{{N}}}$ шулуунууд байна. $n$ нь ${p}$-{suffix(p, 'dat')} хуваагддаг бол $a_n \\perp a_{{n+1}}$, хуваагддаггүй бол $a_n \\parallel a_{{n+1}}$. Бусад шулуунуудаас хэд нь $a_1$-тэй параллель вэ?",
             f"Different lines $a_1, a_2, \\ldots, a_{{{N}}}$ lie in one plane. If $n$ is divisible by ${p}$, then $a_n \\perp a_{{n+1}}$; if it is not, then $a_n \\parallel a_{{n+1}}$. How many of the other lines are parallel to $a_1$?",
             n(v), [(n(v + 1), "counted-itself", ("$a_1$ шулууныг өөрийг нь бас тоолжээ.", "The line $a_1$ itself was counted.")), (n(N - v - 1), "other-class", ("Энэ нь $a_1$-д перпендикуляр шулууны тоо.", "That is the number of lines perpendicular to $a_1$.")), (n(p - 1), "stopped-early", ("Хоёр удаа перпендикуляр болоход чиглэл дахин $a_1$-тэй параллель болно.", "After two perpendicular steps the direction is parallel to $a_1$ again."))],
             (f"Дараалсан ${p}$ шулуун бүр хоорондоо параллель бүлэг болно. Бүлэг бүр өмнөхдөө перпендикуляр тул сондгой дугаартай бүлгүүд $a_1$-тэй параллель. Дараалсан ${2*p}$ шулуун бүрд ийм шулуун ${p}$ байна. ${N} = {full} \\cdot {2*p} + {r}$ тул нийт ${full} \\cdot {p} + {rest} = {v+1}$. $a_1$-ийг хасвал ${v}$.",
              f"Every ${p}$ lines in a row form a block of parallel lines. Each block is perpendicular to the one before, so the blocks with odd numbers are parallel to $a_1$. Every ${2*p}$ lines in a row contain ${p}$ such lines. Since ${N} = {full} \\cdot {2*p} + {r}$, there are ${full} \\cdot {p} + {rest} = {v+1}$ in all. Without $a_1$ there are ${v}$."),
             (f"Эхний ${2*p}$ шулууны чиглэлийг бичээд зүй тогтлыг хараарай.", f"Write down the directions of the first ${2*p}$ lines and look for a pattern."), [f"Eq(Sum(Piecewise((1, Eq(Mod(floor((n - 1)/{p}), 2), 0)), (0, True)), (n, 2, {N})).doit(), {v})"])


@X.kind("reverse", 4, [(7, 11, (10, 21)), (8, 13, (3, 16)), (9, 7, (6, 13))])
def _(p, q, sol):
    assert tuple(a for a in range(1, 180) if 180 - p * a > 0 and (180 - p * a) % q == 0) == sol
    a1, a2 = sol
    b1, b2 = (180 - p * a1) // q, (180 - p * a2) // q
    return P(f"Параллель хоёр шулууныг нэг шулуунаар огтлоход үүссэн нэг талын дотоод хоёр өнцөг $({p}a)^\\circ$ ба $({q}b)^\\circ$. $a$, $b$ натурал тоо. $a$-ийн боломжит бүх утгыг олоорой.",
             f"A line crosses two parallel lines. Two same-side interior angles are $({p}a)^\\circ$ and $({q}b)^\\circ$, where $a$ and $b$ are natural numbers. Find all possible values of $a$.",
             pair(a1, a2), [(n(a1), "one-of-two", ("Өөр нэг утга бас бий.", "There is one more value.")), (n(a2), "one-of-two", ("Өөр нэг утга бас бий.", "There is one more value.")), (pair(min(b1, b2), max(b1, b2)), "swapped", ("Энэ нь $b$-ийн утгууд.", "Those are the values of $b$."))],
             (f"${p}a + {q}b = 180$. $a = {a1}$ үед $b = {b1}$. $a$ нь ${q}$ нэгжээр өсөх бүрд $b$ нь ${p}$ нэгжээр буурна: $a = {a2}$, $b = {b2}$. Цаашид $b$ эерэг байхгүй. Өнцгүүд нь ${p*a1}^\\circ$, ${q*b1}^\\circ$ эсвэл ${p*a2}^\\circ$, ${q*b2}^\\circ$.",
              f"${p}a + {q}b = 180$. For $a = {a1}$ we get $b = {b1}$. Each time $a$ grows by ${q}$, $b$ drops by ${p}$: $a = {a2}$, $b = {b2}$. After that $b$ is no longer positive. The angles are ${p*a1}^\\circ$, ${q*b1}^\\circ$ or ${p*a2}^\\circ$, ${q*b2}^\\circ$."),
             (f"$180 - {q}b$ нь ${p}$-{suffix(p, 'dat')} хуваагдах ёстой. $b = 1, 2, 3, \\ldots$ гэж шалгаарай.", f"$180 - {q}b$ must be divisible by ${p}$. Try $b = 1, 2, 3, \\ldots$"), [f"Eq({p}*{a1} + {q}*{b1}, 180)", f"Eq({p}*{a2} + {q}*{b2}, 180)", f"Eq(Sum(Piecewise((1, Eq(Mod(180 - {p}*n, {q}), 0)), (0, True)), (n, 1, {179 // p})).doit(), 2)"])


PARTS = [A, B, C, D, E, F, G, H, X]
