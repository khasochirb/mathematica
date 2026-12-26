# -*- coding: utf-8 -*-
"""Integrated Math 1 · Functions and sequences.

Skill: decide what makes a relation a function, use f(x) as "the output for the
input x", find domain and range from a rule, a graph or a situation, and treat
an arithmetic or a geometric sequence as a function on 1, 2, 3, ...
What goes wrong: a repeated output taken for a fault, input and output swapped,
the domain of a formula used for a real situation, terms counted instead of
steps (n instead of n - 1), a ratio read from one pair of terms only.
Can do it: find the function hidden in a drawing, a table or a story, say which
inputs make sense, and reach a far term or a hidden rule without a list.
"""
import math
from itertools import permutations, product

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, ang, circle, dec, geo_fig, lin, note, par, plane, polygon, pt, rat, seg, sg, table

UNIT, PREFIX = "functions-and-sequences", "im1-fs"
TITLE = ("Функц ба дараалал", "Functions & Sequences")
BLURB = ("Нэг гаралтын дүрэм, функцийн тэмдэглэгээ, тодорхойлогдох муж ба утгын муж, арифметик ба геометр прогресс.",
         "The one-output rule, function notation, domain and range, arithmetic and geometric sequences.")
MASTERY = {
    "skill": ("Функцийг оролт, гаралтаар нь ойлгож, тодорхойлогдох муж ба утгын мужийг олж, арифметик ба геометр прогрессийг натурал тоон дээрх функц болгон ашиглана.",
              "Read a function as inputs and outputs, find its domain and range, and use arithmetic and geometric sequences as functions on the counting numbers."),
    "mistakes": [
        ("Гаралт давтагдвал функц биш гэж үзэх.", "Taking a repeated output for a sign that it is not a function."),
        ("Оролт ба гаралтын байрыг солих.", "Swapping the input and the output."),
        ("Томьёо зөвшөөрдөг бүх тоог бодит нөхцөлийн тодорхойлогдох муж гэж авах.", "Using every number the formula allows as the domain of a real situation."),
        ("Алхмын оронд гишүүний тоог тоолох: $n - 1$-ийн оронд $n$.", "Counting terms instead of steps: $n$ in place of $n - 1$."),
        ("Зөвхөн эхний хоёр гишүүнээр прогрессийн төрлийг шийдэх.", "Deciding the kind of sequence from the first two terms only."),
    ],
    "canDo": ("Зураг, хүснэгт, өгүүлбэрт нуугдсан функцийг олж, ямар оролт утга учиртайг хэлж, алсын гишүүн эсвэл нуугдсан дүрмийг жагсаалгүйгээр олно.",
              "Find the function hidden in a drawing, a table or a story, say which inputs make sense, and reach a far term or a hidden rule without a list."),
}
WHY.update({
    "steps": ("Алхмын оронд гишүүний дугаарыг авчээ. Эхний гишүүн нэг ч алхам хийгээгүй.", "This counts terms instead of steps. The first term has made no step."),
    "swap-io": ("Оролт ба гаралтын байрыг сольжээ.", "The input and the output are swapped."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "repeat-output": ("Гаралт давтагдаж болно. Зөвхөн нэг оролтод хоёр өөр гаралт байж болохгүй.", "Outputs may repeat. Only one input with two different outputs is not allowed."),
    "example": ("Хэд хэдэн жишээ авч шалгаарай.", "Try several examples."),
    "ends": ("Хил дээрх тоо орох эсэхийг дахин шалгаарай.", "Check again whether the number at the end is included."),
    "other-kind": ("Ялгавар ба харьцааг хоёуланг нь шалгаарай.", "Check both the differences and the ratios."),
    "count-off": ("Захын тохиолдлыг дахин тоолоорой.", "Count the first and the last case again."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def pr(x, y):
    return f"${pt(x, y)}$"


def ls(xs):
    return ",\\ ".join(rat(x) for x in xs)


def od(k):
    """The ordinal word after a numeral: 3 дугаар, 4 дүгээр."""
    d = k % 10 or k % 100
    return f"${k}$ " + ("дүгээр" if d in (1, 4, 9, 40, 90) else "дугаар")


def fl(path):
    return [(float(x), float(y)) for x, y in path]


def at(path, x):
    """The height of a broken line at x."""
    for (a, b), (c, d) in zip(path, path[1:]):
        if a <= x <= c:
            return Q(b) + Q(d - b, c - a) * (x - a)


def tiles(groups, height=130, pts=None, more=()):
    """Unit squares: groups = [(x shift, [(i, j), ...]), ...]."""
    p, o = dict(pts or {}), list(more)
    for g, (dx, cells) in enumerate(groups):
        for i, j in cells:
            k = f"t{g}_{i}_{j}_".replace("-", "m")
            p |= {k + "a": (dx + i, j), k + "b": (dx + i + 1, j), k + "c": (dx + i + 1, j + 1), k + "d": (dx + i, j + 1)}
            o.append(polygon(k + "a", k + "b", k + "c", k + "d", fill=True))
    return geo_fig(p, o, height=height)


ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))
ASK = ("Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", "How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.")


def asn(mn, en, k, why, hint, wr):
    """wr: feedback for the two other words, in the order of ASN."""
    rest = [w for i, w in enumerate(ASN) if i != k]
    return P(f"«{mn}» {ASK[0]}", f"“{en}” {ASK[1]}", ASN[k], [*[(w, "example", t) for w, t in zip(rest, wr)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, None)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Нэг оролт, нэг гаралт", "One input, one output"),
         ("Функцэд оролт бүр яг нэг гаралттай. Гаралт давтагдаж болно.", "In a function every input has exactly one output. Outputs may repeat."),
         ("Хамаарал функц мөн эсэхийг график, хүснэгт, хэмжээнээс шийдэх.", "Decide from a graph, a table or a measurement whether a relation is a function."),
         ("Нэг оролтыг тогтоогоод гаралтыг нь тоолно. График дээр босоо шулуун ингэж шалгана.", "Fix one input and count its outputs. On a graph a vertical line does this."))


@A.kind("figure", 1, [([(-6, -1), (-2, 3)], [(3, 1), (6, 4)]), ([(-6, 4), (-3, 1)], [(4, 3), (7, -2)]), ([(-5, -3), (-3, 2), (-1, 0)], [(2, -2), (5, 3)])])
def _(p, q):
    gap = q[0][0] - p[-1][0]
    ok = lambda s: p[-1][0] < q[0][0] - s
    k = max(s for s in range(gap + 1) if all(ok(t) for t in range(s + 1)))
    assert k == gap - 1 and p[-1][1] != q[0][1]
    return P("Зурагт функцийн график хоёр хэсгээс тогтоно, захын цэгүүд нь графикт орно. Баруун талын цэнхэр хэсгийг зүүн тийш нэг нэг нэгжээр шилжүүлнэ. Шилжүүлэх бүрийн дараа хоёр хэсэг нийлээд функцийн график хэвээр байх ёстой. Хамгийн олондоо хэдэн нэгж шилжүүлэх вэ?",
             "The graph of a function in the figure has two parts, and the end points belong to it. The blue part on the right is moved left one unit at a time. After every move the two parts together must still be the graph of a function. How many units can it be moved at most?",
             n(k), [(n(gap), "ends", ("Ингэвэл хоёр хэсгийн захын цэг нэг босоо шулуун дээр гарч, нэг оролт хоёр гаралттай болно.", "Then the end points of the two parts lie on one vertical line, and one input has two outputs.")),
                    (n(gap + 1), "ends", ("Хоёр хэсэг бие биеийнхээ дээр, доор гарч, олон оролт хоёр гаралттай болно.", "Then the parts lie one above the other, and many inputs have two outputs.")),
                    (n(gap - 2), "count-off", ("Дахиад нэг нэгж шилжүүлэхэд функцийн график хэвээр байна.", "One more unit still leaves the graph of a function."))],
             (f"Хоёр хэсгийн хооронд $x$ тэнхлэгийн дагуу ${q[0][0]} - {par(p[-1][0])} = {gap}$ нэгж зай бий. ${gap}$ нэгж шилжүүлбэл $x = {p[-1][0]}$ хоёр гаралттай болно. Тиймээс хамгийн олондоо ${gap} - 1 = {k}$ нэгж.", f"Along the $x$-axis the gap between the parts is ${q[0][0]} - {par(p[-1][0])} = {gap}$ units. After ${gap}$ units $x = {p[-1][0]}$ would have two outputs. So at most ${gap} - 1 = {k}$ units."),
             ("Хоёр хэсэг нэг босоо шулуун дээр давхцах мөчийг олоорой.", "Find the moment when both parts meet one vertical line."),
             [f"Eq({q[0][0]}-({p[-1][0]})-1, {k})", f"{q[0][0]}-{k} > {p[-1][0]}", f"Eq({q[0][0]}-{k + 1}, {p[-1][0]})"],
             fig=plane(x=(-7, 7), y=(-5, 5), paths=[fl(p), fl(q)], blue=[1], points=[*p[::len(p) - 1], *q[::len(q) - 1]]))


@A.kind("figure", 2, [([(-4, 2), (-1, -1), (1, 2), (3, -1), (5, -1)],), ([(-5, 1), (-3, 1), (-1, 3), (2, -2), (4, 3)],), ([(-5, -3), (-4, 0), (-2, 0), (0, 0), (1, -3), (3, 5), (5, 0)],)])
def _(L):
    ys = [y for _, y in L]
    d = len(set(ys))
    k = len(L) - d
    # the longest subset whose swapped pairs form a function, by trying every subset
    best = max(sum(s) for s in product((0, 1), repeat=len(L)) if len({y for (x, y), t in zip(L, s) if t}) == sum(s))
    assert best == d and len({x for x, _ in L}) == len(L)
    rep = sum(ys.count(y) > 1 for y in set(ys))
    return P("Зурагт функцийн график цэгүүдээр өгөгдөв. Цэг бүрийн хоёр координатын байрыг сольж, $(x,\\ y)$ хосыг $(y,\\ x)$ болгоно. Шинэ хамаарал мөн функц байхын тулд анхны цэгүүдээс хамгийн цөөндөө хэдийг арилгах вэ?",
             "The points in the figure are the graph of a function. In every pair the two coordinates change places: $(x,\\ y)$ becomes $(y,\\ x)$. At least how many of the points must be removed first, so that the new relation is a function too?",
             n(k), [(n(d), "halfway", ("Энэ нь үлдэх цэгийн тоо. Арилгах цэгийг асуусан.", "That is how many points stay. The question asks how many go.")), (n(rep), "count-off", ("Энэ нь давтагдсан өндрийн тоо. Нэг өндөрт гурав ба түүнээс олон цэг байвал нэгээс олныг арилгана.", "That is the number of repeated heights. A height with three or more points loses more than one.") if rep != k else ""),
                    (n(0), "repeat-output", ("Анхны хамаарал функц боловч байр солиход ижил өндөртэй цэгүүд ижил оролттой болно.", "The first relation is a function, but after the change points of equal height get equal inputs.")), (n(len(L)), "arith", ("Бүх цэгийг арилгах шаардлагагүй.", "It is not necessary to remove all the points.")), (n(k + 1), "count-off", ("Өндөр бүрээс нэг цэг үлдээж болно.", "One point of every height may stay."))],
             (f"Байр солиход $y$ нь оролт болно. $y$ нь ${d}$ өөр утгатай тул $y$-ийн утга бүрээс нэг цэг үлдээнэ. ${len(L)} - {d} = {k}$ цэг арилгана.", f"After the change $y$ is the input. There are ${d}$ different values of $y$, and one point of each may stay. So ${len(L)} - {d} = {k}$ points go."),
             ("Аль цэгүүд ижил өндөрт байна вэ?", "Which points have the same height?"),
             [f"Eq({len(L)}-{d}, {k})"], fig=plane(points=L))


def _rects(what, k):
    """Least input with exactly k outputs among rectangles with whole sides."""
    for v in range(1, 200):
        out = {2 * (a + v // a) for a in range(1, v + 1) if v % a == 0} if what == "area" else {a * (v // 2 - a) for a in range(1, v // 2)} if v % 2 == 0 else set()
        if len(out) == k:
            return v, sorted(out)


@A.kind("multi-step", 3, [("area", 2), ("per", 2), ("area", 3)])
def _(what, k):
    v, out = _rects(what, k)
    ar = what == "area"
    i, o = (("талбай", "area"), ("периметр", "perimeter")) if ar else (("периметр", "perimeter"), ("талбай", "area"))
    I, Oo = (("см²", "cm²"), ("см", "cm")) if ar else (("см", "cm"), ("см²", "cm²"))
    wr = {("area", 2): (6, 12, 2), ("per", 2): (10, 12, 6), ("area", 3): (4, 16, 24)}[(what, k)]
    fb = {("area", 2): [("Энэ оролт хоёр гаралттай ч түүнээс бага оролт бий. Квадрат бас тэгш өнцөгт.", "This input has two outputs, but a smaller one works too. A square is also a rectangle."), ("Энэ оролт гурван гаралттай.", "This input has three outputs."), ("Ийм талбайтай тэгш өнцөгт ганц байна.", "There is only one rectangle with this area.")],
          ("per", 2): [("Энэ оролт хоёр гаралттай ч түүнээс бага оролт бий. Квадрат бас тэгш өнцөгт.", "This input has two outputs, but a smaller one works too. A square is also a rectangle."), ("Энэ оролт гурван гаралттай.", "This input has three outputs."), ("Ийм периметртэй тэгш өнцөгт ганц байна.", "There is only one rectangle with this perimeter.")],
          ("area", 3): [("Энэ оролт зөвхөн хоёр гаралттай.", "This input has only two outputs."), ("Энэ оролт гурван гаралттай ч түүнээс бага оролт бий.", "This input has three outputs, but a smaller one works too."), ("Энэ оролт дөрвөн гаралттай.", "This input has four outputs.")]}[(what, k)]
    ways = {("area", 2): "1 \\cdot 4,\\ 2 \\cdot 2", ("per", 2): "1 \\cdot 3,\\ 2 \\cdot 2", ("area", 3): "1 \\cdot 12,\\ 2 \\cdot 6,\\ 3 \\cdot 4"}[(what, k)]
    num = {2: ("хоёр", "two"), 3: ("гурван", "three")}[k]
    return P(f"Талууд нь бүхэл тооны сантиметр урттай бүх тэгш өнцөгтийг авч үзнэ, квадрат мөн орно. Тэгш өнцөгтийн {i[0]}{'г' if ar else 'ийг'} оролт, {o[0]}{'ийг' if ar else 'г'} гаралт гэе. Нэг оролт хэд хэдэн гаралттай байж болох тул энэ хамаарал функц биш. Яг {num[0]} өөр гаралттай хамгийн бага оролтыг олоорой.",
             f"Take all rectangles whose sides are whole numbers of centimetres, squares included. The {i[1]} is the input and the {o[1]} is the output. One input may have several outputs, so this relation is not a function. Find the smallest input that has exactly {num[1]} different outputs.",
             u(v, *I), [(u(w, *I), "count-off", t) for w, t in zip(wr, fb)],
             (f"{'Талбайг' if ar else 'Периметрийг'} багаас нь эхлэн шалгана. ${v}$ {I[0]} үед талууд нь ${ways}$, гаралтууд нь ${ls(out)}$ {Oo[0]}. Түүнээс бага оролт бүр {num[0]} гаралтад хүрэхгүй.", f"Try the inputs from the smallest. For ${v}$ {I[1]} the sides are ${ways}$ and the outputs are ${ls(out)}$ {Oo[1]}. Every smaller input has fewer than {num[1]} outputs."),
             ("Бага оролтоос эхлээд боломжтой талуудыг бичээрэй.", "Start with small inputs and write the possible sides."),
             [f"Eq({len(out)}, {k})"] + ([f"Eq({a}*{v // a}, {v})" for a in range(1, k + 1)] if ar else [f"Eq(2*({a}+{v // 2 - a}), {v})" for a in range(1, k + 1)]))


@A.kind("compare", 2, [([(3, 1, 5), (3, 2, 8), (4, 1, 2), (6, 2, 9), (4, 3, 1)], "C"), ([(7, 2, 4), (1, 2, 6), (5, 3, 4), (9, 3, 6), (2, 8, 4)], "A"), ([(2, 5, 1), (4, 3, 1), (2, 5, 1), (4, 7, 6), (2, 8, 6)], "B")])
def _(R, key):
    def fn(i, j):
        m = {}
        return all(m.setdefault(r[i], r[j]) == r[j] for r in R)
    good = ["ABC"[i] for i in range(3) if all(fn(i, j) for j in range(3))]
    assert good == [key]

    def bad(L):
        i = "ABC".index(L)
        for r, s in product(R, R):
            for j in range(3):
                if r[i] == s[i] and r[j] != s[j]:
                    a, b = sorted((r[j], s[j]))
                    return (f"${L} = {r[i]}$ үед ${'ABC'[j]}$ нь ${a}$ ба ${b}$ гэсэн хоёр өөр утгатай.", f"For ${L} = {r[i]}$ the column ${'ABC'[j]}$ has two different values, ${a}$ and ${b}$.")
    oth = [c for c in "ABC" if c != key]
    rep = key == "B"
    return P(f"Хүснэгтийн мөр бүр нэг бүртгэл. Нэг баганыг оролт болговол нөгөө хоёр багана тус бүр түүний функц болно. Тэр баганын үсгийг бичээрэй.{table(['$A$', '$B$', '$C$'], [[n(v) for v in r] for r in R])}",
             f"Every row of the table is one record. If one of the columns is taken as the input, each of the other two columns is a function of it. Write the letter of that column.{table(['$A$', '$B$', '$C$'], [[n(v) for v in r] for r in R])}",
             f"${key}$", [*[(f"${c}$", "two-outputs", bad(c)) for c in oth], ("$A,\\ B,\\ C$", "two-outputs", (f"${oth[0]}$ оролт болж чадахгүй: ижил утга нь өөр өөр гаралттай.", f"${oth[0]}$ cannot be the input: one of its values has different outputs."))],
             (f"{bad(oth[0])[0]} {bad(oth[1])[0]} " + ("$B$-д $5$ давтагдсан ч хоёр мөр нь яг ижил тул гаралт нэг л байна." if rep else f"${key}$-д давтагдсан утга алга."), f"{bad(oth[0])[1]} {bad(oth[1])[1]} " + ("In $B$ the value $5$ repeats, but its two rows are the same, so it has one output." if rep else f"In ${key}$ no value repeats.")),
             ("Баганад давтагдсан утга байвал тэр мөрүүдийн бусад тоог жишээрэй.", "If a value repeats in a column, compare the other numbers in those rows."),
             [f"Eq({len(set(r['ABC'.index(key)] for r in R))}, {len(set(R))})"])


@A.kind("figure", 3, [({-4: (-3, 1), -1: (-1, 2), 2: (0, 3), 5: (4,)},), ({-3: (-4, 2), 0: (-2, 3), 3: (0, 1, 4)},), ({-5: (-5, 0), -2: (-3, 1), 1: (-1, 2), 4: (3, 5)},)])
def _(C):
    allf = list(product(*C.values()))
    inc = [f for f in allf if all(a < b for a, b in zip(f, f[1:]))]
    k, tot = len(inc), len(allf)
    npt = sum(map(len, C.values()))
    show = "$, $".join(f"({', '.join(map(str, f))})" for f in inc)
    return P("Зургийн хамаарал функц биш. Оролт бүрээс яг нэг цэг үлдээж функц гаргана. Мөн зүүнээс баруун тийш гаралт нь өсөх ёстой. Ийм хэдэн өөр функц гаргаж болох вэ?",
             "The relation in the figure is not a function. Keep exactly one point for every input to get a function. Its outputs must also increase from left to right. How many different functions can be made this way?",
             n(k), [(n(tot), "halfway", ("Энэ нь гаралт өсөх нөхцөлгүй бүх функцийн тоо.", "That counts all the functions, without the condition that the outputs increase.")), (n(npt), "count-off", ("Энэ нь цэгийн тоо. Функц бүр оролт бүрээс нэг цэгтэй.", "That is the number of points. Each function takes one point from every input.")), (n(k - 1), "count-off", ("Нэг функцийг орхижээ. Хамгийн зүүн талын цэг бүрээс дэс дараатай эхлээрэй.", "One function is missing. Start in turn from each point on the far left.")), (n(k + 1), "count-off", ("Нэгийг илүү тоолжээ. Гаралт хоёр зэргэлдээ оролт дээр буурч байгаа эсэхийг шалгаарай.", "One too many. Check that no output drops from one input to the next."))],
             (f"Гаралтуудыг зүүнээс баруун тийш бичвэл боломжтой нь ${show}$. Нийт ${k}$.", f"Written from left to right, the possible outputs are ${show}$. That makes ${k}$."),
             ("Зүүн захын нэг цэгээс эхлээд дараагийн баганад зөвхөн түүнээс дээш цэгийг аваарай.", "Start at one point on the far left and take only higher points in the next column."),
             [f"Eq({k}+{tot - k}, {'*'.join(str(len(v)) for v in C.values())})"], fig=plane(points=[(x, y) for x, v in C.items() for y in v]))


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    if i == 0:
        return asn("Яг $4$ оролттой функц $5$ өөр гаралттай байна.", "A function with exactly $4$ inputs has $5$ different outputs.", 2,
                   ("Оролт бүр нэг л гаралт өгөх тул $4$ оролтоос хамгийн ихдээ $4$ өөр гаралт гарна.", "Every input gives one output, so $4$ inputs give at most $4$ different outputs."), ("Нэг оролт хэдэн гаралт өгдөг вэ?", "How many outputs does one input give?"),
                   [("Оролт бүрийн гаралтыг тоолоорой: гаралт оролтоос олон болж чадах уу?", "Count the output of every input: can there be more outputs than inputs?"), ("Ийм нэг ч функц байгуулж болохгүй. $5$ гаралт гаргахын тулд нэг оролт хоёр гаралттай болох хэрэгтэй.", "Not even one such function exists. For $5$ outputs some input would need two of them.")])
    if i == 1:
        return asn("Координатын хавтгай дээрх шулуун функцийн график болно.", "A line in the coordinate plane is the graph of a function.", 1,
                   ("$y = x$ шулуун функцийн график. Харин $x = 2$ босоо шулуун дээр нэг оролт олон гаралттай тул функцийн график биш.", "The line $y = x$ is the graph of a function. On the vertical line $x = 2$ one input has many outputs, so it is not."), ("Шулуун ямар ямар байрлалтай байж болох вэ?", "What positions can a line have?"),
                   [("Босоо шулууныг шалгаарай.", "Test a vertical line."), ("$y = x$ шулууныг шалгаарай.", "Test the line $y = x$.")])
    return asn("Функц үүсгэдэг таван хосоос нэгийг арилгахад үлдсэн хосууд бас функц үүсгэнэ.", "Five pairs form a function. When one pair is removed, the other pairs form a function too.", 0,
               ("Хос арилгахад аль ч оролт шинэ гаралттай болохгүй. Үлдсэн оролт бүр нэг гаралттай хэвээр байна.", "Removing a pair gives no input a new output. Every input that stays still has one output."), ("Хос арилгахад нэг оролт хоёр гаралттай болж чадах уу?", "Can an input get a second output when a pair is removed?"),
               [("Үгүй болох жишээ хайгаад үзээрэй: арилгасны дараа ямар оролт хоёр гаралттай болох вэ?", "Look for a case where it fails: which input could have two outputs after the removal?"), ("Нэг жишээ авч шалгахад л үлдсэн хосууд функц хэвээр байна.", "Any one example already shows that the pairs left are still a function.")])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Функцийн тэмдэглэгээ", "Function notation"),
         ("$f(a)$ бол оролт $a$ байх үеийн гаралт. Хаалт үржвэр биш.", "$f(a)$ is the output for the input $a$. The brackets do not mean a product."),
         ("Функцийн тэмдэглэгээг зураг, хүснэгт, өгүүлбэртэй холбож, утга ба оролтыг олох.", "Link function notation with figures, tables and stories, and find outputs and inputs."),
         ("Оролтыг $x$ бүрийн оронд хаалттай орлуулна. Гаралт мэдэгдэж байвал тэгшитгэл бичнэ.", "Put the input in place of every $x$, in brackets. When the output is known, write an equation."))


@B.kind("figure", 2, [15, 30, 6])
def _(c):
    x = Q(180 - 2 * c, 3)
    assert 180 - 2 * (x + c) == x and x + c < 90 and x.q == 1
    d = math.radians(64)
    return P(f"Зурагт адил хажуут гурвалжны суурийн өнцөг $x$ градус, оройн өнцөг $f(x)$ градус. $f(x + {c}) = x$ байх $x$-ийг олоорой.",
             f"In the figure an isosceles triangle has base angles of $x$ degrees and an apex angle of $f(x)$ degrees. Find the $x$ for which $f(x + {c}) = x$.",
             n(x), [(n(60), "input-ignored", (f"Энэ нь $f(x) = x$ байх утга. Оролт нь $x + {c}$ байгаа.", f"That solves $f(x) = x$. Here the input is $x + {c}$.")), (n(Q(180 - c, 3)), "arith", (f"Суурийн хоёр өнцөг хоёул ${c}$ градусаар ихэснэ.", f"Both base angles grow by ${c}$ degrees.")), (n(Q(180 + 2 * c, 3)), "arith", (f"Хаалт нээхэд ${2 * c}$-ын өмнө хасах тэмдэг байна.", f"When the brackets are opened there is a minus before ${2 * c}$.")), (n(x + c), "halfway", ("Энэ нь оролт. $x$-ийг өөрийг нь асуусан.", "That is the input. The question asks for $x$ itself."))],
             (f"Гурвалжны өнцгийн нийлбэр $180^\\circ$ тул $f(x) = 180 - 2x$. $180 - 2(x + {c}) = x$ тэгшитгэлээс $3x = {180 - 2 * c}$, $x = {x}$.", f"The angles of a triangle add to $180^\\circ$, so $f(x) = 180 - 2x$. From $180 - 2(x + {c}) = x$ we get $3x = {180 - 2 * c}$, $x = {x}$."),
             ("Эхлээд $f(x)$-ийн томьёог гурвалжны өнцгийн нийлбэрээс бичээрэй.", "First write a formula for $f(x)$ from the angle sum of a triangle."),
             [f"Eq(180-2*({x}+{c}), {x})"],
             fig=geo_fig({"A": (0, 0), "B": (4, 0), "C": (2, 2 * math.tan(d))}, [seg("A", "B"), seg("B", "C", ticks=1), seg("A", "C", ticks=1), ang("A", "B", "C", "x"), ang("B", "A", "C", "x"), ang("C", "A", "B", "f(x)")], height=190))


@B.kind("find-the-mistake", 2, [("2x^2 - 3x", lambda x: 2 * x * x - 3 * x, (-2, 1, 3, 4), -2, 2), ("-x^2 + 4x", lambda x: -x * x + 4 * x, (-3, 1, 2, 5), -3, -3), ("6 - x^2", lambda x: 6 - x * x, (-4, -1, 0, 2), -4, 22)])
def _(e, f, xs, bad, shown):
    v = [shown if x == bad else f(x) for x in xs]
    assert f(bad) != shown and shown not in [f(x) for x in xs]
    t = table(["$x$", *[n(x) for x in xs]], [["$f(x)$", *[n(y) for y in v]]])
    sub = e.replace("x", f"({bad})").replace(f"^2 - 3({bad})", f"^2 - 3 \\cdot ({bad})").replace(f"+ 4({bad})", f"+ 4 \\cdot ({bad})").replace(f"2({bad})^2", f"2 \\cdot ({bad})^2")
    return P(f"Анужин $f(x) = {e}$ функцийн хүснэгт хийхдээ нэг гаралтыг буруу бодожээ.{t}Буруу баганыг зөв гаралттай нь $(x,\\ f(x))$ хосоор бичээрэй.",
             f"Anujin made a table for $f(x) = {e}$ and got one output wrong.{t}Write that column with its correct output as a pair $(x,\\ f(x))$.",
             pr(bad, f(bad)), [(pr(bad, shown), "sign", ("Энэ бол Анужингийн бичсэн буруу хос. Гаралтыг дахин бодоорой.", "That is the wrong pair Anujin wrote. Work out the output again.")), (pr(f(bad), bad), "swap-io"), (pr(xs[1], f(xs[1])), "arith", ("Энэ багана зөв байна.", "This column is right.")), (pr(-bad, f(bad)), "sign", ("Оролтын тэмдгийг алджээ.", "The sign of the input is lost."))],
             (f"$f({bad}) = {sub} = {f(bad)}$, хүснэгтэд ${shown}$ гэж бичсэн. Бусад багана зөв.", f"$f({bad}) = {sub} = {f(bad)}$, but the table says ${shown}$. The other columns are right."),
             ("Оролт бүрийг хаалттай орлуулж, багануудыг нэг нэгээр нь шалгаарай.", "Put each input in brackets and check the columns one by one."),
             [f"Eq({e.replace('^', '**').replace('2x', '2*x').replace('3x', '3*x').replace('4x', '4*x').replace('x', f'({bad})')}, {f(bad)})", f"Ne({f(bad)}, {shown})"])


@B.kind("figure", 3, [((2, 3), (-1, 4), 4), ((-1, 1), (2, 1), 3), ((Q(1, 2), 2), (-1, 1), -4)])
def _(f, g, c):
    fx, gx = (lambda t: f[0] * t + f[1]), (lambda t: g[0] * t + g[1])
    a = (Q(g[0]) * c + g[1] - f[1]) / (Q(f[0]) - g[0])
    X = Q(g[1] - f[1]) / (Q(f[0]) - g[0])
    y = fx(a)
    assert a.q == 1 and gx(a + c) == y and Q(y).q == 1 and all(abs(v) <= 6 for v in (a, a + c, y))
    other = (Q(g[0]) * -c + g[1] - f[1]) / (Q(f[0]) - g[0])
    e = f"a {sg(c)}"
    return P(f"Зурагт $f$ ба $g$ функцийн графикууд өгөгдөв. $f(a) = g({e})$ байх $a$-г олоорой.", f"The figure shows the graphs of $f$ and $g$. Find $a$ for which $f(a) = g({e})$.",
             f"$a = {a}$", [(f"$a = {a + c}$", "halfway", ("Энэ нь $g$-гийн оролт. $a$ нь $f$-ийн оролт.", "That is the input of $g$. The letter $a$ is the input of $f$.")), (f"$a = {rat(X)}$", "input-ignored", ("Энэ нь графикуудын огтлолцсон цэгийн $x$ координат: тэнд хоёр оролт тэнцүү.", "That is the $x$-coordinate of the point where the graphs meet: there the two inputs are equal.")), (f"$a = {y}$", "swap-io", ("Энэ нь гаралт. Оролтыг асуусан.", "That is the output. The question asks for the input.")), (f"$a = {rat(other)}$", "arith", ("Хоёр оролтын ялгаврыг эсрэг тийш нь авчээ.", "The difference between the inputs is taken the wrong way."))],
             (f"$f({a}) = {y}$, $g({a + c}) = {y}$. $g$-гийн оролт $f$-ийнхээс ${abs(c)}$ нэгжээр {'их' if c > 0 else 'бага'} бөгөөд гаралт нь тэнцүү. Иймд $a = {a}$.", f"$f({a}) = {y}$ and $g({a + c}) = {y}$. The input of $g$ is ${abs(c)}$ {'more' if c > 0 else 'less'} than that of $f$, and the outputs are equal. So $a = {a}$."),
             (f"Нэг өндөрт байгаа, хоорондоо ${abs(c)}$ нэгж зайтай хоёр цэг хайгаарай.", f"Look for two points at the same height that are ${abs(c)}$ units apart."),
             [f"Eq({S(f[0])}*({a})+({f[1]}), {S(g[0])}*({a + c})+({g[1]}))"], fig=plane(lines=[(*f, "f"), (*g, "g")]))


DAYS = (("Даваа", "Monday"), ("Мягмар", "Tuesday"), ("Лхагва", "Wednesday"), ("Пүрэв", "Thursday"), ("Баасан", "Friday"), ("Бямба", "Saturday"), ("Ням", "Sunday"))


@B.kind("multi-step", 2, [(100, 3, 5), (80, 6, 2), (60, 7, 1)])
def _(N, s, k):
    D = lambda t: (s - 1 + t - 1) % 7 + 1
    L = [t for t in range(1, N + 1) if D(t) == k]
    f, c = L[0], len(L)
    return P(f"Гарагуудыг Даваагаас Ням хүртэл $1$, $2$, $\\ldots$, $7$ гэж дугаарлав. $D(n)$ нь дасгалын хөтөлбөрийн $n$ дэх өдрийн гарагийн дугаар. Хөтөлбөр {DAYS[s - 1][0]} гарагт эхэлж, ${N}$ өдөр үргэлжилнэ. $D(n) = {k}$ байх хэдэн $n$ байгаа вэ?",
             f"The days of the week from Monday to Sunday are numbered $1$, $2$, $\\ldots$, $7$. $D(n)$ is the number of the weekday on day $n$ of a training plan. The plan starts on a {DAYS[s - 1][1]} and lasts ${N}$ days. For how many values of $n$ is $D(n) = {k}$?",
             n(c), [(n(f), "halfway", ("Энэ нь ийм анхны өдрийн дугаар.", "That is the number of the first such day.")), (n(c - 1), "count-off", ("Анхны өдрийг оруулж тоолоорой.", "Count the first such day too.")), (n(L[-1]), "halfway", ("Энэ нь ийм сүүлийн өдрийн дугаар.", "That is the number of the last such day.")), (n(c + 1), "count-off", (f"Дараагийн ийм өдөр ${N}$-аас хойш болно.".replace(f"${N}$-аас", W(N, "abl")), f"The next such day comes after day ${N}$."))],
             (f"$D(n) = {k}$ анх $n = {f}$ үед биелж, цааш $7$ өдөр тутамд давтагдана: ${f},\\ {f + 7},\\ \\ldots,\\ {L[-1]}$. ${L[-1]} = {f} + 7 \\cdot {c - 1}$ тул нийт ${c}$ өдөр.", f"$D(n) = {k}$ first at $n = {f}$ and then every $7$ days: ${f},\\ {f + 7},\\ \\ldots,\\ {L[-1]}$. Since ${L[-1]} = {f} + 7 \\cdot {c - 1}$, there are ${c}$ such days."),
             ("Ийм анхны өдрийг олоод, дараагийнх нь хэд хоногийн дараа болохыг бодоорой.", "Find the first such day, then see after how many days the next one comes."),
             [f"Eq({f}+7*{c - 1}, {L[-1]})", f"{L[-1]} <= {N}", f"{L[-1] + 7} > {N}", f"Eq(Mod({s}+{f}-1-{k}, 7), 0)"])


@B.kind("figure", 2, [(-2, 8, 14, 1, 2), (-3, 10, 12, 2, 1), (Q(-1, 2), 9, 22, 4, 8)])
def _(m, b, per, x, sh):
    f = lambda t: Q(m) * t + b
    assert 2 * (x + f(x)) == per and f(x) > 0 and f(sh) > 0 and sh != x
    x1 = Q(per - b) / (1 + Q(m))
    return P(f"$P$ цэг $f(x) = {lin(m, b)}$ функцийн график дээр координатын I мөчид хөдөлнө. Зурагт түүний нэг байрлал ба $O$, $P$ хоёрыг эсрэг оройгоо болгосон тэгш өнцөгтийг үзүүлэв. Тэгш өнцөгтийн периметр ${per}$ байх үеийн $P$ цэгийн $x$ координатыг олоорой.",
             f"Point $P$ moves in quadrant I along the graph of $f(x) = {lin(m, b)}$. The figure shows one of its positions and the rectangle with opposite corners $O$ and $P$. Find the $x$-coordinate of $P$ when the perimeter of the rectangle is ${per}$.",
             n(x), [(n(f(x)), "swap-io", ("Энэ нь тэр үеийн $y$ координат.", "That is the $y$-coordinate at that moment.")), (n(sh), "halfway", ("Энэ нь зурагт үзүүлсэн байрлал. Тэнд периметр өөр.", "That is the position in the figure. The perimeter is different there.")), (n(Q(per, 2)), "halfway", ("Энэ нь хоёр талын нийлбэр.", "That is the sum of the two sides.")), (n(x1), "arith", ("Хоёр талын нийлбэрийг периметртэй тэнцүүлжээ. Периметрт тал бүр хоёр удаа орно.", "The sum of two sides was set equal to the perimeter. Each side is counted twice in it.")), (n(b), "arith", (f"$x = {b}$ үед $P$ тэнхлэг дээр эсвэл гадна гарна.", f"At $x = {b}$ the point $P$ is not where the perimeter is right."))],
             (f"Талууд нь $x$ ба $f(x)$. $2(x + f(x)) = {per}$ тул $x + ({lin(m, b)}) = {per // 2}$. Эндээс $x = {x}$, $f({x}) = {rat(f(x))}$.", f"The sides are $x$ and $f(x)$. From $2(x + f(x)) = {per}$ we get $x + ({lin(m, b)}) = {per // 2}$. So $x = {x}$ and $f({x}) = {rat(f(x))}$."),
             ("Тэгш өнцөгтийн өндөр нь $P$ цэг дэх гаралт.", "The height of the rectangle is the output at $P$."),
             [f"Eq(2*({x}+{S(m)}*{x}+{b}), {per})"],
             fig=plane(x=(-1, 10), y=(-1, 11), lines=[(m, b)], paths=[fl([(0, 0), (sh, 0), (sh, f(sh)), (0, f(sh)), (0, 0)])], blue=[0], points=[(0, 0, "O"), (sh, float(f(sh)), "P")]))


@B.kind("modelling", 2, [(3, 3, 12000), (2, 5, 14000), (2, 4, 13500)])
def _(a, k, D):
    q = Q(D, k - 1)
    p = 2300
    C = lambda t: p * t + q
    assert C(a * k) == k * C(a) - D and q.q == 1
    big_ = lambda v: f"{int(v):,}".replace(",", "\\,") if v >= 10000 else str(int(v))
    M = lambda v: u(big_(v), "төгрөг", "tugriks")
    return P(f"Дэлгүүр $n$ савыг гэрт хүргэж өгөхөд $C(n)$ төгрөг авна. Энэ үнэ нь савнуудын үнэ ба савны тооноос хамаардаггүй хүргэлтийн төлбөрөөс бүрдэнэ. Савнууд бүгд ижил үнэтэй. $C({a * k}) = {k} \\cdot C({a}) - {big_(D)}$ бол хүргэлтийн төлбөрийг олоорой.",
             f"A shop takes $C(n)$ tugriks for bringing $n$ jars to your home. This is the price of the jars plus a delivery fee that does not depend on the number of jars. All jars cost the same. Find the delivery fee if $C({a * k}) = {k} \\cdot C({a}) - {big_(D)}$.",
             M(q), [(M(D), "halfway", (f"Зөрүүнд хүргэлтийн төлбөр ${k - 1}$ удаа орсон.", f"The difference holds the delivery fee ${k - 1}$ times.") if k > 2 else ""), (M(Q(D, k)), "count-off", (f"${k}$ захиалгад хүргэлтийн төлбөр ${k}$ удаа, нэг том захиалгад $1$ удаа орно.", f"In ${k}$ orders the fee is paid ${k}$ times, in one large order $1$ time.")), (M(2 * D), "arith", ("Зөрүүг үржүүлэх биш, хэдэн төлбөр болохыг бодно.", "Do not multiply the difference. Think how many fees it holds.")), (M(D * k), "arith", (f"${k}$ захиалга ба нэг том захиалгын үнийн зөрүү юунаас бүрдэхийг бодоорой.", f"Think what makes the difference between ${k}$ orders and one large order."))],
             (f"${a}$ савтай ${k}$ захиалга, ${a * k}$ савтай нэг захиалга хоёрт савны үнэ тэнцүү. Харин хүргэлтийн төлбөр ${k}$ ба $1$ удаа орно. Зөрүү нь ${k} - 1 = {k - 1}$ төлбөр: ${big_(D)} : {k - 1} = {big_(q)}$ төгрөг.", f"Take ${k}$ orders of ${a}$ jars and one order of ${a * k}$ jars: the jars cost the same. But the fee is paid ${k}$ times and $1$ time. The difference is ${k} - 1 = {k - 1}$ fees: ${big_(D)} : {k - 1} = {big_(q)}$ tugriks."),
             (f"${k} \\cdot C({a})$ нь ${a}$ савтай ${k}$ тусдаа захиалгын үнэ.", f"${k} \\cdot C({a})$ is the price of ${k}$ separate orders of ${a}$ jars."),
             [f"Eq({k}*({p}*{a}+{q})-({p}*{a * k}+{q}), {D})"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Тодорхойлогдох муж ба утгын муж", "Domain and range"),
         ("Тодорхойлогдох муж нь боломжтой оролтууд, утгын муж нь гарсан гаралтууд. Нөхцөл байдал томьёоноос илүү хязгаарлаж болно.", "The domain is the possible inputs, the range is the outputs that come out. A situation may limit more than the formula."),
         ("Тодорхойлогдох муж ба утгын мужийг график, хэмжээ, бодит нөхцөлөөс олох.", "Find domain and range from a graph, a measurement or a real situation."),
         ("Мужийг графикаас олохдоо зүүн ба баруун зах, хамгийн доод ба дээд цэгийг харна.", "On a graph look at the left and right ends for the domain and at the lowest and highest points for the range."))


@C.kind("figure", 1, [([(-5, 1), (-3, 4), (1, -2), (4, 2)],), ([(-4, -1), (-1, -5), (2, 3), (5, 0)],), ([(-5, 2), (-2, 5), (0, 1), (2, 3), (3, -1)],)])
def _(p):
    xs, ys = [a for a, _ in p], [b for _, b in p]
    w, h = xs[-1] - xs[0], max(ys) - min(ys)
    e = abs(ys[-1] - ys[0])
    return P("Зурагт $f$ функцийн график бүхэлдээ өгөгдөв. Графикийг бүтнээр нь багтаах, талууд нь тэнхлэгүүдтэй параллель хамгийн жижиг тэгш өнцөгтийн талбай хэдэн квадрат нэгж вэ?",
             "The figure shows the whole graph of $f$. Take the smallest rectangle with sides parallel to the axes that holds the whole graph. How many square units is its area?",
             n(w * h), [(n(w * e), "ends", ("Зөвхөн хоёр захын цэгийн өндрийг авчээ. Утгын мужид хамгийн доод ба дээд цэг хэрэгтэй.", "Only the heights of the two end points were used. The range needs the lowest and the highest point.")), (n(2 * (w + h)), "arith", ("Энэ нь периметр.", "That is the perimeter.")), (n(w * max(ys)), "ends", ("Өндрийг $x$ тэнхлэгээс хэмжжээ. График тэнхлэгээс доош бас явна.", "The height was measured from the $x$-axis. The graph also goes below it.")), (n(w + h), "arith", ("Хоёр хэмжээг нэмжээ. Талбайд үржүүлнэ.", "The two sizes were added. For an area they are multiplied."))],
             (f"Тодорхойлогдох муж ${xs[0]} \\le x \\le {xs[-1]}$, өргөн нь ${w}$. Утгын муж ${min(ys)} \\le y \\le {max(ys)}$, өндөр нь ${h}$. Талбай ${w} \\cdot {h} = {w * h}$.", f"The domain is ${xs[0]} \\le x \\le {xs[-1]}$, so the width is ${w}$. The range is ${min(ys)} \\le y \\le {max(ys)}$, so the height is ${h}$. The area is ${w} \\cdot {h} = {w * h}$."),
             ("Тэгш өнцөгтийн өргөн ба өндөр функцийн аль мужтай холбоотой вэ?", "How are the width and the height of the rectangle linked with the domain and the range?"),
             [f"Eq(({xs[-1]}-({xs[0]}))*({max(ys)}-({min(ys)})), {w * h})"], fig=plane(paths=[fl(p)], points=[p[0], p[-1]]))


@C.kind("multi-step", 2, [(36, "s"), (49, "l"), (100, "s")])
def _(A_, how):
    r = math.isqrt(A_)
    s = how == "s"
    for t in range(1, A_ + 1):
        assert ((Q(A_, t) >= t) if s else (Q(A_, t) <= t)) == ((t <= r) if s else (t >= r))
    a = f"$0 < x \\le {r}$" if s else f"$x \\ge {r}$"
    wr = [(f"$0 < x < {A_}$" if s else "$x > 0$", "context", (f"$x$ нь {'богино' if s else 'урт'} тал гэсэн нөхцөлийг ашиглаагүй байна.", f"The condition that $x$ is the {'shorter' if s else 'longer'} side was not used.")),
          (f"$x \\ge {r}$" if s else f"$0 < x \\le {r}$", "context", (f"Энэ мужид $x$ нь {'урт' if s else 'богино'} тал болно.", f"For these values $x$ is the {'longer' if s else 'shorter'} side.")),
          (f"$0 < x < {r}$" if s else f"$x > {r}$", "ends", ("Хоёр тал тэнцүү байж болох тул хил дээрх тоо орно.", "The two sides may be equal, so the end value is included."))]
    return P(f"Тэгш өнцөгтийн талбай ${A_}$ см². Нэг тал нь $x$ см, нөгөө тал нь $f(x) = {F(A_, 'x')}$ см. $x$ нь {'урт' if not s else 'богино'} тал бөгөөд хоёр тал тэнцүү ч байж болно. $f$ функцийн тодорхойлогдох мужийг {'давхар ' if s else ''}тэнцэтгэл бишээр бичээрэй.",
             f"The area of a rectangle is ${A_}$ cm². One side is $x$ cm and the other is $f(x) = {F(A_, 'x')}$ cm. Here $x$ is the {'longer' if not s else 'shorter'} side, and the two sides may also be equal. Write the domain of $f$ as a{' double' if s else 'n'} inequality.",
             a, wr,
             (f"$x$ {'урт' if not s else 'богино'} тал тул $x {'\\le' if s else '\\ge'} {F(A_, 'x')}$. $x > 0$ тул $x \\cdot x {'\\le' if s else '\\ge'} {A_}$ болно. ${r} \\cdot {r} = {A_}$ үед тэнцэнэ. Иймд {a}.", f"Since $x$ is the {'longer' if not s else 'shorter'} side, $x {'\\le' if s else '\\ge'} {F(A_, 'x')}$. As $x > 0$, this means $x \\cdot x {'\\le' if s else '\\ge'} {A_}$, with equality for ${r} \\cdot {r} = {A_}$. So {a}."),
             ("Хоёр тал яг тэнцүү байх тохиолдлоос эхлээрэй.", "Start with the case when the two sides are equal."),
             [f"Eq({r}*{r}, {A_})", f"Rational({A_}, {r - 1}) > {r - 1}", f"Rational({A_}, {r + 1}) < {r + 1}"])


@C.kind("reverse", 2, [(8, 5), (12, 4), (15, 3)])
def _(c, k):
    L = [t for t in range(1, 200) if -(-t // c) == k]
    lo, hi = L[0], L[-1]
    d = lambda a, b, s="\\le", t="\\le": f"${a} {s} n {t} {b}$"
    return P(f"Завь нэг удаад хамгийн ихдээ ${c}$ хүн гол гатлуулна. $B(n)$ нь $n$ хүнийг гатлуулахад хамгийн цөөндөө хэдэн удаа явахыг заана. Хоосон буцахыг тоолохгүй. $B(n) = {k}$ байх бүх бүхэл $n$-ийг $a \\le n \\le b$ хэлбэрийн давхар тэнцэтгэл бишээр бичээрэй.",
             f"A boat takes at most ${c}$ people across a river in one trip. $B(n)$ is the least number of trips needed for $n$ people. Empty trips back are not counted. Write all whole numbers $n$ with $B(n) = {k}$ as a double inequality of the form $a \\le n \\le b$.",
             d(lo, hi), [(d(lo - 1, hi), "ends", (f"${lo - 1}$ хүн ${k - 1}$ удаад яг багтана.", f"${lo - 1}$ people fit exactly into ${k - 1}$ trips.")), (d(hi, hi + c - 1), "ends", (f"${hi + 1}$ хүнд ${k + 1}$ удаа явна.", f"${hi + 1}$ people need ${k + 1}$ trips.")), (d(lo, hi - 1), "ends", (f"${hi}$ хүн ${k}$ удаад яг багтана.", f"${hi}$ people fit exactly into ${k}$ trips.")), (d(1, hi), "context", (f"Цөөн хүнд ${k}$ удаа явах шаардлагагүй.", f"A small group does not need ${k}$ trips."))],
             (f"${k}$ удаад хамгийн ихдээ ${k} \\cdot {c} = {hi}$ хүн, ${k - 1}$ удаад ${k - 1} \\cdot {c} = {lo - 1}$ хүн гатална. Иймд {d(lo, hi)}.", f"In ${k}$ trips at most ${k} \\cdot {c} = {hi}$ people cross, in ${k - 1}$ trips ${k - 1} \\cdot {c} = {lo - 1}$ people. So {d(lo, hi)}."),
             (f"${k - 1}$ удаа явахад хүрэхгүй байх хамгийн цөөн хүнийг олоорой.", f"Find the smallest group for which ${k - 1}$ trips are not enough."),
             [f"Eq(ceiling(Rational({lo}, {c})), {k})", f"Eq(ceiling(Rational({hi}, {c})), {k})", f"Eq(ceiling(Rational({lo - 1}, {c})), {k - 1})", f"Eq(ceiling(Rational({hi + 1}, {c})), {k + 1})"])


@C.kind("figure", 3, [([(-6, 1), (-4, 4), (-1, -3), (2, 2), (5, -1)], "l", -1), ([(-6, -1), (-3, 4), (0, -4), (3, 1), (5, 4), (6, 2)], "r", 0), ([(-5, 3), (-2, -3), (2, 2), (4, 5), (6, 0)], "l", 4)])
def _(p, side, a):
    ys = [y for _, y in p]
    lo, hi = min(ys), max(ys)

    def full(t):
        c = [t] + [x for x, _ in p if (x <= t if side == "l" else x >= t)]
        v = [at(p, x) for x in c]
        return min(v) == lo and max(v) == hi
    cand = [Q(i, 4) for i in range(4 * p[0][0], 4 * p[-1][0] + 1) if full(Q(i, 4))]
    assert (min(cand) if side == "l" else max(cand)) == a
    L = side == "l"
    mins, maxs = [x for x, y in p if y == lo], [x for x, y in p if y == hi]
    firstmin, firstmax = (min(mins), min(maxs)) if L else (max(mins), max(maxs))
    early = min(firstmin, firstmax) if L else max(firstmin, firstmax)
    sgn = "\\le" if L else "\\ge"
    return P(f"Зурагт $f$ функцийн график бүхэлдээ өгөгдөв. Графикийн зөвхөн $x {sgn} a$ байх хэсгийг үлдээнэ. Утгын муж нь өөрчлөгдөхгүй байх хамгийн {'бага' if L else 'их'} $a$-г олоорой.",
             f"The figure shows the whole graph of $f$. Only the part with $x {sgn} a$ is kept. Find the {'least' if L else 'greatest'} $a$ for which the range does not change.",
             n(a), [(n(early), "halfway", ("Энэ хэсэгт хамгийн доод, хамгийн дээд хоёр цэгийн зөвхөн нэг нь орно.", "That part holds only one of the two: the lowest or the highest point.")), (n(p[-1][0] if L else p[0][0]), "ends", ("Ингэвэл график бүтнээрээ үлдэнэ. Түүнээс илүү ихийг таслаж болно.", "Then the whole graph stays. More of it can be cut off.")), (n(lo), "swap-io", ("Энэ нь хамгийн бага гаралт. Оролтыг асуусан.", "That is the least output. The question asks for an input.")), (n(hi), "swap-io", ("Энэ нь хамгийн их гаралт. Оролтыг асуусан.", "That is the greatest output. The question asks for an input."))],
             (f"Утгын муж ${lo} \\le y \\le {hi}$. Үлдсэн хэсэгт хамгийн доод $y = {lo}$, хамгийн дээд $y = {hi}$ хоёул орох ёстой. {'Зүүн' if L else 'Баруун'} талаас явахад энэ хоёр гаралт хоёул $x = {a}$ хүрэхэд гарсан байна.", f"The range is ${lo} \\le y \\le {hi}$. The part that stays must hold both the lowest value $y = {lo}$ and the highest value $y = {hi}$. Coming from the {'left' if L else 'right'}, both have appeared when we reach $x = {a}$."),
             ("Утгын мужийг хамгийн доод ба хамгийн дээд цэг тогтооно. Хоёул үлдэх ёстой.", "The range is fixed by the lowest and the highest point. Both must stay."),
             [f"Eq({at(p, firstmin)}, {lo})", f"Eq({at(p, firstmax)}, {hi})", f"Eq({'Max' if L else 'Min'}({firstmin}, {firstmax}), {a})"], fig=plane(paths=[fl(p)], points=[p[0], p[-1]]))


@C.kind("modelling", 3, [(300, 12, 20, 140), (240, 15, 30, 180), (200, 20, 10, 250)])
def _(s, r, b, c):
    t1, t2 = Q(s, r), Q(c - b, r)
    T = min(t1, t2)
    end = s - r * T
    full = t2 < t1
    d = lambda lo, hi: f"${rat(lo)} \\le y \\le {rat(hi)}$"
    return P(f"$A$ саванд ${s}$ л, $B$ саванд ${b}$ л ус байна. Минутад ${r}$ л усыг $A$-гаас $B$ рүү шахна. $B$ савны багтаамж ${c}$ л. $A$ хоосорвол эсвэл $B$ дүүрвэл насос шууд зогсоно. $f(t)$ нь насос ажиллаж эхэлснээс $t$ минутын дараа $A$ саванд байх ус (л). Насос зогсох хүртэлх $f$ функцийн утгын мужийг $y$-ийн давхар тэнцэтгэл бишээр бичээрэй.",
             f"Tank $A$ holds ${s}$ L of water and tank $B$ holds ${b}$ L. A pump moves ${r}$ L a minute from $A$ to $B$. Tank $B$ has room for ${c}$ L in all. The pump stops at once when $A$ is empty or $B$ is full. $f(t)$ is the water in tank $A$, in litres, $t$ minutes after the pump starts. Write the range of $f$ until the pump stops as a double inequality in $y$.",
             d(end, s), [*([(d(0, s), "context", (f"$A$ хоосрохоос өмнө $B$ дүүрч, насос зогсоно.", f"$B$ is full before $A$ is empty, and the pump stops."))] if full else [(d(s - (c - b) if s - (c - b) > 0 else 50, s), "arith", (f"$A$ хоосортол $B$ дүүрэхгүй. Насос хэзээ зогсохыг дахин шалгаарай.", f"$B$ is not full by the time $A$ is empty. Check again when the pump stops."))]),
                         (d(0, T), "swap-io", ("Энэ нь тодорхойлогдох муж буюу хугацаа.", "That is the domain, the time.")), (d(b, b + r * T), "halfway", ("Энэ нь $B$ савны усны утгын муж.", "That is the range of the water in tank $B$.")), (d(c, s), "context", ("$A$ саванд үлдэх усыг тооцоорой, $B$-гийн багтаамжийг биш.", "Work out the water left in $A$, not the size of $B$."))],
             (f"$A$ хоосрох хугацаа ${s} : {r} = {rat(t1)}$ минут, $B$ дүүрэх хугацаа $({c} - {b}) : {r} = {rat(t2)}$ минут. Насос ${rat(T)}$ минутын дараа зогсоно. $f(0) = {s}$, $f({rat(T)}) = {s} - {r} \\cdot {rat(T)} = {rat(end)}$. Утгын муж {d(end, s)}.", f"$A$ is empty after ${s} : {r} = {rat(t1)}$ minutes, $B$ is full after $({c} - {b}) : {r} = {rat(t2)}$ minutes. The pump stops after ${rat(T)}$ minutes. $f(0) = {s}$ and $f({rat(T)}) = {s} - {r} \\cdot {rat(T)} = {rat(end)}$. The range is {d(end, s)}."),
             ("Аль нь түрүүлж болох вэ: $A$ хоосрох уу, $B$ дүүрэх үү?", "What happens first: is $A$ empty or is $B$ full?"),
             [f"Eq({s}-{r}*Min({S(t1)}, {S(t2)}), {S(end)})"])


@C.kind("multi-step", 3, [(-1, 3, -2, 10), (2, 8, -5, 3), (-6, 0, 1, 9)])
def _(a, b, c, d):
    x, y = sp.symbols("x y")
    m = Q(d - c, b - a)
    s = sp.solve([y - (c + m * (x - a)), y - (d - m * (x - a))], [x, y])
    X, Y = s[x], s[y]
    assert X == Q(a + b, 2) and Y == Q(c + d, 2)
    return P(f"Тодорхойлогдох муж нь ${a} \\le x \\le {b}$, утгын муж нь ${c} \\le y \\le {d}$ байх шугаман функц яг хоёр бий. Энэ хоёр функцийн график огтлолцох цэгийг олоорой.",
             f"There are exactly two linear functions with domain ${a} \\le x \\le {b}$ and range ${c} \\le y \\le {d}$. Find the point where their graphs meet.",
             pr(X, Y), [(pr(Y, X), "swap-io", ("Хоёр координатын байрыг сольжээ.", "The two coordinates are swapped.")), (pr(Q(b - a, 2), Q(d - c, 2)), "arith", ("Мужийн уртын хагасыг авчээ. Мужийн дунд цэгийг олоорой.", "That is half the length of each interval. Find the middle of the interval.")), (pr(a + b, c + d), "arith", ("Захын хоёр тоог нэмжээ. Дунд цэгийг олоход $2$-т хуваана.", "The two ends were added. For the middle, divide by $2$.")), (pr(a, c), "ends", ("Нэг функц энэ цэгээс эхэлнэ, нөгөө нь биш.", "One of the functions starts at this point, the other does not."))],
             (f"Нэг функц $({a},\\ {c})$-ээс $({b},\\ {d})$ хүртэл өснө, нөгөө нь $({a},\\ {d})$-ээс $({b},\\ {c})$ хүртэл буурна. Эдгээр нь нэг тэгш өнцөгтийн хоёр диагональ тул дундаа огтлолцоно: $x = {F(f'{a} + {par(b)}', 2)} = {rat(X)}$, $y = {F(f'{c} + {par(d)}', 2)} = {rat(Y)}$.".replace(")$-ээс", ")$ цэгээс").replace(")$ хүртэл", ")$ цэг хүртэл"),
              f"One of them rises from $({a},\\ {c})$ to $({b},\\ {d})$, the other falls from $({a},\\ {d})$ to $({b},\\ {c})$. They are the two diagonals of a rectangle, so they meet in its middle: $x = {F(f'{a} + {par(b)}', 2)} = {rat(X)}$, $y = {F(f'{c} + {par(d)}', 2)} = {rat(Y)}$."),
             ("Нэг функц өсөж, нөгөө нь буурна. Захын цэгүүдийг нь тэмдэглээрэй.", "One function rises and the other falls. Mark their end points."),
             [f"Eq({c}+{S(m)}*({X}-({a})), {Y})", f"Eq({d}-{S(m)}*({X}-({a})), {Y})"])


# ---------------------------------------------------------------- D
D = Part("D", 1, ("Дасгал: алхам, ялгавар, харьцаа", "Drill: steps, differences, ratios"),
         ("Зөвхөн асуусан зүйлийг бичнэ.", "Write only what is asked."),
         ("Гишүүдийн хоорондох алхмыг зөв тоолж, ялгавар ба харьцааг ялгаж уншина.", "Count the steps between terms correctly and tell a difference from a ratio."),
         ("Арифметик прогрессийн ялгавар $d$, геометр прогрессийн харьцаа $r$ тогтмол. $a_1$-ээс $a_n$ хүртэл $n - 1$ алхам.", "An arithmetic sequence has a constant difference $d$, a geometric one a constant ratio $r$. From $a_1$ to $a_n$ there are $n - 1$ steps."))


@D.kind("figure", 1, [(3, 15, 96), (2, 9, 84), (5, 20, 90)])
def _(i, j, L):
    d = Q(L, j - i)
    assert d.q == 1
    M = lambda v: u(rat(v), "м", "m")
    pts, obj = {"g0": (-0.6, 0), "g1": (7.6, 0)}, [seg("g0", "g1")]
    for k in range(5):
        x = [0, 1.5, 3, 4.5, 7][k]
        pts |= {f"a{k}": (x, 0), f"b{k}": (x, 1.1), f"n{k}": (x, -0.4), f"h{k}": (x, 1.2)}
        obj += [seg(f"a{k}", f"b{k}"), circle(f"h{k}", 0.13, fill=True), *([note(f"n{k}", k + 1)] if k < 4 else [])]
    pts["dd"] = (5.75, 0.5)
    obj.append(note("dd", "..."))
    return P(f"Цэцэрлэгт хүрээлэнгийн гэрлийн шонгууд хоорондоо ижил зайтай, дарааллаараа дугаарласан. {od(i)} шонгоос {od(j)} шон хүртэл ${L}$ м. Зэргэлдээ хоёр шонгийн хоорондох зайг олоорой.",
             f"The lamps in a park stand at equal distances and are numbered in order. From lamp number ${i}$ to lamp number ${j}$ it is ${L}$ m. Find the distance between neighbouring lamps.",
             M(d), [(M(Q(L, j - i + 1)), "steps", (f"${j - i + 1}$ шонгийн хооронд ${j - i}$ зай бий.", f"Between ${j - i + 1}$ lamps there are ${j - i}$ gaps.")), (M(Q(L, j)), "steps", (f"Зайг {od(1)} шонгоос биш, {od(i)} шонгоос хэмжсэн.", f"The distance is measured from lamp ${i}$, not from lamp $1$.")), (M(j - i), "halfway", ("Энэ нь зайн тоо.", "That is the number of gaps.")), (M(Q(L, j - i - 1)), "steps", ("Зайн тоог нэгээр дутуу авчээ.", "The number of gaps is one too small."))],
             (f"Хооронд нь ${j} - {i} = {j - i}$ зай бий. ${L} : {j - i} = {d}$ м.", f"There are ${j} - {i} = {j - i}$ gaps between them. ${L} : {j - i} = {d}$ m."),
             ("Шонг биш, хоорондох зайг тоолоорой.", "Count the gaps, not the lamps."),
             [f"Eq(({j}-{i})*{d}, {L})"], fig=geo_fig(pts, obj, height=110))


KIND = (("арифметик", "arithmetic"), ("геометр", "geometric"), ("аль нь ч биш", "neither"), ("хоёулаа", "both"))


@D.kind("compare", 1, [((1, 2, 3, 4), "area"), ((2, 4, 8, 16), "per"), ((3, 5, 7, 9), "per")])
def _(sd, what):
    v = [x * x for x in sd] if what == "area" else [4 * x for x in sd]
    df = [b - a for a, b in zip(v, v[1:])]
    rt = [Q(b, a) for a, b in zip(v, v[1:])]
    ar, ge = len(set(df)) == 1, len(set(rt)) == 1
    k = 3 if ar and ge else 0 if ar else 1 if ge else 2
    q = ("талбай", "areas") if what == "area" else ("периметр", "perimeters")
    fb = {0: (f"Ялгаврууд нь ${ls(df)}$, тогтмол биш.", f"The differences are ${ls(df)}$, not constant.") if not ar else None, 1: (f"Харьцаанууд нь ${ls(rt)}$, тогтмол биш.", f"The ratios are ${ls(rt)}$, not constant.") if not ge else None,
          2: (f"Ялгавар тогтмол ${df[0]}$ байна.", f"The difference is constant, ${df[0]}$.") if ar else (f"Харьцаа тогтмол ${rt[0]}$ байна.", f"The ratio is constant, ${rt[0]}$."), 3: ("Ялгавар ба харьцаа зэрэг тогтмол биш.", "The differences and the ratios are not both constant.")}
    return P(f"Квадратуудын тал дарааллаараа ${ls(sd)},\\ \\ldots$ см, ижил журмаар үргэлжилнэ. {'Талбайнууд' if what == 'area' else 'Периметрүүд'} нь ямар прогресс үүсгэх вэ? «арифметик», «геометр», «хоёулаа», «аль нь ч биш» гэсэн хариултын нэгийг бичээрэй.",
             f"The sides of some squares are ${ls(sd)},\\ \\ldots$ cm in order, and go on in the same way. What kind of sequence do their {q[1]} form? Answer “arithmetic”, “geometric”, “both” or “neither”.",
             KIND[k], [(KIND[i], "other-kind", fb[i]) for i in range(4) if i != k],
             (f"{'Талбайнууд' if what == 'area' else 'Периметрүүд'} нь ${ls(v)}$. " + ("Ялгаврууд" if k != 1 else "Харьцаанууд") + f" нь ${ls(df if k != 1 else rt)}$" + (f", харьцаанууд нь ${ls(rt)}$. Аль нь ч тогтмол биш." if k == 2 else ", тогтмол."),
              f"The {q[1]} are ${ls(v)}$. The {'differences' if k != 1 else 'ratios'} are ${ls(df if k != 1 else rt)}$" + (f" and the ratios are ${ls(rt)}$. Neither is constant." if k == 2 else ", constant.")),
             (f"Эхлээд {q[0]} бүрийг бодоорой.", f"First work out the {q[1]}."),
             [f"{'Eq' if ar else 'Ne'}({df[0]}, {df[1]})", f"{'Eq' if ge else 'Ne'}({S(rt[0])}, {S(rt[1])})"])


@D.kind("figure", 1, [((9, 6, 4),), ((4, 6, 9),), ((9, 3, 1),)])
def _(h):
    r = Q(h[1], h[0])
    assert Q(h[2], h[1]) == r
    bar = lambda k: [(1 + 3 * k, 0), (3 + 3 * k, 0), (3 + 3 * k, h[k]), (1 + 3 * k, h[k])]
    return P("Зурагт гурван баганын өндөр зүүнээс баруун тийш геометр прогресс үүсгэнэ. Энэ прогрессийн харьцааг хураагдашгүй бутархай эсвэл бүхэл тоогоор бичээрэй.",
             "In the figure the heights of the three bars form a geometric sequence from left to right. Write its common ratio as a fraction in lowest terms or a whole number.",
             n(r), [(n(1 / r), "swap-io", ("Өмнөх гишүүнийг дараагийнхад нь хуваажээ. Дараагийнхыг өмнөхөд нь хуваана.", "A term was divided by the next one. Divide each term by the one before it.")), (n(h[1] - h[0]), "other-kind", ("Энэ нь эхний хоёр өндрийн ялгавар. Харьцааг олохдоо хуваана.", "That is the difference of the first two heights. For a ratio, divide.")), (n(Q(h[2], h[0])), "steps", ("Гурав дахь баганыг эхнийхэд хуваажээ. Энэ нь хоёр алхмын харьцаа.", "The third bar was divided by the first. That is the ratio for two steps."))],
             (f"Өндрүүд нь ${ls(h)}$. ${F(h[1], h[0])} = {F(h[2], h[1])}" + ("" if math.gcd(h[1], h[0]) == 1 == math.gcd(h[2], h[1]) else f" = {rat(r)}") + "$.", f"The heights are ${ls(h)}$. ${F(h[1], h[0])} = {F(h[2], h[1])}" + ("" if math.gcd(h[1], h[0]) == 1 == math.gcd(h[2], h[1]) else f" = {rat(r)}") + "$."),
             ("Багана бүрийг зүүн талынхад нь хуваагаарай.", "Divide each bar by the one on its left."),
             [f"Eq(Rational({h[1]}, {h[0]}), {S(r)})", f"Eq(Rational({h[2]}, {h[1]}), {S(r)})"],
             fig=plane(x=(0, 10), y=(0, 10), regions=[fl(bar(k)) for k in range(3)], paths=[fl([*bar(k), bar(k)[0]]) for k in range(3)]))


@D.kind("reverse", 2, [(4, 3, 2), (-3, 10, 4), (5, -2, 3)])
def _(d, c, k):
    f = lambda t: d * t + c
    g = c + d * k
    assert all(d * m + g == f(m + k) for m in range(1, 20))
    t = lin(d, c, "n") if d > 0 else f"{c} - {-d}n"
    fmt = lambda v: f"$b_n = {lin(d, v, 'n') if d > 0 else ((f'{v} - {-d}n') if v else f'-{-d}n')}$"
    return P(f"$a_n = {t}$ прогрессийн эхний ${k}$ гишүүнийг арилгаад үлдсэнийг $1$-ээс эхлэн шинээр дугаарлав: $b_1 = a_{{{k + 1}}}$, $b_2 = a_{{{k + 2}}}$ гэх мэт. $b_n$ гишүүний томьёог хялбарчилж бичээрэй.",
             f"The first ${k}$ terms of the sequence $a_n = {t}$ are removed, and the rest are numbered again from $1$: $b_1 = a_{{{k + 1}}}$, $b_2 = a_{{{k + 2}}}$ and so on. Write a simplified formula for $b_n$.",
             fmt(g), [(fmt(c + k), "arith", (f"Арилгасан гишүүний тоог шууд нэмжээ. Нэг алхам нь ${d}$.", f"The number of removed terms was added as it is. One step is ${d}$.")), (fmt(c + d * (k + 1)), "steps", (f"$b_1$ нь $a_{{{k + 1}}} = {f(k + 1)}$ байх ёстой.", f"$b_1$ must be $a_{{{k + 1}}} = {f(k + 1)}$.")), (fmt(c - d * k), "arith", ("Дугаарыг эсрэг тийш шилжүүлжээ.", "The numbering was moved the wrong way."))],
             (f"$b_n = a_{{n + {k}}} = " + (f"{d}(n + {k}) {sg(c)}" if d > 0 else f"{c} - {-d}(n + {k})") + f"$, эндээс {fmt(g)}. Шалгавал $b_1 = {f(k + 1)} = a_{{{k + 1}}}$.", f"$b_n = a_{{n + {k}}} = " + (f"{d}(n + {k}) {sg(c)}" if d > 0 else f"{c} - {-d}(n + {k})") + f"$, so {fmt(g)}. Check: $b_1 = {f(k + 1)} = a_{{{k + 1}}}$."),
             (f"$b_n$ нь анхны прогрессийн хэд дүгээр гишүүн бэ? $b_1 = a_{{{k + 1}}}$-ээс эхлээрэй.".replace("$-ээс эхлээрэй", "$ гэдгээс эхлээрэй"), f"Which term of the first sequence is $b_n$? Start from $b_1 = a_{{{k + 1}}}$."),
             [f"Eq({d}*1+({g}), {f(k + 1)})", f"Eq({d}*7+({g}), {d}*{7 + k}+({c}))"])


@D.kind("compare", 2, [(5, 6, (83, 84, 85)), (4, 7, (93, 94, 95)), (50, -8, (-31, -30, -29))])
def _(a, d, L):
    good = [v for v in L if (v - a) % d == 0]
    assert len(good) == 1
    v = good[0]
    k = (v - a) // d
    oth = [w for w in L if w != v]
    sq = [a + i * d for i in range(3)]
    return P(f"${ls(sq)},\\ \\ldots$ арифметик прогрессийн гишүүн болох тоо ${L[0]}$, ${L[1]}$, ${L[2]}$ гурвын дотор яг нэг бий. Тэр тоог бичээрэй.",
             f"Among the three numbers ${L[0]}$, ${L[1]}$, ${L[2]}$ exactly one is a term of the arithmetic sequence ${ls(sq)},\\ \\ldots$. Write that number.",
             n(v), [*[(n(w), "arith", (f"${w} - {a} = {w - a}$ нь ${abs(d)}$-д бүхлээр хуваагдахгүй.".replace(f"${abs(d)}$-д", W(abs(d), "dat")), f"${w} - {a} = {w - a}$ is not a multiple of ${abs(d)}$.")) for w in oth], (n(k + 1), "halfway", ("Энэ нь гишүүний дугаар.", "That is the number of the term.")), ],
             (f"$a_1 = {a}$-ээс хэдэн бүтэн алхам хийхийг шалгана. ${v} - {a} = {v - a}$ ба ${v - a} : {par(d)} = {k}$. Иймд ${v} = a_{{{k + 1}}}$. Бусад хоёр ялгавар ${abs(d)}$-д хуваагдахгүй.".replace(f"$a_1 = {a}$-ээс", "Эхний гишүүнээс").replace(f"${abs(d)}$-д", W(abs(d), "dat")), f"Check how many whole steps lead there from the first term. ${v} - {a} = {v - a}$ and ${v - a} : {par(d)} = {k}$. So ${v} = a_{{{k + 1}}}$. The other two differences are not multiples of ${abs(d)}$."),
             ("Тоо бүрээс эхний гишүүнийг хасаад ялгаварт хуваагдах эсэхийг хараарай.", "Subtract the first term from each number and see whether the result is a multiple of the difference."),
             [f"Eq({a}+{k}*({d}), {v})", *[f"Ne(Mod({w - a}, {abs(d)}), 0)" for w in oth]])


@D.kind("direct", 2, [(3, 2, 1, "3 \\cdot 2^{n + 1}"), (5, 3, -2, "5 \\cdot 3^{n - 2}"), (48, Q(1, 2), 0, "48 \\cdot \\left(\\frac{1}{2}\\right)^n")])
def _(c, r, s, e):
    a1, r = c * Q(r) ** (1 + s), Q(r)
    ex = lambda k: f"{c} \\cdot " + (f"{r}" if r.q == 1 else "\\left(\\frac{1}{2}\\right)") + f"^{{{k}}}"
    return P(f"$a_n = {e}$ геометр прогрессийн эхний гишүүн ба харьцааг $(a_1,\\ r)$ хосоор бичээрэй.", f"Write the first term and the common ratio of the geometric sequence $a_n = {e}$ as the pair $(a_1,\\ r)$.",
             pr(a1, r), [(pr(c, r), "steps", (f"${c}$ нь $n = 1$ үеийн утга биш. Илтгэгчийг $n = 1$ үед бодоорой.", f"${c}$ is not the value at $n = 1$. Work out the exponent for $n = 1$.")), (pr(r, a1), "swap-io", ("Хосын хоёр тооны байрыг сольжээ.", "The two numbers of the pair are swapped.")), (pr(c * r ** (2 + s), r), "steps", ("Энэ нь хоёр дахь гишүүн.", "That is the second term.")), (pr(c * r ** s, r), "steps", ("Энэ нь $n = 0$ үеийн утга. Дугаар $1$-ээс эхэлнэ.", "That is the value at $n = 0$. The numbering starts at $1$."))],
             (f"$a_1 = {ex(1 + s)} = {rat(a1)}$. $n$ нэгээр өсөхөд гишүүн {'$' + rat(r) + '$ дахин өснө' if r > 1 else 'хоёр дахин багасна'} тул $r = {rat(r)}$.", f"$a_1 = {ex(1 + s)} = {rat(a1)}$. When $n$ grows by one, a term {'becomes $' + rat(r) + '$ times as large' if r > 1 else 'is halved'}, so $r = {rat(r)}$."),
             ("$n = 1$ гэж орлуулж эхлээрэй.", "Start by putting $n = 1$."),
             [f"Eq({c}*{S(r)}**({1 + s}), {S(a1)})", f"Eq({c}*{S(r)}**({2 + s}), {S(a1 * r)})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Арифметик прогресс", "Arithmetic sequences"),
         ("$a_n = a_1 + (n - 1)d$: $d$ нь ялгавар, $n - 1$ нь алхмын тоо.", "$a_n = a_1 + (n - 1)d$: $d$ is the difference and $n - 1$ the number of steps."),
         ("Зураг, хүснэгт, өнцөгт нуугдсан арифметик прогрессийг олж ашиглах.", "Find and use an arithmetic sequence hidden in a figure, a table or angles."),
         ("Арифметик прогрессийн $(n,\\ a_n)$ цэгүүд нэг шулуун дээр оршино, налалт нь $d$.", "The points $(n,\\ a_n)$ of an arithmetic sequence lie on one line, and its slope is $d$."))


def _plus(k):
    return [(k, k)] + [c for i in range(1, k + 1) for c in ((k + i, k), (k - i, k), (k, k + i), (k, k - i))]


def _tee(k):
    return [(k, k)] + [c for i in range(1, k + 1) for c in ((k + i, k), (k - i, k), (k, k - i))]


def _ell(k):
    return [(0, 0)] + [c for i in range(1, k + 1) for c in ((i, 0), (0, i))]


@E.kind("figure", 2, [(_plus, 4, 1, 90), (_tee, 3, 1, 75), (_ell, 2, 1, 60)])
def _(sh, d, c, T):
    assert all(len(set(sh(k))) == d * k + c for k in range(1, 30))
    k = max(t for t in range(1, 100) if d * t + c <= T)
    used = d * k + c
    gs, x = [], 0
    for j in (1, 2, 3):
        cells = sh(j)
        gs.append((x, [(a, b - min(q for _, q in cells)) for a, b in cells]))
        x += max(a for a, _ in cells) + 2.2
    return P(f"Зурагт хавтангаар хийсэн эхний гурван дүрсийг үзүүлэв. Дүрсүүд ижил журмаар томорно. ${T}$ хавтан байгаа бөгөөд зөвхөн нэг дүрс хийнэ. Хийж болох хамгийн том дүрсийн дугаарыг олоорой.",
             f"The figure shows the first three shapes made from tiles. The shapes keep growing in the same way. There are ${T}$ tiles, and only one shape is made. Find the number of the largest shape that can be made.",
             n(k), [(n(k + 1), "ends", (f"Энэ дүрсэд ${used + d}$ хавтан хэрэгтэй.", f"That shape needs ${used + d}$ tiles.")), (n(k - 1), "steps", (f"Дараагийн дүрсэд ${used}$ хавтан хэрэгтэй, тэр нь хүрнэ.", f"The next shape needs ${used}$ tiles, and there are enough.")), (n(used), "halfway", ("Энэ нь хэрэглэх хавтангийн тоо. Дүрсийн дугаарыг асуусан.", "That is the number of tiles used. The question asks for the number of the shape.")), (n(T - used), "halfway", ("Энэ нь үлдэх хавтангийн тоо.", "That is the number of tiles left over."))],
             (f"Дүрс бүр өмнөхөөсөө ${d}$ хавтангаар их: ${ls([d * t + c for t in (1, 2, 3)])},\\ \\ldots$, $a_n = {d}n + {c}$. ${d}n + {c} \\le {T}$ тул $n \\le {rat(Q(T - c, d))}$. Хамгийн том бүхэл нь ${k}$, түүнд ${used}$ хавтан орно.", f"Each shape has ${d}$ tiles more than the one before: ${ls([d * t + c for t in (1, 2, 3)])},\\ \\ldots$, $a_n = {d}n + {c}$. From ${d}n + {c} \\le {T}$ we get $n \\le {rat(Q(T - c, d))}$. The largest whole number is ${k}$, and it takes ${used}$ tiles."),
             ("Дараагийн дүрсийг хийхэд хэдэн хавтан нэмэгддэг вэ?", "How many tiles are added to get the next shape?"),
             [f"{d}*{k}+{c} <= {T}", f"{d}*{k + 1}+{c} > {T}"], fig=tiles(gs, height=150))


@E.kind("figure", 2, [(4, 60), (3, 35), (4, 48)])
def _(k, a):
    tot = 180 * (k - 2)
    b = Q(2 * tot, k) - a
    d = (b - a) / (k - 1)
    A_ = [a + i * d for i in range(k)]
    assert sum(A_) == tot and max(A_) < 180 and d > 0
    deg = lambda v: f"${rat(v)}^\\circ$"
    name = ("дөрвөн өнцөгтийн", "a quadrilateral") if k == 4 else ("гурвалжны", "a triangle")
    if k == 4:
        # angles a, a+d, a+2d, a+3d in order: neighbours a and a+3d add to 180, so two sides are parallel
        th, ph = math.radians(a), math.radians(180 - float(A_[1]))
        h = 2.4
        pts = {"P0": (0, 0), "P1": (6, 0), "P2": (6 + h / math.tan(ph), h), "P3": (h / math.tan(th), h)}
        seq = ["P0", "P1", "P2", "P3"]
        v = [math.degrees(math.acos(sum(p * q for p, q in zip(*w)) / math.dist((0, 0), w[0]) / math.dist((0, 0), w[1]))) for w in
             [[(pts[seq[(i + s) % 4]][0] - pts[seq[i]][0], pts[seq[(i + s) % 4]][1] - pts[seq[i]][1]) for s in (1, 3)] for i in range(4)]]
        assert all(abs(x - float(y)) < 0.01 for x, y in zip(v, A_)), (v, A_)
    else:
        h = 2.6
        pts = {"P0": (0, 0), "P1": (h / math.tan(math.radians(a)) + h / math.tan(math.radians(float(A_[1]))), 0), "P2": (h / math.tan(math.radians(a)), h)}
        seq = ["P0", "P1", "P2"]
    fig = geo_fig(pts, [*[seg(p, q) for p, q in zip(seq, seq[1:] + seq[:1])], ang("P0", "P1", seq[-1], f"{a}°")], height=150)
    return P(f"Зурагт {name[0]} хамгийн бага өнцгийг тэмдэглэв. Өнцгүүдийг багаас их рүү бичвэл арифметик прогресс үүснэ. Хамгийн их өнцгийг олоорой.",
             f"The figure shows {name[1]} with its smallest angle marked. Written from the smallest to the largest, its angles form an arithmetic sequence. Find the largest angle.",
             deg(b), [(deg(180 - a) if deg(180 - a) != deg(b) else deg(a + 2 * d), "arith" if k == 3 else "steps", ("Энэ нь үлдсэн хоёр өнцгийн нийлбэр.", "That is the sum of the other two angles.") if k == 3 else ("Энэ нь гурав дахь өнцөг. Дахиад нэг алхам бий.", "That is the third angle. There is one more step.")), (deg(a + d), "halfway", ("Энэ нь хоёр дахь өнцөг.", "That is the second angle.")), (deg(b + d), "steps", (f"Нэг алхам илүү хийжээ. {k} өнцгийн хооронд {k - 1} алхам бий.".replace(f"{k} ", f"${k}$ ").replace(f"{k - 1} алхам", f"${k - 1}$ алхам"), f"One step too many. Between ${k}$ angles there are ${k - 1}$ steps.")), (deg(tot - a), "halfway", ("Энэ нь бусад өнцгийн нийлбэр.", "That is the sum of all the other angles."))],
             (f"Нийлбэр нь ${tot}^\\circ$. ${a} + ({a} + d) + " + ("" if k == 3 else f"({a} + 2d) + ") + f"({a} + {k - 1}d) = {tot}$ тул ${k * (k - 1) // 2}d = {tot - k * a}$, $d = {rat(d)}$. Хамгийн их нь ${a} + {k - 1} \\cdot {rat(d)} = {rat(b)}$, өөрөөр хэлбэл {deg(b)}.",
              f"The angles add to ${tot}^\\circ$. From ${a} + ({a} + d) + " + ("" if k == 3 else f"({a} + 2d) + ") + f"({a} + {k - 1}d) = {tot}$ we get ${k * (k - 1) // 2}d = {tot - k * a}$ and $d = {rat(d)}$. The largest is ${a} + {k - 1} \\cdot {rat(d)} = {rat(b)}$, that is {deg(b)}."),
             ("Ялгаврыг $d$ гээд өнцгүүдийг бичиж, нийлбэрийг нь ашиглаарай.", "Call the difference $d$, write the angles with it and use their sum."),
             [f"Eq({'+'.join(S(x) for x in A_)}, {tot})", f"Eq({a}+{k - 1}*{S(d)}, {S(b)})"], fig=fig)


@E.kind("reverse", 2, [(5, 4, 3), (2, 3, 4), (40, -2, 5)])
def _(a, d, k):
    f = lambda t: a + (t - 1) * d
    D_, c = k * d, a - d
    assert all(D_ * t + c == f(k * t) for t in range(1, 15))
    fm = lambda m, q: f"$b_n = {lin(m, q, 'n') if m > 0 else f'{q} - {-m}n'}$"
    sq = [f(t) for t in (1, 2, 3, 4)]
    return P(f"${ls(sq)},\\ \\ldots$ арифметик прогрессоос {od(k)}, {od(2 * k)}, {od(3 * k)} гэх мэтээр ${k}$ тутмын нэг гишүүнийг авч $b_1$, $b_2$, $b_3$, $\\ldots$ гэж дугаарлав. $b_n$ гишүүний томьёог хялбарчилж бичээрэй.",
             f"From the arithmetic sequence ${ls(sq)},\\ \\ldots$ we take terms number ${k}$, ${2 * k}$, ${3 * k}$ and so on, one of every ${k}$, and call them $b_1$, $b_2$, $b_3$, $\\ldots$. Write a simplified formula for $b_n$.",
             fm(D_, c), [(fm(D_, a - D_), "steps", (f"Ялгавар зөв боловч $b_1$ нь $a_1$ биш, $a_{{{k}}} = {f(k)}$.", f"The difference is right, but $b_1$ is $a_{{{k}}} = {f(k)}$, not $a_1$.")), (fm(d, c), "halfway", ("Энэ нь анхны прогрессийн томьёо.", "That is the formula of the first sequence.")), (fm(d, f(k) - d), "arith", (f"$b_1$ зөв боловч ялгавар нь ${k}$ алхамтай тэнцүү.", f"$b_1$ is right, but the difference is ${k}$ steps long.")), (fm(D_, f(k)), "steps", (f"$b_1 = a_{{{k}}} = {f(k)}$ байх ёстой. $n = 1$ гэж шалгаарай.", f"$b_1$ must be $a_{{{k}}} = {f(k)}$. Check with $n = 1$."))],
             (f"$b_1 = a_{{{k}}} = {f(k)}$, ялгавар нь ${k} \\cdot {par(d)} = {D_}$. $b_n = {f(k)} + (n - 1) \\cdot {par(D_)}$ тул {fm(D_, c)}.", f"$b_1 = a_{{{k}}} = {f(k)}$ and the difference is ${k} \\cdot {par(d)} = {D_}$. $b_n = {f(k)} + (n - 1) \\cdot {par(D_)}$, so {fm(D_, c)}."),
             ("$b_1$ ба $b_2$-ыг эхлээд бодоорой.", "Work out $b_1$ and $b_2$ first."),
             [f"Eq({D_}+({c}), {a}+{k - 1}*({d}))", f"Eq({D_}*5+({c}), {a}+{5 * k - 1}*({d}))"])


@E.kind("figure", 3, [(215, 5, 25, 4), (330, 6, 20, 5), (280, 4, 40, 3)])
def _(wall, m, w, k):
    g = Q(wall - m * w, m + 1)
    x = g + (k - 1) * (w + g)
    edges, pos = [], Q(0)
    for _i in range(m):
        pos += g
        edges.append(pos)
        pos += w
    assert edges[k - 1] == x and pos + g == wall and g > 0
    s = 8 / wall
    pts = {"a": (0, 0), "b": (8, 0), "c": (8, 2.2), "d": (0, 2.2), "e": (0, 2.5), "f": (8, 2.5)}
    obj = [polygon("a", "b", "c", "d"), seg("e", "f", f"{wall}")]
    for i, e in enumerate(edges):
        X, Y_ = float(e) * s, float(e + w) * s
        pts |= {f"q{i}a": (X, 0.7), f"q{i}b": (Y_, 0.7), f"q{i}c": (Y_, 1.5), f"q{i}d": (X, 1.5)}
        obj.append(polygon(f"q{i}a", f"q{i}b", f"q{i}c", f"q{i}d", fill=True))
    pts["w0"] = ((float(edges[0]) + w / 2) * s, 0.42)
    obj.append(note("w0", w))
    cm = lambda v: u(rat(v), "см", "cm")
    g2, g3 = Q(wall - m * w, m), Q(wall - m * w, m - 1)
    return P(f"Зурагт ${wall}$ см өргөн ханан дээр ${w}$ см өргөнтэй ${m}$ ижил зургийг өлгөжээ. Зургуудын хоорондох болон хоёр захын зай бүгд тэнцүү. Зүүнээс {od(k)} зургийн зүүн ирмэг хананы зүүн захаас хэдэн сантиметр зайтай вэ?",
             f"The figure shows a wall ${wall}$ cm wide with ${m}$ equal pictures, each ${w}$ cm wide. The gaps between the pictures and at both ends are all equal. How many centimetres is the left edge of picture number ${k}$ from the left end of the wall?",
             cm(x), [(cm(x + w), "steps", (f"Энэ нь {od(k)} зургийн баруун ирмэг.", f"That is the right edge of picture ${k}$.")), (cm(x - g), "steps", ("Хананы захын зайг орхижээ.", "The gap at the end of the wall was left out.")), (cm(x - w), "steps", ("Нэг зургийн өргөн дутуу байна.", "One picture width is missing.")), (cm(g), "halfway", ("Энэ нь нэг зай.", "That is one gap.")), (cm(g3 * (k - 1) + w * (k - 1)), "count-off", (f"${m}$ зураг ${m + 1}$ зай үүсгэнэ, хоёр захынхыг оруулаад.", f"With ${m}$ pictures there are ${m + 1}$ gaps, the two ends included."))],
             (f"${m}$ зурагтай үед ${m + 1}$ зай бий: $({wall} - {m} \\cdot {w}) : {m + 1} = {rat(g)}$ см. Зүүн ирмэгүүд арифметик прогресс үүсгэнэ: $a_1 = {rat(g)}$, $d = {w} + {rat(g)} = {rat(w + g)}$. $a_{{{k}}} = {rat(g)} + {k - 1} \\cdot {rat(w + g)} = {rat(x)}$ см.", f"With ${m}$ pictures there are ${m + 1}$ gaps: $({wall} - {m} \\cdot {w}) : {m + 1} = {rat(g)}$ cm. The left edges form an arithmetic sequence with $a_1 = {rat(g)}$ and $d = {w} + {rat(g)} = {rat(w + g)}$. $a_{{{k}}} = {rat(g)} + {k - 1} \\cdot {rat(w + g)} = {rat(x)}$ cm."),
             ("Эхлээд нэг зайг олоорой. Зай хэд байна вэ?", "First find one gap. How many gaps are there?"),
             [f"Eq({m}*{w}+{m + 1}*{S(g)}, {wall})", f"Eq({S(g)}+{k - 1}*({w}+{S(g)}), {S(x)})"], fig=geo_fig(pts, obj, height=130))


@E.kind("open", 3, [(3, 45), (5, 65), (7, 43)])
def _(a, v):
    D_ = v - a
    dv = [t for t in range(1, D_ + 1) if D_ % t == 0]
    # second way: build each sequence and look for v
    assert dv == [t for t in range(1, 100) if v in range(a, v + 1, t)]
    k = len(dv)
    return P(f"Арифметик прогрессийн эхний гишүүн ${a}$, ялгавар $d$ нь натурал тоо. ${v}$ энэ прогрессийн гишүүн бол $d$ хэдэн өөр утга авч болох вэ?",
             f"An arithmetic sequence has first term ${a}$, and its difference $d$ is a natural number. If ${v}$ is a term of the sequence, how many different values can $d$ have?",
             n(k), [(n(k - 1), "count-off", (f"$d = {D_}$ бас болно: тэр үед ${v}$ нь хоёр дахь гишүүн.", f"$d = {D_}$ works too: then ${v}$ is the second term.")), (n(k - 2), "count-off", (f"$d = 1$ ба $d = {D_}$ хоёул болно.", f"Both $d = 1$ and $d = {D_}$ work.")), (n(D_), "halfway", ("Энэ нь хоёр гишүүний ялгаа. Хэдэн тоонд хуваагдахыг тоолоорой.", "That is the gap between the two terms. Count how many numbers divide it.")), (n(len([t for t in range(1, v + 1) if v % t == 0])), "arith", (f"${v}$-ийн биш, ${v} - {a}$ ялгаврын хуваагчийг тоолно.".replace(f"${v}$-ийн", W(v, "gen")), f"Count the divisors of the difference ${v} - {a}$, not of ${v}$."))],
             (f"${v} = {a} + (n - 1)d$ тул $(n - 1)d = {D_}$. $d$ нь {W(D_, 'gen')} хуваагч: ${ls(dv)}$. Нийт ${k}$.", f"From ${v} = {a} + (n - 1)d$ we get $(n - 1)d = {D_}$. So $d$ is a divisor of ${D_}$: ${ls(dv)}$. That makes ${k}$."),
             (f"{W(a, 'abl')} ${v}$ хүртэл бүтэн алхмаар хүрэх ёстой.", f"Whole steps must lead from ${a}$ to ${v}$."),
             [f"Eq(divisor_count({D_}), {k})"])


@E.kind("multi-step", 2, [(-5, 6, 19), (30, 8, -2), (7, 5, 22)])
def _(c, k, v):
    d = Q(v - c, k)
    assert d.q == 1
    a = c + d
    return P(f"Арифметик прогрессийн $(n,\\ a_n)$ цэгүүдийг дайруулж шулуун татав. Шулуун $y$ тэнхлэгийг $y = {c}$ үед огтолно, $a_{{{k}}} = {v}$. $a_1$-ийг олоорой.",
             f"A line is drawn through the points $(n,\\ a_n)$ of an arithmetic sequence. The line meets the $y$-axis at $y = {c}$, and $a_{{{k}}} = {v}$. Find $a_1$.",
             n(a), [(n(c), "steps", ("Энэ нь $n = 0$ үеийн өндөр. Прогресс $n = 1$-ээс эхэлнэ.", "That is the height at $n = 0$. The sequence starts at $n = 1$.")), (n(d), "halfway", ("Энэ нь ялгавар.", "That is the difference.")), (n(c - d), "arith", ("Нэг алхмыг эсрэг тийш хийжээ.", "The step was made the wrong way.")), (n(v - k * d + 2 * d), "steps", ("Энэ нь $a_2$.", "That is $a_2$."))],
             (f"$n$ нь $0$-ээс ${k}$ хүрэхэд ${k}$ алхам хийнэ: $d = {F(f'{v} - {par(c)}', k)} = {d}$. $a_1 = {c} {sg(d)} = {a}$.", f"From $0$ to ${k}$ the number $n$ makes ${k}$ steps: $d = {F(f'{v} - {par(c)}', k)} = {d}$. $a_1 = {c} {sg(d)} = {a}$."),
             ("$y$ тэнхлэг дээр $n$ хэдтэй тэнцүү вэ?", "What is $n$ on the $y$-axis?"),
             [f"Eq({a}+{k - 1}*({d}), {v})", f"Eq({a}-({d}), {c})"])


@E.kind("figure", 3, [(1, 7, 11, 11), (10, 4, 2, 8), (3, 13, -5, 9)])
def _(tl, tr, bl, mid):
    a, b, c = Q(tl + tr, 2), Q(tl + bl, 2), mid
    bm, rm = 2 * c - a, 2 * c - b
    br = 2 * bm - bl
    assert br == 2 * rm - tr == 4 * mid - tl - tr - bl
    t = f"\n\n| ${tl}$ |  | ${tr}$ |\n| --- | --- | --- |\n|  | ${mid}$ |  |\n| ${bl}$ |  | ? |\n\n"
    return P(f"Хүснэгтийн мөр бүр зүүнээс баруун тийш, багана бүр дээрээс доош арифметик прогресс үүсгэнэ.{t}«?» нүдэнд байх тоог олоорой.",
             f"In the table every row from left to right and every column from top to bottom is an arithmetic sequence.{t}Find the number in the cell “?”.",
             n(br), [(n(tr + bl - tl), "arith", ("Мөр бүрийн ялгаврыг ижил гэж үзжээ. Голын тоог ашиглаж шалгаарай.", "This takes the same difference in every row. Check it with the number in the middle.")), (n(2 * mid - tl), "arith", ("Диагональ арифметик прогресс байх албагүй. Мөр, баганаар яваарай.", "A diagonal need not be an arithmetic sequence. Go along rows and columns.")), (n(bm), "halfway", ("Энэ нь доод мөрийн дунд тоо.", "That is the middle number of the bottom row.")), (n(rm), "halfway", ("Энэ нь баруун баганын дунд тоо.", "That is the middle number of the right column."))],
             (f"Дээд мөрийн дунд тоо $({tl} + {par(tr)}) : 2 = {rat(a)}$. Дунд багана ${rat(a)},\\ {mid},\\ {rat(bm)}$ болно. Доод мөр ${bl},\\ {rat(bm)},\\ {rat(br)}$.", f"The middle of the top row is $({tl} + {par(tr)}) : 2 = {rat(a)}$. The middle column is ${rat(a)},\\ {mid},\\ {rat(bm)}$. The bottom row is ${bl},\\ {rat(bm)},\\ {rat(br)}$."),
             ("Арифметик прогрессийн дунд гишүүн хоёр захынхаа дундажтай тэнцүү.", "In an arithmetic sequence the middle term is the mean of the two beside it."),
             [f"Eq({S(a)}+{S(bm)}, 2*{mid})", f"Eq({bl}+{S(br)}, 2*{S(bm)})", f"Eq({tr}+{S(br)}, 2*{S(rm)})"])


# ---------------------------------------------------------------- F
G_ = Part("F", 2, ("Геометр прогресс", "Geometric sequences"),
          ("$a_n = a_1 \\cdot r^{n-1}$: $r$ нь харьцаа, өөрөөр хэлбэл алхам бүрд үржүүлэх тоо.", "$a_n = a_1 \\cdot r^{n-1}$: $r$ is the common ratio, the number you multiply by at each step."),
          ("Геометр прогрессийн харьцаа ба гишүүнийг дүрс, эрэмбэ, хуваагдлаас олох.", "Find ratios and terms of geometric sequences from shapes, order and divisibility."),
          ("Дараагийн гишүүнийг өмнөхөд нь хуваахад үргэлж $r$ гарна. $r$ сөрөг бол тэмдэг ээлжилнэ.", "Dividing a term by the one before always gives $r$. When $r$ is negative the signs alternate."))


def _tri(p, q, r, k, out):
    if k == 0:
        return out.append((p, q, r))
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    a, b, c = m(p, q), m(q, r), m(r, p)
    for t in ((p, a, c), (a, q, b), (c, b, r), (a, b, c)):
        _tri(*t, k - 1, out)


@G_.kind("figure", 2, [(24, 64), (80, 256), (48, 1024)])
def _(s, N):
    k = 0
    while 4 ** k < N:
        k += 1
    assert 4 ** k == N
    x = Q(s, 2 ** k)
    pts, obj = {}, []
    for g in range(3):
        L = []
        ox = g * 4.8
        _tri((ox, 0), (ox + 4, 0), (ox + 2, 2 * 3 ** .5), g, L)
        assert len(L) == 4 ** g
        for i, t in enumerate(L):
            for j, p in enumerate(t):
                pts[f"t{g}_{i}_{j}"] = p
            obj.append(polygon(*[f"t{g}_{i}_{j}" for j in range(3)]))
    cm = lambda v: u(rat(v), "см", "cm")
    return P(f"Талдаа ${s}$ см зөв гурвалжныг ижил дөрвөн жижиг зөв гурвалжинд хуваана. Алхам бүрд бүх гурвалжныг дахин ингэж хуваана. Зурагт анхны дүрс ба эхний хоёр алхмыг үзүүлэв. ${N}$ гурвалжин болоход нэг жижиг гурвалжны тал хэдэн сантиметр байх вэ?",
             f"An equilateral triangle with side ${s}$ cm is cut into four equal small equilateral triangles. At every step all the triangles are cut again in this way. The figure shows the start and the first two steps. When there are ${N}$ triangles, how many centimetres is the side of one small triangle?",
             cm(x), [(cm(Q(s, N)), "arith", ("Талыг гурвалжны тоонд хуваажээ. Алхам бүрд тал $2$ дахин л багасна.", "The side was divided by the number of triangles. At each step the side is only halved.")), (cm(Q(s, 2 ** (k + 1))), "steps", ("Нэг алхам илүү хийжээ.", "That is one step too many.")), (cm(Q(s, 2 ** (k - 1))), "steps", ("Нэг алхам дутуу байна. Анхны дүрс нэг гурвалжинтай.", "That is one step too few. The first figure is one triangle.")), (cm(k), "halfway", ("Энэ нь алхмын тоо.", "That is the number of steps."))],
             (f"Гурвалжны тоо алхам бүрд $4$ дахин өснө: ${N} = 4^{{{k}}}$, өөрөөр хэлбэл ${k}$ алхам. Тал алхам бүрд $2$ дахин багасна: ${s} : 2^{{{k}}} = {rat(x)}$ см.", f"The number of triangles becomes $4$ times as large at each step: ${N} = 4^{{{k}}}$, so there are ${k}$ steps. The side is halved at each step: ${s} : 2^{{{k}}} = {rat(x)}$ cm."),
             ("Эхлээд хэдэн алхам хийснийг гурвалжны тооноос олоорой.", "First find the number of steps from the number of triangles."),
             [f"Eq(4**{k}, {N})", f"Eq({s}/Integer(2)**{k}, {S(x)})"], fig=geo_fig(pts, obj, height=120))


@G_.kind("multi-step", 3, [(3, 2, 7, 2), (4, 3, 8, 2), (5, 4, 9, 3)])
def _(i, v, j, r):
    w = v * r ** (j - i)
    s = math.isqrt(v * w)
    k = i + (j - i) // 2
    assert s * s == v * w and v * r ** (k - i) == s
    a = lambda t: f"$a_{{{t}}}$"
    return P(f"Эерэг гишүүдтэй, өсөх геометр прогрессийн $a_{{{i}}} = {v}$, $a_{{{j}}} = {w}$. Талууд нь $a_{{{i}}}$ см ба $a_{{{j}}}$ см байх тэгш өнцөгт нэг квадраттай ижил талбайтай. Квадратын талын урт энэ прогрессийн хэд дүгээр гишүүнтэй тэнцүү вэ? Дугаарыг бичээрэй.",
             f"In an increasing geometric sequence with positive terms $a_{{{i}}} = {v}$ and $a_{{{j}}} = {w}$. A rectangle with sides $a_{{{i}}}$ cm and $a_{{{j}}}$ cm has the same area as a square. The side of the square is equal to one of the terms of this sequence. Write the number of that term.",
             n(k), [(n(s), "halfway", ("Энэ нь квадратын талын урт. Гишүүний дугаарыг асуусан.", "That is the side of the square. The question asks for the number of the term.")), (n(k - i), "steps", (f"Энэ нь {a(i)}-аас хийсэн алхмын тоо.".replace("$-аас", "$ гишүүнээс"), f"That is the number of steps from {a(i)}.")), (n(k + 1), "steps", ("Нэг алхам илүү тоолжээ.", "One step too many was counted.")), (n(i + j), "arith", ("Дугааруудыг нэмжээ. Талын уртыг бодож, прогрессоос хайгаарай.", "The numbers of the terms were added. Work out the side and look for it in the sequence."))],
             (f"Талбай ${v} \\cdot {w} = {v * w}$ см², квадратын тал ${s}$ см. ${w} : {v} = {r}^{{{j - i}}}$ тул $r = {r}$. Гишүүд " + "$" + "$, $".join(f"a_{{{t}}} = {v * r ** (t - i)}" for t in range(i, k + 1)) + f"$. Дугаар нь ${k}$.", f"The area is ${v} \\cdot {w} = {v * w}$ cm², so the side is ${s}$ cm. ${w} : {v} = {r}^{{{j - i}}}$, so $r = {r}$. The terms are " + "$" + "$, $".join(f"a_{{{t}}} = {v * r ** (t - i)}" for t in range(i, k + 1)) + f"$. The number of the term is ${k}$."),
             ("Квадратын тал ба прогрессийн харьцааг тус тусад нь олоорой.", "Find the side of the square and the ratio of the sequence separately."),
             [f"Eq({v}*{w}, {s}**2)", f"Eq({v}*{r}**{k - i}, {s})", f"Eq({v}*{r}**{j - i}, {w})"])


@G_.kind("reverse", 3, [(3, -2), (1, -3), (64, Q(-1, 2))])
def _(a, r):
    T = [a * Q(r) ** i for i in range(5)]
    so = sorted(T)
    # second way: try every order that starts with a
    ok = {q[1] / q[0] for q in permutations(T) if q[0] == a and len({y / x for x, y in zip(q, q[1:])}) == 1}
    assert ok == {Q(r)} and so != T
    return P(f"Геометр прогрессийн эхний таван гишүүнийг багаас их рүү эрэмбэлж бичвэл ${ls(so)}$ болно. Прогрессийн $a_1 = {a}$. Харьцаа $r$-ийг олоорой.",
             f"Written from the smallest to the largest, the first five terms of a geometric sequence are ${ls(so)}$. Its first term is $a_1 = {a}$. Find the common ratio $r$.",
             f"$r = {rat(r)}$", [(f"$r = {rat(-Q(r))}$", "sign", ("Тэмдэг ээлжилж байгаа тул харьцаа сөрөг.", "The signs alternate, so the ratio is negative.")), (f"$r = {rat(1 / Q(r))}$", "swap-io", ("Дарааллыг эсрэг талаас нь уншжээ. $a_1$-ийг шалгаарай.", "The sequence was read backwards. Check $a_1$.")), (f"$r = {rat(so[1] / so[0])}$", "order", ("Эрэмбэлсэн жагсаалтын зэргэлдээ хоёр тоог хуваажээ. Тэдгээр прогрессийн зэргэлдээ гишүүд биш.", "Two neighbours in the ordered list were divided. They are not neighbours in the sequence.")), (f"$r = {rat(-1 / Q(r))}$", "swap-io", ("Дараалал ба тэмдэг хоёул буруу байна.", "Both the direction and the sign are wrong."))],
             (f"Гишүүдийг абсолют утгаар нь {'өсөхөөр' if abs(r) > 1 else 'буурахаар'} бичвэл ${ls(T)}$. Дараагийнхыг өмнөхөд нь хуваахад үргэлж ${rat(r)}$ гарна.", f"Put the terms in order of {'growing' if abs(r) > 1 else 'falling'} absolute value: ${ls(T)}$. Dividing each term by the one before always gives ${rat(r)}$."),
             ("Гишүүдийн тэмдгийг орхиод абсолют утгыг нь хараарай.", "Look at the absolute values and leave the signs aside at first."),
             [f"Eq({a}*({S(r)})**{i}, {S(t)})" for i, t in enumerate(T)])


@G_.kind("figure", 2, [((2, 3), (16, Q(1, 2))), ((16, Q(1, 2)), (4, Q(3, 2))), ((18, Q(1, 3)), (3, 2))])
def _(w, h):
    wd, ht = ([Q(a) * Q(q) ** i for i in range(3)] for a, q in (w, h))
    ar = [a * b for a, b in zip(wd, ht)]
    r = Q(w[1]) * Q(h[1])
    assert all(x.q == 1 for x in wd + ht) and ar[1] / ar[0] == ar[2] / ar[1] == r != 1
    pts, obj, x = {}, [], 0
    top, tot = float(max(ht)), float(sum(wd))
    for i in range(3):
        a, b = float(wd[i]), float(ht[i])
        pts |= {f"r{i}a": (x, 0), f"r{i}b": (x + a, 0), f"r{i}c": (x + a, b), f"r{i}d": (x, b), f"w{i}": (x + a / 2, -top * 0.11 - 0.4), f"h{i}": (x - 0.055 * (tot + top * 0.7) - 0.3, b / 2)}
        obj += [polygon(f"r{i}a", f"r{i}b", f"r{i}c", f"r{i}d", fill=True), note(f"w{i}", int(wd[i])), note(f"h{i}", int(ht[i]))]
        x += a + 0.16 * (tot + top * 0.4) + 1
    return P("Зурагт эхний гурван тэгш өнцөгтийн өргөн, өндрийг сантиметрээр бичив. Өргөн нь нэг геометр прогресс, өндөр нь өөр нэг геометр прогресс үүсгэж цааш үргэлжилнэ. Талбайнууд нь мөн геометр прогресс үүсгэнэ. Талбайн прогрессийн харьцааг хураагдашгүй бутархайгаар бичээрэй.",
             "The widths and heights of the first three rectangles are given in centimetres in the figure. The widths go on as one geometric sequence and the heights as another. The areas form a geometric sequence too. Write the common ratio of the areas as a fraction in lowest terms.",
             n(r), [(n(Q(w[1]) + Q(h[1])), "arith", ("Хоёр харьцааг нэмжээ. Талбай нь өргөн, өндрийн үржвэр.", "The two ratios were added. The area is the width times the height.")), (n(1 / r), "swap-io", ("Өмнөх талбайг дараагийнхад нь хуваажээ. Дараагийнхыг өмнөхөд нь хуваана.", "An area was divided by the next one. Divide each area by the one before it.")), (n(r * r), "steps", ("Энэ нь хоёр алхмын харьцаа: гурав дахь талбайг эхнийхэд нь хуваажээ.", "That is the ratio for two steps: the third area was divided by the first."))],
             (f"Талбайнууд ${ls(ar)}$ см². ${F(ar[1], ar[0])} = {F(ar[2], ar[1])} = {rat(r)}$. Алхам бүрд өргөний харьцаа ${rat(w[1])}$, өндрийн харьцаа ${rat(h[1])}$ тул талбайн харьцаа ${rat(w[1])} \\cdot {rat(h[1])} = {rat(r)}$.",
              f"The areas are ${ls(ar)}$ cm². ${F(ar[1], ar[0])} = {F(ar[2], ar[1])} = {rat(r)}$. The width is multiplied by ${rat(w[1])}$ and the height by ${rat(h[1])}$, so the ratio of the areas is ${rat(w[1])} \\cdot {rat(h[1])} = {rat(r)}$."),
             ("Нэг алхамд өргөн, өндөр тус бүр хэдээр үрждэг вэ?", "By what number is the width multiplied in one step, and by what number the height?"),
             [f"Eq({S(ar[1])}/{S(ar[0])}, {S(r)})", f"Eq({S(ar[2])}/{S(ar[1])}, {S(r)})"], fig=geo_fig(pts, obj, height=190))


@G_.kind("multi-step", 2, [(96, Q(1, 2)), (162, Q(2, 3)), (500, Q(3, 5))])
def _(a, r):
    T = [Q(a)]
    while T[-1].q == 1:
        T.append(T[-1] * r)
    k = len(T) - 1
    e, m = 0, a
    while m % r.q == 0:
        m, e = m // r.q, e + 1
    assert k == e + 1
    return P(f"Геометр прогрессийн $a_1 = {a}$, $r = {rat(r)}$. Энэ прогресс нийт хэдэн бүхэл тоон гишүүнтэй вэ?", f"In a geometric sequence $a_1 = {a}$ and $r = {rat(r)}$. How many terms of this sequence are whole numbers?",
             n(k), [(n(k - 1), "steps", ("Энэ нь алхмын тоо. Эхний гишүүнийг бас тоолоорой.", "That is the number of steps. Count the first term too.")), (n(k + 1), "count-off", (f"Дараагийн гишүүн ${rat(T[-1])}$, бүхэл биш.", f"The next term is ${rat(T[-1])}$, which is not a whole number.")), (n(T[-2]), "halfway", ("Энэ нь сүүлийн бүхэл гишүүн. Хэдэн гишүүн байгааг асуусан.", "That is the last whole term. The question asks how many there are."))],
             (f"Гишүүд нь ${ls(T[:-1])},\\ {rat(T[-1])},\\ \\ldots$. ${rat(T[-2])}$ нь {W(r.q, 'dat')} хуваагдахгүй. Хуваарь дараагийн алхам бүрд өсөх тул цааш бүхэл гишүүн гарахгүй. Нийт ${k}$.", f"The terms are ${ls(T[:-1])},\\ {rat(T[-1])},\\ \\ldots$. Since ${rat(T[-2])}$ is not divisible by ${r.q}$, the next term is a fraction, and its denominator only grows from then on. So there are ${k}$."),
             (f"Алхам бүрд {W(r.q, 'dat')} хуваана. Хэдэн удаа бүхлээр хуваагдах вэ?", f"Each step divides by ${r.q}$. How many times does it divide exactly?"),
             [f"Eq(denom({a}*{S(r)}**{k - 1}), 1)", f"Ne(denom({a}*{S(r)}**{k}), 1)"])


@G_.kind("explain", 2, [0, 1, 2])
def _(i):
    if i == 0:
        return asn("Арифметик прогрессийн гишүүн бүрийг $3$-аар үржүүлэхэд арифметик прогресс гарна.", "Every term of an arithmetic sequence is multiplied by $3$. The result is an arithmetic sequence.", 0,
                   ("Зэргэлдээ гишүүдийн ялгавар $d$ байсан бол $3d$ болно. Энэ нь бас тогтмол.", "If neighbouring terms differed by $d$, they now differ by $3d$. That is constant too."), ("Анхны ялгаврыг $d$ гээд шинэ ялгаврыг бичээрэй.", "Call the first difference $d$ and write the new difference with it."),
                   [("Ялгавар бүр $3$ дахин өснө, бүгд ижил хэвээр. Үгүй болох жишээ байхгүй.", "Every difference becomes $3$ times as large, and they stay equal. There is no case where it fails."), ("$1,\\ 2,\\ 3$-ыг үржүүлж үзээрэй: $3,\\ 6,\\ 9$.", "Try $1,\\ 2,\\ 3$: it becomes $3,\\ 6,\\ 9$.")])
    if i == 1:
        for a, k in product(range(1, 30), (Q(3, 2), 2, 3, Q(5, 4), 7)):
            assert (a * k + 5) ** 2 != (a + 5) * (a * k * k + 5)
        return asn("Эерэг гишүүдтэй, $r > 1$ харьцаатай геометр прогрессийн гишүүн бүр дээр $5$-ыг нэмэхэд геометр прогресс гарна.", "A geometric sequence has positive terms and a ratio $r > 1$. When $5$ is added to every term, the result is a geometric sequence.", 2,
                   ("Геометр прогрессийн зэргэлдээ гишүүдийн ялгаврууд мөн $r$ дахин өснө: $ar - a$, дараа нь $r(ar - a)$. $5$-ыг нэмэхэд эдгээр ялгавар өөрчлөгдөхгүй. Тиймээс шинэ дараалал геометр байвал түүний харьцаа мөн $r$ байх ёстой: $ar + 5 = r(a + 5)$. Эндээс $5 = 5r$, $r = 1$ гарч, $r > 1$ нөхцөлтэй зөрчилдөнө.", "In a geometric sequence the differences of neighbouring terms also grow $r$ times: $ar - a$, then $r(ar - a)$. Adding $5$ does not change these differences. So if the new sequence were geometric, its ratio would be $r$ too: $ar + 5 = r(a + 5)$. This gives $5 = 5r$, $r = 1$, against $r > 1$."), ("$1,\\ 3,\\ 9$ прогрессоос эхэлж, шинэ харьцаануудыг жишээрэй.", "Start with $1,\\ 3,\\ 9$ and compare the new ratios."),
                   [("$1,\\ 3,\\ 9$ нь $6,\\ 8,\\ 14$ болно. Харьцаа нь тогтмол биш.", "$1,\\ 3,\\ 9$ becomes $6,\\ 8,\\ 14$. The ratio is not constant."), ("Биелэх жишээ хайгаад үзээрэй. Том гишүүнд $5$-ыг нэмэхэд харьцаа бага, жижиг гишүүнд их өөрчлөгдөнө.", "Look for a case that works. Adding $5$ changes the ratio little for large terms and much for small ones.")])
    return asn("Арифметик прогрессийн гишүүн бүрийг квадрат зэрэгт дэвшүүлэхэд арифметик прогресс гарна.", "Every term of an arithmetic sequence is squared. The result is an arithmetic sequence.", 1,
               ("$1,\\ 2,\\ 3$ нь $1,\\ 4,\\ 9$ болж, ялгавар нь $3$ ба $5$ тул болохгүй. Харин $d = 0$ үед, жишээлбэл $4,\\ 4,\\ 4$, квадратууд нь $16,\\ 16,\\ 16$ тул болно.", "$1,\\ 2,\\ 3$ becomes $1,\\ 4,\\ 9$ with differences $3$ and $5$, so it fails. But when $d = 0$, as in $4,\\ 4,\\ 4$, the squares $16,\\ 16,\\ 16$ work."), ("Өөр өөр ялгавартай прогрессууд авч үзээрэй.", "Try sequences with different values of the difference."),
               [("$1,\\ 2,\\ 3$ прогрессийг шалгаарай.", "Test the sequence $1,\\ 2,\\ 3$."), ("Бүх гишүүн нь тэнцүү прогрессийг шалгаарай.", "Test a sequence whose terms are all equal.")])


# ---------------------------------------------------------------- G
M_ = Part("G", 2, ("Алдааг олоорой", "Find the mistake"),
          ("Бодолт бүрд нэг алдаа бий. Асуусан зүйлийг зөвөөр нь бичээрэй.", "Every solution has one mistake. Write the correct answer to the question."),
          ("Функц ба прогрессийн түгээмэл алдааг олж засах.", "Find and correct common mistakes with functions and sequences."),
          ("Хариуг анхны өгөгдөлд буцааж шалгахад алдаа хаана гарсан нь харагдана.", "Put the answer back into what was given: this shows where the mistake is."))


@M_.kind("find-the-mistake", 2, [(4, 20, 10, 44, 15), (3, 17, 8, 2, 20), (5, 11, 9, 39, 13)])
def _(i, u_, j, v, k):
    d = Q(v - u_, j - i)
    assert d.q == 1
    x = v + (k - j) * d
    w = v + k * d
    a1 = u_ - (i - 1) * d
    assert a1 + (k - 1) * d == x
    t = lambda h: table([("Мөр", "Line")[h], ("Бодолт", "Working")[h]], [["$1$", f"${j} - {i} = {j - i}$"], ["$2$", f"$d = {F(f'{v} - {u_}', j - i)} = {d}$"], ["$3$", f"$a_{{{k}}} = {v} + {k} \\cdot {par(d)} = {w}$"]])
    return P(f"Арифметик прогрессийн $a_{{{i}}} = {u_}$, $a_{{{j}}} = {v}$. Тэмүүлэн $a_{{{k}}}$-ийг ингэж олсон нь буруу.{t(0)}$a_{{{k}}}$-ийг зөв олоорой.".replace(f"$a_{{{k}}}$-ийг", f"$a_{{{k}}}$ гишүүнийг"),
             f"In an arithmetic sequence $a_{{{i}}} = {u_}$ and $a_{{{j}}} = {v}$. Temuulen found the term $a_{{{k}}}$ like this, and it is wrong.{t(1)}Find the correct term $a_{{{k}}}$.",
             n(x), [(n(w), "steps", (f"Энэ бол Тэмүүлэнгийн хариу. $a_{{{j}}}$-ээс $a_{{{k}}}$ хүртэл ${k}$ алхам байхгүй.".replace("$-ээс", "$ гишүүнээс"), f"That is Temuulen's answer. There are not ${k}$ steps from $a_{{{j}}}$ to $a_{{{k}}}$.")), (n(v + (k - 1) * d), "steps", (f"$a_{{{j}}}$-ийг эхний гишүүн мэт үзжээ.".replace("$-ийг", "$ гишүүнийг"), f"This treats $a_{{{j}}}$ as the first term.")), (n(x + d), "steps", ("Нэг алхам илүү байна.", "That is one step too many.")), (n(u_ + (k - j) * d), "arith", (f"Алхмуудыг $a_{{{i}}}$-ээс тоолж эхэлжээ.".replace("$-ээс", "$ гишүүнээс"), f"The steps were counted from $a_{{{i}}}$."))],
             (f"$3$ дугаар мөр буруу: $a_{{{j}}}$ гишүүнээс $a_{{{k}}}$ хүртэл ${k} - {j} = {k - j}$ алхам бий. $a_{{{k}}} = {v} + {k - j} \\cdot {par(d)} = {x}$.", f"Line $3$ is wrong: from $a_{{{j}}}$ to $a_{{{k}}}$ there are ${k} - {j} = {k - j}$ steps. $a_{{{k}}} = {v} + {k - j} \\cdot {par(d)} = {x}$."),
             (f"$a_{{{j}}}$-ээс $a_{{{k}}}$ хүртэл хэдэн алхам вэ?".replace("$-ээс", "$ гишүүнээс"), f"How many steps are there from $a_{{{j}}}$ to $a_{{{k}}}$?"),
             [f"Eq({a1}+{i - 1}*({d}), {u_})", f"Eq({a1}+{j - 1}*({d}), {v})", f"Eq({a1}+{k - 1}*({d}), {x})"])


@M_.kind("figure", 2, [([(-5, 3), (-2, 1)], [(-2, -3), (1, 2)], [(1, -1), (5, 3)], 1), ([(-6, -2), (-3, 1)], [(-3, 4), (2, -1)], [(2, 3), (6, 5)], 0), ([(-5, 0), (-1, 4)], [(-1, 2), (3, -4)], [(3, 1), (6, 2)], 1)])
def _(p, q, r, bad):
    j = [p[-1][0], q[-1][0]]
    x, good = j[bad], j[1 - bad]
    closed = [p[0], r[-1], q[0], q[-1]]
    op = []
    (closed if bad == 0 else op).append(p[-1])
    (closed if bad == 1 else op).append(r[0])
    cnt = {t: len({c[1] for c in closed if c[0] == t}) for t in j}
    assert cnt[x] == 2 and cnt[good] == 1
    ys = sorted(c[1] for c in closed if c[0] == x)
    return P("Зурагт хөндий цэг графикт орохгүй, дүүрэн цэг орно. Номин «хэсэг бүр нь шулуун хэрчим тул энэ функцийн график» гэж дүгнэсэн нь буруу. Ямар $x$-д функцийн нөхцөл зөрчигдөж байна вэ?",
             "In the figure a hollow point does not belong to the graph and a filled point does. Nomin decided: “Every part is a straight segment, so this is the graph of a function.” She is wrong. At which $x$ does the condition for a function fail?",
             f"$x = {x}$", [(f"$x = {good}$", "ends", ("Энд хоёр цэгийн нэг нь хөндий тул гаралт нэг л байна.", "One of the two points here is hollow, so there is only one output.")), (f"$x = {ys[0]}$", "swap-io", ("Энэ нь гаралт. Оролтыг асуусан.", "That is an output. The question asks for the input.")), (f"$x = {ys[1]}$", "swap-io", ("Энэ нь гаралт. Оролтыг асуусан.", "That is an output. The question asks for the input.")), (f"$x = {p[0][0]}$", "ends", ("Энд графикийн нэг л цэг байна.", "There is only one point of the graph here."))],
             (f"$x = {x}$ үед дүүрэн хоёр цэг байна: $y = {ys[0]}$ ба $y = {ys[1]}$. Нэг оролт хоёр гаралттай. $x = {good}$ үед нэг цэг нь хөндий тул асуудалгүй.", f"At $x = {x}$ there are two filled points: $y = {ys[0]}$ and $y = {ys[1]}$. One input has two outputs. At $x = {good}$ one point is hollow, so there is no problem."),
             ("Хэсгүүд нийлэх газруудад босоо шулуун татаж үзээрэй.", "Draw a vertical line at the places where the parts meet."),
             [f"Eq({cnt[x]}, 2)", f"Eq({cnt[good]}, 1)"], fig=plane(paths=[fl(p), fl(q), fl(r)], points=closed, open=op))


@M_.kind("figure", 2, [([(-5, 1), (-1, 3), (3, -2), (5, 0)], 3, -1), ([(-5, -1), (2, -4), (4, 2), (5, 5)], 2, 4), ([(-6, 0), (-2, 5), (1, -2), (4, 1)], -2, 1)])
def _(p, a, w):
    v = at(p, a)
    hit = [x for x in [Q(i, 60) for i in range(60 * p[0][0], 60 * p[-1][0] + 1)] if at(p, x) == a]
    assert hit == [w] and v.q == 1 and v not in (w, a)
    return P(f"Зурагт $y = f(x)$ функцийн график өгөгдөв. Билгүүн $f({a}) = {w}$ гэж уншсан нь буруу. $f({a})$ утгыг зөв олоорой.",
             f"The figure shows the graph of $y = f(x)$. Bilguun read it as $f({a}) = {w}$, which is wrong. Find the correct value of $f({a})$.",
             n(v), [(n(w), "swap-io", (f"Билгүүн $y = {a}$ байх $x$-ийг уншжээ. Харин ${a}$ нь оролт.", f"Bilguun read the $x$ where $y = {a}$. But ${a}$ is the input.")), (n(-v), "sign", ("Цэг $x$ тэнхлэгийн аль талд байгааг дахин хараарай.", "Look again on which side of the $x$-axis the point is.")), (n(a), "swap-io", ("Энэ нь оролт. Гаралтыг асуусан.", "That is the input. The question asks for the output.")), (n(p[0][1]), "arith", ("Энэ нь графикийн зүүн захын өндөр.", "That is the height at the left end of the graph."))],
             (f"Оролт ${a}$ нь $x$ тэнхлэг дээр байна. $x = {a}$ үед графикийн цэг $({a},\\ {v})$ тул $f({a}) = {v}$. Билгүүний уншсан нь $f({w}) = {a}$.", f"The input ${a}$ is on the $x$-axis. At $x = {a}$ the graph has the point $({a},\\ {v})$, so $f({a}) = {v}$. What Bilguun read is $f({w}) = {a}$."),
             ("Хаалтан доторх тоог аль тэнхлэгээс хайх вэ?", "On which axis do you look for the number in the brackets?"),
             [f"Eq({S(at(p, a))}, {v})", f"Eq({S(at(p, w))}, {a})", f"Ne({v}, {w})"], fig=plane(paths=[fl(p)], points=[p[0], p[-1]]))


@M_.kind("find-the-mistake", 2, [((4, 12, 36, 110, 324), 3, 108), ((5, 10, 25, 40, 80), 2, 20), ((81, 54, 36, 27, 16), 3, 24)])
def _(L, i, good):
    T = [good if k == i else v for k, v in enumerate(L)]
    r = Q(T[1], T[0])
    assert all(Q(b, a) == r for a, b in zip(T, T[1:]))
    # only one single change makes the list geometric
    fixes = set()
    for k in range(5):
        for a, b in ((x, y) for x in range(5) for y in range(5) if x < y and k not in (x, y)):
            for q in ([Q(L[b], L[a])] if b - a == 1 else []):
                N = [L[a] * q ** (m - a) for m in range(5)]
                if all(N[m] == L[m] for m in range(5) if m != k):
                    fixes.add((k, N[k]))
    assert fixes == {(i, good)}
    s = L[i]
    ar = Q(L[i - 1] + L[i + 1], 2)
    return P(f"Анар геометр прогрессийн таван гишүүнийг дэвтэртээ хуулахдаа нэг тоог буруу бичжээ: ${ls(L)}$. Буруу тооны оронд байх зөв тоог олоорой.",
             f"Anar copied five terms of a geometric sequence into his notebook and wrote one number wrong: ${ls(L)}$. Find the correct number that belongs in place of the wrong one.",
             n(good), [(n(s), "halfway", ("Энэ нь буруу бичсэн тоо. Зөвийг нь олоорой.", "That is the number written wrong. Find the correct one.")), (n(ar), "other-kind", ("Хоёр хөршийнх нь дунджийг авчээ. Тэгвэл арифметик прогресс болно.", "The mean of its two neighbours was taken. That belongs to an arithmetic sequence.")), (n(good + (1 if good % 2 else 2)), "arith", (f"Зөв харьцаагаар үржүүлж шалгаарай.", f"Check it by multiplying by the ratio.")), (n(L[-1] * r), "steps", ("Энэ нь зургаа дахь гишүүн.", "That is the sixth term."))],
             (f"Ихэнх зэргэлдээ хос $r = {rat(r)}$ харьцаатай. ${L[i - 1]} \\cdot {rat(r)} = {good}$, мөн ${good} \\cdot {rat(r)} = {L[i + 1]}$. Тэгэхээр ${s}$-ийн оронд ${good}$ байх ёстой.".replace(f"${s}$-ийн", W(s, "gen")).replace("Ихэнх зэргэлдээ хос", "Буруу тоо ороогүй зэргэлдээ хосууд"), f"The neighbouring pairs without the wrong number have the ratio $r = {rat(r)}$. ${L[i - 1]} \\cdot {rat(r)} = {good}$ and ${good} \\cdot {rat(r)} = {L[i + 1]}$. So ${good}$ belongs in place of ${s}$."),
             ("Зэргэлдээ хос бүрийн харьцааг бодоод, аль нь зөрж байгааг хараарай.", "Work out the ratio of every neighbouring pair and see which ones do not fit."),
             [f"Eq({L[i - 1]}*{S(r)}, {good})", f"Eq({good}*{S(r)}, {L[i + 1]})"])


@M_.kind("find-the-mistake", 2, [(2, 4, 4), (5, 3, 4), (162, Q(1, 3), 4)])
def _(a, r, k):
    r = Q(r)
    good, bad = a * r ** (k - 1), a * r ** k
    diff = abs(good - bad)
    assert len({good, bad, diff}) == 3
    R_ = rat(r) if r.q == 1 else f"\\left({rat(r)}\\right)"
    T = [a * r ** i for i in range(3)]
    return P(f"${ls(T)},\\ \\ldots$ геометр прогрессийн томьёог Сараа $a_n = {a} \\cdot {R_}^n$ гэж бичсэн нь буруу. Энэ томьёогоор бодсон $a_{{{k}}}$ нь зөв $a_{{{k}}}$-аас хэдээр {'их' if bad > good else 'бага'} вэ?".replace("$-аас", "$ гишүүнээс"),
             f"For the geometric sequence ${ls(T)},\\ \\ldots$ Saraa wrote the formula $a_n = {a} \\cdot {R_}^n$, which is wrong. By how much is $a_{{{k}}}$ from this formula {'greater' if bad > good else 'less'} than the correct $a_{{{k}}}$?",
             n(diff), [(n(good), "halfway", (f"Энэ нь зөв $a_{{{k}}}$. Зөрүүг олоорой.", f"That is the correct $a_{{{k}}}$. Find the difference.")) , (n(bad), "halfway", (f"Энэ нь Сараагийн $a_{{{k}}}$. Зөрүүг олоорой.", f"That is Saraa's $a_{{{k}}}$. Find the difference.")), (n(abs(r - 1) * a), "steps", ("Энэ нь эхний гишүүн дээрх зөрүү.", "That is the difference in the first term.")), (n(0), "steps", ("$n = 1$ гэж шалгаарай: Сараагийн томьёо эхний гишүүнийг ч өгөхгүй.", "Check $n = 1$: Saraa's formula does not even give the first term.")) , (n(good + bad), "arith", ("Хоёр утгыг нэмжээ. Хасах хэрэгтэй.", "The two values were added. Subtract them."))],
             (f"Зөв томьёо $a_n = {a} \\cdot {R_}^{{n - 1}}$. Зөв $a_{{{k}}} = {a} \\cdot {R_}^{{{k - 1}}} = {rat(good)}$, Сараагийнх ${a} \\cdot {R_}^{{{k}}} = {rat(bad)}$. Зөрүү ${rat(max(good, bad))} - {rat(min(good, bad))} = {rat(diff)}$.", f"The correct formula is $a_n = {a} \\cdot {R_}^{{n - 1}}$. The correct $a_{{{k}}} = {a} \\cdot {R_}^{{{k - 1}}} = {rat(good)}$, Saraa's is ${a} \\cdot {R_}^{{{k}}} = {rat(bad)}$. The difference is ${rat(max(good, bad))} - {rat(min(good, bad))} = {rat(diff)}$."),
             ("Эхний гишүүнийг хэдэн удаа үржүүлсэн бэ?", "How many times has the first term been multiplied?"),
             [f"Eq(Abs({a}*{S(r)}**{k}-{a}*{S(r)}**{k - 1}), {S(diff)})"])


@M_.kind("find-the-mistake", 3, [(3, 6), (4, 5), (2, 3)])
def _(a, d):
    hits = [t for t in range(1, 500) if a * t + d == a + (t - 1) * d]
    assert len(hits) == 1
    k = hits[0]
    v = a * k + d
    good = lin(d, a - d, "n")
    return P(f"Дараалал $a_1 = {a}$, $a_n = a_{{n-1}} + {d}$ рекуррент томьёогоор өгөгдөв. Оюун $n$ дүгээр гишүүний томьёог $a_n = {a}n + {d}$ гэж бичсэн нь буруу. Гэвч энэ томьёо нэг $n$-д зөв утга өгнө. Тэр $n$-ийг олоорой.",
             f"A sequence has the recursive rule $a_1 = {a}$, $a_n = a_{{n-1}} + {d}$. Oyun wrote the formula $a_n = {a}n + {d}$ for the $n$-th term, which is wrong. Still, her formula gives the right value for one $n$. Find that $n$.",
             f"$n = {k}$", [(f"$n = {v}$", "swap-io", ("Энэ нь тэр гишүүний утга. Дугаарыг асуусан.", "That is the value of the term. The question asks for its number.")), ("$n = 1$", "arith", (f"$n = 1$ үед Оюуны томьёо ${a + d}$ өгнө, эхний гишүүн ${a}$.", f"At $n = 1$ Oyun's formula gives ${a + d}$, but the first term is ${a}$.")), (f"$n = {k - 1}$", "steps", (f"Энэ $n$-д зөв утга ${v - d}$, Оюуны томьёо ${a * (k - 1) + d}$ өгнө.", f"For this $n$ the right value is ${v - d}$, and Oyun's formula gives ${a * (k - 1) + d}$.")), (f"$n = {k + 1}$", "steps", (f"Энэ $n$-д зөв утга ${v + d}$, Оюуны томьёо ${a * (k + 1) + d}$ өгнө.", f"For this $n$ the right value is ${v + d}$, and Oyun's formula gives ${a * (k + 1) + d}$."))],
             (f"Зөв томьёо $a_n = {a} + (n - 1) \\cdot {d} = {good}$. ${a}n + {d} = {good}$ тэгшитгэлээс $n = {k}$. Хоёулаа ${v}$ өгнө.", f"The right formula is $a_n = {a} + (n - 1) \\cdot {d} = {good}$. From ${a}n + {d} = {good}$ we get $n = {k}$. Both give ${v}$."),
             ("Зөв томьёог бичээд Оюуныхтай тэнцүүлээрэй.", "Write the right formula and set it equal to Oyun's."),
             [f"Eq({a}*{k}+{d}, {a}+{k - 1}*{d})", f"Ne({a}, {d})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон санааг холбох", "Linking several ideas"),
         ("Зураг, хүснэгт, нөхцөлөөс дүрмийг өөрөө гаргаж, дараа нь асуултад хариулна.", "Work out the rule yourself from a figure, a table or a condition, then answer the question."),
         ("Функц ба прогрессийг периметр, талбай, координат, тэнцэтгэл биштэй хамтад нь хэрэглэх.", "Use functions and sequences together with perimeter, area, coordinates and inequalities."),
         ("Эхний хэдэн утгыг бичиж, тогтмол өөрчлөгдөж буй зүйлийг хайгаарай.", "Write the first few values and look for what changes in a constant way."))


@H.kind("figure", 3, [(4, 1, 2, 30), (3, 2, 0, 40), (5, 1, 1, 50)])
def _(h, m, c, g):
    wd = lambda t: m * t + c
    f = lambda t: h * wd(t) - 2 * (h + wd(t))
    hits = [t for t in range(1, 200) if f(t) == g]
    assert len(hits) == 1
    k = hits[0]
    gs, x = [], 0
    for t in (1, 2, 3):
        gs.append((x, [(i, j) for i in range(wd(t)) for j in range(h)]))
        x += wd(t) + 1.5
    ar, pe = lin(h * m, h * c, "n"), lin(2 * m, 2 * (h + c), "n")
    return P(f"Зурагт эхний гурван тэгш өнцөгтийг $1$ см талтай нүднүүдээр үзүүлэв. Тэд ижил журмаар үргэлжилнэ. Талбайг см²-ээр, периметрийг см-ээр хэмжсэн тоонуудыг авч үзье. Хэд дүгээр тэгш өнцөгтийн талбайн тоо периметрийнхээс ${g}$-{'аар' if g in (30, 50) else 'өөр'} их вэ? Дугаарыг бичээрэй.".replace(f"${g}$-{'аар' if g in (30, 50) else 'өөр'}", W(g, "ins")),
             f"The figure shows the first three rectangles, made of squares with side $1$ cm. They go on in the same way. Take the area as a number of cm² and the perimeter as a number of cm. For one rectangle the area number is ${g}$ more than the perimeter number. Write the number of that rectangle.",
             n(k), [(n(wd(k)), "halfway", ("Энэ нь тэр тэгш өнцөгтийн урт. Дугаарыг асуусан.", "That is the length of that rectangle. The question asks for its number.")) if wd(k) != k else (n(k + 3), "arith"), (n(k + 1), "steps", (f"Энэ тэгш өнцөгтөд ялгаа ${f(k + 1)}$ байна.", f"For this rectangle the difference is ${f(k + 1)}$.")), (n(k - 1), "steps", (f"Энэ тэгш өнцөгтөд ялгаа ${f(k - 1)}$ байна.", f"For this rectangle the difference is ${f(k - 1)}$.")), (n(h * wd(k)), "halfway", ("Энэ нь талбай.", "That is the area."))],
             (f"$n$ дүгээр тэгш өнцөгтийн урт ${lin(m, c, 'n')}$, өндөр ${h}$. Талбай ${ar}$, периметр ${pe}$. ${ar} - ({pe}) = {g}$ тул $n = {k}$.", f"Rectangle number $n$ has length ${lin(m, c, 'n')}$ and height ${h}$. Its area is ${ar}$ and its perimeter ${pe}$. From ${ar} - ({pe}) = {g}$ we get $n = {k}$."),
             ("Урт нь $n$-ээс хэрхэн хамаарахыг эхлээд бичээрэй.", "First write how the length depends on $n$."),
             [f"Eq({h}*({m}*{k}+{c})-2*({h}+{m}*{k}+{c}), {g})"], fig=tiles(gs, height=140))


@H.kind("figure", 2, [((-5, -4), (2, 3), 96), ((-4, 5), (3, -1), 61), ((-6, -1), (1, 3), 93)])
def _(p, s, T):
    P_ = [(p[0] + i * s[0], p[1] + i * s[1]) for i in range(3)]
    f = lambda t: p[0] + p[1] + (t - 1) * (s[0] + s[1])
    k = Q(T - sum(p), sum(s)) + 1
    assert k.q == 1 and f(k) == T and all(abs(c) <= 6 for q in P_ for c in q)
    X, Y_ = p[0] + (k - 1) * s[0], p[1] + (k - 1) * s[1]
    st = f"{sum(p)} + (n - 1) \\cdot {sum(s)}"
    return P(f"Зурагт $P_1$, $P_2$, $P_3$ цэгүүдийг $1$, $2$, $3$ гэж тэмдэглэв. Дараагийн цэгүүд ижил алхмаар үргэлжилнэ. $P_n$ цэгийн хоёр координатын нийлбэр ${T}$ бол $n$-ийг олоорой.",
             f"In the figure the points $P_1$, $P_2$, $P_3$ are marked $1$, $2$, $3$. The next points go on with the same step. The two coordinates of $P_n$ add to ${T}$. Find $n$.",
             f"$n = {k}$", [(f"$n = {k - 1}$", "steps", ("Энэ нь алхмын тоо. $P_1$ нэг ч алхам хийгээгүй.", "That is the number of steps. $P_1$ has made none.")), (f"$n = {k + 1}$", "steps", ("Нэг алхам илүү тоолжээ.", "One step too many was counted.")), (f"$n = {X}$", "swap-io", ("Энэ нь тэр цэгийн $x$ координат.", "That is the $x$-coordinate of that point.")), (f"$n = {Y_}$", "swap-io", ("Энэ нь тэр цэгийн $y$ координат.", "That is the $y$-coordinate of that point."))],
             (f"$P_1{pt(*p)}$, $P_2{pt(*P_[1])}$: нэг алхам дахь $x$-ийн өөрчлөлт ${s[0]}$, $y$-ийнх ${s[1]}$. Нийлбэр нь арифметик прогресс: ${st} = {T}$. Эндээс $n = {k}$.", f"$P_1{pt(*p)}$, $P_2{pt(*P_[1])}$: at each step $x$ changes by ${s[0]}$ and $y$ by ${s[1]}$. The sums form an arithmetic sequence: ${st} = {T}$. So $n = {k}$."),
             ("Цэг бүрийн координатын нийлбэрийг бичээд үзээрэй.", "Write the sum of the coordinates for each point."),
             [f"Eq({p[0]}+({k}-1)*{s[0]}+({p[1]})+({k}-1)*({s[1]}), {T})"], fig=plane(points=[(*q, str(i + 1)) for i, q in enumerate(P_)]))


@H.kind("figure", 3, [(12, 3, 4), (15, 5, 2), (20, 4, 6)])
def _(L, p, q):
    hits = [x for x in range(1, L) if p * x > q * (L - x)]
    b = Q(q * L, p + q)
    k = len(hits)
    s = 8 / L
    x0 = 0.45 * L
    pts = {"a": (0, 0), "b": (x0 * s, 0), "c": (L * s, 0), "d": (0, p * s * 1), "e": (x0 * s, p * s), "f": (x0 * s, q * s), "g": (L * s, q * s), "n1": (x0 * s / 2, -0.45), "n2": ((x0 + L) / 2 * s, -0.45), "n3": (-0.4, p * s / 2), "n4": (L * s + 0.4, q * s / 2)}
    obj = [polygon("a", "b", "e", "d", fill=True), polygon("b", "c", "g", "f"), note("n1", "x"), note("n3", p), note("n4", q), note("n2", f"{L} - x")]
    return P(f"Зурагт ${L}$ см урт хэрчим дээр залгуулан хоёр тэгш өнцөгт байгуулжээ, хэмжээсийг см-ээр бичив. $x$ нь бүхэл тоо, тэгш өнцөгтүүдийн тал бүр эерэг урттай. Будсан тэгш өнцөгтийн талбай нөгөөхөөсөө их байх хэдэн $x$ байгаа вэ?",
             f"In the figure two rectangles stand side by side on a segment ${L}$ cm long, with sizes in centimetres. $x$ is a whole number, and every side has a positive length. For how many values of $x$ is the area of the shaded rectangle greater than the other one?",
             n(k), [(n(k + 1), "ends", (f"$x = {hits[0] - 1}$ эсвэл $x = {L}$ гэсэн утгыг илүү тоолжээ.", f"One of the values $x = {hits[0] - 1}$ or $x = {L}$ was counted too.")), (n(hits[0]), "halfway", ("Энэ нь тохирох хамгийн бага $x$. Хэдэн утга байгааг асуусан.", "That is the least $x$ that works. The question asks how many there are.")) if hits[0] != k + 1 else (n(L - 1), "context", ("Энэ нь тодорхойлогдох мужид орох бүх бүхэл $x$.", "That counts every whole $x$ in the domain.")), (n(L - 1), "context", ("Энэ нь тодорхойлогдох мужид орох бүх бүхэл $x$-ийн тоо.", "That counts every whole $x$ in the domain.")), (n(L - 1 - k), "arith", ("Тэнцэтгэл бишийг эсрэгээр нь авчээ.", "The inequality was taken the other way.")), (n(k - 1), "count-off", ("Захын нэг утгыг орхижээ.", "One of the end values was left out."))],
             (f"${p}x > {q}({L} - x)$ тул ${p + q}x > {q * L}$, $x > {rat(b)}$. Нөгөө талаас $x < {L}$. Тохирох бүхэл тоо ${hits[0]}$-аас ${hits[-1]}$ хүртэл ${k}$ байна.".replace(f"${hits[0]}$-аас", W(hits[0], "abl")), f"From ${p}x > {q}({L} - x)$ we get ${p + q}x > {q * L}$, $x > {rat(b)}$. Also $x < {L}$. The whole numbers from ${hits[0]}$ to ${hits[-1]}$ work, and there are ${k}$ of them."),
             (f"Нөгөө тэгш өнцөгтийн урт ${L} - x$. Тодорхойлогдох мужийг бас бодоорой.", f"The other rectangle has length ${L} - x$. Think of the domain too."),
             [f"{p}*{hits[0]} > {q}*({L}-{hits[0]})", f"{p}*{hits[0] - 1} <= {q}*({L}-{hits[0] - 1})", f"Eq({L - 1}-{hits[0]}+1, {k})"], fig=geo_fig(pts, obj, height=150))


@H.kind("multi-step", 3, [(10, 30), (7, 24), (-3, 20)])
def _(c, k):
    v = Q(c * k, 2)
    for a1 in (0, 1, 7, -4):
        L = [a1]
        while len(L) < k:
            L.append(c - L[-1])
        assert sum(L) == v
    return P(f"Дараалал $a_n = {c} - a_{{n-1}}$ рекуррент томьёогоор өгөгдөв, $n = 2, 3, 4, \\ldots$. Эхний гишүүн мэдэгдэхгүй ч эхний ${k}$ гишүүний нийлбэрийг олж болно. Тэр нийлбэрийг олоорой.",
             f"A sequence has the recursive rule $a_n = {c} - a_{{n-1}}$ for $n = 2, 3, 4, \\ldots$. The first term is not known, but the sum of the first ${k}$ terms can still be found. Find that sum.",
             n(v), [(n(c * k), "count-off", (f"Гишүүн бүрийг ${c}$ гэж үзжээ. Хоёр зэргэлдээ гишүүний нийлбэр ${c}$ байна.", f"This takes every term as ${c}$. It is two neighbouring terms that add to ${c}$.")), (n(c * (Q(k, 2) - 1)), "count-off", (f"Хосын тоог дутуу тоолжээ. ${k}$ гишүүнээс ${k // 2}$ хос гарна.", f"One pair is missing. From ${k}$ terms you get ${k // 2}$ pairs.")), (n(c), "halfway", ("Энэ нь нэг хосын нийлбэр.", "That is the sum of one pair.")), (n(Q(k, 2)), "halfway", ("Энэ нь хосын тоо.", "That is the number of pairs."))],
             (f"$a_{{n-1}} + a_n = {c}$, өөрөөр хэлбэл хоёр зэргэлдээ гишүүний нийлбэр үргэлж ${c}$. ${k}$ гишүүн ${k // 2}$ хос болно: ${k // 2} \\cdot {par(c)} = {v}$.", f"$a_{{n-1}} + a_n = {c}$, so two neighbouring terms always add to ${c}$. The ${k}$ terms make ${k // 2}$ pairs: ${k // 2} \\cdot {par(c)} = {v}$."),
             ("$a_{n-1}$-ийг нөгөө тал руу шилжүүлээд үзээрэй.".replace("$-ийг", "$ гишүүнийг"), "Move $a_{n-1}$ to the other side and see what you get."),
             [f"Eq({k // 2}*({c}), {v})"])


@H.kind("multi-step", 3, [((3, 4), (20, -12)), ((2, 5), (9, 15)), ((4, 6), (1, -3))])
def _(i, o):
    k = Q(o[1], i[1])
    b = o[0] - k * i[0]
    f = lambda t: k * t + b
    assert all(f(i[0] + t * i[1]) == o[0] + t * o[1] for t in range(10))
    I = [i[0] + t * i[1] for t in range(3)]
    return P(f"$f$ шугаман функц. ${ls(I)},\\ \\ldots$ гэсэн арифметик прогрессийн гишүүдийг дарааллаар нь $f$-д оруулахад гаралтууд нь мөн арифметик прогресс болов. Түүний эхний гишүүн ${o[0]}$, ялгавар ${o[1]}$. $f(0)$-ийг олоорой.".replace("$f(0)$-ийг", "$f(0)$ утгыг"),
             f"$f$ is a linear function. When the terms of the arithmetic sequence ${ls(I)},\\ \\ldots$ are put into $f$ in order, the outputs form an arithmetic sequence too. Its first term is ${o[0]}$ and its difference is ${o[1]}$. Find $f(0)$.",
             n(b), [(n(o[0] - o[1] * i[0]), "steps", (f"${o[1]}$-ийг оролт нэгээр өсөх үеийн өөрчлөлт гэж үзжээ. Энэ нь оролт ${i[1]}$-аар өсөх үеийнх.".replace(f"${o[1]}$-ийг", W(o[1], "acc") if o[1] > 0 else f"${o[1]}$ гэсэн тоог").replace(f"${i[1]}$-аар", W(i[1], "ins")), f"This takes ${o[1]}$ as the change when $x$ grows by one. It belongs to a growth of ${i[1]}$ in $x$.")), (n(o[0] - o[1]), "steps", (f"Оролтыг нэг алхам ухраавал $0$ биш, ${i[0] - i[1]}$ болно.", f"One step back the input is ${i[0] - i[1]}$, not $0$.")), (n(o[0]), "halfway", (f"Энэ нь $f({i[0]})$.", f"That is $f({i[0]})$.")), (n(o[0] + k * i[0]), "arith", (f"$x$ {W(i[0], 'abl')} $0$ хүртэл багасна. Өөрчлөлтийн тэмдгийг шалгаарай.", f"Here $x$ falls from ${i[0]}$ to $0$. Check the sign of the change."))],
             (f"Оролт ${i[1]}$-аар өсөхөд гаралтын өөрчлөлт ${o[1]}$ байх тул налалт ${F(o[1], i[1]) if o[1] > 0 else '-' + F(-o[1], i[1])} = {rat(k)}$. $f({i[0]}) = {o[0]}$ тул $f(0) = {o[0]} - {i[0]} \\cdot {par(k) if k.q == 1 else '\\left(' + rat(k) + '\\right)'} = {rat(b)}$.".replace(f"${i[1]}$-аар", W(i[1], "ins")), f"The output changes by ${o[1]}$ when the input grows by ${i[1]}$, so the slope is ${F(o[1], i[1]) if o[1] > 0 else '-' + F(-o[1], i[1])} = {rat(k)}$. Since $f({i[0]}) = {o[0]}$, $f(0) = {o[0]} - {i[0]} \\cdot {par(k) if k.q == 1 else '\\left(' + rat(k) + '\\right)'} = {rat(b)}$."),
             ("Оролт нэгээр өсөхөд гаралт хэдээр өөрчлөгдөх вэ?", "By how much does the output change when the input grows by one?"),
             [f"Eq({S(k)}*{I[0]}+{S(b)}, {o[0]})", f"Eq({S(k)}*{I[1]}+{S(b)}, {o[0] + o[1]})"])


@H.kind("modelling", 3, [((10, 2), (4, 2, 3)), ((12, 3), (5, 2, 2)), ((20, 5), (3, 3, 4))])
def _(p, q):
    A_ = lambda t: p[0] + (t - 1) * p[1]
    B_ = lambda t: q[0] * q[1] ** ((t - 1) // q[2])
    k = next(t for t in range(1, 200) if B_(t) > A_(t))
    jumps = list(range(1, k + 1, q[2]))
    assert k == jumps[-1] and len(jumps) >= 4
    tm = {2: ("хоёр", "doubled"), 3: ("гурав", "tripled")}[q[1]]
    comp = lambda mn: "; ".join((f"${t}$ {'дэх' if t in (1, 4, 9) else 'дахь'} өдөр ${A_(t)}$ ба ${B_(t)}$" if mn else f"day ${t}$: ${A_(t)}$ and ${B_(t)}$") for t in jumps)
    cont = next(t for t in range(1, 200) if q[0] * q[1] ** (t - 1) > A_(t))
    return P(f"Суулт хийх хоёр төлөвлөгөө байна. Нэг дэх төлөвлөгөөгөөр эхний өдөр ${p[0]}$ удаа, дараа нь өдөр бүр ${p[1]}$-аар нэмж хийнэ. Хоёр дахь төлөвлөгөөгөөр эхний ${q[2]}$ өдөр тус бүр ${q[0]}$ удаа хийж, дараа нь ${q[2]}$ өдөр тутамд нэг өдөр хийх суултын тоог ${q[1]}$ дахин өсгөнө. Хэд дэх өдөр хоёр дахь төлөвлөгөөний суулт анх удаа нэг дэхийнхээс олон болох вэ? Өдрийн дугаарыг бичээрэй.".replace(f"${p[1]}$-аар", W(p[1], "ins")),
             f"There are two plans for doing squats. In the first you do ${p[0]}$ on the first day and ${p[1]}$ more every day after that. In the second you do ${q[0]}$ a day for the first ${q[2]}$ days, and after every ${q[2]}$ days the daily number becomes ${q[1]}$ times as large. On which day does the second plan ask for more squats than the first for the first time? Write the number of the day.",
             n(k), [(n(k - q[2]), "arith", (f"Энэ өдөр нэг дэх нь ${A_(k - q[2])}$, хоёр дахь нь ${B_(k - q[2])}$ байна.", f"On this day the first plan asks for ${A_(k - q[2])}$ and the second for ${B_(k - q[2])}$.")), (n(k - 1), "steps", (f"Энэ өдөр хоёр дахь төлөвлөгөө хараахан ${B_(k - 1)}$ хэвээр.", f"On this day the second plan still asks for ${B_(k - 1)}$.")), (n(cont), "context", (f"Өдөр бүр ${q[1]}$ дахин өсгөжээ. Өсөлт зөвхөн ${q[2]}$ өдөр тутамд болно.", f"This makes it ${q[1]}$ times as large every day. It grows only after every ${q[2]}$ days.")), (n(len(jumps)), "halfway", ("Энэ нь хэд дэх шат болохыг заана. Өдрийн дугаарыг асуусан.", "That is the number of the stage. The question asks for the day."))],
             (f"Хоёр дахь төлөвлөгөөний шатууд ${ls(jumps)}$ гэсэн өдрүүдэд эхэлнэ. Эдгээр өдрүүдийг жишье. {comp(True)}. Анх удаа ${k}$ {'дэх' if k in (1, 4, 9) else 'дахь'} өдөр олон болно.", f"The stages of the second plan begin on days ${ls(jumps)}$. Compare those days. {comp(False).capitalize()}. The second is larger for the first time on day ${k}$."),
             ("Хоёр дахь төлөвлөгөөний тоо солигдох өдрүүдийг бичээд жишээрэй.", "Write the days on which the second plan changes and compare the plans on them."),
             [f"{B_(k)} > {A_(k)}", f"{B_(k - 1)} <= {A_(k - 1)}", f"{B_(k - q[2])} <= {A_(k - q[2])}", f"Eq({q[0]}*{q[1]}**{(k - 1) // q[2]}, {B_(k)})"])


@H.kind("figure", 3, [((4, 5, 1, 3, 2, 6), 1, 50), ((6, 5, 1, 2, 4, 2), 6, 30), ((3, 1, 5, 4, 2, 0), 3, 100)])
def _(f, s, N):
    g = {i + 1: v for i, v in enumerate(f)}
    seq = [s]
    while len(seq) < N:
        seq.append(g[seq[-1]])
    v = seq[-1]
    first = {}
    for i, t in enumerate(seq):
        if t in first:
            per, pre = i - first[t], first[t]
            break
        first[t] = i
    cyc = seq[pre:pre + per]
    show = ls(seq[:pre + per + 2])
    rem = (N - 1 - pre) % per
    oth = [c for c in cyc if c != v]
    head = (f"${s}$ нэг л удаа гарч, дараа нь ", f"${s}$ comes only once, and after it ") if pre else ("", "")
    return P(f"$1 \\le x \\le 6$ үед тодорхойлогдсон $f$ функцийн графикийг зурагт өгөв. Дараалал $a_1 = {s}$, $a_n = f(a_{{n-1}})$ рекуррент томьёотой. $a_{{{N}}}$-ийг олоорой.".replace(f"$a_{{{N}}}$-ийг", f"$a_{{{N}}}$ гишүүнийг"),
             f"The figure shows the graph of $f$, defined for $1 \\le x \\le 6$. A sequence has the recursive rule $a_1 = {s}$, $a_n = f(a_{{n-1}})$. Find the term $a_{{{N}}}$.",
             n(v), [*[(n(c), "steps", ("Давтагдах гишүүдийн хэд дэх нь болохыг дахин тоолоорой.", "Count again which of the repeating terms it is.")) for c in oth], (n(s), "halfway", ("Энэ нь эхний гишүүн. Тэр дахин гарч ирэхгүй.", "That is the first term. It does not come again.")) if pre else (n(g[N % 6 or 6] if g[N % 6 or 6] not in cyc else v), "swap-io", ("Гишүүний дугаарыг биш, өмнөх гишүүнийг $f$-д оруулна.", "The term before goes into $f$, not the number of the term.")), (n(6 if v != 6 else 7), "arith", ("Дараалал энэ утгыг энэ дугаарт авахгүй. Эхний гишүүдийг бичээрэй.", "The sequence does not have this value there. Write out the first terms."))],
             (f"Графикаас ${show},\\ \\ldots$. {head[0]}${ls(cyc)}$ гэсэн ${per}$ гишүүн давтагдана. " + (f"Эхнийхийг хасвал ${N} - 1 = {N - 1}$ гишүүн, " if pre else "") + f"${N - pre} = {per} \\cdot {(N - pre) // per}" + (f" + {(N - pre) % per}" if (N - pre) % per else "") + f"$ тул $a_{{{N}}} = {v}$.", f"The graph gives ${show},\\ \\ldots$. {head[1]}{'the' if pre else 'The'} ${per}$ terms ${ls(cyc)}$ repeat. " + (f"Without the first there are ${N} - 1 = {N - 1}$ terms, and " if pre else "Since ") + f"${N - pre} = {per} \\cdot {(N - pre) // per}" + (f" + {(N - pre) % per}" if (N - pre) % per else "") + f"$, " + ("so " if pre else "") + f"$a_{{{N}}} = {v}$."),
             ("Эхний долоон гишүүнийг графикаас уншаад давтагдахыг нь хараарай.", "Read the first seven terms from the graph and see how they repeat."),
             [f"Eq(Mod({N - 1 - pre}, {per}), {rem})", f"Eq({cyc[rem]}, {v})"], fig=plane(x=(0, 7), y=(0, 7), paths=[fl(g.items())], points=list(g.items())))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Жижиг тохиолдлоос эхэлж, юу давтагдаж байгааг хайгаарай.", "Start with small cases and look for what repeats."),
         ("Функц ба прогрессийн чанарыг шинэ нөхцөлд хэрэглэх.", "Use properties of functions and sequences in a new setting."),
         ("Нөхцөлийг тохирох тоон дээр хэд хэдэн удаа хэрэглэж, гарсныг нэгтгэнэ.", "Use the condition several times on well chosen numbers and combine the results."))


@X.kind("open", 4, [(3, None), (4, None), (4, "none")])
def _(m, cond):
    L = [f for f in product(range(m), repeat=m) if all(f[f[x]] == x for x in range(m)) and (cond is None or all(f[x] != x for x in range(m)))]
    k = len(L)
    S_ = ls(range(1, m + 1))
    a = {(3, None): (("Гурван тоо өөр дээрээ буух $1$ функц, хоёр тоо байраа солих $3$ функц байна. Нийт $1 + 3 = 4$.", "There is $1$ function in which all three stay, and $3$ in which two numbers change places. In all $1 + 3 = 4$."), (3 ** 3, 6, 3)),
         (4, None): (("Бүгд өөр дээрээ буух $1$ функц, нэг хос байраа солих $6$ функц, хоёр хос зэрэг солих $3$ функц байна. Нийт $1 + 6 + 3 = 10$.", "There is $1$ function in which all stay, $6$ in which one pair changes places, and $3$ in which two pairs do. In all $1 + 6 + 3 = 10$."), (4 ** 4, 24, 7)),
         (4, "none"): (("Тоонууд хосоороо байраа солино. $1$ нь $2$, $3$, $4$ гурвын аль нэгтэй хослоход үлдсэн хоёр нь хос болно. Нийт $3$.", "The numbers change places in pairs. $1$ pairs with one of $2$, $3$, $4$, and then the other two make a pair. In all $3$."), (9, 10, 6))}[(m, cond)]
    fb = {27: ("Энэ нь $f(f(x)) = x$ нөхцөлгүй бүх функцийн тоо.", "That counts all functions, without $f(f(x)) = x$."), 256: ("Энэ нь $f(f(x)) = x$ нөхцөлгүй бүх функцийн тоо.", "That counts all functions, without $f(f(x)) = x$."),
          6: ("Гаралтууд нь ялгаатай бүх функцийг тоолжээ. $1$, $2$, $3$ тойрч солигдвол $f(f(x)) = x$ биелэхгүй." if m == 3 else "Нэг хос солигдвол үлдсэн хоёр нь өөр дээрээ буух тул болохгүй.", "That counts all functions with different outputs. If $1$, $2$, $3$ change in a circle, $f(f(x)) = x$ fails." if m == 3 else "If only one pair changes places, the other two stay, which is not allowed."),
          24: ("Гаралтууд нь ялгаатай бүх функцийг тоолжээ. $f(f(x)) = x$-ийг шалгаарай.".replace("$-ийг", "$ нөхцөлийг"), "That counts all functions with different outputs. Check $f(f(x)) = x$."), 3: ("Тоо бүр өөр дээрээ буух функцийг мартжээ.", "The function in which every number stays was left out."), 7: ("Хоёр хос зэрэг солигдох функцүүдийг мартжээ.", "The functions in which two pairs change places were left out."),
          9: ("$f(f(x)) = x$-ийг бүх $x$-д шалгаарай: дөрвөн тоо тойрч солигдвол биелэхгүй.".replace("x$-ийг", "x$ нөхцөлийг"), "Check $f(f(x)) = x$ for every $x$: it fails if four numbers change in a circle."), 10: ("$f(x) = x$ байх утгатай функцүүдийг бас тоолжээ.", "This also counts functions with $f(x) = x$ for some $x$.")}
    extra = ("", "") if cond is None else (" Мөн нэг ч $x$-д $f(x) = x$ биш.", " Also $f(x) = x$ for no $x$.")
    return P(f"$f$ функцийн тодорхойлогдох муж $\\{{{S_}\\}}$, гаралт бүр нь мөн энэ олонлогийн тоо. Мужийн бүх $x$-д $f(f(x)) = x$.{extra[0]} Ийм хэдэн өөр функц байх вэ?",
             f"The domain of $f$ is $\\{{{S_}\\}}$, and every output is also a number of this set. For every $x$ in the domain $f(f(x)) = x$.{extra[1]} How many such functions are there?",
             n(k), [(n(w), "count-off", fb[w]) for w in a[1]], ("$f(a) = b$ бол $f(b) = a$ байх ёстой. Тоо бүр өөр дээрээ буух эсвэл нэг тоотой байраа солино. " + a[0][0] if cond is None else "$f(a) = b$ бол $f(b) = a$ байх ёстой. " + a[0][0], "If $f(a) = b$, then $f(b) = a$. Every number stays or changes places with one other number. " + a[0][1] if cond is None else "If $f(a) = b$, then $f(b) = a$. " + a[0][1]),
             ("$f(1) = 2$ бол $f(2)$ хэд байх вэ?", "If $f(1) = 2$, what is $f(2)$?"),
             [f"Eq({ {(3, None): '1+3', (4, None): '1+binomial(4,2)+binomial(4,2)/2', (4, 'none'): 'binomial(4,2)/2'}[(m, cond)] }, {k})"])


@X.kind("multi-step", 4, [(17, 45, 87), (8, 44, 98), (13, 73, 118)])
def _(a, b, c):
    p, q = b - a, c - b
    g = math.gcd(p, q)
    assert g == max(d for d in range(1, 200) if (b - a) % d == 0 and (c - a) % d == 0)
    small = next(t for t in range(2, 50) if g % t == 0)
    return P(f"Арифметик прогрессийн бүх гишүүн бүхэл тоо. ${a}$, ${b}$, ${c}$ гурав гурвуулаа түүний гишүүд, зэргэлдээ байх албагүй. Ялгавар $d$-ийн хамгийн их боломжит утгыг олоорой.",
             f"All terms of an arithmetic sequence are whole numbers. The three numbers ${a}$, ${b}$, ${c}$ are all among its terms, but need not be neighbours. Find the greatest possible value of the difference $d$.",
             n(g), [(n(p), "arith", (f"${b}$-аас ${p}$-аар явахад ${c}$-д хүрэхгүй.".replace(f"${b}$-аас", W(b, "abl")).replace(f"${p}$-аар", W(p, "ins")).replace(f"${c}$-д", W(c, "dat")), f"Steps of ${p}$ from ${b}$ do not reach ${c}$.")), (n(Q(g, small)), "count-off", ("Энэ болно, гэхдээ түүнээс их ялгавар бий.", "This works, but a greater difference works too.")), (n(q), "arith", (f"${a}$-аас ${q}$-аар явахад ${b}$-д хүрэхгүй.".replace(f"${a}$-аас", W(a, "abl")).replace(f"${q}$-аар", W(q, "ins")).replace(f"${b}$-д", W(b, "dat")), f"Steps of ${q}$ from ${a}$ do not reach ${b}$.")), (n(1), "count-off", ("Энэ болно, гэхдээ түүнээс их ялгавар бий.", "This works, but a greater difference works too."))],
             (f"${b} - {a} = {p}$ ба ${c} - {b} = {q}$ хоёул $d$-д хуваагдана. ${p}$ ба {W(q, 'gen')} хамгийн их ерөнхий хуваагч ${g}$. $d = {g}$ үед ${a}$-аас эхлэн ${p // g}$ алхмаар ${b}$, цааш ${q // g}$ алхмаар ${c}$ гарна.".replace(f"${a}$-аас", W(a, "abl")), f"Both ${b} - {a} = {p}$ and ${c} - {b} = {q}$ are multiples of $d$. The greatest common divisor of ${p}$ and ${q}$ is ${g}$. With $d = {g}$ it takes ${p // g}$ steps from ${a}$ to ${b}$ and ${q // g}$ more to ${c}$."),
             ("Хоёр гишүүний ялгаа $d$-д бүхлээр хуваагдана.", "The gap between two terms is a whole number of times $d$."),
             [f"Eq(gcd({p}, {q}), {g})"])


@X.kind("multi-step", 4, [((2, 3, 5), (8, 9, 11)), ((2, 3, 5), (7, 12, 13)), ((2, 3, 7), (9, 10, 13))])
def _(pr_, v):
    a, b, c = pr_
    fa, fb, fc = Q(v[0] + v[1] - v[2], 2), Q(v[0] + v[2] - v[1], 2), Q(v[1] + v[2] - v[0], 2)
    assert fa + fb == v[0] and fa + fc == v[1] and fb + fc == v[2] and all(t.q == 1 for t in (fa, fb, fc))
    s = sum(v)
    N = a * b * c
    return P(f"Бүх натурал $m$, $k$-д $f(m \\cdot k) = f(m) + f(k)$. $f({a * b}) = {v[0]}$, $f({a * c}) = {v[1]}$, $f({b * c}) = {v[2]}$ бол $f({N})$ утгыг олоорой.",
             f"For all natural numbers $m$ and $k$, $f(m \\cdot k) = f(m) + f(k)$. Given $f({a * b}) = {v[0]}$, $f({a * c}) = {v[1]}$, $f({b * c}) = {v[2]}$, find $f({N})$.",
             n(s // 2), [(n(s), "halfway", (f"Энэ нь $f({N}^2)$. Анхны тоо бүр хоёр удаа орсон.", f"That is $f({N}^2)$. Every prime was used twice.")), (n(v[0] * v[1]), "arith", ("Гаралтуудыг үржүүлэхгүй, нэмнэ.", "The outputs are added, not multiplied.")), (n(v[1] + v[2]), "arith", (f"${a * c} \\cdot {b * c}$ нь ${N}$ биш.", f"${a * c} \\cdot {b * c}$ is not ${N}$.")), (n(v[0] + v[1]), "arith", (f"${a * b} \\cdot {a * c}$ нь ${N}$ биш.", f"${a * b} \\cdot {a * c}$ is not ${N}$."))],
             (f"${a * b} \\cdot {a * c} \\cdot {b * c} = {N}^2$ тул $f({N}^2) = {v[0]} + {v[1]} + {v[2]} = {s}$. Нөгөө талаас $f({N} \\cdot {N}) = 2f({N})$. Иймд $f({N}) = {s // 2}$.", f"Since ${a * b} \\cdot {a * c} \\cdot {b * c} = {N}^2$, $f({N}^2) = {v[0]} + {v[1]} + {v[2]} = {s}$. But $f({N} \\cdot {N}) = 2f({N})$. So $f({N}) = {s // 2}$."),
             ("Өгсөн гурван оролтыг үржүүлбэл ямар тоо гарах вэ?", "What do you get when you multiply the three given inputs?"),
             [f"Eq({a * b}*{a * c}*{b * c}, {N}**2)", f"Eq({fa}+{fb}+{fc}, {s // 2})"])


@X.kind("figure", 4, [(8, 40), (6, 50), (10, 43)])
def _(m, N):
    p = 0
    path = [0]
    for i in range(1, N + 1):
        p = (p + i) % m
        path.append(p)
    T = N * (N + 1) // 2
    assert p == T % m
    pts, obj = {"O": (0, 0)}, [circle("O", 2)]
    for i in range(m):
        t = math.radians(90 - 360 * i / m)
        pts |= {f"p{i}": (2 * math.cos(t), 2 * math.sin(t)), f"n{i}": (2.42 * math.cos(t), 2.42 * math.sin(t))}
        obj += [circle(f"p{i}", 0.09, fill=True), note(f"n{i}", i)]
    return P(f"Тойрог дээрх ${m}$ цэгийг зурагт үзүүлснээр $0$-ээс ${m - 1}$ хүртэл дугаарлав. Чулуу $0$ цэг дээр байна. Түүнийг цагийн зүүний дагуу эхлээд $1$, дараа нь $2$, дараа нь $3$ цэгээр гэх мэтээр зөөнө. ${N}$ зөөлтийн дараа чулуу хэд дугаартай цэг дээр байх вэ?",
             f"The ${m}$ points on a circle are numbered from $0$ to ${m - 1}$ as in the figure. A stone lies on point $0$. It is moved clockwise by $1$ point, then by $2$, then by $3$ points and so on. What is the number of the point where the stone lies after ${N}$ moves?",
             n(p), [(n(N % m), "arith", (f"Энэ нь зөвхөн сүүлийн зөөлтийг тооцсон. Бүх зөөлтийн нийлбэр хэрэгтэй.", f"This uses only the last move. The sum of all the moves is needed.")), (n(path[N - 1]), "steps", ("Энэ нь нэг зөөлт дутуу үеийн байрлал.", "That is the position one move earlier.")), (n(path[N - 2]), "steps", ("Энэ нь хоёр зөөлт дутуу үеийн байрлал.", "That is the position two moves earlier.")), (n((p + N + 1) % m), "steps", ("Нэг зөөлт илүү хийжээ.", "One move too many was made.")), (n((p + 1) % m), "arith"), (n((p + 2) % m), "arith")],
             (f"Нийт $1 + 2 + \\ldots + {N}$ цэгээр явна. Хоёр захаас нь хослуулбал хос бүрийн нийлбэр ${N + 1}$, тиймээс нийлбэр ${F(f'{N} \\cdot {N + 1}', 2)} = {T}$. ${T} = {m} \\cdot {T // m}" + (f" + {p}" if p else "") + f"$ тул чулуу ${p}$ дугаартай цэг дээр байна.", f"In all it moves $1 + 2 + \\ldots + {N}$ points. Pairing from the two ends, every pair adds to ${N + 1}$, so the sum is ${F(f'{N} \\cdot {N + 1}', 2)} = {T}$. Since ${T} = {m} \\cdot {T // m}" + (f" + {p}" if p else "") + f"$, the stone is on point ${p}$."),
             (f"Бүтэн тойрог бүр ${m}$ цэг. Нийт хэдэн цэгээр явсныг олоорой.", f"A full turn is ${m}$ points. Find how many points it moves in all."),
             [f"Eq(Mod({N}*{N + 1}/2, {m}), {p})"], fig=geo_fig(pts, obj, height=190))


PARTS = [A, B, C, D, E, G_, M_, H, X]
