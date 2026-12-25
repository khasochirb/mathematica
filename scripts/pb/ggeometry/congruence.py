# -*- coding: utf-8 -*-
"""Geometry · Triangles and congruence.

Skill: find angles and sides of a triangle from the angle sum, the exterior
angle, the triangle inequality and the isosceles theorem, and prove two
triangles congruent (SSS, SAS, ASA, AAS, HL) to carry a length or an angle
from one to the other.
What goes wrong: the interior angle next to the exterior one is added, only
one pair of sides is tested, the letters are paired in the wrong order, the
angle of SAS is not between the sides, SSA and AAA are trusted, equal parts are
used before the congruence is proved, the apex angle is taken for a base angle.
Can do it: see two congruent triangles inside an unfamiliar figure, give the
reason, and chain that with angle facts to a length or an angle.

Every figure is computed from its data and asserted to satisfy them.
"""
from math import acos, atan2, cos, degrees, hypot, radians, sin

from bank_kit import WHY, P, Part, Q, W, ang, geo_fig, plane, polygon, pt, rat, seg, table

UNIT, PREFIX = "triangles-and-congruence", "geo-cg"
TITLE = ("Гурвалжин ба тэнцүү байдал", "Triangles & Congruence")
BLURB = ("Гурвалжны өнцгийн нийлбэр ба гадаад өнцөг, гурвалжны тэнцэтгэл биш, тэнцүү гурвалжны шалгуурууд (ТТТ, ТӨТ, ӨТӨ, ӨӨТ, ГК), баталгаа, адил хажуут ба адил талт гурвалжин.",
         "The angle sum and exterior angles, the triangle inequality, the congruence tests (SSS, SAS, ASA, AAS, HL), proofs, and isosceles and equilateral triangles.")
MASTERY = {
    "skill": ("Гурвалжны өнцөг, талыг олж, хоёр гурвалжин тэнцүүг шалгуураар баталж, харгалзах хэсгийг нь ашиглана.",
              "Find angles and sides of triangles, prove two triangles congruent with a test, and use their corresponding parts."),
    "mistakes": [
        ("Гадаад өнцгийг олохдоо түүнтэй хамар дотоод өнцгийг нэмэх.", "Adding the interior angle next to the exterior angle."),
        ("Тэнцүү гурвалжны оройг буруу дарааллаар харгалзуулах.", "Pairing the corners of congruent triangles in the wrong order."),
        ("Хоёр талын хооронд биш өнцгөөр ТӨТ шалгуур хэрэглэх.", "Using SAS with an angle that is not between the two sides."),
        ("Гурвалжнууд тэнцүүг батлахаас өмнө харгалзах хэсгийг нь тэнцүү гэж авах.", "Using corresponding parts before the triangles are proved congruent."),
        ("Адил хажуут гурвалжны оройн өнцгийг суурийн өнцөгтэй тэнцүүлэх.", "Setting the vertex angle of an isosceles triangle equal to a base angle."),
    ],
    "canDo": ("Шинэ зургаас тэнцүү гурвалжнуудыг олж, шалтгааныг нь хэлж, өнцөг эсвэл хэрчмийг олно.",
              "Find congruent triangles in a new figure, give the reason, and use them to find an angle or a length."),
}
WHY.update({
    "next": ("Энэ нь асуусан өнцгийн хамар өнцөг. Хоёулаа нийлээд $180^\\circ$ болно.", "That is the angle next to the one asked for. Together they make $180^\\circ$."),
    "other-angle": ("Энэ нь зургийн өөр өнцгийн хэмжээ.", "That is the size of another angle in the figure."),
    "x-only": ("Энэ нь $x$-ийн утга. Асуусан хэмжээг олохын тулд орлуулах үлджээ.", "That is the value of $x$. It still has to be put in to get what is asked."),
    "one-of-two": ("Өөр нэг утга бас тохирно.", "Another value fits as well."),
    "strict": ("Тэнцүү үед гурвалжин биш, хэрчим болно.", "When the lengths are equal the figure is flat, not a triangle."),
    "one-side": ("Хоёр нөхцөлийн зөвхөн нэгийг нь ашигласан байна.", "Only one of the two conditions was used."),
    "order": ("Энэ дараалалд тэнцүү талууд харгалзахгүй байна.", "In this order the equal sides do not match."),
    "wrong-pair": ("Эдгээр хэсэг харгалзахгүй.", "These parts do not correspond."),
    "test": ("Зурагт тэмдэглэсэн хэсгүүд энэ шалгуурт тохирохгүй.", "The parts marked in the figure do not fit this test."),
})
MN5 = "ТТТ, ТӨТ, ӨТӨ, ӨӨТ, ГК"
EN5 = "SSS, SAS, ASA, AAS, HL"
T = {"SSS": ("ТТТ", "SSS"), "SAS": ("ТӨТ", "SAS"), "ASA": ("ӨТӨ", "ASA"), "AAS": ("ӨӨТ", "AAS"), "HL": ("ГК", "HL")}


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def dec(v):
    return f"${float(v):g}$"


def d(v):
    return f"${rat(v)}^\\circ$"


def tri_(s):
    return f"\\triangle {s}"


def at(p, r, t):
    return (p[0] + r * cos(radians(t)), p[1] + r * sin(radians(t)))


def by_angles(A, B, c=8.0):
    """A at the origin, B to its right, C above, with angles A and B."""
    return (0.0, 0.0), (c, 0.0), at((0, 0), c * sin(radians(B)) / sin(radians(A + B)), A)


def by_sides(a, b, c):
    """A at the origin, B at distance c to the right; BC = a, CA = b."""
    assert a + b > c and b + c > a and a + c > b
    x = (b * b + c * c - a * a) / (2 * c)
    return (0.0, 0.0), (float(c), 0.0), (x, (b * b - x * x) ** .5)


def hit(p, t, q, r):
    """Where the line from p in direction t meets the line qr."""
    ux, uy = cos(radians(t)), sin(radians(t))
    vx, vy = r[0] - q[0], r[1] - q[1]
    k = ((q[0] - p[0]) * vy - (q[1] - p[1]) * vx) / (ux * vy - uy * vx)
    return (p[0] + k * ux, p[1] + k * uy)


def on(p, q, k):
    return (p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k)


def dist(p, q):
    return hypot(p[0] - q[0], p[1] - q[1])


def way(p, q):
    return degrees(atan2(q[1] - p[1], q[0] - p[0]))


def size(a, v, b):
    """The angle a-v-b in degrees."""
    w = abs(way(v, a) - way(v, b)) % 360
    return min(w, 360 - w)


def ok(p, *facts):
    """Assert facts of a drawing: ("AB", "CD") equal lengths, ("ABC", 40) an angle."""
    for a, b in facts:
        if isinstance(b, str) and len(a) == 2:
            assert abs(dist(p[a[0]], p[a[1]]) - dist(p[b[0]], p[b[1]])) < 1e-6, (a, b)
        else:
            w = b if not isinstance(b, str) else size(*(p[i] for i in b))
            assert abs(size(*(p[i] for i in a)) - float(w)) < 1e-6, (a, b, size(*(p[i] for i in a)))


def fig(p, objs, show=None, height=190, width=9.0):
    """Points in the problem's own units, shrunk evenly to one drawing size."""
    xs, ys = [q[0] for q in p.values()], [q[1] for q in p.values()]
    k = width / max(max(xs) - min(xs), 1.5 * (max(ys) - min(ys)))
    return geo_fig({i: (x * k, y * k) for i, (x, y) in p.items()}, objs, show=list(p) if show is None else show, height=height)


def path(s, **kw):
    return [seg(a, b, **kw) for a, b in zip(s, s[1:])]


def ln(p, a, b):
    """A length of the drawing as a sympy expression."""
    (x, y), (u, v) = p[a], p[b]
    return f"sqrt(({x - u:.9f})**2+({y - v:.9f})**2)"


def same(p, *pairs):
    """sympy checks that these segments are equal in the computed drawing."""
    return [f"Abs({ln(p, *a)}-{ln(p, *b)}) < Rational(1,1000)" for a, b in pairs]


def an(p, s):
    (x, y), (u, v), (w, z) = (p[i] for i in s)
    a, b, c, e = x - u, y - v, w - u, z - v
    return f"(180/pi*acos(({a:.12f}*({c:.12f})+({b:.12f})*({e:.12f}))/sqrt((({a:.12f})**2+({b:.12f})**2)*(({c:.12f})**2+({e:.12f})**2))))"


def chk(p, s, v):
    """sympy check: the angle s of the computed drawing is v degrees."""
    return f"Abs({an(p, s)}-({v})) < Rational(1,1000)"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Өнцгийн нийлбэр ба гурвалжны төрөл", "The angle sum and types of triangle"),
         ("Гурвалжны гурван дотоод өнцгийн нийлбэр $180^\\circ$.", "The three interior angles of a triangle add up to $180^\\circ$."),
         ("Өнцгийн нийлбэрээр мэдэгдэхгүй өнцгийг олох, гурвалжныг ангилах.", "Find unknown angles from the angle sum and classify triangles."),
         ("Дотоод өнцгүүдийг олоод $180^\\circ$-аас хасна. Хамгийн том өнцөг нь төрлийг заана.", "Find the interior angles and subtract from $180^\\circ$. The largest angle names the type."))


@A.kind("figure", 1, [(48, 115), (72, 131), (35, 98)])
def _(a, b):
    x = b - a
    A_, B_, C_ = by_angles(a, 180 - b)
    p = {"A": A_, "B": B_, "C": C_, "D": (B_[0] + 3, 0), "e": (-2.4, 0), "f": at(A_, 2.4, 180 + a)}
    ok(p, ("eAf", a), ("DBC", b), ("ACB", x))
    return P("Зурагт $ABC$ гурвалжны талуудыг үргэлжлүүлсэн. $C$ оройн өнцөг хэдэн градус вэ?", "In the figure the sides of triangle $ABC$ are extended. How many degrees is the angle at $C$?",
             d(x), [(d(180 - b), "other-angle", ("Энэ нь $B$ оройн дотоод өнцөг.", "That is the interior angle at $B$.")), (d(180 - a), "other-angle", ("Энэ нь $A$ оройд байгаа хамар өнцөг.", "That is the angle next to the marked one at $A$.")), (d(b), "other-angle", ("Энэ нь $B$ оройн гадна тэмдэглэсэн өнцөг.", "That is the angle marked outside the triangle at $B$."))],
             (f"Босоо өнцгөөр $\\angle A = {a}^\\circ$. Хамар өнцгөөр $\\angle B = 180^\\circ - {b}^\\circ = {180-b}^\\circ$. $\\angle C = 180^\\circ - {a}^\\circ - {180-b}^\\circ = {x}^\\circ$.", f"By vertical angles $\\angle A = {a}^\\circ$. By the linear pair $\\angle B = 180^\\circ - {b}^\\circ = {180-b}^\\circ$. $\\angle C = 180^\\circ - {a}^\\circ - {180-b}^\\circ = {x}^\\circ$."),
             ("Эхлээд $A$ ба $B$ оройн дотоод өнцгийг олоорой.", "First find the interior angles at $A$ and $B$."), [f"Eq(180-{a}-(180-{b}), {x})", chk(p, "ACB", x)],
             fig=fig(p, [seg("e", "D"), seg("f", "C"), seg("B", "C"), ang("A", "e", "f", f"{a}°"), ang("B", "D", "C", f"{b}°")], show="ABC"))


@A.kind("reverse", 2, [(20,), (34,), (50,)])
def _(k):
    x = (90 - k) // 2
    return P(f"Гурвалжны нэг өнцөг нь нөгөө хоёрынхоо нийлбэртэй тэнцүү. Тэр хоёрын нэг нь нөгөөгөөсөө ${k}^\\circ$-аар их. Гурвалжны хамгийн бага өнцөг хэдэн градус вэ?", f"One angle of a triangle equals the sum of the other two. Of those two, one is ${k}^\\circ$ larger than the other. How many degrees is the smallest angle of the triangle?",
             d(x), [(d(x + k), "other-angle", ("Энэ нь дунд хэмжээтэй өнцөг.", "That is the middle angle.")), (d(Q(180 - k, 2)), "sum-wrong", ("Бага хоёр өнцгийн нийлбэр $180^\\circ$ биш, $90^\\circ$.", "The two smaller angles add up to $90^\\circ$, not $180^\\circ$.")), (d(90 - k), "sum-wrong", ("Хоёр өнцгийн нийлбэрээс ялгаврыг нь хассан тоог хоёрт хуваах үлджээ.", "The sum of the two angles minus their difference still has to be halved."))],
             (f"Том өнцөг нөгөө хоёрын нийлбэртэй тэнцүү тул өөрөө $180^\\circ \\div 2 = 90^\\circ$. Нөгөө хоёр нь $x$ ба $x + {k}^\\circ$: $2x + {k}^\\circ = 90^\\circ$, $x = {x}^\\circ$.", f"The largest angle equals the sum of the others, so it is $180^\\circ \\div 2 = 90^\\circ$. The other two are $x$ and $x + {k}^\\circ$: $2x + {k}^\\circ = 90^\\circ$, $x = {x}^\\circ$."),
             ("Гурван өнцгийн нийлбэрийг хамгийн том өнцгөөр илэрхийлээрэй.", "Write the sum of all three angles in terms of the largest."), [f"Eq({x}+({x}+{k})+90, 180)", f"Eq({x}+({x}+{k}), 90)"])


@A.kind("figure", 2, [([(35, 48), (62, 29), (100, 30), (45, 45)],), ([(20, 60), (51, 38), (24, 66), (15, 120)],), ([(47, 44), (30, 60), (70, 70), (28, 61)],)])
def _(r):
    big = [max(a, b, 180 - a - b) for a, b in r]
    x = sum(b > 90 for b in big)
    rt_ = sum(b == 90 for b in big)
    ac = 4 - x - rt_
    seen = sum(max(q) > 90 for q in r)
    t = [table([h, "$1$", "$2$", "$3$", "$4$"], [[g, *[d(q[i]) for q in r]] for i, g in enumerate(gs)])
         for h, gs in (("Гурвалжин", ("Нэг өнцөг", "Өөр нэг өнцөг")), ("Triangle", ("One angle", "Another angle")))]
    third = ", ".join(d(180 - a - b) for a, b in r)
    w = [(n(seen), "table", ("Зөвхөн хүснэгтэд бичсэн өнцгийг харжээ. Гурав дахь өнцөг нь мохоо байж болно.", "Only the angles in the table were looked at. The third angle may be the obtuse one.")),
         (n(x + rt_), "table", ("Тэгш өнцөгт гурвалжныг бас тоолжээ. Мохоо өнцөг $90^\\circ$-аас их.", "A right triangle was counted too. An obtuse angle is larger than $90^\\circ$.")),
         (n(4), "table", ("Гурав дахь өнцгүүдийг олоод $90^\\circ$-тай жишээрэй.", "Find the third angles and compare them with $90^\\circ$.")),
         (n(0), "table", ("Гурав дахь өнцгүүдийг олоод $90^\\circ$-тай жишээрэй.", "Find the third angles and compare them with $90^\\circ$."))]
    return P(f"Хүснэгтэд дөрвөн гурвалжны хоёр хоёр өнцгийг өгчээ. Хэд нь мохоо өнцөгт гурвалжин вэ?{t[0]}", f"The table gives two angles of each of four triangles. How many of them are obtuse triangles?{t[1]}",
             n(x), w,
             (f"Гурав дахь өнцгүүд нь дарааллаараа {third}. $90^\\circ$-аас их өнцөгтэй гурвалжин ${x}$ байна.", f"The third angles are, in order, {third}. The number of triangles with an angle above $90^\\circ$ is ${x}$."),
             ("Гурвалжин бүрийн гурав дахь өнцгийг олоорой.", "Find the third angle of each triangle."), ["Eq(" + "+".join(f"Piecewise((1, Max({a},{b},180-{a}-{b}) > 90), (0, True))" for a, b in r) + f", {x})"])


@A.kind("multi-step", 2, [(50, 40), (64, 53), (38, 67)])
def _(b, c):
    x = (180 - b - c) // 3
    y = b + x
    B_, C_, A_ = by_angles(b, c)
    D = hit(A_, way(A_, B_) + x, B_, C_)
    p = {"A": A_, "B": B_, "C": C_, "D": D}
    ok(p, ("BAD", x), ("DAC", 2 * x), ("ABC", b), ("ACB", c), ("ADC", 180 - 2 * x - c))
    assert 180 - 2 * x - c == y
    return P(f"$D$ цэг $BC$ тал дээр оршино. $\\angle B = {b}^\\circ$, $\\angle C = {c}^\\circ$, $\\angle BAD = x$, $\\angle DAC = 2x$ бол $\\angle ADC$ хэдэн градус вэ?", f"$D$ is on side $BC$. $\\angle B = {b}^\\circ$, $\\angle C = {c}^\\circ$, $\\angle BAD = x$ and $\\angle DAC = 2x$. How many degrees is $\\angle ADC$?",
             d(y), [(d(x), "x-only"), (d(180 - y), "next"), (d(3 * x), "other-angle", ("Энэ нь $\\angle BAC$.", "That is $\\angle BAC$."))],
             (f"$x + 2x = 180^\\circ - {b}^\\circ - {c}^\\circ = {3*x}^\\circ$, $x = {x}^\\circ$. $ADC$ гурвалжнаас $\\angle ADC = 180^\\circ - {2*x}^\\circ - {c}^\\circ = {y}^\\circ$.", f"$x + 2x = 180^\\circ - {b}^\\circ - {c}^\\circ = {3*x}^\\circ$, so $x = {x}^\\circ$. In triangle $ADC$, $\\angle ADC = 180^\\circ - {2*x}^\\circ - {c}^\\circ = {y}^\\circ$."),
             ("Эхлээд том гурвалжнаас $x$-ийг олоорой.", "Find $x$ from the large triangle first."), [f"Eq({x}+2*{x}+{b}+{c}, 180)", f"Eq(180-2*{x}-{c}, {y})", chk(p, "ADC", y)],
             fig=fig(p, [*path("ABCA"), seg("A", "D"), ang("B", "A", "C", f"{b}°"), ang("C", "A", "B", f"{c}°"), ang("A", "B", "D", "x", arcs=1), ang("A", "D", "C", "2x", arcs=2)]))


@A.kind("explain", 2, [("equi",), ("iso",), ("right",)])
def _(k):
    st, ans, why = {
        "equi": (("Адил талт гурвалжин адил хажуут гурвалжин байна.", "An equilateral triangle is an isosceles triangle."), 0,
                 ("Адил хажуут гэдэг нь дор хаяж хоёр тал нь тэнцүү гэсэн үг. Адил талт гурвалжинд энэ нөхцөл үргэлж биелнэ.", "Isosceles means that at least two sides are equal. An equilateral triangle always has that.")),
        "iso": (("Адил хажуут гурвалжин мохоо өнцөгт байна.", "An isosceles triangle is obtuse."), 1,
                ("$120^\\circ$, $30^\\circ$, $30^\\circ$ өнцөгтэй бол мохоо, $40^\\circ$, $70^\\circ$, $70^\\circ$ өнцөгтэй бол хурц өнцөгт.", "With angles $120^\\circ$, $30^\\circ$, $30^\\circ$ it is obtuse, with $40^\\circ$, $70^\\circ$, $70^\\circ$ it is acute.")),
        "right": (("Тэгш өнцөгт гурвалжин мохоо өнцөгтэй байна.", "A right triangle has an obtuse angle."), 2,
                  ("Тэгш өнцгөөс бусад хоёр өнцгийн нийлбэр $90^\\circ$ тул хоёулаа хурц.", "The other two angles add up to $90^\\circ$, so both are acute.")),
    }[k]
    W3 = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    fb = [("Энэ нь биелэхгүй гурвалжин бий. Нэгийг зурж үзээрэй.", "There is a triangle for which it is false. Try to draw one."),
          ("Энэ нь бүх ийм гурвалжны хувьд ижил хариутай.", "The answer is the same for every such triangle."),
          ("Энэ нь биелэх гурвалжин бий. Нэгийг зурж үзээрэй.", "There is a triangle for which it is true. Try to draw one.")]
    return P(f"Дараах өгүүлбэр хэр олон тохиолдолд үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй. «{st[0]}»", f"Is this sentence true always, sometimes or never? Write that word. “{st[1]}”",
             W3[ans], [(W3[i], "claim", fb[i]) for i in range(3) if i != ans] + [(("мэдэх боломжгүй", "cannot be known"), "claim", ("Тодорхойлолт ба өнцгийн нийлбэрээр шийдэж болно.", "The definitions and the angle sum decide it."))],
             why, ("Нөхцөлд тохирох хэд хэдэн гурвалжин төсөөлөөрэй.", "Imagine several triangles that fit the condition."), None)


@A.kind("reverse", 3, [(20,), (10,), (40,)])
def _(k):
    u, v = (90 - k) // 2, 90 - k
    two = lambda a, b: f"$x = {a},\\ x = {b}$"
    return P(f"Гурвалжны хоёр өнцөг нь $x^\\circ$ ба $(x + {k})^\\circ$. Гурвалжин тэгш өнцөгт байх $x$-ийн бүх утгыг олоорой.", f"Two angles of a triangle are $x^\\circ$ and $(x + {k})^\\circ$. Find every value of $x$ for which the triangle is right-angled.",
             two(u, v), [(f"$x = {u}$", "one-of-two"), (f"$x = {v}$", "one-of-two"), (two(v, 90), "case-impossible", (f"$x = 90$ бол хоёр дахь өнцөг ${90+k}^\\circ$ болж, нийлбэр $180^\\circ$-аас хэтэрнэ.", f"If $x = 90$, the second angle is ${90+k}^\\circ$ and the sum passes $180^\\circ$."))],
             (f"Хоёр дахь өнцөг тэгш бол $x + {k} = 90$, $x = {v}$. Гурав дахь өнцөг тэгш бол $x + (x + {k}) = 90$, $x = {u}$. Эхний өнцөг тэгш байж чадахгүй: ${90+k} + 90 > 180$.", f"If the second angle is right, $x + {k} = 90$ and $x = {v}$. If the third angle is right, $x + (x + {k}) = 90$ and $x = {u}$. The first angle cannot be right: ${90+k} + 90 > 180$."),
             ("Гурван өнцгийн аль нь тэгш байж болох вэ? Тохиолдол бүрийг шалгаарай.", "Which of the three angles can be the right angle? Test each case."), [f"Eq({v}+{k}, 90)", f"Eq({u}+{u}+{k}, 90)", f"90+90+{k} > 180"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гадаад өнцөг", "Exterior angles"),
         ("Гадаад өнцөг нь түүнтэй хамар бус хоёр дотоод өнцгийн нийлбэртэй тэнцүү.", "An exterior angle equals the sum of the two remote interior angles."),
         ("Гадаад өнцгийн теоремыг нийлмэл зурагт нэг ба хэд хэдэн удаа хэрэглэх.", "Use the exterior angle theorem once or several times in a figure."),
         ("Гадаад өнцөг аль гурвалжных болохыг олоод, хамар бус хоёр өнцгийг нь нэмнэ.", "Decide which triangle the exterior angle belongs to, then add its two remote angles."))


@B.kind("figure", 1, [(3, 40), (4, 105), (5, 120)])
def _(k, b):
    x = b // (k - 1)
    A_, B_, C_ = by_angles(b, 180 - k * x, 6)   # B at the left, C at the right end, A above
    p = {"B": A_, "C": B_, "A": C_, "D": (B_[0] + 3.2, 0)}
    ok(p, ("ABC", b), ("BAC", x), ("ACD", k * x))
    return P(f"$D$ цэг $BC$ талын үргэлжлэл дээр оршино. $\\angle B = {b}^\\circ$, гадаад өнцөг $\\angle ACD$ нь $\\angle A$-аас ${k}$ дахин их. $\\angle A$ хэдэн градус вэ?", f"$D$ is on the extension of side $BC$. $\\angle B = {b}^\\circ$, and the exterior angle $\\angle ACD$ is ${k}$ times $\\angle A$. How many degrees is $\\angle A$?",
             d(x), [(d(k * x), "other-angle", ("Энэ нь гадаад өнцөг $\\angle ACD$.", "That is the exterior angle $\\angle ACD$.")), (d(Q(180 - b, k + 1)), "sum-wrong", (f"$x$, ${k}x$, ${b}^\\circ$ гурвыг нэг гурвалжны өнцөг гэж авчээ. ${k}x$ нь гадаад өнцөг.", f"$x$, ${k}x$ and ${b}^\\circ$ were taken as the three angles of one triangle. But ${k}x$ is an exterior angle.")), (d(Q(b, k + 1)), "sum-wrong", (f"$x + {b}^\\circ = {k}x$ тэгшитгэлд $x$-ийг нөгөө талд гаргахдаа нэмжээ, хасах ёстой.", f"In $x + {b}^\\circ = {k}x$ the $x$ was added when it moved across. It is subtracted."))],
             (f"$\\angle A = x$ гэвэл $x + {b}^\\circ = {k}x$, ${k-1}x = {b}^\\circ$, $x = {x}^\\circ$.", f"Let $\\angle A = x$. Then $x + {b}^\\circ = {k}x$, ${k-1}x = {b}^\\circ$, $x = {x}^\\circ$."),
             ("$\\angle ACD$-г $\\angle A$ ба $\\angle B$-ээр илэрхийлээрэй.", "Write $\\angle ACD$ in terms of $\\angle A$ and $\\angle B$."), [f"Eq({x}+{b}, {k}*{x})", chk(p, "BAC", x)],
             fig=fig(p, [seg("B", "D"), seg("A", "B"), seg("A", "C"), ang("B", "A", "C", f"{b}°"), ang("A", "B", "C", "x"), ang("C", "A", "D", f"{k}x")]))


@B.kind("modelling", 2, [(130, 95), (110, 140), (150, 88)])
def _(a, b):
    x = 360 - a - b
    A_, B_, C_ = by_angles(180 - x, 180 - a, 6)
    p = {"A": A_, "B": B_, "C": C_, "u": at(B_, 2.6, 0), "v": at(C_, 2.6, way(B_, C_)), "w": at(A_, 2.6, way(C_, A_))}
    ok(p, ("uBC", a), ("vCA", b), ("wAB", x))
    return P(f"Робот $A$-аас гарч $AB$, $BC$, $CA$ талаар явж тойрно. $B$ дээр ${a}^\\circ$, $C$ дээр ${b}^\\circ$ эргэв. $A$-д буцаж ирээд анх гарсан чиглэл рүүгээ харахын тулд хэдэн градус эргэх вэ?", f"A robot leaves $A$ and goes round along the sides $AB$, $BC$, $CA$. It turned ${a}^\\circ$ at $B$ and ${b}^\\circ$ at $C$. Back at $A$, how many degrees must it turn to face the way it first set out?",
             d(x), [(d(180 - x), "next", ("Энэ нь $A$ оройн дотоод өнцөг. Робот гадаад өнцгөөр эргэнэ.", "That is the interior angle at $A$. The robot turns through the exterior angle.")), (d(a + b), "sum-wrong", ("Энэ нь эхний хоёр эргэлтийн нийлбэр.", "That is the sum of the first two turns.")), (d(120), "sum-wrong", ("Гурван эргэлт тэнцүү байх албагүй. Зөвхөн нийлбэр нь тогтмол.", "The three turns need not be equal. Only their sum is fixed."))],
             (f"Дотоод өнцгүүд: $\\angle B = {180-a}^\\circ$, $\\angle C = {180-b}^\\circ$, $\\angle A = {180-x}^\\circ$. Иймд эргэлт $180^\\circ - {180-x}^\\circ = {x}^\\circ$. Гурван эргэлт нийлээд $360^\\circ$, бүтэн эргэлт болно.", f"The interior angles are $\\angle B = {180-a}^\\circ$, $\\angle C = {180-b}^\\circ$, $\\angle A = {180-x}^\\circ$. So the turn is $180^\\circ - {180-x}^\\circ = {x}^\\circ$. The three turns make $360^\\circ$, one full turn."),
             ("Орой бүрд робот тухайн оройн гадаад өнцгөөр эргэнэ.", "At each corner the robot turns through the exterior angle there."), [f"Eq(180-(180-(180-{a})-(180-{b})), {x})", f"Eq({a}+{b}+{x}, 360)"],
             fig=fig(p, [*path("ABCA"), seg("B", "u", dashed=True), seg("C", "v", dashed=True), seg("A", "w", dashed=True), ang("B", "u", "C", f"{a}°"), ang("C", "v", "A", f"{b}°"), ang("A", "w", "B", "?")], show="ABC", height=210))


def dart(a, b, c):
    """ABDC with D inside: angle A = a, ABD = b, ACD = c, and AB = AC nearly."""
    A_, B_ = (0.0, 0.0), at((0, 0), 6, -90 - a / 2)
    best = None
    for i in range(5, 100 * a // 100):
        D = hit(B_, way(B_, A_) - b, A_, at(A_, 1, -90 - a / 2 + i))
        t = a - i   # angle DAC
        AC = dist(A_, D) * sin(radians(180 - t - c)) / sin(radians(c))
        if best is None or abs(AC - 6) < best[0]:
            best = (abs(AC - 6), D, AC)
    return {"A": A_, "B": B_, "C": at(A_, best[2], -90 + a / 2), "D": best[1]}


@B.kind("figure", 2, [(58, 28, 30), (64, 26, 31), (72, 18, 35)])
def _(a, b, c):
    x = a + b + c
    p = dart(a, b, c)
    ok(p, ("BAC", a), ("ABD", b), ("ACD", c), ("BDC", x))
    return P(f"$D$ цэг $ABC$ гурвалжны дотор оршино. $\\angle A = {a}^\\circ$, $\\angle ABD = {b}^\\circ$, $\\angle ACD = {c}^\\circ$ бол $\\angle BDC$ хэдэн градус вэ?", f"$D$ is inside triangle $ABC$. $\\angle A = {a}^\\circ$, $\\angle ABD = {b}^\\circ$ and $\\angle ACD = {c}^\\circ$. How many degrees is $\\angle BDC$?",
             d(x), [(d(a + b), "half-way", ("Зөвхөн $A$ ба $B$ дээрх өнцгийг нэмжээ. $C$ дээрх өнцөг орхигдсон.", "Only the angles at $A$ and $B$ were added. The one at $C$ is missing.")), (d(180 - x), "next", ("$180^\\circ$-аас хасах шаардлагагүй. $\\angle BDC$ нь энэ гурван өнцгийн нийлбэр.", "There is no need to subtract from $180^\\circ$. $\\angle BDC$ is the sum of the three angles.")), (d(180 - a), "other-angle", ("Энэ нь $B$ ба $C$ оройн бүтэн өнцгүүдийн нийлбэр.", "That is the sum of the whole angles at $B$ and $C$."))],
             (f"$BD$-г $AC$ талтай $E$ цэгт огтлолцтол үргэлжлүүлье. $\\angle BEC = {a}^\\circ + {b}^\\circ = {a+b}^\\circ$ нь $ABE$ гурвалжны гадаад өнцөг. $\\angle BDC = {a+b}^\\circ + {c}^\\circ = {x}^\\circ$ нь $DEC$ гурвалжны гадаад өнцөг.", f"Extend $BD$ until it meets $AC$ at $E$. $\\angle BEC = {a}^\\circ + {b}^\\circ = {a+b}^\\circ$ is an exterior angle of triangle $ABE$. $\\angle BDC = {a+b}^\\circ + {c}^\\circ = {x}^\\circ$ is an exterior angle of triangle $DEC$."),
             ("$BD$ хэрчмийг $AC$ тал хүртэл үргэлжлүүлээрэй.", "Extend the segment $BD$ to side $AC$."), [f"Eq({a}+{b}+{c}, {x})", chk(p, "BDC", x)],
             fig=fig(p, [*path("ABDCA"), ang("A", "B", "C", f"{a}°"), ang("B", "A", "D", f"{b}°"), ang("C", "A", "D", f"{c}°"), ang("D", "B", "C", "?")]))


@B.kind("multi-step", 3, [(2, 28, 30), (3, 25, 42), (1, 53, 25)])
def _(k, x, m):
    e = (k + 1) * x + m
    y = (k + 1) * x
    A_, B_, C_ = by_angles(x, 180 - e)
    D = hit(C_, way(C_, A_) + k * x, A_, B_)
    p = {"A": A_, "B": B_, "C": C_, "D": D, "E": (B_[0] + 3, 0)}
    ok(p, ("BAC", x), ("ACD", k * x), ("DCB", m), ("CBE", e), ("BDC", y))
    kx = "x" if k == 1 else f"{k}x"
    return P(f"$D$ цэг $AB$ тал дээр, $E$ цэг $AB$-ийн үргэлжлэл дээр оршино. $\\angle A = x$, $\\angle ACD = {kx}$, $\\angle DCB = {m}^\\circ$, $\\angle CBE = {e}^\\circ$ бол $\\angle BDC$ хэдэн градус вэ?", f"$D$ is on side $AB$ and $E$ is on the extension of $AB$. $\\angle A = x$, $\\angle ACD = {kx}$, $\\angle DCB = {m}^\\circ$ and $\\angle CBE = {e}^\\circ$. How many degrees is $\\angle BDC$?",
             d(y), [(d(x), "x-only"), (d(180 - y), "next"), (d(180 - e), "other-angle", ("Энэ нь $\\angle ABC$.", "That is $\\angle ABC$.")), (d(k * x + m), "other-angle", ("Энэ нь $\\angle ACB$.", "That is $\\angle ACB$."))],
             (f"$DBC$ гурвалжны гадаад өнцөг: $\\angle CBE = \\angle BDC + \\angle DCB$. Иймд $\\angle BDC = {e}^\\circ - {m}^\\circ = {y}^\\circ$. Шалгалт: $\\angle BDC = \\angle A + \\angle ACD = {k+1}x$, $x = {x}^\\circ$.", f"For triangle $DBC$ the exterior angle is $\\angle CBE = \\angle BDC + \\angle DCB$. So $\\angle BDC = {e}^\\circ - {m}^\\circ = {y}^\\circ$. Check: $\\angle BDC = \\angle A + \\angle ACD = {k+1}x$, $x = {x}^\\circ$."),
             ("$\\angle CBE$ нь зөвхөн $ABC$-ийн биш, $DBC$ гурвалжны ч гадаад өнцөг.", "$\\angle CBE$ is an exterior angle of triangle $DBC$ as well as of $ABC$."), [f"Eq({e}-{m}, {y})", f"Eq({x}+{k}*{x}, {y})", chk(p, "BDC", y)],
             fig=fig(p, [seg("A", "E"), seg("A", "C"), seg("C", "B"), seg("C", "D"), ang("A", "B", "C", "x"), ang("C", "A", "D", kx), ang("C", "D", "B", f"{m}°"), ang("B", "C", "E", f"{e}°")], height=210))


@B.kind("compare", 3, [("zxy", 42, 60, .5, .45), ("yzx", 58, 50, .55, .5), ("xzy", 66, 48, .45, .5)])
def _(o, a, b, t, u):
    A_, B_, C_ = by_angles(a, b)
    E_ = on(A_, C_, t)
    p = {"A": A_, "B": B_, "C": C_, "E": E_, "D": on(B_, E_, u)}
    v = [size(p["B"], p["A"], p["C"]), size(p["B"], p["E"], p["C"]), size(p["B"], p["D"], p["C"])]
    assert v[0] + 8 < v[1] < v[2] - 8
    ch = lambda s: "$" + " < ".join(s) + "$"
    i, j, k = o
    return P("$E$ цэг $AC$ тал дээр, $D$ цэг $BE$ хэрчим дээр оршино. Зурагт тэмдэглэсэн $x$, $y$, $z$ өнцгийг бага их дарааллаар $<$ тэмдгээр холбож бичээрэй.", "$E$ is on side $AC$ and $D$ is on the segment $BE$. Write the angles $x$, $y$, $z$ marked in the figure from smallest to largest, joined by $<$.",
             ch(o), [(ch(i + k + j), "exterior", (f"${k}$ нь $DEC$ гурвалжны гадаад өнцөг тул ${j}$-ээс их.", f"${k}$ is an exterior angle of triangle $DEC$, so it is larger than ${j}$.")), (ch(j + i + k), "exterior", (f"${j}$ нь $ABE$ гурвалжны гадаад өнцөг тул ${i}$-ээс их.", f"${j}$ is an exterior angle of triangle $ABE$, so it is larger than ${i}$.")), (ch(k + j + i), "exterior", ("Их багын дарааллыг эсрэгээр бичжээ.", "The order is written from largest to smallest."))],
             (f"${j} = \\angle BEC$ нь $ABE$ гурвалжны гадаад өнцөг: ${j} = {i} + \\angle ABE > {i}$. ${k} = \\angle BDC$ нь $DEC$ гурвалжны гадаад өнцөг: ${k} = {j} + \\angle DCE > {j}$.", f"${j} = \\angle BEC$ is an exterior angle of triangle $ABE$: ${j} = {i} + \\angle ABE > {i}$. ${k} = \\angle BDC$ is an exterior angle of triangle $DEC$: ${k} = {j} + \\angle DCE > {j}$."),
             ("Гадаад өнцөг хамар бус дотоод өнцөг бүрээсээ их.", "An exterior angle is larger than each of its remote interior angles."), [f"{an(p, 'BAC')} < {an(p, 'BEC')}", f"{an(p, 'BEC')} < {an(p, 'BDC')}"],
             fig=fig(p, [*path("ABCA"), seg("B", "E"), seg("D", "C"), ang("A", "B", "C", i), ang("E", "B", "C", j), ang("D", "B", "C", k)], height=220))


@B.kind("figure", 3, [((50, 70, 60), (65, 65), (72, 48), (58,)), ((45, 75, 60), (80, 55), (71, 49), (50,)), ((70, 50, 60), (62, 48), (68, 52), (58,))])
def _(o, q1, q2, q3):
    o1, g1, g2 = o   # sectors 0..o1 (triangle), gap g1, sector g2 (triangle), gap o1, sector g1 (triangle), gap g2
    x = 360 - sum(q1) - sum(q2) - q3[0]
    assert sum(o) == 180 and sum(q1) == 180 - o1 and sum(q2) == 180 - g2 and q3[0] + x == 180 - g1
    dirs = [0, o1, o1 + g1, 180, 180 + o1, 180 + o1 + g1]
    p = {"O": (0.0, 0.0)}
    for (l, r), (al, ar) in zip(((0, 1), (2, 3), (4, 5)), (q1, q2, (q3[0], x))):
        s = 4.4 / max(sin(radians(al)), sin(radians(ar)))
        p["ABCDEF"[l]], p["ABCDEF"[r]] = at((0, 0), s * sin(radians(ar)), dirs[l]), at((0, 0), s * sin(radians(al)), dirs[r])
    ok(p, ("OAB", q1[0]), ("OBA", q1[1]), ("OCD", q2[0]), ("ODC", q2[1]), ("OEF", q3[0]), ("OFE", x), ("AOD", 180), ("BOE", 180), ("COF", 180))
    s5 = 360 - x
    lab = [*q1, *q2, *q3]
    ob = [seg("A", "D"), seg("B", "E"), seg("C", "F"), seg("A", "B"), seg("C", "D"), seg("E", "F")]
    ob += [ang(c, "O", m, f"{v}°" if v else "x") for c, m, v in zip("ABCDEF", "BADCFE", [*lab, 0])]
    return P("$AD$, $BE$, $CF$ хэрчмүүд $O$ цэгт огтлолцож гурван гурвалжин үүсгэнэ. $x$ хэдэн градус вэ?", "The segments $AD$, $BE$ and $CF$ meet at $O$ and make three triangles. How many degrees is $x$?",
             d(x), [(d(q3[0]), "wrong-idea", ("$OEF$ гурвалжин адил хажуут гэж өгөөгүй.", "It is not given that triangle $OEF$ is isosceles.")), (d(180 - q3[0]), "sum-wrong", ("$OEF$ гурвалжны $O$ дээрх өнцгийг мартжээ.", "The angle of triangle $OEF$ at $O$ was forgotten.")), (d(180 - q3[0] - o1), "other-angle", ("$OEF$ гурвалжинд $OAB$ гурвалжны $O$ дээрх өнцгийг авчээ. Тэдгээр босоо өнцөг биш.", "The angle of triangle $OAB$ at $O$ was used in triangle $OEF$. Those two are not vertical angles."))],
             (f"$O$ дээрх гурван өнцөг босоо өнцгүүдээрээ нэг дэлгэсэн өнцөг болж, нийлбэр нь $180^\\circ$. Гурван гурвалжны бүх өнцгийн нийлбэр $540^\\circ$ тул захын зургаан өнцөг нийлээд $360^\\circ$. $x = 360^\\circ - {s5}^\\circ = {x}^\\circ$.", f"By vertical angles the three angles at $O$ fill one straight angle, so they add up to $180^\\circ$. All the angles of the three triangles make $540^\\circ$, so the six outer ones make $360^\\circ$. $x = 360^\\circ - {s5}^\\circ = {x}^\\circ$."),
             ("Гурван гурвалжны $O$ дээрх өнцгүүд нийлээд хэд вэ? Босоо өнцгийг ашиглаарай.", "What do the angles of the three triangles at $O$ add up to? Use vertical angles."), [f"Eq(3*180-180-({'+'.join(map(str, lab))}), {x})", chk(p, "OFE", x)],
             fig=fig(p, ob, height=240))


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Гурвалжны тэнцэтгэл биш", "The triangle inequality"),
         ("Гурвалжны аль ч тал нөгөө хоёр талынхаа нийлбэрээс бага.", "Every side of a triangle is shorter than the sum of the other two."),
         ("Талууд хувьсагчаар эсвэл хэд хэдэн гурвалжнаар өгөгдсөн үед боломжит уртыг олох.", "Find the possible lengths when the sides hold a variable or belong to several triangles."),
         ("Хоёр талын ялгавар $<$ гурав дахь тал $<$ хоёр талын нийлбэр.", "Difference of two sides $<$ third side $<$ sum of the two sides."))


@C.kind("reverse", 1, [(1, 2, 12), (1, 3, 20), (2, 3, 30)])
def _(a, b, c):
    lo, hi = c // (a + b), c // (b - a)
    assert c % (a + b) == 0 and c % (b - a) == 0
    m = lambda k: "x" if k == 1 else f"{k}x"
    r = lambda u, v, s="<": f"${u} {s} x {s} {v}$"
    return P(f"Гурвалжны талууд ${m(a)}$, ${m(b)}$, ${c}$. $x$-ийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"The sides of a triangle are ${m(a)}$, ${m(b)}$ and ${c}$. Write all possible values of $x$ as a double inequality.",
             r(lo, hi), [(r(0, hi), "one-side", (f"${m(a)} + {m(b)} > {c}$ нөхцөл орхигдсон.", f"The condition ${m(a)} + {m(b)} > {c}$ is missing.")), (r(lo, hi, "\\le"), "strict"), (f"$x > {lo}$", "one-side", (f"${m(b)} < {m(a)} + {c}$ нөхцөл орхигдсон.", f"The condition ${m(b)} < {m(a)} + {c}$ is missing."))],
             (f"${m(a)} + {m(b)} > {c}$ нөхцөлөөс $x > {lo}$. ${m(b)} < {m(a)} + {c}$ нөхцөлөөс $x < {hi}$. ${m(a)} < {m(b)} + {c}$ үргэлж биелнэ.", f"From ${m(a)} + {m(b)} > {c}$ we get $x > {lo}$. From ${m(b)} < {m(a)} + {c}$ we get $x < {hi}$. ${m(a)} < {m(b)} + {c}$ always holds."),
             (f"${c}$ хамгийн урт байх, ${m(b)}$ хамгийн урт байх хоёр тохиолдлыг шалгаарай.", f"Test two cases: ${c}$ is the longest side, or ${m(b)}$ is."), [f"Eq({a}*{lo}+{b}*{lo}, {c})", f"Eq({b}*{hi}, {a}*{hi}+{c})"])


@C.kind("modelling", 2, [(5, 3), (9, 4), (12, 7)])
def _(a, b):
    p_ = lambda u, v: f"${pt(u, v)}$"
    return P(f"Шулуун зайгаар гэрээс сургууль ${a}$ км, сургуулиас номын сан ${b}$ км. Гурвуулаа нэг шулуун дээр байж ч болно. Гэрээс номын сан хүртэлх шулуун зай хамгийн багадаа ба хамгийн ихдээ хэдэн километр вэ? (хамгийн бага, хамгийн их) гэсэн хосоор бичээрэй.", f"In a straight line it is ${a}$ km from home to school and ${b}$ km from school to the library. The three places may lie on one line. What are the least and the greatest straight-line distance from home to the library, in kilometres? Write the pair (least, greatest).",
             p_(a - b, a + b), [(p_(a - b + 1, a + b - 1), "strict", ("Нэг шулуун дээр байж болно гэсэн тул захын хоёр утга бас боломжтой.", "The places may lie on one line, so both end values are possible.")), (p_(0, a + b), "one-side", (f"Гэр номын сантай нэг газар байвал ${a} = {b}$ болох байсан.", f"Home and the library at one place would mean ${a} = {b}$.")), (p_(b, a), "wrong-idea", ("Эдгээр нь өгөгдсөн зайнууд. Гурав дахь зай тэдний ялгавар, нийлбэрийн хооронд байна.", "Those are the given distances. The third one lies between their difference and their sum."))],
             (f"Номын сан гэр рүү чиглэсэн талд байвал ${a} - {b} = {a-b}$ км, сургуулийн цаана байвал ${a} + {b} = {a+b}$ км. Бусад үед гурвалжин үүсэх тул зай энэ хоёрын хооронд байна.", f"If the library lies towards home, the distance is ${a} - {b} = {a-b}$ km. If it lies beyond the school, it is ${a} + {b} = {a+b}$ km. Otherwise there is a triangle and the distance is between these two."),
             ("Номын санг сургуулийг тойруулан янз бүрийн зүгт байрлуулаад үзээрэй.", "Place the library in different directions from the school."), [f"Eq({a}-{b}, {a-b})", f"Eq({a}+{b}, {a+b})", f"{a} > {b}"])


@C.kind("figure", 3, [((6, 9), (13, 5), 11), ((9, 5), (12, 6), 10), ((8, 12), (9, 16), 14)])
def _(u, v, s):
    (a, b), (c, e) = u, v
    lo, hi = max(abs(a - b), abs(c - e)), min(a + b, c + e)
    x = hi - lo - 1
    n1, n2 = a + b - abs(a - b) - 1, c + e - abs(c - e) - 1
    A_, C_, B_ = by_sides(b, a, s)
    _, _, D = by_sides(c, e, s)
    p = {"A": A_, "B": B_, "C": C_, "D": (D[0], -D[1])}
    for q, w in (("AB", a), ("BC", b), ("CD", c), ("DA", e)):
        assert abs(dist(p[q[0]], p[q[1]]) - w) < 1e-6
    assert size(p["B"], p["A"], p["C"]) + size(p["C"], p["A"], p["D"]) < 175 and size(p["B"], p["C"], p["A"]) + size(p["A"], p["C"], p["D"]) < 175
    return P(f"$ABCD$ дөрвөн өнцөгтийн талууд $AB = {a}$, $BC = {b}$, $CD = {c}$, $DA = {e}$ см. $AC$ диагоналийн урт бүхэл тооны сантиметр бол хэдэн өөр утга авч болох вэ? Зураг масштабгүй.", f"Quadrilateral $ABCD$ has sides $AB = {a}$, $BC = {b}$, $CD = {c}$ and $DA = {e}$ cm. The diagonal $AC$ is a whole number of centimetres long. How many different values can it have? Not to scale.",
             n(x), [(n(n1), "one-side", ("Энд $ABC$ ба $ACD$ гурвалжны зөвхөн нэгийг нь тооцжээ.", "Only one of the triangles $ABC$ and $ACD$ was used.")), (n(n2), "one-side", ("Энд $ABC$ ба $ACD$ гурвалжны зөвхөн нэгийг нь тооцжээ.", "Only one of the triangles $ABC$ and $ACD$ was used.")), (n(x + 2), "strict", ("Захын хоёр утгад гурвалжин хавтгайрна. Тэднийг тоолохгүй.", "At the two end values a triangle goes flat. They do not count.")), (n(x + 1), "strict", (f"${lo}$ ба ${hi}$ хоёрын аль нь ч орохгүй.", f"Neither ${lo}$ nor ${hi}$ is included."))],
             (f"$ABC$ гурвалжнаас ${abs(a-b)} < AC < {a+b}$, $ACD$ гурвалжнаас ${abs(c-e)} < AC < {c+e}$. Хоёулаа биелэхэд ${lo} < AC < {hi}$. Энэ завсарт ${hi} - {lo} - 1 = {x}$ бүхэл тоо байна.", f"From triangle $ABC$, ${abs(a-b)} < AC < {a+b}$. From triangle $ACD$, ${abs(c-e)} < AC < {c+e}$. Both hold when ${lo} < AC < {hi}$. There are ${hi} - {lo} - 1 = {x}$ whole numbers in between."),
             ("$AC$ нь хоёр гурвалжны ерөнхий тал.", "$AC$ is a side of two triangles."), [f"Eq(Min({a}+{b},{c}+{e})-Max(Abs({a}-{b}),Abs({c}-{e}))-1, {x})"],
             fig=fig(p, [seg("A", "B", str(a)), seg("B", "C", str(b)), seg("C", "D", str(c)), seg("D", "A", str(e)), seg("A", "C", dashed=True)], height=210))


@C.kind("modelling", 3, [(36,), (20,), (52,)])
def _(p_):
    r = lambda u, v, s="<": f"${u} {s} x {s} {v}$"
    return P(f"${p_}$ см утсаар хажуу тал нь $x$ см адил хажуут гурвалжин хийнэ. $x$-ийн бүх боломжит утгыг давхар тэнцэтгэл бишээр бичээрэй.", f"A wire ${p_}$ cm long is bent into an isosceles triangle whose two equal sides are $x$ cm each. Write all possible values of $x$ as a double inequality.",
             r(p_ // 4, p_ // 2), [(r(0, p_ // 2), "one-side", ("$x$ хэт бага бол хоёр хажуу тал уулзахгүй.", "If $x$ is too small, the two equal sides do not meet.")), (r(p_ // 4, p_ // 2, "\\le"), "strict"), (f"$x > {p_//4}$", "one-side", ("Суурийн урт эерэг байх ёстой.", "The base must have a positive length."))],
             (f"Суурь ${p_} - 2x$ см. Эерэг байх тул $x < {p_//2}$. Гурвалжны тэнцэтгэл бишээр $2x > {p_} - 2x$, эндээс $x > {p_//4}$.", f"The base is ${p_} - 2x$ cm. It is positive, so $x < {p_//2}$. The triangle inequality $2x > {p_} - 2x$ gives $x > {p_//4}$."),
             ("Суурийг $x$-ээр илэрхийлээрэй.", "Write the base in terms of $x$."), [f"Eq(2*Rational({p_},4), {p_}-2*Rational({p_},4))", f"Eq({p_}-2*{p_//2}, 0)"])


@C.kind("open", 3, [(30,), (25,), (41,)])
def _(p_):
    x = (p_ - 1) // 2
    return P(f"Гурвалжны талууд бүхэл тооны сантиметр, периметр нь ${p_}$ см. Хамгийн урт тал нь ихдээ хэдэн сантиметр байж болох вэ?", f"The sides of a triangle are whole numbers of centimetres and its perimeter is ${p_}$ cm. How many centimetres long can the longest side be at most?",
             n(x), [(n(x + 1), "strict", (f"Нөгөө хоёр тал нийлээд ердөө ${p_-x-1}$ см болно. Гурвалжин үүсэхгүй.", f"Then the other two sides make only ${p_-x-1}$ cm together. There is no triangle.")), (n(p_ - 2), "wrong-idea", ("Нөгөө хоёр тал $1$ см, $1$ см болж, хоорондоо хүрэхгүй.", "Then the other two sides would be $1$ cm and $1$ cm, and they do not reach each other.")), (n(p_ // 3), "wrong-idea", ("Талууд тэнцүү байх албагүй. Нэг тал үүнээс урт байж болно.", "The sides need not be equal. One side can be longer than that."))],
             (f"Хамгийн урт тал $c$ бол нөгөө хоёр нийлээд ${p_} - c$. ${p_} - c > c$, эндээс $2c < {p_}$, бүхэл $c$ ихдээ ${x}$. Жишээ нь ${x}$, ${(p_-x)//2}$, ${p_-x-(p_-x)//2}$.", f"If the longest side is $c$, the other two make ${p_} - c$. ${p_} - c > c$ gives $2c < {p_}$, so a whole $c$ is at most ${x}$. For example ${x}$, ${(p_-x)//2}$, ${p_-x-(p_-x)//2}$."),
             ("Нөгөө хоёр талын нийлбэрийг хамгийн урт талаар илэрхийлээрэй.", "Write the sum of the other two sides in terms of the longest one."), [f"{p_}-{x} > {x}", f"{p_}-{x+1} <= {x+1}", f"{(p_-x)//2} <= {x}"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Тэнцүү гурвалжны харгалзах хэсгүүд", "Corresponding parts of congruent triangles"),
         ("$\\triangle ABC \\cong \\triangle DEF$ бичлэгт үсгийн дараалал нь харгалзааг заана.", "In $\\triangle ABC \\cong \\triangle DEF$ the order of the letters shows which parts match."),
         ("Тэнцүү байдлын бичлэгээс харгалзах тал, өнцгийг зөв унших.", "Read matching sides and angles correctly from a congruence statement."),
         ("Нэгдүгээр, хоёрдугаар, гуравдугаар үсгүүдийг хооронд нь харгалзуулна.", "Match the first letters, the second letters and the third letters."))


@D.kind("figure", 1, [((7, 5, 6), "KLM", "LKM", 180, 1), ((5, 8, 6), "PQR", "RPQ", 100, 0), ((6, 4.5, 8), "MNT", "TNM", -140, 1)])
def _(s, names, o, rot, flip):
    A_, B_, C_ = by_sides(*s)
    k = 5.5 / max(s)
    q = [(x * k * (-1 if flip else 1), y * k) for x, y in (A_, B_, C_)]
    q = [(x * cos(radians(rot)) - y * sin(radians(rot)), x * sin(radians(rot)) + y * cos(radians(rot))) for x, y in q]
    f = [(x * k, y * k) for x, y in (A_, B_, C_)]
    dx = max(x for x, _ in f) + 1.8 - min(x for x, _ in q)
    dy = (max(y for _, y in f) + min(y for _, y in f) - max(y for _, y in q) - min(y for _, y in q)) / 2
    p = {**dict(zip("ABC", f)), **{l: (x + dx, y + dy) for l, (x, y) in zip(o, q)}}
    a, b, c = o
    ok(p, ("AB", a + b), ("BC", b + c), ("CA", c + a))
    t = lambda w: f"${w}$"
    return P(f"Зурагт тэнцүү талуудыг ижил тооны зураасаар тэмдэглэсэн. $ABC$ гурвалжинтай тэнцүү гурвалжныг оройнуудынх нь харгалзах дарааллаар бичээрэй: ${tri_('ABC')} \\cong \\triangle\\,?$", f"In the figure equal sides carry the same number of marks. Complete the statement with the letters of the triangle congruent to $ABC$ in matching order: ${tri_('ABC')} \\cong \\triangle\\,?$",
             t(o), [(t(w), "order") for w in dict.fromkeys((names, o[::-1], b + c + a, b + a + c)) if w != o],
             (f"$AB$, $BC$ хоёр $B$ дээр уулзана. Ижил тэмдэгтэй ${a+b}$, ${b+c}$ талууд ${b}$ дээр уулзана. Иймд $A \\to {a}$, $B \\to {b}$, $C \\to {c}$.", f"$AB$ and $BC$ meet at $B$. The sides with the same marks, ${a+b}$ and ${b+c}$, meet at ${b}$. So $A \\to {a}$, $B \\to {b}$, $C \\to {c}$."),
             ("Нэг ба хоёр зураастай талууд аль оройд уулзаж байна вэ?", "At which corner do the sides with one and two marks meet?"), same(p, ("AB", a + b), ("BC", b + c), ("CA", c + a)),
             fig=fig(p, [seg("A", "B", ticks=1), seg("B", "C", ticks=2), seg("C", "A", ticks=3), seg(a, b, ticks=1), seg(b, c, ticks=2), seg(c, a, ticks=3)]))


@D.kind("figure", 2, [((-5, -1), (-1, -1), (-4, 2), (3, -3), (3, 1)), ((-5, 3), (-5, -2), (-3, 1), (1, 2), (6, 2)), ((-2, -5), (-6, -5), (-5, -2), (2, 5), (2, 1))])
def _(a, b, c, e, f):
    # C = A + s(B-A) + t·normal; both signs of t
    L = abs(b[0] - a[0]) + abs(b[1] - a[1])
    v, w, u = (b[0] - a[0], b[1] - a[1]), (c[0] - a[0], c[1] - a[1]), (f[0] - e[0], f[1] - e[1])
    s, t = Q(v[0] * w[0] + v[1] * w[1], L * L), Q(abs(v[0] * w[1] - v[1] * w[0]), L * L)
    pos = lambda s, g: (e[0] + s * u[0] - g * t * u[1], e[1] + s * u[1] + g * t * u[0])
    F1, F2 = sorted([pos(s, 1), pos(s, -1)], reverse=True)
    G1, G2 = sorted([pos(1 - s, 1), pos(1 - s, -1)], reverse=True)
    assert all(abs(z) <= 6 for q in (F1, F2, G1, G2) for z in q)
    two = lambda p_, q: f"${pt(*p_)},\\ {pt(*q)}$"
    return P(f"${tri_('ABC')} \\cong {tri_('DEF')}$ бөгөөд $D$, $E$ цэг зурагт өгөгджээ. $F$ цэгийн байрлал хоёр байж болно. Хоёулангийнх нь координатыг бичээрэй.", f"${tri_('ABC')} \\cong {tri_('DEF')}$, and the points $D$ and $E$ are shown in the figure. There are two possible positions for $F$. Write the coordinates of both.",
             two(F1, F2), [(two(G1, G2), "order", ("Энд $F$ нь $E$-ээс $C$ ба $A$ хоёрын зайд байна. $A$ нь $D$-тэй харгалзана.", "Here $F$ is as far from $E$ as $C$ is from $A$. But $A$ matches $D$.")), (f"${pt(*F1)}$", "one-of-two", ("$DE$ шулууны нөгөө талд бас нэг байрлал бий.", "There is another position on the other side of the line $DE$.")), (f"${pt(*F2)}$", "one-of-two", ("$DE$ шулууны нөгөө талд бас нэг байрлал бий.", "There is another position on the other side of the line $DE$."))],
             (f"$AB = DE = {L}$. $C$ нь $A$-аас $AB$ дагуу ${rat(s*L)}$ нэгж, $AB$-аас ${rat(t*L)}$ нэгж зайтай. $D$-ээс $DE$ дагуу ${rat(s*L)}$, түүнээс хоёр тийш ${rat(t*L)}$ нэгж тоолоход ${pt(*F1)}$ ба ${pt(*F2)}$ гарна.", f"$AB = DE = {L}$. $C$ is ${rat(s*L)}$ along $AB$ from $A$ and ${rat(t*L)}$ away from $AB$. Counting ${rat(s*L)}$ from $D$ along $DE$ and ${rat(t*L)}$ to either side gives ${pt(*F1)}$ and ${pt(*F2)}$."),
             ("$C$ цэг $A$-аас аль зүгт хэдэн нүд зайтай байгааг тоолоод, $D$-ээс мөн адил тоолоорой.", "Count how $C$ lies from $A$, then count the same way from $D$."),
             [f"Eq(({a[0]-c[0]})**2+({a[1]-c[1]})**2, ({F[0]}-({e[0]}))**2+({F[1]}-({e[1]}))**2)" for F in (F1, F2)] + [f"Eq(({b[0]-c[0]})**2+({b[1]-c[1]})**2, ({F[0]}-({f[0]}))**2+({F[1]}-({f[1]}))**2)" for F in (F1, F2)],
             fig=plane(paths=[[a, b, c, a], [e, f]], points=[(*a, "A"), (*b, "B"), (*c, "C"), (*e, "D"), (*f, "E")]))


@D.kind("figure", 2, [(20, 6), (25, 9), (31, 11)])
def _(t, m):
    c, x = (t + m) // 2, (t - m) // 2
    h, k = c * .62, c * .4
    p = {"A": (0, 0), "D": (x, 0), "B": (c, 0), "E": (t, 0), "C": (k, h), "F": (x + k, h)}
    ok(p, ("AB", "DE"), ("AC", "DF"), ("BC", "EF"))
    return P(f"${tri_('ABC')} \\cong {tri_('DEF')}$ бөгөөд $A$, $D$, $B$, $E$ цэгүүд нэг шулуун дээр энэ дарааллаар оршино. $AE = {t}$ см, $DB = {m}$ см бол $AD$ хэдэн сантиметр вэ?", f"${tri_('ABC')} \\cong {tri_('DEF')}$, and $A$, $D$, $B$, $E$ lie on one line in this order. $AE = {t}$ cm and $DB = {m}$ cm. How many centimetres is $AD$?",
             n(x), [(n(t - m), "half-way", ("Энэ нь $AD$ ба $BE$ хоёрын нийлбэр.", "That is $AD$ and $BE$ together.")), (n(c), "half-way", ("Энэ нь $AB$ тал.", "That is the side $AB$.")), (n(Q(t, 2)), "wrong-idea", ("$D$ нь $AE$-ийн дундаж цэг биш.", "$D$ is not the midpoint of $AE$."))],
             (f"$AB = DE$. Хоёулангаас нь ерөнхий $DB$ хэсгийг хасвал $AD = BE$. $AD + BE = {t} - {m} = {t-m}$, $AD = {x}$ см.", f"$AB = DE$. Taking the shared part $DB$ away from both leaves $AD = BE$. $AD + BE = {t} - {m} = {t-m}$, so $AD = {x}$ cm."),
             ("$AB$ ба $DE$ хоёрт ерөнхий хэсэг байна.", "$AB$ and $DE$ share a part."), [f"Eq({x}+{m}+{x}, {t})", f"Eq({x}+{m}, {c})"],
             fig=fig(p, [seg("A", "E"), *path("ACB"), *path("DFE")], height=170))


@D.kind("reverse", 3, [("ACB", "3x - 1", "x + 9", "x + 2", 5), ("BAC", "2x", "2x + 3", "4x - 7", 5), ("BCA", "2x + 1", "x + 5", None, 4)])
def _(o, ab, s2, s3, x):
    ev = lambda t: int(eval(t.replace("x", f"*{x}").replace(" *", " 1*") if not t.startswith("x") else "1*" + str(x) + t[1:]))
    v = [ev(t) for t in (ab, s2, s3) if t]
    if o == "ACB":     # AB = AC
        side, given = ("AB", "AC"), f"$AB = {ab}$, $AC = {s2}$, $BC = {s3}$"
        eq, big, base = f"{ab} = {s2}", v[0], v[2]
        assert v[0] == v[1]
    elif o == "BAC":   # BC = AC
        side, given = ("BC", "AC"), f"$AB = {ab}$, $BC = {s2}$, $AC = {s3}$"
        eq, big, base = f"{s2} = {s3}", v[1], v[0]
        assert v[1] == v[2]
    else:              # all equal
        side, given = ("AB", "BC"), f"$AB = {ab}$, $BC = {s2}$"
        eq, big, base = f"{ab} = {s2}", v[0], v[0]
        assert v[0] == v[1]
    per = 2 * big + base
    last = ("Эхний ба хоёр дахь бичлэгт $AB = BC$, $BC = CA$ гарч, гурван тал бүгд тэнцүү.", "The statement gives $AB = BC$ and $BC = CA$, so all three sides are equal.") if o == "BCA" else (f"Бичлэгээс ${side[0]} = {side[1]}$.", f"The statement gives ${side[0]} = {side[1]}$.")
    if o == "BCA":
        last = ("Бичлэгээс $AB = BC$, $BC = CA$ тул гурван тал бүгд тэнцүү.", last[1])
    return P(f"${tri_('ABC')} \\cong {tri_(o)}$ бөгөөд {given}. $ABC$ гурвалжны периметрийг олоорой.", f"${tri_('ABC')} \\cong {tri_(o)}$, and {given}. Find the perimeter of triangle $ABC$.",
             n(per), [(n(x), "x-only"), (n(2 * big), "half-way", ("Гурав дахь тал орхигдсон.", "The third side is missing.")), (n(big), "half-way", ("Энэ нь нэг талын урт.", "That is the length of one side."))],
             (f"{last[0]} ${eq}$, $x = {x}$. Талууд ${big}$, ${big}$, ${base}$, периметр ${per}$.", f"{last[1]} ${eq}$, so $x = {x}$. The sides are ${big}$, ${big}$, ${base}$ and the perimeter is ${per}$."),
             (f"$A$, $B$, $C$ үсэг ${o[0]}$, ${o[1]}$, ${o[2]}$-{'тай' if o[2] == 'A' else 'тэй'} дарааллаараа харгалзана. Аль талууд тэнцүү болох вэ?", f"$A$, $B$, $C$ match ${o[0]}$, ${o[1]}$, ${o[2]}$ in order. Which sides must be equal?"),
             [f"Eq(({eq.split(' = ')[0]}).subs(x,{x}), ({eq.split(' = ')[1]}).subs(x,{x}))".replace("4x", "4*x").replace("3x", "3*x").replace("2x", "2*x"), f"Eq(2*{big}+{base}, {per})"])


@D.kind("open", 3, [((5, 5, 8), 2), ((7, 7, 7), 6), ((4, 6, 9), 1)])
def _(s, x):
    a, b, c = s
    w = [(n(1), "order", ("$AB = BC$ тул $A$ ба $C$-г сольж болно. Өөр зөв бичлэг бас бий.", "$AB = BC$, so $A$ and $C$ can change places. There is another true statement.")), (n(2), "order", ("Тэнцүү талуудын тоог дахин хараарай.", "Look again at how many sides are equal.")), (n(6), "order", ("Энэ нь бүх боломжит дарааллын тоо. Талууд бүгд тэнцүү биш тул зарим нь худал.", "That is the number of all orders. The sides are not all equal, so some of them are false.")),
         (n(3), "order", ("Дараалал бүрийг нэг нэгээр нь бичиж шалгаарай.", "Write out the orders one by one and test them.")), (n(0), "order", ("Гурван талын урт адил тул дор хаяж нэг зөв бичлэг бий.", "The three side lengths agree, so there is at least one true statement."))]
    if x == 6:
        w = w[1:2] + [(n(1), "order", ("Гурван тал бүгд тэнцүү. Өөр дараалал бас зөв.", "All three sides are equal. Other orders are true as well."))] + w[3:4]
    if x == 1:
        w = w[1:4]
    why = {2: ("$AB = BC$ тул $\\triangle ABC \\cong \\triangle DEF$ ба $\\triangle ABC \\cong \\triangle FED$ хоёр үнэн.", "$AB = BC$, so $\\triangle ABC \\cong \\triangle DEF$ and $\\triangle ABC \\cong \\triangle FED$ are true."),
           6: ("Бүх тал тэнцүү тул дурын дараалал үнэн: $3 \\cdot 2 \\cdot 1 = 6$.", "All the sides are equal, so every order is true: $3 \\cdot 2 \\cdot 1 = 6$."),
           1: ("Талууд бүгд өөр тул зөвхөн $\\triangle ABC \\cong \\triangle DEF$ үнэн.", "The sides are all different, so only $\\triangle ABC \\cong \\triangle DEF$ is true.")}[x]
    return P(f"$AB = DE = {a}$, $BC = EF = {b}$, $CA = FD = {c}$. ${tri_('ABC')} \\cong \\triangle\\,?$ бичлэгт $D$, $E$, $F$ үсгийг хэдэн янзын дарааллаар бичихэд үнэн байх вэ?", f"$AB = DE = {a}$, $BC = EF = {b}$, $CA = FD = {c}$. In how many orders can the letters $D$, $E$, $F$ be written in ${tri_('ABC')} \\cong \\triangle\\,?$ so that the statement is true?",
             n(x), w, why, ("Тэнцүү талтай гурвалжныг эргүүлж, хөмөрч тавибал юу болох вэ?", "What happens if a triangle with equal sides is turned or flipped over?"),
             [f"Eq(Sum(1,(k,1,1)).doit()+{'+'.join(f'Piecewise((1, And(Eq({q[0]},{a}),Eq({q[1]},{b}),Eq({q[2]},{c}))),(0,True))' for q in ((a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)))}, {x})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Тэнцүү байдлын шалгуур", "The congruence tests"),
         (f"Хүчинтэй шалгуурууд: {MN5}. ӨӨӨ ба ТТӨ хангалтгүй.", f"The valid tests are {EN5}. AAA and SSA are not enough."),
         ("Өгөгдөл хангалттай эсэхийг, дутуу байгаа тэнцлийг тодорхойлох.", "Decide whether the data are enough and which equality is missing."),
         ("Тэнцүү хэсгүүдийг тоолоод, өнцөг талуудын хооронд, тал өнцгүүдийн хооронд байгаа эсэхийг шалгана.", "Count the equal parts, then check whether the angle lies between the sides or the side between the angles."))


@E.kind("figure", 1, [("SSS",), ("ASA",), ("HL",)])
def _(k):
    B_ = {"SSS": (2.4, 2.6), "ASA": (3.4, 2.8), "HL": at((3.5, 0), 3.5, 112)}[k]
    p = {"A": (0.0, 0.0), "B": B_, "C": (7.0, 0.0), "D": (B_[0], -B_[1])}
    ok(p, ("AB", "AD"), ("BC", "DC"), *([("ABC", 90)] if k == "HL" else []))
    m = {"SSS": [seg("A", "B", ticks=1), seg("A", "D", ticks=1), seg("B", "C", ticks=2), seg("D", "C", ticks=2)],
         "ASA": [*path("ABCDA"), ang("A", "B", "C", arcs=1), ang("A", "D", "C", arcs=1), ang("C", "B", "A", arcs=2), ang("C", "D", "A", arcs=2)],
         "HL": [seg("A", "B", ticks=1), seg("A", "D", ticks=1), seg("B", "C"), seg("D", "C"), ang("B", "A", "C", right=True), ang("D", "A", "C", right=True)]}[k]
    why = {"SSS": ("$AB = AD$, $BC = DC$ бөгөөд $AC$ ерөнхий тал. Гурван тал нь тэнцүү: ТТТ.", "$AB = AD$, $BC = DC$, and $AC$ is a common side. Three sides are equal: SSS."),
           "ASA": ("$A$ дээрх хоёр өнцөг, $C$ дээрх хоёр өнцөг тэнцүү. Тэдний хоорондох $AC$ тал ерөнхий: ӨТӨ.", "The two angles at $A$ are equal and so are the two at $C$. The side $AC$ between them is common: ASA."),
           "HL": ("Хоёр гурвалжин тэгш өнцөгт. $AC$ ерөнхий гипотенуз, $AB = AD$ катет: ГК.", "Both triangles are right-angled. $AC$ is the common hypotenuse and $AB = AD$ are legs: HL.")}[k]
    fb = {"SAS": ("ТӨТ-д хоёр хос тал ба тэдний хоорондох өнцөг хэрэгтэй. Энд тийм өгөгдөл алга.", "SAS needs two pairs of sides and the angles between them. That is not what is given here."),
          "AAS": ("ӨӨТ-д хоёр хос өнцөг ба хоорондох биш тал хэрэгтэй. Энд тийм өгөгдөл алга.", "AAS needs two pairs of angles and a side that is not between them. That is not what is given here."),
          "SSS": ("$BC = DC$ гэж өгөөгүй байна.", "$BC = DC$ is not given."), "HL": ("Тэгш өнцөг тэмдэглээгүй байна.", "No right angle is marked.")}
    return P(f"Зурагт тэнцүү хэсгүүдийг тэмдэглэжээ. ${tri_('ABC')} \\cong {tri_('ADC')}$ гэдгийг шууд батлах шалгуурыг бичээрэй ({MN5}).", f"Equal parts are marked in the figure. Write the test that directly proves ${tri_('ABC')} \\cong {tri_('ADC')}$ ({EN5}).",
             T[k], [(T[w], "test", fb[w]) for w in ("SAS", "AAS", "SSS", "HL") if w != k], why,
             ("$AC$ тал хоёр гурвалжинд хоёуланд нь бий.", "The side $AC$ belongs to both triangles."), same(p, ("AB", "AD"), ("BC", "DC")),
             fig=fig(p, [*m, seg("A", "C")]))


@E.kind("reverse", 2, [("SAS",), ("ASA",), ("AAS",)])
def _(k):
    p = {"A": (0.0, 0.0), "B": (0.6, 3.6), "O": (4.0, 1.8)}
    p["D"], p["C"] = on(p["A"], p["O"], 2), on(p["B"], p["O"], 2)
    ok(p, ("OA", "OD"), ("OB", "OC"), ("AOB", "DOC"))
    side = k == "SAS"
    ans = {"SAS": "$OB,\\ OC$", "ASA": "$A,\\ D$", "AAS": "$B,\\ C$"}[k]
    ask = (("Өөр ямар хоёр хэрчим тэнцүү байх ёстой вэ?", "Which two other segments must be equal?") if side else ("Өөр ямар хоёр оройн өнцөг тэнцүү байх ёстой вэ? Хоёр үсэг бичээрэй.", "At which two other corners must the angles be equal? Write two letters."))
    fb = {"SAS": [("$AB,\\ DC$", ("Тэгвэл босоо өнцөг тэнцүү талуудын хооронд байхгүй. Энэ нь ТТӨ.", "Then the vertical angle is not between the equal sides. That is SSA.")), ("$OB,\\ OD$", ("Эдгээр хэрчим харгалзахгүй. $OD$ нь $OA$-тай харгалзана.", "These segments do not correspond. $OD$ matches $OA$.")), ("$AB,\\ OC$", ("Эдгээр хэрчим харгалзахгүй.", "These segments do not correspond."))],
          "ASA": [("$B,\\ C$", ("$OA$ тал $O$ ба $B$ өнцгийн хооронд биш. Энэ нь ӨӨТ болно.", "The side $OA$ is not between the angles at $O$ and $B$. That would be AAS.")), ("$A,\\ C$", ("Эдгээр өнцөг харгалзахгүй. $OA = OD$ тул $A$ нь $D$-тэй харгалзана.", "These angles do not correspond. $OA = OD$, so $A$ matches $D$.")), ("$B,\\ D$", ("Эдгээр өнцөг харгалзахгүй. $OA = OD$ тул $D$ нь $A$-тай харгалзана.", "These angles do not correspond. $OA = OD$, so $D$ matches $A$."))],
          "AAS": [("$A,\\ D$", ("$OA$ тал $O$ ба $A$ өнцгийн хооронд байна. Энэ нь ӨТӨ болно.", "The side $OA$ is between the angles at $O$ and $A$. That would be ASA.")), ("$A,\\ C$", ("Эдгээр өнцөг харгалзахгүй. $OA = OD$ тул $A$ нь $D$-тэй харгалзана.", "These angles do not correspond. $OA = OD$, so $A$ matches $D$.")), ("$B,\\ D$", ("Эдгээр өнцөг харгалзахгүй. $OA = OD$ тул $D$ нь $A$-тай харгалзана.", "These angles do not correspond. $OA = OD$, so $D$ matches $A$."))]}[k]
    why = {"SAS": ("$OA = OD$ ба $O$ дээрх босоо өнцгүүд тэнцүү. Тэр өнцгийн нөгөө тал $OB = OC$ байвал ТӨТ биелнэ.", "$OA = OD$ and the vertical angles at $O$ are equal. With the other side of that angle, $OB = OC$, we have SAS."),
           "ASA": ("$O$ дээрх босоо өнцгүүд тэнцүү, $OA = OD$. Тал хоёр өнцгийн хооронд байх тул $\\angle A = \\angle D$ хэрэгтэй.", "The vertical angles at $O$ are equal and $OA = OD$. The side must lie between the two angles, so $\\angle A = \\angle D$ is needed."),
           "AAS": ("$O$ дээрх босоо өнцгүүд тэнцүү, $OA = OD$. Тал хоёр өнцгийн хооронд биш байх тул $\\angle B = \\angle C$ хэрэгтэй.", "The vertical angles at $O$ are equal and $OA = OD$. The side must not lie between the two angles, so $\\angle B = \\angle C$ is needed.")}[k]
    return P(f"$AD$ ба $BC$ хэрчим $O$ цэгт огтлолцож, $OA = OD$. ${tri_('AOB')} \\cong {tri_('DOC')}$ гэдгийг {T[k][0]} шалгуураар батлах гэж байна. {ask[0]}", f"The segments $AD$ and $BC$ meet at $O$, and $OA = OD$. We want to prove ${tri_('AOB')} \\cong {tri_('DOC')}$ by {T[k][1]}. {ask[1]}",
             ans, [(w, "wrong-pair", f) for w, f in fb], why, ("Босоо өнцөг тэнцүү гэдгийг бэлэн мэдэж байна.", "The vertical angles are already known to be equal."),
             same(p, ("OA", "OD"), ("OB", "OC")) + [f"Abs({an(p, 'OAB')}-{an(p, 'ODC')}) < Rational(1,1000)"],
             fig=fig(p, [seg("A", "O", ticks=1), seg("O", "D", ticks=1), seg("B", "C"), seg("A", "B"), seg("D", "C")]))


@E.kind("multi-step", 3, [((50, 60, 8), (70, 50), "EF", ("DE", "DF")), ((40, 75, 9), (40, 65), "DF", ("DE", "EF")), ((80, 35, 11), (65, 35), "EF", ("DE", "DF"))])
def _(u, v, x, w):
    a, b, c = u
    e, f = v
    g, h = 180 - a - b, 180 - e - f
    ang3 = dict(zip("DEF", (e, f, h)))
    opp = ({"D", "E", "F"} - set(x)).pop()
    assert ang3[opp] == g and sorted(ang3.values()) == sorted((a, b, g)) and len({a, b, g}) == 3
    return P(f"$ABC$ гурвалжинд $\\angle A = {a}^\\circ$, $\\angle B = {b}^\\circ$, $AB = {c}$ см. $DEF$ гурвалжинд $\\angle D = {e}^\\circ$, $\\angle E = {f}^\\circ$. Хоёр гурвалжин тэнцүү байхын тулд $DEF$ гурвалжны аль тал ${c}$ см байх ёстой вэ?", f"In triangle $ABC$, $\\angle A = {a}^\\circ$, $\\angle B = {b}^\\circ$ and $AB = {c}$ cm. In triangle $DEF$, $\\angle D = {e}^\\circ$ and $\\angle E = {f}^\\circ$. Which side of triangle $DEF$ must be ${c}$ cm long for the two triangles to be congruent?",
             f"${x}$", [(f"${w[0]}$", "wrong-pair", (f"${w[0]}$ талын хоёр үзүүрийн өнцөг ${a}^\\circ$ ба ${b}^\\circ$ биш.", f"The angles at the ends of ${w[0]}$ are not ${a}^\\circ$ and ${b}^\\circ$.")), (f"${w[1]}$", "wrong-pair", (f"${w[1]}$ талын хоёр үзүүрийн өнцөг ${a}^\\circ$ ба ${b}^\\circ$ биш.", f"The angles at the ends of ${w[1]}$ are not ${a}^\\circ$ and ${b}^\\circ$.")), (("аль ч тал байж болно", "any side"), "wrong-pair", ("Тал тэнцүү өнцгүүдийн хооронд байх ёстой. Өөр тал авбал хэмжээ нь өөр болно.", "The side must lie between the equal angles. With another side the size would be different."))],
             (f"$\\angle F = 180^\\circ - {e}^\\circ - {f}^\\circ = {h}^\\circ$. $AB$ тал ${a}^\\circ$ ба ${b}^\\circ$ өнцгийн хооронд байна. $DEF$ гурвалжинд ийм хоёр өнцгийн хоорондох тал нь ${x}$ (ӨТӨ).", f"$\\angle F = 180^\\circ - {e}^\\circ - {f}^\\circ = {h}^\\circ$. The side $AB$ lies between the angles ${a}^\\circ$ and ${b}^\\circ$. In triangle $DEF$ the side between those two angles is ${x}$ (ASA)."),
             ("$\\angle F$-ийг олоод, $AB$ ямар хоёр өнцгийн хооронд байгааг хараарай.", "Find $\\angle F$, then see which two angles $AB$ lies between."), [f"Eq(180-{e}-{f}, {h})", f"Eq({ang3[x[0]]}+{ang3[x[1]]}, {a}+{b})", f"Eq({ang3[x[0]]}*{ang3[x[1]]}, {a}*{b})"])


ROWS = {"sas": ("AB = DE", "BC = EF", "\\angle B = \\angle E"), "ssa": ("AB = DE", "BC = EF", "\\angle A = \\angle D"), "aaa": ("\\angle A = \\angle D", "\\angle B = \\angle E", "\\angle C = \\angle F"),
        "aas": ("\\angle A = \\angle D", "\\angle C = \\angle F", "AB = DE"), "hl": ("\\angle C = \\angle F = 90^\\circ", "AB = DE", "BC = EF"), "ssa2": ("AC = DF", "AB = DE", "\\angle B = \\angle E"),
        "sss": ("AB = DE", "BC = EF", "CA = FD"), "asa": ("\\angle B = \\angle E", "BC = EF", "\\angle C = \\angle F")}
RT = {"sas": "SAS", "aas": "AAS", "hl": "HL", "sss": "SSS", "asa": "ASA"}


@E.kind("recall", 2, [(("sas", "ssa", "aaa", "aas"),), (("hl", "ssa2", "sss", "asa"),), (("ssa2", "aaa", "asa", "ssa"),)])
def _(rows):
    x = sum(r in RT for r in rows)
    body = [[f"${i + 1}$", ", ".join(f"${c}$" for c in ROWS[r])] for i, r in enumerate(rows)]
    good = [(i + 1, RT[r]) for i, r in enumerate(rows) if r in RT]
    say = [", ".join(f"${i}$ ({T[t][k]})" for i, t in good) for k in (0, 1)]
    return P(f"Хүснэгтийн мөр бүр тусдаа өгөгдөл. Хэд нь дангаараа ${tri_('ABC')} \\cong {tri_('DEF')}$ гэж батлахад хангалттай вэ?{table(['№', 'Өгөгдсөн нь'], body)}", f"Each line of the table is a separate set of data. How many of them are enough on their own to prove ${tri_('ABC')} \\cong {tri_('DEF')}$?{table(['No.', 'Given'], body)}",
             n(x), [(n(x + 1), "ssa", ("ӨӨӨ эсвэл ТТӨ өгөгдлийг хангалттай гэж тоолжээ.", "An AAA or SSA line was counted as enough.")), (n(x - 1), "test", ("Хүчинтэй нэг шалгуурыг орхижээ. Мөр бүрийг дахин шалгаарай.", "A valid test was missed. Check each line again.")), (n(4) if x != 3 else n(1), "ssa", ("Мөр бүрд өнцөг хаана байгааг зураг дээр тэмдэглэж үзээрэй.", "Sketch each line and mark where the angle lies."))],
             (f"Хангалттай нь: {say[0]}. Бусад нь ӨӨӨ эсвэл ТТӨ тул хангалтгүй.", f"Enough: {say[1]}. The others are AAA or SSA, which are not enough."),
             ("Мөр бүрийн хэсгүүдийг хоёр гурвалжин дээр тэмдэглэж үзээрэй.", "Mark the parts of each line on a sketch of two triangles."), None)


@E.kind("explain", 2, [("always",), ("sometimes",), ("never",)])
def _(k):
    st, i, why = {
        "always": (("Периметр нь тэнцүү хоёр адил талт гурвалжин тэнцүү байна.", "Two equilateral triangles with equal perimeters are congruent."), 0, ("Тал бүр нь периметрийн гуравны нэг тул гурван тал нь тэнцүү: ТТТ.", "Each side is one third of the perimeter, so the three sides agree: SSS.")),
        "sometimes": (("Гипотенузууд нь тэнцүү хоёр тэгш өнцөгт гурвалжин тэнцүү байна.", "Two right triangles with equal hypotenuses are congruent."), 1, ("Хурц өнцгүүд нь адил бол тэнцүү, өөр бол тэнцүү биш. Гипотенузаас гадна нэг катет эсвэл нэг хурц өнцөг хэрэгтэй.", "They are congruent if the acute angles agree and not congruent if they differ. Besides the hypotenuse, a leg or an acute angle is needed.")),
        "never": (("Хурц өнцөгт гурвалжин мохоо өнцөгт гурвалжинтай тэнцүү байна.", "An acute triangle is congruent to an obtuse triangle."), 2, ("Тэнцүү гурвалжны харгалзах өнцгүүд тэнцүү. Хурц өнцөгт гурвалжинд мохоо өнцөгтэй тэнцэх өнцөг байхгүй.", "Congruent triangles have equal angles. No angle of an acute triangle equals the obtuse angle."))}[k]
    W3 = [("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never")]
    fb = [("Энэ нь биелэхгүй хос гурвалжин бий.", "There is a pair of triangles for which it is false."), ("Ийм хос гурвалжин бүрийн хувьд хариу нь ижил.", "The answer is the same for every such pair."), ("Энэ нь биелэх хос гурвалжин бий.", "There is a pair of triangles for which it is true.")]
    return P(f"Дараах өгүүлбэр хэр олон тохиолдолд үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн хариултын нэгийг бичээрэй. «{st[0]}»", f"Is this sentence true always, sometimes or never? Write that word. “{st[1]}”",
             W3[i], [(W3[j], "claim", fb[j]) for j in range(3) if j != i] + [(("мэдэх боломжгүй", "cannot be known"), "claim", ("Тэнцүү байдлын шалгуураар шийдэж болно.", "The congruence tests decide it."))],
             why, ("Өгүүлбэрт тохирох хоёр гурвалжныг өөр өөрөөр зурж үзээрэй.", "Draw two triangles that fit the sentence in different ways."), None)


@E.kind("modelling", 3, [((2, -1), (1, .5), 1.5, 4.8), ((3, -2), (1, 1), 1.5, 5.5), ((4, -3), (2, -.6), 1.2, 4.6)])
def _(u, v, x, h):
    e = lambda t: f"{'' if t[0] == 1 else t[0]}x {'-' if t[1] < 0 else '+'} {abs(t[1]):g}"
    b = round(u[0] * x + u[1], 6)
    assert abs(b - (v[0] * x + v[1])) < 1e-9
    p = {"A": (0, h), "H": (0, 0), "B": (-b, 0), "C": (b, 0), "l": (-b - 1.2, 0), "r": (b + 1.2, 0)}
    ok(p, ("AB", "AC"))
    q = lambda t: f"{t:g}"
    r = [q(z) for z in (2 * b, b, x, 4 * b)]
    return P(f"Тэгш газар босоо зогсох $AH$ баганын $A$ оройгоос ижил урттай $AB$, $AC$ хоёр трос татжээ. $BH = {e(u)}$, $HC = {e(v)}$ (метрээр). $B$, $H$, $C$ нэг шулуун дээр бол $BC$ зай хэдэн метр вэ?", f"Two cables $AB$ and $AC$ of equal length run from the top $A$ of a vertical mast $AH$ to level ground. $BH = {e(u)}$ and $HC = {e(v)}$, in metres. $B$, $H$, $C$ lie on one line. How many metres is the distance $BC$?",
             f"${r[0]}$", [(f"${r[1]}$", "half-way", ("Энэ нь $BH$. Бүтэн $BC$ хоёр дахин урт.", "That is $BH$. The whole of $BC$ is twice as long.")), (f"${r[2]}$", "x-only"), (f"${r[3]}$", "wrong-idea", ("Нэг удаа илүү хоёр дахин авчээ.", "It was doubled once too often."))],
             (f"$ABH$ ба $ACH$ тэгш өнцөгт гурвалжинд $AB = AC$ гипотенуз, $AH$ ерөнхий катет: ГК. Иймд $BH = HC$: ${e(u)} = {e(v)}$, $x = {q(x)}$. $BH = {r[1]}$, $BC = {r[0]}$ м.", f"In the right triangles $ABH$ and $ACH$ the hypotenuses $AB = AC$ are equal and the leg $AH$ is common: HL. So $BH = HC$: ${e(u)} = {e(v)}$, $x = {q(x)}$. $BH = {r[1]}$ and $BC = {r[0]}$ m."),
             ("$AH$ баган хоёр тэгш өнцөгт гурвалжны ерөнхий катет.", "The mast $AH$ is a common leg of two right triangles."), [f"Eq(Rational('{x}')*{u[0]}+Rational('{u[1]}'), Rational('{x}')*{v[0]}+Rational('{v[1]}'))", f"Eq(2*(Rational('{x}')*{u[0]}+Rational('{u[1]}')), Rational('{r[0]}'))"],
             fig=fig(p, [seg("l", "r"), seg("A", "H"), seg("A", "B", ticks=1), seg("A", "C", ticks=1), ang("H", "A", "C", right=True)], show="ABCH"))


@E.kind("figure", 3, [(30, 65), (40, 68), (25, 58)])
def _(a, c):
    y, x = 180 - c, c - a
    A_, B_ = (0.0, 0.0), at((0, 0), 8, a)
    k = 8 * sin(radians(a)) / sin(radians(c))
    C_ = (B_[0] + k * cos(radians(c)), 0.0)
    D_ = (B_[0] - k * cos(radians(c)), 0.0)
    p = {"A": A_, "B": B_, "C": C_, "D": D_}
    ok(p, ("BD", "BC"), ("BAC", a), ("BCA", c), ("ADB", y), ("ABD", x))
    return P(f"$D$ цэг $AC$ тал дээр, $BD = BC$. $\\angle A = {a}^\\circ$, $\\angle C = {c}^\\circ$. $ABC$ ба $ABD$ гурвалжин хоёр тал, нэг өнцгөөрөө адил боловч тэнцүү биш. $\\angle ABD$ хэдэн градус вэ?", f"$D$ is on side $AC$ and $BD = BC$. $\\angle A = {a}^\\circ$ and $\\angle C = {c}^\\circ$. Triangles $ABC$ and $ABD$ agree in two sides and one angle, yet they are not congruent. How many degrees is $\\angle ABD$?",
             d(x), [(d(180 - a - c), "ssa", ("Энэ нь $\\angle ABC$. $ABD$ гурвалжин түүнтэй тэнцүү биш (ТТӨ).", "That is $\\angle ABC$. Triangle $ABD$ is not congruent to that one (SSA).")), (d(y), "other-angle", ("Энэ нь $\\angle ADB$.", "That is $\\angle ADB$.")), (d(180 - 2 * c), "other-angle", ("Энэ нь $\\angle DBC$.", "That is $\\angle DBC$."))],
             (f"$BD = BC$ тул $\\angle BDC = \\angle C = {c}^\\circ$. $\\angle BDC$ нь $ABD$ гурвалжны гадаад өнцөг: $\\angle ABD = {c}^\\circ - {a}^\\circ = {x}^\\circ$.", f"$BD = BC$, so $\\angle BDC = \\angle C = {c}^\\circ$. $\\angle BDC$ is an exterior angle of triangle $ABD$: $\\angle ABD = {c}^\\circ - {a}^\\circ = {x}^\\circ$."),
             ("$BDC$ гурвалжин ямар төрлийнх вэ?", "What type of triangle is $BDC$?"), [f"Eq(180-{a}-(180-{c}), {x})", chk(p, "ABD", x), *same(p, ("BD", "BC"))],
             fig=fig(p, [seg("A", "C"), seg("A", "B"), seg("B", "C", ticks=1), seg("B", "D", ticks=1), ang("A", "B", "C", f"{a}°"), ang("C", "B", "A", f"{c}°")]))


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Баталгаа ба харгалзах хэсгийн дүрэм", "Proofs and corresponding parts"),
          ("Эхлээд гурвалжнууд тэнцүүг баталж, дараа нь харгалзах хэсгүүдийг нь тэнцүү гэж авна.", "First prove the triangles congruent, then use their corresponding parts."),
          ("Тэнцүү гурвалжныг зургаас олж, баталгааны алхмыг нөхөж, өнцөг ба уртыг олох.", "Find congruent triangles in a figure, complete a proof, and find angles and lengths."),
          ("Ерөнхий тал, босоо өнцөг, дотоод солбисон өнцөг нь бэлэн тэнцүү хэсэг болно.", "A common side, vertical angles and alternate interior angles give equal parts for free."))


@F_.kind("modelling", 1, [(35, 28, 41), (40, 52, 63), (26, 45, 37)])
def _(a, b, c):
    A_, B_, T_ = by_sides(b, a, c)   # AB = c, B-O = b, A-O = a
    p = {"A": A_, "B": B_, "O": T_, "D": on(A_, T_, 2), "C": on(B_, T_, 2)}
    ok(p, ("OA", "OD"), ("OB", "OC"), ("AB", "DC"))
    p = {i: (-y, x) for i, (x, y) in p.items()}
    return P(f"Нуурын эрэг дээрх $A$, $B$ хоёр цэгийн хоорондох зайг шууд хэмжиж болохгүй. Газар дээр $O$ цэг авч, $AO$, $BO$-г үргэлжлүүлэн $OD = OA = {a}$ м, $OC = OB = {b}$ м болгоод $CD = {c}$ м гэж хэмжив. $AB$ зай хэдэн метр вэ?", f"The distance between two points $A$ and $B$ on the shore of a lake cannot be measured directly. A point $O$ is taken on land, $AO$ and $BO$ are extended so that $OD = OA = {a}$ m and $OC = OB = {b}$ m, and $CD = {c}$ m is measured. How many metres is $AB$?",
             n(c), [(n(a + b), "wrong-idea", ("Энэ нь $O$ цэгээр тойрсон замын урт.", "That is the length of the way round through $O$.")), (n(a), "wrong-pair", ("$AB$ нь $OD$-тэй биш, $DC$-тэй харгалзана.", "$AB$ corresponds to $DC$, not to $OD$.")), (n(b), "wrong-pair", ("$AB$ нь $OC$-тэй биш, $DC$-тэй харгалзана.", "$AB$ corresponds to $DC$, not to $OC$."))],
             (f"$OA = OD$, $OB = OC$, босоо өнцгүүд тэнцүү тул ${tri_('AOB')} \\cong {tri_('DOC')}$ (ТӨТ). Харгалзах талууд: $AB = DC = {c}$ м.", f"$OA = OD$, $OB = OC$ and the vertical angles are equal, so ${tri_('AOB')} \\cong {tri_('DOC')}$ (SAS). Corresponding sides: $AB = DC = {c}$ m."),
             ("$AOB$ ба $DOC$ гурвалжныг харьцуулаарай.", "Compare triangles $AOB$ and $DOC$."), same(p, ("AB", "CD")) + [f"Abs({ln(p, 'A', 'B')}-{c}) < Rational(1,1000)"],
             fig=fig(p, [seg("A", "D"), seg("B", "C"), seg("A", "B", dashed=True), seg("C", "D")]))


@F_.kind("recall", 2, [("ab",), ("bc",), ("kite",)])
def _(k):
    if k == "kite":
        p = {"A": (0.0, 0.0), "B": (2.6, 2.7), "C": (7.0, 0.0), "D": (2.6, -2.7)}
        ok(p, ("AB", "AD"), ("CB", "CD"))
    else:
        p = {"A": (0.0, 0.0), "B": (6.0, 0.0), "C": (8.2, 4.0), "D": (2.2, 4.0)}
        ok(p, ("AB", "CD"), ("BC", "DA"), ("BAC", "DCA"), ("BCA", "DAC"))
    num = {"1": "BAC", "2": "BCA", "3": "DCA", "4": "DAC"}
    x = {"ab": "13", "bc": "24", "kite": "23"}[k]
    Rw = {"ab": [("$AB = CD$", G1), ("$AC$", G2), (None, ("$AB \\parallel CD$",) * 2), ("$\\triangle ABC \\cong \\triangle CDA$", T["SAS"])],
          "bc": [("$BC = AD$", G1), ("$AC$", G2), (None, ("$BC \\parallel AD$",) * 2), ("$\\triangle ABC \\cong \\triangle CDA$", T["SAS"])],
          "kite": [("$AB = AD$, $BC = DC$", G1), ("$AC$", G2), ("$\\triangle ABC \\cong \\triangle ADC$", T["SSS"]), (None, G3)]}[k]
    row = [i for i, r in enumerate(Rw) if r[0] is None][0] + 1
    tb = [table([("№", "No.")[l], ("Дүгнэлт", "Statement")[l], ("Үндэслэл", "Reason")[l]], [[f"${i+1}$", r[0] or "$?$", r[1][l]] for i, r in enumerate(Rw)]) for l in (0, 1)]
    pr = lambda s: f"${s[0]},\\ {s[1]}$"
    fbs = {"ab": {"24": ("Эдгээр өнцөг $BC \\parallel AD$ үед тэнцүү.", "Those angles are equal when $BC \\parallel AD$."), "14": ("Эдгээр өнцөг хоёулаа $A$ дээр байна, солбисон өнцөг биш.", "Both of those angles are at $A$. They are not alternate angles."), "23": ("Эдгээр өнцөг хоёулаа $C$ дээр байна, солбисон өнцөг биш.", "Both of those angles are at $C$. They are not alternate angles.")},
           "bc": {"13": ("Эдгээр өнцөг $AB \\parallel CD$ үед тэнцүү.", "Those angles are equal when $AB \\parallel CD$."), "14": ("Эдгээр өнцөг хоёулаа $A$ дээр байна, солбисон өнцөг биш.", "Both of those angles are at $A$. They are not alternate angles."), "23": ("Эдгээр өнцөг хоёулаа $C$ дээр байна, солбисон өнцөг биш.", "Both of those angles are at $C$. They are not alternate angles.")},
           "kite": {"14": ("Эдгээр нь бас тэнцүү боловч $C$ биш, $A$ дээрх өнцгүүд.", "Those are equal too, but they are at $A$, not at $C$."), "13": ("Эдгээр өнцөг харгалзахгүй.", "Those angles do not correspond."), "24": ("Эдгээр өнцөг харгалзахгүй.", "Those angles do not correspond.")}}[k]
    ask = {"ab": ("Дотоод солбисон ямар хоёр өнцөг", "Which two alternate interior angles"), "bc": ("Дотоод солбисон ямар хоёр өнцөг", "Which two alternate interior angles"), "kite": ("$C$ оройд байгаа ямар хоёр өнцөг", "Which two angles at the corner $C$")}[k]
    why = {"ab": ("$AB \\parallel CD$, огтлогч $AC$ бол $1$ ба $3$ дугаар өнцөг дотоод солбисон тул тэнцүү. Тэр нь тэнцүү талуудын хооронд байна.", "$AB \\parallel CD$ with transversal $AC$ makes angles $1$ and $3$ alternate interior angles, so they are equal. They lie between the equal sides."),
           "bc": ("$BC \\parallel AD$, огтлогч $AC$ бол $2$ ба $4$ дүгээр өнцөг дотоод солбисон тул тэнцүү. Тэр нь тэнцүү талуудын хооронд байна.", "$BC \\parallel AD$ with transversal $AC$ makes angles $2$ and $4$ alternate interior angles, so they are equal. They lie between the equal sides."),
           "kite": ("$\\triangle ABC \\cong \\triangle ADC$ тул $\\angle BCA = \\angle DCA$, өөрөөр хэлбэл $2$ ба $3$ дугаар өнцөг тэнцүү.", "$\\triangle ABC \\cong \\triangle ADC$, so $\\angle BCA = \\angle DCA$, that is, angles $2$ and $3$ are equal.")}[k]
    return P(f"Баталгааны ${row}$ {'дүгээр' if row == 4 else 'дугаар'} мөрд хоёр өнцгийн тэнцэл орхигджээ. {ask[0]} тэнцүү вэ? Зураг дээрх хоёр дугаарыг бичээрэй.{tb[0]}", f"Line ${row}$ of the proof should say that two angles are equal. {ask[1]} are they? Write their two numbers from the figure.{tb[1]}",
             pr(x), [(pr(w), "wrong-pair", f) for w, f in fbs.items()], why,
             ("Үндэслэлийн баганыг уншаад, тэр үндэслэл ямар өнцгүүдийг холбохыг хараарай.", "Read the reason and see which angles it links."), [f"Abs({an(p, num[x[0]])}-{an(p, num[x[1]])}) < Rational(1,1000)"],
             fig=fig(p, [*path("ABCDA"), seg("A", "C"), ang("A", "B", "C", "1"), ang("C", "B", "A", "2"), ang("C", "D", "A", "3"), ang("A", "D", "C", "4")], height=210))


G1, G2, G3 = ("өгсөн", "given"), ("ерөнхий тал", "common side"), ("харгалзах хэсэг", "corresponding parts")


@F_.kind("multi-step", 3, [("mid", "RPSQ"), ("par", "QSPR"), ("kite", "SQRP")])
def _(k, show):
    if k == "kite":
        a = at((3.5, 0), 3.5, 106)
        p = {"A": (0.0, 0.0), "B": a, "C": (7.0, 0.0), "D": (a[0], -a[1])}
        ok(p, ("ABC", 90), ("ADC", 90), ("BAC", "DAC"), ("BC", "DC"))
        objs = [*path("ABCDA"), seg("A", "C"), seg("B", "D"), ang("B", "A", "C", right=True), ang("D", "A", "C", right=True), ang("A", "B", "C", arcs=1), ang("A", "D", "C", arcs=1)]
        st = ("$\\angle B = \\angle D = 90^\\circ$, $AC$ нь $\\angle BAD$-ийн биссектрис.", "$\\angle B = \\angle D = 90^\\circ$ and $AC$ bisects $\\angle BAD$.")
        S_ = {"P": ("$\\angle BAC = \\angle DAC$",) * 2, "Q": ("$\\triangle ABC \\cong \\triangle ADC$ (ӨӨТ)", "$\\triangle ABC \\cong \\triangle ADC$ (AAS)"), "R": ("$BC = DC$",) * 2, "S": ("$BCD$ адил хажуут тул $\\angle CBD = \\angle CDB$", "$BCD$ is isosceles, so $\\angle CBD = \\angle CDB$")}
        chk_ = same(p, ("BC", "DC"))
    else:
        p = {"A": (0.0, 0.0), "B": (6.0, 0.0), "D": (8.0, 4.0), "C": (2.0, 4.0), "O": (4.0, 2.0)}
        ok(p, ("OA", "OD"), ("OB", "OC"), ("AB", "CD"))
        t = [seg("A", "O", ticks=1), seg("O", "D", ticks=1), seg("B", "O", ticks=2), seg("O", "C", ticks=2)] if k == "par" else [seg("A", "D"), seg("B", "C")]
        objs = [seg("A", "B", **({} if k == "par" else dict(ticks=1, arrows=1))), seg("C", "D", **({} if k == "par" else dict(ticks=1, arrows=1))), *t]
        if k == "mid":
            st = ("$AB \\parallel CD$, $AB = CD$, $AD$ ба $BC$ хэрчим $O$ цэгт огтлолцоно.", "$AB \\parallel CD$, $AB = CD$, and the segments $AD$ and $BC$ meet at $O$.")
            S_ = {"P": ("$\\angle A = \\angle D$, $\\angle B = \\angle C$",) * 2, "Q": ("$\\triangle AOB \\cong \\triangle DOC$ (ӨТӨ)", "$\\triangle AOB \\cong \\triangle DOC$ (ASA)"), "R": ("$OA = OD$",) * 2, "S": ("$O$ нь $AD$-ийн дундаж цэг", "$O$ is the midpoint of $AD$")}
        else:
            st = ("$AD$ ба $BC$ хэрчим $O$ цэгт огтлолцож, $OA = OD$, $OB = OC$.", "The segments $AD$ and $BC$ meet at $O$, with $OA = OD$ and $OB = OC$.")
            S_ = {"P": ("$\\angle AOB = \\angle DOC$",) * 2, "Q": ("$\\triangle AOB \\cong \\triangle DOC$ (ТӨТ)", "$\\triangle AOB \\cong \\triangle DOC$ (SAS)"), "R": ("$\\angle A = \\angle D$",) * 2, "S": ("$AB \\parallel CD$",) * 2}
        chk_ = same(p, ("OA", "OD"), ("AB", "CD"))
    num = lambda order: n(int("".join(str(show.index(c) + 1) for c in order)))
    tb = [table([("№", "No.")[l], ("Алхам", "Step")[l]], [[f"${i+1}$", S_[c][l]] for i, c in enumerate(show)]) for l in (0, 1)]
    chain = ["; ".join(S_[c][l] for c in "PQRS") for l in (0, 1)]
    return P(f"{st[0]} Баталгааны дөрвөн алхам холилджээ. Алхмуудын дугаарыг зөв дарааллаар нь залгуулж, дөрвөн оронтой тоо болгон бичээрэй.{tb[0]}", f"{st[1]} The four steps of the proof are mixed up. Write their numbers in the right order as one four-digit number.{tb[1]}",
             num("PQRS"), [(num("PRQS"), "too-early", ("Харгалзах хэсгийн тэнцлийг гурвалжнууд тэнцүүг батлахаас өмнө бичжээ.", "Corresponding parts are used before the triangles are proved congruent.")), (num("QPRS"), "too-early", ("Шалгуурт хэрэгтэй өнцгийн тэнцлийг батлалгүйгээр шалгуурыг хэрэглэжээ.", "The test is used before the equal angles it needs are known.")), (num("PQSR"), "too-early", ("Сүүлчийн дүгнэлт нь түүний өмнөх тэнцлээс гарна.", "The final conclusion follows from the equality that should stand before it."))],
             (f"Зөв дараалал: {chain[0]}.", f"The right order: {chain[1]}."), ("Эхлээд өгөгдлөөс шууд гарах өнцгийн тэнцлийг олоорой.", "Start with the equality of angles that follows directly from what is given."), chk_,
             fig=fig(p, objs, height=200))


@F_.kind("figure", 3, [(7, 4, 0), (9, 5, 0), (8, 15, 1)])
def _(a, b, rev):
    u, v = (a, b - a) if rev else (a, b)      # AB, DE
    t = u + v
    p = {"A": (0.0, float(u)), "B": (0.0, 0.0), "C": (float(v), 0.0), "D": (float(t), 0.0), "E": (float(t), float(v))}
    ok(p, ("AC", "CE"), ("ACE", 90), ("ABC", 90), ("CDE", 90), ("BC", "DE"), ("AB", "CD"))
    ask = (f"$AB = {u}$ см, $BD = {t}$ см бол $DE$", f"$AB = {u}$ cm and $BD = {t}$ cm. How many centimetres is $DE$?") if rev else (f"$AB = {u}$ см, $DE = {v}$ см бол $BD$", f"$AB = {u}$ cm and $DE = {v}$ cm. How many centimetres is $BD$?")
    x = v if rev else t
    w = [(n(u), "wrong-pair", ("$DE$ нь $AB$-тэй биш, $BC$-тэй харгалзана.", "$DE$ corresponds to $BC$, not to $AB$.")), (n(Q(t, 2)), "wrong-idea", ("$C$ нь $BD$-ийн дундаж цэг биш.", "$C$ is not the midpoint of $BD$.")), (n(t + u), "wrong-idea", ("$CD = AB$ хэсгийг $BD$-ээс хасах ёстой.", "The part $CD = AB$ has to be subtracted from $BD$."))] if rev else [
        (n(2 * u), "wrong-pair", ("$BC$ нь $AB$-тэй биш, $DE$-тэй тэнцүү.", "$BC$ equals $DE$, not $AB$.")), (n(2 * v), "wrong-pair", ("$CD$ нь $DE$-тэй биш, $AB$-тэй тэнцүү.", "$CD$ equals $AB$, not $DE$.")), (n(u - v), "wrong-idea", ("$BC$ ба $CD$ хэсгийг хасах биш, нэмнэ.", "The parts $BC$ and $CD$ are added, not subtracted."))]
    end = (f"$DE = BC = {t} - {u} = {x}$",) * 2 if rev else (f"$BD = BC + CD = {v} + {u} = {x}$",) * 2
    return P(f"$C$ цэг $BD$ хэрчим дээр оршино. $\\angle B = \\angle D = \\angle ACE = 90^\\circ$, $AC = CE$. {ask[0]} хэдэн сантиметр вэ?", f"$C$ is on the segment $BD$. $\\angle B = \\angle D = \\angle ACE = 90^\\circ$ and $AC = CE$. {ask[1]}",
             n(x), w, (f"$\\angle BAC = 90^\\circ - \\angle ACB = \\angle DCE$, $AC = CE$ тул ${tri_('ABC')} \\cong {tri_('CDE')}$ (ӨӨТ). $AB = CD$, $BC = DE$. {end[0]} см.", f"$\\angle BAC = 90^\\circ - \\angle ACB = \\angle DCE$ and $AC = CE$, so ${tri_('ABC')} \\cong {tri_('CDE')}$ (AAS). $AB = CD$ and $BC = DE$. {end[1]} cm."),
             ("$\\angle BAC$ ба $\\angle DCE$ хоёрыг $\\angle ACB$-ээр илэрхийлээрэй.", "Write $\\angle BAC$ and $\\angle DCE$ in terms of $\\angle ACB$."), [f"Eq({u}+{v}, {t})", *same(p, ("AC", "CE"), ("BC", "DE"))],
             fig=fig(p, [seg("B", "D"), seg("A", "B"), seg("D", "E"), seg("A", "C", ticks=1), seg("C", "E", ticks=1), ang("B", "A", "C", right=True), ang("D", "E", "C", right=True), ang("C", "A", "E", right=True)]))


@F_.kind("figure", 2, [(40, 25), (52, 31), (44, 27)])
def _(a, b):
    x = a + b
    A_ = (0.0, 0.0)
    B_, C_ = at(A_, 7, -90 - a / 2), at(A_, 7, -90 + a / 2)
    r = 7 * sin(radians(b)) / sin(radians(a + b))
    p = {"A": A_, "B": B_, "C": C_, "D": at(A_, r, -90 - a / 2), "E": at(A_, r, -90 + a / 2)}
    ok(p, ("AD", "AE"), ("ABE", b), ("ACD", b), ("BDC", x))
    return P(f"$D$ цэг $AB$ тал дээр, $E$ цэг $AC$ тал дээр оршино. $AB = AC$, $AD = AE$, $\\angle A = {a}^\\circ$, $\\angle ABE = {b}^\\circ$ бол $\\angle BDC$ хэдэн градус вэ?", f"$D$ is on side $AB$ and $E$ is on side $AC$. $AB = AC$, $AD = AE$, $\\angle A = {a}^\\circ$ and $\\angle ABE = {b}^\\circ$. How many degrees is $\\angle BDC$?",
             d(x), [(d(180 - x), "next"), (d(b), "other-angle", ("Энэ нь $\\angle ABE$ ба $\\angle ACD$.", "That is $\\angle ABE$ and $\\angle ACD$.")), (d(Q(180 - a, 2)), "other-angle", ("Энэ нь $\\angle ABC$, адил хажуут гурвалжны суурийн өнцөг.", "That is $\\angle ABC$, a base angle of the isosceles triangle."))],
             (f"$AB = AC$, $AE = AD$, $\\angle A$ ерөнхий тул ${tri_('ABE')} \\cong {tri_('ACD')}$ (ТӨТ). $\\angle ACD = \\angle ABE = {b}^\\circ$. $\\angle BDC$ нь $ADC$ гурвалжны гадаад өнцөг: ${a}^\\circ + {b}^\\circ = {x}^\\circ$.", f"$AB = AC$, $AE = AD$ and $\\angle A$ is common, so ${tri_('ABE')} \\cong {tri_('ACD')}$ (SAS). $\\angle ACD = \\angle ABE = {b}^\\circ$. $\\angle BDC$ is an exterior angle of triangle $ADC$: ${a}^\\circ + {b}^\\circ = {x}^\\circ$."),
             ("$ABE$ ба $ACD$ гурвалжин давхцаж байна. Тэднийг тусад нь зурж үзээрэй.", "Triangles $ABE$ and $ACD$ overlap. Draw them separately."), [f"Eq({a}+{b}, {x})", chk(p, "BDC", x), *same(p, ("BE", "CD"))],
             fig=fig(p, [*path("ABCA"), seg("B", "E"), seg("C", "D"), ang("A", "B", "C", f"{a}°"), ang("B", "D", "E", f"{b}°")], height=220))


@F_.kind("figure", 2, [(110, 38), (95, 47), (64, 81)])
def _(a, b):
    x = 180 - a - b
    A_, B_, D_ = by_angles(a, b, 6)
    p = {"A": A_, "B": B_, "D": D_, "C": (B_[0] + D_[0], B_[1] + D_[1])}
    ok(p, ("AB", "CD"), ("AD", "BC"), ("BAD", a), ("ABD", b), ("CBD", x))
    return P(f"$AB = CD$, $AD = BC$, $\\angle A = {a}^\\circ$, $\\angle ABD = {b}^\\circ$ бол $\\angle CBD$ хэдэн градус вэ?", f"$AB = CD$, $AD = BC$, $\\angle A = {a}^\\circ$ and $\\angle ABD = {b}^\\circ$. How many degrees is $\\angle CBD$?",
             d(x), [(d(b), "wrong-pair", ("$\\angle ABD$ нь $\\angle CDB$-тэй харгалзана, $\\angle CBD$-тэй биш.", "$\\angle ABD$ corresponds to $\\angle CDB$, not to $\\angle CBD$.")), (d(180 - a), "half-way", ("Энэ нь $\\angle ABD$ ба $\\angle ADB$ хоёрын нийлбэр.", "That is $\\angle ABD$ and $\\angle ADB$ together.")), (d(a), "wrong-pair", ("$\\angle A$ нь $\\angle C$-тэй харгалзана.", "$\\angle A$ corresponds to $\\angle C$."))],
             (f"$AB = CD$, $AD = CB$, $BD$ ерөнхий тал тул ${tri_('ABD')} \\cong {tri_('CDB')}$ (ТТТ). $\\angle CBD = \\angle ADB = 180^\\circ - {a}^\\circ - {b}^\\circ = {x}^\\circ$.", f"$AB = CD$, $AD = CB$ and $BD$ is common, so ${tri_('ABD')} \\cong {tri_('CDB')}$ (SSS). $\\angle CBD = \\angle ADB = 180^\\circ - {a}^\\circ - {b}^\\circ = {x}^\\circ$."),
             ("$ABD$ ба $CDB$ гурвалжны тэнцүү талуудыг олоорой.", "Find the equal sides of triangles $ABD$ and $CDB$."), [f"Eq(180-{a}-{b}, {x})", chk(p, "CBD", x)],
             fig=fig(p, [seg("A", "B", ticks=1), seg("C", "D", ticks=1), seg("A", "D", ticks=2), seg("B", "C", ticks=2), seg("B", "D"), ang("A", "B", "D", f"{a}°"), ang("B", "A", "D", f"{b}°")]))


@F_.kind("modelling", 3, [(20, 34, "0.7"), (25, 46, "0.6"), (30, 52, "0.75")])
def _(b, h, s):
    v = Q(h) * Q(s)
    k = 1 / 10
    p = {"A": (0.0, h * k), "B": (0.0, 0.0), "C": (b * k, 0.0), "D": (2 * b * k, 0.0), "E": (2 * b * k, -h * k), "w1": (-1.2, .35), "w2": (2 * b * k + 1.2, .35), "w3": (2 * b * k + 1.2, h * k - .15), "w4": (-1.2, h * k - .15)}
    ok(p, ("AB", "DE"), ("BC", "CD"), ("ACB", "ECD"))
    return P(f"Голын цаад эрэгт $A$ мод, наад эрэгт түүний яг эсрэг талд $B$ цэг байна. Дулмаа $B$-ээс эргийн дагуу ${b}$ алхаад $C$-д шон босгож, дахин ${b}$ алхаад $D$-д хүрэв. Тэндээс эрэгт перпендикуляр чиглэлд голоос холдон ${h}$ алхахад $C$ ба $A$ нэг шулуунд харагдах $E$ цэг олдов. Нэг алхам ${s}$ м бол $AB$ хэдэн метр вэ?", f"A tree $A$ stands on the far bank of a river, and $B$ is the point straight across on the near bank. Dulmaa walks ${b}$ paces from $B$ along the bank and sets a pole at $C$, then ${b}$ more paces to $D$. From there she walks ${h}$ paces straight away from the river to $E$, where $C$ and $A$ appear in one line. One pace is ${s}$ m. How many metres is $AB$?",
             dec(v), [(n(h), "half-way", ("Энэ нь алхмын тоо. Метрт шилжүүлэх үлджээ.", "That is the number of paces. It still has to be changed into metres.")), (dec(Q(b) * Q(s)), "wrong-pair", ("$AB$ нь $BC$-тэй биш, $DE$-тэй харгалзана.", "$AB$ corresponds to $DE$, not to $BC$.")), (dec(2 * Q(b) * Q(s)), "wrong-pair", ("Энэ нь $BD$ зай.", "That is the distance $BD$."))],
             (f"$\\angle B = \\angle D = 90^\\circ$, $BC = CD$, $C$ дээрх босоо өнцгүүд тэнцүү: ${tri_('ABC')} \\cong {tri_('EDC')}$ (ӨТӨ). $AB = ED = {h}$ алхам, ${h} \\cdot {s} = {float(v):g}$ м.", f"$\\angle B = \\angle D = 90^\\circ$, $BC = CD$ and the vertical angles at $C$ are equal: ${tri_('ABC')} \\cong {tri_('EDC')}$ (ASA). $AB = ED = {h}$ paces, and ${h} \\cdot {s} = {float(v):g}$ m."),
             ("$C$ цэг дээр уулзаж байгаа хоёр гурвалжныг харьцуулаарай.", "Compare the two triangles that meet at $C$."), [f"Eq({h}*Rational('{s}'), Rational({v.p},{v.q}))", *same(p, ("AB", "DE"))],
             fig=fig(p, [polygon("w1", "w2", "w3", "w4", fill=True, color="blue"), seg("A", "B"), seg("B", "D"), seg("D", "E"), seg("A", "E", dashed=True), ang("B", "A", "C", right=True), ang("D", "E", "C", right=True)], show="ABCDE", height=230))


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Адил хажуут ба адил талт гурвалжин", "Isosceles and equilateral triangles"),
         ("Тэнцүү талуудын эсрэг өнцгүүд тэнцүү, тэнцүү өнцгүүдийн эсрэг талууд тэнцүү.", "Angles opposite equal sides are equal, and sides opposite equal angles are equal."),
         ("Адил хажуут гурвалжны теорем ба түүний урвууг өнцөг, урт, тоолох бодлогод хэрэглэх.", "Use the isosceles triangle theorem and its converse for angles, lengths and counting."),
         ("Тэнцүү хоёр талыг тэмдэглээд, тэдний эсрэг байгаа хоёр өнцгийг тэнцүүлнэ.", "Mark the two equal sides, then set the two angles opposite them equal."))


@G.kind("figure", 1, [(112,), (125,), (104,)])
def _(e):
    x = 2 * e - 180
    B_, C_, A_ = by_angles(180 - e, 180 - e, 5)
    p = {"A": A_, "B": B_, "C": C_, "D": (C_[0] + 3.4, 0)}
    ok(p, ("AB", "AC"), ("ACD", e), ("BAC", x))
    return P(f"$AB = AC$ бөгөөд $D$ цэг $BC$-ийн үргэлжлэл дээр оршино. $\\angle ACD = {e}^\\circ$ бол $\\angle A$ хэдэн градус вэ?", f"$AB = AC$ and $D$ is on the extension of $BC$. $\\angle ACD = {e}^\\circ$. How many degrees is $\\angle A$?",
             d(x), [(d(180 - e), "other-angle", ("Энэ нь суурийн өнцөг.", "That is a base angle.")), (d(Q(e, 2)), "wrong-idea", ("$\\angle ACD = \\angle A + \\angle B$ боловч $\\angle A$ ба $\\angle B$ тэнцүү биш.", "$\\angle ACD = \\angle A + \\angle B$, but $\\angle A$ and $\\angle B$ are not equal.")), (d(e), "other-angle", ("Энэ нь гадаад өнцөг $\\angle ACD$.", "That is the exterior angle $\\angle ACD$."))],
             (f"$\\angle ACB = 180^\\circ - {e}^\\circ = {180-e}^\\circ$, $AB = AC$ тул $\\angle B = {180-e}^\\circ$. $\\angle A = {e}^\\circ - {180-e}^\\circ = {x}^\\circ$.", f"$\\angle ACB = 180^\\circ - {e}^\\circ = {180-e}^\\circ$, and $AB = AC$ gives $\\angle B = {180-e}^\\circ$. $\\angle A = {e}^\\circ - {180-e}^\\circ = {x}^\\circ$."),
             ("Суурийн өнцгийг эхлээд олоорой.", "Find a base angle first."), [f"Eq(180-2*(180-{e}), {x})", chk(p, "BAC", x)],
             fig=fig(p, [seg("B", "D"), seg("A", "B", ticks=1), seg("A", "C", ticks=1), ang("C", "A", "D", f"{e}°")]))


@G.kind("figure", 2, [("out",), ("in",), ("top",)])
def _(k):
    s = 3 ** .5 / 2
    p = {"A": (0.0, 0.0), "B": (4.0, 0.0), "C": (4.0, 4.0), "D": (0.0, 4.0), "E": (2.0, 4 * s * (-1 if k == "out" else 1))}
    ok(p, ("AE", "AB"), ("BE", "AB"))
    q, x = {"out": ("AED", 15), "in": ("ADE", 75), "top": ("DEC", 150)}[k]
    where = ("квадратын гадна", "outside the square") if k == "out" else ("квадратын дотор", "inside the square")
    why = {"out": ("$\\angle DAE = 90^\\circ + 60^\\circ = 150^\\circ$, $AD = AE$. $\\angle AED = (180^\\circ - 150^\\circ) \\div 2 = 15^\\circ$.",) * 2,
           "in": ("$\\angle DAE = 90^\\circ - 60^\\circ = 30^\\circ$, $AD = AE$. $\\angle ADE = (180^\\circ - 30^\\circ) \\div 2 = 75^\\circ$.",) * 2,
           "top": ("$\\angle DAE = 90^\\circ - 60^\\circ = 30^\\circ$, $AD = AE$ тул $\\angle AED = 75^\\circ$. Мөн $\\angle BEC = 75^\\circ$. $\\angle DEC = 360^\\circ - 60^\\circ - 75^\\circ - 75^\\circ = 150^\\circ$.", "$\\angle DAE = 90^\\circ - 60^\\circ = 30^\\circ$ and $AD = AE$, so $\\angle AED = 75^\\circ$. In the same way $\\angle BEC = 75^\\circ$. $\\angle DEC = 360^\\circ - 60^\\circ - 75^\\circ - 75^\\circ = 150^\\circ$.")}[k]
    w = {"out": [(30, ("Хоёр тэнцүү өнцөгт хуваах үлджээ.", "It still has to be shared between two equal angles.")), (150, ("Энэ нь $\\angle DAE$.", "That is $\\angle DAE$.")), (45, ("$DE$ нь квадратын диагональ биш.", "$DE$ is not a diagonal of the square."))],
         "in": [(30, ("Энэ нь $\\angle DAE$.", "That is $\\angle DAE$.")), (60, ("$ADE$ гурвалжин адил талт биш. $AD = AE$ боловч $DE$ өөр.", "Triangle $ADE$ is not equilateral. $AD = AE$, but $DE$ is different.")), (45, ("$DE$ нь квадратын диагональ биш.", "$DE$ is not a diagonal of the square."))],
         "top": [(120, ("$DEC$ гурвалжны суурийн өнцөг $30^\\circ$ биш. $\\angle ADE$-г эхлээд олоорой.", "The base angles of triangle $DEC$ are not $30^\\circ$. Find $\\angle ADE$ first.")), (75, ("Энэ нь $\\angle AED$.", "That is $\\angle AED$.")), (60, ("Энэ нь $\\angle AEB$.", "That is $\\angle AEB$."))]}[k]
    return P(f"$ABCD$ квадрат, $ABE$ адил талт гурвалжин. $E$ цэг {where[0]} оршино. $\\angle {q}$ хэдэн градус вэ?", f"$ABCD$ is a square and $ABE$ is an equilateral triangle. $E$ lies {where[1]}. How many degrees is $\\angle {q}$?",
             d(x), [(d(a), "other-angle", f) for a, f in w], why if len(why) == 2 else why * 2,
             ("Квадрат ба адил талт гурвалжны тал тэнцүү тул өөр адил хажуут гурвалжин үүснэ.", "The square and the equilateral triangle share a side length, so another isosceles triangle appears."), [chk(p, q, x), {"out": "Eq((180-(90+60))/2, 15)", "in": "Eq((180-(90-60))/2, 75)", "top": "Eq(360-60-2*(180-(90-60))/2, 150)"}[k]],
             fig=fig(p, [*path("ABCDA"), *path("AEB"), seg("D", "E"), *([seg("C", "E")] if k == "top" else [])], height=210))


@G.kind("figure", 2, [(40,), (44,), (52,)])
def _(a):
    c = (180 - a) // 2
    x = c - (180 - 2 * c)
    B_, C_, A_ = by_angles(c, c, 5)
    D_ = hit(B_, 180 - 2 * c, A_, C_)
    p = {"A": A_, "B": B_, "C": C_, "D": D_}
    ok(p, ("AB", "AC"), ("BD", "BC"), ("BAC", a), ("ABD", x))
    return P(f"$AB = AC$, $D$ цэг $AC$ тал дээр, $BD = BC$. $\\angle A = {a}^\\circ$ бол $\\angle ABD$ хэдэн градус вэ?", f"$AB = AC$, $D$ is on side $AC$ and $BD = BC$. $\\angle A = {a}^\\circ$. How many degrees is $\\angle ABD$?",
             d(x), [(d(180 - 2 * c), "other-angle", ("Энэ нь $\\angle A$ ба $\\angle DBC$-ийн хэмжээ.", "That is the size of $\\angle A$ and of $\\angle DBC$.")), (d(c), "other-angle", ("Энэ нь $\\angle C$, мөн бүтэн $\\angle ABC$.", "That is $\\angle C$, and also the whole of $\\angle ABC$.")), (d(Q(c, 2)), "wrong-idea", ("$BD$ нь $\\angle ABC$-г таллан хуваадаггүй.", "$BD$ does not cut $\\angle ABC$ in half."))],
             (f"$\\angle ABC = \\angle C = (180^\\circ - {a}^\\circ) \\div 2 = {c}^\\circ$. $BD = BC$ тул $\\angle BDC = {c}^\\circ$, $\\angle DBC = 180^\\circ - {2*c}^\\circ = {180-2*c}^\\circ$. $\\angle ABD = {c}^\\circ - {180-2*c}^\\circ = {x}^\\circ$.", f"$\\angle ABC = \\angle C = (180^\\circ - {a}^\\circ) \\div 2 = {c}^\\circ$. $BD = BC$, so $\\angle BDC = {c}^\\circ$ and $\\angle DBC = 180^\\circ - {2*c}^\\circ = {180-2*c}^\\circ$. $\\angle ABD = {c}^\\circ - {180-2*c}^\\circ = {x}^\\circ$."),
             ("Зурагт хоёр адил хажуут гурвалжин байна. Хоёуланд нь $\\angle C$ ордог.", "There are two isosceles triangles in the figure, and $\\angle C$ belongs to both."), [f"Eq(Rational(180-{a},2)-(180-2*Rational(180-{a},2)), {x})", chk(p, "ABD", x)],
             fig=fig(p, [seg("A", "B", ticks=1), seg("A", "C"), seg("B", "C", ticks=2), seg("B", "D", ticks=2), ang("A", "B", "C", f"{a}°")], height=220))


@G.kind("figure", 3, [(12, .36), (9, .62), (15, .3)])
def _(l, k):
    B_, C_, A_ = by_sides(l, l, l * .95)
    D_ = on(B_, C_, k)
    p = {"A": A_, "B": B_, "C": C_, "D": D_, "E": on(B_, A_, k), "F": on(C_, A_, 1 - k)}
    ok(p, ("AB", "AC"), ("ED", "EB"), ("FD", "FC"), ("BDE", "BCA"), ("CDF", "CBA"))
    return P(f"$AB = AC = {l}$ см. $D$ нь $BC$ суурийн дурын цэг, $E$ нь $AB$ тал, $F$ нь $AC$ тал дээр оршиж, $DE \\parallel AC$, $DF \\parallel AB$. $AEDF$ дөрвөн өнцөгтийн периметр хэдэн сантиметр вэ?", f"$AB = AC = {l}$ cm. $D$ is any point of the base $BC$, $E$ is on side $AB$, $F$ is on side $AC$, $DE \\parallel AC$ and $DF \\parallel AB$. How many centimetres is the perimeter of the quadrilateral $AEDF$?",
             n(2 * l), [(n(l), "half-way", ("Энэ нь $AE + ED$. Нөгөө хоёр тал $DF$, $FA$ үлджээ.", "That is $AE + ED$. The other two sides, $DF$ and $FA$, are left.")), (n(4 * l), "wrong-idea", (f"$AEDF$-ийн талууд ${l}$ см-ээс богино.", f"The sides of $AEDF$ are shorter than ${l}$ cm.")), (n(3 * l), "wrong-idea", ("$AEDF$-ийн тал бүрийг $AB$, $AC$ дээрх хэрчмээр солиод үзээрэй.", "Replace each side of $AEDF$ by a segment on $AB$ or $AC$."))],
             (f"$DE \\parallel AC$ тул $\\angle EDB = \\angle C = \\angle B$, иймд $ED = EB$. Мөн ийм учраас $DF = FC$. Периметр $(AE + EB) + (AF + FC) = AB + AC = {2*l}$ см.", f"$DE \\parallel AC$ gives $\\angle EDB = \\angle C = \\angle B$, so $ED = EB$. In the same way $DF = FC$. The perimeter is $(AE + EB) + (AF + FC) = AB + AC = {2*l}$ cm."),
             ("$EBD$ гурвалжны өнцгүүдийг харьцуулаарай.", "Compare the angles of triangle $EBD$."), [f"Abs({ln(p,'A','E')}+{ln(p,'E','D')}+{ln(p,'D','F')}+{ln(p,'F','A')}-{2*l}) < Rational(1,1000)"],
             fig=fig(p, [seg("A", "B", ticks=1), seg("A", "C", ticks=1), seg("B", "C"), seg("D", "E", color="accent"), seg("D", "F", color="accent")], height=220))


@G.kind("open", 2, [("obtuse", 5), ("acute", 10), ("acute", 6)])
def _(k, m):
    ob = k == "obtuse"
    L = [b for b in range(m, 90, m) if (b < 45 if ob else b > 45)]
    assert all((180 - 2 * b) % m == 0 and 180 - 2 * b > 0 for b in L)
    nm = ("мохоо", "obtuse") if ob else ("хурц", "acute")
    al = [b for b in range(m, 90, m)]
    x = len(L)
    w = [(n(len(al)), "wrong-idea", (f"{nm[0].capitalize()} өнцөгт байх нөхцөл мартагджээ.", f"The condition that the triangle is {nm[1]} was forgotten.")), (n(x + 1), "strict", ("Захын утгыг илүү тоолжээ. $45^\\circ$ ба $90^\\circ$ өнцөг тохирохгүй.", "One value at the end was counted too many. Base angles of $45^\\circ$ and $90^\\circ$ do not fit.")), (n(x - 1), "strict", ("Нэг утгыг орхижээ. Суурийн өнцгүүдийг дарааллаар нь бичээрэй.", "One value is missing. List the base angles in order."))]
    return P(f"Адил хажуут {nm[0]} өнцөгт гурвалжны өнцөг бүрийн градусын тоо {W(m, 'dat')} хуваагдана. Өнцгүүд нь ийм байх хэдэн өөр боломж байгаа вэ?" + ("" if ob else " Адил талт гурвалжныг адил хажуутад тооцно."), f"An isosceles {nm[1]} triangle has angles whose sizes in degrees are all divisible by ${m}$." + " How many different sets of angles are possible?" + ("" if ob else " An equilateral triangle counts as isosceles."),
             n(x), w, (f"Суурийн өнцөг $b$ бол оройн өнцөг $180^\\circ - 2b$. {nm[0].capitalize()} байхын тулд {'$b < 45^\\circ$' if ob else '$45^\\circ < b < 90^\\circ$'}. $b$ нь ${L[0]}^\\circ, {L[1]}^\\circ, \\ldots, {L[-1]}^\\circ$, нийт ${x}$.", f"If a base angle is $b$, the vertex angle is $180^\\circ - 2b$. For an {nm[1]} triangle {'$b < 45^\\circ$' if ob else '$45^\\circ < b < 90^\\circ$'}. $b$ can be ${L[0]}^\\circ, {L[1]}^\\circ, \\ldots, {L[-1]}^\\circ$, which is ${x}$ values."),
             ("Суурийн өнцөг ямар хооронд байж болох вэ?", "Between which values must a base angle lie?"), [f"Eq(({L[-1]}-{L[0]})/{m}+1, {x})", f"180-2*{L[0]} {'>' if ob else '<'} 90", f"180-2*{L[-1]} > {90 if ob else 0}", (f"{L[-1]+m} >= 45" if ob else f"{L[0]-m} <= 45")])


@G.kind("reverse", 3, [((1, 0), (2, -3), 9, (3,), (6, 9)), ((1, 0), (3, -8), 10, (4, 10), (6,)), ((1, 1), (2, -3), 11, (4,), (7, 10))])
def _(u, v, c, bad, good):
    f = lambda t, x: t[0] * x + t[1]
    e = lambda t: f"{'' if t[0] == 1 else t[0]}x" + (f" {'-' if t[1] < 0 else '+'} {abs(t[1])}" if t[1] else "")
    S3 = lambda x: (f(u, x), f(v, x), c)
    fits = lambda x: 2 * max(S3(x)) < sum(S3(x))
    assert all(not fits(x) for x in bad) and all(fits(x) for x in good) and len(set(bad + good)) == 3 and all(len(set(S3(x))) < 3 for x in bad + good)
    key = lambda xs: "$" + ",\\ ".join(f"x = {x}" for x in sorted(xs)) + "$"
    b0 = bad[0]
    w = [(key(bad + good), "no-triangle", (f"$x = {b0}$ үед талууд ${S3(b0)[0]}$, ${S3(b0)[1]}$, ${c}$. Ийм гурвалжин байхгүй.", f"At $x = {b0}$ the sides are ${S3(b0)[0]}$, ${S3(b0)[1]}$ and ${c}$. There is no such triangle.")), (key((b0,)), "no-triangle", (f"$x = {b0}$ үед талууд ${S3(b0)[0]}$, ${S3(b0)[1]}$, ${c}$. Ийм гурвалжин байхгүй.", f"At $x = {b0}$ the sides are ${S3(b0)[0]}$, ${S3(b0)[1]}$ and ${c}$. There is no such triangle."))]
    w += [(key((g,)), "one-of-two") for g in good] if len(good) > 1 else [(key((bad[1],)), "no-triangle", (f"$x = {bad[1]}$ үед талууд ${S3(bad[1])[0]}$, ${S3(bad[1])[1]}$, ${c}$. Ийм гурвалжин байхгүй.", f"At $x = {bad[1]}$ the sides are ${S3(bad[1])[0]}$, ${S3(bad[1])[1]}$ and ${c}$. There is no such triangle."))]
    sh = lambda xs: "; ".join(f"$x = {x}$: ${S3(x)[0]}$, ${S3(x)[1]}$, ${c}$" for x in sorted(xs))
    return P(f"Гурвалжны талууд ${e(u)}$, ${e(v)}$, ${c}$ см. Гурвалжин адил хажуут байх $x$-ийн бүх утгыг олоорой.", f"The sides of a triangle are ${e(u)}$, ${e(v)}$ and ${c}$ cm. Find every value of $x$ for which the triangle is isosceles.",
             key(good), w, (f"Хоёр хоёр талыг нь тэнцүүлье. Гурвалжин үүсэх нь: {sh(good)}. Үүсэхгүй нь: {sh(bad)}.", f"Set the sides equal in pairs. These give a triangle: {sh(good)}. These do not: {sh(bad)}."),
             ("Ямар хоёр тал тэнцүү байж болох гурван тохиолдлыг шалгаж, гурвалжин үүсэхийг бас үзээрэй.", "Test the three ways in which two sides can be equal, and check that a triangle exists."),
             [f"{2*max(S3(x))} < {'+'.join(f'({z})' for z in S3(x))}" for x in good] + [f"{2*max(S3(x))} >= {'+'.join(f'({z})' for z in S3(x))}" for x in bad])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Алдааг олох ба холимог бодлого", "Finding mistakes and mixed problems"),
         ("Дүгнэлт бүрийн үндэслэлийг шалгаарай. Нэг бодлогод хэд хэдэн теорем хэрэгтэй болно.", "Check the reason for every statement. A problem may need several theorems."),
         ("Баталгаа ба бодолтын алдааг олж засах, хэд хэдэн баримтыг холбох.", "Find and correct mistakes in proofs and solutions, and link several facts."),
         ("Тэнцүү гурвалжин эсвэл адил хажуут гурвалжин хайж, дараа нь өнцгийн нийлбэрийг ашиглана.", "Look for congruent or isosceles triangles, then use the angle sum."))


@H.kind("find-the-mistake", 2, [(70,), (50,), (36,)])
def _(a):
    x = (180 - a) // 2
    B_, C_, A_ = by_angles(x, x, 5)
    p = {"A": A_, "B": B_, "C": C_}
    ok(p, ("AB", "AC"), ("BAC", a))
    return P(f"$AB = AC$, $\\angle A = {a}^\\circ$. Бат «адил хажуут гурвалжин тул $\\angle B = \\angle A = {a}^\\circ$» гэж бичжээ. $\\angle B$-ийн зөв хэмжээг олоорой.", f"$AB = AC$ and $\\angle A = {a}^\\circ$. Bat wrote “the triangle is isosceles, so $\\angle B = \\angle A = {a}^\\circ$”. Find the correct size of $\\angle B$.",
             d(x), [(d(a), "apex", ("$\\angle A$ нь тэнцүү талуудын хоорондох оройн өнцөг. Тэнцүү нь $\\angle B$ ба $\\angle C$.", "$\\angle A$ is the vertex angle between the equal sides. The equal ones are $\\angle B$ and $\\angle C$.")), (d(180 - 2 * a), "apex", ("Энэ нь Батын алдаагаар гарах $\\angle C$.", "That is the $\\angle C$ that Bat's mistake would give.")), (d(180 - a), "half-way", ("Энэ нь $\\angle B$ ба $\\angle C$ хоёрын нийлбэр.", "That is $\\angle B$ and $\\angle C$ together."))],
             (f"Тэнцүү талуудын эсрэг өнцгүүд нь $\\angle B$ ба $\\angle C$. $\\angle B = (180^\\circ - {a}^\\circ) \\div 2 = {x}^\\circ$.", f"The angles opposite the equal sides are $\\angle B$ and $\\angle C$. $\\angle B = (180^\\circ - {a}^\\circ) \\div 2 = {x}^\\circ$."),
             ("$AB$ ба $AC$ талын эсрэг ямар өнцгүүд байна вэ?", "Which angles are opposite the sides $AB$ and $AC$?"), [f"Eq({x}+{x}+{a}, 180)"],
             fig=fig(p, [seg("A", "B", ticks=1), seg("A", "C", ticks=1), seg("B", "C"), ang("A", "B", "C", f"{a}°")]))


@H.kind("find-the-mistake", 2, [(50, 70), (62, 48), (35, 81)])
def _(a, c):
    x = 180 - c
    A_, C_, B_ = by_angles(a, c, 6)
    p = {"A": A_, "B": B_, "C": C_, "D": (C_[0] + 3, 0)}
    ok(p, ("BAC", a), ("BCA", c), ("BCD", x))
    return P(f"Зурагт $\\angle BCD$ нь гурвалжны гадаад өнцөг. Сараа «$\\angle BCD = {a}^\\circ + {c}^\\circ = {a+c}^\\circ$» гэж бичжээ. $\\angle BCD$-ийн зөв хэмжээг олоорой.", f"In the figure $\\angle BCD$ is an exterior angle of the triangle. Saraa wrote “$\\angle BCD = {a}^\\circ + {c}^\\circ = {a+c}^\\circ$”. Find the correct size of $\\angle BCD$.",
             d(x), [(d(a + c), "adjacent", ("Сараа хамар өнцөг болох $\\angle BCA$-г нэмжээ. Хамар бус нь $\\angle A$ ба $\\angle B$.", "Saraa added $\\angle BCA$, the angle next to it. The remote angles are $\\angle A$ and $\\angle B$.")), (d(180 - a - c), "other-angle", ("Энэ нь $\\angle B$.", "That is $\\angle B$.")), (d(180 - a), "other-angle", ("Энэ нь $\\angle B$ ба $\\angle BCA$ хоёрын нийлбэр.", "That is $\\angle B$ and $\\angle BCA$ together."))],
             (f"$\\angle BCA$ ба $\\angle BCD$ хамар өнцөг: $180^\\circ - {c}^\\circ = {x}^\\circ$. Шалгалт: $\\angle B = {180-a-c}^\\circ$, $\\angle A + \\angle B = {a}^\\circ + {180-a-c}^\\circ = {x}^\\circ$.", f"$\\angle BCA$ and $\\angle BCD$ form a linear pair: $180^\\circ - {c}^\\circ = {x}^\\circ$. Check: $\\angle B = {180-a-c}^\\circ$ and $\\angle A + \\angle B = {a}^\\circ + {180-a-c}^\\circ = {x}^\\circ$."),
             ("Нэмсэн хоёр өнцөг хоёулаа хамар бус уу?", "Are both of the added angles remote?"), [f"Eq(180-{c}, {a}+(180-{a}-{c}))", chk(p, "BCD", x)],
             fig=fig(p, [seg("A", "D"), seg("A", "B"), seg("B", "C"), ang("A", "B", "C", f"{a}°"), ang("C", "B", "A", f"{c}°"), ang("C", "B", "D", "?")]))


@H.kind("find-the-mistake", 2, [("EFD", 2, 3, 17, 11), ("FED", 3, -1, 20, 14), ("EFD", 4, -5, 19, 27)])
def _(o, a, b, de, ef):
    x, y = Q(ef - b, a), Q(de - b, a)
    e = f"{a}x {'-' if b < 0 else '+'} {abs(b)}"
    pr = o[:2]
    return P(f"${tri_('ABC')} \\cong {tri_(o)}$, $AB = {e}$, $DE = {de}$, $EF = {ef}$. Номин $AB = DE$ гэж үзээд $x = {y}$ гэж олжээ. $x$-ийн зөв утгыг олоорой.", f"${tri_('ABC')} \\cong {tri_(o)}$, $AB = {e}$, $DE = {de}$ and $EF = {ef}$. Nomin took $AB = DE$ and found $x = {y}$. Find the correct value of $x$.",
             n(x), [(n(y), "order", (f"$A$, $B$ үсэгт ${o[0]}$, ${o[1]}$ харгалзана. $AB$ нь $DE$-тэй биш, ${pr}$-тэй тэнцүү.", f"$A$ and $B$ match ${o[0]}$ and ${o[1]}$. So $AB$ equals ${pr}$, not $DE$.")), (n(ef), "x-only", ("Энэ нь $AB$ талын урт.", "That is the length of $AB$.")), (n(ef - b), "x-only", (f"{W(a, 'dat')} хуваах үлджээ.", f"It still has to be divided by ${a}$."))],
             (f"Бичлэгийн дарааллаар $AB = {pr} = {ef}$. ${e} = {ef}$, $x = {x}$.", f"By the order of the letters $AB = {pr} = {ef}$. ${e} = {ef}$ gives $x = {x}$."),
             ("$AB$ талыг бичлэгийн нэг ба хоёрдугаар үсэг заана.", "The first and second letters of the statement name the side $AB$."), [f"Eq({a}*{x}+({b}), {ef})", f"Eq({a}*{y}+({b}), {de})"])


@H.kind("find-the-mistake", 3, [("sas",), ("early",), ("alt",)])
def _(k):
    if k == "sas":
        B_, C_, A_ = by_sides(6, 6, 6.6)
        p = {"A": A_, "B": B_, "C": C_, "D": on(B_, C_, .36)}
        ok(p, ("AB", "AC"))
        st = ("$AB = AC$, $D$ нь $BC$ талын цэг. «$BD = DC$» гэдгийг дараах байдлаар баталжээ.", "$AB = AC$ and $D$ is a point on side $BC$. This is meant to prove $BD = DC$.")
        st = ("$AB = AC$, $D$ нь $BC$ талын цэг. $BD = DC$ гэдгийг дараах байдлаар баталжээ.", st[1])
        rows = [("$AB = AC$", G1), ("$AD$", G2), ("$\\angle B = \\angle C$", ("суурийн өнцөг", "base angles")), ("$\\triangle ABD \\cong \\triangle ACD$", T["SAS"]), ("$BD = DC$", G3)]
        x, objs = 4, [seg("A", "B", ticks=1), seg("A", "C", ticks=1), seg("B", "C"), seg("A", "D")]
        why = ("$\\angle B$ нь $AB$ ба $AD$ талын хооронд биш. Энэ нь ТТӨ тул $4$ дүгээр мөр буруу.", "$\\angle B$ is not between the sides $AB$ and $AD$. This is SSA, so line $4$ is wrong.")
        fb = {3: ("$AB = AC$ тул суурийн өнцгүүд үнэхээр тэнцүү.", "$AB = AC$, so the base angles really are equal."), 5: ("Энэ мөр ч үндэслэлгүй, гэхдээ алдаа түүнээс өмнө гарсан.", "This line has no support either, but the mistake comes earlier."), 2: ("$AD$ хоёр гурвалжинд хоёуланд нь бий.", "$AD$ really belongs to both triangles.")}
        ck = [f"Abs({ln(p, 'B', 'D')}-{ln(p, 'D', 'C')}) > Rational(1,2)", *same(p, ("AB", "AC"))]
    elif k == "early":
        O_ = (4.0, 2.0)
        p = {"A": (0.0, 1.0), "D": (8.0, 3.0), "O": O_, "B": at(O_, 3.6, 142), "C": at(O_, 2.3, -38)}
        ok(p, ("OA", "OD"), ("AOB", "DOC"))
        st = ("$AD$ ба $BC$ хэрчим $O$ цэгт огтлолцож, $OA = OD$. $OB = OC$ гэдгийг дараах байдлаар баталжээ.", "The segments $AD$ and $BC$ meet at $O$, and $OA = OD$. This is meant to prove $OB = OC$.")
        rows = [("$OA = OD$", G1), ("$\\angle AOB = \\angle DOC$", ("босоо өнцөг", "vertical angles")), ("$\\angle A = \\angle D$", G3), ("$\\triangle AOB \\cong \\triangle DOC$", T["ASA"]), ("$OB = OC$", G3)]
        x, objs = 3, [seg("A", "O", ticks=1), seg("O", "D", ticks=1), seg("B", "C"), seg("A", "B"), seg("C", "D")]
        why = ("$3$ дугаар мөрд гурвалжнууд тэнцүү нь батлагдаагүй байхад харгалзах хэсгийн дүрмийг хэрэглэжээ. Өгөгдлөөс $\\angle A = \\angle D$ гарахгүй.", "Line $3$ uses corresponding parts before the triangles are proved congruent. $\\angle A = \\angle D$ does not follow from what is given.")
        fb = {2: ("Босоо өнцгүүд үргэлж тэнцүү.", "Vertical angles are always equal."), 4: ("Энэ мөр $3$ дугаар мөрд тулгуурласан. Алдаа түүнээс өмнө гарсан.", "This line rests on line $3$. The mistake comes earlier."), 5: ("Энэ мөр ч үндэслэлгүй, гэхдээ алдаа түүнээс өмнө гарсан.", "This line has no support either, but the mistake comes earlier.")}
        ck = [f"Abs({an(p, 'OAB')}-{an(p, 'ODC')}) > 5", *same(p, ("OA", "OD"))]
    else:
        p = {"A": (0.0, 0.0), "B": (8.0, 0.0), "C": (6.2, 3.4), "D": (1.8, 3.4)}
        ok(p, ("AD", "BC"))
        st = ("$AB \\parallel CD$, $BC = AD$. $AB = CD$ гэдгийг дараах байдлаар баталжээ.", "$AB \\parallel CD$ and $BC = AD$. This is meant to prove $AB = CD$.")
        rows = [("$BC = AD$", G1), ("$\\angle BCA = \\angle DAC$", ("$AB \\parallel CD$",) * 2), ("$AC$", G2), ("$\\triangle ABC \\cong \\triangle CDA$", T["SAS"]), ("$AB = CD$", G3)]
        x, objs = 2, [seg("A", "B", arrows=1), seg("D", "C", arrows=1), seg("B", "C", ticks=1), seg("A", "D", ticks=1), seg("A", "C")]
        why = ("$AB \\parallel CD$ бол $\\angle BAC = \\angle DCA$ гарна. $\\angle BCA = \\angle DAC$ болоход $BC \\parallel AD$ хэрэгтэй. $2$ дугаар мөр буруу.", "$AB \\parallel CD$ gives $\\angle BAC = \\angle DCA$. For $\\angle BCA = \\angle DAC$ we would need $BC \\parallel AD$. Line $2$ is wrong.")
        fb = {1: ("Энэ нь өгөгдсөн нөхцөл.", "That is given."), 3: ("$AC$ хоёр гурвалжинд хоёуланд нь бий.", "$AC$ really belongs to both triangles."), 4: ("Энэ мөр өмнөх мөрүүдэд тулгуурласан. Алдаа түүнээс өмнө гарсан.", "This line rests on the ones before it. The mistake comes earlier.")}
        ck = [f"Abs({an(p, 'BCA')}-{an(p, 'DAC')}) > 5", *same(p, ("BC", "AD"))]
    tb = [table([("№", "No.")[l], ("Дүгнэлт", "Statement")[l], ("Үндэслэл", "Reason")[l]], [[f"${i+1}$", r[0], r[1][l]] for i, r in enumerate(rows)]) for l in (0, 1)]
    return P(f"{st[0]} Анхны алдаа хэддүгээр мөрд байна вэ? Дугаарыг нь бичээрэй.{tb[0]}", f"{st[1]} On what line is the first mistake? Write its number.{tb[1]}",
             n(x), [(n(i), "line", f) for i, f in fb.items()], why, ("Мөр бүрийн үндэслэл зөвхөн өгөгдөл ба өмнөх мөрүүдэд тулгуурлах ёстой.", "Each reason may rest only on what is given and on the lines before it."), ck, fig=fig(p, objs, height=200))


@H.kind("figure", 3, [(5, 7, 64), (4, 6, 58), (7, 8, 70)])
def _(u, v, b):
    c = u + v
    bc = v * c / u
    A_, B_ = at((0, 0), c, b), (0.0, 0.0)
    C_ = (bc, 0.0)
    p = {"A": A_, "B": B_, "C": C_, "E": on(A_, B_, u / c), "D": on(A_, C_, u / c)}
    ok(p, ("ED", "EB"), ("EBD", "DBC"), ("EBD", "EDB"))
    assert abs(dist(p["A"], p["E"]) - u) < 1e-6 and abs(dist(p["E"], p["D"]) - v) < 1e-6
    return P(f"$BD$ нь $\\angle ABC$-ийн биссектрис. $E$ нь $AB$ тал, $D$ нь $AC$ тал дээр оршиж, $DE \\parallel BC$. $AE = {u}$ см, $DE = {v}$ см бол $AB$ хэдэн сантиметр вэ?", f"$BD$ bisects $\\angle ABC$. $E$ is on side $AB$, $D$ is on side $AC$, and $DE \\parallel BC$. $AE = {u}$ cm and $DE = {v}$ cm. How many centimetres is $AB$?",
             n(c), [(n(2 * u), "wrong-idea", ("$E$ нь $AB$-ийн дундаж цэг биш.", "$E$ is not the midpoint of $AB$.")), (n(v), "half-way", ("Энэ нь $EB$. $AE$ хэсгийг нэмэх үлджээ.", "That is $EB$. The part $AE$ still has to be added.")), (n(2 * v), "wrong-idea", (f"$AE = {u}$, харин $EB$ нь $DE$-тэй тэнцүү.", f"$AE = {u}$, and it is $EB$ that equals $DE$."))],
             (f"$\\angle EBD = \\angle DBC$ (биссектрис), $\\angle DBC = \\angle EDB$ ($DE \\parallel BC$). Иймд $EBD$ гурвалжинд $EB = ED = {v}$. $AB = {u} + {v} = {c}$ см.", f"$\\angle EBD = \\angle DBC$ (bisector) and $\\angle DBC = \\angle EDB$ ($DE \\parallel BC$). So in triangle $EBD$, $EB = ED = {v}$. $AB = {u} + {v} = {c}$ cm."),
             ("$EBD$ гурвалжны хоёр өнцөг тэнцүү гэдгийг харуулаарай.", "Show that two angles of triangle $EBD$ are equal."), [f"Eq({u}+{v}, {c})", *same(p, ("ED", "EB"))],
             fig=fig(p, [*path("ABCA"), seg("B", "D"), seg("E", "D"), ang("B", "E", "D", arcs=1), ang("B", "D", "C", arcs=1)], height=210))


@H.kind("figure", 3, [(75,), (82,), (48,)])
def _(t):
    x = 120 - t
    s = 7.0
    k = sin(radians(x)) / (sin(radians(x)) + sin(radians(t)))    # AD : AB, from triangle ADF
    A_, B_, C_ = (0.0, 0.0), (s, 0.0), at((0, 0), s, 60)
    p = {"A": A_, "B": B_, "C": C_, "D": on(A_, B_, k), "E": on(B_, C_, k), "F": on(C_, A_, k)}
    ok(p, ("AD", "BE"), ("BE", "CF"), ("ADF", t), ("BDE", x), ("DE", "EF"))
    return P(f"$ABC$ адил талт гурвалжны $AB$, $BC$, $CA$ тал дээр $D$, $E$, $F$ цэгийг $AD = BE = CF$ байхаар авав. $\\angle ADF = {t}^\\circ$ бол $\\angle BDE$ хэдэн градус вэ?", f"On the sides $AB$, $BC$, $CA$ of an equilateral triangle $ABC$, points $D$, $E$, $F$ are taken so that $AD = BE = CF$. $\\angle ADF = {t}^\\circ$. How many degrees is $\\angle BDE$?",
             d(x), [(d(t), "wrong-pair", ("$\\angle ADF$ нь $\\angle BED$-тэй харгалзана.", "$\\angle ADF$ corresponds to $\\angle BED$.")), (d(60), "other-angle", ("Энэ нь $\\angle A$, $\\angle B$, $\\angle C$-ийн хэмжээ.", "That is the size of $\\angle A$, $\\angle B$ and $\\angle C$.")), (d(180 - t), "half-way", ("Энэ нь $\\angle BDE$ ба $\\angle EDF$ хоёрын нийлбэр.", "That is $\\angle BDE$ and $\\angle EDF$ together."))],
             (f"Талууд тэнцүү тул $AF = BD$. $AD = BE$, $\\angle A = \\angle B = 60^\\circ$, иймд ${tri_('ADF')} \\cong {tri_('BED')}$ (ТӨТ). $\\angle BDE = \\angle AFD = 180^\\circ - 60^\\circ - {t}^\\circ = {x}^\\circ$.", f"The sides are equal, so $AF = BD$. With $AD = BE$ and $\\angle A = \\angle B = 60^\\circ$, ${tri_('ADF')} \\cong {tri_('BED')}$ (SAS). $\\angle BDE = \\angle AFD = 180^\\circ - 60^\\circ - {t}^\\circ = {x}^\\circ$."),
             ("$ADF$ ба $BED$ гурвалжны тэнцүү хэсгүүдийг олоорой.", "Find the equal parts of triangles $ADF$ and $BED$."), [f"Eq(180-60-{t}, {x})", chk(p, "BDE", x), *same(p, ("AF", "BD"))],
             fig=fig(p, [*path("ABCA"), *path("DEFD", color="accent"), ang("D", "A", "F", f"{t}°")], height=220))


@H.kind("figure", 3, [(25,), (32,), (18,)])
def _(t):
    s = 5.0
    k = sin(radians(t)) / cos(radians(t))
    p = {"A": (0.0, 0.0), "B": (s, 0.0), "C": (s, s), "D": (0.0, s), "E": (s, s * k), "F": (s - s * k, s)}
    ok(p, ("BE", "CF"), ("BAE", t), ("DFB", 90 + t), ("AE", "BF"))
    x = 90 + t
    return P(f"$ABCD$ квадратын $BC$ тал дээр $E$, $CD$ тал дээр $F$ цэгийг $BE = CF$ байхаар авав. $\\angle BAE = {t}^\\circ$ бол $\\angle DFB$ хэдэн градус вэ?", f"In the square $ABCD$, $E$ is on side $BC$ and $F$ is on side $CD$ so that $BE = CF$. $\\angle BAE = {t}^\\circ$. How many degrees is $\\angle DFB$?",
             d(x), [(d(90 - t), "next"), (d(t), "wrong-pair", ("Энэ нь $\\angle BAE$ ба $\\angle CBF$.", "That is $\\angle BAE$ and $\\angle CBF$.")), (d(180 - t), "wrong-idea", ("$\\angle BFC$ нь $\\angle BAE$-тэй биш, $\\angle AEB$-тэй харгалзана.", "$\\angle BFC$ corresponds to $\\angle AEB$, not to $\\angle BAE$."))],
             (f"$AB = BC$, $\\angle B = \\angle C = 90^\\circ$, $BE = CF$ тул ${tri_('ABE')} \\cong {tri_('BCF')}$ (ТӨТ). $\\angle CBF = {t}^\\circ$. $\\angle DFB$ нь $BCF$ гурвалжны гадаад өнцөг: $90^\\circ + {t}^\\circ = {x}^\\circ$.", f"$AB = BC$, $\\angle B = \\angle C = 90^\\circ$ and $BE = CF$, so ${tri_('ABE')} \\cong {tri_('BCF')}$ (SAS). $\\angle CBF = {t}^\\circ$. $\\angle DFB$ is an exterior angle of triangle $BCF$: $90^\\circ + {t}^\\circ = {x}^\\circ$."),
             ("$ABE$ ба $BCF$ гурвалжныг харьцуулаарай.", "Compare triangles $ABE$ and $BCF$."), [f"Eq(90+{t}, {x})", chk(p, "DFB", x), *same(p, ("BE", "CF"))],
             fig=fig(p, [*path("ABCDA"), seg("A", "E"), seg("B", "F"), ang("A", "B", "E", f"{t}°")], height=210))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэмэлт хэрчим татах эсвэл далд тэнцүү гурвалжныг олох хэрэгтэй бодлогууд.", "These need an extra segment or a hidden pair of congruent triangles."),
         ("Нэмэлт байгуулалт хийж, хэд хэдэн теоремыг холбон бодох.", "Add a construction and link several theorems."),
         ("Тэнцүү хэрчмүүдээс адил хажуут гурвалжин үүсгэж, өнцгүүдийг нэг үсгээр илэрхийлнэ.", "Build isosceles triangles from equal segments and write all the angles with one letter."))


@X.kind("figure", 4, [(22,), (25,), (18,)])
def _(t):
    x = 60 - t
    a = 6.0
    c = a * sin(radians(t)) / sin(radians(60 - t))
    p = {"A": (0.0, 0.0), "C": (a, 0.0), "E": (a + c, 0.0), "B": at((0, 0), a, 60), "D": at((a, 0), c, 60)}
    ok(p, ("CD", "DE"), ("CAD", t), ("BEC", x), ("AD", "BE"))
    return P(f"$A$, $C$, $E$ нэг шулуун дээр оршино. $ABC$ ба $CDE$ нь тэр шулууны нэг талд байрласан адил талт гурвалжнууд. $\\angle CAD = {t}^\\circ$ бол $\\angle BEC$ хэдэн градус вэ?", f"$A$, $C$, $E$ lie on one line. $ABC$ and $CDE$ are equilateral triangles on the same side of that line. $\\angle CAD = {t}^\\circ$. How many degrees is $\\angle BEC$?",
             d(x), [(d(t), "wrong-pair", ("$\\angle CAD$ нь $\\angle CBE$-тэй харгалзана, $\\angle BEC$-тэй биш.", "$\\angle CAD$ corresponds to $\\angle CBE$, not to $\\angle BEC$.")), (d(30), "wrong-idea", ("$BE$ нь $\\angle CED$-г таллан хуваах албагүй.", "$BE$ need not cut $\\angle CED$ in half.")), (d(180 - x), "wrong-idea", ("$BCE$ гурвалжны нэг өнцөг $120^\\circ$ тул нөгөө нь хурц.", "Triangle $BCE$ has an angle of $120^\\circ$, so this one is acute."))],
             (f"$AC = BC$, $CD = CE$, $\\angle ACD = \\angle BCE = 120^\\circ$ тул ${tri_('ACD')} \\cong {tri_('BCE')}$ (ТӨТ). $\\angle CBE = {t}^\\circ$, $\\angle BEC = 180^\\circ - 120^\\circ - {t}^\\circ = {x}^\\circ$.", f"$AC = BC$, $CD = CE$ and $\\angle ACD = \\angle BCE = 120^\\circ$, so ${tri_('ACD')} \\cong {tri_('BCE')}$ (SAS). $\\angle CBE = {t}^\\circ$ and $\\angle BEC = 180^\\circ - 120^\\circ - {t}^\\circ = {x}^\\circ$."),
             ("$ACD$ ба $BCE$ гурвалжныг харьцуулаарай.", "Compare triangles $ACD$ and $BCE$."), [f"Eq(180-120-{t}, {x})", chk(p, "BEC", x)],
             fig=fig(p, [seg("A", "E"), *path("ABC"), *path("CDE"), seg("A", "D", color="accent"), seg("B", "E", color="accent"), ang("A", "D", "C", f"{t}°")], height=220))


@X.kind("modelling", 4, [(10, 13, 9, 11), (9, 14, 8, 12), (12, 17, 10, 15)])
def _(ac, bd, ab, bc):
    # a convex quadrilateral with diagonals ac and bd crossing at O
    p = {"A": (0.0, 0.0), "C": (float(ac), 0.0)}
    o = (ac * .45, 0.0)
    p["B"], p["D"] = at(o, bd * .55, 250), at(o, bd * .45, 70)
    p["W"] = (ac * .62, bd * .16)
    assert abs(dist(p["B"], p["D"]) - bd) < 1e-9
    x = ac + bd
    return P(f"Дөрвөн айл гүдгэр $ABCD$ дөрвөн өнцөгтийн оройд байрлана. $AC = {ac}$ км, $BD = {bd}$ км. $W$ худаг ухах гэж байна. Худгаас дөрвөн айл хүртэлх шулуун зайн нийлбэр хамгийн багадаа хэдэн километр байж болох вэ?", f"Four families live at the corners of a convex quadrilateral $ABCD$. $AC = {ac}$ km and $BD = {bd}$ km. A well $W$ is to be dug. What is the smallest possible sum, in kilometres, of the straight-line distances from it to the four families?",
             n(x), [(n(Q(x, 2)), "wrong-idea", ("$WA + WC$ нь $AC$-ийн тал биш, дор хаяж бүтэн $AC$.", "$WA + WC$ is at least the whole of $AC$, not half of it.")), (n(2 * x), "wrong-idea", ("Диагональ бүрийг хоёр удаа тоолжээ.", "Each diagonal was counted twice.")), (n(2 * bd), "wrong-pair", ("$WA + WC$ хосыг $BD$-тэй биш, $AC$-тэй жишнэ.", "The pair $WA + WC$ is compared with $AC$, not with $BD$."))],
             (f"$WA + WC \\ge AC = {ac}$, $WB + WD \\ge BD = {bd}$. Нийлбэр ${ac} + {bd} = {x}$ км-ээс багагүй. Худаг хоёр диагоналийн огтлолцол дээр байвал яг ${x}$ км болно.", f"$WA + WC \\ge AC = {ac}$ and $WB + WD \\ge BD = {bd}$. The sum is at least ${ac} + {bd} = {x}$ km. It is exactly ${x}$ km when the well is where the diagonals cross."),
             ("Эсрэг орших хоёр айлыг хосолж, гурвалжны тэнцэтгэл биш хэрэглээрэй.", "Pair the families at opposite corners and use the triangle inequality."), [f"Eq({ac}+{bd}, {x})"],
             fig=fig(p, [*path("ABCDA"), *[seg("W", c, dashed=True) for c in "ABCD"]], height=220))


@X.kind("figure", 5, [(35,), (28,), (32,)])
def _(t):
    x = 180 - 3 * t
    h = 4.0
    cot = lambda v: cos(radians(v)) / sin(radians(v))
    p = {"A": (0.0, h), "B": (-h * cot(2 * t), 0.0), "D": (0.0, 0.0), "C": (h * cot(t), 0.0)}
    assert abs(dist(p["A"], p["B"]) + dist(p["B"], p["D"]) - dist(p["D"], p["C"])) < 1e-9
    ok(p, ("ACB", t), ("BAC", x))
    return P(f"$D$ цэг $BC$ тал дээр, $AD \\perp BC$, $AB + BD = DC$. $\\angle C = {t}^\\circ$ бол $\\angle BAC$ хэдэн градус вэ?", f"$D$ is on side $BC$, $AD \\perp BC$ and $AB + BD = DC$. $\\angle C = {t}^\\circ$. How many degrees is $\\angle BAC$?",
             d(x), [(d(2 * t), "other-angle", ("Энэ нь $\\angle B$.", "That is $\\angle B$.")), (d(90 - t), "other-angle", ("Энэ нь $\\angle DAC$.", "That is $\\angle DAC$.")), (d(180 - 2 * t), "wrong-idea", ("Энд $\\angle B = \\angle C$ гэж авчээ. $AB = AC$ гэж өгөөгүй.", "This takes $\\angle B = \\angle C$. But $AB = AC$ is not given."))],
             (f"$DC$ дээр $DE = BD$ байх $E$ цэг авъя. ${tri_('ABD')} \\cong {tri_('AED')}$ (ТӨТ), $AE = AB$. $EC = DC - BD = AB = AE$ тул $\\angle EAC = {t}^\\circ$, $\\angle AED = {2*t}^\\circ$. $\\angle B = {2*t}^\\circ$, $\\angle BAC = 180^\\circ - {2*t}^\\circ - {t}^\\circ = {x}^\\circ$.", f"Take $E$ on $DC$ with $DE = BD$. ${tri_('ABD')} \\cong {tri_('AED')}$ (SAS), so $AE = AB$. $EC = DC - BD = AB = AE$, so $\\angle EAC = {t}^\\circ$ and $\\angle AED = {2*t}^\\circ$. $\\angle B = {2*t}^\\circ$ and $\\angle BAC = 180^\\circ - {2*t}^\\circ - {t}^\\circ = {x}^\\circ$."),
             ("$DC$ дээр $DE = BD$ байх $E$ цэг тэмдэглээрэй.", "Mark the point $E$ on $DC$ with $DE = BD$."), [f"Eq(180-2*{t}-{t}, {x})", chk(p, "BAC", x), f"Abs({ln(p, 'A', 'B')}+{ln(p, 'B', 'D')}-{ln(p, 'D', 'C')}) < Rational(1,1000)"],
             fig=fig(p, [*path("ABCA"), seg("A", "D"), ang("D", "A", "C", right=True), ang("C", "A", "B", f"{t}°")], height=200))


@X.kind("figure", 5, [("tri", 60, 44), ("sq", 90, 40), ("iso", 50, 56)])
def _(k, g, al):
    x = g // 2
    A_ = (0.0, 0.0)
    B_, C_, D_ = at(A_, 5, -90 - al / 2), at(A_, 5, -90 + al / 2), at(A_, 5, -90 + al / 2 + g)
    p = {"A": A_, "B": B_, "C": C_, "D": D_}
    objs = [seg("A", "B", ticks=1), seg("A", "C", ticks=1), seg("B", "C"), seg("B", "D", color="accent"), seg("A", "D", **({"ticks": 1} if k == "iso" else {}))]
    if k == "sq":
        p["E"] = (C_[0] + D_[0], C_[1] + D_[1])
        ok(p, ("CE", "AC"), ("ACE", 90))
        objs += [seg("C", "E"), seg("E", "D")]
    else:
        objs += [seg("C", "D")]
    ok(p, ("AB", "AC"), ("AD", "AC"), ("DBC", x))
    objs.append(ang("B", "C", "D", "?"))
    if k == "iso":
        objs.append(ang("A", "C", "D", f"{g}°"))
    st = {"tri": ("$ABC$ гурвалжинд $AB = AC$. $AC$ тал дээр гадагш нь $ACD$ адил талт гурвалжин байгуулав.", "In triangle $ABC$, $AB = AC$. An equilateral triangle $ACD$ is drawn outwards on side $AC$."),
          "sq": ("$ABC$ гурвалжинд $AB = AC$. $AC$ тал дээр гадагш нь $ACED$ квадрат байгуулав.", "In triangle $ABC$, $AB = AC$. A square $ACED$ is drawn outwards on side $AC$."),
          "iso": (f"$AB = AC = AD$, $\\angle CAD = {g}^\\circ$. $B$ ба $D$ цэг $AC$-ийн хоёр өөр талд оршино.", f"$AB = AC = AD$ and $\\angle CAD = {g}^\\circ$. $B$ and $D$ lie on opposite sides of $AC$.")}[k]
    why0 = {"tri": ("$\\angle CAD = 60^\\circ$, $AD = AC = AB$.",) * 2, "sq": ("$\\angle CAD = 90^\\circ$, $AD = AC = AB$.",) * 2, "iso": ("$AB = AD$, $AB = AC$.",) * 2}[k]
    third = {"tri": (45, ("$\\angle DBC$ нь $\\angle CAD$-ийн тал. $\\angle CAD$ энд тэгш өнцөг биш.", "$\\angle DBC$ is half of $\\angle CAD$, and here $\\angle CAD$ is not a right angle.")), "sq": (30, ("$\\angle DBC$ нь $\\angle CAD$-ийн тал. Энд $\\angle CAD$ нь $60^\\circ$ биш.", "$\\angle DBC$ is half of $\\angle CAD$, and here $\\angle CAD$ is not $60^\\circ$.")), "iso": ((180 - g) // 2, ("Энэ нь $\\angle ACD$.", "That is $\\angle ACD$."))}[k]
    return P(f"{st[0]} $\\angle DBC$ хэдэн градус вэ?", f"{st[1]} How many degrees is $\\angle DBC$?",
             d(x), [(d(g), "wrong-idea", ("Энэ нь $\\angle CAD$.", "That is $\\angle CAD$.")), (d(third[0]), "wrong-idea", third[1]), (d(Q(g, 4)), "wrong-idea", ("Нэг удаа илүү таллажээ.", "It was halved once too often."))],
             (f"{why0[0]} $\\angle BAC = a$ гэе. $\\angle ABC = 90^\\circ - \\frac{{a}}{{2}}$. $ABD$ гурвалжинд $\\angle ABD = 90^\\circ - \\frac{{a + {g}^\\circ}}{{2}}$. $\\angle DBC = \\angle ABC - \\angle ABD = \\frac{{{g}^\\circ}}{{2}} = {x}^\\circ$, $a$-аас хамаарахгүй.", f"{why0[1]} Let $\\angle BAC = a$. $\\angle ABC = 90^\\circ - \\frac{{a}}{{2}}$. In triangle $ABD$, $\\angle ABD = 90^\\circ - \\frac{{a + {g}^\\circ}}{{2}}$. $\\angle DBC = \\angle ABC - \\angle ABD = \\frac{{{g}^\\circ}}{{2}} = {x}^\\circ$, whatever $a$ is."),
             ("$\\angle BAC = a$ гэж тэмдэглээд, $ABC$ ба $ABD$ адил хажуут гурвалжны суурийн өнцгийг илэрхийлээрэй.", "Let $\\angle BAC = a$ and write the base angles of the isosceles triangles $ABC$ and $ABD$."), [chk(p, "DBC", x), f"Eq(simplify((90-a/2)-(90-(a+{g})/2)), {x})"],
             fig=fig(p, objs, height=220))


@X.kind("figure", 5, [(100, 45), (80, 56), (110, 40)])
def _(a, b):
    x = 90 - a // 2
    B_, C_, A_ = by_angles(b, 180 - a - b, 9)
    ab, ac = dist(A_, B_), dist(A_, C_)
    p = {"A": A_, "B": B_, "C": C_, "D": (ab, 0.0), "E": (9 - ac, 0.0)}
    ok(p, ("BA", "BD"), ("CA", "CE"), ("BAC", a), ("DAE", x))
    assert 0 < 9 - ac < ab < 9
    return P(f"$ABC$ гурвалжны $BC$ тал дээр $D$, $E$ цэгийг $BD = BA$, $CE = CA$ байхаар авав. $\\angle BAC = {a}^\\circ$ бол $\\angle DAE$ хэдэн градус вэ?", f"On side $BC$ of triangle $ABC$ points $D$ and $E$ are taken so that $BD = BA$ and $CE = CA$. $\\angle BAC = {a}^\\circ$. How many degrees is $\\angle DAE$?",
             d(x), [(d(180 - a), "half-way", ("Энэ нь $\\angle B$ ба $\\angle C$ хоёрын нийлбэр.", "That is $\\angle B$ and $\\angle C$ together.")), (d(a // 2), "wrong-idea", ("$\\angle BAC$-г таллаад болохгүй. $BAD$ ба $CAE$ гурвалжны суурийн өнцгийг олоорой.", "Halving $\\angle BAC$ does not give it. Find the base angles of triangles $BAD$ and $CAE$.")), (d(180 - x), "wrong-idea", ("Энэ нь $\\angle ADE$ ба $\\angle AED$ хоёрын нийлбэр.", "That is $\\angle ADE$ and $\\angle AED$ together."))],
             (f"$\\angle ADB = 90^\\circ - \\frac{{\\angle B}}{{2}}$, $\\angle AEC = 90^\\circ - \\frac{{\\angle C}}{{2}}$. $ADE$ гурвалжнаас $\\angle DAE = 180^\\circ - \\angle ADB - \\angle AEC = \\frac{{\\angle B + \\angle C}}{{2}} = \\frac{{180^\\circ - {a}^\\circ}}{{2}} = {x}^\\circ$.", f"$\\angle ADB = 90^\\circ - \\frac{{\\angle B}}{{2}}$ and $\\angle AEC = 90^\\circ - \\frac{{\\angle C}}{{2}}$. In triangle $ADE$, $\\angle DAE = 180^\\circ - \\angle ADB - \\angle AEC = \\frac{{\\angle B + \\angle C}}{{2}} = \\frac{{180^\\circ - {a}^\\circ}}{{2}} = {x}^\\circ$."),
             ("$BAD$ ба $CAE$ адил хажуут гурвалжны суурийн өнцгийг $\\angle B$, $\\angle C$-ээр илэрхийлээрэй.", "Write the base angles of the isosceles triangles $BAD$ and $CAE$ in terms of $\\angle B$ and $\\angle C$."), [f"Eq(Rational(180-{a},2), {x})", chk(p, "DAE", x)],
             fig=fig(p, [*path("BC"), seg("A", "B"), seg("A", "C"), seg("A", "D"), seg("A", "E")], height=200))


@X.kind("open", 5, [(20, 6), (40, 8), (100, 10)])
def _(N, x):
    L = [1, 2]
    while L[-1] + L[-2] <= N:
        L.append(L[-1] + L[-2])
    assert len(L) == x
    return P(f"Савхнуудын урт $1$ см-ээс ${N}$ см хүртэлх бүхэл тоо, бүгд өөр урттай. Аль ч гурвыг нь авахад гурвалжин үүсэхгүй бол хамгийн олондоо хэдэн савх байх вэ?", f"Some sticks have whole-number lengths from $1$ cm to ${N}$ cm, all different. No three of them can form a triangle. What is the greatest possible number of sticks?",
             n(x), [(n(x - 1), "wrong-idea", ("$1$, $2$, $3$ см савхаар гурвалжин үүсэхгүй. Хамгийн богино уртуудаас эхлээрэй.", "Sticks of $1$, $2$ and $3$ cm make no triangle. Start from the shortest lengths.")), (n(x + 1), "wrong-idea", (f"Нэмэх савх дор хаяж ${L[-2]} + {L[-1]} = {L[-1]+L[-2]}$ см байх ёстой. Энэ нь хэт урт.", f"One more stick would have to be at least ${L[-2]} + {L[-1]} = {L[-1]+L[-2]}$ cm. That is too long.")), (n(2), "wrong-idea", ("Гурван савх авсан ч гурвалжин үүсэхгүй байж болно: $1$, $2$, $3$.", "Three sticks may fail to make a triangle too: $1$, $2$, $3$."))],
             (f"Өсөх дарааллаар байрлуулбал савх бүр өмнөх хоёрынхоо нийлбэрээс багагүй байх ёстой. Хамгийн богиноор нь авбал ${', '.join(map(str, L))}$. Дараагийнх нь ${L[-1]+L[-2]} > {N}$ тул хамгийн олондоо ${x}$.", f"In increasing order each stick must be at least the sum of the two before it. The shortest choice is ${', '.join(map(str, L))}$. The next would be ${L[-1]+L[-2]} > {N}$, so the most is ${x}$."),
             ("Савхнуудыг өсөх дарааллаар тавиад, дараагийнх нь хамгийн багадаа хэд байхыг олоорой.", "Put the sticks in increasing order and find the least length of the next one."), [f"fibonacci({x+1}) <= {N}", f"fibonacci({x+2}) > {N}"])


PARTS = [A, B, C, D, E, F_, G, H, X]
