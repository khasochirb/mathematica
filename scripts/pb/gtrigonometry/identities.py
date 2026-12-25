# -*- coding: utf-8 -*-
"""Trigonometry · Identities & Equations.

Skill: find the other values from one with sin^2 + cos^2 = 1, use the sum,
difference and double-angle formulas in both directions, and find every
solution of a trigonometric equation in a named interval.
What goes wrong: the sign of the quadrant forgotten after a root; a function
"distributed" over a sum; sin 2x taken for 2 sin x; the second solution lost;
solutions deleted by dividing, or false ones kept after squaring or from a zero
denominator.
Can do it: recognise a formula inside an unfamiliar expression, choose the form
of cos 2x that leaves one function, and defend every solution kept or dropped.
Not taught here, so never needed: tan(A + B), sec, csc, cot, R sin(x + a) by
name. The triple-angle formula of the Challenge is given in the statement.
"""
import math
import re

import sympy as sp

from bank_kit import WHY, F, P, Part, Q, ang, circle, curve, geo_fig, plane, rat, seg, table

UNIT, PREFIX = "identities-and-equations", "tri-id"
TITLE = ("Адилтгал ба тэгшитгэл", "Identities & Equations")
BLURB = ("Пифагорын адилтгал, нийлбэр ба ялгаврын томьёо, давхар өнцгийн томьёо, үл мэдэгдэгч нь өнцөг байх тэгшитгэлийн бүх шийдийг олох.",
         "The Pythagorean identity, the sum, difference and double-angle formulas, and finding every solution of an equation whose unknown is an angle.")
MASTERY = {
    "skill": ("Пифагорын адилтгал, нийлбэр ба ялгаврын томьёо, давхар өнцгийн томьёог хоёр зүгт нь хэрэглэж, тригонометрийн тэгшитгэлийн өгсөн завсар дахь бүх шийдийг олно.",
              "Use the Pythagorean identity and the sum, difference and double-angle formulas in both directions, and find every solution of a trigonometric equation in a given interval."),
    "mistakes": [
        ("Квадрат язгуур гаргасны дараа мөчийн тэмдгийг мартах.", "Forgetting the sign of the quadrant after taking a square root."),
        ("Нийлбэрийн синусыг синусуудын нийлбэртэй адилтгах.", "Taking the sine of a sum for the sum of the sines."),
        ("$\\sin 2x$-ийг $2\\sin x$ гэж бичих.", "Writing $\\sin 2x$ as $2\\sin x$."),
        ("Нэг эргэлт дэх хоёр дахь шийдийг орхих.", "Leaving out the second solution in a turn."),
        ("Хуваах, квадрат зэрэгт дэвшүүлэхэд шийд алдагдах эсвэл гадны шийд гарахыг анзаарахгүй байх.", "Not noticing that dividing can lose solutions and squaring can add false ones."),
    ],
    "canDo": ("Танил бус илэрхийлэл дотроос томьёог таньж, холимог тэгшитгэлийг нэг функцэд шилжүүлээд бүх шийдийг олж, гадны шийдийг хасна.",
              "Recognise a formula inside an unfamiliar expression, turn a mixed equation into one function, find all its solutions and throw out the false ones."),
}
WHY.update({
    "sign": ("Тэмдэг буруу байна. Өнцгийн мөчийг дахин хараарай.", "The sign is wrong. Look again at the quadrant of the angle."),
    "no-root": ("Энэ нь квадрат нь. Язгуур гаргах үлджээ.", "That is the square. The root still has to be taken."),
    "upside-down": ("Харьцааг урвуу авчээ.", "The ratio is upside down."),
    "middle-sign": ("Дундах тэмдэг буруу. Косинусын томьёонд тэмдэг эргэнэ, синусынхад хэвээр.", "The middle sign is wrong. It flips in the cosine formula and stays in the sine formula."),
    "lost-pair": ("Энэ бол шийд, гэхдээ завсарт өөр шийд бас бий.", "This is a solution, but the interval holds more of them."),
})
PI = sp.pi


# --- helpers ----------------------------------------------------------------
def L(v):
    """LaTeX of an exact number; a sum over a whole number is one fraction, the plain number first."""
    v = sp.sympify(v)
    if isinstance(v, sp.Add):
        n, d = sp.fraction(sp.together(v))
        ts = sorted(sp.Add.make_args(sp.expand(n)), key=lambda t: (t.could_extract_minus_sign(), not t.is_Rational, -float(t * t)))
        s = ""
        for t in ts:
            neg = t.could_extract_minus_sign()
            s += (("-" if neg else "") if not s else " - " if neg else " + ") + L(-t if neg else t)
        return s if d == 1 else F(s, sp.latex(d))
    t = sp.latex(v).replace(" \\pi", "\\pi").replace(" \\sqrt", "\\sqrt")
    return "-" + t[2:] if t.startswith("- ") else t


def m(v):
    return f"${L(v)}$"


def dg(v):
    return f"{rat(v)}^\\circ" if Q(v).q == 1 else f"{float(v):g}^\\circ"


def z(a, b):
    """A check that two exact expressions agree."""
    return f"Abs(N(({a}) - ({b}))) < 10**(-9)"


def sx(v):
    return f"({sp.sstr(sp.sympify(v))})"


def D_(t):
    return f"({t}*pi/180)"


def bi(t):
    """~ stands for the tangent: tg in Mongolian, tan in English; ~2 is its square."""
    if isinstance(t, tuple):
        return tuple(bi(x)[k] for k, x in enumerate(t))
    t = re.sub(r"([\d}])~(?!2)", r"\1\\,~", t)
    return tuple(t.replace("~2", "\\text{%s}^2 " % n).replace("~", "\\text{%s}\\," % n) for n in ("tg", "tan"))


def PT(mn, en, ans, wrong, why, hint, check, fig=None):
    """P with ~ for the tangent in every text."""
    w2 = [(bi(w[0]), w[1], bi(w[2] if len(w) > 2 else WHY[w[1]])) for w in wrong]
    return P(bi(mn)[0], bi(en)[1], bi(ans), w2, bi(why), bi(hint), check, fig=fig)


RN = {1: "\\text{I}", 2: "\\text{II}", 3: "\\text{III}", 4: "\\text{IV}"}
SG = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}  # sin, cos


def inq(q, x="\\theta"):
    return f"${x}$ нь ${RN[q]}$ мөчид", f"${x}$ is in Quadrant ${RN[q]}$"


def xs(v):
    return "$x = " + ",\\ ".join(L(a) for a in sorted(v, key=float)) + "$"


def xd(v):
    return "$x = " + ",\\ ".join(dg(a) for a in sorted(v)) + "$"


def rng(lo, hi, d=True, x="x"):
    f = dg if d else L
    return f"{f(lo)} \\le {x} < {f(hi)}"


D360, R2 = rng(0, 360), rng(0, 2 * PI, False)


def scan(f, sols, lo=0.0, hi=360.0, closed=False, holes=()):
    """The list (degrees) is exactly the zero set of f on [lo, hi): every multiple of 1.25 degrees is tested and
    every change of sign accounted for. holes: degrees where the equation is not defined."""
    s = sorted(float(a) for a in sols)
    g = lambda t: f(math.radians(t))
    n = round((hi - lo) / 1.25)
    bad = lambda t: any(abs(t - h) < 1e-9 for h in holes)
    found = [t for t in (lo + k * 1.25 for k in range(n + (1 if closed else 0))) if not bad(t) and abs(g(t)) < 1e-9]
    assert len(found) == len(s) and all(abs(a - b) < 1e-9 for a, b in zip(found, s)), (found, s)
    mids = [lo + (k + 0.37) * 1.25 for k in range(n)]
    for a, b in zip(mids, mids[1:]):
        if g(a) * g(b) < 0:
            assert any(a < r < b for r in list(s) + list(holes)), ("missed a zero near", a)


def deg(v):
    return float(v) * 180 / math.pi


def find(e, rgn):
    return f"${rgn}$ завсарт ${e}$ тэгшитгэлийн бүх шийдийг олоорой.", f"Find all solutions of ${e}$ for ${rgn}$."


def degs(fs, y, xstep=45, to=360, ys=1, **kw):
    """Graphs over degrees, as the (mn, en) pair."""
    return tuple(plane(x=(0, to), y=y, data=True, xStep=xstep, yStep=ys, xLabel=("x, градус", "x, degrees")[i],
                       paths=[p for f in fs for p in curve(lambda t, f=f: f(math.radians(t)), (0, to), y, 160)], **kw) for i in (0, 1))


def ucircle(pts, objs, show, height=190, r=4):
    """Axes and the unit circle, drawn r wide."""
    base = {"O": (0, 0), "l_": (-1.18 * r, 0), "r_": (1.18 * r, 0), "d_": (0, -1.18 * r), "u_": (0, 1.18 * r)}
    pts = {**base, **{k: (x * r, y * r) for k, (x, y) in pts.items()}}
    return geo_fig(pts, [{"kind": "ray", "from": "l_", "to": "r_"}, {"kind": "ray", "from": "d_", "to": "u_"}, circle("O", r), *objs], show=show, height=height)


# ---------------------------------------------------------------- A
A = Part("A", 1, ("Пифагорын адилтгал", "The Pythagorean identity"),
         bi(("$\\sin^2\\theta + \\cos^2\\theta = 1$, $~\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$. Тооны машин хэрэггүй.", "$\\sin^2\\theta + \\cos^2\\theta = 1$ and $~\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$. No calculator is needed.")),
         ("Синус, косинусын квадратуудын нийлбэр $1$ гэдгийг янз бүрийн байдалд хэрэглэх.", "Use the fact that the squares of sine and cosine add up to $1$ in different settings."),
         ("Адилтгал хэмжээг, мөч тэмдгийг өгнө.", "The identity gives the size and the quadrant gives the sign."))

_r2, _r3, _r5 = sp.sqrt(2) / 2, sp.sqrt(3) / 2, sp.sqrt(5)


@A.kind("recall", 1, [([(Q(1, 3), Q(2, 3)), (Q(-5, 13), Q(12, 13)), (Q(4, 5), Q(1, 5)), (_r2, Q(1, 2))], 2),
                      ([(Q(1, 4), Q(3, 4)), (Q(3, 5), Q(-2, 5)), (_r3, _r3), (Q(-8, 17), Q(-15, 17))], 4),
                      ([(Q(7, 25), Q(-24, 25)), (Q(-1, 2), Q(1, 2)), (Q(2, 3), Q(1, 3)), (_r2, _r3)], 1)])
def _(rows, k):
    sq = [a * a + b * b for a, b in rows]
    assert [i + 1 for i, v in enumerate(sq) if v == 1] == [k]
    a, b = rows[k - 1]
    t = lambda h: table((h, "$\\sin\\theta$", "$\\cos\\theta$"), [[f"${i + 1}$", m(p), m(q)] for i, (p, q) in enumerate(rows)])
    return P(f"Хүснэгтийн ганц мөрөнд нэг өнцгийн синус ба косинус байж болно. Тэр мөрийн дугаарыг бичээрэй.{t('№')}", f"Only one row of the table can hold the sine and the cosine of one angle. Write the number of that row.{t('No.')}",
             f"${k}$", [(f"${i + 1}$", "no-square", (f"Энэ мөрөнд квадратуудын нийлбэр {m(sq[i])}, $1$ биш.", f"In this row the squares add up to {m(sq[i])}, not to $1$.")) for i in range(4) if i + 1 != k],
             (f"${rat(a * a)} + {rat(b * b)} = 1$. Бусад мөрөнд квадратуудын нийлбэр $1$ болохгүй.", f"${rat(a * a)} + {rat(b * b)} = 1$. In the other rows the squares do not add up to $1$."),
             ("Мөр бүрийн хоёр тоог квадрат зэрэгт дэвшүүлээд нэмээрэй.", "Square the two numbers of each row and add."), [f"Eq({sx(a)}**2 + {sx(b)}**2, 1)"] + [f"Ne({sx(v)}, 1)" for i, v in enumerate(sq) if i + 1 != k])


@A.kind("reverse", 1, [(5, 2, 4), (3, 7, 4), (1, 6, 3)])
def _(a, b, c):
    v = Q(c - b, a - b)
    assert 0 < v < 1
    ca = "" if a == 1 else a
    return P(f"${ca}\\sin^2\\theta + {b}\\cos^2\\theta = {c}$ бол $\\sin^2\\theta$-гийн утгыг олоорой.", f"${ca}\\sin^2\\theta + {b}\\cos^2\\theta = {c}$. Find the value of $\\sin^2\\theta$.",
             m(v), [(m(1 - v), "other-function", ("Энэ нь $\\cos^2\\theta$.", "That is $\\cos^2\\theta$.")), (m(Q(c, a + b)), "arith", ("$\\sin^2\\theta$ ба $\\cos^2\\theta$-г тэнцүү гэж үзжээ. Зөвхөн нийлбэр нь $1$ гэдэг нь мэдэгдэж байна.", "The two squares were taken to be equal. All we know is that they add up to $1$.")), (m(Q(c, a - b)), "arith", (f"$\\sin^2\\theta$ нь $0$-ээс $1$ хүртэлх тоо. $\\cos^2\\theta$-г солиход гарсан ${b}$ гэсэн тоог хасаагүй байна.", f"$\\sin^2\\theta$ lies between $0$ and $1$. The number ${b}$ that appears when $\\cos^2\\theta$ is replaced was not subtracted."))],
             (f"$\\cos^2\\theta = 1 - \\sin^2\\theta$ гэж орлуулбал ${ca}\\sin^2\\theta + {b} - {b}\\sin^2\\theta = {c}$. Эндээс $\\sin^2\\theta = {rat(v)}$.", f"Putting $\\cos^2\\theta = 1 - \\sin^2\\theta$ gives ${ca}\\sin^2\\theta + {b} - {b}\\sin^2\\theta = {c}$. Hence $\\sin^2\\theta = {rat(v)}$."),
             ("$\\cos^2\\theta$-г $\\sin^2\\theta$-гаар илэрхийлээрэй.", "Replace $\\cos^2\\theta$ by an expression with $\\sin^2\\theta$."), [f"Eq({a}*{sx(v)} + {b}*(1 - {sx(v)}), {c})"])


@A.kind("figure", 1, [(Q(3, 5),), (Q(-5, 13),), (Q(8, 17),)])
def _(v):
    c = Q(sp.sqrt(1 - v * v))
    w = 2 * c
    s = str(v).replace("-", "−")
    fg = ucircle({"A": (float(-c), float(v)), "B": (float(c), float(v)), "p": (-1.3, float(v)), "q": (1.3, float(v)), "t": (1.72, float(v))},
                 [seg("p", "A"), seg("A", "B", color="accent"), seg("B", "q"), {"kind": "text", "at": "t", "label": f"y = {s}"}], show=("A", "B", "O"))
    return P(f"$y = {rat(v)}$ шулуун нэгж тойргийг $A$ ба $B$ цэгт огтолно. $AB$ хэрчмийн уртыг олоорой.", f"The line $y = {rat(v)}$ meets the unit circle at $A$ and $B$. Find the length of $AB$.",
             m(w), [(m(c), "forgot-two", ("Энэ нь $B$ цэгээс босоо тэнхлэг хүртэлх зай. Хэрчим хоёр дахин урт.", "That is the distance from $B$ to the vertical axis. The segment is twice as long.")), (m(2 * (1 - abs(v))), "no-square", ("Адилтгалд утгууд биш, квадратууд нь орно.", "The identity holds for the squares, not for the values themselves.")), (m(2 * abs(v)), "other-function", ("Босоо зайг хоёр дахин авчээ. Хэвтээ зай хэрэгтэй.", "The vertical distance was doubled. The horizontal distance is needed.")), (m(2 * c * c), "no-root", ("Хэвтээ зайн квадратыг хоёр дахин авчээ. Эхлээд язгуур гаргана.", "The square of the horizontal distance was doubled. Take the root first."))],
             (f"$B$ цэгт $\\sin\\theta = {rat(v)}$ тул $\\cos\\theta = \\sqrt{{1 - {rat(v * v)}}} = {rat(c)}$. $A$ ба $B$ нь босоо тэнхлэгийн хувьд тэгш хэмтэй. $AB = 2 \\cdot {rat(c)} = {rat(w)}$.", f"At $B$, $\\sin\\theta = {rat(v)}$, so $\\cos\\theta = \\sqrt{{1 - {rat(v * v)}}} = {rat(c)}$. $A$ is the mirror image of $B$ in the vertical axis. $AB = 2 \\cdot {rat(c)} = {rat(w)}$."),
             ("$B$ цэгийн $x$ координатыг олоорой.", "Find the $x$ coordinate of $B$."), [f"Eq(2*sqrt(1 - {sx(v)}**2), {sx(w)})"], fig=fg)


@A.kind("direct", 2, [("sin", "~2\\theta", "\\frac{x^2}{1 - x^2}", [("\\frac{1 - x^2}{x^2}", "upside-down"), ("\\frac{x}{1 - x}", "no-square", ("Адилтгалд утгууд биш, квадратууд орно.", "The identity uses the squares, not the values.")), ("x^2(1 - x^2)", "arith", ("Тангенс бол үржвэр биш, ногдвор.", "The tangent is a quotient, not a product."))], ("$\\cos^2\\theta = 1 - x^2$ тул $~2\\theta = \\frac{\\sin^2\\theta}{\\cos^2\\theta} = \\frac{x^2}{1 - x^2}$.", "$\\cos^2\\theta = 1 - x^2$, so $~2\\theta = \\frac{\\sin^2\\theta}{\\cos^2\\theta} = \\frac{x^2}{1 - x^2}$."), "tan(asin(X))**2", "X**2/(1-X**2)"),
                      ("cos", "\\sin^2\\theta - \\cos^2\\theta", "1 - 2x^2", [("2x^2 - 1", "sign", ("Хасах дарааллыг сольжээ.", "The order of the subtraction was reversed.")), ("1", "sign", ("Квадратуудын нийлбэр $1$, харин энд ялгавар нь байна.", "The sum of the squares is $1$, but this is their difference.")), ("1 - x^2", "arith", ("Энэ нь зөвхөн $\\sin^2\\theta$.", "That is only $\\sin^2\\theta$."))], ("$\\sin^2\\theta = 1 - x^2$ тул ялгавар нь $1 - x^2 - x^2 = 1 - 2x^2$.", "$\\sin^2\\theta = 1 - x^2$, so the difference is $1 - x^2 - x^2 = 1 - 2x^2$."), "sin(acos(X))**2-X**2", "1-2*X**2"),
                      ("sin", "\\cos^4\\theta", "(1 - x^2)^2", [("1 - x^4", "distributed", ("$(1 - x^2)^2$ нь $1 - x^4$ биш, дунд нь $-2x^2$ гишүүн бий.", "$(1 - x^2)^2$ is not $1 - x^4$; there is a middle term $-2x^2$.")), ("1 - x^2", "arith", ("Энэ нь $\\cos^2\\theta$. Дахин квадрат зэрэгт дэвшүүлнэ.", "That is $\\cos^2\\theta$. It still has to be squared.")), ("(1 - x)^4", "no-square", ("$\\cos\\theta$ нь $1 - x$ биш.", "$\\cos\\theta$ is not $1 - x$."))], ("$\\cos^2\\theta = 1 - x^2$ тул $\\cos^4\\theta = (1 - x^2)^2$.", "$\\cos^2\\theta = 1 - x^2$, so $\\cos^4\\theta = (1 - x^2)^2$."), "cos(asin(X))**4", "(1-X**2)**2")])
def _(f, t, v, w, how, a, b):
    X = "Rational(3,10)"
    return PT(f"$\\{f}\\theta = x$, $0 < x < 1$ бол ${t}$ илэрхийллийг зөвхөн $x$-ээр бичээрэй.", f"$\\{f}\\theta = x$, where $0 < x < 1$. Write ${t}$ in terms of $x$ only.",
              f"${v}$", [(f"${q[0]}$", *q[1:]) for q in w], how, ("Нөгөө функцийн квадратыг $x$-ээр илэрхийлээрэй.", "Write the square of the other function with $x$."), [z(a.replace("X", X), b.replace("X", X))])


@A.kind("explain", 2, [("sin", Q(3, 5)), ("cos", Q(-5, 13)), ("sin", Q(-8, 17))])
def _(f, v):
    w = Q(sp.sqrt(1 - v * v))
    o = "cos" if f == "sin" else "sin"
    t = abs(v) / w if f == "sin" else w / abs(v)
    pm = lambda q: f"${rat(q)},\\ -{rat(q)}$"
    qs = {("sin", True): (1, 2), ("sin", False): (3, 4), ("cos", False): (2, 3)}[f, v > 0]
    val = lambda q: rat(SG[q][0] * SG[q][1] * t)
    return PT(f"$\\{f}\\theta = {rat(v)}$ гэж мэдэгдэх боловч $\\theta$ аль мөчид байгааг хэлээгүй. $~\\theta$-гийн боломжит хоёр утгыг бичээрэй.", f"It is known that $\\{f}\\theta = {rat(v)}$, but the quadrant of $\\theta$ is not given. Write the two possible values of $~\\theta$.",
              pm(t), [(m(t), "sign", ("Өнцөг хоёр өөр мөчид байж болох тул тангенс хоёр өөр тэмдэгтэй байж болно.", "The angle can lie in two quadrants, so the tangent can have either sign.")), (pm(1 / t), "upside-down", ("Тангенс нь синусыг косинуст хуваасан ногдвор.", "The tangent is the sine divided by the cosine.")), (pm(w), "other-function", (f"Эдгээр нь $\\{o}\\theta$-гийн утгууд.", f"Those are the values of $\\{o}\\theta$."))],
              (f"$\\{o}\\theta = \\pm {rat(w)}$. ${RN[qs[0]]}$ мөчид $~\\theta = {val(qs[0])}$, ${RN[qs[1]]}$ мөчид $~\\theta = {val(qs[1])}$.", f"$\\{o}\\theta = \\pm {rat(w)}$. In Quadrant ${RN[qs[0]]}$, $~\\theta = {val(qs[0])}$ and in Quadrant ${RN[qs[1]]}$, $~\\theta = {val(qs[1])}$."),
              (f"$\\{f}\\theta$ {'эерэг' if v > 0 else 'сөрөг'} байх хоёр мөчийг нэрлээрэй.", f"Name the two quadrants in which $\\{f}\\theta$ is {'positive' if v > 0 else 'negative'}."), [f"Eq({sx(v)}**2 + {sx(w)}**2, 1)", f"Eq({sx(abs(v) if f == 'sin' else w)}/{sx(w if f == 'sin' else abs(v))}, {sx(t)})"])


@A.kind("find-the-mistake", 2, [("sin", 200, 20), ("cos", 320, 40), ("sin", 110, 70)])
def _(f, d, r):
    o = "cos" if f == "sin" else "sin"
    w = {"cos": ("косинусаар", "cosine"), "sin": ("синусаар", "sine")}[o]
    assert getattr(math, o)(math.radians(d)) < 0
    e = f"\\sqrt{{1 - \\{f}^2 {dg(d)}}}"
    return P(f"Номин ${e} = \\{o} {dg(d)}$ гэж буруу бичжээ. Язгуурын зөв утгыг хурц өнцгийн {w[0]} бичээрэй.", f"Nomin wrongly wrote ${e} = \\{o} {dg(d)}$. Write the correct value of the root as the {w[1]} of an acute angle.",
             f"$\\{o} {dg(r)}$", [(f"$-\\{o} {dg(r)}$", "sign", ("Квадрат язгуурын утга сөрөг байж болохгүй.", "A square root is never negative.")), (f"$\\{o} {dg(90 - r)}$", "wrong-angle", ("Өнцгийн туяа хэвтээ тэнхлэгтэй хэдэн градус үүсгэж байгааг дахин хараарай.", "Look again at the angle between the ray and the horizontal axis.")), (f"$\\{f} {dg(r)}$", "other-function", (f"$1 - \\{f}^2 x$ нь $\\{o}^2 x$-тэй тэнцүү. Функц нь солигдоно.", f"$1 - \\{f}^2 x$ equals $\\{o}^2 x$, so the function changes."))],
             (f"Язгуур нь $|\\{o} {dg(d)}|$. $\\{o} {dg(d)}$ сөрөг бөгөөд $\\{o} {dg(d)} = -\\{o} {dg(r)}$. Иймд зөв утга $\\{o} {dg(r)}$.", f"The root is $|\\{o} {dg(d)}|$. The value $\\{o} {dg(d)}$ is negative: $\\{o} {dg(d)} = -\\{o} {dg(r)}$. So the correct value is $\\{o} {dg(r)}$."),
             (f"$\\{o} {dg(d)}$ ямар тэмдэгтэй вэ?", f"What is the sign of $\\{o} {dg(d)}$?"), [z(f"sqrt(1-{f}({d}*pi/180)**2)", f"{o}({r}*pi/180)")])


@A.kind("reverse", 3, [("sin", 4), ("cos", 5), ("sin", 2)])
def _(f, n):
    a = Q(90, n + 1)
    e = f"\\{f}^2 a + \\{f}^2 {n}a = 1"
    o = "cos" if f == "sin" else "sin"
    return P(f"$a$ ба ${n}a$ хоёулаа хурц өнцөг бөгөөд ${e}$. $a$ хэдэн градус вэ?", f"$a$ and ${n}a$ are both acute angles, and ${e}$. How many degrees is $a$?",
             f"${dg(a)}$", [(f"${dg(Q(90, n))}$", "arith", (f"Энэ үед ${n}a = 90^\\circ$ болж, хурц өнцөг биш болно.", f"Then ${n}a = 90^\\circ$, which is not an acute angle.")), (f"${dg(Q(180, n + 1))}$", "arith", ("Хоёр өнцгийн нийлбэр $180^\\circ$ биш, $90^\\circ$ байх ёстой.", "The two angles must add up to $90^\\circ$, not to $180^\\circ$.")), (f"${dg(Q(45, n + 1))}$", "arith", ("Хоёр өнцгийн нийлбэр $45^\\circ$ биш, $90^\\circ$ байх ёстой.", "The two angles must add up to $90^\\circ$, not to $45^\\circ$."))],
             (f"$\\{f}^2 {n}a = 1 - \\{f}^2 a = \\{o}^2 a$. Хурц өнцгүүдийн хувьд энэ нь $a + {n}a = 90^\\circ$ гэсэн үг. $a = {dg(a)}$.", f"$\\{f}^2 {n}a = 1 - \\{f}^2 a = \\{o}^2 a$. For acute angles this means $a + {n}a = 90^\\circ$. $a = {dg(a)}$."),
             (f"$1 - \\{f}^2 a$ юутай тэнцүү вэ?", f"What is $1 - \\{f}^2 a$ equal to?"), [z(f"{f}({a}*pi/180)**2 + {f}({n * a}*pi/180)**2", 1), f"{n * a} < 90"])


# ---------------------------------------------------------------- B
B = Part("B", 1, ("Нийлбэр ба ялгаврын томьёо", "Sum and difference formulas"),
         ("$\\sin(A \\pm B) = \\sin A\\cos B \\pm \\cos A\\sin B$, $\\cos(A \\pm B) = \\cos A\\cos B \\mp \\sin A\\sin B$.",) * 2,
         ("Хоёр өнцгийн нийлбэр, ялгаврын синус, косинусыг яг бодож, томьёог зурагтай холбох.", "Find exact sines and cosines of sums and differences and connect the formulas with a figure."),
         ("Синусын томьёонд дундах тэмдэг хэвээр, косинусынхад эсрэгээр өөрчлөгдөнө.", "The middle sign stays in the sine formula and flips in the cosine formula."))


@B.kind("direct", 1, [("sin", 2, 60, 1), ("cos", 4, 30, -1), ("sin", 6, 45, -1)])
def _(f, n, d, s):
    si, co = sp.sin(PI * d / 180), sp.cos(PI * d / 180)
    a, b = (n * co, s * n * si) if f == "sin" else (-s * n * si, n * co)
    pr = lambda p, q: f"$\\left({L(p)},\\ {L(q)}\\right)$"
    op = "+" if s > 0 else "-"
    flip = (a, -b) if f == "sin" else (-a, b)
    ex = f"\\sin x\\cos {dg(d)} {op} \\cos x\\sin {dg(d)}" if f == "sin" else f"\\cos x\\cos {dg(d)} {'-' if s > 0 else '+'} \\sin x\\sin {dg(d)}"
    return P(f"${n}\\{f}(x {op} {dg(d)}) = a\\sin x + b\\cos x$ тэнцэтгэл бүх $x$-д биелнэ. $(a,\\ b)$ хосыг бичээрэй.", f"${n}\\{f}(x {op} {dg(d)}) = a\\sin x + b\\cos x$ for every $x$. Write the pair $(a,\\ b)$.",
             pr(a, b), [(pr(*flip), "middle-sign"), (pr(b, a), "wrong-place", ("$\\sin x$ ба $\\cos x$-ийн өмнөх тоонуудын байр солигджээ.", "The numbers in front of $\\sin x$ and $\\cos x$ have changed places.")), (pr(a / n, b / n), "arith", (f"Хаалтны өмнөх ${n}$ гэсэн тоогоор үржүүлээгүй байна.".replace("Хаалтны", "Функцийн"), f"The number ${n}$ in front was not multiplied in."))],
             (f"$\\{f}(x {op} {dg(d)}) = {ex}$. ${n}$ гэсэн тоогоор үржүүлбэл $a = {L(a)}$, $b = {L(b)}$.", f"$\\{f}(x {op} {dg(d)}) = {ex}$. Multiplying by ${n}$ gives $a = {L(a)}$ and $b = {L(b)}$."),
             ("Эхлээд томьёогоор задлаад, дараа нь өмнөх тоогоор үржүүлээрэй.", "Expand with the formula first, then multiply by the number in front."),
             [z(f"{n}*{f}(Rational(7,10)+({s * d})*pi/180)", f"{sx(a)}*sin(Rational(7,10))+{sx(b)}*cos(Rational(7,10))")])


@B.kind("direct", 2, [("\\sin 75^\\circ + \\sin 15^\\circ", sp.sqrt(6) / 2, "\\frac{\\sqrt{6} + \\sqrt{2}}{4} + \\frac{\\sqrt{6} - \\sqrt{2}}{4}", [(sp.Integer(1), "distributed", ("Энэ нь $\\sin 90^\\circ$. Синусуудыг нэмэх нь өнцгүүдийг нэмэхтэй адил биш.", "That is $\\sin 90^\\circ$. Adding sines is not the same as adding the angles.")), (_r2, "sign", ("Энэ нь хоёр утгын ялгавар.", "That is the difference of the two values.")), (sp.sqrt(6) / 4, "arith", ("$\\sqrt{6}$ гишүүн хоёр удаа гарна.", "The term with $\\sqrt{6}$ appears twice."))], "sin(5*pi/12)+sin(pi/12)"),
                      ("\\cos 15^\\circ - \\cos 75^\\circ", _r2, "\\frac{\\sqrt{6} + \\sqrt{2}}{4} - \\frac{\\sqrt{6} - \\sqrt{2}}{4}", [(sp.sqrt(6) / 2, "sign", ("Энэ нь хоёр утгын нийлбэр.", "That is the sum of the two values.")), (Q(1, 2), "distributed", ("Энэ нь $\\cos 60^\\circ$. Косинусуудыг хасах нь өнцгүүдийг хасахтай адил биш.", "That is $\\cos 60^\\circ$. Subtracting cosines is not the same as subtracting the angles.")), (sp.Integer(0), "sign", ("Хасахад хоёр дахь бутархайн $\\sqrt{2}$ гишүүний тэмдэг эргэнэ.", "When subtracting, the sign of the $\\sqrt{2}$ term of the second fraction changes too."))], "cos(pi/12)-cos(5*pi/12)"),
                      ("\\cos 75^\\circ \\cdot \\cos 15^\\circ", Q(1, 4), "\\frac{\\sqrt{6} - \\sqrt{2}}{4} \\cdot \\frac{\\sqrt{6} + \\sqrt{2}}{4} = \\frac{6 - 2}{16}", [(sp.Integer(1), "arith", ("Хоёр хуваарийг үржүүлээгүй байна: $4 \\cdot 4 = 16$.", "The two denominators were not multiplied: $4 \\cdot 4 = 16$.")), (sp.Integer(0), "distributed", ("Энэ нь $\\cos 90^\\circ$. Косинусуудыг үржүүлэхэд өнцгүүд нэмэгдэхгүй.", "That is $\\cos 90^\\circ$. Multiplying cosines does not add the angles.")), (Q(1, 2), "arith", ("$(\\sqrt{6} - \\sqrt{2})(\\sqrt{6} + \\sqrt{2})$-ын утгыг дахин бодоорой. Хуваарь нь $16$.", "Work out $(\\sqrt{6} - \\sqrt{2})(\\sqrt{6} + \\sqrt{2})$ again. The denominator is $16$."))], "cos(5*pi/12)*cos(pi/12)")])
def _(e, v, how, w, c):
    return P(f"$75^\\circ = 45^\\circ + 30^\\circ$, $15^\\circ = 45^\\circ - 30^\\circ$ гэдгийг ашиглан ${e}$ илэрхийллийн яг утгыг олоорой.", f"Use $75^\\circ = 45^\\circ + 30^\\circ$ and $15^\\circ = 45^\\circ - 30^\\circ$ to find the exact value of ${e}$.",
             m(v), [(m(q[0]), *q[1:]) for q in w], (f"${how} = {L(v)}$.",) * 2, ("Хоёр утгыг тус тусад нь бутархайгаар бичээрэй.", "Write each of the two values as a fraction first."), [z(c, sx(v))])


@B.kind("find-the-mistake", 2, [("\\cos 75^\\circ", ["\\cos(45^\\circ + 30^\\circ)", "\\cos 45^\\circ\\cos 30^\\circ + \\sin 45^\\circ\\sin 30^\\circ", "\\frac{\\sqrt{6}}{4} + \\frac{\\sqrt{2}}{4}", "\\frac{\\sqrt{6} + \\sqrt{2}}{4}"], 2, ("Нийлбэрийн косинусын дунд хасах тэмдэг орно. Зөв хариу $\\frac{\\sqrt{6} - \\sqrt{2}}{4}$.", "The cosine of a sum has a minus in the middle. The correct answer is $\\frac{\\sqrt{6} - \\sqrt{2}}{4}$."), ["cos(5*pi/12)", "cos(5*pi/12)", "cos(pi/4)*cos(pi/6)+sin(pi/4)*sin(pi/6)", "sqrt(6)/4+sqrt(2)/4", "(sqrt(6)+sqrt(2))/4"]),
                                ("\\sin 15^\\circ", ["\\sin(60^\\circ - 45^\\circ)", "\\sin 60^\\circ\\cos 45^\\circ - \\cos 60^\\circ\\sin 45^\\circ", "\\frac{\\sqrt{6}}{4} - \\frac{\\sqrt{2}}{4}", "\\frac{\\sqrt{4}}{4}"], 4, ("$\\sqrt{6} - \\sqrt{2}$ нь $\\sqrt{6 - 2}$-той тэнцүү биш. Зөв хариу $\\frac{\\sqrt{6} - \\sqrt{2}}{4}$.", "$\\sqrt{6} - \\sqrt{2}$ is not equal to $\\sqrt{6 - 2}$. The correct answer is $\\frac{\\sqrt{6} - \\sqrt{2}}{4}$."), ["sin(pi/12)", "sin(pi/12)", "sin(pi/3)*cos(pi/4)-cos(pi/3)*sin(pi/4)", "sqrt(6)/4-sqrt(2)/4", "1/2"]),
                                ("\\cos 105^\\circ", ["\\cos(60^\\circ + 45^\\circ)", "\\cos 60^\\circ\\cos 45^\\circ - \\sin 60^\\circ\\sin 45^\\circ", "\\frac{\\sqrt{3}}{2} \\cdot \\frac{\\sqrt{2}}{2} - \\frac{1}{2} \\cdot \\frac{\\sqrt{2}}{2}", "\\frac{\\sqrt{6} - \\sqrt{2}}{4}"], 3, ("$\\cos 60^\\circ = \\frac{1}{2}$, $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$ утгуудын байр солигджээ. Зөв хариу $\\frac{\\sqrt{2} - \\sqrt{6}}{4}$.", "The values $\\cos 60^\\circ = \\frac{1}{2}$ and $\\sin 60^\\circ = \\frac{\\sqrt{3}}{2}$ have changed places. The correct answer is $\\frac{\\sqrt{2} - \\sqrt{6}}{4}$."), ["cos(7*pi/12)", "cos(7*pi/12)", "cos(pi/3)*cos(pi/4)-sin(pi/3)*sin(pi/4)", "sqrt(6)/4-sqrt(2)/4", "(sqrt(6)-sqrt(2))/4"])])
def _(e, st, k, how, c):
    rows = [[f"${i + 1}$", f"$= {s}$"] for i, s in enumerate(st)]
    return P(f"${e}$-ын утгыг олсон бодолтод нэг алдаа байна. Алдаатай алхмын дугаарыг бичээрэй.{table(('Алхам', 'Бичлэг'), rows)}", f"There is one mistake in this calculation of ${e}$. Write the number of the wrong step.{table(('Step', 'Working'), rows)}",
             f"${k}$", [(f"${j}$", "good-step", ("Энэ алхам өмнөх бичлэгээсээ зөв гарсан.", "This step does follow from the working before it.")) for j in (1, 2, 3, 4) if j != k],
             (f"Алдаа ${k}$ дугаартай алхамд байна. " + how[0], f"The mistake is in step ${k}$. " + how[1]), ("Алхам бүрийг өмнөхтэй нь жишээрэй.", "Compare each step with the one before it."),
             [z(c[j], c[j + 1]) if j + 1 != k else f"Abs(N(({c[j]})-({c[j + 1]}))) > 10**(-3)" for j in range(4)])


@B.kind("multi-step", 2, [("sin", Q(3, 5), 2, "sin", 60, 1), ("cos", Q(-5, 13), 3, "cos", 45, -1), ("cos", Q(4, 5), 4, "sin", 30, -1)])
def _(g, v, q, f, d, s):
    w = Q(sp.sqrt(1 - v * v)) * SG[q][1 if g == "sin" else 0]
    sa, ca = (v, w) if g == "sin" else (w, v)
    assert (sa > 0) == (SG[q][0] > 0) and (ca > 0) == (SG[q][1] > 0)
    si, co = sp.sin(PI * d / 180), sp.cos(PI * d / 180)
    fn = lambda S_, C_, t: S_ * co + t * C_ * si if f == "sin" else C_ * co - t * S_ * si
    val, mid = fn(sa, ca, s), fn(sa, ca, -s)
    slip = fn(sa, -ca, s) if g == "sin" else fn(-sa, ca, s)
    oth = ca * co - s * sa * si if f == "sin" else sa * co + s * ca * si
    dist = (sa if f == "sin" else ca) + s * (si if f == "sin" else co)
    o = "cos" if g == "sin" else "sin"
    op = "+" if s > 0 else "-"
    ex = f"\\sin\\alpha\\cos {dg(d)} {op} \\cos\\alpha\\sin {dg(d)}" if f == "sin" else f"\\cos\\alpha\\cos {dg(d)} {'-' if s > 0 else '+'} \\sin\\alpha\\sin {dg(d)}"
    a = inq(q, "\\alpha")
    return P(f"{a[0]}, $\\{g}\\alpha = {rat(v)}$ бол $\\{f}(\\alpha {op} {dg(d)})$ илэрхийллийн яг утгыг олоорой.", f"{a[1]} and $\\{g}\\alpha = {rat(v)}$. Find the exact value of $\\{f}(\\alpha {op} {dg(d)})$.",
             m(val), [(m(slip), "sign", (f"$\\{o}\\alpha$-гийн тэмдгийг мөчөөр нь шалгаарай.", f"Check the sign of $\\{o}\\alpha$ with the quadrant.")), (m(mid), "middle-sign"), (m(dist), "distributed", ("Хоёр өнцгийн утгыг шууд нэмж, хасаж болохгүй. Томьёог хэрэглээрэй.", "The values at the two angles cannot simply be added or subtracted. Use the formula.")),
                     (m(oth), "wrong-formula", (f"Энэ нь $\\{'cos' if f == 'sin' else 'sin'}(\\alpha {op} {dg(d)})$. Нөгөө томьёог хэрэглэжээ.", f"That is $\\{'cos' if f == 'sin' else 'sin'}(\\alpha {op} {dg(d)})$. The other formula was used."))],
             (f"${RN[q]}$ мөчид $\\{o}\\alpha = {rat(w)}$. $\\{f}(\\alpha {op} {dg(d)}) = {ex} = {L(val)}$.", f"In Quadrant ${RN[q]}$, $\\{o}\\alpha = {rat(w)}$. $\\{f}(\\alpha {op} {dg(d)}) = {ex} = {L(val)}$."),
             (f"Эхлээд $\\{o}\\alpha$-г тэмдэгтэй нь олоорой.", f"First find $\\{o}\\alpha$ with its sign."),
             [f"Eq({sx(sa)}**2+{sx(ca)}**2, 1)", z(f"{f}({'pi-asin(Rational(3,5))' if q == 2 else 'pi+acos(Rational(5,13))' if q == 3 else '-acos(Rational(4,5))'}+({s * d})*pi/180)", sx(val))])


@B.kind("figure", 3, [("BE", "\\sin\\alpha\\cos\\beta"), ("CF", "\\sin\\alpha\\sin\\beta"), ("CE", "\\cos\\alpha\\sin\\beta")])
def _(s, v):
    al, be = math.radians(38), math.radians(30)
    k = 6
    E_ = (k * math.cos(be) * math.cos(al), k * math.cos(be) * math.sin(al))
    F1 = (k * math.cos(al + be), k * math.sin(al + be))
    pts = {"A": (0, 0), "B": (E_[0], 0), "C": (E_[0], F1[1]), "D": (0, F1[1]), "E": E_, "F": F1}
    ln = {"BE": E_[1], "CF": E_[0] - F1[0], "CE": F1[1] - E_[1]}[s] / k
    want = {"BE": math.sin(al) * math.cos(be), "CF": math.sin(al) * math.sin(be), "CE": math.cos(al) * math.sin(be)}[s]
    assert abs(want - ln) < 1e-9
    fg = geo_fig(pts, [seg("A", "B"), seg("B", "C"), seg("C", "D"), seg("D", "A"), seg("A", "E"), seg("E", "F"), seg("A", "F", "1", color="accent"),
                       ang("A", "B", "E", "α"), ang("A", "E", "F", "β"), ang("E", "C", "F", "α"), ang("E", "A", "F", right=True)], show="ABCDEF", height=230)
    hyp = "AE" if s == "BE" else "EF"
    hv = "\\cos\\beta" if s == "BE" else "\\sin\\beta"
    fn = "\\cos\\alpha" if s == "CE" else "\\sin\\alpha"
    tri = {"BE": "ABE", "CF": "CEF", "CE": "CEF"}[s]
    fb = {"\\sin\\alpha\\cos\\beta": "BE", "\\sin\\alpha\\sin\\beta": "CF", "\\cos\\alpha\\sin\\beta": "CE", "\\cos\\alpha\\cos\\beta": "AB"}
    return P(f"Зурагт $ABCD$ тэгш өнцөгт. $AF = 1$, $\\angle AEF = 90^\\circ$, $\\angle BAE = \\angle CEF = \\alpha$, $\\angle EAF = \\beta$. ${s}$ хэрчмийн уртыг $\\alpha$ ба $\\beta$ өнцгийн синус, косинусаар бичээрэй.",
             f"In the figure $ABCD$ is a rectangle, $AF = 1$, $\\angle AEF = 90^\\circ$, $\\angle BAE = \\angle CEF = \\alpha$ and $\\angle EAF = \\beta$. Write the length of ${s}$ with sines and cosines of $\\alpha$ and $\\beta$.",
             f"${v}$", [(f"${w}$", "wrong-side", (f"Энэ нь ${n}$ хэрчмийн урт.", f"That is the length of ${n}$.")) for w, n in fb.items() if n != s],
             (f"$AEF$ гурвалжнаас ${hyp} = {hv}$. Дараа нь ${tri}$ гурвалжнаас ${s} = {hyp} \\cdot {fn} = {v}$. Энэ зургаас $\\sin(\\alpha + \\beta) = BE + CE$ гарна.",
              f"From triangle $AEF$, ${hyp} = {hv}$. Then from triangle ${tri}$, ${s} = {hyp} \\cdot {fn} = {v}$. This figure shows that $\\sin(\\alpha + \\beta) = BE + CE$."),
             ("Эхлээд гипотенуз нь $1$ байх гурвалжны катетуудыг бичээрэй.", "First write the legs of the triangle whose hypotenuse is $1$."),
             [z(f"{hv[1:4]}(pi/6)*{fn[1:4]}(19*pi/90)", {"BE": "sin(19*pi/90)*cos(pi/6)", "CF": "cos(19*pi/90)*cos(pi/6)-cos(19*pi/90+pi/6)", "CE": "sin(19*pi/90+pi/6)-cos(pi/6)*sin(19*pi/90)"}[s])], fig=fg)


@B.kind("figure", 3, [(Q(7, 8), Q(1, 2)), (Q(-1, 8), Q(3, 2)), (Q(17, 25), Q(4, 5))])
def _(c, d):
    sq = 2 - 2 * c
    assert sq == d * d
    a = math.radians(20)
    b = a + math.acos(float(c))
    fg = ucircle({"P": (math.cos(b), math.sin(b)), "Q": (math.cos(a), math.sin(a))}, [seg("O", "P"), seg("O", "Q"), seg("P", "Q", color="accent")], show=("O", "P", "Q"))
    s = "\\cos\\alpha\\cos\\beta + \\sin\\alpha\\sin\\beta"
    work = f"$PQ^2 = (\\cos\\alpha - \\cos\\beta)^2 + (\\sin\\alpha - \\sin\\beta)^2 = 2 - 2({s}) = {rat(sq)}$"
    return P(f"Нэгж тойрог дээр $P(\\cos\\alpha,\\ \\sin\\alpha)$ ба $Q(\\cos\\beta,\\ \\sin\\beta)$ цэгийг авчээ. ${s} = {rat(c)}$ бол $PQ$ хэрчмийн уртыг олоорой.", f"The points $P(\\cos\\alpha,\\ \\sin\\alpha)$ and $Q(\\cos\\beta,\\ \\sin\\beta)$ lie on the unit circle, and ${s} = {rat(c)}$. Find the length of $PQ$.",
             m(d), [(m(sq), "no-root", ("Энэ нь $PQ^2$. Язгуур гаргах үлджээ.", "That is $PQ^2$. The root still has to be taken.")), (m(sp.sqrt(2 + 2 * c)), "sign", ("Ялгаврын квадратыг задлахад үржвэрийн өмнө хасах тэмдэг гарна.", "Expanding the square of a difference puts a minus in front of the product.")), (m(c), "not-asked", ("Энэ нь $\\cos(\\alpha - \\beta)$-гийн утга. Хэрчмийн уртыг асуусан.", "That is the value of $\\cos(\\alpha - \\beta)$. The length of the segment is asked for."))],
             (f"{work}. $PQ = {rat(d)}$. Энд ${s} = \\cos(\\alpha - \\beta)$.", f"{work}. $PQ = {rat(d)}$. Here ${s} = \\cos(\\alpha - \\beta)$."),
             ("$PQ^2$-ыг координатаар бичээд хаалтыг нээгээрэй.", "Write $PQ^2$ with the coordinates and expand the brackets."),
             [f"Eq(sqrt(2 - 2*{sx(c)}), {sx(d)})", z(f"sqrt((cos(acos({sx(c)})) - 1)**2 + sin(acos({sx(c)}))**2)", sx(d))], fig=fg)


# ---------------------------------------------------------------- C
C = Part("C", 2, ("Томьёог урвуугаар унших", "Reading the formulas backwards"),
         ("Задарсан хэлбэрийг нэг өнцгийн синус эсвэл косинус болгоно.", "Turn an expanded form back into the sine or cosine of one angle."),
         ("Нийлбэр ба ялгаврын томьёог баруунаас зүүн тийш хэрэглэх.", "Use the sum and difference formulas from right to left."),
         ("Үржвэрүүд холимог бол синус, ижил функцтэй бол косинус гарна. Дараа нь дундах тэмдгийг харна.", "Mixed products give a sine, matching products give a cosine. Then look at the middle sign."))


@C.kind("direct", 1, [("\\frac{\\sin 70^\\circ\\cos 40^\\circ - \\cos 70^\\circ\\sin 40^\\circ}{\\cos 35^\\circ\\cos 10^\\circ - \\sin 35^\\circ\\sin 10^\\circ}", 30, 45, "(sin(7*pi/18)*cos(2*pi/9)-cos(7*pi/18)*sin(2*pi/9))/(cos(7*pi/36)*cos(pi/18)-sin(7*pi/36)*sin(pi/18))"),
                      ("\\frac{\\sin 80^\\circ\\cos 20^\\circ - \\cos 80^\\circ\\sin 20^\\circ}{\\cos 80^\\circ\\cos 20^\\circ + \\sin 80^\\circ\\sin 20^\\circ}", 60, 60, "(sin(4*pi/9)*cos(pi/9)-cos(4*pi/9)*sin(pi/9))/(cos(4*pi/9)*cos(pi/9)+sin(4*pi/9)*sin(pi/9))"),
                      ("\\frac{\\sin 25^\\circ\\cos 5^\\circ + \\cos 25^\\circ\\sin 5^\\circ}{\\cos 35^\\circ\\cos 5^\\circ + \\sin 35^\\circ\\sin 5^\\circ}", 30, 30, "(sin(5*pi/36)*cos(pi/36)+cos(5*pi/36)*sin(pi/36))/(cos(7*pi/36)*cos(pi/36)+sin(7*pi/36)*sin(pi/36))")])
def _(e, p, q, c):
    s = lambda d: sp.sin(PI * d / 180)
    k = lambda d: sp.cos(PI * d / 180)
    v = s(p) / k(q)
    mid = f"\\frac{{\\sin {dg(p)}}}{{\\cos {dg(q)}}}"
    return P(f"Тооны машингүйгээр яг утгыг олоорой: ${e}$.", f"Find the exact value without a calculator: ${e}$.", m(v),
             [(m(1 / v), "upside-down", ("Хүртвэр, хуваарийн байр солигджээ.", "The numerator and the denominator have changed places.")), (m(s(p)), "arith", ("Энэ нь зөвхөн хүртвэрийн утга. Хуваарьт хуваах үлджээ.", "That is only the value of the numerator. The division is still to be done.")), (m(k(p) / k(q)), "wrong-formula", ("Хүртвэр холимог үржвэрүүдтэй тул косинус биш, синус гарна.", "The products in the numerator are mixed, so they give a sine, not a cosine."))],
             (f"Томьёог урвуугаар уншвал ${mid} = {L(v)}$.", f"Reading the formulas backwards gives ${mid} = {L(v)}$."),
             ("Хүртвэр ба хуваарийг тус тусад нь нэг функц болгоорой.", "Turn the numerator and the denominator into single functions separately."), [z(c, sx(v))])


@C.kind("reverse", 2, [("\\cos A\\cos B = \\sin A\\sin B", "\\cos(A + B) = 0", 90, "0", [(45, ("Энэ үед $A + B = 135^\\circ$, косинус нь $0$ биш.", "Then $A + B = 135^\\circ$, whose cosine is not $0$.")), (60, ("Энэ үед $A + B = 120^\\circ$, косинус нь $0$ биш.", "Then $A + B = 120^\\circ$, whose cosine is not $0$.")), (30, ("Энэ үед $A + B = 150^\\circ$, косинус нь $0$ биш.", "Then $A + B = 150^\\circ$, whose cosine is not $0$."))]),
                       ("\\sin A\\sin B - \\cos A\\cos B = \\frac{1}{2}", "\\cos(A + B) = -\\frac{1}{2}", 120, "-1/2", [(120, ("Энэ нь $A + B$. Гурвалжны гурав дахь өнцгийг асуусан.", "That is $A + B$. The third angle of the triangle is asked for.")), (30, ("Энэ үед $A + B = 150^\\circ$, косинус нь $-\\frac{1}{2}$ биш.", "Then $A + B = 150^\\circ$, whose cosine is not $-\\frac{1}{2}$.")), (150, ("Энэ үед $A + B = 30^\\circ$, косинус нь эерэг.", "Then $A + B = 30^\\circ$, whose cosine is positive."))]),
                       ("\\cos A\\cos B - \\sin A\\sin B = \\frac{\\sqrt{2}}{2}", "\\cos(A + B) = \\frac{\\sqrt{2}}{2}", 45, "sqrt(2)/2", [(45, ("Энэ нь $A + B$. Гурвалжны гурав дахь өнцгийг асуусан.", "That is $A + B$. The third angle of the triangle is asked for.")), (150, ("Энэ үед $A + B = 30^\\circ$, косинус нь $\\frac{\\sqrt{3}}{2}$.", "Then $A + B = 30^\\circ$, whose cosine is $\\frac{\\sqrt{3}}{2}$.")), (120, ("Энэ үед $A + B = 60^\\circ$, косинус нь $\\frac{1}{2}$.", "Then $A + B = 60^\\circ$, whose cosine is $\\frac{1}{2}$."))])])
def _(e, one, s, r, w):
    v = 180 - s
    return P(f"$ABC$ гурвалжинд ${e}$. $C$ өнцөг хэдэн градус вэ?", f"In triangle $ABC$, ${e}$. How many degrees is the angle $C$?", f"${dg(v)}$",
             [(f"${dg(a)}$", "wrong-value", t) for a, t in w], (f"${one}$ ба $A + B$ нь $180^\\circ$-аас бага тул $A + B = {dg(s)}$. $C = 180^\\circ - {dg(s)} = {dg(v)}$.", f"${one}$, and $A + B$ is less than $180^\\circ$, so $A + B = {dg(s)}$. $C = 180^\\circ - {dg(s)} = {dg(v)}$."),
             ("$\\cos(A + B)$-г бичээд, гурвалжны өнцгүүдийн нийлбэрийг санаарай.", "Write $\\cos(A + B)$ and remember the angle sum of a triangle."), [z(f"cos({s}*pi/180)", r)])


@C.kind("figure", 2, [("\\sin x\\cos c - \\cos x\\sin c", "\\sin(x - c)", lambda t, c: math.sin(t - c), 60, [(120, ("Энэ үед график $x = 120^\\circ$ үед тэнхлэгийг өсөж огтлох байсан.", "Then the graph would cross the axis upwards at $x = 120^\\circ$.")), (150, ("Энэ нь графикийн хамгийн их утга авах цэг.", "That is where the graph has its greatest value.")), (30, ("Энэ үед график $x = 30^\\circ$ үед тэнхлэгийг өсөж огтлох байсан.", "Then the graph would cross the axis upwards at $x = 30^\\circ$."))], ("График тэнхлэгийг $x = 60^\\circ$ үед өсөж огтолно", "The graph crosses the axis upwards at $x = 60^\\circ$"), "sin(X)*cos(D)-cos(X)*sin(D)", 60, 0),
                      ("\\cos x\\cos c + \\sin x\\sin c", "\\cos(x - c)", lambda t, c: math.cos(t - c), 120, [(30, ("Энэ нь графикийн тэнхлэгийг огтлох цэг. Хамгийн их утга авах цэгийг хараарай.", "That is where the graph meets the axis. Look at where it is greatest.")), (60, ("Энэ үед хамгийн их утга $x = 60^\\circ$ үед гарах байсан.", "Then the greatest value would be at $x = 60^\\circ$.")), (150, ("Энэ үед хамгийн их утга $x = 150^\\circ$ үед гарах байсан.", "Then the greatest value would be at $x = 150^\\circ$."))], ("График хамгийн их утгаа $x = 120^\\circ$ үед авна", "The graph has its greatest value at $x = 120^\\circ$"), "cos(X)*cos(D)+sin(X)*sin(D)", 120, 1),
                      ("\\sin x\\cos c + \\cos x\\sin c", "\\sin(x + c)", lambda t, c: math.sin(t + c), 30, [(150, ("Энэ нь графикийн тэнхлэгийг буурч огтлох цэг.", "That is where the graph crosses the axis downwards.")), (60, ("Энэ нь графикийн хамгийн их утга авах цэг.", "That is where the graph has its greatest value.")), (120, ("Энэ үед график $x = 60^\\circ$ үед тэнхлэгийг буурч огтлох байсан.", "Then the graph would cross the axis downwards at $x = 60^\\circ$."))], ("График тэнхлэгийг $x = 150^\\circ$ үед буурч огтлох тул $150^\\circ + c = 180^\\circ$", "The graph crosses the axis downwards at $x = 150^\\circ$, so $150^\\circ + c = 180^\\circ$"), "sin(X)*cos(D)+cos(X)*sin(D)", 150, 0)])
def _(e, one, f, c, w, rd, ck, x0, y0):
    return P(f"Зурагт $y = {e}$ функцийн графикийг өгчээ. $0^\\circ < c < 180^\\circ$ бол $c$ хэдэн градус вэ?", f"The figure shows the graph of $y = {e}$, where $0^\\circ < c < 180^\\circ$. How many degrees is $c$?",
             f"${dg(c)}$", [(f"${dg(a)}$", "wrong-shift", b) for a, b in w], (f"$y = {one}$. {rd[0]}. $c = {dg(c)}$.", f"$y = {one}$. {rd[1]}. $c = {dg(c)}$."),
             ("Эхлээд баруун талыг нэг функц болгоорой.", "First turn the right-hand side into a single function."), [z(ck.replace("X", D_(x0)).replace("D", D_(c)), y0)],
             fig=degs([lambda q: f(q, math.radians(c))], (-1, 1), 30))


@C.kind("reverse", 2, [("\\sin 10^\\circ + \\sqrt{3}\\cos 10^\\circ", 70, "\\frac{1}{2}\\sin 10^\\circ + \\frac{\\sqrt{3}}{2}\\cos 10^\\circ = \\sin 10^\\circ\\cos 60^\\circ + \\cos 10^\\circ\\sin 60^\\circ", (40, 50, 20), "sin(pi/18)+sqrt(3)*cos(pi/18)"),
                       ("\\cos 20^\\circ - \\sqrt{3}\\sin 20^\\circ", 10, "\\frac{1}{2}\\cos 20^\\circ - \\frac{\\sqrt{3}}{2}\\sin 20^\\circ = \\sin 30^\\circ\\cos 20^\\circ - \\cos 30^\\circ\\sin 20^\\circ", (40, 50, 80), "cos(pi/9)-sqrt(3)*sin(pi/9)"),
                       ("\\sqrt{3}\\sin 20^\\circ + \\cos 20^\\circ", 50, "\\frac{\\sqrt{3}}{2}\\sin 20^\\circ + \\frac{1}{2}\\cos 20^\\circ = \\sin 20^\\circ\\cos 30^\\circ + \\cos 20^\\circ\\sin 30^\\circ", (80, 10, 40), "sqrt(3)*sin(pi/9)+cos(pi/9)")])
def _(e, a, how, w, c):
    return P(f"$a$ хурц өнцөг бөгөөд ${e} = 2\\sin a$. $a$ хэдэн градус вэ?", f"$a$ is an acute angle and ${e} = 2\\sin a$. How many degrees is $a$?", f"${dg(a)}$",
             [(f"${dg(w[0])}$", "wrong-formula", ("$\\frac{1}{2}$ ба $\\frac{\\sqrt{3}}{2}$ аль нь синус, аль нь косинус болохыг дахин шалгаарай.", "Check again which of $\\frac{1}{2}$ and $\\frac{\\sqrt{3}}{2}$ is the sine and which is the cosine.")), (f"${dg(w[1])}$", "middle-sign", ("Өнцгүүдийг нэмэх үү, хасах уу гэдгийг дундах тэмдгээр шийднэ.", "The middle sign decides whether the angles are added or subtracted.")), (f"${dg(w[2])}$", "other-function", ("Энэ өнцгийн косинусыг хоёр дахин авбал тохирно. Харин синус асуусан.", "Twice the cosine of this angle would fit, but the sine is asked for."))],
             (f"$2$-т хуваавал ${how} = \\sin {dg(a)}$.", f"Dividing by $2$ gives ${how} = \\sin {dg(a)}$."), ("Хоёр талыг $2$-т хуваагаад, гарсан коэффициентүүдийг онцгой өнцгийн утга гэж хараарай.", "Divide both sides by $2$ and read the new coefficients as values at a special angle."), [z(c, f"2*sin({a}*pi/180)"), z(c, f"2*cos({w[2]}*pi/180)")])


@C.kind("multi-step", 3, [(Q(4, 5), Q(1, 5)), (Q(3, 4), Q(1, 2)), (Q(1, 2), Q(-1, 10))])
def _(p, q):
    a, b = (p + q) / 2, (p - q) / 2
    v = a / b
    s_, d_ = math.degrees(math.asin(p)), math.degrees(math.asin(q))
    assert 0 < (s_ + d_) / 2 < 90 and 0 < (s_ - d_) / 2 < 90
    return PT(f"$A$ ба $B$ хурц өнцөг, $\\sin(A + B) = {rat(p)}$, $\\sin(A - B) = {rat(q)}$ бол $\\frac{{~A}}{{~B}}$ харьцааг олоорой.", f"$A$ and $B$ are acute angles, $\\sin(A + B) = {rat(p)}$ and $\\sin(A - B) = {rat(q)}$. Find the ratio $\\frac{{~A}}{{~B}}$.",
              m(v), [(m(1 / v), "upside-down"), (m(p / q), "distributed", ("Энэ нь зөвхөн өгсөн хоёр синусын харьцаа.", "That is only the ratio of the two given sines.")), (m(a), "arith", ("Энэ нь $\\sin A\\cos B$. Нөгөө үржвэрийг олоод хуваана.", "That is $\\sin A\\cos B$. Find the other product and divide."))],
              (f"Хоёр томьёог нэмж $2$-т хуваавал $\\sin A\\cos B = {rat(a)}$, хасаж $2$-т хуваавал $\\cos A\\sin B = {rat(b)}$. $\\frac{{~A}}{{~B}} = \\frac{{\\sin A\\cos B}}{{\\cos A\\sin B}} = {rat(v)}$.", f"Adding the two formulas and dividing by $2$ gives $\\sin A\\cos B = {rat(a)}$; subtracting and dividing by $2$ gives $\\cos A\\sin B = {rat(b)}$. $\\frac{{~A}}{{~B}} = \\frac{{\\sin A\\cos B}}{{\\cos A\\sin B}} = {rat(v)}$."),
              ("Хоёр синусыг задлаад, нэмж, хасаж үзээрэй.", "Expand both sines, then add and subtract."), [z(f"tan((asin({p})+asin({q}))/2)/tan((asin({p})-asin({q}))/2)", sx(v)), z(f"tan((pi-asin({p})+asin({q}))/2)/tan((pi-asin({p})-asin({q}))/2)", sx(v))])


# ---------------------------------------------------------------- D
D = Part("D", 2, ("Давхар өнцгийн томьёо", "Double-angle formulas"),
         ("$\\sin 2\\theta = 2\\sin\\theta\\cos\\theta$, $\\cos 2\\theta = \\cos^2\\theta - \\sin^2\\theta = 2\\cos^2\\theta - 1 = 1 - 2\\sin^2\\theta$.",) * 2,
         ("Өнцөг ба түүнээс хоёр дахин их өнцгийн синус, косинусыг холбох.", "Connect the sine and cosine of an angle with those of twice the angle."),
         ("Мэдэж буй зүйлдээ тохирох хэлбэрийг хэрэглэнэ.", "Use the form that fits what you know."))


@D.kind("figure", 1, [(Q(3, 5), Q(4, 5)), (Q(5, 13), Q(12, 13)), (Q(-3, 5), Q(4, 5))])
def _(c, s):
    X, Y = 2 * c * c - 1, 2 * s * c
    pr = lambda a, b: f"$\\left({rat(a)},\\ {rat(b)}\\right)$"
    br = lambda k: f"\\left({rat(k)}\\right)" if k < 0 else rat(k)
    fg = ucircle({"A": (1, 0), "P": (float(c), float(s)), "Q": (float(X), float(Y))}, [seg("O", "P", color="accent"), seg("O", "Q", color="accent"), ang("O", "A", "P", "θ"), ang("O", "P", "Q", "θ")], show=("A", "P", "Q"))
    return P(f"Нэгж тойрог дээр $P\\left({rat(c)},\\ {rat(s)}\\right)$ цэг $\\theta$ өнцөгт, $Q$ цэг $2\\theta$ өнцөгт харгалзана. $Q$ цэгийн координатыг бичээрэй.", f"On the unit circle the point $P\\left({rat(c)},\\ {rat(s)}\\right)$ is at the angle $\\theta$ and the point $Q$ is at the angle $2\\theta$. Write the coordinates of $Q$.",
             pr(X, Y), [(pr(2 * c, 2 * s), "doubled-value", ("Координатуудыг хоёр дахин авбал цэг нэгж тойрог дээр байхгүй.", "Doubling the coordinates takes the point off the unit circle.")), (pr(Y, X), "wrong-place", ("Синус ба косинусын байр солигджээ. Эхний координат нь косинус.", "The sine and the cosine have changed places. The first coordinate is the cosine.")), (pr(X, Y / 2), "forgot-two", ("$\\sin 2\\theta$-гийн томьёонд $2$ гэсэн үржигдэхүүн бий.", "The formula for $\\sin 2\\theta$ has a factor of $2$.")), (pr(-X, Y), "sign", ("$\\cos 2\\theta$-д $\\cos^2\\theta$-гаас $\\sin^2\\theta$-г хасна.", "In $\\cos 2\\theta$ the square $\\sin^2\\theta$ is subtracted from $\\cos^2\\theta$."))],
             (f"$\\cos 2\\theta = 2 \\cdot {rat(c * c)} - 1 = {rat(X)}$, $\\sin 2\\theta = 2 \\cdot {rat(s)} \\cdot {br(c)} = {rat(Y)}$.",) * 2, ("$P$ цэгийн координатууд нь $\\cos\\theta$ ба $\\sin\\theta$.", "The coordinates of $P$ are $\\cos\\theta$ and $\\sin\\theta$."),
             [f"Eq({sx(c)}**2-{sx(s)}**2, {sx(X)})", f"Eq(2*{sx(s)}*{sx(c)}, {sx(Y)})", f"Eq({sx(X)}**2+{sx(Y)}**2, 1)"], fig=fg)


@D.kind("multi-step", 2, [("cos", Q(-1, 3), 2, 3), ("sin", Q(1, 4), 2, 4), ("sin", Q(-3, 4), 3, 2)])
def _(f, v, q, k):
    s2 = SG[q][0] * SG[q][1]
    c2 = 1 - 2 * v * v if f == "sin" else 2 * v * v - 1
    assert SG[k] == (s2, 1 if c2 > 0 else -1)
    a = inq(q)
    form = "1 - 2\\sin^2\\theta" if f == "sin" else "2\\cos^2\\theta - 1"
    nm = ("сөрөг", "negative"), ("эерэг", "positive")
    A1, B1 = nm[int(s2 > 0)], nm[1 if c2 > 0 else 0]
    bad = lambda j: "\\cos 2\\theta" if SG[j][1] != SG[k][1] else "\\sin 2\\theta"
    return P(f"{a[0]}, $\\{f}\\theta = {rat(v)}$ бол $2\\theta$ өнцөг хэддүгээр мөчид байх вэ? Мөчийн дугаарыг $1$, $2$, $3$, $4$ гэсэн тоогоор бичээрэй.", f"{a[1]} and $\\{f}\\theta = {rat(v)}$. In what quadrant is the angle $2\\theta$? Write its number as $1$, $2$, $3$ or $4$.",
             f"${k}$", [(f"${j}$", "sign", (f"${RN[j]}$ мөчид ${bad(j)}$-гийн тэмдэг таарахгүй.", f"In Quadrant ${RN[j]}$ the sign of ${bad(j)}$ does not fit.")) for j in (1, 2, 3, 4) if j != k],
             (f"$\\sin 2\\theta = 2\\sin\\theta\\cos\\theta$ {A1[0]}. $\\cos 2\\theta = {form} = {rat(c2)}$ {B1[0]}. Ийм тэмдэгтэй мөч нь ${RN[k]}$ мөч.", f"$\\sin 2\\theta = 2\\sin\\theta\\cos\\theta$ is {A1[1]}. $\\cos 2\\theta = {form} = {rat(c2)}$ is {B1[1]}. These are the signs in Quadrant ${RN[k]}$."),
             ("$\\sin 2\\theta$ ба $\\cos 2\\theta$-гийн тэмдгийг олоорой.", "Find the signs of $\\sin 2\\theta$ and $\\cos 2\\theta$."), [f"Eq({'1-2*' + sx(v) + '**2' if f == 'sin' else '2*' + sx(v) + '**2-1'}, {sx(c2)})", f"{sx(c2)} {'>' if SG[k][1] > 0 else '<'} 0"])


@D.kind("reverse", 2, [(Q(6, 5), "sin"), (Q(16, 17), "cos"), (Q(10, 13), "sin")])
def _(k, f):
    o = "cos" if f == "sin" else "sin"
    v = Q(sp.sqrt(1 - (k / 2) ** 2))
    return P(f"$\\theta$ хурц өнцөг ба $\\sin 2\\theta = {rat(k)}\\{f}\\theta$ бол $\\{f}\\theta$-г олоорой.", f"$\\theta$ is an acute angle and $\\sin 2\\theta = {rat(k)}\\{f}\\theta$. Find $\\{f}\\theta$.",
             m(v), [(m(k / 2), "other-function", (f"Энэ нь $\\{o}\\theta$.", f"That is $\\{o}\\theta$.")), (m(1 - k / 2), "no-square", ("Адилтгалд утгууд биш, квадратууд орно.", "The identity uses the squares, not the values.")), (m(v * v), "no-root")],
             (f"$2\\sin\\theta\\cos\\theta = {rat(k)}\\{f}\\theta$ ба $\\{f}\\theta \\ne 0$ тул $\\{o}\\theta = {rat(k / 2)}$. $\\{f}\\theta = \\sqrt{{1 - {rat(k * k / 4)}}} = {rat(v)}$.", f"$2\\sin\\theta\\cos\\theta = {rat(k)}\\{f}\\theta$ and $\\{f}\\theta \\ne 0$, so $\\{o}\\theta = {rat(k / 2)}$. $\\{f}\\theta = \\sqrt{{1 - {rat(k * k / 4)}}} = {rat(v)}$."),
             (f"Зүүн талыг задлаад $\\{f}\\theta$-д хуваагаарай. Хурц өнцгийн хувьд энэ нь $0$ биш.", f"Expand the left side and divide by $\\{f}\\theta$, which is not $0$ for an acute angle."), [z(f"sin(2*a{f}({sx(v)}))", f"{sx(k)}*{sx(v)}")])


@D.kind("figure", 2, [(8, Q(15)), (4, Q(45, 2)), (12, Q(75))])
def _(h, a):
    s2 = sp.sin(PI * 2 * a / 180)
    v = sp.simplify(Q(h * h, 4) * s2)
    r = math.radians(float(a))
    k = 7
    pts = {"C": (0, 0), "B": (k * math.cos(r), 0), "A": (0, k * math.sin(r))}
    fg = geo_fig(pts, [seg("A", "B", str(h)), seg("B", "C"), seg("C", "A"), ang("C", "A", "B", right=True), ang("B", "A", "C", *([dg(a).replace("^\\circ", "°")] if a < 45 else []))], show="ABC", height=170)
    half = ("талбай нь катетуудын үржвэрийн хагас, $\\sin\\theta\\cos\\theta$ нь $\\sin 2\\theta$-гийн хагас.", "the area is half the product of the legs, and $\\sin\\theta\\cos\\theta$ is half of $\\sin 2\\theta$.")
    return P(f"Зурагт $ABC$ тэгш өнцөгт гурвалжны гипотенуз ${h}$, $B$ өнцөг нь ${dg(a)}$. Гурвалжны талбайн яг утгыг тооны машингүйгээр олоорой.", f"In the figure the right triangle $ABC$ has hypotenuse ${h}$ and the angle at $B$ is ${dg(a)}$. Find its exact area without a calculator.",
             m(v), [(m(2 * v), "forgot-two", ("Нэг хагасыг орхижээ: " + half[0], "One half was left out: " + half[1])), (m(4 * v), "forgot-two", ("Хоёр хагасыг хоёуланг нь орхижээ: " + half[0], "Both halves were left out: " + half[1])), (m(v / 2), "arith", ("$2$-т нэг удаа илүү хуваажээ.", "The result was halved once too often."))],
             (f"Катетууд ${h}\\cos {dg(a)}$ ба ${h}\\sin {dg(a)}$. Талбай $\\frac{{1}}{{2}} \\cdot {h * h}\\sin {dg(a)}\\cos {dg(a)} = {h * h // 4}\\sin {dg(2 * a)} = {L(v)}$.", f"The legs are ${h}\\cos {dg(a)}$ and ${h}\\sin {dg(a)}$. The area is $\\frac{{1}}{{2}} \\cdot {h * h}\\sin {dg(a)}\\cos {dg(a)} = {h * h // 4}\\sin {dg(2 * a)} = {L(v)}$."),
             ("Катетуудыг синус, косинусаар бичээд үржүүлээрэй.", "Write the legs with sine and cosine and multiply."), [z(f"{h}*cos({a}*pi/180)*{h}*sin({a}*pi/180)/2", sx(v))], fig=fg)


@D.kind("multi-step", 3, [("sin", Q(1, 3)), ("cos", Q(2, 5)), ("sin", Q(1, 6))])
def _(f, v):
    c2 = 1 - 2 * v if f == "sin" else 2 * v - 1
    r = 2 * c2 * c2 - 1
    form = f"1 - 2 \\cdot {rat(v)}" if f == "sin" else f"2 \\cdot {rat(v)} - 1"
    return P(f"$\\{f}^2\\theta = {rat(v)}$ бол $\\cos 4\\theta$-г олоорой.", f"$\\{f}^2\\theta = {rat(v)}$. Find $\\cos 4\\theta$.", m(r),
             [(m(c2), "arith", ("Энэ нь $\\cos 2\\theta$. Томьёог дахин нэг удаа хэрэглэнэ.", "That is $\\cos 2\\theta$. The formula is needed once more.")), (m(2 * c2), "doubled-value", ("$\\cos 4\\theta$ нь $2\\cos 2\\theta$-тай тэнцүү биш.", "$\\cos 4\\theta$ is not equal to $2\\cos 2\\theta$.")), (m(-r), "sign", ("$1 - 2\\cos^2 2\\theta$ гэж бодсон байна. Косинустай хэлбэр нь $2\\cos^2 2\\theta - 1$.", "This is $1 - 2\\cos^2 2\\theta$. The form with a cosine is $2\\cos^2 2\\theta - 1$."))],
             (f"$\\cos 2\\theta = {form} = {rat(c2)}$. $\\cos 4\\theta = 2\\cos^2 2\\theta - 1 = 2 \\cdot {rat(c2 * c2)} - 1 = {rat(r)}$.",) * 2, ("$4\\theta$ нь $2\\theta$-гаас хоёр дахин их.", "$4\\theta$ is twice $2\\theta$."), [z(f"cos(4*a{f}(sqrt({v})))", sx(r))])


@D.kind("multi-step", 3, [(Q(2, 3),), (Q(1, 2),), (Q(-4, 5),)])
def _(k):
    v = 1 - k * k / 2
    return P(f"$\\sin 2\\theta = {rat(k)}$ бол $\\sin^4\\theta + \\cos^4\\theta$-гийн утгыг олоорой.", f"$\\sin 2\\theta = {rat(k)}$. Find the value of $\\sin^4\\theta + \\cos^4\\theta$.", m(v),
             [("$1$", "distributed", ("$\\sin^2\\theta + \\cos^2\\theta$-г квадрат зэрэгт дэвшүүлэхэд дунд нь $2\\sin^2\\theta\\cos^2\\theta$ гишүүн гарна.", "Squaring $\\sin^2\\theta + \\cos^2\\theta$ also gives a middle term $2\\sin^2\\theta\\cos^2\\theta$.")), (m(1 - k * k), "arith", ("Энэ нь $\\cos^2 2\\theta$. $2\\sin^2\\theta\\cos^2\\theta$ нь $\\sin^2 2\\theta$-гийн хагас.", "That is $\\cos^2 2\\theta$. The term $2\\sin^2\\theta\\cos^2\\theta$ is only half of $\\sin^2 2\\theta$.")), (m(1 - k * k / 4), "forgot-two", ("$\\sin^2\\theta\\cos^2\\theta$-г нэг удаа хасжээ. Дундах гишүүнд $2$ бий.", "$\\sin^2\\theta\\cos^2\\theta$ was subtracted only once. The middle term has a factor of $2$."))],
             (f"$\\sin^4\\theta + \\cos^4\\theta = (\\sin^2\\theta + \\cos^2\\theta)^2 - 2\\sin^2\\theta\\cos^2\\theta = 1 - \\frac{{1}}{{2}}\\sin^2 2\\theta = {rat(v)}$.",) * 2, ("$\\sin^2\\theta + \\cos^2\\theta$-г квадрат зэрэгт дэвшүүлээрэй.", "Square $\\sin^2\\theta + \\cos^2\\theta$."), [z(f"sin(asin({k})/2)**4+cos(asin({k})/2)**4", sx(v))])


# ---------------------------------------------------------------- E
E = Part("E", 2, ("Адилтгал батлах ба шалгах", "Proving and testing identities"),
         ("Адилтгал бол илэрхийллүүд нь утгатай байх бүх $x$-д үнэн тэнцэтгэл.", "An identity is true for every $x$ for which its expressions are defined."),
         ("Адилтгалын дутуу хэсгийг сэргээж, жинхэнэ адилтгалыг хуурамчаас ялгах.", "Restore the missing parts of an identity and tell a true identity from a false one."),
         ("Нэг талаас эхэлж, танил томьёогоор алхам алхмаар хувиргана.", "Start from one side and change it step by step with known formulas."))
XV = "Rational(7,10)"


@E.kind("reverse", 1, [("(\\sin x + 3\\cos x)^2 + (3\\sin x - \\cos x)^2 = k", 10, ("$\\pm 6\\sin x\\cos x$ гишүүд устаж, $10\\sin^2 x + 10\\cos^2 x = 10$ үлдэнэ.", "The terms $\\pm 6\\sin x\\cos x$ cancel and $10\\sin^2 x + 10\\cos^2 x = 10$ is left."), [(4, ("$x = 0^\\circ$ үед зүүн талын утгыг бодож шалгаарай.", "Check with the value of the left side at $x = 0^\\circ$.")), (16, ("Коэффициентүүдийг нэмээд квадрат зэрэгт дэвшүүлж болохгүй.", "The coefficients cannot simply be added and squared.")), (1, ("Коэффициентүүдийг орхижээ. Тэд бас квадрат зэрэгт дэвшинэ.", "The coefficients were left out. They are squared too."))], "(sin(X)+3*cos(X))**2+(3*sin(X)-cos(X))**2-K"),
                       ("(\\sin x + \\cos x)^2 - (\\sin x - \\cos x)^2 = k\\sin 2x", 2, ("Зүүн тал $4\\sin x\\cos x = 2\\sin 2x$.", "The left side is $4\\sin x\\cos x = 2\\sin 2x$."), [(4, ("$4$ нь $\\sin x\\cos x$-ийн өмнөх тоо. $\\sin 2x$-ээр илэрхийлэх үлджээ.", "$4$ is the number in front of $\\sin x\\cos x$. It still has to be written with $\\sin 2x$.")), (1, ("Хоёр квадратад $\\sin 2x$ эсрэг тэмдэгтэй гарна. Хасахад тэд нэмэгдэнэ.", "In the two squares $\\sin 2x$ has opposite signs, so subtracting adds the two terms up.")), (0, ("$x = 45^\\circ$ үед зүүн тал $0$ биш.", "At $x = 45^\\circ$ the left side is not $0$."))], "(sin(X)+cos(X))**2-(sin(X)-cos(X))**2-K*sin(2*X)"),
                       ("\\cos^4 x - \\sin^4 x + k\\sin^2 x = 1", 2, ("$\\cos^4 x - \\sin^4 x = \\cos^2 x - \\sin^2 x = 1 - 2\\sin^2 x$ тул $k = 2$.", "$\\cos^4 x - \\sin^4 x = \\cos^2 x - \\sin^2 x = 1 - 2\\sin^2 x$, so $k = 2$."), [(1, ("$x = 90^\\circ$ үед зүүн тал $-1 + k$ болно. Шалгаарай.", "At $x = 90^\\circ$ the left side is $-1 + k$. Check it.")), (-2, ("Тэмдэг эсрэг байна. $x = 90^\\circ$ үед шалгаарай.", "The sign is wrong. Test $x = 90^\\circ$.")), (0, ("$x = 90^\\circ$ үед зүүн тал $1$ гарахгүй.", "At $x = 90^\\circ$ the left side would not be $1$."))], "cos(X)**4-sin(X)**4+K*sin(X)**2-1")])
def _(e, k, how, w, c):
    return P(f"${e}$ тэнцэтгэл адилтгал болох $k$ тоог олоорой.", f"Find the number $k$ for which ${e}$ is an identity.", f"${k}$", [(f"${a}$", "arith", t) for a, t in w], how,
             ("Хаалтыг нээж эсвэл үржигдэхүүн болгон задалж, Пифагорын адилтгал хэрэглээрэй.", "Expand or factor, then use the Pythagorean identity."), [z(c.replace("X", t).replace("K", str(k)), 0) for t in (XV, "Rational(-13,10)")])


_AT30 = {"\\cos x": "cos(pi/6)", "\\sin^2 x": "1/4", "2\\sin x": "1", "\\cos^2 x": "3/4", "\\sin x": "1/2", "2\\sin^2 x": "1/2", "2\\sin x\\cos x": "sqrt(3)/2", "\\sin^2 x\\cos^2 x": "3/16", "\\sin x + \\cos x": "1/2+sqrt(3)/2"}


@E.kind("direct", 2, [("\\frac{\\cos^2 x}{1 - \\sin x}", "+", "\\sin x", ["\\cos x", "\\sin^2 x", "2\\sin x"], "\\frac{(1 - \\sin x)(1 + \\sin x)}{1 - \\sin x} = 1 + \\sin x", "cos(X)**2/(1-sin(X))-1", "sin(X)"),
                      ("\\frac{1 - \\sin^4 x}{\\cos^2 x}", "+", "\\sin^2 x", ["\\cos^2 x", "\\sin x", "2\\sin^2 x"], "\\frac{(1 - \\sin^2 x)(1 + \\sin^2 x)}{\\cos^2 x} = 1 + \\sin^2 x", "(1-sin(X)**4)/cos(X)**2-1", "sin(X)**2"),
                      ("\\frac{\\sin^3 x + \\cos^3 x}{\\sin x + \\cos x}", "-", "\\sin x\\cos x", ["2\\sin x\\cos x", "\\sin^2 x\\cos^2 x", "\\sin x + \\cos x"], "\\sin^2 x - \\sin x\\cos x + \\cos^2 x = 1 - \\sin x\\cos x", "1-(sin(X)**3+cos(X)**3)/(sin(X)+cos(X))", "sin(X)*cos(X)")])
def _(e, s, v, w, how, a, b):
    return P(f"Адилтгалын нэг гишүүнийг $\\square$ дүрсээр далдалжээ: ${e} = 1 {s} \\square$. Далдлагдсан гишүүнийг бичээрэй. Хариуд зөвхөн $x$ өнцөг хэрэглээрэй.", f"One term of the identity is covered by $\\square$: ${e} = 1 {s} \\square$. Write the covered term. Use only the angle $x$ in it.", f"${v}$",
             [(f"${t}$", "wrong-term", ("Энэ гишүүнийг тавиад $x = 30^\\circ$ үед хоёр талыг жишээрэй. Тэнцэхгүй.", "Put this term in and compare the two sides at $x = 30^\\circ$. They are not equal.")) for t in w], (f"${e} = {how}$.",) * 2,
             ("Хүртвэрийг үржигдэхүүн болгон задлаарай.", "Factor the numerator."), [z(a.replace("X", XV), b.replace("X", XV))] + [f"Abs(N(({a.replace('X', '(pi/6)')})-({_AT30[t]}))) > 10**(-3)" for t in w])


@E.kind("recall", 2, [("\\cos^4 x - \\sin^4 x", ["(\\cos^2 x - \\sin^2 x)(\\cos^2 x + \\sin^2 x)", "\\cos^2 x - \\sin^2 x", "\\cos 2x"], 1, 1, ["cos(X)**4-sin(X)**4", "(cos(X)**2-sin(X)**2)*(cos(X)**2+sin(X)**2)", "cos(X)**2-sin(X)**2", "cos(2*X)"]),
                      ("\\frac{1 - \\cos 2x}{\\sin 2x}", ["\\frac{2\\sin^2 x}{2\\sin x\\cos x}", "\\frac{\\sin x}{\\cos x}", "~x"], 2, 0, ["(1-cos(2*X))/sin(2*X)", "2*sin(X)**2/(2*sin(X)*cos(X))", "sin(X)/cos(X)", "tan(X)"]),
                      ("\\frac{\\cos^2 x}{1 - \\sin x}", ["\\frac{1 - \\sin^2 x}{1 - \\sin x}", "\\frac{(1 - \\sin x)(1 + \\sin x)}{1 - \\sin x}", "1 + \\sin x"], 3, 1, ["cos(X)**2/(1-sin(X))", "(1-sin(X)**2)/(1-sin(X))", "(1-sin(X))*(1+sin(X))/(1-sin(X))", "1+sin(X)"])])
def _(e, st, k, i, c):
    nm = {1: ("Пифагорын адилтгал", "the Pythagorean identity"), 2: ("давхар өнцгийн томьёо", "a double-angle formula"), 3: ("квадратуудын ялгаврын томьёо", "the difference of two squares"), 4: ("ерөнхий үржигдэхүүнийг хураах", "cancelling a common factor")}
    lb = "ABC"
    t = lambda h: table(h, [[lb[j], f"$= {s}$"] for j, s in enumerate(st)])
    lm = ", ".join(f"${j}$: {nm[j][0]}" for j in nm)
    le = ", ".join(f"${j}$: {nm[j][1]}" for j in nm)
    return PT(f"${e}$ илэрхийллийг гурван алхмаар хувиргажээ. Дүрмүүдийг дугаарлая. {lm}. {lb[i]} алхамд хэрэглэсэн дүрмийн дугаарыг бичээрэй.{t(('Алхам', 'Бичлэг'))}", f"${e}$ was changed in three steps. Number the rules like this. {le}. Write the number of the rule used in step {lb[i]}.{t(('Step', 'Working'))}",
              f"${k}$", [(f"${j}$", "wrong-rule", (f"{lb[i]} алхмыг өмнөх бичлэгтэй нь жишээрэй. Энэ дүрэм тийм өөрчлөлт хийхгүй.", f"Compare step {lb[i]} with the working before it. This rule does not make that change.")) for j in nm if j != k],
              (f"{lb[i]} алхамд хэрэглэсэн дүрэм: {nm[k][0]}. Дугаар нь ${k}$.", f"The rule used in step {lb[i]} is {nm[k][1]}, number ${k}$."), ("Энэ алхамд яг юу өөрчлөгдсөнийг хараарай.", "Look at exactly what changed in this step."), [z(p.replace("X", XV), q.replace("X", XV)) for p, q in zip(c, c[1:])])


@E.kind("figure", 3, [(sp.Integer(2), sp.Integer(-2), 45, (2 * sp.sqrt(2), -2 * sp.sqrt(2)), 9), (sp.sqrt(3), sp.Integer(-1), 30, (sp.Integer(1), -sp.sqrt(3)), 5), (sp.Integer(1), sp.sqrt(3), 120, (sp.sqrt(3), sp.Integer(1)), 5)])
def _(a, b, z0, w3, top):
    pr = lambda p, q: f"$\\left({L(p)},\\ {L(q)}\\right)$"
    f = lambda t: (float(a) * math.sin(t) + float(b) * math.cos(t)) ** 2
    assert f(math.radians(z0)) < 1e-18 and a > 0 and (b < 0) == (z0 < 90)
    sb = -1 if b < 0 else 1
    neg = ("сөрөг", "negative") if b < 0 else ("эерэг", "positive")
    cs = ("эерэг", "positive") if z0 < 90 else ("сөрөг", "negative")
    return P("Зурагт $y = (a\\sin x + b\\cos x)^2$ функцийн графикийг өгчээ. $a > 0$ бол $(a,\\ b)$ хосыг бичээрэй.", "The figure shows the graph of $y = (a\\sin x + b\\cos x)^2$, where $a > 0$. Write the pair $(a,\\ b)$.", pr(a, b),
             [(pr(a, -b), "sign", ("$b$-ийн тэмдгийг график тэнхлэгт хүрэх цэгээр шалгаарай.", "Check the sign of $b$ with the point where the graph touches the axis.")), (pr(a * a, sb * b * b), "no-root", ("Графикаас $a^2$ ба $b^2$ уншигдана. Язгуур гаргах үлджээ.", "The graph gives $a^2$ and $b^2$. The roots still have to be taken.")), (pr(*w3), "wrong-place", ("$x = 0^\\circ$ үед $\\sin x = 0$ тул $y = b^2$, $x = 90^\\circ$ үед $y = a^2$.", "At $x = 0^\\circ$, $\\sin x = 0$, so $y = b^2$, and at $x = 90^\\circ$, $y = a^2$."))],
             (f"$x = 90^\\circ$ үед $y = a^2 = {L(a * a)}$ тул $a = {L(a)}$. $x = 0^\\circ$ үед $y = b^2 = {L(b * b)}$. $x = {dg(z0)}$ үед $y = 0$, өөрөөр хэлбэл $a\\sin x = -b\\cos x$. Энд $\\sin x$ эерэг, $\\cos x$ {cs[0]} тул $b$ {neg[0]}. $b = {L(b)}$.",
              f"At $x = 90^\\circ$, $y = a^2 = {L(a * a)}$, so $a = {L(a)}$. At $x = 0^\\circ$, $y = b^2 = {L(b * b)}$. At $x = {dg(z0)}$, $y = 0$, that is $a\\sin x = -b\\cos x$. Here $\\sin x$ is positive and $\\cos x$ is {cs[1]}, so $b$ is {neg[1]}. $b = {L(b)}$."),
             ("$x = 0^\\circ$ ба $x = 90^\\circ$ үеийн утгыг уншаад, дараа нь $y = 0$ байх цэгийг хараарай.", "Read the values at $x = 0^\\circ$ and $x = 90^\\circ$, then look at where $y = 0$."),
             [z(f"{sx(a)}*sin{D_(z0)}+{sx(b)}*cos{D_(z0)}", 0), f"Eq({sx(b)}**2, {sx(b * b)})"], fig=degs([f], (0, top), 45 if z0 == 45 else 30, 180))


@E.kind("explain", 3, [("\\sin 2x = 2\\sin x", (0, 180), "2\\sin x(\\cos x - 1) = 0", ("$\\sin x = 0$ эсвэл $\\cos x = 1$", "$\\sin x = 0$ or $\\cos x = 1$"), [(0,), (0, 90, 180), (90, 270)], lambda t: math.sin(2 * t) - 2 * math.sin(t), "sin(2*X)-2*sin(X)"),
                       ("(\\sin x + \\cos x)^2 = 1", (0, 90, 180, 270), "2\\sin x\\cos x = 0", ("$\\sin x = 0$ эсвэл $\\cos x = 0$", "$\\sin x = 0$ or $\\cos x = 0$"), [(0, 90), (45, 225), (0, 45, 90)], lambda t: (math.sin(t) + math.cos(t)) ** 2 - 1, "(sin(X)+cos(X))**2-1"),
                       ("\\cos(x + 60^\\circ) = \\cos x + \\cos 60^\\circ", (180, 300), "\\cos(x - 60^\\circ) = -\\frac{1}{2}", ("$x - 60^\\circ = 120^\\circ$ эсвэл $x - 60^\\circ = 240^\\circ$", "$x - 60^\\circ = 120^\\circ$ or $x - 60^\\circ = 240^\\circ$"), [(180,), (60, 180), (120, 240)], lambda t: math.cos(t + math.pi / 3) - math.cos(t) - 0.5, "cos(X+pi/3)-cos(X)-1/2")])
def _(e, s, one, val, w, f, c):
    scan(f, s)
    def fb(q):
        if set(q) < set(s):
            return "lost-pair", ("Энд үнэн, гэхдээ өөр утга бас бий.", "It is true here, but there are more values.")
        return "extra", ("Эдгээр утгыг тэнцэтгэлд орлуулж шалгаарай. Бүгдэд нь биелэхгүй.", "Substitute these values into the equality. It does not hold for all of them.")
    tail = ("$\\cos x$-ийг зүүн тийш шилжүүлж, нэг косинус болгоно", "Move $\\cos x$ to the left and join the terms into one cosine") if "60" in e else ("Бүгдийг нэг талд гаргаж хялбарчилна", "Collect everything on one side and simplify")
    return P(f"${e}$ нь адилтгал биш, гэхдээ $x$-ийн зарим утгад үнэн. ${D360}$ завсарт үнэн байх бүх $x$-ийг олоорой.", f"${e}$ is not an identity, but it is true for some $x$. Find all such $x$ for ${D360}$.", xd(s), [(xd(q), *fb(q)) for q in w],
             (f"{tail[0]}: ${one}$. {val[0]}. {xd(s)}.", f"{tail[1]}: ${one}$. {val[1]}. {xd(s)}."), ("Зөв томьёогоор задлаад, тэгшитгэл мэт бодоорой.", "Expand with the correct formula and solve it as an equation."), [z(c.replace("X", D_(v)), 0) for v in s])


@E.kind("multi-step", 3, [("~x + \\frac{\\cos x}{\\sin x}", "2", ["1", "4", "\\sin x + \\cos x"], "\\frac{\\sin^2 x + \\cos^2 x}{\\sin x\\cos x} = \\frac{1}{\\sin x\\cos x} = \\frac{2}{\\sin 2x}", "tan(X)+cos(X)/sin(X)", "2"),
                          ("\\frac{\\cos x}{\\sin x} - ~x", "2\\cos 2x", ["\\cos 2x", "2", "-2\\cos 2x"], "\\frac{\\cos^2 x - \\sin^2 x}{\\sin x\\cos x} = \\frac{\\cos 2x}{\\sin x\\cos x} = \\frac{2\\cos 2x}{\\sin 2x}", "cos(X)/sin(X)-tan(X)", "2*cos(2*X)"),
                          ("\\frac{(\\sin x + \\cos x)^2}{\\sin x\\cos x}", "2 + 2\\sin 2x", ["1 + \\sin 2x", "2", "2 + \\sin 2x"], "\\frac{1 + \\sin 2x}{\\sin x\\cos x} = \\frac{2 + 2\\sin 2x}{\\sin 2x}", "(sin(X)+cos(X))**2/(sin(X)*cos(X))", "2+2*sin(2*X)")])
def _(e, v, w, how, a, b):
    return PT(f"${e} = \\frac{{\\square}}{{\\sin 2x}}$ адилтгалын $\\square$ хүртвэрийг хялбарчилсан хэлбэрээр бичээрэй. Хариуд $x$ орвол зөвхөн $2x$ өнцөг хэрэглээрэй.", f"${e} = \\frac{{\\square}}{{\\sin 2x}}$ is an identity. Write the numerator $\\square$ in simplified form. If $x$ appears in it, use only the angle $2x$.", f"${v}$",
              [(f"${t}$", "forgot-two" if n == 0 else "wrong-term", ("$\\sin x\\cos x = \\frac{1}{2}\\sin 2x$. Энэ хагасаас гарах $2$-ыг мартжээ.", "$\\sin x\\cos x = \\frac{1}{2}\\sin 2x$. The $2$ that comes from this half was forgotten.") if n == 0 else ("$x = 30^\\circ$ үед хоёр талыг жишээрэй. Тэнцэхгүй.", "Compare the two sides at $x = 30^\\circ$. They are not equal.")) for n, t in enumerate(w)], (f"${e} = {how}$.",) * 2,
              ("Хуваарийг $\\sin x\\cos x$ болгоод, дараа нь $\\sin 2x$-ээр солиорой.", "Make the denominator $\\sin x\\cos x$, then change it to $\\sin 2x$."), [z(f"({a})*sin(2*X)".replace("X", t), b.replace("X", t)) for t in (XV, "Rational(3,10)")])


# ---------------------------------------------------------------- F
F_ = Part("F", 2, ("Суурь тэгшитгэлүүд", "Base equations"),
          ("Бүх шийдийг $x = \\ldots,\\ \\ldots$ хэлбэрээр, таслалаар тусгаарлаж бичээрэй.", "Write all solutions as $x = \\ldots,\\ \\ldots$, separated by commas."),
          ("Нэг функцтэй тэгшитгэлийн өгсөн завсар дахь бүх шийдийг олох.", "Find every solution of an equation with one function in the given interval."),
          ("Нэг эргэлтэд $x$ шийдийн хос нь синусын хувьд $180^\\circ - x$, косинусын хувьд $360^\\circ - x$, тангенсын хувьд $x + 180^\\circ$.", "In one turn the partner of a solution $x$ is $180^\\circ - x$ for sine, $360^\\circ - x$ for cosine and $x + 180^\\circ$ for the tangent."))


@F_.kind("recall", 1, [("\\sin", 200, 340), ("\\cos", 130, 230), ("~", 75, 255)])
def _(f, x, v):
    rule = {"\\sin": 180 - x, "\\cos": 360 - x, "~": 180 + x}
    assert v == rule[f] % 360
    nm = {"\\sin": ("Синусын", "sine"), "\\cos": ("Косинусын", "cosine"), "~": ("Тангенсын", "the tangent")}
    how = {"\\sin": ("Синус нь тэнцүү хоёр цэг босоо тэнхлэгийн хувьд тэгш хэмтэй", "Two points with equal sines are mirror images in the vertical axis"), "\\cos": ("Косинус нь тэнцүү хоёр цэг хэвтээ тэнхлэгийн хувьд тэгш хэмтэй", "Two points with equal cosines are mirror images in the horizontal axis"), "~": ("Тангенс $180^\\circ$ тутамд давтагдана", "The tangent repeats every $180^\\circ$")}[f]
    calc = {"\\sin": f"180^\\circ - {dg(x)} + 360^\\circ", "\\cos": f"360^\\circ - {dg(x)}", "~": f"{dg(x)} + 180^\\circ"}[f]
    ax = "~x = a" if f == "~" else f"{f} x = a"
    s = {"\\sin": "sin", "\\cos": "cos", "~": "tan"}[f]
    return PT(f"${D360}$ завсарт ${ax}$ тэгшитгэл хоёр шийдтэй. Нэг нь $x = {dg(x)}$. $a$-г бодолгүйгээр нөгөө шийдийг олоорой.", f"For ${D360}$ the equation ${ax}$ has two solutions. One is $x = {dg(x)}$. Without working out $a$, find the other.", f"$x = {dg(v)}$",
              [(f"$x = {dg(t % 360)}$", "wrong-pair", (f"{nm[k][0]} хосыг олох дүрэм хэрэглэжээ. Тэгшитгэл өөр функцтэй.", f"That uses the rule for {nm[k][1]}, but the equation has another function.")) for k, t in rule.items() if k != f] + [(f"$x = {dg(x + 90)}$", "wrong-pair", ("Энэ нь $90^\\circ$ эргүүлсэн цэг. Утга нь өөр.", "That is the point turned by $90^\\circ$. Its value is different."))],
              (f"{how[0]}. $x = {calc} = {dg(v)}$.", f"{how[1]}. $x = {calc} = {dg(v)}$."), ("Нэгж тойрог дээр ижил утгатай нөгөө цэгийг олоорой.", "Find the other point of the unit circle with the same value."), [z(f"{s}({x}*pi/180)", f"{s}({v}*pi/180)")])


@F_.kind("recall", 1, [([("\\sin x = -\\frac{1}{3}", 2), ("~x = -4", 2), ("\\cos x = -1", 1), ("\\sin x = \\frac{4}{3}", 0)], 3, "cos(pi)", -1),
                       ([("\\cos x = \\frac{1}{5}", 2), ("\\sin x = 1", 1), ("~x = \\frac{1}{5}", 2), ("\\sin x = 0", 2)], 2, "sin(pi/2)", 1),
                       ([("\\cos x = 0", 2), ("\\cos x = -\\frac{3}{2}", 0), ("~x = 0", 2), ("\\cos x = 1", 1)], 4, "cos(0)", 1)])
def _(rows, k, ck, cv):
    n = {0: ("шийдгүй: синус, косинус $1$-ээс их, $-1$-ээс бага утга авахгүй", "no solution: a sine or a cosine is never above $1$ or below $-1$"), 2: ("хоёр шийдтэй", "two solutions")}

    def cnt(e):
        f, r = e.split("x = ")
        c = float(sp.sympify(re.sub(r"\\frac\{(\d+)\}\{(\d+)\}", r"\1/\2", r)))
        return 2 if "~" in f else 0 if abs(c) > 1 else 1 if abs(c) == 1 else 2
    assert all(cnt(e) == q for e, q in rows) and [i + 1 for i, r in enumerate(rows) if r[1] == 1] == [k]
    t = lambda h: table(h, [[f"${i + 1}$", f"${r[0]}$"] for i, r in enumerate(rows)])
    return PT(f"Хүснэгтэд ${D360}$ завсарт яг нэг шийдтэй тэгшитгэл ганцхан бий. Мөрийнх нь дугаарыг бичээрэй.{t(('№', 'Тэгшитгэл'))}", f"Just one equation in the table has exactly one solution for ${D360}$. Write the number of its row.{t(('No.', 'Equation'))}", f"${k}$",
              [(f"${i + 1}$", "count", (f"Энэ тэгшитгэл {n[r[1]][0]}.", f"This equation has {n[r[1]][1]}.")) for i, r in enumerate(rows) if i + 1 != k],
              (f"${rows[k - 1][0]}$ байх цэг нэгж тойрог дээр ганцхан бий.", f"Only one point of the unit circle has ${rows[k - 1][0]}$."), ("Утга бүрийг нэгж тойргийн хэдэн цэг авахыг тоолоорой.", "Count how many points of the unit circle take each value."), [z(ck, cv), f"Eq({[r[1] for r in rows].count(1)}, 1)"])


@F_.kind("direct", 2, [("2\\cos x + \\sqrt{3} = 0", (-PI, PI), (-5 * PI / 6, 5 * PI / 6), "\\cos x = -\\frac{\\sqrt{3}}{2}", (5 * PI / 6, 7 * PI / 6), (-PI / 6, PI / 6), lambda t: 2 * math.cos(t) + math.sqrt(3), "2*cos(X)+sqrt(3)"),
                       ("2\\sin x + \\sqrt{3} = 0", (-PI / 2, 3 * PI / 2), (-PI / 3, 4 * PI / 3), "\\sin x = -\\frac{\\sqrt{3}}{2}", (4 * PI / 3, 5 * PI / 3), (PI / 3, 2 * PI / 3), lambda t: 2 * math.sin(t) + math.sqrt(3), "2*sin(X)+sqrt(3)"),
                       ("~x - \\sqrt{3} = 0", (-PI, PI), (-2 * PI / 3, PI / 3), "~x = \\sqrt{3}", (PI / 3, 4 * PI / 3), (-PI / 3, 2 * PI / 3), lambda t: math.sin(t) - math.sqrt(3) * math.cos(t), "tan(X)-sqrt(3)")])
def _(e, r, s, one, w1, w2, f, c):
    scan(f, [deg(v) for v in s], deg(r[0]), deg(r[1]), closed=True)
    assert float(w1[1]) > float(r[1])
    return PT(*find(e, f"{L(r[0])} \\le x \\le {L(r[1])}"), xs(s), [(xs(w1), "interval", (f"{m(w1[1])} нь өгсөн завсарт ороогүй. Түүнээс $2\\pi$-г хасаарай.", f"{m(w1[1])} is outside the given interval. Subtract $2\\pi$ from it.")), (xs(w2), "sign", ("Тусгаарласан утгын тэмдгийг шалгаарай.", "Check the sign of the value after isolating the function.")), (xs(s[1:]), "lost-pair")],
              (f"${one}$. Энэ завсарт {xs(s)}.", f"${one}$. In this interval {xs(s)}."), ("Завсарт сөрөг өнцөг ч бий.", "The interval contains negative angles too."), [z(c.replace("X", sx(v)), 0) for v in s])


@F_.kind("figure", 2, [("sin", 35, (145, 395, 505)), ("cos", 40, (320, 400, 680)), ("sin", 200, (340, 560, 700))])
def _(f, a, s):
    fn = getattr(math, f)
    h = fn(math.radians(a))
    scan(lambda t: fn(t) - h, sorted((a, *s)), 0, 720)
    fg = degs([fn], (-1, 1), 90, 720, ys=1, lines=[(0, h, None, True)], points=[(a, round(h, 4), "A")])
    first = (180 - a if f == "sin" else 360 - a) % 360
    half = [t for t in (a + 180, a + 360, a + 540) if t < 720]
    return P(f"$\\{f} x = k$ тэгшитгэлийн шийд бүр нь зураг дээрх график тасархай шулуунтай огтлолцох цэгийн $x$ координат юм. $A$ цэгт $x = {dg(a)}$. ${rng(0, 720)}$ завсар дахь бусад гурван шийдийг олоорой.", f"The solutions of $\\{f} x = k$ are the $x$ coordinates of the points where the graph meets the dashed line in the figure. At $A$, $x = {dg(a)}$. Find the other three solutions for ${rng(0, 720)}$.",
             xd(s), [(xd(s[:1]), "lost-pair", ("Завсарт хоёр эргэлт багтана. Хоёр дахь долгион дээр ч шийд бий.", "The interval holds two turns. The second wave has solutions too.")), (xd((a + 90, a + 180, a + 270)), "wrong-pair", ("Шийдүүд $90^\\circ$ тутамд давтагдахгүй. Долгионы тэгш хэмийг ашиглаарай.", "The solutions do not repeat every $90^\\circ$. Use the symmetry of the wave.")), (xd(half), "wrong-pair", (f"$\\{f} x$ нь $180^\\circ$ биш, $360^\\circ$ тутамд давтагдана.", f"$\\{f} x$ repeats every $360^\\circ$, not every $180^\\circ$."))],
             (f"Эхний эргэлтийн нөгөө шийд ${dg(first)}$. Хоёуланд нь $360^\\circ$ нэмбэл ${dg(a + 360)}$ ба ${dg(first + 360)}$. {xd(s)}.", f"The other solution in the first turn is ${dg(first)}$. Adding $360^\\circ$ to both gives ${dg(a + 360)}$ and ${dg(first + 360)}$. {xd(s)}."),
             ("Эхлээд нэг долгион доторх хосыг олоод, дараа нь үеийг нэмээрэй.", "First find the partner within one wave, then add the period."), [z(f"{f}({v}*pi/180)", f"{f}({a}*pi/180)") for v in s], fig=fg)


@F_.kind("multi-step", 2, [("\\sin x = \\cos 50^\\circ", (40, 140), "\\cos 50^\\circ = \\sin 40^\\circ", [((50, 130), ("$\\cos 50^\\circ$ нь $\\sin 50^\\circ$-тай тэнцүү биш.", "$\\cos 50^\\circ$ is not equal to $\\sin 50^\\circ$.")), ((40, 320), ("$320^\\circ$ өнцгийн синус сөрөг.", "The sine of $320^\\circ$ is negative."))], lambda t: math.sin(t) - math.cos(math.radians(50)), "sin(X)-cos(5*pi/18)"),
                           ("\\cos x = \\sin 20^\\circ", (70, 290), "\\sin 20^\\circ = \\cos 70^\\circ", [((20, 340), ("$\\sin 20^\\circ$ нь $\\cos 20^\\circ$-тай тэнцүү биш.", "$\\sin 20^\\circ$ is not equal to $\\cos 20^\\circ$.")), ((70, 110), ("$110^\\circ$ өнцгийн косинус сөрөг.", "The cosine of $110^\\circ$ is negative."))], lambda t: math.cos(t) - math.sin(math.radians(20)), "cos(X)-sin(pi/9)"),
                           ("\\sin x = -\\cos 70^\\circ", (200, 340), "-\\cos 70^\\circ = -\\sin 20^\\circ", [((250, 290), ("$\\cos 70^\\circ$ нь $\\sin 70^\\circ$-тай тэнцүү биш.", "$\\cos 70^\\circ$ is not equal to $\\sin 70^\\circ$.")), ((20, 160), ("Хасах тэмдгийг мартжээ.", "The minus sign was forgotten."))], lambda t: math.sin(t) + math.cos(math.radians(70)), "sin(X)+cos(7*pi/18)")])
def _(e, s, one, w, f, c):
    scan(f, s)
    return P(*find(e, D360), xd(s), [(xd(a), "wrong-pair", t) for a, t in w] + [(xd(s[:1]), "lost-pair")],
             (f"${one}$. Ийм утгатай хоёр өнцөг бий: {xd(s)}.", f"${one}$. Two angles have this value: {xd(s)}."), ("Гүйцээлт өнцөг ашиглан хоёр талд ижил функц гаргаарай.", "Use the complementary angle to get the same function on both sides."), [z(c.replace("X", D_(v)), 0) for v in s])


@F_.kind("direct", 2, [("4\\sin^2 x = 3", PI / 3, "\\sin x = \\pm\\frac{\\sqrt{3}}{2}", (0, 1), PI / 6, lambda t: 4 * math.sin(t) ** 2 - 3, "4*sin(X)**2-3"),
                       ("2\\cos^2 x = 1", PI / 4, "\\cos x = \\pm\\frac{\\sqrt{2}}{2}", (0, 3), PI / 3, lambda t: 2 * math.cos(t) ** 2 - 1, "2*cos(X)**2-1"),
                       ("3~2x = 1", PI / 6, "~x = \\pm\\frac{\\sqrt{3}}{3}", (0, 2), PI / 3, lambda t: 3 * math.sin(t) ** 2 - math.cos(t) ** 2, "3*tan(X)**2-1")])
def _(e, r, one, pos, w, f, c):
    four = lambda q: (q, PI - q, PI + q, 2 * PI - q)
    s = four(r)
    scan(f, [deg(v) for v in s])
    return PT(*find(e, R2), xs(s), [(xs([s[i] for i in pos]), "lost-negative", ("Язгуур гаргахад сөрөг утга бас гарна.", "Taking the root gives a negative value too.")), (xs(four(w)), "wrong-value", ("Онцгой өнцгийн утгыг дахин шалгаарай.", "Check the value at the special angle again.")), (xs(s[:1]), "lost-pair")],
              (f"${one}$. Мөч бүрт нэг шийд гарна: {xs(s)}.", f"${one}$. Each quadrant holds one solution: {xs(s)}."), ("Язгуур гаргахдаа $\\pm$ тэмдгийг бүү мартаарай.", "Remember the $\\pm$ sign when taking the root."), [z(c.replace("X", sx(v)), 0) for v in s])


@F_.kind("find-the-mistake", 3, [("\\sin x = -\\frac{1}{2}", -30, (30, 150), (210, 330), [(150, 330), (210,)], lambda t: math.sin(t) + 0.5, "sin(X)+1/2"),
                                 ("\\cos x = -\\frac{\\sqrt{2}}{2}", 135, (45, 135), (135, 225), [(135, 315), (135,)], lambda t: math.cos(t) + math.sqrt(2) / 2, "cos(X)+sqrt(2)/2"),
                                 ("~x = -1", -45, (45, 225), (135, 315), [(45, 135), (135,)], lambda t: math.sin(t) + math.cos(t), "tan(X)+1")])
def _(e, k, bad, s, w, f, c):
    scan(f, s)
    return PT(f"${e}$ тэгшитгэлийг бодоход тооны машин ${dg(k)}$ гэж гаргажээ. Үүнийг хараад Болд ${D360}$ завсарт {xd(bad)} гэж буруу бичжээ. Бүх зөв шийдийг бичээрэй.", f"For ${e}$ a calculator gives ${dg(k)}$. From this, Bold wrongly wrote {xd(bad)} for ${D360}$. Write all the correct solutions.",
              xd(s), [(xd(bad), "sign", ("Энэ нь Болдын хариу. Хоёр утгыг орлуулж тэмдгийг нь шалгаарай.", "That is Bold's answer. Substitute both values and check the signs.")), (xd(w[0]), "wrong-pair", ("Энэ хоёр өнцгийн нэгэнд нь функцийн утга эерэг гарна.", "One of these two angles gives a positive value.")), (xd(w[1]), "lost-pair")],
              (f"Функцийн утга сөрөг байх хоёр мөчийг авна. {xd(s)}.", f"Take the two quadrants in which the function is negative. {xd(s)}."), ("Энэ функц хоёр мөчид сөрөг. Аль мөчүүд вэ?", "The function is negative in two quadrants. Name them."), [z(c.replace("X", D_(v)), 0) for v in s])


# ---------------------------------------------------------------- G
G_ = Part("G", 3, ("Олон алхамтай тэгшитгэл", "Equations in several steps"),
          ("Бүх шийдийг $x = \\ldots,\\ \\ldots$ хэлбэрээр, таслалаар тусгаарлаж бичээрэй.", "Write all solutions as $x = \\ldots,\\ \\ldots$, separated by commas."),
          ("Холимог тэгшитгэлийг суурь тэгшитгэлүүд болгон задалж, гадны шийдийг хасах.", "Break a mixed equation into base equations and remove false solutions."),
          ("Нэг функцэд шилжүүлнэ, нэг өнцөг болгоно эсвэл үржигдэхүүн болгон задална. Эцэст нь анхны тэгшитгэлд шалгана.", "Change to one function or to one angle, or factor. At the end check in the original equation."))


@G_.kind("stripped-drill", 1, [("\\cos 2x + 3\\sin x = 2", "sin", "2u^2 - 3u + 1 = 0", ["2u^2 + 3u + 1 = 0", "2u^2 + 3u - 3 = 0", "2u^2 - 3u - 1 = 0"], "\\cos 2x = 1 - 2u^2", (2, -3, 1), "cos(2*X)+3*sin(X)-2", -1),
                               ("2\\sin^2 x = 3\\cos x", "cos", "2u^2 + 3u - 2 = 0", ["2u^2 - 3u - 2 = 0", "2u^2 + 3u + 2 = 0", "2u^2 + 3u - 1 = 0"], "\\sin^2 x = 1 - u^2", (2, 3, -2), "2*sin(X)**2-3*cos(X)", -1),
                               ("\\cos 2x = 5\\cos x + 2", "cos", "2u^2 - 5u - 3 = 0", ["2u^2 + 5u + 1 = 0", "2u^2 - 5u - 1 = 0", "2u^2 + 5u - 3 = 0"], "\\cos 2x = 2u^2 - 1", (2, -5, -3), "cos(2*X)-5*cos(X)-2", 1)])
def _(e, f, v, w, how, k, c, sg_):
    u = f"{f}({XV})"
    return P(f"$u = \\{f} x$ гэж тэмдэглээд ${e}$ тэгшитгэлийг $au^2 + bu + c = 0$ хэлбэрт шилжүүлээрэй. $a = 2$ байг. Бодох шаардлагагүй.", f"Put $u = \\{f} x$ and rewrite ${e}$ in the form $au^2 + bu + c = 0$ with $a = 2$. Do not solve it.", f"${v}$",
             [(f"${t}$", "sign", ("Бүх гишүүнийг нэг талд гаргахдаа тэмдэг, тоогоо дахин шалгаарай.", "Check the signs and the numbers again when all the terms are moved to one side.")) for t in w], (f"${how}$. Орлуулж, эмхэтгэвэл ${v}$.", f"${how}$. Substituting and collecting terms gives ${v}$."),
             (f"Бүх гишүүнийг зөвхөн $\\{f} x$-ээр бичээрэй.", f"Write every term with $\\{f} x$ only."), [z(c.replace("X", XV), f"({sg_})*({k[0]}*{u}**2+({k[1]})*{u}+({k[2]}))")])


@G_.kind("direct", 2, [("\\sin 3x\\cos x - \\cos 3x\\sin x = \\frac{1}{2}", 180, (15, 75), "\\sin 2x = \\frac{1}{2}", [((15, 165), ("Хосыг $x$-т биш, $2x$-т олоод дараа нь хуваана.", "Find the partner for $2x$, not for $x$, and then divide.")), ((30, 150), ("Эдгээр нь $2x$-ийн утга. $2$-т хуваах үлджээ.", "Those are values of $2x$. They still have to be divided by $2$.")), ((15,), WHY["lost-pair"])], lambda t: math.sin(2 * t) - 0.5, "sin(3*X)*cos(X)-cos(3*X)*sin(X)-1/2"),
                       ("\\cos 3x\\cos 2x + \\sin 3x\\sin 2x = -\\frac{1}{2}", 360, (120, 240), "\\cos x = -\\frac{1}{2}", [((24, 48), ("Ижил функцийн үржвэрүүд нэмэх тэмдэгтэй бол $\\cos 5x$ биш, $\\cos x$ гарна.", "Matching products with a plus give $\\cos x$, not $\\cos 5x$.")), ((60, 300), ("Утгын хасах тэмдгийг мартжээ.", "The minus sign of the value was forgotten.")), ((210, 330), ("Эдгээр нь синус нь $-\\frac{1}{2}$ байх өнцгүүд.", "Those are the angles whose sine is $-\\frac{1}{2}$."))], lambda t: math.cos(t) + 0.5, "cos(3*X)*cos(2*X)+sin(3*X)*sin(2*X)+1/2"),
                       ("\\sin x\\cos 2x + \\cos x\\sin 2x = 1", 360, (30, 150, 270), "\\sin 3x = 1", [((30,), ("$3x$ өнцөг $1080^\\circ$ хүртэл өөрчлөгдөнө. Өөр шийд бас бий.", "The angle $3x$ runs up to $1080^\\circ$, so there are more solutions.")), ((90,), ("Энэ нь $3x$-ийн утга. $3$-т хуваах үлджээ.", "That is a value of $3x$. It still has to be divided by $3$.")), ((30, 210), ("$x = 210^\\circ$ үед $\\sin 3x = -1$.", "At $x = 210^\\circ$, $\\sin 3x = -1$."))], lambda t: math.sin(3 * t) - 1, "sin(X)*cos(2*X)+cos(X)*sin(2*X)-1")])
def _(e, hi, s, one, w, f, c):
    scan(f, s, 0, hi)
    return P(*find(e, rng(0, hi)), xd(s), [(xd(a), "wrong-pair", t) for a, t in w], (f"Зүүн талыг нэг функц болговол ${one}$. {xd(s)}.", f"The left side joins into one function: ${one}$. {xd(s)}."),
             ("Зүүн тал ямар нийлбэр эсвэл ялгаврын томьёоны задаргаа вэ?", "What sum or difference formula has the left side as its expansion?"), [z(c.replace("X", D_(v)), 0) for v in s])


@G_.kind("find-the-mistake", 2, [("\\cos 2x + \\sin x = 0", ["1 - 2\\sin^2 x + \\sin x = 0", "2\\sin^2 x - \\sin x - 1 = 0", "(2\\sin x - 1)(\\sin x + 1) = 0", "\\sin x = \\frac{1}{2},\\ \\sin x = -1"], 3, ("$(2\\sin x - 1)(\\sin x + 1)$-ийн хаалтыг нээвэл дунд нь $+\\sin x$ гарна. Зөв задаргаа $(2\\sin x + 1)(\\sin x - 1) = 0$.", "Expanding $(2\\sin x - 1)(\\sin x + 1)$ gives a middle term $+\\sin x$. The correct factoring is $(2\\sin x + 1)(\\sin x - 1) = 0$."), ["cos(2*X)+sin(X)", "1-2*sin(X)**2+sin(X)", "-(2*sin(X)**2-sin(X)-1)", "-(2*sin(X)-1)*(sin(X)+1)"]),
                                 ("2\\cos^2 x = \\cos x", ["2\\cos^2 x - \\cos x = 0", "\\cos x(2\\cos x - 1) = 0", "\\cos x = 0,\\ \\cos x = \\frac{1}{2}", "x = 60^\\circ,\\ 90^\\circ,\\ 300^\\circ"], 4, ("$\\cos x = 0$ тэгшитгэл хоёр шийдтэй: $90^\\circ$ ба $270^\\circ$. Хоёр дахийг нь орхижээ.", "$\\cos x = 0$ has two solutions, $90^\\circ$ and $270^\\circ$. The second was left out."), ["2*cos(X)**2-cos(X)", "2*cos(X)**2-cos(X)", "cos(X)*(2*cos(X)-1)", "cos(X)*(2*cos(X)-1)"]),
                                 ("2\\cos^2 x + 3\\sin x = 3", ["2(1 - \\sin^2 x) + 3\\sin x = 3", "2\\sin^2 x + 3\\sin x + 1 = 0", "(2\\sin x + 1)(\\sin x + 1) = 0", "\\sin x = -\\frac{1}{2},\\ \\sin x = -1"], 2, ("Гишүүнийг нөгөө тал руу шилжүүлэхэд тэмдэг нь эргэнэ. Зөв нь $2\\sin^2 x - 3\\sin x + 1 = 0$.", "A term changes sign when it moves to the other side. It should be $2\\sin^2 x - 3\\sin x + 1 = 0$."), ["2*cos(X)**2+3*sin(X)-3", "2*(1-sin(X)**2)+3*sin(X)-3", "-(2*sin(X)**2+3*sin(X)+1)", "-(2*sin(X)+1)*(sin(X)+1)"])])
def _(e, st, k, how, c):
    rows = [[f"${i + 1}$", f"${s}$"] for i, s in enumerate(st)]
    c = [t.replace("X", XV) for t in c]
    chk = [z(c[j], c[j + 1]) if j + 1 != k else f"Abs(N(({c[j]})-({c[j + 1]}))) > 10**(-3)" for j in range(3)] + (["Eq(cos(3*pi/2), 0)"] if k == 4 else [])
    return P(f"${D360}$ завсарт ${e}$ тэгшитгэлийг бодсон бодолтод нэг алдаа байна. Алдаатай алхмын дугаарыг бичээрэй.{table(('Алхам', 'Бичлэг'), rows)}", f"There is one mistake in this solution of ${e}$ for ${D360}$. Write the number of the wrong step.{table(('Step', 'Working'), rows)}",
             f"${k}$", [(f"${j}$", "good-step", ("Энэ алхам өмнөх бичлэгээсээ зөв гарсан.", "This step does follow from the working before it.")) for j in (1, 2, 3, 4) if j != k], (f"Алдаа ${k}$ дугаартай алхамд байна. " + how[0], f"The mistake is in step ${k}$. " + how[1]),
             ("Алхам бүрийг өмнөхтэй нь жишээрэй.", "Compare each step with the one before it."), chk)


@G_.kind("multi-step", 2, [("4\\sin x\\cos x - 2\\sin x + 2\\cos x - 1 = 0", "(2\\sin x + 1)(2\\cos x - 1) = 0", ("$\\sin x = -\\frac{1}{2}$ эсвэл $\\cos x = \\frac{1}{2}$", "$\\sin x = -\\frac{1}{2}$ or $\\cos x = \\frac{1}{2}$"), (PI / 3, 7 * PI / 6, 5 * PI / 3, 11 * PI / 6), (PI / 3, 5 * PI / 3), (PI / 6, 2 * PI / 3, 5 * PI / 6, 4 * PI / 3), lambda t: 4 * math.sin(t) * math.cos(t) - 2 * math.sin(t) + 2 * math.cos(t) - 1, "4*sin(X)*cos(X)-2*sin(X)+2*cos(X)-1"),
                           ("2\\sin x\\cos x + \\sin x - 2\\cos x - 1 = 0", "(\\sin x - 1)(2\\cos x + 1) = 0", ("$\\sin x = 1$ эсвэл $\\cos x = -\\frac{1}{2}$", "$\\sin x = 1$ or $\\cos x = -\\frac{1}{2}$"), (PI / 2, 2 * PI / 3, 4 * PI / 3), (2 * PI / 3, 4 * PI / 3), (PI / 3, 3 * PI / 2, 5 * PI / 3), lambda t: 2 * math.sin(t) * math.cos(t) + math.sin(t) - 2 * math.cos(t) - 1, "2*sin(X)*cos(X)+sin(X)-2*cos(X)-1"),
                           ("2\\sin x\\cos x + 2\\sin x - \\cos x - 1 = 0", "(2\\sin x - 1)(\\cos x + 1) = 0", ("$\\sin x = \\frac{1}{2}$ эсвэл $\\cos x = -1$", "$\\sin x = \\frac{1}{2}$ or $\\cos x = -1$"), (PI / 6, 5 * PI / 6, PI), (PI / 6, 5 * PI / 6), (0, 7 * PI / 6, 11 * PI / 6), lambda t: 2 * math.sin(t) * math.cos(t) + 2 * math.sin(t) - math.cos(t) - 1, "2*sin(X)*cos(X)+2*sin(X)-cos(X)-1")])
def _(e, fac, val, s, w1, w2, f, c):
    s = [sp.sympify(v) for v in s]
    scan(f, [deg(v) for v in s])
    return P(*find(e, R2), xs(s), [(xs(w1), "lost-branch", ("Нөгөө үржигдэхүүний шийд дутуу байна.", "The solutions of the other factor are missing.")), (xs(w2), "sign", ("Үржигдэхүүн бүрийг $0$-тэй тэнцүүлэхдээ тэмдгээ шалгаарай.", "Check the signs when each factor is set equal to $0$.")), (xs(s[:1]), "lost-pair")],
             (f"${fac}$. {val[0]}. {xs(s)}.", f"${fac}$. {val[1]}. {xs(s)}."), ("Гишүүдийг хоёр хоёроор нь бүлэглэж, ерөнхий үржигдэхүүнийг хаалтын өмнө гаргаарай.", "Group the terms in pairs and take out the common factor."), [z(c.replace("X", sx(v)), 0) for v in s])


@G_.kind("explain", 3, [("\\cos x = 1 + \\sin x", "2\\sin x(\\sin x + 1) = 0", (0, 180, 270), 180, ("$\\cos 180^\\circ = -1$, харин $1 + \\sin 180^\\circ = 1$", "$\\cos 180^\\circ = -1$ but $1 + \\sin 180^\\circ = 1$"), lambda t: math.cos(t) - 1 - math.sin(t), lambda t: 2 * math.sin(t) * (math.sin(t) + 1), "cos(X)-1-sin(X)"),
                        ("\\sin x = 1 + \\cos x", "2\\cos x(\\cos x + 1) = 0", (90, 180, 270), 270, ("$\\sin 270^\\circ = -1$, харин $1 + \\cos 270^\\circ = 1$", "$\\sin 270^\\circ = -1$ but $1 + \\cos 270^\\circ = 1$"), lambda t: math.sin(t) - 1 - math.cos(t), lambda t: 2 * math.cos(t) * (math.cos(t) + 1), "sin(X)-1-cos(X)"),
                        ("\\sqrt{3}\\cos x = 1 + \\sin x", "2(2\\sin x - 1)(\\sin x + 1) = 0", (30, 150, 270), 150, ("$\\sqrt{3}\\cos 150^\\circ = -\\frac{3}{2}$, харин $1 + \\sin 150^\\circ = \\frac{3}{2}$", "$\\sqrt{3}\\cos 150^\\circ = -\\frac{3}{2}$ but $1 + \\sin 150^\\circ = \\frac{3}{2}$"), lambda t: math.sqrt(3) * math.cos(t) - 1 - math.sin(t), lambda t: 2 * (2 * math.sin(t) - 1) * (math.sin(t) + 1), "sqrt(3)*cos(X)-1-sin(X)")])
def _(e, sq, cand, bad, how, f, g, c):
    scan(f, [t for t in cand if t != bad])
    scan(g, cand)
    return P(f"${e}$ тэгшитгэлийн хоёр талыг квадрат зэрэгт дэвшүүлж хялбарчлахад ${sq}$ гарчээ. Эндээс ${D360}$ завсарт {xd(cand)} гэж олжээ. Эдгээрийн нэг нь гадны шийд, өөрөөр хэлбэл анхны тэгшитгэлийг хангахгүй. Түүнийг бичээрэй.", f"Squaring both sides of ${e}$ and simplifying gave ${sq}$. For ${D360}$ this gives {xd(cand)}. One of these is a false solution: it does not satisfy the original equation. Write it.",
             f"$x = {dg(bad)}$", [(f"$x = {dg(t)}$", "extra", ("Энэ утга анхны тэгшитгэлийг хангана.", "This value satisfies the original equation.")) for t in cand if t != bad] + [(("гадны шийд байхгүй", "there is no false solution"), "extra", ("Гурвууланг нь анхны тэгшитгэлд орлуулж шалгаарай.", "Substitute all three into the original equation."))],
             (f"{how[0]}. Хоёр тал эсрэг тэмдэгтэй тул зөвхөн квадратууд нь тэнцэнэ.", f"{how[1]}. The two sides have opposite signs, so only their squares are equal."), ("Утга бүрийг анхны тэгшитгэлд орлуулаарай.", "Put each value into the original equation."), [z(c.replace("X", D_(t)), 0) if t != bad else f"Abs(N({c.replace('X', D_(t))})) > 10**(-3)" for t in cand])


@G_.kind("multi-step", 3, [("\\frac{\\sin 2x}{\\sin x} = 0", (90, 270), "\\sin 2x = 0", "\\sin x \\ne 0", (0, 180), lambda t: math.sin(2 * t), "sin(2*X)/sin(X)"),
                           ("\\frac{\\cos 2x}{\\sqrt{2}\\cos x - 1} = 0", (135, 225), "\\cos 2x = 0", "\\cos x \\ne \\frac{\\sqrt{2}}{2}", (45, 315), lambda t: math.cos(2 * t), "cos(2*X)/(sqrt(2)*cos(X)-1)"),
                           ("\\frac{\\sin 2x}{1 - \\cos x} = 0", (90, 180, 270), "\\sin 2x = 0", "\\cos x \\ne 1", (0,), lambda t: math.sin(2 * t), "sin(2*X)/(1-cos(X))")])
def _(e, s, num, dn, holes, f, c):
    scan(f, s, holes=holes)
    al = sorted((*s, *holes))
    return P(*find(e, D360), xd(s), [(xd(al), "extra", ("Хуваарийг $0$ болгох өнцөг орсон байна. Тэнд бутархай утгагүй.", "An angle that makes the denominator $0$ is still in the list. The fraction has no value there.")), (xd(holes), "extra", ("Энд хуваарь $0$ болно.", "Here the denominator is $0$.")), (xd(s[:1]), "lost-pair")],
             (f"Хүртвэрээс ${num}$, эндээс {xd(al)}. Хуваарь $0$ биш байх ёстой тул ${dn}$. Үлдэх нь {xd(s)}.", f"The numerator gives ${num}$, so {xd(al)}. The denominator must not be $0$, so ${dn}$. What remains is {xd(s)}."),
             ("Хүртвэр нь $0$, хуваарь нь $0$ биш байхад бутархай $0$-тэй тэнцүү.", "A fraction is $0$ when its numerator is $0$ and its denominator is not."), [z(c.replace("X", D_(v)), 0) for v in s])


@G_.kind("multi-step", 3, [(1, 3, "- (1 + \\sqrt{3})\\sin x\\cos x + \\sqrt{3}\\cos^2 x", (45, 60, 225, 240), (45, 60), (30, 45, 210, 225), "sin(X)**2-(1+sqrt(3))*sin(X)*cos(X)+sqrt(3)*cos(X)**2"),
                           (1, -3, "+ (\\sqrt{3} - 1)\\sin x\\cos x - \\sqrt{3}\\cos^2 x", (45, 120, 225, 300), (45, 120), (60, 135, 240, 315), "sin(X)**2+(sqrt(3)-1)*sin(X)*cos(X)-sqrt(3)*cos(X)**2"),
                           (-1, 3, "- (\\sqrt{3} - 1)\\sin x\\cos x - \\sqrt{3}\\cos^2 x", (60, 135, 240, 315), (60, 135), (45, 120, 225, 300), "sin(X)**2-(sqrt(3)-1)*sin(X)*cos(X)-sqrt(3)*cos(X)**2")])
def _(a, b, rest, s, w1, w2, c):
    t1, t2 = sp.Integer(a), (1 if b > 0 else -1) * sp.sqrt(3)
    lam = eval("lambda X: " + c, {"sin": math.sin, "cos": math.cos, "sqrt": math.sqrt})
    scan(lam, s)
    w2b = ("Тангенсын утгуудыг онцгой өнцөгтэй нь дахин тулгаарай.", "Match the values of the tangent with the special angles again.") if a > 0 and b > 0 else ("Тангенсын хоёр утгын тэмдгийг шалгаарай.", "Check the signs of the two values of the tangent.")
    return PT(*find(f"\\sin^2 x {rest} = 0", D360), xd(s), [(xd(w1), "lost-pair", ("Тангенсын утга бүр нэг эргэлтэд хоёр шийд өгнө.", "Each value of the tangent has two solutions in one turn.")), (xd(w2), "sign", w2b), (xd((s[0], s[2])), "lost-branch", ("Квадрат тэгшитгэлийн нөгөө язгуур дутуу байна.", "The other root of the quadratic is missing."))],
              (f"$\\cos x = 0$ үед $\\sin^2 x = 1$ тул тэгшитгэл биелэхгүй. Иймд $\\cos^2 x$-д хувааж болно. $~x = {L(t1)}$ эсвэл $~x = {L(t2)}$. {xd(s)}.", f"If $\\cos x = 0$, then $\\sin^2 x = 1$ and the equation fails. So we may divide by $\\cos^2 x$. $~x = {L(t1)}$ or $~x = {L(t2)}$. {xd(s)}."),
              ("Гишүүн бүрийг $\\cos^2 x$-д хувааж, тангенсын хувьд квадрат тэгшитгэл гаргаарай.", "Divide every term by $\\cos^2 x$ to get a quadratic equation for the tangent."), [z(c.replace("X", D_(v)), 0) for v in s])


# ---------------------------------------------------------------- H
H = Part("H", 3, ("Холимог бодлого", "Mixed problems"),
         ("Нэг бодлогод хэд хэдэн томьёо хэрэглэнэ. Тооны машин хэрэггүй.", "Each problem uses more than one formula. No calculator is needed."),
         ("Адилтгал, тэгшитгэл, график, квадрат функцийг хослуулан хэрэглэх.", "Combine identities, equations, graphs and quadratics."),
         ("Нөхцөлийг нэг тригонометрийн функцтэй тэгшитгэл болгоно. Синус, косинус $-1$-ээс $1$ хүртэлх утга авдгийг санана.", "Turn the condition into an equation with one trigonometric function. Remember that sine and cosine stay between $-1$ and $1$."))


@H.kind("figure", 2, [(2, 60, 0), (3, 45, 0), (4, 72, 1)])
def _(n, v, side):
    fn = math.cos if side else math.sin
    ok = [t for t in range(1, 361) if abs(fn(math.radians(n * t)) - fn(math.radians(t))) < 1e-9]
    assert ok[0] == v
    x0 = 35
    fg = ucircle({"S": (1, 0), "A": (math.cos(math.radians(x0)), math.sin(math.radians(x0))), "B": (math.cos(math.radians(n * x0)), math.sin(math.radians(n * x0)))}, [seg("O", "A", color="accent"), seg("O", "B", color="accent"), ang("O", "S", "A", "x")], show=("S", "A", "B", "O"))
    f = "\\cos" if side else "\\sin"
    where = ("нэг босоо шулуун дээр", "on the same vertical line") if side else ("ижил өндөрт", "at the same height")
    tot = 360 if side else 180
    return P(f"$A$ ба $B$ цэг нэгж тойргийн $S(1,\\ 0)$ цэгээс зэрэг гарч, цагийн зүүний эсрэг хөдөлнө. $B$ нь $A$-гаас ${n}$ дахин хурдан. Гарснаас хойш хоёр цэг анх удаа {where[0]} байх үед $A$ хэдэн градус эргэсэн байх вэ?", f"The points $A$ and $B$ leave $S(1,\\ 0)$ on the unit circle at the same time and move anticlockwise. $B$ is ${n}$ times as fast as $A$. Through how many degrees has $A$ turned when, for the first time after the start, the two points are {where[1]}?",
             f"${dg(v)}$", [(f"${dg(Q(tot, n))}$", "arith", (f"Энэ үед $B$ ${dg(tot)}$ эргэсэн байна, харин $A$ өөр газар байна.", f"Then $B$ has turned through ${dg(tot)}$, but $A$ is somewhere else.")), (f"${dg(n * v)}$", "arith", ("Энэ нь $B$ цэгийн эргэсэн өнцөг.", "That is the angle through which $B$ has turned.")), (f"${dg(Q(360, n - 1))}$", "wrong-pair", ("Энэ үед $B$ нь $A$-г гүйцэж давхцана. Нөхцөл түүнээс өмнө нэг удаа биелнэ.".replace("нэг удаа ", ""), "Then $B$ has caught up with $A$. The condition already holds before that."))],
             (f"$A$ цэг $x$, $B$ цэг ${n}x$ өнцөгт байна. ${f} {n}x = {f} x$. Энэ нь анх ${n}x + x = {dg(tot)}$ үед биелнэ. $x = {dg(v)}$.", f"$A$ is at the angle $x$ and $B$ at ${n}x$. ${f} {n}x = {f} x$. This first happens when ${n}x + x = {dg(tot)}$. $x = {dg(v)}$."),
             ("$A$ цэг $x$ өнцөгт байвал $B$ ямар өнцөгт байх вэ?", "If $A$ is at the angle $x$, at what angle is $B$?"), [z(f"{f[1:]}({n * v}*pi/180)", f"{f[1:]}({v}*pi/180)")], fig=fg)


@H.kind("modelling", 2, [(Q(3, 16), Q(3, 4), _r3, (30, 60)), (Q(1, 8), Q(1, 2), _r2, (Q(45, 2), Q(135, 2))), (Q(1, 16), Q(1, 4), Q(1, 2), (15, 75))])
def _(k, s2, r, s):
    assert k * 4 == s2 and sp.simplify(r * r - s2) == 0
    scan(lambda t: math.cos(t) ** 2 * math.sin(t) ** 2 - float(k), s, 0, 90)
    an = lambda t: "$\\theta = " + ",\\ ".join(dg(a) for a in t) + "$"
    return P(f"Гурван туйлшруулагч шүүлтүүрийг (поляризаторыг) ар араас нь тавьжээ. Эхний ба сүүлчийнх нь хоорондоо перпендикуляр, дундах нь эхнийхээс $\\theta$ өнцгөөр эргэсэн. Эхний шүүлтүүрээс гарсан гэрлийн $\\cos^2\\theta\\sin^2\\theta$ хэсэг нь сүүлчийнхээр нэвтэрнэ. Энэ хэсэг ${rat(k)}$ бол $0^\\circ < \\theta < 90^\\circ$ завсар дахь $\\theta$-гийн бүх утгыг олоорой.",
             f"Three polarising filters (polarisers) stand one behind another. The first and the last are perpendicular, and the middle one is turned by $\\theta$ from the first. The fraction $\\cos^2\\theta\\sin^2\\theta$ of the light leaving the first filter gets through the last. This fraction is ${rat(k)}$. Find all values of $\\theta$ for $0^\\circ < \\theta < 90^\\circ$.",
             an(s), [(an(s[:1]), "lost-pair", ("$2\\theta$ нь $180^\\circ$ хүртэл өөрчлөгдөх тул хоёр шийд бий.", "$2\\theta$ runs up to $180^\\circ$, so there are two solutions.")), (an((2 * s[0], 180 - 2 * s[0])), "arith", ("Эдгээр нь $2\\theta$-гийн утга. $2$-т хуваах үлджээ.", "Those are values of $2\\theta$. They still have to be divided by $2$.")), (an((45,)), "arith", ("Энэ үед нэвтрэх хэсэг хамгийн их буюу $\\frac{1}{4}$ болно.", "Then the fraction is at its greatest, $\\frac{1}{4}$."))],
             (f"$\\cos^2\\theta\\sin^2\\theta = \\frac{{1}}{{4}}\\sin^2 2\\theta = {rat(k)}$ тул $\\sin 2\\theta = {L(r)}$. $2\\theta = {dg(2 * s[0])}$ эсвэл $2\\theta = {dg(180 - 2 * s[0])}$. {an(s)}.", f"$\\cos^2\\theta\\sin^2\\theta = \\frac{{1}}{{4}}\\sin^2 2\\theta = {rat(k)}$, so $\\sin 2\\theta = {L(r)}$. $2\\theta = {dg(2 * s[0])}$ or $2\\theta = {dg(180 - 2 * s[0])}$. {an(s)}."),
             ("$\\sin\\theta\\cos\\theta$-г $\\sin 2\\theta$-гаар илэрхийлээрэй.", "Write $\\sin\\theta\\cos\\theta$ with $\\sin 2\\theta$."), [z(f"cos({v}*pi/180)**2*sin({v}*pi/180)**2", sx(k)) for v in s])


@H.kind("reverse", 2, [("sin", 1, 120, Q(1, 2), [_r3, _r2, Q(-1, 2)]), ("cos", 0, 90, -_r2, [_r2, Q(-1, 2), -_r3]), ("sin", -1, 60, -_r3, [Q(-1, 2), -_r2, _r3])])
def _(f, sg_, d, v, w):
    def pair(k):
        a = round(math.degrees(math.asin(k) if f == "sin" else math.acos(k)))
        return sorted((a % 360, (180 - a if f == "sin" else -a) % 360))
    s = pair(float(v))
    fn = getattr(math, f)
    scan(lambda t: fn(t) - float(v), s)
    assert s[1] - s[0] == d
    tot = sum(s)
    cond = {1: " ($k > 0$)", 0: "", -1: " ($k < 0$)"}[sg_]
    ec = {1: ", where $k > 0$,", 0: "", -1: ", where $k < 0$,"}[sg_]

    def fb(k):
        p = pair(float(k))
        if sg_ and (k > 0) != (sg_ > 0):
            return "sign", ("$k$-ийн тэмдэг нөхцөлд таарахгүй.", "The sign of $k$ does not fit the condition.")
        return "wrong-pair", (f"Энэ үед хоёр шийд ${dg(p[0])}$ ба ${dg(p[1])}$. Ялгавар нь ${dg(p[1] - p[0])}$.", f"Then the two solutions are ${dg(p[0])}$ and ${dg(p[1])}$. They differ by ${dg(p[1] - p[0])}$.")
    return P(f"$\\{f} x = k${cond} тэгшитгэл ${D360}$ завсарт хоёр шийдтэй бөгөөд тэдгээрийн ялгавар ${dg(d)}$. $k$-ийн яг утгыг олоорой.", f"The equation $\\{f} x = k${ec} has two solutions for ${D360}$, and they differ by ${dg(d)}$. Find the exact value of $k$.", m(v),
             [(m(k), *fb(k)) for k in w], (f"Тэгш хэмээс хоёр шийдийн нийлбэр ${dg(tot)}$, ялгавар нь ${dg(d)}$. Иймд шийдүүд ${dg(s[0])}$ ба ${dg(s[1])}$. $k = \\{f} {dg(s[0])} = {L(v)}$.", f"By symmetry the two solutions add up to ${dg(tot)}$, and they differ by ${dg(d)}$. So the solutions are ${dg(s[0])}$ and ${dg(s[1])}$. $k = \\{f} {dg(s[0])} = {L(v)}$."),
             ("Нэгж тойргийн тэгш хэмээс хоёр шийдийн нийлбэрийг олоорой.", "Use the symmetry of the unit circle to find the sum of the two solutions."), [z(f"{f}{D_(t)}", sx(v)) for t in s] + [f"Eq({s[1]} - {s[0]}, {d})"])


@H.kind("figure", 3, [("\\cos 2x", "\\cos x", ">", 120, 180, "2\\cos^2 x - \\cos x - 1 > 0", "(2\\cos x + 1)(\\cos x - 1) > 0", ("$\\cos x - 1 < 0$ тул $\\cos x < -\\frac{1}{2}$", "Since $\\cos x - 1 < 0$, we need $\\cos x < -\\frac{1}{2}$"), (0, 120), (60, 120), (150, 180), "cos(2*X)-cos(X)"),
                      ("\\sin 2x", "\\sin x", ">", 0, 60, "2\\sin x\\cos x > \\sin x", "\\sin x(2\\cos x - 1) > 0", ("$\\sin x > 0$ тул $\\cos x > \\frac{1}{2}$", "Since $\\sin x > 0$, we need $\\cos x > \\frac{1}{2}$"), (60, 180), (0, 30), (0, 90), "sin(2*X)-sin(X)"),
                      ("\\cos 2x", "\\sin x", "<", 30, 150, "2\\sin^2 x + \\sin x - 1 > 0", "(2\\sin x - 1)(\\sin x + 1) > 0", ("$\\sin x + 1 > 0$ тул $\\sin x > \\frac{1}{2}$", "Since $\\sin x + 1 > 0$, we need $\\sin x > \\frac{1}{2}$"), (0, 30), (60, 120), (45, 135), "sin(X)-cos(2*X)")])
def _(l, r, op, a, b, s1, s2, s3, w1, w2, w3, c):
    f = {"\\cos 2x": lambda t: math.cos(2 * t), "\\sin 2x": lambda t: math.sin(2 * t)}[l]
    g = {"\\cos x": math.cos, "\\sin x": math.sin}[r]
    for t in range(1, 360):
        q = t / 2
        d = f(math.radians(q)) - g(math.radians(q))
        assert ((d > 1e-9) if op == ">" else (d < -1e-9)) == (a < q < b), q
    I = lambda p: f"${dg(p[0])} < x < {dg(p[1])}$"
    return P(f"Зурагт $y = {l}$ ба $y = {r}$ функцийн графикийг өгчээ. $0^\\circ < x < 180^\\circ$ завсарт ${l} {op} {r}$ байх бүх $x$-ийг давхар тэнцэтгэл бишээр бичээрэй.", f"The figure shows the graphs of $y = {l}$ and $y = {r}$. For $0^\\circ < x < 180^\\circ$ find all $x$ with ${l} {op} {r}$ and write them as a double inequality.",
             I((a, b)), [(I(w1), "wrong-side", ("Энэ завсарт тэнцэтгэл биш биелэхгүй.", "The inequality does not hold in this interval.")), (I(w2), "wrong-value", ("Захын цэгүүдийг дахин олоорой. Графикууд огтлолцох цэг хэрэгтэй.", "Find the end points again. You need the point where the graphs cross.")), (I(w3), "wrong-value", ("Захын цэгийг тэгшитгэл бодож шалгаарай.", "Check the end points by solving the equation."))],
             (f"${s1}$, өөрөөр хэлбэл ${s2}$. {s3[0]}. {I((a, b))}.", f"${s1}$, that is ${s2}$. {s3[1]}. {I((a, b))}."), ("Эхлээд графикуудын огтлолцлын цэгийг тэгшитгэлээр олоорой.", "First find where the graphs cross by solving an equation."),
             [f"N({c.replace('X', D_(Q(a + b, 2)))}) > 0"] + [z(c.replace("X", D_(t)), 0) for t in (a, b) if 0 < t < 180], fig=degs([f, g], (-1, 1), 30, 180))


@H.kind("multi-step", 3, [(25, -35, 12), (5, -1, Q(-12, 5)), (8, -4, -3)])
def _(a, b, v):
    s, v = Q(-b, a), Q(v)
    pp_ = (s * s - 1) / 2
    assert pp_ * a == v and b * b - 4 * a * v > 0
    e = f"{a}x^2 - {'' if b == -1 else -b}x + m = 0"
    return P(f"${e}$ тэгшитгэлийн хоёр язгуур нь $\\sin\\theta$ ба $\\cos\\theta$. $m$-ийг олоорой.", f"The two roots of ${e}$ are $\\sin\\theta$ and $\\cos\\theta$. Find $m$.", m(v),
             [(m(pp_), "arith", (f"Энэ нь язгууруудын үржвэр. $m$ нь түүнийг ${a}$ гэсэн коэффициентоор үржүүлсэнтэй тэнцүү.", f"That is the product of the roots. $m$ is this product times the coefficient ${a}$.")), (m(2 * v), "forgot-two", ("Нийлбэрийг квадрат зэрэгт дэвшүүлэхэд гарах $2\\sin\\theta\\cos\\theta$-гийн $2$-ыг орхижээ.", "The $2$ in the term $2\\sin\\theta\\cos\\theta$ of the squared sum was forgotten.")), (m(-v), "sign", ("Нийлбэрийн квадратаас $1$-ийг хасна, эсрэгээр биш.", "Subtract $1$ from the square of the sum, not the other way round."))],
             (f"$\\sin\\theta + \\cos\\theta = {rat(s)}$, $\\sin\\theta\\cos\\theta = \\frac{{m}}{{{a}}}$. Нийлбэрийг квадрат зэрэгт дэвшүүлбэл $1 + \\frac{{2m}}{{{a}}} = {rat(s * s)}$. $m = {rat(v)}$.", f"$\\sin\\theta + \\cos\\theta = {rat(s)}$ and $\\sin\\theta\\cos\\theta = \\frac{{m}}{{{a}}}$. Squaring the sum gives $1 + \\frac{{2m}}{{{a}}} = {rat(s * s)}$. $m = {rat(v)}$."),
             ("Язгууруудын нийлбэр ба үржвэрийг коэффициентүүдээр бичээрэй.", "Write the sum and the product of the roots with the coefficients."), [f"Eq({sx(s)}**2 - 2*{sx(v)}/{a}, 1)", f"{b * b} - 4*{a}*{sx(v)} > 0"])


@H.kind("multi-step", 3, [("\\cos 2x + 2\\sin x", 1, Q(3, 2), "-2u^2 + 2u + 1", "\\sin x", Q(1, 2), [(1, ("$\\sin x = 1$ үед энэ утга гарна. $\\sin x$-ийн өөр утгад илүү их гарна.", "This is the value at $\\sin x = 1$. Another value of $\\sin x$ gives more.")), (3, ("$\\cos 2x = 1$ ба $\\sin x = 1$ нэг өнцөгт зэрэг биелэхгүй.", "$\\cos 2x = 1$ and $\\sin x = 1$ do not happen at the same angle.")), (Q(1, 2), ("Энэ нь $\\sin x$-ийн утга. Илэрхийллийн утгыг асуусан.", "That is the value of $\\sin x$. The value of the expression is asked for."))], lambda t: math.cos(2 * t) + 2 * math.sin(t), "-2*U**2+2*U+1"),
                          ("\\cos 2x + 8\\sin x", 1, 7, "-2u^2 + 8u + 1", "\\sin x", 1, [(9, ("Энэ утга $\\sin x = 2$ үед гарах байсан. Синус $1$-ээс их байхгүй.", "This would need $\\sin x = 2$, but a sine is never greater than $1$.")), (1, ("$\\sin x = 0$ үед энэ утга гарна. Илүү их утга бий.", "This is the value at $\\sin x = 0$. There are greater values.")), (8, ("$\\sin x = 1$ үед $\\cos 2x = 0$ биш, $-1$ байна.", "At $\\sin x = 1$, $\\cos 2x$ is $-1$, not $0$."))], lambda t: math.cos(2 * t) + 8 * math.sin(t), "-2*U**2+8*U+1"),
                          ("\\cos 2x - 2\\cos x", -1, Q(-3, 2), "2u^2 - 2u - 1", "\\cos x", Q(1, 2), [(-1, ("$\\cos x = 1$ үед энэ утга гарна. Үүнээс бага утга бий.", "This is the value at $\\cos x = 1$. There are smaller values.")), (-3, ("$\\cos 2x = -1$ ба $\\cos x = 1$ нэг өнцөгт зэрэг биелэхгүй.", "$\\cos 2x = -1$ and $\\cos x = 1$ do not happen at the same angle.")), (Q(1, 2), ("Энэ нь $\\cos x$-ийн утга. Илэрхийллийн утгыг асуусан.", "That is the value of $\\cos x$. The value of the expression is asked for."))], lambda t: math.cos(2 * t) - 2 * math.cos(t), "2*U**2-2*U-1")])
def _(e, k, v, q, u, at, w, f, py):
    vals = [f(math.radians(t / 4)) for t in range(1440)]
    assert abs((max if k > 0 else min)(vals) - float(v)) < 1e-9
    nm = ("хамгийн их", "greatest") if k > 0 else ("хамгийн бага", "least")
    why = ("Параболын орой $u = 2$ үед, завсрын гадна байна. $-1 \\le u \\le 1$ завсарт илэрхийлэл өсөх тул", "The vertex is at $u = 2$, outside the interval. For $-1 \\le u \\le 1$ the expression keeps rising, so") if at == 1 else ("Параболын орой $-1 \\le u \\le 1$ завсарт байгаа тул", "The vertex of the parabola lies in $-1 \\le u \\le 1$, so")
    return P(f"$x$ дурын өнцөг байхад ${e}$ илэрхийллийн {nm[0]} утгыг олоорой.", f"Find the {nm[1]} value of ${e}$ when $x$ can be any angle.", m(v), [(m(a), "arith", t) for a, t in w],
             (f"$u = {u}$ гэвэл ${q}$. {why[0]} {nm[0]} утга нь $u = {L(at)}$ үед гарах ${L(v)}$.", f"With $u = {u}$ this is ${q}$. {why[1]} the {nm[1]} value is ${L(v)}$, at $u = {L(at)}$."), ("Нэг функцийн квадрат гурван гишүүнт болгоорой. $u$ ямар завсарт өөрчлөгдөхийг бас санаарай.".replace("$u$", "Тэр функц"), "Turn the expression into a quadratic in one function, and remember between what numbers that function lies."),
             [f"Eq({py.replace('U', sx(at))}, {sx(v)})"])


_gold = (sp.sqrt(5) - 1) / 2


@H.kind("multi-step", 3, [("sin", "cos", "\\cos^2 x + \\cos^4 x", 1, [(2, ("$\\cos^2 x = 1$ бол $\\sin x = 0$ болж, нөхцөл биелэхгүй.", "If $\\cos^2 x = 1$, then $\\sin x = 0$ and the condition fails.")), (0, ("$\\cos x = 0$ бол $\\sin x + \\sin^2 x$ нь $2$ эсвэл $0$ болж, нөхцөл биелэхгүй.", "If $\\cos x = 0$, then $\\sin x + \\sin^2 x$ is $2$ or $0$ and the condition fails."))], "\\cos^2 x + \\cos^4 x = \\sin x + \\sin^2 x = 1", "(1-G**2)+(1-G**2)**2"),
                          ("cos", "sin", "5\\sin^2 x + 5\\sin^4 x - 2", 3, [(5, ("$2$-ыг хасах үлджээ.", "The $2$ still has to be subtracted.")), (8, ("$\\sin^2 x = 1$ бол $\\cos x = 0$ болж, нөхцөл биелэхгүй.", "If $\\sin^2 x = 1$, then $\\cos x = 0$ and the condition fails."))], "5\\sin^2 x + 5\\sin^4 x - 2 = 5(\\cos x + \\cos^2 x) - 2 = 5 - 2 = 3", "5*(1-G**2)+5*(1-G**2)**2-2"),
                          ("sin", "cos", "\\frac{2}{\\cos^2 x} - 2\\sin x", 2, [(1, ("Энэ нь $\\frac{1}{\\cos^2 x} - \\sin x$-ийн утга. $2$ гэсэн үржигдэхүүнийг орхижээ.", "That is the value of $\\frac{1}{\\cos^2 x} - \\sin x$. The factor $2$ was left out.")), (0, ("$\\frac{1}{\\cos^2 x}$ нь $1$-ээс их, $\\sin x$ нь $1$-ээс бага тул ялгавар нь $0$ биш.", "$\\frac{1}{\\cos^2 x}$ is greater than $1$ and $\\sin x$ is less than $1$, so the difference is not $0$."))], "\\frac{2}{\\cos^2 x} - 2\\sin x = \\frac{2 - 2\\sin^2 x}{\\sin x} = \\frac{2\\cos^2 x}{\\cos^2 x} = 2", "2/(1-G**2)-2*G")])
def _(f, g, e, v, w, how, c):
    return P(f"$\\{f} x + \\{f}^2 x = 1$ бол ${e}$ илэрхийллийн утгыг олоорой. $x$-ийг олох шаардлагагүй.", f"$\\{f} x + \\{f}^2 x = 1$. Find the value of ${e}$. You do not have to find $x$.",
             f"${v}$", [(f"${j}$", "arith", t) for j, t in w] + [(m(_gold), "not-asked", (f"Энэ нь $\\{f} x$-ийн утга. Илэрхийллийн утгыг асуусан.", f"That is the value of $\\{f} x$. The value of the expression is asked for."))],
             (f"Нөхцөлөөс $\\{f} x = 1 - \\{f}^2 x = \\{g}^2 x$. Иймд ${how}$.", f"The condition gives $\\{f} x = 1 - \\{f}^2 x = \\{g}^2 x$. So ${how}$."),
             (f"Нөхцөлөөс $1 - \\{f}^2 x$ юутай тэнцүү болохыг олоорой.", f"Use the condition to see what $1 - \\{f}^2 x$ is equal to."), [z(c.replace("G", "((sqrt(5)-1)/2)"), v), z("(sqrt(5)-1)/2+((sqrt(5)-1)/2)**2", 1)])


# ---------------------------------------------------------------- Challenge
X_ = Part("Challenge", 3, ("Сорил", "Challenge"),
          ("Эдгээр бодлогод хэд хэдэн санааг нийлүүлнэ. Яарах хэрэггүй.", "These problems bring several ideas together. Take your time."),
          ("Тригонометрийн томьёог алгебрын санаатай хослуулах.", "Combine the formulas of trigonometry with ideas from algebra."),
          ("Орлуулга хийх, хоёр тэнцэтгэлийг нэмж хасах, эсвэл томьёог дотроос нь гадагш дараалан хэрэглэнэ.", "Substitute, add and subtract two equalities, or use a formula again and again from the inside out."))


@X_.kind("multi-step", 4, [("\\sin x + \\cos x + \\sin 2x = 1", "\\sin x + \\cos x", "t + t^2 - 1 = 1", ("$t = 1$, харин $t = -2$ боломжгүй", "$t = 1$, while $t = -2$ is impossible"), (0, 90), [((0, 90, 180, 270), ("$x = 180^\\circ$ үед зүүн тал $-1$ болно.", "At $x = 180^\\circ$ the left side is $-1$.")), ((0,), ("Энэ бол шийд, гэхдээ өөр шийд бас бий.", "This is a solution, but there is another.")), ((45, 225), ("$x = 45^\\circ$ үед зүүн тал $\\sqrt{2} + 1$ болно.", "At $x = 45^\\circ$ the left side is $\\sqrt{2} + 1$."))], lambda t: math.sin(t) + math.cos(t) + math.sin(2 * t) - 1, "sin(X)+cos(X)+sin(2*X)-1"),
                           ("1 + \\sin 2x = \\sin x + \\cos x", "\\sin x + \\cos x", "t^2 = t", ("$t = 0$ эсвэл $t = 1$", "$t = 0$ or $t = 1$"), (0, 90, 135, 315), [((0, 90), ("$t$-д хуваахад $t = 0$ үеийн шийдүүд алдагдана.", "Dividing by $t$ loses the solutions of $t = 0$.")), ((135, 315), ("$t = 1$ үеийн шийдүүд дутуу байна.", "The solutions of $t = 1$ are missing.")), ((0, 45, 90, 225), ("$x = 45^\\circ$ үед хоёр тал $2$ ба $\\sqrt{2}$ болж, тэнцэхгүй.", "At $x = 45^\\circ$ the sides are $2$ and $\\sqrt{2}$, which are not equal."))], lambda t: 1 + math.sin(2 * t) - math.sin(t) - math.cos(t), "1+sin(2*X)-sin(X)-cos(X)"),
                           ("\\sin x - \\cos x + \\sin 2x = 1", "\\sin x - \\cos x", "t + 1 - t^2 = 1", ("$t = 0$ эсвэл $t = 1$", "$t = 0$ or $t = 1$"), (45, 90, 180, 225), [((90, 180), ("$t$-д хуваахад $t = 0$ үеийн шийдүүд алдагдана.", "Dividing by $t$ loses the solutions of $t = 0$.")), ((45, 225), ("$t = 1$ үеийн шийдүүд дутуу байна.", "The solutions of $t = 1$ are missing.")), ((90, 135, 180, 315), ("$x = 135^\\circ$ үед зүүн тал $\\sqrt{2} - 1$ болно.", "At $x = 135^\\circ$ the left side is $\\sqrt{2} - 1$."))], lambda t: math.sin(t) - math.cos(t) + math.sin(2 * t) - 1, "sin(X)-cos(X)+sin(2*X)-1")])
def _(e, t, eq, val, s, w, f, c):
    scan(f, s)
    sq = "t^2 = 1 + \\sin 2x" if "+" in t else "t^2 = 1 - \\sin 2x"
    return P(*find(e, D360), xd(s), [(xd(a), "arith", p) for a, p in w], (f"$t = {t}$ гэвэл ${sq}$. Тэгшитгэл ${eq}$ болно. {val[0]}. {xd(s)}.", f"With $t = {t}$, ${sq}$. The equation becomes ${eq}$. {val[1]}. {xd(s)}."),
             (f"$t = {t}$ гэж тэмдэглээд $t^2$-ыг бодоорой.", f"Put $t = {t}$ and work out $t^2$."), [z(c.replace("X", D_(v)), 0) for v in s])


_S18 = "4\\sin^2 18^\\circ + 2\\sin 18^\\circ - 1 = 0"


@X_.kind("multi-step", 5, [("\\sin 18^\\circ", (_r5 - 1) / 4, [((_r5 + 1) / 4, "sign", ("Язгуурын тэмдгийг шалгаарай. $\\sin 18^\\circ$ нь $\\frac{1}{2}$-ээс бага.", "Check the sign of the root. $\\sin 18^\\circ$ is less than $\\frac{1}{2}$.")), ((_r5 - 1) / 2, "arith", ("Хуваарийг шалгаарай. $\\sin 18^\\circ$ нь $\\frac{1}{2}$-ээс бага.", "Check the denominator. $\\sin 18^\\circ$ is less than $\\frac{1}{2}$.")), ((-1 - _r5) / 4, "sign", ("Хурц өнцгийн синус сөрөг байхгүй.", "The sine of an acute angle is not negative."))], ("Эерэг язгуурыг авбал $\\sin 18^\\circ = \\frac{\\sqrt{5} - 1}{4}$.", "Taking the positive root gives $\\sin 18^\\circ = \\frac{\\sqrt{5} - 1}{4}$."), "sin(pi/10)"),
                           ("\\cos 36^\\circ", (1 + _r5) / 4, [((_r5 - 1) / 4, "other-function", ("Энэ нь $\\sin 18^\\circ$. $36^\\circ = 2 \\cdot 18^\\circ$ гэдгийг хэрэглэх үлджээ.", "That is $\\sin 18^\\circ$. Now use $36^\\circ = 2 \\cdot 18^\\circ$.")), ((1 + _r5) / 2, "arith", ("Косинус $1$-ээс их байж чадахгүй.", "A cosine cannot be greater than $1$.")), ((3 - _r5) / 4, "arith", ("Энэ нь $2\\sin^2 18^\\circ$. Түүнийг $1$-ээс хасах үлджээ.", "That is $2\\sin^2 18^\\circ$. It still has to be subtracted from $1$."))], ("Эерэг язгуур $\\sin 18^\\circ = \\frac{\\sqrt{5} - 1}{4}$. $\\cos 36^\\circ = 1 - 2\\sin^2 18^\\circ = \\frac{1 + \\sqrt{5}}{4}$.", "The positive root is $\\sin 18^\\circ = \\frac{\\sqrt{5} - 1}{4}$. $\\cos 36^\\circ = 1 - 2\\sin^2 18^\\circ = \\frac{1 + \\sqrt{5}}{4}$."), "cos(pi/5)"),
                           ("\\sin 18^\\circ \\cdot \\cos 36^\\circ", Q(1, 4), [(Q(1, 2), "arith", ("Энэ нь $\\cos 36^\\circ$ ба $\\sin 18^\\circ$-ын ялгавар.", "That is the difference of $\\cos 36^\\circ$ and $\\sin 18^\\circ$.")), (_r5 / 2, "arith", ("Энэ нь хоёр утгын нийлбэр.", "That is the sum of the two values.")), (sp.Integer(1), "arith", ("Хоёр хуваарийг хоорондоо үржүүлээрэй.", "The two denominators have to be multiplied."))], ("$\\sin 18^\\circ = \\frac{\\sqrt{5} - 1}{4}$, $\\cos 36^\\circ = 1 - 2\\sin^2 18^\\circ = \\frac{1 + \\sqrt{5}}{4}$. Үржвэр нь $\\frac{5 - 1}{16} = \\frac{1}{4}$.", "$\\sin 18^\\circ = \\frac{\\sqrt{5} - 1}{4}$ and $\\cos 36^\\circ = 1 - 2\\sin^2 18^\\circ = \\frac{1 + \\sqrt{5}}{4}$. The product is $\\frac{5 - 1}{16} = \\frac{1}{4}$."), "sin(pi/10)*cos(pi/5)")])
def _(e, v, w, rest, c):
    return P(f"$\\cos 3\\theta = 4\\cos^3\\theta - 3\\cos\\theta$ томьёо ба $\\theta = 18^\\circ$ үед $\\sin 2\\theta = \\cos 3\\theta$ гэдгийг ашиглан яг утгыг олоорой: ${e}$.", f"Use the formula $\\cos 3\\theta = 4\\cos^3\\theta - 3\\cos\\theta$ and the fact that $\\sin 2\\theta = \\cos 3\\theta$ for $\\theta = 18^\\circ$ to find the exact value of ${e}$.", m(v),
             [(m(a), t, p) for a, t, p in w], (f"$2\\sin\\theta\\cos\\theta = 4\\cos^3\\theta - 3\\cos\\theta$. $\\cos\\theta$-д хувааж $\\cos^2\\theta = 1 - \\sin^2\\theta$ гэж орлуулбал ${_S18}$. " + rest[0], f"$2\\sin\\theta\\cos\\theta = 4\\cos^3\\theta - 3\\cos\\theta$. Dividing by $\\cos\\theta$ and putting $\\cos^2\\theta = 1 - \\sin^2\\theta$ gives ${_S18}$. " + rest[1]),
             ("Хоёр талыг $\\cos\\theta$-д хуваагаад зөвхөн $\\sin\\theta$ үлдээгээрэй.", "Divide both sides by $\\cos\\theta$ and keep only $\\sin\\theta$."), [z(c, sx(v)), z("sin(pi/5)", "cos(3*pi/10)")])


@X_.kind("multi-step", 4, [(60, 30, Q(3, 4), Q(1, 4), sp.Integer(1), Q(1, 2)), (45, 15, (sp.sqrt(3) + 1) / 4, (sp.sqrt(3) - 1) / 4, _r3, Q(1, 2)), (Q(135, 2), Q(45, 2), (2 + sp.sqrt(2)) / 4, (2 - sp.sqrt(2)) / 4, sp.Integer(1), _r2)])
def _(x, y, p, q, s, d):
    assert 0 < y < x and x + y <= 90
    pr = lambda a, b: f"$({dg(a)},\\ {dg(b)})$"
    return P(f"$\\sin x\\cos y = {L(p)}$, $\\cos x\\sin y = {L(q)}$. $x$ ба $y$ эерэг өнцөг, $x + y \\le 90^\\circ$ бол $(x,\\ y)$ эрэмбэлэгдсэн хосыг градусаар бичээрэй.", f"$\\sin x\\cos y = {L(p)}$ and $\\cos x\\sin y = {L(q)}$, where $x$ and $y$ are positive angles and $x + y \\le 90^\\circ$. Write the ordered pair $(x,\\ y)$ in degrees.",
             pr(x, y), [(pr(y, x), "wrong-place", ("Энэ үед $\\sin(x - y)$ сөрөг болно.", "Then $\\sin(x - y)$ would be negative.")), (pr(x + y, x - y), "arith", ("Эдгээр нь $x + y$ ба $x - y$.", "Those are $x + y$ and $x - y$.")), (pr(2 * x, 2 * y), "arith", ("Өнцгүүдийг нэмж, хассаны дараа $2$-т хуваах үлджээ.", "After adding and subtracting the angles, divide by $2$."))],
             (f"Нэмбэл $\\sin(x + y) = {L(s)}$, $x + y = {dg(x + y)}$. Хасвал $\\sin(x - y) = {L(d)}$, $x - y = {dg(x - y)}$. Эндээс $x = {dg(x)}$, $y = {dg(y)}$.", f"Adding gives $\\sin(x + y) = {L(s)}$, $x + y = {dg(x + y)}$. Subtracting gives $\\sin(x - y) = {L(d)}$, $x - y = {dg(x - y)}$. Hence $x = {dg(x)}$, $y = {dg(y)}$."),
             ("Хоёр тэнцэтгэлийг нэмээд, дараа нь хасаарай.", "Add the two equalities, then subtract them."), [z(f"sin{D_(x)}*cos{D_(y)}", sx(p)), z(f"cos{D_(x)}*sin{D_(y)}", sx(q)), z(f"sin{D_(x + y)}", sx(s)), z(f"sin{D_(x - y)}", sx(d))])


@X_.kind("reverse", 5, [("\\sin^4 x + \\cos^4 x + a\\sin^2 x\\cos^2 x", Q(2), "\\sin^4 x + \\cos^4 x = 1 - 2\\sin^2 x\\cos^2 x", "a - 2", [Q(-2), Q(1), Q(4)], "sin(X)**4+cos(X)**4+A*sin(X)**2*cos(X)**2"),
                        ("\\sin^6 x + \\cos^6 x + a\\sin^2 x\\cos^2 x", Q(3), "\\sin^6 x + \\cos^6 x = 1 - 3\\sin^2 x\\cos^2 x", "a - 3", [Q(-3), Q(1), Q(2)], "sin(X)**6+cos(X)**6+A*sin(X)**2*cos(X)**2"),
                        ("\\sin^6 x + \\cos^6 x + a(\\sin^4 x + \\cos^4 x)", Q(-3, 2), "\\sin^6 x + \\cos^6 x = 1 - 3\\sin^2 x\\cos^2 x,\\ \\sin^4 x + \\cos^4 x = 1 - 2\\sin^2 x\\cos^2 x", "-3 - 2a", [Q(3, 2), Q(-2, 3), Q(-1)], "sin(X)**6+cos(X)**6+A*(sin(X)**4+cos(X)**4)")])
def _(e, a, how, eq, w, c):
    ev = lambda X, t=a: c.replace("A", sx(t)).replace("X", X)
    return P(f"$x$ ямар ч өнцөг байсан ${e}$ илэрхийллийн утга өөрчлөгдөхгүй. $a$ тоог олоорой.", f"The value of ${e}$ is the same for every angle $x$. Find the number $a$.", m(a), [(m(t), "sign" if t == -a else "arith", ("$x = 0^\\circ$ ба $x = 45^\\circ$ үеийн утгыг жишээрэй. Тэнцэхгүй байна.", "Compare the values at $x = 0^\\circ$ and $x = 45^\\circ$. They are not equal.")) for t in w],
             (f"${how}$. Утга $x$-ээс хамаарахгүй байхын тулд $\\sin^2 x\\cos^2 x$-ийн өмнөх тоо $0$ байна: ${eq} = 0$. $a = {L(a)}$.", f"${how}$. For the value not to depend on $x$, the number in front of $\\sin^2 x\\cos^2 x$ must be $0$: ${eq} = 0$. $a = {L(a)}$."),
             ("$\\sin^2 x + \\cos^2 x = 1$ тэнцэтгэлийн хоёр талыг зэрэгт дэвшүүлээрэй.", "Raise both sides of $\\sin^2 x + \\cos^2 x = 1$ to a power."), [z(ev(XV), ev("Rational(13,10)")), z(ev("0"), ev("(pi/4)"))] + [f"Abs(N(({ev('0', t)})-({ev('(pi/4)', t)}))) > 10**(-6)" for t in w])


@X_.kind("multi-step", 5, [("\\sqrt{2 + \\sqrt{2 + 2\\cos 40^\\circ}}", "\\cos", 10, "\\sqrt{2 + 2\\cos 40^\\circ} = 2\\cos 20^\\circ", "\\sqrt{2 + 2\\cos 20^\\circ} = 2\\cos 10^\\circ", (20, 40, 80), "sqrt(2+sqrt(2+2*cos(2*pi/9)))"),
                           ("\\sqrt{2 - \\sqrt{2 + 2\\cos 80^\\circ}}", "\\sin", 20, "\\sqrt{2 + 2\\cos 80^\\circ} = 2\\cos 40^\\circ", "\\sqrt{2 - 2\\cos 40^\\circ} = 2\\sin 20^\\circ", (40, 80, 70), "sqrt(2-sqrt(2+2*cos(4*pi/9)))"),
                           ("\\sqrt{2 + \\sqrt{2 + \\sqrt{2 + 2\\cos 80^\\circ}}}", "\\cos", 10, "\\sqrt{2 + 2\\cos 80^\\circ} = 2\\cos 40^\\circ,\\ \\sqrt{2 + 2\\cos 40^\\circ} = 2\\cos 20^\\circ", "\\sqrt{2 + 2\\cos 20^\\circ} = 2\\cos 10^\\circ", (20, 40, 80), "sqrt(2+sqrt(2+sqrt(2+2*cos(4*pi/9))))")])
def _(e, f, v, s1, s2, w, c):
    return P(f"$a$ хурц өнцөг бөгөөд ${e} = 2{f} a$. $a$ хэдэн градус вэ?", f"$a$ is an acute angle and ${e} = 2{f} a$. How many degrees is $a$?", f"${dg(v)}$",
             [(f"${dg(w[0])}$", "arith", ("Гаднах язгуурт томьёог хэрэглээгүй байна.", "The formula was not used for the outer root.")), (f"${dg(w[1])}$", "arith", ("Язгуур бүр өнцгийг хоёр дахин багасгана. Язгуурын тоог дахин тоолоорой.", "Every root halves the angle. Count the roots again.")), (f"${dg(w[2])}$", "other-function", ("Энэ өнцгийн нөгөө функц тохирно. Асуусан функцээ шалгаарай.", "The other function of this angle fits. Check the function asked for."))],
             (f"$1 + \\cos 2a = 2\\cos^2 a$, $1 - \\cos 2a = 2\\sin^2 a$. Дотроос нь эхэлбэл ${s1}$. Дараа нь ${s2}$. $a = {dg(v)}$.", f"$1 + \\cos 2a = 2\\cos^2 a$ and $1 - \\cos 2a = 2\\sin^2 a$. Starting from the inside, ${s1}$. Then ${s2}$. $a = {dg(v)}$."),
             ("$2 + 2\\cos 2a = 4\\cos^2 a$ гэдгийг хамгийн доторх язгуурт хэрэглээрэй.", "Use $2 + 2\\cos 2a = 4\\cos^2 a$ on the innermost root."), [z(c, f"2*{f[1:]}({v}*pi/180)")])


PARTS = [A, B, C, D, E, F_, G_, H, X_]
