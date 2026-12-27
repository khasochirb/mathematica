# -*- coding: utf-8 -*-
"""Integrated Math 2 · Quadratic functions.

Skill: read a parabola (axis, vertex, crossings, width) from its graph, a table
or any of its three forms, move and stretch it, and tell quadratic growth from
linear and exponential growth.
What goes wrong: the sign inside a bracket, the axis given for the vertex, a
forgotten factor a, widths ordered by a instead of its size, a shift made
before the stretch, any fast growth called quadratic (or exponential).
Can do it: find the quadratic hidden in a drawing, a tiling, a sum or a story,
pick the form or the symmetry that answers at once, and say which kind of
growth wins in the end.
Zeros come from a factored form or a graph: solving is the next unit.
"""
import re
import sympy as sp

from bank_kit import WHY, F, P, Part, Q, S, W, br, curve, dec, geo_fig, lin, note, ang, par, plane, polygon, pt, rat, seg, sg, table
from graph_kit import gf

UNIT, PREFIX = "quadratic-functions", "im2-qf"
TITLE = ("Квадрат функц", "Quadratic Functions")
BLURB = ("Парабол ба түүний орой, квадрат функцийн гурван хэлбэр ба тус бүр юуг харуулдаг, квадрат өсөлтийг шугаман ба илтгэгч өсөлттэй жиших.",
         "The parabola and its vertex, the three forms and what each reveals, and quadratic against linear and exponential growth.")
MASTERY = {
    "skill": ("Параболын тэнхлэг, орой, огтлолцох цэгийг график, хүснэгт, гурван хэлбэрийн алинаас нь ч уншиж, параболыг зөөж сунгаж, квадрат өсөлтийг бусад өсөлтөөс ялгана.",
              "Read the axis, vertex and crossings of a parabola from a graph, a table or any of its three forms, move and stretch it, and tell quadratic growth from other growth."),
    "mistakes": [
        ("Хаалтан доторх тэмдгийг эргүүлэхээ мартах.", "Forgetting that the sign inside a bracket is reversed."),
        ("Тэгш хэмийн тэнхлэгийг орой гэж хариулах.", "Giving the axis of symmetry when the vertex is asked for."),
        ("$x$ тэнхлэгтэй огтлолцох цэгүүдээс тэгшитгэл бичихдээ $a$-г мартах.", "Forgetting $a$ when an equation is written from the $x$-intercepts."),
        ("Параболын өргөнийг $a$-гийн хэмжээгээр биш, $a$-гаар нь жиших.", "Comparing widths by $a$ instead of by its size $|a|$."),
        ("Босоо шилжилтийг сунгалтаас өмнө хийгээд хэвээр үлдэнэ гэж бодох.", "Shifting before the stretch and expecting the shift to stay the same."),
        ("Хурдан өсөж байгаа хүснэгт бүрийг нэг төрлийн функц гэж үзэх.", "Taking every table that grows fast for the same kind of function."),
    ],
    "canDo": ("Зураг, хавтан, нийлбэр, өгүүлбэрт нуугдсан квадрат функцийг олж, асуултад шууд хариулах хэлбэр эсвэл тэгш хэмийг ашиглаж, ямар өсөлт эцэст нь давахыг хэлнэ.",
              "Find the quadratic hidden in a drawing, a tiling, a sum or a story, use the form or the symmetry that answers at once, and say which growth wins in the end."),
}
WHY.update({
    "inside-sign": ("Хаалтан доторх тэмдэг эсрэгээр уншигдана: $(x + 3)^2$ нь $x = -3$ үед тэг болно.", "The sign inside a bracket is read the other way: $(x + 3)^2$ is zero at $x = -3$."),
    "halfway": ("Энэ нь завсрын үр дүн. Асуултыг дахин уншаарай.", "That is a result on the way. Read the question again."),
    "arith": ("Тооцоонд алдаа гарсан байна. Дахин шалгаарай.", "There is a slip in the working. Check it again."),
    "a-forgotten": ("$a$ коэффициентийг тооцоогүй байна.", "The coefficient $a$ is left out."),
    "sign": ("Тэмдгийг дахин шалгаарай.", "Check the sign again."),
    "letters": ("Нэг бүрчлэн дахин шалгаарай: хаалт нээвэл $x^2$-ын өмнө ямар тоо гарах вэ?", "Check them one by one: what number stands before $x^2$ when the brackets are opened?"),
    "example": ("Хэд хэдэн парабол зурж шалгаарай.", "Draw several parabolas and check."),
    "zero-in": ("Функц бүрд $x = 0$-ийг орлуулж дахин бодоорой.", "Put $x = 0$ into every function and work it out again."),
    "linear": ("Алхам бүрийн өсөлт тогтмол гэж үзжээ. Квадрат функцийн өсөлт өөрөө өөрчлөгдөнө.", "This takes the growth in every step as constant. The growth of a quadratic function changes."),
    "doubling": ("Илтгэгч функц шиг үржүүлжээ.", "This multiplies, as for an exponential function."),
})
X = sp.symbols("x")


# --- helpers ----------------------------------------------------------------
def n(v):
    return f"${rat(v)}$"


def pr(x, y):
    return f"${pt(x, y)}$"


def u(v, mn, en):
    v = v if isinstance(v, str) else rat(v)
    return (f"${v}$ {mn}", f"${v}$ {en}")


def co(a):
    a = Q(a)
    return "" if a == 1 else "-" if a == -1 else rat(a)


def sq(h):
    return "x^2" if h == 0 else f"(x {sg(-Q(h))})^2"


def vf(a, h, k):
    """a(x - h)^2 + k as printed."""
    return f"{co(a)}{sq(h)}" + ("" if k == 0 else f" {sg(k)}")


def bk(p):
    return "x" if p == 0 else f"(x {sg(-Q(p))})"


def tidy(e):
    """sympy's expression in the lesson's spelling: 4x, x^2, -x^2"""
    t = re.sub(r"\^\{(\d)\}", r"^\1", sp.latex(e))
    t = re.sub(r"(\d) x", r"\1x", t)
    return re.sub(r"^- ", "-", t)


def ff(a, p, q):
    p, q = (q, p) if q == 0 else (p, q)
    return f"{co(a)}{bk(p)}{bk(q)}"


def sf(a, b, c):
    """ax^2 + bx + c as printed."""
    s = f"{co(a)}x^2"
    if b:
        s += f" {'-' if Q(b) < 0 else '+'} {'' if abs(b) == 1 else rat(abs(Q(b)))}x"
    return s + (f" {sg(c)}" if c else "")


def V(a, h, k):
    return lambda t: float(a) * (t - float(h)) ** 2 + float(k)


def ls(xs):
    return "$" + ",\\ ".join(str(x) for x in xs) + "$"


def sk(fs, x, y, pts=None, segs=(), hidden=None, objs=(), equal=False, height=190, blue=(), axes=True):
    """A sketch without a grid: curves [(f, from, to)], named points in real coordinates, drawn to scale."""
    w, h = 10.0, (10.0 * (y[1] - y[0]) / (x[1] - x[0]) if equal else 6.0)
    T = lambda p: ((float(p[0]) - x[0]) / (x[1] - x[0]) * w, (float(p[1]) - y[0]) / (y[1] - y[0]) * h)
    pts, hidden = dict(pts or {}), dict(hidden or {})
    p, o = {k: T(v) for k, v in {**pts, **hidden}.items()}, []
    if axes:
        p |= {"ax0": T((x[0], 0)), "ax1": T((x[1], 0)), "ay0": T((0, y[0])), "ay1": T((0, y[1]))}
        p |= {"axn": (p["ax1"][0] + 0.35, p["ax1"][1]), "ayn": (p["ay1"][0], p["ay1"][1] + 0.4)}
        o += [seg("ax0", "ax1"), seg("ay0", "ay1"), note("axn", "x"), note("ayn", "y")]
    for j, (f, a, b) in enumerate(fs):
        for i in range(41):
            t = float(a) + (float(b) - float(a)) * i / 40
            p[f"c{j}_{i}"] = T((t, f(t)))
        o += [seg(f"c{j}_{i}", f"c{j}_{i+1}", color="blue" if j in blue else "accent") for i in range(40)]
    return geo_fig(p, [*o, *segs, *objs], show=list(pts), height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Параболын тэгш хэм", "The symmetry of a parabola"),
         ("Энд бүх параболын тэгш хэмийн тэнхлэг босоо. Тэнхлэг хоёр талыг яг давхцуулна.", "Every parabola here has a vertical axis of symmetry. The two sides match across it."),
         ("Тэгш хэм ба оройгоос эхэлсэн өсөлтийг ашиглаж параболыг тэгшитгэлгүйгээр унших.", "Read a parabola without its equation, from its symmetry and its growth from the vertex."),
         ("Оройгоос $x$ чиглэлд $d$ нэгж холдоход $y$ нь $a \\cdot d^2$-аар өөрчлөгдөнө. Ижил өндөртэй хоёр цэг тэнхлэгээс ижил зайд байна.", "At a horizontal distance $d$ from the vertex, $y$ has changed by $a \\cdot d^2$. Two points at the same height are equally far from the axis."))


@A.kind("figure", 1, [(1, -4, 1, 4, -2), (-1, 5, -1, -5, 2), (2, -3, Q(1, 2), -1, -2)])
def _(h, k, a, x, y):
    assert V(a, h, k)(x) != y and abs(2 * h - x) <= 6
    X2 = 2 * h - x
    return P("Зурагтай цаасыг параболын тэгш хэмийн тэнхлэгийн дагуу нугалав. $P$ цэг ямар цэгтэй давхцах вэ? Координатыг нь бичээрэй.", "The page with the figure is folded along the axis of symmetry of the parabola. On what point does $P$ land? Write its coordinates.",
             pr(X2, y), [(pr(-x, y), "arith", ("Цаасыг $y$ тэнхлэгийн дагуу нугалжээ. Параболын тэнхлэг өөр газар байна.", "That folds along the $y$-axis. The axis of the parabola is somewhere else.")), (pr(h, y), "halfway", ("Энэ цэг тэнхлэг дээр байна. Тэнхлэгийн нөгөө талд дахиад тийм зай явна.", "That point is on the axis. Go the same distance again on the other side.")), (pr(x, 2 * k - y), "arith", ("Дээш доош нугалжээ. Тэнхлэг босоо тул өндөр өөрчлөгдөхгүй.", "That folds up and down. The axis is vertical, so the height does not change."))],
             (f"Тэнхлэг нь $x = {h}$. $P$ цэг түүнээс ${abs(x-h)}$ нэгж зайтай тул нугалсны дараа $x = {h} {'-' if x > h else '+'} {abs(x-h)} = {X2}$, харин $y = {y}$ хэвээр.", f"The axis is $x = {h}$. $P$ is ${abs(x-h)}$ units from it, so after folding $x = {h} {'-' if x > h else '+'} {abs(x-h)} = {X2}$, and $y = {y}$ stays."),
             ("$P$ цэг тэнхлэгээс хэдэн нэгж зайтай вэ?", "How many units is $P$ from the axis?"),
             [f"Eq(({x}+({X2}))/2, {h})", f"Ne({S(a)}*({x}-({h}))**2+({k}), {y})"],
             fig=plane(paths=curve(V(a, h, k), (-6, 6), (-6, 6)), points=[(x, y, "P")]))


@A.kind("direct", 2, [(2, 4), (3, 6), (Q(1, 2), 5)])
def _(a, k):
    r = a * (2 * k - 1)
    return P(f"Парабол дээшээ нээгддэг. Оройгоос нь эхлэн баруун тийш явж, алхам бүрд $x$-ийг $1$-ээр ихэсгэв. Эхний алхамд $y$ нь ${rat(a)}$ нэгжээр ихэссэн. Зөвхөн ${k}$-р алхамд $y$ хэдэн нэгжээр ихсэх вэ?", f"A parabola opens up. Starting from its vertex we go to the right, and $x$ grows by $1$ in every step. In the first step $y$ grew by ${rat(a)}$. By how much does $y$ grow in step ${k}$ alone?",
             n(r), [(n(a), "linear"), (n(a * k * k), "halfway", (f"Энэ нь эхний ${k}$ алхмын нийт өсөлт.", f"That is the whole growth in the first ${k}$ steps.")), (n(a * 2 ** (k - 1)), "doubling"), (n(a * k), "arith", ("Өсөлтүүд нь эхний өсөлтийн $1$, $3$, $5$, $\\ldots$ дахин.", "The growths are $1$, $3$, $5$, $\\ldots$ times the first one."))],
             (f"Оройгоос $d$ алхам явахад $y$ нийт ${co(a)}d^2$-аар ихэснэ. ${k}$-р алхамд ${rat(a)} \\cdot {k}^2 - {rat(a)} \\cdot {k-1}^2 = {rat(r)}$.", f"After $d$ steps from the vertex $y$ has grown by ${co(a)}d^2$. In step ${k}$ it grows by ${rat(a)} \\cdot {k}^2 - {rat(a)} \\cdot {k-1}^2 = {rat(r)}$."),
             ("Оройгоос $d$ нэгж холдоход нийт хэдээр ихсэх вэ? Хоёр нийт өсөлтийг хасаарай.", "How much is the whole growth at the distance $d$ from the vertex? Subtract two such totals."),
             [f"Eq({S(a)}*{k}**2 - {S(a)}*({k}-1)**2, {S(r)})", f"Eq({'+'.join(S(a*(2*i-1)) for i in range(1, k+1))}, {S(a*k*k)})"])


ODD = [((1, -5), 1, [(0, -4), (-1, -1), (4, 4), (-2, 3), (3, -1)], "D"), ((-1, 5), -1, [(0, 4), (1, 2), (-3, 1), (2, -4), (-4, -4)], "B"), ((-1, -3), Q(1, 2), [(1, -1), (-5, 5), (2, 1), (-3, -1), (3, 5)], "C")]


@A.kind("figure", 2, [0, 1, 2])
def _(i):
    (h, k), a, pts, bad = ODD[i]
    L = "ABCDE"
    r = {c: Q(y - k, (x - h) ** 2) for c, (x, y) in zip(L, pts)}
    assert [c for c in L if r[c] != a] == [bad]
    for q in set(r.values()) - {a}:
        assert list(r.values()).count(q) < 4
    b = pts[L.index(bad)]
    d = abs(b[0] - h)
    why = lambda c: (f"${c}$ цэгийн $y$-ийн өөрчлөлтийг $x$ чиглэлийн зайн квадратад хуваагаарай. Өөр гурван цэгт ижил тоо гарна.", f"Divide the change in $y$ of ${c}$ by the square of the horizontal distance. Three other points give the same number.")
    return P("Зурагт байгаа $A$, $B$, $C$, $D$, $E$ цэгийн дөрөв нь $V$ оройтой нэг парабол дээр байна. Үлдсэн нэгийнх нь үсгийг бичээрэй.", "In the figure four of the points $A$, $B$, $C$, $D$, $E$ lie on one parabola with vertex $V$. Write the letter of the remaining point.",
             f"${bad}$", [(f"${c}$", "arith", why(c)) for c in L if c != bad],
             (f"$V$-ээс $x$ чиглэлд $1$ эсвэл $2$ нэгж зайтай цэгээс $a = {rat(a)}$ гэж гарна. ${bad}$ цэг ${d}$ нэгж зайтай тул $y$-ийн өөрчлөлт ${rat(a)} \\cdot {d}^2 = {rat(a*d*d)}$ байх ёстой, гэтэл ${rat(b[1]-k)}$ байна.", f"A point $1$ or $2$ units across from $V$ gives $a = {rat(a)}$. ${bad}$ is ${d}$ units across, so $y$ should change by ${rat(a)} \\cdot {d}^2 = {rat(a*d*d)}$, but it changes by ${rat(b[1]-k)}$."),
             ("$V$-ээс баруун, зүүн тийш хэд явахад дээш, доош хэд явж байгааг цэг бүрд бичээрэй.", "For every point write how far across and how far up or down it is from $V$."),
             [f"Eq(Rational({y-k},{(x-h)**2}), {S(a)})" for c, (x, y) in zip(L, pts) if c != bad] + [f"Ne(Rational({b[1]-k},{d*d}), {S(a)})"],
             fig=plane(points=[(h, k, "V"), *[(x, y, c) for c, (x, y) in zip(L, pts)]]))


@A.kind("figure", 2, [(1, -3, 1), (-2, 3, -1), (Q(3, 2), Q(-13, 4), 1)])
def _(h, k, a):
    r = 2 * h
    lat = Q(k).q == 1
    seen = (f"Орой $({rat(h)},\\ {rat(k)})$ цэгт байгаа", f"The vertex is $({rat(h)},\\ {rat(k)})$") if lat else ("$(1,\\ -3)$ ба $(2,\\ -3)$ цэг ижил өндөртэй", "The points $(1,\\ -3)$ and $(2,\\ -3)$ are at the same height")
    yi = a * h * h + k
    return P("Зурагт байгаа парабол $x$ тэнхлэгийг $x = p$ ба $x = q$ үед огтолно. Энэ хоёр тоог торноос яг таг уншиж чадахгүй. Гэхдээ $p + q$ нийлбэрийг яг олж болно. Түүнийг олоорой.", "The parabola in the figure crosses the $x$-axis at $x = p$ and $x = q$. These two numbers cannot be read exactly from the grid, but the sum $p + q$ can be found exactly. Find it.",
             n(r), [(n(h), "halfway", ("Энэ нь тэнхлэгийн $x$. Хоёр огтлолын дундаж нь $x$-тэй тэнцүү, нийлбэр нь биш.", "That is the $x$ of the axis. It equals the average of the two crossings, not their sum.")), (n(-r), "sign", ("Тэнхлэг $y$ тэнхлэгийн аль талд байгааг хараарай.", "See on what side of the $y$-axis the axis of symmetry is.")), (n(yi), "arith", ("Энэ нь $y$ тэнхлэгтэй огтлолцох өндөр.", "That is the height where the graph crosses the $y$-axis.")), *([(n(k), "arith", ("Энэ нь оройн $y$ координат.", "That is the $y$-coordinate of the vertex."))] if lat else [])],
             (f"{seen[0]} тул тэнхлэг нь $x = {rat(h)}$. Хоёр огтлол тэнхлэгээс ижил зайд байх тул $\\frac{{p + q}}{{2}} = {rat(h)}$, $p + q = {rat(r)}$.", f"{seen[1]}, so the axis is $x = {rat(h)}$. The two crossings are equally far from it, so $\\frac{{p + q}}{{2}} = {rat(h)}$ and $p + q = {rat(r)}$."),
             ("Хоёр огтлолын яг дунд юу байдаг вэ?", "What lies exactly halfway between the two crossings?"),
             [f"Eq(-Poly({S(a)}*(Symbol('x')-{S(h)})**2+{S(k)}, Symbol('x')).coeff_monomial(Symbol('x'))/{S(a)}, {S(r)})"],
             fig=plane(paths=curve(V(a, h, k), (-6, 6), (-6, 6), n=120)))


CL = [("Параболын ижил $y$ утгатай хоёр цэгийг холбосон хэрчмийн дундаж цэг тэгш хэмийн тэнхлэг дээр байна.", "The midpoint of the segment that joins two points of a parabola with the same $y$ lies on the axis of symmetry.", 0,
       ("Ижил өндөртэй хоёр цэг тэнхлэгээс ижил зайд, хоёр талд нь байна. Тиймээс дундаж цэг нь тэнхлэг дээр унана.", "Two points at the same height are equally far from the axis, on its two sides. So the point halfway between them is on the axis."),
       ("Ижил өндөртэй хоёр цэг тэнхлэгээс ямар зайтай вэ?", "How far from the axis are two points at the same height?"),
       [("Дундаж цэг нь тэнхлэгээс гадуур байх парабол зурах гээд үзээрэй.", "Try to draw a parabola where the midpoint is off the axis."), ("$y = x^2$ дээр $(-2,\\ 4)$, $(2,\\ 4)$ цэгийг авч шалгаарай.", "Check the points $(-2,\\ 4)$ and $(2,\\ 4)$ of $y = x^2$.")]),
      ("$a \\ne 0$ үед $y = ax^2 + bx$ параболын орой $x$ тэнхлэг дээр байна.", "For $a \\ne 0$ the vertex of the parabola $y = ax^2 + bx$ lies on the $x$-axis.", 1,
       ("$b = 0$ бол орой нь $(0,\\ 0)$. $b \\ne 0$ бол парабол $x$ тэнхлэгийг $x = 0$ ба $x = -\\frac{b}{a}$ үед огтлох тул орой тэнхлэгээс дээр эсвэл доор байна.", "If $b = 0$, the vertex is $(0,\\ 0)$. If $b \\ne 0$, the parabola crosses the $x$-axis at $x = 0$ and $x = -\\frac{b}{a}$, so the vertex is above or below the axis."),
       ("$b = 0$ ба $b \\ne 0$ тохиолдлыг тусад нь авч үзээрэй.", "Look at $b = 0$ and $b \\ne 0$ separately."),
       [("$y = x^2 + 2x$ параболыг шалгаарай.", "Check the parabola $y = x^2 + 2x$."), ("$y = x^2$ параболыг шалгаарай.", "Check the parabola $y = x^2$.")]),
      ("$y = ax^2 + bx + c$, $a \\ne 0$ параболын гурван өөр цэг нэг шулуун дээр байна.", "Three different points of a parabola $y = ax^2 + bx + c$, $a \\ne 0$, lie on one straight line.", 2,
       ("Параболын гурван цэгийг зүүнээс баруун тийш авъя. Эхний хоёрыг холбосон шулуун ба сүүлийн хоёрыг холбосон шулууны налалт хэзээ ч тэнцэхгүй: дээшээ нээгдсэн параболд хоёр дахь нь их, доошоо нээгдсэнд бага. Тиймээс гурван цэг нэг шулуун дээр байхгүй.", "Take three points of the parabola from left to right. The line through the first two and the line through the last two never have the same slope: the second slope is greater if the parabola opens up and smaller if it opens down. So the three points are not on one line."),
       ("Параболыг нэг шулуун хамгийн олондоо хэдэн цэгт огтлох вэ?", "At how many points can one line meet a parabola at most?"),
       [("$y = x^2$ дээр $x = 0$, $1$, $2$ цэгийг авч налалтуудыг жишээрэй.", "Take the points of $y = x^2$ with $x = 0$, $1$, $2$ and compare the slopes."), ("Ийм гурван цэг олох гээд үзээрэй. Налалтууд хэзээ ч тэнцэхгүй.", "Try to find three such points. The slopes are never equal.")])]
ASN = (("үргэлж", "always"), ("заримдаа", "sometimes"), ("хэзээ ч үгүй", "never"))


@A.kind("explain", 2, [0, 1, 2])
def _(i):
    mn, en, k, why, hint, fb = CL[i]
    rest = [w for j, w in enumerate(ASN) if j != k]
    return P(f"«{mn}» Энэ өгүүлбэр хэр олонтаа үнэн бэ? «үргэлж», «заримдаа», «хэзээ ч үгүй» гэсэн гурван хариултын нэгийг бичээрэй.", f"“{en}” How often is this true? Answer with one of the three words “always”, “sometimes”, “never”.",
             ASN[k], [*[(w, "example", t) for w, t in zip(rest, fb)], (("мэдэх боломжгүй", "cannot be known"), "example")], why, hint, None)


WID = [([-3, Q(1, 2), 2, -1], [(1, 0), (0, 4), (-2, -1), (3, 2)]), ([Q(3, 2), -4, Q(-1, 3), 1], [(0, -2), (5, 1), (0, 0), (-1, 3)]), ([-2, 3, Q(-5, 2), Q(1, 4)], [(4, 0), (0, 1), (-3, 5), (1, -6)])]


@A.kind("find-the-mistake", 2, [0, 1, 2])
def _(i):
    a, hk = WID[i]
    L = "ABCD"
    d = dict(zip(L, map(Q, a)))
    ch = lambda s: "$" + " < ".join(s) + "$"
    ok = sorted(L, key=lambda c: -abs(d[c]))
    bad = sorted(L, key=lambda c: -d[c])
    swap = [ok[1], ok[0], *ok[2:]]
    assert ok != bad != swap and len({abs(v) for v in d.values()}) == 4
    T = table(["", "$y$"], [[f"${c}$", f"${vf(d[c], *p)}$"] for c, p in zip(L, hk)])
    return P(f"Дөрвөн параболыг хамгийн нарийнаас нь эхлэн эрэмбэлэх ёстой.{T}Анужин {ch(bad)} гэж бичсэн нь буруу. Зөв дарааллыг мөн $<$ тэмдгээр бичээрэй.", f"Four parabolas are to be put in order, the narrowest first.{T}Anujin wrote {ch(bad)}, which is wrong. Write the correct order, also with $<$ signs.",
             ch(ok), [(ch(bad), "arith", ("Энэ нь Анужингийн буруу хариу. Сөрөг $a$-г хамгийн өргөн гэж үзжээ.", "That is Anujin's wrong answer. It takes a negative $a$ for the widest.")), (ch(ok[::-1]), "arith", ("Дараалал эсрэгээрээ. $|a|$ их байх тусам парабол нарийн.", "The order is reversed. The larger $|a|$, the narrower the parabola.")), (ch(swap), "arith", ("Эхний хоёрынх нь $|a|$-г дахин жишээрэй.", "Compare $|a|$ of the first two again."))],
             (f"Тэмдэг нь зөвхөн чиглэлийг, $|a|$ нь өргөнийг шийднэ. " + ", ".join(f"${c}$: ${rat(abs(d[c]))}$" for c in ok) + f". Иймд {ch(ok)}.", "The sign decides only the direction and $|a|$ decides the width. " + ", ".join(f"${c}$: ${rat(abs(d[c]))}$" for c in ok) + f". So {ch(ok)}."),
             ("$y = -3x^2$ ба $y = 3x^2$ параболын өргөн ялгаатай юу?", "Do the parabolas $y = -3x^2$ and $y = 3x^2$ differ in width?"),
             [f"Abs({S(d[p])}) > Abs({S(d[q])})" for p, q in zip(ok, ok[1:])])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Гурван хэлбэр", "The three forms"),
         ("Стандарт хэлбэр $y$ тэнхлэгтэй огтлолцлыг, үржигдэхүүнд задалсан хэлбэр $x$ тэнхлэгтэй огтлолцлыг, оройн хэлбэр оройг харуулна.", "Standard form shows the crossing with the $y$-axis, factored form the crossings with the $x$-axis, and vertex form the vertex."),
         ("Нэг квадрат функцийн гурван хэлбэрийг холбож, асуултад шууд хариулах хэлбэрийг ашиглах.", "Connect the three forms of one quadratic function and use the one that answers the question."),
         ("$ax^2 + bx + c$, $a(x - p)(x - q)$, $a(x - h)^2 + k$. Оройн $h$ нь $p$ ба $q$-гийн яг дунд.", "$ax^2 + bx + c$, $a(x - p)(x - q)$, $a(x - h)^2 + k$. The $h$ of the vertex is halfway between $p$ and $q$."))


@B.kind("figure", 1, [(1, 4, -7, -3, 2), (-1, -5, 3, 2, 1), (Q(1, 2), -2, -6, -4, 1)])
def _(a, h, k, dx, dy):
    x, y = h + dx, k + dy
    assert V(a, h, k)(x) != y
    gy = (k - 2, k + 7) if a > 0 else (k - 7, k + 3)
    gx = (h - 5, h + 5)
    return P(f"Параболын тэгшитгэл нь $y = {vf(a, h, k)}$. Торны нэг нүд $1$ нэгж, харин хоёр тэнхлэгийг арилгажээ. $P$ цэгийн координатыг олоорой.", f"The equation of the parabola is $y = {vf(a, h, k)}$. One square of the grid is $1$ unit, but both axes have been rubbed out. Find the coordinates of $P$.",
             pr(x, y), [(pr(-h + dx, y), "inside-sign"), (pr(dx, dy), "halfway", ("Энэ нь оройгоос $P$ хүртэлх алхам. Оройн координат дээр нэмээрэй.", "Those are the steps from the vertex to $P$. Add them to the coordinates of the vertex.")), (pr(h - dx, k - dy), "sign", ("Оройгоос эсрэг тийш явжээ.", "That goes the opposite way from the vertex.")), (pr(h, k), "halfway", ("Энэ бол орой. $P$ хүртэл явах ёстой.", "That is the vertex. Go on to $P$."))],
             (f"Орой нь ${pt(h, k)}$. Түүнээс $P$ хүртэл $x$ чиглэлд ${dx}$, $y$ чиглэлд ${dy}$: $x = {h} {sg(dx)} = {x}$, $y = {k} {sg(dy)} = {y}$.", f"The vertex is ${pt(h, k)}$. From it to $P$ the step is ${dx}$ in $x$ and ${dy}$ in $y$: $x = {h} {sg(dx)} = {x}$, $y = {k} {sg(dy)} = {y}$."),
             ("Тэгшитгэлээс оройн координатыг мэдэж болно. Зурагт орой хаана байна?", "The equation tells you the coordinates of the vertex. Where is the vertex in the figure?"),
             [f"Eq(solve(diff({S(a)}*(Symbol('x')-({h}))**2, Symbol('x')))[0]+({dx}), {x})", f"Eq(({k})+({dy}), {y})"],
             fig=plane(x=gx, y=gy, bare=True, paths=curve(V(a, h, k), gx, gy, n=120), points=[(x, y, "P")]))


SAME = [(["x^2 + 4x - 5", "(x - 1)(x + 5)", "(x - 2)^2 - 9", "x(x + 4) - 5"], 2, "Оройн $x$ нь $-2$ байх ёстой, гэтэл $C$-д $2$ байна.", "The $x$ of the vertex should be $-2$, but in $C$ it is $2$."),
        (["(x - 3)^2 - 8", "2(x - 1)(x - 5)", "2x(x - 6) + 10", "(2x - 2)(x - 5)"], 0, "$x = 0$ үед бусад нь $10$, $A$ нь $1$ гарна.", "At $x = 0$ the others give $10$ and $A$ gives $1$."),
        (["(x - 1)(5 - x)", "-(x - 3)^2 - 4", "x(6 - x) - 5", "-x^2 + 6x - 5"], 1, "$x = 1$ үед бусад нь $0$, $B$ нь $-8$ гарна.", "At $x = 1$ the others give $0$ and $B$ gives $-8$.")]


def ex(t):
    """sympy from a printed polynomial."""
    import re
    t = t.replace("^", "**").replace("\\cdot", "*")
    t = re.sub(r"\\frac\{(\d+)\}\{(\d+)\}", r"(\1/\2)", t)
    t = re.sub(r"(\d|x|\))(?=\s*(?:x|\())", r"\1*", t)
    return sp.sympify(t, rational=True)


@B.kind("compare", 1, [0, 1, 2])
def _(i):
    F4, bad, mn, en = SAME[i]
    L = "ABCD"
    E_ = [sp.expand(ex(t)) for t in F4]
    good = [j for j in range(4) if j != bad]
    assert len({E_[j] for j in good}) == 1 and E_[bad] != E_[good[0]]
    T = table(["", "$y$"], [[f"${c}$", f"${t}$"] for c, t in zip(L, F4)])
    fb = lambda c: (f"${c}$-гийн хаалтыг нээгээд бусадтай нь жишээрэй. Өөр хоёр нь түүнтэй тэнцүү.", f"Open the brackets in ${c}$ and compare. Two others are equal to it.")
    return P(f"Хүснэгтийн дөрвөн томьёоны гурав нь нэг л функц.{T}Өөр функц болох үлдсэн томьёоны үсгийг бичээрэй.", f"Three of the four formulas in the table are one and the same function.{T}Write the letter of the formula that is a different function.",
             f"${L[bad]}$", [(f"${L[j]}$", "arith", fb(L[j])) for j in good],
             (f"Бусад гурав нь $y = {tidy(E_[good[0]])}$. {mn}", f"The other three are $y = {tidy(E_[good[0]])}$. {en}"),
             ("Хаалт бүрийг нээхгүйгээр $x$-ийн нэг утгыг бүгдэд нь орлуулж үзээрэй.", "Without opening every bracket, put one value of $x$ into all of them."),
             [f"Eq(expand({E_[good[0]]} - ({E_[j]})), 0)" for j in good] + [f"Ne(({E_[good[0]]} - ({E_[bad]})).subs(Symbol('x'), 1), 0)"])


@B.kind("reverse", 2, [(2, 1, -3), (-1, 2, 8), (3, -1, -5)])
def _(a, p, q):
    b, c, h = -a * (p + q), a * p * q, Q(p + q, 2)
    k = a * (h - p) * (h - q)
    t = lambda *v: "$(" + ",\\ ".join(rat(x) for x in v) + ")$"
    A2 = f"{co(a)}x^2"
    return P(f"Гурван томьёо нэг функцийг илэрхийлнэ: $y = {A2} + bx {sg(c)}$, $\\ y = {ff(a, p, q)}$, $\\ y = {co(a)}(x - h)^2 + k$. $(b,\\ h,\\ k)$ гурвалыг олоорой.", f"Three formulas give the same function: $y = {A2} + bx {sg(c)}$, $\\ y = {ff(a, p, q)}$, $\\ y = {co(a)}(x - h)^2 + k$. Find the triple $(b,\\ h,\\ k)$.",
             t(b, h, k), [(t(-b, -h, k), "inside-sign", ("Үржигдэхүүн бүр тэг болох $x$-ийг дахин олоорой: хаалтан доторх тэмдэг эсрэгээр уншигдана.", "Find again where each factor is zero: the sign inside a bracket is read the other way.")), (t(b, h, Q(k, a)), "a-forgotten", ("$k$-г олохдоо $a$-гаар үржүүлээгүй байна.", "For $k$ the factor $a$ was left out.")), (t(b, p + q, a * (p + q - p) * (p + q - q)), "arith", ("$h$ нь $p$ ба $q$-гийн нийлбэр биш, дундаж.", "$h$ is the average of $p$ and $q$, not their sum."))],
             (f"Хоёр дахь томьёо $x = {p}$ ба $x = {q}$ үед тэг болох тул $h = {rat(h)}$. Тэнд $y = {rat(k)}$ тул $k = {rat(k)}$. Хаалт нээвэл $x$-ийн коэффициент $b = {rat(b)}$.", f"The second formula is zero at $x = {p}$ and $x = {q}$, so $h = {rat(h)}$. There $y = {rat(k)}$, so $k = {rat(k)}$. Opening the brackets gives the coefficient of $x$, $b = {rat(b)}$."),
             ("Дундах томьёо хаана тэг болох вэ? Орой яг тэр хоёрын дунд байна.", "Where is the middle formula zero? The vertex is halfway between those two places."),
             [f"Eq(expand({a}*Symbol('x')**2+({b})*Symbol('x')+({c}) - {a}*(Symbol('x')-({p}))*(Symbol('x')-({q}))), 0)", f"Eq(expand({a}*(Symbol('x')-{S(h)})**2+{S(k)} - {a}*(Symbol('x')-({p}))*(Symbol('x')-({q}))), 0)"])


@B.kind("multi-step", 2, [(1, 2, 11), (1, -4, 7), (2, 1, 8)])
def _(a, p, q):
    f = lambda x: a * (Q(x) - p) * (q - Q(x))
    h = Q(p + q, 2)
    assert h.q == 2
    lo = int(h - Q(1, 2))
    r = max(f(x) for x in range(-50, 51))
    assert r == f(lo) == f(lo + 1)
    st = f"y = {co(a)}{bk(p)}({q} - x)"
    return P(f"${st}$ функцэд $x$ зөвхөн бүхэл тоо байна. $y$-ийн хамгийн их утгыг олоорой.", f"In the function ${st}$, $x$ takes only whole number values, positive, negative or zero. Find the greatest value of $y$.",
             n(r), [(n(f(h)), "arith", ("Энэ нь оройн $y$, гэхдээ оройн $x$ бүхэл тоо биш.", "That is the $y$ of the vertex, but the $x$ of the vertex is not a whole number.")), (n(lo), "halfway", ("Энэ нь $x$-ийн утга. $y$-ийг нь бодоорой.", "That is a value of $x$. Work out its $y$.")), (n(f(lo - 1)), "arith", ("$x$-ийг оройд илүү ойр авч болно.", "$x$ can be taken closer to the vertex.")), (n(f(0)), "arith", ("Энэ нь зөвхөн $x = 0$ үеийн утга.", "That is only the value at $x = 0$."))],
             (f"$y$ нь $x = {p}$ ба $x = {q}$ үед тэг тул тэнхлэг нь $x = {rat(h)}$. Хамгийн ойрын бүхэл тоо ${lo}$ ба ${lo+1}$. $x = {lo}$ үед $y = {rat(r)}$, $x = {lo+1}$ үед мөн адил.", f"$y$ is zero at $x = {p}$ and $x = {q}$, so the axis is $x = {rat(h)}$. The nearest whole numbers are ${lo}$ and ${lo+1}$. At $x = {lo}$ we get $y = {rat(r)}$, and the same at $x = {lo+1}$."),
             ("Орой хаана байна? Түүнд хамгийн ойр бүхэл $x$-ийг аваарай.", "Where is the vertex? Take the whole number $x$ nearest to it."),
             [f"Eq({a}*({lo}-({p}))*({q}-({lo})), {S(r)})", f"{a}*({lo}-1-({p}))*({q}-({lo})+1) < {S(r)}", f"Eq({a}*({lo}+1-({p}))*({q}-({lo})-1), {S(r)})"])


@B.kind("multi-step", 3, [24, 40, 36])
def _(N):
    prs = [(p, N // p) for p in range(1, N + 1) if N % p == 0 and p <= N // p]
    best = max(prs, key=lambda t: -Q(t[1] - t[0], 2) ** 2)
    p, q = best
    h = Q(p + q, 2)
    low = prs[0]
    other = prs[-2]
    hs = lambda t: f"$x = {rat(Q(sum(t), 2))}$"
    return P(f"$p$, $q$ нь натурал тоонууд, тэнцүү ч байж болно. $y = (x - p)(x - q)$ парабол $(0,\\ {N})$ цэгийг дайрна. Ийм бүх параболоос орой нь хамгийн өндөрт байгаагийн тэгш хэмийн тэнхлэгийн тэгшитгэлийг бичээрэй.", f"$p$ and $q$ are natural numbers and may be equal. The parabola $y = (x - p)(x - q)$ passes through $(0,\\ {N})$. Among all such parabolas take the one whose vertex is highest. Write the equation of its axis of symmetry.",
             hs(best), [(hs(low), "arith", ("Энэ парабол хамгийн өргөн зайд огтлох тул орой нь хамгийн доор байна.", "That parabola has its crossings farthest apart, so its vertex is the lowest.")), (f"$x = {p+q}$", "halfway", ("Энэ нь $p + q$. Тэнхлэг нь тэдний дунд байна.", "That is $p + q$. The axis is halfway between them.")), (hs(other), "arith", ("Өөр хосыг бас шалгаарай. $p$ ба $q$ түүнээс ойр байж болно.", "Check the other pairs too. $p$ and $q$ can be closer than that."))],
             (f"$x = 0$ үед $y = pq = {N}$. Тэнхлэгээс огтлол хүртэлх зай бага байх тусам орой өндөр байна. Хамгийн ойрхон хос нь ${p}$ ба ${q}$ тул тэнхлэг нь $x = {rat(h)}$.", f"At $x = 0$ we get $y = pq = {N}$. The nearer the crossings are to the axis, the higher the vertex is. The closest pair is ${p}$ and ${q}$, so the axis is $x = {rat(h)}$."),
             ("$x = 0$-ийг орлуулбал $p$, $q$-гийн тухай юу мэдэх вэ?", "What does putting $x = 0$ tell you about $p$ and $q$?"),
             [f"Eq({p}*{q}, {N})"] + [f"-Rational({b-a},2)**2 < -Rational({q-p},2)**2" for a, b in prs if (a, b) != best])


@B.kind("figure", 3, [((1, -1), (-1, 5)), ((1, 3), (1, -1)), ((2, -2), (-1, -3))])
def _(f, g):
    z1, z2 = -Q(f[1], f[0]), -Q(g[1], g[0])
    h = (z1 + z2) / 2
    fv, gv = f[0] * h + f[1], g[0] * h + g[1]
    k = fv * gv
    ix = Q(g[1] - f[1], f[0] - g[0]) if f[0] != g[0] else None
    wr = []
    if ix is not None and (ix, f[0] * ix + f[1]) != (h, k):
        wr.append((pr(ix, f[0] * ix + f[1]), "arith", ("Энэ нь хоёр шулууны огтлолцсон цэг.", "That is the point where the two lines meet.")))
    wr += [(pr(h, 0), "halfway", ("$x$ нь зөв. $y$-ийг олохын тулд тэр $x$ дэх хоёр өндрийг үржүүлнэ.", "The $x$ is right. For $y$ multiply the two heights at that $x$.")), (pr(h, -k), "sign", ("Хоёр өндрийн тэмдгийг дахин хараарай.", "Look again at the signs of the two heights.")), (pr(h, fv + gv), "arith", ("Хоёр өндрийг нэмжээ. Функцүүдийг үржүүлсэн.", "The heights were added. The functions are multiplied.")), (pr(-h, k), "inside-sign", ("$x$-ийн тэмдгийг дахин хараарай. Шулуунууд $x$ тэнхлэгийг хаана огтолж байна?", "Look again at the sign of $x$. Where do the lines cross the $x$-axis?"))]
    return P("Зурагт $f$ ба $g$ гэсэн хоёр шугаман функцийн график байна. $y = f(x) \\cdot g(x)$ функцийн график бол парабол. Түүний оройг олоорой.", "The figure shows the graphs of two linear functions $f$ and $g$. The graph of $y = f(x) \\cdot g(x)$ is a parabola. Find its vertex.",
             pr(h, k), wr,
             (f"Аль нэг шулуун $x$ тэнхлэгийг огтлоход үржвэр тэг болно: $x = {rat(z1)}$ ба $x = {rat(z2)}$. Тэнхлэг нь $x = {rat(h)}$. Тэнд $f({rat(h)}) = {rat(fv)}$, $g({rat(h)}) = {rat(gv)}$ тул $y = {rat(k)}$.", f"The product is zero where one of the lines crosses the $x$-axis: $x = {rat(z1)}$ and $x = {rat(z2)}$. The axis is $x = {rat(h)}$. There $f({rat(h)}) = {rat(fv)}$ and $g({rat(h)}) = {rat(gv)}$, so $y = {rat(k)}$."),
             ("Үржвэр хэзээ тэг болох вэ?", "When is the product zero?"),
             [f"Eq(expand(({f[0]}*Symbol('x')+({f[1]}))*({g[0]}*Symbol('x')+({g[1]})) - (({f[0]*g[0]})*(Symbol('x')-{S(h)})**2+{S(k)})), 0)"],
             fig=plane(lines=[(*f, "f"), (*g, "g")]))


@B.kind("find-the-mistake", 2, [(-1, 5, 1, 2), (2, 6, 4, -3), (-4, 2, 0, Q(1, 2))])
def _(p, q, x, a):
    y = a * (x - p) * (x - q)
    y1 = (x - p) * (x - q)
    e = lambda *t: f"$y = {ff(*t)}$"
    return P(f"Парабол $x$ тэнхлэгийг $x = {p}$, $x = {q}$ үед огтолж, ${pt(x, y)}$ цэгийг дайрна. Номин {e(1, p, q)} гэж бичсэн нь буруу. Зөв тэгшитгэлийг $y = a(x - p)(x - q)$ хэлбэрээр бичээрэй.", f"A parabola crosses the $x$-axis at $x = {p}$ and $x = {q}$ and passes through ${pt(x, y)}$. Nomin wrote {e(1, p, q)}, which is wrong. Write the correct equation in the form $y = a(x - p)(x - q)$.",
             e(a, p, q), [(e(1, p, q), "a-forgotten", ("Энэ бол Номингийн тэгшитгэл. Өгсөн цэгийг орлуулж шалгаарай.", "That is Nomin's equation. Check it with the given point.")), (e(a, -p, -q), "inside-sign"), (e(1 / Q(a), p, q), "arith", ("Хуваалт урвуугаар хийгджээ. Өгсөн $y$-ийг үржвэрт хуваана.", "The division is upside down. Divide the given $y$ by the product.")), (e(-a, p, q), "sign")],
             (f"Номингийн тэгшитгэл $x = {x}$ үед $y = {rat(y1)}$ өгнө, гэтэл ${rat(y)}$ байх ёстой. $a = {F(rat(y), rat(y1)) if y1 > 0 else rat(y) + ' : ' + br(y1)} = {rat(a)}$ тул {e(a, p, q)}.", f"At $x = {x}$ Nomin's equation gives $y = {rat(y1)}$, but it should be ${rat(y)}$. So $a = {F(rat(y), rat(y1)) if y1 > 0 else rat(y) + ' : ' + br(y1)} = {rat(a)}$, and {e(a, p, q)}."),
             ("Ижил хоёр цэгт $x$ тэнхлэгийг огтолдог парабол хэдэн ширхэг байх вэ?", "How many parabolas cross the $x$-axis at the same two points?"),
             [f"Eq({S(a)}*(({x})-({p}))*(({x})-({q})), {S(y)})", f"Ne((({x})-({p}))*(({x})-({q})), {S(y)})"])


# ---------------------------------------------------------------- C
C = Part("C", 1, ("Давтлага: нэг л зүйлийг унших", "Drill: read one thing"),
         ("Хаалт бүрийг нээх шаардлагагүй. Асуусан зүйлээ л олоорой.", "There is no need to open every bracket. Find only what is asked."),
         ("Орой, чиглэл, огтлолцлыг ямар ч бичлэгээс нэг алхмаар унших.", "Read the vertex, the direction or a crossing from any way of writing, in one step."),
         ("Квадрат зэрэгтэй хаалт тэг болох $x$ нь оройг, $x = 0$ нь $y$ тэнхлэгтэй огтлолцлыг өгнө. $x^2$-ын коэффициент нь чиглэлийг хэлнэ.", "The $x$ that makes the squared bracket zero gives the vertex, $x = 0$ gives the crossing with the $y$-axis, and the coefficient of $x^2$ tells the direction."))


@C.kind("stripped-drill", 1, [([("5 - 2(x + 3)^2", -3), ("(4 - x)^2 + 1", 4), ("(2x - 6)^2 - 7", 3)], 6, (5, 1, -7)), ([("3(x - 2)^2 + 8", 2), ("4 - (5 + x)^2", -5), ("(3x + 3)^2 - 1", -1)], -3, (8, 4, -1)), ([("7 - (1 - x)^2", 1), ("(x + 6)^2 - 9", -6), ("(2x - 1)^2 + 3", Q(1, 2))], 1, (7, -9, 3))])
def _(fs, raw, ys):
    t = lambda v: "$(" + ",\\ ".join(rat(x) for x in v) + ")$"
    good = [f[1] for f in fs]
    T = table(["", "$y$"], [[f"${c}$", f"${f[0]}$"] for c, f in zip("ABC", fs)])
    ck = []
    for (s, h), y in zip(fs, ys):
        e = ex(s)
        assert sp.solve(sp.diff(e, X)) == [h] and e.subs(X, h) == y
        ck.append(f"Eq(solve(diff({e}, Symbol('x')))[0], {S(h)})")
    return P(f"Гурван парабол өгөв.{T}Тэдгээрийн оройн $x$ координатыг дарааллаар нь $(x_A,\\ x_B,\\ x_C)$ хэлбэрээр бичээрэй.", f"Three parabolas are given.{T}Write the $x$-coordinates of their vertices in this order: $(x_A,\\ x_B,\\ x_C)$.",
             t(good), [(t([-x for x in good]), "inside-sign", ("Хаалтыг тэг болгодог $x$-ийг аваарай. Одоогийнх нь тэмдгээр эсрэг байна.", "Take the $x$ that makes each bracket zero. These have the opposite signs.")), (t([*good[:2], raw]), "arith", ("$C$-гийн хаалтан доторх $x$-ийн коэффициентэд хуваагаагүй байна.", "In $C$ the coefficient of $x$ inside the bracket was not divided out.")), (t(ys), "arith", ("Эдгээр нь оройн $y$ координатууд.", "Those are the $y$-coordinates of the vertices."))],
             (f"Хаалт бүрийг тэг болгодог $x$: $A$: ${rat(good[0])}$, $B$: ${rat(good[1])}$, $C$: ${rat(good[2])}$.", f"The $x$ that makes each bracket zero: $A$: ${rat(good[0])}$, $B$: ${rat(good[1])}$, $C$: ${rat(good[2])}$."),
             ("Хаалтан доторх илэрхийлэл ямар $x$-д тэг болох вэ?", "At what $x$ is the expression inside the bracket zero?"), ck)


MAXL = [["(2 - x)(x + 5)", "(1 - x)^2", "7 - 3x^2", "(x - 4)(x + 1)", "-x(3 - x)"], ["(3 - x)^2", "-2x(x + 4)", "(1 - x)(4 - x)", "6x - x^2", "x^2 - (5 - x)"], ["-(2 - x)^2", "(x - 1)(6 - x)", "-x(1 - x)", "(x + 5)^2 - 8", "3 - 2(x + 1)^2"]]


@C.kind("stripped-drill", 2, [0, 1, 2])
def _(i):
    L = "ABCDE"
    d = {c: sp.Poly(ex(s), X).coeff_monomial(X ** 2) for c, s in zip(L, MAXL[i])}
    good = [c for c in L if d[c] < 0]
    bad = [c for c in L if d[c] > 0]
    trap = {0: "E", 1: "E", 2: "C"}[i]
    T = table(["", "$y$"], [[f"${c}$", f"${s}$"] for c, s in zip(L, MAXL[i])])
    return P(f"Таван квадрат функц өгөв.{T}Хамгийн их утгатай функцүүдийн үсгийг цагаан толгойн дарааллаар таслалаар зааглаж бичээрэй.", f"Five quadratic functions are given.{T}Write the letters of the functions that have a greatest value, in alphabetical order, separated by commas.",
             ls(good), [(ls(bad), "sign", ("Эдгээр нь хамгийн бага утгатай, дээшээ нээгддэг.", "Those have a least value: they open up.")), (ls(sorted(good + [trap])), "letters"), (ls(good[:-1]), "letters"), (ls(good[1:]), "letters")],
             ("$x^2$-ын коэффициент: " + ", ".join(f"${c}$: ${rat(d[c])}$" for c in L) + f". Сөрөг нь {ls(good)}.", "The coefficient of $x^2$: " + ", ".join(f"${c}$: ${rat(d[c])}$" for c in L) + f". It is negative for {ls(good)}."),
             ("Зөвхөн $x^2$-ын өмнөх тоо хэрэгтэй. Үржигдэхүүн бүрээс $x$-тэй гишүүнийг нь л үржүүлээрэй.", "Only the number before $x^2$ matters. Multiply just the terms with $x$ in the factors."),
             [f"{S(Q(d[c]))} < 0" for c in good] + [f"{S(Q(d[c]))} > 0" for c in bad])


@C.kind("stripped-drill", 1, [("2(x - 1)^2 - 5", "(x - 2)(x + 3)", "-x^2 + 7x - 1"), ("3 - (x + 2)^2", "-(x - 1)(x + 4)", "x^2 - 9x + 2"), ("\\frac{1}{2}(x - 4)^2 - 6", "2(x + 1)(x - 3)", "5x - x^2")])
def _(*fs):
    d = {c: Q(ex(s).subs(X, 0)) for c, s in zip("ABC", fs)}
    ch = lambda s: "$" + " < ".join(s) + "$"
    g = sorted("ABC", key=lambda c: d[c])
    T = table(["", "$y$"], [[f"${c}$", f"${s}$"] for c, s in zip("ABC", fs)])
    return P(f"Гурван параболын $y$ тэнхлэгтэй огтлолцох цэгийн өндрийг жишнэ.{T}Үсгүүдийг хамгийн доор огтолдгоос нь эхлэн $<$ тэмдгээр холбож бичээрэй.", f"Compare the heights at which three parabolas cross the $y$-axis.{T}Write the letters joined by $<$ signs, starting with the lowest crossing.",
             ch(g), [(ch(g[::-1]), "arith", ("Дараалал эсрэгээрээ байна.", "The order is reversed.")), (ch([g[1], g[0], g[2]]), "zero-in"), (ch([g[0], g[2], g[1]]), "zero-in")],
             ("$x = 0$ үед " + ", ".join(f"${c}$: ${rat(d[c])}$" for c in "ABC") + f". Иймд {ch(g)}.", "At $x = 0$: " + ", ".join(f"${c}$: ${rat(d[c])}$" for c in "ABC") + f". So {ch(g)}."),
             ("$y$ тэнхлэг дээр $x$ хэдтэй тэнцүү вэ?", "What is $x$ on the $y$-axis?"),
             [f"{S(d[g[0]])} < {S(d[g[1]])}", f"{S(d[g[1]])} < {S(d[g[2]])}"])


HOR = ("Хаалтан дотор хассан тоо графикийг баруун тийш, нэмсэн тоо зүүн тийш зөөнө. Хоёр цэг солигджээ.", "A number subtracted inside the bracket moves the graph right and an added one moves it left. Two points are swapped.")
VER = ("Квадратын гаднах тоо графикийг дээш эсвэл доош зөөнө. Дээд ба доод цэг солигджээ.", "The number outside the square moves the graph up or down. The upper and lower points are swapped.")
BOTH = ("Дөрвөн цэг бүгд буруу талдаа байна. Хаалтан доторх ба гаднах тоог дахин уншаарай.", "All four points are on the wrong side. Read the numbers inside and outside the brackets again.")
MAT = [([(1, 3, 0), (1, 0, -3), (1, -3, 0), (1, 0, 3)], "4123", (0, 2), (1, 3), VER), ([(-1, -4, 0), (-1, 0, 4), (-1, 0, -4), (-1, 4, 0)], "3142", (0, 3), (1, 2), VER), ([(1, 2, 3), (1, -2, 3), (1, -3, -2), (1, 3, -2)], "2413", (0, 1), (2, 3), HOR)]


@C.kind("figure", 1, [0, 1, 2])
def _(i):
    fs, code, s1, s2, why2 = MAT[i]
    w = lambda *prs_: "".join({**dict(enumerate(code)), **{a: code[b] for p in prs_ for a, b in (p, p[::-1])}}[j] for j in range(4))
    T = table(["", "$y$"], [[f"${c}$", f"${vf(*f)}$" if f[2] <= 0 or f[1] or f[0] > 0 else f"${f[2]} - x^2$"] for c, f in zip("ABCD", fs)])
    where = ", ".join(f"${c}$: ${pt(f[1], f[2])}$" for c, f in zip("ABCD", fs))
    ck = [f"Eq(solve(diff({a}*(Symbol('x')-({h}))**2+({k}), Symbol('x')))[0], {h})" for a, h, k in fs]
    return P(f"Дөрвөн параболын орой зурагт $1$, $2$, $3$, $4$ гэж дугаарлагджээ.{T}$A$, $B$, $C$, $D$ параболын оройн дугаарыг энэ дарааллаар залгаж, дөрвөн оронтой тоо болгож бичээрэй.", f"The vertices of four parabolas are numbered $1$, $2$, $3$, $4$ in the figure.{T}Write the numbers of the vertices of $A$, $B$, $C$, $D$ one after another, in this order, as one four-digit number.",
             f"${code}$", [(f"${w(s1)}$", "inside-sign", HOR), (f"${w(s2)}$", "sign", why2), (f"${w(s1, s2)}$", "arith", BOTH)],
             (f"Орой нь {where}. Зургаас дугаарыг нь уншвал ${code}$.", f"The vertices are {where}. Reading their numbers from the figure gives ${code}$."),
             ("Парабол бүрийн оройн координатыг бичээд зургаас олоорой.", "Write the coordinates of each vertex and find it in the figure."),
             ck, fig=plane(points=[(f[1], f[2], d) for f, d in sorted(zip(fs, code), key=lambda t: t[1])]))


QUA = [["(x + 3)^2 - x^2", "x(5 - x)", "(x - 1)(x + 2) - x^2", "(x + 1)^2 + (x - 1)^2", "x(x^2 - 1)"], ["(x + 4)(x - 4) + 16", "(2x + 1)^2 - 4x^2", "x^2(x + 3)", "(x + 1)^2 - (x - 1)^2", "3 - (x - 2)^2"], ["(3 - x)^2 - x^2", "2x(x + 1) - x^2", "(x + 2)(1 - x) + x^2", "(x - 5)(5 - x)", "(x^2 - 1)^2"]]


@C.kind("compare", 2, [0, 1, 2])
def _(i):
    L = "ABCDE"
    pl = {c: sp.Poly(ex(s), X) for c, s in zip(L, QUA[i])}
    good = [c for c in L if pl[c].degree() == 2]
    lost = [c for c in L if pl[c].degree() == 1]
    high = [c for c in L if pl[c].degree() > 2]
    assert len(good) == 2 and len(lost) == 2 and len(high) == 1
    T = table(["", "$y$"], [[f"${c}$", f"${s}$"] for c, s in zip(L, QUA[i])])
    tell = ", ".join(f"${c}$: $y = {tidy(pl[c].as_expr())}$" for c in L)
    return P(f"Таван функц өгөв.{T}График нь парабол болох хоёрыг олж, үсгийг нь таслалаар зааглаж бичээрэй.", f"Five functions are given.{T}The graphs of exactly two of them are parabolas. Write their letters, separated by a comma.",
             ls(good), [(ls(lost), "arith", ("Тэр хоёрт $x^2$ хураагдаж алга болно. График нь шулуун.", "In those two $x^2$ cancels. Their graphs are lines.")), (ls(sorted([good[0], high[0]])), "arith", (f"${high[0]}$-гийн хаалтыг нээвэл $x$-ийн зэрэг $2$-оос их гарна.", f"Open the brackets in ${high[0]}$: the power of $x$ is greater than $2$.")), (ls(sorted([good[1], lost[0]])), "arith", (f"${lost[0]}$-д $x^2$ хураагдана.", f"In ${lost[0]}$ the $x^2$ cancels."))],
             (tell + f". Квадрат функц нь {ls(good)}.", tell + f". The quadratic ones are {ls(good)}."),
             ("Хаалт нээгээд хамгийн өндөр зэрэгтэй гишүүн нь юу болохыг хараарай.", "Open the brackets and see what the term with the highest power is."),
             [f"Eq(degree({pl[c].as_expr()}, Symbol('x')), 2)" for c in good] + [f"Ne(degree({pl[c].as_expr()}, Symbol('x')), 2)" for c in lost + high])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Хавтан, хүснэгт, дараалал", "Tiles, tables and sequences"),
         ("Өсөлт нь өөрөө тогтмол тоогоор өсөж байвал квадрат функц.", "When the growth itself grows by a constant amount, the function is quadratic."),
         ("Зураг, хүснэгт, дарааллаас квадрат хамаарлыг таньж ашиглах.", "Recognise and use a quadratic rule in a pattern, a table or a sequence."),
         ("$x$-ийн алхам $s$ бол хоёрдугаар эрэмбийн ялгавар нь тогтмол бөгөөд $2a \\cdot s^2$-тай тэнцүү.", "If $x$ goes in steps of $s$, the second differences are constant and equal to $2a \\cdot s^2$."))


def tiles(s):
    pts, objs = {}, []
    x0 = 0.0
    for nn in (1, 2, 3):
        w, h = nn + s + 2, nn + 2
        for i in range(w):
            for j in range(h):
                ids = [f"t{nn}_{i}_{j}_{q}" for q in range(4)]
                for q, (dx, dy) in zip(ids, ((0, 0), (1, 0), (1, 1), (0, 1))):
                    pts[q] = (x0 + i + dx, j + dy)
                edge = i in (0, w - 1) or j in (0, h - 1)
                objs.append(polygon(*ids, **({"fill": True} if edge else {})))
        pts[f"n{nn}"] = (x0 + w / 2, -0.7)
        objs.append(note(f"n{nn}", str(nn)))
        x0 += w + 1.2
    return geo_fig(pts, objs, height=140)


@D.kind("figure", 2, [(0, 1), (1, 2), (2, 3)])
def _(s, t):
    wh, gr = (lambda k: k * (k + s)), (lambda k: 4 * k + 2 * s + 4)
    r = next(k for k in range(1, 99) if wh(k) > t * gr(k))
    assert all(wh(k) <= t * gr(k) for k in range(1, r)) and all(wh(k) > t * gr(k) for k in range(r, 200))
    ask = ("Цагаан хавтан нь будсан хавтангаас анх олон болох дүрсийн дугаарыг олоорой.", "Find the number of the first figure that has more white tiles than shaded ones.") if t == 1 else (f"Цагаан хавтан нь будсан хавтангийн ${t}$ дахинаас анх олон болох дүрсийн дугаарыг олоорой.", f"Find the number of the first figure that has more than ${t}$ times as many white tiles as shaded ones.")
    wx = "n^2" if s == 0 else f"n(n + {s})"
    eq = next((k for k in range(1, 99) if wh(k) == t * gr(k)), None)
    return P(f"Зурагт хавтангаар хийсэн $1$, $2$, $3$-р дүрс байна. Дараагийн дүрсүүд ийм маягаар томорно. {ask[0]}", f"The figure shows shapes number $1$, $2$ and $3$, made of tiles. They keep growing in the same way. {ask[1]}",
             f"${r}$", [(f"${r - 1}$", "arith", ("Энэ дүрсэд нөхцөл хараахан биелэхгүй. Хоёр тоог нь бодож үзээрэй.", "In that figure the condition does not hold yet. Work out both numbers.")), (f"${wh(r)}$", "halfway", ("Энэ нь цагаан хавтангийн тоо. Дүрсийн дугаарыг асуусан.", "That is the number of white tiles. The number of the figure is asked for.")), (f"${r + 1}$", "arith", ("Түүнээс өмнөх дүрсийг бас шалгаарай.", "Check the figure before that one too."))],
             (f"$n$-р дүрсэд ${wx}$ цагаан, $4n + {2*s+4}$ будсан хавтан бий. $n = {r-1}$ үед ${wh(r-1)}$ ба ${gr(r-1)}$, $n = {r}$ үед ${wh(r)}$ ба ${gr(r)}$. " + (f"Нөхцөл анх $n = {r}$ үед биелнэ." if t == 1 else f"${t} \\cdot {gr(r)} = {t*gr(r)} < {wh(r)}$ тул нөхцөл анх $n = {r}$ үед биелнэ."), f"Figure $n$ has ${wx}$ white and $4n + {2*s+4}$ shaded tiles. For $n = {r-1}$ these are ${wh(r-1)}$ and ${gr(r-1)}$, for $n = {r}$ they are ${wh(r)}$ and ${gr(r)}$. " + (f"The condition first holds for $n = {r}$." if t == 1 else f"Since ${t} \\cdot {gr(r)} = {t*gr(r)} < {wh(r)}$, the condition first holds for $n = {r}$.")),
             ("$n$-р дүрсийн цагаан ба будсан хавтангийн тоог $n$-ээр бичээрэй.", "Write the numbers of white and shaded tiles of figure $n$ in terms of $n$."),
             [f"{wh(r)} > {t}*(({r}+2)*({r}+{s}+2)-{wh(r)})", f"{wh(r-1)} <= {t}*(({r-1}+2)*({r-1}+{s}+2)-{wh(r-1)})"], fig=tiles(s))


@D.kind("reverse", 2, [(3, -1, 2, 0, 2), (-1, 2, 5, -3, 3), (2, 1, -3, 0, Q(1, 2))])
def _(a, b, c, x0, s):
    xs = [x0 + s * i for i in range(4)]
    ys = [a * x * x + b * x + c for x in xs]
    d1 = [q - p for p, q in zip(ys, ys[1:])]
    d2 = d1[1] - d1[0]
    assert d2 == d1[2] - d1[1] == 2 * a * s * s
    T = table(["$x$", *map(n, xs)], [["$y$", *map(n, ys)]])
    step = ("$x$-ийн алхам $1$ биш. Алхмын квадратад бас хуваана.", "The step of $x$ is not $1$. Divide by the square of the step too.")
    return P(f"Хүснэгт $y = ax^2 + bx + c$ функцийн утгуудыг харуулна.{T}$a$-г олоорой.", f"The table shows values of a function $y = ax^2 + bx + c$.{T}Find $a$.",
             n(a), [(n(Q(d2) / 2), "arith", step), (n(d2), "halfway", ("Энэ нь хоёрдугаар эрэмбийн ялгавар. $a$-тай тэнцүү биш.", "That is the second difference. It is not equal to $a$.")), (n(Q(d2) / (2 * s)), "arith", ("Алхамд нь нэг л удаа хуваажээ. Алхмын квадрат орох ёстой.", "This divides by the step only once. The square of the step is needed.")), (n(d1[0]), "halfway", ("Энэ нь зөвхөн эхний хоёр утгын ялгавар.", "That is only the difference of the first two values.")), (n(-a), "sign")],
             (f"Дараалсан ялгавар: ${rat(d1[0])}$, ${rat(d1[1])}$, ${rat(d1[2])}$. Хоёрдугаар эрэмбийн ялгавар ${rat(d2)}$. $x$-ийн алхам ${rat(s)}$ тул $2a \\cdot {br(s) if Q(s).q == 1 else chr(92)+'left('+rat(s)+chr(92)+'right)'}^2 = {rat(d2)}$, эндээс $a = {rat(a)}$.", f"The first differences are ${rat(d1[0])}$, ${rat(d1[1])}$, ${rat(d1[2])}$, and the second difference is ${rat(d2)}$. The step of $x$ is ${rat(s)}$, so $2a \\cdot {br(s) if Q(s).q == 1 else chr(92)+'left('+rat(s)+chr(92)+'right)'}^2 = {rat(d2)}$, which gives $a = {rat(a)}$."),
             ("Ялгаврын ялгаврыг олоорой. $x$ хэдээр өсөж байгааг бас анзаараарай.", "Find the differences of the differences. Notice also the step of $x$."),
             [f"Eq({S(ys[2])} - 2*{S(ys[1])} + {S(ys[0])}, 2*{a}*{S(s)}**2)", f"Eq({S(ys[3])} - 2*{S(ys[2])} + {S(ys[1])}, 2*{a}*{S(s)}**2)"])


def matches(kind):
    """Figures 1, 2, 3 as sets of unit matches; returns the figure and the counts from the drawing itself."""
    pts, objs, cnt, x0 = {}, [], [], 0.0
    for nn in (1, 2, 3):
        E_ = set()
        if kind == "tri":
            P_ = lambda i, j: (i + j / 2, j * 3 ** .5 / 2)
            for i in range(nn):
                for j in range(nn - i):
                    E_ |= {((i, j), (i + 1, j)), ((i, j), (i, j + 1)), ((i, j + 1), (i + 1, j))}
            w = nn
        else:
            P_ = lambda i, j: (i, j)
            w = nn + (kind == "rect")
            E_ |= {((i, j), (i + 1, j)) for i in range(w) for j in range(nn + 1)} | {((i, j), (i, j + 1)) for i in range(w + 1) for j in range(nn)}
        for m_, (p, q) in enumerate(sorted(E_)):
            for t, v in (("a", p), ("b", q)):
                o = q if t == "a" else p
                (x, y), (x2, y2) = P_(*v), P_(*o)
                pts[f"{t}{nn}_{m_}"] = (x0 + x + 0.07 * (x2 - x), y + 0.07 * (y2 - y))
            objs.append(seg(f"a{nn}_{m_}", f"b{nn}_{m_}"))
        pts[f"n{nn}"] = (x0 + w / 2, -0.45)
        objs.append(note(f"n{nn}", str(nn)))
        cnt.append(len(E_))
        x0 += w + 0.9
    return geo_fig(pts, objs, height=140), cnt


MT = {"sq": ("2n(n + 1)", lambda k: 2 * k * (k + 1), "$n + 1$ хэвтээ эгнээ, $n + 1$ босоо багана бүрд $n$ шүдэнз байна", "There are $n + 1$ rows across and $n + 1$ columns up, each of $n$ matches"),
      "tri": ("\\frac{3n(n + 1)}{2}", lambda k: 3 * k * (k + 1) // 2, "Гурван чиглэл бүрд $1 + 2 + \\ldots + n = \\frac{n(n + 1)}{2}$ шүдэнз байна", "In each of the three directions there are $1 + 2 + \\ldots + n = \\frac{n(n + 1)}{2}$ matches"),
      "rect": ("2n^2 + 4n + 1", lambda k: 2 * k * k + 4 * k + 1, "Хэвтээ чиглэлд $(n + 1)(n + 1)$, босоо чиглэлд $n(n + 2)$ шүдэнз байна", "There are $(n + 1)(n + 1)$ matches across and $n(n + 2)$ matches up")}


@D.kind("figure", 3, [("sq", 200), ("tri", 100), ("rect", 250)])
def _(k, N):
    tx, f, mn, en = MT[k]
    fig, cnt = matches(k)
    assert cnt == [f(1), f(2), f(3)]
    r = max(i for i in range(1, 99) if f(i) <= N)
    lk = 3 + (N - cnt[2]) // (cnt[2] - cnt[1])
    return P(f"Зурагт шүдэнзээр хийсэн $1$, $2$, $3$-р дүрс байна. Дараагийн дүрсүүд ийм маягаар томорно. ${N}$ шүдэнзээр нэг л дүрс хийнэ. Хамгийн ихдээ хэддүгээр дүрсийг хийж чадах вэ?", f"The figure shows shapes number $1$, $2$ and $3$, made of matches. They keep growing in the same way. There are ${N}$ matches, and only one shape is made. What is the largest number of a shape that can be made?",
             f"${r}$", [(f"${lk}$", "linear"), (f"${r + 1}$", "arith", (f"Тэр дүрсэд ${N}$-аас олон шүдэнз хэрэгтэй.", f"That shape needs more than ${N}$ matches.")), (f"${f(r)}$", "halfway", ("Энэ нь дүрсэд орох шүдэнзний тоо. Дүрсийн дугаарыг асуусан.", "That is the number of matches in the shape. The number of the shape is asked for.")), (f"${r - 1}$", "arith", ("Дараагийн дүрсэд ч шүдэнз хүрэлцэнэ.", "There are enough matches for the next shape too."))],
             (f"{mn}: нийт ${tx}$. $n = {r}$ үед ${f(r)}$, $n = {r+1}$ үед ${f(r+1)}$. ${f(r)} \\le {N} < {f(r+1)}$ тул хариу ${r}$.", f"{en}: ${tx}$ in all. For $n = {r}$ this is ${f(r)}$, for $n = {r+1}$ it is ${f(r+1)}$. Since ${f(r)} \\le {N} < {f(r+1)}$, the answer is ${r}$."),
             ("Шүдэнзийг чиглэлээр нь ангилж тоолоорой.", "Count the matches by their direction."),
             [f"Eq({f(1)}, {cnt[0]})", f"Eq({f(3)}, {cnt[2]})", f"{f(r)} <= {N}", f"{f(r+1)} > {N}"], fig=fig)


@D.kind("multi-step", 2, [(1, 9, 10), (2, 8, 7), (1, 14, 12)])
def _(a, b, k):
    T_ = lambda i: a * i * i + b * i
    r = T_(k) - T_(k - 1)
    return P(f"Амфитеатрын урдаас тоолсон эхний $n$ эгнээнд нийт ${sf(a, b, 0).replace('x', 'n')}$ суудал бий. Зөвхөн ${k}$-р эгнээнд хэдэн суудал байгаа вэ?", f"In an open-air theatre the first $n$ rows, counted from the front, have ${sf(a, b, 0).replace('x', 'n')}$ seats altogether. How many seats are there in row ${k}$ alone?",
             f"${r}$", [(f"${T_(k)}$", "halfway", (f"Энэ нь эхний ${k}$ эгнээний нийт суудал.", f"That is the number of seats in the first ${k}$ rows together.")), (f"${T_(k + 1) - T_(k)}$", "arith", (f"Энэ нь дараагийн буюу ${k+1}$-р эгнээний суудал.", f"That is the next row, row ${k+1}$.")), (n(Q(T_(k), k)), "arith", ("Энэ нь нэг эгнээнд ногдох дундаж. Эгнээнүүд ижил биш.", "That is the average for one row. The rows are not equal.")), (f"${T_(1)}$", "arith", ("Энэ нь эхний эгнээний суудал.", "That is the number of seats in the first row."))],
             (f"${k}$ эгнээнд ${T_(k)}$, ${k-1}$ эгнээнд ${T_(k-1)}$ суудал. Ялгавар нь ${T_(k)} - {T_(k-1)} = {r}$.", f"${k}$ rows have ${T_(k)}$ seats and ${k-1}$ rows have ${T_(k-1)}$. The difference is ${T_(k)} - {T_(k-1)} = {r}$."),
             ("Нэг эгнээ бол хоёр нийт дүнгийн ялгавар.", "One row is the difference of two totals."),
             [f"Eq(({a}*{k}**2+{b}*{k})-({a}*({k}-1)**2+{b}*({k}-1)), {r})", f"Eq({r}-({T_(k-1)}-{T_(k-2)}), {2*a})"])


@D.kind("compare", 2, [(3, [1, 2, 4, 8], 10), (5, [1, 2, 4, 8], 6), (2, [1, 3, 9, 27], 5)])
def _(a, xs, x):
    ys = [a * v * v for v in xs]
    r, t = a * x * x, ys[1] // ys[0]
    i = max(j for j, v in enumerate(xs) if v < x)
    lo = Q(ys[i]) + (x - xs[i]) * Q(ys[i + 1] - ys[i], xs[i + 1] - xs[i]) if i + 1 < 4 else Q(ys[i] * 2)
    T = table(["$x$", *map(n, xs)], [["$y$", *map(n, ys)]])
    return P(f"Хүснэгт $y = ax^2$ эсвэл $y = a \\cdot b^x$ функцийн аль нэгнийх.{T}$x = {x}$ үеийн $y$-ийг олоорой.", f"The table belongs either to a function $y = ax^2$ or to a function $y = a \\cdot b^x$.{T}Find $y$ at $x = {x}$.",
             f"${r}$", [(f"${ys[-1] * t}$", "doubling", (f"Сүүлийн утгыг дахин {W(t, 'ins')} үржүүлжээ. Тэр нь $x = {xs[-1]*xs[1]}$ үеийн утга.", f"This multiplies the last value by ${t}$ once more. That is the value at $x = {xs[-1]*xs[1]}$.")), (n(lo), "linear", ("Хоёр баганын хооронд $y$ жигд өснө гэж үзжээ.", "This takes the growth of $y$ between two columns as constant.") if i + 1 < 4 else ("Хүснэгтийн сүүлийн утгыг $2$ дахин авчээ. $x$ тэгж өсөөгүй.", "This doubles the last value of the table. $x$ did not grow like that.")), (f"${a * x}$", "arith", ("$x$-ийг квадрат зэрэгт дэвшүүлээгүй байна.", "$x$ was not squared.")), (f"${(a * x) ** 2}$", "arith", ("$a$-г бас квадрат зэрэгт дэвшүүлжээ.", "$a$ was squared too."))],
             (f"$x$ нь ${xs[1]}$ дахин өсөхөд $y$ нь ${t} = {xs[1]}^2$ дахин өсөж байна. Илтгэгч функц бол $x$-ийг ижил тоогоор нэмэхэд $y$ ижил дахин өсөх байсан. Иймд $y = {a}x^2$, $x = {x}$ үед $y = {r}$.", f"When $x$ is multiplied by ${xs[1]}$, $y$ is multiplied by ${t} = {xs[1]}^2$. For an exponential function $y$ would be multiplied by the same number when the same number is added to $x$. So $y = {a}x^2$, and at $x = {x}$ we get $y = {r}$."),
             ("$x$ нэмэгдэж байна уу, үржигдэж байна уу?", "Is something being added to $x$, or is $x$ being multiplied?"),
             [f"Eq({a}*{xs[j]}**2, {ys[j]})" for j in range(4)] + [f"Eq({a}*{x}**2, {r})", f"Ne(Rational({ys[1]},{ys[0]})**{xs[2]-xs[1]}, Rational({ys[2]},{ys[1]})**{xs[1]-xs[0]})"])


@D.kind("multi-step", 3, [(3, 12, 1), (5, 16, 1), (2, 20, -1)])
def _(p, q, s):
    f = lambda i: s * (i - p) * (i - q)
    cnt = [i for i in range(1, 500) if (f(i) < f(1) if s > 0 else f(i) > f(1))]
    r, last = len(cnt), p + q - 1
    assert cnt == list(range(2, last)) and f(last) == f(1)
    fm = f"(n - {p})(n - {q})" if s > 0 else f"(n - {p})({q} - n)"
    w = ("бага", "less") if s > 0 else ("их", "greater")
    return P(f"Дараалал $a_n = {fm}$ томьёогоор өгөгдөв, $n = 1, 2, 3, \\ldots$. Эхний гишүүн $a_1$-ээс {w[0]} хэдэн гишүүн байгаа вэ?", f"A sequence is given by $a_n = {fm}$ for $n = 1, 2, 3, \\ldots$. How many of its terms are {w[1]} than the first term $a_1$?",
             f"${r}$", [(f"${q - p - 1}$", "arith", ("$a_1$-тэй биш, тэгтэй жишжээ.", "This compares the terms with zero, not with $a_1$.")), (f"${last}$", "arith", (f"$a_1$ ба $a_{{{last}}}$ хоорондоо тэнцүү тул тэднийг тоолохгүй.", f"$a_1$ and $a_{{{last}}}$ are equal, so they are not counted.")), (f"${r + 1}$", "arith", ("Хоёр захын нэгийг илүү тоолжээ.", "One of the two ends was counted too many."))],
             (f"Тэнхлэг нь $n = {rat(Q(p+q, 2))}$. $a_1$-ийн тэгш хэмтэй гишүүн нь $a_{{{last}}}$, $1 + {last} = {p} + {q}$. Тэдний хооронд $n = 2$-оос ${last-1}$ хүртэл ${r}$ гишүүн бий.", f"The axis is $n = {rat(Q(p+q, 2))}$. The mirror term of $a_1$ is $a_{{{last}}}$, because $1 + {last} = {p} + {q}$. Between them, from $n = 2$ to ${last-1}$, there are ${r}$ terms."),
             ("$a_1$-тэй тэнцүү өөр нэг гишүүнийг тэгш хэмээр олоорой.", "Use symmetry to find another term equal to $a_1$."),
             [f"Eq(({s})*(1-{p})*(1-{q}), ({s})*({last}-{p})*({last}-{q}))", f"Eq({last}-2, {r})"])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Параболыг зөөх, сунгах", "Moving and stretching"),
         ("Эхлээд сунгаад, дараа нь зөөвөл оройн хэлбэр шууд гарна. Өөр дараалал өөр график өгч болно.", "Stretch first and then shift, and vertex form appears at once. Another order can give another graph."),
         ("Хувиргалтын үр дүнг цэг, орой, графикаас таньж, буцааж бодох.", "Follow a transformation on a point, a vertex or a graph, and work backwards."),
         ("$y = a(x - h)^2 + k$: $y = x^2$-ын өндөр бүрийг $a$-гаар үржүүлж, дараа нь $h$ нэгж баруун тийш, $k$ нэгж дээш зөөнө.", "$y = a(x - h)^2 + k$: multiply every height of $y = x^2$ by $a$, then move $h$ units right and $k$ units up."))


@E.kind("direct", 1, [(-2, -1, 5, 3), (Q(1, 2), 4, -3, -2), (3, -2, -7, 2)])
def _(a, h, k, x):
    X2, Y2 = x + h, a * x * x + k
    mv = (f"{'баруун' if h > 0 else 'зүүн'} тийш ${abs(h)}$ нэгж, {'дээш' if k > 0 else 'доош'} ${abs(k)}$ нэгж", f"${abs(h)}$ units {'right' if h > 0 else 'left'} and ${abs(k)}$ units {'up' if k > 0 else 'down'}")
    if abs(h) == 1:
        mv = (mv[0], mv[1].replace("$1$ units", "$1$ unit"))
    return P(f"$y = x^2$ графикийн цэг бүрийн $y$-ийг ${rat(a)}$ гэсэн тоогоор үржүүлж, дараа нь графикийг {mv[0]} зөөв. Анх $x = {x}$ байсан цэг хаана очсон бэ? Координатыг нь бичээрэй.", f"The $y$ of every point of the graph of $y = x^2$ is multiplied by ${rat(a)}$, and then the graph is moved {mv[1]}. Where does the point go that had $x = {x}$ at first? Write its coordinates.",
             pr(X2, Y2), [(pr(x - h, Y2), "sign", ("Хажуу тийш эсрэг зүгт зөөжээ. Энд цэгийг өөрийг нь зөөж байна.", "The sideways move goes the wrong way. Here the point itself is moved.")), (pr(X2, a * (x * x + k)), "arith", ("Эхлээд зөөгөөд дараа нь үржүүлжээ.", "This moves first and multiplies afterwards.")), (pr(X2, x * x + k), "a-forgotten", (f"$y$-ийг ${rat(a)}$ гэсэн тоогоор үржүүлээгүй байна.", f"The $y$ was not multiplied by ${rat(a)}$.")), (pr(x, a * x * x), "halfway", ("Энэ нь зөвхөн үржүүлсний дараах байрлал.", "That is the position after the multiplication only."))],
             (f"${pt(x, x*x)} \\to {pt(x, a*x*x)} \\to {pt(X2, Y2)}$. Шалгавал $y = {vf(a, h, k)}$ дээр байна.", f"${pt(x, x*x)} \\to {pt(x, a*x*x)} \\to {pt(X2, Y2)}$. Check: it lies on $y = {vf(a, h, k)}$."),
             ("Нэг цэгийг алхам алхмаар дагаарай.", "Follow one point step by step."),
             [f"Eq({S(a)}*(({X2})-({h}))**2+({k}), {S(Y2)})", f"Eq({x}+({h}), {X2})"])


@E.kind("reverse", 2, [(3, 1, 6), (Q(1, 2), -2, 3), (4, 3, 10)])
def _(a, h, k):
    r = Q(k) / a
    side = ("баруун", "right") if h > 0 else ("зүүн", "left")
    un = "unit" if abs(h) == 1 else "units"
    return P(f"Билгүүн $y = x^2$ графикийг эхлээд {side[0]} тийш ${abs(h)}$ нэгж, дээш хэдэн нэгж зөөв. Дараа нь бүх цэгийн $y$-ийг ${rat(a)}$ гэсэн тоогоор үржүүлэхэд $y = {vf(a, h, k)}$ гарчээ. Тэр дээш хэдэн нэгж зөөсөн бэ?", f"Bilguun first moved the graph of $y = x^2$ ${abs(h)}$ {un} {side[1]} and some units up. Then he multiplied the $y$ of every point by ${rat(a)}$ and got $y = {vf(a, h, k)}$. How many units up did he move it?",
             n(r), [(n(k), "arith", ("Зөөсний дараа үржүүлсэн тул шилжилт өөрөө ч үржигдсэн.", "He multiplied after moving, so the shift was multiplied too.")), (n(a * k), "arith", ("Үржүүлэх биш, буцааж хуваах ёстой.", "Work backwards: divide, do not multiply.")), (n(k - a), "arith", ("Хасах биш, хуваана.", "Divide, do not subtract."))],
             (f"Дээш $t$ нэгж зөөвөл $y = {sq(h)} + t$. Үржүүлбэл $y = {co(a)}{sq(h)} + {co(a)}t$. ${co(a)}t = {k}$ тул $t = {rat(r)}$.", f"After moving $t$ units up, $y = {sq(h)} + t$. Multiplying gives $y = {co(a)}{sq(h)} + {co(a)}t$. From ${co(a)}t = {k}$ we get $t = {rat(r)}$."),
             ("Дээш $t$ нэгж зөөсөн гээд, үржүүлсний дараах тэгшитгэлийг бичээрэй.", "Say he moved it $t$ units up and write the equation after the multiplication."),
             [f"Eq({S(a)}*{S(r)}, {k})", f"Eq(expand({S(a)}*((Symbol('x')-({h}))**2+{S(r)}) - ({S(a)}*(Symbol('x')-({h}))**2+({k}))), 0)"])


@E.kind("find-the-mistake", 2, [(5, 1, 0, 0), (-3, -4, 0, 0), (4, -3, 0, 2)])
def _(h, k, p, q):
    # the wish: vertex to (p, q); the pupil adds the shift the wrong way inside, the right way outside
    dx, dy = p - h, q - k
    # inside he writes (x - h + dx): the vertex goes to h - dx
    h2 = h - dx
    assert h2 != p
    inner = f"x {sg(-h)} {sg(dx)}"
    mv = (f"${abs(dx)}$ нэгж {'баруун' if dx > 0 else 'зүүн'} тийш, ${abs(dy)}$ нэгж {'дээш' if dy > 0 else 'доош'}", f"${abs(dx)}$ units {'right' if dx > 0 else 'left'} and ${abs(dy)}$ {'unit' if abs(dy) == 1 else 'units'} {'up' if dy > 0 else 'down'}")
    return P(f"Дорж $y = {vf(1, h, k)}$ графикийг {mv[0]} зөөх гээд $y = ({inner})^2 {sg(k)} {sg(dy)}$ гэж бичсэн нь буруу. Доржийн бичсэн параболын орой үнэндээ хаана байна вэ?", f"Dorj wanted to move the graph of $y = {vf(1, h, k)}$ {mv[1]}. He wrote $y = ({inner})^2 {sg(k)} {sg(dy)}$, which is wrong. Where is the vertex of the parabola that Dorj wrote?",
             pr(h2, q), [(pr(p, q), "arith", ("Дорж тийш нь зөөхийг хүссэн. Түүний тэгшитгэл өөр график өгнө.", "That is where Dorj wanted it. His equation gives another graph.")), (pr(-h2, q), "inside-sign"), (pr(h, k), "arith", ("Энэ нь анхны параболын орой.", "That is the vertex of the first parabola.")), (pr(h2, k), "halfway", ("$y$ чиглэлийн шилжилтийг тооцоогүй байна.", "The shift in the $y$ direction is left out."))],
             (f"Доржийн тэгшитгэл нь $y = {vf(1, h2, q)}$, орой нь ${pt(h2, q)}$. Хаалтан дотор тэмдэг эсрэгээр байх ёстой байсан.", f"Dorj's equation is $y = {vf(1, h2, q)}$, with vertex ${pt(h2, q)}$. Inside the bracket the sign should have been the opposite one."),
             ("Доржийн тэгшитгэлийг эхлээд хялбарчлаарай.", "First simplify Dorj's equation."),
             [f"Eq(solve(diff((Symbol('x')-({h})+({dx}))**2, Symbol('x')))[0], {h2})", f"Eq({k}+({dy}), {q})"])


@E.kind("figure", 2, [((-2, -4), (4, 2), 1), ((-3, 1), (1, 5), Q(1, 2)), ((2, -5), (-4, -1), 1)])
def _(A_, B_, a):
    c = (Q(A_[0] + B_[0], 2), Q(A_[1] + B_[1], 2))
    G = (-6, 6)
    p1, p2 = curve(V(a, *A_), G, G, n=120), curve(V(-a, *B_), G, G, n=120)
    d = (B_[0] - A_[0], B_[1] - A_[1])
    return P("Зурагт хоёр парабол байна. Дээшээ нээгдсэн улбар шар параболыг $M$ цэгийн орчинд $180^\\circ$ эргүүлэхэд доошоо нээгдсэн цэнхэр парабол дээр яг бууна. $M$ цэгийн координатыг олоорой.", "The figure shows two parabolas. The orange one, which opens up, is turned through $180^\\circ$ about a point $M$ and lands exactly on the blue one, which opens down. Find the coordinates of $M$.",
             pr(*c), [(pr(*A_), "arith", ("Энэ нь улбар шар параболын орой. Түүнийг тойруулбал орой байрандаа үлдэнэ.", "That is the vertex of the orange parabola. Turning about it leaves the vertex in place.")), (pr(*d), "arith", ("Энэ нь нэг оройгоос нөгөө хүртэлх шилжилт. Зөөхийг биш, эргүүлэхийг асуусан.", "That is the shift from one vertex to the other. The question is about a turn, not a shift.")), (pr(A_[0] + B_[0], A_[1] + B_[1]), "halfway", ("Хоёр оройн координатыг нэмжээ. Дундаж цэг хэрэгтэй.", "The coordinates of the vertices were added. The midpoint is needed.")), (pr(*B_), "arith", ("Энэ нь цэнхэр параболын орой.", "That is the vertex of the blue parabola."))],
             (f"$180^\\circ$ эргүүлэхэд ${pt(*A_)}$ орой ${pt(*B_)}$ орой дээр очно. Эргүүлэлтийн төв нь тэдний дундаж цэг: ${pt(*c)}$.", f"The half turn takes the vertex ${pt(*A_)}$ to the vertex ${pt(*B_)}$. The centre of the turn is their midpoint, ${pt(*c)}$."),
             ("Орой нь оройдоо очно. Төв нь хаана байх вэ?", "A vertex goes to a vertex. Where must the centre be?"),
             [f"Eq(expand(2*{S(c[1])} - ({S(a)}*(2*{S(c[0])}-Symbol('x')-({A_[0]}))**2+({A_[1]})) - (-{S(a)}*(Symbol('x')-({B_[0]}))**2+({B_[1]}))), 0)"],
             fig=plane(paths=p1 + p2, blue=list(range(len(p1), len(p1) + len(p2)))))


@E.kind("figure", 3, [(1, -3, -2, 3, 2, 1), (-1, -2, 5, 5, 1, 1), (Q(1, 2), 2, -3, -3, -1, -1)])
def _(a, h, k, x, y, s):
    f = lambda t: a * (Q(t) - h) ** 2 + k
    xs = [t for t in range(-6, 7) if f(t) == y]
    ds = sorted(s * (x - t) for t in xs)
    assert len(ds) == 2 and ds[0] > 0
    G = (-6, 6)
    mid = s * (x - h)
    d_ = ("баруун", "right") if s > 0 else ("зүүн", "left")
    return P(f"Зурагт байгаа параболыг $d$ нэгж {d_[0]} тийш зөөхөд $P$ цэгийг дайрна, $d > 0$. $d$-ийн боломжит хоёр утгыг олоорой.", f"When the parabola in the figure is moved $d$ units to the {d_[1]}, $d > 0$, it passes through $P$. Find both possible values of $d$.",
             ls(ds), [(f"${mid}$", "arith", ("Энэ нь оройг $P$-гийн доор эсвэл дээр авчрах зай. Парабол дээрх $P$-тэй ижил өндөртэй цэгийг зөөх ёстой.", "That brings the vertex above or below $P$. Move a point of the parabola that is at the height of $P$.")), (ls([ds[0], mid]), "arith", ("Нэг утга нь зөв. Нөгөөг нь параболын нөгөө талаас олоорой.", "One value is right. Find the other from the other side of the parabola.")), (ls([mid, ds[1]]), "arith", ("Нэг утга нь зөв. Нөгөөг нь параболын нөгөө талаас олоорой.", "One value is right. Find the other from the other side of the parabola.")), (ls(xs), "halfway", ("Эдгээр нь $P$-тэй ижил өндөртэй цэгүүдийн $x$. Тэндээс $P$ хүртэлх зайг олоорой.", "Those are the $x$ of the points at the height of $P$. Find how far they are from $P$."))],
             (f"$P{pt(x, y)}$. Парабол $y = {y}$ өндөрт ${pt(xs[0], y)}$ ба ${pt(xs[1], y)}$ цэгийг дайрна. Эдгээрээс $P$ хүртэл ${s*(x-xs[0])}$ ба ${s*(x-xs[1])}$ нэгж.", f"$P{pt(x, y)}$. At the height $y = {y}$ the parabola has the points ${pt(xs[0], y)}$ and ${pt(xs[1], y)}$. From them to $P$ it is ${s*(x-xs[0])}$ and ${s*(x-xs[1])}$ units."),
             ("Параболын ямар цэг $P$ дээр очиж чадах вэ? Хажуу тийш зөөхөд өндөр өөрчлөгдөхгүй.", "What points of the parabola can land on $P$? A sideways move does not change the height."),
             [f"Eq({S(a)}*(({x})-({s*d})-({h}))**2+({k}), {y})" for d in ds],
             fig=plane(paths=curve(V(a, h, k), G, G, n=120), points=[(x, y, "P")]))


@E.kind("figure", 2, [(3, Q(1, 4)), (Q(1, 2), Q(1, 2)), (-2, Q(1, 4))])
def _(a, u_):
    f, g = (lambda t: float(u_) * t * t), (lambda t: float(a * u_) * t * t)
    y = (0, 6) if a > 0 else (-4, 3)
    fig = gf([f, g], -4, 4, 1, y, pi=False, nox=True, noy=True, blue=(1,), height=190)
    hg = lambda t: (rat(u_ * t * t), rat(a * u_ * t * t))
    t = 2
    return P("Зурагт $y = x^2$ (улбар шар) ба $y = ax^2$ (цэнхэр) функцийн график байна. Хоёр тэнхлэгийн хуваарь өөр өөр бөгөөд тоог нь бичээгүй. $a$-г олоорой.", "The figure shows the graphs of $y = x^2$ (orange) and $y = ax^2$ (blue). The two axes have different scales, and no numbers are written on them. Find $a$.",
             n(a), [(n(1 / Q(a)), "arith", ("Харьцааг урвуугаар авчээ. Цэнхэр өндрийг улбар шар өндөрт хуваана.", "The ratio is upside down. Divide the blue height by the orange one.")), (n(-a), "sign", ("Цэнхэр парабол аль тийш нээгдэж байгааг хараарай.", "See which way the blue parabola opens.")), (n(a * u_), "arith", ("Торны нүдийг тоо гэж уншжээ. Улбар шар графиктай жиших ёстой.", "This reads squares of the grid as numbers. Compare with the orange graph.")), (n(a * a), "arith", ("Харьцааг дахин квадрат зэрэгт дэвшүүлэх шаардлагагүй.", "There is no need to square the ratio."))],
             (f"Тэнхлэгээс ижил зайд хоёр өндрийг жишнэ. ${t}$ нүд баруун тийш улбар шар график ${hg(t)[0]}$ нүд, цэнхэр нь ${hg(t)[1]}$ нүдний өндөрт байна. $x^2$-ыг $a$-гаар үржүүлсэн тул $a = {rat(a)}$.", f"Compare the two heights at the same distance from the axis. ${t}$ squares to the right the height of the orange graph in squares is ${hg(t)[0]}$ and that of the blue one is ${hg(t)[1]}$. Since $x^2$ is multiplied by $a$, we get $a = {rat(a)}$."),
             ("Нэг босоо шулуун дээр хоёр графикийн өндрийг жишээрэй.", "Compare the heights of the two graphs on one vertical line."),
             [f"Eq(({S(a*u_)}*{t}**2)/({S(u_)}*{t}**2), {S(a)})"], fig=fig)


@E.kind("multi-step", 3, [(-5, -7, 1), (-8, -14, 1), (-6, 4, -1)])
def _(h, k, s):
    hit = [t for t in range(0, 60) if (h + t) ** 2 + k + s * t == 0]
    r = hit[0]
    assert len(hit) == 2 and r > 0
    w = ("дээш", "up") if s > 0 else ("доош", "down")
    v = lambda t: (h + t, k + s * t)
    y0 = lambda t: (h + t) ** 2 + k + s * t
    return P(f"Дэлгэц дээр $y = {vf(1, h, k)}$ парабол байна. Алхам бүрд бүхэл параболыг $1$ нэгж баруун тийш, $1$ нэгж {w[0]} зөөнө. Хэддүгээр алхмын дараа парабол анх удаа $(0,\\ 0)$ цэгийг дайрах вэ?", f"The parabola $y = {vf(1, h, k)}$ is on a screen. In every step the whole parabola moves $1$ unit right and $1$ unit {w[1]}. After how many steps does it pass through $(0,\\ 0)$ for the first time?",
             f"${r}$", [(f"${hit[1]}$", "arith", ("Тэр үед бас дайрна, гэхдээ анх удаа биш.", "It passes through it then too, but not for the first time.")), (f"${-h}$", "arith", ("Тэр үед орой $y$ тэнхлэг дээр ирнэ, гэхдээ $(0,\\ 0)$ цэгт биш.", "Then the vertex reaches the $y$-axis, but not the point $(0,\\ 0)$.")), (f"${r - 1}$", "arith", ("Тэр алхмын дараа $x = 0$ үед $y$ тэг биш байна.", "After that step $y$ is not zero at $x = 0$."))],
             (f"$n$ алхмын дараа орой $({h} + n,\\ {k} {'+' if s > 0 else '-'} n)$ цэгт очно. $x = 0$ үед $y = ({h} + n)^2 {sg(k)} {'+' if s > 0 else '-'} n$. $n = {r-1}$ үед ${y0(r-1)}$, $n = {r}$ үед $0$. Түүнээс өмнө тэг болохгүй.", f"After $n$ steps the vertex is at $({h} + n,\\ {k} {'+' if s > 0 else '-'} n)$. At $x = 0$ we get $y = ({h} + n)^2 {sg(k)} {'+' if s > 0 else '-'} n$. For $n = {r-1}$ this is ${y0(r-1)}$ and for $n = {r}$ it is $0$. It is not zero earlier."),
             ("$n$ алхмын дараах оройг бичээд, $x = 0$ үеийн $y$-ийг $n = 1, 2, 3, \\ldots$ гэж шалгаарай.", "Write the vertex after $n$ steps and test the $y$ at $x = 0$ for $n = 1, 2, 3, \\ldots$."),
             [f"Eq(({h}+{r})**2+({k})+({s})*{r}, 0)"] + [f"Ne(({h}+{t})**2+({k})+({s})*{t}, 0)" for t in range(0, r)])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Парабол ба дүрс", "Parabolas and shapes"),
          ("Дүрсийн талбай, өнцөг, дундаж цэгийг параболын цэгүүдтэй холбоно.", "Areas, angles and midpoints of figures are linked to points of a parabola."),
          ("Дүрсээс квадрат функц гаргаж авах, параболын цэгүүдээр дүрсийн хэмжээг олох.", "Get a quadratic function from a figure, and measure a figure through points of a parabola."),
          ("Цэгийн координатыг тэгшитгэлээс нь бичээд, талбай, зай, налалтаар нь тооцно.", "Write the coordinates of the points from the equation, then work with areas, distances and slopes."))


@F_.kind("figure", 1, [(1, 2, 4), (1, -1, 5), (2, 1, 5)])
def _(a, p, q):
    c = a * p * q
    m2 = p + q
    f = V(a, Q(p + q, 2), -a * Q(q - p, 2) ** 2)
    r = Q(q - p + m2, 2) * abs(c)
    lo = -a * Q(q - p, 2) ** 2
    X0, X1 = min(0, p) - 1, max(q, m2) + 1
    Y0, Y1 = float(lo) - 1, max(c, 0) + 2 + (3 if c < 0 else 0)
    ext = 0.6 if a == 1 else 0.35
    lo_x, hi_x = min(0, p), max(m2, q)
    return P(f"$y = {ff(a, p, q)}$ парабол $x$ тэнхлэгийг $A$, $B$ цэгт, $y$ тэнхлэгийг $C$ цэгт огтолно. Параболын $D$ цэг $C$-тэй ижил өндөртэй. $ABDC$ трапецын талбайг олоорой. Зураг масштабгүй.", f"The parabola $y = {ff(a, p, q)}$ crosses the $x$-axis at $A$ and $B$ and the $y$-axis at $C$. Point $D$ of the parabola is at the same height as $C$. Find the area of the trapezoid $ABDC$. Not to scale.",
             n(r), [(n(2 * r), "arith", ("Суурийн нийлбэрийг $2$-т хуваагаагүй байна.", "The sum of the bases was not divided by $2$.")), (n(Q((q - p) * abs(c), 2)), "halfway", ("Энэ нь зөвхөн $ABC$ гурвалжны талбай.", "That is the area of triangle $ABC$ only.")), (n(m2 * abs(c)), "arith", ("Трапецыг тэгш өнцөгт гэж бодсон байна.", "This takes the trapezoid for a rectangle.")), (n((q - p) * abs(c)), "arith", ("Хоёр суурь тэнцүү биш.", "The two bases are not equal."))],
             (f"$A{pt(p, 0)}$, $B{pt(q, 0)}$, $C{pt(0, c)}$. Тэнхлэг $x = {rat(Q(m2, 2))}$ тул $D{pt(m2, c)}$. $AB = {q-p}$, $CD = {m2}$, өндөр ${abs(c)}$: $\\frac{{{q-p} + {m2}}}{{2}} \\cdot {abs(c)} = {rat(r)}$.", f"$A{pt(p, 0)}$, $B{pt(q, 0)}$, $C{pt(0, c)}$. The axis is $x = {rat(Q(m2, 2))}$, so $D{pt(m2, c)}$. $AB = {q-p}$, $CD = {m2}$ and the height is ${abs(c)}$: $\\frac{{{q-p} + {m2}}}{{2}} \\cdot {abs(c)} = {rat(r)}$."),
             ("$D$ цэг $C$-тэй тэгш хэмтэй. Тэнхлэг хаана байна?", "$D$ is the mirror image of $C$. Where is the axis?"),
             [f"Eq({a}*({m2}-({p}))*({m2}-({q})), {c})", f"Eq(({q}-({p})+{m2})*Abs({c})/Integer(2), {S(r)})"],
             fig=sk([(f, lo_x - ext, hi_x + ext)], (X0, X1), (Y0, Y1), pts={"A": (p, 0), "B": (q, 0), "C": (0, c), "D": (m2, c)}, segs=[seg("A", "C"), seg("C", "D"), seg("D", "B")]))


@F_.kind("figure", 2, [((Q(1, 2), 0, -4), -2, 4), ((-1, -1, 5), -4, 0), ((1, 2, -5), 0, 5)])
def _(v, x1, x2):
    a, h, k = v
    f = lambda t: a * (Q(t) - h) ** 2 + k
    A_, B_, V_ = (x1, f(x1)), (x2, f(x2)), (h, k)
    ar = lambda p, q, r: abs((q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])) / Q(2)
    r = ar(A_, B_, V_)
    P3 = [A_, B_, V_]
    w = max(p[0] for p in P3) - min(p[0] for p in P3)
    hh = max(p[1] for p in P3) - min(p[1] for p in P3)
    tr = lambda p, q: Q(abs((p[0] - q[0]) * (p[1] - q[1]))) / 2
    cut = [tr(A_, V_), tr(V_, B_), tr(A_, B_)]
    assert w * hh - sum(cut) == r
    m = Q(B_[1] - A_[1], x2 - x1)
    G = (-6, 6)
    return P("Зурагт шулуун параболыг $A$, $B$ цэгт огтолж байна. $V$ бол параболын орой. $ABV$ гурвалжны талбайг олоорой.", "In the figure a line meets a parabola at $A$ and $B$, and $V$ is the vertex of the parabola. Find the area of triangle $ABV$.",
             n(r), [(n(w * hh / Q(2)), "arith", ("Гурвалжныг хүрээлсэн тэгш өнцөгтийн хагасыг авчээ.", "That is half of the rectangle around the triangle.")), (n(2 * r), "arith", ("$2$-т хуваагаагүй байна.", "The division by $2$ is missing.")), (n(w * hh), "halfway", ("Энэ нь хүрээлсэн тэгш өнцөгтийн талбай. Гурван буланг хасаарай.", "That is the rectangle around the triangle. Take away the three corners.")), (n(sum(cut)), "halfway", ("Энэ нь хасах гурван булангийн нийт талбай.", "That is the total area of the three corners to be taken away."))],
             (f"$A{pt(*A_)}$, $B{pt(*B_)}$, $V{pt(*V_)}$. Хүрээлсэн тэгш өнцөгтийн талбай ${rat(w)} \\cdot {rat(hh)} = {rat(w*hh)}$. Гурван булангийн гурвалжны талбай ${rat(cut[0])}$, ${rat(cut[1])}$, ${rat(cut[2])}$. ${rat(w*hh)} - {rat(sum(cut))} = {rat(r)}$.", f"$A{pt(*A_)}$, $B{pt(*B_)}$, $V{pt(*V_)}$. The rectangle around the triangle has area ${rat(w)} \\cdot {rat(hh)} = {rat(w*hh)}$. The three corner triangles have areas ${rat(cut[0])}$, ${rat(cut[1])}$, ${rat(cut[2])}$. ${rat(w*hh)} - {rat(sum(cut))} = {rat(r)}$."),
             ("Гурвалжныг талууд нь торны дагуу байх тэгш өнцөгтөөр хүрээлээрэй.", "Put the triangle into a rectangle whose sides follow the grid."),
             [f"Eq(Abs(({x2}-({x1}))*({S(k)}-({S(A_[1])}))-({h}-({x1}))*({S(B_[1])}-({S(A_[1])})))/2, {S(r)})"],
             fig=plane(paths=curve(V(a, h, k), G, G, n=120), lines=[(m, A_[1] - m * x1)], points=[(float(x1), float(A_[1]), "A"), (float(x2), float(B_[1]), "B"), (h, k, "V")]))


@F_.kind("figure", 2, [(10, 6, 1, 1), (14, 8, 3, 1), (12, 9, 1, 2)])
def _(a, b, p, q):
    # DP = p x on the top side, BQ = q x on the right side
    c1, c2 = Q(a * b, 2), Q(p * q, 2)
    t = sp.symbols("t")
    S_ = sp.expand(a * b - sp.Rational(1, 2) * b * p * t - sp.Rational(1, 2) * (a - p * t) * (b - q * t) - sp.Rational(1, 2) * a * q * t)
    assert sp.expand(S_ - (c1 - c2 * t ** 2)) == 0
    e = lambda c0, c1_, c2_: "$S = " + rat(c0) + (f" {'-' if c1_ < 0 else '+'} {'' if abs(c1_) == 1 else rat(abs(c1_))}x" if c1_ else "") + (f" {'-' if c2_ < 0 else '+'} {'' if abs(c2_) == 1 else rat(abs(c2_))}x^2" if c2_ else "") + "$"
    x0 = 3 if p == 1 and q == 1 else 2.6
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "P": (p * x0, b), "Q": (a, q * x0)}
    lab = lambda k: "x" if k == 1 else f"{k}x"
    fig = geo_fig(pts, [seg("A", "B", a), seg("B", "Q", lab(q)), seg("Q", "C"), seg("C", "P"), seg("P", "D", lab(p)), seg("D", "A", b), polygon("A", "P", "Q", fill=True)], show=list("ABCDPQ"), height=180)
    return P(f"$ABCD$ тэгш өнцөгтийн талууд ${a}$ ба ${b}$. Зурагт үзүүлснээр $DP = {lab(p)}$, $BQ = {lab(q)}$. Будсан гурвалжны талбай $S$-ийг $x$-ээр илэрхийлж хялбарчлаад $S = \\ldots$ хэлбэрээр бичээрэй.", f"The sides of the rectangle $ABCD$ are ${a}$ and ${b}$. As the figure shows, $DP = {lab(p)}$ and $BQ = {lab(q)}$. Express the area $S$ of the shaded triangle in terms of $x$, simplify it and write it in the form $S = \\ldots$.",
             e(c1, 0, -c2), [(e(c1, 0, c2), "sign", ("Хаалтын өмнөх хасах тэмдэг хаалтан доторх $x^2$-ын тэмдгийг бас өөрчилнө.", "The minus before the bracket changes the sign of $x^2$ inside it too.")), (e(a * b, 0, -2 * c2), "arith", ("Гурвалжны талбайг $2$-т хуваана.", "The areas of triangles are divided by $2$.")), (e(c1, 0, 0), "arith", ("$x$-тэй гишүүнүүд хураагдана, харин $x^2$ үлдэнэ.", "The terms with $x$ cancel, but $x^2$ stays."))],
             (f"Гурван буланг хасна: $S = {a*b} - \\frac{{{b} \\cdot {lab(p)}}}{{2}}$ $- \\frac{{({a} - {lab(p)})({b} - {lab(q)})}}{{2}}$ $- \\frac{{{a} \\cdot {lab(q)}}}{{2}}$. Хаалт нээхэд $x$-тэй гишүүнүүд хураагдаж {e(c1, 0, -c2)} үлдэнэ.", f"Take away three corners: $S = {a*b} - \\frac{{{b} \\cdot {lab(p)}}}{{2}}$ $- \\frac{{({a} - {lab(p)})({b} - {lab(q)})}}{{2}}$ $- \\frac{{{a} \\cdot {lab(q)}}}{{2}}$. When the brackets are opened, the terms with $x$ cancel and {e(c1, 0, -c2)} is left."),
             ("Тэгш өнцөгтөөс будаагүй гурван тэгш өнцөгт гурвалжныг хасаарай.", "Take the three unshaded right triangles away from the rectangle."),
             [f"Eq(expand({a*b} - Rational(1,2)*{b}*{p}*Symbol('x') - Rational(1,2)*({a}-{p}*Symbol('x'))*({b}-{q}*Symbol('x')) - Rational(1,2)*{a}*{q}*Symbol('x') - ({S(c1)} - {S(c2)}*Symbol('x')**2)), 0)"], fig=fig)


@F_.kind("figure", 3, [(12, 8), (10, 6), (16, 12)])
def _(a, b):
    f = lambda x: 2 * Q(x) ** 2 - (a + b) * x + a * b
    h = Q(a + b, 4)
    r = f(h)
    assert 0 < h < b and r > 0
    x0 = b * 0.3
    pts = {"A": (0, 0), "B": (a, 0), "C": (a, b), "D": (0, b), "P": (x0, 0), "Q": (a, x0), "R": (a - x0, b), "S": (0, b - x0)}
    fig = geo_fig(pts, [seg("A", "P", "x"), seg("P", "B"), seg("B", "Q", "x"), seg("Q", "C"), seg("C", "R", "x"), seg("R", "D"), seg("D", "S", "x"), seg("S", "A"), polygon("P", "Q", "R", "S", fill=True)], show=list("ABCDPQRS"), height=190)
    return P(f"$AB = {a}$, $BC = {b}$ талтай тэгш өнцөгтийн тал бүр дээр зурагт үзүүлснээр $AP = BQ = CR = DS = x$ хэрчим авав. Будсан $PQRS$ дөрвөн өнцөгтийн талбайн хамгийн бага утгыг олоорой. Зураг масштабгүй.", f"On the sides of a rectangle with $AB = {a}$ and $BC = {b}$ the segments $AP = BQ = CR = DS = x$ are marked as in the figure. Find the least possible area of the shaded quadrilateral $PQRS$. Not to scale.",
             n(r), [(n(h), "halfway", ("Энэ нь $x$-ийн утга. Талбайг нь бодоорой.", "That is the value of $x$. Work out the area.")), (n(f(b)), "arith", ("Энэ нь $x$ хамгийн их байх үеийн талбай. Орой нь түүнээс өмнө.", "That is the area for the greatest possible $x$. The vertex comes earlier.")), (n(Q(a * b, 2)), "arith", ("Тэгш өнцөгтийн хагас гэж таамагласан байна. $x$-ээс хамаарсан талбайг бичээрэй.", "That guesses half of the rectangle. Write the area as a function of $x$.")), (n(a * b - r), "arith", ("Энэ нь хасагдсан дөрвөн гурвалжны нийт талбай.", "That is the area of the four triangles that are cut off."))],
             (f"Хасагдах гурвалжнууд хосоороо тэнцүү: $x({b} - x)$ ба $x({a} - x)$. Иймд $S = {a*b} - x({b} - x) - x({a} - x)$ $= 2x^2 - {a+b}x + {a*b}$. Орой $x = {rat(h)}$ үед, $S = {rat(r)}$.", f"The triangles cut off are equal in pairs: $x({b} - x)$ and $x({a} - x)$. So $S = {a*b} - x({b} - x) - x({a} - x)$ $= 2x^2 - {a+b}x + {a*b}$. The vertex is at $x = {rat(h)}$, where $S = {rat(r)}$."),
             ("Тэгш өнцөгтөөс дөрвөн гурвалжныг хасаарай. Аль нь хоорондоо тэнцүү вэ?", "Take four triangles away from the rectangle. Which of them are equal?"),
             [f"Eq({a*b} - {S(h)}*({b}-{S(h)}) - {S(h)}*({a}-{S(h)}), {S(r)})", f"Eq(solve(diff({a*b} - Symbol('x')*({b}-Symbol('x')) - Symbol('x')*({a}-Symbol('x')), Symbol('x')))[0], {S(h)})"], fig=fig)


@F_.kind("figure", 3, [(8,), (12,), (5,)])
def _(w):
    s = Q(w, 2)
    a = 1 / s
    f = V(a, 0, 0)
    e = float(s)
    return P(f"$y = ax^2$, $a > 0$ параболын $A$, $B$ цэг ижил өндөрт байна. $O$ нь координатын эх, $AB = {w}$ бөгөөд $\\angle AOB = 90^\\circ$. $a$-г олоорой.", f"The points $A$ and $B$ of the parabola $y = ax^2$, $a > 0$, are at the same height. $O$ is the origin, $AB = {w}$ and $\\angle AOB = 90^\\circ$. Find $a$.",
             n(a), [(n(s), "halfway", ("Энэ нь $B$ цэгийн координатууд. $a$-г олохын тулд параболд орлуулна.", "Those are the coordinates of $B$. Put them into the parabola to find $a$.")), (n(Q(1, w)), "arith", ("$B$ цэгийн $x$ нь $AB$-гийн хагастай тэнцүү.", "The $x$ of $B$ is half of $AB$.")), (n(Q(2) / s), "arith", ("$B$ цэгийн өндрийг дахин шалгаарай. $OB$ нь тэнхлэгтэй $45^\\circ$ өнцөг үүсгэнэ.", "Check the height of $B$ again. $OB$ makes an angle of $45^\\circ$ with the axis.")), (n(1 / s ** 2), "arith", ("$B$ цэгийн өндрийг $1$ гэж авчээ.", "This takes the height of $B$ as $1$."))],
             (f"Тэгш хэмээр $OB$ нь $y$ тэнхлэгтэй $45^\\circ$ үүсгэх тул $B$-гийн $x$ ба $y$ тэнцүү: $B{pt(s, s)}$. ${rat(s)} = a \\cdot {br(s) if s.q == 1 else chr(92)+'left('+rat(s)+chr(92)+'right)'}^2$, эндээс $a = {rat(a)}$.", f"By symmetry $OB$ makes $45^\\circ$ with the $y$-axis, so the $x$ and $y$ of $B$ are equal: $B{pt(s, s)}$. From ${rat(s)} = a \\cdot {br(s) if s.q == 1 else chr(92)+'left('+rat(s)+chr(92)+'right)'}^2$ we get $a = {rat(a)}$."),
             ("$y$ тэнхлэг $AOB$ өнцгийг хэрхэн хуваах вэ?", "How does the $y$-axis divide the angle $AOB$?"),
             [f"Eq({S(a)}*{S(s)}**2, {S(s)})", f"Eq(({S(a)}*{S(s)}**2/{S(s)})*({S(a)}*{S(s)}**2/(-{S(s)})), -1)"],
             fig=sk([(f, -1.12 * e, 1.12 * e)], (-1.4 * e, 1.4 * e), (-0.25 * e, 1.4 * e), pts={"A": (-e, e), "B": (e, e), "O": (0, 0)}, segs=[seg("O", "A"), seg("O", "B"), seg("A", "B")], objs=[ang("O", "B", "A", right=True)], equal=True))


@F_.kind("figure", 3, [(1, 0, 0, 6, -1), (2, 0, 0, 4, Q(-1, 2)), (1, -3, 1, 10, -2)])
def _(a, b, c, d, xa):
    f = lambda t: a * Q(t) ** 2 + b * Q(t) + c
    r = a * Q(d, 2) ** 2
    gap = lambda t: (f(t) + f(t + d)) / 2 - f(t + Q(d, 2))
    assert all(gap(t) == r for t in range(-9, 9))
    A_, B_ = (xa, f(xa)), (xa + d, f(xa + d))
    M = ((A_[0] + B_[0]) / Q(2), (A_[1] + B_[1]) / Q(2))
    N = (M[0], f(M[0]))
    top = float(B_[1])
    lo = min(0.0, float(f(-Q(b, 2 * a))))
    g = lambda t: float(a) * t * t + b * t + c
    x0, x1 = float(xa) - 0.08 * d, float(xa + d) + 0.02 * d
    return P(f"$A$, $B$ цэг $y = {sf(a, b, c)}$ парабол дээр байна. $B$-гийн $x$ координат $A$-гийнхаас {W(d, 'ins')} их. $AB$ хэрчмийн дундаж цэг $M$-ийн яг доор параболын $N$ цэг бий. $MN$ зайг олоорой. Зураг масштабгүй.", f"The points $A$ and $B$ lie on the parabola $y = {sf(a, b, c)}$. The $x$-coordinate of $B$ is ${d}$ more than that of $A$. Straight below the midpoint $M$ of $AB$ is the point $N$ of the parabola. Find the distance $MN$. Not to scale.",
             n(r), [(n(a * d * d), "arith", ("Зайн хагасыг авах ёстой байсан: $M$ нь $A$, $B$-ээс $x$ чиглэлд хагас зайд байна.", "Half of the distance is needed: across, $M$ is halfway between $A$ and $B$.")), (n(a * Q(d, 2)), "arith", ("Хагас зайг квадрат зэрэгт дэвшүүлээгүй байна.", "The half distance was not squared.")), (n(Q(a * d * d, 2)), "arith", ("Хоёр дахин их гарчээ. Өндрүүдийн дунджийг олохдоо нийлбэрийг $2$-т хуваана.", "That is twice too much. For the average of the heights their sum is divided by $2$.")), (n(d), "arith", ("Энэ нь хэвтээ чиглэлийн зай.", "That is the horizontal distance."))],
             (f"$N$-ийн $x$-ийг $t$ гэвэл $A$, $B$-гийн $x$ нь $t - {rat(Q(d, 2))}$ ба $t + {rat(Q(d, 2))}$. Хоёр өндрийн дунджаас $N$-ийн өндрийг хасахад $t$ хураагдаж ${co(a) + chr(92) + 'cdot ' if a != 1 else ''}{rat(Q(d, 2))}^2 = {rat(r)}$ үлдэнэ.", f"Let $t$ be the $x$ of $N$. Then $A$ and $B$ have $x$ equal to $t - {rat(Q(d, 2))}$ and $t + {rat(Q(d, 2))}$. Subtract the height of $N$ from the average of the two heights: $t$ cancels and ${co(a) + chr(92) + 'cdot ' if a != 1 else ''}{rat(Q(d, 2))}^2 = {rat(r)}$ is left."),
             ("$A$-г хаана ч авсан зай ижил гарна. Хамгийн хялбар байрлалыг аваад бодож үзээрэй.", "The distance is the same wherever $A$ is. Try the easiest position."),
             [f"Eq(expand(({a}*(Symbol('t')-{S(Q(d,2))})**2+({b})*(Symbol('t')-{S(Q(d,2))})+({c}) + {a}*(Symbol('t')+{S(Q(d,2))})**2+({b})*(Symbol('t')+{S(Q(d,2))})+({c}))/2 - ({a}*Symbol('t')**2+({b})*Symbol('t')+({c}))), {S(r)})"],
             fig=sk([(g, x0, x1)], (x0 - 0.06 * d, x1 + 0.1 * d), (lo - 0.08 * top, top * 1.12), pts={"A": A_, "B": B_, "M": M, "N": N}, segs=[seg("A", "B"), seg("M", "N", dashed=True)]))


# ---------------------------------------------------------------- G
G = Part("G", 3, ("Шугаман, квадрат, илтгэгч өсөлт", "Linear, quadratic and exponential growth"),
         ("Шугаман нэмнэ, квадрат нэмэх тоогоо өсгөнө, илтгэгч үржүүлнэ.", "Linear adds, quadratic adds a growing amount, exponential multiplies."),
         ("Гурван төрлийн өсөлтийг ялгаж, өөрчлөлтийн дундаж хурдыг ашиглаж, холын утгыг жиших.", "Tell three kinds of growth apart, use average rates of change and compare far values."),
         ("$a$-аас $b$ хүртэлх өөрчлөлтийн дундаж хурд: $\\frac{f(b) - f(a)}{b - a}$.", "The average rate of change from $a$ to $b$ is $\\frac{f(b) - f(a)}{b - a}$."))


@G.kind("compare", 1, [(3, 2, 4), (2, 3, 3), (16, Q(3, 2), 4)])
def _(a, b, x):
    ys = [a * Q(b) ** i for i in range(3)]
    d1, d2 = ys[1] - ys[0], ys[2] - 2 * ys[1] + ys[0]
    qd = [ys[0] + i * d1 + Q(i * (i - 1), 2) * d2 for i in range(6)]
    ep = [a * Q(b) ** i for i in range(6)]
    r = ep[x] - qd[x]
    T = table(["$x$", "$0$", "$1$", "$2$"], [["$y$", *map(n, ys)]])
    run = lambda s: "$, $".join(rat(v) for v in s[: x + 1])
    return P(f"Квадрат функц $f$ ба илтгэгч функц $g$ эхний гурван утгаараа адилхан.{T}$g({x}) - f({x})$ ялгаврыг олоорой.", f"A quadratic function $f$ and an exponential function $g$ agree in the first three values.{T}Find the difference $g({x}) - f({x})$.",
             n(r), [(n(-r), "sign", ("Хасах дарааллыг дахин хараарай.", "Look again at the order of the subtraction.")), (n(ep[x]), "halfway", (f"Энэ нь зөвхөн $g({x})$.", f"That is $g({x})$ only.")), (n(qd[x]), "halfway", (f"Энэ нь зөвхөн $f({x})$.", f"That is $f({x})$ only.")), (n(0), "arith", ("Гурван утга ижил байх нь бүх утга ижил гэсэн үг биш.", "Three equal values do not make all values equal."))],
             (f"$f$: ялгавар ${rat(d1)}$, ${rat(d1+d2)}$ бөгөөд {W(int(d2), 'ins')} өссөөр байна: ${run(qd)}$. $g$: ${rat(b)}$ дахин өссөөр байна: ${run(ep)}$. ${rat(ep[x])} - {rat(qd[x])} = {rat(r)}$.", f"$f$: the differences ${rat(d1)}$, ${rat(d1+d2)}$ keep growing by ${rat(d2)}$: ${run(qd)}$. $g$: every value is ${rat(b)}$ times the one before: ${run(ep)}$. ${rat(ep[x])} - {rat(qd[x])} = {rat(r)}$."),
             ("Нэг мөрийг хоёрдугаар эрэмбийн ялгавраар, нөгөөг нь харьцаагаар үргэлжлүүлээрэй.", "Continue one row with the second difference and the other with the ratio."),
             [f"Eq({S(ep[x])}-({S(ys[0])}+{x}*{S(d1)}+Rational({x*(x-1)},2)*{S(d2)}), {S(r)})", f"Eq({S(ys[1])}**2, {S(ys[0])}*{S(ys[2])})"])


@G.kind("find-the-mistake", 2, [(0, 2, 8, 5, 11), (0, 6, 8, 4, 12), (1, 4, 10, -2, 7)])
def _(a, b, c, r1, r2):
    r = Q((b - a) * r1 + (c - b) * r2, c - a)
    bad = Q(r1 + r2, 2)
    return P(f"$f$ функцийн өөрчлөлтийн дундаж хурд $x = {W(a, 'abl')[1:]} $x = {b}$ хүртэл ${r1}$, $x = {W(b, 'abl')[1:]} $x = {c}$ хүртэл ${r2}$. Дулам $x = {W(a, 'abl')[1:]} $x = {c}$ хүртэлх дундаж хурдыг $\\frac{{{r1} + {r2}}}{{2}} = {rat(bad)}$ гэсэн нь буруу. Зөв утгыг олоорой.", f"The average rate of change of $f$ is ${r1}$ from $x = {a}$ to $x = {b}$ and ${r2}$ from $x = {b}$ to $x = {c}$. Dulam says that from $x = {a}$ to $x = {c}$ it is $\\frac{{{r1} + {r2}}}{{2}} = {rat(bad)}$, which is wrong. Find the correct value.",
             n(r), [(n(bad), "arith", ("Энэ бол Дуламын хариу. Хоёр завсрын урт тэнцүү биш.", "That is Dulam's answer. The two intervals are not equally long.")), (n((c - a) * r), "halfway", ("Энэ нь $f$-ийн нийт өөрчлөлт. Завсрын уртад хуваана.", "That is the whole change of $f$. Divide it by the length of the interval.")), (n(Q((c - b) * r1 + (b - a) * r2, c - a)), "arith", ("Завсрын уртуудыг сольж хэрэглэжээ.", "The lengths of the intervals are swapped.")), (n(r1 + r2), "arith", ("Хурдуудыг шууд нэмж болохгүй.", "Rates cannot simply be added."))],
             (f"$f$ эхлээд ${b-a} \\cdot {br(r1)} = {(b-a)*r1}$, дараа нь ${c-b} \\cdot {r2} = {(c-b)*r2}$ хэмжээгээр өөрчлөгдөнө. Нийт ${(c-a)*r}$, завсрын урт ${c-a}$ тул хурд нь ${rat(r)}$.", f"$f$ first changes by ${b-a} \\cdot {br(r1)} = {(b-a)*r1}$ and then by ${c-b} \\cdot {r2} = {(c-b)*r2}$. In all this is ${(c-a)*r}$ over an interval of length ${c-a}$, so the rate is ${rat(r)}$."),
             ("Эхлээд хэсэг тус бүрд $f$ хэдээр өөрчлөгдсөнийг олоорой.", "First find how much $f$ changes on each part."),
             [f"Eq(({b}-{a})*({r1})+({c}-{b})*({r2}), ({c}-{a})*{S(r)})"])


@G.kind("multi-step", 3, [((1, 3, 8), (3, 5, 16), (5, 9)), ((0, 2, 5), (2, 6, 11), (6, 8)), ((-1, 1, 7), (1, 5, 1), (5, 7))])
def _(i1, i2, i3):
    m1, m2, m3 = [Q(i[0] + i[1], 2) for i in (i1, i2, i3)]
    sl = (i2[2] - i1[2]) / (m2 - m1)
    r = i1[2] + sl * (m3 - m1)
    A2 = sl / 2
    B2 = i1[2] - A2 * (i1[0] + i1[1])
    f = lambda t: A2 * t * t + B2 * t
    for i in (i1, i2):
        assert (f(Q(i[1])) - f(Q(i[0]))) / (i[1] - i[0]) == i[2]
    assert (f(Q(i3[1])) - f(Q(i3[0]))) / (i3[1] - i3[0]) == r
    T = table(["Завсар", "Дундаж хурд"], [[f"${i[0]} \\le x \\le {i[1]}$", f"${i[2]}$"] for i in (i1, i2)])
    Te = T.replace("Завсар", "Interval").replace("Дундаж хурд", "Average rate")
    return P(f"$f$ нь квадрат функц. Түүний өөрчлөлтийн дундаж хурдыг хоёр завсарт өгөв.{T}${i3[0]} \\le x \\le {i3[1]}$ завсар дахь дундаж хурдыг олоорой.", f"$f$ is a quadratic function. Its average rate of change is given on two intervals.{Te}Find its average rate of change on the interval ${i3[0]} \\le x \\le {i3[1]}$.",
             n(r), [(n(2 * i2[2] - i1[2]), "linear", ("Завсруудын дунд цэгүүд жигд зайтай гэж үзжээ. Дунд цэгүүдийг бодоорой.", "This takes the middles of the intervals as equally spaced. Work out those middles.")), (n(i2[2]), "arith", ("Квадрат функцийн хурд завсар бүрд өөр.", "The rate of a quadratic function is different on every interval.")), (n(Q(i1[2] + i2[2], 2)), "arith", ("Хоёр хурдны дундаж нь өөр завсрынх.", "The average of the two rates belongs to another interval.")), (n(r + sl), "arith", ("Дунд цэгүүдийн зайг дахин тоолоорой.", "Count the distance between the middles again."))],
             (f"$f(x) = ax^2 + bx + c$ бол $p$-ээс $q$ хүртэлх хурд нь $a(p + q) + b$, өөрөөр хэлбэл завсрын дунд цэгээс шугаман хамаарна. Дунд цэгүүд ${rat(m1)}$, ${rat(m2)}$, ${rat(m3)}$. Дунд цэг $1$-ээр ихсэхэд хурд ${rat(abs(sl))}$ нэгжээр {'ихэснэ' if sl > 0 else 'багасна'}: ${i2[2]} {'+' if sl > 0 else '-'} {rat(abs(sl))} \\cdot {rat(m3 - m2)} = {rat(r)}$.", f"For $f(x) = ax^2 + bx + c$ the rate from $p$ to $q$ is $a(p + q) + b$, so it depends linearly on the middle of the interval. The middles are ${rat(m1)}$, ${rat(m2)}$, ${rat(m3)}$. When the middle grows by $1$, the rate {'grows' if sl > 0 else 'falls'} by ${abs(sl)}$: ${i2[2]} {'+' if sl > 0 else '-'} {rat(abs(sl))} \\cdot {rat(m3 - m2)} = {rat(r)}$."),
             ("Квадрат функцийн өөрчлөлтийн хурд шугаман өөрчлөгдөнө. Завсар бүрийг дунд цэгээр нь төлөөлүүлээрэй.", "The rate of a quadratic function changes linearly. Let the middle of each interval stand for it."),
             [f"Eq({S(A2)}*({i1[0]}+{i1[1]})+{S(B2)}, {i1[2]})", f"Eq({S(A2)}*({i2[0]}+{i2[1]})+{S(B2)}, {i2[2]})", f"Eq({S(A2)}*({i3[0]}+{i3[1]})+{S(B2)}, {S(r)})"])


@G.kind("compare", 2, [10, 5, 20])
def _(t):
    good = [k for k in range(1, 200) if t * k * k > 2 ** k]
    r = len(good)
    assert good == list(range(1, r + 1))
    return P(f"$n$-ийн хэдэн натурал утгад ${t}n^2$ нь $2^n$-ээс их байх вэ?", f"For how many natural numbers $n$ is ${t}n^2$ greater than $2^n$?",
             f"${r}$", [(f"${r + 1}$", "arith", (f"$n = {r+1}$ үед хоёр тоог бодож жишээрэй.", f"Work out and compare both numbers for $n = {r+1}$.")), (f"${r - 1}$", "arith", (f"$n = {r}$ үед ${t}n^2$ их хэвээр байна уу?", f"Is ${t}n^2$ still greater for $n = {r}$?")), (("төгсгөлгүй олон", "infinitely many"), "arith", ("Илтгэгч функц эцэст нь гүйцэж түрүүлнэ.", "The exponential function overtakes it in the end."))],
             (f"$n = {r}$ үед ${t*r*r} > {2**r}$, $n = {r+1}$ үед ${t*(r+1)**2} < {2**(r+1)}$. Түүнээс хойш $2^n$ алхам бүрд $2$ дахин өсөх бол ${t}n^2$ түүнээс удаан өснө. Өмнөх бүх $n$-д ${t}n^2$ их тул хариу ${r}$.", f"For $n = {r}$ we have ${t*r*r} > {2**r}$, and for $n = {r+1}$ we have ${t*(r+1)**2} < {2**(r+1)}$. After that $2^n$ doubles in every step, while ${t}n^2$ grows by less than that. For all smaller $n$ the number ${t}n^2$ is greater, so the answer is ${r}$."),
             ("$2$-ын зэргүүдийг бичиж, $n$ бүрд жишээрэй.", "Write out the powers of $2$ and compare for each $n$."),
             [f"{t}*{k}**2 > 2**{k}" for k in range(1, r + 1)] + [f"{t}*{r+1}**2 < 2**{r+1}", f"{t}*({r+2})**2 < 2**{r+2}"])


FAR = [([("exp", 1, 2, (4, 16)), ("quad", Q(1, 2), 2, 8, (2, 8)), ("lin", 2, 12, (2, 16))], "ABC"),
       ([("lin", 2, 2, (5, 12)), ("exp", 16, Q(1, 2), (1, 8)), ("quad", Q(-1, 2), 4, 20, (4, 20))], "ABC"),
       ([("quad", Q(1, 4), 4, 4, (4, 4)), ("lin", -2, 20, (2, 16)), ("exp", 1, 2, (4, 16))], "ABC")]


@G.kind("figure", 3, [0, 1, 2])
def _(i):
    cs, L = FAR[i]
    def fn(c):
        if c[0] == "exp":
            return lambda t: c[1] * sp.Rational(c[2]) ** t
        if c[0] == "quad":
            return lambda t: c[1] * (t - c[2]) ** 2 + c[3]
        return lambda t: c[1] * t + c[2]
    d = {l: fn(c) for l, c in zip(L, cs)}
    for l, c in zip(L, cs):
        assert d[l](sp.Integer(c[-1][0])) == c[-1][1]
    far = {l: d[l](sp.Integer(30)) for l in L}
    g = sorted(L, key=lambda l: far[l])
    edge = sorted(L, key=lambda l: d[l](sp.Integer(6 if i else 3)))
    ch = lambda s: "$" + " < ".join(s) + "$"
    gx, gy = (0, 6), (0, 24)
    paths = sum([curve(lambda t, f=d[l]: float(f(t)) if not isinstance(t, float) else float(f(sp.Float(t))), gx, gy, n=60) for l in L], [])
    kind = {"lin": ("шулуун", "a line"), "quad": ("парабол", "a parabola"), "exp": ("илтгэгч функцийн график", "the graph of an exponential function")}
    say = [", ".join(f"${l}$ нь {kind[c[0]][0]}" for l, c in zip(L, cs)), ", ".join(f"${l}$ is {kind[c[0]][1]}" for l, c in zip(L, cs))]
    seen = edge if edge != g else [g[1], g[0], g[2]]
    others = [p for p in (g[::-1], [g[1], g[0], g[2]], [g[0], g[2], g[1]], [g[2], g[0], g[1]]) if p != seen]
    down = {0: ("Шулуун жигд өснө, парабол түүнээс хурдан, илтгэгч нь хамгийн хурдан өснө.", "The line grows steadily, the parabola faster, and the exponential fastest of all."),
            1: ("Парабол доошоо нээгдэх тул сөрөг болж, илтгэгч функц тэг рүү ойртоно, шулуун өссөөр байна.", "The parabola opens down and becomes negative, the exponential goes towards zero, and the line keeps growing."),
            2: ("Шулуун буурсаар сөрөг болно, парабол өснө, илтгэгч түүнээс ч хурдан өснө.", "The line keeps falling and becomes negative, the parabola grows, and the exponential grows even faster.")}[i]
    fb = ("Зурагт харагдаж байгаагаас цааш график бүр хаашаа явахыг бодоорой.", "Think where each graph goes beyond the picture.")
    return P("Зурагт шугаман, квадрат, илтгэгч функц тус бүрийн график байна. Функцүүд цаашаа ч мөн томьёогоороо үргэлжилнэ. Графикуудыг $A$, $B$, $C$ гэж тэмдэглэв. $x = 30$ үед функцүүдийн авах утгыг багаас их рүү үсгээр нь эрэмбэлж, $<$ тэмдгээр холбож бичээрэй.", "The figure shows the graphs of one linear, one quadratic and one exponential function. The functions go on by the same formulas outside the picture. The graphs are marked $A$, $B$, $C$. Order the functions by their values at $x = 30$ from least to greatest, and write the letters joined by $<$ signs.",
             ch(g), [(ch(seen), "arith", fb), *[(ch(p), "arith", fb) for p in others]],
             (f"{say[0]}. {down[0]} Иймд {ch(g)}.", f"{say[1]}. {down[1]} So {ch(g)}."),
             ("Графикуудын аль нь шулуун, парабол, илтгэгч болохыг эхлээд таниарай.", "First tell which graph is the line, which the parabola and which the exponential."),
             [f"{far[g[0]]} < {far[g[1]]}", f"{far[g[1]]} < {far[g[2]]}"],
             fig=plane(x=gx, y=gy, yStep=4, data=True, xLabel="x", yLabel="y", paths=paths, points=[(*c[-1], l) for l, c in zip(L, cs)]))


UN = [("Галт тэрэг өртөөнөөс хөдлөөд $t$ секундэд $s = 0.2t^2$ метр явна.", "A train leaves a station and in $t$ seconds goes $s = 0.2t^2$ metres.", "$t$-г минутаар хэмжвэл", "If $t$ is measured in minutes", Q(1, 5), 60, "$1$ минут $60$ секунд тул $t$-ийн оронд $60t$ орно", "One minute is $60$ seconds, so $60t$ stands in place of $t$"),
      ("Бэхний толбо цаасан дээр тэлж, $t$ минутын дараа талбай нь $s = 0.5t^2$ квадрат миллиметр болно.", "An ink spot spreads on paper, and after $t$ minutes its area is $s = 0.5t^2$ square millimetres.", "$t$-г цагаар хэмжвэл", "If $t$ is measured in hours", Q(1, 2), 60, "$1$ цаг $60$ минут тул $t$-ийн оронд $60t$ орно", "One hour is $60$ minutes, so $60t$ stands in place of $t$"),
      ("Галт тэрэг өртөөнөөс хөдлөөд $t$ минутад $s = 900t^2$ метр явна.", "A train leaves a station and in $t$ minutes goes $s = 900t^2$ metres.", "$t$-г секундээр хэмжвэл", "If $t$ is measured in seconds", Q(900), Q(1, 60), "$1$ секунд $\\frac{1}{60}$ минут тул $t$-ийн оронд $\\frac{t}{60}$ орно", "One second is $\\frac{1}{60}$ of a minute, so $\\frac{t}{60}$ stands in place of $t$")]


@G.kind("modelling", 2, [0, 1, 2])
def _(i):
    mn, en, am, ae, c, k, wm, we = UN[i]
    r = c * Q(k) ** 2
    sh = lambda v: f"${dec(v)}$" if Q(v).q != 1 and set(sp.factorint(Q(v).q)) <= {2, 5} else n(v)
    return P(f"{mn} {am} томьёо $s = ct^2$ болно, $s$-ийн нэгж хэвээр. $c$-г олоорой.", f"{en} {ae}, the formula becomes $s = ct^2$, and the unit of $s$ stays the same. Find $c$.",
             sh(r), [(sh(c * k), "arith", ("Нэг л удаа шилжүүлжээ. $t$ квадрат зэрэгтэй тул хоёр удаа орно.", "The unit was changed only once. $t$ is squared, so it enters twice.")), (sh(c / Q(k) ** 2), "arith", ("Шилжүүлэлт эсрэг чиглэлд хийгджээ.", "The unit was changed the wrong way.")), (sh(c), "arith", ("Нэгж өөрчлөгдвөл коэффициент бас өөрчлөгдөнө.", "When the unit changes, the coefficient changes too."))],
             (f"{wm}: $s = {dec(c)} \\cdot {'(60t)^2' if k == 60 else chr(92)+'left('+chr(92)+'frac{t}{60}'+chr(92)+'right)^2'}$. Иймд $c = {sh(r)[1:-1]}$.", f"{we}: $s = {dec(c)} \\cdot {'(60t)^2' if k == 60 else chr(92)+'left('+chr(92)+'frac{t}{60}'+chr(92)+'right)^2'}$. So $c = {sh(r)[1:-1]}$."),
             ("Шинэ нэгжээр $1$ гэдэг нь хуучин нэгжээр хэд вэ?", "What is $1$ in the new unit when it is written in the old one?"),
             [f"Eq({S(c)}*{S(k)}**2, {S(r)})"])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Олон алхам, бодит загвар", "Several steps and real models"),
         ("Шаардлагатай цэг, утгыг олоод алхам алхмаар урагшлаарай.", "Find the point or value you need, then go on step by step."),
         ("Квадрат функцийн шинжийг налалт, хоёр функцийн ялгавар, бодит нөхцөлтэй хослуулах.", "Combine features of quadratic functions with slopes, differences of functions and real situations."),
         ("Орой, тэнхлэг, $a$ гурвыг аль нэг хэлбэрээс олж, асуултад тохируулж ашиглана.", "Find the vertex, the axis and $a$ from any form and use them for the question."))


@H.kind("find-the-mistake", 1, [((1, -4), (3, 2)), ((-2, 1), (4, -6)), ((0, -9), (4, 3))])
def _(v, w):
    h, k = Q(v[0] + w[0], 2), v[1] + w[1] + Q((w[0] - v[0]) ** 2, 2)
    f1, f2 = vf(1, *v), vf(1, *w)
    bb, cc = -2 * (v[0] + w[0]), v[0] ** 2 + w[0] ** 2 + v[1] + w[1]
    return P(f"$f(x) = {f1}$, $\\ g(x) = {f2}$. Тэмүүлэн $y = f(x) + g(x)$ параболын оройг хоёр оройн координатыг нэмж ${pt(v[0]+w[0], v[1]+w[1])}$ гэж бичсэн нь буруу. Зөв оройг олоорой.", f"$f(x) = {f1}$, $\\ g(x) = {f2}$. For the vertex of the parabola $y = f(x) + g(x)$ Temuulen added the coordinates of the two vertices and wrote ${pt(v[0]+w[0], v[1]+w[1])}$, which is wrong. Find the correct vertex.",
             pr(h, k), [(pr(v[0] + w[0], v[1] + w[1]), "arith", ("Энэ бол Тэмүүлэнгийн хариу. Функцүүдийн томьёог нэмээрэй.", "That is Temuulen's answer. Add the formulas of the functions.")), (pr(h, v[1] + w[1]), "arith", (f"$x$ нь зөв, харин тэнд хоёр квадрат тэг биш.", f"The $x$ is right, but the two squares are not zero there.")), (pr(-h, k), "inside-sign", ("$x$-ийн тэмдгийг дахин шалгаарай.", "Check the sign of $x$ again.")), (pr(h, Q(v[1] + w[1], 2)), "arith", ("Хоёр оройн дундаж цэгийг авчээ. Томьёог нэмээрэй.", "That is the midpoint of the two vertices. Add the formulas."))],
             (f"Хаалт нээж нэмбэл $y = {sf(2, bb, cc)}$. Тэнхлэг $x = {F(rat(-bb), 4)} = {rat(h)}$, тэнд $y = {rat(k)}$.", f"Opening the brackets and adding gives $y = {sf(2, bb, cc)}$. The axis is $x = {F(rat(-bb), 4)} = {rat(h)}$, and there $y = {rat(k)}$."),
             ("$f(x) + g(x)$-ийг стандарт хэлбэрт бичээрэй.", "Write $f(x) + g(x)$ in standard form."),
             [f"Eq(expand((Symbol('x')-({v[0]}))**2+({v[1]})+(Symbol('x')-({w[0]}))**2+({w[1]}) - (2*(Symbol('x')-{S(h)})**2+{S(k)})), 0)"])


@H.kind("figure", 2, [(1, -3), (2, 4), (-1, Q(5, 2))])
def _(a, m):
    b = 2 * m
    h = -Q(b) / (2 * a)
    c = 2.0
    k = c - float(b) ** 2 / (4 * float(a))
    f = lambda t: a * t * t + float(b) * t + c
    x0, x1 = sorted([0.0, float(h)])
    w = x1 - x0
    lo, hi = min(c, k, 0), max(c, k, 0)
    s = hi - lo
    t0, t1 = float(h) - 1.15 * w, float(h) + 1.15 * w
    return P(f"Зурагт $V$ нь $y = {co(a)}x^2 + bx + c$ параболын орой, $C$ нь $y$ тэнхлэгтэй огтлолцох цэг. $VC$ шулууны налалт ${rat(m)}$. $b$-г олоорой. Зураг масштабгүй.", f"In the figure $V$ is the vertex of the parabola $y = {co(a)}x^2 + bx + c$, and $C$ is the point where it crosses the $y$-axis. The slope of the line $VC$ is ${rat(m)}$. Find $b$. Not to scale.",
             n(b), [(n(m), "halfway", ("Налалт нь $b$-гийн хагастай тэнцүү.", "The slope is only half of $b$.")), (n(-b), "sign", ("Тэмдгийг дахин шалгаарай: оройн $x$ нь $-\\frac{b}{2a}$.", "Check the sign: the $x$ of the vertex is $-\\frac{b}{2a}$.")), (n(Q(m) / 2), "arith", ("Хуваах биш, үржүүлэх ёстой.", "Multiply here, do not divide.")), (n(4 * m), "arith", ("Оройн $y$-ийг дахин бодоорой.", "Work out the $y$ of the vertex again."))],
             (f"Оройн $x$-ийг $h$ гэвэл $h = -\\frac{{b}}{{2 \\cdot {br(a)}}}$. $VC$-гийн налалт $\\frac{{{co(a)}h^2 + bh}}{{h}} = {co(a)}h + b$ $= -\\frac{{b}}{{2}} + b = \\frac{{b}}{{2}}$. $\\frac{{b}}{{2}} = {rat(m)}$ тул $b = {rat(b)}$.", f"Let $h$ be the $x$ of the vertex: $h = -\\frac{{b}}{{2 \\cdot {br(a)}}}$. The slope of $VC$ is $\\frac{{{co(a)}h^2 + bh}}{{h}} = {co(a)}h + b$ $= -\\frac{{b}}{{2}} + b = \\frac{{b}}{{2}}$. From $\\frac{{b}}{{2}} = {rat(m)}$ we get $b = {rat(b)}$."),
             ("$C$ ба $V$-ийн координатыг $b$, $c$-гээр бичиж, налалтыг нь олоорой.", "Write the coordinates of $C$ and $V$ with $b$ and $c$, and find the slope."),
             [f"Eq(simplify((({a})*(-{S(b)}/(2*({a})))**2+{S(b)}*(-{S(b)}/(2*({a}))))/(-{S(b)}/(2*({a})))), {S(m)})"],
             fig=sk([(f, t0, t1)], (min(t0, 0) - 0.3 * w, max(t1, 0) + 0.3 * w), (lo - 0.15 * s, hi + 0.35 * s), pts={"V": (float(h), k), "C": (0, c)}, hidden={"l0": (0 + (0 - float(h)) * 0.35, c + (c - k) * 0.35), "l1": (float(h) * 1.2, k + (k - c) * 0.2)}, segs=[seg("l0", "l1", color="blue")]))


@H.kind("figure", 3, [(1, -3, 12), (1, -5, 30), (Q(1, 2), -4, 10)])
def _(a, x1, c):
    p = -Q(c) / (a * x1)
    y1, y2 = a * x1 * x1, a * p * p
    m = Q(c - y1, -x1)
    assert m == (y2 - y1) / (p - x1)
    f = V(a, 0, 0)
    e = max(-x1, float(p)) * 1.12
    top = float(a) * e * e
    return P(f"$y = {co(a)}x^2$ параболын $A$ цэгийн $x$ координат ${x1}$, $B$ цэгийн $x$ координат $p$, $p > 0$. $AB$ шулуун $y$ тэнхлэгийг $y = {c}$ өндөрт огтолно. $p$-г олоорой. Зураг масштабгүй.", f"On the parabola $y = {co(a)}x^2$ point $A$ has $x$-coordinate ${x1}$ and point $B$ has $x$-coordinate $p$, where $p > 0$. The line $AB$ crosses the $y$-axis at the height $y = {c}$. Find $p$. Not to scale.",
             n(p), [(n(-x1), "arith", ("Тэгвэл $AB$ хэвтээ болно. Огтлох өндрийг шалгаарай.", "Then $AB$ would be horizontal. Check the height where it crosses.")), (n(m), "halfway", ("Энэ нь $AB$ шулууны налалт.", "That is the slope of the line $AB$.")), (n(Q(c, 2)), "arith", ("Огтлох өндрийг $2$-т хуваасан байна. $A$-гийн координатыг ашиглаагүй.", "This divides the crossing height by $2$. The coordinates of $A$ are not used.")), (n(c + x1), "arith", ("Огтлох өндөр $A$, $B$-гийн $x$-ийн нийлбэрээс биш, үржвэрээс хамаарна.", "The crossing height depends on the product of the two $x$, not on their sum."))],
             (f"$A{pt(x1, y1)}$. $AB$-гийн налалт $\\frac{{{c} - {rat(y1)}}}{{0 - ({x1})}} = {rat(m)}$. Нөгөө талаас налалт нь $\\frac{{{co(a)}p^2 - {rat(y1)}}}{{p - ({x1})}} = {'' if a == 1 else rat(a)}{'p' if a == 1 else '(p'} - {-x1}{'' if a == 1 else ')'}$. Иймд $p = {rat(p)}$.", f"$A{pt(x1, y1)}$. The slope of $AB$ is $\\frac{{{c} - {rat(y1)}}}{{0 - ({x1})}} = {rat(m)}$. It is also $\\frac{{{co(a)}p^2 - {rat(y1)}}}{{p - ({x1})}} = {'' if a == 1 else rat(a)}{'p' if a == 1 else '(p'} - {-x1}{'' if a == 1 else ')'}$. So $p = {rat(p)}$."),
             ("Налалтыг хоёр янзаар бичээрэй: $A$ ба огтлолын цэгээр, $A$ ба $B$ цэгээр.", "Write the slope in two ways: with $A$ and the crossing point, and with $A$ and $B$."),
             [f"Eq({S(y1)} + ({S(y2)}-{S(y1)})/({S(p)}-({x1}))*(0-({x1})), {c})"],
             fig=sk([(f, -e, e)], (-e * 1.15, e * 1.15), (-0.12 * top, top * 1.08), pts={"A": (x1, y1), "B": (p, y2)}, segs=[seg("A", "B", color="blue")]))


@H.kind("figure", 3, [(1, 0, 4, 1, -2), (1, -2, 3, -1, 2), (Q(-1, 2), -3, 3, 1, 0)])
def _(a, p, q, m, b):
    # parabola = line + a(x-p)(x-q)
    A2, B2, C2 = Q(a), m - a * (p + q), b + a * p * q
    f = lambda t: A2 * t * t + B2 * t + C2
    h = Q(p + q, 2)
    r = abs(a * (h - p) * (h - q))
    G_ = (-6, 6)
    ys = [f(p), f(q)]
    assert all(abs(y) <= 6 for y in ys)
    vx = -B2 / (2 * A2)
    fv = float
    up = a > 0
    return P("Зурагт парабол ба шулуун байна. Хоёр графикийн огтлолцлын хооронд нэг $x$ дээр босоо чиглэлд хэмжсэн зай хамгийн ихдээ хэд байх вэ?", "The figure shows a parabola and a line. Between their two common points, what is the greatest vertical distance between the two graphs, measured at the same $x$?",
             n(r), [(n(h), "halfway", ("Энэ нь зай хамгийн их байх $x$.", "That is the $x$ where the distance is greatest.")), (n(abs(m * vx + b - f(vx))), "arith", ("Параболын орой дээр хэмжжээ. Хамгийн их зай тэнд биш.", "That is measured at the vertex of the parabola. The greatest distance is not there.")), (n(Q(q - p) ** 2 / 2 * abs(a)), "arith", ("Хоёр талын зайг үржүүлэхдээ алджээ. Дунд нь огтлол бүр хүртэл ижил зай бий.", "There is a slip in the product. At the middle both common points are equally far.")), (n(q - p), "arith", ("Энэ нь огтлолуудын хэвтээ зай.", "That is the horizontal distance of the common points."))],
             (f"Огтлолцол $x = {p}$ ба $x = {q}$ үед, тэнд зай тэг. {'Шулуунаас параболыг' if up else 'Параболоос шулууныг'} хасвал $d = {co(abs(a))}{('x' if p == 0 else f'(x {sg(-p)})')}({q} - x)$, энэ нь бас квадрат функц. Орой нь $x = {rat(h)}$ үед, $d = {rat(r)}$.", f"The graphs meet at $x = {p}$ and $x = {q}$, where the distance is zero. Subtracting the {'parabola from the line' if up else 'line from the parabola'} gives $d = {co(abs(a))}{('x' if p == 0 else f'(x {sg(-p)})')}({q} - x)$, again a quadratic function. Its vertex is at $x = {rat(h)}$, where $d = {rat(r)}$."),
             ("Зай өөрөө $x$-ийн квадрат функц. Тэр хаана тэг болж байна?", "The distance is itself a quadratic function of $x$. Where is it zero?"),
             [f"Eq(Abs(({m})*{S(h)}+({b}) - ({S(A2)}*{S(h)}**2+({S(B2)})*{S(h)}+({S(C2)}))), {S(r)})", f"Eq(solve(diff({S(A2)}*Symbol('x')**2+({S(B2)}-({m}))*Symbol('x'), Symbol('x')))[0], {S(h)})"],
             fig=plane(paths=curve(lambda t: fv(A2) * t * t + fv(B2) * t + fv(C2), G_, G_, n=140), lines=[(m, b)]))


@H.kind("modelling", 2, [(4, 2, Q(1, 2)), (6, Q(9, 5), Q(4, 5)), (5, Q(5, 4), Q(4, 5))])
def _(w, h1, h2):
    a = Q(h1) / Q(w, 2) ** 2
    r = 2 * sp.sqrt(Q(h2) / a)
    assert r.is_rational
    r = Q(r)
    g1 = lambda t: float(a) * t * (w - t)
    g2 = lambda t: float(a) * (t - w) * (w + float(r) - t)
    fig = sk([(g1, 0, w), (g2, w, w + float(r))], (-0.6, w + float(r) + 0.8), (-0.25, float(h1) * 1.25), equal=False, height=150, axes=False, hidden={"g0": (-0.5, 0), "g1": (w + float(r) + 0.6, 0)}, segs=[seg("g0", "g1")])
    return P(f"Бөмбөг газар ойж, зурагт үзүүлснээр дараалсан хоёр муруй зурав. Муруй бүр ижил $a$-тай параболын хэсэг. Эхний муруйн хоёр үзүүрийн хоорондох зай ${w}$ м, өндөр нь ${dec(h1)}$ м. Хоёр дахь муруйн өндөр нь ${dec(h2)}$ м. Хоёр дахь муруйн хоёр үзүүрийн хоорондох зайг метрээр олоорой.", f"A bouncing ball makes two arcs one after the other, as in the figure. Both arcs are parts of parabolas with the same $a$. The two ends of the first arc are ${w}$ m apart, and it is ${dec(h1)}$ m high. The second arc is ${dec(h2)}$ m high. Find the distance between the two ends of the second arc in metres.",
             u(r, "м", "m"), [(u(Q(w) * h2 / h1, "м", "m"), "linear", ("Зайг өндөртэй шууд пропорционал гэж үзжээ. Өндөр нь хагас зайн квадратаас хамаарна.", "This takes the distance as proportional to the height. The height depends on the square of half the distance.")), (u(r / 2, "м", "m"), "halfway", ("Энэ нь үзүүрүүдийн хоорондох зайн хагас.", "That is half of the distance between the ends.")), (u(w, "м", "m"), "arith", ("Намхан муруйн үзүүрүүд илүү ойрхон байна.", "The ends of a lower arc are closer together.")), (u(w - (h1 - h2), "м", "m"), "arith", ("Өндрийн ялгаврыг зайнаас хасаж болохгүй.", "The difference of the heights cannot be taken from the distance."))],
             (f"Эхний муруйн орой газраас ${dec(h1)}$ м дээр, үзүүр бүрээс хэвтээ чиглэлд ${rat(Q(w, 2))}$ м зайтай тул $|a| = {dec(h1)} : {rat(Q(w,2)) if Q(w,2).q == 1 else dec(Q(w,2))}^2 = {dec(a)}$. Хоёр дахь муруйн үзүүрүүдийн хоорондох зайн хагасыг $d$ гэвэл ${dec(a)}d^2 = {dec(h2)}$, $d = {rat(r/2)}$. Зай нь ${rat(r)}$ м.", f"The top of the first arc is ${dec(h1)}$ m above the ground and ${rat(Q(w, 2))}$ m across from each end, so $|a| = {dec(h1)} : {rat(Q(w,2)) if Q(w,2).q == 1 else dec(Q(w,2))}^2 = {dec(a)}$. Let $d$ be half the distance between the ends of the second arc: ${dec(a)}d^2 = {dec(h2)}$, so $d = {rat(r/2)}$. The distance is ${rat(r)}$ m."),
             ("Эхний муруйгаас $a$-гийн хэмжээг олоод хоёр дахь муруйд ашиглаарай.", "Find the size of $a$ from the first arc and use it for the second."),
             [f"Eq({S(h1)}/Rational({w},2)**2, {S(h2)}/({S(r)}/2)**2)"], fig=fig)


@H.kind("modelling", 2, [(2, 3, 7), (3, Q(7, 2), 9), (Q(3, 2), 2, 9)])
def _(c, c1, N):
    a = c1 - Q(c)
    k = N // 2
    ln = [Q(c) + a * i * i for i in range(k + 1)]
    r = ln[0] + 2 * sum(ln[1:])
    pts, objs = {}, []
    for i in range(-k, k + 1):
        pts[f"d{i}"], pts[f"t{i}"] = (i * 1.4, 0), (i * 1.4, float(c) * 0.5 + float(a) * i * i * 0.5)
        objs.append(seg(f"d{i}", f"t{i}"))
    e = k + 0.35
    M = 48
    for i in range(M + 1):
        t = -e + 2 * e * i / M
        pts[f"c{i}"] = (t * 1.4, float(c) * 0.5 + float(a) * t * t * 0.5)
    objs += [seg(f"c{i}", f"c{i+1}", color="accent") for i in range(M)]
    pts["e0"], pts["e1"] = (-e * 1.4 - 0.3, 0), (e * 1.4 + 0.3, 0)
    objs.append(seg("e0", "e1"))
    sh = lambda v: (f"${dec(v)}$ м", f"${dec(v)}$ m")
    lst = "$, $".join(dec(v) for v in ln)
    return P(f"Гүүрийн кабель парабол хэлбэртэй бөгөөд замд ижил зайтай ${N}$ босоо утсаар холбогджээ. Дундах хамгийн богино утас ${dec(c)}$ м, түүний хажуугийнх нь ${dec(c1)}$ м урт. ${N}$ утасны нийт уртыг метрээр олоорой.", f"The cable of a bridge has the shape of a parabola and is joined to the road by ${N}$ vertical wires at equal distances. The shortest wire, in the middle, is ${dec(c)}$ m long, and the ones next to it are ${dec(c1)}$ m long. Find the total length of the ${N}$ wires in metres.",
             sh(r), [(sh(ln[0] + 2 * sum(Q(c) + a * i for i in range(1, k + 1))), "linear", ("Утаснууд ижил хэмжээгээр уртсана гэж үзжээ. Энэ бол парабол.", "This makes the wires grow by equal amounts. The cable is a parabola.")), (sh(sum(ln)), "halfway", ("Зөвхөн нэг талын утсыг тооцжээ.", "This counts the wires of one side only.")), (sh(2 * sum(ln)), "arith", ("Дундах утсыг хоёр удаа тоолжээ.", "The middle wire was counted twice."))],
             (f"Дундаасаа $i$-р утас ${dec(c)} + {'' if a == 1 else dec(a)}i^2$ м урт: ${lst}$. Дундах нь нэг, бусад нь хос тул нийт ${dec(ln[0])} + 2 \\cdot {dec(sum(ln[1:]))} = {dec(r)}$ м.", f"Wire $i$ from the middle is ${dec(c)} + {'' if a == 1 else dec(a)}i^2$ m long: ${lst}$. There is one middle wire and the others come in pairs, so the total is ${dec(ln[0])} + 2 \\cdot {dec(sum(ln[1:]))} = {dec(r)}$ m."),
             ("Дундаас нэг утас холдоход хэдээр уртсав? Хоёр, гурван утас холдвол?", "How much longer is the wire one step from the middle? And two or three steps from it?"),
             [f"Eq({'+'.join(f'({S(c)}+{S(a)}*({i})**2)' for i in range(-k, k+1))}, {S(r)})"], fig=geo_fig(pts, objs, height=160))


@H.kind("figure", 2, [(1, 8, 9, 5, (4, 12)), (1, 10, 16, 7, (5, 15)), (2, 9, 18, 12, (5, 13))])
def _(a, h, k, dn, xr):
    f = lambda x: k - a * (x - h) ** 2
    good = [x for x in range(0, 60) if f(x) - dn > 0]
    zer = [x for x in range(0, 60) if f(x) - dn == 0]
    r = len(good)
    old = len([x for x in range(0, 60) if f(x) > 0])
    yr, st = (0, k + (3 if k == 9 else 4 if k == 16 else 2)), {9: 3, 16: 4, 18: 2}[k]
    g = lambda t: float(k - a * (t - h) ** 2)
    fig = tuple(plane(x=xr, y=yr, yStep=st, data=True, paths=curve(g, xr, yr, n=160), points=[(h, k)], xLabel=("үнэ, мянган ₮", "price, thousand ₮")[i], yLabel=("ашиг, сая ₮", "profit, million ₮")[i]) for i in (0, 1))
    last = [x for x in range(0, 60) if f(x) - dn >= 0]
    return P(f"График нэг барааны үнээс хамаарсан сарын ашгийг харуулна. Энэ нь парабол бөгөөд орой нь тэмдэглэгдсэн. Түрээс нэмэгдэж, сарын зардал ямар ч үнэд ${dn}$ сая ₮-өөр өсөв. Үнэ мянган төгрөгөөр бүхэл тоо байвал ашигтай ажиллах хэдэн үнэ байгаа вэ? Ашиг тэг байхыг ашигтай гэж тооцохгүй.", f"The graph shows the monthly profit of a shop for each price of its one product. It is a parabola, and its vertex is marked. The rent goes up, so at every price the monthly costs are ${dn}$ million ₮ higher. The price is a whole number of thousands of tugriks. For how many prices does the shop still make a profit? A profit of zero does not count.",
             f"${r}$", [(f"${old}$", "arith", ("Түрээс нэмэгдэхээс өмнөх үнүүдийг тоолжээ.", "Those are the prices before the rent went up.")), (f"${r + 2}$", "arith", ("Захын хоёр үнийг шалгаарай. Тэнд ашиг гарахгүй.", "Check the two prices at the ends. There is no profit there.")), (f"${k - dn}$", "halfway", ("Энэ нь шинэ хамгийн их ашиг.", "That is the new greatest profit.")), (f"${r - 1}$", "arith", ("Оройн үнийг бас тоолоорой.", "Count the price at the vertex too."))],
             (f"График ${dn}$ нэгж доошилж, орой нь ${pt(h, k-dn)}$ болно. Хуучин ашиг ${dn}$ саяас их байсан үнүүдийг тоолно: ${good[0]}$-{W(good[0], 'abl').split('-')[1]} ${good[-1]}$ хүртэл ${r}$ үнэ.", f"The graph moves ${dn}$ units down and its vertex becomes ${pt(h, k-dn)}$. Count the prices where the old profit was more than ${dn}$ million: from ${good[0]}$ to ${good[-1]}$ there are ${r}$."),
             ("Зардал нэмэгдэхэд график хэрхэн хөдлөх вэ?", "How does the graph move when the costs go up?"),
             [f"{f(good[0])-dn} > 0", f"{f(good[0]-1)-dn} <= 0", f"Eq({f(good[0]-1)}, {f(good[-1]+1)})", f"Eq({good[-1]}-{good[0]}+1, {r})"], fig=fig)


# ---------------------------------------------------------------- Challenge
Z = Part("Challenge", 3, ("Сорил", "Challenge"),
         ("Нэг сайн санаа урт тооцоог орлоно.", "One good idea replaces a long calculation."),
         ("Квадрат функцийн бүтцийг ашиглаж, танил бус бодлого бодох.", "Use the structure of a quadratic function in an unfamiliar problem."),
         ("Тэг болох газрыг хайж, тэгш хэм, оройг ашиглаарай.", "Look for the places where something is zero, and use symmetry and the vertex."))


@Z.kind("multi-step", 4, [(1, 0, 3, 8, 10), (2, 0, 1, 5, 8), (1, 1, 2, 7, 9)])
def _(m, b, p, q, x):
    l = lambda t: m * t + b
    r = (x - p) * (x - q) + l(x)
    e = sp.expand((X - p) * (X - q) + m * X + b)
    ln = "x" if (m, b) == (1, 0) else lin(m, b)
    neat = f"({x} - {p})({x} - {q}) = {(x-p)*(x-q)}"
    return P(f"$f(x) = x^2 + bx + c$ функцийн хувьд $f({p}) = {l(p)}$, $f({q}) = {l(q)}$. $f({x})$-ийг олоорой.", f"For the function $f(x) = x^2 + bx + c$ it is known that $f({p}) = {l(p)}$ and $f({q}) = {l(q)}$. Find $f({x})$.",
             n(r), [(n(l(x)), "linear", ("Гурван цэгийг нэг шулуун дээр байна гэж үзжээ.", "This puts the three points on one line.")), (n((x - p) * (x - q)), "halfway", (f"Энэ нь $f({x})$ шулууны утгаас хэдээр их болохыг харуулна.", f"That is how much $f({x})$ is greater than the value on the line.")), (n(x * x), "arith", ("$b$ ба $c$-г тэг гэж авчээ.", "This takes $b$ and $c$ as zero."))],
             (f"$({p},\\ {l(p)})$ ба $({q},\\ {l(q)})$ цэг $y = {ln}$ шулуун дээр байна. $f(x)$-ээс ${ln}$ илэрхийллийг хасвал $x = {p}$, $x = {q}$ үед тэг болох тул ялгавар нь $(x - {p})(x - {q})$. ${neat}$, шулууны утга ${l(x)}$. Иймд $f({x}) = {r}$.", f"The points $({p},\\ {l(p)})$ and $({q},\\ {l(q)})$ lie on the line $y = {ln}$. The difference of $f(x)$ and ${ln}$ is zero at $x = {p}$ and $x = {q}$, so it is $(x - {p})(x - {q})$. ${neat}$, and the line gives ${l(x)}$. So $f({x}) = {r}$."),
             ("Өгсөн хоёр цэг ямар хялбар шулуун дээр байна? $f$-ээс тэр шулууныг хасаарай.", "On what simple line do the two given points lie? Subtract that line from $f$."),
             [f"Eq(({e}).subs(Symbol('x'), {p}), {l(p)})", f"Eq(({e}).subs(Symbol('x'), {q}), {l(q)})", f"Eq(({e}).subs(Symbol('x'), {x}), {r})"])


@Z.kind("figure", 5, [(1, -1, 5), (Q(1, 2), -3, 5), (2, -1, 3)])
def _(a, p, q):
    d = q - p
    gap = a * Q(d, 2) ** 2
    r = Q(d) * gap / 2
    f = V(a, 0, 0)
    area = lambda t: abs((q - p) * (a * t * t - a * p * p) - (t - p) * (a * q * q - a * p * p)) / 2
    assert all(area(p + Q(d * i, 60)) <= r for i in range(61)) and area(Q(p + q, 2)) == r
    y1, y2 = a * p * p, a * q * q
    top = float(max(y1, y2))
    cx = float(Q(p + q, 2)) - 0.22 * d
    m, b = a * (p + q), -a * p * q
    return P(f"$y = {co(a)}x^2$ парабол дээр $x$ координат нь ${p}$ байх $A$ цэг, $x$ координат нь ${q}$ байх $B$ цэг бий. $C$ цэг параболын $A$, $B$ хоёрын хоорондох хэсгээр хөдөлнө. $ABC$ гурвалжны талбайн хамгийн их утгыг олоорой. Зурагт $C$-гийн нэг байрлалыг үзүүлэв, зураг масштабгүй.", f"On the parabola $y = {co(a)}x^2$ point $A$ has $x$-coordinate ${p}$ and point $B$ has $x$-coordinate ${q}$. Point $C$ moves along the parabola between $A$ and $B$. Find the greatest possible area of triangle $ABC$. The figure shows one position of $C$ and is not to scale.",
             n(r), [(n(2 * r), "arith", ("$2$-т хуваагаагүй байна.", "The division by $2$ is missing.")), (n(gap), "halfway", ("Энэ нь $C$-ээс $AB$ хүртэлх босоо зай.", "That is the vertical distance from $C$ to $AB$.")), (n(area(0)), "arith", ("$C$-г параболын орой дээр авчээ. Талбай өөр газар илүү том.", "This puts $C$ at the vertex of the parabola. The area is larger elsewhere.")), (n(r / 2), "arith")],
             (f"$C$-г дайрсан босоо хэрчим гурвалжныг хоёр хуваана. Талбай нь $\\frac{{{d}}}{{2}} \\cdot l$, энд $l$ нь $C$-ээс $AB$ хүртэлх босоо зай. $AB$: $y = {lin(m, b)}$. $C$-гийн $x$-ийг $t$ гэвэл $l = {co(a)}(t {sg(-p)})({q} - t)$. Энэ нь $t = {rat(Q(p+q, 2))}$ үед хамгийн их буюу ${rat(gap)}$. Талбай ${rat(r)}$.", f"The vertical segment through $C$ cuts the triangle in two. The area is $\\frac{{{d}}}{{2}} \\cdot l$, where $l$ is the vertical distance from $C$ to $AB$. $AB$: $y = {lin(m, b)}$. If $t$ is the $x$ of $C$, then $l = {co(a)}(t {sg(-p)})({q} - t)$. This is greatest at $t = {rat(Q(p+q, 2))}$, where it is ${rat(gap)}$. The area is ${rat(r)}$."),
             ("Гурвалжныг $C$-г дайрсан босоо хэрчмээр хоёр хуваагаарай.", "Cut the triangle in two with the vertical segment through $C$."),
             [f"Eq(Rational({d},2)*({S(m)}*{S(Q(p+q,2))}+{S(b)}-{S(a)}*{S(Q(p+q,2))}**2), {S(r)})", f"Eq(solve(diff(({S(m)})*Symbol('x')-{S(a)}*Symbol('x')**2, Symbol('x')))[0], {S(Q(p+q,2))})"],
             fig=sk([(f, p - 0.06 * d, q + 0.03 * d)], (p - 0.2 * d, q + 0.15 * d), (-0.14 * top, top * 1.15), pts={"A": (p, y1), "B": (q, y2), "C": (cx, f(cx))}, segs=[seg("A", "B"), seg("B", "C"), seg("C", "A")]))


@Z.kind("multi-step", 4, [(1, 3), (2, 5), (4, 1)])
def _(h, k):
    f = lambda t: (t - h) ** 2 + k
    r = f(k) if k >= h else k
    assert all(f(f(Q(i, 10))) >= r for i in range(-60, 100)) and any(f(f(Q(i, 10))) == r for i in range(-60, 100)) or not float(sp.sqrt(max(h - k, 0))).is_integer()
    ins = f"({rat(f(h))} {sg(-h)})^2 {sg(k)}"
    if k >= h:
        why = (f"$f(x)$ хамгийн багадаа ${k}$. Дахин орлуулахад оролт нь ${k}$ буюу түүнээс их. Ийм оролт дээр $f$ өсөх тул хамгийн бага утга нь $f({k}) = ({k} - {h})^2 + {k} = {r}$.", f"$f(x)$ is at least ${k}$. In the second step the input is ${k}$ or more. There $f$ is increasing, so the least value is $f({k}) = ({k} - {h})^2 + {k} = {r}$.")
    else:
        why = (f"$f(x)$ нь ${k}$ буюу түүнээс их бүх утгыг авна. Тэдний дотор ${h}$ бас бий. Дахин орлуулахад $f({h}) = {k}$, $f$ түүнээс бага утга авахгүй.", f"$f(x)$ takes every value from ${k}$ up, and ${h}$ is among them. In the second step $f({h}) = {k}$, and $f$ never goes below that.")
    wr = [(n(k), "arith", ("Гаднах $f$-д ямар ч тоо орж болно гэж үзжээ. Тэнд зөвхөн $f(x)$-ийн утгууд орно.", "This lets any number go into the outer $f$. Only values of $f(x)$ go in there."))] if k >= h else [(n(f(k)), "arith", ("Дотоод $f(x)$-ийг хамгийн бага байхад гаднах нь ч хамгийн бага гэж үзжээ.", "This thinks that the outer value is least when the inner one is least."))]
    wr += [(n(f(f(0))), "arith", ("Энэ нь зөвхөн $x = 0$ үеийн утга.", "That is only the value at $x = 0$.")), (n(2 * k), "arith", ("Хамгийн бага утгыг хоёр дахин авах биш, функцэд дахин орлуулна.", "Do not double the least value. Put the result into the function again.")), (n(h), "arith", ("Энэ нь оройн $x$.", "That is the $x$ of the vertex."))]
    return P(f"$f(x) = {vf(1, h, k)}$ бөгөөд $x$ бүх бодит утгыг авна. $f(f(x))$-ийн хамгийн бага утгыг олоорой.", f"Let $f(x) = {vf(1, h, k)}$, where $x$ takes every real value. Find the least value of $f(f(x))$.",
             n(r), wr, why, ("Дотоод $f(x)$ ямар утгууд авч чадах вэ?", "What values can the inner $f(x)$ take?"),
             [f"Eq(({k if k >= h else h}-{h})**2+{k}, {r})", f"{k} {'>=' if k >= h else '<'} {h}"])


@Z.kind("figure", 5, [(10, 30), (20, 40), (30, 50)])
def _(lo, hi):
    hit = {a * b for a in range(2, hi) for b in range(2, hi)}
    miss = [v for v in range(lo, hi + 1) if v not in hit]
    assert miss == list(sp.primerange(lo, hi + 1))
    # check the crossing height for every pair on the parabola itself
    assert all(Q(a * a) + Q(b * b - a * a, b + a) * a == a * b for a in range(2, 12) for b in range(2, 12))
    r = len(miss)
    f = V(1, 0, 0)
    a, b = {10: (2, 3), 20: (3, 4), 30: (3, 2)}[lo]
    e = max(a, b) * 1.12
    return P(f"$a$, $b$ нь $1$-ээс их дурын натурал тоонууд. $y = x^2$ параболын $x = -a$ ба $x = b$ цэгийг шулуунаар холбоно. Ийм бүх шулууныг татахад $y$ тэнхлэг дээрх $y = {lo}$, ${lo+1}$, $\\ldots$, ${hi}$ цэгүүдийн хэдийг нь нэг ч шулуун дайрахгүй вэ? Зурагт нэг шулууныг үзүүлэв.", f"$a$ and $b$ are any natural numbers greater than $1$. The points of the parabola $y = x^2$ with $x = -a$ and $x = b$ are joined by a line. All such lines are drawn. How many of the points $y = {lo}$, ${lo+1}$, $\\ldots$, ${hi}$ on the $y$-axis lie on none of these lines? The figure shows one of the lines.",
             f"${r}$", [(f"${hi - lo + 1 - r}$", "arith", ("Энэ нь шулуун дайрдаг цэгүүдийн тоо.", "That is the number of points that do lie on a line.")), (f"${r + 1}$", "arith", ("Нэг тоо илүү байна. Тоо бүрийг үржвэр болгож бичих гээд үзээрэй.", "One number too many. Try to write each number as a product.")), (f"${r - 1}$", "arith", ("Нэг тоо дутуу байна. Анхны тоонуудыг дахин жагсаагаарай.", "One number is missing. List the primes again."))],
             (f"Шулууны налалт $\\frac{{b^2 - a^2}}{{b + a}} = b - a$. $x = 0$ үед $y = a^2 + a(b - a) = ab$. $1$-ээс их хоёр натурал тооны үржвэр болдоггүй нь анхны тоонууд: ${'$, $'.join(map(str, miss))}$. Нийт ${r}$.", f"The slope of the line is $\\frac{{b^2 - a^2}}{{b + a}} = b - a$. At $x = 0$ this gives $y = a^2 + a(b - a) = ab$. The numbers that are not a product of two natural numbers greater than $1$ are the primes: ${'$, $'.join(map(str, miss))}$. There are ${r}$."),
             ("Шулуун $y$ тэнхлэгийг ямар өндөрт огтлохыг $a$, $b$-гээр илэрхийлээрэй.", "Express the height where the line crosses the $y$-axis in terms of $a$ and $b$."),
             [f"Eq(simplify(Symbol('a')**2 + Symbol('a')*(Symbol('b')**2-Symbol('a')**2)/(Symbol('b')+Symbol('a'))), Symbol('a')*Symbol('b'))", f"Eq(primepi({hi})-primepi({lo}-1), {r})"],
             fig=sk([(f, -e, e)], (-e * 1.15, e * 1.15), (-0.12 * e * e, e * e * 1.05), hidden={"A": (-a, a * a), "B": (b, b * b), "la": (-a - 0.25, a * a - 0.25 * (b - a)), "lb": (b + 0.25, b * b + 0.25 * (b - a))}, segs=[seg("la", "lb", color="blue")]))


PARTS = [A, B, C, D, E, F_, G, H, Z]
