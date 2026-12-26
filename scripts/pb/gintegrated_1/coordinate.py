# -*- coding: utf-8 -*-
"""Integrated Math 1 · Connecting algebra and geometry.

Skill: turn a geometric question into arithmetic on coordinates: lengths by the
distance formula, middles by the midpoint formula, parallel and perpendicular
by slope, a point at a given part of the way, and facts about figures proved
with letters instead of numbers.
What goes wrong: the root is forgotten or a sum of legs is taken for a length,
coordinates are subtracted for a midpoint, only half of the perpendicular rule
is used, 1 : 3 is read as one third, a ratio is started from the wrong end, one
drawing with numbers is taken for a proof of every case.
Can do it: choose the right one of these tools for a figure, a graph, a table
or a story, join it with an equation, an inequality or a sequence, and say why
the result holds for every case.
"""
import math

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, curve, dec, geo_fig, lin, par, plane, polygon, pt, rat, region, seg, table

UNIT, PREFIX = "coordinate-geometry", "im1-cg"
TITLE = ("Алгебр ба геометрийг холбох нь", "Connecting Algebra & Geometry")
BLURB = ("Зай ба дундаж цэг, параллель ба перпендикулярыг налалтаар тогтоох, хэрчмийг харьцаагаар хуваах, координатын баталгаа.",
         "Distance and midpoint, parallel and perpendicular by slope, partitioning a segment, and coordinate proof.")
MASTERY = {
    "skill": ("Геометрийн асуултыг зай, дундаж цэг, налалт, хуваах цэгийн томьёогоор тооцоо болгож, дүрсийн чанарыг координатаар батална.",
              "Turn a geometric question into arithmetic with distance, midpoint, slope and a point part of the way, and prove facts about figures with coordinates."),
    "mistakes": [
        ("Катетуудын нийлбэрийг хэрчмийн урт гэж авах, эсвэл язгуур авахаа мартах.", "Taking the sum of the legs for the length, or forgetting the root."),
        ("Дундаж цэгт координатыг нэмэхийн оронд хасах.", "Subtracting coordinates for a midpoint instead of adding them."),
        ("Перпендикуляр налалтад зөвхөн тэмдгийг солих, эсвэл зөвхөн бутархайг урвуулах.", "Changing only the sign, or only flipping the fraction, for a perpendicular slope."),
        ("$1 : 3$ харьцааг замын гуравны нэг гэж унших.", "Reading the ratio $1 : 3$ as one third of the way."),
        ("Хэрчмийг буруу үзүүрээс нь эхэлж хуваах.", "Starting a ratio from the wrong end of the segment."),
        ("Нэг тоон жишээг бүх тохиолдлын баталгаа гэж үзэх.", "Taking one example with numbers for a proof of every case."),
    ],
    "canDo": ("Зураг, график, хүснэгт, өгүүлбэрт тохирох томьёог олж, түүнийг тэгшитгэл, тэнцэтгэл биш эсвэл дараалалтай хослуулж, дүгнэлт яагаад бүх тохиолдолд үнэнийг тайлбарлана.",
              "Find the right formula for a figure, a graph, a table or a story, join it with an equation, an inequality or a sequence, and say why the result holds in every case."),
}
WHY.update({
    "legs-added": ("Хэвтээ ба босоо зөрүүг шууд нэмжээ. Хэрчим нь гипотенуз тул зөрүүнүүдийн квадратыг нэмж, язгуур авна.", "The horizontal and vertical differences were simply added. The segment is a hypotenuse: add the squares of the differences and take the root."),
    "root-forgotten": ("Квадрат язгуур авахаа мартжээ.", "The square root was forgotten."),
    "only-sign": ("Зөвхөн тэмдгийг сольжээ. Бутархайг бас урвуулна.", "Only the sign was changed. The fraction must be flipped too."),
    "only-flip": ("Зөвхөн бутархайг урвуулжээ. Тэмдгийг бас солино.", "The fraction was only flipped. The sign must change too."),
    "parallel-taken": ("Налалтыг хэвээр авчээ. Тийм шулуун параллель болно.", "The slope was kept. That line is parallel."),
    "ratio-as-fraction": ("Харьцааг бутархай гэж уншжээ. Хэсгийн тоо нь харьцааны хоёр тооны нийлбэр.", "The ratio was read as a fraction. The number of parts is the sum of its two numbers."),
    "wrong-end": ("Нөгөө үзүүрээс нь эхэлж тоолжээ.", "This starts from the other end."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "rounded-down": ("Язгуурыг доош нь бүхэлчилжээ. Тийм урт хүрэлцэхгүй.", "The root was rounded down. That length is not enough."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Try several examples."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def pr(p):
    return f"${pt(*p)}$"


def rt(N):
    """The root of N, simplified, as printed: rt(45) -> 3\\sqrt{5}."""
    a, b = 1, Q(N)
    assert b.q == 1
    b = int(b)
    for i in range(2, int(b ** .5) + 1):
        while b % (i * i) == 0:
            a, b = a * i, b // (i * i)
    return str(a) if b == 1 else ("" if a == 1 else str(a)) + f"\\sqrt{{{b}}}"


def fr(num, N, den):
    """num * root(N) / den, simplified, as printed."""
    r = sp.sqrt(N) * Q(num, den)
    c, w = r.as_coeff_Mul()
    c = Q(c)
    k = sp.Integer(1) if w == 1 else w ** 2
    top = str(c.p) if k == 1 else ("" if c.p == 1 else str(c.p)) + f"\\sqrt{{{k}}}"
    return top if c.q == 1 else F(top, c.q)


def d2(a, b):
    return (Q(a[0]) - b[0]) ** 2 + (Q(a[1]) - b[1]) ** 2


def on(a, b, t):
    return (a[0] + Q(t) * (b[0] - a[0]), a[1] + Q(t) * (b[1] - a[1]))


def Y(m, b):
    return f"$y = {lin(m, b)}$"


def ls(xs):
    return "$" + ",\\ ".join(xs) + "$"


def fp(p, l=None):
    return (float(p[0]), float(p[1]), *([l] if l else []))


def fl(ps):
    return [fp(p) for p in ps]


def slope(a, b):
    return Q(b[1] - a[1], b[0] - a[0])


def root_(p, q):
    """The distance formula with the two differences put in."""
    dx, dy = abs(p[0] - q[0]), abs(p[1] - q[1])
    return f"\\sqrt{{{rat(dx)}^2 + {rat(dy)}^2}}"


def area(ps):
    return abs(sum(Q(a[0]) * b[1] - Q(b[0]) * a[1] for a, b in zip(ps, ps[1:] + ps[:1]))) / 2


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Хоёр цэгийн хоорондох зай", "The distance between two points"),
         ("Хэвтээ ба босоо зөрүү нь катет, хоёр цэгийг холбосон хэрчим нь гипотенуз.", "The horizontal and vertical differences are legs, and the segment is the hypotenuse."),
         ("Зайг координатаар олж, бодит нөхцөлд ашиглах.", "Find a distance from coordinates and use it in a real situation."),
         ("$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$. Хоёр уртыг жиших бол квадратуудыг нь жишихэд хангалттай.", "$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$. To compare two lengths it is enough to compare their squares."))


@A.kind("figure", 1, [((-1, 1), 5, [(2, 5), (3, 5), (-5, -1), (4, 2), (1, -3)]), ((1, -1), 4, [(-2, -4), (5, -1), (3, 2), (0, 3), (-2, 1)]), ((-1, 0), 6, [(3, 4), (4, -4), (-5, 5), (5, 0), (1, -5)])])
def _(T, r, V):
    L = "ABCDE"
    D = {c: d2(T, v) for c, v in zip(L, V)}
    pick = lambda f: ls([c for c, v in zip(L, V) if f(c, v)])
    out = [c for c in L if D[c] > r * r]
    return P(f"Зурагт холбооны цамхаг $T$ ба таван тосгоныг үзүүлэв. Нэг нэгж нь $1$ км. Цамхгаас ${r}$ км ба түүнээс ойр газарт утас сүлжээнд холбогдоно. Сүлжээ хүрэхгүй бүх тосгоны үсгийг бичээрэй.",
             f"The figure shows a phone tower $T$ and five villages. One unit is $1$ km. A phone has a signal at ${r}$ km from the tower or nearer. Write the letters of all the villages without a signal.",
             ls(out), [(pick(lambda c, v: D[c] >= r * r), "boundary", (f"Яг ${r}$ км зайд сүлжээ хүрнэ.", f"At exactly ${r}$ km there is still a signal.")),
                       (pick(lambda c, v: abs(v[0] - T[0]) + abs(v[1] - T[1]) > r), "legs-added"),
                       (pick(lambda c, v: D[c] <= r * r), "opposite", ("Эдгээр тосгонд сүлжээ хүрнэ. Асуусан нь бусад тосгон.", "These villages do have a signal. The question is about the others."))],
             (f"Зайн квадратыг ${r}^2 = {r*r}$ тоотой жишнэ: " + ", ".join(f"$T{c}^2 = {D[c]}$" for c in L) + f". Квадрат нь үүнээс их цэгүүд: {ls(out)}.",
              f"Compare the squares of the distances with ${r}^2 = {r*r}$: " + ", ".join(f"$T{c}^2 = {D[c]}$" for c in L) + f". The points with a greater square: {ls(out)}."),
             ("Язгуур авах шаардлагагүй. Зай бүрийн квадратыг сүлжээ хүрэх зайн квадраттай жишээрэй.", "No root is needed. Compare the square of each distance with the square of the range."),
             [f"{D[c]} > {r*r}" if c in out else f"{D[c]} <= {r*r}" for c in L], fig=plane(points=[(*T, "T"), *[(*v, c) for c, v in zip(L, V)]]))


@A.kind("modelling", 2, [([(-5, -3), (-2, -1), (0, 4), (5, 3)],), ([(-4, -3), (-3, 0), (1, 4), (3, 0)],), ([(-5, 3), (-2, 0), (4, 1), (3, 5)],)])
def _(L):
    N = [int(d2(a, b)) for a, b in zip(L, L[1:])]
    up = [math.isqrt(v - 1) + 1 for v in N]
    lo = [math.isqrt(v) for v in N]
    assert all(l * l < v < h * h for l, v, h in zip(lo, N, up))
    tot = math.ceil(sum(math.sqrt(v) for v in N))
    ans = sum(up)
    leg = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(L, L[1:]))
    nm = ["AB", "BC", "CD"]
    return P("Зурагт $A$, $B$, $C$, $D$ гэрлийг дарааллаар нь холбох схемийг үзүүлэв. Нэг нэгж нь $1$ м. $AB$, $BC$, $CD$ хэрчим бүрд тусдаа нэг бүтэн утас татна. Дэлгүүрт утсыг зөвхөн бүхэл метрээр зардаг. Нийт хамгийн багадаа хэдэн метр утас авах вэ?",
             "The figure shows how the lamps $A$, $B$, $C$, $D$ are joined in order. One unit is $1$ m. Each of the segments $AB$, $BC$, $CD$ needs its own unbroken piece of cable. The shop sells cable only in whole metres. At least how many metres must be bought in all?",
             u(ans, "м", "m"), [(u(sum(lo), "м", "m"), "rounded-down", ("Хэрчим бүрийн уртыг доош нь бүхэлчилжээ. Тийм утас хүрэлцэхгүй.", "Each length was rounded down. Such pieces are too short.")),
                                (u(tot, "м", "m"), "round-last", ("Гурван уртыг нэмээд дараа нь бүхэлчилжээ. Хэрчим бүрд тусдаа утас хэрэгтэй.", "The three lengths were added first and rounded afterwards. Each segment needs its own piece.")),
                                (u(leg, "м", "m"), "legs-added")],
             (", ".join(f"${a} = \\sqrt{{{v}}}$, ${l} < {a} < {h}$" for a, v, l, h in zip(nm, N, lo, up)) + f". Иймд ${up[0]} + {up[1]} + {up[2]} = {ans}$ м.",
              ", ".join(f"${a} = \\sqrt{{{v}}}$, ${l} < {a} < {h}$" for a, v, l, h in zip(nm, N, lo, up)) + f". So ${up[0]} + {up[1]} + {up[2]} = {ans}$ m."),
             ("Язгуур бүрийг ойролцоо хоёр бүтэн квадраттай жишиж, дээш нь бүхэлчилнэ.", "Compare each number under the root with the nearest perfect squares, and round up."),
             [*[f"{l}**2 < {v}" for l, v in zip(lo, N)], *[f"{v} < {h}**2" for h, v in zip(up, N)], f"Eq({'+'.join(map(str, up))}, {ans})"],
             fig=plane(paths=[fl(L)], points=[(*p, c) for p, c in zip(L, "ABCD")]))


@A.kind("figure", 2, [(4, 3, 12), (12, 5, 6), (6, 8, 7)])
def _(a, b, k):
    c = math.isqrt(a * a + b * b)
    assert c * c == a * a + b * b
    L = (a + b) * k
    pts, objs = {"p0": (0, 0)}, []
    for i in range(3):
        pts[f"q{i}"], pts[f"p{i+1}"] = (a * (i + 1), b * i), (a * (i + 1), b * (i + 1))
        objs += [seg(f"p{i}", f"q{i}", f"{a} м" if i == 0 else None), seg(f"q{i}", f"p{i+1}", f"{b} м" if i == 0 else None)]
    en = [{**o, **({"label": o["label"].replace("м", "m")} if "label" in o else {})} for o in objs]
    return P(f"Зурагт замын эхний гурван гишгүүрийг үзүүлэв. Зам цааш мөн ийм ижил гишгүүрээр үргэлжилж, нийт урт нь ${L}$ м болно. Замын эхлэл ба төгсгөлийн хооронд шулуунаар хэдэн метр вэ?",
             f"The figure shows the first three steps of a path. The path goes on with the same equal steps, and its whole length is ${L}$ m. How many metres is it in a straight line from the start of the path to its end?",
             u(c * k, "м", "m"), [(u(Q(L, 2), "м", "m"), "guess-half", ("Замын уртыг хоёр хуваажээ. Нэг гишгүүрийн гипотенузыг олоорой.", "The path was simply halved. Find the hypotenuse of one step.")),
                                  (u(c, "м", "m"), "halfway", ("Энэ нь нэг гишгүүрт харгалзах шулуун зай.", "That is the straight distance for one step.")),
                                  (u(k * max(a, b), "м", "m"), "one-leg", ("Зөвхөн нэг чиглэлийн шилжилтийг тооцжээ.", "Only the change in one direction was used."))],
             (f"Нэг гишгүүр ${a} + {b} = {a+b}$ м тул ${L} : {a+b} = {k}$ гишгүүр байна. Гишгүүр бүрд шулуунаар $\\sqrt{{{a}^2 + {b}^2}} = {c}$ м явна. Бүх гишгүүрийн үзүүр нэг шулуун дээр оршино. Иймд ${k} \\cdot {c} = {c*k}$ м.",
              f"One step is ${a} + {b} = {a+b}$ m long, so there are ${L} : {a+b} = {k}$ steps. In a straight line each step covers $\\sqrt{{{a}^2 + {b}^2}} = {c}$ m, and the corners lie on one line. So the distance is ${k} \\cdot {c} = {c*k}$ m."),
             ("Нийт хэдэн гишгүүр байгааг эхлээд олоорой.", "First find how many steps there are."),
             [f"Eq(sqrt(({a}*{k})**2 + ({b}*{k})**2), {c*k})", f"Eq(({a}+{b})*{k}, {L})"], fig=(geo_fig(pts, objs, height=170), geo_fig(pts, en, height=170)))


@A.kind("figure", 2, [((-6, -2), (-2, 1), (0, -6), (5, 6), 40), ((-6, -1), (0, 7), (-5, -6), (7, -1), 25), ((-6, -5), (-1, 7), (-2, -5), (6, 1), 39)])
def _(a, b, c, d, real):
    p, q = math.isqrt(int(d2(a, b))), math.isqrt(int(d2(c, d)))
    assert p * p == d2(a, b) and q * q == d2(c, d)
    s = Q(real, p)
    m = lambda v: u(dec(v), "м", "m")
    h = lambda x, y: abs(x[0] - y[0])
    return P(f"Зурагт дөрвөлжин нүдтэй цаасан дээрх төлөвлөгөөг үзүүлэв. Масштабыг нь бичээгүй. $AB$ замын бодит урт ${real}$ м. $CD$ замын бодит урт хэдэн метр вэ?",
             f"The figure shows a plan on squared paper. Its scale is not given. The path $AB$ is really ${real}$ m long. How many metres long is the path $CD$ really?",
             m(s * q), [(m(q), "scale-ignored", ("Энэ нь нүдний талаар хэмжсэн урт. Нэг нүдний тал хэдэн метр вэ?", "That is the length in sides of a square. How many metres is one side?")),
                        (m(real + q - p), "added-not-multiplied", ("Уртуудын зөрүүг нэмжээ. Масштаб нь үржих тоо.", "The difference of the lengths was added. A scale multiplies.")),
                        (m(s * (h(c, d) + abs(c[1] - d[1]))), "legs-added"), (m(s), "halfway", ("Энэ нь нэг нүдний талын бодит урт.", "That is the real length of one side of a square."))],
             (f"Нүдний талаар хэмжвэл $AB = {root_(a, b)} = {p}$, $CD = {root_(c, d)} = {q}$. Нэг тал нь ${real} : {p} = {dec(s)}$ м тул $CD$ зам ${q} \\cdot {dec(s)} = {dec(s*q)}$ м.",
              f"In sides of a square, $AB = {root_(a, b)} = {p}$ and $CD = {root_(c, d)} = {q}$. One side is ${real} : {p} = {dec(s)}$ m, so the path $CD$ is ${q} \\cdot {dec(s)} = {dec(s*q)}$ m."),
             ("$AB$ хэрчим хэдэн нүдний талтай тэнцүү урттай вэ?", "How many sides of a square is $AB$ long?"),
             [f"Eq({real}*sqrt({d2(c, d)})/sqrt({d2(a, b)}), {S(s*q)})"], fig=plane(x=(-7, 7), y=(-7, 7), bare=True, paths=[fl([a, b]), fl([c, d])], points=[(*p_, l) for p_, l in zip((a, b, c, d), "ABCD")]))


@A.kind("figure", 2, [((-2, -4), (2, 1), (-1, 2), "uuvUvUVV"), ((-3, -6), (3, 1), (-1, 3), "uuuvUUvUVV"), ((-3, -6), (3, 2), (-2, 3), "uuuvvUVUvUVV")])
def _(s, a, b, w):
    st = {"u": a, "v": b, "U": (-a[0], -a[1]), "V": (-b[0], -b[1])}
    pts = [s]
    for c in w:
        pts.append((pts[-1][0] + st[c][0], pts[-1][1] + st[c][1]))
    assert pts[-1] == s and max(abs(v) for p in pts for v in p) <= 7
    # corners only
    cor = [pts[0]] + [pts[i] for i in range(1, len(w)) if w[i] != w[i - 1]]
    N, k = a[0] ** 2 + a[1] ** 2, len(w)
    assert sum(sp.sqrt(d2(p, q)) for p, q in zip(cor, cor[1:] + cor[:1])) == k * sp.sqrt(N)
    leg = a[0] + a[1]
    sides = len(cor)
    return P("Зурагт байгаа олон өнцөгтийн орой бүр торны шугамуудын огтлолцол дээр байрлана. Түүний периметрийн яг утгыг олоорой.", "Every vertex of the polygon in the figure lies on a grid point. Find the exact perimeter of the polygon.",
             f"${k}\\sqrt{{{N}}}$", [(f"${k * leg}$", "legs-added"), (f"${k * N}$", "root-forgotten"), (f"${sides}\\sqrt{{{N}}}$", "sides-equal", ("Бүх талыг ижил урттай гэж үзжээ. Зарим тал хэд дахин урт.", "All sides were taken as equal. Some are several times as long.")), (f"$\\sqrt{{{k * N}}}$", "roots-merged", ("Язгуур доорх тоонуудыг нэмжээ. Язгууруудыг ингэж нийлүүлж болохгүй.", "The numbers under the roots were added. Roots cannot be joined like that."))],
             (f"Хамгийн богино талын зөрүүнүүд ${a[0]}$ ба ${a[1]}$ тул урт нь $\\sqrt{{{a[0]}^2 + {a[1]}^2}} = \\sqrt{{{N}}}$. Бусад тал үүнтэй тэнцүү эсвэл хэд дахин урт. Нийт ${k}$ ийм урт гарна: ${k}\\sqrt{{{N}}}$.",
              f"The shortest sides have differences ${a[0]}$ and ${a[1]}$, so their length is $\\sqrt{{{a[0]}^2 + {a[1]}^2}} = \\sqrt{{{N}}}$. The other sides are equal to this or a whole number of times longer. In all there are ${k}$ such lengths: ${k}\\sqrt{{{N}}}$."),
             ("Хамгийн богино талын уртыг олоод, бусад тал түүнээс хэд дахин урт болохыг хараарай.", "Find the length of a shortest side and see how many times as long the others are."),
             [f"Eq({'+'.join(f'sqrt({d2(p, q)})' for p, q in zip(cor, cor[1:] + cor[:1]))}, {k}*sqrt({N}))"], fig=plane(x=(-7, 7), y=(-7, 7), paths=[fl([*cor, cor[0]])]))


@A.kind("modelling", 3, [((-5, -3), (5, 4), (-1, 0)), ((-4, -4), (6, 1), (2, -1)), ((-6, -2), (3, 5), (1, 2))])
def _(lo, hi, p):
    cor = [lo, (hi[0], lo[1]), hi, (lo[0], hi[1])]
    D = [int(d2(p, c)) for c in cor]
    M = max(D)
    far = cor[D.index(M)]
    assert D.count(M) == 1 or len({abs(c[0] - p[0]) for c, v in zip(cor, D) if v == M}) == 1
    r = math.isqrt(M - 1) + 1
    dx, dy = abs(far[0] - p[0]), abs(far[1] - p[1])
    near = math.isqrt(min(D) - 1) + 1
    diag = math.isqrt(int(d2(lo, hi)) - 1) + 1
    return P("Зурагт тэгш өнцөгт танхимын төлөвлөгөө ба $P$ гэрлийг үзүүлэв. Нэг нэгж нь $1$ м. Гэрэл $r$ метр ба түүнээс ойр байгаа бүхнийг гэрэлтүүлнэ. Танхимыг бүхэлд нь гэрэлтүүлэх хамгийн бага бүхэл $r$-ийг олоорой.",
             "The figure shows the plan of a rectangular hall with a lamp at $P$. One unit is $1$ m. The lamp lights everything that is $r$ metres away or nearer. Find the least whole number $r$ for which the whole hall is lit.",
             f"$r = {r}$", [(f"$r = {r - 1}$", "rounded-down"), (f"$r = {max(dx, dy)}$", "wall-not-corner", ("Хамгийн хол ханыг тооцжээ. Булан түүнээс хол байдаг.", "This uses the farthest wall. A corner is farther away.")),
                            (f"$r = {near}$", "nearest", ("Хамгийн ойрын буланг тооцжээ. Хамгийн холын булан шийднэ.", "This uses the nearest corner. The farthest one decides.")), (f"$r = {diag}$", "whole-diagonal", ("Танхимын диагоналийг тооцжээ. Гэрэл буланд биш, $P$ цэгт байна.", "This uses the diagonal of the hall. The lamp is at $P$, not in a corner."))],
             (f"$P$ цэгээс хамгийн хол цэг нь ${pt(*far)}$ булан. Тэр хүртэлх зай $\\sqrt{{{dx}^2 + {dy}^2}} = \\sqrt{{{M}}}$. ${r-1}^2 < {M} \\le {r}^2$ тул $r = {r}$.", f"The point farthest from $P$ is the corner ${pt(*far)}$, at a distance of $\\sqrt{{{dx}^2 + {dy}^2}} = \\sqrt{{{M}}}$. Since ${r-1}^2 < {M} \\le {r}^2$, $r = {r}$."),
             ("Танхимын аль цэг $P$-ээс хамгийн хол вэ?", "Which point of the hall is farthest from $P$?"),
             [f"{(r-1)**2} < {M}", f"{M} <= {r*r}", f"Eq(Max({','.join(map(str, D))}), {M})"], fig=plane(paths=[fl([*cor, cor[0]])], points=[(*p, "P")]))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Дундаж цэг", "Midpoints"),
         ("Дундаж цэгийн координат бүр нь хоёр үзүүрийн координатын дундаж.", "Each coordinate of the midpoint is the mean of the two end coordinates."),
         ("Дундаж цэгийн томьёог шууд ба урвуугаар нь ашиглах.", "Use the midpoint formula forwards and backwards."),
         ("$M = \\left(\\frac{x_1 + x_2}{2},\\ \\frac{y_1 + y_2}{2}\\right)$. Зайнд хасна, дундаж цэгт нэмнэ.", "$M = \\left(\\frac{x_1 + x_2}{2},\\ \\frac{y_1 + y_2}{2}\\right)$. Subtract for a distance, add for a midpoint."))


@B.kind("figure", 1, [((-3, 2), [(1, 4), (2, -4), (5, -1), (-5, -2), (3, 0)]), ((0, -3), [(4, 1), (-4, 2), (3, 3), (2, -5), (-5, 4)]), ((5, 4), [(1, -2), (-3, 3), (-1, 0), (2, 2), (-5, -4)])])
def _(a, V):
    L = "BCDEF"
    ok = [((v[0] + a[0]) % 2 == 0, (v[1] + a[1]) % 2 == 0) for v in V]
    pick = lambda f: ls([c for c, o in zip(L, ok) if f(o)])
    good = pick(all)
    g = [c for c, o in zip(L, ok) if all(o)]
    ex = V[L.index(g[0])]
    return P("Зурагт $A$ ба өөр таван цэг байна. $A$ цэгийг эдгээр таван цэгийн нэгтэй холбоход хэрчмийн дундаж цэгийн хоёр координат хоёулаа бүхэл тоо гарчээ. Ийм байж болох бүх цэгийн үсгийг бичээрэй.",
             "The figure shows $A$ and five other points. $A$ is joined to one of the five, and both coordinates of the midpoint turn out to be integers. Write the letters of all the points for which this happens.",
             good, [(pick(lambda o: o[0]), "one-coordinate", ("Зөвхөн $x$ координатыг шалгажээ. $y$ координат ч бүхэл байх ёстой.", "Only the $x$-coordinate was checked. The $y$-coordinate must be an integer too.")),
                    (pick(lambda o: o[1]), "one-coordinate", ("Зөвхөн $y$ координатыг шалгажээ. $x$ координат ч бүхэл байх ёстой.", "Only the $y$-coordinate was checked. The $x$-coordinate must be an integer too.")),
                    (pick(lambda o: not all(o)), "opposite", ("Эдгээр цэгийн хувьд дор хаяж нэг координат бутархай гарна.", "For these points at least one coordinate is a fraction."))],
             (f"$A{pt(*a)}$. Нийлбэр нь тэгш байвал хагас нь бүхэл тоо. Жишээ нь ${g[0]}$ цэгт ${ex[0]} + {par(a[0])} = {ex[0]+a[0]}$, ${ex[1]} + {par(a[1])} = {ex[1]+a[1]}$, хоёулаа тэгш. Ингэж бүгдийг шалгавал {good}.",
              f"$A{pt(*a)}$. Half of a sum is an integer when the sum is even. For ${g[0]}$, for example, ${ex[0]} + {par(a[0])} = {ex[0]+a[0]}$ and ${ex[1]} + {par(a[1])} = {ex[1]+a[1]}$ are both even. Checking every point gives {good}."),
             ("Хоёр бүхэл тооны дундаж хэзээ бүхэл тоо байдаг вэ?", "When is the mean of two integers an integer?"),
             [f"Eq((({v[0]}+({a[0]}))%2) + (({v[1]}+({a[1]}))%2), 0)" if all(o) else f"(({v[0]}+({a[0]}))%2) + (({v[1]}+({a[1]}))%2) > 0" for v, o in zip(V, ok)],
             fig=plane(points=[(*a, "A"), *[(*v, c) for c, v in zip(L, V)]]))


@B.kind("reverse", 2, [(2, -4, (2, 5), 3), (Q(-1, 2), 3, (-3, 6), -4), (3, 1, (5, -8), -2)])
def _(m, b, a, s):
    ym = Q(a[1] + s, 2)
    xm = (ym - b) / Q(m)
    k = 2 * xm - a[0]
    assert k.q == 1 and abs(ym) <= 6
    direct = (Q(s) - b) / Q(m)
    nohalf = (Q(a[1] + s) - b) / Q(m) - a[0]
    return P(f"$A{pt(*a)}$ ба $B(k,\\ {s})$ цэг өгөв. $AB$ хэрчмийн дундаж цэг зурагт байгаа шулуун дээр оршино. $k$-г олоорой.",
             f"The points are $A{pt(*a)}$ and $B(k,\\ {s})$. The midpoint of the segment $AB$ lies on the line in the figure. Find $k$.",
             f"$k = {rat(k)}$", [(f"$k = {rat(xm)}$", "halfway", ("Энэ нь дундаж цэгийн $x$ координат. $B$ цэгийнхийг олоорой.", "That is the $x$-coordinate of the midpoint. Find the one of $B$.")),
                                 (f"$k = {rat(direct)}$", "wrong-point", ("$B$ цэгийг шулуун дээр тавьжээ. Шулуун дээр байх нь дундаж цэг.", "This puts $B$ on the line. It is the midpoint that lies there.")),
                                 (f"$k = {rat(nohalf)}$", "not-halved", ("Координатуудын нийлбэрийг хагаслаагүй байна.", "The sums of the coordinates were not halved.")),
                                 (f"$k = {rat(2*xm + a[0])}$", "sign", ("$A$-гийн $x$ координатыг хасах ёстой.", "The $x$-coordinate of $A$ must be subtracted."))],
             (f"Зурагт байгаа шулуун {Y(m, b)}. Дундаж цэгийн $y$ координат $\\frac{{{a[1]} + {par(s)}}}{{2}} = {rat(ym)}$. ${rat(ym)} = {lin(m, b)}$ тул $x = {rat(xm)}$. $\\frac{{{a[0]} + k}}{{2}} = {rat(xm)}$, иймд $k = {rat(k)}$.",
              f"The line in the figure is {Y(m, b)}. The $y$-coordinate of the midpoint is $\\frac{{{a[1]} + {par(s)}}}{{2}} = {rat(ym)}$. From ${rat(ym)} = {lin(m, b)}$, $x = {rat(xm)}$. $\\frac{{{a[0]} + k}}{{2}} = {rat(xm)}$, so $k = {rat(k)}$."),
             ("Дундаж цэгийн $y$ координатыг $k$ мэдэхгүйгээр олж болно.", "The $y$-coordinate of the midpoint can be found without knowing $k$."),
             [f"Eq(Rational({a[1]}+({s}),2), {S(m)}*Rational({a[0]}+({k}),2)+({b}))"], fig=plane(lines=[(m, b)]))


@B.kind("compare", 2, [([((1, 2), (3, 4)), ((1, 2), (4, 4)), ((1, 2), (5, 0)), ((1, 2), (-4, 3))], 1), ([((-2, 1), (0, 5)), ((-2, 1), (3, -4)), ((-2, 1), (4, 3)), ((-1, 1), (3, 4))], 3), ([((3, -1), (7, 7)), ((3, -1), (6, 8)), ((3, -1), (8, -6)), ((3, -1), (10, 0))], 0)])
def _(R_, odd):
    rows, E = [], []
    for (c, h) in R_:
        p, q = (c[0] - h[0], c[1] - h[1]), (c[0] + h[0], c[1] + h[1])
        E.append((p, q))
        rows.append([f"${len(E)}$", pr(p), pr(q)])
    key = [((Q(p[0] + q[0], 2), Q(p[1] + q[1], 2)), d2(p, q)) for p, q in E]
    base = key[(odd + 1) % 4]
    assert all((k == base) == (i != odd) for i, k in enumerate(key))
    same_c = key[odd][0] == base[0]
    rr = math.isqrt(int(base[1])) // 2
    o = key[odd]
    fb = ("Энэ мөрийн төв ба диаметр өөр хоёр мөртэй ижил байна.", "The centre and the diameter of this row agree with two other rows.")
    return P("Хүснэгтийн мөр бүрд тойргийн нэг диаметрийн хоёр үзүүрийг өгөв. Гурван мөр нь ижил нэг тойргийнх." + table(["Мөр", "Нэг үзүүр", "Нөгөө үзүүр"], rows) + "Өөр тойргийн мөрийн дугаарыг бичээрэй.",
             "Each row of the table gives the two ends of a diameter of a circle. Three of the rows belong to one and the same circle." + table(["Row", "One end", "Other end"], rows) + "Write the number of the row that belongs to a different circle.",
             f"${odd+1}$", [(f"${i+1}$", "same-circle", fb) for i in range(4) if i != odd],
             (f"Диаметрийн дундаж цэг нь төв. Гурван мөрөнд төв нь ${pt(*base[0])}$, диаметрийн урт нь ${2*rr}$. ${odd+1}$ дугаартай мөрөнд " + (f"төв нь ижил, харин диаметрийн урт нь ${rt(o[1])}$." if same_c else f"диаметрийн урт нь ижил, харин төв нь ${pt(*o[0])}$."),
              f"The midpoint of a diameter is the centre. In three rows the centre is ${pt(*base[0])}$ and the diameter is ${2*rr}$ long. In row ${odd+1}$ " + (f"the centre is the same but the diameter is ${rt(o[1])}$ long." if same_c else f"the diameter has the same length but the centre is ${pt(*o[0])}$.")),
             ("Тойрог тодорхойлоход төв ба радиус хоёулаа хэрэгтэй.", "A circle is fixed by its centre and its radius together."),
             [*[f"Eq({key[i][1]}, {base[1]})" for i in range(4) if i != odd], f"Ne({o[1]}, {base[1]})" if same_c else f"Ne({S(o[0][0])}, {S(base[0][0])})"])


@B.kind("explain", 2, [([(3, -1), (6, 4), (1, 5)],), ([(-4, 2), (1, 7), (5, -3)],), ([(-2, 3), (1, 5), (6, 0), (3, -2)],)])
def _(M):
    if len(M) == 4:
        assert all(M[0][i] + M[2][i] == M[1][i] + M[3][i] for i in (0, 1))  # the midpoints of a quadrilateral always make a parallelogram
    k = len(M)
    sx, sy = sum(p[0] for p in M), sum(p[1] for p in M)
    # rebuild vertices from any start and check the sums
    v = [(Q(1, 3), Q(5, 2))]
    if k == 3:
        v = [tuple(Q(M[0][i] + M[2][i] - M[1][i]) for i in (0, 1))]
    for p in M[:-1]:
        v.append((2 * p[0] - v[-1][0], 2 * p[1] - v[-1][1]))
    assert tuple(sum(q[i] for q in v) for i in (0, 1)) == (sx, sy) and all((v[-1][i] + v[0][i]) / 2 == M[-1][i] for i in (0, 1))
    nm = ("Гурвалжны гурван", "triangle", "three") if k == 3 else ("Дөрвөн өнцөгтийн дөрвөн", "quadrilateral", "four")
    ps = ", ".join(pr(p) for p in M)
    X, Y_ = " + ".join(par(p[0]) if i else str(p[0]) for i, p in enumerate(M)), " + ".join(par(p[1]) if i else str(p[1]) for i, p in enumerate(M))
    return P(f"{nm[0]} талын дундаж цэгүүд нь {ps}. Бүх оройн $x$ координатын нийлбэр $X$, $y$ координатын нийлбэр $Y$ байг. $(X,\\ Y)$ хосыг олоорой.",
             f"The midpoints of the {nm[2]} sides of a {nm[1]} are {ps}. Let $X$ be the sum of the $x$-coordinates of all the vertices and $Y$ the sum of their $y$-coordinates. Find the pair $(X,\\ Y)$.",
             pr((sx, sy)), [(pr((2 * sx, 2 * sy)), "doubled", ("Хоёр дахин авчээ. Орой бүр хоёр талд ордог ч тал бүрд хагас нь тооцогдоно.", "This is doubled. Each vertex belongs to two sides, but only half of it counts in each.")),
                            (pr((Q(sx, 2), Q(sy, 2))), "halved", ("Нийлбэрийг илүү хагаслажээ.", "The sum was halved once too often.")),
                            (pr((Q(sx, k), Q(sy, k))), "mean", ("Энэ нь дундаж. Нийлбэрийг асуусан.", "That is the mean. The question asks for the sum."))],
             (f"Орой бүр хоёр талын үзүүр болж, тал бүрийн дундаж цэгт координатынхаа хагасыг өгнө. Хоёр хагас нийлээд нэг бүтэн тул нийлбэр өөрчлөгдөхгүй. $X = {X} = {sx}$, $Y = {Y_} = {sy}$.",
              f"Each vertex is an end of two sides and gives half of its coordinates to the midpoint of each. Two halves make one whole, so the sums do not change. $X = {X} = {sx}$, $Y = {Y_} = {sy}$."),
             ("Нэг оройн координат хэдэн дундаж цэгт, ямар хэсгээрээ орох вэ?", "In how many midpoints does one vertex take part, and with what share?"),
             [f"Eq({X}, {sx})".replace("\\", ""), f"Eq({Y_}, {sy})", f"Eq({'+'.join('('+str(q[0])+')' for q in v)}, {sx})"])


@B.kind("multi-step", 3, [((3, -7), (27, 25)), ((-5, 8), (7, 3)), ((-20, 10), (40, -70))])
def _(a, b):
    L = math.isqrt(int(d2(a, b)))
    assert L * L == d2(a, b)
    k = next(i for i in range(1, 40) if Q(L, 2 ** i) < 1)
    k2 = next(i for i in range(1, 60) if Q(L * L, 2 ** i) < 1)
    return P(f"$A{pt(*a)}$ ба $B{pt(*b)}$ цэг өгөв. $P_1$ нь $AB$ хэрчмийн, $P_2$ нь $P_1B$ хэрчмийн, $P_3$ нь $P_2B$ хэрчмийн дундаж цэг, цааш мөн ингэж үргэлжилнэ. $P_nB < 1$ байх хамгийн бага $n$-ийг олоорой.",
             f"The points are $A{pt(*a)}$ and $B{pt(*b)}$. $P_1$ is the midpoint of $AB$, $P_2$ of $P_1B$, $P_3$ of $P_2B$, and so on. Find the least $n$ for which $P_nB < 1$.",
             f"$n = {k}$", [(f"$n = {k-1}$", "count-off", (f"$P_{{{k-1}}}B$ нь $1$-ээс их хэвээр байна.", f"$P_{{{k-1}}}B$ is still greater than $1$.")), (f"$n = {k+1}$", "count-off", ("Үүнээс нэг алхмын өмнө зай аль хэдийн $1$-ээс бага болсон.", "One step earlier the distance is already less than $1$.")),
                            (f"$n = {k2}$", "root-forgotten", ("Зайн оронд зайн квадратыг хагаслажээ. Язгуур авахаа мартсан байна.", "The square of the distance was halved. The root was forgotten."))],
             (f"$AB = {root_(a, b)} = {L}$. Алхам бүрд үлдэх зай хоёр дахин багасна: $P_nB = \\frac{{{L}}}{{2^n}}$. ${L} < 2^n$ байх ёстой. $2^{{{k-1}}} = {2**(k-1)}$, $2^{{{k}}} = {2**k}$ тул $n = {k}$.",
              f"$AB = {root_(a, b)} = {L}$. Every step halves the remaining distance: $P_nB = \\frac{{{L}}}{{2^n}}$. We need ${L} < 2^n$. $2^{{{k-1}}} = {2**(k-1)}$ and $2^{{{k}}} = {2**k}$, so $n = {k}$."),
             ("Координат бүрийг олох хэрэггүй. $B$ хүртэлх зай хэрхэн өөрчлөгдөхийг хараарай.", "There is no need for every coordinate. Watch how the distance to $B$ changes."),
             [f"sqrt({d2(a, b)})/2**{k} < 1", f"sqrt({d2(a, b)})/2**{k-1} >= 1"])


@B.kind("figure", 3, [(1, 2, 1, 5, "2^x"), (3, 2, 1, 3, "3 \\cdot 2^x"), (64, Q(1, 2), 0, 4, "64 \\cdot \\left(\\frac{1}{2}\\right)^x")])
def _(a, r, x1, x2, t):
    f = lambda x: a * Q(r) ** x
    y1, y2, xm = f(x1), f(x2), (x1 + x2) // 2
    ym, tr = (y1 + y2) / 2, f(xm)
    d = ym - tr
    top = 4 * (int(max(y1, y2)) // 4 + 1)
    g = lambda x: float(a) * float(r) ** x
    st = 8 if top > 40 else 4
    top += -top % st
    X = (0, x2 + 1)
    return P(f"Зурагт $y = {t}$ функцийн график, түүн дээр $x = {x1}$ ба $x = {x2}$ байх $A$, $B$ цэгийг үзүүлэв. Бат $x = {xm}$ үеийн функцийн утгыг $AB$ хэрчмийн дундаж цэгийн $y$ координаттай тэнцүү гэж үзжээ. Энэ нь жинхэнэ утгаас хэдээр их вэ?",
             f"The figure shows the graph of $y = {t}$ and its points $A$ and $B$ with $x = {x1}$ and $x = {x2}$. Bat took the $y$-coordinate of the midpoint of $AB$ for the value of the function at $x = {xm}$. By how much is it greater than the true value?",
             f"${dec(d)}$", [(f"${dec(ym)}$", "halfway", ("Энэ нь дундаж цэгийн $y$ координат. Жинхэнэ утгыг хасаарай.", "That is the $y$-coordinate of the midpoint. Subtract the true value.")), (f"${dec(tr)}$", "halfway", ("Энэ нь функцийн жинхэнэ утга. Дундаж цэгийнхтэй жишээрэй.", "That is the true value of the function. Compare it with the midpoint.")),
                             ("$0$", "linear-taken", ("Функц шугаман бол ийм байх байсан. График нь муруй байна.", "That would be so for a linear function. This graph is curved.")), (f"${dec(abs(y1 - y2) / 2 - tr)}$", "subtracted", ("Дундаж цэгт координатыг хасах биш, нэмнэ.", "For a midpoint the coordinates are added, not subtracted."))],
             (f"$A({x1},\\ {y1})$, $B({x2},\\ {y2})$. Дундаж цэгийн $y$ координат $\\frac{{{y1} + {y2}}}{{2}} = {dec(ym)}$. Харин $x = {xm}$ үед функцийн утга ${tr}$. Зөрүү нь ${dec(ym)} - {tr} = {dec(d)}$.",
              f"$A({x1},\\ {y1})$, $B({x2},\\ {y2})$. The $y$-coordinate of the midpoint is $\\frac{{{y1} + {y2}}}{{2}} = {dec(ym)}$. The function itself has the value ${tr}$ at $x = {xm}$. The difference is ${dec(ym)} - {tr} = {dec(d)}$."),
             ("Хоёр цэгийн $y$ координатыг томьёогоор нь тооцоорой.", "Work out the $y$-coordinates of the two points from the formula."),
             [f"Eq((({y1})+({y2}))/2 - {a}*{S(r)}**{xm}, {S(d)})"],
             fig=plane(x=X, y=(0, top), yStep=st, data=True, xLabel="x", yLabel="y", paths=curve(g, X, (0, top)) + [[(x1, float(y1)), (x2, float(y2))]], blue=[1], points=[(x1, float(y1), "A"), (x2, float(y2), "B")]))


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Параллель ба перпендикуляр", "Parallel and perpendicular"),
         ("Параллель бол налалт тэнцүү. Перпендикуляр бол налалтуудын үржвэр $-1$, эсвэл нэг нь хэвтээ, нөгөө нь босоо.", "Parallel lines have equal slopes. Perpendicular lines have slopes with product $-1$, or one is horizontal and the other vertical."),
         ("Хоёр шулууны байршлыг налалтаар нь тогтоох.", "Decide from slopes how two lines lie."),
         ("Эхлээд $y$-ийг илэрхийлж налалтыг олно. Перпендикуляр налалтад бутархайг урвуулж, тэмдгийг солино.", "First solve for $y$ to find the slope. For a perpendicular slope flip the fraction and change the sign."))


@C.kind("recall", 1, [("$A(k,\\ -2)$, $B(5,\\ 6)$, $C(-3,\\ 4)$, $D(7,\\ 4)$", 0, 5, "k = 5", [(4, "Энэ нь $CD$ шулууны өндөр. $AB$ шулууны хоёр цэгийг харьцуулаарай.", "That is the height of the line $CD$. Compare the two points of $AB$."), (7, "$AB$ шулуун $D$-г дайрах албагүй. Зөвхөн босоо байх ёстой.", "$AB$ need not pass through $D$. It only has to be vertical."), (-5, "Тэмдгийг алджээ.", "The sign is wrong.")]),
                       ("$A(2,\\ k - 3)$, $B(9,\\ 4)$, $C(6,\\ -1)$, $D(6,\\ 8)$", 1, 7, "k - 3 = 4", [(1, "$3$-ыг хасах биш, нөгөө талд нэмнэ.", "Add $3$ on the other side instead of subtracting it."), (4, "Энэ нь $k - 3$-ын утга.", "That is the value of $k - 3$."), (9, "$x$ координатыг тэнцүүлжээ. Хэвтээ шулууны $y$ координатууд тэнцүү.", "An $x$-coordinate was used. On a horizontal line the $y$-coordinates are equal.")]),
                       ("$A(2k,\\ 1)$, $B(k + 6,\\ 9)$, $C(0,\\ -5)$, $D(3,\\ -5)$", 0, 6, "2k = k + 6", [(3, "Баруун талын $k$-г орхижээ.", "The $k$ on the right was left out."), (12, "Энэ нь $2k$-ийн утга.", "That is the value of $2k$."), (2, "$k$-г нөгөө тал руу зөөхдөө тэмдгийг нь солиогүй байна.", "The sign of $k$ was not changed when it was moved across.")])])
def _(ps, vert, k, eq, wr):
    way = [("$CD$ хэвтээ, иймд $AB$ босоо. Босоо шулууны бүх цэгийн $x$ координат тэнцүү", "$CD$ is horizontal, so $AB$ is vertical. All points of a vertical line have the same $x$-coordinate"),
           ("$CD$ босоо, иймд $AB$ хэвтээ. Хэвтээ шулууны бүх цэгийн $y$ координат тэнцүү", "$CD$ is vertical, so $AB$ is horizontal. All points of a horizontal line have the same $y$-coordinate")][vert]
    l, r = eq.split(" = ")
    ex = lambda s: str(sp.sympify(s.replace("2k", "2*k")).subs("k", k))
    fin = "" if eq == f"k = {k}" else f", $k = {k}$"
    return P(f"{ps} цэг өгөв. $AB$ ба $CD$ шулуун перпендикуляр. $k$-г олоорой.", f"The points are {ps}. The lines $AB$ and $CD$ are perpendicular. Find $k$.",
             f"$k = {k}$", [(f"$k = {v}$", "vertical-horizontal", (a, b)) for v, a, b in wr],
             (f"{way[0]}: ${eq}$" + fin + ".", f"{way[1]}: ${eq}$" + fin + "."),
             ("$C$ ба $D$ цэгийн координатыг харьцуулж, $CD$ шулуун хэрхэн байрлахыг хараарай.", "Compare the coordinates of $C$ and $D$ and see how the line $CD$ lies."), [f"Eq({ex(l)}, {ex(r)})"])


def pq(L):
    """Slopes of lines written in any form; None for a vertical line."""
    per = par_ = inv = 0
    for i in range(len(L)):
        for j in range(i):
            a, b = L[i], L[j]
            if a is None or b is None:
                per += (a == 0 or b == 0)
                par_ += a is None and b is None
            else:
                per += a * b == -1
                par_ += a == b
                inv += abs(a * b) == 1
    return per, par_, inv


@C.kind("compare", 2, [(["y = 2x + 3", "x + 2y = 6", "y = 3", "x = -1", "2x - y = 4"], [2, Q(-1, 2), 0, None, 2]),
                       (["y = \\frac{3}{4}x - 1", "4x + 3y = 12", "x = 5", "3x - 4y = 8", "y = -\\frac{4}{3}x", "y = -2"], [Q(3, 4), Q(-4, 3), None, Q(3, 4), Q(-4, 3), 0]),
                       (["y = -3x", "x - 3y = 6", "y = \\frac{1}{3}x + 2", "3x - y = 1", "y = 7"], [-3, Q(1, 3), Q(1, 3), 3, 0])])
def _(E_, m):
    x, y = sp.symbols("x y")
    for e, s in zip(E_, m):  # the slope of each printed equation, a second way
        t = sp.sympify("Eq(" + e.replace("\\frac{3}{4}", "3/4*").replace("\\frac{4}{3}", "4/3*").replace("\\frac{1}{3}", "1/3*").replace("=", ",").replace("2x", "2*x").replace("3x", "3*x").replace("4x", "4*x").replace("2y", "2*y").replace("3y", "3*y").replace("4y", "4*y") + ")")
        g = sp.expand(t.lhs - t.rhs)
        c = g.coeff(y)
        assert (s is None and c == 0) or -g.coeff(x) / c == s, (e, s)
    per, pl, inv = pq(m)
    spec = None in m and 0 in m
    vi = m.index(None) + 1 if None in m else 0
    lst = [", ".join(f"$m_{i+1} = {rat(v)}$" for i, v in enumerate(m) if v is not None) + (z if vi else "") for z in (f", харин ${vi}$ {'дүгээр' if vi in (1, 4) else 'дугаар'} шулуун босоо", f", and line ${vi}$ is vertical")]
    prs = [f"${j+1}$ ба ${i+1}$" for i in range(len(m)) for j in range(i) if pq([m[i], m[j]])[0]]
    wr = ([(n(per - 1), "special-missed", ("Хэвтээ ба босоо шулуун бас перпендикуляр.", "A horizontal and a vertical line are perpendicular too."))] if spec else [(n(inv), "only-flip", ("Үржвэр нь $1$ байх хосыг бас тоолжээ. Тэмдэг эсрэг байх ёстой.", "Pairs with product $1$ were counted as well. The signs must be opposite."))])
    return P("Хүснэгтэд шулуунуудын тэгшитгэлийг өгөв." + table(["Дугаар", "Тэгшитгэл"], [[f"${i+1}$", f"${e}$"] for i, e in enumerate(E_)]) + "Эдгээр шулууны дунд нийт хэдэн хос перпендикуляр шулуун байна вэ?",
             "The table gives the equations of some lines." + table(["No.", "Equation"], [[f"${i+1}$", f"${e}$"] for i, e in enumerate(E_)]) + "How many pairs of perpendicular lines are there among them in all?",
             n(per), [*wr, (n(pl), "parallel-taken", ("Энэ нь параллель хосын тоо.", "That is the number of parallel pairs.")), (n(per + pl), "parallel-taken", ("Параллель хосыг бас тоолжээ.", "Parallel pairs were counted as well.")), (n(2 * per), "doubled", ("Хос бүрийг хоёр удаа тоолжээ.", "Each pair was counted twice."))],
             (f"Налалтууд: {lst[0]}. Перпендикуляр хосууд: {', '.join(prs)}. Нийт ${per}$ хос.", f"The slopes: {lst[1]}. The perpendicular pairs are {', '.join(p.replace('ба', 'and') for p in prs)}: ${per}$ in all."),
             ("Шулуун бүрийн налалтыг эхлээд бичээрэй. Хэвтээ ба босоо шулууныг тусад нь хараарай.", "Write down the slope of every line first. Look at horizontal and vertical lines separately."),
             [f"Eq({'+'.join('1' for _ in prs)}, {per})", *[f"Eq({S(m[i])}*{S(m[j])}, -1)" for i in range(len(m)) for j in range(i) if m[i] is not None and m[j] is not None and m[i] * m[j] == -1]])


@C.kind("multi-step", 2, [(Q(2, 3), 50), (Q(-5, 4), 100), (Q(3), 2027)])
def _(s, N):
    v = [None, Q(s)]
    for i in range(2, N + 1):
        v.append(-1 / v[-1] if i % 2 == 0 else v[-1])
    a, o = v[N], (-1 / Q(s) if v[N] == s else Q(s))
    t = -1 / Q(s)
    assert [v[i] == v[i + 4] for i in range(1, 9)].count(False) == 0
    r = N % 4
    rem = f"${N} = 4 \\cdot {N//4}" + (f" + {r}$" if r else "$")
    like = r or 4
    end = lambda i: W(i, "gen").split("$")[-1]
    return P(f"$l_1$ шулууны налалт ${rat(s)}$. $l_2$ нь $l_1$-д перпендикуляр, $l_3$ нь $l_2$-той параллель, $l_4$ нь $l_3$-т перпендикуляр, $l_5$ нь $l_4$-тэй параллель, цааш ингэж ээлжилнэ. $l_{{{N}}}$ шулууны налалтыг олоорой.",
             f"The line $l_1$ has slope ${rat(s)}$. $l_2$ is perpendicular to $l_1$, $l_3$ is parallel to $l_2$, $l_4$ is perpendicular to $l_3$, $l_5$ is parallel to $l_4$, and so on in turn. Find the slope of $l_{{{N}}}$.",
             n(a), [(n(o), "period", ("Дөрвөн шулуун тутамд налалт хэрхэн давтагдахыг дахин бичээрэй.", "Write out again how the slopes repeat in every four lines.")), (n(-a), "sign", ("Тэмдгийг буруу авчээ.", "The sign is wrong.")), (n(-o), "sign", ("Бутархай ба тэмдгийг хоёуланг нь дахин шалгаарай.", "Check both the fraction and the sign again."))],
             (f"Налалтууд ${rat(s)}$, ${rat(t)}$, ${rat(t)}$, ${rat(s)}$, ${rat(s)}$, ${rat(t)}$, … гэж дөрөв дөрвөөр давтагдана. {rem} тул $l_{{{N}}}${end(N)} налалт $l_{{{like}}}${end(like)}{'хтэй' if like in (1, 4) else 'хтай'} тэнцүү: ${rat(a)}$.",
              f"The slopes ${rat(s)}$, ${rat(t)}$, ${rat(t)}$, ${rat(s)}$, ${rat(s)}$, ${rat(t)}$, … repeat in fours. {rem}, so $l_{{{N}}}$ has the same slope as $l_{{{like}}}$: ${rat(a)}$."),
             ("Эхний найм орчим шулууны налалтыг дараалуулан бичээрэй.", "Write the slopes of about the first eight lines in order."),
             [f"Eq({N}%4, {r})", f"Eq({S(s)}*{S(t)}, -1)"])


@C.kind("figure", 2, [((0, 8), (0, 25), 5, (5, 0), (-5, 30)), ((0, 8), (0, 10), 2, (1, 2), (-4, 12)), ((0, 8), (0, Q(5, 2)), Q(1, 2), (Q(-1, 2), 3), (Q(1, 2), -1))])
def _(x, y, st, p, q):
    assert Q(p[0]) / st * (Q(q[0]) / st) == -1  # they look perpendicular in squares
    assert Q(y[1]) / st == 5  # eight squares by five are drawn as true squares
    r = Q(p[0]) * q[0]
    return P("Зурагт $p$ ба $q$ шулуун перпендикуляр мэт харагдана. Тэнхлэгүүдийн хуваарийг уншиж, хоёр шулууны жинхэнэ налалтуудын үржвэрийг олоорой.",
             "The lines $p$ and $q$ in the figure look perpendicular. Read the scales on the axes and find the product of the true slopes of the two lines.",
             n(r), [("$-1$", "scale", ("Нүдээр тоолжээ. Хоёр тэнхлэгийн нэг нүд өөр өөр утгатай.", "This counts squares. One square means different amounts on the two axes.")), (n(-r), "sign", ("Нэг шулуун өсөж, нөгөө нь буурч байгаа тул үржвэр сөрөг.", "One line rises and the other falls, so the product is negative.")),
                    *([(n(-Q(st)), "scale", ("Хуваарийг зөвхөн нэг шулуунд тооцжээ.", "The scale was used for one line only."))]), (n(1 / r), "run-over-rise", ("$x$ ба $y$-ийн өөрчлөлтийн байрыг сольжээ.", "The changes in $x$ and $y$ are swapped."))],
             (f"Босоо тэнхлэгийн нэг нүд ${rat(st)}$, хэвтээ тэнхлэгийнх $1$. $p$ шулууны налалт ${rat(p[0])}$, $q$ шулууных ${rat(q[0])}$. Үржвэр нь ${rat(p[0])} \\cdot {par(q[0])} = {rat(r)}$. $-1$ биш тул шулуунууд перпендикуляр биш.",
              f"One square is ${rat(st)}$ on the vertical axis and $1$ on the horizontal axis. The slope of $p$ is ${rat(p[0])}$ and the slope of $q$ is ${rat(q[0])}$. The product is ${rat(p[0])} \\cdot {par(q[0])} = {rat(r)}$. It is not $-1$, so the lines are not perpendicular."),
             ("Шулуун бүр дээр торны шугамуудын огтлолцолд таарах хоёр цэг аваарай.", "Take two points of each line that lie where grid lines cross."),
             [f"Eq({S(p[0])}*{S(q[0])}, {S(r)})", f"Ne({S(r)}, -1)"], fig=plane(x=x, y=(0, float(y[1])), yStep=float(st), data=True, xLabel="x", yLabel="y", lines=[(*p, "p"), (*q, "q")]))


@C.kind("multi-step", 3, [(2, 4, -9, 7, 5), (2, 1, 6, 6, 9), (3, 2, 5, 9, 8)])
def _(p, q, r, c1, c2):
    k = Q(-p * r, p + q)
    assert k.q == 1 and k + r != 0 and k != 0
    same = Q(p * r, q - p)
    qx = "x" if q == 1 else f"{q}x"
    A2 = f"a {'+' if r > 0 else '-'} {abs(r)}"
    return P(f"$ax + {p}y = {c1}$ ба ${qx} + ({A2})y = {c2}$ шулуун перпендикуляр. $a$-г олоорой.", f"The lines $ax + {p}y = {c1}$ and ${qx} + ({A2})y = {c2}$ are perpendicular. Find $a$.",
             f"$a = {k}$", [(f"$a = {rat(same)}$", "sign", ("Энэ $a$-д налалтуудын үржвэр $1$ болно. $-1$ байх ёстой.", "For this $a$ the product of the slopes is $1$. It must be $-1$.")), (f"$a = {-k}$", "sign", ("Тэгшитгэл бодоход тэмдэг алдагджээ.", "A sign was lost in solving the equation.")),
                            (f"$a = {-r}$", "vertical-horizontal", ("Энэ $a$-д хоёр дахь шулуун босоо болох ч эхнийх нь хэвтээ биш.", "For this $a$ the second line is vertical, but the first is not horizontal."))],
             (f"Налалтууд нь $-\\frac{{a}}{{{p}}}$ ба $-\\frac{{{q}}}{{{A2}}}$. Үржвэр нь $\\frac{{{q if q > 1 else ''}a}}{{{p}({A2})}} = -1$. Иймд ${q if q > 1 else ''}a = -{p}({A2})$, ${p+q}a = {-p*r}$, $a = {k}$.",
              f"The slopes are $-\\frac{{a}}{{{p}}}$ and $-\\frac{{{q}}}{{{A2}}}$. Their product is $\\frac{{{q if q > 1 else ''}a}}{{{p}({A2})}} = -1$. So ${q if q > 1 else ''}a = -{p}({A2})$, ${p+q}a = {-p*r}$, $a = {k}$."),
             ("Хоёр налалтыг $a$-аар илэрхийлээд үржвэрийг нь $-1$-тэй тэнцүүлээрэй.", "Express both slopes with $a$ and set their product equal to $-1$."),
             [f"Eq(Rational(-({k}), {p})*Rational(-{q}, {k + r}), -1)"])


@C.kind("reverse", 3, [(2, 5), (-4, -1), (Q(1, 3), Q(3, 2))])
def _(a, b):
    lo, hi = -1 / Q(a), -1 / Q(b)
    assert lo < hi and Q(a) * b > 0 and all(lo <= -1 / (Q(a) + (Q(b) - a) * Q(i, 9)) <= hi for i in range(10))
    dbl = lambda p, q: f"${rat(p)} \\le m \\le {rat(q)}$"
    return P(f"$l$ шулууны налалт $k$ нь ${rat(a)} \\le k \\le {rat(b)}$ байна. $l$-д перпендикуляр шулууны налалтыг $m$ гэе. $m$-ийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.",
             f"The slope $k$ of the line $l$ satisfies ${rat(a)} \\le k \\le {rat(b)}$. Let $m$ be the slope of a line perpendicular to $l$. Write all the possible values of $m$ as a double inequality.",
             dbl(lo, hi), [(dbl(-hi, -lo), "only-flip"), (dbl(-Q(b), -Q(a)), "only-sign"), (dbl(hi, lo), "order", ("Зүүн талын тоо баруун талынхаасаа их байна. Дарааллыг шалгаарай.", "The number on the left is greater than the one on the right. Check the order.")), (dbl(a, b), "parallel-taken")],
             (f"$m = -\\frac{{1}}{{k}}$. $k = {rat(a)}$ үед $m = {rat(lo)}$, $k = {rat(b)}$ үед $m = {rat(hi)}$. $k$ өсөхөд $m$ мөн өснө. Иймд {dbl(lo, hi)}.",
              f"$m = -\\frac{{1}}{{k}}$. For $k = {rat(a)}$, $m = {rat(lo)}$ and for $k = {rat(b)}$, $m = {rat(hi)}$. As $k$ grows here, $m$ grows too. So {dbl(lo, hi)}."),
             ("Захын хоёр утгад перпендикуляр налалтыг олоод, аль нь бага болохыг шалгаарай.", "Find the perpendicular slope for the two end values and see which is smaller."),
             [f"Eq({S(a)}*{S(lo)}, -1)", f"Eq({S(b)}*{S(hi)}, -1)", f"{S(lo)} < {S(hi)}"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хэрчмийг харьцаагаар хуваах", "Dividing a segment in a ratio"),
         ("$A$-аас $B$ рүү $m : n$ харьцаа нь бүх замын $\\frac{m}{m + n}$ хэсэг.", "The ratio $m : n$ from $A$ to $B$ means the part $\\frac{m}{m + n}$ of the whole way."),
         ("Замын өгсөн хэсэгт байгаа цэгийг олох, хэсгийг нь цэгээс нь сэргээх.", "Find the point at a given part of the way, and the part from a point."),
         ("$P = A + t(B - A)$: $B - A$ нь координатуудын зөрүү, $t$ нь замын хэсэг. Хоёр координатад адилхан хэрэглэнэ.", "$P = A + t(B - A)$, where $B - A$ stands for the differences of the coordinates and $t$ is the part of the way. Use it for both coordinates."))


@D.kind("modelling", 1, [((-4, 6), (12, -2), "10:00", "10:40", "10:15", 40, 15), ((3, -5), (-12, 10), "14:20", "15:05", "14:50", 45, 30), ((1, 2), (26, -8), "9:50", "10:40", "10:10", 50, 20)])
def _(a, b, s, e, now, T, t):
    mins = lambda z: int(z.split(":")[0]) * 60 + int(z.split(":")[1])
    assert mins(e) - mins(s) == T and mins(now) - mins(s) == t and 15 < math.sqrt(d2(a, b)) / T * 60 < 40
    f = Q(t, T)
    p = on(a, b, f)
    assert p[0].q == p[1].q == 1
    return P(f"Дрон {s} цагт $A{pt(*a)}$ цэгээс хөөрч, шулуунаар тогтмол хурдтай нисээд {e} цагт $B{pt(*b)}$ цэгт буув. {now} цагт дрон ямар координаттай цэг дээр байсан бэ?",
             f"A drone left the point $A{pt(*a)}$ at {s}, flew in a straight line at a constant speed and landed at the point $B{pt(*b)}$ at {e}. What were the coordinates of the point above which it was at {now}?",
             pr(p), [(pr(on(b, a, f)), "wrong-end", ("$B$ цэгээс эхэлж тоолжээ. Дрон $A$-аас хөөрсөн.", "This starts from $B$. The drone left from $A$.")), (pr((p[0] - a[0], p[1] - a[1])), "start-forgotten", ("Энэ нь координатын өөрчлөлт. Түүнийг $A$-гийн координат дээр нэмээрэй.", "That is the change of the coordinates. Add it to the coordinates of $A$.")),
                     (pr((f * b[0], f * b[1])), "scaled-coordinates", ("$B$-гийн координатыг өөрийг нь үржүүлжээ. Координатын зөрүүг үржүүлнэ.", "The coordinates of $B$ themselves were multiplied. Multiply the differences.")), (pr(on(a, b, Q(1, 2))), "midpoint", ("Энэ нь замын дундаж цэг.", "That is the midpoint of the way."))],
             (f"Нийт ${T}$ минутын ${t}$ минут өнгөрсөн тул замын $\\frac{{{t}}}{{{T}}} = {rat(f)}$ хэсгийг туулсан. $x = {a[0]} + {rat(f)} \\cdot {par(b[0]-a[0])} = {p[0]}$, $y = {a[1]} + {rat(f)} \\cdot {par(b[1]-a[1])} = {p[1]}$.",
              f"${t}$ of the ${T}$ minutes have passed, so the drone has covered $\\frac{{{t}}}{{{T}}} = {rat(f)}$ of the way. $x = {a[0]} + {rat(f)} \\cdot {par(b[0]-a[0])} = {p[0]}$, $y = {a[1]} + {rat(f)} \\cdot {par(b[1]-a[1])} = {p[1]}$."),
             ("Хурд тогтмол тул өнгөрсөн хугацааны хэсэг нь туулсан замын хэсэгтэй тэнцүү.", "The speed is constant, so the part of the time that has passed is the part of the way covered."),
             [f"Eq({a[0]}+Rational({t},{T})*({b[0]-a[0]}), {p[0]})", f"Eq({a[1]}+Rational({t},{T})*({b[1]-a[1]}), {p[1]})"])


@D.kind("find-the-mistake", 2, [(3, (1, 2), (9, -2)), (2, (-5, 4), (4, 10)), (4, (3, -1), (-7, 9))])
def _(k, a, w):
    b = on(a, w, k)
    r = on(a, b, Q(1, k + 1))
    assert r == on(a, w, Q(k, k + 1)) and all(v.q == 1 for v in (*b, *r))
    return P(f"$P$ цэг $AB$ хэрчмийг $A$-аас эхлэн $1 : {k}$ харьцаагаар хуваана. Номин «замын $\\frac{{1}}{{{k}}}$ хэсэг» гэж бодоод $P{pt(*w)}$ гэсэн буруу хариу гаргажээ. $A{pt(*a)}$ бол $P$ цэгийн зөв координатыг олоорой.",
             f"The point $P$ divides the segment $AB$, starting from $A$, in the ratio $1 : {k}$. Nomin thought “$\\frac{{1}}{{{k}}}$ of the way” and got the wrong answer $P{pt(*w)}$. If $A{pt(*a)}$, find the correct coordinates of $P$.",
             pr(r), [(pr(on(a, b, Q(k, k + 1))), "wrong-end", ("$P$-г $B$-ээс эхэлж тоолжээ.", "This counts from $B$.")), (pr(b), "halfway", ("Энэ нь $B$ цэг.", "That is the point $B$.")), (pr(on(a, w, Q(1, k + 1))), "part-of-part", ("Энэ нь буруу хариу хүртэлх замын хэсэг. Бүх $AB$ замын хэсгийг олоорой.", "That is a part of the way to the wrong point. Find the part of the whole way $AB$."))],
             (f"Номингийн цэг $A$-аас замын $\\frac{{1}}{{{k}}}$ хэсэгт байгаа тул $B$ нь ${k}$ дахин хол: $B{pt(*b)}$. $1 : {k}$ харьцаанд $1 + {k} = {k+1}$ хэсэг байна. Иймд $P$ нь замын $\\frac{{1}}{{{k+1}}}$ хэсэгт: ${pt(*r)}$.",
              f"Nomin's point is $\\frac{{1}}{{{k}}}$ of the way from $A$, so $B$ is ${k}$ times as far: $B{pt(*b)}$. The ratio $1 : {k}$ has $1 + {k} = {k+1}$ parts. So $P$ is $\\frac{{1}}{{{k+1}}}$ of the way: ${pt(*r)}$."),
             ("Буруу хариунаас эхлээд $B$ цэгийг сэргээж болно.", "From the wrong answer you can first recover the point $B$."),
             [f"Eq({k}*({r[i]}-({a[i]})), ({b[i]})-({r[i]}))" for i in (0, 1)] + [f"Eq({k}*({w[i]}-({a[i]})), {b[i]}-({a[i]}))" for i in (0, 1)])


@D.kind("figure", 2, [((2, 1), (5, -3), 100, 80, 20), ((-4, 1), (-1, 3), 100, 85, 25), ((6, -2), (1, 0), 90, 70, 30)])
def _(a, p, s, m, e):
    f = Q(s - e, s - m)
    b = on(a, p, f)
    assert f.q == 1
    return P(f"Дрон шулуунаар тогтмол хурдтай нисэхэд цэнэг нь жигд буурна. Зурагт $A$ цэгт цэнэг ${s}\\%$, $P$ цэгт ${m}\\%$ байв. Дрон чиглэлээ өөрчлөлгүй нисэж, цэнэг ${e}\\%$ болоход $B$ цэгт буув. $B$-гийн координатыг олоорой.",
             f"A drone flies in a straight line at a constant speed and its battery level drops steadily. At $A$ in the figure the level was ${s}\\%$ and at $P$ it was ${m}\\%$. The drone kept its direction and landed at $B$ when the level was ${e}\\%$. Find the coordinates of $B$.",
             pr(b), [(pr(on(a, p, f + 1)), "count-off", (f"$P$-ээс цааш ${f}$ ийм зам нэмжээ. ${f}$ нь $A$-аас тоолсон тоо.", f"This adds ${f}$ such stretches after $P$. The ${f}$ counts from $A$.")), (pr(on(a, p, f - 1)), "count-off", ("Нэг хэсэг дутуу байна. Цэнэгийн бууралтыг $A$-аас нь тооцоорой.", "One stretch is missing. Count the drop of the level from $A$.")), (pr((f * p[0], f * p[1])), "scaled-coordinates", ("$P$-гийн координатыг өөрийг нь үржүүлжээ. Координатын өөрчлөлтийг үржүүлнэ.", "The coordinates of $P$ themselves were multiplied. Multiply the changes."))],
             (f"$A$-аас $P$ хүртэл цэнэг ${s} - {m} = {s-m}\\%$, $A$-аас $B$ хүртэл ${s} - {e} = {s-e}\\%$ буурна. Иймд $AB$ зам $AP$ замаас ${s-e} : {s-m} = {f}$ дахин урт. $x = {a[0]} + {f} \\cdot {par(p[0]-a[0])} = {b[0]}$, $y = {a[1]} + {f} \\cdot {par(p[1]-a[1])} = {b[1]}$.",
              f"From $A$ to $P$ the level drops by ${s} - {m} = {s-m}\\%$, from $A$ to $B$ by ${s} - {e} = {s-e}\\%$. So the way $AB$ is ${s-e} : {s-m} = {f}$ times as long as $AP$. $x = {a[0]} + {f} \\cdot {par(p[0]-a[0])} = {b[0]}$, $y = {a[1]} + {f} \\cdot {par(p[1]-a[1])} = {b[1]}$."),
             ("Цэнэгийн бууралт нь туулсан замтай пропорционал.", "The drop of the level is proportional to the distance flown."),
             [f"Eq(({b[i]}-({a[i]}))*{s-m}, ({p[i]}-({a[i]}))*{s-e})" for i in (0, 1)], fig=plane(points=[(*a, "A"), (*p, "P")]))


@D.kind("multi-step", 2, [((-3, 2), (12, 22), 4), ((7, -4), (-5, 12), 3), ((1, -9), (19, 15), 5)])
def _(a, b, k):
    L = math.isqrt(int(d2(a, b)))
    assert L * L == d2(a, b)
    p, q = on(a, b, Q(1, k + 1)), on(b, a, Q(1, k + 1))
    r = L * Q(k - 1, k + 1)
    assert d2(p, q) == r * r
    return P(f"$A{pt(*a)}$, $B{pt(*b)}$ цэг өгөв. $P$ цэг $AB$ хэрчмийг $A$-аас эхлэн $1 : {k}$ харьцаагаар хуваана. $R$ цэг мөн хэрчмийг яг ийм харьцаагаар, гэхдээ $B$-ээс эхлэн хуваана. $PR$ хэрчмийн уртыг олоорой.",
             f"The points are $A{pt(*a)}$ and $B{pt(*b)}$. The point $P$ divides the segment $AB$ in the ratio $1 : {k}$ starting from $A$, and $R$ divides the same segment in the same ratio but starting from $B$. Find the length of the segment $PR$.",
             n(r), [(n(L * Q(k - 2, k)), "ratio-as-fraction"), (n(L * Q(k, k + 1)), "one-end", ("Зөвхөн нэг үзүүрээс нь хасчээ.", "Only one end was taken off.")), (n(L), "halfway", ("Энэ нь бүх $AB$ хэрчмийн урт.", "That is the length of the whole segment $AB$.")), (n(L * Q(2, k + 1)), "opposite", ("Энэ нь захын хоёр хэсгийн нийлбэр.", "That is the two outer parts together."))],
             (f"$AB = {root_(a, b)} = {L}$. Хэрчмийг $1 + {k} = {k+1}$ тэнцүү хэсэгт хуваавал $AP$ ба $RB$ тус бүр нэг хэсэг, $PR$ нь ${k-1}$ хэсэг болно. $PR = \\frac{{{k-1}}}{{{k+1}}} \\cdot {L} = {rat(r)}$.",
              f"$AB = {root_(a, b)} = {L}$. Cut the segment into $1 + {k} = {k+1}$ equal parts: $AP$ and $RB$ are one part each, so $PR$ is ${k-1}$ parts. $PR = \\frac{{{k-1}}}{{{k+1}}} \\cdot {L} = {rat(r)}$."),
             ("Хэрчмийг хэдэн тэнцүү хэсэгт хуваахыг эхлээд олоорой.", "First find into how many equal parts the segment is cut."),
             [f"Eq(({S(p[0])}-({S(q[0])}))**2 + ({S(p[1])}-({S(q[1])}))**2, {S(r)}**2)"])


@D.kind("figure", 3, [((-5, -3), (4, 6), 1, 1, 4), ((-6, 5), (6, -1), 0, -1, 4), ((-5, 6), (5, -2), 1, -5, 1)])
def _(a, b, ax, lo, hi):
    c = sorted((a[ax], b[ax]))
    ins = Q(min(hi, c[1]) - max(lo, c[0]), c[1] - c[0])
    T = c[1] - c[0]
    x, y = (-6, 6), (-6, 6)
    R_ = [(lo, y[0]), (hi, y[0]), (hi, y[1]), (lo, y[1])] if ax == 0 else [(x[0], lo), (x[1], lo), (x[1], hi), (x[0], hi)]
    w = "xy"[ax]
    s, e = max(lo, c[0]), min(hi, c[1])
    out = max(Q(lo - a[ax], b[ax] - a[ax]), Q(hi - a[ax], b[ax] - a[ax]))  # where the path leaves the strip
    # second way: sample the segment
    N = 5040
    cnt = sum(lo * 2 * N <= 2 * N * a[ax] + (i * 2 + 1) * (b[ax] - a[ax]) <= hi * 2 * N for i in range(N))
    assert Q(cnt, N) == ins
    return P("Зурагт сүүдэрлэсэн зурвас нь нуур, $AB$ хэрчим нь дроны нислэгийн зам. Замын ямар хэсэг нь нуурын дээгүүр өнгөрөх вэ? Бутархайгаар бичээрэй.",
             "In the figure the shaded strip is a lake and the segment $AB$ is the path of a drone. What part of the path is above the lake? Write a fraction.",
             n(ins), [(n(1 - ins), "opposite", ("Энэ нь хуурай газрын дээгүүрх хэсэг.", "That is the part above dry land.")),
                      (n(Q(hi - lo, T)) if Q(hi - lo, T) != ins else n(Q(hi - lo, 12)), "wrong-whole", ("Зурвасын бүтэн өргөнийг авчээ. Зам нуурын дээр төгссөн.", "The full width of the strip was used. The path ends above the lake.") if Q(hi - lo, T) != ins else ("Торны бүх өргөнд хуваажээ. $AB$ замын өөрчлөлтөд хуваана.", "This divides by the width of the whole grid. Divide by the change along $AB$.")),
                      (n(Q(e - s, T - (e - s))) , "part-to-part", ("Нуурын хэсгийг хуурай хэсэгт хуваажээ. Бүх замд хуваана.", "The part above the lake was divided by the part above land. Divide by the whole path.")),
                      *([(n(out), "to-far-shore", ("$A$-аас нуурын цаад эрэг хүртэлх замыг авчээ. Нуурт хүрэхээс өмнөх хэсгийг хасна.", "This is the way from $A$ to the far shore. Take off the part before the lake."))] if out < 1 else [])],
             (f"$A$-аас $B$ хүртэл ${w}$ координат нийт {W(T, 'ins')} өөрчлөгдөнө. Нуурын дээр ${w}$ нь ${s}$ ба ${e}$ хоёрын хооронд байна, өөрөөр хэлбэл {W(e-s, 'ins')} өөрчлөгдөнө. Хэсэг нь $\\frac{{{e-s}}}{{{T}}}{'' if math.gcd(e-s, T) == 1 else ' = ' + rat(ins)}$.",
              f"From $A$ to $B$ the ${w}$-coordinate changes by ${T}$ in all. Above the lake ${w}$ is between ${s}$ and ${e}$, a change of ${e-s}$. The part is $\\frac{{{e-s}}}{{{T}}}{'' if math.gcd(e-s, T) == 1 else ' = ' + rat(ins)}$."),
             ("Хэрчмийн уртын хэсэг нь нэг координатын өөрчлөлтийн хэсэгтэй тэнцүү.", "The part of the length is the same as the part of the change in one coordinate."),
             [f"Eq(Rational({e-s}, {T}), {S(ins)})"], fig=plane(regions=[[(float(p), float(q)) for p, q in R_]], paths=[fl([a, b])], points=[(*a, "A"), (*b, "B")]))


@D.kind("figure", 3, [((-6, -4), (3, -1), (0, 5), 1, 2), ((-3, 5), (-6, -4), (6, 1), 2, 1), ((5, -5), (-5, -3), (3, 3), 1, 3)])
def _(a, b, c, m, k):
    t = Q(m, m + k)
    p, q = on(a, b, t), on(a, c, t)
    N = d2(b, c)
    assert d2(p, q) == t * t * N
    v = lambda f: f"${fr(Q(f).p, N, Q(f).q)}$"
    if p[0].q == p[1].q == q[0].q == q[1].q == 1:
        mid = f"$P{pt(*p)}$, $R{pt(*q)}$"
    else:
        mid = f"$P\\left({rat(p[0])},\\ {rat(p[1])}\\right)$, $R\\left({rat(q[0])},\\ {rat(q[1])}\\right)$"
    dx, dy = abs(p[0] - q[0]), abs(p[1] - q[1])
    sq = lambda z: f"{rat(z)}^2" if z.q == 1 else f"\\left({rat(z)}\\right)^2"
    return P(f"Зурагт $ABC$ гурвалжныг үзүүлэв. $P$ цэг $AB$ талыг, $R$ цэг $AC$ талыг $A$-аас эхлэн $AP : PB = AR : RC = {m} : {k}$ байхаар хуваана. $PR$ хэрчмийн яг уртыг олоорой.",
             f"The figure shows triangle $ABC$. The points $P$ on $AB$ and $R$ on $AC$ divide these sides, starting from $A$, so that $AP : PB = AR : RC = {m} : {k}$. Find the exact length of the segment $PR$.",
             v(t), [(v(Q(m, k)), "ratio-as-fraction"), (v(1), "halfway", ("Энэ нь $BC$ талын урт.", "That is the length of the side $BC$.")), (v(1 - t), "wrong-end", ("Хуваах цэгийг $A$ биш талаас нь эхэлж тоолжээ.", "The parts were counted from the end that is not $A$.")), (v(Q(1, 2)) if t != Q(1, 2) else v(2), "midpoint", ("Дундаж цэг гэж үзжээ.", "This takes the points for midpoints."))],
             (f"${m} : {k}$ харьцаанд цэг нь $A$-аас замын ${rat(t)}$ хэсэгт байна: {mid}. $PR = \\sqrt{{{sq(dx)} + {sq(dy)}}} = {fr(t.p, N, t.q)}$.", f"With the ratio ${m} : {k}$ the points are ${rat(t)}$ of the way from $A$: {mid}. $PR = \\sqrt{{{sq(dx)} + {sq(dy)}}} = {fr(t.p, N, t.q)}$."),
             ("$P$ ба $R$ цэгийн координатыг олоорой.", "Find the coordinates of $P$ and $R$."),
             [f"Eq(sqrt(({S(p[0])}-({S(q[0])}))**2 + ({S(p[1])}-({S(q[1])}))**2), {S(t)}*sqrt({N}))"], fig=plane(paths=[fl([a, b, c, a])], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Дүрсээс шулууны тэгшитгэл рүү", "From a figure to the equation of a line"),
         ("Эхлээд налалтыг, дараа нь шулууны дайрах цэгийг олно.", "Find the slope first, then a point that the line passes through."),
         ("Дүрсийн чанараас шулууны налалт ба цэгийг олж тэгшитгэл бичих.", "Get a slope and a point from a property of a figure and write the equation."),
         ("Налалт ба цэгийг мэдвэл $y = mx + b$ тэгшитгэлд цэгийн координатыг орлуулж $b$-г олно.", "Once the slope and a point are known, put the point into $y = mx + b$ to find $b$."))


@E.kind("figure", 1, [((-5, -2), (1, 0), (3, 4)), ((-4, 5), (-2, 1), (3, -1)), ((-2, -5), (4, -1), (3, 4))])
def _(a, b, c):
    m = slope(a, b)
    k = c[1] - m * c[0]
    ab = a[1] - m * a[0]
    dd = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    assert dd[1] == m * dd[0] + k and k.q == 1
    return P("Зурагт $ABCD$ параллелограммын $A$, $B$, $C$ оройг үзүүлэв. $CD$ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "The figure shows the vertices $A$, $B$ and $C$ of the parallelogram $ABCD$. Write the equation of the line $CD$ in the form $y = mx + b$.",
             Y(m, k), [(Y(-1 / m, c[1] + c[0] / m), "perpendicular-taken", ("Энэ шулуун $AB$-д перпендикуляр. $CD$ нь $AB$-тэй параллель.", "This line is perpendicular to $AB$. $CD$ is parallel to $AB$.")), (Y(m, ab), "same-line", ("Энэ нь $AB$ шулуун өөрөө.", "That is the line $AB$ itself.")), (Y(m, c[1]), "point-as-b", ("$C$ цэгийн $y$ координатыг $b$ гэж авчээ. $b$ нь $x = 0$ үеийн утга.", "The $y$-coordinate of $C$ was taken for $b$. But $b$ is the value at $x = 0$."))],
             (f"$CD$ нь $AB$-тэй параллель тул налалт нь $\\frac{{{b[1]} - {par(a[1])}}}{{{b[0]} - {par(a[0])}}} = {rat(m)}$. $C{pt(*c)}$ цэгийг орлуулбал ${c[1]} = {rat(m)} \\cdot {par(c[0])} + b$, $b = {rat(k)}$. Иймд {Y(m, k)}.", f"$CD$ is parallel to $AB$, so its slope is $\\frac{{{b[1]} - {par(a[1])}}}{{{b[0]} - {par(a[0])}}} = {rat(m)}$. Putting in $C{pt(*c)}$: ${c[1]} = {rat(m)} \\cdot {par(c[0])} + b$, $b = {rat(k)}$. So {Y(m, k)}."),
             ("$D$ оройг олохгүйгээр бодож болно. $CD$ ямар талтай параллель вэ?", "You can do it without the vertex $D$. To which side is $CD$ parallel?"),
             [f"Eq({dd[1]}, {S(m)}*({dd[0]})+({S(k)}))", f"Eq({c[1]}, {S(m)}*({c[0]})+({S(k)}))"], fig=plane(paths=[fl([a, b, c])], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@E.kind("recall", 2, [("y = 2x + 7", "4x - 2y = 6", 2, 7, -3, 6), ("y = -3x + 1", "6x + 2y = -14", -3, 1, -7, -14), ("y = \\frac{1}{2}x - 5", "x - 2y = -18", Q(1, 2), -5, 9, -18)])
def _(e1, e2, m, b1, b2, c):
    x = sp.Symbol("x")
    A_, B_ = {2: (4, -2), -3: (6, 2), Q(1, 2): (1, -2)}[m]
    assert sp.expand((c - A_ * x) / B_ - (m * x + b2)) == 0
    k = Q(b1 + b2, 2)
    return P(f"${e1}$ ба ${e2}$ шулуун параллель. Гурав дахь шулуун энэ хоёрын яг дундуур, хоёулангаас нь ижил зайд, параллель явна. Түүний тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             f"The lines ${e1}$ and ${e2}$ are parallel. A third line runs parallel to them exactly halfway between the two, at the same distance from both. Write its equation in the form $y = mx + b$.",
             Y(m, k), [(Y(m, Q(b1 + c, 2)), "not-solved-for-y", ("Хоёр дахь тэгшитгэлийн баруун талын тоог $b$ гэж авчээ. Эхлээд $y$-ийг илэрхийлээрэй.", "The number on the right of the second equation was taken for $b$. Solve it for $y$ first.")), (Y(m, b1 + b2), "not-halved", ("Нийлбэрийг хагаслаагүй байна.", "The sum was not halved.")), (Y(m, Q(b1 - b2, 2)), "subtracted", ("Дундаж олоход хасах биш, нэмнэ.", "For a mean the numbers are added, not subtracted.")), (Y(m, b2), "halfway", ("Энэ нь хоёр дахь шулуун өөрөө.", "That is the second line itself."))],
             (f"Хоёр дахь шулуун {Y(m, b2)}. Шулуунууд $y$ тэнхлэгийг ${b1}$ ба ${b2}$ өндөрт огтолно. Дундуурх шулуун эдгээрийн дундаж цэгийг дайрна: $\\frac{{{b1} + {par(b2)}}}{{2}} = {rat(k)}$. Иймд {Y(m, k)}.",
              f"The second line is {Y(m, b2)}. The lines cross the $y$-axis at the heights ${b1}$ and ${b2}$. The line halfway passes through the midpoint of these points: $\\frac{{{b1} + {par(b2)}}}{{2}} = {rat(k)}$. So {Y(m, k)}."),
             ("Гурван шулуун $y$ тэнхлэгийг хаана огтлохыг хараарай.", "Look at where the three lines cross the $y$-axis."),
             [f"Eq(Rational({b1}+({b2}),2), {S(k)})", f"Eq({b1}-({S(k)}), {S(k)}-({b2}))"])


@E.kind("reverse", 2, [((2, 4, 6), 3, 2), ((-3, 3, 9), Q(-4, 3), 3), ((4, 8, 12), Q(1, 2), -2)])
def _(xs, m, b):
    m = Q(m)
    ys = [m * x + b for x in xs]
    p = -1 / m
    return P("Хүснэгтэд $l$ шулууны гурван цэгийг өгөв." + table(["$x$", *[f"${x}$" for x in xs]], [["$y$", *[n(y) for y in ys]]]) + "$l$ шулуун $y$ тэнхлэгийг огтлох цэгт түүнд перпендикуляр шулуун татав. Энэ шулууны тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.",
             "The table gives three points of the line $l$." + table(["$x$", *[f"${x}$" for x in xs]], [["$y$", *[n(y) for y in ys]]]) + "A line perpendicular to it is drawn through the point where $l$ crosses the $y$-axis. Write the equation of that line in the form $y = mx + b$.",
             Y(p, b), [(Y(-m, b), "only-sign"), (Y(-p, b), "only-flip"), (Y(p, ys[0]), "point-as-b", ("Хүснэгтийн эхний $y$ утгыг $b$ гэж авчээ. $b$ нь $x = 0$ үеийн утга.", "The first $y$ of the table was taken for $b$. But $b$ is the value at $x = 0$.")), (Y(m, b), "parallel-taken", ("Энэ нь $l$ шулуун өөрөө.", "That is the line $l$ itself."))],
             (f"$l$-ийн налалт $\\frac{{{rat(ys[1])} - {par(ys[0])}}}{{{xs[1]} - {par(xs[0])}}} = {rat(m)}$. ${rat(ys[0])} = {rat(m)} \\cdot {par(xs[0])} + b$ тул $b = {b}$. Перпендикуляр налалт ${rat(p)}$, огтлох цэг $(0,\\ {b})$ хэвээр: {Y(p, b)}.",
              f"The slope of $l$ is $\\frac{{{rat(ys[1])} - {par(ys[0])}}}{{{xs[1]} - {par(xs[0])}}} = {rat(m)}$. From ${rat(ys[0])} = {rat(m)} \\cdot {par(xs[0])} + b$ we get $b = {b}$. The perpendicular slope is ${rat(p)}$ and the point $(0,\\ {b})$ stays: {Y(p, b)}."),
             ("Хүснэгтэд $x = 0$ байхгүй. $l$-ийн тэгшитгэлийг эхлээд бичээрэй.", "The table has no $x = 0$. Write the equation of $l$ first."),
             [f"Eq({S(m)}*{S(p)}, -1)", *[f"Eq({S(y)}, {S(m)}*({x})+({b}))" for x, y in zip(xs, ys)]])


@E.kind("figure", 2, [((-4, -3), (4, 1), (0, 4), (-4, 2)), ((-5, 2), (1, -4), (3, 2), (1, 4)), ((-6, -1), (6, -5), (5, 2), (-1, 4))])
def _(a, b, c, d):
    mid = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    top = (Q(c[0] + d[0], 2), Q(c[1] + d[1], 2))
    s = slope(a, b)
    m = -1 / s
    k = mid[1] - m * mid[0]
    assert slope(d, c) == s and slope(mid, top) == m and d2(a, d) == d2(b, c) and d2(a, b) != d2(c, d)
    return P("Зурагт адил хажуут $ABCD$ трапецыг үзүүлэв, $AB \\parallel CD$. Трапецын тэгш хэмийн тэнхлэгийн тэгшитгэлийг $y = mx + b$ хэлбэрээр бичээрэй.", "The figure shows the isosceles trapezoid $ABCD$ with $AB \\parallel CD$. Write the equation of its axis of symmetry in the form $y = mx + b$.",
             Y(m, k), [(Y(s, mid[1] - s * mid[0]), "parallel-taken", ("Энэ нь $AB$ суурийн шулуун. Тэнхлэг суурьтай перпендикуляр.", "That is the line of the base $AB$. The axis is perpendicular to it.")), (Y(-s, mid[1] + s * mid[0]) if -s != m else Y(m, a[1] - m * a[0]), "only-sign" if -s != m else "through-vertex", *([] if -s != m else [("Перпендикулярыг $A$ оройгоор татжээ. Тэнхлэг суурийн дундаж цэгийг дайрна.", "The perpendicular was drawn through the vertex $A$. The axis passes through the midpoint of the base.")])),
                       (Y(m, b[1] - m * b[0]), "through-vertex", ("Перпендикулярыг $B$ оройгоор татжээ. Тэнхлэг суурийн дундаж цэгийг дайрна.", "The perpendicular was drawn through the vertex $B$. The axis passes through the midpoint of the base.")), (Y(m, -k) if k else Y(m, 1), "sign", ("$b$-гийн тэмдгийг шалгаарай.", "Check the sign of $b$."))],
             (f"Тэнхлэг хоёр суурийн дундаж цэгийг дайрна: $AB$-гийнх ${pt(*mid)}$, $CD$-гийнх ${pt(*top)}$. $AB$-гийн налалт ${rat(s)}$, тэнхлэгийнх ${rat(m)}$. Иймд {Y(m, k)}.", f"The axis passes through the midpoints of the two bases: ${pt(*mid)}$ for $AB$ and ${pt(*top)}$ for $CD$. The slope of $AB$ is ${rat(s)}$ and the slope of the axis is ${rat(m)}$. So {Y(m, k)}."),
             ("Тэгш хэмээр $A$ нь $B$ дээр, $D$ нь $C$ дээр буух ёстой.", "The symmetry must carry $A$ to $B$ and $D$ to $C$."),
             [f"Eq({S(mid[1])}, {S(m)}*({S(mid[0])})+({S(k)}))", f"Eq({S(top[1])}, {S(m)}*({S(top[0])})+({S(k)}))", f"Eq({S(s)}*{S(m)}, -1)"], fig=plane(paths=[fl([a, b, c, d, a])], points=[(*p, l) for p, l in zip((a, b, c, d), "ABCD")]))


@E.kind("multi-step", 3, [(2, 3), (-3, 2), (Q(1, 2), 8)])
def _(p, q):
    p = Q(p)
    k = -1 / p
    x0 = -q / k
    b = -p * x0
    assert b.q == 1 and x0.q == 1
    pc = lin(p, 0)
    return P(f"$y = {pc} + b$ ба $y = kx + {q}$ шулуун хоорондоо перпендикуляр бөгөөд $x$ тэнхлэг дээр огтлолцоно. $(k,\\ b)$ хосыг олоорой.", f"The lines $y = {pc} + b$ and $y = kx + {q}$ are perpendicular and meet on the $x$-axis. Find the pair $(k,\\ b)$.",
             pr((k, b)), [(pr((k, -b)), "sign", ("Огтлолцлын цэгийг эхний тэгшитгэлд орлуулахад тэмдэг алдагджээ.", "A sign was lost in putting the meeting point into the first equation.")), (pr((-k, b)), "only-flip"), (pr((k, q)), "y-axis", ("Ингэвэл шулуунууд $y$ тэнхлэг дээр огтлолцоно.", "Then the lines meet on the $y$-axis.")), (pr((k, x0)), "halfway", ("Хоёр дахь тоо нь огтлолцлын цэгийн $x$ координат байна.", "The second number is the $x$-coordinate of the meeting point."))],
             (f"$k = {rat(k)}$. Хоёр дахь шулуунд $y = 0$ гэвэл ${lin(k, q)} = 0$, $x = {x0}$. Эхний шулуун мөн $({x0},\\ 0)$ цэгийг дайрна: ${rat(p)} \\cdot {par(x0)} + b = 0$, $b = {b}$.", f"$k = {rat(k)}$. With $y = 0$ the second line gives ${lin(k, q)} = 0$, $x = {x0}$. The first line passes through $({x0},\\ 0)$ too: ${rat(p)} \\cdot {par(x0)} + b = 0$, $b = {b}$."),
             ("Перпендикуляр нөхцөлөөс $k$-г, дараа нь $y = 0$ байх цэгийг олоорой.", "Find $k$ from the perpendicular condition, then the point where $y = 0$."),
             [f"Eq({S(p)}*{S(k)}, -1)", f"Eq({S(p)}*({x0})+({b}), 0)", f"Eq({S(k)}*({x0})+{q}, 0)"])


@E.kind("figure", 3, [((-4, -1), (2, -4), (4, 0)), ((0, -4), (-3, 2), (3, 5)), ((-3, 3), (3, 5), (5, -1))])
def _(a, b, c):
    d = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    V = [a, b, c, d]
    assert (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1]) == 0 and max(abs(v) for v in d) <= 6

    def side(p, q, inner):
        m = slope(p, q)
        k = p[1] - m * p[0]
        assert inner[1] != m * inner[0] + k
        return ("\\ge" if inner[1] > m * inner[0] + k else "\\le"), m, k
    I = lambda t: f"$y {t[0]} {lin(t[1], t[2])}$"
    T = [side(a, b, c), side(b, c, d), side(c, d, a), side(d, a, b)]
    ok = lambda t, x, y: (y >= t[1] * x + t[2]) if t[0] == "\\ge" else (y <= t[1] * x + t[2])
    # a second way: inside means both coordinates along the sides are between 0 and 1
    e, f = (b[0] - a[0], b[1] - a[1]), (d[0] - a[0], d[1] - a[1])
    for x in range(-7, 8):
        for y in range(-7, 8):
            s_, t_ = [Q((x - a[0]) * w[0] + (y - a[1]) * w[1], w[0] ** 2 + w[1] ** 2) for w in (e, f)]
            assert (0 <= s_ <= 1 and 0 <= t_ <= 1) == all(ok(t, x, y) for t in T)
    g, m, k = T[3]
    o = "\\le" if g == "\\ge" else "\\ge"
    rows = [["$AB$", I(T[0])], ["$BC$", I(T[1])], ["$CD$", I(T[2])]]
    return P("Зурагт $ABCD$ тэгш өнцөгтийн $A$, $B$, $C$ оройг үзүүлэв. Тэгш өнцөгтийн дотор ба талууд дээрх бүх $(x,\\ y)$ цэг дөрвөн тэнцэтгэл бишийг зэрэг хангана. Гурвыг нь хүснэгтэд өгөв." + table(["Тал", "Тэнцэтгэл биш"], rows) + "$DA$ талд харгалзах дөрөв дэхийг $y \\le mx + b$ эсвэл $y \\ge mx + b$ хэлбэрээр бичээрэй.",
             "The figure shows the vertices $A$, $B$ and $C$ of the rectangle $ABCD$. All the points $(x,\\ y)$ inside the rectangle and on its sides satisfy four inequalities at once. Three of them are in the table." + table(["Side", "Inequality"], rows) + "Write the fourth one, for the side $DA$, in the form $y \\le mx + b$ or $y \\ge mx + b$.",
             I((g, m, k)), [(I((o, m, k)), "opposite", ("Шулуун зөв ч тэмдэг эсрэг байна. $B$ цэгийг орлуулж шалгаарай.", "The line is right but the sign is the wrong way round. Test the point $B$.")),
                            (I((g, m, T[1][2])), "wrong-side", ("Энэ шулуун $BC$ талыг агуулна. $DA$ тал $A$ оройг дайрна.", "This is the line of the side $BC$. The side $DA$ passes through $A$.")),
                            (I((g, -m, a[1] + m * a[0])), "sign", ("Налалтын тэмдэг буруу. $DA$ нь $BC$-тэй параллель.", "The sign of the slope is wrong. $DA$ is parallel to $BC$.")),
                            (I((g, T[0][1], T[0][2])), "parallel-taken", ("Энэ шулуун $AB$ талыг агуулна. $DA$ нь $AB$-д перпендикуляр.", "This is the line of the side $AB$. $DA$ is perpendicular to $AB$."))],
             (f"$DA$ нь $BC$-тэй параллель тул налалт нь ${rat(m)}$. $A{pt(*a)}$ цэгийг орлуулбал ${a[1]} = {rat(m)} \\cdot {par(a[0])} + b$, $b = {rat(k)}$. Тэгш өнцөгтийн $B{pt(*b)}$ оройд шулууны утга ${rat(m * b[0] + k)}$, харин $y = {b[1]}$. Иймд {I((g, m, k))}.",
              f"$DA$ is parallel to $BC$, so its slope is ${rat(m)}$. Putting in $A{pt(*a)}$: ${a[1]} = {rat(m)} \\cdot {par(a[0])} + b$, $b = {rat(k)}$. At the vertex $B{pt(*b)}$ of the rectangle the line has the value ${rat(m * b[0] + k)}$, while $y = {b[1]}$. So {I((g, m, k))}."),
             ("$DA$ шулууны тэгшитгэлийг олоод, тэгш өнцөгт түүний аль талд байгааг нэг оройгоор шалгаарай.", "Find the equation of the line $DA$, then use one vertex to see on which side of it the rectangle lies."),
             [f"Eq({a[1]}, {S(m)}*({a[0]})+({S(k)}))", f"Eq({d[1]}, {S(m)}*({d[0]})+({S(k)}))", f"{b[1]} {'>' if g == '\\ge' else '<'} {S(m)}*({b[0]})+({S(k)})", f"Eq({S(m)}*{S(T[0][1])}, -1)"],
             fig=plane(paths=[fl([a, b, c])], points=[(*q, l) for q, l in zip((a, b, c), "ABC")]))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Дүрсийг координатаар таних", "Recognising figures by coordinates"),
          ("Талын урт, налалт, диагоналийн дундаж цэг дүрсийн төрлийг тогтооно.", "Lengths and slopes of sides and midpoints of diagonals decide what a figure is."),
          ("Дөрвөн өнцөгт, гурвалжны төрлийг тооцоогоор батлах, дутуу оройг олох.", "Prove what kind of quadrilateral or triangle it is and find a missing vertex."),
          ("Диагоналиуд нэг дундаж цэгтэй бол параллелограмм. Үүн дээр диагоналиуд тэнцүү бол тэгш өнцөгт, перпендикуляр бол ромб, хоёулаа биелбэл квадрат.", "If the diagonals share a midpoint it is a parallelogram. If they are also equal it is a rectangle, if they are perpendicular a rhombus, and if both hold a square."))

FAC = [
    (("$ABCD$ гүдгэр дөрвөн өнцөгт", "$ABCD$ is a convex quadrilateral"), ("параллелограмм", "a parallelogram"),
     [("$AB \\parallel CD$ ба $AD \\parallel BC$", "$AB \\parallel CD$ and $AD \\parallel BC$"), ("$AB = CD$", "$AB = CD$"), ("$AC$ ба $BD$ нэг дундаж цэгтэй", "$AC$ and $BD$ have the same midpoint"), ("$AC = BD$", "$AC = BD$")], (1, 3),
     [((1, 2), "Эсрэг хоёр тал тэнцүү байх нь дангаараа хүрэлцэхгүй. Жишээ нь адил хажуут трапецад ийм байдаг.", "One pair of equal opposite sides is not enough alone. An isosceles trapezoid has it too."), ((1, 4), "Диагоналиуд тэнцүү байх нь хүрэлцэхгүй. Адил хажуут трапецад ч тэнцүү.", "Equal diagonals are not enough. They are equal in an isosceles trapezoid too."), ((3, 4), "Диагоналиуд тэнцүү байх нь хүрэлцэхгүй. Адил хажуут трапецад ч тэнцүү.", "Equal diagonals are not enough. They are equal in an isosceles trapezoid too.")],
     ("Эсрэг талууд хос хосоороо параллель бол тодорхойлолт ёсоор параллелограмм. Диагоналиуд нэг дундаж цэгтэй бол мөн параллелограмм. $2$ ба $4$ дүгээр баримт адил хажуут трапецад ч биелнэ.", "Two pairs of parallel opposite sides is the definition. Diagonals with a common midpoint also give a parallelogram. Facts $2$ and $4$ also hold in an isosceles trapezoid.")),
    (("$ABCD$ параллелограмм гэдгийг мэднэ", "It is known that $ABCD$ is a parallelogram"), ("тэгш өнцөгт", "a rectangle"),
     [("$AB = CD$", "$AB = CD$"), ("$AC = BD$", "$AC = BD$"), ("$AB \\perp BC$", "$AB \\perp BC$"), ("$AB = BC$", "$AB = BC$")], (2, 3),
     [((1, 2), "$AB = CD$ нь параллелограмм бүрд биелдэг.", "$AB = CD$ holds in every parallelogram."), ((3, 4), "$AB = BC$ нь ромбыг өгнө.", "$AB = BC$ gives a rhombus."), ((2, 4), "$AB = BC$ нь ромбыг өгнө.", "$AB = BC$ gives a rhombus.")],
     ("Параллелограммын диагоналиуд тэнцүү бол тэгш өнцөгт. Нэг өнцөг нь тэгш бол мөн тэгш өнцөгт. $1$ дүгээр баримт параллелограмм бүрд биелнэ, $4$ дүгээр баримт ромбыг өгнө.", "A parallelogram with equal diagonals is a rectangle. One with a right angle is a rectangle too. Fact $1$ holds in every parallelogram, and fact $4$ gives a rhombus.")),
    (("$ABCD$ параллелограмм гэдгийг мэднэ", "It is known that $ABCD$ is a parallelogram"), ("ромб", "a rhombus"),
     [("$AB = BC$", "$AB = BC$"), ("$AC = BD$", "$AC = BD$"), ("$AB \\perp BC$", "$AB \\perp BC$"), ("$AC \\perp BD$", "$AC \\perp BD$")], (1, 4),
     [((1, 2), "Диагоналиуд тэнцүү бол тэгш өнцөгт гарна.", "Equal diagonals give a rectangle."), ((3, 4), "Нэг өнцөг тэгш бол тэгш өнцөгт гарна.", "A right angle gives a rectangle."), ((2, 3), "Эдгээр баримт тэгш өнцөгтийг өгнө.", "These facts give a rectangle.")],
     ("Параллелограммын хоёр залгаа тал тэнцүү бол дөрвөн тал тэнцүү. Диагоналиуд нь перпендикуляр бол мөн ромб. $2$ ба $3$ дугаар баримт тэгш өнцөгтийг өгнө.", "If two neighbouring sides of a parallelogram are equal, all four are. If its diagonals are perpendicular it is a rhombus too. Facts $2$ and $3$ give a rectangle.")),
]


@F_.kind("recall", 1, [0, 1, 2])
def _(i):
    g, goal, facts, ok, wr, why = FAC[i]
    t = [table(h, [[f"${j+1}$", f[k]] for j, f in enumerate(facts)]) for k, h in enumerate((["Дугаар", "Баримт"], ["No.", "Fact"]))]
    w = lambda s: "$" + ",\\ ".join(map(str, s)) + "$"
    return P(f"{g[0]}. Хүснэгтийн баримт бүрийг тус тусад нь авч үзнэ.{t[0]}$ABCD$ нь {goal[0]} гэдгийг дангаараа баталж чадах бүх баримтын дугаарыг бичээрэй.",
             f"{g[1]}. Each fact in the table is considered on its own.{t[1]}Write the numbers of all the facts that are enough, alone, to prove that $ABCD$ is {goal[1]}.",
             w(ok), [(w(a), "not-enough", (b, c)) for a, b, c in wr], why, ("Баримт биелдэг боловч өөр төрлийн дүрс байж болох эсэхийг зурж үзээрэй.", "Try to draw a figure of another kind for which the fact still holds."), None)


@F_.kind("figure", 2, [([(-5, -1), (-1, -3), (1, 1), (-3, 3)], 3, (-5, 3)), ([(-4, -2), (2, -4), (4, 2), (-2, 4)], 0, (-5, 1)), ([(-3, -4), (-5, 0), (3, 4), (5, 0)], 1, (-6, 3))])
def _(R_, i, bad):
    assert all((R_[j][0] - R_[j - 1][0]) * (R_[(j + 1) % 4][0] - R_[j][0]) + (R_[j][1] - R_[j - 1][1]) * (R_[(j + 1) % 4][1] - R_[j][1]) == 0 for j in range(4))
    V = [bad if j == i else p for j, p in enumerate(R_)]
    dot = lambda j: (V[j - 1][0] - V[j][0]) * (V[(j + 1) % 4][0] - V[j][0]) + (V[j - 1][1] - V[j][1]) * (V[(j + 1) % 4][1] - V[j][1])
    o = (i + 2) % 4
    assert [j for j in range(4) if dot(j) == 0] == [o], [dot(j) for j in range(4)]
    L = "ABCD"
    a, b, c = V[(o - 1) % 4], V[o], V[(o + 1) % 4]
    new = R_[i]
    assert new == (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    la, lb, lc = L[(o - 1) % 4], L[o], L[(o + 1) % 4]
    dd = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
    return P("Зурагт байгаа $ABCD$ дөрвөн өнцөгтийн зөвхөн нэг оройг зөөхөд тэгш өнцөгт болно. Тэр оройн шинэ координатыг олоорой.", "Moving just one vertex of the quadrilateral $ABCD$ in the figure turns it into a rectangle. Find the new coordinates of that vertex.",
             pr(new), [(pr((a[0] + b[0] - c[0], a[1] + b[1] - c[1])), "wrong-pairing", ("Параллелограмм болох ч оройнууд нь $A$, $B$, $C$, $D$ дарааллаар оршихгүй.", "That makes a parallelogram, but its vertices are not in the order $ABCD$.")), (pr((b[0] + c[0] - a[0], b[1] + c[1] - a[1])), "wrong-pairing", ("Параллелограмм болох ч оройнууд нь $A$, $B$, $C$, $D$ дарааллаар оршихгүй.", "That makes a parallelogram, but its vertices are not in the order $ABCD$.")), (pr(bad), "not-moved", ("Энэ нь оройн одоогийн байрлал.", "That is where the vertex is now."))],
             (f"${la}{lb}$ ба ${lb}{lc}$ талын налалт ${rat(slope(a, b))}$ ба ${rat(slope(b, c))}$, үржвэр нь $-1$. Тэгш өнцөг зөвхөн ${lb}$ оройд байгаа тул эсрэг ${L[i]}$ оройг зөөнө. ${lb}$-ээс ${la}$ {'руу' if la == 'A' else 'рүү'} хийх шилжилтийг ${lc}${'-аас' if lc == 'A' else '-ээс'} эхлэн давтвал ${pt(*new)}$.",
              f"The sides ${la}{lb}$ and ${lb}{lc}$ have slopes ${rat(slope(a, b))}$ and ${rat(slope(b, c))}$ with product $-1$. The only right angle is at ${lb}$, so the opposite vertex ${L[i]}$ has to move. Repeating the step from ${lb}$ to ${la}$ starting at ${lc}$ gives ${pt(*new)}$."),
             ("Аль оройд тэгш өнцөг байгааг налалтаар шалгаарай.", "Use slopes to see at which vertex there is a right angle."),
             [f"Eq({S(slope(a, b))}*{S(slope(b, c))}, -1)", f"Eq({a[0]}+({c[0]})-({b[0]}), {new[0]})", f"Eq({a[1]}+({c[1]})-({b[1]}), {new[1]})"], fig=plane(paths=[fl([*V, V[0]])], points=[(*p, l) for p, l in zip(V, L)]))


SHP = {"rect": ("тэгш өнцөгт боловч квадрат биш", "a rectangle but not a square"), "rhomb": ("ромб боловч квадрат биш", "a rhombus but not a square"), "square": ("квадрат", "a square")}


def shape(h, g, same=True):
    if not same:
        return "none"
    eq, pe = h[0] ** 2 + h[1] ** 2 == g[0] ** 2 + g[1] ** 2, h[0] * g[0] + h[1] * g[1] == 0
    return "square" if eq and pe else "rect" if eq else "rhomb" if pe else "par"


@F_.kind("compare", 2, [("rect", [((1, 1), (4, 0), (0, 2)), ((0, 2), (3, 1), (-1, 3)), ((2, 1), (3, 4), (5, 0)), ((-1, 0), (2, 3), (4, -1))]),
                        ("rhomb", [((2, -1), (2, 4), (4, 2)), ((1, 3), (3, 2), (-2, 3)), ((0, 1), (5, 1), (1, 3)), ((-2, 2), (4, 2), (-1, 2))]),
                        ("square", [((3, 2), (4, 2), (-2, 4)), ((0, -1), (4, 3), (0, 5)), ((1, 0), (6, 3), (-1, 2)), ((-2, 1), (1, 4), (3, 2))])])
def _(goal, R_):
    kinds = [shape(h, g) for _, h, g in R_]
    assert kinds.count(goal) == 1
    i = kinds.index(goal)
    ends = lambda c, h: ((c[0] - h[0], c[1] - h[1]), (c[0] + h[0], c[1] + h[1]))
    rows = []
    for j, (c, h, g) in enumerate(R_):
        (p, q), (r, s) = ends(c, h), ends(c, g)
        rows.append([f"${j+1}$", f"{pr(p)}, {pr(q)}", f"{pr(r)}, {pr(s)}"])
    fb = {"rect": ("Энд диагоналиуд тэнцүү ч перпендикуляр биш.", "Here the diagonals are equal but not perpendicular."), "rhomb": ("Энд диагоналиуд перпендикуляр ч тэнцүү биш.", "Here the diagonals are perpendicular but not equal."), "square": ("Энд диагоналиуд тэнцүү бөгөөд перпендикуляр тул квадрат.", "Here the diagonals are equal and perpendicular, so it is a square."), "par": ("Энд диагоналиуд тэнцүү ч биш, перпендикуляр ч биш.", "Here the diagonals are neither equal nor perpendicular.")}
    c, h, g = R_[i]
    H, G = 4 * (h[0] ** 2 + h[1] ** 2), 4 * (g[0] ** 2 + g[1] ** 2)
    sl = lambda v: Q(v[1], v[0]) if v[0] else None
    st = lambda v, k: ("босоо", "is vertical")[k] if v[0] == 0 else ("хэвтээ", "is horizontal")[k] if v[1] == 0 else (f"${rat(sl(v))}$ налалттай", f"has slope ${rat(sl(v))}$")[k]
    end = {"rect": ("Диагоналиуд тэнцүү боловч перпендикуляр биш.", "The diagonals are equal but not perpendicular."), "rhomb": ("Диагоналиуд перпендикуляр боловч тэнцүү биш.", "The diagonals are perpendicular but not equal."), "square": ("Диагоналиуд тэнцүү бөгөөд перпендикуляр.", "The diagonals are equal and perpendicular.")}[goal]
    return P(f"Дөрвөн дөрвөн өнцөгт байна. Хүснэгтэд тус бүрийн хоёр диагоналийн үзүүрүүдийг өгөв.{table(['Дугаар', 'Нэг диагональ', 'Нөгөө диагональ'], rows)}Эдгээрийн нэг нь {SHP[goal][0]}. Түүний дугаарыг бичээрэй.",
             f"There are four quadrilaterals. The table gives the ends of the two diagonals of each.{table(['No.', 'One diagonal', 'Other diagonal'], rows)}One of them is {SHP[goal][1]}. Write its number.",
             f"${i+1}$", [(f"${j+1}$", "wrong-shape", fb[kinds[j]]) for j in range(4) if j != i],
             (f"Дөрвөн мөр бүрд диагоналиуд нэг дундаж цэгтэй тул бүгд параллелограмм. ${i+1}$ дугаартай мөрөнд диагоналийн уртын квадрат ${H}$ ба ${G}$. Нэг диагональ нь {st(h, 0)}, нөгөө нь {st(g, 0)}. {end[0]}",
              f"In every row the diagonals share a midpoint, so all four are parallelograms. In row ${i+1}$ the squares of the diagonals are ${H}$ and ${G}$. One diagonal {st(h, 1)} and the other {st(g, 1)}. {end[1]}"),
             ("Талуудыг олох хэрэггүй. Диагоналиудын дундаж цэг, урт, налалтыг харьцуулаарай.", "The sides are not needed. Compare the midpoints, lengths and slopes of the diagonals."),
             [f"{'Eq' if goal != 'rhomb' else 'Ne'}({H}, {G})", f"{'Eq' if goal != 'rect' else 'Ne'}({h[0]}*({g[0]})+({h[1]})*({g[1]}), 0)"])


@F_.kind("figure", 2, [((-5, -3), (3, 1), (4, 5), "y"), ((-2, -4), (4, -6), (3, 2), "y"), ((-5, -4), (-2, 2), (3, 4), "x")])
def _(a, b, c, ax):
    m = slope(a, b)
    k = c[1] - m * c[0]
    d = (Q(0), k) if ax == "y" else (-k / m, Q(0))
    assert d[0].q == d[1].q == 1
    q = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
    t = Q(c[0] - d[0]) / (b[0] - a[0])
    assert 0 < t != 1 and slope(a, d) != slope(b, c) if d[0] != a[0] and b[0] != c[0] else True
    flat = (Q(0), Q(c[1])) if ax == "y" else (Q(c[0]), Q(0))
    neg = (Q(0), c[1] + m * c[0]) if ax == "y" else (c[0] + c[1] / m, Q(0))
    return P(f"Зурагт $ABCD$ трапецын $A$, $B$, $C$ оройг үзүүлэв. $AB \\parallel CD$ бөгөөд $D$ орой ${ax}$ тэнхлэг дээр оршино. $D$-гийн координатыг олоорой.", f"The figure shows the vertices $A$, $B$ and $C$ of the trapezoid $ABCD$. $AB \\parallel CD$, and the vertex $D$ lies on the ${ax}$-axis. Find the coordinates of $D$.",
             pr(d), [(pr(q), "parallelogram-taken", (f"Ингэвэл параллелограмм болно, гэтэл энэ цэг ${ax}$ тэнхлэг дээр биш.", f"That would give a parallelogram, and the point is not on the ${ax}$-axis.")), (pr(neg), "slope-sign", ("$CD$-гийн налалтын тэмдгийг алджээ.", "The sign of the slope of $CD$ is wrong.")), (pr(flat), "flat-side", ("$CD$ талыг тэнхлэгтэй параллель гэж үзжээ. Тэр $AB$-тэй параллель.", "This takes $CD$ as parallel to an axis. It is parallel to $AB$."))],
             (f"$AB$-гийн налалт ${rat(m)}$, $CD$ мөн ийм налалттай. $C{pt(*c)}$ цэгийг дайрсан шулуун {Y(m, k)}. ${ax}$ тэнхлэг дээр ${'x' if ax == 'y' else 'y'} = 0$ тул $D{pt(*d)}$.", f"The slope of $AB$ is ${rat(m)}$ and $CD$ has the same slope. The line through $C{pt(*c)}$ is {Y(m, k)}. On the ${ax}$-axis ${'x' if ax == 'y' else 'y'} = 0$, so $D{pt(*d)}$."),
             ("$C$-г дайрсан, $AB$-тэй параллель шулууны тэгшитгэлийг бичээрэй.", "Write the equation of the line through $C$ parallel to $AB$."),
             [f"Eq(({c[1]}-({d[1]}))*({b[0]-a[0]}), ({c[0]}-({d[0]}))*({b[1]-a[1]}))"], fig=plane(paths=[fl([a, b, c])], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@F_.kind("reverse", 3, [((1, 1), (5, 4), 1), ((-2, 3), (3, -9), 0), ((4, -1), (-4, 5), 1)])
def _(a, b, ax):
    L = math.isqrt(int(d2(a, b)))
    assert L * L == d2(a, b)
    lo, hi = a[ax] - L, a[ax] + L
    D_ = f"D({a[0]},\\ k)" if ax else f"D(k,\\ {a[1]})"
    ks = lambda *v: "$" + ",\\ ".join(f"k = {x}" for x in v) + "$"
    leg = abs(a[0] - b[0]) + abs(a[1] - b[1])
    return P(f"$ABCD$ параллелограммын гурван орой нь $A{pt(*a)}$, $B{pt(*b)}$, ${D_}$. Параллелограмм ромб болох $k$-ийн хоёр утгыг олоорой.", f"Three vertices of the parallelogram $ABCD$ are $A{pt(*a)}$, $B{pt(*b)}$ and ${D_}$. Find the two values of $k$ for which it is a rhombus.",
             ks(lo, hi), [(ks(-L, L), "start-forgotten", ("Энэ нь $A$-аас тоолсон зай. $A$-гийн координатыг тооцоогүй байна.", "That is the distance counted from $A$. The coordinate of $A$ was left out.")), (ks(a[ax] - leg, a[ax] + leg), "legs-added"), (ks(-hi, -lo), "sign", ("Тэмдгийг алджээ. $A$ цэгээс хоёр тийш тоолоорой.", "The signs are wrong. Count both ways from $A$."))],
             (f"Ромбод $AD = AB$. $AB = {root_(a, b)} = {L}$. $A$ ба $D$ нэг {'босоо' if ax else 'хэвтээ'} шулуун дээр байгаа тул $|k - {par(a[ax])}| = {L}$. Иймд {ks(lo, hi)}.", f"In a rhombus $AD = AB$. $AB = {root_(a, b)} = {L}$. $A$ and $D$ lie on one {'vertical' if ax else 'horizontal'} line, so $|k - {par(a[ax])}| = {L}$. So {ks(lo, hi)}."),
             ("Параллелограммын хоёр залгаа тал тэнцүү бол ромб.", "A parallelogram with two equal neighbouring sides is a rhombus."),
             [f"Eq(({v}-({a[ax]}))**2, {d2(a, b)})" for v in (lo, hi)])


@F_.kind("figure", 3, [((1, 2), (5, 4)), ((-3, 6), (1, 4)), ((2, 3), (4, 7))])
def _(a, b):
    m = slope(a, b)
    f = lambda p, s: p[0] - p[1] / s
    k1, k2 = sorted((f(a, -1 / m), f(b, -1 / m)))
    assert k1.q == k2.q == 1
    ks = lambda *v: "$" + ",\\ ".join(f"({rat(x)},\\ 0)" for x in v) + "$"
    ca, cb = f(a, -1 / m), f(b, -1 / m)
    w1 = sorted((f(a, 1 / m), f(b, 1 / m)))
    p = -1 / m
    return P("Зурагт $A$, $B$ цэгийг үзүүлэв. $C$ цэг $x$ тэнхлэг дээр оршино. $ABC$ гурвалжны тэгш өнцөг нь $A$ эсвэл $B$ оройд байх $C$ цэгийн хоёр байрлалыг олж, координатыг нь бичээрэй.",
             "The figure shows the points $A$ and $B$. The point $C$ lies on the $x$-axis. Triangle $ABC$ has its right angle at $A$ or at $B$. Find the two possible positions of $C$ and write their coordinates.",
             ks(k1, k2), [(ks(*sorted((a[0], b[0]))), "vertical-taken", ("$A$, $B$-ээс $x$ тэнхлэгт босоо буулгажээ. $AB$-д перпендикуляр шулуун хэрэгтэй.", "This drops straight down from $A$ and $B$. The lines must be perpendicular to $AB$.")), *([(ks(*w1), "only-flip")] if w1[0] != w1[1] else []),
                          (ks(-k2, -k1), "sign", ("Тэмдгийг шалгаарай. Шулуун $x$ тэнхлэгийг аль талд огтлох вэ?", "Check the signs. On which side does the line cross the $x$-axis?"))],
             (f"$AB$-гийн налалт ${rat(m)}$, перпендикуляр налалт ${rat(p)}$. $A{pt(*a)}$ цэгийг дайрсан перпендикуляр {Y(p, a[1] - p * a[0])} шулуун $x$ тэнхлэгийг $({ca},\\ 0)$ цэгт, $B{pt(*b)}$ цэгийг дайрсан {Y(p, b[1] - p * b[0])} шулуун $({cb},\\ 0)$ цэгт огтолно.",
              f"The slope of $AB$ is ${rat(m)}$ and the perpendicular slope is ${rat(p)}$. The perpendicular through $A{pt(*a)}$ is {Y(p, a[1] - p * a[0])} and meets the $x$-axis at $({ca},\\ 0)$. The one through $B{pt(*b)}$ is {Y(p, b[1] - p * b[0])} and meets it at $({cb},\\ 0)$."),
             ("$A$ ба $B$ цэг бүрээр $AB$-д перпендикуляр шулуун татаарай.", "Through each of $A$ and $B$ draw the line perpendicular to $AB$."),
             [f"Eq(({ca}-({a[0]}))*({b[0]-a[0]}) + (0-({a[1]}))*({b[1]-a[1]}), 0)", f"Eq(({cb}-({b[0]}))*({b[0]-a[0]}) + (0-({b[1]}))*({b[1]-a[1]}), 0)"], fig=plane(x=(-8, 8), y=(-2, 8), points=[(*a, "A"), (*b, "B")]))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Үсгээр батлах", "Proving with letters"),
         ("Тоо нэг тохиолдлыг, үсэг бүх тохиолдлыг батална.", "Numbers prove one case. Letters prove every case."),
         ("Дүрсийг үсгэн координатаар байрлуулж, чанарыг нь ерөнхийд нь батлах, баталгааны алдааг олох.", "Place a figure with lettered coordinates, prove a property in general, and find a fault in a proof."),
         ("Урттай холбоотой бол зайн, хагаслахад дундаж цэгийн, чиглэлд налалтын томьёог үсэгтэй нь хэрэглэнэ.", "Use the distance formula for lengths, the midpoint formula for halves and slope for directions, with the letters kept."))


@G.kind("figure", 2, [("AD", "BC", "a + b - d", [("a + b + d", "sign", "Уртыг олохдоо $x$ координатуудыг хасна.", "For the length the $x$-coordinates are subtracted."), ("2a + 2b - 2d", "not-halved", "Дундаж цэгийн координатыг хагаслаагүй байна.", "The coordinates of the midpoints were not halved."), ("a - b + d", "sign", "$BC$-гийн дундаж цэгт $2a$ ба $2b$-г нэмнэ.", "For the midpoint of $BC$, $2a$ and $2b$ are added.")]),
                      ("AC", "BD", "a + d - b", [("a + b + d", "sign", "Уртыг олохдоо $x$ координатуудыг хасна.", "For the length the $x$-coordinates are subtracted."), ("2a + 2d - 2b", "not-halved", "Дундаж цэгийн координатыг хагаслаагүй байна.", "The coordinates of the midpoints were not halved."), ("a - b - d", "sign", "$BD$-гийн дундаж цэгт $2a$ ба $2d$-г нэмнэ.", "For the midpoint of $BD$, $2a$ and $2d$ are added.")]),
                      ("AD", "AC", "b - d", [("b + d", "sign", "Уртыг олохдоо $x$ координатуудыг хасна.", "For the length the $x$-coordinates are subtracted."), ("2b - 2d", "not-halved", "Энэ нь $DC$ талын урт.", "That is the length of the side $DC$."), ("a - d", "wrong-segment", "$AC$-гийн дундаж цэгт $A$ ба $C$ оройн координат орно.", "The midpoint of $AC$ uses the vertices $A$ and $C$.")])])
def _(s, t, ans, wr):
    a, b, c, d = sp.symbols("a b c d")
    V = {"A": (0, 0), "B": (2 * a, 0), "C": (2 * b, 2 * c), "D": (2 * d, 2 * c)}
    mid = lambda w: tuple(sp.expand(sum(V[l][i] for l in w) / 2) for i in (0, 1))
    m, k = mid(s), mid(t)
    val = {a: 4, b: 3, c: 2, d: 1}
    assert m[1] == k[1] and sp.expand(k[0] - m[0] - sp.sympify(ans)) == 0 and (k[0] - m[0]).subs(val) > 0
    num = {l: (float(sp.sympify(p[0]).subs(val)), float(sp.sympify(p[1]).subs(val))) for l, p in V.items()}
    num |= {"M": tuple(float(sp.sympify(q).subs(val)) for q in m), "N": tuple(float(sp.sympify(q).subs(val)) for q in k)}
    ob = [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("M", "N", color="accent")] + [seg(*w, dashed=True) for w in (s, t) if w in ("AC", "BD")]
    show = {"AD": "$(d,\\ c)$", "BC": "$(a + b,\\ c)$", "AC": "$(b,\\ c)$", "BD": "$(a + d,\\ c)$"}
    return P(f"Зурагт $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(2b,\\ 2c)$, $D(2d,\\ 2c)$ оройтой трапецыг үзүүлэв. $M$ нь ${s}$-гийн, $N$ нь ${t}$-гийн дундаж цэг. $MN$ хэрчмийн уртыг $a$, $b$, $d$ үсгээр илэрхийлээрэй.",
             f"The figure shows the trapezoid with vertices $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(2b,\\ 2c)$, $D(2d,\\ 2c)$. $M$ is the midpoint of ${s}$ and $N$ is the midpoint of ${t}$. Write the length of the segment $MN$ in terms of the letters $a$, $b$, $d$.",
             f"${ans}$", [(f"${w}$", g, (x, y)) for w, g, x, y in wr],
             (f"$M$ нь {show[s]}, $N$ нь {show[t]} цэг. $y$ координат нь тэнцүү тул $MN$ хэвтээ, урт нь $x$ координатуудын зөрүү: ${ans}$.", f"$M$ is the point {show[s]} and $N$ is {show[t]}. Their $y$-coordinates are equal, so $MN$ is horizontal and its length is the difference of the $x$-coordinates: ${ans}$."),
             ("$M$ ба $N$ цэгийн координатыг үсгээр бичээрэй.", "Write the coordinates of $M$ and $N$ with letters."),
             [f"Eq({sp.sympify(ans).subs(val)}, Rational({sum(int(sp.sympify(V[l][0]).subs(val)) for l in t)}, 2)-Rational({sum(int(sp.sympify(V[l][0]).subs(val)) for l in s)}, 2))"],
             fig=geo_fig(num, ob, show="ABCDMN", height=180))


@G.kind("multi-step", 2, [0, 1, 2])
def _(i):
    st, ans, wr, why, hint, ck = [
        (("$ABC$ гурвалжны оройнууд $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(b,\\ c)$. $AC = BC$ бол $b$-г $a$-аар илэрхийлээрэй. $b = \\ldots$ хэлбэрээр бичээрэй.", "Triangle $ABC$ has vertices $A(0,\\ 0)$, $B(2a,\\ 0)$, $C(b,\\ c)$. If $AC = BC$, express $b$ in terms of $a$. Write it in the form $b = \\ldots$."),
         "$b = a$", [("$b = 2a$", "wrong-side", ("Ингэвэл $C$ нь $B$-г дайрсан босоо шулуун дээр оршино.", "Then $C$ is on the vertical line through $B$.")), ("$b = \\frac{a}{2}$", "halved", ("$AB$-гийн урт $2a$. Түүний хагас нь хэд вэ?", "The length of $AB$ is $2a$. What is half of it?")), ("$b = 0$", "wrong-side", ("Ингэвэл $C$ нь $A$-г дайрсан босоо шулуун дээр оршино.", "Then $C$ is on the vertical line through $A$."))],
         ("$AC^2 = b^2 + c^2$, $BC^2 = (b - 2a)^2 + c^2$. Тэнцүү бол $b^2 = (b - 2a)^2$, иймд $b^2 = b^2 - 4ab + 4a^2$, $4ab = 4a^2$. $a \\ne 0$ тул $b = a$.", "$AC^2 = b^2 + c^2$ and $BC^2 = (b - 2a)^2 + c^2$. If they are equal, $b^2 = (b - 2a)^2$, so $b^2 = b^2 - 4ab + 4a^2$ and $4ab = 4a^2$. As $a \\ne 0$, $b = a$."),
         ("Хоёр талын уртын квадратыг үсгээр бичээд тэнцүүлээрэй.", "Write the squares of the two lengths with letters and set them equal."), ["Eq(3**2 + 5**2, (3 - 6)**2 + 5**2)"]),
        (("$ABCD$ параллелограммын оройнууд $A(0,\\ 0)$, $B(a,\\ 0)$, $C(a + c,\\ d)$, $D(c,\\ d)$. Энэ нь ромб бол $a^2$-ыг $c$, $d$ үсгээр илэрхийлээрэй. $a^2 = \\ldots$ хэлбэрээр бичээрэй.", "The parallelogram $ABCD$ has vertices $A(0,\\ 0)$, $B(a,\\ 0)$, $C(a + c,\\ d)$, $D(c,\\ d)$. If it is a rhombus, express $a^2$ in terms of $c$ and $d$. Write it in the form $a^2 = \\ldots$."),
         "$a^2 = c^2 + d^2$", [("$a^2 = (c + d)^2$", "legs-added", ("$AD$ нь катетуудын нийлбэр биш, гипотенуз.", "$AD$ is a hypotenuse, not the sum of the legs.")), ("$a^2 = d^2$", "one-coordinate", ("Зөвхөн босоо зөрүүг тооцжээ.", "Only the vertical difference was used.")), ("$a^2 = c^2 - d^2$", "sign", ("Зайн томьёонд квадратуудыг нэмнэ.", "In the distance formula the squares are added."))],
         ("Ромбод $AB = AD$. $AB^2 = a^2$, $AD^2 = c^2 + d^2$. Иймд $a^2 = c^2 + d^2$.", "In a rhombus $AB = AD$. $AB^2 = a^2$ and $AD^2 = c^2 + d^2$. So $a^2 = c^2 + d^2$."),
         ("Ромбын хоёр залгаа талыг тэнцүүлээрэй.", "Set two neighbouring sides equal."), ["Eq(5**2, 3**2 + 4**2)"]),
        (("$ABC$ гурвалжны оройнууд $A(0,\\ 0)$, $B(a,\\ 0)$, $C(b,\\ c)$, $0 < b < a$, $c > 0$. $\\angle ACB = 90^\\circ$ бол $c^2$-ыг $a$, $b$ үсгээр илэрхийлээрэй. $c^2 = \\ldots$ хэлбэрээр бичээрэй.", "Triangle $ABC$ has vertices $A(0,\\ 0)$, $B(a,\\ 0)$, $C(b,\\ c)$, with $0 < b < a$ and $c > 0$. If $\\angle ACB = 90^\\circ$, express $c^2$ in terms of $a$ and $b$. Write it in the form $c^2 = \\ldots$."),
         "$c^2 = b(a - b)$", [("$c^2 = b(b - a)$", "sign", ("$b < a$ тул энэ тоо сөрөг болно.", "As $b < a$, this number is negative.")), ("$c^2 = a^2 - b^2$", "wrong-triangle", ("Энд $AB$-г гипотенуз, $b$-г катет гэж авчээ. Катетууд нь $AC$ ба $BC$.", "This takes $AB$ as the hypotenuse and $b$ as a leg. The legs are $AC$ and $BC$.")), ("$c^2 = ab$", "arith", ("$BC$-гийн налалтын хуваарь $b - a$ гэдгийг шалгаарай.", "Check the denominator $b - a$ of the slope of $BC$."))],
         ("$AC$-гийн налалт $\\frac{c}{b}$, $BC$-гийн налалт $\\frac{c}{b - a}$. Үржвэр нь $-1$: $\\frac{c^2}{b(b - a)} = -1$. Иймд $c^2 = -b(b - a) = b(a - b)$.", "The slope of $AC$ is $\\frac{c}{b}$ and the slope of $BC$ is $\\frac{c}{b - a}$. Their product is $-1$: $\\frac{c^2}{b(b - a)} = -1$. So $c^2 = -b(b - a) = b(a - b)$."),
         ("$AC$ ба $BC$ шулууны налалтыг үсгээр бичээрэй.", "Write the slopes of $AC$ and $BC$ with letters."), ["Eq(4**2, 2*(10 - 2))", "Eq(Rational(4, 2)*Rational(4, 2 - 10), -1)"]),
    ][i]
    return P(*st, ans, wr, why, hint, ck)


CL = [("Хоёр цэгийн хоёулангийнх нь $x$ ба $y$ координатын байрыг солиход тэдний хоорондох зай өөрчлөгдөхгүй.", "If $x$ and $y$ change places in both of two points, the distance between them does not change.", 0,
       ("Зөрүүнүүд байраа солих ч квадратуудын нийлбэр хэвээр: $(\\Delta x)^2 + (\\Delta y)^2 = (\\Delta y)^2 + (\\Delta x)^2$.", "The two differences change places, but the sum of their squares stays the same: $(\\Delta x)^2 + (\\Delta y)^2 = (\\Delta y)^2 + (\\Delta x)^2$."),
       ("$A(1,\\ 2)$, $B(4,\\ 6)$ цэг дээр туршаад, шалтгааныг нь томьёоноос хайгаарай.", "Try it on $A(1,\\ 2)$, $B(4,\\ 6)$, then look for the reason in the formula."),
       [("Өөрчлөгдсөн жишээ олж үзээрэй. Зайн томьёонд хоёр зөрүү адил үүрэгтэй.", "Try to find an example where it changes. The two differences play equal parts in the formula."), ("Нэг ч жишээ авахад зай хэвээр байгаа нь харагдана.", "A single example already shows an unchanged distance.")]),
      ("Хэрчмийн дундаж цэг координатын эхэд хоёр үзүүрийнхээ аль алинаас нь ойр байна.", "The midpoint of a segment is nearer to the origin than both of its ends.", 1,
       ("$(4,\\ 0)$ ба $(0,\\ 4)$ үзүүртэй хэрчмийн дундаж цэг $(2,\\ 2)$, координатын эх хүртэлх зай нь $\\sqrt{8} < 4$. Харин $(1,\\ 0)$ ба $(5,\\ 0)$ үзүүртэй хэрчмийн дундаж цэг $(3,\\ 0)$ нь $(1,\\ 0)$ үзүүрээс хол байна.", "For $(4,\\ 0)$ and $(0,\\ 4)$ the midpoint is $(2,\\ 2)$, at the distance $\\sqrt{8} < 4$ from the origin. But for $(1,\\ 0)$ and $(5,\\ 0)$ the midpoint $(3,\\ 0)$ is farther away than the end $(1,\\ 0)$."),
       ("Координатын эхийн нэг талд, дараа нь хоёр талд орших үзүүр авч туршаарай.", "Try ends on the same side of the origin, then ends on opposite sides of it."),
       [("$(0,\\ 0)$ ба $(2,\\ 0)$ үзүүртэй хэрчмийг шалгаарай.", "Check the segment with ends $(0,\\ 0)$ and $(2,\\ 0)$."), ("$(-1,\\ 0)$ ба $(1,\\ 0)$ үзүүртэй хэрчмийг шалгаарай.", "Check the segment with ends $(-1,\\ 0)$ and $(1,\\ 0)$.")]),
      ("Координатын хавтгайд гурван шулууны дурын хоёр нь хоорондоо перпендикуляр байна.", "In the coordinate plane, any two of three given lines are perpendicular to each other.", 2,
       ("$a \\perp b$ ба $b \\perp c$ бол $a$ ба $c$ ижил налалттай (эсвэл хоёулаа босоо) тул параллель эсвэл давхцана. Тиймээс $a \\perp c$ байж чадахгүй.", "If $a \\perp b$ and $b \\perp c$, then $a$ and $c$ have the same slope (or are both vertical), so they are parallel or the same line. So $a \\perp c$ is impossible."),
       ("Нэг шулуун татаад, түүнд перпендикуляр хоёр шулуун нэмээрэй.", "Draw one line and add two lines perpendicular to it."),
       [("Гурван шулуун авч, хос бүрийг шалгаарай. Нэг хос нь параллель гарна.", "Take three such lines and check every pair. One pair turns out parallel."), ("Ийм гурван шулуун зурах гээд үзээрэй. Гурав дахь хос дээр болохгүй.", "Try to draw three such lines. The third pair fails.")])]
ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


@G.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, hint, fb = CL[i]
    rest = [w for j, w in enumerate(ASN) if j != k]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.",
             ASN[k], [*[(w, "example", t) for w, t in zip(rest, fb)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, None)


@G.kind("compare", 3, [("(0,\\ 0)", "(a,\\ b)", "(a + b,\\ a + b)", "(b,\\ a)", 2), ("(a,\\ b)", "(-b,\\ a)", "(-a,\\ -b)", "(b,\\ -a)", 3), ("(a,\\ b)", "(b,\\ a)", "(-a,\\ -b)", "(-b,\\ -a)", 1)])
def _(p, q, r, s, k):
    N = [("параллелограмм", "parallelogram"), ("тэгш өнцөгт", "rectangle"), ("ромб", "rhombus"), ("квадрат", "square")]
    a, b = sp.symbols("a b", positive=True)
    V = [tuple(sp.sympify(t.strip()) .subs({"a": a, "b": b}) for t in w.strip("()").replace("\\ ", "").split(",")) for w in (p, q, r, s)]
    sub = lambda i, j: tuple(sp.expand(V[j][t] - V[i][t]) for t in (0, 1))
    u_, v_ = sub(0, 1), sub(1, 2)
    assert sub(3, 2) == u_
    L1, L2 = sp.expand(u_[0] ** 2 + u_[1] ** 2), sp.expand(v_[0] ** 2 + v_[1] ** 2)
    dot = sp.expand(u_[0] * v_[0] + u_[1] * v_[1])
    eq, pe = L1 == L2, dot == 0
    assert (3 if eq and pe else 2 if eq else 1 if pe else 0) == k
    assert (dot != 0) or pe
    num = [tuple(int(t.subs({a: 3, b: 1})) for t in w) for w in V]
    why = {2: ("Эсрэг талууд параллель. $AB = \\sqrt{a^2 + b^2}$, $BC = \\sqrt{b^2 + a^2}$ тул талууд тэнцүү. $AC$ диагоналийн квадрат $2(a + b)^2$, $BD$-гийнх $2(a - b)^2$, тэнцүү биш. Иймд ромб, квадрат биш.", "Opposite sides are parallel. $AB = \\sqrt{a^2 + b^2}$ and $BC = \\sqrt{b^2 + a^2}$, so the sides are equal. The square of the diagonal $AC$ is $2(a + b)^2$ and that of $BD$ is $2(a - b)^2$, which differ. So it is a rhombus and not a square."),
           3: ("$AC$ ба $BD$ диагоналийн дундаж цэг хоёулаа $(0,\\ 0)$, урт нь хоёулаа $2\\sqrt{a^2 + b^2}$. Налалт нь $\\frac{b}{a}$ ба $-\\frac{a}{b}$, үржвэр нь $-1$. Иймд квадрат.", "The diagonals $AC$ and $BD$ both have the midpoint $(0,\\ 0)$ and the length $2\\sqrt{a^2 + b^2}$. Their slopes are $\\frac{b}{a}$ and $-\\frac{a}{b}$ with product $-1$. So it is a square."),
           1: ("$AC$ ба $BD$ диагоналийн дундаж цэг хоёулаа $(0,\\ 0)$, урт нь хоёулаа $2\\sqrt{a^2 + b^2}$. Иймд тэгш өнцөгт. Налалт нь $\\frac{b}{a}$ ба $\\frac{a}{b}$, үржвэр нь $1$ тул диагоналиуд перпендикуляр биш, өөрөөр хэлбэл квадрат биш.", "The diagonals $AC$ and $BD$ both have the midpoint $(0,\\ 0)$ and the length $2\\sqrt{a^2 + b^2}$, so it is a rectangle. Their slopes are $\\frac{b}{a}$ and $\\frac{a}{b}$ with product $1$, so the diagonals are not perpendicular and it is not a square.")}[k]
    fb = {0: ("Үнэн боловч хамгийн тодорхой нэр биш. Талуудын урт ба өнцгийг шалгаарай.", "True, but not the most exact name. Check the lengths of the sides and the angles."),
          1: {2: ("Диагоналиудын уртыг жишээрэй. Тэнцүү биш.", "Compare the diagonals. They are not equal."), 3: ("Үнэн боловч хамгийн тодорхой нэр биш. Талуудын уртыг бас жишээрэй.", "True, but not the most exact name. Compare the lengths of the sides too.")}.get(k),
          2: {3: ("Үнэн боловч хамгийн тодорхой нэр биш. Өнцгийг бас шалгаарай.", "True, but not the most exact name. Check the angles too."), 1: ("Залгаа хоёр талын уртыг жишээрэй. Тэнцүү биш.", "Compare two neighbouring sides. They are not equal.")}.get(k),
          3: {2: ("Диагоналиудын уртыг жишээрэй. Тэнцүү биш.", "Compare the diagonals. They are not equal."), 1: ("Залгаа хоёр талын уртыг жишээрэй. Тэнцүү биш.", "Compare two neighbouring sides. They are not equal.")}.get(k)}
    n1, n2 = d2(num[0], num[1]), d2(num[1], num[2])
    return P(f"$a$ ба $b$ нь ялгаатай эерэг тоонууд. $ABCD$ дөрвөн өнцөгтийн оройнууд $A{p}$, $B{q}$, $C{r}$, $D{s}$. Ийм бүх $a$, $b$-д тохирох хамгийн тодорхой нэрийг бичээрэй: параллелограмм, тэгш өнцөгт, ромб, квадрат.",
             f"$a$ and $b$ are different positive numbers. The quadrilateral $ABCD$ has vertices $A{p}$, $B{q}$, $C{r}$, $D{s}$. Write the most exact name that fits for all such $a$, $b$: parallelogram, rectangle, rhombus, square.",
             N[k], [(N[j], "wrong-shape", fb[j]) for j in (3, 2, 1, 0) if j != k], why,
             ("Диагоналиудын дундаж цэг, урт, налалтыг үсгээр бичиж харьцуулаарай.", "Write the midpoints, lengths and slopes of the diagonals with letters and compare them."),
             [f"{'Eq' if eq else 'Ne'}({n1}, {n2})", f"{'Eq' if pe else 'Ne'}({(num[1][0]-num[0][0])*(num[2][0]-num[1][0])+(num[1][1]-num[0][1])*(num[2][1]-num[1][1])}, 0)"])


PF = [(("Батлах зүйл: $A(0,\\ 0)$, $B(a,\\ 0)$, $C(a + c,\\ d)$, $D(c,\\ d)$ оройтой параллелограммд $AC^2 + BD^2 = 2AB^2 + 2AD^2$ байна.", "To prove: in the parallelogram with vertices $A(0,\\ 0)$, $B(a,\\ 0)$, $C(a + c,\\ d)$, $D(c,\\ d)$ we have $AC^2 + BD^2 = 2AB^2 + 2AD^2$."),
       ["$AB^2 = a^2$, $AD^2 = c^2 + d^2$", "$AC^2 = (a + c)^2 + d^2$", "$BD^2 = a^2 - c^2 + d^2$", "$AC^2 + BD^2 = 2a^2 + 2c^2 + 2d^2$"], 3,
       ("$B$ ба $D$-ийн хэвтээ зөрүү $a - c$ тул $BD^2 = (a - c)^2 + d^2 = a^2 - 2ac + c^2 + d^2$. $3$ дугаар мөрөнд зөрүүний квадратыг $a^2 - c^2$ гэж бичжээ. Зөв $BD^2$-ыг $AC^2 = a^2 + 2ac + c^2 + d^2$ дээр нэмбэл $4$ дүгээр мөр гарна.", "The horizontal difference of $B$ and $D$ is $a - c$, so $BD^2 = (a - c)^2 + d^2 = a^2 - 2ac + c^2 + d^2$. In line $3$ the square of the difference was written as $a^2 - c^2$. Adding the correct $BD^2$ to $AC^2 = a^2 + 2ac + c^2 + d^2$ gives line $4$."), ["Ne(5**2 - 1**2 + 2**2, (5 - 1)**2 + 2**2)", "Eq((5 + 1)**2 + 2**2 + (5 - 1)**2 + 2**2, 2*5**2 + 2*(1**2 + 2**2))"]),
      (("Батлах зүйл: $A(0,\\ 0)$, $B(a,\\ 0)$, $C(a + c,\\ d)$, $D(c,\\ d)$ оройтой параллелограммын диагоналиуд бие биеэ хагаслана. $K$ нь $AC$-гийн, $L$ нь $BD$-гийн дундаж цэг.", "To prove: the diagonals of the parallelogram with vertices $A(0,\\ 0)$, $B(a,\\ 0)$, $C(a + c,\\ d)$, $D(c,\\ d)$ bisect each other. $K$ is the midpoint of $AC$ and $L$ is the midpoint of $BD$."),
       ["$K\\left(\\frac{a + c}{2},\\ \\frac{d}{2}\\right)$", "$L\\left(\\frac{a - c}{2},\\ \\frac{d}{2}\\right)$", "$K = L$"], 2,
       ("$B(a,\\ 0)$, $D(c,\\ d)$ цэгийн дундаж цэгийг олохдоо координатыг нэмнэ: $L\\left(\\frac{a + c}{2},\\ \\frac{d}{2}\\right)$. $2$ дугаар мөрөнд хассан байна.", "For the midpoint of $B(a,\\ 0)$ and $D(c,\\ d)$ the coordinates are added: $L\\left(\\frac{a + c}{2},\\ \\frac{d}{2}\\right)$. In line $2$ they were subtracted."), ["Ne(Rational(5 - 1, 2), Rational(5 + 1, 2))"]),
      (("Батлах зүйл: $A(-a,\\ 0)$, $B(0,\\ -b)$, $C(a,\\ 0)$, $D(0,\\ b)$ оройтой дөрвөн өнцөгт ромб байна ($a > b > 0$).", "To prove: the quadrilateral with vertices $A(-a,\\ 0)$, $B(0,\\ -b)$, $C(a,\\ 0)$, $D(0,\\ b)$ is a rhombus ($a > b > 0$)."),
       ["$AB = \\sqrt{a^2 + b^2}$", "$BC = CD = DA = \\sqrt{a^2 + b^2}$", "$AB = BC = CD = DA$", "$AB \\perp BC$"], 4,
       ("Дөрвөн тал тэнцүү гэдгээр ромб аль хэдийн батлагдсан. $AB$-гийн налалт $-\\frac{b}{a}$, $BC$-гийнх $\\frac{b}{a}$, үржвэр нь $-\\frac{b^2}{a^2}$. $a > b$ тул энэ нь $-1$ биш, $4$ дүгээр мөр буруу.", "Four equal sides already prove the rhombus. The slope of $AB$ is $-\\frac{b}{a}$ and the slope of $BC$ is $\\frac{b}{a}$, with product $-\\frac{b^2}{a^2}$. As $a > b$, this is not $-1$, so line $4$ is wrong."), ["Ne(-Rational(1, 2)*Rational(1, 2), -1)", "Eq(2**2 + 1**2, (-2)**2 + (-1)**2)"])]


@G.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    st, rows, k, why, ck = PF[i]
    t = [table(h, [[f"${j+1}$", r] for j, r in enumerate(rows)]) for h in (["Мөр", "Бичлэг"], ["Line", "Working"])]
    late = ("Энэ мөрөөс өмнө алдаа гарсан байна.", "There is a mistake before this line.")
    ok = ("Энэ мөр зөв. Томьёогоор дахин бодож шалгаарай.", "This line is correct. Work it out again with the formula.")
    none = (("алдаагүй", "no mistake"), "missed", ("Нэг мөр буруу. Мөр бүрийг томьёогоор дахин бодоорой.", "One line is wrong. Work out every line again with the formula."))
    return P(f"{st[0]}{t[0]}Анхны алдаатай мөрийн дугаарыг бичээрэй.", f"{st[1]}{t[1]}Write the number of the first wrong line.",
             f"${k}$", [*[(f"${j}$", "wrong-line", late if j > k else ok) for j in range(len(rows), 0, -1) if j != k], none][:4], why, ("Мөр бүрийг зай, дундаж цэг, налалтын томьёогоор өөрөө бодоорой.", "Work out each line yourself with the distance, midpoint or slope formula."), ck)


@G.kind("explain", 3, [((1, 2), 3, 0), ((-2, 1), 4, 0), ((2, 3), 4, 1)])
def _(a, h, sw):
    k = sp.Symbol("k")
    if not sw:
        b, c, bad = (k, a[1] + h), (a[0] + h, a[1] + a[0] - k), a[0]
        way = ("$AB$ босоо, $AC$ хэвтээ", "$AB$ is vertical and $AC$ is horizontal")
    else:
        b, c, bad = (a[0] + h, k), (a[0] + a[1] - k, a[1] + h), a[1]
        way = ("$AB$ хэвтээ, $AC$ босоо", "$AB$ is horizontal and $AC$ is vertical")
    u_, v_ = [tuple(sp.expand(p[i] - a[i]) for i in (0, 1)) for p in (b, c)]
    assert sp.expand(u_[0] * v_[0] + u_[1] * v_[1]) == 0
    t = lambda e: lin(sp.Poly(e, k).coeff_monomial(k), sp.Poly(e, k).coeff_monomial(1), "k") if sp.sympify(e).has(k) else str(e)
    rv = lambda e: f"{e.subs(k, 0)} - k" if sp.sympify(e).has(k) and sp.Poly(e, k).coeff_monomial(k) == -1 and e.subs(k, 0) > 0 else t(e)
    PT = lambda p: f"({rv(p[0])},\\ {rv(p[1])})"
    sl = lambda w: f"\\frac{{{rv(w[1])}}}{{{rv(w[0])}}}"
    zb = sp.solve(c[1] if not sw else c[0], k)[0]
    opt = [v for v in dict.fromkeys((0, int(zb), -bad, a[0] + h, a[1] + h)) if v != bad][:3]
    # each of these gives two ordinary slopes with product -1
    prod = lambda v: Q(int(sp.sympify(u_[1]).subs(k, v)), int(sp.sympify(u_[0]).subs(k, v))) * Q(int(sp.sympify(v_[1]).subs(k, v)), int(sp.sympify(v_[0]).subs(k, v)))
    assert all(prod(v) == -1 for v in opt)
    return P(f"$A{pt(*a)}$, $B{PT(b)}$, $C{PT(c)}$ цэг өгөв. Сараа $AB$ ба $AC$-гийн налалтын үржвэр $-1$ гэдгээр $\\angle BAC = 90^\\circ$ гэж баталжээ. Өнцөг бүх $k$-д тэгш боловч $k$-ийн яг нэг утгад Сараагийн баталгаа хэрэглэгдэхгүй. Тэр утгыг олоорой.",
             f"The points are $A{pt(*a)}$, $B{PT(b)}$, $C{PT(c)}$. Saraa proved that $\\angle BAC = 90^\\circ$ by showing that the slopes of $AB$ and $AC$ have product $-1$. The angle is right for every $k$, but for exactly one value of $k$ her proof cannot be used. Find that value.",
             f"$k = {bad}$", [(f"$k = {v}$", "ordinary-case", (f"$k = {v}$ үед хоёр налалт хоёулаа тодорхой, үржвэр нь $-1$.", f"For $k = {v}$ both slopes exist and their product is $-1$.")) for v in opt],
             (f"Налалтууд нь ${sl(u_)}$ ба ${sl(v_)}$. $k = {bad}$ үед {way[0]} болно. Босоо шулууны налалт тодорхойгүй тул үржвэрийг бодох боломжгүй. Гэхдээ өнцөг тэгш хэвээр.",
              f"The slopes are ${sl(u_)}$ and ${sl(v_)}$. For $k = {bad}$, {way[1]}. A vertical line has no slope, so the product cannot be worked out. The angle is still right."),
             ("Аль шулуун ямар үед налалтгүй болох вэ?", "When does a line have no slope?"),
             [f"Eq({(u_[0] if not sw else v_[0]).subs(k, bad)}, 0)", f"Eq({(v_[1] if not sw else u_[1]).subs(k, bad)}, 0)"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон санаа нэг бодлогод", "Several ideas in one problem"),
         ("Зураг зурж, ямар цэг дутуу байгааг эхлээд олоорой.", "Draw a sketch and first decide which point is missing."),
         ("Зай, налалт, хуваах цэгийг тэгшитгэл, тэнцэтгэл биш, дараалалтай хослуулах.", "Combine distance, slope and division points with equations, inequalities and sequences."),
         ("Дүрсийн бүх чухал цэгийн координатыг олвол үлдсэн нь зай, налалт, талбайн тооцоо болно.", "Once the coordinates of every key point are known, the rest is a calculation of distance, slope or area."))


@H.kind("multi-step", 2, [(["x \\ge 0", "y \\ge 0", "y \\le 4", "y \\le -\\frac{4}{3}x + 12"], [(-1, 0, 0), (0, -1, 0), (0, 1, 4), (Q(4, 3), 1, 12)]),
                          (["x \\ge -4", "x \\le 4", "y \\le 5", "y \\ge \\frac{3}{4}x - 2"], [(-1, 0, 4), (1, 0, 4), (0, 1, 5), (Q(3, 4), -1, 2)]),
                          (["y \\le 1", "y \\ge x - 3", "y \\ge -x - 3"], [(0, 1, 1), (1, -1, 3), (-1, -1, 3)])])
def _(E_, hv):
    V = [tuple(Q(round(c * 60), 60) for c in p) for p in region((-20, 20), (-20, 20), hv)]
    assert all(v.q == 1 for p in V for v in p) and len(V) == len(hv)
    i0 = V.index(min(V))
    V = V[i0:] + V[:i0]
    sides = [d2(a, b) for a, b in zip(V, V[1:] + V[:1])]
    assert sum(sp.sqrt(s) for s in sides) != area(V)
    whole = sum(math.isqrt(int(s)) for s in sides if math.isqrt(int(s)) ** 2 == s)
    ir = [int(s) for s in sides if math.isqrt(int(s)) ** 2 != s]
    tx = str(whole)
    if ir:
        rad = sp.sqrt(ir[0])
        cf = sum(sp.sqrt(s) / sp.sqrt(2) for s in ir)
        assert cf.is_Integer
        tx = f"{whole} + {cf}\\sqrt{{2}}"
        assert sp.simplify(whole + cf * sp.sqrt(2) - sum(sp.sqrt(s) for s in sides)) == 0
    slant = [(p, q) for p, q in zip(V, V[1:] + V[:1]) if p[0] != q[0] and p[1] != q[1]]
    flat = whole if ir else whole - math.isqrt(int(d2(*slant[0])))
    legs = flat + sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in slant)
    sysm = "\\begin{cases} " + " \\\\ ".join(E_) + " \\end{cases}"
    slt = "; ".join(f"${root_(p, q)} = {rt(d2(p, q))}$" for p, q in slant)
    return P(f"Координатын хавтгайд дараах системийн шийд олон өнцөгт дүрс үүсгэнэ: ${sysm}$ Энэ дүрсийн периметрийн яг утгыг олоорой.", f"The solutions of this system form a polygon in the coordinate plane: ${sysm}$ Find the exact perimeter of the polygon.",
             f"${tx}$", [(n(legs), "legs-added", ("Налуу талын оронд хэвтээ ба босоо зөрүүг нэмжээ.", "The horizontal and vertical differences were added instead of the slanted side.")), (n(area(V)), "area-taken", ("Энэ нь дүрсийн талбай.", "That is the area of the polygon.")), (n(flat), "side-missed", ("Налуу талыг тооцоогүй байна.", "The slanted side was left out."))],
             (f"Хилийн шулуунууд ээлж дараалан {', '.join(pr(p) for p in V)} цэгт огтлолцоно. Налуу талын урт: {slt}. Бүх талыг нэмбэл ${tx}$.", f"The border lines meet, in order round the polygon, at {', '.join(pr(p) for p in V)}. The slanted sides: {slt}. Adding all the sides gives ${tx}$."),
             ("Мужийг зурж, оройнуудыг нь хилийн шулуунуудын огтлолцлоор олоорой.", "Draw the region and find its vertices where the border lines meet."),
             [f"Eq({'+'.join(f'sqrt({s})' for s in sides)}, {whole}+{sum(sp.sqrt(s) / sp.sqrt(2) for s in ir) if ir else 0}*sqrt(2))"])


@H.kind("figure", 2, [((-5, -4), (5, 1), (-4, 4)), ((-4, 5), (5, -4), (2, 5)), ((-6, 3), (6, -1), (1, -6))])
def _(a, b, c):
    ab = (b[0] - a[0], b[1] - a[1])
    t = Q((c[0] - a[0]) * ab[0] + (c[1] - a[1]) * ab[1], ab[0] ** 2 + ab[1] ** 2)
    h = on(a, b, t)
    r = t / (1 - t)
    assert 0 < t < 1 and h[0].q == h[1].q == 1 and r != 1
    s = slope(a, b)
    assert slope(h, c) * s == -1
    R2 = lambda q: f"${q.p} : {q.q}$"
    return P("Зурагт $ABC$ гурвалжныг үзүүлэв. $C$ оройгоос татсан өндөр $AB$ талыг $H$ цэгт огтолно. $AH : HB$ харьцааг хамгийн энгийн хэлбэрээр бичээрэй.", "The figure shows triangle $ABC$. The altitude from the vertex $C$ meets the side $AB$ at $H$. Write the ratio $AH : HB$ in simplest form.",
             R2(r), [(R2(1 / r), "wrong-end", ("Харьцааны дарааллыг сольжээ. $AH$-аас эхэлнэ.", "The ratio is the wrong way round. It starts with $AH$.")), ("$1 : 1$", "midpoint", ("Өндөр талын дундаж цэгийг заавал дайрдаггүй.", "An altitude need not pass through the midpoint of the side.")), (R2(t), "part-to-whole", ("Энэ нь $AH : AB$ харьцаа.", "That is the ratio $AH : AB$.")) if R2(t) != R2(1 / r) else (R2(1 - t), "part-to-whole", ("Энэ нь $HB : AB$ харьцаа.", "That is the ratio $HB : AB$."))],
             (f"$AB$ шулуун {Y(s, a[1] - s * a[0])}, өндрийн шулуун {Y(-1 / s, c[1] + c[0] / s)}. Огтлолцлын цэг нь $H{pt(*h)}$. $x$ координатаар $AH$-д ${h[0]} - {par(a[0])} = {h[0]-a[0]}$, $HB$-д ${b[0]} - {par(h[0])} = {b[0]-h[0]}$ нэгж ногдоно. Иймд {R2(r)}.",
              f"The line $AB$ is {Y(s, a[1] - s * a[0])} and the altitude is {Y(-1 / s, c[1] + c[0] / s)}. They meet at $H{pt(*h)}$. Along $x$, $AH$ takes ${h[0]} - {par(a[0])} = {h[0]-a[0]}$ units and $HB$ takes ${b[0]} - {par(h[0])} = {b[0]-h[0]}$. So the ratio is {R2(r)}."),
             ("$AB$ ба өндрийн шулууны тэгшитгэлийг бичиж, $H$-г олоорой.", "Write the equations of $AB$ and of the altitude and find $H$."),
             [f"Eq(({h[0]}-({c[0]}))*({ab[0]}) + ({h[1]}-({c[1]}))*({ab[1]}), 0)", f"Eq(({h[0]}-({a[0]}))*{r.q}, ({b[0]}-({h[0]}))*{r.p})"], fig=plane(x=(-7, 7), y=(-7, 7), paths=[fl([a, b, c, a])], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@H.kind("modelling", 3, [((2, 3), (13, 7)), ((-3, 6), (4, 1)), ((-9, -2), (5, 5))])
def _(a, b):
    x, y = abs(a[0] - b[0]), abs(a[1] - b[1])
    d = math.isqrt((x + 1) ** 2 + (y + 1) ** 2)
    assert d * d == (x + 1) ** 2 + (y + 1) ** 2
    return P(f"Төхөөрөмж цэгийн координат бүрийг хамгийн ойрын бүхэл тоо болгож тоймлоод $A{pt(*a)}$, $B{pt(*b)}$ гэж харуулав. Нэг нэгж нь $1$ км. Жинхэнэ цэгүүдийн хоорондох зай $d$ километрээс ямагт бага байна. Ийм хамгийн бага $d$-г олоорой.",
             f"A device rounds every coordinate of a point to the nearest whole number. It shows $A{pt(*a)}$ and $B{pt(*b)}$. One unit is $1$ km. The distance between the true points is always less than $d$ kilometres. Find the least such $d$.",
             f"$d = {d}$", [(f"$d = {rt(x*x + y*y)}$", "rounding-ignored", ("Энэ нь дэлгэц дээрх цэгүүдийн зай. Жинхэнэ цэгүүд түүнээс хол байж болно.", "That is the distance between the shown points. The true points can be farther apart.")), (f"$d = {fr(1, (2*x+1)**2 + (2*y+1)**2, 2)}$", "half-only", ("Зөвхөн нэг цэгийн алдааг тооцжээ. Хоёр цэг хоёулаа $0.5$ хүртэл зөрж болно.", "Only one point's error was used. Both points can be off by up to $0.5$.")), (f"$d = {x + y + 2}$", "legs-added")],
             (f"Координат бүр $0.5$ хүртэл зөрж болох тул хэвтээ зөрүү ${x} + 0.5 + 0.5 = {x+1}$, босоо зөрүү ${y} + 0.5 + 0.5 = {y+1}$ хүртэл ойртоно. Зай $\\sqrt{{{x+1}^2 + {y+1}^2}} = {d}$ тоонд хүссэн хэмжээгээр ойртож чадна. Иймд $d = {d}$.",
              f"Each coordinate can be off by up to $0.5$, so the horizontal difference can come near ${x} + 0.5 + 0.5 = {x+1}$ and the vertical one near ${y} + 0.5 + 0.5 = {y+1}$. The distance can come as near as we like to $\\sqrt{{{x+1}^2 + {y+1}^2}} = {d}$. So $d = {d}$."),
             ("Хэвтээ зөрүү хамгийн ихдээ хэд хүртэл томрох вэ?", "How large can the horizontal difference become?"),
             [f"Eq(sqrt(({x}+1)**2 + ({y}+1)**2), {d})"])


@H.kind("figure", 3, [((2, 1), 1), ((1, 2), 1), ((1, 3), -1)])
def _(v, turn):
    rot = (lambda p: (-2 * p[1], 2 * p[0])) if turn == 1 else (lambda p: (2 * p[1], -2 * p[0]))

    def walk(f, k, st=v):
        P_, d = [(0, 0)], st
        for _ in range(k):
            P_.append((P_[-1][0] + d[0], P_[-1][1] + d[1]))
            d = f(d)
        return P_
    T = walk(rot, 4)
    steps = [(T[i + 1][0] - T[i][0], T[i + 1][1] - T[i][1]) for i in range(4)]
    for s, t in zip(steps, steps[1:]):
        assert s[0] * t[0] + s[1] * t[1] == 0 and d2((0, 0), t) == 4 * d2((0, 0), s)
    same = walk(lambda p: tuple(Q(c, 2) for c in rot(p)), 4)[-1]
    side = ("зүүн", "left") if turn == 1 else ("баруун", "right")
    return P(f"Тоглоомын баатар $O(0,\\ 0)$ цэгээс гарч, зурагт үзүүлсэн эхний хоёр хэрчмийг явлаа. Дараагийн хэрчим бүрийн өмнө баатар {side[0]} тийш $90^\\circ$ эргэж, өмнөхөөсөө $2$ дахин урт замыг шулуунаар явна. $4$ дэх хэрчмийн төгсгөлийн координатыг олоорой.",
             f"A character in a game starts at $O(0,\\ 0)$ and walks the first two segments shown in the figure. Before every new segment it turns $90^\\circ$ to the {side[1]} and then walks straight, $2$ times as far as before. Find the coordinates of the end of segment number $4$.",
             pr(T[4]), [(pr(T[3]), "count-off", ("Энэ нь $3$ дахь хэрчмийн төгсгөл.", "That is the end of segment number $3$.")), (pr(steps[3]), "start-forgotten", ("Энэ нь зөвхөн $4$ дэх хэрчмийн шилжилт. Өмнөх цэг дээр нэмээрэй.", "That is only the change along segment number $4$. Add it to the point before.")), (pr((T[3][0] - steps[3][0], T[3][1] - steps[3][1])), "turned-wrong", ("Сүүлийн удаа эсрэг тийш эргэжээ.", "The last turn was made the other way.")), (pr(same), "not-doubled", ("Хэрчмийг хоёр дахин уртасгаагүй байна.", "The segments were not doubled."))],
             (f"$90^\\circ$ эргэхэд хоёр шилжилт байраа сольж, нэгнийх нь тэмдэг өөрчлөгдөнө, дараа нь $2$ дахин өснө. Хэрчмүүдийн $x$ ба $y$-ийн өөрчлөлт: {', '.join(pr(s) for s in steps)}. Нийлбэр нь ${pt(*T[4])}$.",
              f"In a turn of $90^\\circ$ the two changes swap places and one of them changes sign, and then both are doubled. The changes of $x$ and $y$ along the segments are {', '.join(pr(s) for s in steps)}. Their sum is ${pt(*T[4])}$."),
             ("Хэрчим бүрийн хэвтээ ба босоо шилжилтийг бичээрэй. Перпендикуляр хэрчимд тэдгээр байраа солино.", "Write the horizontal and vertical change of each segment. For a perpendicular segment they swap places."),
             [f"Eq({'+'.join(f'({s[i]})' for s in steps)}, {T[4][i]})" for i in (0, 1)] + [f"Eq({steps[2][0]}*({steps[3][0]})+({steps[2][1]})*({steps[3][1]}), 0)"],
             fig=plane(x=(-6, 8), y=(-5, 7), paths=[fl(T[:3])], points=[(0, 0, "O"), fp(T[1]), fp(T[2])]))


@H.kind("figure", 3, [((-6, -4), (6, -4), (0, 5), (1, 2), (2, 1)), ((-5, -5), (5, -5), (0, 5), (3, 2), (1, 4)), ((-6, -3), (6, -3), (-2, 5), (1, 3), (1, 1))])
def _(a, b, c, r, s):
    p, q = on(a, c, Q(r[0], sum(r))), on(b, c, Q(s[0], sum(s)))
    assert all(v.q == 1 for v in (*p, *q))
    tri, ans = area([a, b, c]), area([a, b, q, p])
    cut = area([p, q, c])
    assert tri == ans + cut
    swp = area([a, b, on(b, c, Q(s[1], sum(s))), on(a, c, Q(r[1], sum(r)))])
    return P(f"Зурагт $ABC$ гурвалжныг үзүүлэв. $P$ цэг $AC$ тал дээр, $R$ цэг $BC$ тал дээр оршиж, $AP : PC = {r[0]} : {r[1]}$, $BR : RC = {s[0]} : {s[1]}$. Гурвалжныг $PR$ хэрчмээр хувааж, $PRC$ хэсгийг авч хаяв. Үлдсэн $ABRP$ дөрвөн өнцөгтийн талбайг олоорой.",
             f"The figure shows triangle $ABC$. The point $P$ is on the side $AC$ and $R$ is on the side $BC$, with $AP : PC = {r[0]} : {r[1]}$ and $BR : RC = {s[0]} : {s[1]}$. The triangle is cut along $PR$ and the piece $PRC$ is taken away. Find the area of the quadrilateral $ABRP$ that is left.",
             n(ans), [(n(cut), "opposite", ("Энэ нь авч хаясан гурвалжны талбай.", "That is the area of the piece that was taken away.")), (n(tri), "halfway", ("Энэ нь бүтэн $ABC$ гурвалжны талбай.", "That is the area of the whole triangle $ABC$.")), (n(swp), "wrong-end", ("Хоёр харьцааг хоёуланг нь $C$ оройгоос эхэлж тоолжээ.", "Both ratios were counted from the vertex $C$.")), (n(2 * ans), "not-halved", ("Гурвалжин ба трапецын талбайн томьёонд $2$-т хуваагаагүй байна.", "The division by $2$ in the area formulas of a triangle and a trapezoid was left out."))],
             (f"$P{pt(*p)}$, $R{pt(*q)}$. $P$, $R$-ээс $AB$ шулуунд перпендикуляр буулгавал дөрвөн өнцөгт хоёр тэгш өнцөгт гурвалжин, нэг тэгш өнцөгт трапецад хуваагдана: "
              f"$\\frac{{{p[0]-a[0]} \\cdot {p[1]-a[1]}}}{{2}} + \\frac{{({p[1]-a[1]} + {q[1]-a[1]}) \\cdot {q[0]-p[0]}}}{{2}} + \\frac{{{b[0]-q[0]} \\cdot {q[1]-a[1]}}}{{2}} = {rat(ans)}$ кв. нэгж.",
              f"$P{pt(*p)}$ and $R{pt(*q)}$. Perpendiculars from $P$ and $R$ to the line $AB$ cut the quadrilateral into two right triangles and a trapezoid with right angles: "
              f"$\\frac{{{p[0]-a[0]} \\cdot {p[1]-a[1]}}}{{2}} + \\frac{{({p[1]-a[1]} + {q[1]-a[1]}) \\cdot {q[0]-p[0]}}}{{2}} + \\frac{{{b[0]-q[0]} \\cdot {q[1]-a[1]}}}{{2}} = {rat(ans)}$ square units."),
             ("$P$ ба $R$-ийн координатыг олоод, дүрсийг босоо шулуунаар хэсэглээрэй.", "Find the coordinates of $P$ and $R$ and cut the figure with vertical lines."),
             [f"Eq(Rational(({p[0]-a[0]})*({p[1]-a[1]}),2)+Rational(({p[1]-a[1]}+{q[1]-a[1]})*({q[0]-p[0]}),2)+Rational(({b[0]-q[0]})*({q[1]-a[1]}),2), {S(ans)})", f"Eq({S(tri)}-{S(cut)}, {S(ans)})"], fig=plane(paths=[fl([a, b, c, a])], points=[(*a, "A"), (*b, "B"), (*c, "C")]))


@H.kind("figure", 3, [((-7, -4), (7, 3), (0, 2), 5), ((-4, 7), (3, -7), (3, 3), 5), ((-6, 7), (7, -6), (-1, -2), 5)])
def _(a, b, c, R):
    m = slope(a, b)
    q = a[1] - m * a[0]
    p = -1 / m
    e = c[1] - p * c[0]
    h = ((e - q) / (m - p), m * (e - q) / (m - p) + q)
    D, N = d2(c, h), R * R - d2(c, h)
    # both ends of the covered part lie on the drawn road
    assert h[0].q == h[1].q == 1 and N > 0 and all(d2(h, z) > N for z in (a, b)) and d2(h, a) + d2(h, b) < d2(a, b)
    # second way: sample the road
    T = 20000
    cnt = sum((a[0] + (b[0] - a[0]) * i / T - c[0]) ** 2 + (a[1] + (b[1] - a[1]) * i / T - c[1]) ** 2 <= R * R for i in range(T))
    assert abs(cnt / T * math.sqrt(d2(a, b)) - 2 * math.sqrt(N)) < 0.01
    k = lambda v: u(rt(v), "км", "km")
    half = rt(N)
    return P(f"Зурагт $AB$ шулуун зам ба $C$ радио станцыг үзүүлэв. Нэг нэгж нь $1$ км. Станцын дохио ${R}$ км ба түүнээс ойр зайд хүрнэ. Замын дохио хүрэх хэсэг яг хэдэн км урт вэ?",
             f"The figure shows a straight road $AB$ and a radio station $C$. One unit is $1$ km. The signal of the station reaches ${R}$ km and no farther. Exactly how long is the part of the road that gets the signal?",
             k(4 * N), [(k(N), "one-side", ("Энэ нь $C$-ээс татсан перпендикулярын зөвхөн нэг талын хэсэг.", "That is the part on only one side of the perpendicular from $C$.")), (u(f"{2 * R}", "км", "km"), "through-centre", ("Зам $C$ станцын дэргэдүүр биш, яг дундуур нь өнгөрвөл ийм урт байх байсан.", "That would be the length if the road passed through $C$ itself.")),
                        (k(4 * (R * R + D)), "added", (f"Тэгш өнцөгт гурвалжинд ${R}$ км нь гипотенуз. Квадратуудыг нэмэх биш, хасна.", f"In the right triangle ${R}$ km is the hypotenuse. The squares are subtracted, not added."))],
             (f"$C$-ээс замд татсан перпендикулярын суурийг $H$ гэе. Зам {Y(m, q)}, перпендикуляр {Y(p, e)}, эдгээр нь $H{pt(*h)}$ цэгт огтлолцоно. $CH = {root_(c, h)} = {rt(D)}$. Дохио хүрэх хэсгийн үзүүр $C$-ээс ${R}$ км зайд байгаа тул $H$-аас $\\sqrt{{{R}^2 - {D}}} = {half}$ км зайд байна. Хэсэг $H$-ийн хоёр талд адил тул урт нь $2 \\cdot {half} = {rt(4 * N)}$ км.",
              f"Let $H$ be the foot of the perpendicular from $C$ to the road. The road is {Y(m, q)} and the perpendicular is {Y(p, e)}. They meet at $H{pt(*h)}$. $CH = {root_(c, h)} = {rt(D)}$. An end of the covered part is ${R}$ km from $C$, so it is $\\sqrt{{{R}^2 - {D}}} = {half}$ km from $H$. The part lies equally on both sides of $H$, so its length is $2 \\cdot {half} = {rt(4 * N)}$ km."),
             ("Замын $C$-д хамгийн ойр цэгийг олоод, тэгш өнцөгт гурвалжин байгуулаарай.", "Find the point of the road nearest to $C$ and make a right triangle."),
             [f"Eq(({h[0]}-({c[0]}))*({b[0]-a[0]}) + ({h[1]}-({c[1]}))*({b[1]-a[1]}), 0)", f"Eq(({h[1]}-({a[1]}))*({b[0]-a[0]}), ({h[0]}-({a[0]}))*({b[1]-a[1]}))", f"Eq({R}**2 - {D}, {N})"],
             fig=plane(x=(-8, 8), y=(-8, 8), paths=[fl([a, b])], points=[(*z, l) for z, l in zip((a, b, c), "ABC")]))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нөхцөлийг цэг, зай, налалтын хэл рүү буулгаад тоолох юм уу тэгшитгэл бодоорой.", "Put the condition into points, distances and slopes, then count or solve an equation."),
         ("Танил томьёог шинэ газар таньж хэрэглэх.", "Recognise and use a familiar formula in a new place."),
         ("Язгуур дотор хоёр квадратын нийлбэр байвал зайг, үржвэр $-1$ байвал тэгш өнцгийг санаарай.", "A root of a sum of two squares suggests a distance, and a product of $-1$ suggests a right angle."))


@X.kind("multi-step", 4, [(2, 10), (3, 10), (Q(1, 2), 5)])
def _(m, c):
    m = Q(m)
    k = Q(c) / m
    p = -1 / m
    e = (c / (p - m), p * c / (p - m))  # y = mx + c with y = px
    f = (k / (m - p), m * k / (m - p))  # y = mx with y = px + k
    assert e[0].q == e[1].q == 1 and d2((0, 0), e) == d2((0, 0), f) and k > 0
    pk = lin(p, 0)
    return P(f"{Y(m, 0)}, {Y(m, c)}, {Y(p, 0)}, $y = {pk} + k$ шулуунууд квадратыг хүрээлнэ. $k > 0$ бол $k$-г олоорой.", f"The lines {Y(m, 0)}, {Y(m, c)}, {Y(p, 0)} and $y = {pk} + k$ enclose a square. If $k > 0$, find $k$.",
             f"$k = {rat(k)}$", [(f"$k = {c}$", "same-gap", ("$b$-гийн зөрүү тэнцүү байх нь шулуунуудын хоорондох зай тэнцүү гэсэн үг биш.", "Equal differences of $b$ do not mean equal distances between the lines.")), (f"$k = {rat(c * m)}$", "inverted", (f"Налалтыг хуваахын оронд үржүүлжээ.", "This multiplies by the slope instead of dividing.")), (f"$k = {rat(k / 2)}$", "arith", ("Дүрсийн нэг тал нөгөөгөөсөө $2$ дахин богино гарна. Талуудыг дахин жишээрэй.", "Then one side of the figure is half as long as the other. Compare the sides again.")), (f"$k = {rat(k * 2)}$", "arith", ("Дүрсийн нэг тал нөгөөгөөсөө $2$ дахин урт гарна. Талуудыг дахин жишээрэй.", "Then one side of the figure is $2$ times as long as the other. Compare the sides again."))],
             (f"Нэг орой нь $(0,\\ 0)$. {Y(m, c)} ба {Y(p, 0)} шулуун ${pt(*e)}$ цэгт огтлолцох тул нэг талын квадрат ${rat(d2((0, 0), e))}$. {Y(m, 0)} ба $y = {pk} + k$ шулуун $\\left({rat(f[0]/k)}k,\\ {rat(f[1]/k)}k\\right)$ цэгт огтлолцох тул нөгөө талын квадрат ${rat(d2((0, 0), f)/k**2)}k^2$. ${rat(d2((0, 0), f)/k**2)}k^2 = {rat(d2((0, 0), e))}$, $k > 0$ тул $k = {rat(k)}$.",
              f"One vertex is $(0,\\ 0)$. The lines {Y(m, c)} and {Y(p, 0)} meet at ${pt(*e)}$, so the square of one side is ${rat(d2((0, 0), e))}$. The lines {Y(m, 0)} and $y = {pk} + k$ meet at $\\left({rat(f[0]/k)}k,\\ {rat(f[1]/k)}k\\right)$, so the square of the other side is ${rat(d2((0, 0), f)/k**2)}k^2$. ${rat(d2((0, 0), f)/k**2)}k^2 = {rat(d2((0, 0), e))}$ and $k > 0$, so $k = {rat(k)}$."),
             ("Координатын эхээс гарах хоёр талын нөгөө үзүүрийг олоорой.", "Find the other ends of the two sides that start at the origin."),
             [f"Eq({S(e[0])}**2+{S(e[1])}**2, {S(f[0])}**2+{S(f[1])}**2)", f"Eq({S(p)}*({S(f[0])})+{S(k)}, {S(f[1])})"])


@X.kind("figure", 4, [((-2, -3), (2, 5)), ((-3, 1), (3, -1)), ((-1, 4), (5, -2))])
def _(a, b):
    m = -1 / slope(a, b)
    mid = (Q(a[0] + b[0], 2), Q(a[1] + b[1], 2))
    k = mid[1] - m * mid[0]
    P_ = [(x, y) for x in range(-6, 7) for y in range(-6, 7) if d2((x, y), a) == d2((x, y), b)]
    N = len(P_)
    assert all(y == m * x + k for x, y in P_)
    ab = [(x, y) for x in range(-6, 7) for y in range(-6, 7) if y - a[1] == slope(a, b) * (x - a[0])]
    return P("Зурагт $A$, $B$ цэгийг үзүүлэв. Координатууд нь $-6$-аас $6$ хүртэлх бүхэл тоо байх цэгүүдийг авч үзье. Эдгээрээс хэд нь $A$, $B$ хоёроос ижил зайд орших вэ?", "The figure shows the points $A$ and $B$. Consider the points whose coordinates are both integers from $-6$ to $6$. How many of them are equally far from $A$ and $B$?",
             n(N), [("$1$", "midpoint", ("Зөвхөн дундаж цэгийг тоолжээ. Өөр олон цэг ижил зайд байна.", "Only the midpoint was counted. Many other points are equally far too.")), (n(N - 1), "count-off", ("Нэг цэг дутуу байна. Дундаж цэг бас тоологдоно.", "One point is missing. The midpoint counts too.")), (n(len(ab)) if len(ab) not in (N, N - 1, 1) else n(N + 1), "wrong-line" if len(ab) not in (N, N - 1, 1) else "count-off", ("Энэ нь $AB$ шулуун дээрх цэгүүдийн тоо.", "That is the number of points on the line $AB$.") if len(ab) not in (N, N - 1, 1) else ("Нэг цэг илүү байна. Захын цэгүүдийн координат $-6$-аас $6$ хүртэл эсэхийг шалгаарай.", "That is one too many. Check that the end points have coordinates from $-6$ to $6$.")), (n(13), "all-x", ("$x$-ийн бүх $13$ утгыг тоолжээ. $y$ ч бүхэл бөгөөд $-6$-аас $6$ хүртэл байх ёстой.", "All $13$ values of $x$ were counted. But $y$ must be an integer from $-6$ to $6$ too."))],
             (f"Ижил зайд байх цэгүүд $AB$-гийн ${pt(*mid)}$ дундаж цэгийг дайрсан, $AB$-д перпендикуляр {Y(m, k)} шулуун дээр оршино. Үүн дээр ${pt(*P_[0])}$ цэгээс ${pt(*P_[-1])}$ цэг хүртэл ${N}$ ийм цэг байна.", f"The points equally far from both lie on the line {Y(m, k)} through the midpoint ${pt(*mid)}$ of $AB$, perpendicular to $AB$. From ${pt(*P_[0])}$ to ${pt(*P_[-1])}$ there are ${N}$ such points on it."),
             ("Ижил зайд байх бүх цэг нэг шулуун дээр оршино. Түүний тэгшитгэлийг олоорой.", "All the points that are equally far lie on one line. Find its equation."),
             [f"Eq({S(slope(a, b))}*{S(m)}, -1)", *[f"Eq(({x}-({a[0]}))**2+({y}-({a[1]}))**2, ({x}-({b[0]}))**2+({y}-({b[1]}))**2)" for x, y in P_]], fig=plane(points=[(*a, "A"), (*b, "B")]))


@X.kind("multi-step", 4, [10, 20, 30])
def _(N):
    L = sorted({a * a + b * b for a in range(0, 7) for b in range(0, 7) if 0 < a * a + b * b <= N})
    sq = [i * i for i in range(1, 7) if i * i <= N]
    miss = [v for v in L if math.isqrt(v) ** 2 != v and not (v % 2 == 0 and math.isqrt(v // 2) ** 2 == v // 2)]
    easy = len(L) - len(miss)
    lst = ", ".join(f"${v}$" for v in L)
    return P(f"Квадратын дөрвөн оройн бүх координат бүхэл тоо. Тал нь тэнхлэгтэй заавал параллель биш. Түүний талбай $1$-ээс ${N}$ хүртэлх бүхэл тоонуудаас хэдэн өөр утга авч болох вэ?", f"All the coordinates of the four vertices of a square are integers. Its sides need not be parallel to the axes. How many different values from the whole numbers $1$ to ${N}$ can its area have?",
             n(len(L)), [(n(len(sq)), "axis-only", ("Зөвхөн тэнхлэгтэй параллель талтай квадратыг тоолжээ.", "Only squares with sides parallel to the axes were counted.")), (n(easy), "diagonal-only", ("Тэнхлэгтэй параллель ба $45^\\circ$ эргэсэн квадратыг л тоолжээ. Өөр налалттай тал бас болно.", "Only squares parallel to the axes or turned by $45^\\circ$ were counted. Sides with other slopes are possible too.")), (n(N), "all-values", ("Бүх утга гарахгүй. Жишээ нь талбай $3$ байж чадахгүй.", "Not every value is possible. The area cannot be $3$, for example."))],
             (f"Талын хэвтээ ба босоо зөрүү $a$, $b$ бүхэл тоо бол талбай нь $a^2 + b^2$. Ийм тал дээр квадратыг үргэлж байгуулж болно: дараагийн талын зөрүүнүүд $b$ ба $a$. $a^2 + b^2$ хэлбэрийн утгууд: {lst}. Нийт ${len(L)}$.",
              f"If a side has whole-number differences $a$ and $b$, the area is $a^2 + b^2$. A square can always be built on such a side: the next side has the differences $b$ and $a$. The values of the form $a^2 + b^2$ are {lst}: ${len(L)}$ in all."),
             ("Квадратын талбай нь талынх нь уртын квадрат. Зайн томьёог санаарай.", "The area is the square of the side. Remember the distance formula."),
             [f"Eq({len({a*a+b*b for a in range(9) for b in range(9)} & set(range(1, N+1)))}, {len(L)})", *[f"Eq({a}**2+{b}**2, {a*a+b*b})" for a in range(1, 4) for b in range(1, a + 1) if a * a + b * b <= N]])


@X.kind("multi-step", 5, [(10, 5), (25, 4), (13, 2)])
def _(w, N):
    pts = [(x, y) for x in range(-w, 2 * w) for y in range(1, 2 * w) if x * (x - w) + y * y == 0]
    assert len(pts) == N
    by = [(x, y) for x in range(1, w) for y in range(1, w + 1) if y * y == x * (w - x)]
    assert by == pts
    lst = ", ".join(pr(p) for p in pts)
    dbl = 2 * N
    return P(f"$A(0,\\ 0)$, $B({w},\\ 0)$ цэг өгөв. $C(x,\\ y)$ цэгийн хоёр координат бүхэл тоо, $y > 0$, $\\angle ACB = 90^\\circ$. Ийм $C$ цэг нийт хэд байх вэ?", f"The points are $A(0,\\ 0)$ and $B({w},\\ 0)$. Both coordinates of the point $C(x,\\ y)$ are integers, $y > 0$ and $\\angle ACB = 90^\\circ$. How many such points $C$ are there?",
             n(N), [(n(dbl), "both-sides", ("$x$ тэнхлэгээс доош орших цэгүүдийг бас тоолжээ. $y > 0$ гэж өгсөн.", "Points below the $x$-axis were counted as well. But $y > 0$ is given.")), (n((N + 1) // 2), "symmetry-missed", ("Тэгш хэмтэй цэгүүдийг орхижээ. $x$-ийг $" + str(w) + " - x$ болгож шалгаарай.", f"The symmetric points were left out. Try ${w} - x$ in place of $x$.")), (n(w - 1), "all-x", ("$x$-ийн бүх утгыг тоолжээ. $y$ бас бүхэл байх ёстой.", "Every value of $x$ was counted. But $y$ must be an integer too.")), (n(N + 1), "count-off", ("Нэг цэг илүү байна. $y^2$ бүтэн квадрат эсэхийг шалгаарай.", "That is one too many. Check that $y^2$ is a perfect square."))],
             (f"$AC$ ба $BC$-гийн налалт $\\frac{{y}}{{x}}$, $\\frac{{y}}{{x - {w}}}$. Үржвэр нь $-1$ тул $y^2 = x({w} - x)$. $x = 1, 2, \\ldots, {w-1}$ утгыг шалгаж, баруун тал бүтэн квадрат байхыг олно: {lst}. Нийт ${N}$ цэг.",
              f"The slopes of $AC$ and $BC$ are $\\frac{{y}}{{x}}$ and $\\frac{{y}}{{x - {w}}}$. Their product is $-1$, so $y^2 = x({w} - x)$. Trying $x = 1, 2, \\ldots, {w-1}$, the right side is a perfect square for {lst}: ${N}$ points in all."),
             ("$AC$ ба $BC$-гийн налалтын үржвэрээс $x$, $y$-ийн хамаарлыг гаргаад, $x$-ийн утгуудыг шалгаарай.", "Use the product of the slopes of $AC$ and $BC$ to connect $x$ and $y$, then try the values of $x$."),
             [f"Eq({y}**2, {x}*({w}-{x}))" for x, y in pts])


@X.kind("reverse", 5, [(2, 3, 12), (1, 5, 8), (3, 5, 15)])
def _(a, b, c):
    d = math.isqrt(c * c + (a + b) ** 2)
    assert d * d == c * c + (a + b) ** 2
    f = lambda x: math.hypot(x, a) + math.hypot(x - c, b)
    assert min(f(i / 100) for i in range(-1000, 3000)) >= d - 1e-9
    x0 = Q(a * c, a + b)
    assert abs(f(float(x0)) - d) < 1e-12
    ex = f"\\sqrt{{x^2 + {a*a}}} + \\sqrt{{(x - {c})^2 + {b*b}}}"
    return P(f"$x$ дурын бодит тоо. $\\sqrt{{x^2 + {a*a}}}$ $+$ $\\sqrt{{(x - {c})^2 + {b*b}}}$ нийлбэрийн хамгийн бага утгыг олоорой.", f"$x$ is any real number. Find the least value of the sum $\\sqrt{{x^2 + {a*a}}}$ $+$ $\\sqrt{{(x - {c})^2 + {b*b}}}$.",
             n(d), [(f"${a + b + c}$", "legs-added", ("Энэ нь эвдэрсэн замын урт. Шулуун зам үүнээс богино.", "That is the length of a path with corners. The straight path is shorter.")), (f"${rt(c*c + (a-b)**2)}$", "same-side", ("Хоёр цэгийг $x$ тэнхлэгийн нэг талд тавьжээ. Тэгвэл холбосон хэрчим тэнхлэгийг огтлохгүй.", "This puts both points on the same side of the $x$-axis. Then the segment does not cross the axis.")), (f"${a} + {rt(c*c + b*b)}$", "at-zero", ("Энэ нь $x = 0$ үеийн утга. Өөр $x$-д илүү бага болно.", "That is the value at $x = 0$. Another $x$ gives less."))],
             (f"Эхний язгуур нь $X(x,\\ 0)$ цэгээс $A(0,\\ {a})$ цэг хүртэлх, хоёр дахь нь $X$ цэгээс $B({c},\\ -{b})$ цэг хүртэлх зай. $A$, $B$ нь $x$ тэнхлэгийн хоёр талд байгаа тул $AX + XB$ нь $X$ цэг $AB$ хэрчим дээр байхад хамгийн бага. $AB = \\sqrt{{{c}^2 + {a+b}^2}} = {d}$.",
              f"The first root is the distance from $X(x,\\ 0)$ to $A(0,\\ {a})$ and the second is the distance from $X$ to $B({c},\\ -{b})$. $A$ and $B$ are on opposite sides of the $x$-axis, so $AX + XB$ is least when $X$ is on the segment $AB$. $AB = \\sqrt{{{c}^2 + {a+b}^2}} = {d}$."),
             ("Язгуур бүрийг $(x,\\ 0)$ цэгээс тодорхой нэг цэг хүртэлх зай гэж уншаарай.", "Read each root as the distance from the point $(x,\\ 0)$ to a fixed point."),
             [f"Eq(sqrt({S(x0)}**2+{a*a})+sqrt(({S(x0)}-{c})**2+{b*b}), {d})", f"Eq(sqrt({c}**2+({a}+{b})**2), {d})"])


PARTS = [A, B, C, D, E, F_, G, H, X]
