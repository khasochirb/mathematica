# -*- coding: utf-8 -*-
"""Geometry · Surface area and volume.

Skill: see which solid it is, find its base and its true height, and work out
how much it holds and how much covers it: prisms, cylinders, pyramids, cones,
spheres and the solids built from them.
What goes wrong: the third forgotten, the slant height taken for the height,
the diameter for the radius, a hidden face counted or an outside one missed,
lengths scaled once where a volume needs the cube.
Can do it: find the right triangle inside a solid, run a formula backwards,
cut a strange solid into known ones, and compare two volumes with no numbers.

Every solid is drawn from its own lengths. Used from earlier units: Pythagoras,
30-45-60 triangles, similarity, arcs and sectors, areas of polygons.
"""
from math import atan2, cos, degrees, isclose, radians, sin, sqrt

from bank_kit import WHY, F, P, Part, Q, S, ang, arc, box_fig, circle, cone_fig, cylinder_fig, dec, geo_fig, note, polygon, prism_fig, pyramid_fig, rat, seg, sphere_fig

UNIT, PREFIX = "surface-area-and-volume", "geo-sv"
TITLE = ("Гадаргуугийн талбай ба эзэлхүүн", "Surface Area & Volume")
BLURB = ("Призм, цилиндр, пирамид, конус, бөмбөрцөг, нийлмэл биетийн эзэлхүүн ба гадаргуугийн талбай, дэлгээс, огтлол, төстэй биетийн харьцаа.",
         "Volume and surface area of prisms, cylinders, pyramids, cones, spheres and composite solids, with nets, sections and ratios of similar solids.")
MASTERY = {
    "skill": ("Биетийн суурь ба жинхэнэ өндрийг олж, эзэлхүүн, гадаргуугийн талбайг нь бодно.",
              "Find the base and the true height of a solid, then its volume and its surface area."),
    "mistakes": [
        ("Пирамид, конусын эзэлхүүнд $\\frac{1}{3}$-ийг мартах.", "Forgetting the $\\frac{1}{3}$ in the volume of a pyramid or a cone."),
        ("Налуу өндрийг өндөр гэж авах.", "Taking the slant height for the height."),
        ("Радиусын оронд диаметрийг орлуулах.", "Putting the diameter in place of the radius."),
        ("Нийлсэн газрын далд талбайг гадаргууд оруулах.", "Counting a hidden face as part of the surface."),
        ("Төстэй биетийн эзэлхүүнийг талын харьцаагаар ганц удаа үржүүлэх.", "Multiplying the volume of a similar solid by the ratio of lengths only once."),
    ],
    "canDo": ("Биет доторх тэгш өнцөгт гурвалжныг олж, томьёог урвуугаар хэрэглэж, нийлмэл биетийг хэсэглэн бодож, эзэлхүүнүүдийг харьцаагаар жишнэ.",
              "Find the right triangle inside a solid, run a formula backwards, split a composite solid into known parts, and compare volumes by ratios."),
}
WHY.update({
    "no-third": ("$\\frac{1}{3}$-ийг мартжээ. Пирамид, конус нь ижил суурь, ижил өндөртэй призм, цилиндрийн гуравны нэг.", "The $\\frac{1}{3}$ is missing. A pyramid or a cone is a third of the prism or cylinder with the same base and height."),
    "slant-height": ("Налуу уртыг өндөр болгон хэрэглэжээ. Эзэлхүүнд сууринд перпендикуляр өндөр орно.", "A slanted length was used as the height. The volume needs the height perpendicular to the base."),
    "no-half": ("Гурвалжны талбайд $\\frac{1}{2}$ үржүүлэгч бий. Түүнийг орхижээ.", "The area of a triangle has a factor $\\frac{1}{2}$. It was left out."),
    "diameter": ("Радиусын оронд диаметрийг орлуулжээ.", "The diameter was used in place of the radius."),
    "not-squared": ("Радиусыг квадрат зэрэгт дэвшүүлээгүй байна.", "The radius was not squared."),
    "side-only": ("Энэ нь зөвхөн хажуу гадаргуугийн талбай. Суурийг нэмээгүй байна.", "That is only the area of the sides. The base was not added."),
    "volume": ("Энэ нь эзэлхүүн. Гадаргуугийн талбайг асуусан.", "That is the volume. The question asks for the surface area."),
    "area": ("Энэ нь гадаргуугийн талбай. Эзэлхүүнийг асуусан.", "That is the surface area. The question asks for the volume."),
    "student": ("Энэ нь алдаатай бодолтын хариу.", "That is the result of the faulty solution."),
    "one-base": ("Хоёр суурийн зөвхөн нэгийг нь тооцжээ.", "Only one of the two bases was counted."),
    "inverted": ("Харьцааг урвуугаар нь авчээ.", "The ratio was used upside down."),
    "scale-once": ("Төстэй биетийн эзэлхүүний харьцаа нь уртын харьцааны куб.", "The ratio of volumes of similar solids is the cube of the ratio of lengths."),
    "scale-area": ("Уртын харьцааны квадрат нь талбайн харьцаа. Эзэлхүүнд куб нь хэрэгтэй.", "The square of the ratio of lengths is the ratio of areas. Volumes need the cube."),
    "wrong-word": ("Хэд хэдэн өөр хэмжээтэй биет авч шалгаарай.", "Test it on solids of several different sizes."),
    "no-root": ("Пифагорын теоремоор гарсан тооноос квадрат язгуур аваагүй байна.", "The square root was not taken at the end of the Pythagorean theorem."),
    "disc": ("Энэ нь ижил радиустай нэг дугуйн талбай.", "That is the area of one disc with the same radius."),
})
WORDS = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
PI = ("Хариуг $\\pi$-ээр илэрхийлээрэй.", "Give the answer in terms of $\\pi$.")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pi_(v):
    """32/3 -> \\frac{32\\pi}{3}, without the dollars."""
    v = Q(v)
    top = "\\pi" if v.p == 1 else f"{v.p}\\pi"
    return top if v.q == 1 else F(top, v.q)


def p_(v):
    return f"${pi_(v)}$"


def pdec(v):
    return f"${dec(v)}\\pi$"


def sr(k, m, r=2):
    """k times the root of m, as printed."""
    k = Q(k)
    root = f"\\sqrt{{{m}}}" if r == 2 else f"\\sqrt[{r}]{{{m}}}"
    top = root if k.p == 1 else f"{k.p}{root}"
    return top if k.q == 1 else F(top, k.q)


def s_(k, m, r=2):
    return f"${sr(k, m, r)}$"


def root(x):
    """The square root of a whole number, simplified."""
    k, m = 1, x
    for i in range(2, 40):
        while m % (i * i) == 0:
            k, m = k * i, m // (i * i)
    return n(k) if m == 1 else s_(k, m)


def same(a, b):
    assert isclose(float(a), float(b), abs_tol=1e-6), (float(a), float(b))


def pyth(a, b, c):
    assert a * a + b * b == c * c, (a, b, c)


DX, DY = 0.42, 0.34  # the kit's slant: one unit of depth


def ob(x, y, z=0):
    """A point x to the right, y back, z up, on the page (the view of the kit's boxes)."""
    return (float(x + y * DX), float(z + y * DY))


def ring(at, r, k=0.3, **kw):
    """A horizontal circle: the front half solid, the back half dashed."""
    return [arc(at, r, 180, 360, ry=k * r, **kw), arc(at, r, 0, 180, ry=k * r, dashed=True, **kw)]


def dim(i, p, q, label, u):
    """A measuring line from p to q (upright or level) with ends and a label beside it; u is about 12 pixels.
    The label goes left of an upright line when u < 0, otherwise right of it, or under a level one."""
    (x, y), (z, w) = [(float(a), float(b)) for a, b in (p, q)]
    e, t = abs(u) / 3, abs(u)
    if x == z:
        ends, at = [((x - e, y), (x + e, y)), ((x - e, w), (x + e, w))], (x + 1.3 * u, (y + w) / 2)
    else:
        ends, at = [((x, y - e), (x, y + e)), ((z, y - e), (z, y + e))], ((x + z) / 2, y - 1.1 * t)
    pts = {f"{i}p": (x, y), f"{i}q": (z, w), f"{i}l": at}
    objs = [seg(f"{i}p", f"{i}q"), note(f"{i}l", label)]
    for k, (a, b) in enumerate(ends):
        pts |= {f"{i}{k}a": a, f"{i}{k}b": b}
        objs.append(seg(f"{i}{k}a", f"{i}{k}b"))
    return pts, objs


BOX8 = ["A", "B", "B₁", "A₁", "D", "C", "C₁", "D₁"]  # P0..P3, Q0..Q3


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Призм", "Prisms"),
         ("Аль нүүр нь суурь болохыг эхэлж олоорой.", "Decide first which face is the base."),
         ("Призмийн эзэлхүүн ба гадаргуугийн талбайг суурь, өндрөөр нь олох.", "Find the volume and surface area of a prism from its base and height."),
         ("Эзэлхүүн нь суурийн талбайг өндрөөр үржүүлсэн үржвэр. Гадаргууд бүх нүүрийг тооцно.", "The volume is the base area times the height. The surface counts every face."))


@A.kind("figure", 1, [(3, 4, 5, 10), (12, 5, 13, 4), (15, 8, 17, 6)])
def _(a, b, c, h):
    pyth(a, b, c)
    v = Q(a * b * h, 2)
    return P(f"Зурагт суурь нь тэгш өнцөгт гурвалжин байх призм өгөв. Суурийн нэг катет ${a}$, гипотенуз ${c}$, призмийн өндөр ${h}$. Эзэлхүүнийг олоорой.",
             f"The figure shows a prism whose base is a right triangle. One leg of the base is ${a}$, its hypotenuse is ${c}$, and the height of the prism is ${h}$. Find the volume.",
             n(v), [(n(Q(a * c * h, 2)), "hypotenuse", ("Гипотенузыг хоёр дахь катет болгожээ. Эхлээд үл мэдэгдэх катетыг олно.", "The hypotenuse was used as the second leg. Find the missing leg first.")), (n(a * b * h), "no-half"), (n(Q(a * b, 2)), "halfway", ("Энэ нь суурийн талбай. Түүнийг өндрөөр үржүүлнэ.", "That is the base area. Multiply it by the height."))],
             (f"Нөгөө катет $\\sqrt{{{c}^2 - {a}^2}} = {b}$. Суурийн талбай $\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {rat(Q(a*b, 2))}$. $V = {rat(Q(a*b, 2))} \\cdot {h} = {rat(v)}$.",
              f"The other leg is $\\sqrt{{{c}^2 - {a}^2}} = {b}$. The base area is $\\frac{{1}}{{2}} \\cdot {a} \\cdot {b} = {rat(Q(a*b, 2))}$. $V = {rat(Q(a*b, 2))} \\cdot {h} = {rat(v)}$."),
             ("Суурийн нөгөө катетыг Пифагорын теоремоор олоорой.", "Find the other leg of the base with the Pythagorean theorem."), [f"Eq(Rational(1,2)*{a}*sqrt({c}**2-{a}**2)*{h}, {S(v)})"],
             fig=prism_fig([(0, 0), (a, 0), (0, b)], h, labels=(a, c, None), depth_label=str(h)))


@A.kind("reverse", 1, [(6, 5, 4), (8, 3, 5), (10, 2, 7)])
def _(a, b, h):
    s = 2 * (a * b + a * h + b * h)
    return P(f"Тэгш өнцөгт хайрцгийн суурь ${a} \\times {b}$, гадаргуугийн талбай ${s}$. Зурагт $x$ гэж тэмдэглэсэн өндрийг олоорой.", f"The base of a rectangular box is ${a} \\times {b}$ and its surface area is ${s}$. Find the height marked $x$ in the figure.",
             n(h), [(n(Q(s - a * b, 2 * (a + b))), "one-base"), (n(Q(s - 2 * a * b, a + b)), "pairs", ("Хажуугийн нүүрүүд хосоороо байдаг. Суурийн периметрийн хагасыг биш, бүтэн периметрийг авна.", "The side faces come in pairs. Use the whole perimeter of the base, not half of it.")), (n(Q(s, 2 * (a + b))), "bases-left", ("Хоёр суурийн талбайг хасаагүй байна.", "The two bases were not taken away.")), (n(Q(s, a * b)), "volume", ("Гадаргуугийн талбайг эзэлхүүн мэт суурийн талбайд хуваажээ.", "The surface area was divided by the base area as if it were a volume."))],
             (f"Хоёр суурь $2 \\cdot {a} \\cdot {b} = {2*a*b}$. Хажуугийн дөрвөн нүүр ${s} - {2*a*b} = {s-2*a*b}$. Суурийн периметр ${2*(a+b)}$ тул ${2*(a+b)}x = {s-2*a*b}$, $x = {h}$.", f"The two bases take $2 \\cdot {a} \\cdot {b} = {2*a*b}$. The four side faces take ${s} - {2*a*b} = {s-2*a*b}$. The perimeter of the base is ${2*(a+b)}$, so ${2*(a+b)}x = {s-2*a*b}$ and $x = {h}$."),
             ("Гадаргуугаас хоёр суурийг эхэлж хасаарай.", "Take the two bases away from the surface first."), [f"Eq(2*{a}*{b} + 2*({a}+{b})*{h}, {s})"],
             fig=box_fig(a, b, h, (a, b, "x")))


@A.kind("modelling", 2, [(12, 5, 1, 3), (10, 6, 1, 2), (14, 8, 1, 2)])
def _(L, w, p, q):
    v = Q(p + q, 2) * L * w
    b = rat(Q((p + q) * L, 2))
    return P(f"Дүүрэн устай усан сан ${L}$ м урт, ${w}$ м өргөн. Зурагт үзүүлснээр нэг захдаа ${p}$ м, нөгөө захдаа ${q}$ м гүн, ёроол нь жигд налуу. Санд хэдэн м³ ус байна вэ?", f"A full pool is ${L}$ m long and ${w}$ m wide. As the figure shows, it is ${p}$ m deep at one end and ${q}$ m deep at the other, and the bottom slopes evenly. How many m³ of water are in the pool?",
             n(v), [(n(L * w * q), "deepest", ("Санг хаа сайгүй хамгийн гүн захтайгаа ижил гүн гэж үзжээ.", "This takes the pool to be as deep everywhere as at its deep end.")), (n(L * w * p), "shallowest", ("Санг хаа сайгүй гүехэн захтайгаа ижил гүн гэж үзжээ.", "This takes the pool to be as shallow everywhere as at its shallow end.")), (n((p + q) * L * w), "no-half", ("Трапецын талбайд сууриудын нийлбэрийн хагасыг авна.", "The area of a trapezoid uses half the sum of the parallel sides."))],
             (f"Ус нь трапец суурьтай призм. Суурийн талбай ${F(f'{p} + {q}', 2)} \\cdot {L} = {b}$. Призмийн өндөр нь сангийн өргөн ${w}$. $V = {b} \\cdot {w} = {rat(v)}$ м³.", f"The water is a prism with a trapezoid as base. The base area is ${F(f'{p} + {q}', 2)} \\cdot {L} = {b}$. The height of the prism is the width of the pool, ${w}$. $V = {b} \\cdot {w} = {rat(v)}$ m³."),
             ("Урд талын трапец нүүрийг суурь гэж үзээрэй.", "Take the trapezoid in front as the base."), [f"Eq(Rational({p}+{q},2)*{L}*{w}, {S(v)})"],
             fig=prism_fig([(0, 0), (0, -p), (L, -q), (L, 0)], w, labels=(p, None, q, None), depth_label=str(w), more={"t": (L / 2 + w * DX, w * DY + 0.045 * L)}, extra=[note("t", L)]))


@A.kind("figure", 2, [(2, 3, 7, 6), (6, 6, 11, 7), (3, 6, 9, 6)])
def _(a, b, d, c):
    assert a * a + b * b + c * c == d * d
    v = a * b * c
    return P(f"Зурагт $ABCDA_1B_1C_1D_1$ тэгш өнцөгт призм өгөв. $AB = {a}$, $BC = {b}$, $AC_1 = {d}$ бол эзэлхүүнийг олоорой.", f"The figure shows the rectangular prism $ABCDA_1B_1C_1D_1$. $AB = {a}$, $BC = {b}$ and $AC_1 = {d}$. Find the volume.",
             n(v), [(n(a * b * d), "slant-height", ("Диагоналийг өндөр болгожээ. $AC_1$ нь ирмэг биш.", "The diagonal was used as the height. $AC_1$ is not an edge.")), (n(a * b * c * c), "no-root"), (n(2 * (a * b + b * c + c * a)), "area")],
             (f"$AC^2 = {a}^2 + {b}^2 = {a*a+b*b}$. $ACC_1$ тэгш өнцөгт гурвалжнаас $CC_1 = \\sqrt{{{d*d} - {a*a+b*b}}} = {c}$. $V = {a} \\cdot {b} \\cdot {c} = {v}$.", f"$AC^2 = {a}^2 + {b}^2 = {a*a+b*b}$. In the right triangle $ACC_1$, $CC_1 = \\sqrt{{{d*d} - {a*a+b*b}}} = {c}$. $V = {a} \\cdot {b} \\cdot {c} = {v}$."),
             ("Суурийн $AC$ диагоналийг оруулсан тэгш өнцөгт гурвалжин хайгаарай.", "Look for a right triangle that contains the diagonal $AC$ of the base."), [f"Eq({a}*{b}*sqrt({d}**2-{a}**2-{b}**2), {v})"],
             fig=box_fig(a, b, c, letters=BOX8, extra=[seg("P0", "Q2", dashed=True, color="accent"), seg("P0", "Q1", dashed=True)], height=220))


@A.kind("multi-step", 2, [(8, 6, 5, 7), (24, 10, 13, 5), (16, 12, 10, 4)])
def _(p, q, s, h):
    pyth(p // 2, q // 2, s)
    t = p * q + 4 * s * h
    half = F(f"{p} \\cdot {q}", 2)
    return P(f"Шулуун призмийн суурь нь ${p}$ ба ${q}$ диагональтай ромбо, өндөр нь ${h}$. Бүх нүүрийнх нь нийт талбайг олоорой.", f"The base of a right prism is a rhombus with diagonals ${p}$ and ${q}$. Its height is ${h}$. Find the total area of all its faces.",
             n(t), [(n(4 * s * h), "side-only"), (n(Q(p * q, 2) + 4 * s * h), "one-base"), (n(2 * p * q + 4 * s * h), "no-half", ("Ромбын талбай нь диагоналиудын үржвэрийн хагас.", "The area of a rhombus is half the product of its diagonals.")), (n(Q(p * q, 2) * h), "volume")],
             (f"Диагоналиудын хагас ${p//2}$ ба ${q//2}$ тул ромбын тал $\\sqrt{{{p//2}^2 + {q//2}^2}} = {s}$. Хоёр суурь $2 \\cdot {half} = {p*q}$, хажуугийн дөрвөн нүүр $4 \\cdot {s} \\cdot {h} = {4*s*h}$. Нийт ${p*q} + {4*s*h} = {t}$.", f"Half the diagonals are ${p//2}$ and ${q//2}$, so the side of the rhombus is $\\sqrt{{{p//2}^2 + {q//2}^2}} = {s}$. The two bases take $2 \\cdot {half} = {p*q}$ and the four side faces $4 \\cdot {s} \\cdot {h} = {4*s*h}$. In all ${p*q} + {4*s*h} = {t}$."),
             ("Ромбын диагоналиуд перпендикуляр бөгөөд бие биеэ таллан хуваана.", "The diagonals of a rhombus are perpendicular and halve each other."), [f"Eq(2*Rational({p}*{q},2) + 4*sqrt(Rational({p},2)**2+Rational({q},2)**2)*{h}, {t})"],
             fig=geo_fig({"A": ob(-p / 2, 0), "B": ob(0, -q / 2), "C": ob(p / 2, 0), "D": ob(0, q / 2), "a": ob(-p / 2, 0, h), "b": ob(0, -q / 2, h), "c": ob(p / 2, 0, h), "d": ob(0, q / 2, h)},
                         [seg("A", "B"), seg("B", "C"), seg("C", "D", dashed=True), seg("D", "A", dashed=True), seg("a", "b"), seg("b", "c"), seg("c", "d"), seg("d", "a"), seg("a", "c", color="accent"), seg("b", "d", color="accent"),
                          seg("A", "a", h), seg("B", "b"), seg("C", "c"), seg("D", "d", dashed=True)], height=170))


@A.kind("figure", 2, [(60, 30, 40, 10), (50, 20, 25, 10), (80, 30, 40, 15)])
def _(a, b, c, d):
    x = Q(a * d, c)
    f = box_fig(a, b, c, (a, b, c), more={"p": (0, d), "q": (a, d), "r": ob(a, b, d), "s": ob(0, b, d)},
                extra=[seg("p", "q", color="accent"), seg("q", "r", color="accent"), seg("r", "s", dashed=True, color="accent"), seg("s", "p", dashed=True, color="accent")])
    return P(f"Битүү саванд ${d}$ см гүн ус байна. Савны хэмжээг зурагт см-ээр өгөв. Савыг ${b} \\times {c}$ см хэмжээтэй нүүр дээр нь босгож тавив. Усны гүн хэдэн см болох вэ?", f"A closed tank holds water ${d}$ cm deep. The figure gives the measures of the tank in cm. The tank is turned to stand on its face of ${b} \\times {c}$ cm. How many cm deep is the water now?",
             n(x), [(n(d), "unchanged", ("Усны эзэлхүүн хэвээр ч суурийн талбай өөрчлөгдсөн.", "The volume of the water stays the same, but the base has changed.")), (n(Q(c * d, a)), "inverted", ("Шинэ суурь өмнөхөөсөө бага тул ус гүнзгий болно.", "The new base is smaller than the old one, so the water gets deeper.")), (n(c - d), "other-part", ("Энэ нь эхний байрлалд ус хүрээгүй зай.", "That is the height of the empty part in the first position.")), (n(a - x), "other-part", ("Энэ нь шинэ байрлалд ус хүрэхгүй үлдэх зай.", "That is the height of the empty part in the new position."))],
             (f"Усны эзэлхүүн ${a} \\cdot {b} \\cdot {d} = {a*b*d}$ см³. Шинэ суурийн талбай ${b} \\cdot {c} = {b*c}$ см². Гүн ${a*b*d} : {b*c} = {rat(x)}$ см.", f"The volume of the water is ${a} \\cdot {b} \\cdot {d} = {a*b*d}$ cm³. The area of the new base is ${b} \\cdot {c} = {b*c}$ cm². The depth is ${a*b*d} : {b*c} = {rat(x)}$ cm."),
             ("Усны эзэлхүүн өөрчлөгдөхгүй.", "The volume of the water does not change."), [f"Eq(Rational({a}*{b}*{d}, {b}*{c}), {S(x)})", f"{d} < {c}"], fig=f)


@A.kind("figure", 3, [(2, 5), (4, 3), (6, 2)])
def _(a, h):
    k = Q(3 * a * a * h, 2)
    one = F(f"{a}^2 \\cdot \\sqrt{{3}}", 4)
    hexa = [(a * cos(radians(60 * i - 120)), a * sin(radians(60 * i - 120))) for i in range(6)]
    same(sqrt((hexa[1][0] - hexa[0][0]) ** 2 + (hexa[1][1] - hexa[0][1]) ** 2), a)
    return P(f"Зурагт зөв зургаан өнцөгт суурьтай призм өгөв. Суурийн тал ${a}$, өндөр ${h}$. Эзэлхүүнийг хураангуй язгуур хэлбэрээр бичээрэй.", f"The figure shows a prism whose base is a regular hexagon. The side of the base is ${a}$ and the height is ${h}$. Give the volume in simplest radical form.",
             s_(k, 3), [(s_(k / 6, 3), "one-triangle", ("Суурийн зургаан гурвалжны зөвхөн нэгийг нь тооцжээ.", "That counts only one of the six triangles in the base.")), (s_(2 * k, 3), "no-half"), (n(3 * a * a * h), "apothem", ("Гурвалжны өндрийг талтай нь тэнцүү гэж үзжээ. Тэгш талт гурвалжны өндөр талаасаа богино.", "The height of a triangle was taken equal to its side. In an equilateral triangle the height is shorter."))],
             (f"Суурь нь ${a}$ талтай $6$ тэгш талт гурвалжнаас тогтоно. Суурийн талбай $6 \\cdot {one} = {sr(k/h, 3)}$. $V = {sr(k/h, 3)} \\cdot {h} = {sr(k, 3)}$.", f"The base is made of $6$ equilateral triangles with side ${a}$. The base area is $6 \\cdot {one} = {sr(k/h, 3)}$. $V = {sr(k/h, 3)} \\cdot {h} = {sr(k, 3)}$."),
             ("Зургаан өнцөгтийг төвөөс нь зургаан гурвалжин болгон хуваагаарай.", "Split the hexagon into six triangles from its centre."), [f"Eq(6*Rational(1,2)*{a}*{a}*sin(pi/3)*{h}, {S(k)}*sqrt(3))"],
             fig=prism_fig(hexa, h, labels=(a,), depth_label=str(h)))


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Цилиндр", "Cylinders"),
         ("Радиус, диаметр, тойргийн уртын аль нь өгөгдсөнийг шалгаарай.", "Check whether the radius, the diameter or the circumference is given."),
         ("Цилиндрийн эзэлхүүн, хажуу ба бүтэн гадаргуугийн талбайг олох.", "Find the volume, the curved surface and the whole surface of a cylinder."),
         ("Хажуу гадаргууг дэлгэвэл талууд нь тойргийн урт ба өндөр байх тэгш өнцөгт гарна. Хоёр суурийг нэмбэл бүтэн (нийт) гадаргуу болно.", "The curved surface unrolls into a rectangle whose sides are the circumference and the height. Adding the two bases gives the total surface."))


@B.kind("figure", 1, [(5, 7), (3, 8), (2, 9)])
def _(r, h):
    w = 2 * 3.14159265 * r
    v = r * r * h
    pts = {"A": (0, 0), "B": (w, 0), "C": (w, h), "D": (0, h), "O": (w / 2, -r), "T": (w / 2, h + r), "m": (w * 0.15, 0.055 * (h + 4 * r))}
    return P(f"Зурагт цилиндрийн дэлгээс өгөв. Тэгш өнцөгтийн урт ${2*r}\\pi$, өргөн ${h}$ бөгөөд дугуйнууд урт талд нь хүрнэ. Цилиндрийн эзэлхүүнийг олоорой. {PI[0]}", f"The figure shows the net of a cylinder. The rectangle is ${2*r}\\pi$ long and ${h}$ wide, and the discs touch its long sides. Find the volume of the cylinder. {PI[1]}",
             p_(v), [(p_(4 * v), "diameter"), (p_(2 * r * h), "area", ("Энэ нь тэгш өнцөгтийн талбай буюу хажуу гадаргуу.", "That is the area of the rectangle, the curved surface.")), (p_(r * h), "not-squared"), (p_(2 * r * r + 2 * r * h), "area")],
             (f"Тэгш өнцөгтийн урт нь суурийн тойргийн урт: $2\\pi r = {2*r}\\pi$, $r = {r}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {v}\\pi$.", f"The length of the rectangle is the circumference of the base: $2\\pi r = {2*r}\\pi$, $r = {r}$. $V = \\pi \\cdot {r}^2 \\cdot {h} = {v}\\pi$."),
             ("Тэгш өнцөгтийн урт дугуйн юутай нь тэнцэх вэ?", "Which measure of the disc equals the length of the rectangle?"), [f"Eq(pi*({2*r}*pi/(2*pi))**2*{h}, {v}*pi)"],
             fig=geo_fig(pts, [seg("A", "B"), seg("B", "C", h), seg("C", "D"), seg("D", "A"), circle("O", r), circle("T", r), note("m", f"{2*r}π")], height=200))


@B.kind("find-the-mistake", 1, [(6, 5), (8, 3), (10, 4)])
def _(d, h):
    r = d // 2
    t = 2 * r * r + 2 * r * h
    return P(f"Диаметр нь ${d}$, өндөр нь ${h}$ цилиндрийн бүтэн гадаргуугийн талбайг Тэмүүлэн $2\\pi \\cdot {d}^2 + 2\\pi \\cdot {d} \\cdot {h}$ гэж бодов. Алдааг засаж, зөв талбайг олоорой. {PI[0]}", f"A cylinder has diameter ${d}$ and height ${h}$. Temuulen found its total surface area as $2\\pi \\cdot {d}^2 + 2\\pi \\cdot {d} \\cdot {h}$. Correct the mistake and find the right area. {PI[1]}",
             p_(t), [(p_(2 * d * d + 2 * d * h), "student"), (p_(2 * r * r + 2 * d * h), "diameter", ("Хажуу гадаргууд диаметр хэвээр үлджээ.", "The diameter is still there in the curved surface.")), (p_(r * r + 2 * r * h), "one-base"), (p_(2 * r * h), "side-only")],
             (f"Радиусын оронд диаметрийг орлуулжээ. $r = {r}$ тул $2\\pi \\cdot {r}^2 + 2\\pi \\cdot {r} \\cdot {h} = {2*r*r}\\pi + {2*r*h}\\pi = {t}\\pi$.", f"The diameter was used in place of the radius. With $r = {r}$: $2\\pi \\cdot {r}^2 + 2\\pi \\cdot {r} \\cdot {h} = {2*r*r}\\pi + {2*r*h}\\pi = {t}\\pi$."),
             ("Томьёонд $r$-ийн оронд юу орлуулсныг хараарай.", "Look at what was put in place of $r$."), [f"Eq(2*pi*Rational({d},2)**2 + 2*pi*Rational({d},2)*{h}, {t}*pi)"])


@B.kind("modelling", 2, [(Q(3, 2), 2, 20), (Q(6, 5), Q(3, 2), 50), (1, Q(9, 5), 30)])
def _(d, w, k):
    a = Q(d) * Q(w) * k
    one = dec(Q(d) * Q(w))
    return P(f"Зам тэгшилдэг машины цилиндр хэлбэртэй булны диаметр ${dec(d)}$ м, өргөн ${dec(w)}$ м. Бул урагш ${k}$ бүтэн эргэхдээ хэдэн м² замыг тэгшлэх вэ? {PI[0]}", f"The drum of a road roller is a cylinder with diameter ${dec(d)}$ m and width ${dec(w)}$ m. How many m² of road does it flatten in ${k}$ full turns forward? {PI[1]}",
             p_(a), [(p_(a / 2), "radius", ("Тойргийн урт $\\pi d$. Энд $\\pi r$-ийг авчээ.", "The circumference is $\\pi d$. Here $\\pi r$ was used.")), (p_(2 * a), "diameter", ("$2\\pi r$ томьёонд $r$-ийн оронд диаметрийг орлуулжээ.", "The diameter was put in for $r$ in $2\\pi r$.")), (pdec(Q(d) * w), "halfway", ("Энэ нь нэг эргэлтэд тэгшлэх талбай.", "That is the area flattened in one turn."))],
             (f"Нэг эргэлтэд хажуу гадаргуутай тэнцүү талбай тэгшилнэ: $\\pi \\cdot {dec(d)} \\cdot {dec(w)} = {one}\\pi$ м². ${k}$ эргэлтэд ${one}\\pi \\cdot {k} = {pi_(a)}$ м².", f"One turn flattens an area equal to the curved surface: $\\pi \\cdot {dec(d)} \\cdot {dec(w)} = {one}\\pi$ m². ${k}$ turns flatten ${one}\\pi \\cdot {k} = {pi_(a)}$ m²."),
             ("Нэг бүтэн эргэлтэд булны аль гадаргуу замд хүрэх вэ?", "Which surface of the drum touches the road in one full turn?"), [f"Eq(2*pi*{S(Q(d)/2)}*{S(w)}*{k}, {S(a)}*pi)"])


def half_cylinder(r, L, w_lab, l_lab):
    """A half cylinder on its flat side: the front half disc, pushed back by L."""
    vx, vy = L * DX, L * DY
    t = (vx * vx + vy * vy) ** .5
    u = (-vy / t * r, vx / t * r)  # where the outline touches both arcs
    a = degrees(atan2(u[1], u[0]))
    pts = {"O": (0, 0), "K": (vx, vy), "A": (-r, 0), "B": (r, 0), "C": (r + vx, vy), "D": (-r + vx, vy), "u": u, "v": (u[0] + vx, u[1] + vy)}
    return geo_fig(pts, [arc("O", r, 0, 180), seg("A", "B", w_lab), seg("B", "C", l_lab), arc("K", r, 0, a), arc("K", r, a, 180, dashed=True), seg("A", "D", dashed=True), seg("D", "C", dashed=True), seg("u", "v")], height=170)


@B.kind("figure", 2, [(3, 10), (2, 8), (4, 15)])
def _(r, L):
    t = r * L + r * r
    return P(f"Хагас цилиндр хэлбэртэй хүлэмж ${2*r}$ м өргөн, ${L}$ м урт. Нуман дээвэр ба хоёр үзүүрийн ханыг хальсаар бүрнэ. Хэдэн м² хальс орох вэ? {PI[0]}", f"A greenhouse has the shape of half a cylinder, ${2*r}$ m wide and ${L}$ m long. Its curved roof and its two end walls will be covered with plastic film. How many m² of film are needed? {PI[1]}",
             p_(t), [(p_(2 * t), "full", ("Энэ нь бүтэн цилиндрийн гадаргуу. Хүлэмж түүний хагас.", "That is the surface of a whole cylinder. The greenhouse is half of it.")), (p_(r * L), "side-only", ("Энэ нь зөвхөн дээвэр. Хоёр ханыг орхижээ.", "That is only the roof. The two walls are missing.")), (p_(r * L + Q(r * r, 2)), "one-base", ("Хоёр ханын зөвхөн нэгийг нь тооцжээ.", "Only one of the two walls was counted.")), (p_(2 * r * L + 4 * r * r), "diameter")],
             (f"$r = {r}$. Дээвэр нь хажуу гадаргуугийн хагас: $\\pi \\cdot {r} \\cdot {L} = {r*L}\\pi$. Хоёр хана нийлээд нэг бүтэн дугуй: $\\pi \\cdot {r}^2 = {r*r}\\pi$. Нийт ${t}\\pi$ м².", f"$r = {r}$. The roof is half of the curved surface: $\\pi \\cdot {r} \\cdot {L} = {r*L}\\pi$. The two walls make one full disc: $\\pi \\cdot {r}^2 = {r*r}\\pi$. In all ${t}\\pi$ m²."),
             ("Хоёр үзүүрийн ханыг нийлүүлбэл ямар дүрс болох вэ?", "What shape do the two end walls make together?"), [f"Eq((2*pi*{r}*{L} + 2*pi*{r}**2)/2, {t}*pi)"],
             fig=half_cylinder(r, L, f"{2*r}", f"{L}"))


@B.kind("figure", 2, [(20, 5, 4), (14, 4, Q(7, 2)), (36, 6, 6)])
def _(s, d, h):
    assert d * h == s
    return P(f"Цилиндрийг хоёр суурийнх нь диаметрийг дайрсан хавтгайгаар огтлоход үүссэн тэгш өнцөгтийн талбай ${s}$. Цилиндрийн хажуу гадаргуугийн талбайг олоорой. {PI[0]}", f"A plane through a diameter of each base cuts a cylinder in a rectangle of area ${s}$. Find the area of the curved surface of the cylinder. {PI[1]}",
             p_(s), [(p_(2 * s), "diameter", ("Тэгш өнцөгтийн суурь нь диаметр, радиус биш.", "The base of the rectangle is a diameter, not a radius.")), (p_(Q(s, 2)), "half", ("Тойргийн урт $2\\pi r$. $2$ гэсэн үржүүлэгчийг орхижээ.", "The circumference is $2\\pi r$. The two was left out.")), (n(s), "no-pi", ("Энэ нь огтлолын өөрийнх нь талбай.", "That is the area of the section itself."))],
             (f"Огтлолын талбай $2r \\cdot h = {s}$. Хажуу гадаргуу $2\\pi rh = \\pi \\cdot 2rh = {s}\\pi$. $r$ ба $h$-ийг тусад нь мэдэх шаардлагагүй.", f"The area of the section is $2r \\cdot h = {s}$. The curved surface is $2\\pi rh = \\pi \\cdot 2rh = {s}\\pi$. There is no need to know $r$ and $h$ separately."),
             ("Огтлолын талбай ба хажуу гадаргууг хоёуланг нь $r$, $h$-ээр бичээрэй.", "Write the area of the section and the curved surface with $r$ and $h$."), [f"Eq(2*pi*Rational({d},2)*{S(h)}, {s}*pi)", f"Eq({d}*{S(h)}, {s})"],
             fig=cylinder_fig(d / 2, h, extra=[polygon("A", "B", "C", "D", fill=True), seg("A", "B", dashed=True), seg("D", "C")]))


@B.kind("reverse", 3, [(3, 5, 4), (2, 3, 5), (1, 4, 9)])
def _(p, q, r):
    h = Q(r * p, q - p)
    lhs = F("2\\pi rh", "2\\pi r^2 + 2\\pi rh")
    eq = f"{q}h = {'' if p == 1 else p}(r + h)" if p > 1 else f"{q}h = r + h"
    left = f"{'' if q - p == 1 else q - p}h = {'' if p == 1 else p}r"
    return P(f"Цилиндрийн хажуу гадаргуугийн талбай нь бүтэн гадаргуугийн талбайн ${F(p, q)}$ хэсэгтэй тэнцүү. Суурийн радиус ${r}$ бол өндрийг олоорой.", f"The curved surface of a cylinder is ${F(p, q)}$ of its total surface. The radius of the base is ${r}$. Find the height.",
             n(h), [(n(Q(r * (q - p), p)), "inverted"), (n(Q(r * p, q)), "part-whole", (f"$h$ нь $r + h$-ийн ${F(p, q)}$ хэсэг, $r$-ийнх биш.", f"$h$ is ${F(p, q)}$ of $r + h$, not of $r$.")), (n(2 * h), "half", ("Хажуу гадаргууг $\\pi rh$ гэж авчээ. Түүний талбай $2\\pi rh$.", "The curved surface was taken as $\\pi rh$. Its area is $2\\pi rh$.")), (n(h / 2), "one-base")],
             (f"${lhs} = {F('h', 'r + h')} = {F(p, q)}$. ${eq}$, ${left}$, $h = {rat(h)}$.", f"${lhs} = {F('h', 'r + h')} = {F(p, q)}$. ${eq}$, ${left}$, $h = {rat(h)}$."),
             ("Харьцааг $r$, $h$-ээр бичээд $2\\pi r$-ээр хураагаарай.", "Write the ratio with $r$ and $h$ and cancel $2\\pi r$."), [f"Eq(2*pi*{r}*{S(h)}/(2*pi*{r}**2+2*pi*{r}*{S(h)}), Rational({p},{q}))"])


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Пирамид", "Pyramids"),
         ("Өндөр, налуу өндөр, хажуугийн ирмэг гурвыг ялгаарай.", "Tell apart the height, the slant height and the side edge."),
         ("Пирамидын эзэлхүүн, гадаргуугийн талбайг дотор нь байгаа тэгш өнцөгт гурвалжнаар олох.", "Find the volume and surface area of a pyramid with the right triangles inside it."),
         ("Өндөр, налуу өндөр (апофем), суурийн талын хагас гурав тэгш өнцөгт гурвалжин үүсгэнэ.", "The height, the slant height and half the side of the base make a right triangle."))
SQ = ("Пирамидын суурь квадрат, орой нь суурийн төвийн дээр байна.", "A pyramid has a square base, and its top is right above the centre of the base.")


def slant_fig(a, h, l):
    """The slant height drawn, its label on the clear side of it."""
    f = pyramid_fig(4, a, h, (a, None, None), slant=True)
    at = {p["id"]: (p["x"], p["y"]) for p in f["geo"]["points"]}
    f["geo"]["points"].append({"id": "sl", "x": round(at["M"][0] + (at["S"][0] - at["M"][0]) * 0.2 * a / at["S"][1] + 0.12 * a, 3), "y": round(0.2 * a, 3)})
    f["geo"]["hidePoints"].append("sl")
    f["geo"]["objects"].append(note("sl", l))
    return f


@C.kind("reverse", 1, [20, 24, 12])
def _(H):
    x = Q(3 * H, 4)
    return P(f"Призм ба пирамид ижил суурьтай бөгөөд эзэлхүүн нь тэнцүү. Хоёр биетийн өндрийн нийлбэр ${H}$ бол пирамидын өндрийг олоорой.", f"A prism and a pyramid have the same base and equal volumes. The sum of their heights is ${H}$. Find the height of the pyramid.",
             n(x), [(n(Q(H, 4)), "other-part", ("Энэ нь призмийн өндөр.", "That is the height of the prism.")), (n(Q(H, 2)), "no-third", ("Өндрүүд тэнцүү бол пирамидын эзэлхүүн призмийнхээс гурав дахин бага болно.", "With equal heights the pyramid would hold a third of the prism.")), (n(Q(H, 3)), "guess", ("Пирамид, призмийн өндрийн харьцааг эхэлж олоорой.", "Find the ratio of the two heights first."))],
             (f"Суурийн талбай $B$, призмийн өндөр $h$, пирамидын өндөр $x$ байг. $Bh = \\frac{{1}}{{3}}Bx$ тул $x = 3h$. $h + 3h = {H}$, $h = {rat(Q(H,4))}$, $x = {rat(x)}$.", f"Let the base area be $B$, the height of the prism $h$ and that of the pyramid $x$. $Bh = \\frac{{1}}{{3}}Bx$, so $x = 3h$. $h + 3h = {H}$, $h = {rat(Q(H,4))}$, $x = {rat(x)}$."),
             ("Эзэлхүүн тэнцэхийн тулд пирамид хэд дахин өндөр байх вэ?", "How many times as tall must the pyramid be for equal volumes?"), [f"Eq({S(x)}/3, {H}-{S(x)})"])


@C.kind("figure", 1, [(6, 5, 4), (10, 13, 12), (16, 10, 6)])
def _(a, l, h):
    pyth(a // 2, h, l)
    v = Q(a * a * h, 3)
    return P(f"{SQ[0]} Суурийн тал ${a}$, налуу өндөр ${l}$. Эзэлхүүнийг олоорой.", f"{SQ[1]} The side of the base is ${a}$ and the slant height is ${l}$. Find the volume.",
             n(v), [(n(Q(a * a * l, 3)), "slant-height"), (n(a * a * h), "no-third"), (n(2 * a * l), "area", ("Энэ нь хажуугийн дөрвөн гурвалжны талбай.", "That is the area of the four triangles.")), (n(a * a + 2 * a * l), "area")],
             (f"Налуу өндөр суурийн талын дунд бууна. Тэр цэг суурийн төвөөс ${a} : 2 = {a//2}$ зайд бий. $h = \\sqrt{{{l}^2 - {a//2}^2}} = {h}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {h} = {rat(v)}$.", f"The slant height ends at the middle of a side of the base. That point is ${a} : 2 = {a//2}$ from the centre. $h = \\sqrt{{{l}^2 - {a//2}^2}} = {h}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {h} = {rat(v)}$."),
             ("Өндөр, налуу өндөртэй тэгш өнцөгт гурвалжны нөгөө катет суурийн талын ямар хэсэг вэ?", "In the right triangle with the height and the slant height, what part of the base side is the other leg?"), [f"Eq(Rational(1,3)*{a}**2*sqrt({l}**2-Rational({a},2)**2), {S(v)})"],
             fig=slant_fig(a, h, l))


@C.kind("figure", 2, [(6, 5, 4), (10, 13, 12), (12, 10, 8)])
def _(a, e, l):
    pyth(a // 2, l, e)
    h = sqrt(e * e - a * a / 2)
    t = a * a + 2 * a * l
    f = pyramid_fig(4, a, h, (a, None, None), extra=[seg("S", "C", e)])
    f["geo"]["objects"] = [o for o in f["geo"]["objects"] if o != seg("S", "C")]
    return P(f"{SQ[0]} Суурийн тал ${a}$, хажуугийн ирмэг бүр ${e}$. Бүтэн гадаргуугийн талбайг олоорой.", f"{SQ[1]} The side of the base is ${a}$ and each side edge is ${e}$. Find the total surface area.",
             n(t), [(n(a * a + 2 * a * e), "slant-height", ("Хажуугийн ирмэгийг гурвалжны өндөр болгожээ.", "The side edge was used as the height of a triangle.")), (n(2 * a * l), "side-only"), (n(a * a + 4 * a * l), "no-half"), (n(a * a + Q(a * l, 2)), "one-face", ("Дөрвөн гурвалжны зөвхөн нэгийг нь нэмжээ.", "Only one of the four triangles was added."))],
             (f"Хажуугийн нүүр нь ${e}$, ${e}$, ${a}$ талтай гурвалжин. Өндөр нь $\\sqrt{{{e}^2 - {a//2}^2}} = {l}$. Талбай ${a}^2 + 4 \\cdot \\frac{{1}}{{2}} \\cdot {a} \\cdot {l} = {a*a} + {2*a*l} = {t}$.", f"Each side face is a triangle with sides ${e}$, ${e}$, ${a}$. Its height is $\\sqrt{{{e}^2 - {a//2}^2}} = {l}$. The area is ${a}^2 + 4 \\cdot \\frac{{1}}{{2}} \\cdot {a} \\cdot {l} = {a*a} + {2*a*l} = {t}$."),
             ("Хажуугийн нэг нүүрийг тусад нь зурж, өндрийг нь олоорой.", "Draw one side face by itself and find its height."), [f"Eq({a}**2 + 4*Rational(1,2)*{a}*sqrt({e}**2-Rational({a},2)**2), {t})"], fig=f)


@C.kind("figure", 2, [(12, 32, 10, 8), (18, 48, 15, 12), (24, 50, 13, 5)])
def _(a, D, l, h):
    pyth(a // 2, h, l)
    assert a + 2 * l == D
    v = Q(a * a * h, 3)
    m = a / 2
    pts = {"A": (-m, -m), "B": (m, -m), "C": (m, m), "D": (-m, m), "K": (0, -m - l), "L": (m + l, 0), "M": (0, m + l), "N": (-m - l, 0), "s": (-a / 4, -m + 0.05 * D)}
    return P(f"Зурагт квадрат суурьтай пирамидын дэлгээс өгөв. Квадратын тал ${a}$, эсрэг хоёр гурвалжны оройн хоорондох зай $MK = {D}$. Дөрвөн гурвалжин тэнцүү. Пирамидын эзэлхүүнийг олоорой.", f"The figure shows the net of a pyramid with a square base. The side of the square is ${a}$, and the tips of two opposite triangles are $MK = {D}$ apart. The four triangles are congruent. Find the volume of the pyramid.",
             n(v), [(n(Q(a * a * l, 3)), "slant-height", ("Дэлгээсийн гурвалжны өндөр нь пирамидын налуу өндөр.", "The height of a triangle in the net is the slant height of the pyramid.")), (n(a * a * h), "no-third"), (n(a * a + 2 * a * l), "area"), (n(Q(a * a * D, 3)), "whole", ("$MK$ нь пирамидын өндөр биш.", "$MK$ is not the height of the pyramid."))],
             (f"Гурвалжны өндөр буюу налуу өндөр $({D} - {a}) : 2 = {l}$. Пирамидын өндөр $\\sqrt{{{l}^2 - {a//2}^2}} = {h}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {h} = {rat(v)}$.", f"The height of a triangle, the slant height, is $({D} - {a}) : 2 = {l}$. The height of the pyramid is $\\sqrt{{{l}^2 - {a//2}^2}} = {h}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {h} = {rat(v)}$."),
             ("$MK$ ямар гурван хэрчмээс тогтож байна вэ?", "Which three pieces make up $MK$?"), [f"Eq(Rational(1,3)*{a}**2*sqrt(Rational({D}-{a},2)**2-Rational({a},2)**2), {S(v)})"],
             fig=geo_fig(pts, [seg("A", "B"), note("s", a), seg("B", "C"), seg("C", "D"), seg("D", "A"), *[seg(p, q) for p, q in ("AK", "KB", "BL", "LC", "CM", "MD", "DN", "NA")], seg("M", "K", dashed=True, color="accent")], show="MK", height=210))


@C.kind("figure", 2, [(6, 5, 4), (4, 3, 6), (8, 6, 2)])
def _(a, b, c):
    t = a * b * c
    cut = Q(t, 6)
    r = t - cut
    ab = F(f"{a} \\cdot {b}", 2)
    return P(f"${a} \\times {b} \\times {c}$ хэмжээтэй хайрцаг хэлбэртэй модон биет өгөв. Нэг оройгоос гарсан гурван ирмэгийн нөгөө үзүүрүүдийг дайрсан хавтгайгаар тэр буланг тайрав. Үлдсэн хэсгийн эзэлхүүнийг олоорой.", f"A block of wood is a box of ${a} \\times {b} \\times {c}$. One corner is cut off by the plane through the far ends of the three edges that meet at that corner. Find the volume of the part that is left.",
             n(r), [(n(cut), "other-part", ("Энэ нь тайрсан булангийн эзэлхүүн.", "That is the volume of the corner cut off.")), (n(t - Q(t, 3)), "no-half", ("Тайрсан пирамидын суурь тэгш өнцөгт биш, түүний хагас болох гурвалжин.", "The base of the pyramid cut off is a triangle, half of the rectangle.")), (n(Q(t, 2)), "no-third", ("Тайрсан хэсэг призм биш пирамид тул $\\frac{1}{3}$ үржүүлэгч бий.", "The part cut off is a pyramid, not a prism, so it has a factor $\\frac{1}{3}$."))],
             (f"Тайрсан хэсэг нь пирамид. Суурийг ${a}$, ${b}$ катеттай тэгш өнцөгт гурвалжин гэвэл өндөр нь ${c}$. Эзэлхүүн $\\frac{{1}}{{3}} \\cdot {ab} \\cdot {c} = {rat(cut)}$. Үлдсэн нь ${t} - {rat(cut)} = {rat(r)}$.", f"The part cut off is a pyramid. Take the right triangle with legs ${a}$ and ${b}$ as its base; its height is then ${c}$. Its volume is $\\frac{{1}}{{3}} \\cdot {ab} \\cdot {c} = {rat(cut)}$. What is left is ${t} - {rat(cut)} = {rat(r)}$."),
             ("Тайрсан пирамидын аль нүүрийг суурь болговол өндөр нь мэдэгдэх вэ?", "Which face of the pyramid cut off should be the base so that its height is known?"), [f"Eq({a}*{b}*{c} - Rational(1,3)*Rational({a}*{b},2)*{c}, {S(r)})"],
             fig=box_fig(a, b, c, (a, b, c), extra=[seg("P1", "P3", color="accent"), seg("P3", "Q2", color="accent"), seg("Q2", "P1", color="accent")]))


@C.kind("multi-step", 3, [(6, 45), (6, 60), (12, 30)])
def _(a, th):
    k, m = {45: (Q(a, 2), 1), 60: (Q(a, 2), 3), 30: (Q(a, 6), 3)}[th]  # the height is k sqrt(m)
    same(k * sqrt(m), a / 2 * sin(radians(th)) / cos(radians(th)))
    v = Q(a * a) * k / 3
    tx = (lambda q: rat(q)) if m == 1 else (lambda q: sr(q, 3))
    sl, sm = {45: (Q(a, 2), 2), 60: (Q(a), 1), 30: (Q(a, 3), 3)}[th]
    same(sl * sqrt(sm), a / 2 / cos(radians(th)))
    slv = n(Q(a * a) * sl / 3) if sm == 1 else s_(Q(a * a) * sl / 3, sm)
    tan = {45: "1", 60: "\\sqrt{3}", 30: "\\frac{\\sqrt{3}}{3}"}[th]
    return P(f"$S$ оройтой пирамидын суурь нь ${a}$ талтай квадрат. $SO$ нь өндөр, $O$ нь суурийн төв, $M$ нь суурийн талын дундаж цэг. $\\angle SMO = {th}^\\circ$ бол эзэлхүүнийг олоорой. Хариуд язгуур гарвал хураангуйлж бичээрэй.", f"The base of a pyramid with top $S$ is a square with side ${a}$. $SO$ is the height, $O$ is the centre of the base, and $M$ is the midpoint of a side of the base. $\\angle SMO = {th}^\\circ$. Find the volume. If the answer has a root, write it in simplest form.",
             f"${tx(v)}$", [(f"${tx(3 * v)}$", "no-third"), (f"${tx(2 * v)}$", "whole-side", ("$OM$ нь суурийн талын хагастай тэнцүү, бүтэн талтай биш.", "$OM$ is half the side of the base, not the whole side.")), (slv, "slant-height"), (n(Q(a ** 3, 6)), "equal-legs", ("$SO = OM$ гэж үзжээ. Энэ нь $\\angle SMO = 45^\\circ$ үед л үнэн.", "This takes $SO = OM$, which is true only when $\\angle SMO = 45^\\circ$."))],
             (f"$OM = {a} : 2 = {a//2}$. $SO = OM \\cdot \\tan {th}^\\circ = {a//2} \\cdot {tan} = {tx(k)}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {tx(k)} = {tx(v)}$.", f"$OM = {a} : 2 = {a//2}$. $SO = OM \\cdot \\tan {th}^\\circ = {a//2} \\cdot {tan} = {tx(k)}$. $V = \\frac{{1}}{{3}} \\cdot {a}^2 \\cdot {tx(k)} = {tx(v)}$."),
             ("$SMO$ тэгш өнцөгт гурвалжны $OM$ катетыг эхэлж олоорой.", "Find the leg $OM$ of the right triangle $SMO$ first."), [f"Eq(simplify(Rational(1,3)*{a}**2*Rational({a},2)*tan({th}*pi/180) - {S(v)}*sqrt({m})), 0)"],
             fig=pyramid_fig(4, a, k * sqrt(m), (a, None, None), letters="SOM", extra=[seg("S", "O", dashed=True), seg("O", "M", dashed=True), seg("S", "M", color="accent"), ang("O", "S", "M", right=True)], height=210))


@C.kind("figure", 3, [6, 12, 2])
def _(a):
    v = Q(a ** 3, 12)
    h = a * sqrt(2 / 3)
    base, far = F(f"{a}^2 \\cdot \\sqrt{{3}}", 4), F(a, "\\sqrt{3}")
    return P(f"Гурвалжин суурьтай пирамидын зургаан ирмэг бүгд ${a}$. Эзэлхүүнийг хураангуй язгуур хэлбэрээр бичээрэй.", f"All six edges of a triangular pyramid are ${a}$. Give its volume in simplest radical form.",
             s_(v, 2), [(s_(3 * v, 2), "no-third"), (s_(v, 3), "slant-height", ("Хажуугийн ирмэгийг өндөр болгожээ.", "A side edge was used as the height.")), (n(Q(a ** 3, 8)), "slant-height", ("Хажуугийн нүүрийн өндрийг пирамидын өндөр болгожээ.", "The height of a side face was used as the height of the pyramid.")), (s_(a * a, 3), "area", ("Энэ нь дөрвөн нүүрийн нийт талбай.", "That is the total area of the four faces."))],
             (f"Суурийн талбай ${base} = {sr(Q(a*a, 4), 3)}$. Суурийн төвөөс түүний орой хүртэлх зай ${far}$. Пирамидын өндөр $\\sqrt{{{a*a} - {rat(Q(a*a, 3))}}} = {sr(Q(a, 3), 6)}$. $V = \\frac{{1}}{{3}} \\cdot {sr(Q(a*a, 4), 3)} \\cdot {sr(Q(a, 3), 6)} = {sr(v, 2)}$.", f"The base area is ${base} = {sr(Q(a*a, 4), 3)}$. The centre of the base is ${far}$ from each of its corners. The height of the pyramid is $\\sqrt{{{a*a} - {rat(Q(a*a, 3))}}} = {sr(Q(a, 3), 6)}$. $V = \\frac{{1}}{{3}} \\cdot {sr(Q(a*a, 4), 3)} \\cdot {sr(Q(a, 3), 6)} = {sr(v, 2)}$."),
             ("Өндөр тэгш талт суурийн төвд бууна. Төвөөс суурийн орой хүртэлх зайг олоорой.", "The height lands on the centre of the equilateral base. Find how far the centre is from a corner of the base."), [f"Eq(Rational(1,3)*sqrt(3)*{a}**2/4*sqrt({a}**2-({a}/sqrt(3))**2), {S(v)}*sqrt(2))"],
             fig=geo_fig({**{k: (a / sqrt(3) * cos(radians(t)), 0.42 * a / sqrt(3) * sin(radians(t))) for k, t in (("A", 125), ("B", 245), ("C", 5))}, "S": (0, 0.907 * h), "O": (0, 0)},
                         [seg("A", "B"), seg("B", "C", a), seg("A", "C", dashed=True), seg("S", "A"), seg("S", "B"), seg("S", "C"), seg("S", "O", dashed=True)], height=190))


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Конус", "Cones"),
         ("Радиус, өндөр, налуу өндөр гурвын аль хоёр нь мэдэгдэж байгааг эхэлж хараарай.", "See first which two of the radius, the height and the slant height are known."),
         ("Конусын эзэлхүүн, гадаргуугийн талбай, дэлгээсийг олох.", "Find the volume, the surface area and the net of a cone."),
         ("Налуу өндөр буюу байгуулагч $\\ell$ бол $r^2 + h^2 = \\ell^2$. Эзэлхүүнд $h$, хажуу гадаргууд $\\ell$ орно.", "With slant height $\\ell$, $r^2 + h^2 = \\ell^2$. The volume needs $h$, the curved surface needs $\\ell$."))


@D.kind("figure", 1, [(6, 10, 8), (9, 15, 12), (20, 29, 21)])
def _(r, l, h):
    pyth(r, h, l)
    v = Q(r * r * h, 3)
    return P(f"Зурагт суурийн радиус нь ${r}$, налуу өндөр нь ${l}$ байх конус өгөв. Эзэлхүүнийг олоорой. {PI[0]}", f"The figure shows a cone with base radius ${r}$ and slant height ${l}$. Find its volume. {PI[1]}",
             p_(v), [(p_(Q(r * r * l, 3)), "slant-height"), (p_(3 * v), "no-third"), (p_(r * l), "area", ("Энэ нь хажуу гадаргуугийн талбай.", "That is the area of the curved surface."))],
             (f"$h = \\sqrt{{{l}^2 - {r}^2}} = {h}$. $V = \\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {pi_(v)}$.", f"$h = \\sqrt{{{l}^2 - {r}^2}} = {h}$. $V = \\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {pi_(v)}$."),
             ("Эзэлхүүнд өндөр хэрэгтэй. Өгсөн хоёр уртаас өндрийг олоорой.", "The volume needs the height. Find it from the two lengths given."), [f"Eq(pi*{r}**2*sqrt({l}**2-{r}**2)/3, {S(v)}*pi)"],
             fig=cone_fig(r, h, (r, None, l)))


@D.kind("find-the-mistake", 1, [(6, 8, 10), (5, 12, 13), (9, 12, 15)])
def _(r, h, l):
    pyth(r, h, l)
    t = r * r + r * l
    return P(f"Конусын суурийн радиус ${r}$, өндөр ${h}$. Номин бүтэн гадаргуугийн талбайг $\\pi \\cdot {r}^2 + \\pi \\cdot {r} \\cdot {h} = {r*r + r*h}\\pi$ гэж олов. Алдааг засаж, зөв талбайг олоорой. {PI[0]}", f"A cone has base radius ${r}$ and height ${h}$. Nomin found its total surface area as $\\pi \\cdot {r}^2 + \\pi \\cdot {r} \\cdot {h} = {r*r + r*h}\\pi$. Correct the mistake and find the right area. {PI[1]}",
             p_(t), [(p_(r * r + r * h), "student"), (p_(r * l), "side-only"), (p_(r * r + 2 * r * l), "cylinder", ("Конусын хажуу гадаргуу $\\pi r\\ell$. Энд хоёроор илүү үржүүлжээ.", "The curved surface of a cone is $\\pi r\\ell$. An extra factor two was put in here.")), (p_(Q(r * r * h, 3)), "volume")],
             (f"Хажуу гадаргууд өндрийг биш, налуу өндрийг авна. $\\ell = \\sqrt{{{r}^2 + {h}^2}} = {l}$. $\\pi \\cdot {r}^2 + \\pi \\cdot {r} \\cdot {l} = {r*r}\\pi + {r*l}\\pi = {t}\\pi$.", f"The curved surface needs the slant height, not the height. $\\ell = \\sqrt{{{r}^2 + {h}^2}} = {l}$. $\\pi \\cdot {r}^2 + \\pi \\cdot {r} \\cdot {l} = {r*r}\\pi + {r*l}\\pi = {t}\\pi$."),
             ("$\\pi r\\ell$ томьёоны $\\ell$ нь аль урт вэ?", "Which length is the $\\ell$ in $\\pi r\\ell$?"), [f"Eq(pi*{r}**2+pi*{r}*sqrt({r}**2+{h}**2), {t}*pi)"])


@D.kind("figure", 2, [4, 6, 8])
def _(a):
    t = Q(3 * a * a, 4)
    m = a // 2
    return P(f"Конусыг орой ба суурийн диаметрийг нь дайрсан хавтгайгаар огтлоход ${a}$ талтай тэгш талт гурвалжин гарав. Конусын бүтэн гадаргуугийн талбайг олоорой. {PI[0]}", f"A plane through the top and a diameter of the base cuts a cone in an equilateral triangle with side ${a}$. Find the total surface area of the cone. {PI[1]}",
             p_(t), [(p_(Q(a * a, 2)), "side-only"), (p_(2 * a * a), "diameter"), (p_(Q(a * a, 4)), "disc", ("Энэ нь зөвхөн суурийн талбай.", "That is only the area of the base."))],
             (f"Гурвалжны суурь нь диаметр: $r = {m}$. Хажуу тал нь налуу өндөр: $\\ell = {a}$. $\\pi \\cdot {m}^2 + \\pi \\cdot {m} \\cdot {a} = {m*m}\\pi + {m*a}\\pi = {pi_(t)}$.", f"The base of the triangle is a diameter: $r = {m}$. Its other side is the slant height: $\\ell = {a}$. $\\pi \\cdot {m}^2 + \\pi \\cdot {m} \\cdot {a} = {m*m}\\pi + {m*a}\\pi = {pi_(t)}$."),
             ("Гурвалжны талууд конусын ямар уртууд вэ?", "Which lengths of the cone are the sides of the triangle?"), [f"Eq(pi*Rational({a},2)**2+pi*Rational({a},2)*{a}, {S(t)}*pi)"],
             fig=cone_fig(a / 2, a * sqrt(3) / 2, (None, None, a), extra=[polygon("A", "B", "S", fill=True), seg("A", "B", dashed=True)]))


@D.kind("figure", 2, [(3, 4), (5, 8), (6, 10)])
def _(r, l):
    t = Q(360 * r, l)
    q = F(f"{2*r}\\pi", f"{2*l}\\pi")
    return P(f"Зурагт суурийн радиус нь ${r}$, налуу өндөр нь ${l}$ байх конус өгөв. Хажуу гадаргууг нь хавтгайд дэлгэхэд сектор гарна. Секторын төв өнцөг хэдэн градус вэ?", f"The figure shows a cone with base radius ${r}$ and slant height ${l}$. Its curved surface unrolls into a flat sector. How many degrees is the central angle of the sector?",
             f"${rat(t)}^\\circ$", [(f"${rat(t/2)}^\\circ$", "half", ("Бүтэн тойрог $360^\\circ$ тул $180^\\circ$-ын биш, $360^\\circ$-ын хэсгийг авна.", "A full circle is $360^\\circ$, so take the part of $360^\\circ$, not of $180^\\circ$.")), (f"${rat(360-t)}^\\circ$", "other-part", ("Энэ нь дугуйгаас дутуу үлдсэн хэсгийн өнцөг.", "That is the angle of the part missing from the full disc.")), ("$360^\\circ$", "full", ("Бүтэн дугуйг эвхэж конус хийж болохгүй.", "A full disc cannot be rolled into a cone."))],
             (f"Секторын радиус ${l}$, нумын урт нь суурийн тойргийн урт $2\\pi \\cdot {r} = {2*r}\\pi$. ${l}$ радиустай бүтэн тойргийн урт ${2*l}\\pi$. Өнцөг ${q} \\cdot 360^\\circ = {rat(t)}^\\circ$.", f"The radius of the sector is ${l}$, and its arc is the circumference of the base, $2\\pi \\cdot {r} = {2*r}\\pi$. A full circle of radius ${l}$ is ${2*l}\\pi$ long. The angle is ${q} \\cdot 360^\\circ = {rat(t)}^\\circ$."),
             ("Секторын нум конусын аль шугамтай давхцах вэ?", "Which line of the cone does the arc of the sector become?"), [f"Eq(2*pi*{l}*{S(t)}/360, 2*pi*{r})"],
             fig=cone_fig(r, sqrt(l * l - r * r), (r, None, l)))


@D.kind("modelling", 2, [(3, 2, 5), (6, 4, 12), (Q(9, 2), 3, 8)])
def _(r, h, m):
    r, p = Q(r), Q(314, 100)
    c, v = 2 * p * r, p * r * r * h / 3
    up = lambda x: -(-x // m)
    k = up(v)
    assert v % m
    return P(f"Барилгын талбай дээр конус хэлбэртэй элсэн овоо байна. Суурийг нь тойруулан хэмжихэд ${dec(c)}$ м гарав. Өндөр нь ${h}$ м. Нэг ачаанд ${m}$ м³ багтаадаг машинаар бүх элсийг зөөхөд хамгийн цөөндөө хэдэн удаа ачих вэ? $\\pi \\approx 3.14$ гэж аваарай.", f"A pile of sand on a building site has the shape of a cone. The distance around its base is ${dec(c)}$ m and its height is ${h}$ m. A truck carries ${m}$ m³ at a time. What is the least number of loads needed to move all the sand? Take $\\pi \\approx 3.14$.",
             n(k), [(n(k - 1), "rounding", ("Энэ тооны ачаагаар бүх элс зөөгдөхгүй. Дээш нь бүхэлчилнэ.", "Some sand would be left after that many loads. Round up.")), (n(up(3 * v)), "no-third"), (n(up(4 * v)), "diameter")],
             (f"$r = {dec(c)} : (2 \\cdot 3.14) = {dec(r)}$ м. $V = \\frac{{1}}{{3}} \\cdot 3.14 \\cdot {dec(r)}^2 \\cdot {h} = {dec(v)}$ м³. ${m} \\cdot {k-1} < {dec(v)} < {m} \\cdot {k}$ тул ${k}$ удаа ачна.", f"$r = {dec(c)} : (2 \\cdot 3.14) = {dec(r)}$ m. $V = \\frac{{1}}{{3}} \\cdot 3.14 \\cdot {dec(r)}^2 \\cdot {h} = {dec(v)}$ m³. Since ${m} \\cdot {k-1} < {dec(v)} < {m} \\cdot {k}$, ${k}$ loads are needed."),
             ("Тойргийн уртаас радиусыг эхэлж олоорой.", "Find the radius from the circumference first."), [f"Eq(ceiling({S(v)}/{m}), {k})", f"Eq(Rational(314,100)*2*{S(r)}, {S(c)})", f"Eq(Rational(314,100)*{S(r)}**2*{h}/3, {S(v)})"])


@D.kind("compare", 3, [(3, 4), (6, 8), (5, 12)])
def _(a, b):
    v1, v2 = Q(a * a * b, 3), Q(b * b * a, 3)
    d = v2 - v1
    return P(f"Зурагт ${a}$ ба ${b}$ катеттай тэгш өнцөгт гурвалжин өгөв. Гурвалжныг нэг удаа нэг катетыг нь, дараа нь нөгөө катетыг нь тойруулан бүтэн эргүүлж хоёр конус гаргав. Эзэлхүүн нь хэдээр ялгаатай вэ? {PI[0]}", f"The figure shows a right triangle with legs ${a}$ and ${b}$. It is turned a full circle about one leg, and then about the other, to make two cones. What is the difference between their volumes? {PI[1]}",
             p_(d), [(p_(v1), "other-part", ("Энэ нь бага конусын эзэлхүүн.", "That is the volume of the smaller cone.")), (p_(v2), "other-part", ("Энэ нь их конусын эзэлхүүн.", "That is the volume of the larger cone.")), (p_(3 * d), "no-third"), (n(0), "equal", ("Радиус квадрат зэрэгт орох тул хоёр конусын эзэлхүүн тэнцүү биш.", "The radius is squared, so the two volumes are not equal."))],
             (f"${b}$ урттай катетыг тойруулбал $r = {a}$, $h = {b}$, $V = {pi_(v1)}$. ${a}$ урттай катетыг тойруулбал $r = {b}$, $h = {a}$, $V = {pi_(v2)}$. Ялгавар ${pi_(v2)} - {pi_(v1)} = {pi_(d)}$.", f"Turning about the leg of length ${b}$ gives $r = {a}$, $h = {b}$, $V = {pi_(v1)}$. Turning about the leg of length ${a}$ gives $r = {b}$, $h = {a}$, $V = {pi_(v2)}$. The difference is ${pi_(v2)} - {pi_(v1)} = {pi_(d)}$."),
             ("Эргэх тэнхлэг дээрх катет өндөр болно.", "The leg on the axis becomes the height."), [f"Eq(pi*{b}**2*{a}/3 - pi*{a}**2*{b}/3, {S(d)}*pi)"],
             fig=geo_fig({"A": (0, 0), "B": (b, 0), "C": (0, a)}, [seg("A", "B", b), seg("B", "C"), seg("C", "A", a), ang("A", "B", "C", right=True)], height=150))


# ---------------------------------------------------------------- E
E_ = Part("E", 2, ("Бөмбөрцөг", "Spheres"),
          ("Бүх хэмжээ радиусаас гарна. Радиусыг эхэлж олоорой.", "Everything follows from the radius. Find it first."),
          ("Бөмбөрцгийн эзэлхүүн, гадаргуугийн талбай, хавтгай огтлолыг олох.", "Find the volume, the surface area and the flat sections of a sphere."),
          ("$V = \\frac{4}{3}\\pi r^3$, гадаргуу $4\\pi r^2$.", "$V = \\frac{4}{3}\\pi r^3$ and the surface is $4\\pi r^2$."))


@E_.kind("direct", 1, [10, 14, 18])
def _(k):
    r = k // 2
    return P(f"Бөмбөрцөг хэлбэртэй бөмбөгийг хамгийн өргөн хэсгээр нь тойруулан хэмжихэд ${k}\\pi$ см гарав. Гадаргуугийн талбай нь хэдэн см² вэ? {PI[0]}", f"The distance around the widest part of a ball is ${k}\\pi$ cm. What is its surface area in cm²? {PI[1]}",
             p_(4 * r * r), [(p_(r * r), "disc"), (p_(4 * k * k), "diameter"), (p_(Q(4 * r ** 3, 3)), "volume")],
             (f"$2\\pi r = {k}\\pi$, $r = {r}$ см. $4\\pi r^2 = 4\\pi \\cdot {r*r} = {4*r*r}\\pi$ см².", f"$2\\pi r = {k}\\pi$, $r = {r}$ cm. $4\\pi r^2 = 4\\pi \\cdot {r*r} = {4*r*r}\\pi$ cm²."),
             ("Хамгийн өргөн хэсэг нь бөмбөгтэй ижил радиустай тойрог.", "The widest part is a circle with the same radius as the ball."), [f"Eq(4*pi*({k}*pi/(2*pi))**2, {4*r*r}*pi)"])


@E_.kind("reverse", 1, [(27, 3), (108, 6), (12, 2)])
def _(s, r):
    v = Q(2 * r ** 3, 3)
    return P(f"Цул хагас бөмбөрцгийн хавтгай нүүрийг оруулсан бүтэн гадаргуугийн талбай ${s}\\pi$. Эзэлхүүнийг олоорой. {PI[0]}", f"The total surface area of a solid hemisphere, with its flat face, is ${s}\\pi$. Find its volume. {PI[1]}",
             p_(v), [(p_(2 * v), "whole-ball", ("Энэ нь бүтэн бөмбөрцгийн эзэлхүүн.", "That is the volume of the whole ball.")), (p_(Q(2 * r * r, 3)), "not-cubed", ("Эзэлхүүний томьёонд радиус куб зэрэгт орно.", "The radius is cubed in the volume.")), (p_(3 * v), "no-third", ("$\\frac{2}{3}$-ын оронд $2$-оор үржүүлжээ.", "This multiplies by $2$ instead of $\\frac{2}{3}$."))],
             (f"Муруй хэсэг $2\\pi r^2$, хавтгай дугуй $\\pi r^2$, нийт $3\\pi r^2 = {s}\\pi$. $r^2 = {r*r}$, $r = {r}$. $V = \\frac{{2}}{{3}}\\pi \\cdot {r}^3 = {pi_(v)}$.", f"The curved part is $2\\pi r^2$ and the flat disc is $\\pi r^2$, together $3\\pi r^2 = {s}\\pi$. $r^2 = {r*r}$, $r = {r}$. $V = \\frac{{2}}{{3}}\\pi \\cdot {r}^3 = {pi_(v)}$."),
             ("Муруй хэсэг ба хавтгай дугуйн талбайг $r$-ээр бичээд нэмээрэй.", "Write the areas of the curved part and the flat disc with $r$, and add them."), [f"Eq(2*pi*{r}**2 + pi*{r}**2, {s}*pi)", f"Eq(Rational(1,2)*Rational(4,3)*pi*{r}**3, {S(v)}*pi)"],
             fig=sphere_fig(r, "r", half=True))


@E_.kind("find-the-mistake", 2, [(10, 2), (12, 3), (6, 1)])
def _(d, t):
    R, r = d // 2, d // 2 - t
    c = lambda x: Q(4 * x ** 3, 3)
    v = c(R) - c(r)
    return P(f"Дотроо хөндий, бөмбөрцөг хэлбэртэй шавар эдлэлийн гадна диаметр ${d}$ см, ханын зузаан ${t}$ см. Билгүүн ханын эзэлхүүнийг $\\frac{{4}}{{3}}\\pi \\cdot {t}^3$ гэж бодов. Алдааг засаж, ханын эзэлхүүн хэдэн см³ болохыг олоорой. {PI[0]}", f"A clay ornament is a hollow ball. Its outer diameter is ${d}$ cm and its wall is ${t}$ cm thick. Bilguun found the volume of the wall as $\\frac{{4}}{{3}}\\pi \\cdot {t}^3$. Correct the mistake and find the volume of the wall in cm³. {PI[1]}",
             p_(v), [(p_(c(t)), "student"), (p_(c(r)), "other-part", ("Энэ нь дотор талын хөндийн эзэлхүүн.", "That is the volume of the hollow inside.")), (p_(c(R)), "whole-ball", ("Хөндийг хасаагүй байна.", "The hollow was not taken away.")), (p_(c(d) - c(d - t)), "diameter")],
             (f"Гадна, дотор бөмбөрцгийн эзэлхүүнийг хасна. Радиусуудын ялгаврыг куб зэрэгт дэвшүүлж болохгүй. Гадна радиус ${R}$, дотор радиус ${R} - {t} = {r}$. $V = \\frac{{4}}{{3}}\\pi \\cdot {R}^3 - \\frac{{4}}{{3}}\\pi \\cdot {r}^3 = \\frac{{4}}{{3}}\\pi \\cdot {R**3 - r**3} = {pi_(v)}$.", f"Subtract the volumes of the outer and the inner ball; do not cube the difference of the radii. The outer radius is ${R}$ and the inner radius is ${R} - {t} = {r}$. $V = \\frac{{4}}{{3}}\\pi \\cdot {R}^3 - \\frac{{4}}{{3}}\\pi \\cdot {r}^3 = \\frac{{4}}{{3}}\\pi \\cdot {R**3 - r**3} = {pi_(v)}$."),
             ("Том бөмбөрцгөөс дотор талын хөндийг хасаарай.", "Take the hollow inside away from the large ball."), [f"Eq(Rational(4,3)*pi*(Rational({d},2)**3-(Rational({d},2)-{t})**3), {S(v)}*pi)"],
             fig=geo_fig({"O": (0, 0), "A": (R, 0), "B": (r, 0), "m": ((R + r) / 2, 0.11 * R)}, [circle("O", R, fill=True), circle("O", r, fill="paper"), seg("B", "A"), note("m", t)], show="O", height=160))


@E_.kind("compare", 2, [8, 27, 64])
def _(k):
    q = round(k ** (1 / 3))
    assert q ** 3 == k
    return P(f"Ижил хэмжээтэй ${k}$ мөнгөн усны дусал нийлж нэг дусал болов. Бүх дуслыг бөмбөрцөг гэж үзье. Нийт гадаргуугийн талбай нь хэд дахин багассан бэ?", f"${k}$ equal drops of mercury join into one drop. Take every drop to be a ball. How many times smaller does the total surface area become?",
             n(q), [(n(k), "count", ("Дуслын тоо биш, гадаргуугийн талбайг жишнэ.", "Compare the surface areas, not the numbers of drops.")), (n(q * q), "halfway", (f"Том дуслын гадаргуу нэг жижиг дуслынхаас ийм дахин их. Нийт талбайг ${k}$ дуслаар бодно.", f"That is how many times the surface of one small drop the large one has. Count the surface of all ${k}$ drops.")), (n(1), "unchanged", ("Эзэлхүүн хэвээр үлдэнэ. Гадаргуугийн талбай өөрчлөгдөнө.", "The volume stays the same. The surface area changes."))],
             (f"Том дуслын эзэлхүүн нэг жижиг дуслынхаас ${k}$ дахин их тул радиус нь ${q}$ дахин, гадаргуу нь ${q}^2 = {q*q}$ дахин их. Нийлэхээс өмнө ${k}$ жижиг дуслын гадаргуу байсан. ${k} : {q*q} = {q}$ дахин багассан.", f"The large drop has ${k}$ times the volume, so ${q}$ times the radius and ${q}^2 = {q*q}$ times the surface of one small drop. Before, there were ${k}$ small surfaces. ${k} : {q*q} = {q}$, so the area is ${q}$ times smaller."),
             ("Том дуслын радиус жижгийнхээс хэд дахин их вэ?", "How many times the small radius is the large one?"), [f"Eq({k}*4*pi/(4*pi*root({k},3)**2), {q})"])


@E_.kind("figure", 3, [(5, 3, 4), (13, 12, 5), (10, 6, 8)])
def _(R, d, p):
    pyth(d, p, R)
    y = d * sqrt(1 - 0.38 ** 2)  # the kit draws the equator with ry = 0.38 r
    t = p * p
    f = sphere_fig(R, more={"K": (0, y), "E": (p, y), "dl": (-0.1 * R, 0.64 * y if d > p else (y - 0.38 * p) / 2), "Rl": (0.55 * p + 0.1 * R, 0.55 * y) if d > p else (0.6 * p, 0.29 * y)}, letters="OK", extra=[*ring("K", p, 0.38, color="accent"), seg("O", "K", dashed=True), seg("K", "E", dashed=True), seg("O", "E", dashed=True), note("dl", d), note("Rl", R)], height=210)
    return P(f"${R}$ радиустай, $O$ төвтэй бөмбөрцгийг төвөөс нь ${d}$ зайд орших хавтгайгаар огтлоход $K$ төвтэй дугуй гарав. Дугуйн талбайг олоорой. {PI[0]}", f"A plane ${d}$ from the centre $O$ cuts a sphere of radius ${R}$ in a disc with centre $K$. Find the area of the disc. {PI[1]}",
             p_(t), [(p_(R * R), "whole-ball", ("Төвөөр дайраагүй огтлолын радиус бөмбөрцгийнхөөс бага.", "A section that misses the centre has a smaller radius than the sphere.")), (p_(R * R + d * d), "wrong-side", ("Бөмбөрцгийн радиус нь тэгш өнцөгт гурвалжны гипотенуз. Нэмэх биш, хасна.", "The radius of the sphere is the hypotenuse of the right triangle. Subtract, do not add.")), (p_(p), "not-squared")],
             (f"Дугуйн захын цэг, $O$, $K$ гурав тэгш өнцөгт гурвалжин үүсгэнэ. Гипотенуз нь ${R}$, нэг катет нь ${d}$. Дугуйн радиусын квадрат ${R}^2 - {d}^2 = {t}$, талбай ${t}\\pi$.", f"A point on the edge of the disc, $O$ and $K$ make a right triangle. Its hypotenuse is ${R}$ and one leg is ${d}$. The square of the disc's radius is ${R}^2 - {d}^2 = {t}$, so the area is ${t}\\pi$."),
             ("$OK$ нь огтлолын хавтгайд перпендикуляр. Дугуйн захын цэгийг $O$-той холбоорой.", "$OK$ is perpendicular to the plane. Join a point on the edge of the disc to $O$."), [f"Eq(pi*({R}**2-{d}**2), {t}*pi)"], fig=f)


def ball_box(a, b, c, d):
    """A box a wide, b deep, c high inside its ball, both seen straight on from the same direction."""
    t, e = radians(28), radians(18)  # turned, and looked at from a little above
    q = {}
    for i, (x, y, z) in enumerate([(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]):
        x, y, z = x * a / 2, y * b / 2, z * c / 2
        u, v = x * cos(t) + y * sin(t), -x * sin(t) + y * cos(t)
        q[f"v{i}"] = (u, z * cos(e) + v * sin(e))
        assert u * u + q[f"v{i}"][1] ** 2 <= d * d / 4 + 1e-9
    s = lambda i, j, **k: seg(f"v{i}", f"v{j}", **k)
    return geo_fig({"O": (0, 0), **q}, [circle("O", d / 2), s(0, 1), s(1, 2), s(0, 4), s(1, 5), s(2, 6), s(4, 5), s(5, 6), s(6, 7), s(7, 4), s(2, 3, dashed=True), s(3, 0, dashed=True), s(3, 7, dashed=True)], height=180)


@E_.kind("figure", 3, [(6, 3, 2, 7), (4, 7, 4, 9), (9, 6, 2, 11)])
def _(a, b, c, d):
    assert a * a + b * b + c * c == d * d
    return P(f"${a} \\times {b} \\times {c}$ хэмжээтэй хайрцгийн найман орой бүгд нэг бөмбөрцгийн гадаргуу дээр байна. Бөмбөрцгийн гадаргуугийн талбайг олоорой. {PI[0]}", f"All eight corners of a ${a} \\times {b} \\times {c}$ box lie on one sphere. Find the surface area of the sphere. {PI[1]}",
             p_(d * d), [(p_(4 * d * d), "diameter", ("Хайрцгийн диагональ нь радиус биш, диаметр.", "The diagonal of the box is a diameter, not a radius.")), (p_(Q(d * d, 4)), "disc"), (p_(max(a, b, c) ** 2), "edge", ("Хайрцгийн хамгийн урт ирмэг бөмбөрцгийн диаметр биш.", "The longest edge of the box is not a diameter of the sphere.")), (p_(Q(d ** 3, 6)), "volume")],
             (f"Хайрцгийн төв нь бөмбөрцгийн төв тул хайрцгийн диагональ нь диаметр: $\\sqrt{{{a}^2 + {b}^2 + {c}^2}} = {d}$. $r = {F(d, 2)}$, $4\\pi r^2 = {d}^2\\pi = {d*d}\\pi$.", f"The centre of the box is the centre of the sphere, so the diagonal of the box is a diameter: $\\sqrt{{{a}^2 + {b}^2 + {c}^2}} = {d}$. $r = {F(d, 2)}$, $4\\pi r^2 = {d}^2\\pi = {d*d}\\pi$."),
             ("Хайрцгийн эсрэг хоёр оройг холбосон диагональ бөмбөрцгийн ямар хэрчим вэ?", "What is the diagonal joining two opposite corners of the box to the sphere?"), [f"Eq(4*pi*(sqrt({a}**2+{b}**2+{c}**2)/2)**2, {d*d}*pi)"],
             fig=ball_box(a, b, c, d))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Нийлмэл биет", "Composite solids"),
          ("Биетийг танил хэсгүүдэд хуваагаад, нэмэх үү, хасах уу гэдгийг шийдээрэй.", "Split the solid into parts you know, then decide whether to add or subtract."),
          ("Нийлмэл биетийн эзэлхүүн ба гадна гадаргуугийн талбайг олох.", "Find the volume and the outside surface of a composite solid."),
          ("Эзэлхүүнийг нэмэх эсвэл хасна. Гадаргууд зөвхөн гаднаас нь гар хүрч болох талбайг тооцно.", "Volumes are added or subtracted. The surface counts only what can be touched from outside."))


@F_.kind("figure", 1, [(6, 3, 5, 10), (4, 2, 3, 6), (8, 4, 7, 12)])
def _(w, h, H, L):
    k = H - h
    tri = rat(Q(w * k, 2))
    v = (w * h + Q(w * k, 2)) * L
    return P(f"Зурагт агуулах өгөв. Хана ${h}$ м, дээврийн орой нь газраас ${H}$ м өндөр. Агуулах ${w}$ м өргөн, ${L}$ м урт, дээврийн хоёр тал ижил налуутай. Эзэлхүүн нь хэдэн м³ вэ?", f"The figure shows a storehouse. Its walls are ${h}$ m high and the top of the roof is ${H}$ m above the ground. It is ${w}$ m wide and ${L}$ m long, and both sides of the roof have the same slope. What is its volume in m³?",
             n(v), [(n(w * H * L), "no-half", ("Дээврийн доторх хэсгийг бүтэн хайрцаг гэж үзжээ. Тэр хэсэг гурвалжин суурьтай призм.", "The space under the roof was taken as a full box. That part is a triangular prism.")), (n(w * h * L), "part-missed", ("Дээврийн доторх хэсгийг нэмээгүй байна.", "The space under the roof was not added.")), (n((w * h + Q(w * H, 2)) * L), "whole-height", ("Гурвалжны өндөр нь оройн өндрөөс ханын өндрийг хассан ялгавар.", "The height of the triangle is the height of the top minus the height of the wall."))],
             (f"Урд нүүр нь ${w} \\cdot {h} = {w*h}$ талбайтай тэгш өнцөгт ба $\\frac{{1}}{{2}} \\cdot {w} \\cdot ({H} - {h}) = {tri}$ талбайтай гурвалжин. $V = ({w*h} + {tri}) \\cdot {L} = {rat(v)}$ м³.", f"The front is a rectangle of area ${w} \\cdot {h} = {w*h}$ and a triangle of area $\\frac{{1}}{{2}} \\cdot {w} \\cdot ({H} - {h}) = {tri}$. $V = ({w*h} + {tri}) \\cdot {L} = {rat(v)}$ m³."),
             ("Таван өнцөгт урд нүүрийг призмийн суурь гэж үзээрэй.", "Take the five-sided front as the base of a prism."), [f"Eq(({w}*{h} + Rational(1,2)*{w}*({H}-{h}))*{L}, {S(v)})"],
             fig=prism_fig([(0, 0), (w, 0), (w, h), (w / 2, H), (0, h)], L, labels=(w, None, None, None, h), depth_label=str(L), more={"g": (w / 2, 0), "gg": (w * 0.6, H * 0.2)}, extra=[seg("g", "P3", dashed=True, color="accent"), note("gg", H)]))


@F_.kind("find-the-mistake", 2, [(6, 2), (5, 3), (4, 1)])
def _(a, b):
    t = 6 * a * a + 4 * b * b
    m = (a - b) / 2
    q = {"k0": ob(m, m, a), "k1": ob(m + b, m, a), "k2": ob(m + b, m, a + b), "k3": ob(m, m, a + b), "k5": ob(m + b, m + b, a), "k6": ob(m + b, m + b, a + b), "k7": ob(m, m + b, a + b)}
    q["kk"] = ((q["k6"][0] + q["k7"][0]) / 2, q["k6"][1] + 0.09 * a)
    f = box_fig(a, a, a, (a, None, None), more=q, extra=[polygon("k0", "k1", "k5", "k6", "k7", "k3", fill="paper"), *[seg(f"k{i}", f"k{j}") for i, j in ((0, 1), (1, 2), (2, 3), (3, 0), (1, 5), (5, 6), (6, 2), (6, 7), (7, 3))], note("kk", b)], height=190)
    return P(f"${a}$ ирмэгтэй куб дээр ${b}$ ирмэгтэй кубыг наав. Ануужин шинэ биетийн гадаргуугийн талбайг $6 \\cdot {a}^2 + 6 \\cdot {b}^2 = {6*a*a + 6*b*b}$ гэж олов. Алдааг засаж, зөв талбайг олоорой.", f"A cube with edge ${a}$ has a cube with edge ${b}$ glued on top of it. Anujin found the surface area of the new solid as $6 \\cdot {a}^2 + 6 \\cdot {b}^2 = {6*a*a + 6*b*b}$. Correct the mistake and find the right area.",
             n(t), [(n(6 * a * a + 6 * b * b), "student"), (n(6 * a * a + 5 * b * b), "one-side", ("Наасан газарт хоёр квадрат далд орно. Зөвхөн нэгийг нь хасжээ.", "Two squares are hidden where the cubes are glued. Only one was taken away.")), (n(6 * a * a), "part-missed", ("Жижиг кубын хажуугийн нүүрүүдийг орхижээ.", "The side faces of the small cube are missing."))],
             (f"Наасан газарт жижиг кубын доод нүүр ба том кубын ижил хэмжээтэй хэсэг далд орно. $6 \\cdot {a}^2 + 6 \\cdot {b}^2 - 2 \\cdot {b}^2 = {6*a*a} + {4*b*b} = {t}$.", f"Where they are glued, the bottom of the small cube and an equal piece of the large cube are hidden. $6 \\cdot {a}^2 + 6 \\cdot {b}^2 - 2 \\cdot {b}^2 = {6*a*a} + {4*b*b} = {t}$."),
             ("Наасан газарт аль талбайнууд далд орсон бэ?", "Which areas are hidden where the cubes are glued?"), [f"Eq(6*{a}**2 + 6*{b}**2 - 2*{b}**2, {t})"], fig=f)


FORMS = [
    (("Биет нь $r$ радиустай, $2r$ өндөртэй конус ба түүний суурь дээр наасан $r$ радиустай хагас бөмбөрцгөөс тогтоно.", "A solid is made of a cone with radius $r$ and height $2r$ and a hemisphere of radius $r$ glued to its base."),
     Q(4, 3), "\\frac{1}{3}\\pi r^2 \\cdot 2r + \\frac{2}{3}\\pi r^3", "pi*r**2*2*r/3 + 2*pi*r**3/3", [(Q(2), "whole-ball", ("Хагас биш, бүтэн бөмбөрцөг нэмжээ.", "A whole ball was added, not half of one.")), (Q(8, 3), "no-third"), (Q(2, 3), "part-missed", ("Хоёр хэсгийн зөвхөн нэгийг нь тооцжээ.", "Only one of the two parts was counted."))], "+"),
    (("$r$ радиустай, $r$ өндөртэй цилиндр дээр $r$ радиустай, $2r$ өндөртэй конус тавьж нэг биет болгов.", "A cone with radius $r$ and height $2r$ stands on a cylinder with radius $r$ and height $r$, making one solid."),
     Q(5, 3), "\\pi r^2 \\cdot r + \\frac{1}{3}\\pi r^2 \\cdot 2r", "pi*r**3 + pi*r**2*2*r/3", [(Q(3), "no-third"), (Q(4, 3), "wrong-height", ("Конусын өндөр $r$ биш, $2r$.", "The height of the cone is $2r$, not $r$.")), (Q(2, 3), "part-missed", ("Цилиндрийн эзэлхүүнийг нэмээгүй байна.", "The volume of the cylinder was not added."))], "+"),
    (("$r$ радиустай, $3r$ өндөртэй цилиндр хэлбэртэй модны дээд талаас $r$ радиустай хагас бөмбөрцгийг ухаж авчээ.", "A hemisphere of radius $r$ is hollowed out of the top of a wooden cylinder with radius $r$ and height $3r$."),
     Q(7, 3), "\\pi r^2 \\cdot 3r - \\frac{2}{3}\\pi r^3", "pi*r**2*3*r - 2*pi*r**3/3", [(Q(11, 3), "added", ("Ухсан хэсгийг нэмжээ. Хасах ёстой.", "The hollow was added. It must be subtracted.")), (Q(5, 3), "whole-ball", ("Хагас биш, бүтэн бөмбөрцгийг хасжээ.", "A whole ball was taken away, not half of one.")), (Q(3), "part-missed", ("Ухсан хэсгийг хасаагүй байна.", "The hollow was not taken away."))], "-"),
]


@F_.kind("stripped-drill", 2, [0, 1, 2])
def _(i):
    st, k, w, c, wrong, sign = FORMS[i]
    f = lambda q: f"${rat(q)}\\pi r^3$"
    hint = ("Хоёр хэсгийн эзэлхүүнийг тусад нь $r$-ээр бичээд нэмээрэй.", "Write the volume of each part with $r$, then add.") if sign == "+" else ("Цилиндр ба ухсан хэсгийг тусад нь $r$-ээр бичээд хасаарай.", "Write the cylinder and the hollow with $r$, then subtract.")
    return P(f"{st[0]} {'Энэ' if sign == '+' else 'Үлдсэн'} биетийн эзэлхүүнийг $r$-ээр илэрхийлж, нэг гишүүнт хэлбэрт оруулаарай.", f"{st[1]} Write the volume of {'this solid' if sign == '+' else 'the solid that is left'} in terms of $r$ as a single simplified term.",
             f(k), [(f(q[0]), *q[1:]) for q in wrong], (f"$V = {w} = {rat(k)}\\pi r^3$.", f"$V = {w} = {rat(k)}\\pi r^3$."), hint, [f"Eq(expand({c}), {S(k)}*pi*r**3)"])


@F_.kind("modelling", 2, [(Q(12, 5), Q(7, 10), Q(3, 2), Q(5, 2)), (Q(7, 2), Q(6, 5), Q(8, 5), Q(37, 10)), (4, Q(9, 10), Q(3, 2), Q(41, 10))])
def _(r, k, w, l):
    r, k = Q(r), Q(k)
    assert r * r + k * k == l * l
    t = r * (2 * w + l)
    R = float(r)
    u = 0.11 * R
    d1, o1 = dim("k", (-1.12 * R, w), (-1.12 * R, w + k), dec(k), -1.3 * u)
    d2, o2 = dim("n", (0, -2 * u), (R, -2 * u), dec(r), u)
    f = geo_fig({"O": (0, 0), "A": (-R, 0), "B": (R, 0), "C": (R, w), "D": (-R, w), "T": (0, w), "V": (0, w + k), **d1, **d2},
                [*ring("O", R, 0.1), *ring("T", R, 0.1), seg("A", "D"), seg("B", "C", dec(w)), seg("D", "V"), seg("C", "V"), *o1, *o2], height=190)
    return P(f"Гэрийн ханыг цилиндр, дээврийг конус гэж үзье. Радиус ${dec(r)}$ м, хана ${dec(w)}$ м өндөр, дээвэр ханаас дээш ${dec(k)}$ м өндөр. Хана ба дээврийг бүрэхэд хэдэн м² эсгий орох вэ? Хаалга, тооныг тооцохгүй. {PI[0]}", f"Take the wall of a ger as a cylinder and its roof as a cone. The radius is ${dec(r)}$ m, the wall is ${dec(w)}$ m high and the roof rises another ${dec(k)}$ m above the wall. How many m² of felt cover the wall and the roof? Ignore the door and the roof ring. {PI[1]}",
             pdec(t), [(pdec(t + r * r), "hidden", ("Шалыг эсгийгээр бүрэхгүй.", "The floor is not covered.")), (pdec(r * (2 * w + k)), "slant-height", ("Дээврийн гадаргууд өндрийг биш, налуу өндрийг авна.", "The roof needs the slant height, not the height.")), (pdec(r * (2 * w + r)), "disc", ("Дээврийг хавтгай дугуй гэж үзжээ.", "The roof was taken as a flat disc."))],
             (f"Дээврийн налуу өндөр $\\sqrt{{{dec(r)}^2 + {dec(k)}^2}} = {dec(l)}$ м. Хана $2\\pi \\cdot {dec(r)} \\cdot {dec(w)} = {dec(2*r*w)}\\pi$, дээвэр $\\pi \\cdot {dec(r)} \\cdot {dec(l)} = {dec(r*l)}\\pi$. Нийт ${dec(t)}\\pi$ м².", f"The slant height of the roof is $\\sqrt{{{dec(r)}^2 + {dec(k)}^2}} = {dec(l)}$ m. The wall takes $2\\pi \\cdot {dec(r)} \\cdot {dec(w)} = {dec(2*r*w)}\\pi$ and the roof $\\pi \\cdot {dec(r)} \\cdot {dec(l)} = {dec(r*l)}\\pi$. In all ${dec(t)}\\pi$ m²."),
             ("Цилиндр ба конусын хажуу гадаргууг тусад нь олоорой.", "Find the curved surfaces of the cylinder and of the cone separately."), [f"Eq(2*pi*{S(r)}*{S(w)} + pi*{S(r)}*sqrt({S(r)}**2+{S(k)}**2), {S(t)}*pi)"], fig=f)


@F_.kind("figure", 2, [(1, 5), (2, 9), (3, 20)])
def _(r, L):
    a, u = L / 2 - r, max(0.16 * r, 0.045 * L)
    d1, o1 = dim("u", (-L / 2, -1.2 * r - u), (L / 2, -1.2 * r - u), L, u)
    f = geo_fig({"P": (-a, 0), "R": (a, 0), "p": (-a, r), "q": (a, r), "s": (a, -r), "t": (-a, -r), "c": (0, 0), "d": (0, r), "m": (0.8 * u, 0.5 * r), **d1},
                [arc("P", r, 90, 270), arc("R", r, -90, 90), seg("p", "q"), seg("s", "t"), circle("P", 0.3 * r, ry=r, dashed=True), circle("R", 0.3 * r, ry=r, dashed=True), seg("P", "R", dashed=True), seg("c", "d"), note("m", r), *o1], height=170)
    t, c = 2 * r * L, L - 2 * r
    return P(f"Хийн сав нь хоёр үзүүртээ ижил радиустай хагас бөмбөрцөг бүхий цилиндр. Радиус ${r}$ м, савны нийт урт ${L}$ м. Савны гадна талыг бүхэлд нь будна. Будах талбай хэдэн м² вэ? {PI[0]}", f"A gas tank is a cylinder with a hemisphere of the same radius at each end. The radius is ${r}$ m and the whole tank is ${L}$ m long. The outside is painted all over. How many m² are painted? {PI[1]}",
             p_(t), [(p_(t + 4 * r * r), "whole-length", ("Нийт уртыг цилиндрийн урт болгожээ. Хоёр үзүүрийн радиусыг хасна.", "The whole length was used for the cylinder. Take off one radius at each end.")), (p_(2 * r * c), "part-missed", ("Хоёр үзүүрийн хагас бөмбөрцгийг нэмээгүй байна.", "The two hemispheres were not added.")), (p_(2 * r * c + 2 * r * r), "disc", ("Үзүүрүүдийг хавтгай дугуй гэж үзжээ.", "The ends were taken as flat discs."))],
             (f"Цилиндр хэсгийн урт ${L} - 2 \\cdot {r} = {c}$ м, хажуу гадаргуу $2\\pi \\cdot {r} \\cdot {c} = {2*r*c}\\pi$. Хоёр хагас нийлээд бүтэн бөмбөрцөг: $4\\pi \\cdot {r}^2 = {4*r*r}\\pi$. Нийт ${t}\\pi$ м².", f"The cylinder is ${L} - 2 \\cdot {r} = {c}$ m long, and its curved surface is $2\\pi \\cdot {r} \\cdot {c} = {2*r*c}\\pi$. The two halves make one sphere: $4\\pi \\cdot {r}^2 = {4*r*r}\\pi$. In all ${t}\\pi$ m²."),
             ("Цилиндр хэсгийн уртыг эхэлж олоорой.", "Find the length of the cylinder first."), [f"Eq(2*pi*{r}*({L}-2*{r}) + 4*pi*{r}**2, {t}*pi)"], fig=f)


@F_.kind("figure", 3, [(4, 2), (6, 2), (5, 3)])
def _(a, b):
    m = (a - b) / 2
    pts = {"h0": (m, m), "h1": (m + b, m), "h2": (m + b, m + b), "h3": (m, m + b)}
    pts |= {f"j{i}": (pts[f"h{i}"][0] + a * DX, pts[f"h{i}"][1] + a * DY) for i in range(4)}
    pts["hb"] = (a / 2, m - 0.08 * a)
    t = 6 * a * a - 2 * b * b + 4 * a * b
    return P(f"${a}$ ирмэгтэй модон кубын урд нүүрний голоос ард нүүр хүртэл ${b}$ талтай квадрат нүхийг нэвт гаргав. Нүхний дотор талыг оруулаад гарсан биетийн гадаргуугийн талбайг олоорой.", f"A square hole with side ${b}$ is cut straight through the middle of a wooden cube with edge ${a}$, from the front face to the back face. Find the surface area of the solid, with the inside of the hole.",
             n(t), [(n(6 * a * a - 2 * b * b), "inside-missed", ("Нүхний доторх дөрвөн ханыг нэмээгүй байна.", "The four walls inside the hole were not added.")), (n(6 * a * a + 4 * a * b), "hidden", ("Урд, ард нүүрээс тайрагдсан хоёр квадратыг хасаагүй байна.", "The two squares cut from the front and back faces were not taken away.")), (n(6 * a * a), "unchanged", ("Нүх гаргахад гадаргуу өөрчлөгдөнө.", "The hole changes the surface."))],
             (f"Кубын зургаан нүүр $6 \\cdot {a}^2 = {6*a*a}$. Урд, ард нүүр тус бүрээс ${b}^2 = {b*b}$ талбай хасагдана. Нүхний дөрвөн хана тус бүр ${b} \\cdot {a} = {a*b}$. ${6*a*a} - 2 \\cdot {b*b} + 4 \\cdot {a*b} = {t}$.", f"The six faces of the cube make $6 \\cdot {a}^2 = {6*a*a}$. The front and the back lose ${b}^2 = {b*b}$ each. The four walls of the hole are ${b} \\cdot {a} = {a*b}$ each. ${6*a*a} - 2 \\cdot {b*b} + 4 \\cdot {a*b} = {t}$."),
             ("Юу алга болсон, юу шинээр нэмэгдсэнийг тус тусад нь бичээрэй.", "Write down separately what is gone and what is new."), [f"Eq(6*{a}**2 - 2*{b}**2 + 4*{a}*{b}, {t})"],
             fig=box_fig(a, a, a, (a, None, None), more=pts, extra=[seg("h0", "h1"), seg("h1", "h2"), seg("h2", "h3"), seg("h3", "h0"), note("hb", b), *[seg(f"j{i}", f"j{(i+1) % 4}", dashed=True, color="accent") for i in range(4)], *[seg(f"h{i}", f"j{i}", dashed=True, color="accent") for i in range(4)]], height=200))


@F_.kind("figure", 3, [(3, 4, 5, 6), (6, 8, 10, 10), (5, 12, 13, 15)])
def _(r, k, l, H):
    pyth(r, k, l)
    assert k < H
    t = r * r + 2 * r * H + r * l
    f = cylinder_fig(r, H, (r, H), more={"V": (0, H - k)}, extra=[seg("D", "V", dashed=True, color="accent"), seg("C", "V", dashed=True, color="accent")], height=190)
    f["geo"]["hidePoints"].append("T")
    return P(f"Радиус нь ${r}$, өндөр нь ${H}$ цилиндрийн дээд талаас ижил радиустай, ${k}$ гүнтэй конусыг ухаж авав. Үлдсэн биетийн бүтэн гадаргуугийн талбайг олоорой. {PI[0]}", f"A cone ${k}$ deep is hollowed out of the top of a cylinder with radius ${r}$ and height ${H}$. The cone has the same radius as the cylinder. Find the total surface area of the solid that is left. {PI[1]}",
             p_(t), [(p_(t + r * r), "hidden", ("Дээд дугуй байхгүй болсон. Оронд нь конусын хажуу гадаргуу үүснэ.", "The top disc is gone. The curved surface of the cone is there instead.")), (p_(r * r + 2 * r * H), "inside-missed", ("Ухсан конусын дотор талын гадаргууг нэмээгүй байна.", "The surface inside the hollow was not added.")), (p_(r * r + 2 * r * H + r * k), "slant-height", ("Конусын хажуу гадаргууд гүнийг биш, налуу өндрийг авна.", "The curved surface of the cone needs the slant height, not the depth."))],
             (f"Конусын налуу өндөр $\\sqrt{{{r}^2 + {k}^2}} = {l}$. Доод дугуй ${r*r}\\pi$, цилиндрийн хажуу гадаргуу $2\\pi \\cdot {r} \\cdot {H} = {2*r*H}\\pi$, конусын хажуу гадаргуу $\\pi \\cdot {r} \\cdot {l} = {r*l}\\pi$. Нийт ${t}\\pi$.", f"The slant height of the cone is $\\sqrt{{{r}^2 + {k}^2}} = {l}$. The bottom disc is ${r*r}\\pi$, the side of the cylinder $2\\pi \\cdot {r} \\cdot {H} = {2*r*H}\\pi$ and the side of the cone $\\pi \\cdot {r} \\cdot {l} = {r*l}\\pi$. In all ${t}\\pi$."),
             ("Гар хүрч болох гадаргуу бүрийг нэрлээрэй: доод, гадна хажуу, дотор хажуу.", "Name every surface you can touch: the bottom, the outer side, the inner side."), [f"Eq(pi*{r}**2 + 2*pi*{r}*{H} + pi*{r}*sqrt({r}**2+{k}**2), {t}*pi)"],
             fig=f)


# ---------------------------------------------------------------- G
G_ = Part("G", 2, ("Биетүүдийг жиших", "Comparing solids"),
          ("Бүх хэмжээг олох гэж бүү яараарай. Харьцаагаар бодоорой.", "Do not hurry to find every length. Think in ratios."),
          ("Төстэй ба бие биедээ багтсан биетийн эзэлхүүнийг харьцаагаар олох.", "Use ratios to compare solids that are similar or that fit inside each other."),
          ("Урт $k$ дахин өсөхөд талбай $k^2$, эзэлхүүн $k^3$ дахин өснө.", "When lengths grow $k$ times, areas grow $k^2$ times and volumes $k^3$ times."))


@G_.kind("multi-step", 1, [(2, 3, 35), (1, 2, 27), (3, 4, 182)])
def _(p, q, T):
    a = Q(T * p ** 3, p ** 3 + q ** 3)
    assert a.q == 1
    return P(f"Хоёр сав төстэй хэлбэртэй, өндрийн харьцаа нь ${p} : {q}$. Хоёр саванд нийлээд ${T}$ л ус багтана. Жижиг саванд хэдэн литр ус багтах вэ?", f"Two tanks are similar in shape, and their heights are in the ratio ${p} : {q}$. Together they hold ${T}$ litres of water. How many litres does the smaller tank hold?",
             n(a), [(n(Q(T * p, p + q)), "scale-once"), (n(Q(T * p * p, p * p + q * q)), "scale-area"), (n(T - a), "other-part", ("Энэ нь том савны багтаамж.", "That is what the larger one holds."))],
             (f"Эзэлхүүний харьцаа ${p}^3 : {q}^3 = {p**3} : {q**3}$. Жижиг нь нийтийн ${F(p**3, p**3+q**3)}$ хэсэг: ${T} \\cdot {F(p**3, p**3+q**3)} = {a}$ л.", f"The volumes are in the ratio ${p}^3 : {q}^3 = {p**3} : {q**3}$. The smaller holds ${F(p**3, p**3+q**3)}$ of the total: ${T} \\cdot {F(p**3, p**3+q**3)} = {a}$ litres."),
             ("Эзэлхүүний харьцааг эхэлж олоорой.", "Find the ratio of the volumes first."), [f"Eq(({T}-{a})*{p}**3, {a}*{q}**3)"])


@G_.kind("figure", 1, [54, 30, 45])
def _(V):
    v = Q(2 * V, 3)
    r = 3
    return P(f"Зурагт бөмбөрцөг цилиндрт багтаж, хажуу, доод, дээд талд нь хүрсэн байна. Цилиндрийн эзэлхүүн ${V}$ см³ бол бөмбөрцгийн эзэлхүүн хэдэн см³ вэ?", f"In the figure a ball fits inside a cylinder and touches its side, its bottom and its top. The volume of the cylinder is ${V}$ cm³. What is the volume of the ball in cm³?",
             n(v), [(n(Q(V, 3)), "cone", ("Гуравны нэг нь ижил суурь, өндөртэй конусынх.", "One third is the share of the cone with the same base and height.")), (n(Q(V, 2)), "guess", ("Хоёр эзэлхүүнийг $r$-ээр бичиж харьцуулаарай.", "Write both volumes with $r$ and compare them.")), (n(Q(4 * V, 3)), "too-large", ("Багтсан бөмбөрцөг цилиндрээс их байж болохгүй.", "The ball inside cannot be larger than the cylinder."))],
             (f"Цилиндрийн өндөр $2r$ тул эзэлхүүн нь $\\pi r^2 \\cdot 2r = 2\\pi r^3$. Бөмбөрцгийнх $\\frac{{4}}{{3}}\\pi r^3$. Харьцаа $\\frac{{4}}{{3}} : 2 = \\frac{{2}}{{3}}$. ${V} \\cdot \\frac{{2}}{{3}} = {rat(v)}$ см³.", f"The height of the cylinder is $2r$, so its volume is $\\pi r^2 \\cdot 2r = 2\\pi r^3$. The ball is $\\frac{{4}}{{3}}\\pi r^3$. The ratio is $\\frac{{4}}{{3}} : 2 = \\frac{{2}}{{3}}$. ${V} \\cdot \\frac{{2}}{{3}} = {rat(v)}$ cm³."),
             ("Цилиндрийн өндрийг $r$-ээр илэрхийлээрэй.", "Write the height of the cylinder with $r$."), [f"Eq({V}*(Rational(4,3)*pi)/(2*pi), {S(v)})"],
             fig=cylinder_fig(r, 2 * r, more={"I": (0, r)}, extra=[circle("I", r, color="accent"), *ring("I", r, 0.3, color="accent")], height=200))


@G_.kind("find-the-mistake", 2, [20, 10, 50])
def _(p):
    a, b = 1 + Q(p, 100), 1 - Q(p, 100)
    k = a * a * b
    r = (k - 1) * 100
    assert r > 0
    return P(f"Цилиндрийн радиусыг ${p}\\%$-иар ихэсгэж, өндрийг ${p}\\%$-иар багасгав. Сүхээ «Эзэлхүүн өөрчлөгдөхгүй» гэсэн нь буруу. Эзэлхүүн хэдэн хувиар ихэссэн бэ?", f"The radius of a cylinder is increased by ${p}\\%$ and its height is decreased by ${p}\\%$. Sukhee says, “The volume does not change.” He is wrong. By what percent does the volume increase?",
             f"${dec(r)}\\%$", [("$0\\%$", "student", ("Энэ бол Сүхээгийн хариу. Радиус квадрат зэрэгт орно.", "That is Sukhee's answer. The radius is squared.")), (f"${p}\\%$", "added", ("Хувиудыг хооронд нь нэмж, хасаж болохгүй. Хэд дахин болсныг үржүүлнэ.", "Percents are not added and subtracted. Multiply the factors.")), (f"${dec(k*100)}\\%$", "halfway", ("Энэ нь шинэ эзэлхүүн хуучны хэдэн хувь болохыг заана.", "That is what percent the new volume is of the old one."))],
             (f"$V = \\pi r^2 h$. Радиус ${dec(a)}$, өндөр ${dec(b)}$ дахин болсон тул эзэлхүүн ${dec(a)}^2 \\cdot {dec(b)} = {dec(k)}$ дахин болно. Өсөлт ${dec(r)}\\%$.", f"$V = \\pi r^2 h$. The radius is multiplied by ${dec(a)}$ and the height by ${dec(b)}$, so the volume is multiplied by ${dec(a)}^2 \\cdot {dec(b)} = {dec(k)}$. The increase is ${dec(r)}\\%$."),
             ("Радиус, өндөр тус бүр хэдээр үржигдсэнийг аравтын бутархайгаар бичээрэй.", "Write as decimals what the radius and the height are multiplied by."), [f"Eq(((1+Rational({p},100))**2*(1-Rational({p},100))-1)*100, {S(r)})"])


CLAIMS = [
    ("Хоёр хайрцгийн эзэлхүүн тэнцүү бол гадаргуугийн талбай нь тэнцүү байна.", "If two rectangular boxes have equal volumes, then their surface areas are equal.", 1,
     "$2 \\times 3 \\times 4$ ба $1 \\times 4 \\times 6$ хайрцгийн эзэлхүүн хоёулаа $24$ боловч гадаргуу нь $52$ ба $68$. Хоёр хайрцаг ижил хэмжээтэй бол гадаргуу нь тэнцэнэ.", "The boxes $2 \\times 3 \\times 4$ and $1 \\times 4 \\times 6$ both have volume $24$, but their surfaces are $52$ and $68$. Two boxes with the same measures have equal surfaces.",
     ("Эзэлхүүн нь $24$ байх хэд хэдэн хайрцгийг жишээрэй.", "Compare several boxes of volume $24$."), ["Eq(2*3*4, 1*4*6)", "Ne(2*(6+8+12), 2*(4+6+24))"]),
    ("Конус ба цилиндрийн радиус, өндөр ижил бол конусын бүтэн гадаргуу нь цилиндрийнхээс бага байна.", "If a cone and a cylinder have the same radius and height, then the total surface of the cone is smaller than that of the cylinder.", 0,
     "Конус: $\\pi r(r + \\ell)$. Цилиндр: $\\pi r(2r + 2h)$. Гурвалжны тэнцэтгэл бишээр $\\ell < r + h$ тул $r + \\ell < 2r + 2h$.", "Cone: $\\pi r(r + \\ell)$. Cylinder: $\\pi r(2r + 2h)$. By the triangle inequality $\\ell < r + h$, so $r + \\ell < 2r + 2h$.",
     ("Налуу өндөр $\\ell$-ийг $r + h$-тэй жишээрэй.", "Compare the slant height $\\ell$ with $r + h$."), ["Lt(sqrt(3**2+4**2), 3+4)", "Eq(expand((r+h)**2 - (r**2+h**2)), 2*r*h)"]),
    ("Бөмбөрцгийн радиусыг $2$ дахин ихэсгэхэд эзэлхүүн ба гадаргуугийн талбай нь ижил дахин өснө.", "When the radius of a sphere is made $2$ times as long, its volume and its surface area grow the same number of times.", 2,
     "Эзэлхүүн $2^3 = 8$ дахин, гадаргуу $2^2 = 4$ дахин өснө. Энэ нь радиус ямар байхаас хамаарахгүй.", "The volume grows $2^3 = 8$ times and the surface $2^2 = 4$ times, whatever the radius is.",
     ("Томьёо бүрд $r$ хэддүгээр зэрэгт орж байгааг хараарай.", "See to which power $r$ stands in each formula."), ["Ne(2**3, 2**2)"]),
]


@G_.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, j, w1, w2, hint, chk = CLAIMS[i]
    return P(f"«{mn}» Энэ өгүүлбэр хэзээ үнэн бэ? «Үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй.", f"“{en}” When is this true? Answer with always, sometimes or never.",
             WORDS[j], [(w, "wrong-word") for k, w in enumerate(WORDS) if k != j] + [(("тодорхойлох боломжгүй", "cannot be decided"), "wrong-word", ("Томьёогоор шалгаж болно.", "The formulas are enough to decide."))],
             (w1, w2), hint, chk)


@G_.kind("figure", 3, [54, 81, 135])
def _(V):
    r, h = 4, 6
    ex, more = [], {}
    for i, t in ((1, 2 / 3), (2, 1 / 3)):  # distance from the tip as a part of the height
        more[f"c{i}"] = (0, h * (1 - t))
        ex += ring(f"c{i}", r * t, color="accent")
    v, top, two = Q(7 * V, 27), Q(V, 27), Q(8 * V, 27)
    return P(f"Конусын өндрийг гурван тэнцүү хэсэгт хуваасан хоёр цэгийг дайруулан сууринд параллель хавтгайнууд татахад конус гурван хэсэгт хуваагдав. Конусын эзэлхүүн ${V}$ бол дунд хэсгийн эзэлхүүнийг олоорой.", f"The height of a cone is divided into three equal parts, and planes parallel to the base are drawn through the two points. They cut the cone into three pieces. The volume of the cone is ${V}$. Find the volume of the middle piece.",
             n(v), [(n(Q(V, 3)), "equal", ("Өндрүүд тэнцүү ч хэсгүүдийн өргөн өөр.", "The heights are equal, but the pieces are not equally wide.")), (n(two), "whole-top", ("Энэ нь дээд хоёр хэсгийн нийлбэр. Дээд жижиг конусыг хасна.", "That is the top two pieces together. Take away the small cone at the top.")), (n(Q(19 * V, 27)), "other-part", ("Энэ нь доод хэсэг.", "That is the bottom piece.")), (n(top), "other-part", ("Энэ нь дээд хэсэг.", "That is the top piece."))],
             (f"Дээд жижиг конус бүтэн конустай төстэй, коэффициент нь $\\frac{{1}}{{3}}$: эзэлхүүн $\\frac{{1}}{{27}} \\cdot {V} = {rat(top)}$. Дээд хоёр хэсэг нийлээд $\\frac{{2}}{{3}}$ коэффициенттой төстэй конус болно: $\\frac{{8}}{{27}} \\cdot {V} = {rat(two)}$. Дунд хэсэг ${rat(two)} - {rat(top)} = {rat(v)}$.", f"The small cone at the top is similar to the whole with factor $\\frac{{1}}{{3}}$: its volume is $\\frac{{1}}{{27}} \\cdot {V} = {rat(top)}$. The top two pieces together make a similar cone with factor $\\frac{{2}}{{3}}$: $\\frac{{8}}{{27}} \\cdot {V} = {rat(two)}$. The middle piece is ${rat(two)} - {rat(top)} = {rat(v)}$."),
             ("Дунд хэсгийг төстэй хоёр конусын ялгавар болгон үзээрэй.", "See the middle piece as the difference of two similar cones."), [f"Eq({V}*(Rational(2,3)**3-Rational(1,3)**3), {S(v)})"],
             fig=cone_fig(r, h, extra=ex, more=more))


@G_.kind("figure", 3, [(3, 4), (5, 6), (3, 9)])
def _(r, h):
    k = Q(r * r * h, 3)
    sq = {f"s{i}": (r * cos(radians(t)), 0.3 * r * sin(radians(t))) for i, t in enumerate((215, 305, 35, 125))}
    ac = lambda p, q, **kw: seg(p, q, color="accent", **kw)
    two = F("2r \\cdot 2r", 2)
    ratio = F(2, "\\pi")
    return P(f"Конусын дотор түүнтэй ижил оройтой пирамид багтжээ. Пирамидын суурь нь конусын суурийн тойрогт багтсан квадрат. Конусын эзэлхүүн ${pi_(k)}$ бол пирамидын эзэлхүүнийг олоорой.", f"A pyramid with the same top fits inside a cone. The base of the pyramid is a square inscribed in the circle of the cone's base. The volume of the cone is ${pi_(k)}$. Find the volume of the pyramid.",
             n(2 * k), [(n(4 * k), "circumscribed", ("Квадратын талыг $2r$ гэжээ. Тойрогт багтсан квадратын диагональ нь $2r$.", "The side of the square was taken as $2r$. For a square inscribed in the circle, the diagonal is $2r$.")), (n(k), "side-r", ("Квадратын талыг $r$ гэжээ. Диагональ нь $2r$ байна.", "The side of the square was taken as $r$. Its diagonal is $2r$.")), (n(6 * k), "no-third")],
             (f"Квадратын диагональ $2r$ тул талбай нь ${two} = 2r^2$. Конусын суурийн талбай $\\pi r^2$. Өндөр ижил тул эзэлхүүний харьцаа $2r^2 : \\pi r^2 = {ratio}$. ${pi_(k)} \\cdot {ratio} = {rat(2*k)}$.", f"The diagonal of the square is $2r$, so its area is ${two} = 2r^2$. The base of the cone has area $\\pi r^2$. The heights are equal, so the volumes are in the ratio $2r^2 : \\pi r^2 = {ratio}$. ${pi_(k)} \\cdot {ratio} = {rat(2*k)}$."),
             ("Суурийн хоёр талбайг $r$-ээр бичиж харьцуулаарай.", "Write the two base areas with $r$ and compare them."), [f"Eq({S(k)}*pi*(Rational(1,3)*2*{r}**2*{h})/(Rational(1,3)*pi*{r}**2*{h}), {S(2*k)})"],
             fig=cone_fig(r, h, more=sq, extra=[ac("s0", "s1"), ac("s1", "s2", dashed=True), ac("s2", "s3", dashed=True), ac("s3", "s0", dashed=True), ac("S", "s0"), ac("S", "s1"), ac("S", "s2", dashed=True), ac("S", "s3", dashed=True)], height=200))


# ---------------------------------------------------------------- H
H_ = Part("H", 3, ("Хосолсон бодлого", "Mixed problems"),
          ("Хоёр, гурван алхамтай. Юу хэвээр үлдэж байгааг хайгаарай.", "These take two or three steps. Look for what stays the same."),
          ("Хэд хэдэн биет, төстэй байдал, дэлгээсийг нэг бодлогод хослуулах.", "Combine several solids, similarity and nets in one problem."),
          ("Нэг эзэлхүүнийг хоёр янзаар бичих, эсвэл биетийг бүтэн болгож нөхөөд илүүг хасах.", "Write one volume in two ways, or complete the solid and subtract what was added."))


@H_.kind("figure", 1, [(6, 8, 4), (3, 12, 2), (9, 8, 6)])
def _(r, h, R):
    x = Q(r * r * h, 3 * R * R)
    w = r * r * h // 3
    H = max(1.35 * float(x), 0.85 * h)
    X = 1.3 * r + R + 1.5
    up = 0.1 * max(h, H, 0.6 * (r + R))
    d1, o1 = dim("h", (-r - 0.6 * up, 0), (-r - 0.6 * up, h), h, -up)
    f = geo_fig({**d1, "T": (0, h), "V": (0, 0), "A": (-r, h), "B": (r, h), "O": (X, 0), "K": (X, H), "C": (X - R, 0), "D": (X + R, 0), "E": (X + R, H), "G": (X - R, H), "a": (r / 2, h + 0.3 * r + up), "b": (X + R / 2, H + 0.3 * R + up)},
                [circle("T", r, ry=0.3 * r), seg("A", "V"), seg("B", "V"), seg("T", "B"), *o1, circle("K", R, ry=0.3 * R), seg("C", "G"), seg("D", "E"), *ring("O", R), seg("K", "E"), note("a", r), note("b", R)], height=190)
    return P(f"Радиус нь ${r}$ см, гүн нь ${h}$ см, конус хэлбэртэй аягыг усаар дүүргээд ${R}$ см радиустай, цилиндр хэлбэртэй хоосон саванд юүлэв. Цилиндр саван дахь усны гүн хэдэн см болох вэ?", f"A cup in the shape of a cone has radius ${r}$ cm and depth ${h}$ cm. It is filled with water, which is then poured into an empty cylinder of radius ${R}$ cm. How many cm deep is the water in the cylinder?",
             n(x), [(n(3 * x), "no-third"), (n(Q(r * h, 3 * R)), "not-squared", ("Радиусуудыг квадрат зэрэгт дэвшүүлээгүй байна.", "The radii were not squared.")), (n(h), "unchanged", ("Усны эзэлхүүн хэвээр, гүн нь биш.", "The volume of the water stays the same, not its depth.")), (n(Q(h, 3)), "no-radius", ("Хоёр савны радиус өөр байгааг тооцоогүй байна.", "This ignores that the two radii are different."))],
             (f"Ус $\\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {w}\\pi$ см³. Цилиндрт $x$ см гүн бол $\\pi \\cdot {R}^2 \\cdot x = {w}\\pi$, $x = {rat(x)}$.", f"The water is $\\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {h} = {w}\\pi$ cm³. If it is $x$ cm deep in the cylinder, $\\pi \\cdot {R}^2 \\cdot x = {w}\\pi$ and $x = {rat(x)}$."),
             ("Усны эзэлхүүнийг хоёр савны томьёогоор бичиж тэнцүүлээрэй.", "Write the volume of the water with both formulas and set them equal."), [f"Eq(pi*{r}**2*{h}/3, pi*{R}**2*{S(x)})"], fig=f)


@H_.kind("figure", 2, [(3, 13, 6), (4, 15, 5), (5, 14, 6)])
def _(r, a, b):
    s_h, t_h, m = 0.7 * r, 0.8 * r, r / 3  # shoulder, neck, neck radius
    neck = s_h * (r * r + r * m + m * m) / 3 + m * m * t_h
    B_ = a + b - neck / (r * r)  # the body that makes both readings true
    assert max(a, b) < B_
    same(r * r * B_ + neck, r * r * (a + b))
    H, X = B_ + s_h + t_h, 4.6 * r
    out = [(-r, 0), (r, 0), (r, B_), (m, B_ + s_h), (m, H), (-m, H), (-m, B_ + s_h), (-r, B_)]
    pts = {f"u{i}": p for i, p in enumerate(out)} | {f"d{i}": (X + x, H - y) for i, (x, y) in enumerate(out)}
    g = 0.3 * r
    pts |= {"w2": (r, a), "w3": (-r, a), "z2": (X + r, H - b), "z3": (X - r, H - b),
            "e0": (-r - g, 0), "e1": (-r - g, a), "g0": (X + r + g, H - b), "g1": (X + r + g, H), "l0": (-r - 2.6 * g, a / 2), "l1": (X + r + 2.6 * g, H - b / 2)}
    f = geo_fig(pts, [polygon("u0", "u1", "w2", "w3", fill=True, color="accent"), polygon("d4", "d5", "d6", "d7", "z3", "z2", "d2", "d3", fill=True, color="accent"),
                      *[seg(f"{c}{i}", f"{c}{(i+1) % 8}") for c in "ud" for i in range(8)],
                      seg("e0", "e1"), seg("g0", "g1"), note("l0", a), note("l1", b)], height=230)
    v = r * r * (a + b)
    return P(f"Битүү лонхны их бие нь ${r}$ см радиустай цилиндр, хүзүү нь нарийсна. Босоо үед усны гүн ${a}$ см, хөмөрсөн үед усны дээрх хоосон зай ${b}$ см. Лонхонд нийт хэдэн см³ ус багтах вэ? {PI[0]}", f"The body of a closed bottle is a cylinder of radius ${r}$ cm, and its neck is narrower. When the bottle stands, the water is ${a}$ cm deep. When it is turned upside down, the empty space above the water is ${b}$ cm high. How many cm³ of water does the whole bottle hold? {PI[1]}",
             p_(v), [(p_(r * r * a), "part-missed", ("Энэ нь зөвхөн доторх усны эзэлхүүн.", "That is only the volume of the water inside.")), (p_(r * r * b), "part-missed", ("Энэ нь зөвхөн хоосон зайн эзэлхүүн.", "That is only the volume of the empty space.")), (p_(r * r * (a - b)), "subtracted", ("Ус ба хоосон зайг нэмж бүтэн лонхыг гаргана.", "The water and the empty space add up to the whole bottle."))],
             (f"Ус $\\pi \\cdot {r}^2 \\cdot {a} = {r*r*a}\\pi$ см³. Хөмөрсөн үед хоосон зай нь цилиндр: $\\pi \\cdot {r}^2 \\cdot {b} = {r*r*b}\\pi$ см³. Лонхны багтаамж ус ба хоосон зайн нийлбэр: ${v}\\pi$ см³.", f"The water is $\\pi \\cdot {r}^2 \\cdot {a} = {r*r*a}\\pi$ cm³. Upside down, the empty space is a cylinder: $\\pi \\cdot {r}^2 \\cdot {b} = {r*r*b}\\pi$ cm³. The bottle holds the water and the empty space together: ${v}\\pi$ cm³."),
             ("Хоосон зайн эзэлхүүн хөмрөхөд өөрчлөгдөхгүй.", "The volume of the empty space does not change when the bottle is turned."), [f"Eq(pi*{r}**2*{a} + pi*{r}**2*{b}, {v}*pi)"], fig=f)


@H_.kind("figure", 2, [(6, 3, 8), (9, 6, 4), (6, 2, 6)])
def _(R, r, h):
    x = Q(r * h, R - r)
    big_, small = Q(R * R) * (x + h) / 3, Q(r * r) * x / 3
    v = big_ - small
    up = 0.09 * (h + 0.3 * R)
    d1, o1 = dim("h", (-R - up, 0), (-R - up, h), h, -up)
    f = cone_fig(R, h, (R, None, None), top=r, extra=[note("tt", r), seg("T", "C", dashed=True), *o1], more={"tt": (r / 2, h + 0.3 * r + up), **d1}, height=200)
    sim = F("x", f"x + {h}")
    return P(f"Конусын дээд хэсгийг сууринд параллель хавтгайгаар тайрав. Үлдсэн биетийн доод радиус ${R}$, дээд радиус ${r}$, өндөр ${h}$. Эзэлхүүнийг олоорой. {PI[0]}", f"The top of a cone is cut off by a plane parallel to the base. The solid that is left has bottom radius ${R}$, top radius ${r}$ and height ${h}$. Find its volume. {PI[1]}",
             p_(v), [(p_(big_), "whole", ("Энэ нь бүтэн конус. Тайрсан хэсгийг хасна.", "That is the whole cone. Take away the part cut off.")), (p_(Q(R + r, 2) ** 2 * h), "average", ("Дундаж радиустай цилиндрийн эзэлхүүн үүнтэй тэнцүү биш.", "A cylinder with the average radius does not have the same volume.")), (p_(Q((R * R - r * r) * h, 3)), "wrong-height", ("Хоёр конусын өндөр өөр. Бүтэн ба тайрсан конусын өндрийг тусад нь олно.", "The two cones have different heights. Find the height of each one."))],
             (f"Тайрсан конусын өндөр $x$ бол төстэй гурвалжнаас ${sim} = {F(r, R)}$, $x = {rat(x)}$. Бүтэн конусын өндөр ${rat(x+h)}$. $V = \\frac{{1}}{{3}}\\pi \\cdot {R}^2 \\cdot {rat(x+h)} - \\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {rat(x)} = {pi_(big_)} - {pi_(small)} = {pi_(v)}$.", f"Let the cone cut off have height $x$. By similar triangles ${sim} = {F(r, R)}$, so $x = {rat(x)}$. The whole cone is ${rat(x+h)}$ high. $V = \\frac{{1}}{{3}}\\pi \\cdot {R}^2 \\cdot {rat(x+h)} - \\frac{{1}}{{3}}\\pi \\cdot {r}^2 \\cdot {rat(x)} = {pi_(big_)} - {pi_(small)} = {pi_(v)}$."),
             ("Тайрсан хэсгийг буцааж нөхөөд, өндрийг нь төстэй гурвалжнаар олоорой.", "Put the missing top back and find its height with similar triangles."), [f"Eq(pi*{h}*({R}**2+{R}*{r}+{r}**2)/3, {S(v)}*pi)"], fig=f)


@H_.kind("figure", 3, [(15, 20, 25), (3, 4, 5), (6, 8, 10)])
def _(a, b, c):
    pyth(a, b, c)
    v = Q(a * a * b * b, 3 * c)
    x, y = Q(a * a, c), Q(a * b, c)
    sq = f"{y}^2" if y.q == 1 else f"\\left({rat(y)}\\right)^2"
    ab = F(f"{a} \\cdot {b}", c)
    f = geo_fig({"A": (0, 0), "B": (c, 0), "C": (x, y), "D": (x, -y), "e": (-0.12 * c, 0), "g": (1.12 * c, 0)},
                [seg("A", "C", a), seg("C", "B", b), seg("e", "g", dashed=True), seg("A", "B"), ang("C", "A", "B", right=True), seg("A", "D", dashed=True), seg("D", "B", dashed=True)], height=170)
    return P(f"${a}$ ба ${b}$ катеттай тэгш өнцөгт гурвалжныг гипотенузыг нь тойруулан бүтэн эргүүлэв. Зурагт эргэх тэнхлэг ба биетийн хүрээг үзүүлэв. Үүссэн биетийн эзэлхүүнийг олоорой. {PI[0]}", f"A right triangle with legs ${a}$ and ${b}$ is turned a full circle about its hypotenuse. The figure shows the axis and the outline of the solid. Find the volume of the solid. {PI[1]}",
             p_(v), [(p_(Q(a * a * b, 3)), "other-axis", (f"Энэ нь ${b}$ урттай катетыг тойруулахад гарах биет.", f"That is the solid made by turning about the leg of length ${b}$.")), (p_(Q(b * b * a, 3)), "other-axis", (f"Энэ нь ${a}$ урттай катетыг тойруулахад гарах биет.", f"That is the solid made by turning about the leg of length ${a}$.")), (p_(3 * v), "no-third")],
             (f"Гипотенуз ${c}$. Түүнд буулгасан өндөр ${ab} = {rat(y)}$ нь хоёр конусын нийтлэг радиус. Конусуудын өндрийн нийлбэр ${c}$. $V = \\frac{{1}}{{3}}\\pi \\cdot {sq} \\cdot {c} = {pi_(v)}$.", f"The hypotenuse is ${c}$. The height to it, ${ab} = {rat(y)}$, is the common radius of two cones. Their heights add up to ${c}$. $V = \\frac{{1}}{{3}}\\pi \\cdot {sq} \\cdot {c} = {pi_(v)}$."),
             ("Биет нь нэг суурьтай хоёр конус. Радиус нь гипотенузад буулгасан өндөр.", "The solid is two cones on one base. The radius is the height to the hypotenuse."), [f"Eq(pi*({a}*{b}/sqrt({a}**2+{b}**2))**2*sqrt({a}**2+{b}**2)/3, {S(v)}*pi)"], fig=f)


@H_.kind("figure", 3, [(54, 2, 1), (48, 1, 2), (75, 3, 2)])
def _(V, p, q):
    r = Q(2 * V, 3)
    H, t = 5.0, p / (p + q)
    b = {"A": (0, 0), "B": (2.4, -1.4), "C": (5.4, 0.3)}
    pts = {**b, **{k + "₁": (x, y + H) for k, (x, y) in b.items()}, "M": (0, H * t)}
    ac = lambda x, y, **kw: seg(x, y, color="accent", **kw)
    f = geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("A", "C", dashed=True), seg("A₁", "B₁"), seg("B₁", "C₁"), seg("A₁", "C₁"), seg("A", "A₁"), seg("B", "B₁"), seg("C", "C₁"),
                      ac("M", "B"), ac("M", "B₁"), ac("M", "C", dashed=True), ac("M", "C₁", dashed=True)], show=list(pts), height=240)
    return P(f"$ABCA_1B_1C_1$ гурвалжин суурьтай призмийн эзэлхүүн ${V}$. $AA_1$ ирмэг дээр $AM : MA_1 = {p} : {q}$ байх $M$ цэг авав. $M$ оройтой, $BCC_1B_1$ суурьтай пирамидын эзэлхүүнийг олоорой.", f"The volume of the triangular prism $ABCA_1B_1C_1$ is ${V}$. The point $M$ on the edge $AA_1$ has $AM : MA_1 = {p} : {q}$. Find the volume of the pyramid with top $M$ and base $BCC_1B_1$.",
             n(r), [(n(Q(V, 3)), "other-part", ("Энэ нь үлдсэн хоёр пирамидын нийлбэр.", "That is the sum of the other two pyramids.")), (n(Q(V, 2)), "guess", ("Призмээс $MABC$ ба $MA_1B_1C_1$ пирамидыг хасаж үзээрэй.", "Try taking the pyramids $MABC$ and $MA_1B_1C_1$ away from the prism.")), (n(V - Q(V * p, 3 * (p + q))), "one-side", ("Зөвхөн $MABC$ пирамидыг хасжээ. $MA_1B_1C_1$ пирамидыг бас хасна.", "Only the pyramid $MABC$ was taken away. Take away $MA_1B_1C_1$ as well."))],
             (f"$MABC$ ба $MA_1B_1C_1$ пирамидын суурь тэнцүү, өндрийн нийлбэр нь призмийн өндөр. Иймд хоёулаа нийлээд призмийн $\\frac{{1}}{{3}}$ буюу ${rat(Q(V, 3))}$. Үлдсэн нь ${V} - {rat(Q(V, 3))} = {rat(r)}$. $M$ цэгийн байрлал нөлөөлөхгүй.", f"The pyramids $MABC$ and $MA_1B_1C_1$ have equal bases, and their heights add up to the height of the prism. Together they are $\\frac{{1}}{{3}}$ of the prism, ${rat(Q(V, 3))}$. What is left is ${V} - {rat(Q(V, 3))} = {rat(r)}$. The place of $M$ does not matter."),
             ("Призмийн үлдсэн хэсгийг $MABC$ ба $MA_1B_1C_1$ пирамид болгож үзээрэй.", "See the rest of the prism as the pyramids $MABC$ and $MA_1B_1C_1$."), [f"Eq({V} - Rational({p},{p+q})*{V}/3 - Rational({q},{p+q})*{V}/3, {S(r)})"], fig=f)


@H_.kind("figure", 3, [(2, 1, 4, 5), (5, 3, 15, 17), (4, 2, 8, 10)])
def _(a, b, c, d):
    pyth(a + b, c, d)
    o1, o2 = (a + c) ** 2 + b * b, (b + c) ** 2 + a * a
    assert min(o1, o2) > d * d
    return P(f"Хайрцгийн хэмжээ $AB = {a}$, $BC = {b}$, $AA_1 = {c}$. Шоргоолж хайрцгийн гадаргуугаар $A$-аас $C_1$ хүртэл мөлхөнө. Хамгийн богино замын уртыг олоорой.", f"A box has $AB = {a}$, $BC = {b}$ and $AA_1 = {c}$. An ant walks on the surface of the box from $A$ to $C_1$. Find the length of its shortest path.",
             n(d), [(root(a * a + b * b + c * c), "inside", ("Энэ нь хайрцгийн дотуур гарах диагональ. Шоргоолж гадаргуугаар явна.", "That is the diagonal through the inside. The ant stays on the surface.")), (n(a + b + c), "edges", ("Ирмэгээр явах зам хамгийн богино биш.", "The path along the edges is not the shortest.")), (root(o1), "other-net", ("Өөр хоёр нүүрийг дэлгэвэл үүнээс богино зам гарна.", "Unfolding another pair of faces gives a shorter path."))],
             (f"Урд ба баруун хажуугийн нүүрийг нэг хавтгайд дэлгэвэл талууд нь ${a} + {b} = {a+b}$ ба ${c}$ тэгш өнцөгт гарна. Диагональ нь $\\sqrt{{{a+b}^2 + {c}^2}} = {d}$. Бусад хос нүүрээр дамжих зам $\\sqrt{{{o1}}}$ ба $\\sqrt{{{o2}}}$ нь үүнээс урт.", f"Unfold the front and right faces into one rectangle with sides ${a} + {b} = {a+b}$ and ${c}$. Its diagonal is $\\sqrt{{{a+b}^2 + {c}^2}} = {d}$. The paths over the other pairs of faces, $\\sqrt{{{o1}}}$ and $\\sqrt{{{o2}}}$, are longer."),
             ("Зэргэлдээ хоёр нүүрийг хавтгайд дэлгэхэд зам шулуун хэрчим болно. Боломж бүрийг жишээрэй.", "Unfold two neighbouring faces and the path becomes a straight segment. Compare every way."), [f"Eq(Min(sqrt(({a}+{b})**2+{c}**2), sqrt(({a}+{c})**2+{b}**2), sqrt(({b}+{c})**2+{a}**2)), {d})"],
             fig=box_fig(a, b, c, letters=BOX8, height=240))


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Энд нэмэлт байгуулалт эсвэл шинэ өнцгөөс харах хэрэгтэй.", "These need an extra line or a new way of looking."),
          ("Эзэлхүүн, гадаргуу, төстэй байдлыг хослуулсан хүнд бодлого бодох.", "Solve hard problems that join volume, surface area and similarity."),
          ("Нэг хэмжигдэхүүнийг хоёр янзаар илэрхийлээд тэнцүүлээрэй.", "Write one quantity in two ways and set them equal."))


@X_.kind("figure", 3, [(6, 3, 2, 44, 7), (4, 4, 7, 60, 9), (9, 6, 2, 68, 11)])
def _(a, b, c, L, d):
    assert 4 * (a + b + c) == L and a * a + b * b + c * c == d * d
    s, m = d * d, L // 4
    t = m * m - s
    return P(f"Хайрцгийн арван хоёр ирмэгийн уртын нийлбэр ${L}$, эсрэг хоёр оройг холбосон диагональ ${d}$. Гадаргуугийн талбайг олоорой. Зураг масштабгүй.", f"The twelve edges of a rectangular box add up to ${L}$, and the diagonal joining two opposite corners is ${d}$. Find the surface area. The figure is not to scale.",
             n(t), [(n(m * m), "halfway", ("Энэ нь ирмэгүүдийн нийлбэр $a + b + c$-ийн квадрат. Үүнээс диагоналийн квадратыг хасна.", "That is the square of the sum of the edges $a + b + c$. Take away the square of the diagonal.")), (n(m * m + s), "sign", ("Диагоналийн квадратыг нэмэх биш, хасна.", "The square of the diagonal is subtracted, not added.")), (n(Q(t, 2)), "half", ("Энэ нь гурван өөр нүүрний талбайн нийлбэр. Гадаргуу үүнээс хоёр дахин их.", "That is the sum of three different faces. The surface is twice as much."))],
             (f"Ирмэгүүд $a$, $b$, $c$ бол $a + b + c = {L} : 4 = {m}$, $a^2 + b^2 + c^2 = {d}^2 = {s}$. $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$ тул гадаргуугийн талбай ${m*m} - {s} = {t}$.", f"Let the edges be $a$, $b$, $c$. Then $a + b + c = {L} : 4 = {m}$ and $a^2 + b^2 + c^2 = {d}^2 = {s}$. Since $(a + b + c)^2 = a^2 + b^2 + c^2 + 2(ab + bc + ca)$, the surface area is ${m*m} - {s} = {t}$."),
             ("Ирмэгүүдийг $a$, $b$, $c$ гэж тэмдэглээд $(a + b + c)^2$-ийг задлаарай.", "Call the edges $a$, $b$, $c$ and expand $(a + b + c)^2$."), [f"Eq(({L}/4)**2 - {d}**2, 2*({a}*{b}+{b}*{c}+{c}*{a}))", f"Eq({m}**2-{s}, {t})"],
             fig=box_fig(5, 4, 3, extra=[seg("P0", "Q2", dashed=True, color="accent")]))


@X_.kind("figure", 3, [6, 3, 9])
def _(a):
    v, one = Q(a ** 3, 3), Q(a ** 3, 6)
    base = F(f"{a}^2", 2)
    ac = lambda x, y, **kw: seg(x, y, color="accent", **kw)
    return P(f"$ABCDA_1B_1C_1D_1$ куб ${a}$ ирмэгтэй. $A$, $C$, $B_1$, $D_1$ оройтой пирамидын эзэлхүүнийг олоорой.", f"The cube $ABCDA_1B_1C_1D_1$ has edge ${a}$. Find the volume of the pyramid with corners $A$, $C$, $B_1$ and $D_1$.",
             n(v), [(n(one), "one-corner", ("Энэ нь кубаас тайрагдах нэг булангийн эзэлхүүн.", "That is the volume of one corner cut off the cube.")), (n(Q(a ** 3, 2)), "guess", ("Кубаас тайрагдах булангуудыг тоолоорой.", "Count the corners that are cut off the cube.")), (n(Q(2 * a ** 3, 3)), "other-part", ("Энэ нь пирамидын гадна үлдэх хэсэг.", "That is the part of the cube outside the pyramid."))],
             (f"Кубаас $B$, $D$, $A_1$, $C_1$ оройн дөрвөн булан тайрагдана. Булан бүр $\\frac{{1}}{{3}} \\cdot {base} \\cdot {a} = {rat(one)}$. $V = {a}^3 - 4 \\cdot {rat(one)} = {rat(v)}$.", f"Four corners of the cube are cut off, at $B$, $D$, $A_1$ and $C_1$. Each is $\\frac{{1}}{{3}} \\cdot {base} \\cdot {a} = {rat(one)}$. $V = {a}^3 - 4 \\cdot {rat(one)} = {rat(v)}$."),
             ("Пирамидын гадна кубын ямар хэсгүүд үлдэхийг хараарай.", "Look at the parts of the cube outside the pyramid."), [f"Eq(Abs(Matrix([[{a},{a},0],[{a},0,{a}],[0,{a},{a}]]).det())/6, {S(v)})"],
             fig=box_fig(a, a, a, letters=BOX8, extra=[ac("P0", "P2"), ac("P2", "Q1"), ac("P2", "Q3"), ac("P0", "Q1", dashed=True), ac("P0", "Q3", dashed=True), ac("Q1", "Q3", dashed=True)], height=230))


@X_.kind("figure", 3, [(6, 8, 10), (5, 12, 13), (8, 15, 17)])
def _(r, h, l):
    pyth(r, h, l)
    x = Q(r * h, r + l)
    same((h - x) * r / l, x)  # the ball touches the side
    return P(f"Суурийн радиус нь ${r}$, өндөр нь ${h}$ байх конусын дотор суурь ба хажуу гадаргууд нь хүрсэн бөмбөрцөг багтжээ. Бөмбөрцгийн радиусыг олоорой.", f"A ball fits inside a cone with base radius ${r}$ and height ${h}$ and touches the base and the curved surface all around. Find the radius of the ball.",
             n(x), [(n(Q(h, 2)), "half", ("Бөмбөрцөг конусын оройд хүрэхгүй.", "The ball does not reach the top of the cone.")), (n(Q(h, 3)), "centroid", ("Энэ нь огтлол нь тэгш талт гурвалжин байх үед л үнэн.", "That is true only when the section is an equilateral triangle.")), (n(Q(r * h, l)), "wrong-distance", ("Энэ нь суурийн төвөөс хажуу гадаргуу хүртэлх зай.", "That is the distance from the centre of the base to the side."))],
             (f"Орой ба суурийн төвийг дайрсан огтлол нь ${2*r}$ суурьтай, ${h}$ өндөртэй гурвалжин. Хажуу талууд нь $\\sqrt{{{r}^2 + {h}^2}} = {l}$. Бөмбөрцгийн радиус $x$ нь энэ гурвалжинд багтсан тойргийн радиус. Талбайг хоёр янзаар бичвэл $\\frac{{1}}{{2}} \\cdot {2*r} \\cdot {h} = \\frac{{1}}{{2}} \\cdot ({2*r} + {l} + {l}) \\cdot x$. $x = {rat(x)}$.", f"The section through the top and the centre of the base is a triangle with base ${2*r}$ and height ${h}$. Its equal sides are $\\sqrt{{{r}^2 + {h}^2}} = {l}$. The radius $x$ of the ball is the radius of the circle inscribed in it. Write the area in two ways: $\\frac{{1}}{{2}} \\cdot {2*r} \\cdot {h} = \\frac{{1}}{{2}} \\cdot ({2*r} + {l} + {l}) \\cdot x$. $x = {rat(x)}$."),
             ("Оройг дайрсан огтлолд гурвалжинд багтсан тойрог гарна.", "The section through the top shows a circle inscribed in a triangle."), [f"Eq(({h}-{S(x)})*{r}/sqrt({r}**2+{h}**2), {S(x)})"],
             fig=cone_fig(r, h, more={"I": (0, float(x))}, extra=[circle("I", float(x), color="accent"), seg("A", "B", dashed=True)], height=210))


@X_.kind("figure", 3, [3, 6, 12])
def _(a):
    k = Q(a, 3)
    v = Q(a ** 3, 6)
    base, tri = F(f"{a}^2", 2), sr(Q(a * a, 2), 3)
    return P(f"$ABCDA_1B_1C_1D_1$ куб ${a}$ ирмэгтэй. $B$ оройгоос $AB_1C$ хавтгай хүртэлх зайг хураангуй язгуур хэлбэрээр бичээрэй.", f"The cube $ABCDA_1B_1C_1D_1$ has edge ${a}$. Give the distance from the corner $B$ to the plane $AB_1C$ in simplest radical form.",
             s_(k, 3), [(s_(3 * k, 3), "diagonal", ("Энэ нь кубын диагоналийн урт.", "That is the length of the diagonal of the cube.")), (s_(Q(a, 2), 2), "face", ("Энэ нь $B$-ээс $AC$ шулуун хүртэлх зай.", "That is the distance from $B$ to the line $AC$.")), (s_(Q(a, 2), 3), "halfway", ("Энэ нь $B$-ээс кубын төв хүртэлх зай.", "That is the distance from $B$ to the centre of the cube."))],
             (f"$BAB_1C$ пирамидын эзэлхүүн $\\frac{{1}}{{3}} \\cdot {base} \\cdot {a} = {rat(v)}$. $AB_1C$ нь ${sr(a, 2)}$ талтай тэгш талт гурвалжин, талбай нь ${tri}$. Зай $x$ бол $\\frac{{1}}{{3}} \\cdot {tri} \\cdot x = {rat(v)}$, $x = {sr(k, 3)}$.", f"The volume of the pyramid $BAB_1C$ is $\\frac{{1}}{{3}} \\cdot {base} \\cdot {a} = {rat(v)}$. $AB_1C$ is an equilateral triangle with side ${sr(a, 2)}$ and area ${tri}$. If the distance is $x$, then $\\frac{{1}}{{3}} \\cdot {tri} \\cdot x = {rat(v)}$ and $x = {sr(k, 3)}$."),
             ("$BAB_1C$ пирамидын эзэлхүүнийг хоёр өөр сууриар бичээрэй.", "Write the volume of the pyramid $BAB_1C$ with two different bases."), [f"Eq(Rational(1,3)*sqrt(3)/4*(sqrt(2)*{a})**2*{S(k)}*sqrt(3), Rational({a}**3,6))"],
             fig=box_fig(a, a, a, letters=BOX8, extra=[seg("P0", "P2", color="accent"), seg("P2", "Q1", color="accent"), seg("P0", "Q1", color="accent", dashed=True)], height=230))


@X_.kind("figure", 3, [12, 10, 16])
def _(h):
    r = 0.55 * h
    m = r / 2
    f = cone_fig(r, h, (None, None, None), more={"K": (0, h / 2), "L": (-m, h / 2), "N": (m, h / 2), "e0": (1.15 * r, 0), "e1": (1.15 * r, h), "f0": (1.08 * r, 0), "f1": (1.22 * r, 0), "g0": (1.08 * r, h), "g1": (1.22 * r, h)},
                 extra=[polygon("A", "B", "N", "L", fill=True, color="accent"), arc("K", m, 180, 360, ry=0.3 * m, color="accent"), arc("K", m, 0, 180, ry=0.3 * m, color="accent"), seg("e0", "e1", h), seg("f0", "f1"), seg("g0", "g1")], height=190)
    cb = F("\\sqrt[3]{7}", 2)
    return P(f"Конус хэлбэртэй битүү сав суурь дээрээ зогсож байхад ус нь өндрийн хагаст хүрчээ. Савны өндөр ${h}$ см. Савыг оройг нь доош харуулан босгоход усны гүн хэдэн см болох вэ? Хариуг куб язгууртай бичээрэй.", f"A closed tank in the shape of a cone stands on its base, and the water reaches half of its height. The tank is ${h}$ cm high. It is turned to stand with its point down. How many cm deep is the water now? Write the answer with a cube root.",
             s_(Q(h, 2), 7, 3), [(n(Q(h, 2)), "unchanged", ("Конус дээшээ нарийсах тул хагас өндөрт хүрсэн ус савны хагас биш.", "The cone gets narrower upwards, so water to half of the height does not fill half of the tank.")), (n(Q(7 * h, 8)), "scale-once", ("Эзэлхүүний харьцаанаас өндрийн харьцаанд шилжихдээ куб язгуур авна.", "To pass from the ratio of volumes to the ratio of heights, take the cube root.")), (s_(Q(h, 2), 4, 3), "half-full", ("Савны эзэлхүүний яг хагас нь устай гэж үзжээ.", "This takes the tank to be exactly half full."))],
             (f"Хоосон хэсэг нь бүтэн конустай төстэй, коэффициент нь $\\frac{{1}}{{2}}$ тул савны $\\frac{{1}}{{8}}$ хэсэг хоосон, $\\frac{{7}}{{8}}$ хэсэг нь ус. Орой нь доош харахад ус өөрөө төстэй конус болно. Гүн $x$ бол $\\left({F('x', h)}\\right)^3 = \\frac{{7}}{{8}}$, $x = {h} \\cdot {cb} = {sr(Q(h, 2), 7, 3)}$.", f"The empty part is similar to the whole cone with factor $\\frac{{1}}{{2}}$, so $\\frac{{1}}{{8}}$ of the tank is empty and $\\frac{{7}}{{8}}$ is water. With the point down, the water itself is a similar cone. If its depth is $x$, then $\\left({F('x', h)}\\right)^3 = \\frac{{7}}{{8}}$ and $x = {h} \\cdot {cb} = {sr(Q(h, 2), 7, 3)}$."),
             ("Хоосон хэсэг савны ямар хэсэг болохыг эхэлж олоорой.", "Find first what part of the tank is empty."), [f"Eq(({S(Q(h, 2))}*root(7,3)/{h})**3, 1-Rational(1,2)**3)"], fig=f)


PARTS = [A, B, C, D, E_, F_, G_, H_, X_]
