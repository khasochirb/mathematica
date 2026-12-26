# -*- coding: utf-8 -*-
"""Integrated Math 1 · Quantities and the structure of expressions.

Skill: treat a number and its unit as one thing, know how far a measurement can
be trusted, read what each part of an expression does, turn a drawing or a story
into an equation, and solve a formula for the letter that is needed.
What goes wrong: a conversion fraction upside down; an area converted with the
factor of a length; unlike units in one equation; a rounded number taken for an
exact one; only one term of a side divided; the answer to a step given as the
answer to the question.
Can do it: let the units show that a formula is wrong, decide from the precision
whether a part surely fits, and build, rearrange and restrict a formula that was
only drawn.
"""
import math

import sympy as sp

from bank_kit import WHY, W, P, Part, Q, S, ang, arc, big, circle, dec, geo_fig, lin, note, plane, polygon, rat, seg, table

UNIT, PREFIX = "quantities-and-expressions", "im1-qe"
TITLE = ("Хэмжигдэхүүн ба илэрхийллийн бүтэц", "Quantities & the Structure of Expressions")
BLURB = ("Нэгж ба нарийвчлал, илэрхийллийн бүтцийг унших, зураг ба нөхцөл байдлаас тэгшитгэл зохиох, томьёог хувиргах.",
         "Units and precision, reading an expression's structure, equations from drawings and situations, and rearranging formulas.")
MASTERY = {
    "skill": ("Нэгж ба нарийвчлалыг зөв хэрэглэж, илэрхийллийн бүтцийг уншин, зураг ба өгүүлбэрээс тэгшитгэл зохиож, томьёог хэрэгтэй үсгийн хувьд бодно.",
              "Use units and precision correctly, read the structure of an expression, write an equation from a drawing or a story, and solve a formula for the letter that is needed."),
    "mistakes": [
        ("Хөрвүүлэх бутархайг урвуу нь тавих.", "Putting a conversion fraction upside down."),
        ("Талбайг уртын үржигдэхүүнээр хөрвүүлэх.", "Converting an area with the factor of a length."),
        ("Өөр нэгжтэй тоонуудыг нэг тэгшитгэлд нэмэх.", "Adding numbers with different units in one equation."),
        ("Тоймлосон тоог яг тоо гэж үзэх.", "Taking a rounded number for an exact one."),
        ("Тэгшитгэлийн нэг талын зөвхөн нэг гишүүнийг хуваах.", "Dividing only one term of a side."),
    ],
    "canDo": ("Нэгжийг нь хараад томьёо буруу болохыг мэдэж, хэмжилтийн нарийвчлалаас эд анги багтах эсэхийг шийдэж, зураг дээрх хамаарлыг томьёо болгон бичээд хувиргана.",
              "Tell from its units that a formula is wrong, decide from the precision whether a part surely fits, and turn a drawing into a formula and rearrange it."),
}
WHY.update({
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the arithmetic. Check it again."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
})


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def d(v):
    """A decimal when it ends, a fraction when it does not."""
    v = Q(v)
    q = v.q
    for p in (2, 5):
        while q % p == 0:
            q //= p
    return big(v.p) if v.q == 1 else dec(v) if q == 1 else rat(v)


def u(v, mn, en=None):
    """A quantity: u(Q(1, 2), "м", "m")."""
    v = v if isinstance(v, str) else d(v)
    return (f"${v}$ {mn}", f"${v}$ {en or mn}")


def m(s):
    return f"${s}$"


def rect(i, x1, y1, x2, y2):
    """Corners i0 … i3 anticlockwise from the lower left."""
    return {f"{i}0": (x1, y1), f"{i}1": (x2, y1), f"{i}2": (x2, y2), f"{i}3": (x1, y2)}


def sides(i, b=None, r=None, t=None, l=None, **kw):
    return [seg(f"{i}{k}", f"{i}{(k + 1) % 4}", s, **kw) for k, s in enumerate((b, r, t, l))]


def two(f):
    """A figure whose words differ: f(0) with the Mongolian labels, f(1) with the English ones."""
    return (f(0), f(1))


def L2(s):
    """Letters as a list: 'BD' -> $B$, $D$ in one piece of maths."""
    return "$" + ",\\ ".join(s) + "$"


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Нэгжтэй тоо", "Numbers with units"),
         ("Тоо бүрийг нэгжтэй нь хамт аваарай. Нэгжүүд нь ямар үйлдэл хийхийг хэлж өгнө.", "Carry every number together with its unit. The units tell you what to do."),
         ("Нэгжийг хөрвүүлж, нэгжээр нь томьёог шалгах.", "Convert units and test a formula by its units."),
         ("Хөрвүүлэх гэдэг нь $1$-тэй тэнцүү бутархайгаар үржүүлэх явдал. Арилгах нэгж хураагдах ёстой.", "To convert is to multiply by a fraction equal to $1$. The unit you want to lose must cancel."))


@A.kind("direct", 1, [(2, 5, 3, 4, 6), (3, 4, 2, 7, 9), (5, 2, 3, 8, 15)])
def _(p, q, r, s, k):
    b, v = Q(k * q, p), Q(k * q * s, p * r)
    assert b.q == v.q == 1
    return P(f"Ширээний тоглоомд ${p}$ улаан чулууг ${q}$ цэнхэр чулуугаар, ${r}$ цэнхэр чулууг ${s}$ ногоон чулуугаар сольдог. ${k}$ улаан чулууг хэдэн ногоон чулуугаар солих вэ?",
             f"In a board game ${p}$ red stones are exchanged for ${q}$ blue ones, and ${r}$ blue stones for ${s}$ green ones. How many green stones do you get for ${k}$ red ones?",
             n(v), [(n(b), "halfway", ("Энэ нь цэнхэр чулууны тоо. Цааш ногоон болгоорой.", "That is the number of blue stones. Go on to green.")),
                    (n(k * q * s), "not-divided", ("Зөвхөн үржүүлжээ. Солих дүрэм бүрийг бутархай болгож бичээрэй.", "That only multiplies. Write each exchange rule as a fraction.")),
                    (n(b * r / s), "factor-inverted", ("Хоёр дахь бутархайг урвуу нь тавьжээ. Цэнхэр нь хураагдах ёстой.", "The second fraction is upside down. Blue must cancel."))],
             (f"${k} \\cdot \\frac{{{q}}}{{{p}}} \\cdot \\frac{{{s}}}{{{r}}} = {b} \\cdot \\frac{{{s}}}{{{r}}} = {v}$.",) * 2,
             ("Эхлээд хэдэн цэнхэр чулуу болохыг олоорой.", "First find how many blue stones that is."), [f"Eq(Rational({v},{s})*{r}, Rational({k},{p})*{q})"])


KU = [
    ("Хананд орох будгийг $V = \\frac{A}{k}$ томьёогоор олно. $A$ нь ханын талбай (м²), $V$ нь будгийн хэмжээ (л).", "The paint needed for a wall is $V = \\frac{A}{k}$, where $A$ is the area of the wall (m²) and $V$ is the amount of paint (L).",
     ("м²/л", "m²/L"), [(("л/м²", "L/m²"), "unit-inverted", ("Урвуу нь болжээ. $k = \\frac{A}{V}$.", "It is upside down. $k = \\frac{A}{V}$.")), (("м²·л", "m²·L"), "unit-multiplied", ("Нэгжүүдийг үржүүлжээ. $k = \\frac{A}{V}$ тул хуваана.", "The units were multiplied. As $k = \\frac{A}{V}$, divide them.")), (("л", "L"), "unit-of-answer", ("Энэ нь $V$-ийн нэгж.", "That is the unit of $V$."))],
     ("$k = \\frac{A}{V}$ тул нэгж нь м²/л. $k$ нь $1$ л будгаар будаж болох талбай.", "$k = \\frac{A}{V}$, so its unit is m²/L. $k$ is the area that $1$ L of paint covers."), "Eq(a**2/(a**2/b), b)"),
    ("Цэцэрлэг услахад орох усыг $V = kAt$ томьёогоор олно. $A$ нь талбай (м²), $t$ нь услах хугацаа (ц), $V$ нь усны хэмжээ (л).", "The water used on a garden is $V = kAt$, where $A$ is the area (m²), $t$ is the watering time (h) and $V$ is the amount of water (L).",
     ("л/(м²·ц)", "L/(m²·h)"), [(("л/м²", "L/m²"), "unit-missed", ("Хугацааны нэгжийг орхижээ.", "The unit of time is left out.")), (("л/ц", "L/h"), "unit-missed", ("Талбайн нэгжийг орхижээ.", "The unit of area is left out.")), (("м²·ц/л", "m²·h/L"), "unit-inverted", ("Урвуу нь болжээ. $k = \\frac{V}{At}$.", "It is upside down. $k = \\frac{V}{At}$."))],
     ("$k = \\frac{V}{At}$ тул нэгж нь л/(м²·ц). $k$ нь $1$ м² талбайд $1$ цагт орох ус.", "$k = \\frac{V}{At}$, so its unit is L/(m²·h). $k$ is the water used on $1$ m² in $1$ hour."), "Eq((a*b*c)/(a*b), c)"),
    ("Тариалангийн талбайн ургацыг $m = kA$ томьёогоор олно. $A$ нь талбай (га), $m$ нь ургацын масс (т).", "The harvest from a field is $m = kA$, where $A$ is the area (ha) and $m$ is the mass of the harvest (t).",
     ("т/га", "t/ha"), [(("га/т", "ha/t"), "unit-inverted", ("Урвуу нь болжээ. $k = \\frac{m}{A}$.", "It is upside down. $k = \\frac{m}{A}$.")), (("т·га", "t·ha"), "unit-multiplied", ("Нэгжүүдийг үржүүлжээ. $k = \\frac{m}{A}$ тул хуваана.", "The units were multiplied. As $k = \\frac{m}{A}$, divide them.")), (("т", "t"), "unit-of-answer", ("Энэ нь $m$-ийн нэгж.", "That is the unit of $m$."))],
     ("$k = \\frac{m}{A}$ тул нэгж нь т/га. $k$ нь $1$ га талбайгаас авах ургац.", "$k = \\frac{m}{A}$, so its unit is t/ha. $k$ is the harvest from $1$ ha."), "Eq((a*b)/b, a)"),
]


@A.kind("reverse", 1, [0, 1, 2])
def _(i):
    mn, en, a, w, why, c = KU[i]
    return P(mn + " $k$ тогтмол ямар нэгжтэй вэ?", en + " What is the unit of the constant $k$?", a, w, why,
             ("Томьёоноос $k$-г олоод, үсэг бүрийн оронд нэгжийг нь тавиарай.", "Solve the formula for $k$ and put the unit in place of each letter."), [c])


DIM = [
    (("эзэлхүүн (м³)", "a volume (m³)"), 3, ["ab + h", "\\frac{abh}{3}", "2(ab + bh)", "a^2h + b^3"], "BD",
     [("AB", ("$A$-д м² дээр м нэмжээ. Ийм нийлбэр утгагүй.", "In $A$ metres are added to square metres. Such a sum has no meaning.")), ("C", ("$C$-ийн нэгж нь м².", "The unit of $C$ is m².")), ("CD", ("$C$-ийн нэгж нь м².", "The unit of $C$ is m²."))]),
    (("талбай (м²)", "an area (m²)"), 2, ["\\frac{(a + b)h}{2}", "a^2b", "ab + h^2", "\\frac{a + b}{h}"], "AC",
     [("BC", ("$B$-ийн нэгж нь м³.", "The unit of $B$ is m³.")), ("AD", ("$D$-д м-ийг м-д хуваасан тул нэгжгүй тоо гарна.", "In $D$ metres are divided by metres, which leaves a number without a unit.")), ("B", ("$B$-ийн нэгж нь м³.", "The unit of $B$ is m³."))]),
    (("урт (м)", "a length (m)"), 1, ["\\frac{ab}{h}", "ab + bh", "a + 2b + h", "\\frac{abh}{2}"], "AC",
     [("BC", ("$B$-ийн нэгж нь м².", "The unit of $B$ is m².")), ("CD", ("$D$-ийн нэгж нь м³.", "The unit of $D$ is m³.")), ("B", ("$B$-ийн нэгж нь м².", "The unit of $B$ is m²."))]),
]


def _degree(tex):
    """The power of the unit in a formula of lengths, or None when unlike units are added."""
    t = tex.replace("\\frac{(a + b)h}{2}", "((a+b)*h)/2").replace("\\frac{abh}{3}", "a*b*h/3").replace("\\frac{abh}{2}", "a*b*h/2").replace("\\frac{a + b}{h}", "(a+b)/h").replace("\\frac{ab}{h}", "a*b/h")
    t = t.replace("a^2h", "a**2*h").replace("a^2b", "a**2*b").replace("^", "**").replace("2(ab + bh)", "2*(a*b+b*h)").replace("ab", "a*b").replace("bh", "b*h").replace("2b", "2*b")
    a, b, h, k = sp.symbols("a b h k", positive=True)
    e = sp.sympify(t, locals=dict(a=a, b=b, h=h))
    g = sp.simplify(e.subs({a: k * a, b: k * b, h: k * h}, simultaneous=True) / e)
    return next((i for i in range(4) if sp.simplify(g - k ** i) == 0), None)


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    what, deg, fs, good, wr = DIM[i]
    assert "".join(L for L, f in zip("ABCD", fs) if _degree(f) == deg) == good
    T = table(["$A$", "$B$", "$C$", "$D$"], [[*map(m, fs)]])
    return P(f"$a$, $b$, $h$ нь метрээр хэмжсэн урт.{T}Нэгжээр нь шалгаж, {what[0]} илэрхийлж болох бүх томьёоны үсгийг бичээрэй.",
             f"$a$, $b$ and $h$ are lengths in metres.{T}Test the units and write the letters of all the formulas that could give {what[1]}.",
             L2(good), [(L2(w), "units-not-tested", y) for w, y in wr],
             (("$A$ нь утгагүй нийлбэр, $B$: м³, $C$: м², $D$: м³." if i == 0 else "$A$: м², $B$: м³, $C$: м², $D$ нь нэгжгүй." if i == 1 else "$A$: м, $B$: м², $C$: м, $D$: м³."), ("$A$ is a meaningless sum, $B$: m³, $C$: m², $D$: m³." if i == 0 else "$A$: m², $B$: m³, $C$: m², $D$ has no unit." if i == 1 else "$A$: m, $B$: m², $C$: m, $D$: m³.")),
             ("Үсэг бүрийн оронд «м» гэж тавиад хялбарчлаарай. Тоо нь нэгжид нөлөөлөхгүй.", "Put “m” in place of each letter and simplify. The numbers do not change the unit."),
             [["Eq((2*a)*(2*b)*(2*h)/3, 8*(a*b*h/3))", "Eq(expand((2*a)**2*(2*h) + (2*b)**3 - 8*(a**2*h + b**3)), 0)"], ["Eq(expand((2*a+2*b)*(2*h)/2 - 4*(a+b)*h/2), 0)", "Eq(expand((2*a)*(2*b) + (2*h)**2 - 4*(a*b+h**2)), 0)"], ["Eq((2*a)*(2*b)/(2*h), 2*(a*b/h))", "Eq(expand(2*a+2*(2*b)+2*h - 2*(a+2*b+h)), 0)"]][i])


@A.kind("figure", 2, [(20, 60, 50, 30, 60, 10), (15, 40, 60, 80, 70, 10), (30, 50, 40, 90, 50, 10)])
def _(t1, v1, t2, v2, xm, st):
    s1, s2 = Q(v1 * t1, 60), Q(v2 * (t2 - t1), 60)
    s = s1 + s2
    xs = 5 if t1 % 10 else 10
    fig = tuple(plane(x=(0, xm), y=(0, 100), xStep=xs, yStep=10, data=True, xLabel=("t, мин", "t, min")[k], yLabel=("v, км/ц", "v, km/h")[k], paths=[[(0, v1), (t1, v1), (t1, v2), (t2, v2)]]) for k in (0, 1))
    return P(f"График машины хурдыг харуулна. Машин ${t2}$ минутад нийт хэдэн километр явсан бэ?", f"The graph shows the speed of a car. How many kilometres did it travel in the ${t2}$ minutes altogether?",
             u(s, "км", "km"), [(u(s * 60, "км", "km"), "units-clash", ("Км/ц-ийг минутаар шууд үржүүлжээ. Минутыг цаг болгоорой.", "Kilometres per hour were multiplied by minutes. Change the minutes to hours.")),
                                (u(Q((v1 + v2) * t2, 120), "км", "km"), "mean-speed", ("Хоёр хурдны дунджийг авчээ. Хоёр хэсэг өөр хугацаанд үргэлжилсэн.", "The mean of the two speeds was used. The two parts did not last equally long.")),
                                (u(s1, "км", "km"), "halfway", ("Энэ нь зөвхөн эхний хэсгийн зам.", "That is the distance of the first part only."))],
             (f"${v1} \\cdot \\frac{{{t1}}}{{60}} = {rat(s1)}$, ${v2} \\cdot \\frac{{{t2 - t1}}}{{60}} = {rat(s2)}$, нийт ${rat(s)}$ км.", f"${v1} \\cdot \\frac{{{t1}}}{{60}} = {rat(s1)}$ and ${v2} \\cdot \\frac{{{t2 - t1}}}{{60}} = {rat(s2)}$, altogether ${rat(s)}$ km."),
             ("Хоёр тэнхлэгийн нэгжийг харьцуулаарай. Цаг, минут хоёр зэрэг байна.", "Compare the units on the two axes. Hours and minutes are both there."), [f"Eq(Rational({v1},60)*{t1} + Rational({v2},60)*({t2}-{t1}), {s})"], fig=fig)


PLAN = [([(1, 1), (6, 1), (6, 3), (3, 3), (3, 4), (1, 4)], 5), ([(1, 1), (7, 1), (7, 3), (5, 3), (5, 4), (1, 4)], 4), ([(1, 1), (5, 1), (5, 2), (4, 2), (4, 4), (1, 4)], 3)]


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    v, k = PLAN[i]
    ar = abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(v, v[1:] + v[:1]))) // 2
    per = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(v, v[1:] + v[:1]))
    T = ar * k * k
    return P(f"Торон цаасан дээр хашааны газрыг зуржээ. Газрын талбай ${T}$ м². Торны нэг нүдний тал бодит хэмжээгээр хэдэн метр вэ?", f"The plan of a yard is drawn on squared paper. The area of the yard is ${T}$ m². How many metres does the side of one square of the grid stand for?",
             u(k, "м", "m"), [(u(k * k, "м", "m"), "area-factor", ("Энэ нь нэг нүдний талбай. Талын уртыг олоорой.", "That is the area of one square. Find the length of its side.")),
                              (u(Q(k * k, 2), "м", "m"), "halved-not-rooted", ("Нэг нүдний талбайг хагаслажээ. Талыг өөрөөр нь үржүүлэхэд талбай гарна.", "The area of one square was halved. The side times itself gives the area.")),
                              (u(Q(T, per), "м", "m"), "perimeter-used", ("Талбайг периметрт хуваажээ. Дүрс доторх нүднүүдийг тоолоорой.", "The area was divided by the perimeter. Count the squares inside the shape."))],
             (f"Дүрс ${ar}$ нүдтэй. Нэг нүд ${T} \\div {ar} = {k*k}$ м². ${k} \\cdot {k} = {k*k}$ тул тал нь ${k}$ м.", f"The shape has ${ar}$ squares. One square is ${T} \\div {ar} = {k*k}$ m². As ${k} \\cdot {k} = {k*k}$, its side is ${k}$ m."),
             ("Нэг нүд хэдэн квадрат метр болохыг эхэлж олоорой.", "First find how many square metres one square is."), [f"Eq({ar}*{k}**2, {T})"],
             fig=plane(x=(0, 8), y=(0, 5), bare=True, regions=[v], paths=[v + v[:1]]))


@A.kind("compare", 2, [(8, 12, 600), (6, 15, 450), (7, 20, 600)])
def _(a, b, s):
    A_, B_ = Q(a * s, 100), Q(s, b)
    v = abs(A_ - B_)
    return P(f"$A$ машин $100$ км-т ${a}$ л түлш зарцуулна. $B$ машин $1$ л түлшээр ${b}$ км явна. ${s}$ км замд хоёр машины түлшний зарцуулалт хэдэн литрээр зөрөх вэ?", f"Car $A$ uses ${a}$ L of fuel per $100$ km. Car $B$ goes ${b}$ km on $1$ L. By how many litres does the fuel they use over ${s}$ km differ?",
             u(v, "л", "L"), [(u(abs(a - b), "л", "L"), "units-clash", ("Өөр нэгжтэй хоёр тоог шууд хасжээ.", "Two numbers with different units were subtracted.")),
                              (u(abs(Q(b * s, 100) - A_), "л", "L"), "rate-inverted", (f"$B$ машины ${b}$ нь литр биш, км/л.", f"The ${b}$ of car $B$ is not litres. It is km/L.")),
                              (u(A_, "л", "L"), "halfway", ("Энэ нь $A$ машины зарцуулах түлш.", "That is the fuel of car $A$.")), (u(B_, "л", "L"), "halfway", ("Энэ нь $B$ машины зарцуулах түлш.", "That is the fuel of car $B$."))],
             (f"$A$: ${s} \\cdot \\frac{{{a}}}{{100}} = {A_}$ л. $B$: ${s} \\div {b} = {B_}$ л. Зөрүү нь ${v}$ л.", f"$A$: ${s} \\cdot \\frac{{{a}}}{{100}} = {A_}$ L. $B$: ${s} \\div {b} = {B_}$ L. The difference is ${v}$ L."),
             ("Нэг нь л/км, нөгөө нь км/л. Тус бүрийн түлшийг литрээр олоорой.", "One rate is in L per km, the other in km per L. Find each amount of fuel in litres."), [f"Eq(Abs(Rational({a},100)*{s} - Rational({s},{b})), {v})"])


@A.kind("figure", 2, [(Q(3, 4), ("бензин", "petrol"), 12, True), (Q(7, 5), ("зөгийн бал", "honey"), 7, False), (Q(4, 5), ("спирт", "alcohol"), 12, False)])
def _(r, nm, M, fw):
    V = Q(M) if fw else M / r
    v = r * V if fw else V
    assert v.q == 1 and V <= 16 and max(V, r * V) <= 16
    q = (f"Нэг торх дүүрэн ус ${M}$ кг байдаг. Тэр торх дүүрэн {nm[0]} хэдэн кг байх вэ?", f"A barrel full of water holds ${M}$ kg of water. How many kilograms of {nm[1]} does the same barrel hold?") if fw else \
        (f"Нэг сав дүүрэн {nm[0]} ${M}$ кг байдаг. Тэр сав дүүрэн ус хэдэн кг байх вэ?", f"A can full of {nm[1]} holds ${M}$ kg of it. How many kilograms of water does the same can hold?")
    wrong = [(u(M, "кг", "kg"), "same-mass", ("Масс нь биш, эзэлхүүн нь ижил.", "It is the volume that stays the same, not the mass.")),
             (u(M / r if fw else M * r, "кг", "kg"), "graphs-swapped", ("Хоёр шулууныг сольж уншжээ.", "The two lines were read the wrong way round.")),
             (u(abs(M - v), "кг", "kg"), "difference", ("Энэ нь хоёр массын зөрүү.", "That is the difference of the two masses."))]
    return P(f"Зурагт $a$ шулуун усны, $b$ шулуун {nm[0]}ы массыг эзэлхүүнээс нь хамааруулан харуулна. ".replace("бензины", "бензиний").replace("балы", "балын").replace("спирты", "спиртийн") + q[0], f"Line $a$ shows the mass of water and line $b$ the mass of {nm[1]} for each volume. " + q[1],
             u(v, "кг", "kg"), wrong,
             (f"{'Ус' if fw else nm[0].capitalize()} ${M}$ кг байх эзэлхүүн нь ${V}$ л. Нөгөө шулуун дээр ${V}$ литрт ${v}$ кг харгалзана.", f"${M}$ kg of {'water' if fw else nm[1]} takes up ${V}$ L. On the other line ${V}$ L goes with ${v}$ kg."),
             ("Эхлээд нэг шулуун дээрээс савны эзэлхүүнийг уншаарай.", "First read the volume of the container from one of the lines."), [f"Eq({v}{'/' if fw else '*'}({S(r)}), {M})"],
             fig=tuple(plane(x=(0, 16), y=(0, 16), xStep=1, yStep=1, data=True, xLabel=("V, л", "V, L")[k], yLabel=("m, кг", "m, kg")[k], lines=[(1, 0, "a"), (r, 0, "b")]) for k in (0, 1)))


# ---------------------------------------------------------------- B
B = Part("B", 2, ("Нарийвчлал", "Precision"),
         ("Хэмжсэн тоо бүр тоймлосон тоо. Жинхэнэ утга түүний хоёр талд байж болно.", "Every measured number is a rounded number. The true value can lie on either side of it."),
         ("Хэмжилтийн жинхэнэ утга хаана байж болохыг олж, түүгээр шийдвэр гаргах.", "Find where the true value of a measurement can lie and decide with it."),
         ("Тоймлосон утгаас жинхэнэ утга нь тоймлолтын нэгжийн хагасаас ихээр зөрөхгүй.", "The true value is never further from the rounded one than half of the rounding unit."))


@B.kind("direct", 1, [("8.4", "0.1", "м", "m", 0), ("260", "10", "г", "g", 1), ("13.07", "0.01", "с", "s", 2)])
def _(v, st, um, ue, i):
    x, h = Q(v), Q(st) / 2
    c = [("Самбарын уртыг", "The length of a board", "L"), ("Алимны массыг", "The mass of an apple", "m"), ("Гүйгчийн хугацааг", "A runner's time", "t")][i]
    f = lambda a, b: f"${d(a)} \\le {c[2]} < {d(b)}$"
    return P(f"{c[0]} ${st}$ {um} хүртэл тоймлоход ${v}$ {um} гарав. Жинхэнэ утга ${c[2]}$ ямар байж болохыг $a \\le {c[2]} < b$ хэлбэрээр, нэгжгүй бичээрэй.", f"{c[1]}, rounded to the nearest ${st}$ {ue}, is ${v}$ {ue}. Write what the true value ${c[2]}$ can be in the form $a \\le {c[2]} < b$, without units.",
             f(x - h, x + h), [(f(x - 2 * h, x + 2 * h), "full-step", ("Тоймлолтын нэгжийг бүтнээр нь авчээ. Хагасыг нь авна.", "The whole rounding unit was used. Take half of it.")),
                               (f(x, x + 2 * h), "one-side", ("Тоймлохдоо дээш нь ч, доош нь ч тоймлодог.", "Rounding goes down as well as up.")),
                               (f(x, x + h), "one-side", ("Жинхэнэ утга тоймлосон утгаас бага ч байж болно.", "The true value can be less than the rounded one too."))],
             (f"Тоймлолтын нэгжийн хагас нь ${d(h)}$. ${d(x)} - {d(h)} = {d(x-h)}$, ${d(x)} + {d(h)} = {d(x+h)}$.", f"Half of the rounding unit is ${d(h)}$. ${d(x)} - {d(h)} = {d(x-h)}$ and ${d(x)} + {d(h)} = {d(x+h)}$."),
             ("Энэ тоо болж тоймлогдох хамгийн бага тоо хэд вэ?", "What is the smallest number that rounds to this one?"), [f"Eq(floor(({S(x-h)})/({S(2*h)}) + Rational(1,2))*({S(2*h)}), {S(x)})", f"Eq(({S(x+h)}) - ({S(x-h)}), {S(2*h)})"])


@B.kind("figure", 1, [("12.4", "5.5", "68", "70", "68.200"), ("6.25", "4.2", "26", "30", "26.3"), ("14.2", "0.65", "9.2", "9", "9.230")])
def _(a, b, r, one, more):
    x = Q(a) * Q(b)
    dg = lambda s: len(s.replace(".", "").lstrip("0"))
    k = min(dg(a), dg(b))
    assert k == 2 == dg(r) and abs(Q(r) - x) <= Q(1, 2) * (Q(1) if "." not in r else Q(1, 10))
    w_, h_ = float(Q(a)), float(Q(b))
    H = max(3.0 * h_ / w_ * 2, 1.0)
    return P("Тэгш өнцөгтийн талуудыг метрээр хэмжжээ. Талбайг олоод, хариуг итгэж болох цифр нь хамгийн цөөн хэмжилтийнхтэй адил тооны цифртэй болгож тоймлоорой.", "The sides of a rectangle were measured in metres. Find its area and round it to as many significant digits as the measurement that has the fewest.",
             u(r, "м²", "m²"), [(u(x, "м²", "m²"), "too-sharp", ("Үржвэрийн бүх цифрийг бичжээ. Хэмжилт нь ийм нарийн биш.", "All the digits of the product are kept. The measurements are not that sharp.")),
                                (u(one, "м²", "m²"), "too-coarse", ("Нэг л итгэж болох цифр үлдээжээ. Хамгийн цөөн цифртэй хэмжилтийг дахин тоолоорой.", "Only one significant digit is left. Count the digits of the least precise side again.")),
                                (u(2 * (Q(a) + Q(b)), "м²", "m²"), "perimeter", ("Энэ нь периметрийн тоо.", "That is the number of the perimeter."))],
             (f"${a} \\cdot {b} = {d(x)}$. ${b if dg(b) == k else a}$ хоёр итгэж болох цифртэй тул хариу ${r}$ м².", f"${a} \\cdot {b} = {d(x)}$. As ${b if dg(b) == k else a}$ has two significant digits, the answer is ${r}$ m²."),
             ("Тал бүрийн итгэж болох цифрийг тоолоорой. Эхний тэгүүдийг тоолохгүй.", "Count the significant digits of each side. Zeros at the front do not count."), [f"Eq({S(x)}, {S(a)}*{S(b)})", f"Abs({S(x)} - {S(r)}) <= {S(Q(1, 2) if '.' not in r else Q(1, 20))}"],
             fig=geo_fig(rect("r", 0, 0, 6, H), sides("r", b=a, r=b), height=140))


@B.kind("multi-step", 2, [(1000, 3, 30), (400, 3, 45), (500, 3, 24)])
def _(T, k, N):
    one = Q(T, k)
    r = int(sp.floor(one + Q(1, 2)))
    e = abs(one - r)
    v = e * N
    assert v.q == 1 and N % k == 0
    return P(f"Гүйлтийн замын ${k}$ тойрог яг ${T}$ м. Дасгалжуулагч нэг тойргийг бүхэл метр болгож тоймлоод, түүгээрээ ${N}$ тойргийн уртыг бодов. Түүний хариу жинхэнэ уртаас хэдэн метрээр зөрөх вэ?", f"On a running track ${k}$ laps are exactly ${T}$ m. A coach rounded one lap to a whole number of metres and used it to work out the length of ${N}$ laps. By how many metres does his result differ from the true length?",
             u(v, "м", "m"), [(u(e, "м", "m"), "one-lap", ("Энэ нь нэг тойрогт гарах алдаа. Алдаа тойрог бүрд давтагдана.", "That is the error in one lap. It comes again in every lap.")),
                              (u(e * k, "м", "m"), "three-laps", (f"Энэ нь ${k}$ тойрогт гарах алдаа.", f"That is the error in ${k}$ laps.")), (u(0, "м", "m"), "no-error", ("Нэг тойргийн урт бүхэл метр биш тул тоймлоход алдаа гарна.", "One lap is not a whole number of metres, so rounding leaves an error."))],
             (f"Нэг тойрог $\\frac{{{T}}}{{{k}}} = {T // k}\\frac{{{T % k}}}{{{k}}}$ м, тоймлоход ${r}$ м. Алдаа ${rat(e)} \\cdot {N} = {v}$ м.", f"One lap is $\\frac{{{T}}}{{{k}}} = {T // k}\\frac{{{T % k}}}{{{k}}}$ m, rounded ${r}$ m. The error is ${rat(e)} \\cdot {N} = {v}$ m."),
             ("Нэг тойрогт хэр алдаж байгааг бутархайгаар олоорой.", "Find the error in one lap as a fraction."), [f"Eq(Abs({r}*{N} - {T*N//k}), {v})"])


@B.kind("figure", 2, [(4, 25), (6, 18), (8, 31)])
def _(k, L):
    v = k * L + Q(k, 2)
    assert v.q == 1 and k * (L + Q(49, 100)) > v - 1
    pts, ob = {}, []
    for i in range(k):
        pts |= rect(f"b{i}_", i, 0, i + 1, 0.9)
        ob += sides(f"b{i}_", b=L if i == 0 else None)
    pts |= {"p": (-0.25, 0), "q": (k + 0.25, 0)}
    ob.append(seg("p", "q"))
    return P(f"Ижил ${k}$ хайрцгийг тавиур дээр завсаргүй эгнүүлнэ. Нэг хайрцгийн өргөнийг бүхэл см хүртэл тоймлоход ${L}$ см гарчээ. Хайрцгууд заавал багтахын тулд тавиур хамгийн багадаа хэдэн см урт байх вэ? Бүхэл тоогоор хариулаарай.", f"${k}$ equal boxes stand side by side on a shelf. The width of one box, rounded to a whole centimetre, is ${L}$ cm. What is the least length of the shelf, in whole centimetres, for which the boxes are sure to fit?",
             u(v, "см", "cm"), [(u(k * L, "см", "cm"), "rounded-as-exact", ("Тоймлосон өргөнийг яг өргөн гэж үзжээ. Хайрцаг арай өргөн байж болно.", "The rounded width was taken as exact. A box can be a little wider.")),
                                (u(k * L + k, "см", "cm"), "full-step", (f"Хайрцаг бүр ${L + 1}$ см-ийн өргөнтэй байж чадахгүй. Тэгвэл ${L + 1}$ гэж тоймлогдоно.", f"A box cannot be ${L + 1}$ cm wide. It would be rounded to ${L + 1}$.")),
                                (u(k * L + 1, "см", "cm"), "one-box", ("Илүү гарах хэмжээ хайрцаг бүрд давтагдана.", "The extra width comes again with every box."))],
             (f"Нэг хайрцаг ${dec(L + Q(1, 2))}$ см-ээс нарийн, гэхдээ маш ойрхон байж болно. ${k} \\cdot {dec(L + Q(1, 2))} = {v}$ см. ${v - 1}$ см хүрэхгүй байж магадгүй.", f"A box is narrower than ${dec(L + Q(1, 2))}$ cm but can be very close to it. ${k} \\cdot {dec(L + Q(1, 2))} = {v}$ cm. ${v - 1}$ cm may not be enough."),
             ("Нэг хайрцаг хамгийн ихдээ хэр өргөн байж болох вэ?", "How wide can one box be at most?"), [f"Eq({k}*({L} + Rational(1,2)), {v})", f"{k}*({L} + Rational(49,100)) > {v - 1}"], fig=geo_fig(pts, ob, height=110))


@B.kind("figure", 3, [(15, 5, 12, 2), (40, 10, 35, 5), (20, 5, 22, 2)])
def _(m1, s1, m2, s2):
    i1, i2 = (m1 - Q(s1, 2), m1 + Q(s1, 2)), (m2 - Q(s2, 2), m2 + Q(s2, 2))
    lo, hi = max(i1[0], i2[0]), min(i1[1], i2[1])
    assert lo < hi and (lo, hi) not in (i1, i2)
    f = lambda a, b: f"${d(a)} \\le m < {d(b)}$"
    T = lambda h: table([h[0], h[1], h[2]], [["$A$", f"${s1}$ г".replace("г", h[3]), f"${m1}$ г".replace("г", h[3])], ["$B$", f"${s2}$ г".replace("г", h[3]), f"${m2}$ г".replace("г", h[3])]])
    return P(f"Нэг чулууг хоёр жинд жинлэв.{T(('Жин', 'Тоймлох нэгж', 'Заалт', 'г'))}Чулууны жинхэнэ масс $m$ (г) ямар байж болохыг $a \\le m < b$ хэлбэрээр бичээрэй.", f"One stone was weighed on two scales.{T(('Scale', 'Rounds to', 'Reading', 'g'))}Write what the true mass $m$ of the stone (g) can be in the form $a \\le m < b$.",
             f(lo, hi), [(f(*i1), "one-scale", ("Зөвхөн $A$ жинг тооцжээ.", "Only scale $A$ was used.")), (f(*i2), "one-scale", ("Зөвхөн $B$ жинг тооцжээ.", "Only scale $B$ was used.")),
                         (f(min(i1[0], i2[0]), max(i1[1], i2[1])), "union", ("Хоёр завсрыг нэгтгэжээ. Хоёр жингийн заалт хоёулаа биелэх ёстой.", "The two intervals were joined. Both readings must hold at once."))],
             (f"$A$: {f(*i1)}. $B$: {f(*i2)}. Хоёуланд нь багтах хэсэг нь {f(lo, hi)}.", f"$A$: {f(*i1)}. $B$: {f(*i2)}. The part that lies in both is {f(lo, hi)}."),
             ("Жин тус бүрийн хувьд завсрыг бичээд, тоон шулуун дээр зураарай.", "Write the interval for each scale and draw both on a number line."), [f"Eq(Max({S(i1[0])}, {S(i2[0])}), {S(lo)})", f"Eq(Min({S(i1[1])}, {S(i2[1])}), {S(hi)})"])


@B.kind("modelling", 3, [("0.2", "0.01"), ("0.3", "0.02"), ("0.4", "0.05")])
def _(e, t):
    v = Q(e) / Q(t)
    assert v.q == 1
    return P(f"Дүүжин нэг бүтэн савлах хугацааг олохын тулд $n$ удаагийн савлалтыг нийтэд нь хэмжээд $n$-д хуваана. Нийт хугацааны хэмжилт хамгийн ихдээ ${e}$ с-ээр алддаг. Нэг савлалтын хугацааны алдаа ${t}$ с-ээс хэтрэхгүй байх хамгийн бага $n$-ийг олоорой.", f"To find the time of one full swing of a pendulum, $n$ swings are timed together and the total is divided by $n$. The total time is wrong by at most ${e}$ s. Find the least $n$ for which the error in the time of one swing is not more than ${t}$ s.",
             n(v), [(n(v - 1), "border", (f"$n = {v - 1}$ үед алдаа ${t}$ с-ээс хэтэрнэ. Хуваагаад шалгаарай.", f"With $n = {v - 1}$ the error is more than ${t}$ s. Divide and check.")), (n(10 * v), "decimal-place", ("Аравтын таслалын байр буруу байна.", "The decimal point is in the wrong place.")), (n(v + 1), "border", (f"Алдаа яг ${t}$ с байж болно. Арай бага $n$ хүрнэ.", f"The error may be exactly ${t}$ s. A smaller $n$ is enough."))],
             (f"Алдаа ч бас $n$-д хуваагдана: $\\frac{{{e}}}{{n}} \\le {t}$. Эндээс $n \\ge \\frac{{{e}}}{{{t}}} = {v}$.", f"The error is divided by $n$ as well: $\\frac{{{e}}}{{n}} \\le {t}$. So $n \\ge \\frac{{{e}}}{{{t}}} = {v}$."),
             ("Нийт хугацааг $n$-д хуваахад алдаа нь яах вэ?", "What happens to the error when the total is divided by $n$?"), [f"Eq({S(e)}/{v}, {S(t)})", f"{S(e)}/{v - 1} > {S(t)}"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Дасгал: бүтцийг унших", "Drill: reading the structure"),
         ("Урт тооцоо хийхгүй. Илэрхийллийн хэсэг бүр ямар үүрэгтэйг хараарай.", "No long calculation. Look at the job each part of the expression does."),
         ("Гишүүн, үржигдэхүүн, коэффициентийг уншиж, илэрхийллийн утга хэрхэн өөрчлөгдөхийг хэлэх.", "Read terms, factors and coefficients and tell how the value of an expression changes."),
         ("$+$, $-$ тэмдгээр гишүүдэд хуваана. Хаалтыг нэг зүйл гэж уншина.", "Split into terms at the $+$ and $-$ signs. Read a bracket as one thing."))


ORD = {"s": "k^2", "k": "k", "r": "\\frac{1}{k}"}
ORDER = [("0 < k < 1", Q(1, 2), "skr", ("$k$-г $1$-ээс бага эерэг тоогоор үржүүлэхэд багасна: $k^2 < k$. $1$-ийг $1$-ээс бага эерэг тоонд хуваахад $1$-ээс их гарна: $\\frac{1}{k} > 1 > k$.", "Multiplying $k$ by a positive number less than $1$ makes it smaller: $k^2 < k$. Dividing $1$ by a positive number less than $1$ gives more than $1$: $\\frac{1}{k} > 1 > k$."),
          [("rks", ("Энэ нь $k > 1$ үеийн дараалал.", "That is the order for $k > 1$.")), ("ksr", ("Квадрат үргэлж ихэсдэггүй. $\\frac{1}{2}$-ийн квадратыг бодоорой.", "Squaring does not always make a number greater. Work out the square of $\\frac{1}{2}$.")), ("srk", ("$1$-ийг $1$-ээс бага эерэг тоонд хуваахад $1$-ээс их гарна.", "Dividing $1$ by a positive number less than $1$ gives more than $1$."))]),
         ("-1 < k < 0", Q(-1, 2), "rks", ("$k^2$ эерэг, нөгөө хоёр нь сөрөг. $k$ нь $-1$ ба $0$-ийн хооронд байгаа тул $\\frac{1}{k} < -1 < k$.", "$k^2$ is positive and the other two are negative. As $k$ lies between $-1$ and $0$, $\\frac{1}{k} < -1 < k$."),
          [("skr", ("Энэ нь $0 < k < 1$ үеийн дараалал. Энд $k$ сөрөг.", "That is the order for $0 < k < 1$. Here $k$ is negative.")), ("krs", ("Энэ нь $k < -1$ үеийн дараалал.", "That is the order for $k < -1$.")), ("rsk", ("Сөрөг тооны квадрат эерэг, $k$ нь сөрөг.", "The square of a negative number is positive, and $k$ is negative."))]),
         ("k < -1", Q(-2), "krs", ("$k^2$ эерэг, нөгөө хоёр нь сөрөг. $k < -1$ тул $\\frac{1}{k}$ нь $-1$ ба $0$-ийн хооронд байна: $k < -1 < \\frac{1}{k}$.", "$k^2$ is positive and the other two are negative. As $k < -1$, $\\frac{1}{k}$ lies between $-1$ and $0$: $k < -1 < \\frac{1}{k}$."),
          [("rks", ("Энэ нь $-1 < k < 0$ үеийн дараалал. $k = -2$ гэж авч шалгаарай.", "That is the order for $-1 < k < 0$. Test it with $k = -2$.")), ("skr", ("Сөрөг тооны квадрат эерэг тул хамгийн бага нь болохгүй.", "The square of a negative number is positive, so it cannot be the least.")), ("ksr", ("$\\frac{1}{k}$ сөрөг, $k^2$ эерэг.", "$\\frac{1}{k}$ is negative and $k^2$ is positive."))])]


@C.kind("conceptual", 1, [0, 1, 2])
def _(i):
    cond, k, o, why, wr = ORDER[i]
    chain = lambda z: "$" + " < ".join(ORD[q] for q in z) + "$"
    val = lambda q, z=k: {"s": z * z, "k": z, "r": 1 / z}[q]
    lo, hi = [(Q(0), Q(1)), (Q(-1), Q(0)), (Q(-9), Q(-1))][i]
    for j in range(1, 40):
        z = lo + (hi - lo) * Q(j, 40)
        assert val(o[0], z) < val(o[1], z) < val(o[2], z)
    return P(f"${cond}$ байг. $k$, $k^2$, $\\frac{{1}}{{k}}$ гурвыг бага тооноос нь эхлэн $<$ тэмдгээр холбож бичээрэй.", f"Let ${cond}$. Write $k$, $k^2$ and $\\frac{{1}}{{k}}$ in order from the least, joined by the sign $<$.",
             chain(o), [(chain(w), "order", y) for w, y in wr], why,
             ("Нөхцөлд тохирох нэг тоог $k$-ийн оронд тавьж үзээрэй.", "Put one number that fits the condition in place of $k$."), [f"{S(val(o[0]))} < {S(val(o[1]))}", f"{S(val(o[1]))} < {S(val(o[2]))}"])


GROW = [
    ("\\frac{a(b + 3)}{c - d}", "a*(b+3)/(c-d)", dict(a=2, b=3, c=9, d=4), "c > d", "abd", [("ab", ("$d$ ихсэхэд хуваарь багасна. Тэгвэл бутархай яах вэ?", "When $d$ grows, the denominator gets smaller. What does the fraction do then?")), ("abc", ("$c$ ихсэхэд хуваарь ихсэж, бутархай багасна.", "When $c$ grows, the denominator grows and the fraction gets smaller.")), ("abcd", ("$c$ ихсэхэд хуваарь ихсэж, бутархай багасна.", "When $c$ grows, the denominator grows and the fraction gets smaller."))],
     ("$a$, $b$ хүртвэрийг ихэсгэнэ. $d$ хуваарийг багасгаж, бутархайг ихэсгэнэ.", "$a$ and $b$ make the numerator greater. $d$ makes the denominator smaller, so the fraction grows.")),
    ("a - \\frac{b}{c + d}", "a - b/(c+d)", dict(a=9, b=6, c=2, d=1), None, "acd", [("a", ("Хасаж буй бутархай багасвал ялгавар ихэснэ.", "When the fraction that is taken away gets smaller, the difference grows.")), ("ab", ("$b$ ихсэхэд хасаж буй бутархай ихэснэ.", "When $b$ grows, the fraction that is taken away grows.")), ("cd", ("$a$ ихсэхэд юу болохыг бас шалгаарай.", "Check what happens when $a$ grows, too."))],
     ("$c$ эсвэл $d$ ихсэхэд бутархай багасаж, бага тоо хасагдана. $a$ шууд ихэсгэнэ.", "When $c$ or $d$ grows, the fraction gets smaller, so less is taken away. $a$ raises the value directly.")),
    ("a\\left(5 - \\frac{b}{c}\\right)", "a*(5-b/c)", dict(a=3, b=4, c=2), "b < c", "ac", [("ab", ("$b$ ихсэхэд хаалт доторх тоо багасна.", "When $b$ grows, the number in the bracket gets smaller.")), ("a", ("$c$ ихсэхэд $\\frac{b}{c}$ яах вэ?", "What does $\\frac{b}{c}$ do when $c$ grows?")), ("bc", ("$b$ ихсэхэд хаалт доторх тоо багасна.", "When $b$ grows, the number in the bracket gets smaller."))],
     ("$c$ ихсэхэд $\\frac{b}{c}$ багасаж, хаалт ихэснэ. Хаалт эерэг тул $a$ ч утгыг ихэсгэнэ.", "When $c$ grows, $\\frac{b}{c}$ gets smaller and the bracket grows. The bracket is positive, so $a$ raises the value too.")),
]


@C.kind("conceptual", 2, [0, 1, 2])
def _(i):
    tex, e, at, cond, good, wr, why = GROW[i]
    at = dict(at, b=1) if i == 2 else at
    ex, ck = sp.sympify(e), []
    for k in at:
        up = {**at, k: at[k] + Q(1, 2)}
        assert (ex.subs(up) > ex.subs(at)) == (k in good), (e, k)
        ck.append(f"{S(ex.subs(up))} {'>' if k in good else '<'} {S(ex.subs(at))}")
    c = f", ${cond}$" if cond else ""
    return P(f"${tex}$ илэрхийлэлд бүх үсэг эерэг тоо{c}. Зөвхөн нэг үсгийн утгыг бага зэрэг ихэсгэхэд илэрхийллийн утга ихэсдэг бүх үсгийг бичээрэй.", f"In the expression ${tex}$ all the letters are positive numbers{c}. Only one letter is made a little greater. Write all the letters for which the value of the expression grows.",
             L2(good), [(L2(w), "structure-misread", y) for w, y in wr], why, ("Үсэг бүр хүртвэрт, хуваарьт, эсвэл хасагдах хэсэгт байгаа эсэхийг хараарай.", "See whether each letter stands in a numerator, in a denominator or in a part that is subtracted."), ck)


@C.kind("conceptual", 2, [(60, 1, 3, 5, "(x - 3)^2 + 5"), (56, 1, -2, 7, "(x + 2)^2 + 7"), (90, 2, 4, 6, "6 + (2x - 8)^2")])
def _(t, k, r, c, D):
    v = Q(t, c)
    z = Q(t, (k * r) ** 2 + c)
    tex = f"\\frac{{{t}}}{{{D}}}"
    return P(f"${tex}$ илэрхийллийн хамгийн их утгыг $M$ гэе. $x$ ямар тоо байхад энэ утга гарах вэ? $(x,\\ M)$ хосыг бичээрэй.", f"Let $M$ be the greatest value of ${tex}$. For what $x$ is it reached? Write the pair $(x,\\ M)$.",
             f"$({r},\\ {rat(v)})$", [(f"$({-r},\\ {rat(v)})$", "sign", ("Энэ $x$-д квадрат нь тэг болохгүй. Орлуулж шалгаарай.", "The square is not zero at that $x$. Put it in and check.")), (f"$(0,\\ {rat(z)})$", "zero-taken", ("$x = 0$ үед квадрат нь тэг биш.", "At $x = 0$ the square is not zero.")), (f"$({r},\\ {t})$", "constant-dropped", ("Квадрат нь тэг болоход хуваарьт тогтмол тоо үлдэнэ.", "When the square is zero, the constant is still in the denominator."))],
             (f"Квадрат сөрөг болохгүй тул хуваарийн хамгийн бага утга ${c}$. Энэ нь $x = {r}$ үед гарна. ${t} \\div {c} = {rat(v)}$.", f"A square is never negative, so the least value of the denominator is ${c}$, at $x = {r}$. ${t} \\div {c} = {rat(v)}$."),
             ("Хуваарь хамгийн бага үед бутархай хамгийн их.", "The fraction is greatest when its denominator is least."), [f"Eq(({t})/(({k}*x - {k*r})**2 + {c}), {S(v)}).subs(x, {r})", *[f"Rational({t}, {(k*(r+j) - k*r)**2 + c}) < {S(v)}" for j in (-1, 1)]])


def _notch(i, ls):
    a, b, c, e = ls
    if i == 0:  # the corner is missing
        v = [(0, 0), (6, 0), (6, 2.2), (3.8, 2.2), (3.8, 4), (0, 4)]
        lab = [a, None, c, e, None, b]
        return geo_fig({f"p{j}": p for j, p in enumerate(v)}, [seg(f"p{j}", f"p{(j + 1) % 6}", l) for j, l in enumerate(lab)], height=170)
    if i == 1:  # a window
        return geo_fig({**rect("r", 0, 0, 6, 4), **rect("w", 2.2, 1.3, 4.4, 2.7), "t1": (3.3, 1.6), "t2": (4.05, 2)}, [polygon(*[f"r{j}" for j in range(4)], fill=True), polygon(*[f"w{j}" for j in range(4)], fill="paper"), *sides("r", b=a, l=b), *sides("w"), note("t1", c), note("t2", e)], height=170)
    v = [(0, 0), (6, 0), (6, 4), (0, 4), (0, 2.9), (2.3, 2.9), (2.3, 1.3), (0, 1.3)]
    lab = [a, b, None, None, None, None, c, None]
    pts = {f"p{j}": p for j, p in enumerate(v)}
    pts["t"] = (2.0, 2.1)
    lab[5], lab[6] = None, c
    return geo_fig(pts, [*[seg(f"p{j}", f"p{(j + 1) % 8}", l) for j, l in enumerate(lab)], note("t", e)], height=170)


@C.kind("figure", 2, [(0, "abcd"), (1, "mnpq"), (2, "xyuv")])
def _(i, ls):
    a, b, c, e = ls
    where = [("булангаас нь", "from a corner of"), ("дундаас нь", "from the middle of"), ("зүүн талаас нь", "from the left side of")][i]
    return P(f"Тэгш өнцөгт хуудасны {where[0]} тэгш өнцөгт хэсэг хайчилж авчээ. Үлдсэн дүрсийн талбайг хоёр үржвэрийн ялгавар болгож бичээрэй.", f"A rectangular piece was cut {where[1]} a rectangular sheet. Write the area of what is left as the difference of two products.",
             m(f"{a}{b} - {c}{e}"), [(m(f"{a}{b} + {c}{e}"), "added", ("Хайчилж авсан хэсгийг нэмжээ.", "The piece that was cut out was added.")), (m(f"({a} - {c})({b} - {e})"), "both-shortened", ("Энэ нь хоёр талыг нь бүтнээр нь богиносгосон тэгш өнцөгтийн талбай.", "That is the area of a rectangle with both sides shortened all along.")), (m(f"{a}{b} - {c} - {e}"), "length-from-area", ("Талбайгаас урт хасаж болохгүй. Нэгж нь өөр.", "A length cannot be taken from an area. The units differ."))],
             (f"Бүтэн хуудас ${a}{b}$, авсан хэсэг ${c}{e}$. Үлдсэн нь ${a}{b} - {c}{e}$.", f"The whole sheet is ${a}{b}$ and the piece is ${c}{e}$. What is left is ${a}{b} - {c}{e}$."),
             ("Эхлээд хайчлахаас өмнөх бүтэн тэгш өнцөгтийг төсөөлөөрэй.", "First picture the whole rectangle before the cut."), [f"Eq(expand(({a}-{c})*{b} + {c}*({b}-{e}) - ({a}*{b} - {c}*{e})), 0)"], fig=_notch(i, ls))


@C.kind("conceptual", 2, [(24, 60), (30, 45), (28, 42)])
def _(a, b):
    g = math.gcd(a, b)
    assert math.gcd(a + b, 2 * a + b) == g
    p = min(q for q in (2, 3, 5, 7) if g % q == 0)
    return P(f"Хайрцаг бүрд ${a}$ чихэр байдаг. $n$ хайрцаг, дээр нь задгай ${b}$ чихэр байна. $n$ ямар ч натурал тоо байсан чихрийг үлдэгдэлгүй тэнцүү хувааж болох хамгийн олон хүүхдийн тоог олоорой.", f"There are ${a}$ sweets in every box. There are $n$ boxes and ${b}$ loose sweets. Find the greatest number of children who can share all the sweets equally, with none left, whatever natural number $n$ is.",
             n(g), [(n(g // p), "not-greatest", ("Ийм тоо байж болно, гэхдээ хамгийн их нь биш.", "That number works, but it is not the greatest one.")), (n(a), "one-term", (f"Задгай ${b}$ чихэр {W(a, 'dat')} хуваагдахгүй.", f"The ${b}$ loose sweets cannot be divided by ${a}$.")), (n(a + b), "one-case", ("Энэ $n = 1$ үед тохирно, харин $n = 2$ үед тохирохгүй.", "That fits $n = 1$ but not $n = 2$."))],
             (f"${a}n + {b} = {g}({lin(a // g, b // g, 'n')})$. ${a}$ ба ${b}$ хоёрын хамгийн их ерөнхий хуваагч ${g}$. $n = 1$, $n = 2$ үед ${a + b}$, ${2*a + b}$ чихэр байх бөгөөд энэ хоёрын хамгийн их ерөнхий хуваагч мөн ${g}$.", f"${a}n + {b} = {g}({lin(a // g, b // g, 'n')})$. The greatest common divisor of ${a}$ and ${b}$ is ${g}$. For $n = 1$ and $n = 2$ there are ${a + b}$ and ${2*a + b}$ sweets, and their greatest common divisor is ${g}$ too."),
             (f"${a}n + {b}$ илэрхийллийг үржвэр болгож бичээрэй.", f"Write ${a}n + {b}$ as a product."), [f"Eq(gcd({a + b}, {2*a + b}), {g})", f"Eq(expand({g}*({a//g}*n + {b//g}) - ({a}*n + {b})), 0)"])


@C.kind("figure", 1, [(3, "x", 2, 5), (4, "y", 3, 2), (5, "a", 1, 4)])
def _(k, x, p, q):
    wx, un = 2.2, 0.55
    pts, ob, t = {}, [], 0
    for i in range(k):
        for j, (w_, l) in enumerate(((wx, x), (p * un, p))):
            pts |= rect(f"c{i}{j}", t, 0, t + w_, 1)
            ob += [seg(f"c{i}{j}{s}", f"c{i}{j}{(s + 1) % 4}", l if s == 0 else None) for s in range(4)]
            t += w_
    pts |= rect("e", t, 0, t + q * un, 1)
    ob += sides("e", b=q)
    f = lambda a, b, c, z: m(f"{a}({x} + {b}) + {z}")
    return P(f"Туузны нийт уртыг $\\square(\\square + \\square) + \\square$ хэлбэрээр, давтагдаж буй хэсгийг хаалтад хийж бичээрэй.", f"Write the whole length of the strip in the form $\\square(\\square + \\square) + \\square$, with the part that repeats in the bracket.",
             f(k, p, None, q), [(m(f"{k}{x} + {p} + {q}"), "group-not-seen", (f"${p}$ гэсэн хэсэг ганц биш, ${k}$ удаа байна.", f"The part ${p}$ is there ${k}$ times, not once.")), (f(k, q, None, p), "swapped", (f"${q}$ гэсэн хэсэг давтагдахгүй.", f"The part ${q}$ does not repeat.")), (m(f"{k}({x} + {p + q})"), "group-too-big", (f"${q}$ гэсэн хэсэг ганц удаа байгаа тул хаалтын гадна үлдэнэ.", f"The part ${q}$ is there only once, so it stays outside the bracket."))],
             (f"${x}$ ба ${p}$ хос ${k}$ удаа давтагдаж, төгсгөлд нь ${q}$ байна: ${k}({x} + {p}) + {q}$.", f"The pair ${x}$, ${p}$ comes ${k}$ times and ${q}$ stands at the end: ${k}({x} + {p}) + {q}$."),
             ("Зүүн захаас эхлээд ямар хос давтагдаж байгааг хараарай.", "Start from the left and see which pair repeats."), [f"Eq(expand({'+'.join([f'{x}+{p}'] * k)}+{q} - ({k}*({x}+{p})+{q})), 0)"], fig=geo_fig(pts, ob, height=100))


@C.kind("conceptual", 2, [(600000, 15000), (480000, 12000), (900000, 25000)])
def _(f, c):
    tex = f"\\frac{{{big(f)} + {big(c)}n}}{{n}}"
    return P(f"$n$ хүн аялалд явбал нэг хүн ${tex}$ төгрөг төлнө. $n$ хэчнээн их болсон ч нэг хүний төлбөр аль тооноос үргэлж их хэвээр байх вэ? Ийм тооны хамгийн ихийг бичээрэй.", f"When $n$ people go on a trip, each pays ${tex}$ tugriks. However great $n$ is, the payment always stays above some number. Write the greatest such number.",
             n(c).replace(str(c), big(c)), [(m(big(f)), "wrong-part", ("Энэ хэсэг олон хүнд хуваагдаж, нэг хүнд ногдох нь багасна.", "That part is shared by many people, so each one's share gets smaller.")), (m(big(f + c)), "one-case", ("Энэ нь ганц хүн явахад төлөх мөнгө.", "That is the payment when only one person goes.")), (m("0"), "part-missed", ("Нэг гишүүн $n$-ээс хамаарахгүй.", "One of the terms does not depend on $n$."))],
             (f"${tex} = \\frac{{{big(f)}}}{{n}} + {big(c)}$. Эхний гишүүн үргэлж эерэг бөгөөд тэг рүү хүссэн хэмжээгээрээ ойртоно.", f"${tex} = \\frac{{{big(f)}}}{{n}} + {big(c)}$. The first term is always positive and comes as close to zero as you like."),
             ("Бутархайг хоёр гишүүн болгож салгаарай.", "Split the fraction into two terms."), [f"Eq(simplify(({f} + {c}*n)/n - {f}/n - {c}), 0)", f"({f} + {c}*10**9)/10**9 > {c}", f"({f} + {c}*10**9)/10**9 < {c} + 1"])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Зургаас тэгшитгэл зохиох", "Equations from drawings"),
         ("Зурагт юу юутай тэнцүү байгааг олоод, тэгшитгэл зохиож бодоорой.", "Find what is equal to what in the drawing, then write an equation and solve it."),
         ("Урт, талбай, эзэлхүүн, өнцгийн тэнцүү чанараас тэгшитгэл гаргах.", "Get an equation from equal lengths, areas, volumes or angles."),
         ("Үл мэдэгдэх хэмжээг үсгээр тэмдэглээд, нэг хэмжигдэхүүнийг хоёр янзаар илэрхийлнэ.", "Name the unknown measure with a letter, then write one quantity in two ways."))


@D.kind("figure", 1, [(30, 4), (46, 8), (52, 6)])
def _(L, e):
    v = Q(L - e, 2)
    a, b = float(v), float(v + e)
    k = 6 / b
    pts = {"a1": (0.25, 0.5), "a2": (a * k, 0.5), "b1": (0.25, 0), "b2": (6, 0), "c": (0.25, 0.25), "d1": (a * k, 0.12), "d2": (a * k, -0.12), "t": ((a * k + 6) / 2, 0.3)}
    return P(f"${L}$ см урт туузыг нэг удаа нугалав. Зурагт хажуу талаас нь харуулжээ. Дээд үе доод үеэс ${e}$ см богино. Дээд үе хэдэн см урт вэ?", f"A strip ${L}$ cm long was folded once. The figure shows it from the side. The upper layer is ${e}$ cm shorter than the lower one. How long is the upper layer, in centimetres?",
             u(v, "см", "cm"), [(u(v + e, "см", "cm"), "other-part", ("Энэ нь доод үеийн урт.", "That is the length of the lower layer.")), (u(Q(L, 2), "см", "cm"), "parts-equal", ("Хоёр үеийг тэнцүү гэж үзжээ.", "The two layers were taken as equal.")), (u(Q(L, 2) - e, "см", "cm"), "difference-doubled", (f"Тэгвэл үеүдийн зөрүү ${2*e}$ см болно.", f"Then the layers would differ by ${2*e}$ cm."))],
             (f"$x + (x + {e}) = {L}$, $2x = {L - e}$, $x = {v}$.",) * 2, ("Дээд үеийг $x$ гэвэл доод үе хэд вэ? Нийлбэр нь туузны урт.", "If the upper layer is $x$, what is the lower one? Together they make the strip."), [f"Eq({v} + ({v} + {e}), {L})"],
             fig=geo_fig(pts, [seg("a1", "a2"), seg("b1", "b2"), arc("c", 0.25, 90, 270), seg("d1", "d2", dashed=True), note("t", e)], height=100))


@D.kind("figure", 2, [(6, 9, Q(2), 6), (4, 11, Q(4), 6), (8, 12, Q(3, 2), 5)])
def _(a, b, k, py):
    v = (a + 2 * b - k * a) / (k + 1)
    miss = (2 * b - k * a) / (k + 1)
    assert 0 < v < b and v.q == 1 and b + a + b - v == k * (a + v)
    ks = d(k)
    c = 4 / b
    pts = {"A": (0, 0), "B": (a * c, 0), "C": (a * c, 4), "D": (0, 4), "P": (a * c, py * c), "m": (a * c + 0.32, py * c / 2)}
    return P(f"$ABCD$ тэгш өнцөгтийн $A$ оройгоос шоргоолж, цох хоёр хүрээг дагуулан эсрэг чиглэлд хөдлөв. Шоргоолж $B$ оройгоор, цох $D$, $C$ оройгоор дамжиж, $P$ цэгт уулзав. Цохын туулсан зам шоргоолжныхоос ${ks}$ дахин урт. $x$-ийг олоорой. Хэмжээсийг см-ээр өгөв. Зураг масштабгүй.", f"An ant and a beetle left the corner $A$ of the rectangle $ABCD$ and crawled along its edge in opposite directions. The ant went by $B$ and the beetle by $D$ and $C$, and they met at $P$. The beetle's path was ${ks}$ times as long as the ant's. Find $x$. The lengths are in centimetres. Not to scale.",
             n(v), [(n(a + v), "halfway", ("Энэ нь шоргоолжны бүх зам. $AB$ талыг хасаарай.", "That is the whole path of the ant. Take away the side $AB$.")), (n(b - v), "other-part", ("Энэ нь $PC$ хэрчмийн урт.", "That is the length of $PC$.")), (n(miss), "side-missed", ("Цохын замд $DC$ талыг оруулаагүй байна.", "The side $DC$ is left out of the beetle's path."))],
             (f"Шоргоолжны зам ${a} + x$, цохын зам ${b} + {a} + ({b} - x) = {a + 2*b} - x$. ${a + 2*b} - x = {ks}({a} + x)$, $x = {v}$.", f"The ant's path is ${a} + x$, the beetle's ${b} + {a} + ({b} - x) = {a + 2*b} - x$. ${a + 2*b} - x = {ks}({a} + x)$, so $x = {v}$."),
             ("Хоёр замыг хэсэг хэсгээр нь $x$-ээр илэрхийлээрэй. $PC$ хэд вэ?", "Write both paths in terms of $x$, piece by piece. How long is $PC$?"), [f"Eq({b} + {a} + ({b} - {v}), {S(k)}*({a} + {v}))"],
             fig=geo_fig(pts, [seg("A", "B", a), seg("B", "C"), seg("C", "D"), seg("D", "A", b), note("m", "x")], show="ABCDP", height=210))


@D.kind("figure", 2, [(36, 60), (28, 44), (50, 90)])
def _(p, o):
    v = Q(o - p, 8)
    a, b, w = 5.2, 3.2, 0.8
    pts = {**rect("o", -w, -w, a + w, b + w), **rect("i", 0, 0, a, b), "p": (-w, b / 2), "q": (0, b / 2), "t": (-w / 2, b / 2 + 0.3)}
    return P(f"Тэгш өнцөгт цэцэрлэгийг бүх талаар нь ижил $x$ м өргөн зам тойрчээ. Замын дотор захын периметр ${p}$ м, гадна захын периметр ${o}$ м. $x$-ийг олоорой.", f"A path of the same width $x$ m runs all round a rectangular garden. The inner edge of the path has a perimeter of ${p}$ m, the outer edge ${o}$ m. Find $x$.",
             n(v), [(n(2 * v), "one-end", ("Тал бүр хоёр үзүүртээ уртасна, нэг биш.", "Each side gets longer at both ends, not at one.")), (n(4 * v), "one-side", ("Дөрвөн тал бүгд уртасна.", "All four sides get longer.")), (n(8 * v), "halfway", ("Энэ нь хоёр периметрийн зөрүү.", "That is the difference of the two perimeters."))],
             (f"Гадна талд тал бүр $2x$-ээр урт тул периметр $8x$-ээр их: ${p} + 8x = {o}$, $x = {rat(v)}$.", f"Outside, each side is longer by $2x$, so the perimeter is longer by $8x$: ${p} + 8x = {o}$, $x = {rat(v)}$."),
             ("Цэцэрлэгийн тал $a$ бол гадна захын тал хэд вэ?", "If a side of the garden is $a$, how long is the outer side?"), [f"Eq(expand(2*(a+2*{v}) + 2*({p//2}-a+2*{v})), {o})"],
             fig=geo_fig(pts, [polygon("o0", "o1", "o2", "o3", fill=True), polygon("i0", "i1", "i2", "i3", fill="paper"), *sides("o"), *sides("i"), seg("p", "q"), note("t", "x")], height=170))


@D.kind("figure", 2, [(12, 7, 4, 48), (15, 9, 3, 60), (20, 8, 6, 70)])
def _(a, b, w, p):
    v = Q(p - 2 * (a + b), 2)
    assert 0 < v < b and v.q == 1
    k = 6 / a
    A_, B_, W_, V = a * k, b * k, w * k, float(v) * k
    l = (A_ - W_) / 2
    vs = [(0, 0), (A_, 0), (A_, B_), (l + W_, B_), (l + W_, B_ - V), (l, B_ - V), (l, B_), (0, B_)]
    pts = {f"p{j}": q for j, q in enumerate(vs)}
    pts |= {"t": (l + W_ + 0.35, B_ - V / 2), "s": (l + W_ / 2, B_ - V + 0.28)}
    ob = [seg(f"p{j}", f"p{(j + 1) % 8}", {0: a, 7: b}.get(j)) for j in range(8)] + [note("t", "x"), note("s", w)]
    return P(f"Тэгш өнцөгт хавтангийн нэг талаас тэгш өнцөгт ховил ухжээ. Хэмжээсийг см-ээр өгөв. Гарсан дүрсийн периметр ${p}$ см. Ховилын гүн $x$-ийг олоорой.", f"A rectangular groove was cut into one side of a rectangular plate. The lengths are in centimetres. The perimeter of the shape is ${p}$ cm. Find the depth $x$ of the groove.",
             n(v), [(n(2 * v), "one-side", ("Ховил хоёр босоо хэрчим нэмнэ.", "The groove adds two upright pieces.")), (n(Q(p - 2 * (a + b) - w, 2)), "width-added", (f"Ховилын ёроолын ${w}$ см нь дээд талаас авсан хэсгийг яг нөхнө. Тусад нь нэмэхгүй.", f"The ${w}$ cm at the bottom of the groove only replaces the part missing from the top side. It adds nothing.")), (n(b - v), "other-part", ("Энэ нь ховилын доор үлдсэн хэсгийн өндөр.", "That is the height left below the groove."))],
             (f"Ховилын ёроол дээд талын авсан хэсэгтэй тэнцүү. Иймд $2({a} + {b}) + 2x = {p}$, $x = {v}$.", f"The bottom of the groove equals the part missing from the top. So $2({a} + {b}) + 2x = {p}$ and $x = {v}$."),
             ("Ховилтой дүрсийн периметр бүтэн тэгш өнцөгтийнхөөс хэдээр их вэ?", "By how much is the perimeter greater than that of the whole rectangle?"), [f"Eq({a} + 2*{b} + ({a} - {w}) + {w} + 2*{v}, {p})"],
             fig=geo_fig(pts, ob, height=180))


@D.kind("figure", 3, [(20, 18, 30, 8), (40, 5, 10, 30), (15, 24, 45, 4)])
def _(s1, h1, s2, h2):
    v = Q(s1 * h1 + s2 * h2, s1 + s2)
    assert v.q == 1 and min(h1, h2) < v < max(h1, h2)
    H = 34
    k = 3.2 / H
    w1, w2 = 0.5 + s1 / 14, 0.5 + s2 / 14
    x2 = w1 + 1.6
    pts = {**rect("a", 0, 0, w1, H * k), **rect("b", x2, 0, x2 + w2, H * k), **rect("p", 0, 0, w1, h1 * k), **rect("q", x2, 0, x2 + w2, h2 * k),
           "u1": (w1, 0.12), "u2": (x2, 0.12), "u3": (w1, 0.34), "u4": (x2, 0.34), "k1": (w1 + 0.8, 0.0), "k2": (w1 + 0.8, 0.5),
           "t1": (w1 / 2, h1 * k + 0.22), "t2": (x2 + w2 / 2, h2 * k + 0.22), "n1": (w1 / 2, -0.35), "n2": (x2 + w2 / 2, -0.35)}
    f = lambda j: geo_fig(pts, [polygon("p0", "p1", "p2", "p3", fill=True, color="blue"), polygon("q0", "q1", "q2", "q3", fill=True, color="blue"), *[seg(f"{i}{x}", f"{i}{y}") for i in "ab" for x, y in ((3, 0), (0, 1), (1, 2))],
                                seg("u1", "u2"), seg("u3", "u4"), seg("k1", "k2"), note("t1", f"{h1} {('см', 'cm')[j]}"), note("t2", f"{h2} {('см', 'cm')[j]}"), note("n1", f"{s1} {('см²', 'cm²')[j]}"), note("n2", f"{s2} {('см²', 'cm²')[j]}")], height=200)
    return P("Хоёр босоо савыг доогуур нь крантай хоолойгоор холбожээ. Савны доор ёроолынх нь талбайг, усан дээр усны өндрийг бичив. Краныг нээхэд хоёр савны усны түвшин ижил болно. Энэ түвшин хэдэн см вэ? Хоолойд орох усыг тооцохгүй.",
             "Two upright vessels are joined at the bottom by a pipe with a tap. The area of the base is written under each vessel and the height of the water above the water. When the tap is opened, the water settles at the same level in both. How many centimetres high is this level? Ignore the water in the pipe.",
             u(v, "см", "cm"), [(u(Q(h1 + h2, 2), "см", "cm"), "plain-mean", ("Хоёр савны ёроол өөр тул өндрүүдийн энгийн дундаж болохгүй.", "The bases differ, so the plain mean of the heights does not work.")), (u(Q(s1 * h2 + s2 * h1, s1 + s2), "см", "cm"), "crossed", ("Нэг савны ёроолыг нөгөө савны өндрөөр үржүүлжээ.", "The base of one vessel was multiplied by the height in the other.")), (u(abs(h1 - h2), "см", "cm"), "difference", ("Энэ нь хоёр түвшний зөрүү.", "That is the difference of the two levels.")), (u(h1 + h2, "см", "cm"), "added", ("Өндрүүдийг нэмжээ. Эзэлхүүнийг нэмэх ёстой.", "The heights were added. Add the volumes instead."))],
             (f"Усны эзэлхүүн өөрчлөгдөхгүй: ${s1} \\cdot {h1} + {s2} \\cdot {h2} = ({s1} + {s2})h$. ${s1*h1 + s2*h2} = {s1 + s2}h$, $h = {v}$.", f"The volume of water does not change: ${s1} \\cdot {h1} + {s2} \\cdot {h2} = ({s1} + {s2})h$. ${s1*h1 + s2*h2} = {s1 + s2}h$, $h = {v}$."),
             ("Кран нээхээс өмнө ба дараа усны нийт эзэлхүүн ижил.", "The total volume of water is the same before and after."), [f"Eq({s1}*({h1} - {v}), {s2}*({v} - {h2}))"], fig=two(f))


@D.kind("figure", 3, [(1, 30, 2.2), (3, -20, 2.4), (1, -15, 1.5)])
def _(p, q, w):
    v = Q(180 - q, p + 2)
    y = p * v + q
    assert v.q == 1 and 0 < v < 90 and y > 0 and 2 * v + y == 180
    lab = lin(p, q)
    X = 6.0 - w
    t = math.radians(float(v))
    pts = {"A": (0, 0), "B": (6, 0), "C": (6, 4), "D": (0, 4), "P": (X, 0), "Q": (6, w * math.tan(t)), "R": (X + w * math.cos(2 * t), w * math.sin(2 * t)),
           "m": (X + 1.12 * math.cos(t / 2), 1.12 * math.sin(t / 2)), "k": (X - 1.0, 0.42)}
    assert pts["Q"][1] < 4 and 0 < pts["R"][0] and pts["R"][1] < 4
    alone = Q(180 - q, p + 1)
    return P(f"Тэгш өнцөгт цаасны $B$ буланг $PQ$ шулуунаар нугалахад булангийн орой $R$ цэгт очив. Нугалахаас өмнөх байрлалыг тасархай шугамаар зуржээ. Өнцгүүдийг градусаар бичсэн. $x$-ийг олоорой.", f"The corner $B$ of a rectangular sheet was folded along the line $PQ$ and came to the point $R$. The dashed lines show where the corner was before. The angles are in degrees. Find $x$.",
             n(v), [(d(alone), "fold-angle-once", ("Нугалсан өнцөг $P$ цэгт хоёр удаа байна: нугалахаас өмнөх ба дараах байрлалд.", "The folded angle is there twice at $P$: where the corner was and where it is now.")), (n(y), "other-part", ("Энэ нь $APR$ өнцөг.", "That is the angle $APR$.")), (n(Q(360 - q, p + 2)), "full-turn", ("$P$ цэгт $AB$ шулууны нэг талд байгаа өнцгүүд бүтэн эргэлт биш, дэлгэмэл өнцөг болно.", "The angles at $P$ on one side of the line $AB$ make a straight angle, not a full turn."))],
             (f"Нугалахад өнцөг өөрчлөгдөхгүй тул $\\angle QPR = \\angle BPQ = x$. $AB$ шулуун тул $x + x + ({lab}) = 180$, $x = {v}$.", f"Folding does not change an angle, so $\\angle QPR = \\angle BPQ = x$. As $AB$ is straight, $x + x + ({lab}) = 180$, so $x = {v}$."),
             ("$QPR$ өнцөг нугалахаас өмнө хаана байсан бэ?", "Where was the angle $QPR$ before the fold?"), [f"Eq(2*{v} + ({p}*{v} + ({q})), 180)"],
             fig=geo_fig(pts, [seg("A", "P"), seg("Q", "C"), seg("C", "D"), seg("D", "A"), seg("P", "Q"), seg("P", "R"), seg("R", "Q"), seg("P", "B", dashed=True), seg("B", "Q", dashed=True), ang("P", "B", "Q"), note("m", "x"), note("k", lab.replace(" - ", " − "))], show="ABCDPQR", height=210))


# ---------------------------------------------------------------- E
PE = Part("E", 2, ("Томьёог хувиргах", "Rearranging formulas"),
          ("Үсгүүдийг тоо мэт үзэж, асуусан үсгийг ганцааранг нь үлдээгээрэй.", "Treat the letters like numbers and leave the letter that is asked for alone on one side."),
          ("Зураг, өгүүлбэрээс томьёо гаргаж, түүнийг өөр үсгийн хувьд бодох.", "Get a formula from a drawing or a story and solve it for another letter."),
          ("Үйлдлүүдийг урвуу дарааллаар нь буцаана. Хуваахдаа талыг бүтнээр нь хуваана.", "Undo the operations in reverse order. When you divide, divide the whole side."))


def _door(i):
    if i == 1:  # an arch
        return geo_fig({"a": (0, 0), "b": (2.4, 0), "c": (2.4, 3), "d": (0, 3), "o": (1.2, 3)}, [seg("a", "b", "d"), seg("b", "c", "h"), seg("d", "a"), arc("o", 1.2, 0, 180), seg("c", "d", dashed=True)], height=190)
    pts = {"a": (0, 0), "b": (4, 0), "c": (4, 2.4), "d": (0, 2.4), "o": (0, 1.2), "q": (4, 1.2)}
    pts |= {"t": (0.3, 1.2)}
    return geo_fig(pts, [seg("a", "b", "a"), seg("c", "d"), arc("o", 1.2, 90, 270), arc("q", 1.2, -90, 90), seg("d", "a", dashed=True), note("t", "d"), seg("b", "c", dashed=True)], height=160)


@PE.kind("figure", 2, [0, 1, 2])
def _(i):
    if i == 0:
        return P("Дүрс тэгш өнцөгт ба хоёр хагас дугуйгаас бүтнэ. Гадна захынх нь урт $P$. $a$-г $P$, $d$-ээр илэрхийлээрэй.", "The shape is made of a rectangle and two half circles. The length of its outer edge is $P$. Write $a$ in terms of $P$ and $d$.",
                 "$a = \\frac{P - \\pi d}{2}$", [("$a = P - \\frac{\\pi d}{2}$", "part-divided", ("Зөвхөн нэг гишүүнийг $2$-т хуваажээ. $P$-г бас хуваана.", "Only one term was divided by $2$. Divide $P$ too.")), ("$a = \\frac{P - 2\\pi d}{2}$", "circle-twice", ("Хоёр хагас дугуй нийлээд нэг тойрог болно, хоёр биш.", "The two half circles make one circle, not two.")), ("$a = \\frac{P - \\pi d - 2d}{2}$", "dashed-counted", ("Тасархай шугам дүрсийн гадна захад ороогүй.", "The dashed lines are not on the outer edge."))],
                 ("$P = 2a + \\pi d$, $2a = P - \\pi d$, $a = \\frac{P - \\pi d}{2}$.",) * 2, ("Эхлээд захын уртын томьёог $P = \\ldots$ хэлбэрээр бичээрэй.", "First write the length of the edge as $P = \\ldots$."), ["Eq(simplify(2*(p - pi*d)/2 + pi*d - p), 0)"], fig=_door(0))
    if i == 1:
        return P("Хаалга тэгш өнцөгт ба хагас дугуйгаас бүтнэ. Гадна захынх нь урт, доод талыг оролцуулаад, $P$. $h$-ийг $P$, $d$-ээр илэрхийлээрэй.", "A doorway is made of a rectangle and a half circle. The length of its outer edge, with the bottom side, is $P$. Write $h$ in terms of $P$ and $d$.",
                 "$h = \\frac{2P - 2d - \\pi d}{4}$", [("$h = \\frac{P - d - \\pi d}{2}$", "whole-circle", ("Хагас дугуйн нумын урт $\\pi d$ биш, $\\frac{\\pi d}{2}$.", "The arc of a half circle is $\\frac{\\pi d}{2}$, not $\\pi d$.")), ("$h = \\frac{2P - 4d - \\pi d}{4}$", "dashed-counted", ("Тасархай шугам дүрсийн гадна захад ороогүй.", "The dashed line is not on the outer edge.")), ("$h = \\frac{2P - \\pi d}{4}$", "part-missed", ("Доод талыг орхижээ.", "The bottom side is left out."))],
                 ("$P = d + 2h + \\frac{\\pi d}{2}$. $2$-оор үржүүлбэл $2P = 2d + 4h + \\pi d$, $h = \\frac{2P - 2d - \\pi d}{4}$.", "$P = d + 2h + \\frac{\\pi d}{2}$. Multiply by $2$: $2P = 2d + 4h + \\pi d$, so $h = \\frac{2P - 2d - \\pi d}{4}$."), ("Захын дагуу нэг тойроод хэсэг бүрийн уртыг бичээрэй.", "Go once round the edge and write the length of each part."), ["Eq(simplify(d + 2*(2*p - 2*d - pi*d)/4 + pi*d/2 - p), 0)"], fig=_door(1))
    return P("Гүйлтийн зам хоёр шулуун хэсэг, хоёр хагас тойргоос бүтнэ. Нэг тойргийн урт $L$. $d$-г $L$, $a$-аар илэрхийлээрэй.", "A running track is made of two straight parts and two half circles. One lap has the length $L$. Write $d$ in terms of $L$ and $a$.",
             "$d = \\frac{L - 2a}{\\pi}$", [("$d = L - \\frac{2a}{\\pi}$", "part-divided", ("Зөвхөн нэг гишүүнийг $\\pi$-д хуваажээ. $L$-ийг бас хуваана.", "Only one term was divided by $\\pi$. Divide $L$ too.")), ("$d = \\frac{L - 2a}{2\\pi}$", "circle-twice", ("Хоёр хагас тойрог нийлээд $\\pi d$ урттай.", "The two half circles together have the length $\\pi d$.")), ("$d = \\frac{L - a}{\\pi}$", "part-missed", ("Шулуун хэсэг хоёр байна.", "There are two straight parts."))],
             ("$L = 2a + \\pi d$, $\\pi d = L - 2a$, $d = \\frac{L - 2a}{\\pi}$.",) * 2, ("Эхлээд нэг тойрог замын уртыг $L = \\ldots$ хэлбэрээр бичээрэй.", "First write the length of a lap as $L = \\ldots$."), ["Eq(simplify(2*a + pi*(p - 2*a)/pi - p), 0)"], fig=_door(2))


STORY = [
    ("Ангийн $n$ сурагч музейд явав. Сурагч бүр $a$ төгрөгийн тасалбар, $b$ төгрөгийн хоол авч, автобусанд нийт $c$ төгрөг төлөв. Бүх зардал $T$ төгрөг. $n$-ийг бусад үсгээр илэрхийлээрэй.", "A class of $n$ pupils went to a museum. Each pupil had a ticket for $a$ tugriks and a lunch for $b$ tugriks, and the bus cost $c$ tugriks in all. The total was $T$ tugriks. Write $n$ in terms of the other letters.",
     "n", "\\frac{T - c}{a + b}", [("\\frac{T - c}{ab}", "factor-wrong", ("$an + bn = n(a + b)$. Хаалтад нийлбэр үлдэнэ.", "$an + bn = n(a + b)$. A sum stays in the bracket.")), ("\\frac{T + c}{a + b}", "sign", ("$c$-г нөгөө тал руу гаргахад хасна.", "To move $c$ to the other side, subtract it.")), ("\\frac{T}{a + b} - c", "order", ("Хуваахаас өмнө $c$-г хасах ёстой.", "$c$ must be subtracted before dividing."))],
     "$T = an + bn + c$, $T - c = n(a + b)$, $n = \\frac{T - c}{a + b}$.", "Eq(simplify(a*(t-c)/(a+b) + b*(t-c)/(a+b) + c - t), 0)"),
    ("Машиныг $k$ хоног түрээслэв. Хоногийн түрээс $p$ төгрөг, хоногийн түлш $q$ төгрөг. Нийт дүнгээс $c$ төгрөгийн хөнгөлөлт хасахад $T$ төгрөг төлсөн. $k$-г бусад үсгээр илэрхийлээрэй.", "A car was hired for $k$ days. The hire costs $p$ tugriks a day and the fuel $q$ tugriks a day. After a discount of $c$ tugriks on the total, $T$ tugriks were paid. Write $k$ in terms of the other letters.",
     "k", "\\frac{T + c}{p + q}", [("\\frac{T - c}{p + q}", "sign", ("Хөнгөлөлтийг буцааж нэмэх ёстой.", "The discount must be added back.")), ("\\frac{T + c}{pq}", "factor-wrong", ("$pk + qk = k(p + q)$. Хаалтад нийлбэр үлдэнэ.", "$pk + qk = k(p + q)$. A sum stays in the bracket.")), ("\\frac{T}{p + q} + c", "order", ("Хуваахаас өмнө $c$-г нэмэх ёстой.", "$c$ must be added before dividing."))],
     "$T = pk + qk - c$, $T + c = k(p + q)$, $k = \\frac{T + c}{p + q}$.", "Eq(simplify(p*(t+c)/(p+q) + q*(t+c)/(p+q) - c - t), 0)"),
    ("Номин $n$ сүлжмэл малгай зарав. Нэг малгайг $p$ төгрөгөөр зарсан, нэгд $q$ төгрөгийн утас орсон, ширээний түрээст нийт $c$ төгрөг төлсөн. Ашиг нь $A$ төгрөг. $n$-ийг бусад үсгээр илэрхийлээрэй.", "Nomin sold $n$ knitted hats. Each was sold for $p$ tugriks and took $q$ tugriks of wool, and the table cost $c$ tugriks in all. Her profit was $A$ tugriks. Write $n$ in terms of the other letters.",
     "n", "\\frac{A + c}{p - q}", [("\\frac{A + c}{p + q}", "sign", ("Утасны зардал хасагдана: $pn - qn$.", "The cost of the wool is subtracted: $pn - qn$.")), ("\\frac{A - c}{p - q}", "sign", ("Ширээний түрээсийг буцааж нэмэх ёстой.", "The cost of the table must be added back.")), ("\\frac{A}{p - q} + c", "order", ("Хуваахаас өмнө $c$-г нэмэх ёстой.", "$c$ must be added before dividing."))],
     "$A = pn - qn - c$, $A + c = n(p - q)$, $n = \\frac{A + c}{p - q}$.", "Eq(simplify(p*(t+c)/(p-q) - q*(t+c)/(p-q) - c - t), 0)"),
]


@PE.kind("modelling", 2, [0, 1, 2])
def _(i):
    mn, en, x, a, wr, why, ck = STORY[i]
    return P(mn, en, m(f"{x} = {a}"), [(m(f"{x} = {w}"), t, y) for w, t, y in wr], why,
             (f"Эхлээд өгүүлбэрийг томьёо болгоорой. Дараа нь ${x}$-ийг хаалтын гадна гаргана.".replace("$k$-ийг", "$k$-г"), f"First turn the story into a formula. Then take ${x}$ outside a bracket."), [ck])


@PE.kind("modelling", 2, [("1", "км", "km", Q(1), ("Гүйгч", "A runner")), ("100", "м", "m", Q(1, 10), ("Усанд сэлэгч", "A swimmer")), ("5", "км", "km", Q(5), ("Дугуйчин", "A cyclist"))])
def _(D_, um, ue, km, who):
    k = 60 * km
    return P(f"{who[0]} $v$ км/ц тогтмол хурдтай явна. Тэр ${D_}$ {um} замыг $t$ минутад туулдаг. $t$-г $v$-ээр илэрхийлээрэй.", f"{who[1]} moves at a steady $v$ km/h and covers ${D_}$ {ue} in $t$ minutes. Write $t$ in terms of $v$.",
             f"$t = \\frac{{{k}}}{{v}}$", [(f"$t = \\frac{{v}}{{{k}}}$", "rate-inverted", ("Хурд ихсэхэд хугацаа багасах ёстой.", "When the speed grows, the time must get shorter.")), (f"$t = \\frac{{{rat(km) if km.q == 1 else dec(km)}}}{{v}}$", "units-clash", ("Энэ нь цагаар илэрхийлсэн хугацаа. Минут болгоорой.", "That is the time in hours. Change it to minutes.")), (f"$t = {k}v$", "multiplied", ("Замыг хурдад хуваана, үржүүлэхгүй.", "Divide the distance by the speed. Do not multiply."))],
             (f"$t = \\frac{{{rat(km) if km.q == 1 else dec(km)}}}{{v}}$ цаг $= \\frac{{{rat(km) if km.q == 1 else dec(km)} \\cdot 60}}{{v}} = \\frac{{{k}}}{{v}}$ минут.", f"$t = \\frac{{{rat(km) if km.q == 1 else dec(km)}}}{{v}}$ hours $= \\frac{{{rat(km) if km.q == 1 else dec(km)} \\cdot 60}}{{v}} = \\frac{{{k}}}{{v}}$ minutes."),
             ("Зам км-ээр, хурд км/ц-ээр байвал хугацаа цагаар гарна.", "With the distance in km and the speed in km/h the time comes out in hours."), [f"Eq(simplify(v*({k}/v)/60 - {S(km)}), 0)"])


ELIM = [
    ("Квадратын периметр $P$. Талбайг нь $P$-ээр илэрхийлээрэй.", "The perimeter of a square is $P$. Write its area in terms of $P$.", "\\frac{P^2}{16}",
     [("\\frac{P^2}{4}", "square-half-done", ("$\\frac{P}{4}$-ийг квадрат зэрэгт дэвшүүлэхэд $4$ бас квадрат зэрэгт дэвшинэ.", "When $\\frac{P}{4}$ is squared, the $4$ is squared too.")), ("\\frac{P^2}{8}", "square-doubled", ("$4^2$ нь $8$ биш.", "$4^2$ is not $8$.")), ("\\frac{P}{4}", "halfway", ("Энэ нь талын урт.", "That is the length of a side."))],
     ("Тал нь $\\frac{P}{4}$. Талбай $\\left(\\frac{P}{4}\\right)^2 = \\frac{P^2}{16}$.", "The side is $\\frac{P}{4}$. The area is $\\left(\\frac{P}{4}\\right)^2 = \\frac{P^2}{16}$."), "Eq(simplify((4*a)**2/16 - a**2), 0)", ("квадратын талыг", "the side of the square")),
    ("Тойргийн урт $C$. Уг тойргоор хүрээлэгдсэн дугуйн талбайг $C$, $\\pi$-ээр илэрхийлээрэй.", "The circumference of a circle is $C$. Write its area in terms of $C$ and $\\pi$.", "\\frac{C^2}{4\\pi}",
     [("\\frac{C^2}{2\\pi}", "square-half-done", ("$\\frac{C}{2\\pi}$-г квадрат зэрэгт дэвшүүлэхэд хуваарь нь ч квадрат зэрэгт дэвшинэ.", "When $\\frac{C}{2\\pi}$ is squared, the denominator is squared too.")), ("\\frac{C^2}{4\\pi^2}", "factor-missed", ("Энэ нь $r^2$. Дугуйн талбай $\\pi r^2$.", "That is $r^2$. The area of a circle is $\\pi r^2$.")), ("\\frac{C}{2\\pi}", "halfway", ("Энэ нь радиус.", "That is the radius."))],
     ("$r = \\frac{C}{2\\pi}$. Талбай $\\pi \\cdot \\frac{C^2}{4\\pi^2} = \\frac{C^2}{4\\pi}$.", "$r = \\frac{C}{2\\pi}$. The area is $\\pi \\cdot \\frac{C^2}{4\\pi^2} = \\frac{C^2}{4\\pi}$."), "Eq(simplify((2*pi*a)**2/(4*pi) - pi*a**2), 0)", ("радиусыг", "the radius")),
    ("Кубын бүх ирмэгийн уртын нийлбэр $L$. Гадаргуугийн талбайг $L$-ээр илэрхийлээрэй.", "The total length of all the edges of a cube is $L$. Write its surface area in terms of $L$.", "\\frac{L^2}{24}",
     [("\\frac{L^2}{2}", "square-half-done", ("$\\frac{L}{12}$-ыг квадрат зэрэгт дэвшүүлэхэд $12$ бас квадрат зэрэгт дэвшинэ.", "When $\\frac{L}{12}$ is squared, the $12$ is squared too.")), ("\\frac{L^2}{144}", "factor-missed", ("Энэ нь нэг талсын талбай. Куб зургаан талстай.", "That is the area of one face. A cube has six faces.")), ("\\frac{L}{12}", "halfway", ("Энэ нь нэг ирмэгийн урт.", "That is the length of one edge."))],
     ("Нэг ирмэг $\\frac{L}{12}$. Гадаргуу $6 \\cdot \\frac{L^2}{144} = \\frac{L^2}{24}$.", "One edge is $\\frac{L}{12}$. The surface is $6 \\cdot \\frac{L^2}{144} = \\frac{L^2}{24}$."), "Eq(simplify((12*a)**2/24 - 6*a**2), 0)", ("нэг ирмэгийг", "one edge")),
]


@PE.kind("multi-step", 2, [0, 1, 2])
def _(i):
    mn, en, a, wr, why, ck, mid = ELIM[i]
    return P(mn, en, m(a), [(m(w), t, y) for w, t, y in wr], why, (f"Эхлээд {mid[0]} өгөгдсөн үсгээр илэрхийлээрэй.", f"First write {mid[1]} in terms of the given letter."), [ck])


@PE.kind("figure", 3, [(30, 5), (48, 6), (35, 7)])
def _(s, h):
    t = Q(2 * s, h)
    f = lambda a, b: f"${rat(a)} < a < {rat(b)}$"
    k = 2.6 / h
    A_, B_ = float(t) * 0.68 * k, float(t) * 0.32 * k
    A_, B_ = max(A_, 4.2), max(B_, 2.0)
    return P(f"Трапецын талбай ${s}$ см², өндөр ${h}$ см. $a$ нь урт суурь, $b$ нь богино суурь. $a$ (см) ямар байж болохыг $m < a < M$ хэлбэрийн давхар тэнцэтгэл бишээр бичээрэй. Энд $m$, $M$ нь тоо. Зураг масштабгүй.", f"The area of a trapezoid is ${s}$ cm² and its height is ${h}$ cm. $a$ is the longer base and $b$ the shorter one. Write what $a$ (cm) can be as a double inequality $m < a < M$, where $m$ and $M$ are numbers. Not to scale.",
             f(t / 2, t), [(f(0, t), "condition-missed", ("$a$ нь урт суурь байх нөхцөлийг орхижээ.", "The condition that $a$ is the longer base is left out.")), (f(0, t / 2), "other-part", ("Энэ нь богино суурь $b$-гийн завсар.", "That is the interval for the shorter base $b$.")), (f(t / 4, t / 2), "half-forgotten", ("Трапецын талбайн томьёонд $2$-т хуваадаг. Түүнийг орхижээ.", "The area formula of a trapezoid has a division by $2$. It was left out."))],
             (f"$\\frac{{(a + b) \\cdot {h}}}{{2}} = {s}$ тул $a + b = {t}$, $b = {t} - a$. $b > 0$ тул $a < {t}$. $a > b$ тул $a > {rat(t/2)}$.", f"$\\frac{{(a + b) \\cdot {h}}}{{2}} = {s}$, so $a + b = {t}$ and $b = {t} - a$. As $b > 0$, $a < {t}$. As $a > b$, $a > {rat(t/2)}$."),
             ("$b$-г $a$-аар илэрхийлээрэй. Дараа нь $b$ ямар байх ёстойг бодоорой.", "Write $b$ in terms of $a$. Then think what $b$ has to satisfy."), [f"Eq(Rational({h},2)*{t}, {s})", f"Eq({t} - {S(t/2)}, {S(t/2)})"],
             fig=geo_fig({"A": (0, 0), "B": (A_, 0), "C": (0.9 + B_, 2.4), "D": (0.9, 2.4), "H": (0.9, 0), "q": (1.4, 0), "hh": (1.2, 1.2)}, [seg("A", "B", "a"), seg("B", "C"), seg("C", "D", "b"), seg("D", "A"), seg("D", "H", dashed=True), note("hh", h), dict(kind="angle", at="H", **{"from": "D", "to": "q"}, right=True)], height=170))


def _holes(i):
    if i == 0:
        return geo_fig({**rect("o", 0, 0, 4, 4), **rect("i", 1.2, 1.2, 2.8, 2.8), "t": (2, 1.62)}, [polygon("o0", "o1", "o2", "o3", fill=True), polygon("i0", "i1", "i2", "i3", fill="paper"), *sides("o", b="a"), *sides("i"), note("t", "b")], height=170)
    if i == 1:
        return geo_fig({**rect("p", 0, 0, 3, 3), **rect("q", 3, 0, 6, 3), **rect("r", 6, 0, 7.6, 1.6)}, [polygon(*[f"{c}{j}" for j in range(4)], fill=True) for c in "pqr"] + [*sides("p", b="a"), *sides("q", b="a"), *sides("r", b="b")], height=150)
    e = 0.9
    v = [(e, 0), (4 - e, 0), (4 - e, e), (4, e), (4, 4 - e), (4 - e, 4 - e), (4 - e, 4), (e, 4), (e, 4 - e), (0, 4 - e), (0, e), (e, e)]
    pts = {f"p{j}": p for j, p in enumerate(v)}
    pts |= {"o0": (0, 0), "o1": (4, 0), "o2": (4, 4), "o3": (0, 4), "z0": (0, -0.75), "z1": (4, -0.75), "t": (2, -1.05), "s": (0.45, -0.3)}
    return geo_fig(pts, [polygon(*[f"p{j}" for j in range(12)], fill=True), *[seg(f"p{j}", f"p{(j + 1) % 12}") for j in range(12)], seg("o0", "p0", dashed=True), seg("p10", "o0", dashed=True), seg("z0", "z1"), note("t", "a"), note("s", "b")], height=200)


HOLE = [
    ("$a$ талтай квадратаас $b$ талтай квадрат хайчилж авав. Үлдсэн талбай $S$.", "A square of side $b$ was cut out of a square of side $a$. The area left is $S$.", "\\sqrt{S + b^2}",
     [("\\sqrt{S} + b", "root-of-sum", ("Нийлбэрийн язгуур язгууруудын нийлбэртэй тэнцдэггүй.", "The root of a sum is not the sum of the roots.")), ("\\sqrt{S - b^2}", "sign", ("Хайчилсан хэсгийг буцааж нэмэх ёстой.", "The piece that was cut out must be added back.")), ("S + b^2", "root-missed", ("Энэ нь $a^2$.", "That is $a^2$."))], "$S = a^2 - b^2$, $a^2 = S + b^2$, $a = \\sqrt{S + b^2}$.", "Eq(simplify((t+b**2) - b**2 - t), 0)"),
    ("Дүрс $a$ талтай хоёр квадрат, $b$ талтай нэг квадратаас бүтнэ. Нийт талбай $S$.", "The shape is made of two squares of side $a$ and one of side $b$. The whole area is $S$.", "\\sqrt{\\frac{S - b^2}{2}}",
     [("\\frac{\\sqrt{S - b^2}}{2}", "root-order", ("$2$-т хуваасны дараа язгуур гаргана.", "Take the root after dividing by $2$.")), ("\\sqrt{\\frac{S + b^2}{2}}", "sign", ("Бага квадратын талбайг хасах ёстой.", "The area of the small square must be subtracted.")), ("\\frac{S - b^2}{2}", "root-missed", ("Энэ нь $a^2$.", "That is $a^2$."))], "$S = 2a^2 + b^2$, $a^2 = \\frac{S - b^2}{2}$, $a = \\sqrt{\\frac{S - b^2}{2}}$.", "Eq(simplify(2*(t-b**2)/2 + b**2 - t), 0)"),
    ("$a$ талтай квадратын дөрвөн булан бүрээс $b$ талтай квадрат хайчилж авав. Үлдсэн талбай $S$.", "Squares of side $b$ were cut from the four corners of a square of side $a$. The area left is $S$.", "\\sqrt{S + 4b^2}",
     [("\\sqrt{S} + 2b", "root-of-sum", ("Нийлбэрийн язгуур язгууруудын нийлбэртэй тэнцдэггүй.", "The root of a sum is not the sum of the roots.")), ("\\sqrt{S + b^2}", "part-missed", ("Дөрвөн квадрат хайчилсан.", "Four squares were cut off.")), ("\\sqrt{S - 4b^2}", "sign", ("Хайчилсан хэсгүүдийг буцааж нэмэх ёстой.", "The pieces that were cut off must be added back."))], "$S = a^2 - 4b^2$, $a^2 = S + 4b^2$, $a = \\sqrt{S + 4b^2}$.", "Eq(simplify((t+4*b**2) - 4*b**2 - t), 0)"),
]


@PE.kind("figure", 3, [0, 1, 2])
def _(i):
    mn, en, a, wr, why, ck = HOLE[i]
    return P(mn + " $a$-г $S$, $b$-ээр илэрхийлээрэй.", en + " Write $a$ in terms of $S$ and $b$.", m(f"a = {a}"), [(m(f"a = {w}"), t, y) for w, t, y in wr],
             (why + " Урт эерэг тул зөвхөн эерэг язгуурыг авна.", why + " A length is positive, so only the positive root is kept."), ("Эхлээд талбайг $S = \\ldots$ хэлбэрээр бичээрэй.", "First write the area as $S = \\ldots$."), [ck], fig=_holes(i))


TW = {"с": "секундээр", "мин": "минутаар", "ц": "цагаар"}


@PE.kind("multi-step", 3, [(3, 20, "с", "s", "мин", "min"), (5, 40, "мин", "min", "ц", "h"), (2, 150, "с", "s", "мин", "min")])
def _(k, c, t1, t1e, t2, t2e):
    a, b = Q(60 * k, 100), Q(c, 100)
    f = lambda p, q: f"$H = {d(p)}T + {d(q)}$"
    return P(f"Савны усны түвшин $h = {k}t + {c}$ томьёогоор өөрчлөгдөнө. $h$ нь см-ээр, $t$ нь {TW[t1]}. Түвшин $H$ нь м-ээр, хугацаа $T$ нь {TW[t2]} байхаар томьёог шинэчлэн бичээрэй.", f"The water level in a tank follows $h = {k}t + {c}$, with $h$ in cm and $t$ in {t1e}. Rewrite the formula for a level $H$ in m and a time $T$ in {t2e}.",
             f(a, b), [(f(60 * k, c), "one-unit", ("Зөвхөн хугацааг хөрвүүлжээ. Түвшин см-ээр хэвээр байна.", "Only the time was converted. The level is still in cm.")), (f(a, c), "term-missed", (f"Метрт шилжүүлэхдээ ${c}$-г бас хуваах ёстой.".replace(f"${c}$-г", W(c, "acc")), f"In changing to metres, ${c}$ must be divided too.")), (f(Q(k, 100), b), "one-unit", ("Зөвхөн түвшнийг хөрвүүлжээ. Хугацааны нэгж хуучнаараа байна.", "Only the level was converted. The unit of time is still the old one."))],
             (f"$t = 60T$, $h = 100H$ тул $100H = {k} \\cdot 60T + {c}$. Эндээс $H = {d(a)}T + {d(b)}$.", f"$t = 60T$ and $h = 100H$, so $100H = {k} \\cdot 60T + {c}$. Then $H = {d(a)}T + {d(b)}$."),
             (f"$1$ {t2} нь $60$ {t1}. $t$-г $T$-ээр илэрхийлээрэй.", f"$1$ {t2e} is $60$ {t1e}. Write $t$ in terms of $T$."), [f"Eq(expand(100*({S(a)}*x + {S(b)}) - ({k}*60*x + {c})), 0)"])


# ---------------------------------------------------------------- F
PF = Part("F", 2, ("Нөхцөл байдлыг загварчлах", "Modelling situations"),
          ("Нэгжүүдийг тааруулаад, юуг олох гэж байгаагаа үсгээр тэмдэглээрэй.", "Bring the units together and name what you are looking for with a letter."),
          ("Бодит нөхцөл байдлыг илэрхийлэл, тэгшитгэл эсвэл тэнцэтгэл биш болгож бодох.", "Turn a real situation into an expression, an equation or an inequality and solve it."),
          ("Хувьсагчийг нэгжтэй нь тодорхойлж, загвар зохиогоод, хариу нөхцөлд таарах эсэхийг шалгана.", "Define the variable with its unit, build the model, and check that the answer fits the situation."))


@PF.kind("modelling", 2, [(12, "0.48", 200), (25, "0.9", 300), (20, "0.72", 320)])
def _(p, q, V):
    o = Q(q) * 1000 / 60
    v = Q(V) / (p - o)
    assert v.q == 1 and o.q == 1
    return P(f"Хоосон саванд хоолойгоор минутад ${p}$ л ус орно. Нэгэн зэрэг насос цагт ${q}$ м³ ус соруулж гаргана. Саванд хэдэн минутын дараа ${V}$ л ус хуримтлагдах вэ?", f"A pipe brings ${p}$ L of water a minute into an empty tank. At the same time a pump takes out ${q}$ m³ an hour. After how many minutes are there ${V}$ L in the tank?",
             u(v, "минут", "minutes"), [(u(Q(V) / p, "минут", "minutes"), "part-missed", ("Насосыг тооцоогүй байна.", "The pump is left out.")), (u(Q(V) / (p + o), "минут", "minutes"), "sign", ("Насос усыг гаргадаг тул хасах ёстой.", "The pump takes water out, so subtract.")), (u(Q(V) / o, "минут", "minutes"), "part-missed", ("Зөвхөн насосоор бодсон байна.", "Only the pump was used."))],
             (f"${q}$ м³/ц $= \\frac{{{d(Q(q)*1000)}}}{{60}} = {o}$ л/мин. $({p} - {o})t = {V}$, $t = {v}$.", f"${q}$ m³/h $= \\frac{{{d(Q(q)*1000)}}}{{60}} = {o}$ L/min. $({p} - {o})t = {V}$, $t = {v}$."),
             ("Насосын хурдыг л/мин болгоорой. $1$ м³ нь $1000$ л.", "Change the rate of the pump to L/min. $1$ m³ is $1000$ L."), [f"Eq({p}*{v} - {S(q)}*1000*Rational({v},60), {V})"])


RC = [(10, [("гурил", "flour", 600, "г", "g", "1.5", "кг", "kg"), ("мах", "meat", 800, "г", "g", "1.8", "кг", "kg"), ("ус", "water", 250, "мл", "mL", "0.7", "л", "L")]),
      (8, [("будаа", "rice", 400, "г", "g", "1.2", "кг", "kg"), ("сүү", "milk", 1200, "мл", "mL", "3", "л", "L"), ("цөцгийн тос", "butter", 100, "г", "g", "0.28", "кг", "kg")]),
      (12, [("гурил", "flour", 900, "г", "g", "2.4", "кг", "kg"), ("мах", "meat", 750, "г", "g", "1.9", "кг", "kg"), ("сонгино", "onions", 300, "г", "g", "0.9", "кг", "kg")])]


@PF.kind("modelling", 2, [0, 1, 2])
def _(i):
    k, it = RC[i]
    r = [Q(o) * 1000 / a * k for _, _, a, _, _, o, _, _ in it]
    v = min(int(x) for x in r)
    j = min(range(3), key=lambda q: r[q])
    T = lambda e: table([("Орц", "Ingredient")[e], (f"${k}$ порцод", f"For ${k}$ portions")[e], ("Байгаа нь", "In stock")[e]], [[x[e], f"${x[2]}$ {x[3 + e]}", f"${x[5]}$ {x[6 + e]}"] for x in it])
    wr = [(n(int(r[q])), "one-ingredient", (f"{it[q][0].capitalize()} ийм олон порцод хүрнэ, харин {it[j][0]} хүрэхгүй.", f"There {'are' if it[q][1].endswith('s') else 'is'} enough {it[q][1]} for that many, but not enough {it[j][1]}.")) for q in range(3) if q != j]
    if r[j].q != 1:
        wr.insert(0, (n(v + 1), "rounded-up", (f"{it[j][0].capitalize()} ийм олон порцод арай хүрэхгүй. Доош тоймлоорой.", f"There is not quite enough {it[j][1]} for that many. Round down.")))
    wr.append((n(int(r[j] / k) * k), "whole-batches", ("Жорыг бүхэл дахин ихэсгэх албагүй. Нэг порцод орох хэмжээг бодоорой.", "The recipe need not be taken a whole number of times. Work out the amount for one portion.")))
    return P(f"Гал тогоонд ийм орц байна.{T(0)}Орцын харьцааг өөрчлөхгүйгээр хамгийн олондоо хэдэн бүтэн порц хоол хийж болох вэ?", f"A kitchen has these ingredients.{T(1)}What is the greatest number of whole portions that can be made without changing the recipe?",
             n(v), wr,
             ("Порцын тоо: " + ", ".join(f"{x[0]} ${d(q) if q.q in (1, 2, 5, 10) else '%s' % rat(q)}$" for x, q in zip(it, r)) + f". Хамгийн багыг нь доош тоймлоход ${v}$.", "Portions: " + ", ".join(f"{x[1]} ${d(q) if q.q in (1, 2, 5, 10) else '%s' % rat(q)}$" for x, q in zip(it, r)) + f". The least of them, rounded down, is ${v}$."),
             ("Орц бүр тус тусдаа хэдэн порцод хүрэхийг олоорой.", "For each ingredient find how many portions it is enough for."), [f"Eq(Min({', '.join(f'floor({S(x)})' for x in r)}), {v})"])


FL = [((10, 0, 11, 30), (13, 0, 18, 30)), ((8, 0, 13, 0), (15, 0, 16, 0)), ((9, 0, 10, 10), (12, 0, 17, 10))]


@PF.kind("figure", 3, [0, 1, 2])
def _(i):
    a, b = FL[i]
    p, q = [(z[2] - z[0]) * 60 + z[3] - z[1] for z in (a, b)]
    t = Q(p + q, 2)
    assert t.q == 1 and (p - t) % 60 == 0
    tm = lambda h, mi: f"{h:02d}:{mi:02d}"
    T = lambda e: table([("Нислэг", "Flight")[e], ("Хөөрөх", "Departs")[e], ("Буух", "Lands")[e]], [["$A \\to B$", tm(*a[:2]), tm(*a[2:])], ["$B \\to A$", tm(*b[:2]), tm(*b[2:])]])
    return P(f"$A$, $B$ хот өөр цагийн бүсэд байрладаг. Хуваарьт хөөрөх, буух цагийг тухайн хотын цагаар бичдэг.{T(0)}Хоёр нислэг ижил хугацаа зарцуулж, хөөрсөн өдрөө буудаг. Нэг нислэг хэдэн минут үргэлжлэх вэ?", f"The cities $A$ and $B$ are in different time zones. The timetable gives each time in the local time of that city.{T(1)}Both flights take equally long and land on the day they depart. How many minutes does one flight last?",
             u(t, "минут", "minutes"), [(u(p, "минут", "minutes"), "local-time", ("Хоёр цаг өөр бүсийнх тул шууд хасаж болохгүй.", "The two times belong to different zones, so they cannot simply be subtracted.")), (u(q, "минут", "minutes"), "local-time", ("Хоёр цаг өөр бүсийнх тул шууд хасаж болохгүй.", "The two times belong to different zones, so they cannot simply be subtracted.")), (u(p + q, "минут", "minutes"), "halfway", ("Энэ нь хоёр нислэгийн нийт хугацаа.", "That is the time of both flights together."))],
             (f"Нислэг $t$ минут, цагийн зөрүү $z$ минут гэе. $t + z = {p}$, $t - z = {q}$. Нэмбэл $2t = {p + q}$, $t = {t}$.", f"Let a flight last $t$ minutes and the zones differ by $z$ minutes. $t + z = {p}$, $t - z = {q}$. Adding gives $2t = {p + q}$, so $t = {t}$."),
             ("Цагийн зөрүү нэг чиглэлд нэмэгдэж, нөгөө чиглэлд хасагдана.", "The time difference is added in one direction and taken away in the other."), [f"Eq({p} - {t}, {t} - {q})"])


def _gauge(cx, f, i):
    pts, ob = {f"o{i}": (cx, 0)}, [arc(f"o{i}", 2, 0, 180)]
    at = lambda r, w: (cx + r * math.cos(math.pi * (1 - w)), r * math.sin(math.pi * (1 - w)))
    for j in range(9):
        pts |= {f"s{i}{j}": at(1.75 if j % 4 else 1.55, j / 8), f"e{i}{j}": at(2, j / 8)}
        ob.append(seg(f"s{i}{j}", f"e{i}{j}"))
    for w, l in ((0, "0"), (0.5, "1/2"), (1, "1")):
        k = f"w{i}{int(w * 2)}"
        pts[k] = (at(2.3, w)[0], at(2.3, w)[1] - (0 if w == 0.5 else 0.05))
        ob.append(note(k, l))
    pts[f"n{i}"] = at(1.4, float(f))
    ob.append(seg(f"o{i}", f"n{i}", color="accent"))
    return pts, ob


@PF.kind("figure", 2, [(Q(3, 4), Q(1, 4), 48, 240), (Q(7, 8), Q(1, 2), 56, 300), (Q(1), Q(3, 8), 64, 500)])
def _(a, b, V, s):
    us = (a - b) * V
    v = us * 100 / s
    p1, o1 = _gauge(0, a, 0)
    p2, o2 = _gauge(6, b, 1)
    pts = {**p1, **p2, "c1": (0, -0.55), "c2": (6, -0.55)}
    f = lambda j: geo_fig(pts, [*o1, *o2, note("c1", ("гарахад", "at the start")[j]), note("c2", ("хүрэхэд", "on arrival")[j])], height=150)
    return P(f"Машины сав дүүрэн үедээ ${V}$ л түлштэй. Зурагт түлшний заалтыг аяллын эхэнд ба төгсгөлд харуулав. Машин ${s}$ км явжээ. $100$ км тутамд дунджаар хэдэн литр түлш зарцуулсан бэ?", f"The tank of a car holds ${V}$ L. The figure shows the fuel gauge at the start and at the end of a trip of ${s}$ km. How many litres per $100$ km did the car use on average?",
             u(v, "л", "L"), [(u(us, "л", "L"), "halfway", ("Энэ нь бүх замд зарцуулсан түлш.", "That is the fuel for the whole trip.")), (u(b * V * 100 / s, "л", "L"), "left-as-used", ("Саванд үлдсэн түлшийг зарцуулсан гэж үзжээ.", "The fuel left in the tank was taken as used.")), (u(a * V * 100 / s, "л", "L"), "part-missed", ("Үлдсэн түлшийг хасаагүй байна.", "The fuel that is left was not subtracted."))],
             (f"Зарцуулсан нь ${rat(a)} - {rat(b)} = {rat(a - b)}$ сав, ${rat(a - b)} \\cdot {V} = {us}$ л. ${us} \\div {s} \\cdot 100 = {v}$.", f"Used: ${rat(a)} - {rat(b)} = {rat(a - b)}$ of a tank, ${rat(a - b)} \\cdot {V} = {us}$ L. ${us} \\div {s} \\cdot 100 = {v}$."),
             ("Хуваарийн зэргэлдээ хоёр зураасын хоорондох зай савны ямар хэсгийг заах вэ?", "What part of a tank is one small step of the scale?"), [f"Eq({v}*Rational({s},100), ({S(a)} - {S(b)})*{V})"], fig=two(f))


@PF.kind("figure", 3, [(8, 5, 12, 2), (10, 6, 15, 3), (12, 5, 8, 4)])
def _(a, b, r, s):
    v = Q(a * b * r, s * 10)
    assert v.q == 1
    k = 0.45
    y = math.sqrt(s) * k
    pts = {**rect("r", 0, 0, a * k, b * k), **rect("t", a * k + 1.4, 0, a * k + 1.4 + y, y), "n1": (a * k / 2, b * k / 2), "n2": (a * k + 1.4 + y / 2, y + 0.85), "n3": (a * k + 1.4 + y / 2, y + 0.3)}
    f = lambda j: geo_fig(pts, [*sides("r", b=f"{a} {('м', 'm')[j]}", l=f"{b} {('м', 'm')[j]}"), *sides("t"), note("n1", ("дээвэр", "roof")[j]), note("n2", ("сав", "tank")[j]), note("n3", f"{s} {('м²', 'm²')[j]}")], height=170)
    return P(f"${r}$ мм бороо орсон гэдэг нь хэвтээ гадаргуу дээр ${r}$ мм зузаан ус буусан гэсэн үг. Зурагт хавтгай дээвэр, босоо ханатай савны ёроолыг дээрээс нь харуулав. Дээвэр дээр ${r}$ мм бороо орж, бүх ус нь саванд цугларав. Савны усны түвшин хэдэн см-ээр нэмэгдэх вэ?",
             f"A rainfall of ${r}$ mm means a layer of water ${r}$ mm deep on level ground. The figure shows a flat roof and the base of a tank with upright walls, seen from above. After a rainfall of ${r}$ mm on the roof, all its water ran into the tank. By how many centimetres does the level in the tank rise?",
             u(v, "см", "cm"), [(u(v * 10, "см", "cm"), "unit-of-answer", ("Энэ тоо мм-ээр гарсан. См болгоорой.", "That number is in mm. Change it to cm.")), (u(a * b * r, "см", "cm"), "volume", ("Энэ нь усны хэмжээ литрээр. Түвшнийг асуусан.", "That is the amount of water in litres. The level is asked.")), (u(Q(a * b, s), "см", "cm"), "part-missed", ("Энэ нь дээврийн талбай савны ёроолоос хэд дахин их болохыг заана. Борооны хэмжээг тооцоогүй.", "That tells how many times larger the roof is than the base. The rainfall is left out."))],
             (f"Дээврийн талбай ${a} \\cdot {b} = {a*b}$ м², савны ёроолоос ${rat(Q(a*b, s))}$ дахин их. Түвшин ${rat(Q(a*b, s))} \\cdot {r} = {v*10}$ мм $= {v}$ см.", f"The roof has an area of ${a} \\cdot {b} = {a*b}$ m², ${rat(Q(a*b, s))}$ times that of the base. The level rises ${rat(Q(a*b, s))} \\cdot {r} = {v*10}$ mm $= {v}$ cm."),
             ("Усны эзэлхүүн ижил. Ёроол нь хэд дахин бага бол ус төдий чинээ өндөр болно.", "The volume of water is the same. On a base that is several times smaller the water stands as many times higher."), [f"Eq({s}*Rational({v},100), {a}*{b}*Rational({r},1000))"], fig=two(f))


@PF.kind("modelling", 3, [(22, 4, 5000, 6, 7000), (26, 5, 6000, 8, 9000), (26, 3, 4000, 10, 12000)])
def _(N, a, p, b, q):
    best = min(((i * p + j * q), i, j) for i in range(30) for j in range(30) if i * a + j * b >= N)
    v, i, j = best
    assert [1 for x in range(30) for y in range(30) if x * a + y * b >= N and x * p + y * q == v] == [1] and i and j
    B, A_ = -(-N // b) * q, -(-N // a) * p
    T = lambda e: table([("Нэг боодолд", "In one pack")[e], ("Үнэ", "Price")[e]], [[(f"${a}$ дэвтэр", f"${a}$ notebooks")[e], f"${p}$₮"], [(f"${b}$ дэвтэр", f"${b}$ notebooks")[e], f"${big(q)}$₮"]])
    f = lambda x: m(big(x)) + "₮"
    return P(f"Дэвтрийг зөвхөн боодлоор нь зарна.{T(0)}Хамгийн багадаа ${N}$ дэвтэр хэрэгтэй бол хамгийн багадаа хэдэн төгрөг төлөх вэ?", f"Notebooks are sold in packs only.{T(1)}At least ${N}$ notebooks are needed. What is the least amount to pay, in tugriks?",
             f(v), [(f(B), "one-kind", (f"Зөвхөн ${b}$-ын боодол авчээ. Хоёр төрлийг хольж үзээрэй.".replace(f"${b}$-ын", W(b, "gen")), f"Only packs of ${b}$ were bought. Try mixing the two kinds.")), (f((N // b) * q), "not-enough", (f"Ийм мөнгөөр ${N // b * b}$ дэвтэр л авна.", f"That buys only ${N // b * b}$ notebooks.")), (f(A_), "one-kind", (f"Зөвхөн {W(a, 'gen')} боодол авчээ. Хоёр төрлийг хольж үзээрэй.", f"Only packs of ${a}$ were bought. Try mixing the two kinds.")), (f(v + p), "one-too-many", ("Нэг боодол илүү авчээ.", "One pack too many was bought.")), *([(f(Q(N * q, b)), "single-price", ("Нэг дэвтрийн үнээр бодсон байна. Дэвтрийг задгай зардаггүй.", "That uses the price of one notebook. They are not sold singly."))] if N * q % b == 0 else [])],
             (f"${b}$ дэвтэртэй ${j}$ боодол, ${a}$ дэвтэртэй ${i}$ боодол: ${b} \\cdot {j} + {a} \\cdot {i} = {a*i + b*j}$ дэвтэр, ${big(v)}$₮. Бусад боломжийг шалгахад бүгд илүү үнэтэй.", f"${j}$ {'pack' if j == 1 else 'packs'} of ${b}$ and ${i}$ {'pack' if i == 1 else 'packs'} of ${a}$: ${b} \\cdot {j} + {a} \\cdot {i} = {a*i + b*j}$ notebooks for ${big(v)}$₮. All the other ways turn out dearer."),
             (f"${b}$ дэвтэртэй боодлын тоог $0$-ээс эхлэн өөрчилж, үлдсэнийг ${a}$ дэвтэртэй боодлоор нөхөж үзээрэй.", f"Try each number of packs of ${b}$, starting from $0$, and fill the rest with packs of ${a}$."),
             [f"Eq({i}*{p} + {j}*{q}, {v})", f"Eq(Min({', '.join(str(y*q + max(0, -(-(N - y*b)//a))*p) for y in range(-(-N//b) + 1))}), {v})"])


# ---------------------------------------------------------------- G
G = Part("G", 2, ("Алдааг олж засах", "Find and correct the mistake"),
         ("Бодолт бүрд нэг алдаа бий. Асуусан зүйлийг зөвөөр нь бичээрэй.", "There is one mistake in every solution. Write the correct version of what is asked."),
         ("Нэгж, нарийвчлал, тооллогын алдааг олж засах.", "Find and correct mistakes with units, precision and counting."),
         ("Хариу бодит байдалд таарах уу? Нэгжүүд хураагдсан уу?", "Is the answer possible in real life? Did the units cancel?"))


@G.kind("find-the-mistake", 1, [(2, 30, 60), (1, 45, 80), (3, 15, 40)])
def _(h, mi, v):
    t, bad = h + Q(mi, 60), h + Q(mi, 100)
    return P(f"Автобус цагт ${v}$ км хурдтай ${h}$ цаг ${mi}$ минут явав. Тэмүүлэн замыг ${v} \\cdot {dec(bad)}$ гэж бодоод ${d(bad*v)}$ км гэжээ. Зөв хариуг олоорой.", f"A bus drove for ${h}$ {'hour' if h == 1 else 'hours'} ${mi}$ minutes at ${v}$ km/h. Temuulen worked out the distance as ${v} \\cdot {dec(bad)}$ and got ${d(bad*v)}$ km. Find the correct answer.",
             u(t * v, "км", "km"), [(u(bad * v, "км", "km"), "minutes-as-decimals", (f"${mi}$ минут нь цагийн ${dec(Q(mi, 100))}$ хэсэг биш. Нэг цаг $60$ минут.", f"${mi}$ minutes is not ${dec(Q(mi, 100))}$ of an hour. An hour has $60$ minutes.")), (u(h * v, "км", "km"), "part-missed", ("Минутыг орхижээ.", "The minutes are left out.")), (u((h + 1) * v, "км", "km"), "rounded-up", ("Минутыг бүтэн цаг болгож дээш тоймложээ.", "The minutes were rounded up to a whole hour."))],
             (f"${mi}$ минут $= \\frac{{{mi}}}{{60}} = {dec(Q(mi, 60))}$ цаг. ${v} \\cdot {dec(t)} = {t*v}$ км.", f"${mi}$ minutes $= \\frac{{{mi}}}{{60}} = {dec(Q(mi, 60))}$ hour. ${v} \\cdot {dec(t)} = {t*v}$ km."),
             (f"${mi}$ минут нь нэг цагийн ямар хэсэг вэ?", f"What part of an hour is ${mi}$ minutes?"), [f"Eq({v}*({h} + Rational({mi},60)), {t*v})"])


@G.kind("find-the-mistake", 2, [(12, 30, 20), (9, 30, 30), (15, 25, 20)])
def _(F_, p, q):
    v, bad = Q(F_ * 10000, p * q), Q(F_ * 100, p * q)
    assert v.q == 1
    return P(f"Талбай нь ${F_}$ м² шалыг ${p}$ см, ${q}$ см талтай хавтангаар завсаргүй бүрнэ. Дулмаа $1$ м²-ийг $100$ см² гэж үзээд хавтангийн тоог ${rat(bad)}$ гэж бодов. Хэдэн хавтан хэрэгтэй вэ?", f"A floor of ${F_}$ m² is covered without gaps by tiles with sides ${p}$ cm and ${q}$ cm. Dulmaa took $1$ m² to be $100$ cm² and got ${rat(bad)}$ as the number of tiles. How many tiles are needed?",
             n(v), [(n(bad), "area-factor", ("$1$ м² нь $100 \\cdot 100$ см².", "$1$ m² is $100 \\cdot 100$ cm².")), (n(10 * bad), "area-factor", ("$1$ м² нь $1000$ см² биш, $10\\,000$ см².", "$1$ m² is not $1000$ cm². It is $10\\,000$ cm².")), (n(p * q), "halfway", ("Энэ нь нэг хавтангийн талбай (см²).", "That is the area of one tile (cm²)."))],
             (f"${F_}$ м² $= {big(F_ * 10000)}$ см². ${big(F_ * 10000)} \\div ({p} \\cdot {q}) = {v}$.", f"${F_}$ m² $= {big(F_ * 10000)}$ cm². ${big(F_ * 10000)} \\div ({p} \\cdot {q}) = {v}$."),
             ("Талдаа $1$ м квадрат дотор $1$ см талтай хэдэн квадрат багтах вэ?", "How many squares of side $1$ cm fit into a square of side $1$ m?"), [f"Eq({v}*Rational({p},100)*Rational({q},100), {F_})"])


@G.kind("find-the-mistake", 2, [("2.5", 50, 10), ("1.2", 60, 6), ("0.8", 70, 5)])
def _(a, k, b):
    v = (b - Q(a)) * 1000 / k
    bad = (b - Q(a)) / k
    assert v.q == 1
    return P(f"Явган аялагч ${a}$ км явсны дараа минутад ${k}$ м хурдтай $t$ минут үргэлжлүүлэн явж, нийт ${b}$ км замыг туулав. $t$-г олохын тулд Ариун ${a} + {k}t = {b}$ тэгшитгэл зохиожээ. Алдааг нь засаад $t$-г олоорой.", f"After walking ${a}$ km a hiker went on for $t$ minutes at ${k}$ m a minute and covered ${b}$ km in all. To find $t$, Ariun wrote the equation ${a} + {k}t = {b}$. Correct the mistake and find $t$.",
             n(v), [(n(bad), "units-clash", ("Километр, метр хоёрыг нэг тэгшитгэлд нэмжээ.", "Kilometres and metres were added in one equation.")), (n(Q(b * 1000, k)), "part-missed", (f"Эхний ${a}$ км-ийг хасаагүй байна.", f"The first ${a}$ km were not subtracted.")), (n(bad * 100), "arith", ("$1$ км нь $100$ м биш, $1000$ м.", "$1$ km is not $100$ m. It is $1000$ m."))],
             (f"Бүгдийг метрээр бичнэ: ${big(int(Q(a)*1000))} + {k}t = {big(b*1000)}$. ${k}t = {d((b - Q(a))*1000)}$, $t = {v}$.", f"Write everything in metres: ${big(int(Q(a)*1000))} + {k}t = {big(b*1000)}$. ${k}t = {d((b - Q(a))*1000)}$, $t = {v}$."),
             ("Гишүүн бүрийн нэгжийг бичээрэй. Ижил байна уу?", "Write the unit of every term. Are they the same?"), [f"Eq({S(a)} + Rational({k},1000)*{v}, {b})"])


def ufr(a, x, b, y):
    return "\\frac{%s\\text{ %s}}{%s\\text{ %s}}" % (a, x, b, y)


CH = [("54", ("км/ц", "km/h"), ("м/с", "m/s"), 15, [("1000", "м", "1", "км", "m", "km"), ("1", "ц", "60", "мин", "h", "min"), ("60", "с", "1", "мин", "s", "min")], 3, 54000, 54 * Q(1000) / 3600),
      ("7.2", ("м³/ц", "m³/h"), ("л/с", "L/s"), 2, [("1000", "л", "1", "м³", "L", "m³"), ("60", "мин", "1", "ц", "min", "h"), ("1", "мин", "60", "с", "min", "s")], 2, 7200, Q(72, 10) * 1000 / 3600),
      ("3", ("м/с", "m/s"), ("км/ц", "km/h"), Q(54, 5), [("1", "км", "1000", "м", "km", "m"), ("60", "с", "1", "мин", "s", "min"), ("1", "ц", "60", "мин", "h", "min")], 3, Q(3, 1000), Q(3) * 3600 / 1000)]


@G.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    x, frm, to, v, fr, bad, res, chk = CH[i]
    pr = Q(x)
    for a, _, b, _, _, _ in fr:
        pr *= Q(a) / Q(b)
    assert pr == res and chk == v and [(Q(v) / Q(res)) in (Q(3600), Q(1, 3600))] == [True]
    T = lambda e: table([("№", "No.")[e], ("Бутархай", "Fraction")[e]], [[f"${j + 1}$", m(ufr(f[0], f[1] if e == 0 else f[4], f[2], f[3] if e == 0 else f[5]))] for j, f in enumerate(fr)])
    return P(f"Бат ${x}$ {frm[0]}-ийг {to[0]} болгох гэж гурван бутархайгаар үржүүлээд ${d(res)}$ гэсэн тоо гаргажээ.{T(0)}Нэг бутархай урвуу байна. Засаад, зөв хариуг {to[0]} нэгжээр олоорой.", f"To change ${x}$ {frm[1]} into {to[1]}, Bat multiplied by three fractions and got the number ${d(res)}$.{T(1)}One of the fractions is upside down. Turn it and find the correct answer in {to[1]}.",
             u(v, *to), [(u(res, *to), "factor-inverted", ("Энэ нь Батын гаргасан тоо.", "That is Bat's number.")), (u(Q(v) * 60 if i < 2 else Q(v) / 60, *to), "one-step", ("Цаг, минут, секундийн хооронд хоёр удаа хөрвүүлэх ёстой. Нэг нь дутжээ.", "Hours, minutes and seconds need two conversions. One is missing.")), (u(Q(v) / 60 if i < 2 else Q(v) * 60, *to), "one-too-many", ("$60$-аар нэг удаа илүү хөрвүүлжээ.", "The factor $60$ was used once too often."))],
             (f"${bad}$-р бутархайг эргүүлбэл " + " ба ".join(["км, ц, мин", "м³, ц, мин", "м, с, мин"][i:i + 1]) + f" хураагдана. Хариу ${d(v)}$ {to[0]}.", f"With fraction ${bad}$ turned over, " + ["km, h and min", "m³, h and min", "m, s and min"][i] + f" cancel. The answer is ${d(v)}$ {to[1]}."),
             ("Нэгжүүдийг хураагаарай. Хоёр удаа дээр, эсвэл хоёр удаа доор байгаа нэгжийг олоорой.", "Cancel the units. Find a unit that stands twice on top or twice below."),
             [f"Eq({S(x)}*{'Rational(1000,3600)' if i < 2 else 'Rational(3600,1000)'}, {S(v)})"])


def _posts(i):
    if i == 0:
        xs = [0, 1, 2, 5, 6]
        pts = {f"p{j}": (x, 0) for j, x in enumerate(xs)} | {f"q{j}": (x, 0.8) for j, x in enumerate(xs)}
        return geo_fig(pts, [seg(f"p{j}", f"q{j}") for j in range(5)] + [seg("p0", "p1", 3), seg("p1", "p2"), seg("p2", "p3", dashed=True), seg("p3", "p4")], height=110)
    if i == 1:
        pts, ob = {"o": (0, 0)}, [arc("o", 2, -30, 210, dashed=True), arc("o", 2, 210, 330)]
        for j, g in enumerate((225, 255, 285, 315)):
            c, s_ = math.cos(math.radians(g)), math.sin(math.radians(g))
            pts |= {f"p{j}": (1.85 * c, 1.85 * s_), f"q{j}": (2.25 * c, 2.25 * s_)}
            ob.append(seg(f"p{j}", f"q{j}"))
        pts["t"] = (2.5 * math.cos(math.radians(270)), 2.6 * math.sin(math.radians(270)))
        return geo_fig(pts, [*ob, note("t", 4)], height=180)
    xs = [1.9, 2.8, 5.2]
    pts = {**rect("a", 0, 0, 1, 1), **rect("b", 6.1, 0, 7.1, 1), "ra": (0.5, 1.6), "rb": (6.6, 1.6)} | {f"p{j}": (x, 0) for j, x in enumerate(xs)} | {f"q{j}": (x, 0.8) for j, x in enumerate(xs)}
    return geo_fig(pts, [*sides("a"), *sides("b"), seg("a3", "ra"), seg("ra", "a2"), seg("b3", "rb"), seg("rb", "b2"), seg("a1", "p0", 5), seg("p0", "p1"), seg("p1", "p2", dashed=True), seg("p2", "b0"), *[seg(f"p{j}", f"q{j}") for j in range(3)]], height=120)


POST = [(60, 3, 1, 0, ("${L}$ м шулуун зам дагуу, хоёр захаас нь эхлэн ${s}$ м тутамд шон босгоно.", "Posts are set every ${s}$ m along a straight road of ${L}$ m, with a post at each end."), ("Завсрын тооноос шон нэгээр олон: хоёр захад хоёуланд нь шон бий.", "There is one post more than there are gaps, because both ends have a post.")),
        (48, 4, 0, 1, ("Тойргийн урт нь ${L}$ м дугуй нуурыг тойруулан ${s}$ м тутамд шон босгоно.", "Posts are set every ${s}$ m all round a circular pond whose edge is ${L}$ m long."), ("Битүү шугамд шонгийн тоо завсрын тоотой тэнцүү.", "On a closed line there are as many posts as gaps.")),
        (45, 5, -1, 0, ("Хоёр байшингийн хооронд ${L}$ м зай бий. Байшингийн хананд шон босгохгүй, завсарт нь ${s}$ м тутамд шон босгоно.", "Two houses are ${L}$ m apart. Posts are set every ${s}$ m between them, with no posts at the walls."), ("Завсрын тооноос шон нэгээр цөөн: хоёр захад шон байхгүй.", "There is one post fewer than there are gaps, because the ends have no posts."))]


@G.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    L, s, e, pb, st, why = POST[i]
    g_ = L // s
    v, bad = g_ + e, g_ + pb
    f = lambda t: t.replace("{L}", str(L)).replace("{s}", str(s))
    say = f"${L} \\div {s} = {g_}$" if not pb else f"${L} \\div {s} + 1 = {bad}$"
    return P(f"{f(st[0])} Дорж {say} шон хэрэгтэй гэв. Энэ буруу. Хэдэн шон хэрэгтэй вэ? Хэмжээг м-ээр өгөв.", f"{f(st[1])} Dorj says that {say} posts are needed. This is wrong. How many posts are needed? The lengths are in metres.",
             n(v), [(n(bad), "gaps-counted", ("Энэ нь Доржийн буруу хариу. Битүү шугамд эхний ба сүүлийн шон давхцана.", "That is Dorj's wrong answer. On a closed line the first and the last post are the same.") if i == 1 else ("Энэ нь Доржийн буруу хариу. Захуудад юу болохыг хараарай.", "That is Dorj's wrong answer. Look at what happens at the ends.")), (n(g_ + (1 if e == -1 else 2)), "ends-added", [("Захын нэг шонг хоёр удаа тоолжээ.", "One of the end posts was counted twice."), ("Битүү шугамд захын шон гэж байхгүй.", "A closed line has no end posts."), ("Байшингийн хананд шон босгохгүй.", "No posts are set at the walls.")][i]), (n(g_ - 1 if e != -1 else g_ - 2), "one-too-few", ("Ингэвэл нэг завсар хэт урт болно. Бага тоогоор зурж шалгаарай.", "Then one gap would be too long. Draw a small case and check.")), (n(L), "length-as-count", ("Энэ нь урт, шонгийн тоо биш.", "That is the length, not the number of posts."))],
             (f"Завсрын тоо ${L} \\div {s} = {g_}$. {why[0]} Шонгийн тоо ${v}$.", f"The number of gaps is ${L} \\div {s} = {g_}$. {why[1]} So ${v}$ posts are needed."),
             ("Гурван завсартай жижиг жишээ зурж, шонг нь тоолоорой.", "Draw a small example with three gaps and count its posts."), [f"Eq({v - e}*{s}, {L})"], fig=_posts(i))


DIFF = [("23", "2", "1", "m", "Номтой хайрцгийн массыг $1$ кг хүртэл тоймлоход $23$ кг, хоосон хайрцгийнхыг мөн адил тоймлоход $2$ кг гарав. Номын жинхэнэ массыг $m$ кг гэе.", "The mass of a box with books, rounded to the nearest $1$ kg, is $23$ kg, and that of the empty box, rounded in the same way, is $2$ kg. Let the true mass of the books be $m$ kg."),
        ("850", "350", "10", "m", "Зөгийн балтай савны массыг $10$ г хүртэл тоймлоход $850$ г, хоосон савныхыг мөн адил тоймлоход $350$ г гарав. Зөгийн балын жинхэнэ массыг $m$ г гэе.", "The mass of a jar with honey, rounded to the nearest $10$ g, is $850$ g, and that of the empty jar, rounded in the same way, is $350$ g. Let the true mass of the honey be $m$ g."),
        ("2.5", "0.9", "0.1", "L", "Олсны уртыг $0.1$ м хүртэл тоймлоход $2.5$ м, түүнээс тайрсан хэсгийнхийг мөн адил тоймлоход $0.9$ м гарав. Үлдсэн хэсгийн жинхэнэ уртыг $L$ м гэе.", "The length of a rope, rounded to the nearest $0.1$ m, is $2.5$ m, and that of the piece cut off it, rounded in the same way, is $0.9$ m. Let the true length of the rest be $L$ m.")]


@G.kind("find-the-mistake", 3, [0, 1, 2])
def _(i):
    x, y, s, L, mn, en = DIFF[i]
    x, y, s = Q(x), Q(y), Q(s)
    h, v = s / 2, x - y
    iv = lambda a, b: f"${d(a)} < {L} < {d(b)}$"
    lo, hi = (x - h) - (y + h), (x + h) - (y - h)
    assert (lo, hi) == (v - s, v + s)
    return P(f"{mn} Болор {iv(v - h, v + h)} гэж бичжээ. Энэ буруу. ${L}$ ямар байж болохыг $a < {L} < b$ хэлбэрээр зөв бичээрэй.", f"{en} Bolor wrote {iv(v - h, v + h)}. This is wrong. Write correctly what ${L}$ can be in the form $a < {L} < b$.",
             iv(lo, hi), [(iv(v - h, v + h), "one-error", ("Энэ нь Болорын хариу. Хоёр хэмжилт хоёулаа тоймлосон тоо.", "That is Bolor's answer. Both of the measurements are rounded.")), (iv(v - 2 * s, v + 2 * s), "whole-unit", ("Хэмжилт бүрийн алдааг тоймлолтын бүтэн нэгжээр авчээ. Хагасыг нь авна.", "The whole rounding unit was used for each measurement. Take half of it.")), (iv(lo, v), "one-sided", ("Жинхэнэ ялгавар тоймлосон тоонуудын ялгавраас их ч байж болно.", "The true difference can be greater than the difference of the rounded numbers too."))],
             (f"Эхний хэмжилтийн жинхэнэ утга ${d(x - h)}$ ба ${d(x + h)}$, хоёр дахийнх ${d(y - h)}$ ба ${d(y + h)}$ хоёрын хооронд. Ялгаврын хязгаарууд ${d(x - h)} - {d(y + h)} = {d(lo)}$ ба ${d(x + h)} - {d(y - h)} = {d(hi)}$.", f"The true value of the first measurement lies between ${d(x - h)}$ and ${d(x + h)}$, that of the second between ${d(y - h)}$ and ${d(y + h)}$. The limits of the difference are ${d(x - h)} - {d(y + h)} = {d(lo)}$ and ${d(x + h)} - {d(y - h)} = {d(hi)}$."),
             ("Ялгавар хамгийн бага байхын тулд хасах тоо ямар байх ёстой вэ?", "What must the number that is subtracted be like for the difference to be least?"), [f"Eq(({S(x)} - {S(h)}) - ({S(y)} + {S(h)}), {S(lo)})", f"Eq(({S(x)} + {S(h)}) - ({S(y)} - {S(h)}), {S(hi)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Хэд хэдэн санаа нийлэх нь", "Several ideas together"),
         ("Үсэг эсвэл нэгж хураагдаж алга болж магадгүй. Эхлээд бүтцийг бичээрэй.", "A letter or a unit may cancel. Write the structure down first."),
         ("Нэгж, илэрхийлэл, тэгшитгэл, дүрсийг нэг бодлогод хослуулах.", "Combine units, expressions, equations and shapes in one problem."),
         ("Мэдэхгүй хэмжээгээ үсгээр тэмдэглээд, хариунд үлдэх эсэхийг нь хараарай.", "Name a length you do not know with a letter and see whether it stays in the answer."))


@H.kind("figure", 2, [(9, 6, 5, 8), (10, 5, 7, 6), (8, 8, 9, 5)])
def _(a, b, c, e):
    v = abs(a * b - c * e)
    k = 0.42
    ox, oy = a * k - 1.5, -0.9 if abs(e * k - 0.9 - b * k) > 0.3 else -1.6
    pts = {**rect("r", 0, 0, a * k, b * k), **rect("s", ox, oy, ox + c * k, oy + e * k), "tA": (0.45, b * k / 2 if b * k > 1 else 0.5), "tB": (ox + c * k - 0.4, oy + e * k / 2)}
    pts["tA"] = (a * k * 0.3, b * k * 0.5)
    pts["tB"] = (ox + c * k * 0.75, oy + 0.35)
    f = geo_fig(pts, [*sides("r", t=a, l=b), *sides("s", b=c, r=e), note("tA", "A"), note("tB", "B")], height=200)
    return P("$A$, $B$ хоёр тэгш өнцөгт цаас хэсэгчлэн давхарджээ. Хэмжээсийг см-ээр өгөв. Цаас тус бүрийн давхцаагүй хэсгийн талбай хоорондоо хэдэн см²-ээр зөрөх вэ?", "Two rectangular sheets $A$ and $B$ overlap in part. The lengths are in centimetres. By how many cm² do the parts of the two sheets that are not in the overlap differ in area?",
             u(v, "см²", "cm²"), [(u(a * b + c * e, "см²", "cm²"), "added", ("Талбайнуудыг нэмжээ. Зөрүүг асуусан.", "The areas were added. The difference is asked.")), (u(max(a * b, c * e), "см²", "cm²"), "halfway", ("Энэ нь нэг цаасны бүтэн талбай.", "That is the whole area of one sheet.")), (u(min(a * b, c * e), "см²", "cm²"), "halfway", ("Энэ нь нэг цаасны бүтэн талбай.", "That is the whole area of one sheet."))],
             (f"Давхцсан талбайг $x$ гэе. Давхцаагүй хэсгүүд нь ${a*b} - x$ ба ${c*e} - x$. Зөрүү нь ${max(a*b, c*e)} - {min(a*b, c*e)} = {v}$, $x$ хураагдана.", f"Let the overlap be $x$. The other parts are ${a*b} - x$ and ${c*e} - x$. They differ by ${max(a*b, c*e)} - {min(a*b, c*e)} = {v}$, and $x$ cancels."),
             ("Давхцсан хэсгийн талбайг $x$ гэж тэмдэглээд хоёр хэсгийг бичээрэй.", "Call the area of the overlap $x$ and write both parts."), [f"Eq(Abs(expand(({a}*{b} - x) - ({c}*{e} - x))), {v})"], fig=f)


@H.kind("figure", 2, [(50, 70), (40, 100), (65, 45)])
def _(a, b):
    c = 200 - a - b
    v = Q(c * 9, 10)
    A_, B_ = math.radians(a * 0.9), math.radians(b * 0.9)
    x = 5 * math.tan(B_) / (math.tan(A_) + math.tan(B_)) if b != 100 else 5
    y = x * math.tan(A_)
    pts = {"A": (0, 0), "B": (5, 0), "C": (x, y), "u": (1.45, 0.3), "w": (3.5, 0.3)}
    f = lambda j: geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "A"), dict(kind="angle", at="A", **{"from": "B", "to": "C"}), note("u", f"{a} {('гон', 'gon')[j]}"), dict(kind="angle", at="B", **{"from": "A", "to": "C"}, right=False), note("w", f"{b} {('гон', 'gon')[j]}")], show="ABC", height=190)
    return P("Газрын хэмжилтэд өнцгийг «гон» нэгжээр хэмждэг. Тэгш өнцөг яг $100$ гон. Зураг дээрх гурвалжны $C$ өнцөг хэдэн градус вэ?", "Surveyors measure angles in a unit called the gon. A right angle is exactly $100$ gon. How many degrees is angle $C$ of the triangle in the figure?",
             f"${d(v)}^\\circ$", [(f"${c}^\\circ$", "unit-of-answer", ("Энэ тоо гоноор гарсан. Градус болгоорой.", "That number is in gon. Change it to degrees.")), (f"${180 - a - b}^\\circ$", "units-clash", ("$180^\\circ$-аас гоноор өгсөн өнцгийг хасжээ.", "Angles in gon were subtracted from $180^\\circ$.")), (f"${d(Q((a + b) * 9, 10))}^\\circ$", "halfway", ("Энэ нь $A$ ба $B$ өнцгийн нийлбэр.", "That is the sum of the angles $A$ and $B$."))],
             (f"$180^\\circ$ нь $200$ гон. $C = 200 - {a} - {b} = {c}$ гон. $1$ гон нь $0.9^\\circ$ тул ${c} \\cdot 0.9 = {d(v)}^\\circ$.", f"$180^\\circ$ is $200$ gon. $C = 200 - {a} - {b} = {c}$ gon. As $1$ gon is $0.9^\\circ$, ${c} \\cdot 0.9 = {d(v)}^\\circ$."),
             ("Гурвалжны өнцгүүдийн нийлбэр хэдэн гон вэ?", "How many gon do the angles of a triangle add up to?"), [f"Eq(Rational({a}*9,10) + Rational({b}*9,10) + {S(v)}, 180)"], fig=two(f))


HOW = [
    ("Хоёр хэрчмийн уртыг тус бүрд нь бүхэл метр болгож тоймлоод нэмнэ. Дараа нь жинхэнэ уртуудыг нэмээд нэг удаа тоймлоно. Хоёр хариу тэнцүү гарна.", "The lengths of two segments are each rounded to a whole metre and then added. Then the true lengths are added and rounded once. The two results are equal.", "s",
     ("$2.1$ м ба $3.2$ м-ийн хувьд хоёр хариу $5$. $2.4$ м ба $3.4$ м-ийн хувьд $5$ ба $6$.", "For $2.1$ m and $3.2$ m both results are $5$. For $2.4$ m and $3.4$ m they are $5$ and $6$."),
     ["Eq(floor(Rational(21,10)+Rational(1,2)) + floor(Rational(32,10)+Rational(1,2)), floor(Rational(53,10)+Rational(1,2)))", "Eq(floor(Rational(24,10)+Rational(1,2)) + floor(Rational(34,10)+Rational(1,2)) + 1, floor(Rational(58,10)+Rational(1,2)))"]),
    ("Хөдөлж буй биеийн хурдыг км/ц-ээр, дараа нь м/с-ээр илэрхийлэв. Хоёр дахь тоо эхнийхээсээ их гарна.", "The speed of a moving body is written in km/h and then in m/s. The second number is greater than the first.", "n",
     ("Хоёр дахь тоо эхнийхийг $3.6$-д хуваасантай тэнцүү тул үргэлж бага гарна.", "The second number is the first divided by $3.6$, so it always comes out smaller."), ["Eq(Rational(1000,3600), 1/Rational(36,10))", "Rational(1000,3600) < 1"]),
    ("Тэгш өнцөгтийн талуудыг см-ээр биш, мм-ээр илэрхийлэв. Талбайг заах тоо $100$ дахин, периметрийг заах тоо $10$ дахин ихэснэ.", "The sides of a rectangle are written in mm instead of cm. The number for its area becomes $100$ times as great and the number for its perimeter $10$ times as great.", "a",
     ("Талууд $10a$, $10b$ болно. $10a \\cdot 10b = 100ab$, $2(10a + 10b) = 10 \\cdot 2(a + b)$.", "The sides become $10a$ and $10b$. $10a \\cdot 10b = 100ab$ and $2(10a + 10b) = 10 \\cdot 2(a + b)$."), ["Eq(expand((10*a)*(10*b) - 100*a*b), 0)", "Eq(expand(2*(10*a+10*b) - 10*2*(a+b)), 0)"]),
]
WD = {"a": ("үргэлж", "always"), "s": ("заримдаа", "sometimes"), "n": ("хэзээ ч үгүй", "never")}


@H.kind("conceptual", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, ck = HOW[i]
    no = {"a": ("Энэ дүгнэлт үргэлж биелдэггүй. Эсрэг жишээ хайгаарай.", "The claim does not always hold. Look for a counterexample.") if k == "s" else ("Нэг хурдыг хоёр нэгжээр бичээд шалгаарай.", "Write one speed in both units and check."),
          "s": ("Ганц тохиолдол биш, ерөнхий үсгээр шалгаарай.", "Do not test single cases only. Check it with letters."),
          "n": ("Энэ дүгнэлт биелэх жишээ бий. Энгийн тоогоор шалгаарай.", "There are cases in which the claim holds. Try simple numbers.")}
    wr = [(WD[z], "always-never", no[z]) for z in "asn" if z != k] + [(("мэдэх боломжгүй", "it cannot be known"), "always-never", ("Хоёр жишээ авахад л шийдэгдэнэ.", "Two examples are enough to settle it.") if k == "s" else ("Нэгжийн холбоогоор шийдэж болно.", "The relation of the units settles it."))]
    return P(f"{mn} Энэ дүгнэлт хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн үгийн нэгийг бичээрэй.", f"{en} How often is this true? Write one of the words “always”, “sometimes”, “never”.",
             WD[k], wr, why, ("Хоёр өөр жишээ авч шалгаарай. Дараа нь үсгээр бичиж үзээрэй.", "Check two different examples. Then try it with letters."), ck)


@H.kind("figure", 3, [("1", 5), ("2", 3), ("0.5", 8)])
def _(w, k):
    v = 2 * Q(w) * k
    a, r1, r2 = 3.6, 1.1, 1.75
    pts = {"p": (0, 0), "q": (a, 0)}
    ob = [arc("p", r1, 90, 270), arc("q", r1, -90, 90), arc("p", r2, 90, 270), arc("q", r2, -90, 90)]
    for j, r in enumerate((r1, r2)):
        pts |= {f"u{j}": (0, r), f"v{j}": (a, r), f"x{j}": (0, -r), f"y{j}": (a, -r)}
        ob += [seg(f"u{j}", f"v{j}"), seg(f"x{j}", f"y{j}")]
    pts |= {"g1": (a / 2, r1), "g2": (a / 2, r2), "t1": (a / 2 + 0.62, (r1 + r2) / 2)}
    f = lambda j: geo_fig(pts, [*ob, seg("g1", "g2"), note("t1", f"{w} {('м', 'm')[j]}")], height=180)
    pi_ = lambda q: "\\pi" if q == 1 else f"{d(q)}\\pi"
    return P(f"Гүйлтийн зам хоёр шулуун хэсэг, хоёр хагас тойргоос бүтнэ. Гадна зам дотор замаас бүх газраа ${w}$ м зайтай. Анужин гадна замаар, Билгүүн дотор замаар тус бүр ${k}$ тойрог гүйв. Анужин хэдэн метр илүү гүйсэн бэ? Хариунд $\\pi$-г үлдээгээрэй.", f"A running track is made of two straight parts and two half circles. The outer lane is ${w}$ m from the inner lane everywhere. Anujin on the outer lane and Bilguun on the inner one each ran ${k}$ laps. How many metres more did Anujin run? Leave $\\pi$ in the answer.",
             (f"${pi_(v)}$ м", f"${pi_(v)}$ m"), [((f"${pi_(v / 2)}$ м", f"${pi_(v / 2)}$ m"), "radius-diameter", ("Хоёр хагас тойрог нийлээд бүтэн тойрог болно. Тойргийн урт $2\\pi r$.", "The two half circles make a whole circle. Its length is $2\\pi r$.")), ((f"${pi_(2 * Q(w))}$ м", f"${pi_(2 * Q(w))}$ m"), "one-lap", ("Энэ нь нэг тойргийн зөрүү.", "That is the difference in one lap.")), ((f"${d(v)}$ м", f"${d(v)}$ m"), "pi-missed", ("$\\pi$-г орхижээ.", "The $\\pi$ is left out."))],
             (f"Дотор радиусыг $r$ гэе. Шулуун хэсгүүд тэнцүү. Нэг тойргийн зөрүү $2\\pi(r + {w}) - 2\\pi r = {pi_(2*Q(w))}$, $r$ хураагдана. ${k}$ тойрогт ${pi_(v)}$ м.", f"Let the inner radius be $r$. The straight parts are equal. In one lap the difference is $2\\pi(r + {w}) - 2\\pi r = {pi_(2*Q(w))}$, and $r$ cancels. In ${k}$ laps it is ${pi_(v)}$ m."),
             ("Радиус өгөөгүй. Түүнийг $r$ гэж тэмдэглээд хоёр тойргийн уртыг бичээрэй.", "The radius is not given. Call it $r$ and write the lengths of the two laps."), [f"Eq(simplify({k}*(2*pi*(r + {S(w)}) - 2*pi*r) - {S(v)}*pi), 0)"], fig=two(f))


@H.kind("multi-step", 3, [(40, 20, "10.5"), (30, 20, "11"), (50, 20, "9")])
def _(a, b, t):
    k = Q(t) / 10
    v = a * b * k * k
    return P(f"$10$ м гэж бодож байсан олсоор тэгш өнцөгт газрыг хэмжихэд ${a}$ м, ${b}$ м гарчээ. Дараа нь шалгахад олс үнэндээ ${t}$ м урт байв. Газрын жинхэнэ талбайг олоорой.", f"A rectangular plot was measured with a rope thought to be $10$ m long, and its sides came out as ${a}$ m and ${b}$ m. Later the rope turned out to be ${t}$ m long. Find the true area of the plot.",
             u(v, "м²", "m²"), [(u(a * b * k, "м²", "m²"), "area-factor", ("Зөвхөн нэг талыг зассан байна. Хоёр талыг хоёуланг нь энэ олсоор хэмжсэн.", "Only one side was corrected. Both sides were measured with this rope.")), (u(a * b, "м²", "m²"), "rounded-as-exact", ("Энэ нь буруу хэмжээсээр бодсон талбай.", "That is the area from the wrong measurements.")), (u(a * b * (2 - k) ** 2, "м²", "m²"), "direction", ("Засварыг эсрэг тийш хийжээ. Олс нь уртыг хэдэн удаа хэмжсэнийг бодоорой.", "The correction goes the wrong way. Think how many times the rope was laid down."))],
             (f"Талууд ${a//10}$ ба ${b//10}$ олс. Жинхэнэ хэмжээ ${a//10} \\cdot {t} = {d(a//10*Q(t))}$ м, ${b//10} \\cdot {t} = {d(b//10*Q(t))}$ м. Талбай ${d(v)}$ м².", f"The sides are ${a//10}$ and ${b//10}$ ropes. They are really ${a//10} \\cdot {t} = {d(a//10*Q(t))}$ m and ${b//10} \\cdot {t} = {d(b//10*Q(t))}$ m. The area is ${d(v)}$ m²."),
             ("Тал бүрд олс хэдэн удаа багтсаныг олоорой.", "Find how many ropes long each side is."), [f"Eq({a//10}*{S(t)} * ({b//10}*{S(t)}), {S(v)})"])


@H.kind("figure", 3, [(300, 10, 25, 5, 40), (400, 8, 20, 4, 32), (450, 12, 30, 6, 48)])
def _(B_, t1, t2, st, xm):
    t3 = t1 + t2
    sp_ = Q(B_, t2)
    v = sp_ * t1
    assert v.q == 1 and v < B_ and sp_ * t3 == B_ + v and 10 <= sp_ <= 25
    f = lambda e: plane(x=(0, xm), y=(0, 1), xStep=st, yStep=0.5, data=True, xLabel=("t, с", "t, s")[e], yLabel=("хэсэг", "part")[e], paths=[[(0, 0), (t1, 1), (t2, 1), (t3, 0)]])
    return P(f"Галт тэрэг ${B_}$ м урт гүүрээр тогтмол хурдтай гарав. График нь галт тэрэгний ямар хэсэг гүүрэн дээр байгааг харуулна. $1$ гэдэг нь галт тэрэг бүтнээрээ гүүрэн дээр байна гэсэн үг. Галт тэрэг хэдэн метр урт вэ?", f"A train crossed a bridge ${B_}$ m long at a constant speed. The graph shows what part of the train is on the bridge. The value $1$ means that the whole train is on it. How many metres long is the train?",
             u(v, "м", "m"), [(u(Q(B_ * t1, t3), "м", "m"), "whole-time", (f"${t3}$ секундэд галт тэрэг гүүрийн уртаас илүү зам туулна. Урд үзүүр нь гүүрнээс хэзээ гарахыг хараарай.", f"In ${t3}$ s the train goes farther than the length of the bridge. See when its front leaves the bridge.")), (u(Q(B_ * t1, t2 - t1), "м", "m"), "flat-part", ("Графикийн хэвтээ хэсэгт урд үзүүр гүүрийн зөвхөн үлдсэн хэсгийг туулна.", "During the level part of the graph the front covers only the rest of the bridge.")), (u(sp_, "м", "m"), "halfway", ("Энэ тоо нь хурд (м/с). Уртыг асуусан.", "That number is the speed (m/s). The length is asked."))],
             (f"${t2}$ секундийн дараа галт тэрэг гүүрнээс гарч эхэлсэн тул урд үзүүр нь ${t2}$ секундэд ${B_}$ м туулжээ. Хурд ${B_} \\div {t2} = {sp_}$ м/с. Галт тэрэг ${t1}$ секундэд бүтнээрээ гүүрэн дээр гарсан тул урт нь ${sp_} \\cdot {t1} = {v}$ м.", f"After ${t2}$ s the train starts to leave the bridge, so its front has gone ${B_}$ m in ${t2}$ s. The speed is ${B_} \\div {t2} = {sp_}$ m/s. The whole train came onto the bridge in ${t1}$ s, so its length is ${sp_} \\cdot {t1} = {v}$ m."),
             ("Галт тэрэгний урд үзүүр хэзээ гүүрэнд орж, хэзээ гүүрнээс гарсан бэ?", "When did the front of the train come onto the bridge and when did it leave it?"), [f"Eq(Rational({B_},{t2})*{t3}, {B_} + {v})"], fig=two(f))


# ---------------------------------------------------------------- Challenge
X = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Урт тооцооноос өмнө товч зам хайгаарай.", "Look for a short way before any long calculation."),
         ("Нэгж ба бүтцийн санааг шинэ нөхцөлд хэрэглэх.", "Use the ideas of units and structure in a new situation."),
         ("Нэгжийг үсэг мэт хувиргаж, тэгш хэмтэй илэрхийллүүдийг нэмж үзээрэй.", "Handle units like letters, and try adding expressions that look alike."))


@X.kind("multi-step", 4, [(12, 4), (20, 5), (15, 10)])
def _(a, b):
    v = Q(a * b, 2 * (a + b))
    return P(f"Тэгш өнцөгт талбайн талууд ${a}$ м, ${b}$ м. Талбайг м²-ээр, периметрийг м-ээр заах хоёр тоо өөр. Уртын шинэ нэгж авбал энэ хоёр тоо тэнцүү болно. Шинэ нэгж хэдэн метр вэ?", f"A rectangular field has sides of ${a}$ m and ${b}$ m. The number for its area in m² and the number for its perimeter in m are different. With a new unit of length the two numbers become equal. How many metres long is the new unit?",
             u(v, "м", "m"), [(u(1 / v, "м", "m"), "ratio-inverted", ("Харьцааг эсрэгээр нь авчээ. Нэгжээ шалгаарай.", "The ratio is the wrong way round. Test the unit.")), (u(2 * v, "м", "m"), "half-perimeter", ("Периметрийн хагасыг авчээ.", "Half of the perimeter was used.")), (u(abs(a * b - 2 * (a + b)), "м", "m"), "difference", ("Энэ нь хоёр тооны зөрүү.", "That is the difference of the two numbers."))],
             (f"Шинэ нэгж $k$ м бол периметрийн тоо $\\frac{{{2*(a+b)}}}{{k}}$, талбайн тоо $\\frac{{{a*b}}}{{k^2}}$. Тэнцүүлээд $k^2$-аар үржүүлбэл ${2*(a+b)}k = {a*b}$, $k = {d(v)}$.", f"If the new unit is $k$ m, the perimeter is $\\frac{{{2*(a+b)}}}{{k}}$ units and the area $\\frac{{{a*b}}}{{k^2}}$ square units. Set them equal and multiply by $k^2$: ${2*(a+b)}k = {a*b}$, $k = {d(v)}$."),
             ("Шинэ нэгж $k$ м бол талууд хэдэн нэгж болох вэ?", "If the new unit is $k$ m, how many units long are the sides?"), [f"Eq(({a}/({S(v)}))*({b}/({S(v)})), 2*({a}/({S(v)}) + {b}/({S(v)})))"])


@X.kind("figure", 4, [(14, 18, 20), (16, 20, 24), (18, 22, 28)])
def _(p, q, r):
    s = Q(p + q + r, 4)
    # front: w + h = p/2; side: depth + h = q/2; top: w + depth = r/2
    w_, h_, dp = s - Q(q, 2), s - Q(r, 2), s - Q(p, 2)
    assert min(w_, h_, dp) > 0 and all(t.q == 1 for t in (w_, h_, dp))
    V = w_ * h_ * dp
    W_, H_, D_ = float(w_), float(h_), float(dp)
    vx, vy = D_ * 0.42, D_ * 0.34
    pts = {**rect("f", 0, 0, W_, H_), "g1": (W_ + vx, vy), "g2": (W_ + vx, H_ + vy), "g3": (vx, H_ + vy), "n1": (W_ / 2, H_ / 2), "n2": (W_ + vx / 2, H_ / 2 + vy / 2), "n3": (W_ / 2 + vx / 2, H_ + vy / 2)}
    fig = geo_fig(pts, [*sides("f"), seg("f1", "g1"), seg("g1", "g2"), seg("g2", "f2"), seg("g2", "g3"), seg("g3", "f3"), note("n1", p), note("n2", q), note("n3", r)], height=200)
    return P("Тэгш өнцөгт параллелепипедийн гурван талс дээр тухайн талсын периметрийг см-ээр бичжээ. Эзэлхүүнийг олоорой.", "On three faces of a rectangular box the perimeter of that face is written, in centimetres. Find the volume of the box.",
             u(V, "см³", "cm³"), [(u(p + q + r, "см³", "cm³"), "edges-sum", ("Энэ нь бүх ирмэгийн уртын нийлбэр (см).", "That is the total length of all the edges (cm).")), (u(Q(p * q * r, 8), "см³", "cm³"), "halves-multiplied", ("Периметрийн хагас нь нэг ирмэг биш, хоёр ирмэгийн нийлбэр.", "Half of a perimeter is the sum of two edges, not one edge.")), (u(2 * (w_ * h_ + h_ * dp + w_ * dp), "см³", "cm³"), "surface", ("Энэ нь гадаргуугийн талбайн тоо.", "That is the number of the surface area."))],
             (f"Хоёр ирмэгийн нийлбэрүүд ${p//2}$, ${q//2}$, ${r//2}$. Бүгдийг нэмбэл гурван ирмэгийн нийлбэрийг хоёр дахин авсан тоо гарах тул гурван ирмэгийн нийлбэр ${s}$. Ирмэгүүд ${s} - {p//2} = {dp}$, ${s} - {q//2} = {w_}$, ${s} - {r//2} = {h_}$. Эзэлхүүн ${dp} \\cdot {w_} \\cdot {h_} = {V}$ см³.", f"The sums of two edges are ${p//2}$, ${q//2}$ and ${r//2}$. Together they count each of the three edges twice, so the three edges add up to ${s}$. The edges are ${s} - {p//2} = {dp}$, ${s} - {q//2} = {w_}$ and ${s} - {r//2} = {h_}$. The volume is ${dp} \\cdot {w_} \\cdot {h_} = {V}$ cm³."),
             ("Периметрүүдийн хагасыг нэмээд, ирмэг бүр хэдэн удаа орсныг тоолоорой.", "Add the halves of the perimeters and count how often each edge comes in."), [f"Eq(2*({w_} + {h_}), {p})", f"Eq(2*({dp} + {h_}), {q})", f"Eq(2*({w_} + {dp}), {r})", f"Eq({w_}*{h_}*{dp}, {V})"], fig=fig)


UX = [(("м³/с²", "m³/s²"), 3, 2, (1, 2)), (("м/с²", "m/s²"), 1, 2, (-1, 2)), (("м²/с³", "m²/s³"), 2, 3, (-1, 3))]


@X.kind("reverse", 4, [0, 1, 2])
def _(i):
    un, a, b, (p, q) = UX[i]
    assert (p + q, q) == (a, b)
    f = lambda x, y: f"$({x},\\ {y})$"
    return P(f"$X = r^p v^q$ томьёонд $r$ нь метрээр, $v$ нь м/с-ээр хэмжигдэж, $X$ нь {un[0]} нэгжтэй гардаг. $(p,\\ q)$ бүхэл тоон хосыг олоорой.", f"In the formula $X = r^p v^q$, $r$ is in metres, $v$ is in m/s, and $X$ comes out in {un[1]}. Find the pair of integers $(p,\\ q)$.",
             f(p, q), [(f(a, b), "metres-in-both", ("$v$-ийн нэгжид ч метр орсон. Түүнийг тооцоогүй байна.", "There are metres in the unit of $v$ too. They were not counted.")), (f(p, -q), "sign", ("Секунд нь $v$-ийн хуваарьт байгаа. $q$-ийн тэмдгийг дахин бодоорой.", "The second is already in the denominator of $v$. Think again about the sign of $q$.")), (f(a + b, b), "sign", ("Метрийн илтгэгч $p + q$. $q$-г хасах ёстой, нэмжээ.", "The power of the metre is $p + q$. $q$ must be subtracted, not added."))],
             (f"Нэгжээр нь: м$^p \\cdot \\left(\\frac{{\\text{{м}}}}{{\\text{{с}}}}\\right)^q$. Секундээс $q = {b}$. Метрээс $p + q = {a}$, иймд $p = {p}$.", f"In units: m$^p \\cdot \\left(\\frac{{\\text{{m}}}}{{\\text{{s}}}}\\right)^q$. The seconds give $q = {b}$. The metres give $p + q = {a}$, so $p = {p}$."),
             ("Секундийн илтгэгчээс эхлээрэй. Секунд зөвхөн $v$-д бий.", "Start with the power of the second. Only $v$ has seconds in it."), [f"Eq(simplify(r**({p})*(r/t)**({q}) - r**({a})/t**({b})), 0)"])


@X.kind("figure", 4, [(1,), (2,), (10,)])
def _(s):
    ans = "a + b" if s == 1 else f"{s}a + {s}b"
    h_ = Q(s, 2)
    hh = "\\frac{1}{2}" if s == 1 else str(h_)
    wr = [(m("2a + 2b") if s == 1 else m(f"{2*s}a + {2*s}b"), "full-step", ("Тал бүрийн алдаа тоймлох нэгжийн хагасаас ихгүй. Бүтнээр нь авчээ.", "The error in a side is at most half of the rounding unit. The whole unit was used.")),
          (m(str(s * s)), "terms-missed", ("$a$, $b$-тэй гишүүд хураагдахгүй. Хаалтыг бүрэн нээгээрэй.", "The terms with $a$ and $b$ do not cancel. Open the brackets fully.")),
          (m(f"\\frac{{a + b}}{{2}}") if s == 1 else m("a + b") if s == 2 else m("5a + 5b"), "one-side", ("Энэ нь $M - m$ ялгаврын зөвхөн хагас нь.", "That is only half of the difference $M - m$."))]
    return P(f"Тэгш өнцөгтийн талуудыг ${s}$ см хүртэл тоймлоход $a$ см, $b$ см гарав. Жинхэнэ талбай $m$ см²-ээс $M$ см² хүртэлх завсарт оршино. Ийм хамгийн явцуу завсрын хувьд $M - m$-ийг $a$, $b$-ээр илэрхийлж, хаалтгүй бичээрэй.", f"The sides of a rectangle, rounded to the nearest ${s}$ cm, are $a$ cm and $b$ cm. The true area lies between $m$ cm² and $M$ cm². For the narrowest such interval write $M - m$ in terms of $a$ and $b$, without brackets.",
             m(ans), wr,
             (f"$M = \\left(a + {hh}\\right)\\left(b + {hh}\\right)$, $m = \\left(a - {hh}\\right)\\left(b - {hh}\\right)$. Хаалтыг нээж хасахад $ab$ ба тогтмол гишүүн хураагдаж, ${ans}$ үлдэнэ.", f"$M = \\left(a + {hh}\\right)\\left(b + {hh}\\right)$ and $m = \\left(a - {hh}\\right)\\left(b - {hh}\\right)$. When the brackets are opened and subtracted, $ab$ and the constant cancel and ${ans}$ is left."),
             ("Тал бүр хамгийн ихдээ, хамгийн багадаа хэд байж болохыг бичээрэй.", "Write the greatest and the least that each side can be."), [f"Eq(expand((a+{S(h_)})*(b+{S(h_)}) - (a-{S(h_)})*(b-{S(h_)}) - ({s}*a+{s}*b)), 0)"],
             fig=geo_fig(rect("r", 0, 0, 4.6, 2.6), sides("r", b="a", r="b"), height=150))


PARTS = [A, B, C, D, PE, PF, G, H, X]
