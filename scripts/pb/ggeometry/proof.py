# -*- coding: utf-8 -*-
"""Geometry · Reasoning and proof.

Skill: move from a pattern to a conjecture, kill a false claim with one
counterexample, read an "if, then" statement and its converse, chain rules
into a forced conclusion, and give the line and the reason of a proof about
equations, segments and angles.
What goes wrong: a few cases taken for a proof, a counterexample that does not
meet the hypothesis, a true statement read backwards, a fact read off the
picture, division by an expression that is zero, the claim used in its own proof.
Can do it: complete, order and check a two-column proof, and decide whether
the given facts are enough.
"""
import math
import re
from itertools import combinations, permutations, product

import sympy as sp

from bank_kit import WHY, P, Part, Q, W, ang, circle, geo_fig, lin, note, polygon, seg, table

UNIT, PREFIX = "reasoning-and-proof", "geo-pf"
TITLE = ("Сэтгэхүй ба баталгаа", "Reasoning & Proof")
BLURB = ("Зүй тогтлоос таамаглал дэвшүүлэх, эсрэг жишээ олох, «хэрэв, тэгвэл» өгүүлбэр ба түүний урвууг шалгах, алгебр, хэрчим, өнцгийн баталгааг алхам алхмаар гүйцээх.",
         "Making conjectures from patterns, finding counterexamples, testing if-then statements and their converses, and completing proofs about equations, segments and angles step by step.")
MASTERY = {
    "skill": ("Таамаглалыг эсрэг жишээгээр няцаах, эсвэл үндэслэлтэй алхмуудаар баталж, баталгааны мөр бүрийн үндэслэлийг нэрлэнэ.",
              "Disprove a conjecture with a counterexample or prove it in justified steps, naming the reason for every line."),
    "mistakes": [
        ("Хэдхэн жишээг баталгаа гэж үзэх.", "Taking a few examples for a proof."),
        ("Нөхцөлд нь таарахгүй тоог эсрэг жишээ гэж авах.", "Offering a counterexample that does not meet the hypothesis."),
        ("Үнэн өгүүлбэрийн урвууг шалгалгүй үнэн гэж үзэх.", "Assuming the converse of a true statement is true."),
        ("Зургаас харагдаж байгааг өгсөн баримт гэж үзэх.", "Treating what the picture looks like as a given fact."),
        ("Тэг байж болох илэрхийлэлд хуваах.", "Dividing by an expression that can be zero."),
    ],
    "canDo": ("Хоёр баганат баталгааг гүйцээж, мөрүүдийг нь эрэмбэлж, анхны буруу мөрийг олж, өгсөн баримт хүрэлцэх эсэхийг шийднэ.",
              "Complete and order a two-column proof, find its first wrong line, and decide whether the given facts are enough."),
}
WHY.update({
    "example-fits": ("Энэ тоонд дүгнэлт биелж байна. Тиймээс энэ нь мэдэгдлийг няцаахгүй.", "The conclusion holds for this one, so it does not disprove the claim."),
    "hypothesis-missed": ("Энэ тоо нөхцөлд таарахгүй. Эсрэг жишээ нөхцөлийг заавал хангана.", "This one does not meet the hypothesis. A counterexample must meet it."),
    "not-smallest": ("Энэ нь хамгийн бага нь биш. Бага тоонуудыг дахин шалгаарай.", "This is not the smallest one. Check the smaller numbers again."),
    "converse": ("Өгүүлбэрийг урвуугаар нь уншжээ. Нөхцөл ба дүгнэлтийг солиход өөр мэдэгдэл болно.", "That reads the statement backwards. Swapping the two parts gives a different claim."),
    "half-list": ("Жагсаалт дутуу байна. Үлдсэнийг нь мөн шалгаарай.", "The list is not complete. Check the rest as well."),
    "too-many": ("Илүү зүйл орсон байна. Нэг бүрчлэн шалгаарай.", "Something extra is on the list. Check each one."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "line-ok": ("Энэ мөр зөв. Мөр бүрийг өмнөх мөрөөс нь гарч байгаа эсэхээр шалгаарай.", "This line is sound. Test each line against the one before it."),
    "later-line": ("Энэ мөр өмнөх мөрөөсөө зөв гарсан. Алдаа түүнээс өмнө гарчээ.", "This line does follow from the one before it. The error came earlier."),
    "wrong-name": ("Энэ чанар өөр үйлдлийн тухай. Өмнөх мөр яаж өөрчлөгдсөнийг хараарай.", "That property is about another operation. Look at how the line before it changed."),
    "wrong-order": ("Мөр бүр зөвхөн өмнө нь бичсэн зүйлээс гарах ёстой. Энэ дараалалд тэгж чадахгүй.", "Each line may use only what is written before it. That fails in this order."),
    "whole-half": ("Бүтэн ба хагасыг сольжээ.", "The whole and the half are mixed up."),
    "other-value": ("$x$-ийн утга биш, өөр хэмжигдэхүүн олжээ.", "That is another quantity, not the value of $x$."),
    "pattern-few": ("Цөөн тохиолдлоос гаргасан таамаглал энд биелэхгүй.", "The guess from the first few cases fails here."),
    "sign": ("Нэг тэмдгийг алджээ.", "A sign was lost."),
})


# --- helpers ----------------------------------------------------------------
def tb(head, rows):
    """A bilingual table: every cell a string or a (mn, en) pair. Returns (mn, en)."""
    p = lambda c, k: c[k] if isinstance(c, tuple) else c
    return tuple(table([p(c, k) for c in head], [[p(c, k) for c in r] for r in rows]) for k in (0, 1))


def proof(rows):
    """rows = [(statement, reason), …] numbered from 1."""
    return tb([("Мөр", "Line"), ("Өгүүлбэр", "Statement"), ("Үндэслэл", "Reason")], [(f"${i}$", *r) for i, r in enumerate(rows, 1)])


def lines(rows, head=("Өгүүлбэр", "Statement")):
    return tb([("№", "No."), head], [(f"${i}$", r) for i, r in enumerate(rows, 1)])


GIVEN = ("өгсөн", "given")
n = lambda v: f"${v}$"
deg = lambda v: f"${v}^\\circ$"
lst = lambda xs: ", ".join(f"${x}$" for x in xs)
minus = lambda t: t.replace("-", "−")


def at(d, r=4.0):
    return (r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))


def rays(dirs, arcs=(), r=4.0, height=190):
    """Rays from O: dirs = {letter: degrees}. arcs = [(from, to, label or None, kw)]."""
    pts = {"O": (0, 0), **{k: at(d, r) for k, d in dirs.items()}}
    return geo_fig(pts, [*[seg("O", k) for k in dirs], *[ang("O", a, b, l, **kw) for a, b, l, kw in arcs]], show=list(pts), height=height)


def onseg(pos, marks=(), height=95):
    """Points on one straight line; marks = [(from, to, label or None, kw)]."""
    k = 10 / (max(pos.values()) - min(pos.values()))
    pts = {a: (x * k, 0) for a, x in pos.items()}
    order = sorted(pos, key=pos.get)
    done = {(a, b) for a, b, *_ in marks}
    return geo_fig(pts, [*[seg(a, b) for a, b in zip(order, order[1:]) if (a, b) not in done], *[seg(a, b, l, **kw) for a, b, l, kw in marks]], show=order, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Зүй тогтол ба таамаглал", "Patterns and conjectures"),
         ("Эхний тохиолдлуудаас зүй тогтлыг олж, таамаглалаа дараагийн тохиолдол дээр шалгана.", "Find the pattern in the first cases and test your conjecture on the next one."),
         ("Зураг, хүснэгт, дарааллын зүй тогтлоос дүрэм гаргаж хэрэглэх.", "Find a rule from the pattern in a figure, a table or a sequence, and use it."),
         ("Нэг тохиолдлоос дараагийнх руу юу нэмэгдэж байгааг хараарай.", "Look at what is added from one case to the next."))


def sticks(k):
    """Three figures side by side; returns the figure and the number of sticks in each."""
    pts, objs, cnt, x0, h = {}, [], [], 0.0, 3 ** .5 / 2
    key = lambda p: (round(p[0], 3), round(p[1], 3))
    for f in (1, 2, 3):
        E, V = set(), {}
        for j in range(f):
            if k == 4:
                poly = [(j, 0), (j + 1, 0), (j + 1, 1), (j, 1)]
            elif k == 3:
                poly = [(j / 2, 0), (j / 2 + 1, 0), (j / 2 + .5, h)] if j % 2 == 0 else [(j / 2, h), (j / 2 + 1, h), (j / 2 + .5, 0)]
            else:
                cx = j * 2 * h * .62 + h * .62
                poly = [(cx + .62 * math.cos(math.radians(a)), .62 + .62 * math.sin(math.radians(a))) for a in range(30, 390, 60)]
            for a, b in zip(poly, poly[1:] + poly[:1]):
                E.add(tuple(sorted((key(a), key(b)))))
        for a, b in sorted(E):
            ids = []
            for p in (a, b):
                i = V.setdefault(p, f"p{f}_{len(V)}")
                pts[i] = (x0 + p[0], p[1])
                ids.append(i)
            objs.append(seg(*ids))
        cnt.append(len(E))
        x0 += max(p[0] for p in V) + 1.0
    return geo_fig(pts, objs, height=110), cnt


@A.kind("figure", 1, [(4, 20), (3, 25), (6, 12)])
def _(k, m):
    fig, c = sticks(k)
    d = k - 1
    assert c == [d * i + 1 for i in (1, 2, 3)]
    nm, ins, one = {4: ("квадрат", "квадратаар", "square"), 3: ("гурвалжин", "гурвалжнаар", "triangle"), 6: ("зургаан өнцөгт", "зургаан өнцөгтөөр", "hexagon")}[k]
    r = d * m + 1
    return P(f"Зурагт шүдэнзээр хийсэн эхний гурван дүрсийг үзүүлэв. Дүрс бүр өмнөхөөсөө нэг {ins} илүү. ${m}$ дугаар дүрсэд хэдэн шүдэнз орох вэ?", f"The figure shows the first three shapes made of matchsticks. Each has one more {one} than the one before. How many matchsticks are in shape number ${m}$?",
             n(r), [(n(k * m), "pattern-few", (f"Зэрэгцээ хоёр {nm} нэг шүдэнзийг хуваалцана. Түүнийг хоёр удаа тоолжээ.", f"Two neighbouring {one}s share a matchstick. It was counted twice.")), (n(d * m), "arith", ("Хамгийн эхний нэг шүдэнзийг мартжээ.", "The very first matchstick was forgotten.")), (n(d * (m - 1) + 1), "arith", ("Энэ нь өмнөх дүрсийн шүдэнзний тоо.", "That is the count for the shape before it."))],
             (f"Нэг {nm} нэмэхэд ${d}$ шүдэнз нэмэгдэнэ. $n$ дугаар дүрсэд ${d}n + 1$ шүдэнз орно. ${d} \\cdot {m} + 1 = {r}$.", f"Each new {one} adds ${d}$ matchsticks. Shape number $n$ has ${d}n + 1$ matchsticks. ${d} \\cdot {m} + 1 = {r}$."),
             ("Нэг дүрсээс дараагийнх руу хэдэн шүдэнз нэмэгдэж байна вэ?", "How many matchsticks are added from one shape to the next?"), [f"Eq({k} + ({m}-1)*{d}, {r})"], fig=fig)


@A.kind("direct", 1, [((4, 7, 12, 19, 28), 39, "a"), ((5, 7, 11, 19, 35), 67, "b"), ((40, 39, 36, 31, 24), 15, "c")])
def _(s, r, t):
    d = [b - a for a, b in zip(s, s[1:])]
    nd = r - s[-1]
    say = {"a": ("Ялгаврууд дараалсан сондгой тоонууд байна", "The differences are consecutive odd numbers"), "b": ("Ялгавар бүр өмнөхөөсөө хоёр дахин их байна", "Each difference is twice the one before"), "c": ("Дараалал буурч, хасах тоо нь дараалсан сондгой тоонууд байна", "The sequence falls, and the numbers subtracted are consecutive odd numbers")}[t]
    sq = ", ".join(map(str, s))
    op = f"{'-' if nd < 0 else '+'} {abs(nd)}"
    return P(f"${sq}, \\ldots$ дарааллын зэрэгцээ гишүүдийн ялгаврыг ажиглаж, таамаглал дэвшүүлээрэй. Таамаглалаараа дараагийн гишүүнийг бичээрэй.", f"Look at the differences between neighbouring terms of ${sq}, \\ldots$ and make a conjecture. Write the next term it gives.",
             n(r), [(n(s[-1] + d[-1]), "pattern-few", ("Сүүлийн ялгаврыг дахин хэрэглэжээ. Ялгавар өөрөө өөрчлөгдөж байна.", "The last difference was used again. The differences themselves are changing.")), (n(nd), "other-value", ("Энэ нь зөвхөн дараагийн ялгавар. Түүнийг сүүлийн гишүүн дээр нэмнэ.", "That is only the next difference. Add it to the last term.")), (n(r + 1), "arith"), (n(r - 1), "arith")],
             (f"Ялгаврууд: ${', '.join(map(str, d))}$. {say[0]}. Дараагийн ялгавар ${nd}$. ${s[-1]} {op} = {r}$.", f"The differences are ${', '.join(map(str, d))}$. {say[1]}. The next difference is ${nd}$. ${s[-1]} {op} = {r}$."),
             ("Ялгавруудыг тусад нь мөр болгож бичээрэй.", "Write the differences in a row of their own."), [f"Eq({s[-1]} + ({f'2*{d[-1]}' if t == 'b' else f'2*({d[-1]}) - ({d[-2]})'}), {r})"])


@A.kind("figure", 2, [("2, 4, 6, 8", "n(n + 1)", "n*(n+1)", "2*i", ["2n", "n^2 + 1", "2n^2"]), ("4, 8, 12, 16", "2n(n + 1)", "2*n*(n+1)", "4*i", ["4n", "4n^2", "2n^2 + 2"]), ("1, 5, 9, 13", "n(2n - 1)", "n*(2*n-1)", "4*i-3", ["4n - 3", "n^2", "n(2n + 1)"])])
def _(s, a, e, t, w):
    v = [sp.sympify(e).subs("n", i) for i in (1, 2, 3, 4)]
    T = tb(["$n$", *[n(i) for i in (1, 2, 3, 4)]], [["$S$", *map(n, v)]])
    vs = ", ".join(map(str, v))
    return P(f"${s}, \\ldots$ дарааллын эхний $n$ гишүүний нийлбэрийг $S$ гэе. Хүснэгтээс зүй тогтлыг олж, $S$-ийг $n$-ээр илэрхийлэх томьёоны таамаглал бичээрэй.{T[0]}", f"Let $S$ be the sum of the first $n$ terms of ${s}, \\ldots$. Find the pattern in the table and write a conjecture for $S$ as a formula in $n$.{T[1]}",
             f"$S = {a}$", [(f"$S = {w[0]}$", "other-value", ("Энэ нь дарааллын $n$ дэх гишүүн, нийлбэр биш.", "That is the $n$th term of the sequence, not the sum.")), (f"$S = {w[1]}$", "pattern-few", ("Томьёог хүснэгтийн бүх багана дээр шалгаарай.", "Test the formula on every column of the table.")), (f"$S = {w[2]}$", "pattern-few", ("Томьёо дор хаяж нэг баганад таарахгүй байна.", "The formula fails in at least one column."))],
             (f"$n = 1, 2, 3, 4$ үед ${a}$ илэрхийлэл ${vs}$ гэсэн утга өгнө. Хүснэгттэй таарч байна.", f"For $n = 1, 2, 3, 4$ the expression ${a}$ gives ${vs}$. This agrees with the table."),
             ("$S$ бүрийг харгалзах $n$-д хуваагаад үзээрэй.", "Divide each $S$ by its $n$."), [f"Eq(expand(Sum({t}, (i, 1, n)).doit() - ({e})), 0)"])


@A.kind("direct", 2, [(7, 50, (7, 9, 3, 1)), (3, 43, (3, 9, 7, 1)), (8, 29, (8, 4, 2, 6))])
def _(b, e, c):
    r = pow(b, e, 10)
    q, m = divmod(e, 4)
    assert c[(e - 1) % 4] == r and m
    return P(f"${b}, {b}^2, {b}^3, \\ldots$ тоонуудын сүүлийн цифрийн зүй тогтлыг олоорой. ${b}^{{{e}}}$ тооны сүүлийн цифр ямар байх вэ?", f"Find the pattern in the last digits of ${b}, {b}^2, {b}^3, \\ldots$. What is the last digit of ${b}^{{{e}}}$?",
             n(r), [(n(x), "arith", (f"Энэ цифр давталтын өөр байранд байна. {W(e, 'acc')} $4$-т хуваасан үлдэгдлийг дахин олоорой.", f"This digit sits at another place in the cycle. Find the remainder of ${e}$ divided by $4$ again.")) for x in c if x != r],
             (f"Сүүлийн цифр ${', '.join(map(str, c))}$ гэж дөрөв дөрвөөр давтагдана. ${e} = 4 \\cdot {q} + {m}$ тул давталтын эхнээс тоолоход ${m}$ {'дахь' if m in (2, 3) else 'дэх'} цифр болох ${r}$ байна.", f"The last digits repeat in fours: ${', '.join(map(str, c))}$. Since ${e} = 4 \\cdot {q} + {m}$, it is digit number ${m}$ of the cycle, which is ${r}$."),
             ("Эхний таван зэргийн сүүлийн цифрийг бичээрэй.", "Write the last digits of the first five powers."), [f"Eq(Mod({b}**{e}, 10), {r})"])


def cross4():
    """Four lines, every two crossing, no three at one point."""
    L = [((0, .5), (9, 1.3)), ((.5, 5), (8.5, 0)), ((1.5, 0), (8, 6)), ((2, 6), (4.5, -.2))]

    def x(l, k):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = *l, *k
        D = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        u, v = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
        p = ((u * (x3 - x4) - (x1 - x2) * v) / D, (u * (y3 - y4) - (y1 - y2) * v) / D)
        assert all(min(a[0], b[0]) < p[0] < max(a[0], b[0]) for a, b in (l, k)), (l, k, p)
        return p
    X = [x(a, b) for a, b in combinations(L, 2)]
    assert min(math.dist(a, b) for a, b in combinations(X, 2)) > .5, X
    pts = {f"{'ab'[i]}{j}": p for j, l in enumerate(L) for i, p in enumerate(l)}
    return geo_fig(pts, [seg(f"a{j}", f"b{j}") for j in range(4)], height=190)


@A.kind("figure", 2, [("seg", 12), ("ang", 10), ("line", 9)])
def _(t, m):
    r = m * (m - 1) // 2
    q, why, fig = {
        "seg": ((f"Зургийн шулуун дээрх $4$ цэг нийт $6$ хэрчмийн төгсгөл болно ($AB$, $AC$, $\\ldots$). Нэг шулуун дээр ${m}$ цэг байвал хэдэн хэрчим үүсэх вэ?", f"The $4$ points on the line in the figure are the endpoints of $6$ segments in all ($AB$, $AC$, $\\ldots$). How many segments are there with ${m}$ points on one line?"),
                ("Цэг бүр бусад цэг бүртэй нэг хэрчим үүсгэнэ", "Each point makes one segment with every other point"), onseg(dict(zip("ABCD", (0, 3, 5, 10))))),
        "ang": ((f"Зургийн $AOD$ нь хурц өнцөг. $O$ цэгээс гарсан $4$ цацраг $6$ өнцөг үүсгэнэ ($\\angle AOB$, $\\angle AOC$, $\\ldots$). Ийм хурц өнцөгт захын хоёрыг оруулаад нийт ${m}$ цацраг байвал хэдэн өнцөг үүсэх вэ?", f"In the figure $AOD$ is an acute angle. The $4$ rays from $O$ make $6$ angles ($\\angle AOB$, $\\angle AOC$, $\\ldots$). How many angles are there if such an acute angle has ${m}$ rays in all, counting the two outer ones?"),
                ("Цацраг бүр бусад цацраг бүртэй нэг өнцөг үүсгэнэ", "Each ray makes one angle with every other ray"), rays(dict(zip("ABCD", (8, 28, 55, 80))), height=170)),
        "line": ((f"Зургийн $4$ шулууны аль ч хоёр нь огтлолцсон бөгөөд гурав нь нэг цэгт огтлолцоогүй. Нийт $6$ огтлолцлын цэг гарчээ. Ийм ${m}$ шулуун хэдэн цэгт огтлолцох вэ?", f"In the figure every two of the $4$ lines cross and no three meet at one point. This gives $6$ crossing points. How many crossing points do ${m}$ such lines have?"),
                 ("Шулуун бүр бусад шулуун бүртэй нэг цэгт огтлолцоно", "Each line crosses every other line once"), cross4())}[t]
    return P(*q, n(r), [(n(m * (m - 1)), "arith", ("Хос бүрийг хоёр удаа тоолжээ.", "Every pair was counted twice.")), (n(m * (m + 1) // 2), "arith", ("Нэгээр илүү тооноос эхэлж нэмжээ. Өөртэй нь хослуулахгүй.", "The sum started one step too high. Nothing is paired with itself.")), (n(6 + 3 * (m - 4)), "pattern-few", ("Нэмэгдэх тоо тогтмол биш. Шинээр нэмсэн бүр өмнөх бүхэнтэй хос үүсгэнэ.", "The increase is not constant. Each new one pairs with all of the earlier ones."))],
             (f"{why[0]}: ${m} \\cdot {m-1} = {m*(m-1)}$. Хос бүр хоёр удаа тоологдсон тул $2$-т хуваана: ${m*(m-1)} \\div 2 = {r}$.", f"{why[1]}: ${m} \\cdot {m-1} = {m*(m-1)}$. Each pair is counted twice, so divide by $2$: ${m*(m-1)} \\div 2 = {r}$."),
             ("Нэгийг нэмэхэд хэдэн шинэ хос үүсэхийг бодоорой.", "Think how many new pairs appear when one more is added."), ["Eq(4*3/2, 6)", f"Eq(binomial({m}, 2), {r})"], fig=fig)


@A.kind("figure", 2, [(6, 2, 2), (5, 3, 2), (7, 3, 3)])
def _(w, h, v):
    r = (h - 1) * (v - 1) * w
    c0 = 2 if w > 5 else 1
    pts, objs = {}, []
    for c in range(w):
        for q in range(5):
            pts[f"n{q}_{c}"] = (c * 1.2, -q)
            objs.append(note(f"n{q}_{c}", q * w + c + 1))
    x, y = c0 * 1.2, -1
    pts |= {"f0": (x - .5, y - v + 1 - .47), "f1": (x + (h - 1) * 1.2 + .5, y - v + 1 - .47), "f2": (x + (h - 1) * 1.2 + .5, y + .47), "f3": (x - .5, y + .47)}
    objs.append(polygon("f0", "f1", "f2", "f3", color="accent"))
    p1 = w + c0 + 1
    p2, b, c = p1 + h - 1, p1 + (v - 1) * w, p1 + (v - 1) * w + h - 1
    assert p2 * b - p1 * c == r
    gen = f"(a + {h-1})(a + {(v-1)*w}) - a(a + {(v-1)*w+h-1}) = {r}"
    size = lambda a, b_: (f"${a}$ багана, ${b_}$ мөр хамарсан", f"covers ${a}$ columns and ${b_}$ rows")
    z = size(h, v)
    return P(f"Натурал тоонуудыг ${w}$ баганатай хүснэгтэд бичив. Зургийн хүрээ {z[0]}. Хүрээний эсрэг булангуудын тоог үржүүлж, их үржвэрээс багыг нь хасна. Хүрээг хаана ч тавьсан ижил тоо гарна. Тэр тоог олоорой.", f"The natural numbers are written in ${w}$ columns. The frame in the figure {z[1]}. Multiply the numbers in opposite corners of the frame and subtract the smaller product from the larger one. The result is the same wherever the frame is placed. Find it.",
             n(r), [(n(c - p1), "other-value", ("Энэ нь хоёр булангийн тооны ялгавар. Үржвэрүүдийн ялгаврыг асуусан.", "That is the difference of two corner numbers. The question is about the products.")), (n(h * v * w), "arith", ("Хүрээний хэмжээ биш, булангаас булан хүртэлх алхам чухал.", "What matters is the step from corner to corner, not the size of the frame.")), ("$0$", "arith", ("Хоёр үржвэр тэнцүү биш. Нэг жишээгээр бодоорой.", "The two products are not equal. Work out one case."))],
             (f"Зургийн хүрээнд ${p2} \\cdot {b} - {p1} \\cdot {c} = {p2*b} - {p1*c} = {r}$. Ерөнхийд нь зүүн дээд тоог $a$ гэвэл ${gen}$.", f"In the frame shown, ${p2} \\cdot {b} - {p1} \\cdot {c} = {p2*b} - {p1*c} = {r}$. In general, with top left number $a$, ${gen}$."),
             ("Зураг дээрх хүрээгээр бодоод, өөр байрлалд дахин шалгаарай.", "Work it out for the frame shown, then test another position."), [f"Eq(expand((a+{h-1})*(a+{(v-1)*w}) - a*(a+{(v-1)*w+h-1})), {r})"], fig=geo_fig(pts, objs, height=190))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Эсрэг жишээ", "Counterexamples"),
         ("Эсрэг жишээ нөхцөлийг хангаж, дүгнэлтийг эвдэнэ. Нэг нь хангалттай.", "A counterexample meets the hypothesis and breaks the conclusion. One is enough."),
         ("Худал мэдэгдлийг няцаах эсрэг жишээг олох.", "Find the counterexample that disproves a false claim."),
         ("Эхлээд нөхцөлийг хангадаг тохиолдлуудыг ялгаад, дүгнэлтийг нь шалгана.", "Pick out the cases that meet the hypothesis, then test the conclusion on them."))


@B.kind("stripped-drill", 1, [("$3$-т хуваагддаг тоо бүр $9$-д хуваагдана", "Every number divisible by $3$ is divisible by $9$", (14, 27, 33, 45, 50), 33, lambda k: k % 3 == 0, lambda k: k % 9 == 0, "$33 = 3 \\cdot 11$ нь $3$-т хуваагдана, харин $9$-д хуваагдахгүй.", "$33 = 3 \\cdot 11$ is divisible by $3$ but not by $9$.", ["Eq(Mod(33, 3), 0)", "Ne(Mod(33, 9), 0)"]),
                              ("Сондгой тоо бүр анхны тоо", "Every odd number is prime", (2, 13, 21, 29, 40), 21, lambda k: k % 2 == 1, sp.isprime, "$21$ сондгой, гэвч $21 = 3 \\cdot 7$ тул анхны тоо биш.", "$21$ is odd, but $21 = 3 \\cdot 7$ is not prime.", ["Eq(Mod(21, 2), 1)", "Eq(3*7, 21)"]),
                              ("Хэрэв $n$ анхны тоо бол $n + 2$ анхны тоо", "If $n$ is prime, then $n + 2$ is prime", (3, 5, 9, 11, 13), 13, sp.isprime, lambda k: sp.isprime(k + 2), "$13$ анхны тоо, харин $13 + 2 = 15 = 3 \\cdot 5$ анхны тоо биш.", "$13$ is prime, but $13 + 2 = 15 = 3 \\cdot 5$ is not.", ["isprime(13)", "Eq(13 + 2, 3*5)"])])
def _(m, e, xs, r, hyp, con, wm, we, c):
    assert [x for x in xs if hyp(x) and not con(x)] == [r]
    out = [x for x in xs if not hyp(x)]
    fit = [x for x in xs if x != r and x not in out]
    L = ",\\ ".join(map(str, xs))
    return P(f"«{m}» гэсэн мэдэгдлийг ${L}$ тоонуудын нэг нь няцаана. Тэр тоог бичээрэй.", f"One of the numbers ${L}$ disproves the claim “{e}”. Write that number.",
             n(r), [(n(out[0]), "hypothesis-missed"), *[(n(x), "example-fits") for x in fit]], (wm, we),
             ("Нөхцөлд таарах тоонуудыг эхлээд ялгаарай.", "First pick out the numbers that meet the hypothesis."), c)


@B.kind("reverse", 1, [(4, 6), (6, 9), (6, 10)])
def _(a, b):
    r = math.lcm(a, b)
    return P(f"«Хэрэв натурал тоо ${a}$ ба ${b}$ гэсэн хоёр тоонд хоёуланд нь хуваагддаг бол {W(a*b, 'dat')} хуваагдана». Энэ мэдэгдлийн хамгийн бага эсрэг жишээг олоорой.", f"“If a natural number is divisible by both ${a}$ and ${b}$, then it is divisible by ${a*b}$.” Find the smallest counterexample.",
             n(r), [(n(a * b), "example-fits"), (n(b), "hypothesis-missed", (f"Энэ тоо {W(a, 'dat')} хуваагдахгүй. Нөхцөлийн хоёр хэсэг хоёулаа биелэх ёстой.", f"This is not divisible by ${a}$. Both parts of the hypothesis must hold.")), (n(a + b), "hypothesis-missed")],
             (f"Хоёуланд нь хуваагддаг хамгийн бага натурал тоо ${r}$. ${r} < {a*b}$ тул энэ нь {W(a*b, 'dat')} хуваагдахгүй.", f"The smallest natural number divisible by both is ${r}$. Since ${r} < {a*b}$, it is not divisible by ${a*b}$."),
             ("Нөхцөлийг хангах тоонуудыг багаас нь эхлэн бичээрэй.", "List the numbers that meet the hypothesis, smallest first."), [f"Eq(ilcm({a}, {b}), {r})", f"Ne(Mod({r}, {a*b}), 0)"])


@B.kind("reverse", 2, [(5,), (11,), (17,)])
def _(k):
    v = lambda m: m * m + m + k
    assert all(sp.isprime(v(m)) for m in range(1, k - 1)) and v(k - 1) == k * k
    return P(f"$n^2 + n + {k}$ илэрхийлэл $n = 1, 2, 3$ үед ${v(1)}, {v(2)}, {v(3)}$ гэсэн анхны тоо өгнө. Анхны тоо гарахгүй хамгийн бага натурал $n$-ийг олоорой.", f"For $n = 1, 2, 3$ the expression $n^2 + n + {k}$ gives the primes ${v(1)}, {v(2)}, {v(3)}$. Find the smallest natural number $n$ for which it is not prime.",
             n(k - 1), [(n(k), "not-smallest", (f"$n = {k}$ үед утга нь {W(k, 'dat')} хуваагдах нь үнэн. Гэхдээ үүнээс бага $n$ бий.", f"At $n = {k}$ the value is indeed divisible by ${k}$, but a smaller $n$ also works.")), (n(k * k), "other-value", ("Энэ нь илэрхийллийн утга. Бодлого $n$-ийг асуусан.", "That is the value of the expression. The question asks for $n$.")), (n(k - 2), "example-fits", (f"$n = {k-2}$ үед ${v(k-2)}$ гарна. Энэ анхны тоо.", f"At $n = {k-2}$ the value is ${v(k-2)}$, which is prime."))],
             (f"$n = {k-1}$ үед $n(n + 1) + {k} = {k-1} \\cdot {k} + {k} = {k} \\cdot {k} = {k*k}$. Үүнээс бага бүх натурал $n$ үед анхны тоо гарна.", f"At $n = {k-1}$, $n(n + 1) + {k} = {k-1} \\cdot {k} + {k} = {k} \\cdot {k} = {k*k}$. Every smaller natural number $n$ gives a prime."),
             (f"$n^2 + n = n(n + 1)$. Ямар $n$ үед нийлбэр {W(k, 'dat')} хуваагдах вэ?", f"$n^2 + n = n(n + 1)$. For what $n$ is the sum divisible by ${k}$?"),
             [f"Eq(({k-1})**2 + ({k-1}) + {k}, {k*k})", *[f"isprime({v(m)})" for m in range(1, k - 1)]])


def venn(*sets):
    pts = {"a": (-1.7, 0), "b": (1.7, 0), "A_": (-4.2, 2.4), "B_": (4.2, 2.4)}
    objs = [circle("a", 2.8), circle("b", 2.8), note("A_", "A"), note("B_", "B")]
    for t, xs, x in zip("pqrs", sets, (-2.9, 0, 2.9, 5.6)):
        for j, v in enumerate(xs):
            pts[f"{t}{j}"] = (x, .8 - 1.6 * j)
            objs.append(note(f"{t}{j}", v))
    return geo_fig(pts, objs, height=180)


@B.kind("figure", 1, [(0, (12, 7), (5, 20), (9, 3), (16, 8)), (1, (4, 15), (10, 6), (21, 2), (11, 30)), (2, (18, 5), (1, 14), (8, 25), (13, 6))])
def _(t, oa, ab, ob, out):
    st = (("$A$ олонлогийн тоо бүр $B$ олонлогт орно", "Every number in the set $A$ is in the set $B$"), ("$B$ олонлогийн тоо бүр $A$ олонлогт орно", "Every number in the set $B$ is in the set $A$"), ("$A$ олонлогт ороогүй тоо бүр $B$ олонлогт орно", "Every number that is not in the set $A$ is in the set $B$"))[t]
    mid = (ab, "example-fits", ("Эдгээр тоо хоёр олонлогт хоёуланд нь орсон. Мэдэгдлийг няцаахгүй.", "These numbers are in both sets, so they do not disprove the claim."))
    r, w, why = (
        (oa, [(ob, "converse"), mid, (out, "hypothesis-missed", ("Эдгээр тоо $A$ олонлогт ороогүй тул нөхцөл биелэхгүй.", "These numbers are not in $A$, so the hypothesis fails."))], ("$A$ дотор, $B$-ийн гадна байгаа тоонууд", "The numbers inside $A$ and outside $B$")),
        (ob, [(oa, "converse"), mid, (out, "hypothesis-missed", ("Эдгээр тоо $B$ олонлогт ороогүй тул нөхцөл биелэхгүй.", "These numbers are not in $B$, so the hypothesis fails."))], ("$B$ дотор, $A$-ийн гадна байгаа тоонууд", "The numbers inside $B$ and outside $A$")),
        (out, [(ob, "example-fits", ("Эдгээр тоо $B$ олонлогт орсон тул мэдэгдэл биелж байна.", "These numbers are in $B$, so the claim holds for them.")), (oa, "hypothesis-missed", ("Эдгээр тоо $A$ олонлогт орсон тул нөхцөл биелэхгүй.", "These numbers are in $A$, so the hypothesis fails.")), mid], ("$A$ ба $B$ хоёрын аль алиных нь гадна байгаа тоонууд", "The numbers outside both $A$ and $B$")))[t]
    return P(f"Зурагт $A$ ба $B$ олонлогийн тоонуудыг үзүүлэв. «{st[0]}» гэсэн мэдэгдлийн эсрэг жишээ болох бүх тоог зургаас олж бичээрэй.", f"The figure shows the numbers in the sets $A$ and $B$. Write all the numbers in the figure that are counterexamples to “{st[1]}”.",
             lst(r), [(lst(x[0]), *x[1:]) for x in w], (f"{why[0]} нөхцөлийг хангаж, дүгнэлтийг эвдэнэ: {lst(r)}.", f"{why[1]} meet the hypothesis and break the conclusion: {lst(r)}."),
             ("Нөхцөлийг хангадаг боловч дүгнэлт нь биелэхгүй хэсгийг зургаас олоорой.", "Find the region where the hypothesis holds and the conclusion fails."), [f"Eq(Intersection(FiniteSet{r}, FiniteSet{ab}), EmptySet)"], fig=venn(oa, ab, ob, out))


@B.kind("reverse", 2, [(0,), (1,), (2,)])
def _(t):
    st = (("Хоёр гүйцээлт өнцгийн нэг нь нөгөөгөөсөө заавал их байна", "Of two complementary angles, one is always larger than the other"), ("Хоёр дүүргэгч өнцгийн нэг нь заавал мохоо байна", "Of two supplementary angles, one is always obtuse"), ("Дэлгэсэн өнцгийг гурван өнцөгт хуваавал аль нэг нь заавал $60^\\circ$-аас их байна", "If a straight angle is cut into three angles, one of them is always larger than $60^\\circ$"))[t]
    s, k, r = ((90, 2, 45), (180, 2, 90), (180, 3, 60))[t]
    w = [((90, "arith", ("Энэ нь хоёр өнцгийн нийлбэр.", "That is the sum of the two angles.")), (30, "example-fits", ("Нөгөө өнцөг нь $60^\\circ$ болж, нэг нь нөгөөгөөсөө их хэвээр байна.", "The other angle is then $60^\\circ$, so one is still larger.")), (60, "example-fits", ("Нөгөө өнцөг нь $30^\\circ$ болж, нэг нь нөгөөгөөсөө их хэвээр байна.", "The other angle is then $30^\\circ$, so one is still larger."))),
         ((45, "arith", ("Дүүргэгч өнцгийн нийлбэр $180^\\circ$, $90^\\circ$ биш.", "Supplementary angles add to $180^\\circ$, not $90^\\circ$.")), (60, "example-fits", ("Нөгөө өнцөг нь $120^\\circ$ буюу мохоо болно.", "The other angle is then $120^\\circ$, which is obtuse.")), (100, "example-fits", ("Энэ өнцөг өөрөө мохоо тул мэдэгдэл биелнэ.", "This angle is itself obtuse, so the claim holds."))),
         ((45, "arith", ("Гурван $45^\\circ$ нийлээд $180^\\circ$ болохгүй.", "Three angles of $45^\\circ$ do not make $180^\\circ$.")), (90, "example-fits", ("$90^\\circ$ нь $60^\\circ$-аас их тул мэдэгдэл биелнэ.", "$90^\\circ$ is larger than $60^\\circ$, so the claim holds.")), (30, "arith", ("Гурван өнцгийн нийлбэр $180^\\circ$ байх ёстой.", "The three angles must add to $180^\\circ$.")))][t]
    return P(f"«{st[0]}». Энэ мэдэгдэл ганцхан тохиолдолд биелэхгүй бөгөөд тэр үед өнцгүүд тэнцүү. Тэр үед өнцөг бүр хэдэн градус вэ?", f"“{st[1]}.” This claim fails in exactly one case, and in that case the angles are equal. How many degrees is each angle then?",
             deg(r), [(deg(x[0]), *x[1:]) for x in w], (f"Өнцгүүд тэнцүү бол тус бүр нь ${s}^\\circ \\div {k} = {r}^\\circ$. Энэ үед мэдэгдэл биелэхгүй.", f"If the angles are equal, each is ${s}^\\circ \\div {k} = {r}^\\circ$, and then the claim fails."),
             ("Өнцгүүдийн нийлбэр хэд вэ?", "What do the angles add to?"), [f"Eq({r}*{k}, {s})"])


SETB = [(("Бүх бодит тоо $x$-ийн хувьд $x^2 \\ge x$", "For every real number $x$, $x^2 \\ge x$"), "0 < x < 1",
         [("x < 1", "too-many", ("Сөрөг $x$-ийн квадрат эерэг тул $x$-ээс их. $x = -2$ гэж шалгаарай.", "The square of a negative $x$ is positive, so it is larger than $x$. Test $x = -2$.")), ("0 \\le x \\le 1", "too-many", ("$x = 0$ ба $x = 1$ үед хоёр тал тэнцүү тул мэдэгдэл биелнэ.", "At $x = 0$ and $x = 1$ the two sides are equal, so the claim holds.")), ("x < 0", "example-fits", ("Сөрөг $x$ үед мэдэгдэл биелнэ.", "For negative $x$ the claim holds."))],
         ("$x^2 < x$ буюу $x(x - 1) < 0$ байх $x$ хэрэгтэй. Энэ нь $0 < x < 1$.", "We need $x^2 < x$, that is, $x(x - 1) < 0$. This is $0 < x < 1$."), ["Rational(1,2)**2 < Rational(1,2)", "0**2 >= 0", "(-2)**2 >= -2"]),
        (("Хэрэв $x < 3$ бол $x^2 < 9$", "If $x < 3$, then $x^2 < 9$"), "x \\le -3",
         [("x < -3", "half-list", ("$x = -3$ үед $x^2 = 9$. Энэ нь $9$-өөс бага биш тул бас эсрэг жишээ болно.", "At $x = -3$, $x^2 = 9$, which is not less than $9$. It is a counterexample too.")), ("x \\ge 3", "hypothesis-missed", ("Эдгээр $x$ нь $x < 3$ нөхцөлийг хангахгүй.", "These $x$ do not meet the hypothesis $x < 3$.")), ("x < 0", "too-many", ("$x = -1$ үед $x^2 = 1 < 9$ тул мэдэгдэл биелнэ.", "At $x = -1$, $x^2 = 1 < 9$, so the claim holds."))],
         ("$x < 3$ бөгөөд $x^2 \\ge 9$ байх $x$ хэрэгтэй. Хоёр дахь нь $x \\le -3$ эсвэл $x \\ge 3$ үед биелэх тул $x \\le -3$.", "We need $x < 3$ and $x^2 \\ge 9$. The second holds for $x \\le -3$ or $x \\ge 3$, so $x \\le -3$."), ["(-3)**2 >= 9", "(-1)**2 < 9"]),
        (("Хэрэв $x^2 > 16$ бол $x > 4$", "If $x^2 > 16$, then $x > 4$"), "x < -4",
         [("x \\le -4", "too-many", ("$x = -4$ үед $x^2 = 16$ тул нөхцөл биелэхгүй.", "At $x = -4$, $x^2 = 16$, so the hypothesis fails.")), ("x \\le 4", "too-many", ("$x = 0$ нь $x^2 > 16$ нөхцөлийг хангахгүй.", "$x = 0$ does not meet the hypothesis $x^2 > 16$.")), ("-4 < x < 4", "hypothesis-missed", ("Эдгээр $x$ үед $x^2 < 16$ тул нөхцөл биелэхгүй.", "For these $x$, $x^2 < 16$, so the hypothesis fails."))],
         ("$x^2 > 16$ бөгөөд $x \\le 4$ байх $x$ хэрэгтэй. Эхнийх нь $x < -4$ эсвэл $x > 4$ үед биелэх тул $x < -4$.", "We need $x^2 > 16$ and $x \\le 4$. The first holds for $x < -4$ or $x > 4$, so $x < -4$."), ["(-5)**2 > 16", "Eq((-4)**2, 16)"])]


@B.kind("reverse", 3, [(0,), (1,), (2,)])
def _(t):
    st, r, w, why, chk = SETB[t]
    return P(f"«{st[0]}» гэсэн мэдэгдлийн эсрэг жишээ болох бүх бодит $x$-ийг олж, тэнцэтгэл бишээр бичээрэй.", f"Find all real numbers $x$ that are counterexamples to “{st[1]}” and write them as an inequality.",
             n(r), [(n(x[0]), *x[1:]) for x in w], why, ("Нөхцөл биелж, дүгнэлт биелэхгүй байх $x$-ийг хайна.", "Look for the $x$ for which the hypothesis holds and the conclusion fails."), chk)


ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


@B.kind("compare", 2, [(1, "$A$, $B$, $C$ нь нэг шулуун дээрх өөр өөр гурван цэг. Тэгвэл $AC + CB = AB$", "$A$, $B$ and $C$ are three different points on one line. Then $AC + CB = AB$", ("$C$ нь $A$ ба $B$-ийн хооронд байвал биелнэ, $AB$ хэрчмийн гадна байвал биелэхгүй. Жишээ нь $AB = 5$, $BC = 3$, $AC = 8$ үед $8 + 3 \\ne 5$.", "It holds when $C$ is between $A$ and $B$ and fails when $C$ is outside segment $AB$. For example, with $AB = 5$, $BC = 3$, $AC = 8$ we get $8 + 3 \\ne 5$."), ["Ne(8+3, 5)", "Eq(2+3, 5)"]),
                         (2, "Хоёр мохоо өнцөг бие биеийнхээ дүүргэгч өнцөг болно", "Two obtuse angles are supplementary", ("Мохоо өнцөг бүр $90^\\circ$-аас их тул нийлбэр нь $180^\\circ$-аас их.", "Each obtuse angle is larger than $90^\\circ$, so their sum is larger than $180^\\circ$."), ["Eq(90 + 90, 180)"]),
                         (0, "Хоёр хамар өнцгийн биссектрисүүд тэгш өнцөг үүсгэнэ", "The bisectors of two angles in a linear pair make a right angle", ("Хамар өнцгүүдийн нийлбэр $180^\\circ$. Биссектрисүүдийн хоорондох өнцөг нь хоёр хагасын нийлбэр буюу $180^\\circ \\div 2 = 90^\\circ$.", "The angles in a linear pair add to $180^\\circ$. The angle between the bisectors is the sum of the two halves, $180^\\circ \\div 2 = 90^\\circ$."), ["Eq(180/2, 90)", "Eq(simplify(x/2 + (180-x)/2), 90)"])])
def _(i, m, e, why, chk):
    f = {0: ("Энэ мэдэгдэл худал болох тохиолдол байхгүй. Ерөнхийд нь баталж болно.", "There is no case where this claim fails. It can be proved in general."), 1: ("Биелэх ба биелэхгүй хоёр өөр байрлал бий. Хоёуланг нь зурж үзээрэй.", "There is a position where it holds and another where it fails. Draw both."), 2: ("Биелэх ганц ч тохиолдол байхгүй. Хоёр өнцгийн нийлбэрийг бодоорой.", "There is not a single case where it holds. Think about the sum of the angles.")}[i]
    return P(f"«{m}». Энэ мэдэгдэл хэзээ үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн үгсийн нэгээр хариулаарай.", f"“{e}.” Is this true always, sometimes or never?",
             ASN[i], [*[(ASN[j], "example-fits", f) for j in range(3) if j != i], (("мэдэх боломжгүй", "it cannot be known"), "example-fits", ("Тодорхойлолт хэрэглэвэл хариулт гарна.", "The definitions are enough to decide."))],
             why, ("Мэдэгдэл биелэх зураг, биелэхгүй зураг хоёрыг зурж үзээрэй.", "Try to draw a case where it holds and a case where it fails."), chk)


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Нөхцөлт өгүүлбэр ба урвуу нь", "Conditional statements and converses"),
         ("«Хэрэв нөхцөл бол дүгнэлт» өгүүлбэр нөхцөл биелээд дүгнэлт биелээгүй үед л худал.", "“If hypothesis, then conclusion” is false only when the hypothesis holds and the conclusion fails."),
         ("Нөхцөлт өгүүлбэр, түүний урвуу ба эсрэг урвуу үнэн эсэхийг шалгах.", "Test whether a conditional statement, its converse and its contrapositive are true."),
         ("Урвуу өгүүлбэр: «Хэрэв дүгнэлт бол нөхцөл». Түүнийг тусад нь шалгана.", "The converse: “If conclusion, then hypothesis”. It is tested on its own."))
YN = {1: ("тийм", "yes"), 0: ("үгүй", "no")}
RULES = [(("Дасгалжуулагч «Хэрэв бороо орвол дасгал танхимд болно» гэж амлав", "The coach promised, “If it rains, training will be indoors”"), (("Өдөр", "Day"), ("Бороо орсон уу?", "Did it rain?"), ("Танхимд болсон уу?", "Was it indoors?")), ("Амлалт зөрчигдсөн өдрийн дугаарыг бичээрэй.", "Write the number of the day on which the promise was broken.")),
         (("Музейн дүрэм: «Хэрэв хүүхэд $7$ нас хүрээгүй бол үнэгүй орно»", "A museum has a rule: “If a child is under $7$, entry is free”"), (("Хүүхэд", "Child"), ("Нас", "Age"), ("Үнэгүй орсон уу?", "Was entry free?")), ("Дүрэм зөрчигдсөн хүүхдийн дугаарыг бичээрэй.", "Write the number of the child for whom the rule was broken.")),
         (("Дэлгүүр «Хэрэв захиалга $50\\,000$ төгрөгөөс их бол хүргэлт үнэгүй» гэж амлав", "A shop promises, “If an order is over $50\\,000$ tugriks, delivery is free”"), (("Захиалга", "Order"), ("Дүн, төгрөг", "Amount, tugriks"), ("Хүргэлт үнэгүй байсан уу?", "Was delivery free?")), ("Амлалт зөрчигдсөн захиалгын дугаарыг бичээрэй.", "Write the number of the order for which the promise was broken."))]


@C.kind("figure", 1, [(0, [(1, 1), (0, 1), (0, 0), (1, 0), (1, 1)]), (1, [("4", 1), ("6", 0), ("9", 0), ("8", 1), ("5", 1)]), (2, [("62\\,000", 1), ("35\\,000", 0), ("48\\,000", 1), ("20\\,000", 0), ("71\\,000", 0)])])
def _(t, rows):
    st, hd, ask = RULES[t]
    hyp = [bool(a) if t == 0 else int(a) < 7 if t == 1 else int(a.replace("\\,", "")) > 50000 for a, _ in rows]
    con = [bool(b) for _, b in rows]
    bad = [i + 1 for i in range(5) if hyp[i] and not con[i]]
    assert len(bad) == 1
    pick = lambda h, c: next(i + 1 for i in range(5) if (hyp[i], con[i]) == (h, c))
    T = tb(hd, [(n(i), YN[a] if t == 0 else n(a), YN[b]) for i, (a, b) in enumerate(rows, 1)])
    a = str(rows[bad[0] - 1][0]).replace("\\,", "")
    return P(f"{st[0]}. {ask[0]}{T[0]}", f"{st[1]}. {ask[1]}{T[1]}",
             n(bad[0]), [(n(pick(False, True)), "converse", ("Энд нөхцөл биелээгүй. Ийм тохиолдлын тухай юу ч амлаагүй тул зөрчил биш.", "Here the hypothesis fails. Nothing was promised for such a case, so it is not a breach.")), (n(pick(False, False)), "hypothesis-missed", ("Энд нөхцөл биелээгүй тул дүрэм үйлчлэхгүй.", "Here the hypothesis fails, so the rule does not apply.")), (n(pick(True, True)), "example-fits", ("Энд нөхцөл ч, дүгнэлт ч биелсэн.", "Here both the hypothesis and the conclusion hold."))],
             (f"${bad[0]}$ дугаарт л нөхцөл биелсэн атлаа дүгнэлт биелээгүй.", f"Only in number ${bad[0]}$ does the hypothesis hold while the conclusion fails."),
             ("Нөхцөл биелсэн мөрүүдийг эхлээд тэмдэглээрэй.", "First mark the rows where the hypothesis holds."), [{0: "Eq(Implies(True, False), False)", 1: f"{a} < 7", 2: f"{a} > 50000"}[t]])


@C.kind("reverse", 1, [("x = 6", "x^2 = 36", 6, -6, "x**2 - 36", 36, 12), ("x = 3", "x^2 - 2x = 3", 3, -1, "x**2 - 2*x - 3", 1, -3), ("x = 4", "|x - 1| = 3", 4, -2, "Abs(x-1) - 3", -4, 2)])
def _(p, q, a, r, f, w1, w2):
    miss = (f"$x$-ийн энэ утга ${q}$ тэгшитгэлийг хангахгүй.", f"This value of $x$ does not satisfy ${q}$.")
    return P(f"«Хэрэв ${p}$ бол ${q}$» гэсэн өгүүлбэр үнэн. Түүний урвуу өгүүлбэрийг няцаах $x$-ийн утгыг олоорой.", f"The statement “If ${p}$, then ${q}$” is true. Find the value of $x$ that disproves its converse.",
             n(r), [(n(a), "example-fits", (f"${p}$ үед урвуу өгүүлбэрийн дүгнэлт биелнэ.", f"At ${p}$ the conclusion of the converse holds.")), (n(w1), "hypothesis-missed", miss), (n(w2), "hypothesis-missed", miss)],
             (f"Урвуу нь: «Хэрэв ${q}$ бол ${p}$». ${q}$ тэгшитгэл хоёр шийдтэй: ${a}$ ба ${r}$. $x = {r}$ нь урвуугийн нөхцөлийг хангах боловч дүгнэлтийг нь эвдэнэ.", f"The converse is “If ${q}$, then ${p}$”. The equation ${q}$ has two solutions, ${a}$ and ${r}$. The value $x = {r}$ meets the hypothesis of the converse but breaks its conclusion."),
             (f"${q}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${q}$."), [f"Eq(({f}).subs(x, {r}), 0)", f"Eq(({f}).subs(x, {a}), 0)", f"Ne(({f}).subs(x, {w1}), 0)", f"Ne(({f}).subs(x, {w2}), 0)"])


@C.kind("multi-step", 2, [(10, 5, 50), (12, 4, 100), (9, 3, 60)])
def _(a, b, N):
    c, d = N // b, N // a
    r = c - d
    return P(f"«Хэрэв тоо {W(a, 'dat')} хуваагддаг бол {W(b, 'dat')} хуваагдана». Энэ өгүүлбэр үнэн, харин урвуу нь худал. $1$-ээс ${N}$ хүртэлх натурал тоонуудын хэд нь урвуу өгүүлбэрийн эсрэг жишээ болох вэ?", f"“If a number is divisible by ${a}$, then it is divisible by ${b}$.” This statement is true but its converse is false. How many of the natural numbers from $1$ to ${N}$ are counterexamples to the converse?",
             n(r), [(n(c), "too-many", (f"Энэ нь {W(b, 'dat')} хуваагддаг бүх тооны тоо ширхэг. Тэдгээрийн зарим нь {W(a, 'dat')} бас хуваагдана.", f"That counts every multiple of ${b}$. Some of them are divisible by ${a}$ as well.")), (n(d), "example-fits", (f"Эдгээр тоо {W(a, 'dat')} хуваагдана. Тэдгээрт урвуу өгүүлбэр биелнэ.", f"That counts the multiples of ${a}$. The converse holds for them.")), (n(N - c), "hypothesis-missed", (f"Эдгээр тоо {W(b, 'dat')} хуваагдахгүй тул урвуу өгүүлбэрийн нөхцөлийг хангахгүй.", f"These numbers are not divisible by ${b}$, so they do not meet the hypothesis of the converse.")), (n(c + d), "arith")],
             (f"Эсрэг жишээ нь {W(b, 'dat')} хуваагддаг боловч {W(a, 'dat')} хуваагддаггүй тоо. ${c} - {d} = {r}$.", f"A counterexample is divisible by ${b}$ but not by ${a}$. There are ${c} - {d} = {r}$ of them."),
             ("Урвуу өгүүлбэрийг бүтнээр нь бичээд, түүнийг юу эвдэхийг бодоорой.", "Write out the converse and think what would break it."), [f"Eq(floor({N}/{b}) - floor({N}/{a}), {r})"])


@C.kind("reverse", 3, [("2x + 3", ">", ">", 4, "2*x+3", 8), ("3x - 2", "<", "<", 5, "3*x-2", 15), ("10 - 2x", ">", "<", 3, "10-2*x", 6)])
def _(e, s1, s2, k, f, w):
    a = int(sp.sympify(f).subs("x", k))
    sub = e.replace("x", f" \\cdot {k}")
    other = {4: 5, 5: 17, 3: 16}[k]
    return P(f"«Хэрэв ${e} {s1} a$ бол $x {s2} {k}$» гэсэн өгүүлбэр ч, түүний урвуу ч үнэн. $a$-г олоорой.", f"Both the statement “If ${e} {s1} a$, then $x {s2} {k}$” and its converse are true. Find $a$.",
             n(a), [(n(k), "other-value", ("Энэ нь $x$-ийн хязгаарын утга. Түүнийг илэрхийлэлд орлуулна.", "That is the boundary value of $x$. Put it into the expression.")), (n(w), "arith", ("Сул гишүүнийг мартжээ.", "The constant term was forgotten.")), (n(other), "sign")],
             (f"Хоёр тэнцэтгэл биш $x$-ийн яг ижил утгуудыг өгөх ёстой тул хязгаарын утга нь $x = {k}$. $a = {sub} = {a}$.", f"The two inequalities must describe exactly the same $x$, so the boundary is $x = {k}$. $a = {sub} = {a}$."),
             ("Өгүүлбэр ба урвуу нь хоёулаа үнэн бол хоёр тэнцэтгэл биш ижил шийдтэй.", "If both are true, the two inequalities have the same solutions."), [f"Eq(({f}).subs(x, {k}), {a})", f"(({f}) {s1} {a}).subs(x, {k + (1 if s2 == '>' else -1)})"])


@C.kind("reverse", 3, [("x > 5", "x^2 > 25", "x^2 \\le 25", "x \\le 5", "x^2 < 25", "x < 5", ["6**2 > 25", "5**2 <= 25"]), ("x = 3", "x^2 = 9", "x^2 \\ne 9", "x \\ne 3", "x^2 = -9", "x = -3", ["Eq(3**2, 9)", "Ne(4**2, 9)"]), ("x < 2", "3x < 6", "3x \\ge 6", "x \\ge 2", "3x > 6", "x > 2", ["3*1 < 6", "3*2 >= 6"])])
def _(p, q, nq, np, bq, bp, chk):
    J = lambda a, b: f"${a} \\Rightarrow {b}$"
    return P(f"«Хэрэв $P$ бол $Q$» өгүүлбэрийн эсрэг урвуу нь «Хэрэв $Q$ биелэхгүй бол $P$ биелэхгүй» байдаг. {J(p, q)} өгүүлбэрийн эсрэг урвууг мөн адил $\\Rightarrow$ тэмдгээр бичээрэй.", f"The contrapositive of “If $P$, then $Q$” is “If not $Q$, then not $P$”. Write the contrapositive of {J(p, q)} in the same way, with the sign $\\Rightarrow$.",
             J(nq, np), [(J(q, p), "converse", ("Энэ нь урвуу өгүүлбэр. Хоёр хэсгийг үгүйсгээгүй байна.", "This is the converse. The two parts were not negated.")), (J(np, nq), "wrong-order", ("Хоёр хэсгийг үгүйсгэсэн ч байрыг нь солиогүй байна.", "Both parts were negated, but they were not swapped.")), (J(bq, bp), "sign", ("Хэсгүүдийг буруу үгүйсгэжээ. Үгүйсгэл нь үлдсэн бүх тохиолдлыг хамарна.", "The parts were negated wrongly. A negation covers all the remaining cases."))],
             (f"${q}$ биелэхгүй гэдэг нь ${nq}$. ${p}$ биелэхгүй гэдэг нь ${np}$. Иймд {J(nq, np)}.", f"Not ${q}$ means ${nq}$. Not ${p}$ means ${np}$. So the contrapositive is {J(nq, np)}."),
             ("Хэсэг бүрийг тусад нь үгүйсгээд, дараа нь байрыг нь солиорой.", "Negate each part first, then swap them."), chk)


CONV = [([(("Хэрэв $M$ нь $AB$ хэрчмийн дундаж цэг бол $AM = MB$", "If $M$ is the midpoint of segment $AB$, then $AM = MB$"), 0), (("Хэрэв өнцөг тэгш бол хэмжээ нь $90^\\circ$", "If an angle is right, then its measure is $90^\\circ$"), 1), (("Хэрэв хоёр өнцөг босоо бол тэд тэнцүү", "If two angles are vertical, then they are equal"), 0), (("Хэрэв $x = 7$ бол $2x = 14$", "If $x = 7$, then $2x = 14$"), 1)],
         ("$1$: $M$ цэг $AB$ шулуунаас гадуур байж болно. $3$: тэнцүү өнцгүүд босоо байх албагүй. $2$ ба $4$ дугаарын урвуу үнэн.", "In $1$, $M$ may lie off the line $AB$. In $3$, equal angles need not be vertical. The converses of $2$ and $4$ are true."), ["Eq(2*7, 14)", "Eq(14/2, 7)"]),
        ([(("Хэрэв натурал тоо $10$-т хуваагддаг бол сүүлийн цифр нь $0$", "If a natural number is divisible by $10$, then its last digit is $0$"), 1), (("Хэрэв хоёр өнцөг хамар бол нийлбэр нь $180^\\circ$", "If two angles are a linear pair, then they add to $180^\\circ$"), 0), (("Хэрэв $B$ цэг $AC$ хэрчим дээр байвал $AB + BC = AC$", "If the point $B$ is on segment $AC$, then $AB + BC = AC$"), 1), (("Хэрэв $x = -2$ бол $x^2 = 4$", "If $x = -2$, then $x^2 = 4$"), 0)],
         ("$2$: $180^\\circ$ нийлбэртэй хоёр өнцөг тусдаа байж болно. $4$: $x = 2$ үед ч $x^2 = 4$. $1$ ба $3$ дугаарын урвуу үнэн.", "In $2$, two angles that add to $180^\\circ$ may be apart. In $4$, $x = 2$ also gives $x^2 = 4$. The converses of $1$ and $3$ are true."), ["Eq(2**2, 4)", "Eq((-2)**2, 4)"]),
        ([(("Хэрэв натурал тоо $2$ ба $3$ хоёрт хоёуланд нь хуваагддаг бол $6$-д хуваагдана", "If a natural number is divisible by both $2$ and $3$, then it is divisible by $6$"), 1), (("Хэрэв хоёр өнцөг тус бүр $45^\\circ$ бол тэд гүйцээлт өнцгүүд", "If two angles are $45^\\circ$ each, then they are complementary"), 0), (("Хэрэв $x > 5$ бол $x > 0$", "If $x > 5$, then $x > 0$"), 0), (("Хэрэв анхны тоо $2$-оос их бол сондгой", "If a prime number is greater than $2$, then it is odd"), 1)],
         ("$2$: $30^\\circ$ ба $60^\\circ$ ч гүйцээлт. $3$: $x = 1$ эерэг боловч $5$-аас их биш. $1$ дүгээрийн урвуу үнэн. $4$ дүгээрийн урвуу ч үнэн, учир нь сондгой анхны тоо бүр $2$-оос их.", "In $2$, $30^\\circ$ and $60^\\circ$ are complementary too. In $3$, $x = 1$ is positive but not greater than $5$. The converse of $1$ is true. So is that of $4$, since every odd prime is greater than $2$."), ["Eq(ilcm(2, 3), 6)", "Eq(30 + 60, 90)", "1 < 5"])]


@C.kind("figure", 3, [(0,), (1,), (2,)])
def _(t):
    rows, why, chk = CONV[t]
    r = [i + 1 for i, x in enumerate(rows) if x[1]]
    no = [i + 1 for i, x in enumerate(rows) if not x[1]]
    T = lines([x[0] for x in rows])
    return P(f"Хүснэгтийн дөрвөн өгүүлбэр бүгд үнэн. Урвуу нь мөн үнэн байх өгүүлбэрүүдийн дугаарыг бичээрэй.{T[0]}", f"All four statements in the table are true. Write the numbers of those whose converse is also true.{T[1]}",
             lst(r), [(lst(no), "converse", ("Эдгээрийн урвуу бүрд эсрэг жишээ бий.", "The converse of each of these has a counterexample.")), (lst([1, 2, 3, 4]), "converse", ("Үнэн өгүүлбэрийн урвуу худал байж болно. Нэг бүрчлэн шалгаарай.", "The converse of a true statement may be false. Test each one.")), (n(r[0]), "half-list"), (n(r[1]), "half-list")],
             why, ("Урвуу бүрд эсрэг жишээ хайгаарай.", "Look for a counterexample to each converse."), chk)


@C.kind("figure", 3, [(("A", "K", 4, 7), ("Хэрэв нэг талд нь $A$ үсэг байвал нөгөө талд нь тэгш тоо байна", "If one side shows the letter $A$, the other side shows an even number"), ("A", 7), 4, ["Eq(Mod(7, 2), 1)", "Eq(Mod(4, 2), 0)"]), (("M", "N", 9, 10), ("Хэрэв нэг талд нь $3$-т хуваагддаг тоо байвал нөгөө талд нь $M$ үсэг байна", "If one side shows a number divisible by $3$, the other side shows the letter $M$"), (9, "N"), "M", ["Eq(Mod(9, 3), 0)", "Eq(Mod(10, 3), 1)"]), (("K", "P", 3, 8), ("Хэрэв нэг талд нь $K$-аас өөр үсэг байвал нөгөө талд нь $5$-аас их тоо байна", "If one side shows a letter other than $K$, the other side shows a number greater than $5$"), ("P", 3), 8, ["3 < 5", "8 > 5"])])
def _(cards, rule, r, useless, chk):
    pts, objs = {}, []
    for i, x in enumerate(cards):
        for j, p in enumerate([(0, 0), (1.7, 0), (1.7, 2.3), (0, 2.3)]):
            pts[f"c{i}{j}"] = (i * 2.4 + p[0], p[1])
        pts[f"m{i}"] = (i * 2.4 + .85, 1.15)
        objs += [polygon(*[f"c{i}{j}" for j in range(4)]), note(f"m{i}", x)]
    free = next(x for x in cards if x not in r and x != useless)
    return P(f"Карт бүрийн нэг талд үсэг, нөгөө талд тоо бий. Зурагт дөрвөн картын харагдаж байгаа талыг үзүүлэв. Дүрэм: «{rule[0]}». Дүрэм зөрчигдсөн эсэхийг мэдэхийн тулд заавал эргүүлэх картуудыг бичээрэй.", f"Every card has a letter on one side and a number on the other. The figure shows the visible sides of four cards. The rule is “{rule[1]}”. Write the cards that must be turned over to find out whether the rule is broken.",
             lst(r), [(lst((r[0], useless)), "converse", (f"${useless}$ картын ард юу ч байсан дүрэм зөрчигдөхгүй.", f"Whatever is behind the card ${useless}$, the rule is not broken.")), (n(r[0]), "half-list", (f"${r[1]}$ картын ард байгаа зүйл бас дүрмийг зөрчиж болно.", f"What is behind the card ${r[1]}$ can break the rule too.")), (lst(cards), "too-many", ("Зарим картын ард юу ч байсан дүрэм зөрчигдөхгүй.", "For some cards nothing behind them can break the rule."))],
             (f"Нөхцөл биелээд дүгнэлт биелээгүй карт л дүрмийг зөрчинө. ${r[0]}$ картад нөхцөл биелсэн, ${r[1]}$ картад дүгнэлт биелээгүй. ${useless}$ ба ${free}$ картын ард юу ч байсан дүрэм зөрчигдөхгүй.", f"Only a card where the hypothesis holds and the conclusion fails breaks the rule. On ${r[0]}$ the hypothesis holds, and on ${r[1]}$ the conclusion fails. Whatever is behind ${useless}$ and ${free}$, the rule is not broken."),
             ("Карт бүрийн ард ямар зүйл байвал дүрэм зөрчигдөхийг бодоорой.", "For each card, think what behind it would break the rule."), chk, fig=geo_fig(pts, objs, height=110))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Дедуктив гинж", "Chains of deduction"),
         ("Дүрэм дээр баримт нэмбэл заавал үнэн байх дүгнэлт гарна. Таамаглаж болохгүй.", "A rule and a fact force a conclusion. Do not guess."),
         ("Дүрмүүдийг гинжлэн холбож, заавал үнэн байх дүгнэлтийг гаргах.", "Link rules into a chain and draw the conclusion that must be true."),
         ("$P \\Rightarrow Q$ ба $Q \\Rightarrow R$ бол $P \\Rightarrow R$. $P \\Rightarrow Q$ үнэн, $Q$ худал бол $P$ бас худал.", "If $P \\Rightarrow Q$ and $Q \\Rightarrow R$, then $P \\Rightarrow R$. If $P \\Rightarrow Q$ is true and $Q$ is false, then $P$ is false too."))


def arrows(pos, edges):
    return geo_fig({k: (x * 2.6, y * 2.6) for k, (x, y) in pos.items()}, [seg(*e, arrows=1) for e in edges], show=list(pos), height=170)


def reach(edges, s):
    out, todo = set(), [s]
    while todo:
        a = todo.pop()
        for p, q in edges:
            if p == a and q not in out:
                out.add(q)
                todo.append(q)
    return out - {s}


W3 = (("үнэн", "true"), ("худал", "false"), ("тодорхойгүй", "unknown"))
SYL = [(2, ("Дүрэм: «Хэрэв тоо $6$-гийн үржвэр бол $3$-ын үржвэр». Баримт: $n$ нь $3$-ын үржвэр. Дүгнэлт: «$n$ нь $6$-гийн үржвэр».", "Rule: “If a number is a multiple of $6$, it is a multiple of $3$.” Fact: $n$ is a multiple of $3$. Conclusion: “$n$ is a multiple of $6$.”"), ("$n = 9$ бол дүгнэлт худал, $n = 12$ бол үнэн. Баримт аль алиныг нь зөвшөөрнө.", "With $n = 9$ the conclusion is false and with $n = 12$ it is true. The fact allows both."), ("$n = 9$ ба $n = 12$ хоёрыг шалгаарай. Хариулт нь өөр өөр гарна.", "Try $n = 9$ and $n = 12$. They give different answers."), ["Eq(Mod(9, 3), 0)", "Ne(Mod(9, 6), 0)", "Eq(Mod(12, 6), 0)"]),
       (1, ("Дүрэм: «Хэрэв тоо $8$-ын үржвэр бол $4$-ийн үржвэр». Баримт: $n$ нь $4$-ийн үржвэр биш. Дүгнэлт: «$n$ нь $8$-ын үржвэр».", "Rule: “If a number is a multiple of $8$, it is a multiple of $4$.” Fact: $n$ is not a multiple of $4$. Conclusion: “$n$ is a multiple of $8$.”"), ("$n$ нь $8$-ын үржвэр байсан бол $4$-ийн үржвэр байх байсан. Энэ нь баримттай зөрчилдөнө.", "If $n$ were a multiple of $8$, it would be a multiple of $4$. That contradicts the fact."), ("Дүгнэлт үнэн гэж үзээд дүрмийг хэрэглээрэй. Баримттай зөрчилдөнө.", "Suppose the conclusion is true and use the rule. It contradicts the fact."), ["Eq(8, 4*2)", "Eq(Implies(True, False), False)"]),
       (0, ("Дүрэм: «Хэрэв тэмцээн хойшилбол тасалбарын мөнгийг буцаана». Баримт: мөнгийг буцаагаагүй бөгөөд дүрэм зөрчигдөөгүй. Дүгнэлт: «Тэмцээн хойшлоогүй».", "Rule: “If the match is postponed, the ticket money is returned.” Fact: the money was not returned, and the rule was not broken. Conclusion: “The match was not postponed.”"), ("Тэмцээн хойшилсон бол мөнгийг буцаах байсан. Буцаагаагүй тул тэмцээн хойшлоогүй.", "If it had been postponed, the money would have been returned. It was not, so the match was not postponed."), ("Дүгнэлт биелэхгүй гэж үзээд дүрмийг хэрэглээрэй. Баримттай зөрчилдөнө.", "Suppose the conclusion fails and use the rule. It contradicts the fact."), ["Eq(Implies(True, False), False)", "Implies(False, False)"])]


@D.kind("compare", 1, [(0,), (1,), (2,)])
def _(t):
    k, st, why, fb, chk = SYL[t]
    return P(f"{st[0]} Дүгнэлт үнэн үү, худал уу, тодорхойгүй юу?", f"{st[1]} Is the conclusion true, false or unknown?",
             W3[k], [*[(W3[j], "converse", fb) for j in range(3) if j != k], (("аль аль нь зэрэг", "both at once"), "converse", ("Нэг мэдэгдэл зэрэг үнэн бөгөөд худал байж болохгүй.", "One claim cannot be true and false at the same time."))],
             why, ("Дүгнэлтийг үнэн, дараа нь худал гэж үзээд баримттай зөрчилдөх эсэхийг хараарай.", "Suppose the conclusion is true, then false, and see whether either contradicts the fact."), chk)


@D.kind("figure", 2, [({"P": (0, 1), "Q": (1, 1), "R": (2, 1), "S": (1, 0), "T": (3, 1)}, ["PQ", "QR", "SR", "RT"], "Q", 1), ({"P": (0, 1), "R": (0, 0), "Q": (1, .5), "S": (2, .5), "T": (3, 0)}, ["PQ", "RQ", "QS", "TS"], "Q", 0), ({"P": (0, 0), "Q": (1, 1), "R": (2, 1.2), "S": (2, 0), "T": (3.1, 0)}, ["PQ", "QS", "RS", "ST"], "S", 0)])
def _(pos, ed, s, up):
    E_ = [tuple(e) for e in ed]
    fwd, bwd = sorted(reach(E_, s)), sorted(reach([(b, a) for a, b in E_], s))
    r, o = (fwd, bwd) if up else (bwd, fwd)
    rest = [x for x in pos if x != s and x not in r]
    nb = [x for x in r if ((s, x) if up else (x, s)) in E_]
    word = (("үнэн", "true"), ("худал", "false"))[0 if up else 1]
    back = ("Сумны эсрэг зүгт дүгнэжээ. $Q$ үнэн байх нь $P$ үнэн гэсэн үг биш.", "That goes against the arrows. $Q$ being true does not make $P$ true.") if up else ("Сумны дагуу худлыг дамжуулж болохгүй. Нөхцөл худал байхад дүгнэлт үнэн байж болно.", "Falsehood does not travel along the arrows. A conclusion may be true even if the hypothesis is false.")
    return P(f"Зургийн $P$-ээс $Q$ рүү очсон сум нь $P \\Rightarrow Q$ үнэн гэсэн үг. Бусад сум мөн адил. ${s}$ {word[0]} гэдэг нь мэдэгджээ. Өөр ямар үсгүүд заавал {word[0]} байх вэ? Бүгдийг нь бичээрэй.", f"In the figure the arrow from $P$ to $Q$ means that $P \\Rightarrow Q$ is true. The other arrows work in the same way. It is known that ${s}$ is {word[1]}. What other letters must be {word[1]}? Write all of them.",
             lst(r), [(lst(o), "converse", back), (lst(nb if len(nb) < len(r) else r[:1]), "half-list"), (lst(x for x in pos if x != s), "too-many")],
             (f"${s}$ үнэн бол сумны дагуу {lst(r)} үнэн. {lst(rest)} тухай баттай хэлэх боломжгүй.", f"If ${s}$ is true, then following the arrows {lst(r)} must be true. Nothing certain can be said about {lst(rest)}.") if up else (f"${s}$ худал бол түүнд сумаар хүрдэг {lst(r)} бүгд худал. {lst(rest)} тухай баттай хэлэх боломжгүй.", f"If ${s}$ is false, then every letter that leads to it is false: {lst(r)}. Nothing certain can be said about {lst(rest)}."),
             ("Мэдэгдэж байгаа үсгээс сумны дагуу яваарай.", "Start at the known letter and follow the arrows.") if up else ("$P \\Rightarrow Q$ үнэн, $Q$ худал бол $P$-ийн тухай юу хэлэх вэ?", "If $P \\Rightarrow Q$ is true and $Q$ is false, what can you say about $P$?"), ["Eq(Implies(True, False), False)", "Implies(True, True)"], fig=arrows(pos, E_))


@D.kind("figure", 3, [({"P": (0, 0), "Q": (0, 1), "R": (1.5, 1), "S": (1.5, 0)}, ["PQ", "QR", "RS"], "SP", ("RP", "SQ")), ({"P": (1.5, 1), "Q": (0, 0), "R": (0, 1), "S": (1.5, 0)}, ["RP", "PS", "SQ"], "QR", ("SR", "QP")), ({"P": (0, .6), "Q": (1.2, 1.2), "S": (1.2, 0), "R": (2.4, .6)}, ["PQ", "QR", "PS", "SR"], "RP", ("RQ", "QS"))])
def _(pos, ed, r, mid):
    E_ = [tuple(e) for e in ed]
    full = [a + b for a, b in permutations(pos, 2) if all(len(reach(E_ + [(a, b)], x)) == 3 for x in pos)]
    assert full == [r], full
    J = lambda e: f"${e[0]} \\Rightarrow {e[1]}$"
    fb = ("Ингэвэл зарим үсгээс бусдад хүрэх боломжгүй хэвээр үлдэнэ.", "From some letters the others still could not be reached.")
    return P("Зургийн сум бүр үнэн өгүүлбэр: $X$-ээс $Y$ рүү очсон сум нь $X \\Rightarrow Y$. Ганц өгүүлбэр нэмж баталбал аль ч үсгээс бусад бүх үсэг гардаг болно. Тэр өгүүлбэрийг $X \\Rightarrow Y$ хэлбэрээр бичээрэй.", "Each arrow in the figure is a true statement: an arrow from $X$ to $Y$ means $X \\Rightarrow Y$. If just one more statement is proved, every letter will follow from every other letter. Write that statement in the form $X \\Rightarrow Y$.",
             J(r), [(J(r[::-1]), "converse", ("Энэ нь байгаа сумнуудаас аль хэдийн гарна.", "This already follows from the arrows in the figure.")), *[(J(m), "half-list", fb) for m in mid]],
             (f"Сум гараагүй үсэг нь ${r[0]}$, сум ирээгүй үсэг нь ${r[1]}$. {J(r)} нэмбэл сумнууд битүү тойрог үүсгэж, аль ч үсгээс бүгдэд хүрнэ.", f"No arrow leaves ${r[0]}$ and no arrow reaches ${r[1]}$. Adding {J(r)} closes the loop, so every letter can be reached from every other."),
             ("Сум гараагүй үсэг, сум ирээгүй үсгийг олоорой.", "Find the letter no arrow leaves and the letter no arrow reaches."), [f"Eq({len(full)}, 1)"], fig=arrows(pos, E_))


def holds(cl, v):
    f = [re.sub("[a-z]", lambda m: f"v['{m[0]}']", c).replace("=", "==") for c in cl]
    return all(eval(c, {"v": v}) for c in f)


@D.kind("multi-step", 3, [("abcd", ("a + b = c + d", "a + d > b + c", "b > a"), "c < a < b < d", ("Эхний хоёр баримтаас $a - c = d - b$ ба $(a - c) + (d - b) > 0$. Тэгэхээр $a > c$, $d > b$. Гурав дахь баримтаар $b > a$.", "The first two facts give $a - c = d - b$ and $(a - c) + (d - b) > 0$. So $a > c$ and $d > b$. By the third fact, $b > a$.")),
                           ("xyzw", ("x + y = z + w", "x + w < y + z", "w > z"), "x < z < w < y", ("Эхний хоёр баримтаас $z - x = y - w$ ба $(z - x) + (y - w) > 0$. Тэгэхээр $z > x$, $y > w$. Гурав дахь баримтаар $w > z$.", "The first two facts give $z - x = y - w$ and $(z - x) + (y - w) > 0$. So $z > x$ and $y > w$. By the third fact, $w > z$.")),
                           ("pqrs", ("p + q = r + s", "q + r > p + s", "q < p"), "s < q < p < r", ("Эхний хоёр баримтаас $q - s = r - p$ ба $(q - s) + (r - p) > 0$. Тэгэхээр $q > s$, $r > p$. Гурав дахь баримтаар $q < p$.", "The first two facts give $q - s = r - p$ and $(q - s) + (r - p) > 0$. So $q > s$ and $r > p$. By the third fact, $q < p$."))])
def _(v, cl, r, steps):
    sol = [dict(zip(v, t)) for t in product(range(1, 9), repeat=4) if holds(cl, dict(zip(v, t)))]
    assert {" < ".join(sorted(v, key=s.get)) for s in sol} == {r}
    L = r.split(" < ")
    j = lambda x: n(" < ".join(x))
    chk = [re.sub("[a-z]", lambda m: str(sol[0][m[0]]), c) for c in cl]
    return P(f"Дөрвөн хэрчмийн урт ${', '.join(v)}$. ${cl[0]}$, ${cl[1]}$, ${cl[2]}$ гэж мэдэгджээ. Уртуудыг багаас нь их рүү нь $<$ тэмдгээр эрэмбэлж бичээрэй.", f"Four segments have lengths ${', '.join(v)}$. It is known that ${cl[0]}$, ${cl[1]}$ and ${cl[2]}$. Write the lengths in order from smallest to largest, using $<$.",
             n(r), [(j(L[::-1]), "wrong-order", ("Эрэмбэ эсрэгээрээ байна.", "The order is reversed.")), (j([L[0], L[2], L[1], L[3]]), "wrong-order", (f"Энэ эрэмбэ ${cl[2]}$ баримттай зөрчилдөнө.", f"This order contradicts ${cl[2]}$.")), (j([L[1], L[0], L[3], L[2]]), "wrong-order", ("Эхний хоёр баримттай зөрчилдөж байна. Ялгавруудыг жишээрэй.", "This contradicts the first two facts. Compare the differences."))],
             (f"{steps[0]} Иймд ${r}$.", f"{steps[1]} So ${r}$."), ("Тэнцэтгэлийг хоёр ялгаврын тэнцэтгэл болгож бичээрэй.", "Rewrite the equation as an equality of two differences."),
             [f"Eq({c.split('=')[0]}, {c.split('=')[1]})" if "=" in c else c for c in chk])


BOX = [("нэг", "one label is", 1, (("Шагнал энд байна", "The prize is here"), ("Шагнал энд байхгүй", "The prize is not here"), ("Шагнал $1$ дүгээр хайрцагт байхгүй", "The prize is not in box $1$")), (lambda p: p == 1, lambda p: p != 2, lambda p: p != 1), 2),
       ("нэг", "one label is", 1, (("Шагнал $2$ дугаар хайрцагт байна", "The prize is in box $2$"), ("Шагнал энд байхгүй", "The prize is not here"), ("Шагнал энд байхгүй", "The prize is not here")), (lambda p: p == 2, lambda p: p != 2, lambda p: p != 3), 3),
       ("хоёр", "two labels are", 2, (("Шагнал $3$ дугаар хайрцагт байхгүй", "The prize is not in box $3$"), ("Шагнал $1$ дүгээр хайрцагт байна", "The prize is in box $1$"), ("Шагнал энд байна", "The prize is here")), (lambda p: p != 3, lambda p: p == 1, lambda p: p == 3), 1)]


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    w, en, k, lab, f, r = BOX[i]
    true = {p: [j + 1 for j, g in enumerate(f) if g(p)] for p in (1, 2, 3)}
    assert [p for p in true if len(true[p]) == k] == [r]
    T = tb([("Хайрцаг", "Box"), ("Бичээс", "Label")], [(n(j), l) for j, l in enumerate(lab, 1)])
    fb = lambda p: (f"Шагнал ${p}$ дугаартай хайрцагт байвал үнэн бичээсийн тоо ${len(true[p])}$ болно.", f"If the prize is in box ${p}$, the number of true labels is ${len(true[p])}$.")
    rows = [(f"шагнал ${p}$ дугаартай хайрцагт бол үнэн бичээс нь {lst(true[p])}", f"prize in box ${p}$: true labels {lst(true[p])}") for p in (1, 2, 3)]
    return P(f"Гурван хайрцгийн нэгэнд шагнал бий. Хайрцгууд дээрх бичээсийн яг {w} нь үнэн. Шагналтай хайрцгийн дугаарыг бичээрэй.{T[0]}", f"One of three boxes holds a prize. Exactly {en} true. Write the number of the box with the prize.{T[1]}",
             n(r), [*[(n(p), "arith", fb(p)) for p in (1, 2, 3) if p != r], (("мэдэх боломжгүй", "it cannot be known"), "arith", ("Гурван тохиолдлоос зөвхөн нэг нь нөхцөлд таарна.", "Only one of the three cases fits the condition."))],
             (f"Гурван тохиолдлыг шалгая: {'; '.join(x[0] for x in rows)}. Нөхцөлд зөвхөн ${r}$ дугаартай хайрцаг таарна.", f"Check the three cases: {'; '.join(x[1] for x in rows)}. Only box ${r}$ fits the condition."), ("Шагнал хайрцаг бүрд байна гэж ээлжлэн үзээд үнэн бичээсийг тоолоорой.", "Suppose the prize is in each box in turn and count the true labels."), [f"Eq({len(true[r])}, {k})", *[f"Ne({len(true[p])}, {k})" for p in true if p != r]])


LAT = [((1, 3), 1, [(2, 2, 1), (0, 0, 4), (0, 2, 3), (0, 1, 1), (1, 1, 2), (3, 3, 3)], ("$x$-ийн баганад $1$ хаана байхыг хайна. Эхний ба гурав дахь мөрөнд $1$ аль хэдийн бий, доод нүдэнд нь $3$ байна. Иймд $x = 1$.", "Look for the place of $1$ in the column of $x$. The first and third rows already have a $1$, and the bottom cell holds $3$. So $x = 1$."), ("$x$-ийн баганад $1$ хаана байж болох вэ?", "Where can $1$ go in the column of $x$?")),
       ((3, 2), 1, [(1, 3, 4), (2, 3, 1), (3, 1, 4), (1, 1, 3), (3, 3, 2), (1, 0, 1)], ("Доод мөрөнд $4$ ба $2$ бий. Эхний нүдэнд $1$ байж болохгүй, учир нь эхний баганад $1$ бий. Иймд доод мөрийн $1$ нь $x$-ийн нүдэнд байна.", "The bottom row has $4$ and $2$. Its first cell cannot be $1$, because the first column has a $1$. So the $1$ of the bottom row is at $x$."), ("Доод мөрийн $1$ хаана байж болох вэ?", "Where can the $1$ of the bottom row go?")),
       ((1, 0), 3, [(2, 2, 2), (3, 0, 2), (1, 2, 1), (0, 1, 4), (0, 2, 3), (3, 1, 1)], ("Дээд мөрөнд $1$ ба $2$ дутуу, эхний баганад $2$ байгаа тул зүүн дээд нүд $1$. Эхний баганад $3$ ба $4$ үлдэнэ. Хоёр дахь баганад $2$ ба $3$ дутуу, гурав дахь мөрөнд $2$ байгаа тул тэр мөрийн хоёр дахь нүд $3$. Иймд тэр мөрийн эхний нүд $4$, $x = 3$.", "The top row needs $1$ and $2$, and the first column has a $2$, so the top left cell is $1$. The first column still needs $3$ and $4$. The second column needs $2$ and $3$, and the third row has a $2$, so its second cell is $3$. Then its first cell is $4$, and $x = 3$."), ("Зүүн дээд нүднээс эхлээрэй.", "Start with the top left cell."))]


@D.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    (a, b), r, cl, why, hint = LAT[i]
    ok = {g[a][b] for g in product(permutations((1, 2, 3, 4)), repeat=4) if all(g[q][c] == v for q, c, v in cl) and all(len({g[q][c] for q in range(4)}) == 4 for c in range(4))}
    assert ok == {r}, ok
    pts, objs = {}, []
    for k in range(5):
        pts |= {f"h{k}": (0, k), f"i{k}": (4, k), f"v{k}": (k, 0), f"w{k}": (k, 4)}
        objs += [seg(f"h{k}", f"i{k}"), seg(f"v{k}", f"w{k}")]
    for q, c, v in [*cl, (a, b, "x")]:
        pts[f"t{q}{c}"] = (c + .5, 3.5 - q)
        objs.append(note(f"t{q}{c}", v))
    return P("Мөр бүр, багана бүрд $1, 2, 3, 4$ тоонууд тус бүр яг нэг удаа орно. Зургийн $x$-ийг дедуктив аргаар олоорой.", "Every row and every column contains each of $1, 2, 3, 4$ exactly once. Find the $x$ in the figure by deduction.",
             n(r), [(n(v), "arith", ("Энэ тоог $x$-ийн оронд тавибал бусад нүдийг дүрмээр дүүргэж чадахгүй.", "With this number at $x$, the other cells cannot be filled by the rule.")) for v in (1, 2, 3, 4) if v != r], why, hint, [f"Eq({len(ok)}, 1)"], fig=geo_fig(pts, objs, height=170))


NUM = [(30, 40, (("Хэрэв $n$ тэгш бол $n$ нь $7$-д хуваагдана", "If $n$ is even, then $n$ is divisible by $7$"), ("Хэрэв $n$ сондгой бол $n$ нь $5$-д хуваагдана", "If $n$ is odd, then $n$ is divisible by $5$")), lambda m: (m % 2 or m % 7 == 0) and (m % 2 == 0 or m % 5 == 0), 35, ("Энд $7$-д хуваагддаг тэгш тоо алга. $5$-д хуваагддаг сондгой тоо нь $35$.", "There is no even number divisible by $7$ here. The odd one divisible by $5$ is $35$."), (30, 40, 33), ["Eq(Mod(35, 5), 0)", "Ne(Mod(30, 7), 0)", "Ne(Mod(40, 7), 0)"]),
       (40, 50, (("Хэрэв $n$ тэгш бол $n$ нь $11$-д хуваагдана", "If $n$ is even, then $n$ is divisible by $11$"), ("Хэрэв $n$ сондгой бол $n$ нь $3$-т хуваагдана", "If $n$ is odd, then $n$ is divisible by $3$"), ("Хэрэв $n$ нь $3$-т хуваагддаг бол цифрүүдийн нийлбэр нь $10$-аас их", "If $n$ is divisible by $3$, then its digit sum is greater than $10$")), lambda m: (m % 2 or m % 11 == 0) and (m % 2 == 0 or m % 3 == 0) and (m % 3 or m // 10 + m % 10 > 10), 44, ("Эхний хоёр өгүүлбэрээс $44$ эсвэл $45$ үлдэнэ. $45$ нь $3$-т хуваагдах боловч цифрүүдийн нийлбэр нь $9$. Иймд $n = 44$.", "The first two statements leave $44$ or $45$. The number $45$ is divisible by $3$, but its digit sum is $9$. So $n = 44$."), (45, 48, 42), ["Eq(Mod(44, 11), 0)", "Eq(4 + 5, 9)", "Ne(Mod(44, 3), 0)"]),
       (50, 60, (("Хэрэв $n$ анхны тоо биш бол $n$ нь $8$-д хуваагдана", "If $n$ is not prime, then $n$ is divisible by $8$"), ("Хэрэв $n$ анхны тоо бол сүүлийн цифр нь $5$-аас бага", "If $n$ is prime, then its last digit is less than $5$"), ("Хэрэв $n$ тэгш бол $n$ нь $3$-т хуваагдана", "If $n$ is even, then $n$ is divisible by $3$")), lambda m: (sp.isprime(m) or m % 8 == 0) and (not sp.isprime(m) or m % 10 < 5) and (m % 2 or m % 3 == 0), 53, ("$n$ анхны тоо биш бол $n = 56$, анхны тоо бол $n = 53$ үлдэнэ. $56$ тэгш боловч $3$-т хуваагдахгүй. Иймд $n = 53$.", "If $n$ is not prime, $n = 56$. If it is prime, $n = 53$. The number $56$ is even but not divisible by $3$. So $n = 53$."), (56, 59, 54), ["isprime(53)", "Eq(Mod(56, 8), 0)", "Ne(Mod(56, 3), 0)"])]


@D.kind("reverse", 3, [(0,), (1,), (2,)])
def _(i):
    lo, hi, st, f, r, why, w, chk = NUM[i]
    assert [m for m in range(lo, hi + 1) if f(m)] == [r]
    T = lines(st)
    return P(f"${lo} \\le n \\le {hi}$ байх натурал тоо $n$-ийн хувьд хүснэгтийн бүх өгүүлбэр үнэн. $n$-ийг олоорой.{T[0]}", f"For a natural number $n$ with ${lo} \\le n \\le {hi}$, all the statements in the table are true. Find $n$.{T[1]}",
             n(r), [(n(x), "arith", (f"${x}$ дор хаяж нэг өгүүлбэрийг зөрчинө. Нөхцөл нь биелж, дүгнэлт нь биелэхгүй өгүүлбэрийг олоорой.", f"${x}$ breaks at least one statement. Find the one whose hypothesis holds and conclusion fails.")) for x in w],
             why, ("Эхний өгүүлбэрээр хоёр тохиолдолд хувааж, тохиолдол бүрд ямар тоо үлдэхийг бичээрэй.", "Split into two cases by the first statement and list what is left in each."), chk)


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Алгебрын баталгаа", "Algebraic proof"),
         ("Мөр бүр өмнөх мөрөөс нэртэй чанараар гарна.", "Each line follows from the one before by a named property."),
         ("Тэгшитгэлийн бодолтыг баталгаа болгон бичиж, алхам бүрийг үндэслэх.", "Write the solution of an equation as a proof and justify each step."),
         ("Хоёр талд ямар үйлдэл хийснийг олоод чанарыг нь нэрлэнэ.", "See what was done to both sides, then name the property."))
PR = {"add": ("нэмэх чанар", "addition property"), "sub": ("хасах чанар", "subtraction property"), "mul": ("үржүүлэх чанар", "multiplication property"), "div": ("хуваах чанар", "division property"), "dist": ("гишүүнчлэн үржүүлэх чанар", "distributive property")}
PLIST = tuple(", ".join(v[k] for v in PR.values()) for k in (0, 1))
SUBST = ("орлуулга", "substitution")


@E.kind("recall", 1, [(["5x - 7 = 2x + 11", "3x - 7 = 11", "3x = 18", "x = 6"], ["sub", "add", "div"], 1, ("dist", "add", "div"), ("Хоёр талаас $2x$ хассан", "$2x$ was subtracted from both sides"), "Eq(5*6-7, 2*6+11)"),
                      ([r"\frac{x}{3} + 2 = 7", r"\frac{x}{3} = 5", "x = 15"], ["sub", "mul"], 2, ("div", "sub", "add"), ("Хоёр талыг $3$-аар үржүүлсэн", "Both sides were multiplied by $3$"), "Eq(15/3 + 2, 7)"),
                      (["4(x - 2) = 3x + 5", "4x - 8 = 3x + 5", "x - 8 = 5", "x = 13"], ["dist", "sub", "add"], 1, ("mul", "add", "sub"), ("Хаалтын өмнөх $4$ хаалтын доторх гишүүн бүрийг үржүүлсэн", "The $4$ in front of the bracket multiplied each term inside"), "Eq(4*(13-2), 3*13+5)")])
def _(L, rs, i, w, act, chk):
    ans = PR[rs[i - 1]]
    T = proof([(n(l), GIVEN if j == 0 else "?" if j == i else PR[rs[j - 1]]) for j, l in enumerate(L)])
    fb = lambda k: ("Тэнцэтгэлийн хоёр талыг бүхэлд нь үржүүлээгүй. Зөвхөн зүүн талын хаалтыг нээсэн.", "The two sides were not multiplied. Only the bracket on the left was opened.") if k == "mul" and rs[i - 1] == "dist" else WHY["wrong-name"]
    return P(f"Бодолтыг баталгаа болгон бичжээ. «?» тэмдгийн оронд орох үндэслэлийг бичээрэй. Үндэслэлийн нэрс: {PLIST[0]}.{T[0]}", f"A solution is written as a proof. Write the reason that belongs in place of “?”. The names of the reasons are: {PLIST[1]}.{T[1]}",
             ans, [(PR[k], "wrong-name", fb(k)) for k in w], (f"{act[0]}. Үндэслэл нь {ans[0]}.", f"{act[1]}. The reason is the {ans[1]}."),
             ("«?» байгаа мөрийг дээд талын мөртэй нь жишээрэй.", "Compare the line with “?” with the line above it."), [chk])


@E.kind("stripped-drill", 1, [(["2(x + 5) = 3x - 1", "2x + 10 = 3x - 1", "10 = x - 1", "x = 11"], [PR["dist"], PR["sub"], PR["add"]], [("2x + 5 = 3x - 1", ("$2$-оор зөвхөн эхний гишүүнийг үржүүлжээ.", "Only the first term was multiplied by $2$.")), ("2x + 7 = 3x - 1", ("$2$ ба $5$-ыг үржүүлэх ёстой, нэмэх биш.", "The $2$ and the $5$ are multiplied, not added.")), ("2x + 10 = 6x - 2", ("Баруун тал өөрчлөгдөхгүй. Зөвхөн зүүн талын хаалтыг нээнэ.", "The right side does not change. Only the bracket on the left is opened."))], ["Eq(expand(2*(x+5)), 2*x+10)", "Eq(2*11+10, 3*11-1)"], ("Хаалтын өмнөх $2$ хоёр гишүүнийг хоёуланг нь үржүүлнэ", "The $2$ in front of the bracket multiplies both terms")),
                               ([r"\frac{3x - 1}{2} = x + 4", "3x - 1 = 2x + 8", "x - 1 = 8", "x = 9"], [("үржүүлэх чанар, хоёр талыг $2$-оор", "multiplication property, both sides by $2$"), PR["sub"], PR["add"]], [("3x - 1 = 2x + 4", ("Баруун талын $4$-ийг $2$-оор үржүүлээгүй байна.", "The $4$ on the right was not multiplied by $2$.")), ("3x - 2 = 2x + 8", ("Зүүн талд $2$ хураагдаж, $3x - 1$ хэвээр үлдэнэ.", "On the left the $2$ cancels and $3x - 1$ stays as it is.")), ("3x - 1 = x + 8", ("Баруун талын $x$-ийг $2$-оор үржүүлээгүй байна.", "The $x$ on the right was not multiplied by $2$."))], ["Eq(expand(2*(x+4)), 2*x+8)", "Eq((3*9-1)/2, 9+4)"], ("Баруун талын хоёр гишүүнийг хоёуланг нь $2$-оор үржүүлнэ", "Both terms on the right are multiplied by $2$")),
                               (["5 - 2(x - 3) = x - 4", "5 - 2x + 6 = x - 4", "11 - 2x = x - 4", "11 = 3x - 4", "15 = 3x", "x = 5"], [PR["dist"], ("төсөөтэй гишүүдийг эмхэтгэв", "like terms collected"), PR["add"], PR["add"], PR["div"]], [("5 - 2x - 6 = x - 4", ("$-2 \\cdot (-3) = 6$. Тэмдгийг алджээ.", "$-2 \\cdot (-3) = 6$. The sign was lost.")), ("5 - 2x - 3 = x - 4", ("$-2$-оор хаалтын хоёр гишүүнийг хоёуланг нь үржүүлнэ.", "The $-2$ multiplies both terms in the bracket.")), ("3x - 9 = x - 4", ("Үржих үйлдэл хасахаас түрүүлнэ. $5 - 2$-ыг эхэлж бодож болохгүй.", "Multiplication comes before subtraction, so $5 - 2$ cannot be worked out first."))], ["Eq(expand(-2*(x-3)), -2*x+6)", "Eq(5-2*(5-3), 5-4)"], ("$-2$ хаалтын хоёр гишүүнийг хоёуланг нь үржүүлнэ", "The $-2$ multiplies both terms in the bracket"))])
def _(L, rs, w, chk, act):
    T = proof([("?" if j == 1 else n(l), GIVEN if j == 0 else rs[j - 1]) for j, l in enumerate(L)])
    return P(f"Баталгааны $2$ дугаар мөрийн тэгшитгэл дутуу. Үндэслэлээр нь тэр тэгшитгэлийг бичээрэй. Хаалтыг нээж бичээрэй, харин төсөөтэй гишүүдийг эмхэтгэхгүй.{T[0]}", f"The equation in line $2$ of the proof is missing. Use its reason to write that equation. Write it without brackets, but do not collect like terms.{T[1]}",
             n(L[1]), [(n(a), "arith", f) for a, f in w], (f"{act[0]}: ${L[1]}$.", f"{act[1]}: ${L[1]}$."),
             ("Гишүүн бүрийг үржүүлэхээ бүү мартаарай.", "Remember to multiply every term."), chk)


@E.kind("reverse", 2, [((("хасах чанар, $7$-г хасав", "subtraction property, $7$ subtracted"), ("хуваах чанар, $3$-т хуваав", "division property, divided by $3$")), 5, "3x + 7 = 22", [("3x - 7 = 8", ("Хасах чанараас өмнө $7$ нэмэгдсэн байсан.", "Before the subtraction, $7$ was being added.")), ("3x = 22", ("$7$ зүүн талд ч байх ёстой.", "The $7$ belongs on the left side as well.")), ("3x + 7 = 15", ("Баруун талд $7$-г нэмээгүй байна.", "The $7$ was not added on the right."))], ("3x = 15", "3x + 7 = 22"), "3*5+7-22"),
                       ((("нэмэх чанар, $9$-ийг нэмэв", "addition property, $9$ added"), ("хуваах чанар, $4$-т хуваав", "division property, divided by $4$")), 6, "4x - 9 = 15", [("4x + 9 = 33", ("Нэмэх чанараас өмнө $9$ хасагдсан байсан.", "Before the addition, $9$ was being subtracted.")), ("4x - 9 = 24", ("Баруун талаас $9$-ийг хасаагүй байна.", "The $9$ was not subtracted on the right.")), ("4x = 15", ("$9$ зүүн талд ч байх ёстой.", "The $9$ belongs on the left side as well."))], ("4x = 24", "4x - 9 = 15"), "4*6-9-15"),
                       ((("үржүүлэх чанар, $5$-аар үржүүлэв", "multiplication property, multiplied by $5$"), ("хасах чанар, $2$-ыг хасав", "subtraction property, $2$ subtracted")), 13, r"\frac{x + 2}{5} = 3", [("5(x + 2) = 75", ("$5$-аар үржүүлэхээс өмнө илэрхийлэл $5$-д хуваагдсан байсан.", "Before multiplying by $5$, the expression was divided by $5$.")), (r"\frac{x}{5} + 2 = 3", ("$5$-аар үржүүлэхэд $x + 10 = 15$ гарч, дараагийн алхам таарахгүй.", "Multiplying by $5$ would give $x + 10 = 15$, and the next step would not fit.")), (r"\frac{x - 2}{5} = 3", ("Хасах чанараас өмнө $2$ нэмэгдсэн байсан.", "Before the subtraction, $2$ was being added."))], ("x + 2 = 15", r"\frac{x + 2}{5} = 3"), "(13+2)/5-3")])
def _(ops, r, a, w, back, chk):
    T = proof([("?", GIVEN), ("$\\ldots$", ops[0]), (n(f"x = {r}"), ops[1])])
    return P(f"Баталгааны эхний хоёр мөрийн тэгшитгэл арчигджээ. Үйлдэл бүрийг хоёр талд нь хийсэн. Сүүлийн мөрөөс буцаж, $1$ дүгээр мөрийн тэгшитгэлийг бичээрэй.{T[0]}", f"The equations in the first two lines of a proof were rubbed out. Each operation was done to both sides. Work back from the last line and write the equation of line $1$.{T[1]}",
             n(a), [(n(x), "arith", f) for x, f in w], (f"$x = {r}$ мөрөөс буцвал $2$ дугаар мөр ${back[0]}$, $1$ дүгээр мөр ${back[1]}$.", f"Going back from $x = {r}$, line $2$ is ${back[0]}$ and line $1$ is ${back[1]}$."),
             ("Сүүлийн үйлдлийг эхэлж буцаагаарай.", "Undo the last operation first."), [f"Eq({chk}, 0)"])


@E.kind("reverse", 3, [("(x - 3)(x + 2) = 7(x - 3)", "x - 3", "x + 2 = 7", 5, 3, "(x-3)*(x+2) - 7*(x-3)", -3, -2), ("(x + 4)(x - 1) = 2(x + 4)", "x + 4", "x - 1 = 2", 3, -4, "(x+4)*(x-1) - 2*(x+4)", 4, 1), ("5x(x - 2) = 15x", "5x", "x - 2 = 3", 5, 0, "5*x*(x-2) - 15*x", 2, -5)])
def _(eq, f, q, s, r, chk, w1, w2):
    miss = ("Энэ утгыг анхны тэгшитгэлд орлуулбал хоёр тал тэнцэхгүй.", "Put into the original equation, this value does not make the two sides equal.")
    return P(f"Анужин ${eq}$ тэгшитгэлийн хоёр талыг ${f}$ илэрхийлэлд хувааж ${q}$, эндээс $x = {s}$ гэсэн ганц шийд олов. Хуваах чанар хуваагч тэг биш үед л хүчинтэй. Анужин ямар шийдийг алдсан бэ?", f"Anujin divided both sides of ${eq}$ by ${f}$, got ${q}$ and found a single solution, $x = {s}$. The division property holds only when the divisor is not zero. What solution did Anujin lose?",
             f"$x = {r}$", [(f"$x = {s}$", "other-value", ("Энэ шийдийг Анужин олсон. Алдсан шийдийг асуусан.", "Anujin did find this one. The question asks for the lost solution.")), (f"$x = {w1}$", "sign", miss), (f"$x = {w2}$", "sign", miss)],
             (f"${f} = 0$ буюу $x = {r}$ үед хуваах боломжгүй тул тусад нь шалгана. Энэ үед анхны тэгшитгэлийн хоёр тал хоёулаа $0$. Иймд $x = {r}$ мөн шийд.", f"When ${f} = 0$, that is, $x = {r}$, division is not allowed, so this case is checked separately. Both sides of the original equation are then $0$, so $x = {r}$ is also a solution."),
             ("Хуваагч ямар $x$ үед тэг болох вэ?", "For what $x$ is the divisor zero?"), [f"Eq(({chk}).subs(x, {r}), 0)", f"Eq(({chk}).subs(x, {s}), 0)", f"Ne(({chk}).subs(x, {w1}), 0)", f"Ne(({chk}).subs(x, {w2}), 0)"])


@E.kind("reverse", 3, [(("Дараалсан гурван натурал тооны нийлбэр $3$-т хуваагдана", "The sum of three consecutive natural numbers is divisible by $3$"), "n + (n + 1) + (n + 2) = 3 \\cdot (\\ ?\\ )", "n + 1", "n + (n+1) + (n+2) - 3*(n + 1)", [("n + 3", ("Нийлбэр $3n + 3$. Хоёр гишүүнийг хоёуланг нь $3$-т хуваана.", "The sum is $3n + 3$. Both terms are divided by $3$.")), ("3n + 3", ("Энэ нь нийлбэр өөрөө. $3$-ыг хаалтын гадна гаргаарай.", "That is the sum itself. Take the $3$ outside the bracket.")), ("n + 2", ("Тогтмол тоонуудын нийлбэр $1 + 2 = 3$ байна.", "The constants add to $1 + 2 = 3$."))], "3n + 3"),
                       (("Хоёр сондгой тооны үржвэр сондгой", "The product of two odd numbers is odd"), "(2a + 1)(2b + 1) = 2 \\cdot (\\ ?\\ ) + 1", "2ab + a + b", "(2*a+1)*(2*b+1) - 2*(2*a*b + a + b) - 1", [("4ab + a + b", ("$4ab$-г бас $2$-т хуваана.", "The $4ab$ is divided by $2$ too.")), ("2ab", ("Дундах хоёр гишүүн $2a$ ба $2b$-г мартжээ.", "The two middle terms $2a$ and $2b$ were forgotten.")), ("ab + a + b", ("$2a \\cdot 2b = 4ab$, харин $4ab \\div 2 = 2ab$.", "$2a \\cdot 2b = 4ab$, and $4ab \\div 2 = 2ab$."))], "4ab + 2a + 2b + 1"),
                       (("Дараалсан хоёр сондгой тооны квадратын ялгавар $8$-д хуваагдана", "The difference of the squares of two consecutive odd numbers is divisible by $8$"), "(2a + 3)^2 - (2a + 1)^2 = 8 \\cdot (\\ ?\\ )", "a + 1", "(2*a+3)**2 - (2*a+1)**2 - 8*(a + 1)", [("8a + 8", ("Энэ нь ялгавар өөрөө. $8$-ыг хаалтын гадна гаргаарай.", "That is the difference itself. Take the $8$ outside the bracket.")), ("1", ("Дундах гишүүд $12a$ ба $4a$ хоорондоо хураагдахгүй.", "The middle terms $12a$ and $4a$ do not cancel.")), ("a + 8", ("Хоёр гишүүнийг хоёуланг нь $8$-д хуваана.", "Both terms are divided by $8$."))], "8a + 8")])
def _(cl, eq, a, chk, w, full):
    return P(f"«{cl[0]}» гэдгийг батлахдаа ${eq}$ гэж бичив. «?» тэмдгийн оронд орох илэрхийллийг хялбарчилсан хэлбэрээр бичээрэй.", f"To prove “{cl[1]}”, we write ${eq}$. Write the simplified expression that belongs in place of “?”.",
             n(a), [(n(x), "arith", f) for x, f in w], (f"Зүүн тал хялбарчлахад ${full}$ болно. Эндээс хаалтад ${a}$ үлдэнэ.", f"The left side simplifies to ${full}$. So the bracket holds ${a}$."),
             ("Зүүн талын хаалтуудыг нээж, төсөөтэй гишүүдийг эмхэтгээрэй.", "Expand the left side and collect like terms."), [f"Eq(expand({chk}), 0)"])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Хэрчмийн тухай баталгаа", "Proofs about segments"),
          ("Мөр бүрийн үндэслэл нь өгсөн баримт, тодорхойлолт, постулат эсвэл чанар байна.", "The reason for each line is a given fact, a definition, a postulate or a property."),
          ("Хэрчим нэмэх постулат, дундаж цэгийн тодорхойлолтыг ашиглан баталгааг гүйцээх.", "Complete a proof with the segment addition postulate and the definition of a midpoint."),
          ("$B$ нь $A$ ба $C$-ийн хооронд байвал $AB + BC = AC$.", "If $B$ is between $A$ and $C$, then $AB + BC = AC$."))
AB_CD = [("A", "B", None, dict(ticks=1)), ("C", "D", None, dict(ticks=1))]


@F_.kind("figure", 1, [("AD", 9, 5), ("AC", 11, 8), ("BC", 9, 8)])
def _(ask, a, b):
    ac, ad = a + b, 2 * a + b
    v = {"AD": ad, "AC": ac, "BC": b}
    g = [k for k in ("AD", "AC", "BC") if k != ask]
    why = {"AD": (f"$AB = {ac} - {b} = {a}$, $CD = {a}$", f"$AD = {ac} + {a} = {ad}$"), "AC": (f"$AB + CD = {ad} - {b} = {2*a}$, $AB = {a}$", f"$AC = {a} + {b} = {ac}$"), "BC": (f"$CD = {ad} - {ac} = {a}$, $AB = {a}$", f"$BC = {ac} - {a} = {b}$")}[ask]
    w = {"AD": [(ac + b, "arith", ("$CD$-ийн оронд $BC$-г нэмжээ.", "$BC$ was added instead of $CD$.")), (2 * ac, "arith", ("$BC$-г хоёр удаа тоолжээ.", "$BC$ was counted twice.")), (a, "other-value", ("Энэ нь $AB$-ийн урт.", "That is the length of $AB$."))], "AC": [(ad - b, "arith", ("Энэ нь $AB + CD$. Түүнийг хагаслаад $BC$-г нэмнэ.", "That is $AB + CD$. Halve it and add $BC$.")), (a, "other-value", ("Энэ нь $AB$-ийн урт.", "That is the length of $AB$.")), (ad // 2, "arith", ("$C$ нь $AD$-ийн дундаж цэг биш.", "$C$ is not the midpoint of $AD$."))], "BC": [(a, "other-value", ("Энэ нь $CD$-ийн урт.", "That is the length of $CD$.")), (ad - a, "other-value", ("Энэ нь $BD$-ийн урт. Түүнд $CD$ бас орсон.", "That is the length of $BD$, which includes $CD$.")), (ad // 2, "arith", ("$BC$ нь $AD$-ийн хагас биш.", "$BC$ is not half of $AD$."))]}[ask]
    return P(f"Зурагт $A$, $B$, $C$, $D$ цэгүүд нэг шулуун дээр энэ дарааллаар оршиж, $AB = CD$. ${g[0]} = {v[g[0]]}$, ${g[1]} = {v[g[1]]}$ бол ${ask}$-ийн уртыг олоорой.", f"In the figure the points $A$, $B$, $C$, $D$ lie on a line in this order and $AB = CD$. Given ${g[0]} = {v[g[0]]}$ and ${g[1]} = {v[g[1]]}$, find the length of ${ask}$.",
             n(v[ask]), [(n(x[0]), *x[1:]) for x in w], (f"{why[0]}. Иймд {why[1]}.", f"{why[0]}. So {why[1]}."), ("Эхлээд тэнцүү хоёр хэрчмийн уртыг олоорой.", "First find the length of the two equal segments."), [f"Eq({a} + {b}, {ac})", f"Eq({ac} + {a}, {ad})"], fig=onseg({"A": 0, "B": a, "C": ac, "D": ad}, AB_CD))


RS = {1: GIVEN, 2: ("нэмэх чанар", "addition property"), 3: ("хэрчим нэмэх постулат", "segment addition postulate"), 4: SUBST}


@F_.kind("recall", 1, [(2,), (3,), (4,)])
def _(i):
    rows = ["$AB = CD$", "$AB + BC = BC + CD$", "$AB + BC = AC$, $BC + CD = BD$", "$AC = BD$"]
    T = proof([(s, "?" if j == i else RS[j]) for j, s in enumerate(rows, 1)])
    why = {2: ("$1$ дүгээр мөрийн хоёр талд $BC$-г нэмсэн", "$BC$ was added to both sides of line $1$"), 3: ("$B$ нь $A$ ба $C$-ийн хооронд, $C$ нь $B$ ба $D$-ийн хооронд оршино. Хэсгүүдийн нийлбэр бүтэнтэйгээ тэнцүү", "$B$ is between $A$ and $C$, and $C$ is between $B$ and $D$. The parts add up to the whole"), 4: ("$2$ дугаар мөрийн нийлбэрүүдийн оронд $3$ дугаар мөрөөс $AC$ ба $BD$-г тавьсан", "The sums in line $2$ were replaced by $AC$ and $BD$ from line $3$")}[i]
    return P(f"Зурагт $AB = CD$. Хүснэгтэд $AC = BD$ гэдгийг баталжээ. «?» тэмдгийн оронд орох үндэслэлийг бичээрэй. Үндэслэлийн нэрс: өгсөн, нэмэх чанар, хэрчим нэмэх постулат, орлуулга.{T[0]}", f"In the figure $AB = CD$. The table proves that $AC = BD$. Write the reason that belongs in place of “?”. The names of the reasons are: given, addition property, segment addition postulate, substitution.{T[1]}",
             RS[i], [(RS[j], "wrong-name", ("Энэ үндэслэл өөр мөрд тохирно. «?» байгаа мөр юунаас гарсныг хараарай.", "That reason fits another line. Look at where the line with “?” comes from.")) for j in RS if j != i], (f"{why[0]}. Үндэслэл нь {RS[i][0]}.", f"{why[1]}. The reason is: {RS[i][1]}."),
             ("«?» байгаа мөр өмнөх мөрүүдээс юугаараа ялгаатай вэ?", "How does the line with “?” differ from the lines before it?"), None, fig=onseg({"A": 0, "B": 3, "C": 7.5, "D": 10.5}, AB_CD))


ORD = [((("$M$ нь $AB$ хэрчмийн дундаж цэг", "$M$ is the midpoint of segment $AB$"), "$AM = MB$", "$AB = AM + MB = AM + AM$", "$AB = 2 \\cdot AM$"), (2, 0, 3, 1), ("Дундаж цэг $M$-ийн хувьд $AB$ нь $AM$-ээс хоёр дахин урт", "For the midpoint $M$, $AB$ is twice as long as $AM$")),
       ((("$\\angle 1$ ба $\\angle 3$ тус бүр $\\angle 2$-той хамар өнцөг", "$\\angle 1$ and $\\angle 3$ each form a linear pair with $\\angle 2$"), "$\\angle 1 + \\angle 2 = 180^\\circ$, $\\angle 2 + \\angle 3 = 180^\\circ$", "$\\angle 1 + \\angle 2 = \\angle 2 + \\angle 3$", "$\\angle 1 = \\angle 3$"), (3, 2, 0, 1), ("Нэг өнцөгтэй хамар байх хоёр өнцөг тэнцүү", "Two angles that form linear pairs with the same angle are equal")),
       ((("$m$ ба $n$ сондгой тоо", "$m$ and $n$ are odd numbers"), "$m = 2a + 1$, $n = 2b + 1$", "$m + n = 2a + 2b + 2$", "$m + n = 2(a + b + 1)$"), (1, 3, 0, 2), ("Хоёр сондгой тооны нийлбэр тэгш", "The sum of two odd numbers is even"))]


@F_.kind("figure", 2, [(0,), (1,), (2,)])
def _(i):
    ls, sh, cl = ORD[i]
    T = lines([ls[j] for j in sh])
    num = lambda *o: int("".join(str(sh.index(j) + 1) for j in o))
    r = num(0, 1, 2, 3)
    return P(f"«{cl[0]}» гэсэн мэдэгдлийн баталгааны мөрүүд холилджээ. Мөр бүр өмнөхөөсөө шууд гардаг болгож эрэмбэлээд, дугааруудыг нь дөрвөн оронтой нэг тоо болгон бичээрэй.{T[0]}", f"The lines of the proof of “{cl[1]}” are mixed up. Put them in the order in which each line follows directly from the one before it, and write their numbers as one four-digit number.{T[1]}",
             n(r), [(n(num(3, 2, 1, 0)), "wrong-order", ("Баталгаа өгсөн баримтаар эхэлж, батлах зүйлээр төгсөнө.", "A proof starts with what is given and ends with what is to be proved.")), (n(num(0, 2, 1, 3)), "wrong-order", ("Дундах хоёр мөрийн байр солигджээ. Нэг нь нөгөөгөөсөө гарна.", "The two middle lines are swapped. One of them follows from the other.")), (n(num(1, 0, 2, 3)), "wrong-order", ("Эхний мөр нь өгсөн баримт байна.", "The first line is the given fact."))],
             (f"Өгсөн баримт, түүнээс шууд гарах мөр, тооцоо, дүгнэлт гэсэн дараалал: ${r}$.", f"The given fact, what it means, the calculation and the conclusion come in the order ${r}$."),
             ("Өгсөн баримтыг эхэнд, батлах зүйлийг төгсгөлд тавиарай.", "Put the given fact first and the conclusion last."), [f"Eq({r}, {'+'.join(f'{sh.index(j)+1}*{10**(3-j)}' for j in range(4))})"])


MN = [({"A": 0, "M": 3, "C": 6, "N": 8, "B": 10}, "a + b", ("$C$ цэг $AB$ хэрчим дээр оршино. $M$ ба $N$ нь харгалзан $AC$ ба $CB$ хэрчмийн дундаж цэг. $AC = 2a$, $CB = 2b$", "the point $C$ is on segment $AB$. $M$ and $N$ are the midpoints of $AC$ and $CB$. $AC = 2a$ and $CB = 2b$"), "$MC = a$, $CN = b$. $MN = MC + CN = a + b$.",
       [("2a + 2b", "whole-half", ("Энэ нь $AB$-ийн урт.", "That is the length of $AB$.")), ("a - b", "sign", ("$C$ нь $M$ ба $N$-ийн хооронд байгаа тул хэсгүүдийг нэмнэ.", "$C$ is between $M$ and $N$, so the parts are added.")), ("\\frac{a + b}{2}", "whole-half", ("$a$ ба $b$ нь аль хэдийн хагас. Дахин хагаслахгүй.", "$a$ and $b$ are already halves. Do not halve again."))], "Eq((2*a)/2 + (2*b)/2, a + b)"),
      ({"A": 0, "M": 5, "B": 6, "N": 8, "C": 10}, "a - b", ("$B$ цэг $AC$ хэрчим дээр оршино. $M$ ба $N$ нь харгалзан $AC$ ба $BC$ хэрчмийн дундаж цэг. $AC = 2a$, $BC = 2b$", "the point $B$ is on segment $AC$. $M$ and $N$ are the midpoints of $AC$ and $BC$. $AC = 2a$ and $BC = 2b$"), "$MC = a$, $NC = b$. $MN = MC - NC = a - b$.",
       [("a + b", "sign", ("$MC$ ба $NC$ давхцаж байна. Нэмэх биш, хасна.", "$MC$ and $NC$ overlap. Subtract, do not add.")), ("2a - 2b", "whole-half", ("Энэ нь $AB$-ийн урт.", "That is the length of $AB$.")), ("a - 2b", "whole-half", ("$NC$ нь $BC$-ийн хагас.", "$NC$ is half of $BC$."))], "Eq((2*a)/2 - (2*b)/2, a - b)"),
      ({"A": 0, "M": 2, "B": 4, "C": 7, "N": 8.5, "D": 10}, "a + b + c", ("$A$, $B$, $C$, $D$ цэгүүд нэг шулуун дээр энэ дарааллаар оршино. $M$ ба $N$ нь харгалзан $AB$ ба $CD$ хэрчмийн дундаж цэг. $AB = 2a$, $BC = c$, $CD = 2b$", "the points $A$, $B$, $C$, $D$ lie on a line in this order. $M$ and $N$ are the midpoints of $AB$ and $CD$. $AB = 2a$, $BC = c$ and $CD = 2b$"), "$MB = a$, $CN = b$. $MN = MB + BC + CN = a + b + c$.",
       [("a + b", "half-list", ("Дундах $BC$ хэрчмийг мартжээ.", "The middle segment $BC$ was forgotten.")), ("2a + 2b + c", "whole-half", ("Энэ нь $AD$-ийн урт.", "That is the length of $AD$.")), ("a + b + \\frac{c}{2}", "whole-half", ("$BC$ бүхэлдээ $MN$ дотор оршино.", "The whole of $BC$ lies inside $MN$."))], "Eq((2*a)/2 + c + (2*b)/2, a + b + c)")]


@F_.kind("figure", 2, [(0,), (1,), (2,)])
def _(t):
    pos, r, st, why, w, chk = MN[t]
    return P(f"Зурагт {st[0]}. $MN$-ийн уртыг эдгээр үсгээр илэрхийлж, хялбарчлаарай.", f"In the figure, {st[1]}. Write the length $MN$ in terms of these letters and simplify it.",
             n(r), [(n(x[0]), *x[1:]) for x in w], why, ("Дундаж цэгээс хэрчмийн төгсгөл хүртэлх зай хэд вэ?", "How far is a midpoint from the ends of its segment?"), [chk], fig=onseg(pos))


@F_.kind("figure", 2, [(3, -2, 1, 8, 5), (4, 1, 6, -7, 4), (2, 9, 5, -9, 6)])
def _(a, b, c, d, r):
    v = a * r + b
    assert v == c * r + d > 0
    p, q = lin(a, b), lin(c, d)
    return P(f"Зурагт $B$ цэг $AC$ хэрчим дээр оршино. $AB = {p}$, $BC = {q}$. $x$ ямар утгатай байхад $B$ нь $AC$-ийн дундаж цэг гэдгийг баталж болох вэ?", f"In the figure the point $B$ is on segment $AC$, with $AB = {p}$ and $BC = {q}$. For what value of $x$ can it be proved that $B$ is the midpoint of $AC$?",
             n(r), [(n(v), "other-value", ("Энэ нь хагас хэрчмийн урт. $x$-ийг асуусан.", "That is the length of half the segment. The question asks for $x$.")), (n(2 * v), "other-value", ("Энэ нь $AC$-ийн урт. $x$-ийг асуусан.", "That is the length of $AC$. The question asks for $x$.")), (n(r + 1), "arith"), (n(r - 1), "arith")],
             (f"Дундаж цэгийн тодорхойлолтоор $AB = BC$ байх ёстой: ${p} = {q}$, $x = {r}$. Энэ үед хоёр хэсэг тус бүр ${v}$.", f"By the definition of a midpoint, $AB = BC$: ${p} = {q}$, so $x = {r}$. Each part is then ${v}$."),
             ("Дундаж цэгийн тодорхойлолтыг тэгшитгэлээр бичээрэй.", "Write the definition of a midpoint as an equation."), [f"Eq({a}*{r}+({b}), {c}*{r}+({d}))"], fig=onseg({"A": 0, "B": 5, "C": 10}, [("A", "B", minus(p), {}), ("B", "C", minus(q), {})]))


SUF = [(("Зурагт $B$ цэг $AC$ хэрчим дээр оршино. $B$ нь $AC$-ийн дундаж цэг гэдгийг батлах гэж байна", "In the figure the point $B$ is on segment $AC$. We want to prove that $B$ is the midpoint of $AC$"), ["$AB = BC$", "$AB + BC = AC$", "$AC = 2 \\cdot AB$", "$AC > AB$"], (1, 3),
        ("$2$ ба $4$ нь $B$ цэг $AC$ хэрчмийн дотор хаана ч байсан биелнэ. $3$: $AB + BC = 2 \\cdot AB$ тул $BC = AB$", "Facts $2$ and $4$ hold wherever $B$ is inside $AC$. From $3$, $AB + BC = 2 \\cdot AB$, so $BC = AB$"), lambda: onseg({"A": 0, "B": 4.4, "C": 10}), ["Eq(3 + 7, 10)", "Ne(3, 7)", "Eq(simplify(2*a - a), a)"]),
       (("Зурагт $OB$ цацраг $\\angle AOC$ дотор оршино. $OB$ нь $\\angle AOC$-ийн биссектрис гэдгийг батлах гэж байна", "In the figure the ray $OB$ is inside $\\angle AOC$. We want to prove that $OB$ is the bisector of $\\angle AOC$"), ["$\\angle AOC - \\angle AOB = \\angle BOC$", "$\\angle AOB = \\frac{1}{2} \\cdot \\angle AOC$", "$\\angle AOB = \\angle BOC$", "$\\angle AOC = 90^\\circ$"], (2, 3),
        ("$1$ нь $OB$ дотор талд хаана ч байсан биелнэ. $4$ нь $OB$-ийн байрлалын тухай юу ч хэлэхгүй. $2$: нөгөө хэсэг нь мөн хагас болно", "Fact $1$ holds wherever $OB$ is inside. Fact $4$ says nothing about the place of $OB$. From $2$, the other part is a half too"), lambda: rays({"A": 0, "B": 36, "C": 84}, height=170), ["Eq(84 - 36, 48)", "Ne(36, 48)", "Eq(simplify(a - a/2), a/2)"]),
       (("Зурагт $AB$ ба $CD$ шулуунууд $O$ цэгт огтлолцоно. $\\angle AOC$ тэгш өнцөг гэдгийг батлах гэж байна", "In the figure the lines $AB$ and $CD$ cross at $O$. We want to prove that $\\angle AOC$ is a right angle"), ["$\\angle AOC = \\angle BOD$", "$\\angle AOC = \\angle COB$", "$\\angle AOC + \\angle COB = 180^\\circ$", "$\\angle AOC + \\angle BOD = 180^\\circ$"], (2, 4),
        ("$1$ ба $3$ нь огтлолцсон дурын хоёр шулуунд биелнэ. $2$: $180^\\circ$ нийлбэртэй тэнцүү хоёр өнцөг тус бүр $90^\\circ$. $4$: босоо өнцөг тэнцүү тул тус бүр $90^\\circ$", "Facts $1$ and $3$ hold for any two crossing lines. From $2$, two equal angles that add to $180^\\circ$ are $90^\\circ$ each. From $4$, the vertical angles are equal, so each is $90^\\circ$"), lambda: rays({"A": 180, "B": 0, "C": 104, "D": 284}, r=3, height=190), ["Eq(180/2, 90)", "Eq(76 + 104, 180)", "Ne(76, 90)"])]


@F_.kind("figure", 3, [(0,), (1,), (2,)])
def _(t):
    st, rows, r, why, fig, chk = SUF[t]
    no = [i for i in (1, 2, 3, 4) if i not in r]
    T = lines(rows, ("Нэмэлт баримт", "Extra fact"))
    return P(f"{st[0]}. Зөвхөн ганцыг нь нэмж өгөхөд баталгаанд хүрэлцэх баримт бүрийн дугаарыг бичээрэй.{T[0]}", f"{st[1]}. Write the numbers of the extra facts that are each enough on their own.{T[1]}",
             lst(r), [(lst(no), "converse", ("Эдгээр баримт батлах зүйл биелээгүй үед ч үнэн байж болно.", "These can be true even when what we want to prove is false.")), (n(r[0]), "half-list"), (n(r[1]), "half-list"), (lst((1, 2, 3, 4)), "too-many")],
             (f"{why[0]}.", f"{why[1]}."), ("Баримт бүр үнэн боловч дүгнэлт худал байх зураг зурж болох эсэхийг үзээрэй.", "For each fact, try to draw a figure where it is true but the conclusion is false."), chk, fig=fig())


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Өнцгийн тухай баталгаа", "Proofs about angles"),
         ("Зургаас харагдах зүйл биш, өгсөн баримт ба батлагдсан теоремыг ашиглана.", "Use given facts and proved theorems, not what the picture looks like."),
         ("Хамар, босоо, гүйцээлт өнцөг ба биссектрисийн тухай баталгааны алхмыг гүйцээх.", "Complete the steps of proofs about linear pairs, vertical and complementary angles, and bisectors."),
         ("Ерөнхий өнцгийг $x$ гэж тэмдэглээд бусдыг нь түүгээр илэрхийлнэ.", "Call a general angle $x$ and write the others in terms of it."))


def vert_fig():
    pts = {"O": (0, 0), **{k: at(v, 3.4) for k, v in {"a": 14, "b": 142, "c": 194, "d": 322}.items()}, **{f"n{i}": at(m, q) for i, m, q in ((1, 168, 1.5), (2, 78, .95), (3, 348, 1.5))}}
    return geo_fig(pts, [seg("a", "c"), seg("b", "d"), *[note(f"n{i}", i) for i in (1, 2, 3)]], height=170)


def pairs_fig():
    up = lambda x, d, r=3.2: (x + r * math.cos(math.radians(d)), r * math.sin(math.radians(d)))
    pts = {"L": (-2, 0), "R": (8, 0), "p": (1.2, 0), "q": (5, 0), "u": up(1.2, 118), "v": up(5, 62), "n1": up(1.2, 149, 1), "n2": up(1.2, 50, .9), "n3": up(5, 130, .9), "n4": up(5, 31, 1)}
    return geo_fig(pts, [seg("L", "R"), seg("p", "u"), seg("q", "v"), *[note(f"n{i}", i) for i in (1, 2, 3, 4)]], height=150)


STEP = [("$\\angle AOB = \\angle COD$", "\\angle AOB + \\angle BOC = 90^\\circ", "90", "\\angle BOC + \\angle COD", ["\\angle AOB + \\angle COD", "\\angle AOC + \\angle COD", "\\angle AOD - \\angle AOC"], [("$\\angle AOC = 90^\\circ$, $\\angle BOD = 90^\\circ$", GIVEN), ("өнцгийн хэсгүүдийн нийлбэр", "sum of the parts of an angle"), ("$\\angle AOB + \\angle BOC = \\angle BOC + \\angle COD$", SUBST), ("$\\angle AOB = \\angle COD$", PR["sub"])], ("$OC$ цацраг $\\angle BOD$-г $\\angle BOC$ ба $\\angle COD$ болгон хуваана", "The ray $OC$ splits $\\angle BOD$ into $\\angle BOC$ and $\\angle COD$"), lambda: rays({"A": 0, "B": 38, "C": 90, "D": 128}, height=180), ["Eq(38 + 52, 90)", "Eq(52 + 38, 90)"]),
        ("$\\angle 1 = \\angle 3$", "\\angle 1 + \\angle 2 = 180^\\circ", "180", "\\angle 2 + \\angle 3", ["\\angle 1 + \\angle 3", "\\angle 2 - \\angle 3", "\\angle 1 + \\angle 2 + \\angle 3"], [(("$\\angle 1$ ба $\\angle 3$ босоо өнцөг", "$\\angle 1$ and $\\angle 3$ are vertical angles"), GIVEN), ("хамар өнцгүүд", "linear pairs"), ("$\\angle 1 + \\angle 2 = \\angle 2 + \\angle 3$", SUBST), ("$\\angle 1 = \\angle 3$", PR["sub"])], ("$\\angle 2$ ба $\\angle 3$ хамар өнцгүүд", "$\\angle 2$ and $\\angle 3$ form a linear pair"), vert_fig, ["Eq(52 + 128, 180)", "Eq(128 + 52, 180)"]),
        ("$\\angle 2 = \\angle 3$", "\\angle 1 + \\angle 2 = 180^\\circ", "180", "\\angle 3 + \\angle 4", ["\\angle 1 + \\angle 3", "\\angle 2 + \\angle 3", "\\angle 3 - \\angle 4"], [("$\\angle 1 = \\angle 4$", GIVEN), ("хамар өнцгүүд", "linear pairs"), ("$\\angle 1 + \\angle 2 = \\angle 3 + \\angle 4$", SUBST), ("$\\angle 2 = \\angle 3$", ("$1$ дүгээр мөр, хасах чанар", "line $1$, subtraction property"))], ("$\\angle 3$ ба $\\angle 4$ хамар өнцгүүд", "$\\angle 3$ and $\\angle 4$ form a linear pair"), pairs_fig, ["Eq(62 + 118, 180)", "Eq(118 + 62, 180)"])]


@G.kind("figure", 1, [(0,), (1,), (2,)])
def _(t):
    goal, first, tot, r, w, rows, why, fig, chk = STEP[t]
    rows = [rows[0], (f"${first}$, $?\\ = {tot}^\\circ$", rows[1]), *rows[2:]]
    T = proof(rows)
    # line 3 shows the sum, so it is the one that is hidden there as well
    T = proof([rows[0], rows[1], (f"${first.split(' = ')[0]} = \\ ?$", rows[2][1]), rows[3]])
    fb = ("Энэ илэрхийллээс батлах тэнцэтгэл гарахгүй. Нэг бүтэн өнцгийг бүрдүүлэх хоёр хэсгийг олоорой.", "The equality to be proved does not follow from this. Find the two parts that make up one whole angle.")
    return P(f"Зурагт {goal} гэдгийг хүснэгтээр баталжээ. «?» тэмдгийн оронд орох хоёр өнцгийн нийлбэрийг бичээрэй. Хоёр газарт ижил нийлбэр орно.{T[0]}", f"The table proves that {goal} in the figure. Write the sum of two angles that belongs in place of “?”. The same sum goes in both places.{T[1]}",
             n(r), [(n(x), "arith", fb) for x in w], (f"{why[0]}. Иймд ${r} = {tot}^\\circ$. Дараа нь ижил өнцгийг хоёр талаас хасахад {goal} гарна.", f"{why[1]}. So ${r} = {tot}^\\circ$. Taking equal angles from both sides then gives {goal}."),
             ("Батлах тэнцэтгэлийн хоёр дахь өнцгийг агуулсан нийлбэр хэрэгтэй.", "You need a sum that contains the second angle of the equality to be proved."), chk, fig=fig())


@G.kind("figure", 1, [("BOC", 90, 50), ("AOD", 75, 40), ("AOC", 82, 28)])
def _(ask, s, bc):
    a, ad = s - bc, 2 * s - bc
    assert a > 0 and ad < 180
    v = {"BOC": bc, "AOD": ad, "AOC": s}
    both = f"$\\angle AOC = \\angle BOD{f' = {s}^\\circ' if ask != 'AOC' else ''}$"
    g = [k for k in ("AOD", "BOC") if k != ask]
    AOB = (a, "other-value", ("Энэ нь $\\angle AOB$-ийн хэмжээ.", "That is the measure of $\\angle AOB$."))
    w = {"BOC": [AOB, (ad // 2, "arith", ("$\\angle BOC$ нь $\\angle AOD$-ийн хагас биш.", "$\\angle BOC$ is not half of $\\angle AOD$.")), (2 * a, "other-value", ("Энэ нь $\\angle AOB + \\angle COD$.", "That is $\\angle AOB + \\angle COD$."))],
         "AOD": [(2 * s, "arith", ("$\\angle BOC$-г хоёр удаа тоолжээ.", "$\\angle BOC$ was counted twice.")), (s + bc, "arith", ("$\\angle COD$-ийн оронд $\\angle BOC$-г нэмжээ.", "$\\angle BOC$ was added instead of $\\angle COD$.")), AOB],
         "AOC": [AOB, (ad - bc, "arith", ("Энэ нь $\\angle AOB + \\angle COD$.", "That is $\\angle AOB + \\angle COD$.")), (ad // 2, "arith", ("$OC$ нь $\\angle AOD$-ийн биссектрис биш.", "$OC$ is not the bisector of $\\angle AOD$."))]}[ask]
    why = {"BOC": f"$\\angle COD = {ad}^\\circ - {s}^\\circ = {a}^\\circ$. $\\angle BOC = {s}^\\circ - {a}^\\circ = {bc}^\\circ$.", "AOD": f"$\\angle AOB = {s}^\\circ - {bc}^\\circ = {a}^\\circ$. $\\angle AOD = {a}^\\circ + {s}^\\circ = {ad}^\\circ$.", "AOC": f"$\\angle AOB = \\angle COD = ({ad}^\\circ - {bc}^\\circ) \\div 2 = {a}^\\circ$. $\\angle AOC = {a}^\\circ + {bc}^\\circ = {s}^\\circ$."}[ask]
    give = [f"$\\angle {k} = {v[k]}^\\circ$" for k in g]
    return P(f"Зурагт {both}. Эндээс $\\angle AOB = \\angle COD$ гэж баталж болно. {', '.join(give)} бол $\\angle {ask}$ хэдэн градус вэ?", f"In the figure {both}. From this it can be proved that $\\angle AOB = \\angle COD$. Given {' and '.join(give)}, how many degrees is $\\angle {ask}$?",
             deg(v[ask]), [(deg(x[0]), *x[1:]) for x in w], why, ("$\\angle BOC$ нь $\\angle AOC$ ба $\\angle BOD$ хоёрт хоёуланд нь ордог.", "$\\angle BOC$ is a part of both $\\angle AOC$ and $\\angle BOD$."), [f"Eq({a} + {bc}, {s})", f"Eq({s} + {a}, {ad})"], fig=rays({"A": 0, "B": a, "C": s, "D": ad}, height=180))


COMMON = [(("Зурагт $\\angle AOC = \\angle BOD$. $\\angle AOB = \\angle COD$ гэдгийг хасах чанараар батлахдаа хоёр талаас ямар өнцгийг хасах вэ?", "In the figure $\\angle AOC = \\angle BOD$. We prove $\\angle AOB = \\angle COD$ by the subtraction property. What angle is subtracted from both sides?"), "\\angle BOC",
           [("\\angle AOB", ("Энэ нь зөвхөн $\\angle AOC$-д багтана, $\\angle BOD$-д багтахгүй.", "This is a part of $\\angle AOC$ only, not of $\\angle BOD$.")), ("\\angle COD", ("Энэ нь зөвхөн $\\angle BOD$-д багтана, $\\angle AOC$-д багтахгүй.", "This is a part of $\\angle BOD$ only, not of $\\angle AOC$.")), ("\\angle AOD", ("Энэ өнцөг хоёр талын өнцөг бүрээс том. Хасаж болохгүй.", "This angle is larger than the angle on either side, so it cannot be subtracted."))], lambda: rays({"A": 5, "B": 45, "C": 105, "D": 145}, height=180), "$\\angle AOC - \\angle BOC = \\angle AOB$, $\\angle BOD - \\angle BOC = \\angle COD$.", ["Eq(100 - 60, 40)"]),
          (("Зурагт $PS = QT$. $PQ = ST$ гэдгийг хасах чанараар батлахдаа хоёр талаас ямар хэрчмийг хасах вэ?", "In the figure $PS = QT$. We prove $PQ = ST$ by the subtraction property. What segment is subtracted from both sides?"), "QS",
           [("QR", ("Энэ нь нийтлэг хэсгийн зөвхөн нэг хэсэг. $PS$-ээс хасвал $PQ + RS$ үлдэнэ.", "This is only a piece of the common part. Taken from $PS$, it leaves $PQ + RS$.")), ("RS", ("Энэ нь нийтлэг хэсгийн зөвхөн нэг хэсэг. $PS$-ээс хасвал $PR$ үлдэнэ.", "This is only a piece of the common part. Taken from $PS$, it leaves $PR$.")), ("PQ", ("Энэ нь $QT$-д багтахгүй.", "This is not a part of $QT$."))], lambda: onseg({"P": 0, "Q": 2.5, "R": 4.2, "S": 7.5, "T": 10}), "$PS - QS = PQ$, $QT - QS = ST$.", ["Eq(7.5 - 5, 10 - 7.5)"]),
          (("Зурагт $\\angle AOB = \\angle DOE$. $\\angle AOD = \\angle BOE$ гэдгийг нэмэх чанараар батлахдаа хоёр талд ямар өнцгийг нэмэх вэ?", "In the figure $\\angle AOB = \\angle DOE$. We prove $\\angle AOD = \\angle BOE$ by the addition property. What angle is added to both sides?"), "\\angle BOD",
           [("\\angle BOC", ("Нэмбэл $\\angle AOC$ гарна. $\\angle AOD$ хүртэл дутуу.", "This gives $\\angle AOC$, which falls short of $\\angle AOD$.")), ("\\angle COD", ("Нэмбэл $\\angle COE$ гарна. $\\angle BOE$ хүртэл дутуу.", "This gives $\\angle COE$, which falls short of $\\angle BOE$.")), ("\\angle AOE", ("Энэ өнцөг бүх хэсгийг агуулж байна.", "This angle already contains all the parts."))], lambda: rays({"A": 0, "B": 35, "C": 62, "D": 110, "E": 145}, height=180), "$\\angle AOB + \\angle BOD = \\angle AOD$, $\\angle BOD + \\angle DOE = \\angle BOE$.", ["Eq(35 + 75, 110)", "Eq(75 + 35, 145 - 35)"])]


@G.kind("reverse", 2, [(0,), (1,), (2,)])
def _(t):
    st, r, w, fig, why, chk = COMMON[t]
    return P(*st, n(r), [(n(a), "half-list", f) for a, f in w], why, ("Батлах тэнцэтгэлийн талуудыг өгсөн тэнцэтгэлийн талуудтай жишээрэй.", "Compare the sides of what is to be proved with the sides of what is given."), chk, fig=fig())


@G.kind("figure", 2, [(180, 118), (90, 56), (120, 72)])
def _(T_, ac):
    h = T_ // 2
    fig = rays({"A": 0, "M": ac / 2, "C": ac, "N": (ac + T_) / 2, "B": T_}, [("A", "M", None, dict(arcs=1)), ("M", "C", None, dict(arcs=1)), ("C", "N", None, dict(arcs=2)), ("N", "B", None, dict(arcs=2))], height=190)
    whole = ("$AOB$ шулуун", "$AOB$ is a straight line") if T_ == 180 else (f"$\\angle AOB = {T_}^\\circ$",) * 2
    return P(f"Зурагт {whole[0]}, $OM$ ба $ON$ нь харгалзан $\\angle AOC$ ба $\\angle COB$-ийн биссектрис. $\\angle MON = {h}^\\circ$ гэж батлахын тулд $\\angle MOC = x$ гэж авав. $\\angle CON$-ийг $x$-ээр илэрхийлээрэй.", f"In the figure {whole[1]}, and $OM$ and $ON$ are the bisectors of $\\angle AOC$ and $\\angle COB$. To prove that $\\angle MON = {h}^\\circ$, let $\\angle MOC = x$. Write $\\angle CON$ in terms of $x$.",
             f"${h}^\\circ - x$", [(f"${T_}^\\circ - 2x$", "whole-half", ("Энэ нь $\\angle COB$. Биссектрис түүнийг хагаслана.", "That is $\\angle COB$. The bisector halves it.")), (f"${T_}^\\circ - x$", "whole-half", ("Энэ нь $\\angle MOB$. Асуусан өнцөг биш.", "That is $\\angle MOB$, not the angle asked for.")), ("$x$", "arith", ("Хоёр биссектрис өөр өөр өнцгийг хуваасан. Эдгээр хагас тэнцүү байх албагүй.", "The bisectors cut different angles. The two halves need not be equal."))],
             (f"$\\angle AOC = 2x$, $\\angle COB = {T_}^\\circ - 2x$. Хагас нь $\\angle CON = {h}^\\circ - x$. Тэгэхээр $\\angle MON = x + {h}^\\circ - x = {h}^\\circ$.", f"$\\angle AOC = 2x$ and $\\angle COB = {T_}^\\circ - 2x$. Half of it is $\\angle CON = {h}^\\circ - x$. So $\\angle MON = x + {h}^\\circ - x = {h}^\\circ$."),
             ("Эхлээд $\\angle AOC$, дараа нь $\\angle COB$-г $x$-ээр илэрхийлээрэй.", "First write $\\angle AOC$, then $\\angle COB$, in terms of $x$."), [f"Eq(simplify(({T_} - 2*x)/2 - ({h} - x)), 0)"], fig=fig)


@G.kind("figure", 2, [((2, 0), (3, -10), (1, 10), 30), ((4, 0), (1, 25), (2, 15), 20), ((3, 6), (2, -4), (1, 28), 25)])
def _(p, q, s, r):
    v = [a * r + b for a, b in (p, q, s)]
    assert sum(v) == 180 and min(v) > 25
    d, dirs = 0, []  # going round: angle 1, vertical of 3, angle 2, vertical of 1, angle 3, vertical of 2
    for a in (v[0], v[2], v[1], v[0], v[2], v[1]):
        dirs.append(d)
        d += a
    assert d == 360
    pts = {"O": (0, 0), **{f"r{i}": at(x, 4.4) for i, x in enumerate(dirs)}}
    objs = [seg(f"r{i}", f"r{i+3}") for i in range(3)]
    L = [lin(*e) for e in (p, q, s)]
    for k, i in enumerate((0, 2, 4)):
        pts[f"t{k}"] = at(dirs[i] + v[k] / 2, 3.3)
        objs += [ang("O", f"r{i}", f"r{(i+1) % 6}"), note(f"t{k}", minus(L[k]))]
    A1, B1 = p[0] + q[0] + s[0], p[1] + q[1] + s[1]
    total = " + ".join(f"({l})" if e[1] else l for l, e in zip(L, (p, q, s)))
    w = [(n((t - B1) // A1), "arith", f) for t, f in ((360, ("Гурван өнцгийн нийлбэр $360^\\circ$ биш. Завсрын өнцгүүд бас бий.", "The three angles do not add to $360^\\circ$. There are other angles between them.")), (90, ("Гурван өнцгийн нийлбэр $90^\\circ$ биш.", "The three angles do not add to $90^\\circ$."))) if (t - B1) % A1 == 0]
    return P("Зурагт гурван шулуун нэг цэгт огтлолцжээ. Тэмдэглэсэн гурван өнцгийн хэмжээг градусаар бичсэн. $x$-ийг олоорой.", "In the figure three lines cross at one point. The measures of the three marked angles are given in degrees. Find $x$.",
             n(r), [*w, (n(max(v)), "other-value", ("Энэ нь нэг өнцгийн хэмжээ. $x$-ийг асуусан.", "That is the measure of one of the angles. The question asks for $x$.")), (n(r + 5), "arith"), (n(r - 5), "arith")],
             (f"Нэг өнцгийг босоо өнцгөөр нь солиход гурвуулаа нийлж дэлгэсэн өнцөг үүсгэнэ. ${total} = 180$, ${lin(A1, B1)} = 180$, $x = {r}$.", f"Replace one angle by its vertical angle and the three together make a straight angle. ${total} = 180$, ${lin(A1, B1)} = 180$, $x = {r}$."),
             ("Нэг өнцгийг босоо өнцгөөр нь солиод шулууны нэг талд гурвыг нь цуглуулаарай.", "Replace one angle by its vertical angle so that all three lie on one side of a line."), [f"Eq({A1}*{r} + ({B1}), 180)"], fig=geo_fig(pts, objs, height=210))


@G.kind("figure", 3, [([(3, 10), (2, 20)], 30), ([(1, 30), (2, 5), (3, -5)], 25), ([(5, -4), (3, 24)], 20)])
def _(ps, r):
    v = [a * r + b for a, b in ps]
    assert sum(v) == 180
    ls = "ACB" if len(ps) == 2 else "ACDB"
    dd = [sum(v[:i]) for i in range(len(v) + 1)]
    give = [f"$\\angle {a}O{b} = {lin(*p)}$" for a, b, p in zip(ls, ls[1:], ps)]
    A1, B1 = sum(p[0] for p in ps), sum(p[1] for p in ps)
    ins = ("$OC$ цацраг $\\angle AOB$-г хоёр хэсэгт хуваана", "the ray $OC$ splits $\\angle AOB$ into two parts") if len(ps) == 2 else ("$OC$ ба $OD$ цацраг $\\angle AOB$-г гурван хэсэгт хуваана", "the rays $OC$ and $OD$ split $\\angle AOB$ into three parts")
    w = [(n((90 - B1) // A1), "arith", ("Дэлгэсэн өнцөг $180^\\circ$, харин $90^\\circ$ биш.", "A straight angle is $180^\\circ$, not $90^\\circ$."))] if (90 - B1) % A1 == 0 else []
    return P(f"Зурагт {ins[0]}. Хэсгүүдийн хэмжээ градусаар: {', '.join(give)}. $x$ ямар утгатай байхад $A$, $O$, $B$ цэгүүд нэг шулуун дээр оршино гэж баталж болох вэ?", f"In the figure {ins[1]}. The parts, in degrees, are {', '.join(give)}. For what value of $x$ can it be proved that $A$, $O$, $B$ lie on one line?",
             n(r), [*w, (n(max(v)), "other-value", ("Энэ нь нэг хэсгийн хэмжээ. $x$-ийг асуусан.", "That is the measure of one part. The question asks for $x$.")), (n(r + 2), "arith"), (n(2 * r), "arith")],
             (f"Нийлбэр өнцөг дэлгэсэн буюу $180^\\circ$ байх ёстой: ${lin(A1, B1)} = 180$, $x = {r}$.", f"The parts must make a straight angle, $180^\\circ$: ${lin(A1, B1)} = 180$, so $x = {r}$."),
             ("Нэг шулуун дээр байхын тулд $\\angle AOB$ хэдэн градус байх ёстой вэ?", "How many degrees must $\\angle AOB$ be for the points to lie on one line?"), [f"Eq({A1}*{r} + ({B1}), 180)"], fig=rays(dict(zip(ls, dd)), height=170))


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Баталгааны алдааг олох", "Find the flaw in the proof"),
         ("Мөр бүрийг өмнөх мөрүүдээс нь үнэхээр гарч байгаа эсэхээр шалгана.", "Check that each line really follows from the lines before it."),
         ("Баталгааны анхны буруу мөр, хүчингүй үндэслэл, буруу урвууг олж засах.", "Find and correct the first wrong line, the invalid reason or the false converse in a proof."),
         ("Үйлдэл бүрд асууна: үүнийг зөвшөөрөх дүрэм юу вэ, нөхцөл нь биелсэн үү?", "Ask at each step: what rule allows this, and is its condition met?"))


def badline(r, k):
    """Three wrong line numbers for a table of k lines whose first wrong line is r, each with fitting feedback."""
    ws = sorted((i for i in range(1, k + 1) if i != r), key=lambda i: (i == 1, abs(i - r)))[:3]
    return [(n(i), "line-ok", ("Энэ мөр нь эхлэл, өөрөөр хэлбэл өгсөн зүйл.", "This line is the starting point, what is given.")) if i == 1 else (n(i), "line-ok" if i < r else "later-line") for i in ws]


@H.kind("find-the-mistake", 1, [(["3(x - 2) = 2x + 5", "3x - 6 = 2x + 5", "x - 6 = 5", "x = -1"], 4, ("$6$-г хоёр талд нэмэх ёстой байтал баруун талаас хассан. Зөв нь $x = 11$.", "The $6$ should be added to both sides, but it was subtracted on the right. The correct result is $x = 11$."), "3*(x-2) - 2*x - 5", 11),
                                (["5 - 2(x - 1) = x", "5 - 2x - 2 = x", "3 - 2x = x", "x = 1"], 2, ("$-2 \\cdot (-1) = 2$ тул $5 - 2x + 2 = x$ байх ёстой. Зөв нь $x = \\frac{7}{3}$.", "Since $-2 \\cdot (-1) = 2$, the line should be $5 - 2x + 2 = x$. The correct result is $x = \\frac{7}{3}$."), "5 - 2*(x-1) - x", Q(7, 3)),
                                (["\\frac{x}{2} + 3 = x - 2", "\\frac{x}{2} = x - 5", "x = 2x - 5", "x = 5"], 3, ("$2$-оор үржүүлэхдээ $5$-ыг үржүүлээгүй. $x = 2x - 10$ байх ёстой, зөв нь $x = 10$.", "The $5$ was not multiplied by $2$. The line should be $x = 2x - 10$, and the correct result is $x = 10$."), "x/2 + 3 - x + 2", 10)])
def _(L, r, why, chk, s):
    T = lines([n(l) for l in L], ("Тэгшитгэл", "Equation"))
    return P(f"Билгүүн тэгшитгэлийг алхам алхмаар бодов. Анхны буруу мөрийн дугаарыг бичээрэй.{T[0]}", f"Bilguun solved an equation step by step. Write the number of the first wrong line.{T[1]}",
             n(r), badline(r, 4), why, ("Нэг мөрөөс дараагийнх руу хоёр талд ижил үйлдэл хийсэн эсэхийг шалгаарай.", "Check that the same thing was done to both sides from each line to the next."), [f"Eq(({chk}).subs(x, Rational({Q(s).p},{Q(s).q})), 0)"])


@H.kind("find-the-mistake", 3, [(["x = 3", "x^2 = 3x", "x^2 - 9 = 3x - 9", "(x - 3)(x + 3) = 3(x - 3)", "x + 3 = 3"], 5, ("$x - 3$ илэрхийлэлд хуваасан, харин $x = 3$ тул $x - 3 = 0$. Тэгд хувааж болохгүй.", "It divides by $x - 3$, but $x = 3$, so $x - 3 = 0$. Division by zero is not allowed."), ["Eq(3 - 3, 0)", "Eq(3**2 - 9, 3*3 - 9)", "Ne(3 + 3, 3)"]),
                                (["p = q + 1", "p - q - 1 = 0", "p(p - q - 1) = q(p - q - 1)", "p = q"], 4, ("$p - q - 1$ илэрхийлэлд хуваасан, харин $2$ дугаар мөрөөр энэ нь тэг. Тэгд хувааж болохгүй.", "It divides by $p - q - 1$, which is zero by line $2$. Division by zero is not allowed."), ["Eq((q + 1) - q - 1, 0)", "Ne(q + 1, q)"]),
                                (["x - 3 = -2", "(x - 3)^2 = 4", "x - 3 = 2", "x = 5"], 3, ("$(x - 3)^2 = 4$ бол $x - 3 = 2$ эсвэл $x - 3 = -2$. $1$ дүгээр мөрөөр $x - 3 = -2$ тул $2$ байж болохгүй.", "If $(x - 3)^2 = 4$, then $x - 3 = 2$ or $x - 3 = -2$. By line $1$, $x - 3 = -2$, so it cannot be $2$."), ["Eq((1 - 3)**2, 4)", "Ne(1 - 3, 2)"])])
def _(L, r, why, chk):
    T = lines([n(l) for l in L], ("Тэнцэтгэл", "Equality"))
    return P(f"Энэ «баталгаа» ${L[0]}$ гэж эхлээд ${L[-1]}$ гэсэн худал дүгнэлтэд хүрчээ. Анхны буруу мөрийн дугаарыг бичээрэй.{T[0]}", f"This “proof” starts with ${L[0]}$ and arrives at the false conclusion ${L[-1]}$. Write the number of the first wrong line.{T[1]}",
             n(r), badline(r, len(L)), (f"${r}$ дугаартай мөр. {why[0]}", f"Line ${r}$. {why[1]}"), ("$1$ дүгээр мөрөөс мэдэгдэх утгыг мөр бүрд тавьж, хаана тэнцэхээ болихыг олоорой.", "Use what line $1$ tells you in every line and see where the equality breaks."), chk)


CIR = [(("Босоо өнцөг тэнцүү", "Vertical angles are equal"), [(("$\\angle 1$ ба $\\angle 3$ босоо өнцөг, $\\angle 2$ хоёулантай нь хамар", "$\\angle 1$ and $\\angle 3$ are vertical angles, and $\\angle 2$ forms a linear pair with each"), GIVEN), ("$\\angle 1 + \\angle 2 = 180^\\circ$", ("хамар өнцгүүд", "linear pair")), ("$\\angle 1 = \\angle 3$", ("босоо өнцөг тэнцүү", "vertical angles are equal")), ("$\\angle 3 + \\angle 2 = 180^\\circ$", SUBST)], 3),
       (("Хоёр сондгой тооны нийлбэр тэгш", "The sum of two odd numbers is even"), [(("$m$ ба $n$ сондгой", "$m$ and $n$ are odd"), GIVEN), (("$m + n$ тэгш", "$m + n$ is even"), ("сондгой хоёр тоо нэмэхэд тэгш гарна", "adding two odd numbers gives an even number")), (("$m + n = 2k$, $k$ бүхэл", "$m + n = 2k$, $k$ an integer"), ("тэгш тооны тодорхойлолт", "definition of an even number")), (("$m + n$ нь $2$-т хуваагдана", "$m + n$ is divisible by $2$"), ("$3$ дугаар мөр", "line $3$"))], 2),
       (("Дундаж цэгээс төгсгөл хүртэлх зай хэрчмийн хагастай тэнцүү", "The distance from the midpoint to an end is half the segment"), [(("$M$ нь $AB$-ийн дундаж цэг", "$M$ is the midpoint of $AB$"), GIVEN), ("$AM = MB$", ("дундаж цэгийн тодорхойлолт", "definition of a midpoint")), ("$AM + MB = AB$", ("хэрчим нэмэх постулат", "segment addition postulate")), ("$AM = \\frac{1}{2} \\cdot AB$", ("дундаж цэг төгсгөлөөс хагас хэрчмийн зайд оршино", "a midpoint is half the segment away from an end"))], 4)]


@H.kind("find-the-mistake", 2, [(0,), (1,), (2,)])
def _(i):
    cl, rows, r = CIR[i]
    T = proof(rows)
    return P(f"Номин «{cl[0]}» гэдгийг батлах гэж хүснэгтийг бичив. Нэг мөрд нь батлах мэдэгдлийг өөрийг нь үндэслэл болгон ашиглажээ. Тэр мөрийн дугаарыг бичээрэй.{T[0]}", f"Nomin wrote this table to prove “{cl[1]}”. In one line the statement to be proved is used as its own reason. Write the number of that line.{T[1]}",
             n(r), [(n(j), "line-ok", ("Энэ мөрийн үндэслэл батлах мэдэгдэлтэй адил биш.", "The reason in this line is not the statement being proved.")) for j in (1, 2, 3, 4) if j != r], (f"${r}$ дугаартай мөрийн үндэслэл нь батлах гэж буй мэдэгдэл өөрөө. Батлаагүй байгаа зүйлийг үндэслэл болгож болохгүй.", f"The reason in line ${r}$ is the very statement to be proved. What is not yet proved may not be used as a reason."),
             ("Үндэслэлийн баганыг батлах мэдэгдэлтэй жишээрэй.", "Compare the reasons column with the statement to be proved."), None)


@H.kind("find-the-mistake", 2, [(50, 125), (62, 104), (118, 74)])
def _(a, d):
    r = 180 - d
    assert abs(r - a) >= 5
    return P(f"Зурагт $AOC$ шулуун, $\\angle AOB = {a}^\\circ$, $\\angle AOD = {d}^\\circ$. Сараа «$\\angle AOB$ ба $\\angle COD$ босоо өнцөг тул $\\angle COD = {a}^\\circ$» гэв. Алдааг засаж, $\\angle COD$-г градусаар олоорой.", f"In the figure $AOC$ is a straight line, $\\angle AOB = {a}^\\circ$ and $\\angle AOD = {d}^\\circ$. Saraa says, “$\\angle AOB$ and $\\angle COD$ are vertical angles, so $\\angle COD = {a}^\\circ$”. Correct the mistake and find $\\angle COD$ in degrees.",
             deg(r), [(deg(a), "converse", ("$B$, $O$, $D$ нэг шулуун дээр гэж өгөөгүй тул босоо өнцөг гэж үзэж болохгүй.", "It is not given that $B$, $O$, $D$ lie on one line, so the angles may not be called vertical.")), (deg(180 - a), "arith", ("Энэ нь $\\angle BOC$-ийн хэмжээ.", "That is the measure of $\\angle BOC$.")), (deg(d), "other-value", ("Энэ нь $\\angle AOD$. Түүний хамар өнцгийг асуусан.", "That is $\\angle AOD$. The question asks for the angle that forms a linear pair with it."))],
             (f"$\\angle AOD$ ба $\\angle COD$ хамар өнцгүүд: $\\angle COD = 180^\\circ - {d}^\\circ = {r}^\\circ$. ${a}^\\circ + {d}^\\circ \\ne 180^\\circ$ тул $B$, $O$, $D$ нэг шулуун дээр биш.", f"$\\angle AOD$ and $\\angle COD$ form a linear pair: $\\angle COD = 180^\\circ - {d}^\\circ = {r}^\\circ$. Since ${a}^\\circ + {d}^\\circ \\ne 180^\\circ$, the points $B$, $O$, $D$ are not on one line."),
             ("Аль гурван цэг нэг шулуун дээр гэж өгсөн бэ?", "What three points are given to lie on one line?"), [f"Eq({d} + {r}, 180)", f"Ne({a} + {d}, 180)"], fig=rays({"A": 0, "C": 180, "B": a, "D": -d}, r=3.4, height=200))


@H.kind("find-the-mistake", 2, [(1, 6, 3, -2), (2, 15, 5, -3), (1, 20, 5, -4)])
def _(b, c, r, s):
    e = f"\\sqrt{{{lin(b, c)}}} = x"
    q = f"x^2 - {'' if b == 1 else b}x - {c} = 0"
    return P(f"Тэмүүлэн ${e}$ тэгшитгэлийн хоёр талыг квадрат зэрэгт дэвшүүлээд ${q}$ гэж бичиж, $x = {r}$, $x = {s}$ гэж олов. «Хэрэв $a = b$ бол $a^2 = b^2$» үнэн ч урвуу нь худал. Анхны тэгшитгэлийн шийд болохгүй утгыг олоорой.", f"Temuulen squared both sides of ${e}$, wrote ${q}$ and found $x = {r}$, $x = {s}$. “If $a = b$, then $a^2 = b^2$” is true, but its converse is false. Find the value that is not a solution of the original equation.",
             f"$x = {s}$", [(f"$x = {r}$", "converse", (f"$x = {r}$ үед $\\sqrt{{{r*r}}} = {r}$. Энэ нь жинхэнэ шийд.", f"At $x = {r}$, $\\sqrt{{{r*r}}} = {r}$. This is a true solution.")), (f"$x = {-s}$", "sign", ("Энэ нь Тэмүүлэнгийн олсон хоёр утганд ороогүй. Тэмдгийг шалгаарай.", "This is not one of the two values that were found. Check the sign.")), (("аль нь ч биш", "neither of them"), "converse", ("Хоёр утгыг анхны тэгшитгэлд орлуулаарай. Нэг нь тохирохгүй.", "Put both values into the original equation. One of them does not fit."))],
             (f"$x = {s}$ үед $\\sqrt{{{s*s}}} = {-s}$, харин баруун тал ${s}$. Квадратууд нь тэнцүү ч тоонууд нь эсрэг тэмдэгтэй.", f"At $x = {s}$, $\\sqrt{{{s*s}}} = {-s}$, but the right side is ${s}$. The squares are equal, but the numbers have opposite signs."),
             ("Хоёр утгыг анхны тэгшитгэлд орлуулж шалгаарай.", "Test both values in the original equation."), [f"Eq(sqrt({b}*({r})+{c}), {r})", f"Ne(sqrt({b}*({s})+{c}), {s})", f"Eq(({s})**2 - {b}*({s}) - {c}, 0)"])


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Хэд хэдэн санааг гинжлэх бодлогууд. Эхлээд жижиг тохиолдлыг туршиж үзээрэй.", "Problems that link several ideas. Try a small case first."),
         ("Таамаглалыг жижиг тохиолдолд туршиж, дараа нь ерөнхийд нь үндэслэх.", "Test a conjecture on small cases and then justify it in general."),
         ("Жижиг тохиолдол, зөрчил, тэгш сондгойн санааг хэрэглэнэ.", "Use small cases, contradiction and even or odd arguments."))


@X.kind("figure", 4, [(6,), (7,), (8,)])
def _(m):
    c2, c4 = math.comb(m, 2), math.comb(m, 4)
    r = 1 + c2 + c4
    pts = {"O": (0, 0), **{f"p{i}": at(d, 3) for i, d in enumerate((20, 105, 170, 285))}}
    fig = geo_fig(pts, [circle("O", 3), *[seg(f"p{i}", f"p{j}") for i, j in combinations(range(4), 2)]], height=170)
    return P(f"Тойрог дээрх цэгүүдийг хос хосоор нь хэрчмээр холбоход дугуй хэсгүүдэд хуваагдана. Аль ч гурван хэрчим дотор талд нэг цэгт огтлолцохгүй. $1, 2, 3, 4, 5$ цэгээс $1, 2, 4, 8, 16$ хэсэг гарна. Зурагт $4$ цэгтэй үеийг үзүүлэв. Хэсгийн тоо нь хэрчмийн тоо ба дотоод огтлолцлын цэгийн тооны нийлбэрээс $1$-ээр их. ${m}$ цэгээс хэдэн хэсэг гарах вэ?", f"Points on a circle are joined in pairs by segments, which cut the disc into parts. No three segments meet at one point inside. With $1, 2, 3, 4, 5$ points there are $1, 2, 4, 8, 16$ parts. The figure shows $4$ points. The number of parts is $1$ more than the number of segments and inner crossing points together. How many parts do ${m}$ points give?",
             n(r), [(n(2 ** (m - 1)), "pattern-few", ("Хоёр дахин өсөх зүй тогтол энд эвдэрнэ. Хэрчим ба огтлолцлыг тоолоорой.", "The doubling pattern breaks here. Count the segments and the crossings.")), (n(r - 1), "arith", ("$1$-ийг нэмээгүй байна.", "The $1$ was not added.")), (n(1 + c2), "half-list", ("Огтлолцлын цэгүүдийг мартжээ.", "The crossing points were forgotten."))],
             (f"Хэрчмийн тоо: ${m} \\cdot {m-1} \\div 2 = {c2}$. Дөрвөн цэг бүр дотор талд яг нэг огтлолцол өгнө. ${m}$ цэгээс дөрвийг ${c4}$ янзаар авна. $1 + {c2} + {c4} = {r}$.", f"There are ${m} \\cdot {m-1} \\div 2 = {c2}$ segments. Every four points give exactly one inner crossing. Four of the ${m}$ points can be taken in ${c4}$ ways. $1 + {c2} + {c4} = {r}$."),
             ("Нэг огтлолцлын цэгийг тойрог дээрх хэдэн цэг тодорхойлох вэ?", "How many points on the circle fix one crossing?"), [f"Eq(1 + binomial({m}, 2) + binomial({m}, 4), {r})", "Eq(1 + binomial(4, 2) + binomial(4, 4), 8)", "Eq(1 + binomial(5, 2) + binomial(5, 4), 16)"], fig=fig)


def fits(t, m, L):
    """Is 'L liars' consistent when person k claims exactly k / at least k liars?"""
    return sum(1 for k in range(1, m + 1) if not (L == k if t == "e" else L >= k)) == L


@X.kind("multi-step", 4, [("e", 7), ("g", 6), ("g", 10)])
def _(t, m):
    sols = [k for k in range(m + 1) if fits(t, m, k)]
    assert len(sols) == 1
    r = sols[0]
    say = {"e": ("Бидний яг $k$ нь худалч", "Exactly $k$ of us are liars"), "g": ("Бидний дор хаяж $k$ нь худалч", "At least $k$ of us are liars")}[t]
    if t == "e":
        why = (f"Хэлсэн зүйлс хоорондоо зөрчилдөх тул хамгийн ихдээ нэг хүн үнэн хэлсэн. Бүгд худалч байсан бол ${m}$ дугаартай хүн үнэн хэлсэн болж зөрчилдөнө. Иймд яг нэг хүн үнэн хэлсэн, худалч ${r}$.", f"The claims contradict each other, so at most one person tells the truth. If all were liars, person number ${m}$ would be telling the truth, a contradiction. So exactly one is truthful and there are ${r}$ liars.")
        w = [(m, ("Тэгвэл хамгийн сүүлийн хүн үнэн хэлсэн болж зөрчилдөнө.", "Then the last person would be telling the truth, a contradiction.")), (1, ("Нэг л худалч байвал бусад нь бүгд үнэн хэлсэн болно. Харин тэдний хэлсэн зүйл хоорондоо зөрчилдөж байна.", "With one liar all the others would be truthful, but their claims contradict each other.")), (0, ("Худалч байхгүй бол бүгд үнэн хэлсэн болно. Харин тэдний хэлсэн зүйл хоорондоо зөрчилдөж байна.", "With no liars everyone would be truthful, but their claims contradict each other."))]
    else:
        why = (f"Худалчийн тоог $L$ гэе. $1$-ээс $L$ хүртэлх дугаартай хүмүүс үнэн, бусад ${m} - L$ хүн худал хэлсэн. ${m} - L = L$ тул $L = {r}$.", f"Let $L$ be the number of liars. People numbered from $1$ to $L$ tell the truth and the other ${m} - L$ lie. So ${m} - L = L$ and $L = {r}$.")
        w = [(m - 1, ("Тэгвэл сүүлийн хүнээс бусад нь бүгд үнэн хэлсэн болж, худалч нэг л үлдэнэ.", "Then everyone except the last person would be truthful, leaving only one liar.")), (m, ("Тэгвэл хүн бүрийн хэлсэн зүйл үнэн болж, худалч үлдэхгүй.", "Then everyone's claim would be true, leaving no liars.")), (1, ("Тэгвэл зөвхөн $1$ дугаартай хүн үнэн хэлсэн болж, бусад нь бүгд худалч болно.", "Then only person number $1$ would be truthful and all the others would be liars."))]
    return P(f"${m}$ хүнийг $1$-ээс ${m}$ хүртэл дугаарлав. Хүн бүр эсвэл үргэлж үнэн хэлдэг, эсвэл үргэлж худал хэлдэг худалч. Хүн бүр өөрийн дугаар $k$-г ашиглан «{say[0]}» гэв. Хэдэн худалч байна вэ?", f"${m}$ people are numbered from $1$ to ${m}$. Each of them either always tells the truth or is a liar, who always lies. Every person, whose number is $k$, says, “{say[1]}”. How many liars are there?",
             n(r), [(n(a), "arith", f) for a, f in w], why, ("Худалчийн тоог $L$ гэж аваад, хэн үнэн хэлснийг тодорхойлоорой.", "Let $L$ be the number of liars and work out who is telling the truth."), [f"Eq({m} - {r}, {1 if t == 'e' else r})"])


@X.kind("figure", 4, [("MON", 150, 40, 62), ("AOD", 145, 35, 48), ("BOC", 164, 36, 74)])
def _(ask, p, q, ab):
    cd = p - q - ab
    h = (p + q) // 2
    assert cd > 0 and 2 * h == p + q
    fig = rays({"A": 0, "M": ab / 2, "B": ab, "C": ab + q, "N": p - cd / 2, "D": p}, [("A", "M", None, dict(arcs=1)), ("M", "B", None, dict(arcs=1)), ("C", "N", None, dict(arcs=2)), ("N", "D", None, dict(arcs=2))], r=4.4, height=200)
    v = {"MON": h, "AOD": p, "BOC": q}
    g = [k for k in ("AOD", "MON", "BOC") if k != ask]
    two = ("Энэ нь $\\angle AOB + \\angle COD$.", "That is $\\angle AOB + \\angle COD$.")
    w = {"MON": [(p - q, "arith", two), ((p - q) // 2, "half-list", ("Хагасууд дээр $\\angle BOC$-г нэмээгүй байна.", "$\\angle BOC$ was not added to the halves.")), (p // 2, "whole-half", ("Биссектрисүүд бүтэн $\\angle AOD$-г хагаслаагүй.", "The bisectors do not halve the whole of $\\angle AOD$."))],
         "AOD": [(2 * h, "arith", ("$\\angle BOC$ хоёр удаа тоологджээ.", "$\\angle BOC$ was counted twice.")), (h + q, "arith", ("$\\angle MON$ дотор $\\angle BOC$ аль хэдийн орсон.", "$\\angle BOC$ is already inside $\\angle MON$.")), (2 * (h - q), "arith", two)],
         "BOC": [(p - h, "half-list", ("Энэ нь $\\angle AOM + \\angle NOD$.", "That is $\\angle AOM + \\angle NOD$.")), (2 * (p - h), "arith", two), (h // 2, "whole-half", ("$\\angle BOC$ нь $\\angle MON$-ийн хагас биш.", "$\\angle BOC$ is not half of $\\angle MON$."))]}[ask]
    why = {"MON": f"$\\angle AOB + \\angle COD = {p}^\\circ - {q}^\\circ = {p-q}^\\circ$, $\\angle MOB + \\angle CON = {(p-q)//2}^\\circ$, $\\angle MON = {(p-q)//2}^\\circ + {q}^\\circ = {h}^\\circ$.", "AOD": f"$\\angle MOB + \\angle CON = {h}^\\circ - {q}^\\circ = {h-q}^\\circ$, $\\angle AOM + \\angle NOD = {h-q}^\\circ$, $\\angle AOD = {h}^\\circ + {h-q}^\\circ = {p}^\\circ$.", "BOC": f"$\\angle AOM + \\angle NOD = {p}^\\circ - {h}^\\circ = {p-h}^\\circ$, $\\angle MOB + \\angle CON = {p-h}^\\circ$, $\\angle BOC = {h}^\\circ - {p-h}^\\circ = {q}^\\circ$."}[ask]
    give = [f"$\\angle {k} = {v[k]}^\\circ$" for k in g]
    return P(f"Зурагт $OM$ ба $ON$ нь харгалзан $\\angle AOB$ ба $\\angle COD$-ийн биссектрис. {', '.join(give)} бол $\\angle {ask}$ хэдэн градус вэ?", f"In the figure $OM$ and $ON$ are the bisectors of $\\angle AOB$ and $\\angle COD$. Given {' and '.join(give)}, how many degrees is $\\angle {ask}$?",
             deg(v[ask]), [(deg(x[0]), *x[1:]) for x in w], why, ("$\\angle AOB$ ба $\\angle COD$-г тус тусад нь олох боломжгүй. Нийлбэрийг нь ашиглаарай.", "$\\angle AOB$ and $\\angle COD$ cannot be found one by one. Use their sum."), [f"Eq(({p} + {q})/2, {h})", f"Eq(({p} - {q})/2 + {q}, {h})"], fig=fig)


@X.kind("multi-step", 5, [(20,), (30,), (50,)])
def _(K):
    good = [m for m in range(1, K + 1) if m * (m + 1) // 2 % 2 == 0]
    for m in range(1, 13):  # the sign argument, checked by trying every sign
        assert (m in good) == any(sum(s * k for s, k in zip(z, range(1, m + 1))) == 0 for z in product((1, -1), repeat=m))
    r = len(good)
    w = [(n(K // 2), "pattern-few", ("Тэгш, сондгой $n$ гэж ялгаж болохгүй. $n = 1, 2, 3, 4$ үеийг туршаарай.", "It does not depend on $n$ being even or odd. Try $n = 1, 2, 3, 4$."))] if K // 2 != r else []
    return P(f"$1, 2, 3, \\ldots, n$ тоо бүрийн өмнө $+$ эсвэл $-$ тэмдэг тавьж, нийлбэрийг $0$ болгох гэж байна. Жишээ нь $n = 3$ үед $1 + 2 - 3 = 0$. $1$-ээс ${K}$ хүртэлх натурал $n$ тоонуудын хэдэд нь ингэж болох вэ?", f"We want to put $+$ or $-$ in front of each of $1, 2, 3, \\ldots, n$ so that the total is $0$. For example, for $n = 3$ we have $1 + 2 - 3 = 0$. For how many natural numbers $n$ from $1$ to ${K}$ is this possible?",
             n(r), [*w, (n(K // 4), "half-list", ("Зөвхөн $4$-т хуваагддаг $n$-ийг тоолжээ. $n = 3$ үед ч болно.", "Only the $n$ divisible by $4$ were counted. It works for $n = 3$ too.")), (n(K // 3), "pattern-few", ("Зөвхөн $3$-т хуваагддаг $n$-ийг тоолжээ. $n = 4$ үед ч болно: $1 - 2 - 3 + 4 = 0$.", "Only the $n$ divisible by $3$ were counted. It also works for $n = 4$: $1 - 2 - 3 + 4 = 0$.")), (n(r + 2), "arith")],
             (f"Нэг тэмдэг солиход нийлбэр тэгш тоогоор өөрчлөгдөнө. Тиймээс $1 + 2 + \\ldots + n = \\frac{{n(n + 1)}}{{2}}$ тэгш байх ёстой. Энэ нь $n$-ийг $4$-т хуваахад $0$ эсвэл $3$ үлдэх үед биелнэ. Ийм $n$ бүрд үнэхээр болно: $1 + 2 - 3 = 0$, мөн дараалсан дөрвөн тооны хувьд $a - (a + 1) - (a + 2) + (a + 3) = 0$. Ийм $n$ нийт ${r}$.", f"Changing one sign changes the total by an even number. So $1 + 2 + \\ldots + n = \\frac{{n(n + 1)}}{{2}}$ must be even. This holds when $n$ leaves $0$ or $3$ on division by $4$. Every such $n$ does work: $1 + 2 - 3 = 0$, and for four consecutive numbers $a - (a + 1) - (a + 2) + (a + 3) = 0$. There are ${r}$ such $n$."),
             ("Нэг тэмдгийг солиход нийлбэрийн тэгш, сондгой чанар өөрчлөгдөх үү?", "Does changing one sign change whether the total is even or odd?"), [f"Eq(floor({K}/4) + floor(({K}+1)/4), {r})"])


@X.kind("reverse", 4, [(50, 0, 8, ("$50^\\circ$-аас ихгүй", "at most $50^\\circ$")), (40, 1, 10, ("$40^\\circ$-аас бага", "less than $40^\\circ$")), (24, 0, 15, ("$24^\\circ$-аас ихгүй", "at most $24^\\circ$"))])
def _(k, strict, r, t):
    good = lambda m: Q(360, m) < k if strict else Q(360, m) <= k
    assert good(r) and not good(r - 1)
    e = Q(360, r - 1)
    e = str(e) if e.q == 1 else f"\\left(\\frac{{{e.p}}}{{{e.q}}}\\right)"
    low = (f"${r-1}$ тэнцүү өнцөг авбал тус бүр яг ${k}^\\circ$ болно. Энэ нь ${k}^\\circ$-аас бага биш.", f"With ${r-1}$ equal angles each is exactly ${k}^\\circ$, which is not less than ${k}^\\circ$.") if strict else (f"${r-1}$ тэнцүү өнцөг авбал тус бүр нь ${k}^\\circ$-аас их болно.", f"With ${r-1}$ equal angles each one is larger than ${k}^\\circ$.")
    return P(f"Нэг цэгээс гарсан $n$ цацраг $360^\\circ$-ийг $n$ өнцөгт хуваана. Цацрагуудыг яаж ч байрлуулсан дор хаяж нэг өнцөг нь {t[0]} байх хамгийн бага $n$-ийг олоорой.", f"From one point, $n$ rays divide $360^\\circ$ into $n$ angles. Find the smallest $n$ for which at least one of the angles is {t[1]} however the rays are placed.",
             n(r), [(n(r - 1), "example-fits", low), (n(r + 1), "not-smallest", ("Энэ $n$ тохирно, гэхдээ үүнээс бага $n$ бас тохирно.", "This $n$ works, but a smaller $n$ works too.")), (n(180 // k + 1), "arith", ("Цэгийн эргэн тойрон дахь өнцгүүдийн нийлбэр $360^\\circ$, харин $180^\\circ$ биш.", "The angles round a point add to $360^\\circ$, not $180^\\circ$."))],
             (f"Эсрэгээр нь ийм өнцөг нэг ч байхгүй гэж үзье. Тэгвэл $n = {r}$ үед нийлбэр нь ${r} \\cdot {k}^\\circ = {r*k}^\\circ$-аас {'багагүй' if strict else 'их'} болж, $360^\\circ$ байхтай зөрчилдөнө. Харин $n = {r-1}$ үед бүх өнцөг ${e}^\\circ$ байж болох тул нөхцөл биелэхгүй.", f"Suppose there is no such angle. Then for $n = {r}$ the sum is {'at least' if strict else 'more than'} ${r} \\cdot {k}^\\circ = {r*k}^\\circ$, which contradicts the total of $360^\\circ$. For $n = {r-1}$ all the angles can be ${e}^\\circ$, so the condition fails."),
             ("Ийм өнцөг нэг ч байхгүй бол нийлбэр нь ямар байх вэ?", "What would the sum be if there were no such angle?"), [f"{r}*{k} {'>' if strict else '>='} 360", f"{r-1}*{k} {'<=' if strict else '<'} 360"])


PARTS = [A, B, C, D, E, F_, G, H, X]
