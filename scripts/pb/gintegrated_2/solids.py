# -*- coding: utf-8 -*-
"""Integrated Math 2 · Geometric measurement and modelling.

Skill: see a volume as slices and a formula as an equation, so that a solid can
be measured forwards, backwards, by its sections, by turning a plane region, by
its density and under a design condition.
What goes wrong: equal volumes are thought to need equal shapes, the sections of
a cone are averaged, the third is forgotten, a glued face is still counted,
radius and height change places in a turned region, lengths, areas and volumes
are scaled alike, density is averaged without weights.
Can do it: set up an equation, a graph, a sequence or an inequality from a solid,
solve it, and judge whether the result can exist.
"""
import math

import sympy as sp

from bank_kit import (WHY, F as fr, P, Part, Q, S, W, ang, arc, big, box_fig, circle, cone_fig, curve, cylinder_fig, dec,
                      geo_fig, lin, note, plane, polygon, rat, seg, table)

UNIT, PREFIX = "geometric-measurement-and-modelling", "im2-gm"
TITLE = ("Геометр хэмжилт ба загварчлал", "Geometric Measurement & Modelling")
BLURB = ("Эзэлхүүнийг огтлолоор ойлгох, томьёог буцааж ашиглах, гадаргуу, огтлол ба эргэлтийн бие, нягт, зохион бүтээх бодлого.",
         "Volume through sections, formulas used backwards, surfaces, cross-sections and solids of revolution, density and design.")
MASTERY = {
    "skill": ("Биетийн эзэлхүүн, гадаргуу, огтлол, нягтыг тэгшитгэл, график, дараалал, тэнцэтгэл биштэй холбож бодно.",
              "Join the volume, surface, sections and density of a solid with equations, graphs, sequences and inequalities."),
    "mistakes": [
        ("Конусын огтлолын талбай өндрөөр жигд багасна гэж бодох.", "Thinking that the section area of a cone falls evenly with the height."),
        ("Пирамид, конусын гуравны нэгийг мартах.", "Forgetting the third in a pyramid or a cone."),
        ("Наалдаж далд орсон талыг гадаргууд тооцох.", "Counting a glued, hidden face in the surface."),
        ("Дүрсийг эргүүлэхэд радиус ба өндрийг солих.", "Swapping radius and height when a region is turned."),
        ("Урт, талбай, эзэлхүүнийг ижил дахин өсгөх.", "Scaling lengths, areas and volumes by the same factor."),
        ("Хоёр хэсгийн нягтыг шууд дундажлах.", "Averaging two densities without weights."),
    ],
    "canDo": ("Биетээс тэгшитгэл, график эсвэл нөхцөл гаргаж бодоод, хариу бодит байдалд боломжтой эсэхийг шалгана.",
              "Set up an equation, a graph or a condition from a solid, solve it, and check that the answer can exist."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "off-by-one": ("Зэргэлдээ тоо гарчээ. Олсон тоогоо нөхцөлд орлуулж шалгаарай.", "This is one step off. Put the number back into the condition."),
    "third-forgotten": ("Гуравны нэгийг мартжээ.", "The third was forgotten."),
})
MN, EN = 0, 1
y_ = sp.Symbol("y")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def cm3(v):
    return u(v, "см³", "cm³")


def cm2(v):
    return u(v, "см²", "cm²")


def pi_(v):
    """A rational multiple of pi as printed: pi_(Q(32, 3)) -> \\frac{32\\pi}{3}."""
    v = Q(v)
    top = ("" if v.p == 1 else str(v.p)) + "\\pi"
    return top if v.q == 1 else fr(top, v.q)


def np_(v):
    return f"${pi_(v)}$"


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def others(L, ok, fb):
    return [(f"${c}$", "other-letter", fb(c) if callable(fb) else fb) for c in L if c != ok]


GREY = "#c5cad3"


def paper(w, h, shapes, notes=(), extra=(), pts=None, height=150):
    """Squared paper w by h with shapes [(corners, …)] shaded on it and notes [(x, y, text)]."""
    p, o = {}, []
    for i in range(w + 1):
        p[f"v{i}"], p[f"V{i}"] = (i, 0), (i, h)
        o.append(seg(f"v{i}", f"V{i}", color=GREY))
    for i in range(h + 1):
        p[f"h{i}"], p[f"H{i}"] = (0, i), (w, i)
        o.append(seg(f"h{i}", f"H{i}", color=GREY))
    for j, s in enumerate(shapes):
        ids = [f"s{j}_{i}" for i in range(len(s))]
        p.update(zip(ids, s))
        o.append(polygon(*ids, fill=True))
        o += [seg(a, b) for a, b in zip(ids, ids[1:] + ids[:1])]
    for j, (x, y, t) in enumerate(notes):
        p[f"n{j}"] = (x, y)
        o.append(note(f"n{j}", t))
    p.update(pts or {})
    return geo_fig(p, [*o, *extra], height=height)


def width(poly, y):
    """How much of the level y lies inside a polygon (exact)."""
    xs = []
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        if (b <= y < d) or (d <= y < b):
            xs.append(Q(a) + (Q(y) - b) * (Q(c) - a) / (Q(d) - b))
    xs.sort()
    return sum(xs[1::2]) - sum(xs[::2])


def area(ps):
    return abs(sum(Q(a[0]) * b[1] - Q(b[0]) * a[1] for a, b in zip(ps, ps[1:] + ps[:1]))) / 2


# ---------------------------------------------------------------- A
PA = Part("A", 1, ("Огтлол ба эзэлхүүн", "Slices and volume"),
          ("Биетийг нимгэн хэвтээ зүсмүүдийн овоолго гэж хараарай.", "See a solid as a pile of thin horizontal slices."),
          ("Хэвтээ огтлолын талбайгаар эзэлхүүнийг жиших ба олох.", "Compare and find volumes from the areas of horizontal sections."),
          ("Өндөр нь тэнцүү хоёр биетийн огтлолын талбай түвшин бүр дээр тэнцүү бол эзэлхүүн нь тэнцүү (Кавальерийн зарчим).",
           "If two solids have equal heights and equal section areas at every level, their volumes are equal (Cavalieri's principle)."))

SEC = [
    (6, [("квадрат, тал нь $y + 3$", "square, side $y + 3$", (y_ + 3) ** 2), ("тэгш өнцөгт, $y + 1$ ба $y + 5$", "rectangle, $y + 1$ by $y + 5$", (y_ + 1) * (y_ + 5)),
         ("тэгш өнцөгт, $y + 2$ ба $y + 4$", "rectangle, $y + 2$ by $y + 4$", (y_ + 2) * (y_ + 4)), ("тэгш өнцөгт, $y$ ба $y + 6$, түүнээс тусдаа $3$ талтай квадрат", "rectangle, $y$ by $y + 6$, and a separate square of side $3$", y_ * (y_ + 6) + 9)]),
    (5, [("квадрат, тал нь $5 - y$", "square, side $5 - y$", (5 - y_) ** 2), ("тэгш өнцөгт, $5 - y$ ба $5 + y$", "rectangle, $5 - y$ by $5 + y$", (5 - y_) * (5 + y_)),
         ("$5$ талтай квадрат, дотроо $y$ талтай квадрат нүхтэй", "square of side $5$ with a square hole of side $y$", 25 - y_ ** 2), ("тэгш өнцөгт, $5$ ба $5 - y$", "rectangle, $5$ by $5 - y$", 5 * (5 - y_))]),
    (4, [("тэгш өнцөгт гурвалжин, катетууд нь $2y$ ба $y + 4$", "right triangle, legs $2y$ and $y + 4$", y_ * (y_ + 4)), ("квадрат, тал нь $y + 2$", "square, side $y + 2$", (y_ + 2) ** 2),
         ("тэгш өнцөгт, $y$ ба $y + 2$", "rectangle, $y$ by $y + 2$", y_ * (y_ + 2)), ("$y + 2$ талтай квадрат, дотроо $2$ талтай квадрат нүхтэй", "square of side $y + 2$ with a square hole of side $2$", (y_ + 2) ** 2 - 4)]),
]


@PA.kind("compare", 1, [0, 1, 2])
def _(i):
    h, rows = SEC[i]
    L = "KLMN"
    ex = [sp.expand(r[2]) for r in rows]
    pairs = [(a, b) for a in range(4) for b in range(a) if ex[a] == ex[b]]
    assert len(pairs) == 1
    b, a = pairs[0]
    a, b = min(a, b), max(a, b)
    assert all(e.subs(y_, Q(t, 7) * h) > 0 for e in ex for t in range(1, 7))
    ans = f"${L[a]},\\ {L[b]}$"
    tx = lambda e: sp.latex(e)
    tb = lambda k, h1, h2: table([h1, h2], [[f"${c}$", r[k]] for c, r in zip(L, rows)])
    alt = [(p, q) for p in range(4) for q in range(p + 1, 4) if (p, q) != (a, b)][:4]
    val = lambda e: int(e.subs(y_, 1))
    w = []
    for p, q in alt:
        if val(ex[p]) != val(ex[q]):
            w.append((f"${L[p]},\\ {L[q]}$", "expand", (f"$y = 1$ үед ${L[p]}$ биетийн огтлолын талбай ${val(ex[p])}$, ${L[q]}$ биетийнх ${val(ex[q])}$ тул тэнцэхгүй.", f"At $y = 1$ the section of ${L[p]}$ has area ${val(ex[p])}$ and that of ${L[q]}$ has area ${val(ex[q])}$, so they differ.")))
    lst = ", ".join(f"${c}$: ${tx(e)}$" for c, e in zip(L, ex))
    return P(f"Дөрвөн биет бүгд ${h}$ см өндөртэй. Хүснэгтэд суурийн хавтгайгаас $y$ см өндөрт авсан хэвтээ огтлолыг өгөв ($0 < y < {h}$).{tb(0, 'Биет', 'Огтлол')}Эзэлхүүн нь тэнцүү хоёр биетийн үсгийг таслалаар зааглан бичээрэй.",
             f"Four solids are all ${h}$ cm high. The table gives the horizontal section at height $y$ cm above the plane of the base ($0 < y < {h}$).{tb(1, 'Solid', 'Section')}Two of the solids have equal volumes. Write their two letters, separated by a comma.",
             ans, w, (f"Огтлолын талбайг $y$-ээр илэрхийлж хаалтыг нээнэ. {lst}. ${L[a]}$ ба ${L[b]}$ биетийн огтлолын талбай өндөр бүр дээр тэнцүү тул эзэлхүүн нь тэнцүү. Өөр ийм хос байхгүй.",
                      f"Write each area in terms of $y$ and open the brackets. {lst}. The sections of ${L[a]}$ and ${L[b]}$ have equal areas at every height, so the volumes are equal. No other two of the solids have equal volumes."),
             ("Дүрс нь адил байх албагүй. Огтлолын талбайнуудыг хаалтыг нь нээж жишээрэй.", "The shapes need not look alike. Open the brackets and compare the areas of the sections."),
             [f"Eq(expand(({ex[a]})-({ex[b]})), 0)", *[f"Ne(integrate({ex[p]},(y,0,{h})), integrate({ex[q]},(y,0,{h})))" for p in range(4) for q in range(p) if (q, p) != (a, b)]])


@PA.kind("figure", 1, [(8, 2, 2), (9, 1, 3), (9, 4, Q(3, 2))])
def _(a, b, k):
    assert Q(a, b) == Q(k) ** 2
    d = 4 * (a - b)
    return P("$A$ ба $B$ цилиндр саванд ус хийжээ. Зурагт усны эзэлхүүн $V$ (см³) усны гүн $h$ (см)-ээс хэрхэн хамаарахыг хоёр шулуунаар үзүүлэв. $A$ савны суурийн радиус $B$ савныхаас хэд дахин их вэ?",
             "Water is poured into two cylindrical vessels $A$ and $B$. The two lines in the figure show how the volume of water $V$ (cm³) depends on its depth $h$ (cm). How many times as long as the base radius of $B$ is that of $A$?",
             n(k), [(n(Q(a, b)), "area-ratio", ("Энэ нь суурийн талбайнуудын харьцаа. Радиус квадрат зэрэгт ордог.", "That is the ratio of the base areas. The radius is squared in them.")),
                    (n(Q(a, b) ** 2), "square-for-root", ("Квадрат язгуур авахын оронд квадрат зэрэгт дэвшүүлжээ.", "The ratio was squared instead of taking its root.")),
                    (n(d), "difference", ("$h = 4$ үеийн эзэлхүүний ялгаврыг авчээ. «Хэд дахин» гэвэл хуваана.", "This is the difference of the volumes at $h = 4$. “How many times” asks for a quotient."))],
             (f"$h = 4$ үед $A$ саванд ${4*a}$ см³, $B$ саванд ${4*b}$ см³ ус байна. $V = \\pi r^2 h$ тул гүн нь ижил үед эзэлхүүн суурийн талбай шиг харьцана: ${rat(Q(a, b))}$. Радиусуудын харьцаа $\\sqrt{{{rat(Q(a, b))}}} = {rat(k)}$.",
              f"At $h = 4$ there are ${4*a}$ cm³ in $A$ and ${4*b}$ cm³ in $B$. Since $V = \\pi r^2 h$, volumes at equal depth compare like the base areas: ${rat(Q(a, b))}$. The ratio of the radii is $\\sqrt{{{rat(Q(a, b))}}} = {rat(k)}$."),
             ("Гүн нь ижил байхад хоёр савны усны эзэлхүүнийг жишээрэй.", "Compare the volumes in the two vessels at the same depth."),
             [f"Eq(sqrt(Rational({a},{b})), {S(k)})"],
             fig=plane(x=(0, 6), y=(0, 40), xStep=1, yStep=4, data=True, xLabel="h", yLabel="V", paths=[[(0, 0), (40 / a, 40)], [(0, 0), (6, 6 * b)]], points=[(4, 4 * a, "A"), (4, 4 * b, "B")]))


@PA.kind("figure", 2, [([(0, 4, 60), (4, 10, 30), (10, 14, 50)], 520), ([(0, 3, 50), (3, 7, 80), (7, 12, 40)], 390), ([(0, 5, 40), (5, 8, 100), (8, 12, 60)], 680)])
def _(pc, V):
    left, steps, h = V, [], None
    for a, b, s in pc:
        v = (b - a) * s
        if left > v:
            left -= v
            steps.append((a, b, s, v))
        else:
            h = a + Q(left, s)
            last = (a, s, left)
            break
    tot = sum(v for *_, v in steps)
    path = [(0, pc[0][2])]
    for i, (a, b, s) in enumerate(pc):
        path += [(a, s), (b, s)]
    H = pc[-1][1]
    way = ", ".join(f"${b - a} \\cdot {s} = {v}$" for a, b, s, v in steps)
    full = sum((b - a) * s for a, b, s in pc)
    assert V < full
    return P(f"Ваар нь бие биенийхээ дээр байрлах гурван шулуун призмээс тогтоно. Зурагт хэвтээ огтлолын талбай $S$ (см²) суурийн хавтгайгаас хэмжсэн өндөр $y$ (см)-ээс хэрхэн хамаарахыг үзүүлэв. Хоосон ваарт ${V}$ см³ ус хийвэл усны гүн хэдэн сантиметр болох вэ?",
             f"A vase is made of three right prisms, one above another. The figure shows how the area $S$ (cm²) of the horizontal section depends on the height $y$ (cm) above the base. ${V}$ cm³ of water are poured into the empty vase. How many centimetres deep is the water?",
             u(h, "см", "cm"), [(u(Q(V, pc[0][2]), "см", "cm"), "one-area", ("Бүх өндөрт огтлолыг доод хэсгийнхтэй ижил гэж үзжээ.", "This takes the section to be the same as at the bottom all the way up.")),
                                (u(last[0], "см", "cm"), "part-left", ("Энэ түвшинд бүх ус багтаагүй байна. Үлдсэн усыг дараагийн хэсэгт хийнэ.", "Not all of the water fits up to this level. The rest goes into the next part.")),
                                (u(Q(V * H, full), "см", "cm"), "mean-area", ("Огтлолын дундаж талбайг хэрэглэжээ. Доод хэсгүүд бүтэн дүүрсэн тул хэсэг бүрийг тусад нь тооцоорой.", "The mean area of the sections was used. The lower parts are full, so work part by part.")),
                                (u(Q(V, last[1]), "см", "cm"), "one-area", ("Бүх өндөрт огтлолыг нэг ижил гэж үзжээ.", "This takes one and the same section at every height."))],
             (f"Бүтэн дүүрэх хэсэг бүрийн эзэлхүүн нь өндөр ба $S$-ийн үржвэр: {way} (см³). Үлдсэн ус ${V} - {tot} = {last[2]}$ см³, түүний гүн ${last[2]} : {last[1]} = {rat(h - last[0])}$ см. Нийт ${last[0]} + {rat(h - last[0])} = {rat(h)}$ см.",
              f"The volume of each full part is its height times $S$: {way} (cm³). ${V} - {tot} = {last[2]}$ cm³ of water are left, and they are ${last[2]} : {last[1]} = {rat(h - last[0])}$ cm deep. In all ${last[0]} + {rat(h - last[0])} = {rat(h)}$ cm."),
             ("Доод призмээс эхлээд хэдэн см³ ус багтахыг дараалан тооцоорой.", "Start from the lowest prism and count how many cm³ each one holds."),
             ["Eq(" + "+".join(f"{b - a}*{s}" for a, b, s, _ in steps) + f"+{S(h - last[0])}*{last[1]}, {V})"],
             fig=plane(x=(0, 14), y=(0, 100), xStep=1, yStep=10, data=True, xLabel="y", yLabel="S", paths=[[(a, s), (b, s)] for a, b, s in pc], verticals=[dict(x=b, dashed=True) for a, b, s in pc[:-1]]))


SHP = [
    ([[[(1, 1), (5, 1), (3, 5)]], [[(6, 1), (10, 1), (11, 5)]], [[(12, 3), (14, 1), (16, 3), (14, 5)]], [[(17, 1), (21, 1), (19, 3), (20, 5), (17, 3)]]], 2),
    ([[[(1, 1), (4, 1), (6, 5), (3, 5)]], [[(7, 1), (11, 1), (10, 5), (8, 5)]], [[(12, 1), (15, 1), (15, 5), (12, 5)]], [[(16, 1), (19, 1), (21, 3), (19, 5), (16, 5), (18, 3)]]], 1),
    ([[[(1, 5), (5, 5), (4, 1)]], [[(6, 5), (10, 5), (10, 1)]], [[(14, 1), (14, 3), (16, 5), (12, 5), (12, 3)]], [[(17, 1), (21, 1), (17, 5)]]], 3),
]


@PA.kind("figure", 2, [0, 1, 2])
def _(i):
    sh, odd = SHP[i]
    L = "KLMN"
    lev = [Q(t, 8) + 1 for t in range(1, 32)]
    prof = [tuple(sum(width(p, y) for p in s) for y in lev) for s in sh]
    ar = [sum(area(p) for p in s) for s in sh]
    good = [j for j in range(4) if j != odd]
    assert len(set(ar)) == 1 and all(prof[j] == prof[good[0]] for j in good) and prof[odd] != prof[good[0]]
    y0 = {0: 4, 1: 2, 2: 2}[i]
    wv = lambda j: sum(width(p, y0) for p in sh[j])
    assert wv(odd) != wv(good[0])
    ng = [(2.6, .4, "K"), (8, .4, "L"), (14, .4, "M"), (19, .4, "N")]
    fb = lambda c: (f"Бусад хоёр биетийн огтлолтой жишээрэй. ${c}$-ийн өргөн түвшин бүр дээр тэднийхтэй тэнцүү.", f"Compare it with the sections of two other solids. The width of ${c}$ equals theirs at every level.")
    return P("Зурагт дөрвөн шулуун призмийн урд талсыг дөрвөлжин нүдтэй цаасан дээр зурав. Призмүүд хажуугаараа хэвтэж байгаа, гүн нь бүгд ижил. $K$, $L$, $M$, $N$ призмийн эзэлхүүн бүгд тэнцүү. Гурвынх нь хэвтээ огтлолын талбай түвшин бүр дээр хоорондоо тэнцүү. Үлдсэн нэг призмийн үсгийг бичээрэй.",
             "The figure shows the front faces of four right prisms on squared paper. The prisms lie on their sides and all are equally deep. $K$, $L$, $M$ and $N$ all have the same volume. For three of them the horizontal sections have equal areas at every level. Write the letter of the other prism.",
             f"${L[odd]}$", others(L, L[odd], fb),
             (f"Гүн нь ижил тул огтлолын талбай урд талсын өргөнөөс хамаарна. Доод ирмэгийн түвшнээс ${y0 - 1}$ нүд дээш авсан өргөн: ${L[odd]}$ дээр ${rat(wv(odd))}$ нүд, бусад гурав дээр ${rat(wv(good[0]))}$ нүд. Иймд өөр нь ${L[odd]}$. Эзэлхүүн тэнцүү байх нь огтлолууд тэнцүү гэсэн үг биш.",
              f"The depth is the same, so the area of a section depends on the width of the front face. At ${y0 - 1}$ {'square' if y0 == 2 else 'squares'} above the lowest level the width is ${rat(wv(odd))}$ for ${L[odd]}$ and ${rat(wv(good[0]))}$ for the other three. So the different one is ${L[odd]}$. Equal volumes do not mean equal sections."),
             ("Нэг түвшинд хэвтээ шугам татаад, дүрс бүрийн дотор орсон хэсгийн уртыг жишээрэй.", "Draw a horizontal line at one level and compare the lengths inside each shape."),
             [f"Ne({S(wv(odd))}, {S(wv(good[0]))})", f"Eq({S(ar[odd])}, {S(ar[good[0]])})"], fig=paper(22, 6, [p for s in sh for p in s], ng, height=130))


@PA.kind("reverse", 2, [(5, (90, 70, 60, 40, 30)), (2, (50, 44, 30, 20, 6)), (10, (36, 30, 20, 14, 10))])
def _(t, A):
    lo, hi = t * sum(A[1:]), t * sum(A[:-1])
    al = t * sum(A)
    H = [t * i for i in range(5)]
    tb = lambda a, b: table([a, *[f"${h}$" for h in H]], [[b, *[f"${v}$" for v in A]]])
    pr = lambda a, b: f"$({a},\\ {b})$"
    return P(f"Шавар баримлын суурь нь хавтгай, дээшлэх тусам хэвтээ огтлолын талбай нь багасна.{tb('Өндөр (см)', 'Огтлол (см²)')}${H[-1]}$ см өндөр хүртэлх хэсгийг ${t}$ см зузаан дөрвөн үеэр хуваав. Үе бүрийг доод талынх нь, дараа нь дээд талынх нь талбайгаар призм гэж тооцвол $a < V < b$ гэсэн үнэлгээ гарна. $(a,\\ b)$ хосыг см³-ээр бичээрэй.",
             f"A clay model has a flat base, and the higher up, the smaller the area of its horizontal section.{tb('Height (cm)', 'Section (cm²)')}The part up to a height of ${H[-1]}$ cm is divided into four layers, each ${t}$ cm thick. If every layer is counted as a prism, once with the area of its lower face and once with that of its upper face, the result is an estimate $a < V < b$. Write the pair $(a,\\ b)$ in cm³.",
             pr(lo, hi), [(pr(sum(A[1:]), sum(A[:-1])), "thickness-forgotten", (f"Талбайнуудыг нэмсэн боловч үеийн зузаан ${t}$ см-ээр үржүүлээгүй байна.", f"The areas were added but not multiplied by the thickness of ${t}$ cm.")),
                          (pr(lo, al), "five-layers", ("Үе нь дөрөв. Дээд үнэлгээнд таван талбайг бүгдийг нь авчээ.", "There are four layers, but all five areas were used for the upper estimate.")),
                          (pr(4 * t * A[-1], 4 * t * A[0]), "one-prism", ("Биетийг бүхэлд нь нэг призм гэж үзжээ. Үе бүрд өөрийнх нь талбайг аваарай.", "The whole solid was taken as one prism. Use the areas of each layer."))],
             (f"Дээд талынх нь талбайгаар: $a = {t}({' + '.join(map(str, A[1:]))}) = {lo}$. Доод талынх нь талбайгаар: $b = {t}({' + '.join(map(str, A[:-1]))}) = {hi}$. Иймд ${lo} < V < {hi}$.",
              f"With the upper faces: $a = {t}({' + '.join(map(str, A[1:]))}) = {lo}$. With the lower faces: $b = {t}({' + '.join(map(str, A[:-1]))}) = {hi}$. So ${lo} < V < {hi}$."),
             ("Үе бүр доод талаасаа багасдаг. Аль талбай нь үеийг хэтрүүлж, аль нь дутуу тооцох вэ?", "Every layer gets smaller upwards. Which area counts too much and which too little?"),
             [f"Eq({t}*({'+'.join(map(str, A[1:]))}), {lo})", f"Eq({hi}-{lo}, {t}*({A[0]}-{A[-1]}))"])


@PA.kind("figure", 3, [(2, 10, 6), (12, 4, 5), (3, 9, 8)])
def _(a, b, h):
    V = Q(a + b, 2) * h
    top = 12
    return P(f"Биетийн өндөр ${h}$ см. Зурагт хэвтээ огтлолын талбай $S$ (см²) өндөр $y$ (см)-ээс хэрхэн хамаарахыг үзүүлэв. График нь хэрчим байна. Биетийн эзэлхүүнийг олоорой.",
             f"A solid is ${h}$ cm high. The figure shows how the area $S$ (cm²) of its horizontal section depends on the height $y$ (cm). The graph is a line segment. Find the volume of the solid.",
             cm3(V), [(cm3(a * h), "bottom-only", ("Огтлолыг бүх өндөрт доод суурьтай тэнцүү гэж үзжээ.", "This takes every section to be equal to the lower base.")),
                      (cm3(b * h), "top-only", ("Огтлолыг бүх өндөрт дээд суурьтай тэнцүү гэж үзжээ.", "This takes every section to be equal to the upper base.")),
                      (cm3((a + b) * h), "not-halved", ("Хоёр суурийн талбайн нийлбэрийг хагаслаагүй байна.", "The sum of the two areas was not halved."))],
             (f"$1$ см гүнтэй, урд талс нь ${a}$ см ба ${b}$ см суурьтай, ${h}$ см өндөртэй трапец байх хажуугаараа хэвтсэн призм авъя. Түүний огтлолын талбай өндөр бүр дээр зурагтай тэнцүү. Кавальерийн зарчмаар $V = \\frac{{{a} + {b}}}{{2}} \\cdot {h} \\cdot 1 = {rat(V)}$ см³.",
              f"Take a prism lying on its side, $1$ cm deep, whose front face is a trapezoid with parallel sides ${a}$ cm and ${b}$ cm and height ${h}$ cm. Its section has the area in the figure at every height. By Cavalieri's principle $V = \\frac{{{a} + {b}}}{{2}} \\cdot {h} \\cdot 1 = {rat(V)}$ cm³."),
             ("Огтлол нь яг ингэж өөрчлөгддөг илүү танил биет зохиогоорой.", "Think of a more familiar solid whose sections change in just this way."),
             [f"Eq(integrate({a}+Rational({b - a},{h})*y,(y,0,{h})), {S(V)})"],
             fig=plane(x=(0, 10), y=(0, top), xStep=1, yStep=1, data=True, xLabel="y", yLabel="S", paths=[[(0, a), (h, b)]], points=[(0, a), (h, b)]))


# ---------------------------------------------------------------- B
PB = Part("B", 2, ("Томьёонууд хаанаас гардаг вэ", "Where the formulas come from"),
          ("Гуравны нэг ба бөмбөрцгийн томьёог биетийг хуваах, жиших замаар тайлбарлана.", "Explain the third and the formula for a ball by cutting and comparing solids."),
          ("Пирамид, конус, бөмбөрцгийн эзэлхүүнийг хуваах ба жиших аргаар үндэслэх.", "Justify the volumes of a pyramid, a cone and a ball by cutting and comparing."),
          ("Пирамид ба конус: $V = \\frac{1}{3}Bh$, $B$ нь суурийн талбай, $h$ нь өндөр. Бөмбөрцөг: $V = \\frac{4}{3}\\pi r^3$, гадаргуу нь $4\\pi r^2$.",
           "Pyramid and cone: $V = \\frac{1}{3}Bh$, where $B$ is the area of the base and $h$ the height. Ball: $V = \\frac{4}{3}\\pi r^3$, surface $4\\pi r^2$."))


FACE = {"bottom": "доод", "top": "дээд", "left": "зүүн", "right": "баруун", "front": "урд", "back": "ард"}


@PB.kind("figure", 1, [("bottom", 8, "top", 12, "left", 5, "right"), ("front", 9, "back", 6, "bottom", 4, "top"), ("left", 7, "right", 14, "top", 16, "bottom")])
def _(f1, c1, f2, c2, f3, one, f4):
    g = [(FACE[f1], f1, c1), (FACE[f2], f2, c2), (FACE[f3], f3, one)]
    tot, ask = c1 + c2, (FACE[f4], f4)
    v = tot - one
    assert 0 < v
    gm = ", ".join(f"{a} талст тулсан нь ${c}$ см³" for a, _, c in g)
    ge = ", ".join(f"the one on the {b} face ${c}$ cm³" for _, b, c in g)
    return P(f"$P$ нь тэгш өнцөгт параллелепипедийн доторх цэг. $P$ цэгийг бүх оройтой холбоход параллелепипед нь $P$ оройтой, талс бүр дээр нэг суурьтай зургаан пирамидад хуваагдана. Эзэлхүүн нь: {gm}. {ask[0].capitalize()} талст тулсан пирамидын эзэлхүүнийг олоорой.",
             f"$P$ is a point inside a rectangular box. Joining $P$ to all the corners cuts the box into six pyramids with top $P$, one on each face. Their volumes are: {ge}. Find the volume of the pyramid on the {ask[1]} face.",
             cm3(v), [(cm3(abs(c1 - c2) + one), "wrong-pairs", ("Эсрэг талсууд дээрх хоёр пирамидыг хосолж нэмээрэй.", "Pair the pyramids that stand on opposite faces.")),
                      (cm3(tot), "halfway", ("Энэ нь эсрэг хоёр талс дээрх пирамидын нийлбэр.", "That is the sum of two pyramids on opposite faces.")),
                      (cm3(tot + one), "added", ("Хосын нийлбэрээс хасах ёстой тоог нэмжээ.", "The known one must be subtracted from the sum of a pair, not added.")),
                      (cm3(3 * tot), "whole-box", ("Энэ нь параллелепипедийн бүтэн эзэлхүүн.", "That is the volume of the whole box."))],
             (f"Эсрэг хоёр талсын талбай нь $B$, хоорондын зай нь $h$ байг. $P$ цэгээс энэ хоёр талс хүртэлх зайн нийлбэр $h$ тул хоёр пирамидын эзэлхүүний нийлбэр $\\frac{{1}}{{3}}Bh$, өөрөөр хэлбэл параллелепипедийн гуравны нэг. Эсрэг хос бүрд энэ нийлбэр ижил: ${g[0][2]} + {g[1][2]} = {tot}$. Иймд ${tot} - {one} = {v}$ см³.",
              f"Let two opposite faces have area $B$ and distance $h$. The distances from $P$ to these faces add up to $h$, so the two pyramids together have volume $\\frac{{1}}{{3}}Bh$, a third of the box. Every opposite pair has the same sum: ${g[0][2]} + {g[1][2]} = {tot}$. So the volume is ${tot} - {one} = {v}$ cm³."),
             ("Эсрэг талсууд дээр тулсан хоёр пирамидын өндрийн нийлбэр хэдтэй тэнцүү вэ?", "What do the heights of two pyramids on opposite faces add up to?"),
             [f"Eq({g[0][2]}+{g[1][2]}, {one}+{v})"],
             fig=_pbox())


def _pbox():
    f = box_fig(6, 4, 4, extra=[seg("Z", c, color="accent") for c in ("P0", "P1", "Q1", "Q0")] + [note("zz", "P")], more={"Z": (4.1, 2.9), "zz": (4.1, 3.4)})
    return f


@PB.kind("figure", 2, [(4,), (3,), (5,)])
def _(k):
    f = Q(sum(i * i for i in range(1, k + 1)), k ** 3)
    ans = f - Q(1, 3)
    low = Q(1, 3) - Q(sum(i * i for i in range(1, k)), k ** 3)
    linear = Q(sum(range(1, k + 1)), k ** 2) - Q(1, 3)
    pts, o = {"a": (0, 0), "b": (6, 0), "c": (6, 5), "d": (0, 5), "s": (3, 5)}, []
    o += [seg("a", "b"), seg("b", "c", dashed=True), seg("c", "d", dashed=True), seg("d", "a", dashed=True)]
    st = []
    for i in range(k):
        w = 6 * (k - i) / k / 2
        st.append([(3 - w, 5 * i / k), (3 + w, 5 * i / k), (3 + w, 5 * (i + 1) / k), (3 - w, 5 * (i + 1) / k)])
    for i, q in enumerate(st):
        ids = [f"t{i}{j}" for j in range(4)]
        pts.update(zip(ids, q))
        o.append(polygon(*ids, fill=True))
        o += [seg(x, y) for x, y in zip(ids, ids[1:] + ids[:1])]
    o += [seg("a", "s", color="blue"), seg("b", "s", color="blue")]
    sm = " + ".join(f"{i}^2" for i in range(1, k + 1))
    sd = f"{fr(1, k)}, {fr(2, k)}, " + ("1" if k == 3 else "\\ldots, 1")
    return P(f"Квадрат суурьтай пирамидын өндрийг ${k}$ тэнцүү хэсэгт хуваагаад, хэсэг бүрд доод огтлолтойгоо ижил суурьтай тэгш өнцөгт хавтан тавьжээ. Зурагт урдаас нь харуулав: шатлан буурсан биет будагдсан, пирамид цэнхэр хэрчмээр, пирамидыг багтаасан хайрцаг тасархай шугамаар тэмдэглэгдсэн. Шаталсан биет пирамидаас илүү гарах эзэлхүүн хайрцгийн эзэлхүүний ямар хэсэг вэ? Бутархайгаар бичээрэй.",
             f"The height of a pyramid with a square base is divided into ${k}$ equal parts, and in each part lies a flat square block with the same base as the lower section there. The figure shows the front view: the stepped solid is shaded, the pyramid is drawn with blue lines and the box around it is dashed. What part of the volume of the box is the extra volume of the stepped solid over the pyramid? Write a fraction.",
             n(ans), [(n(f), "halfway", ("Энэ нь шаталсан биет хайрцгийн ямар хэсэг болох. Пирамидынхыг хасаарай.", "That is the part of the box filled by the stepped solid. Subtract the pyramid.")),
                      (n(linear), "side-not-squared", ("Хавтангийн суурь квадрат тул талуудын харьцааг квадрат зэрэгт дэвшүүлнэ.", "The blocks have square bases, so the ratio of the sides must be squared.")),
                      (n(low), "blocks-inside", ("Хавтангуудыг дээд огтлолоор нь авчээ. Зурагт хавтан бүр пирамидаас том байна.", "The blocks were taken with the upper sections. In the figure each block sticks out of the pyramid."))],
             (f"Хайрцгийн суурийн тал ба өндрийг $1$ гэе. Хавтангуудын суурийн тал ${sd}$, зузаан нь $\\frac{{1}}{{{k}}}$. Шаталсан биет: $\\frac{{{sm}}}{{{k}^3}} = {rat(f)}$. Пирамид: $\\frac{{1}}{{3}}$. Ялгавар нь ${rat(f)} - \\frac{{1}}{{3}} = {rat(ans)}$.",
              f"Let the side of the base and the height of the box be $1$. The sides of the blocks are ${sd}$, and each is $\\frac{{1}}{{{k}}}$ thick. The stepped solid is $\\frac{{{sm}}}{{{k}^3}} = {rat(f)}$ and the pyramid $\\frac{{1}}{{3}}$. The difference is ${rat(f)} - \\frac{{1}}{{3}} = {rat(ans)}$."),
             ("Хавтан бүрийн суурь ба зузааныг хайрцгийнхтай жишээрэй.", "Compare the base and the thickness of each block with those of the box."),
             [f"Eq(Sum((i*Rational(1,{k}))**2*Rational(1,{k}),(i,1,{k})).doit()-Rational(1,3), {S(ans)})"], fig=geo_fig(pts, o, height=170))


@PB.kind("figure", 2, [(6,), (4,), (10,)])
def _(a):
    # pyramid with tip (0, a, a) on the face x = a: section at height y
    e = a * y_ - y_ ** 2 / 2
    for t in range(1, 8):
        v = Q(t * a, 8)
        # corners of the section, tip T = (0, a, a), base (a, 0..a, 0..a)
        T = (0, a, a)
        at = lambda p, q: tuple(Q(p[i]) + (v - p[2]) * (Q(q[i]) - p[i]) / (Q(q[2]) - p[2]) for i in (0, 1))
        sec = [at((a, 0, 0), T), (Q(a), Q(0)), (Q(a), Q(a)), at((a, a, 0), T)]
        assert area(sec) == e.subs(y_, v)
    ans = f"{a}y - \\frac{{y^2}}{{2}}"
    return P(f"Кубын ирмэг ${a}$. $T$ оройг кубын бусад оройтой холбоход куб $T$ оройтой, гурван тэнцүү пирамидад хуваагдана. Зурагт доод талс дээр суурьтай пирамидыг улбар шараар үзүүлэв. Нөгөө хоёр пирамидын суурь нь $T$-г агуулаагүй босоо хоёр талс. Кубыг доод талсаас нь $y$ өндөрт хэвтээ хавтгайгаар огтлов ($0 < y < {a}$). Босоо талс дээр суурьтай нэг пирамидын огтлолын талбайг $y$-ээр илэрхийлж, хаалтгүй бичээрэй.",
             f"A cube has edge ${a}$. Joining the corner $T$ to the other corners cuts the cube into three equal pyramids with top $T$. The figure shows in orange the pyramid that stands on the bottom face. The bases of the other two are the two upright faces that do not contain $T$. The cube is cut by a horizontal plane at height $y$ above the bottom face ($0 < y < {a}$). Write the area of the section of one of the pyramids on an upright face in terms of $y$, without brackets.",
             f"${ans}$", [(f"${2*a}y - y^2$", "two-together", ("Энэ нь босоо талсууд дээрх хоёр пирамидын огтлолын нийт талбай. Хоёр нь тэнцүү.", "That is the area for both pyramids on the upright faces together. The two are equal.")),
                          (f"$y^2 - {2*a}y + {a*a}$", "wrong-pyramid", ("Энэ нь доод талс дээрх пирамидын огтлол.", "That is the section of the pyramid on the bottom face.")),
                          (f"${rat(Q(a * a, 3))}$", "third-of-square", ("Пирамидуудын эзэлхүүн тэнцүү ч огтлол нь өндөр бүр дээр тэнцүү биш.", "The pyramids have equal volumes, but their sections are not equal at each height."))],
             (f"Кубын огтлолын талбай ${a}^2 = {a*a}$. Доод пирамидын огтлол нь ${a} - y$ талтай квадрат. Нөгөө хоёр пирамид тэгш хэмтэй тул үлдсэнийг тэнцүү хуваана: $\\frac{{{a*a} - ({a} - y)^2}}{{2}} = \\frac{{{2*a}y - y^2}}{{2}} = {ans}$.",
              f"The section of the cube has area ${a}^2 = {a*a}$. The section of the bottom pyramid is a square of side ${a} - y$. The other two pyramids are mirror images, so they share the rest equally: $\\frac{{{a*a} - ({a} - y)^2}}{{2}} = \\frac{{{2*a}y - y^2}}{{2}} = {ans}$."),
             ("Доод пирамидын огтлол ямар квадрат вэ? Үлдсэн талбай хоёр ижил пирамидад ногдоно.", "What square is the section of the bottom pyramid? The rest is shared by two equal pyramids."),
             [f"Eq(integrate({a}*y-y**2/2,(y,0,{a})), Rational({a}**3,3))", f"Eq(expand({a}**2-({a}-y)**2-2*({a}*y-y**2/2)), 0)"], fig=_cubeT())


def _cubeT():
    f = box_fig(4, 4, 4, extra=[seg("Q3", c, color="accent") for c in ("P0", "P1", "Q1")] + [note("tt", "T")], more={"tt": (1.35, 5.75)}, height=180)
    return f


@PB.kind("find-the-mistake", 2, [(6, 12, 4), (8, 12, 3), (9, 9, 6)])
def _(r, h, y0):
    B = r * r
    bat = B * Q(h - y0, h)
    real = B * Q(h - y0, h) ** 2
    d = bat - real
    return P(f"Конусын суурийн радиус ${r}$ см, өндөр ${h}$ см. Бат ингэж бодов: «Суурийн талбай ${pi_(B)}$ см², орой дээр $0$. Иймд огтлолын талбай өндрөөр жигд багасаж, суурийн хавтгайгаас ${y0}$ см өндөрт ${pi_(bat)}$ см² болно.» Батын хариу жинхэнэ талбайгаас хэдээр их вэ?",
             f"A cone has base radius ${r}$ cm and height ${h}$ cm. Bat says, “The area of the base is ${pi_(B)}$ cm² and at the tip it is $0$. So the area of the section falls evenly with the height, and at ${y0}$ cm above the base it is ${pi_(bat)}$ cm².” By how much is Bat's answer greater than the true area?",
             cm2(pi_(d)), [(cm2(pi_(real)), "halfway", ("Энэ нь огтлолын жинхэнэ талбай. Батын хариутай жишээрэй.", "That is the true area of the section. Compare it with Bat's answer.")),
                           (cm2(pi_(B - bat)), "wrong-difference", ("Суурийн талбайгаас Батын хариуг хасжээ.", "Bat's answer was subtracted from the area of the base.")),
                           (cm2(pi_(B - real)), "wrong-difference", ("Суурийн талбайгаас жинхэнэ огтлолыг хасжээ. Батын хариутай жиших ёстой.", "The true section was subtracted from the base. It should be compared with Bat's answer.")),
                           (cm2(pi_(abs(bat - B * Q(y0, h) ** 2))), "wrong-end", ("Зайг оройгоос биш, суурь талаас авчээ.", "The distance was taken from the base instead of from the tip."))],
             (f"Жигд багасах нь радиус болохоос талбай биш. Оройгоос ${h} - {y0} = {h - y0}$ см тул огтлолын радиус ${r} \\cdot {fr(h - y0, h)} = {rat(Q(r * (h - y0), h))}$ см, талбай ${pi_(real)}$ см². Ялгавар нь ${pi_(bat)} - {pi_(real)} = {pi_(d)}$ см².",
              f"It is the radius that falls evenly, not the area. The plane is ${h} - {y0} = {h - y0}$ cm from the tip, so the radius of the section is ${r} \\cdot {fr(h - y0, h)} = {rat(Q(r * (h - y0), h))}$ cm and its area ${pi_(real)}$ cm². The difference is ${pi_(bat)} - {pi_(real)} = {pi_(d)}$ cm²."),
             ("Огтлолын радиусыг төстэй гурвалжнаар эхлээд олоорой.", "First find the radius of the section by similar triangles."),
             [f"Eq({B}*Rational({h - y0},{h}) - ({r}*Rational({h - y0},{h}))**2, {S(d)})"])


@PB.kind("explain", 3, [(14, 5, 900), (12, 4, 400), (20, 6, 1200)])
def _(k, r, V):
    s = Q(3 * V, r)
    # the solid must hold the ball, and its surface must exceed the ball's
    assert s.q == 1 and V > 1.2 * 4 / 3 * math.pi * r ** 3 and s > 4 * math.pi * r * r
    return P(f"Чулууг ${k}$ хавтгай талстай гүдгэр хэлбэртэй зорсон. Дотор нь ${r}$ мм радиустай бөмбөрцөг талс бүрийг шүргэж багтана. Чулууны эзэлхүүн ${V}$ мм³. Бөмбөрцгийн төвөөс чулууг суурь нь талсууд байх пирамидуудад хувааж, чулууны бүтэн гадаргуугийн талбайг олоорой.",
             f"A stone is cut into a convex shape with ${k}$ flat faces. A ball of radius ${r}$ mm fits inside and touches every face. The volume of the stone is ${V}$ mm³. Divide the stone from the centre of the ball into pyramids standing on its faces, and find the total surface area of the stone.",
             u(s, "мм²", "mm²"), [(u(Q(V, r), "мм²", "mm²"), "third-forgotten", ("Пирамидын эзэлхүүний гуравны нэгийг мартжээ.", "The third in the volume of a pyramid was forgotten.")),
                                  (u(Q(V, 3 * r), "мм²", "mm²"), "third-wrong-way", ("Гуравт хуваажээ. $V$-г $\\frac{r}{3}$-д хуваахад $3$ үржигдэхүүн болно.", "This divides by three. Dividing $V$ by $\\frac{r}{3}$ makes the $3$ a factor.")),
                                  (u(pi_(4 * r * r), "мм²", "mm²"), "ball-surface", ("Энэ нь доторх бөмбөрцгийн гадаргуу. Чулууны гадаргуу түүнээс их.", "That is the surface of the ball inside. The surface of the stone is greater."))],
             (f"Шүргэлтийн цэг рүү татсан радиус талст перпендикуляр тул пирамид бүрийн өндөр ${r}$ мм. Талсуудын талбайн нийлбэрийг $S$ гэвэл бүх пирамидын нийт эзэлхүүн $\\frac{{1}}{{3}} \\cdot S \\cdot {r} = {V}$. Эндээс $S = \\frac{{3 \\cdot {V}}}{{{r}}} = {s}$ мм². Талсын тоо хамаагүй.",
              f"The radius to a point of contact is perpendicular to the face, so every pyramid has height ${r}$ mm. If the areas of the faces add up to $S$, all the pyramids together have volume $\\frac{{1}}{{3}} \\cdot S \\cdot {r} = {V}$. So $S = \\frac{{3 \\cdot {V}}}{{{r}}} = {s}$ mm². The number of faces does not matter."),
             ("Пирамид бүрийн өндөр ямар хэрчим вэ?", "What is the height of each pyramid?"),
             [f"Eq(Rational(1,3)*{s}*{r}, {V})"])


@PB.kind("figure", 3, [(6, 3), (4, 3), (9, 6)])
def _(R, h):
    V = R * R * h - Q(h ** 3, 3)
    g = 1.35 * R
    x0 = 2 * R + g
    dy = math.sqrt(R * R - h * h)
    pts = {"a": (-R, 0), "b": (R, 0), "o": (0, 0), "l": (-dy, h), "m": (dy, h), "p": (x0 - R, 0), "q": (x0 + R, 0), "s": (x0 + R, R), "t": (x0 - R, R), "c": (x0, 0), "u1": (x0 - R, h), "u2": (x0 - h, h), "u3": (x0 + h, h), "u4": (x0 + R, h),
           "r1": (R / 2, -.13 * R), "r2": (x0 + R / 2, -.13 * R), "r3": (x0 + R * 1.14, R / 2)}
    o = [arc("o", R, 0, 180), seg("a", "b"), seg("l", "m", color="accent"), polygon("c", "s", "q", fill=True), polygon("c", "p", "t", fill=True), seg("p", "q"), seg("q", "s"), seg("t", "p"), seg("s", "c"), seg("t", "c"),
         seg("u1", "u2", color="accent"), seg("u3", "u4", color="accent"), note("r1", R), note("r2", R), note("r3", R)]
    return P(f"Зурагт тэнхлэг огтлолуудыг үзүүлэв: ${R}$ см радиустай хагас бөмбөрцөг, хажууд нь ${R}$ см радиустай, ${R}$ см өндөртэй цилиндрээс доод суурийн төвд оройтой конусыг авч хаясны үлдсэн хэсэг (будсан). Түвшин бүр дээр хоёр биетийн огтлолын талбай тэнцүү. Хагас бөмбөрцгийн суурь ба түүнээс ${h}$ см өндөрт байгаа хэвтээ хавтгайн хоорондох хэсгийн эзэлхүүнийг олоорой.",
             f"The figure shows two axial sections: a hemisphere of radius ${R}$ cm and, beside it, what is left (shaded) of a cylinder of radius ${R}$ cm and height ${R}$ cm after a cone with its tip at the centre of the lower base is taken away. At every level the sections of the two solids have equal areas. Find the volume of the part of the hemisphere between its base and a horizontal plane ${h}$ cm above it.",
             cm3(pi_(V)), [(cm3(pi_(R * R * h)), "cone-forgotten", ("Цилиндрийн үеэс конусыг хасаагүй байна.", "The cone was not taken away from the layer of the cylinder.")),
                           (cm3(pi_(R * R * h - Q(R * R * h, 3))), "wrong-cone", (f"Хасах конусын радиус ${R}$ биш. ${h}$ см өндөрт радиус нь ${h}$ см.", f"The radius of the cone to be taken away is not ${R}$. At height ${h}$ cm it is ${h}$ cm.")),
                           (cm3(pi_(R * R * h - h ** 3)), "third-forgotten", ("Конусын эзэлхүүний гуравны нэгийг мартжээ.", "The third in the volume of the cone was forgotten."))],
             (f"Кавальерийн зарчмаар энэ хэсэг нь хоёр дахь биетийн ${h}$ см хүртэлх үетэй тэнцүү. Цилиндрийн үе: $\\pi \\cdot {R}^2 \\cdot {h} = {pi_(R*R*h)}$. Конусын өндөр ба радиус тэнцүү тул үеийн доторх конус нь ${h}$ см радиустай, ${h}$ см өндөртэй: $\\frac{{1}}{{3}}\\pi \\cdot {h}^2 \\cdot {h} = {pi_(Q(h**3, 3))}$. Ялгавар нь ${pi_(V)}$ см³.",
              f"By Cavalieri's principle this part equals the layer of the second solid up to ${h}$ cm. The layer of the cylinder is $\\pi \\cdot {R}^2 \\cdot {h} = {pi_(R*R*h)}$. The height and radius of the cone are equal, so inside the layer there is a cone of radius ${h}$ cm and height ${h}$ cm: $\\frac{{1}}{{3}}\\pi \\cdot {h}^2 \\cdot {h} = {pi_(Q(h**3, 3))}$. The difference is ${pi_(V)}$ cm³."),
             (f"Баруун талын биетийн ${h}$ см хүртэлх үеийг цилиндр ба конусаар илэрхийлээрэй.", f"Write the layer of the right-hand solid up to ${h}$ cm with a cylinder and a cone."),
             [f"Eq(integrate({R}**2-y**2,(y,0,{h})), {S(V)})"], fig=geo_fig(pts, o, height=150))


# ---------------------------------------------------------------- C
PC = Part("C", 2, ("Эзэлхүүнээс тэгшитгэл рүү", "From a volume to an equation"),
          ("Мэдэгдэхгүй хэмжээг үсгээр тэмдэглэж, эзэлхүүнийг хоёр аргаар бичээрэй.", "Name the unknown measure with a letter and write the volume in two ways."),
          ("Эзэлхүүний томьёог буцааж ашиглаж, үл мэдэгдэх хэмжээг тэгшитгэлээр олох.", "Use volume formulas backwards and find an unknown measure from an equation."),
          ("Квадрат тэгшитгэл хоёр шийдтэй байж болно. Урт сөрөг байж чадахгүй тул шийд бүрийг шалгана.", "A quadratic equation may have two solutions. A length cannot be negative, so test each one."))


@PC.kind("figure", 1, [(3, 4, 30, 5), (1, 2, 25, 10), (2, 3, 36, 10)])
def _(r1, r2, d1, d2):
    a, b = r1 * r1, r2 * r2
    h = Q(a * d1 + b * d2, a + b)
    assert h.q == 1
    sc = 1.0
    H = 40 / 6
    w1, w2 = r1 * sc, r2 * sc
    x2 = 2 * w1 + 2.4 + w2
    pts = {"a": (0, H), "b": (0, 0), "c": (2 * w1, 0), "d": (2 * w1, H), "e": (x2 - w2, H), "f": (x2 - w2, 0), "g": (x2 + w2, 0), "h": (x2 + w2, H), "p1": (2 * w1, .3), "p2": (x2 - w2, .3),
           "w1": (0, d1 / 6), "w2": (2 * w1, d1 / 6), "w3": (x2 - w2, d2 / 6), "w4": (x2 + w2, d2 / 6), "t": ((2 * w1 + x2 - w2) / 2, .3), "t1": ((2 * w1 + x2 - w2) / 2, -.35), "t2": ((2 * w1 + x2 - w2) / 2, .95),
           "A": (w1, -.7), "B": (x2, -.7)}
    o = [polygon("b", "c", "w2", "w1", fill=True), polygon("f", "g", "w4", "w3", fill=True), seg("a", "b"), seg("b", "c"), seg("c", "d"), seg("e", "f"), seg("f", "g"), seg("g", "h"), seg("p1", "p2"), seg("c", "f"), seg("t1", "t2"), note("A", "A"), note("B", "B")]
    cm = lambda v: u(v, "см", "cm")
    return P(f"$A$ ба $B$ цилиндр савны суурийн радиус ${r1}$ дм ба ${r2}$ дм. Зурагт үзүүлснээр хоёр савыг доод талаар нь нарийн хоолойгоор холбосон, кран нь хаалттай. Усны гүн $A$ саванд ${d1}$ см, $B$ саванд ${d2}$ см. Краныг нээхэд хоёр савны усны түвшин тэнцэнэ. Тэр үед усны гүн хэдэн сантиметр болох вэ?",
             f"The cylindrical vessels $A$ and $B$ have base radii ${r1}$ dm and ${r2}$ dm. As the figure shows, they are joined at the bottom by a thin pipe with a closed tap. The water is ${d1}$ cm deep in $A$ and ${d2}$ cm deep in $B$. When the tap is opened, the two levels become equal. How many centimetres deep is the water then?",
             cm(h), [(cm(Q(d1 + d2, 2)), "plain-mean", ("Хоёр гүний дунджийг авчээ. Суурийн талбай өөр тул ингэж болохгүй.", "This is the mean of the two depths. The base areas differ, so it does not work.")),
                     (cm(Q(r1 * d1 + r2 * d2, r1 + r2)), "radius-not-squared", ("Гүнийг радиусаар жигнэжээ. Суурийн талбай радиусын квадраттай хамт өөрчлөгдөнө.", "The depths were weighted by the radii. The base area goes with the square of the radius.")),
                     (cm(d1 + d2), "added", ("Гүнүүдийг нэмжээ. Нэмэх ёстой нь эзэлхүүн.", "The depths were added. It is the volumes that add up."))],
             (f"Кран нээхэд усны нийт хэмжээ өөрчлөгдөхгүй. Суурийн талбайн харьцаа ${r1}^2 : {r2}^2 = {a} : {b}$. Шинэ гүнийг $h$ гэвэл ${'' if a == 1 else a}h + {b}h = {a} \\cdot {d1} + {b} \\cdot {d2} = {a*d1 + b*d2}$. Эндээс $h = {rat(h)}$ см.",
              f"Opening the tap does not change the amount of water. The base areas are in the ratio ${r1}^2 : {r2}^2 = {a} : {b}$. With the new depth $h$, ${'' if a == 1 else a}h + {b}h = {a} \\cdot {d1} + {b} \\cdot {d2} = {a*d1 + b*d2}$. So $h = {rat(h)}$ cm."),
             ("Усны нийт эзэлхүүнийг кран нээхээс өмнө ба дараа бичээд тэнцүүлээрэй.", "Write the whole volume of water before and after the tap is opened and set them equal."),
             [f"Eq(({r1}**2+{r2}**2)*{h}, {r1}**2*{d1}+{r2}**2*{d2})"], fig=geo_fig(pts, o, height=170))


@PC.kind("multi-step", 2, [(10, 6), (5, 3), (13, 5)])
def _(l, r):
    h = math.isqrt(l * l - r * r)
    assert h * h == l * l - r * r
    s = r * r + r * l
    V = Q(r * r * h, 3)
    return P(f"Конусын налуу өндөр ${l}$ см, бүтэн гадаргуугийн талбай ${pi_(s)}$ см². Эзэлхүүнийг олоорой.",
             f"The slant height of a cone is ${l}$ cm and its total surface area is ${pi_(s)}$ cm². Find its volume.",
             cm3(pi_(V)), [(cm3(pi_(r * r * h)), "third-forgotten"), (cm3(pi_(Q(r * r * l, 3))), "slant-as-height", ("Өндрийн оронд налуу өндрийг хэрэглэжээ.", "The slant height was used instead of the height.")),
                           (cm3(pi_(Q(h * h * r, 3))), "radius-height-swapped", ("Радиус ба өндрийг сольж авчээ.", "The radius and the height changed places."))],
             (f"$\\pi r^2 + \\pi r \\cdot {l} = {pi_(s)}$ тул $r^2 + {l}r - {s} = 0$, $(r - {r})(r + {r + l}) = 0$. Радиус эерэг тул $r = {r}$. Өндөр $h = \\sqrt{{{l}^2 - {r}^2}} = {h}$. Иймд $V = \\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {pi_(V)}$ см³.",
              f"$\\pi r^2 + \\pi r \\cdot {l} = {pi_(s)}$, so $r^2 + {l}r - {s} = 0$ and $(r - {r})(r + {r + l}) = 0$. The radius is positive, so $r = {r}$. The height is $h = \\sqrt{{{l}^2 - {r}^2}} = {h}$. So $V = \\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {pi_(V)}$ cm³."),
             ("Бүтэн гадаргуу нь суурийн дугуй ба $\\pi rl$ хажуу гадаргуугийн нийлбэр ($l$ нь налуу өндөр). $r$-ийн квадрат тэгшитгэл гарна.", "The total surface is the base disc and the curved part $\\pi rl$, where $l$ is the slant height. This gives a quadratic equation in $r$."),
             [f"Eq({r}**2+{r}*{l}, {s})", f"Eq(Rational(1,3)*{r}**2*sqrt({l}**2-{r}**2), {S(V)})", f"-{r + l} < 0"])


@PC.kind("figure", 2, [(2, 2, 50), (1, 3, 20), (5, 3, 25)])
def _(b, x, L):
    V = x * (b + x) * L
    top = b + 2 * x
    c = x * (b + x)
    pts = {"a": (0, 0), "b": (b, 0), "c": (b + x, x), "d": (-x, x), "e": (-x - 1.2, x), "f": (b + x + 1.2, x), "g": (0, x), "h": (b, x), "n": (b / 2, -.09 * top)}
    o = [seg("e", "d"), seg("d", "a"), seg("a", "b"), seg("b", "c"), seg("c", "f"), seg("a", "g", dashed=True), seg("b", "h", dashed=True), ang("d", "g", "a", "45°"), ang("c", "h", "b", "45°"), seg("d", "c", dashed=True), note("n", b)]
    mtr = lambda v: u(v, "м", "m")
    return P(f"Зурагт шуудууны хөндлөн огтлолыг үзүүлэв. Ёроол нь ${b}$ м өргөн, хоёр хана нь хэвтээ хавтгайтай $45^\\circ$ өнцөг үүсгэнэ. ${L}$ м урт шуудуу ухахад ${V}$ м³ шороо гарчээ. Шуудууны амсар дээрээ хэдэн метр өргөн вэ?",
             f"The figure shows the cross-section of a ditch. Its bottom is ${b}$ m wide, and both walls make an angle of $45^\\circ$ with the horizontal. Digging ${L}$ m of the ditch gave ${big(V)}$ m³ of earth. How many metres wide is the ditch at the top?",
             mtr(top), [(mtr(x), "halfway", ("Энэ нь шуудууны гүн. Амсрын өргөнийг асуусан.", "That is the depth of the ditch. The question asks for the width at the top.")),
                        (mtr(b + x), "one-wall", ("Амсар зөвхөн нэг ханын талд өргөссөн гэж үзжээ.", "This lets the ditch get wider on one side only.")),
                        (mtr(b + 2 * (b + x)), "root-sign", ("Квадрат тэгшитгэлийн сөрөг шийдийн тэмдгийг хаяжээ.", "The sign of the negative solution was dropped."))],
             (f"Огтлолын талбай ${V} : {L} = {c}$ м². Гүнийг $x$ гэвэл $45^\\circ$ өнцгөөс амсрын өргөн ${b} + 2x$. Трапецын талбай $\\frac{{{b} + ({b} + 2x)}}{{2}} \\cdot x = x^2 + {'' if b == 1 else b}x = {c}$. $(x - {x})(x + {x + b}) = 0$, $x = {x}$. Амсар нь ${b} + 2 \\cdot {x} = {top}$ м.",
              f"The cross-section has area ${V} : {L} = {c}$ m². Let the depth be $x$. The $45^\\circ$ angles make the top ${b} + 2x$ wide. The area of the trapezoid is $\\frac{{{b} + ({b} + 2x)}}{{2}} \\cdot x = x^2 + {'' if b == 1 else b}x = {c}$. $(x - {x})(x + {x + b}) = 0$, so $x = {x}$. The top is ${b} + 2 \\cdot {x} = {top}$ m wide."),
             ("Гүнийг $x$ гэвэл $45^\\circ$ өнцөгтэй тэгш өнцөгт гурвалжны нөгөө катет хэд вэ?", "If the depth is $x$, how long is the other leg of the right triangle with the $45^\\circ$ angle?"),
             [f"Eq(Rational({b}+{top},2)*{x}*{L}, {V})"], fig=geo_fig(pts, o, height=130))


@PC.kind("reverse", 3, [(4, 1), (3, 2), (5, 1)])
def _(r, t):
    N = (r + t) ** 3 - r ** 3
    V = Q(4 * N, 3)
    a, b, c = 3 * t, 3 * t * t, t ** 3 - N
    g = math.gcd(math.gcd(a, b), abs(c))
    a, b, c = a // g, b // g, c // g
    assert a == 1 and r * r + b * r + c == 0
    o_ = -(b + r)
    cm = lambda v: u(v, "см", "cm")
    return P(f"Хөндий шавар бөмбөлгийн ханын зузаан ${t}$ см. Хана нь ${pi_(V)}$ см³ эзэлхүүнтэй. Доторх хөндий бөмбөрцгийн радиусыг олоорой.",
             f"The wall of a hollow clay ball is ${t}$ cm thick and has a volume of ${pi_(V)}$ cm³. Find the radius of the hollow ball inside.",
             cm(r), [(cm(r + t), "outer-radius", ("Энэ нь гадна радиус.", "That is the outer radius.")), (cm(2 * r), "diameter", ("Энэ нь хөндийн диаметр.", "That is the diameter of the hollow.")),
                     (cm(2 * r + 2 * t), "diameter", ("Энэ нь гадна диаметр.", "That is the outer diameter.")), (cm(abs(o_)), "root-sign", ("Квадрат тэгшитгэлийн сөрөг шийдийн тэмдгийг хаяжээ.", "The sign of the negative solution was dropped."))],
             (f"Дотоод радиусыг $r$ гэе. $\\frac{{4}}{{3}}\\pi\\left((r + {t})^3 - r^3\\right) = {pi_(V)}$ тул $(r + {t})^3 - r^3 = {N}$. $r^3$ хасагдана: ${3*t}r^2 + {3*t*t}r + {t**3} = {N}$, эндээс $r^2 + {'' if b == 1 else b}r - {-c} = 0$, $(r - {r})(r + {-o_}) = 0$. Иймд $r = {r}$ см.",
              f"Let the inner radius be $r$. $\\frac{{4}}{{3}}\\pi\\left((r + {t})^3 - r^3\\right) = {pi_(V)}$, so $(r + {t})^3 - r^3 = {N}$. The $r^3$ cancels: ${3*t}r^2 + {3*t*t}r + {t**3} = {N}$, which gives $r^2 + {'' if b == 1 else b}r - {-c} = 0$ and $(r - {r})(r + {-o_}) = 0$. So $r = {r}$ cm."),
             ("Гадна ба дотор бөмбөрцгийн эзэлхүүний ялгаврыг бичээрэй. $(r + a)^3 = r^3 + 3ar^2 + 3a^2r + a^3$.", "Write the difference of the outer and inner balls. $(r + a)^3 = r^3 + 3ar^2 + 3a^2r + a^3$."),
             [f"Eq(Rational(4,3)*(({r}+{t})**3-{r}**3), {S(V)})"])


@PC.kind("figure", 3, [(4,), (3,), (5,)])
def _(x):
    V = (x + 2) ** 2 * (x + 1) - x ** 3
    assert 5 * x * x + 8 * x + 4 == V
    s, w = 4.0, .9
    pts = {"a": (0, 0), "b": (s + 2 * w, 0), "c": (s + 2 * w, s + w), "d": (s + w, s + w), "e": (s + w, w), "f": (w, w), "g": (w, s + w), "h": (0, s + w), "n1": (w + s / 2, w + .45), "n2": (w + .4, w + s / 2), "n3": (w / 2, s + w + .45), "n4": (w * 1.5 + s, s + w + .45), "n5": (-.35, w / 2), "p": (0, w), "q": (w, 0)}
    ids = list("abcdefgh")
    o = [polygon(*ids, fill=True), *[seg(i, j) for i, j in zip(ids, ids[1:] + ids[:1])], note("n1", "x"), note("n2", "x"), note("n3", 1), note("n4", 1), note("n5", 1)]
    dm = lambda v: u(v, "дм", "dm")
    k = 5 * x + 8
    return P(f"Дээрээ онгорхой бетон савны доторх хөндий нь $x$ дм ирмэгтэй куб, хана ба ёроол нь $1$ дм зузаан. Зурагт дундуур нь огтолсон босоо огтлолыг үзүүлэв. Саванд ${V}$ дм³ бетон орсон. $x$-ийг олоорой.",
             f"The hollow of an open concrete planter is a cube with edge $x$ dm. The walls and the bottom are $1$ dm thick. The figure shows an upright section through the middle. ${V}$ dm³ of concrete were used. Find $x$.",
             f"$x = {x}$", [(f"$x = {x + 2}$", "outer-size", ("Энэ нь савны гадна өргөн.", "That is the outer width of the planter.")), (f"$x = {x + 1}$", "outer-height", ("Энэ нь савны гадна өндөр.", "That is the outer height of the planter.")),
                            (f"$x = {dec(Q(k, 5))}$", "root-sign", ("Квадрат тэгшитгэлийн сөрөг шийдийн тэмдгийг хаяжээ.", "The sign of the negative solution was dropped."))],
             (f"Гадна хэмжээс нь $x + 2$, $x + 2$, өндөр нь $x + 1$. Бетон: $(x + 2)^2(x + 1) - x^3$. Хаалтыг нээхэд $x^3$ хасагдана: $5x^2 + 8x + 4 = {V}$. $5x^2 + 8x - {V - 4} = 0$ буюу $(x - {x})(5x + {k}) = 0$. $x > 0$ тул $x = {x}$.",
              f"The outer measures are $x + 2$, $x + 2$ and the height $x + 1$. The concrete is $(x + 2)^2(x + 1) - x^3$. Opening the brackets, the $x^3$ cancels: $5x^2 + 8x + 4 = {V}$. So $5x^2 + 8x - {V - 4} = 0$, that is, $(x - {x})(5x + {k}) = 0$. Since $x > 0$, $x = {x}$."),
             ("Гадна биетийн эзэлхүүнээс кубыг хасаарай. Дээд талд хана байхгүйг анзаараарай.", "Subtract the cube from the outer solid. Notice that there is no wall on top."),
             [f"Eq(({x}+2)**2*({x}+1)-{x}**3, {V})"], fig=geo_fig(pts, o, height=170))


@PC.kind("modelling", 3, [(2, 12, 3), (3, 20, 10), (5, 16, 2)])
def _(T, d, e):
    k = Q(d, e)
    p = int(sp.log(k, 2))
    assert 2 ** p == k
    hrs = 3 * p * T
    pw = "" if k == 2 else f" = 2^{3*p}"
    ho = lambda v: u(v, "цаг", "hours")
    return P(f"Бөмбөрцөг хэлбэртэй мөс хэлбэрээ алдалгүй хайлж, эзэлхүүн нь ${T}$ цаг тутамд хоёр дахин багасдаг гэж үзье. Одоо диаметр нь ${d}$ см. Хэдэн цагийн дараа диаметр нь ${e}$ см болох вэ?",
             f"Suppose that a ball of ice keeps its shape as it melts and that its volume halves every ${T}$ hours. Its diameter is now ${d}$ cm. After how many hours will the diameter be ${e}$ cm?",
             ho(hrs), [(ho(p * T), "length-as-volume", ("Диаметрийг эзэлхүүн шиг хагасалжээ. Эзэлхүүн диаметрийн куб шиг өөрчлөгдөнө.", "The diameter was halved like the volume. The volume changes like the cube of the diameter.")),
                       (ho(2 * p * T), "square-for-cube", ("Куб зэргийн оронд квадрат зэрэг авчээ. Тэгвэл гадаргуу гарна.", "A square was used instead of a cube. That fits the surface.")),
                       (ho(k ** 3 * T), "factor-not-steps", (f"${k**3}$ дахин багасахыг ${k**3}$ удаа хагасална гэж үзжээ.", f"Becoming ${k**3}$ times smaller was taken for ${k**3}$ halvings."))],
             (f"Диаметр ${d} : {e} = {k}$ дахин багасна. Эзэлхүүн ${k}^3 = {k**3}{pw}$ дахин багасах ёстой. Иймд ${3*p}$ удаа хагасална: ${3*p} \\cdot {T} = {hrs}$ цаг.",
              f"The diameter becomes ${d} : {e} = {k}$ times smaller, so the volume must become ${k}^3 = {k**3}{pw}$ times smaller. It halves ${3*p}$ times: ${3*p} \\cdot {T} = {hrs}$ hours."),
             ("Эхлээд эзэлхүүн хэд дахин багасахыг олоод, $2$-ын зэргээр бичээрэй.", "First find how many times smaller the volume becomes, and write it as a power of $2$."),
             [f"Eq(Rational({d},{e})**3, 2**Rational({hrs},{T}))"])


# ---------------------------------------------------------------- D
PD = Part("D", 2, ("Гадаргуу ба томьёо", "Surfaces and formulas"),
          ("Аль нь талбай, аль нь эзэлхүүн болохыг тогтоож, далд орсон талыг тооцохгүй.", "Decide what is an area and what is a volume, and do not count hidden faces."),
          ("Гадаргуугийн томьёог зураг, график, хүснэгтээс зохиож ашиглах.", "Build a surface formula from a figure, a graph or a table and use it."),
          ("Цилиндр: $S = 2\\pi r^2 + 2\\pi rh$, $r$ нь радиус, $h$ нь өндөр. Хоёр биетийг наахад шүргэлцсэн талууд гадаргуугаас хасагдана.",
           "Cylinder: $S = 2\\pi r^2 + 2\\pi rh$, where $r$ is the radius and $h$ the height. When solids are glued, the touching faces leave the surface."))


@PD.kind("compare", 1, [([(5, 15), (90, 810), (60, 1620), (40, 40)], 2, 3), ([(50, 200), (30, 240), (6, 12), (90, 90)], 1, 2), ([(40, 90), (60, 60), (28, 63), (16, 54)], 3, Q(3, 2))])
def _(R_, v, k):
    L = "KLMN"
    q_ = [Q(b, a) for a, b in R_]
    assert q_[v] == Q(k) ** 3 and all(x in (1, Q(k), Q(k) ** 2, Q(k) ** 3) for x in q_) and q_.count(Q(k) ** 3) == 1 and any(x in (Q(k), Q(k) ** 2) for x in q_)
    nm = {Q(1): ("хэвээрээ үлджээ. Энэ нь өнцөг байж болно", "did not change. It may be an angle"), Q(k): ("урт шиг өөрчлөгджээ", "changed like a length"), Q(k) ** 2: ("талбай шиг өөрчлөгджээ", "changed like an area")}
    tb = lambda a, b, c: table([a, b, c], [[f"${l}$", f"${x}$", f"${y}$"] for l, (x, y) in zip(L, R_)])
    fb = lambda c: (f"${c}$ хэмжигдэхүүн {nm[q_[L.index(c)]][0]}.", f"The quantity ${c}$ {nm[q_[L.index(c)]][1]}.")
    lst = ", ".join(f"${c}$: ${rat(x)}$" for c, x in zip(L, q_))
    return P(f"Биетийн бүх уртыг ижил тоо дахин томруулав. Хүснэгтэд дөрвөн хэмжигдэхүүний өмнөх ба дараах утгыг нэгжгүйгээр өгөв.{tb('', 'Өмнө', 'Дараа')}Эдгээрийн нэг нь биетийн эзэлхүүн. Түүний үсгийг бичээрэй.",
             f"All lengths of a solid were enlarged by the same factor. The table gives four of its quantities before and after, without units.{tb('', 'Before', 'After')}One of them is the volume of the solid. Write its letter.",
             f"${L[v]}$", others(L, L[v], fb),
             (f"Дараах утгыг өмнөхөд нь хуваана. {lst}. Урт ${rat(k)}$ дахин өссөн бол талбай ${rat(Q(k)**2)}$ дахин, эзэлхүүн ${rat(Q(k)**3)}$ дахин өснө. Иймд эзэлхүүн нь ${L[v]}$.",
              f"Divide each new value by the old one. {lst}. If lengths grow ${rat(k)}$ times, areas grow ${rat(Q(k)**2)}$ times and volumes ${rat(Q(k)**3)}$ times. So the volume is ${L[v]}$."),
             ("Мөр бүрд хэд дахин өссөнийг олоорой. Урт, талбай, эзэлхүүний өсөлт нэг тооны зэргүүд байна.", "Find how many times each row grew. The growth of length, area and volume are powers of one number."),
             [f"Eq(Rational({R_[v][1]},{R_[v][0]}), {S(k)}**3)"])


@PD.kind("figure", 2, [(3, 2, 6), (2, 4, 6), (5, 2, 4)])
def _(h, r, xm):
    y = 2 * r * r + 2 * h * r
    f = lambda t: 2 * t * t + 2 * h * t
    ym = 48
    cm = lambda v: u(v, "см", "cm")
    assert y % 4 == 0 and y <= ym
    return P("Битүү цилиндр лаазнууд өөр өөр радиустай боловч өндөр нь ижил. Зурагт бүтэн гадаргуугийн талбайг $\\pi$ см²-ээр илэрхийлсэн тоо, өөрөөр хэлбэл $\\frac{S}{\\pi}$, радиус $r$ (см)-ээс хэрхэн хамаарахыг үзүүлэв. $A$ цэгийг ашиглаж лаазнуудын өндрийг олоорой.",
             "Closed cylindrical tins have different radii but the same height. The figure shows how the total surface area in units of $\\pi$ cm², that is, $\\frac{S}{\\pi}$, depends on the radius $r$ (cm). Use the point $A$ to find the height of the tins.",
             cm(h), [(cm(Q(y, 2 * r)), "bases-forgotten", ("Хоёр суурийн талбайг хасаагүй байна.", "The areas of the two bases were not subtracted.")),
                     (cm(Q(y - r * r, 2 * r)), "one-base", ("Зөвхөн нэг суурийг хасжээ. Битүү лааз хоёр суурьтай.", "Only one base was subtracted. A closed tin has two.")),
                     (cm(2 * h), "factor-two", ("Хажуу гадаргуу $2\\pi rh$. $2$-оор хуваахаа мартжээ.", "The curved surface is $2\\pi rh$. The division by $2$ was forgotten.")), (cm(Q(y - 2 * r * r, r * r)), "wrong-divisor", ("$2r$-ийн оронд $r^2$-д хуваажээ.", "The division was by $r^2$ instead of $2r$."))],
             (f"$S = 2\\pi r^2 + 2\\pi rh$ тул $\\frac{{S}}{{\\pi}} = 2r^2 + 2rh$. Зургаас $A({r},\\ {y})$: ${y} = 2 \\cdot {r}^2 + 2 \\cdot {r} \\cdot h$. Эндээс ${2*r}h = {y - 2*r*r}$, $h = {h}$ см.",
              f"Since $S = 2\\pi r^2 + 2\\pi rh$, $\\frac{{S}}{{\\pi}} = 2r^2 + 2rh$. In the figure $A({r},\\ {y})$: ${y} = 2 \\cdot {r}^2 + 2 \\cdot {r} \\cdot h$. So ${2*r}h = {y - 2*r*r}$ and $h = {h}$ cm."),
             ("Гадаргуугийн томьёог $\\pi$-д хувааж бичээд цэгийн координатыг орлуулаарай.", "Write the surface formula divided by $\\pi$ and put in the coordinates of the point."),
             [f"Eq(2*{r}**2+2*{r}*{h}, {y})"], fig=plane(x=(0, xm), y=(0, ym), xStep=1, yStep=4, data=True, xLabel="r", yLabel="S/π", paths=curve(f, (0, xm), (0, ym)), points=[(r, y, "A")]))


@PD.kind("multi-step", 2, [(3, 4, 2, 5), (5, 1, 2, 6), (4, 3, 2, 5)])
def _(r, h, n1, n2):
    s = lambda k: 2 * r * r + 2 * r * h * k
    V = r * r * h
    d = n2 - n1
    return P(f"Ижил цул дискүүдийг хавтгай талаар нь яг давхцуулан нааж цилиндр хийв. ${n1}$ дискээс бүтсэн цилиндрийн бүтэн гадаргуу ${pi_(s(n1))}$ см², ${n2}$ дискээс бүтсэнийх ${pi_(s(n2))}$ см². Нэг дискийн эзэлхүүнийг олоорой.",
             f"Equal solid discs are glued together, flat face on flat face, to make cylinders. A cylinder of ${n1}$ discs has a total surface area of ${pi_(s(n1))}$ cm², and one of ${n2}$ discs has ${pi_(s(n2))}$ cm². Find the volume of one disc.",
             cm3(pi_(V)), [(cm3(pi_(2 * r * h)), "curved-only", ("Энэ тоо нэг дискийн хажуу гадаргууг заана. Эзэлхүүнд $\\pi r^2 h$ хэрэгтэй.", "This number is the curved surface of one disc. The volume needs $\\pi r^2 h$.")),
                           (cm3(pi_(V * 2)), "factor-two", ("Хоёр дахин их гарчээ. $2\\pi rh$-ийг $\\pi rh$ гэж үзсэн байна.", "This is twice too much. $2\\pi rh$ was taken for $\\pi rh$.")),
                           (cm3(pi_(n2 * V)), "whole-stack", (f"Энэ нь ${n2}$ дискийн нийт эзэлхүүн.", f"That is the volume of ${n2}$ discs together."))],
             (f"Диск нэмэхэд зөвхөн нэг дискийн хажуу гадаргуу нэмэгдэнэ. $2\\pi rh = ({s(n2)}\\pi - {s(n1)}\\pi) : {d} = {pi_(2*r*h)}$. Хоёр суурь: $2\\pi r^2 = {s(n1)}\\pi - {n1} \\cdot {2*r*h}\\pi = {pi_(2*r*r)}$, эндээс $r = {r}$, $h = {h}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {pi_(V)}$ см³.",
              f"Each extra disc adds only its own curved surface. $2\\pi rh = ({s(n2)}\\pi - {s(n1)}\\pi) : {d} = {pi_(2*r*h)}$. The two ends: $2\\pi r^2 = {s(n1)}\\pi - {n1} \\cdot {2*r*h}\\pi = {pi_(2*r*r)}$, so $r = {r}$ and $h = {h}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {pi_(V)}$ cm³."),
             ("Нэг диск нэмэхэд гадаргуугийн аль хэсэг өсөж, аль хэсэг хэвээр үлдэх вэ?", "When one disc is added, what part of the surface grows and what part stays the same?"),
             [f"Eq(2*{r}**2+2*{r}*{h}*{n1}, {s(n1)})", f"Eq(2*{r}**2+2*{r}*{h}*{n2}, {s(n2)})", f"Eq({r}**2*{h}, {V})"])


@PD.kind("figure", 3, [(5, 2, 40), (5, 3, 60), (4, Q(3, 2), 12)])
def _(L, t, st):
    m, b = 4 * L * Q(t), 4 * L * Q(t) ** 2
    top = 8 * st if st > 12 else 144
    xm = 6 if st > 12 else 5
    x1 = 2
    y1 = m * x1 + b
    assert b % st == 0 and y1 % st == 0 and m * xm + b >= 0
    xe = min(Q(xm), (Q(top) - b) / m)
    cm = lambda v: u(dec(v) if Q(v).q in (1, 2, 4) else rat(v), "см", "cm")
    w, s = .7, 2.6
    return P("Квадрат хоолойнуудын урт ба ханын зузаан ижил, харин доторх нүхний тал $x$ (см) өөр. Зурагт хананд орсон материалын эзэлхүүн $V$ (см³) $x$-ээс хэрхэн хамаарахыг үзүүлэв. Хоолой гадна, дотроо квадрат огтлолтой. Ханын зузааныг олоорой.",
             "Square pipes have equal lengths and equal wall thickness, but the side $x$ (cm) of the hole inside is different. The figure shows how the volume $V$ (cm³) of the material in the walls depends on $x$. Both the outside and the hole have a square cross-section. Find the thickness of the wall.",
             cm(t), [(cm(2 * Q(t)), "both-walls", ("Энэ нь хоёр талын хананы нийт зузаан.", "That is the thickness of the two walls together.")),
                     (cm(4 * Q(t)), "four-kept", ("$4$-ийг хураахаа мартжээ. Чөлөөт гишүүнийг $x$-ийн коэффициентэд хуваахад $4$ хураагдана.", "The $4$ was not cancelled. It cancels when the constant is divided by the coefficient of $x$.")),
                     (cm(1 / Q(t)), "ratio-flipped", ("$x$-ийн коэффициентийг чөлөөт гишүүнд хуваажээ. Урвуугаар хуваана.", "The coefficient of $x$ was divided by the constant. It is the other way round."))],
             (f"Урт нь $l$, зузаан нь $t$ бол $V = l\\left((x + 2t)^2 - x^2\\right) = 4lt \\cdot x + 4lt^2$. Зургаас $V(0) = {rat(b)}$, $V({x1}) = {rat(y1)}$ тул $x$ нэгээр өсөхөд $V$ {W(int(m), 'ins')} өснө. $4lt = {rat(m)}$, $4lt^2 = {rat(b)}$. Хуваавал $t = \\frac{{{rat(b)}}}{{{rat(m)}}} = {dec(t)}$ см.",
              f"With length $l$ and thickness $t$, $V = l\\left((x + 2t)^2 - x^2\\right) = 4lt \\cdot x + 4lt^2$. In the figure $V(0) = {rat(b)}$ and $V({x1}) = {rat(y1)}$, so $V$ grows by ${rat(m)}$ when $x$ grows by one. $4lt = {rat(m)}$ and $4lt^2 = {rat(b)}$. Dividing gives $t = \\frac{{{rat(b)}}}{{{rat(m)}}} = {dec(t)}$ cm."),
             ("Уртыг $l$, зузааныг $t$ гэж тэмдэглээд $V$-г $x$-ийн шугаман функц хэлбэрээр бичээрэй.", "Call the length $l$ and the thickness $t$, and write $V$ as a linear function of $x$."),
             [f"Eq({S(b)}/{S(m)}, {S(t)})", f"Eq({L}*(({x1}+2*{S(t)})**2-{x1}**2), {S(y1)})"],
             fig=plane(x=(0, xm), y=(0, top), xStep=1, yStep=st, data=True, xLabel="x", yLabel="V", paths=[[(0, float(b)), (float(xe), float(m * xe + b))]], points=[(0, float(b)), (x1, float(y1))]))


@PD.kind("figure", 3, [(1, 10), (2, 6), (3, 5)])
def _(h, k):
    s = k * k + h * k * (k + 1)
    a, b = h + 1, h
    assert a * k * k + b * k == s
    pts, o = {}, []
    for i in range(3):
        r = i + 1
        y0 = (2 - i) * h
        ids = [f"{c}{i}" for c in "abcd"]
        pts.update(zip(ids, [(-r, y0), (r, y0), (r, y0 + h), (-r, y0 + h)]))
        o += [polygon(*ids, fill=True), *[seg(p, q) for p, q in zip(ids, ids[1:] + ids[:1])]]
    p_ = lambda c, z: ("" if c == 1 else str(c)) + z
    wr = [(n(k + 1), "off-by-one"), (n(k - 1), "off-by-one"), (n(2 * k), "radius-diameter", ("Хамгийн доод цилиндрийн диаметр гарчээ. Радиус нь цилиндрийн тоотой тэнцүү.", "This is the diameter of the lowest cylinder. Its radius equals the number of cylinders."))]
    return P(f"$1, 2, 3, \\ldots, n$ дм радиустай цилиндрүүдийг томоос нь жижиг рүү дарааллан давхарлав. Цилиндр бүр ${h}$ дм өндөр. Зурагт дээд гурван цилиндрийг урдаас нь үзүүлэв. Ёроолоос бусад бүх гадна гадаргууг будахад ${pi_(s)}$ дм² болжээ. $n$-ийг олоорой.",
             f"Cylinders with radii $1, 2, 3, \\ldots, n$ dm are stacked, the largest at the bottom and the smallest on top. Each is ${h}$ dm high. The figure shows the top three from the front. All the outer surface except the underside is painted, ${pi_(s)}$ dm² in all. Find $n$.",
             n(k), wr,
             (f"Дээрээс нь харахад ил цагиргууд хамгийн доод дугуйг яг бүрхэнэ: $\\pi n^2$. Хажуу гадаргуу: $2\\pi \\cdot {h}(1 + 2 + \\ldots + n) = {p_(h, chr(92) + 'pi n(n + 1)')}$. Нийлбэр: ${a}n^2 + {p_(b, 'n')} = {s}$. $(n - {k})({a}n + {a*k + b}) = 0$ тул $n = {k}$.",
              f"Seen from above, the visible rings exactly cover the lowest disc: $\\pi n^2$. The curved surfaces give $2\\pi \\cdot {h}(1 + 2 + \\ldots + n) = {p_(h, chr(92) + 'pi n(n + 1)')}$. Together ${a}n^2 + {p_(b, 'n')} = {s}$. $(n - {k})({a}n + {a*k + b}) = 0$, so $n = {k}$."),
             ("Хэвтээ ил хэсгүүдийг дээрээс нь харвал ямар дүрс үүсэх вэ?", "What shape do the flat visible parts make when seen from above?"),
             [f"Eq({k}**2+2*{h}*Sum(i,(i,1,{k})).doit(), {s})"], fig=geo_fig(pts, o, height=130))


@PD.kind("compare", 2, [(48,), (36,), (60,)])
def _(N):
    B = sorted({tuple(sorted((a, b, N // a // b))) for a in range(1, N + 1) for b in range(1, N // a + 1) if N % a == 0 and N // a % b == 0})
    sf = lambda t: 2 * (t[0] * t[1] + t[1] * t[2] + t[0] * t[2])
    B.sort(key=sf)
    lo, hi = B[0], B[-1]
    assert hi == (1, 1, N) and sf(B[1]) > sf(lo)
    d = sf(hi) - sf(lo)
    x = lambda t: " \\times ".join(map(str, t))
    dm = lambda v: u(v, "дм²", "dm²")
    return P(f"$1$ дм ирмэгтэй ${N}$ куб хайрцгийг хооронд нь зайгүй тулгаж нэг тэгш өнцөгт параллелепипед болгоод цаасаар боов. Хамгийн их ба хамгийн бага гадаргуутай хувилбарын гадаргуу хэдэн дм²-ээр ялгаатай вэ?",
             f"${N}$ cube-shaped boxes with edge $1$ dm are put together without gaps into one rectangular block, which is then wrapped in paper. By how many dm² do the greatest and the least possible surface areas of the block differ?",
             dm(d), [(dm(sf(hi) - sf(B[1])), "not-least", (f"${x(lo)}$ хувилбарын гадаргуу ${sf(lo)}$ дм², энэ нь илүү бага.", f"The block ${x(lo)}$ has surface ${sf(lo)}$ dm², which is smaller.")),
                     (dm(sf(B[-2]) - sf(lo)), "row-forgotten", ("Бүх кубыг нэг эгнээнд тавьсан хувилбарыг мартжээ.", "The single long row was forgotten.")),
                     (dm(sf(lo)), "halfway", ("Энэ нь хамгийн бага гадаргуу. Ялгаврыг асуусан.", "That is the least surface. The question asks for the difference."))],
             (f"Хэмжээсүүд нь үржвэр нь ${N}$ байх гурван натурал тоо. Куб руу хамгийн ойр нь ${x(lo)}$: $2({lo[0]} \\cdot {lo[1]} + {lo[1]} \\cdot {lo[2]} + {lo[0]} \\cdot {lo[2]}) = {sf(lo)}$. Хамгийн сунасан нь ${x(hi)}$: ${4*N} + 2 = {sf(hi)}$. Ялгавар нь ${sf(hi)} - {sf(lo)} = {d}$ дм².",
              f"The measures are three natural numbers with product ${N}$. The nearest to a cube is ${x(lo)}$: $2({lo[0]} \\cdot {lo[1]} + {lo[1]} \\cdot {lo[2]} + {lo[0]} \\cdot {lo[2]}) = {sf(lo)}$. The longest is ${x(hi)}$: ${4*N} + 2 = {sf(hi)}$. The difference is ${sf(hi)} - {sf(lo)} = {d}$ dm²."),
             (f"${N}$ тоог гурван натурал тооны үржвэр болгон бичээрэй. Куб руу ойртоход гадаргуу яах вэ?", f"Write ${N}$ as a product of three natural numbers. What happens to the surface as the block gets nearer to a cube?"),
             [f"Eq(2*({hi[0]}*{hi[1]}+{hi[1]}*{hi[2]}+{hi[0]}*{hi[2]})-2*({lo[0]}*{lo[1]}+{lo[1]}*{lo[2]}+{lo[0]}*{lo[2]}), {d})", f"Eq({lo[0]}*{lo[1]}*{lo[2]}, {N})", *[f"{sf(t)} > {sf(lo)}" for t in B[1:]]])


# ---------------------------------------------------------------- E
PE = Part("E", 2, ("Огтлол юу хэлдэг вэ", "What a section tells"),
          ("Огтлолыг мэдвэл биетийг сэргээж болно. Хавтгайн байрлалыг анхаараарай.", "A solid can be rebuilt from its sections. Watch how the plane lies."),
          ("Хавтгай огтлолын хэлбэр, хэмжээнээс биетийг тодорхойлох.", "Work out a solid from the shape and size of its plane sections."),
          ("Огтлолын радиус эсвэл талыг өндрийн функц гэж бичээрэй.", "Write the radius or the side of the section as a function of the height."))

ASN = [
    (("Хавтгай шулуун дугуй цилиндрийг огтлоход огтлол нь дугуй гарав. Тэгвэл хавтгай нь суурьтай параллель.", "A plane cuts a right circular cylinder and the section is a disc. Then the plane is parallel to the base."), 0,
     ("Ташуу хавтгай эллипс эсвэл түүний хэсэг, тэнхлэгтэй параллель хавтгай тэгш өнцөгт өгнө. Дугуй зөвхөн суурьтай параллель хавтгайгаар гарна.", "A slanting plane gives an ellipse or a part of one, and a plane parallel to the axis gives a rectangle. A disc comes only from a plane parallel to the base."),
     [("Ташуу хавтгайгаар дугуй гарах жишээ олох гэж үзээрэй. Огтлол нэг чиглэлд заавал сунана.", "Try to find a slanting plane that gives a disc. The section is always stretched in one direction."), ("Суурьтай параллель хавтгай яг дугуй өгдөг тул ийм тохиолдол бий.", "A plane parallel to the base does give a disc, so the case exists.")]),
    (("Ширээн дээр суурь дээрээ байгаа конусыг босоо хавтгайгаар огтлов. Огтлол нь гурвалжин.", "A cone stands on its base on a table and is cut by a vertical plane. The section is a triangle."), 1,
     ("Босоо хавтгай конусын оройг дайрвал гурвалжин гарна. Оройг дайрахгүй бол огтлолын дээд тал нь муруй.", "If the vertical plane passes through the tip, the section is a triangle. If it misses the tip, the upper edge of the section is a curve."),
     [("Оройг дайрахгүй босоо хавтгайг төсөөлөөрэй. Дээд тал нь муруй болно.", "Picture a vertical plane that misses the tip. The upper edge is then a curve."), ("Тэнхлэгийг агуулсан босоо хавтгай гурвалжин өгнө.", "A vertical plane that contains the axis does give a triangle.")]),
    (("Пирамидыг суурь ба оройн хооронд суурьтай нь параллель хавтгайгаар огтлов. Огтлолын талбай суурийн талбайтай тэнцүү.", "A pyramid is cut by a plane parallel to its base, between the base and the top. The area of the section is equal to the area of the base."), 2,
     ("Огтлол нь суурьтай төстэй боловч масштабын коэффициент нь $1$-ээс бага. Иймд талбай нь үргэлж суурийнхаас бага.", "The section is similar to the base, but the scale factor is less than $1$. So its area is always smaller than that of the base."),
     [("Призмд ийм байдаг. Пирамид дээшлэх тусам нарийсна.", "That is true for a prism. A pyramid gets narrower upwards."), ("Тэнцүү байх нэг ч тохиолдол байгаа эсэхийг шалгаарай. Масштабын коэффициент $1$ болохгүй.", "Check whether there is even one case where they are equal. The scale factor is never $1$.")]),
]


@PE.kind("explain", 1, [0, 1, 2])
def _(i):
    st, k, why, fb = ASN[i]
    w = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    r = [w[j] for j in range(3) if j != k]
    return P(f"«{st[0]}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? Үргэлж, заримдаа, хэзээ ч үгүй гэсэн гурван хариултын нэгийг бичээрэй.",
             f"“{st[1]}” How often is this true? Write one of the three answers: always, sometimes, never.",
             w[k], [(r[0], "asn", fb[0]), (r[1], "asn", fb[1]), (("өгөгдөл хүрэлцэхгүй", "not enough information"), "asn", ("Тодорхой биетийн хэмжээ хэрэггүй. Бүх боломжит хавтгайг төсөөлөөрэй.", "No measures are needed. Think of all possible planes."))],
             why, ("Хавтгайн өөр өөр байрлалыг зурж үзээрэй.", "Sketch several positions of the plane."), None)


@PE.kind("reverse", 2, [(2, 8, 6, 6), (3, 4, 9, 2), (2, 5, 6, 3)])
def _(y1, r1, y2, r2):
    m = Q(r2 - r1, y2 - y1)
    r0 = r1 - m * y1
    h = -r0 / m
    V = r0 ** 2 * h / 3
    assert r0.q == 1 and h.q == 1 and V.q == 1
    d = -m
    return P(f"Конус ширээн дээр суурь дээрээ байна. Ширээнээс ${y1}$ см өндөрт түүний хэвтээ огтлолын радиус ${r1}$ см, ${y2}$ см өндөрт ${r2}$ см. Конусын эзэлхүүнийг олоорой.",
             f"A cone stands on its base on a table. At a height of ${y1}$ cm above the table its horizontal section has radius ${r1}$ cm, and at ${y2}$ cm it has radius ${r2}$ cm. Find the volume of the cone.",
             cm3(pi_(V)), [(cm3(pi_(Q(r1 ** 2 * h, 3))), "section-as-base", (f"${r1}$ см нь суурийн радиус биш, ${y1}$ см өндрийн огтлолын радиус.", f"${r1}$ cm is not the radius of the base but of the section at ${y1}$ cm.")),
                           (cm3(pi_(r0 ** 2 * h)), "third-forgotten"), (cm3(pi_(Q(r0 ** 2 * y2, 3))), "height-too-small", (f"${y2}$ см өндөрт конус хараахан дуусаагүй байна.", f"The cone does not end at a height of ${y2}$ cm.")),
                           ],
             (f"Радиус өндрөөр жигд багасна: ${y2 - y1}$ см-т ${r1 - r2}$ см, өөрөөр хэлбэл $r = {rat(r0)} - {'' if d == 1 else rat(d)}y$. $y = 0$ үед суурийн радиус ${rat(r0)}$ см, $r = 0$ үед өндөр ${rat(h)}$ см. $V = \\frac{{1}}{{3}}\\pi \\cdot {rat(r0)}^2 \\cdot {rat(h)} = {pi_(V)}$ см³.",
              f"The radius falls evenly with the height: ${r1 - r2}$ cm in ${y2 - y1}$ cm, that is, $r = {rat(r0)} - {'' if d == 1 else rat(d)}y$. At $y = 0$ the base has radius ${rat(r0)}$ cm, and $r = 0$ gives the height ${rat(h)}$ cm. $V = \\frac{{1}}{{3}}\\pi \\cdot {rat(r0)}^2 \\cdot {rat(h)} = {pi_(V)}$ cm³."),
             ("Огтлолын радиус өндрийн шугаман функц. Хоёр утгаар нь томьёог бичээрэй.", "The radius of the section is a linear function of the height. Write its formula from the two values."),
             [f"Eq({S(r0)}+({S(m)})*{y1}, {r1})", f"Eq({S(r0)}+({S(m)})*{y2}, {r2})", f"Eq({S(r0)}+({S(m)})*{h}, 0)", f"Eq(integrate(({S(r0)}+({S(m)})*y)**2,(y,0,{h})), {S(V)})"])


@PE.kind("figure", 2, [("4", 8, 4, 30, "\\frac{1}{2}"), ("6", "6\\sqrt{2}", 6, 45, "\\frac{\\sqrt{2}}{2}"), ("3\\sqrt{3}", 6, 3 * 3 ** .5, 60, "\\frac{\\sqrt{3}}{2}")])
def _(d, l, dv, al, sn):
    H = dv / math.tan(math.radians(al))
    L0 = max(H * 1.25, dv * 1.6)
    a0 = (L0 - H) / 2
    pts = {"a": (0, 0), "b": (L0, 0), "c": (L0, dv), "e": (0, dv), "p": (a0, 0), "q": (a0 + H, dv), "x": (-.12 * L0, dv / 2), "y": (1.12 * L0, dv / 2), "o": (L0 / 2, dv / 2)}
    o = [polygon("a", "b", "c", "e", fill=True), seg("a", "b"), seg("b", "c"), seg("c", "e"), seg("e", "a"), seg("p", "q", color="accent"), seg("x", "y", dashed=True), ang("o", "q", "y", "α")]
    dg = lambda v: f"${v}^\\circ$"
    return P(f"Цилиндр хэлбэртэй хиамны диаметр ${d}$ см. Үүнийг ташуу зүсэхэд үүссэн огтлолын хамгийн урт хэмжээ ${l}$ см болов. Зурагт хажуугаас нь үзүүлэв. Зүссэн хавтгай ба хиамны тэнхлэгийн хоорондох $\\alpha$ өнцгийг олоорой.",
             f"A sausage is a cylinder with diameter ${d}$ cm. It is cut on a slant, and the longest measure of the cut face is ${l}$ cm. The figure shows it from the side. Find the angle $\\alpha$ between the cut and the axis of the sausage.",
             dg(al), [(dg(90 - al), "cosine-for-sine", ("Диаметр нь $\\alpha$ өнцгийн эсрэг катет. Синус хэрэглэнэ.", "The diameter is the leg opposite $\\alpha$. Use the sine.")),
                      (dg(90), "straight-cut", ("$90^\\circ$ бол тэнхлэгт перпендикуляр зүсэлт. Тэгвэл огтлол нь дугуй, хамгийн урт хэмжээ нь диаметртэй тэнцүү.", "$90^\\circ$ is a cut perpendicular to the axis. Then the face is a disc whose longest measure is the diameter.")),
                      (dg(180 - al), "obtuse", ("$\\alpha$ нь тэгш өнцөгт гурвалжны хурц өнцөг.", "$\\alpha$ is an acute angle of a right triangle.")), (dg(30), "wrong-sine", ("$\\sin 30^\\circ = \\frac{1}{2}$. Энд харьцаа нь өөр.", "$\\sin 30^\\circ = \\frac{1}{2}$. The ratio here is different."))],
             (f"Хажуугаас харвал зүсэлт нь тэгш өнцөгт гурвалжны гипотенуз, хиамны диаметр нь $\\alpha$ өнцгийн эсрэг катет. $\\sin\\alpha = \\frac{{{d}}}{{{l}}} = {sn}$. Иймд $\\alpha = {al}^\\circ$.",
              f"Seen from the side, the cut is the hypotenuse of a right triangle, and the diameter is the leg opposite $\\alpha$. $\\sin\\alpha = \\frac{{{d}}}{{{l}}} = {sn}$. So $\\alpha = {al}^\\circ$."),
             ("Хажуугийн зураг дээр гипотенуз нь зүсэлт байх тэгш өнцөгт гурвалжин зураарай.", "In the side view draw a right triangle whose hypotenuse is the cut."),
             [f"Eq({ {30: '4/Integer(8)', 45: '1/sqrt(2)', 60: '3*sqrt(3)/6'}[al] }, sin(pi*{al}/180))"], fig=geo_fig(pts, o, height=150))


@PE.kind("figure", 2, [(6, 12, 6, 27), (5, 10, 6, 16), (9, 6, 4, 45)])
def _(R, h, y0, s):
    k = Q(R, h)
    assert R * R - (k * y0) ** 2 == s
    cm = lambda v: u(v, "см", "cm")
    f = cylinder_fig(R, h, extra=[seg("O", "D", color="accent"), seg("O", "C", color="accent"), note("nr", R), note("nh", h)], more={"nr": (R / 2, h + .3 * R + .07 * (h + .6 * R)), "nh": (1.16 * R, h / 2)}, height=180)
    f["geo"]["objects"].insert(0, seg("T", "C"))
    return P(f"${R}$ см радиустай, ${h}$ см өндөртэй цилиндрийг зурагт үзүүлсэн шиг конус хэлбэрээр ухав. Конусын орой цилиндрийн доод суурийн төвд байна. Доод сууриас $y$ см өндөрт хийсэн хэвтээ огтлол нь ${pi_(s)}$ см² талбайтай цагираг болов. $y$-ийг олоорой.",
             f"A cylinder with radius ${R}$ cm and height ${h}$ cm is hollowed out in the shape of a cone, as in the figure. The tip of the cone is at the centre of the lower base. A horizontal section at height $y$ cm above the lower base is a ring with area ${pi_(s)}$ cm². Find $y$.",
             f"$y = {y0}$", [(f"$y = {h - y0}$" if h != 2 * y0 else f"$y = {rat(k * y0)}$", "wrong-end" if h != 2 * y0 else "halfway", ("Өндрийг дээд талаас нь хэмжжээ.", "The height was measured from the top.") if h != 2 * y0 else ("Энэ нь нүхний радиус. Өндрийг асуусан.", "That is the radius of the hole. The question asks for the height.")),
                             (f"$y = {rat(k * y0 * k)}$", "ratio-flipped", ("Нүхний радиусаас өндөр рүү шилжихдээ харьцааг урвуу авчээ.", "The ratio was used upside down in going from the radius of the hole to the height.")),
                             (f"$y = {rat((R * R - s) / k)}$", "root-forgotten", ("Квадрат язгуур авахаа мартжээ.", "The square root was forgotten.")), (f"$y = {rat(Q(s * h, R * R))}$", "area-linear", ("Огтлолын талбай өндрөөр жигд өөрчлөгдөнө гэж үзжээ.", "This takes the area to change evenly with the height."))],
             (f"$y$ өндөрт нүхний радиус ${'' if k == 1 else rat(k)}y$ (төстэй гурвалжнаас). Цагиргийн талбай: $\\pi \\cdot {R}^2 - \\pi\\left({rat(k)}y\\right)^2 = {pi_(s)}$. Эндээс ${rat(k*k)}y^2 = {R*R - s}$, $y^2 = {y0*y0}$, $y = {y0}$.",
              f"At height $y$ the hole has radius ${'' if k == 1 else rat(k)}y$ (similar triangles). The area of the ring is $\\pi \\cdot {R}^2 - \\pi\\left({rat(k)}y\\right)^2 = {pi_(s)}$. So ${rat(k*k)}y^2 = {R*R - s}$, $y^2 = {y0*y0}$ and $y = {y0}$."),
             ("Нүхний радиусыг $y$-ээр илэрхийлээрэй.", "Write the radius of the hole in terms of $y$."),
             [f"Eq({R}**2-({S(k)}*{y0})**2, {s})"], fig=f)


@PE.kind("figure", 3, [(3, 0), (6, 1), (6, 0)])
def _(R, half):
    V = Q(4 * R ** 3, 3) / (2 if half else 1)
    H = R if half else 2 * R
    f = (lambda t: R * R - t * t) if half else (lambda t: 2 * R * t - t * t)
    st = 1 if R == 3 else 4
    top = R * R + st
    xm = H + (1 if H < 12 else 2)
    fm = "36 - y^2" if half else f"{2*R}y - y^2"
    cyl = R * R * H
    cone = Q(R * R * H, 3)
    ot = Q(4 * R ** 3, 3) if half else Q(4 * (2 * R) ** 3, 3)
    fo = ("Огтлолын талбай зөвхөн буурч байгаа тул биет нь бүтэн бөмбөрцөг биш.", "The area of the section only falls, so the solid is not a whole ball.") if half else (f"${H}$ см нь бөмбөрцгийн радиус биш, диаметр.", f"${H}$ cm is not the radius of the ball but its diameter.")
    dg = f"$r^2 = {fm}$"
    way = (f"$y$ өндөрт огтлолын радиус $r$ бол зургийн параболаас {dg}, өөрөөр хэлбэл $r^2 + y^2 = {R}^2$. Энэ бол ${R}$ см радиустай, төв нь суурийн түвшинд байгаа хагас бөмбөрцөг. $V = \\frac{{2}}{{3}}\\pi \\cdot {R}^3 = {pi_(V)}$ см³.",
           f"If the section at height $y$ has radius $r$, the parabola gives {dg}, that is, $r^2 + y^2 = {R}^2$. This is a hemisphere of radius ${R}$ cm with its centre at the level of the base. $V = \\frac{{2}}{{3}}\\pi \\cdot {R}^3 = {pi_(V)}$ cm³.") if half else \
          (f"$S = 0$ байх $y$-ийн утгууд нь $0$ ба ${H}$, орой нь $({R},\\ {R*R})$ тул огтлолын радиус $r$ бол {dg}, өөрөөр хэлбэл $r^2 + (y - {R})^2 = {R}^2$. Энэ бол ${R}$ см радиустай бөмбөрцөг. $V = \\frac{{4}}{{3}}\\pi \\cdot {R}^3 = {pi_(V)}$ см³.",
           f"The zeros are $0$ and ${H}$ and the vertex is $({R},\\ {R*R})$, so the radius $r$ of the section satisfies {dg}, that is, $r^2 + (y - {R})^2 = {R}^2$. This is a ball of radius ${R}$ cm. $V = \\frac{{4}}{{3}}\\pi \\cdot {R}^3 = {pi_(V)}$ cm³.")
    par = ("Энэ график нь оройгоо босоо тэнхлэг дээр байрлуулсан параболын хэсэг.", "This graph is part of a parabola with its vertex on the vertical axis.") if half else ("График нь параболын хэсэг.", "The graph is part of a parabola.")
    return P(f"Биетийн хэвтээ огтлол бүр нь дугуй, төвүүд нь нэг босоо шулуун дээр байна. Зурагт огтлолын талбайг $\\pi$ см²-ээр илэрхийлсэн тоо $\\frac{{S}}{{\\pi}}$ өндөр $y$ (см)-ээс хэрхэн хамаарахыг үзүүлэв. {par[0]} Биетийн эзэлхүүнийг олоорой.",
             f"Every horizontal section of a solid is a disc, and the centres lie on one vertical line. The figure shows how the area of the section in units of $\\pi$ cm², that is, $\\frac{{S}}{{\\pi}}$, depends on the height $y$ (cm). {par[1]} Find the volume of the solid.",
             cm3(pi_(V)), [(cm3(pi_(ot)), "half-or-whole", fo),
                           (cm3(pi_(cyl)), "cylinder", ("Бүх огтлолыг хамгийн томтой нь тэнцүү гэж үзжээ. Тэгвэл цилиндр болно.", "This takes every section to be as large as the largest one. That would be a cylinder.")),
                           (cm3(pi_(cone)), "cone", ("Гуравны нэгийг конус шиг авчээ. Огтлолын радиус өндрөөр жигд өөрчлөгдөхгүй байна.", "A third was taken as for a cone. Here the radius does not change evenly with the height."))],
             way, ("Огтлолын радиусын квадратыг $y$-ээр бичээд, тойргийн тэгшитгэлтэй жишээрэй.", "Write the square of the radius of the section in terms of $y$ and compare it with the equation of a circle."),
             [f"Eq(integrate({'36-y**2' if half else f'{2*R}*y-y**2'},(y,0,{H})), {S(V)})"],
             fig=plane(x=(0, xm), y=(0, top), xStep=1, yStep=st, data=True, xLabel="y", yLabel="S/π", paths=curve(f, (0, H), (0, top))))


@PE.kind("figure", 3, [(8, -1, 2, 1, 6), (10, -2, 1, 1, 4), (12, -2, 2, 1, 5)])
def _(w0, wm, d0, dm, h):
    w, d = (lambda t: w0 + wm * t), (lambda t: d0 + dm * t)
    ex = sp.expand((w0 + wm * y_) * (d0 + dm * y_))
    v = Q(sp.solve(sp.diff(ex, y_), y_)[0])
    M = ex.subs(y_, v)
    assert 0 < v < h and v.q == 1 and all(ex.subs(y_, Q(t, 10) * h) <= M for t in range(11))
    gap = 2
    g = w0 + 1 + gap
    wd = max(d0, d(h))
    tot = g + wd + 1
    a = [(1, 1), (1 + w0, 1), (1 + w(h), 1 + h), (1, 1 + h)]
    b = [(g, 1), (g + d0, 1), (g + d(h), 1 + h), (g, 1 + h)]
    z1, z2 = Q(-w0, wm), Q(-d0, dm)
    c2 = cm2
    return P("Зурагт биетийг урдаас нь (зүүн талд) ба хажуугаас нь (баруун талд) харсан дүрсийг үзүүлэв. Нэг нүдний тал $1$ см. Хэвтээ огтлол бүр нь тэгш өнцөгт. Хэвтээ огтлолын хамгийн их талбайг олоорой.",
             "The figure shows a solid from the front (on the left) and from the side (on the right). The side of a square is $1$ cm. Every horizontal section is a rectangle. Find the greatest area of a horizontal section.",
             c2(M), [(c2(w0 * d(h)), "different-levels", ("Урд талын хамгийн том өргөн, хажуугийн хамгийн том өргөнийг үржүүлжээ. Тэд өөр түвшинд байна.", "The greatest widths of the two views were multiplied, but they lie at different levels.")),
                     (c2(w0 * d0), "bottom", ("Энэ нь доод суурийн талбай. Дээшээ нэг өргөн багасаж, нөгөө нь өснө.", "That is the area of the lower base. Going up, one width falls and the other grows.")),
                     (c2(ex.subs(y_, v + 1)), "not-greatest", (f"Энэ нь ${rat(v + 1)}$ см өндрийн огтлол. Үүнээс доор илүү том огтлол бий.", f"That is the section at ${rat(v + 1)}$ cm. There is a larger one below it.")), (c2(w(h) * d(h)), "top", ("Энэ нь дээд талын огтлол.", "That is the section at the top."))],
             (f"Доод талаас $y$ см өндөрт нэг тал нь ${w0} - {'' if wm == -1 else -wm}y$ см, нөгөө нь ${d0} + y$ см. Талбай $S = ({w0} - {'' if wm == -1 else -wm}y)({d0} + y)$. $S = 0$ байх $y$-ийн утгууд ${rat(z1)}$ ба ${rat(z2)}$ тул оройн $y = \\frac{{{rat(z1)} + ({rat(z2)})}}{{2}} = {rat(v)}$. Хамгийн их талбай ${w(v)} \\cdot {d(v)} = {M}$ см².",
              f"At $y$ cm above the bottom one side is ${w0} - {'' if wm == -1 else -wm}y$ cm and the other ${d0} + y$ cm. The area is $S = ({w0} - {'' if wm == -1 else -wm}y)({d0} + y)$. The zeros of this parabola are ${rat(z1)}$ and ${rat(z2)}$, so the vertex is at $y = \\frac{{{rat(z1)} + ({rat(z2)})}}{{2}} = {rat(v)}$. The greatest area is ${w(v)} \\cdot {d(v)} = {M}$ cm²."),
             ("Хоёр өргөнийг өндөр $y$-ээр илэрхийлээд үржүүлээрэй. Ямар функц гарах вэ?", "Write both widths in terms of the height $y$ and multiply. What kind of function is it?"),
             [f"Eq(({w0}+({wm})*{v})*({d0}+{dm}*{v}), {M})", *[f"({w0}+({wm})*{S(Q(t, 2))})*({d0}+{dm}*{S(Q(t, 2))}) <= {M}" for t in range(2 * h + 1)]], fig=paper(tot, h + 2, [a, b], height=170))


# ---------------------------------------------------------------- F
PF = Part("F", 2, ("Эргэлтийн бие", "Solids of revolution"),
          ("Тэнхлэг хүртэлх зай нь радиус, тэнхлэгийн дагуух урт нь өндөр болно.", "The distance to the axis becomes a radius, and the length along the axis a height."),
          ("Хавтгай дүрсийг шулууныг тойруулан эргүүлэхэд үүсэх биетийг төсөөлж хэмжих.", "Picture and measure the solid made when a plane region turns about a line."),
          ("Мужийг тэгш өнцөгт ба тэгш өнцөгт гурвалжнуудад хуваагаарай. Тэнхлэгт хүрээгүй дүрс дотроо хоосон зайтай биет өгнө.", "Split the region into rectangles and right triangles. A region that does not touch the axis gives a solid with a space inside."))

HOLE = [
    [[(1, 6), (3, 6), (3, 8), (1, 8)], [(0, 3.4), (3, 4.2), (3, 5.2)], [(1, .4), (3.4, .4), (2.2, 2.4)], [(0, 9), (2, 9), (2.8, 11), (0, 11)]],
    [[(0, 0.4), (3, 0.4), (0, 2.4)], [(1.2, 3.4), (3.4, 3.4), (3.4, 5), (.6, 5)], [(0, 6), (2, 7), (4, 6), (2, 8)], [(2, 9), (4, 9), (3, 11)]],
    [[(.8, .4), (3.4, .4), (3.4, 2.4), (.8, 2.4)], [(0, 3.4), (2.6, 3.4), (2.6, 5.2), (0, 5.2)], [(1.4, 6), (3.6, 6.8), (1.4, 8)], [(.7, 10), (2.2, 9), (3.7, 10), (2.2, 11)]],
]


@PF.kind("figure", 1, [0, 1, 2])
def _(i):
    sh = sorted(HOLE[i], key=lambda s: -max(p[1] for p in s))
    L = "KLMN"
    mn_ = [min(p[0] for p in s) for s in sh]
    ok = [c for c, m in zip(L, mn_) if m > 0]
    touch = [c for c, m, s in zip(L, mn_, sh) if m == 0 and sum(p[0] == 0 for p in s) == 1]
    pts, o = {"t": (0, 11.6), "b": (0, -.2), "ln": (-.45, 11.2)}, [seg("b", "t", dashed=True), note("ln", "l")]
    for j, s in enumerate(sh):
        ids = [f"s{j}{k}" for k in range(len(s))]
        pts.update(zip(ids, s))
        pts[f"n{j}"] = (4.7, (max(p[1] for p in s) + min(p[1] for p in s)) / 2)
        o += [polygon(*ids, fill=True), *[seg(x, y) for x, y in zip(ids, ids[1:] + ids[:1])], note(f"n{j}", L[j])]
    allw = ls(list(L))
    with_t = ls([c for c in L if c in ok or c in touch])
    op = ls([c for c in L if c not in ok])
    one = ls(ok[:-1]) if len(ok) > 1 else ls([])
    cand = [(with_t, "touching", ("Тэнхлэгт нэг цэгээр ч хүрсэн дүрс нүхийг хаана.", "A shape that touches the axis even at one point closes the hole.")),
            (op, "opposite", ("Тэнхлэгт хүрсэн дүрс нэвт нүх үүсгэхгүй.", "A shape that touches the axis gives no hole through the solid.")),
            (allw, "all", ("Тэнхлэгт хүрсэн дүрс байна. Тэр нь нүх үлдээхгүй.", "There is a shape that touches the axis. It leaves no hole.")),
            (one, "missed", (f"${ok[-1]}$ дүрс ч тэнхлэгт хүрэхгүй.", f"The shape ${ok[-1]}$ does not touch the axis either."))]
    cand = [c for c in cand if c[0] != "$$"]
    return P("Зурагт $l$ тэнхлэг ба дөрвөн дүрсийг үзүүлэв. Дүрс бүрийг тусад нь $l$-ийг тойруулан бүтэн эргүүлнэ. Дээрээс доош нэвт гарсан нүхтэй биет үүсгэх бүх дүрсийн үсгийг таслалаар зааглан бичээрэй.",
             "The figure shows the axis $l$ and four shapes. Each shape is turned a full circle about $l$, one at a time. Write the letters of all the shapes that give a solid with a hole right through it from top to bottom, separated by commas.",
             ls(ok), cand, (f"Нэвт нүх гарахын тулд дүрсийн цэг бүр тэнхлэгээс зайтай байх ёстой. Ийм дүрс: {ls(ok)}. Тэнхлэгт талаараа эсвэл оройгоороо хүрсэн дүрсийн биет тэр газраа битүү.", f"For a hole right through, every point of the shape must be away from the axis. Such shapes are {ls(ok)}. Where a shape touches the axis along a side or at a corner, the solid is closed."),
             ("Дүрс тэнхлэгт хүрсэн газарт биет юу болох вэ?", "What happens to the solid where the shape touches the axis?"),
             [*[f"{sp.nsimplify(m)} > 0" if c in ok else f"Eq({sp.nsimplify(m)}, 0)" for c, m in zip(L, mn_)]], fig=geo_fig(pts, o, height=250))


@PF.kind("figure", 2, [([(0, 2, 3), (2, 5, 2), (5, 6, 4)], "x"), ([(0, 2, 5), (2, 4, 3), (4, 5, 1)], "y"), ([(0, 3, 1), (3, 4, 5), (4, 6, 2)], "x")])
def _(st, ax):
    vx = sum(h * h * (b - a) for a, b, h in st)
    vy = sum(h * (b * b - a * a) for a, b, h in st)
    V, oth = (vx, vy) if ax == "x" else (vy, vx)
    path = [(0, 0)]
    for a, b, h in st:
        path += [(a, h), (b, h)]
    path += [(st[-1][1], 0), (0, 0)]
    A_ = sum(h * (b - a) for a, b, h in st)
    if ax == "x":
        tm = " + ".join(f"{h}^2 \\cdot {b - a}" for a, b, h in st)
        way = ("Муж гурван тэгш өнцөгтөөс тогтоно. $x$ тэнхлэгийг тойруулахад тэгш өнцөгтийн өндөр нь радиус, суурь нь цилиндрийн өндөр болно", "The region is made of three rectangles. About the $x$-axis the height of a rectangle becomes a radius and its base the height of a cylinder")
    else:
        tm = " + ".join(f"{h}({b}^2 - {a}^2)" if a else f"{h} \\cdot {b}^2" for a, b, h in st)
        way = ("Муж гурван тэгш өнцөгтөөс тогтоно. $y$ тэнхлэгийг тойруулахад эхнийх нь цилиндр, бусад нь цагираг суурьтай биет болно", "The region is made of three rectangles. About the $y$-axis the first gives a cylinder and the others give solids with a ring as base")
    big_ = (max(h for *_, h in st) ** 2 * st[-1][1]) if ax == "x" else st[-1][1] ** 2 * max(h for *_, h in st)
    return P(f"Зурагт будсан мужийг ${ax}$ тэнхлэгийг тойруулан бүтэн эргүүлэв. Үүссэн биетийн эзэлхүүнийг олоорой. Хариуг $\\pi$-ээр илэрхийлээрэй.",
             f"The shaded region in the figure is turned a full circle about the ${ax}$-axis. Find the volume of the solid. Give the answer in terms of $\\pi$.",
             np_(V), [(np_(oth), "wrong-axis", (f"Мужийг ${'y' if ax == 'x' else 'x'}$ тэнхлэгийг тойруулан эргүүлжээ.", f"This turns the region about the ${'y' if ax == 'x' else 'x'}$-axis.")),
                      (np_(big_), "outer-cylinder", ("Биетийг бүхэлд нь багтаасан цилиндрийн эзэлхүүнийг авчээ.", "That is the volume of the cylinder that contains the whole solid.")),
                      (np_(A_), "not-squared", ("Мужийн талбайг $\\pi$-ээр үржүүлжээ. Радиусыг квадрат зэрэгт дэвшүүлнэ.", "The area of the region was multiplied by $\\pi$. The radius must be squared."))],
             (f"{way[0]}. $V = \\pi({tm}) = {pi_(V)}$.", f"{way[1]}. $V = \\pi({tm}) = {pi_(V)}$."),
             ("Мужийг босоо шугамаар тэгш өнцөгтүүдэд хуваагаад тус бүрийг эргүүлээрэй.", "Cut the region into rectangles by vertical lines and turn each of them."),
             [f"Eq({tm.replace(chr(92) + 'cdot', '*').replace('^', '**').replace('(', '*(')}, {V})"], fig=plane(x=(-1, 7), y=(-1, 7), regions=[[(a, 0), (b, 0), (b, h), (a, h)] for a, b, h in st], paths=[path]))


@PF.kind("reverse", 2, [(3, 4), (6, 8), (5, 12)])
def _(a, b):
    v1, v2 = a * b * b, a * a * b
    c = math.isqrt(a * a + b * b)
    assert c * c == a * a + b * b
    cm = lambda v: u(v, "см", "cm")
    return P(f"Тэгш өнцөгтийг нэг талыг нь тойруулан, дараа нь түүнтэй залгаа талыг нь тойруулан бүтэн эргүүлэв. Үүссэн хоёр цилиндрийн эзэлхүүн ${pi_(v1)}$ см³ ба ${pi_(v2)}$ см³. Тэгш өнцөгтийн диагоналийн уртыг олоорой.",
             f"A rectangle is turned a full circle about one of its sides and then about a side next to it. The two cylinders have volumes ${pi_(v1)}$ cm³ and ${pi_(v2)}$ cm³. Find the length of the diagonal of the rectangle.",
             cm(c), [(cm(a + b), "sides-added", ("Хоёр талын нийлбэрийг авчээ. Диагональ нь гипотенуз.", "The two sides were added. The diagonal is a hypotenuse.")), (cm(b), "halfway", ("Энэ нь тэгш өнцөгтийн урт тал.", "That is the longer side of the rectangle.")), 
                     (cm(a * b), "area", ("Энэ тоо тэгш өнцөгтийн талбайг заана.", "This number is the area of the rectangle."))],
             (f"Талууд нь $a < b$ бол эзэлхүүнүүд $\\pi b^2 a$ ба $\\pi a^2 b$. Хуваавал $\\frac{{b}}{{a}} = \\frac{{{v1}}}{{{v2}}} = {rat(Q(b, a))}$. $a^2 b = {v2}$ тэгшитгэлд $b = {rat(Q(b, a))}a$-г орлуулбал $a^3 = {a**3}$, $a = {a}$, $b = {b}$. Диагональ $\\sqrt{{{a}^2 + {b}^2}} = {c}$ см.",
              f"With sides $a < b$ the volumes are $\\pi b^2 a$ and $\\pi a^2 b$. Dividing, $\\frac{{b}}{{a}} = \\frac{{{v1}}}{{{v2}}} = {rat(Q(b, a))}$. Putting $b = {rat(Q(b, a))}a$ into $a^2 b = {v2}$ gives $a^3 = {a**3}$, so $a = {a}$ and $b = {b}$. The diagonal is $\\sqrt{{{a}^2 + {b}^2}} = {c}$ cm."),
             ("Хоёр эзэлхүүнийг талуудаар нь бичээд хооронд нь хуваагаарай.", "Write the two volumes with the sides and divide one by the other."),
             [f"Eq({a}*{b}**2, {v1})", f"Eq({a}**2*{b}, {v2})", f"Eq({a}**2+{b}**2, {c}**2)"])


@PF.kind("figure", 2, [(3,), (6,), (9,)])
def _(r):
    V = Q(r ** 3, 3)
    pts = {"o": (0, 0), "a": (4, 0), "b": (4, 4), "c": (0, 4), "l1": (0, -.7), "l2": (0, 4.8), "ln": (-.35, 4.6), "n": (2, -.35)}
    ids = []
    for i in range(25):
        w = math.radians(90 * i / 24)
        pts[f"q{i}"] = (4 * math.cos(w), 4 * math.sin(w))
        ids.append(f"q{i}")
    o = [polygon(*ids, "b", fill=True), seg("o", "a"), seg("a", "b"), seg("b", "c"), seg("o", "c"), arc("o", 4, 0, 90), seg("l1", "l2", dashed=True), note("ln", "l"), note("n", r)]
    return P(f"Зурагт ${r}$ см талтай квадрат ба төв нь квадратын оройд байгаа дугуйн дөрөвний нэгийг үзүүлэв. Нумын гадна талд үлдсэн будсан мужийг квадратын талыг агуулсан $l$ шулууныг тойруулан бүтэн эргүүлэв. Үүссэн биетийн эзэлхүүнийг олоорой.",
             f"The figure shows a square with side ${r}$ cm and a quarter of a disc with its centre at a corner of the square. The shaded region outside the arc is turned a full circle about the line $l$, which contains a side of the square. Find the volume of the solid.",
             cm3(pi_(V)), [(cm3(pi_(2 * V)), "wrong-part", ("Энэ нь дугуйн дөрөвний нэг хэсгээс үүсэх хагас бөмбөрцөг. Будсан муж түүний гадна байна.", "That is the hemisphere made by the quarter disc. The shaded region lies outside it.")),
                           (cm3(pi_(3 * V)), "whole-square", ("Энэ нь бүтэн квадратаас үүсэх цилиндр.", "That is the cylinder made by the whole square.")),
                           (cm3(pi_(Q(3 * V, 4))), "quarter", ("Цилиндрийн дөрөвний нэгийг авчээ. Дугуйн дөрөвний нэг эргэхэд хагас бөмбөрцөг болно.", "A quarter of the cylinder was taken. The quarter disc turns into a hemisphere."))],
             (f"Квадратаас ${r}$ см радиустай, ${r}$ см өндөртэй цилиндр үүснэ: ${pi_(r**3)}$ см³. Дугуйн дөрөвний нэгээс хагас бөмбөрцөг үүснэ: $\\frac{{2}}{{3}}\\pi \\cdot {r}^3 = {pi_(2*V)}$ см³. Будсан мужаас үүсэх биет: ${pi_(r**3)} - {pi_(2*V)} = {pi_(V)}$ см³. Энэ нь ижил радиус, өндөртэй конусын эзэлхүүнтэй тэнцүү.",
              f"The square gives a cylinder of radius ${r}$ cm and height ${r}$ cm: ${pi_(r**3)}$ cm³. The quarter disc gives a hemisphere: $\\frac{{2}}{{3}}\\pi \\cdot {r}^3 = {pi_(2*V)}$ cm³. The shaded region gives ${pi_(r**3)} - {pi_(2*V)} = {pi_(V)}$ cm³. That is the volume of a cone with the same radius and height."),
             ("Квадрат ба дугуйн дөрөвний нэг тус бүр ямар биет үүсгэх вэ?", "What solid does the square make, and what does the quarter disc make?"),
             [f"Eq({r}**3-Rational(2,3)*{r}**3, {S(V)})"], fig=geo_fig(pts, o, height=190))


@PF.kind("multi-step", 3, [((3, 4), 2, 0), ((6, 1), 3, 1), ((1, 6), 3, 0)])
def _(p, k, inv):
    m = Q(-1, k) if inv else Q(-k)
    b = p[1] - m * p[0]
    a = -b / m
    vx, vy = b * b * a / 3, a * a * b / 3
    assert (vy == k * vx) if inv else (vx == k * vy)
    m2 = 1 / m
    b2 = p[1] - m2 * p[0]
    b3 = p[1] + m * p[0]
    big1, big2 = ("$y$", "$x$") if inv else ("$x$", "$y$")
    ans = f"$y = {lin(m, b)}$"
    rt_ = "\\frac{b^2 a}{a^2 b}"
    return P(f"Налалт нь сөрөг шулуун $({p[0]},\\ {p[1]})$ цэгийг дайрч, координатын тэнхлэгүүдтэй нэгдүгээр мөчид гурвалжин үүсгэнэ. Гурвалжныг {big1} тэнхлэгийг тойруулан эргүүлэхэд үүсэх конусын эзэлхүүн {big2} тэнхлэгийг тойруулан эргүүлэхэд үүсэх конусынхаас ${k}$ дахин их. Шулууны тэгшитгэлийг $y$-ийг илэрхийлсэн хэлбэрээр бичээрэй.",
             f"A line with a negative slope passes through the point $({p[0]},\\ {p[1]})$ and makes a triangle with the coordinate axes in the first quadrant. The cone made by turning the triangle about the {big1}-axis has ${k}$ times the volume of the cone made by turning it about the {big2}-axis. Write the equation of the line, solved for $y$.",
             ans, [(f"$y = {lin(m2, b2)}$", "slope-flipped", ("Хоёр тэнхлэгийн үүргийг сольж авчээ.", "The parts of the two axes were swapped.")),
                   (f"$y = {lin(-m, p[1] + m * p[0])}$", "sign", ("Налалт нь сөрөг байх ёстой.", "The slope must be negative.")),
                   (f"$y = {lin(-Q(k) ** 2 if not inv else Q(-1, k * k), p[1] + (Q(k) ** 2 if not inv else Q(1, k * k)) * p[0])}$", "ratio-squared", ("Эзэлхүүнүүдийн харьцаа нь $\\frac{b}{a}$. Квадрат зэрэгт дэвшүүлэх шаардлагагүй.", "The ratio of the volumes is $\\frac{b}{a}$. It does not have to be squared."))],
             (f"Шулуун тэнхлэгүүдийг $(a,\\ 0)$ ба $(0,\\ b)$ цэгээр огтолно гэе. $x$ тэнхлэгийг тойруулсан конусын радиус $b$, өндөр $a$; $y$ тэнхлэгийнх эсрэгээр. $\\frac{{1}}{{3}}\\pi$ хураагдаж, харьцаа нь ${rt_} = \\frac{{b}}{{a}} = {rat(b/a)}$, налалт нь $-\\frac{{b}}{{a}} = {rat(m)}$. Цэгийг орлуулбал ${p[1]} = {rat(m)} \\cdot {p[0]} + b$, $b = {rat(b)}$. Иймд {ans}.",
              f"Let the line meet the axes at $(a,\\ 0)$ and $(0,\\ b)$. About the $x$-axis the cone has radius $b$ and height $a$; about the $y$-axis it is the other way round. The $\\frac{{1}}{{3}}\\pi$ cancels, so the ratio is ${rt_} = \\frac{{b}}{{a}} = {rat(b/a)}$ and the slope is $-\\frac{{b}}{{a}} = {rat(m)}$. Putting in the point, ${p[1]} = {rat(m)} \\cdot {p[0]} + b$, so $b = {rat(b)}$. Therefore {ans}."),
             ("Тэнхлэгүүд дээрх катетуудыг $a$, $b$ гэж тэмдэглээд хоёр эзэлхүүний харьцааг хураагаарай.", "Call the legs on the axes $a$ and $b$ and simplify the ratio of the two volumes."),
             [f"Eq({S(b)}+({S(m)})*{p[0]}, {p[1]})", f"Eq({S(vy if inv else vx)}, {k}*{S(vx if inv else vy)})"])


@PF.kind("figure", 3, [(-2, 4, 1, -2, 4), (0, 3, 2, 2, 6), (-3, 6, Q(1, 2), -1, 3)])
def _(xa, xb, m, b, r):
    AB = xb - xa
    V = Q(AB * r * r, 3)
    x1, x2 = sorted([(r - b) / Q(m), (-r - b) / Q(m)])
    assert x1.q == 1 and x2.q == 1 and max(abs(x1), abs(x2)) <= 8
    f = lambda t: m * t + b
    lst = lambda a, b_: f"${rat(a)},\\ {rat(b_)}$"
    w1, w2 = sorted([(Q(r * r) / 1 - b) / Q(m), (-Q(r * r) - b) / Q(m)])
    return P(f"$A({xa},\\ 0)$, $B({xb},\\ 0)$ цэг өгөв. $C$ цэг зурагт байгаа шулуун дээр оршино. $ABC$ гурвалжныг $x$ тэнхлэгийг тойруулан бүтэн эргүүлэхэд үүссэн биетийн эзэлхүүн ${pi_(V)}$. $C$ цэгийн $x$ координатын бүх боломжит утгыг таслалаар зааглан бичээрэй.",
             f"The points $A({xa},\\ 0)$ and $B({xb},\\ 0)$ are given. The point $C$ lies on the line in the figure. When triangle $ABC$ is turned a full circle about the $x$-axis, the solid has volume ${pi_(V)}$. Write all possible values of the $x$-coordinate of $C$, separated by a comma.",
             lst(x1, x2), [(n(max(x1, x2)), "one-solution", ("$C$ цэг $x$ тэнхлэгийн доор ч байж болно.", "$C$ may also lie below the $x$-axis.")),
                           (lst(-r, r), "y-for-x", ("Энэ нь $C$ цэгийн $y$ координатууд. Шулууны тэгшитгэлд орлуулж $x$-ийг олоорой.", "Those are the $y$-coordinates of $C$. Put them into the equation of the line to find $x$.")),
                           (lst(w1, w2), "root-forgotten", ("Зайн квадратыг зай гэж авчээ.", "The square of the distance was taken for the distance."))],
             (f"$C$-гээс $x$ тэнхлэг хүртэлх зайг $r$ гэвэл биет нь $r$ радиустай хоёр конусын нийлбэр эсвэл ялгавар, аль ч тохиолдолд $V = \\frac{{1}}{{3}}\\pi r^2 \\cdot AB$. $\\frac{{1}}{{3}}\\pi r^2 \\cdot {AB} = {pi_(V)}$ тул $r = {r}$, $C$-гийн $y$ координат ${r}$ эсвэл ${-r}$. Зургийн шулуун $y = {lin(m, b)}$ тул $x = {rat((r - b) / Q(m))}$ эсвэл $x = {rat((-r - b) / Q(m))}$.",
              f"Let $r$ be the distance from $C$ to the $x$-axis. The solid is the sum or the difference of two cones of radius $r$, and in every case $V = \\frac{{1}}{{3}}\\pi r^2 \\cdot AB$. From $\\frac{{1}}{{3}}\\pi r^2 \\cdot {AB} = {pi_(V)}$, $r = {r}$, so the $y$-coordinate of $C$ is ${r}$ or ${-r}$. The line in the figure is $y = {lin(m, b)}$, so $x = {rat((r - b) / Q(m))}$ or $x = {rat((-r - b) / Q(m))}$."),
             ("Эзэлхүүн $C$ цэгийн зөвхөн $x$ тэнхлэг хүртэлх зайнаас хамаарна.", "The volume depends only on the distance from $C$ to the $x$-axis."),
             [f"Eq(Rational({AB},3)*({S(m)}*({x1})+({b}))**2, {S(V)})", f"Eq(Rational({AB},3)*({S(m)}*({x2})+({b}))**2, {S(V)})"],
             fig=plane(x=(-8, 8), y=(-8, 8), lines=[(m, b)], points=[(xa, 0, "A"), (xb, 0, "B")]))


@PF.kind("multi-step", 3, [(3, 5), (2, 7), (4, 3)])
def _(w, h):
    V = lambda t: h * w * (2 * t + w)
    T = [1, 2, 3]
    tb = lambda a, b: table([a, *[f"${t}$" for t in T]], [[b, *[f"${pi_(V(t))}$" for t in T]]])
    dd = 2 * w * h
    cm = lambda v: u(v, "см", "cm")
    return P(f"Тэгш өнцөгтийг нэг талтай нь параллель, түүнийг огтлохгүй тэнхлэгийг тойруулан эргүүлнэ. Тэнхлэгээс хамгийн ойр тал хүртэлх зай $t$. Хүснэгтэд үүссэн биетийн эзэлхүүнийг өгөв.{tb('$t$ (см)', '$V$ (см³)')}Тэгш өнцөгтийн тэнхлэгт перпендикуляр талын уртыг олоорой.",
             f"A rectangle is turned about an axis that is parallel to one of its sides and does not cross it. The distance from the axis to the nearest side is $t$. The table gives the volume of the solid.{tb('$t$ (cm)', '$V$ (cm³)')}Find the length of the side of the rectangle that is perpendicular to the axis.",
             cm(w), [(cm(h), "other-side", ("Энэ нь тэнхлэгтэй параллель тал.", "That is the side parallel to the axis.")), (cm(Q(w, 2)), "not-halved", ("Ялгавар нь $2\\pi wh$. $2$-ыг мартжээ.", "The difference is $2\\pi wh$. The $2$ was forgotten.")),
                     (cm(Q(V(1), w * h)), "t-not-zero", ("$t = 1$ үеийн эзэлхүүнийг $t = 0$ үеийнх гэж авчээ.", "The volume for $t = 1$ was used as if it were for $t = 0$.")),
                     (cm(w * h), "area", ("Энэ тоо тэгш өнцөгтийн талбайг заана.", "This number is the area of the rectangle."))],
             (f"Перпендикуляр талыг $w$, параллель талыг $h$ гэвэл $V = \\pi h\\left((t + w)^2 - t^2\\right) = 2\\pi wh \\cdot t + \\pi w^2 h$. Хүснэгтэд $V$ алхам бүрд ${pi_(dd)}$ нэмэгдэнэ: $wh = {w*h}$. $t = 0$ үед ${pi_(V(1))} - {pi_(dd)} = {pi_(V(0))}$, өөрөөр хэлбэл $w^2 h = {V(0)}$. Хуваавал $w = {V(0)} : {w*h} = {w}$ см.",
              f"Let $w$ be the perpendicular side and $h$ the parallel one. Then $V = \\pi h\\left((t + w)^2 - t^2\\right) = 2\\pi wh \\cdot t + \\pi w^2 h$. In the table $V$ grows by ${pi_(dd)}$ at each step, so $wh = {w*h}$. For $t = 0$ it is ${pi_(V(1))} - {pi_(dd)} = {pi_(V(0))}$, that is, $w^2 h = {V(0)}$. Dividing, $w = {V(0)} : {w*h} = {w}$ cm."),
             ("Гадна ба дотор цилиндрийн ялгаврыг $t$-ээр бичээрэй. Хүснэгтийн тоонууд ямар дараалал үүсгэж байна вэ?", "Write the difference of the outer and inner cylinders in terms of $t$. What kind of sequence do the numbers in the table make?"),
             [*[f"Eq({h}*(({t}+{w})**2-{t}**2), {V(t)})" for t in T], f"Eq(Rational({V(0)},{w*h}), {w})"])


# ---------------------------------------------------------------- G
PG = Part("G", 2, ("Нягт", "Density"),
          ("Нягтын нэгж юуг юунд хуваахыг хэлж өгнө.", "The unit of a density says what to divide by what."),
          ("Талбайн ба эзэлхүүний нягтыг бодит нөхцөлд ашиглах.", "Use densities by area and by volume in real situations."),
          ("Нягт нь хэмжээг орон зайд хуваасан ногдвор. Хэсгүүдийн хэмжээ нэмэгдэнэ, нягт нэмэгдэхгүй.", "Density is an amount divided by the space it takes. The amounts of the parts add up, the densities do not."))


@PG.kind("figure", 1, [([(1, 2), (3, 6), (4, 8), (6, 12)], (5, 12), 2), ([(1, 4), (2, 8), (3, 12), (5, 20)], (4, 18), 2), ([(1, 3), (2, 6), (4, 12), (5, 15)], (3, 12), 3)])
def _(P4, od, st):
    g = Q(P4[0][1], P4[0][0])
    assert all(Q(b, a) == g for a, b in P4) and Q(od[1], od[0]) != g and all(b % st == 0 for _, b in [*P4, od])
    d = Q(od[1], od[0])
    pts = sorted([*P4, od])
    lab = dict(zip(pts, "ABCDE"))
    top = max(b for _, b in pts) + st
    un = lambda v: f"${dec(v) if Q(v).q in (1, 2, 4, 5) else rat(v)}$"
    sm = sum(b for _, b in pts), sum(a for a, _ in pts)
    return P("Зурагт таван чулууны эзэлхүүн $V$ (см³) ба массыг (г) цэгээр тэмдэглэв. Дөрөв нь ижил материал, нэг нь өөр материал. Өөр материалын чулууны нягт хэдэн г/см³ вэ?",
             "The points in the figure show the volume $V$ (cm³) and the mass (g) of five stones. Four are of the same material and one is different. What is the density of the different stone, in g/cm³?",
             un(d), [(un(g), "majority", ("Энэ нь нөгөө дөрвөн чулууны нягт.", "That is the density of the other four stones.")), (un(Q(od[0], od[1])), "inverted", ("Эзэлхүүнийг массад хуваажээ. г/см³ нэгж массыг эзэлхүүнд хуваахыг заана.", "The volume was divided by the mass. The unit g/cm³ says mass divided by volume.")),
                     (un(od[1]), "mass", ("Энэ нь тэр чулууны масс.", "That is the mass of this stone.")), (un(od[1] - od[0]), "difference", ("Массаас эзэлхүүнийг хасжээ. Нягт нь ногдвор.", "The volume was subtracted from the mass. Density is a quotient."))],
             (f"Нягт ижил бол цэгүүд координатын эхийг дайрсан нэг шулуун дээр оршино. {', '.join(f'${lab[p]}$' for p in sorted(P4))} цэгийн хувьд масс : эзэлхүүн $= {rat(g)}$. ${lab[od]}$ цэг энэ шулуун дээр биш: ${od[1]} : {od[0]} = {dec(d)}$ г/см³.",
              f"Stones of equal density lie on one line through the origin. For {', '.join(f'${lab[p]}$' for p in sorted(P4))} mass : volume $= {rat(g)}$. The point ${lab[od]}$ is not on this line: ${od[1]} : {od[0]} = {dec(d)}$ g/cm³."),
             ("Нягт ижил бол масс эзэлхүүнтэй пропорционал. Аль цэг бусдынхаа шулуунаас гарсан бэ?", "For equal density the mass is proportional to the volume. Which point leaves the line of the others?"),
             [f"Eq(Rational({od[1]},{od[0]}), {S(d)})", *[f"Eq(Rational({b},{a}), {S(g)})" for a, b in P4]],
             fig=tuple(plane(x=(0, 7), y=(0, top), xStep=1, yStep=st, data=True, xLabel="V", yLabel=l, points=[(*p, c) for p, c in lab.items()]) for l in ("г", "g")))


@PG.kind("multi-step", 2, [(80, Q(4, 5), 500, ("цаас", "paper", "цаасны", "хуудас")), (240, Q(4, 5), 100, ("картон", "card", "картоны", "хуудас")), (3900, Q(39, 5), 40, ("ган", "steel", "гангийн", "хуудас"))])
def _(g, d, k, nm):
    t = Q(g, 1000) / Q(d)  # mm: g/m2 / (g/cm3 * 10000 cm2) in cm, times 10
    tot = t * k
    assert tot.q == 1
    mm = lambda v: u(dec(v), "мм", "mm")
    vol = Q(g) / d
    return P(f"{nm[2].capitalize()} $1$ м² хуудас ${g}$ г масстай, нягт нь ${dec(d)}$ г/см³. Ийм ${k}$ хуудсыг зайгүй давхарлавал овоолго хэдэн миллиметр зузаан болох вэ?",
             f"A $1$ m² sheet of {nm[1]} has a mass of ${g}$ g, and the density of the {nm[1]} is ${dec(d)}$ g/cm³. ${k}$ such sheets are stacked without gaps. How many millimetres thick is the stack?",
             mm(tot), [(mm(t), "one-sheet", ("Энэ нь нэг хуудасны зузаан.", "That is the thickness of one sheet.")), (mm(tot / 10), "cm-for-mm", ("Сантиметрээр гарсан хариуг миллиметр болгоогүй байна.", "The answer in centimetres was not changed into millimetres.")),
                       (mm(tot * 100), "square-metre", ("$1$ м² нь $100$ см² биш, $10\\,000$ см².", "$1$ m² is not $100$ cm² but $10\\,000$ cm²."))],
             (f"$1$ м² хуудасны эзэлхүүн ${g} : {dec(d)} = {rat(vol)}$ см³. Талбай нь $10\\,000$ см² тул зузаан нь ${rat(vol)} : 10\\,000 = {dec(vol/10000)}$ см буюу ${dec(t)}$ мм. ${k}$ хуудас: ${k} \\cdot {dec(t)} = {rat(tot)}$ мм.",
              f"The volume of $1$ m² of the sheet is ${g} : {dec(d)} = {rat(vol)}$ cm³. Its area is $10\\,000$ cm², so it is ${rat(vol)} : 10\\,000 = {dec(vol/10000)}$ cm thick, or ${dec(t)}$ mm. ${k}$ sheets: ${k} \\cdot {dec(t)} = {rat(tot)}$ mm."),
             ("Масс ба нягтаас $1$ м² хуудасны эзэлхүүнийг олоорой. Тэр нь маш нимгэн параллелепипед.", "Find the volume of $1$ m² of the sheet from its mass and density. The sheet is a very thin box."),
             [f"Eq(Rational({g},1)/{S(d)}/10000*10*{k}, {tot})"])


@PG.kind("reverse", 2, [(6000, 1500, 3000), (5000, 1000, 2000), (8000, 500, 3500)])
def _(a, b, c):
    p = Q(c - b, a - b)
    return P(f"Хот төв ба захын хэсгээс тогтоно. Хүн амын нягтшил төв хэсэгт км² тутамд ${a}$ хүн, захын хэсэгт ${b}$ хүн, хотын хэмжээнд дунджаар ${c}$ хүн. Төв хэсэг хотын газар нутгийн ямар хэсгийг эзэлдэг вэ? Бутархайгаар бичээрэй.",
             f"A town consists of a centre and outskirts. The population density is ${a}$ people per km² in the centre, ${b}$ in the outskirts and ${c}$ for the town as a whole. What part of the area of the town is the centre? Write a fraction.",
             n(p), [(n(1 - p), "other-part", ("Энэ нь захын хэсгийн газар нутагт эзлэх хэсэг.", "That is the part taken by the outskirts.")), (n(Q(c, a)), "one-density", ("Захын хэсэгт хүн амьдардаггүй гэж үзжээ.", "This takes the outskirts to be empty of people.")),
                    (n(Q(c, a + b)), "densities-added", ("Нягтуудыг нэмжээ. Хүний тоог нэмэх ёстой.", "The densities were added. It is the numbers of people that add up.")), (n(p * a / c), "people-not-area", ("Энэ нь төвд амьдардаг хүмүүсийн нийт хүн амд эзлэх хэсэг.", "That is the part of the people who live in the centre."))],
             (f"Хотын талбайг $1$, төвийн хэсгийг $p$ гэе. Хүний тоогоор: ${a}p + {b}(1 - p) = {c}$. ${a - b}p = {c - b}$, $p = {rat(p)}$.",
              f"Let the area of the town be $1$ and that of the centre $p$. Counting people: ${a}p + {b}(1 - p) = {c}$. ${a - b}p = {c - b}$, so $p = {rat(p)}$."),
             ("Хотын талбайг $1$ гээд хоёр хэсгийн хүний тоог нэмж бичээрэй.", "Take the area of the town as $1$ and add the numbers of people in the two parts."),
             [f"Eq({a}*{S(p)}+{b}*(1-{S(p)}), {c})"])


@PG.kind("modelling", 2, [((19, 10), ("алт", "мөнгө", "gold", "silver", "Мөнгөний"), 3, 4, 14), ((19, 10), ("алт", "мөнгө", "gold", "silver", "Мөнгөний"), 4, 6, 20), ((9, 7), ("зэс", "цагаан тугалга", "copper", "tin", "Цагаан тугалганы"), 5, 3, 16)])
def _(ds, nm, v1, v2, A_):
    V = v1 + v2
    m = ds[0] * v1 + ds[1] * v2
    up = Q(V, A_)
    ans = ds[1] * v2
    gr = lambda v: u(v, "г", "g")
    return P(f"{nm[0].capitalize()}, {nm[1]} хоёрын хайлшаар хийсэн ${m}$ г масстай чимэглэлийг устай савад бүтэн живүүлэв. Сав босоо ханатай, суурийн талбай нь ${A_}$ см² бөгөөд усны түвшин ${dec(up)}$ см-ээр дээшлэв. {nm[0].capitalize()} см³ тутамд ${ds[0]}$ г, {nm[1]} ${ds[1]}$ г гэж авна. {nm[4]} массыг олоорой.",
             f"An ornament of mass ${m}$ g, made of an alloy of {nm[2]} and {nm[3]}, is put completely under the water in a vessel. The vessel has upright walls and a base of ${A_}$ cm², and the water rises by ${dec(up)}$ cm. Take ${ds[0]}$ g per cm³ for {nm[2]} and ${ds[1]}$ g for {nm[3]}. Find the mass of the {nm[3]}.",
             gr(ans), [(gr(m - ans), "other-metal", (f"Энэ нь нөгөө металлын масс.", "That is the mass of the other metal.")), (gr(v2), "volume-not-mass", ("Энэ тоо нь эзэлхүүн. Нягтаар нь үржүүлээрэй.", "That number is a volume. Multiply it by the density.")),
                       (gr(Q(m, 2)), "half-each", ("Хоёр металлыг тэнцүү масстай гэж үзжээ.", "This takes equal masses of the two metals.")), (gr(ds[1] * V), "all-one", ("Чимэглэлийг бүхэлд нь нэг металл гэж үзжээ.", "This takes the whole ornament to be one metal."))],
             (f"Чимэглэлийн эзэлхүүн ${A_} \\cdot {dec(up)} = {V}$ см³. Хоёр металлын эзэлхүүнийг $x$, $y$ гэвэл $x + y = {V}$, ${ds[0]}x + {ds[1]}y = {m}$. ${ds[0]} \\cdot {V} - {m} = {ds[0]*V - m} = {ds[0]-ds[1]}y$ тул $y = {v2}$ см³. Масс нь ${ds[1]} \\cdot {v2} = {ans}$ г.",
              f"The volume of the ornament is ${A_} \\cdot {dec(up)} = {V}$ cm³. If the two metals have volumes $x$ and $y$, then $x + y = {V}$ and ${ds[0]}x + {ds[1]}y = {m}$. ${ds[0]} \\cdot {V} - {m} = {ds[0]*V - m} = {ds[0]-ds[1]}y$, so $y = {v2}$ cm³. Its mass is ${ds[1]} \\cdot {v2} = {ans}$ g."),
             ("Усны түвшний өөрчлөлтөөс эзэлхүүнийг олоод, эзэлхүүн ба массын хоёр тэгшитгэл зохиогоорой.", "Find the volume from the rise of the water, then write one equation for the volumes and one for the masses."),
             [f"Eq({A_}*{S(up)}, {V})", f"Eq({ds[0]}*({V}-{v2})+{ds[1]}*{v2}, {m})"])


@PG.kind("figure", 3, [(5, 2, 10, 2, 5), (2, 3, 6, 2, 3), (16, Q(3, 2), 15, 3, 4)])
def _(p0, q, a0, da, k):
    pop = [p0 * Q(q) ** i for i in range(3)]
    ar = [a0 + da * i for i in range(3)]
    pk, ak = p0 * Q(q) ** k, a0 + da * k
    d = 1000 * pk / ak
    assert d.q == 1 and pk.q == 1
    yr = 10 * k
    pl = 1000 * (p0 + (pop[1] - p0) * k) / ak
    pb = 1000 * pk / Q(ar[2])
    hh = lambda v: u(big(v) if Q(v).q == 1 else rat(v), "хүн/км²", "people/km²")
    tb = lambda a, b, c: table([a, "$0$", "$10$", "$20$"], [[b, *[f"${rat(v)}$" for v in pop]], [c, *[f"${v}$" for v in ar]]])
    return P(f"Хүснэгтэд хотын хүн ам ба нутаг дэвсгэрийг өгөв.{tb('Жил', 'Хүн ам, мянга', 'Талбай, км²')}Хүн ам $10$ жил тутам ижил тоо дахин өсөж, талбай $10$ жил тутам ижил хэмжээгээр нэмэгддэг. Энэ хэвээр үргэлжилбэл ${yr}$ дахь жилд хүн амын нягтшил км² тутамд хэдэн хүн болох вэ?",
             f"The table gives the population and the area of a town.{tb('Year', 'People, thousands', 'Area, km²')}Every $10$ years the population is multiplied by the same number, and every $10$ years the area grows by the same amount. If this goes on, how many people per km² will there be in year ${yr}$?",
             hh(d), [(hh(pl), "linear-people", ("Хүн амыг ижил хэмжээгээр нэмэгддэг гэж тооцжээ. Хүн ам ижил тоо дахин өснө.", "The population was taken to grow by equal amounts. It grows by an equal factor.")),
                     (hh(1000 * p0 * Q(q) ** k / a0), "area-fixed", ("Талбай өөрчлөгдөхгүй гэж үзжээ.", "This keeps the area the same.")),
                     (hh(d / 1000), "thousands", ("Хүн ам мянгаар өгөгдсөнийг мартжээ.", "It was forgotten that the population is in thousands."))],
             (f"${yr}$ дахь жил хүртэл ${k}$ алхам байна. Хүн ам: ${p0} \\cdot {chr(92) + 'left(' + rat(q) + chr(92) + 'right)' if Q(q).q > 1 else rat(q)}^{k} = {rat(pk)}$ мянга. Талбай: ${a0} + {k} \\cdot {da} = {ak}$ км². Нягтшил: ${big(1000*pk)} : {ak} = {big(d)}$ хүн/км².",
              f"There are ${k}$ steps to year ${yr}$. Population: ${p0} \\cdot {chr(92) + 'left(' + rat(q) + chr(92) + 'right)' if Q(q).q > 1 else rat(q)}^{k} = {rat(pk)}$ thousand. Area: ${a0} + {k} \\cdot {da} = {ak}$ km². Density: ${big(1000*pk)} : {ak} = {big(d)}$ people per km²."),
             ("Нэг мөр нь геометр дараалал, нөгөө нь арифметик дараалал.", "One row is a geometric sequence and the other an arithmetic one."),
             [f"Eq(1000*{p0}*{S(q)}**{k}/({a0}+{k}*{da}), {d})"])


@PG.kind("modelling", 2, [(20, 300, 5, 100, 150), (30, 200, 4, 100, 120), (10, 300, 6, 150, 120)])
def _(c0, d0, v, d1, L):
    old, new = Q(c0 * d0, 100), Q(v * d1, 100)
    t = (L - old) / new
    assert t.q == 1 and t > 0
    ho = lambda x: u(x, "цаг", "hours")
    return P(f"Хавтгай дээвэр м² тутамд ${L}$ кг ачаа даана. Дээвэр дээр ${c0}$ см зузаан хуучин цас байгаа, нягт нь ${d0}$ кг/м³. Одоо ${d1}$ кг/м³ нягттай шинэ цас цагт ${v}$ см-ээр нэмэгдэн орж байна. Дээврийг цэвэрлэхгүйгээр цас хамгийн ихдээ хэдэн цаг орж болох вэ?",
             f"A flat roof can carry ${L}$ kg on each m². There are already ${c0}$ cm of old snow on it with density ${d0}$ kg/m³. Fresh snow of density ${d1}$ kg/m³ is now falling at ${v}$ cm an hour. For how many hours at most can it snow before the roof must be cleared?",
             ho(t), [(ho(Q(L) / new), "old-snow-forgotten", ("Хуучин цасны ачааг тооцоогүй байна.", "The load of the old snow was left out.")), (ho(Q(L) / old), "wrong-rate", ("Энэ нь ачааны даацыг хуучин цасны ачаанд хуваасан тоо.", "This divides the limit by the load of the old snow.")),
                     (ho((L - old) / v), "density-forgotten", ("Цасны зузааныг ачаа гэж авчээ. Нягтаар нь үржүүлээрэй.", "The depth of the snow was taken for its load. Multiply by the density.")), (ho((L + old) / new), "added", ("Хуучин цасны ачааг даацаас хасах ёстой.", "The load of the old snow must be subtracted from the limit."))],
             (f"$1$ м² дээрх хуучин цас: ${dec(Q(c0, 100))} \\cdot {d0} = {rat(old)}$ кг. Цаг тутам ${dec(Q(v, 100))} \\cdot {d1} = {dec(new)}$ кг нэмэгдэнэ. ${rat(old)} + {dec(new)}t \\le {L}$ тул $t \\le {rat(t)}$.",
              f"Old snow on $1$ m²: ${dec(Q(c0, 100))} \\cdot {d0} = {rat(old)}$ kg. Every hour adds ${dec(Q(v, 100))} \\cdot {d1} = {dec(new)}$ kg. ${rat(old)} + {dec(new)}t \\le {L}$ gives $t \\le {rat(t)}$."),
             ("$1$ м² дээрх цасны массыг олоорой. Зузаанаа метрээр илэрхийлээрэй.", "Find the mass of the snow on $1$ m². Write its depth in metres."),
             [f"Eq({S(old)}+{S(new)}*{t}, {L})"])


@PG.kind("reverse", 3, [(Q(1, 5), 5), (Q(2, 5), 10), (Q(1, 2), 40)])
def _(m, q):
    ok = lambda a: 6 * a * a * m + q < a ** 3
    a = next(i for i in range(1, 50) if ok(i))
    assert all(ok(i) for i in range(a, 40))
    free = next(i for i in range(1, 50) if 6 * i * i * m < i ** 3)
    one = next(i for i in range(1, 50) if i * i * m + q < i ** 3)
    kg = lambda i: 6 * i * i * m + q
    wr = [(n(a - 1), "off-by-one", (f"${a-1}$ дм үед нийт масс ${dec(kg(a-1))}$ кг, эзэлхүүн ${(a-1)**3}$ дм³ тул живнэ.", f"At ${a-1}$ dm the total mass is ${dec(kg(a-1))}$ kg and the volume ${(a-1)**3}$ dm³, so the box sinks.")),
          (n(a + 1), "not-least", ("Хөвнө, гэхдээ үүнээс бага ирмэгтэй хайрцаг ч хөвнө.", "It floats, but so does a box with a smaller edge."))]
    for v, t, f in ((free, "load-forgotten", ("Ачааны массыг тооцоогүй байна.", "The mass of the load was left out.")), (one, "one-face", ("Зургаан талсын зөвхөн нэгийг тооцжээ.", "Only one of the six faces was counted."))):
        if v not in (a, a - 1, a + 1):
            wr.append((n(v), t, f))
    wr.append((n(a + 2), "not-least", ("Хөвнө, гэхдээ үүнээс бага ирмэгтэй хайрцаг ч хөвнө.", "It floats, but so does a box with a smaller edge.")))
    return P(f"$1$ дм² нь ${dec(m)}$ кг масстай ган хавтангаар $a$ дм ирмэгтэй битүү куб хайрцаг хийж, дотор нь ${q}$ кг ачаа хийнэ. Нийт массыг кг-аар илэрхийлсэн тоо гадна эзэлхүүнийг дм³-ээр илэрхийлсэн тооноос бага бол хайрцаг усанд хөвнө. Хайрцаг хөвөх хамгийн бага бүхэл $a$ хэд вэ?",
             f"A closed cube-shaped box with edge $a$ dm is made of steel sheet; $1$ dm² of the sheet has a mass of ${dec(m)}$ kg. A load of ${q}$ kg is put inside. The box floats on water if its total mass in kg is less than its outer volume in dm³. What is the least whole number $a$ for which it floats?",
             n(a), wr,
             (f"Масс: $6a^2 \\cdot {dec(m)} + {q} = {dec(6*m)}a^2 + {q}$. Нөхцөл: ${dec(6*m)}a^2 + {q} < a^3$. $a = {a-1}$: ${dec(kg(a-1))} > {(a-1)**3}$, живнэ. $a = {a}$: ${dec(kg(a))} < {a**3}$, хөвнө. Иймд $a = {a}$.",
              f"The mass is $6a^2 \\cdot {dec(m)} + {q} = {dec(6*m)}a^2 + {q}$. The condition is ${dec(6*m)}a^2 + {q} < a^3$. For $a = {a-1}$: ${dec(kg(a-1))} > {(a-1)**3}$, it sinks. For $a = {a}$: ${dec(kg(a))} < {a**3}$, it floats. So $a = {a}$."),
             ("Гадаргуу $a^2$ шиг, эзэлхүүн $a^3$ шиг өснө. Тэнцэтгэл биш зохиогоод бүхэл тоогоор шалгаарай.", "The surface grows like $a^2$ and the volume like $a^3$. Write an inequality and test whole numbers."),
             [f"{S(kg(a))} < {a**3}", *[f"{S(kg(i))} >= {i**3}" for i in range(1, a)]])


# ---------------------------------------------------------------- H
PH = Part("H", 3, ("Зохион бүтээх ба нарийвчлал", "Design and precision"),
          ("Нөхцөлийг эхлээд томьёогоор бичиж, дараа нь хамгийн сайн хувилбар эсвэл алдааны хэмжээг олоорой.", "Write the condition as a formula first, then find the best design or the size of the error."),
          ("Нөхцөл, өртөг, хэмжилтийн алдааг тооцож бодит эд зүйл зохион бүтээх.", "Design real objects with conditions, costs and measuring errors."),
          ("$1$ м³ $= 1000$ л, $1000$ см³ $= 1$ л. Хариуг бодит байдалтай тулгаж шалгаарай.", "$1$ m³ $= 1000$ L, $1000$ cm³ $= 1$ L. Check the answer against the real situation."))


@PH.kind("compare", 1, [(1, Q(5, 2)), (2, 1), (Q(3, 2), 2)])
def _(r, h):
    ans = 1000 * Q(14, 100) * Q(r) ** 2 * h
    assert ans.q == 1
    l_ = lambda v: u(big(v) if Q(v).q == 1 else dec(v), "л", "L")
    c = Q(r) ** 2 * h
    return P(f"Цилиндр хэлбэртэй усан сангийн дотор радиус ${dec(r)}$ м, гүн ${dec(h)}$ м. Инженер багтаамжийг $\\pi \\approx 3.14$ гэж, шавь нь $\\pi \\approx 3$ гэж тооцжээ. Шавийн хариу инженерийнхээс хэдэн литрээр бага вэ?",
             f"A cylindrical water tank has an inner radius of ${dec(r)}$ m and is ${dec(h)}$ m deep. An engineer works out its capacity with $\\pi \\approx 3.14$ and an apprentice with $\\pi \\approx 3$. How many litres less does the apprentice get?",
             l_(ans), [(l_(ans / 10), "litre-slip", ("$1$ м³ нь $1000$ литр. Арав дахин бага гарчээ.", "$1$ m³ is $1000$ litres. This is ten times too small.")), (l_(3000 * c), "halfway", ("Энэ нь шавийн олсон багтаамж. Ялгаврыг асуусан.", "That is the capacity found by the apprentice. The question asks for the difference.")),
                       (l_(1000 * Q(14, 100) * 2 * Q(r) * h), "radius-doubled", ("Радиусыг квадрат зэрэгт дэвшүүлэхийн оронд хоёроор үржүүлжээ.", "The radius was doubled instead of squared.")), (l_(140), "volume-forgotten", ("Зөвхөн $\\pi$-ийн алдааг литр болгожээ. Энэ алдаа $r^2h$ дахин өснө.", "Only the error in $\\pi$ was changed into litres. It is multiplied by $r^2h$.")), (l_(3140 * c), "halfway", ("Энэ нь инженерийн олсон багтаамж. Ялгаврыг асуусан.", "That is the capacity found by the engineer. The question asks for the difference."))],
             (f"$V = \\pi r^2 h$ тул ялгавар нь $(3.14 - 3) \\cdot {dec(r)}^2 \\cdot {dec(h)} = 0.14 \\cdot {dec(c)} = {dec(ans/1000)}$ м³ $= {ans}$ л. $0.14$ алдаа бага санагдавч ийм их ус дутуу тооцогдоно.",
              f"Since $V = \\pi r^2 h$, the difference is $(3.14 - 3) \\cdot {dec(r)}^2 \\cdot {dec(h)} = 0.14 \\cdot {dec(c)} = {dec(ans/1000)}$ m³ $= {ans}$ L. An error of $0.14$ looks small, but this much water is missed."),
             ("Хоёр багтаамжийг тусад нь олох шаардлагагүй. $r^2h$-ийг хаалтны гадна гаргаарай.", "There is no need for both capacities. Take $r^2h$ out as a common factor."),
             [f"Eq(1000*(Rational(314,100)-3)*{S(r)}**2*{S(h)}, {ans})"])


@PH.kind("multi-step", 2, [(10, Q(1, 2), 12), (6, Q(1, 2), 10), (20, 1, 15)])
def _(r, e, h):
    d = 4 * r * Q(e) * h
    assert d.q == 1
    return P(f"Цилиндр савны өндөр яг ${h}$ см. Суурийн радиусыг хэмжээд ${r} \\pm {dec(e)}$ см гэж тэмдэглэв, өөрөөр хэлбэл жинхэнэ радиус ${dec(r - Q(e))}$ см-ээс ${dec(r + Q(e))}$ см-ийн хооронд байна. Эзэлхүүний хамгийн их ба хамгийн бага боломжит утгын ялгаврыг олоорой.",
             f"A cylindrical vessel is exactly ${h}$ cm high. The radius of its base was measured as ${r} \\pm {dec(e)}$ cm, which means that the true radius is between ${dec(r - Q(e))}$ cm and ${dec(r + Q(e))}$ cm. Find the difference between the greatest and the least possible volume.",
             cm3(pi_(d)), [(cm3(pi_(4 * Q(e) ** 2 * h)), "difference-squared", ("Радиусуудын ялгаврыг квадрат зэрэгт дэвшүүлжээ. Квадратуудын ялгавар хэрэгтэй.", "The difference of the radii was squared. The difference of the squares is needed.")),
                           (cm3(pi_(d / 2)), "one-side", ("Радиусын ялгаврыг хоёр дахин бага авчээ.", "The difference of the radii was taken half as large as it is.")), (cm3(pi_(Q(r * r * h))), "exact-radius", (f"Энэ нь радиус яг ${r}$ см үеийн эзэлхүүн.", f"That is the volume for a radius of exactly ${r}$ cm."))],
             (f"$\\pi \\cdot {h}({dec(r + Q(e))}^2 - {dec(r - Q(e))}^2)$. Квадратуудын ялгаврын томьёогоор ${dec(r + Q(e))}^2 - {dec(r - Q(e))}^2 = {dec(2*Q(e))} \\cdot {2*r} = {rat(4*r*Q(e))}$. Ялгавар нь ${h} \\cdot {rat(4*r*Q(e))}\\pi = {pi_(d)}$ см³.",
              f"$\\pi \\cdot {h}({dec(r + Q(e))}^2 - {dec(r - Q(e))}^2)$. By the difference of squares ${dec(r + Q(e))}^2 - {dec(r - Q(e))}^2 = {dec(2*Q(e))} \\cdot {2*r} = {rat(4*r*Q(e))}$. The difference is ${h} \\cdot {rat(4*r*Q(e))}\\pi = {pi_(d)}$ cm³."),
             ("Хоёр захын эзэлхүүний ялгаварт $\\pi h$ ерөнхий үржигдэхүүн бий. Дараа нь квадратуудын ялгавар үлдэнэ.", "In the difference of the two extreme volumes $\\pi h$ is a common factor. A difference of squares is left."),
             [f"Eq({h}*({S(r + Q(e))}**2-{S(r - Q(e))}**2), {S(d)})"])


@PH.kind("figure", 2, [(24, 5), (36, 4), (48, 5)])
def _(w, L):
    a, b = w // 3, w // 2
    s1, s2 = a * a, Q(b * b, 2)
    d = (s2 - s1) * L * 100 / 1000
    l_ = lambda v: u(dec(v) if Q(v).q in (1, 2, 4, 5, 10, 20, 25) else rat(v), "л", "L")
    c = b / 2 ** .5
    x0 = a + 8
    pts = {"a": (0, a), "b": (0, 0), "c": (a, 0), "e": (a, a), "p": (x0, c), "q": (x0 + c, 0), "r": (x0 + 2 * c, c), "K": (a / 2, -2.6), "M": (x0 + c, -2.6)}
    o = [seg("a", "b", ticks=1), seg("b", "c", ticks=1), seg("c", "e", ticks=1), seg("p", "q", ticks=2), seg("q", "r", ticks=2), ang("b", "a", "c", right=True), ang("c", "b", "e", right=True), ang("q", "p", "r", right=True), note("K", "K"), note("M", "M")]
    return P(f"${w}$ см өргөн, ${L}$ м урт хоёр ижил төмөр хавтангаар ус зайлуулах суваг хийнэ. Зурагт хөндлөн огтлолуудыг үзүүлэв: $K$ сувагт хавтанг гурван тэнцүү хэсэгт, $M$ сувагт хоёр тэнцүү хэсэгт хуваан тэгш өнцгөөр нугалсан. Хоёр үзүүрийг нь таглаж, хэвтээ байрлуулаад усаар дүүргэвэл $M$ суваг $K$ сувгаас хэдэн литр илүү багтаах вэ?",
             f"Two gutters are made from two equal metal strips ${w}$ cm wide and ${L}$ m long. The figure shows the cross-sections: the strip is bent at right angles into three equal parts for $K$ and into two equal parts for $M$. Both ends are closed, and the gutters are laid level and filled with water. How many litres more does $M$ hold than $K$?",
             l_(d), [(l_(d / 10), "length-unit", ("Уртыг сантиметр болгохдоо $1$ м-ийг $10$ см гэж авчээ.", "In changing the length into centimetres, $1$ m was taken as $10$ cm.")), (l_((2 * s2 - s1) * Q(L, 10)), "triangle-not-halved", ("$M$-ийн огтлол нь гурвалжин. Талбайг хагаслаагүй байна.", "The cross-section of $M$ is a triangle. Its area was not halved.")),
                     (l_(s2 * Q(L, 10)), "halfway", ("Энэ нь $M$ сувгийн багтаамж. Ялгаврыг асуусан.", "That is what $M$ holds. The question asks for the difference."))],
             (f"$K$: ${a} \\times {a}$ квадрат, ${s1}$ см². $M$: катет нь ${b}$ см байх тэгш өнцөгт гурвалжин, ${b}^2 : 2 = {rat(s2)}$ см². Ялгавар ${rat(s2 - s1)}$ см². Урт нь ${100*L}$ см тул ${rat(s2 - s1)} \\cdot {100*L} = {big((s2 - s1)*100*L)}$ см³ $= {dec(d)}$ л.",
              f"$K$ is a square ${a} \\times {a}$, ${s1}$ cm². $M$ is a right triangle with legs ${b}$ cm, ${b}^2 : 2 = {rat(s2)}$ cm². The difference is ${rat(s2 - s1)}$ cm². The length is ${100*L}$ cm, so ${rat(s2 - s1)} \\cdot {100*L} = {big((s2 - s1)*100*L)}$ cm³ $= {dec(d)}$ L."),
             ("Дүүрэн үеийн усны хөндлөн огтлолын талбайг хоёуланд нь олоорой.", "Find the area of the cross-section of the water in each full gutter."),
             [f"Eq((Rational({w}**2,8)-Rational({w}**2,9))*{100*L}/1000, {S(d)})"], fig=geo_fig(pts, o, height=130))


@PH.kind("modelling", 3, [(48, 1), (56, 0), (84, 0)])
def _(W_, lid):
    # 8x + 4h = W_
    h0 = Q(W_, 4)
    x = sp.Symbol("x")
    k = 2 if lid else 1
    s = sp.expand(k * x * x + 4 * x * (h0 - 2 * x))
    A_, B_ = 8 - k, W_
    xv = Q(B_, 2 * A_)
    M = s.subs(x, xv)
    h = h0 - 2 * xv
    assert xv.q == 1 and h > 0 and sp.expand(s - (-A_ * x ** 2 + B_ * x)) == 0
    dm = lambda v: u(v, "дм²", "dm²")
    c1 = ("бүх зургаан талсыг", "all six faces") if lid else ("дээд талсаас бусад таван талсыг", "the five faces other than the top")
    sf = f"{'2' if lid else ''}x^2 + 4x({rat(h0)} - 2x)"
    return P(f"${W_}$ дм утсаар квадрат суурьтай тэгш өнцөгт параллелепипедийн бүх $12$ ирмэгийг хийж, утсыг үлдээлгүй хэрэглэв. Дараа нь {c1[0]} даавуугаар бүрнэ. Даавууны талбайн хамгийн их утгыг олоорой.",
             f"All $12$ edges of a box with a square base are made from ${W_}$ dm of wire, with no wire left over. Then {c1[1]} are covered with cloth. Find the greatest possible area of the cloth.",
             dm(M), [(dm(s.subs(x, xv + 1)), "not-vertex", (f"Энэ нь суурийн тал ${rat(xv+1)}$ дм үеийн талбай. Үүнээс илүү том байж болно.", f"That is the area for a base side of ${rat(xv+1)}$ dm. It can be larger.")),
                     (dm(M - xv ** 2 if lid else M + xv ** 2), "wrong-faces", ("Квадрат суурийн нэгийг нь л тооцжээ. Дээд, доод хоёуланг бүрнэ.", "Only one of the two square faces was counted. Both the top and the bottom are covered.") if lid else ("Дээд талсыг ч тооцжээ. Түүнийг бүрэхгүй.", "The top was counted as well, but it is not covered.")),
                     (dm(M - k * xv ** 2), "sides-only", ("Зөвхөн хажуугийн дөрвөн талсыг тооцжээ.", "Only the four side faces were counted."))],
             (f"Суурийн тал $x$, өндөр $h$ бол $8x + 4h = {W_}$, $h = {rat(h0)} - 2x$. Даавуу: $S = {sf} = {B_}x - {A_}x^2$. $S = 0$ байх $x$-ийн утгууд $0$ ба ${rat(Q(B_, A_))}$, орой нь $x = {rat(xv)}$. $S = {B_} \\cdot {rat(xv)} - {A_} \\cdot {rat(xv)}^2 = {M}$ дм².",
              f"With base side $x$ and height $h$, $8x + 4h = {W_}$, so $h = {rat(h0)} - 2x$. The cloth is $S = {sf} = {B_}x - {A_}x^2$. The zeros of this parabola are $0$ and ${rat(Q(B_, A_))}$, so the vertex is at $x = {rat(xv)}$. $S = {B_} \\cdot {rat(xv)} - {A_} \\cdot {rat(xv)}^2 = {M}$ dm²."),
             ("Өндрийг суурийн тал $x$-ээр илэрхийлээд $S$-ийг квадрат функц болгоорой.", "Write the height with the base side $x$, so that $S$ becomes a quadratic function."),
             [f"Eq(8*{xv}+4*{h}, {W_})", f"Eq({k}*{xv}**2+4*{xv}*{h}, {M})", *[f"{s.subs(x, Q(i, 2))} <= {M}" for i in range(1, int(h0))]])


@PH.kind("multi-step", 3, [(1000, 2000, 2, 3), (800, 1500, 2, 3), (500, 700, 2, 4)])
def _(g, m, k2, k3):
    c = lambda k: g * k * k + m * k ** 3
    p1, p2, p3 = c(1), c(k2), c(k3)
    hs = [5 * k for k in (1, k2, k3)]
    t = lambda v: f"${big(v)}$"
    return P(f"Төстэй хэлбэртэй шилэн савтай зөгийн балны үнэ шилний үнэ ба балны үнээс бүрдэнэ. Шилний зузаан ижил тул шилний үнэ гадаргуутай, балны үнэ эзэлхүүнтэй пропорционал. ${hs[0]}$ см өндөр савтай бал ${big(p1)}$ ₮, ${hs[1]}$ см өндөр савтай бал ${big(p2)}$ ₮. ${hs[2]}$ см өндөр савтай бал хэдэн төгрөг вэ?",
             f"Honey is sold in glass jars of similar shape. The price is made up of the price of the glass and that of the honey. The glass has the same thickness, so its price is proportional to the surface, and the price of the honey is proportional to the volume. A jar ${hs[0]}$ cm high costs ${big(p1)}$ ₮ and one ${hs[1]}$ cm high costs ${big(p2)}$ ₮. How many tugriks does a jar ${hs[2]}$ cm high cost?",
             t(p3), [(t(p1 * k3 ** 3), "all-cube", ("Бүх үнийг эзэлхүүн шиг өсгөжээ. Шил нь талбай шиг өснө.", "The whole price was scaled like a volume. The glass grows like an area.")), (t(p1 * k3 ** 2), "all-square", ("Бүх үнийг талбай шиг өсгөжээ. Бал нь эзэлхүүн шиг өснө.", "The whole price was scaled like an area. The honey grows like a volume.")),
                     (t(p1 + (p2 - p1) * (k3 - 1)), "linear", ("Үнийг өндрөөр жигд өсдөг гэж үзжээ.", "This takes the price to grow evenly with the height."))],
             (f"Хамгийн жижиг савны шилийг $a$, балыг $b$ төгрөг гэе. $a + b = {big(p1)}$, $2^2a + 2^3b = {big(p2)}$. Хоёр дахийг $4$-т хуваавал $a + 2b = {big(p2 // 4)}$, эндээс $b = {big(m)}$, $a = {big(g)}$. ${hs[2]}$ см нь ${k3}$ дахин өндөр тул ${k3**2} \\cdot {big(g)} + {k3**3} \\cdot {big(m)} = {big(p3)}$ ₮.",
              f"Let the glass of the smallest jar cost $a$ and its honey $b$ tugriks. $a + b = {big(p1)}$ and $2^2a + 2^3b = {big(p2)}$. Dividing the second by $4$, $a + 2b = {big(p2 // 4)}$, so $b = {big(m)}$ and $a = {big(g)}$. ${hs[2]}$ cm is ${k3}$ times as high, so ${k3**2} \\cdot {big(g)} + {k3**3} \\cdot {big(m)} = {big(p3)}$ ₮."),
             ("Өндөр $2$ дахин өсөхөд шилний үнэ, балны үнэ тус бүр хэд дахин өсөх вэ? Систем зохиогоорой.", "When the height doubles, how many times does the price of the glass grow, and that of the honey? Write a system."),
             [f"Eq({g}+{m}, {p1})", f"Eq(4*{g}+8*{m}, {p2})", f"Eq({k3**2}*{g}+{k3**3}*{m}, {p3})"])


@PH.kind("figure", 3, [(10, 80, 80), (8, 80, 100), (6, 60, 90)])
def _(d, w, L):
    per = w // d
    r1 = L // d
    s3 = Q(173, 100)
    k = int((L - d) / (d * s3 / 2))
    kk = 1
    while d + (kk + 0) * d * math.sqrt(3) / 2 <= L:
        kk += 1
    rows = kk
    assert rows == k + 1 and d + (rows - 1) * d * math.sqrt(3) / 2 <= L < d + rows * d * math.sqrt(3) / 2
    n2 = (rows + 1) // 2 * per + rows // 2 * (per - 1)
    n1 = per * r1
    ans = n2 - n1
    assert ans > 0
    st = d * s3 / 2
    pts, o = {"a": (0, 0), "b": (w, 0), "c": (w, 3.4 * d), "e": (0, 3.4 * d)}, [seg("e", "a"), seg("a", "b"), seg("b", "c")]
    for i in range(3):
        for j in range(per - i % 2):
            pts[f"o{i}_{j}"] = (d / 2 + j * d + (d / 2 if i % 2 else 0), d / 2 + i * d * math.sqrt(3) / 2)
            o.append(circle(f"o{i}_{j}", d / 2))
    pc = lambda v: n(v)
    return P(f"${d}$ см диаметртэй лаазнуудыг ${w} \\times {L}$ см суурьтай хайрцагт нэг давхар босоо тавина. Эгнээнүүдийг эгцлэн тавибал эгнээ бүрд ${per}$ лааз байх ${r1}$ эгнээ багтана. Зурагт үзүүлсэн шиг зөрүүлж тавибал ${per}$ ба ${per - 1}$ лаазтай эгнээ ээлжилнэ. (Зурагт эхний гурван эгнээг дээрээс нь харуулав.) Зөрүүлж тавихад хэдэн лааз илүү багтах вэ? $\\sqrt{{3}} \\approx 1.73$ гэж аваарай.",
             f"Cans with diameter ${d}$ cm stand in one layer in a box whose base measures ${w} \\times {L}$ cm. In straight rows ${r1}$ rows of ${per}$ cans fit. In shifted rows, as in the figure, rows of ${per}$ and ${per - 1}$ cans take turns. (The figure shows the first three rows from above.) How many more cans fit with shifted rows? Take $\\sqrt{{3}} \\approx 1.73$.",
             pc(ans), [(pc(rows * per - n1), "all-full", (f"Зөрүүлсэн эгнээ бүрд ${per}$ лааз багтахгүй. Хоёр дахь эгнээ бүр нэгээр цөөн.", f"Not every shifted row has ${per}$ cans. Every second one has one fewer.")),
                       (pc(n2), "halfway", ("Энэ нь зөрүүлж тавьсан бүх лаазны тоо.", "That is the number of all the cans in shifted rows.")), (pc(rows - r1), "rows-only", ("Энэ нь илүү багтах эгнээний тоо.", "That is the number of extra rows.")), (pc(ans + per), "off-by-one")],
             (f"Гурван лаазны төв ${d}$ см талтай зөв гурвалжин үүсгэх тул зэргэлдээ эгнээний төвүүдийн хоорондох зай ${d // 2}\\sqrt{{3}} \\approx {dec(st)}$ см. $n$ эгнээ ${d} + {dec(st)}(n - 1) \\le {L}$ үед багтана. ${dec(st)} \\cdot {rows - 1} = {dec(st*(rows-1))}$, ${dec(st)} \\cdot {rows} = {dec(st*rows)}$ ба ${L} - {d} = {L - d}$ тул $n = {rows}$. Нийт ${(rows + 1)//2} \\cdot {per} + {rows//2} \\cdot {per - 1} = {n2}$ лааз. Эгц эгнээнд ${r1} \\cdot {per} = {n1}$. Ялгавар нь ${ans}$.",
              f"The centres of three cans make an equilateral triangle with side ${d}$ cm, so neighbouring rows are ${d // 2}\\sqrt{{3}} \\approx {dec(st)}$ cm apart. $n$ rows fit if ${d} + {dec(st)}(n - 1) \\le {L}$. Since ${dec(st)} \\cdot {rows - 1} = {dec(st*(rows-1))}$, ${dec(st)} \\cdot {rows} = {dec(st*rows)}$ and ${L} - {d} = {L - d}$, $n = {rows}$. In all ${(rows + 1)//2} \\cdot {per} + {rows//2} \\cdot {per - 1} = {n2}$ cans. Straight rows hold ${r1} \\cdot {per} = {n1}$. The difference is ${ans}$."),
             ("Шүргэлцсэн гурван лаазны төвүүд ямар гурвалжин үүсгэх вэ? Түүний өндөр нь хоёр эгнээний хоорондох зай.", "What triangle do the centres of three touching cans make? Its height is the distance between two rows."),
             [f"{d}+{rows - 1}*{d}*sqrt(3)/2 <= {L}", f"{d}+{rows}*{d}*sqrt(3)/2 > {L}", f"Eq({(rows + 1)//2}*{per}+{rows//2}*{per - 1}-{n1}, {ans})"], fig=geo_fig(pts, o, height=150))


# ---------------------------------------------------------------- Challenge
PX = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Хэд хэдэн санааг нийлүүлээрэй.", "Put several ideas together."),
          ("Огтлол, тэгшитгэл, тоон чанарыг хослуулж шинэ бодлого бодох.", "Join sections, equations and properties of numbers in new problems."),
          ("Эхлээд хялбар тохиолдолд шалгаад, дараа нь ерөнхий харьцааг бичээрэй.", "Test an easy case first and then write the general relation."))


@PX.kind("reverse", 4, [(1,), (2,), (3,)])
def _(k):
    """V in cm³ = k S in cm² for a cylinder with whole r and h: rh = c(r + h), c = 2k."""
    c = 2 * k
    sol = [(r, h) for r in range(1, 400) for h in range(1, 400) if r * h == c * (r + h)]
    H = max(h for _, h in sol)
    r0 = next(r for r, h in sol if h == H)
    wr = [(n(c * c), "factor-not-shifted", (f"Энэ нь $h - {c}$ илэрхийллийн хамгийн их утга. $h$-ийг олоорой.", f"That is the greatest value of $h - {c}$. Find $h$.")),
          (n(r0), "radius", ("Энэ нь хамгийн өндөр цилиндрийн радиус.", "That is the radius of the tallest cylinder.")),
          (n(k * k + k), "factor-two", ("Бүтэн гадаргуу $2\\pi r(r + h)$. $2$-ыг мартжээ.", "The total surface is $2\\pi r(r + h)$. The $2$ was forgotten."))]
    rel = ("тоо бүтэн гадаргуугийн талбайг см²-ээр илэрхийлсэн тоотой тэнцүү", "is, as a number, equal to its total surface area in cm²") if k == 1 else (f"тоо бүтэн гадаргуугийн талбайг см²-ээр илэрхийлсэн тооноос ${k}$ дахин их", f"is, as a number, ${k}$ times its total surface area in cm²")
    return P(f"Цилиндрийн радиус ба өндөр сантиметрээр илэрхийлсэн натурал тоо. Эзэлхүүнийг см³-ээр илэрхийлсэн {rel[0]}. Өндөр нь хамгийн ихдээ хэдэн сантиметр байж болох вэ?",
             f"The radius and the height of a cylinder are natural numbers of centimetres. Its volume in cm³ {rel[1]}. What is the greatest possible height, in centimetres?",
             n(H), wr,
             (f"$\\pi r^2h = {'' if k == 1 else f'{k} ' + chr(92) + 'cdot '}2\\pi r(r + h)$ тул $rh = {c}(r + h)$, өөрөөр хэлбэл $(r - {c})(h - {c}) = {c*c}$. Хаалт бүр эерэг байх ёстой. $h$ хамгийн их байхын тулд $r - {c} = 1$, $h - {c} = {c*c}$. Иймд $r = {r0}$, $h = {H}$.",
              f"$\\pi r^2h = {'' if k == 1 else f'{k} ' + chr(92) + 'cdot '}2\\pi r(r + h)$, so $rh = {c}(r + h)$, that is, $(r - {c})(h - {c}) = {c*c}$. Both brackets must be positive. For the greatest $h$ take $r - {c} = 1$ and $h - {c} = {c*c}$. So $r = {r0}$ and $h = {H}$."),
             (f"$\\pi r$-ийг хураагаад тэгшитгэлийг хоёр хаалтын үржвэр болгоорой.", "Cancel $\\pi r$ and turn the equation into a product of two brackets."),
             [f"Eq({r0}**2*{H}, {S(k)}*2*{r0}*({r0}+{H}))", f"Eq(({r0}-{c})*({H}-{c}), {c*c})"])


@PX.kind("multi-step", 4, [(Q(2, 3),), (Q(1, 2),), (Q(3, 4),)])
def _(t):
    s = (1 - Q(t)) ** 2  # section of the cone at t of the height, as part of B
    b = Q(2, 3) / (1 - s)
    a = 1 - b
    assert a + b == 1 and a + b * s == Q(1, 3)
    pr = lambda x, y: f"$\\left({rat(x)},\\ {rat(y)}\\right)$"
    s2 = 1 - Q(t)
    b2 = Q(2, 3) / (1 - s2)
    b3 = Q(1, 3) / (1 - s)
    return P(f"$B$ нь биетийн суурийн талбай, $h$ нь өндөр, $M$ нь суурийн хавтгайгаас ${rat(t)}h$ өндөрт авсан хэвтээ огтлолын талбай. $V = h(aB + bM)$ томьёо бүх цилиндр ба бүх конусын эзэлхүүнийг зөв өгдөг. Конус суурь дээрээ байна. $(a,\\ b)$ хосыг олоорой.",
             f"For a solid $B$ is the area of the base, $h$ the height, and $M$ the area of the horizontal section at height ${rat(t)}h$ above the base. The formula $V = h(aB + bM)$ gives the right volume for every cylinder and for every cone standing on its base. Find the pair $(a,\\ b)$.",
             pr(a, b), [(pr(1 - b2, b2), "section-not-squared", ("Огтлолын талбайг оройгоос хэмжсэн зайтай пропорционал гэж авчээ. Талбай квадратаар өөрчлөгдөнө.", "The section was taken proportional to the distance from the tip. An area changes with the square.")),
                        (pr(b, a), "swapped", ("Хосын хоёр тоог сольж бичжээ.", "The two numbers of the pair changed places.")),
                        (pr(1 - b3, b3), "wrong-equation", ("Цилиндрийн нөхцөл биелсэн ч конусынх биелэхгүй. $1 - \\frac{1}{3}$-ийг дахин тооцоорой.", "The condition for a cylinder holds, but the one for a cone does not. Work out $1 - \\frac{1}{3}$ again.")), (pr(Q(1, 3), Q(2, 3)), "guess", ("Конусаар шалгаарай. Томьёо $\\frac{1}{3}Bh$ өгөх ёстой.", "Test it on a cone. The formula must give $\\frac{1}{3}Bh$."))],
             (f"Цилиндрт $M = B$, $V = Bh$ тул $a + b = 1$. Конусын огтлол оройгоос өндрийн ${rat(1 - Q(t))}$ зайд байгаа тул $M = {rat(s)}B$, $V = \\frac{{1}}{{3}}Bh$. Эндээс $a + {rat(s)}b = \\frac{{1}}{{3}}$. Эхнийхээс хасвал ${rat(1 - s)}b = \\frac{{2}}{{3}}$, $b = {rat(b)}$, $a = {rat(a)}$.",
              f"For a cylinder $M = B$ and $V = Bh$, so $a + b = 1$. In a cone the section is ${rat(1 - Q(t))}$ of the height from the tip, so $M = {rat(s)}B$ and $V = \\frac{{1}}{{3}}Bh$. This gives $a + {rat(s)}b = \\frac{{1}}{{3}}$. Subtracting, ${rat(1 - s)}b = \\frac{{2}}{{3}}$, so $b = {rat(b)}$ and $a = {rat(a)}$."),
             ("Томьёонд эхлээд цилиндрийг, дараа нь конусыг орлуулаарай. Хоёр үл мэдэгдэгчтэй систем гарна.", "Put a cylinder into the formula and then a cone. You get a system with two unknowns."),
             [f"Eq({S(a)}+{S(b)}, 1)", f"Eq({S(a)}+{S(b)}*{S(s)}, Rational(1,3))"])


@PX.kind("figure", 4, [(1, 4), (Q(1, 2), 6), (Q(1, 4), 3)])
def _(c, h):
    """y = c x^2 turned about the y axis up to height h: section area pi*y/c."""
    k = 1 / Q(c)
    V = k * h * h / 2
    f = lambda t: float(c) * t * t
    xm = math.sqrt(h / float(c))
    ex = "x^2" if c == 1 else f"{rat(c)}x^2"
    reg = [(-xm + 2 * xm * i / 60, f(-xm + 2 * xm * i / 60)) for i in range(61)]
    return P(f"Зурагт $y = {ex}$ параболоор доороосоо, $y = {h}$ шулуунаар дээрээсээ хүрээлэгдсэн мужийг үзүүлэв. Энэ мужийг $y$ тэнхлэгийг тойруулан эргүүлэхэд аяга хэлбэртэй биет үүснэ. $y$ өндөрт авсан огтлолын талбай $y$-ээс хэрхэн хамаарахыг олж, биетийн эзэлхүүнийг $\\pi$-ээр илэрхийлээрэй.",
             f"The figure shows the region bounded below by the parabola $y = {ex}$ and above by the line $y = {h}$. Turned about the $y$-axis, it makes a solid shaped like the inside of a bowl. Find how the area of the section at height $y$ depends on $y$, and give the volume of the solid in terms of $\\pi$.",
             np_(V), [(np_(2 * V), "cylinder", ("Энэ нь биетийг багтаасан цилиндрийн эзэлхүүн.", "That is the volume of the cylinder around the solid.")), (np_(Q(2 * V, 3)), "cone", ("Конус шиг гуравны нэгийг авчээ. Энд радиус биш, талбай нь өндрөөр жигд өснө.", "A third was taken, as for a cone. Here it is the area, not the radius, that grows evenly with the height.")),
                      (np_(Q(4 * V, 3)), "ball", ("Хагас бөмбөрцөг шиг гуравны хоёрыг авчээ. Огтлолын талбайн томьёо өөр.", "Two thirds were taken, as for a hemisphere. The area of the section follows another rule."))],
             (f"Өндөр $y$ үед огтлолын радиус $x$ бол $x^2 = {'' if k == 1 else rat(k)}y$ тул талбай нь $S = {'' if k == 1 else rat(k)}\\pi y$. Энэ нь $0$-ээс ${pi_(k*h)}$ хүртэл жигд өснө. Үүнийг $1$ гүнтэй призмтэй жишье. Призмийн урд талс нь ${h}$ ба ${pi_(k*h)}$ катеттай тэгш өнцөгт гурвалжин, огтлол нь мөн ингэж өөрчлөгдөнө. Кавальерийн зарчмаар $V = \\frac{{1}}{{2}} \\cdot {h} \\cdot {pi_(k*h)} = {pi_(V)}$.",
              f"If the section at height $y$ has radius $x$, then $x^2 = {'' if k == 1 else rat(k)}y$, so its area is $S = {'' if k == 1 else rat(k)}\\pi y$. It grows evenly from $0$ to ${pi_(k*h)}$. Compare with a prism of depth $1$ whose front face is a right triangle with legs ${h}$ and ${pi_(k*h)}$: its sections change in the same way. By Cavalieri's principle $V = \\frac{{1}}{{2}} \\cdot {h} \\cdot {pi_(k*h)} = {pi_(V)}$."),
             ("Огтлолын талбайд радиусын квадрат ордог. Параболын тэгшитгэл яг түүнийг өгнө.", "The area of a section needs the square of the radius. The equation of the parabola gives exactly that."),
             [f"Eq(integrate(y/{S(c)},(y,0,{h})), {S(V)})"], fig=plane(x=(-5, 5), y=(-1, 7), regions=[reg], paths=[reg, [reg[0], reg[-1]]]))


@PX.kind("explain", 4, [(5, 9, "3"), (7, 16, "4"), (6, 5, "\\sqrt{5}")])
def _(R, p2, p):
    s = 3 * R * R - p2
    return P(f"Бөмбөрцгийн радиус ${R}$, төв нь $O$. Бөмбөрцгийн доторх $P$ цэгийн хувьд $OP = {p}$. $P$ цэгийг дайруулан бие биедээ перпендикуляр гурван хавтгай татав. Бөмбөрцгийн гурван огтлолын талбайн нийлбэрийг $\\pi$-ээр илэрхийлээрэй.",
             f"A ball has radius ${R}$ and centre $O$. The point $P$ is inside the ball and $OP = {p}$. Three planes, each perpendicular to the other two, are drawn through $P$. Find the sum of the areas of the three sections of the ball in terms of $\\pi$.",
             np_(s), [(np_(3 * R * R), "through-centre", ("Гурван хавтгайг бүгдийг нь төвийг дайрсан гэж үзжээ.", "This takes all three planes to pass through the centre.")),
                      (np_(3 * (R * R - p2)), "same-distance", ("Хавтгай бүрийг төвөөс $OP$ зайд гэж үзжээ. Энэ боломжгүй: зайнуудын квадратын нийлбэр $OP^2$ байна.", "This puts each plane at distance $OP$ from the centre. That cannot be: the squares of the distances add up to $OP^2$.")),
                      (np_(3 * R * R + p2), "sign", ("Зайн квадратыг хасах ёстой.", "The squares of the distances must be subtracted."))],
             (f"$O$-оос хавтгайнууд хүртэлх зайг $a$, $b$, $c$ гэе. Эдгээр нь $OP$ диагональтай тэгш өнцөгт параллелепипедийн ирмэгүүд тул $a^2 + b^2 + c^2 = OP^2 = {p2}$. Огтлолуудын радиусын квадрат ${R*R} - a^2$, ${R*R} - b^2$, ${R*R} - c^2$. Нийлбэр нь $\\pi(3 \\cdot {R*R} - {p2}) = {pi_(s)}$. Хавтгайнууд хэрхэн эргэсэн нь хамаагүй.",
              f"Let $a$, $b$, $c$ be the distances from $O$ to the planes. They are the edges of a rectangular box with diagonal $OP$, so $a^2 + b^2 + c^2 = OP^2 = {p2}$. The squares of the radii of the sections are ${R*R} - a^2$, ${R*R} - b^2$, ${R*R} - c^2$. The sum is $\\pi(3 \\cdot {R*R} - {p2}) = {pi_(s)}$. It does not matter how the planes are turned."),
             ("Төвөөс гурван хавтгай хүртэлх зай ба $OP$-ийн хоорондын хамаарлыг тэгш өнцөгт параллелепипедээр олоорой.", "Use a rectangular box to join the distances from the centre to the three planes with $OP$."),
             [f"Eq(expand(3*{R}**2-({p2}*Rational(4,9)+{p2}*Rational(4,9)+{p2}*Rational(1,9))), {s})", f"{p2} < {R*R}"])


@PX.kind("multi-step", 4, [(3, "4", "4", 144, 0), (6, "2", "2", 576, 1), (2, "\\frac{3\\sqrt{3}}{2}", "3*sqrt(3)/2", "16\\sqrt{3}", 2)])
def _(R, cs, ck, ans, i):
    """Section at every level: a polygon of area ck*rho^2 around or in the circle of the ball's section."""
    ball = Q(4 * R ** 3, 3)
    d = [("түүнийг багтаасан, бүх тал нь тойргийг шүргэсэн квадрат", "the square whose sides touch that disc from outside", "$(2\\rho)^2 = 4\\rho^2$"),
         ("түүнд багтсан, оройнууд нь тойрог дээр байрласан квадрат", "the square inscribed in that disc, with its corners on the circle", "$\\frac{(2\\rho)^2}{2} = 2\\rho^2$"),
         ("түүнд багтсан зөв зургаан өнцөгт", "the regular hexagon inscribed in that disc", "$6 \\cdot \\frac{\\sqrt{3}}{4}\\rho^2 = \\frac{3\\sqrt{3}}{2}\\rho^2$")][i]
    A_ = str(ans)
    if i < 2:
        w = [(n(Q(ans, 2) if i == 0 else 2 * ans), "other-square", ("Багтсан ба багтаасан квадратыг андуурчээ. Талбай нь хоёр дахин ялгаатай.", "The inscribed square and the one around the disc were mixed up. Their areas differ by a factor of two.")),
             (np_(ball), "ball", ("Энэ нь бөмбөрцгийн эзэлхүүн. Огтлолын дүрс өөр.", "That is the volume of the ball. The sections here are different.")), (n(8 * R ** 3), "cube", ("Энэ нь бөмбөрцгийг багтаасан кубын эзэлхүүн.", "That is the volume of the cube around the ball."))]
    else:
        w = [("$\\frac{8\\sqrt{3}}{3}$", "one-triangle", ("Зургаан гурвалжны зөвхөн нэгийг тооцжээ.", "Only one of the six triangles was counted.")), (np_(ball), "ball", ("Энэ нь бөмбөрцгийн эзэлхүүн. Огтлолын дүрс өөр.", "That is the volume of the ball. The sections here are different.")), ("$32\\sqrt{3}$", "factor-two", ("Хоёр дахин их гарчээ. Зөв гурвалжны талбайн томьёог шалгаарай.", "This is twice too much. Check the area of an equilateral triangle."))]
    rt = {0: "\\frac{4}{\\pi}", 1: "\\frac{2}{\\pi}", 2: "\\frac{3\\sqrt{3}}{2\\pi}"}[i]
    tail = (" Хариуг хураангуй язгуур хэлбэрээр бичээрэй.", " Give the answer in simplest radical form.") if i == 2 else ("", "")
    return P(f"${R}$ см радиустай бөмбөрцгийг хэвтээ хавтгайнуудаар огтлоод, огтлол болсон дугуй бүрийн оронд {d[0]}{["ыг", "ыг", "ийг"][i]} тавив. Шинэ дүрсүүд бүгд ижил чиглэлтэй бөгөөд нийлээд биет үүсгэнэ. Энэ биетийн эзэлхүүнийг олоорой.{tail[0]}",
             f"A ball of radius ${R}$ cm is cut by all the horizontal planes, and every disc that appears is replaced by {d[1]}. All the new figures are turned the same way, and together they form a solid. Find its volume.{tail[1]}",
             cm3(A_), [(((f"{x[0]} см³", f"{x[0]} cm³")), *x[1:]) for x in w],
             (f"Дугуйн радиусыг $\\rho$ гэвэл талбай нь $\\pi\\rho^2$, шинэ дүрсийн талбай {d[2]}. Түвшин бүр дээр харьцаа ижил: ${rt}$. Иймд эзэлхүүн ч мөн энэ харьцаатай: $V = {rt} \\cdot \\frac{{4}}{{3}}\\pi \\cdot {R}^3 = {A_}$ см³.",
              f"If a disc has radius $\\rho$, its area is $\\pi\\rho^2$ and that of the new figure is {d[2]}. The ratio is the same at every level: ${rt}$. So the volumes are in this ratio too: $V = {rt} \\cdot \\frac{{4}}{{3}}\\pi \\cdot {R}^3 = {A_}$ cm³."),
             ("Нэг түвшинд шинэ дүрс ба дугуйн талбайн харьцааг олоорой. Энэ харьцаа түвшнээс хамаарах уу?", "Find the ratio of the new figure to the disc at one level. Does it depend on the level?"),
             [f"Eq(integrate({ck}*({R}**2-y**2),(y,-{R},{R})), {'16*sqrt(3)' if i == 2 else ans})"])


PARTS = [PA, PB, PC, PD, PE, PF, PG, PH, PX]
